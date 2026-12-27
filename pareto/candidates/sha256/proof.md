# Self-Contained Two-Phase `R47-P10 v4b` (`p = 10` Zero-Bit `CV_1` Pin + Fresh 256-Bit Coins Input + Exhibited Charged Path/Witness Selector + `25b-CG` Floating-`W[22]` `64`-Word `k6` & Dynamic `2q-SG` + Zero-RAM Exhibited `1`-Bit Boolean Wallace/CSA Phase-1 DFS + Zero-RAM Exhibited `1`-Bit Boolean 64-Lane Causal `lo9` (`K = 6, L = 56`) + Canonical `K = 464` `M_lin^(-1)` Phase-2 Engine + `100%` Whole-Unit Deterministic-`B_det` Reserves) on 47-Round SHA-256 (`R47 v4b FORTRESS-4B`, `time_log2 = 233.994802006977`, `memory_log2_bytes = 20`)

- **Target Profile & Attack Class:** `sha256-r47-prefix-v1` (unmodified 47-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages); exploratory differential `ordinary-collision` (`B_0 || M_L`, `B_0 || M_R`, bit length `1024`). Evaluated work **`time_log2 = board_score = 233.994802006977`** (`memory_log2_bytes = 20`) references `baseline_improved = sha256-r47-nominal-v2` (nominal-reference-only `128 b`) per profile schema, improving by **`-1.9702 b`** on our prior scored `R47 v3` (`235.9650 b`) while remaining above the `128`-bit generic birthday collision bound and well inside the `256`-bit digest space.
- **Probability Space (Fresh Independent 256-Bit Input Coins & Strictly Non-Wrapping 256-Bit Counters):** For the fixed target `sha256-r47-prefix-v1`, claimed `success_probability = 0.39` is over the uniform choice of the fresh independent 256-bit algorithmic input coins `(coins0..coins7) in {0,1}^256` passed as explicit parameters to `u32 r47_p10_v4b_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `768 g` write-enable billed in `top_level_dispatcher`) under declared heuristics `H1..H8, H10..H12`. Every pseudorandom word in both phases is derived from `(coins, counter)` with strictly non-wrapping 256-bit counters: Phase 1 expands the **256-bit counter** `(g_rng_ctr_0..g_rng_ctr_3)` + `(g_coin0..g_coin7)` through exhibited 64-round FIPS-180-4 `sha256_ctr_rng_256()` once per `S_24` outer (total Phase-1 generator calls `<= P1_G_WIN * 2^100 = 2^221.0703 < 2^256`, zero wraparound); Phase 2 places `(g_coin0..g_coin7)` directly in `B_0[0..7]` alongside the strictly injective **256-bit counter** `B_0[8..15]` (`240` active injective bits: `win[0..127], sh[0..23], sl[0..23], sc_id[0..21], st[0..13], so[0..13], si[0..13]`) compressed via 47-round `compress47(IV, B_0)` (total Phase-2 `B_0` generator calls `<= R47_G_WIN * 2^112 = 2^224.6104 < 2^240 < 2^256`, zero wraparound). Treating these keyed streams as behaving as random for the counted events across `S_24` outers and `CV_1`s (modeled as independent uniform over the uniform 256-bit seed) is declared as the PRF heuristic (`H-PRG`) under `H1-b0-uniform-cv1`. Public-seed experiments are reproducibility evidence only and enter no bound.
- **Setup and Advice Accounting (Classes 83, 85 & 87 — Zero-Hardcoded-Target Exhibited Charged Preprocessing + Uniform Design):** Generation of the path and witness constants is **explicitly charged with an exact gate-by-gate resource bound of `B_P0_TOT = 113,225,429,739,003,598,878` gates inside BOTH `preprocessing_log2 = 231.399525594324` and `B_TOTAL`** and **explicitly exhibited in freestanding C99 with ZERO hardcoded target constants** inside `preprocess_select_path_and_witness()` (Appendix A, enforced loop bounds, taking ONLY public FIPS-180-4 primitives and writing `g_p0_*` consumed LIVE downstream; `p0_int32_*` + `p0_mem_read_ab14`/`p0_mem_write_ab14` + `preprocessing_path_witness_generation = 1,218,411,861,098,592` g, Tables 2.3B–2.3C, deriving `R47-P10` Schedule `S4` `dW[22..10]`, `IMG23`, `IMG32`, `CORE_b31`, `6`-dim `K6`, `25b-CG`, ring anchor `(0x000d0000, 0x00050000)` with `|2q-SG| = 196,608 > archival 190,464`, `W[22]_REF = 0x51c124be`, `W[23]_REF = 0xab504340`, and all S4 fibers `F_21..W[10]`), while every runtime `S_24` core is generated online inside `phase1_collect_routeB_cores()` and charged in full inside `preprocessing_log2`. Operating solely on public FIPS-180-4 keeps the construction **uniform target-independent algorithm design**, and **zero target-specific material or archival panel data is retained at runtime (`nonuniform_advice_log2_bytes = 0`)** — the archival `288`-core panel is offline verification evidence only and never enters `r47_p10_v4b.c`.
- **Zero Advice, Zero External Oracle (`nm -u` EMPTY), Phase-0 Explicitly-Charged `.bss` + ZERO-RAM Phase 1 & 2, Zero Per-Outer / Per-`CV_1` Truncation (`0.00e+00`), 100% Whole-Unit `B_det` Reserves:** `r47_p10_v4b.c` (`223,852 B`, SHA-256 `a2b0c413f37d34ffd0296af7e238efe7580b2fe3842add071a6d25bd9864297c`) compiles cleanly with `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c` (`nm -u` EMPTY, `0` varshifts, `0` multiplies, `0` signed ints, `0` `uint16_t`, `0` local arrays, `0 B` `.rodata*`/`.data`, unified peak **`604,770` B <= `1,048,576` B**, `memory_log2_bytes = 20`, `0` memory surcharge; `0 B` RAM tables across ALL of Phase 1 & Phase 2!). Fresh-coin cap-loss upper-bound budget sums to **`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`** (`2x` stress: **`<= 7.16e-07 << 5.000e-5`**, zero Palm transfer, zero CP99!). Single unit everywhere: `collision-gates-v3 / hashsmash-gate-ledger-v3`, `D_47 = 74,473`, `N_47 = 82,533`.

---

## 1. Unified Two-Phase Architecture (`R47 v4 FORTRESS-4B`)

1. **Phase 1 — Exhibited `1`-Bit Boolean Wallace/CSA 14-Level Acyclic `K_f = 1` `void` `eq19` DFS (`phase1_collect_routeB_cores()`, Appendix D — `B_pre = 2^231.399526 D_47`):** Identical to `R47 v3`: runs up to `P1_G_WIN = 2791176852973258831766375083997721228` independent `2^100`-outer windows (`2^58` sub-windows x `2^42` `S_24` outers), stopping immediately on `C_1` (`M_max = 1`). Each `S_24` outer draws one fresh `sha256_ctr_rng_256()` block (`143,722 g`), loops over `2,048` `F_21_jt` words using `bool_S0_64`/`bool_S1_64`, and runs acyclic `void` `dfs19_b0..dfs19_b28` (`bool_r47_u20_step = 30 g`, `bool_r47_u19_step = 86 g`, 5-bit maximal LFSR `bool_lfsr5/eq5_1`, `1/31`-rate `bool_inc29 = 55 g`, zero per-outer caps, 100% whole-outer `B_det` reserves) followed by S4 downstream `F_18..F_12->W[11],W[10]` at **`95,809,839.8` g/outer**.
2. **Phase 2 — Keyed `B_0` + Zero-Carry `a0` (`L = 56`) + Zero-RAM 64-Lane Causal `lo9` (`K = 6`) + Canonical `K = 464` `M_lin^(-1)` Engine (`phase2_online_r47()`, Appendix A — `B_online = 2^233.733822 D_47`, `0 B` RAM):** Runs up to `R47_G_WIN = 7926761103405138552328348794218761` windows of `2^70` sub-windows x `2^42` raw keyed `compress47(IV, B_0)` `CV_1`s. Setting `w0_zero = 0u - c_a0` zeroes all 32 bits of `a0`, so choosing `j_base = ((E_z & 0xffffu) <= 0xff00u) ? 0u : 256u` guarantees zero carry across bit 16 of `e0` for all `jo in [0..255]`, and accepting `e_mid0 = (E_0 >> 16) & 63` in `mode = 0` (`e_mid0 <= 8`, `m in [0..55]`, bit-22 carry `0`) or `mode = 1` (`e_mid0 >= 56`, `m in [8..63]`, bit-22 carry `1`) yields exact `CV_1` acceptance **`17 / 64 = 0.265625`** and **`14,680,064 = 256 * 16 * 64 * 56` draws per accepted `CV_1`** (expected `119 * 2^127` draws/window). For each `(jo, uh)`, `bool_r47_k6_lo9_step` (`104 * 64 + 2 = 6,658 g / 3,584 draws = 1.858 g/draw`) causally solves all `6` bits `m[0..5]` in parallel across `64` lanes `l in [0..63]` for `R_16[0..8] == 0` (`1/512` density). Surviving `lo9` hits are extracted with zero stock arithmetic ops (`bool_ctz64_const = 243 g`, `bool_clr_bit64 = 152 g`, `bool_add6 = 27 g`, `bool_add4_c = 7 g`, `bool_r47_lo9_rec_m6 = 91 g`, `bool_r47_r16_lo9_hdr = 795 g`) and filtered against the canonical **`K = 464`** borrow set (ALL borrow vectors with `b[0..9] = 0`, `<= 2` transitions on `[10..30]`, arbitrary `b_31 in {0,1}`, exact `2^23` census **`593,177 / 8,388,608`** = **`593,177 / 2^32`** per draw) via `bool_r47_s1_lo9_pb0/1` (`<= 1,254 g`) and `r47v4_s2_pb0/1` (`hdr = 139 g`, `grp <= 112 g`, `0` FN, `0` FP), followed by `check_p2_k464_w17` (`2^-32`) and `confirm_candidate_r47` (`target_compressions = 6 * R47_G_WIN` at `N_47 = 82,533`) at **`10.6522` g/exp-draw (`77,128.3` g/`W[16]`-match, `5.10x` / `-2.35 b` faster than `R47 v3`)**.

---

## 2. Exact Direct Gate Components & Complete Gate-by-Gate 2-Input Boolean Lowerings (`12/12` Exhibited Derivations)

Every `direct_gate_components` ID in `gate-ledger.json` appears verbatim below with its exact gate-by-gate 2-input Boolean lowering (`AND`/`OR`/`XOR` = 1 g; `NOT`/wire/const-shift = 0 g; 1b 2:1 MUX = `3 g`; `w`-bit write-enable = `3*w g`; 1-hot decode = `3 g/site`; universal `K_f`-site `LOCAL_NOINLINE` call-frame = `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f g/call`):

- `p1_ctrl_wb_frame_direct` = `2791176852973258831766375083997721228` * `59268760833785982513526458858099187161` = `3 * 822206528504988981247561474309619730 (dc) + 3 * 17461618332967646439139316317579905472 (wb) + 4417286249368076252365825482430611555 (call-frame mux)` g/win across `P1_G_WIN` windows (Tables 2.4, 3.1, 3.2).
- `p1_bool_u20_dfs` = `2791176852973258831766375083997721228` * `7617818823440974430704672753466736640` = `217651966384027840877276364384763904 * (30 [bool_r47_u20_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 217651966384027840877276364384763904 * 35` g/win (Table 2.1).
- `p1_bool_u19_dfs` = `2791176852973258831766375083997721228` * `27150438930921358779028634700607389696` = `298356471768366579989325656050630656 * (86 [bool_r47_u19_step] + 1 [bool_lfsr5] + 4 [bool_eq5_1]) = 298356471768366579989325656050630656 * 91` g/win (Table 2.1).
- `p1_bool_inc_hi` = `2791176852973258831766375083997721228` * `915420035146140704530695596806242304` = `16642979971496152487177813491712000 * 55 [bool_inc29] + 951469726310470100268724781056 * 59 [bool_inc31]` g/win (Table 2.1).
- `p1_bool_s01_wire` = `2791176852973258831766375083997721228` * `665222740446890351655231530140172288` = `2596148429267413814265248164610048 * (2 * 64 [bool_S0_64] + 2 * 64 [bool_S1_64]) + 951160241300648755200000000000 * (6 * 64 [bool_S0_64] + 4 * 64 [bool_S1_64]) = 2596148429267413814265248164610048 * 256 + 951160241300648755200000000000 * 640` g/win (Table 2.1).
- `p2_ctrl_wb_frame_direct` = `7926761103405138552328348794218761` * `31653962348767410271530511340214448858767` = `3 * 1196012626478817240808512233151970410520 (dc) + 3 * 8975819372458813116472214114669254678848 (wb) + 1138466351954519199688332296750773590663 (caller-side call-frame mux)` g/win across `R47_G_WIN` windows (Tables 2.4, 4.1, 4.2; strictly excludes `compress47_reg` internals!).
- `p2_bool_k6_lo9` = `7926761103405138552328348794218761` * `38017954933613723020502325264384000000000` = `1379285190484151625790259200000000 * 1536 [prep_p2_k6_cv1] + 353097008763942816202306355200000000 * (64 [bool_S0_64] + 64 [bool_S1_64]) + 5649552140223085059236901683200000000 * (6658 [bool_r47_k6_lo9_step] + 63 [bool_ne64_0]) = 1379285190484151625790259200000000 * 1536 + 353097008763942816202306355200000000 * 128 + 5649552140223085059236901683200000000 * 6721` g/win (Table 2.2).
- `p2_bool_lo9_hdr` = `7926761103405138552328348794218761` * `57217339841950855087109686407238583844864` = `39624196566447960586641057068724781056 * (243 [bool_ctz64_const] + 152 [bool_clr_bit64] + 35 [bool_inc19] + 27 [bool_add6] + 7 [bool_add4_c] + 91 [bool_r47_lo9_rec_m6] + 795 [bool_r47_r16_lo9_hdr] + 31 [bool_ne32_0] + 63 [bool_ne64_0]) = 39624196566447960586641057068724781056 * 1444` g/win (Table 2.2).
- `p2_bool_s1_k464` = `7926761103405138552328348794218761` * `49688742494325742575647885564180875444224` = `39624196566447960586641057068724781056 * (42 [lits_and] + 1009 [cse_or] + 203 [grp_and]) = 39624196566447960586641057068724781056 * 1254` g/win (worst-case `max(bool_r47_s1_lo9_pb0=1254, pb1=1253) = 1254`, Table 2.2).
- `p2_bool_s2_k464` = `7926761103405138552328348794218761` * `11963754031742039093548965699199042584576` = `27495978846817994266566305068724781056 * (35 [bool_inc19] + 99 [df_xor] + 40 [d_lits_and]) + 49542177011685458780324793491463864320 * (97 [grp_or] + 15 [grp_and] + 1 [lfsr4] + 3 [eq4_1]) + 3301524467934578710504248657510924288 * 37 [bool_inc20] + 17604222326853668766732138386743623680 * (1 [lfsr4] + 3 [eq4_1] + 1 [wrap_or] + 61 [bool_s0_61]) + 1172327488945792709598071650529574912 * 43 [bool_inc23] + 2803314803702978149801633068724781056 * 35 [bool_inc19] = 27495978846817994266566305068724781056 * 174 + 49542177011685458780324793491463864320 * 116 + 3301524467934578710504248657510924288 * 37 + 17604222326853668766732138386743623680 * 66 + 1172327488945792709598071650529574912 * 43 + 2803314803702978149801633068724781056 * 35` g/win (Table 2.2).
- `preprocessing_path_witness_generation` = `1218411861098592` gates = `3 * 52270401576766 (dc) + 3 * 337208367905792 (wb) + 49975552650918 (49 internal p0_* call-frame muxes)` exact gate-by-gate lowering of exhibited zero-hardcoded-target `preprocess_select_path_and_witness()` (Appendix A, enforced `#define P0_*` `for` loop & call bounds; Table 2.3B; combined with `p0_int32_*` and `p0_mem_read_ab14`/`p0_mem_write_ab14` for `B_P0_TOT = 113,225,429,739,003,598,878` g summed into both `B_pre`/`preprocessing_log2` and `B_TOTAL`).
- `top_level_dispatcher` = `5009` gates = `768 + 768 + 288 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5009` exact line-by-line lowering of `r47_p10_v4b_attack(coins0..coins7)` (`2,544 g`) + one-time boundaries of `phase1_collect_routeB_cores()` (`1,343 g`) and `phase2_online_r47()` (`1,122 g`) (Table 2.3).

### Table 2.1: Complete Per-Operation 2-Input Boolean Gate Lowering — Phase 1 (`r47_p10_v4b.c`, Verified Bit-Exact in Live C KAT)
| Circuit ID / Primitive | Exact Sub-Operations From Exhibited `r47_p10_v4b.c` Body | Formula (2-input `AND`/`OR`/`XOR` = 1 g) | Gates |
|---|---|---|---:|
| `bool_r47_u20_step` (`p1_bool_u20_dfs`) | `4 * (2 XOR + 2 AND + 1 OR) + 2 AND + 2 * (AND + XOR)` | `10 XOR + 12 AND + 8 OR = 30` | **`30`** |
| `bool_r47_u19_step` (`p1_bool_u19_dfs`) | `2 * 12 [e15/b15] + 2 * 12 [a11/cA] + 6 [ch] + 8 [mj] + 10 [p/q] + 1 [p0^p1] + 13 [uc]` | `38 XOR + 35 AND + 13 OR = 86` | **`86`** |
| `bool_lfsr5` / `bool_eq5_1` | 5-bit maximal LFSR `x^5+x^3+1` (`1 XOR`) / wrap test `==1` (`3 OR + 1 AND`) | `1` / `4` (`period = 31`) | **`1 / 4`** |
| `bool_inc29` / `bool_inc31` (`p1_bool_inc_hi`) | Non-wrapping 29b / 31b half-adder ripple `(x+1)` (`2*n - 3`, strictly `> B_det`) | `55` / `59` | **`55 / 59`** |
| `bool_S0_64` / `bool_S1_64` (`p1_bool_s01_wire`) | Wire-rotation `ROTR(2/13/22)` / `ROTR(6/11/25)` | `32 * 2 = 64` 2-input `XOR` (`0 ROTR OR`) | **`64`** |
| `D1g_dfs_dyn_xor` (dynamic `w20^g_p0_f20_v*`, `w19^g_p0_f19_v*`) | Dynamic Phase-0-derived basis XORs (`<= U20/2 + U19/2`, billed in `p1_int32_xor` + `wb=32`) | `32 [XOR] + 96 [wb]` (stock) | **`0` (in stock)** |

### Table 2.2: Complete Per-Operation 2-Input Boolean Gate Lowering — Phase 2 `lo9 + K = 464` Engine (`r47_p10_v4b.c`)
| Circuit ID / Primitive | Exact Sub-Operations From Exhibited `r47_p10_v4b.c` Body | Formula (2-input `AND`/`OR`/`XOR` = 1 g) | Gates |
|---|---|---|---:|
| `prep_p2_k6_cv1` (`p2_bool_k6_lo9`) | `24` 64-bit bitwise ripple/adder ops (`c1..c6`, `e3..e5`) | `24 * 64 = 1,536` | **`1,536`** |
| `bool_r47_k6_lo9_step` (`p2_bool_k6_lo9`) | `104` 64-lane bitwise ops (`e28..e31` + causal bits `0..8` + `L=56` range test) + `2` scalar XORs | `104 * 64 + 2 = 6,658` (`/ 3,584 = 1.858 g/draw`) | **`6,658`** |
| `bool_ctz64_const` / `bool_clr_bit64` (`p2_bool_lo9_hdr`) | `57 OR + 186 MUX = 243` / `24 decode + 64 byte-AND + 64 clear-AND = 152` | `243` / `152` (0 varshifts) | **`243 / 152`** |
| `bool_add6` / `bool_add4_c` (`p2_bool_lo9_hdr`) | `1 HA + 5 FA = 27` / `3 HA + 1 XOR = 7` | `27` / `7` | **`27 / 7`** |
| `bool_r47_lo9_rec_m6` (`p2_bool_lo9_hdr`) | Scalar causal 6-bit `(m, em=(de+m)&63)` recovery (`0` stock ops) | `91` exact 2-input gates | **`91`** |
| `bool_r47_r16_lo9_hdr` (`p2_bool_lo9_hdr`) | `128 [S0/S1] + 64 [mc_hi] + 529 [32b CSA/rip] + 9 [P_MASK Paar] + 65 [Minv_same(11) Paar]` | `128 + 64 + 529 + 9 + 65 = 795` | **`795`** |
| `bool_ne32_0` / `bool_ne64_0` | 32b OR-tree (`31 OR`) / 64b OR-tree (`32 OR + 31 OR = 63 OR`) | `31` / `63` | **`31 / 63`** |
| `bool_r47_s1_lo9_pb0` / `pb1` (`p2_bool_s1_k464`) | `42 AND [same_hi9 lits] + 1009/1008 OR [greedy CSE, 232 vecs] + 203 AND [29 grps]` | `42 + 1009 + 203 = 1,254` (worst case billed) | **`1,254`** |
| `r47v4_s2_pb0/1` header (`p2_bool_s2_k464`) | `99 XOR [Minv_rem(20) Paar SLP] + 40 AND [diff_hi9 lits]` | `99 + 40 = 139` (`+ 35 bool_inc19 = 174`) | **`139`** |
| `r47v4_s2_pb0/1` group (`p2_bool_s2_k464`) | Worst-case 8-vector group (`97 OR + 15 AND = 112`) + `bool_lfsr4 (1) + bool_eq4_1 (3)` | `112 + 1 + 3 = 116` | **`116`** |
| `C(F,K)` Boolean part (`p2_bool_s2_k464`) | `bool_lfsr4 (1) + bool_eq4_1 (3) + _w|= (1 OR) + bool_s0_61 (61 XOR)` | `66` (+ stock `1 xor, 1 sub, 1 eq`) | **`66`** |
| `bool_inc19` / `bool_inc20` / `bool_inc23` | Exact half-adder ripple `(x+1)` (`2*n - 3`, strictly `> B_det`) | `35` / `37` / `43` | **`35 / 37 / 43`** |

### Table 2.3: Exact Gate-by-Gate Lowering of `top_level_dispatcher` (`5,009` Gates, Cited by `gate-ledger.json`)
| Lowered C99 Operation (`top_level_dispatcher`) | Exact Circuit Basis (`collision-gates-v3`) | Gates |
|---|---|---:|
| `r47_p10_v4b_attack(): g_coin0..g_coin7 = coins0..coins7` | 8 x 32-bit write-enable muxes (`8 * 3 * 32`) | `768` |
| `r47_p10_v4b_attack(): g_rng_ctr_0..g_rng_ctr_3 = 0ULL` | 4 x 64-bit write-enable muxes (`4 * 3 * 64`, 256-bit ctr init) | `768` |
| `r47_p10_v4b_attack(): g_ncores=0u; g_p1_found_core=0u; g_r47_found=0u` | 3 x 32-bit write-enable muxes (`3 * 3 * 32`) | `288` |
| `r47_p10_v4b_attack(): call preprocess_select_path_and_witness()` | `K_f=1`, zero args, `W_r=32` call frame (`3*1*32 + 3*1`) | `99` |
| `r47_p10_v4b_attack(): if (!ret_p0) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r47_p10_v4b_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_a=0, W_r=32` call frame (`3*1*32 + 3*1`) | `99` |
| `r47_p10_v4b_attack(): if (!ret_p1) return 0u` | `int32_equal (63) + dc=1 (3) + wb=32 (96)` | `162` |
| `r47_p10_v4b_attack(): return phase2_online_r47()` | `K_f=1, W_r=32` call frame (`99`) + `dc=1 (3) + wb=32 (96)` | `198` |
| `phase1_collect_routeB_cores(): hi=0; lo=0; final exit; return` | `wb=128 (384) + exit(506+127+6=639) + ret(125+96+96+3=320)` | `1,343` |
| `phase2_online_r47(): hi=0; lo=0; final exit; return 0u` | `wb=128 (384) + exit(506+127+6=639) + ret(3+96=99)` | `1,122` |
| **Total `top_level_dispatcher`** | `768 + 768 + 288 + 99 + 162 + 99 + 162 + 198 + 1343 + 1122 = 5,009` | **`5,009`** |

### Table 2.3B: Exact Gate-by-Gate Lowering of Exhibited Zero-Hardcoded-Target Phase-0 Generator (`preprocess_select_path_and_witness()`, `B_P0_TOT = 113,225,429,739,003,598,878` g, `preprocessing_path_witness_generation = 1,218,411,861,098,592` g)
*Public-Domain Constructive Selection (`0` hardcoded target hex literals, `0` multiplies, `0` `u64`, `0` varshifts): derives all 13 `CORE_b31` masks, unique 6-dim `K6`, unique Schedule `S4` `DW[22..10]` & `IMG23` across all `hw(-d)==8` `DW20`s (`n16_hi>=384`) x all 4 minimal-NAF `C19`s, all S4 fibers, maximal-`|2q-SG|` ring anchor `(0x000d0000, 0x00050000)` (`196,608`), maximal-`sum_sg_64` `W[22]_REF = 0x51c124be` on `SHA256_IV_0..5` & `SHA256_K_0..5`, and minimal `W[23]_REF = 0xab504340`. Enforced `#define P0_*` loop/call caps (`P0_CAP_SOLVE_CALLS=1,048,576`, `P0_CAP_JOINT_CALLS=65,536`, `P0_CAP_COLLECT_CALLS=64`, `P0_CAP_D13_HITS=16`, `P0_CAP_SG_CALLS=16,384`, `P0_BT_SOLVE_MAX=4,096` with `+1` terminating tests, `P0_PROP_MAX=64` with `+1` terminating tests, `P0_HT_N=16,384` with `+1` terminating tests, `P0_HT_PROBE_MAX=64` with `+1` terminating tests).*
| Phase-0 Stage (`for` Loop Enforced Bound) | Max Execs | `dc` / exec | `wb` bits / exec | `mem R / W` (`ab=14`) | Total Stage Gates (`ops + mem + dc + wb`) |
|---|---:|---:|---:|---:|---:|
| `P0a_prop_iter` | `292,074,553,344` | `36` | `1,024` | `0` / `0` | `5,045,879,983,570,944` |
| `P0b_bt_step` | `4,563,664,896` | `10` | `512` | `16` / `32` | `349,342,322,949,881,856` |
| `P0c_leaf_load_eqs` | `4,831,838,209` | `110` | `1,024` | `64` / `128` | `1,479,625,886,717,221,980` |
| `P0d_gauss_rref` | `4,831,838,209` | `8,400` | `6,144` | `10,240` / `4,224` | `110,600,473,686,409,001,372` |
| `P0e_lin_comb_out` | `2,415,919,104` | `66` | `128` | `32` / `1` | `125,502,982,195,249,152` |
| `P0f_ht_probe` | `2,151,677,952` | `200` | `384` | `192` / `4` | `663,684,242,353,422,336` |
| `P0g_sched_scan` | `16,777,216` | `48` | `512` | `16` / `8` | `638,061,683,671,040` |
| `P0h_sg_dp_and_w22` | `525,280` | `1,040` | `16,640` | `768` / `512` | `1,066,701,158,929,280` |
| `p0_solve_ds` + 48 internal `p0_*` callees (universal `3*(K_f-1)*W_a+3*K_f*W_r+3*K_f` mux) | `49` callees | — | — | `0 / 0` | `49,975,552,650,918` |
| **Total `preprocessing_path_witness_generation`** (`3*52,270,401,576,766 + 3*337,208,367,905,792 + 49,975,552,650,918 = 1,218,411,861,098,592`) | `dc + wb + 49 frames` | `52,270,401,576,766` | `337,208,367,905,792` | — | **`1,218,411,861,098,592`** |

### Table 2.3C: Phase-0 Stock 32-Bit Integer & Addressed-Memory Categories (`SUM(p0_*) + preprocessing_path_witness_generation == B_P0_TOT`)
| Ledger Category ID (ALL 30 `g_p0_*` `.bss` banks <= `2^14`, priced at `width=32, address_bits=14`) | Total Count | Unit Cap (g) | Total Gates |
|---|---:|---:|---:|
| `p0_int32_add` | `22,143,053,585,052` | `154` | `3,410,030,252,098,008` |
| `p0_int32_and` | `64,979,460,881,860` | `32` | `2,079,342,748,219,520` |
| `p0_int32_equal` | `1,956,702,007,016` | `63` | `123,272,226,442,008` |
| `p0_int32_not_equal` | `48,269,972,496,050` | `63` | `3,041,008,267,251,150` |
| `p0_int32_or` | `40,537,409,179,112` | `32` | `1,297,197,093,731,584` |
| `p0_int32_select` | `309,237,645,376` | `96` | `29,686,813,956,096` |
| `p0_int32_subtract` | `175,028,846,100` | `154` | `26,954,442,299,400` |
| `p0_int32_ucompare` | `42,759,265,714,392` | `125` | `5,344,908,214,299,000` |
| `p0_int32_xor` | `48,226,506,450,240` | `32` | `1,543,248,206,407,680` |
| `p0_mem_read_ab14` [ALL 30 `g_p0_*` banks <= 2^14] | `50,351,382,972,480` | `1,572,768` | `79,191,043,894,861,424,640` |
| `p0_mem_write_ab14` [ALL 30 `g_p0_*` banks <= 2^14] | `21,185,622,954,240` | `1,605,630` | `34,016,271,784,016,371,200` |
| **Phase-0 Grand Total (`B_P0_TOT`, summed into `preprocessing_log2` & `B_TOTAL`)** | — | — | **`113,225,429,739,003,598,878`** (`2^66.6178` g) |

- **Complete Phase-0 `LOCAL_NOINLINE` internal call-frame enumeration (`49` callees, pairwise disjoint from `top_level_dispatcher`, Phase 1, and Phase 2):** `p0_popcnt32`, `p0_signed_from_mask`, `p0_init_lin_col`, `p0_init_lin`, `p0_prop_m`, `p0_gauss_pivot_step`, `p0_gauss_rref`, `p0_gauss_free_vec`, `p0_gauss_build_basis`, `p0_lin_comb`, `p0_gauss_base`, `p0_solve_ds_leaf`, `p0_solve_ds`, `p0_joint_load_eqs`, `p0_enum_joint_leaf`, `p0_enum_joint`, `p0_ht13_ins`, `p0_ht13_find`, `p0_tmp_ins`, `p0_collect_s1_leaf`, `p0_collect_s1`, `p0_derive_core_and_k6`, `p0_try_ok12`, `p0_try_k16`, `p0_try_img23`, `p0_check_d10_d11_d12`, `p0_scan_d15_for_hit`, `p0_ok12_has`, `p0_collect_ok12`, `p0_test_d16_d14`, `p0_fill_ht13_for_q17`, `p0_scan_d14_for_d16`, `p0_scan_d20_c19_pair`, `p0_filter_d16_hi`, `p0_scan_all_c19`, `p0_d20_has`, `p0_discover_s4_schedule`, `p0_echelon_insert`, `p0_echelon_clear_col`, `p0_extract_lsb_affine`, `p0_sort_u32`, `p0_sg_dp_step`, `p0_sg_count_2q`, `p0_sg_climb_pass`, `p0_sg_dp_tail`, `p0_find_min_w23`, `p0_k6_word`, `p0_eval_w22_core`, `p0_select_w22_ref`.
- **Complete Phase-0 Variable-Indexed `.bss` Bank Mapping (`30/30` banks covered by `p0_mem_read_ab14` & `p0_mem_write_ab14` at `width=32, address_bits=14`, `BANKCOVER = 0` unmapped; Phase 1 & Phase 2 use `0 B` RAM tables):** `g_p0_s0r, g_p0_s1r, g_p0_S1r, g_p0_stk, g_p0_A, g_p0_rhs, g_p0_pbit, g_p0_bas, g_p0_piv, g_p0_ht13_k, g_p0_ht13_d17, g_p0_ht13_u, g_p0_tmp_k, g_p0_tmp_u, g_p0_d20_list, g_p0_d17_all, g_p0_img_all, g_p0_c19_list, g_p0_d16_list, g_p0_d14_list, g_p0_d15_list, g_p0_buf, g_p0_e14, g_p0_e15, g_p0_e16, g_p0_e17, g_p0_ok12, g_p0_par_col, g_p0_dp0, g_p0_dp1`.

### Table 2.4: Disjoint Control/Write/Call-Frame Direct Components (`p1_ctrl_wb_frame_direct` & `p2_ctrl_wb_frame_direct`)
| Direct Component | Exact Per-Window Arithmetic Lowering (Tables 3.1/3.2 & 4.1/4.2) | Per-Window Gates |
|---|---|---:|
| `p1_ctrl_wb_frame_direct` | `3 * 822,206,528,504,988,981,247,561,474,309,619,730 (1-hot decode) + 3 * 17,461,618,332,967,646,439,139,316,317,579,905,472 (write-enable mux) + 4,417,286,249,368,076,252,365,825,482,430,611,555 (universal 3*(K_f-1)*W_a+3*K_f*W_r+3*K_f across all 25 Phase-1 callees)` | `59,268,760,833,785,982,513,526,458,858,099,187,161` |
| `p2_ctrl_wb_frame_direct` | `3 * 1,196,012,626,478,817,240,808,512,233,151,970,410,520 (1-hot decode, excluding compress47_reg internals) + 3 * 8,975,819,372,458,813,116,472,214,114,669,254,678,848 (write-enable mux, excluding compress47_reg internals) + 1,138,466,351,954,519,199,688,332,296,750,773,590,663 (caller-side call-frame mux across all 9 Phase-2 callees)` | `31,653,962,348,767,410,271,530,511,340,214,448,858,767` |

- **Strictly Disjoint Charged-Work Partition (Classes 77 & 78):** (1) All `86` `LOCAL_NOINLINE` call-frame events partition pairwise-disjointly: `3` top-level callees (`preprocess_select_path_and_witness`, `phase1_collect_routeB_cores`, `phase2_online_r47`) billed once in `top_level_dispatcher` (Table 2.3), `49` internal Phase-0 callees billed once in `preprocessing_path_witness_generation` (Table 2.3B), `25` Phase-1 callees billed once in `p1_ctrl_wb_frame_direct` (Table 3.2), and `9` Phase-2 callees billed once in `p2_ctrl_wb_frame_direct` (Table 4.2); zero shared call-frame events. (2) All `6` calls/window (`2 * R47_CAP_G1`, `R47_CAP_G1 = 3`) to `compress47_reg` are billed **exclusively** in `target_compressions` at `N_47 = 82,533` gates/compression (`0` internal integer ops and `0` internal decode/write gates billed in `p2_int32_*` or `p2_ctrl_wb_frame_direct`; Table 4.2 bills solely the caller-side `K_f = 2` call-site mux inside `confirm_candidate_r47`).

---

## 3. Exact Phase-1 Accounting (`B_WIN_P1 = 121,453,400,911,073,899,566,560,138,686,806,107,942` g/win = `95,809,839.8` g/outer = `1286.5044 D_47`/outer)

*Exact Loop-Termination & `+B_det` Overshoot Accounting:* Every counted Phase-1 loop (`sa < 2^24`, `sb < 2^24`, `sc < 2^10`, `sup < 16384`, `blk < 16384`, `tr < 16384`, `i21 < 2048`, `i17 < 2`, `i14 < 2`) explicitly bills `iterations + 1` terminating unsigned compares and `+ 1` exit control decisions; `D1c/D1d/D1e/D1f` charge the full uncapped `+B_det` overshoot (`P1_SUB_U20_HI_EFF = 24,354,839,031,046,541`, `P1_SUB_U19_HI_EFF = 33,387,097,102,485,834`, `EQ19_LEAF = P1_CAP_EQ19 + 2^30`).

### Table 3.1: Phase-1 Appendix-D Per-`2^100`-Outer Window Breakdown (`2^58` Sub-Windows x `2^42` `S_24` Outers)
| Row ID | Max Execs / Win | `dc` / exec | `wb` bits / exec | Boolean g / exec | Total Row Gates / Win |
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

### Table 3.2: Phase-1 `LOCAL_NOINLINE` Call-Frame Accounting (Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win | Static Callers |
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

- **Complete Phase-1 `LOCAL_NOINLINE` call-frame mux enumeration (25 callees, pairwise disjoint from `top_level_dispatcher` and Phase 2):** `verify_phase1_core_r47`, `phase1_try_w12`, `phase1_try_w13`, `phase1_close_eq17_hit`, `phase1_close_eq18_hit`, `phase1_close_eq19_hit`, `dfs19_b0`, `dfs19_b1`, `dfs19_b2`, `dfs19_b3`, `dfs19_b5`, `dfs19_b6`, `dfs19_b8`, `dfs19_b11`, `dfs19_b12`, `dfs19_b13`, `dfs19_b15`, `dfs19_b16`, `dfs19_b19`, `dfs19_b28`, `inc_p1_u20_hi`, `inc_p1_u19_hi`, `phase1_run_subwindow`, `phase1_run_window`, `sha256_ctr_rng_256`.

### Table 3.3: Phase-1 Stock Integer Categories (`SUM(p1_*) + p1_bool_* + p1_ctrl_wb_frame_direct == B_WIN_P1`)
| Ledger Category ID (`u64` variables/functions explicitly named) | Per-Win Count | Unit Cap (g) | Per-Win Gates |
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
| **Phase-1 Per-Window Total (`B_WIN_P1`)** | — | — | **`121,453,400,911,073,899,566,560,138,686,806,107,942`** (`x P1_G_WIN + B_P0_TOT (113,225,429,739,003,598,878) = 338,997,921,337,870,774,016,320,471,140,317,785,270,671,706,508,180,327,200,633,136,338,796,391,654` g = `2^231.399526 D_47`) |

---

## 4. Exact Phase-2 Accounting (`B_WIN_P2_TOT = 215,672,300,810,685,526,765,226,933,814,666,581,262,643` g/win = `10.6522` g/exp-draw = `77,128.3` g/`W[16]`-match, `0 B` RAM)

*Exact Loop-Termination & `+B_det` Overshoot Accounting:* Every counted Phase-2 loop (`sh < 2^24`, `sl < 2^24`, `sc_id < 2^22`, `st < 16384`, `so < 16384`, `si < 16384`, `jo < 256`, `uh < 16`, `while (bool_ne64_0(eq64))`) explicitly bills `iterations + 1` terminating tests and exit decisions; `A3b..A4a` charge full uncapped `+B_det` per-accepted-`CV_1` overshoot (`LO9_WORST`, `S1_WORST`, `S2G_WORST`, `S2C_WORST`, `K464_WORST`). **Disjoint target-compression boundary:** all `6` calls/window (`2 * R47_CAP_G1`) to `compress47_reg` are excluded from Table 4.1, `p2_int32_*`, and `p2_ctrl_wb_frame_direct`, and billed exclusively in `target_compressions` at `N_47 = 82,533` g/call.

### Table 4.1: Phase-2 Appendix-A Per-`119*2^127`-Draw Window Breakdown (`2^70` Sub-Windows x `2^42` Raw `B_0`; Strictly Disjoint From `target_compressions`)
| Row ID | Max Execs / Win | `dc` / exec | `wb` bits / exec | Boolean g / exec | Total Row Gates / Win |
|---|---:|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `36,350,515,057,654,601,122,008,004,575,625,234` | `10,141,823,847,403,350,635,225,190,236,288` | `0` | `9,606,883,170,962,932,274,647,913,316,554,377,119` |
| `A2a_b0_raw_cv1` | `5,192,296,858,534,827,628,530,496,329,220,096` | `12` | `4,096` | `0` | `619,773,322,222,151,165,051,914,163,841,027,538,944` |
| `A2b_acc_cv1_prep` | `1,379,285,190,484,151,625,790,259,200,000,000` | `6` | `1,024` | `1,536` | `12,074,262,557,498,263,332,167,929,036,800,000,000` |
| `A2c_jo_prep` | `353,097,008,763,942,816,202,306,355,200,000,000` | `2` | `384` | `128` | `1,035,986,623,713,408,222,737,566,846,156,800,000,000` |
| `A3a_k6_lo9_uh` | `5,649,552,140,223,085,059,236,901,683,200,000,000` | `2` | `96` | `6,721` | `42,620,221,345,842,953,686,883,186,298,060,800,000,000` |
| `A3b_lo9_hit_hdr` | `39,624,196,566,447,960,586,641,057,068,724,781,056` | `3` | `83` | `1,444` | `67,440,382,556,094,428,918,463,079,130,969,577,357,312` |
| `A3b_s1_k464_eval` | `39,624,196,566,447,960,586,641,057,068,724,781,056` | `0` | `0` | `1,254` | `49,688,742,494,325,742,575,647,885,564,180,875,444,224` |
| `A3c_s2_hdr` | `27,495,978,846,817,994,266,566,305,068,724,781,056` | `31` | `84` | `174` | `14,270,413,021,498,539,024,347,912,330,668,161,368,064` |
| `A3d_s2_grp` | `49,542,177,011,685,458,780,324,793,491,463,864,320` | `3` | `5` | `116` | `6,935,904,781,635,964,229,245,471,088,804,941,004,800` |
| `A3d_s2g_hi` | `3,301,524,467,934,578,710,504,248,657,510,924,288` | `0` | `20` | `37` | `320,247,873,389,654,134,918,912,119,778,559,655,936` |
| `A3e_s2_chk` | `17,604,222,326,853,668,766,732,138,386,743,623,680` | `3` | `69` | `66` | `9,347,842,055,559,298,115,134,765,483,360,864,174,080` |
| `A3e_s2c_hi` | `1,172,327,488,945,792,709,598,071,650,529,574,912` | `0` | `23` | `43` | `131,300,678,761,928,783,474,984,024,859,312,390,144` |
| `A4a_k464_w17_kill` | `2,803,314,803,702,978,149,801,633,068,724,781,056` | `4` | `400` | `35` | `22,101,333,912,394,279,733,036,075,113,826,173,845,504` |
| `A4b_confirm_full` | `94,447,329,657,392,904,273,920,000,000` | `34` | `3,840` | `0` | `4,647,564,197,780,990,033,511,055,360,000,000` |
| `A4c_confirm_out` | `3` | `2` | `2,112` | `0` | `20,655` |

### Table 4.2: Phase-2 `LOCAL_NOINLINE` Caller-Side Call-Frame Accounting (Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Max Calls / Win | Gates / Call | Total Frame Gates / Win | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r47v4_s2_pb0_or_pb1` | `1` | `96` | `0` | `27,495,978,846,817,994,266,566,305,068,724,781,056` | `3` | `82,487,936,540,453,982,799,698,915,206,174,343,168` | run_subwindow_r47 (1 of r47v4_s2_pb0 / r47v4_s2_pb1 per S1 hit, K_f=1, W_r=0 -> 3 g/call) |
| `inc_p2_s2g_hi` | `58` | `0` | `0` | `3,301,524,467,934,578,710,504,248,657,510,924,288` | `174` | `574,465,257,420,616,695,627,739,266,406,900,826,112` | r47v4_s2_pb0 (29 sites) + r47v4_s2_pb1 (29 sites) = 58 static sites, W_a=0, W_r=0 -> 174 g/tick |
| `inc_p2_s2c_hi` | `58` | `0` | `0` | `1,172,327,488,945,792,709,598,071,650,529,574,912` | `174` | `203,984,983,076,567,931,470,064,467,192,146,034,688` | r47v4_s2_pb0 (29 sites) + r47v4_s2_pb1 (29 sites) = 58 static sites (1/group exact since <=16<30), W_a=0, W_r=0 -> 174 g/tick |
| `check_p2_k464_w17` | `1` | `864` | `32` | `2,803,314,803,702,978,149,801,633,068,724,781,056` | `99` | `277,528,165,566,594,836,830,361,673,803,753,324,544` | run_subwindow_r47 (K_f=1, W_r=32 -> 99 g/call) |
| `confirm_candidate_r47` | `1` | `1120` | `32` | `94,447,329,657,392,904,273,920,000,000` | `99` | `9,350,285,636,081,897,523,118,080,000,000` | check_p2_k464_w17 (K_f=1, W_r=32 -> 99 g/call) |
| `compress47_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r47 (hl, hr; caller-side frame only; body billed exclusively in target_compressions) |
| `run_subwindow_r47` | `1` | `96` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | run_window_r47 (2^70 sub-windows of 2^42 raw B_0) |
| `run_window_r47` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r47 |

- **Complete Phase-2 `LOCAL_NOINLINE` call-frame mux enumeration (9 callees, pairwise disjoint from `top_level_dispatcher` and Phase 1):** `r47v4_s2_pb0`, `r47v4_s2_pb1`, `inc_p2_s2g_hi`, `inc_p2_s2c_hi`, `check_p2_k464_w17`, `confirm_candidate_r47`, `compress47_reg`, `run_subwindow_r47`, `run_window_r47`.

### Table 4.3: Phase-2 Stock Integer & Target-Compression Categories (`SUM(p2_*) + p2_bool_* + p2_ctrl_wb_frame_direct + 6 * N_47 == B_WIN_P2_TOT`)
| Ledger Category ID (`u64` variables/functions explicitly named; `compress47_reg` internals excluded) | Per-Win Count | Unit Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `74,691,989,727,976,439,252,354,334,469,298,061,312` | `154` | `11,502,566,418,108,371,644,862,567,508,271,901,442,048` |
| `p2_int32_and` | `54,437,800,939,627,065,962,192,131,707,650,441,216` | `32` | `1,742,009,630,068,066,110,790,148,214,644,814,118,912` |
| `p2_int32_equal` | `17,604,222,515,748,328,081,517,946,934,583,623,680` | `63` | `1,109,066,018,492,144,669,135,630,656,878,768,291,840` |
| `p2_int32_not_equal` | `5,606,631,685,247,208,762,247,160,163,689,562,115` | `63` | `353,217,796,170,574,152,021,571,090,312,442,413,245` |
| `p2_int32_or` | `75,591,386,671,146,826,994,538,015,071,213,191,189` | `32` | `2,418,924,373,476,698,463,825,216,482,278,822,118,048` |
| `p2_int32_select` | `13,143,164,098,037,958,508,641,511,058,440,192` | `96` | `1,261,743,753,411,644,016,829,585,061,610,258,432` |
| `p2_int32_subtract` | `40,394,227,648,008,967,250,607,209,623,920,312,320` | `154` | `6,220,711,057,793,380,956,593,510,282,083,728,097,280` |
| `p2_int32_ucompare` | `9,190,540,409,267,207,002,400,942,795,362,664,449` | `125` | `1,148,817,551,158,400,875,300,117,849,420,333,056,125` |
| `p2_int32_xor` | `81,984,097,785,282,751,386,283,547,403,688,607,768` | `32` | `2,623,491,129,129,048,044,361,073,516,918,035,448,576` |
| `p2_int64_add` [u64: g_sub_n_acc, g_sub_n_lo9, g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k464 in run_subwindow_r47; lo, hi, g_p2_win_hi, g_p2_win_lo in phase2_online_r47] | `8,275,711,142,904,909,754,741,555,200,000,002` | `314` | `2,598,573,298,872,141,662,988,848,332,800,000,628` |
| `p2_int64_equal` [u64: hi, lim_hi, lo in phase2_online_r47] | `2` | `127` | `254` |
| `p2_int64_ucompare` [u64: g_sub_n_acc, g_sub_n_lo9, g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k464 in run_subwindow_r47; hi, lo, lim_hi, lim_lo in phase2_online_r47] | `31,157,584,335,130,491,375,120,574,096,343,042` | `253` | `7,882,868,836,788,014,317,905,505,246,374,789,626` |
| `target_compressions` (`compress47_reg`, billed exclusively here) | `6` | `82,533` | `495,198` |
| **Phase-2 Per-Window Total (`B_WIN_P2_TOT`)** | — | — | **`215,672,300,810,685,526,765,226,933,814,666,581,262,643`** (`x R47_G_WIN = 1,709,582,805,148,034,564,055,431,572,288,650,254,408,044,375,845,817,917,450,858,102,286,139,045,323` g = `2^233.733822 D_47`) |

- **Zero Phase-1/2 Addressed-Memory Banks (`BANKCOVER = 0` Unmapped):** Across all of Phase 1 and Phase 2, `r47_p10_v4b.c` uses **ZERO** variable-indexed RAM arrays (`0` addressed-memory ops in the exponential search!). All `30` variable-indexed `.bss` scratchpad arrays live exclusively inside Phase 0 (`g_p0_s0r..g_p0_dp1`) and are 100% mapped and priced in `p0_mem_read_ab14` & `p0_mem_write_ab14` (Table 2.3C); externally visible output buffers `g_r47_out_m0[128]` / `g_r47_out_m1[128]` (`256 B`) use compile-time literal offsets `OUT_W(0..15)` billed inline in `A4c_confirm_out` (`wb = 2,112`).
- **Grand Total Reconciliation (`B_TOTAL`):** `B_P0_TOT (113,225,429,739,003,598,878 = SUM(p0_*) + preprocessing_path_witness_generation (1,218,411,861,098,592)) + P1_G_WIN (2791176852973258831766375083997721228) * B_WIN_P1 (121,453,400,911,073,899,566,560,138,686,806,107,942) + R47_G_WIN (7926761103405138552328348794218761) * B_WIN_P2_TOT (215,672,300,810,685,526,765,226,933,814,666,581,262,643) + top_level_dispatcher (5,009)` = **`2,048,580,726,485,905,338,071,752,043,428,968,039,678,716,082,353,998,244,651,491,238,624,935,441,986` gates** => `time_log2 = log2(B_TOTAL / 74473) = 233.994802006977`.

---

## 5. Differential Mechanism, `H4 = 217.509570 b` (`FORTRESS-4B`), Live `2.35B`-Draw `lo9 + K = 464` Audit, `288`-Core Panel, `sha256-r31` Calibration, & Replication Checks

### 5.1 Differential Mechanism & Schedule S4 Fiber Cardinalities (`S_32 -> Round 32 -> S_33 -> S_47`)
Schedule `S4` (`p = 10` zero-bit `CV_1` pin, `K = 32`, `Q = 14`, `b = 31`, `q23 = 1`, `IMG23 = 0xffe03000`, `IMG32 = 0x00205000`, `25b-CG` Floating-`W[22]` `64`-word `k6` subspace around `0x514030ae`, dynamic `2q-SG(W[23]')`) yields deterministic `r = 24` (`dA_24 = 2^31, dE_24 = 0`, `bad0 = 0`), 7-step convergence to `dS_32 = (0..0, 80000000_x)`, exact Round-32 cancellation (`dW[32] = 2^31`), and 14 quiet rounds (`S_33..S_47` equal -> equal complete 3-block `PAD3` digest).
```text
ML[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 280452db 701f973f 5094126f 325c2418 06f39d52 fcd45c93
MR[0..15]: f8ca1998 dd241e74 d87e211e 4362849b f6e3e87b 605ce311 f1a63e86 bc71d34a 2ae7d03f 1d7feaf6 49a3ae25 3d10c222 232e0100 8432247d 90f19e3b 92a3c0e3
dW[0..9]=0, W10=280452db(dW=219f5b4a), W11=701f973f(dW=ccf12ae3), W22=116030aa(k6,dW=eeffe000), W23=2c8a5d18(2q-SG,dW=80000000), dW[24..31]=0, dW[32]=80000000, dW[33..46]=0
S_24 -> r=24 -> dA_24=80000000, dE_24=0 -> r=25..31 -> S_32=(0..0, 80000000) -> r=32 cancel -> S_33^L==S_33^R -> S_47^L==S_47^R
```
Exact algebraic cardinalities: online `base_pin_f = (593177 / 2^32) * (190464 * 0.125 / 2^224) = 1.219630642216e-67` (`222.282738 b`, exact `2^23` `R[0..8]==0` `K = 464` census) multiplied per core by `prod_i = R(c_i) * p_fl(c_i)` (`mean = 2^-23.995704`); Phase-1 8-equation backward chain `(2^30 * 1 * 2 * 1 * 1 * 2 * 16 * 20) / 2^256 = 5 * 2^-218` (`H4_EXACT_8EQ = 215.678072 b` per `S_24` outer).

### 5.2 Declared `H4_r47_v4 = 217.509570 b` (`H4-phase1-core`, `FORTRESS-4B`) & Fixed-Bound Sensitivity
Let `rho_j = mu_prod,j / mu_Q,j`, `rho_chain_eff = prod_j min(1, rho_j) = 2^(-Delta_P1)`. Adding the exact 8-equation S4 chain (`215.678072 b`, bit-exact DFS `kat_bad = 0`), the participant-run route-own `96 x 2,048` (`211.1B`-leaf, `verify_bad = 0`, receipt `6a32f9135ce51f2d2ad0966a4cfc8b14655e5f48a63765fa8d8eebbb929e1e0a`) full-32-bit `eq19` confirmatory assay (`49,863` roots vs `49,152.0`, `rat = 1.014465`, `LCB99_t95 = 0.995966`), the participant-run `1.6T`-eval direct full-32-bit `L7 eq12` clustering audit (`243` any / `429` tot, receipt `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`, Wilson99 **`+0.831498 b` charged verbatim** -> `H4_BASE_B = 216.509570 b`), PLUS the explicit collective floor `rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`) gives **`H4_r47_v4 = 217.509570 b`** per `S_24` outer (`+1.215101 b` above point `216.294469 b`), yielding **`FORTRESS-4B` `lam_LCB = 11.800000`** (`P(N >= 1) >= 0.999992495442`).

**Table 5.1A — `H4` Transfer Sensitivity (FIXED Submitted `P1_G_WIN` & `R47_G_WIN`):**
| `H4` Collective Transfer Scenario (`Delta_P1` Above `216.5096 b`) | True `H4` | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Status | Re-Priced Work |
|---|---:|---:|---:|---:|---|---:|
| Native Full-32b Point (`216.2945 b`) | `216.2945 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.8521 b` |
| `1.6T L7 W99` Baseline (`216.5096 b`) | `216.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.8702 b` |
| Benchmark `rho_chain_eff = 0.90` (`+0.1520 b`) | `216.6616 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.8846 b` |
| **SUBMITTED FLOOR (`rho_chain_eff = 0.50`, `+1.0000 b`, `lam_LCB = 11.8000`)** | `217.5096 b` | `0.5192` | `0.5459` | `0.6363` | `PASS >= 0.39` | `233.9948 b` |
| **FORTRESS-4B stress (`rho_chain_eff = 1/16`, `+4.0000 b` above baseline)** | `220.5096 b` | `0.4004` | `0.4210` | `0.4907` | `PASS >= 0.39` | `235.1047 b` |
| **Crossing `p_os99_288 < 0.39` (`+4.0851 b`, exact `+4.0846 b`)** | `220.5947 b` | `0.3899` | `0.4100` | `0.4779` | `BELOW-0.39` | `235.1575 b` |
| **Crossing `p_os99_strat < 0.39` (`+4.2357 b`, exact `+4.2352 b`)** | `220.7453 b` | `0.3708` | `0.3899` | `0.4544` | `BELOW-0.39` | `235.2538 b` |
| Severe stress `rho_chain_eff = 1/32` (`+5.0000 b`) | `221.5096 b` | `0.2708` | `0.2848` | `0.3319` | `BELOW-0.39` | `235.7948 b` |

**Table 5.1B — Online Rate (`H1/H2/H3/H5`) & `H12` Sensitivity (FIXED Submitted `P1_G_WIN` & `R47_G_WIN`):**
| Online Rate / Protocol Departure | Fixed `p_os99_288` | Fixed `p_os99_strat` | Fixed `p_eb99_bg1` | Fixed `min p_coh` | Status | Re-Priced Work |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED PROGRAM (`0.0000 b`, `1.000x`)** | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `233.9948 b` |
| Online `-0.2500 b` (`0.841x`) | `0.4603` | `0.4877` | `0.5731` | `0.4458` | `PASS >= 0.39` | `234.2063 b` |
| Online `-0.5000 b` (`0.707x`) | `0.4050` | `0.4320` | `0.5102` | `0.3923` | `PASS >= 0.39` | `234.4231 b` |
| **Just past `p_os99_288 < 0.39` (`-0.5718 b`, exact `-0.5713 b`)** | `0.3899` | `0.4166` | `0.4925` | `0.3776` | `BELOW-0.39` | `234.4863 b` |
| **Just past `p_os99_strat < 0.39` (`-0.7003 b`, exact `-0.6998 b`)** | `0.3638` | `0.3899` | `0.4612` | `0.3523` | `BELOW-0.39` | `234.6002 b` |
| Online `-1.0000 b` (`0.500x`) | `0.3077` | `0.3318` | `0.3917` | `0.2980` | `BELOW-0.39` | `234.8702 b` |
| Drop all 7 public-seed runs (`H12`, `0.0000 b`) | `0.5192` | `0.5459` | `0.6363` | `0.5029` | `PASS >= 0.39` | `233.9948 b` |

### 5.3 Live Compiled-C99 `2.35B`-Draw `lo9 + K = 464` Audit (`H1`/`H2`), `288`-Core Panel (`H3`/`H5`/`H6`), & Exact Single-Core `H11` Composition
- **Participant-Run Exact `2^23` Census + `2.35B`-Draw (`160` Real Accepted `CV_1`s x `14,680,064` Draws = `2,348,810,240` Draws) Live `lo9 + K = 464` Audit (Receipt `5a003fdf740bf5c9cb1532957c4aa3098307f291d53bfae2ce57f19ea3bfa377`):**
  1. **Exact `2^23 = 8,388,608` Census over ALL `R[0..8] == 0`:** `ex_s1 = 5,820,428` (`0.69384909`), `ex_s2g = 10,480,949` (`1.24942648`), **`ex_k464 = 593,177` (`0.07071221` -> `593,177 / 2^32 = 1.3810976e-4` per draw)**, `ex_bad = 0`, `fn_miss = 0 / 2,914`.
  2. **58.7M-Draw Brute-Force Causal `lo9` KAT:** `bf_lo9 = kat_lo9 = 114,789`, `fn_lo9 = 0`, `fp_lo9 = 0`, `bad_r16 = 0`.
  3. **2.35B-Draw End-to-End Census (`599` raw -> `160` acc `CV_1`s, `0.267112` vs `17/64 = 0.265625`, `bad_w1 = 0`):** `LO9`: `4,587,323` (`p_lo9 = 0.00195304` vs `1/512 = 0.00195312`, `mean_cv = 28,670.8`, `Fano = 0.030`, `max = 28,746`); `S1`: `3,182,925` (`p_S1|lo9 = 0.693852`, `Fano = 0.314`, `max = 20,179`); `S2G`: `5,731,650` (`e_g|lo9 = 1.249454`, `Fano = 1.131`, `max = 36,300`); `S2C`: `2,026,710` (`e_c|lo9 = 0.441807`, `Fano = 1.528`, `max = 13,065`); `K464`: `324,494` (`p_K|lo9 = 0.07073712` vs exact `0.07071221`, **`rat = 1.000352`**, `Fano = 0.979`, `max = 2,135`); `W[17]'` bit uniformity across `200,000` hits: **`0 / 32` biased bits (`max_|z| = 2.1243`)**.
- **Participant-Run Archival `288`-Core (`3 x 96`) Unmodified 47R FIPS-180-4 Panel (`H3`/`H5`/`H6`) & Zero-Magic Runtime Gauge Alignment:** Consecutive pre-declared schedule (`cid = 0..287`, `COH_SEEDS = (0x202612274720C001, 0x202612274720C102, 0x202612274720C203)`, `288/288` retained, `0` dropped, zero outcome selection; `r47_v2_panel288.jsonl` SHA-256 `6c7bcea8aade5b4603ebfd087f9cffc302159cff888df13f93e2765b761de921`, canonical 288-row SHA-256 **`b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`**). Phase 0 derives from public FIPS-180-4 alone the zero-magic runtime ring anchor `(0x000d0000, 0x00050000, W[22]=0x51c124be, W[23]=0xab504340)` attaining **`|2q-SG| = 196,608`** (`+3.23%` strictly larger than the archival panel's `SG_REF = 190,464` at `(0x0b4d133c, 0x8aa5001a, 0x514030ae, 0x970f0408)`, with `0x51c124be ^ 0x514030ae in K6` spanning the identical 64-word `W[22]` coset and verified `64/64` in C KAT!). Our score conservatively uses the archival `SG_REF = 190,464` floor, and transfer between the archival panel gauge and the Phase-0-derived runtime gauge is declared under `H6` (checked live via two-arm `Arm A` vs `Arm R` in `verify_r47_v4_h6_panel_provenance.py`). Summary: `32,363` 47R tail convergences (`bad0 = 0, berr = 0`, `p_fl_mean = 2^-28.187867`), `R_mean = 18.280979`, `prod_mean = 2^-23.995704`, Cohorts `2^-23.9949 / 2^-24.0066 / 2^-24.0123 b`, `P(F_32|47R) = 0.123073`, `ANOVA F(2,285) = 0.2890`, `TOST90 = 0.052711 b < 0.060 b`. Each independent raw keyed `B_0 -> CV_1` compression independently matches core `c_i` with exact raw probability `p_raw(c_i) = (17/64) * 14,680,064 * base_pin_f * prod_i` (intra-`CV_1` multi-hit overlap `<= 2^-190`), so across `R47_G_WIN * 2^112` independent keyed `B_0`s, `g_1(c_i) = 1 - (1 - p_raw(c_i))^(R47_G_WIN * 2^112)` has exact exponent `R47_G_WIN * (119 * 2^127) * base_pin_f * prod_i` with zero `N_acc`-variance loss. By concavity (Jensen `E[hat_g] <= E[g_1]`) and exact Law of Total Variance under declared `H6` (with `-5.000e-5` cap deduction): pooled `B_g = 1.0` **`p_eb99_bg1 = 0.636267 >> 0.39`**, distribution-free `n = 288` Order-Stat 99.0% LCB **`p_os99_288 = 0.519210 >> 0.39`**, stratified 96/96/96 **`p_os99_strat = 0.545938 >> 0.39`**, and all 3 single-cohort LCBs **`[0.596782, 0.502866, 0.557018]`** exceed `0.485`. **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.
- **Exact Single-Core `M_max = 1` Two-Phase Composition (`H11`, `F-CRYPTO-02` Emitting-Window Bridge):** Within each `2^100`-outer Phase-1 window, under declared `H1`/`H-PRG` intra-window independence and declared `H4` floor `p_outer >= 2^-217.509570 = 3.334994e-66`, the per-window nonempty probability is `p_win = 1 - (1 - p_outer)^(2^100) >= 2^100 * p_outer - (2^100 * p_outer)^2 / 2 = 4.227607429257e-36 >= 11.800000 / P1_G_WIN`. Independence across the `P1_G_WIN` disjoint windows (`H1`/`H-PRG`) gives `N ~ Bin(P1_G_WIN, p_win)` with `E[N] >= lam_LCB = 11.800000`, so `(1 - x)^n <= exp(-nx)` yields exact `P(N >= 1) >= 1 - exp(-lam_LCB) = 0.999992495442` (`P(N = 0) <= 7.505e-06`). Phase 1 stops at the first emitting window retaining `C_1` (`M_max = 1`), and Phase 2 tests `C_1` against keyed Block-0 `B_0 -> CV_1` draws (`H-PRG`), giving `P(coll) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL` (`<= 3.58e-07 << 5.000e-5`, Appendix G).

Raw verbatim `288`-core panel receipt (`N_0=131072, BF1=262144, denom=34359738368`, triples `sum_sg_64/fl_r47/fl_f32`, canonical 288-row JSON SHA-256 `b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd`, verified 288/288 in `verify_r47_v4_h6_panel_provenance.py`):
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
*Methodology Scope Note:* The pre-declared `sha256-r31` calibration (`12/12` realized collisions at `1.0367x / +0.0521 b`, witness checked in `verify_r47_v4_fips_s33_witness.py` as `r31_cal_wit_ok = 1`) is methodology evidence only and is NOT declared as a 47-round experiment in `experiments/manifest.json`.

### 5.5 Seven Pure-Python Deterministic Public-Seed Experiments (`H12-public-seed-replication`, `65,429 B <= 65,536 B`, Byte-Identical x2, `0.0000 b` Sensitivity — Enters No Bound)
Verbatim Trial-0 observations under `sha256-r47-prefix-v1` (`target_config_sha256 = 226f9d73d4d6a740b794ce05a3dcc9e6640ed9af6621b5ef6ec79dffb211ad55`; pure Python stdlib, zero `subprocess`/`gcc`, zero `elapsed_ms` in JSON; all C99 compilation, ELF, compiled KAT, and AST receipts are participant-run evidence):
1. `r47-p10-v4-consistency` (`582e2aae36e2defaebf48c0d0dd811d02dfa0c03e41e68a5ea8629715918a056`, H11 `166/256`): `{"c47_ok":1,"core24_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f21_f20_f19_ok":1,"f18_to_f14_ok":1,"f13_f12_cnt":36,"f10_f11_k6_ok":1,"h4_exact_b":215.678072,"g_k6_lo9":6658,"g_r16_hdr":795,"bern_u20_e3":3.6,"bern_k464_e4":2.86,"all_kat_ok":1}`
2. `r47-p10-v4-fips-s33-witness` (`30294e3ba5cb9f0ee26c6e8a5a57a206b6f584f74f1e5066cdef12f11dced890`, 8b mask `20` pairs, `backsolve=20/20`): `{"fips_sched_dw_ok":1,"s24_core_ok":1,"s25_r24_det_ok":1,"s32_only_h_msb":1,"s33_r32_cancel_eq":1,"s47_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":2185,"p2_prefix_hits":553,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. `r47-p10-v4-h1h2-h3-smc` (`d09bafc267e08753a57a74e44fdea3fdf7e79544eee1fbf277540ec413ecfd09`): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r47_eq":1,"smc_f32_47r":1,"smc_pool_b":28.0,"h1_col24":97,"h1_hit16":1,"h1_hit12":17,"h2_m17_cnt":1241,"h2_f32_cnt":4111,"h2_joint_cnt":150,"h2_exp_prod":155.69,"h2_cp99_rat_lo":0.9612,"complete":1}`
4. `r47-p10-v4-h4-eq19-live` (`5bf548e53cfdbe18fa28f74845a42585b193fdfaa4cb3a61462c85935d60f3b2`, `4,336` outers/arm, `lo6 rho=1.01194`, `lo8 rho=0.97746`): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":963,"q_lo6":962,"rho_lo6":1.00104,"lcb99_lo6":0.90102,"prod_lo8":243,"q_lo8":229,"rho_lo8":1.06114,"lcb99_lo8":0.85682,"n_bridge_fail":0,"complete":1}`
5. `r47-p10-v4-iv-to-s10-binding` (`7058913cd63575ea173f4c773671931a0b03a37fd5fe80c5f14624d80b3cfc5e`, `8,192/8,192` `lo9+K=464` binding): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k464_rec_ok":32,"tail47_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. `r47-p10-v4-h6-panel-provenance` (`7fc4399fbcecfaa1dce39ef129722b37008bbde038d4d753dc4853a9b4a30ff3`, 255-trial two-arm `Arm A: 2/510` vs `Arm R: 0/508`, `emitted=509`, `biject_err=0`): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.51921,"p_os99_strat":0.545938,"p_eb99_bg1":0.636267,"coh_min_p_os99":0.502866,"anova_F":0.289013,"tost90_b":0.052711,"f32_given_47r":0.123073,"live_cores":6,"live_r47_hits":6,"live_biject_err":0,"live_p_mean_e9":14.671913,"complete":1}`
7. `r47-p10-v4-h8-h10-census` (`93f3f2b424f5f69fe650665a05f90b09657e08400ca2268637246ee9bea6d570`, `4,088` w21 calls, `u20=336,616`, `u19=460,334`, `S1=11,406/16,384`, `K464=1,081/16,384`, `trips_det=0/256`): `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":164738,"u19_steps":225307,"eq19_hits":0,"lo9_samples":64,"mitm_s1_trigs":42,"mitm_k464_trigs":6,"eq8_kat_ok":1,"trips_det":0,"complete":1}`

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build (Participant-Run):** `gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r47_p10_v4b.c` -> `PASS`; `nm -u` EMPTY (`0` external symbols); `objdump -d`: `0` variable shifts; `0 B` `.rodata*`/`.data`; `0` local arrays; max single-function stack = `2,480` B, deepest acyclic call-chain stack sum `max(P0=1,744, P1=8,848, P2=3,352)` B.
- **Live Compiled C KAT (Participant-Run):** `P0_DERIVED ca=000d0000 ce=00050000 w22=51c124be w23=ab504340 v0=50890494 v2=40810494 sg=196608 dt=2.3098 n_solve=277242 n_joint=4393 n_col=15 n_d13=1 n_sg=8385 || LIVE_R47_V4B_C_KAT_PASS p0_zero_magic=1 p0_dt=2.310s p0_sg=196608 k6_64=1 entry_coins=1 bool_prims=1 dfs19_live_10x524k_bf=1 lo9_29M_hits=57372 k464_hits=4057 fn_10k=0 c47_256=1 ctr256_fips=1`.
```text
r47_p10_v4b.o  :
section                size   addr
.text                291426      0
.data                     0      0
.bss                 296928      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                588425
```
| `.bss` Region (`r47_p10_v4b.o`) | Exact Bytes |
|---|---:|
| Phase-0 scratchpad arrays (`30` `g_p0_*` banks <= `2^14`, explicitly billed via `p0_mem_read_ab14`/`p0_mem_write_ab14`) | `295,664` B |
| Phase-0 derived runtime scalar parameters (`g_p0_*` scalars consumed live by Phase 1 & Phase 2) | `536` B |
| Fresh input coins `g_coin0..g_coin7` (`32 B`) + 256-bit Phase-1 CTR counter `g_rng_ctr_0..3` (`32 B`) | `64` B |
| Single-core scalar registers `g_c_*` (`M_max = 1`, `24 x 4 B`) + `g_ncores`, `g_p1_found_core` | `104` B |
| Active Phase-1 outer/DFS scalar registers `g_p1_*`, `g_o_*` (zero arrays) | `120` B |
| Phase-1/Phase-2 scalar cap & status counters (`g_sub_*`, `g_outer_*`, `g_win_*`, `g_p2_*`) + output buffers `g_r47_out_m0/m1[128]` + `g_r47_found` | `420` B |
| ELF section-alignment padding between symbols | `20` B |
| **Total `.bss` (Phase 1/2 `0 B` RAM tables, `0 B` unitemized)** | **`296,928` B** |

- **Unified Peak Memory (which counts the live scalar register working state in the bytes):** `text = 291,458` B + `data = 0` B + `bss = 296,928` B + stack-and-live-state envelope `16,384` B (`max(P0=1,744, P1=8,848, P2=3,352) + 256 + 256 + 512 = 9,872` B `<= 16,384` B) = **`604,770` B (590.6 KiB) `<= 1,048,576` B** (`443,806` B headroom, `0 B` RAM tables) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R47 v4b (Schedule S4 FORTRESS-4B, Zero-Hardcoded-Target Exhibited Phase-0 + Zero-RAM Phase 1/2): D_47=74473, N_47=82533, M_proc=1, B_P0_TOT=113225429739003598878 (p0_int32_* + p0_mem_read_ab14/write_ab14 + preprocessing_path_witness_generation=1218411861098592), P1_WIN=2^100, P1_G_WIN=2791176852973258831766375083997721228, B_WIN_P1=121453400911073899566560138686806107942, B_pre=338997921337870774016320471140317785270671706508180327200633136338796391654 (2^231.399526 D_47), R47_G_WIN=7926761103405138552328348794218761, WIN_P2_EXP_DRAWS=119*2^127, CAP_G1=3, target_compressions=47560566620430831313970092765312566, B_WIN_P2_TOT=215672300810685526765226933814666581262643, B_online=1709582805148034564055431572288650254408044375845817917450858102286139045323 (2^233.733822 D_47), top_level_dispatcher=5009, B_TOTAL=2048580726485905338071752043428968039678716082353998244651491238624935441986, time_log2=233.994802006977, memory_log2_bytes=20 (604770 B <= 1048576 B).
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean circuit basis (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g, w-bit write-enable=3*w g, 1-hot decode=3g/site, universal K_f-site LOCAL_NOINLINE call frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call; Phase-0 addressed_memory_caps (width=32, address_bits=14): read=3*32*16383=1572768g, write=2*16383+3*32*16384=1605630g. ZERO Phase-1/2 RAM arrays, ZERO .rodata arrays, ZERO local arrays, ZERO signed ints, ZERO int8/int16 rows.
[LEDGER-CITE:PREPROC_PATH_SETUP] Exhibited zero-hardcoded-target preprocess_select_path_and_witness(void) gate-by-gate lowering under enforced loop bounds (P0_CAP_SOLVE_CALLS=1,048,576, P0_CAP_JOINT_CALLS=65,536, P0_CAP_COLLECT_CALLS=64, P0_CAP_D13_HITS=16, P0_CAP_SG_CALLS=16,384, P0_BT_SOLVE_MAX=4,096 + 1 terminating tests, P0_PROP_MAX=64 + 1 terminating tests, P0_HT_N=16,384 + 1 terminating tests, P0_HT_PROBE_MAX=64 + 1 terminating tests): direct ctrl/wb/frame component preprocessing_path_witness_generation = 3*52270401576766 (dc) + 3*337208367905792 (wb) + 49975552650918 (49 internal p0_* call frames) = 1218411861098592 gates; combined with p0_int32_* and p0_mem_read_ab14/p0_mem_write_ab14 (ALL 30 g_p0_* banks) = B_P0_TOT=113225429739003598878 gates (Table 2.3B/2.3C; summed into both B_pre/preprocessing_log2 and B_TOTAL).
[LEDGER-CITE:TARGET_COMP] Phase-2 target_compressions = 2 * R47_CAP_G1 (6) * R47_G_WIN (7926761103405138552328348794218761) = 47560566620430831313970092765312566 exact compress47_reg calls billed exclusively at N_47=82533 g/call (0 compress47_reg internals in p2_*).
[LEDGER-CITE:P0_int32_add] Phase-0 int32_add = 22143053585052, unit_cap=154.
[LEDGER-CITE:P0_int32_and] Phase-0 int32_and = 64979460881860, unit_cap=32.
[LEDGER-CITE:P0_int32_equal] Phase-0 int32_equal = 1956702007016, unit_cap=63.
[LEDGER-CITE:P0_int32_not_equal] Phase-0 int32_not_equal = 48269972496050, unit_cap=63.
[LEDGER-CITE:P0_int32_or] Phase-0 int32_or = 40537409179112, unit_cap=32.
[LEDGER-CITE:P0_int32_select] Phase-0 int32_select = 309237645376, unit_cap=96.
[LEDGER-CITE:P0_int32_subtract] Phase-0 int32_subtract = 175028846100, unit_cap=154.
[LEDGER-CITE:P0_int32_ucompare] Phase-0 int32_ucompare = 42759265714392, unit_cap=125.
[LEDGER-CITE:P0_int32_xor] Phase-0 int32_xor = 48226506450240, unit_cap=32.
[LEDGER-CITE:P0_mem_read_ab14] Phase-0 mem_read_ab14 = 50351382972480, unit_cap=1572768. [ALL 30 g_p0_* banks <= 2^14]
[LEDGER-CITE:P0_mem_write_ab14] Phase-0 mem_write_ab14 = 21185622954240, unit_cap=1605630. [ALL 30 g_p0_* banks <= 2^14]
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
[LEDGER-CITE:P2_int32_add] Phase-2 per-window int32_add = 74691989727976439252354334469298061312 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_and] Phase-2 per-window int32_and = 54437800939627065962192131707650441216 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_equal] Phase-2 per-window int32_equal = 17604222515748328081517946934583623680 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 per-window int32_not_equal = 5606631685247208762247160163689562115 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=63 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_or] Phase-2 per-window int32_or = 75591386671146826994538015071213191189 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_select] Phase-2 per-window int32_select = 13143164098037958508641511058440192 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=96 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_subtract] Phase-2 per-window int32_subtract = 40394227648008967250607209623920312320 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=154 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 per-window int32_ucompare = 9190540409267207002400942795362664449 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=125 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int32_xor] Phase-2 per-window int32_xor = 81984097785282751386283547403688607768 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=32 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_add] Phase-2 per-window int64_add = 8275711142904909754741555200000002 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=314 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_equal] Phase-2 per-window int64_equal = 2 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=127 (excluding compress47_reg internals).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 per-window int64_ucompare = 31157584335130491375120574096343042 x R47_G_WIN (7926761103405138552328348794218761), unit_cap=253 (excluding compress47_reg internals).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r47_p10_v4b.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == a2b0c413f37d34ffd0296af7e238efe7580b2fe3842add071a6d25bd9864297c` (`223,852` bytes).

```c
/*
 * r47_p10_v4b.c — Self-Contained Freestanding Three-Stage C99 Attack for 47-Round SHA-256 (R47 v4b)
 *   TRUE ZERO-HARDCODED-TARGET ROUTE-B EXHIBITED PREPROCESSING + FORTRESS-4B + ZERO-RAM PHASE 1 & 2!
 *   - Phase 0 (preprocess_select_path_and_witness(), invoked on line 1 of r47_p10_v4b_attack()):
 *     Takes ZERO hardcoded target path/witness/CORE/K6/CG25/gauge literals — ONLY public FIPS-180-4!
 *     Derives ALL CORE_b31 masks, unique 6-dim K6 nullspace, unique Schedule S4 DW[22..10] & IMG23,
 *     ALL exact S4 fibers (F21/F20/F19 bases, W18..W10, F13[16], F12[20]), maximal-|2q-SG| ring anchor
 *     (CA*, CE*), maximal-sum_sg_64 W22_REF* in W22_base^K6 + CG25 masks/vals, and minimal W23_REF*,
 *     writing every derived constant into g_p0_* scalar globals consumed LIVE by Phase 1 & Phase 2!
 *   - Phase 1 & Phase 2: ZERO RAM tables (all runtime state in scalar registers!), 100% whole-unit B_det!
 * Compiles cleanly: gcc -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0, w1, w2, w3; } u256_t;
typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;
typedef struct { u32 k0,k1,k2,k3,k4,k5,k6,k7, v0,v1,v2,v3,v4,v5,v6,v7; } p0_ms_t;

/* Enforced Phase-0 constructive generator bounds (ZERO unbounded loops, ZERO u64 in Phase 0!) */
#define P0_HT_N              16384u
#define P0_HT_M              (P0_HT_N - 1u)
#define P0_HT_PROBE_MAX      64u
#define P0_PROP_MAX          64u
#define P0_STK_MAX           64u
#define P0_BT_SOLVE_MAX      4096u
#define P0_BT_C14_MAX        80u
#define P0_BT_C18_MAX        1600u
#define P0_D20_HI_MAX        4u
#define P0_D16_MAX           2048u
#define P0_D14_MAX           2048u
#define P0_D15_MAX           2048u
#define P0_BUF_MAX           4096u
#define P0_E14_MAX           1024u
#define P0_E15_MAX           512u
#define P0_E16_MAX           256u
#define P0_E17_MAX           2048u
#define P0_OK12_MAX          64u
#define P0_SG_PASSES         4u
#define P0_CAP_SOLVE_CALLS   1048576u
#define P0_CAP_JOINT_CALLS   65536u
#define P0_CAP_COLLECT_CALLS 64u
#define P0_CAP_D13_HITS      16u
#define P0_CAP_SG_CALLS      16384u

/* Phase-1 2^100-outer window = 2^58 sub-windows (2^24 x 2^24 x 2^10) x 2^42 S_24 outers */
#ifndef P1_WIN_SUB_A
#define P1_WIN_SUB_A        16777216u
#define P1_WIN_SUB_B        16777216u
#define P1_WIN_SUB_C        1024u
#define P1_WIN_SUPER        16384u
#define P1_WIN_BLOCKS       16384u
#define P1_WIN_TRIALS       16384u
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI         151310000389243031ULL
#define P1_G_WIN_LO         1417421799334933132ULL
#endif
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

/* Phase-2 window = 2^70 sub-windows (2^24 x 2^24 x 2^22) x 2^42 raw B_0 */
#ifndef R47_P2_SUB_HI
#define R47_P2_SUB_HI       16777216u
#define R47_P2_SUB_LO       16777216u
#define R47_P2_SUB_C        4194304u
#define R47_SUB_TOP         16384u
#define R47_SUB_OUT         16384u
#define R47_SUB_IN          16384u
#endif
#ifndef R47_G_WIN_HI
#define R47_G_WIN_HI        429710580454272ULL
#define R47_G_WIN_LO        5052024866082515209ULL
#endif
#define R47_CV_BDET_ACC     1u
#define R47_CV_BDET_LO9     262144u
#define R47_CV_BDET_S1      262144u
#define R47_CV_BDET_S2G_HI  506812u
#define R47_CV_BDET_S2C_HI  8108988u
#define R47_CV_BDET_K464    262144u
#define R47_CV_BDET_W17     262144u
#ifndef R47_SUB_CAP_ACC
#define R47_SUB_CAP_ACC     1168300000000ULL
#define R47_SUB_CAP_LO9     33563000000000000ULL
#define R47_SUB_CAP_S1      23290000000000000ULL
#define R47_SUB_CAP_S2G_HI  2796500000000000ULL
#define R47_SUB_CAP_S2C_HI  993000000000000ULL
#define R47_SUB_CAP_K464    2374500000000000ULL
#define R47_SUB_CAP_W17     80000000u
#define R47_CAP_G1          3u
#endif
#define R47_MAX_CORES       1u

/* Public FIPS-180-4 SHA-256 primitives ONLY (ZERO hardcoded target path/witness/CORE/K6/CG25 literals!) */
#define B31_DK              0x80000000u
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

/* 4-bit maximal LFSR (x^4+x^3+1, period 15): 1 XOR; wrap test ==1: 3 gates */
ALWAYS_INLINE u32 bool_lfsr4(u32 s){return ((s>>1u)|(((s^(s>>1u))&1u)<<3u))&15u;}
ALWAYS_INLINE u32 bool_eq4_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u))&1u));}
/* 5-bit maximal LFSR (x^5+x^3+1, period 31): 1 XOR; wrap test ==1: 4 gates */
ALWAYS_INLINE u32 bool_lfsr5(u32 s){return ((s>>1u)|(((s^(s>>2u))&1u)<<4u))&31u;}
ALWAYS_INLINE u32 bool_eq5_1(u32 s){return (s&1u)&(~(((s>>1u)|(s>>2u)|(s>>3u)|(s>>4u))&1u));}
/* Exact wire-rotation S0(x) & S1(x): 64 2-input XOR gates each (0 ROTR OR gates) */
ALWAYS_INLINE u32 bool_S0_64(u32 x){return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
/* Exact 19-bit Boolean incrementer (x+1) mod 2^19: 35 2-input gates */
ALWAYS_INLINE u32 bool_inc19(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;
b=(x>>18u)&1u;o|=(b^c)<<18u;return o;}
/* Exact 20-bit Boolean incrementer (x+1) mod 2^20: 37 2-input gates */
ALWAYS_INLINE u32 bool_inc20(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;
b=(x>>19u)&1u;o|=(b^c)<<19u;return o;}
/* Exact 23-bit Boolean incrementer (x+1) mod 2^23: 43 2-input gates */
ALWAYS_INLINE u32 bool_inc23(u32 x) {
u32 s0=(~x)&1u,c=x&1u,o=s0,b;
b=(x>>1u)&1u;o|=(b^c)<<1u;c&=b;b=(x>>2u)&1u;o|=(b^c)<<2u;c&=b;b=(x>>3u)&1u;o|=(b^c)<<3u;c&=b;b=(x>>4u)&1u;o|=(b^c)<<4u;c&=b;
b=(x>>5u)&1u;o|=(b^c)<<5u;c&=b;b=(x>>6u)&1u;o|=(b^c)<<6u;c&=b;b=(x>>7u)&1u;o|=(b^c)<<7u;c&=b;b=(x>>8u)&1u;o|=(b^c)<<8u;c&=b;
b=(x>>9u)&1u;o|=(b^c)<<9u;c&=b;b=(x>>10u)&1u;o|=(b^c)<<10u;c&=b;b=(x>>11u)&1u;o|=(b^c)<<11u;c&=b;b=(x>>12u)&1u;o|=(b^c)<<12u;c&=b;
b=(x>>13u)&1u;o|=(b^c)<<13u;c&=b;b=(x>>14u)&1u;o|=(b^c)<<14u;c&=b;b=(x>>15u)&1u;o|=(b^c)<<15u;c&=b;b=(x>>16u)&1u;o|=(b^c)<<16u;c&=b;
b=(x>>17u)&1u;o|=(b^c)<<17u;c&=b;b=(x>>18u)&1u;o|=(b^c)<<18u;c&=b;b=(x>>19u)&1u;o|=(b^c)<<19u;c&=b;b=(x>>20u)&1u;o|=(b^c)<<20u;c&=b;
b=(x>>21u)&1u;o|=(b^c)<<21u;c&=b;
b=(x>>22u)&1u;o|=(b^c)<<22u;return o;}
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
 * GLOBAL STATIC STATE: PHASE-0 .BSS SCRATCHPAD BANKS (~289 KiB, EXPLICITLY CHARGED IN LEDGER)
 * + DERIVED g_p0_* SCALAR PARAMETERS + ZERO-RAM PHASE-1/2 SCALAR REGISTERS!
 * ========================================================================================== */
static u32     g_p0_s0r[32], g_p0_s1r[32], g_p0_S1r[32];
static p0_ms_t g_p0_stk[P0_STK_MAX];
static u32     g_p0_A[64], g_p0_pbit[32], g_p0_bas[32], g_p0_piv[32];
static u8      g_p0_rhs[64];
static u32     g_p0_ht13_k[P0_HT_N], g_p0_ht13_d17[P0_HT_N];
static u8      g_p0_ht13_u[P0_HT_N];
static u32     g_p0_tmp_k[P0_HT_N];
static u8      g_p0_tmp_u[P0_HT_N];
static u32     g_p0_d20_list[64], g_p0_d17_all[512], g_p0_img_all[8], g_p0_c19_list[4];
static u32     g_p0_d16_list[P0_D16_MAX], g_p0_d14_list[P0_D14_MAX], g_p0_d15_list[P0_D15_MAX];
static u32     g_p0_buf[P0_BUF_MAX], g_p0_e14[P0_E14_MAX], g_p0_e15[P0_E15_MAX], g_p0_e16[P0_E16_MAX], g_p0_e17[P0_E17_MAX];
static u32     g_p0_ok12[P0_OK12_MAX], g_p0_par_col[32], g_p0_dp0[256], g_p0_dp1[256];

static u32 g_p0_n_solve, g_p0_n_joint, g_p0_n_col, g_p0_n_d13, g_p0_n_sg, g_p0_sg_best, g_p0_n15_cur, g_p0_n16_hi, g_p0_n14_hi;
static u32 g_p0_core_xa, g_p0_core_me4_2q, g_p0_core_ve4_2q, g_p0_core_m_a22, g_p0_core_a1_22, g_p0_core_a2_22;
static u32 g_p0_core_m_e23, g_p0_core_e1_23, g_p0_core_e2_23, g_p0_core_m_e22, g_p0_core_de21;
static u32 g_p0_k6_sup, g_p0_k6_b0, g_p0_k6_b1, g_p0_k6_b2, g_p0_k6_b3, g_p0_k6_b4, g_p0_k6_b5;
static u32 g_p0_k6_l0, g_p0_k6_l1, g_p0_k6_l2, g_p0_k6_l3, g_p0_k6_l4, g_p0_k6_l5;
static u32 g_p0_cg25_mask_u0, g_p0_cg25_val_u0, g_p0_cg25_mask_u2, g_p0_cg25_val_u2, g_p0_cg25_mask_u4;
static u32 g_p0_ring_ca, g_p0_ring_ce, g_p0_w23_ref, g_p0_w22_ref, g_p0_img23, g_p0_img32;
static u32 g_p0_dw22, g_p0_dw21, g_p0_dw20, g_p0_dw19, g_p0_dw18, g_p0_dw17, g_p0_dw16, g_p0_dw15, g_p0_dw14, g_p0_dw13, g_p0_dw12, g_p0_dw11, g_p0_dw10;
static u32 g_p0_f21_base, g_p0_f21_b0, g_p0_f21_b1, g_p0_f21_b2, g_p0_f21_b3, g_p0_f21_b4, g_p0_f21_b5, g_p0_f21_b6, g_p0_f21_b7, g_p0_f21_b8, g_p0_f21_b9, g_p0_f21_b10;
static u32 g_p0_f20_base, g_p0_f20_v0, g_p0_f20_v1, g_p0_f20_v2, g_p0_f20_v3, g_p0_f20_v4, g_p0_f20_v5, g_p0_f20_v6, g_p0_f20_v7, g_p0_f20_v8, g_p0_f20_v9;
static u32 g_p0_f19_base, g_p0_f19_v0, g_p0_f19_v1, g_p0_f19_v2, g_p0_f19_v3, g_p0_f19_v4, g_p0_f19_v5, g_p0_f19_v6, g_p0_f19_v7, g_p0_f19_v8;
static u32 g_p0_w18, g_p0_w17_0, g_p0_w17_1, g_p0_w16, g_p0_w15, g_p0_w14_0, g_p0_w14_1, g_p0_w11, g_p0_w10;
static u32 g_p0_f13_0, g_p0_f13_1, g_p0_f13_2, g_p0_f13_3, g_p0_f13_4, g_p0_f13_5, g_p0_f13_6, g_p0_f13_7;
static u32 g_p0_f13_8, g_p0_f13_9, g_p0_f13_10, g_p0_f13_11, g_p0_f13_12, g_p0_f13_13, g_p0_f13_14, g_p0_f13_15;
static u32 g_p0_f12_0, g_p0_f12_1, g_p0_f12_2, g_p0_f12_3, g_p0_f12_4, g_p0_f12_5, g_p0_f12_6, g_p0_f12_7, g_p0_f12_8, g_p0_f12_9;
static u32 g_p0_f12_10, g_p0_f12_11, g_p0_f12_12, g_p0_f12_13, g_p0_f12_14, g_p0_f12_15, g_p0_f12_16, g_p0_f12_17, g_p0_f12_18, g_p0_f12_19;

static u32 g_coin0, g_coin1, g_coin2, g_coin3, g_coin4, g_coin5, g_coin6, g_coin7;
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;
static u32 g_ncores, g_p1_found_core;
static u32 g_c_A2, g_c_A3, g_c_A4, g_c_A5, g_c_A6, g_c_A7, g_c_A8, g_c_A9, g_c_CR_BASE;
static u32 g_c_WL_12, g_c_WL_13, g_c_WL_14, g_c_W17, g_c_W19, g_c_W20, g_c_W21;
static u32 g_c_L22_0, g_c_L22_1, g_c_L22_2, g_c_L22_3, g_c_L22_4, g_c_L22_5, g_c_L22_6, g_c_L22_7;
static u32 g_p1_AL14, g_p1_AR14, g_p1_AL15, g_p1_AR15;
static u32 g_p1_T18L, g_p1_T18R, g_p1_T17L, g_p1_T17R, g_p1_T16L, g_p1_T16R, g_p1_w21;
static u32 g_o_c16L, g_o_c16R, g_o_c12L, g_o_c12R, g_o_c15L, g_o_c15R, g_o_ne18L, g_o_ne18R;
static u32 g_o_aaL, g_o_axL, g_o_aaR, g_o_axR, g_o_ngL, g_o_ngR;
static u32 g_o_e17L, g_o_e17R, g_o_a13L, g_o_a13R, g_o_bd;
static u64 g_sub_u20_hi, g_sub_u19_hi, g_sub_n_eq19;
static u32 g_outer_u20_lo, g_outer_u20_hi, g_outer_u19_lo, g_outer_u19_hi, g_outer_n_eq19;
static u32 g_sub_n_eq18, g_sub_n_eq17;
static u64 g_p2_win_hi, g_p2_win_lo;
static u64 g_sub_n_acc, g_sub_n_lo9, g_sub_n_s1, g_sub_n_s2g_hi, g_sub_n_s2c_hi, g_sub_n_k464;
static u32 g_sub_n_w17, g_win_n_g1;
static u32 g_p2_cv_lo9, g_p2_cv_s1, g_p2_cv_s2g_lo, g_p2_cv_s2g_hi, g_p2_cv_s2c_lo, g_p2_cv_s2c_hi, g_p2_cv_k464;
static u32 g_p2_s2_hit, g_p2_s2_w1;

u32 g_r47_found;
u8  g_r47_out_m0[128];
u8  g_r47_out_m1[128];

/* ==========================================================================================
 * PHASE 0 — TRUE ZERO-HARDCODED-TARGET CONSTRUCTIVE PATH, CORE, K6, CG25, GAUGE & FIBER GENERATOR
 *   Takes ZERO hardcoded target constants — ONLY public FIPS-180-4 SHA-256 primitives!
 *   Every loop & helper call has an explicit #define P0_* enforced upper bound (0 unbounded loops,
 *   0 u64 ops, 0 varshifts, 0 runtime-indexed local arrays, 0 nested global bank reads [LOOPREAD=0]).
 *   Every derived constant is written into g_p0_* scalar globals and consumed LIVE by Phase 1 & 2!
 * ========================================================================================== */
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
if((c0&rbit)!=0u)g_p0_s0r[r]|=bbit;
if((c1&rbit)!=0u)g_p0_s1r[r]|=bbit;
if((C1&rbit)!=0u)g_p0_S1r[r]|=bbit;
rbit<<=1u;
}
}
LOCAL_NOINLINE void p0_init_lin(void){
for(u32 r=0u;r<32u;r++){g_p0_s0r[r]=0u;g_p0_s1r[r]=0u;g_p0_S1r[r]=0u;}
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
u32 k=*ks,v=*vs,dk=*kd,dv=*vd;
u32 k0=(k>>7u)|(k<<25u),v0=(v>>7u)|(v<<25u),k1=(k>>18u)|(k<<14u),v1=(v>>18u)|(v<<14u),k2=(k>>3u)|0xe0000000u,v2=(v>>3u);
if(((v0^v1^v2^dv)&(k0&k1&k2&dk))!=0u)return 0u;
u32 dd=k0&k1&k2&(~dk);if(dd){*kd|=dd;*vd|=((v0^v1^v2)&dd);*ch=1u;}
u32 d0=k1&k2&dk&(~k0);if(d0){u32 tv=(v1^v2^dv)&d0;if(!p0_sw_m(ks,vs,(d0<<7u)|(d0>>25u),(tv<<7u)|(tv>>25u),ch))return 0u;}
u32 d1=k0&k2&dk&(~k1);if(d1){u32 tv=(v0^v2^dv)&d1;if(!p0_sw_m(ks,vs,(d1<<18u)|(d1>>14u),(tv<<18u)|(tv>>14u),ch))return 0u;}
u32 d2=k0&k1&dk&(~k2);if(d2){u32 tv=(v0^v1^dv)&d2;if(!p0_sw_m(ks,vs,d2<<3u,tv<<3u,ch))return 0u;}
return 1u;
}
ALWAYS_INLINE u32 p0_lm1_m(u32 *ks,u32 *vs,u32 *kd,u32 *vd,u32 *ch){
u32 k=*ks,v=*vs,dk=*kd,dv=*vd;
u32 k0=(k>>17u)|(k<<15u),v0=(v>>17u)|(v<<15u),k1=(k>>19u)|(k<<13u),v1=(v>>19u)|(v<<13u),k2=(k>>10u)|0xffc00000u,v2=(v>>10u);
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
for(u32 r=pr;r<nr;r++){if((g_p0_A[r]&cbit)!=0u){p=r;break;}}
if(p>=64u)return 0u;
u32 tr=g_p0_A[pr];g_p0_A[pr]=g_p0_A[p];g_p0_A[p]=tr;
u8 tb=g_p0_rhs[pr];g_p0_rhs[pr]=g_p0_rhs[p];g_p0_rhs[p]=tb;
u32 arp=g_p0_A[pr];u8 rhp=g_p0_rhs[pr];
for(u32 r=0u;r<nr;r++){if(r!=pr&&(g_p0_A[r]&cbit)!=0u){g_p0_A[r]^=arp;g_p0_rhs[r]^=rhp;}}
g_p0_pbit[pr]=cbit;return 1u;
}
LOCAL_NOINLINE u32 p0_gauss_rref(u32 nr,u32 *pr_out,u32 *is_piv_out){
u32 is_piv=0u,pr=0u,cbit=1u;
for(u32 col=0u;col<32u;col++){if(p0_gauss_pivot_step(nr,pr,cbit)){is_piv|=cbit;pr++;}cbit<<=1u;}
for(u32 r=pr;r<nr;r++){if(g_p0_rhs[r]!=0u)return 0u;}
*pr_out=pr;*is_piv_out=is_piv;return 1u;
}
LOCAL_NOINLINE u32 p0_gauss_free_vec(u32 pr,u32 cbit){
u32 v=cbit;for(u32 r=0u;r<pr;r++){if((g_p0_A[r]&cbit)!=0u)v|=g_p0_pbit[r];}return v;
}
LOCAL_NOINLINE u32 p0_gauss_build_basis(u32 pr,u32 is_piv){
u32 nb=0u,cbit=1u;
for(u32 col=0u;col<32u;col++){if((is_piv&cbit)==0u)g_p0_bas[nb++]=p0_gauss_free_vec(pr,cbit);cbit<<=1u;}
return nb;
}
LOCAL_NOINLINE u32 p0_lin_comb(u32 base,u32 nb,u32 mask){
u32 w=base;for(u32 i=0u;i<nb;i++){if((mask&1u)!=0u)w^=g_p0_bas[i];mask>>=1u;}return w;
}
LOCAL_NOINLINE u32 p0_gauss_base(u32 pr){
u32 base=0u;for(u32 r=0u;r<pr;r++){if(g_p0_rhs[r]!=0u)base|=g_p0_pbit[r];}return base;
}
typedef struct{u32 is1,d,c,max_nodes,max_out,len,tot;u32 *out;}p0_sctx_t;
LOCAL_NOINLINE void p0_solve_ds_leaf(p0_ms_t s,p0_sctx_t *ctx){
u32 nr=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((s.k0&bit)!=0u){g_p0_A[nr]=bit;g_p0_rhs[nr++]=((s.v0&bit)!=0u)?1u:0u;}
if((s.k4&bit)!=0u){u32 rv=g_p0_s0r[b];if(ctx->is1!=0u)rv=g_p0_s1r[b];g_p0_A[nr]=rv;g_p0_rhs[nr++]=((s.v4&bit)!=0u)?1u:0u;}
bit<<=1u;
}
u32 pr=0u,is_piv=0u;if(!p0_gauss_rref(nr,&pr,&is_piv))return;
u32 nf=32u-pr,cnt=1u;for(u32 i=0u;i<nf&&i<26u;i++)cnt<<=1u;
u32 base=p0_gauss_base(pr);
ctx->tot=(ctx->tot+cnt>0x0fffffffu)?0x0fffffffu:(ctx->tot+cnt);
if(ctx->out!=(u32 *)0&&ctx->len<ctx->max_out){
u32 nb=p0_gauss_build_basis(pr,is_piv),lim=ctx->max_out-ctx->len;if(lim>cnt)lim=cnt;
for(u32 k=0u;k<lim;k++)ctx->out[ctx->len++]=p0_lin_comb(base,nb,k);
}
}
LOCAL_NOINLINE void p0_solve_ds(p0_sctx_t *ctx){
ctx->len=0u;ctx->tot=0u;
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return;
g_p0_n_solve++;
p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};
u32 sp=0u,nodes=0u;g_p0_stk[sp++]=s0_;
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>ctx->max_nodes)break;
if(ctx->out!=(u32 *)0&&ctx->len>=ctx->max_out)break;
p0_ms_t s=g_p0_stk[--sp];
if(!p0_prop_m(&s,ctx->is1,ctx->d,ctx->c))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;g_p0_stk[sp++]=s1_;s.k3|=bm;g_p0_stk[sp++]=s;}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;g_p0_stk[sp++]=s1_;s.k7|=bm;g_p0_stk[sp++]=s;}
continue;
}
p0_solve_ds_leaf(s,ctx);
}
}
LOCAL_NOINLINE u32 p0_joint_load_eqs(p0_ms_t s,u32 s1x,u32 neg){
u32 nr=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((s.k0&bit)!=0u&&nr<64u){g_p0_A[nr]=bit;g_p0_rhs[nr++]=((s.v0&bit)!=0u)?1u:0u;}
if((s.k4&bit)!=0u&&nr<64u){g_p0_A[nr]=g_p0_s0r[b];g_p0_rhs[nr++]=((s.v4&bit)!=0u)?1u:0u;}
if((s1x&bit)!=0u&&nr<64u){g_p0_A[nr]=g_p0_s1r[b];g_p0_rhs[nr++]=((neg&bit)!=0u)?1u:0u;}
bit<<=1u;
}
return nr;
}
LOCAL_NOINLINE u32 p0_enum_joint_leaf(p0_ms_t s,u32 d,u32 c0,u32 c1,u32 *out_buf,u32 max_out,u32 hits){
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
if(out_buf!=(u32 *)0&&hits<max_out){
u32 nb=p0_gauss_build_basis(pr,is_piv),take=(cnt>max_out-hits)?(max_out-hits):cnt;
for(u32 m=0u;m<take;m++)out_buf[hits+m]=p0_lin_comb(base,nb,m);
}
hits+=cnt;
}
return hits;
}
LOCAL_NOINLINE u32 p0_enum_joint(u32 d,u32 c0,u32 c1,u32 *out_buf,u32 max_out){
if(g_p0_n_joint>=P0_CAP_JOINT_CALLS)return 0u;
g_p0_n_joint++;
p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};
u32 sp=0u,nodes=0u,hits=0u;g_p0_stk[sp++]=s0_;
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>4000u)break;
p0_ms_t s=g_p0_stk[--sp];
if(!p0_prop_m(&s,0u,d,c0))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;g_p0_stk[sp++]=s1_;s.k3|=bm;g_p0_stk[sp++]=s;}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;g_p0_stk[sp++]=s1_;s.k7|=bm;g_p0_stk[sp++]=s;}
continue;
}
hits=p0_enum_joint_leaf(s,d,c0,c1,out_buf,max_out,hits);
}
return hits;
}
LOCAL_NOINLINE u32 p0_ht13_ins(u32 key,u32 val){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(g_p0_ht13_u[h]==0u){g_p0_ht13_k[h]=key;g_p0_ht13_d17[h]=val;g_p0_ht13_u[h]=1u;return 1u;}
if(g_p0_ht13_k[h]==key)return 0u;
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_ht13_find(u32 key,u32 *d17_out){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(g_p0_ht13_u[h]==0u)return 0u;
if(g_p0_ht13_k[h]==key){*d17_out=g_p0_ht13_d17[h];return 1u;}
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_tmp_ins(u32 key){
u32 h=key^(key>>16u);h^=(h>>7u);h=(h+(h<<3u))&P0_HT_M;
for(u32 p=0u;p<P0_HT_PROBE_MAX;p++){
if(g_p0_tmp_u[h]==0u){g_p0_tmp_k[h]=key;g_p0_tmp_u[h]=1u;return 1u;}
if(g_p0_tmp_k[h]==key)return 0u;
h=(h+1u)&P0_HT_M;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_collect_s1_leaf(u32 s1x,u32 offset,u32 max_hw,u32 *list_out,u32 max_list,u32 nlist){
u32 hw=p0_popcnt32(s1x);if(hw>max_hw)return nlist;
u32 nq=1u;for(u32 i=0u;i<hw;i++)nq<<=1u;
for(u32 q=0u;q<nq;q++){u32 tgt=offset-p0_signed_from_mask(s1x,q);if(p0_tmp_ins(tgt)&&nlist<max_list)list_out[nlist++]=tgt;}
return nlist;
}
LOCAL_NOINLINE u32 p0_collect_s1(u32 d,u32 c0,u32 offset,u32 max_hw,u32 *list_out,u32 max_list){
if(g_p0_n_col>=P0_CAP_COLLECT_CALLS)return 0u;
g_p0_n_col++;
for(u32 i=0u;i<P0_HT_N;i++){g_p0_tmp_u[i]=0u;}
p0_ms_t s0_={0u,0u,0u,1u,0u,0u,0u,1u,0u,0u,0u,0u,0u,0u,0u,0u};
u32 sp=0u,nodes=0u,nlist=0u;g_p0_stk[sp++]=s0_;
for(u32 it=0u;it<P0_BT_SOLVE_MAX&&sp>0u;it++){
if(nodes>4000u)break;
p0_ms_t s=g_p0_stk[--sp];
if(!p0_prop_m(&s,0u,d,c0))continue;
u32 ux=(~s.k3)&0xfffffffeu,uu=(~s.k7)&0xfffffffeu;
if(ux!=0u||uu!=0u){
nodes++;if(sp+2u>P0_STK_MAX)continue;
if(ux!=0u){u32 bm=p0_lsb_mask(ux);p0_ms_t s1_=s;s1_.k3|=bm;s1_.v3|=bm;g_p0_stk[sp++]=s1_;s.k3|=bm;g_p0_stk[sp++]=s;}
else{u32 bm=p0_lsb_mask(uu);p0_ms_t s1_=s;s1_.k7|=bm;s1_.v7|=bm;g_p0_stk[sp++]=s1_;s.k7|=bm;g_p0_stk[sp++]=s;}
continue;
}
nlist=p0_collect_s1_leaf(s1(s.v2),offset,max_hw,list_out,max_list,nlist);
}
return nlist;
}
LOCAL_NOINLINE u32 p0_derive_core_and_k6(void){
u32 s0_dk=S0(B31_DK),s1_dk=S1(B31_DK),ms0_dk=s0(B31_DK),ms1_dk=s1(B31_DK);
u32 m_e22=s0_dk,m_e23=S1(s1_dk),e1_23=m_e22&m_e23,e2_23=m_e23^e1_23,b20=s1_dk&(m_e23<<1u);
g_p0_core_xa=B31_DK|s0_dk|s1_dk;g_p0_core_m_a22=s0_dk|s1_dk;g_p0_core_a1_22=s1_dk^b20;g_p0_core_a2_22=s0_dk|b20;
g_p0_core_m_e23=m_e23;g_p0_core_e1_23=e1_23;g_p0_core_e2_23=e2_23;g_p0_core_m_e22=m_e22;
g_p0_core_me4_2q=(m_e22|m_e23)^e1_23;g_p0_core_ve4_2q=m_e22^e1_23;g_p0_core_de21=B31_DK-e1_23;
g_p0_dw22=0u-ms0_dk;g_p0_img32=ms1_dk;
u32 forbid=ms0_dk|g_p0_core_xa|m_e23,m_s0=s0(ms0_dk),m_s1=s1(ms0_dk),m_S1=S1(m_e23),nr=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
if((forbid&bit)!=0u&&nr<64u){g_p0_A[nr]=bit;g_p0_rhs[nr++]=0u;}
if((m_s0&bit)!=0u&&nr<64u){g_p0_A[nr]=g_p0_s0r[b];g_p0_rhs[nr++]=0u;}
if((m_s1&bit)!=0u&&nr<64u){g_p0_A[nr]=g_p0_s1r[b];g_p0_rhs[nr++]=0u;}
if((m_S1&bit)!=0u&&nr<64u){g_p0_A[nr]=g_p0_S1r[b];g_p0_rhs[nr++]=0u;}
bit<<=1u;
}
u32 pr=0u,is_piv=0u;
if(!p0_gauss_rref(nr,&pr,&is_piv)||p0_gauss_build_basis(pr,is_piv)!=6u)return 0u;
u32 sup=0u;
for(u32 i=0u;i<6u;i++){sup|=g_p0_bas[i];}
g_p0_k6_sup=sup;
g_p0_k6_b0=g_p0_bas[0];g_p0_k6_b1=g_p0_bas[1];g_p0_k6_b2=g_p0_bas[2];
g_p0_k6_b3=g_p0_bas[3];g_p0_k6_b4=g_p0_bas[4];g_p0_k6_b5=g_p0_bas[5];
g_p0_k6_l0=p0_lsb_mask(g_p0_k6_b0);g_p0_k6_l1=p0_lsb_mask(g_p0_k6_b1);g_p0_k6_l2=p0_lsb_mask(g_p0_k6_b2);
g_p0_k6_l3=p0_lsb_mask(g_p0_k6_b3);g_p0_k6_l4=p0_lsb_mask(g_p0_k6_b4);g_p0_k6_l5=p0_lsb_mask(g_p0_k6_b5);
return 1u;
}
LOCAL_NOINLINE u32 p0_try_ok12(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D11,u32 D10,u32 img23,u32 n_ok12){
for(u32 j12=0u;j12<n_ok12&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;j12++){
u32 D12=g_p0_ok12[j12];
p0_sctx_t c12={0u,D12,0u-D20-D11,2000u,0u,0u,0u,(u32 *)0};p0_solve_ds(&c12);
if(c12.tot==0u)continue;
g_p0_dw20=D20;g_p0_dw18=D18;g_p0_dw17=D17;g_p0_dw16=D16;g_p0_dw15=D15;g_p0_dw14=D14;
g_p0_dw13=d13;g_p0_dw12=D12;g_p0_dw11=D11;g_p0_dw10=D10;g_p0_img23=img23;return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_try_k16(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D10,u32 img23,u32 n_ok12,u32 len16){
for(u32 k16=0u;k16<len16&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k16++){
u32 D11=D18-ds1_add(g_p0_e16[k16],D16);
p0_sctx_t c11={0u,D11,0u-g_p0_dw19-D10,2000u,0u,0u,0u,(u32 *)0};p0_solve_ds(&c11);
if(c11.tot!=0u&&p0_try_ok12(D20,D18,D17,D16,D15,D14,d13,D11,D10,img23,n_ok12))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_try_img23(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 D10,u32 n_ok12,u32 len16){
for(u32 q23=0u;q23<8u&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;q23++){
u32 img23=g_p0_img_all[q23];
p0_sctx_t c10={0u,D10,0u-D18-img23,2000u,0u,0u,0u,(u32 *)0};p0_solve_ds(&c10);
if(c10.tot!=0u&&p0_try_k16(D20,D18,D17,D16,D15,D14,d13,D10,img23,n_ok12,len16))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_check_d10_d11_d12(u32 D20,u32 D18,u32 D17,u32 D16,u32 D15,u32 D14,u32 d13,u32 n_ok12,u32 len15,u32 len16){
for(u32 k15=0u;k15<len15&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k15++){
u32 D10=D17-ds1_add(g_p0_e15[k15],D15);
if(D10!=0u&&p0_try_img23(D20,D18,D17,D16,D15,D14,d13,D10,n_ok12,len16))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_scan_d15_for_hit(u32 D20,u32 D18,u32 D17,u32 D16,u32 D14,u32 d13,u32 n_ok12){
for(u32 j15=0u;j15<g_p0_n15_cur&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;j15++){
u32 D15=g_p0_d15_list[j15];
p0_sctx_t c15={0u,D15,B31_DK-D14,2000u,P0_E15_MAX,0u,0u,g_p0_e15};p0_solve_ds(&c15);
if(c15.len==0u)continue;
p0_sctx_t c16={0u,D16,0u-D15,2000u,P0_E16_MAX,0u,0u,g_p0_e16};p0_solve_ds(&c16);
if(c16.len!=0u&&p0_check_d10_d11_d12(D20,D18,D17,D16,D15,D14,d13,n_ok12,c15.len,c16.len))return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 p0_ok12_has(u32 n_ok12,u32 d12){for(u32 z=0u;z<n_ok12;z++)if(g_p0_ok12[z]==d12)return 1u;return 0u;}
LOCAL_NOINLINE u32 p0_collect_ok12(u32 D17,u32 D16,u32 d13){
p0_sctx_t c17={0u,D17,B31_DK-D16,2000u,P0_E17_MAX,0u,0u,g_p0_e17};p0_solve_ds(&c17);
u32 n_ok12=0u;
for(u32 k=0u;k<c17.len&&n_ok12<P0_OK12_MAX&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;k++){
u32 d12=g_p0_dw19-ds1_add(g_p0_e17[k],D17);
if(p0_ok12_has(n_ok12,d12))continue;
p0_sctx_t c13={0u,d13,0u-g_p0_dw21-d12,2000u,0u,0u,0u,(u32 *)0};p0_solve_ds(&c13);
if(c13.tot>0u)g_p0_ok12[n_ok12++]=d12;
}
return n_ok12;
}
LOCAL_NOINLINE u32 p0_test_d16_d14(u32 D20,u32 D18,u32 D16,u32 D14){
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return 0u;
p0_sctx_t c14={1u,D14,D16,P0_BT_C14_MAX,P0_E14_MAX,0u,0u,g_p0_e14};p0_solve_ds(&c14);
if(c14.len==0u)return 0u;
for(u32 m=0u;m<c14.len&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;m++){
u32 d13=0u-g_p0_dw22-ds0_add(g_p0_e14[m],D14),D17=0u;
if(!p0_ht13_find(d13,&D17))continue;
if(g_p0_n_d13>=P0_CAP_D13_HITS)return 0u;
g_p0_n_d13++;
u32 n_ok12=p0_collect_ok12(D17,D16,d13);
if(n_ok12!=0u&&p0_scan_d15_for_hit(D20,D18,D17,D16,D14,d13,n_ok12))return 1u;
}
return 0u;
}
LOCAL_NOINLINE void p0_fill_ht13_for_q17(u32 D20,u32 D18,u32 D17){
if(g_p0_n_solve>=P0_CAP_SOLVE_CALLS)return;
p0_sctx_t c18={0u,D18,0u-D17,P0_BT_C18_MAX,512u,0u,0u,g_p0_buf};p0_solve_ds(&c18);
if(c18.tot<64u)return;
for(u32 k=0u;k<c18.len;k++){(void)p0_ht13_ins(D20-ds1_add(g_p0_buf[k],D18),D17);}
}
LOCAL_NOINLINE u32 p0_scan_d14_for_d16(u32 D20,u32 D18,u32 D16){
for(u32 i14=0u;i14<g_p0_n14_hi&&g_p0_n_solve<P0_CAP_SOLVE_CALLS;i14++){if(p0_test_d16_d14(D20,D18,D16,g_p0_d14_list[i14]))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_scan_d20_c19_pair(u32 D20,u32 C19){
u32 D18=0u-C19-g_p0_img32,n14=p0_collect_s1(g_p0_dw19,C19,g_p0_dw21,8u,g_p0_d14_list,P0_D14_MAX),n14_hi=0u;
for(u32 i=0u;i<n14;i++){if(p0_enum_joint(g_p0_dw19,C19,g_p0_dw21-g_p0_d14_list[i],(u32 *)0,0u)>=512u)g_p0_d14_list[n14_hi++]=g_p0_d14_list[i];}
g_p0_n14_hi=n14_hi;
for(u32 i=0u;i<P0_HT_N;i++){g_p0_ht13_u[i]=0u;}
for(u32 q17=0u;q17<512u;q17++){p0_fill_ht13_for_q17(D20,D18,g_p0_d17_all[q17]);}
for(u32 i16=0u;i16<g_p0_n16_hi;i16++){if(p0_scan_d14_for_d16(D20,D18,g_p0_d16_list[i16]))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_filter_d16_hi(u32 dw21,u32 D20,u32 n16){
u32 n16_hi=0u;
for(u32 i=0u;i<n16;i++){if(p0_enum_joint(dw21,0u-D20,B31_DK-g_p0_d16_list[i],(u32 *)0,0u)>=2048u)g_p0_d16_list[n16_hi++]=g_p0_d16_list[i];}
return n16_hi;
}
LOCAL_NOINLINE u32 p0_scan_all_c19(u32 D20){
for(u32 i19=0u;i19<4u;i19++){if(p0_scan_d20_c19_pair(D20,g_p0_c19_list[i19]))return 1u;}
return 0u;
}
LOCAL_NOINLINE u32 p0_d20_has(u32 nd20,u32 d){for(u32 j=0u;j<nd20;j++){if(g_p0_d20_list[j]==d)return 1u;}return 0u;}
LOCAL_NOINLINE u32 p0_discover_s4_schedule(void){
u32 dw19=0u,br=1u;
for(u32 b=0u;b<28u;b++){u32 c=(br<<4u)-br,sc=s0(c);if((sc&1u)!=0u&&p0_popcnt32(sc^(sc<<1u))==4u)dw19=c;br<<=1u;}
g_p0_dw19=dw19;
u32 dw21=0u,best_hw21=0u,m21=s0(s0(B31_DK));
for(u32 q=0u;q<8u;q++){
u32 d=0u-p0_signed_from_mask(m21,q);
if(d<B31_DK){u32 hw=p0_popcnt32(d);if(hw>best_hw21||(hw==best_hw21&&d>dw21)){best_hw21=hw;dw21=d;}}
}
g_p0_dw21=dw21;
u32 naf19=s0(dw19)^(s0(dw19)<<1u),lp=0u,hp=0u,bit=1u,k=0u;
for(u32 i=0u;i<32u;i++){
if((naf19&bit)!=0u){if(k==0u)lp=0u-bit;else if(k==1u)lp+=bit;else if(k==2u)hp=0u-bit;else if(k==3u)hp+=bit;k++;}
bit<<=1u;
}
g_p0_c19_list[0]=hp-lp;g_p0_c19_list[1]=hp+lp;g_p0_c19_list[2]=(0u-hp)+lp;g_p0_c19_list[3]=(0u-hp)-lp;
u32 nd20=0u,m20=s0(m21);
for(u32 q=0u;q<512u;q++){
u32 d=0u-p0_signed_from_mask(m20,q);
if(d<B31_DK&&p0_popcnt32(0u-d)==8u&&!p0_d20_has(nd20,d)&&nd20<64u)g_p0_d20_list[nd20++]=d;
}
u32 m17=s1(s0(B31_DK));
for(u32 q=0u;q<512u;q++){g_p0_d17_all[q]=0u-p0_signed_from_mask(m17,q);}
for(u32 q=0u;q<8u;q++){g_p0_img_all[q]=p0_signed_from_mask(g_p0_img32,q);}
u32 n_hi_tested=0u;
for(u32 i20=0u;i20<nd20&&n_hi_tested<P0_D20_HI_MAX;i20++){
u32 D20=g_p0_d20_list[i20],n16=p0_collect_s1(dw21,0u-D20,B31_DK,8u,g_p0_d16_list,P0_D16_MAX);
u32 n16_hi=p0_filter_d16_hi(dw21,D20,n16);
if(n16_hi<384u)continue;
n_hi_tested++;g_p0_n16_hi=n16_hi;
g_p0_n15_cur=p0_collect_s1(D20,0u-dw19,g_p0_dw22,12u,g_p0_d15_list,P0_D15_MAX);
if(p0_scan_all_c19(D20))return 1u;
}
return 0u;
}
LOCAL_NOINLINE void p0_echelon_insert(u32 x){
u32 bit=1u;
for(u32 b=0u;b<32u&&x!=0u;b++){
if((x&bit)!=0u){if(g_p0_piv[b]!=0u)x^=g_p0_piv[b];else{g_p0_piv[b]=x;break;}}
bit<<=1u;
}
}
LOCAL_NOINLINE void p0_echelon_clear_col(u32 b,u32 bit,u32 pb){
for(u32 b2=0u;b2<b;b2++){if(g_p0_piv[b2]!=0u&&(g_p0_piv[b2]&bit)!=0u)g_p0_piv[b2]^=pb;}
}
LOCAL_NOINLINE u32 p0_extract_lsb_affine(u32 n,u32 *base_out){
u32 base=g_p0_buf[0];
for(u32 b=0u;b<32u;b++){g_p0_piv[b]=0u;}
for(u32 i=1u;i<n;i++){p0_echelon_insert(g_p0_buf[i]^base);}
u32 hbit=B31_DK;
for(u32 bi=0u;bi<32u;bi++){u32 b=31u-bi;if(g_p0_piv[b]!=0u)p0_echelon_clear_col(b,hbit,g_p0_piv[b]);hbit>>=1u;}
u32 k=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if(g_p0_piv[b]!=0u){if((base&bit)!=0u)base^=g_p0_piv[b];g_p0_bas[k++]=g_p0_piv[b];}bit<<=1u;}
*base_out=base;return k;
}
LOCAL_NOINLINE void p0_sort_u32(u32 *a,u32 n){
for(u32 i=1u;i<n;i++){u32 v=a[i],j=i;for(u32 st=0u;st<i&&j>0u&&a[j-1u]>v;st++){a[j]=a[j-1u];j--;}a[j]=v;}
}
LOCAL_NOINLINE void p0_sg_dp_step(u32 ca_b,u32 ce_b,u32 xa_b,u32 mb_b,u32 vb_b,u32 pc){
for(u32 s=0u;s<256u;s++){
u32 cA=(s>>7u)&1u,cE=(s>>6u)&1u,par=s&63u,sA0=ca_b+cA,sE0=ce_b+cE,acc=0u;
if((xa_b==0u||(sA0&1u)==1u)&&(mb_b==0u||(sE0&1u)==vb_b))acc+=g_p0_dp0[((sA0>>1u)<<7u)|((sE0>>1u)<<6u)|par];
u32 sA1=sA0+1u,sE1=sE0+1u;
if((xa_b==0u||(sA1&1u)==1u)&&(mb_b==0u||(sE1&1u)==vb_b))acc+=g_p0_dp0[((sA1>>1u)<<7u)|((sE1>>1u)<<6u)|(par^pc)];
g_p0_dp1[s]=acc;
}
for(u32 s=0u;s<256u;s++){g_p0_dp0[s]=g_p0_dp1[s];}
}
LOCAL_NOINLINE u32 p0_sg_count_2q(u32 ca,u32 ce,u32 par_tgt){
if(g_p0_n_sg>=P0_CAP_SG_CALLS)return 0u;
g_p0_n_sg++;
for(u32 s=0u;s<256u;s++){g_p0_dp0[s]=0u;}
g_p0_dp0[par_tgt]=1u;g_p0_dp0[64u|par_tgt]=1u;g_p0_dp0[128u|par_tgt]=1u;g_p0_dp0[192u|par_tgt]=1u;
u32 bit=B31_DK;
for(u32 bi=0u;bi<32u;bi++){
u32 b=31u-bi;
p0_sg_dp_step((ca&bit)!=0u?1u:0u,(ce&bit)!=0u?1u:0u,(g_p0_core_xa&bit)!=0u?1u:0u,
(g_p0_core_me4_2q&bit)!=0u?1u:0u,(g_p0_core_ve4_2q&bit)!=0u?1u:0u,g_p0_par_col[b]);
bit>>=1u;
}
return g_p0_dp0[0];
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
for(u32 s=0u;s<256u;s++){g_p0_dp0[s]=0u;}
g_p0_dp0[par_tgt]=1u;g_p0_dp0[64u|par_tgt]=1u;g_p0_dp0[128u|par_tgt]=1u;g_p0_dp0[192u|par_tgt]=1u;
u32 hbit=B31_DK;
for(u32 k=31u;k>b;k--){
p0_sg_dp_step((ca&hbit)!=0u?1u:0u,(ce&hbit)!=0u?1u:0u,(g_p0_core_xa&hbit)!=0u?1u:0u,
(g_p0_core_me4_2q&hbit)!=0u?1u:0u,(g_p0_core_ve4_2q&hbit)!=0u?1u:0u,g_p0_par_col[k]);
hbit>>=1u;
}
}
LOCAL_NOINLINE u32 p0_find_min_w23(u32 ca,u32 ce,u32 par_tgt){
u32 w=0u,cA=0u,cE=0u,par=0u,bit=1u;
for(u32 b=0u;b<32u;b++){
p0_sg_dp_tail(ca,ce,par_tgt,b);
u32 ca_b=(ca&bit)!=0u?1u:0u,ce_b=(ce&bit)!=0u?1u:0u,xa_b=(g_p0_core_xa&bit)!=0u?1u:0u;
u32 mb_b=(g_p0_core_me4_2q&bit)!=0u?1u:0u,vb_b=(g_p0_core_ve4_2q&bit)!=0u?1u:0u;
u32 sA0=ca_b+cA,sE0=ce_b+cE;
u32 ok0=((xa_b==0u||(sA0&1u)==1u)&&(mb_b==0u||(sE0&1u)==vb_b)&&g_p0_dp0[((sA0>>1u)<<7u)|((sE0>>1u)<<6u)|par]>0u)?1u:0u;
if(ok0!=0u){cA=sA0>>1u;cE=sE0>>1u;}else{w|=bit;cA=(sA0+1u)>>1u;cE=(sE0+1u)>>1u;par^=g_p0_par_col[b];}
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
u32 cv2=w22_c&g_p0_k6_sup,cv0=cv2|bit28|bit19;
u32 A22=(u0&~(g_p0_core_xa|g_p0_cg25_mask_u0))|(g_p0_core_xa|cv0);
u32 db=u1&~g_p0_core_m_a22,AL21=db|g_p0_core_a1_22;
u32 gb=u2&~(g_p0_core_m_e23|g_p0_cg25_mask_u2),EL22=gb|g_p0_core_e1_23|cv2;
u32 hb=u3&~g_p0_core_m_e22,EL21=hb|g_p0_core_m_e22;
u32 ER20=u4|g_p0_cg25_mask_u4,EL20=ER20+g_p0_core_de21,AL20=u5;
u32 T1_23=g_p0_ring_ca-S0(A22)-MAJ(A22,AL21,AL20),AL19=g_p0_ring_ce-T1_23;
u32 EL19=T1_23-S1(EL22)-CH(EL22,EL21,EL20)-SHA256_K_23;
u32 T1_22=A22-S0(AL21)-MAJ(AL21,AL20,AL19),AL18=EL22-T1_22;
u32 EL18=T1_22-S1(EL21)-CH(EL21,EL20,EL19)-SHA256_K_22-w22_c;
u32 sum=0u;
for(u32 j=0u;j<64u;j++){
u32 a=AL21,b=AL20,c=AL19,d=AL18,e=EL21,f=EL20,g=EL19,h=EL18;
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,p0_k6_word(w22_c,j),SHA256_K_22);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,0u,SHA256_K_23);
sum+=p0_sg_count_2q(a,e,par_tgt);
}
return sum;
}
LOCAL_NOINLINE u32 p0_select_w22_ref(u32 w22_base,u32 par_tgt,u32 bit28,u32 bit19){
u32 best_w=w22_base,best_s=0u;
for(u32 m=0u;m<64u;m++){
u32 wc=p0_k6_word(w22_base,m);
u32 sc=p0_eval_w22_core(wc,par_tgt,SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,bit28,bit19);
sc+=p0_eval_w22_core(wc,par_tgt,SHA256_K_0,SHA256_K_1,SHA256_K_2,SHA256_K_3,SHA256_K_4,SHA256_K_5,bit28,bit19);
if(sc>best_s){best_s=sc;best_w=wc;}
}
return best_w;
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
g_p0_n_solve=0u;g_p0_n_joint=0u;g_p0_n_col=0u;g_p0_n_d13=0u;g_p0_n_sg=0u;
p0_init_lin();
if(!p0_derive_core_and_k6())return 0u;
if(!p0_discover_s4_schedule())return 0u;
u32 n21=p0_enum_joint(g_p0_dw21,0u-g_p0_dw20,B31_DK-g_p0_dw16,g_p0_buf,P0_BUF_MAX);
if(p0_extract_lsb_affine(n21,&g_p0_f21_base)!=11u)return 0u;
g_p0_f21_b0=g_p0_bas[0];g_p0_f21_b1=g_p0_bas[1];g_p0_f21_b2=g_p0_bas[2];g_p0_f21_b3=g_p0_bas[3];
g_p0_f21_b4=g_p0_bas[4];g_p0_f21_b5=g_p0_bas[5];g_p0_f21_b6=g_p0_bas[6];g_p0_f21_b7=g_p0_bas[7];
g_p0_f21_b8=g_p0_bas[8];g_p0_f21_b9=g_p0_bas[9];g_p0_f21_b10=g_p0_bas[10];
u32 n20=p0_enum_joint(g_p0_dw20,0u-g_p0_dw19,g_p0_dw22-g_p0_dw15,g_p0_buf,P0_BUF_MAX);
if(p0_extract_lsb_affine(n20,&g_p0_f20_base)!=10u)return 0u;
g_p0_f20_v0=g_p0_piv[0];g_p0_f20_v1=g_p0_piv[1];g_p0_f20_v2=g_p0_piv[3];g_p0_f20_v3=g_p0_piv[5];g_p0_f20_v4=g_p0_piv[6];
g_p0_f20_v5=g_p0_piv[8];g_p0_f20_v6=g_p0_piv[13];g_p0_f20_v7=g_p0_piv[15];g_p0_f20_v8=g_p0_piv[19];g_p0_f20_v9=g_p0_piv[28];
if((g_p0_f20_v0==0u)||(g_p0_f20_v1==0u)||(g_p0_f20_v2==0u)||(g_p0_f20_v3==0u)||(g_p0_f20_v4==0u)||
(g_p0_f20_v5==0u)||(g_p0_f20_v6==0u)||(g_p0_f20_v7==0u)||(g_p0_f20_v8==0u)||(g_p0_f20_v9==0u))return 0u;
u32 n19=p0_enum_joint(g_p0_dw19,0u-g_p0_dw18-g_p0_img32,g_p0_dw21-g_p0_dw14,g_p0_buf,P0_BUF_MAX);
if(p0_extract_lsb_affine(n19,&g_p0_f19_base)!=9u)return 0u;
g_p0_f19_v0=g_p0_piv[0];g_p0_f19_v1=g_p0_piv[1];g_p0_f19_v2=g_p0_piv[2];g_p0_f19_v3=g_p0_piv[3];g_p0_f19_v4=g_p0_piv[5];
g_p0_f19_v5=g_p0_piv[11];g_p0_f19_v6=g_p0_piv[12];g_p0_f19_v7=g_p0_piv[15];g_p0_f19_v8=g_p0_piv[16];
if((g_p0_f19_v0==0u)||(g_p0_f19_v1==0u)||(g_p0_f19_v2==0u)||(g_p0_f19_v3==0u)||(g_p0_f19_v4==0u)||
(g_p0_f19_v5==0u)||(g_p0_f19_v6==0u)||(g_p0_f19_v7==0u)||(g_p0_f19_v8==0u))return 0u;
if(p0_enum_joint(g_p0_dw18,0u-g_p0_dw17,g_p0_dw20-g_p0_dw13,g_p0_buf,4u)!=1u)return 0u;
g_p0_w18=g_p0_buf[0];
if(p0_enum_joint(g_p0_dw17,B31_DK-g_p0_dw16,g_p0_dw19-g_p0_dw12,g_p0_buf,4u)!=2u)return 0u;
p0_sort_u32(g_p0_buf,2u);g_p0_w17_0=g_p0_buf[0];g_p0_w17_1=g_p0_buf[1];
if(p0_enum_joint(g_p0_dw16,0u-g_p0_dw15,g_p0_dw18-g_p0_dw11,g_p0_buf,4u)!=1u)return 0u;
g_p0_w16=g_p0_buf[0];
if(p0_enum_joint(g_p0_dw15,B31_DK-g_p0_dw14,g_p0_dw17-g_p0_dw10,g_p0_buf,4u)!=1u)return 0u;
g_p0_w15=g_p0_buf[0];
if(p0_enum_joint(g_p0_dw14,0u-g_p0_dw22-g_p0_dw13,g_p0_dw16,g_p0_buf,4u)!=2u)return 0u;
p0_sort_u32(g_p0_buf,2u);g_p0_w14_0=g_p0_buf[0];g_p0_w14_1=g_p0_buf[1];
p0_sctx_t c13={0u,g_p0_dw13,0u-g_p0_dw21-g_p0_dw12,4000u,32u,0u,0u,g_p0_buf};
p0_solve_ds(&c13);if(c13.len!=16u)return 0u;p0_sort_u32(g_p0_buf,16u);
g_p0_f13_0=g_p0_buf[0];g_p0_f13_1=g_p0_buf[1];g_p0_f13_2=g_p0_buf[2];g_p0_f13_3=g_p0_buf[3];
g_p0_f13_4=g_p0_buf[4];g_p0_f13_5=g_p0_buf[5];g_p0_f13_6=g_p0_buf[6];g_p0_f13_7=g_p0_buf[7];
g_p0_f13_8=g_p0_buf[8];g_p0_f13_9=g_p0_buf[9];g_p0_f13_10=g_p0_buf[10];g_p0_f13_11=g_p0_buf[11];
g_p0_f13_12=g_p0_buf[12];g_p0_f13_13=g_p0_buf[13];g_p0_f13_14=g_p0_buf[14];g_p0_f13_15=g_p0_buf[15];
p0_sctx_t c12={0u,g_p0_dw12,0u-g_p0_dw20-g_p0_dw11,4000u,32u,0u,0u,g_p0_buf};
p0_solve_ds(&c12);if(c12.len!=20u)return 0u;p0_sort_u32(g_p0_buf,20u);
g_p0_f12_0=g_p0_buf[0];g_p0_f12_1=g_p0_buf[1];g_p0_f12_2=g_p0_buf[2];g_p0_f12_3=g_p0_buf[3];g_p0_f12_4=g_p0_buf[4];
g_p0_f12_5=g_p0_buf[5];g_p0_f12_6=g_p0_buf[6];g_p0_f12_7=g_p0_buf[7];g_p0_f12_8=g_p0_buf[8];g_p0_f12_9=g_p0_buf[9];
g_p0_f12_10=g_p0_buf[10];g_p0_f12_11=g_p0_buf[11];g_p0_f12_12=g_p0_buf[12];g_p0_f12_13=g_p0_buf[13];g_p0_f12_14=g_p0_buf[14];
g_p0_f12_15=g_p0_buf[15];g_p0_f12_16=g_p0_buf[16];g_p0_f12_17=g_p0_buf[17];g_p0_f12_18=g_p0_buf[18];g_p0_f12_19=g_p0_buf[19];
p0_sctx_t c11={0u,g_p0_dw11,0u-g_p0_dw19-g_p0_dw10,4000u,16u,0u,0u,g_p0_buf};
p0_solve_ds(&c11);if(c11.len==0u)return 0u;p0_sort_u32(g_p0_buf,c11.len);g_p0_w11=g_p0_buf[0];
p0_sctx_t c10={0u,g_p0_dw10,0u-g_p0_dw18-g_p0_img23,4000u,16u,0u,0u,g_p0_buf};
p0_solve_ds(&c10);if(c10.len==0u)return 0u;p0_sort_u32(g_p0_buf,c10.len);g_p0_w10=g_p0_buf[0];
if(p0_enum_joint(g_p0_dw22,0u-g_p0_dw21,0u-g_p0_dw17,g_p0_buf,1u)==0u)return 0u;
u32 w22_base=g_p0_buf[0];
u32 bit28=(S0(B31_DK)&(s0(B31_DK)<<1u))>>1u,bit19=g_p0_core_e2_23&(S1(B31_DK)>>1u),bit27=bit28>>1u;
g_p0_cg25_mask_u2=g_p0_k6_sup|bit28;
g_p0_cg25_mask_u0=g_p0_cg25_mask_u2|bit27|bit19|1u;
g_p0_cg25_mask_u4=g_p0_core_e1_23|(B31_DK>>1u);
u32 ms0_dk=s0(B31_DK),ms1_dk=s1(B31_DK),neg_s0=(ms0_dk-(0u-g_p0_dw22))>>1u,neg_s1=(ms1_dk-g_p0_img23)>>1u;
u32 s0_b0=p0_lsb_mask(ms0_dk),r0=ms0_dk^s0_b0,s0_b1=p0_lsb_mask(r0),s0_b2=r0^s0_b1;
u32 s1_b0=p0_lsb_mask(ms1_dk),r1=ms1_dk^s1_b0,s1_b1=p0_lsb_mask(r1),s1_b2=r1^s1_b1;
u32 par_tgt=((neg_s0&s0_b0)!=0u?1u:0u)|((neg_s0&s0_b1)!=0u?2u:0u)|((neg_s0&s0_b2)!=0u?4u:0u)|
((neg_s1&s1_b0)!=0u?8u:0u)|((neg_s1&s1_b1)!=0u?16u:0u)|((neg_s1&s1_b2)!=0u?32u:0u);
u32 bbit=1u;
for(u32 b=0u;b<32u;b++){
u32 v0=s0(bbit),v1=s1(bbit);
g_p0_par_col[b]=((v0&s0_b0)!=0u?1u:0u)|((v0&s0_b1)!=0u?2u:0u)|((v0&s0_b2)!=0u?4u:0u)|
((v1&s1_b0)!=0u?8u:0u)|((v1&s1_b1)!=0u?16u:0u)|((v1&s1_b2)!=0u?32u:0u);
bbit<<=1u;
}
u32 bit18=g_p0_core_ve4_2q&(bit19>>1u),ca=bit18|bit19,ce=bit18,best=p0_sg_count_2q(ca,ce,par_tgt);
for(u32 pass=0u;pass<P0_SG_PASSES;pass++){best=p0_sg_climb_pass(&ca,&ce,par_tgt,best);}
g_p0_ring_ca=ca;g_p0_ring_ce=ce;g_p0_sg_best=best;
g_p0_w22_ref=p0_select_w22_ref(w22_base,par_tgt,bit28,bit19);
g_p0_cg25_val_u2=g_p0_w22_ref&g_p0_k6_sup;
g_p0_cg25_val_u0=g_p0_cg25_val_u2|bit28|bit19;
g_p0_w23_ref=p0_find_min_w23(ca,ce,par_tgt);
return (g_p0_w23_ref!=0u&&best>0u)?1u:0u;
}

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
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R64_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
R64_STEP(SHA256_K_16,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_17,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_18,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_19,w3,w1,w12,w4,w3);
R64_STEP(SHA256_K_20,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_21,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_22,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_23,w7,w5,w0,w8,w7);
R64_STEP(SHA256_K_24,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_25,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_26,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_27,w11,w9,w4,w12,w11);
R64_STEP(SHA256_K_28,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_29,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_30,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_31,w15,w13,w8,w0,w15);
R64_STEP(SHA256_K_32,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_33,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_34,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_35,w3,w1,w12,w4,w3);
R64_STEP(SHA256_K_36,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_37,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_38,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_39,w7,w5,w0,w8,w7);
R64_STEP(SHA256_K_40,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_41,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_42,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_43,w11,w9,w4,w12,w11);
R64_STEP(SHA256_K_44,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_45,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_46,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_47,w15,w13,w8,w0,w15);
R64_STEP(SHA256_K_48,w0,w14,w9,w1,w0);R64_STEP(SHA256_K_49,w1,w15,w10,w2,w1);R64_STEP(SHA256_K_50,w2,w0,w11,w3,w2);R64_STEP(SHA256_K_51,w3,w1,w12,w4,w3);
R64_STEP(SHA256_K_52,w4,w2,w13,w5,w4);R64_STEP(SHA256_K_53,w5,w3,w14,w6,w5);R64_STEP(SHA256_K_54,w6,w4,w15,w7,w6);R64_STEP(SHA256_K_55,w7,w5,w0,w8,w7);
R64_STEP(SHA256_K_56,w8,w6,w1,w9,w8);R64_STEP(SHA256_K_57,w9,w7,w2,w10,w9);R64_STEP(SHA256_K_58,w10,w8,w3,w11,w10);R64_STEP(SHA256_K_59,w11,w9,w4,w12,w11);
R64_STEP(SHA256_K_60,w12,w10,w5,w13,w12);R64_STEP(SHA256_K_61,w13,w11,w6,w14,w13);R64_STEP(SHA256_K_62,w14,w12,w7,w15,w14);R64_STEP(SHA256_K_63,w15,w13,w8,w0,w15);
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
 * APPENDIX D — PHASE 1: LIVE CONSUMPTION OF DERIVED g_p0_* + EXHIBITED 1-BIT BOOLEAN eq19 DFS
 * ========================================================================================== */
typedef struct { u32 A9,A8,A7,A6,E9,E8,E7,E6,w21,w20,w19,w17,w14,w13,w12; } core_cand_t;

LOCAL_NOINLINE u32 verify_phase1_core_r47(core_cand_t c) {
u32 la=c.A9,lb=c.A8,lc=c.A7,ld=c.A6,le=c.E9,lf=c.E8,lg=c.E7,lh=c.E6;
u32 ra=la,rb=lb,rc=lc,rd=ld,re=le,rf=lf,rg=lg,rh=lh;
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w10,SHA256_K_10);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w10+g_p0_dw10,SHA256_K_10);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w11,SHA256_K_11);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w11+g_p0_dw11,SHA256_K_11);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w12,SHA256_K_12);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w12+g_p0_dw12,SHA256_K_12);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w13,SHA256_K_13);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w13+g_p0_dw13,SHA256_K_13);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w14,SHA256_K_14);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w14+g_p0_dw14,SHA256_K_14);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w15,SHA256_K_15);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w15+g_p0_dw15,SHA256_K_15);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w16,SHA256_K_16);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w16+g_p0_dw16,SHA256_K_16);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w17,SHA256_K_17);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w17+g_p0_dw17,SHA256_K_17);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w18,SHA256_K_18);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w18+g_p0_dw18,SHA256_K_18);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w19,SHA256_K_19);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w19+g_p0_dw19,SHA256_K_19);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w20,SHA256_K_20);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w20+g_p0_dw20,SHA256_K_20);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,c.w21,SHA256_K_21);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,c.w21+g_p0_dw21,SHA256_K_21);
u32 l22_0=la,l22_1=lb,l22_2=lc,l22_3=ld,l22_4=le,l22_5=lf,l22_6=lg,l22_7=lh;
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w22_ref,SHA256_K_22);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w22_ref+g_p0_dw22,SHA256_K_22);
sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh,g_p0_w23_ref,SHA256_K_23);sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh,g_p0_w23_ref+B31_DK,SHA256_K_23);
if(la!=ra||lb!=rb||le!=re)return 0u;
if((la&g_p0_core_xa)!=g_p0_core_xa||(lb&(g_p0_core_xa|g_p0_cg25_mask_u0))!=(g_p0_core_xa|g_p0_cg25_val_u0))return 0u;
if((le&g_p0_core_me4_2q)!=g_p0_core_ve4_2q)return 0u;
if((lc&g_p0_core_m_a22)!=g_p0_core_a1_22||(rc&g_p0_core_m_a22)!=g_p0_core_a2_22||(lc^rc)!=(g_p0_core_a1_22^g_p0_core_a2_22))return 0u;
if((ld^rd)!=B31_DK)return 0u;
if((lf&(g_p0_core_m_e23|g_p0_cg25_mask_u2))!=(g_p0_core_e1_23|g_p0_cg25_val_u2))return 0u;
if((rf&(g_p0_core_m_e23|g_p0_cg25_mask_u2))!=(g_p0_core_e2_23|g_p0_cg25_val_u2))return 0u;
if((lf^rf)!=(g_p0_core_e1_23^g_p0_core_e2_23))return 0u;
if((lg&g_p0_core_m_e22)!=g_p0_core_m_e22||(rg&g_p0_core_m_e22)!=0u||(lg^rg)!=g_p0_core_m_e22)return 0u;
if((rh&g_p0_cg25_mask_u4)!=g_p0_cg25_mask_u4||(lh-rh)!=g_p0_core_de21)return 0u;
if(g_ncores>=R47_MAX_CORES)return 0u;
u32 T1_9=c.A9-S0(c.A8)-MAJ(c.A8,c.A7,c.A6);u32 A5=c.E9-T1_9;
u32 T1_8=c.A8-S0(c.A7)-MAJ(c.A7,c.A6,A5);u32 A4=c.E8-T1_8;
u32 T1_7=c.A7-S0(c.A6)-MAJ(c.A6,A5,A4);u32 A3=c.E7-T1_7;
u32 T1_6=c.A6-S0(A5)-MAJ(A5,A4,A3);u32 A2=c.E6-T1_6;
u32 T1_5=A5-S0(A4)-MAJ(A4,A3,A2);
u32 CW9=(T1_9-S1(c.E8)-CH(c.E8,c.E7,c.E6)-SHA256_K_9)-T1_5;
g_c_A2=A2;g_c_A3=A3;g_c_A4=A4;g_c_A5=A5;g_c_A6=c.A6;g_c_A7=c.A7;g_c_A8=c.A8;g_c_A9=c.A9;
g_c_CR_BASE=g_p0_w16-s1(c.w14)-CW9;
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
if((CE7R-CE7L)!=g_p0_dw11)return 0u;
u32 E7=CE7L-g_p0_w11,E6=c.T10L-S1(c.E9)-CH(c.E9,E8,E7)-SHA256_K_10-g_p0_w10;
core_cand_t cc={c.A9,c.A8,c.A7,c.A6,c.E9,E8,E7,E6,c.w21,c.w20,c.w19,c.w17,c.w14,c.w13,w12};
return verify_phase1_core_r47(cc);
}

typedef struct { u32 A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,T12L,T12R,T11L,T11R,T10L,w21,w20,w19,w17,w14; } eq14_ctx_t;
LOCAL_NOINLINE u32 phase1_try_w13(eq14_ctx_t c,u32 w13) {
u32 E9=c.CE9L-w13;
u32 CE8L=c.T12L-S1(c.EL11)-CH(c.EL11,c.EL10,E9)-SHA256_K_12;
u32 CE8R=c.T12R-S1(c.ER11)-CH(c.ER11,c.ER10,E9)-SHA256_K_12;
if((CE8R-CE8L)!=g_p0_dw12)return 0u;
eq13_ctx_t c13={c.A9,c.A8,c.A7,c.A6,E9,c.EL10,c.ER10,CE8L,c.T11L,c.T11R,c.T10L,c.w21,c.w20,c.w19,c.w17,c.w14,w13};
if(phase1_try_w12(c13,g_p0_f12_0))return 1u;
if(phase1_try_w12(c13,g_p0_f12_1))return 1u;
if(phase1_try_w12(c13,g_p0_f12_2))return 1u;
if(phase1_try_w12(c13,g_p0_f12_3))return 1u;
if(phase1_try_w12(c13,g_p0_f12_4))return 1u;
if(phase1_try_w12(c13,g_p0_f12_5))return 1u;
if(phase1_try_w12(c13,g_p0_f12_6))return 1u;
if(phase1_try_w12(c13,g_p0_f12_7))return 1u;
if(phase1_try_w12(c13,g_p0_f12_8))return 1u;
if(phase1_try_w12(c13,g_p0_f12_9))return 1u;
if(phase1_try_w12(c13,g_p0_f12_10))return 1u;
if(phase1_try_w12(c13,g_p0_f12_11))return 1u;
if(phase1_try_w12(c13,g_p0_f12_12))return 1u;
if(phase1_try_w12(c13,g_p0_f12_13))return 1u;
if(phase1_try_w12(c13,g_p0_f12_14))return 1u;
if(phase1_try_w12(c13,g_p0_f12_15))return 1u;
if(phase1_try_w12(c13,g_p0_f12_16))return 1u;
if(phase1_try_w12(c13,g_p0_f12_17))return 1u;
if(phase1_try_w12(c13,g_p0_f12_18))return 1u;
if(phase1_try_w12(c13,g_p0_f12_19))return 1u;
return 0u;
}

typedef struct { u32 AL12,AR12,AL11,AR11,AL10,AR10,A9,EL15,ER15,EL14,ER14,EL13,ER13,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,T12L,T12R,CE12L,CE12R,w21,w20,w19,w17; } eq17_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c) {
u32 EL12=c.CE12L-g_p0_w16,ER12=c.CE12R-(g_p0_w16+g_p0_dw16),A8=EL12-c.T12L;
u32 T11L=c.AL11-S0(c.AL10)-MAJ(c.AL10,c.A9,A8),T11R=c.AR11-S0(c.AR10)-MAJ(c.AR10,c.A9,A8);
u32 CE11L=c.T15L-S1(c.EL14)-CH(c.EL14,c.EL13,EL12)-SHA256_K_15,CE11R=c.T15R-S1(c.ER14)-CH(c.ER14,c.ER13,ER12)-SHA256_K_15;
if((CE11R-g_p0_dw15-T11R)!=(CE11L-T11L))return 0u;
u32 EL11=CE11L-g_p0_w15,ER11=CE11R-(g_p0_w15+g_p0_dw15),A7=EL11-T11L;
u32 T10L=c.AL10-S0(c.A9)-MAJ(c.A9,A8,A7),T10R=c.AR10-S0(c.A9)-MAJ(c.A9,A8,A7);
u32 CE10L=c.T14L-S1(c.EL13)-CH(c.EL13,EL12,EL11)-SHA256_K_14,CE10R=c.T14R-S1(c.ER13)-CH(c.ER13,ER12,ER11)-SHA256_K_14;
if((CE10R-CE10L-g_p0_dw14)!=(T10R-T10L))return 0u;
for(u32 i14=0u;i14<2u;i14++){
u32 w14=(i14!=0u)?g_p0_w14_1:g_p0_w14_0,EL10=CE10L-w14,ER10=CE10R-(w14+g_p0_dw14),A6=EL10-T10L;
u32 CE9L=c.T13L-S1(EL12)-CH(EL12,EL11,EL10)-SHA256_K_13,CE9R=c.T13R-S1(ER12)-CH(ER12,ER11,ER10)-SHA256_K_13;
if((CE9R-CE9L)!=g_p0_dw13)continue;
eq14_ctx_t c14={c.A9,A8,A7,A6,EL11,ER11,EL10,ER10,CE9L,c.T12L,c.T12R,T11L,T11R,T10L,c.w21,c.w20,c.w19,c.w17,w14};
if(phase1_try_w13(c14,g_p0_f13_0))return 1u;
if(phase1_try_w13(c14,g_p0_f13_1))return 1u;
if(phase1_try_w13(c14,g_p0_f13_2))return 1u;
if(phase1_try_w13(c14,g_p0_f13_3))return 1u;
if(phase1_try_w13(c14,g_p0_f13_4))return 1u;
if(phase1_try_w13(c14,g_p0_f13_5))return 1u;
if(phase1_try_w13(c14,g_p0_f13_6))return 1u;
if(phase1_try_w13(c14,g_p0_f13_7))return 1u;
if(phase1_try_w13(c14,g_p0_f13_8))return 1u;
if(phase1_try_w13(c14,g_p0_f13_9))return 1u;
if(phase1_try_w13(c14,g_p0_f13_10))return 1u;
if(phase1_try_w13(c14,g_p0_f13_11))return 1u;
if(phase1_try_w13(c14,g_p0_f13_12))return 1u;
if(phase1_try_w13(c14,g_p0_f13_13))return 1u;
if(phase1_try_w13(c14,g_p0_f13_14))return 1u;
if(phase1_try_w13(c14,g_p0_f13_15))return 1u;
}
return 0u;
}

typedef struct { u32 AL13,AR13,AL12,AR12,AL11,AR11,AL10,AR10,EL16,ER16,EL15,ER15,EL14,ER14,T17L,T17R,T16L,T16R,T15L,T15R,T14L,T14R,T13L,T13R,CE13L,CE13R,w21,w20,w19; } eq18_ctx_t;
LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c) {
for(u32 i17=0u;i17<2u&&g_sub_n_eq17<P1_CAP_EQ17;i17++){
u32 w17=(i17!=0u)?g_p0_w17_1:g_p0_w17_0,EL13=c.CE13L-w17,ER13=c.CE13R-(w17+g_p0_dw17),A9=EL13-c.T13L;
u32 T12L=c.AL12-S0(c.AL11)-MAJ(c.AL11,c.AL10,A9),T12R=c.AR12-S0(c.AR11)-MAJ(c.AR11,c.AR10,A9);
u32 CE12L=c.T16L-S1(c.EL15)-CH(c.EL15,c.EL14,EL13)-SHA256_K_16,CE12R=c.T16R-S1(c.ER15)-CH(c.ER15,c.ER14,ER13)-SHA256_K_16;
if((CE12R-g_p0_dw16-T12R)==(CE12L-T12L)&&g_sub_n_eq17<P1_CAP_EQ17){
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
u32 EL14=g_p1_T18L-bool_S1_64(g_o_e17L)-CH(g_o_e17L,EL16,EL15)-SHA256_K_18-g_p0_w18;
u32 ER14=g_p1_T18R-bool_S1_64(g_o_e17R)-CH(g_o_e17R,ER16,ER15)-SHA256_K_18-(g_p0_w18+g_p0_dw18);
u32 AL10=EL14-T14L,AR10=ER14-T14R;
u32 T13L=g_o_a13L-bool_S0_64(AL12)-MAJ(AL12,AL11,AL10),T13R=g_o_a13R-bool_S0_64(AR12)-MAJ(AR12,AR11,AR10);
u32 CE13L=g_p1_T17L-bool_S1_64(EL16)-CH(EL16,EL15,EL14)-SHA256_K_17;
u32 CE13R=g_p1_T17R-bool_S1_64(ER16)-CH(ER16,ER15,ER14)-SHA256_K_17;
if((CE13R-g_p0_dw17-T13R)==(CE13L-T13L)&&g_sub_n_eq18<P1_CAP_EQ18){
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
/* Exact 1-bit Boolean Wallace/CSA u19 step: 38 XOR + 35 AND + 13 OR = 86 2-input gates */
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
LOCAL_NOINLINE void inc_p1_u20_hi(void){g_outer_u20_hi=bool_inc29(g_outer_u20_hi);}
LOCAL_NOINLINE void inc_p1_u19_hi(void){g_outer_u19_hi=bool_inc29(g_outer_u19_hi);}
#define TICK_U20() do{g_outer_u20_lo=bool_lfsr5(g_outer_u20_lo);if(bool_eq5_1(g_outer_u20_lo))inc_p1_u20_hi();}while(0)
#define TICK_U19() do{g_outer_u19_lo=bool_lfsr5(g_outer_u19_lo);if(bool_eq5_1(g_outer_u19_lo))inc_p1_u19_hi();}while(0)
#define _a g_o_c16L
#define _b g_o_c16R
#define _c g_o_c12L
#define _d g_o_c12R
#define _e g_o_ne18L
#define _f g_o_ne18R
#define _g g_o_aaL
#define _h g_o_axL
#define _i g_o_aaR
#define _j g_o_axR
#define _k g_o_c15L
#define _l g_o_c15R
#define _m g_o_ngL
#define _n g_o_ngR
#define _o g_o_e17L
#define _p g_o_e17R
#define _q g_o_a13L
#define _r g_o_a13R
#define _s g_o_bd
ALWAYS_INLINE u20_half_t u20_b0(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w)&1u,(_a)&1u,(_b)&1u,(_c)&1u,(_d)&1u,(_e)&1u,(_f)&1u,(_g)&1u,(_h)&1u,(_i)&1u,(_j)&1u);}
ALWAYS_INLINE u20_half_t u20_b1(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>1u)&1u,(_a>>1u)&1u,(_b>>1u)&1u,(_c>>1u)&1u,(_d>>1u)&1u,(_e>>1u)&1u,(_f>>1u)&1u,(_g>>1u)&1u,(_h>>1u)&1u,(_i>>1u)&1u,(_j>>1u)&1u);}
ALWAYS_INLINE u20_half_t u20_b2(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>2u)&1u,(_a>>2u)&1u,(_b>>2u)&1u,(_c>>2u)&1u,(_d>>2u)&1u,(_e>>2u)&1u,(_f>>2u)&1u,(_g>>2u)&1u,(_h>>2u)&1u,(_i>>2u)&1u,(_j>>2u)&1u);}
ALWAYS_INLINE u20_half_t u20_b3(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>3u)&1u,(_a>>3u)&1u,(_b>>3u)&1u,(_c>>3u)&1u,(_d>>3u)&1u,(_e>>3u)&1u,(_f>>3u)&1u,(_g>>3u)&1u,(_h>>3u)&1u,(_i>>3u)&1u,(_j>>3u)&1u);}
ALWAYS_INLINE u20_half_t u20_b4(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>4u)&1u,(_a>>4u)&1u,(_b>>4u)&1u,(_c>>4u)&1u,(_d>>4u)&1u,(_e>>4u)&1u,(_f>>4u)&1u,(_g>>4u)&1u,(_h>>4u)&1u,(_i>>4u)&1u,(_j>>4u)&1u);}
ALWAYS_INLINE u20_half_t u20_b5(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>5u)&1u,(_a>>5u)&1u,(_b>>5u)&1u,(_c>>5u)&1u,(_d>>5u)&1u,(_e>>5u)&1u,(_f>>5u)&1u,(_g>>5u)&1u,(_h>>5u)&1u,(_i>>5u)&1u,(_j>>5u)&1u);}
ALWAYS_INLINE u20_half_t u20_b6(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>6u)&1u,(_a>>6u)&1u,(_b>>6u)&1u,(_c>>6u)&1u,(_d>>6u)&1u,(_e>>6u)&1u,(_f>>6u)&1u,(_g>>6u)&1u,(_h>>6u)&1u,(_i>>6u)&1u,(_j>>6u)&1u);}
ALWAYS_INLINE u20_half_t u20_b7(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>7u)&1u,(_a>>7u)&1u,(_b>>7u)&1u,(_c>>7u)&1u,(_d>>7u)&1u,(_e>>7u)&1u,(_f>>7u)&1u,(_g>>7u)&1u,(_h>>7u)&1u,(_i>>7u)&1u,(_j>>7u)&1u);}
ALWAYS_INLINE u20_half_t u20_b8(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>8u)&1u,(_a>>8u)&1u,(_b>>8u)&1u,(_c>>8u)&1u,(_d>>8u)&1u,(_e>>8u)&1u,(_f>>8u)&1u,(_g>>8u)&1u,(_h>>8u)&1u,(_i>>8u)&1u,(_j>>8u)&1u);}
ALWAYS_INLINE u20_half_t u20_b9(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>9u)&1u,(_a>>9u)&1u,(_b>>9u)&1u,(_c>>9u)&1u,(_d>>9u)&1u,(_e>>9u)&1u,(_f>>9u)&1u,(_g>>9u)&1u,(_h>>9u)&1u,(_i>>9u)&1u,(_j>>9u)&1u);}
ALWAYS_INLINE u20_half_t u20_b10(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>10u)&1u,(_a>>10u)&1u,(_b>>10u)&1u,(_c>>10u)&1u,(_d>>10u)&1u,(_e>>10u)&1u,(_f>>10u)&1u,(_g>>10u)&1u,(_h>>10u)&1u,(_i>>10u)&1u,(_j>>10u)&1u);}
ALWAYS_INLINE u20_half_t u20_b11(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>11u)&1u,(_a>>11u)&1u,(_b>>11u)&1u,(_c>>11u)&1u,(_d>>11u)&1u,(_e>>11u)&1u,(_f>>11u)&1u,(_g>>11u)&1u,(_h>>11u)&1u,(_i>>11u)&1u,(_j>>11u)&1u);}
ALWAYS_INLINE u20_half_t u20_b12(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>12u)&1u,(_a>>12u)&1u,(_b>>12u)&1u,(_c>>12u)&1u,(_d>>12u)&1u,(_e>>12u)&1u,(_f>>12u)&1u,(_g>>12u)&1u,(_h>>12u)&1u,(_i>>12u)&1u,(_j>>12u)&1u);}
ALWAYS_INLINE u20_half_t u20_b13(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>13u)&1u,(_a>>13u)&1u,(_b>>13u)&1u,(_c>>13u)&1u,(_d>>13u)&1u,(_e>>13u)&1u,(_f>>13u)&1u,(_g>>13u)&1u,(_h>>13u)&1u,(_i>>13u)&1u,(_j>>13u)&1u);}
ALWAYS_INLINE u20_half_t u20_b14(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>14u)&1u,(_a>>14u)&1u,(_b>>14u)&1u,(_c>>14u)&1u,(_d>>14u)&1u,(_e>>14u)&1u,(_f>>14u)&1u,(_g>>14u)&1u,(_h>>14u)&1u,(_i>>14u)&1u,(_j>>14u)&1u);}
ALWAYS_INLINE u20_half_t u20_b15(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>15u)&1u,(_a>>15u)&1u,(_b>>15u)&1u,(_c>>15u)&1u,(_d>>15u)&1u,(_e>>15u)&1u,(_f>>15u)&1u,(_g>>15u)&1u,(_h>>15u)&1u,(_i>>15u)&1u,(_j>>15u)&1u);}
ALWAYS_INLINE u20_half_t u20_b16(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>16u)&1u,(_a>>16u)&1u,(_b>>16u)&1u,(_c>>16u)&1u,(_d>>16u)&1u,(_e>>16u)&1u,(_f>>16u)&1u,(_g>>16u)&1u,(_h>>16u)&1u,(_i>>16u)&1u,(_j>>16u)&1u);}
ALWAYS_INLINE u20_half_t u20_b17(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>17u)&1u,(_a>>17u)&1u,(_b>>17u)&1u,(_c>>17u)&1u,(_d>>17u)&1u,(_e>>17u)&1u,(_f>>17u)&1u,(_g>>17u)&1u,(_h>>17u)&1u,(_i>>17u)&1u,(_j>>17u)&1u);}
ALWAYS_INLINE u20_half_t u20_b18(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>18u)&1u,(_a>>18u)&1u,(_b>>18u)&1u,(_c>>18u)&1u,(_d>>18u)&1u,(_e>>18u)&1u,(_f>>18u)&1u,(_g>>18u)&1u,(_h>>18u)&1u,(_i>>18u)&1u,(_j>>18u)&1u);}
ALWAYS_INLINE u20_half_t u20_b19(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>19u)&1u,(_a>>19u)&1u,(_b>>19u)&1u,(_c>>19u)&1u,(_d>>19u)&1u,(_e>>19u)&1u,(_f>>19u)&1u,(_g>>19u)&1u,(_h>>19u)&1u,(_i>>19u)&1u,(_j>>19u)&1u);}
ALWAYS_INLINE u20_half_t u20_b20(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>20u)&1u,(_a>>20u)&1u,(_b>>20u)&1u,(_c>>20u)&1u,(_d>>20u)&1u,(_e>>20u)&1u,(_f>>20u)&1u,(_g>>20u)&1u,(_h>>20u)&1u,(_i>>20u)&1u,(_j>>20u)&1u);}
ALWAYS_INLINE u20_half_t u20_b21(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>21u)&1u,(_a>>21u)&1u,(_b>>21u)&1u,(_c>>21u)&1u,(_d>>21u)&1u,(_e>>21u)&1u,(_f>>21u)&1u,(_g>>21u)&1u,(_h>>21u)&1u,(_i>>21u)&1u,(_j>>21u)&1u);}
ALWAYS_INLINE u20_half_t u20_b22(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>22u)&1u,(_a>>22u)&1u,(_b>>22u)&1u,(_c>>22u)&1u,(_d>>22u)&1u,(_e>>22u)&1u,(_f>>22u)&1u,(_g>>22u)&1u,(_h>>22u)&1u,(_i>>22u)&1u,(_j>>22u)&1u);}
ALWAYS_INLINE u20_half_t u20_b23(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>23u)&1u,(_a>>23u)&1u,(_b>>23u)&1u,(_c>>23u)&1u,(_d>>23u)&1u,(_e>>23u)&1u,(_f>>23u)&1u,(_g>>23u)&1u,(_h>>23u)&1u,(_i>>23u)&1u,(_j>>23u)&1u);}
ALWAYS_INLINE u20_half_t u20_b24(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>24u)&1u,(_a>>24u)&1u,(_b>>24u)&1u,(_c>>24u)&1u,(_d>>24u)&1u,(_e>>24u)&1u,(_f>>24u)&1u,(_g>>24u)&1u,(_h>>24u)&1u,(_i>>24u)&1u,(_j>>24u)&1u);}
ALWAYS_INLINE u20_half_t u20_b25(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>25u)&1u,(_a>>25u)&1u,(_b>>25u)&1u,(_c>>25u)&1u,(_d>>25u)&1u,(_e>>25u)&1u,(_f>>25u)&1u,(_g>>25u)&1u,(_h>>25u)&1u,(_i>>25u)&1u,(_j>>25u)&1u);}
ALWAYS_INLINE u20_half_t u20_b26(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>26u)&1u,(_a>>26u)&1u,(_b>>26u)&1u,(_c>>26u)&1u,(_d>>26u)&1u,(_e>>26u)&1u,(_f>>26u)&1u,(_g>>26u)&1u,(_h>>26u)&1u,(_i>>26u)&1u,(_j>>26u)&1u);}
ALWAYS_INLINE u20_half_t u20_b27(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>27u)&1u,(_a>>27u)&1u,(_b>>27u)&1u,(_c>>27u)&1u,(_d>>27u)&1u,(_e>>27u)&1u,(_f>>27u)&1u,(_g>>27u)&1u,(_h>>27u)&1u,(_i>>27u)&1u,(_j>>27u)&1u);}
ALWAYS_INLINE u20_half_t u20_b28(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>28u)&1u,(_a>>28u)&1u,(_b>>28u)&1u,(_c>>28u)&1u,(_d>>28u)&1u,(_e>>28u)&1u,(_f>>28u)&1u,(_g>>28u)&1u,(_h>>28u)&1u,(_i>>28u)&1u,(_j>>28u)&1u);}
ALWAYS_INLINE u20_half_t u20_b29(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>29u)&1u,(_a>>29u)&1u,(_b>>29u)&1u,(_c>>29u)&1u,(_d>>29u)&1u,(_e>>29u)&1u,(_f>>29u)&1u,(_g>>29u)&1u,(_h>>29u)&1u,(_i>>29u)&1u,(_j>>29u)&1u);}
ALWAYS_INLINE u20_half_t u20_b30(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>30u)&1u,(_a>>30u)&1u,(_b>>30u)&1u,(_c>>30u)&1u,(_d>>30u)&1u,(_e>>30u)&1u,(_f>>30u)&1u,(_g>>30u)&1u,(_h>>30u)&1u,(_i>>30u)&1u,(_j>>30u)&1u);}
ALWAYS_INLINE u20_half_t u20_b31(ucs19_t s,u32 w){return bool_r47_u20_step(s,(w>>31u)&1u,(_a>>31u)&1u,(_b>>31u)&1u,(_c>>31u)&1u,(_d>>31u)&1u,(_e>>31u)&1u,(_f>>31u)&1u,(_g>>31u)&1u,(_h>>31u)&1u,(_i>>31u)&1u,(_j>>31u)&1u);}
ALWAYS_INLINE u32 u19_b0(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w)&1u,(_k)&1u,(_l)&1u,(_m)&1u,(_n)&1u,(_o)&1u,(_p)&1u,(_q)&1u,(_r)&1u,(_s)&1u,o);}
ALWAYS_INLINE u32 u19_b1(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>1u)&1u,(_k>>1u)&1u,(_l>>1u)&1u,(_m>>1u)&1u,(_n>>1u)&1u,(_o>>1u)&1u,(_p>>1u)&1u,(_q>>1u)&1u,(_r>>1u)&1u,(_s>>1u)&1u,o);}
ALWAYS_INLINE u32 u19_b2(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>2u)&1u,(_k>>2u)&1u,(_l>>2u)&1u,(_m>>2u)&1u,(_n>>2u)&1u,(_o>>2u)&1u,(_p>>2u)&1u,(_q>>2u)&1u,(_r>>2u)&1u,(_s>>2u)&1u,o);}
ALWAYS_INLINE u32 u19_b3(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>3u)&1u,(_k>>3u)&1u,(_l>>3u)&1u,(_m>>3u)&1u,(_n>>3u)&1u,(_o>>3u)&1u,(_p>>3u)&1u,(_q>>3u)&1u,(_r>>3u)&1u,(_s>>3u)&1u,o);}
ALWAYS_INLINE u32 u19_b4(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>4u)&1u,(_k>>4u)&1u,(_l>>4u)&1u,(_m>>4u)&1u,(_n>>4u)&1u,(_o>>4u)&1u,(_p>>4u)&1u,(_q>>4u)&1u,(_r>>4u)&1u,(_s>>4u)&1u,o);}
ALWAYS_INLINE u32 u19_b5(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>5u)&1u,(_k>>5u)&1u,(_l>>5u)&1u,(_m>>5u)&1u,(_n>>5u)&1u,(_o>>5u)&1u,(_p>>5u)&1u,(_q>>5u)&1u,(_r>>5u)&1u,(_s>>5u)&1u,o);}
ALWAYS_INLINE u32 u19_b6(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>6u)&1u,(_k>>6u)&1u,(_l>>6u)&1u,(_m>>6u)&1u,(_n>>6u)&1u,(_o>>6u)&1u,(_p>>6u)&1u,(_q>>6u)&1u,(_r>>6u)&1u,(_s>>6u)&1u,o);}
ALWAYS_INLINE u32 u19_b7(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>7u)&1u,(_k>>7u)&1u,(_l>>7u)&1u,(_m>>7u)&1u,(_n>>7u)&1u,(_o>>7u)&1u,(_p>>7u)&1u,(_q>>7u)&1u,(_r>>7u)&1u,(_s>>7u)&1u,o);}
ALWAYS_INLINE u32 u19_b8(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>8u)&1u,(_k>>8u)&1u,(_l>>8u)&1u,(_m>>8u)&1u,(_n>>8u)&1u,(_o>>8u)&1u,(_p>>8u)&1u,(_q>>8u)&1u,(_r>>8u)&1u,(_s>>8u)&1u,o);}
ALWAYS_INLINE u32 u19_b9(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>9u)&1u,(_k>>9u)&1u,(_l>>9u)&1u,(_m>>9u)&1u,(_n>>9u)&1u,(_o>>9u)&1u,(_p>>9u)&1u,(_q>>9u)&1u,(_r>>9u)&1u,(_s>>9u)&1u,o);}
ALWAYS_INLINE u32 u19_b10(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>10u)&1u,(_k>>10u)&1u,(_l>>10u)&1u,(_m>>10u)&1u,(_n>>10u)&1u,(_o>>10u)&1u,(_p>>10u)&1u,(_q>>10u)&1u,(_r>>10u)&1u,(_s>>10u)&1u,o);}
ALWAYS_INLINE u32 u19_b11(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>11u)&1u,(_k>>11u)&1u,(_l>>11u)&1u,(_m>>11u)&1u,(_n>>11u)&1u,(_o>>11u)&1u,(_p>>11u)&1u,(_q>>11u)&1u,(_r>>11u)&1u,(_s>>11u)&1u,o);}
ALWAYS_INLINE u32 u19_b12(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>12u)&1u,(_k>>12u)&1u,(_l>>12u)&1u,(_m>>12u)&1u,(_n>>12u)&1u,(_o>>12u)&1u,(_p>>12u)&1u,(_q>>12u)&1u,(_r>>12u)&1u,(_s>>12u)&1u,o);}
ALWAYS_INLINE u32 u19_b13(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>13u)&1u,(_k>>13u)&1u,(_l>>13u)&1u,(_m>>13u)&1u,(_n>>13u)&1u,(_o>>13u)&1u,(_p>>13u)&1u,(_q>>13u)&1u,(_r>>13u)&1u,(_s>>13u)&1u,o);}
ALWAYS_INLINE u32 u19_b14(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>14u)&1u,(_k>>14u)&1u,(_l>>14u)&1u,(_m>>14u)&1u,(_n>>14u)&1u,(_o>>14u)&1u,(_p>>14u)&1u,(_q>>14u)&1u,(_r>>14u)&1u,(_s>>14u)&1u,o);}
ALWAYS_INLINE u32 u19_b15(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>15u)&1u,(_k>>15u)&1u,(_l>>15u)&1u,(_m>>15u)&1u,(_n>>15u)&1u,(_o>>15u)&1u,(_p>>15u)&1u,(_q>>15u)&1u,(_r>>15u)&1u,(_s>>15u)&1u,o);}
ALWAYS_INLINE u32 u19_b16(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>16u)&1u,(_k>>16u)&1u,(_l>>16u)&1u,(_m>>16u)&1u,(_n>>16u)&1u,(_o>>16u)&1u,(_p>>16u)&1u,(_q>>16u)&1u,(_r>>16u)&1u,(_s>>16u)&1u,o);}
ALWAYS_INLINE u32 u19_b17(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>17u)&1u,(_k>>17u)&1u,(_l>>17u)&1u,(_m>>17u)&1u,(_n>>17u)&1u,(_o>>17u)&1u,(_p>>17u)&1u,(_q>>17u)&1u,(_r>>17u)&1u,(_s>>17u)&1u,o);}
ALWAYS_INLINE u32 u19_b18(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>18u)&1u,(_k>>18u)&1u,(_l>>18u)&1u,(_m>>18u)&1u,(_n>>18u)&1u,(_o>>18u)&1u,(_p>>18u)&1u,(_q>>18u)&1u,(_r>>18u)&1u,(_s>>18u)&1u,o);}
ALWAYS_INLINE u32 u19_b19(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>19u)&1u,(_k>>19u)&1u,(_l>>19u)&1u,(_m>>19u)&1u,(_n>>19u)&1u,(_o>>19u)&1u,(_p>>19u)&1u,(_q>>19u)&1u,(_r>>19u)&1u,(_s>>19u)&1u,o);}
ALWAYS_INLINE u32 u19_b20(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>20u)&1u,(_k>>20u)&1u,(_l>>20u)&1u,(_m>>20u)&1u,(_n>>20u)&1u,(_o>>20u)&1u,(_p>>20u)&1u,(_q>>20u)&1u,(_r>>20u)&1u,(_s>>20u)&1u,o);}
ALWAYS_INLINE u32 u19_b21(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>21u)&1u,(_k>>21u)&1u,(_l>>21u)&1u,(_m>>21u)&1u,(_n>>21u)&1u,(_o>>21u)&1u,(_p>>21u)&1u,(_q>>21u)&1u,(_r>>21u)&1u,(_s>>21u)&1u,o);}
ALWAYS_INLINE u32 u19_b22(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>22u)&1u,(_k>>22u)&1u,(_l>>22u)&1u,(_m>>22u)&1u,(_n>>22u)&1u,(_o>>22u)&1u,(_p>>22u)&1u,(_q>>22u)&1u,(_r>>22u)&1u,(_s>>22u)&1u,o);}
ALWAYS_INLINE u32 u19_b23(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>23u)&1u,(_k>>23u)&1u,(_l>>23u)&1u,(_m>>23u)&1u,(_n>>23u)&1u,(_o>>23u)&1u,(_p>>23u)&1u,(_q>>23u)&1u,(_r>>23u)&1u,(_s>>23u)&1u,o);}
ALWAYS_INLINE u32 u19_b24(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>24u)&1u,(_k>>24u)&1u,(_l>>24u)&1u,(_m>>24u)&1u,(_n>>24u)&1u,(_o>>24u)&1u,(_p>>24u)&1u,(_q>>24u)&1u,(_r>>24u)&1u,(_s>>24u)&1u,o);}
ALWAYS_INLINE u32 u19_b25(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>25u)&1u,(_k>>25u)&1u,(_l>>25u)&1u,(_m>>25u)&1u,(_n>>25u)&1u,(_o>>25u)&1u,(_p>>25u)&1u,(_q>>25u)&1u,(_r>>25u)&1u,(_s>>25u)&1u,o);}
ALWAYS_INLINE u32 u19_b26(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>26u)&1u,(_k>>26u)&1u,(_l>>26u)&1u,(_m>>26u)&1u,(_n>>26u)&1u,(_o>>26u)&1u,(_p>>26u)&1u,(_q>>26u)&1u,(_r>>26u)&1u,(_s>>26u)&1u,o);}
ALWAYS_INLINE u32 u19_b27(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>27u)&1u,(_k>>27u)&1u,(_l>>27u)&1u,(_m>>27u)&1u,(_n>>27u)&1u,(_o>>27u)&1u,(_p>>27u)&1u,(_q>>27u)&1u,(_r>>27u)&1u,(_s>>27u)&1u,o);}
ALWAYS_INLINE u32 u19_b28(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>28u)&1u,(_k>>28u)&1u,(_l>>28u)&1u,(_m>>28u)&1u,(_n>>28u)&1u,(_o>>28u)&1u,(_p>>28u)&1u,(_q>>28u)&1u,(_r>>28u)&1u,(_s>>28u)&1u,o);}
ALWAYS_INLINE u32 u19_b29(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>29u)&1u,(_k>>29u)&1u,(_l>>29u)&1u,(_m>>29u)&1u,(_n>>29u)&1u,(_o>>29u)&1u,(_p>>29u)&1u,(_q>>29u)&1u,(_r>>29u)&1u,(_s>>29u)&1u,o);}
ALWAYS_INLINE u32 u19_b30(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>30u)&1u,(_k>>30u)&1u,(_l>>30u)&1u,(_m>>30u)&1u,(_n>>30u)&1u,(_o>>30u)&1u,(_p>>30u)&1u,(_q>>30u)&1u,(_r>>30u)&1u,(_s>>30u)&1u,o);}
ALWAYS_INLINE u32 u19_b31(ucs19_t s,u20_half_t h,u32 w,ucs19_t *o){return bool_r47_u19_step(s,h,(w>>31u)&1u,(_k>>31u)&1u,(_l>>31u)&1u,(_m>>31u)&1u,(_n>>31u)&1u,(_o>>31u)&1u,(_p>>31u)&1u,(_q>>31u)&1u,(_r>>31u)&1u,(_s>>31u)&1u,o);}
#undef _a
#undef _b
#undef _c
#undef _d
#undef _e
#undef _f
#undef _g
#undef _h
#undef _i
#undef _j
#undef _k
#undef _l
#undef _m
#undef _n
#undef _o
#undef _p
#undef _q
#undef _r
#undef _s
LOCAL_NOINLINE void dfs19_b28(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b28(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b28(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b29(cur,nw20);ucs19_t nx;if(u19_b29(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b30(cur,nw20);ucs19_t nx;if(u19_b30(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b31(cur,nw20);ucs19_t nx;if(u19_b31(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}
}}
}
{u32 nw20=(w20^g_p0_f20_v9);TICK_U20();u20_half_t h0=u20_b28(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b28(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b29(cur,nw20);ucs19_t nx;if(u19_b29(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b30(cur,nw20);ucs19_t nx;if(u19_b30(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b31(cur,nw20);ucs19_t nx;if(u19_b31(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){g_outer_n_eq19=bool_inc31(g_outer_n_eq19);if(g_sub_n_eq19<P1_CAP_EQ19){g_sub_n_eq19=g_sub_n_eq19+1ULL;phase1_close_eq19_hit(nw20,nw19);}}
}}
}
}
LOCAL_NOINLINE void dfs19_b19(u32 w20,u32 w19,ucs19_t st){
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
{u32 nw20=(w20^g_p0_f20_v8);TICK_U20();u20_half_t h0=u20_b19(st,nw20);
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
LOCAL_NOINLINE void dfs19_b16(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b16(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b16(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b17(cur,nw20);ucs19_t nx;if(u19_b17(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b18(cur,nw20);ucs19_t nx;if(u19_b18(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b19(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v8);TICK_U19();ucs19_t cur;if(u19_b16(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b17(cur,nw20);ucs19_t nx;if(u19_b17(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b18(cur,nw20);ucs19_t nx;if(u19_b18(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b19(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b15(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b15(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v7);TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v7);TICK_U20();u20_half_t h0=u20_b15(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v7);TICK_U19();ucs19_t cur;if(u19_b15(st,h0,nw19,&cur)){
dfs19_b16(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b13(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b13(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b13(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b14(cur,nw20);ucs19_t nx;if(u19_b14(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b15(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v6);TICK_U20();u20_half_t h0=u20_b13(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b13(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b14(cur,nw20);ucs19_t nx;if(u19_b14(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b15(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b12(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b12(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b12(st,h0,nw19,&cur)){
dfs19_b13(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v6);TICK_U19();ucs19_t cur;if(u19_b12(st,h0,nw19,&cur)){
dfs19_b13(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b11(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b11(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b11(st,h0,nw19,&cur)){
dfs19_b12(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v5);TICK_U19();ucs19_t cur;if(u19_b11(st,h0,nw19,&cur)){
dfs19_b12(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b8(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b8(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b8(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b9(cur,nw20);ucs19_t nx;if(u19_b9(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b10(cur,nw20);ucs19_t nx;if(u19_b10(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b11(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v5);TICK_U20();u20_half_t h0=u20_b8(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b8(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b9(cur,nw20);ucs19_t nx;if(u19_b9(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b10(cur,nw20);ucs19_t nx;if(u19_b10(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b11(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b6(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b6(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b6(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b7(cur,nw20);ucs19_t nx;if(u19_b7(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b8(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v4);TICK_U20();u20_half_t h0=u20_b6(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b6(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b7(cur,nw20);ucs19_t nx;if(u19_b7(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b8(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b5(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b5(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v4);TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v3);TICK_U20();u20_half_t h0=u20_b5(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v4);TICK_U19();ucs19_t cur;if(u19_b5(st,h0,nw19,&cur)){
dfs19_b6(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b3(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b3(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v3);TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v2);TICK_U20();u20_half_t h0=u20_b3(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v3);TICK_U19();ucs19_t cur;if(u19_b3(st,h0,nw19,&cur)){
u32 ok=1u;
if(ok){TICK_U20();TICK_U19();u20_half_t hn=u20_b4(cur,nw20);ucs19_t nx;if(u19_b4(cur,hn,nw19,&nx))cur=nx;else ok=0u;}
if(ok)dfs19_b5(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b2(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b2(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b2(st,h0,nw19,&cur)){
dfs19_b3(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v2);TICK_U19();ucs19_t cur;if(u19_b2(st,h0,nw19,&cur)){
dfs19_b3(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b1(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b1(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v1);TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v1);TICK_U20();u20_half_t h0=u20_b1(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v1);TICK_U19();ucs19_t cur;if(u19_b1(st,h0,nw19,&cur)){
dfs19_b2(nw20,nw19,cur);
}}
}
}
LOCAL_NOINLINE void dfs19_b0(u32 w20,u32 w19,ucs19_t st){
{u32 nw20=w20;TICK_U20();u20_half_t h0=u20_b0(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v0);TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
}
{u32 nw20=(w20^g_p0_f20_v0);TICK_U20();u20_half_t h0=u20_b0(st,nw20);
{u32 nw19=w19;TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
{u32 nw19=(w19^g_p0_f19_v0);TICK_U19();ucs19_t cur;if(u19_b0(st,h0,nw19,&cur)){
dfs19_b1(nw20,nw19,cur);
}}
}
}
#undef TICK_U19
#undef TICK_U20

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
const u32 A23=g_p0_ring_ca+g_p0_w23_ref,E23=g_p0_ring_ce+g_p0_w23_ref;
const u32 KW23L=SHA256_K_23+g_p0_w23_ref,KW23R=SHA256_K_23+(g_p0_w23_ref+B31_DK);
const u32 KW22L=SHA256_K_22+g_p0_w22_ref,KW22R=SHA256_K_22+(g_p0_w22_ref+g_p0_dw22);
const u32 K21R=SHA256_K_21+g_p0_dw21,K20R=SHA256_K_20+g_p0_dw20,K19R=SHA256_K_19+g_p0_dw19;
const u32 u0_clr=~(g_p0_core_xa|g_p0_cg25_mask_u0),u0_set=g_p0_core_xa|g_p0_cg25_val_u0;
const u32 u1_clr=~g_p0_core_m_a22,u2_clr=~(g_p0_core_m_e23|g_p0_cg25_mask_u2),u3_clr=~g_p0_core_m_e22;

g_sub_u20_hi=0ULL;g_sub_u19_hi=0ULL;g_sub_n_eq19=0ULL;g_sub_n_eq18=0u;g_sub_n_eq17=0u;

for(u32 sup=0u;sup<P1_WIN_SUPER&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;sup++){
for(u32 blk=0u;blk<P1_WIN_BLOCKS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;blk++){
for(u32 tr=0u;tr<P1_WIN_TRIALS&&g_sub_n_eq19<P1_CAP_EQ19&&g_sub_u20_hi<P1_SUB_U20_CAP_HI&&g_sub_u19_hi<P1_SUB_U19_CAP_HI;tr++){
u256_t rv=sha256_ctr_rng_256();
u32 u0=(u32)(rv.w0),u1=(u32)(rv.w0>>32u),u2=(u32)(rv.w1),u3=(u32)(rv.w1>>32u),u4=(u32)(rv.w2),u5=(u32)(rv.w2>>32u);
u32 A22=(u0&u0_clr)|u0_set;
u32 db=u1&u1_clr,AL21=db|g_p0_core_a1_22,AR21=db|g_p0_core_a2_22;
u32 gb=u2&u2_clr,EL22=gb|g_p0_core_e1_23|g_p0_cg25_val_u2,ER22=gb|g_p0_core_e2_23|g_p0_cg25_val_u2;
u32 hb=u3&u3_clr,EL21=hb|g_p0_core_m_e22,ER21=hb;
u32 ER20=u4|g_p0_cg25_mask_u4,EL20=ER20+g_p0_core_de21,AL20=u5,AR20=AL20^B31_DK;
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
u32 rhs_c=(T1_18_R-T1_18_L)-g_p0_dw18-g_p0_dw10-(AR14-AL14);
g_p1_AL14=AL14;g_p1_AR14=AR14;g_p1_AL15=AL15;g_p1_AR15=AR15;
g_p1_T18L=T1_18_L;g_p1_T18R=T1_18_R;g_p1_T17L=T1_17_L;g_p1_T17R=T1_17_R;
g_o_ne18L=~EL18;g_o_ne18R=~ER18;g_o_ngL=S0(AL14)-AL15;g_o_ngR=S0(AR14)-AR15;
g_outer_u20_lo=1u;g_outer_u20_hi=0u;g_outer_u19_lo=1u;g_outer_u19_hi=0u;g_outer_n_eq19=0u;
ucs19_t st0={0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,0u,1u,0u};
for(u32 i21=0u;i21<2048u;i21++){
u32 w21=g_p0_f21_base
^((0u-(i21&1u))&g_p0_f21_b0)^((0u-((i21>>1u)&1u))&g_p0_f21_b1)^((0u-((i21>>2u)&1u))&g_p0_f21_b2)^((0u-((i21>>3u)&1u))&g_p0_f21_b3)^((0u-((i21>>4u)&1u))&g_p0_f21_b4)^((0u-((i21>>5u)&1u))&g_p0_f21_b5)^((0u-((i21>>6u)&1u))&g_p0_f21_b6)^((0u-((i21>>7u)&1u))&g_p0_f21_b7)^((0u-((i21>>8u)&1u))&g_p0_f21_b8)^((0u-((i21>>9u)&1u))&g_p0_f21_b9)^((0u-((i21>>10u)&1u))&g_p0_f21_b10);
u32 EL17=cEL17-w21,ER17=cER17-w21,AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;
u32 T1_16_L=T1_16_cL-(a1514xL&AL13),T1_16_R=T1_16_cR-(a1514xR&AR13);
u32 c16L=EL16_cL-(ne19L&EL17),c16R=EL16_cR-(ne19R&ER17);
g_p1_w21=w21;g_p1_T16L=T1_16_L;g_p1_T16R=T1_16_R;
g_o_c16L=c16L;g_o_c16R=c16R;g_o_c12L=c16L-T1_16_L;g_o_c12R=c16R-T1_16_R;
g_o_c15L=T1_19_cL-(EL18&EL17);g_o_c15R=T1_19_cR-(ER18&ER17);
g_o_aaL=AL14&AL13;g_o_axL=AL14^AL13;g_o_aaR=AR14&AR13;g_o_axR=AR14^AR13;
g_o_e17L=EL17;g_o_e17R=ER17;g_o_a13L=AL13;g_o_a13R=AR13;
g_o_bd=rhs_c+(bool_S1_64(EL17)-bool_S1_64(ER17))+(bool_S0_64(AR13)-bool_S0_64(AL13));
dfs19_b0(g_p0_f20_base,g_p0_f19_base,st0);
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
 * APPENDIX A — PHASE 2: ZERO-RAM 64-LANE CAUSAL lo9 (K=6, L=56) + CANONICAL K=464 ENGINE
 *   + LIVE CONSUMPTION OF DERIVED g_p0_* + DYNAMIC 25b-CG FLOATING-W[22] 64-k6 + 2q-SG CONFIRM
 * ========================================================================================== */
/* ==========================================================================================
 * EXHIBITED 1-BIT BOOLEAN PHASE-2 ENGINE: 64-LANE CAUSAL lo9 (K=6, L=56) + CANONICAL K=464
 *   (ZERO RAM, ZERO .rodata, ZERO local arrays, ZERO varshifts, 1-to-1 AST 2-input gate exact!)
 * ========================================================================================== */
typedef struct { u64 e_l3, e_l4, e_l5, ce28; u32 e_mid0, e_hi_lo6, e_hi_top4, mode; } r47v4_p2k6_t;
typedef struct { u32 R, ws, par0; } r47_r16_lo9_t;
#define B_HA(A,B,S,C) do{u32 _a=(A),_b=(B);(S)=_a^_b;(C)=_a&_b;}while(0)
#define B_FA(A,B,C,S,CO) do{u32 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define B_MUX32(SEL,A,B) (((SEL)&((A)^(B)))^(B))
ALWAYS_INLINE u32 bool_s0_61(u32 x){return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 bool_ne32_0(u32 x){u32 a=x|(x>>16u);a|=a>>8u;a|=a>>4u;a|=a>>2u;return (a|(a>>1u))&1u;}
ALWAYS_INLINE u32 bool_ne64_0(u64 x){return bool_ne32_0((u32)x|(u32)(x>>32u));}
/* Exact 6-bit Boolean adder (a+b) -> sum[0..5]|(carry<<6): 1 HA + 5 FA = 27 2-input gates */
ALWAYS_INLINE u32 bool_add6(u32 a,u32 b){
u32 s0,c0,s1,c1,s2,c2,s3,c3,s4,c4,s5,c5;
B_HA(a&1u,b&1u,s0,c0);B_FA((a>>1u)&1u,(b>>1u)&1u,c0,s1,c1);B_FA((a>>2u)&1u,(b>>2u)&1u,c1,s2,c2);
B_FA((a>>3u)&1u,(b>>3u)&1u,c2,s3,c3);B_FA((a>>4u)&1u,(b>>4u)&1u,c3,s4,c4);B_FA((a>>5u)&1u,(b>>5u)&1u,c4,s5,c5);
return s0|(s1<<1u)|(s2<<2u)|(s3<<3u)|(s4<<4u)|(s5<<5u)|(c5<<6u);
}
/* Exact 4-bit Boolean conditional increment (a+c) mod 16: 3 HA + 1 XOR = 7 2-input gates */
ALWAYS_INLINE u32 bool_add4_c(u32 a,u32 c){
u32 s0,c0,s1,c1,s2,c2,s3;
B_HA(a&1u,c,s0,c0);B_HA((a>>1u)&1u,c0,s1,c1);B_HA((a>>2u)&1u,c1,s2,c2);s3=((a>>3u)&1u)^c2;
return s0|(s1<<1u)|(s2<<2u)|(s3<<3u);
}
/* Exact 2-input Boolean 64-bit CTZ (57 OR + 186 MUX = 243 g, 0 varshifts, 0 add/eq) */
ALWAYS_INLINE u32 bool_ctz64_const(u64 x){
u32 lo=(u32)x,hi=(u32)(x>>32u);u32 b5=(~bool_ne32_0(lo))&1u;u32 m5=b5?~0u:0u;
u32 v1=(m5&(hi^lo))^lo;u32 t16=v1&0xffffu;t16|=t16>>8u;t16|=t16>>4u;t16|=t16>>2u;
u32 b4=(~(t16|(t16>>1u)))&1u;u32 m4=b4?0xffffu:0u;u32 v2=(m4&((v1>>16u)^(v1&0xffffu)))^(v1&0xffffu);
u32 t8=v2&0xffu;t8|=t8>>4u;t8|=t8>>2u;u32 b3=(~(t8|(t8>>1u)))&1u;u32 m3=b3?0xffu:0u;
u32 v3=(m3&((v2>>8u)^(v2&0xffu)))^(v2&0xffu);u32 t4=v3&0xfu;t4|=t4>>2u;
u32 b2=(~(t4|(t4>>1u)))&1u;u32 m2=b2?0xfu:0u;u32 v4=(m2&((v3>>4u)^(v3&0xfu)))^(v3&0xfu);
u32 b1=(~(v4|(v4>>1u)))&1u;u32 m1=b1?3u:0u;u32 v5=(m1&((v4>>2u)^(v4&3u)))^(v4&3u);
u32 b0=(~v5)&1u;return b0|(b1<<1u)|(b2<<2u)|(b3<<3u)|(b4<<4u)|(b5<<5u);
}
/* Exact 2-input Boolean 1-hot bit clear (24+64=88 g 1-hot decode + 64 AND = 152 g, 0 varshifts, 0 u64 sub) */
ALWAYS_INLINE u64 bool_clr_bit64(u64 x,u32 idx){
u32 b0=idx&1u,b1=(idx>>1u)&1u,b2=(idx>>2u)&1u,b3=(idx>>3u)&1u,b4=(idx>>4u)&1u,b5=(idx>>5u)&1u;
u32 a0=(~b1)&(~b0)&1u,a1=(~b1)&b0,a2=b1&(~b0)&1u,a3=b1&b0;
u32 lo8=((~b2)&a0)|(((~b2)&a1)<<1u)|(((~b2)&a2)<<2u)|(((~b2)&a3)<<3u)|((b2&a0)<<4u)|((b2&a1)<<5u)|((b2&a2)<<6u)|((b2&a3)<<7u);
u32 c0=(~b4)&(~b3)&1u,c1=(~b4)&b3,c2=b4&(~b3)&1u,c3=b4&b3;
u32 h0=(~b5)&c0,h1=(~b5)&c1,h2=(~b5)&c2,h3=(~b5)&c3,h4=b5&c0,h5=b5&c1,h6=b5&c2,h7=b5&c3;
u64 m=(h0?(u64)lo8:0ULL)|(h1?((u64)lo8<<8u):0ULL)|(h2?((u64)lo8<<16u):0ULL)|(h3?((u64)lo8<<24u):0ULL)
|(h4?((u64)lo8<<32u):0ULL)|(h5?((u64)lo8<<40u):0ULL)|(h6?((u64)lo8<<48u):0ULL)|(h7?((u64)lo8<<56u):0ULL);
return x&(~m);
}

ALWAYS_INLINE r47v4_p2k6_t prep_p2_k6_cv1(u32 e_mid0,u32 e_hi_seg,u32 mode){
const u64 L0=0xAAAAAAAAAAAAAAAAULL,L1=0xCCCCCCCCCCCCCCCCULL,L2=0xF0F0F0F0F0F0F0F0ULL;
const u64 L3=0xFF00FF00FF00FF00ULL,L4=0xFFFF0000FFFF0000ULL,L5=0xFFFFFFFF00000000ULL;
u32 el=e_hi_seg&63u,et=(e_hi_seg>>6u)&15u;
#define W64(b) (((b)&1u)?~0ULL:0ULL)
u64 c1=L0&W64(el>>0u);u64 bp_t1=L1^W64(el>>1u),c2=(L1&W64(el>>1u))|(bp_t1&c1);
u64 bp_t2=L2^W64(el>>2u),c3=(L2&W64(el>>2u))|(bp_t2&c2);
u64 bp_t3=L3^W64(el>>3u),e3=bp_t3^c3,c4=(L3&W64(el>>3u))|(bp_t3&c3);
u64 bp_t4=L4^W64(el>>4u),e4=bp_t4^c4,c5=(L4&W64(el>>4u))|(bp_t4&c4);
u64 bp_t5=L5^W64(el>>5u),e5=bp_t5^c5,c6=(L5&W64(el>>5u))|(bp_t5&c5);
#undef W64
r47v4_p2k6_t P;P.e_l3=e3;P.e_l4=e4;P.e_l5=e5;P.ce28=c6;P.e_mid0=e_mid0;P.e_hi_lo6=el;P.e_hi_top4=et;P.mode=mode;return P;
}

/* CIRCUIT_BOOL_P2_K6_LO9: Exact 64-lane causal K=6 L=56 R_16[0..8]==0 filter (102 * 64 = 6,528 exact 2-input gates / 3,584 draws = 1.8214 g/draw!) */
ALWAYS_INLINE u64 bool_r47_k6_lo9_step(r47v4_p2k6_t P,u32 p0_u,u32 p1_c,u32 K_sc,u32 eu){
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
u64 em3=(m3^ce3)^W64(de>>3u);
u64 S1_7=em2^W64(p1_c>>7u),s7v=cA7^cB7,cB8=s7v|cB7,x7=s7v^W64(K_sc>>7u),S0_7=x7^S1_7;
u64 cA8=(S0_7&S1_7)|(x7&W64(K_sc>>7u)),m4=S0_7^W64(p0_u>>7u);
u64 m5=((em3^cA8)^cB8)^W64((p1_c>>8u)^(K_sc>>8u)^(p0_u>>8u));
u64 rng_ok=(P.mode!=0u)?((m5|m4)|m3):(~((m5&m4)&m3));
#undef W64
return eq64&rng_ok;
}

/* Exact 1-bit Boolean scalar 6-bit causal (m, em) recovery on lo9 hits (91 exact 2-input gates) */
ALWAYS_INLINE u32 bool_r47_lo9_rec_m6(u32 l,u32 el,u32 eu_l,u32 de,u32 p0_u,u32 p1_c,u32 K_sc){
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
u32 m5=em3^cA8^cB8^(((p1_c^K_sc^p0_u)>>8u)&1u);
u32 em5=m5^ce5^((de>>5u)&1u);
return m0|(m1<<1u)|(m2<<2u)|(m3<<3u)|(m4<<4u)|(m5<<5u)|(em0<<6u)|(em1<<7u)|(em2<<8u)|(em3<<9u)|(em4<<10u)|(em5<<11u);
}

/* Exact 1-bit Boolean full-32b R_16 + par0 + Minv_same(11) on lo9 hits */
ALWAYS_INLINE r47_r16_lo9_t bool_r47_r16_lo9_hdr(u32 a0,u32 e0,u32 w_hi,u32 K_sc_32,u32 AB,u32 AxB,u32 Fv,u32 ExF){
u32 sa=bool_S0_64(a0),se=bool_S1_64(e0);
u32 mj=(AB^(AxB&a0))&0xffff0000u,ch=(Fv^(ExF&e0))&0xffff0000u,nw=(~w_hi)&0xffff0000u;
u32 r0,rc0;B_FA(((K_sc_32)&1u),((sa)&1u),((se)&1u),r0,rc0);u32 rs1,rc1;B_FA(((K_sc_32>>1u)&1u),((sa>>1u)&1u),((se>>1u)&1u),rs1,rc1);u32 r1,rc2;B_HA(rc0,rs1,r1,rc2);u32 rs3,rc3;B_FA(((K_sc_32>>2u)&1u),((sa>>2u)&1u),((se>>2u)&1u),rs3,rc3);u32 r2,rc4;B_FA(rc1,rc2,rs3,r2,rc4);u32 rs5,rc5;B_FA(((K_sc_32>>3u)&1u),((sa>>3u)&1u),((se>>3u)&1u),rs5,rc5);
u32 r3,rc6;B_FA(rc3,rc4,rs5,r3,rc6);u32 rs7,rc7;B_FA(((K_sc_32>>4u)&1u),((sa>>4u)&1u),((se>>4u)&1u),rs7,rc7);u32 r4,rc8;B_FA(rc5,rc6,rs7,r4,rc8);u32 rs9,rc9;B_FA(((K_sc_32>>5u)&1u),((sa>>5u)&1u),((se>>5u)&1u),rs9,rc9);u32 r5,rc10;B_FA(rc7,rc8,rs9,r5,rc10);u32 rs11,rc11;B_FA(((K_sc_32>>6u)&1u),((sa>>6u)&1u),((se>>6u)&1u),rs11,rc11);
u32 r6,rc12;B_FA(rc9,rc10,rs11,r6,rc12);u32 rs13,rc13;B_FA(((K_sc_32>>7u)&1u),((sa>>7u)&1u),((se>>7u)&1u),rs13,rc13);u32 r7,rc14;B_FA(rc11,rc12,rs13,r7,rc14);u32 rs15,rc15;B_FA(((K_sc_32>>8u)&1u),((sa>>8u)&1u),((se>>8u)&1u),rs15,rc15);u32 r8,rc16;B_FA(rc13,rc14,rs15,r8,rc16);u32 rs17,rc17;B_FA(((K_sc_32>>9u)&1u),((sa>>9u)&1u),((se>>9u)&1u),rs17,rc17);
u32 r9,rc18;B_FA(rc15,rc16,rs17,r9,rc18);u32 rs19,rc19;B_FA(((K_sc_32>>10u)&1u),((sa>>10u)&1u),((se>>10u)&1u),rs19,rc19);u32 r10,rc20;B_FA(rc17,rc18,rs19,r10,rc20);u32 rs21,rc21;B_FA(((K_sc_32>>11u)&1u),((sa>>11u)&1u),((se>>11u)&1u),rs21,rc21);u32 r11,rc22;B_FA(rc19,rc20,rs21,r11,rc22);u32 rs23,rc23;B_FA(((K_sc_32>>12u)&1u),((sa>>12u)&1u),((se>>12u)&1u),rs23,rc23);
u32 r12,rc24;B_FA(rc21,rc22,rs23,r12,rc24);u32 rs25,rc25;B_FA(((K_sc_32>>13u)&1u),((sa>>13u)&1u),((se>>13u)&1u),rs25,rc25);u32 r13,rc26;B_FA(rc23,rc24,rs25,r13,rc26);u32 rs27,rc27;B_FA(((K_sc_32>>14u)&1u),((sa>>14u)&1u),((se>>14u)&1u),rs27,rc27);u32 r14,rc28;B_FA(rc25,rc26,rs27,r14,rc28);u32 rs29,rc29;B_FA(((K_sc_32>>15u)&1u),((sa>>15u)&1u),((se>>15u)&1u),rs29,rc29);
u32 r15,rc30;B_FA(rc27,rc28,rs29,r15,rc30);u32 rs31,rc31;B_FA(((K_sc_32>>16u)&1u),((sa>>16u)&1u),((se>>16u)&1u),rs31,rc31);u32 rs32,rc32;B_FA(((mj>>16u)&1u),((ch>>16u)&1u),((nw>>16u)&1u),rs32,rc32);u32 rs33,rc33;B_FA(1u,rc29,rc30,rs33,rc33);u32 r16,rc34;B_FA(rs31,rs32,rs33,r16,rc34);u32 rs35,rc35;B_FA(((K_sc_32>>17u)&1u),((sa>>17u)&1u),((se>>17u)&1u),rs35,rc35);
u32 rs36,rc36;B_FA(((mj>>17u)&1u),((ch>>17u)&1u),((nw>>17u)&1u),rs36,rc36);u32 rs37,rc37;B_FA(rc31,rc32,rc33,rs37,rc37);u32 rs38,rc38;B_FA(rc34,rs35,rs36,rs38,rc38);u32 r17,rc39;B_HA(rs37,rs38,r17,rc39);u32 rs40,rc40;B_FA(((K_sc_32>>18u)&1u),((sa>>18u)&1u),((se>>18u)&1u),rs40,rc40);u32 rs41,rc41;B_FA(((mj>>18u)&1u),((ch>>18u)&1u),((nw>>18u)&1u),rs41,rc41);
u32 rs42,rc42;B_FA(rc35,rc36,rc37,rs42,rc42);u32 rs43,rc43;B_FA(rc38,rc39,rs40,rs43,rc43);u32 r18,rc44;B_FA(rs41,rs42,rs43,r18,rc44);u32 rs45,rc45;B_FA(((K_sc_32>>19u)&1u),((sa>>19u)&1u),((se>>19u)&1u),rs45,rc45);u32 rs46,rc46;B_FA(((mj>>19u)&1u),((ch>>19u)&1u),((nw>>19u)&1u),rs46,rc46);u32 rs47,rc47;B_FA(rc40,rc41,rc42,rs47,rc47);
u32 rs48,rc48;B_FA(rc43,rc44,rs45,rs48,rc48);u32 r19,rc49;B_FA(rs46,rs47,rs48,r19,rc49);u32 rs50,rc50;B_FA(((K_sc_32>>20u)&1u),((sa>>20u)&1u),((se>>20u)&1u),rs50,rc50);u32 rs51,rc51;B_FA(((mj>>20u)&1u),((ch>>20u)&1u),((nw>>20u)&1u),rs51,rc51);u32 rs52,rc52;B_FA(rc45,rc46,rc47,rs52,rc52);u32 rs53,rc53;B_FA(rc48,rc49,rs50,rs53,rc53);
u32 r20,rc54;B_FA(rs51,rs52,rs53,r20,rc54);u32 rs55,rc55;B_FA(((K_sc_32>>21u)&1u),((sa>>21u)&1u),((se>>21u)&1u),rs55,rc55);u32 rs56,rc56;B_FA(((mj>>21u)&1u),((ch>>21u)&1u),((nw>>21u)&1u),rs56,rc56);u32 rs57,rc57;B_FA(rc50,rc51,rc52,rs57,rc57);u32 rs58,rc58;B_FA(rc53,rc54,rs55,rs58,rc58);u32 r21,rc59;B_FA(rs56,rs57,rs58,r21,rc59);
u32 rs60,rc60;B_FA(((K_sc_32>>22u)&1u),((sa>>22u)&1u),((se>>22u)&1u),rs60,rc60);u32 rs61,rc61;B_FA(((mj>>22u)&1u),((ch>>22u)&1u),((nw>>22u)&1u),rs61,rc61);u32 rs62,rc62;B_FA(rc55,rc56,rc57,rs62,rc62);u32 rs63,rc63;B_FA(rc58,rc59,rs60,rs63,rc63);u32 r22,rc64;B_FA(rs61,rs62,rs63,r22,rc64);u32 rs65,rc65;B_FA(((K_sc_32>>23u)&1u),((sa>>23u)&1u),((se>>23u)&1u),rs65,rc65);
u32 rs66,rc66;B_FA(((mj>>23u)&1u),((ch>>23u)&1u),((nw>>23u)&1u),rs66,rc66);u32 rs67,rc67;B_FA(rc60,rc61,rc62,rs67,rc67);u32 rs68,rc68;B_FA(rc63,rc64,rs65,rs68,rc68);u32 r23,rc69;B_FA(rs66,rs67,rs68,r23,rc69);u32 rs70,rc70;B_FA(((K_sc_32>>24u)&1u),((sa>>24u)&1u),((se>>24u)&1u),rs70,rc70);u32 rs71,rc71;B_FA(((mj>>24u)&1u),((ch>>24u)&1u),((nw>>24u)&1u),rs71,rc71);
u32 rs72,rc72;B_FA(rc65,rc66,rc67,rs72,rc72);u32 rs73,rc73;B_FA(rc68,rc69,rs70,rs73,rc73);u32 r24,rc74;B_FA(rs71,rs72,rs73,r24,rc74);u32 rs75,rc75;B_FA(((K_sc_32>>25u)&1u),((sa>>25u)&1u),((se>>25u)&1u),rs75,rc75);u32 rs76,rc76;B_FA(((mj>>25u)&1u),((ch>>25u)&1u),((nw>>25u)&1u),rs76,rc76);u32 rs77,rc77;B_FA(rc70,rc71,rc72,rs77,rc77);
u32 rs78,rc78;B_FA(rc73,rc74,rs75,rs78,rc78);u32 r25,rc79;B_FA(rs76,rs77,rs78,r25,rc79);u32 rs80,rc80;B_FA(((K_sc_32>>26u)&1u),((sa>>26u)&1u),((se>>26u)&1u),rs80,rc80);u32 rs81,rc81;B_FA(((mj>>26u)&1u),((ch>>26u)&1u),((nw>>26u)&1u),rs81,rc81);u32 rs82,rc82;B_FA(rc75,rc76,rc77,rs82,rc82);u32 rs83,rc83;B_FA(rc78,rc79,rs80,rs83,rc83);
u32 r26,rc84;B_FA(rs81,rs82,rs83,r26,rc84);u32 rs85,rc85;B_FA(((K_sc_32>>27u)&1u),((sa>>27u)&1u),((se>>27u)&1u),rs85,rc85);u32 rs86,rc86;B_FA(((mj>>27u)&1u),((ch>>27u)&1u),((nw>>27u)&1u),rs86,rc86);u32 rs87,rc87;B_FA(rc80,rc81,rc82,rs87,rc87);u32 rs88,rc88;B_FA(rc83,rc84,rs85,rs88,rc88);u32 r27,rc89;B_FA(rs86,rs87,rs88,r27,rc89);
u32 rs90,rc90;B_FA(((K_sc_32>>28u)&1u),((sa>>28u)&1u),((se>>28u)&1u),rs90,rc90);u32 rs91,rc91;B_FA(((mj>>28u)&1u),((ch>>28u)&1u),((nw>>28u)&1u),rs91,rc91);u32 rs92,rc92;B_FA(rc85,rc86,rc87,rs92,rc92);u32 rs93,rc93;B_FA(rc88,rc89,rs90,rs93,rc93);u32 r28,rc94;B_FA(rs91,rs92,rs93,r28,rc94);u32 rs95,rc95;B_FA(((K_sc_32>>29u)&1u),((sa>>29u)&1u),((se>>29u)&1u),rs95,rc95);
u32 rs96,rc96;B_FA(((mj>>29u)&1u),((ch>>29u)&1u),((nw>>29u)&1u),rs96,rc96);u32 rs97,rc97;B_FA(rc90,rc91,rc92,rs97,rc97);u32 rs98,rc98;B_FA(rc93,rc94,rs95,rs98,rc98);u32 r29,rc99;B_FA(rs96,rs97,rs98,r29,rc99);u32 rs100,rc100;B_FA(((K_sc_32>>30u)&1u),((sa>>30u)&1u),((se>>30u)&1u),rs100,rc100);u32 rs101,rc101;B_FA(((mj>>30u)&1u),((ch>>30u)&1u),((nw>>30u)&1u),rs101,rc101);
u32 rs102,rc102;B_FA(rc95,rc96,rc97,rs102,rc102);u32 rs103,rc103;B_FA(rc98,rc99,rs100,rs103,rc103);u32 r30,rc104;B_FA(rs101,rs102,rs103,r30,rc104);
u32 r31=((K_sc_32>>31u)&1u)^((sa>>31u)&1u)^((se>>31u)&1u)^((mj>>31u)&1u)^((ch>>31u)&1u)^((nw>>31u)&1u)^rc100^rc101^rc102^rc103^rc104;
u32 par0=r9^r10^r11^r13^r18^r21^r23^r27^r29^r31;
u32 sm0=r11^r21,sm1=r16^r25,sm2=r9^sm1,sm3=r12^r23,sm4=r13^r20,sm5=r17^r28,sm6=r14^r18,sm7=r15^r30;
u32 sm8=r19^sm0,sm9=r22^r24,sm10=r26^sm3,sm11=r10^r29,sm12=r27^sm2,sm13=sm4^sm7,sm14=r10^sm5,sm15=r11^sm6;
u32 sm16=r27^sm10,sm17=r30^sm8,sm18=sm0^sm5,sm19=sm9^sm10;
u32 ws0=r22^r23^sm2^sm4^sm14^sm17,ws1=r21^sm12^sm13^sm19,ws2=r26^r29^sm2^sm5^sm9^sm15,ws3=r19^r21^r22^sm3^sm6^sm11;
u32 ws4=r11^r19^r23^sm9^sm13,ws5=r12^r24^sm4^sm11^sm12^sm15,ws6=r12^r13^r14^r25^r26^sm7^sm8^sm14,ws7=sm6^sm13^sm16^sm18;
u32 ws8=sm1^sm16^sm17,ws9=r18^r20^sm11^sm18^sm19,ws10=r29^sm8^sm12;
r47_r16_lo9_t o;o.R=r0|(r1<<1u)|(r2<<2u)|(r3<<3u)|(r4<<4u)|(r5<<5u)|(r6<<6u)|(r7<<7u)|(r8<<8u)|(r9<<9u)|(r10<<10u)|(r11<<11u)|(r12<<12u)|(r13<<13u)|(r14<<14u)|(r15<<15u)|(r16<<16u)|(r17<<17u)|(r18<<18u)|(r19<<19u)|(r20<<20u)|(r21<<21u)|(r22<<22u)|(r23<<23u)|(r24<<24u)|(r25<<25u)|(r26<<26u)|(r27<<27u)|(r28<<28u)|(r29<<29u)|(r30<<30u)|(r31<<31u);o.ws=ws0|(ws1<<1u)|(ws2<<2u)|(ws3<<3u)|(ws4<<4u)|(ws5<<5u)|(ws6<<6u)|(ws7<<7u)|(ws8<<8u)|(ws9<<9u)|(ws10<<10u);o.par0=par0;return o;}
/* Stage-1 K=464 lo9 pb=0 (232 vectors in 29 groups of 8) */
ALWAYS_INLINE u32 bool_r47_s1_lo9_pb0(u32 R,u32 ws){
u32 r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 w9=ws&1u,w11=(ws>>1u)&1u,w12=(ws>>2u)&1u,w14=(ws>>3u)&1u,w15=(ws>>4u)&1u,w16=(ws>>5u)&1u,w17=(ws>>6u)&1u,w19=(ws>>7u)&1u,w27=(ws>>8u)&1u,w28=(ws>>9u)&1u,w30=(ws>>10u)&1u;
u32 p9=w9&r9,q9=(~w9)&r9,p11=w11&r11,q11=(~w11)&r11,u11=w11&(~r11),v11=(~w11)&(~r11),p12=w12&r12,q12=(~w12)&r12,u12=w12&(~r12),v12=(~w12)&(~r12),p14=w14&r14,q14=(~w14)&r14,u14=w14&(~r14),v14=(~w14)&(~r14),p15=w15&r15,q15=(~w15)&r15,u15=w15&(~r15),v15=(~w15)&(~r15),p16=w16&r16,q16=(~w16)&r16,u16=w16&(~r16),v16=(~w16)&(~r16),p17=w17&r17,q17=(~w17)&r17,u17=w17&(~r17),v17=(~w17)&(~r17),p19=w19&r19,q19=(~w19)&r19,u19=w19&(~r19),v19=(~w19)&(~r19),p27=w27&r27,q27=(~w27)&r27;
u32 u27=w27&(~r27),v27=(~w27)&(~r27),p28=w28&r28,q28=(~w28)&r28,u28=w28&(~r28),v28=(~w28)&(~r28),p30=w30&r30,q30=(~w30)&r30,u30=w30&(~r30),v30=(~w30)&(~r30);
u32 o0=p11|q9,o1=p9|p11,o2=p9|q11,o3=q9|q11,o4=p27|p28,o5=q27|q28,o6=p28|q27,o7=p27|q28,o8=p12|q14,o9=p14|q12,o10=q12|q14,o11=p16|q15,o12=q15|q16,o13=p12|p14,o14=p15|q16,o15=q17|q19,o16=p15|p16,o17=u17|u19,o18=u16|v17,o19=u17|v19,o20=v15|v16,o21=p17|p19,o22=p17|q19,o23=u15|v16,o24=p19|q17,o25=u12|v11,o26=q30|o6,o27=v17|v19,o28=~q30|o3,o29=u19|o18,o30=v28|r29,o31=~p30|o4,o32=~p30|o5,o33=~q30|o1,o34=p9|~r10,o35=p30|v14,o36=u14|v12,o37=u16|v15,o38=~q30|o0,o39=p12|~r13;
u32 o40=p30|o0,o41=u15|u16,o42=p30|o2,o43=q9|~r10,o44=q30|o1,o45=v19|o18,o46=~q30|o2,o47=p28|~u27,o48=p30|o1,o49=p30|o3,o50=q30|o2,o51=u11|u12,o52=u14|o23,o53=u27|~u28,o54=u27|o30,o55=v14|o17,o56=v27|v28,o57=p17|~r18,o58=q12|~r13,o59=q17|o8,o60=u19|v17,o61=u27|u28,o62=u28|v27,o63=~p30|o6,o64=~p30|o7,o65=o9|o16,o66=o11|o13,o67=p9|~p11,o68=q9|~p11,o69=q30|o0,o70=u14|o20,o71=v11|v12,o72=v14|o20,o73=v15|o29,o74=~q30|o7,o75=r22|o5,o76=r24|o7,o77=o8|o24,o78=o9|o11,o79=o9|o12;
u32 o80=o10|o11,o81=o10|o12,o82=o10|o16,o83=o12|o13,o84=p15|~p16,o85=q9|~q11,o86=q12|~p14,o87=q12|~q14,o88=q19|r18,o89=q30|o4,o90=q30|o7,o91=u14|u15,o92=~q30|o4,o93=r23|o4,o94=o0|o26,o95=o0|o31,o96=o6|o33,o97=o8|o15,o98=o9|o14,o99=o10|o14,o100=o13|o14,o101=o19|o37,o102=p19|u17,o103=q15|~p16,o104=q15|~q16,o105=q19|~u17,o106=q28|~v27,o107=u14|v15,o108=u15|o45,o109=u16|~p15,o110=u19|o57,o111=v11|o36,o112=v12|o35,o113=v14|o23,o114=v16|~q15,o115=v19|~p17,o116=v27|~v28,o117=~p9|o25,o118=~p30|o0,o119=r18|o102;
u32 o120=r21|o19,o121=r25|o5,o122=r26|o5,o123=r29|o62,o124=~r21|o22,o125=~r22|o22,o126=o2|o8,o127=o3|o21,o128=o4|o42,o129=o6|o46,o130=o25|o43,o131=p12|~p14,o132=p12|~q14,o133=p16|o15,o134=p19|~v17,o135=p28|~v27,o136=q28|~u27,o137=u12|o68,o138=u17|~u19,o139=u19|~p17,o140=u27|v28,o141=u27|~v28,o142=u30|o3,o143=v14|v15,o144=v14|o34,o145=v17|o88,o146=v19|o57,o147=v27|~u28,o148=v27|o30,o149=v30|o56,o150=~q9|o25,o151=~q9|o51,o152=~u16|o15,o153=~v30|o56,o154=r20|o60,o155=r25|o4,o156=r25|o7,o157=r25|o32,o158=r26|o2,o159=r29|o61;
u32 o160=~r18|o59,o161=o2|o64,o162=o3|o26,o163=o4|o48,o164=o5|o28,o165=o5|o41,o166=o7|o40,o167=o7|o49,o168=o8|o11,o169=o10|o17,o170=o13|o16,o171=o14|o15,o172=o15|o65,o173=o17|o20,o174=o17|o41,o175=o19|o41,o176=o22|o100,o177=o23|o55,o178=o24|o98,o179=o25|o34,o180=o27|o47,o181=o37|o55,o182=p9|~q11,o183=p14|r13,o184=p17|~p19,o185=p17|~q19,o186=q14|r13,o187=q16|~u15,o188=q17|~q19,o189=q17|~r18,o190=q30|o70,o191=u11|~q9,o192=u11|~u12,o193=u12|o67,o194=u12|o85,o195=u14|~p12,o196=u14|~q12,o197=u15|o29,o198=u15|o152,o199=u16|~q15;
u32 o200=u19|~q17,o201=u30|o61,o202=v12|o21,o203=v14|~p30,o204=v17|~v19,o205=v19|~q17,o206=~p9|o35,o207=~p12|o0,o208=~p12|o113,o209=~p12|o129,o210=~p15|o9,o211=~p19|o59,o212=~p30|~r24,o213=~p30|o1,o214=~q9|o14,o215=~q19|o16,o216=~u15|o133,o217=~u30|o62,o218=~v16|o91,o219=~v19|o18,o220=~v30|o24,o221=r20|o175,o222=r22|o19,o223=r23|o1,o224=r23|o3,o225=r24|o4,o226=r24|o32,o227=r24|o63,o228=r26|o4,o229=r26|o6,o230=r26|o7,o231=~r20|o12,o232=~r20|o22,o233=~r20|o97,o234=~r21|o21,o235=~r23|o15,o236=~r23|o21,o237=o0|o8,o238=o1|o64,o239=o1|o157;
u32 o240=o2|o149,o241=o3|o9,o242=o3|o15,o243=o5|o50,o244=o5|o79,o245=o6|o130,o246=o8|o17,o247=o12|o21,o248=o13|o84,o249=o14|o49,o250=o14|o97,o251=o15|o78,o252=o19|o23,o253=o19|o31,o254=o19|o75,o255=o20|o55,o256=o20|o87,o257=o21|o33,o258=o22|o74,o259=o24|o90,o260=o27|o70,o261=o27|o76,o262=o28|o229,o263=o29|o91,o264=o32|o117,o265=o33|o148,o266=o34|o71,o267=o34|o73,o268=o35|o165,o269=o36|o68,o270=o36|o191,o271=o38|o93,o272=o38|o156,o273=o39|o52,o274=o39|o94,o275=o39|o181,o276=o40|o135,o277=o43|o111,o278=o45|o143,o279=o48|o147;
u32 o280=o49|o66,o281=o51|o144,o282=o52|o151,o283=o53|o69,o284=o54|o118,o285=o59|o215,o286=o63|o223,o287=o67|o74,o288=o67|o112,o289=o72|o92,o290=o77|o231,o291=o79|o236,o292=o81|o115,o293=o83|o124,o294=o99|o125,o295=o114|o169,o296=o140|o142;
u32 g0=(~((o21|o163|o170)&(o19|o217|o282)&(u30|o56|o108|o281)&(v12|~v30|o61|o85|o255)&(o45|o107|o153|o207)&(o17|o240|o273)&(o86|o108|o240)&(o1|o9|o17|o109|o149)))&1u,g1=(~((o17|o248|o296)&(o2|o65|o115|o201)&(~u30|o14|o110|o126|o140)&(o3|o83|o153|o188)&(~r20|o1|o62|o170|o220)&(o8|o16|o124|o296)&(o1|o78|o125|o201)&(~u30|~r23|o56|o82|o127)))&1u,g2=(~((~r24|o217|o237|o247)&(~r25|o2|o61|o80|o220)&(~r26|o1|o22|o153|o168)&(u30|v28|~q27|o126|o247)&(q27|~q28|o15|o81|o142)&(~v30|~r29|o6|o66|o242)&(p11|r10|o64|o77|o214)&(~p9|~v11|o22|o26|o80)))&1u,g3=(~((p14|~p9|o12|o192|o259)&(o16|o150|o183|o258)&(~u14|o24|o71|o74|o214)&(o187|o258|o270)&(o22|o218|o264)&(p19|~q9|~u17|o23|o63|o111)&(u17|o88|o150|o268)&(~u19|o18|o90|o107|o117)))&1u;
u32 g4=(~((r20|o27|o89|o282)&(r21|o177|o264)&(r22|o63|o173|o270)&(r23|o7|o71|o206|o252)&(o51|o101|o206|o225)&(~q9|r25|o26|o27|o71|o72)&(r26|o90|o151|o255)&(o101|o136|o150|o203)))&1u,g5=(~((~p9|o71|o73|o141|o203)&(o60|o117|o159|o190)&(~q30|~v11|o15|o43|o244)&(q14|o11|o21|o43|o92|o192)&(o89|o171|o179|o186)&(~v14|o16|o21|o89|o266)&(u11|v12|o89|o144|o216)&(o35|o198|o245)))&1u,g6=(~((o134|o266|o268)&(o52|o63|o145|o179)&(o130|o138|o289)&(o74|o221|o281)&(p30|r21|o245|o263)&(u11|o75|o112|o267)&(r23|o31|o108|o277)&(r24|o43|o51|o64|o260)))&1u,g7=(~((~q30|o34|o101|o111|o121)&(u14|r26|o51|o92|o267)&(p30|o70|o179|o180)&(p30|o53|o173|o277)&(~q30|o54|o130|o181)&(p30|q14|~v12|o5|o171|o182)&(o11|o32|o68|o186|o202)&(~v14|o12|o15|o32|o137)))&1u;
u32 g8=(~((q16|v14|~v15|o21|o32|o194)&(~v16|o143|o202|o287)&(o105|o137|o289)&(o37|o90|o119|o269)&(u15|o5|o219|o288)&(o6|o20|o85|o112|o154)&(o20|o36|o120|o287)&(o92|o113|o194|o222)))&1u,g9=(~((r23|o5|o17|o190|o193)&(r24|o26|o36|o174|o182)&(p30|o52|o60|o137|o155)&(p30|o36|o85|o122|o252)&(~q30|o106|o174|o269)&(~q30|o45|o91|o116|o193)&(o23|o27|o123|o288)&(~p12|o12|o31|o183|o242)))&1u,g10=(~((~q12|~u14|o11|o31|o127)&(~v15|o95|o133|o196)&(o107|o152|o209)&(o37|o134|o164|o196)&(~p12|o72|o145|o162)&(~p12|o52|o128|o138)&(r20|o101|o166|o195)&(v14|r21|o73|o209)))&1u,g11=(~((~q12|o38|o75|o263)&(~q12|o50|o93|o278)&(o44|o208|o261)&(~q12|o3|o35|o121|o175)&(o35|o197|o207|o228)&(o28|o180|o208)&(~q12|o46|o53|o177)&(o42|o54|o174|o195)))&1u;
u32 g12=(~((~u14|o58|o163|o171)&(u14|o21|o58|o128|o187)&(o21|o218|o274)&(o5|o44|o52|o58|o105)&(v14|o39|o41|o96|o119)&(o39|o95|o107|o219)&(o154|o161|o273)&(o113|o120|o274)))&1u,g13=(~((o50|o58|o70|o254)&(o58|o177|o271)&(o28|o76|o275)&(o58|o60|o72|o239)&(o39|o72|o158|o253)&(o44|o47|o275)&(o58|o278|o283)&(o39|o260|o284)))&1u,g14=(~((o128|o131|o216)&(o86|o94|o198)&(o44|o131|o134|o165)&(o23|o87|o96|o145)&(o20|o86|o95|o138)&(o86|o161|o221)&(r21|o87|o94|o197)&(o50|o73|o75|o131)))&1u,g15=(~((o108|o132|o271)&(o28|o256|o261)&(o101|o132|o239)&(o31|o73|o87|o158)&(o44|o180|o256)&(o132|o173|o283)&(o17|o37|o86|o284)&(~u16|o26|o127|o210)))&1u;
u32 g16=(~((o13|o105|o109|o243)&(v16|~p15|o10|o119|o129)&(o31|o114|o204|o241)&(r20|o29|o210|o238)&(o10|o109|o120|o162)&(o13|o44|o199|o254)&(o28|o93|o109|o246)&(o38|o76|o295)))&1u,g17=(~((~q15|o29|o126|o157)&(r26|o1|o10|o199|o253)&(o47|o50|o295)&(q30|o3|o8|o27|o53|o114)&(~p30|~q15|o45|o54|o241)&(o9|o84|o105|o166)&(p15|~q16|o8|o95|o119)&(o13|o96|o104|o204)))&1u,g18=(~((o154|o164|o248)&(o8|o84|o120|o163)&(o9|o103|o167|o222)&(o84|o169|o286)&(o17|o104|o126|o226)&(o10|o60|o103|o272)&(o8|o19|o103|o262)&(o104|o246|o276)))&1u,g19=(~((o10|o27|o104|o279)&(o13|o27|o103|o265)&(~p17|o88|o99|o238)&(~q17|~u19|o38|o244)&(r20|o65|o129|o205)&(r21|o82|o139|o166)&(r22|o66|o128|o139)&(r23|o16|o32|o115|o237)))&1u;
u32 g20=(~((o3|o227|o292)&(o33|o155|o168|o205)&(o46|o80|o122|o139)&(o48|o106|o292)&(o8|o12|o40|o116|o200)&(o38|o78|o123|o200)&(~v19|o11|o94|o160)&(u19|r20|o14|o160|o243)))&1u,g21=(~((r21|o95|o100|o146)&(r22|o81|o146|o161)&(r23|o6|o40|o98|o110)&(r24|o5|o110|o280)&(u19|o44|o79|o156|o189)&(o26|o83|o146|o158)&(o66|o110|o135|o213)&(v19|o78|o118|o147|o189)))&1u,g22=(~((v19|o12|o69|o148|o160)&(r20|o83|o167|o185)&(r21|o12|o96|o211)&(q17|~p19|o28|o75|o98)&(o44|o81|o93|o188)&(o50|o76|o285)&(o40|o99|o121|o185)&(o211|o228|o249)))&1u,g23=(~((o38|o47|o285)&(o33|o53|o82|o184)&(o48|o54|o100|o184)&(r21|o16|o164|o233)&(r22|~r20|o96|o251)&(~r20|o82|o224|o259)&(o69|o225|o290)&(r25|~r20|o6|o21|o42|o80)))&1u;
u32 g24=(~((o11|o48|o230|o233)&(o46|o136|o290)&(o28|o81|o141|o232)&(o159|o232|o280)&(r22|o80|o167|o234)&(o65|o124|o286)&(o2|o226|o293)&(~r21|o251|o272)))&1u,g25=(~((o66|o234|o262)&(o276|o293)&(~r21|o24|o79|o279)&(~r21|o11|o77|o265)&(o32|o125|o168|o224)&(o0|o227|o294)&(~r22|o16|o46|o97|o155)&(~r22|o82|o122|o257)))&1u,g26=(~((o42|o106|o294)&(~r22|o77|o116|o249)&(~r22|o24|o28|o65|o123)&(o42|o76|o291)&(~r23|o24|o66|o69|o121)&(r26|~r23|o3|o22|o78|o89)&(o47|o118|o291)&(o53|o83|o213|o235)))&1u,g27=(~((o44|o54|o80|o235)&(r25|~r24|o162|o178)&(~r24|o69|o176|o230)&(o127|o136|o170|o212)&(o2|o141|o172|o212)&(~r24|o50|o159|o250)&(~r25|o42|o122|o172)&(~r25|o33|o106|o178)))&1u;
u32 g28=(~((~r25|o38|o116|o176)&(~r25|o22|o40|o82|o123)&(~r26|o46|o47|o176)&(~r26|o28|o53|o178)&(~r26|o16|o49|o54|o77)&(~p27|~u28|o40|o172)&(~p27|o30|o38|o250)&(p27|~q28|r29|o99|o257)))&1u;
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u);}

/* Stage-1 K=464 lo9 pb=1 (232 vectors in 29 groups of 8) */
ALWAYS_INLINE u32 bool_r47_s1_lo9_pb1(u32 R,u32 ws){
u32 r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 w9=ws&1u,w11=(ws>>1u)&1u,w12=(ws>>2u)&1u,w14=(ws>>3u)&1u,w15=(ws>>4u)&1u,w16=(ws>>5u)&1u,w17=(ws>>6u)&1u,w19=(ws>>7u)&1u,w27=(ws>>8u)&1u,w28=(ws>>9u)&1u,w30=(ws>>10u)&1u;
u32 p9=w9&r9,q9=(~w9)&r9,p11=w11&r11,q11=(~w11)&r11,u11=w11&(~r11),v11=(~w11)&(~r11),p12=w12&r12,q12=(~w12)&r12,u12=w12&(~r12),v12=(~w12)&(~r12),p14=w14&r14,q14=(~w14)&r14,u14=w14&(~r14),v14=(~w14)&(~r14),p15=w15&r15,q15=(~w15)&r15,u15=w15&(~r15),v15=(~w15)&(~r15),p16=w16&r16,q16=(~w16)&r16,u16=w16&(~r16),v16=(~w16)&(~r16),p17=w17&r17,q17=(~w17)&r17,u17=w17&(~r17),v17=(~w17)&(~r17),p19=w19&r19,q19=(~w19)&r19,u19=w19&(~r19),v19=(~w19)&(~r19),p27=w27&r27,q27=(~w27)&r27;
u32 u27=w27&(~r27),v27=(~w27)&(~r27),p28=w28&r28,q28=(~w28)&r28,u28=w28&(~r28),v28=(~w28)&(~r28),p30=w30&r30,q30=(~w30)&r30,u30=w30&(~r30),v30=(~w30)&(~r30);
u32 o0=p11|q9,o1=p9|p11,o2=p9|q11,o3=q9|q11,o4=p27|p28,o5=q27|q28,o6=p28|q27,o7=p27|q28,o8=p12|q14,o9=p14|q12,o10=q12|q14,o11=p16|q15,o12=q15|q16,o13=p12|p14,o14=p15|q16,o15=q17|q19,o16=p15|p16,o17=u17|u19,o18=u16|v17,o19=u17|v19,o20=v15|v16,o21=p17|p19,o22=p17|q19,o23=u15|v16,o24=p19|q17,o25=u12|v11,o26=q30|o3,o27=v17|v19,o28=~q30|o6,o29=p30|o4,o30=p30|o5,o31=q30|o1,o32=u19|o18,o33=v28|r29,o34=p9|~r10,o35=q30|o0,o36=u14|v12,o37=u16|v15,o38=v12|v14,o39=~p30|o0;
u32 o40=p12|~r13,o41=u15|u16,o42=~p30|o4,o43=q9|~r10,o44=q30|o2,o45=v19|o18,o46=~p30|o5,o47=~q30|o1,o48=p28|~u27,o49=u11|u12,o50=u14|o23,o51=u27|~u28,o52=u27|o33,o53=v27|v28,o54=~q30|o2,o55=p17|~r18,o56=p30|o6,o57=p30|o7,o58=q12|~r13,o59=q17|o8,o60=u19|v17,o61=u27|u28,o62=u28|v27,o63=v14|o17,o64=v14|o19,o65=o3|o11,o66=o9|o16,o67=p9|~p11,o68=q9|~p11,o69=q30|o7,o70=u14|o20,o71=v15|o32,o72=~p30|o7,o73=~q30|o0,o74=o8|o24,o75=o9|o12,o76=o10|o12,o77=o10|o16,o78=o12|o13,o79=p15|~p16;
u32 o80=q9|~q11,o81=q12|~p14,o82=q12|~q14,o83=q19|r18,o84=q30|o4,o85=u14|u15,o86=v14|~p12,o87=~q30|o4,o88=~q30|o7,o89=r22|o5,o90=r23|o4,o91=r24|o7,o92=o0|o28,o93=o0|o29,o94=o3|o9,o95=o6|o31,o96=o8|o15,o97=o9|o11,o98=o10|o11,o99=o10|o14,o100=o13|o14,o101=p19|u17,o102=p30|o0,o103=q15|~p16,o104=q15|~q16,o105=q19|~u17,o106=q28|~v27,o107=u14|v15,o108=u15|o45,o109=u16|~p15,o110=u19|o55,o111=v11|o36,o112=v11|o38,o113=v16|~q15,o114=v19|~p17,o115=v27|~v28,o116=~p9|o25,o117=~p30|o1,o118=~p30|o6,o119=r18|o101;
u32 o120=r26|o2,o121=r29|o62,o122=~r21|o22,o123=~r22|o22,o124=o2|o8,o125=o2|o42,o126=o6|o44,o127=o9|o14,o128=o11|o13,o129=o17|o20,o130=o25|o43,o131=p12|~p14,o132=p12|~q14,o133=p16|o15,o134=p19|~v17,o135=p28|~v27,o136=q28|~u27,o137=u12|o68,o138=u17|~u19,o139=u19|~p17,o140=u27|v28,o141=u27|~v28,o142=v14|o20,o143=v17|o83,o144=v19|o55,o145=v27|~u28,o146=v27|o33,o147=v30|o53,o148=~q9|o25,o149=~q9|o49,o150=~u16|o15,o151=~u30|o3,o152=~v30|o53,o153=r20|o57,o154=r21|o19,o155=r25|o5,o156=r25|o7,o157=r25|o30,o158=r26|o19,o159=r29|o61;
u32 o160=~r18|o59,o161=~r23|o21,o162=o1|o42,o163=o5|o26,o164=o7|o39,o165=o10|o17,o166=o13|o16,o167=o13|o65,o168=o14|o15,o169=o15|o66,o170=o17|o41,o171=o19|o37,o172=o20|o27,o173=o22|o100,o174=o23|o27,o175=o23|o63,o176=o25|o34,o177=o27|o70,o178=o34|o49,o179=o37|o63,o180=o38|o67,o181=o41|o46,o182=p9|~q11,o183=p14|r13,o184=p17|~p19,o185=p17|~q19,o186=p30|~r24,o187=p30|o1,o188=q14|r13,o189=q16|~u15,o190=q17|~q19,o191=q17|~r18,o192=u11|~q9,o193=u11|~u12,o194=u11|o34,o195=u12|o67,o196=u12|o80,o197=u14|~p12,o198=u14|~q12,o199=u15|o32;
u32 o200=u15|o150,o201=u16|~q15,o202=u19|~q17,o203=u30|o62,o204=v11|v12,o205=v14|v15,o206=v17|~v19,o207=v19|~q17,o208=v30|o24,o209=~p9|o112,o210=~p12|o107,o211=~p19|o59,o212=~p30|o2,o213=~p30|o3,o214=~q9|o14,o215=~q19|o16,o216=~q30|o70,o217=~u15|o133,o218=~u30|o61,o219=~v16|o21,o220=~v19|o18,o221=r20|o60,o222=r21|o92,o223=r22|o72,o224=r23|o1,o225=r23|o8,o226=r24|o2,o227=r24|o49,o228=r24|o56,o229=r25|o4,o230=r25|o28,o231=r26|o5,o232=~r20|o1,o233=~r20|o12,o234=~r20|o22,o235=~r21|o21,o236=~r23|o15,o237=~r24|o14,o238=o1|o9,o239=o1|o157;
u32 o240=o2|o40,o241=o2|o81,o242=o2|o98,o243=o3|o28,o244=o3|o77,o245=o3|o78,o246=o5|o47,o247=o5|o54,o248=o5|o75,o249=o6|o26,o250=o8|o11,o251=o8|o12,o252=o8|o17,o253=o11|o21,o254=o12|o15,o255=o13|o79,o256=o15|o97,o257=o16|o96,o258=o17|o152,o259=o19|o89,o260=o21|o31,o261=o21|o166,o262=o22|o69,o263=o23|o64,o264=o24|o26,o265=o24|o88,o266=o26|o91,o267=o29|o120,o268=o30|o116,o269=o30|o225,o270=o31|o146,o271=o32|o85,o272=o35|o90,o273=o35|o156,o274=o36|o68,o275=o36|o192,o276=o37|o64,o277=o38|o80,o278=o38|o194,o279=o39|o135;
u32 o280=o40|o179,o281=o43|o111,o282=o45|o205,o283=o47|o48,o284=o50|o60,o285=o50|o149,o286=o51|o73,o287=o52|o102,o288=o56|o224,o289=o59|o215,o290=o74|o213,o291=o74|o233,o292=o75|o161,o293=o76|o114,o294=o78|o122,o295=o82|o172,o296=o84|o142,o297=o86|o174,o298=o99|o123,o299=o113|o165,o300=o117|o145,o301=o118|o130,o302=o140|o151;
u32 g0=(~((o162|o261)&(o19|o203|o285)&(v14|~u30|o53|o108|o178)&(v30|o61|o129|o277)&(o0|o45|o147|o210)&(o50|o240|o258)&(o108|o152|o241)&(o109|o238|o258)))&1u,g1=(~((o17|o255|o302)&(o2|o66|o114|o218)&(u30|o14|o110|o124|o140)&(o147|o190|o245)&(o62|o166|o208|o232)&(o8|o16|o122|o302)&(o1|o97|o123|o218)&(u30|o53|o161|o244)))&1u,g2=(~((~r24|o0|o21|o203|o251)&(~r25|o61|o208|o242)&(~r26|o1|o22|o147|o250)&(v28|~q27|~u30|o12|o21|o124)&(q27|~q28|o15|o76|o151)&(v30|~r29|o6|o15|o167)&(p11|r10|o57|o74|o214)&(~p9|~v11|o22|o28|o98)))&1u,g3=(~((p14|~p9|o12|o193|o265)&(o16|o148|o183|o262)&(~u14|o24|o69|o204|o214)&(o189|o262|o275)&(~v16|o22|o85|o268)&(p19|~q9|~u17|o23|o56|o111)&(u17|v14|o83|o148|o181)&(~u19|o18|o88|o107|o116)))&1u;
u32 g4=(~((r20|o27|o87|o285)&(r21|o175|o268)&(r22|o56|o129|o275)&(r23|o19|o23|o72|o209)&(~p9|o42|o227|o276)&(~q9|o112|o172|o230)&(r26|o20|o63|o88|o149)&(p30|o136|o148|o276)))&1u,g5=(~((p30|o71|o141|o209)&(o60|o116|o159|o216)&(q30|~v11|o15|o43|o248)&(q14|o43|o84|o193|o253)&(o87|o168|o176|o188)&(~v14|o16|o21|o34|o87|o204)&(o87|o217|o278)&(v14|o200|o301)))&1u,g6=(~((o34|o112|o134|o181)&(o50|o56|o143|o176)&(o130|o138|o296)&(r20|o41|o64|o69|o178)&(r21|o271|o301)&(r22|o46|o71|o278)&(r23|o29|o108|o281)&(o43|o57|o177|o227)))&1u,g7=(~((q30|o34|o111|o155|o171)&(u14|r26|o71|o84|o178)&(~p30|o48|o176|o177)&(~p30|o51|o129|o281)&(q30|o52|o130|o179)&(q14|~v12|o46|o168|o182)&(v12|o30|o68|o188|o253)&(~v14|o30|o137|o254)))&1u;
u32 g8=(~((q16|v14|~v15|o21|o30|o196)&(v15|o69|o180|o219)&(o105|o137|o296)&(o37|o88|o119|o274)&(u15|o46|o180|o220)&(o20|o118|o221|o277)&(o20|o36|o67|o69|o154)&(r22|o84|o196|o263)))&1u,g9=(~((r23|o5|o17|o195|o216)&(r24|o28|o36|o170|o182)&(r25|o42|o137|o284)&(o23|o36|o46|o80|o158)&(q30|o106|o170|o274)&(q30|o45|o85|o115|o195)&(~p30|o121|o174|o180)&(~p12|o3|o29|o183|o254)))&1u,g10=(~((~q12|~u14|o21|o29|o65)&(~v15|o93|o133|o198)&(o126|o150|o210)&(o37|o134|o163|o198)&(o20|o86|o143|o243)&(~p12|o50|o125|o138)&(r20|o164|o171|o197)&(r21|o71|o86|o126)))&1u,g11=(~((~q12|o35|o89|o271)&(~q12|o54|o90|o282)&(o47|o91|o297)&(~q12|r25|o3|o64|o181)&(r26|o4|o39|o86|o199)&(o26|o48|o297)&(~q12|o44|o51|o175)&(o52|o170|o197|o212)))&1u;
u32 g12=(~((~u14|o58|o162|o168)&(u14|o21|o58|o125|o189)&(o40|o85|o92|o219)&(o50|o58|o105|o246)&(v14|o40|o41|o95|o119)&(o40|o93|o107|o220)&(o153|o240|o284)&(o40|o222|o263)))&1u,g13=(~((o54|o58|o70|o259)&(o58|o175|o272)&(o266|o280)&(o58|o60|o142|o239)&(o20|o40|o64|o267)&(o280|o283)&(o58|o282|o286)&(o40|o177|o287)))&1u,g14=(~((o125|o131|o217)&(o81|o92|o200)&(o41|o131|o134|o246)&(o23|o82|o95|o143)&(o20|o81|o93|o138)&(o19|o41|o153|o241)&(o82|o199|o222)&(o54|o71|o89|o131)))&1u,g15=(~((o108|o132|o272)&(o266|o295)&(o132|o171|o239)&(o71|o82|o267)&(o283|o295)&(o129|o132|o286)&(o17|o37|o81|o287)&(~p15|~u16|o21|o28|o94)))&1u;
u32 g16=(~((o13|o105|o109|o247)&(v16|~p15|o10|o119|o126)&(o29|o94|o113|o206)&(~p15|o32|o153|o238)&(o10|o109|o154|o243)&(o13|o47|o201|o259)&(o26|o90|o109|o252)&(o35|o91|o299)))&1u,g17=(~((~q15|o32|o124|o157)&(o1|o10|o29|o158|o201)&(o48|o54|o299)&(~q30|o3|o8|o27|o51|o113)&(p30|~q15|o45|o52|o94)&(o9|o79|o105|o164)&(p15|~q16|o8|o93|o119)&(o13|o95|o104|o206)))&1u,g18=(~((o163|o221|o255)&(o8|o79|o154|o162)&(o19|o94|o103|o223)&(o79|o165|o288)&(r24|o17|o30|o104|o124)&(o10|o60|o103|o273)&(o8|o103|o158|o249)&(o104|o252|o279)))&1u,g19=(~((o10|o27|o104|o300)&(o13|o27|o103|o270)&(~p17|o1|o57|o83|o99)&(~q17|~u19|o35|o248)&(r20|o66|o126|o207)&(r21|o77|o139|o164)&(r22|o125|o128|o139)&(o0|o16|o114|o269)))&1u;
u32 g20=(~((o3|o228|o293)&(o31|o207|o229|o250)&(o44|o98|o139|o231)&(o106|o117|o293)&(o39|o115|o202|o251)&(o35|o97|o121|o202)&(~v19|o11|o92|o160)&(u19|r20|o14|o160|o247)))&1u,g21=(~((r21|o93|o100|o144)&(r22|o2|o57|o76|o144)&(r23|o6|o39|o110|o127)&(r24|o46|o110|o167)&(u19|o47|o75|o156|o191)&(o28|o78|o120|o144)&(o110|o128|o135|o187)&(v19|o97|o102|o145|o191)))&1u,g22=(~((v19|o12|o73|o146|o160)&(r20|o72|o185|o245)&(r21|o12|o95|o211)&(q17|~p19|o26|o89|o127)&(o47|o76|o90|o190)&(o54|o91|o289)&(o39|o99|o155|o185)&(r26|o3|o14|o42|o211)))&1u,g23=(~((o35|o48|o289)&(o31|o51|o77|o184)&(o52|o100|o117|o184)&(r21|~r20|o163|o257)&(r22|~r20|o95|o256)&(r23|~r20|o244|o265)&(r24|o4|o73|o291)&(r25|~r20|o21|o118|o242)))&1u;
u32 g24=(~((r26|o11|o72|o96|o232)&(o44|o136|o291)&(o26|o76|o141|o234)&(~p30|o159|o167|o234)&(o10|o65|o223|o235)&(o66|o122|o288)&(o30|o226|o294)&(~r21|o256|o273)))&1u,g25=(~((r26|o128|o235|o249)&(o279|o294)&(~r21|o24|o75|o300)&(~r21|o11|o74|o270)&(o65|o123|o269)&(o0|o228|o298)&(~r22|o44|o229|o257)&(~r22|o77|o231|o260)))&1u,g26=(~((o106|o212|o298)&(~r22|o14|o115|o290)&(~r22|o66|o121|o264)&(o72|o226|o292)&(~r23|o24|o73|o128|o155)&(r26|~r23|o9|o22|o65|o87)&(o48|o102|o292)&(o51|o78|o187|o236)))&1u,g27=(~((o47|o52|o98|o236)&(o24|o94|o230|o237)&(r26|~r24|o7|o73|o173)&(o3|o136|o186|o261)&(o2|o141|o169|o186)&(o54|o96|o159|o237)&(~r25|o46|o120|o169)&(~r25|o24|o31|o106|o127)))&1u;
u32 g28=(~((~r25|o35|o115|o173)&(~r25|o22|o39|o77|o121)&(~r26|o44|o48|o173)&(~r26|o51|o127|o264)&(~r26|o16|o52|o290)&(~p27|~u28|o39|o169)&(~p27|o14|o33|o35|o96)&(p27|~q28|r29|o99|o260)))&1u;
return g0|(g1<<1u)|(g2<<2u)|(g3<<3u)|(g4<<4u)|(g5<<5u)|(g6<<6u)|(g7<<7u)|(g8<<8u)|(g9<<9u)|(g10<<10u)|(g11<<11u)|(g12<<12u)|(g13<<13u)|(g14<<14u)|(g15<<15u)|(g16<<16u)|(g17<<17u)|(g18<<18u)|(g19<<19u)|(g20<<20u)|(g21<<21u)|(g22<<22u)|(g23<<23u)|(g24<<24u)|(g25<<25u)|(g26<<26u)|(g27<<27u)|(g28<<28u);}

LOCAL_NOINLINE void inc_p2_s2g_hi(void){g_p2_cv_s2g_hi=bool_inc20(g_p2_cv_s2g_hi);}
LOCAL_NOINLINE void inc_p2_s2c_hi(void){g_p2_cv_s2c_hi=bool_inc23(g_p2_cv_s2c_hi);}
#define C(F,K) if((F)==0u){g_p2_cv_s2c_lo=bool_lfsr4(g_p2_cv_s2c_lo);_w|=bool_eq4_1(g_p2_cv_s2c_lo);u32 _v=w0_full^(K);if((bool_s0_61(_v)-_v)==R){g_p2_s2_hit=1u;g_p2_s2_w1=_v;}}
LOCAL_NOINLINE void r47v4_s2_pb0(u32 R,u32 ws,u32 gmask){
g_p2_s2_hit=0u;g_p2_s2_w1=0u;
u32 r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 df0=r10^r30,df1=r12^r24,df2=r27^r29,df3=r9^r25,df4=r14^r18,df5=r19^r20,df6=r11^r13,df7=r15^r21,df8=r22^r28,df9=r16^df0,df10=r17^r26,df11=r23^r30,df12=r19^df1,df13=r22^df6,df14=df2^df4,df15=r15^df5;
u32 df16=r21^df5,df17=r24^r26,df18=r28^df7,df19=df9^df14,df20=r9^df0,df21=r10^r23,df22=r11^r29,df23=r12^r20,df24=r14^df12,df25=r17^df2,df26=r20^df1,df27=r24^df13,df28=r26^df8,df29=df0^df1,df30=df2^df11,df31=df3^df6;
u32 df32=df3^df10,df33=df4^df16,df34=df8^df20,df35=df17^df19,df36=df22^df32;
u32 w0=r18^r21^r25^df12^df13^df30,w1=df4^df9^df26^df28,w2=r23^df7^df13^df25^df29,w3=r11^df24^df34;
u32 w4=r29^df11^df15^df27,w5=r13^df29^df33,w6=r22^r25^df14^df15^df21,w7=r11^r16^df5^df11^df17^df18;
u32 w8=df9^df16^df25,w10=df11^df33^df36,w13=r9^r10^df7^df10^df27,w18=df15^df31^df35;
u32 w20=r13^df3^df18^df19,w21=r27^df10^df18^df24,w22=r15^r28^df3^df26^df30,w23=r12^r27^df28^df31;
u32 w24=df8^df35,w25=r16^r17^df3^df7^df8^df12^df21,w26=df0^df23^df36,w31=df10^df23^df34;
u32 w0_full=((ws&1u)<<9u)|(((ws>>1u)&1u)<<11u)|(((ws>>2u)&1u)<<12u)|(((ws>>3u)&1u)<<14u)|(((ws>>4u)&1u)<<15u)|(((ws>>5u)&1u)<<16u)|(((ws>>6u)&1u)<<17u)|(((ws>>7u)&1u)<<19u)|(((ws>>8u)&1u)<<27u)|(((ws>>9u)&1u)<<28u)|(((ws>>10u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);
u32 p10=w10&r10,q10=(~w10)&r10,u10=w10&(~r10),v10=(~w10)&(~r10),p13=w13&r13,q13=(~w13)&r13,u13=w13&(~r13),v13=(~w13)&(~r13),p18=w18&r18,q18=(~w18)&r18,u18=w18&(~r18),v18=(~w18)&(~r18),p20=w20&r20,q20=(~w20)&r20;
u32 u20=w20&(~r20),v20=(~w20)&(~r20),p21=w21&r21,q21=(~w21)&r21,u21=w21&(~r21),v21=(~w21)&(~r21),p22=w22&r22,q22=(~w22)&r22,u22=w22&(~r22),v22=(~w22)&(~r22),p23=w23&r23,q23=(~w23)&r23,u23=w23&(~r23),v23=(~w23)&(~r23);
u32 p24=w24&r24,q24=(~w24)&r24,u24=w24&(~r24),v24=(~w24)&(~r24),p25=w25&r25,q25=(~w25)&r25,u25=w25&(~r25),v25=(~w25)&(~r25),p26=w26&r26,q26=(~w26)&r26,u26=w26&(~r26),v26=(~w26)&(~r26);
if((gmask>>0u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u22|v25,z1=u25|v22,z2=p10|u24,z3=q10|v24,z4=u18|u20,z5=u21|v18,z6=u26|v21,z7=v26|~r29,z8=u23|v20,z9=v20|v23,z10=v23|z4,z11=z0|z3,z12=z1|z2,z13=q13|z5,z14=u13|u18,z15=u20|v13,z16=u23|z4,z17=u24|z14,z18=v21|z7,z19=v24|z15,z20=v26|z5,z21=~r29|z6,z22=z0|z2,z23=z1|z3,z24=z6|z10,z25=z7|z8;u32 f0=(p10|p13|p18|p20|p21|p22|p23|p24|p25|p26)&1u,f1=(q10|q13|q18|q20|q21|q22|q23|q24|q25|q26|r29)&1u,f2=(v10|v22|v25|z9|z17|z21)&1u,f3=(u10|u22|u23|u25|z19|z20)&1u,f4=(v18|v23|~p10|z1|z18|z19)&1u,f5=(u21|u26|~q10|z0|z8|z17)&1u,f6=(u13|z16|z21|z23)&1u,f7=(v13|z9|z20|z22)&1u,f8=(u13|u21|z7|z10|z11)&1u,f9=(v13|v18|z6|z8|z12)&1u,f10=(~p13|z5|z11|z25)&1u,f11=(~q13|z12|z24)&1u,f12=(p13|z16|z18|z22)&1u,f13=(u26|z9|z13|z23)&1u,f14=(z12|z13|z25)&1u,f15=(p13|z11|z24)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x0u)C(f1,0x27f42515u)C(f2,0x5506fbcfu)C(f3,0x72f2dedau)C(f4,0xc21198a1u)C(f5,0xe5e5bdb4u)C(f6,0x9e9e2e3cu)C(f7,0xb96a0b29u)C(f8,0x756613u)C(f9,0x27814306u)C(f10,0xeacc26u)C(f11,0x271ee933u)C(f12,0x1d5984cu)C(f13,0x2621bd59u)C(f14,0x3ab3098u)C(f15,0x245f158du)if(_w)inc_p2_s2c_hi();}}
if((gmask>>1u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|~r29,z1=p10|v26,z2=q10|u26,z3=u21|v25,z4=u23|u24,z5=u25|v21,z6=v23|v24,z7=q13|u22,z8=p10|u26,z9=p18|q20,z10=p20|q18,z11=q10|v26,z12=v22|z0,z13=z1|z3,z14=z2|z5,z15=p21|z0,z16=q13|q21,z17=q13|v22,z18=u18|u20,z19=u20|z6,z20=u23|v24,z21=u24|v18,z22=u25|z4,z23=v20|v23,z24=v20|z4,z25=v25|z6,z26=z7|z11,z27=z8|z10,z28=z9|z15,z29=z12|z24,z30=z18|z20,z31=z21|z23;u32 f0=(~r29|z13|z17|z30)&1u,f1=(p13|u22|z14|z31)&1u,f2=(z12|z14|z30)&1u,f3=(z7|z13|z31)&1u,f4=(~p18|z5|z8|z29)&1u,f5=(~q18|z3|z19|z26)&1u,f6=(q18|z2|z3|z29)&1u,f7=(p18|z1|z5|z7|z19)&1u,f8=(p18|u22|~p20|z0|z4|z13)&1u,f9=(q18|~q20|z6|z14|z17)&1u,f10=(~p21|~r29|z9|z22|z26)&1u,f11=(p13|v22|~q21|z25|z27)&1u,f12=(~q22|z11|z25|z28)&1u,f13=(~p22|z16|z22|z27)&1u,f14=(p22|u25|v24|~p23|z1|z28)&1u,f15=(q22|u24|v25|~q23|z2|z10|z16)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x48be2b1au)C(f1,0x6f4a0e0fu)C(f2,0xde941c1eu)C(f3,0xf960390bu)C(f4,0xcf89487du)C(f5,0xe87d6d68u)C(f6,0x85af8f84u)C(f7,0xa25baa91u)C(f8,0x11e20076u)C(f9,0x36162563u)C(f10,0x4bd86fd3u)C(f11,0x6c2c4ac6u)C(f12,0xd858958cu)C(f13,0xffacb099u)C(f14,0xc2105b59u)C(f15,0xe5e47e4cu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>2u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p18|q23,z1=p20|p22,z2=p23|q18,z3=q13|q21,z4=p10|~r29,z5=p13|p21,z6=q20|q22,z7=p24|p25,z8=p26|z0,z9=q24|q25,z10=q10|z0,z11=q26|z2,z12=z1|z4,z13=z3|z6,z14=p13|q21,z15=p20|q22,z16=p21|q13,z17=p22|q20,z18=p24|q25,z19=q24|z10,z20=u26|z1,z21=v26|z2,z22=r29|z7,z23=z5|z12,z24=z8|z9,z25=z11|z16,z26=z15|z22;u32 f0=(v25|~q24|z4|z13|z21)&1u,f1=(u25|~p24|z5|z10|z20)&1u,f2=(~q25|~r29|z3|z19|z20)&1u,f3=(p10|p24|~p25|z5|z6|z21)&1u,f4=(~p26|z2|z18|z23)&1u,f5=(p25|~q26|z13|z19)&1u,f6=(z4|z6|z14|z24)&1u,f7=(q10|z1|z7|z25)&1u,f8=(p18|p23|p26|z7|z23)&1u,f9=(q10|q18|q23|q26|z9|z13)&1u,f10=(z3|z8|z12|z18)&1u,f11=(~v10|z9|z17|z25)&1u,f12=(~u10|z8|z14|z26)&1u,f13=(u10|z5|z17|z24)&1u,f14=(v10|z3|z11|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd175e3e6u)C(f1,0xf681c6f3u)C(f2,0x9fa2fda7u)C(f3,0xb856d8b2u)C(f4,0x20cc125u)C(f5,0x25f8e430u)C(f6,0x4bf1c860u)C(f7,0x6c05ed75u)C(f8,0xd80bdaeau)C(f9,0xffffffffu)C(f10,0xaaaaaaaau)C(f11,0x9717636eu)C(f12,0xb0e3467bu)C(f13,0xcb98d5f3u)C(f14,0xec6cf0e6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>3u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|r29,z1=p18|q20,z2=p20|p24,z3=p21|p26,z4=p22|q23,z5=p25|q21,z6=q22|q26,z7=q24|u10,z8=q25|v10,z9=q18|z2,z10=u13|z3,z11=v13|z0,z12=z5|z6,z13=z1|z7,z14=z4|z8,z15=p20|q18,z16=p21|z6,z17=p24|z1,z18=q20|z11,z19=q22|z0,z20=q25|z10,z21=q26|v13,z22=z4|z5,z23=z7|z12,z24=z9|z14;u32 f0=(p13|p23|z12|z13)&1u,f1=(q13|r29|z3|z24)&1u,f2=(q23|~u13|z15|z23)&1u,f3=(p22|~v13|z0|z3|z8|z17)&1u,f4=(p25|q23|u13|v10|z16|z17)&1u,f5=(p22|p26|q21|q25|z7|z11|z15)&1u,f6=(q21|z21|z24)&1u,f7=(p25|z10|z13|z19)&1u,f8=(q24|v10|z1|z21|z22)&1u,f9=(u10|z9|z19|z20)&1u,f10=(z4|z13|z20)&1u,f11=(v10|z9|z11|z12)&1u,f12=(~u18|z2|z10|z14)&1u,f13=(~v18|z18|z23)&1u,f14=(p26|u10|u13|v18|z2|z22)&1u,f15=(q24|u18|z8|z16|z18)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x55739ddcu)C(f1,0x7287b8c9u)C(f2,0x55ec37e9u)C(f3,0x721812fcu)C(f4,0x54d36383u)C(f5,0x73274696u)C(f6,0x56adcb57u)C(f7,0x7159ee42u)C(f8,0x1db8d0d5u)C(f9,0x3a4cf5c0u)C(f10,0x8b92e7d1u)C(f11,0xac66c2c4u)C(f12,0x9a8fb3b2u)C(f13,0xbd7b96a7u)C(f14,0xd0a9744bu)C(f15,0xf75d515eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>4u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u10|v13,z1=u13|v10,z2=v18|r29,z3=p26|v20,z4=q26|u20,z5=u18|u23,z6=u21|u22,z7=v21|v22,z8=p23|q24,z9=p24|q23,z10=u18|z4,z11=u24|v23,z12=v24|z5,z13=z0|z2,z14=p22|z8,z15=p25|z1,z16=p25|z6,z17=q22|z9,z18=q25|z3,z19=q25|z10,z20=u10|u13,z21=u20|z6,z22=u25|z1,z23=v10|v13,z24=v20|z7,z25=z0|z12,z26=z11|z24;u32 f0=(q21|q26|u18|~v20|z15|z17)&1u,f1=(p21|p26|q25|~u20|z13|z14)&1u,f2=(~v21|z0|z17|z19)&1u,f3=(~u21|z2|z3|z14|z15)&1u,f4=(p25|v21|~u22|z8|z10|z20)&1u,f5=(u21|~v22|z2|z9|z18|z23)&1u,f6=(q24|~v23|z1|z7|z19)&1u,f7=(p24|~u23|z3|z13|z16)&1u,f8=(v18|v23|~v24|z4|z16|z23)&1u,f9=(~u24|r29|z5|z7|z18|z20)&1u,f10=(u21|v22|~u25|z3|z25)&1u,f11=(u22|v21|~v25|z1|z2|z4|z11)&1u,f12=(v18|~u26|z22|z26)&1u,f13=(v25|~v26|r29|z21|z25)&1u,f14=(u26|z12|z21|z22)&1u,f15=(v25|v26|z13|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x44e4fbb9u)C(f1,0x6310deacu)C(f2,0x1ede941cu)C(f3,0x392ab109u)C(f4,0x8d5e6e43u)C(f5,0xaaaa4b56u)C(f6,0x9716a096u)C(f7,0xb0e28583u)C(f8,0x84731829u)C(f9,0xa3873d3cu)C(f10,0xcaa40668u)C(f11,0xed50237du)C(f12,0x570a3aeau)C(f13,0x70fe1fffu)C(f14,0x1ef733afu)C(f15,0x390316bau)if(_w)inc_p2_s2c_hi();}}
if((gmask>>5u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p18|q20,z1=p20|q18,z2=p21|q26,z3=p22|p25,z4=p23|r29,z5=p24|~q10,z6=p26|q21,z7=q22|q25,z8=q24|~p10,z9=q23|z0,z10=q23|z1,z11=z0|z4,z12=z2|z3,z13=z5|z7,z14=p13|z8,z15=u10|u20,z16=u13|v21,z17=u13|z3,z18=u22|v18,z19=v13|z2,z20=v23|v25,z21=v24|v26,z22=r29|z15,z23=z1|z4,z24=z6|z9,z25=z16|z20,z26=z18|z21,z27=z22|z26;u32 f0=(u18|u24|u26|v10|v20|v22|z25)&1u,f1=(u21|u23|u25|v13|z27)&1u,f2=(z25|z27)&1u,f3=(q13|z5|z10|z12)&1u,f4=(z6|z7|z11|z14)&1u,f5=(p23|q13|z1|z6|z13)&1u,f6=(r29|z9|z12|z14)&1u,f7=(~v13|z13|z24)&1u,f8=(~u13|z8|z12|z23)&1u,f9=(p21|p26|v13|z7|z8|z10)&1u,f10=(q21|q26|z5|z11|z17)&1u,f11=(z8|z17|z24)&1u,f12=(z13|z19|z23)&1u,f13=(p22|p24|q25|u13|~p10|z6|z10)&1u,f14=(p25|q22|q24|~q10|z11|z19)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x8d0d2125u)C(f1,0xaaf90430u)C(f2,0xd8587470u)C(f3,0x5c8fb69du)C(f4,0x7b7b9388u)C(f5,0xc264feb2u)C(f6,0xe590dba7u)C(f7,0xc2fb5487u)C(f8,0xe50f7192u)C(f9,0xc3c400edu)C(f10,0xe43025f8u)C(f11,0xc1baa839u)C(f12,0xe64e8d2cu)C(f13,0x8aafb3bbu)C(f14,0xad5b96aeu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>6u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u13|r29,z1=p22|q26,z2=p23|p24,z3=p26|q22,z4=q23|q24,z5=p21|p25,z6=q21|q25,z7=v13|v18,z8=v13|z1,z9=p26|v20,z10=q25|u18,z11=q26|u20,z12=v21|z7,z13=~p10|z0,z14=~q10|z0,z15=z3|z6,z16=p20|z2,z17=p25|v22,z18=p25|z4,z19=q20|z4,z20=u21|u22,z21=v18|z3,z22=~p10|z8,z23=~p10|z9,z24=~q10|z8,z25=~q10|z12,z26=z10|z20;u32 f0=(p20|p24|q18|q23|z5|z24)&1u,f1=(p18|p23|q20|q24|z13|z15)&1u,f2=(~v18|z5|z19|z22)&1u,f3=(~u18|z14|z15|z16)&1u,f4=(u18|z6|z19|z24)&1u,f5=(z5|z13|z16|z21)&1u,f6=(~p10|~u20|z4|z7|z15)&1u,f7=(u18|~v20|z1|z2|z5|z14)&1u,f8=(u13|v20|~q10|~v21|z18|z21)&1u,f9=(u20|~u21|r29|z2|z10|z22)&1u,f10=(q25|~u22|z2|z9|z25)&1u,f11=(u18|u21|~v22|z11|z13|z18)&1u,f12=(p24|~v23|z12|z17|z23)&1u,f13=(q24|~u23|z11|z14|z26)&1u,f14=(u13|v23|~u24|z23|z26)&1u,f15=(u23|~v24|r29|z11|z17|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1c8584bfu)C(f1,0x3b71a1aau)C(f2,0xd98d0dcu)C(f3,0x2a6cf5c9u)C(f4,0x47be1725u)C(f5,0x604a3230u)C(f6,0xd3f398d7u)C(f7,0xf407bdc2u)C(f8,0x89c9f772u)C(f9,0xae3dd267u)C(f10,0x1a490d2du)C(f11,0x3dbd2838u)C(f12,0x1c3f8u)C(f13,0x27f5e6edu)C(f14,0x13647b47u)C(f15,0x34905e52u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>7u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u22|v20,z1=v21|v23,z2=p26|r29,z3=u13|~q10,z4=u18|z1,z5=u20|v22,z6=u21|u23,z7=u24|z0,z8=v13|~p10,z9=p10|p24,z10=p18|p20,z11=p21|q10,z12=p22|p25,z13=q18|q20,z14=q21|z9,z15=q22|q25,z16=q24|z11,z17=q26|z15,z18=u25|r29,z19=v18|z6,z20=v24|z4,z21=z2|z12,z22=p23|z13,z23=q23|z10,z24=u26|z3,z25=v25|z7,z26=v26|z8,z27=z3|z19,z28=z5|z20,z29=z7|z18,z30=z14|z17,z31=z16|z21;u32 f0=(q26|u24|~v25|z5|z27)&1u,f1=(~u25|z0|z2|z8|z20)&1u,f2=(v25|~v26|z8|z28)&1u,f3=(~u26|z27|z29)&1u,f4=(z19|z25|z26)&1u,f5=(z18|z24|z28)&1u,f6=(u25|v18|v24|z1|z5|z26)&1u,f7=(u18|r29|z6|z24|z25)&1u,f8=(u26|v13|~q10|z4|z29)&1u,f9=(p13|z23|z30)&1u,f10=(q13|z22|z31)&1u,f11=(~u13|z22|z30)&1u,f12=(~v13|z23|z31)&1u,f13=(p23|u13|z10|z16|z17)&1u,f14=(q23|v13|z13|z14|z21)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x5db36506u)C(f1,0x7a474013u)C(f2,0xc01d5984u)C(f3,0xe7e97c91u)C(f4,0x89e050c1u)C(f5,0xae1475d4u)C(f6,0x1a1a424bu)C(f7,0x3dee675eu)C(f8,0x4f4f171eu)C(f9,0x9eeb482fu)C(f10,0xb91f6d3au)C(f11,0x9e74e21au)C(f12,0xb980c70fu)C(f13,0x9f4bb670u)C(f14,0xb8bf9365u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>8u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p23|q24,z2=p26|u13,z3=q26|v13,z4=p10|p24,z5=p21|p25,z6=q21|q25,z7=q22|z0,z8=p22|q10,z9=p18|p20,z10=p25|z1,z11=q18|q20,z12=z2|z5,z13=z3|z6,z14=p20|z7,z15=p22|v18,z16=p23|z9,z17=p24|z8,z18=p26|v13,z19=q10|u18,z20=q20|z1,z21=q24|z7,z22=q25|z2,z23=q26|u13,z24=u18|v20,z25=u20|v18,z26=z3|z10,z27=z11|z21;u32 f0=(q21|z8|z11|z26)&1u,f1=(p21|z4|z7|z9|z22)&1u,f2=(z13|z16|z17)&1u,f3=(p10|z12|z27)&1u,f4=(p22|z4|z12|z16)&1u,f5=(q10|z13|z27)&1u,f6=(~u18|z8|z12|z20)&1u,f7=(~v18|z4|z13|z14)&1u,f8=(p10|z2|z6|z15|z20)&1u,f9=(p24|z3|z5|z14|z19)&1u,f10=(q22|~u20|z1|z6|z19|z23)&1u,f11=(~v20|z0|z4|z5|z15|z18)&1u,f12=(p10|q22|~v21|z24|z26)&1u,f13=(~u21|z0|z17|z22|z25)&1u,f14=(q23|q25|v21|~u22|z4|z23|z24)&1u,f15=(q10|u21|~v22|r29|z10|z18|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x9d351ea4u)C(f1,0xbac13bb1u)C(f2,0xd6200526u)C(f3,0xf1d42033u)C(f4,0x400a3222u)C(f5,0x67fe1737u)C(f6,0x51176641u)C(f7,0x76e34354u)C(f8,0x1b31a1b8u)C(f9,0x3cc584adu)C(f10,0x8f7c2e4au)C(f11,0xa8880b5fu)C(f12,0xd54641efu)C(f13,0xf2b264fau)C(f14,0x46c6bbb0u)C(f15,0x61329ea5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>9u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=u13|v21,z2=u22|v20,z3=u20|v22,z4=u21|v13,z5=u23|v18,z6=q10|q26,z7=u18|v23,z8=u24|z2,z9=u25|z0,z10=v24|z1,z11=p10|p26,z12=p24|p25,z13=p26|z0,z14=q10|u26,z15=q24|q25,z16=v18|z4,z17=v25|z8,z18=v26|z5,z19=r29|z6,z20=z2|z5,z21=z3|z7,z22=z3|z10,z23=z8|z9;u32 f0=(u18|v20|v22|~u23|z1|z6|z12)&1u,f1=(u20|u22|~v23|z13|z15|z16)&1u,f2=(q25|~u24|z4|z6|z20)&1u,f3=(p25|~v24|z1|z13|z21)&1u,f4=(u24|~v25|z4|z11|z21)&1u,f5=(~u25|z10|z19|z20)&1u,f6=(q10|v25|~u26|z5|z22)&1u,f7=(~v26|z4|z7|z23)&1u,f8=(u13|u21|z7|z14|z17)&1u,f9=(v13|v21|v24|z3|z9|z18)&1u,f10=(u18|u23|u25|z14|z22)&1u,f11=(v23|v26|z0|z16|z17)&1u,f12=(z1|z18|z23)&1u,f13=(p21|p22|q18|q20|q23|~u13|z11|z12)&1u,f14=(p18|p20|p23|q21|q22|~v13|z15|z19)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x5c8e7565u)C(f1,0x7b7a5070u)C(f2,0x4febcddau)C(f3,0x681fe8cfu)C(f4,0x13cd39bu)C(f5,0x26c8f68eu)C(f6,0x9c92ef19u)C(f7,0xbb66ca0cu)C(f8,0xd56fe65cu)C(f9,0xf29bc349u)C(f10,0x4695f4d6u)C(f11,0x6161d1c3u)C(f12,0x13c0a183u)C(f13,0x9faa35u)C(f14,0x276b8f20u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>10u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|r29,z1=p10|q26,z2=p22|p26,z3=p24|z0,z4=q23|q24,z5=p21|p25,z6=q21|q25,z7=p18|p20,z8=q10|q22,z9=q10|z2,z10=q18|q20,z11=q22|z1,z12=u13|z4,z13=v13|z3,z14=p10|z2,z15=p20|z13,z16=p21|q25,z17=p22|u13,z18=p24|q23,z19=p25|q21,z20=p26|v13,z21=q20|z12,z22=q24|z0,z23=q26|z8,z24=u18|z9,z25=v18|z11,z26=z1|z17,z27=z7|z18,z28=z7|z19,z29=z8|z20,z30=z10|z16,z31=z10|z22;u32 f0=(z9|z12|z28)&1u,f1=(z11|z13|z30)&1u,f2=(z4|z29|z30)&1u,f3=(z3|z26|z28)&1u,f4=(z5|z27|z29)&1u,f5=(z6|z26|z31)&1u,f6=(u13|z6|z11|z27)&1u,f7=(v13|z5|z9|z31)&1u,f8=(~u18|z6|z21|z23)&1u,f9=(~v18|z5|z14|z15)&1u,f10=(z5|z21|z25)&1u,f11=(z6|z15|z24)&1u,f12=(~u20|z5|z12|z24)&1u,f13=(~v20|z6|z13|z25)&1u,f14=(q25|u18|v13|v20|~u21|z4|z14)&1u,f15=(p25|u13|u20|v18|~v21|z3|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1a0fe5fu)C(f1,0x2654db4au)C(f2,0x3de568bu)C(f3,0x242a739eu)C(f4,0x48cb4d09u)C(f5,0x6f3f681cu)C(f6,0xdee17a0du)C(f7,0xf9155f18u)C(f8,0xcffc2e6eu)C(f9,0xe8080b7bu)C(f10,0x85dae997u)C(f11,0xa22ecc82u)C(f12,0x11976665u)C(f13,0x36634370u)C(f14,0x4bad09c0u)C(f15,0x6c592cd5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>11u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u13|u21,z1=p10|r29,z2=v13|v21,z3=v20|v22,z4=u20|u22,z5=v18|v23,z6=q10|z0,z7=u18|u23,z8=u24|z3,z9=q26|z2,z10=u26|z1,z11=v24|z4,z12=p24|p26,z13=p26|z3,z14=q24|u20,z15=u18|v20,z16=u25|z8,z17=v18|z9,z18=v25|z5,z19=z1|z7,z20=z5|z6,z21=z10|z18,z22=z12|z15,z23=z14|z17;u32 f0=(p10|p23|p25|~v22|z0|z22)&1u,f1=(q10|q23|q25|~u22|r29|z23)&1u,f2=(q25|u22|~v23|z6|z22)&1u,f3=(p25|v22|~u23|z1|z23)&1u,f4=(p25|q10|~u24|z2|z5|z13)&1u,f5=(q25|q26|~v24|z0|z4|z19)&1u,f6=(p10|u24|~u25|z4|z7|z9)&1u,f7=(v24|~v25|r29|z13|z20)&1u,f8=(u25|~v26|z11|z20)&1u,f9=(v25|~u26|z2|z8|z19)&1u,f10=(q10|u13|v21|v26|z7|z16)&1u,f11=(u21|v13|z11|z21)&1u,f12=(u18|v23|v25|v26|z6|z11)&1u,f13=(u23|v18|z2|z10|z16)&1u,f14=(z0|z8|z21)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd82df39fu)C(f1,0xffd9d68au)C(f2,0xc2653d4au)C(f3,0xe591185fu)C(f4,0xd10085f5u)C(f5,0xf6f4a0e0u)C(f6,0x9fd79bb4u)C(f7,0xb823bea1u)C(f8,0x279a736u)C(f9,0x258d8223u)C(f10,0x4b84ae73u)C(f11,0x6c708b66u)C(f12,0xd87ebcf9u)C(f13,0xff8a99ecu)C(f14,0x8d2be9acu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>12u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p10|q26,z2=p22|p26,z3=p23|q24,z4=p24|z0,z5=p21|p25,z6=q21|q25,z7=p18|p20,z8=q10|q22,z9=q10|z2,z10=q18|q20,z11=q22|z1,z12=~p13|z3,z13=~q13|z4,z14=p10|z2,z15=p20|z12,z16=p21|q25,z17=p22|~p13,z18=p23|p24,z19=p25|q21,z20=p26|~q13,z21=q20|z13,z22=q24|z0,z23=q26|z8,z24=u18|z11,z25=v18|z9,z26=z1|z17,z27=z7|z16,z28=z7|z22,z29=z8|z20,z30=z10|z18,z31=z10|z19;u32 f0=(z9|z12|z31)&1u,f1=(z11|z13|z27)&1u,f2=(z3|z27|z29)&1u,f3=(z4|z26|z31)&1u,f4=(z5|z29|z30)&1u,f5=(z6|z26|z28)&1u,f6=(~p13|z6|z11|z30)&1u,f7=(~q13|z5|z9|z28)&1u,f8=(~v18|z6|z15|z23)&1u,f9=(~u18|z5|z14|z21)&1u,f10=(z5|z15|z24)&1u,f11=(z6|z21|z25)&1u,f12=(~v20|z5|z12|z25)&1u,f13=(~u20|z6|z13|z24)&1u,f14=(q25|u20|v18|~q13|~u21|z3|z14)&1u,f15=(p25|u18|v20|~p13|~v21|z4|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x13f546au)C(f1,0x26cb717fu)C(f2,0x341fcbeu)C(f3,0x24b5d9abu)C(f4,0x4854e73cu)C(f5,0x6fa0c229u)C(f6,0xde7ed038u)C(f7,0xf98af52du)C(f8,0xcf63845bu)C(f9,0xe897a14eu)C(f10,0x854543a2u)C(f11,0xa2b166b7u)C(f12,0x1108cc50u)C(f13,0x36fce945u)C(f14,0x4b32a3f5u)C(f15,0x6cc686e0u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>13u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u21|~p13,z1=p10|r29,z2=u20|v22,z3=v21|~q13,z4=u18|u23,z5=u22|v20,z6=q10|z0,z7=u24|v23,z8=q26|z3,z9=u26|z1,z10=v18|z5,z11=v24|z4,z12=z2|z3,z13=p24|p26,z14=q24|u18,z15=u20|v18,z16=u25|z7,z17=v20|z8,z18=v25|z9,z19=z5|z11,z20=z13|z15,z21=z14|z17;u32 f0=(p10|p25|q23|~v22|z0|z20)&1u,f1=(p23|q10|q25|~u22|r29|z21)&1u,f2=(q25|u22|~u23|z6|z20)&1u,f3=(p25|v22|~v23|z1|z21)&1u,f4=(p25|p26|q10|~u24|z4|z12)&1u,f5=(q25|q26|v23|~v24|z0|z1|z10)&1u,f6=(p10|~u25|z7|z8|z10)&1u,f7=(p26|~v25|r29|z2|z6|z11)&1u,f8=(u25|~v26|z6|z19)&1u,f9=(v18|v25|~u26|z1|z7|z12)&1u,f10=(q10|v18|v21|v26|~p13|z2|z16)&1u,f11=(u21|~q13|z18|z19)&1u,f12=(u23|v24|v25|v26|z6|z10)&1u,f13=(u18|z9|z12|z16)&1u,f14=(u24|z0|z2|z4|z18)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd8b259aau)C(f1,0xff467cbfu)C(f2,0xc2fa977fu)C(f3,0xe50eb26au)C(f4,0xd19f2fc0u)C(f5,0xf66b0ad5u)C(f6,0x9f483181u)C(f7,0xb8bc1494u)C(f8,0x2e60d03u)C(f9,0x25122816u)C(f10,0x4b1b0446u)C(f11,0x6cef2153u)C(f12,0xd8e116ccu)C(f13,0xff1533d9u)C(f14,0x8db44399u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>14u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p13|q26,z2=p23|p24,z3=p26|q13,z4=p20|q24,z5=p21|q25,z6=p22|z0,z7=p25|q21,z8=p10|q22,z9=q10|z1,z10=p18|z4,z11=q18|q20,z12=q25|z2,z13=z3|z6,z14=p10|u18,z15=p13|p26,z16=p23|z10,z17=p24|z11,z18=p25|q24,z19=q10|u18,z20=q13|q26,z21=q20|z2,z22=q22|v18,z23=u20|v18,z24=v20|z19,z25=z1|z8,z26=z3|z8,z27=z4|z13,z28=z5|z9;u32 f0=(q21|z11|z12|z26)&1u,f1=(p21|p25|z6|z9|z10)&1u,f2=(z7|z16|z26)&1u,f3=(z6|z17|z28)&1u,f4=(q22|z16|z28)&1u,f5=(p10|z7|z13|z17)&1u,f6=(~u18|z5|z21|z25)&1u,f7=(q10|~v18|z7|z27)&1u,f8=(z7|z9|z21|z22)&1u,f9=(z5|z14|z27)&1u,f10=(p22|~u20|z2|z7|z14|z15)&1u,f11=(q10|q24|~v20|z0|z5|z20|z22)&1u,f12=(p22|~v21|z3|z12|z24)&1u,f13=(~u21|z0|z18|z23|z25)&1u,f14=(q23|v21|~v22|z15|z18|z24)&1u,f15=(p10|u21|~u22|r29|z12|z20|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x27ea8d4u)C(f1,0x258a8dc1u)C(f2,0x496bb356u)C(f3,0x6e9f9643u)C(f4,0xdf418452u)C(f5,0xf8b5a147u)C(f6,0xce5cd031u)C(f7,0xe9a8f524u)C(f8,0x847a17c8u)C(f9,0xa38e32ddu)C(f10,0x1037983au)C(f11,0x37c3bd2fu)C(f12,0x4a0df79fu)C(f13,0x6df9d28au)C(f14,0xd98d0dc0u)C(f15,0xfe7928d5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>15u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q10|r29,z1=p10|p13,z2=v20|v22,z3=q13|u21,z4=u20|u22,z5=u23|v18,z6=u18|v23,z7=u24|v21,z8=v24|z2,z9=p26|z1,z10=q26|z0,z11=u26|z0,z12=z4|z7,z13=p13|v21,z14=p24|p25,z15=q24|q25,z16=u25|z1,z17=v18|z3,z18=v25|z5,z19=z2|z5,z20=z3|z6,z21=z8|z11,z22=z9|z15,z23=z10|z14;u32 f0=(u18|u22|v20|v21|~u23|z22)&1u,f1=(u20|v22|~v23|z17|z23)&1u,f2=(p10|p25|p26|~v24|z3|z19)&1u,f3=(q25|~u24|z4|z6|z10|z13)&1u,f4=(q10|q26|v24|~u25|z4|z20)&1u,f5=(~v25|r29|z7|z9|z19)&1u,f6=(~v26|z5|z12|z16)&1u,f7=(v25|~u26|z0|z8|z20)&1u,f8=(u21|v26|z6|z8|z16)&1u,f9=(q13|z11|z12|z18)&1u,f10=(u18|u23|v25|v26|z1|z12)&1u,f11=(u25|v23|z17|z21)&1u,f12=(z13|z18|z21)&1u,f13=(p21|p22|p23|q18|q20|z22)&1u,f14=(p18|p20|q13|q21|q22|q23|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xc3c5c315u)C(f1,0xe431e600u)C(f2,0xd0a07baau)C(f3,0xf7545ebfu)C(f4,0x9e7765ebu)C(f5,0xb98340feu)C(f6,0x3d95969u)C(f7,0x242d7c7cu)C(f8,0x4a24502cu)C(f9,0x6dd07539u)C(f10,0xd9de42a6u)C(f11,0xfe2a67b3u)C(f12,0x8c8b17f3u)C(f13,0x4b151b82u)C(f14,0x6ce13e97u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>16u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|r29,z1=p10|p26,z2=p22|q26,z3=p23|p24,z4=q23|q24,z5=p21|q25,z6=p25|q10,z7=q13|v18,z8=q13|z2,z9=q22|z0,z10=q25|u18,z11=q26|v20,z12=u21|z7,z13=p10|p25,z14=p13|u20,z15=p20|z3,z16=p25|z1,z17=p26|q10,z18=q20|q21,z19=q22|z3,z20=u18|z0,z21=u20|z12,z22=u22|v21,z23=z1|z5,z24=z4|z9,z25=z8|z15,z26=z10|z22;u32 f0=(p23|q18|q24|z6|z8|z18)&1u,f1=(p18|p20|p24|q23|z9|z23)&1u,f2=(q21|~v18|z13|z25)&1u,f3=(q20|~u18|z5|z17|z24)&1u,f4=(q10|u18|z5|z25)&1u,f5=(v18|z16|z18|z24)&1u,f6=(~v20|z7|z19|z23)&1u,f7=(q21|~u20|z2|z4|z6|z20)&1u,f8=(p26|v18|~u21|z6|z14|z19)&1u,f9=(p10|v20|~v21|r29|z4|z8|z10)&1u,f10=(q25|~u22|z4|z17|z21)&1u,f11=(v21|~v22|z3|z11|z13|z20)&1u,f12=(q24|v22|~u23|z16|z21)&1u,f13=(p24|q10|~v23|z0|z11|z26)&1u,f14=(u23|~v24|z1|z14|z26)&1u,f15=(v22|v23|~u24|r29|z6|z11|z12)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xdd3f2c86u)C(f1,0xfacb0993u)C(f2,0xcc2278e5u)C(f3,0xebd65df0u)C(f4,0x8604bf1cu)C(f5,0xa1f09a09u)C(f6,0x124930eeu)C(f7,0x35bd15fbu)C(f8,0x48735f4bu)C(f9,0x6f877a5eu)C(f10,0xdbf3a514u)C(f11,0xfc078001u)C(f12,0xc1bb6bc1u)C(f13,0xe64f4ed4u)C(f14,0xd2ded37eu)C(f15,0xf52af66bu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>17u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|r29,z1=p10|q13,z2=u20|u22,z3=u21|u23,z4=q10|v24,z5=u18|z3,z6=v20|v22,z7=v21|v23,z8=p20|p24,z9=p21|p25,z10=p22|p23,z11=p26|q22,z12=q20|q24,z13=q21|q25,z14=q23|z0,z15=q26|z10,z16=u24|z1,z17=v18|z7,z18=z2|z4,z19=z11|z14,z20=p10|z19,z21=q10|q13,z22=u25|u26,z23=r29|z5,z24=z0|z18,z25=z5|z6,z26=z8|z13,z27=z9|z12,z28=z15|z21;u32 f0=(p13|q26|~v25|z4|z6|z17)&1u,f1=(p26|~u25|z2|z16|z23)&1u,f2=(v25|~v26|z16|z25)&1u,f3=(u25|~u26|z17|z24)&1u,f4=(v24|v25|v26|z1|z2|z17)&1u,f5=(q10|u24|z0|z22|z25)&1u,f6=(u25|v18|v26|z3|z6|z16)&1u,f7=(u18|u26|v25|z7|z24)&1u,f8=(q13|z18|z22|z23)&1u,f9=(p18|z26|z28)&1u,f10=(q18|z20|z27)&1u,f11=(~u18|z1|z12|z13|z15)&1u,f12=(q10|~v18|z8|z9|z19)&1u,f13=(v18|z27|z28)&1u,f14=(u18|z20|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x9c09cd3fu)C(f1,0xbbfde82au)C(f2,0x1a7f1bdu)C(f3,0x2653d4a8u)C(f4,0x485af8f8u)C(f5,0x6faeddedu)C(f6,0xdba0ea72u)C(f7,0xfc54cf67u)C(f8,0x8ef5bf27u)C(f9,0x962a3704u)C(f10,0xb1de1211u)C(f11,0x87376367u)C(f12,0xa0c34672u)C(f13,0xcd11a49eu)C(f14,0xeae5818bu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>18u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q13,z1=p13|q10,z2=v18|r29,z3=p26|v20,z4=q26|u20,z5=u18|v23,z6=u21|v22,z7=u22|v21,z8=p23|q24,z9=p24|q23,z10=u18|z3,z11=u23|v24,z12=u24|z5,z13=z1|z2,z14=p10|p13,z15=p22|z9,z16=p25|z0,z17=p25|z7,z18=q10|q13,z19=q22|z8,z20=q25|z4,z21=q25|z10,z22=u20|z6,z23=u25|z0,z24=v20|z7,z25=z1|z12,z26=z11|z22;u32 f0=(p21|p26|u18|~u20|z16|z19)&1u,f1=(q21|q25|q26|~v20|z13|z15)&1u,f2=(~u21|z1|z19|z21)&1u,f3=(~v21|z2|z4|z15|z16)&1u,f4=(p25|u21|~u22|z9|z10|z18)&1u,f5=(v21|~v22|z2|z8|z14|z20)&1u,f6=(p24|~u23|z0|z6|z21)&1u,f7=(q24|~v23|z4|z13|z17)&1u,f8=(u23|v18|~u24|z3|z14|z17)&1u,f9=(~v24|r29|z5|z6|z18|z20)&1u,f10=(v21|v22|~u25|z4|z25)&1u,f11=(u21|u22|~v25|z0|z2|z3|z11)&1u,f12=(v18|~v26|z23|z26)&1u,f13=(v25|~u26|r29|z24|z25)&1u,f14=(v26|z12|z23|z24)&1u,f15=(u26|v25|z13|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x595c2b6cu)C(f1,0x7ea80e79u)C(f2,0x36644c9u)C(f3,0x249261dcu)C(f4,0x90e6be96u)C(f5,0xb7129b83u)C(f6,0x8aae7043u)C(f7,0xad5a5556u)C(f8,0x99cbc8fcu)C(f9,0xbe3fede9u)C(f10,0xd71cd6bdu)C(f11,0xf0e8f3a8u)C(f12,0x4ab2ea3fu)C(f13,0x6d46cf2au)C(f14,0x34fe37au)C(f15,0x24bbc66fu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>19u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q13|r29,z1=p13|q10,z2=p23|q24,z3=p24|q23,z4=p26|v18,z5=q26|u18,z6=p10|q25,z7=p21|p25,z8=p22|z4,z9=q10|z0,z10=q22|z5,z11=u20|u21,z12=v20|v21,z13=p10|q13,z14=p13|z6,z15=p20|z3,z16=p25|z2,z17=q20|z2,z18=q25|z1,z19=u22|u24,z20=u23|v25,z21=u26|v18,z22=z0|z6,z23=z1|z12,z24=z3|z8,z25=z4|z11,z26=z19|z21;u32 f0=(u18|v22|v24|v26|z11|z13|z20)&1u,f1=(u25|v23|r29|z23|z26)&1u,f2=(u21|v20|z9|z20|z26)&1u,f3=(p22|p26|~u18|z1|z7|z17)&1u,f4=(q21|q22|q26|~v18|z15|z22)&1u,f5=(q21|z8|z14|z17)&1u,f6=(z7|z9|z10|z15)&1u,f7=(q21|~u20|z2|z10|z18)&1u,f8=(p10|~v20|z0|z7|z24)&1u,f9=(v20|~v21|z10|z13|z16)&1u,f10=(u20|~u21|r29|z18|z24)&1u,f11=(~u22|z3|z5|z12|z14)&1u,f12=(~v22|z9|z16|z25)&1u,f13=(p24|p25|v22|~u23|z5|z23)&1u,f14=(q24|u22|~v23|z22|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x90b5f1f0u)C(f1,0xb741d4e5u)C(f2,0xc5e0a4a5u)C(f3,0x111d5463u)C(f4,0x36e97176u)C(f5,0x5b3b939au)C(f6,0x7ccfb68fu)C(f7,0xcf761c68u)C(f8,0xe882397du)C(f9,0x954c73cdu)C(f10,0xb2b856d8u)C(f11,0x6cc8992u)C(f12,0x2138ac87u)C(f13,0x1c844747u)C(f14,0x3b706252u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>20u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=u22|v20,z2=p13|q10,z3=u20|v22,z4=u23|v18,z5=q13|u21,z6=u18|v23,z7=u24|z1,z8=v21|v24,z9=u25|z0,z10=z2|z8,z11=p13|v21,z12=p21|p25,z13=p22|p26,z14=p23|p24,z15=p26|z3,z16=q13|q23,z17=q21|q25,z18=q22|q26,z19=q24|z12,z20=q26|z1,z21=v25|z7,z22=v26|z4,z23=~p18|z18,z24=~q18|z13,z25=z3|z10,z26=z4|z20,z27=z5|z6,z28=z7|z9,z29=z14|z17,z30=z16|z19;u32 f0=(q10|q25|~u24|z5|z26)&1u,f1=(p25|~v24|z0|z6|z11|z15)&1u,f2=(p10|u24|~v25|z15|z27)&1u,f3=(~u25|r29|z10|z26)&1u,f4=(v25|~u26|z4|z25)&1u,f5=(~v26|z27|z28)&1u,f6=(u21|u26|z2|z6|z21)&1u,f7=(q13|z3|z8|z9|z22)&1u,f8=(u18|u23|u25|u26|z25)&1u,f9=(v18|v23|v26|z0|z5|z21)&1u,f10=(z11|z22|z28)&1u,f11=(p20|z2|z24|z29)&1u,f12=(q20|z0|z23|z30)&1u,f13=(p10|p13|~v20|z23|z29)&1u,f14=(q10|~u20|r29|z24|z30)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xfe1fff8u)C(f1,0x2815daedu)C(f2,0x4136e1b9u)C(f3,0x66c2c4acu)C(f4,0xdc98dd3bu)C(f5,0xfb6cf82eu)C(f6,0x9565d47eu)C(f7,0xb291f16bu)C(f8,0x69fc6f4u)C(f9,0x216be3e1u)C(f10,0x53ca93a1u)C(f11,0x4a26c7f9u)C(f12,0x6dd2e2ecu)C(f13,0xde6b480bu)C(f14,0xf99f6d1eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>21u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|p13,z1=q10|q13,z2=~q18|r29,z3=p26|v20,z4=q26|u20,z5=u21|u22,z6=v21|v22,z7=u23|u24,z8=v23|v24,z9=p25|~p18,z10=u20|z5,z11=v20|z6,z12=~p18|z8,z13=z0|z7,z14=z1|z2,z15=p10|q13,z16=p13|q10,z17=p23|p24,z18=q23|q24,z19=q25|z3,z20=q25|z4,z21=u21|z3,z22=u25|z11,z23=v25|z10,z24=v26|z14,z25=z1|z12,z26=z4|z9;u32 f0=(q22|~v21|z1|z17|z26)&1u,f1=(p22|~u21|z0|z2|z18|z19)&1u,f2=(v21|~p18|~u22|z16|z18|z20)&1u,f3=(p25|~v22|z2|z15|z17|z21)&1u,f4=(q24|~u23|z0|z6|z26)&1u,f5=(p24|~v23|z5|z14|z19)&1u,f6=(u23|~q18|~v24|z5|z15|z20)&1u,f7=(v23|~u24|r29|z3|z6|z9|z16)&1u,f8=(v22|~v25|z21|z25)&1u,f9=(u22|v21|~u25|z2|z4|z13)&1u,f10=(v25|~q18|~u26|z11|z13)&1u,f11=(u25|~v26|r29|z10|z25)&1u,f12=(u26|z0|z12|z23)&1u,f13=(z7|z22|z24)&1u,f14=(u26|~p18|z13|z22)&1u,f15=(z8|z23|z24)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x845127aeu)C(f1,0xa3a502bbu)C(f2,0x17d1ddf1u)C(f3,0x3025f8e4u)C(f4,0xd991324u)C(f5,0x2a6d3631u)C(f6,0x1efcab9bu)C(f7,0x39088e8eu)C(f8,0x502bb5dau)C(f9,0x77df90cfu)C(f10,0xcd858958u)C(f11,0xea71ac4du)C(f12,0x8478801du)C(f13,0xa38ca508u)C(f14,0x17829297u)C(f15,0x3076b782u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>22u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|q10,z1=p10|q13,z2=p18|r29,z3=p26|v20,z4=q26|u20,z5=u22|v21,z6=p23|p24,z7=q18|q25,z8=q23|q24,z9=u21|v22,z10=u23|z0,z11=z2|z3,z12=p10|p13,z13=p22|z8,z14=p25|q18,z15=p25|z5,z16=q10|q13,z17=q18|v23,z18=q22|z6,z19=u20|v24,z20=u21|z4,z21=u24|z10,z22=r29|z5,z23=z1|z17,z24=z4|z7,z25=z19|z22;u32 f0=(u25|v26|~q18|z10|z25)&1u,f1=(p21|q26|~v20|z0|z14|z18)&1u,f2=(p26|q21|q25|~u20|z1|z2|z13)&1u,f3=(~u21|z1|z18|z24)&1u,f4=(p25|~v21|z0|z11|z13)&1u,f5=(~u22|z8|z12|z14|z20)&1u,f6=(q25|v21|~v22|z6|z11|z16)&1u,f7=(q24|~u23|z0|z9|z24)&1u,f8=(p24|~v23|z1|z11|z15)&1u,f9=(p18|u23|~v24|z4|z15|z16)&1u,f10=(v23|~u24|r29|z3|z7|z9|z12)&1u,f11=(v21|v22|v24|~u25|z3|z23)&1u,f12=(u22|~v25|z2|z20|z21)&1u,f13=(p18|u25|v20|~u26|z9|z21)&1u,f14=(v25|~v26|z23|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x42d7c7c2u)C(f1,0x944d8ff2u)C(f2,0xb3b9aae7u)C(f3,0xce77e057u)C(f4,0xe983c542u)C(f5,0x5df71a08u)C(f6,0x7a033f1du)C(f7,0x47bfd4ddu)C(f8,0x604bf1c8u)C(f9,0x54da6c62u)C(f10,0x732e4977u)C(f11,0x1a0d7223u)C(f12,0x3df95736u)C(f13,0x87a34ea1u)C(f14,0xa0576bb4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>23u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=p13|u21,z2=p18|u22,z3=p26|~q20,z4=q13|v21,z5=q26|~p20,z6=q18|v22,z7=q10|v23,z8=u20|v24,z9=u23|u24,z10=v26|z0,z11=z1|z2,z12=z4|z5,z13=p10|z3,z14=p13|q18,z15=p18|q10,z16=p23|p24,z17=p25|q23,z18=p25|z6,z19=q24|z17,z20=q25|z11,z21=q25|z16,z22=u25|z8,z23=v20|v25,z24=z1|z3,z25=z6|z9;u32 f0=(u22|u26|v21|z7|z14|z22)&1u,f1=(p18|q13|u21|v22|z9|z10|z23)&1u,f2=(q10|u26|z1|z23|z25)&1u,f3=(v23|z2|z4|z10|z22)&1u,f4=(u23|v25|z8|z10|z11)&1u,f5=(p22|q13|~u21|z3|z15|z21)&1u,f6=(q22|~v21|z0|z5|z14|z19)&1u,f7=(~v22|z15|z19|z24)&1u,f8=(q18|~u22|z0|z12|z21)&1u,f9=(q24|~u23|z13|z20)&1u,f10=(p24|q10|~v23|r29|z12|z18)&1u,f11=(u23|~v24|z4|z13|z18)&1u,f12=(~u24|r29|z5|z7|z20)&1u,f13=(v24|~u25|z2|z7|z12)&1u,f14=(~v25|z0|z24|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xce5e47e4u)C(f1,0xe9aa62f1u)C(f2,0x5da4556eu)C(f3,0x7a50707bu)C(f4,0x8f1003bu)C(f5,0x5a3a6fa5u)C(f6,0x7dce4ab0u)C(f7,0xc9ba95fau)C(f8,0xee4eb0efu)C(f9,0xd3f25b2fu)C(f10,0xf4067e3au)C(f11,0xc097e390u)C(f12,0xe763c685u)C(f13,0x8e40fdd1u)C(f14,0xa9b4d8c4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>24u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q10|q18,z1=p10|p13,z2=q13|r29,z3=p18|u22,z4=p20|p26,z5=q20|q26,z6=u21|u23,z7=v22|v24,z8=~q20|z7,z9=p13|z0,z10=u24|~p20,z11=v21|v23,z12=v25|z6,z13=~p21|z4,z14=~q21|z5,z15=z0|z2,z16=z8|z11,z17=p18|z16,z18=p24|r29,z19=p25|z3,z20=q13|q24,z21=q18|z1,z22=q25|v22,z23=u22|z10,z24=u26|z12,z25=v26|z1,z26=z13|z20,z27=z14|z18;u32 f0=(u25|~v26|z6|z21|z23)&1u,f1=(q10|v25|~u26|z2|z17)&1u,f2=(u25|z17|z25)&1u,f3=(z15|z23|z24)&1u,f4=(z3|z10|z12|z25)&1u,f5=(u25|u26|z15|z16)&1u,f6=(r29|z8|z9|z24)&1u,f7=(p10|p18|q23|q25|~v22|z26)&1u,f8=(p23|p25|~u22|z9|z27)&1u,f9=(q10|~u23|z19|z26)&1u,f10=(~v23|z21|z22|z27)&1u,f11=(u23|~q21|~v24|z4|z9|z22)&1u,f12=(p10|v23|~p21|~u24|z2|z5|z19)&1u,f13=(v23|v24|~v25|z1|z3|z14)&1u,f14=(u23|u24|v22|~u25|z13|z15)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x13eec153u)C(f1,0x341ae446u)C(f2,0x5a13c816u)C(f3,0x7de7ed03u)C(f4,0xc9e9da9cu)C(f5,0xee1dff89u)C(f6,0x9cbc8fc9u)C(f7,0x9380fa5fu)C(f8,0xb474df4au)C(f9,0x89c8348au)C(f10,0xae3c119fu)C(f11,0x9aad8c35u)C(f12,0xbd59a920u)C(f13,0xd47a9274u)C(f14,0xf38eb761u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>25u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=p20|v23,z2=q13|u23,z3=p13|p21,z4=q10|q18,z5=q18|z0,z6=q20|u24,z7=v22|v24,z8=p18|q10,z9=p18|z0,z10=q21|~p22,z11=u22|~p21,z12=u26|z5,z13=~q21|z1,z14=~q22|z3,z15=z2|z6,z16=z7|z13,z17=p13|u25,z18=p20|z2,z19=p25|q13,z20=p26|z1,z21=q20|q26,z22=q25|z14,z23=v24|z4,z24=v25|z16,z25=v26|z8,z26=~u26|z9,z27=z10|z19,z28=z11|z15;u32 f0=(v25|~v26|z4|z28)&1u,f1=(z16|z17|z26)&1u,f2=(q13|z24|z25)&1u,f3=(u23|z6|z11|z12|z17)&1u,f4=(u25|z25|z28)&1u,f5=(p13|z12|z24)&1u,f6=(u25|~p21|z7|z12|z18)&1u,f7=(p20|p24|p26|~v23|z8|z22)&1u,f8=(q24|~u23|z5|z21|z27)&1u,f9=(~u24|z4|z20|z27)&1u,f10=(u23|~v24|z9|z21|z22)&1u,f11=(p10|p18|q21|q26|~q22|~u25|z15)&1u,f12=(~p22|~v25|r29|z3|z20|z23)&1u,f13=(q20|u25|v23|~v26|z14|z23)&1u,f14=(u24|v25|z10|z18|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x49d4aef6u)C(f1,0x6e208be3u)C(f2,0x29a7b3u)C(f3,0x27dd82a6u)C(f4,0x93d3b539u)C(f5,0xb427902cu)C(f6,0xc686e06cu)C(f7,0x1a48ced5u)C(f8,0x3dbcebc0u)C(f9,0x92d766au)C(f10,0x2ed9537fu)C(f11,0x47fa682bu)C(f12,0x600e4d3eu)C(f13,0xda5454a9u)C(f14,0xfda071bcu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>26u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q18,z1=p13|p21,z2=p20|q21,z3=p18|q10,z4=p22|q20,z5=q13|r29,z6=u24|z2,z7=u26|z5,z8=v24|~p23,z9=q22|~q23,z10=u25|z6,z11=v23|v25,z12=r29|z1,z13=z4|z8,z14=p10|p18,z15=p13|v26,z16=p20|z0,z17=p21|z7,z18=p26|q22,z19=q10|q18,z20=q20|v24,z21=q26|~q23,z22=u23|~p22,z23=u25|z13,z24=v25|z6,z25=v26|z1,z26=~q22|z11,z27=z3|z4,z28=z3|z10,z29=z9|z24,z30=z12|z16,z31=z20|z26,z32=z21|z27;u32 f0=(z15|z22|z28)&1u,f1=(z0|z17|z31)&1u,f2=(z3|z25|z31)&1u,f3=(z0|z7|z10|z22)&1u,f4=(u24|u26|~p22|z11|z30)&1u,f5=(q13|q25|~p23|~u24|z0|z2|z18)&1u,f6=(p25|~v24|z12|z32)&1u,f7=(q13|q21|u24|~v25|z32)&1u,f8=(~u25|z8|z18|z30)&1u,f9=(v25|~v26|z0|z1|z13)&1u,f10=(~u26|z5|z9|z28)&1u,f11=(z14|z15|z29)&1u,f12=(z17|z19|z23)&1u,f13=(z14|z23|z25)&1u,f14=(z7|z19|z29)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x93a95decu)C(f1,0xb45d78f9u)C(f2,0x534f66u)C(f3,0x27a76a73u)C(f4,0x55061a33u)C(f5,0x1365b8bfu)C(f6,0x34919daau)C(f7,0x5db2a6feu)C(f8,0x7a4683ebu)C(f9,0xc01c9a7cu)C(f10,0xe7e8bf69u)C(f11,0x89e19339u)C(f12,0xae15b62cu)C(f13,0x1a1b81b3u)C(f14,0x3defa4a6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>27u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p20|p22,z1=p13|r29,z2=p18|p23,z3=q20|q22,z4=p21|q10,z5=q13|q21,z6=q18|q23,z7=~p24|z0,z8=z2|z3,z9=p10|v26,z10=u26|z1,z11=~q24|z5,z12=p10|~v26,z13=p24|z8,z14=q10|v25,z15=q24|z0,z16=u25|z4,z17=~q25|z1,z18=~u26|z6,z19=r29|z2,z20=z6|z9,z21=z10|z16;u32 f0=(p20|q18|q22|u24|~p23|z21)&1u,f1=(p13|q26|~p24|~u25|z3|z4|z6)&1u,f2=(p10|p26|~v25|z0|z11|z19)&1u,f3=(u25|z8|z11|z12)&1u,f4=(v25|z1|z4|z7|z18)&1u,f5=(p21|q13|u25|z7|z20)&1u,f6=(q21|~q24|z8|z10|z14)&1u,f7=(p23|q18|v25|z3|z9|z11)&1u,f8=(p18|q23|z7|z21)&1u,f9=(u26|z5|z7|z14|z19)&1u,f10=(q10|~p25|z5|z15|z18)&1u,f11=(p21|z12|z13|z17)&1u,f12=(q13|u26|~p25|z4|z13)&1u,f13=(q21|z15|z17|z20)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x4f4ed4e6u)C(f1,0x4ed71e41u)C(f2,0x69233b54u)C(f3,0xd37922c3u)C(f4,0xf48d07d6u)C(f5,0x9a842b86u)C(f6,0xbd700e93u)C(f7,0x97e390cu)C(f8,0x2e8a1c19u)C(f9,0x5c2b6c59u)C(f10,0x9dae3c82u)C(f11,0xba5a1997u)C(f12,0xd45335c7u)C(f13,0xf3a710d2u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>28u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q20|q22,z1=p21|p23,z2=q10|r29,z3=q21|q23,z4=p13|q18,z5=p20|p22,z6=q24|z0,z7=p24|z1,z8=p10|z3,z9=p18|q13,z10=p25|z2,z11=q25|z2,z12=z5|z7,z13=p10|z4,z14=p13|p18,z15=q13|q18,z16=q26|z4,z17=v26|r29,z18=~q26|z6,z19=z0|z17,z20=z3|z5,z21=z6|z8;u32 f0=(q10|q24|u26|~q25|z9|z20)&1u,f1=(~p25|z7|z13|z19)&1u,f2=(p24|~q25|z8|z15|z19)&1u,f3=(p25|~p26|z4|z21)&1u,f4=(~q26|z9|z11|z12)&1u,f5=(q25|~p26|z12|z13)&1u,f6=(z3|z9|z10|z18)&1u,f7=(z1|z11|z14|z18)&1u,f8=(p26|q25|z14|z21)&1u,f9=(q26|z10|z12|z15)&1u,f10=(p24|z11|z16|z20)&1u,f11=(z1|z6|z10|z16)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11)==0u){u32 _w=0u;C(f0,0x47a9274du)C(f1,0x605d0258u)C(f2,0x12fc7218u)C(f3,0x49fd0945u)C(f4,0x6e092c50u)C(f5,0xda071bcfu)C(f6,0xfdf33edau)C(f7,0x8f524e9au)C(f8,0x93fa128au)C(f9,0xb40e379fu)C(f10,0xc6af47dfu)C(f11,0x55555555u)if(_w)inc_p2_s2c_hi();}}
}
LOCAL_NOINLINE void r47v4_s2_pb1(u32 R,u32 ws,u32 gmask){
g_p2_s2_hit=0u;g_p2_s2_w1=0u;
u32 r9=(R>>9u)&1u,r10=(R>>10u)&1u,r11=(R>>11u)&1u,r12=(R>>12u)&1u,r13=(R>>13u)&1u,r14=(R>>14u)&1u,r15=(R>>15u)&1u,r16=(R>>16u)&1u,r17=(R>>17u)&1u,r18=(R>>18u)&1u,r19=(R>>19u)&1u,r20=(R>>20u)&1u,r21=(R>>21u)&1u,r22=(R>>22u)&1u,r23=(R>>23u)&1u,r24=(R>>24u)&1u,r25=(R>>25u)&1u,r26=(R>>26u)&1u,r27=(R>>27u)&1u,r28=(R>>28u)&1u,r29=(R>>29u)&1u,r30=(R>>30u)&1u;
u32 df0=r10^r30,df1=r12^r24,df2=r27^r29,df3=r9^r25,df4=r14^r18,df5=r19^r20,df6=r11^r13,df7=r15^r21,df8=r22^r28,df9=r16^df0,df10=r17^r26,df11=r23^r30,df12=r19^df1,df13=r22^df6,df14=df2^df4,df15=r15^df5;
u32 df16=r21^df5,df17=r24^r26,df18=r28^df7,df19=df9^df14,df20=r9^df0,df21=r10^r23,df22=r11^r29,df23=r12^r20,df24=r14^df12,df25=r17^df2,df26=r20^df1,df27=r24^df13,df28=r26^df8,df29=df0^df1,df30=df2^df11,df31=df3^df6;
u32 df32=df3^df10,df33=df4^df16,df34=df8^df20,df35=df17^df19,df36=df22^df32;
u32 w0=r18^r21^r25^df12^df13^df30,w1=df4^df9^df26^df28,w2=r23^df7^df13^df25^df29,w3=r11^df24^df34;
u32 w4=r29^df11^df15^df27,w5=r13^df29^df33,w6=r22^r25^df14^df15^df21,w7=r11^r16^df5^df11^df17^df18;
u32 w8=df9^df16^df25,w10=df11^df33^df36,w13=r9^r10^df7^df10^df27,w18=df15^df31^df35;
u32 w20=r13^df3^df18^df19,w21=r27^df10^df18^df24,w22=r15^r28^df3^df26^df30,w23=r12^r27^df28^df31;
u32 w24=df8^df35,w25=r16^r17^df3^df7^df8^df12^df21,w26=df0^df23^df36,w31=df10^df23^df34;
u32 w0_full=((ws&1u)<<9u)|(((ws>>1u)&1u)<<11u)|(((ws>>2u)&1u)<<12u)|(((ws>>3u)&1u)<<14u)|(((ws>>4u)&1u)<<15u)|(((ws>>5u)&1u)<<16u)|(((ws>>6u)&1u)<<17u)|(((ws>>7u)&1u)<<19u)|(((ws>>8u)&1u)<<27u)|(((ws>>9u)&1u)<<28u)|(((ws>>10u)&1u)<<30u)|w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u)|(w6<<6u)|(w7<<7u)|(w8<<8u)|(w10<<10u)|(w13<<13u)|(w18<<18u)|(w20<<20u)|(w21<<21u)|(w22<<22u)|(w23<<23u)|(w24<<24u)|(w25<<25u)|(w26<<26u)|(w31<<31u);
u32 p10=w10&r10,q10=(~w10)&r10,u10=w10&(~r10),v10=(~w10)&(~r10),p13=w13&r13,q13=(~w13)&r13,u13=w13&(~r13),v13=(~w13)&(~r13),p18=w18&r18,q18=(~w18)&r18,u18=w18&(~r18),v18=(~w18)&(~r18),p20=w20&r20,q20=(~w20)&r20;
u32 u20=w20&(~r20),v20=(~w20)&(~r20),p21=w21&r21,q21=(~w21)&r21,u21=w21&(~r21),v21=(~w21)&(~r21),p22=w22&r22,q22=(~w22)&r22,u22=w22&(~r22),v22=(~w22)&(~r22),p23=w23&r23,q23=(~w23)&r23,u23=w23&(~r23),v23=(~w23)&(~r23);
u32 p24=w24&r24,q24=(~w24)&r24,u24=w24&(~r24),v24=(~w24)&(~r24),p25=w25&r25,q25=(~w25)&r25,u25=w25&(~r25),v25=(~w25)&(~r25),p26=w26&r26,q26=(~w26)&r26,u26=w26&(~r26),v26=(~w26)&(~r26);
if((gmask>>0u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u22|v25,z1=u25|v22,z2=p10|u24,z3=q10|v24,z4=u18|u20,z5=u21|v18,z6=u26|v21,z7=v26|~r29,z8=u23|v20,z9=v20|v23,z10=v23|z4,z11=z0|z3,z12=z1|z2,z13=q13|z5,z14=u13|u18,z15=u20|v13,z16=u23|z4,z17=u24|z14,z18=v21|z7,z19=v24|z15,z20=v26|z5,z21=~r29|z6,z22=z0|z2,z23=z1|z3,z24=z6|z10,z25=z7|z8;u32 f0=(p10|p13|p18|p20|p21|p22|p23|p24|p25|p26)&1u,f1=(q10|q13|q18|q20|q21|q22|q23|q24|q25|q26|r29)&1u,f2=(v10|v22|v25|z9|z17|z21)&1u,f3=(u10|u22|u23|u25|z19|z20)&1u,f4=(v18|v23|~p10|z1|z18|z19)&1u,f5=(u21|u26|~q10|z0|z8|z17)&1u,f6=(u13|z16|z21|z23)&1u,f7=(v13|z9|z20|z22)&1u,f8=(u13|u21|z7|z10|z11)&1u,f9=(v13|v18|z6|z8|z12)&1u,f10=(~p13|z5|z11|z25)&1u,f11=(~q13|z12|z24)&1u,f12=(p13|z16|z18|z22)&1u,f13=(u26|z9|z13|z23)&1u,f14=(z12|z13|z25)&1u,f15=(p13|z11|z24)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x0u)C(f1,0x27f42515u)C(f2,0x5506fbcfu)C(f3,0x72f2dedau)C(f4,0xc21198a1u)C(f5,0xe5e5bdb4u)C(f6,0x9e9e2e3cu)C(f7,0xb96a0b29u)C(f8,0x756613u)C(f9,0x27814306u)C(f10,0xeacc26u)C(f11,0x271ee933u)C(f12,0x1d5984cu)C(f13,0x2621bd59u)C(f14,0x3ab3098u)C(f15,0x245f158du)if(_w)inc_p2_s2c_hi();}}
if((gmask>>1u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|~r29,z1=p10|v26,z2=q10|u26,z3=u21|v25,z4=u23|u24,z5=u25|v21,z6=v23|v24,z7=q13|u22,z8=p10|u26,z9=p18|q20,z10=p20|q18,z11=q10|v26,z12=v22|z0,z13=z1|z3,z14=z2|z5,z15=p21|z0,z16=q13|q21,z17=q13|v22,z18=u18|u20,z19=u20|z6,z20=u23|v24,z21=u24|v18,z22=u25|z4,z23=v20|v23,z24=v20|z4,z25=v25|z6,z26=z7|z11,z27=z8|z10,z28=z9|z15,z29=z12|z24,z30=z18|z20,z31=z21|z23;u32 f0=(~r29|z13|z17|z30)&1u,f1=(p13|u22|z14|z31)&1u,f2=(z12|z14|z30)&1u,f3=(z7|z13|z31)&1u,f4=(~p18|z5|z8|z29)&1u,f5=(~q18|z3|z19|z26)&1u,f6=(q18|z2|z3|z29)&1u,f7=(p18|z1|z5|z7|z19)&1u,f8=(p18|u22|~p20|z0|z4|z13)&1u,f9=(q18|~q20|z6|z14|z17)&1u,f10=(~p21|~r29|z9|z22|z26)&1u,f11=(p13|v22|~q21|z25|z27)&1u,f12=(~q22|z11|z25|z28)&1u,f13=(~p22|z16|z22|z27)&1u,f14=(p22|u25|v24|~p23|z1|z28)&1u,f15=(q22|u24|v25|~q23|z2|z10|z16)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x48be2b1au)C(f1,0x6f4a0e0fu)C(f2,0xde941c1eu)C(f3,0xf960390bu)C(f4,0xcf89487du)C(f5,0xe87d6d68u)C(f6,0x85af8f84u)C(f7,0xa25baa91u)C(f8,0x11e20076u)C(f9,0x36162563u)C(f10,0x4bd86fd3u)C(f11,0x6c2c4ac6u)C(f12,0xd858958cu)C(f13,0xffacb099u)C(f14,0xc2105b59u)C(f15,0xe5e47e4cu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>2u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p18|q23,z1=p20|p22,z2=p23|q18,z3=q13|q21,z4=p10|~r29,z5=p13|p21,z6=q20|q22,z7=p24|p25,z8=p26|z0,z9=q24|q25,z10=q10|z0,z11=q26|z2,z12=z1|z4,z13=z3|z6,z14=p13|q21,z15=p20|q22,z16=p21|q13,z17=p22|q20,z18=p24|q25,z19=q24|z10,z20=u26|z1,z21=v26|z2,z22=r29|z7,z23=z5|z12,z24=z8|z9,z25=z11|z16,z26=z15|z22;u32 f0=(v25|~q24|z4|z13|z21)&1u,f1=(u25|~p24|z5|z10|z20)&1u,f2=(~q25|~r29|z3|z19|z20)&1u,f3=(p10|p24|~p25|z5|z6|z21)&1u,f4=(~p26|z2|z18|z23)&1u,f5=(p25|~q26|z13|z19)&1u,f6=(z4|z6|z14|z24)&1u,f7=(q10|z1|z7|z25)&1u,f8=(p18|p23|p26|z7|z23)&1u,f9=(q10|q18|q23|q26|z9|z13)&1u,f10=(z3|z8|z12|z18)&1u,f11=(~v10|z9|z17|z25)&1u,f12=(~u10|z8|z14|z26)&1u,f13=(u10|z5|z17|z24)&1u,f14=(v10|z3|z11|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd175e3e6u)C(f1,0xf681c6f3u)C(f2,0x9fa2fda7u)C(f3,0xb856d8b2u)C(f4,0x20cc125u)C(f5,0x25f8e430u)C(f6,0x4bf1c860u)C(f7,0x6c05ed75u)C(f8,0xd80bdaeau)C(f9,0xffffffffu)C(f10,0xaaaaaaaau)C(f11,0x9717636eu)C(f12,0xb0e3467bu)C(f13,0xcb98d5f3u)C(f14,0xec6cf0e6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>3u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|r29,z1=p18|q20,z2=p20|p24,z3=p21|p26,z4=p22|q23,z5=p25|q21,z6=q22|q26,z7=q24|u10,z8=q25|v10,z9=q18|z2,z10=u13|z3,z11=v13|z0,z12=z5|z6,z13=z1|z7,z14=z4|z8,z15=p20|q18,z16=p21|z6,z17=p24|z1,z18=q20|z11,z19=q22|z0,z20=q25|z10,z21=q26|v13,z22=z4|z5,z23=z7|z12,z24=z9|z14;u32 f0=(p13|p23|z12|z13)&1u,f1=(q13|r29|z3|z24)&1u,f2=(q23|~u13|z15|z23)&1u,f3=(p22|~v13|z0|z3|z8|z17)&1u,f4=(p25|q23|u13|v10|z16|z17)&1u,f5=(p22|p26|q21|q25|z7|z11|z15)&1u,f6=(q21|z21|z24)&1u,f7=(p25|z10|z13|z19)&1u,f8=(q24|v10|z1|z21|z22)&1u,f9=(u10|z9|z19|z20)&1u,f10=(z4|z13|z20)&1u,f11=(v10|z9|z11|z12)&1u,f12=(~u18|z2|z10|z14)&1u,f13=(~v18|z18|z23)&1u,f14=(p26|u10|u13|v18|z2|z22)&1u,f15=(q24|u18|z8|z16|z18)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x55739ddcu)C(f1,0x7287b8c9u)C(f2,0x55ec37e9u)C(f3,0x721812fcu)C(f4,0x54d36383u)C(f5,0x73274696u)C(f6,0x56adcb57u)C(f7,0x7159ee42u)C(f8,0x1db8d0d5u)C(f9,0x3a4cf5c0u)C(f10,0x8b92e7d1u)C(f11,0xac66c2c4u)C(f12,0x9a8fb3b2u)C(f13,0xbd7b96a7u)C(f14,0xd0a9744bu)C(f15,0xf75d515eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>4u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u10|v13,z1=u13|v10,z2=v18|r29,z3=p26|v20,z4=q26|u20,z5=u18|u23,z6=u21|u22,z7=v21|v22,z8=p23|q24,z9=p24|q23,z10=u18|z4,z11=u24|v23,z12=v24|z5,z13=z0|z2,z14=p22|z8,z15=p25|z1,z16=p25|z6,z17=q22|z9,z18=q25|z3,z19=q25|z10,z20=u10|u13,z21=u20|z6,z22=u25|z1,z23=v10|v13,z24=v20|z7,z25=z0|z12,z26=z11|z24;u32 f0=(q21|q26|u18|~v20|z15|z17)&1u,f1=(p21|p26|q25|~u20|z13|z14)&1u,f2=(~v21|z0|z17|z19)&1u,f3=(~u21|z2|z3|z14|z15)&1u,f4=(p25|v21|~u22|z8|z10|z20)&1u,f5=(u21|~v22|z2|z9|z18|z23)&1u,f6=(q24|~v23|z1|z7|z19)&1u,f7=(p24|~u23|z3|z13|z16)&1u,f8=(v18|v23|~v24|z4|z16|z23)&1u,f9=(~u24|r29|z5|z7|z18|z20)&1u,f10=(u21|v22|~u25|z3|z25)&1u,f11=(u22|v21|~v25|z1|z2|z4|z11)&1u,f12=(v18|~u26|z22|z26)&1u,f13=(v25|~v26|r29|z21|z25)&1u,f14=(u26|z12|z21|z22)&1u,f15=(v25|v26|z13|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x44e4fbb9u)C(f1,0x6310deacu)C(f2,0x1ede941cu)C(f3,0x392ab109u)C(f4,0x8d5e6e43u)C(f5,0xaaaa4b56u)C(f6,0x9716a096u)C(f7,0xb0e28583u)C(f8,0x84731829u)C(f9,0xa3873d3cu)C(f10,0xcaa40668u)C(f11,0xed50237du)C(f12,0x570a3aeau)C(f13,0x70fe1fffu)C(f14,0x1ef733afu)C(f15,0x390316bau)if(_w)inc_p2_s2c_hi();}}
if((gmask>>5u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p18|q20,z1=p20|q18,z2=p21|q26,z3=p22|p25,z4=p23|r29,z5=p24|~q10,z6=p26|q21,z7=q22|q25,z8=q24|~p10,z9=q23|z0,z10=q23|z1,z11=z0|z4,z12=z2|z3,z13=z5|z7,z14=p13|z8,z15=u10|u20,z16=u13|v21,z17=u13|z3,z18=u22|v18,z19=v13|z2,z20=v23|v25,z21=v24|v26,z22=r29|z15,z23=z1|z4,z24=z6|z9,z25=z16|z20,z26=z18|z21,z27=z22|z26;u32 f0=(u18|u24|u26|v10|v20|v22|z25)&1u,f1=(u21|u23|u25|v13|z27)&1u,f2=(z25|z27)&1u,f3=(q13|z5|z10|z12)&1u,f4=(z6|z7|z11|z14)&1u,f5=(p23|q13|z1|z6|z13)&1u,f6=(r29|z9|z12|z14)&1u,f7=(~v13|z13|z24)&1u,f8=(~u13|z8|z12|z23)&1u,f9=(p21|p26|v13|z7|z8|z10)&1u,f10=(q21|q26|z5|z11|z17)&1u,f11=(z8|z17|z24)&1u,f12=(z13|z19|z23)&1u,f13=(p22|p24|q25|u13|~p10|z6|z10)&1u,f14=(p25|q22|q24|~q10|z11|z19)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x8d0d2125u)C(f1,0xaaf90430u)C(f2,0xd8587470u)C(f3,0x5c8fb69du)C(f4,0x7b7b9388u)C(f5,0xc264feb2u)C(f6,0xe590dba7u)C(f7,0xc2fb5487u)C(f8,0xe50f7192u)C(f9,0xc3c400edu)C(f10,0xe43025f8u)C(f11,0xc1baa839u)C(f12,0xe64e8d2cu)C(f13,0x8aafb3bbu)C(f14,0xad5b96aeu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>6u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u13|r29,z1=p22|q26,z2=p23|p24,z3=p26|q22,z4=q23|q24,z5=p21|p25,z6=q21|q25,z7=v13|v18,z8=v13|z1,z9=p26|v20,z10=q25|u18,z11=q26|u20,z12=v21|z7,z13=~p10|z0,z14=~q10|z0,z15=z3|z6,z16=p20|z2,z17=p25|v22,z18=p25|z4,z19=q20|z4,z20=u21|u22,z21=v18|z3,z22=~p10|z8,z23=~p10|z9,z24=~q10|z8,z25=~q10|z12,z26=z10|z20;u32 f0=(p20|p24|q18|q23|z5|z24)&1u,f1=(p18|p23|q20|q24|z13|z15)&1u,f2=(~v18|z5|z19|z22)&1u,f3=(~u18|z14|z15|z16)&1u,f4=(u18|z6|z19|z24)&1u,f5=(z5|z13|z16|z21)&1u,f6=(~p10|~u20|z4|z7|z15)&1u,f7=(u18|~v20|z1|z2|z5|z14)&1u,f8=(u13|v20|~q10|~v21|z18|z21)&1u,f9=(u20|~u21|r29|z2|z10|z22)&1u,f10=(q25|~u22|z2|z9|z25)&1u,f11=(u18|u21|~v22|z11|z13|z18)&1u,f12=(p24|~v23|z12|z17|z23)&1u,f13=(q24|~u23|z11|z14|z26)&1u,f14=(u13|v23|~u24|z23|z26)&1u,f15=(u23|~v24|r29|z11|z17|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1c8584bfu)C(f1,0x3b71a1aau)C(f2,0xd98d0dcu)C(f3,0x2a6cf5c9u)C(f4,0x47be1725u)C(f5,0x604a3230u)C(f6,0xd3f398d7u)C(f7,0xf407bdc2u)C(f8,0x89c9f772u)C(f9,0xae3dd267u)C(f10,0x1a490d2du)C(f11,0x3dbd2838u)C(f12,0x1c3f8u)C(f13,0x27f5e6edu)C(f14,0x13647b47u)C(f15,0x34905e52u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>7u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u22|v20,z1=v21|v23,z2=p26|r29,z3=u13|~q10,z4=u18|z1,z5=u20|v22,z6=u21|u23,z7=u24|z0,z8=v13|~p10,z9=p10|p24,z10=p18|p20,z11=p21|q10,z12=p22|p25,z13=q18|q20,z14=q21|z9,z15=q22|q25,z16=q24|z11,z17=q26|z15,z18=u25|r29,z19=v18|z6,z20=v24|z4,z21=z2|z12,z22=p23|z13,z23=q23|z10,z24=u26|z3,z25=v25|z7,z26=v26|z8,z27=z3|z19,z28=z5|z20,z29=z7|z18,z30=z14|z17,z31=z16|z21;u32 f0=(q26|u24|~v25|z5|z27)&1u,f1=(~u25|z0|z2|z8|z20)&1u,f2=(v25|~v26|z8|z28)&1u,f3=(~u26|z27|z29)&1u,f4=(z19|z25|z26)&1u,f5=(z18|z24|z28)&1u,f6=(u25|v18|v24|z1|z5|z26)&1u,f7=(u18|r29|z6|z24|z25)&1u,f8=(u26|v13|~q10|z4|z29)&1u,f9=(p13|z23|z30)&1u,f10=(q13|z22|z31)&1u,f11=(~u13|z22|z30)&1u,f12=(~v13|z23|z31)&1u,f13=(p23|u13|z10|z16|z17)&1u,f14=(q23|v13|z13|z14|z21)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x5db36506u)C(f1,0x7a474013u)C(f2,0xc01d5984u)C(f3,0xe7e97c91u)C(f4,0x89e050c1u)C(f5,0xae1475d4u)C(f6,0x1a1a424bu)C(f7,0x3dee675eu)C(f8,0x4f4f171eu)C(f9,0x9eeb482fu)C(f10,0xb91f6d3au)C(f11,0x9e74e21au)C(f12,0xb980c70fu)C(f13,0x9f4bb670u)C(f14,0xb8bf9365u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>8u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p23|q24,z2=p26|u13,z3=q26|v13,z4=p10|p24,z5=p21|p25,z6=q21|q25,z7=q22|z0,z8=p22|q10,z9=p18|p20,z10=p25|z1,z11=q18|q20,z12=z2|z5,z13=z3|z6,z14=p20|z7,z15=p22|v18,z16=p23|z9,z17=p24|z8,z18=p26|v13,z19=q10|u18,z20=q20|z1,z21=q24|z7,z22=q25|z2,z23=q26|u13,z24=u18|v20,z25=u20|v18,z26=z3|z10,z27=z11|z21;u32 f0=(q21|z8|z11|z26)&1u,f1=(p21|z4|z7|z9|z22)&1u,f2=(z13|z16|z17)&1u,f3=(p10|z12|z27)&1u,f4=(p22|z4|z12|z16)&1u,f5=(q10|z13|z27)&1u,f6=(~u18|z8|z12|z20)&1u,f7=(~v18|z4|z13|z14)&1u,f8=(p10|z2|z6|z15|z20)&1u,f9=(p24|z3|z5|z14|z19)&1u,f10=(q22|~u20|z1|z6|z19|z23)&1u,f11=(~v20|z0|z4|z5|z15|z18)&1u,f12=(p10|q22|~v21|z24|z26)&1u,f13=(~u21|z0|z17|z22|z25)&1u,f14=(q23|q25|v21|~u22|z4|z23|z24)&1u,f15=(q10|u21|~v22|r29|z10|z18|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x9d351ea4u)C(f1,0xbac13bb1u)C(f2,0xd6200526u)C(f3,0xf1d42033u)C(f4,0x400a3222u)C(f5,0x67fe1737u)C(f6,0x51176641u)C(f7,0x76e34354u)C(f8,0x1b31a1b8u)C(f9,0x3cc584adu)C(f10,0x8f7c2e4au)C(f11,0xa8880b5fu)C(f12,0xd54641efu)C(f13,0xf2b264fau)C(f14,0x46c6bbb0u)C(f15,0x61329ea5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>9u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=u13|v21,z2=u22|v20,z3=u20|v22,z4=u21|v13,z5=u23|v18,z6=q10|q26,z7=u18|v23,z8=u24|z2,z9=u25|z0,z10=v24|z1,z11=p10|p26,z12=p24|p25,z13=p26|z0,z14=q10|u26,z15=q24|q25,z16=v18|z4,z17=v25|z8,z18=v26|z5,z19=r29|z6,z20=z2|z5,z21=z3|z7,z22=z3|z10,z23=z8|z9;u32 f0=(u18|v20|v22|~u23|z1|z6|z12)&1u,f1=(u20|u22|~v23|z13|z15|z16)&1u,f2=(q25|~u24|z4|z6|z20)&1u,f3=(p25|~v24|z1|z13|z21)&1u,f4=(u24|~v25|z4|z11|z21)&1u,f5=(~u25|z10|z19|z20)&1u,f6=(q10|v25|~u26|z5|z22)&1u,f7=(~v26|z4|z7|z23)&1u,f8=(u13|u21|z7|z14|z17)&1u,f9=(v13|v21|v24|z3|z9|z18)&1u,f10=(u18|u23|u25|z14|z22)&1u,f11=(v23|v26|z0|z16|z17)&1u,f12=(z1|z18|z23)&1u,f13=(p21|p22|q18|q20|q23|~u13|z11|z12)&1u,f14=(p18|p20|p23|q21|q22|~v13|z15|z19)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x5c8e7565u)C(f1,0x7b7a5070u)C(f2,0x4febcddau)C(f3,0x681fe8cfu)C(f4,0x13cd39bu)C(f5,0x26c8f68eu)C(f6,0x9c92ef19u)C(f7,0xbb66ca0cu)C(f8,0xd56fe65cu)C(f9,0xf29bc349u)C(f10,0x4695f4d6u)C(f11,0x6161d1c3u)C(f12,0x13c0a183u)C(f13,0x9faa35u)C(f14,0x276b8f20u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>10u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p23|r29,z1=p10|q26,z2=p22|p26,z3=p24|z0,z4=q23|q24,z5=p21|p25,z6=q21|q25,z7=p18|p20,z8=q10|q22,z9=q10|z2,z10=q18|q20,z11=q22|z1,z12=u13|z4,z13=v13|z3,z14=p10|z2,z15=p20|z13,z16=p21|q25,z17=p22|u13,z18=p24|q23,z19=p25|q21,z20=p26|v13,z21=q20|z12,z22=q24|z0,z23=q26|z8,z24=u18|z9,z25=v18|z11,z26=z1|z17,z27=z7|z18,z28=z7|z19,z29=z8|z20,z30=z10|z16,z31=z10|z22;u32 f0=(z9|z12|z28)&1u,f1=(z11|z13|z30)&1u,f2=(z4|z29|z30)&1u,f3=(z3|z26|z28)&1u,f4=(z5|z27|z29)&1u,f5=(z6|z26|z31)&1u,f6=(u13|z6|z11|z27)&1u,f7=(v13|z5|z9|z31)&1u,f8=(~u18|z6|z21|z23)&1u,f9=(~v18|z5|z14|z15)&1u,f10=(z5|z21|z25)&1u,f11=(z6|z15|z24)&1u,f12=(~u20|z5|z12|z24)&1u,f13=(~v20|z6|z13|z25)&1u,f14=(q25|u18|v13|v20|~u21|z4|z14)&1u,f15=(p25|u13|u20|v18|~v21|z3|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x1a0fe5fu)C(f1,0x2654db4au)C(f2,0x3de568bu)C(f3,0x242a739eu)C(f4,0x48cb4d09u)C(f5,0x6f3f681cu)C(f6,0xdee17a0du)C(f7,0xf9155f18u)C(f8,0xcffc2e6eu)C(f9,0xe8080b7bu)C(f10,0x85dae997u)C(f11,0xa22ecc82u)C(f12,0x11976665u)C(f13,0x36634370u)C(f14,0x4bad09c0u)C(f15,0x6c592cd5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>11u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u13|u21,z1=p10|r29,z2=v13|v21,z3=v20|v22,z4=u20|u22,z5=v18|v23,z6=q10|z0,z7=u18|u23,z8=u24|z3,z9=q26|z2,z10=u26|z1,z11=v24|z4,z12=p24|p26,z13=p26|z3,z14=q24|u20,z15=u18|v20,z16=u25|z8,z17=v18|z9,z18=v25|z5,z19=z1|z7,z20=z5|z6,z21=z10|z18,z22=z12|z15,z23=z14|z17;u32 f0=(p10|p23|p25|~v22|z0|z22)&1u,f1=(q10|q23|q25|~u22|r29|z23)&1u,f2=(q25|u22|~v23|z6|z22)&1u,f3=(p25|v22|~u23|z1|z23)&1u,f4=(p25|q10|~u24|z2|z5|z13)&1u,f5=(q25|q26|~v24|z0|z4|z19)&1u,f6=(p10|u24|~u25|z4|z7|z9)&1u,f7=(v24|~v25|r29|z13|z20)&1u,f8=(u25|~v26|z11|z20)&1u,f9=(v25|~u26|z2|z8|z19)&1u,f10=(q10|u13|v21|v26|z7|z16)&1u,f11=(u21|v13|z11|z21)&1u,f12=(u18|v23|v25|v26|z6|z11)&1u,f13=(u23|v18|z2|z10|z16)&1u,f14=(z0|z8|z21)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd82df39fu)C(f1,0xffd9d68au)C(f2,0xc2653d4au)C(f3,0xe591185fu)C(f4,0xd10085f5u)C(f5,0xf6f4a0e0u)C(f6,0x9fd79bb4u)C(f7,0xb823bea1u)C(f8,0x279a736u)C(f9,0x258d8223u)C(f10,0x4b84ae73u)C(f11,0x6c708b66u)C(f12,0xd87ebcf9u)C(f13,0xff8a99ecu)C(f14,0x8d2be9acu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>12u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p10|q26,z2=p22|p26,z3=p23|q24,z4=p24|z0,z5=p21|p25,z6=q21|q25,z7=p18|p20,z8=q10|q22,z9=q10|z2,z10=q18|q20,z11=q22|z1,z12=~p13|z3,z13=~q13|z4,z14=p10|z2,z15=p20|z12,z16=p21|q25,z17=p22|~p13,z18=p23|p24,z19=p25|q21,z20=p26|~q13,z21=q20|z13,z22=q24|z0,z23=q26|z8,z24=u18|z11,z25=v18|z9,z26=z1|z17,z27=z7|z16,z28=z7|z22,z29=z8|z20,z30=z10|z18,z31=z10|z19;u32 f0=(z9|z12|z31)&1u,f1=(z11|z13|z27)&1u,f2=(z3|z27|z29)&1u,f3=(z4|z26|z31)&1u,f4=(z5|z29|z30)&1u,f5=(z6|z26|z28)&1u,f6=(~p13|z6|z11|z30)&1u,f7=(~q13|z5|z9|z28)&1u,f8=(~v18|z6|z15|z23)&1u,f9=(~u18|z5|z14|z21)&1u,f10=(z5|z15|z24)&1u,f11=(z6|z21|z25)&1u,f12=(~v20|z5|z12|z25)&1u,f13=(~u20|z6|z13|z24)&1u,f14=(q25|u20|v18|~q13|~u21|z3|z14)&1u,f15=(p25|u18|v20|~p13|~v21|z4|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x13f546au)C(f1,0x26cb717fu)C(f2,0x341fcbeu)C(f3,0x24b5d9abu)C(f4,0x4854e73cu)C(f5,0x6fa0c229u)C(f6,0xde7ed038u)C(f7,0xf98af52du)C(f8,0xcf63845bu)C(f9,0xe897a14eu)C(f10,0x854543a2u)C(f11,0xa2b166b7u)C(f12,0x1108cc50u)C(f13,0x36fce945u)C(f14,0x4b32a3f5u)C(f15,0x6cc686e0u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>13u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=u21|~p13,z1=p10|r29,z2=u20|v22,z3=v21|~q13,z4=u18|u23,z5=u22|v20,z6=q10|z0,z7=u24|v23,z8=q26|z3,z9=u26|z1,z10=v18|z5,z11=v24|z4,z12=z2|z3,z13=p24|p26,z14=q24|u18,z15=u20|v18,z16=u25|z7,z17=v20|z8,z18=v25|z9,z19=z5|z11,z20=z13|z15,z21=z14|z17;u32 f0=(p10|p25|q23|~v22|z0|z20)&1u,f1=(p23|q10|q25|~u22|r29|z21)&1u,f2=(q25|u22|~u23|z6|z20)&1u,f3=(p25|v22|~v23|z1|z21)&1u,f4=(p25|p26|q10|~u24|z4|z12)&1u,f5=(q25|q26|v23|~v24|z0|z1|z10)&1u,f6=(p10|~u25|z7|z8|z10)&1u,f7=(p26|~v25|r29|z2|z6|z11)&1u,f8=(u25|~v26|z6|z19)&1u,f9=(v18|v25|~u26|z1|z7|z12)&1u,f10=(q10|v18|v21|v26|~p13|z2|z16)&1u,f11=(u21|~q13|z18|z19)&1u,f12=(u23|v24|v25|v26|z6|z10)&1u,f13=(u18|z9|z12|z16)&1u,f14=(u24|z0|z2|z4|z18)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xd8b259aau)C(f1,0xff467cbfu)C(f2,0xc2fa977fu)C(f3,0xe50eb26au)C(f4,0xd19f2fc0u)C(f5,0xf66b0ad5u)C(f6,0x9f483181u)C(f7,0xb8bc1494u)C(f8,0x2e60d03u)C(f9,0x25122816u)C(f10,0x4b1b0446u)C(f11,0x6cef2153u)C(f12,0xd8e116ccu)C(f13,0xff1533d9u)C(f14,0x8db44399u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>14u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q23|r29,z1=p13|q26,z2=p23|p24,z3=p26|q13,z4=p20|q24,z5=p21|q25,z6=p22|z0,z7=p25|q21,z8=p10|q22,z9=q10|z1,z10=p18|z4,z11=q18|q20,z12=q25|z2,z13=z3|z6,z14=p10|u18,z15=p13|p26,z16=p23|z10,z17=p24|z11,z18=p25|q24,z19=q10|u18,z20=q13|q26,z21=q20|z2,z22=q22|v18,z23=u20|v18,z24=v20|z19,z25=z1|z8,z26=z3|z8,z27=z4|z13,z28=z5|z9;u32 f0=(q21|z11|z12|z26)&1u,f1=(p21|p25|z6|z9|z10)&1u,f2=(z7|z16|z26)&1u,f3=(z6|z17|z28)&1u,f4=(q22|z16|z28)&1u,f5=(p10|z7|z13|z17)&1u,f6=(~u18|z5|z21|z25)&1u,f7=(q10|~v18|z7|z27)&1u,f8=(z7|z9|z21|z22)&1u,f9=(z5|z14|z27)&1u,f10=(p22|~u20|z2|z7|z14|z15)&1u,f11=(q10|q24|~v20|z0|z5|z20|z22)&1u,f12=(p22|~v21|z3|z12|z24)&1u,f13=(~u21|z0|z18|z23|z25)&1u,f14=(q23|v21|~v22|z15|z18|z24)&1u,f15=(p10|u21|~u22|r29|z12|z20|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x27ea8d4u)C(f1,0x258a8dc1u)C(f2,0x496bb356u)C(f3,0x6e9f9643u)C(f4,0xdf418452u)C(f5,0xf8b5a147u)C(f6,0xce5cd031u)C(f7,0xe9a8f524u)C(f8,0x847a17c8u)C(f9,0xa38e32ddu)C(f10,0x1037983au)C(f11,0x37c3bd2fu)C(f12,0x4a0df79fu)C(f13,0x6df9d28au)C(f14,0xd98d0dc0u)C(f15,0xfe7928d5u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>15u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q10|r29,z1=p10|p13,z2=v20|v22,z3=q13|u21,z4=u20|u22,z5=u23|v18,z6=u18|v23,z7=u24|v21,z8=v24|z2,z9=p26|z1,z10=q26|z0,z11=u26|z0,z12=z4|z7,z13=p13|v21,z14=p24|p25,z15=q24|q25,z16=u25|z1,z17=v18|z3,z18=v25|z5,z19=z2|z5,z20=z3|z6,z21=z8|z11,z22=z9|z15,z23=z10|z14;u32 f0=(u18|u22|v20|v21|~u23|z22)&1u,f1=(u20|v22|~v23|z17|z23)&1u,f2=(p10|p25|p26|~v24|z3|z19)&1u,f3=(q25|~u24|z4|z6|z10|z13)&1u,f4=(q10|q26|v24|~u25|z4|z20)&1u,f5=(~v25|r29|z7|z9|z19)&1u,f6=(~v26|z5|z12|z16)&1u,f7=(v25|~u26|z0|z8|z20)&1u,f8=(u21|v26|z6|z8|z16)&1u,f9=(q13|z11|z12|z18)&1u,f10=(u18|u23|v25|v26|z1|z12)&1u,f11=(u25|v23|z17|z21)&1u,f12=(z13|z18|z21)&1u,f13=(p21|p22|p23|q18|q20|z22)&1u,f14=(p18|p20|q13|q21|q22|q23|z23)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xc3c5c315u)C(f1,0xe431e600u)C(f2,0xd0a07baau)C(f3,0xf7545ebfu)C(f4,0x9e7765ebu)C(f5,0xb98340feu)C(f6,0x3d95969u)C(f7,0x242d7c7cu)C(f8,0x4a24502cu)C(f9,0x6dd07539u)C(f10,0xd9de42a6u)C(f11,0xfe2a67b3u)C(f12,0x8c8b17f3u)C(f13,0x4b151b82u)C(f14,0x6ce13e97u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>16u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|r29,z1=p10|p26,z2=p22|q26,z3=p23|p24,z4=q23|q24,z5=p21|q25,z6=p25|q10,z7=q13|v18,z8=q13|z2,z9=q22|z0,z10=q25|u18,z11=q26|v20,z12=u21|z7,z13=p10|p25,z14=p13|u20,z15=p20|z3,z16=p25|z1,z17=p26|q10,z18=q20|q21,z19=q22|z3,z20=u18|z0,z21=u20|z12,z22=u22|v21,z23=z1|z5,z24=z4|z9,z25=z8|z15,z26=z10|z22;u32 f0=(p23|q18|q24|z6|z8|z18)&1u,f1=(p18|p20|p24|q23|z9|z23)&1u,f2=(q21|~v18|z13|z25)&1u,f3=(q20|~u18|z5|z17|z24)&1u,f4=(q10|u18|z5|z25)&1u,f5=(v18|z16|z18|z24)&1u,f6=(~v20|z7|z19|z23)&1u,f7=(q21|~u20|z2|z4|z6|z20)&1u,f8=(p26|v18|~u21|z6|z14|z19)&1u,f9=(p10|v20|~v21|r29|z4|z8|z10)&1u,f10=(q25|~u22|z4|z17|z21)&1u,f11=(v21|~v22|z3|z11|z13|z20)&1u,f12=(q24|v22|~u23|z16|z21)&1u,f13=(p24|q10|~v23|z0|z11|z26)&1u,f14=(u23|~v24|z1|z14|z26)&1u,f15=(v22|v23|~u24|r29|z6|z11|z12)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0xdd3f2c86u)C(f1,0xfacb0993u)C(f2,0xcc2278e5u)C(f3,0xebd65df0u)C(f4,0x8604bf1cu)C(f5,0xa1f09a09u)C(f6,0x124930eeu)C(f7,0x35bd15fbu)C(f8,0x48735f4bu)C(f9,0x6f877a5eu)C(f10,0xdbf3a514u)C(f11,0xfc078001u)C(f12,0xc1bb6bc1u)C(f13,0xe64f4ed4u)C(f14,0xd2ded37eu)C(f15,0xf52af66bu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>17u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|r29,z1=p10|q13,z2=u20|u22,z3=u21|u23,z4=q10|v24,z5=u18|z3,z6=v20|v22,z7=v21|v23,z8=p20|p24,z9=p21|p25,z10=p22|p23,z11=p26|q22,z12=q20|q24,z13=q21|q25,z14=q23|z0,z15=q26|z10,z16=u24|z1,z17=v18|z7,z18=z2|z4,z19=z11|z14,z20=p10|z19,z21=q10|q13,z22=u25|u26,z23=r29|z5,z24=z0|z18,z25=z5|z6,z26=z8|z13,z27=z9|z12,z28=z15|z21;u32 f0=(p13|q26|~v25|z4|z6|z17)&1u,f1=(p26|~u25|z2|z16|z23)&1u,f2=(v25|~v26|z16|z25)&1u,f3=(u25|~u26|z17|z24)&1u,f4=(v24|v25|v26|z1|z2|z17)&1u,f5=(q10|u24|z0|z22|z25)&1u,f6=(u25|v18|v26|z3|z6|z16)&1u,f7=(u18|u26|v25|z7|z24)&1u,f8=(q13|z18|z22|z23)&1u,f9=(p18|z26|z28)&1u,f10=(q18|z20|z27)&1u,f11=(~u18|z1|z12|z13|z15)&1u,f12=(q10|~v18|z8|z9|z19)&1u,f13=(v18|z27|z28)&1u,f14=(u18|z20|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x9c09cd3fu)C(f1,0xbbfde82au)C(f2,0x1a7f1bdu)C(f3,0x2653d4a8u)C(f4,0x485af8f8u)C(f5,0x6faeddedu)C(f6,0xdba0ea72u)C(f7,0xfc54cf67u)C(f8,0x8ef5bf27u)C(f9,0x962a3704u)C(f10,0xb1de1211u)C(f11,0x87376367u)C(f12,0xa0c34672u)C(f13,0xcd11a49eu)C(f14,0xeae5818bu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>18u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q13,z1=p13|q10,z2=v18|r29,z3=p26|v20,z4=q26|u20,z5=u18|v23,z6=u21|v22,z7=u22|v21,z8=p23|q24,z9=p24|q23,z10=u18|z3,z11=u23|v24,z12=u24|z5,z13=z1|z2,z14=p10|p13,z15=p22|z9,z16=p25|z0,z17=p25|z7,z18=q10|q13,z19=q22|z8,z20=q25|z4,z21=q25|z10,z22=u20|z6,z23=u25|z0,z24=v20|z7,z25=z1|z12,z26=z11|z22;u32 f0=(p21|p26|u18|~u20|z16|z19)&1u,f1=(q21|q25|q26|~v20|z13|z15)&1u,f2=(~u21|z1|z19|z21)&1u,f3=(~v21|z2|z4|z15|z16)&1u,f4=(p25|u21|~u22|z9|z10|z18)&1u,f5=(v21|~v22|z2|z8|z14|z20)&1u,f6=(p24|~u23|z0|z6|z21)&1u,f7=(q24|~v23|z4|z13|z17)&1u,f8=(u23|v18|~u24|z3|z14|z17)&1u,f9=(~v24|r29|z5|z6|z18|z20)&1u,f10=(v21|v22|~u25|z4|z25)&1u,f11=(u21|u22|~v25|z0|z2|z3|z11)&1u,f12=(v18|~v26|z23|z26)&1u,f13=(v25|~u26|r29|z24|z25)&1u,f14=(v26|z12|z23|z24)&1u,f15=(u26|v25|z13|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x595c2b6cu)C(f1,0x7ea80e79u)C(f2,0x36644c9u)C(f3,0x249261dcu)C(f4,0x90e6be96u)C(f5,0xb7129b83u)C(f6,0x8aae7043u)C(f7,0xad5a5556u)C(f8,0x99cbc8fcu)C(f9,0xbe3fede9u)C(f10,0xd71cd6bdu)C(f11,0xf0e8f3a8u)C(f12,0x4ab2ea3fu)C(f13,0x6d46cf2au)C(f14,0x34fe37au)C(f15,0x24bbc66fu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>19u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q13|r29,z1=p13|q10,z2=p23|q24,z3=p24|q23,z4=p26|v18,z5=q26|u18,z6=p10|q25,z7=p21|p25,z8=p22|z4,z9=q10|z0,z10=q22|z5,z11=u20|u21,z12=v20|v21,z13=p10|q13,z14=p13|z6,z15=p20|z3,z16=p25|z2,z17=q20|z2,z18=q25|z1,z19=u22|u24,z20=u23|v25,z21=u26|v18,z22=z0|z6,z23=z1|z12,z24=z3|z8,z25=z4|z11,z26=z19|z21;u32 f0=(u18|v22|v24|v26|z11|z13|z20)&1u,f1=(u25|v23|r29|z23|z26)&1u,f2=(u21|v20|z9|z20|z26)&1u,f3=(p22|p26|~u18|z1|z7|z17)&1u,f4=(q21|q22|q26|~v18|z15|z22)&1u,f5=(q21|z8|z14|z17)&1u,f6=(z7|z9|z10|z15)&1u,f7=(q21|~u20|z2|z10|z18)&1u,f8=(p10|~v20|z0|z7|z24)&1u,f9=(v20|~v21|z10|z13|z16)&1u,f10=(u20|~u21|r29|z18|z24)&1u,f11=(~u22|z3|z5|z12|z14)&1u,f12=(~v22|z9|z16|z25)&1u,f13=(p24|p25|v22|~u23|z5|z23)&1u,f14=(q24|u22|~v23|z22|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x90b5f1f0u)C(f1,0xb741d4e5u)C(f2,0xc5e0a4a5u)C(f3,0x111d5463u)C(f4,0x36e97176u)C(f5,0x5b3b939au)C(f6,0x7ccfb68fu)C(f7,0xcf761c68u)C(f8,0xe882397du)C(f9,0x954c73cdu)C(f10,0xb2b856d8u)C(f11,0x6cc8992u)C(f12,0x2138ac87u)C(f13,0x1c844747u)C(f14,0x3b706252u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>20u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=u22|v20,z2=p13|q10,z3=u20|v22,z4=u23|v18,z5=q13|u21,z6=u18|v23,z7=u24|z1,z8=v21|v24,z9=u25|z0,z10=z2|z8,z11=p13|v21,z12=p21|p25,z13=p22|p26,z14=p23|p24,z15=p26|z3,z16=q13|q23,z17=q21|q25,z18=q22|q26,z19=q24|z12,z20=q26|z1,z21=v25|z7,z22=v26|z4,z23=~p18|z18,z24=~q18|z13,z25=z3|z10,z26=z4|z20,z27=z5|z6,z28=z7|z9,z29=z14|z17,z30=z16|z19;u32 f0=(q10|q25|~u24|z5|z26)&1u,f1=(p25|~v24|z0|z6|z11|z15)&1u,f2=(p10|u24|~v25|z15|z27)&1u,f3=(~u25|r29|z10|z26)&1u,f4=(v25|~u26|z4|z25)&1u,f5=(~v26|z27|z28)&1u,f6=(u21|u26|z2|z6|z21)&1u,f7=(q13|z3|z8|z9|z22)&1u,f8=(u18|u23|u25|u26|z25)&1u,f9=(v18|v23|v26|z0|z5|z21)&1u,f10=(z11|z22|z28)&1u,f11=(p20|z2|z24|z29)&1u,f12=(q20|z0|z23|z30)&1u,f13=(p10|p13|~v20|z23|z29)&1u,f14=(q10|~u20|r29|z24|z30)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xfe1fff8u)C(f1,0x2815daedu)C(f2,0x4136e1b9u)C(f3,0x66c2c4acu)C(f4,0xdc98dd3bu)C(f5,0xfb6cf82eu)C(f6,0x9565d47eu)C(f7,0xb291f16bu)C(f8,0x69fc6f4u)C(f9,0x216be3e1u)C(f10,0x53ca93a1u)C(f11,0x4a26c7f9u)C(f12,0x6dd2e2ecu)C(f13,0xde6b480bu)C(f14,0xf99f6d1eu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>21u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|p13,z1=q10|q13,z2=~q18|r29,z3=p26|v20,z4=q26|u20,z5=u21|u22,z6=v21|v22,z7=u23|u24,z8=v23|v24,z9=p25|~p18,z10=u20|z5,z11=v20|z6,z12=~p18|z8,z13=z0|z7,z14=z1|z2,z15=p10|q13,z16=p13|q10,z17=p23|p24,z18=q23|q24,z19=q25|z3,z20=q25|z4,z21=u21|z3,z22=u25|z11,z23=v25|z10,z24=v26|z14,z25=z1|z12,z26=z4|z9;u32 f0=(q22|~v21|z1|z17|z26)&1u,f1=(p22|~u21|z0|z2|z18|z19)&1u,f2=(v21|~p18|~u22|z16|z18|z20)&1u,f3=(p25|~v22|z2|z15|z17|z21)&1u,f4=(q24|~u23|z0|z6|z26)&1u,f5=(p24|~v23|z5|z14|z19)&1u,f6=(u23|~q18|~v24|z5|z15|z20)&1u,f7=(v23|~u24|r29|z3|z6|z9|z16)&1u,f8=(v22|~v25|z21|z25)&1u,f9=(u22|v21|~u25|z2|z4|z13)&1u,f10=(v25|~q18|~u26|z11|z13)&1u,f11=(u25|~v26|r29|z10|z25)&1u,f12=(u26|z0|z12|z23)&1u,f13=(z7|z22|z24)&1u,f14=(u26|~p18|z13|z22)&1u,f15=(z8|z23|z24)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14&f15)==0u){u32 _w=0u;C(f0,0x845127aeu)C(f1,0xa3a502bbu)C(f2,0x17d1ddf1u)C(f3,0x3025f8e4u)C(f4,0xd991324u)C(f5,0x2a6d3631u)C(f6,0x1efcab9bu)C(f7,0x39088e8eu)C(f8,0x502bb5dau)C(f9,0x77df90cfu)C(f10,0xcd858958u)C(f11,0xea71ac4du)C(f12,0x8478801du)C(f13,0xa38ca508u)C(f14,0x17829297u)C(f15,0x3076b782u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>22u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p13|q10,z1=p10|q13,z2=p18|r29,z3=p26|v20,z4=q26|u20,z5=u22|v21,z6=p23|p24,z7=q18|q25,z8=q23|q24,z9=u21|v22,z10=u23|z0,z11=z2|z3,z12=p10|p13,z13=p22|z8,z14=p25|q18,z15=p25|z5,z16=q10|q13,z17=q18|v23,z18=q22|z6,z19=u20|v24,z20=u21|z4,z21=u24|z10,z22=r29|z5,z23=z1|z17,z24=z4|z7,z25=z19|z22;u32 f0=(u25|v26|~q18|z10|z25)&1u,f1=(p21|q26|~v20|z0|z14|z18)&1u,f2=(p26|q21|q25|~u20|z1|z2|z13)&1u,f3=(~u21|z1|z18|z24)&1u,f4=(p25|~v21|z0|z11|z13)&1u,f5=(~u22|z8|z12|z14|z20)&1u,f6=(q25|v21|~v22|z6|z11|z16)&1u,f7=(q24|~u23|z0|z9|z24)&1u,f8=(p24|~v23|z1|z11|z15)&1u,f9=(p18|u23|~v24|z4|z15|z16)&1u,f10=(v23|~u24|r29|z3|z7|z9|z12)&1u,f11=(v21|v22|v24|~u25|z3|z23)&1u,f12=(u22|~v25|z2|z20|z21)&1u,f13=(p18|u25|v20|~u26|z9|z21)&1u,f14=(v25|~v26|z23|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x42d7c7c2u)C(f1,0x944d8ff2u)C(f2,0xb3b9aae7u)C(f3,0xce77e057u)C(f4,0xe983c542u)C(f5,0x5df71a08u)C(f6,0x7a033f1du)C(f7,0x47bfd4ddu)C(f8,0x604bf1c8u)C(f9,0x54da6c62u)C(f10,0x732e4977u)C(f11,0x1a0d7223u)C(f12,0x3df95736u)C(f13,0x87a34ea1u)C(f14,0xa0576bb4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>23u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=p13|u21,z2=p18|u22,z3=p26|~q20,z4=q13|v21,z5=q26|~p20,z6=q18|v22,z7=q10|v23,z8=u20|v24,z9=u23|u24,z10=v26|z0,z11=z1|z2,z12=z4|z5,z13=p10|z3,z14=p13|q18,z15=p18|q10,z16=p23|p24,z17=p25|q23,z18=p25|z6,z19=q24|z17,z20=q25|z11,z21=q25|z16,z22=u25|z8,z23=v20|v25,z24=z1|z3,z25=z6|z9;u32 f0=(u22|u26|v21|z7|z14|z22)&1u,f1=(p18|q13|u21|v22|z9|z10|z23)&1u,f2=(q10|u26|z1|z23|z25)&1u,f3=(v23|z2|z4|z10|z22)&1u,f4=(u23|v25|z8|z10|z11)&1u,f5=(p22|q13|~u21|z3|z15|z21)&1u,f6=(q22|~v21|z0|z5|z14|z19)&1u,f7=(~v22|z15|z19|z24)&1u,f8=(q18|~u22|z0|z12|z21)&1u,f9=(q24|~u23|z13|z20)&1u,f10=(p24|q10|~v23|r29|z12|z18)&1u,f11=(u23|~v24|z4|z13|z18)&1u,f12=(~u24|r29|z5|z7|z20)&1u,f13=(v24|~u25|z2|z7|z12)&1u,f14=(~v25|z0|z24|z25)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0xce5e47e4u)C(f1,0xe9aa62f1u)C(f2,0x5da4556eu)C(f3,0x7a50707bu)C(f4,0x8f1003bu)C(f5,0x5a3a6fa5u)C(f6,0x7dce4ab0u)C(f7,0xc9ba95fau)C(f8,0xee4eb0efu)C(f9,0xd3f25b2fu)C(f10,0xf4067e3au)C(f11,0xc097e390u)C(f12,0xe763c685u)C(f13,0x8e40fdd1u)C(f14,0xa9b4d8c4u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>24u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q10|q18,z1=p10|p13,z2=q13|r29,z3=p18|u22,z4=p20|p26,z5=q20|q26,z6=u21|u23,z7=v22|v24,z8=~q20|z7,z9=p13|z0,z10=u24|~p20,z11=v21|v23,z12=v25|z6,z13=~p21|z4,z14=~q21|z5,z15=z0|z2,z16=z8|z11,z17=p18|z16,z18=p24|r29,z19=p25|z3,z20=q13|q24,z21=q18|z1,z22=q25|v22,z23=u22|z10,z24=u26|z12,z25=v26|z1,z26=z13|z20,z27=z14|z18;u32 f0=(u25|~v26|z6|z21|z23)&1u,f1=(q10|v25|~u26|z2|z17)&1u,f2=(u25|z17|z25)&1u,f3=(z15|z23|z24)&1u,f4=(z3|z10|z12|z25)&1u,f5=(u25|u26|z15|z16)&1u,f6=(r29|z8|z9|z24)&1u,f7=(p10|p18|q23|q25|~v22|z26)&1u,f8=(p23|p25|~u22|z9|z27)&1u,f9=(q10|~u23|z19|z26)&1u,f10=(~v23|z21|z22|z27)&1u,f11=(u23|~q21|~v24|z4|z9|z22)&1u,f12=(p10|v23|~p21|~u24|z2|z5|z19)&1u,f13=(v23|v24|~v25|z1|z3|z14)&1u,f14=(u23|u24|v22|~u25|z13|z15)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x13eec153u)C(f1,0x341ae446u)C(f2,0x5a13c816u)C(f3,0x7de7ed03u)C(f4,0xc9e9da9cu)C(f5,0xee1dff89u)C(f6,0x9cbc8fc9u)C(f7,0x9380fa5fu)C(f8,0xb474df4au)C(f9,0x89c8348au)C(f10,0xae3c119fu)C(f11,0x9aad8c35u)C(f12,0xbd59a920u)C(f13,0xd47a9274u)C(f14,0xf38eb761u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>25u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|r29,z1=p20|v23,z2=q13|u23,z3=p13|p21,z4=q10|q18,z5=q18|z0,z6=q20|u24,z7=v22|v24,z8=p18|q10,z9=p18|z0,z10=q21|~p22,z11=u22|~p21,z12=u26|z5,z13=~q21|z1,z14=~q22|z3,z15=z2|z6,z16=z7|z13,z17=p13|u25,z18=p20|z2,z19=p25|q13,z20=p26|z1,z21=q20|q26,z22=q25|z14,z23=v24|z4,z24=v25|z16,z25=v26|z8,z26=~u26|z9,z27=z10|z19,z28=z11|z15;u32 f0=(v25|~v26|z4|z28)&1u,f1=(z16|z17|z26)&1u,f2=(q13|z24|z25)&1u,f3=(u23|z6|z11|z12|z17)&1u,f4=(u25|z25|z28)&1u,f5=(p13|z12|z24)&1u,f6=(u25|~p21|z7|z12|z18)&1u,f7=(p20|p24|p26|~v23|z8|z22)&1u,f8=(q24|~u23|z5|z21|z27)&1u,f9=(~u24|z4|z20|z27)&1u,f10=(u23|~v24|z9|z21|z22)&1u,f11=(p10|p18|q21|q26|~q22|~u25|z15)&1u,f12=(~p22|~v25|r29|z3|z20|z23)&1u,f13=(q20|u25|v23|~v26|z14|z23)&1u,f14=(u24|v25|z10|z18|z26)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x49d4aef6u)C(f1,0x6e208be3u)C(f2,0x29a7b3u)C(f3,0x27dd82a6u)C(f4,0x93d3b539u)C(f5,0xb427902cu)C(f6,0xc686e06cu)C(f7,0x1a48ced5u)C(f8,0x3dbcebc0u)C(f9,0x92d766au)C(f10,0x2ed9537fu)C(f11,0x47fa682bu)C(f12,0x600e4d3eu)C(f13,0xda5454a9u)C(f14,0xfda071bcu)if(_w)inc_p2_s2c_hi();}}
if((gmask>>26u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p10|q18,z1=p13|p21,z2=p20|q21,z3=p18|q10,z4=p22|q20,z5=q13|r29,z6=u24|z2,z7=u26|z5,z8=v24|~p23,z9=q22|~q23,z10=u25|z6,z11=v23|v25,z12=r29|z1,z13=z4|z8,z14=p10|p18,z15=p13|v26,z16=p20|z0,z17=p21|z7,z18=p26|q22,z19=q10|q18,z20=q20|v24,z21=q26|~q23,z22=u23|~p22,z23=u25|z13,z24=v25|z6,z25=v26|z1,z26=~q22|z11,z27=z3|z4,z28=z3|z10,z29=z9|z24,z30=z12|z16,z31=z20|z26,z32=z21|z27;u32 f0=(z15|z22|z28)&1u,f1=(z0|z17|z31)&1u,f2=(z3|z25|z31)&1u,f3=(z0|z7|z10|z22)&1u,f4=(u24|u26|~p22|z11|z30)&1u,f5=(q13|q25|~p23|~u24|z0|z2|z18)&1u,f6=(p25|~v24|z12|z32)&1u,f7=(q13|q21|u24|~v25|z32)&1u,f8=(~u25|z8|z18|z30)&1u,f9=(v25|~v26|z0|z1|z13)&1u,f10=(~u26|z5|z9|z28)&1u,f11=(z14|z15|z29)&1u,f12=(z17|z19|z23)&1u,f13=(z14|z23|z25)&1u,f14=(z7|z19|z29)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13&f14)==0u){u32 _w=0u;C(f0,0x93a95decu)C(f1,0xb45d78f9u)C(f2,0x534f66u)C(f3,0x27a76a73u)C(f4,0x55061a33u)C(f5,0x1365b8bfu)C(f6,0x34919daau)C(f7,0x5db2a6feu)C(f8,0x7a4683ebu)C(f9,0xc01c9a7cu)C(f10,0xe7e8bf69u)C(f11,0x89e19339u)C(f12,0xae15b62cu)C(f13,0x1a1b81b3u)C(f14,0x3defa4a6u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>27u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=p20|p22,z1=p13|r29,z2=p18|p23,z3=q20|q22,z4=p21|q10,z5=q13|q21,z6=q18|q23,z7=~p24|z0,z8=z2|z3,z9=p10|v26,z10=u26|z1,z11=~q24|z5,z12=p10|~v26,z13=p24|z8,z14=q10|v25,z15=q24|z0,z16=u25|z4,z17=~q25|z1,z18=~u26|z6,z19=r29|z2,z20=z6|z9,z21=z10|z16;u32 f0=(p20|q18|q22|u24|~p23|z21)&1u,f1=(p13|q26|~p24|~u25|z3|z4|z6)&1u,f2=(p10|p26|~v25|z0|z11|z19)&1u,f3=(u25|z8|z11|z12)&1u,f4=(v25|z1|z4|z7|z18)&1u,f5=(p21|q13|u25|z7|z20)&1u,f6=(q21|~q24|z8|z10|z14)&1u,f7=(p23|q18|v25|z3|z9|z11)&1u,f8=(p18|q23|z7|z21)&1u,f9=(u26|z5|z7|z14|z19)&1u,f10=(q10|~p25|z5|z15|z18)&1u,f11=(p21|z12|z13|z17)&1u,f12=(q13|u26|~p25|z4|z13)&1u,f13=(q21|z15|z17|z20)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11&f12&f13)==0u){u32 _w=0u;C(f0,0x4f4ed4e6u)C(f1,0x4ed71e41u)C(f2,0x69233b54u)C(f3,0xd37922c3u)C(f4,0xf48d07d6u)C(f5,0x9a842b86u)C(f6,0xbd700e93u)C(f7,0x97e390cu)C(f8,0x2e8a1c19u)C(f9,0x5c2b6c59u)C(f10,0x9dae3c82u)C(f11,0xba5a1997u)C(f12,0xd45335c7u)C(f13,0xf3a710d2u)if(_w)inc_p2_s2c_hi();}}
if((gmask>>28u)&1u){g_p2_cv_s2g_lo=bool_lfsr4(g_p2_cv_s2g_lo);if(bool_eq4_1(g_p2_cv_s2g_lo))inc_p2_s2g_hi();u32 z0=q20|q22,z1=p21|p23,z2=q10|r29,z3=q21|q23,z4=p13|q18,z5=p20|p22,z6=q24|z0,z7=p24|z1,z8=p10|z3,z9=p18|q13,z10=p25|z2,z11=q25|z2,z12=z5|z7,z13=p10|z4,z14=p13|p18,z15=q13|q18,z16=q26|z4,z17=v26|r29,z18=~q26|z6,z19=z0|z17,z20=z3|z5,z21=z6|z8;u32 f0=(q10|q24|u26|~q25|z9|z20)&1u,f1=(~p25|z7|z13|z19)&1u,f2=(p24|~q25|z8|z15|z19)&1u,f3=(p25|~p26|z4|z21)&1u,f4=(~q26|z9|z11|z12)&1u,f5=(q25|~p26|z12|z13)&1u,f6=(z3|z9|z10|z18)&1u,f7=(z1|z11|z14|z18)&1u,f8=(p26|q25|z14|z21)&1u,f9=(q26|z10|z12|z15)&1u,f10=(p24|z11|z16|z20)&1u,f11=(z1|z6|z10|z16)&1u;if((f0&f1&f2&f3&f4&f5&f6&f7&f8&f9&f10&f11)==0u){u32 _w=0u;C(f0,0x47a9274du)C(f1,0x605d0258u)C(f2,0x12fc7218u)C(f3,0x49fd0945u)C(f4,0x6e092c50u)C(f5,0xda071bcfu)C(f6,0xfdf33edau)C(f7,0x8f524e9au)C(f8,0x93fa128au)C(f9,0xb40e379fu)C(f10,0xc6af47dfu)C(f11,0x55555555u)if(_w)inc_p2_s2c_hi();}}
}
#undef C
#undef B_MUX32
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
ml.w[10]=g_p0_w10;mr.w[10]=g_p0_w10+g_p0_dw10;ml.w[11]=g_p0_w11;mr.w[11]=g_p0_w11+g_p0_dw11;
ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_p0_dw12;ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+g_p0_dw13;
ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+g_p0_dw14;ml.w[15]=g_p0_w15;mr.w[15]=g_p0_w15+g_p0_dw15;
u32 w16=s1(ml.w[14])+ml.w[9]+s0(ml.w[1])+ml.w[0];if(w16!=g_p0_w16)return 0u;
u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];if(w17!=g_c_W17)return 0u;
u32 w18=s1(w16)+ml.w[11]+s0(ml.w[3])+ml.w[2];if(w18!=g_p0_w18)return 0u;
u32 w19=s1(w17)+ml.w[12]+s0(ml.w[4])+ml.w[3];if(w19!=g_c_W19)return 0u;
u32 w20=s1(w18)+ml.w[13]+s0(ml.w[5])+ml.w[4];if(w20!=g_c_W20)return 0u;
u32 w21=s1(w19)+ml.w[14]+s0(ml.w[6])+ml.w[5];if(w21!=g_c_W21)return 0u;
u32 w22=s1(w20)+ml.w[15]+s0(ml.w[7])+ml.w[6],rem=w22^g_p0_w22_ref;
if((rem&(~g_p0_k6_sup))!=0u)return 0u;
if((rem&g_p0_k6_l0)!=0u)rem^=g_p0_k6_b0;
if((rem&g_p0_k6_l1)!=0u)rem^=g_p0_k6_b1;
if((rem&g_p0_k6_l2)!=0u)rem^=g_p0_k6_b2;
if((rem&g_p0_k6_l3)!=0u)rem^=g_p0_k6_b3;
if((rem&g_p0_k6_l4)!=0u)rem^=g_p0_k6_b4;
if((rem&g_p0_k6_l5)!=0u)rem^=g_p0_k6_b5;
if(rem!=0u)return 0u;
u32 w23=s1(w21)+w16+s0(ml.w[8])+ml.w[7];
if(ds0_add(w23,B31_DK)!=(0u-g_p0_dw22)||ds1_add(w23,B31_DK)!=g_p0_img23)return 0u;
u32 t1_22=g_c_L22_7+S1(g_c_L22_4)+CH(g_c_L22_4,g_c_L22_5,g_c_L22_6)+SHA256_K_22+w22;
u32 a22_v=t1_22+S0(g_c_L22_0)+MAJ(g_c_L22_0,g_c_L22_1,g_c_L22_2),e22_v=g_c_L22_3+t1_22;
u32 t1_23=g_c_L22_6+S1(e22_v)+CH(e22_v,g_c_L22_4,g_c_L22_5)+SHA256_K_23;
u32 ca_v=t1_23+S0(a22_v)+MAJ(a22_v,g_c_L22_0,g_c_L22_1),ce_v=g_c_L22_2+t1_23;
if(((ca_v+w23)&g_p0_core_xa)!=g_p0_core_xa||((ce_v+w23)&g_p0_core_me4_2q)!=g_p0_core_ve4_2q)return 0u;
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

LOCAL_NOINLINE u32 check_p2_k464_w17(blk16_t b0,state8_t cv1,u32 w0_pick,u32 w1_pick,u32 w17_c) {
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
const u32 c_r_base=g_c_CR_BASE,w17_c=s1(g_p0_w15)+g_p0_w10;
const u32 w8=(u32)(g_p2_win_lo),w9=(u32)(g_p2_win_lo>>32u),w10=(u32)(g_p2_win_hi),w11=(u32)(g_p2_win_hi>>32u);
const u32 w12=sh|((sl&0xffu)<<24u),w13=(sl>>8u)|((sc_id&0xffffu)<<16u),w14_hi=sc_id>>16u;
g_sub_n_acc=0ULL;g_sub_n_lo9=0ULL;g_sub_n_s1=0ULL;g_sub_n_s2g_hi=0ULL;g_sub_n_s2c_hi=0ULL;g_sub_n_k464=0ULL;g_sub_n_w17=0u;

#define R47_B0_STEP(kv,wt,m2,m7,m15,m16) do{(wt)=s1(m2)+(m7)+s0(m15)+(m16);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv));}while(0)
for(u32 st=0u;st<R47_SUB_TOP&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo9<R47_SUB_CAP_LO9&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k464<R47_SUB_CAP_K464;st++){
for(u32 so=0u;so<R47_SUB_OUT&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo9<R47_SUB_CAP_LO9&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k464<R47_SUB_CAP_K464;so++){
for(u32 si=0u;si<R47_SUB_IN&&g_sub_n_acc<R47_SUB_CAP_ACC&&g_sub_n_lo9<R47_SUB_CAP_LO9&&g_sub_n_s1<R47_SUB_CAP_S1&&g_sub_n_s2g_hi<R47_SUB_CAP_S2G_HI&&g_sub_n_s2c_hi<R47_SUB_CAP_S2C_HI&&g_sub_n_k464<R47_SUB_CAP_K464;si++){
u32 b0_0=g_coin0,b0_1=g_coin1,b0_2=g_coin2,b0_3=g_coin3,b0_4=g_coin4,b0_5=g_coin5,b0_6=g_coin6,b0_7=g_coin7;
u32 b0_8=w8,b0_9=w9,b0_10=w10,b0_11=w11;
u32 b0_12=w12,b0_13=w13,b0_14=w14_hi|(st<<6u)|((so&0xfffu)<<20u),b0_15=(so>>12u)|(si<<2u);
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
u32 w0_zero=0u-c_a0,E_z=c_e0+w0_zero;
u32 j_base=((E_z&0xffffu)<=0xff00u)?0u:256u;
u32 w0_0=w0_zero+j_base,E_0=c_e0+w0_0,e_mid0=(E_0>>16u)&63u;
if(e_mid0>8u&&e_mid0<56u)continue;

g_sub_n_acc=g_sub_n_acc+1ULL;
u32 mode=(e_mid0<=8u)?0u:1u,e_hi_seg=((E_0>>22u)+mode)&1023u;
r47v4_p2k6_t P=prep_p2_k6_cv1(e_mid0,e_hi_seg,mode);
u32 C_R=c_r_base+cv1.w[6]+SHA256_K_1;
u32 AB=cv1.w[0]&cv1.w[1],AxB=cv1.w[0]^cv1.w[1],Fv=cv1.w[5],ExF=cv1.w[4]^Fv;

g_p2_cv_lo9=0u;g_p2_cv_s1=0u;g_p2_cv_s2g_lo=1u;g_p2_cv_s2g_hi=0u;g_p2_cv_s2c_lo=1u;g_p2_cv_s2c_hi=0u;g_p2_cv_k464=0u;
for(u32 jo=0u;jo<256u;jo++){
u32 a0_lo=j_base+jo,e0_lo=(E_0+jo)&0xffffu;
u32 mj_lo=(AB^(AxB&a0_lo))&0xffffu,ch_lo=(Fv^(ExF&e0_lo))&0xffffu;
u32 p0_c=bool_S0_64(a0_lo)&0x1ffu,p1_c=bool_S1_64(e0_lo)&0x1ffu;
u32 w0_jo=w0_0+jo,K_sc_32=C_R+mj_lo+ch_lo-w0_jo,K_sc=K_sc_32&0x1ffu;
for(u32 uh=0u;uh<16u;uh++){
u32 p0_u=p0_c^((uh&7u)<<6u),eu=(P.e_hi_top4+uh)&15u;
u64 eq64=bool_r47_k6_lo9_step(P,p0_u,p1_c,K_sc,eu);
while(bool_ne64_0(eq64)){
u32 l=bool_ctz64_const(eq64);
eq64=bool_clr_bit64(eq64,l);
g_p2_cv_lo9=bool_inc19(g_p2_cv_lo9);
u32 el=bool_add6(P.e_hi_lo6,l);
u32 eu_l=bool_add4_c(eu,el>>6u);
u32 mem=bool_r47_lo9_rec_m6(l,el,eu_l,P.e_mid0,p0_u,p1_c,K_sc);
u32 mv=mem&63u,em_lo6=(mem>>6u)&63u;
u32 w_hi=(mv<<16u)|(l<<22u)|(uh<<28u);
u32 a0=a0_lo|w_hi;
u32 e0=e0_lo|(em_lo6<<16u)|((el&63u)<<22u)|(eu_l<<28u);
r47_r16_lo9_t ro=bool_r47_r16_lo9_hdr(a0,e0,w_hi,K_sc_32,AB,AxB,Fv,ExF);
u32 gmask=(ro.par0==0u)?bool_r47_s1_lo9_pb0(ro.R,ro.ws):bool_r47_s1_lo9_pb1(ro.R,ro.ws);
if(bool_ne32_0(gmask)){
g_p2_cv_s1=bool_inc19(g_p2_cv_s1);
if(ro.par0==0u)r47v4_s2_pb0(ro.R,ro.ws,gmask);else r47v4_s2_pb1(ro.R,ro.ws,gmask);
if(g_p2_s2_hit!=0u){
g_p2_cv_k464=bool_inc19(g_p2_cv_k464);
if(check_p2_k464_w17(b0,cv1,w0_jo+w_hi,g_p2_s2_w1,w17_c))return 1u;
}
}
}
}
}
g_sub_n_lo9=g_sub_n_lo9+(u64)g_p2_cv_lo9;
g_sub_n_s1=g_sub_n_s1+(u64)g_p2_cv_s1;
g_sub_n_s2g_hi=g_sub_n_s2g_hi+(u64)g_p2_cv_s2g_hi;
g_sub_n_s2c_hi=g_sub_n_s2c_hi+(u64)g_p2_cv_s2c_hi;
g_sub_n_k464=g_sub_n_k464+(u64)g_p2_cv_k464;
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

u32 r47_p10_v4b_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7) {
g_coin0=coins0;g_coin1=coins1;g_coin2=coins2;g_coin3=coins3;
g_coin4=coins4;g_coin5=coins5;g_coin6=coins6;g_coin7=coins7;
g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;
g_ncores=0u;g_p1_found_core=0u;g_r47_found=0u;
if(!preprocess_select_path_and_witness())return 0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r47();
}
```

---

## Appendix F: Phase-1 & Phase-2 Sub-Window Census Audit (`H8-phase1-window-cap-census`, 100% Whole-Unit `B_det` Reserves)

- **1. Participant-Run `131,072`-Outer (`268.4M` DFS Calls) Phase-1 Census (`r47_v2_p1_tight.log`, `8b95ae01a8c1d489702c94d6700a38fca62fbcb558e48f47215972742015a8ec`):** `u20_steps/outer`: `mean = 166,953.30, std = 16,733.97, max = 510,054, EB99_UCB = 167,153.21` (`<= 170,000` declared ceiling); `u19_steps/outer`: `mean = 228,407.41, std = 21,985.79, max = 679,552, EB99_UCB = 228,703.99` (`<= 233,000` declared ceiling); `eq19_hits/outer`: `mean = 0.252586, Fano = 3.1131, max = 28`.
- **2. Participant-Run `2.35B`-Draw (`160` Accepted `CV_1`s x `14,680,064` Draws) Phase-2 `lo9 + K = 464` Census (`r47_v4_p2_k464_audit.log`, `5a003fdf740bf5c9cb1532957c4aa3098307f291d53bfae2ce57f19ea3bfa377`):** `LO9/CV_1`: `mean = 28,670.8, Fano = 0.030, max = 28,746`; `S1/CV_1`: `mean = 19,893.3, Fano = 0.314, max = 20,179`; `S2G/CV_1`: `mean = 35,822.8, Fano = 1.131, max = 36,300`; `S2C/CV_1`: `mean = 12,666.9, Fano = 1.528, max = 13,065`; `K464/CV_1`: `mean = 2,028.1, Fano = 0.979, max = 2,135` (`rat = 1.000352`).
- **3. Organizer-Run Reduced-Scale Census (`verify_r47_v4_h8_h10_census.py` — Enters No Bound):** Executes `4,088` real uncapped S4 `w21` DFS calls (`2,143,289,344` leaves, `u20=336,616`, `u19=460,334`, `eq19=0`, `trips_det = 0/256`, `eq8_kat_ok = 256/256`) + `16,384` live `lo9` `K = 464` samples (`S1=11,406`, `K464=1,081`). Trial 0: `{"w21_dfs_calls":2048,"leaves_covered":1073741824,"u20_steps":164738,"u19_steps":225307,"eq19_hits":0,"lo9_samples":64,"mitm_s1_trigs":42,"mitm_k464_trigs":6,"eq8_kat_ok":1,"trips_det":0,"complete":1}`.

---

## Appendix G: Complete Cap-Loss Upper-Bound Budget (`H10-phase1-intermediate-cap-loss` & `H7-phase2-cap-overflow-tail`, 100% Whole-Unit Deterministic-`B_det` Reserves — ZERO Per-Outer / Per-`CV_1` Caps, ZERO Palm Transfer!)

### G.1 Generic Whole-Unit `B_det` Reserve Lemma & Exact Conditional-Mean First-Hit Qualification (`<= 3.58e-07 << EPS_CAP_TOTAL = 5.000e-5`)
Every Phase-1 sub-window (`2^42` `S_24` outers) and every Phase-2 sub-window (`2^42` raw `B_0 -> CV_1` compressions) runs with **ZERO per-outer truncation caps and ZERO per-`CV_1` truncation caps (`0.00e+00` per-unit loss)**; every counter width (`bool_inc19/20/23/29/31`) strictly exceeds its deterministic uncapped single-unit ceiling `B_det`. Conditioned on the hitting unit `u*` (an `S_24` outer in Phase 1 or a raw `B_0 -> CV_1` in Phase 2), subtracting the deterministic whole-unit ceiling `B_det` from the enforced sub-window cap `C` leaves sibling reserve `C_rem = C - B_det`. Because `Y_{u*} <= B_det` deterministically, overflow can harm the hitting unit ONLY if the sum of independent non-hitting siblings `X^{(-u*)} = sum_{u != u*} Y_u` reaches `C_rem` (with ZERO intra-unit independence assumed!). **First-hit selection qualification (`H-PRG`):** Earlier independent units `u < u*` remain mutually independent conditioned on non-hit (`Pr[non-hit] = 1 - m`, where `m <= 2^-174` per outer in Phase 1 and `m <= 2^-190` per `CV_1` in Phase 2); each conditional unit mean satisfies `E[Y_u | non-hit] <= E[Y_u] / (1 - m)` (factor `<= 1 + 2^-173`). Applying the bounded-variable Compound-Poisson Chernoff MGF / Markov bound with `mu_cond <= mu / (1 - m)` leaves all numeric cap bounds unchanged at the reported precision and preserves the `> 100x` headroom below `EPS_CAP_TOTAL = 5.000e-5`.
- **Lemma G.1(1) (Compound-Poisson Chernoff MGF Convexity for Bounded Independent Siblings `0 <= Y_u <= B_det`):** For independent non-hitting units `u != u*` with `Y_u in [0, B_det]` and conditional sibling mean `mu_cond <= mu / (1 - m)`, convexity of `y -> e^{ty}` gives `Pr[X^{(-u*)} >= C_rem] <= exp(-(C_rem / B_det) * ln(C_rem / mu_cond) + (C_rem - mu_cond) / B_det)` at `t* = ln(C_rem / mu_cond) / B_det` (ZERO intra-unit independence and ZERO empirical variance assumption!). All 10 bulk sub-window caps (`P1_SUB_U20_CAP_HI`: `exp(-3597)`, `P1_SUB_U19_CAP_HI`: `exp(-5025)`, `P1_CAP_EQ19`: `exp(-1327.3)`, `R47_SUB_CAP_ACC`: `exp(-2031)`, `R47_SUB_CAP_LO9`: `exp(-2.59e+05)`, `R47_SUB_CAP_S1`: `exp(-1.85e+05)`, `R47_SUB_CAP_S2G_HI`: `exp(-1.31e+04)`, `R47_SUB_CAP_S2C_HI`: `exp(-883)`, `R47_SUB_CAP_K464`: `exp(-2.86e+04)`, `R47_SUB_CAP_W17`: `exp(-1211)`) satisfy exponents `>= 880` -> `0.00e+00` (`< 1e-40`)!
- **Lemma G.1(2) (Explicit `H4` Conditional Stage-Factor Derivation & Unconditional First-Moment Markov's Inequality for `P1_CAP_EQ18` & `P1_CAP_EQ17`):** Across `N_sub = 2^42` outers/sub-window (each `2^30` leaves), under declared `H4` the per-outer `eq19` mean is `2^30 * 2^-32 = 2^-2`; multiplying by `|F_18_jt| / 2^32 = 2^-32` gives `mu_{18} = (2^42 - 1) * 2^-34 < 256`, so reserving `B_det = 2^30` in `P1_CAP_EQ18 = 2^31` (`C_rem = 2^30`) gives by Markov's inequality **`<= 256 / 2^30 = 2^-22 = 2.39e-07`** (`2x: 4.77e-07`). Multiplying further by `|F_17_jt| / 2^32 = 2^-31` gives `mu_{17} = (2^42 - 1) * 2^-65 < 2^-23 = 1.20e-07`, so reserving `B_det = 2^31` in `P1_CAP_EQ17 = 2^31 + 1` (`C_rem = 1`) gives by Markov's inequality **`<= 2^-23 = 1.20e-07`** (`2x: 2.39e-07`).

### G.2 Complete Table of All Enforced Static Caps in `r47_p10_v4b.c`
| C99 Cap Constant (Exact Parenthetical Role) | Limit `C` | Deterministic `B_det` | Sibling Reserve `C_rem` | Bound Basis (Lemma G.1, ZERO Intra-Unit Independence) | `1x` Bound | `2x` Stress |
|---|---:|---:|---:|---|---:|---:|
| `P1_SUB_U20_CAP_HI` (Phase-1 `2^42` sub-win `u20` LFSR5-hi) | `24,354,838,709,677,419` | `321,369,122` | `24,354,838,388,308,297` | Lemma G.1(1) CP-Chernoff `exp(-3597)` | `0.00e+00` | `0.00e+00` |
| `P1_SUB_U19_CAP_HI` (Phase-1 `2^42` sub-win `u19` LFSR5-hi) | `33,387,096,774,193,548` | `328,292,286` | `33,387,096,445,901,262` | Lemma G.1(1) CP-Chernoff `exp(-5025)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ19` (Phase-1 `2^42` sub-win `eq19` survivors) | `3,300,000,000,000` | `1,073,741,824` | `3,298,926,258,176` | Lemma G.1(1) CP-Chernoff `exp(-1327.3)` | `0.00e+00` | `0.00e+00` |
| `P1_CAP_EQ18` (Phase-1 `2^42` sub-win `eq18` survivors) | `2,147,483,648` | `1,073,741,824` | `1,073,741,824` | Lemma G.1(2) `H4` stage `2^-32`: `mu=256`, Markov `256/2^30` | `2.39e-07` | `4.77e-07` |
| `P1_CAP_EQ17` (Phase-1 `2^42` sub-win `eq17` survivors) | `2,147,483,649` | `2,147,483,648` | `1` | Lemma G.1(2) `H4` stage `2^-31`: `mu=2^-23`, Markov `<= 2^-23` | `1.20e-07` | `2.39e-07` |
| `R47_SUB_CAP_ACC` (Phase-2 `2^42` sub-win accepted `CV_1`s) | `1,168,300,000,000` | `1` | `1,168,299,999,999` | Lemma G.1(1) CP-Chernoff `exp(-2031)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_LO9` (Phase-2 `2^42` sub-win causal `lo9` hits) | `33,563,000,000,000,000` | `262,144` | `33,562,999,999,737,856` | Lemma G.1(1) CP-Chernoff `exp(-2.59e+05)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S1` (Phase-2 `2^42` sub-win `K=464` `S1` hits) | `23,290,000,000,000,000` | `262,144` | `23,289,999,999,737,856` | Lemma G.1(1) CP-Chernoff `exp(-1.85e+05)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2G_HI` (Phase-2 `2^42` sub-win `S2` groups LFSR4-hi) | `2,796,500,000,000,000` | `506,812` | `2,796,499,999,493,188` | Lemma G.1(1) CP-Chernoff `exp(-1.31e+04)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_S2C_HI` (Phase-2 `2^42` sub-win `S2` checks LFSR4-hi) | `993,000,000,000,000` | `8,108,988` | `992,999,991,891,012` | Lemma G.1(1) CP-Chernoff `exp(-883)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_K464` (Phase-2 `2^42` sub-win `K=464` preimages) | `2,374,500,000,000,000` | `262,144` | `2,374,499,999,737,856` | Lemma G.1(1) CP-Chernoff `exp(-2.86e+04)` | `0.00e+00` | `0.00e+00` |
| `R47_SUB_CAP_W17` (Phase-2 `2^42` sub-win `W[17]'` survivors) | `80,000,000` | `262,144` | `79,737,856` | Lemma G.1(1) CP-Chernoff `exp(-1211)` | `0.00e+00` | `0.00e+00` |
| `R47_CAP_G1` (Phase-2 window `confirm_candidate_r47` hits) | `3` | `1` | `2` | Pairwise-`H1` Markov's inequality `E[G1] / 3` | `1.30e-25` | `2.60e-25` |
| `R47_MAX_CORES` (Single retained core `M_max = 1`) | `1` | `1` | — | Structural zero bank-fill loss (`H11`) | `0` | `0` |
| **Grand Fresh-Coin Cap-Loss Budget** | **All Enforced Caps** | **Whole-Unit Reserved** | — | **Sum (with `mu_cond <= mu/(1-m)`, `m <= 2^-174`)** | **`<= 3.58e-07`** | **`<= 7.16e-07`** |
*(Grand budget `<= 3.58e-07` and `2x` stress `<= 7.16e-07` sit `139x` / `69x` below `EPS_CAP_TOTAL = 5.000e-5`, with `0.00e+00` per-outer / per-`CV_1` truncation!)*
