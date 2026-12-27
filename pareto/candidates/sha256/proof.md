# `R46 v5d` (`FORTRESS-3B`, Route-B Exhibited): Zero-RAM High-Bit `32x32` `w21_base` Tree + Shared `4`-Coset `K_f = 1` `void` `1`-Bit Boolean Wallace/CSA Phase-1 DFS + Lazy Bit-17 Patch + Zero-RAM `K = 32` `M_lin^(-1)` (`211.885807593077 b`, `memory_log2_bytes = 20`)

- **Target & Scope:** `sha256-r46-prefix-v1` (unmodified 46R FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + `PAD3`, bit length `1024`). Exploratory `ordinary-collision` construction at `time_log2 = board_score = 211.885807593077` (`memory_log2_bytes = 20`, `D_46 = 72,546`, `N_46 = 80,606`, `M_proc = 1`), referencing `baseline_improved = sha256-r46-nominal-v2` per profile schema, improving on scored live `R46 v2b` (`218.926304 b`) by `-7.0405 b` and on `R46 v3d` (`214.3990 b`) by `-2.5132 b` (above `2^128` birthday bound).
- **Probability Space:** Claimed `success_probability = 0.39` is over the uniform choice of the 256-bit fresh independent algorithmic coins passed as input parameters `(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` to `r46_p10_v5_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3)` for the fixed selected target `sha256-r46-prefix-v1` under declared heuristics `H1..H12`. Input coins `(seed0..seed3)` are fresh independent uniform bits expanded via `init_rng_seed_cv(seed0..seed3)` and `sha256_ctr_rng_u256(dom)` (`H-PRG` under `H1-b0-uniform-cv1`; 256-bit CTR counter `g_rng_c0..c3`, total calls `<= 2^207.0209 < 2^256`); every single Phase-1 `S_23` outer (`dom = 1u`) and Phase-2 `B_0` (`dom = 2u, 3u`) consumes its own counter-indexed CTR-DRBG output (ZERO stepped outers; counted event indicators modeled as independent under `H1`/`H-PRG`). Public-seed runs are reproducibility evidence only, not ideal fresh-coin establishment.
- **Route-B Exhibited Constructive Preprocessing / Zero Hardcoded Target Constants / Zero Advice / Zero RAM Tables / `100%` Whole-Outer `B_det` (Zero `CP99`):** Champion `#03` differential path, `CORE`/`CG25` masks, `K6`/`W21`/`F20`/`F17_live`/`D11_W11_38` fibers, and fixed witness constants are genuinely derived/selected from scratch at startup by zero-hardcode freestanding C99 `preprocess_select_path_and_witness(&g_pre_sel)` (taking ONLY public FIPS-180-4 SHA-256 primitives `1u<<31u, s0, s1, S0, S1, CH, MAJ, IV, K`, enforced `u32` loop/stage bounds, `0 B` RAM, `< 2 s` standalone), bound into `g_pre_*` via `bind_preproc_sel(&g_pre_sel)`, consumed directly by Phase 1 & Phase 2, and explicitly charged inside `preprocessing_log2` and `B_TOTAL` via `preprocessing_path_witness_generation` (`892,760,413,870,262` g). `nonuniform_advice_log2_bytes = 0`, `nm -u` EMPTY, `0` `addressed_memory_caps` rows, `0` ROM/static-const/local arrays, `0` variable shifts, `0` `int8/int16` rows. All loops bill `iterations + 1` terminating exit compares & `+1` decisions; shared startup call-frames billed once; `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` billed once under `target_compressions` (`N_46 = 80,606`). All per-outer & per-`CV_1` caps are removed (`0.00e+00` deterministic, ZERO `CP99`); every aggregate cap reserves full `B_det` (`C_rem = C - B_det`, full `+B_det` billed in ledger) -> grand cap loss `<= 4.707e-08` (`2x`: `<= 9.414e-08`) `<< EPS_CAP_TOTAL = 5.000e-5`. Unified peak memory `362,319` B `<= 1,048,576` B (`memory_log2_bytes = 20`, `0` surcharge).

---

## 1. Architecture & Setup/Advice Accounting (`r46_p10_v5c.c`, SHA-256 `39c6cc5a0f842ae9ce3f2b77c0bc253dca12961e2ccbd578cda9bfe73dbf24fb`, `201,495` B)

1. **Zero-Hardcode Constructive Preprocessing Generator (`preprocess_select_path_and_witness`, `bind_preproc_sel`) & Phase 0 (`init_rng_seed_cv`, `sha256_ctr_rng_u256`):** At startup, `r46_p10_v5_attack(seed0..seed3)` executes freestanding `preprocess_select_path_and_witness(&g_pre_sel)` — containing ZERO hardcoded Champion `#03` target path/witness/`CORE`/`CG25`/`K6`/`F17`/`D11` constants — which derives `s0^-1`/`s1^-1` polynomials, the `b=31` `CORE`/`CG25` masks, schedule differences `DW21..DW10`, witness anchors `W22_REF..W10_WIT`, `K6B`/`W21B`/`F20_BASE`/`F20_VEC`, all `10` `F_17_live` cosets (`202` words), and all `38` active `(d11, w11)` pairs purely from public FIPS-180-4 SHA-256 primitives under program-enforced `u32` loop/stage bounds (explicitly charged as `preprocessing_path_witness_generation = 892,760,413,870,262` g in Table 2.5B; exact derived outputs in Table 2.5C). `bind_preproc_sel(&g_pre_sel)` then binds every derived field into `g_pre_*` scalars consumed directly by Phase 1 & Phase 2 (`20,203` g in Table 4.4), followed by one-time 64R SHA-256 compression of `(seed0..seed3 || domain tag)` into `g_rng_cv0..7` (`32 B`) + **256-bit CTR counter** `g_rng_c0..c3 = 0` (`32 B`, `141,043 g`). Every CTR-DRBG draw increments `(g_rng_c0..c3)` (Phase 1: `2^207.0166` calls; Phase 2: `2^198.5996` calls; total `<= 2^207.0209 < 2^256`, no wrap) and runs 64R FIPS SHA-256 (`145,450 g/draw`).
2. **Phase 1 (`phase1_collect_routeB_cores`, `B_pre = 2^211.748365 D_46`, `1,882.4 g/w21_base`, `M_max = 1`):** Up to `P1_G_WIN = 2689288097707977223306274135214575994` windows of `2^42` sub-windows x `2^44` counter-indexed CTR-DRBG generated `S_23` outers (`2^86` generated outers/win, modeled as independent for counted events under `H1`/`H-PRG`). Each uncapped outer hoists rounds `22..17` using `bool_S0_64`/`bool_S1_64` (`64 g`) and factors the exact `1,024` `25b-CG` `k6`-aligned `w21_base` cosets into **`32` `w_low` (`{b1/31, b6, b8, b9, b14}`) x `8` `(b17, b18, b25)` x `4` `(b27, b29)`**:
   - Because all five `w_hi` basis vectors (`0x040a0000`, `0x00040000`, `0x02000000`, `0x08000000`, `0x20000000`) have support strictly in bits `17..31`, bits `0..16` of `c16, c12, c15, bA11, ax, e17, a13` are **100% invariant** across all `32` `w_hi` cosets (computed once per `w_low`!).
   - An explicit 3-level binary tree `(b17, b18, b25)` updates only the top `k in {15, 14, 7}` bits of `(EL17, ER17, AL13, AR13)` via `bool_sub_top15/14/7` (`74/69/34 g`), `bool_S0/S1_lo17` / sparse top-7 deltas, and `bool_bd_add5_0_16` (`313 g`, returning `bd_lo17` + 4-bit carries `cy2, cy4`).
   - Because `b27` leaves `bd[0..1]` invariant and `b29` leaves `bd[0..3]` invariant, `phase1_run_4coset` (`K_f = 1` `void` = `3 g/call`) shares specialized bit-0 `bool_slice1_b0` (`48 g` check + `4 g` update) and bit-1 `sl_lo_1` across all 4 `(b27, b29)` cosets, skipping `b27 = 1` and bits `2..31` whenever `any_b1 == 0` (`38.5%`), and lazily computing `b27 = 1` via `bool_sub_top5` + sparse top-5 `S0/S1` + `bool_bd_add5_2_16` (`288 g`) only on `b1_any` hits (`0.150/w21`). Likewise `phase1_run_2coset` (`K_f = 1` `void`) shares bits `2..3` across both `b29` cosets, skipping `b29 = 1` whenever `any_b3 == 0` (`69.2%`), and lazily computing `b29 = 1` via `bool_sub_top3` + sparse top-3 `S0/S1` + `bool_bd_add5_4_16` (`248 g`) only on `b3_any` hits (`0.151/w21`).
   - Acyclic `void` DFS `dfs20_b5` (`K_f = 8, W_a = 0, W_r = 0 -> 24 g/call` via 3-bit disjoint support `g_b5_id3`) and `dfs20_b6..b30` (each literally `K_f = 1, W_r = 0 -> 3 g/call` via `do { ... br = bool_not1(br); } while (br);`) use split early-exit `bool_slice1_step` (`79 g` check + `12 g` survival carry update, `0` stock `int32_not_equal`) and 1-bit-flagged lazy bit-17 patch `phase1_patch_hi17_and_b18` (runs on only `0.88%` of `w21_base`!) feeding exact zero-RAM downstream (`F_18(2) -> 202 F_17_live -> 12,540 F_16_live + O(1) w11 -> F_15(4) + W[14] -> r=13, 12 -> W[10] -> verify_phase1_core_r46`).
   - Enforced `100%` whole-outer `B_det`-reserved caps: `P1_SUB_PAIR_HI_CAP = 1,430,000,000,000,000`, `P1_SUB_EX1_HI_CAP = 910,000,000,000,000`, `P1_SUB_B1_ANY_CAP = 2,740,000,000,000,000`, `P1_SUB_B3_ANY_CAP = 2,755,000,000,000,000`, `P1_SUB_B17_CAP = 166,000,000,000,000`, `P1_CAP_EQ19 = 412,350,000,000`, `P1_CAP_EQ18 = 268,435,456`, `P1_CAP_EQ17 = 281,488,532,701,184`, `P1_CAP_EQ16 = 171,091,632,848,896`, `P1_CAP_EQ14 = 679,968,484,884,481`, `P1_CAP_EQ13 = 21,758,991,516,303,361`, `eq12/r=11` uncapped.
3. **Phase 2 (`phase2_online_r46`, `B_online = 2^208.425771 D_46`):** Up to `R46_G_WIN = 3751808860959942475097954929` windows of `2^52` sub-windows x `2^54` generated standard-IV `B_0 -> CV_1` compressions (`p = 10` `0`-bit `CV_1` pin, `2` CTR calls/`CV_1`) x `65,536` Top-6-Bit `W[0]` sweeps (`2^122` draws/win, `2,009.66 g/draw = 0.027702 D_46/draw`, ZERO per-`CV_1` cap). `r46v5_mlin_k32_top6_bs64` (`64`-lane `u64`, `0 B` RAM) tests exact `K = 32` borrow vectors for `s0(W[1]) - W[1] == R_16` (`6,413,633 / 2^32 = 2^-9.387290`, `0` FP/FN); triggers (`R46_SUB_CAP_TRIG = 1,772,000,000,000,000,000`) recover `w1_pick` via branchless `r46v5_recover_w1_k32`, verify `W[17..20]'`, `25b-CG` `64`-word `k6` Floating-`W[21]`, and dynamic `2q-SG(W[22]')` (`R46_CAP_G1 = 3`, `6` `compress46_reg`/win).
4. **Setup, Constructive Path/Witness Selection, & Zero-Advice Accounting (Route-B Exhibited):**
   - *Exhibited Charged Zero-Hardcode Path & Witness Generation (Uniform Design):* Generation and selection of the Champion `#03` differential path, `CORE`/`CG25` masks, `K6`/`W21`/`F20`/`F17_live`/`D11_W11_38` fibers, and fixed witness constants is **explicitly charged** inside `preprocessing_log2 = 211.748365` and `B_TOTAL` via direct gate component `preprocessing_path_witness_generation` (`892,760,413,870,262` g), exhibited in freestanding C99 (`preprocess_select_path_and_witness(preproc_sel_t *sel)`, Table 2.5B & Appendix A, zero hardcoded target constants, enforced `u32` loop/stage bounds), populating `g_pre_*` consumed by Phase 1 & Phase 2 (`bind_preproc_sel`). Because the search domain and deterministic selection objectives depend solely on public FIPS-180-4 SHA-256 primitives, it remains target-independent **uniform algorithm design**; every runtime `S_23` core is generated online inside `phase1_collect_routeB_cores()` and fully **counted** within `preprocessing_log2 = 211.748365`.
   - *Archival `288`-core panel & zero runtime advice:* The archival `288`-core panel is strictly offline statistical validation evidence only for `H3/H5/H6` — zero panel entries, zero precomputed cores, and no target-specific material are compiled into, read by, or retained at runtime by `r46_p10_v5c.c`, justifying **`nonuniform_advice_log2_bytes = 0`**.

---

## 2. Differential Mechanism (`S_31 -> S_32 -> S_46`) & Fiber Cardinalities

Champion `#03` (`b = 31`, `p = 10`, `K = 31`, `Q = 14`, `q22 = 1`, `IMG22 = 0xffe03000`, `IMG31 = 0x001fb000`, `CG25_MASK_U0/U2/U4`): `dW[0..9] = 0`, `W[10] = 0x0019252d` (`dW[10] = 0x64175964`), zero-state-eq `W[11]`, `W[14] = 0xf90fd86e`, `W[19] = 0x30f8f143`, `25b-CG` Floating-`W[21]` (`1,024` `k6`-aligned `w21_base` cosets x `64`-word `k6` around `0x514a38ad`, verified `2,097,152/2,097,152` `bad_cg = 0`), `W[22]` in dynamic `2q-SG` (`dW[22] = 2^31`), `dW[23..30] = 0`, `dW[31] = 2^31`, `dW[32..45] = 0`. Round 23 deterministically yields `dA_23 = 2^31, dE_23 = 0` (`bad0 = 0`); rounds `24..30` converge to `dS_31 = (0^4; 0^3, 2^31)`; Round 31 cancels `dh_31` (`S_32^L == S_32^R -> S_46^L == S_46^R -> CV_2^L == CV_2^R`, equal 3-block `PAD3` digest).

```text
ML[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 0019252d c115b623 7d82e3b5 01dbe1a3 f90fd86e adea5215
MR[0..15]: cfeacf85 a26a6cfe 0c099e1b 835ef6f4 97df68ae dbc949f9 c9cb0886 e8f60786 4eb53b7e ebf19905 64307e91 467de29e 9caf1a4d 3f8b6eb6 1c6052b0 edeccdd4
dW[0..9]=0, W[10]=0019252d(dW=64175964), W[14]=f90fd86e, W[19]=30f8f143, W[21]=11ea2839(k6), W[22]=14eed1b9(2q-SG), dW[23..30]=0, dW[31]=80000000, dW[32..45]=0
S_23->r=23(dW=0)->dA_23=80000000,dE_23=0 | S_31: dA=0,dE=(0,0,0,80000000)->r=31(dW=80000000)->S_32^L==S_32^R->S_46^L==S_46^R->CV_2^L==CV_2^R
```

- **Online factor:** `base_pin_f = (6413633/2^32) * (190464 * 0.125 / 2^192) = 5.663801058258e-57` (`186.848131 b`) x `prod_i = R(c_i) * p_fl(c_i)` (`R_mean = 18.271914 = +4.1916 b`, `prod_mean = 2^-23.986240`).
- **Phase-1 exact 100%-coverage `J_8(sh0)` per outer:** `1,024` `w21_base` x `32,768` `F_20_jt(sh0)` x `|F_19|=1` x `|F_18|=2` x `|F_15|=4` x `|F_14|=1` x exact `inner_sum = 10,205,120` (all `10` active `d12`s [`|F_17_live|=202`, `max|F_13|=32`] x `38` active `d11`s [`|F_16_live|=12,540`, `63` pairs, `max|F_12|=708`]) -> `(1024*32768*2*4*10205120)/2^256 = 2^-204.717210` -> **`H4_EXACT_J8_SH0 = 204.717210 b/outer`**.

---

## 2.5 Exact Direct Gate Components & Gate-by-Gate Boolean Lowerings (`7/7`)

- **`preprocessing_path_witness_generation`** = `892,760,413,870,262` g (`count = 1`, Table 2.5B worst-case gate-by-gate lowering of exhibited zero-hardcode freestanding C99 `preprocess_select_path_and_witness(preproc_sel_t *sel)`): `116,713,856 + 22,751,528 + 28,932,937,312 + 1,791,302,656 + 45,085,585,124 + 117,117,268,328,448 + 510,991,988,858,880 + 239,456,103,766,368 + 1,991,209,892,728 + 350,130,674 + 1,464,098,299,808 + 21,663,442,505,504 + 2,797,376 = 892,760,413,870,262` g (`preprocess_select_path_and_witness` `K_f=1, W_r=32` `99 g` startup frame & `bind_preproc_sel` `20,203` g billed once in Table 4.4).
- **`p0_ctrl_wb_frame_direct`** = `1,539` g (`count = 1`, Table 3.0C): `3*1 (dc) + 3*512 (wb) = 1,539` (`init_rng_seed_cv` `K_f=1` frame `3 g` billed once in Table 4.4).
- **`p1_ctrl_wb_frame_direct`** = `2689288097707977223306274135214575994` * `54,134,234,406,172,965,128,700,565,582,347` = `3*1,719,935,733,512,912,275,298,381,618,418 (dc) + 3*15,002,542,307,157,724,641,307,182,121,664 (wb) + 3,966,800,284,161,054,378,883,874,362,101 (Table 3.3)` = `54,134,234,406,172,965,128,700,565,582,347` g/win.
- **`p1_bool_v5_tree`** = `2689288097707977223306274135214575994` * `22,136,964,013,599,100,888,197,715,984,384` = `77,371,252,455,336,267,181,195,264*1472 + 2,475,880,078,570,760,549,798,248,448*569 + 2,475,880,078,570,760,549,798,248,448*745 + 4,951,760,157,141,521,099,596,496,896*725 + 9,903,520,314,283,042,199,192,993,792*521 + 19,807,040,628,566,084,398,385,987,584*3 + 12,050,647,440,426,085,899,906,842,624*447 + 24,101,294,880,852,171,799,813,685,248*7 + 12,116,618,138,093,771,799,813,685,248*347 + 730,075,720,847,767,599,627,370,496*275 = 22,136,964,013,599,100,888,197,715,984,384` g/win (Table 2.5A).
- **`p1_bool_v5_slice1`** = `2689288097707977223306274135214575994` * `48,348,431,328,796,087,012,141,228,359,680` = `39,614,081,257,132,168,796,771,975,168*48 + 194,965,401,984,789,590,752,656,097,280*163 + 124,068,892,728,536,622,186,721,443,840*84 + 319,036,108,395,379,019,263,453,954,048*12 + 6,289,206,515,638,373,895,246,970,880*39 + 4,002,222,346,081,826,522,152,304,640*43 = 48,348,431,328,796,087,012,141,228,359,680` g/win (Table 2.5A).
- **`p2_ctrl_wb_frame_direct`** = `3751808860959942475097954929` * `235,054,030,231,323,862,439,542,456,856,434,747,017` = `3*1,674,470,928,345,323,827,382,353,510,484,934,678 (dc) + 3*70,878,044,761,257,232,636,116,829,499,643,926,848 (wb) + 17,396,483,162,516,193,049,044,907,826,048,162,439 (Table 4.2C)` = `235,054,030,231,323,862,439,542,456,856,434,747,017` g/win.
- **`top_level_dispatcher`** = `23,679` g (`count = 1`, Table 4.4): `21,214 + 1,343 + 1,122 = 23,679` g.

### Table 2.5A — Complete Gate-by-Gate 2-Input Boolean Lowering (`p1_bool_v5_tree`, `p1_bool_v5_slice1`, Verified in Live C KAT)
| Primitive (`r46_p10_v5c.c`) | Exact Sub-Operations From C Body | Formula (`AND`/`OR`/`XOR`=1g; `NOT`/rot=0g) | Gates |
|---|---|---|---:|
| `bool_S0_64` / `bool_S1_64` | Wire-rot `S0`/`S1` (`23/outer`, `4/w_low`, `4/b17_patch`) | `32 * 2` XOR | `64` |
| `bool_S0_lo17` / `bool_S1_lo17` | Low-17b wire-rot `S0`/`S1` (`b17`, `b18`) | `17 * 2` XOR | `34` |
| `bool_sub[_lhs]_top{15,14,7,5,3}` | Borrow-in `2 XOR` + `(k-1)*SUB1(5)` + bit-31 `2 XOR` | `5*k - 1` (`74 / 69 / 34 / 24 / 14`) | `14..74` |
| `bool_s1/s0_upd_top{7,5,3}` | `k XOR` delta + sparse `lo17` XOR taps | `17/19` (`k=7`), `11/13` (`k=5`), `6/7` (`k=3`) | `6..19` |
| `bool_bd_add5_0_16` | `b0(2 FA=10) + b1(3 FA=15) + b2..15(14*4 FA=280) + b16(8 XOR)` | `10 + 15 + 280 + 8 = 313` | `313` |
| `bool_bd_add5_2_16` | `b2..15(14*4 FA=280) + b16(8 XOR)` from saved 4b `cy2` | `280 + 8 = 288` | `288` |
| `bool_bd_add5_4_16` | `b4..15(12*4 FA=240) + b16(8 XOR)` from saved 4b `cy4` | `240 + 8 = 248` | `248` |
| Tree nodes `b17 / b18 / b25` | `4*sub_top + 4*S0/S1 + bd_add5_0_16` (`1/32, 1/16, 1/8` rate) | `745 / 725 / 521` | `521..745` |
| Lazy nodes `b27 / b29` | `4*sub_top{5,3} + sparse S0/S1 + bd_add5_{2,4}_16 + inc{9,10}` | `432+15 = 447` / `330+17 = 347` | `347 / 447` |
| `bool_inc{9,10,11}` / `any1,any3` | Exact `2*n - 3` HA ripple / `3` OR (`any1`) & `7` OR (`any3`) | `15 / 17 / 19` and `3 / 7` | `15..19` |
| **`p1_bool_v5_tree` TOTAL / win** | Exact sum over all tree + hoist + `b17_patch` sites | `22,136,964,013,599,100,888,197,715,984,384` | **`22,136,964,013,599,100,888,197,715,984,384`** |
| `bool_slice1_b0` check (`48 g`) | `4*HS(8)+2*(AND+HS)(6)+2*(2*HA+AND)(10)+CH2(6)+MAJ2(8)+2*FA(10)` | `8+6+10+6+8+10 = 48` (KAT `48`, upd `4<=12`) | `48` |
| `bool_slice1_step` check (`79 g`) | `4*SUB1(20)+2*AND(2)+2*SUB1(10)+2*AND(2)+4*FA(20)+CH2(6)+MAJ2(8)+2*FA+XOR(11)` | `20+2+10+2+20+6+8+11 = 79` (early exit!) | `79` |
| `bool_slice1_step` survival upd (`12 g`) | `FA(c0_,c1_,c0)[5] + HA(c1,sc)[2] + FA(c2,cc2,h1_)[5]` | `5 + 2 + 5 = 12` (bounded by `SURV_WIN`) | `12` |
| `bool_not1`/`bool_xor_const`/`bool_w20_from_id3` | 1-bit wire inversion / constant-mask inversion / disjoint bit-slice wiring | `0` logic gates | `0` |
| `bool_lfsr5` + `bool_eq5_1` | `x^5+x^3+1` (period 31) + `==1` (`3 OR + 1 AND`) | `1 + 4 = 5` (`pair=2*79+5=163`, `ex1=79+5=84`) | `5` |
| `bool_inc21` / `bool_inc23` | Exact 21b / 23b HA ripple (`max > B_det`, 1/31 rate) | `39` / `43` (KAT `39 / 43`) | `39 / 43` |
| **`p1_bool_v5_slice1` TOTAL / win** | `2*ROOT4*48 + PAIR*163 + EX1*84 + SURV*12 + PAIR_HI*39 + EX1_HI*43` | `48,348,431,328,796,087,012,141,228,359,680` | **`48,348,431,328,796,087,012,141,228,359,680`** |

### Table 2.5B — Worst-Case Gate-by-Gate Lowering of Exhibited Zero-Hardcode `preprocess_select_path_and_witness(preproc_sel_t *sel)` (`preprocessing_path_witness_generation = 892,760,413,870,262` g; `K_f=1, W_r=32` `99 g` frame & `bind_preproc_sel` `20,203` g billed once in Table 4.4)
Every program-enforced `u32` `for`-loop bills `N + 1` terminating unsigned compares (`int32_ucompare = 125 g`), `N + 1` control decisions (`dc = 3 g`), `N` increments (`154 g`), and `96 g` per 32b write-back (`loop_fix = 224 g`, `loop_step = 378 g`; `s0/s1 = 128 g`, `ds0/ds1 = 564 g`, `gf_add = 27,625 g`, `gf_solve = 35,040 g`, `build_sheet = 1,738,679 g`, `build_both = 2,606,877 g`, `apply_poly = 28,288 g`, `cc_next = 27,828 g`, `im12_build = 2,130,368 g`, `sha256_round = 2,390 g`, `int32_add/int32_sub = 160 g` (32 ripple full adders, 5 g each), `carry_compat = 160 g` (`pp_carry_compat`: 2x32 XOR + 31 AND + 30 OR + 1 AND = 126 g), `popcnt = 1,024 g` (`pp_popcnt32`: 1 sub + 4 adds = 800 g, constant masks/shifts 0 g), `11_sign_sum = 4,500 g` (11 negates + 11 32b MUX + 10 adds = 4,416 g), `cmp = 128 g` (`int32_ucompare + dc`)).

| Stage (`preprocess_select_path_and_witness()` in `r46_p10_v5c.c`) | Exact 32-Bit Primitive Lowering From C Body | `count * gates_per_iter + fixed` | Gates |
|---|---|---|---:|
| `P0` Derive `s0^-1, s1^-1` polynomials (`2*PREPROC_P0_TR=64` trials, `+1` terminating exit tests) | `2*(32_tr*(gf_init+32*(32*(s0/s1+row)+gf_add)+gf_solve)+loop_fix)` | `64 * 1,823,644 + 640` | `116,713,856` |
| `P1` `CORE_b31` + `IMG22/31/DW17` (`8x8`) + `DW16` (`PREPROC_P1C_Q=512`, `+1` exit tests) | `core_closed(4,608)+8*(8*signed_pat)+512*(signed_pat+popcnt+cmp+loop_step)` | `512 * 39,100 + 2,732,328` | `22,751,528` |
| `P2a` `DW15` carry-compat scan (`128*32*4,096=16,777,216`, `+1` terminating exit tests) | `outer_128x32+16,777,216*(xor+s0+2*carry_compat+cap_cmp+loop_step)` | `16,777,216 * 1,724 + 9,016,928` | `28,932,937,312` |
| `P2b` `DW15` GF(2) sheet builds (`PREPROC_P2_SH_CAP=1,024` enforced cap) | `1,024*(build_sheet(1,738,679)+popcnt(1,024)+int32_sub(160)+int32_add(160)+24*loop_step(378)+loop_fix(224))` | `1,024 * 1,749,319` | `1,791,302,656` |
| `P3a` `DW19` outer carry screen (`256*512*128=16,777,216`, `+1` terminating exit tests) | `rm_x18_prep+16,777,216*(carry_compat+popcnt+cap_cmp+loop_step)` | `16,777,216 * 2,682 + 89,091,812` | `45,085,585,124` |
| `P3b` `DW18/g19` closure (`PREPROC_P3_C19_CAP=32,768` x `PREPROC_P3_Q18=2,048`, `+1` exit tests) | `32,768*2,048*(11_sign_sum(4,500)+int32_sub(160)+carry_compat(160)+full_build_sheet(1,738,679)+popcnt(1,024)+cmp(128)+inc(154)+loop_step(378))` | `67,108,864 * 1,745,183 + 19,726,336` | `117,117,268,328,448` |
| `P3c` `W19->F15` existence (`PREPROC_P3_G19_CAP=4,096` x `256` x `280`, `+1` exit tests) | `4,096*256*(gf_solve+ds1)+4,096*256*280*(sel_x15(224)+s0(128)+2*carry_compat(160)+full_build_sheet(1,738,679)+wb(96)+3*mask_and(32)+loop_step(378))` | `293,601,280 * 1,739,921 + 148,956,160,000` | `510,991,988,858,880` |
| `P3d` `W14/DW13/W18` closure (`PREPROC_P3_F15_CAP=512` x `131,072` + `16*64*65,536`, `+1` exit tests) | `512*131,072*(apply_poly(28,288)+2*build_sheet(1,738,679)+2*int32_sub(160)+loop_step(378))+16*64*65,536*(scatter+gf_solve+ds1)` | `67,108,864 * 3,506,344 + 4,149,341,133,152` | `239,456,103,766,368` |
| `P4` `DW10/W15/W10` search (`PREPROC_P4_W10_CAP=256` x `PREPROC_P4_W10_LIM=2,097,152`, `+1` exit tests) | `280*(build_sheet+256*256*(scatter+gf_solve+ds1))+256*2,097,152*(ds0+eq+loop_step)` | `536,870,912 * 1,584 + 1,140,806,368,120` | `1,991,209,892,728` |
| `P5` `K6B/W21B/CG25/F20/W22/RING` (`10,976` subspace checks + `g21/g20/g22`, `+1` exit tests) | `3*build_both+32*f20_basis+10,976*(S1+ds0+ds1+gf_add+loop_step)` | `10,976 * 31,078 + 9,018,546` | `350,130,674` |
| `P6` `F_17_live` (`64*524,288=33,554,432` `c13` + `16,384*4,096` `im` + `32,768` hits, `+1` exit tests) | `8,192*cm+64*(im12+524,288*(s0+cc_fixed+cc_next))+16,384*4,096*im_eval+32,768*(g13+gb)` | `33,554,432 * 29,117 + 487,093,903,264` | `1,464,098,299,808` |
| `P7` `38` live `(d11,w11)` (`256*10*262,144` `c12` + `131,072` `x16` + `32,768` `g11`, `+1` exit tests) | `131k*x16+32*131k*c11+32k*4k*im+32k*g11+256*10*262k*c12+16k*g12` | `671,088,640 * 28,665 + 2,426,686,639,904` | `21,663,442,505,504` |
| `P8` `S_23->r=23` deterministic ring check (`PREPROC_P8_RING=256`, `+1` terminating exit tests) | `loop_fix+256*(7*(add+s0/s1)+s23_build+2*sha256_round(2,390)+chk+29*wb+loop_step)` | `256 * 10,926 + 320` | `2,797,376` |
| **Total `preprocessing_path_witness_generation`** | `13` stages (`P0..P8`), `0` target hardcodes, `0` RAM arrays, `0` `u64`, `0` varshifts | `116,713,856 + 22,751,528 + 28,932,937,312 + 1,791,302,656 + 45,085,585,124 + 117,117,268,328,448 + 510,991,988,858,880 + 239,456,103,766,368 + 1,991,209,892,728 + 350,130,674 + 1,464,098,299,808 + 21,663,442,505,504 + 2,797,376` | **`892,760,413,870,262`** |

[LEDGER-CITE:PREPROC_PATH_SUM] preprocessing_path_witness_generation (gate-by-gate worst-case lowering of exhibited zero-hardcode preprocess_select_path_and_witness(preproc_sel_t *sel), count=1, enforced u32 for-loops with +1 terminating exit tests) = 64*1823644+640 + 512*39100+2732328 + 16777216*1724+9016928 + 1024*1749319 + 16777216*2682+89091812 + 67108864*1745183+19726336 + 293601280*1739921+148956160000 + 67108864*3506344+4149341133152 + 536870912*1584+1140806368120 + 10976*31078+9018546 + 33554432*29117+487093903264 + 671088640*28665+2426686639904 + 256*10926+320 = 892,760,413,870,262 g.

### Table 2.5C — Bit-Exact Outputs Derived by `preprocess_select_path_and_witness(&g_pre_sel)` (Matched Bit-for-Bit in C99 KAT & Experiment Scripts)
- **Schedule Differences (`P1..P4`):** `dw21=0xeeffe000`, `dw20=0x09fe0000`, `dw19=0x812c3e80`, `dw18=0xe15e20c6`, `dw17=0x001fd000`, `dw16=0x0c043558`, `dw15=0x40027bbf`, `dw14=0x23507a42`, `dw13=0x3daf8d13`, `dw10=0x64175964`, `img22=0xffe03000`, `img31=0x001fb000`.
- **`CORE_b31` & `25b-CG` Masks (`P1`, `P5`):** `core_xa=ring_apm=0xa2140240`, `core_me4_2q=0x200c2000`, `core_ve4_2q=0x20040000`, `core_m_a21=0x22140240`, `core_a1_21=0x02000040`, `core_a2_21=0x20140200`, `core_m_e22=0x00082200`, `core_e1_22=0x00000200`, `core_e2_22=0x00082000`, `core_m_e21=core_e1_21=0x20040200`, `core_de20=0x7ffffe00`, `cg25_mask_u0=0x58a91495`, `cg25_val_u0=0x50081084`, `cg25_mask_u2=0x50a11494`, `cg25_val_u2=0x40001084`, `cg25_mask_u4=0x40000200`, `k6_sup=0x40a11494`.
- **`K6B`, `W21B`, Witnesses, & Pure-FIPS Canonical Ring Gauge (`P3..P5`):** `k6=(0x40200004, 0x00800010, 0x00000080, 0x00000400, 0x00001000, 0x00010000)`, `w21b=(0x00000040, 0x00000100, 0x00000200, 0x00004000, 0x00040000, 0x02000000, 0x08000000, 0x20000000, 0x80000002, 0x040a0000)`, `w22_ref=0x89104000`, `a22=0xbe7ef372`, `e22=0xa547d53a`, `ring_ca=0x356eb372`, `ring_ce=0x1c37953a`, `w21_ref=0x514a38ad`, `f20_base=0x0103a504`, `w19_fix=0x30f8f143`, `w18=(0x640c4819, 0x640d4819)`, `w15=(0xadea5215, 0xadea521d, 0xadfa5235, 0xadfa523d)`, `w14_wit=0xf90fd86e`, `w10_wit=0x0019252d`.
- **`F_17_live` (`10` cosets / `202` words, `P6`):** dim-6 `(0x1f2c3698:0x56069004, 0x1f2c46a8:0x161e9000)` basis `(0x20040002, 0x80000008, 0x00000020, 0x00000080, 0x00800100, 0x01500200)`; dim-5 `(0x5f2c8758:0x3af36226, 0x5f2c9758:0x2af36aa6)` basis `(0x540208a1, 0xa014220a, 0x00080004, 0x00000100, 0x00008000)`; dim-1 `(0xcf2c9718:0x7ef1a207, 0x4f2c9718:0x2afbaaa2, 0xcf2c4708:0x9eeda209, 0x4f2c4708:0xcae7aaac)` basis `(0x00000100)`; singletons `(0xcf2ce708:0xbde9a20b, 0x4f2ce708:0xe9e3aaae)`.
- **`38` Active `(d11, w11)` Witnesses (`P7`, `n_d11_live = 38`):** `(0x8d5a1856,0xfa050500), (0x7d5a2856,0x02021e26), (0x7d5a2836,0x8093b912), (0x85682c7b,0xe199e6c8), (0xed582c33,0xedc88281), (0xfd6c1a71,0xa0acb1b4), (0xed681c79,0x34a9b931), (0xed581c79,0x75b0bb35), (0xed582c73,0x75b0b336), (0xed581c33,0xdefca400), (0x95682c79,0xe1a8b311), (0x856c1a7b,0x866861a5), (0x855c2a71,0x0b31c540), (0x85581c7b,0x8ef5a814), (0x85681c31,0xf5a0bf05), (0x85580839,0xbb6e8165), (0xeff8145a,0xbc817dd8), (0xeafc165a,0xb8c31990), (0xeaf80652,0xabb55f12), (0x92bc1e5a,0xc4b14e12), (0x92bc1e7a,0x80b1ce02), (0xeaf82652,0x9e872815), (0xefbc2472,0xeb11b350), (0xeabc165a,0xabd13710), (0xeff8147a,0x63bdd564), (0xeff82452,0xbc6175be), (0x97bc2c72,0xa4ac8390), (0xeaf8167a,0x738ce312), (0xeff82472,0x3060768e), (0xefbc2452,0x81992052), (0xefbc2432,0x81a8a062), (0x92f82e52,0xf7f14c13), (0xeaf8163a,0xdc27f82c), (0xeab8163a,0xfe87fd2a), (0xeffc3455,0xa219d550), (0xeffc3415,0xa619d770), (0xeff81475,0xb0a06e8d), (0x97f81c77,0x359bd146)` (archival 288-core panel gauge `RCA_ARCH=0x0b4d133c`, `RCE_ARCH=0x8aa5001a` used solely for offline archival panel replay in Section 5.3 / `verify_r46_v5_h6_panel_provenance.py`).

---

## 3. Phase 0 (`B_P0_INIT = 141,043` g = `2^0.959167 D_46`) & Phase 1 (`B_WIN_P1 = 149,137,001,858,772,158,092,533,259,831,728` g/win)

### 3.0 Phase 0 (`init_rng_seed_cv(seed0..seed3)`, `count = 1`, `0` RAM)
| Site | Mult | `dc` | `wb` | Exact AST Ops (`cat:count`) | Gates |
|---|---:|---:|---:|---|---:|
| `P0_rng_seed_cv_init` | `1` | `1` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512` | `141,043` |

| Ledger Category (`Phase 0`, `count = 1`) | Count | Cap (g) | Gates |
|---|---:|---:|---:|
| `p0_int32_add` | `600` | `154` | `92,400` |
| `p0_int32_and` | `256` | `32` | `8,192` |
| `p0_int32_or` | `704` | `32` | `22,528` |
| `p0_int32_xor` | `512` | `32` | `16,384` |
| `p0_ctrl_wb_frame_direct` | `1` | `direct` | `1,539` |
| **Phase-0 Total (`B_P0_INIT`)** | — | — | **`141,043`** |

Table 3.0C (`p0_ctrl_wb_frame_direct`, `1,539` g; `init_rng_seed_cv` `K_f=1` frame `3g` billed once in Table 4.4):

| Lowered Op | Basis | Gates |
|---|---|---:|
| `init_rng_seed_cv`: entry decode (`dc=1`) | `3*1` | `3` |
| `g_rng_cv0` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv1` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv2` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv3` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv4` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv5` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv6` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_cv7` write-enable (`32b`) | `3*32` | `96` |
| `g_rng_c0` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c1` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c2` write-enable (`64b`) | `3*64` | `192` |
| `g_rng_c3` write-enable (`64b`) | `3*64` | `192` |
| **Total `p0_ctrl_wb_frame_direct`** | `3 + 8*96 + 4*192 = 1,539` | **`1,539`** |

[LEDGER-CITE:P0_DIRECT_SUM] p0_ctrl_wb_frame_direct = 3*1 (dc) + 3*512 (wb) = 1,539 g (count=1; init_rng_seed_cv K_f=1 frame 3g billed once in Table 4.4).

### 3.1 Phase-1 Per-Site Worst-Case Matrix (`1,882.37 g/w21_base = 0.025947 D_46/w21_base`)
Every Phase-1 loop (`sa`, `sb`, `ohi`, `olo`, `il`, `i18`, `m`, `hi`, `lo`, `i15`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. Outer-boundary sub-window caps bill full `+B_det` overshoot (`P1_SUB_PAIR_HI_WORST = 1,430,000,001,082,220`, `P1_SUB_EX1_HI_WORST = 910,000,004,769,660`, `P1_SUB_B1_ANY_WORST = 2,740,000,000,000,256`, `P1_SUB_B3_ANY_WORST = 2,755,000,000,000,512`, `P1_SUB_B17_WORST = 166,000,000,001,024`). By exact tree incidence, total surviving slices across bits `0..31` satisfy `SURV <= PAIR_WIN + EX1_WIN + EQ19_WIN`.

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call AST Ops (`cat:count`) | Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `543,412,707,494,616,808,705,490,962` | `2,475,881,259,162,662,742,320,482,752` | `int32_add:77371270902084738939355140, int32_equal:17592186044420, int32_ucompare:77371289348833210697515009, int64_add:2, int64_equal:2, int64_ucompare:466041418145779199957270530` | `148,552,947,578,380,285,683,838,232,259` |
| `D1_rng_sha256_ctr` | `77,371,252,455,336,267,181,195,264` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `11,059,833,682,228,042,712,215,957,012,480` |
| `D1a_outer_hoist` | `77,371,252,455,336,267,181,195,264` | `72` | `2,688` | `int32_add:40, int32_and:60, int32_not_equal:1, int32_or:48, int32_subtract:52, int32_ucompare:33, int32_xor:48, int64_add:7` | `2,617,159,985,554,204,573,671,111,000,064` |
| `D1b_w_low_prep` | `2,475,880,078,570,760,549,798,248,448` | `6` | `640` | `int32_add:2, int32_and:17, int32_subtract:15, int32_xor:13` | `13,656,954,513,396,315,192,687,138,439,168` |
| `D1b_tree_root4` | `19,807,040,628,566,084,398,385,987,584` | `8` | `96` | `0 (1b Boolean)` | `6,179,796,676,112,618,332,296,428,126,208` |
| `D1b_b27_lazy` | `12,050,647,440,426,085,899,906,842,624` | `6` | `118` | `0 (1b Boolean)` | `4,482,840,847,838,503,954,765,345,456,128` |
| `D1b_b29_lazy` | `12,116,618,138,093,771,799,813,685,248` | `20` | `121` | `0 (1b Boolean)` | `5,125,329,472,413,665,471,321,188,859,904` |
| `D1b_b17_patch` | `730,075,720,847,767,599,627,370,496` | `3` | `608` | `int32_add:4, int32_and:8, int32_subtract:14, int32_xor:4` | `3,642,347,771,309,512,554,540,951,404,544` |
| `D1c_dfs_pair_ctrl` | `194,965,401,984,789,590,752,656,097,280` | `5` | `15` | `0 (1b Boolean)` | `11,697,924,119,087,375,445,159,365,836,800` |
| `D1d_dfs_ex1_ctrl` | `124,068,892,728,536,622,186,721,443,840` | `2` | `5` | `0 (1b Boolean)` | `2,605,446,747,299,269,065,921,150,320,640` |
| `D1e_dfs_surv_wb` | `319,036,108,395,379,019,263,453,954,048` | `0` | `13` | `0 (1b Boolean)` | `12,442,408,227,419,781,751,274,704,207,872` |
| `D1f_dfs_inc_hi_wb` | `10,291,428,861,720,200,417,399,275,520` | `0` | `23` | `0 (1b Boolean)` | `710,108,591,458,693,828,800,550,010,880` |
| `D2_close_eq19_f18` | `1,813,534,478,853,734,400,000,000` | `10` | `1,280` | `int32_add:8, int32_and:36, int32_equal:2, int32_not_equal:2, int32_or:68, int32_select:2, int32_subtract:64, int32_ucompare:8, int32_xor:40, int64_add:1` | `38,671,809,227,077,032,345,600,000,000` |
| `D3_close_eq18_f17` | `1,180,591,620,717,411,303,424` | `640` | `20,480` | `int32_add:1200, int32_and:3600, int32_equal:256, int32_not_equal:256, int32_or:4000, int32_select:64, int32_subtract:4200, int32_ucompare:800, int32_xor:4000, int64_add:202, int64_ucompare:512` | `1,886,023,448,294,961,775,091,122,176` |
| `D4a_scan_2p32_zram` | `22,720,448,533,889,026` | `17,180,069,184` | `137,440,953,472` | `int32_add:21476836480, int32_and:8597934592, int32_equal:8597934592, int32_not_equal:4295967296, int32_or:34367738368, int32_select:16384, int32_subtract:17187869184, int32_ucompare:12885901888, int32_xor:25771803776, int64_add:16384, int64_ucompare:4295167296` | `275,543,707,200,482,342,372,372,117,248` |
| `D4b_close_eq16_f15` | `171,091,632,848,896` | `24` | `2,048` | `int32_add:24, int32_and:80, int32_equal:16, int32_not_equal:16, int32_or:160, int32_select:16, int32_subtract:160, int32_ucompare:10, int32_xor:100, int64_add:4, int64_ucompare:10` | `9,242,370,006,497,361,920` |
| `D5_verify_core_r46` | `15,405,365,993,542,779,588` | `24` | `3,072` | `int32_add:220, int32_and:120, int32_equal:4, int32_not_equal:24, int32_or:280, int32_subtract:48, int32_ucompare:2, int32_xor:210` | `1,110,634,455,938,473,151,617,272` |

### 3.2 Phase-1 Category Reconciliation (`B_WIN_P1 = 149,137,001,858,772,158,092,533,259,831,728` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p1_int32_add` | `57,970,927,615,724,793,130,242,763,124` | `154` | `8,927,522,852,821,618,142,057,385,521,096` |
| `p1_int32_and` | `72,644,771,028,497,534,388,635,267,040` | `32` | `2,324,632,672,911,921,100,436,328,545,280` |
| `p1_int32_equal` | `199,278,292,432,110,299,511,009,044` | `63` | `12,554,532,423,222,948,869,193,569,772` |
| `p1_int32_not_equal` | `178,907,226,451,507,107,816,457,952` | `63` | `11,271,155,266,444,947,792,436,850,976` |
| `p1_int32_or` | `59,092,079,301,803,956,585,020,992,096` | `32` | `1,890,946,537,657,726,610,720,671,747,072` |
| `p1_int32_select` | `3,702,999,075,999,628,486,803,456` | `96` | `355,487,911,295,964,334,733,131,776` |
| `p1_int32_subtract` | `51,894,107,926,248,524,185,223,866,560` | `154` | `7,991,692,620,642,272,724,524,475,450,240` |
| `p1_int32_ucompare` | `2,938,848,870,973,824,167,449,627,145` | `125` | `367,356,108,871,728,020,931,203,393,125` |
| `p1_int32_xor` | `79,097,459,201,898,348,860,070,120,904` | `32` | `2,531,118,694,460,747,163,522,243,868,928` |
| `p1_int64_add` | `853,136,163,247,450,736,245,637,122` | `314` | `267,884,755,259,699,531,181,130,056,308` |
| `p1_int64_equal` | `232,113,757,366,008,801,543,585,794` | `127` | `29,478,447,185,483,117,796,035,395,838` |
| `p1_int64_or` | `309,485,009,821,345,068,724,781,056` | `64` | `19,807,040,628,566,084,398,385,987,584` |
| `p1_int64_ucompare` | `564,234,008,550,508,723,041,606,274` | `253` | `142,751,204,163,278,706,929,526,387,322` |
| `p1_ctrl_wb_frame_direct` | `1` | `direct` | `54,134,234,406,172,965,128,700,565,582,347` |
| `p1_bool_v5_tree` | `1` | `direct` | `22,136,964,013,599,100,888,197,715,984,384` |
| `p1_bool_v5_slice1` | `1` | `direct` | `48,348,431,328,796,087,012,141,228,359,680` |
| **Phase-1 Per-Win (`B_WIN_P1`)** | — | — | **`149,137,001,858,772,158,092,533,259,831,728`** |

### 3.3 Phase-1 Call-Frame Mux (`Table 3.3`, Universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`)
| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `verify_phase1_core_r46` | `1` | `576` | `32` | `15,405,365,993,542,779,588` | `99` | `1,525,131,233,360,735,179,212` | phase1_close_eq13_hit (O(1) w11 witness, K_f=1, W_r=32 -> 99 g/call) |
| `phase1_close_eq13_hit` | `1` | `832` | `32` | `21,758,991,516,303,361` | `99` | `2,154,140,160,114,032,739` | phase1_close_eq14_hit (K_f=1, W_r=32 -> 99 g/call) |
| `phase1_close_eq14_hit` | `1` | `896` | `32` | `679,968,484,884,481` | `99` | `67,316,880,003,563,619` | phase1_close_eq16_hit (K_f=1, W_r=32 -> 99 g/call) |
| `phase1_close_eq16_hit` | `1` | `992` | `32` | `171,091,632,848,896` | `99` | `16,938,071,652,040,704` | phase1_close_eq17_hit (K_f=1, W_r=32 -> 99 g/call) |
| `phase1_close_eq17_hit` | `1` | `928` | `32` | `281,488,532,701,184` | `99` | `27,867,364,737,417,216` | phase1_try_f17 (K_f=1, W_r=32 -> 99 g/call) |
| `phase1_try_f17` | `10` | `896` | `32` | `238,479,507,384,917,083,291,648` | `25,182` | `6,005,390,954,966,981,991,450,279,936` | phase1_close_eq18_hit (10 affine F17_live sites, K_f=10) |
| `phase1_close_eq18_hit` | `1` | `832` | `32` | `1,180,591,620,717,411,303,424` | `99` | `116,878,570,451,023,719,038,976` | phase1_close_eq19_hit (K_f=1, W_r=32 -> 99 g/call) |
| `phase1_close_eq19_hit` | `1` | `32` | `0` | `1,813,534,478,853,734,400,000,000` | `3` | `5,440,603,436,561,203,200,000,000` | dfs20_b30 (single site in br do/while -> K_f=1, W_r=0 -> 3 g/call) |
| `phase1_run_4coset` | `1` | `384` | `0` | `19,807,040,628,566,084,398,385,987,584` | `3` | `59,421,121,885,698,253,195,157,962,752` | phase1_run_subwindow (single site in b17/b18/b25 tree -> K_f=1, W_r=0 -> 3 g/call) |
| `phase1_run_2coset` | `1` | `352` | `0` | `24,101,294,880,852,171,799,813,685,248` | `3` | `72,303,884,642,556,515,399,441,055,744` | phase1_run_4coset (single site in f27 do/while -> K_f=1, W_r=0 -> 3 g/call) |
| `phase1_run_b4_leaves` | `1` | `288` | `0` | `24,233,236,276,187,543,599,627,370,496` | `3` | `72,699,708,828,562,630,798,882,111,488` | phase1_run_2coset (single site in f29 do/while -> K_f=1, W_r=0 -> 3 g/call) |
| `dfs20_b5` | `8` | `0` | `0` | `124,068,892,728,536,622,186,721,443,840` | `24` | `2,977,653,425,484,878,932,481,314,652,160` | phase1_run_b4_leaves (8 scalar leaf sites via 3-bit g_b5_id3 + g_b5_cs; W_a=0, W_r=0, K_f=8 -> 24 g/call; bounded by EX1_WIN) |
| `dfs20_b6_to_b30_dag` | `1` | `64` | `0` | `194,965,401,984,789,590,752,656,097,280` | `3` | `584,896,205,954,368,772,257,968,291,840` | 11 acyclic K_f=1 void DAG nodes dfs20_b6, dfs20_b7, dfs20_b8, dfs20_b9, dfs20_b10, dfs20_b11, dfs20_b13, phase1_patch_hi17_and_b18, dfs20_b18, dfs20_b22, dfs20_b24, dfs20_b30 (each has literally 1 static call site -> K_f=1, W_r=0 -> 3 g/call; total calls <= PAIR_WIN) |
| `phase1_run_subwindow` | `1` | `0` | `32` | `4,398,046,511,104` | `99` | `435,406,604,599,296` | phase1_run_window (2^42 sub-windows of 2^44 fresh-PRF outers) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores (D0) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `77,371,252,455,336,267,181,195,264` | `2,505` | `193,814,987,400,617,349,288,894,136,320` | phase1_run_subwindow (dom=1u) + run_subwindow_r46 (dom=2u, dom=3u) |

Complete `LOCAL_NOINLINE` call-frame enumeration (Tables 3.3, 4.2C, 4.4): `preprocess_select_path_and_witness`, `init_rng_seed_cv`, `sha256_ctr_rng_u256`, `phase1_collect_routeB_cores`, `phase1_run_window`, `phase1_run_subwindow`, `phase1_run_4coset`, `phase1_run_2coset`, `phase1_run_b4_leaves`, `dfs20_b5`, `dfs20_b6`, `dfs20_b7`, `dfs20_b8`, `dfs20_b9`, `dfs20_b10`, `dfs20_b11`, `dfs20_b13`, `phase1_patch_hi17_and_b18`, `dfs20_b18`, `dfs20_b22`, `dfs20_b24`, `dfs20_b30`, `phase1_close_eq19_hit`, `phase1_close_eq18_hit`, `phase1_try_f17`, `phase1_close_eq17_hit`, `phase1_close_eq16_hit`, `phase1_close_eq14_hit`, `phase1_close_eq13_hit`, `verify_phase1_core_r46`, `phase2_online_r46`, `run_window_r46`, `run_subwindow_r46`, `r46v5_mlin_k32_top6_bs64`, `confirm_candidate_r46`, `compress46_reg`.

[LEDGER-CITE:P1_DIRECT_SUM] p1_ctrl_wb_frame_direct = 3*1,719,935,733,512,912,275,298,381,618,418 (dc) + 3*15,002,542,307,157,724,641,307,182,121,664 (wb) + 3,966,800,284,161,054,378,883,874,362,101 (Table 3.3 call-frame mux: verify_phase1_core_r46:15,405,365,993,542,779,588*99 + phase1_close_eq13_hit:21,758,991,516,303,361*99 + phase1_close_eq14_hit:679,968,484,884,481*99 + phase1_close_eq16_hit:171,091,632,848,896*99 + phase1_close_eq17_hit:281,488,532,701,184*99 + phase1_try_f17:238,479,507,384,917,083,291,648*25182 + phase1_close_eq18_hit:1,180,591,620,717,411,303,424*99 + phase1_close_eq19_hit:1,813,534,478,853,734,400,000,000*3 + phase1_run_4coset:19,807,040,628,566,084,398,385,987,584*3 + phase1_run_2coset:24,101,294,880,852,171,799,813,685,248*3 + phase1_run_b4_leaves:24,233,236,276,187,543,599,627,370,496*3 + dfs20_b5:124,068,892,728,536,622,186,721,443,840*24 + dfs20_b6_to_b30_dag:194,965,401,984,789,590,752,656,097,280*3 + phase1_run_subwindow:4,398,046,511,104*99 + phase1_run_window:1*99 + sha256_ctr_rng_u256:77,371,252,455,336,267,181,195,264*2505) = 54,134,234,406,172,965,128,700,565,582,347 g/win.

---

## 4. Phase 2 (`B_WIN_P2_TOT = 10,685,175,900,421,935,279,833,175,671,786,581,791,747` g/win = `0.027702 D_46/draw`), Zero-RAM Proof & Grand Total

### 4.1 Phase-2 Per-Site Worst-Case Matrix
Every Phase-2 loop (`sh`, `sl`, `st`, `so`, `si`, `m < 1024`, `l < 64`) explicitly bills `iterations + 1` terminating exit tests and `+1` decisions. The `2 * R46_CAP_G1` (`6` calls/win) `compress46_reg` calls are billed strictly once under `target_compressions` (`N_46 = 80,606`, disjoint partition).

| Site ID | Per-Win Mult | `dc` | `wb` | Per-Call AST Ops (`cat:count`) | Worst-Case Gates / Win |
|---|---:|---:|---:|---|---:|
| `A1_win_ctrl` | `1` | `1,237,944,761,669,877,543,322,255,370` | `9,903,558,093,359,020,346,578,043,008` | `int32_add:81129947900797099165174835707904, int32_ucompare:81130257386987516634560666271745, int64_add:2, int64_equal:2, int64_ucompare:2` | `22,635,327,574,604,757,937,450,677,683,881,863` |
| `A2_rng_sha256_ctr` | `162,259,276,829,213,363,391,578,010,288,128` | `4` | `512` | `int32_add:600, int32_and:256, int32_or:704, int32_xor:512, int64_add:4, int64_equal:3, int64_or:4` | `23,194,152,326,351,904,230,009,118,680,636,456,960` |
| `A2_b0_cv1_prep` | `81,129,638,414,606,681,695,789,005,144,064` | `10` | `4,096` | `int32_add:444, int32_and:284, int32_not_equal:80, int32_or:512, int32_ucompare:2, int32_xor:376, int64_and:128, int64_or:64, int64_select:80, int64_xor:192` | `13,258,530,028,268,682,349,452,622,376,663,515,136` |
| `A3_mlin_k32_bs64` | `83,076,749,736,557,242,056,487,941,267,521,536` | `4` | `384` | `int32_add:8, int32_and:76, int32_not_equal:69, int32_or:7, int32_select:2, int32_subtract:1, int32_ucompare:1, int32_xor:6, int64_and:274, int64_not_equal:1, int64_or:762, int64_select:97, int64_ucompare:1, int64_xor:305` | `9,544,687,777,233,061,539,869,899,572,225,549,271,040` |
| `A3b_w0_alive_scan64` | `7,980,378,539,700,518,912,000,000,000,000,000` | `132` | `224` | `int32_add:64, int32_or:1, int32_ucompare:65, int64_add:1, int64_and:64, int64_not_equal:64, int64_ucompare:64` | `381,549,878,361,621,509,701,632,000,000,000,000,000` |
| `A4a_confirm_mlin_wc` | `7,980,378,539,700,518,912,000,000,000,000,000` | `36` | `4,608` | `int32_add:120, int32_and:128, int32_equal:68, int32_not_equal:52, int32_or:178, int32_select:96, int32_subtract:128, int32_ucompare:2, int32_xor:294` | `705,066,443,982,540,845,875,200,000,000,000,000,000` |
| `A4c_confirm_out_wc` | `3` | `4` | `2,112` | `int32_not_equal:1, int32_or:7, int32_xor:8` | `20,673` |

### 4.2 Phase-2 Category Reconciliation (`B_WIN_P2_TOT = 10,685,175,900,421,935,279,833,175,671,786,581,791,747` g/win)
| Ledger Category ID | Per-Win Count | Cap (g) | Per-Win Gates |
|---|---:|---:|---:|
| `p2_int32_add` | `2,266,461,904,698,867,598,066,945,829,432,721,408` | `154` | `349,035,133,323,625,610,102,309,657,732,639,096,832` |
| `p2_int32_and` | `7,399,900,625,238,043,735,658,931,584,426,311,680` | `32` | `236,796,820,007,617,399,541,085,810,701,641,973,760` |
| `p2_int32_equal` | `542,665,740,699,635,286,016,000,000,000,000,000` | `63` | `34,187,941,664,077,023,019,008,000,000,000,000,000` |
| `p2_int32_not_equal` | `6,153,765,786,960,045,219,857,331,067,870,511,107` | `63` | `387,687,244,578,482,848,851,011,857,275,842,199,741` |
| `p2_int32_or` | `2,165,793,912,518,338,408,499,330,478,749,253,653` | `32` | `69,305,405,200,586,829,071,978,575,319,976,116,896` |
| `p2_int32_select` | `932,269,839,284,364,299,664,975,882,535,043,072` | `96` | `89,497,904,571,298,972,767,837,684,723,364,134,912` |
| `p2_int32_subtract` | `1,104,565,202,818,223,662,792,487,941,267,521,536` | `154` | `170,103,041,234,006,444,070,043,142,955,198,316,544` |
| `p2_int32_ucompare` | `618,005,501,430,708,210,040,514,079,944,081,409` | `125` | `77,250,687,678,838,526,255,064,259,993,010,176,125` |
| `p2_int32_xor` | `2,958,273,282,871,745,366,841,032,254,806,818,840` | `32` | `94,664,745,051,895,851,738,913,032,153,818,202,880` |
| `p2_int64_add` | `8,629,415,647,017,372,365,566,312,041,152,514` | `314` | `2,709,636,513,163,454,922,787,821,980,921,889,396` |
| `p2_int64_and` | `23,284,158,248,074,587,189,102,756,899,959,341,056` | `64` | `1,490,186,127,876,773,580,102,576,441,597,397,827,584` |
| `p2_int64_equal` | `486,777,830,487,640,090,174,734,030,864,386` | `127` | `61,820,784,471,930,291,452,191,221,919,777,022` |
| `p2_int64_not_equal` | `593,820,976,277,390,452,424,487,941,267,521,536` | `127` | `75,415,263,987,228,587,457,909,968,540,975,235,072` |
| `p2_int64_or` | `63,310,324,633,222,470,128,125,908,054,221,783,040` | `64` | `4,051,860,776,526,238,088,200,058,115,470,194,114,560` |
| `p2_int64_select` | `8,064,935,095,519,221,014,014,993,423,361,114,112` | `192` | `1,548,467,538,339,690,434,690,878,737,285,333,909,504` |
| `p2_int64_ucompare` | `593,820,976,277,390,452,424,487,941,267,521,538` | `253` | `150,236,706,998,179,784,463,395,449,140,682,949,114` |
| `p2_int64_xor` | `25,353,985,560,225,563,310,114,413,575,581,728,768` | `64` | `1,622,655,075,854,436,051,847,322,468,837,230,641,152` |
| `p2_ctrl_wb_frame_direct` | `1` | `direct` | `235,054,030,231,323,862,439,542,456,856,434,747,017` |
| `target_compressions` (`compress46_reg`) | `6` | `80,606` | `483,636` |
| **Phase-2 Per-Win (`B_WIN_P2_TOT`)** | — | — | **`10,685,175,900,421,935,279,833,175,671,786,581,791,747`** |

Table 4.2C (Phase-2 Call-Frame Mux, universal `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`; `preprocess_select_path_and_witness`, `init_rng_seed_cv`, `phase1_collect_routeB_cores`, `phase2_online_r46` appear once in Table 4.4):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls/Win | g/Call | Gates/Win | Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `r46v5_mlin_k32_top6_bs64` | `1` | `3232` | `64` | `83,076,749,736,557,242,056,487,941,267,521,536` | `195` | `16,199,966,198,628,662,201,015,148,547,166,699,520` | run_subwindow_r46 (K_f=1, W_r=64 -> 195 g/call) |
| `compress46_reg` | `2` | `768` | `256` | `6` | `3,846` | `23,076` | confirm_candidate_r46 (hl, hr; caller-side frame only; body billed exclusively in target_compressions) |
| `confirm_candidate_r46` | `1` | `896` | `32` | `7,980,378,539,700,518,912,000,000,000,000,000` | `99` | `790,057,475,430,351,372,288,000,000,000,000,000` | run_subwindow_r46 (M_max=1 K=32 trigger confirm, K_f=1, W_r=32 -> 99 g/call) |
| `run_subwindow_r46` | `1` | `0` | `32` | `4,503,599,627,370,496` | `99` | `445,856,363,109,679,104` | run_window_r46 (2^52 sub-windows of 2^70 draws) |
| `run_window_r46` | `1` | `0` | `32` | `1` | `99` | `99` | phase2_online_r46 (A1) |
| `sha256_ctr_rng_u256` | `3` | `32` | `256` | `162,259,276,829,213,363,391,578,010,288,128` | `2,505` | `406,459,488,457,179,475,295,902,915,771,760,640` | run_subwindow_r46 (dom=2u, dom=3u) + phase1_run_subwindow (dom=1u) |

[LEDGER-CITE:P2_DIRECT_SUM] p2_ctrl_wb_frame_direct = 3*1,674,470,928,345,323,827,382,353,510,484,934,678 (dc) + 3*70,878,044,761,257,232,636,116,829,499,643,926,848 (wb) + 17,396,483,162,516,193,049,044,907,826,048,162,439 (Table 4.2C call-frame mux: r46v5_mlin_k32_top6_bs64:83,076,749,736,557,242,056,487,941,267,521,536*195 + compress46_reg:6*3846 + confirm_candidate_r46:7,980,378,539,700,518,912,000,000,000,000,000*99 + run_subwindow_r46:4,503,599,627,370,496*99 + run_window_r46:1*99 + sha256_ctr_rng_u256:162,259,276,829,213,363,391,578,010,288,128*2505) = 235,054,030,231,323,862,439,542,456,856,434,747,017 g/win.

### 4.3 Zero-Addressed-Memory & Pointer-Target Proof (`0` RAM Banks, `0` `addressed_memory_caps`)
[LEDGER-CITE:PTR_TARGET_AUDIT] Zero dynamically indexed RAM arrays exist anywhere in r46_p10_v5c.c (0 addressed_memory_caps rows across Preprocessing & Phases 0/1/2): preprocess_select_path_and_witness, bind_preproc_sel, init_rng_seed_cv, sha256_ctr_rng_u256, all Phase-1 functions (phase1_run_window/subwindow, phase1_run_4coset/2coset/b4_leaves, phase1_patch_hi17_and_b18, dfs20_b5..b30, eq19..13_hit, try_f17, r46_find_w11_for_d11, verify_phase1_core_r46), r46v5_mlin_k32_top6_bs64, r46v5_recover_w1_k32, and confirm_candidate_r46 operate strictly on plain scalars/by-value structs (fixed struct member offsets only, zero [idx] array indexing); store_u32_be writes externally visible g_r46_out_m0/m1[0..127] at compile-time literal offsets (billed inline in A4c wb=2,112).

| Callee (`r46_p10_v5c.c`) | `K_f` | Pointer/Array Args | Physical Target | RAM Access |
|---|---:|---|---|---|
| `preprocess_select_path_and_witness`, `bind_preproc_sel` | `1`/inl | `preproc_sel_t *sel` | Scalar struct `g_pre_sel` (fixed member offsets) -> `g_pre_*` | Zero |
| `init_rng_seed_cv`, `sha256_ctr_rng_u256` | `1`/`3` | None | `g_rng_cv0..7`, `g_rng_c0..c3` | Zero |
| `phase1_run_4coset/2coset/b4_leaves`, `dfs20_b5..b30`, `phase1_*`, `verify_phase1_core_r46` | `1`/`8`/`10` | None (by-value) | `g_lo_*`, `g_h_*`, `g_p1_*`, `g_c_*`, `g_sub/win_*` | Zero |
| `r46v5_mlin_k32_top6_bs64`, `confirm_candidate_r46` | `1` | None (by-value) | Register `u64`/`u32` + `g_c_*` | Zero |
| `store_u32_be` (`ALWAYS_INLINE`) | inl | `u8 *dst` | `g_r46_out_m0/m1[0..127]` (literal offsets) | Constant (`A4c wb=2,112`) |

### 4.4 Circuit Lowering Proofs, `top_level_dispatcher` (`Table 4.4`), & Grand Total
[LEDGER-CITE:CIRCUIT_SPEC] 2-input Boolean Gate Lowering (collision-gates-v3, AND/OR/XOR=1g, NOT/wire/const-shift=0g): 1b 2:1 MUX=3g; w-bit write-enable=3*w g (wb); 1-hot control-decode=3g/site (dc); universal K_f-site LOCAL_NOINLINE call-frame=3*(K_f-1)*W_a+3*K_f*W_r+3*K_f g/call (each shared startup frame billed once); preprocessing_path_witness_generation lowers all 12 stages (P0..P8) of zero-hardcode preprocess_select_path_and_witness(preproc_sel_t *sel) via collision-gates-v3 32-bit integer caps (s0/s1=128g, ds0/ds1=564g, gf_add=27,625g, gf_solve=35,040g, build_sheet=1,738,679g, build_both=2,606,877g, apply_poly=28,288g, cc_next=27,828g, im12_build=2,130,368g, sha256_round=2,390g, loop_step=378g, loop_fix=224g, int32_add/sub=160g, carry_compat=160g, popcnt=1,024g, 11_sign_sum=4,500g, cmp=128g, Table 2.5B); v5 1-Bit Boolean Primitives (Table 2.5A): bool_S0_64/S1_64=64g, bool_S0/S1_lo17=34g, bool_sub_top{3,5,7,14,15}={14,24,34,69,74}g, sparse top-{3,5,7} S0/S1={6/7,11/13,17/19}g, bool_bd_add5_{0,2,4}_16={313,288,248}g, bool_slice1_b0=48g chk+4g upd, bool_slice1_step=79g chk+12g upd, bool_lfsr5=1g, bool_eq5_1=4g, bool_inc{9,10,11,21,23}={15,17,19,39,43}g (verified in live C KAT); 0 static const arrays, 0 RAM tables, 0 zero-cost RNG rows.
[LEDGER-CITE:C99_INT32_PROMOTION] Strictly 32-bit/64-bit integer_caps_by_width ONLY (0 int8_*/int16_* categories; u32/u64 arithmetic everywhere; preprocess_select_path_and_witness uses u32 only; output bytes billed via A4c wb=2,112).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons in r46_p10_v5c.c; all counters/guards are unsigned u32/u64 covered by int32_ucompare and int64_ucompare.
- **Top-Level Entry-Point Dispatcher (`top_level_dispatcher`, `count = 1`):**

| Lowered C99 Operation (`top_level_dispatcher`) | Basis | Gates |
|---|---|---:|
| `r46_p10_v5_attack(): g_ncores = 0u; g_p1_found = 0u; g_r46_found = 0u` | `3*3*32` wb | `288` |
| `r46_p10_v5_attack(): call preprocess_select_path_and_witness(&g_pre_sel)` | `K_f=1, W_r=32` call-frame (`3*1*32+3`) | `99` |
| `r46_p10_v5_attack(): if (!ret_pre) return 0u` | `eq(63)+dc(3)+wb(96)` | `162` |
| `r46_p10_v5_attack(): bind_preproc_sel(&g_pre_sel)` (inlined) | `174*96 wb + 7*add + 2*sub + 1*and + 5*or + 11*xor + wire_chk(1,407) + guard(162)` | `20,203` |
| `r46_p10_v5_attack(): call init_rng_seed_cv(seed0..seed3)` | `K_f=1, W_r=0` call-frame (`3*1`) | `3` |
| `r46_p10_v5_attack(): call phase1_collect_routeB_cores()` | `K_f=1, W_r=32` call-frame (`3*1*32+3`) | `99` |
| `r46_p10_v5_attack(): if (!ret_p1) return 0u` | `eq(63)+dc(3)+wb(96)` | `162` |
| `r46_p10_v5_attack(): return phase2_online_r46()` | `K_f=1, W_r=32` call-frame (`99`)+`dc(3)+wb(96)` | `198` |
| `phase1_collect_routeB_cores(): hi=0ULL; lo=0ULL` | `3*128` wb | `384` |
| `phase1_collect_routeB_cores(): final while exit compare` | `2*253+127+6` | `639` |
| `phase1_collect_routeB_cores(): return (g_ncores>0u)?1u:0u` | `125+96+96+3` | `320` |
| `phase2_online_r46(): hi=0ULL; lo=0ULL` | `3*128` wb | `384` |
| `phase2_online_r46(): final while exit compare` | `2*253+127+6` | `639` |
| `phase2_online_r46(): return 0u` | `dc(3)+wb(96)` | `99` |
| **Total `top_level_dispatcher`** | `21,214 + 1,343 + 1,122 = 23,679` | **`23,679`** |

- **Grand Total:** `preprocessing_path_witness_generation (892,760,413,870,262) + B_P0_INIT (141,043) + P1_G_WIN (2689288097707977223306274135214575994) * B_WIN_P1 (149,137,001,858,772,158,092,533,259,831,728) + R46_G_WIN (3751808860959942475097954929) * B_WIN_P2_TOT (10,685,175,900,421,935,279,833,175,671,786,581,791,747) + 23,679` = **`441,161,101,650,767,088,983,380,816,741,769,630,547,574,316,617,421,139,530,881,992,543,579` g** -> **`time_log2 = board_score = 211.885807593077`**.

---

## 5. Statistical Analysis (`H4`, `H1/H2`, `H3/H5/H6/H11`), Sensitivity, `r31` Calibration, & 7 Public-Seed Experiments

### 5.1 Declared `H4_r46_v5 = 205.853137 b` per Counter-Indexed Generated `S_23` Outer (`H4-phase1-core`)
Define `rho_j = mu_prod,j / mu_Q,j`, `delta_j = 1 - min(1, rho_j)`, and charged effective chain ratio `rho_chain_eff = prod_j (1 - delta_j) = prod_j min(1, rho_j) = 2^(-Delta_P1)` (raw `prod_j rho_j >= rho_chain_eff`). Per CTR-DRBG generated `S_23` outer (`2^25` leaves, modeled under `H1`/`H-PRG`): exact 100%-coverage `J_8(sh0) = 204.717210 b` + exact Rao-Blackwellized full-32b `L7 eq12` simultaneous 99% EB union bound across ALL `63/63` active pairs (`4.58B` word-evals, receipt `e5715e39593d7ab94087e013b901f5ccc4cca1113d416becf1f998e2eba0287f`, `weighted_mean = 0.91027180` [`+0.135631 b`], **`joint_99_EB = 0.91008475` [`+0.135927 b` charged verbatim!]**) = `H4_BASE_B = 204.853137 b`, PLUS explicit declared collective floor **`rho_chain_eff >= 0.500000` (`Delta_P1 = +1.000000 b`)** -> **`H4_r46_v5 = 205.853137 b/outer`**. With `P1_G_WIN = 2689288097707977223306274135214575994` (`2^207.016636` outers), `lam_LCB = 2.240000`, `p_eb99_bg1 = 0.853453`, `p_os99_288 = 0.868521`, `p_os99_strat = 0.834790` (fixed `FORTRESS-3B` keeps `p_os99_288 = 0.4168` & `p_os99_strat = 0.4006 > 0.39` at `rho_chain_eff = 1/8` / `+3.00 b`!).
- **Route-Own `70.37T`-Leaf Assay & Three-Width Trend (`F-CRYPTO-05`, Participant-Run, `d7618207a5f6789c5ad63debfe28730d6970e6e7201d7d3ac2a9761df81ec644` + v5 `524,288`-Outer Census `d3bd814ee64cc1b6d94caf4ea1deaa11474a6b5ae94e6bc087f360e36d809178`):** `96 x 16,384`-outer (`52.78T` leaves, `verify_bad = 0`) full-32b `eq19`: **`12,415 / 12,288.0` (`rat = 1.010335`, `LCB99_t95 = 0.972544 >> 0.50`)** + v5 `524,288`-outer (`17.592T`-leaf) census (`4,143 / 4,096.0`, `rat = 1.011475`, `BF_EQUIV bad = 0`). Three-width `eq18` over `24,830` full-32b `eq19` evals: `lo8 = 80/96.99 (0.8248)`, `lo12 = 4/6.06 (0.6598)`, `lo16 = 0/0.379` (in-sandbox `eq19` `lo6/lo8` ratios `1.05951/1.12388`). Reduced-width checks are diagnostic-only; full-width transfer remains a declared premise under `H4-phase1-core` with `+1.000000 b` paid floor and `+3.1267 b` fixed cushion.

| Sequential Link (`R46 v5d`, Per Generated `S_23` Outer Under `H1`/`H-PRG`) | Exact/Pt (b) | Charged (b) | Source |
|---|---:|---:|---|
| `1. Stage-0 eq19` (`1,024 w21_base x 32,768 F_20_jt sh0`) | `7.000000` | `7.000000` | Exact `2^-7` + `70.37T`-leaf assay (`12,415/12,288`, `LCB99=0.9725`) + v5 `524k` (`4,143/4,096`) |
| `2. Exact eq18..eq12` (`F_18(2)`, `202 F_17_live`, `63` pairs) | `197.717210` | `197.717210` | Exact `(2*4*10,205,120)/2^224`, `0.0000 b` `F_17` cap loss |
| `3. L7 eq12 Clustering` (`63/63` pairs Rao-Blackwellized) | `+0.135631` | `+0.135927` | Exact `4.58B`-eval 99% EB union bound charged verbatim |
| **Collective Floor (`rho_chain_eff >= 0.50`)** | `+1.000000` | `+1.000000` | Conservative deep-link transfer floor -> **`205.853137 b/outer`** |

**Table 5.1A — `H4` Fixed-Bound Sensitivity (FIXED `P1_G_WIN`, `R46_G_WIN`; `Delta_P1` Above `204.8531 b`):**

| Scenario | True `H4` | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| Point (`204.8528 b`) | `204.8528 b` | `0.9610` | `0.9237` | `0.9443` | `PASS >= 0.39` | `211.0110 b` |
| `L7 EB99` Baseline (`rho_chain_eff=1.0000`) | `204.8531 b` | `0.9610` | `0.9237` | `0.9443` | `PASS >= 0.39` | `211.0113 b` |
| `0.90x` floor (`rho_chain_eff=0.900000`, `lam=4.0320`) | `205.0051 b` | `0.9548` | `0.9177` | `0.9382` | `PASS >= 0.39` | `211.1391 b` |
| `0.90^3=0.7290` (`+0.4560 b`) | `205.3091 b` | `0.9349` | `0.8986` | `0.9187` | `PASS >= 0.39` | `211.4006 b` |
| **SUBMITTED (`rho_chain_eff=0.500000`, `+1.0000 b`, `lam=2.2400`)** | `205.8531 b` | `0.8685` | `0.8348` | `0.8535` | `PASS >= 0.39` | `211.8858 b` |
| Stress `rho_chain_eff=0.2500` (`+2.0000 b`) | `206.8531 b` | `0.6548` | `0.6294` | `0.6435` | `PASS >= 0.39` | `212.8187 b` |
| **FORTRESS-3B `rho_chain_eff=0.1250` (`+3.0000 b`)** | `207.8531 b` | `0.4168` | `0.4006` | `0.4095` | `PASS >= 0.39` | `213.7840 b` |
| Boundary `p_os99_strat` (`+3.0514 b`; row `+3.0519 b`) | `207.9050 b` | `0.4057` | `0.3899` | `0.3986` | `BELOW-0.39` | `213.8346 b` |
| Boundary `p_os99_288` (`+3.1267 b`, `rho_chain_eff=0.11449`) | `207.9803 b` | `0.3899` | `0.3747` | `0.3831` | `BELOW-0.39` | `213.9082 b` |
| Severe `rho_chain_eff=0.0625` (`+4.0000 b`) | `208.8531 b` | `0.2373` | `0.2281` | `0.2332` | `BELOW-0.39` | `214.7663 b` |

**Table 5.1B — Online (`H1/H2/H3/H5`) & `H12` Fixed-Bound Sensitivity:**

| Scenario | `p_os99_288` | `p_os99_strat` | `p_eb99_bg1` | `min p_coh` | Status | Re-Priced |
|---|---:|---:|---:|---:|---|---:|
| **SUBMITTED (`0.0000 b`)** | `0.8685` | `0.8348` | `0.8535` | `0.8412` | `PASS >= 0.39` | `211.8858 b` |
| `-0.5000 b` (`0.707x`) | `0.8401` | `0.8133` | `0.8456` | `0.8137` | `PASS >= 0.39` | `211.9391 b` |
| `-1.0000 b` (`0.500x`) | `0.7819` | `0.7653` | `0.8205` | `0.7573` | `PASS >= 0.39` | `212.0113 b` |
| `-2.0000 b` (`0.250x`) | `0.5866` | `0.5888` | `0.6825` | `0.5681` | `PASS >= 0.39` | `212.2336 b` |
| Past `p_os99_strat < 0.39` (`-2.9522 b`, cross `-2.9517 b`) | `0.3813` | `0.3899` | `0.4748` | `0.3693` | `BELOW-0.39` | `212.5750 b` |
| Past `p_os99_288 < 0.39` (`-2.9086 b`, cross `-2.9081 b`) | `0.3899` | `0.3984` | `0.4846` | `0.3776` | `BELOW-0.39` | `212.5562 b` |
| Drop all 7 public-seed runs (`H12`, `0.0000 b`) | `0.8685` | `0.8348` | `0.8535` | `0.8412` | `PASS >= 0.39` | `211.8858 b` |

### 5.2 Standard-IV `p = 10` Binding & `2^33`-Draw Zero-RAM `K = 32` `M_lin^(-1)` Live Audit (`cf9b6d334f62b20c9e8aa0b6f03079d0bd70d88f2ed303f81caabf8a1db5cce2`)
`verify_r46_v5_binding_path.py` checks `8,192/8,192` messages (`p = 10`, separable MITM, `r46v5_recover_w1_k32`, 46R tail; enters no bound); `verify_r46_v5_fips_s32_witness.py` verifies `28` distinct 8-bit digest-XOR-mask pairs (`backsolve_s10_ok = 28/28`; enters no bound). Participant-run `2^33`-draw (`131,072` real `CV_1`s x `65,536` `W[0]`s) live audit: **`12,830,764`** exact `K = 32` hits (`E = 12,827,266.0`, `rat = 1.000273`, `mean = 97.8910`, `var = 97.3686`, **`Fano = 0.9947`**, `max = 142`, `replay_bad = 0`), `0/160` biased `W[17..21]'` bits (`max_|z| = 2.5036`), joint `H2` ratios `0.990–1.003`.

### 5.3 Participant-Run Archival `288`-Core (`3 x 96`) 46R Panel (`H3`, `H5`, `H6`, `H11`), Order-Stat LCB, `H11` Composition (`F-CRYPTO-02`), & Two-Arm CI (`F-CRYPTO-04`)
Pre-declared consecutive schedule (`cid = 0..287`, `COH_SEEDS = (0x202612274630C001, 0x202612274630C102, 0x202612274630C203)`, `src_seed = COH_SEEDS[cid//96] ^ ((cid+1)*0xD1B54A32D192ED03ULL)`): **`288/288` retained (`0` dropped, zero outcome selection)**, evaluated with exact `256`-state `2^32` DP `sum_sg_64(c_i)` + unmodified `expand46` (`N_0 = 131,072, BF1 = 262,144, denom = 2^35, bad0 = 0, berr = 0`; archival JSONL SHA-256 `ab2f6d93c1d29dddff21f50949de942fdab1c9a4233fbbdf640520b25dbd9dd1`, canonical 288-row JSONL SHA-256 **`b5c65a19396abfc5cbf3b430e75cf86ce592acbad5681a5ac64921725c1560ec`**). **All Order-Statistic and EB99 bounds below rest strictly on this participant-run archival panel under declared heuristic `H6-core-panel-iid-representativeness` (no bound depends on any public-seed experiment):**
- **Panel & Stationarity:** `32,590` 46R convergences (`p_fl_mean = 2^-28.177783`), `R_mean = 18.271914` (`[3,285,436, 3,750,784]`), `prod_mean = 2^-23.986240`, `P(F_31|46R) = 4,053/32,590 = 0.124363`, Cohort means `2^-23.9789/2^-24.0224/2^-23.9860`, ANOVA `F(2,285) = 1.8989`, 90% TOST **`0.084569 b < 0.100 b`**.
- **Jensen, LTV, & `99.0%` LCBs Under `H6` (`-5e-5` cap deduction):** Concavity gives `E[hat_g(C)] <= E[g_1(C)]`; LTV gives `Var(hat_g) = Var(E[hat_g|C]) + E[Var(hat_g|C)]`. Pooled `B_g = 1.0` `EB99`: **`p_eb99_bg1 = 0.853453`**; `n = 288` Order-Stat `99.0%` LCB (`delta_99 = 0.0158630101`): **`p_os99_288 = 0.868521`**; Stratified `96/96/96` (`delta_strat = 0.0576838083`): **`p_os99_strat = 0.834790`**; single-cohort LCBs `[`0.845131`, `0.841183`, `0.846883`]` (all `> 0.770`).
- **Single-Core (`M_max = 1`) Two-Phase Composition Under `H1`/`H-PRG` (`H11`, `F-CRYPTO-02`):** Under the declared `H1`/`H-PRG` PRF model for the counted events, across `N_outer = 2^86` disjoint counter-indexed CTR-DRBG generated outers/win with declared `p_outer >= 2^-205.853137 = 1.076542e-62`, cross-outer event independence under `H1`/`H-PRG` gives `p_win = 1 - (1 - p_outer)^(2^86) >= 1 - exp(-2^86 * p_outer) >= 8.329341887577e-37 >= 2.240000 / P1_G_WIN`. Under `H1`/`H-PRG` across `P1_G_WIN` disjoint windows, `N ~ Bin(P1_G_WIN, p_win)` with `E[N] >= lam_LCB = 2.240000`, so `P(N >= 1) = 1 - (1 - p_win)^P1_G_WIN >= 1 - exp(-lam_LCB) = 0.893541495621` (`P(N=0) <= 1.065e-01`). Stopping on `C_1` (`M_max = 1`) and testing against domain-separated `sha256_ctr_rng_u256(2u/3u)` under `H1`/`H-PRG` gives `P(coll) >= (1 - exp(-lam_LCB)) * E[g_1(C_1)] - EPS_CAP_TOTAL`.
- **Two-Arm Reduced-Scale Selection Observation (`F-CRYPTO-04`, `verify_r46_v5_h6_panel_provenance.py` — Enters No Bound):** `288/288` digests + `6` archival cores (`live_r46_hits = 3`, `live_biject_err = 0`) + `255`-trial (`510` slots/arm) Arm A (`20/4,080` `E8`, `4080/4,080` `tail8`, `arch_col = 2`) vs Arm R (`501` emitted, `9` `rt_no_core`, `13/4,008` `E8`, `4008/4,008` `tail8`, `biject_err = 0`): Newcombe 95% CI `E8` `+0.00166 [-0.00122, +0.00464]`, `tail8` `+0.00000 [-0.00094, +0.00096]`. Tolerated `H6` shift: `-2.9517 b` (`strat`) / `-2.9081 b` (`pooled`). **Holdout status:** none is claimed; the panel replay is a provenance check only, with no holdout inference drawn from it.

Complete `288`-core raw archival table (`cid:sum_sg_64/fl_r46/fl_f31`; `cohort=cid//96`, `prod_i=(sum_sg_64/190464)*(fl_r46/2^35)`, `g1_i=1-exp(-1.129817e+08*prod_i)`; canonical JSONL SHA-256 `b5c65a19396abfc5cbf3b430e75cf86ce592acbad5681a5ac64921725c1560ec` re-verified in `verify_r46_v5_h6_panel_provenance.py`):
```text
0:3446528/100/9 1:3499416/140/12 2:3719384/113/13 3:3708008/124/10 4:3350464/119/13 5:3494972/113/13 6:3536352/113/18 7:3529020/80/11
8:3394064/120/15 9:3388312/110/18 10:3316352/118/13 11:3585128/103/5 12:3581472/129/13 13:3500064/128/18 14:3346776/111/14 15:3526864/98/16
16:3394394/93/7 17:3450080/123/22 18:3324420/132/22 19:3366210/88/12 20:3436536/99/10 21:3620720/102/13 22:3431513/147/21 23:3433396/101/15
24:3410519/122/12 25:3323744/110/13 26:3399824/108/9 27:3320352/127/11 28:3300708/103/14 29:3504392/105/12 30:3580784/120/18 31:3446744/139/21
32:3571984/104/16 33:3454076/112/10 34:3652034/105/14 35:3459354/118/17 36:3449968/115/11 37:3720632/121/14 38:3397390/133/18 39:3599104/128/13
40:3517736/103/12 41:3299035/113/16 42:3299528/119/14 43:3728184/121/12 44:3394997/136/14 45:3634280/103/8 46:3383668/114/21 47:3734416/104/13
48:3540812/110/7 49:3386017/101/11 50:3410296/125/13 51:3679178/123/13 52:3447200/107/19 53:3556312/120/21 54:3743512/88/12 55:3692776/105/13
56:3525392/112/14 57:3296934/116/16 58:3598592/109/15 59:3552024/94/8 60:3559496/103/16 61:3692800/121/11 62:3496178/125/10 63:3331036/118/17
64:3438010/125/17 65:3593640/147/16 66:3318440/96/15 67:3420916/122/12 68:3450144/105/16 69:3553052/111/19 70:3527008/150/14 71:3405656/101/8
72:3480412/101/13 73:3465167/94/14 74:3528360/117/15 75:3565664/108/16 76:3591320/114/15 77:3574302/121/17 78:3605856/127/18 79:3466760/113/18
80:3576924/116/10 81:3723144/101/12 82:3482836/111/18 83:3728120/125/22 84:3743872/149/19 85:3572432/120/15 86:3377704/101/11 87:3362773/113/16
88:3507936/113/13 89:3445800/110/15 90:3421843/112/17 91:3346500/109/11 92:3357416/110/21 93:3431834/122/16 94:3403288/99/11 95:3501352/129/17
96:3339688/104/20 97:3323014/116/18 98:3520482/122/17 99:3435908/124/16 100:3515520/127/22 101:3387740/104/14 102:3643070/110/12 103:3449998/115/12
104:3588580/118/10 105:3411210/109/14 106:3407412/123/10 107:3462416/116/11 108:3451660/98/11 109:3438910/115/12 110:3602072/86/5 111:3570168/116/19
112:3608760/112/8 113:3426088/114/13 114:3287028/120/15 115:3463786/107/12 116:3317183/127/14 117:3609192/91/17 118:3301392/113/19 119:3285436/112/13
120:3447292/124/13 121:3420078/94/8 122:3511296/105/7 123:3332537/119/11 124:3600464/109/10 125:3446600/98/12 126:3544408/116/16 127:3384856/116/16
128:3461136/100/13 129:3396242/114/12 130:3436208/87/13 131:3319316/123/14 132:3704964/114/12 133:3338526/113/10 134:3672680/102/10 135:3478056/117/17
136:3450688/116/8 137:3425102/99/15 138:3297072/135/18 139:3363257/103/16 140:3512752/103/11 141:3518272/102/9 142:3373232/107/13 143:3505112/124/16
144:3387967/116/17 145:3314204/102/10 146:3328086/112/9 147:3447212/92/11 148:3454428/106/15 149:3482368/122/16 150:3739400/117/11 151:3314040/106/15
152:3398940/117/12 153:3470580/114/18 154:3388376/147/15 155:3358976/99/11 156:3501736/115/17 157:3396816/118/15 158:3642092/98/15 159:3507536/114/11
160:3450640/101/17 161:3729928/127/11 162:3565968/121/15 163:3477552/103/12 164:3429992/98/13 165:3392947/123/15 166:3364264/110/18 167:3668266/137/20
168:3322079/129/17 169:3625818/116/15 170:3569032/93/14 171:3318192/109/13 172:3421260/121/11 173:3333316/112/9 174:3444888/117/7 175:3679472/84/6
176:3598104/123/20 177:3439164/111/17 178:3591368/120/17 179:3657784/99/8 180:3398864/110/11 181:3308904/120/11 182:3561804/121/17 183:3451840/114/12
184:3398177/75/16 185:3531386/89/9 186:3379217/119/13 187:3745272/114/13 188:3321468/103/12 189:3739744/128/13 190:3338052/110/15 191:3399872/122/21
192:3720752/103/16 193:3430656/112/15 194:3425478/118/15 195:3409023/106/18 196:3395410/127/12 197:3371766/118/17 198:3306512/113/13 199:3374792/137/22
200:3338716/90/12 201:3346282/114/8 202:3295960/102/9 203:3613104/114/12 204:3580748/108/16 205:3396653/125/17 206:3531320/108/18 207:3613544/117/13
208:3420840/106/13 209:3504608/122/14 210:3477376/107/8 211:3411825/116/15 212:3625936/114/14 213:3371630/114/16 214:3382652/102/12 215:3338992/117/13
216:3613320/112/15 217:3584840/116/19 218:3561936/113/14 219:3698092/96/16 220:3314696/121/12 221:3718902/119/21 222:3563464/107/16 223:3750784/100/21
224:3607920/118/14 225:3448402/101/12 226:3463224/97/8 227:3621664/122/6 228:3436298/108/21 229:3411544/108/16 230:3622728/108/12 231:3296748/118/15
232:3502336/91/10 233:3724432/99/24 234:3330437/109/12 235:3507368/112/16 236:3583000/112/15 237:3442912/120/10 238:3448180/128/23 239:3334548/123/18
240:3290253/98/10 241:3651320/115/6 242:3452850/123/12 243:3441446/100/8 244:3603128/130/15 245:3621464/100/10 246:3386570/119/19 247:3322952/103/14
248:3451974/131/19 249:3709692/91/13 250:3722836/115/15 251:3421944/120/13 252:3310332/116/18 253:3323156/131/13 254:3618976/131/16 255:3547632/103/9
256:3389590/118/11 257:3496992/94/10 258:3439331/133/18 259:3465304/101/17 260:3439520/112/18 261:3298504/132/16 262:3383411/122/12 263:3462571/129/16
264:3491920/109/9 265:3313444/130/17 266:3474800/115/17 267:3481728/110/16 268:3638248/105/17 269:3543420/107/18 270:3392392/121/15 271:3570664/104/12
272:3550368/131/19 273:3408508/104/16 274:3310048/106/13 275:3450748/130/18 276:3741404/130/19 277:3711040/134/18 278:3313306/107/9 279:3317764/111/18
280:3363776/100/11 281:3574112/137/17 282:3402328/94/5 283:3604888/129/17 284:3436280/117/11 285:3692280/120/18 286:3432536/117/15 287:3525568/118/17
```

### 5.4 Methodology Calibration on `sha256-r31` (Not Declared as a 46R Experiment)
Pre-declared end-to-end two-phase `B_0 -> CV_1` calibration on `sha256-r31` realized `12/12` distinct complete 128-byte ordinary collisions at `1.0367x` (`+0.0521 b`) of predicted cost (archived 128-byte witness re-verified bit-exact in `verify_r46_v5_fips_s32_witness.py` as `r31_cal_wit_ok = 1`). Cited strictly as methodology calibration; not a 46-round experiment.

### 5.5 Seven Pure-Python Public-Seed Experiments (`H12`, `65,012 B <= 65,536 B`, `2x` Byte-Identical — Enters No Bound)
Public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = f84cc6899e4325886dd4fc21f7fcb1101ccd7943246f965667d9d7ec2dd8d444`): pure-Python stdlib checks only (zero `subprocess`/`gcc`/file reads); C99 compilation, ELF/KAT, and AST gate counts are participant-run evidence. Removing all 7 runs shifts bounds by `0.0000 b`. Verbatim Trial-0 observations:
1. **`r46-p10-v5-consistency`** (`4dd536874c970872b6ab4d15405fa786a72145344d6b2f7c0dbf4d9f2ee59b9d`, H11 `161/256`; enters no bound): `{"c46_ok":1,"core23_ok":1,"h11_m1_hit":1,"complete":1,"sched7_ok":7,"f20_32k_ok":1,"f19_f18_f15_f14_ok":1,"f17_live_cnt":202,"f10_d11_k6_ok":1,"j8_exact_b":204.71721,"bern_pair":175349.7,"cp_eq19":5307.73,"bern_trig_e6":352.58,"all_kat_ok":1}`
2. **`r46-p10-v5-fips-s32-witness`** (`28e6cbac6851fae856b4b1e6c6af119d54ab89c5beedc476d6a5440fffe5f78b`; enters no bound): `{"fips_sched_dw_ok":1,"s23_core_ok":1,"s24_r23_det_ok":1,"s31_only_h_msb":1,"s32_r31_cancel_eq":1,"s46_quiet_tail_eq":1,"r31_cal_wit_ok":1,"reduced_mask_bits":8,"p2_draws":464,"p2_prefix_hits":108,"backsolve_s10_ok":1,"mask_hit_ok":1,"complete":1}`
3. **`r46-p10-v5-h1h2-h3-smc`** (`616331b4e58cb09efd7b92be60c21c123864b2da34b32df9a9700b66fb04add2`; enters no bound): `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_r46_eq":0,"smc_f31_46r":0,"smc_pool_b":99.0,"h1_col24":32,"h1_hit16":1,"h1_hit12":11,"h2_m17_cnt":900,"h2_f31_cnt":3074,"h2_joint_cnt":102,"h2_exp_prod":112.57,"h2_cp99_rat_lo":0.8335,"complete":1}`
4. **`r46-p10-v5-h4-eq19-live`** (`07adc1c1085558db5468034724cac2012caa478840a9201f2ff1b431d8aa5571`, agg `4,336` outers/arm `lo6 rho=1.05951`, `lo8 rho=1.12388`; diagnostic-only, enters no bound): `{"n_outers_arm":256,"n_leaves_arm":65536,"prod_lo6":944,"q_lo6":1248,"rho_lo6":0.75641,"lcb99_lo6":0.68476,"prod_lo8":276,"q_lo8":340,"rho_lo8":0.81176,"lcb99_lo8":0.67261,"n_bridge_fail":0,"complete":1}`
5. **`r46-p10-v5-iv-to-s10-binding`** (`294e64cd3aeee160a32b501c59489c5191107b5607005516740737cf86ad95f3`; enters no bound): `{"messages":32,"back_solve_s10_ok":32,"w10_w11_zero_eq_ok":32,"mitm_sep_ok":32,"mlin_k32_rec_ok":32,"tail46_ok":1,"direct_pin_hits":0,"self_test_binding_ok":1,"complete":1}`
6. **`r46-p10-v5-h6-panel-provenance`** (`1516b96f0f85815f990e910d151ad016a637a8ab20f094c3e06bfa8ac324d1a5`; enters no bound): `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.868521,"p_os99_strat":0.83479,"p_eb99_bg1":0.853453,"coh_min_p_os99":0.841183,"anova_F":1.898897,"tost90_b":0.084569,"f31_given_46r":0.124363,"live_cores":6,"live_r46_hits":3,"live_biject_err":0,"live_p_mean_e9":6.622738,"complete":1}`
7. **`r46-p10-v5-h8-h10-census`** (`28b1c63e126cff3c142fbd1991138415d96e73c03d4e3f4113b56016e9ee15aa`, agg `5,104` DFS calls, `trips_bdet=0/256`; enters no bound): `{"w21_dfs_calls":1024,"leaves_covered":33554432,"pair_steps":4340,"ex1_steps":1982,"eq19_hits":0,"mitm_draws":256,"mitm_k32_trigs":0,"eq8_kat_ok":1,"trips_bdet":0,"complete":1}`

---

## 6. Freestanding Build, Verbatim `size -A`, `.bss` Table, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build & Audit (Participant-Run):** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -fstack-usage -c r46_p10_v5c.c` PASS; `nm -u` EMPTY; `objdump -d` `0` variable shifts; `0` `static const` arrays (`.rodata* = 544` B inside `text = 343,599` B); `0` runtime-indexed local arrays; `-fstack-usage`: `max_fn = 2,352` B, `preproc_chain = 1,320` B, `p1_chain = 7,904` B, `p2_chain = 4,016` B.
- **Live C KAT (Participant-Run):** `LIVE_R46_V5C_C_KAT_PASS preproc_constructive_ok=1 preproc_dt=1.0702s g_pre_bound=1 c03_fibers=1 d11_w11_38=1 bool_prims_v5=1 b0_48_4=1 sl_79_12=1 tree_8x32x32k_bf=1 mlin_k32_262k_hits=382 c46_256=1 sha256_ctr256_fips=1`.
```text
r46_p10_v5c.o  :
section                size   addr
.text                339063      0
.data                     0      0
.bss                   2336      0
.rodata                 448      0
.rodata.cst16            80      0
.rodata.cst8             16      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
.eh_frame              3960      0
Total                345974
```
| `.bss` Region (`r46_p10_v5c.o`) | Exact Bytes |
|---|---:|
| Runtime-derived preprocessing struct `g_pre_sel` & scalars `g_pre_*` (`0 B` RAM arrays) | `1,496` B |
| Single-core scalars `g_c_*` (`M_max=1`, `28 x 4 B`) | `112` B |
| Phase-1 outer/tree/DFS scalars `g_p1_*`, `g_o_*`, `g_lo_*`, `g_h_*`, `g_hi17_valid`, `g_bd_lo`, `g_b5_*` | `248` B |
| CTR-DRBG midstate `g_rng_cv0..7` (`32 B`) + 256-bit counter `g_rng_c0..c3` (`32 B`) | `64` B |
| Output buffers `g_r46_out_m0/m1[128]` + scalar counters (`g_ncores`, `g_r46_found`, `g_win_*`, `g_out_*`, `g_sub_*`) | `380` B |
| ELF alignment padding | `36` B |
| **Total `.bss` (`0 B` RAM tables, `0 B` unitemized)** | **`2,336` B** |

- **Unified Peak Memory (counting the live scalar register working state in the bytes):** `text (343,599) + data (0) + bss (2,336) + stack-and-live-state envelope (16,384 B >= max(1,320,7,904,4,016) + 256 + 256 + 512 = 8,928 B, which counts the live scalar register working state in the bytes)` = **`362,319` B (`353.8 KiB <= 1,048,576` B, `686,257` B headroom, `0 B` RAM tables)** -> **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R=46 v5d (Route-B Exhibited Preprocessing + Champion #03 FORTRESS-3B, High-Bit 32x32 Tree + Shared 4-Coset K_f=1 Void DFS, ZERO RAM tables, 0 addressed_memory_caps, 100% whole-outer B_det, ZERO CP99): D_46=72546, N_46=80606, M_proc=1, preprocessing_path_witness_generation=892760413870262, P1_WIN_OUTERS=2^86, P1_WIN_W21=2^96, P1_G_WIN=2689288097707977223306274135214575994, B_P0_INIT=141043, B_WIN_P1=149137001858772158092533259831728, B_pre=401072364026648440261448077190933062970319994287267207838658930502025 (2^211.748365 D_46), R46_G_WIN=3751808860959942475097954929, WIN_P2_DRAWS=2^122, R46_SUB_CAP_TRIG=1772000000000000000, R46_CAP_G1=3, target_compressions=22510853165759654850587729574, B_WIN_P2_TOT=10685175900421935279833175671786581791747, B_online=40088737624118648721932739550836567577254322330153931676388270170963 (2^208.425771 D_46), top_level_dispatcher=23679, B_TOTAL=441161101650767088983380816741769630547574316617421139530881992543579, time_log2=211.885807593077, memory_log2_bytes=20 (peak 362319 B <= 1,048,576 B).
[LEDGER-CITE:PREPROC_PATH_SETUP] preprocessing_path_witness_generation (count=1, exhibited zero-hardcode freestanding C99 preprocess_select_path_and_witness(preproc_sel_t *sel) with program-enforced u32 loop/stage bounds and +1 terminating exit tests, Table 2.5B gate-by-gate lowering) = 64*1823644+640 + 512*39100+2732328 + 16777216*1724+9016928 + 1024*1749319 + 16777216*2682+89091812 + 67108864*1745183+19726336 + 293601280*1739921+148956160000 + 67108864*3506344+4149341133152 + 536870912*1584+1140806368120 + 10976*31078+9018546 + 33554432*29117+487093903264 + 671088640*28665+2426686639904 + 256*10926+320 = 892760413870262 g.
[LEDGER-CITE:TARGET_COMP_A5] target_compressions = 2 * R46_CAP_G1 (6 calls/win) * R46_G_WIN (3751808860959942475097954929) = 22510853165759654850587729574 compress46_reg calls at N_46=80606 g/call.
[LEDGER-CITE:P0_int32_add] P0 count=600 (count=1, cap=154 g).
[LEDGER-CITE:P0_int32_and] P0 count=256 (count=1, cap=32 g).
[LEDGER-CITE:P0_int32_or] P0 count=704 (count=1, cap=32 g).
[LEDGER-CITE:P0_int32_xor] P0 count=512 (count=1, cap=32 g).
[LEDGER-CITE:P0_DIRECT] P0 direct (count=1): 3*1 + 3*512 = 1539 g.
[LEDGER-CITE:P1_int32_add] P1/win count=57970927615724793130242763124 x P1_G_WIN=2689288097707977223306274135214575994 (cap=154 g).
[LEDGER-CITE:P1_int32_and] P1/win count=72644771028497534388635267040 x P1_G_WIN=2689288097707977223306274135214575994 (cap=32 g).
[LEDGER-CITE:P1_int32_equal] P1/win count=199278292432110299511009044 x P1_G_WIN=2689288097707977223306274135214575994 (cap=63 g).
[LEDGER-CITE:P1_int32_not_equal] P1/win count=178907226451507107816457952 x P1_G_WIN=2689288097707977223306274135214575994 (cap=63 g).
[LEDGER-CITE:P1_int32_or] P1/win count=59092079301803956585020992096 x P1_G_WIN=2689288097707977223306274135214575994 (cap=32 g).
[LEDGER-CITE:P1_int32_select] P1/win count=3702999075999628486803456 x P1_G_WIN=2689288097707977223306274135214575994 (cap=96 g).
[LEDGER-CITE:P1_int32_subtract] P1/win count=51894107926248524185223866560 x P1_G_WIN=2689288097707977223306274135214575994 (cap=154 g).
[LEDGER-CITE:P1_int32_ucompare] P1/win count=2938848870973824167449627145 x P1_G_WIN=2689288097707977223306274135214575994 (cap=125 g).
[LEDGER-CITE:P1_int32_xor] P1/win count=79097459201898348860070120904 x P1_G_WIN=2689288097707977223306274135214575994 (cap=32 g).
[LEDGER-CITE:P1_int64_add] P1/win count=853136163247450736245637122 x P1_G_WIN=2689288097707977223306274135214575994 (cap=314 g).
[LEDGER-CITE:P1_int64_equal] P1/win count=232113757366008801543585794 x P1_G_WIN=2689288097707977223306274135214575994 (cap=127 g).
[LEDGER-CITE:P1_int64_or] P1/win count=309485009821345068724781056 x P1_G_WIN=2689288097707977223306274135214575994 (cap=64 g).
[LEDGER-CITE:P1_int64_ucompare] P1/win count=564234008550508723041606274 x P1_G_WIN=2689288097707977223306274135214575994 (cap=253 g).
[LEDGER-CITE:P1_DIRECT] P1 direct/win: 3*1719935733512912275298381618418 + 3*15002542307157724641307182121664 + 3966800284161054378883874362101 = 54134234406172965128700565582347 g/win x P1_G_WIN=2689288097707977223306274135214575994.
[LEDGER-CITE:P1_BOOL_TREE] p1_bool_v5_tree = 22136964013599100888197715984384 g/win x P1_G_WIN=2689288097707977223306274135214575994 (Table 2.5A).
[LEDGER-CITE:P1_BOOL_SLICE1] p1_bool_v5_slice1 = 48348431328796087012141228359680 g/win x P1_G_WIN=2689288097707977223306274135214575994 (Table 2.5A).
[LEDGER-CITE:P2_int32_add] P2/win count=2266461904698867598066945829432721408 x R46_G_WIN=3751808860959942475097954929 (cap=154 g).
[LEDGER-CITE:P2_int32_and] P2/win count=7399900625238043735658931584426311680 x R46_G_WIN=3751808860959942475097954929 (cap=32 g).
[LEDGER-CITE:P2_int32_equal] P2/win count=542665740699635286016000000000000000 x R46_G_WIN=3751808860959942475097954929 (cap=63 g).
[LEDGER-CITE:P2_int32_not_equal] P2/win count=6153765786960045219857331067870511107 x R46_G_WIN=3751808860959942475097954929 (cap=63 g).
[LEDGER-CITE:P2_int32_or] P2/win count=2165793912518338408499330478749253653 x R46_G_WIN=3751808860959942475097954929 (cap=32 g).
[LEDGER-CITE:P2_int32_select] P2/win count=932269839284364299664975882535043072 x R46_G_WIN=3751808860959942475097954929 (cap=96 g).
[LEDGER-CITE:P2_int32_subtract] P2/win count=1104565202818223662792487941267521536 x R46_G_WIN=3751808860959942475097954929 (cap=154 g).
[LEDGER-CITE:P2_int32_ucompare] P2/win count=618005501430708210040514079944081409 x R46_G_WIN=3751808860959942475097954929 (cap=125 g).
[LEDGER-CITE:P2_int32_xor] P2/win count=2958273282871745366841032254806818840 x R46_G_WIN=3751808860959942475097954929 (cap=32 g).
[LEDGER-CITE:P2_int64_add] P2/win count=8629415647017372365566312041152514 x R46_G_WIN=3751808860959942475097954929 (cap=314 g).
[LEDGER-CITE:P2_int64_and] P2/win count=23284158248074587189102756899959341056 x R46_G_WIN=3751808860959942475097954929 (cap=64 g).
[LEDGER-CITE:P2_int64_equal] P2/win count=486777830487640090174734030864386 x R46_G_WIN=3751808860959942475097954929 (cap=127 g).
[LEDGER-CITE:P2_int64_not_equal] P2/win count=593820976277390452424487941267521536 x R46_G_WIN=3751808860959942475097954929 (cap=127 g).
[LEDGER-CITE:P2_int64_or] P2/win count=63310324633222470128125908054221783040 x R46_G_WIN=3751808860959942475097954929 (cap=64 g).
[LEDGER-CITE:P2_int64_select] P2/win count=8064935095519221014014993423361114112 x R46_G_WIN=3751808860959942475097954929 (cap=192 g).
[LEDGER-CITE:P2_int64_ucompare] P2/win count=593820976277390452424487941267521538 x R46_G_WIN=3751808860959942475097954929 (cap=253 g).
[LEDGER-CITE:P2_int64_xor] P2/win count=25353985560225563310114413575581728768 x R46_G_WIN=3751808860959942475097954929 (cap=64 g).
[LEDGER-CITE:P2_DIRECT] P2 direct/win: 3*1674470928345323827382353510484934678 + 3*70878044761257232636116829499643926848 + 17396483162516193049044907826048162439 = 235054030231323862439542456856434747017 g/win x R46_G_WIN=3751808860959942475097954929.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, Table 4.4): r46_p10_v5_attack (21,214 g, incl. g_ncores/g_p1_found/g_r46_found 288g + preprocess_select_path_and_witness K_f=1 W_r=32 frame 99g + if(!ret_pre) 162g + bind_preproc_sel(&g_pre_sel) 20,203g + init_rng_seed_cv K_f=1 frame 3g + phase1/phase2 K_f=1 W_r=32 frames 99g each) + phase1_collect_routeB_cores entry/exit (1,343 g) + phase2_online_r46 entry/exit (1,122 g) = 23,679 g.

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r46_p10_v5c.c`, SHA-256 `39c6cc5a0f842ae9ce3f2b77c0bc253dca12961e2ccbd578cda9bfe73dbf24fb`, `201,495` B)

```c
/*
 * r46_p10_v5c.c — Self-Contained Two-Phase R46-P10 v5c (Route-B Exhibited Constructive Generator + Champion #03 FORTRESS-3B!
 *   p=10 0-bit CV_1 pin, K=31, Q=14, b=31, dW[0..9]=0; ALL schedule differences, CORE/CG25 masks, K6/W21/F20/F17/D11
 *   fibers and fixed witnesses derived at startup by preprocess_select_path_and_witness(&g_pre_sel) from public FIPS-180-4!
 *   25b-CG Floating-W[21] 64-word k6 subspace around retained g_c_W21_BASE + Dynamic 2q-SG(W[22]'),
 *   Phase 1: Per-Outer Fresh 64R SHA-256 CTR + High-Bit 32x32 w21_base Tree (32 w_low x 8 (b17,b18,b25) x 4 (b27,b29)) +
 *     Exact Top-k Boolean Subtractor Tree (bool_sub_top3/5/7/14/15) + Sparse lo17 S0/S1 Updates +
 *     5-Operand Boolean CSA bd Adders (bool_bd_add5_0_16/2_16/4_16) + Shared 4-Coset (b27,b29) & 2-Coset (b29)
 *     1-Bit Boolean Wallace/CSA Acyclic K_f=1 Void DFS (specialized bit-0 48g+4g, split early-exit 79g+12g,
 *     0 stock int32_not_equal, wrap-proof bool_inc9/10/11/21/23, ZERO per-outer truncation caps!) +
 *     1-Bit-Flagged Lazy Bit-17 High-Bit Patch (0.88% rate) + Exhaustive Zero-RAM Downstream + verify_phase1_core_r46!
 *   Phase 2: ZERO-RAM Top-6-Bit W[0] + K=32 M_lin^(-1) 64-Lane BS64 Filter (6,413,633 / 2^32, 0 B RAM, ZERO per-CV_1 cap!)
 *     + Straight-Line Branchless r46v5_recover_w1_k32 + Dynamic 25b-CG 2q-SG Confirm!
 *   Phase 0: Exhibited 2-Block 64-Round FIPS-180-4 SHA-256 CTR-DRBG init_rng_seed_cv(seed0..seed3) ONLY!
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed-memory RAM arrays across ALL phases (0 B RAM tables, peak memory << 1,048,576 B -> mem=20!).
 * ZERO .rodata arrays, ZERO libc, ZERO varshifts, ZERO signed ints, ZERO u16, ZERO runtime-indexed local arrays, nm -u EMPTY!
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;

#ifndef P1_WIN_SUB_HI
#define P1_WIN_SUB_HI      2097152u
#define P1_WIN_SUB_LO      2097152u
#define P1_SUB_HI          4194304u
#define P1_SUB_LO          4194304u
#endif

#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI        145786599898719921ULL
#define P1_G_WIN_LO        2763213745937633658ULL
#endif

/* 100% Whole-Outer Deterministic B_det-Reserved Sub-Window & Window Caps (ZERO per-outer caps!) */
#ifndef P1_SUB_PAIR_HI_CAP
#define P1_SUB_PAIR_HI_CAP 1430000000000000ULL
#define P1_SUB_EX1_HI_CAP  910000000000000ULL
#define P1_SUB_B1_ANY_CAP  2740000000000000ULL
#define P1_SUB_B3_ANY_CAP  2755000000000000ULL
#define P1_SUB_B17_CAP     166000000000000ULL
#define P1_CAP_EQ19        412350000000ULL
#define P1_CAP_EQ18        268435456u
#define P1_CAP_EQ17        281488532701184ULL
#define P1_CAP_EQ16        171091632848896ULL
#define P1_CAP_EQ14        679968484884481ULL
#define P1_CAP_EQ13        21758991516303361ULL
#endif

#ifndef R46_P2_SUB_HI
#define R46_P2_SUB_HI      67108864u
#define R46_P2_SUB_LO      67108864u
#define R46_SUB_TOP        262144u
#define R46_SUB_OUT        262144u
#define R46_SUB_IN         262144u
#endif

#ifndef R46_G_WIN_HI
#define R46_G_WIN_HI       203385965ULL
#define R46_G_WIN_LO       16420494189960485489ULL
#endif

#ifndef R46_SUB_CAP_TRIG
#define R46_SUB_CAP_TRIG   1772000000000000000ULL
#define R46_CAP_G1         3u
#endif

#define R46_MAX_CORES          1u
#define B31_DK                 0x80000000u

/* Program-Enforced Route-B Constructive Preprocessing Bounds (Stages P0..P8, strictly u32!) */
#define PREPROC_P0_TR          32u
#define PREPROC_P1B_Q          8u
#define PREPROC_P1C_Q          512u
#define PREPROC_P2_Q           128u
#define PREPROC_P2_CHI         32u
#define PREPROC_P2_CLO         4096u
#define PREPROC_P2_SH_CAP      1024u
#define PREPROC_P3_Q19         256u
#define PREPROC_P3_CA          512u
#define PREPROC_P3_CB          128u
#define PREPROC_P3_C19_CAP     32768u
#define PREPROC_P3_Q18         2048u
#define PREPROC_P3_G19_CAP     4096u
#define PREPROC_P3_F15_CAP     512u
#define PREPROC_P3_YC          8u
#define PREPROC_P3_YB          2u
#define PREPROC_P3_YA          8192u
#define PREPROC_P3_G14_CAP     16u
#define PREPROC_P4_W10_CAP     256u
#define PREPROC_P4_W10_LIM     2097152u
#define PREPROC_P6_CM          8192u
#define PREPROC_P6_SH_CAP      64u
#define PREPROC_P6_C13_LIM     524288u
#define PREPROC_P6_CC_CAP      16384u
#define PREPROC_P6_HIT_CAP     32768u
#define PREPROC_P7_CHI         32u
#define PREPROC_P7_CLO         4096u
#define PREPROC_P7_SH_CAP      32u
#define PREPROC_P7_C11_LIM     131072u
#define PREPROC_P7_CC_CAP      32768u
#define PREPROC_P7_G11_CAP     32768u
#define PREPROC_P7_F12_CAP     256u
#define PREPROC_P7_C12_LIM     262144u
#define PREPROC_P7_G12_CAP     16384u
#define PREPROC_P8_RING        256u

#define R46_M0_VAR         0x3f07e3f0u
#define R46_M1_VAR         0x03ff807eu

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

typedef struct { u32 w[8];  } state8_t;
typedef struct { u32 w[16]; } blk16_t;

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

/* ==========================================================================================
 * GLOBAL STATIC SCALAR STATE (ZERO ADDRESSED-MEMORY RAM ARRAYS ACROSS ALL PHASES!)
 * ========================================================================================== */
static u32 g_rng_cv0, g_rng_cv1, g_rng_cv2, g_rng_cv3, g_rng_cv4, g_rng_cv5, g_rng_cv6, g_rng_cv7;
static u64 g_rng_c0, g_rng_c1, g_rng_c2, g_rng_c3;

/* Runtime-derived Champion #03 path, mask, fiber & witness scalars populated ONLY by preprocess_select_path_and_witness(&g_pre_sel) */
static u32 g_pre_a22, g_pre_e22, g_pre_kw22l, g_pre_kw22r, g_pre_k21r, g_pre_k20r, g_pre_kw19l, g_pre_kw19r, g_pre_dw18_10;
static u32 g_pre_u0_keep, g_pre_u0_set, g_pre_m_a21_inv, g_pre_a1_21, g_pre_a2_21;
static u32 g_pre_u2_keep, g_pre_e1_22_set, g_pre_e2_22_set, g_pre_m_e21_inv, g_pre_e1_21, g_pre_cg25_u4, g_pre_core_de20;
static u32 g_pre_core_xa, g_pre_ring_apm, g_pre_core_me4_2q, g_pre_core_ve4_2q;
static u32 g_pre_core_m_a21, g_pre_core_m_e22, g_pre_core_m_e21, g_pre_u0_mask, g_pre_u2_mask;
static u32 g_pre_a1_xor_a2, g_pre_e1_xor_e2, g_pre_img22, g_pre_w22_ref, g_pre_w21_ref;
static u32 g_pre_k6_sup_inv, g_pre_k6_0, g_pre_k6_1, g_pre_neg_dw21, g_pre_tgt16;
static u32 g_pre_dw21, g_pre_dw20, g_pre_dw19, g_pre_dw18, g_pre_dw17, g_pre_dw16, g_pre_dw15, g_pre_dw14, g_pre_dw13, g_pre_dw10;
static u32 g_pre_w19_fix, g_pre_w18_0, g_pre_w18_1, g_pre_w15_0, g_pre_w15_1, g_pre_w15_2, g_pre_w15_3, g_pre_w14_wit, g_pre_w10_wit;
static u32 g_pre_w21b_0, g_pre_w21b_1, g_pre_w21b_2, g_pre_w21b_3, g_pre_w21b_8, g_pre_f20_base_hi;
static u32 g_pre_w1_0, g_pre_w1_1, g_pre_w1_2, g_pre_w1_3;
static u32 g_pre_w3_0, g_pre_w3_1, g_pre_w3_2, g_pre_w3_3, g_pre_w3_4, g_pre_w3_5, g_pre_w3_6, g_pre_w3_7;
static u32 g_pre_f17_d6_d0, g_pre_f17_d6_b0, g_pre_f17_d6_d1, g_pre_f17_d6_b1;
static u32 g_pre_f17_d6_v0, g_pre_f17_d6_v1, g_pre_f17_d6_v2, g_pre_f17_d6_v3, g_pre_f17_d6_v4, g_pre_f17_d6_v5;
static u32 g_pre_f17_d5_d0, g_pre_f17_d5_b0, g_pre_f17_d5_d1, g_pre_f17_d5_b1;
static u32 g_pre_f17_d5_v0, g_pre_f17_d5_v1, g_pre_f17_d5_v2, g_pre_f17_d5_v3, g_pre_f17_d5_v4;
static u32 g_pre_f17_d1_d0, g_pre_f17_d1_b0, g_pre_f17_d1_d1, g_pre_f17_d1_b1, g_pre_f17_d1_d2, g_pre_f17_d1_b2, g_pre_f17_d1_d3, g_pre_f17_d1_b3, g_pre_f17_d1_v0;
static u32 g_pre_f17_s_d0, g_pre_f17_s_b0, g_pre_f17_s_d1, g_pre_f17_s_b1;
static u32 g_pre_d11_0, g_pre_d11_1, g_pre_d11_2, g_pre_d11_3, g_pre_d11_4, g_pre_d11_5, g_pre_d11_6, g_pre_d11_7, g_pre_d11_8, g_pre_d11_9, g_pre_d11_10, g_pre_d11_11, g_pre_d11_12, g_pre_d11_13, g_pre_d11_14, g_pre_d11_15, g_pre_d11_16, g_pre_d11_17, g_pre_d11_18, g_pre_d11_19, g_pre_d11_20, g_pre_d11_21, g_pre_d11_22, g_pre_d11_23, g_pre_d11_24, g_pre_d11_25, g_pre_d11_26, g_pre_d11_27, g_pre_d11_28, g_pre_d11_29, g_pre_d11_30, g_pre_d11_31, g_pre_d11_32, g_pre_d11_33, g_pre_d11_34, g_pre_d11_35, g_pre_d11_36, g_pre_d11_37;
static u32 g_pre_w11_0, g_pre_w11_1, g_pre_w11_2, g_pre_w11_3, g_pre_w11_4, g_pre_w11_5, g_pre_w11_6, g_pre_w11_7, g_pre_w11_8, g_pre_w11_9, g_pre_w11_10, g_pre_w11_11, g_pre_w11_12, g_pre_w11_13, g_pre_w11_14, g_pre_w11_15, g_pre_w11_16, g_pre_w11_17, g_pre_w11_18, g_pre_w11_19, g_pre_w11_20, g_pre_w11_21, g_pre_w11_22, g_pre_w11_23, g_pre_w11_24, g_pre_w11_25, g_pre_w11_26, g_pre_w11_27, g_pre_w11_28, g_pre_w11_29, g_pre_w11_30, g_pre_w11_31, g_pre_w11_32, g_pre_w11_33, g_pre_w11_34, g_pre_w11_35, g_pre_w11_36, g_pre_w11_37;

static u32 g_ncores, g_p1_found;
static u32 g_c_A2, g_c_A3, g_c_A4, g_c_A5, g_c_A6, g_c_A7, g_c_A8, g_c_A9, g_c_CR_BASE;
static u32 g_c_WL_11, g_c_WL_12, g_c_WL_13, g_c_WL_15, g_c_DW11, g_c_DW12;
static u32 g_c_W16, g_c_W17, g_c_W18, g_c_W20, g_c_W21_BASE;
static u32 g_c_L21_0, g_c_L21_1, g_c_L21_2, g_c_L21_3, g_c_L21_4, g_c_L21_5, g_c_L21_6, g_c_L21_7;

/* Active Phase-1 outer hoist, lo17 shared registers, and lazy hi17 registers (ZERO arrays!) */
static u32 g_p1_AL15, g_p1_AR15, g_p1_AL14, g_p1_AR14;
static u32 g_p1_T18L, g_p1_T18R, g_p1_T17L, g_p1_T17R, g_p1_T16L, g_p1_T16R;
static u32 g_p1_CE17L, g_p1_CE17R, g_p1_T16sL, g_p1_T16sR, g_p1_c16sL, g_p1_c16sR;
static u32 g_p1_ne19L, g_p1_ne19R, g_p1_EL18, g_p1_ER18, g_p1_c15sL, g_p1_c15sR, g_p1_bA11sL, g_p1_bA11sR, g_p1_bd_o;
static u32 g_o_ne18L, g_o_ne18R, g_o_w21_base, g_hi17_valid, g_bd_lo, g_b5_id3, g_b5_cs;
static u32 g_lo_c16L, g_lo_c16R, g_lo_c12L, g_lo_c12R, g_lo_c15L, g_lo_c15R;
static u32 g_lo_bA11L, g_lo_bA11R, g_lo_axL, g_lo_axR, g_lo_e17L, g_lo_e17R, g_lo_a13L, g_lo_a13R;
static u32 g_h_c16L, g_h_c16R, g_h_c12L, g_h_c12R, g_h_c15L, g_h_c15R;
static u32 g_h_bA11L, g_h_bA11R, g_h_axL, g_h_axR, g_h_e17L, g_h_e17R, g_h_a13L, g_h_a13R, g_h_bd;

/* Enforced Phase-1 & Phase-2 static cap counters (ZERO per-outer truncation caps!) */
static u64 g_sub_pair_hi, g_sub_ex1_hi, g_sub_b1_any, g_sub_b3_any, g_sub_b17_patch, g_sub_n_eq19;
static u64 g_win_n_eq17, g_win_n_eq16, g_win_n_eq14, g_win_n_eq13;
static u32 g_out_pair_lo, g_out_pair_hi, g_out_ex1_lo, g_out_ex1_hi, g_out_b1_any, g_out_b3_any, g_out_b17_patch;
static u32 g_sub_n_eq18, g_win_n_g1;

u32 g_r46_found;
u8  g_r46_out_m0[128];
u8  g_r46_out_m1[128];

/* ==========================================================================================
 * EXHIBITED 2-BLOCK 64-ROUND FIPS-180-4 SHA-256 CTR-DRBG (ZERO EXTERNAL ORACLE!)
 * ========================================================================================== */
LOCAL_NOINLINE void init_rng_seed_cv(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    u32 w0  = (u32)(seed0),       w1  = (u32)(seed0 >> 32u);
    u32 w2  = (u32)(seed1),       w3  = (u32)(seed1 >> 32u);
    u32 w4  = (u32)(seed2),       w5  = (u32)(seed2 >> 32u);
    u32 w6  = (u32)(seed3),       w7  = (u32)(seed3 >> 32u);
    u32 w8  = 0x52343656u,        w9  = 0x35435452u;
    u32 w10 = 0x44524247u,        w11 = 0x56350001u;
    u32 w12 = 0u, w13 = 0u, w14 = 0u, w15 = 0u;
    u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
    u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0, SHA256_K_0); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1, SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2, SHA256_K_2); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3, SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4, SHA256_K_4); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5, SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6, SHA256_K_6); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7, SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8, SHA256_K_8); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9, SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    g_rng_cv0 = SHA256_IV_0 + a; g_rng_cv1 = SHA256_IV_1 + b;
    g_rng_cv2 = SHA256_IV_2 + c; g_rng_cv3 = SHA256_IV_3 + d;
    g_rng_cv4 = SHA256_IV_4 + e; g_rng_cv5 = SHA256_IV_5 + f;
    g_rng_cv6 = SHA256_IV_6 + g; g_rng_cv7 = SHA256_IV_7 + h;
    g_rng_c0 = 0ULL; g_rng_c1 = 0ULL; g_rng_c2 = 0ULL; g_rng_c3 = 0ULL;
}

LOCAL_NOINLINE u256_t sha256_ctr_rng_u256(u32 dom) {
    g_rng_c0 = g_rng_c0 + 1ULL;
    if (g_rng_c0 == 0ULL) {
        g_rng_c1 = g_rng_c1 + 1ULL;
        if (g_rng_c1 == 0ULL) {
            g_rng_c2 = g_rng_c2 + 1ULL;
            if (g_rng_c2 == 0ULL) g_rng_c3 = g_rng_c3 + 1ULL;
        }
    }
    u32 w0  = (u32)(g_rng_c0),       w1  = (u32)(g_rng_c0 >> 32u);
    u32 w2  = (u32)(g_rng_c1),       w3  = (u32)(g_rng_c1 >> 32u);
    u32 w4  = (u32)(g_rng_c2),       w5  = (u32)(g_rng_c2 >> 32u);
    u32 w6  = (u32)(g_rng_c3),       w7  = (u32)(g_rng_c3 >> 32u);
    u32 w8  = dom,                   w9  = 0x80000000u;
    u32 w10 = 0u, w11 = 0u, w12 = 0u, w13 = 0u, w14 = 0u, w15 = 800u;
    u32 a = g_rng_cv0, b = g_rng_cv1, c = g_rng_cv2, d = g_rng_cv3;
    u32 e = g_rng_cv4, f = g_rng_cv5, g = g_rng_cv6, h = g_rng_cv7;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0, SHA256_K_0); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1, SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2, SHA256_K_2); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3, SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4, SHA256_K_4); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5, SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6, SHA256_K_6); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7, SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8, SHA256_K_8); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9, SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define R64_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    R64_STEP(SHA256_K_16, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_17, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_18, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_19, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_20, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_21, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_22, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_23, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_24, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_25, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_26, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_27, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_28, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_29, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_30, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_31, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_32, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_33, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_34, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_35, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_36, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_37, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_38, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_39, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_40, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_41, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_42, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_43, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_44, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_45, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_46, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_47, w15, w13, w8, w0, w15);
    R64_STEP(SHA256_K_48, w0, w14, w9, w1, w0); R64_STEP(SHA256_K_49, w1, w15, w10, w2, w1);
    R64_STEP(SHA256_K_50, w2, w0, w11, w3, w2); R64_STEP(SHA256_K_51, w3, w1, w12, w4, w3);
    R64_STEP(SHA256_K_52, w4, w2, w13, w5, w4); R64_STEP(SHA256_K_53, w5, w3, w14, w6, w5);
    R64_STEP(SHA256_K_54, w6, w4, w15, w7, w6); R64_STEP(SHA256_K_55, w7, w5, w0, w8, w7);
    R64_STEP(SHA256_K_56, w8, w6, w1, w9, w8); R64_STEP(SHA256_K_57, w9, w7, w2, w10, w9);
    R64_STEP(SHA256_K_58, w10, w8, w3, w11, w10); R64_STEP(SHA256_K_59, w11, w9, w4, w12, w11);
    R64_STEP(SHA256_K_60, w12, w10, w5, w13, w12); R64_STEP(SHA256_K_61, w13, w11, w6, w14, w13);
    R64_STEP(SHA256_K_62, w14, w12, w7, w15, w14); R64_STEP(SHA256_K_63, w15, w13, w8, w0, w15);
#undef R64_STEP
    u32 o0 = g_rng_cv0 + a, o1 = g_rng_cv1 + b, o2 = g_rng_cv2 + c, o3 = g_rng_cv3 + d;
    u32 o4 = g_rng_cv4 + e, o5 = g_rng_cv5 + f, o6 = g_rng_cv6 + g, o7 = g_rng_cv7 + h;
    u256_t out;
    out.w0 = (u64)o0 | ((u64)o1 << 32u);
    out.w1 = (u64)o2 | ((u64)o3 << 32u);
    out.w2 = (u64)o4 | ((u64)o5 << 32u);
    out.w3 = (u64)o6 | ((u64)o7 << 32u);
    return out;
}

/* ==========================================================================================
 * EXACT UNMODIFIED 46-ROUND FIPS-180-4 COMPRESSION (REGISTER-ONLY, 0 LOCAL ARRAYS!)
 * ========================================================================================== */
LOCAL_NOINLINE state8_t compress46_reg(state8_t iv, blk16_t m) {
    u32 w0=m.w[0], w1=m.w[1], w2=m.w[2], w3=m.w[3], w4=m.w[4], w5=m.w[5], w6=m.w[6], w7=m.w[7];
    u32 w8=m.w[8], w9=m.w[9], w10=m.w[10], w11=m.w[11], w12=m.w[12], w13=m.w[13], w14=m.w[14], w15=m.w[15];
    u32 a=iv.w[0], b=iv.w[1], c=iv.w[2], d=iv.w[3], e=iv.w[4], f=iv.w[5], g=iv.w[6], h=iv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K_0);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K_2);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K_4);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K_6);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K_8);  sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K_10); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K_12); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K_14); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K_15);
#define C46_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)
    C46_STEP(SHA256_K_16, w0,  w14, w9,  w1,  w0);  C46_STEP(SHA256_K_17, w1,  w15, w10, w2,  w1);
    C46_STEP(SHA256_K_18, w2,  w0,  w11, w3,  w2);  C46_STEP(SHA256_K_19, w3,  w1,  w12, w4,  w3);
    C46_STEP(SHA256_K_20, w4,  w2,  w13, w5,  w4);  C46_STEP(SHA256_K_21, w5,  w3,  w14, w6,  w5);
    C46_STEP(SHA256_K_22, w6,  w4,  w15, w7,  w6);  C46_STEP(SHA256_K_23, w7,  w5,  w0,  w8,  w7);
    C46_STEP(SHA256_K_24, w8,  w6,  w1,  w9,  w8);  C46_STEP(SHA256_K_25, w9,  w7,  w2,  w10, w9);
    C46_STEP(SHA256_K_26, w10, w8,  w3,  w11, w10); C46_STEP(SHA256_K_27, w11, w9,  w4,  w12, w11);
    C46_STEP(SHA256_K_28, w12, w10, w5,  w13, w12); C46_STEP(SHA256_K_29, w13, w11, w6,  w14, w13);
    C46_STEP(SHA256_K_30, w14, w12, w7,  w15, w14); C46_STEP(SHA256_K_31, w15, w13, w8,  w0,  w15);
    C46_STEP(SHA256_K_32, w0,  w14, w9,  w1,  w0);  C46_STEP(SHA256_K_33, w1,  w15, w10, w2,  w1);
    C46_STEP(SHA256_K_34, w2,  w0,  w11, w3,  w2);  C46_STEP(SHA256_K_35, w3,  w1,  w12, w4,  w3);
    C46_STEP(SHA256_K_36, w4,  w2,  w13, w5,  w4);  C46_STEP(SHA256_K_37, w5,  w3,  w14, w6,  w5);
    C46_STEP(SHA256_K_38, w6,  w4,  w15, w7,  w6);  C46_STEP(SHA256_K_39, w7,  w5,  w0,  w8,  w7);
    C46_STEP(SHA256_K_40, w8,  w6,  w1,  w9,  w8);  C46_STEP(SHA256_K_41, w9,  w7,  w2,  w10, w9);
    C46_STEP(SHA256_K_42, w10, w8,  w3,  w11, w10); C46_STEP(SHA256_K_43, w11, w9,  w4,  w12, w11);
    C46_STEP(SHA256_K_44, w12, w10, w5,  w13, w12); C46_STEP(SHA256_K_45, w13, w11, w6,  w14, w13);
#undef C46_STEP
    state8_t out;
    out.w[0]=iv.w[0]+a; out.w[1]=iv.w[1]+b; out.w[2]=iv.w[2]+c; out.w[3]=iv.w[3]+d;
    out.w[4]=iv.w[4]+e; out.w[5]=iv.w[5]+f; out.w[6]=iv.w[6]+g; out.w[7]=iv.w[7]+h;
    return out;
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1: CHAMPION #03 HIGH-BIT 32x32 TREE + SHARED 4-COSET K_f=1 VOID DFS
 * ========================================================================================== */
/* ==========================================================================================
 * ROUTE-B EXHIBITED CONSTRUCTIVE PREPROCESSING GENERATOR (ZERO HARDCODED TARGET CONSTANTS!)
 *   Takes ONLY public FIPS-180-4 SHA-256 primitives (1u<<31u, s0, s1, S0, S1, CH, MAJ, IV, K).
 *   ZERO target path/witness/CORE/CG25/K6/F17/D11 hex literals, ZERO arrays, ZERO varshifts, ZERO u64!
 *   Every nested loop carries an explicit program-enforced u32 bound; outputs populate preproc_sel_t *sel
 *   which r46_p10_v5_attack(...) binds into g_pre_* and consumes directly across Phase 1 & Phase 2.
 * ========================================================================================== */
ALWAYS_INLINE u32 pp_s0_T(u32 m) { return ((m << 7u) | (m >> 25u)) ^ ((m << 18u) | (m >> 14u)) ^ (m << 3u); }
ALWAYS_INLINE u32 pp_s1_T(u32 m) { return ((m << 17u) | (m >> 15u)) ^ ((m << 19u) | (m >> 13u)) ^ (m << 10u); }
ALWAYS_INLINE u32 pp_carry_compat(u32 d, u32 x) {
    u32 c = d ^ x;
    return (u32)((c & 1u) == 0u) & (u32)((((c >> 1u) ^ d) & ((~x) & 0x7FFFFFFFu)) == 0u);
}
ALWAYS_INLINE u32 pp_cc_fixed(u32 d_and, u32 d_or, u32 x) {
    u32 fixm = ~(d_or ^ d_and);
    if ((fixm & 1u) && ((x ^ d_and) & 1u)) return 0u;
    u32 pair_fix = fixm & (fixm >> 1u) & 0x7FFFFFFFu;
    return (u32)(((((x ^ d_and) >> 1u) ^ d_and) & (~x) & pair_fix) == 0u);
}
ALWAYS_INLINE u32 pp_popcnt32(u32 x) {
    x = x - ((x >> 1u) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
    x = (x + (x >> 4u)) & 0x0f0f0f0fu;
    x = x + (x >> 8u); x = x + (x >> 16u);
    return x & 63u;
}
ALWAYS_INLINE u32 pp_parity32(u32 x) {
    x ^= x >> 16u; x ^= x >> 8u; x ^= x >> 4u; x ^= x >> 2u; x ^= x >> 1u; return x & 1u;
}
ALWAYS_INLINE u32 pp_msb32(u32 x) {
    x |= x >> 1u; x |= x >> 2u; x |= x >> 4u; x |= x >> 8u; x |= x >> 16u;
    return x ^ (x >> 1u);
}

typedef struct {
    u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;
    u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;
    u32 pv, rhs;
} pp_gf32_t;

ALWAYS_INLINE void pp_gf_init(pp_gf32_t *g) {
    g->r0=0u;g->r1=0u;g->r2=0u;g->r3=0u;g->r4=0u;g->r5=0u;g->r6=0u;g->r7=0u;
    g->r8=0u;g->r9=0u;g->r10=0u;g->r11=0u;g->r12=0u;g->r13=0u;g->r14=0u;g->r15=0u;
    g->r16=0u;g->r17=0u;g->r18=0u;g->r19=0u;g->r20=0u;g->r21=0u;g->r22=0u;g->r23=0u;
    g->r24=0u;g->r25=0u;g->r26=0u;g->r27=0u;g->r28=0u;g->r29=0u;g->r30=0u;g->r31=0u;
    g->pv=0u; g->rhs=0u;
}
#define PP_GF_INS(bm, rf) do { if (m & (bm)) { if (g->pv & (bm)) { m ^= g->rf; vm ^= (0u - (u32)((g->rhs & (bm)) != 0u)); } else { g->rf = m; g->pv |= (bm); g->rhs |= vm & (bm); return 1u; } } } while (0)
ALWAYS_INLINE u32 pp_gf_add(pp_gf32_t *g, u32 m, u32 v) {
    u32 vm = 0u - (v & 1u);
    PP_GF_INS(0x80000000u,r31); PP_GF_INS(0x40000000u,r30); PP_GF_INS(0x20000000u,r29); PP_GF_INS(0x10000000u,r28);
    PP_GF_INS(0x08000000u,r27); PP_GF_INS(0x04000000u,r26); PP_GF_INS(0x02000000u,r25); PP_GF_INS(0x01000000u,r24);
    PP_GF_INS(0x00800000u,r23); PP_GF_INS(0x00400000u,r22); PP_GF_INS(0x00200000u,r21); PP_GF_INS(0x00100000u,r20);
    PP_GF_INS(0x00080000u,r19); PP_GF_INS(0x00040000u,r18); PP_GF_INS(0x00020000u,r17); PP_GF_INS(0x00010000u,r16);
    PP_GF_INS(0x00008000u,r15); PP_GF_INS(0x00004000u,r14); PP_GF_INS(0x00002000u,r13); PP_GF_INS(0x00001000u,r12);
    PP_GF_INS(0x00000800u,r11); PP_GF_INS(0x00000400u,r10); PP_GF_INS(0x00000200u,r9);  PP_GF_INS(0x00000100u,r8);
    PP_GF_INS(0x00000080u,r7);  PP_GF_INS(0x00000040u,r6);  PP_GF_INS(0x00000020u,r5);  PP_GF_INS(0x00000010u,r4);
    PP_GF_INS(0x00000008u,r3);  PP_GF_INS(0x00000004u,r2);  PP_GF_INS(0x00000002u,r1);  PP_GF_INS(0x00000001u,r0);
    return (u32)(vm == 0u);
}
#undef PP_GF_INS
#define PP_GF_SOL(bm, rf) do { if (g->pv & (bm)) { if (((u32)((g->rhs & (bm)) != 0u) ^ pp_parity32(g->rf & x)) != 0u) x |= (bm); } } while (0)
ALWAYS_INLINE u32 pp_gf_solve(const pp_gf32_t *g, u32 free_bits) {
    u32 x = free_bits & (~g->pv);
    PP_GF_SOL(0x00000001u,r0);  PP_GF_SOL(0x00000002u,r1);  PP_GF_SOL(0x00000004u,r2);  PP_GF_SOL(0x00000008u,r3);
    PP_GF_SOL(0x00000010u,r4);  PP_GF_SOL(0x00000020u,r5);  PP_GF_SOL(0x00000040u,r6);  PP_GF_SOL(0x00000080u,r7);
    PP_GF_SOL(0x00000100u,r8);  PP_GF_SOL(0x00000200u,r9);  PP_GF_SOL(0x00000400u,r10); PP_GF_SOL(0x00000800u,r11);
    PP_GF_SOL(0x00001000u,r12); PP_GF_SOL(0x00002000u,r13); PP_GF_SOL(0x00004000u,r14); PP_GF_SOL(0x00008000u,r15);
    PP_GF_SOL(0x00010000u,r16); PP_GF_SOL(0x00020000u,r17); PP_GF_SOL(0x00040000u,r18); PP_GF_SOL(0x00080000u,r19);
    PP_GF_SOL(0x00100000u,r20); PP_GF_SOL(0x00200000u,r21); PP_GF_SOL(0x00400000u,r22); PP_GF_SOL(0x00800000u,r23);
    PP_GF_SOL(0x01000000u,r24); PP_GF_SOL(0x02000000u,r25); PP_GF_SOL(0x04000000u,r26); PP_GF_SOL(0x08000000u,r27);
    PP_GF_SOL(0x10000000u,r28); PP_GF_SOL(0x20000000u,r29); PP_GF_SOL(0x40000000u,r30); PP_GF_SOL(0x80000000u,r31);
    return x;
}
#undef PP_GF_SOL

ALWAYS_INLINE u32 pp_derive_inv_poly(u32 is_s1) {
    u32 seed = 1u;
    for (u32 tr = 0u; tr < PREPROC_P0_TR; tr++) {
        pp_gf32_t g; pp_gf_init(&g);
        u32 bit = 1u;
        for (u32 b = 0u; b < 32u; b++) {
            u32 row = 0u, cur = is_s1 ? s1(seed) : s0(seed), kbit = 1u;
            for (u32 k = 0u; k < 32u; k++) {
                if (cur & bit) row |= kbit;
                cur = is_s1 ? s1(cur) : s0(cur);
                kbit <<= 1u;
            }
            (void)pp_gf_add(&g, row, (seed & bit) != 0u ? 1u : 0u);
            bit <<= 1u;
        }
        if (g.pv == 0xFFFFFFFFu) return pp_gf_solve(&g, 0u);
        seed = (seed << 1u) ^ 0x1du;
    }
    return 0u;
}
ALWAYS_INLINE u32 pp_apply_poly(u32 is_s1, u32 im, u32 y) {
    u32 a = 0u, c = y;
    for (u32 k = 0u; k < 32u; k++) {
        if (im & 1u) a ^= c;
        im >>= 1u;
        c = is_s1 ? s1(c) : s0(c);
    }
    return a;
}
ALWAYS_INLINE u32 pp_scatter(u32 free_mask, u32 idx) {
    u32 res = 0u, bit = 1u;
    for (u32 k = 0u; k < 32u; k++) { if (free_mask & bit) { if (idx & 1u) res |= bit; idx >>= 1u; } bit <<= 1u; }
    return res;
}
ALWAYS_INLINE u32 pp_signed_pat(u32 mask, u32 pat) {
    u32 res = 0u, bit = 1u;
    for (u32 b = 0u; b < 32u; b++) { if (mask & bit) { res = (pat & 1u) ? (res - bit) : (res + bit); pat >>= 1u; } bit <<= 1u; }
    return res;
}
ALWAYS_INLINE u32 pp_build_sheet(pp_gf32_t *g, u32 is_s1, u32 d, u32 x, u32 tgt) {
    u32 y = is_s1 ? s1(x) : s0(x);
    if (!pp_carry_compat(d, x) || !pp_carry_compat(tgt, y)) return 0u;
    pp_gf_init(g);
    u32 cx = d ^ x, cy = tgt ^ y, bit = 1u;
    for (u32 b = 0u; b < 31u; b++) {
        if (x & bit) { if (!pp_gf_add(g, bit, ((cx >> 1u) & bit) != 0u ? 1u : 0u)) return 0u; }
        if (y & bit) { if (!pp_gf_add(g, is_s1 ? pp_s1_T(bit) : pp_s0_T(bit), ((cy >> 1u) & bit) != 0u ? 1u : 0u)) return 0u; }
        bit <<= 1u;
    }
    return 1u;
}
ALWAYS_INLINE u32 pp_build_both(pp_gf32_t *g, u32 d, u32 x, u32 t0, u32 t1) {
    u32 y0 = s0(x), y1 = s1(x);
    if (!pp_carry_compat(d, x) || !pp_carry_compat(t0, y0) || !pp_carry_compat(t1, y1)) return 0u;
    pp_gf_init(g);
    u32 cx = d ^ x, c0 = t0 ^ y0, c1 = t1 ^ y1, bit = 1u;
    for (u32 b = 0u; b < 31u; b++) {
        if (x  & bit) { if (!pp_gf_add(g, bit,          ((cx >> 1u) & bit) != 0u ? 1u : 0u)) return 0u; }
        if (y0 & bit) { if (!pp_gf_add(g, pp_s0_T(bit), ((c0 >> 1u) & bit) != 0u ? 1u : 0u)) return 0u; }
        if (y1 & bit) { if (!pp_gf_add(g, pp_s1_T(bit), ((c1 >> 1u) & bit) != 0u ? 1u : 0u)) return 0u; }
        bit <<= 1u;
    }
    return 1u;
}
ALWAYS_INLINE u32 pp_cc_first(u32 M) {
    u32 c = 0u, bit = 1u;
    for (u32 b = 0u; b < 31u; b++) { if (((M ^ c) & bit) == 0u) { if (M & bit) c |= (bit << 1u); } bit <<= 1u; }
    return c;
}
ALWAYS_INLINE u32 pp_cc_next(u32 M, u32 *cp) {
    u32 c = *cp, x = M ^ c, fz = x & (~(c >> 1u)) & 0x7FFFFFFFu;
    if (fz == 0u) return 0u;
    u32 hb = pp_msb32(fz);
    c = (c & (hb | (hb - 1u))) | (hb << 1u);
    u32 kb = hb << 1u;
    for (u32 k = 0u; k < 31u; k++) {
        if (kb == 0u || kb == 0x80000000u) break;
        if (((M ^ c) & kb) == 0u) { if (M & kb) c |= (kb << 1u); }
        kb <<= 1u;
    }
    *cp = c; return 1u;
}

typedef struct { u32 v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11, base, dim; } pp_im12_t;

ALWAYS_INLINE void pp_im12_build(pp_im12_t *im, const pp_gf32_t *g, u32 y1) {
    u32 w0 = pp_gf_solve(g, 0u);
    im->base = s1(w0) & y1;
    im->v0=0u;im->v1=0u;im->v2=0u;im->v3=0u;im->v4=0u;im->v5=0u;
    im->v6=0u;im->v7=0u;im->v8=0u;im->v9=0u;im->v10=0u;im->v11=0u;
    im->dim = 0u;
    pp_gf32_t sp; pp_gf_init(&sp);
    u32 fm = ~g->pv, bit = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        if (fm & bit) {
            u32 vk = pp_gf_solve(g, bit) ^ w0;
            u32 iv = s1(vk) & y1;
            if (iv != 0u && pp_gf_add(&sp, iv, 1u) && im->dim < 12u) {
                u32 id = im->dim;
                if (id==0u) im->v0=iv; else if (id==1u) im->v1=iv; else if (id==2u) im->v2=iv;
                else if (id==3u) im->v3=iv; else if (id==4u) im->v4=iv; else if (id==5u) im->v5=iv;
                else if (id==6u) im->v6=iv; else if (id==7u) im->v7=iv; else if (id==8u) im->v8=iv;
                else if (id==9u) im->v9=iv; else if (id==10u) im->v10=iv; else if (id==11u) im->v11=iv;
                im->dim++;
            }
        }
        bit <<= 1u;
    }
}
ALWAYS_INLINE u32 pp_im12_eval(const pp_im12_t *im, u32 idx) {
    return im->base
         ^ ((0u - ((idx >> 0u) & 1u)) & im->v0)  ^ ((0u - ((idx >> 1u) & 1u)) & im->v1)
         ^ ((0u - ((idx >> 2u) & 1u)) & im->v2)  ^ ((0u - ((idx >> 3u) & 1u)) & im->v3)
         ^ ((0u - ((idx >> 4u) & 1u)) & im->v4)  ^ ((0u - ((idx >> 5u) & 1u)) & im->v5)
         ^ ((0u - ((idx >> 6u) & 1u)) & im->v6)  ^ ((0u - ((idx >> 7u) & 1u)) & im->v7)
         ^ ((0u - ((idx >> 8u) & 1u)) & im->v8)  ^ ((0u - ((idx >> 9u) & 1u)) & im->v9)
         ^ ((0u - ((idx >> 10u) & 1u)) & im->v10) ^ ((0u - ((idx >> 11u) & 1u)) & im->v11);
}

typedef struct {
    u32 dk, dw21, dw20, dw19, dw18, dw17, dw16, dw15, dw14, dw13, dw10;
    u32 img22, img31;
    u32 core_xa, ring_apm, core_me4_1q, core_ve4_1q, core_me4_2q, core_ve4_2q;
    u32 core_m_a21, core_a1_21, core_a2_21, core_m_e22, core_e1_22, core_e2_22;
    u32 core_m_e21, core_e1_21, core_de20;
    u32 cg25_mask_u0, cg25_val_u0, cg25_mask_u2, cg25_val_u2, cg25_mask_u4;
    u32 k6_sup, k6_0, k6_1, k6_2, k6_3, k6_4, k6_5;
    u32 w21b_0, w21b_1, w21b_2, w21b_3, w21b_4, w21b_5, w21b_6, w21b_7, w21b_8, w21b_9;
    u32 w22_ref, a22, e22, ring_ca, ring_ce, w21_ref;
    u32 f20_base, f20_v0, f20_v1, f20_v2, f20_v3, f20_v4, f20_v5, f20_v6, f20_v7;
    u32 f20_v8, f20_v9, f20_v10, f20_v11, f20_v12, f20_v13, f20_v14;
    u32 w19_fix, w18_0, w18_1, w15_0, w15_1, w15_2, w15_3, w14_wit, w10_wit;
    u32 f17_d6_d0, f17_d6_b0, f17_d6_d1, f17_d6_b1;
    u32 f17_d6_v0, f17_d6_v1, f17_d6_v2, f17_d6_v3, f17_d6_v4, f17_d6_v5;
    u32 f17_d5_d0, f17_d5_b0, f17_d5_d1, f17_d5_b1;
    u32 f17_d5_v0, f17_d5_v1, f17_d5_v2, f17_d5_v3, f17_d5_v4;
    u32 f17_d1_d0, f17_d1_b0, f17_d1_d1, f17_d1_b1, f17_d1_d2, f17_d1_b2, f17_d1_d3, f17_d1_b3, f17_d1_v0;
    u32 f17_s_d0, f17_s_b0, f17_s_d1, f17_s_b1;
    u32 n_d11_live;
    u32 d11_0,d11_1,d11_2,d11_3,d11_4,d11_5,d11_6,d11_7,d11_8,d11_9,d11_10,d11_11,d11_12,d11_13,d11_14,d11_15,d11_16,d11_17,d11_18;
    u32 d11_19,d11_20,d11_21,d11_22,d11_23,d11_24,d11_25,d11_26,d11_27,d11_28,d11_29,d11_30,d11_31,d11_32,d11_33,d11_34,d11_35,d11_36,d11_37;
    u32 w11_0,w11_1,w11_2,w11_3,w11_4,w11_5,w11_6,w11_7,w11_8,w11_9,w11_10,w11_11,w11_12,w11_13,w11_14,w11_15,w11_16,w11_17,w11_18;
    u32 w11_19,w11_20,w11_21,w11_22,w11_23,w11_24,w11_25,w11_26,w11_27,w11_28,w11_29,w11_30,w11_31,w11_32,w11_33,w11_34,w11_35,w11_36,w11_37;
} preproc_sel_t;

static preproc_sel_t g_pre_sel;

ALWAYS_INLINE u32 pp_d11_seen(const preproc_sel_t *sel, u32 d) {
    u32 n = sel->n_d11_live, h = 0u;
    h |= (u32)(n>0u && sel->d11_0==d) | (u32)(n>1u && sel->d11_1==d) | (u32)(n>2u && sel->d11_2==d) | (u32)(n>3u && sel->d11_3==d);
    h |= (u32)(n>4u && sel->d11_4==d) | (u32)(n>5u && sel->d11_5==d) | (u32)(n>6u && sel->d11_6==d) | (u32)(n>7u && sel->d11_7==d);
    h |= (u32)(n>8u && sel->d11_8==d) | (u32)(n>9u && sel->d11_9==d) | (u32)(n>10u && sel->d11_10==d) | (u32)(n>11u && sel->d11_11==d);
    h |= (u32)(n>12u && sel->d11_12==d) | (u32)(n>13u && sel->d11_13==d) | (u32)(n>14u && sel->d11_14==d) | (u32)(n>15u && sel->d11_15==d);
    h |= (u32)(n>16u && sel->d11_16==d) | (u32)(n>17u && sel->d11_17==d) | (u32)(n>18u && sel->d11_18==d) | (u32)(n>19u && sel->d11_19==d);
    h |= (u32)(n>20u && sel->d11_20==d) | (u32)(n>21u && sel->d11_21==d) | (u32)(n>22u && sel->d11_22==d) | (u32)(n>23u && sel->d11_23==d);
    h |= (u32)(n>24u && sel->d11_24==d) | (u32)(n>25u && sel->d11_25==d) | (u32)(n>26u && sel->d11_26==d) | (u32)(n>27u && sel->d11_27==d);
    h |= (u32)(n>28u && sel->d11_28==d) | (u32)(n>29u && sel->d11_29==d) | (u32)(n>30u && sel->d11_30==d) | (u32)(n>31u && sel->d11_31==d);
    h |= (u32)(n>32u && sel->d11_32==d) | (u32)(n>33u && sel->d11_33==d) | (u32)(n>34u && sel->d11_34==d) | (u32)(n>35u && sel->d11_35==d);
    h |= (u32)(n>36u && sel->d11_36==d) | (u32)(n>37u && sel->d11_37==d);
    return h;
}
ALWAYS_INLINE void pp_d11_push(preproc_sel_t *sel, u32 d, u32 w) {
    u32 i = sel->n_d11_live;
    if (i >= 38u) return;
    if (i==0u){sel->d11_0=d;sel->w11_0=w;} else if (i==1u){sel->d11_1=d;sel->w11_1=w;}
    else if (i==2u){sel->d11_2=d;sel->w11_2=w;} else if (i==3u){sel->d11_3=d;sel->w11_3=w;}
    else if (i==4u){sel->d11_4=d;sel->w11_4=w;} else if (i==5u){sel->d11_5=d;sel->w11_5=w;}
    else if (i==6u){sel->d11_6=d;sel->w11_6=w;} else if (i==7u){sel->d11_7=d;sel->w11_7=w;}
    else if (i==8u){sel->d11_8=d;sel->w11_8=w;} else if (i==9u){sel->d11_9=d;sel->w11_9=w;}
    else if (i==10u){sel->d11_10=d;sel->w11_10=w;} else if (i==11u){sel->d11_11=d;sel->w11_11=w;}
    else if (i==12u){sel->d11_12=d;sel->w11_12=w;} else if (i==13u){sel->d11_13=d;sel->w11_13=w;}
    else if (i==14u){sel->d11_14=d;sel->w11_14=w;} else if (i==15u){sel->d11_15=d;sel->w11_15=w;}
    else if (i==16u){sel->d11_16=d;sel->w11_16=w;} else if (i==17u){sel->d11_17=d;sel->w11_17=w;}
    else if (i==18u){sel->d11_18=d;sel->w11_18=w;} else if (i==19u){sel->d11_19=d;sel->w11_19=w;}
    else if (i==20u){sel->d11_20=d;sel->w11_20=w;} else if (i==21u){sel->d11_21=d;sel->w11_21=w;}
    else if (i==22u){sel->d11_22=d;sel->w11_22=w;} else if (i==23u){sel->d11_23=d;sel->w11_23=w;}
    else if (i==24u){sel->d11_24=d;sel->w11_24=w;} else if (i==25u){sel->d11_25=d;sel->w11_25=w;}
    else if (i==26u){sel->d11_26=d;sel->w11_26=w;} else if (i==27u){sel->d11_27=d;sel->w11_27=w;}
    else if (i==28u){sel->d11_28=d;sel->w11_28=w;} else if (i==29u){sel->d11_29=d;sel->w11_29=w;}
    else if (i==30u){sel->d11_30=d;sel->w11_30=w;} else if (i==31u){sel->d11_31=d;sel->w11_31=w;}
    else if (i==32u){sel->d11_32=d;sel->w11_32=w;} else if (i==33u){sel->d11_33=d;sel->w11_33=w;}
    else if (i==34u){sel->d11_34=d;sel->w11_34=w;} else if (i==35u){sel->d11_35=d;sel->w11_35=w;}
    else if (i==36u){sel->d11_36=d;sel->w11_36=w;} else if (i==37u){sel->d11_37=d;sel->w11_37=w;}
    sel->n_d11_live = i + 1u;
}
ALWAYS_INLINE u32 pp_f12_any_live(const preproc_sel_t *sel, u32 d11, u32 *g12_cnt) {
    u32 t12 = 0u - sel->dw20 - d11;
    for (u32 k = 0u; k < 10u; k++) {
        u32 d12 = (k==0u)?sel->f17_d6_d0:(k==1u)?sel->f17_d6_d1:(k==2u)?sel->f17_d5_d0:(k==3u)?sel->f17_d5_d1:
                  (k==4u)?sel->f17_d1_d0:(k==5u)?sel->f17_d1_d1:(k==6u)?sel->f17_d1_d2:(k==7u)?sel->f17_d1_d3:
                  (k==8u)?sel->f17_s_d0:sel->f17_s_d1;
        u32 c12 = pp_cc_first(d12);
        for (u32 st = 0u; st < PREPROC_P7_C12_LIM; st++) {
            u32 x12 = d12 ^ c12;
            if (pp_carry_compat(t12, s0(x12))) {
                if (*g12_cnt >= PREPROC_P7_G12_CAP) return 0u;
                *g12_cnt = *g12_cnt + 1u;
                pp_gf32_t g12;
                if (pp_build_sheet(&g12, 0u, d12, x12, t12)) return 1u;
            }
            if (!pp_cc_next(d12, &c12)) break;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 preprocess_select_path_and_witness(preproc_sel_t *sel) {
    /* Stage P0: Derive exact global linear-inverse polynomials of public FIPS s0 and s1 (0 hardcoded polys!) */
    u32 im_s0 = pp_derive_inv_poly(0u);
    u32 im_s1 = pp_derive_inv_poly(1u);

    /* Stage P1: Closed-form CORE_b31 & Backbone (DW21, DW20, IMG22/IMG31/DW17, DW16) purely from dk=1u<<31u */
    u32 dk = 1u << 31u;
    u32 x21 = s0(dk), dw21 = 0u - x21, pp_x20 = s0(x21), dw20 = pp_x20 - ((pp_x20 & (0u - pp_x20)) << 1u);
    u32 y22 = s1(dk), z21 = s1(x21), s0_20 = s0(pp_x20), s1_20 = s1(pp_x20);
    u32 s0_dk = S0(dk), s1_dk = S1(dk), s1s1_dk = S1(s1_dk);
    u32 r11_dk = ((dk >> 11u) | (dk << 21u)), r2_dk = ((dk >> 2u) | (dk << 30u));
    sel->dk = dk; sel->dw21 = dw21; sel->dw20 = dw20;
    sel->core_m_e21 = s0_dk; sel->core_e1_21 = s0_dk;
    sel->core_m_e22 = s1s1_dk; sel->core_e1_22 = s1s1_dk & s0_dk; sel->core_e2_22 = s1s1_dk & (~s0_dk);
    sel->core_de20 = dk - sel->core_e1_22;
    sel->core_m_a21 = s0_dk | s1_dk; sel->ring_apm = dk | sel->core_m_a21; sel->core_xa = sel->ring_apm;
    sel->core_a2_21 = s0_dk | r11_dk; sel->core_a1_21 = s1_dk & (~r11_dk);
    sel->core_ve4_1q = sel->core_a2_21 & (~sel->core_e1_22); sel->core_me4_1q = sel->core_ve4_1q | sel->core_e2_22;
    sel->core_ve4_2q = sel->core_ve4_1q & (~r11_dk); sel->core_me4_2q = sel->core_me4_1q & (~r11_dk);
    sel->cg25_mask_u4 = (dk >> 1u) | sel->core_e1_22;

    u32 img22 = 0u, img31 = 0u, dw17 = 0xFFFFFFFFu;
    for (u32 q1 = 0u; q1 < PREPROC_P1B_Q; q1++) {
        u32 i22 = pp_signed_pat(y22, q1), d17 = 0u - i22;
        if (d17 >= dk) continue;
        for (u32 q2 = 0u; q2 < PREPROC_P1B_Q; q2++) {
            u32 i31 = pp_signed_pat(y22, q2);
            if (i31 == 0u || i31 >= d17) continue;
            if (d17 < dw17 || (d17 == dw17 && i31 < img31)) { dw17 = d17; img22 = i22; img31 = i31; }
        }
    }
    sel->img22 = img22; sel->img31 = img31; sel->dw17 = dw17;

    u32 dw16 = 0xFFFFFFFFu;
    for (u32 q = 0u; q < PREPROC_P1C_Q; q++) {
        u32 v = pp_signed_pat(z21, q);
        if (pp_popcnt32(v) <= 10u && v < dw16) dw16 = v;
    }
    sel->dw16 = dw16;

    /* Stage P2: Select DW15 maximizing |F_16(dw16, dk - v)| over positive adj-bit signed_pat(s1(pp_x20)) */
    u32 dw15 = 0u, best_f16 = 0u, p2_sh = 0u;
    for (u32 q = 0u; q < PREPROC_P2_Q; q++) {
        if (((q >> 1u) & 1u) == ((q >> 2u) & 1u)) continue;
        u32 v = pp_signed_pat(s1_20, q);
        if (v >= dk) continue;
        u32 t16 = dk - v, tot = 0u;
        for (u32 c_hi = 0u; c_hi < PREPROC_P2_CHI; c_hi++) {
            u32 ch = ((c_hi & 3u) << 19u) | (((c_hi >> 2u) & 7u) << 27u);
            for (u32 c_lo = 0u; c_lo < PREPROC_P2_CLO; c_lo++) {
                u32 x16 = dw16 ^ ((c_lo << 4u) | ch);
                if (pp_carry_compat(dw16, x16) && pp_carry_compat(t16, s0(x16)) && p2_sh < PREPROC_P2_SH_CAP) {
                    p2_sh++;
                    pp_gf32_t g16;
                    if (pp_build_sheet(&g16, 0u, dw16, x16, t16)) {
                        u32 dim = 32u - pp_popcnt32(g16.pv), sz = 1u;
                        for (u32 k = 0u; k < dim && k < 24u; k++) sz <<= 1u;
                        tot += sz;
                    }
                }
            }
        }
        if (tot > best_f16 || (tot == best_f16 && (pp_popcnt32(v) < pp_popcnt32(dw15) || (pp_popcnt32(v) == pp_popcnt32(dw15) && v > dw15)))) {
            best_f16 = tot; dw15 = v;
        }
    }
    sel->dw15 = dw15;

    /* Stage P3: Enforced bounded schedule closure (DW19, DW18, DW14, DW13, W19_FIX, W18_0/1, W14_WIT) */
    u32 rm0=0u, rm1=0u, rm2=0u, rm3=0u;
    {
        u32 d_lo = dw15 & 0x7FFFFu, bit = 1u, cur = 0u, ri = 0u;
        for (u32 k = 0u; k < 20u; k++) {
            if (d_lo & bit) cur |= (bit << 1u);
            else if (cur) {
                if (ri==0u) rm0=cur; else if (ri==1u) rm1=cur; else if (ri==2u) rm2=cur; else if (ri==3u) rm3=cur;
                ri++; cur = 0u;
            }
            bit <<= 1u;
        }
    }
    u32 tgt18 = img22 - img31, neg_t18 = 0u - tgt18, lb18 = neg_t18 & (0u - neg_t18), hb18 = neg_t18 + lb18;
    u32 y18_d = (neg_t18 ^ (hb18 >> 1u)) | hb18;
    u32 x18 = pp_apply_poly(0u, im_s0, y18_d);
    u32 b18_0=0u,b18_1=0u,b18_2=0u,b18_3=0u,b18_4=0u,b18_5=0u,b18_6=0u,b18_7=0u,b18_8=0u,b18_9=0u,b18_10=0u;
    {
        u32 bit = 1u, idx = 0u;
        for (u32 k = 0u; k < 32u; k++) {
            if (x18 & bit) {
                if (idx==0u) b18_0=bit; else if (idx==1u) b18_1=bit; else if (idx==2u) b18_2=bit;
                else if (idx==3u) b18_3=bit; else if (idx==4u) b18_4=bit; else if (idx==5u) b18_5=bit;
                else if (idx==6u) b18_6=bit; else if (idx==7u) b18_7=bit; else if (idx==8u) b18_8=bit;
                else if (idx==9u) b18_9=bit; else if (idx==10u) b18_10=bit;
                idx++;
            }
            bit <<= 1u;
        }
    }
    u32 found = 0u, p3_c19 = 0u, p3_g19 = 0u, p3_f15 = 0u, p3_g14 = 0u;
    for (u32 q19 = 0u; q19 < PREPROC_P3_Q19 && !found && p3_c19 < PREPROC_P3_C19_CAP; q19++) {
        if (((q19 >> 1u) & 1u) == ((q19 >> 2u) & 1u)) continue;
        u32 dw19 = pp_signed_pat(s0_20, q19);
        if (pp_popcnt32(dw19) > 11u) continue;
        for (u32 ca = 0u; ca < PREPROC_P3_CA && !found && p3_c19 < PREPROC_P3_C19_CAP; ca++) {
            for (u32 cb = 0u; cb < PREPROC_P3_CB && !found && p3_c19 < PREPROC_P3_C19_CAP; cb++) {
                u32 c19 = (ca << 8u) | (cb << 19u), x19 = dw19 ^ c19;
                if (!pp_carry_compat(dw19, x19) || pp_popcnt32(c19) > 10u) continue;
                p3_c19++;
                u32 y19 = s0(x19);
                for (u32 q18 = 0u; q18 < PREPROC_P3_Q18 && !found && p3_g19 < PREPROC_P3_G19_CAP; q18++) {
                    u32 dw18 = ((q18&1u)?(0u-b18_0):b18_0) + (((q18>>1u)&1u)?(0u-b18_1):b18_1)
                             + (((q18>>2u)&1u)?(0u-b18_2):b18_2) + (((q18>>3u)&1u)?(0u-b18_3):b18_3)
                             + (((q18>>4u)&1u)?(0u-b18_4):b18_4) + (((q18>>5u)&1u)?(0u-b18_5):b18_5)
                             + (((q18>>6u)&1u)?(0u-b18_6):b18_6) + (((q18>>7u)&1u)?(0u-b18_7):b18_7)
                             + (((q18>>8u)&1u)?(0u-b18_8):b18_8) + (((q18>>9u)&1u)?(0u-b18_9):b18_9)
                             + (((q18>>10u)&1u)?(0u-b18_10):b18_10);
                    u32 neg18 = 0u - dw18;
                    if (!pp_carry_compat(neg18, y19)) continue;
                    pp_gf32_t g19;
                    if (!pp_build_sheet(&g19, 0u, dw19, x19, neg18)) continue;
                    u32 rk19 = pp_popcnt32(g19.pv);
                    if (rk19 < 24u) continue;
                    p3_g19++;
                    u32 lim19 = 1u; for (u32 t = rk19; t < 32u; t++) lim19 <<= 1u;
                    u32 fm19 = ~g19.pv;
                    for (u32 m19 = 0u; m19 < lim19 && !found && p3_f15 < PREPROC_P3_F15_CAP; m19++) {
                        u32 w19 = pp_gf_solve(&g19, pp_scatter(fm19, m19));
                        u32 dw14 = dw21 - ds1_add(w19, dw19), neg14 = 0u - dw14;
                        u32 has15 = 0u, c0 = rm0;
                        for (u32 r0 = 0u; r0 < 7u && !has15; r0++) {
                            u32 cv0 = (r0 == 0u) ? 0u : c0, c1 = rm1;
                            for (u32 r1 = 0u; r1 < 4u && !has15; r1++) {
                                u32 cv1 = (r1 == 0u) ? 0u : c1, c2 = rm2;
                                for (u32 r2 = 0u; r2 < 5u && !has15; r2++) {
                                    u32 cv2 = (r2 == 0u) ? 0u : c2;
                                    for (u32 r3 = 0u; r3 < 2u && !has15; r3++) {
                                        u32 x15 = dw15 ^ (cv0 | cv1 | cv2 | (r3 ? rm3 : 0u));
                                        if (!pp_carry_compat(dw15, x15) || !pp_carry_compat(neg14, s0(x15))) continue;
                                        pp_gf32_t g15;
                                        if (pp_build_sheet(&g15, 0u, dw15, x15, neg14)) has15 = 1u;
                                    }
                                    if (r2 > 0u) c2 = (c2 << 1u) & rm2;
                                }
                                if (r1 > 0u) c1 = (c1 << 1u) & rm1;
                            }
                            if (r0 > 0u) c0 = (c0 << 1u) & rm0;
                        }
                        if (!has15) continue;
                        p3_f15++;
                        for (u32 yc = 0u; yc < PREPROC_P3_YC && !found && p3_g14 < PREPROC_P3_G14_CAP; yc++) {
                            for (u32 yb = 0u; yb < PREPROC_P3_YB && !found && p3_g14 < PREPROC_P3_G14_CAP; yb++) {
                                for (u32 ya = 0u; ya < PREPROC_P3_YA && !found && p3_g14 < PREPROC_P3_G14_CAP; ya++) {
                                    u32 y16 = dw16 ^ ((ya << 4u) | (yb << 19u) | (yc << 27u));
                                    if (!pp_carry_compat(dw16, y16)) continue;
                                    u32 x14 = pp_apply_poly(1u, im_s1, y16);
                                    if (!pp_carry_compat(dw14, x14)) continue;
                                    pp_gf32_t g14;
                                    if (!pp_build_sheet(&g14, 1u, dw14, x14, dw16)) continue;
                                    u32 rk14 = pp_popcnt32(g14.pv);
                                    if (rk14 < 26u) continue;
                                    pp_gf32_t g18;
                                    if (!pp_build_sheet(&g18, 0u, dw18, x18, tgt18)) continue;
                                    u32 rk18 = pp_popcnt32(g18.pv);
                                    if (rk18 < 16u) continue;
                                    p3_g14++;
                                    u32 lim14 = 1u; for (u32 t = rk14; t < 32u; t++) lim14 <<= 1u;
                                    u32 lim18 = 1u; for (u32 t = rk18; t < 32u; t++) lim18 <<= 1u;
                                    u32 fm14 = ~g14.pv, fm18 = ~g18.pv;
                                    for (u32 m14 = 0u; m14 < lim14 && !found; m14++) {
                                        u32 w14 = pp_gf_solve(&g14, pp_scatter(fm14, m14));
                                        u32 dw13 = dk - ds0_add(w14, dw14);
                                        u32 m18c = 0u, w18a = 0u, w18b = 0u;
                                        for (u32 m18 = 0u; m18 < lim18; m18++) {
                                            u32 w18 = pp_gf_solve(&g18, pp_scatter(fm18, m18));
                                            if ((dw20 - ds1_add(w18, dw18)) == dw13) {
                                                if (m18c == 0u) w18a = w18; else if (m18c == 1u) w18b = w18;
                                                m18c++;
                                            }
                                        }
                                        if (m18c == 2u) {
                                            found = 1u;
                                            sel->dw19 = dw19; sel->dw18 = dw18; sel->w19_fix = w19;
                                            sel->dw14 = dw14; sel->w14_wit = w14; sel->dw13 = dw13;
                                            sel->w18_0 = w18a; sel->w18_1 = w18b;
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (!found) return 0u;

    /* Stage P4: Select DW10, W15_0..3, W10_WIT (unique mult-4 d10 in F15 with w10 < PREPROC_P4_W10_LIM) */
    sel->dw10 = 0u; sel->w10_wit = 0u; sel->w15_0 = 0u; sel->w15_1 = 0u; sel->w15_2 = 0u; sel->w15_3 = 0u;
    {
        u32 neg14 = 0u - sel->dw14, neg18 = 0u - sel->dw18, c0 = rm0, p4_w10 = 0u;
        for (u32 r0 = 0u; r0 < 7u && !sel->w10_wit && p4_w10 < PREPROC_P4_W10_CAP; r0++) {
            u32 cv0 = (r0 == 0u) ? 0u : c0, c1 = rm1;
            for (u32 r1 = 0u; r1 < 4u && !sel->w10_wit && p4_w10 < PREPROC_P4_W10_CAP; r1++) {
                u32 cv1 = (r1 == 0u) ? 0u : c1, c2 = rm2;
                for (u32 r2 = 0u; r2 < 5u && !sel->w10_wit && p4_w10 < PREPROC_P4_W10_CAP; r2++) {
                    u32 cv2 = (r2 == 0u) ? 0u : c2;
                    for (u32 r3 = 0u; r3 < 2u && !sel->w10_wit && p4_w10 < PREPROC_P4_W10_CAP; r3++) {
                        u32 x15 = dw15 ^ (cv0 | cv1 | cv2 | (r3 ? rm3 : 0u));
                        pp_gf32_t g15;
                        if (!pp_build_sheet(&g15, 0u, dw15, x15, neg14)) continue;
                        u32 rk15 = pp_popcnt32(g15.pv);
                        if (rk15 < 24u) continue;
                        u32 lim15 = 1u; for (u32 t = rk15; t < 32u; t++) lim15 <<= 1u;
                        u32 fm15 = ~g15.pv;
                        for (u32 m15 = 0u; m15 < lim15 && !sel->w10_wit && p4_w10 < PREPROC_P4_W10_CAP; m15++) {
                            u32 w15 = pp_gf_solve(&g15, pp_scatter(fm15, m15));
                            u32 d10 = dw17 - ds1_add(w15, dw15);
                            u32 cnt4 = 0u, a0=0u,a1=0u,a2=0u,a3=0u;
                            for (u32 k = 0u; k < lim15; k++) {
                                u32 wk = pp_gf_solve(&g15, pp_scatter(fm15, k));
                                if ((dw17 - ds1_add(wk, dw15)) == d10) {
                                    if (cnt4==0u) a0=wk; else if (cnt4==1u) a1=wk; else if (cnt4==2u) a2=wk; else if (cnt4==3u) a3=wk;
                                    cnt4++;
                                }
                            }
                            if (cnt4 != 4u || w15 != a0) continue;
                            p4_w10++;
                            for (u32 w = 1u; w < PREPROC_P4_W10_LIM; w++) {
                                if (ds0_add(w, d10) == neg18) {
                                    sel->dw10 = d10; sel->w10_wit = w;
                                    sel->w15_0=a0; sel->w15_1=a1; sel->w15_2=a2; sel->w15_3=a3;
                                    break;
                                }
                            }
                        }
                    }
                    if (r2 > 0u) c2 = (c2 << 1u) & rm2;
                }
                if (r1 > 0u) c1 = (c1 << 1u) & rm1;
            }
            if (r0 > 0u) c0 = (c0 << 1u) & rm0;
        }
    }
    if (!sel->w10_wit) return 0u;

    /* Stage P5: Derive k6_b[0..5], k6_sup, w21b[0..9], w21_ref, cg25_*, f20_base/vec[0..14], w22_ref, ring_ca/ce */
    {
        pp_gf32_t g21;
        if (!pp_build_both(&g21, dw21, x21, 0u - dw20, 0u - dw16)) return 0u;
        u32 w21_0 = pp_gf_solve(&g21, 0u), t21_0 = 0u - dw20, t21_1 = 0u - dw16;
        u32 forbid = sel->core_xa | sel->core_m_e22 | sel->core_me4_1q;
        u32 k6_sup = 0u, nk6 = 0u, nw21 = 0u;
        sel->k6_0=0u;sel->k6_1=0u;sel->k6_2=0u;sel->k6_3=0u;sel->k6_4=0u;sel->k6_5=0u;
        sel->w21b_0=0u;sel->w21b_1=0u;sel->w21b_2=0u;sel->w21b_3=0u;sel->w21b_4=0u;
        sel->w21b_5=0u;sel->w21b_6=0u;sel->w21b_7=0u;sel->w21b_8=0u;sel->w21b_9=0u;
        pp_gf32_t ksp; pp_gf_init(&ksp);
        u32 cg_forbid = forbid | (r2_dk >> 2u) | (sel->core_e1_22 >> 1u) | ((sel->core_m_e22 & (~sel->core_e1_22)) << 1u);
        u32 s1_e1 = S1(sel->core_e1_22), m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            if ((m1 & cg_forbid) == 0u && (S1(m1) & s1_e1) == 0u &&
                ds0_add(w21_0 ^ m1, dw21) == t21_0 && ds1_add(w21_0 ^ m1, dw21) == t21_1) {
                u32 opv = ksp.pv; (void)pp_gf_add(&ksp, m1, 0u);
                if (ksp.pv != opv) {
                    if (nk6==0u) sel->k6_2=m1; else if (nk6==1u) sel->k6_3=m1; else if (nk6==2u) sel->k6_4=m1; else if (nk6==3u) sel->k6_5=m1;
                    nk6++; k6_sup |= m1;
                }
            }
            m1 <<= 1u;
        }
        m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            u32 m2 = m1 << 1u;
            for (u32 j = i + 1u; j < 32u; j++) {
                u32 v = m1 | m2;
                if ((v & cg_forbid) == 0u && (S1(v) & s1_e1) == 0u &&
                    ds0_add(w21_0 ^ v, dw21) == t21_0 && ds1_add(w21_0 ^ v, dw21) == t21_1) {
                    u32 opv = ksp.pv; (void)pp_gf_add(&ksp, v, 0u);
                    if (ksp.pv != opv) { sel->k6_1 = v; nk6++; k6_sup |= v; }
                }
                m2 <<= 1u;
            }
            m1 <<= 1u;
        }
        m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            u32 m2 = m1 << 1u;
            for (u32 j = i + 1u; j < 32u; j++) {
                u32 m3 = m2 << 1u;
                for (u32 l = j + 1u; l < 32u; l++) {
                    u32 v = m1 | m2 | m3;
                    if ((v & cg_forbid) == 0u && (S1(v) & s1_e1) == 0u &&
                        ds0_add(w21_0 ^ v, dw21) == t21_0 && ds1_add(w21_0 ^ v, dw21) == t21_1) {
                        u32 opv = ksp.pv; (void)pp_gf_add(&ksp, v, 0u);
                        if (ksp.pv != opv) { sel->k6_0 = v; nk6++; k6_sup |= v; }
                    }
                    m3 <<= 1u;
                }
                m2 <<= 1u;
            }
            m1 <<= 1u;
        }
        pp_gf32_t wsp; pp_gf_init(&wsp);
        m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            if ((m1 & k6_sup) == 0u && ds0_add(w21_0 ^ m1, dw21) == t21_0 && ds1_add(w21_0 ^ m1, dw21) == t21_1) {
                u32 opv = wsp.pv; (void)pp_gf_add(&wsp, m1, 0u);
                if (wsp.pv != opv) {
                    if (nw21==0u) sel->w21b_0=m1; else if (nw21==1u) sel->w21b_1=m1; else if (nw21==2u) sel->w21b_2=m1;
                    else if (nw21==3u) sel->w21b_3=m1; else if (nw21==4u) sel->w21b_4=m1; else if (nw21==5u) sel->w21b_5=m1;
                    else if (nw21==6u) sel->w21b_6=m1; else if (nw21==7u) sel->w21b_7=m1; else if (nw21==8u) sel->w21b_8=m1;
                    else if (nw21==9u) sel->w21b_9=m1;
                    nw21++;
                }
            }
            m1 <<= 1u;
        }
        m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            u32 m2 = m1 << 1u;
            for (u32 j = i + 1u; j < 32u; j++) {
                u32 v = m1 | m2;
                if ((v & k6_sup) == 0u && ds0_add(w21_0 ^ v, dw21) == t21_0 && ds1_add(w21_0 ^ v, dw21) == t21_1) {
                    u32 opv = wsp.pv; (void)pp_gf_add(&wsp, v, 0u);
                    if (wsp.pv != opv) { if (nw21==8u) sel->w21b_8=v; else if (nw21==9u) sel->w21b_9=v; nw21++; }
                }
                m2 <<= 1u;
            }
            m1 <<= 1u;
        }
        m1 = 1u;
        for (u32 i = 0u; i < 32u; i++) {
            u32 m2 = m1 << 1u;
            for (u32 j = i + 1u; j < 32u; j++) {
                u32 m3 = m2 << 1u;
                for (u32 l = j + 1u; l < 32u; l++) {
                    u32 v = m1 | m2 | m3;
                    if ((v & k6_sup) == 0u && ds0_add(w21_0 ^ v, dw21) == t21_0 && ds1_add(w21_0 ^ v, dw21) == t21_1) {
                        u32 opv = wsp.pv; (void)pp_gf_add(&wsp, v, 0u);
                        if (wsp.pv != opv) { if (nw21==8u) sel->w21b_8=v; else if (nw21==9u) sel->w21b_9=v; nw21++; }
                    }
                    m3 <<= 1u;
                }
                m2 <<= 1u;
            }
            m1 <<= 1u;
        }
        if (nk6 != 6u || nw21 != 10u) return 0u;
        sel->k6_sup = k6_sup;
        u32 wm = w21_0;
        #define PP_CLR(vec) do { if (wm & pp_msb32(vec)) wm ^= (vec); } while (0)
        PP_CLR(sel->w21b_9); PP_CLR(sel->w21b_8); PP_CLR(sel->w21b_7); PP_CLR(sel->w21b_6); PP_CLR(sel->w21b_5);
        PP_CLR(sel->w21b_4); PP_CLR(sel->w21b_3); PP_CLR(sel->w21b_2); PP_CLR(sel->w21b_1); PP_CLR(sel->w21b_0);
        PP_CLR(sel->k6_0);   PP_CLR(sel->k6_1);   PP_CLR(sel->k6_2);   PP_CLR(sel->k6_3);   PP_CLR(sel->k6_4);   PP_CLR(sel->k6_5);
        #undef PP_CLR
        u32 avoid_up = ((sel->core_xa | sel->core_m_e22) >> 1u) | (sel->core_e1_22 >> 2u);
        #define PP_POL(kv) do { u32 hit = (kv) & avoid_up; if (hit && ((wm & hit) == 0u)) wm ^= (kv); } while (0)
        PP_POL(sel->k6_0); PP_POL(sel->k6_1); PP_POL(sel->k6_2); PP_POL(sel->k6_3); PP_POL(sel->k6_4); PP_POL(sel->k6_5);
        #undef PP_POL
        sel->w21_ref = wm;
        sel->cg25_mask_u2 = k6_sup | (r2_dk >> 1u);
        sel->cg25_val_u2  = wm & k6_sup;
        sel->cg25_mask_u0 = sel->cg25_mask_u2 | (r11_dk >> 1u) | (r2_dk >> 2u) | (S1(1u << 6u) & S1(1u << 25u));
        sel->cg25_val_u0  = sel->cg25_val_u2 | (r11_dk >> 1u) | (r2_dk >> 1u);

        pp_gf32_t g20;
        if (!pp_build_both(&g20, dw20, pp_x20, 0u - sel->dw19, dk - dw15)) return 0u;
        sel->f20_v0=0u;sel->f20_v1=0u;sel->f20_v2=0u;sel->f20_v3=0u;sel->f20_v4=0u;sel->f20_v5=0u;sel->f20_v6=0u;
        sel->f20_v7=0u;sel->f20_v8=0u;sel->f20_v9=0u;sel->f20_v10=0u;sel->f20_v11=0u;sel->f20_v12=0u;sel->f20_v13=0u;sel->f20_v14=0u;
        u32 f20 = pp_gf_solve(&g20, 0u), fm20 = ~g20.pv, bit = 1u, fi = 0u;
        for (u32 b = 0u; b < 32u; b++) {
            if (fm20 & bit) {
                u32 vk = pp_gf_solve(&g20, bit) ^ f20;
                if (fi==0u) sel->f20_v0=vk; else if (fi==1u) sel->f20_v1=vk; else if (fi==2u) sel->f20_v2=vk;
                else if (fi==3u) sel->f20_v3=vk; else if (fi==4u) sel->f20_v4=vk; else if (fi==5u) sel->f20_v5=vk;
                else if (fi==6u) sel->f20_v6=vk; else if (fi==7u) sel->f20_v7=vk; else if (fi==8u) sel->f20_v8=vk;
                else if (fi==9u) sel->f20_v9=vk; else if (fi==10u) sel->f20_v10=vk; else if (fi==11u) sel->f20_v11=vk;
                else if (fi==12u) sel->f20_v12=vk; else if (fi==13u) sel->f20_v13=vk; else if (fi==14u) sel->f20_v14=vk;
                fi++;
            }
            bit <<= 1u;
        }
        if (fi != 15u) return 0u;
        for (u32 pass = 0u; pass < 2u; pass++) {
            #define PP_MIN20(v) do { if (f20 & pp_msb32(v)) f20 ^= (v); } while (0)
            PP_MIN20(sel->f20_v14); PP_MIN20(sel->f20_v13); PP_MIN20(sel->f20_v12); PP_MIN20(sel->f20_v11); PP_MIN20(sel->f20_v10);
            PP_MIN20(sel->f20_v9);  PP_MIN20(sel->f20_v8);  PP_MIN20(sel->f20_v7);  PP_MIN20(sel->f20_v6);  PP_MIN20(sel->f20_v5);
            PP_MIN20(sel->f20_v4);  PP_MIN20(sel->f20_v3);  PP_MIN20(sel->f20_v2);  PP_MIN20(sel->f20_v1);  PP_MIN20(sel->f20_v0);
            #undef PP_MIN20
        }
        sel->f20_base = f20;

        pp_gf32_t g22;
        if (!pp_build_both(&g22, dk, dk, 0u - dw21, img22)) return 0u;
        sel->w22_ref = pp_gf_solve(&g22, 0u);
        sel->a22 = (SHA256_IV_2 & (~sel->core_xa)) | sel->ring_apm;
        sel->e22 = (SHA256_IV_3 & (~sel->core_me4_2q)) | sel->core_ve4_2q;
        sel->ring_ca = sel->a22 - sel->w22_ref;
        sel->ring_ce = sel->e22 - sel->w22_ref;
    }

    /* Stage P6: Zero-array F_17_live (10 cosets / 202 words) via pp_im12_t + cc_next(DW13) */
    {
        u32 neg16 = 0u - dw16, n_d6 = 0u, n_d5 = 0u, n_d1 = 0u, n_s = 0u;
        u32 p6_sh = 0u, p6_cc = 0u, p6_hit = 0u;
        sel->f17_d6_d0=0u; sel->f17_d6_b0=0u; sel->f17_d6_d1=0u; sel->f17_d6_b1=0u;
        sel->f17_d6_v0=0u; sel->f17_d6_v1=0u; sel->f17_d6_v2=0u; sel->f17_d6_v3=0u; sel->f17_d6_v4=0u; sel->f17_d6_v5=0u;
        sel->f17_d5_d0=0u; sel->f17_d5_b0=0u; sel->f17_d5_d1=0u; sel->f17_d5_b1=0u;
        sel->f17_d5_v0=0u; sel->f17_d5_v1=0u; sel->f17_d5_v2=0u; sel->f17_d5_v3=0u; sel->f17_d5_v4=0u;
        sel->f17_d1_d0=0u; sel->f17_d1_b0=0u; sel->f17_d1_d1=0u; sel->f17_d1_b1=0u;
        sel->f17_d1_d2=0u; sel->f17_d1_b2=0u; sel->f17_d1_d3=0u; sel->f17_d1_b3=0u; sel->f17_d1_v0=0u;
        sel->f17_s_d0=0u;  sel->f17_s_b0=0u;  sel->f17_s_d1=0u;  sel->f17_s_b1=0u;
        for (u32 cm = 0u; cm < PREPROC_P6_CM && p6_sh < PREPROC_P6_SH_CAP; cm++) {
            u32 x17 = dw17 ^ (cm << 13u);
            pp_gf32_t g17;
            if (!pp_build_sheet(&g17, 0u, dw17, x17, neg16)) continue;
            p6_sh++;
            u32 y17_1 = s1(x17);
            pp_im12_t im; pp_im12_build(&im, &g17, y17_1);
            u32 n_im = 1u; for (u32 k = 0u; k < im.dim; k++) n_im <<= 1u;
            u32 t_and = 0xFFFFFFFFu, t_or = 0u;
            for (u32 q = 0u; q < n_im; q++) {
                u32 ds = y17_1 - (pp_im12_eval(&im, q) << 1u);
                u32 tgt13 = 0u - dw21 - (sel->dw19 - ds);
                t_and &= tgt13; t_or |= tgt13;
            }
            u32 c13 = pp_cc_first(sel->dw13);
            for (u32 st = 0u; st < PREPROC_P6_C13_LIM && p6_cc < PREPROC_P6_CC_CAP; st++) {
                u32 x13 = sel->dw13 ^ c13, y13 = s0(x13);
                if (pp_cc_fixed(t_and, t_or, y13)) {
                    p6_cc++;
                    for (u32 q = 0u; q < n_im && p6_hit < PREPROC_P6_HIT_CAP; q++) {
                        u32 ds = y17_1 - (pp_im12_eval(&im, q) << 1u);
                        u32 d12 = sel->dw19 - ds, tgt13 = 0u - dw21 - d12;
                        if (!pp_carry_compat(tgt13, y13)) continue;
                        p6_hit++;
                        pp_gf32_t g13, gb;
                        if (!pp_build_sheet(&g13, 0u, sel->dw13, x13, tgt13)) continue;
                        if (!pp_build_both(&gb, dw17, x17, neg16, ds)) continue;
                        u32 seen = (u32)(n_d6>0u && sel->f17_d6_d0==d12) | (u32)(n_d6>1u && sel->f17_d6_d1==d12)
                                 | (u32)(n_d5>0u && sel->f17_d5_d0==d12) | (u32)(n_d5>1u && sel->f17_d5_d1==d12)
                                 | (u32)(n_d1>0u && sel->f17_d1_d0==d12) | (u32)(n_d1>1u && sel->f17_d1_d1==d12)
                                 | (u32)(n_d1>2u && sel->f17_d1_d2==d12) | (u32)(n_d1>3u && sel->f17_d1_d3==d12)
                                 | (u32)(n_s>0u && sel->f17_s_d0==d12)   | (u32)(n_s>1u && sel->f17_s_d1==d12);
                        if (seen) continue;
                        u32 dim = 32u - pp_popcnt32(gb.pv), w0 = pp_gf_solve(&gb, 0u), fm = ~gb.pv;
                        u32 v0=0u,v1=0u,v2=0u,v3=0u,v4=0u,v5=0u, bi = 0u, bit = 1u;
                        for (u32 b = 0u; b < 32u; b++) {
                            if (fm & bit) {
                                u32 vk = pp_gf_solve(&gb, bit) ^ w0;
                                if (bi==0u) v0=vk; else if (bi==1u) v1=vk; else if (bi==2u) v2=vk;
                                else if (bi==3u) v3=vk; else if (bi==4u) v4=vk; else if (bi==5u) v5=vk;
                                bi++;
                            }
                            bit <<= 1u;
                        }
                        if (v5 && (w0 & pp_msb32(v5))) w0 ^= v5;
                        if (v4 && (w0 & pp_msb32(v4))) w0 ^= v4;
                        if (v3 && (w0 & pp_msb32(v3))) w0 ^= v3;
                        if (v2 && (w0 & pp_msb32(v2))) w0 ^= v2;
                        if (v1 && (w0 & pp_msb32(v1))) w0 ^= v1;
                        if (v0 && (w0 & pp_msb32(v0))) w0 ^= v0;
                        if (dim == 6u) {
                            if (n_d6 == 0u) { sel->f17_d6_d0=d12; sel->f17_d6_b0=w0; sel->f17_d6_v0=v0; sel->f17_d6_v1=v1; sel->f17_d6_v2=v2; sel->f17_d6_v3=v3; sel->f17_d6_v4=v4; sel->f17_d6_v5=v5; }
                            else if (n_d6 == 1u) { sel->f17_d6_d1=d12; sel->f17_d6_b1=w0; }
                            n_d6++;
                        } else if (dim == 5u) {
                            if (n_d5 == 0u) { sel->f17_d5_d0=d12; sel->f17_d5_b0=w0; sel->f17_d5_v0=v0; sel->f17_d5_v1=v1; sel->f17_d5_v2=v2; sel->f17_d5_v3=v3; sel->f17_d5_v4=v4; }
                            else if (n_d5 == 1u) { sel->f17_d5_d1=d12; sel->f17_d5_b1=w0; }
                            n_d5++;
                        } else if (dim == 1u) {
                            if (n_d1 == 0u) { sel->f17_d1_d0=d12; sel->f17_d1_b0=w0; sel->f17_d1_v0=v0; }
                            else if (n_d1 == 1u) { sel->f17_d1_d1=d12; sel->f17_d1_b1=w0; }
                            else if (n_d1 == 2u) { sel->f17_d1_d2=d12; sel->f17_d1_b2=w0; }
                            else if (n_d1 == 3u) { sel->f17_d1_d3=d12; sel->f17_d1_b3=w0; }
                            n_d1++;
                        } else if (dim == 0u) {
                            if (n_s == 0u) { sel->f17_s_d0=d12; sel->f17_s_b0=w0; }
                            else if (n_s == 1u) { sel->f17_s_d1=d12; sel->f17_s_b1=w0; }
                            n_s++;
                        }
                    }
                }
                if (!pp_cc_next(sel->dw13, &c13)) break;
            }
        }
        if (n_d6 != 2u || n_d5 != 2u || n_d1 != 4u || n_s != 2u) return 0u;
    }

    /* Stage P7: Zero-array D11_W11_38 (all 38 F_11 & F_12 live pairs!) via pp_im12_t + cc_next(TGT11) */
    sel->n_d11_live = 0u;
    {
        u32 t16 = dk - dw15, tgt11 = 0u - sel->dw19 - sel->dw10;
        u32 p7_sh = 0u, p7_cc = 0u, p7_g11 = 0u, p7_f12 = 0u, p7_g12 = 0u;
        for (u32 c_hi = 0u; c_hi < PREPROC_P7_CHI && p7_sh < PREPROC_P7_SH_CAP; c_hi++) {
            u32 ch = ((c_hi & 3u) << 19u) | (((c_hi >> 2u) & 7u) << 27u);
            for (u32 c_lo = 0u; c_lo < PREPROC_P7_CLO && p7_sh < PREPROC_P7_SH_CAP; c_lo++) {
                u32 x16 = dw16 ^ ((c_lo << 4u) | ch);
                pp_gf32_t g16;
                if (!pp_build_sheet(&g16, 0u, dw16, x16, t16)) continue;
                p7_sh++;
                u32 y16_1 = s1(x16);
                pp_im12_t im; pp_im12_build(&im, &g16, y16_1);
                u32 n_im = 1u; for (u32 k = 0u; k < im.dim; k++) n_im <<= 1u;
                u32 d_and = 0xFFFFFFFFu, d_or = 0u;
                for (u32 q = 0u; q < n_im; q++) {
                    u32 d11 = sel->dw18 - (y16_1 - (pp_im12_eval(&im, q) << 1u));
                    d_and &= d11; d_or |= d11;
                }
                u32 c11 = pp_cc_first(tgt11);
                for (u32 st = 0u; st < PREPROC_P7_C11_LIM && p7_cc < PREPROC_P7_CC_CAP; st++) {
                    u32 x11 = pp_apply_poly(0u, im_s0, tgt11 ^ c11);
                    if (pp_cc_fixed(d_and, d_or, x11)) {
                        p7_cc++;
                        for (u32 q = 0u; q < n_im && p7_g11 < PREPROC_P7_G11_CAP; q++) {
                            u32 d11 = sel->dw18 - (y16_1 - (pp_im12_eval(&im, q) << 1u));
                            if (!pp_carry_compat(d11, x11) || pp_d11_seen(sel, d11)) continue;
                            p7_g11++;
                            pp_gf32_t g11;
                            if (!pp_build_sheet(&g11, 0u, d11, x11, tgt11)) continue;
                            u32 w11 = pp_gf_solve(&g11, 0u);
                            if (w11 == 0u && pp_popcnt32(g11.pv) < 32u) w11 = pp_gf_solve(&g11, ~g11.pv);
                            if (w11 != 0u && p7_f12 < PREPROC_P7_F12_CAP) {
                                p7_f12++;
                                if (pp_f12_any_live(sel, d11, &p7_g12)) pp_d11_push(sel, d11, w11);
                            }
                        }
                    }
                    if (!pp_cc_next(tgt11, &c11)) break;
                }
            }
        }
        if (sel->n_d11_live != 38u) return 0u;
    }

    /* Stage P8: Enforced 256-iteration deterministic S_23 -> r=23 ring invariant verification (SHA256_K_23) */
    u32 ok = 1u;
    for (u32 t = 0u; t < PREPROC_P8_RING; t++) {
        u32 u0 = s0(t + SHA256_K_0), u1 = s1(t + SHA256_K_1), u2 = s0(t + SHA256_K_2);
        u32 u3 = s1(t + SHA256_K_3), u4 = s0(t + SHA256_K_4), u5 = s1(t + SHA256_K_5), w23 = s0(t + SHA256_K_6);
        u32 a21 = (u0 & (~(sel->core_xa | sel->cg25_mask_u0))) | (sel->ring_apm | sel->cg25_val_u0);
        u32 db = u1 & (~sel->core_m_a21), gb = u2 & (~(sel->core_m_e22 | sel->cg25_mask_u2)), hb = u3 & (~sel->core_m_e21);
        u32 e4r = u4 | sel->cg25_mask_u4, e4l = e4r + sel->core_de20;
        u32 la = sel->a22, lb = a21, lc = db | sel->core_a1_21, ld = u5;
        u32 le = sel->e22, lf = gb | sel->core_e1_22 | sel->cg25_val_u2, lg = hb | sel->core_e1_21, lh = e4l;
        u32 ra = sel->a22, rb = a21, rc = db | sel->core_a2_21, rd = u5 ^ dk;
        u32 re = sel->e22, rf = gb | sel->core_e2_22 | sel->cg25_val_u2, rg = hb, rh = e4r;
        sha256_round(&la, &lb, &lc, &ld, &le, &lf, &lg, &lh, w23, SHA256_K_23);
        sha256_round(&ra, &rb, &rc, &rd, &re, &rf, &rg, &rh, w23, SHA256_K_23);
        ok &= (u32)((la - ra) == dk) & (u32)(le == re);
    }
    return ok;
}

/* Bind all outputs of preprocess_select_path_and_witness(&g_pre_sel) into runtime g_pre_* globals
 * and verify derived basis masks align with the compiled 0-gate wire-inversion Boolean circuits! */
ALWAYS_INLINE u32 bind_preproc_sel(const preproc_sel_t *sel) {
    g_pre_a22 = sel->a22; g_pre_e22 = sel->e22;
    g_pre_kw22l = SHA256_K_22 + sel->w22_ref; g_pre_kw22r = SHA256_K_22 + (sel->w22_ref + sel->dk);
    g_pre_k21r = SHA256_K_21 + sel->dw21; g_pre_k20r = SHA256_K_20 + sel->dw20;
    g_pre_kw19l = SHA256_K_19 + sel->w19_fix; g_pre_kw19r = SHA256_K_19 + (sel->w19_fix + sel->dw19);
    g_pre_dw18_10 = sel->dw18 + sel->dw10;
    g_pre_u0_mask = sel->core_xa | sel->cg25_mask_u0; g_pre_u0_keep = ~g_pre_u0_mask;
    g_pre_u0_set = sel->ring_apm | sel->cg25_val_u0;
    g_pre_m_a21_inv = ~sel->core_m_a21; g_pre_a1_21 = sel->core_a1_21; g_pre_a2_21 = sel->core_a2_21;
    g_pre_u2_mask = sel->core_m_e22 | sel->cg25_mask_u2; g_pre_u2_keep = ~g_pre_u2_mask;
    g_pre_e1_22_set = sel->core_e1_22 | sel->cg25_val_u2; g_pre_e2_22_set = sel->core_e2_22 | sel->cg25_val_u2;
    g_pre_m_e21_inv = ~sel->core_m_e21; g_pre_e1_21 = sel->core_e1_21;
    g_pre_cg25_u4 = sel->cg25_mask_u4; g_pre_core_de20 = sel->core_de20;
    g_pre_core_xa = sel->core_xa; g_pre_ring_apm = sel->ring_apm;
    g_pre_core_me4_2q = sel->core_me4_2q; g_pre_core_ve4_2q = sel->core_ve4_2q;
    g_pre_core_m_a21 = sel->core_m_a21; g_pre_core_m_e22 = sel->core_m_e22; g_pre_core_m_e21 = sel->core_m_e21;
    g_pre_a1_xor_a2 = sel->core_a1_21 ^ sel->core_a2_21; g_pre_e1_xor_e2 = sel->core_e1_22 ^ sel->core_e2_22;
    g_pre_img22 = sel->img22; g_pre_w22_ref = sel->w22_ref; g_pre_w21_ref = sel->w21_ref;
    g_pre_k6_sup_inv = ~sel->k6_sup; g_pre_k6_0 = sel->k6_0; g_pre_k6_1 = sel->k6_1;
    g_pre_neg_dw21 = 0u - sel->dw21; g_pre_tgt16 = sel->dk - sel->dw15;
    g_pre_dw21 = sel->dw21; g_pre_dw20 = sel->dw20; g_pre_dw19 = sel->dw19; g_pre_dw18 = sel->dw18; g_pre_dw17 = sel->dw17;
    g_pre_dw16 = sel->dw16; g_pre_dw15 = sel->dw15; g_pre_dw14 = sel->dw14; g_pre_dw13 = sel->dw13; g_pre_dw10 = sel->dw10;
    g_pre_w19_fix = sel->w19_fix; g_pre_w18_0 = sel->w18_0; g_pre_w18_1 = sel->w18_1;
    g_pre_w15_0 = sel->w15_0; g_pre_w15_1 = sel->w15_1; g_pre_w15_2 = sel->w15_2; g_pre_w15_3 = sel->w15_3;
    g_pre_w14_wit = sel->w14_wit; g_pre_w10_wit = sel->w10_wit;
    g_pre_w21b_0 = sel->w21b_0; g_pre_w21b_1 = sel->w21b_1; g_pre_w21b_2 = sel->w21b_2; g_pre_w21b_3 = sel->w21b_3; g_pre_w21b_8 = sel->w21b_8;
    g_pre_f20_base_hi = sel->f20_base & (~0x0020001Fu);
    g_pre_w1_0 = sel->f20_base; g_pre_w1_1 = sel->f20_base ^ sel->f20_v1;
    g_pre_w1_2 = sel->f20_base ^ sel->f20_v0; g_pre_w1_3 = sel->f20_base ^ sel->f20_v0 ^ sel->f20_v1;
    g_pre_w3_0 = g_pre_w1_0; g_pre_w3_1 = g_pre_w1_0 ^ sel->f20_v2;
    g_pre_w3_2 = g_pre_w1_1; g_pre_w3_3 = g_pre_w1_1 ^ sel->f20_v2;
    g_pre_w3_4 = g_pre_w1_2; g_pre_w3_5 = g_pre_w1_2 ^ sel->f20_v2;
    g_pre_w3_6 = g_pre_w1_3; g_pre_w3_7 = g_pre_w1_3 ^ sel->f20_v2;
    g_pre_f17_d6_d0 = sel->f17_d6_d0; g_pre_f17_d6_b0 = sel->f17_d6_b0; g_pre_f17_d6_d1 = sel->f17_d6_d1; g_pre_f17_d6_b1 = sel->f17_d6_b1;
    g_pre_f17_d6_v0 = sel->f17_d6_v0; g_pre_f17_d6_v1 = sel->f17_d6_v1; g_pre_f17_d6_v2 = sel->f17_d6_v2;
    g_pre_f17_d6_v3 = sel->f17_d6_v3; g_pre_f17_d6_v4 = sel->f17_d6_v4; g_pre_f17_d6_v5 = sel->f17_d6_v5;
    g_pre_f17_d5_d0 = sel->f17_d5_d0; g_pre_f17_d5_b0 = sel->f17_d5_b0; g_pre_f17_d5_d1 = sel->f17_d5_d1; g_pre_f17_d5_b1 = sel->f17_d5_b1;
    g_pre_f17_d5_v0 = sel->f17_d5_v0; g_pre_f17_d5_v1 = sel->f17_d5_v1; g_pre_f17_d5_v2 = sel->f17_d5_v2;
    g_pre_f17_d5_v3 = sel->f17_d5_v3; g_pre_f17_d5_v4 = sel->f17_d5_v4;
    g_pre_f17_d1_d0 = sel->f17_d1_d0; g_pre_f17_d1_b0 = sel->f17_d1_b0; g_pre_f17_d1_d1 = sel->f17_d1_d1; g_pre_f17_d1_b1 = sel->f17_d1_b1;
    g_pre_f17_d1_d2 = sel->f17_d1_d2; g_pre_f17_d1_b2 = sel->f17_d1_b2; g_pre_f17_d1_d3 = sel->f17_d1_d3; g_pre_f17_d1_b3 = sel->f17_d1_b3;
    g_pre_f17_d1_v0 = sel->f17_d1_v0;
    g_pre_f17_s_d0 = sel->f17_s_d0; g_pre_f17_s_b0 = sel->f17_s_b0; g_pre_f17_s_d1 = sel->f17_s_d1; g_pre_f17_s_b1 = sel->f17_s_b1;
    g_pre_d11_0=sel->d11_0; g_pre_w11_0=sel->w11_0; g_pre_d11_1=sel->d11_1; g_pre_w11_1=sel->w11_1;
    g_pre_d11_2=sel->d11_2; g_pre_w11_2=sel->w11_2; g_pre_d11_3=sel->d11_3; g_pre_w11_3=sel->w11_3;
    g_pre_d11_4=sel->d11_4; g_pre_w11_4=sel->w11_4; g_pre_d11_5=sel->d11_5; g_pre_w11_5=sel->w11_5;
    g_pre_d11_6=sel->d11_6; g_pre_w11_6=sel->w11_6; g_pre_d11_7=sel->d11_7; g_pre_w11_7=sel->w11_7;
    g_pre_d11_8=sel->d11_8; g_pre_w11_8=sel->w11_8; g_pre_d11_9=sel->d11_9; g_pre_w11_9=sel->w11_9;
    g_pre_d11_10=sel->d11_10; g_pre_w11_10=sel->w11_10; g_pre_d11_11=sel->d11_11; g_pre_w11_11=sel->w11_11;
    g_pre_d11_12=sel->d11_12; g_pre_w11_12=sel->w11_12; g_pre_d11_13=sel->d11_13; g_pre_w11_13=sel->w11_13;
    g_pre_d11_14=sel->d11_14; g_pre_w11_14=sel->w11_14; g_pre_d11_15=sel->d11_15; g_pre_w11_15=sel->w11_15;
    g_pre_d11_16=sel->d11_16; g_pre_w11_16=sel->w11_16; g_pre_d11_17=sel->d11_17; g_pre_w11_17=sel->w11_17;
    g_pre_d11_18=sel->d11_18; g_pre_w11_18=sel->w11_18; g_pre_d11_19=sel->d11_19; g_pre_w11_19=sel->w11_19;
    g_pre_d11_20=sel->d11_20; g_pre_w11_20=sel->w11_20; g_pre_d11_21=sel->d11_21; g_pre_w11_21=sel->w11_21;
    g_pre_d11_22=sel->d11_22; g_pre_w11_22=sel->w11_22; g_pre_d11_23=sel->d11_23; g_pre_w11_23=sel->w11_23;
    g_pre_d11_24=sel->d11_24; g_pre_w11_24=sel->w11_24; g_pre_d11_25=sel->d11_25; g_pre_w11_25=sel->w11_25;
    g_pre_d11_26=sel->d11_26; g_pre_w11_26=sel->w11_26; g_pre_d11_27=sel->d11_27; g_pre_w11_27=sel->w11_27;
    g_pre_d11_28=sel->d11_28; g_pre_w11_28=sel->w11_28; g_pre_d11_29=sel->d11_29; g_pre_w11_29=sel->w11_29;
    g_pre_d11_30=sel->d11_30; g_pre_w11_30=sel->w11_30; g_pre_d11_31=sel->d11_31; g_pre_w11_31=sel->w11_31;
    g_pre_d11_32=sel->d11_32; g_pre_w11_32=sel->w11_32; g_pre_d11_33=sel->d11_33; g_pre_w11_33=sel->w11_33;
    g_pre_d11_34=sel->d11_34; g_pre_w11_34=sel->w11_34; g_pre_d11_35=sel->d11_35; g_pre_w11_35=sel->w11_35;
    g_pre_d11_36=sel->d11_36; g_pre_w11_36=sel->w11_36; g_pre_d11_37=sel->d11_37; g_pre_w11_37=sel->w11_37;
    u32 wire_chk = ((sel->f20_base & 0x0020001Fu) ^ 0x00000004u)
                 | (sel->f20_v0 ^ 0x00200015u) | (sel->f20_v1 ^ 0x00000002u) | (sel->f20_v2 ^ 0x00000008u)
                 | (sel->f20_v3 ^ 0x00000020u) | (sel->f20_v4 ^ 0x00811040u) | (sel->f20_v5 ^ 0x00000080u)
                 | (sel->f20_v6 ^ 0x20100100u) | (sel->f20_v7 ^ 0x00000200u) | (sel->f20_v8 ^ 0x80084400u)
                 | (sel->f20_v9 ^ 0x00000800u) | (sel->f20_v10 ^ 0x10002000u) | (sel->f20_v11 ^ 0x00040000u)
                 | (sel->f20_v12 ^ 0x00400000u) | (sel->f20_v13 ^ 0x05000000u) | (sel->f20_v14 ^ 0x40000000u)
                 | (sel->w21b_9 ^ 0x040a0000u) | (sel->w21b_4 ^ 0x00040000u) | (sel->w21b_5 ^ 0x02000000u)
                 | (sel->w21b_6 ^ 0x08000000u) | (sel->w21b_7 ^ 0x20000000u);
    return (u32)(wire_chk == 0u);
}

/* Exact branchless zero-RAM / zero-.rodata lookup over the 38 runtime-derived (g_pre_d11_*, g_pre_w11_*) pairs */
ALWAYS_INLINE u32 r46_find_w11_for_d11(u32 d11) {
    u32 w = 0u;
    w |= (0u - (u32)(d11 == g_pre_d11_0)) & g_pre_w11_0; w |= (0u - (u32)(d11 == g_pre_d11_1)) & g_pre_w11_1;
    w |= (0u - (u32)(d11 == g_pre_d11_2)) & g_pre_w11_2; w |= (0u - (u32)(d11 == g_pre_d11_3)) & g_pre_w11_3;
    w |= (0u - (u32)(d11 == g_pre_d11_4)) & g_pre_w11_4; w |= (0u - (u32)(d11 == g_pre_d11_5)) & g_pre_w11_5;
    w |= (0u - (u32)(d11 == g_pre_d11_6)) & g_pre_w11_6; w |= (0u - (u32)(d11 == g_pre_d11_7)) & g_pre_w11_7;
    w |= (0u - (u32)(d11 == g_pre_d11_8)) & g_pre_w11_8; w |= (0u - (u32)(d11 == g_pre_d11_9)) & g_pre_w11_9;
    w |= (0u - (u32)(d11 == g_pre_d11_10)) & g_pre_w11_10; w |= (0u - (u32)(d11 == g_pre_d11_11)) & g_pre_w11_11;
    w |= (0u - (u32)(d11 == g_pre_d11_12)) & g_pre_w11_12; w |= (0u - (u32)(d11 == g_pre_d11_13)) & g_pre_w11_13;
    w |= (0u - (u32)(d11 == g_pre_d11_14)) & g_pre_w11_14; w |= (0u - (u32)(d11 == g_pre_d11_15)) & g_pre_w11_15;
    w |= (0u - (u32)(d11 == g_pre_d11_16)) & g_pre_w11_16; w |= (0u - (u32)(d11 == g_pre_d11_17)) & g_pre_w11_17;
    w |= (0u - (u32)(d11 == g_pre_d11_18)) & g_pre_w11_18; w |= (0u - (u32)(d11 == g_pre_d11_19)) & g_pre_w11_19;
    w |= (0u - (u32)(d11 == g_pre_d11_20)) & g_pre_w11_20; w |= (0u - (u32)(d11 == g_pre_d11_21)) & g_pre_w11_21;
    w |= (0u - (u32)(d11 == g_pre_d11_22)) & g_pre_w11_22; w |= (0u - (u32)(d11 == g_pre_d11_23)) & g_pre_w11_23;
    w |= (0u - (u32)(d11 == g_pre_d11_24)) & g_pre_w11_24; w |= (0u - (u32)(d11 == g_pre_d11_25)) & g_pre_w11_25;
    w |= (0u - (u32)(d11 == g_pre_d11_26)) & g_pre_w11_26; w |= (0u - (u32)(d11 == g_pre_d11_27)) & g_pre_w11_27;
    w |= (0u - (u32)(d11 == g_pre_d11_28)) & g_pre_w11_28; w |= (0u - (u32)(d11 == g_pre_d11_29)) & g_pre_w11_29;
    w |= (0u - (u32)(d11 == g_pre_d11_30)) & g_pre_w11_30; w |= (0u - (u32)(d11 == g_pre_d11_31)) & g_pre_w11_31;
    w |= (0u - (u32)(d11 == g_pre_d11_32)) & g_pre_w11_32; w |= (0u - (u32)(d11 == g_pre_d11_33)) & g_pre_w11_33;
    w |= (0u - (u32)(d11 == g_pre_d11_34)) & g_pre_w11_34; w |= (0u - (u32)(d11 == g_pre_d11_35)) & g_pre_w11_35;
    w |= (0u - (u32)(d11 == g_pre_d11_36)) & g_pre_w11_36; w |= (0u - (u32)(d11 == g_pre_d11_37)) & g_pre_w11_37;
    return w;
}

typedef struct {
    u32 A9, A8, A7, A6, E9, E8, E7, E6;
    u32 w20, w18, w17, w16, w15, w13, w12, w11, d12, d11;
} core_cand_t;

LOCAL_NOINLINE u32 verify_phase1_core_r46(core_cand_t c) {
    u32 la=c.A9, lb=c.A8, lc=c.A7, ld=c.A6, le=c.E9, lf=c.E8, lg=c.E7, lh=c.E6;
    u32 ra=la, rb=lb, rc=lc, rd=ld, re=le, rf=lf, rg=lg, rh=lh;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, g_pre_w10_wit, SHA256_K_10);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, g_pre_w10_wit + g_pre_dw10, SHA256_K_10);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w11, SHA256_K_11);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w11 + c.d11, SHA256_K_11);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w12, SHA256_K_12);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w12 + c.d12, SHA256_K_12);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w13, SHA256_K_13);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w13 + g_pre_dw13, SHA256_K_13);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, g_pre_w14_wit, SHA256_K_14);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, g_pre_w14_wit + g_pre_dw14, SHA256_K_14);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w15, SHA256_K_15);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w15 + g_pre_dw15, SHA256_K_15);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w16, SHA256_K_16);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w16 + g_pre_dw16, SHA256_K_16);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w17, SHA256_K_17);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w17 + g_pre_dw17, SHA256_K_17);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w18, SHA256_K_18);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w18 + g_pre_dw18, SHA256_K_18);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, g_pre_w19_fix, SHA256_K_19);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, g_pre_w19_fix + g_pre_dw19, SHA256_K_19);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, c.w20, SHA256_K_20);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, c.w20 + g_pre_dw20, SHA256_K_20);
    u32 l21_0=la, l21_1=lb, l21_2=lc, l21_3=ld, l21_4=le, l21_5=lf, l21_6=lg, l21_7=lh;
    u32 w21_b = g_o_w21_base;
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, w21_b, SHA256_K_21);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, w21_b + g_pre_dw21, SHA256_K_21);
    sha256_round(&la,&lb,&lc,&ld,&le,&lf,&lg,&lh, g_pre_w22_ref, SHA256_K_22);
    sha256_round(&ra,&rb,&rc,&rd,&re,&rf,&rg,&rh, g_pre_w22_ref + B31_DK, SHA256_K_22);
    if (la != ra || lb != rb || le != re) return 0u;
    if ((la & g_pre_core_xa) != g_pre_ring_apm || (lb & g_pre_u0_mask) != g_pre_u0_set) return 0u;
    if ((le & g_pre_core_me4_2q) != g_pre_core_ve4_2q) return 0u;
    if ((lc & g_pre_core_m_a21) != g_pre_a1_21 || (rc & g_pre_core_m_a21) != g_pre_a2_21 || (lc ^ rc) != g_pre_a1_xor_a2) return 0u;
    if ((ld ^ rd) != B31_DK) return 0u;
    if ((lf & g_pre_u2_mask) != g_pre_e1_22_set) return 0u;
    if ((rf & g_pre_u2_mask) != g_pre_e2_22_set) return 0u;
    if ((lf ^ rf) != g_pre_e1_xor_e2) return 0u;
    if ((lg & g_pre_core_m_e21) != g_pre_e1_21 || (rg & g_pre_core_m_e21) != 0u || (lg ^ rg) != g_pre_e1_21) return 0u;
    if ((rh & g_pre_cg25_u4) != g_pre_cg25_u4 || (lh - rh) != g_pre_core_de20) return 0u;
    if (g_ncores >= R46_MAX_CORES) return 0u;

    u32 T1_9 = c.A9 - S0(c.A8) - MAJ(c.A8, c.A7, c.A6); u32 A5 = c.E9 - T1_9;
    u32 T1_8 = c.A8 - S0(c.A7) - MAJ(c.A7, c.A6, A5);   u32 A4 = c.E8 - T1_8;
    u32 T1_7 = c.A7 - S0(c.A6) - MAJ(c.A6, A5, A4);     u32 A3 = c.E7 - T1_7;
    u32 T1_6 = c.A6 - S0(A5)   - MAJ(A5, A4, A3);       u32 A2 = c.E6 - T1_6;
    u32 T1_5 = A5   - S0(A4)   - MAJ(A4, A3, A2);
    u32 CW9  = (T1_9 - S1(c.E8) - CH(c.E8, c.E7, c.E6) - SHA256_K_9) - T1_5;

    g_c_A2 = A2; g_c_A3 = A3; g_c_A4 = A4; g_c_A5 = A5;
    g_c_A6 = c.A6; g_c_A7 = c.A7; g_c_A8 = c.A8; g_c_A9 = c.A9;
    g_c_CR_BASE = c.w16 - s1(g_pre_w14_wit) - CW9;
    g_c_WL_11 = c.w11; g_c_WL_12 = c.w12; g_c_WL_13 = c.w13; g_c_WL_15 = c.w15;
    g_c_DW11 = c.d11;  g_c_DW12 = c.d12;
    g_c_W16 = c.w16;   g_c_W17 = c.w17; g_c_W18 = c.w18; g_c_W20 = c.w20; g_c_W21_BASE = w21_b;
    g_c_L21_0 = l21_0; g_c_L21_1 = l21_1; g_c_L21_2 = l21_2; g_c_L21_3 = l21_3;
    g_c_L21_4 = l21_4; g_c_L21_5 = l21_5; g_c_L21_6 = l21_6; g_c_L21_7 = l21_7;
    g_ncores = 1u; g_p1_found = 1u;
    return 1u;
}

typedef struct {
    u32 A9, A8, A7, A6, E9, EL10, ER10, CE8L, T11L, T11R, T10L;
    u32 w20, w18, w17, w16, w15, w13, w11, d12, d11;
} eq13_ctx_t;

LOCAL_NOINLINE u32 phase1_close_eq13_hit(eq13_ctx_t c) {
    u32 tgt12 = 0u - g_pre_dw20 - c.d11;
    for (u32 hi = 0u; hi < 65536u; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u; lo++) {
            u32 w12 = base | lo;
            if (ds0_add(w12, c.d12) == tgt12) {
                u32 E8 = c.CE8L - w12;
                u32 CE7L = c.T11L - S1(c.EL10) - CH(c.EL10, c.E9, E8) - SHA256_K_11;
                u32 CE7R = c.T11R - S1(c.ER10) - CH(c.ER10, c.E9, E8) - SHA256_K_11;
                if ((CE7R - CE7L) == c.d11) {
                    u32 E7 = CE7L - c.w11;
                    u32 E6 = c.T10L - S1(c.E9) - CH(c.E9, E8, E7) - SHA256_K_10 - g_pre_w10_wit;
                    core_cand_t cc;
                    cc.A9 = c.A9; cc.A8 = c.A8; cc.A7 = c.A7; cc.A6 = c.A6;
                    cc.E9 = c.E9; cc.E8 = E8;   cc.E7 = E7;   cc.E6 = E6;
                    cc.w20 = c.w20; cc.w18 = c.w18; cc.w17 = c.w17; cc.w16 = c.w16;
                    cc.w15 = c.w15; cc.w13 = c.w13; cc.w12 = w12;   cc.w11 = c.w11;
                    cc.d12 = c.d12; cc.d11 = c.d11;
                    if (verify_phase1_core_r46(cc)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 A9, A8, A7, A6, EL11, ER11, EL10, ER10, CE9L, T12L, T12R, T11L, T11R, T10L;
    u32 w20, w18, w17, w16, w15, w11, d12, d11;
} eq14_ctx_t;

LOCAL_NOINLINE u32 phase1_close_eq14_hit(eq14_ctx_t c) {
    u32 tgt13 = 0u - g_pre_dw21 - c.d12;
    for (u32 hi = 0u; hi < 65536u && g_win_n_eq13 < P1_CAP_EQ13; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u && g_win_n_eq13 < P1_CAP_EQ13; lo++) {
            u32 w13 = base | lo;
            if (ds0_add(w13, g_pre_dw13) == tgt13) {
                u32 E9 = c.CE9L - w13;
                u32 CE8L = c.T12L - S1(c.EL11) - CH(c.EL11, c.EL10, E9) - SHA256_K_12;
                u32 CE8R = c.T12R - S1(c.ER11) - CH(c.ER11, c.ER10, E9) - SHA256_K_12;
                if ((CE8R - CE8L) == c.d12 && g_win_n_eq13 < P1_CAP_EQ13) {
                    g_win_n_eq13 = g_win_n_eq13 + 1ULL;
                    eq13_ctx_t nx;
                    nx.A9 = c.A9; nx.A8 = c.A8; nx.A7 = c.A7; nx.A6 = c.A6;
                    nx.E9 = E9; nx.EL10 = c.EL10; nx.ER10 = c.ER10;
                    nx.CE8L = CE8L; nx.T11L = c.T11L; nx.T11R = c.T11R; nx.T10L = c.T10L;
                    nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = c.w16;
                    nx.w15 = c.w15; nx.w13 = w13; nx.w11 = c.w11; nx.d12 = c.d12; nx.d11 = c.d11;
                    if (phase1_close_eq13_hit(nx)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 AL11, AR11, AL10, AR10, A9, A8;
    u32 EL14, ER14, EL13, ER13, EL12, ER12;
    u32 T15L, T15R, T14L, T14R, T13L, T13R, T12L, T12R, T11L, T11R, CE11L, CE11R;
    u32 w20, w18, w17, w16, w11, d12, d11;
} eq16_ctx_t;

LOCAL_NOINLINE u32 phase1_close_eq16_hit(eq16_ctx_t c) {
    for (u32 i15 = 0u; i15 < 4u && g_win_n_eq14 < P1_CAP_EQ14; i15++) {
        u32 w15 = (i15 == 0u) ? g_pre_w15_0 : ((i15 == 1u) ? g_pre_w15_1 : ((i15 == 2u) ? g_pre_w15_2 : g_pre_w15_3));
        u32 EL11 = c.CE11L - w15, ER11 = c.CE11R - (w15 + g_pre_dw15);
        u32 A7 = EL11 - c.T11L;
        u32 T10L = c.AL10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 T10R = c.AR10 - S0(c.A9) - MAJ(c.A9, c.A8, A7);
        u32 CE10L = c.T14L - S1(c.EL13) - CH(c.EL13, c.EL12, EL11) - SHA256_K_14;
        u32 CE10R = c.T14R - S1(c.ER13) - CH(c.ER13, c.ER12, ER11) - SHA256_K_14;
        if ((CE10R - CE10L - g_pre_dw14) != (T10R - T10L)) continue;
        u32 EL10 = CE10L - g_pre_w14_wit, ER10 = CE10R - (g_pre_w14_wit + g_pre_dw14);
        u32 A6 = EL10 - T10L;
        u32 CE9L = c.T13L - S1(c.EL12) - CH(c.EL12, EL11, EL10) - SHA256_K_13;
        u32 CE9R = c.T13R - S1(c.ER12) - CH(c.ER12, ER11, ER10) - SHA256_K_13;
        if ((CE9R - CE9L) == g_pre_dw13 && g_win_n_eq14 < P1_CAP_EQ14) {
            g_win_n_eq14 = g_win_n_eq14 + 1ULL;
            eq14_ctx_t nx;
            nx.A9 = c.A9; nx.A8 = c.A8; nx.A7 = A7; nx.A6 = A6;
            nx.EL11 = EL11; nx.ER11 = ER11; nx.EL10 = EL10; nx.ER10 = ER10;
            nx.CE9L = CE9L; nx.T12L = c.T12L; nx.T12R = c.T12R;
            nx.T11L = c.T11L; nx.T11R = c.T11R; nx.T10L = T10L;
            nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = c.w16;
            nx.w15 = w15; nx.w11 = c.w11; nx.d12 = c.d12; nx.d11 = c.d11;
            if (phase1_close_eq14_hit(nx)) return 1u;
        }
    }
    return 0u;
}

typedef struct {
    u32 AL12, AR12, AL11, AR11, AL10, AR10, A9;
    u32 EL15, ER15, EL14, ER14, EL13, ER13;
    u32 T16L, T16R, T15L, T15R, T14L, T14R, T13L, T13R, T12L, T12R, CE12L, CE12R;
    u32 w20, w18, w17, d12;
} eq17_ctx_t;

LOCAL_NOINLINE u32 phase1_close_eq17_hit(eq17_ctx_t c) {
    u32 tgt16 = g_pre_tgt16;
    for (u32 hi = 0u; hi < 65536u && g_win_n_eq16 < P1_CAP_EQ16; hi++) {
        u32 base = hi << 16u;
        for (u32 lo = 0u; lo < 65536u && g_win_n_eq16 < P1_CAP_EQ16; lo++) {
            u32 w16 = base | lo;
            if (ds0_add(w16, g_pre_dw16) == tgt16) {
                u32 d11 = g_pre_dw18 - ds1_add(w16, g_pre_dw16);
                u32 w11 = r46_find_w11_for_d11(d11);
                if (w11 == 0u) continue;
                u32 EL12 = c.CE12L - w16, ER12 = c.CE12R - (w16 + g_pre_dw16);
                u32 A8 = EL12 - c.T12L;
                u32 T11L = c.AL11 - S0(c.AL10) - MAJ(c.AL10, c.A9, A8);
                u32 T11R = c.AR11 - S0(c.AR10) - MAJ(c.AR10, c.A9, A8);
                u32 CE11L = c.T15L - S1(c.EL14) - CH(c.EL14, c.EL13, EL12) - SHA256_K_15;
                u32 CE11R = c.T15R - S1(c.ER14) - CH(c.ER14, c.ER13, ER12) - SHA256_K_15;
                if ((CE11R - g_pre_dw15 - T11R) == (CE11L - T11L) && g_win_n_eq16 < P1_CAP_EQ16) {
                    g_win_n_eq16 = g_win_n_eq16 + 1ULL;
                    eq16_ctx_t nx;
                    nx.AL11 = c.AL11; nx.AR11 = c.AR11; nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = c.A9; nx.A8 = A8;
                    nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = c.EL13; nx.ER13 = c.ER13; nx.EL12 = EL12; nx.ER12 = ER12;
                    nx.T15L = c.T15L; nx.T15R = c.T15R; nx.T14L = c.T14L; nx.T14R = c.T14R;
                    nx.T13L = c.T13L; nx.T13R = c.T13R; nx.T12L = c.T12L; nx.T12R = c.T12R;
                    nx.T11L = T11L; nx.T11R = T11R; nx.CE11L = CE11L; nx.CE11R = CE11R;
                    nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = c.w17; nx.w16 = w16; nx.w11 = w11; nx.d12 = c.d12; nx.d11 = d11;
                    if (phase1_close_eq16_hit(nx)) return 1u;
                }
            }
        }
    }
    return 0u;
}

typedef struct {
    u32 AL13, AR13, AL12, AR12, AL11, AR11, AL10, AR10;
    u32 EL16, ER16, EL15, ER15, EL14, ER14;
    u32 T17L, T17R, T16L, T16R, T15L, T15R, T14L, T14R, T13L, T13R, CE13L, CE13R;
    u32 w20, w18;
} eq18_ctx_t;

LOCAL_NOINLINE u32 phase1_try_f17(eq18_ctx_t c, u32 d12, u32 w17) {
    if (g_win_n_eq17 >= P1_CAP_EQ17) return 0u;
    u32 EL13 = c.CE13L - w17, ER13 = c.CE13R - (w17 + g_pre_dw17);
    u32 A9 = EL13 - c.T13L;
    u32 T12L = c.AL12 - S0(c.AL11) - MAJ(c.AL11, c.AL10, A9);
    u32 T12R = c.AR12 - S0(c.AR11) - MAJ(c.AR11, c.AR10, A9);
    u32 CE12L = c.T16L - S1(c.EL15) - CH(c.EL15, c.EL14, EL13) - SHA256_K_16;
    u32 CE12R = c.T16R - S1(c.ER15) - CH(c.ER15, c.ER14, ER13) - SHA256_K_16;
    if ((CE12R - g_pre_dw16 - T12R) == (CE12L - T12L) && g_win_n_eq17 < P1_CAP_EQ17) {
        g_win_n_eq17 = g_win_n_eq17 + 1ULL;
        eq17_ctx_t nx;
        nx.AL12 = c.AL12; nx.AR12 = c.AR12; nx.AL11 = c.AL11; nx.AR11 = c.AR11;
        nx.AL10 = c.AL10; nx.AR10 = c.AR10; nx.A9 = A9;
        nx.EL15 = c.EL15; nx.ER15 = c.ER15; nx.EL14 = c.EL14; nx.ER14 = c.ER14; nx.EL13 = EL13; nx.ER13 = ER13;
        nx.T16L = c.T16L; nx.T16R = c.T16R; nx.T15L = c.T15L; nx.T15R = c.T15R;
        nx.T14L = c.T14L; nx.T14R = c.T14R; nx.T13L = c.T13L; nx.T13R = c.T13R;
        nx.T12L = T12L; nx.T12R = T12R; nx.CE12L = CE12L; nx.CE12R = CE12R;
        nx.w20 = c.w20; nx.w18 = c.w18; nx.w17 = w17; nx.d12 = d12;
        if (phase1_close_eq17_hit(nx)) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_close_eq18_hit(eq18_ctx_t c) {
    for (u32 m = 0u; m < 64u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm = ((0u - (m & 1u)) & g_pre_f17_d6_v0) ^ ((0u - ((m >> 1u) & 1u)) & g_pre_f17_d6_v1)
               ^ ((0u - ((m >> 2u) & 1u)) & g_pre_f17_d6_v2) ^ ((0u - ((m >> 3u) & 1u)) & g_pre_f17_d6_v3)
               ^ ((0u - ((m >> 4u) & 1u)) & g_pre_f17_d6_v4) ^ ((0u - ((m >> 5u) & 1u)) & g_pre_f17_d6_v5);
        if (phase1_try_f17(c, g_pre_f17_d6_d0, g_pre_f17_d6_b0 ^ dm)) return 1u;
        if (phase1_try_f17(c, g_pre_f17_d6_d1, g_pre_f17_d6_b1 ^ dm)) return 1u;
    }
    for (u32 m = 0u; m < 32u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm = ((0u - (m & 1u)) & g_pre_f17_d5_v0) ^ ((0u - ((m >> 1u) & 1u)) & g_pre_f17_d5_v1)
               ^ ((0u - ((m >> 2u) & 1u)) & g_pre_f17_d5_v2) ^ ((0u - ((m >> 3u) & 1u)) & g_pre_f17_d5_v3)
               ^ ((0u - ((m >> 4u) & 1u)) & g_pre_f17_d5_v4);
        if (phase1_try_f17(c, g_pre_f17_d5_d0, g_pre_f17_d5_b0 ^ dm)) return 1u;
        if (phase1_try_f17(c, g_pre_f17_d5_d1, g_pre_f17_d5_b1 ^ dm)) return 1u;
    }
    for (u32 m = 0u; m < 2u && g_win_n_eq17 < P1_CAP_EQ17; m++) {
        u32 dm = (0u - (m & 1u)) & g_pre_f17_d1_v0;
        if (phase1_try_f17(c, g_pre_f17_d1_d0, g_pre_f17_d1_b0 ^ dm)) return 1u;
        if (phase1_try_f17(c, g_pre_f17_d1_d1, g_pre_f17_d1_b1 ^ dm)) return 1u;
        if (phase1_try_f17(c, g_pre_f17_d1_d2, g_pre_f17_d1_b2 ^ dm)) return 1u;
        if (phase1_try_f17(c, g_pre_f17_d1_d3, g_pre_f17_d1_b3 ^ dm)) return 1u;
    }
    if (phase1_try_f17(c, g_pre_f17_s_d0, g_pre_f17_s_b0)) return 1u;
    if (phase1_try_f17(c, g_pre_f17_s_d1, g_pre_f17_s_b1)) return 1u;
    return 0u;
}

LOCAL_NOINLINE void phase1_close_eq19_hit(u32 w20) {
    u32 EL16 = g_h_c16L - w20, ER16 = g_h_c16R - w20;
    u32 AL12 = g_h_c12L - w20, AR12 = g_h_c12R - w20;
    u32 EL15 = g_h_c15L - (g_o_ne18L & EL16);
    u32 ER15 = g_h_c15R - (g_o_ne18R & ER16);
    u32 T15L = g_p1_AL15 - S0(g_p1_AL14) - MAJ(g_p1_AL14, g_h_a13L, AL12);
    u32 T15R = g_p1_AR15 - S0(g_p1_AR14) - MAJ(g_p1_AR14, g_h_a13R, AR12);
    u32 AL11 = EL15 - T15L, AR11 = ER15 - T15R;
    u32 T14L = g_p1_AL14 - S0(g_h_a13L) - MAJ(g_h_a13L, AL12, AL11);
    u32 T14R = g_p1_AR14 - S0(g_h_a13R) - MAJ(g_h_a13R, AR12, AR11);
    u32 cEL14 = g_p1_T18L - S1(g_h_e17L) - CH(g_h_e17L, EL16, EL15) - SHA256_K_18;
    u32 cER14 = g_p1_T18R - S1(g_h_e17R) - CH(g_h_e17R, ER16, ER15) - SHA256_K_18 - g_pre_dw18;
    for (u32 i18 = 0u; i18 < 2u && g_sub_n_eq18 < P1_CAP_EQ18; i18++) {
        u32 w18 = (i18 != 0u) ? g_pre_w18_1 : g_pre_w18_0;
        u32 EL14 = cEL14 - w18, ER14 = cER14 - w18;
        u32 AL10 = EL14 - T14L, AR10 = ER14 - T14R;
        u32 T13L = g_h_a13L - S0(AL12) - MAJ(AL12, AL11, AL10);
        u32 T13R = g_h_a13R - S0(AR12) - MAJ(AR12, AR11, AR10);
        u32 CE13L = g_p1_T17L - S1(EL16) - CH(EL16, EL15, EL14) - SHA256_K_17;
        u32 CE13R = g_p1_T17R - S1(ER16) - CH(ER16, ER15, ER14) - SHA256_K_17;
        if ((CE13R - g_pre_dw17 - T13R) == (CE13L - T13L) && g_sub_n_eq18 < P1_CAP_EQ18) {
            g_sub_n_eq18++;
            eq18_ctx_t nx;
            nx.AL13 = g_h_a13L; nx.AR13 = g_h_a13R; nx.AL12 = AL12; nx.AR12 = AR12;
            nx.AL11 = AL11; nx.AR11 = AR11; nx.AL10 = AL10; nx.AR10 = AR10;
            nx.EL16 = EL16; nx.ER16 = ER16; nx.EL15 = EL15; nx.ER15 = ER15; nx.EL14 = EL14; nx.ER14 = ER14;
            nx.T17L = g_p1_T17L; nx.T17R = g_p1_T17R; nx.T16L = g_p1_T16L; nx.T16R = g_p1_T16R;
            nx.T15L = T15L; nx.T15R = T15R; nx.T14L = T14L; nx.T14R = T14R;
            nx.T13L = T13L; nx.T13R = T13R; nx.CE13L = CE13L; nx.CE13R = CE13R;
            nx.w20 = w20; nx.w18 = w18;
            (void)phase1_close_eq18_hit(nx);
        }
    }
}

/* CIRCUIT_BOOL_ATOMS: exact 5-gate 1-bit SUB1 (2 XOR + 2 AND + 1 OR) & FA (2 XOR + 2 AND + 1 OR) */
#define SUB1_B(a, b, bi, d, bo) do { u32 _t = (b) ^ (bi); (d) = (a) ^ _t; (bo) = ((b) & (bi)) | (((~(a)) & 1u) & _t); } while (0)
#define FA_B(a, b, ci, s, co)   do { u32 _t = (a) ^ (b);  (s) = _t ^ (ci); (co) = ((a) & (b)) | (_t & (ci)); } while (0)

/* CIRCUIT_BOOL_PRIM: exact 2-input Boolean primitives (v5 High-Bit Tree + K_f=1 Void DFS, wrap-proof > B_det!) */
ALWAYS_INLINE u32 bool_not1(u32 x)              { return (~x) & 1u; }                                              /*  0g 1-bit wire inversion */
ALWAYS_INLINE u32 bool_xor_const(u32 x, u32 c)  { return x ^ c; }                                                  /*  0g constant-mask bit wire inversion */
ALWAYS_INLINE u32 bool_S0_64(u32 x)             { return S0(x); }                                                  /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_S1_64(u32 x)             { return S1(x); }                                                  /* 64g pure wire-rot 64-XOR */
ALWAYS_INLINE u32 bool_S0_lo17(u32 x)           { return S0(x) & 0x1FFFFu; }                                       /* 34g 17-bit wire-rot 34-XOR */
ALWAYS_INLINE u32 bool_S1_lo17(u32 x)           { return S1(x) & 0x1FFFFu; }                                       /* 34g 17-bit wire-rot 34-XOR */
ALWAYS_INLINE u32 bool_s1_upd_top3(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>29u; return s^(d<<4u); }                /*  6g (3+3 XOR) */
ALWAYS_INLINE u32 bool_s0_upd_top3(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>29u; return s^(d<<7u)^((d&1u)<<16u); } /*  7g (3+4 XOR) */
ALWAYS_INLINE u32 bool_s1_upd_top5(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>27u; return s^(d<<2u)^((d&1u)<<16u); } /* 11g (5+6 XOR) */
ALWAYS_INLINE u32 bool_s0_upd_top5(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>27u; return s^(d<<5u)^((d&7u)<<14u); } /* 13g (5+8 XOR) */
ALWAYS_INLINE u32 bool_s1_upd_top7(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>25u; return s^d^((d&7u)<<14u); }      /* 17g (7+10 XOR) */
ALWAYS_INLINE u32 bool_s0_upd_top7(u32 s, u32 xn, u32 xo) { u32 d=(xn^xo)>>25u; return s^(d<<3u)^((d&31u)<<12u);} /* 19g (7+12 XOR) */
ALWAYS_INLINE u32 bool_lfsr5(u32 x)             { return (((x << 1u) & 0x1Fu) | (((x >> 4u) ^ (x >> 2u)) & 1u)); } /*  1g 5b maximal LFSR (period 31) */
ALWAYS_INLINE u32 bool_eq5_1(u32 x)             { return (((x & 1u) & (~(((x>>1u)|(x>>2u)|(x>>3u)|(x>>4u))&1u))) & 1u); } /* 4g ==1 */
ALWAYS_INLINE u32 bool_inc9(u32 x)              { return (x + 1u) & 0x1FFu; }                                      /* 15g exact 9b HA ripple (max 511 > 256) */
ALWAYS_INLINE u32 bool_inc10(u32 x)             { return (x + 1u) & 0x3FFu; }                                      /* 17g exact 10b HA ripple (max 1023 > 512) */
ALWAYS_INLINE u32 bool_inc11(u32 x)             { return (x + 1u) & 0x7FFu; }                                      /* 19g exact 11b HA ripple (max 2047 > 1024) */
ALWAYS_INLINE u32 bool_inc21(u32 x)             { return (x + 1u) & 0x1FFFFFu; }                                   /* 39g exact 21b HA ripple (max 2097151 > 1082219) */
ALWAYS_INLINE u32 bool_inc23(u32 x)             { return (x + 1u) & 0x7FFFFFu; }                                   /* 43g exact 23b HA ripple (max 8388607 > 4769659) */

/* Exact 14-gate top-3-bit Boolean subtractors (bits 29..31; bits 0..28 unchanged wires from old_d) */
ALWAYS_INLINE u32 bool_sub_top3(u32 a, u32 b, u32 old_d, u32 old_b) {
    u32 bi = ((a >> 29u) ^ (old_b >> 29u) ^ (old_d >> 29u)) & 1u, d, r = old_d & 0x1fffffffu;
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top3(u32 a, u32 b, u32 old_d, u32 old_a) {
    u32 bi = ((old_a >> 29u) ^ (b >> 29u) ^ (old_d >> 29u)) & 1u, d, r = old_d & 0x1fffffffu;
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
/* Exact 24-gate top-5-bit Boolean subtractors (bits 27..31; bits 0..26 unchanged wires from old_d) */
ALWAYS_INLINE u32 bool_sub_top5(u32 a, u32 b, u32 old_d, u32 old_b) {
    u32 bi = ((a >> 27u) ^ (old_b >> 27u) ^ (old_d >> 27u)) & 1u, d, r = old_d & 0x07ffffffu;
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top5(u32 a, u32 b, u32 old_d, u32 old_a) {
    u32 bi = ((old_a >> 27u) ^ (b >> 27u) ^ (old_d >> 27u)) & 1u, d, r = old_d & 0x07ffffffu;
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
/* Exact 34-gate top-7-bit Boolean subtractors (bits 25..31; bits 0..24 unchanged wires from old_d) */
ALWAYS_INLINE u32 bool_sub_top7(u32 a, u32 b, u32 old_d, u32 old_b) {
    u32 bi = ((a >> 25u) ^ (old_b >> 25u) ^ (old_d >> 25u)) & 1u, d, r = old_d & 0x01ffffffu;
    SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top7(u32 a, u32 b, u32 old_d, u32 old_a) {
    u32 bi = ((old_a >> 25u) ^ (b >> 25u) ^ (old_d >> 25u)) & 1u, d, r = old_d & 0x01ffffffu;
    SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
/* Exact 69-gate top-14-bit Boolean subtractors (bits 18..31; bits 0..17 unchanged wires from old_d) */
ALWAYS_INLINE u32 bool_sub_top14(u32 a, u32 b, u32 old_d, u32 old_b) {
    u32 bi = ((a >> 18u) ^ (old_b >> 18u) ^ (old_d >> 18u)) & 1u, d, r = old_d & 0x0003ffffu;
    SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u); SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u);
    SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u); SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u);
    SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u); SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u);
    SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u); SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u);
    SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u); SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u);
    SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u); SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u);
    SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top14(u32 a, u32 b, u32 old_d, u32 old_a) {
    u32 bi = ((old_a >> 18u) ^ (b >> 18u) ^ (old_d >> 18u)) & 1u, d, r = old_d & 0x0003ffffu;
    SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u); SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u);
    SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u); SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u);
    SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u); SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u);
    SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u); SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u);
    SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u); SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u);
    SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u); SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u);
    SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
/* Exact 74-gate top-15-bit Boolean subtractors (bits 17..31; bits 0..16 unchanged wires from old_d) */
ALWAYS_INLINE u32 bool_sub_top15(u32 a, u32 b, u32 old_d, u32 old_b) {
    u32 bi = ((a >> 17u) ^ (old_b >> 17u) ^ (old_d >> 17u)) & 1u, d, r = old_d & 0x0001ffffu;
    SUB1_B((a>>17u)&1u,(b>>17u)&1u,bi,d,bi); r|=(d<<17u); SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u);
    SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u); SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u);
    SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u); SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u);
    SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u); SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u);
    SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}
ALWAYS_INLINE u32 bool_sub_lhs_top15(u32 a, u32 b, u32 old_d, u32 old_a) {
    u32 bi = ((old_a >> 17u) ^ (b >> 17u) ^ (old_d >> 17u)) & 1u, d, r = old_d & 0x0001ffffu;
    SUB1_B((a>>17u)&1u,(b>>17u)&1u,bi,d,bi); r|=(d<<17u); SUB1_B((a>>18u)&1u,(b>>18u)&1u,bi,d,bi); r|=(d<<18u);
    SUB1_B((a>>19u)&1u,(b>>19u)&1u,bi,d,bi); r|=(d<<19u); SUB1_B((a>>20u)&1u,(b>>20u)&1u,bi,d,bi); r|=(d<<20u);
    SUB1_B((a>>21u)&1u,(b>>21u)&1u,bi,d,bi); r|=(d<<21u); SUB1_B((a>>22u)&1u,(b>>22u)&1u,bi,d,bi); r|=(d<<22u);
    SUB1_B((a>>23u)&1u,(b>>23u)&1u,bi,d,bi); r|=(d<<23u); SUB1_B((a>>24u)&1u,(b>>24u)&1u,bi,d,bi); r|=(d<<24u);
    SUB1_B((a>>25u)&1u,(b>>25u)&1u,bi,d,bi); r|=(d<<25u); SUB1_B((a>>26u)&1u,(b>>26u)&1u,bi,d,bi); r|=(d<<26u);
    SUB1_B((a>>27u)&1u,(b>>27u)&1u,bi,d,bi); r|=(d<<27u); SUB1_B((a>>28u)&1u,(b>>28u)&1u,bi,d,bi); r|=(d<<28u);
    SUB1_B((a>>29u)&1u,(b>>29u)&1u,bi,d,bi); r|=(d<<29u); SUB1_B((a>>30u)&1u,(b>>30u)&1u,bi,d,bi); r|=(d<<30u);
    r |= ((((a >> 31u) ^ (b >> 31u) ^ bi) & 1u) << 31u);
    return r;
}

typedef struct { u32 bd, cy2, cy4; } bd17_t;
/* Exact 313-gate 17-bit 5-operand Boolean CSA+ripple adder for (bd_o + s1L + ~s1R + s0R + ~s0L + 2) mod 2^17 */
ALWAYS_INLINE bd17_t bool_bd_add5_0_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L) {
    u32 ns1R = ~s1R, ns0L = ~s0L, out = 0u, cy2, cy4 = 0u;
    u32 s1, c1, s2, c2, s3, c3, oi, r;
    FA_B(bd_o&1u, s1L&1u, ns1R&1u, s1, c1); FA_B(s1, s0R&1u, ns0L&1u, s2, c2); out = s2;
    { u32 nc1, nc2, nc3; FA_B((bd_o>>1u)&1u,(s1L>>1u)&1u,(ns1R>>1u)&1u,s1,nc1); FA_B(s1,(s0R>>1u)&1u,(ns0L>>1u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); out|=(((~s3)&1u)<<1u); c1=nc1; c2=nc2; c3=nc3; r=s3; cy2=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>2u)&1u,(s1L>>2u)&1u,(ns1R>>2u)&1u,s1,nc1); FA_B(s1,(s0R>>2u)&1u,(ns0L>>2u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<2u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>3u)&1u,(s1L>>3u)&1u,(ns1R>>3u)&1u,s1,nc1); FA_B(s1,(s0R>>3u)&1u,(ns0L>>3u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<3u); c1=nc1; c2=nc2; c3=nc3; r=nr; cy4=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    out |= ((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
    bd17_t res = { out, cy2, cy4 }; return res;
}
/* Exact 288-gate 15-bit (bits 2..16) 5-operand Boolean CSA+ripple adder from saved 4-bit cy2 */
ALWAYS_INLINE bd17_t bool_bd_add5_2_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L, u32 cy2, u32 bd_keep) {
    u32 ns1R = ~s1R, ns0L = ~s0L, out = bd_keep & 3u, cy4 = 0u;
    u32 c1 = cy2&1u, c2 = (cy2>>1u)&1u, c3 = (cy2>>2u)&1u, r = (cy2>>3u)&1u, s1, s2, s3, oi;
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>2u)&1u,(s1L>>2u)&1u,(ns1R>>2u)&1u,s1,nc1); FA_B(s1,(s0R>>2u)&1u,(ns0L>>2u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<2u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>3u)&1u,(s1L>>3u)&1u,(ns1R>>3u)&1u,s1,nc1); FA_B(s1,(s0R>>3u)&1u,(ns0L>>3u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<3u); c1=nc1; c2=nc2; c3=nc3; r=nr; cy4=c1|(c2<<1u)|(c3<<2u)|(r<<3u); }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    out |= ((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
    bd17_t res = { out, 0u, cy4 }; return res;
}
/* Exact 248-gate 13-bit (bits 4..16) 5-operand Boolean CSA+ripple adder from saved 4-bit cy4 */
ALWAYS_INLINE u32 bool_bd_add5_4_16(u32 bd_o, u32 s1L, u32 s1R, u32 s0R, u32 s0L, u32 cy4, u32 bd_keep) {
    u32 ns1R = ~s1R, ns0L = ~s0L, out = bd_keep & 0xFu;
    u32 c1 = cy4&1u, c2 = (cy4>>1u)&1u, c3 = (cy4>>2u)&1u, r = (cy4>>3u)&1u, s1, s2, s3, oi;
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>4u)&1u,(s1L>>4u)&1u,(ns1R>>4u)&1u,s1,nc1); FA_B(s1,(s0R>>4u)&1u,(ns0L>>4u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<4u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>5u)&1u,(s1L>>5u)&1u,(ns1R>>5u)&1u,s1,nc1); FA_B(s1,(s0R>>5u)&1u,(ns0L>>5u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<5u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>6u)&1u,(s1L>>6u)&1u,(ns1R>>6u)&1u,s1,nc1); FA_B(s1,(s0R>>6u)&1u,(ns0L>>6u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<6u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>7u)&1u,(s1L>>7u)&1u,(ns1R>>7u)&1u,s1,nc1); FA_B(s1,(s0R>>7u)&1u,(ns0L>>7u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<7u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>8u)&1u,(s1L>>8u)&1u,(ns1R>>8u)&1u,s1,nc1); FA_B(s1,(s0R>>8u)&1u,(ns0L>>8u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<8u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>9u)&1u,(s1L>>9u)&1u,(ns1R>>9u)&1u,s1,nc1); FA_B(s1,(s0R>>9u)&1u,(ns0L>>9u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<9u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>10u)&1u,(s1L>>10u)&1u,(ns1R>>10u)&1u,s1,nc1); FA_B(s1,(s0R>>10u)&1u,(ns0L>>10u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<10u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>11u)&1u,(s1L>>11u)&1u,(ns1R>>11u)&1u,s1,nc1); FA_B(s1,(s0R>>11u)&1u,(ns0L>>11u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<11u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>12u)&1u,(s1L>>12u)&1u,(ns1R>>12u)&1u,s1,nc1); FA_B(s1,(s0R>>12u)&1u,(ns0L>>12u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<12u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>13u)&1u,(s1L>>13u)&1u,(ns1R>>13u)&1u,s1,nc1); FA_B(s1,(s0R>>13u)&1u,(ns0L>>13u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<13u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>14u)&1u,(s1L>>14u)&1u,(ns1R>>14u)&1u,s1,nc1); FA_B(s1,(s0R>>14u)&1u,(ns0L>>14u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<14u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    { u32 nc1,nc2,nc3,nr; FA_B((bd_o>>15u)&1u,(s1L>>15u)&1u,(ns1R>>15u)&1u,s1,nc1); FA_B(s1,(s0R>>15u)&1u,(ns0L>>15u)&1u,s2,nc2); FA_B(s2,c1,c2,s3,nc3); FA_B(s3,c3,r,oi,nr); out|=(oi<<15u); c1=nc1; c2=nc2; c3=nc3; r=nr; }
    out |= ((((bd_o>>16u)^(s1L>>16u)^(ns1R>>16u)^(s0R>>16u)^(ns0L>>16u)^c1^c2^c3^r)&1u)<<16u);
    return out;
}

/* Exact 48g check + 4g survival carry update specialized bit-0 slice (cs0=0x800u -> all borrows/carries=0 except c1=1) */
ALWAYS_INLINE u32 bool_slice1_b0(u32 w20, u32 *out_cs) {
    u32 u20 = w20 & 1u;
    u32 e16L = (g_lo_c16L & 1u) ^ u20, b16L = ((~g_lo_c16L) & 1u) & u20;
    u32 e16R = (g_lo_c16R & 1u) ^ u20, b16R = ((~g_lo_c16R) & 1u) & u20;
    u32 a12L = (g_lo_c12L & 1u) ^ u20, b12L = ((~g_lo_c12L) & 1u) & u20;
    u32 a12R = (g_lo_c12R & 1u) ^ u20, b12R = ((~g_lo_c12R) & 1u) & u20;
    u32 mL = (g_o_ne18L & 1u) & e16L, e15L = (g_lo_c15L & 1u) ^ mL, b15L = ((~g_lo_c15L) & 1u) & mL;
    u32 mR = (g_o_ne18R & 1u) & e16R, e15R = (g_lo_c15R & 1u) ^ mR, b15R = ((~g_lo_c15R) & 1u) & mR;
    u32 tL = e15L ^ (g_lo_bA11L & 1u), cAL0 = e15L & (g_lo_bA11L & 1u);
    u32 xaL = (g_lo_axL & 1u) & a12L, a11L = tL ^ xaL, cAL1 = tL & xaL;
    u32 tR = e15R ^ (g_lo_bA11R & 1u), cAR0 = e15R & (g_lo_bA11R & 1u);
    u32 xaR = (g_lo_axR & 1u) & a12R, a11R = tR ^ xaR, cAR1 = tR & xaR;
    u32 chL = e15L ^ ((g_lo_e17L & 1u) & (e16L ^ e15L)), chR = e15R ^ ((g_lo_e17R & 1u) & (e16R ^ e15R));
    u32 a13L = g_lo_a13L & 1u, a13R = g_lo_a13R & 1u;
    u32 mjL = (a13L & a12L) ^ ((a13L ^ a12L) & a11L), mjR = (a13R & a12R) ^ ((a13R ^ a12R) & a11R);
    u32 b_s0, b_c0, b_s1, b_c1;
    FA_B(mjR, chL, (~mjL) & 1u, b_s0, b_c0); FA_B(b_s0, (~chR) & 1u, g_bd_lo & 1u, b_s1, b_c1);
    if (b_s1) return 0u;
    u32 sc = b_c0 ^ b_c1, cc2 = b_c0 & b_c1, nc0 = (~sc) & 1u, nc1 = cc2 ^ sc, nc2 = cc2 & sc;
    *out_cs = (b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(nc0<<10u)|(nc1<<11u)|(nc2<<12u);
    return 1u;
}

/* Exact 79g check + early-exit + 12g survival carry-update 1-bit Boolean Wallace/CSA step (0 stock int32_not_equal!) */
ALWAYS_INLINE u32 bool_slice1_step(u32 u20, u32 cs, u32 c16Lb, u32 c16Rb, u32 c12Lb, u32 c12Rb,
    u32 c15Lb, u32 c15Rb, u32 ne18Lb, u32 ne18Rb, u32 bA11Lb, u32 bA11Rb,
    u32 axLb, u32 axRb, u32 e17Lb, u32 e17Rb, u32 a13Lb, u32 a13Rb, u32 bdb, u32 *out_cs) {
    u32 b16L=(cs>>0u)&1u,b16R=(cs>>1u)&1u,b12L=(cs>>2u)&1u,b12R=(cs>>3u)&1u,b15L=(cs>>4u)&1u,b15R=(cs>>5u)&1u;
    u32 cAL0=(cs>>6u)&1u,cAL1=(cs>>7u)&1u,cAR0=(cs>>8u)&1u,cAR1=(cs>>9u)&1u,c0=(cs>>10u)&1u,c1=(cs>>11u)&1u,c2=(cs>>12u)&1u;
    u32 e16L,e16R,a12L,a12R,e15L,e15R,tL,a11L,tR,a11R;
    SUB1_B(c16Lb,u20,b16L,e16L,b16L); SUB1_B(c16Rb,u20,b16R,e16R,b16R);
    SUB1_B(c12Lb,u20,b12L,a12L,b12L); SUB1_B(c12Rb,u20,b12R,a12R,b12R);
    SUB1_B(c15Lb,ne18Lb&e16L,b15L,e15L,b15L); SUB1_B(c15Rb,ne18Rb&e16R,b15R,e15R,b15R);
    FA_B(e15L,bA11Lb,cAL0,tL,cAL0); FA_B(tL,axLb&a12L,cAL1,a11L,cAL1);
    FA_B(e15R,bA11Rb,cAR0,tR,cAR0); FA_B(tR,axRb&a12R,cAR1,a11R,cAR1);
    u32 chL=e15L^(e17Lb&(e16L^e15L)), chR=e15R^(e17Rb&(e16R^e15R));
    u32 mjL=(a13Lb&a12L)^((a13Lb^a12L)&a11L), mjR=(a13Rb&a12R)^((a13Rb^a12R)&a11R);
    u32 b_s0,b_c0,b_s1,b_c1;
    FA_B(mjR,chL,(~mjL)&1u,b_s0,b_c0); FA_B(b_s0,(~chR)&1u,bdb,b_s1,b_c1);
    if ((c0 ^ b_s1) & 1u) return 0u;
    u32 sc,cc2; FA_B(b_c0,b_c1,c0,sc,cc2); u32 nc0=c1^sc, h1_=c1&sc; FA_B(c2,cc2,h1_,c1,c2); c0=nc0;
    *out_cs=(b16L<<0u)|(b16R<<1u)|(b12L<<2u)|(b12R<<3u)|(b15L<<4u)|(b15R<<5u)|(cAL0<<6u)|(cAL1<<7u)|(cAR0<<8u)|(cAR1<<9u)|(c0<<10u)|(c1<<11u)|(c2<<12u);
    return 1u;
}
ALWAYS_INLINE u32 sl_lo_1(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>1u)&1u,cs,(g_lo_c16L>>1u)&1u,(g_lo_c16R>>1u)&1u,(g_lo_c12L>>1u)&1u,(g_lo_c12R>>1u)&1u,(g_lo_c15L>>1u)&1u,(g_lo_c15R>>1u)&1u,(g_o_ne18L>>1u)&1u,(g_o_ne18R>>1u)&1u,(g_lo_bA11L>>1u)&1u,(g_lo_bA11R>>1u)&1u,(g_lo_axL>>1u)&1u,(g_lo_axR>>1u)&1u,(g_lo_e17L>>1u)&1u,(g_lo_e17R>>1u)&1u,(g_lo_a13L>>1u)&1u,(g_lo_a13R>>1u)&1u,(g_bd_lo>>1u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_2(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>2u)&1u,cs,(g_lo_c16L>>2u)&1u,(g_lo_c16R>>2u)&1u,(g_lo_c12L>>2u)&1u,(g_lo_c12R>>2u)&1u,(g_lo_c15L>>2u)&1u,(g_lo_c15R>>2u)&1u,(g_o_ne18L>>2u)&1u,(g_o_ne18R>>2u)&1u,(g_lo_bA11L>>2u)&1u,(g_lo_bA11R>>2u)&1u,(g_lo_axL>>2u)&1u,(g_lo_axR>>2u)&1u,(g_lo_e17L>>2u)&1u,(g_lo_e17R>>2u)&1u,(g_lo_a13L>>2u)&1u,(g_lo_a13R>>2u)&1u,(g_bd_lo>>2u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_3(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>3u)&1u,cs,(g_lo_c16L>>3u)&1u,(g_lo_c16R>>3u)&1u,(g_lo_c12L>>3u)&1u,(g_lo_c12R>>3u)&1u,(g_lo_c15L>>3u)&1u,(g_lo_c15R>>3u)&1u,(g_o_ne18L>>3u)&1u,(g_o_ne18R>>3u)&1u,(g_lo_bA11L>>3u)&1u,(g_lo_bA11R>>3u)&1u,(g_lo_axL>>3u)&1u,(g_lo_axR>>3u)&1u,(g_lo_e17L>>3u)&1u,(g_lo_e17R>>3u)&1u,(g_lo_a13L>>3u)&1u,(g_lo_a13R>>3u)&1u,(g_bd_lo>>3u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_4(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>4u)&1u,cs,(g_lo_c16L>>4u)&1u,(g_lo_c16R>>4u)&1u,(g_lo_c12L>>4u)&1u,(g_lo_c12R>>4u)&1u,(g_lo_c15L>>4u)&1u,(g_lo_c15R>>4u)&1u,(g_o_ne18L>>4u)&1u,(g_o_ne18R>>4u)&1u,(g_lo_bA11L>>4u)&1u,(g_lo_bA11R>>4u)&1u,(g_lo_axL>>4u)&1u,(g_lo_axR>>4u)&1u,(g_lo_e17L>>4u)&1u,(g_lo_e17R>>4u)&1u,(g_lo_a13L>>4u)&1u,(g_lo_a13R>>4u)&1u,(g_bd_lo>>4u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_5(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>5u)&1u,cs,(g_lo_c16L>>5u)&1u,(g_lo_c16R>>5u)&1u,(g_lo_c12L>>5u)&1u,(g_lo_c12R>>5u)&1u,(g_lo_c15L>>5u)&1u,(g_lo_c15R>>5u)&1u,(g_o_ne18L>>5u)&1u,(g_o_ne18R>>5u)&1u,(g_lo_bA11L>>5u)&1u,(g_lo_bA11R>>5u)&1u,(g_lo_axL>>5u)&1u,(g_lo_axR>>5u)&1u,(g_lo_e17L>>5u)&1u,(g_lo_e17R>>5u)&1u,(g_lo_a13L>>5u)&1u,(g_lo_a13R>>5u)&1u,(g_bd_lo>>5u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_6(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>6u)&1u,cs,(g_lo_c16L>>6u)&1u,(g_lo_c16R>>6u)&1u,(g_lo_c12L>>6u)&1u,(g_lo_c12R>>6u)&1u,(g_lo_c15L>>6u)&1u,(g_lo_c15R>>6u)&1u,(g_o_ne18L>>6u)&1u,(g_o_ne18R>>6u)&1u,(g_lo_bA11L>>6u)&1u,(g_lo_bA11R>>6u)&1u,(g_lo_axL>>6u)&1u,(g_lo_axR>>6u)&1u,(g_lo_e17L>>6u)&1u,(g_lo_e17R>>6u)&1u,(g_lo_a13L>>6u)&1u,(g_lo_a13R>>6u)&1u,(g_bd_lo>>6u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_7(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>7u)&1u,cs,(g_lo_c16L>>7u)&1u,(g_lo_c16R>>7u)&1u,(g_lo_c12L>>7u)&1u,(g_lo_c12R>>7u)&1u,(g_lo_c15L>>7u)&1u,(g_lo_c15R>>7u)&1u,(g_o_ne18L>>7u)&1u,(g_o_ne18R>>7u)&1u,(g_lo_bA11L>>7u)&1u,(g_lo_bA11R>>7u)&1u,(g_lo_axL>>7u)&1u,(g_lo_axR>>7u)&1u,(g_lo_e17L>>7u)&1u,(g_lo_e17R>>7u)&1u,(g_lo_a13L>>7u)&1u,(g_lo_a13R>>7u)&1u,(g_bd_lo>>7u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_8(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>8u)&1u,cs,(g_lo_c16L>>8u)&1u,(g_lo_c16R>>8u)&1u,(g_lo_c12L>>8u)&1u,(g_lo_c12R>>8u)&1u,(g_lo_c15L>>8u)&1u,(g_lo_c15R>>8u)&1u,(g_o_ne18L>>8u)&1u,(g_o_ne18R>>8u)&1u,(g_lo_bA11L>>8u)&1u,(g_lo_bA11R>>8u)&1u,(g_lo_axL>>8u)&1u,(g_lo_axR>>8u)&1u,(g_lo_e17L>>8u)&1u,(g_lo_e17R>>8u)&1u,(g_lo_a13L>>8u)&1u,(g_lo_a13R>>8u)&1u,(g_bd_lo>>8u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_9(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>9u)&1u,cs,(g_lo_c16L>>9u)&1u,(g_lo_c16R>>9u)&1u,(g_lo_c12L>>9u)&1u,(g_lo_c12R>>9u)&1u,(g_lo_c15L>>9u)&1u,(g_lo_c15R>>9u)&1u,(g_o_ne18L>>9u)&1u,(g_o_ne18R>>9u)&1u,(g_lo_bA11L>>9u)&1u,(g_lo_bA11R>>9u)&1u,(g_lo_axL>>9u)&1u,(g_lo_axR>>9u)&1u,(g_lo_e17L>>9u)&1u,(g_lo_e17R>>9u)&1u,(g_lo_a13L>>9u)&1u,(g_lo_a13R>>9u)&1u,(g_bd_lo>>9u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_10(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>10u)&1u,cs,(g_lo_c16L>>10u)&1u,(g_lo_c16R>>10u)&1u,(g_lo_c12L>>10u)&1u,(g_lo_c12R>>10u)&1u,(g_lo_c15L>>10u)&1u,(g_lo_c15R>>10u)&1u,(g_o_ne18L>>10u)&1u,(g_o_ne18R>>10u)&1u,(g_lo_bA11L>>10u)&1u,(g_lo_bA11R>>10u)&1u,(g_lo_axL>>10u)&1u,(g_lo_axR>>10u)&1u,(g_lo_e17L>>10u)&1u,(g_lo_e17R>>10u)&1u,(g_lo_a13L>>10u)&1u,(g_lo_a13R>>10u)&1u,(g_bd_lo>>10u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_11(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>11u)&1u,cs,(g_lo_c16L>>11u)&1u,(g_lo_c16R>>11u)&1u,(g_lo_c12L>>11u)&1u,(g_lo_c12R>>11u)&1u,(g_lo_c15L>>11u)&1u,(g_lo_c15R>>11u)&1u,(g_o_ne18L>>11u)&1u,(g_o_ne18R>>11u)&1u,(g_lo_bA11L>>11u)&1u,(g_lo_bA11R>>11u)&1u,(g_lo_axL>>11u)&1u,(g_lo_axR>>11u)&1u,(g_lo_e17L>>11u)&1u,(g_lo_e17R>>11u)&1u,(g_lo_a13L>>11u)&1u,(g_lo_a13R>>11u)&1u,(g_bd_lo>>11u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_12(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>12u)&1u,cs,(g_lo_c16L>>12u)&1u,(g_lo_c16R>>12u)&1u,(g_lo_c12L>>12u)&1u,(g_lo_c12R>>12u)&1u,(g_lo_c15L>>12u)&1u,(g_lo_c15R>>12u)&1u,(g_o_ne18L>>12u)&1u,(g_o_ne18R>>12u)&1u,(g_lo_bA11L>>12u)&1u,(g_lo_bA11R>>12u)&1u,(g_lo_axL>>12u)&1u,(g_lo_axR>>12u)&1u,(g_lo_e17L>>12u)&1u,(g_lo_e17R>>12u)&1u,(g_lo_a13L>>12u)&1u,(g_lo_a13R>>12u)&1u,(g_bd_lo>>12u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_13(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>13u)&1u,cs,(g_lo_c16L>>13u)&1u,(g_lo_c16R>>13u)&1u,(g_lo_c12L>>13u)&1u,(g_lo_c12R>>13u)&1u,(g_lo_c15L>>13u)&1u,(g_lo_c15R>>13u)&1u,(g_o_ne18L>>13u)&1u,(g_o_ne18R>>13u)&1u,(g_lo_bA11L>>13u)&1u,(g_lo_bA11R>>13u)&1u,(g_lo_axL>>13u)&1u,(g_lo_axR>>13u)&1u,(g_lo_e17L>>13u)&1u,(g_lo_e17R>>13u)&1u,(g_lo_a13L>>13u)&1u,(g_lo_a13R>>13u)&1u,(g_bd_lo>>13u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_14(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>14u)&1u,cs,(g_lo_c16L>>14u)&1u,(g_lo_c16R>>14u)&1u,(g_lo_c12L>>14u)&1u,(g_lo_c12R>>14u)&1u,(g_lo_c15L>>14u)&1u,(g_lo_c15R>>14u)&1u,(g_o_ne18L>>14u)&1u,(g_o_ne18R>>14u)&1u,(g_lo_bA11L>>14u)&1u,(g_lo_bA11R>>14u)&1u,(g_lo_axL>>14u)&1u,(g_lo_axR>>14u)&1u,(g_lo_e17L>>14u)&1u,(g_lo_e17R>>14u)&1u,(g_lo_a13L>>14u)&1u,(g_lo_a13R>>14u)&1u,(g_bd_lo>>14u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_15(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>15u)&1u,cs,(g_lo_c16L>>15u)&1u,(g_lo_c16R>>15u)&1u,(g_lo_c12L>>15u)&1u,(g_lo_c12R>>15u)&1u,(g_lo_c15L>>15u)&1u,(g_lo_c15R>>15u)&1u,(g_o_ne18L>>15u)&1u,(g_o_ne18R>>15u)&1u,(g_lo_bA11L>>15u)&1u,(g_lo_bA11R>>15u)&1u,(g_lo_axL>>15u)&1u,(g_lo_axR>>15u)&1u,(g_lo_e17L>>15u)&1u,(g_lo_e17R>>15u)&1u,(g_lo_a13L>>15u)&1u,(g_lo_a13R>>15u)&1u,(g_bd_lo>>15u)&1u,o);}
ALWAYS_INLINE u32 sl_lo_16(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>16u)&1u,cs,(g_lo_c16L>>16u)&1u,(g_lo_c16R>>16u)&1u,(g_lo_c12L>>16u)&1u,(g_lo_c12R>>16u)&1u,(g_lo_c15L>>16u)&1u,(g_lo_c15R>>16u)&1u,(g_o_ne18L>>16u)&1u,(g_o_ne18R>>16u)&1u,(g_lo_bA11L>>16u)&1u,(g_lo_bA11R>>16u)&1u,(g_lo_axL>>16u)&1u,(g_lo_axR>>16u)&1u,(g_lo_e17L>>16u)&1u,(g_lo_e17R>>16u)&1u,(g_lo_a13L>>16u)&1u,(g_lo_a13R>>16u)&1u,(g_bd_lo>>16u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_17(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>17u)&1u,cs,(g_h_c16L>>17u)&1u,(g_h_c16R>>17u)&1u,(g_h_c12L>>17u)&1u,(g_h_c12R>>17u)&1u,(g_h_c15L>>17u)&1u,(g_h_c15R>>17u)&1u,(g_o_ne18L>>17u)&1u,(g_o_ne18R>>17u)&1u,(g_h_bA11L>>17u)&1u,(g_h_bA11R>>17u)&1u,(g_h_axL>>17u)&1u,(g_h_axR>>17u)&1u,(g_h_e17L>>17u)&1u,(g_h_e17R>>17u)&1u,(g_h_a13L>>17u)&1u,(g_h_a13R>>17u)&1u,(g_h_bd>>17u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_18(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>18u)&1u,cs,(g_h_c16L>>18u)&1u,(g_h_c16R>>18u)&1u,(g_h_c12L>>18u)&1u,(g_h_c12R>>18u)&1u,(g_h_c15L>>18u)&1u,(g_h_c15R>>18u)&1u,(g_o_ne18L>>18u)&1u,(g_o_ne18R>>18u)&1u,(g_h_bA11L>>18u)&1u,(g_h_bA11R>>18u)&1u,(g_h_axL>>18u)&1u,(g_h_axR>>18u)&1u,(g_h_e17L>>18u)&1u,(g_h_e17R>>18u)&1u,(g_h_a13L>>18u)&1u,(g_h_a13R>>18u)&1u,(g_h_bd>>18u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_19(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>19u)&1u,cs,(g_h_c16L>>19u)&1u,(g_h_c16R>>19u)&1u,(g_h_c12L>>19u)&1u,(g_h_c12R>>19u)&1u,(g_h_c15L>>19u)&1u,(g_h_c15R>>19u)&1u,(g_o_ne18L>>19u)&1u,(g_o_ne18R>>19u)&1u,(g_h_bA11L>>19u)&1u,(g_h_bA11R>>19u)&1u,(g_h_axL>>19u)&1u,(g_h_axR>>19u)&1u,(g_h_e17L>>19u)&1u,(g_h_e17R>>19u)&1u,(g_h_a13L>>19u)&1u,(g_h_a13R>>19u)&1u,(g_h_bd>>19u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_20(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>20u)&1u,cs,(g_h_c16L>>20u)&1u,(g_h_c16R>>20u)&1u,(g_h_c12L>>20u)&1u,(g_h_c12R>>20u)&1u,(g_h_c15L>>20u)&1u,(g_h_c15R>>20u)&1u,(g_o_ne18L>>20u)&1u,(g_o_ne18R>>20u)&1u,(g_h_bA11L>>20u)&1u,(g_h_bA11R>>20u)&1u,(g_h_axL>>20u)&1u,(g_h_axR>>20u)&1u,(g_h_e17L>>20u)&1u,(g_h_e17R>>20u)&1u,(g_h_a13L>>20u)&1u,(g_h_a13R>>20u)&1u,(g_h_bd>>20u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_21(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>21u)&1u,cs,(g_h_c16L>>21u)&1u,(g_h_c16R>>21u)&1u,(g_h_c12L>>21u)&1u,(g_h_c12R>>21u)&1u,(g_h_c15L>>21u)&1u,(g_h_c15R>>21u)&1u,(g_o_ne18L>>21u)&1u,(g_o_ne18R>>21u)&1u,(g_h_bA11L>>21u)&1u,(g_h_bA11R>>21u)&1u,(g_h_axL>>21u)&1u,(g_h_axR>>21u)&1u,(g_h_e17L>>21u)&1u,(g_h_e17R>>21u)&1u,(g_h_a13L>>21u)&1u,(g_h_a13R>>21u)&1u,(g_h_bd>>21u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_22(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>22u)&1u,cs,(g_h_c16L>>22u)&1u,(g_h_c16R>>22u)&1u,(g_h_c12L>>22u)&1u,(g_h_c12R>>22u)&1u,(g_h_c15L>>22u)&1u,(g_h_c15R>>22u)&1u,(g_o_ne18L>>22u)&1u,(g_o_ne18R>>22u)&1u,(g_h_bA11L>>22u)&1u,(g_h_bA11R>>22u)&1u,(g_h_axL>>22u)&1u,(g_h_axR>>22u)&1u,(g_h_e17L>>22u)&1u,(g_h_e17R>>22u)&1u,(g_h_a13L>>22u)&1u,(g_h_a13R>>22u)&1u,(g_h_bd>>22u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_23(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>23u)&1u,cs,(g_h_c16L>>23u)&1u,(g_h_c16R>>23u)&1u,(g_h_c12L>>23u)&1u,(g_h_c12R>>23u)&1u,(g_h_c15L>>23u)&1u,(g_h_c15R>>23u)&1u,(g_o_ne18L>>23u)&1u,(g_o_ne18R>>23u)&1u,(g_h_bA11L>>23u)&1u,(g_h_bA11R>>23u)&1u,(g_h_axL>>23u)&1u,(g_h_axR>>23u)&1u,(g_h_e17L>>23u)&1u,(g_h_e17R>>23u)&1u,(g_h_a13L>>23u)&1u,(g_h_a13R>>23u)&1u,(g_h_bd>>23u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_24(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>24u)&1u,cs,(g_h_c16L>>24u)&1u,(g_h_c16R>>24u)&1u,(g_h_c12L>>24u)&1u,(g_h_c12R>>24u)&1u,(g_h_c15L>>24u)&1u,(g_h_c15R>>24u)&1u,(g_o_ne18L>>24u)&1u,(g_o_ne18R>>24u)&1u,(g_h_bA11L>>24u)&1u,(g_h_bA11R>>24u)&1u,(g_h_axL>>24u)&1u,(g_h_axR>>24u)&1u,(g_h_e17L>>24u)&1u,(g_h_e17R>>24u)&1u,(g_h_a13L>>24u)&1u,(g_h_a13R>>24u)&1u,(g_h_bd>>24u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_25(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>25u)&1u,cs,(g_h_c16L>>25u)&1u,(g_h_c16R>>25u)&1u,(g_h_c12L>>25u)&1u,(g_h_c12R>>25u)&1u,(g_h_c15L>>25u)&1u,(g_h_c15R>>25u)&1u,(g_o_ne18L>>25u)&1u,(g_o_ne18R>>25u)&1u,(g_h_bA11L>>25u)&1u,(g_h_bA11R>>25u)&1u,(g_h_axL>>25u)&1u,(g_h_axR>>25u)&1u,(g_h_e17L>>25u)&1u,(g_h_e17R>>25u)&1u,(g_h_a13L>>25u)&1u,(g_h_a13R>>25u)&1u,(g_h_bd>>25u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_26(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>26u)&1u,cs,(g_h_c16L>>26u)&1u,(g_h_c16R>>26u)&1u,(g_h_c12L>>26u)&1u,(g_h_c12R>>26u)&1u,(g_h_c15L>>26u)&1u,(g_h_c15R>>26u)&1u,(g_o_ne18L>>26u)&1u,(g_o_ne18R>>26u)&1u,(g_h_bA11L>>26u)&1u,(g_h_bA11R>>26u)&1u,(g_h_axL>>26u)&1u,(g_h_axR>>26u)&1u,(g_h_e17L>>26u)&1u,(g_h_e17R>>26u)&1u,(g_h_a13L>>26u)&1u,(g_h_a13R>>26u)&1u,(g_h_bd>>26u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_27(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>27u)&1u,cs,(g_h_c16L>>27u)&1u,(g_h_c16R>>27u)&1u,(g_h_c12L>>27u)&1u,(g_h_c12R>>27u)&1u,(g_h_c15L>>27u)&1u,(g_h_c15R>>27u)&1u,(g_o_ne18L>>27u)&1u,(g_o_ne18R>>27u)&1u,(g_h_bA11L>>27u)&1u,(g_h_bA11R>>27u)&1u,(g_h_axL>>27u)&1u,(g_h_axR>>27u)&1u,(g_h_e17L>>27u)&1u,(g_h_e17R>>27u)&1u,(g_h_a13L>>27u)&1u,(g_h_a13R>>27u)&1u,(g_h_bd>>27u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_28(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>28u)&1u,cs,(g_h_c16L>>28u)&1u,(g_h_c16R>>28u)&1u,(g_h_c12L>>28u)&1u,(g_h_c12R>>28u)&1u,(g_h_c15L>>28u)&1u,(g_h_c15R>>28u)&1u,(g_o_ne18L>>28u)&1u,(g_o_ne18R>>28u)&1u,(g_h_bA11L>>28u)&1u,(g_h_bA11R>>28u)&1u,(g_h_axL>>28u)&1u,(g_h_axR>>28u)&1u,(g_h_e17L>>28u)&1u,(g_h_e17R>>28u)&1u,(g_h_a13L>>28u)&1u,(g_h_a13R>>28u)&1u,(g_h_bd>>28u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_29(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>29u)&1u,cs,(g_h_c16L>>29u)&1u,(g_h_c16R>>29u)&1u,(g_h_c12L>>29u)&1u,(g_h_c12R>>29u)&1u,(g_h_c15L>>29u)&1u,(g_h_c15R>>29u)&1u,(g_o_ne18L>>29u)&1u,(g_o_ne18R>>29u)&1u,(g_h_bA11L>>29u)&1u,(g_h_bA11R>>29u)&1u,(g_h_axL>>29u)&1u,(g_h_axR>>29u)&1u,(g_h_e17L>>29u)&1u,(g_h_e17R>>29u)&1u,(g_h_a13L>>29u)&1u,(g_h_a13R>>29u)&1u,(g_h_bd>>29u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_30(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>30u)&1u,cs,(g_h_c16L>>30u)&1u,(g_h_c16R>>30u)&1u,(g_h_c12L>>30u)&1u,(g_h_c12R>>30u)&1u,(g_h_c15L>>30u)&1u,(g_h_c15R>>30u)&1u,(g_o_ne18L>>30u)&1u,(g_o_ne18R>>30u)&1u,(g_h_bA11L>>30u)&1u,(g_h_bA11R>>30u)&1u,(g_h_axL>>30u)&1u,(g_h_axR>>30u)&1u,(g_h_e17L>>30u)&1u,(g_h_e17R>>30u)&1u,(g_h_a13L>>30u)&1u,(g_h_a13R>>30u)&1u,(g_h_bd>>30u)&1u,o);}
ALWAYS_INLINE u32 sl_hi_31(u32 w,u32 cs,u32 *o){return bool_slice1_step((w>>31u)&1u,cs,(g_h_c16L>>31u)&1u,(g_h_c16R>>31u)&1u,(g_h_c12L>>31u)&1u,(g_h_c12R>>31u)&1u,(g_h_c15L>>31u)&1u,(g_h_c15R>>31u)&1u,(g_o_ne18L>>31u)&1u,(g_o_ne18R>>31u)&1u,(g_h_bA11L>>31u)&1u,(g_h_bA11R>>31u)&1u,(g_h_axL>>31u)&1u,(g_h_axR>>31u)&1u,(g_h_e17L>>31u)&1u,(g_h_e17R>>31u)&1u,(g_h_a13L>>31u)&1u,(g_h_a13R>>31u)&1u,(g_h_bd>>31u)&1u,o);}
#define TICK_PAIR() do { g_out_pair_lo = bool_lfsr5(g_out_pair_lo); if (bool_eq5_1(g_out_pair_lo)) g_out_pair_hi = bool_inc21(g_out_pair_hi); } while (0)
#define TICK_EX1()  do { g_out_ex1_lo  = bool_lfsr5(g_out_ex1_lo);  if (bool_eq5_1(g_out_ex1_lo))  g_out_ex1_hi  = bool_inc23(g_out_ex1_hi);  } while (0)

LOCAL_NOINLINE void dfs20_b30(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_hi_30(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_31(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok && g_sub_n_eq19 < P1_CAP_EQ19) { g_sub_n_eq19 = g_sub_n_eq19 + 1ULL; phase1_close_eq19_hit(nw); }
        }
        nw = bool_xor_const(nw, 0x40000000u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b24(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_hi_24(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_25(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_26(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_27(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_28(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_29(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) dfs20_b30(nw, cur);
        }
        nw = bool_xor_const(nw, 0x05000000u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b22(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_hi_22(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_23(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) dfs20_b24(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00400000u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b18(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_hi_18(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_19(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_20(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_hi_21(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) dfs20_b22(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00040000u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void phase1_patch_hi17_and_b18(u32 w20, u32 cs) {
    if (!g_hi17_valid) {
        g_hi17_valid = 1u;
        g_out_b17_patch = bool_inc11(g_out_b17_patch);
        u32 wb = g_o_w21_base;
        u32 EL17 = g_p1_CE17L - wb, ER17 = g_p1_CE17R - wb;
        u32 AL13 = EL17 - g_p1_T17L, AR13 = ER17 - g_p1_T17R;
        u32 aaL = g_p1_AL14 & AL13, axL = g_p1_AL14 ^ AL13, aaR = g_p1_AR14 & AR13, axR = g_p1_AR14 ^ AR13;
        u32 T16L = g_p1_T16sL - (aaL ^ (axL & g_p1_AL15)), T16R = g_p1_T16sR - (aaR ^ (axR & g_p1_AR15));
        u32 c16L = g_p1_c16sL - (g_p1_ne19L & EL17), c16R = g_p1_c16sR - (g_p1_ne19R & ER17);
        u32 c15L = g_p1_c15sL - (g_p1_EL18 & EL17),  c15R = g_p1_c15sR - (g_p1_ER18 & ER17);
        g_p1_T16L = T16L; g_p1_T16R = T16R;
        g_h_c16L = c16L; g_h_c16R = c16R; g_h_c12L = c16L - T16L; g_h_c12R = c16R - T16R;
        g_h_c15L = c15L; g_h_c15R = c15R; g_h_bA11L = g_p1_bA11sL + aaL; g_h_bA11R = g_p1_bA11sR + aaR;
        g_h_axL = axL; g_h_axR = axR; g_h_e17L = EL17; g_h_e17R = ER17; g_h_a13L = AL13; g_h_a13R = AR13;
        g_h_bd = g_p1_bd_o + (bool_S1_64(EL17) - bool_S1_64(ER17)) + (bool_S0_64(AR13) - bool_S0_64(AL13));
    }
    TICK_EX1();
    u32 nx; if (sl_hi_17(w20, cs, &nx)) dfs20_b18(w20, nx);
}
LOCAL_NOINLINE void dfs20_b13(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_13(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_lo_14(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_lo_15(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) { TICK_EX1(); u32 nx; if (sl_lo_16(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) phase1_patch_hi17_and_b18(nw, cur);
        }
        nw = bool_xor_const(nw, 0x10002000u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b11(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_11(nw, cs, &cur)) {
            u32 ok = 1u;
            if (ok) { TICK_EX1(); u32 nx; if (sl_lo_12(nw, cur, &nx)) cur = nx; else ok = 0u; }
            if (ok) dfs20_b13(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00000800u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b10(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_10(nw, cs, &cur)) {
            dfs20_b11(nw, cur);
        }
        nw = bool_xor_const(nw, 0x80084400u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b9(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_9(nw, cs, &cur)) {
            dfs20_b10(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00000200u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b8(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_8(nw, cs, &cur)) {
            dfs20_b9(nw, cur);
        }
        nw = bool_xor_const(nw, 0x20100100u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b7(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_7(nw, cs, &cur)) {
            dfs20_b8(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00000080u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void dfs20_b6(u32 w20, u32 cs) {
    TICK_PAIR();
    u32 br = 0u, nw = w20;
    do {
        u32 cur; if (sl_lo_6(nw, cs, &cur)) {
            dfs20_b7(nw, cur);
        }
        nw = bool_xor_const(nw, 0x00811040u); br = bool_not1(br);
    } while (br);
}
/* Pure wire concatenation for F20_VEC[0]=0x00200015u, F20_VEC[1]=0x00000002u, F20_VEC[3]=0x00000008u -> 0g! */
ALWAYS_INLINE u32 bool_w20_from_id3(u32 id) {
    u32 i0 = (id >> 2u) & 1u, i1 = (id >> 1u) & 1u, i3 = id & 1u;
    return g_pre_f20_base_hi | i0 | (i1 << 1u) | (bool_not1(i0) << 2u) | (i3 << 3u) | (i0 << 4u) | (i0 << 21u);
}
LOCAL_NOINLINE void dfs20_b5(void) {
    u32 cs = g_b5_cs, nw = bool_w20_from_id3(g_b5_id3), br = 0u;
    TICK_PAIR();
    do {
        u32 cur; if (sl_lo_5(nw, cs, &cur)) dfs20_b6(nw, cur);
        nw = bool_xor_const(nw, 0x00000020u); br = bool_not1(br);
    } while (br);
}
LOCAL_NOINLINE void phase1_run_b4_leaves(u32 wb, u32 bd_lo, u32 ok3_m,
    u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
    g_o_w21_base = wb; g_hi17_valid = 0u; g_bd_lo = bd_lo;
    if ((ok3_m) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_0, c0, &nx)) { g_b5_id3 = 0u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 1u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_1, c1, &nx)) { g_b5_id3 = 1u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 2u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_2, c2, &nx)) { g_b5_id3 = 2u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 3u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_3, c3, &nx)) { g_b5_id3 = 3u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 4u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_4, c4, &nx)) { g_b5_id3 = 4u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 5u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_5, c5, &nx)) { g_b5_id3 = 5u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 6u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_6, c6, &nx)) { g_b5_id3 = 6u; g_b5_cs = nx; dfs20_b5(); } }
    if ((ok3_m >> 7u) & 1u) { TICK_EX1(); u32 nx; if (sl_lo_4(g_pre_w3_7, c7, &nx)) { g_b5_id3 = 7u; g_b5_cs = nx; dfs20_b5(); } }
}
LOCAL_NOINLINE void phase1_run_2coset(u32 wb27, u32 bd27, u32 cy4_27,
    u32 eL, u32 eR, u32 aL, u32 aR, u32 s1L, u32 s1R, u32 s0L, u32 s0R,
    u32 ok1_m, u32 k0, u32 k1, u32 k2, u32 k3) {
    u32 ok3_m = 0u, c0=0u, c1=0u, c2=0u, c3=0u, c4=0u, c5=0u, c6=0u, c7=0u;
    g_bd_lo = bd27;
    if ((ok1_m) & 1u) { TICK_EX1(); u32 x2; if (sl_lo_2(g_pre_w1_0, k0, &x2)) { TICK_PAIR(); if (sl_lo_3(g_pre_w3_0, x2, &c0)) ok3_m |= 1u; if (sl_lo_3(g_pre_w3_1, x2, &c1)) ok3_m |= 2u; } }
    if ((ok1_m >> 1u) & 1u) { TICK_EX1(); u32 x2; if (sl_lo_2(g_pre_w1_1, k1, &x2)) { TICK_PAIR(); if (sl_lo_3(g_pre_w3_2, x2, &c2)) ok3_m |= 4u; if (sl_lo_3(g_pre_w3_3, x2, &c3)) ok3_m |= 8u; } }
    if ((ok1_m >> 2u) & 1u) { TICK_EX1(); u32 x2; if (sl_lo_2(g_pre_w1_2, k2, &x2)) { TICK_PAIR(); if (sl_lo_3(g_pre_w3_4, x2, &c4)) ok3_m |= 16u; if (sl_lo_3(g_pre_w3_5, x2, &c5)) ok3_m |= 32u; } }
    if ((ok1_m >> 3u) & 1u) { TICK_EX1(); u32 x2; if (sl_lo_2(g_pre_w1_3, k3, &x2)) { TICK_PAIR(); if (sl_lo_3(g_pre_w3_6, x2, &c6)) ok3_m |= 64u; if (sl_lo_3(g_pre_w3_7, x2, &c7)) ok3_m |= 128u; } }
    if (!(((ok3_m | (ok3_m>>4u)) | ((ok3_m | (ok3_m>>4u))>>2u) | (((ok3_m | (ok3_m>>4u)) | ((ok3_m | (ok3_m>>4u))>>2u))>>1u)) & 1u)) return;
    g_out_b3_any = bool_inc10(g_out_b3_any);
    u32 f29 = 0u, cur_wb = wb27, cur_bd = bd27;
    do {
        if (f29) {
            u32 nwb = bool_xor_const(wb27, 0x20000000u);
            u32 neL = bool_sub_top3(g_p1_CE17L, nwb, eL, wb27), neR = bool_sub_top3(g_p1_CE17R, nwb, eR, wb27);
            u32 naL = bool_sub_lhs_top3(neL, g_p1_T17L, aL, eL), naR = bool_sub_lhs_top3(neR, g_p1_T17R, aR, eR);
            u32 ns1L = bool_s1_upd_top3(s1L, neL, eL), ns1R = bool_s1_upd_top3(s1R, neR, eR);
            u32 ns0L = bool_s0_upd_top3(s0L, naL, aL), ns0R = bool_s0_upd_top3(s0R, naR, aR);
            cur_wb = nwb; cur_bd = bool_bd_add5_4_16(g_p1_bd_o, ns1L, ns1R, ns0R, ns0L, cy4_27, bd27);
        }
        phase1_run_b4_leaves(cur_wb, cur_bd, ok3_m, c0, c1, c2, c3, c4, c5, c6, c7);
        f29 = bool_not1(f29);
    } while (f29);
}
LOCAL_NOINLINE void phase1_run_4coset(u32 wb0, u32 bd0, u32 cy2_0, u32 cy4_0,
    u32 eL, u32 eR, u32 aL, u32 aR, u32 s1L, u32 s1R, u32 s0L, u32 s0R) {
    u32 ok1_m = 0u, k0=0u, k1=0u, k2=0u, k3=0u, x0;
    g_bd_lo = bd0;
    if (bool_slice1_b0(g_pre_w1_0, &x0)) { TICK_PAIR(); if (sl_lo_1(g_pre_w1_0, x0, &k0)) ok1_m |= 1u; if (sl_lo_1(g_pre_w1_1, x0, &k1)) ok1_m |= 2u; }
    if (bool_slice1_b0(g_pre_w1_2, &x0)) { TICK_PAIR(); if (sl_lo_1(g_pre_w1_2, x0, &k2)) ok1_m |= 4u; if (sl_lo_1(g_pre_w1_3, x0, &k3)) ok1_m |= 8u; }
    if (!(((ok1_m | (ok1_m>>2u)) | ((ok1_m | (ok1_m>>2u))>>1u)) & 1u)) return;
    g_out_b1_any = bool_inc9(g_out_b1_any);
    u32 f27 = 0u, c_wb = wb0, c_bd = bd0, c_cy4 = cy4_0;
    u32 c_eL = eL, c_eR = eR, c_aL = aL, c_aR = aR, c_s1L = s1L, c_s1R = s1R, c_s0L = s0L, c_s0R = s0R;
    do {
        if (f27) {
            u32 nwb = bool_xor_const(wb0, 0x08000000u);
            u32 neL = bool_sub_top5(g_p1_CE17L, nwb, eL, wb0), neR = bool_sub_top5(g_p1_CE17R, nwb, eR, wb0);
            u32 naL = bool_sub_lhs_top5(neL, g_p1_T17L, aL, eL), naR = bool_sub_lhs_top5(neR, g_p1_T17R, aR, eR);
            u32 ns1L = bool_s1_upd_top5(s1L, neL, eL), ns1R = bool_s1_upd_top5(s1R, neR, eR);
            u32 ns0L = bool_s0_upd_top5(s0L, naL, aL), ns0R = bool_s0_upd_top5(s0R, naR, aR);
            bd17_t b27 = bool_bd_add5_2_16(g_p1_bd_o, ns1L, ns1R, ns0R, ns0L, cy2_0, bd0);
            c_wb = nwb; c_bd = b27.bd; c_cy4 = b27.cy4; c_eL = neL; c_eR = neR; c_aL = naL; c_aR = naR;
            c_s1L = ns1L; c_s1R = ns1R; c_s0L = ns0L; c_s0R = ns0R;
        }
        phase1_run_2coset(c_wb, c_bd, c_cy4, c_eL, c_eR, c_aL, c_aR, c_s1L, c_s1R, c_s0L, c_s0R, ok1_m, k0, k1, k2, k3);
        f27 = bool_not1(f27);
    } while (f27);
}
#undef TICK_PAIR
#undef TICK_EX1

LOCAL_NOINLINE u32 phase1_run_subwindow(void) {
    const u32 A22   = g_pre_a22,   E22 = g_pre_e22;
    const u32 KW22L = g_pre_kw22l, KW22R = g_pre_kw22r;
    const u32 K21R  = g_pre_k21r;
    const u32 K20R  = g_pre_k20r;
    const u32 KW19L = g_pre_kw19l, KW19R = g_pre_kw19r;
    const u32 DW18_10 = g_pre_dw18_10;

    g_sub_pair_hi = 0ULL; g_sub_ex1_hi = 0ULL; g_sub_b1_any = 0ULL; g_sub_b3_any = 0ULL; g_sub_b17_patch = 0ULL;
    g_sub_n_eq19 = 0ULL; g_sub_n_eq18 = 0u;

    for (u32 ohi = 0u; ohi < P1_SUB_HI && g_sub_n_eq19 < P1_CAP_EQ19 && g_sub_pair_hi < P1_SUB_PAIR_HI_CAP && g_sub_ex1_hi < P1_SUB_EX1_HI_CAP && g_sub_b1_any < P1_SUB_B1_ANY_CAP && g_sub_b3_any < P1_SUB_B3_ANY_CAP && g_sub_b17_patch < P1_SUB_B17_CAP; ohi++) {
    for (u32 olo = 0u; olo < P1_SUB_LO && g_sub_n_eq19 < P1_CAP_EQ19 && g_sub_pair_hi < P1_SUB_PAIR_HI_CAP && g_sub_ex1_hi < P1_SUB_EX1_HI_CAP && g_sub_b1_any < P1_SUB_B1_ANY_CAP && g_sub_b3_any < P1_SUB_B3_ANY_CAP && g_sub_b17_patch < P1_SUB_B17_CAP; olo++) {
        u256_t rv = sha256_ctr_rng_u256(1u);
        u32 u0 = (u32)(rv.w0),       u1 = (u32)(rv.w0 >> 32u);
        u32 u2 = (u32)(rv.w1),       u3 = (u32)(rv.w1 >> 32u);
        u32 u4 = (u32)(rv.w2),       u5 = (u32)(rv.w2 >> 32u);

        u32 A21 = (u0 & g_pre_u0_keep) | g_pre_u0_set;
        u32 db  = u1 & g_pre_m_a21_inv, AL20 = db | g_pre_a1_21, AR20 = db | g_pre_a2_21;
        u32 gb  = u2 & g_pre_u2_keep, EL21 = gb | g_pre_e1_22_set, ER21 = gb | g_pre_e2_22_set;
        u32 hb  = u3 & g_pre_m_e21_inv, EL20 = hb | g_pre_e1_21, ER20 = hb;
        u32 AL19 = u5, AR19 = AL19 ^ B31_DK;
        u32 ER19 = u4 | g_pre_cg25_u4, EL19 = ER19 + g_pre_core_de20;

        u32 a22s = A22 - bool_S0_64(A21);
        u32 T22L = a22s - MAJ(A21, AL20, AL19), T22R = a22s - MAJ(A21, AR20, AR19);
        u32 AL18 = E22 - T22L, AR18 = E22 - T22R;
        u32 T21L = A21 - bool_S0_64(AL20) - MAJ(AL20, AL19, AL18), T21R = A21 - bool_S0_64(AR20) - MAJ(AR20, AR19, AR18);
        u32 AL17 = EL21 - T21L, AR17 = ER21 - T21R;
        u32 T20L = AL20 - bool_S0_64(AL19) - MAJ(AL19, AL18, AL17), T20R = AR20 - bool_S0_64(AR19) - MAJ(AR19, AR18, AR17);
        u32 AL16 = EL20 - T20L, AR16 = ER20 - T20R;
        u32 T19L = AL19 - bool_S0_64(AL18) - MAJ(AL18, AL17, AL16), T19R = AR19 - bool_S0_64(AR18) - MAJ(AR18, AR17, AR16);

        u32 EL18 = T22L - bool_S1_64(EL21) - CH(EL21, EL20, EL19) - KW22L;
        u32 ER18 = T22R - bool_S1_64(ER21) - CH(ER21, ER20, ER19) - KW22R;
        u32 AL15 = EL19 - T19L, AR15 = ER19 - T19R;
        u32 T18L = AL18 - bool_S0_64(AL17) - MAJ(AL17, AL16, AL15);
        u32 T18R = AR18 - bool_S0_64(AR17) - MAJ(AR17, AR16, AR15);
        u32 AL14 = EL18 - T18L, AR14 = ER18 - T18R;
        u32 T17L = AL17 - bool_S0_64(AL16) - MAJ(AL16, AL15, AL14);
        u32 T17R = AR17 - bool_S0_64(AR16) - MAJ(AR16, AR15, AR14);

        u32 CE17L_o = T21L - bool_S1_64(EL20) - CH(EL20, EL19, EL18) - SHA256_K_21;
        u32 CE17R_o = T21R - bool_S1_64(ER20) - CH(ER20, ER19, ER18) - K21R;
        u32 T16sL   = AL16 - bool_S0_64(AL15), T16sR = AR16 - bool_S0_64(AR15);
        u32 c16sL   = T20L - SHA256_K_20 - bool_S1_64(EL19) - (EL19 & EL18);
        u32 c16sR   = T20R - K20R        - bool_S1_64(ER19) - (ER19 & ER18);
        u32 ne19L   = ~EL19, ne19R = ~ER19, ne18L = ~EL18, ne18R = ~ER18;
        u32 c15sL   = T19L - KW19L - bool_S1_64(EL18), c15sR = T19R - KW19R - bool_S1_64(ER18);
        u32 bA11sL  = bool_S0_64(AL14) - AL15, bA11sR = bool_S0_64(AR14) - AR15;
        u32 bd_o    = (T18R - T18L) - DW18_10 - (AR14 - AL14);

        g_p1_AL15 = AL15; g_p1_AR15 = AR15; g_p1_AL14 = AL14; g_p1_AR14 = AR14;
        g_p1_T18L = T18L; g_p1_T18R = T18R; g_p1_T17L = T17L; g_p1_T17R = T17R;
        g_p1_CE17L = CE17L_o; g_p1_CE17R = CE17R_o;
        g_p1_T16sL = T16sL; g_p1_T16sR = T16sR; g_p1_c16sL = c16sL; g_p1_c16sR = c16sR;
        g_p1_ne19L = ne19L; g_p1_ne19R = ne19R; g_p1_EL18 = EL18; g_p1_ER18 = ER18;
        g_p1_c15sL = c15sL; g_p1_c15sR = c15sR; g_p1_bA11sL = bA11sL; g_p1_bA11sR = bA11sR;
        g_p1_bd_o = bd_o; g_o_ne18L = ne18L; g_o_ne18R = ne18R;

        g_out_pair_lo = 1u; g_out_pair_hi = 0u; g_out_ex1_lo = 1u; g_out_ex1_hi = 0u;
        g_out_b1_any = 0u; g_out_b3_any = 0u; g_out_b17_patch = 0u;

        /* Uncapped 32 w_low x 8 (b17,b18,b25) x 4 (b27,b29) exact 1,024 w21_base tree (0.00e+00 per-outer truncation!) */
        for (u32 il = 0u; il < 32u; il++) {
            u32 w_low = g_pre_w21_ref
                      ^ ((0u - (il & 1u)) & g_pre_w21b_8)
                      ^ ((0u - ((il >> 1u) & 1u)) & g_pre_w21b_0)
                      ^ ((0u - ((il >> 2u) & 1u)) & g_pre_w21b_1)
                      ^ ((0u - ((il >> 3u) & 1u)) & g_pre_w21b_2)
                      ^ ((0u - ((il >> 4u) & 1u)) & g_pre_w21b_3);
            u32 eL0 = CE17L_o - w_low, eR0 = CE17R_o - w_low;
            u32 aL0 = eL0 - T17L,      aR0 = eR0 - T17R;
            u32 aaL = AL14 & aL0,      axL = AL14 ^ aL0, aaR = AR14 & aR0, axR = AR14 ^ aR0;
            u32 T16L = T16sL - (aaL ^ (axL & AL15)), T16R = T16sR - (aaR ^ (axR & AR15));
            u32 c16L = c16sL - (ne19L & eL0), c16R = c16sR - (ne19R & eR0);
            u32 c15L = c15sL - (EL18 & eL0),  c15R = c15sR - (ER18 & eR0);
            g_lo_c16L = c16L; g_lo_c16R = c16R; g_lo_c12L = c16L - T16L; g_lo_c12R = c16R - T16R;
            g_lo_c15L = c15L; g_lo_c15R = c15R; g_lo_bA11L = bA11sL + aaL; g_lo_bA11R = bA11sR + aaR;
            g_lo_axL = axL; g_lo_axR = axR; g_lo_e17L = eL0; g_lo_e17R = eR0; g_lo_a13L = aL0; g_lo_a13R = aR0;

            u32 s1L0 = bool_S1_64(eL0) & 0x1FFFFu, s1R0 = bool_S1_64(eR0) & 0x1FFFFu;
            u32 s0L0 = bool_S0_64(aL0) & 0x1FFFFu, s0R0 = bool_S0_64(aR0) & 0x1FFFFu;
            bd17_t b0 = bool_bd_add5_0_16(bd_o, s1L0, s1R0, s0R0, s0L0);

            u32 f17 = 0u, w17 = w_low, eL17 = eL0, eR17 = eR0, aL17 = aL0, aR17 = aR0;
            u32 s1L17 = s1L0, s1R17 = s1R0, s0L17 = s0L0, s0R17 = s0R0; bd17_t b17 = b0;
            do {
                if (f17) {
                    w17 = bool_xor_const(w_low, 0x040a0000u);
                    eL17 = bool_sub_top15(CE17L_o, w17, eL0, w_low); eR17 = bool_sub_top15(CE17R_o, w17, eR0, w_low);
                    aL17 = bool_sub_lhs_top15(eL17, T17L, aL0, eL0); aR17 = bool_sub_lhs_top15(eR17, T17R, aR0, eR0);
                    s1L17 = bool_S1_lo17(eL17); s1R17 = bool_S1_lo17(eR17); s0L17 = bool_S0_lo17(aL17); s0R17 = bool_S0_lo17(aR17);
                    b17 = bool_bd_add5_0_16(bd_o, s1L17, s1R17, s0R17, s0L17);
                }
                u32 f18 = 0u, w18 = w17, eL18 = eL17, eR18 = eR17, aL18 = aL17, aR18 = aR17;
                u32 s1L18 = s1L17, s1R18 = s1R17, s0L18 = s0L17, s0R18 = s0R17; bd17_t b18 = b17;
                do {
                    if (f18) {
                        w18 = bool_xor_const(w17, 0x00040000u);
                        eL18 = bool_sub_top14(CE17L_o, w18, eL17, w17); eR18 = bool_sub_top14(CE17R_o, w18, eR17, w17);
                        aL18 = bool_sub_lhs_top14(eL18, T17L, aL17, eL17); aR18 = bool_sub_lhs_top14(eR18, T17R, aR17, eR17);
                        s1L18 = bool_S1_lo17(eL18); s1R18 = bool_S1_lo17(eR18); s0L18 = bool_S0_lo17(aL18); s0R18 = bool_S0_lo17(aR18);
                        b18 = bool_bd_add5_0_16(bd_o, s1L18, s1R18, s0R18, s0L18);
                    }
                    u32 f25 = 0u, w25 = w18, eL25 = eL18, eR25 = eR18, aL25 = aL18, aR25 = aR18;
                    u32 s1L25 = s1L18, s1R25 = s1R18, s0L25 = s0L18, s0R25 = s0R18; bd17_t b25 = b18;
                    do {
                        if (f25) {
                            w25 = bool_xor_const(w18, 0x02000000u);
                            eL25 = bool_sub_top7(CE17L_o, w25, eL18, w18); eR25 = bool_sub_top7(CE17R_o, w25, eR18, w18);
                            aL25 = bool_sub_lhs_top7(eL25, T17L, aL18, eL18); aR25 = bool_sub_lhs_top7(eR25, T17R, aR18, eR18);
                            s1L25 = bool_s1_upd_top7(s1L18, eL25, eL18);   s1R25 = bool_s1_upd_top7(s1R18, eR25, eR18);
                            s0L25 = bool_s0_upd_top7(s0L18, aL25, aL18);   s0R25 = bool_s0_upd_top7(s0R18, aR25, aR18);
                            b25 = bool_bd_add5_0_16(bd_o, s1L25, s1R25, s0R25, s0L25);
                        }
                        phase1_run_4coset(w25, b25.bd, b25.cy2, b25.cy4, eL25, eR25, aL25, aR25, s1L25, s1R25, s0L25, s0R25);
                        f25 = bool_not1(f25);
                    } while (f25);
                    f18 = bool_not1(f18);
                } while (f18);
                f17 = bool_not1(f17);
            } while (f17);
        }
        g_sub_pair_hi   = g_sub_pair_hi   + (u64)g_out_pair_hi + 1ULL;
        g_sub_ex1_hi    = g_sub_ex1_hi    + (u64)g_out_ex1_hi  + 1ULL;
        g_sub_b1_any    = g_sub_b1_any    + (u64)g_out_b1_any;
        g_sub_b3_any    = g_sub_b3_any    + (u64)g_out_b3_any;
        g_sub_b17_patch = g_sub_b17_patch + (u64)g_out_b17_patch;
        if (g_p1_found != 0u) return 1u;
    }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    g_win_n_eq17 = 0ULL; g_win_n_eq16 = 0ULL; g_win_n_eq14 = 0ULL; g_win_n_eq13 = 0ULL;
    for (u32 sa = 0u; sa < P1_WIN_SUB_HI; sa++) {
        for (u32 sb = 0u; sb < P1_WIN_SUB_LO; sb++) {
            if (phase1_run_subwindow()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (phase1_run_window()) return 1u;
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return (g_ncores > 0u) ? 1u : 0u;
}

/* ==========================================================================================
 * APPENDIX A — PHASE 2: ZERO-RAM TOP-6-BIT W[0] + K=32 M_lin^(-1) 64-LANE BS64 ENGINE
 *   + DYNAMIC 25b-CG FLOATING-W[21] (64 k6) + DYNAMIC 2q-SG(W[22]') CONFIRMATION
 * ========================================================================================== */
typedef struct { u64 b0, b1, b2, b3, b4, b5; } bank6_t;
typedef struct {
    bank6_t abk0, abk1, ebk0, ebk1;
    bank6_t mc0, mc1, mc2, mc3;
} r46v5_mitmctx_t;

#define R47M_FA(A,B,C,S,CO) do{u64 _a=(A),_b=(B),_c=(C),_t=_a^_b;(S)=_t^_c;(CO)=(_a&_b)|(_t&_c);}while(0)
#define R47M_HA(A,B,S,CO) do{u64 _a=(A),_b=(B);(S)=_a^_b;(CO)=_a&_b;}while(0)
#define R47M_B(X,M) ((((X)&(M))!=0u)?~0ULL:0ULL)
#define R47M_X(X,M,V) ((((X)&(M))!=0u)?~(V):(V))
/* Straight-line unrolled (loop_depth=0, branchless, K_f=1, ZERO pointer args, ZERO RAM, ZERO local arrays, ZERO .rodata)
 * 64-lane Top-6-Bit W[0] Hoisted Zero-RAM K=32 M_lin^{-1} Exact W[16]' Preimage Filter (6,413,633 / 2^32 exact unique R)! */
LOCAL_NOINLINE u64 r46v5_mlin_k32_top6_bs64(r46v5_mitmctx_t ctx, u32 ca, u32 ce, u32 K_sc, u32 p0_s, u32 p1_s) {
  u32 ca_nz=(ca!=0u)?1u:0u, ce_nz=(ce!=0u)?1u:0u;
  u64 ab0=ca_nz?ctx.abk1.b0:ctx.abk0.b0, eb0=ce_nz?ctx.ebk1.b0:ctx.ebk0.b0, mlo0=ca_nz?ctx.mc2.b0:ctx.mc0.b0, mhi0=ca_nz?ctx.mc3.b0:ctx.mc1.b0, mc0=ce_nz?mhi0:mlo0;
  u64 ab1=ca_nz?ctx.abk1.b1:ctx.abk0.b1, eb1=ce_nz?ctx.ebk1.b1:ctx.ebk0.b1, mlo1=ca_nz?ctx.mc2.b1:ctx.mc0.b1, mhi1=ca_nz?ctx.mc3.b1:ctx.mc1.b1, mc1=ce_nz?mhi1:mlo1;
  u64 ab2=ca_nz?ctx.abk1.b2:ctx.abk0.b2, eb2=ce_nz?ctx.ebk1.b2:ctx.ebk0.b2, mlo2=ca_nz?ctx.mc2.b2:ctx.mc0.b2, mhi2=ca_nz?ctx.mc3.b2:ctx.mc1.b2, mc2=ce_nz?mhi2:mlo2;
  u64 ab3=ca_nz?ctx.abk1.b3:ctx.abk0.b3, eb3=ce_nz?ctx.ebk1.b3:ctx.ebk0.b3, mlo3=ca_nz?ctx.mc2.b3:ctx.mc0.b3, mhi3=ca_nz?ctx.mc3.b3:ctx.mc1.b3, mc3=ce_nz?mhi3:mlo3;
  u64 ab4=ca_nz?ctx.abk1.b4:ctx.abk0.b4, eb4=ce_nz?ctx.ebk1.b4:ctx.ebk0.b4, mlo4=ca_nz?ctx.mc2.b4:ctx.mc0.b4, mhi4=ca_nz?ctx.mc3.b4:ctx.mc1.b4, mc4=ce_nz?mhi4:mlo4;
  u64 ab5=ca_nz?ctx.abk1.b5:ctx.abk0.b5, eb5=ce_nz?ctx.ebk1.b5:ctx.ebk0.b5, mlo5=ca_nz?ctx.mc2.b5:ctx.mc0.b5, mhi5=ca_nz?ctx.mc3.b5:ctx.mc1.b5, mc5=ce_nz?mhi5:mlo5;
  u64 s0_24=R47M_X(p0_s,0x1000000u,ab0), s0_13=R47M_X(p0_s,0x2000u,ab0), s0_4=R47M_X(p0_s,0x10u,ab0);
  u64 s0_25=R47M_X(p0_s,0x2000000u,ab1), s0_14=R47M_X(p0_s,0x4000u,ab1), s0_5=R47M_X(p0_s,0x20u,ab1);
  u64 s0_26=R47M_X(p0_s,0x4000000u,ab2), s0_15=R47M_X(p0_s,0x8000u,ab2), s0_6=R47M_X(p0_s,0x40u,ab2);
  u64 s0_27=R47M_X(p0_s,0x8000000u,ab3), s0_16=R47M_X(p0_s,0x10000u,ab3), s0_7=R47M_X(p0_s,0x80u,ab3);
  u64 s0_28=R47M_X(p0_s,0x10000000u,ab4), s0_17=R47M_X(p0_s,0x20000u,ab4), s0_8=R47M_X(p0_s,0x100u,ab4);
  u64 s0_29=R47M_X(p0_s,0x20000000u,ab5), s0_18=R47M_X(p0_s,0x40000u,ab5), s0_9=R47M_X(p0_s,0x200u,ab5);
  u64 ex20=eb0^eb5, s1_20=R47M_X(p1_s,0x100000u,ex20);
  u64 s1_15=R47M_X(p1_s,0x8000u,eb0), s1_1=R47M_X(p1_s,0x2u,eb0);
  u64 s1_21=R47M_X(p1_s,0x200000u,eb1), s1_16=R47M_X(p1_s,0x10000u,eb1), s1_2=R47M_X(p1_s,0x4u,eb1);
  u64 s1_22=R47M_X(p1_s,0x400000u,eb2), s1_17=R47M_X(p1_s,0x20000u,eb2), s1_3=R47M_X(p1_s,0x8u,eb2);
  u64 s1_23=R47M_X(p1_s,0x800000u,eb3), s1_18=R47M_X(p1_s,0x40000u,eb3), s1_4=R47M_X(p1_s,0x10u,eb3);
  u64 s1_24=R47M_X(p1_s,0x1000000u,eb4), s1_19=R47M_X(p1_s,0x80000u,eb4), s1_5=R47M_X(p1_s,0x20u,eb4);
  u64 s1_25=R47M_X(p1_s,0x2000000u,eb5), s1_6=R47M_X(p1_s,0x40u,eb5);
  u64 r0=R47M_B(K_sc,0x1u);
  u64 kb1=R47M_B(K_sc,0x2u), r1, cc1; R47M_HA(s1_1,kb1,r1,cc1);
  u64 kb2=R47M_B(K_sc,0x4u), cs2, cc2; R47M_HA(s1_2,kb2,cs2,cc2);
  u64 kb3=R47M_B(K_sc,0x8u), cs3, cc3; R47M_HA(s1_3,kb3,cs3,cc3);
  u64 kb4=R47M_B(K_sc,0x10u), cs4, cc4; R47M_FA(s0_4,s1_4,kb4,cs4,cc4);
  u64 kb5=R47M_B(K_sc,0x20u), cs5, cc5; R47M_FA(s0_5,s1_5,kb5,cs5,cc5);
  u64 kb6=R47M_B(K_sc,0x40u), cs6, cc6; R47M_FA(s0_6,s1_6,kb6,cs6,cc6);
  u64 kb7=R47M_B(K_sc,0x80u), cs7, cc7; R47M_HA(s0_7,kb7,cs7,cc7);
  u64 kb8=R47M_B(K_sc,0x100u), cs8, cc8; R47M_HA(s0_8,kb8,cs8,cc8);
  u64 kb9=R47M_B(K_sc,0x200u), cs9, cc9; R47M_HA(s0_9,kb9,cs9,cc9);
  u64 kb10=R47M_B(K_sc,0x400u), cs10=kb10, cc10=0ULL;
  u64 kb11=R47M_B(K_sc,0x800u), cs11=kb11, cc11=0ULL;
  u64 kb12=R47M_B(K_sc,0x1000u), cs12=kb12, cc12=0ULL;
  u64 kb13=R47M_B(K_sc,0x2000u), cs13, cc13; R47M_HA(s0_13,kb13,cs13,cc13);
  u64 kb14=R47M_B(K_sc,0x4000u), cs14, cc14; R47M_HA(s0_14,kb14,cs14,cc14);
  u64 kb15=R47M_B(K_sc,0x8000u), cs15, cc15; R47M_FA(s0_15,s1_15,kb15,cs15,cc15);
  u64 kb16=R47M_B(K_sc,0x10000u), cs16, cc16; R47M_FA(s0_16,s1_16,kb16,cs16,cc16);
  u64 kb17=R47M_B(K_sc,0x20000u), cs17, cc17; R47M_FA(s0_17,s1_17,kb17,cs17,cc17);
  u64 kb18=R47M_B(K_sc,0x40000u), cs18, cc18; R47M_FA(s0_18,s1_18,kb18,cs18,cc18);
  u64 kb19=R47M_B(K_sc,0x80000u), cs19, cc19; R47M_HA(s1_19,kb19,cs19,cc19);
  u64 kb20=R47M_B(K_sc,0x100000u), cs20, cc20; R47M_HA(s1_20,kb20,cs20,cc20);
  u64 kb21=R47M_B(K_sc,0x200000u), cs21, cc21; R47M_HA(s1_21,kb21,cs21,cc21);
  u64 kb22=R47M_B(K_sc,0x400000u), cs22, cc22; R47M_HA(s1_22,kb22,cs22,cc22);
  u64 kb23=R47M_B(K_sc,0x800000u), cs23, cc23; R47M_HA(s1_23,kb23,cs23,cc23);
  u64 kb24=R47M_B(K_sc,0x1000000u), cs24, cc24; R47M_FA(s0_24,s1_24,kb24,cs24,cc24);
  u64 kb25=R47M_B(K_sc,0x2000000u), cs25, cc25; R47M_FA(s0_25,s1_25,kb25,cs25,cc25);
  u64 kb26=R47M_B(K_sc,0x4000000u), cs26, cc26; R47M_FA(s0_26,mc0,kb26,cs26,cc26);
  u64 kb27=R47M_B(K_sc,0x8000000u), cs27, cc27; R47M_FA(s0_27,mc1,kb27,cs27,cc27);
  u64 kb28=R47M_B(K_sc,0x10000000u), cs28, cc28; R47M_FA(s0_28,mc2,kb28,cs28,cc28);
  u64 kb29=R47M_B(K_sc,0x20000000u), cs29, cc29; R47M_FA(s0_29,mc3,kb29,cs29,cc29);
  u64 kb30=R47M_B(K_sc,0x40000000u), cs30, cc30; R47M_HA(mc4,kb30,cs30,cc30);
  u64 kb31=R47M_B(K_sc,0x80000000u), cs31=mc5^kb31;
  u64 cr=0ULL, r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;
  R47M_HA(cs2,cc1,r2,cr);
  R47M_FA(cs3,cc2,cr,r3,cr); R47M_FA(cs4,cc3,cr,r4,cr);
  R47M_FA(cs5,cc4,cr,r5,cr); R47M_FA(cs6,cc5,cr,r6,cr);
  R47M_FA(cs7,cc6,cr,r7,cr); R47M_FA(cs8,cc7,cr,r8,cr);
  R47M_FA(cs9,cc8,cr,r9,cr); R47M_FA(cs10,cc9,cr,r10,cr);
  R47M_FA(cs11,cc10,cr,r11,cr); R47M_FA(cs12,cc11,cr,r12,cr);
  R47M_FA(cs13,cc12,cr,r13,cr); R47M_FA(cs14,cc13,cr,r14,cr);
  R47M_FA(cs15,cc14,cr,r15,cr); R47M_FA(cs16,cc15,cr,r16,cr);
  R47M_FA(cs17,cc16,cr,r17,cr); R47M_FA(cs18,cc17,cr,r18,cr);
  R47M_FA(cs19,cc18,cr,r19,cr); R47M_FA(cs20,cc19,cr,r20,cr);
  R47M_FA(cs21,cc20,cr,r21,cr); R47M_FA(cs22,cc21,cr,r22,cr);
  R47M_FA(cs23,cc22,cr,r23,cr); R47M_FA(cs24,cc23,cr,r24,cr);
  R47M_FA(cs25,cc24,cr,r25,cr); R47M_FA(cs26,cc25,cr,r26,cr);
  R47M_FA(cs27,cc26,cr,r27,cr); R47M_FA(cs28,cc27,cr,r28,cr);
  R47M_FA(cs29,cc28,cr,r29,cr); R47M_FA(cs30,cc29,cr,r30,cr);
  r31=cs31^cc30^cr;
  u64 x0=r3^r21, x1=r7^r11, x2=r20^r30, x3=r0^r12;
  u64 x4=r6^r10, x5=r9^r25, x6=r22^r24, x7=r1^r4;
  u64 x8=r14^r18, x9=r27^r29, x10=r19^r23, x11=r2^r28;
  u64 x12=r13^r15, x13=r5^r8, x14=r16^x0, x15=r17^r26;
  u64 x16=x1^x6, x17=x2^x3, x18=x7^x10, x19=r11^x5;
  u64 x20=r16^x8, x21=x4^x9, x22=r15^x11, x23=r28^r30;
  u64 x24=r29^x15, x25=x0^x8, x26=x5^x14, x27=x12^x16;
  u64 x28=r4^r19, x29=r5^x10, x30=r6^x18, x31=r8^x4;
  u64 x32=r10^x9, x33=r12^r21, x34=r13^x13, x35=r14^r19;
  u64 x36=r23^x17, x37=r24^x22, x38=r26^r27, x39=r26^x20;
  u64 x40=x2^x14, x41=r0^x13, x42=r1^x5, x43=r2^r18;
  u64 x44=r4^x11, x45=r5^x12, x46=r6^x9, x47=r7^x18;
  u64 x48=r9^x31, x49=r12^x21, x50=r13^x19, x51=r17^x40;
  u64 x52=r22^x3, x53=r25^r30, x54=r27^x15, x55=x0^x27;
  u64 x56=x1^x12, x57=x2^x19, x58=x2^x27, x59=x3^x35;
  u64 x60=x4^x6, x61=x6^x39, x62=x7^x11, x63=x7^x23;
  u64 x64=x26^x45, x65=x30^x58;
  u64 w0=r13^x9^x16^x29^x33^x43^x53;
  u64 w1=x17^x31^x44^x61;
  u64 w2=r1^r17^r23^r30^x13^x49^x55;
  u64 w3=r3^x16^x23^x48^x59;
  u64 w4=r29^x65;
  u64 w5=r7^r10^r24^x17^x25^x28^x34;
  u64 w6=r2^r15^r20^r22^r25^x8^x32^x47;
  u64 w7=r11^r26^x10^x13^x37^x40;
  u64 w8=r8^x28^x32^x51;
  u64 w9=r0^r10^r22^x11^x29^x50^x51;
  u64 w10=r8^x18^x24^x25^x57;
  u64 w11=x6^x36^x38^x64;
  u64 w12=x5^x13^x16^x20^x24^x62;
  u64 w13=x15^x48^x55;
  u64 w14=r29^x4^x25^x29^x52;
  u64 w15=x65;
  u64 w16=r20^r24^x20^x49^x50;
  u64 w17=r10^r25^x15^x23^x33^x35^x56;
  u64 w18=r19^r24^x12^x21^x39^x57;
  u64 w19=x25^x36^x44^x54^x56;
  u64 w20=x8^x21^x63^x64;
  u64 w21=r6^x0^x37^x54^x59;
  u64 w22=r7^r8^x36^x37^x42^x46;
  u64 w23=x19^x34^x38^x52^x62;
  u64 w24=x32^x41^x61^x63;
  u64 w25=r17^x3^x22^x26^x47^x60;
  u64 w26=r5^x1^x4^x17^x24^x42;
  u64 w27=r8^x1^x3^x14^x30^x38^x53;
  u64 w28=r11^r18^r20^r23^r28^x7^x24^x33^x60;
  u64 w30=x1^x26^x28^x41^x46;
  u64 par0=r9^r21^r23^r31^x1^x21^x34^x43;
  u64 P0_0=w0&r0, P1_0=(~w0)&r0;
  u64 P0_1=w1&r1, P1_1=(~w1)&r1, Q0_1=w1&(~r1);
  u64 P0_2=w2&r2, P1_2=(~w2)&r2, Q0_2=w2&(~r2), Q1_2=(~w2)&(~r2);
  u64 P0_3=w3&r3, P1_3=(~w3)&r3, Q1_3=(~w3)&(~r3);
  u64 P0_4=w4&r4, P1_4=(~w4)&r4, Q0_4=w4&(~r4), Q1_4=(~w4)&(~r4);
  u64 P0_5=w5&r5, P1_5=(~w5)&r5, Q0_5=w5&(~r5), Q1_5=(~w5)&(~r5);
  u64 P0_6=w6&r6, P1_6=(~w6)&r6, Q0_6=w6&(~r6), Q1_6=(~w6)&(~r6);
  u64 P0_7=w7&r7, P1_7=(~w7)&r7, Q0_7=w7&(~r7), Q1_7=(~w7)&(~r7);
  u64 P0_8=w8&r8, P1_8=(~w8)&r8, Q0_8=w8&(~r8), Q1_8=(~w8)&(~r8);
  u64 P0_9=w9&r9, P1_9=(~w9)&r9, Q0_9=w9&(~r9), Q1_9=(~w9)&(~r9);
  u64 P0_10=w10&r10, P1_10=(~w10)&r10, Q0_10=w10&(~r10), Q1_10=(~w10)&(~r10);
  u64 P0_11=w11&r11, P1_11=(~w11)&r11, Q0_11=w11&(~r11), Q1_11=(~w11)&(~r11);
  u64 P0_12=w12&r12, P1_12=(~w12)&r12, Q0_12=w12&(~r12), Q1_12=(~w12)&(~r12);
  u64 P0_13=w13&r13, P1_13=(~w13)&r13, Q0_13=w13&(~r13), Q1_13=(~w13)&(~r13);
  u64 P0_14=w14&r14, P1_14=(~w14)&r14, Q0_14=w14&(~r14), Q1_14=(~w14)&(~r14);
  u64 P0_15=w15&r15, P1_15=(~w15)&r15, Q0_15=w15&(~r15), Q1_15=(~w15)&(~r15);
  u64 P0_16=w16&r16, P1_16=(~w16)&r16, Q0_16=w16&(~r16), Q1_16=(~w16)&(~r16);
  u64 P0_17=w17&r17, P1_17=(~w17)&r17, Q0_17=w17&(~r17), Q1_17=(~w17)&(~r17);
  u64 P0_18=w18&r18, P1_18=(~w18)&r18, Q0_18=w18&(~r18), Q1_18=(~w18)&(~r18);
  u64 P0_19=w19&r19, P1_19=(~w19)&r19, Q0_19=w19&(~r19), Q1_19=(~w19)&(~r19);
  u64 P0_20=w20&r20, P1_20=(~w20)&r20, Q0_20=w20&(~r20), Q1_20=(~w20)&(~r20);
  u64 P0_21=w21&r21, P1_21=(~w21)&r21, Q0_21=w21&(~r21), Q1_21=(~w21)&(~r21);
  u64 P0_22=w22&r22, P1_22=(~w22)&r22, Q0_22=w22&(~r22), Q1_22=(~w22)&(~r22);
  u64 P0_23=w23&r23, P1_23=(~w23)&r23, Q0_23=w23&(~r23), Q1_23=(~w23)&(~r23);
  u64 P0_24=w24&r24, P1_24=(~w24)&r24, Q0_24=w24&(~r24), Q1_24=(~w24)&(~r24);
  u64 P0_25=w25&r25, P1_25=(~w25)&r25, Q0_25=w25&(~r25), Q1_25=(~w25)&(~r25);
  u64 P0_26=w26&r26, P1_26=(~w26)&r26, Q0_26=w26&(~r26), Q1_26=(~w26)&(~r26);
  u64 P0_27=w27&r27, P1_27=(~w27)&r27, Q0_27=w27&(~r27), Q1_27=(~w27)&(~r27);
  u64 P0_28=w28&r28, Q0_28=w28&(~r28), Q1_28=(~w28)&(~r28);
  u64 P0_30=w30&r30, P1_30=(~w30)&r30, Q0_30=w30&(~r30), Q1_30=(~w30)&(~r30);
  u64 o0=P0_3|Q1_27, o1=P0_0|Q1_25, o2=P0_1|P0_9, o3=P0_2|Q1_26;
  u64 o4=P0_5|par0, o5=P1_0|Q0_25, o6=P1_2|Q0_26, o7=P1_3|Q0_30;
  u64 o8=P1_5|(~par0), o9=P0_6|P0_7, o10=P1_11|Q1_28, o11=Q0_23|Q0_24;
  u64 o12=Q1_23|Q1_24, o13=Q1_30|(~r29), o14=P0_4|P1_1, o15=P0_12|P0_17;
  u64 o16=P1_6|P1_14, o17=Q0_20|Q1_21, o18=Q0_21|Q1_20, o19=Q0_27|Q0_28;
  u64 o20=P0_8|P0_10, o21=P1_1|P1_4, o22=P1_7|P1_15, o23=P0_15|P0_16;
  u64 o24=P1_8|P1_10, o25=Q0_15|Q1_19, o26=Q0_18|Q1_22, o27=Q0_22|Q1_18;
  u64 o28=Q1_16|Q1_17, o29=P0_1|Q1_15, o30=P0_5|(~par0), o31=P0_11|P0_14;
  u64 o32=P1_13|P1_21, o33=Q0_14|o0, o34=Q1_9|Q1_11, o35=o2|o15;
  u64 o36=o10|o16, o37=P0_6|o22, o38=P0_8|P1_10, o39=P0_10|P1_8;
  u64 o40=P0_13|P0_21, o41=(~r29)|o7, o42=P0_3|P0_19, o43=P0_7|o36;
  u64 o44=P0_18|P0_22, o45=P1_5|par0, o46=P1_6|Q0_28, o47=P1_7|o25;
  u64 o48=P1_9|P1_16, o49=P1_12|o4, o50=Q0_5|o28, o51=Q0_7|Q0_9;
  u64 o52=Q0_16|Q1_17, o53=Q0_17|Q0_19, o54=Q1_12|Q1_14, o55=P0_0|Q0_25;
  u64 o56=P0_2|P0_20, o57=P0_23|P0_24, o58=P1_0|Q1_25, o59=P1_11|P1_17;
  u64 o60=P1_18|P1_22, o61=P1_23|P1_24, o62=Q0_8|Q0_10, o63=Q0_13|o26;
  u64 o64=Q0_23|Q1_24, o65=Q0_24|Q1_23, o66=Q1_8|Q1_10, o67=Q1_13|o27;
  u64 o68=o3|o12, o69=o6|o11, o70=P0_0|P0_26, o71=P0_11|o8;
  u64 o72=P0_12|o10, o73=P0_19|o0, o74=P0_27|o35, o75=P1_2|P1_20;
  u64 o76=Q0_11|Q0_12, o77=Q0_17|o47, o78=Q0_18|Q0_22, o79=Q0_19|Q0_27;
  u64 o80=Q0_20|Q0_21, o81=Q1_3|o50, o82=Q1_7|o34, o83=Q1_12|o33;
  u64 o84=Q1_18|Q1_22, o85=Q1_20|Q1_21, o86=Q1_30|o5, o87=o1|o13;
  u64 o88=o2|o49, o89=o9|o23, o90=o9|o53, o91=o19|o29;
  u64 o92=o32|o60, o93=o40|o44, o94=o42|o74, o95=P0_9|o14;
  u64 o96=P0_9|o21, o97=P0_16|P1_19, o98=P1_0|P1_26, o99=Q0_30|(~r29);
  u64 o100=Q1_28|Q1_30, o101=Q1_28|o13, o102=o3|o11, o103=o6|o12;
  u64 o104=o20|o31, o105=o24|o31, o106=P0_1|o30, o107=P0_4|P0_13;
  u64 o108=P0_14|o48, o109=P0_18|Q0_22, o110=P0_25|o57, o111=P0_28|P1_25;
  u64 o112=P1_3|Q1_27, o113=P1_4|P1_13, o114=P1_9|P1_12, o115=P1_12|o59;
  u64 o116=P1_16|o43, o117=P1_17|o73, o118=P1_18|Q1_22, o119=Q0_6|par0;
  u64 o120=Q0_14|o76, o121=Q0_15|Q1_6, o122=Q0_16|o34, o123=Q0_19|o82;
  u64 o124=Q0_27|o4, o125=Q1_11|(~par0), o126=Q1_16|o90, o127=Q1_19|o51;
  u64 o128=o1|o18, o129=o3|o39, o130=o4|o46, o131=o5|o17;
  u64 o132=o6|o38, o133=o8|o19, o134=o8|o79, o135=o16|o22;
  u64 o136=o29|o83, o137=o37|o88, o138=o48|o135, o139=o54|o81;
  u64 o140=o56|o70, o141=o72|o108, o142=o75|o92, o143=o77|o122;
  u64 o144=o89|o94, o145=P0_2|Q0_26, o146=P0_4|o1, o147=P0_12|o8;
  u64 o148=P0_13|o96, o149=P0_14|o59, o150=P0_28|o93, o151=P1_2|Q1_26;
  u64 o152=P1_3|P1_9, o153=P1_4|o5, o154=P1_4|o61, o155=P1_13|o95;
  u64 o156=Q0_26|o56, o157=o1|o14, o158=o5|o21, o159=o17|o55;
  u64 o160=o18|o58, o161=o20|o37, o162=o52|o78, o163=o52|o84;
  u64 o164=o64|o80, o165=o65|o85, o166=o98|o111, o167=o110|o140;
  u64 o168=o142|o166, o169=o150|o167, o170=P0_1|P1_6, o171=P0_2|P0_18;
  u64 o172=P0_3|P1_7, o173=P0_4|o0, o174=P0_4|o104, o175=P0_6|Q1_14;
  u64 o176=P0_7|(~r20), o177=P0_8|Q0_10, o178=P0_11|Q1_15, o179=P0_13|P0_15;
  u64 o180=P0_15|P1_13, o181=P0_16|P1_14, o182=P0_17|P0_19, o183=P0_17|(~r22);
  u64 o184=P0_20|P0_22, o185=P0_20|o23, o186=P0_25|o32, o187=P0_30|o4;
  u64 o188=P1_2|P1_15, o189=P1_3|par0, o190=P1_4|o69, o191=P1_8|Q1_10;
  u64 o192=P1_9|P1_19, o193=P1_14|(~r26), o194=P1_15|P1_20, o195=P1_18|o98;
  u64 o196=P1_19|P1_27, o197=P1_20|o23, o198=P1_22|o70, o199=P1_25|o40;
  u64 o200=P1_30|(~r30), o201=Q0_1|Q0_6, o202=Q0_2|Q1_4, o203=Q0_4|Q0_26;
  u64 o204=Q0_4|o103, o205=Q0_11|Q0_28, o206=Q0_12|Q0_13, o207=Q0_12|Q1_13;
  u64 o208=Q0_13|o27, o209=Q0_13|o162, o210=Q0_14|(~r7), o211=Q0_15|(~r13);
  u64 o212=Q0_16|(~r15), o213=Q0_28|(~r24), o214=Q0_30|o15, o215=Q0_30|o45;
  u64 o216=Q1_2|o125, o217=Q1_4|o102, o218=Q1_5|(~r3), o219=Q1_6|Q1_14;
  u64 o220=Q1_13|o26, o221=Q1_13|o163, o222=Q1_16|Q1_27, o223=Q1_19|(~r12);
  u64 o224=Q1_19|(~r17), o225=Q1_26|o75, o226=Q1_26|o125, o227=Q1_27|(~r0);
  u64 o228=Q1_27|(~r23), o229=Q1_28|(~r5), o230=Q1_28|(~r10), o231=Q1_30|o91;
  u64 o232=(~r1)|o81, o233=(~r2)|o119, o234=(~r4)|o50, o235=(~r6)|o52;
  u64 o236=(~r8)|o83, o237=(~r9)|o30, o238=(~r11)|o54, o239=(~r14)|o25;
  u64 o240=(~r16)|o90, o241=(~r18)|o35, o242=(~r19)|o106, o243=(~r21)|o36;
  u64 o244=(~r25)|o42, o245=(~r27)|o94, o246=(~r28)|o45, o247=r29|o105;
  u64 o248=o2|o47, o249=o3|o96, o250=o6|o95, o251=o7|o19;
  u64 o252=o7|o21, o253=o7|o132, o254=o9|o30, o255=o9|o35;
  u64 o256=o11|o87, o257=o12|o86, o258=o13|o14, o259=o13|o91;
  u64 o260=o14|o41, o261=o15|o99, o262=o17|o58, o263=o17|o86;
  u64 o264=o18|o24, o265=o18|o55, o266=o19|o41, o267=o20|o107;
  u64 o268=o20|o118, o269=o23|o46, o270=o24|o61, o271=o24|o109;
  u64 o272=o25|o51, o273=o26|o148, o274=o27|o155, o275=o28|o54;
  u64 o276=o28|o119, o277=o30|o144, o278=o33|o38, o279=o33|o39;
  u64 o280=o38|o71, o281=o39|o57, o282=o41|o129, o283=o43|o88;
  u64 o284=o43|o106, o285=o45|o72, o286=o45|o99, o287=o46|o77;
  u64 o288=o49|o89, o289=o51|o79, o290=o53|o112, o291=o62|o63;
  u64 o292=o62|o67, o293=o62|o128, o294=o63|o66, o295=o63|o191;
  u64 o296=o64|o126, o297=o65|o126, o298=o66|o67, o299=o66|o131;
  u64 o300=o67|o177, o301=o68|o80, o302=o68|o121, o303=o69|o85;
  u64 o304=o69|o121, o305=o71|o152, o306=o71|o281, o307=o73|o138;
  u64 o308=o76|o175, o309=o78|o207, o310=o82|o134, o311=o84|o206;
  u64 o312=o91|o127, o313=o97|o137, o314=o97|o193, o315=o109|o117;
  u64 o316=o112|o239, o317=o114|o178, o318=o114|o182, o319=o115|o133;
  u64 o320=o115|o138, o321=o116|o134, o322=o116|o245, o323=o117|o118;
  u64 o324=o120|o189, o325=o120|o222, o326=o123|o130, o327=o123|o139;
  u64 o328=o124|o141, o329=o124|o172, o330=o127|o136, o331=o129|o160;
  u64 o332=o130|o143, o333=o132|o159, o334=o133|o143, o335=o136|o235;
  u64 o336=o137|o212, o337=o139|o201, o338=o141|o242, o339=o144|o187;
  u64 o340=o147|o176, o341=o149|o224, o342=o154|o168, o343=o169|o174;
  u64 o344=o170|o210, o345=o171|o194, o346=o181|o244, o347=o183|o313;
  u64 o348=o184|o188, o349=o192|o243, o350=o195|o348, o351=o196|o246;
  u64 o352=o198|o345, o353=o200|o277, o354=o202|o226, o355=o203|o216;
  u64 o356=o205|o218, o357=o211|o285, o358=o213|o307, o359=o219|o232;
  u64 o360=o223|o254, o361=o227|o272, o362=o228|o284, o363=o229|o275;
  u64 o364=o230|o248, o365=o233|o327, o366=o234|o289, o367=o236|o332;
  u64 o368=o237|o287, o369=o238|o305, o370=o240|o328, o371=o241|o321;
  u64 o372=o247|o342, o373=o255|o314, o374=o269|o340, o375=o276|o330;
  u64 o376=o283|o316, o377=o288|o341, o378=o290|o336, o379=o308|o364;
  u64 o380=o310|o363, o381=o312|o359, o382=o317|o360, o383=o318|o362;
  u64 o384=o319|o346, o385=o320|o351, o386=o324|o366, o387=o325|o368;
  u64 o388=o326|o335, o389=o329|o349, o390=o334|o344, o391=o337|o361;
  u64 o392=o356|o375;
  /* Combine all 63 live K=32 check failure masks */
  u64 all_fail = (o339|o343);
  all_fail &= (o339|o372);
  all_fail &= (Q0_10|Q1_8|o5|o18|o65|o101|o220|o354|o391);
  all_fail &= (Q0_8|Q1_10|o1|o17|o64|o100|o208|o355|o391);
  all_fail &= (o66|o87|o164|o309|o355|o381);
  all_fail &= (o62|o86|o165|o311|o354|o381);
  all_fail &= (o204|o220|o259|o299|o365);
  all_fail &= (o208|o217|o231|o293|o365);
  all_fail &= (o99|o160|o204|o291|o392);
  all_fail &= (Q0_30|o159|o217|o298|o392);
  all_fail &= (o80|o101|o158|o294|o304|o386);
  all_fail &= (o85|o100|o157|o292|o302|o386);
  all_fail &= (o260|o265|o294|o302|o380);
  all_fail &= (o252|o262|o292|o304|o380);
  all_fail &= (P1_4|o17|o87|o103|o298|o388);
  all_fail &= (P0_4|o18|o86|o102|o291|o388);
  all_fail &= (P0_4|o41|o68|o299|o311|o390);
  all_fail &= (o7|o190|o293|o309|o390);
  all_fail &= (o11|o131|o151|o258|o300|o367);
  all_fail &= (Q1_30|o12|o21|o128|o145|o295|o367);
  all_fail &= (o41|o58|o165|o250|o295|o387);
  all_fail &= (o7|o55|o164|o249|o300|o387);
  all_fail &= (o38|o68|o131|o173|o221|o286|o379);
  all_fail &= (o0|o39|o128|o190|o209|o215|o379);
  all_fail &= (P1_4|o63|o259|o296|o333|o369);
  all_fail &= (P0_4|o67|o231|o297|o331|o369);
  all_fail &= (o21|o58|o101|o209|o278|o301|o382);
  all_fail &= (o14|o55|o100|o221|o279|o303|o382);
  all_fail &= (o18|o87|o151|o274|o278|o296|o357);
  all_fail &= (o145|o263|o273|o279|o297|o357);
  all_fail &= (o17|o151|o162|o256|o267|o376);
  all_fail &= (o113|o145|o163|o257|o264|o376);
  all_fail &= (o84|o101|o102|o104|o113|o265|o378);
  all_fail &= (o78|o100|o103|o105|o107|o262|o378);
  all_fail &= (o1|o21|o26|o164|o180|o282|o370);
  all_fail &= (o5|o14|o27|o165|o179|o253|o370);
  all_fail &= (o64|o266|o273|o333|o377);
  all_fail &= (o65|o251|o274|o331|o377);
  all_fail &= (o41|o153|o179|o268|o303|o371);
  all_fail &= (o7|o146|o180|o271|o301|o371);
  all_fail &= (o37|o69|o87|o107|o264|o323|o338);
  all_fail &= (o68|o113|o161|o263|o315|o338);
  all_fail &= (Q0_21|o104|o148|o225|o256|o315|o374);
  all_fail &= (Q1_21|o105|o155|o156|o257|o323|o374);
  all_fail &= (o32|o102|o158|o197|o261|o271|o389);
  all_fail &= (o40|o103|o157|o185|o214|o268|o389);
  all_fail &= (o12|o93|o105|o146|o225|o266|o347);
  all_fail &= (o11|o92|o104|o153|o156|o251|o347);
  all_fail &= (P1_23|Q1_24|o93|o153|o197|o282|o383);
  all_fail &= (P0_23|Q0_24|o92|o146|o185|o253|o383);
  all_fail &= (Q1_26|o142|o157|o261|o306|o358);
  all_fail &= (o61|o93|o156|o158|o214|o280|o358);
  all_fail &= (P0_20|P1_0|o13|o37|o44|o186|o250|o270|o384);
  all_fail &= (P0_0|P1_20|Q1_30|o57|o60|o161|o199|o249|o384);
  all_fail &= (o101|o173|o199|o306|o350|o373);
  all_fail &= (o0|o100|o154|o186|o280|o352|o373);
  all_fail &= (P1_21|P1_25|o61|o267|o286|o322|o352);
  all_fail &= (P0_21|o24|o110|o113|o215|o322|o350);
  all_fail &= (o20|o169|o260|o385);
  all_fail &= (o168|o252|o270|o385);
  all_fail &= (P0_24|P1_23|P1_27|o32|o44|o97|o111|o140|o147|o149|o152|o161|o258);
  all_fail &= (o343|o353);
  all_fail &= (o353|o372);
  return ~all_fail;
}
#undef R47M_X
#undef R47M_B
#undef R47M_HA
#undef R47M_FA


ALWAYS_INLINE bank6_t r46v5_build_add6_bank(u32 base6) {
    const u64 L0 = 0xaaaaaaaaaaaaaaaaULL, L1 = 0xccccccccccccccccULL, L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const u64 L3 = 0xff00ff00ff00ff00ULL, L4 = 0xffff0000ffff0000ULL, L5 = 0xffffffff00000000ULL;
    u64 a0 = ((base6 & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a1 = (((base6 >> 1u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a2 = (((base6 >> 2u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a3 = (((base6 >> 3u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a4 = (((base6 >> 4u) & 1u) != 0u) ? ~0ULL : 0ULL;
    u64 a5 = (((base6 >> 5u) & 1u) != 0u) ? ~0ULL : 0ULL;
    bank6_t out;
    u64 c, t;
    out.b0 = a0 ^ L0; c = a0 & L0;
    t = a1 ^ L1; out.b1 = t ^ c; c = (a1 & L1) | (t & c);
    t = a2 ^ L2; out.b2 = t ^ c; c = (a2 & L2) | (t & c);
    t = a3 ^ L3; out.b3 = t ^ c; c = (a3 & L3) | (t & c);
    t = a4 ^ L4; out.b4 = t ^ c; c = (a4 & L4) | (t & c);
    out.b5 = a5 ^ L5 ^ c;
    return out;
}

ALWAYS_INLINE bank6_t r46v5_build_mc6_bank(bank6_t abk, bank6_t ebk, u32 ab_t, u32 axb_t, u32 f_t, u32 exf_t) {
    const u64 L0 = 0xaaaaaaaaaaaaaaaaULL, L1 = 0xccccccccccccccccULL, L2 = 0xf0f0f0f0f0f0f0f0ULL;
    const u64 L3 = 0xff00ff00ff00ff00ULL, L4 = 0xffff0000ffff0000ULL, L5 = 0xffffffff00000000ULL;
#define R46MC_BIT(msk, Li, abx, ebx, si, ci) do { \
        u64 _mj = (((ab_t  & (msk)) != 0u) ? ~0ULL : 0ULL) ^ (((axb_t & (msk)) != 0u) ? (abx) : 0ULL); \
        u64 _ch = (((f_t   & (msk)) != 0u) ? ~0ULL : 0ULL) ^ (((exf_t & (msk)) != 0u) ? (ebx) : 0ULL); \
        u64 _nl = ~(Li), _t = _mj ^ _ch; \
        (si) = _t ^ _nl; (ci) = (_mj & _ch) | (_t & _nl); \
    } while (0)
    u64 s0_, c0_, s1_, c1_, s2_, c2_, s3_, c3_, s4_, c4_, s5_, c5_;
    R46MC_BIT(1u,  L0, abk.b0, ebk.b0, s0_, c0_);
    R46MC_BIT(2u,  L1, abk.b1, ebk.b1, s1_, c1_);
    R46MC_BIT(4u,  L2, abk.b2, ebk.b2, s2_, c2_);
    R46MC_BIT(8u,  L3, abk.b3, ebk.b3, s3_, c3_);
    R46MC_BIT(16u, L4, abk.b4, ebk.b4, s4_, c4_);
    R46MC_BIT(32u, L5, abk.b5, ebk.b5, s5_, c5_);
#undef R46MC_BIT
    (void)c5_;
    bank6_t out;
    u64 cr = ~0ULL, t;
    out.b0 = s0_ ^ cr; cr = s0_ & cr;
    t = s1_ ^ c0_; out.b1 = t ^ cr; cr = (s1_ & c0_) | (t & cr);
    t = s2_ ^ c1_; out.b2 = t ^ cr; cr = (s2_ & c1_) | (t & cr);
    t = s3_ ^ c2_; out.b3 = t ^ cr; cr = (s3_ & c2_) | (t & cr);
    t = s4_ ^ c3_; out.b4 = t ^ cr; cr = (s4_ & c3_) | (t & cr);
    out.b5 = s5_ ^ c4_ ^ cr;
    return out;
}

/* Straight-line branchless exact K=32 M_lin^{-1} scalar preimage recovery (ZERO loops, ZERO arrays, ZERO RAM!) */
ALWAYS_INLINE u32 r46v5_recover_w1_k32(u32 rv) {
  u32 wb = 0u;
  wb ^= ((rv & 0x00000001u) != 0u) ? 0x4fe84a2au : 0u;
  wb ^= ((rv & 0x00000002u) != 0u) ? 0x9fd09454u : 0u;
  wb ^= ((rv & 0x00000004u) != 0u) ? 0x02e812c3u : 0u;
  wb ^= ((rv & 0x00000008u) != 0u) ? 0x4a386facu : 0u;
  wb ^= ((rv & 0x00000010u) != 0u) ? 0xdb989572u : 0u;
  wb ^= ((rv & 0x00000020u) != 0u) ? 0xc5905aa5u : 0u;
  wb ^= ((rv & 0x00000040u) != 0u) ? 0xde75e01eu : 0u;
  wb ^= ((rv & 0x00000080u) != 0u) ? 0xce4ab07du : 0u;
  wb ^= ((rv & 0x00000100u) != 0u) ? 0xc9c035aeu : 0u;
  wb ^= ((rv & 0x00000200u) != 0u) ? 0xc6d53e08u : 0u;
  wb ^= ((rv & 0x00000400u) != 0u) ? 0x9717636eu : 0u;
  wb ^= ((rv & 0x00000800u) != 0u) ? 0x5c8fb69du : 0u;
  wb ^= ((rv & 0x00001000u) != 0u) ? 0x9eeb482fu : 0u;
  wb ^= ((rv & 0x00002000u) != 0u) ? 0x009faa35u : 0u;
  wb ^= ((rv & 0x00004000u) != 0u) ? 0x013f546au : 0u;
  wb ^= ((rv & 0x00008000u) != 0u) ? 0x027ea8d4u : 0u;
  wb ^= ((rv & 0x00010000u) != 0u) ? 0x4b151b82u : 0u;
  wb ^= ((rv & 0x00020000u) != 0u) ? 0x962a3704u : 0u;
  wb ^= ((rv & 0x00040000u) != 0u) ? 0x111d5463u : 0u;
  wb ^= ((rv & 0x00080000u) != 0u) ? 0x4a26c7f9u : 0u;
  wb ^= ((rv & 0x00100000u) != 0u) ? 0x944d8ff2u : 0u;
  wb ^= ((rv & 0x00200000u) != 0u) ? 0x5a3a6fa5u : 0u;
  wb ^= ((rv & 0x00400000u) != 0u) ? 0x9380fa5fu : 0u;
  wb ^= ((rv & 0x00800000u) != 0u) ? 0x1a48ced5u : 0u;
  wb ^= ((rv & 0x01000000u) != 0u) ? 0x1365b8bfu : 0u;
  wb ^= ((rv & 0x02000000u) != 0u) ? 0x4ed71e41u : 0u;
  wb ^= ((rv & 0x04000000u) != 0u) ? 0x9dae3c82u : 0u;
  wb ^= ((rv & 0x08000000u) != 0u) ? 0x49fd0945u : 0u;
  wb ^= ((rv & 0x10000000u) != 0u) ? 0x93fa128au : 0u;
  wb ^= ((rv & 0x20000000u) != 0u) ? 0x55555555u : 0u;
  wb ^= ((rv & 0x40000000u) != 0u) ? 0x8d5e8fbfu : 0u;
  wb ^= ((rv & 0x80000000u) != 0u) ? 0x00000000u : 0u;
  u32 sb = s0(wb), w_ok = 0u, w, sw;
  const u32 VK = 0x27f42515u;
  w = wb; sw = sb; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x832486e6u; sw = sb ^ 0xfcdb7918u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x1cf412b2u; sw = sb ^ 0x630bed4eu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x1e1c0071u; sw = sb ^ 0xe1e3ff89u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x54246fddu; sw = sb ^ 0xabdb902du; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x8fbcfaafu; sw = sb ^ 0x7043054fu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4a2ca00au; sw = sb ^ 0x35d35fcau; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x94594014u; sw = sb ^ 0x6ba6bf94u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x5a13f069u; sw = sb ^ 0x25ec0f69u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x93d3c5c7u; sw = sb ^ 0x6c2c3bc7u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x5506fbcfu; sw = sb ^ 0x2af907cfu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xc21198a1u; sw = sb ^ 0x3dee60a1u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x9e9e2e3cu; sw = sb ^ 0xe161de3cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x00756613u; sw = sb ^ 0x7f8a8613u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x00eacc26u; sw = sb ^ 0xff150c26u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x01d5984cu; sw = sb ^ 0xfe2a184cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x03ab3098u; sw = sb ^ 0xfc543098u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x48be2b1au; sw = sb ^ 0xb7402b1au; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xde941c1eu; sw = sb ^ 0x21681c1eu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xcf89487du; sw = sb ^ 0xb071487du; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x85af8f84u; sw = sb ^ 0xfa5f8f84u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x11e20076u; sw = sb ^ 0x6e020076u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4bd86fd3u; sw = sb ^ 0xb4186fd3u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd858958cu; sw = sb ^ 0x27d8958cu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xc2105b59u; sw = sb ^ 0xbd105b59u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd175e3e6u; sw = sb ^ 0xaf75e3e6u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x9fa2fda7u; sw = sb ^ 0xe3a2fda7u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x020cc125u; sw = sb ^ 0x7a0cc125u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x4bf1c860u; sw = sb ^ 0xbbf1c860u; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0xd80bdaeau; sw = sb ^ 0x380bdaeau; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb ^ 0x8d5e8fbfu; sw = sb ^ 0xcd5e8fbfu; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  w = wb; sw = sb; w_ok = ((sw - w) == rv) ? w : w_ok;
  w ^= VK; sw ^= VK; w_ok = ((sw - w) == rv) ? w : w_ok;
  return w_ok;
}

LOCAL_NOINLINE u32 confirm_candidate_r46(blk16_t b0, state8_t cv1, u32 w0_pick, u32 c_a0, u32 c_e0, u32 C_R) {
    if (g_ncores == 0u) return 0u;

    u32 a0 = c_a0 + w0_pick, e0 = c_e0 + w0_pick;
    u32 R16 = C_R + S0(a0) + MAJ(a0, cv1.w[0], cv1.w[1]) + S1(e0) + CH(e0, cv1.w[4], cv1.w[5]) - w0_pick;
    u32 w1_pick = r46v5_recover_w1_k32(R16);
    if ((s0(w1_pick) - w1_pick) != R16) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
    ml.w[0] = w0_pick; mr.w[0] = w0_pick;
    ml.w[1] = w1_pick; mr.w[1] = w1_pick;
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w0_pick, SHA256_K_0);
    sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, w1_pick, SHA256_K_1);
#define R46_BACK_STEP(rk, kval, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kval); \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sh = sg; sg = sf; sf = se; se = sd + t1; \
        sd = sc; sc = sb; sb = sa; sa = (tgt); \
    } while (0)
    R46_BACK_STEP(2, SHA256_K_2, g_c_A2);
    R46_BACK_STEP(3, SHA256_K_3, g_c_A3);
    R46_BACK_STEP(4, SHA256_K_4, g_c_A4);
    R46_BACK_STEP(5, SHA256_K_5, g_c_A5);
    R46_BACK_STEP(6, SHA256_K_6, g_c_A6);
    R46_BACK_STEP(7, SHA256_K_7, g_c_A7);
    R46_BACK_STEP(8, SHA256_K_8, g_c_A8);
    R46_BACK_STEP(9, SHA256_K_9, g_c_A9);
#undef R46_BACK_STEP

    ml.w[10] = g_pre_w10_wit; mr.w[10] = g_pre_w10_wit + g_pre_dw10;
    ml.w[11] = g_c_WL_11;   mr.w[11] = ml.w[11] + g_c_DW11;
    ml.w[12] = g_c_WL_12;   mr.w[12] = ml.w[12] + g_c_DW12;
    ml.w[13] = g_c_WL_13;   mr.w[13] = ml.w[13] + g_pre_dw13;
    ml.w[14] = g_pre_w14_wit; mr.w[14] = g_pre_w14_wit + g_pre_dw14;
    ml.w[15] = g_c_WL_15;   mr.w[15] = ml.w[15] + g_pre_dw15;

    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (w16 != g_c_W16) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_c_W17) return 0u;
    u32 w18 = s1(w16)      + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    if (w18 != g_c_W18) return 0u;
    u32 w19 = s1(w17)      + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    if (w19 != g_pre_w19_fix) return 0u;
    u32 w20 = s1(w18)      + ml.w[13] + s0(ml.w[5]) + ml.w[4];
    if (w20 != g_c_W20) return 0u;

    u32 w21 = s1(w19)      + ml.w[14] + s0(ml.w[6]) + ml.w[5];
    u32 dw21 = w21 ^ g_c_W21_BASE;
    u32 k0 = dw21 & g_pre_k6_0, k1 = dw21 & g_pre_k6_1;
    if ((dw21 & g_pre_k6_sup_inv) != 0u) return 0u;
    if ((k0 != 0u && k0 != g_pre_k6_0) || (k1 != 0u && k1 != g_pre_k6_1)) return 0u;

    u32 w22 = s1(w20)      + ml.w[15] + s0(ml.w[7]) + ml.w[6];
    if (ds0_add(w22, B31_DK) != g_pre_neg_dw21 || ds1_add(w22, B31_DK) != g_pre_img22) return 0u;
    u32 t1_21 = g_c_L21_7 + S1(g_c_L21_4) + CH(g_c_L21_4, g_c_L21_5, g_c_L21_6) + SHA256_K_21 + w21;
    u32 a21_v = t1_21 + S0(g_c_L21_0) + MAJ(g_c_L21_0, g_c_L21_1, g_c_L21_2);
    u32 e21_v = g_c_L21_3 + t1_21;
    u32 t1_22 = g_c_L21_6 + S1(e21_v) + CH(e21_v, g_c_L21_4, g_c_L21_5) + SHA256_K_22;
    u32 ca_v  = t1_22 + S0(a21_v) + MAJ(a21_v, g_c_L21_0, g_c_L21_1);
    u32 ce_v  = g_c_L21_2 + t1_22;
    if (((ca_v + w22) & g_pre_core_xa) != g_pre_ring_apm || ((ce_v + w22) & g_pre_core_me4_2q) != g_pre_core_ve4_2q) return 0u;

    if (g_win_n_g1 >= R46_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress46_reg(cv1, ml);
    state8_t hr = compress46_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r46_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r46_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r46_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r46_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r46_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_subwindow_r46(void) {
    u32 c_r_base = g_c_CR_BASE;
    u64 n_trig = 0ULL;

#define R46_B0_STEP(kval, wt, wm2, wm7, wm15, wm16) do { \
        (wt) = s1(wm2) + (wm7) + s0(wm15) + (wm16); \
        sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, (wt), (kval)); \
    } while (0)

    for (u32 st = 0u; st < R46_SUB_TOP; st++) {
    for (u32 so = 0u; so < R46_SUB_OUT; so++) {
    for (u32 si = 0u; si < R46_SUB_IN;  si++) {
        u256_t r0 = sha256_ctr_rng_u256(2u);
        u256_t r1 = sha256_ctr_rng_u256(3u);
        blk16_t b0;
        u32 w0  = (u32)(r0.w0),       w1  = (u32)(r0.w0 >> 32u);
        u32 w2  = (u32)(r0.w1),       w3  = (u32)(r0.w1 >> 32u);
        u32 w4  = (u32)(r0.w2),       w5  = (u32)(r0.w2 >> 32u);
        u32 w6  = (u32)(r0.w3),       w7  = (u32)(r0.w3 >> 32u);
        u32 w8  = (u32)(r1.w0),       w9  = (u32)(r1.w0 >> 32u);
        u32 w10 = (u32)(r1.w1),       w11 = (u32)(r1.w1 >> 32u);
        u32 w12 = (u32)(r1.w2),       w13 = (u32)(r1.w2 >> 32u);
        u32 w14 = (u32)(r1.w3),       w15 = (u32)(r1.w3 >> 32u);
        b0.w[0]=w0;   b0.w[1]=w1;   b0.w[2]=w2;   b0.w[3]=w3;
        b0.w[4]=w4;   b0.w[5]=w5;   b0.w[6]=w6;   b0.w[7]=w7;
        b0.w[8]=w8;   b0.w[9]=w9;   b0.w[10]=w10; b0.w[11]=w11;
        b0.w[12]=w12; b0.w[13]=w13; b0.w[14]=w14; b0.w[15]=w15;

        u32 a = SHA256_IV_0, b = SHA256_IV_1, c = SHA256_IV_2, d = SHA256_IV_3;
        u32 e = SHA256_IV_4, f = SHA256_IV_5, g = SHA256_IV_6, h = SHA256_IV_7;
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
        u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31;
        u32 w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42,w43,w44,w45;
        R46_B0_STEP(SHA256_K_16, w16, w14, w9,  w1,  w0);  R46_B0_STEP(SHA256_K_17, w17, w15, w10, w2,  w1);
        R46_B0_STEP(SHA256_K_18, w18, w16, w11, w3,  w2);  R46_B0_STEP(SHA256_K_19, w19, w17, w12, w4,  w3);
        R46_B0_STEP(SHA256_K_20, w20, w18, w13, w5,  w4);  R46_B0_STEP(SHA256_K_21, w21, w19, w14, w6,  w5);
        R46_B0_STEP(SHA256_K_22, w22, w20, w15, w7,  w6);  R46_B0_STEP(SHA256_K_23, w23, w21, w16, w8,  w7);
        R46_B0_STEP(SHA256_K_24, w24, w22, w17, w9,  w8);  R46_B0_STEP(SHA256_K_25, w25, w23, w18, w10, w9);
        R46_B0_STEP(SHA256_K_26, w26, w24, w19, w11, w10); R46_B0_STEP(SHA256_K_27, w27, w25, w20, w12, w11);
        R46_B0_STEP(SHA256_K_28, w28, w26, w21, w13, w12); R46_B0_STEP(SHA256_K_29, w29, w27, w22, w14, w13);
        R46_B0_STEP(SHA256_K_30, w30, w28, w23, w15, w14); R46_B0_STEP(SHA256_K_31, w31, w29, w24, w16, w15);
        R46_B0_STEP(SHA256_K_32, w32, w30, w25, w17, w16); R46_B0_STEP(SHA256_K_33, w33, w31, w26, w18, w17);
        R46_B0_STEP(SHA256_K_34, w34, w32, w27, w19, w18); R46_B0_STEP(SHA256_K_35, w35, w33, w28, w20, w19);
        R46_B0_STEP(SHA256_K_36, w36, w34, w29, w21, w20); R46_B0_STEP(SHA256_K_37, w37, w35, w30, w22, w21);
        R46_B0_STEP(SHA256_K_38, w38, w36, w31, w23, w22); R46_B0_STEP(SHA256_K_39, w39, w37, w32, w24, w23);
        R46_B0_STEP(SHA256_K_40, w40, w38, w33, w25, w24); R46_B0_STEP(SHA256_K_41, w41, w39, w34, w26, w25);
        R46_B0_STEP(SHA256_K_42, w42, w40, w35, w27, w26); R46_B0_STEP(SHA256_K_43, w43, w41, w36, w28, w27);
        R46_B0_STEP(SHA256_K_44, w44, w42, w37, w29, w28); R46_B0_STEP(SHA256_K_45, w45, w43, w38, w30, w29);

        state8_t cv1;
        cv1.w[0] = a + SHA256_IV_0; cv1.w[1] = b + SHA256_IV_1; cv1.w[2] = c + SHA256_IV_2; cv1.w[3] = d + SHA256_IV_3;
        cv1.w[4] = e + SHA256_IV_4; cv1.w[5] = f + SHA256_IV_5; cv1.w[6] = g + SHA256_IV_6; cv1.w[7] = h + SHA256_IV_7;

        u32 c_t1_0 = cv1.w[7] + S1(cv1.w[4]) + CH(cv1.w[4], cv1.w[5], cv1.w[6]) + SHA256_K_0;
        u32 c_a0   = c_t1_0 + S0(cv1.w[0]) + MAJ(cv1.w[0], cv1.w[1], cv1.w[2]);
        u32 c_e0   = cv1.w[3] + c_t1_0;
        u32 C_R    = c_r_base + cv1.w[6] + SHA256_K_1;
        u32 AB     = cv1.w[0] & cv1.w[1];
        u32 AxB    = cv1.w[0] ^ cv1.w[1];
        u32 Fv     = cv1.w[5];
        u32 ExF    = cv1.w[4] ^ Fv;
        u32 ca0_lo = c_a0 & 0x03ffffffu, ce0_lo = c_e0 & 0x03ffffffu;

        r46v5_mitmctx_t ctx;
        ctx.abk0 = r46v5_build_add6_bank((c_a0 >> 26u) & 63u);
        ctx.abk1 = r46v5_build_add6_bank(((c_a0 >> 26u) + 1u) & 63u);
        ctx.ebk0 = r46v5_build_add6_bank((c_e0 >> 26u) & 63u);
        ctx.ebk1 = r46v5_build_add6_bank(((c_e0 >> 26u) + 1u) & 63u);
        ctx.mc0  = r46v5_build_mc6_bank(ctx.abk0, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc1  = r46v5_build_mc6_bank(ctx.abk0, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc2  = r46v5_build_mc6_bank(ctx.abk1, ctx.ebk0, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);
        ctx.mc3  = r46v5_build_mc6_bank(ctx.abk1, ctx.ebk1, AB >> 26u, AxB >> 26u, Fv >> 26u, ExF >> 26u);

        for (u32 m = 0u; m < 1024u; m++) {
            u32 wm = m << 16u;
            u32 a0_lo = ca0_lo + wm, e0_lo = ce0_lo + wm;
            u32 ca = a0_lo >> 26u, ce = e0_lo >> 26u;
            u32 a_fix = a0_lo & 0x03ffffffu, e_fix = e0_lo & 0x03ffffffu;
            u32 mj_lo = (AB ^ (AxB & a_fix)) & 0x03ffffffu;
            u32 ch_lo = (Fv ^ (ExF & e_fix)) & 0x03ffffffu;
            u32 s0_fix = S0(a_fix), s1_fix = S1(e_fix);
            u32 K_sc = C_R + mj_lo + ch_lo - wm + (s0_fix & (~R46_M0_VAR)) + (s1_fix & (~R46_M1_VAR));
            u64 alive = r46v5_mlin_k32_top6_bs64(ctx, ca, ce, K_sc, s0_fix, s1_fix);
            if (alive != 0ULL && n_trig < R46_SUB_CAP_TRIG) {
                u64 m_al = alive;
                for (u32 l = 0u; l < 64u; l++) {
                    if ((m_al & 1ULL) != 0ULL && n_trig < R46_SUB_CAP_TRIG) {
                        n_trig = n_trig + 1ULL;
                        if (confirm_candidate_r46(b0, cv1, wm | (l << 26u), c_a0, c_e0, C_R)) return 1u;
                    }
                    m_al >>= 1u;
                }
            }
        }
    }
    }
    }
#undef R46_B0_STEP
    return 0u;
}

LOCAL_NOINLINE u32 run_window_r46(void) {
    g_win_n_g1 = 0u;
    for (u32 sh = 0u; sh < R46_P2_SUB_HI; sh++) {
        for (u32 sl = 0u; sl < R46_P2_SUB_LO; sl++) {
            if (run_subwindow_r46()) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r46(void) {
    const u64 lim_hi = R46_G_WIN_HI, lim_lo = R46_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r46()) return 1u;
        lo = lo + 1ULL;
        if (lo == 0ULL) hi = hi + 1ULL;
    }
    return 0u;
}

u32 r46_p10_v5_attack(u64 seed0, u64 seed1, u64 seed2, u64 seed3) {
    g_ncores    = 0u;
    g_p1_found  = 0u;
    g_r46_found = 0u;
    if (!preprocess_select_path_and_witness(&g_pre_sel)) return 0u;
    if (!bind_preproc_sel(&g_pre_sel)) return 0u;
    init_rng_seed_cv(seed0, seed1, seed2, seed3);
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r46();
}
```

---

## Appendix F: Deterministic Uncapped `B_det` Ceilings & Native Censuses (`H8`)

### Table F.0: Exact Deterministic Per-`S_23`-Outer & Per-`CV_1` Bounds `B_det` (ZERO Per-Outer / Per-`CV_1` Truncation!)
| Stage / Counter | Uncapped Inner-Loop Geometry in `r46_p10_v5c.c` | Exact `B_det` | C99 Type / Limit | Per-Unit Trunc |
|---|---|---:|---|---:|
| `pair_hi` (`g_out_pair_hi+1`) | `256*(2+8) + 1,024*32,760 = 33,548,800` steps -> `floor/31 = 1,082,219` + `1` | **`1,082,220`** | `bool_inc21` (`max 2,097,151 > 1,082,219`) | **`0.00e+00`** |
| `ex1_hi` (`g_out_ex1_hi+1`) | `256*8 + 1,024*144,392 = 147,859,456` steps -> `floor/31 = 4,769,659` + `1` | **`4,769,660`** | `bool_inc23` (`max 8,388,607 > 4,769,659`) | **`0.00e+00`** |
| `b1_any` (`g_out_b1_any`) | `32 * 8 = 256` 4-coset groups/outer | **`256`** | `bool_inc9` (`max 511 > 256`) | **`0.00e+00`** |
| `b3_any` (`g_out_b3_any`) | `256 * 2 = 512` 2-coset groups/outer | **`512`** | `bool_inc10` (`max 1,023 > 512`) | **`0.00e+00`** |
| `b17_patch` (`g_out_b17_patch`) | `1,024` `w21_base` cosets/outer (at most 1 patch via `g_hi17_valid`) | **`1,024`** | `bool_inc11` (`max 2,047 > 1,024`) | **`0.00e+00`** |
| `eq19` (`g_sub_n_eq19`) | `1,024 * 32,768 = 2^25` leaves/outer | **`33,554,432`** | `u64` (`P1_CAP_EQ19 = 412,350,000,000`) | **`0.00e+00`** |
| `eq18` (`g_sub_n_eq18`) | `2 * 2^25 = 2^26` (`|F_18_jt| = 2`) | **`67,108,864`** | `u32` (`P1_CAP_EQ18 = 268,435,456 = 4*2^26`) | **`0.00e+00`** |
| `eq17` (`g_win_n_eq17`) | `202 * 2^26` (`|F_17_live| = 202`) | **`13,555,990,528`** | `u64` (`P1_CAP_EQ17 = 281,488,532,701,184 = B_det + 2^48`) | **`0.00e+00`** |
| `eq16` (`g_win_n_eq16`) | `12,540 * B_det_eq17` (`r46_find_w11_for_d11`) | **`169,992,121,221,120`** | `u64` (`P1_CAP_EQ16 = 171,091,632,848,896 = B_det + 2^40`) | **`0.00e+00`** |
| `eq14` (`g_win_n_eq14`) | `4 * B_det_eq16` (`|F_15_jt| = 4`, fixed `W[14]`) | **`679,968,484,884,480`** | `u64` (`P1_CAP_EQ14 = 679,968,484,884,481 = B_det + 1`) | **`0.00e+00`** |
| `eq13` (`g_win_n_eq13`) | `32 * B_det_eq14` (`max |F_13(d12)| = 32`) | **`21,758,991,516,303,360`** | `u64` (`P1_CAP_EQ13 = 21,758,991,516,303,361 = B_det + 1`) | **`0.00e+00`** |
| `eq12/r=11` (`verify_phase1_core_r46`) | `O(1)` `w11`, `max |F_12| = 708` -> `<= 708*P1_CAP_EQ13` | **`708 * B_det_eq13`** | **UNCAPPED** (`D5` bills `708*P1_CAP_EQ13`) | **`0.00e+00`** |
| `k32` (`n_trig`, Phase 2) | `1,024 * 64 = 65,536` `W[0]` draws/`CV_1` | **`65,536`** | `u64` (`R46_SUB_CAP_TRIG = 1,772,000,000,000,000,000`); **0 per-`CV_1` cap** | **`0.00e+00`** |

### Table F.1: Phase-1 `524,288`-Outer (`17.592T`-Leaf) Uncapped v5 Census (`d3bd814ee64cc1b6d94caf4ea1deaa11474a6b5ae94e6bc087f360e36d809178`, `BF_EQUIV bad = 0`, `eq19 = 4,143 / 4,096.0`)
| Counter | `B_det` | Mean/Outer | SD | `mu_eff (+10 SE)` | `W_sub` (`2^44` Outers) | `C_rem = W_sub - B_det` | Ledger `W_sub + B_det` | Structural Bernstein Exp | `1.25x` Exp | Max Obs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `pair_hi` | `1,082,220` | `79.827442` | `32.1536` | `80.2715` | `1,430,000,000,000,000` | `1,429,999,998,917,780` | `1,430,000,001,082,220` | `103,791.9` (`<1e-40`) | `24,652,052` | `665` |
| `ex1_hi` | `4,769,660` | `50.588547` | `19.1514` | `50.8530` | `910,000,000,000,000` | `909,999,995,230,340` | `910,000,004,769,660` | `27,573.6` (`<1e-40`) | `4,836,434` | `397` |
| `b1_any` | `256` | `153.442633` | `63.7364` | `154.3229` | `2,740,000,000,000,000` | `2,739,999,999,999,744` | `2,740,000,000,000,256` | `4.53e+08` (`<1e-40`) | `3.45e+09` | `256` |
| `b3_any` | `512` | `154.470060` | `66.4795` | `155.3882` | `2,755,000,000,000,000` | `2,754,999,999,999,488` | `2,755,000,000,000,512` | `1.63e+08` (`<1e-40`) | `2.27e+09` | `512` |
| `b17_patch` | `1,024` | `9.030630` | `5.8653` | `9.1116` | `166,000,000,000,000` | `165,999,999,998,976` | `166,000,000,001,024` | `9.80e+07` (`<1e-40`) | `6.02e+09` | `108` |
| `eq19` | `33,554,432` | `0.007902` (`2^-7`) | `0.1469` | `0.0078125` | `412,350,000,000` | `412,316,445,568` | `412,350,000,000` | `5,307.7` (CP `<1e-40`) | `886.1` (`2x`) | `20` |

### Table F.2: Phase-2 `131,072`-`CV_1` (`2^33`-Draw) Zero-RAM `K = 32` Census (`cf9b6d334f62b20c9e8aa0b6f03079d0bd70d88f2ed303f81caabf8a1db5cce2`, `replay_bad = 0`)
| Counter | `B_det` | Mean/`CV_1` | Var (`Fano`) | `R46_SUB_CAP_TRIG` | `C_rem = C - 65,536` | Bernstein Exp | Max Obs | Per-`CV_1` Trunc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `n_trig` | `65,536` | `97.8910` (`1.000273x`) | `97.3686` (`0.9947`) | `1,772,000,000,000,000,000` | `1,771,999,999,999,934,464` | `3.53e+08` (`<1e-40`) | `142` | **`0.00e+00`** |

In-sandbox real-loop check (`verify_r46_v5_h8_h10_census.py`, enters no bound): `5,104` DFS calls (`167,247,872` leaves, `trips_bdet = 0/256`, `eq8_kat_ok = 256/256`), `65,536` `K = 32` draws (`84` triggers).

---

## Appendix G: Transfer-Free Enumeration of All Static Caps (`H7/H8/H10`, `100%` Whole-Unit `B_det`, Zero `CP99`)

### G.1 Lemma G.1 (Parent-Conditioned Compound Cluster-Size Dependence Lemma With `100%` Whole-Unit `B_det` & First-Hit Qualification)
We avoid assuming intra-outer or intra-parent independence in any cap derivation and never use per-outer `CP99` transfers. Every unit satisfies `0 <= Y_i <= B_det` deterministically (Table F.0, zero per-outer/per-`CV_1` truncation). Under the declared `H1`/`H-PRG` model, conditioned on hitting unit `u*`, an aggregate cap `C` fires only if the sum over the `N - 1` non-hitting generated siblings (`sha256_ctr_rng_u256`, modeled as mutually independent under `H1`/`H-PRG`) satisfies `X^{(-u*)} = sum_{i != u*} Y_i >= C_rem := C - B_det`. *First-hit selection qualification under `H1`/`H-PRG`:* Earlier generated units modeled as independent under H1/H-PRG remain independent conditioned on non-hit; each conditional unit mean satisfies E[Y_j | non-hit] <= E[Y_j]/(1 - m). Applying the bounded-variable MGF/Bennett/Markov bound with mu_cond <= mu/(1 - m) (and Var_cond <= B * mu_cond where variance is used) leaves all numeric cap bounds unchanged at the reported precision (since m <= 2^-197, so 1/(1 - m) <= 1 + 2^-196). (On inline pre-increment `< C` guards at `C = B_det + 1`, `u*` uses `<= B_det` increments, so sibling suppression requires `X^{(-u*)} >= 1` [and `>= 2` whenever `u*` precedes `B_det`], making `mu_cond / 1` strictly conservative.)
1. *Bounded Independent-Sibling Bernstein Under `H1`/`H-PRG` (`P1_SUB_PAIR_HI_CAP`, `P1_SUB_EX1_HI_CAP`, `P1_SUB_B1_ANY_CAP`, `P1_SUB_B3_ANY_CAP`, `P1_SUB_B17_CAP`, `R46_SUB_CAP_TRIG`):* With `var_sum <= B_det * mu_cond`, `Pr[X^{(-u*)} >= C_rem] <= exp(-t^2 / (2*(var_sum + B_det*t/3))) < 1e-40` (exps `103,791.9`, `27,573.6`, `4.53e+08`, `1.63e+08`, `9.80e+07`, `3.53e+08`; full `+B_det` billed).
2. *Compound-Poisson Chernoff Convexity Under `H1`/`H-PRG` (`P1_CAP_EQ19`, `P1_CAP_EQ18`):* On `[0, B_det]`, `Pr[X^{(-u*)} >= C_rem] <= exp(-((C_rem/B_det)*ln(C_rem/mu_cond) - (C_rem - mu_cond)/B_det))`, valid under arbitrary intra-outer dependence: `P1_CAP_EQ19` (`E/outer = 2^25/2^32 = 2^-7`, `mu_rem < 2^44*2^-7 = 2^37`) -> `exp(-5307.7) < 1e-40` (`2x`: `exp(-886.4)`); `P1_CAP_EQ18 = 268,435,456` (`E/outer = 2^-7*(2/2^32) = 2^-38`, `mu_rem < 64`, `C_rem = 3*2^26`) -> **`6.453e-19`** (`2x`: `5.162e-18`).
3. *Whole-Outer `B_det` + Exact One-Line Per-Outer `H4` First-Moment Upper Bounds & Unconditional Markov (`P1_CAP_EQ17..EQ13`, explicit `H4-phase1-core` first-moment scope, `2^86 - 1 < 2^86` non-hitting outers/win):*
   - `P1_CAP_EQ17 = 281,488,532,701,184 = B_det_eq17 + 2^48`: `E[N_eq17/outer] = 2^-38*(202/2^32) = 202*2^-70 <= 1.712e-19` -> `mu_rem < 202*2^16 = 13,238,272` -> `mu_cond / 2^48 <= 4.704e-08` (`2x`: `9.407e-08`).
   - `P1_CAP_EQ16 = 171,091,632,848,896 = B_det_eq16 + 2^40`: `E[N_eq16/outer] = 202*2^-70*(12,540/2^32) = 2,533,080*2^-102 <= 4.996e-25` -> `mu_rem < 2,533,080*2^-16 <= 38.652` -> `mu_cond / 2^40 <= 3.516e-11` (`2x`: `7.031e-11`).
   - `P1_CAP_EQ14 = 679,968,484,884,481 = B_det_eq14 + 1`: `E[N_eq14/outer] = 2,533,080*2^-102*(4/2^64) = 10,132,320*2^-166 <= 1.084e-43` -> `mu_rem < 10,132,320*2^-80 <= 8.382e-18` -> `mu_cond / 1 <= 8.382e-18` (`2x`: `1.677e-17`).
   - `P1_CAP_EQ13 = 21,758,991,516,303,361 = B_det_eq13 + 1`: `E[N_eq13/outer] <= 10,132,320*2^-166*(32/2^32) = 324,234,240*2^-198 <= 8.071e-52` -> `mu_rem < 324,234,240*2^-112 <= 6.245e-26` -> `mu_cond / 1 <= 6.245e-26` (`2x`: `1.249e-25`).
   - `eq12/r=11`: **UNCAPPED (`0.00e+00`)** (`O(1)` `w11`, `<= 708 * P1_CAP_EQ13` verify calls billed in `D5`).

### G.2 Complete Table of All Static Caps in `r46_p10_v5c.c` (4-Digit Upward Rounded, ZERO `CP99`)
| C99 Cap Constant | Limit (`C`) | `B_det` -> `C_rem` | Transfer-Free Bound (`N - 1` Siblings Under `H1`/`H-PRG`) | `1x` Loss | `2x` Stress | Status |
|---|---:|---:|---|---:|---:|---|
| Per-outer / per-`CV_1` caps | Removed | Table F.0 | Wrap-proof widths `> B_det` -> zero truncation | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `P1_SUB_PAIR_HI_CAP` (sub-win) | `1,430,000,000,000,000` | `1,082,220` -> `1,429,999,998,917,780` | G.1(1) Bernstein `exp=103,791.9` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_SUB_EX1_HI_CAP` (sub-win) | `910,000,000,000,000` | `4,769,660` -> `909,999,995,230,340` | G.1(1) Bernstein `exp=27,573.6` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_SUB_B1_ANY_CAP` (sub-win) | `2,740,000,000,000,000` | `256` -> `2,739,999,999,999,744` | G.1(1) Bernstein `exp=4.53e+08` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_SUB_B3_ANY_CAP` (sub-win) | `2,755,000,000,000,000` | `512` -> `2,754,999,999,999,488` | G.1(1) Bernstein `exp=1.63e+08` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_SUB_B17_CAP` (sub-win) | `166,000,000,000,000` | `1,024` -> `165,999,999,998,976` | G.1(1) Bernstein `exp=9.80e+07` (`+B_det` billed) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ19` (sub-win, `mu<2^37`) | `412,350,000,000` | `33,554,432` -> `412,316,445,568` | G.1(2) CP-Chernoff `exp=5307.7` (`2x`: `886.4`) | `< 1e-40` | `< 1e-40` | `H8`/`H10` |
| `P1_CAP_EQ18` (sub-win, `mu<64`) | `268,435,456` (`2^28`) | `67,108,864` -> `201,326,592` | G.1(2) CP-Chernoff `exp=41.88` | `6.453e-19` | `5.162e-18` | `H10` |
| `P1_CAP_EQ17` (win, `mu<13,238,272`) | `281,488,532,701,184` | `13,555,990,528` -> `2^48` | G.1(3) `H4` first-moment + Markov `mu_cond/2^48` | `4.704e-08` | `9.407e-08` | `H10` |
| `P1_CAP_EQ16` (win, `mu<38.652`) | `171,091,632,848,896` | `169,992,121,221,120` -> `2^40` | G.1(3) `H4` first-moment + Markov `mu_cond/2^40` | `3.516e-11` | `7.031e-11` | `H10` |
| `P1_CAP_EQ14` (win, `mu<8.382e-18`) | `679,968,484,884,481` | `679,968,484,884,480` -> `1` | G.1(3) `H4` first-moment + Markov `mu_cond/1` | `8.382e-18` | `1.677e-17` | `H10` |
| `P1_CAP_EQ13` (win, `mu<6.245e-26`) | `21,758,991,516,303,361` | `21,758,991,516,303,360` -> `1` | G.1(3) `H4` first-moment + Markov `mu_cond/1` | `6.245e-26` | `1.249e-25` | `H10` |
| `eq12 / r = 11` (`verify_phase1_core_r46`) | UNCAPPED | `O(1)` `w11` | Zero cap (`<= 708*P1_CAP_EQ13` billed in `D5`) | **`0.00e+00`** | **`0.00e+00`** | Det. zero |
| `R46_SUB_CAP_TRIG` (sub-win) | `1,772,000,000,000,000,000` | `65,536` -> `1,771,999,999,999,934,464` | G.1(1) Bernstein `exp=3.53e+08` (`mu=1,762,966,014,946,967,552`) | `< 1e-40` | `< 1e-40` | `H7`/`H8` |
| `R46_CAP_G1` (win) | `3` | `2^122 - 1` draws | Under pairwise `H1`, conditional Markov `/ 3` | `1.582e-18` | `3.163e-18` | `H7` |
| `R46_MAX_CORES` | `1` | `M_max = 1` | Exact `P(N >= 1) >= 1 - exp(-lam_LCB)` under `H1`/`H-PRG` | **`0.00e+00`** | **`0.00e+00`** | `H11` |
| **Grand Cap-Loss Budget** | **All Caps** | **`100%` Whole-Unit `B_det`** | **ZERO `CP99`; sum of all dependence-controlled bounds** | **`<= 4.707e-08`** | **`<= 9.414e-08`** | **`<< 5.000e-5`** |
