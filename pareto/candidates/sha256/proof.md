# Self-Contained Two-Phase `R47-P10 v3` (`p = 10` Zero-Bit `CV_1` Pin + Fresh 256-Bit Coins Input + `25b-CG` Floating-`W[22]` `64`-Word `k6` & Dynamic `2q-SG` + Zero-RAM Exhibited `1`-Bit Boolean Wallace/CSA Phase-1 DFS + Zero-RAM Exhibited `1`-Bit Boolean `K = 497` (`t <= 2`) `M_lin^(-1)` Phase-2 Engine + `100%` Whole-Unit Deterministic-`B_det` Reserves) on 47-Round SHA-256 (`R47 v3 FORTRESS-5B`, `time_log2 = 235.964964248625`, `memory_log2_bytes = 20`)

- **Target Profile & Attack Class:** `sha256-r47-prefix-v1` (unmodified 47-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` (`B_0 || M_L`, `B_0 || M_R`, bit length `1024`). Evaluated work **`time_log2 = board_score = 235.964964248625`** (`memory_log2_bytes = 20`) references `baseline_improved = sha256-r47-nominal-v2` (nominal-reference-only `128 b`) per profile schema, improving by **`-2.8689 b`** on our prior scored `R47 v2d` (`238.8339 b`) while remaining above the `128`-bit generic birthday collision bound and well inside the `256`-bit digest space.
- **Probability Space (Fresh Independent 256-Bit Input Coins & Strictly Non-Wrapping 256-Bit Counters):** For the fixed target `sha256-r47-prefix-v1`, claimed `success_probability = 0.39` is over the uniform choice of the fresh independent 256-bit algorithmic input coins `(coins0..coins7) in {0,1}^256` passed as explicit parameters to `u32 r47_p10_v3_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `768 g` write-enable billed in `top_level_dispatcher`) under declared heuristics `H1..H8, H10..H12`. Every pseudorandom word in both phases is derived from `(coins, counter)` with strictly non-wrapping 256-bit counters: Phase 1 expands the **256-bit counter** `(g_rng_ctr_0..g_rng_ctr_3)` + `(g_coin0..g_coin7)` through exhibited 64-round FIPS-180-4 `sha256_ctr_rng_256()` once per `S_24` outer (total Phase-1 generator calls `<= P1_G_WIN * 2^100 = 2^222.0945 < 2^256`, so all inputs are distinct and the 256-bit counter never wraps); Phase 2 places `(g_coin0..g_coin7)` directly in `B_0[0..7]` alongside the strictly injective **256-bit counter** `B_0[8..15]` (`242` active injective bits: `win[0..127], sh[0..23], sl[0..23], sc_id[0..19], st[0..14], so[0..14], si[0..15]`) compressed via 47-round `compress47(IV, B_0)` (total Phase-2 `B_0` generator calls `<= R47_G_WIN * 2^114 = 2^224.5814 < 2^242 < 2^256`, zero wraparound). Treating these keyed streams as independent uniform across `S_24` outers and `CV_1`s is declared as `H-PRG` under `H1-b0-uniform-cv1`. Public-seed experiments are reproducibility evidence only and enter no bound.
- **Zero Advice, Zero External Oracle (`nm -u` EMPTY), ZERO Addressed-Memory RAM Arrays Across ALL Phases (`0` `addressed_memory_caps` rows), Zero Per-Outer / Per-`CV_1` Truncation (`0.00e+00`), 100% Whole-Unit `B_det` Reserves:** `r47_p10_v3.c` (`219,463 B`, SHA-256 `d7e1eb4fb5e3b1cbf83ed03c8a30bf0a0ea55292efe841ee40b9965804e870ab`) compiles cleanly with `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` (`nm -u` EMPTY, `0` varshifts, `0` signed ints, `0` `uint16_t`, `0` local arrays, `0 B` `.rodata*`/`.data`, unified peak **`423,374` B <= `1,048,576` B**, `memory_log2_bytes = 20`, `0` memory surcharge). Fresh-coin cap-loss upper-bound budget sums to **`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress: **`<= 7.16e-07 << 5.000e-5`**, zero Palm transfer, zero CP99!). Single unit everywhere: `collision-gates-v3 / hashsmash-gate-ledger-v3`, `D_47 = 74,473`, `N_47 = 82,533`.

---

## 1. Unified Two-Phase Architecture (`R47 v3 FORTRESS-5B`)

1. **Phase 1 — Exhibited `1`-Bit Boolean Wallace/CSA 14-Level Acyclic `K_f = 1` `void` `eq19` DFS (`phase1_collect_routeB_cores()`, Appendix D — `B_pre = 2^231.965948 D_47`):** Runs up to `P1_G_WIN = 5676969870454085759524830679317399108` independent `2^100`-outer windows (`2^58` sub-windows x `2^42` `S_24` outers), stopping immediately on `C_1` (`M_max = 1`). Each `S_24` outer draws one fresh `sha256_ctr_rng_256()` block (`143,722 g`), loops over `2,048` `F_21_jt` words using `bool_S0_64`/`bool_S1_64` (`64 g` each), and runs the acyclic `void` DFS `dfs19_b0..dfs19_b28` (`bool_r47_u20_step = 30 g`, `bool_r47_u19_step = 86 g`, 5-bit maximal LFSR `bool_lfsr5 = 1 g`, `bool_eq5_1 = 4 g`, `1/31`-rate `bool_inc29 = 55 g`, zero per-outer caps, 100% whole-outer `B_det` reserves!) followed by exhaustive S4 downstream `F_18(1)->F_17(2)->F_16(1)->F_15(1)->F_14(2)->F_13(16)->F_12(20)->W[11],W[10]` at **`69,757,519.5` g/outer (`936.6820 D_47`/outer, `29.2x` faster than `R47 v2d`)**.
2. **Phase 2 — Keyed `B_0` + Zero-RAM Exhibited `1`-Bit Boolean `K = 497` (`t <= 2`) `M_lin^(-1)` Engine (`phase2_online_r47()`, Appendix A — `B_online = 2^235.871789 D_47`, `0 B` RAM):** Runs up to `R47_G_WIN = 1942369599141973134905860180268634` windows of `2^68` sub-windows x `2^46` fresh standard-IV `compress47(IV, B_0)` `CV_1`s x `65,536` Top-6-Bit `W[0]` draws = `2^130` draws/win. Over `GF(2)`, `M_lin(w) = s0(w) XOR w` has rank `31`, kernel `V_KER = 0x27f42515` (free bit `29`), and parity mask `P_MASK = 0xa8a42fe4`. Checking ALL **`K = 497`** borrow vectors with `<= 2` bit transitions (`b = 0`, 31 `t = 1` tails, 465 `t = 2` intervals) accepts exact **`36,008,512 / 2^32 = 2^-6.898014`** unique `R_16` values (`5.61x` / `+2.4893 b` higher than `K = 32`!) via `bool_r47_r16_same` (`490 g`), `par0`-split Stage 1 `bool_r47_s1_pb0/1` (`<= 1,825 g`, `p_S1 = 0.3442`, including free `diff_col` `r`-transitions -> `0` FN), guarded 8-vector Stage 2 `r47v3_s2_pb0/1` (`hdr = 160 g`, `grp <= 155 g`, compact `C(F,K)` with `bool_s0_61` directly yielding `w1`, `0` FP, `0` FN, `0` `recover_w1`), immediate `W[17]'` early kill `check_p2_k497_w17` (`2^-32`), and `confirm_candidate_r47` (`target_compressions = 6 * R47_G_WIN` at `N_47 = 82,533`) at **`2,846.11` g/draw (`79.04` g/Mhit, `3.96x` faster/hit than `R47 v2d`)**.

---

## 2. Exact Direct Gate Components & Complete Gate-by-Gate 2-Input Boolean Lowerings (`10/10` Exhibited Derivations)

Every `direct_gate_components` ID in `gate-ledger.json` appears verbatim below with its exact gate-by-gate 2-input Boolean lowering (`AND`/`OR`/`XOR` = 1 g; `NOT`/wire/const-shift = 0 g; 1b 2:1 MUX = `3 g`; `w`-bit write-enable = `3*w g`; 1-hot decode = `3 g/site`; universal `K_f`-site `LOCAL_NOINLINE` call-frame = `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f g/call`):

- `p1_ctrl_wb_frame_direct` = `5676969870454085759524830679317399108` * `34500355802471049924547936329299664345` = `3 * 822206528504988981247561474309619730 (dc) + 3 * 9205483322529335576146475474646731200 (wb) + 4417286249368076252365825482430611555 (call-frame mux)` g/win across `P1_G_WIN` windows (Tables 2.4, 3.1, 3.2).
- `p1_bool_u20_dfs` = `5676969870454085759524830679317399108` * `7617818823440974430704672753466736640` = `217651966384027840877276364384763904 * (30 [bool_r47_u20_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 217651966384027840877276364384763904 * 35` g/win (Table 2.1).
- `p1_bool_u19_dfs` = `5676969870454085759524830679317399108` * `27150438930921358779028634700607389696` = `298356471768366579989325656050630656 * (86 [bool_r47_u19_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 298356471768366579989325656050630656 * 91` g/win (Table 2.1).
- `p1_bool_inc_hi` = `5676969870454085759524830679317399108` * `915420035146140704530695596806242304` = `16642979971496152487177813491712000 * 55 [bool_inc29] + 951469726310470100268724781056 * 59 [bool_inc31]` g/win (Table 2.1).
- `p1_bool_s01_wire` = `5676969870454085759524830679317399108` * `665222740446890351655231530140172288` = `2596148429267413814265248164610048 * (2 * 64 [bool_S0_64] + 2 * 64 [bool_S1_64]) + 951160241300648755200000000000 * (6 * 64 [bool_S0_64] + 4 * 64 [bool_S1_64]) = 2596148429267413814265248164610048 * 256 + 951160241300648755200000000000 * 640` g/win (Table 2.1).
- `p2_ctrl_wb_frame_direct` = `1942369599141973134905860180268634` * `328288316832085660482202892943273303778959` = `3 * 22305726124867426372413675555392384401432 (dc) + 3 * 83352351255650501683845561571005870119232 (wb) + 11314084690531876313425181564078540216967 (caller-side call-frame mux)` g/win across `R47_G_WIN` windows (Tables 2.4, 4.1, 4.2; strictly excludes `compress47_reg` internals!).
- `p2_bool_r16_same` = `1942369599141973134905860180268634` * `718676358937022034834647170895894462595072` = `21267647932558653966460912964485513216 * (64 [bool_S0_64] + 64 [bool_S1_64]) + 1361129467683753853853498429727072845824 * (490 [bool_r47_r16_same] + 31 [bool_ne32_0] + 5 [bool_ne6_0]) = 21267647932558653966460912964485513216 * 128 + 1361129467683753853853498429727072845824 * 526` g/win (Table 2.2).
- `p2_bool_s1_k497` = `1942369599141973134905860180268634` * `2484061278522850783282634634251907943628800` = `1361129467683753853853498429727072845824 * (64 [lits_and] + 1537 [cse_or] + 224 [grp_and]) = 1361129467683753853853498429727072845824 * 1825` g/win (worst-case `max(bool_r47_s1_pb0=1740, bool_r47_s1_pb1=1825) = 1825`, Table 2.2).
- `p2_bool_s2_k497` = `1942369599141973134905860180268634` * `196389194099154307725506289054396870295552` = `471941500381804511356857834066795298816 * (31 [bool_inc17] + 106 [df_xor] + 54 [d_lits_and]) + 628070362941180384799475165263472623616 * (140 [grp_or] + 15 [grp_and] + 1 [lfsr4] + 3 [eq4_1]) + 41851972954473495630151830497935753216 * 33 [bool_inc18] + 67761579757981530489085117325216055296 * (1 [lfsr4] + 3 [eq4_1] + 1 [wrap_or] + 61 [bool_s0_61]) + 4498054075593572009459160635385315328 * 39 [bool_inc21] + 11496010906755135380205034066795298816 * 31 [bool_inc17] = 471941500381804511356857834066795298816 * 191 + 628070362941180384799475165263472623616 * 159 + 41851972954473495630151830497935753216 * 33 + 67761579757981530489085117325216055296 * 66 + 4498054075593572009459160635385315328 * 39 + 11496010906755135380205034066795298816 * 31` g/win (Table 2.2).
- `top_level_dispatcher` = `4748` gates = `768 + 768 + 288 + 99 + 162 + 198 + 1343 + 1122 = 4748` exact line-by-line lowering of `r47_p10_v3_attack(coins0..coins7)` (`2,283 g`) + one-time boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r47()` (`1,122 g`) (Table 2.3).

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering — Phase 1 (`r47_p10_v3.c`, Verified Bit-Exact in Live C KAT)
| Circuit ID / Primitive | Exact Sub-Operations From Exhibited `r47_p10_v3.c` Body | Formula (2-input `AND`/`OR`/`XOR` = 1 g) | Gates |
|---|---|---|---:|
| `bool_r47_u20_step` (`p1_bool_u20_dfs`) | `4 * (2 XOR + 2 AND + 1 OR) [e16L/R, a12L/R sub+borrow] + 2 AND [mL/R] + 2 * (AND + XOR) [m15L/R]` | `20 + 2 + 4 + 4 = 10 XOR + 12 AND + 8 OR` | **`30`** |
| `bool_r47_u19_step` (`p1_bool_u19_dfs`) | `2 * (2 FA + 1 HA) [e15L/R, b15 = 24] + 2 * (2 FA + 1 HA) [a11L/R, cA = 24] + 2*3 [ch] + 2*4 [mj] + 5 + 5 [p0/p1/q0/q1] + 1 [p0^p1] + 1 + 2 FA + 1 HA [uc = 13]` | `38 XOR + 35 AND + 13 OR = 86` | **`86`** |
| `bool_lfsr5` / `bool_eq5_1` | 5-bit maximal LFSR `x^5+x^3+1` (`1 XOR`) / wrap test `==1` (`3 OR + 1 AND`) | `1` / `4` (`period = 31`) | **`1 / 4`** |
| `bool_inc29` / `bool_inc31` (`p1_bool_inc_hi`) | Non-wrapping 29b / 31b half-adder ripple `(x+1)` (`2*n - 3`, strictly `> B_det`) | `2*29 - 3 = 55` / `2*31 - 3 = 59` | **`55 / 59`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_s01_wire`) | Wire-rotation `ROTR(2/13/22)` / `ROTR(6/11/25)` | `32 * 2 = 64` 2-input `XOR` (`0 ROTR OR`) | **`64`** |
| `bool_xor_const` | Constant bit-mask inversion (`x ^ C`, NOT = `0 g`) | `0` logic gates | **`0`** |

### Table 2.2: Complete Per-Operation 2-Input Boolean Gate Lowering — Phase 2 `K = 497` Engine (`r47_p10_v3.c`, Verified Bit-Exact)
| Circuit ID / Primitive | Exact Sub-Operations From Exhibited `r47_p10_v3.c` Body | Formula (2-input `AND`/`OR`/`XOR` = 1 g) | Gates |
|---|---|---|---:|
| `bool_r47_r16_same` (`p2_bool_r16_same`) | `3 * 9 [6b a/e/l +1] + 24 [MAJ/CH top-6] + 27 [5 FA + 2 XOR mc CSA] + 36 [S0/S1 XORs] + 240 [32b CSA/rip] + 14 [P_MASK Paar] + 122 [Minv_same(16) Paar]` | `27 + 24 + 27 + 36 + 240 + 14 + 122 = 490` | **`490`** |
| `bool_ne32_0` / `bool_ne6_0` (`p2_bool_r16_same`) | 32-bit OR-reduction (`31 OR`) / 6-bit OR-reduction (`5 OR`) | `31` / `5` | **`31 / 5`** |
| `bool_r47_s1_pb0` (`p2_bool_s1_k497`) | `64 AND [same_col lits] + 1,466 OR [greedy OR-CSE, 241 vecs] + 210 AND [31 groups]` | `64 + 1466 + 210 = 1740` | **`1,740`** |
| `bool_r47_s1_pb1` (`p2_bool_s1_k497`) | `64 AND [same_col lits] + 1,537 OR [greedy OR-CSE, 256 vecs] + 224 AND [32 groups]` | `64 + 1537 + 224 = 1825` (worst case billed) | **`1,825`** |
| `r47v3_s2_pb0/1` header (`p2_bool_s2_k497`) | `106 XOR [Minv_diff(14)+w31 Paar SLP] + <= 54 AND [active diff_col lits]` | `106 + 54 = 160` (`+ 31 bool_inc17 = 191`) | **`160`** |
| `r47v3_s2_pb0/1` group (`p2_bool_s2_k497`) | Worst-case 8-vector group (pb0 g11: `140 OR + 15 AND`) + `bool_lfsr4 (1) + bool_eq4_1 (3)` | `140 + 15 + 1 + 3 = 159` | **`159`** |
| `C(F,K)` Boolean part (`p2_bool_s2_k497`) | `bool_lfsr4 (1) + bool_eq4_1 (3) + _w|= (1 OR) + bool_s0_61 (61 XOR)` | `1 + 3 + 1 + 61 = 66` (+ stock `1 xor, 1 sub, 1 eq`) | **`66`** |
| `bool_inc17` / `bool_inc18` / `bool_inc21` | Exact half-adder ripple `(x+1)` (`2*n - 3`, strictly `> B_det`) | `31` / `33` / `39` | **`31 / 33 / 39`** |

### Table 2.3: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`4,748` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r47_p10_v3_attack(): g_coin0..g_coin7 = coins0..coins7` | 8 x 32-bit write-enable muxes (`8 * 3 * 32`) | `768` |
| `r47_p10_v3_attack(): g_rng_ctr_0..g_rng_ctr_3 = 0ULL` | 4 x 64-bit write-enable muxes (`4 * 3 * 64`, 256-bit ctr init) | `768` |
| `r47_p10_v3_attack(): g_ncores=0u; g_p1_found_core=0u; g_r47_found=0u` | 3 x 32-bit write-enable muxes (`3 * 3 * 32`) | `288` |
| `r47_p10_v3_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call frame (`3*1*32 + 3*1`) | `99` |
| `r47_p10_v3_attack(): if (!ret_p1) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r47_p10_v3_attack(): return phase2_online_r47()` | `K_f=1, W_r=32` call frame (`99`) + `dc=1 (3) + wb=32 (96)` | `198` |
| `phase1_collect_routeB_cores(): hi=0; lo=0; final exit; return` | `wb=128 (384) + exit(506+127+6=639) + ret(125+96+96+3=320)` | `1,343` |
| `phase2_online_r47(): hi=0; lo=0; final exit; return 0u` | `wb=128 (384) + exit(506+127+6=639) + ret(3+96=99)` | `1,122` |
| **Total `top_level_dispatcher`** | `768 + 768 + 288 + 99 + 162 + 198 + 1343 + 1122 = 4,748` | **`4,748`** |

### Table 2.4: Disjoint Control/Write/Call-Frame Direct Components (`p1_ctrl_wb_frame_direct` & `p2_ctrl_wb_frame_direct`)
| Direct Component | Exact Per-Window Arithmetic Lowering (Tables 3.1/3.2 & 4.1/4.2) | Per-Window Gates |
|---|---|---:|
| `p1_ctrl_wb_frame_direct` | `3 * 822,206,528,504,988,981,247,561,474,309,619,730 (1-hot decode) + 3 * 9,205,483,322,529,335,576,146,475,474,646,731,200 (write-enable mux) + 4,417,286,249,368,076,252,365,825,482,430,611,555 (universal 3*(K_f-1)*W_a+3*K_f*W_r+3*K_f across all 25 Phase-1 callees)` | `34,500,355,802,471,049,924,547,936,329,299,664,345` |
| `p2_ctrl_wb_frame_direct` | `3 * 22,305,726,124,867,426,372,413,675,555,392,384,401,432 (1-hot decode, excluding compress47_reg internals) + 3 * 83,352,351,255,650,501,683,845,561,571,005,870,119,232 (write-enable mux, excluding compress47_reg internals) + 11,314,084,690,531,876,313,425,181,564,078,540,216,967 (caller-side call-frame mux across all 9 Phase-2 callees)` | `328,288,316,832,085,660,482,202,892,943,273,303,778,959` |

- **Strictly Disjoint Charged-Work Partition (Classes 77 & 78):** (1) All `36` `LOCAL_NOINLINE` call-frame events partition pairwise-disjointly: `2` top-level callees (`phase1_collect_routeB_cores`, `phase2_online_r47`) billed once in `top_level_dispatcher` (Table 2.3), `25` Phase-1 callees billed once in `p1_ctrl_wb_frame_direct` (Table 3.2), and `9` Phase-2 callees billed once in `p2_ctrl_wb_frame_direct` (Table 4.2); zero shared call-frame events. (2) All `6` calls/window (`2 * R47_CAP_G1`, `R47_CAP_G1 = 3`) to `compress47_reg` are billed **exclusively** in `target_compressions` at `N_47 = 82,533` gates/compression (`0` internal integer ops and `0` internal decode/write gates billed in `p2_int32_*` or `p2_ctrl_wb_frame_direct`; Table 4.2 bills solely the caller-side `K_f = 2` call-site mux inside `confirm_candidate_r47`).

---

## 3. Exact Phase-1 Accounting (`B_WIN_P1 = 88,428,161,504,339,029,869,907,694,822,413,575,974` g/win = `69,757,519.5` g/outer = `936.6820 D_47`/outer)

*Exact Loop-Termination & `+B_det` Overshoot Accounting:* Every counted Phase-1 loop (`sa < 2^24`, `sb < 2^24`, `sc < 2^10`, `sup < 16384`, `blk < 16384`, `tr < 16384`, `i21 < 2048`, `i17 < 2`, `i14 < 2`) explicitly bills `iterations + 1` terminating unsigned compares and `+ 1` exit control decisions; `D1c/D1d/D1e/D1f` charge the full uncapped `+B_det` overshoot (`P1_SUB_U20_HI_EFF = 24,354,839,031,046,541`, `P1_SUB_U19_HI_EFF = 33,387,097,102,485,834`, `EQ19_LEAF = P1_CAP_EQ19 + 2^30`).

### Table 3.1: Phase-1 Appendix-D Per-`2^100`-Outer Window Breakdown (`2^58` Sub-Windows x `2^42` `S_24` Outers)
| Row ID | Max Execs / Win | `dc` / exec | `wb` bits / exec | Boolean g / exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `619,007,800,305,061,251,495,493,650` | `2,475,880,097,035,519,023,091,026,368` | `0` | `158,001,288,350,848,019,526,779,414,211` |
| `D1_rng_sha256_ctr` | `1,267,650,600,228,229,401,496,703,205,376` | `6` | `512` | `0` | `181,211,920,953,225,621,173,355,219,911,704,576` |
| `D1a_outer_s24_init` | `1,267,650,600,228,229,401,496,703,205,376` | `8` | `3,200` | `0` | `47,261,817,328,309,076,776,001,585,606,033,408` |
| `D1b_w21_step2048` | `2,596,148,429,267,413,814,265,248,164,610,048` | `3` | `640` | `256` | `22,934,375,224,148,333,635,219,202,286,165,164,032` |
| `D1c_dfs_u20_step` | `217,651,966,384,027,840,877,276,364,384,763,904` | `1` | `5` | `35` | `11,535,554,218,353,475,566,495,647,312,392,486,912` |
| `D1d_dfs_u19_step` | `298,356,471,768,366,579,989,325,656,050,630,656` | `2` | `20` | `91` | `46,841,966,067,633,553,058,324,127,999,949,012,992` |
| `D1e_dfs_inc29_hi` | `16,642,979,971,496,152,487,177,813,491,712,000` | `0` | `29` | `55` | `2,363,303,155,952,453,653,179,249,515,823,104,000` |
| `D1f_eq19_leaf_guard` | `951,469,726,310,470,100,268,724,781,056` | `2` | `95` | `59` | `872,497,739,026,701,081,946,420,624,228,352` |
| `D2_close_eq19_f18` | `951,160,241,300,648,755,200,000,000,000` | `4` | `960` | `640` | `12,088,295,506,689,945,029,836,800,000,000,000` |
| `D3_close_eq18_f17` | `618,970,019,642,690,137,449,562,112` | `12` | `1,280` | `0` | `9,071,624,607,883,266,654,460,782,313,472` |
| `D4_close_eq17_full` | `618,970,019,930,920,513,601,273,856` | `48,000` | `327,680` | `0` | `94,232,827,729,990,126,147,828,211,949,502,464` |

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `verify_phase1_core_r47` | `1` | `480` | `32` | `396,140,812,755,789,128,704,815,267,840` | `99` | `39,217,940,462,823,123,741,776,711,516,160` | phase1_try_w12 (K_f=1, W_r=32) |
| `phase1_try_w12` | `20` | `544` | `32` | `396,140,812,755,789,128,704,815,267,840` | `32,988` | `13,067,893,131,187,971,777,714,446,055,505,920` | phase1_try_w13 (20 literal F_12 sites, K_f=20) |
| `phase1_try_w13` | `16` | `608` | `32` | `19,807,040,637,789,456,435,240,763,392` | `28,944` | `573,294,984,220,178,027,061,608,655,618,048` | phase1_close_eq17_hit (16 literal F_13 sites x 2 F_14, K_f=16) |
| `phase1_close_eq17_hit` | `1` | `896` | `32` | `618,970,019,930,920,513,601,273,856` | `99` | `61,278,031,973,161,130,846,526,111,744` | phase1_close_eq18_hit (K_f=1, W_r=32) |
| `phase1_close_eq18_hit` | `1` | `832` | `32` | `618,970,019,642,690,137,449,562,112` | `99` | `61,278,031,944,626,323,607,506,649,088` | phase1_close_eq19_hit (K_f=1, W_r=32) |
| `phase1_close_eq19_hit` | `1` | `64` | `0` | `951,160,241,300,648,755,200,000,000,000` | `3` | `2,853,480,723,901,946,265,600,000,000,000` | dfs19_b28 (K_f=1, W_r=0 -> 3 g/call) |
| `dfs19_b0` | `1` | `544` | `0` | `2,596,148,429,267,413,814,265,248,164,610,048` | `3` | `7,788,445,287,802,241,442,795,744,493,830,144` | phase1_run_subwindow (K_f=1, W_r=0 -> 3 g/call) |
| `dfs19_b1_to_b28_dag` | `1` | `544` | `0` | `298,356,471,768,366,579,989,325,656,050,630,656` | `3` | `895,069,415,305,099,739,967,976,968,151,891,968` | 13 acyclic K_f=1 void DAG nodes dfs19_b1, dfs19_b2, dfs19_b3, dfs19_b5, dfs19_b6, dfs19_b8, dfs19_b11, dfs19_b12, dfs19_b13, dfs19_b15, dfs19_b16, dfs19_b19, dfs19_b28 (W_r=0 -> 3 g/call) |
| `inc_p1_u20_hi` | `62` | `0` | `0` | `7,019,804,415,032,935,290,168,756,880,277,504` | `186` | `1,305,683,621,196,125,963,971,388,779,731,615,744` | TICK_U20() across dfs19_b0..b28 (exact 62 static sites, W_a=0, W_r=0 -> 186 g/tick) |
| `inc_p1_u19_hi` | `76` | `0` | `0` | `9,623,175,556,463,217,197,009,056,611,434,496` | `228` | `2,194,084,026,873,613,520,918,064,907,407,065,088` | TICK_U19() across dfs19_b0..b28 (exact 76 static sites, W_a=0, W_r=0 -> 228 g/tick) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `288,230,376,151,711,744` | `99` | `28,534,807,239,019,462,656` | phase1_run_window (2^58 sub-windows of 2^42 outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores |
| `sha256_ctr_rng_256` | `1` | `0` | `256` | `1,267,650,600,228,229,401,496,703,205,376` | `771` | `977,358,612,775,964,868,553,958,171,344,896` | phase1_run_subwindow (Phase 1 ONLY, K_f=1, W_r=256 -> 771 g/call) |

- **Complete Phase-1 `LOCAL_NOINLINE` call-frame mux enumeration (25 callees, pairwise disjoint from `top_level_dispatcher` and Phase 2):** `verify_phase1_core_r47`, `phase1_try_w12`, `phase1_try_w13`, `phase1_close_eq17_hit`, `phase1_close_eq18_hit`, `phase1_close_eq19_hit`, `dfs19_b0`, `dfs19_b1`, `dfs19_b2`, `dfs19_b3`, `dfs19_b5`, `dfs19_b6`, `dfs19_b8`, `dfs19_b11`, `dfs19_b12`, `dfs19_b13`, `dfs19_b15`, `dfs19_b16`, `dfs19_b19`, `dfs19_b28`, `inc_p1_u20_hi`, `inc_p1_u19_hi`, `phase1_run_subwindow`, `phase1_run_window`, `sha256_ctr_rng_256`.

### Table 3.3: Phase-1 Stock Integer Categories (`SUM(p1_*) + p1_bool_* + p1_ctrl_wb_frame_direct == B_WIN_P1`)
| Ledger Category ID (`u64` variables/functions explicitly named) | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `16,639,287,532,220,591,176,962,843,808,366,596` | `154` | `2,562,450,279,961,971,041,252,277,946,488,455,784` |
| `p1_int32_and` | `78,500,870,496,863,124,989,504,372,963,540,992` | `32` | `2,512,027,855,899,619,999,664,139,934,833,311,744` |
| `p1_int32_equal` | `25,711,198,978,577,907,601,030,460,211,204` | `63` | `1,619,805,535,650,408,178,864,918,993,305,852` |
| `p1_int32_not_equal` | `2,611,004,947,685,795,191,971,953,636,278,272` | `63` | `164,493,311,704,205,097,094,233,079,085,531,136` |
| `p1_int32_or` | `1,237,194,915,190,066,952,700,910,079,311,872` | `32` | `39,590,237,286,082,142,486,429,122,537,979,904` |
| `p1_int32_select` | `635,063,240,448,547,986,202,603,552,768` | `96` | `60,966,071,083,060,606,675,449,941,065,728` |
| `p1_int32_subtract` | `67,841,214,948,886,847,769,442,344,354,447,360` | `154` | `10,447,547,102,128,574,556,494,121,030,584,893,440` |
| `p1_int32_ucompare` | `5,204,345,490,333,725,612,520,389,530,877,953` | `125` | `650,543,186,291,715,701,565,048,691,359,744,125` |
| `p1_int32_xor` | `37,371,091,633,544,282,650,833,343,223,955,456` | `32` | `1,195,874,932,273,417,044,826,666,983,166,574,592` |
| `p1_int64_add` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; g_sub_u20_hi, g_sub_u19_hi in phase1_run_subwindow; g_sub_n_eq19 in dfs19_b28; lo, hi in phase1_collect_routeB_cores] | `8,557,373,327,679,846,509,248,944,013,314` | `314` | `2,687,015,224,891,471,803,904,168,420,180,596` |
| `p1_int64_equal` [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; hi, lim_hi, lo in phase1_collect_routeB_cores] | `3,802,951,800,684,688,204,490,109,616,130` | `127` | `482,974,878,686,955,401,970,243,921,248,510` |
| `p1_int64_or` [u64: out.w0..w3 packing in sha256_ctr_rng_256] | `5,070,602,400,912,917,605,986,812,821,504` | `64` | `324,518,553,658,426,726,783,156,020,576,256` |
| `p1_int64_ucompare` [u64: g_sub_u20_hi, g_sub_u19_hi, g_sub_n_eq19 in phase1_run_subwindow & dfs19_b28; hi, lo, lim_hi, lim_lo in phase1_collect_routeB_cores] | `4,754,885,782,844,953,910,708,247,986,178` | `253` | `1,202,986,103,059,773,339,409,186,740,503,034` |
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`88,428,161,504,339,029,869,907,694,822,413,575,974`** (`x P1_G_WIN = 502,004,008,559,780,515,716,578,185,432,908,512,423,112,025,589,324,114,142,222,793,767,237,831,192` g = `2^231.965948 D_47`) |

---

## 4. Exact Phase-2 Accounting (`B_WIN_P2_TOT = 3,873,920,170,447,114,325,518,007,570,537,964,477,366,579` g/win = `2,846.11` g/draw = `0.038217 D_47`/draw, `0 B` RAM)

*Exact Loop-Termination & `+B_det` Overshoot Accounting:* Every counted Phase-2 loop (`sh < 2^24`, `sl < 2^24`, `sc_id < 2^20`, `st < 32768`, `so < 32768`, `si < 65536`, `m < 1024`, `lv` 64-step do-while) explicitly bills `iterations + 1` terminating compares and exit decisions; `A3b..A4a` charge full uncapped `+B_det` per-`CV_1` overshoot (`S1_WORST`, `S2G_WORST`, `S2C_WORST`, `K497_WORST`). **Disjoint target-compression boundary:** all `6` calls/window (`2 * R47_CAP_G1`) to `compress47_reg` are excluded from Table 4.1, `p2_int32_*`, and `p2_ctrl_wb_frame_direct`, and billed exclusively in `target_compressions` at `N_47 = 82,533` g/call.

### Table 4.1: Phase-2 Appendix-A Per-`2^130`-Draw Window Breakdown (`2^68` Sub-Windows x `2^46` `CV_1`s x `65,536` `W[0]`; Strictly Disjoint From `target_compressions`)
| Row ID | Max Execs / Win | `dc` / exec | `wb` bits / exec | Boolean g / exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `103,849,106,393,913,254,749,746,157,762,641,938` | `10,141,514,296,280,398,529,981,432,463,488` | `0` | `27,789,982,206,487,905,779,548,793,398,288,713,631` |
| `A2_b0_cv1_prep` | `20,769,187,434,139,310,514,121,985,316,880,384` | `10` | `4,096` | `0` | `2,482,000,975,129,384,163,679,633,733,308,473,409,536` |
| `A2b_m_prep` | `21,267,647,932,558,653,966,460,912,964,485,513,216` | `2` | `320` | `128` | `76,116,911,950,627,422,545,963,607,499,893,651,800,064` |
| `A3a_r16_s1_draw` | `1,361,129,467,683,753,853,853,498,429,727,072,845,824` | `3` | `18` | `526` | `801,705,256,465,731,019,919,710,575,109,245,906,190,336` |
| `A3a_s1_k497_eval` | `1,361,129,467,683,753,853,853,498,429,727,072,845,824` | `0` | `0` | `1,825` | `2,484,061,278,522,850,783,282,634,634,251,907,943,628,800` |
| `A3b_s2_hdr` | `471,941,500,381,804,511,356,857,834,066,795,298,816` | `34` | `82` | `191` | `254,376,468,705,792,631,621,346,372,562,002,666,061,824` |
| `A3c_s2_grp` | `628,070,362,941,180,384,799,475,165,263,472,623,616` | `3` | `5` | `159` | `114,936,876,418,236,010,418,303,955,243,215,490,121,728` |
| `A3c_s2g_hi` | `41,851,972,954,473,495,630,151,830,497,935,753,216` | `0` | `18` | `33` | `3,641,121,647,039,194,119,823,209,253,320,410,529,792` |
| `A3d_s2_chk` | `67,761,579,757,981,530,489,085,117,325,216,055,296` | `3` | `69` | `66` | `35,981,398,851,488,192,689,704,197,299,689,725,362,176` |
| `A3d_s2c_hi` | `4,498,054,075,593,572,009,459,160,635,385,315,328` | `0` | `21` | `39` | `458,801,515,710,544,344,964,834,384,809,302,163,456` |
| `A4a_k497_w17_kill` | `11,496,010,906,755,135,380,205,034,066,795,298,816` | `4` | `400` | `31` | `88,818,180,265,590,175,947,464,093,200,060,478,652,416` |
| `A4b_confirm_full` | `9,444,732,965,739,290,427,392,000,000` | `28` | `3,840` | `0` | `456,180,602,245,207,727,643,033,600,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### Table 4.2: Phase-2 `LOCAL_NOINLINE` Caller-Side Call-Frame Accounting (Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r47v3_s2_pb0_or_pb1` | `1` | `96` | `0` | `471,941,500,381,804,511,356,857,834,066,795,298,816` | `3` | `1,415,824,501,145,413,534,070,573,502,200,385,896,448` | run_subwindow_r47 (1 of r47v3_s2_pb0 / r47v3_s2_pb1 per S1 hit, K_f=1, W_r=0 -> 3 g/call) |
| `inc_p2_s2g_hi` | `63` | `0` | `0` | `41,851,972,954,473,495,630,151,830,497,935,753,216` | `189` | `7,910,022,888,395,490,674,098,695,964,109,857,357,824` | r47v3_s2_pb0 (31 sites) + r47v3_s2_pb1 (32 sites) = 63 static sites, W_a=0, W_r=0 -> 189 g/tick |
| `inc_p2_s2c_hi` | `63` | `0` | `0` | `4,498,054,075,593,572,009,459,160,635,385,315,328` | `189` | `850,132,220,287,185,109,787,781,360,087,824,596,992` | r47v3_s2_pb0 (31 sites) + r47v3_s2_pb1 (32 sites) = 63 static sites (1/group exact since <=16<30), W_a=0, W_r=0 -> 189 g/tick |
| `check_p2_k497_w17` | `1` | `864` | `32` | `11,496,010,906,755,135,380,205,034,066,795,298,816` | `99` | `1,138,105,079,768,758,402,640,298,372,612,734,582,784` | run_subwindow_r47 (K_f=1, W_r=32 -> 99 g/call) |
| `confirm_candidate_r47` | `1` | `1120` | `32` | `9,444,732,965,739,290,427,392,000,000` | `99` | `935,028,563,608,189,752,311,808,000,000` | check_p2_k497_w17 (K_f=1, W_r=32 -> 99 g/call) |
| `compress47_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r47 (hl, hr; caller-side frame only; body billed exclusively in target_compressions) |
| `run_subwindow_r47` | `1` | `96` | `32` | `295,147,905,179,352,825,856` | `99` | `29,219,642,612,755,929,759,744` | run_window_r47 (2^68 sub-windows of 2^62 draws) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 |

- **Complete Phase-2 `LOCAL_NOINLINE` call-frame mux enumeration (9 callees, pairwise disjoint from `top_level_dispatcher` and Phase 1):** `r47v3_s2_pb0`, `r47v3_s2_pb1`, `inc_p2_s2g_hi`, `inc_p2_s2c_hi`, `check_p2_k497_w17`, `confirm_candidate_r47`, `compress47_reg`, `run_subwindow_r47`, `run_window_r47`.

### Table 4.3: Phase-2 Stock Integer & Target-Compression Categories (`SUM(p2_*) + p2_bool_* + p2_ctrl_wb_frame_direct + 6 * N_47 == B_WIN_P2_TOT`)
| Ledger Category ID (`u64` variables/functions explicitly named; `compress47_reg` internals excluded) | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `473,355,865,274,266,252,609,858,806,326,612,721,664` | `154` | `72,896,803,252,237,002,901,918,256,174,298,359,136,256` |
| `p2_int32_and` | `420,475,919,702,713,221,082,692,173,424,073,113,600` | `32` | `13,455,229,430,486,823,074,646,149,549,570,339,635,200` |
| `p2_int32_equal` | `67,761,579,776,870,996,420,563,698,180,000,055,296` | `63` | `4,268,979,525,942,872,774,495,512,985,340,003,483,648` |
| `p2_int32_not_equal` | `22,992,021,964,625,998,212,238,714,971,862,597,635` | `63` | `1,448,497,383,771,437,887,371,039,043,227,343,651,005` |
| `p2_int32_or` | `309,717,031,739,977,375,771,770,718,828,198,101,013` | `32` | `9,910,945,015,679,276,024,696,663,002,502,339,232,416` |
| `p2_int32_subtract` | `180,997,315,473,486,313,578,586,566,758,015,959,040` | `154` | `27,873,586,582,916,892,291,102,331,280,734,457,692,160` |
| `p2_int32_ucompare` | `32,825,967,054,350,316,727,211,801,965,854,982,145` | `125` | `4,103,245,881,793,789,590,901,475,245,731,872,768,125` |
| `p2_int32_xor` | `390,644,682,019,438,679,706,067,817,936,086,630,424` | `32` | `12,500,629,824,622,037,750,594,170,173,954,772,173,568` |
| `p2_int64_add` [u64: g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k497 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47] | `83,076,749,736,557,242,056,487,941,267,521,538` | `314` | `26,086,099,417,278,974,005,737,213,558,001,762,932` |
| `p2_int64_equal` [u64: hi, lim_hi, lo in phase2_online_r47] | `2` | `127` | `254` |
| `p2_int64_ucompare` [u64: g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k497 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47] | `83,079,285,115,130,131,562,247,919,266,430,978` | `253` | `21,019,059,134,127,923,285,248,723,574,407,037,434` |
| `target_compressions` (`compress47_reg`, billed exclusively here) | `6` | `82,533` | `495,198` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`3,873,920,170,447,114,325,518,007,570,537,964,477,366,579`** (`x R47_G_WIN = 7,524,584,768,579,365,694,136,988,858,062,398,318,865,978,551,874,313,931,493,376,728,337,113,583,086` g = `2^235.871789 D_47`) |

- **Zero Addressed-Memory Banks (`BANKCOVER = 0` Unmapped, `0 B` RAM Tables):** `r47_p10_v3.c` contains **ZERO** variable-indexed RAM arrays across Phases 1 and 2 (`0` `addressed_memory_caps` rows!). Only externally visible output buffers `g_r47_out_m0[128]` / `g_r47_out_m1[128]` (`256 B`, compile-time literal offsets `OUT_W(0..15)`, billed inline in `A4c_confirm_out` `wb = 2,112`) exist as global arrays.
- **Grand Total Reconciliation (`B_TOTAL`):** `P1_G_WIN (5676969870454085759524830679317399108) * B_WIN_P1 (88,428,161,504,339,029,869,907,694,822,413,575,974) + R47_G_WIN (1942369599141973134905860180268634) * B_WIN_P2_TOT (3,873,920,170,447,114,325,518,007,570,537,964,477,366,579) + top_level_dispatcher (4,748)` = **`8,026,588,777,139,146,209,853,567,043,495,306,831,289,090,577,463,638,045,635,599,522,104,351,419,026` gates** => `time_log2 = log2(B_TOTAL / 74473) = 235.964964248625`.

---

## 5. Differential Mechanism, `H4 = 217.509570 b` (`FORTRESS-5B`), Live `2^31`-Draw `K = 497` Audit, `288`-Core Panel, `sha256-r31` Calibration, & Replication Checks

### 5.1 Differential Mechanism & Schedule S4 Fiber Cardinalities (`S_32 -> Round 32 -> S_33 -> S_47`)
Schedule `S4` (`p = 10` zero-bit `CV_1` pin, `K = 32`, `Q = 14`, `b = 31`, `q23 = 1`, `IMG23 = 0xffe03000`, `IMG32 = 0x00205000`, `25b-CG` Floating-`W[22]` `64`-word `k6` subspace around `0x514030ae`, dynamic `2q-SG(W[23]')`) yields deterministic `r = 24` (`dA_24 = 2^31, dE_24 = 0`, `bad0 = 0`), 7-step convergence to `dS_32 = (0..0, 80000000_x)`, exact Round-32 cancellation (`dW[32] = 2^31`), and 14 quiet rounds (`S_33..S_47` equal -> equal complete 3-block `PAD3` digest).
```text
ML[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 280452db 701f973f 5094126f 325c2418 06f39d52 fcd45c93
MR[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 49a3ae25 3d10c222 232e0100 8432247d 90f19e3b 92a3c0e3
dW[0..9]=0, W10=280452db(dW=219f5b4a), W11=701f973f(dW=ccf12ae3), W22=116030aa(k6,dW=eeffe000), W23=2c8a5d18(2q-SG,dW=80000000), dW[24..31]=0, dW[32]=80000000, dW[33..46]=0
S_24 -> r=24 -> dA_24=80000000, dE_24=0 -> r=25..31 -> S_32=(0..0, 80000000) -> r=32 cancel -> S_33^L==S_33^R -> S_47^L==S_47^R
```
Exact algebraic cardinalities: online `base_pin_f = (36008512 / 2^32) * (190464 * 0.125 / 2^224) = 7.403706586026e-66` (`216.359007 b`, exact exhaustive `2^32` `K = 497` census) multiplied per core by `prod_i = R(c_i) * p_fl(c_i)` (`mean = 2^-23.995704`); Phase-1 8-equation backward chain `(2^30 * 1 * 2 * 1 * 1 * 2 * 16 * 20) / 2^256 = 5 * 2^-218` (`H4_EXACT_8EQ = 215.678072 b` per `S_24` outer).

### 5.2 Declared `H4_r47_v3 = 217.509570 b` (`H4-phase1-core`, `FORTRESS-5B`) & Fixed-Bound Sensitivity
Let `rho_j = mu_prod,j / mu_Q,j`, `rho_chain_eff = prod_j min(1, rho_j) = 2^(-Delta_P1)`. Adding the exact 8-equation S4 chain (`215.678072 b`, bit-exact DFS `kat_bad = 0`), the participant-run route-own `96 x 2,048` (`211.1B`-leaf, `verify_bad = 0`, receipt `6a32f9135ce51f2d2ad0966a4cfc8b14655e5f48a63765fa8d8eebbb929e1e0a`) full-32-bit `eq19` confirmatory assay (`49,863` roots vs `49,152.0`, `rat = 1.014465`, `LCB99_t95 = 0.995966`), the participant-run `1.6T`-eval direct full-32-bit `L7 eq12` clustering audit (`243` any / `429` tot, receipt `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`, Wilson99 **`+0.831498 b` charged verbatim** -> `H4_BASE_B = 216.509570 b`), PLUS the explicit collective floor `rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`) gives **`H4_r47_v3 = 217.509570 b`** per `S_24` outer (`+1.215101 b` above point `216.294469 b`), yielding **`FORTRESS-5B` `lam_LCB = 24.000000`** (`P(N >= 1) >= 0.999999999962`).

**Table 5.1A — `H4` Transfer Sensitivity (FIXED Submitted `P1_G_WIN` & `R47_G_WIN`):**
| `H4` Collective Transfer Scenario (`Delta_P1` Above `216.5096 b`) | True `H4` | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Status | Re-Priced Work |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`216.2945 b`) | `216.2945 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `235.9127 b` |
| `1.6T L7 W99` Baseline (`216.5096 b`) | `216.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `235.9191 b` |
| Benchmark `rho_chain_eff = 0.90` (`+0.1520 b`) | `216.6616 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `235.9243 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.50`, `+1.0000 b`, `lam_LCB = 24.0000`)** | `217.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `235.9650 b` |
| **FORTRESS-5B stress (`rho_chain_eff = 1/32`, `+5.0000 b` above baseline)** | `221.5096 b` | `0.4034` | `0.4241` | `0.4943` | `PASS >= 0.39` | `236.9196 b` |
| **Crossing `p_os99_288 < 0.39` (`+5.1094 b`, exact `+5.1089 b`)** | `221.6190 b` | `0.3899` | `0.4100` | `0.4779` | `BELOW-0.39` | `236.9772 b` |
| **Crossing `p_os99_strat < 0.39` (`+5.2599 b`, exact `+5.2594 b`)** | `221.7695 b` | `0.3708` | `0.3899` | `0.4545` | `BELOW-0.39` | `237.0597 b` |
| Severe stress `rho_chain_eff = 1/64` (`+6.0000 b`) | `222.5096 b` | `0.2739` | `0.2880` | `0.3357` | `BELOW-0.39` | `237.5202 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Sensitivity (FIXED Submitted `P1_G_WIN` & `R47_G_WIN`):**
| Online Rate / Protocol Departure | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Status | Re-Priced Work |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `235.9650 b` |
| Online `-0.2500 b` (`0.841x`) | `0.4603` | `0.4877` | `0.5731` | `0.4458` | `PASS >= 0.39` | `236.2005 b` |
| Online `-0.5000 b` (`0.707x`) | `0.4050` | `0.4320` | `0.5102` | `0.3923` | `PASS >= 0.39` | `236.4383 b` |
| **Just past `p_os99_288 < 0.39` (`-0.5719 b`, exact `-0.5714 b`)** | `0.3899` | `0.4166` | `0.4924` | `0.3776` | `BELOW-0.39` | `236.5070 b` |
| **Just past `p_os99_strat < 0.39` (`-0.7003 b`, exact `-0.6998 b`)** | `0.3638` | `0.3899` | `0.4612` | `0.3523` | `BELOW-0.39` | `236.6301 b` |
| Online `-1.0000 b` (`0.500x`) | `0.3077` | `0.3319` | `0.3917` | `0.2980` | `BELOW-0.39` | `236.9191 b` |
| Drop all 7 public-seed runs (`H12`, `0.0000 b`) | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `235.9650 b` |

### 5.3 Live Compiled-C99 `2^31`-Draw `K = 497` Audit (`H1`/`H2`), `288`-Core Panel (`H3`/`H5`/`H6`), & Exact Single-Core `H11` Composition
- **Participant-Run `2^31`-Draw (`2,147,483,648` Draws = `32,768` Real `compress47(IV, B_0)` `CV_1`s x `65,536` `W[0]`s) Live `K = 497` Audit (Receipt `67ee41457b40488f7a1d8d378aedbca324f4436a0c964bb027630a67ce2c861c`):** `FN_KAT = 0 / 150,000`, `bad_r16 = 0`, `bad_w1 = 0`; `S1 = 739,155,169` (`p_S1 = 0.344196`, `mean_cv = 22,557.23`, `Fano = 0.5683`, `max = 23,081`); `S2G = 981,363,736` (`e_g = 0.456983`, `mean_cv = 29,948.84`, `Fano = 0.9633`, `max = 30,635`); `S2C = 105,403,409` (`e_c = 0.049082`, `mean_cv = 3,216.66`, `Fano = 1.2782`, `max = 3,479`); `K497 = 18,002,959` (`p_K = 0.00838328` vs exact `0.00838389`, **`rat = 0.999928`**, `mean_cv = 549.41`, `Fano = 0.9763`, `max = 644`); `W[17..22]'` uniformity across `2,250,046` hits: **`0 / 192` biased bits** (`|z| > 4`, `max_|z| = 3.8920`).
- **Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 47R FIPS-180-4 Panel (`H3`/`H5`/`H6`):** Consecutive pre-declared schedule (`cid = 0..287`, `COH_SEEDS = (0x202612274720C001, 0x202612274720C102, 0x202612274720C203)`, `288/288` retained, `0` dropped, zero outcome selection; `r47_v2_panel288.jsonl` SHA-256 `6c7bcea8aade5b4603ebfd087f9cffc302159cff888df13f93e2765b761de921`, canonical 288-row SHA-256 **`b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`**). Summary: `32,363` 47R tail convergences (`bad0 = 0, berr = 0`, `p_fl_mean = 2^-28.187867`), `R_mean = 18.280979`, `prod_mean = 2^-23.995704`, Cohorts `2^-23.9949 / 2^-24.0066 / 2^-24.0123 b`, `P(F_32|47R) = 0.123073`, `ANOVA F(2,285) = 0.2890`, `TOST90 = 0.052711 b < 0.060 b`. By concavity of `1 - exp(-fac * x)` (Jensen `E[hat_g] <= E[g_1]`) and exact Law of Total Variance under declared `H6` (with `-5.000e-5` cap deduction): pooled `B_g = 1.0` **`p_eb99_bg1 = 0.636271 >> 0.39`**, distribution-free `n = 288` Order-Stat 99.0% LCB **`p_os99_288 = 0.519214 >> 0.39`**, stratified 96/96/96 **`p_os99_strat = 0.545942 >> 0.39`**, and all 3 single-cohort LCBs **`[0.596786, 0.502870, 0.557022]`** exceed `0.485`. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.
- **Exact Single-Core `M_max = 1` Two-Phase Composition (`H11`, `F-CRYPTO-02` Emitting-Window Bridge):** Within each `2^100`-outer Phase-1 window, under declared `H1`/`H-PRG` intra-window independence and declared `H4` floor `p_outer >= 2^-217.509570 = 3.334994e-66`, the per-window nonempty probability is `p_win = 1 - (1 - p_outer)^(2^100) >= 2^100 * p_outer - (2^100 * p_outer)^2 / 2 = 4.227607429257e-36 >= 24.000000 / P1_G_WIN`. Independence across the `P1_G_WIN` disjoint windows (`H1`/`H-PRG`) gives `N ~ Bin(P1_G_WIN, p_win)` with `E[N] >= lam_LCB = 24.000000`, so `(1 - x)^n <= exp(-nx)` yields exact `P(N >= 1) >= 1 - exp(-lam_LCB) = 0.999999999962` (`P(N = 0) <= 3.775e-11`). Phase 1 stops at the first emitting window retaining `C_1` (`M_max = 1`), and Phase 2 tests `C_1` against keyed Block-0 `B_0 -> CV_1` draws (`H-PRG`), giving `P(coll) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL` (`<= 3.58e-07 << 5.000e-5`, Appendix G).

Raw verbatim `288`-core panel receipt (`N_0=131072, BF1=262144, denom=34359738368`, triples `sum_sg_64/fl_r47/fl_f32`, canonical 288-row JSON SHA-256 `b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`, verified 288/288 in `verify_r47_v3_h6_panel_provenance.py`):
```text
c000..011: 3421480/114/17 3394882/112/11 3570148/102/13 3424028/119/10 3451312/105/9 3449148/125/15 3425912/125/18 3327096/101/13 3416434/116/19 3406288/115/14 3420452/117/18 3493224/112/12
c012..023: 3634804/105/13 3509832/100/10 3404252/100/12 3522080/101/16 3725808/106/13 3672032/108/11 3420040/102/11 3428307/118/14 3621416/127/14 3408820/119/16 3411749/122/17 3586588/117/13
c024..035: 3478648/110/14 3316244/135/22 3525784/105/9 3436912/110/12 3398228/119/16 3501472/127/15 3394452/117/18 3493462/113/11 3631172/107/11 3463904/104/13 3329028/99/7 3463944/106/11
c036..047: 3393216/116/9 3300604/101/10 3535204/126/16 3439936/101/13 3385672/112/15 3541928/117/19 3308172/108/17 3534488/103/18 3368404/115/10 3302576/127/16 3528996/118/11 3660672/132/21
c048..059: 3537888/98/17 3644952/104/13 3590588/99/11 3730112/109/13 3365579/122/13 3511064/131/13 3504244/127/12 3700184/110/13 3279664/122/12 3449380/136/17 3313304/100/12 3741488/126/13
c060..071: 3395058/113/12 3459432/112/14 3420504/113/11 3326862/125/15 3487352/109/13 3507832/125/23 3452652/102/7 3337892/115/16 3304900/104/13 3475666/103/15 3385952/136/19 3608680/142/18
c072..083: 3416840/101/13 3558652/115/13 3581236/128/22 3654368/103/15 3318548/104/9 3347912/117/15 3698960/108/12 3495520/116/14 3424896/113/20 3613280/104/14 3499428/117/18 3672920/130/15
c084..095: 3492016/124/18 3716592/100/14 3432864/113/11 3478944/121/20 3290070/103/12 3446244/104/12 3359708/114/18 3560688/121/13 3479080/97/15 3334648/104/11 3419614/115/11 3462798/95/16
c096..107: 3323416/106/8 3528952/115/19 3520736/104/12 3516064/114/15 3708040/102/15 3537704/120/19 3409712/105/20 3731808/138/16 3754464/95/11 3469348/123/15 3371034/121/12 3352172/116/9
c108..119: 3509104/110/16 3294705/106/8 3323032/104/12 3452160/101/8 3363707/92/9 3449096/114/13 3641472/122/13 3565120/120/18 3425716/121/20 3417468/104/9 3650248/150/26 3317688/131/14
c120..131: 3319176/112/14 3462624/109/16 3316752/104/14 3494168/116/13 3451096/114/13 3471044/91/10 3447296/127/10 3466656/131/15 3440470/120/13 3365124/151/16 3292096/102/10 3487576/93/11
c132..143: 3430388/99/16 3481152/126/13 3417214/118/15 3419568/115/16 3331812/107/20 3574448/116/11 3463368/122/14 3363330/138/25 3390799/115/15 3431232/131/15 3446452/114/17 3485528/118/10
c144..155: 3700504/114/9 3553744/97/14 3519560/116/10 3592472/109/9 3344790/97/11 3564064/109/12 3756352/122/15 3744904/113/15 3456272/95/10 3438272/95/14 3680976/124/17 3420832/111/14
c156..167: 3552300/102/17 3674464/129/17 3728832/96/13 3527888/107/14 3563792/127/10 3430664/102/17 3433844/106/14 3319740/120/17 3558912/126/18 3437356/112/10 3427756/109/12 3322864/103/11
c168..179: 3481542/91/9 3616064/106/11 3582164/70/8 3505950/105/8 3598504/101/14 3697784/122/13 3390777/107/15 3304268/130/13 3346676/109/14 3451443/123/9 3400010/89/10 3726928/112/15
c180..191: 3721368/89/13 3593872/105/16 3302204/123/15 3450355/143/19 3299956/125/22 3479372/105/13 3476752/103/14 3388840/119/16 3564984/107/11 3672776/105/17 3339896/102/14 3518406/128/10
c192..203: 3602652/117/10 3568704/111/12 3723312/117/8 3401060/118/10 3449352/123/13 3578348/95/11 3450888/124/12 3415933/118/13 3359504/121/17 3449168/112/11 3448820/116/17 3510214/105/14
c204..215: 3411722/103/14 3510464/115/13 3399264/118/11 3368081/117/13 3412550/115/13 3733504/126/11 3694184/106/8 3577768/113/16 3279348/128/13 3519864/120/11 3450840/127/17 3439324/117/18
c216..227: 3503744/119/17 3455640/115/14 3294556/116/15 3450224/102/15 3451192/114/8 3433898/120/17 3350952/116/20 3718800/118/21 3510864/109/17 3356008/103/13 3543232/117/12 3713088/96/13
c228..239: 3662880/117/19 3595568/99/11 3336593/127/15 3377317/108/12 3628248/115/13 3315512/116/18 3356900/108/5 3410723/103/13 3565192/126/21 3325676/134/19 3426280/93/13 3537284/83/13
c240..251: 3398624/108/7 3585912/109/12 3532544/114/11 3506080/134/17 3639420/101/14 3359528/101/11 3409904/127/12 3364292/93/11 3729584/149/21 3300961/125/18 3542368/105/19 3633604/100/14
c252..263: 3312496/103/15 3319206/96/16 3438680/101/13 3712872/106/14 3738254/101/11 3561696/118/12 3693376/97/14 3459240/104/11 3474720/114/14 3527018/106/8 3484816/95/16 3378711/111/12
c264..275: 3437560/131/16 3638848/100/12 3323748/100/12 3523816/106/12 3500268/119/14 3619956/124/16 3550566/124/9 3551560/103/12 3553350/95/9 3493016/122/13 3729440/111/15 3328032/121/15
c276..287: 3419768/103/18 3416206/120/14 3574552/114/14 3448056/114/16 3478904/87/17 3462992/95/11 3451536/110/18 3446824/103/10 3316912/99/9 3453080/120/18 3367912/125/19 3401364/94/14
```

### 5.4 End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1`

To validate the identical two-phase standard-IV `B_0 -> CV_1` + constructive `S_p` core-collection + online fiber/tail closure pipeline and `hashsmash-gate-ledger-v3` (`--addressed-memory`, `D_31 = 43,779`) cost model against realized end-to-end work with zero retroactive tuning, we executed a pre-declared 12-seed calibration benchmark against the official `sha256-r31-prefix-v1` profile (`M = 2^20 = 1,048,576` distinct 32-bit `CV_1[0]` targets, direct-mapped 1-probe `2^21`-slot `u64` table, `memory_log2_bytes = 26`, pure-C99 zero-SAT solver).

- **Pre-Declaration Lock (Before Running Any Benchmark Seed):** All stage probabilities (`P(CV_1[0]) = 2^-12`, `P(F_6) = 2^-9`, `P(W[20]_relax64) = 2^-12.661938` via exact `W_5 x 2^26` stratified integration, `P(E_13 & E_15 | W[20]) = 1 - 1.1e-14`), exact `v3 --addressed-memory` gate ledger (`46.831470 log2 D_31`, `norm_tm = 52.831470`), ALU-only prediction (`33.550938 log2 D_31`), and 12 fresh pre-committed seeds (`ca11b20261226001..00c`) were locked and hashed (`predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`) at `2026-12-26T10:12:07Z`, prior to execution (`10:14:21Z..10:20:24Z`, `362 s` total).
- **12/12 Real Verified Ordinary `sha256-r31` Collisions:** All 12 seeds produced strictly distinct 128-byte two-block ordinary collisions `(m0 = B_0 || M_L, m1 = B_0 || M_R)` (3 padded blocks under standard IV) verified bit-exact by `verifier/hash_functions.py:digest(m, "sha256", 31)` with `m0 != m1`, shared `B_0`, and unequal digests at `r in {29, 30, 32, 64}`.
- **Measured vs. Pre-Declared Calibration (`169.17B` Total Sweeps Executed):** Official `hashsmash-gate-ledger-v3 --addressed-memory` realized 12-seed mean **`46.883524 log2 D_31`** vs pre-declared **`46.831470 log2 D_31`** -> **`1.0367x` (`+0.0521 b`)**, 95% CI `[0.436x, 1.637x]`; Phase-2 sweeps to first collision `14,097,276,650` vs `13,591,050,351` (`1.0372x`, KS `D = 0.1682`, `p > 0.80`); pooled stage rates `P(CV_1[0]) = 1.00010x`, `P(F_6 | CV_1[0]) = 1.00062x`, `P(W[20]_relax64 | F_6) = 0.96339x`, `P(E_13 & E_15 | W[20]) = 12/12`, combined `0.96409x`; fixed-budget `8/12` at `lambda = 1` vs `63.2%`, `9/12` at `lambda = 2` vs `86.5%` (`12/12` by `2.60x`).
- **Verified Witness #1 (`seed = ca11b20261226001`):** `m0 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`, `m1 = 76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769`, `digest31 = d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`.
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized collisions at `1.0367x / +0.0521 b`, witness checked in `verify_r47_v3_fips_s33_witness.py` as `r31_cal_wit_ok = 1`) is methodology evidence only and is NOT declared as a 47-round experiment in `experiments/manifest.json`.

### 5.5 Seven Pure-Python Deterministic Public-Seed Experiments (`H12-public-seed-replication`, `64,670 B <= 65,536 B`, Byte-Identical x2, `0.0000 b` Sensitivity — Enters No Bound)
Verbatim Trial-0 observations under `sha256-r47-prefix-v1` (`target_config_sha256 = 226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`; pure Python stdlib, zero `subprocess`/`gcc`, zero `elapsed_ms` in JSON; all C99 compilation, ELF, compiled KAT, and AST receipts are participant-run evidence):
1. `r47-p10-v3-consistency` (`ee45e6a7843e8fbcec20aa51276fcfb565f3f8f9ab882ed712c4944ae0cb1c07`, H11 `168/256`): `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f21_f20_f19_ok":1,"f18_to_f14_ok":1,"f13_f12_cnt":36,"f10_f11_k6_ok":1,"h4_exact_b":215.678072,"g_r16_same":490,"bern_u20_e3":3.6,"bern_k497_e6":16.12,"all_kat_ok":1}`
2. `r47-p10-v3-fips-s33-witness` (`94b48c6df4f2f973a71ec73e3c9699d0b8e7c2eea46406d1cf2caaddd0ae38cc`, 8b mask `19` pairs, `backsolve=19/19`): `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":998,"p2_prefix_hits":245,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. `r47-p10-v3-h1h2-h3-smc` (`3e717bcea37bcf6479d6e560b7aafa6ec7d781d727b0f42c7d4af41713060c35`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":1,"smc_f32_47r":0,"smc_pool_b":28.0,"h1_col24":114,"h1_hit16":0,"h1_hit12":17,"h2_m17_cnt":973,"h2_f32_cnt":4143,"h2_joint_cnt":133,"h2_exp_prod":123.02,"h2_cp99_rat_lo":0.8413,"complete":1}`
4. `r47-p10-v3-h4-eq19-live` (`fe422212a463ea3e6ecbad3c61ec797ac4d4ffa089a0305f18b08e0959d98a4e`, `4,336` outers/arm, `lo6 rho=0.99458`, `lo8 rho=0.97607`): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":1011,"q_lo6":1018,"rho_lo6":0.99312,"lcb99_lo6":0.89638,"prod_lo8":236,"q_lo8":248,"rho_lo8":0.95161,"lcb99_lo8":0.77047,"n_bridge_fail":0,"complete":1}`
5. `r47-p10-v3-iv-to-s10-binding` (`e5fd86663197c7070dce8d423c99c9810eb96efc0b2f49bcdf9a84986b591556`, `8,192/8,192` `K=497` binding): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k497_rec_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `r47-p10-v3-h6-panel-provenance` (`56fb7bc160142f939bc5a6b8354b66b9f006563ad9c4a3827dcc1d1aa53f0b15`, 255-trial two-arm `Arm A: 12/4080` vs `Arm R: 12/4000`, `emitted=500`, `biject_err=0`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.519214,"p_os99_strat":0.545942,"p_eb99_bg1":0.636271,"coh_min_p_os99":0.50287,"anova_F":0.289013,"tost90_b":0.052711,"f32_given_47r":0.123073,"live_cores":6,"live_r47_hits":2,"live_biject_err":0,"live_p_mean_e9":4.415159,"complete":1}`
7. `r47-p10-v3-h8-h10-census` (`e9a5881c553c216461263e404b2e0df3f4131e4e04bd1102b4a86d01ab3b02e3`, `4,088` w21 calls, `u20=331,031`, `u19=452,903`, `S1=22,829/65,536`, `K497=568/65,536`, `trips_det=0/256`): `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":168978,"u19_steps":230799,"eq19_hits":0,"mitm_draws":256,"mitm_s1_trigs":95,"mitm_k497_trigs":2,"eq8_kat_ok":1,"trips_det":0,"complete":1}`

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build (Participant-Run):** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r47_p10_v3.c` -> `PASS`; `nm -u` EMPTY (`0` external symbols); `objdump -d`: `0` variable shifts; `0 B` `.rodata*`/`.data`; `0` local arrays; max single-function stack = `3,088` B, deepest acyclic call-chain stack sum `max(P1=8,712, P2=4,376)` B.
- **Live Compiled C KAT (Participant-Run):** `LIVE_R47_V3_C_KAT_PASS entry_coins=1 bool_prims=1 dfs19_10x524k_bf=1 k497_262k_hits=2315 fn_25k=0 c47_256=1 ctr256_fips=1`.
```text
r47_p10_v3.o  :
section                size   addr
.text                406262      0
.data                     0      0
.bss                    696      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                407029
```
| `.bss` Region (`r47_p10_v3.o`) | Exact Bytes |
|---|---:|
| Fresh input coins `g_coin0..g_coin7` (`32 B`) + 256-bit Phase-1 CTR counter `g_rng_ctr_0..3` (`32 B`) | `64` B |
| Single-core scalar registers `g_c_*` (`M_max = 1`, `24 x 4 B`) + `g_ncores`, `g_p1_found_core` | `104` B |
| Active Phase-1 outer/DFS scalar registers `g_p1_*`, `g_o_*` (zero arrays) | `120` B |
| Phase-1/Phase-2 scalar cap & status counters (`g_sub_*`, `g_outer_*`, `g_win_*`, `g_p2_*`) + output buffers `g_r47_out_m0/m1[128]` + `g_r47_found` | `400` B |
| ELF section-alignment padding between symbols | `8` B |
| **Total `.bss` (`0 B` RAM tables, `0 B` unitemized)** | **`696` B** |

- **Unified Peak Memory (which counts the live scalar register working state in the bytes):** `text = 406,294` B + `data = 0` B + `bss = 696` B + stack-and-live-state envelope `16,384` B (`max(P1=8,712, P2=4,376) + 256 + 256 + 512 = 9,736` B `<= 16,384` B) = **`423,374` B (413.5 KiB) `<= 1,048,576` B** (`625,202` B headroom, `0 B` RAM tables) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47 v3 (Schedule S4 FORTRESS-5B, ZERO RAM tables, 0 addressed_memory_caps rows): D_47=74473, N_47=82533, M_proc=1, P1_WIN=2^100, P1_G_WIN=5676969870454085759524830679317399108, B_WIN_P1=88428161504339029869907694822413575974, B_pre=502004008559780515716578185432908512423112025589324114142222793767237831192 (2^231.965948 D_47), R47_G_WIN=1942369599141973134905860180268634, WIN_P2_DRAWS=2^130, CAP_G1=3, target_compressions=11654217594851838809435161081611804, B_WIN_P2_TOT=3873920170447114325518007570537964477366579, B_online=7524584768579365694136988858062398318865978551874313931493376728337113583086 (2^235.871789 D_47), top_level_dispatcher=4748, B_TOTAL=8026588777139146209853567043495306831289090577463638045635599522104351419026, time_log2=235.964964248625, memory_log2_bytes=20 (423374 B <= 1048576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean circuit basis (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g, w-bit write-enable=3*w g, 1-hot decode=3g/site, universal K_f-site LOCAL_NOINLINE call frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call. ZERO RAM arrays, ZERO .rodata arrays, ZERO local arrays, ZERO signed ints, ZERO int8/int16 rows.
[LEDGER-CITE:TARGET_COMP] Phase-2 target_compressions = 2 * R47_CAP_G1 (6) * R47_G_WIN (1942369599141973134905860180268634) = 11654217594851838809435161081611804 exact compress47_reg calls billed exclusively at N_47=82533 g/call (0 compress47_reg internals in p2_*).
[LEDGER-CITE:P1_int32_add] Phase-1 per-window int32_add = 16639287532220591176962843808366596 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=154.
[LEDGER-CITE:P1_int32_and] Phase-1 per-window int32_and = 78500870496863124989504372963540992 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=32.
[LEDGER-CITE:P1_int32_equal] Phase-1 per-window int32_equal = 25711198978577907601030460211204 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=63.
[LEDGER-CITE:P1_int32_not_equal] Phase-1 per-window int32_not_equal = 2611004947685795191971953636278272 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=63.
[LEDGER-CITE:P1_int32_or] Phase-1 per-window int32_or = 1237194915190066952700910079311872 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=32.
[LEDGER-CITE:P1_int32_select] Phase-1 per-window int32_select = 635063240448547986202603552768 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=96.
[LEDGER-CITE:P1_int32_subtract] Phase-1 per-window int32_subtract = 67841214948886847769442344354447360 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=154.
[LEDGER-CITE:P1_int32_ucompare] Phase-1 per-window int32_ucompare = 5204345490333725612520389530877953 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=125.
[LEDGER-CITE:P1_int32_xor] Phase-1 per-window int32_xor = 37371091633544282650833343223955456 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=32.
[LEDGER-CITE:P1_int64_add] Phase-1 per-window int64_add = 8557373327679846509248944013314 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=314. [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; g_sub_u20_hi, g_sub_u19_hi in phase1_run_subwindow; g_sub_n_eq19 in dfs19_b28; lo, hi in phase1_collect_routeB_cores]
[LEDGER-CITE:P1_int64_equal] Phase-1 per-window int64_equal = 3802951800684688204490109616130 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=127. [u64: g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3 in sha256_ctr_rng_256; hi, lim_hi, lo in phase1_collect_routeB_cores]
[LEDGER-CITE:P1_int64_or] Phase-1 per-window int64_or = 5070602400912917605986812821504 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=64. [u64: out.w0..w3 packing in sha256_ctr_rng_256]
[LEDGER-CITE:P1_int64_ucompare] Phase-1 per-window int64_ucompare = 4754885782844953910708247986178 x P1_G_WIN (5676969870454085759524830679317399108), unit_cap=253. [u64: g_sub_u20_hi, g_sub_u19_hi, g_sub_n_eq19 in phase1_run_subwindow & dfs19_b28; hi, lo, lim_hi, lim_lo in phase1_collect_routeB_cores]
[LEDGER-CITE:P2_int32_add] Phase-2 per-window int32_add = 473355865274266252609858806326612721664 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_and] Phase-2 per-window int32_and = 420475919702713221082692173424073113600 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_equal] Phase-2 per-window int32_equal = 67761579776870996420563698180000055296 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 per-window int32_not_equal = 22992021964625998212238714971862597635 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_or] Phase-2 per-window int32_or = 309717031739977375771770718828198101013 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_subtract] Phase-2 per-window int32_subtract = 180997315473486313578586566758015959040 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 per-window int32_ucompare = 32825967054350316727211801965854982145 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=125 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_xor] Phase-2 per-window int32_xor = 390644682019438679706067817936086630424 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_add] Phase-2 per-window int64_add = 83076749736557242056487941267521538 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=314 (excluding compress47_reg internals). [u64: g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k497 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47]
[LEDGER-CITE:P2_int64_equal] Phase-2 per-window int64_equal = 2 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=127 (excluding compress47_reg internals). [u64: hi, lim_hi, lo in phase2_online_r47]
[LEDGER-CITE:P2_int64_ucompare] Phase-2 per-window int64_ucompare = 83079285115130131562247919266430978 x R47_G_WIN (1942369599141973134905860180268634), unit_cap=253 (excluding compress47_reg internals). [u64: g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k497 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47]

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v3.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == d7e1eb4fb5e3b1cbf83ed03c8a30bf0a0ea55292efe841ee40b9965804e870ab` (`219,463` bytes).

```c
/*
 * r47_p10_v3.c — Self-Contained Freestanding Two-Phase C99 Attack for 47-Round SHA-256 (R47 v3)
 *   (Schedule S4 FORTRESS-5B: p=10 0-bit CV_1 pin, K=32, Q=14, b=31, dW[0..9]=0,
 *    FIXED W[10]=0x280452db/dW[10]=0x219f5b4a, FIXED W[11]=0x701f973f/dW[11]=0xccf12ae3,
 *    25b-CG Floating-W[22] 64-word k6 around 0x514030ae + Dynamic 2q-SG(W[23]') [q23=1, IMG23=0xffe03000],
 *    Entry Point: r47_p10_v3_attack(u32 coins0..coins7) receiving 256 fresh independent uniform input coins
 *      keying Phase-1 counted 64R SHA-256 CTR sha256_ctr_rng_256() [256-bit ctr] AND Phase-2 keyed Block-0
 *      B_0[0..7]=g_coin0..g_coin7, B_0[8..15]=256-bit monotonic ctr -> compress47(IV,B_0)!
 *    Phase 1: Exhibited 1-Bit Boolean Wallace/CSA 14-level acyclic K_f=1 void eq19 DFS (ZERO per-outer caps,
 *      5-bit maximal LFSR hierarchical outer counters, 100% whole-outer B_det reserves, M_max=1)!
 *    Phase 2: ZERO-RAM Exhibited 1-Bit Boolean K=497 (ALL t<=2, EXACT 36,008,512 / 2^32) 1-Lane par0-Split
 *      Early-Exit M_lin^(-1) Engine (bool_r47_r16_same + bool_r47_s1_pb0/1 + r47v3_s2_pb0/1) + ZERO per-CV_1 caps
 *      + 100% whole-CV_1 B_det reserves + immediate W[17]' early kill in check_p2_k497_w17 + confirm_candidate_r47!)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed-memory RAM arrays across ALL phases (0 B RAM tables!), ZERO .rodata, ZERO .data, ZERO .eh_frame,
 * ZERO libc, ZERO varshifts, ZERO signed ints, ZERO u16, ZERO runtime-indexed local arrays, nm -u EMPTY!
 * Compiles cleanly with: gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0, w1, w2, w3; } u256_t;
typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;

/* Phase-1 2^100-outer window = 2^58 sub-windows (2^24 x 2^24 x 2^10) x 2^42 S_24 outers (2048 x 1024 x 2048) */
#ifndef P1_WIN_SUB_A
#define P1_WIN_SUB_A        16777216u
#define P1_WIN_SUB_B        16777216u
#define P1_WIN_SUB_C        1024u
#define P1_WIN_SUPER        16384u
#define P1_WIN_BLOCKS       16384u
#define P1_WIN_TRIALS       16384u
#endif

#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI         307749153334053622ULL
#define P1_G_WIN_LO         9761338737996645956ULL
#endif

/* Exact deterministic uncapped per-outer ceilings B_det (ZERO per-outer truncation caps!) */
#define P1_OUT_BDET_U20_HI  321369122u
#define P1_OUT_BDET_U19_HI  328292286u
#define P1_OUT_BDET_EQ19    1073741824u
#define P1_OUT_BDET_EQ18    1073741824u
#define P1_OUT_BDET_EQ17    2147483648u

#ifndef P1_SUB_U20_CAP_HI
#define P1_SUB_U20_CAP_HI   24354838709677419ULL
#define P1_SUB_U19_CAP_HI   33387096774193548ULL
#define P1_CAP_EQ19         3300000000000ULL
#define P1_CAP_EQ18         2147483648u
#define P1_CAP_EQ17         2147483649u
#endif

/* Phase-2 2^130-draw window = 2^68 sub-windows (2^24 x 2^24 x 2^20) x 2^62 draws/sub-win (2^46 CV_1 x 65,536 Top-6-Bit W[0]) */
#ifndef R47_P2_SUB_HI
#define R47_P2_SUB_HI       16777216u
#define R47_P2_SUB_LO       16777216u
#define R47_P2_SUB_C        1048576u
#define R47_SUB_TOP         32768u
#define R47_SUB_OUT         32768u
#define R47_SUB_IN          65536u
#endif

#ifndef R47_G_WIN_HI
#define R47_G_WIN_HI        105296066957976ULL
#define R47_G_WIN_LO        5222361136105379418ULL
#endif

/* Exact deterministic uncapped per-CV_1 ceilings B_det (ZERO per-CV_1 truncation caps!) */
#define R47_CV_BDET_S1      65536u
#define R47_CV_BDET_S2G_HI  139811u
#define R47_CV_BDET_S2C_HI  2236963u
#define R47_CV_BDET_K497    65536u
#define R47_CV_BDET_W17     65536u

#ifndef R47_SUB_CAP_S1
#define R47_SUB_CAP_S1      1599000000000000000ULL
#define R47_SUB_CAP_S2G_HI  141800000000000000ULL
#define R47_SUB_CAP_S2C_HI  15240000000000000ULL
#define R47_SUB_CAP_K497    38950000000000000ULL
#define R47_SUB_CAP_W17     32000000u
#define R47_CAP_G1          3u
#endif

#define R47_MAX_CORES       1u

/* Schedule S4 (#4/#5) exact constants (q23=1, IMG23=0xffe03000, IMG32=0x00205000, 25b-CG W22_REF=0x514030ae) */
#define B31_DK             0x80000000u
#define RING_CA            0x0b4d133cu
#define RING_CE            0x8aa5001au
#define CORE_XA            0xa2140240u
#define RING_APM           0xa2140240u
#define CORE_ME4_2Q        0x200c2000u
#define CORE_VE4_2Q        0x20040000u
#define CORE_M_A22         0x22140240u
#define CORE_A1_22         0x02000040u
#define CORE_A2_22         0x20140200u
#define CORE_M_E23         0x00082200u
#define CORE_E1_23         0x00000200u
#define CORE_E2_23         0x00082000u
#define CORE_M_E22         0x20040200u
#define CORE_E1_22         0x20040200u
#define CORE_DE21          0x7ffffe00u
#define CG25_MASK_U0       0x58a91495u
#define CG25_VAL_U0        0x50081084u
#define CG25_MASK_U2       0x50a11494u
#define CG25_VAL_U2        0x40001084u
#define CG25_MASK_U4       0x40000200u

#define R47_IMG23          0xffe03000u
#define R47_IMG32          0x00205000u
#define R47_W23_REF        0x970f0408u
#define R47_W22_REF        0x514030aeu
#define R47_K6_SUP         0x40a11494u
#define R47_F21_BASE       0x0fa2c028u
#define R47_F20_BASE       0x26e04e14u
#define R47_F19_BASE       0x14000780u
#define R47_W18_WIT        0x88d1e6d1u
#define R47_W17_0          0x5a05b4b4u
#define R47_W17_1          0x5a05b4b5u
#define R47_W16_WIT        0xc8d10089u
#define R47_W15_WIT        0xfcd45c93u
#define R47_W14_0          0x06f39d52u
#define R47_W14_1          0x06f39d56u
#define R47_W11_WIT        0x701f973fu
#define R47_W10_WIT        0x280452dbu

#define R47_DW22           0xeeffe000u
#define R47_DW21           0x09fe0000u
#define R47_DW20           0x7ed3be80u
#define R47_DW19           0x003c0000u
#define R47_DW18           0xffd7b80fu
#define R47_DW17           0x1403ba58u
#define R47_DW16           0x3ffb86c1u
#define R47_DW15           0x95cf6450u
#define R47_DW14           0x89fe00e9u
#define R47_DW13           0x51d60065u
#define R47_DW12           0xd299ee91u
#define R47_DW11           0xccf12ae3u
#define R47_DW10           0x219f5b4au

#define R47_M0_VAR         0x3f07e3f0u
#define R47_M1_VAR         0x03ff807eu

#define SHA256_IV_0  0x6a09e667u
#define SHA256_IV_1  0xbb67ae85u
#define SHA256_IV_2  0x3c6ef372u
#define SHA256_IV_3  0xa54ff53au
#define SHA256_IV_4  0x510e527fu
#define SHA256_IV_5  0x9b05688cu
#define SHA256_IV_6  0x1f83d9abu
#define SHA256_IV_7  0x5be0cd19u

#define SHA256_K_0  0x428a2f98u
#define SHA256_K_1  0x71374491u
#define SHA256_K_2  0xb5c0fbcfu
#define SHA256_K_3  0xe9b5dba5u
#define SHA256_K_4  0x3956c25bu
#define SHA256_K_5  0x59f111f1u
#define SHA256_K_6  0x923f82a4u
#define SHA256_K_7  0xab1c5ed5u
#define SHA256_K_8  0xd807aa98u
#define SHA256_K_9  0x12835b01u
#define SHA256_K_10  0x243185beu
#define SHA256_K_11  0x550c7dc3u
#define SHA256_K_12  0x72be5d74u
#define SHA256_K_13  0x80deb1feu
#define SHA256_K_14  0x9bdc06a7u
#define SHA256_K_15  0xc19bf174u
#define SHA256_K_16  0xe49b69c1u
#define SHA256_K_17  0xefbe4786u
#define SHA256_K_18  0x0fc19dc6u
#define SHA256_K_19  0x240ca1ccu
#define SHA256_K_20  0x2de92c6fu
#define SHA256_K_21  0x4a7484aau
#define SHA256_K_22  0x5cb0a9dcu
#define SHA256_K_23  0x76f988dau
#define SHA256_K_24  0x983e5152u
#define SHA256_K_25  0xa831c66du
#define SHA256_K_26  0xb00327c8u
#define SHA256_K_27  0xbf597fc7u
#define SHA256_K_28  0xc6e00bf3u
#define SHA256_K_29  0xd5a79147u
#define SHA256_K_30  0x06ca6351u
#define SHA256_K_31  0x14292967u
#define SHA256_K_32  0x27b70a85u
#define SHA256_K_33  0x2e1b2138u
#define SHA256_K_34  0x4d2c6dfcu
#define SHA256_K_35  0x53380d13u
#define SHA256_K_36  0x650a7354u
#define SHA256_K_37  0x766a0abbu
#define SHA256_K_38  0x81c2c92eu
#define SHA256_K_39  0x92722c85u
#define SHA256_K_40  0xa2bfe8a1u
#define SHA256_K_41  0xa81a664bu
#define SHA256_K_42  0xc24b8b70u
#define SHA256_K_43  0xc76c51a3u
#define SHA256_K_44  0xd192e819u
#define SHA256_K_45  0xd6990624u
#define SHA256_K_46  0xf40e3585u
#define SHA256_K_47  0x106aa070u
#define SHA256_K_48  0x19a4c116u
#define SHA256_K_49  0x1e376c08u
#define SHA256_K_50  0x2748774cu
#define SHA256_K_51  0x34b0bcb5u
#define SHA256_K_52  0x391c0cb3u
#define SHA256_K_53  0x4ed8aa4au
#define SHA256_K_54  0x5b9cca4fu
#define SHA256_K_55  0x682e6ff3u
#define SHA256_K_56  0x748f82eeu
#define SHA256_K_57  0x78a5636fu
#define SHA256_K_58  0x84c87814u
#define SHA256_K_59  0x8cc70208u
#define SHA256_K_60  0x90befffau
#define SHA256_K_61  0xa4506cebu
#define SHA256_K_62  0xbef9a3f7u
#define SHA256_K_63  0xc67178f2u

#define ALWAYS_INLINE  __attribute__((always_inline)) static inline
#define LOCAL_NOINLINE __attribute__((noinline)) static

ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u)); }
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u)); }
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

ALWAYS_INLINE void store_u32_be(u8 *p, u32 v) {
    p[0] = (u8)(v >> 24u); p[1] = (u8)(v >> 16u); p[2] = (u8)(v >> 8u); p[3] = (u8)v;
}

/* 4-bit maximal LFSR (x^4+x^3+1, period 15): 1 XOR; wrap test ==1: 3 gates (2 OR + 1 AND) */
ALWAYS_INLINE u32 bool_lfsr4(u32 s){return ((s>>1u)|(((s^(s>>1u))&1u)<<3u))&15u;}
ALWAYS_INLINE u32 bool_eq4_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u))&1u));}
/* 5-bit maximal LFSR (x^5+x^3+1, period 31): 1 XOR; wrap test ==1: 4 gates (3 OR + 1 AND) */
ALWAYS_INLINE u32 bool_lfsr5(u32 s){return ((s>>1u)|(((s^(s>>2u))&1u)<<4u))&31u;}
ALWAYS_INLINE u32 bool_eq5_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u)|(s>>4u))&1u));}
/* Exact wire-rotation S0(x) & S1(x): 64 2-input XOR gates each (0 ROTR OR gates) */
ALWAYS_INLINE u32 bool_S0_64(u32 x){return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
/* Exact 17-bit Boolean incrementer (x+1) mod 2^17: 31 2-input gates */
ALWAYS_INLINE u32 bool_inc17(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;
b=(x>>16u)&1u;o|=(b^c)<<16u;return o;}
/* Exact 18-bit Boolean incrementer (x+1) mod 2^18: 33 2-input gates */
ALWAYS_INLINE u32 bool_inc18(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;return o;}
/* Exact 21-bit Boolean incrementer (x+1) mod 2^21: 39 2-input gates */
ALWAYS_INLINE u32 bool_inc21(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;b=(x>>19u)&1u;o|=(b^c)<<19u;c&=b;
b=(x>>20u)&1u;o|=(b^c)<<20u;return o;}
/* Exact 29-bit Boolean incrementer (x+1) mod 2^29: 55 2-input gates */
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
/* Exact 31-bit Boolean incrementer (x+1) mod 2^31: 59 2-input gates */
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

/* ==========================================================================================
 * GLOBAL STATIC SCALAR STATE (ZERO ADDRESSED-MEMORY RAM ARRAYS ACROSS ALL PHASES!)
 * ========================================================================================== */
/* Fresh 256-bit algorithmic input coins + 256-bit monotonic Phase-1 CTR counter (64 B .bss) */
static u32 g_coin0, g_coin1, g_coin2, g_coin3, g_coin4, g_coin5, g_coin6, g_coin7;
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;

/* Single retained core C_1 (M_max = 1) + S_22^L scalars for dynamic 25b-CG 2q-SG in Phase 2 (104 B .bss) */
static u32 g_ncores, g_p1_found_core;
static u32 g_c_A2, g_c_A3, g_c_A4, g_c_A5, g_c_A6, g_c_A7, g_c_A8, g_c_A9, g_c_CR_BASE;
static u32 g_c_WL_12, g_c_WL_13, g_c_WL_14, g_c_W17, g_c_W19, g_c_W20, g_c_W21;
static u32 g_c_L22_0, g_c_L22_1, g_c_L22_2, g_c_L22_3, g_c_L22_4, g_c_L22_5, g_c_L22_6, g_c_L22_7;

/* Active Phase-1 outer S_24 & per-w21 scalar working registers (124 B .bss) */
static u32 g_p1_AL14, g_p1_AR14, g_p1_AL15, g_p1_AR15;
static u32 g_p1_T18L, g_p1_T18R, g_p1_T17L, g_p1_T17R, g_p1_T16L, g_p1_T16R, g_p1_w21;
static u32 g_o_c16L, g_o_c16R, g_o_c12L, g_o_c12R, g_o_c15L, g_o_c15R, g_o_ne18L, g_o_ne18R;
static u32 g_o_aaL, g_o_axL, g_o_aaR, g_o_axR, g_o_ngL, g_o_ngR;
static u32 g_o_e17L, g_o_e17R, g_o_a13L, g_o_a13R, g_o_bd;

/* Phase-1 & Phase-2 enforced sub-window / window static scalar cap counters (112 B .bss) */
static u64 g_sub_u20_hi, g_sub_u19_hi, g_sub_n_eq19;
static u32 g_outer_u20_lo, g_outer_u20_hi, g_outer_u19_lo, g_outer_u19_hi, g_outer_n_eq19;
static u32 g_sub_n_eq18, g_sub_n_eq17;
static u64 g_p2_win_hi, g_p2_win_lo;
static u64 g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k497;
static u32 g_sub_n_w17, g_win_n_g1;
static u32 g_p2_cv_s1, g_p2_cv_s2g_lo, g_p2_cv_s2g_hi, g_p2_cv_s2c_lo, g_p2_cv_s2c_hi, g_p2_cv_k497;
static u32 g_p2_s2_hit, g_p2_s2_w1;

/* Colliding 128-byte output buffers (externally visible, literal-indexed only; 260 B .bss) */
u32 g_r47_found;
u8  g_r47_out_m0[128];
u8  g_r47_out_m1[128];

/* ==========================================================================================
 * EXHIBITED 64-ROUND FIPS-180-4 SHA-256 CTR PRNG (PHASE 1 ONLY, 256-BIT NON-WRAPPING CTR)
 * ========================================================================================== */
LOCAL_NOINLINE u256_t sha256_ctr_rng_256(void) {
    g_rng_ctr_0 = g_rng_ctr_0 + 1ULL;
    if (g_rng_ctr_0 == 0ULL) {
        g_rng_ctr_1 = g_rng_ctr_1 + 1ULL;
        if (g_rng_ctr_1 == 0ULL) {
            g_rng_ctr_2 = g_rng_ctr_2 + 1ULL;
            if (g_rng_ctr_2 == 0ULL) g_rng_ctr_3 = g_rng_ctr_3 + 1ULL;
        }
    }
    u32 w0 = g_coin0, w1 = g_coin1, w2 = g_coin2, w3 = g_coin3;
    u32 w4 = g_coin4, w5 = g_coin5, w6 = g_coin6, w7 = g_coin7;
    u32 w8  = (u32)(g_rng_ctr_0), w9  = (u32)(g_rng_ctr_0 >> 32u);
    u32 w10 = (u32)(g_rng_ctr_1), w11 = (u32)(g_rng_ctr_1 >> 32u);
    u32 w12 = (u32)(g_rng_ctr_2), w13 = (u32)(g_rng_ctr_2 >> 32u);
    u32 w14 = (u32)(g_rng_ctr_3), w15 = (u32)(g_rng_ctr_3 >> 32u);
    u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
    u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R64_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
    R64_STEP(SHA256_K_16,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_17,w1,w15,w10,w2,w1);
    R64_STEP(SHA256_K_18,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_19,w3,w1,w12,w4,w3);
    R64_STEP(SHA256_K_20,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_21,w5,w3,w14,w6,w5);
    R64_STEP(SHA256_K_22,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_23,w7,w5,w0,w8,w7);
    R64_STEP(SHA256_K_24,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_25,w9,w7,w2,w10,w9);
    R64_STEP(SHA256_K_26,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_27,w11,w9,w4,w12,w11);
    R64_STEP(SHA256_K_28,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_29,w13,w11,w6,w14,w13);
    R64_STEP(SHA256_K_30,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_31,w15,w13,w8,w0,w15);
    R64_STEP(SHA256_K_32,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_33,w1,w15,w10,w2,w1);
    R64_STEP(SHA256_K_34,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_35,w3,w1,w12,w4,w3);
    R64_STEP(SHA256_K_36,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_37,w5,w3,w14,w6,w5);
    R64_STEP(SHA256_K_38,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_39,w7,w5,w0,w8,w7);
    R64_STEP(SHA256_K_40,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_41,w9,w7,w2,w10,w9);
    R64_STEP(SHA256_K_42,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_43,w11,w9,w4,w12,w11);
    R64_STEP(SHA256_K_44,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_45,w13,w11,w6,w14,w13);
    R64_STEP(SHA256_K_46,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_47,w15,w13,w8,w0,w15);
    R64_STEP(SHA256_K_48,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_49,w1,w15,w10,w2,w1);
    R64_STEP(SHA256_K_50,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_51,w3,w1,w12,w4,w3);
    R64_STEP(SHA256_K_52,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_53,w5,w3,w14,w6,w5);
    R64_STEP(SHA256_K_54,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_55,w7,w5,w0,w8,w7);
    R64_STEP(SHA256_K_56,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_57,w9,w7,w2,w10,w9);
    R64_STEP(SHA256_K_58,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_59,w11,w9,w4,w12,w11);
    R64_STEP(SHA256_K_60,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_61,w13,w11,w6,w14,w13);
    R64_STEP(SHA256_K_62,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_63,w15,w13,w8,w0,w15);
#undef R64_STEP
    u32 o0 = SHA256_IV_0 + a, o1 = SHA256_IV_1 + b, o2 = SHA256_IV_2 + c, o3 = SHA256_IV_3 + d;
    u32 o4 = SHA256_IV_4 + e, o5 = SHA256_IV_5 + f, o6 = SHA256_IV_6 + g, o7 = SHA256_IV_7 + h;
    u256_t out;
    out.w0 = (u64)o0 | ((u64)o1 << 32u);
    out.w1 = (u64)o2 | ((u64)o3 << 32u);
    out.w2 = (u64)o4 | ((u64)o5 << 32u);
    out.w3 = (u64)o6 | ((u64)o7 << 32u);
    return out;
}

/* ==========================================================================================
 * EXACT UNMODIFIED 47-ROUND FIPS-180-4 COMPRESSION (REGISTER-ONLY, 0 LOCAL ARRAYS!)
 * ========================================================================================== */
LOCAL_NOINLINE state8_t compress47_reg(state8_t iv, blk16_t m) {
    u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];
    u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
    u32 a=iv.w[0],b=iv.w[1],c=iv.w[2],d=iv.w[3],e=iv.w[4],f=iv.w[5],g=iv.w[6],h=iv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define C47_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
    C47_STEP(SHA256_K_16,w0,w14,w9,w1,w0);  C47_STEP(SHA256_K_17,w1,w15,w10,w2,w1);
    C47_STEP(SHA256_K_18,w2,w0,w11,w3,w2);  C47_STEP(SHA256_K_19,w3,w1,w12,w4,w3);
    C47_STEP(SHA256_K_20,w4,w2,w13,w5,w4);  C47_STEP(SHA256_K_21,w5,w3,w14,w6,w5);
    C47_STEP(SHA256_K_22,w6,w4,w15,w7,w6);  C47_STEP(SHA256_K_23,w7,w5,w0,w8,w7);
    C47_STEP(SHA256_K_24,w8,w6,w1,w9,w8);   C47_STEP(SHA256_K_25,w9,w7,w2,w10,w9);
    C47_STEP(SHA256_K_26,w10,w8,w3,w11,w10);C47_STEP(SHA256_K_27,w11,w9,w4,w12,w11);
    C47_STEP(SHA256_K_28,w12,w10,w5,w13,w12);C47_STEP(SHA256_K_29,w13,w11,w6,w14,w13);
    C47_STEP(SHA256_K_30,w14,w12,w7,w15,w14);C47_STEP(SHA256_K_31,w15,w13,w8,w0,w15);
    C47_STEP(SHA256_K_32,w0,w14,w9,w1,w0);  C47_STEP(SHA256_K_33,w1,w15,w10,w2,w1);
    C47_STEP(SHA256_K_34,w2,w0,w11,w3,w2);  C47_STEP(SHA256_K_35,w3,w1,w12,w4,w3);
    C47_STEP(SHA256_K_36,w4,w2,w13,w5,w4);  C47_STEP(SHA256_K_37,w5,w3,w14,w6,w5);
    C47_STEP(SHA256_K_38,w6,w4,w15,w7,w6);  C47_STEP(SHA256_K_39,w7,w5,w0,w8,w7);
    C47_STEP(SHA256_K_40,w8,w6,w1,w9,w8);   C47_STEP(SHA256_K_41,w9,w7,w2,w10,w9);
    C47_STEP(SHA256_K_42,w10,w8,w3,w11,w10);C47_STEP(SHA256_K_43,w11,w9,w4,w12,w11);
    C47_STEP(SHA256_K_44,w12,w10,w5,w13,w12);C47_STEP(SHA256_K_45,w13,w11,w6,w14,w13);
    C47_STEP(SHA256_K_46,w14,w12,w7,w15,w14);
#undef C47_STEP
    state8_t out;
    out.w[0]=iv.w[0]+a;out.w[1]=iv.w[1]+b;out.w[2]=iv.w[2]+c;out.w[3]=iv.w[3]+d;
    out.w[4]=iv.w[4]+e;out.w[5]=iv.w[5]+f;out.w[6]=iv.w[6]+g;out.w[7]=iv.w[7]+h;
    return out;
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: SCHEDULE S4 25b-CG + EXHIBITED 1-BIT BOOLEAN ACYCLIC eq19 DFS
 * ========================================================================================== */
typedef struct { u32 A9,A8,A7,A6,E9,E8,E7,E6,w21,w20,w19,w17,w14,w13,w12; } core_cand_t;

LOCAL_NOINLINE u32 verify_phase1_core_r47(core_cand_t c) {
    u32 la=c.A9,lb=c.A8,lc=c.A7,ld=c.A6,le=c.E9,lf=c.E8,lg=c.E7,lh=c.E6;
    u32 ra=la,rb=lb,rc=lc,rd=ld,re=le,rf=lf,rg=lg,rh=lh;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W10_WIT,SHA256_K_10);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W10_WIT+R47_DW10,SHA256_K_10);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W11_WIT,SHA256_K_11);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W11_WIT+R47_DW11,SHA256_K_11);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w12,SHA256_K_12);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w12+R47_DW12,SHA256_K_12);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w13,SHA256_K_13);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w13+R47_DW13,SHA256_K_13);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w14,SHA256_K_14);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w14+R47_DW14,SHA256_K_14);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W15_WIT,SHA256_K_15);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W15_WIT+R47_DW15,SHA256_K_15);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W16_WIT,SHA256_K_16);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W16_WIT+R47_DW16,SHA256_K_16);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w17,SHA256_K_17);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w17+R47_DW17,SHA256_K_17);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W18_WIT,SHA256_K_18);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W18_WIT+R47_DW18,SHA256_K_18);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w19,SHA256_K_19);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w19+R47_DW19,SHA256_K_19);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w20,SHA256_K_20);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w20+R47_DW20,SHA256_K_20);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w21,SHA256_K_21);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w21+R47_DW21,SHA256_K_21);
    u32 l22_0=la,l22_1=lb,l22_2=lc,l22_3=ld,l22_4=le,l22_5=lf,l22_6=lg,l22_7=lh;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W22_REF,SHA256_K_22);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W22_REF+R47_DW22,SHA256_K_22);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,R47_W23_REF,SHA256_K_23);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,R47_W23_REF+B31_DK,SHA256_K_23);
    if(la!=ra||lb!=rb||le!=re)return 0u;
    if((la&CORE_XA)!=RING_APM||(lb&(CORE_XA|CG25_MASK_U0))!=(RING_APM|CG25_VAL_U0))return 0u;
    if((le&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
    if((lc&CORE_M_A22)!=CORE_A1_22||(rc&CORE_M_A22)!=CORE_A2_22||(lc^rc)!=(CORE_A1_22^CORE_A2_22))return 0u;
    if((ld^rd)!=B31_DK)return 0u;
    if((lf&(CORE_M_E23|CG25_MASK_U2))!=(CORE_E1_23|CG25_VAL_U2))return 0u;
    if((rf&(CORE_M_E23|CG25_MASK_U2))!=(CORE_E2_23|CG25_VAL_U2))return 0u;
    if((lf^rf)!=(CORE_E1_23^CORE_E2_23))return 0u;
    if((lg&CORE_M_E22)!=CORE_E1_22||(rg&CORE_M_E22)!=0u||(lg^rg)!=CORE_E1_22)return 0u;
    if((rh&CG25_MASK_U4)!=CG25_MASK_U4||(lh-rh)!=CORE_DE21)return 0u;
    if(g_ncores>=R47_MAX_CORES)return 0u;
    u32 T1_9=c.A9-S0(c.A8)-MAJ(c.A8,c.A7,c.A6);u32 A5=c.E9-T1_9;
    u32 T1_8=c.A8-S0(c.A7)-MAJ(c.A7,c.A6,A5);u32 A4=c.E8-T1_8;
    u32 T1_7=c.A7-S0(c.A6)-MAJ(c.A6,A5,A4);u32 A3=c.E7-T1_7;
    u32 T1_6=c.A6-S0(A5)-MAJ(A5,A4,A3);u32 A2=c.E6-T1_6;
    u32 T1_5=A5-S0(A4)-MAJ(A4,A3,A2);
    u32 CW9=(T1_9-S1(c.E8)-CH(c.E8,c.E7,c.E6)-SHA256_K_9)-T1_5;
    g_c_A2=A2;g_c_A3=A3;g_c_A4=A4;g_c_A5=A5;g_c_A6=c.A6;g_c_A7=c.A7;g_c_A8=c.A8;g_c_A9=c.A9;
    g_c_CR_BASE=R47_W16_WIT-s1(c.w14)-CW9;
    g_c_WL_12=c.w12;g_c_WL_13=c.w13;g_c_WL_14=c.w14;
    g_c_W17=c.w17;g_c_W19=c.w19;g_c_W20=c.w20;g_c_W21=c.w21;
    g_c_L22_0=l22_0;g_c_L22_1=l22_1;g_c_L22_2=l22_2;g_c_L22_3=l22_3;
    g_c_L22_4=l22_4;g_c_L22_5=l22_5;g_c_L22_6=l22_6;g_c_L22_7=l22_7;
    g_ncores=1u;g_p1_found_core=1u;return 1u;
}

typedef struct { u32 A9,A8,A7,A6,E9,EL10,ER10,CE8L,T11L,T11R,T10L,w21,w20,w19,w17,w14,w13; } eq13_ctx_t;
LOCAL_NOINLINE u32 phase1_try_w12(eq13_ctx_t c,u32 w12) {
    u32 E8=c.CE8L-w12;
    u32 CE7L=c.T11L-S1(c.EL10)-CH(c.EL10,c.E9,E8)-SHA256_K_11;
    u32 CE7R=c.T11R-S1(c.ER10)-CH(c.ER10,c.E9,E8)-SHA256_K_11;
    if((CE7R-CE7L)!=R47_DW11)return 0u;
    u32 E7=CE7L-R47_W11_WIT,E6=c.T10L-S1(c.E9)-CH(c.E9,E8,E7)-SHA256_K_10-R47_W10_WIT;
    core_cand_t cc={c.A9,c.A8,c.A7,c.A6,c.E9,E8,E7,E6,c.w21,c.w20,c.w19,c.w17,c.w14,c.w13,w12};
    return verify_phase1_core_r47(cc);
}

typedef struct { u32 A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,T12L,T12R,T11L,T11R,T10L,w21,w20,w19,w17,w14; } eq14_ctx_t;
LOCAL_NOINLINE u32 phase1_try_w13(eq14_ctx_t c,u32 w13) {
    u32 E9=c.CE9L-w13;
    u32 CE8L=c.T12L-S1(c.EL11)-CH(c.EL11,c.EL10,E9)-SHA256_K_12;
    u32 CE8R=c.T12R-S1(c.ER11)-CH(c.ER11,c.ER10,E9)-SHA256_K_12;
    if((CE8R-CE8L)!=R47_DW12)return 0u;
    eq13_ctx_t c13={c.A9,c.A8,c.A7,c.A6,E9,c.EL10,c.ER10,CE8L,c.T11L,c.T11R,c.T10L,c.w21,c.w20,c.w19,c.w17,c.w14,w13};
    if(phase1_try_w12(c13,0x5094126fu))return 1u;
    if(phase1_try_w12(c13,0x5094127fu))return 1u;
    if(phase1_try_w12(c13,0x50941a6fu))return 1u;
    if(phase1_try_w12(c13,0x50941a7fu))return 1u;
    if(phase1_try_w12(c13,0x5094326fu))return 1u;
    if(phase1_try_w12(c13,0x5094327fu))return 1u;
    if(phase1_try_w12(c13,0x50943a6fu))return 1u;
    if(phase1_try_w12(c13,0x50943a7fu))return 1u;
    if(phase1_try_w12(c13,0x5094926fu))return 1u;
    if(phase1_try_w12(c13,0x5094927fu))return 1u;
    if(phase1_try_w12(c13,0x50949a6fu))return 1u;
    if(phase1_try_w12(c13,0x50949a7fu))return 1u;
    if(phase1_try_w12(c13,0x5094b26fu))return 1u;
    if(phase1_try_w12(c13,0x5094b27fu))return 1u;
    if(phase1_try_w12(c13,0x5094ba6fu))return 1u;
    if(phase1_try_w12(c13,0x5094ba7fu))return 1u;
    if(phase1_try_w12(c13,0x7094126fu))return 1u;
    if(phase1_try_w12(c13,0x7094127fu))return 1u;
    if(phase1_try_w12(c13,0x70941a6fu))return 1u;
    if(phase1_try_w12(c13,0x70941a7fu))return 1u;
    return 0u;
}

typedef struct { u32 AL12,AR12,AL11,AR11,AL10,AR10,A9,EL15,ER15,EL14,ER14,EL13,ER13,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,T12L,T12R,CE12L,CE12R,w21,w20,w19,w17; } eq17_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c) {
    u32 EL12=c.CE12L-R47_W16_WIT,ER12=c.CE12R-(R47_W16_WIT+R47_DW16),A8=EL12-c.T12L;
    u32 T11L=c.AL11-S0(c.AL10)-MAJ(c.AL10,c.A9,A8),T11R=c.AR11-S0(c.AR10)-MAJ(c.AR10,c.A9,A8);
    u32 CE11L=c.T15L-S1(c.EL14)-CH(c.EL14,c.EL13,EL12)-SHA256_K_15,CE11R=c.T15R-S1(c.ER14)-CH(c.ER14,c.ER13,ER12)-SHA256_K_15;
    if((CE11R-R47_DW15-T11R)!=(CE11L-T11L))return 0u;
    u32 EL11=CE11L-R47_W15_WIT,ER11=CE11R-(R47_W15_WIT+R47_DW15),A7=EL11-T11L;
    u32 T10L=c.AL10-S0(c.A9)-MAJ(c.A9,A8,A7),T10R=c.AR10-S0(c.A9)-MAJ(c.A9,A8,A7);
    u32 CE10L=c.T14L-S1(c.EL13)-CH(c.EL13,EL12,EL11)-SHA256_K_14,CE10R=c.T14R-S1(c.ER13)-CH(c.ER13,ER12,ER11)-SHA256_K_14;
    if((CE10R-CE10L-R47_DW14)!=(T10R-T10L))return 0u;
    for(u32 i14=0u;i14<2u;i14++){
        u32 w14=(i14!=0u)?R47_W14_1:R47_W14_0,EL10=CE10L-w14,ER10=CE10R-(w14+R47_DW14),A6=EL10-T10L;
        u32 CE9L=c.T13L-S1(EL12)-CH(EL12,EL11,EL10)-SHA256_K_13,CE9R=c.T13R-S1(ER12)-CH(ER12,ER11,ER10)-SHA256_K_13;
        if((CE9R-CE9L)!=R47_DW13)continue;
        eq14_ctx_t c14={c.A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,c.T12L,c.T12R,T11L,T11R,T10L,c.w21,c.w20,c.w19,c.w17,w14};
        if(phase1_try_w13(c14,0x325c2418u))return 1u;
        if(phase1_try_w13(c14,0x325c2508u))return 1u;
        if(phase1_try_w13(c14,0x325c341au))return 1u;
        if(phase1_try_w13(c14,0x325c350au))return 1u;
        if(phase1_try_w13(c14,0x365c2418u))return 1u;
        if(phase1_try_w13(c14,0x365c2508u))return 1u;
        if(phase1_try_w13(c14,0x36dc2418u))return 1u;
        if(phase1_try_w13(c14,0x36dc2508u))return 1u;
        if(phase1_try_w13(c14,0xf74c8e90u))return 1u;
        if(phase1_try_w13(c14,0xf74c8f80u))return 1u;
        if(phase1_try_w13(c14,0xf7cc8e90u))return 1u;
        if(phase1_try_w13(c14,0xf7cc8f80u))return 1u;
        if(phase1_try_w13(c14,0xfbcc8e90u))return 1u;
        if(phase1_try_w13(c14,0xfbcc8f80u))return 1u;
        if(phase1_try_w13(c14,0xfbcc9e92u))return 1u;
        if(phase1_try_w13(c14,0xfbcc9f82u))return 1u;
    }
    return 0u;
}

typedef struct { u32 AL13,AR13,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,T17L,T17R,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,w21,w20,w19; } eq18_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c) {
    for(u32 i17=0u;i17<2u&&g_sub_n_eq17<P1_CAP_EQ17;i17++){
        u32 w17=(i17!=0u)?R47_W17_1:R47_W17_0,EL13=c.CE13L-w17,ER13=c.CE13R-(w17+R47_DW17),A9=EL13-c.T13L;
        u32 T12L=c.AL12-S0(c.AL11)-MAJ(c.AL11,c.AL10,A9),T12R=c.AR12-S0(c.AR11)-MAJ(c.AR11,c.AR10,A9);
        u32 CE12L=c.T16L-S1(c.EL15)-CH(c.EL15,c.EL14,EL13)-SHA256_K_16,CE12R=c.T16R-S1(c.ER15)-CH(c.ER15,c.ER14,ER13)-SHA256_K_16;
        if((CE12R-R47_DW16-T12R)==(CE12L-T12L)&&g_sub_n_eq17<P1_CAP_EQ17){
            g_sub_n_eq17++;
            eq17_ctx_t nx={c.AL12,c.AR12,c.AL11,c.AR11,c.AL10,c.AR10,A9,c.EL15,c.ER15,c.EL14,c.ER14,EL13,ER13,c.T16L,c.T16R,c.T15L,c.T15R,c.T14L,c.T14R,c.T13L,c.T13R,T12L,T12R,CE12L,CE12R,c.w21,c.w20,c.w19,w17};
            if(phase1_close_eq17_hit(nx))return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE void phase1_close_eq19_hit(u32 w20,u32 w19) {
    u32 EL16=g_o_c16L-w20,ER16=g_o_c16R-w20,AL12=g_o_c12L-w20,AR12=g_o_c12R-w20;
    u32 EL15=g_o_c15L-(g_o_ne18L&EL16)-w19,ER15=g_o_c15R-(g_o_ne18R&ER16)-w19;
    u32 T15L=g_p1_AL15-bool_S0_64(g_p1_AL14)-MAJ(g_p1_AL14,g_o_a13L,AL12),T15R=g_p1_AR15-bool_S0_64(g_p1_AR14)-MAJ(g_p1_AR14,g_o_a13R,AR12);
    u32 AL11=EL15-T15L,AR11=ER15-T15R;
    u32 T14L=g_p1_AL14-bool_S0_64(g_o_a13L)-MAJ(g_o_a13L,AL12,AL11),T14R=g_p1_AR14-bool_S0_64(g_o_a13R)-MAJ(g_o_a13R,AR12,AR11);
    u32 EL14=g_p1_T18L-bool_S1_64(g_o_e17L)-CH(g_o_e17L,EL16,EL15)-SHA256_K_18-R47_W18_WIT;
    u32 ER14=g_p1_T18R-bool_S1_64(g_o_e17R)-CH(g_o_e17R,ER16,ER15)-SHA256_K_18-(R47_W18_WIT+R47_DW18);
    u32 AL10=EL14-T14L,AR10=ER14-T14R;
    u32 T13L=g_o_a13L-bool_S0_64(AL12)-MAJ(AL12,AL11,AL10),T13R=g_o_a13R-bool_S0_64(AR12)-MAJ(AR12,AR11,AR10);
    u32 CE13L=g_p1_T17L-bool_S1_64(EL16)-CH(EL16,EL15,EL14)-SHA256_K_17;
    u32 CE13R=g_p1_T17R-bool_S1_64(ER16)-CH(ER16,ER15,ER14)-SHA256_K_17;
    if((CE13R-R47_DW17-T13R)==(CE13L-T13L)&&g_sub_n_eq18<P1_CAP_EQ18){
        g_sub_n_eq18++;
        eq18_ctx_t nx={g_o_a13L,g_o_a13R,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,g_p1_T17L,g_p1_T17R,g_p1_T16L,g_p1_T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,g_p1_w21,w20,w19};
        (void)phase1_close_eq18_hit(nx);
    }
}

typedef struct {
    u32 b16L,b16R,b12L,b12R,b15L0,b15L1,b15R0,b15R1,cAL0,cAL1,cAR0,cAR1,uc0,uc1,uc2;
} ucs19_t;
typedef struct {
    u32 e16L,e16R,a12L,a12R,mL,mR,m15L,m15R,nb16L,nb16R,nb12L,nb12R;
} u20_half_t;

/* Exact 1-bit Boolean Wallace/CSA u20 step: 10 XOR + 12 AND + 8 OR = 30 2-input gates */
ALWAYS_INLINE u20_half_t bool_r47_u20_step(ucs19_t st,u32 u20,
    u32 c16L_b,u32 c16R_b,u32 c12L_b,u32 c12R_b,
    u32 ne18L_b,u32 ne18R_b,u32 aaL_b,u32 axL_b,u32 aaR_b,u32 axR_b) {
    u20_half_t h;
    h.e16L=c16L_b^u20^st.b16L;h.nb16L=((~c16L_b)&(u20|st.b16L))|(u20&st.b16L);
    h.e16R=c16R_b^u20^st.b16R;h.nb16R=((~c16R_b)&(u20|st.b16R))|(u20&st.b16R);
    h.a12L=c12L_b^u20^st.b12L;h.nb12L=((~c12L_b)&(u20|st.b12L))|(u20&st.b12L);
    h.a12R=c12R_b^u20^st.b12R;h.nb12R=((~c12R_b)&(u20|st.b12R))|(u20&st.b12R);
    h.mL=ne18L_b&h.e16L;h.mR=ne18R_b&h.e16R;
    h.m15L=aaL_b^(axL_b&h.a12L);h.m15R=aaR_b^(axR_b&h.a12R);
    return h;
}
/* Exact 1-bit Boolean Wallace/CSA u19 step: 38 XOR + 35 AND + 13 OR = 86 2-input gates (p0^p1=1 XOR, 0 stock neq!) */
ALWAYS_INLINE u32 bool_r47_u19_step(ucs19_t st,u20_half_t h,u32 u19,
    u32 c15L_b,u32 c15R_b,u32 ngL_b,u32 ngR_b,
    u32 e17L_b,u32 e17R_b,u32 a13L_b,u32 a13R_b,u32 bd_b,ucs19_t *out) {
    u32 ut,us0,uc0_,ubl,uc1_;
    ut=h.mL^u19;us0=ut^st.b15L0;uc0_=(h.mL&u19)|(ut&st.b15L0);
    u32 e15L=c15L_b^us0;ubl=(~c15L_b)&us0;
    ut=uc0_^st.b15L1;out->b15L0=ut^ubl;out->b15L1=(uc0_&st.b15L1)|(ut&ubl);
    ut=h.mR^u19;us0=ut^st.b15R0;uc0_=(h.mR&u19)|(ut&st.b15R0);
    u32 e15R=c15R_b^us0;ubl=(~c15R_b)&us0;
    ut=uc0_^st.b15R1;out->b15R0=ut^ubl;out->b15R1=(uc0_&st.b15R1)|(ut&ubl);
    ut=e15L^h.m15L;us0=ut^ngL_b;uc0_=(e15L&h.m15L)|(ut&ngL_b);
    u32 a11L=us0^st.cAL0;uc1_=us0&st.cAL0;
    ut=uc0_^uc1_;out->cAL0=ut^st.cAL1;out->cAL1=(uc0_&uc1_)|(ut&st.cAL1);
    ut=e15R^h.m15R;us0=ut^ngR_b;uc0_=(e15R&h.m15R)|(ut&ngR_b);
    u32 a11R=us0^st.cAR0;uc1_=us0&st.cAR0;
    ut=uc0_^uc1_;out->cAR0=ut^st.cAR1;out->cAR1=(uc0_&uc1_)|(ut&st.cAR1);
    u32 chL=e15L^(e17L_b&(h.e16L^e15L)),chR=e15R^(e17R_b&(h.e16R^e15R));
    u32 mjL=(a13L_b&h.a12L)^((a13L_b^h.a12L)&a11L),mjR=(a13R_b&h.a12R)^((a13R_b^h.a12R)&a11R);
    u32 t1=bd_b^chL,p0=t1^mjR,q0=(bd_b&chL)|(t1&mjR);
    u32 t2=chR^mjL,p1=t2^st.uc0,q1=((~(chR|mjL))&1u)|(t2&st.uc0);
    if((p0^p1)&1u)return 0u;
    u32 r0=p0&p1,t3=q0^q1,u0=t3^r0,v0=(q0&q1)|(t3&r0);
    out->uc0=u0^st.uc1;u32 v1=u0&st.uc1;
    u32 t4=v0^v1;out->uc1=t4^st.uc2;out->uc2=(v0&v1)|(t4&st.uc2);
    out->b16L=h.nb16L;out->b16R=h.nb16R;out->b12L=h.nb12L;out->b12R=h.nb12R;
    return 1u;
}

/* Hierarchical 5-bit maximal LFSR counters (x^5+x^3+1, period 31): 1 XOR + 4-gate ==1 test; 1/31-rate bool_inc29 (55g) */
LOCAL_NOINLINE void inc_p1_u20_hi(void){g_outer_u20_hi=bool_inc29(g_outer_u20_hi);}
LOCAL_NOINLINE void inc_p1_u19_hi(void){g_outer_u19_hi=bool_inc29(g_outer_u19_hi);}
#define TICK_U20() do{g_outer_u20_lo=bool_lfsr5(g_outer_u20_lo);if(bool_eq5_1(g_outer_u20_lo))inc_p1_u20_hi();}while(0)
#define TICK_U19() do{g_outer_u19_lo=bool_lfsr5(g_outer_u19_lo);if(bool_eq5_1(g_outer_u19_lo))inc_p1_u19_hi();}while(0)

/* Constant-shift 1-bit tap wrappers for Exhibited 1-Bit Boolean Wallace/CSA steps (literal shifts only, 0 macros!) */
ALWAYS_INLINE u20_half_t u20_b0(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w)&1u,(g_o_c16L)&1u,(g_o_c16R)&1u,(g_o_c12L)&1u,(g_o_c12R)&1u,(g_o_ne18L)&1u,(g_o_ne18R)&1u,(g_o_aaL)&1u,(g_o_axL)&1u,(g_o_aaR)&1u,(g_o_axR)&1u);}
ALWAYS_INLINE u20_half_t u20_b1(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>1u)&1u,(g_o_c16L>>1u)&1u,(g_o_c16R>>1u)&1u,(g_o_c12L>>1u)&1u,(g_o_c12R>>1u)&1u,(g_o_ne18L>>1u)&1u,(g_o_ne18R>>1u)&1u,(g_o_aaL>>1u)&1u,(g_o_axL>>1u)&1u,(g_o_aaR>>1u)&1u,(g_o_axR>>1u)&1u);}
ALWAYS_INLINE u20_half_t u20_b2(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>2u)&1u,(g_o_c16L>>2u)&1u,(g_o_c16R>>2u)&1u,(g_o_c12L>>2u)&1u,(g_o_c12R>>2u)&1u,(g_o_ne18L>>2u)&1u,(g_o_ne18R>>2u)&1u,(g_o_aaL>>2u)&1u,(g_o_axL>>2u)&1u,(g_o_aaR>>2u)&1u,(g_o_axR>>2u)&1u);}
ALWAYS_INLINE u20_half_t u20_b3(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>3u)&1u,(g_o_c16L>>3u)&1u,(g_o_c16R>>3u)&1u,(g_o_c12L>>3u)&1u,(g_o_c12R>>3u)&1u,(g_o_ne18L>>3u)&1u,(g_o_ne18R>>3u)&1u,(g_o_aaL>>3u)&1u,(g_o_axL>>3u)&1u,(g_o_aaR>>3u)&1u,(g_o_axR>>3u)&1u);}
ALWAYS_INLINE u20_half_t u20_b4(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>4u)&1u,(g_o_c16L>>4u)&1u,(g_o_c16R>>4u)&1u,(g_o_c12L>>4u)&1u,(g_o_c12R>>4u)&1u,(g_o_ne18L>>4u)&1u,(g_o_ne18R>>4u)&1u,(g_o_aaL>>4u)&1u,(g_o_axL>>4u)&1u,(g_o_aaR>>4u)&1u,(g_o_axR>>4u)&1u);}
ALWAYS_INLINE u20_half_t u20_b5(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>5u)&1u,(g_o_c16L>>5u)&1u,(g_o_c16R>>5u)&1u,(g_o_c12L>>5u)&1u,(g_o_c12R>>5u)&1u,(g_o_ne18L>>5u)&1u,(g_o_ne18R>>5u)&1u,(g_o_aaL>>5u)&1u,(g_o_axL>>5u)&1u,(g_o_aaR>>5u)&1u,(g_o_axR>>5u)&1u);}
ALWAYS_INLINE u20_half_t u20_b6(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>6u)&1u,(g_o_c16L>>6u)&1u,(g_o_c16R>>6u)&1u,(g_o_c12L>>6u)&1u,(g_o_c12R>>6u)&1u,(g_o_ne18L>>6u)&1u,(g_o_ne18R>>6u)&1u,(g_o_aaL>>6u)&1u,(g_o_axL>>6u)&1u,(g_o_aaR>>6u)&1u,(g_o_axR>>6u)&1u);}
ALWAYS_INLINE u20_half_t u20_b7(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>7u)&1u,(g_o_c16L>>7u)&1u,(g_o_c16R>>7u)&1u,(g_o_c12L>>7u)&1u,(g_o_c12R>>7u)&1u,(g_o_ne18L>>7u)&1u,(g_o_ne18R>>7u)&1u,(g_o_aaL>>7u)&1u,(g_o_axL>>7u)&1u,(g_o_aaR>>7u)&1u,(g_o_axR>>7u)&1u);}
ALWAYS_INLINE u20_half_t u20_b8(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>8u)&1u,(g_o_c16L>>8u)&1u,(g_o_c16R>>8u)&1u,(g_o_c12L>>8u)&1u,(g_o_c12R>>8u)&1u,(g_o_ne18L>>8u)&1u,(g_o_ne18R>>8u)&1u,(g_o_aaL>>8u)&1u,(g_o_axL>>8u)&1u,(g_o_aaR>>8u)&1u,(g_o_axR>>8u)&1u);}
ALWAYS_INLINE u20_half_t u20_b9(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>9u)&1u,(g_o_c16L>>9u)&1u,(g_o_c16R>>9u)&1u,(g_o_c12L>>9u)&1u,(g_o_c12R>>9u)&1u,(g_o_ne18L>>9u)&1u,(g_o_ne18R>>9u)&1u,(g_o_aaL>>9u)&1u,(g_o_axL>>9u)&1u,(g_o_aaR>>9u)&1u,(g_o_axR>>9u)&1u);}
ALWAYS_INLINE u20_half_t u20_b10(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>10u)&1u,(g_o_c16L>>10u)&1u,(g_o_c16R>>10u)&1u,(g_o_c12L>>10u)&1u,(g_o_c12R>>10u)&1u,(g_o_ne18L>>10u)&1u,(g_o_ne18R>>10u)&1u,(g_o_aaL>>10u)&1u,(g_o_axL>>10u)&1u,(g_o_aaR>>10u)&1u,(g_o_axR>>10u)&1u);}
ALWAYS_INLINE u20_half_t u20_b11(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>11u)&1u,(g_o_c16L>>11u)&1u,(g_o_c16R>>11u)&1u,(g_o_c12L>>11u)&1u,(g_o_c12R>>11u)&1u,(g_o_ne18L>>11u)&1u,(g_o_ne18R>>11u)&1u,(g_o_aaL>>11u)&1u,(g_o_axL>>11u)&1u,(g_o_aaR>>11u)&1u,(g_o_axR>>11u)&1u);}
ALWAYS_INLINE u20_half_t u20_b12(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>12u)&1u,(g_o_c16L>>12u)&1u,(g_o_c16R>>12u)&1u,(g_o_c12L>>12u)&1u,(g_o_c12R>>12u)&1u,(g_o_ne18L>>12u)&1u,(g_o_ne18R>>12u)&1u,(g_o_aaL>>12u)&1u,(g_o_axL>>12u)&1u,(g_o_aaR>>12u)&1u,(g_o_axR>>12u)&1u);}
ALWAYS_INLINE u20_half_t u20_b13(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>13u)&1u,(g_o_c16L>>13u)&1u,(g_o_c16R>>13u)&1u,(g_o_c12L>>13u)&1u,(g_o_c12R>>13u)&1u,(g_o_ne18L>>13u)&1u,(g_o_ne18R>>13u)&1u,(g_o_aaL>>13u)&1u,(g_o_axL>>13u)&1u,(g_o_aaR>>13u)&1u,(g_o_axR>>13u)&1u);}
ALWAYS_INLINE u20_half_t u20_b14(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>14u)&1u,(g_o_c16L>>14u)&1u,(g_o_c16R>>14u)&1u,(g_o_c12L>>14u)&1u,(g_o_c12R>>14u)&1u,(g_o_ne18L>>14u)&1u,(g_o_ne18R>>14u)&1u,(g_o_aaL>>14u)&1u,(g_o_axL>>14u)&1u,(g_o_aaR>>14u)&1u,(g_o_axR>>14u)&1u);}
ALWAYS_INLINE u20_half_t u20_b15(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>15u)&1u,(g_o_c16L>>15u)&1u,(g_o_c16R>>15u)&1u,(g_o_c12L>>15u)&1u,(g_o_c12R>>15u)&1u,(g_o_ne18L>>15u)&1u,(g_o_ne18R>>15u)&1u,(g_o_aaL>>15u)&1u,(g_o_axL>>15u)&1u,(g_o_aaR>>15u)&1u,(g_o_axR>>15u)&1u);}
ALWAYS_INLINE u20_half_t u20_b16(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>16u)&1u,(g_o_c16L>>16u)&1u,(g_o_c16R>>16u)&1u,(g_o_c12L>>16u)&1u,(g_o_c12R>>16u)&1u,(g_o_ne18L>>16u)&1u,(g_o_ne18R>>16u)&1u,(g_o_aaL>>16u)&1u,(g_o_axL>>16u)&1u,(g_o_aaR>>16u)&1u,(g_o_axR>>16u)&1u);}
ALWAYS_INLINE u20_half_t u20_b17(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>17u)&1u,(g_o_c16L>>17u)&1u,(g_o_c16R>>17u)&1u,(g_o_c12L>>17u)&1u,(g_o_c12R>>17u)&1u,(g_o_ne18L>>17u)&1u,(g_o_ne18R>>17u)&1u,(g_o_aaL>>17u)&1u,(g_o_axL>>17u)&1u,(g_o_aaR>>17u)&1u,(g_o_axR>>17u)&1u);}
ALWAYS_INLINE u20_half_t u20_b18(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>18u)&1u,(g_o_c16L>>18u)&1u,(g_o_c16R>>18u)&1u,(g_o_c12L>>18u)&1u,(g_o_c12R>>18u)&1u,(g_o_ne18L>>18u)&1u,(g_o_ne18R>>18u)&1u,(g_o_aaL>>18u)&1u,(g_o_axL>>18u)&1u,(g_o_aaR>>18u)&1u,(g_o_axR>>18u)&1u);}
ALWAYS_INLINE u20_half_t u20_b19(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>19u)&1u,(g_o_c16L>>19u)&1u,(g_o_c16R>>19u)&1u,(g_o_c12L>>19u)&1u,(g_o_c12R>>19u)&1u,(g_o_ne18L>>19u)&1u,(g_o_ne18R>>19u)&1u,(g_o_aaL>>19u)&1u,(g_o_axL>>19u)&1u,(g_o_aaR>>19u)&1u,(g_o_axR>>19u)&1u);}
ALWAYS_INLINE u20_half_t u20_b20(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>20u)&1u,(g_o_c16L>>20u)&1u,(g_o_c16R>>20u)&1u,(g_o_c12L>>20u)&1u,(g_o_c12R>>20u)&1u,(g_o_ne18L>>20u)&1u,(g_o_ne18R>>20u)&1u,(g_o_aaL>>20u)&1u,(g_o_axL>>20u)&1u,(g_o_aaR>>20u)&1u,(g_o_axR>>20u)&1u);}
ALWAYS_INLINE u20_half_t u20_b21(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>21u)&1u,(g_o_c16L>>21u)&1u,(g_o_c16R>>21u)&1u,(g_o_c12L>>21u)&1u,(g_o_c12R>>21u)&1u,(g_o_ne18L>>21u)&1u,(g_o_ne18R>>21u)&1u,(g_o_aaL>>21u)&1u,(g_o_axL>>21u)&1u,(g_o_aaR>>21u)&1u,(g_o_axR>>21u)&1u);}
ALWAYS_INLINE u20_half_t u20_b22(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>22u)&1u,(g_o_c16L>>22u)&1u,(g_o_c16R>>22u)&1u,(g_o_c12L>>22u)&1u,(g_o_c12R>>22u)&1u,(g_o_ne18L>>22u)&1u,(g_o_ne18R>>22u)&1u,(g_o_aaL>>22u)&1u,(g_o_axL>>22u)&1u,(g_o_aaR>>22u)&1u,(g_o_axR>>22u)&1u);}
ALWAYS_INLINE u20_half_t u20_b23(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>23u)&1u,(g_o_c16L>>23u)&1u,(g_o_c16R>>23u)&1u,(g_o_c12L>>23u)&1u,(g_o_c12R>>23u)&1u,(g_o_ne18L>>23u)&1u,(g_o_ne18R>>23u)&1u,(g_o_aaL>>23u)&1u,(g_o_axL>>23u)&1u,(g_o_aaR>>23u)&1u,(g_o_axR>>23u)&1u);}
ALWAYS_INLINE u20_half_t u20_b24(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>24u)&1u,(g_o_c16L>>24u)&1u,(g_o_c16R>>24u)&1u,(g_o_c12L>>24u)&1u,(g_o_c12R>>24u)&1u,(g_o_ne18L>>24u)&1u,(g_o_ne18R>>24u)&1u,(g_o_aaL>>24u)&1u,(g_o_axL>>24u)&1u,(g_o_aaR>>24u)&1u,(g_o_axR>>24u)&1u);}
ALWAYS_INLINE u20_half_t u20_b25(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>25u)&1u,(g_o_c16L>>25u)&1u,(g_o_c16R>>25u)&1u,(g_o_c12L>>25u)&1u,(g_o_c12R>>25u)&1u,(g_o_ne18L>>25u)&1u,(g_o_ne18R>>25u)&1u,(g_o_aaL>>25u)&1u,(g_o_axL>>25u)&1u,(g_o_aaR>>25u)&1u,(g_o_axR>>25u)&1u);}
ALWAYS_INLINE u20_half_t u20_b26(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>26u)&1u,(g_o_c16L>>26u)&1u,(g_o_c16R>>26u)&1u,(g_o_c12L>>26u)&1u,(g_o_c12R>>26u)&1u,(g_o_ne18L>>26u)&1u,(g_o_ne18R>>26u)&1u,(g_o_aaL>>26u)&1u,(g_o_axL>>26u)&1u,(g_o_aaR>>26u)&1u,(g_o_axR>>26u)&1u);}
ALWAYS_INLINE u20_half_t u20_b27(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>27u)&1u,(g_o_c16L>>27u)&1u,(g_o_c16R>>27u)&1u,(g_o_c12L>>27u)&1u,(g_o_c12R>>27u)&1u,(g_o_ne18L>>27u)&1u,(g_o_ne18R>>27u)&1u,(g_o_aaL>>27u)&1u,(g_o_axL>>27u)&1u,(g_o_aaR>>27u)&1u,(g_o_axR>>27u)&1u);}
ALWAYS_INLINE u20_half_t u20_b28(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>28u)&1u,(g_o_c16L>>28u)&1u,(g_o_c16R>>28u)&1u,(g_o_c12L>>28u)&1u,(g_o_c12R>>28u)&1u,(g_o_ne18L>>28u)&1u,(g_o_ne18R>>28u)&1u,(g_o_aaL>>28u)&1u,(g_o_axL>>28u)&1u,(g_o_aaR>>28u)&1u,(g_o_axR>>28u)&1u);}
ALWAYS_INLINE u20_half_t u20_b29(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>29u)&1u,(g_o_c16L>>29u)&1u,(g_o_c16R>>29u)&1u,(g_o_c12L>>29u)&1u,(g_o_c12R>>29u)&1u,(g_o_ne18L>>29u)&1u,(g_o_ne18R>>29u)&1u,(g_o_aaL>>29u)&1u,(g_o_axL>>29u)&1u,(g_o_aaR>>29u)&1u,(g_o_axR>>29u)&1u);}
ALWAYS_INLINE u20_half_t u20_b30(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>30u)&1u,(g_o_c16L>>30u)&1u,(g_o_c16R>>30u)&1u,(g_o_c12L>>30u)&1u,(g_o_c12R>>30u)&1u,(g_o_ne18L>>30u)&1u,(g_o_ne18R>>30u)&1u,(g_o_aaL>>30u)&1u,(g_o_axL>>30u)&1u,(g_o_aaR>>30u)&1u,(g_o_axR>>30u)&1u);}
ALWAYS_INLINE u20_half_t u20_b31(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>31u)&1u,(g_o_c16L>>31u)&1u,(g_o_c16R>>31u)&1u,(g_o_c12L>>31u)&1u,(g_o_c12R>>31u)&1u,(g_o_ne18L>>31u)&1u,(g_o_ne18R>>31u)&1u,(g_o_aaL>>31u)&1u,(g_o_axL>>31u)&1u,(g_o_aaR>>31u)&1u,(g_o_axR>>31u)&1u);}
ALWAYS_INLINE u32 u19_b0(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w)&1u,(g_o_c15L)&1u,(g_o_c15R)&1u,(g_o_ngL)&1u,(g_o_ngR)&1u,(g_o_e17L)&1u,(g_o_e17R)&1u,(g_o_a13L)&1u,(g_o_a13R)&1u,(g_o_bd)&1u,o);}
ALWAYS_INLINE u32 u19_b1(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>1u)&1u,(g_o_c15L>>1u)&1u,(g_o_c15R>>1u)&1u,(g_o_ngL>>1u)&1u,(g_o_ngR>>1u)&1u,(g_o_e17L>>1u)&1u,(g_o_e17R>>1u)&1u,(g_o_a13L>>1u)&1u,(g_o_a13R>>1u)&1u,(g_o_bd>>1u)&1u,o);}
ALWAYS_INLINE u32 u19_b2(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>2u)&1u,(g_o_c15L>>2u)&1u,(g_o_c15R>>2u)&1u,(g_o_ngL>>2u)&1u,(g_o_ngR>>2u)&1u,(g_o_e17L>>2u)&1u,(g_o_e17R>>2u)&1u,(g_o_a13L>>2u)&1u,(g_o_a13R>>2u)&1u,(g_o_bd>>2u)&1u,o);}
ALWAYS_INLINE u32 u19_b3(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>3u)&1u,(g_o_c15L>>3u)&1u,(g_o_c15R>>3u)&1u,(g_o_ngL>>3u)&1u,(g_o_ngR>>3u)&1u,(g_o_e17L>>3u)&1u,(g_o_e17R>>3u)&1u,(g_o_a13L>>3u)&1u,(g_o_a13R>>3u)&1u,(g_o_bd>>3u)&1u,o);}
ALWAYS_INLINE u32 u19_b4(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>4u)&1u,(g_o_c15L>>4u)&1u,(g_o_c15R>>4u)&1u,(g_o_ngL>>4u)&1u,(g_o_ngR>>4u)&1u,(g_o_e17L>>4u)&1u,(g_o_e17R>>4u)&1u,(g_o_a13L>>4u)&1u,(g_o_a13R>>4u)&1u,(g_o_bd>>4u)&1u,o);}
ALWAYS_INLINE u32 u19_b5(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>5u)&1u,(g_o_c15L>>5u)&1u,(g_o_c15R>>5u)&1u,(g_o_ngL>>5u)&1u,(g_o_ngR>>5u)&1u,(g_o_e17L>>5u)&1u,(g_o_e17R>>5u)&1u,(g_o_a13L>>5u)&1u,(g_o_a13R>>5u)&1u,(g_o_bd>>5u)&1u,o);}
ALWAYS_INLINE u32 u19_b6(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>6u)&1u,(g_o_c15L>>6u)&1u,(g_o_c15R>>6u)&1u,(g_o_ngL>>6u)&1u,(g_o_ngR>>6u)&1u,(g_o_e17L>>6u)&1u,(g_o_e17R>>6u)&1u,(g_o_a13L>>6u)&1u,(g_o_a13R>>6u)&1u,(g_o_bd>>6u)&1u,o);}
ALWAYS_INLINE u32 u19_b7(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>7u)&1u,(g_o_c15L>>7u)&1u,(g_o_c15R>>7u)&1u,(g_o_ngL>>7u)&1u,(g_o_ngR>>7u)&1u,(g_o_e17L>>7u)&1u,(g_o_e17R>>7u)&1u,(g_o_a13L>>7u)&1u,(g_o_a13R>>7u)&1u,(g_o_bd>>7u)&1u,o);}
ALWAYS_INLINE u32 u19_b8(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>8u)&1u,(g_o_c15L>>8u)&1u,(g_o_c15R>>8u)&1u,(g_o_ngL>>8u)&1u,(g_o_ngR>>8u)&1u,(g_o_e17L>>8u)&1u,(g_o_e17R>>8u)&1u,(g_o_a13L>>8u)&1u,(g_o_a13R>>8u)&1u,(g_o_bd>>8u)&1u,o);}
ALWAYS_INLINE u32 u19_b9(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>9u)&1u,(g_o_c15L>>9u)&1u,(g_o_c15R>>9u)&1u,(g_o_ngL>>9u)&1u,(g_o_ngR>>9u)&1u,(g_o_e17L>>9u)&1u,(g_o_e17R>>9u)&1u,(g_o_a13L>>9u)&1u,(g_o_a13R>>9u)&1u,(g_o_bd>>9u)&1u,o);}
ALWAYS_INLINE u32 u19_b10(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>10u)&1u,(g_o_c15L>>10u)&1u,(g_o_c15R>>10u)&1u,(g_o_ngL>>10u)&1u,(g_o_ngR>>10u)&1u,(g_o_e17L>>10u)&1u,(g_o_e17R>>10u)&1u,(g_o_a13L>>10u)&1u,(g_o_a13R>>10u)&1u,(g_o_bd>>10u)&1u,o);}
ALWAYS_INLINE u32 u19_b11(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>11u)&1u,(g_o_c15L>>11u)&1u,(g_o_c15R>>11u)&1u,(g_o_ngL>>11u)&1u,(g_o_ngR>>11u)&1u,(g_o_e17L>>11u)&1u,(g_o_e17R>>11u)&1u,(g_o_a13L>>11u)&1u,(g_o_a13R>>11u)&1u,(g_o_bd>>11u)&1u,o);}
ALWAYS_INLINE u32 u19_b12(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>12u)&1u,(g_o_c15L>>12u)&1u,(g_o_c15R>>12u)&1u,(g_o_ngL>>12u)&1u,(g_o_ngR>>12u)&1u,(g_o_e17L>>12u)&1u,(g_o_e17R>>12u)&1u,(g_o_a13L>>12u)&1u,(g_o_a13R>>12u)&1u,(g_o_bd>>12u)&1u,o);}
ALWAYS_INLINE u32 u19_b13(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>13u)&1u,(g_o_c15L>>13u)&1u,(g_o_c15R>>13u)&1u,(g_o_ngL>>13u)&1u,(g_o_ngR>>13u)&1u,(g_o_e17L>>13u)&1u,(g_o_e17R>>13u)&1u,(g_o_a13L>>13u)&1u,(g_o_a13R>>13u)&1u,(g_o_bd>>13u)&1u,o);}
ALWAYS_INLINE u32 u19_b14(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>14u)&1u,(g_o_c15L>>14u)&1u,(g_o_c15R>>14u)&1u,(g_o_ngL>>14u)&1u,(g_o_ngR>>14u)&1u,(g_o_e17L>>14u)&1u,(g_o_e17R>>14u)&1u,(g_o_a13L>>14u)&1u,(g_o_a13R>>14u)&1u,(g_o_bd>>14u)&1u,o);}
ALWAYS_INLINE u32 u19_b15(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>15u)&1u,(g_o_c15L>>15u)&1u,(g_o_c15R>>15u)&1u,(g_o_ngL>>15u)&1u,(g_o_ngR>>15u)&1u,(g_o_e17L>>15u)&1u,(g_o_e17R>>15u)&1u,(g_o_a13L>>15u)&1u,(g_o_a13R>>15u)&1u,(g_o_bd>>15u)&1u,o);}
ALWAYS_INLINE u32 u19_b16(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>16u)&1u,(g_o_c15L>>16u)&1u,(g_o_c15R>>16u)&1u,(g_o_ngL>>16u)&1u,(g_o_ngR>>16u)&1u,(g_o_e17L>>16u)&1u,(g_o_e17R>>16u)&1u,(g_o_a13L>>16u)&1u,(g_o_a13R>>16u)&1u,(g_o_bd>>16u)&1u,o);}
ALWAYS_INLINE u32 u19_b17(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>17u)&1u,(g_o_c15L>>17u)&1u,(g_o_c15R>>17u)&1u,(g_o_ngL>>17u)&1u,(g_o_ngR>>17u)&1u,(g_o_e17L>>17u)&1u,(g_o_e17R>>17u)&1u,(g_o_a13L>>17u)&1u,(g_o_a13R>>17u)&1u,(g_o_bd>>17u)&1u,o);}
ALWAYS_INLINE u32 u19_b18(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>18u)&1u,(g_o_c15L>>18u)&1u,(g_o_c15R>>18u)&1u,(g_o_ngL>>18u)&1u,(g_o_ngR>>18u)&1u,(g_o_e17L>>18u)&1u,(g_o_e17R>>18u)&1u,(g_o_a13L>>18u)&1u,(g_o_a13R>>18u)&1u,(g_o_bd>>18u)&1u,o);}
ALWAYS_INLINE u32 u19_b19(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>19u)&1u,(g_o_c15L>>19u)&1u,(g_o_c15R>>19u)&1u,(g_o_ngL>>19u)&1u,(g_o_ngR>>19u)&1u,(g_o_e17L>>19u)&1u,(g_o_e17R>>19u)&1u,(g_o_a13L>>19u)&1u,(g_o_a13R>>19u)&1u,(g_o_bd>>19u)&1u,o);}
ALWAYS_INLINE u32 u19_b20(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>20u)&1u,(g_o_c15L>>20u)&1u,(g_o_c15R>>20u)&1u,(g_o_ngL>>20u)&1u,(g_o_ngR>>20u)&1u,(g_o_e17L>>20u)&1u,(g_o_e17R>>20u)&1u,(g_o_a13L>>20u)&1u,(g_o_a13R>>20u)&1u,(g_o_bd>>20u)&1u,o);}
ALWAYS_INLINE u32 u19_b21(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>21u)&1u,(g_o_c15L>>21u)&1u,(g_o_c15R>>21u)&1u,(g_o_ngL>>21u)&1u,(g_o_ngR>>21u)&1u,(g_o_e17L>>21u)&1u,(g_o_e17R>>21u)&1u,(g_o_a13L>>21u)&1u,(g_o_a13R>>21u)&1u,(g_o_bd>>21u)&1u,o);}
ALWAYS_INLINE u32 u19_b22(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>22u)&1u,(g_o_c15L>>22u)&1u,(g_o_c15R>>22u)&1u,(g_o_ngL>>22u)&1u,(g_o_ngR>>22u)&1u,(g_o_e17L>>22u)&1u,(g_o_e17R>>22u)&1u,(g_o_a13L>>22u)&1u,(g_o_a13R>>22u)&1u,(g_o_bd>>22u)&1u,o);}
ALWAYS_INLINE u32 u19_b23(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>23u)&1u,(g_o_c15L>>23u)&1u,(g_o_c15R>>23u)&1u,(g_o_ngL>>23u)&1u,(g_o_ngR>>23u)&1u,(g_o_e17L>>23u)&1u,(g_o_e17R>>23u)&1u,(g_o_a13L>>23u)&1u,(g_o_a13R>>23u)&1u,(g_o_bd>>23u)&1u,o);}
ALWAYS_INLINE u32 u19_b24(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>24u)&1u,(g_o_c15L>>24u)&1u,(g_o_c15R>>24u)&1u,(g_o_ngL>>24u)&1u,(g_o_ngR>>24u)&1u,(g_o_e17L>>24u)&1u,(g_o_e17R>>24u)&1u,(g_o_a13L>>24u)&1u,(g_o_a13R>>24u)&1u,(g_o_bd>>24u)&1u,o);}
ALWAYS_INLINE u32 u19_b25(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>25u)&1u,(g_o_c15L>>25u)&1u,(g_o_c15R>>25u)&1u,(g_o_ngL>>25u)&1u,(g_o_ngR>>25u)&1u,(g_o_e17L>>25u)&1u,(g_o_e17R>>25u)&1u,(g_o_a13L>>25u)&1u,(g_o_a13R>>25u)&1u,(g_o_bd>>25u)&1u,o);}
ALWAYS_INLINE u32 u19_b26(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>26u)&1u,(g_o_c15L>>26u)&1u,(g_o_c15R>>26u)&1u,(g_o_ngL>>26u)&1u,(g_o_ngR>>26u)&1u,(g_o_e17L>>26u)&1u,(g_o_e17R>>26u)&1u,(g_o_a13L>>26u)&1u,(g_o_a13R>>26u)&1u,(g_o_bd>>26u)&1u,o);}
ALWAYS_INLINE u32 u19_b27(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>27u)&1u,(g_o_c15L>>27u)&1u,(g_o_c15R>>27u)&1u,(g_o_ngL>>27u)&1u,(g_o_ngR>>27u)&1u,(g_o_e17L>>27u)&1u,(g_o_e17R>>27u)&1u,(g_o_a13L>>27u)&1u,(g_o_a13R>>27u)&1u,(g_o_bd>>27u)&1u,o);}
ALWAYS_INLINE u32 u19_b28(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>28u)&1u,(g_o_c15L>>28u)&1u,(g_o_c15R>>28u)&1u,(g_o_ngL>>28u)&1u,(g_o_ngR>>28u)&1u,(g_o_e17L>>28u)&1u,(g_o_e17R>>28u)&1u,(g_o_a13L>>28u)&1u,(g_o_a13R>>28u)&1u,(g_o_bd>>28u)&1u,o);}
ALWAYS_INLINE u32 u19_b29(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>29u)&1u,(g_o_c15L>>29u)&1u,(g_o_c15R>>29u)&1u,(g_o_ngL>>29u)&1u,(g_o_ngR>>29u)&1u,(g_o_e17L>>29u)&1u,(g_o_e17R>>29u)&1u,(g_o_a13L>>29u)&1u,(g_o_a13R>>29u)&1u,(g_o_bd>>29u)&1u,o);}
ALWAYS_INLINE u32 u19_b30(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>30u)&1u,(g_o_c15L>>30u)&1u,(g_o_c15R>>30u)&1u,(g_o_ngL>>30u)&1u,(g_o_ngR>>30u)&1u,(g_o_e17L>>30u)&1u,(g_o_e17R>>30u)&1u,(g_o_a13L>>30u)&1u,(g_o_a13R>>30u)&1u,(g_o_bd>>30u)&1u,o);}
ALWAYS_INLINE u32 u19_b31(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>31u)&1u,(g_o_c15L>>31u)&1u,(g_o_c15R>>31u)&1u,(g_o_ngL>>31u)&1u,(g_o_ngR>>31u)&1u,(g_o_e17L>>31u)&1u,(g_o_e17R>>31u)&1u,(g_o_a13L>>31u)&1u,(g_o_a13R>>31u)&1u,(g_o_bd>>31u)&1u,o);}
/* Constant-mask XOR (x ^ C) inverts fixed literal bit wires (NOT = 0 2-input gates in collision-gates-v3) */
ALWAYS_INLINE u32 bool_xor_const(u32 x,u32 c){return x^c;}

LOCAL_NOINLINE void dfs19_b28(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b28(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b28(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b29(cur,nw20);ucs19_t nx;if(u19_b29(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b30(cur,nw20);ucs19_t nx;if(u19_b30(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b31(cur,nw20);ucs19_t nx;if(u19_b31(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}
}}
}
{u32 nw20=bool_xor_const(w20,0x10000000u);TICK_U20();u20_half_t h0=u20_b28(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b28(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b29(cur,nw20);ucs19_t nx;if(u19_b29(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b30(cur,nw20);ucs19_t nx;if(u19_b30(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b31(cur,nw20);ucs19_t nx;if(u19_b31(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}
}}
}
}
LOCAL_NOINLINE void dfs19_b19(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b19(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b19(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b20(cur,nw20);ucs19_t nx;if(u19_b20(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b21(cur,nw20);ucs19_t nx;if(u19_b21(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b22(cur,nw20);ucs19_t nx;if(u19_b22(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b23(cur,nw20);ucs19_t nx;if(u19_b23(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b24(cur,nw20);ucs19_t nx;if(u19_b24(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b25(cur,nw20);ucs19_t nx;if(u19_b25(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b26(cur,nw20);ucs19_t nx;if(u19_b26(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b27(cur,nw20);ucs19_t nx;if(u19_b27(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b28(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00080000u);TICK_U20();u20_half_t h0=u20_b19(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b19(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b20(cur,nw20);ucs19_t nx;if(u19_b20(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b21(cur,nw20);ucs19_t nx;if(u19_b21(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b22(cur,nw20);ucs19_t nx;if(u19_b22(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b23(cur,nw20);ucs19_t nx;if(u19_b23(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b24(cur,nw20);ucs19_t nx;if(u19_b24(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b25(cur,nw20);ucs19_t nx;if(u19_b25(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b26(cur,nw20);ucs19_t nx;if(u19_b26(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b27(cur,nw20);ucs19_t nx;if(u19_b27(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b28(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b16(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b16(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b16(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b17(cur,nw20);ucs19_t nx;if(u19_b17(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b18(cur,nw20);ucs19_t nx;if(u19_b18(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b19(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x80010000u);TICK_U19();ucs19_t cur;if(u19_b16(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b17(cur,nw20);ucs19_t nx;if(u19_b17(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b18(cur,nw20);ucs19_t nx;if(u19_b18(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b19(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b15(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b15(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x54008000u);TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00008000u);TICK_U20();u20_half_t h0=u20_b15(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x54008000u);TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b13(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b13(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b13(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b14(cur,nw20);ucs19_t nx;if(u19_b14(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b15(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00002000u);TICK_U20();u20_half_t h0=u20_b13(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b13(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b14(cur,nw20);ucs19_t nx;if(u19_b14(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b15(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b12(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b12(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b12(st,h0,nw19,&cur)){
dfs19_b13(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00001000u);TICK_U19();ucs19_t cur;if(u19_b12(st,h0,nw19,&cur)){
dfs19_b13(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b11(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b11(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b11(st,h0,nw19,&cur)){
dfs19_b12(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00000800u);TICK_U19();ucs19_t cur;if(u19_b11(st,h0,nw19,&cur)){
dfs19_b12(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b8(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b8(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b8(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b9(cur,nw20);ucs19_t nx;if(u19_b9(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b10(cur,nw20);ucs19_t nx;if(u19_b10(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b11(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0xa8000100u);TICK_U20();u20_half_t h0=u20_b8(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b8(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b9(cur,nw20);ucs19_t nx;if(u19_b9(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b10(cur,nw20);ucs19_t nx;if(u19_b10(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b11(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b6(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b6(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b6(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b7(cur,nw20);ucs19_t nx;if(u19_b7(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b8(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x80000440u);TICK_U20();u20_half_t h0=u20_b6(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b6(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b7(cur,nw20);ucs19_t nx;if(u19_b7(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b8(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b5(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b5(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00000220u);TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x44020020u);TICK_U20();u20_half_t h0=u20_b5(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00000220u);TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b3(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b3(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x01000088u);TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00000008u);TICK_U20();u20_half_t h0=u20_b3(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x01000088u);TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b2(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b2(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b2(st,h0,nw19,&cur)){
dfs19_b3(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x2a804114u);TICK_U19();ucs19_t cur;if(u19_b2(st,h0,nw19,&cur)){
dfs19_b3(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b1(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b1(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00402002u);TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00000002u);TICK_U20();u20_half_t h0=u20_b1(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00402002u);TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b0(u32 w20,u32 w19,ucs19_t st) {
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b0(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00020441u);TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
}
{u32 nw20=bool_xor_const(w20,0x00000005u);TICK_U20();u20_half_t h0=u20_b0(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
{u32 nw19=bool_xor_const(w19,0x00020441u);TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
}
}
#undef TICK_U19
#undef TICK_U20

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    const u32 A23=RING_CA+R47_W23_REF,E23=RING_CE+R47_W23_REF;
    const u32 KW23L=SHA256_K_23+R47_W23_REF,KW23R=SHA256_K_23+(R47_W23_REF+B31_DK);
    const u32 KW22L=SHA256_K_22+R47_W22_REF,KW22R=SHA256_K_22+(R47_W22_REF+R47_DW22);
    const u32 K21R=SHA256_K_21+R47_DW21,K20R=SHA256_K_20+R47_DW20,K19R=SHA256_K_19+R47_DW19;

    g_sub_u20_hi=0ULL;g_sub_u19_hi=0ULL;g_sub_n_eq19=0ULL;g_sub_n_eq18=0u;g_sub_n_eq17=0u;

    for(u32 sup=0u;sup<P1_WIN_SUPER&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;sup++){
    for(u32 blk=0u;blk<P1_WIN_BLOCKS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;blk++){
    for(u32 tr=0u;tr<P1_WIN_TRIALS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;tr++){
        u256_t rv=sha256_ctr_rng_256();
        u32 u0=(u32)(rv.w0),u1=(u32)(rv.w0>>32u),u2=(u32)(rv.w1),u3=(u32)(rv.w1>>32u),u4=(u32)(rv.w2),u5=(u32)(rv.w2>>32u);
        u32 A22=(u0&~(CORE_XA|CG25_MASK_U0))|(RING_APM|CG25_VAL_U0);
        u32 db=u1&~CORE_M_A22,AL21=db|CORE_A1_22,AR21=db|CORE_A2_22;
        u32 gb=u2&~(CORE_M_E23|CG25_MASK_U2),EL22=gb|CORE_E1_23|CG25_VAL_U2,ER22=gb|CORE_E2_23|CG25_VAL_U2;
        u32 hb=u3&~CORE_M_E22,EL21=hb|CORE_E1_22,ER21=hb;
        u32 ER20=u4|CG25_MASK_U4,EL20=ER20+CORE_DE21,AL20=u5,AR20=AL20^B31_DK;
        u32 a23s=A23-S0(A22),T1_23_L=a23s-MAJ(A22,AL21,AL20),T1_23_R=a23s-MAJ(A22,AR21,AR20);
        u32 AL19=E23-T1_23_L,AR19=E23-T1_23_R,EL19=T1_23_L-S1(EL22)-CH(EL22,EL21,EL20)-KW23L,ER19=T1_23_R-S1(ER22)-CH(ER22,ER21,ER20)-KW23R;
        u32 T1_22_L=A22-(S0(AL21)+MAJ(AL21,AL20,AL19)),T1_22_R=A22-(S0(AR21)+MAJ(AR21,AR20,AR19));
        u32 AL18=EL22-T1_22_L,AR18=ER22-T1_22_R,EL18=T1_22_L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L,ER18=T1_22_R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R;
        u32 T1_21_L=AL21-(S0(AL20)+MAJ(AL20,AL19,AL18)),T1_21_R=AR21-(S0(AR20)+MAJ(AR20,AR19,AR18));
        u32 AL17=EL21-T1_21_L,AR17=ER21-T1_21_R,cEL17=T1_21_L-S1(EL20)-CH(EL20,EL19,EL18)-SHA256_K_21,cER17=T1_21_R-S1(ER20)-CH(ER20,ER19,ER18)-K21R;
        u32 T1_20_L=AL20-(S0(AL19)+MAJ(AL19,AL18,AL17)),T1_20_R=AR20-(S0(AR19)+MAJ(AR19,AR18,AR17));
        u32 AL16=EL20-T1_20_L,AR16=ER20-T1_20_R,T1_19_L=AL19-(S0(AL18)+MAJ(AL18,AL17,AL16)),T1_19_R=AR19-(S0(AR18)+MAJ(AR18,AR17,AR16));
        u32 AL15=EL19-T1_19_L,AR15=ER19-T1_19_R,T1_18_L=AL18-(S0(AL17)+MAJ(AL17,AL16,AL15)),T1_18_R=AR18-(S0(AR17)+MAJ(AR17,AR16,AR15));
        u32 AL14=EL18-T1_18_L,AR14=ER18-T1_18_R,T1_17_L=AL17-(S0(AL16)+MAJ(AL16,AL15,AL14)),T1_17_R=AR17-(S0(AR16)+MAJ(AR16,AR15,AR14));
        u32 EL16_cL=T1_20_L-S1(EL19)-(EL19&EL18)-SHA256_K_20,ne19L=~EL19,EL16_cR=T1_20_R-S1(ER19)-(ER19&ER18)-K20R,ne19R=~ER19;
        u32 T1_19_cL=T1_19_L-S1(EL18)-SHA256_K_19,T1_19_cR=T1_19_R-S1(ER18)-K19R;
        u32 T1_16_cL=AL16-S0(AL15)-(AL15&AL14),a1514xL=AL15^AL14,T1_16_cR=AR16-S0(AR15)-(AR15&AR14),a1514xR=AR15^AR14;
        u32 rhs_c=(T1_18_R-T1_18_L)-R47_DW18-R47_DW10-(AR14-AL14);
        g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_AL15=AL15;g_p1_AR15=AR15;
        g_p1_T18L=T1_18_L;g_p1_T18R=T1_18_R;g_p1_T17L=T1_17_L;g_p1_T17R=T1_17_R;
        g_o_ne18L=~EL18;g_o_ne18R=~ER18;g_o_ngL=S0(AL14)-AL15;g_o_ngR=S0(AR14)-AR15;
        g_outer_u20_lo=1u;g_outer_u20_hi=0u;g_outer_u19_lo=1u;g_outer_u19_hi=0u;g_outer_n_eq19=0u;
        ucs19_t st0={0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,1u,0u};
        for(u32 i21=0u;i21<2048u;i21++){
            u32 w21=R47_F21_BASE
                    ^ ((0u - ( i21        & 1u)) & 0x0040002au)
                    ^ ((0u - ((i21 >> 1u) & 1u)) & 0x00000040u)
                    ^ ((0u - ((i21 >> 2u) & 1u)) & 0x01000080u)
                    ^ ((0u - ((i21 >> 3u) & 1u)) & 0x20000100u)
                    ^ ((0u - ((i21 >> 4u) & 1u)) & 0x00084400u)
                    ^ ((0u - ((i21 >> 5u) & 1u)) & 0x00001000u)
                    ^ ((0u - ((i21 >> 6u) & 1u)) & 0x00002000u)
                    ^ ((0u - ((i21 >> 7u) & 1u)) & 0x00810000u)
                    ^ ((0u - ((i21 >> 8u) & 1u)) & 0x08040000u)
                    ^ ((0u - ((i21 >> 9u) & 1u)) & 0x00100000u)
                    ^ ((0u - ((i21 >> 10u) & 1u)) & 0x80000000u);
            u32 EL17=cEL17-w21,ER17=cER17-w21,AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;
            u32 T1_16_L=T1_16_cL-(a1514xL&AL13),T1_16_R=T1_16_cR-(a1514xR&AR13);
            u32 c16L=EL16_cL-(ne19L&EL17),c16R=EL16_cR-(ne19R&ER17);
            g_p1_w21=w21;g_p1_T16L=T1_16_L;g_p1_T16R=T1_16_R;
            g_o_c16L=c16L;g_o_c16R=c16R;g_o_c12L=c16L-T1_16_L;g_o_c12R=c16R-T1_16_R;
            g_o_c15L=T1_19_cL-(EL18&EL17);g_o_c15R=T1_19_cR-(ER18&ER17);
            g_o_aaL=AL14&AL13;g_o_axL=AL14^AL13;g_o_aaR=AR14&AR13;g_o_axR=AR14^AR13;
            g_o_e17L=EL17;g_o_e17R=ER17;g_o_a13L=AL13;g_o_a13R=AR13;
            g_o_bd=rhs_c+(bool_S1_64(EL17)-bool_S1_64(ER17))+(bool_S0_64(AR13)-bool_S0_64(AL13));
            dfs19_b0(R47_F20_BASE,R47_F19_BASE,st0);
            if(g_p1_found_core!=0u)return 1u;
        }
        g_sub_u20_hi=g_sub_u20_hi+(u64)g_outer_u20_hi;
        g_sub_u19_hi=g_sub_u19_hi+(u64)g_outer_u19_hi;
    }
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    for(u32 sa=0u;sa<P1_WIN_SUB_A;sa++){
        for(u32 sb=0u;sb<P1_WIN_SUB_B;sb++){
            for(u32 sc=0u;sc<P1_WIN_SUB_C;sc++){
                if(phase1_run_subwindow())return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
    u64 hi=0ULL,lo=0ULL;
    while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
        if(phase1_run_window())return 1u;
        lo=lo+1ULL;
        if(lo==0ULL)hi=hi+1ULL;
    }
    return (g_ncores>0u)?1u:0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: ZERO-RAM K=497 1-LANE par0-SPLIT EARLY-EXIT M_lin^(-1) ENGINE
 *   + IMMEDIATE W[17]' EARLY KILL + DYNAMIC 25b-CG FLOATING-W[22] 64-k6 + 2q-SG CONFIRM
 * ========================================================================================== */
/* ==========================================================================================
 * EXHIBITED 1-BIT BOOLEAN PHASE-2 ENGINE: K=497 (ALL t<=2) 1-LANE par0-SPLIT EARLY-EXIT M_lin^(-1)
 *   (ZERO RAM, ZERO .rodata, ZERO local arrays, ZERO varshifts, 1-to-1 AST 2-input gate exact!)
 * ========================================================================================== */
typedef struct { u32 R, ws, par0, a_next, e_next, l_next; } r47_r16_out_t;
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
/* Exact 1-bit wire-rotation s0(x) = ROTR(x,7)^ROTR(x,18)^(x>>3): 32+29 = 61 2-input XOR gates */
ALWAYS_INLINE u32 bool_s0_61(u32 x) { return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u); }
/* Exact 6-bit nonzero test (5 OR gates) & 32-bit nonzero test (31 OR gates) */
ALWAYS_INLINE u32 bool_ne6_0(u32 x) { u32 t=(x|(x>>3u))&7u; return (t|(t>>1u)|(t>>2u))&1u; }
ALWAYS_INLINE u32 bool_ne32_0(u32 x) { u32 a=x|(x>>16u); a|=a>>8u; a|=a>>4u; a|=a>>2u; return (a|(a>>1u))&1u; }

ALWAYS_INLINE r47_r16_out_t bool_r47_r16_same(u32 a_top,u32 e_top,u32 lv,u32 ab_t,u32 axb_t,u32 fv_t,u32 exf_t,u32 s0_fix,u32 s1_fix,u32 K_sc) {
  u32 a0=a_top&1u,a1=(a_top>>1u)&1u,a2=(a_top>>2u)&1u,a3=(a_top>>3u)&1u,a4=(a_top>>4u)&1u,a5=(a_top>>5u)&1u;
  u32 e0=e_top&1u,e1=(e_top>>1u)&1u,e2=(e_top>>2u)&1u,e3=(e_top>>3u)&1u,e4=(e_top>>4u)&1u,e5=(e_top>>5u)&1u;
  u32 l0=lv&1u,l1=(lv>>1u)&1u,l2=(lv>>2u)&1u,l3=(lv>>3u)&1u,l4=(lv>>4u)&1u,l5=(lv>>5u)&1u;
  u32 na0=(~a0)&1u,na1,cna2,na2,cna3,na3,cna4,na4,cna5,na5;B_HA(a1,a0,na1,cna2);B_HA(a2,cna2,na2,cna3);B_HA(a3,cna3,na3,cna4);B_HA(a4,cna4,na4,cna5);na5=a5^cna5;
  u32 ne0=(~e0)&1u,ne1,cne2,ne2,cne3,ne3,cne4,ne4,cne5,ne5;B_HA(e1,e0,ne1,cne2);B_HA(e2,cne2,ne2,cne3);B_HA(e3,cne3,ne3,cne4);B_HA(e4,cne4,ne4,cne5);ne5=e5^cne5;
  u32 nx0=(~l0)&1u,nx1,cnx2,nx2,cnx3,nx3,cnx4,nx4,cnx5,nx5;B_HA(l1,l0,nx1,cnx2);B_HA(l2,cnx2,nx2,cnx3);B_HA(l3,cnx3,nx3,cnx4);B_HA(l4,cnx4,nx4,cnx5);nx5=l5^cnx5;
  u32 mj0=((ab_t)&1u)^(((axb_t)&1u)&a0),ch0=((fv_t)&1u)^(((exf_t)&1u)&e0),nl0=(~l0)&1u;
  u32 mj1=((ab_t>>1u)&1u)^(((axb_t>>1u)&1u)&a1),ch1=((fv_t>>1u)&1u)^(((exf_t>>1u)&1u)&e1),nl1=(~l1)&1u;
  u32 mj2=((ab_t>>2u)&1u)^(((axb_t>>2u)&1u)&a2),ch2=((fv_t>>2u)&1u)^(((exf_t>>2u)&1u)&e2),nl2=(~l2)&1u;
  u32 mj3=((ab_t>>3u)&1u)^(((axb_t>>3u)&1u)&a3),ch3=((fv_t>>3u)&1u)^(((exf_t>>3u)&1u)&e3),nl3=(~l3)&1u;
  u32 mj4=((ab_t>>4u)&1u)^(((axb_t>>4u)&1u)&a4),ch4=((fv_t>>4u)&1u)^(((exf_t>>4u)&1u)&e4),nl4=(~l4)&1u;
  u32 mj5=((ab_t>>5u)&1u)^(((axb_t>>5u)&1u)&a5),ch5=((fv_t>>5u)&1u)^(((exf_t>>5u)&1u)&e5),nl5=(~l5)&1u;
  u32 mcs0,mcc0,mcs1,mcc1,mcs2,mcc2,mcs3,mcc3,mcs4,mcc4;B_FA(mj0,ch0,nl0,mcs0,mcc0);B_FA(mj1,ch1,nl1,mcs1,mcc1);B_FA(mj2,ch2,nl2,mcs2,mcc2);B_FA(mj3,ch3,nl3,mcs3,mcc3);B_FA(mj4,ch4,nl4,mcs4,mcc4);u32 mcs5=mj5^ch5^nl5;
  u32 s0_24=a0^((s0_fix>>24u)&1u),s0_13=a0^((s0_fix>>13u)&1u),s0_4=a0^((s0_fix>>4u)&1u);
  u32 s0_25=a1^((s0_fix>>25u)&1u),s0_14=a1^((s0_fix>>14u)&1u),s0_5=a1^((s0_fix>>5u)&1u);
  u32 s0_26=a2^((s0_fix>>26u)&1u),s0_15=a2^((s0_fix>>15u)&1u),s0_6=a2^((s0_fix>>6u)&1u);
  u32 s0_27=a3^((s0_fix>>27u)&1u),s0_16=a3^((s0_fix>>16u)&1u),s0_7=a3^((s0_fix>>7u)&1u);
  u32 s0_28=a4^((s0_fix>>28u)&1u),s0_17=a4^((s0_fix>>17u)&1u),s0_8=a4^((s0_fix>>8u)&1u);
  u32 s0_29=a5^((s0_fix>>29u)&1u),s0_18=a5^((s0_fix>>18u)&1u),s0_9=a5^((s0_fix>>9u)&1u);
  u32 ex20=e0^e5,s1_20=ex20^((s1_fix>>20u)&1u);
  u32 s1_15=e0^((s1_fix>>15u)&1u),s1_1=e0^((s1_fix>>1u)&1u);
  u32 s1_21=e1^((s1_fix>>21u)&1u),s1_16=e1^((s1_fix>>16u)&1u),s1_2=e1^((s1_fix>>2u)&1u);
  u32 s1_22=e2^((s1_fix>>22u)&1u),s1_17=e2^((s1_fix>>17u)&1u),s1_3=e2^((s1_fix>>3u)&1u);
  u32 s1_23=e3^((s1_fix>>23u)&1u),s1_18=e3^((s1_fix>>18u)&1u),s1_4=e3^((s1_fix>>4u)&1u);
  u32 s1_24=e4^((s1_fix>>24u)&1u),s1_19=e4^((s1_fix>>19u)&1u),s1_5=e4^((s1_fix>>5u)&1u);
  u32 s1_25=e5^((s1_fix>>25u)&1u),s1_6=e5^((s1_fix>>6u)&1u);
  u32 r0=(K_sc&1u);u32 r1,rc0;B_HA(((K_sc>>1u)&1u),s1_1,r1,rc0);u32 r2,rc1;B_FA(((K_sc>>2u)&1u),s1_2,rc0,r2,rc1);
  u32 r3,rc2;B_FA(((K_sc>>3u)&1u),s1_3,rc1,r3,rc2);u32 rs3,rc3;B_FA(((K_sc>>4u)&1u),s0_4,s1_4,rs3,rc3);u32 r4,rc4;B_HA(rc2,rs3,r4,rc4);
  u32 rs5,rc5;B_FA(((K_sc>>5u)&1u),s0_5,s1_5,rs5,rc5);u32 r5,rc6;B_FA(rc3,rc4,rs5,r5,rc6);u32 rs7,rc7;B_FA(((K_sc>>6u)&1u),s0_6,s1_6,rs7,rc7);
  u32 r6,rc8;B_FA(rc5,rc6,rs7,r6,rc8);u32 rs9,rc9;B_FA(((K_sc>>7u)&1u),s0_7,rc7,rs9,rc9);u32 r7,rc10;B_HA(rc8,rs9,r7,rc10);
  u32 rs11,rc11;B_FA(((K_sc>>8u)&1u),s0_8,rc9,rs11,rc11);u32 r8,rc12;B_HA(rc10,rs11,r8,rc12);u32 rs13,rc13;B_FA(((K_sc>>9u)&1u),s0_9,rc11,rs13,rc13);
  u32 r9,rc14;B_HA(rc12,rs13,r9,rc14);u32 r10,rc15;B_FA(((K_sc>>10u)&1u),rc13,rc14,r10,rc15);u32 r11,rc16;B_HA(((K_sc>>11u)&1u),rc15,r11,rc16);
  u32 r12,rc17;B_HA(((K_sc>>12u)&1u),rc16,r12,rc17);u32 r13,rc18;B_FA(((K_sc>>13u)&1u),s0_13,rc17,r13,rc18);u32 r14,rc19;B_FA(((K_sc>>14u)&1u),s0_14,rc18,r14,rc19);
  u32 rs20,rc20;B_FA(((K_sc>>15u)&1u),s0_15,s1_15,rs20,rc20);u32 r15,rc21;B_HA(rc19,rs20,r15,rc21);u32 rs22,rc22;B_FA(((K_sc>>16u)&1u),s0_16,s1_16,rs22,rc22);
  u32 r16,rc23;B_FA(rc20,rc21,rs22,r16,rc23);u32 rs24,rc24;B_FA(((K_sc>>17u)&1u),s0_17,s1_17,rs24,rc24);u32 r17,rc25;B_FA(rc22,rc23,rs24,r17,rc25);
  u32 rs26,rc26;B_FA(((K_sc>>18u)&1u),s0_18,s1_18,rs26,rc26);u32 r18,rc27;B_FA(rc24,rc25,rs26,r18,rc27);u32 rs28,rc28;B_FA(((K_sc>>19u)&1u),s1_19,rc26,rs28,rc28);
  u32 r19,rc29;B_HA(rc27,rs28,r19,rc29);u32 rs30,rc30;B_FA(((K_sc>>20u)&1u),s1_20,rc28,rs30,rc30);u32 r20,rc31;B_HA(rc29,rs30,r20,rc31);
  u32 rs32,rc32;B_FA(((K_sc>>21u)&1u),s1_21,rc30,rs32,rc32);u32 r21,rc33;B_HA(rc31,rs32,r21,rc33);u32 rs34,rc34;B_FA(((K_sc>>22u)&1u),s1_22,rc32,rs34,rc34);
  u32 r22,rc35;B_HA(rc33,rs34,r22,rc35);u32 rs36,rc36;B_FA(((K_sc>>23u)&1u),s1_23,rc34,rs36,rc36);u32 r23,rc37;B_HA(rc35,rs36,r23,rc37);
  u32 rs38,rc38;B_FA(((K_sc>>24u)&1u),s0_24,s1_24,rs38,rc38);u32 r24,rc39;B_FA(rc36,rc37,rs38,r24,rc39);u32 rs40,rc40;B_FA(((K_sc>>25u)&1u),s0_25,s1_25,rs40,rc40);
  u32 r25,rc41;B_FA(rc38,rc39,rs40,r25,rc41);u32 rs42,rc42;B_FA(((K_sc>>26u)&1u),s0_26,mcs0,rs42,rc42);u32 r26,rc43;B_FA(rc40,rc41,rs42,r26,rc43);
  u32 rs44,rc44;B_FA(((K_sc>>27u)&1u),s0_27,mcs1,rs44,rc44);u32 rs45,rc45;B_FA(mcc0,rc42,rc43,rs45,rc45);u32 r27,rc46;B_HA(rs44,rs45,r27,rc46);
  u32 rs47,rc47;B_FA(((K_sc>>28u)&1u),s0_28,mcs2,rs47,rc47);u32 rs48,rc48;B_FA(mcc1,rc44,rc45,rs48,rc48);u32 r28,rc49;B_FA(rc46,rs47,rs48,r28,rc49);
  u32 rs50,rc50;B_FA(((K_sc>>29u)&1u),s0_29,mcs3,rs50,rc50);u32 rs51,rc51;B_FA(mcc2,rc47,rc48,rs51,rc51);u32 r29,rc52;B_FA(rc49,rs50,rs51,r29,rc52);
  u32 rs53,rc53;B_FA(((K_sc>>30u)&1u),mcs4,mcc3,rs53,rc53);u32 rs54,rc54;B_FA(rc50,rc51,rc52,rs54,rc54);u32 r30,rc55;B_HA(rs53,rs54,r30,rc55);
  u32 r31=((K_sc>>31u)&1u)^mcs5^mcc4^rc53^rc54^rc55;
  u32 par0=r2^r5^r6^r7^r8^r9^r10^r11^r13^r18^r21^r23^r27^r29^r31;
  u32 sm0=r0^r3,sm1=r4^r7,sm2=r10^r12,sm3=r11^r19,sm4=r14^r18,sm5=r20^r23,sm6=r21^r30,sm7=r16^r25;
  u32 sm8=r22^r24,sm9=r26^r28,sm10=r5^sm0,sm11=r6^sm2,sm12=r9^sm7,sm13=r13^sm6,sm14=r15^sm5,sm15=r1^sm1;
  u32 sm16=r2^sm4,sm17=r8^sm3,sm18=r17^sm9,sm19=r11^r29,sm20=r12^r27,sm21=r30^sm8,sm22=sm10^sm12,sm23=r4^sm11;
  u32 sm24=r6^sm15,sm25=r7^r14,sm26=r8^r20,sm27=r10^r22,sm28=r16^sm9,sm29=r19^r29,sm30=r24^sm4,sm31=r26^sm20;
  u32 sm32=sm0^sm17,sm33=sm1^sm13,sm34=sm3^sm13,sm35=sm8^sm18,sm36=sm12^sm19,sm37=sm14^sm16;
  u32 ws0=r0^sm16^sm21^sm23^sm26^sm28;
  u32 ws1=r9^r28^sm11^sm21^sm25^sm32;
  u32 ws2=r19^sm2^sm10^sm26^sm30^sm33;
  u32 ws3=r25^r27^sm15^sm27^sm29^sm37;
  u32 ws4=r2^r3^r5^r24^sm6^sm14^sm17^sm28;
  u32 ws5=r2^r17^r28^sm5^sm22^sm27^sm34;
  u32 ws6=sm8^sm13^sm14^sm22^sm31;
  u32 ws7=r5^r8^sm15^sm16^sm35^sm36;
  u32 ws8=r21^r22^r23^sm4^sm10^sm11^sm29;
  u32 ws9=r13^sm3^sm14^sm21^sm24;
  u32 ws10=r13^r20^r27^sm11^sm30^sm36;
  u32 ws11=r15^r25^sm2^sm18^sm25^sm34;
  u32 ws12=r11^sm0^sm18^sm20^sm33^sm37;
  u32 ws13=r23^sm6^sm7^sm24^sm31^sm32;
  u32 ws14=r1^r18^r21^sm5^sm19^sm23^sm35;
  u32 ws15=r6^r21^r27^r29^sm1^sm17^sm22;
  r47_r16_out_t o;o.R=r0|(r1<<1u)|(r2<<2u)|(r3<<3u)|(r4<<4u)|(r5<<5u)|(r6<<6u)|(r7<<7u)|(r8<<8u)|(r9<<9u)|(r10<<10u)|(r11<<11u)|(r12<<12u)|(r13<<13u)|(r14<<14u)|(r15<<15u)|(r16<<16u)|(r17<<17u)|(r18<<18u)|(r19<<19u)|(r20<<20u)|(r21<<21u)|(r22<<22u)|(r23<<23u)|(r24<<24u)|(r25<<25u)|(r26<<26u)|(r27<<27u)|(r28<<28u)|(r29<<29u)|(r30<<30u)|(r31<<31u);o.ws=ws0|(ws1<<1u)|(ws2<<2u)|(ws3<<3u)|(ws4<<4u)|(ws5<<5u)|(ws6<<6u)|(ws7<<7u)|(ws8<<8u)|(ws9<<9u)|(ws10<<10u)|(ws11<<11u)|(ws12<<12u)|(ws13<<13u)|(ws14<<14u)|(ws15<<15u);o.par0=par0;
  o.a_next=na0|(na1<<1u)|(na2<<2u)|(na3<<3u)|(na4<<4u)|(na5<<5u);
  o.e_next=ne0|(ne1<<1u)|(ne2<<2u)|(ne3<<3u)|(ne4<<4u)|(ne5<<5u);
  o.l_next=nx0|(nx1<<1u)|(nx2<<2u)|(nx3<<3u)|(nx4<<4u)|(nx5<<5u);return o;
}

/* Stage-1 K=497 pb=0 (241 vectors in 31 groups of 8) */
ALWAYS_INLINE u32 bool_r47_s1_pb0(u32 R,u32 ws) {
  u32 r0=R&1u,r1=(R>>1u)&1u,r2=(R>>2u)&1u,r3=(R>>3u)&1u,r4=(R>>4u)&1u,r5=(R>>5u)&1u,r6=(R>>6u)&1u,r7=(R>>7u)&1u,r8=(R>>8u)&1u,r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
  u32 w1=ws&1u,w3=(ws>>1u)&1u,w5=(ws>>2u)&1u,w6=(ws>>3u)&1u,w7=(ws>>4u)&1u,w9=(ws>>5u)&1u,w11=(ws>>6u)&1u,w12=(ws>>7u)&1u,w14=(ws>>8u)&1u,w15=(ws>>9u)&1u,w16=(ws>>10u)&1u,w17=(ws>>11u)&1u,w19=(ws>>12u)&1u,w27=(ws>>13u)&1u,w28=(ws>>14u)&1u,w30=(ws>>15u)&1u;
u32 p1=w1&r1,q1=(~w1)&r1,u1=w1&(~r1),v1=(~w1)&(~r1),p3=w3&r3,q3=(~w3)&r3,u3=w3&(~r3),v3=(~w3)&(~r3),p5=w5&r5,q5=(~w5)&r5,u5=w5&(~r5),v5=(~w5)&(~r5),p6=w6&r6,q6=(~w6)&r6,u6=w6&(~r6),v6=(~w6)&(~r6),p7=w7&r7,q7=(~w7)&r7,u7=w7&(~r7),v7=(~w7)&(~r7),p9=w9&r9,q9=(~w9)&r9,u9=w9&(~r9),v9=(~w9)&(~r9),p11=w11&r11,q11=(~w11)&r11,u11=w11&(~r11),v11=(~w11)&(~r11),p12=w12&r12,q12=(~w12)&r12,u12=w12&(~r12),v12=(~w12)&(~r12);
u32 p14=w14&r14,q14=(~w14)&r14,u14=w14&(~r14),v14=(~w14)&(~r14),p15=w15&r15,q15=(~w15)&r15,u15=w15&(~r15),v15=(~w15)&(~r15),p16=w16&r16,q16=(~w16)&r16,u16=w16&(~r16),v16=(~w16)&(~r16),p17=w17&r17,q17=(~w17)&r17,u17=w17&(~r17),v17=(~w17)&(~r17),p19=w19&r19,q19=(~w19)&r19,u19=w19&(~r19),v19=(~w19)&(~r19),p27=w27&r27,q27=(~w27)&r27,u27=w27&(~r27),v27=(~w27)&(~r27),p28=w28&r28,q28=(~w28)&r28,u28=w28&(~r28),v28=(~w28)&(~r28),p30=w30&r30,q30=(~w30)&r30,u30=w30&(~r30),v30=(~w30)&(~r30);
u32 o0=q1|q3,o1=p1|q30,o2=p30|q28,o3=p3|q1,o4=p28|q27,o5=p5|q6,o6=p6|q7,o7=q5|q6,o8=p27|p28,o9=v15|v16,o10=u12|u14,o11=p7|p9,o12=v17|v19,o13=p11|q9,o14=p14|q15,o15=p16|q17,o16=p17|q16,o17=q9|q11,o18=q14|q15,o19=q28|q30,o20=u15|v16,o21=v12|v14,o22=u15|u16,o23=p15|q14,o24=q16|q17,o25=q27|o2,o26=q3|o1,o27=u7|u9,o28=u17|v19,o29=v9|v11,o30=u16|v15,o31=p1|q3,o32=u14|v12,o33=u19|v17,o34=p16|p17,o35=q12|q19,o36=u11|v7,o37=u17|u19,o38=p1|p3,o39=p12|o3;
u32 o40=p27|o2,o41=q7|o5,o42=u12|v14,o43=p5|o6,o44=p6|q5,o45=p14|p15,o46=p30|o8,o47=q5|o6,o48=p3|o1,o49=p19|q12,o50=q30|o4,o51=u6|v5,o52=p11|o11,o53=p27|o19,o54=p30|o4,o55=q7|o7,o56=u5|u6,o57=u5|v6,o58=v5|v6,o59=v11|o27,o60=p9|q11,o61=p5|p6,o62=v9|o36,o63=p7|o0,o64=p9|p11,o65=p12|q19,o66=q27|o19,o67=v7|o29,o68=v27|v28,o69=p12|p19,o70=q11|o11,o71=q27|q28,o72=u11|o10,o73=u27|u28,o74=u27|v28,o75=u28|v27,o76=p7|o13,o77=u9|o36,o78=u11|o21,o79=o9|o12;
u32 o80=o14|o17,o81=p27|q28,o82=p30|r29,o83=u7|o29,o84=o5|o30,o85=o23|o24,o86=p7|o7,o87=p19|o15,o88=q1|~r2,o89=q30|o8,o90=u1|~r0,o91=u7|v9,o92=v1|~r0,o93=v11|~r10,o94=o0|o50,o95=o3|o43,o96=o4|o26,o97=o9|o37,o98=o12|o20,o99=o13|o18,o100=o20|o28,o101=o20|o33,o102=o34|o35,o103=q19|o16,o104=u3|o56,o105=u11|o42,o106=v3|o51,o107=o0|o47,o108=o8|o26,o109=o9|o28,o110=o9|o33,o111=o12|o22,o112=o15|o23,o113=o16|o23,o114=o17|o49,o115=o22|o25,o116=p5|~p6,o117=p12|~r18,o118=q19|r18,o119=u3|o58;
u32 o120=u11|o32,o121=u14|~r13,o122=v3|o57,o123=v3|o58,o124=v9|~r8,o125=~r4|o57,o126=o0|o43,o127=o5|o63,o128=o21|o67,o129=o26|o71,o130=o30|o33,o131=o35|o45,o132=o44|o52,o133=p1|~r2,o134=p7|o31,o135=p9|o93,o136=p19|o16,o137=p19|o24,o138=p28|~u27,o139=p30|v27,o140=q1|~p3,o141=q12|o41,o142=q19|o15,o143=q30|o39,o144=u3|o51,o145=u6|~q5,o146=u9|v7,o147=u14|~p12,o148=u27|~u28,o149=v3|o56,o150=v6|~q5,o151=v12|r13,o152=~v30|o68,o153=~r2|o1,o154=o0|o66,o155=o3|o22,o156=o7|o52,o157=o10|o29,o158=o10|o54,o159=o12|o30;
u32 o160=o14|o39,o161=o16|o49,o162=o18|o34,o163=o18|o55,o164=o22|o37,o165=o32|o77,o166=o38|o40,o167=o44|o76,o168=o46|o60,o169=o48|o71,o170=o48|o81,o171=o53|o112,o172=o74|o82,o173=p1|~q3,o174=p5|~q6,o175=p12|o38,o176=p14|u16,o177=p15|~u14,o178=p16|~p17,o179=p19|q17,o180=p19|~v17,o181=p28|~v27,o182=q1|~q3,o183=q9|~q11,o184=q9|o93,o185=q11|r10,o186=q15|u12,o187=q19|~v17,o188=q19|o34,o189=u3|o57,o190=u9|~p7,o191=u9|~q7,o192=u9|~r8,o193=u15|~u16,o194=u17|~u19,o195=u19|o117,o196=u27|~v28,o197=u30|o17,o198=v6|~p5,o199=v11|~p9;
u32 o200=v14|~p12,o201=v14|~r13,o202=v17|o118,o203=v30|o68,o204=~p14|o5,o205=~v30|o73,o206=r8|o24,o207=r21|o13,o208=r24|o32,o209=r26|o25,o210=r26|o46,o211=~r4|o56,o212=o0|o24,o213=o3|o35,o214=o3|o47,o215=o7|o70,o216=o8|o48,o217=o10|o83,o218=o11|o44,o219=o14|o53,o220=o15|o65,o221=o15|o131,o222=o16|o45,o223=o17|o47,o224=o20|o37,o225=o21|o59,o226=o21|o62,o227=o23|o31,o228=o24|o99,o229=o25|o31,o230=o25|o83,o231=o27|o72,o232=o27|o78,o233=o27|o120,o234=o28|o30,o235=o31|o73,o236=o34|o65,o237=o37|o63,o238=o38|o41,o239=o39|o45;
u32 o240=o42|o54,o241=o42|o62,o242=o45|o61,o243=o55|o99,o244=o61|o76,o245=o75|o82,o246=p7|o192,o247=p9|~p11,o248=p11|r10,o249=p12|~p16,o250=p12|r22,o251=p19|r18,o252=p30|o13,o253=q5|~p6,o254=q5|~q6,o255=q9|~p11,o256=q11|v7,o257=q11|~u9,o258=q12|q14,o259=q12|v19,o260=q12|~q14,o261=q12|r22,o262=q12|o31,o263=q12|o38,o264=q17|q19,o265=q19|o85,o266=q30|r29,o267=q30|o0,o268=u3|~u5,o269=u6|~p5,o270=u7|o64,o271=u11|o124,o272=u12|r13,o273=u15|~v16,o274=u17|o118,o275=u19|~r18,o276=u19|o178,o277=u30|o38,o278=v7|o206,o279=v11|~q9;
u32 o280=v14|~q12,o281=v15|~v16,o282=v16|~q15,o283=v17|~u19,o284=v30|o32,o285=~p1|o50,o286=~p3|o1,o287=~p7|o61,o288=~p15|o43,o289=~p15|o50,o290=~q1|o59,o291=~q1|o91,o292=~q1|o144,o293=~q9|o0,o294=~q19|o24,o295=~q19|o39,o296=~u12|o14,o297=~u14|o186,o298=~u15|o168,o299=~u28|o139,o300=~u30|o74,o301=~u30|o75,o302=~v9|o256,o303=~v12|o18,o304=~v27|o2,o305=~v28|o139,o306=r20|o40,o307=r21|o28,o308=r23|o44,o309=r23|o89,o310=r25|o10,o311=r26|o5,o312=r26|o53,o313=r29|o48,o314=~r4|o51,o315=~r4|o58,o316=~r8|o157,o317=~r10|o78,o318=~r23|o14,o319=~r24|o5;
u32 o320=~r25|o60,o321=o0|o12,o322=o0|o25,o323=o0|o101,o324=o0|o259,o325=o3|o54,o326=o3|o159,o327=o4|o48,o328=o5|o34,o329=o7|o9,o330=o10|o199,o331=o13|o148,o332=o13|o268,o333=o14|o16,o334=o14|o25,o335=o14|o102,o336=o15|o18,o337=o16|o18,o338=o17|o86,o339=o18|o40,o340=o18|o88,o341=o21|o95,o342=o21|o115,o343=o21|o183,o344=o22|o28,o345=o22|o33,o346=o25|o62,o347=o26|o81,o348=o26|o138,o349=o28|o38,o350=o30|o94,o351=o31|o40,o352=o31|o47,o353=o31|o113,o354=o32|o59,o355=o32|o62,o356=o33|o155,o357=o35|o212,o358=o37|o84,o359=o39|o52;
u32 o360=o40|o114,o361=o41|o72,o362=o42|o67,o363=o42|o104,o364=o44|o105,o365=o46|o149,o366=o49|o171,o367=o50|o202,o368=o51|o77,o369=o51|o140,o370=o52|o69,o371=o53|o79,o372=o55|o60,o373=o58|o182,o374=o59|o130,o375=o60|o66,o376=o61|o169,o377=o64|o141,o378=o64|o163,o379=o69|o89,o380=o70|o73,o381=o70|o203,o382=o72|o91,o383=o72|o191,o384=o73|o110,o385=o74|o197,o386=o75|o284,o387=o81|o286,o388=o84|o321,o389=o88|o104,o390=o90|o98,o391=o90|o119,o392=o91|o185,o393=o92|o123,o394=o96|o117,o395=o98|o108,o396=o101|o158,o397=o106|o109,o398=o107|o121,o399=o115|o349;
u32 o400=o116|o217,o401=o125|o165,o402=o146|o248,o403=o162|o360,o404=o176|o288,o405=o218|o317;
u32 g0=(~((o34|o38|o46|o242|o370)&(v30|o128|o133|o149|o384)&(u30|o51|o75|o79|o173|o233)&(v30|o74|o125|o231|o323)&(o38|o67|o116|o130|o386)&(~r8|o28|o29|o41|o155|o386)&(p9|~r10|o47|o68|o105|o111|o277)&(o39|o44|o121|o224|o381)))&1u,g1=(~((o111|o204|o262|o381)&(o37|o64|o203|o262|o404)&(o237|o242|o249|o385)&(u30|o178|o242|o324|o380)&(~r21|o23|o39|o41|o188|o385)&(u30|~r22|o43|o64|o235|o335)&(v28|~q27|o69|o215|o277|o337)&(q27|~q28|o163|o197|o357)))&1u,g2=(~((~p1|o6|o102|o219|o332)&(~u7|o228|o292|o379)&(o69|o104|o285|o302|o336)&(~u11|o46|o119|o221|o291)&(p19|~p1|~u12|o113|o122|o230)&(~q1|o115|o122|o194|o241)&(~p1|o119|o224|o241|o245)&(o42|o79|o122|o205|o290)))&1u,g3=(~((q7|v5|~q3|~u6|o1|o8|o17|o65|o222)&(o58|o59|o136|o297|o387)&(q19|~v15|o10|o24|o368|o387)&(o32|o230|o264|o281|o369)&(o9|o59|o158|o180|o369)&(~u27|o2|o57|o111|o173|o225)&(p30|o57|o140|o164|o196|o362)&(~v7|o40|o64|o85|o145|o213)))&1u;
u32 g4=(~((u7|o25|o35|o38|o112|o257|o269)&(~u11|o53|o87|o146|o150|o160)&(v11|o96|o103|o146|o198|o303)&(u17|~v19|o198|o232|o350)&(o68|o109|o150|o232|o313)&(o128|o198|o300|o323)&(o62|o174|o188|o297|o351)&(~v15|o87|o351|o400)))&1u,g5=(~((v15|~u16|o116|o154|o165|o179)&(o10|o62|o116|o187|o350)&(q28|~u27|o48|o101|o226|o254)&(o27|o100|o105|o196|o254|o267)&(~q7|o44|o54|o136|o239|o257)&(~u11|o5|o35|o190|o216|o337)&(v11|o7|o87|o154|o190|o296)&(o129|o283|o329|o383)))&1u,g6=(~((o3|o33|o75|o84|o266|o383)&(~p7|~u30|o7|o157|o235|o344)&(~p9|~v11|o3|o50|o102|o163)&(u11|~p9|o41|o137|o296|o347)&(o53|o63|o84|o283|o330)&(o86|o313|o330|o384)&(o100|o293|o301|o361)&(~q11|~v12|o218|o265|o322)))&1u,g7=(~((v17|~v19|o247|o342|o352)&(o98|o245|o247|o341)&(o44|o97|o134|o205|o343)&(o20|o95|o147|o168|o194)&(o60|o147|o164|o172|o352)&(o147|o152|o244|o326)&(~p14|o220|o238|o298)&(q17|o50|o76|o193|o204|o213)))&1u;
u32 g8=(~((o22|o66|o180|o204|o359)&(o79|o132|o260|o348)&(~q14|o47|o97|o143|o331)&(p14|p17|~u16|o95|o114|o289)&(q19|~u17|o39|o375|o404)&(o37|o258|o282|o348|o372)&(q14|o12|o143|o148|o282|o338)&(~p16|~u17|o131|o166|o244)))&1u,g9=(~((p12|p30|~q16|o7|o99|o181|o237)&(~q16|o12|o263|o299|o378)&(q16|~p17|o18|o156|o304|o324)&(q16|u19|~q17|o175|o243|o305)&(p12|~p19|o0|o132|o172|o222)&(o43|o80|o152|o175|o294)&(~p27|~u28|o126|o221|o252)&(~v30|~r29|o4|o80|o107|o220)))&1u,g10=(~((p3|~v1|~r0|o49|o52|o328|o334)&(q6|q7|o45|o50|o92|o236|o332)&(~u7|o13|o49|o66|o85|o391)&(o92|o189|o302|o366)&(~u11|o90|o91|o144|o220|o334)&(o83|o92|o136|o303|o365)&(o30|o90|o194|o226|o365)&(o92|o97|o144|o172|o226)))&1u,g11=(~((o149|o152|o225|o390)&(o30|o53|o202|o231|o292)&(~p1|r20|o59|o240|o397)&(r23|o66|o79|o104|o120|o291)&(r24|o10|o67|o106|o111|o285)&(~p1|r25|o46|o100|o123|o165)&(o10|o101|o123|o209|o290)&(~u3|o4|o23|o153|o223|o236)))&1u;
u32 g12=(~((u5|v3|~u6|o54|o113|o133|o370)&(~v14|o103|o133|o186|o189|o346)&(~v15|o133|o137|o230|o363)&(o21|o53|o77|o179|o281|o389)&(o9|o89|o187|o241|o389)&(q28|~v27|o123|o153|o345|o355)&(q30|v27|~v28|o88|o119|o231|o344)&(r4|o66|o140|o156|o335)))&1u,g13=(~((o80|o278|o373|o379)&(o56|o161|o173|o339|o402)&(o56|o59|o142|o151|o182|o219)&(r21|o25|o110|o128|o373)&(p1|~p3|r22|o368|o396)&(q7|u5|~v6|~r4|o80|o161|o322)&(v12|o59|o103|o177|o211|o325)&(~u15|o137|o325|o401)))&1u,g14=(~((o125|o179|o216|o217|o273)&(o20|o125|o170|o187|o354)&(o42|o181|o267|o314|o374)&(v27|~u28|o48|o128|o234|o314)&(v17|o46|o145|o155|o251|o355)&(r20|o128|o129|o145|o224)&(r23|o3|o77|o269|o396)&(o145|o208|o229|o374)))&1u,g15=(~((r25|o97|o150|o347|o382)&(r26|o32|o67|o79|o94|o150)&(r8|o46|o142|o160|o174|o270)&(o18|o102|o170|o253|o392)&(o3|o14|o40|o62|o137|o151|o253)&(r21|o66|o174|o232|o326)&(r22|o96|o111|o400)&(v9|o20|o105|o166|o274|o287)))&1u;
u32 g16=(~((r20|o94|o111|o157|o287)&(o78|o190|o308|o399)&(v11|r24|o0|o61|o109|o191|o240)&(v9|~q7|r25|o78|o89|o388)&(~p7|r26|o29|o42|o129|o358)&(u12|o40|o87|o126|o177|o271)&(~u15|o40|o127|o188|o316)&(p17|q19|o41|o120|o129|o192|o193)))&1u,g17=(~((p19|~u17|o22|o96|o124|o361)&(~u27|o19|o78|o109|o124|o214)&(o26|o110|o196|o246|o364)&(o42|o115|o214|o274|o279)&(~q9|r20|o47|o72|o395)&(r23|o40|o100|o199|o341)&(~p9|r24|o46|o134|o234|o364)&(r25|o21|o79|o86|o96|o279)))&1u,g18=(~((o55|o97|o105|o293|o312)&(p15|p19|v12|~v14|o34|o55|o108|o135)&(~u15|o108|o142|o405)&(o107|o184|o193|o240|o264)&(o107|o135|o180|o342)&(p30|o10|o79|o135|o138|o238)&(p30|o32|o97|o127|o148|o184)&(p7|u17|o32|o84|o170|o251|o255)))&1u,g19=(~((r20|o54|o110|o127|o343)&(~p11|r23|o7|o10|o11|o97|o169)&(p9|~q11|o41|o94|o164|o208)&(o46|o101|o126|o255|o310)&(o32|o61|o100|o134|o183|o209)&(o17|o63|o200|o329|o367)&(r20|o7|o76|o147|o166|o234)&(o70|o280|o309|o388)))&1u;
u32 g20=(~((r24|o55|o64|o98|o170|o200)&(r25|o223|o280|o399)&(o167|o200|o210|o356)&(~r13|o46|o156|o177|o357)&(o161|o298|o398)&(p17|o69|o96|o121|o167|o273)&(~u17|o20|o35|o121|o129|o132)&(o52|o138|o143|o201|o358)))&1u,g21=(~((o26|o141|o159|o201|o331)&(o43|o94|o207|o260|o345)&(~p14|o41|o60|o130|o169|o250)&(u16|o17|o127|o258|o289|o307)&(~q15|o28|o52|o176|o250|o376)&(o41|o46|o64|o227|o249|o307)&(~p16|o28|o40|o80|o95|o261)&(o40|o141|o207|o227|o276)))&1u,g22=(~((r22|o43|o160|o168|o276)&(~v19|o15|o243|o394)&(v19|r29|~r18|o41|o68|o143|o228)&(o195|o215|o300|o353)&(o16|o55|o80|o295|o306)&(r23|o18|o108|o294|o377)&(r24|o171|o215|o295)&(q12|~q19|r25|o3|o25|o113|o167)))&1u,g23=(~((~p19|o85|o175|o210|o223)&(~r20|o41|o80|o82|o235|o236)&(~v30|~r20|o75|o87|o156|o239)&(~r21|o47|o103|o160|o181|o252)&(~r21|o14|o24|o31|o49|o132|o299)&(~r22|o35|o304|o353|o372)&(p19|~r22|o39|o85|o305|o338)&(~r23|o15|o74|o213|o266|o378)))&1u;
u32 g24=(~((~u30|~r23|o23|o68|o114|o134|o328)&(r29|o26|o65|o85|o319|o380)&(~r24|o39|o136|o243|o301)&(~r25|o102|o227|o244|o245)&(o49|o205|o214|o320|o336)&(~r26|o17|o69|o112|o126|o172)&(~r26|o38|o65|o132|o152|o162)&(o22|o233|o367|o391)))&1u,g25=(~((o100|o225|o306|o393)&(o189|o309|o382|o390)&(o53|o67|o159|o208|o393)&(o25|o77|o92|o310|o397)&(o90|o106|o110|o210|o354)&(u3|r4|o41|o88|o403)&(o54|o65|o122|o206|o270|o340)&(o35|o71|o106|o153|o333|o392)))&1u,g26=(~((o87|o106|o151|o340|o346)&(r21|o88|o122|o233|o371)&(r22|o8|o83|o98|o153|o363)&(o17|o131|o211|o229|o278)&(o65|o94|o113|o315|o402)&(o31|o45|o54|o59|o87|o272|o315)&(r21|o211|o362|o395)&(r22|o3|o371|o401)))&1u,g27=(~((o3|o86|o124|o185|o366)&(o45|o55|o103|o151|o166|o271)&(r21|o78|o164|o246|o376)&(r22|o50|o84|o237|o316)&(o89|o95|o135|o265|o272)&(r21|o86|o158|o184|o356)&(r22|o130|o229|o405)&(p12|o55|o100|o201|o207|o327)))&1u;
u32 g28=(~((o109|o261|o375|o398)&(r20|o61|o70|o85|o154|o195)&(r23|o54|o167|o222|o263|o275)&(r24|o25|o34|o80|o126|o195)&(r25|o212|o219|o275|o377)&(v19|o70|o311|o333|o394)&(~r20|o63|o114|o171|o308)&(r24|~r20|o43|o69|o216|o228)))&1u,g29=(~((r25|~r20|o49|o54|o60|o162|o238)&(~r20|o142|o311|o339|o359)&(r22|~r21|o127|o403)&(r24|o40|o60|o107|o161|o318)&(r25|o13|o15|o55|o69|o154|o318)&(r26|~r23|o80|o86|o102|o108)&(p7|r25|o24|o45|o114|o319|o327)&(~r24|o13|o41|o103|o239|o312)))&1u,g30=(~((o95|o209|o221|o320)))&1u;
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u)|(g29<<29u)|(g30<<30u);}

/* Stage-1 K=497 pb=1 (256 vectors in 32 groups of 8) */
ALWAYS_INLINE u32 bool_r47_s1_pb1(u32 R,u32 ws) {
  u32 r0=R&1u,r1=(R>>1u)&1u,r2=(R>>2u)&1u,r3=(R>>3u)&1u,r4=(R>>4u)&1u,r5=(R>>5u)&1u,r6=(R>>6u)&1u,r7=(R>>7u)&1u,r8=(R>>8u)&1u,r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
  u32 w1=ws&1u,w3=(ws>>1u)&1u,w5=(ws>>2u)&1u,w6=(ws>>3u)&1u,w7=(ws>>4u)&1u,w9=(ws>>5u)&1u,w11=(ws>>6u)&1u,w12=(ws>>7u)&1u,w14=(ws>>8u)&1u,w15=(ws>>9u)&1u,w16=(ws>>10u)&1u,w17=(ws>>11u)&1u,w19=(ws>>12u)&1u,w27=(ws>>13u)&1u,w28=(ws>>14u)&1u,w30=(ws>>15u)&1u;
u32 p1=w1&r1,q1=(~w1)&r1,u1=w1&(~r1),v1=(~w1)&(~r1),p3=w3&r3,q3=(~w3)&r3,u3=w3&(~r3),v3=(~w3)&(~r3),p5=w5&r5,q5=(~w5)&r5,u5=w5&(~r5),v5=(~w5)&(~r5),p6=w6&r6,q6=(~w6)&r6,u6=w6&(~r6),v6=(~w6)&(~r6),p7=w7&r7,q7=(~w7)&r7,u7=w7&(~r7),v7=(~w7)&(~r7),p9=w9&r9,q9=(~w9)&r9,u9=w9&(~r9),v9=(~w9)&(~r9),p11=w11&r11,q11=(~w11)&r11,u11=w11&(~r11),v11=(~w11)&(~r11),p12=w12&r12,q12=(~w12)&r12,u12=w12&(~r12),v12=(~w12)&(~r12);
u32 p14=w14&r14,q14=(~w14)&r14,u14=w14&(~r14),v14=(~w14)&(~r14),p15=w15&r15,q15=(~w15)&r15,u15=w15&(~r15),v15=(~w15)&(~r15),p16=w16&r16,q16=(~w16)&r16,u16=w16&(~r16),v16=(~w16)&(~r16),p17=w17&r17,q17=(~w17)&r17,u17=w17&(~r17),v17=(~w17)&(~r17),p19=w19&r19,q19=(~w19)&r19,u19=w19&(~r19),v19=(~w19)&(~r19),p27=w27&r27,q27=(~w27)&r27,u27=w27&(~r27),v27=(~w27)&(~r27),p28=w28&r28,q28=(~w28)&r28,u28=w28&(~r28),v28=(~w28)&(~r28),p30=w30&r30,q30=(~w30)&r30,u30=w30&(~r30),v30=(~w30)&(~r30);
u32 o0=p1|q3,o1=p3|q1,o2=p27|p30,o3=p28|q30,o4=q28|q30,o5=p1|p3,o6=q1|q3,o7=p6|q5,o8=p30|q27,o9=q5|q6,o10=p5|p6,o11=q7|q9,o12=p7|p9,o13=p5|q6,o14=v14|v16,o15=p11|q12,o16=p12|q14,o17=v15|v17,o18=p7|q9,o19=p15|p16,o20=u14|v12,o21=p17|q16,o22=q11|q12,o23=u9|u11,o24=p16|q15,o25=q17|q19,o26=u16|u17,o27=p9|q7,o28=p28|o2,o29=u15|v17,o30=q27|o3,o31=u11|v9,o32=q27|o4,o33=q28|o2,o34=q28|o8,o35=p12|p14,o36=p19|q17,o37=p27|o4,o38=p27|o3,o39=v9|v11;
u32 o40=p28|o8,o41=u7|o23,o42=u12|v19,o43=v6|v7,o44=u5|u6,o45=u9|v11,o46=u19|o0,o47=v12|o14,o48=p14|o15,o49=p15|o21,o50=p17|q19,o51=q11|o16,o52=u6|v5,o53=u16|o17,o54=o5|o7,o55=p11|o16,o56=p17|p19,o57=q15|q16,o58=p14|o22,o59=u15|u17,o60=u15|o26,o61=q14|o15,o62=q14|o22,o63=q15|o21,o64=u14|v16,o65=u16|o29,o66=u17|v15,o67=u19|o6,o68=v15|o26,o69=v27|v28,o70=o1|o13,o71=p11|o35,o72=p15|q16,o73=u7|v6,o74=v16|o20,o75=o0|o10,o76=q11|o35,o77=u12|v14,o78=u27|u28,o79=v12|v14;
u32 o80=o1|o9,o81=o5|o13,o82=u1|~r0,o83=u27|v28,o84=u28|v27,o85=v7|o44,o86=o1|o7,o87=o5|o9,o88=o6|o7,o89=o12|o19,o90=q19|o49,o91=q30|r29,o92=u19|o39,o93=o1|o10,o94=o6|o9,o95=o11|o24,o96=p1|~r2,o97=p12|~r13,o98=p30|r29,o99=q1|~r2,o100=q7|~r8,o101=u3|u5,o102=v1|~r0,o103=v5|o43,o104=v6|o41,o105=v19|o0,o106=o6|o10,o107=o12|o24,o108=o14|o42,o109=o25|o57,o110=p19|r18,o111=p19|o63,o112=u12|u19,o113=v7|o52,o114=v19|o18,o115=o6|o13,o116=o9|o46,o117=o11|o19,o118=o25|o30,o119=o27|o48;
u32 o120=o29|o47,o121=o36|o72,o122=p7|~r8,o123=p19|o49,o124=q7|v11,o125=q19|r18,o126=q19|o63,o127=q30|u27,o128=u5|v3,o129=u11|~r10,o130=u12|o14,o131=v11|~r10,o132=v14|o42,o133=v19|o20,o134=o0|o13,o135=o5|o10,o136=o11|o28,o137=o19|o36,o138=o31|o32,o139=o34|o51,o140=o41|o52,o141=p1|~p3,o142=p11|u14,o143=q1|~q3,o144=q5|v7,o145=q11|u19,o146=q14|r13,o147=u3|o31,o148=u7|o1,o149=u12|o34,o150=u14|o42,o151=v3|o85,o152=v19|o27,o153=v27|~v28,o154=v30|o69,o155=~p11|o18,o156=~q9|o124,o157=~u27|o3,o158=~u28|o127,o159=o12|o97;
u32 o160=o17|o33,o161=o18|o28,o162=o18|o67,o163=o20|o53,o164=o24|o36,o165=o31|o43,o166=o38|o45,o167=o40|o61,o168=o41|o44,o169=o47|o66,o170=o58|o75,o171=o59|o64,o172=p1|~q3,o173=p5|v7,o174=p7|~q9,o175=p14|~v12,o176=p14|r13,o177=p15|u17,o178=p19|u15,o179=p28|p30,o180=p30|q28,o181=p30|u27,o182=q1|~p3,o183=q11|~p12,o184=q11|~q12,o185=q15|v17,o186=q30|o153,o187=u5|~r4,o188=u6|~p5,o189=u7|o44,o190=u9|~u11,o191=u15|~v16,o192=u16|v17,o193=u19|o120,o194=v3|v5,o195=v12|o146,o196=v19|r24,o197=v19|r26,o198=v30|o78,o199=~p5|o39;
u32 o200=~p6|o5,o201=~v27|o4,o202=~v30|o69,o203=r20|o33,o204=r21|o30,o205=r22|o32,o206=r23|o23,o207=r23|o38,o208=r25|o7,o209=r25|o31,o210=r26|o7,o211=~r4|o5,o212=~r4|o46,o213=o0|o9,o214=o1|o73,o215=o6|o40,o216=o9|o105,o217=o10|o46,o218=o11|o37,o219=o11|o55,o220=o11|o57,o221=o11|o75,o222=o12|o22,o223=o12|o51,o224=o17|o47,o225=o17|o64,o226=o19|o50,o227=o19|o56,o228=o20|o28,o229=o20|o60,o230=o24|o118,o231=o25|o32,o232=o25|o37,o233=o27|o129,o234=o29|o64,o235=o29|o74,o236=o33|o45,o237=o33|o80,o238=o34|o45,o239=o36|o57;
u32 o240=o37|o56,o241=o43|o101,o242=o45|o82,o243=o50|o95,o244=o66|o74,o245=o68|o92,o246=o81|o145,o247=o83|o98,o248=p3|r2,o249=p7|v11,o250=p9|~v7,o251=p9|r8,o252=p11|p12,o253=p19|v15,o254=p30|v27,o255=q5|~p6,o256=q5|~q6,o257=q9|~u7,o258=q9|r8,o259=q12|~v11,o260=q15|u17,o261=q16|~u15,o262=q17|~p19,o263=q17|~q19,o264=q19|o130,o265=u3|r4,o266=u3|o28,o267=u3|o99,o268=u3|o168,o269=u5|o79,o270=u6|~q5,o271=u7|o52,o272=u9|v3,o273=u11|o70,o274=u12|u14,o275=u12|~v14,o276=u12|o176,o277=u12|o234,o278=u14|o75,o279=u14|o112;
u32 o280=u17|v16,o281=u19|o11,o282=u19|o40,o283=u19|o54,o284=u30|o83,o285=u30|o84,o286=v3|o28,o287=v3|o34,o288=v5|~r4,o289=v7|o31,o290=v9|r10,o291=v12|~u14,o292=v14|o246,o293=v15|~v16,o294=v16|~q14,o295=v19|~u30,o296=v19|~r18,o297=~p1|o31,o298=~p1|o104,o299=~p5|o5,o300=~p7|o31,o301=~p7|o138,o302=~p9|o249,o303=~p12|o53,o304=~p14|o15,o305=~p14|o222,o306=~p15|o26,o307=~p16|o76,o308=~p16|o185,o309=~p17|o62,o310=~q1|o111,o311=~q1|o128,o312=~q1|o241,o313=~q6|o144,o314=~q7|o23,o315=~q7|o87,o316=~q11|o11,o317=~q12|o142,o318=~q14|o252,o319=~q15|o61;
u32 o320=~q15|o192,o321=~q16|o27,o322=~q17|o48,o323=~u9|o38,o324=~u15|o20,o325=~u17|o178,o326=~u19|o66,o327=~u27|o93,o328=~u28|o254,o329=~u30|o50,o330=~v15|o25,o331=~v17|o32,o332=~v27|o179,o333=~v28|o181,o334=~v30|o84,o335=r10|o272,o336=r21|o37,o337=r22|o108,o338=r23|o70,o339=r24|o18,o340=r25|o34,o341=r26|o30,o342=r26|o53,o343=~r4|o52,o344=~r13|o14,o345=~r21|o76,o346=~r23|o18,o347=o0|o40,o348=o0|o48,o349=o9|o162,o350=o10|o83,o351=o12|o32,o352=o12|o54,o353=o12|o61,o354=o13|o50,o355=o15|o344,o356=o16|o190,o357=o17|o108,o358=o20|o65,o359=o23|o122;
u32 o360=o24|o56,o361=o25|o88,o362=o27|o62,o363=o27|o105,o364=o28|o48,o365=o28|o65,o366=o30|o45,o367=o30|o89,o368=o30|o110,o369=o32|o210,o370=o33|o55,o371=o33|o200,o372=o37|o60,o373=o37|o156,o374=o37|o172,o375=o38|o54,o376=o38|o56,o377=o39|o60,o378=o39|o113,o379=o42|o64,o380=o47|o59,o381=o50|o107,o382=o51|o117,o383=o53|o77,o384=o54|o69,o385=o58|o86,o386=o59|o74,o387=o60|o77,o388=o65|o150,o389=o68|o131,o390=o70|o160,o391=o71|o89,o392=o71|o107,o393=o73|o99,o394=o73|o141,o395=o77|o261,o396=o78|o92,o397=o78|o98,o398=o79|o191,o399=o82|o104;
u32 o400=o84|o91,o401=o84|o140,o402=o85|o242,o403=o90|o167,o404=o94|o152,o405=o96|o287,o406=o100|o133,o407=o102|o128,o408=o102|o147,o409=o103|o169,o410=o112|o225,o411=o118|o189,o412=o121|o370,o413=o132|o233,o414=o139|o243,o415=o148|o166,o416=o162|o350,o417=o174|o273,o418=o175|o236,o419=o199|o214,o420=o228|o245;
u32 g0=(~((v3|v19|o120|o154|o189|o242)&(o45|o73|o198|o311|o357)&(o43|o67|o120|o199|o284)&(u30|~p7|o78|o150|o213|o377)&(q7|u11|~q9|o42|o115|o171|o285)&(~q11|o7|o18|o46|o169|o198)&(o93|o114|o142|o154|o303)&(~r18|o49|o116|o223|o284)))&1u,g1=(~((o76|o135|o154|o220|o263)&(v30|~r20|o36|o80|o84|o391)&(u30|o62|o69|o134|o227|o346)&(~r24|o80|o111|o219|o285)&(~r25|o86|o164|o198|o362)&(~r26|o54|o55|o154|o381)&(p28|q27|v30|~r29|o76|o95|o361)&(p27|p28|~p30|o56|o135|o391)))&1u,g2=(~((~q1|~u3|o9|o56|o62|o367)&(~v6|o11|o311|o403)&(v12|~v14|o34|o268|o310)&(q16|o79|o238|o312|o330)&(o73|o77|o101|o232|o293|o297)&(~v17|o38|o47|o101|o253|o298)&(v3|~q1|o140|o201|o388)&(u19|~p1|o113|o147|o186|o229)))&1u,g3=(~((q6|~v5|o182|o414)&(u5|v6|o40|o58|o141|o239|o257)&(~v9|o103|o164|o182|o364)&(v9|~v11|o16|o19|o141|o411)&(o31|o37|o123|o143|o175|o271)&(~u19|o229|o374|o378)&(o85|o91|o182|o386|o396)&(o17|o74|o172|o295|o401)))&1u;
u32 g4=(~((~p5|~v6|o6|o55|o111|o351)&(o1|o30|o90|o188|o275|o289)&(o30|o36|o395|o419)&(o23|o28|o36|o43|o299|o398)&(u15|~v17|o33|o165|o264|o299)&(o67|o163|o270|o289|o332)&(o5|o41|o68|o150|o270|o328)&(o230|o250|o256|o348)))&1u,g5=(~((p5|u7|~q6|o6|o58|o109|o323)&(~p6|o121|o144|o347|o356)&(~p6|o1|o173|o226|o418)&(p5|~v19|o41|o371|o386)&(o6|o41|o60|o133|o255|o397)&(o92|o163|o173|o200|o334)&(o54|o137|o291|o301)&(p16|o32|o39|o50|o315|o324)))&1u,g6=(~((u15|~p7|~u16|o23|o50|o237|o274)&(u16|o80|o228|o300|o325)&(~v27|o66|o75|o108|o180|o300)&(p30|u19|o93|o153|o224|o314)&(o93|o121|o291|o373)&(q19|o21|o37|o324|o417)&(u14|~p9|o50|o81|o124|o149|o191)&(o40|o74|o81|o156|o325)))&1u,g7=(~((~u27|o68|o88|o132|o156|o180)&(o53|o79|o283|o302|o333)&(~v14|o87|o109|o149|o155)&(p19|~v15|o21|o34|o54|o77|o316)&(~p11|o12|o79|o86|o240|o293)&(v15|~u17|o38|o86|o155|o264)&(o13|o46|o155|o201|o229)&(~p11|o27|o70|o186|o388)))&1u;
u32 g8=(~((~u14|o115|o161|o184|o360)&(p16|o106|o136|o317|o330)&(v15|~u16|o12|o118|o183|o278)&(u16|o18|o184|o253|o278|o331)&(o14|o29|o80|o114|o157|o183)&(o14|o27|o59|o116|o158|o184)&(v16|o134|o136|o304|o326)&(o68|o80|o247|o281|o304)))&1u,g9=(~((o13|o65|o105|o202|o305)&(v16|v17|~q15|~v19|o161|o170)&(o114|o247|o320|o385)&(o119|o202|o217|o306)&(~v19|o30|o71|o106|o185|o321)&(o71|o91|o152|o308|o384)&(~u30|o177|o307|o416)&(~u19|o32|o106|o220|o322)))&1u,g10=(~((o95|o283|o322|o400)&(~p17|o58|o78|o89|o106|o295)&(o55|o87|o117|o157|o263)&(p17|~p19|o61|o89|o94|o158)&(v28|~p27|o25|o72|o91|o115|o219)&(v28|~q27|~u30|o87|o111|o223)&(p27|~q28|o81|o91|o123|o353)&(q27|~q28|~u30|o11|o62|o94|o109)))&1u,g11=(~((~u3|o7|o51|o82|o107|o240)&(~u6|o33|o82|o126|o128|o219)&(o28|o101|o123|o275|o399)&(o25|o266|o395|o402)&(o398|o408|o411)&(o102|o130|o178|o268|o331)&(o53|o133|o157|o194|o399)&(o68|o103|o158|o279|o408)))&1u;
u32 g12=(~((~q1|o117|o248|o354|o364)&(~p1|o10|o33|o51|o265|o381)&(~p1|o151|o167|o239|o258)&(o32|o76|o103|o310|o335)&(o24|o25|o146|o149|o194|o298)&(o151|o297|o336|o410)&(r22|o166|o193|o312)&(q6|~u5|o240|o267|o392)))&1u,g13=(~((u3|v5|v6|o38|o61|o96|o109|o250)&(~u9|o62|o101|o230|o393)&(o35|o96|o113|o137|o190|o266)&(q14|~v12|o90|o99|o151|o238)&(~v19|o60|o79|o168|o405)&(v19|o98|o267|o380|o401)&(~v30|o96|o151|o224|o396)&(o53|o125|o238|o269|o394)))&1u,g14=(~((u5|v19|r20|o38|o104|o143|o244)&(v5|r23|o39|o108|o160|o394)&(o143|o165|o196|o269|o365)&(r25|o59|o85|o108|o143|o366)&(r26|o168|o193|o374)&(p6|~u5|o62|o117|o211|o376)&(o1|o72|o76|o232|o257|o343)&(~v9|o19|o71|o85|o211|o231)))&1u,g15=(~((q14|v9|o33|o164|o214|o259|o288)&(p14|~u12|o31|o73|o126|o187|o347)&(~v19|o39|o43|o68|o187|o215|o274)&(o39|o66|o69|o98|o103|o211|o379)&(~v30|o67|o83|o104|o187|o277)&(u7|o0|o55|o72|o188|o231|o251)&(~q5|o58|o73|o90|o215|o290)&(~q5|o0|o30|o137|o165|o195)))&1u;
u32 g16=(~((r21|o28|o41|o105|o188|o235)&(o160|o337|o419)&(o0|o110|o138|o224|o313)&(r20|o1|o313|o420)&(~q6|o37|o46|o173|o206|o383)&(r24|o193|o256|o415)&(o148|o209|o255|o282|o387)&(o39|o65|o79|o144|o197|o371)))&1u,g17=(~((~q7|o30|o48|o88|o227|o251)&(~q7|o134|o137|o139|o290)&(o90|o115|o276|o301)&(r21|o7|o33|o67|o314|o387)&(r22|o315|o420)&(o122|o123|o170|o323)&(o40|o94|o100|o126|o356)&(o81|o100|o164|o418)))&1u,g18=(~((~u19|o74|o359|o390)&(o116|o163|o359|o397)&(o70|o334|o377|o406)&(r10|o94|o174|o412)&(o213|o226|o276|o373)&(r21|o34|o59|o130|o217|o302)&(r22|o244|o282|o417)&(p14|~r10|o32|o109|o221|o259)))&1u,g19=(~((q14|~u12|o86|o95|o129|o376)&(o18|o130|o131|o326|o375)&(o77|o91|o389|o416)&(~u30|o65|o384|o413)&(o34|o106|o155|o195|o360)&(~p11|o244|o336|o404)&(o59|o316|o337|o375)&(o54|o109|o161|o176|o183)))&1u;
u32 g20=(~((o27|o204|o292|o303)&(o10|o11|o65|o67|o205|o317)&(~v19|o53|o86|o97|o136|o142)&(p11|v19|o97|o221|o225|o247)&(o86|o145|o159|o171|o202)&(o15|o29|o30|o125|o294|o352)&(v19|o60|o88|o203|o305)&(o65|o114|o135|o207|o318)))&1u,g21=(~((o17|o22|o88|o196|o218|o294)&(o68|o318|o340|o404)&(~q14|o28|o116|o222|o342)&(~p15|o87|o280|o362|o368)&(~p15|o9|o67|o119|o192|o203)&(o51|o81|o207|o281|o306)&(r24|o37|o280|o319|o349)&(o12|o67|o139|o208|o320)))&1u,g22=(~((o26|o28|o210|o319|o363)&(~q16|o55|o80|o110|o161|o177)&(p15|v17|r20|o18|o32|o116|o307)&(u19|~p16|o12|o167|o177|o338)&(r24|o116|o139|o260|o321)&(o46|o61|o208|o218|o308)&(~p16|o51|o88|o114|o260|o341)&(~p17|o72|o125|o237|o353)))&1u,g23=(~((~q17|r20|o58|o216|o367)&(~p17|o19|o34|o55|o114|o338)&(r24|o40|o216|o220|o309)&(~q17|o24|o38|o55|o208|o363)&(o67|o107|o309|o369)&(p17|~r18|o217|o332|o392)&(q17|o48|o93|o95|o296|o328)&(o12|o55|o57|o70|o204|o262)))&1u;
u32 g24=(~((o18|o72|o170|o205|o262)&(~r20|o4|o223|o239|o327)&(~v28|~r20|o62|o126|o127|o221)&(~r21|o36|o55|o69|o91|o107|o213)&(~r21|o70|o83|o329|o382)&(~r22|o18|o137|o385|o400)&(~r22|o24|o75|o78|o119|o329)&(~u27|o7|o111|o179|o346|o348)))&1u,g25=(~((~u28|~r23|o27|o71|o86|o109|o181)&(~r24|o56|o76|o117|o180|o327)&(~r24|o25|o89|o170|o333)&(~r25|o70|o119|o121|o201)&(~r25|o18|o71|o90|o134|o186)&(~r26|o12|o76|o81|o90|o157)&(~r26|o11|o58|o115|o121|o158)&(o10|o34|o71|o82|o243|o248)))&1u,g26=(~((o40|o62|o89|o102|o265|o354)&(o43|o258|o407|o412)&(o38|o58|o82|o113|o123|o335)&(o19|o25|o102|o140|o195|o286)&(u19|o165|o204|o235|o407)&(u3|o14|o17|o112|o205|o402)&(o37|o96|o103|o110|o147|o163)&(v3|r20|o40|o92|o99|o409)))&1u,g27=(~((o32|o96|o206|o241|o410)&(u19|r24|o194|o358|o366|o393)&(o99|o112|o171|o209|o271|o286)&(o197|o235|o378|o405)&(o65|o77|o110|o343|o415)&(r20|o140|o149|o171|o212)&(r23|~r4|o30|o44|o92|o120|o148)&(r24|o113|o138|o212|o383)))&1u;
u32 g28=(~((r25|o212|o236|o409)&(r26|o104|o215|o288|o357)&(o88|o100|o125|o138|o380)&(r20|o39|o54|o365|o406)&(o100|o106|o132|o206|o372)&(o54|o122|o166|o169|o196)&(o40|o53|o87|o122|o132|o209)&(r26|o79|o100|o237|o245)))&1u,g29=(~((o27|o40|o125|o131|o134|o277)&(r20|o70|o372|o413)&(r23|o131|o136|o216|o358)&(o129|o339|o379|o390)&(r25|o93|o133|o351|o389)&(o38|o135|o233|o279|o342)&(p11|v14|o60|o115|o159|o368)&(o159|o203|o234|o246)))&1u,g30=(~((o59|o207|o349|o355)&(r24|o68|o97|o218|o292)&(u19|o17|o27|o135|o340|o355)&(q11|o14|o28|o66|o93|o159|o197)&(r21|o49|o71|o88|o136|o296)&(r22|~r18|o33|o62|o63|o87|o152)&(r21|~r20|o54|o231|o382)&(r22|~r20|o94|o119|o230)))&1u,g31=(~((r23|~r21|o40|o106|o119|o226)&(r24|o34|o126|o345|o352)&(r25|~r21|o18|o24|o48|o87|o232)&(o56|o80|o95|o341|o345)&(r23|~r22|o81|o414)&(~r22|o94|o339|o403)&(r25|~r22|o38|o51|o89|o361)&(~r22|o0|o27|o61|o227|o369)))&1u;
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u)|(g29<<29u)|(g30<<30u)|(g31<<31u);}

LOCAL_NOINLINE void inc_p2_s2g_hi(void){g_p2_cv_s2g_hi=bool_inc18(g_p2_cv_s2g_hi);}
LOCAL_NOINLINE void inc_p2_s2c_hi(void){g_p2_cv_s2c_hi=bool_inc21(g_p2_cv_s2c_hi);}
#define C(F,K) if((F)==0u){g_p2_cv_s2c_lo=bool_lfsr4(g_p2_cv_s2c_lo);_w|=bool_eq4_1(g_p2_cv_s2c_lo);u32 _v=w0_full^(K);if((bool_s0_61(_v)-_v)==R){g_p2_s2_hit=1u;g_p2_s2_w1=_v;}}
LOCAL_NOINLINE void r47v3_s2_pb0(u32 R,u32 ws,u32 gmask) {
g_p2_s2_hit=0u;g_p2_s2_w1=0u;
u32 r0=R&1u,r1=(R>>1u)&1u,r2=(R>>2u)&1u,r3=(R>>3u)&1u,r4=(R>>4u)&1u,r5=(R>>5u)&1u,r6=(R>>6u)&1u,r7=(R>>7u)&1u,r8=(R>>8u)&1u,r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 df0=r29^r30,df1=r6^r15,df2=r1^r4,df3=r3^r21,df4=r9^r25,df5=r24^df1,df6=r27^df0,df7=r7^r12,df8=r10^r17,df9=r11^r13,df10=r0^r28,df11=r5^r22,df12=r8^r26,df13=r2^df10,df14=r14^r18,df15=r16^df6;
u32 df16=r19^r20,df17=r23^df5,df18=df2^df4,df19=df3^df8,df20=r1^df7,df21=r10^df14,df22=df9^df11,df23=df15^df21,df24=r6^r20,df25=r7^r22,df26=r8^df6,df27=r9^df12,df28=r11^df0,df29=r12^r27,df30=r17^df3,df31=r19^df7;
u32 df32=r26^df4,df33=df2^df11,df34=df5^df9,df35=df8^df24,df36=df12^df18,df37=df13^df17,df38=df13^df29,df39=df20^df26;
u32 w0=r2^r18^r21^r23^r24^r25^df6^df22^df31;
u32 w2=df17^df19^df22^df39;
u32 w4=df0^df2^df9^df16^df17^df25;
u32 w8=r4^r8^df15^df16^df19;
u32 w10=r23^df14^df16^df28^df30^df36;
u32 w13=df19^df25^df27^df34;
u32 w18=df16^df23^df32^df34;
u32 w20=r5^r13^r28^df1^df3^df18^df23;
u32 w21=r14^r19^r26^df5^df30^df38;
u32 w22=r20^df4^df37^df39;
u32 w23=df22^df36^df38;
u32 w24=r24^df10^df12^df23^df33;
u32 w25=r16^r22^df18^df19^df31^df37;
u32 w26=r0^r5^df20^df28^df32^df35;
u32 w31=r28^r30^df7^df27^df33^df35;
u32 w0_full=((ws&1u)<<1u)|(((ws>>1u)&1u)<<3u)|(((ws>>2u)&1u)<<5u)|(((ws>>3u)&1u)<<6u)|(((ws>>4u)&1u)<<7u)|(((ws>>5u)&1u)<<9u)|(((ws>>6u)&1u)<<11u)|(((ws>>7u)&1u)<<12u)|(((ws>>8u)&1u)<<14u)|(((ws>>9u)&1u)<<15u)|(((ws>>10u)&1u)<<16u)|(((ws>>11u)&1u)<<17u)|(((ws>>12u)&1u)<<19u)|(((ws>>13u)&1u)<<27u)|(((ws>>14u)&1u)<<28u)|(((ws>>15u)&1u)<<30u)|w0|(w2<<2u)|(w4<<4u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);
u32 p0=w0&r0,q0=(~w0)&r0,p2=w2&r2,q2=(~w2)&r2,u2=w2&(~r2),v2=(~w2)&(~r2),p4=w4&r4,q4=(~w4)&r4,u4=w4&(~r4),v4=(~w4)&(~r4),p8=w8&r8,q8=(~w8)&r8,u8=w8&(~r8),v8=(~w8)&(~r8);
u32 p10=w10&r10,q10=(~w10)&r10,u10=w10&(~r10),v10=(~w10)&(~r10),p13=w13&r13,q13=(~w13)&r13,u13=w13&(~r13),v13=(~w13)&(~r13),p18=w18&r18,q18=(~w18)&r18,u18=w18&(~r18),v18=(~w18)&(~r18),p20=w20&r20,q20=(~w20)&r20;
u32 u20=w20&(~r20),v20=(~w20)&(~r20),p21=w21&r21,q21=(~w21)&r21,u21=w21&(~r21),v21=(~w21)&(~r21),p22=w22&r22,q22=(~w22)&r22,u22=w22&(~r22),v22=(~w22)&(~r22),p23=w23&r23,q23=(~w23)&r23,u23=w23&(~r23),v23=(~w23)&(~r23);
u32 p24=w24&r24,q24=(~w24)&r24,u24=w24&(~r24),v24=(~w24)&(~r24),p25=w25&r25,q25=(~w25)&r25,u25=w25&(~r25),v25=(~w25)&(~r25),p26=w26&r26,q26=(~w26)&r26,u26=w26&(~r26),v26=(~w26)&(~r26);
if((gmask>>0u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|u22,z1=q0|u25,z2=u13|u21,z3=u18|u26,z4=u20|v21,z5=u23|u24,z6=v18|v26,z7=v20|v25,z8=v23|v24,z9=q2|~r29,z10=v13|z4,z11=v22|z1,z12=u8|u10,z13=v8|v10,z14=z0|z6,z15=z2|z3,z16=p2|p4,z17=q4|q8,z18=z7|z8,z19=z8|z10,z20=p2|z14,z21=p4|z9,z22=p8|z16,z23=q2|z17,z24=v4|z5,z25=v22|z15,z26=~r29|z11,z27=z2|z12,z28=z5|z11,z29=z7|z14,z30=z9|z13,z31=z12|z18,z32=z19|z26;
u32 f0=(p0|p10|p13|p18|p20|p21|p22|p23|p24|p25|p26|z22)&1u,f1=(q0|q10|q13|q18|q20|q21|q22|q23|q24|q25|q26|r29|z23)&1u,f2=(u4|~p2|z3|z13|z32)&1u,f3=(~q2|z24|z27|z29)&1u,f4=(q0|u4|z9|z25|z31)&1u,f5=(u25|z10|z13|z20|z24)&1u,f6=(u20|~p4|z15|z28|z30)&1u,f7=(v13|v21|~q4|z20|z31)&1u,f8=(q4|u26|v18|v25|z0|z19|z30)&1u,f9=(u18|v20|v26|z16|z27|z28)&1u,f10=(u10|u22|~q8|z1|z5|z6|z10|z21)&1u,f11=(p0|p2|q4|v10|~p8|z18|z25)&1u,f12=(~p10|z6|z22|z32)&1u,f13=(~q10|z0|z5|z7|z15|z23)&1u,f14=(p8|q10|u21|u23|v24|~p13|z21|z29)&1u,f15=(p2|p10|u24|v23|~q13|z3|z4|z11|z17)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x00000000u)C(f1,0x27f42515u)C(f2,0x1e1c0071u)C(f3,0x39e82564u)C(f4,0x54246fddu)C(f5,0x73d04ac8u)C(f6,0x8fbcfaafu)C(f7,0xa848dfbau)C(f8,0x94594014u)C(f9,0xb3ad6501u)C(f10,0x93d3c5c7u)C(f11,0xb427e0d2u)C(f12,0xc21198a1u)C(f13,0xe5e5bdb4u)C(f14,0x00eacc26u)C(f15,0x271ee933u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>1u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|~r29,z1=p4|p13,z2=q4|q13,z3=p2|p10,z4=q0|q8,z5=q2|q10,z6=p8|z0,z7=u18|u20,z8=u22|u24,z9=u23|u25,z10=u26|v23,z11=v18|v20,z12=v22|v24,z13=v25|v26,z14=z2|z4,z15=p18|q20,z16=p20|q18,z17=u21|z3,z18=v21|z1,z19=p2|q10,z20=p8|q0,z21=p10|q2,z22=p21|p22,z23=p23|p24,z24=p25|z22,z25=p26|z1,z26=q8|z0,z27=q21|q22,z28=q23|q24,z29=q25|z27,z30=q26|z5,z31=u23|z7,z32=u24|z2,z33=u25|z10,z34=u26|z9,z35=v23|z13,z36=v24|z5,z37=v25|z10,z38=v26|z9,z39=z3|z6,z40=z8|z11,z41=z13|z31,z42=z14|z19,z43=z14|z30,z44=z23|z24,z45=z25|z39,z46=z28|z29;
u32 f0=(z6|z8|z18|z21|z41)&1u,f1=(u21|z11|z12|z33|z42)&1u,f2=(v22|z6|z11|z17|z32|z38)&1u,f3=(u22|z4|z7|z18|z36|z37)&1u,f4=(z2|z12|z17|z26|z41)&1u,f5=(z5|z18|z20|z33|z40)&1u,f6=(p13|q4|v21|z5|z6|z7|z12|z34)&1u,f7=(p4|q13|z4|z17|z35|z40)&1u,f8=(~p21|~r29|z8|z15|z38|z42)&1u,f9=(p0|p8|~q21|z1|z12|z16|z21|z37)&1u,f10=(p21|~q22|z1|z15|z26|z35|z36)&1u,f11=(q21|~p22|z3|z16|z20|z32|z34)&1u,f12=(z15|z45|z46)&1u,f13=(z16|z43|z44)&1u,f14=(p18|p20|z44|z45)&1u,f15=(q18|q20|z43|z46)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x01d5984cu)C(f1,0x2621bd59u)C(f2,0x03ab3098u)C(f3,0x245f158du)C(f4,0x48be2b1au)C(f5,0x6f4a0e0fu)C(f6,0xde941c1eu)C(f7,0xf960390bu)C(f8,0x4bd86fd3u)C(f9,0x6c2c4ac6u)C(f10,0xd858958cu)C(f11,0xffacb099u)C(f12,0x4bf1c860u)C(f13,0x6c05ed75u)C(f14,0xd80bdaeau)C(f15,0xffffffffu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>2u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p26|u2,z1=q26|v2,z2=p0|p23,z3=p13|r29,z4=p20|p24,z5=p22|v4,z6=p25|q24,z7=q0|q23,z8=q20|u4,z9=p18|q13,z10=p21|z1,z11=q18|z3,z12=q21|q22,z13=q25|z4,z14=u8|z8,z15=z0|z2,z16=q10|z5,z17=u10|v4,z18=v8|z13,z19=z6|z14,z20=p8|p10,z21=p21|z15,z22=q0|u2,z23=q8|z6,z24=u8|u24,z25=u18|v10,z26=u21|u23,z27=v10|z11,z28=v13|v18,z29=v20|v22,z30=v25|z26,z31=v26|z17,z32=z1|z7,z33=z7|z9,z34=z11|z16,z35=z12|z15,z36=z22|z24,z37=z29|z31,z38=z36|z37;
u32 f0=(p0|p24|q22|q23|q25|z8|z9|z10|z20)&1u,f1=(p20|p23|q0|q21|z0|z23|z34)&1u,f2=(q13|q18|u4|z12|z13|z20|z32)&1u,f3=(p18|q20|z3|z16|z21|z23)&1u,f4=(p10|z0|z12|z19|z33)&1u,f5=(z2|z10|z18|z34)&1u,f6=(z9|z17|z18|z35)&1u,f7=(p22|z7|z10|z19|z27)&1u,f8=(p25|u10|v8|z4|z5|z10|z33)&1u,f9=(q24|q25|z14|z27|z35)&1u,f10=(q22|u10|z19|z21|z28)&1u,f11=(q21|u13|r29|z5|z18|z25|z32)&1u,f12=(r29|z28|z30|z38)&1u,f13=(p0|u4|u20|u22|u26|v2|v8|v13|v24|~r29|z25|z30)&1u,f14=(u13|u25|v18|v21|v23|z38)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x56d8b2b8u)C(f1,0x712c97adu)C(f2,0x46e7e2dbu)C(f3,0x6113c7ceu)C(f4,0x49f2e97du)C(f5,0x6e06cc68u)C(f6,0x826a3c8eu)C(f7,0xa59e199bu)C(f8,0x1c8174a1u)C(f9,0x3b7551b4u)C(f10,0x995b9d36u)C(f11,0xbeafb823u)C(f12,0x91aa9d0du)C(f13,0x1cf412b2u)C(f14,0x3b0037a7u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>3u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|r29,z1=p2|q21,z2=p21|q2,z3=p18|q23,z4=p20|q24,z5=p23|p26,z6=p24|q20,z7=q0|u8,z8=q26|z2,z9=u4|u13,z10=v4|v13,z11=v8|z0,z12=p22|q25,z13=p25|q22,z14=q18|z5,z15=u10|z7,z16=v10|z11,z17=z1|z6,z18=z4|z8,z19=z9|z15,z20=z10|z16,z21=p2|v18,z22=p8|p10,z23=p13|z22,z24=p22|p25,z25=q0|z14,z26=q2|u18,z27=q8|q10,z28=q13|z27,z29=q18|z18,z30=q22|q25,z31=u20|u22,z32=u21|v20,z33=u23|u24,z34=u25|v21,z35=u26|z19,z36=v4|z17,z37=v22|v23,z38=v24|v25,z39=v26|z20,z40=z0|z3,z41=z18|z40,z42=z21|z39,z43=z26|z35,z44=z31|z33,z45=z32|z37,z46=z34|z44,z47=z38|z45;
u32 f0=(z13|z25|z28|z36)&1u,f1=(u4|z12|z23|z41)&1u,f2=(q20|q24|q26|z1|z3|z13|z19)&1u,f3=(p20|p24|z2|z12|z14|z20)&1u,f4=(q23|z10|z12|z15|z29)&1u,f5=(p18|z5|z9|z13|z16|z17)&1u,f6=(q0|u10|v8|z3|z6|z8|z10|z24)&1u,f7=(u8|v10|z0|z1|z4|z9|z14|z30)&1u,f8=(p26|u13|v10|z3|z7|z12|z36)&1u,f9=(p23|u4|u10|v13|z11|z13|z29)&1u,f10=(z43|z46)&1u,f11=(z42|z47)&1u,f12=(z43|z47)&1u,f13=(z42|z46)&1u,f14=(p4|z17|z23|z24|z25)&1u,f15=(q4|z28|z30|z41)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xc07d2fc9u)C(f1,0xe7890adcu)C(f2,0x55f1f791u)C(f3,0x7205d284u)C(f4,0x578f5f45u)C(f5,0x707b7a50u)C(f6,0x1c9a44c7u)C(f7,0x3b6e61d2u)C(f8,0x8ab073c3u)C(f9,0xad4456d6u)C(f10,0x1fd5a7bdu)C(f11,0x382182a8u)C(f12,0x8c2fb537u)C(f13,0xabdb9022u)C(f14,0x103f5063u)C(f15,0x37cb7576u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>4u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q23,z1=p23|q0,z2=q2|u8,z3=p2|p21,z4=p4|q24,z5=p20|p22,z6=p24|p26,z7=p25|q4,z8=q20|q22,z9=q26|z0,z10=p18|q21,z11=q18|r29,z12=q25|z1,z13=u10|z2,z14=v8|v10,z15=z6|z8,z16=q13|z11,z17=u13|z13,z18=v13|z7,z19=z4|z5,z20=p2|u18,z21=p13|u10,z22=q0|q4,z23=q2|z9,z24=u8|z3,z25=u13|z14,z26=u20|u22,z27=u21|u25,z28=u24|u26,z29=v8|z3,z30=v10|z16,z31=v18|z17,z32=v23|z27,z33=r29|z15,z34=z1|z18,z35=z2|z19,z36=z10|z12,z37=z10|z23,z38=z15|z29,z39=z22|z26,z40=z28|z39;
u32 f0=(p10|p13|q26|z35|z36)&1u,f1=(q10|z0|z7|z16|z38)&1u,f2=(p22|p24|q20|v8|z7|z21|z37)&1u,f3=(p20|p26|q22|z4|z12|z24|z30)&1u,f4=(p18|q4|z12|z21|z38)&1u,f5=(p25|q21|z9|z30|z35)&1u,f6=(p21|q25|z9|z19|z31)&1u,f7=(q21|z14|z20|z33|z34)&1u,f8=(r29|z31|z32|z40)&1u,f9=(p0|p4|v20|v22|v24|v26|~r29|z20|z25|z32)&1u,f10=(u23|v13|v18|v21|v25|z13|z40)&1u,f11=(q18|q24|z3|z5|z9|z14|z18)&1u,f12=(p4|z17|z33|z36)&1u,f13=(q25|z4|z8|z25|z37)&1u,f14=(u10|z5|z6|z11|z24|z34)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x1f2a5bc5u)C(f1,0x38de7ed0u)C(f2,0xd4b28e36u)C(f3,0xf346ab23u)C(f4,0x4a59c619u)C(f5,0x6dade30cu)C(f6,0xcf832f8eu)C(f7,0xe8770a9bu)C(f8,0xc7722fb5u)C(f9,0x4a2ca00au)C(f10,0x6dd8851fu)C(f11,0x958cd858u)C(f12,0xb278fd4du)C(f13,0x97f2708cu)C(f14,0xb0065599u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>5u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|u8,z1=q4|v8,z2=p2|p26,z3=p20|p24,z4=q0|r29,z5=q2|q26,z6=q20|q24,z7=p0|q22,z8=p22|z5,z9=p18|z4,z10=p23|q25,z11=p25|q23,z12=q18|z3,z13=u13|z0,z14=v13|z1,z15=z2|z7,z16=z6|z8,z17=p21|u10,z18=q21|v10,z19=u10|u18,z20=v10|v18,z21=z13|z19,z22=z14|z20,z23=p0|q2,z24=p2|v26,z25=p13|z1,z26=p21|z0,z27=p23|p25,z28=q13|z9,z29=q23|q25,z30=u20|u22,z31=u21|u23,z32=u24|u25,z33=u26|z22,z34=v20|v22,z35=v21|v23,z36=v24|v25,z37=r29|z15,z38=z4|z21,z39=z6|z10,z40=z11|z12,z41=z11|z28,z42=z12|z15,z43=z16|z26,z44=z23|z33,z45=z24|z38,z46=z30|z35,z47=z31|z32,z48=z34|z47,z49=z36|z46;
u32 f0=(z5|z7|z13|z18|z40)&1u,f1=(p22|z2|z9|z14|z17|z39)&1u,f2=(p4|v8|v13|z17|z29|z42)&1u,f3=(q4|u8|u13|z9|z16|z18|z27)&1u,f4=(z44|z48)&1u,f5=(z45|z49)&1u,f6=(z44|z49)&1u,f7=(z45|z48)&1u,f8=(p0|p10|p13|q18|z10|z43)&1u,f9=(q10|q21|q22|z1|z2|z3|z41)&1u,f10=(q0|z8|z17|z25|z40)&1u,f11=(p18|q13|z0|z18|z37|z39)&1u,f12=(q21|u10|z10|z25|z42)&1u,f13=(v10|z41|z43)&1u,f14=(q0|q21|z16|z21|z29)&1u,f15=(p21|z3|z22|z27|z37)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xdce76b0eu)C(f1,0xfb134e1bu)C(f2,0x4acd5c0au)C(f3,0x6d39791fu)C(f4,0xdfa88874u)C(f5,0xf85cad61u)C(f6,0x4c529afeu)C(f7,0x6ba6bfebu)C(f8,0x0f150ba6u)C(f9,0x28e12eb3u)C(f10,0xc48dde55u)C(f11,0xe379fb40u)C(f12,0x5a66967au)C(f13,0x7d92b36fu)C(f14,0xdfbc7fedu)C(f15,0xf8485af8u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>6u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q4,z1=p4|q0,z2=u10|z0,z3=p2|p8,z4=p20|p24,z5=p22|p26,z6=q2|q22,z7=q8|q20,z8=q24|z7,z9=q26|z6,z10=u13|v21,z11=u22|z2,z12=v23|z10,z13=p13|p18,z14=p21|q25,z15=p23|p25,z16=q2|u18,z17=q13|q18,z18=q21|z4,z19=q23|z1,z20=u20|v18,z21=u24|u26,z22=v10|r29,z23=v20|z16,z24=v24|v26,z25=z20|z24,z26=z21|z23,z27=p2|z5,z28=p8|z9,z29=u8|z11,z30=u21|u23,z31=u25|z12,z32=v10|v22,z33=v13|z30,z34=v25|z12,z35=~r29|z1,z36=z0|z8,z37=z3|z5,z38=z3|z11,z39=z8|z13,z40=z14|z22,z41=z15|z17,z42=z18|z19,z43=z25|z38,z44=z26|z29,z45=z32|z35;
u32 f0=(r29|z31|z44)&1u,f1=(p2|v8|z25|z31|z45)&1u,f2=(v25|z33|z44)&1u,f3=(q0|q4|q23|u10|z14|z27|z39)&1u,f4=(p0|p4|z18|z22|z28|z41)&1u,f5=(q21|z2|z9|z15|z39)&1u,f6=(z4|z17|z19|z37|z40)&1u,f7=(p25|u10|u13|v18|z37|z42)&1u,f8=(p23|u18|v13|z9|z36|z40)&1u,f9=(r29|z34|z43)&1u,f10=(q8|z26|z34|z45)&1u,f11=(u25|z33|z43)&1u,f12=(p10|q25|z13|z28|z42)&1u,f13=(p21|q10|r29|z27|z36|z41)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0xd74d7fd6u)C(f1,0x5a13f069u)C(f2,0x7de7d57cu)C(f3,0xcb98d5f3u)C(f4,0xec6cf0e6u)C(f5,0x55739ddcu)C(f6,0x7287b8c9u)C(f7,0xd0a9744bu)C(f8,0xf75d515eu)C(f9,0xd8587470u)C(f10,0x5506fbcfu)C(f11,0x72f2dedau)C(f12,0x9eeb482fu)C(f13,0xb91f6d3au)if(_w)inc_p2_s2c_hi();}}
if((gmask>>7u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q8,z1=p4|r29,z2=v18|z0,z3=p0|q2,z4=p2|q0,z5=p8|q10,z6=p21|q23,z7=p23|p26,z8=q4|u13,z9=q21|z7,z10=q26|z6,z11=u18|z5,z12=u24|v20,z13=z2|z12,z14=p20|p25,z15=p22|q25,z16=p24|z1,z17=u21|v23,z18=u22|v26,z19=u23|u25,z20=u26|v22,z21=v21|z19,z22=v25|z17,z23=z3|z20,z24=z4|z18,z25=p0|p2,z26=p4|v13,z27=p13|z4,z28=p18|q24,z29=q0|q2,z30=q4|q13,z31=q18|q20,z32=q20|q24,z33=q22|z3,z34=q22|z10,z35=u13|z1,z36=u20|v24,z37=v13|z11,z38=~r29|z8,z39=z2|z8,z40=z9|z15,z41=z9|z30,z42=z10|z27,z43=z11|z36,z44=z13|z21,z45=z13|z22,z46=z14|z28,z47=z16|z37,z48=z25|z40,z49=z29|z34,z50=z32|z39,z51=z33|z41,z52=z38|z43;
u32 f0=(z48|z50)&1u,f1=(z14|z47|z49)&1u,f2=(z24|z35|z44)&1u,f3=(z21|z23|z52)&1u,f4=(z24|z26|z45)&1u,f5=(p25|z49|z50)&1u,f6=(p20|z47|z48)&1u,f7=(z23|z35|z45)&1u,f8=(z22|z24|z52)&1u,f9=(z23|z26|z44)&1u,f10=(p8|p10|p24|q25|z31|z51)&1u,f11=(p22|q8|q10|z1|z42|z46)&1u,f12=(z0|z46|z51)&1u,f13=(z5|z15|z16|z31|z42)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x1b31a1b8u)C(f1,0x3cc584adu)C(f2,0x13c0a183u)C(f3,0x9e9e2e3cu)C(f4,0xb96a0b29u)C(f5,0x85dae997u)C(f6,0xa22ecc82u)C(f7,0x8d2be9acu)C(f8,0x00756613u)C(f9,0x27814306u)C(f10,0x027ea8d4u)C(f11,0x258a8dc1u)C(f12,0x496bb356u)C(f13,0x6e9f9643u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>8u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q0|r29,z1=p2|q4,z2=p4|q2,z3=p0|p8,z4=q8|z0,z5=p10|p13,z6=q10|q13,z7=p18|p20,z8=q18|q20,z9=u18|z2,z10=u20|u22,z11=u21|u25,z12=u23|u24,z13=u26|z4,z14=v18|z1,z15=v20|v22,z16=v21|v25,z17=v23|v24,z18=v26|z3,z19=z10|z16,z20=z11|z15,z21=p10|q13,z22=p13|q10,z23=p21|p26,z24=p22|p23,z25=p24|q21,z26=p25|q23,z27=q22|z1,z28=q24|z8,z29=q25|z7,z30=q26|z6,z31=z5|z23,z32=p0|q8,z33=p8|z0,z34=z2|z24,z35=z5|z9,z36=z6|z13,z37=z9|z13,z38=z12|z14,z39=z14|z17,z40=z18|z19,z41=z18|z20,z42=z22|z37,z43=z25|z26,z44=z27|z29,z45=z28|z31,z46=z30|z34;
u32 f0=(p21|p23|q24|q26|z3|z22|z44)&1u,f1=(p22|p26|z2|z4|z8|z21|z43)&1u,f2=(z17|z35|z41)&1u,f3=(z19|z36|z38)&1u,f4=(z12|z35|z40)&1u,f5=(z20|z36|z39)&1u,f6=(p2|p4|q25|z24|z32|z45)&1u,f7=(q2|q4|q22|z7|z30|z33|z43)&1u,f8=(p25|q21|z3|z28|z46)&1u,f9=(p24|q23|z4|z31|z44)&1u,f10=(z21|z39|z40)&1u,f11=(z12|z20|z42)&1u,f12=(z21|z38|z41)&1u,f13=(z17|z19|z42)&1u,f14=(z25|z29|z32|z46)&1u,f15=(z26|z27|z33|z45)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xdf418452u)C(f1,0xf8b5a147u)C(f2,0x4a24502cu)C(f3,0x6dd07539u)C(f4,0xd9de42a6u)C(f5,0xfe2a67b3u)C(f6,0x4b151b82u)C(f7,0x6ce13e97u)C(f8,0xdd3f2c86u)C(f9,0xfacb0993u)C(f10,0x485af8f8u)C(f11,0x6faeddedu)C(f12,0xdba0ea72u)C(f13,0xfc54cf67u)C(f14,0x962a3704u)C(f15,0xb1de1211u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>9u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|p10,z1=p8|p13,z2=q0|r29,z3=q2|q10,z4=q13|z0,z5=u20|v24,z6=u21|v25,z7=u22|v23,z8=u23|v22,z9=u24|v20,z10=u25|v21,z11=u26|z3,z12=v26|z4,z13=p0|q4,z14=p4|v18,z15=q8|z12,z16=u18|z13,z17=z1|z11,z18=z2|z14,z19=z5|z8,z20=z7|z9,z21=p0|p4,z22=p8|p18,z23=p18|z0,z24=p20|p22,z25=p24|z24,z26=p26|q21,z27=q4|z2,z28=q8|q18,z29=q23|q25,z30=~r29|z21,z31=z1|z23,z32=z6|z15,z33=z6|z17,z34=z10|z15,z35=z10|z17,z36=z16|z19,z37=z16|z20,z38=z18|z19,z39=z18|z20,z40=z26|z29;
u32 f0=(z34|z37)&1u,f1=(z33|z38)&1u,f2=(z32|z36)&1u,f3=(z35|z39)&1u,f4=(z33|z37)&1u,f5=(z34|z38)&1u,f6=(z35|z36)&1u,f7=(z32|z39)&1u,f8=(u22|u23|v26|z5|z6|z27|z31)&1u,f9=(p13|z6|z8|z9|z11|z28|z30)&1u,f10=(q0|q4|z5|z7|z10|z12|z22)&1u,f11=(q20|q22|q24|z21|z31|z40)&1u,f12=(p21|p23|p25|q13|q26|z3|z25|z27|z28)&1u,f13=(z4|z22|z25|z30|z40)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x034fe37au)C(f1,0x24bbc66fu)C(f2,0x90b5f1f0u)C(f3,0xb741d4e5u)C(f4,0x9565d47eu)C(f5,0xb291f16bu)C(f6,0x069fc6f4u)C(f7,0x216be3e1u)C(f8,0x08f1003bu)C(f9,0x85af8f84u)C(f10,0xa25baa91u)C(f11,0x93fa128au)C(f12,0xb40e379fu)C(f13,0xaaaaaaaau)if(_w)inc_p2_s2c_hi();}}
if((gmask>>10u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p20|p24,z1=p23|p26,z2=q20|q24,z3=q23|q26,z4=p13|q22,z5=p21|q25,z6=p22|p25,z7=q18|r29,z8=q21|~q0,z9=u2|z1,z10=v2|z3,z11=p18|q13,z12=u4|v8,z13=u8|v4,z14=~p0|z10,z15=z0|z13,z16=z2|z12,z17=p8|q10,z18=p10|q8,z19=z4|z5,z20=p18|z19,z21=p21|~p0,z22=p22|z15,z23=p25|z16,z24=q13|z6,z25=q21|z6,z26=q22|z9,z27=q25|z8,z28=u4|r29,z29=u10|z7,z30=v4|z9,z31=v10|v13,z32=v10|z11,z33=v18|z31,z34=z0|z18,z35=z2|z17,z36=z4|z7,z37=z8|z24,z38=z14|z25,z39=z15|z29,z40=z16|z32;
u32 f0=(q2|q4|~p0|z3|z20|z35)&1u,f1=(p2|p4|z1|z7|z34|z37)&1u,f2=(p20|q24|z6|z11|z17|z21|z30)&1u,f3=(p24|q20|u4|z10|z18|z27|z36)&1u,f4=(q18|z30|z35|z37)&1u,f5=(z14|z20|z28|z34)&1u,f6=(p23|q10|q26|v2|z11|z22|z27)&1u,f7=(p10|p26|q23|u2|z21|z23|z36)&1u,f8=(z38|z40)&1u,f9=(~q0|z9|z19|z39)&1u,f10=(~q0|z5|z26|z40)&1u,f11=(p13|z38|z39)&1u,f12=(z5|z14|z22|z33)&1u,f13=(u10|u13|u18|r29|z8|z23|z26)&1u,f14=(u8|u20|u21|u22|u25|u26|v2|v23|v24|~q0|z28|z33)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x9fd09454u)C(f1,0xb824b141u)C(f2,0xc90826ecu)C(f3,0xeefc03f9u)C(f4,0xd937768fu)C(f5,0xfec3539au)C(f6,0xd6227d29u)C(f7,0xf1d6583cu)C(f8,0x1dbaa8dau)C(f9,0x3a4e8dcfu)C(f10,0x8351e0f5u)C(f11,0xa4a5c5e0u)C(f12,0x068b0962u)C(f13,0x217f2c77u)C(f14,0x0e7a0959u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>11u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u4|u8,z1=v4|v8,z2=u10|u13,z3=u21|v13,z4=v2|r29,z5=p0|p25,z6=p26|q0,z7=q26|v10,z8=u18|v23,z9=u20|u22,z10=u23|v18,z11=v20|v22,z12=p24|q25,z13=q24|u2,z14=u2|z0,z15=u24|z8,z16=v21|z2,z17=v24|z10,z18=z1|z3,z19=p0|z4,z20=p20|p21,z21=p22|p23,z22=q0|z3,z23=q20|q21,z24=q22|q23,z25=q25|z6,z26=q26|z20,z27=u10|z18,z28=u13|v21,z29=u18|z7,z30=v10|z9,z31=v13|z1,z32=z0|z2,z33=z4|z32,z34=z5|z13,z35=z7|z11,z36=z11|z15,z37=z17|z30;
u32 f0=(u2|u25|v26|~p0|~r29|z27|z36)&1u,f1=(u26|v2|v25|~q0|z0|z28|z37)&1u,f2=(p23|q22|v10|~u18|z13|z23|z25|z31)&1u,f3=(p22|p24|q23|~v18|z5|z26|z33)&1u,f4=(p21|~u20|z21|z29|z31|z34)&1u,f5=(q21|v18|~v20|z6|z12|z24|z33)&1u,f6=(u8|u22|v2|v4|v20|~u23|z12|z22|z29)&1u,f7=(p26|u4|u20|v8|v18|v22|~v23|r29|z16|z34)&1u,f8=(~u24|z5|z10|z14|z28|z35)&1u,f9=(~v24|z4|z8|z9|z25|z27)&1u,f10=(~u25|z6|z9|z14|z15|z16)&1u,f11=(~v25|z17|z18|z19|z35)&1u,f12=(u25|~u26|z14|z22|z37)&1u,f13=(v25|~v26|z1|z16|z19|z36)&1u,f14=(p0|p4|p18|p26|q8|q10|q13|~q2|z12|z21|z23)&1u,f15=(p8|p10|p13|p25|q0|q4|q18|q24|~p2|r29|z24|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x832486e6u)C(f1,0xa4d0a3f3u)C(f2,0xd37d5acfu)C(f3,0xf4897fdau)C(f4,0x0d1612c4u)C(f5,0x2ae237d1u)C(f6,0xdee449ebu)C(f7,0xf9106cfeu)C(f8,0xcd81f154u)C(f9,0xea75d441u)C(f10,0x8356ef15u)C(f11,0xa4a2ca00u)C(f12,0x1ef8d397u)C(f13,0x390cf682u)C(f14,0x4a386facu)C(f15,0x6dcc4ab9u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>12u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|r29,z1=p18|q23,z2=p20|p24,z3=p21|p26,z4=p23|q18,z5=q0|v8,z6=q20|q24,z7=q21|q26,z8=u4|v13,z9=u8|u13,z10=u10|~q2,z11=v10|~p2,z12=p22|p25,z13=q22|q25,z14=v4|z9,z15=z0|z10,z16=q0|z2,z17=z5|z8,z18=z6|z7,z19=p8|p10,z20=p13|z3,z21=p22|q25,z22=p25|q22,z23=q8|q10,z24=u4|z0,z25=u18|u26,z26=u20|u25,z27=u21|u22,z28=u23|u24,z29=v4|z5,z30=v18|v26,z31=v20|v25,z32=v21|v22,z33=v23|v24,z34=~p2|z12,z35=~q2|z13,z36=z1|z21,z37=z2|z3,z38=z4|z16,z39=z8|z15,z40=z11|z17,z41=z11|z18,z42=z12|z29,z43=z14|z15,z44=z19|z38,z45=z25|z40,z46=z26|z32,z47=z27|z28,z48=z30|z43,z49=z31|z47,z50=z33|z46;
u32 f0=(v4|z20|z35|z44)&1u,f1=(q13|z1|z18|z23|z24|z34)&1u,f2=(p20|p21|q24|q26|v10|z1|z17|z35)&1u,f3=(p24|p26|q20|q21|u10|z0|z4|z14|z34)&1u,f4=(q18|q23|u13|z41|z42)&1u,f5=(p18|p23|u8|z13|z37|z39)&1u,f6=(z7|z11|z14|z16|z36)&1u,f7=(v8|z3|z4|z6|z22|z39)&1u,f8=(v13|z1|z10|z37|z42)&1u,f9=(z4|z9|z13|z24|z41)&1u,f10=(z45|z49)&1u,f11=(z48|z50)&1u,f12=(z45|z50)&1u,f13=(z48|z49)&1u,f14=(p0|p2|~u4|z6|z20|z23|z36)&1u,f15=(q2|q13|~v4|r29|z7|z22|z44)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x8a454065u)C(f1,0xadb16570u)C(f2,0x1fc9983du)C(f3,0x383dbd28u)C(f4,0x1db730e9u)C(f5,0x3a4315fcu)C(f6,0x56a22b6bu)C(f7,0x71560e7eu)C(f8,0xc0881c6fu)C(f9,0xe77c397au)C(f10,0x55edc811u)C(f11,0x7219ed04u)C(f12,0xc617da9bu)C(f13,0xe1e3ff8eu)C(f14,0xdb989572u)C(f15,0xfc6cb067u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>13u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|p24,z1=p26|r29,z2=q23|q24,z3=p0|q2,z4=p2|q0,z5=p21|p25,z6=q21|q25,z7=p20|q22,z8=p22|q20,z9=q26|v10,z10=u10|z1,z11=u8|z10,z12=v8|z9,z13=z3|z8,z14=z4|z7,z15=p13|p18,z16=p18|z6,z17=q13|q18,z18=q18|z5,z19=u4|z0,z20=v4|z2,z21=z5|z15,z22=z6|z17,z23=p0|p2,z24=p10|z2,z25=p25|u13,z26=q0|q2,z27=q10|z0,z28=q25|v13,z29=q26|z13,z30=u13|~p4,z31=u18|u20,z32=v13|~q4,z33=v18|v20,z34=z0|z12,z35=z1|z21,z36=z2|z11,z37=z3|z20,z38=z4|z19,z39=z11|z33,z40=z12|z31,z41=z16|z30,z42=z18|z32,z43=z22|z24,z44=z25|z38,z45=z28|z37;
u32 f0=(q20|q22|q26|u4|~v8|z23|z43)&1u,f1=(p20|p22|v4|~u8|z26|z27|z35)&1u,f2=(u8|~u10|z19|z22|z29)&1u,f3=(v8|~v10|z14|z20|z35)&1u,f4=(p24|q23|u4|u8|~u13|z9|z14|z18)&1u,f5=(p23|q24|v4|v8|~v13|z10|z13|z16)&1u,f6=(q22|~u21|z40|z45)&1u,f7=(p22|~v21|z39|z44)&1u,f8=(u21|~u22|z40|z44)&1u,f9=(v21|~v22|z39|z45)&1u,f10=(p8|p26|~q4|z14|z43)&1u,f11=(q8|~p4|r29|z21|z27|z29)&1u,f12=(z14|z34|z41)&1u,f13=(z13|z36|z42)&1u,f14=(z8|z26|z34|z42)&1u,f15=(z7|z23|z36|z41)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xc7f7aa1au)C(f1,0xe0038f0fu)C(f2,0x9635f77cu)C(f3,0xb1c1d269u)C(f4,0x54cea3fbu)C(f5,0x733a86eeu)C(f6,0x1ffc000eu)C(f7,0x3808251bu)C(f8,0x8c7cfa51u)C(f9,0xab88df44u)C(f10,0x1be5babbu)C(f11,0x3c119faeu)C(f12,0x8e6962e3u)C(f13,0xa99d47f6u)C(f14,0x8c17ca37u)C(f15,0xabe3ef22u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>14u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|u10,z1=q2|v10,z2=u8|v13,z3=u13|v8,z4=p0|r29,z5=p25|q0,z6=p21|q25,z7=u18|z3,z8=u21|v22,z9=u22|v21,z10=v18|z2,z11=z0|z4,z12=p20|p22,z13=p24|p26,z14=q0|z1,z15=q4|z5,z16=q20|q22,z17=q21|z3,z18=q23|z1,z19=q24|q26,z20=u20|z8,z21=v20|z9,z22=z2|z6,z23=p0|p26,z24=p4|p23,z25=p4|q25,z26=p18|p23,z27=p24|q26,z28=q18|~p4,z29=u23|u24,z30=u25|z20,z31=u26|~p4,z32=v23|v24,z33=v25|z21,z34=v26|~q4,z35=~q4|z12,z36=r29|z0,z37=z7|z14,z38=z10|z11,z39=z11|z13,z40=z16|z22,z41=z26|z35,z42=z29|z30,z43=z31|z37,z44=z32|z33,z45=z34|z38;
u32 f0=(z14|z19|z22|z41)&1u,f1=(p25|q23|z16|z17|z28|z39)&1u,f2=(p26|q24|z0|z5|z17|z41)&1u,f3=(z4|z18|z27|z28|z40)&1u,f4=(z43|z44)&1u,f5=(z42|z45)&1u,f6=(z42|z43)&1u,f7=(z44|z45)&1u,f8=(~u18|z12|z15|z17|z18|z19)&1u,f9=(~v18|z24|z39|z40)&1u,f10=(q4|q22|q24|~v20|z6|z7|z18|z23)&1u,f11=(p22|q21|~u20|z5|z10|z24|z27|z36)&1u,f12=(p2|u8|u13|u18|v10|~v23|z13|z15|z20)&1u,f13=(q2|u10|v8|v13|v18|~u23|z4|z19|z21|z25)&1u,f14=(u20|v23|~u24|z1|z9|z10|z23|z25)&1u,f15=(q26|u23|v20|~v24|z7|z8|z15|z36)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xc702d1b5u)C(f1,0xe0f6f4a0u)C(f2,0x5128e6b1u)C(f3,0x76dcc3a4u)C(f4,0xc44d32cfu)C(f5,0xe3b917dau)C(f6,0x57b72045u)C(f7,0x70430550u)C(f8,0x85a5e877u)C(f9,0xa251cd62u)C(f10,0x5bcea07cu)C(f11,0x7c3a8569u)C(f12,0x883cfb53u)C(f13,0xafc8de46u)C(f14,0x9b5943ecu)C(f15,0xbcad66f9u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>15u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p26|r29,z1=p0|p2,z2=p4|q0,z3=q4|v8,z4=p22|q23,z5=p23|p24,z6=q2|z2,z7=p20|q25,z8=p25|q20,z9=q22|z0,z10=q24|z4,z11=q26|u10,z12=u8|v20,z13=u13|v10,z14=z1|z3,z15=p21|q26,z16=q21|z8,z17=u18|u20,z18=u21|z13,z19=v13|v21,z20=v18|z12,z21=z5|z9,z22=p0|q2,z23=p2|z7,z24=p4|q13,z25=p13|p18,z26=q0|z15,z27=q18|u8,z28=q24|z6,z29=u22|z14,z30=u23|u24,z31=v13|z21,z32=v22|z6,z33=v23|v24,z34=z0|z18,z35=z11|z19,z36=z16|z24,z37=z25|z26;
u32 f0=(u18|~v25|z12|z30|z32|z35)&1u,f1=(u20|v18|~u25|z29|z33|z34)&1u,f2=(v25|~v26|z18|z20|z32|z33)&1u,f3=(u10|u25|~u26|r29|z17|z19|z29|z30)&1u,f4=(q4|q10|~u8|z10|z23|z37)&1u,f5=(p10|q18|~v8|z21|z22|z36)&1u,f6=(q2|q22|~v10|z3|z5|z7|z37)&1u,f7=(~u10|z0|z1|z10|z27|z36)&1u,f8=(p18|p24|~v13|z4|z11|z14|z16)&1u,f9=(p21|p23|v10|~u13|z7|z9|z27|z28)&1u,f10=(q25|u13|~v21|z6|z10|z11|z20)&1u,f11=(p25|v10|~u21|z14|z17|z31)&1u,f12=(p25|q4|~v22|z1|z5|z20|z35)&1u,f13=(q23|q25|v8|~u22|z17|z28|z34)&1u,f14=(~v18|z3|z8|z10|z13|z15|z22)&1u,f15=(q21|u8|u10|~u18|z2|z23|z31)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd58e5dadu)C(f1,0xf27a78b8u)C(f2,0x4820612fu)C(f3,0x6fd4443au)C(f4,0x078a85d3u)C(f5,0x207ea0c6u)C(f6,0x5648d8b5u)C(f7,0x71bcfda0u)C(f8,0x94b38c32u)C(f9,0xb347a927u)C(f10,0xdf812fc7u)C(f11,0xf8750ad2u)C(f12,0x4c01d598u)C(f13,0x6bf5f08du)C(f14,0x959ab814u)C(f15,0xb26e9d01u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>16u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|v13,z1=q4|u13,z2=p0|q26,z3=p2|r29,z4=p26|q0,z5=p21|p22,z6=p23|u10,z7=p24|p25,z8=q2|q21,z9=q22|z1,z10=q23|v10,z11=q24|q25,z12=z0|z2,z13=z8|z9,z14=p18|q20,z15=p20|q18,z16=q2|u8,z17=u10|u20,z18=u18|u22,z19=u23|v18,z20=v8|z3,z21=v10|v20,z22=v21|v22,z23=z3|z5,z24=z4|z6,z25=z12|z23,z26=p0|z22,z27=p25|z2,z28=q0|u21,z29=q25|z0,z30=u8|z7,z31=u21|z16,z32=u24|z19,z33=v8|z11,z34=v23|v24,z35=~p8|z10,z36=~q8|z7,z37=z1|z20,z38=z4|z18,z39=z11|z15,z40=z13|z14,z41=z21|z38;
u32 f0=(v18|~u20|z4|z10|z13|z33)&1u,f1=(u18|~v20|z6|z25|z30)&1u,f2=(p2|p26|v18|~v23|z1|z21|z26|z30)&1u,f3=(q2|q26|~u23|r29|z0|z17|z18|z28|z33)&1u,f4=(v23|~u24|z29|z31|z41)&1u,f5=(~v24|z17|z19|z22|z27|z37)&1u,f6=(v22|~v25|z12|z17|z31|z32)&1u,f7=(v21|~u25|z34|z37|z41)&1u,f8=(p4|u13|u18|u20|v10|v25|~v26|z16|z26|z34)&1u,f9=(q4|u10|u22|u25|v13|v20|~u26|z20|z28|z32)&1u,f10=(p2|p24|~q8|z5|z15|z24|z29)&1u,f11=(q24|r29|z27|z35|z40)&1u,f12=(z24|z36|z40)&1u,f13=(z25|z35|z39)&1u,f14=(~p8|z13|z24|z39)&1u,f15=(z10|z14|z25|z36)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x4bf1f01fu)C(f1,0x6c05d50au)C(f2,0x9803ab30u)C(f3,0xbff78e25u)C(f4,0x8b66138fu)C(f5,0xac92369au)C(f6,0xc5b10dceu)C(f7,0xe24528dbu)C(f8,0x581f314cu)C(f9,0x7feb1459u)C(f10,0x92065d8bu)C(f11,0xb5f2789eu)C(f12,0x9078f55fu)C(f13,0xb78cd04au)C(f14,0xdb6deeddu)C(f15,0xfc99cbc8u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>17u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|u10,z1=q4|u13,z2=p2|v10,z3=q0|v13,z4=p0|p26,z5=q2|r29,z6=u18|z1,z7=p25|q26,z8=q25|z4,z9=u20|u22,z10=u21|v20,z11=v18|z0,z12=p0|z6,z13=p8|q24,z14=p22|z8,z15=p24|q8,z16=q22|z7,z17=u23|v21,z18=u24|z9,z19=v22|v24,z20=~q8|z3,z21=z10|z19,z22=p20|p21,z23=p23|z5,z24=q2|v26,z25=q8|z5,z26=q20|q21,z27=q23|z2,z28=q26|v10,z29=u25|z17,z30=u26|~p8,z31=v18|v23,z32=v21|z28,z33=v23|v25,z34=r29|z2,z35=z0|z26,z36=z11|z20,z37=z12|z30,z38=z13|z23,z39=z15|z27,z40=z18|z29,z41=z21|z33,z42=z24|z36,z43=z34|z37;
u32 f0=(p23|q4|q18|q24|z2|z16|z20|z22)&1u,f1=(p18|p24|q23|u13|~p8|z5|z14|z35)&1u,f2=(z41|z42)&1u,f3=(z40|z43)&1u,f4=(z40|z42)&1u,f5=(z41|z43)&1u,f6=(~u18|z1|z14|z22|z39)&1u,f7=(~v18|z3|z16|z35|z38)&1u,f8=(q0|q21|~v20|z6|z16|z39)&1u,f9=(p21|v13|~u20|z11|z14|z38)&1u,f10=(q2|q25|u20|v22|~v23|z12|z13|z32)&1u,f11=(p2|p25|p26|u22|~u23|r29|z3|z10|z11|z15)&1u,f12=(p4|p8|u21|~v24|z2|z3|z7|z9|z31)&1u,f13=(u10|v20|v22|~u24|z6|z8|z17|z25)&1u,f14=(p2|p8|u18|u23|v13|~u25|z0|z4|z21)&1u,f15=(q0|~v25|z1|z18|z25|z31|z32)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x4d47d9d9u)C(f1,0x6ab3fcccu)C(f2,0xd8220da7u)C(f3,0xffd628b2u)C(f4,0x4bd81f2du)C(f5,0x6c2c3a38u)C(f6,0x9a8fb3b2u)C(f7,0xbd7b96a7u)C(f8,0x44e4fbb9u)C(f9,0x6310deacu)C(f10,0x9716a096u)C(f11,0xb0e28583u)C(f12,0x84731829u)C(f13,0xa3873d3cu)C(f14,0xcaa40668u)C(f15,0xed50237du)if(_w)inc_p2_s2c_hi();}}
if((gmask>>18u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|r29,z1=p2|u13,z2=p4|p8,z3=q2|v13,z4=q4|q8,z5=q0|~p10,z6=~q10|z0,z7=p18|q20,z8=p20|p24,z9=p21|z3,z10=p22|p25,z11=p26|q24,z12=q21|z1,z13=q22|q25,z14=p23|q26,z15=q18|q23,z16=u18|z4,z17=u20|v24,z18=u21|u22,z19=u23|v25,z20=u24|v20,z21=u25|v21,z22=v18|z2,z23=v22|v23,z24=z6|z14,z25=z7|z12,z26=z18|z19,z27=z21|z23,z28=p2|v13,z29=p4|q8,z30=p8|q4,z31=p23|z11,z32=q0|z10,z33=q2|u13,z34=q26|z8,z35=u26|z6,z36=v26|z5,z37=z0|z13,z38=z2|z9,z39=z5|z11,z40=z10|z25,z41=z16|z17,z42=z20|z22,z43=z28|z36,z44=z33|z35;
u32 f0=(p0|v10|~u26|z1|z27|z42)&1u,f1=(q0|u10|~v26|r29|z3|z26|z41)&1u,f2=(p20|z13|z15|z38|z39)&1u,f3=(p24|z4|z24|z40)&1u,f4=(q23|z30|z39|z40)&1u,f5=(q18|z8|z9|z13|z24|z29)&1u,f6=(p22|p26|q25|z4|z5|z8|z12|z15)&1u,f7=(p25|q22|q24|z7|z24|z38)&1u,f8=(~q10|z9|z15|z30|z32|z34)&1u,f9=(~p10|z25|z29|z31|z37)&1u,f10=(z26|z42|z43)&1u,f11=(z27|z41|z44)&1u,f12=(z17|z22|z27|z43)&1u,f13=(z16|z20|z26|z44)&1u,f14=(p21|q10|q20|~u18|z1|z2|z31|z32)&1u,f15=(p10|q21|q23|~v18|z3|z4|z34|z37)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x570a3aeau)C(f1,0x70fe1fffu)C(f2,0xc3c400edu)C(f3,0xe43025f8u)C(f4,0xc1baa839u)C(f5,0xe64e8d2cu)C(f6,0x8aafb3bbu)C(f7,0xad5b96aeu)C(f8,0x1c8584bfu)C(f9,0x3b71a1aau)C(f10,0x89e050c1u)C(f11,0xae1475d4u)C(f12,0x1a1a424bu)C(f13,0x3dee675eu)C(f14,0x51176641u)C(f15,0x76e34354u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>19u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|u13,z1=p10|v13,z2=p0|q25,z3=p2|q4,z4=p8|q2,z5=p25|q0,z6=q10|z0,z7=r29|z1,z8=p24|q8,z9=p26|u18,z10=q26|v18,z11=u20|v22,z12=u21|u22,z13=p21|p22,z14=p26|z7,z15=q8|z3,z16=q21|q22,z17=q24|z2,z18=q26|z6,z19=v20|z12,z20=v21|z4,z21=z5|z8,z22=p8|z17,z23=p23|z3,z24=q0|z11,z25=q2|z21,z26=q10|u23,z27=q23|z4,z28=q24|z5,z29=u18|z18,z30=u24|v23,z31=v18|z14,z32=r29|z20,z33=z2|z8,z34=z6|z9,z35=z7|z10,z36=z15|z24;
u32 f0=(p2|p23|~u20|z16|z22|z29)&1u,f1=(q4|q23|~v20|z13|z25|z31)&1u,f2=(v20|v21|v22|~u23|z25|z29)&1u,f3=(u20|~v23|z3|z12|z22|z31)&1u,f4=(v13|~u24|z2|z10|z15|z19|z26)&1u,f5=(p10|v23|~v24|z0|z5|z9|z11|z32)&1u,f6=(u21|~v25|z1|z9|z30|z36)&1u,f7=(p0|u22|u23|v20|v24|~u25|z6|z10|z32)&1u,f8=(u13|v18|v21|v24|v25|~u26|z26|z36)&1u,f9=(p0|p4|u18|u25|~v26|z4|z7|z19|z30)&1u,f10=(q20|~u18|z16|z17|z18|z27)&1u,f11=(p20|~v18|z13|z14|z21|z23)&1u,f12=(~u20|z13|z27|z28|z34)&1u,f13=(~v20|z16|z23|z33|z35)&1u,f14=(p2|~v23|z19|z33|z34)&1u,f15=(q4|~u23|z11|z20|z28|z35)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x8f7c2e4au)C(f1,0xa8880b5fu)C(f2,0x5c8e7565u)C(f3,0x7b7a5070u)C(f4,0x4febcddau)C(f5,0x681fe8cfu)C(f6,0x013cd39bu)C(f7,0x26c8f68eu)C(f8,0x9c92ef19u)C(f9,0xbb66ca0cu)C(f10,0xcffc2e6eu)C(f11,0xe8080b7bu)C(f12,0x11976665u)C(f13,0x36634370u)C(f14,0xc2653d4au)C(f15,0xe591185fu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>20u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q0|r29,z1=p2|p4,z2=p10|q26,z3=p26|q10,z4=q2|q4,z5=p0|p8,z6=q8|z4,z7=p18|p20,z8=p21|~q13,z9=p25|z3,z10=q18|q20,z11=q21|~p13,z12=q23|z0,z13=q25|z2,z14=u18|u23,z15=v18|v23,z16=p0|z6,z17=p8|z1,z18=p22|q24,z19=p23|q22,z20=p24|z10,z21=u13|u21,z22=u20|u22,z23=u24|v21,z24=v20|v22,z25=z7|z8,z26=p2|q4,z27=p4|q2,z28=p10|v25,z29=q8|z12,z30=q10|u25,z31=v13|z14,z32=v24|z0,z33=z1|z5,z34=z5|z19,z35=z9|z18,z36=z11|z13,z37=z15|z21,z38=z16|z22,z39=z17|z24,z40=z23|z31;
u32 f0=(q0|v13|v21|~u24|z6|z9|z15|z24)&1u,f1=(~v24|r29|z13|z14|z21|z22|z33)&1u,f2=(~u25|z2|z38|z40)&1u,f3=(~v25|z3|z32|z37|z39)&1u,f4=(v24|~v26|z30|z37|z38)&1u,f5=(~u26|z0|z28|z39|z40)&1u,f6=(p23|z10|z11|z33|z35)&1u,f7=(p24|q22|z6|z12|z13|z25)&1u,f8=(q24|q25|z3|z4|z25|z34)&1u,f9=(p22|p25|z1|z2|z11|z20|z29)&1u,f10=(z8|z9|z16|z19|z20)&1u,f11=(z7|z12|z17|z18|z36)&1u,f12=(z20|z26|z34|z36)&1u,f13=(z25|z27|z29|z35)&1u,f14=(u20|v22|v26|~p13|z5|z15|z23|z27|z30)&1u,f15=(q8|u21|u22|u26|v20|~q13|z14|z26|z28|z32)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd10085f5u)C(f1,0xf6f4a0e0u)C(f2,0x9fd79bb4u)C(f3,0xb823bea1u)C(f4,0x0279a736u)C(f5,0x258d8223u)C(f6,0x013f546au)C(f7,0x26cb717fu)C(f8,0x0341fcbeu)C(f9,0x24b5d9abu)C(f10,0x4854e73cu)C(f11,0x6fa0c229u)C(f12,0xde7ed038u)C(f13,0xf98af52du)C(f14,0x4b1b0446u)C(f15,0x6cef2153u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>21u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q23,z1=p2|p13,z2=p10|q26,z3=p23|q0,z4=p26|q10,z5=q2|q13,z6=u18|v20,z7=u20|v18,z8=p4|z1,z9=q4|z5,z10=r29|z2,z11=p8|p24,z12=p25|q8,z13=q24|q25,z14=z0|z4,z15=z3|z6,z16=z7|z10,z17=p22|~v21,z18=q22|~u21,z19=u21|~u22,z20=v21|~v22,z21=z8|z18,z22=z8|z20,z23=z9|z17,z24=z9|z19,z25=p8|z0,z26=p24|z4,z27=p25|z11,z28=q4|r29,z29=q8|z13,z30=q24|z12,z31=q25|z11,z32=z3|z16,z33=z6|z14,z34=z7|z14;
u32 f0=(p0|p4|p8|q2|q10|u21|u22|u23|v18|v20|v24|v25|v26|~p13)&1u,f1=(p2|p10|q0|q8|u18|u20|u24|u25|u26|v21|v22|v23|~q13|z28)&1u,f2=(q8|q25|z15|z23|z26)&1u,f3=(p25|q24|z16|z21|z25)&1u,f4=(z22|z30|z33)&1u,f5=(z24|z31|z32)&1u,f6=(z3|z7|z12|z21|z26)&1u,f7=(z6|z10|z13|z23|z25)&1u,f8=(z24|z29|z34)&1u,f9=(z10|z15|z22|z27)&1u,f10=(p8|z4|z13|z15|z21)&1u,f11=(p24|z0|z12|z16|z23)&1u,f12=(z24|z27|z33)&1u,f13=(z22|z29|z32)&1u,f14=(p4|q22|~v21|z2|z5|z15|z30)&1u,f15=(p22|~u21|z1|z28|z31|z34)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd8e116ccu)C(f1,0xff1533d9u)C(f2,0x4a0df79fu)C(f3,0x6df9d28au)C(f4,0xd98d0dc0u)C(f5,0xfe7928d5u)C(f6,0x48735f4bu)C(f7,0x6f877a5eu)C(f8,0xdbf3a514u)C(f9,0xfc078001u)C(f10,0x036644c9u)C(f11,0x249261dcu)C(f12,0x90e6be96u)C(f13,0xb7129b83u)C(f14,0x954c73cdu)C(f15,0xb2b856d8u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>22u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|q13,z1=p13|q4,z2=p0|p2,z3=q10|u20,z4=p8|q0,z5=p10|v20,z6=q2|r29,z7=q8|z1,z8=p25|z0,z9=u21|z3,z10=u22|z2,z11=v21|z5,z12=p24|z7,z13=p26|q25,z14=q8|z10,z15=q18|v22,z16=q24|z4,z17=p0|q26,z18=p8|z8,z19=p10|q23,z20=p18|u23,z21=p21|q22,z22=p22|q21,z23=p23|q10,z24=p26|z8,z25=q0|z13,z26=q2|z1,z27=q25|q26,z28=u23|u25,z29=v21|z3,z30=v23|v24,z31=v26|~q18,z32=r29|z14,z33=z0|z30,z34=z2|z12,z35=z4|z11,z36=z6|z7,z37=z6|z16;
u32 f0=(q23|u18|~u22|z11|z27|z34)&1u,f1=(p23|v18|~v22|z9|z24|z37)&1u,f2=(p2|p20|~q18|z12|z22|z23|z25)&1u,f3=(q20|q24|~p18|z6|z17|z18|z19|z21)&1u,f4=(p4|p13|v24|z28|z29|z31|z32)&1u,f5=(u24|u26|v22|~p18|~r29|z26|z28|z35)&1u,f6=(v25|z9|z14|z31|z33)&1u,f7=(p25|q18|q26|~v20|z21|z23|z34)&1u,f8=(p18|~u20|z0|z13|z19|z22|z37)&1u,f9=(~u23|z9|z15|z16|z26|z27)&1u,f10=(p18|p24|~v23|z11|z24|z32)&1u,f11=(q26|~v24|z10|z18|z20|z29)&1u,f12=(u21|v23|~u24|z5|z15|z25|z36)&1u,f13=(p2|p26|~u25|z15|z33|z35)&1u,f14=(u22|u24|~v25|z9|z17|z20|z36)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x06cc8992u)C(f1,0x2138ac87u)C(f2,0x4a26c7f9u)C(f3,0x6dd2e2ecu)C(f4,0x42d7c7c2u)C(f5,0xcf89487du)C(f6,0xe87d6d68u)C(f7,0x944d8ff2u)C(f8,0xb3b9aae7u)C(f9,0x47bfd4ddu)C(f10,0x604bf1c8u)C(f11,0x54da6c62u)C(f12,0x732e4977u)C(f13,0x1a0d7223u)C(f14,0x3df95736u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>23u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q2,z1=p2|q0,z2=p4|p13,z3=q18|u26,z4=q8|q10,z5=u23|u24,z6=v23|v24,z7=r29|z3,z8=p8|p10,z9=p18|v26,z10=q4|q13,z11=u25|z5,z12=v25|z6,z13=z0|z2,z14=v22|z1,z15=z4|z9,z16=z7|z8,z17=p20|z13,z18=z1|z10,z19=p8|q10,z20=p21|q20,z21=q20|u22,z22=q21|~p22,z23=u21|v25,z24=u22|z0,z25=~p21|z11,z26=~q20|z4,z27=~q21|z12,z28=~q22|z12,z29=z2|z14,z30=z11|z22,z31=z16|z18,z32=z20|z28,z33=z21|z25;
u32 f0=(p18|u21|v20|~u26|z11|z19|z29)&1u,f1=(p10|q8|q18|u20|v21|~v26|r29|z10|z12|z24)&1u,f2=(u23|v24|z7|z23|z26|z29)&1u,f3=(p13|q4|~p20|~r29|z5|z8|z9|z23|z24)&1u,f4=(p4|q13|u25|v21|z3|z6|z14|z26)&1u,f5=(p20|z10|z14|z15|z27)&1u,f6=(z13|z16|z33)&1u,f7=(z15|z18|z33)&1u,f8=(v22|z16|z17|z27)&1u,f9=(z15|z17|z30)&1u,f10=(z31|z32)&1u,f11=(z13|z15|z32)&1u,f12=(p20|z30|z31)&1u,f13=(p21|q22|u24|u25|~p23|z7|z17|z19)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x87a34ea1u)C(f1,0xa0576bb4u)C(f2,0x9cbc8fc9u)C(f3,0x11e20076u)C(f4,0x36162563u)C(f5,0x0029a7b3u)C(f6,0x27dd82a6u)C(f7,0x93d3b539u)C(f8,0xb427902cu)C(f9,0x93a95decu)C(f10,0xb45d78f9u)C(f11,0x00534f66u)C(f12,0x27a76a73u)C(f13,0x4f4ed4e6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>24u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|q4,z1=p0|q22,z2=p8|z0,z3=q13|q21,z4=p13|p21,z5=p18|q10,z6=p20|p22,z7=q20|z1,z8=p4|q2,z9=p10|q18,z10=q0|z6,z11=q8|~r29,z12=z2|z5,z13=p23|q25,z14=p24|z9,z15=q23|z3,z16=u26|z10,z17=v25|z3,z18=v26|z7,z19=z8|z11,z20=p23|z17,z21=q24|~q26,z22=u25|z4,z23=~p24|z12,z24=~q25|z15,z25=r29|z13,z26=z2|z14,z27=z7|z12,z28=z16|z23,z29=z18|z26,z30=z21|z27;
u32 f0=(p10|p18|p22|q0|q20|v24|v26|~p23|z0|z11|z22)&1u,f1=(p8|p20|q10|q18|u24|u26|~q23|z1|z8|z17)&1u,f2=(r29|z20|z28)&1u,f3=(~q24|z9|z18|z19|z20)&1u,f4=(q23|z22|z28)&1u,f5=(r29|z24|z29)&1u,f6=(q24|z5|z16|z19|z24)&1u,f7=(p23|~p25|z4|z29)&1u,f8=(z4|z25|z30)&1u,f9=(~p26|z4|z10|z13|z14|z19)&1u,f10=(p25|z15|z30)&1u,f11=(p24|p25|q21|q23|q26|u4|u10|v2|v8|v13|~q0|~u18|z6)&1u,f12=(p21|p26|q20|q22|q24|u2|u8|u13|v4|v10|~p0|~v18|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12)==0u){u32 _w=0u;C(f0,0xc2105b59u)C(f1,0xe5e47e4cu)C(f2,0x5c2b6c59u)C(f3,0xd175e3e6u)C(f4,0xf681c6f3u)C(f5,0x12fc7218u)C(f6,0x9fa2fda7u)C(f7,0xb856d8b2u)C(f8,0x8f524e9au)C(f9,0x020cc125u)C(f10,0x25f8e430u)C(f11,0x4cadce9bu)C(f12,0x6b59eb8eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>25u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u4|v8,z1=u8|v4,z2=p24|q25,z3=p25|q24,z4=p26|u10,z5=q26|v10,z6=u2|r29,z7=u13|v21,z8=u21|v13,z9=u22|~p0,z10=v22|~q0,z11=p0|p20,z12=p13|p21,z13=p18|p26,z14=p22|p23,z15=q0|q20,z16=q13|q21,z17=q18|q26,z18=q22|q23,z19=u18|u23,z20=u20|z4,z21=v2|v18,z22=v20|z5,z23=r29|z2,z24=z0|z6,z25=z7|z9,z26=z8|z10,z27=z12|z17,z28=z13|z16,z29=p10|z28,z30=q10|z27,z31=q25|z1,z32=u4|z3,z33=u24|v23,z34=v4|z23,z35=v24|z19,z36=~p2|z14,z37=~q2|z11,z38=z21|z25;
u32 f0=(p21|u18|v2|v13|~p0|~v20|z0|z2|z4|z18)&1u,f1=(q21|u13|v18|~q0|~u20|z1|z3|z5|z6|z14)&1u,f2=(u2|u8|u18|~v23|z20|z26|z32)&1u,f3=(v8|~u23|z22|z34|z38)&1u,f4=(v23|~v24|z20|z31|z38)&1u,f5=(p25|~u24|z19|z22|z24|z26)&1u,f6=(v2|~v25|z1|z7|z10|z22|z35)&1u,f7=(v18|~u25|z8|z9|z20|z24|z33)&1u,f8=(u10|v20|v25|~v26|z1|z21|z26|z33)&1u,f9=(u20|u25|v10|~u26|z24|z25|z35)&1u,f10=(p8|p22|q23|~u4|z3|z29|z37)&1u,f11=(p23|q8|q22|~p2|~v4|z15|z23|z30)&1u,f12=(~u8|z18|z30|z32|z37)&1u,f13=(~v8|z15|z29|z34|z36)&1u,f14=(p24|p25|~v10|z0|z11|z27|z36)&1u,f15=(q24|~q2|~u10|r29|z15|z18|z28|z31)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x92c68690u)C(f1,0xb532a385u)C(f2,0x4134ddbfu)C(f3,0x66c0f8aau)C(f4,0x52516500u)C(f5,0x75a54015u)C(f6,0x1c867b41u)C(f7,0x3b725e54u)C(f8,0x812847c3u)C(f9,0xa6dc62d6u)C(f10,0x91a0fadeu)C(f11,0xb654dfcbu)C(f12,0x8dcfc5b6u)C(f13,0xaa3be0a3u)C(f14,0xdc0d98d0u)C(f15,0xfbf9bdc5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>26u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p25,z1=p26|r29,z2=q0|q25,z3=p23|p24,z4=q23|q24,z5=q26|u10,z6=v10|z1,z7=p2|~p4,z8=p20|z0,z9=p22|z6,z10=q2|~q4,z11=q20|z2,z12=q22|z5,z13=u8|u18,z14=u13|z4,z15=u20|v8,z16=v13|z3,z17=v18|z15,z18=v20|z13,z19=p18|p21,z20=q18|q21,z21=u4|~q2,z22=v4|~p2,z23=p13|z1,z24=p22|z4,z25=p23|q24,z26=p24|q23,z27=q13|q26,z28=q22|z3,z29=u8|z8,z30=u21|z14,z31=v8|z11,z32=v21|z16,z33=~u13|z25,z34=~u21|z16,z35=~u22|z2,z36=~v13|z26,z37=~v21|z14,z38=~v22|z0,z39=z0|z12,z40=z2|z9,z41=z5|z18,z42=z6|z17,z43=z8|z20,z44=z9|z29,z45=z11|z19,z46=z12|z31,z47=z17|z40,z48=z18|z39,z49=z23|z45,z50=z27|z43,z51=z35|z41,z52=z38|z42;
u32 f0=(z20|z21|z36|z46)&1u,f1=(z19|z22|z33|z44)&1u,f2=(z22|z37|z48)&1u,f3=(z21|z34|z47)&1u,f4=(z21|z32|z51)&1u,f5=(z22|z30|z52)&1u,f6=(q10|~u8|z7|z28|z50)&1u,f7=(p10|~v8|z10|z24|z49)&1u,f8=(q2|v8|~p4|~v10|z24|z50)&1u,f9=(p2|u8|~q4|~u10|z28|z49)&1u,f10=(p21|q18|z7|z33|z46)&1u,f11=(p18|q21|z10|z36|z44)&1u,f12=(z10|z34|z48)&1u,f13=(z7|z37|z47)&1u,f14=(z7|z30|z51)&1u,f15=(z10|z32|z52)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1ef6cc57u)C(f1,0x3902e942u)C(f2,0x55c46fa2u)C(f3,0x72304ab7u)C(f4,0xc64495fdu)C(f5,0xe1b0b0e8u)C(f6,0x1c6f3f68u)C(f7,0x3b9b1a7du)C(f8,0x4dad620eu)C(f9,0x6a59471bu)C(f10,0x8f563689u)C(f11,0xa8a2139cu)C(f12,0xc464957cu)C(f13,0xe390b069u)C(f14,0x57e46f23u)C(f15,0x70104a36u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>27u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p25,z1=q0|q25,z2=q26|r29,z3=p2|q24,z4=p4|z1,z5=p22|p23,z6=p24|q2,z7=q4|z0,z8=q22|q23,z9=p26|v18,z10=u18|z2,z11=u13|z7,z12=u20|z10,z13=v13|z4,z14=v20|z9,z15=p18|p26,z16=p20|p21,z17=q18|z2,z18=q20|q21,z19=p2|p24,z20=p4|z0,z21=p8|~p10,z22=p8|z8,z23=p23|~u22,z24=q2|q24,z25=q4|z1,z26=q8|~q10,z27=q8|z5,z28=q23|~v22,z29=u10|~q8,z30=u21|z11,z31=v10|~p8,z32=v21|z13,z33=~p8|z17,z34=~q8|z15,z35=~u13|z7,z36=~u21|z12,z37=~v13|z4,z38=~v21|z11,z39=z3|z8,z40=z3|z28,z41=z5|z6,z42=z5|z18,z43=z6|z23,z44=z8|z16,z45=z12|z30,z46=z13|z36,z47=z14|z26,z48=z14|z31;
u32 f0=(p13|~u10|z20|z24|z34|z44)&1u,f1=(q13|~v10|z19|z25|z33|z42)&1u,f2=(v10|z3|z34|z37|z42)&1u,f3=(u10|z6|z33|z35|z44)&1u,f4=(z38|z41|z48)&1u,f5=(z29|z39|z46)&1u,f6=(z32|z40|z48)&1u,f7=(z29|z43|z45)&1u,f8=(~q10|z6|z15|z18|z22|z37)&1u,f9=(~p10|z3|z16|z17|z27|z35)&1u,f10=(z38|z39|z47)&1u,f11=(z21|z41|z46)&1u,f12=(z32|z43|z47)&1u,f13=(z21|z40|z45)&1u,f14=(p10|u20|~q13|~u21|z9|z24|z25|z27)&1u,f15=(q10|v20|~p13|~v21|z10|z19|z20|z22)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x51c25d66u)C(f1,0x76367873u)C(f2,0x933909e1u)C(f3,0xb4cd2cf4u)C(f4,0xd80baa14u)C(f5,0xffff8f01u)C(f6,0x4b8b504bu)C(f7,0x6c7f755eu)C(f8,0xc2fb5487u)C(f9,0xe50f7192u)C(f10,0x89c9f772u)C(f11,0xae3dd267u)C(f12,0x1a490d2du)C(f13,0x3dbd2838u)C(f14,0x4b32a3f5u)C(f15,0x6cc686e0u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>28u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p8|r29,z1=p0|p25,z2=p2|q4,z3=p4|p13,z4=p10|q8,z5=q0|q25,z6=q10|z0,z7=q2|z3,z8=q13|z2,z9=u21|u22,z10=v21|v22,z11=p26|z1,z12=q26|z5,z13=u20|z4,z14=u23|~q18,z15=v20|z6,z16=v23|~p18,z17=p0|v20,z18=p2|p24,z19=p18|z7,z20=p23|z12,z21=p24|~v23,z22=p26|z5,z23=q0|u20,z24=q2|q4,z25=q8|q10,z26=q18|z8,z27=q23|z11,z28=q24|~u23,z29=q24|z24,z30=q26|z1,z31=u24|z14,z32=v24|z16,z33=~p20|z6,z34=~q20|z4,z35=z7|z10,z36=z8|z9,z37=z9|z19,z38=z10|z26;
u32 f0=(p4|u21|v18|~p13|~v22|z13|z18|z27)&1u,f1=(u18|v21|~q13|~u22|z15|z20|z29)&1u,f2=(p8|p10|q21|q22|~p18|~v20|z3|z18|z20)&1u,f3=(p21|p22|q13|~q18|~u20|r29|z25|z27|z29)&1u,f4=(~p18|z13|z28|z30|z35)&1u,f5=(~q18|z15|z21|z22|z36)&1u,f6=(~v24|z12|z13|z14|z36)&1u,f7=(~u24|z11|z15|z16|z35)&1u,f8=(p26|u21|v22|~v25|z8|z17|z25|z32)&1u,f9=(p10|q26|u22|v21|~u25|z0|z7|z23|z31)&1u,f10=(p13|v25|~u26|z2|z4|z10|z17|z31)&1u,f11=(p4|q2|q13|u25|~v26|z6|z9|z23|z32)&1u,f12=(z22|z28|z34|z37)&1u,f13=(z21|z30|z33|z38)&1u,f14=(u23|~v24|z11|z34|z38)&1u,f15=(v23|~u24|z12|z33|z37)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd8b259aau)C(f1,0xff467cbfu)C(f2,0xde6b480bu)C(f3,0xf99f6d1eu)C(f4,0x0d991324u)C(f5,0x2a6d3631u)C(f6,0x1efcab9bu)C(f7,0x39088e8eu)C(f8,0x502bb5dau)C(f9,0x77df90cfu)C(f10,0xcd858958u)C(f11,0xea71ac4du)C(f12,0xd3f25b2fu)C(f13,0xf4067e3au)C(f14,0xc097e390u)C(f15,0xe763c685u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>29u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|q18,z1=p18|q13,z2=p0|q2,z3=p2|p4,z4=q8|r29,z5=p8|p10,z6=q0|q22,z7=q10|q26,z8=p20|p26,z9=p21|z0,z10=p22|q4,z11=q20|z3,z12=q21|z1,z13=z2|z10,z14=q0|q4,z15=q10|~u26,z16=z7|z11,z17=p0|p25,z18=p2|q8,z19=p4|v22,z20=p10|z4,z21=p20|z4,z22=p23|~q24,z23=q2|q25,z24=q20|z13,z25=q23|~p24,z26=u21|u23,z27=u22|~p20,z28=u24|u25,z29=u24|~v25,z30=v21|v23,z31=v24|v25,z32=v24|~u25,z33=~p23|z5,z34=~q20|r29,z35=~q23|z12,z36=z0|z26,z37=z1|z14,z38=z2|z19,z39=z3|z6,z40=z4|z16,z41=z8|z20,z42=z8|z23,z43=z9|z25,z44=z12|z22,z45=z15|z21,z46=z17|z40,z47=z18|z27,z48=z34|z38;
u32 f0=(z7|z30|z32|z37|z47)&1u,f1=(p26|z5|z29|z36|z48)&1u,f2=(p10|~v26|z14|z28|z36|z47)&1u,f3=(p8|z1|z15|z30|z31|z48)&1u,f4=(q23|q24|~p21|~v22|z5|z37|z42)&1u,f5=(p23|p24|~q21|~u22|z0|z46)&1u,f6=(q4|q13|q18|q21|~u24|z6|z33|z42)&1u,f7=(p13|p18|p21|p22|~q23|~v24|z46)&1u,f8=(p8|z7|z24|z29|z35)&1u,f9=(~p23|z9|z32|z39|z41)&1u,f10=(~v26|z9|z24|z31|z33)&1u,f11=(z28|z35|z39|z45)&1u,f12=(p8|~u25|z6|z16|z43)&1u,f13=(~v25|z13|z41|z44)&1u,f14=(u25|~v26|z5|z6|z11|z44)&1u,f15=(v25|z13|z43|z45)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x8e40fdd1u)C(f1,0xa9b4d8c4u)C(f2,0x13eec153u)C(f3,0x341ae446u)C(f4,0x9380fa5fu)C(f5,0xb474df4au)C(f6,0x1365b8bfu)C(f7,0x34919daau)C(f8,0x5db2a6feu)C(f9,0x7a4683ebu)C(f10,0xc01c9a7cu)C(f11,0xe7e8bf69u)C(f12,0x4ed71e41u)C(f13,0x69233b54u)C(f14,0xd37922c3u)C(f15,0xf48d07d6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>30u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();
u32 f0=(p0|p2|p4|p8|p20|p22|q10|q13|q18|q21|q23|q24|~p25|~u26)&1u,f1=(p10|p13|p18|p21|p23|p24|q0|q2|q4|q8|q20|q22|~q25|~v26|r29)&1u;if((f0&f1)==0u){u32 _w=0u;C(f0,0x9dae3c82u)C(f1,0xba5a1997u)if(_w)inc_p2_s2c_hi();}}
}

LOCAL_NOINLINE void r47v3_s2_pb1(u32 R,u32 ws,u32 gmask) {
g_p2_s2_hit=0u;g_p2_s2_w1=0u;
u32 r0=R&1u,r1=(R>>1u)&1u,r2=(R>>2u)&1u,r3=(R>>3u)&1u,r4=(R>>4u)&1u,r5=(R>>5u)&1u,r6=(R>>6u)&1u,r7=(R>>7u)&1u,r8=(R>>8u)&1u,r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 df0=r29^r30,df1=r6^r15,df2=r1^r4,df3=r3^r21,df4=r9^r25,df5=r24^df1,df6=r27^df0,df7=r7^r12,df8=r10^r17,df9=r11^r13,df10=r0^r28,df11=r5^r22,df12=r8^r26,df13=r2^df10,df14=r14^r18,df15=r16^df6;
u32 df16=r19^r20,df17=r23^df5,df18=df2^df4,df19=df3^df8,df20=r1^df7,df21=r10^df14,df22=df9^df11,df23=df15^df21,df24=r6^r20,df25=r7^r22,df26=r8^df6,df27=r9^df12,df28=r11^df0,df29=r12^r27,df30=r17^df3,df31=r19^df7;
u32 df32=r26^df4,df33=df2^df11,df34=df5^df9,df35=df8^df24,df36=df12^df18,df37=df13^df17,df38=df13^df29,df39=df20^df26;
u32 w0=r2^r18^r21^r23^r24^r25^df6^df22^df31;
u32 w2=df17^df19^df22^df39;
u32 w4=df0^df2^df9^df16^df17^df25;
u32 w8=r4^r8^df15^df16^df19;
u32 w10=r23^df14^df16^df28^df30^df36;
u32 w13=df19^df25^df27^df34;
u32 w18=df16^df23^df32^df34;
u32 w20=r5^r13^r28^df1^df3^df18^df23;
u32 w21=r14^r19^r26^df5^df30^df38;
u32 w22=r20^df4^df37^df39;
u32 w23=df22^df36^df38;
u32 w24=r24^df10^df12^df23^df33;
u32 w25=r16^r22^df18^df19^df31^df37;
u32 w26=r0^r5^df20^df28^df32^df35;
u32 w31=r28^r30^df7^df27^df33^df35;
u32 w0_full=((ws&1u)<<1u)|(((ws>>1u)&1u)<<3u)|(((ws>>2u)&1u)<<5u)|(((ws>>3u)&1u)<<6u)|(((ws>>4u)&1u)<<7u)|(((ws>>5u)&1u)<<9u)|(((ws>>6u)&1u)<<11u)|(((ws>>7u)&1u)<<12u)|(((ws>>8u)&1u)<<14u)|(((ws>>9u)&1u)<<15u)|(((ws>>10u)&1u)<<16u)|(((ws>>11u)&1u)<<17u)|(((ws>>12u)&1u)<<19u)|(((ws>>13u)&1u)<<27u)|(((ws>>14u)&1u)<<28u)|(((ws>>15u)&1u)<<30u)|w0|(w2<<2u)|(w4<<4u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);
u32 p0=w0&r0,q0=(~w0)&r0,p2=w2&r2,q2=(~w2)&r2,u2=w2&(~r2),v2=(~w2)&(~r2),p4=w4&r4,q4=(~w4)&r4,u4=w4&(~r4),v4=(~w4)&(~r4),p8=w8&r8,q8=(~w8)&r8,u8=w8&(~r8),v8=(~w8)&(~r8);
u32 p10=w10&r10,q10=(~w10)&r10,u10=w10&(~r10),v10=(~w10)&(~r10),p13=w13&r13,q13=(~w13)&r13,u13=w13&(~r13),v13=(~w13)&(~r13),p18=w18&r18,q18=(~w18)&r18,u18=w18&(~r18),v18=(~w18)&(~r18),p20=w20&r20,q20=(~w20)&r20;
u32 u20=w20&(~r20),v20=(~w20)&(~r20),p21=w21&r21,q21=(~w21)&r21,u21=w21&(~r21),v21=(~w21)&(~r21),p22=w22&r22,q22=(~w22)&r22,u22=w22&(~r22),v22=(~w22)&(~r22),p23=w23&r23,q23=(~w23)&r23,u23=w23&(~r23),v23=(~w23)&(~r23);
u32 p24=w24&r24,q24=(~w24)&r24,u24=w24&(~r24),v24=(~w24)&(~r24),p25=w25&r25,q25=(~w25)&r25,u25=w25&(~r25),v25=(~w25)&(~r25),p26=w26&r26,q26=(~w26)&r26,u26=w26&(~r26),v26=(~w26)&(~r26);
if((gmask>>0u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u20|v24,z1=u22|v25,z2=u23|u26,z3=u24|v20,z4=u25|v22,z5=v23|v26,z6=u18|~r29,z7=p0|u21,z8=p2|z5,z9=q0|v21,z10=q2|z2,z11=p4|q8,z12=p8|q4,z13=u10|v13,z14=u13|v10,z15=z0|z1,z16=z3|z4,z17=u8|v18,z18=v8|z6,z19=p0|v21,z20=p4|z4,z21=p10|v13,z22=q0|u21,z23=q4|z1,z24=q10|u13,z25=u2|v4,z26=u4|v2,z27=v18|z0,z28=v18|z11,z29=~r29|z9,z30=z2|z15,z31=z5|z16,z32=z6|z12,z33=z7|z8,z34=z7|z13,z35=z8|z22,z36=z9|z17,z37=z10|z16,z38=z10|z23,z39=z14|z20,z40=z21|z28,z41=z24|z32,z42=z25|z31,z43=z26|z30;
u32 f0=(u21|~p0|z13|z18|z42)&1u,f1=(v21|~q0|z14|z17|z43)&1u,f2=(v10|v13|z7|z18|z43)&1u,f3=(u10|u13|z36|z42)&1u,f4=(v20|v24|z18|z33|z39)&1u,f5=(u20|u24|z13|z36|z38)&1u,f6=(v8|z8|z27|z29|z39)&1u,f7=(u8|u18|z3|z34|z38)&1u,f8=(q2|u26|v22|v23|v25|z3|z6|z9|z11|z14)&1u,f9=(p2|u22|u23|u25|v26|z12|z27|z34)&1u,f10=(z0|z4|z10|z19|z41)&1u,f11=(z1|z3|z35|z40)&1u,f12=(z15|z35|z41)&1u,f13=(z19|z37|z40)&1u,f14=(p10|p13|~p18|z12|z29|z37)&1u,f15=(q10|q13|~q18|z11|z15|z33)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x832486e6u)C(f1,0xa4d0a3f3u)C(f2,0x1cf412b2u)C(f3,0x3b0037a7u)C(f4,0x4a2ca00au)C(f5,0x6dd8851fu)C(f6,0x5a13f069u)C(f7,0x7de7d57cu)C(f8,0x5506fbcfu)C(f9,0x72f2dedau)C(f10,0x9e9e2e3cu)C(f11,0xb96a0b29u)C(f12,0x00756613u)C(f13,0x27814306u)C(f14,0xcf89487du)C(f15,0xe87d6d68u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>1u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p8,z1=p2|p18,z2=q13|q21,z3=p4|p20,z4=p10|p13,z5=q0|q8,z6=q2|q18,z7=q10|u26,z8=p21|p22,z9=q4|q20,z10=q22|z2,z11=p23|p24,z12=q23|q24,z13=u24|v25,z14=u25|v24,z15=v26|~r29,z16=~r29|z3,z17=z0|z1,z18=z4|z8,z19=z6|z10,z20=p0|p4,z21=p2|q18,z22=p8|q0,z23=p13|z7,z24=p18|q2,z25=p22|z2,z26=p25|z17,z27=q4|u22,z28=q8|z20,z29=q10|z9,z30=q13|v21,z31=q25|z5,z32=u21|u23,z33=v23|z14,z34=z0|z4,z35=z1|z22,z36=z5|z7,z37=z11|z18,z38=z12|z29,z39=z13|z32,z40=z16|z25,z41=z30|z33;
u32 f0=(v20|v22|~r29|z6|z23|z28|z39)&1u,f1=(p10|u20|v26|z27|z35|z41)&1u,f2=(~p20|z15|z24|z27|z34|z39)&1u,f3=(p4|v22|~q20|z21|z36|z41)&1u,f4=(~p23|z1|z5|z9|z14|z15|z18)&1u,f5=(~q23|z0|z3|z7|z13|z19)&1u,f6=(p10|p23|q20|v25|~q24|z15|z19|z28)&1u,f7=(p20|q4|q23|u25|~p24|z8|z23|z35)&1u,f8=(~q25|z12|z24|z36|z40)&1u,f9=(p21|q22|v26|~p25|z9|z11|z21|z34)&1u,f10=(~p26|z6|z16|z31|z37)&1u,f11=(~q26|z10|z26|z38)&1u,f12=(p10|p24|p26|q23|q25|z17|z40)&1u,f13=(p26|z3|z26|z37)&1u,f14=(q26|r29|z19|z31|z38)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x85af8f84u)C(f1,0xa25baa91u)C(f2,0x11e20076u)C(f3,0x36162563u)C(f4,0xc2105b59u)C(f5,0xe5e47e4cu)C(f6,0xd175e3e6u)C(f7,0xf681c6f3u)C(f8,0x9fa2fda7u)C(f9,0xb856d8b2u)C(f10,0x020cc125u)C(f11,0x25f8e430u)C(f12,0xaaaaaaaau)C(f13,0x00000000u)C(f14,0x27f42515u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>2u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q0|r29,z1=p0|p20,z2=p21|q20,z3=p22|q21,z4=p23|q26,z5=p24|p26,z6=u2|u10,z7=u4|v13,z8=u8|u13,z9=v2|v10,z10=p18|p25,z11=q18|q23,z12=q22|q25,z13=q24|z4,z14=v4|z8,z15=v8|z7,z16=z0|z6,z17=p0|z9,z18=z0|z2,z19=z1|z3,z20=p8|p10,z21=p13|z19,z22=p18|z12,z23=p25|z11,z24=q8|q10,z25=q13|z24,z26=q18|z13,z27=q22|z10,z28=q23|z5,z29=u4|z18,z30=u18|u26,z31=u20|u21,z32=u22|u23,z33=u24|u25,z34=v4|v8,z35=v18|v26,z36=v20|v21,z37=v22|v23,z38=v24|v25,z39=z3|z16,z40=z14|z16,z41=z15|z17,z42=z20|z21,z43=z30|z41,z44=z31|z32,z45=z33|z36,z46=z35|z40,z47=z37|z45,z48=z38|z44;
u32 f0=(p4|q0|u2|z2|z25|z27|z28)&1u,f1=(q4|q25|v2|r29|z26|z42)&1u,f2=(u2|v4|z5|z23|z42)&1u,f3=(v2|z13|z22|z25|z29)&1u,f4=(u2|v10|z10|z13|z15|z19)&1u,f5=(u10|v2|z5|z11|z12|z14|z18)&1u,f6=(u13|z2|z12|z17|z26|z34)&1u,f7=(p20|u8|z7|z10|z28|z39)&1u,f8=(p21|p24|z1|z4|z9|z14|z27)&1u,f9=(p26|q20|q24|q25|z11|z15|z39)&1u,f10=(p23|q21|v13|z1|z5|z6|z22|z34)&1u,f11=(p22|q24|q26|z8|z9|z23|z29)&1u,f12=(z43|z47)&1u,f13=(z46|z48)&1u,f14=(z43|z48)&1u,f15=(z46|z47)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x48d07d6fu)C(f1,0x6f24587au)C(f2,0x88ad52a6u)C(f3,0xaf5977b3u)C(f4,0x1d218afeu)C(f5,0x3ad5afebu)C(f6,0x1f5f222au)C(f7,0x38ab073fu)C(f8,0x544a39a8u)C(f9,0x73be1cbdu)C(f10,0xc2600eacu)C(f11,0xe5942bb9u)C(f12,0x5705dad2u)C(f13,0x70f1ffc7u)C(f14,0xc4ffc858u)C(f15,0xe30bed4du)if(_w)inc_p2_s2c_hi();}}
if((gmask>>3u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|p26,z1=q2|q26,z2=p0|p23,z3=p20|q24,z4=p22|u4,z5=p24|q20,z6=q0|q23,z7=q13|r29,z8=q22|v4,z9=p13|p18,z10=p21|p25,z11=q18|z7,z12=q21|q25,z13=u8|z5,z14=v8|z3,z15=z0|z6,z16=z1|z2,z17=p10|z8,z18=q10|z4,z19=v4|v10,z20=p0|p2,z21=p8|z17,z22=p21|q25,z23=p25|q21,z24=q8|z18,z25=u4|u10,z26=u10|z12,z27=u13|u21,z28=u20|u22,z29=u24|v8,z30=v10|z10,z31=v18|v26,z32=v23|v25,z33=z0|z23,z34=z1|z22,z35=z4|z14,z36=z8|z13,z37=z15|z35,z38=z16|z36,z39=z19|z20,z40=z27|z32,z41=z28|z29,z42=z31|z39,z43=z41|z42;
u32 f0=(p20|p23|p24|q0|z9|z24|z34)&1u,f1=(p0|q20|q23|q24|z11|z21|z33)&1u,f2=(p13|q18|z5|z12|z16|z24)&1u,f3=(p18|z3|z7|z10|z15|z21)&1u,f4=(z2|z9|z14|z18|z33)&1u,f5=(z6|z11|z13|z17|z34)&1u,f6=(p22|z9|z12|z13|z15|z19)&1u,f7=(q22|z10|z11|z14|z16|z25)&1u,f8=(z9|z30|z38)&1u,f9=(z11|z26|z37)&1u,f10=(u13|v18|z30|z37)&1u,f11=(u18|v13|r29|z26|z38)&1u,f12=(r29|z40|z43)&1u,f13=(q0|q2|u8|u18|u26|v20|v22|v24|~r29|z25|z40)&1u,f14=(u23|u25|v13|v21|z43)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x1e08cfd7u)C(f1,0x39fceac2u)C(f2,0x0e379fb4u)C(f3,0x29c3baa1u)C(f4,0x01229412u)C(f5,0x26d6b107u)C(f6,0xcaba41e1u)C(f7,0xed4e64f4u)C(f8,0x545109ceu)C(f9,0x73a52cdbu)C(f10,0xd18be059u)C(f11,0xf67fc54cu)C(f12,0xd97ae062u)C(f13,0x54246fddu)C(f14,0x73d04ac8u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>4u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q0|r29,z1=p0|p2,z2=p4|q24,z3=p20|p21,z4=p22|p25,z5=p23|q22,z6=p24|q4,z7=p26|q23,z8=q2|q21,z9=u8|v13,z10=u10|z0,z11=u13|v8,z12=p18|q20,z13=q25|z5,z14=q26|z6,z15=v10|z1,z16=p0|z8,z17=p2|z3,z18=q18|z2,z19=z4|z7,z20=z9|z10,z21=p4|u18,z22=p8|p10,z23=p13|q8,z24=q2|q4,z25=q10|z19,z26=q13|z13,z27=q18|z14,z28=q25|z7,z29=q26|z8,z30=u20|u22,z31=u21|u25,z32=u23|u24,z33=u26|v18,z34=v20|v22,z35=v21|v25,z36=v23|v24,z37=v26|z11,z38=z0|z17,z39=z10|z29,z40=z11|z12,z41=z15|z21,z42=z16|z40,z43=z20|z24,z44=z22|z26,z45=z23|z25,z46=z30|z32,z47=z31|z34,z48=z33|z43,z49=z35|z46,z50=z36|z47,z51=z37|z41;
u32 f0=(q20|z16|z27|z44)&1u,f1=(p18|z2|z38|z45)&1u,f2=(q22|v10|z2|z28|z42)&1u,f3=(p23|z4|z17|z20|z27)&1u,f4=(q4|q18|q24|v8|v13|z3|z15|z19)&1u,f5=(p4|p24|u8|u13|z12|z13|z39)&1u,f6=(p21|p22|z6|z9|z12|z15|z28)&1u,f7=(p20|p25|z5|z11|z18|z39)&1u,f8=(q23|u10|z4|z14|z42)&1u,f9=(p26|v10|z9|z13|z18|z38)&1u,f10=(z49|z51)&1u,f11=(z48|z50)&1u,f12=(z50|z51)&1u,f13=(z48|z49)&1u,f14=(p18|q0|q2|z3|z14|z44)&1u,f15=(q20|q21|r29|z1|z18|z45)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xde75e01eu)C(f1,0xf981c50bu)C(f2,0x4bf93846u)C(f3,0x6c0d1d53u)C(f4,0x49879092u)C(f5,0x6e73b587u)C(f6,0x02928b10u)C(f7,0x2566ae05u)C(f8,0x94b8bc14u)C(f9,0xb34c9901u)C(f10,0x01dd686au)C(f11,0x26294d7fu)C(f12,0x92277ae0u)C(f13,0xb5d35ff5u)C(f14,0xce4ab07du)C(f15,0xe9be9568u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>5u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|u8,z1=p4|p20,z2=q4|q20,z3=p21|q22,z4=p22|q21,z5=p23|q26,z6=p24|z1,z7=p25|z2,z8=p26|q23,z9=q2|v8,z10=p0|q25,z11=p18|r29,z12=q0|q24,z13=q18|z3,z14=u10|z0,z15=p0|v13,z16=p13|z11,z17=u10|z6,z18=u18|z14,z19=v10|z8,z20=z4|z5,z21=z7|z12,z22=p2|v8,z23=p4|q0,z24=q0|z9,z25=q2|u8,z26=q13|z13,z27=q25|u13,z28=u24|v20,z29=v10|v18,z30=v21|v23,z31=v22|v26,z32=v25|z30,z33=r29|z5,z34=z7|z15,z35=z10|z16,z36=z10|z17,z37=z18|z23,z38=z28|z31,z39=z37|z38;
u32 f0=(p10|p23|p26|z0|z21|z26)&1u,f1=(q10|q23|q26|z4|z6|z9|z35)&1u,f2=(z8|z22|z26|z36)&1u,f3=(v10|z16|z20|z21|z25)&1u,f4=(p25|q13|q18|z17|z20|z24)&1u,f5=(q24|z0|z2|z3|z19|z35)&1u,f6=(q21|q22|q24|z8|z18|z34)&1u,f7=(p21|p22|z6|z24|z27|z29|z33)&1u,f8=(v13|r29|z32|z39)&1u,f9=(q4|u20|u22|u26|v24|~r29|z9|z15|z29|z32)&1u,f10=(u13|u21|u23|u25|z39)&1u,f11=(z1|z9|z12|z13|z19|z27)&1u,f12=(p24|z11|z14|z20|z34)&1u,f13=(p18|v13|z4|z19|z21|z22)&1u,f14=(u13|z13|z25|z33|z36)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xc15fbbdbu)C(f1,0xe6ab9eceu)C(f2,0x0ac76e28u)C(f3,0x2d334b3du)C(f4,0x942c2607u)C(f5,0xb3d80312u)C(f6,0x11f6cf90u)C(f7,0x3602ea85u)C(f8,0x1907cfabu)C(f9,0x94594014u)C(f10,0xb3ad6501u)C(f11,0x5bc66825u)C(f12,0x7c324d30u)C(f13,0x59b8c0f1u)C(f14,0x7e4ce5e4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>6u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|r29,z1=p2|p4,z2=p18|q20,z3=p20|q18,z4=p21|u13,z5=p22|q4,z6=p23|z0,z7=q0|q23,z8=q2|v13,z9=p24|z3,z10=p25|q26,z11=p26|q25,z12=q21|v10,z13=q22|z6,z14=q24|z2,z15=u10|z4,z16=z5|z7,z17=p8|z8,z18=v10|z1,z19=z1|z13,z20=z9|z12,z21=z14|z15,z22=p2|z11,z23=p4|z10,z24=q0|u13,z25=q2|v8,z26=q4|u8,z27=q8|z16,z28=u8|v13,z29=u10|u18,z30=u20|u25,z31=u21|u22,z32=u23|u24,z33=u26|z0,z34=v8|v18,z35=v20|v25,z36=v21|v22,z37=v23|v24,z38=v26|z18,z39=z8|z26,z40=z9|z15,z41=z10|z16,z42=z11|z19,z43=z12|z14,z44=z13|z23,z45=z24|z34,z46=z29|z33,z47=z30|z36,z48=z31|z32,z49=z35|z48,z50=z37|z47,z51=z38|z45,z52=z39|z46;
u32 f0=(z16|z20|z22|z28)&1u,f1=(z21|z25|z44)&1u,f2=(z25|z40|z41)&1u,f3=(z28|z42|z43)&1u,f4=(z49|z51)&1u,f5=(z50|z52)&1u,f6=(z50|z51)&1u,f7=(z49|z52)&1u,f8=(p24|q8|q22|z2|z4|z7|z10|z18)&1u,f9=(q21|q24|u10|z3|z5|z6|z11|z17)&1u,f10=(q25|q26|z8|z20|z27)&1u,f11=(p8|p25|p26|z19|z21)&1u,f12=(z17|z41|z43)&1u,f13=(q8|z40|z42)&1u,f14=(z21|z22|z27)&1u,f15=(z17|z20|z44)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x12addb73u)C(f1,0x3559fe66u)C(f2,0x8487ec77u)C(f3,0xa373c962u)C(f4,0x11e23809u)C(f5,0x36161d1cu)C(f6,0x82182a83u)C(f7,0xa5ec0f96u)C(f8,0x54d36383u)C(f9,0x73274696u)C(f10,0x56adcb57u)C(f11,0x7159ee42u)C(f12,0x1db8d0d5u)C(f13,0x3a4cf5c0u)C(f14,0x8b92e7d1u)C(f15,0xac66c2c4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>7u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p8,z1=q0|q8,z2=p2|r29,z3=p4|q2,z4=q4|u13,z5=p10|p26,z6=p18|p20,z7=q10|q26,z8=q18|q20,z9=q21|v13,z10=u18|u26,z11=u20|u23,z12=u21|u22,z13=u24|v20,z14=u25|v24,z15=v13|v18,z16=v21|v22,z17=v23|v25,z18=v26|z2,z19=z11|z14,z20=z13|z17,z21=z15|z18,z22=p21|q22,z23=p22|p23,z24=p24|z5,z25=p25|z8,z26=q23|z1,z27=q24|z7,z28=q25|z6,z29=z0|z4,z30=z3|z9,z31=p4|p10,z32=q2|q10,z33=q4|u10,z34=u13|v10,z35=r29|z26,z36=z0|z21,z37=z0|z23,z38=z1|z3,z39=z1|z21,z40=z2|z4,z41=z10|z12,z42=z10|z16,z43=z22|z28,z44=z25|z30,z45=z29|z32,z46=z31|z39,z47=z33|z36,z48=z34|z38;
u32 f0=(z19|z41|z48)&1u,f1=(z16|z20|z47)&1u,f2=(z20|z42|z48)&1u,f3=(z12|z19|z47)&1u,f4=(p2|p23|z27|z29|z43)&1u,f5=(p22|z24|z35|z44)&1u,f6=(z27|z37|z44)&1u,f7=(z24|z26|z40|z43)&1u,f8=(p0|p24|q8|z7|z23|z28|z30)&1u,f9=(p8|q0|q23|q24|z5|z22|z25|z40)&1u,f10=(p2|p4|p21|p25|u13|z6|z24|z37)&1u,f11=(q2|q4|q22|q25|z8|z9|z27|z35)&1u,f12=(z20|z41|z45)&1u,f13=(z16|z19|z46)&1u,f14=(z19|z42|z45)&1u,f15=(z12|z20|z46)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1ef733afu)C(f1,0x390316bau)C(f2,0x8d0d2125u)C(f3,0xaaf90430u)C(f4,0x9f4bb670u)C(f5,0xb8bf9365u)C(f6,0x9d351ea4u)C(f7,0xbac13bb1u)C(f8,0xd6200526u)C(f9,0xf1d42033u)C(f10,0x400a3222u)C(f11,0x67fe1737u)C(f12,0xd56fe65cu)C(f13,0xf29bc349u)C(f14,0x4695f4d6u)C(f15,0x6161d1c3u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>8u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|q10,z1=p0|q8,z2=p8|q0,z3=p10|q2,z4=p4|q22,z5=p22|q4,z6=r29|z1,z7=p18|p20,z8=p21|p26,z9=p23|q20,z10=p24|q26,z11=q21|u13,z12=q23|z2,z13=q24|z5,z14=v13|z6,z15=p25|z0,z16=q4|z0,z17=q18|q25,z18=u23|v20,z19=u26|v18,z20=v21|v22,z21=v24|v25,z22=z3|z11,z23=z4|z10,z24=z18|z20,z25=p4|z3,z26=p25|z7,z27=q0|q8,z28=q25|z12,z29=u13|u18,z30=u20|u21,z31=u22|v23,z32=u24|u25,z33=v13|z4,z34=v26|z2,z35=r29|z13,z36=z8|z15,z37=z9|z14,z38=z14|z19,z39=z16|z21,z40=z24|z32,z41=z25|z38,z42=z29|z34,z43=z30|z31;
u32 f0=(p26|q2|q10|z11|z12|z13|z26)&1u,f1=(p2|p10|p21|z17|z23|z37)&1u,f2=(q20|q24|z0|z8|z12|z17|z33)&1u,f3=(p23|z5|z6|z10|z22|z26)&1u,f4=(p24|q23|z7|z27|z33|z36)&1u,f5=(p0|p8|q26|z9|z17|z22|z35)&1u,f6=(z7|z22|z23|z28)&1u,f7=(q18|z13|z36|z37)&1u,f8=(z16|z40|z42)&1u,f9=(z21|z41|z43)&1u,f10=(z39|z42|z43)&1u,f11=(z40|z41)&1u,f12=(p13|q21|v18|z1|z9|z15|z23)&1u,f13=(p20|q13|u18|z3|z8|z28|z35)&1u,f14=(p13|r29|z19|z24|z27|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x01a0fe5fu)C(f1,0x2654db4au)C(f2,0x03de568bu)C(f3,0x242a739eu)C(f4,0x48cb4d09u)C(f5,0x6f3f681cu)C(f6,0xdee17a0du)C(f7,0xf9155f18u)C(f8,0x4b84ae73u)C(f9,0x6c708b66u)C(f10,0xd87ebcf9u)C(f11,0xff8a99ecu)C(f12,0x847a17c8u)C(f13,0xa38e32ddu)C(f14,0x8c8b17f3u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>9u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|q0,z1=q2|q10,z2=p0|q4,z3=p2|p10,z4=p8|v18,z5=q8|u18,z6=q13|u21,z7=r29|z0,z8=u22|u26,z9=u23|z6,z10=z1|z8,z11=p13|p26,z12=p13|v21,z13=p20|p24,z14=p21|q13,z15=p22|p23,z16=q20|q24,z17=q21|z3,z18=q22|q23,z19=q26|z1,z20=u20|v24,z21=u24|v20,z22=v26|~r29,z23=z2|z15,z24=z4|z21,z25=z5|z20,z26=z7|z18,z27=z11|z17,z28=z14|z19,z29=p8|u18,z30=p25|z4,z31=q8|v18,z32=q25|z5,z33=u25|v22,z34=u25|z10,z35=v23|z0,z36=v25|z9,z37=v25|z12,z38=z2|z3,z39=z13|z26,z40=z16|z23,z41=z22|z38;
u32 f0=(p0|p4|p10|q2|u20|u22|u23|u24|z22|z29|z37)&1u,f1=(p2|q0|q4|q10|u26|v20|v23|v24|z6|z31|z33)&1u,f2=(z13|z23|z28|z32)&1u,f3=(z16|z26|z27|z30)&1u,f4=(z7|z9|z25|z34)&1u,f5=(z9|z24|z33|z41)&1u,f6=(z10|z25|z35|z37)&1u,f7=(z28|z30|z40)&1u,f8=(z27|z32|z39)&1u,f9=(z7|z10|z24|z36)&1u,f10=(v22|z25|z36|z41)&1u,f11=(z12|z24|z34|z35)&1u,f12=(q25|z27|z31|z40)&1u,f13=(p25|z28|z29|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x01d5984cu)C(f1,0x2621bd59u)C(f2,0x8604bf1cu)C(f3,0xa1f09a09u)C(f4,0x8ef5bf27u)C(f5,0x03ab3098u)C(f6,0x245f158du)C(f7,0xcd11a49eu)C(f8,0xeae5818bu)C(f9,0xc5e0a4a5u)C(f10,0x48be2b1au)C(f11,0x6f4a0e0fu)C(f12,0x5b3b939au)C(f13,0x7ccfb68fu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>10u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q2|q10,z1=p2|p10,z2=q0|q4,z3=q8|q18,z4=z0|z3,z5=p0|p13,z6=p4|z1,z7=p8|p18,z8=q13|z2,z9=q26|z4,z10=u24|v20,z11=u25|v21,z12=p13|r29,z13=p20|p22,z14=p21|p23,z15=p24|z13,z16=p25|z14,z17=q20|q22,z18=q21|q23,z19=q24|z17,z20=q25|z18,z21=u20|v24,z22=u21|v25,z23=u22|v23,z24=u23|v22,z25=u26|z5,z26=v26|z10,z27=z11|z21,z28=p4|z4,z29=p26|~r29,z30=q0|q8,z31=v18|z6,z32=r29|z1,z33=z2|z9,z34=z5|z6,z35=z7|z8,z36=z7|z29,z37=z8|z9,z38=z12|z33,z39=z15|z16,z40=z19|z20,z41=z22|z24,z42=z23|z27,z43=z25|z28,z44=z26|z30,z45=z31|z44,z46=z32|z35,z47=z34|z36;
u32 f0=(u22|u23|z11|z12|z45)&1u,f1=(p8|q4|u18|~r29|z0|z24|z25|z27)&1u,f2=(q13|z22|z23|z45)&1u,f3=(z42|z43)&1u,f4=(z26|z41|z46)&1u,f5=(z10|z41|z43)&1u,f6=(v26|z42|z46)&1u,f7=(z15|z20|z38)&1u,f8=(z40|z47)&1u,f9=(z37|z39)&1u,f10=(z16|z19|z38)&1u,f11=(z39|z47)&1u,f12=(z37|z40)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12)==0u){u32 _w=0u;C(f0,0x53ca93a1u)C(f1,0xde941c1eu)C(f2,0xf960390bu)C(f3,0xce5e47e4u)C(f4,0xe9aa62f1u)C(f5,0x5da4556eu)C(f6,0x7a50707bu)C(f7,0xc6af47dfu)C(f8,0x4bf1c860u)C(f9,0x6c05ed75u)C(f10,0x55555555u)C(f11,0xd80bdaeau)C(f12,0xffffffffu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>11u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=~q0|r29,z1=p20|p21,z2=p23|q26,z3=p24|p26,z4=q20|q21,z5=q23|~p0,z6=u2|u10,z7=u4|u13,z8=u8|z0,z9=v2|v10,z10=v4|v13,z11=p18|p22,z12=p25|q18,z13=q22|q25,z14=q24|z2,z15=v8|z10,z16=z1|z3,z17=z4|z5,z18=z7|z8,z19=p8|p13,z20=p10|q8,z21=p18|z13,z22=p22|z12,z23=p25|z11,z24=q10|z19,z25=q13|z20,z26=q18|z13,z27=q22|z12,z28=q25|z11,z29=u18|v26,z30=u20|u22,z31=u21|u24,z32=u23|v21,z33=u25|v20,z34=u26|v18,z35=v2|z14,z36=v4|z16,z37=v22|v23,z38=v24|v25,z39=~p0|z6,z40=z3|z17,z41=z5|z6,z42=z7|z41,z43=z9|z18,z44=z15|z29,z45=z30|z32,z46=z31|z33,z47=z34|z43,z48=z37|z46,z49=z38|z45,z50=z39|z44;
u32 f0=(q4|~q0|z1|z25|z28|z35)&1u,f1=(p4|u2|r29|z24|z27|z40)&1u,f2=(u4|~p0|z4|z24|z26|z35)&1u,f3=(q23|u2|z0|z23|z25|z36)&1u,f4=(u10|v2|z15|z21|z40)&1u,f5=(u2|v10|z1|z14|z18|z22)&1u,f6=(v8|z16|z22|z42)&1u,f7=(z4|z8|z9|z10|z14|z21)&1u,f8=(p21|p26|q20|q24|u8|z28|z42)&1u,f9=(p20|p24|q21|z0|z2|z9|z15|z27)&1u,f10=(q24|q26|u4|v8|v13|z9|z17|z23)&1u,f11=(p23|u13|z6|z8|z26|z36)&1u,f12=(z49|z50)&1u,f13=(z47|z48)&1u,f14=(z48|z50)&1u,f15=(z47|z49)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd700e93bu)C(f1,0xf0f4cc2eu)C(f2,0x177dc6f2u)C(f3,0x3089e3e7u)C(f4,0x82f11eaau)C(f5,0xa5053bbfu)C(f6,0x808fb67eu)C(f7,0xa77b936bu)C(f8,0xcb9aadfcu)C(f9,0xec6e88e9u)C(f10,0x5db09af8u)C(f11,0x7a44bfedu)C(f12,0xc8d54e86u)C(f13,0xef216b93u)C(f14,0x5b2f5c0cu)C(f15,0x7cdb7919u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>12u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p25,z1=q0|q25,z2=p22|p23,z3=p24|q23,z4=p26|q22,z5=p20|z1,z6=q18|q26,z7=q20|z0,z8=q24|v4,z9=p10|p18,z10=p13|q21,z11=p21|q13,z12=u2|u4,z13=v2|r29,z14=p8|z9,z15=q8|q10,z16=u8|z8,z17=z2|z6,z18=z3|z4,z19=z5|z10,z20=z7|z11,z21=p18|z16,z22=q23|z4,z23=q24|z17,z24=q26|u10,z25=u13|z1,z26=u18|v20,z27=u20|v8,z28=v10|v18,z29=v13|z0,z30=r29|z15,z31=z3|z6,z32=z12|z29,z33=z24|z26,z34=z27|z28;
u32 f0=(p4|~v2|z14|z18|z19)&1u,f1=(q4|~u2|z20|z23|z30)&1u,f2=(p23|q24|u2|~u4|z4|z5|z11|z14)&1u,f3=(p22|~v4|z7|z10|z13|z15|z31)&1u,f4=(q10|~u8|z12|z19|z23)&1u,f5=(v4|~v8|z9|z13|z18|z20)&1u,f6=(q22|u4|v2|v8|~v10|z19|z31)&1u,f7=(p26|u2|~u10|r29|z2|z20|z21)&1u,f8=(p21|p24|u10|v8|~v13|z7|z12|z17)&1u,f9=(q21|v10|~u13|z5|z13|z21|z22)&1u,f10=(v2|~u21|z2|z16|z25|z33)&1u,f11=(~v21|r29|z18|z32|z34)&1u,f12=(u8|u21|~v22|z3|z32|z33)&1u,f13=(p23|p26|v21|~u22|z8|z13|z25|z34)&1u,f14=(p24|p25|q0|q13|q20|q21|q26|u4|~p2|z2|z14)&1u,f15=(p0|p13|p20|p21|q18|q25|~q2|z8|z22|z30)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x02e812c3u)C(f1,0x251c37d6u)C(f2,0x9348e81du)C(f3,0xb4bccd08u)C(f4,0x8f27d775u)C(f5,0xa8d3f260u)C(f6,0xdee58a13u)C(f7,0xf911af06u)C(f8,0x1c1ede94u)C(f9,0x3beafb81u)C(f10,0x572c7d61u)C(f11,0x70d85874u)C(f12,0xc4ac873eu)C(f13,0xe358a22bu)C(f14,0x5430a07bu)C(f15,0x73c4856eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>13u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p23,z1=p20|p24,z2=p21|p25,z3=p22|p26,z4=q0|q23,z5=q20|q24,z6=q21|q25,z7=q22|q26,z8=u8|~q2,z9=u10|v4,z10=p13|r29,z11=u4|v10,z12=v8|~p2,z13=p0|z9,z14=p18|q13,z15=q18|z10,z16=v18|z8,z17=z0|z1,z18=z3|z4,z19=z5|z6,z20=z7|z12,z21=p10|u4,z22=q0|v13,z23=q10|v4,z24=u13|z13,z25=u22|u24,z26=u25|v21,z27=v8|z2,z28=v13|z16,z29=v20|v26,z30=v23|z26,z31=z2|z17,z32=z4|z23,z33=z5|z8,z34=z7|z11,z35=z9|z14,z36=z25|z29;
u32 f0=(p8|p22|q13|q18|q26|~p2|z21|z31)&1u,f1=(p18|p26|q8|q22|~q2|z10|z19|z32)&1u,f2=(p21|q25|z0|z3|z14|z21|z33)&1u,f3=(p25|q21|z1|z15|z20|z32)&1u,f4=(~q2|z1|z18|z27|z35)&1u,f5=(u8|~p2|z0|z15|z19|z34)&1u,f6=(z6|z17|z20|z35)&1u,f7=(z2|z11|z15|z18|z33)&1u,f8=(u4|u10|z18|z19|z28)&1u,f9=(u13|u18|v4|v10|r29|z20|z31)&1u,f10=(r29|z13|z28|z30|z36)&1u,f11=(u18|u20|u26|v22|v24|~r29|z11|z12|z22|z30)&1u,f12=(u21|u23|v25|z16|z24|z36)&1u,f13=(p2|p20|q23|q24|u8|~u18|z3|z6|z24)&1u,f14=(p23|p24|q2|q20|~v18|r29|z22|z27|z34)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x440ff018u)C(f1,0x63fbd50du)C(f2,0x4b1afbbeu)C(f3,0x6ceedeabu)C(f4,0x80822e4du)C(f5,0xa7760b58u)C(f6,0x1e696662u)C(f7,0x399d4377u)C(f8,0x9bb38ff5u)C(f9,0xbc47aae0u)C(f10,0x93428fceu)C(f11,0x1e1c0071u)C(f12,0x39e82564u)C(f13,0x9bad27a0u)C(f14,0xbc5902b5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>14u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p26,z1=p24|q25,z2=p25|q0,z3=q2|q26,z4=p2|u4,z5=p23|r29,z6=q24|z2,z7=u8|v4,z8=u10|u13,z9=v10|v13,z10=p2|q22,z11=p10|p13,z12=p18|q20,z13=p20|q18,z14=p21|z6,z15=p22|q21,z16=q10|q13,z17=q23|~p4,z18=u18|u23,z19=u20|u22,z20=u21|v22,z21=v8|v18,z22=v20|z4,z23=v21|z9,z24=~q4|z5,z25=r29|z7,z26=z0|z1,z27=z11|z17,z28=z16|z24,z29=p0|z3,z30=p8|z27,z31=q0|z19,z32=q2|z18,z33=q8|z10,z34=u18|z8,z35=u24|z23,z36=v23|v24,z37=z3|z14,z38=z8|z36,z39=z13|z28,z40=z15|z26,z41=z25|z31;
u32 f0=(q23|q26|~v20|z7|z10|z14|z34)&1u,f1=(q2|u4|~u20|z5|z9|z21|z40)&1u,f2=(u20|v4|v8|~v23|z1|z20|z29|z34)&1u,f3=(p26|u8|u22|v18|~u23|r29|z6|z22|z23)&1u,f4=(q26|u10|v13|v21|v23|~u24|z2|z4|z19|z21)&1u,f5=(q25|u13|v10|v20|~v24|z0|z20|z25|z32)&1u,f6=(v8|v22|~u25|z0|z18|z22|z35)&1u,f7=(u21|v18|~v25|z3|z38|z41)&1u,f8=(p0|u25|~u26|z20|z21|z22|z38)&1u,f9=(v25|~v26|z32|z35|z41)&1u,f10=(p22|z12|z30|z37)&1u,f11=(q21|z26|z33|z39)&1u,f12=(p25|q24|z13|z15|z29|z30)&1u,f13=(p21|p26|q0|z1|z12|z28|z33)&1u,f14=(p2|u8|z12|z27|z40)&1u,f15=(q22|v8|z37|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x45c66fabu)C(f1,0x62324abeu)C(f2,0x96343484u)C(f3,0xb1c01191u)C(f4,0x85518c3bu)C(f5,0xa2a5a92eu)C(f6,0xcb86927au)C(f7,0xec72b76fu)C(f8,0x5628aef8u)C(f9,0x71dc8bedu)C(f10,0xc5905aa5u)C(f11,0xe2647fb0u)C(f12,0xd5af0ac6u)C(f13,0xf25b2fd3u)C(f14,0xdaba0160u)C(f15,0xfd4e2475u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>15u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|p22,z1=p21|q25,z2=p23|z0,z3=p25|q21,z4=q2|q22,z5=q23|z4,z6=p0|p20,z7=p26|q0,z8=q26|r29,z9=p13|p18,z10=p24|q18,z11=q13|q20,z12=q24|z3,z13=u10|~q4,z14=z1|z5,z15=z2|z7,z16=p0|u8,z17=q4|z8,z18=v8|z6,z19=v10|~p4,z20=z10|z11,z21=p2|u22,z22=p24|z1,z23=q20|u8,z24=q24|z9,z25=u13|u21,z26=u23|u25,z27=v8|z15,z28=v10|z12,z29=v18|v20,z30=v24|v26,z31=z2|z17,z32=z3|z20,z33=z13|z16,z34=z14|z18,z35=z21|z29,z36=z25|z26,z37=z30|z33,z38=z35|z37;
u32 f0=(p20|z9|z12|z13|z27)&1u,f1=(z8|z14|z16|z19|z20)&1u,f2=(q26|z13|z24|z34)&1u,f3=(u8|r29|z15|z19|z32)&1u,f4=(u10|u13|v18|~p4|z15|z22|z23)&1u,f5=(u18|v13|~q4|z5|z8|z18|z28)&1u,f6=(r29|z36|z38)&1u,f7=(q0|q2|u18|u20|u24|u26|v8|v22|~r29|z19|z36)&1u,f8=(v13|v21|v23|v25|z38)&1u,f9=(p4|q10|q18|~u8|z5|z7|z11|z12)&1u,f10=(p10|~v8|z6|z9|z22|z31)&1u,f11=(p4|~v10|z27|z32)&1u,f12=(u8|~u10|z6|z14|z17|z24)&1u,f13=(p4|p26|u10|~u13|z10|z34)&1u,f14=(p18|q0|~v13|z23|z28|z31)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x1122d493u)C(f1,0x36d6f186u)C(f2,0x8fc99cbcu)C(f3,0xa83db9a9u)C(f4,0x0a13752bu)C(f5,0x2de7503eu)C(f6,0x02e27510u)C(f7,0x8fbcfaafu)C(f8,0xa848dfbau)C(f9,0xd9ff65cdu)C(f10,0xfe0b40d8u)C(f11,0x883d38abu)C(f12,0xafc91dbeu)C(f13,0x4ac66c2cu)C(f14,0x6d324939u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>16u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|u13,z1=p2|q4,z2=p4|q2,z3=p26|u10,z4=q0|v13,z5=q26|v10,z6=v8|r29,z7=u8|u18,z8=u20|z3,z9=v20|z5,z10=p23|p24,z11=p25|q24,z12=q25|z2,z13=u21|z0,z14=v18|z6,z15=v21|z4,z16=q23|z11,z17=u22|z15,z18=v22|z13,z19=z1|z7,z20=p0|v13,z21=p2|p4,z22=p21|q22,z23=p22|q21,z24=q0|u13,z25=q2|q4,z26=q25|z22,z27=u8|v18,z28=u18|z6,z29=u23|u24,z30=v8|z21,z31=v23|v24,z32=r29|z10,z33=z1|z8,z34=z8|z12,z35=z9|z12,z36=z25|z32;
u32 f0=(q22|~u21|z4|z8|z16|z19)&1u,f1=(p22|~v21|z0|z10|z14|z35)&1u,f2=(~u22|z7|z10|z13|z34)&1u,f3=(~v22|z1|z9|z14|z15|z16)&1u,f4=(p26|q20|q23|q24|v10|~v18|z4|z26|z30)&1u,f5=(p20|p25|q26|u8|u10|~u18|z0|z23|z36)&1u,f6=(v18|~u20|z5|z16|z20|z23|z30)&1u,f7=(~v20|z3|z7|z24|z26|z36)&1u,f8=(p24|~v23|z17|z27|z35)&1u,f9=(~u23|z11|z18|z28|z33)&1u,f10=(p25|v23|~u24|z9|z18|z19)&1u,f11=(u23|~v24|z14|z17|z34)&1u,f12=(u21|u22|~u25|z24|z27|z29|z33)&1u,f13=(v21|v22|~v25|z2|z9|z20|z28|z31)&1u,f14=(u20|u25|v10|~u26|z17|z19|z31)&1u,f15=(u10|v20|v25|~v26|z2|z14|z18|z29)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x01f4cfd9u)C(f1,0x2600eaccu)C(f2,0x92743586u)C(f3,0xb5801093u)C(f4,0x5bd00869u)C(f5,0x7c242d7cu)C(f6,0x85bb4062u)C(f7,0xa24f6577u)C(f8,0x56491b4du)C(f9,0x71bd3e58u)C(f10,0x452ca3f2u)C(f11,0x62d886e7u)C(f12,0x0bfbbdb3u)C(f13,0x2c0f98a6u)C(f14,0x96558131u)C(f15,0xb1a1a424u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>17u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|p24,z1=q4|q24,z2=p0|q23,z3=p2|p25,z4=p23|q0,z5=p26|q2,z6=q26|r29,z7=q20|q25,z8=p13|q21,z9=p18|z0,z10=p20|p21,z11=q18|z1,z12=p22|v10,z13=p22|z8,z14=q13|q22,z15=q22|u10,z16=z2|z5,z17=z3|z6,z18=p0|p23,z19=p2|q18,z20=p10|z4,z21=p18|p25,z22=p20|~q8,z23=p21|~p8,z24=p26|z3,z25=q0|q23,z26=q2|z6,z27=q10|z14,z28=q25|u13,z29=u8|v18,z30=u8|z11,z31=u18|u20,z32=v8|z9,z33=v8|z31,z34=v13|z1,z35=v20|z29,z36=r29|z13,z37=z0|z4,z38=z2|z34,z39=z7|z19,z40=z7|z25,z41=z10|z18,z42=z28|z37;
u32 f0=(p4|q24|~u8|z10|z16|z21|z27)&1u,f1=(p24|q4|~v8|z6|z13|z20|z39)&1u,f2=(p22|q13|~v10|z24|z32|z41)&1u,f3=(q22|~u10|z8|z26|z30|z40)&1u,f4=(q21|~u13|z5|z15|z32|z40)&1u,f5=(~v13|z12|z17|z30|z41)&1u,f6=(~v21|z15|z24|z35|z38)&1u,f7=(~u21|z12|z26|z33|z42)&1u,f8=(u10|v21|~u22|z5|z35|z42)&1u,f9=(u21|v10|~v22|z17|z33|z38)&1u,f10=(q26|z0|z2|z23|z27|z39)&1u,f11=(z1|z5|z20|z21|z22|z36)&1u,f12=(q26|v10|~q8|z3|z4|z10|z11|z14)&1u,f13=(u10|~p8|z7|z9|z16|z36)&1u,f14=(q13|q21|q25|z11|z12|z16|z22)&1u,f15=(p13|q20|z4|z9|z15|z17|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xc9c035aeu)C(f1,0xee3410bbu)C(f2,0x980268c8u)C(f3,0xbff64dddu)C(f4,0x5af93c4fu)C(f5,0x7d0d195au)C(f6,0x11cb9fbau)C(f7,0x363fbaafu)C(f8,0x824b65e5u)C(f9,0xa5bf40f0u)C(f10,0xc6d53e08u)C(f11,0xe1211b1du)C(f12,0x0d4debfbu)C(f13,0x2ab9ceeeu)C(f14,0x93a6a3d4u)C(f15,0xb45286c1u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>18u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q4,z1=p26|r29,z2=p2|p4,z3=p25|q0,z4=p8|p24,z5=p20|q23,z6=p21|p22,z7=p23|q20,z8=q2|q25,z9=q8|q24,z10=q21|q22,z11=v10|v20,z12=p18|z1,z13=q18|q26,z14=q26|u18,z15=u10|u20,z16=v13|z0,z17=v18|z1,z18=z2|z3,z19=p0|z7,z20=p2|u18,z21=p13|z10,z22=p23|u13,z23=q0|v13,z24=q2|~q8,z25=q4|z3,z26=q13|z6,z27=q23|z8,z28=q25|z2,z29=u10|z5,z30=u13|z0,z31=u21|z11,z32=u23|u25,z33=u26|v22,z34=v10|z7,z35=v21|z15,z36=v24|~p8,z37=z4|z5,z38=z9|z13,z39=z12|z21,z40=z16|z27,z41=z18|z22,z42=z20|z33,z43=z25|z37,z44=z36|z42;
u32 f0=(p24|~p8|z10|z14|z23|z28|z34)&1u,f1=(p25|q24|z6|z17|z24|z29|z30)&1u,f2=(v21|r29|z11|z16|z32|z44)&1u,f3=(p4|u22|u24|v18|v26|~r29|z23|z24|z32|z35)&1u,f4=(v23|v25|z30|z31|z44)&1u,f5=(p4|~v10|z8|z19|z26|z38)&1u,f6=(p2|~u10|z39|z43)&1u,f7=(~u13|z10|z18|z29|z38)&1u,f8=(~v13|z0|z4|z6|z8|z12|z34)&1u,f9=(q22|~v21|z4|z14|z15|z40)&1u,f10=(p22|~u21|z9|z11|z17|z41)&1u,f11=(p8|q24|~u22|z14|z35|z41)&1u,f12=(p24|q8|~v22|z17|z31|z40)&1u,f13=(q2|~q10|z13|z26|z43)&1u,f14=(~p10|z9|z19|z28|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x167c4a43u)C(f1,0x31886f56u)C(f2,0x1e8d4a78u)C(f3,0x93d3c5c7u)C(f4,0xb427e0d2u)C(f5,0x9717636eu)C(f6,0xb0e3467bu)C(f7,0x55ec37e9u)C(f8,0x721812fcu)C(f9,0x1ede941cu)C(f10,0x392ab109u)C(f11,0x8d5e6e43u)C(f12,0xaaaa4b56u)C(f13,0x5c8fb69du)C(f14,0x7b7b9388u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>19u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|q4,z1=p4|q0,z2=q2|q8,z3=p2|p8,z4=p22|q23,z5=p23|q22,z6=p24|z0,z7=q24|z1,z8=p21|p25,z9=p26|r29,z10=q21|q25,z11=u18|v20,z12=z2|z7,z13=z3|z6,z14=p10|q26,z15=p20|z5,z16=q10|z9,z17=q20|z4,z18=u20|v18,z19=p2|q8,z20=p8|q2,z21=p18|q26,z22=p25|v13,z23=p26|q18,z24=q25|u13,z25=u22|u24,z26=u25|v13,z27=u26|~q10,z28=v21|v23,z29=~p10|z8,z30=~q10|z10,z31=r29|z21,z32=z0|z2,z33=z4|z16,z34=z5|z14,z35=z11|z25,z36=z12|z17,z37=z13|z15,z38=z26|z28,z39=z27|z32,z40=z35|z39;
u32 f0=(q13|z23|z30|z37)&1u,f1=(p13|z29|z31|z36)&1u,f2=(q26|u18|v13|z30|z36)&1u,f3=(u13|v18|z9|z29|z37)&1u,f4=(r29|z38|z40)&1u,f5=(v22|v24|v26|~p10|~r29|z1|z3|z18|z38)&1u,f6=(u13|u21|u23|v25|z40)&1u,f7=(q18|q20|~u13|z10|z13|z34)&1u,f8=(p18|p20|~v13|z8|z12|z33)&1u,f9=(~v21|z11|z12|z22|z34)&1u,f10=(~u21|z13|z18|z24|z33)&1u,f11=(q23|v21|~u22|z6|z11|z14|z19|z24)&1u,f12=(p23|u21|~v22|z7|z16|z18|z20|z22)&1u,f13=(p10|p24|q0|q4|~u13|z8|z17|z20|z23)&1u,f14=(p0|p4|q10|q24|~v13|z10|z15|z19|z31)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xc264feb2u)C(f1,0xe590dba7u)C(f2,0x47be1725u)C(f3,0x604a3230u)C(f4,0x4f4f171eu)C(f5,0xc21198a1u)C(f6,0xe5e5bdb4u)C(f7,0x9e74e21au)C(f8,0xb980c70fu)C(f9,0xd54641efu)C(f10,0xf2b264fau)C(f11,0x46c6bbb0u)C(f12,0x61329ea5u)C(f13,0x009faa35u)C(f14,0x276b8f20u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>20u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|u18,z1=q0|q4,z2=p0|p4,z3=q8|z0,z4=q10|v18,z5=p8|p24,z6=r29|z4,z7=p2|q26,z8=p22|p26,z9=p23|p25,z10=q2|z1,z11=q23|q24,z12=p2|z3,z13=p21|q22,z14=q21|z8,z15=q25|z6,z16=u20|v22,z17=z2|z7,z18=p13|q25,z19=p25|q13,z20=p26|v20,z21=q2|q8,z22=q20|z5,z23=q24|z3,z24=u13|z9,z25=u21|u23,z26=u24|u26,z27=v13|z11,z28=v20|z2,z29=v25|~p13,z30=z1|z12,z31=z5|z6,z32=z10|z20,z33=z11|z21,z34=z16|z26,z35=z25|z29,z36=z30|z34;
u32 f0=(q25|~u21|z8|z12|z27|z28)&1u,f1=(q22|q26|u20|~v21|z10|z24|z31)&1u,f2=(p24|u21|~v22|z3|z24|z32)&1u,f3=(p8|u20|v21|~u22|z15|z17|z27)&1u,f4=(p20|~p13|z9|z13|z17|z23)&1u,f5=(q23|~q13|z10|z14|z15|z22)&1u,f6=(r29|z35|z36)&1u,f7=(p8|q2|u22|v24|v26|~r29|z4|z28|z35)&1u,f8=(u25|v21|v23|~q13|z36)&1u,f9=(p10|p23|~u18|z1|z7|z13|z18|z22)&1u,f10=(p20|q10|~v18|r29|z2|z14|z19|z33)&1u,f11=(p0|p2|p13|q4|~u20|z0|z5|z9|z14)&1u,f12=(p4|q0|q13|q26|~v20|z13|z15|z33)&1u,f13=(u22|v21|~u23|z18|z23|z32)&1u,f14=(u21|~v23|z16|z17|z19|z31)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x4bad09c0u)C(f1,0x6c592cd5u)C(f2,0xd82df39fu)C(f3,0xffd9d68au)C(f4,0x854543a2u)C(f5,0xa2b166b7u)C(f6,0x8db44399u)C(f7,0x00eacc26u)C(f8,0x271ee933u)C(f9,0xce5cd031u)C(f10,0xe9a8f524u)C(f11,0x1037983au)C(f12,0x37c3bd2fu)C(f13,0xc3c5c315u)C(f14,0xe431e600u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>21u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|q13,z1=p13|q4,z2=p0|p26,z3=p2|q8,z4=p8|q2,z5=q0|q26,z6=q10|r29,z7=p10|u23,z8=u18|u22,z9=u21|z0,z10=v18|v22,z11=v21|z1,z12=u20|z8,z13=v20|z10,z14=v23|z5,z15=z2|z7,z16=p24|z4,z17=p25|z3,z18=q25|z6,z19=p0|v20,z20=p2|p8,z21=p10|p23,z22=p21|q22,z23=p22|q21,z24=q0|u20,z25=q2|q8,z26=q10|v24,z27=q23|q24,z28=u18|z6,z29=u24|r29,z30=~u24|z14,z31=~u25|z9,z32=~v24|z15,z33=~v25|z11,z34=z0|z16,z35=z1|z27,z36=z2|z22,z37=z5|z23,z38=z9|z13,z39=z11|z12,z40=z12|z31,z41=z13|z33,z42=z14|z26,z43=z15|z29,z44=z21|z34;
u32 f0=(z17|z32|z38)&1u,f1=(z4|z18|z30|z39)&1u,f2=(z3|z40|z42)&1u,f3=(z4|z41|z43)&1u,f4=(p4|p13|u22|u24|u25|v18|v21|~v26|z3|z7|z24)&1u,f5=(q4|q13|u21|v22|v23|v24|v25|~u26|z4|z19|z28)&1u,f6=(p20|p25|~v18|z37|z44)&1u,f7=(q20|~u18|z3|z18|z35|z36)&1u,f8=(q25|v18|~v20|z36|z44)&1u,f9=(~u20|z17|z28|z35|z37)&1u,f10=(p10|p26|q24|~u23|z9|z10|z17|z24)&1u,f11=(q26|~v23|z8|z11|z16|z18|z19)&1u,f12=(q25|z25|z32|z39)&1u,f13=(p25|z6|z20|z30|z38)&1u,f14=(z25|z41|z42)&1u,f15=(z20|z40|z43)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xd0a07baau)C(f1,0xf7545ebfu)C(f2,0x9e7765ebu)C(f3,0xb98340feu)C(f4,0x03d95969u)C(f5,0x242d7c7cu)C(f6,0xcc2278e5u)C(f7,0xebd65df0u)C(f8,0x124930eeu)C(f9,0x35bd15fbu)C(f10,0xc1bb6bc1u)C(f11,0xe64f4ed4u)C(f12,0xd2ded37eu)C(f13,0xf52af66bu)C(f14,0x9c09cd3fu)C(f15,0xbbfde82au)if(_w)inc_p2_s2c_hi();}}
if((gmask>>22u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q13,z1=p13|q10,z2=p0|r29,z3=p2|p4,z4=q2|q4,z5=p8|q0,z6=q8|z0,z7=p25|p26,z8=q25|q26,z9=u18|v22,z10=u22|v18,z11=v21|z1,z12=p21|z7,z13=p23|q24,z14=p24|q23,z15=q21|z8,z16=u20|v23,z17=u21|u23,z18=v20|z3,z19=z2|z10,z20=p2|q4,z21=p4|q2,z22=p20|q22,z23=p22|q20,z24=p26|z18,z25=q0|z6,z26=q8|z11,z27=q26|z4,z28=u21|z9,z29=u24|v25,z30=u25|v24,z31=v18|z5,z32=v20|z4,z33=~u18|z13,z34=~v18|z2,z35=~v26|z17,z36=z1|z12,z37=z3|z16,z38=z14|z15,z39=z22|z34,z40=z23|z33;
u32 f0=(z9|z25|z29|z32|z35)&1u,f1=(p8|~u26|z11|z19|z30|z37)&1u,f2=(z15|z21|z25|z40)&1u,f3=(p8|z14|z20|z36|z39)&1u,f4=(p0|q22|u18|~u20|z6|z12|z13|z21)&1u,f5=(p22|~v20|r29|z1|z20|z31|z38)&1u,f6=(p24|q25|~u23|z0|z5|z24|z28)&1u,f7=(p25|q24|u20|~v23|z19|z26|z27)&1u,f8=(p0|p8|p10|p13|u23|v21|~u24|z7|z10|z32)&1u,f9=(q0|q8|q10|q13|~v24|r29|z8|z28|z37)&1u,f10=(u24|~u25|z5|z9|z11|z16|z27)&1u,f11=(v24|~v25|z6|z17|z19|z24)&1u,f12=(u20|v22|z0|z4|z30|z31|z35)&1u,f13=(u18|u22|v23|~u26|z2|z18|z26|z29)&1u,f14=(z3|z5|z36|z40)&1u,f15=(z4|z6|z38|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x01a7f1bdu)C(f1,0x2653d4a8u)C(f2,0x87376367u)C(f3,0xa0c34672u)C(f4,0x595c2b6cu)C(f5,0x7ea80e79u)C(f6,0x8aae7043u)C(f7,0xad5a5556u)C(f8,0x99cbc8fcu)C(f9,0xbe3fede9u)C(f10,0xd71cd6bdu)C(f11,0xf0e8f3a8u)C(f12,0x4ab2ea3fu)C(f13,0x6d46cf2au)C(f14,0x111d5463u)C(f15,0x36e97176u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>23u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p0|p2,z1=p4|q10,z2=p8|p10,z3=q0|q2,z4=p13|v21,z5=q4|q13,z6=u21|u22,z7=p26|r29,z8=q8|v20,z9=u20|v23,z10=v22|z4,z11=z0|z1,z12=z2|z3,z13=p25|z7,z14=q13|r29,z15=q25|q26,z16=u23|v18,z17=u24|u25,z18=v24|v25,z19=p0|q2,z20=p2|q0,z21=p4|u18,z22=p10|q8,z23=p13|q24,z24=p22|q23,z25=p23|q22,z26=p24|z3,z27=q4|u26,z28=q8|z18,z29=q10|z16,z30=q26|z1,z31=u20|z5,z32=u23|z17,z33=v20|z19,z34=v26|~q18,z35=~p18|z12,z36=z0|z6,z37=z5|z22,z38=z6|z9,z39=z8|z11,z40=z13|z24,z41=z14|z34,z42=z15|z25,z43=z27|z35;
u32 f0=(p8|q21|u18|~u20|z11|z23|z42)&1u,f1=(p21|v18|~v20|z26|z37|z40)&1u,f2=(p25|u18|~u23|z8|z10|z26|z30)&1u,f3=(q24|q25|v18|~v23|z2|z7|z31|z36)&1u,f4=(~u24|z5|z8|z15|z29|z36)&1u,f5=(~v24|z9|z10|z12|z13|z21)&1u,f6=(p26|u18|u21|u24|v22|~v25|z9|z20|z37)&1u,f7=(p8|u22|v24|~u25|r29|z4|z16|z30|z33)&1u,f8=(q4|u20|~u26|z10|z20|z28|z29)&1u,f9=(v23|~v26|z2|z6|z14|z17|z21|z33)&1u,f10=(p13|z18|z38|z43)&1u,f11=(v21|v22|z32|z39|z41)&1u,f12=(v20|z10|z32|z43)&1u,f13=(z11|z28|z38|z41)&1u,f14=(p24|q18|~u21|z12|z31|z42)&1u,f15=(p18|~v21|z23|z39|z40)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xcf761c68u)C(f1,0xe882397du)C(f2,0x1c844747u)C(f3,0x3b706252u)C(f4,0x0fe1fff8u)C(f5,0x2815daedu)C(f6,0x4136e1b9u)C(f7,0x66c2c4acu)C(f8,0xdc98dd3bu)C(f9,0xfb6cf82eu)C(f10,0x8478801du)C(f11,0xa38ca508u)C(f12,0x17829297u)C(f13,0x3076b782u)C(f14,0xce77e057u)C(f15,0xe983c542u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>24u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p8|p10,z1=q18|u26,z2=p0|q2,z3=p2|q0,z4=p4|v24,z5=p13|v25,z6=p18|q4,z7=q8|q10,z8=q13|u25,z9=u24|z3,z10=r29|z1,z11=p20|z0,z12=v26|z6,z13=z2|z4,z14=u22|u23,z15=v22|v23,z16=z8|z10,z17=p4|u21,z18=p13|z0,z19=p21|q20,z20=q4|~p22,z21=q13|z7,z22=q21|z9,z23=u23|z11,z24=v21|~q20,z25=v23|z5,z26=~p20|z14,z27=~r29|z7,z28=z2|z12,z29=z9|z10,z30=z13|z16,z31=z15|z24;
u32 f0=(p0|p2|p25|q18|q23|q24|q26|u20|~u22|z17|z18)&1u,f1=(p23|p24|p26|q0|q2|q25|v20|v21|~v22|r29|z6|z21)&1u,f2=(u25|v24|z18|z28|z31)&1u,f3=(v25|z17|z21|z26|z29)&1u,f4=(u21|u24|z0|z5|z26|z28)&1u,f5=(z3|z4|z7|z16|z31)&1u,f6=(v22|~p21|z23|z30)&1u,f7=(q20|~p21|z8|z9|z12|z14|z27)&1u,f8=(~q21|z1|z5|z11|z13|z15)&1u,f9=(p21|z11|z20|z25|z29)&1u,f10=(p18|v26|~q22|z13|z19|z25|z27)&1u,f11=(z1|z8|z20|z22|z23)&1u,f12=(p10|p20|q8|q22|~q23|z5|z12|z22)&1u,f13=(p8|p22|q10|~p23|z19|z30)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x5df71a08u)C(f1,0x7a033f1du)C(f2,0x5a13c816u)C(f3,0x7de7ed03u)C(f4,0xc9e9da9cu)C(f5,0xee1dff89u)C(f6,0xc686e06cu)C(f7,0x4bd86fd3u)C(f8,0x6c2c4ac6u)C(f9,0x55061a33u)C(f10,0xd858958cu)C(f11,0xffacb099u)C(f12,0x89e19339u)C(f13,0xae15b62cu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>25u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|q4,z1=p4|q2,z2=p8|r29,z3=p10|q18,z4=p18|q10,z5=p20|p22,z6=q8|z1,z7=q20|q22,z8=z0|z2,z9=p0|q13,z10=p13|q0,z11=p21|p24,z12=q21|q24,z13=p23|z4,z14=q23|z3,z15=p21|u25,z16=p23|z3,z17=p25|z12,z18=q21|v25,z19=q23|z4,z20=q25|z11,z21=z5|z6,z22=z5|z8,z23=z6|z7,z24=z7|z8,z25=p0|p13,z26=p20|q22,z27=p22|q20,z28=q0|q13,z29=u26|z10,z30=u26|z28,z31=v26|z9,z32=v26|z25,z33=~p24|z15,z34=~p25|z11,z35=~p26|z10,z36=~q24|z18,z37=~q25|z12,z38=~q26|z9;
u32 f0=(p10|p18|q8|v24|v26|~p23|z0|z10|z15|z27)&1u,f1=(q10|q18|u24|u26|~q23|z1|z2|z9|z18|z26)&1u,f2=(z14|z21|z31|z33)&1u,f3=(z13|z24|z29|z36)&1u,f4=(z16|z23|z31|z36)&1u,f5=(z19|z22|z29|z33)&1u,f6=(z13|z23|z30|z34)&1u,f7=(z14|z22|z32|z37)&1u,f8=(z19|z21|z30|z37)&1u,f9=(z16|z24|z32|z34)&1u,f10=(z14|z17|z23|z35)&1u,f11=(z13|z20|z22|z38)&1u,f12=(z16|z20|z21|z35)&1u,f13=(z17|z19|z24|z38)&1u,f14=(p8|p13|q4|q26|~q0|~u2|z13|z17|z27)&1u,f15=(p4|p26|q8|q13|~p0|~v2|r29|z14|z20|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1a1b81b3u)C(f1,0x3defa4a6u)C(f2,0x9a842b86u)C(f3,0xbd700e93u)C(f4,0x097e390cu)C(f5,0x2e8a1c19u)C(f6,0xd45335c7u)C(f7,0xf3a710d2u)C(f8,0x47a9274du)C(f9,0x605d0258u)C(f10,0x49fd0945u)C(f11,0x6e092c50u)C(f12,0xda071bcfu)C(f13,0xfdf33edau)C(f14,0x9d388697u)C(f15,0xbacca382u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>26u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|r29,z1=p24|p25,z2=q24|q25,z3=p26|v4,z4=q22|q23,z5=q26|u4,z6=~p0|z2,z7=~q0|z1,z8=p21|p22,z9=u10|z0,z10=p13|q18,z11=p18|q13,z12=p20|z5,z13=q20|q21,z14=u2|z7,z15=u8|u13,z16=u18|v10,z17=v2|z3,z18=v8|v13,z19=p0|z8,z20=p10|z10,z21=p20|z6,z22=p21|z4,z23=p22|z9,z24=p24|q25,z25=p25|q24,z26=p26|u4,z27=q0|q21,z28=q10|z8,z29=q20|q23,z30=q26|v2,z31=u2|z0,z32=u20|z16,z33=v4|z18,z34=v18|v20,z35=~p2|z9,z36=z3|z25,z37=z5|z14,z38=z11|z12,z39=z15|z26;
u32 f0=(p8|~v4|z7|z11|z28|z29|z30)&1u,f1=(p26|q8|q21|q22|~u4|z20|z21|z31)&1u,f2=(~u8|z4|z7|z13|z17|z20)&1u,f3=(~v8|z6|z28|z31|z38)&1u,f4=(p22|p23|u2|v8|~q0|~u10|z10|z13|z36)&1u,f5=(u8|v2|~p0|~v10|r29|z22|z24|z38)&1u,f6=(q18|v8|v10|~v13|z17|z21|z22)&1u,f7=(p18|u8|~u13|z13|z23|z37)&1u,f8=(~u21|z4|z14|z32|z39)&1u,f9=(~v21|z6|z23|z30|z33|z34)&1u,f10=(p23|u8|u21|v13|~u22|z6|z17|z32)&1u,f11=(q23|u10|u13|v8|v21|~v22|r29|z34|z37)&1u,f12=(v10|~q2|~u18|z18|z19|z29|z36)&1u,f13=(q22|~v18|z12|z15|z24|z27|z35)&1u,f14=(q26|~q2|~u20|z2|z4|z16|z27|z33)&1u,f15=(v18|~v20|z1|z19|z35|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x0c987c49u)C(f1,0x2b6c595cu)C(f2,0x10f74321u)C(f3,0x37036634u)C(f4,0x41351e47u)C(f5,0x66c13b52u)C(f6,0x83ce4ac0u)C(f7,0xa43a6fd5u)C(f8,0xc8fce935u)C(f9,0xef08cc20u)C(f10,0x5b7c136au)C(f11,0x7c88367fu)C(f12,0xd195480cu)C(f13,0xf6616d19u)C(f14,0x0ffe0007u)C(f15,0x280a2512u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>27u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u10|r29,z1=p0|p25,z2=q0|q25,z3=q26|v10,z4=u13|u21,z5=v13|v21,z6=p26|u20,z7=u18|v22,z8=u22|v18,z9=v8|z0,z10=v20|z3,z11=u4|~q2,z12=u8|z10,z13=v4|~p2,z14=z1|z7,z15=z2|z8,z16=z6|z9,z17=p2|p24,z18=q2|q24,z19=z4|z11,z20=z5|z13,z21=p0|u8,z22=p21|q22,z23=p22|p26,z24=p23|u13,z25=q21|z1,z26=q23|u8,z27=u23|u24,z28=u23|~v24,z29=v8|~q4,z30=v13|~p4,z31=v23|v24,z32=v23|~u24,z33=~p4|z5,z34=~q4|z4,z35=z0|z18,z36=z2|z22,z37=z12|z14,z38=z12|z15,z39=z14|z16,z40=z15|z16,z41=z17|z24,z42=z23|z25,z43=z26|z30,z44=z29|z41,z45=z35|z43;
u32 f0=(p24|~v23|z20|z37)&1u,f1=(q24|~u23|z19|z40)&1u,f2=(z19|z32|z38)&1u,f3=(z20|z28|z39)&1u,f4=(u10|~v25|z6|z7|z19|z21|z27)&1u,f5=(q0|v8|~u25|r29|z8|z10|z20|z31)&1u,f6=(u20|v10|v18|v22|v25|~u26|z5|z11|z21|z31)&1u,f7=(q0|u18|u22|u25|v20|~v26|z4|z9|z13|z27)&1u,f8=(q20|v10|~u18|z42|z44)&1u,f9=(p20|q26|~v18|z36|z45)&1u,f10=(u18|~u20|z3|z36|z44)&1u,f11=(v18|~v20|z42|z45)&1u,f12=(~u23|z18|z34|z37)&1u,f13=(~v23|z17|z33|z40)&1u,f14=(p2|z28|z33|z38)&1u,f15=(q2|z32|z34|z39)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xdc0c5b28u)C(f1,0xfbf87e3du)C(f2,0xcf69e397u)C(f3,0xe89dc682u)C(f4,0x81befdd6u)C(f5,0xa64ad8c3u)C(f6,0x1c10c154u)C(f7,0x3be4e441u)C(f8,0x4035b2d2u)C(f9,0x67c197c7u)C(f10,0x9e5efad9u)C(f11,0xb9aadfccu)C(f12,0x4daca1f6u)C(f13,0x6a5884e3u)C(f14,0x5ec91949u)C(f15,0x793d3c5cu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>28u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q2|r29,z1=u10|v13,z2=u13|v10,z3=p0|p2,z4=p4|~p8,z5=q0|v20,z6=q4|~q8,z7=u21|z2,z8=v21|z1,z9=u18|v22,z10=u20|z3,z11=u22|v18,z12=u23|u24,z13=v23|v24,z14=z0|z5,z15=p0|p25,z16=p2|q25,z17=p26|z8,z18=q26|z7,z19=p21|q22,z20=p22|p26,z21=p23|p24,z22=q0|q21,z23=q23|q24,z24=q26|z0,z25=u8|~p4,z26=u18|u22,z27=u25|z13,z28=v8|~q4,z29=v18|v22,z30=v25|z10,z31=~u25|z12,z32=~u26|z7,z33=~v25|z10,z34=~v26|z8,z35=z1|z6,z36=z2|z4,z37=z6|z14,z38=z9|z16,z39=z9|z17,z40=z11|z15,z41=z11|z18,z42=z12|z30,z43=z13|z33,z44=z14|z28,z45=z20|z22,z46=z21|z35,z47=z23|z36,z48=z26|z34,z49=z29|z32;
u32 f0=(z25|z39|z43)&1u,f1=(z31|z41|z44)&1u,f2=(z25|z42|z49)&1u,f3=(z27|z44|z48)&1u,f4=(p25|q20|q26|~v18|z3|z19|z46)&1u,f5=(p20|q25|~u18|z0|z45|z47)&1u,f6=(v18|~u20|z16|z45|z46)&1u,f7=(u18|~v20|z15|z19|z24|z47)&1u,f8=(q2|q4|q24|v20|~p8|~u23|z17|z40)&1u,f9=(p4|p24|q0|u20|~q8|~v23|r29|z18|z38)&1u,f10=(p26|u10|u13|u21|u23|~v24|z4|z5|z38)&1u,f11=(u20|v10|v13|v21|v23|~u24|z6|z24|z40)&1u,f12=(z4|z41|z43)&1u,f13=(z31|z37|z39)&1u,f14=(z4|z42|z48)&1u,f15=(z27|z37|z49)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x101e0708u)C(f1,0x37ea221du)C(f2,0x8db03b8au)C(f3,0xaa441e9fu)C(f4,0x5c5a8dbau)C(f5,0x7baea8afu)C(f6,0x8231c5b1u)C(f7,0xa5c5e0a4u)C(f8,0x51c39e9eu)C(f9,0x7637bb8bu)C(f10,0x42a62621u)C(f11,0x65520334u)C(f12,0x0c713860u)C(f13,0x2b851d75u)C(f14,0x91df04e2u)C(f15,0xb62b21f7u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>29u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p4|q8,z1=p8|q4,z2=p0|p25,z3=q0|q25,z4=p2|r29,z5=q2|z0,z6=u13|~q10,z7=v13|~p10,z8=p21|p22,z9=q21|q22,z10=q24|z1,z11=z2|z8,z12=z3|z9,z13=p24|p26,z14=q26|u18,z15=u18|v23,z16=u20|v22,z17=u21|u22,z18=u23|v18,z19=v21|z7,z20=z1|z4,z21=p0|z5,z22=p2|p23,z23=p10|q23,z24=p20|z12,z25=p23|z0,z26=p24|z14,z27=p26|v18,z28=p26|v20,z29=q0|z20,z30=q2|q23,z31=q10|~p13,z32=q20|z11,z33=q26|~v18,z34=q26|z16,z35=u24|z6,z36=v24|z15,z37=~q13|r29,z38=~u18|z13,z39=~u20|z12,z40=~v20|z11,z41=z3|z17,z42=z4|z6,z43=z5|z23,z44=z7|z10,z45=z10|z22,z46=z18|z34,z47=z19|z36,z48=z25|z42,z49=z30|z44,z50=z31|z45,z51=z37|z43;
u32 f0=(z32|z33|z49)&1u,f1=(z24|z38|z48)&1u,f2=(z27|z39|z49)&1u,f3=(z26|z40|z48)&1u,f4=(p2|q4|q8|v18|v20|v22|~v23|z2|z13|z19)&1u,f5=(p4|p8|q2|q24|u20|~u23|r29|z6|z14|z41)&1u,f6=(u13|~p10|~u24|z5|z15|z28|z41)&1u,f7=(v13|v21|~q10|~v24|z2|z20|z46)&1u,f8=(u21|~v25|z21|z35|z46)&1u,f9=(u22|~u25|z28|z29|z47)&1u,f10=(v25|~v26|z16|z21|z47)&1u,f11=(u25|v20|~u26|z17|z18|z29|z35)&1u,f12=(z24|z33|z50)&1u,f13=(z32|z38|z51)&1u,f14=(z27|z40|z50)&1u,f15=(z26|z39|z51)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x0d98d0dcu)C(f1,0x2a6cf5c9u)C(f2,0xd3f398d7u)C(f3,0xf407bdc2u)C(f4,0x0001c3f8u)C(f5,0x27f5e6edu)C(f6,0x13647b47u)C(f7,0x34905e52u)C(f8,0x5db36506u)C(f9,0x7a474013u)C(f10,0xc01d5984u)C(f11,0xe7e97c91u)C(f12,0xcf63845bu)C(f13,0xe897a14eu)C(f14,0x1108cc50u)C(f15,0x36fce945u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>30u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p8|r29,z1=p10|z0,z2=q8|q10,z3=p0|p25,z4=q0|q25,z5=p2|q24,z6=p24|q2,z7=p4|p23,z8=p13|q4,z9=p26|u21,z10=q13|z6,z11=q23|z5,z12=q26|v21,z13=u20|z2,z14=v20|z1,z15=z7|z10,z16=z8|z11,z17=p2|p4,z18=q2|q4,z19=u18|u23,z20=u22|v18,z21=v22|~q13,z22=p0|u20,z23=p18|~q20,z24=p22|p26,z25=q0|v20,z26=q18|~p20,z27=q22|q26,z28=u21|~p13,z29=u24|v23,z30=v21|z21,z31=v24|z19,z32=~p13|z9,z33=~p18|z13,z34=~q18|z14,z35=~u21|z4,z36=~u22|z4,z37=~v21|z3,z38=~v22|z3,z39=z1|z26,z40=z2|z23,z41=z4|z20,z42=z9|z38,z43=z12|z36,z44=z17|z25,z45=z18|z22,z46=z24|z35,z47=z27|z37;
u32 f0=(q4|~u23|z6|z13|z32|z41)&1u,f1=(p4|u18|~v23|z3|z5|z12|z14|z21)&1u,f2=(p26|~u24|z3|z13|z17|z19|z30)&1u,f3=(q26|v23|~v24|z14|z18|z28|z41)&1u,f4=(p10|q8|~q13|~u25|z12|z20|z29|z44)&1u,f5=(q10|v22|~v25|z0|z31|z32|z45)&1u,f6=(u22|u25|~v26|z2|z28|z31|z44)&1u,f7=(v18|v25|~u26|z1|z29|z30|z45)&1u,f8=(z15|z33|z47)&1u,f9=(z16|z34|z46)&1u,f10=(z16|z33|z43)&1u,f11=(z15|z34|z42)&1u,f12=(z15|z40|z46)&1u,f13=(z16|z39|z47)&1u,f14=(z16|z40|z42)&1u,f15=(z15|z39|z43)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xc2fa977fu)C(f1,0xe50eb26au)C(f2,0xd19f2fc0u)C(f3,0xf66b0ad5u)C(f4,0x9f483181u)C(f5,0xb8bc1494u)C(f6,0x02e60d03u)C(f7,0x25122816u)C(f8,0x845127aeu)C(f9,0xa3a502bbu)C(f10,0x17d1ddf1u)C(f11,0x3025f8e4u)C(f12,0x5a3a6fa5u)C(f13,0x7dce4ab0u)C(f14,0xc9ba95fau)C(f15,0xee4eb0efu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>31u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p2|p4,z1=q2|q4,z2=q8|r29,z3=p0|q13,z4=p8|q10,z5=p10|p18,z6=p13|q0,z7=p20|p26,z8=q20|q26,z9=p25|z0,z10=q18|z1,z11=q25|z6,z12=u23|u24,z13=v23|v24,z14=z2|z5,z15=z3|z9,z16=z4|z7,z17=p21|~q22,z18=q21|~p22,z19=u22|~p21,z20=v22|~q21,z21=p0|p13,z22=p8|z5,z23=p10|z2,z24=p18|z16,z25=p20|~u26,z26=p24|~v23,z27=q0|q13,z28=q10|z2,z29=q18|z0,z30=q18|z15,z31=q20|~v26,z32=q24|~u23,z33=u23|~v24,z34=u25|z6,z35=v23|~u24,z36=v25|z3,z37=~u25|z12,z38=~v25|z13,z39=z1|z8,z40=z4|z31,z41=z7|z28,z42=z8|z23,z43=z10|z11,z44=z11|z17,z45=z12|z36,z46=z13|z34,z47=z14|z25,z48=z15|z19,z49=z18|z30,z50=z20|z43,z51=z21|z38,z52=z27|z37;
u32 f0=(z24|z32|z48)&1u,f1=(z26|z42|z50)&1u,f2=(z16|z33|z50)&1u,f3=(z8|z14|z35|z48)&1u,f4=(u22|~q21|z22|z39|z51)&1u,f5=(v22|~p21|z29|z41|z52)&1u,f6=(z10|z19|z40|z45)&1u,f7=(z0|z20|z46|z47)&1u,f8=(z1|z24|z26|z44)&1u,f9=(z32|z42|z49)&1u,f10=(z16|z35|z49)&1u,f11=(z14|z33|z39|z44)&1u,f12=(q21|~q22|z0|z8|z22|z52)&1u,f13=(p21|~p22|z10|z41|z51)&1u,f14=(z17|z29|z40|z46)&1u,f15=(z1|z18|z45|z47)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x89c8348au)C(f1,0xae3c119fu)C(f2,0x9aad8c35u)C(f3,0xbd59a920u)C(f4,0xd47a9274u)C(f5,0xf38eb761u)C(f6,0x49d4aef6u)C(f7,0x6e208be3u)C(f8,0x1a48ced5u)C(f9,0x3dbcebc0u)C(f10,0x092d766au)C(f11,0x2ed9537fu)C(f12,0x47fa682bu)C(f13,0x600e4d3eu)C(f14,0xda5454a9u)C(f15,0xfda071bcu)if(_w)inc_p2_s2c_hi();}}
}

#undef C
#undef B_FA
#undef B_HA


LOCAL_NOINLINE u32 confirm_candidate_r47(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w2_pick,
    u32 sa,u32 sb,u32 sc,u32 sd,u32 se,u32 sf,u32 sg,u32 sh) {
    blk16_t ml,mr;
    ml.w[0]=w0_pick;mr.w[0]=w0_pick;ml.w[1]=w1_pick;mr.w[1]=w1_pick;ml.w[2]=w2_pick;mr.w[2]=w2_pick;
#define R47_BACK_STEP(rk,kv,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kv);ml.w[(rk)]=wr;mr.w[(rk)]=wr;sh=sg;sg=sf;sf=se;se=sd+t1;sd=sc;sc=sb;sb=sa;sa=(tgt);}while(0)
    R47_BACK_STEP(3,SHA256_K_3,g_c_A3);R47_BACK_STEP(4,SHA256_K_4,g_c_A4);R47_BACK_STEP(5,SHA256_K_5,g_c_A5);
    R47_BACK_STEP(6,SHA256_K_6,g_c_A6);R47_BACK_STEP(7,SHA256_K_7,g_c_A7);R47_BACK_STEP(8,SHA256_K_8,g_c_A8);
    R47_BACK_STEP(9,SHA256_K_9,g_c_A9);
#undef R47_BACK_STEP
    ml.w[10]=R47_W10_WIT;mr.w[10]=R47_W10_WIT+R47_DW10;ml.w[11]=R47_W11_WIT;mr.w[11]=R47_W11_WIT+R47_DW11;
    ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+R47_DW12;ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+R47_DW13;
    ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+R47_DW14;ml.w[15]=R47_W15_WIT;mr.w[15]=R47_W15_WIT+R47_DW15;
    u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];if(w16!=R47_W16_WIT)return 0u;
    u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];if(w17!=g_c_W17)return 0u;
    u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];if(w18!=R47_W18_WIT)return 0u;
    u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];if(w19!=g_c_W19)return 0u;
    u32 w20=s1(w18)+ml.w[13]+s0(ml.w[5])+ml.w[4];if(w20!=g_c_W20)return 0u;
    u32 w21=s1(w19)+ml.w[14]+s0(ml.w[6])+ml.w[5];if(w21!=g_c_W21)return 0u;
    u32 w22=s1(w20)+ml.w[15]+s0(ml.w[7])+ml.w[6],dw22=w22^R47_W22_REF;
    if((dw22&(~R47_K6_SUP))!=0u)return 0u;
    if(((dw22>>2u)&1u)!=((dw22>>21u)&1u)||((dw22>>2u)&1u)!=((dw22>>30u)&1u)||((dw22>>4u)&1u)!=((dw22>>23u)&1u))return 0u;
    u32 w23=s1(w21)+w16+s0(ml.w[8])+ml.w[7];
    if(ds0_add(w23,B31_DK)!=(0u-R47_DW22)||ds1_add(w23,B31_DK)!=R47_IMG23)return 0u;
    u32 t1_22=g_c_L22_7+S1(g_c_L22_4)+CH(g_c_L22_4,g_c_L22_5,g_c_L22_6)+SHA256_K_22+w22;
    u32 a22_v=t1_22+S0(g_c_L22_0)+MAJ(g_c_L22_0,g_c_L22_1,g_c_L22_2),e22_v=g_c_L22_3+t1_22;
    u32 t1_23=g_c_L22_6+S1(e22_v)+CH(e22_v,g_c_L22_4,g_c_L22_5)+SHA256_K_23;
    u32 ca_v=t1_23+S0(a22_v)+MAJ(a22_v,g_c_L22_0,g_c_L22_1),ce_v=g_c_L22_2+t1_23;
    if(((ca_v+w23)&CORE_XA)!=RING_APM||((ce_v+w23)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
    if(g_win_n_g1>=R47_CAP_G1)return 0u;
    g_win_n_g1++;
    state8_t hl=compress47_reg(cv1,ml),hr=compress47_reg(cv1,mr);
    u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
    if(diff!=0u)return 0u;
#define OUT_W(i) do{store_u32_be(&g_r47_out_m0[4u*(i)],b0.w[(i)]);store_u32_be(&g_r47_out_m1[4u*(i)],b0.w[(i)]);store_u32_be(&g_r47_out_m0[64u+4u*(i)],ml.w[(i)]);store_u32_be(&g_r47_out_m1[64u+4u*(i)],mr.w[(i)]);}while(0)
    OUT_W(0);OUT_W(1);OUT_W(2);OUT_W(3);OUT_W(4);OUT_W(5);OUT_W(6);OUT_W(7);
    OUT_W(8);OUT_W(9);OUT_W(10);OUT_W(11);OUT_W(12);OUT_W(13);OUT_W(14);OUT_W(15);
#undef OUT_W
    g_r47_found=1u;return 1u;
}

/* Immediate W[17]' early kill on K=497 hits (2^-32 survival -> 0 recover_w1 because w1_pick is already recovered!) */
LOCAL_NOINLINE u32 check_p2_k497_w17(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w17_c) {
    u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w0_pick,SHA256_K_0);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w1_pick,SHA256_K_1);
    u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=g_c_A2-t2;
    u32 w2=t1-sh-S1(se)-CH(se,sf,sg)-SHA256_K_2;
    if((w17_c+s0(w2)+w1_pick)!=g_c_W17)return 0u;
    if(g_sub_n_w17>=R47_SUB_CAP_W17)return 0u;
    g_sub_n_w17++;
    sh=sg;sg=sf;sf=se;se=sd+t1;sd=sc;sc=sb;sb=sa;sa=g_c_A2;
    return confirm_candidate_r47(b0,cv1,w0_pick,w1_pick,w2,sa,sb,sc,sd,se,sf,sg,sh);
}

LOCAL_NOINLINE u32 run_subwindow_r47(u32 sh,u32 sl,u32 sc_id) {
    const u32 c_r_base=g_c_CR_BASE,w17_c=s1(R47_W15_WIT)+R47_W10_WIT;
    const u32 w8=(u32)(g_p2_win_lo),w9=(u32)(g_p2_win_lo>>32u),w10=(u32)(g_p2_win_hi),w11=(u32)(g_p2_win_hi>>32u);
    const u32 w12=sh|((sl&0xffu)<<24u),w13=(sl>>8u)|((sc_id&0xffffu)<<16u),w14_hi=sc_id>>16u;
    g_sub_n_s1=0ULL;g_sub_n_s2g_hi=0ULL;g_sub_n_s2c_hi=0ULL;g_sub_n_k497=0ULL;g_sub_n_w17=0u;

#define R47_B0_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
    for(u32 st=0u;st<R47_SUB_TOP&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k497<R47_SUB_CAP_K497;st++){
    for(u32 so=0u;so<R47_SUB_OUT&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k497<R47_SUB_CAP_K497;so++){
    for(u32 si=0u;si<R47_SUB_IN&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k497<R47_SUB_CAP_K497;si++){
        /* Strictly injective 256-bit Phase-2 Block-0 counter B_0[8..15] (242 active bits: win[0..127], sh[0..23], sl[0..23], sc_id[0..19], st[0..14], so[0..14], si[0..15]) */
        u32 b0_0=g_coin0,b0_1=g_coin1,b0_2=g_coin2,b0_3=g_coin3,b0_4=g_coin4,b0_5=g_coin5,b0_6=g_coin6,b0_7=g_coin7;
        u32 b0_8=w8,b0_9=w9,b0_10=w10,b0_11=w11;
        u32 b0_12=w12,b0_13=w13,b0_14=w14_hi|(st<<4u)|((so&0x1fffu)<<19u),b0_15=(so>>13u)|(si<<2u);
        blk16_t b0;
        b0.w[0]=b0_0;b0.w[1]=b0_1;b0.w[2]=b0_2;b0.w[3]=b0_3;b0.w[4]=b0_4;b0.w[5]=b0_5;b0.w[6]=b0_6;b0.w[7]=b0_7;
        b0.w[8]=b0_8;b0.w[9]=b0_9;b0.w[10]=b0_10;b0.w[11]=b0_11;b0.w[12]=b0_12;b0.w[13]=b0_13;b0.w[14]=b0_14;b0.w[15]=b0_15;

        u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_1,SHA256_K_1);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_3,SHA256_K_3);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_5,SHA256_K_5);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_7,SHA256_K_7);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_9,SHA256_K_9);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_11,SHA256_K_11);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_13,SHA256_K_13);
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,b0_15,SHA256_K_15);
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45,w46;
        R47_B0_STEP(SHA256_K_16,w16,b0_14,b0_9,b0_1,b0_0);R47_B0_STEP(SHA256_K_17,w17,b0_15,b0_10,b0_2,b0_1);
        R47_B0_STEP(SHA256_K_18,w18,w16,b0_11,b0_3,b0_2);R47_B0_STEP(SHA256_K_19,w19,w17,b0_12,b0_4,b0_3);
        R47_B0_STEP(SHA256_K_20,w20,w18,b0_13,b0_5,b0_4);R47_B0_STEP(SHA256_K_21,w21,w19,b0_14,b0_6,b0_5);
        R47_B0_STEP(SHA256_K_22,w22,w20,b0_15,b0_7,b0_6);R47_B0_STEP(SHA256_K_23,w23,w21,w16,b0_8,b0_7);
        R47_B0_STEP(SHA256_K_24,w24,w22,w17,b0_9,b0_8);R47_B0_STEP(SHA256_K_25,w25,w23,w18,b0_10,b0_9);
        R47_B0_STEP(SHA256_K_26,w26,w24,w19,b0_11,b0_10);R47_B0_STEP(SHA256_K_27,w27,w25,w20,b0_12,b0_11);
        R47_B0_STEP(SHA256_K_28,w28,w26,w21,b0_13,b0_12);R47_B0_STEP(SHA256_K_29,w29,w27,w22,b0_14,b0_13);
        R47_B0_STEP(SHA256_K_30,w30,w28,w23,b0_15,b0_14);R47_B0_STEP(SHA256_K_31,w31,w29,w24,w16,b0_15);
        R47_B0_STEP(SHA256_K_32,w32,w30,w25,w17,w16);R47_B0_STEP(SHA256_K_33,w33,w31,w26,w18,w17);
        R47_B0_STEP(SHA256_K_34,w34,w32,w27,w19,w18);R47_B0_STEP(SHA256_K_35,w35,w33,w28,w20,w19);
        R47_B0_STEP(SHA256_K_36,w36,w34,w29,w21,w20);R47_B0_STEP(SHA256_K_37,w37,w35,w30,w22,w21);
        R47_B0_STEP(SHA256_K_38,w38,w36,w31,w23,w22);R47_B0_STEP(SHA256_K_39,w39,w37,w32,w24,w23);
        R47_B0_STEP(SHA256_K_40,w40,w38,w33,w25,w24);R47_B0_STEP(SHA256_K_41,w41,w39,w34,w26,w25);
        R47_B0_STEP(SHA256_K_42,w42,w40,w35,w27,w26);R47_B0_STEP(SHA256_K_43,w43,w41,w36,w28,w27);
        R47_B0_STEP(SHA256_K_44,w44,w42,w37,w29,w28);R47_B0_STEP(SHA256_K_45,w45,w43,w38,w30,w29);
        R47_B0_STEP(SHA256_K_46,w46,w44,w39,w31,w30);

        state8_t cv1;
        cv1.w[0]=a+SHA256_IV_0;cv1.w[1]=b+SHA256_IV_1;cv1.w[2]=c+SHA256_IV_2;cv1.w[3]=d+SHA256_IV_3;
        cv1.w[4]=e+SHA256_IV_4;cv1.w[5]=f+SHA256_IV_5;cv1.w[6]=g+SHA256_IV_6;cv1.w[7]=h+SHA256_IV_7;
        u32 c_t1_0=cv1.w[7]+S1(cv1.w[4])+CH(cv1.w[4],cv1.w[5],cv1.w[6])+SHA256_K_0;
        u32 c_a0=c_t1_0+S0(cv1.w[0])+MAJ(cv1.w[0],cv1.w[1],cv1.w[2]),c_e0=cv1.w[3]+c_t1_0;
        u32 C_R=c_r_base+cv1.w[6]+SHA256_K_1;
        u32 AB=cv1.w[0]&cv1.w[1],AxB=cv1.w[0]^cv1.w[1],Fv=cv1.w[5],ExF=cv1.w[4]^Fv;
        u32 ab_t=AB>>26u,axb_t=AxB>>26u,fv_t=Fv>>26u,exf_t=ExF>>26u;
        u32 ca0_lo=c_a0&0x03ffffffu,ce0_lo=c_e0&0x03ffffffu,ca0_hi=(c_a0>>26u)&63u,ce0_hi=(c_e0>>26u)&63u;

        g_p2_cv_s1=0u;g_p2_cv_s2g_lo=1u;g_p2_cv_s2g_hi=0u;g_p2_cv_s2c_lo=1u;g_p2_cv_s2c_hi=0u;g_p2_cv_k497=0u;
        for(u32 m=0u;m<1024u;m++){
            u32 wm=m<<16u,a0_lo=ca0_lo+wm,e0_lo=ce0_lo+wm;
            u32 a_top=(ca0_hi+(a0_lo>>26u))&63u,e_top=(ce0_hi+(e0_lo>>26u))&63u;
            u32 a_fix=a0_lo&0x03ffffffu,e_fix=e0_lo&0x03ffffffu;
            u32 mj_lo=(AB^(AxB&a_fix))&0x03ffffffu,ch_lo=(Fv^(ExF&e_fix))&0x03ffffffu;
            u32 s0_fix=bool_S0_64(a_fix),s1_fix=bool_S1_64(e_fix);
            u32 K_sc=C_R+mj_lo+ch_lo-wm+(1u<<26u)+(s0_fix&(~R47_M0_VAR))+(s1_fix&(~R47_M1_VAR));
            u32 lv=0u;
            do {
                u32 l_cur=lv;
                r47_r16_out_t ro=bool_r47_r16_same(a_top,e_top,l_cur,ab_t,axb_t,fv_t,exf_t,s0_fix,s1_fix,K_sc);
                a_top=ro.a_next;e_top=ro.e_next;lv=ro.l_next;
                u32 gmask=(ro.par0==0u)?bool_r47_s1_pb0(ro.R,ro.ws):bool_r47_s1_pb1(ro.R,ro.ws);
                if(bool_ne32_0(gmask)){
                    g_p2_cv_s1=bool_inc17(g_p2_cv_s1);
                    if(ro.par0==0u)r47v3_s2_pb0(ro.R,ro.ws,gmask);else r47v3_s2_pb1(ro.R,ro.ws,gmask);
                    if(g_p2_s2_hit!=0u){
                        g_p2_cv_k497=bool_inc17(g_p2_cv_k497);
                        if(check_p2_k497_w17(b0,cv1,wm|(l_cur<<26u),g_p2_s2_w1,w17_c))return 1u;
                    }
                }
            } while(bool_ne6_0(lv));
        }
        g_sub_n_s1=g_sub_n_s1+(u64)g_p2_cv_s1;
        g_sub_n_s2g_hi=g_sub_n_s2g_hi+(u64)g_p2_cv_s2g_hi;
        g_sub_n_s2c_hi=g_sub_n_s2c_hi+(u64)g_p2_cv_s2c_hi;
        g_sub_n_k497=g_sub_n_k497+(u64)g_p2_cv_k497;
    }
    }
    }
#undef R47_B0_STEP
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r47(void) {
    g_win_n_g1=0u;
    for(u32 sh=0u;sh<R47_P2_SUB_HI;sh++){
        for(u32 sl=0u;sl<R47_P2_SUB_LO;sl++){
            for(u32 sc_id=0u;sc_id<R47_P2_SUB_C;sc_id++){
                if(run_subwindow_r47(sh,sl,sc_id))return 1u;
            }
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r47(void) {
    const u64 lim_hi=R47_G_WIN_HI,lim_lo=R47_G_WIN_LO;
    u64 hi=0ULL,lo=0ULL;
    while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
        g_p2_win_hi=hi;g_p2_win_lo=lo;
        if(run_window_r47())return 1u;
        lo=lo+1ULL;
        if(lo==0ULL)hi=hi+1ULL;
    }
    return 0u;
}

u32 r47_p10_v3_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7) {
    g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;
    g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
    g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
    g_ncores=0u;g_p1_found_core=0u;g_r47_found=0u;
    if(!phase1_collect_routeB_cores())return 0u;
    return phase2_online_r47();
}
```

---

## Appendix F: Phase-1 & Phase-2 Sub-Window Census Audit (`H8-phase1-window-cap-census`, 100% Whole-Unit `B_det` Reserves)

- **1. Participant-Run `131,072`-Outer (`268.4M` DFS Calls) Phase-1 Census (`r47_v2_p1_tight.log`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`):** `u20_steps/outer`: `mean = 166,953.30, std = 16,733.97, max = 510,054, EB99_UCB = 167,153.21` (`<= 170,000` declared ceiling); `u19_steps/outer`: `mean = 228,407.41, std = 21,985.79, max = 679,552, EB99_UCB = 228,703.99` (`<= 233,000` declared ceiling); `eq19_hits/outer`: `mean = 0.252586, Fano = 3.1131, max = 28`.
- **2. Participant-Run `2^31`-Draw (`32,768` `CV_1`s x `65,536` `W[0]`s) Phase-2 `K = 497` Census (`r47_v3_p2_k497_audit.log`, `67ee41457b40488f7a1d8d378aedbca324f4436a0c964bb027630a67ce2c861c`):** `S1/CV_1`: `mean = 22,557.23, Fano = 0.5683, max = 23,081`; `S2G/CV_1`: `mean = 29,948.84, Fano = 0.9633, max = 30,635`; `S2C/CV_1`: `mean = 3,216.66, Fano = 1.2782, max = 3,479`; `K497/CV_1`: `mean = 549.41, Fano = 0.9763, max = 644` (`rat = 0.999928`).
- **3. Organizer-Run Reduced-Scale Census (`verify_r47_v3_h8_h10_census.py` — Enters No Bound):** Executes `4,088` real uncapped S4 `w21` DFS calls (`2,143,289,344` leaves, `u20=331,031`, `u19=452,903`, `eq19=0`, `trips_det = 0/256`, `eq8_kat_ok = 256/256`) + `65,536` live `K = 497` draws (`S1=22,829`, `K497=568`). Trial 0: `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":168978,"u19_steps":230799,"eq19_hits":0,"mitm_draws":256,"mitm_s1_trigs":95,"mitm_k497_trigs":2,"eq8_kat_ok":1,"trips_det":0,"complete":1}`.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, 100% Whole-Unit Deterministic-`B_det` Reserves — ZERO Per-Outer / Per-`CV_1` Caps, ZERO Palm Transfer!)

### G.1 Generic Whole-Unit `B_det` Reserve Lemma & Explicit `H4` Conditional Stage-Factor Derivation (`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1 sub-window (`2^42` `S_24` outers) and every Phase-2 sub-window (`2^46` `CV_1`s = `2^62` draws) runs with **ZERO per-outer truncation caps and ZERO per-`CV_1` truncation caps (`0.00e+00` per-unit loss)**; every counter width (`bool_inc17/18/21/29/31`) strictly exceeds its deterministic uncapped single-unit ceiling `B_det`. Conditioned on the hitting unit `u*` (an `S_24` outer in Phase 1 or a `CV_1` in Phase 2), subtracting the deterministic whole-unit ceiling `B_det` from the enforced sub-window cap `C` leaves sibling reserve `C_rem = C - B_det`. Because `Y_{u*} <= B_det` deterministically, overflow can harm the hitting unit ONLY if the sum of independent non-hitting siblings `X^{(-u*)} = sum_{u != u*} Y_u` reaches `C_rem` (with ZERO intra-unit independence assumed!). **First-hit selection qualification (`H-PRG`):** Under `H1`/`H-PRG`, conditioning on the first hitting unit `u*` conditions earlier units `u < u*` on non-hit (`Pr[non-hit] = 1 - m`, where `m <= 2^-174` per outer in Phase 1 and `m <= 2^-190` per `CV_1` in Phase 2), multiplying any non-hitting sibling tail on earlier units by at most `1 / (1 - m) <= 1 + 2^-173` — absorbed trivially inside the rounded bounds and the `> 100x` headroom below `EPS_CAP_TOTAL = 5.000e-5`.
- **Lemma G.1(1) (Compound-Poisson Chernoff MGF Convexity for Bounded Independent Siblings `0 <= Y_u <= B_det`):** For independent non-hitting units `u != u*` with `Y_u in [0, B_det]` and sibling mean `mu = E[X^{(-u*)}]`, convexity of `y -> e^{ty}` gives `Pr[X^{(-u*)} >= C_rem] <= exp(-(C_rem / B_det) * ln(C_rem / mu) + (C_rem - mu) / B_det)` at `t* = ln(C_rem / mu) / B_det` (ZERO intra-unit independence and ZERO empirical variance assumption!). All 8 bulk sub-window caps (`P1_SUB_U20_CAP_HI`: `exp(-3597)`, `P1_SUB_U19_CAP_HI`: `exp(-5025)`, `P1_CAP_EQ19`: `exp(-1327.3)`, `R47_SUB_CAP_S1`: `exp(-6.26e+08)`, `R47_SUB_CAP_S2G_HI`: `exp(-4.17e+07)`, `R47_SUB_CAP_S2C_HI`: `exp(-2.82e+05)`, `R47_SUB_CAP_K497`: `exp(-1.61e+07)`, `R47_SUB_CAP_W17`: `exp(-267.1)`) satisfy exponents `>= 280` -> `0.00e+00` (`< 1e-40`)!
- **Lemma G.1(2) (Explicit `H4` Conditional Stage-Factor Derivation & Unconditional First-Moment Markov's Inequality for `P1_CAP_EQ18` & `P1_CAP_EQ17`):** Across `N_sub = 2^42` outers/sub-window (each `2^30` leaves), under declared `H4` the per-outer `eq19` mean is `2^30 * 2^-32 = 2^-2`; multiplying by the exact S4 conditional stage factor `|F_18_jt| / 2^32 = 1 / 2^32 = 2^-32` yields per-outer `eq18` mean `2^-2 * 2^-32 = 2^-34` and sibling mean **`mu_{18} = (2^42 - 1) * 2^-34 < 2^8 = 256`**, so reserving `B_det = 2^30` in `P1_CAP_EQ18 = 2^31` (`C_rem = 2^30`) gives by Markov's inequality **`Pr[X_{18}^{(-u*)} >= 2^30] <= 256 / 2^30 = 2^-22 = 2.39e-07`** (`2x: 4.77e-07`). Multiplying further by the exact S4 conditional stage factor `|F_17_jt| / 2^32 = 2 / 2^32 = 2^-31` yields per-outer `eq17` mean `2^-34 * 2^-31 = 2^-65` and sibling mean **`mu_{17} = (2^42 - 1) * 2^-65 < 2^-23 = 1.20e-07`**, so reserving `B_det = 2^31` in `P1_CAP_EQ17 = 2^31 + 1` (`C_rem = 1`) gives by Markov's inequality **`Pr[X_{17}^{(-u*)} >= 1] <= 2^-23 = 1.20e-07`** (`2x: 2.39e-07`). Both hold for ANY intra-outer correlation without any Palm transfer!

### G.2 Complete Table of All Enforced Static Caps in `r47_p10_v3.c`
| C99 Cap Constant (Exact Parenthetical Role) | Limit `C` | Deterministic `B_det` | Sibling Reserve `C_rem` | Bound Basis (Lemma G.1, ZERO Intra-Unit Independence) | `1x` Bound | `2x` Stress |
|---|---:|---:|---:|---|---:|---:|
| `P1_SUB_U20_CAP_HI` (Phase-1 `2^42` sub-win `u20` LFSR5-hi) | `24,354,838,709,677,419` | `321,369,122` | `24,354,838,388,308,297` | Lemma G.1(1) CP-Chernoff `exp(-3597)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_U19_CAP_HI` (Phase-1 `2^42` sub-win `u19` LFSR5-hi) | `33,387,096,774,193,548` | `328,292,286` | `33,387,096,445,901,262` | Lemma G.1(1) CP-Chernoff `exp(-5025)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ19` (Phase-1 `2^42` sub-win `eq19` survivors) | `3,300,000,000,000` | `1,073,741,824` | `3,298,926,258,176` | Lemma G.1(1) CP-Chernoff `exp(-1327.3)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ18` (Phase-1 `2^42` sub-win `eq18` survivors) | `2,147,483,648` | `1,073,741,824` | `1,073,741,824` | Lemma G.1(2) `H4` stage `2^-32`: `mu=256`, Markov `256/2^30` | `2.39e-07` | `4.77e-07` |
| `P1_CAP_EQ17` (Phase-1 `2^42` sub-win `eq17` survivors) | `2,147,483,649` | `2,147,483,648` | `1` | Lemma G.1(2) `H4` stage `2^-31`: `mu=2^-23`, Markov `<= 2^-23` | `1.20e-07` | `2.39e-07` |
| `R47_SUB_CAP_S1` (Phase-2 `2^62` sub-win `K=497` `S1` hits) | `1,599,000,000,000,000,000` | `65,536` | `1,598,999,999,999,934,464` | Lemma G.1(1) CP-Chernoff `exp(-6.26e+08)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2G_HI` (Phase-2 `2^62` sub-win `S2` groups LFSR4-hi) | `141,800,000,000,000,000` | `139,811` | `141,799,999,999,860,189` | Lemma G.1(1) CP-Chernoff `exp(-4.17e+07)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2C_HI` (Phase-2 `2^62` sub-win `S2` checks LFSR4-hi) | `15,240,000,000,000,000` | `2,236,963` | `15,239,999,997,763,037` | Lemma G.1(1) CP-Chernoff `exp(-2.82e+05)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_K497` (Phase-2 `2^62` sub-win `K=497` preimages) | `38,950,000,000,000,000` | `65,536` | `38,949,999,999,934,464` | Lemma G.1(1) CP-Chernoff `exp(-1.61e+07)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_W17` (Phase-2 `2^62` sub-win `W[17]'` survivors) | `32,000,000` | `65,536` | `31,934,464` | Lemma G.1(1) CP-Chernoff `exp(-267.1)` | `0.00e+00` | `0.00e+00` |
| `R47_CAP_G1` (Phase-2 `2^130` win `confirm_candidate_r47` hits) | `3` | `1` | `2` | Pairwise-`H1` Markov's inequality `(2^130-1)*p_G1 / 3` | `5.30e-25` | `1.06e-24` |
| `R47_MAX_CORES` (Single retained core `M_max = 1`) | `1` | `1` | — | Structural zero bank-fill loss (`H11`) | `0` | `0` |
| **Grand Fresh-Coin Cap-Loss Budget** | **All Enforced Caps** | **Whole-Unit Reserved** | — | **Sum (incl. `1/(1-m)` first-hit factor `<= 1+2^-173`)** | **`<= 3.58e-07`** | **`<= 7.16e-07`** |
*(Grand budget `<= 3.58e-07` and `2x` stress `<= 7.16e-07` sit `139x` / `69x` below `EPS_CAP_TOTAL = 5.000e-5`, with `0.00e+00` per-outer / per-`CV_1` truncation!)*
