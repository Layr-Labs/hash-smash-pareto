# Self-Contained Two-Phase `R40-SUPER-7 + 25b-CG + 2q-SG` `B = 1` FSE-2016 Kreyvium + Fixed-FA `LazyDAG4` + BitSlice-Unified `eq13`/`eq12` + `q = 6` 64-Lane `k = 27` `A3a` + Pruned `4096+3072` Merge (`A3E_SEL = 0`, `M = 36,864`, `mem = 20`, `PEAK_RAM = 1,021,394 B <= 1,024,000 B`) Ordinary Collision Attack on 40-Round SHA-256

- **Target & Class:** `sha256-r40-prefix-v1` (`ordinary-collision`, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + FIPS `PAD3`, standard IV, Davies-Meyer feed-forward, `target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`).
- **Probability Space (Fresh Independent 256-Bit Input Coins & `H-PRG`):** Uniform over fresh independent 256-bit coins `coins = (coin0..coin7) in {0,1}^256` passed to pure-`u32` entry point `u32 r40_ch35_attack(u32 coin0..coin7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `768 g` latch in `top_level_dispatcher`, `nm -u` EMPTY). Under the declared PRF heuristic (`H-PRG` over the uniform 256-bit seed), Phase 1 derives each `65,536`-outer stream's independent `(128b K, 128b IV)` from keyed RFC 8439 ChaCha20-CTR (`c3 MSB = 0`, total calls `2^93.2501 << 2^127`), and each outer consumes **148 completely disjoint fresh FSE-2016 Kreyvium keystream bits (`B = 1`, own keyed Kreyvium stream output per outer — ZERO block-of-outers!)** mapped 1-to-1 onto all `148` free bits of `S_17`. Phase 2 keys each `65,536`-draw sub-window with a unique 128-bit counter `p2_c0..p2_c3` (`c3 MSB = 1`, total sub-windows `2^92.5387 << 2^127`) XORed with `g_coin0..g_coin3` (within-batch/per-window pairwise uniformity and cross-window counter-distinctness under `H-PRG`, corroborated at tested scale `n_p1=n_p2=4,096` by organizer-run `verify_ch35c_h1_balance.py` with `bal_eps_b=0.0809`, `bal_margin_rem_b=0.0933`, `bal_bound_ok=1`; total ChaCha20 calls `2^93.2501 << 2^127`, zero counter wrap).
- **Board Metric & Resource Summary (`D_40 = 60,998`, `N_40 = 69,058`):** **`time_log2 = 108.912895625743`**, `memory_log2_bytes = 20` (`PEAK_RAM = 1,021,394 B <= 1,024,000 B < 1,048,576 B`, **`27,182 B = 26.54 KiB` headroom**, `0 B` unitemized `.bss`) => **`board_score = 108.912895625743`** (`B_pre = P1_G_WIN*B_WIN_P1 + N_P1_SUP*B_SUP_P1 + PREPROC_GEN_G = 17,556,882,870,980,095,511,383,223,522,086,933,988`, `B_online = R40_G_MACRO*B_MACRO_P2 + N_P2_SUP*B_SUP_P2 = 19,713,520,543,880,119,456,056,338,926,671,234,567`, `B_total = B_pre + B_online + B_SORT_ONCE = 37,270,403,414,860,214,967,440,003,203,275,164,665`; paying the full `+1.500000 b` `H4` margin `rho_eff >= 0.406126` -> `H4 = 95.115978 b` + `+0.0823 b` fixed cushion = `+1.5823 b` total above EB99; ALL five 288-core `2q-SG` LCBs strictly `> 0.39`). In-sandbox replication check `verify_ch35_mem_and_stack.py` (enters no bound) recomputes all static `.bss` bank sizes and call-graph stack bounds.
- **Setup and Advice Accounting (Class-97 Zero-Hardcode Exhibited Charged Path/Witness Generation, Uniform Algorithm Design & Zero Runtime Advice):** Selection of the champion path and witness constants is executed constructively at startup inside the exhibited freestanding C99 generator `preprocess_select_path_and_witness()` + `bind_preproc_sel()` and explicitly charged within the `preprocessing_log2` resource bound (`2,958,385,640,912` gates, adding `0.000000000000 b` at 12 decimals alongside all Phase-1 runtime core generation counted in `preprocessing_log2 = 107.826901915814` and `B_total`; ZERO hardcoded target hex literals, enforced `u32` `for` loop bounds across all 21 `LOCAL_NOINLINE` preprocessing callees deriving `R40-SUPER-7`, `g_pre_*`, `CORE`, `2q-SG`, `25b-CG`, `k6`, `F_13`/`F_12`, and `w16/w15/w14/w4/w5`, gate-by-gate lowering in Section 4.4.1 #13). The generator uses uniform algorithm design (target-independent, derived solely from the public FIPS-180-4 SHA-256 specification), and **`nonuniform_advice_log2_bytes = 0`**: no target-specific material, no advice bytes, and zero archival panel data are retained at runtime or read by the exhibited C99 program (the archival 288-core panel is offline statistical validation evidence only, not an algorithm input).

---

## 1. Two-Phase Architecture (`P1_WIN = 2^40`, `0.1860 D_40/tr`; `M = 36,864`, `mem = 20`, `0.7295 D_40/dr`)

1. **Phase 1 (`phase1_collect_routeB_cores()`, `B_pre = P1_G_WIN*B_WIN_P1 + N_P1_SUP*B_SUP_P1 + PREPROC_GEN_G = 2^107.826902 D_40`):** Runs `P1_G_WIN = 1404030288781438735719` windows of `P1_WIN = 2^40` independent `B = 1` outers (`16 x 16` blocks of `2^32` outers = `32,768` ChaCha20 pairs x `2` Kreyvium streams x `65,536` outers). Each outer consumes 148 fresh disjoint FSE-2016 Kreyvium bits (`16 g/bit` = `2,368 g/outer`, `16,128 g` warm-up per 65,536-outer stream), evaluates runtime-derived closed-form `b=31` `CORE` 7-tier Fixed-FA `LazyDAG4` (`6,976 g` Core+T0 -> `15,082 g` full 32b) coupled to BitSlice-Unified `eq13_step_u` (`39 / 56 / 32 / 44 g`, ZERO per-outer cap -> `0.00e+00` per-outer truncation!) + `extract_f12_bitslice` + `close_f12_inner`, retaining up to `M_max = 36,864` pairwise-distinct 57-bit `(A38[31:0], A39[24:0])` cores (`g_c_A38`, `g_pay0..3`, `g_a39_hi8`, lossless `core112_t`, sorted once by `phase1_sort_cores_global_asc`).
   - **Per-Window Emission Probability (`F-CRYPTO-02`, Round-87 Non-Empty Window & Within-Batch Independence Citation):** Because every Phase-1 outer draws its own keyed PRF output (`B = 1` 148-bit FSE-2016 Kreyvium stream, zero block-of-outers; within-batch Phase-2 draws are 12-wise independent within each window and counter-distinct across windows under `H1-b0-uniform-cv1` `H-PRG`), under charged `H4 = 95.115978 b` each `2^40`-outer window emits a core with probability `p_win = 1 - (1 - 2^(-95.115978))^(2^40) = 2.561164e-17` and stops that window on admission (`I_w in {0,1}`, variance-to-mean `1 - p_win < 1`) while `phase1_collect_routeB_cores()` executes all `P1_G_WIN` windows retaining up to `36,864` distinct cores. Across `P1_G_WIN = 1404030288781438735719` disjoint windows (`H-PRG`/`H10`), `M = sum I_w ~ Binomial(P1_G_WIN, p_win)` has mean `lambda = P1_G_WIN * p_win = 35959.5177` (Le Cam coupling `d_TV <= lam^2/P1_G_WIN = 9.210e-13`, `P(Pois > 36,864) = 1.000e-06`).
2. **Phase 2 (`phase2_online_p2()`, `B_online = R40_G_MACRO*B_MACRO_P2 + N_P2_SUP*B_SUP_P2 = 2^108.085837 D_40`, `K_MACRO = 2^45`, `R40_G_MACRO = 191826191697709`):** Each `65,536`-draw sub-window (`4` batches of `16,384` draws, `12`-wise independent within-batch and counter-distinct across sub-windows under `H1-b0-uniform-cv1` `H-PRG`) evaluates 64-lane (`q = 6`, `q << 26`) `k = 27` `csa_k` compile-time constant-`w15` Fixed-FA `A3a` (`r=16` `U_e/U_a` + `S0/S1` CSE + `w37`/`w38` folded: **`1,900,001 g / 64 draws = 29687.52 g/draw`** worst-case across all `1,024` `w15_0`), sorts `16,384` 4 B tagged draws via Green-60 `SORT16` + fused `p=16` + `OE_BLK32` (`758,783` CEs, `CE_DRAW_27B = 186 g (27 XOR + 79 compare + 78 swap mux + 2 MSB AND/OR)`), merges `C = 9` literal-bank `4,096`-core chunks with `W_d = 3,072`-draw quantile windows (`oddeven_merge_4096_3072_asc`, `43,009` CEs/chunk, `CE_MRG_28B = 193 g (28 XOR + 82 compare + 81 swap mux + 2 MSB AND/OR)`, interior pad `>= 617.8` draws -> `12`-wise `H1` + core-Bernstein miss `<= 8.730e-06`), scans 64-pair OR-reduced `ADJ_A27 = 55 g (28 XOR + 27 AND)`, recovers draws (`20`-bit 3-slot `A3E_D20_3 = 1,114,070 g (16384*39 XOR/AND eq + 16384*8 AND/OR prio + 344022 OR index)`, 3-wise ovw `6.356e-07`) and literal-bank cores (`27`-bit 2-slot `A3E_C27_2 = 368,606 g (4096*53 XOR/AND eq + 4096*5 AND/OR prio + 49128 OR + 81910 AND/OR hi5)`, `A3E_SEL = 0`, 2-wise shd `4.653e-10`), filters 57 bits (`g_pay3`, `g_pay2[31]`, `g_a39_hi8`), and confirms full 64-bit `(cv1.w[0], cv1.w[1]) == (rc.A0, rc.B0)` + 64-step `k6` `2q-SG` Gray walk (`R_2q = 17.2774x`).

---

## 2. Exact `R40-SUPER-7` Differential Mechanism & Exhaustive `2^32` Fibers

`S_4^L == S_4^R -> S_17 in CORE_b31(2q-SG, 0x200c2000) + 25b-CG -> r=17 (P=1) -> r=18..24 -> r=25 (dW[25]=2^31, P=1) -> r=26..39 -> CV_2^L == CV_2^R -> PAD3`.
```text
S_17: AL=(aa1f6ec0 b77d36cb 526bdcc1 30bf25dc) AR=(aa1f6ec0 b77d36cb 707fde81 b0bf25dc)
      EL=(29775b9e 9435dee8 3aae2364 67f1158e) ER=(29775b9e 943dfce8 1aaa2164 e7f1178e) | r=16 dW=80000000 WL=9ed25b84
S_25: dA=(0 0 0 0) dE=(0 0 0 80000000) | r=25 dW=80000000 -> S_26..S_40: dS=0 -> S_40^L==S_40^R
```
Exact `2^32` cardinalities: `|F_4| = 8,192` (`19.00 b`), `|F_16_only| = 2^26` (`6.00 b`), `|1q-SG| = 202,752` (`14.370643 b`), `|k6| = 64`, `|F_25| = 2^29` (`3.00 b`); Phase-1 `|F_13| = 9,472` (`18.790547 b`), `|F_12| = 65,536` (`16.00 b`), `|F_11| = 2,500,480` (`10.746226 b`), `|F_10| = 138,496` (`14.920515 b`), sum `60.457288 b`. Seven `R40-SUPER-7` schedules:
- **#0** (`W25_L=0x54face4e`): `WL=0d8f1496 89b6c47f 22774f05 34e011a1 a1004f89 ba122cf6 463ad6c4 4f95310f a2ae75bf 8b6c2630 6cc2c8cb 1dbb434e f69f1c2d 4ede3148 ea045ba5 3f397eab`; `WR=0d8f1496 89b6c47f 22774f05 34e011a1 24041109 ba122cf6 6c9ec2cb fed8efb0 7045574e cb6daa6f 78c68263 1d9b734e f894ba59 cbda6fc8 f4065ba5 2e395eab`
- **#1** (`W25_L=0x2e92d511`): `WL=70d1549a 9e505b5a 6094f38a 2a11d090 a1004f89 46aa3bd5 14801628 e4cba0df 0381dab6 d744314d 053068dd 373e1618 06ab0da7 867d101c ea045ba5 3f397eab`; `WR=70d1549a 9e505b5a 6094f38a 2a11d090 24041109 46aa3bd5 89ab945c 70e7771a 18f21e45 1745b58c 11342275 371e4618 08a0abd3 03794e9c f4065ba5 2e395eab`
- **#2** (`W25_L=0x8cb6ff64`): `WL=776619f8 c6d85cce bcfbe1d2 2ff45d97 a1004f89 87412f73 504c8e91 56e2a76a 8ba5e64a ee6a6da2 edd0e88e 7e7db43d d6db5d2f 1cfc3119 ea045ba5 3f397eab`; `WR=776619f8 c6d85cce bcfbe1d2 2ff45d97 24041109 87412f73 58e8da9e 14d5b2f7 133526fa 2e6bf1e1 f9d4a226 7e5de43d d8d0fb5b 99f86f99 f4065ba5 2e395eab`
- **#3** (`W25_L=0x0de7298c`): `WL=789df9cc 5a698e64 d993ca0e e1ddb4d7 a1004f89 d4c429ad 84aa88b6 fb6d8f6f d9e7bce8 df36a41a e402588c 527640fa 064b1da5 be842163 ea045ba5 3f397eab`; `WR=789df9cc 5a698e64 d993ca0e e1ddb4d7 24041109 d4c429ad e9796d49 9f3046a6 a5769859 1f382859 f0061224 525670fa 0840bbd1 3b805fe3 f4065ba5 2e395eab`
- **#4** (`W25_L=0xceb0096e`): `WL=6e8210d5 ee43654a 32742af2 1828e5a1 a1004f89 86f39476 3fda4a39 8dff72aa 60703754 386d2f68 cce2498e 932056b7 564f5d24 8675300c ea045ba5 3f397eab`; `WR=6e8210d5 ee43654a 32742af2 1828e5a1 24041109 86f39476 8bfb3580 583e1569 1002d3f4 786eb3a7 d8e60326 930086b7 5844fb50 03716e8c f4065ba5 2e395eab`
- **#5** (`W25_L=0x931f6d64`): `WL=49a96986 f40da0cd 6eafd385 f8136db2 a1004f89 b6d77b44 1cc371fe 4c8c5e5c 25d33c6d c131564f 67f86c9f 0ad94d1f 276b4c2f 1c7eb00d ea045ba5 3f397eab`; `WR=49a96986 f40da0cd 6eafd385 f8136db2 24041109 b6d77b44 a8e20e47 c625f327 4d8335ee 0132da8e 73fc2637 0ab97d1f 2960ea5b 997aee8d f4065ba5 2e395eab`
- **#6** (`W25_L=0x641b1661`): `WL=cd08e3e5 8710559a 3661b458 1e4f6094 a1004f89 fe4642ed 11f7f209 9114e584 2ecb34d3 faa2226f 8c2a49d9 e5d44b69 b61f0ca4 c47db01c ea045ba5 3f397eab`; `WR=cd08e3e5 8710559a 3661b458 1e4f6094 24041109 fe4642ed b7784472 332e778b c47b7644 3aa3a6ae 982e0371 e5b47b69 b814aad0 4179ee9c f4065ba5 2e395eab`

---

## 3. Phase 1 (`Appendix D`): `B = 1` Kreyvium + `LazyDAG4` + BitSlice `eq13`/`eq12` AST Matrix (`0.1860 D_40/tr`)

Every loop bills `>= iterations + 1` terminating exit tests; every `ROTL32`/`ROTR32` `|` in ChaCha20 is billed in `p1_int32_or`:

| Site ID (Per-Window `2^40` Outers) | Mult / Win | `dc` / `wb` | Primitive Ops & Direct Bool | Gates / Win |
|---|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `67,112,000` / `536,890,720` | `int32_add:25,166,104, int32_equal:272, int32_ucompare:50,332,224, int64_add:2, int64_and:2, int64_equal:2, int64_ucompare:3` | `282,578,854,761` |
| `D0_p1_chacha20` | `8,388,608` | `17` / `21,952` | `int32_add:349, int32_and:6, int32_equal:4, int32_or:324, int32_select:12, int32_ucompare:15, int32_xor:320` | `1,205,711,405,056` |
| `D1a_krey_lazy0_eq0` | `1,099,511,627,776` | `4` / `16` | `Bool krey148:2368g + lazyT0:6976g + eq0:39g + idx/cap/stg:47g` | `10,434,365,347,594,240` |
| `D1_t1_b1` | `825,439,027,200` | `2` / `6` | `Bool T1:387g + lfsr4/hi28/cap/stg` | `357,855,332,925,440` |
| `D1_t2_b2` | `648,271,626,240` | `2` / `6` | `Bool T2:388g + lfsr4/hi28/cap/stg` | `281,047,359,029,248` |
| `D1_t3_b3` | `523,449,139,200` | `2` / `6` | `Bool T3:397g + lfsr4/hi28/cap/stg` | `232,690,590,679,040` |
| `D1_t4_b4` | `362,387,865,600` | `2` / `6` | `Bool T4:787g + lfsr4/hi28/stg` | `301,337,589,841,920` |
| `D1_t6_b6` | `181,193,932,800` | `2` / `6` | `Bool T6:1825g + lfsr4/hi26/cap` | `336,887,839,457,280` |
| `D1_t12_b12` | `11,072,962,560` | `2` / `6` | `Bool T12:4322g + lfsr4/hi22/cap` | `48,219,799,158,784` |
| `D1_eq13_nlo2` | `3,180,960,153,600` | `2` / `6` | `Bool eq13_pair:56g + lfsr4/hi30/cap` | `292,012,142,100,480` |
| `D1_eq13_nlo1` | `2,190,433,320,960` | `2` / `6` | `Bool eq13_var:44g + lfsr4/hi28/cap` | `167,641,163,497,472` |
| `D2_eq13_hi20` | `161,061,273,600` | `2` / `6` | `Bool eq13_hi20:44g + lfsr4/hi26/cap` | `12,283,606,466,560` |
| `D3a_f12_fwd_swar` | `4,000,000` | `46` / `1,024` | `int32_add:72, int32_and:1,366, int32_or:520, int32_select:416, int32_subtract:24, int32_ucompare:72, int32_xor:646, int64_and:200, int64_equal:64, int64_or:268, int64_select:200` | `897,736,000,000` |
| `D5a1_bw_eq11` | `1,500,000` | `66` / `1,024` | `int32_add:84, int32_and:1,657, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:42, int32_ucompare:74, int32_xor:798, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, mem_r256_ab5:1` | `434,475,000,000` |
| **P1 Win Total** | — | `dc=20,567,077,832,960` / `wb=66,288,117,468,512` | `Bool 12,204,618,209,561,344 + fr 7,994,787,215,523` | **`B_WIN_P1 = 12,475,156,059,225,804`** |

| Site ID (Per-Super-Window `2^40` Wins = `2^80` Outers) | Mult / Sup | `dc` / `wb` | Primitive Ops | Gates / Sup |
|---|---:|---:|---|---:|
| `D3b_f12_bs_sup` | `170,000,000,000,000,000` | `601,009` / `520,000` | `int32_add:485,776, int32_and:320,064, int32_equal:361,792, int32_or:350,000, int32_select:361,792, int32_ucompare:601,009, int32_xor:65,536, int64_add:1, int64_ucompare:1, mem_r256_ab5:32, mem_w256_ab5:32` + `Bool_eq12:2,957,532,160,000,000,000,000,000` | `43,062,848,070,000,000,000,000,000` |
| `D5a2_ext11_sup` | `40,000,000,000,000` | `4,194,368` / `8,389,632` | `int32_add:75,497,536, int32_and:171,970,240, int32_equal:58,720,768, int32_or:50,332,928, int32_select:25,167,168, int32_subtract:50,331,648, int32_ucompare:25,165,894, int32_xor:41,944,448, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:2, mem_r256_ab5:64, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `2,908,677,548,840,000,000,000,000` |
| `D5b_bw_eq10_sup` | `15,000,000,000,000` | `66` / `1,024` | `int32_add:80, int32_and:1,655, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:30, int32_ucompare:74, int32_xor:792, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:6, mem_r256_ab5:1` | `4,331,430,000,000,000,000` |
| `D6_ext10_sup` | `250,000,000,000` | `4,194,368` / `8,388,608` | `int32_add:75,498,304, int32_and:171,971,584, int32_equal:58,721,024, int32_or:50,332,928, int32_select:25,167,616, int32_subtract:50,333,440, int32_ucompare:25,166,154, int32_xor:41,945,856, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:4, mem_r256_ab5:128, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `18,179,758,451,750,000,000,000` |
| `D7_s3_swar_sup` | `100,000,000,000,000` | `355,631,116` / `14,081,327,104` | `int32_add:715,980,808, int32_and:1,289,912,388, int32_equal:219,496,704, int32_or:398,098,432, int32_select:455,606,528, int32_subtract:550,830,080, int32_ucompare:396,787,724, int32_xor:522,158,080, int64_add:41,943,041, int64_and:41,943,040, int64_or:43,778,048, int64_ucompare:4, mem_r256_ab4:32, mem_w256_ab4:32` | `43,494,716,908,600,000,000,000,000` |
| `D7b_cheq2_sup` | `10,000,000,000,000` | `64` / `1,024` | `int32_add:1,324, int32_and:2,451, int32_equal:292, int32_or:516, int32_select:1,543, int32_subtract:786, int32_ucompare:40, int32_xor:526, int64_add:1, int64_ucompare:3, mem_r256_ab4:1` | `6,240,970,000,000,000,000` |
| `D8_r5_admit_sup` | `4,000,000,000,000` | `830,844,064` / `1,661,542,400` | `int32_add:2,211,231,072, int32_and:4,636,576,384, int32_equal:656,891,735, int32_or:1,246,201,964, int32_select:1,039,610,067, int32_subtract:1,313,266,244, int32_ucompare:830,858,120, int32_xor:964,991,128, int64_add:1, int64_and:2, int64_ucompare:2, mem_r256_ab11:1,153, mem_r256_ab13:13,829, mem_r32_ab5:207,692,544, mem_r64_ab5:32, mem_r8_ab5:207,692,544, mem_w256_ab11:1, mem_w256_ab13:5, mem_w32_ab5:32, mem_w64_ab5:32, mem_w8_ab5:415,385,089` | `8,882,593,700,220,000,000,000,000` |
| **P1 Sup Total (`2^42` win)** | `N_P1_SUP=319,239,528` | `dc=141,226,842,798,000,000,000,000` / `wb=1,503,516,588,032,000,000,000,000` | `Bool 2,957,532,160,000,000,000,000,000 + fr 31,272,015,357,922,500,000,000,000` | **`B_SUP_P1 = 129,639,041,916,434,250,000,000,000`** |

- **One-Time Global Sort (`phase1_sort_cores_global_asc`, count = 1, `R40_SORT_PAD = 65,536`, `3,997,695` `ce_core_asc` [`2,207,746` active]):** `int32_add:8,830,984, int32_and:163,668,140, int32_equal:240,316,635, int32_or:17,809,424, int32_select:425,767,334, int32_subtract:2,207,746, int32_ucompare:9,396,364, mem_r256_ab11:8,867,849, mem_r256_ab13:44,339,245, mem_w256_ab11:4,452,356, mem_w256_ab13:22,261,780` + one-time dispatcher/sort direct gates (`379,474,955,321` g, Section 4.4.1 #12) => **`B_SORT_ONCE = 440,754,516,996,110` g**.

Phase-1 Universal Call-Frame Mux (`Table 3.2C`, `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls | g/Call | Total | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `krey32_init_val` | `4` | `256` | `576` | `16,777,216` | `9,228` | `154,820,149,248` | phase1_run_window (2) + reconstruct_core_from_pay (2) |
| `chacha20_ctr_block` | `2` | `128` | `512` | `8,388,608` | `3,462` | `29,041,360,896` | phase1_run_window + reconstruct_core_from_pay |
| `lazy_eval_full32_to_ctx` | `2` | `0` | `0` | `181,193,932,800` | `6` | `1,087,163,596,800` | phase1_run_window (have_t6) + reconstruct_core_from_pay |
| `eq13_hi20_dfs` | `2` | `0` | `32` | `11,072,962,560` | `198` | `2,192,446,586,880` | phase1_run_window + reconstruct_core_from_pay |
| `eq13_hi20_suffix` | `1` | `0` | `32` | `40,265,318,400` | `99` | `3,986,266,521,600` | eq13_hi20_dfs (2 sites) |
| `on_f13_root` | `1` | `128` | `32` | `4,000,000` | `99` | `396,000,000` | eq13_hi20_suffix |
| `extract_f12_bitslice` | `1` | `448` | `32` | `4,000,000` | `99` | `396,000,000` | on_f13_root |
| `bw_ext_fwd1` | `2` | `96` | `64` | `128,000,000` | `678` | `86,784,000,000` | extract_f12_bitslice + extract_lsbeq_fiber |
| `close_f12_inner` | `1` | `96` | `32` | `1,500,000` | `99` | `148,500,000` | on_f13_root |
| `bitwave_lsb_exists_full` | `2` | `416` | `32` | `1,500,000` | `1,446` | `2,169,000,000` | close_f12_inner (eq11, eq10) |
| `sel8_u32` | `15` | `288` | `32` | `1,500,000` | `13,581` | `20,371,500,000` | rd_r11_10 in on_f13_root + close_f12_inner |
| `cold_S0` | `25` | `32` | `32` | `14,000,000` | `4,779` | `66,906,000,000` | on_f13_root + close_f12_inner |
| `cold_S1` | `35` | `32` | `32` | `14,000,000` | `6,729` | `94,206,000,000` | on_f13_root + close_f12_inner |
| `cold_MAJ` | `23` | `96` | `32` | `14,000,000` | `8,613` | `120,582,000,000` | on_f13_root + close_f12_inner |
| `cold_CH` | `29` | `96` | `32` | `14,000,000` | `10,935` | `153,090,000,000` | on_f13_root + close_f12_inner |
| `phase1_run_window` | `1` | `128` | `32` | `1` | `99` | `99` | phase1_collect_routeB_cores |
| `eq12_run_chunk` (sup) | `5` | `128` | `32` | `15,365,280,000,000,000,000,000`/sup | `2,031` | `31,206,883,680,000,000,000,000,000`/sup | extract_f12_bitslice (5 stages) |
| `bw_ext_fwd1` (sup) | `2` | `96` | `64` | `1,288,000,000,000,000`/sup | `678` | `873,264,000,000,000,000`/sup | extract_lsbeq_fiber (eq11, eq10) |
| `bw_ext_rev1` (sup) | `1` | `96` | `64` | `1,288,000,000,000,000`/sup | `195` | `251,160,000,000,000,000`/sup | extract_lsbeq_fiber (eq11, eq10) |
| `extract_lsbeq_fiber` (sup) | `2` | `576` | `32` | `40,250,000,000,000`/sup | `1,926` | `77,521,500,000,000,000`/sup | close_f12_inner (eq11, eq10) |
| `bitwave_lsb_exists_full` (sup) | `2` | `416` | `32` | `15,000,000,000,000`/sup | `1,446` | `21,690,000,000,000,000`/sup | close_f12_inner (eq10) |
| `s3_step_fwd` (sup) | `1` | `64` | `32` | `288,358,400,000,000,000,000`/sup | `99` | `28,547,481,600,000,000,000,000`/sup | scan_ch_s0_all |
| `s3_step_bwd` (sup) | `1` | `64` | `32` | `288,358,400,000,000,000,000`/sup | `99` | `28,547,481,600,000,000,000,000`/sup | scan_ch_s0_all |
| `scan_ch_s0_all` (sup) | `3` | `320` | `32` | `100,000,000,000,000`/sup | `2,217` | `221,700,000,000,000,000`/sup | close_f12_inner (w9, w8, w7) |
| `f6_step_fwd` (sup) | `2` | `64` | `32` | `448,000,000,000,000`/sup | `390` | `174,720,000,000,000,000`/sup | cheq2_exists + solve_cheq2_f6 |
| `cheq2_exists` (sup) | `1` | `192` | `32` | `10,000,000,000,000`/sup | `99` | `990,000,000,000,000`/sup | close_f12_inner |
| `solve_cheq2_f6` (sup) | `1` | `224` | `96` | `4,000,000,000,000`/sup | `291` | `1,164,000,000,000,000`/sup | close_f12_inner |
| `verify_phase1_core` (sup) | `1` | `0` | `96` | `4,000,000,000,000`/sup | `291` | `1,164,000,000,000,000`/sup | close_f12_inner |
| `sha256_k40_at` (sup) | `7` | `32` | `32` | `80,000,000,000,000`/sup | `1,269` | `101,520,000,000,000,000`/sup | verify_phase1_core |
| `sha256_round_val` (sup) | `9` | `320` | `256` | `120,000,000,000,000`/sup | `14,619` | `1,754,280,000,000,000,000`/sup | verify_phase1_core |
| `dedup_check_blk8_57` (sup) | `1` | `160` | `32` | `18,432,000,000,000,000`/sup | `99` | `1,824,768,000,000,000,000`/sup | close_f12_inner (57b dedup) |
| `wr_core_slot` (sup) | `4` | `224` | `0` | `4,000,000,000,000`/sup | `2,028` | `8,112,000,000,000,000`/sup | close_f12_inner |
| `cold_S0` (sup) | `25` | `32` | `32` | `524,000,000,000,000`/sup | `4,779` | `2,504,196,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_S1` (sup) | `35` | `32` | `32` | `764,000,000,000,000`/sup | `6,729` | `5,140,956,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_MAJ` (sup) | `23` | `96` | `32` | `494,000,000,000,000`/sup | `8,613` | `4,254,822,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_CH` (sup) | `29` | `96` | `32` | `702,000,000,000,000`/sup | `10,935` | `7,676,370,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_ds0` (sup) | `10` | `64` | `32` | `320,000,000,000,000`/sup | `2,718` | `869,760,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `sel8_u32` (sup) | `15` | `288` | `32` | `589,865,000,000,000,000`/sup | `13,581` | `8,010,956,565,000,000,000,000`/sup | close_f12_inner + dedup |

---

## 4. Phase 2 (`Appendix A`): `q = 6` 64-Lane `k = 27` `A3a`, Pruned `4096+3072` Merge & Literal-Bank `A3E_SEL = 0` AST Matrix (`K_MACRO = 2^45`, `mem = 20`)

Strictly excluding `compress40_reg` from all `p2_*` / `p2_sup_*` categories and direct components (`compress40_reg` is charged strictly once in `target_compressions` at `N_40 = 69,058 g` per Class 78):

| Site ID (Per-Macro `K_MACRO = 2^45` Sub-Windows) | Mult / Macro | `dc` / `wb` | Primitive Ops & Direct Bool | Gates / Macro |
|---|---:|---:|---|---:|
| `A1_macro_ctrl` | `1` | `70,368,744,177,674` / `2,251,799,813,685,504` | `int64_add:35,184,372,088,834, int64_and:2, int64_equal:3, int64_ucompare:35,184,372,088,836` | `26,916,044,647,959,427` |
| `A2_s15_hoist_sw` | `35,184,372,088,832` | `96` / `18,000` | `int32_add:320, int32_and:90, int32_equal:48, int32_or:210, int32_select:64, int32_subtract:16, int32_ucompare:120, int32_xor:240, int64_and:3` | `5,195,746,595,101,999,104` |
| `A3a_draw_q6_k27` | `36,028,797,018,963,968` | `0` / `0` | `Bool Fixed-FA 64-lane q=6 k=27 csa_k: 1,900,001/64 dr` | `68,454,750,364,828,558,163,968` |
| `A3a_loop_ctrl` | `36,028,797,018,963,968` | `51` / `256` |  | `33,182,522,054,465,814,528` |
| `A3b_oddeven_ce` | `161,266,021,356,789,563,392` | `0` / `0` | `Bool CE_DRAW27:186g + CE_MRG28:193g` | `30,376,817,626,473,339,813,888` |
| `A3c_oddeven_ctrl` | `35,184,372,088,832` | `291,300` / `4,369,500` | `int32_subtract:900` + `Bool OE15:291,300*127g` | `1,798,487,882,129,945,395,200` |
| `A3d_adj_scan` | `35,184,372,088,832` | `6,336` / `0` | `int64_ucompare:72` + `Bool ADJ_A27:55g + 64-way OR` | `509,456,759,997,358,669,824` |
| `A3e_a27_g1_chk` | `634,000,000,000,000` | `1,693` / `25,243` | `int32_add:12, int32_and:18, int32_equal:18, int32_or:12, int32_subtract:6, int32_ucompare:24, int64_add:1, int64_ucompare:7` + `Bool A3E_D20_3+C27_2:1,482,676g + OE15:1,621*127g + hit64*55g` | `1,130,309,148,000,000,000,000` |
| `A3e_a32_rd_pay3` | `19,820,000,000,000` | `3` / `96` | `int32_add:2, int32_and:7, int32_equal:1, int32_or:1, int32_select:7, int32_ucompare:1, int64_add:1, int64_ucompare:1, mem_r256_ab13:1` | `124,726,784,320,000,000,000` |
| `A3e_a48_rd_hi8` | `320,000,000` | `3` / `96` | `int32_add:1, int32_and:12, int32_equal:5, int32_select:17, int32_ucompare:1, mem_r256_ab11:1, mem_r256_ab13:1` | `2,517,021,120,000,000` |
| `A4_macro_recon_b` | `1,200,000` | `69,633` / `2,118,496` | `int32_add:310,970, int32_and:1,857,504, int32_equal:1,500, int32_or:797,792, int32_select:828, int32_subtract:400, int32_ucompare:65,908, int32_xor:13,147,008, int64_and:2, int64_or:1, mem_r256_ab13:4` | `712,517,432,400,000` |
| **P2 Macro Total (excl. TC)** | — | `dc=13,386,474,031,983,069,066` / `wb=179,603,023,669,334,061,312` | `Bool 101,714,132,354,096,170,688,512 + out 7,488,000,000 + fr 34,959,998,410,060,996,224 + TC 1,902,000,153,600,000*69,058` | **`B_MACRO_P2 = 102,599,265,305,006,828,012,163`** |

| Site ID (Per-Super-Macro `2^34` Macros, Whole-SW `B_det_sw` Reserved) | Mult / Sup | `dc` / `wb` | Primitive Ops (excl. `compress40_reg`) | Gates / Sup |
|---|---:|---:|---|---:|
| `A4s_eq12_p2_sup` | `400,000,000,000,000,000` | `601,009` / `520,000` | `int32_add:485,776, int32_and:320,064, int32_equal:361,792, int32_or:350,000, int32_select:361,792, int32_ucompare:601,009, int32_xor:65,536, int64_add:1, int64_ucompare:1, mem_r256_ab5:32, mem_w256_ab5:32` | `94,365,449,200,000,000,000,000,000` |
| `A4s_f12_p2_sup` | `3,500,000,000,000,000,000` | `66` / `1,024` | `int32_add:84, int32_and:1,657, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:42, int32_ucompare:74, int32_xor:798, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:2, mem_r256_ab5:1` | `1,016,645,000,000,000,000,000,000` |
| `A4s_ext11_p2_sup` | `3,500,000,000,000,000,000` | `4,194,368` / `8,389,632` | `int32_add:75,497,536, int32_and:171,970,240, int32_equal:58,720,768, int32_or:50,332,928, int32_select:25,167,168, int32_subtract:50,331,648, int32_ucompare:25,165,894, int32_xor:41,944,448, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:2, mem_r256_ab5:64, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `254,509,285,523,500,000,000,000,000,000` |
| `A4s_bw10_p2_sup` | `12,000,000,000,000,000,000` | `66` / `1,024` | `int32_add:80, int32_and:1,655, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:30, int32_ucompare:74, int32_xor:792, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:6, mem_r256_ab5:1` | `3,465,144,000,000,000,000,000,000` |
| `A4s_eq10_p2_sup` | `3,500,000,000,000,000,000` | `4,194,368` / `8,388,608` | `int32_add:75,498,304, int32_and:171,971,584, int32_equal:58,721,024, int32_or:50,332,928, int32_select:25,167,616, int32_subtract:50,333,440, int32_ucompare:25,166,154, int32_xor:41,945,856, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:4, mem_r256_ab5:128, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `254,516,618,324,500,000,000,000,000,000` |
| `A4s_s3_p2_sup` | `11,000,000,000,000,000,000` | `355,631,116` / `14,081,327,104` | `int32_add:715,980,808, int32_and:1,289,912,388, int32_equal:219,496,704, int32_or:398,098,432, int32_select:455,606,528, int32_subtract:550,830,080, int32_ucompare:396,787,724, int32_xor:522,158,080, int64_add:41,943,041, int64_and:41,943,040, int64_or:43,778,048, int64_ucompare:4, mem_r256_ab4:32, mem_w256_ab4:32` | `4,784,418,859,946,000,000,000,000,000,000` |
| `A4s_cheq2_p2_sup` | `8,000,000,000,000,000,000` | `64` / `1,024` | `int32_add:1,324, int32_and:2,451, int32_equal:292, int32_or:516, int32_select:1,543, int32_subtract:786, int32_ucompare:40, int32_xor:526, int64_add:1, int64_ucompare:3, mem_r256_ab4:1` | `4,992,776,000,000,000,000,000,000` |
| `A4s_r5_p2_sup` | `2,500,000,000,000,000,000` | `830,770,336` / `1,661,542,400` | `int32_add:2,211,231,072, int32_and:4,636,576,384, int32_equal:656,891,735, int32_or:1,246,201,964, int32_select:1,039,610,067, int32_subtract:1,313,266,244, int32_ucompare:830,858,120, int32_xor:964,991,128, int64_add:1, int64_and:2, int64_ucompare:2, mem_r256_ab11:1,153, mem_r256_ab13:13,829, mem_r32_ab5:207,692,544, mem_r64_ab5:32, mem_r8_ab5:207,692,544, mem_w256_ab11:1, mem_w256_ab13:5, mem_w32_ab5:32, mem_w64_ab5:32, mem_w8_ab5:415,385,089` | `5,551,620,509,677,500,000,000,000,000,000` |
| **P2 Sup Total (`2^36` mac)** | `N_P2_SUP=2,976` | `dc=6,018,470,630,600,000,000,000,000,000` / `wb=159,107,410,048,000,000,000,000,000,000` | `fr 6,379,756,734,600,000,000,000,000,000` | **`B_SUP_P2 = 10,851,548,870,220,300,000,000,000,000,000`** |

Phase-2 Universal Call-Frame Mux (`Table 4.2C`, strictly excluding `compress40_reg`, charged once as `target_compressions`):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls | g/Call | Total | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `run_subwindow_p2` | `1` | `192` | `32` | `35,184,372,088,832` | `99` | `3,483,252,836,794,368` | phase2_online_p2 |
| `run_batch_p2` | `1` | `992` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_subwindow_p2 |
| `oddeven_sort_16384_draws_asc` | `1` | `0` | `0` | `140,737,488,355,328` | `3` | `422,212,465,065,984` | run_batch_p2 |
| `run_chunk_ch0` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch1` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch2` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch3` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch4` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch5` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch6` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch7` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `run_chunk_ch8` | `1` | `544` | `32` | `140,737,488,355,328` | `99` | `13,933,011,347,177,472` | run_batch_p2 |
| `copy_draw_3072` | `9` | `32` | `0` | `1,266,637,395,197,952` | `795` | `1,006,976,729,182,371,840` | run_chunk_ch0..8 |
| `oddeven_merge_4096_3072_asc` | `9` | `0` | `0` | `1,266,637,395,197,952` | `27` | `34,199,209,670,344,704` | run_chunk_ch0..8 |
| `find_next_a27_hit` | `9` | `32` | `32` | `1,900,637,395,197,952` | `1,659` | `3,153,157,438,633,402,368` | run_chunk_ch0..8 |
| `a27_find_draws` | `9` | `32` | `192` | `634,000,000,000,000` | `5,979` | `3,790,686,000,000,000,000` | run_chunk_ch0..8 |
| `a27_find_cores_ch0` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch0 |
| `a27_find_cores_ch1` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch1 |
| `a27_find_cores_ch2` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch2 |
| `a27_find_cores_ch3` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch3 |
| `a27_find_cores_ch4` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch4 |
| `a27_find_cores_ch5` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch5 |
| `a27_find_cores_ch6` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch6 |
| `a27_find_cores_ch7` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch7 |
| `a27_find_cores_ch8` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch8 |
| `a27_verify_pair` | `9` | `928` | `32` | `634,000,000,000,000` | `23,163` | `14,685,342,000,000,000,000` | run_chunk_ch0..8 |
| `a27_check_draw_vs_2cores` | `1` | `768` | `32` | `1,902,000,000,000,000` | `99` | `188,298,000,000,000,000` | a27_verify_pair (3 draw slots) |
| `sel8_u32` | `15` | `288` | `32` | `19,820,644,800,000` | `13,581` | `269,184,177,028,800,000` | rd_c_pay3/pay2/hi8/core_pay |
| `rd_core_pay` | `4` | `32` | `128` | `1,200,000` | `1,836` | `2,203,200,000` | reconstruct_and_confirm_core |
| `reconstruct_and_confirm_core` | `1` | `800` | `32` | `1,200,000` | `99` | `118,800,000` | a27_check_draw_vs_2cores |
| `reconstruct_core_from_pay` | `1` | `192` | `32` | `1,200,000` | `99` | `118,800,000` | reconstruct_and_confirm_core |
| `chacha20_ctr_block` | `2` | `128` | `512` | `1,200,000` | `3,462` | `4,154,400,000` | reconstruct_core_from_pay |
| `krey32_init_val` | `4` | `256` | `576` | `1,200,000` | `9,228` | `11,073,600,000` | reconstruct_core_from_pay |
| `lazy_eval_full32_to_ctx` | `2` | `0` | `0` | `1,200,000` | `6` | `7,200,000` | reconstruct_core_from_pay |
| `sha256_k40_at` | `7` | `32` | `32` | `527,765,599,332,480` | `1,269` | `669,734,545,552,917,120` | run_subwindow_p2 + reconstruct_and_confirm_core |
| `sha256_round_val` | `9` | `320` | `256` | `527,765,612,532,480` | `14,619` | `7,715,405,489,612,325,120` | run_subwindow_p2 + reconstruct_and_confirm_core |
| `cold_S0` | `25` | `32` | `32` | `168,000,000` | `4,779` | `802,872,000,000` | reconstruct_and_confirm_core |
| `cold_S1` | `35` | `32` | `32` | `168,000,000` | `6,729` | `1,130,472,000,000` | reconstruct_and_confirm_core |
| `cold_MAJ` | `23` | `96` | `32` | `168,000,000` | `8,613` | `1,446,984,000,000` | reconstruct_and_confirm_core |
| `cold_CH` | `29` | `96` | `32` | `168,000,000` | `10,935` | `1,837,080,000,000` | reconstruct_and_confirm_core |
| `cold_ds0` | `10` | `64` | `32` | `2,400,000` | `2,718` | `6,523,200,000` | reconstruct_and_confirm_core |
| `eq12_run_chunk` (sup) | `5` | `128` | `32` | `36,153,600,000,000,000,000,000`/sup | `2,031` | `73,427,961,600,000,000,000,000,000`/sup | extract_f12_bitslice (mode=1) |
| `close_f12_inner` (sup) | `1` | `96` | `32` | `3,500,000,000,000,000,000`/sup | `99` | `346,500,000,000,000,000,000`/sup | on_f13_root (mode=1) |
| `bitwave_lsb_exists_full` (sup) | `2` | `416` | `32` | `15,500,000,000,000,000,000`/sup | `1,446` | `22,413,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `bw_ext_fwd1` (sup) | `2` | `96` | `64` | `224,000,000,000,000,000,000`/sup | `678` | `151,872,000,000,000,000,000,000`/sup | extract_lsbeq_fiber (mode=1) |
| `bw_ext_rev1` (sup) | `1` | `96` | `64` | `224,000,000,000,000,000,000`/sup | `195` | `43,680,000,000,000,000,000,000`/sup | extract_lsbeq_fiber (mode=1) |
| `extract_lsbeq_fiber` (sup) | `2` | `576` | `32` | `7,000,000,000,000,000,000`/sup | `1,926` | `13,482,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `s3_step_fwd` (sup) | `1` | `64` | `32` | `31,719,424,000,000,000,000,000,000`/sup | `99` | `3,140,222,976,000,000,000,000,000,000`/sup | scan_ch_s0_all (mode=1) |
| `s3_step_bwd` (sup) | `1` | `64` | `32` | `31,719,424,000,000,000,000,000,000`/sup | `99` | `3,140,222,976,000,000,000,000,000,000`/sup | scan_ch_s0_all (mode=1) |
| `scan_ch_s0_all` (sup) | `3` | `320` | `32` | `11,000,000,000,000,000,000`/sup | `2,217` | `24,387,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `f6_step_fwd` (sup) | `2` | `64` | `32` | `336,000,000,000,000,000,000`/sup | `390` | `131,040,000,000,000,000,000,000`/sup | cheq2/solve (mode=1) |
| `cheq2_exists` (sup) | `1` | `192` | `32` | `8,000,000,000,000,000,000`/sup | `99` | `792,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `solve_cheq2_f6` (sup) | `1` | `224` | `96` | `2,500,000,000,000,000,000`/sup | `291` | `727,500,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `verify_phase1_core` (sup) | `1` | `0` | `96` | `2,500,000,000,000,000,000`/sup | `291` | `727,500,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `sha256_k40_at` (sup) | `7` | `32` | `32` | `50,000,000,000,000,000,000`/sup | `1,269` | `63,450,000,000,000,000,000,000`/sup | verify_phase1_core (mode=1) |
| `sha256_round_val` (sup) | `9` | `320` | `256` | `75,000,000,000,000,000,000`/sup | `14,619` | `1,096,425,000,000,000,000,000,000`/sup | verify_phase1_core (mode=1) |
| `cold_S0` (sup) | `25` | `32` | `32` | `574,000,000,000,000,000,000`/sup | `4,779` | `2,743,146,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_S1` (sup) | `35` | `32` | `32` | `1,049,000,000,000,000,000,000`/sup | `6,729` | `7,058,721,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_MAJ` (sup) | `23` | `96` | `32` | `550,000,000,000,000,000,000`/sup | `8,613` | `4,737,150,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_CH` (sup) | `29` | `96` | `32` | `577,000,000,000,000,000,000`/sup | `10,935` | `6,309,495,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_ds0` (sup) | `10` | `64` | `32` | `45,500,000,000,000,000,000`/sup | `2,718` | `123,669,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `sel8_u32` (sup) | `15` | `288` | `32` | `247,500,000,000,000,000,000`/sup | `13,581` | `3,361,297,500,000,000,000,000,000`/sup | recon sel8 |

- **Complete Called-Function Coverage (0 unnamed):** All `87` `LOCAL_NOINLINE` callees are named verbatim in `#13` (`21` `pp_*`/setup), `#12` (`3` top-level/sort), `Table 3.2C`, `Table 4.2C`, and `target_compressions` (`compress40_reg`). All `44` `ALWAYS_INLINE` helpers (`ror1`, `rol1`, `S0`, `S1`, `s0`, `s1`, `CH`, `MAJ`, `ds0_add`, `ds1_add`, `bit_u64_const`, `bit_u16_const`, `upd8_u32`, `rd_r11_10`, `wr_r11_10`, `rd_s3`, `wr_s3`, `rd_c_A38`, `rd_c_pay2`, `rd_c_pay3`, `rd_c_a39_hi8`, `pack_core112`, `bitrev32_c`, `krey32_step`, `krey32_step20`, `unpack_outer_148b`, `sha256_round`, `pp_s0_T`, `pp_s1_T`, `pp_parity32`, `pp_try_k6`, `store_out_m0_u32`, `store_out_m1_u32`, `bw_lsb_step_u`, `bw_lsb_rev_step_u`, `pack_bw_flags`, `bit_u32_const`, `eq13_step_u`, `bw_step1`, `bw_stream_init`, `s3_nib_fwd`, `s3_nib_bwd`, `pack_f6_flags`, `f6_step_bwd`) inline at `0 g` frame mux.

Every ledger category count is derived verbatim as an exact sum of site `mult * per-site ops` from Tables 3.1/3.2/4.1/4.2 directly on its cited `[LEDGER-CITE:...]` anchor line in Section 7.

### 4.3 Complete `.bss` Byte-for-Byte Audit (`0 B` Unitemized, All Variable-Indexed `g_*` Covered) & Addressed-Memory Proofs
Every `LOCAL_NOINLINE` callee passes value parameters only (`0` pointer-parameter stores, `0` runtime-indexed local arrays). Packed 8-lane `blk8_u32_t` banks charge explicit lane-select & mask-merge caps outside the 256-bit word-RAM primitive: **`sel8_u32` = `3` `int32_and` (`3 * 32 = 96 g`) + `7` `int32_select` (`7 * 96 = 672 g`) = `768 g/read`**, and **`upd8_u32` = `8` `int32_equal` (`8 * 63 = 504 g`) + `8` `int32_select` (`8 * 96 = 768 g`) = `1,272 g/write`** (`RD_C32`, `WR_CORE`, `RD_R11_10`, `WR_R11_10`, `RD_S3`, `WR_S3`). All five `ab=5` scratch banks (`g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `g_f6_vnext`, `g_f6_stk_su`) use native-width addressed-memory primitives (`ab=5, w=64/32/8`, one element per aligned word/slot, zero sub-word packing). Every `.bss` byte (`913,348 B`) is itemized below and verified in-sandbox by `verify_ch35_mem_and_stack.py`:

| Static `.bss` Bank / Symbol | Declaration & Alignment | Bytes | Access Mode | `ab` / `w` |
|---|---|---:|---|---|
| `g_c_A38`, `g_pay0`, `g_pay1`, `g_pay2`, `g_pay3` | `blk8_u32_t[4608]` x5 (32B) | `737,280` | Unified RMW `ab=13,w=256` (`8` elements per aligned 256-bit word, `sel8=768g`/`upd8=1,272g`); literal-bank `A3E_SEL=0` in P2 | `ab=13, w=256` |
| `g_a39_hi8` | `blk8_u32_t[1152]` (32B) | `36,864` | Unified RMW `ab=11,w=256` (`32` 8-bit lanes per aligned 256-bit word, `sel8=768g`/`upd8=1,272g` + 4-way mask-merge, 57b filter + 64b confirm) | `ab=11, w=256` |
| `g_draw_orig_lo`, `g_draw_orig_hi`, `g_draw_k`, `g_mrg_k` | `u32[8192+2048+16384+7168]` (32B) | `135,168` | Fixed-wire 4 B/rec `A27` sort (`p2_bool_a3a_q6_k27` & `p2_bool_ce_w_4b` write-enable / swap mux `0 g` decode), pruned `4096+3072` merge & 20b 3-slot draw recovery | fixed wire |
| `g_s3_union`, `g_r11_r10_union` | `blk8_u32_t[16]` + `[32]` (32B) | `1,536` | RMW `ab=4,w=256` (`s3:[0..95]`) & `ab=5,w=256` (`r11/r10/r12`, `8` elements per aligned 256-bit word, `sel8=768g`/`upd8=1,272g`) | `ab=4/5, w=256` |
| `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su` | `u64[32]` x2 + `u8[32]` (32B aligned) | `544` | Direct native `ab=5,w=64` & `ab=5,w=8` (`one element per aligned word` / 8-bit slot, zero sub-word packing) | `ab=5, w=64/8` |
| `g_f6_vnext`, `g_f6_stk_su` | `u32[32]` + `u8[32]` (32B aligned) | `160` | Direct native `ab=5,w=32` & `ab=5,w=8` (`one element per aligned word` / 8-bit slot, zero sub-word packing) | `ab=5, w=32/8` |
| `g_r40_out_m0`, `g_r40_out_m1` | `u8[128]` x2 | `256` | Fixed-destination output buffers (`32` aligned 32-bit big-endian words = `4` elements per aligned 32-bit word via `store_out_m0_u32`/`store_out_m1_u32`; write-enable `3,072 + 3,072 + 96 = 6,240 g/call` billed in `p2_out_w_stores_direct` #14) | fixed dest |
| `g_coin0..g_coin7` + structs (`g_surv_f12`, `g_eq13_ctx`, `g_eq12_w`, `g_recon_tmp`, `g_pre_sel`, `g_pp_gf`) + scalars (`g_pre_*`, caps) + align pad | `32 + 972 + 364 + 172` | `1540` | Direct scalar globals + ELF 32B alignment padding (`172 B`) | scalar/pad |
| **Exact `.bss` Total (`0 B` unitemized)** | **Matches `size -A .bss` & `nm -S`** | **`913,348`** | `911,808 + 32 + 972 + 364 + 172 = 913,348 B` | **exact** |

[LEDGER-CITE:MEM_P1_mem_r256_ab11] p1_sup_mem_r256_ab11 (w=256,ab=11,g_a39_hi8[1152],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 4,612,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab13] p1_sup_mem_r256_ab13 (w=256,ab=13,g_c_A38/g_pay0..3[4608],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 55,316,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab4] p1_sup_mem_r256_ab4 (w=256,ab=4,g_s3_union[16],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 3,210,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab5] p1_sup_mem_r256_ab5 (w=256,ab=5,g_r11_r10_union[32],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 5,442,607,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_sup_mem_r32_ab5 (w=32,ab=5,g_f6_vnext[32],one element per aligned word): 830,770,176,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r64_ab5] p1_sup_mem_r64_ab5 (w=64,ab=5,g_ext_reach/g_ext_valid[32],one element per aligned word): 168,823,440,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_sup_mem_r8_ab5 (w=8,ab=5,g_ext_stk_su/g_f6_stk_su[32],one element per aligned 8b slot): 999,590,912,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab11] p1_sup_mem_w256_ab11 (w=256,ab=11,g_a39_hi8[1152],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 4,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab13] p1_sup_mem_w256_ab13 (w=256,ab=13,g_c_A38/g_pay0..3[4608],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 20,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab4] p1_sup_mem_w256_ab4 (w=256,ab=4,g_s3_union[16],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 3,200,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab5] p1_sup_mem_w256_ab5 (w=256,ab=5,g_r11_r10_union[32],256b aligned blk8_u32_t RMW (8 elements per aligned 256-bit word, sel8=768g/upd8=1,272g, §4.3)): 5,442,576,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_sup_mem_w32_ab5 (w=32,ab=5,g_f6_vnext[32],one element per aligned word): 128,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w64_ab5] p1_sup_mem_w64_ab5 (w=64,ab=5,g_ext_reach/g_ext_valid[32],one element per aligned word): 2,704,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_sup_mem_w8_ab5 (w=8,ab=5,g_ext_stk_su/g_f6_stk_su[32],one element per aligned 8b slot): 1,999,181,828,000,000,000,000/sup.
[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-wire 4 B/rec A27 sort/merge (g_draw_orig_lo/hi,g_draw_k,g_mrg_k fixed wire; run_chunk_ch0..8 & a27_find_cores_ch0..8 literal bank offsets [0g]; g_pay3/2 [ab=13] & g_a39_hi8 [ab=11] 57b filter + full 64b confirm; global sort in p1_sort_mem_*; recovery stores g_r40_out_m0/m1/g_r40_found in p2_out_w_stores_direct).

### 4.4 Direct 2-Input Boolean Circuit Specifications & Complete Netlists (14 Direct Components)
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3: 2-input AND/XOR/OR = 1 g; NOT, constants, fixed wiring, fanout = 0 g): MUX2 = 3 g (2 AND + 1 OR); wb = 3*w g (2:1 MUX per bit); dc = 3 g/site (2:1 MUX); universal call-frame mux = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f g/call; HA = 2 g (1 XOR + 1 AND), FA = 5 g (2 XOR + 2 AND + 1 OR), POP5 = 12 g (2 full-adders + 1 half-adder), ADD_W/SUB_W(w) = 5w-6 g (ripple adder), ADD_CONST_W(w, z) = 2*(w-2-z)+1 g (half-adder chain), bool_lfsr4 = 4 g/tick (1 XOR + 3 mux). All 14 direct components are exhibited gate-by-gate verbatim in Section 4.4.1 and verified by compiled C99 KAT in Section 6 (Class-77 callee-disjoint; Class-78 compress40_reg charged strictly once in target_compressions; Class-85/87 preprocessing generator exhibited and charged; Class-94 recovery output stores itemized separately in p2_out_w_stores_direct).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed variable declarations (100% unsigned u32/u64/u16/u8; every C99 6.3.1.1 integer promotion of u8/u16 operands is conservatively priced at int32_*, including signed compare cap 127 g where applicable).
[LEDGER-CITE:PROMOTED_32BIT_EXACT] Zero int8_*/int16_* integer categories: every non-Boolean u8/u16 op is conservatively promoted to int32_*.
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 direct ctrl/wb/frame sum: P1_G_WIN=1404030288781438735719 * (3*20,567,077,832,960+3*66,288,117,468,512+7,994,787,215,523=268,560,373,119,939) + N_P1_SUP=319239528 * (3*141,226,842,798,000,000,000,000+3*1,503,516,588,032,000,000,000,000+31,272,015,357,922,500,000,000,000=36,206,245,650,412,500,000,000,000) (plus 4 Phase-1 Boolean components = 12,204,618,209,561,344 g/win + 2,957,532,160,000,000,000,000,000 g/sup).
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 direct ctrl/wb/frame sum (excluding compress40_reg charged once as target_compressions and excluding 65 conditional recovery output stores in p2_out_w_stores_direct): R40_G_MACRO=191826191697709 * (3*13,386,474,031,983,069,066+3*179,603,023,669,334,061,312+34,959,998,410,060,996,224=613,928,491,514,012,387,358) + N_P2_SUP=2976 * (3*6,018,470,630,600,000,000,000,000,000+3*159,107,410,048,000,000,000,000,000,000+6,379,756,734,600,000,000,000,000,000=501,757,398,770,400,000,000,000,000,000) (plus 5 Phase-2 Boolean components = 101,714,132,354,096,170,688,512 g/macro + p2_out_w_stores_direct = 7,488,000,000 g (2,080 2:1 muxes = 4,160 AND + 2,080 OR per call x CAP_G1_MACRO)/macro).

#### 4.4.1 Complete Gate-by-Gate 2-Input Boolean Netlists & Exact Lowerings (All 14 Direct Components, Strictly Class-77, Class-78 & Class-94 Disjoint)
Basis: `collision-gates-v3` 2-input `AND/XOR/OR = 1 g`; `NOT (~)`, constants, fixed wire rotations/shifts, and fanout = `0 g`. Shared primitives: `HA(a,b)->(a^b,a&b) = 2 g (1 XOR + 1 AND)`; `+1 HA(a,b)->(~(a^b),a|b) = 2 g (1 XOR + 1 OR)`; `FA(a,b,c)->(p=a^b, s=p^c, co=((a^c)&p)^a) = 5 g (3 XOR + 1 AND + 1 XOR)`; `POP5 = 12 g (2 full-adders + 1 half-adder)`; `ADD_W/SUB_W(w) = 5w-6 g (ripple adder)`; `ADD_CONST_W(w, z=ctz(K)) = 2*(w-2-z)+1 g (half-adder chain)`; `bool_lfsr4 = 4 g/tick (1 XOR + 3 mux)`. **Strict Disjoint-Partition Rules:** (Class 77) No callee's call-frame event is billed in more than one direct component; (Class 78) `compress40_reg` is charged strictly once inside `target_compressions` (`N_40 = 69,058 g` full compression cost) and excluded from `p2_int*` and Phase-2 direct ctrl/wb/frame (#11); (Class 94) the 65 conditional recovery output buffer stores (`g_r40_out_m0`, `g_r40_out_m1`, `g_r40_found`) are itemized separately in `p2_out_w_stores_direct` (#14) and strictly excluded from Phase-2 direct ctrl/wb/frame (#11).

[LEDGER-CITE:NETLIST_KREYVIUM] **1. `p1_bool_kreyvium` (`P1_G_WIN = 1404030288781438735719` x `2,603,914,117,513,216` g/win, `B = 1` per-outer independent 148-bit FSE-2016 Kreyvium):**
|Kreyvium Subcircuit (FSE 2016 Alg.1, compiled C99 KAT `krey148_2368_init16128=200 bij148=ok`)|Exact 2-Input Gate Formula|Gates|Executions / Win|
|---|---|---:|---:|
|`krey32_init_val` 1,152 warm-up bits (`z` unused: `3` `AND` + `11` `XOR` = `14 g/bit`)|`36 * 32 * 14`|`16,128`|`16,777,216`|
|`krey32_step` #1 (`z0`, 32 fresh bits: `3` `AND` + `13` `XOR` = `16 g/bit`)|`32 * 16`|`512`|`1,099,511,627,776`|
|`krey32_step` #2 (`z1`, 32 fresh bits)|`32 * 16`|`512`|`1,099,511,627,776`|
|`krey32_step` #3 (`z2`, 32 fresh bits)|`32 * 16`|`512`|`1,099,511,627,776`|
|`krey32_step` #4 (`z3`, 32 fresh bits)|`32 * 16`|`512`|`1,099,511,627,776`|
|`krey32_step20` #5 (`z4`, 20 fresh bits -> `148` disjoint bits/outer total)|`20 * 16`|`320`|`1,099,511,627,776`|
|`unpack_outer_148b` 1-to-1 fixed-wire bijection onto all `148` free `S_17` bits|wire permutation + consts (`0 g`)|`0`|`{P1_WIN:,}`|
|**Total `p1_bool_kreyvium`**|`16,777,216*16128 + 1,099,511,627,776*(512+512+512+512+320)`|`2,368.25/tr`|`2,603,914,117,513,216`|
- **Exact `p1_bool_kreyvium` total:** `16,777,216*16128 + 1,099,511,627,776*2368 = 2,603,914,117,513,216 g/win`.

[LEDGER-CITE:NETLIST_LAZYDAG4] **2. `p1_bool_lazydag4` (`P1_G_WIN = 1404030288781438735719` x `9,112,712,239,906,816` g/win, pure `b = 31` `CORE` + runtime `KW15/KW14/KW13/RHS_C` 7-tier Fixed-FA ZERO-MEMO `LazyDAG4` — 100% elementary 2-input `AND/XOR/OR` derivation with ZERO DAG memoization: `11,977` XOR + `3,105` AND/OR = `15,082 g`, compiled C99 KAT `lazydag4_15082=5k`):**
- **Zero-Memo Elementary Inputs & Explicit `L==R` Prefix Identities (0 target/CG25 constants):** Inputs use ONLY pure `b=31` `CORE` fixed bits (`CORE_XA=0xa2140240` [7 bits `1` on `A15`], `CORE_M_A19=0x22140240` [6 fixed bits on `AL14/AR14`, `ctz=6`], `CORE_M_E20=0x00082200` [2 fixed bits on `EL15/ER15`, `ctz(S1)=2`], `CORE_M_E19=0x20040200` [3 fixed bits on `EL14/ER14`], `CG25_MASK_U4=0x40000200` [2 fixed bits on `ER13/EL13`, `ctz(S1(0x80000200))=3`], `AR13=AL13^0x80000000`), plus pure-FIPS `KW15R[12:0]==KW15L[12:0]` and `KW14R[16:0]==KW14L[16:0]`. Zero DAG memoization is used anywhere: every non-constant 2-input `XOR`/`AND`/`OR` increments the gate count by 1; `HA(a,b)=2 g`, `HA1(a,b)=2 g`, `FA(a,b,c)=5 g`, `CH(e,f,g)=((f^g)&e)^g=3 g`, `MAJ(a,b,c)=((a^b)&(b^c))^b=2 g` (reusing `xAB,xBC`). Explicit `L==R` prefix sharing follows directly from `ctz`: `AR14[5:0]==AL14[5:0]` & `AR13[30:0]==AL13[30:0]` -> `MAJ_R16[5:0]==MAJ_L16[5:0]` (`pfx=6` shared on `T1_16_aRp`, `AR12`, `xR13_12`, `MAJ_R15`, `d14R`); `S0(AR14)=S0(AL14)^S0(CORE_M_A19)` (`0 g`, `ctz=3`) -> `pfx=3` shared on `T1_15_s1R`, `T1_15_R`, `AR11`, `MAJ_R14`, `AR10`, `xR11_10` (and `xR12_11[3]=~xL12_11[3]` -> `pfx=4`).
- **Complete 35-Op Elementary `Core` Two-Input Gate Derivation (`S_17..S_14`, exact sum = `2,683 g = 2,076` XOR + `607` AND/OR; every op derived from `CORE_XA=0xa2140240` [7 const `1`s], `CORE_M_A19=0x22140240` [6 consts `(6, 9, 18, 20, 25, 29)`], `CORE_M_E20=0x00082200` [3 consts `(9, 13, 19)`], `CORE_M_E19=0x20040200` [3 consts `(9, 18, 29)`], `IV3=0xa54ff53a` [const], `SUB_W(32)=31*5+2=157`, `i=0 HA=-3`, each const FA->HA `-3`, dual-const FA `0g` `-5` + next-bit const-carry `-3`):** `S0(A15)=45` (45X,0A: tap-const hist `[17,11,2,2]` -> `17*2+11*1`, const `1` at `{7,16}`); `a16s=0-S0(A15)=12` (6X,6A: `i=0` `0g`, `i=1..6` 6 HA=`12`, `i=7` `~1=0` kills carry to `0`, `i=8..31` free NOT; const `0` at `16`); `xL14_13=26` (26X: `32-6`); `xR14_13=0` (`^const`); `xAB_L16=25` (25X: `32-7`); `MAJ_L16=51` (25X,26A: 25 non-`XA` `1A+1X=50` + `b=31` `OR=1`, 6 `M_A19` consts `0g`, const `1` at `{6,25}`); `MAJ_R16=1` (0X,1A: only `b=31` `OR=1`, 4 const `1`s `{9,18,20,29}`); `T1_16_aL=145` (114X,31A: `157-3(i=0)-3*3({6,16,25})`); `T1_16_aRp[31:6]=112` (87X,25A: `25*5+2-5*3({9,16,18,20,29})`); `AL12=61` (31X,30A: `IV3[0]=0` `0g` + 30 HA + 1 XOR); `AR12[31:6]=51` (26X,25A: 25 HA + 1 XOR); `xL13_12=32` (32X); `xR13_12[31:6]=26` (26X); `S0(AL14)=48` (48X: hist `[19,10,1,2]` -> `19*2+10*1`, const `{7,16}`); `S0(AR14)=0` (`^const`); `T1_15_s1L=129` (98X,31A: `157-3(i=0)-6*3(XA)-1(b31)-2*3({7,16})`); `T1_15_s1R[31:3]=117` (89X,28A: `129-12(i<3)`); `MAJ_L15=64` (32X,32A: `32*2`); `MAJ_R15[31:6]=52` (26X,26A: `26*2`); `T1_15_L=154` (123X,31A: `157-3(i=0)`); `T1_15_R[31:3]=142` (114X,28A: `28*5+2`); `AL11=145` (114X,31A: `157-3(i=0)-3*3({9,13,19})`); `AR11[31:3]=133` (105X,28A: `145-12(i<3)`); `xL12_11=32` (32X); `xR12_11[31:4]=28` (28X); `S0(AL13)=64` (64X); `S0(AR13)=0` (`^const`); `EL14-AL14=121` (93X,28A: `157-3(i=0)-3*3({6,20,25})-3*5({9,18,29} dual-const)-3*3({10,19,30} c=1)`); `(ER14-AR14)[31:6]=94` (72X,22A: `127-3*3({6,20,25})-3*5({9,18,29})-3*3({10,19,30} c=0)`); `MAJ_L14=64` (32X,32A); `MAJ_R14[31:3]=58` (29X,29A: `29*2`); `AL10_csa_add=306` (245X,61A: `CSA 157 + ADD_c0 149`); `AR10_csa_add[31:3]=284` (228X,56A: `142+142`); `xL11_10=32` (32X); `xR11_10[31:3]=29` (29X). Sum = `2,076X + 607A = 2,683 g`.
- **Complete 32-Bit Elementary `E/A/V` Ripple-Slice Operation-Level Primitive Derivation (`1,905 + 3,704 + 6,790 = 12,399 g`, reconciling EVERY bit `b=0..31` and EVERY tier `T0..T12` inline with ZERO external certificate required; every non-base bit lists its exact 2-input primitive gate counts per operation summing identically to the bit total):**
  - **Cause key (every non-listed op stays at base; exact op sum verified per bit):** `sh6`/`sh2`/`sh3`=L==R prefix share (`i<6`/`i<2`/`i<3`); `ha0`=`i=0` const carry-in `FA->HA(-3)`; `s1c`=const tap in `S1(-1)`; `ec`=const `E15/E14/E13` in `CH`; `chr`=diff bit activates `chR`; `eha`/`e13c`/`e14c`=const `E` operand `FA->HA(-3)`; `k0`=`K13M1[0]+c_in=0g`.
  - **E-slice (sum=`1,905`, base=`63 g` on `11` other bits = `s1e15:2+chL:3+chR:0+s1e14:2+chL2:3+chR2:3+10*FA(e12aL/R,EL12/ER12,ks14L/R,e11aL/R,EL11/ER11):50`; `E[0..31]=[26,50,57,56,57,58,63,61,62,45,63,63,62,62,63,63,61,63,60,63,62,63,63,62,63,62,62,63,63,61,57,66]`):** `b=0`->`26`(`-37`: e12aR:0(5,sh6), ER12:0(5,sh2), chR2:0(3,sh2), 8*FA->HA(e12aL,EL12,ks14L,ks14R,e11aL,e11aR,EL11,ER11):16(40,ha0)); `b=1`->`50`(`-13`: e12aR:0(5,sh6), ER12:0(5,sh2), chR2:0(3,sh2)); `b=2`->`57`(`-6`: s1e15:1(2,s1c), e12aR:0(5,sh6)); `b=3`->`56`(`-7`: s1e15:1(2,s1c), e12aR:0(5,sh6), s1e14:1(2,s1c)); `b=4`->`57`(`-6`: e12aR:0(5,sh6), s1e14:1(2,s1c)); `b=5`->`58`(`-5`: e12aR:0(5,sh6)); `b=7,16`->`61`(`-2`: s1e15:1(2,s1c), s1e14:1(2,s1c)); `b=8,20,26`->`62`(`-1`: s1e15:1(2,s1c)); `b=9`->`45`(`-18`: chL:0(3,ec), e12aL:2(5,eha), e12aR:2(5,eha), chL2:0(3,ec), chR2:0(3,ec), e11aL:2(5,eha)); `b=12,23,25`->`62`(`-1`: s1e14:1(2,s1c)); `b=13`->`62`(`-1`: s1e15:1(2,s1c), chL:1(3,ec), chR:2(0,chr)); `b=18`->`60`(`-3`: chL:2(3,ec), chR:2(0,chr), s1e14:1(2,s1c), chL2:2(3,ec), chR2:1(3,ec)); `b=19`->`63`(`+0`: chL:1(3,ec), chR:2(0,chr)); `b=29`->`61`(`-2`: chL:2(3,ec), chR:2(0,chr), chL2:2(3,ec), chR2:1(3,ec)); `b=30`->`57`(`-6`: s1e15:1(2,s1c), chL:1(3,ec), s1e14:1(2,s1c), chL2:2(3,ec), chR2:2(3,ec)); `b=31`->`66`(`+3`: chR:3(0,chr)).
  - **A-slice (sum=`3,704`, base=`118 g` on `27` other bits = `6*S0(a12/11/10 L/R):12+m13L/R:4+2*(x10_9+m12):6+2*(x9_8+m11):6+18*FA(s13/T1_13/A9/s12/T1_12/A8/s11/T1_11/A7 L/R):90`; `A[0..31]=[62,116,116,118,118,118,118,118,118,112,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,118,112,118]`):** `b=0`->`62`(`-56`: m13R:0(2,sh3), 18*FA->HA(s13L,s13R,T1_13L,T1_13R,AL9,AR9,s12L,s12R,T1_12L,T1_12R,AL8,AR8,s11L,s11R,T1_11L,T1_11R,AL7,AR7):36(90,ha0)); `b=1,2`->`116`(`-2`: m13R:0(2,sh3)); `b=9,30`->`112`(`-6`: AL9:2(5,e13c), AR9:2(5,e13c)).
  - **V-slice (sum=`6,790`, base=`217 g` on `20` other bits = `s1e13:2+t14L/R:10+ks13L/R:10+ch14L/R:6+s14L/R:10+e10L/R:10+t13kL(HA):2+t13kR:5+tail24FA(4*s1:8+6*S0:12+2*CH13:6+2*m10:8+2*m9:8+24*FA:120=162)`; `V[0..31]=[112,207,207,216,217,216,217,217,217,208,217,217,217,217,217,217,216,217,211,216,217,217,217,217,216,217,217,217,217,211,214,217]`):** `b=0`->`112`(`-105`: t14R:0(5,sh3), ks13R:0(5,sh3), t13kL:0(2,k0), tail24FA:90(162,24*ha0), 7*FA->HA(t14L,ks13L,s14L,el10,s14R,er10,t13kR):14(35,ha0)); `b=1,2`->`207`(`-10`: t14R:0(5,sh3), ks13R:0(5,sh3)); `b=3,5,16,19,24`->`216`(`-1`: s1e13:1(2,s1c)); `b=9`->`208`(`-9`: t14L:2(5,e14c), ch14L:1(3,e13c), t14R:2(5,e14c), ch14R:2(3,e13c)); `b=18,29`->`211`(`-6`: t14L:2(5,e14c), t14R:2(5,e14c)); `b=30`->`214`(`-3`: s1e13:1(2,s1c), ch14L:2(3,e13c), ch14R:2(3,e13c)).
  - **Exact tier sums:** `E`: `T0[0..25]=1533, T1[26]=62, T2[27]=63, T3[28]=63, T4[29..30]=118, T6[31]=66` (`=1,905`); `A`: `T0[0..22]=2648, T1[23]=118, T2[24]=118, T3[25]=118, T4[26..27]=236, T6[28..31]=466` (`=3,704`); `V`: `T0[0]=112, T1[1]=207, T2[2]=207, T3[3]=216, T4[4..5]=433, T6[6..11]=1293, T12[12..31]=4322` (`=6,790`).
|Fixed-FA Zero-Memo `LazyDAG4` Tier (`lazydag4_15082=5k`)|`(wE,wA,wV)`|Exact 2-Input Gate Breakdown (`XOR + AND/OR` Primitives)|Cum. g|Executions / Win|Tier Total / Win|
|---|---|---|---:|---:|---:|
|`Core` (`S_17..S_14`, 35 elementary ops above)|`S_17..S_14`|`2,076` XOR + `607` AND/OR (`S0/MAJ/SUB/CSA` = `2,683`)|`2,683`|`1,099,511,627,776`|`2,949,989,697,323,008`|
|`T0` (`b=0` survival slice, `E[0..25], A[0..22], V[0]`)|`(26,23,1)`|`3,383` XOR + `910` AND/OR (`E:1533+A:2648+V:112` FA/HA/CH/MAJ = `4,293`)|`6,976`|`1,099,511,627,776`|`4,720,203,418,042,368`|
|`T1` (`b=1` slice, guarded by `CAP_B1`)|`(27,24,2)`|`310` XOR + `77` AND/OR (`E:62+A:118+V:207` FA/CH/MAJ = `387`)|`7,363`|`825,439,027,200`|`319,444,903,526,400`|
|`T2` (`b=2` slice, guarded by `CAP_B2`)|`(28,25,3)`|`311` XOR + `77` AND/OR (`E:63+A:118+V:207` FA/CH/MAJ = `388`)|`7,751`|`648,271,626,240`|`251,529,390,981,120`|
|`T3` (`b=3` slice, guarded by `CAP_B3`)|`(29,26,4)`|`318` XOR + `79` AND/OR (`E:63+A:118+V:216` FA/CH/MAJ = `397`)|`8,148`|`523,449,139,200`|`207,809,308,262,400`|
|`T4` (`b=4..5` slice, guarded by `CAP_B4`)|`(31,28,6)`|`630` XOR + `157` AND/OR (`E:118+A:236+V:433` FA/CH/MAJ = `787`)|`8,935`|`362,387,865,600`|`285,199,250,227,200`|
|`T6` (`b=6..11` slice, guarded by `CAP_B6`)|`(32,32,12)`|`1,465` XOR + `360` AND/OR (`E:66+A:466+V:1293` FA/CH/MAJ = `1,825`)|`10,760`|`181,193,932,800`|`330,678,927,360,000`|
|`T12` (`b=12..31` completion, guarded by `CAP_B12`)|`(32,32,32)`|`3,484` XOR + `838` AND/OR (`20b V:4322` FA/HA/CH/MAJ = `4,322`)|`15,082`|`11,072,962,560`|`47,857,344,184,320`|
|**Total `p1_bool_lazydag4`**|`2683+1905+3704+6790 = 15,082`|`11,977` XOR + `3,105` AND/OR (`2683+4293+387+388+397+787+1825+4322`)|`15,082`|—|`9,112,712,239,906,816`|
- **Exact `p1_bool_lazydag4` total:** `2683+4293+387+388+397+787+1825+4322 = 15,082 g` (`11,977` XOR + `3,105` AND/OR, ZERO DAG memoization); `1,099,511,627,776*6976 + 825,439,027,200*387 + 648,271,626,240*388 + 523,449,139,200*397 + 362,387,865,600*787 + 181,193,932,800*1825 + 11,072,962,560*4322 = 9,112,712,239,906,816 g/win`.

[LEDGER-CITE:NETLIST_EQ13] **3. `p1_bool_eq13_bs` (`P1_G_WIN = 1404030288781438735719` x `324,480,484,245,504` g/win + `N_P1_SUP = 319239528` x `2,957,532,160,000,000,000,000,000` g/sup, BitSlice-Unified `eq13` + `eq12` scalar DFS):**
|`eq13_step_u` Subcircuit (`3+q0+s0==4` identity, compiled C99 KAT `eq13_39_56_32_44=100k`)|Exact 2-Input Gate Formula|Gates|Executions / Win|
|---|---|---:|---:|
|`b=0` pair (`u=0,1` + `both_dead`, `c0..3=0, q=2`): `A0..D0(8)+A1..D1(4)+2*(POP5:12+nq1:1)+1`|`8+4+26+1`|`39`|`1,099,511,627,776`|
|2-branch pair `b=1,2,4,6,8`: shared `p_i=ba^c`(4)+`c0`(4)+`c1`(4)+`A0..D0`(8)+`A1..D1`(4)|`24` shared front|`24`|—|
|2-branch pair `b=1,2,4,6,8`: `2*(POP5:12 + dead:1 + nq0:2 + nq1:1) = 32` (`pair = 24+32 = 56 g`)|`24 + 32`|`56`|`3,180,960,153,600`|
|1-branch const `u in {0,1}` (`b=7,9,10,11`): `4*HA(8)+A..D(8)+POP5(12)+dead/nq(4)`|`8+8+12+4`|`32`|(billed @ `44`)|
|1-branch var `u` (`b=3,5`; conservatively pricing ALL `nlo1` @ `44 g`): `4*FA(20)+A..D(8)+POP5(12)+4`|`20+8+12+4`|`44`|`2,190,433,320,960`|
|`eq13_hi20_dfs` steps (`b=12..31`, guarded by `P1_CAP_HI20_BLK = 629,145,600`/blk -> `161,061,273,600`/win)|`44` g/step (var `w`)|`44`|`161,061,273,600`|
|`extract_f12_bitslice` 5-stage scalar DFS (`<= 395,392` steps/call x `P1_SUP_EQ12 = 170,000,000,000,000,000`/sup x `N_P1_SUP = 319239528`)|`44` g/step x `395,392`|`17,397,248`|`170,000,000,000,000,000`/sup|
|**Total `p1_bool_eq13_bs`**|`1404030288781438735719*(1,099,511,627,776*39+3,180,960,153,600*56+(2,351,494,594,560)*44) + 319239528*(170,000,000,000,000,000*17397248)`|—|`324,480,484,245,504`/win + `2,957,532,160,000,000,000,000,000`/sup|
- **Exact `p1_bool_eq13_bs` total:** `1404030288781438735719 * (1,099,511,627,776*39 + 3,180,960,153,600*56 + 2,190,433,320,960*44 + 161,061,273,600*44 = 324,480,484,245,504) + 319239528 * (170,000,000,000,000,000*17397248 = 2,957,532,160,000,000,000,000,000) = 456,524,589,169,959,283,679,447,543,369,957,376 g`.

[LEDGER-CITE:NETLIST_P1_CAPS] **4. `p1_bool_p1_caps_inc` (`P1_G_WIN = 1404030288781438735719` x `163,511,367,895,808` g/win):**
|Counter / Cap / Local Loop Subcircuit|Exact 2-Input Gate Formula|Gates|Executions / Win|
|---|---|---:|---:|
|`idx++` (`16`-bit `ADD_CONST_W(16,0)`) + loop guard `!(idx&65536)&&(g_win_f12<cap)`|`2*(16-2)+1 = 29` + `1` AND|`30`|`1,099,511,627,776` (`+16,777,216` exit)|
|`nb1` (`0x0CD00000`: 4 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`)|`4` chk; `4` tick + `53/15`|`4/4/53`|`1,099,511,627,776` / `825,439,027,200`|
|`nb2` (`0x0A100000`: 2 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`)|`2` chk; `4` tick + `53/15`|`2/4/53`|`825,439,027,200` / `648,271,626,240`|
|`nb3` (`0x08200000`: 1 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`)|`1` chk; `4` tick + `53/15`|`1/4/53`|`648,271,626,240` / `523,449,139,200`|
|`nb4` (`0x05A00000`: 3 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`)|`3` chk; `4` tick + `53/15`|`3/4/53`|`523,449,139,200` / `362,387,865,600`|
|`nb6` (`0x02D00000`: 3 AND) + `LFSR4_TICK` (4g) + `hi26++` (`49g`, `1/15`)|`3` chk; `4` tick + `49/15`|`3/4/49`|`181,193,933,056` / `181,193,932,800`|
|`nb12` (`0x002C0000`: 2 AND) + `LFSR4_TICK` (4g) + `hi22++` (`41g`, `1/15`)|`2` chk; `4` tick + `41/15`|`2/4/41`|`11,072,962,816` / `11,072,962,560`|
|`nlo2` (`0x31600000`: 4 AND, `hi30++=57g`) + `nlo1` (`0x22000000`: 1 AND, `hi28++=53g`) + `hi20` (`0x02800000`: 1 AND, `hi26++=49g`) + `stg` (`13g`)|exact sum `102,526,238,066,176 g`|`4/1/1/13`|`3,180,960,153,600` / `161,061,273,600`|
|**Total `p1_bool_p1_caps_inc`**|`idx/exit + nb1..12 + nlo2/nlo1 + stg_ctl`|—|`163,511,367,895,808`|
- **Exact `p1_bool_p1_caps_inc` total:** `32,985,365,610,496 + 130,526,002,285,312 = 163,511,367,895,808 g/win`.

[LEDGER-CITE:NETLIST_A3A] **5. `p2_bool_a3a_q6_k27` (`R40_G_MACRO = 191826191697709` x `68,454,750,364,828,558,163,968` g/macro = `K_MACRO * 1,024 * 1,900,001` g, 100% ZERO-MEMO elementary 2-input Fixed-FA/CSA derivation across all 64 lanes `q=0..63`, UNCONDITIONAL across all `1,024` `w15_0` with ZERO `ctz` search; 64k-draw C99 KAT `a3a_q6_k27_1900001=64k`, actual at `w15_0=0x03FF0000` is `1,898,719 <= 1,900,001 g`):**
- **Elementary 2-Input Primitives & Subunits (`t1`, `e_n`, `a_n`, `t2`):** `HA=2 g`, `HA1=2 g`, `FA=5 g`, `CSA_CONST(K,X,Y,w)=2w-1` (`63 @ 32, 53 @ 27`), `CSA_3to2(w,z0)` (`z0=0: 5w-3=157/132`; `z0=1: 5w-6=154/129`; `z0=2: 5w-8=152/127`; `z0=3: 5w-11=124 @ 27`), `ADD_W(32)=154`, `ADD_W_c0(32)=149`, `ADD_W_c00(32)=144 (119 @ 27)`, `ADD_CONST_W(w,z)=2(w-z)-3 (<=61 @ 32, <=29 @ z>=16)`, `S0/S1(32)=64 (54 @ 27)`, `s1(32)=54 (49 @ 27)`, `CH(32)=96 (81 @ 27)`, `xn+MAJ(32)=96 (81 @ 27)`. **FIFO `add_many` layer-by-layer CSA reductions:** `3v=CSA(157)+ADD_c0(149)=306`; `4in[K,3v]=CSA_C(63)+CSA_1(154)+ADD_c0(149)=366`; `5in[K,4v]=CSA_C(63)+CSA(157)+CSA_2(152)+ADD_c00(144)=516`; `6in[K,5v]=CSA_C(63)+CSA(157)+CSA_1(154)+CSA_2(152)+ADD_c00(144)=670`; `8in[K,7v](27b)=53+132+132+127+129+124+119=816`.
- **Per-Lane Subunit Formulas (`t1`, `e_n`, `a_n`, `t2`):** `t1` = `S1(64)+CH(96)+add_many` (`466` for `3v`, `526` for `4in`, `676` for `5in`, `884` for `6in+s1`); `e_n` = `ADD_W(d, t1) = 154 g` (`r=17..37`); `a_n` = `CSA(t1, S0, MAJ) + ADD_c0 = 157 + 149 = 306 g` (directly folding `t2 = S0(64) + xn/MAJ(96) = 160 g` into `a_n` via 3-to-2 CSA, saving `2 g/rd/lane` over separate `ADD_W(S0,MAJ)+ADD_W(t1,t2)`!).
- **Exact Prefix-Carry Proof for `base` (`87 g`) & `q_top6` (`327 g`):** (1) `w15_0[15:0]=0` -> `3 * ADD_CONST_W(32,16) = 3 * 29 = 87 g`. (2) Adding `q<<26` (`q=0..63`) to word `x` leaves `x[25:0]` unchanged (`0 g`), flips `x[26]` via free `NOT` (`c_0 in {0, x[26]}`, `0 g`), and at bit `26+j` (`j=1..4`) shares `s = x[26+j] ^ c` (`1 XOR`) + `AND` (`q_j=0` carry) + `OR` (`q_j=1` carry) (`3 g`) over the `2^j-1` non-zero `q[j-1:0]` prefixes (`0 + 1*3 + 3*3 + 7*3 + 15*3 = 78 g`), plus `31` XOR gates at MSB `j=5` (no carry-out) = **`109 g/word`** (`57 XOR + 52 AND/OR`), x 3 words (`a16, e16, c29`) = **`327 g` EXACT**.
- **Exact Bit-by-Bit `r=16` Prefix-Tree Derivation (`d_top = [0]*26 + [1,2,3,4,5,6]`, `S(d_top) = 26*1 + (2+4+8+16+32+64) = 152` prefix nodes -> exact sum = `24,067 g`):** (1) `xab_xbc = 32` (`xbc16`) `+ 152` (`xab16` at `d_top`) `= 184`; (2) `CH = 32` (`fg16`) `+ 152*2` (1 AND + 1 XOR per node) `= 336`; (3) `c_ch = add_pfx(0, d_top)`: `i=0` HA `2`, `i=1..25` `25*5=125`, `i=26..30` `(2+4+8+16+32)*5=310`, `i=31` `64*2=128` -> `2+125+310+128 = 565`; (4) `u_e = add_pfx(0, d_top) = 565`; (5) `MAJ = 152*2` (1 AND + 1 XOR reusing `xab16,xbc16`) `= 304`; (6) `u_a = add_pfx(d_top, d_top) = 565`; (7) `S1` (`rot 6,11,25`): at each bit `i`, sorting tap depths `d0<=d1<=d2` costs `2^d1 + 2^d2` XORs (`d_s1 = [0,1,2,3,4,5,6, 0*8, 1,2,3,4,5,6, 2,3,4,5,6, 0*6]`): 15 bits `(0,0,0)->30`, 16 single-nz bits `{1..6,15..19,21..25}->(3+5+9+17+33+65)+(3+5+9+17+33)+(5+9+17+33+65)=328`, 1 overlap `i=20` `(0,1,6)->2+64=66` -> `30+328+66 = 424`; (8) `S0` (`rot 2,13,22`): `d_s0 = [0*4, 1..6, 0*3, 1..6, 0*5, 1..6, 0,0]`: 14 bits `(0,0,0)->28` + 18 disjoint single-nz bits `3*(3+5+9+17+33+65)=396` -> `28+396 = 424`; (9) `e_n = add_pfx(d_top, d_s1)`: running carry depth `d_en = [0,1,2,3,4,5, 6*26]` -> `2 + (2+4+8+16+32)*5 + 25*64*5 + 64*2 = 2+310+8000+128 = 8,440`; (10) `a_n = CSA(d_top, d_s1, d_s0) + add_pfx(d_cs, d_cc)`: `d_cs = [0,1,2,3,4,5,6,4,5,6,0,0,0,1,2,3,4,5,6,5,6,2,3,4,5,6,3,4,5,6,5,6]`, `i=0..30` has `(4*1+2*2+3*4+4*8+5*16+7*32+6*64)=740` FA nodes (`740*5=3,700`) + `i=31` `64*2=128` -> `CSA = 3,828`; `add_pfx(d_cs, [0]+d_cs[:31])` has running carry depth `[0,1,2,3,4,5, 6*26]` with `i=0: 0` (`csa_c[0]=cin=0`), `i=1: 2*2=4` (HA), `i=2..5: (4+8+16+32)*5=300`, `i=6..30: 25*320=8,000`, `i=31: 128` -> `ADD = 8,432`; `a_n = 3,828 + 8,432 = 12,260`. Total `r=16`: `184+336+565+565+304+565+424+424+8440+12260 = 24,067 g`.
|`A3a` Stage / Schedule Word (Zero-Memo Unconditional All-`1,024` `w15_0`)|Exact 2-Input Gate Derivation (All 64 Lanes)|Gates / 64 Draws|
|---|---|---:|
|`base` (`a16_0, e16_0, c29_0`)|`3 * ADD_CONST_W(32, z=16) = 3 * 29` (HA chain)|`87`|
|`q_top6` (`a16_0/e16_0/c29_0 + q<<26`, `q=0..63`)|`3 * (0+3+9+21+45+31 = 109 g)` explicit carry-prefix tree|`327`|
|`r=16` (explicit `q`-prefix depth `d=[0]*26+[1..6]`)|`xab/bc:184+CH:336+c_ch:565+u_e:565+MAJ:304+u_a:565+S1:424+S0:424+e_n:8440+a_n:12260`|`24,067`|
|`r=17` (`4in[w17,c_r17,S1,CH]`, CSA `a_n`)|`64 * (S1:64 + CH:96 + 4in:366 + S0/MAJ/xn:160 + a_n:306 + e_n:154 = 1,146)`|`73,344`|
|`r=18` (`w18=0`, `3v[c_r18,S1,CH]`, CSA `a_n`)|`64 * (S1:64 + CH:96 + 3v:306 + S0/MAJ/xn:160 + a_n:306 + e_n:154 = 1,086)`|`69,504`|
|`r=19..25` (`7` rounds, `4in[K,3v]=366`, CSA `a_n`)|`7 * 64 * (64+96+366+160+306+154 = 1,146)` (`7 * 73,344`)|`513,408`|
|`r=26..36` (`11` rounds, `5in[K,4v]=516`, CSA `a_n`)|`11 * 64 * (64+96+516+160+306+154 = 1,296)` (`11 * 82,944`)|`912,384`|
|`w26` (`c26 + const(s1(w24)+w19)`)|`64 * ADD_CONST_W(32, z>=0) = 64 * 61` (unconditional)|`3,904`|
|`w27` (`c27 + const(s1(w25))`)|`64 * ADD_CONST_W(32, z>=0) = 64 * 61` (unconditional)|`3,904`|
|`w28` (`s1(w26) + c28 + const(w21)`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`w29` (`s1(w27) + c29w`)|`64 * (s1:54 + ADD_W:154 = 208)`|`13,312`|
|`w30` (`s1(w28) + w14 + const(w23+s0(w15))`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`w31` (`s1(w29) + const(w24+w15)`)|`64 * (s1:54 + ADD_CONST_W(32):61 = 115)` (unconditional)|`7,360`|
|`w32` (`s1(w30) + const(w25+s0(w17))`)|`64 * (s1:54 + ADD_CONST_W(32):61 = 115)` (unconditional)|`7,360`|
|`w33` (`s1(w31) + w26 + const(w17)`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`w34` (`s1(w32) + w27 + const(s0(w19))`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`w35` (`s1(w33) + w28 + const(w19)`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`w36` (`s1(w34) + w29 + const(s0(w21))`)|`64 * (s1:54 + CSA_C:63 + ADD_c0:149 = 266)`|`17,024`|
|`r=37` (`w37` folded: `s1:54+6in:670+S1:64+CH:96+S0/MAJ/xn:160+a_n:306+e_n:154`)|`64 * 1,504`|`96,256`|
|`r=38` (27b truncated: `s1_27:49+S1_27:54+CH_27:81+xn:27+S0_27:54+MAJ_27:54+8in_27:816`)|`64 * 1,135` (`w38` folded into 8-input 27b CSA)|`72,640`|
|**Total `p2_bool_a3a_q6_k27`**|`87+327+24067+73344+69504+513408+912384+137984+96256+72640`|`1,900,001`|
- **Exact `p2_bool_a3a_q6_k27` total:** `87+327+24067+73344+69504+513408+912384+(3904+3904+17024+13312+17024+7360+7360+4*17024)+96256+72640 = 1,900,001 g / 64 draws = 29,687.515625 g/draw` (ZERO memoization, ZERO `ctz` search; `36,028,797,018,963,968 * 1,900,001 = 68,454,750,364,828,558,163,968 g/macro`).

[LEDGER-CITE:NETLIST_CE] **6. `p2_bool_ce_w_4b` (`R40_G_MACRO = 191826191697709` x `30,376,817,626,473,339,813,888` g/macro; fixed-wire compare-exchange writes on `g_draw_k[16384]` and `g_mrg_k[7168]`, `oddeven_sort_16384_draws_asc` = `758,783` `CE_DRAW_27B` units/batch x `4` batches = `3,035,132` CEs/sw, `oddeven_merge_4096_3072_asc` = `43,009` `CE_MRG_28B` units/chunk x `36` = `1,548,324` CEs/sw; fixed-wire routing = `0 g` address-decode mux):**
|Subcircuit (`CE_DRAW_27B = 186 g (27 XOR + 79 compare + 78 swap mux + 2 MSB AND/OR)`, `CE_MRG_28B = 193 g (28 XOR + 82 compare + 81 swap mux + 2 MSB AND/OR)`, Green-60 `SORT16`, Pruned `4096+3072 = 43,009` CEs)|Exact 2-Input Gate Formula|Gates|
|---|---|---:|
|`CE_DRAW_27B` (`ka[0]=kb[0]=0`): 27-bit `x[1..27] = ka^kb`|`27` XOR|`27`|
|`CE_DRAW_27B`: MSB-priority `g = (ka > kb)` (`1` AND + `26*3` mux steps)|`1 + 78`|`79`|
|`CE_DRAW_27B`: 26-bit conditional swap `dk=x&g; ka^dk, kb^dk` (`26*3`)|`78`|`78`|
|`CE_DRAW_27B`: MSB `min/max` (`ka[27]&kb[27]`, `ka[27]|kb[27]`)|`2` (total `186 g`)|`2`|
|`CE_MRG_28B` (28-bit tagged key): `x[0..27] = ka^kb`|`28` XOR|`28`|
|`CE_MRG_28B`: MSB-priority `g = (ka > kb)` (`1` AND + `27*3`)|`1 + 81`|`82`|
|`CE_MRG_28B`: 27-bit conditional swap (`27*3`)|`81`|`81`|
|`CE_MRG_28B`: MSB `min/max` (`AND` + `OR`)|`2` (total `193 g`)|`2`|
|**Total `p2_bool_ce_w_4b`**|`106,789,213,626,720,845,824*186 + 54,476,807,730,068,717,568*193`|`30,376,817,626,473,339,813,888`|
- **Exact `p2_bool_ce_w_4b` total:** `27+79+78+2 = 186 g`; `28+82+81+2 = 193 g`; `106,789,213,626,720,845,824*186 + 54,476,807,730,068,717,568*193 = 30,376,817,626,473,339,813,888 g/macro`.

[LEDGER-CITE:NETLIST_OE15] **7. `p2_bool_oe_ctrl15` (`R40_G_MACRO = 191826191697709` x `1,432,169,041,863,548,723,200` g/macro):**
|Subcircuit (`OE_CTRL15 = 127 g (ADD15 ripple adder + UCMP15 compare mux)`, 100k C KAT `oe15_127=100k`)|Exact 2-Input Gate Formula|Gates|
|---|---|---:|
|15-bit `ADD15` bit 0 `HA` (`a[0]+b[0]`)|`1 XOR + 1 AND`|`2`|
|15-bit `ADD15` bits `1..13` (`13 x FA`)|`13 * 5`|`65`|
|15-bit `ADD15` MSB bit 14 (`a[14]^b[14]^c13`)|`2` XOR (`ADD15 = 69 g (1 half-adder + 13 full-adders + 2 XOR)`)|`2`|
|15-bit `UCMP15` bit 0 (`x0=a^b`, `lt0=~a&b`)|`1 XOR + 1 AND`|`2`|
|15-bit `UCMP15` bits `1..7` (`7` carry-mux stages x `4 g`)|`7 * 4`|`28`|
|15-bit `UCMP15` bits `8..14` (`7` carry-mux stages x `4 g`)|`7 * 4` (`UCMP15 = 58 g (1 XOR/AND + 14*4 compare mux)`)|`28`|
|Sub-window `A3a` (`<= 52,224`, `ql+=2`, disjoint wire concats = `0 g`) + fused `SORT16`/`OE_BLK32` + 32x `copy_draw_3072` + 2x core copy + 64x `find_next_a27_hit` (`<= 291,300`/sw >= `291,264` exact)|`291,300` body+exit iters/sw|`127/iter`|
|`a27_find_draws` (`p+=2`, `1,025`) + `a27_find_cores_ch0..8` (`513` + `<=2` hit words) + 64-pair hit-block loops (`1,025+513+65+18 = 1,621`)|`1,621` exact body+exit iters/hit|`127/iter`|
|**Total `p2_bool_oe_ctrl15`**|`(10,249,207,589,476,761,600 + 1,027,714,000,000,000,000) * 127`|`1,432,169,041,863,548,723,200`|
- **Exact `p2_bool_oe_ctrl15` total:** `2+65+2+2+28+28 = 127 g/iter`; `(10,249,207,589,476,761,600 + 1,027,714,000,000,000,000) * 127 = 1,432,169,041,863,548,723,200 g/macro`.

[LEDGER-CITE:NETLIST_ADJ] **8. `p2_bool_adj_a27` (`R40_G_MACRO = 191826191697709` x `510,378,736,930,723,987,456` g/macro):**
|Subcircuit (`ADJ_A27 = 55 g/pair`, 100k C KAT `adj27_55=100k`)|Exact 2-Input Gate Formula|Gates|
|---|---|---:|
|Bit 0 inequality `d0 = k0[0] ^ k1[0]` (`is_core` tags differ)|`1` XOR|`1`|
|Bits `1..7` bitwise XNOR (`NOT = 0 g`)|`7` XOR|`7`|
|Bits `8..14` bitwise XNOR|`7` XOR|`7`|
|Bits `15..21` bitwise XNOR|`7` XOR|`7`|
|Bits `22..27` bitwise XNOR|`6` XOR (`total 28 XOR`)|`6`|
|28-input balanced AND-tree layer 1 (`14` pairs)|`14` AND|`14`|
|28-input balanced AND-tree layers `2..3` (`7 + 4`)|`11` AND|`11`|
|28-input balanced AND-tree layer 4 (`2` AND) + 64-pair `hit` OR-reduce (`251,748` OR/sw)|`2` AND + `63/64` OR (`55 g/pair`)|`2`|
|**Total `p2_bool_adj_a27`**|`9,077,990,211,383,721,984*55 + 8,857,595,304,619,278,336*1 + 40,576,000,000,000,000*55`|`510,378,736,930,723,987,456`|
- **Exact `p2_bool_adj_a27` total:** `1+7+7+7+6+14+11+2 = 55 g/pair`; `9,077,990,211,383,721,984*55 + 8,857,595,304,619,278,336 + 40,576,000,000,000,000*55 = 510,378,736,930,723,987,456 g/macro`.

[LEDGER-CITE:NETLIST_A3E] **9. `p2_bool_a3e_3x2` (`R40_G_MACRO = 191826191697709` x `940,016,584,000,000,000,000` g/macro = `634,000,000,000,000` x `1,482,676` g, Literal-Bank `A3E_SEL = 0`):**
|Subcircuit (`a27_find_draws` `A3E_D20_3` + literal-bank `a27_find_cores_ch0..8` `A3E_C27_2`, 9-bank C KAT)|Exact 2-Input Gate Formula|Gates|
|---|---|---:|
|`A3E_D20_3` 20-bit draw eq over `16,384` draws (`20 XOR + 19 AND [39 g/draw]`)|`16,384 * 39`|`638,976`|
|`A3E_D20_3` 3-slot priority encoder (`5 AND + 3 OR [8 g/draw]`)|`16,384 * 8`|`131,072`|
|`A3E_D20_3` 14-bit draw index OR-reduction (`3 * 14 * 8,191`)|`344,022` OR (`D20_3 = 1,114,070`)|`344,022`|
|Literal-bank chunk routing `run_chunk_ch{0..8}` -> `a27_find_cores_ch{0..8}` (`A3E_SEL = 0`)|compile-time literal bank address (`0 g`)|`0`|
|`A3E_C27_2` 27-bit core eq over `4,096` chunk cores (`27 XOR + 26 AND [53 g/core]`)|`4,096 * 53`|`217,088`|
|`A3E_C27_2` 2-slot priority encoder (`3 AND + 2 OR [5 g/core]`)|`4,096 * 5`|`20,480`|
|`A3E_C27_2` 12-bit core index OR-reduction (`2 * 12 * 2,047`)|`49,128` OR|`49,128`|
|`A3E_C27_2` 5-bit `hi5` capture (`2 * 5 * (4,096 AND + 4,095 OR)`)|`81,910` (`C27_2 = 368,606`)|`81,910`|
|**Total `p2_bool_a3e_3x2`**|`634,000,000,000,000 * (1114070 + 368606)`|`940,016,584,000,000,000,000`|
- **Exact `p2_bool_a3e_3x2` total:** `638976+131072+344022+0+217088+20480+49128+81910 = 1,482,676 g/call`; `634,000,000,000,000 * 1482676 = 940,016,584,000,000,000,000 g/macro`.

[LEDGER-CITE:NETLIST_P1_CTRL] **10. `p1_ctrl_wb_frame_direct` (`P1_G_WIN = 1404030288781438735719` x `268,560,373,119,939` g/win + `N_P1_SUP = 319239528` x `36,206,245,650,412,500,000,000,000` g/sup, Class-77 callee-disjoint universal frames):**
|Component Term (`3*dc + 3*wb + sum_f [3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f]`, Table 3)|Exact Multiplier x Unit|Gates|
|---|---|---:|
|Hot `D1*` branch/cap control-decode (`dc`)|`3 * 20,244,462,567,424`|`60,733,387,702,272`|
|`D0` + `ChaCha20` + `D2..D3` per-win control-decode (`dc`)|`3 * 322,615,265,536`|`967,845,796,608`|
|Hot `D1*` guarded write-enable (`wb`)|`3 * 65,131,434,213,376`|`195,394,302,640,128`|
|`D0` + `ChaCha20` + `D2..D3` per-win write-enable (`wb`)|`3 * 1,156,683,255,136`|`3,470,049,765,408`|
|`krey32_init_val` + `chacha20_ctr_block` universal call-mux (P1 only; Class-77 disjoint)|exact `Table 3.2C` sum|`183,861,510,144`|
|`lazy_eval_full32_to_ctx` + `eq13_hi20_dfs` + `eq13_hi20_suffix` universal call-mux|exact `Table 3.2C` sum|`7,265,876,705,280`|
|`on_f13_root` + `extract_f12_bitslice` + `close_f12_inner` + `phase1_run_window` universal call-mux|exact `Table 3.2C` sum|`545,049,000,099`|
|Phase-1 super-window `D5..D8` (`N_P1_SUP = 319239528`): `3*dc + 3*wb` (`4,934,230,292,490,000,000,000,000`) + `s3_step_fwd`..`verify_phase1_core` call-mux (`31,272,015,357,922,500,000,000,000`)|`319239528 * 36,206,245,650,412,500,000,000,000`|`36,206,245,650,412,500,000,000,000`|
|**Total `p1_ctrl_wb_frame_direct`**|`1404030288781438735719*(3*20567077832960+3*66288117468512+7994787215523) + 319239528*36206245650412500000000000`|`268,560,373,119,939`/win + `36,206,245,650,412,500,000,000,000`/sup|
- **Exact `p1_ctrl_wb_frame_direct` total:** `1404030288781438735719 * (61,701,233,498,880 + 198,864,352,405,536 + 7,994,787,215,523 = 268,560,373,119,939) + 319239528 * (423,680,528,394,000,000,000,000 + 4,510,549,764,096,000,000,000,000 + 31,272,015,357,922,500,000,000,000 = 36,206,245,650,412,500,000,000,000) = 388,625,362,998,928,630,652,800,043,710,401,141 g`.

[LEDGER-CITE:NETLIST_P2_CTRL] **11. `p2_ctrl_wb_frame_direct` (`R40_G_MACRO = 191826191697709` x `613,928,491,514,012,387,358` g/macro + `N_P2_SUP = 2976` x `501,757,398,770,400,000,000,000,000,000` g/sup, excluding `compress40_reg` charged once as `target_compressions` — Class 77 & 78 disjoint!):**
|Component Term (`3*dc + 3*wb + sum_f [3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f]`, Table 4, excl. `compress40_reg`)|Exact Multiplier x Unit|Gates|
|---|---|---:|
|`A3a/A3c/A3d` loop & adj-scan control-decode (`dc`)|`3 * 12,309,604,418,998,763,520`|`36,928,813,256,996,290,560`|
|`A1/A2/A3e/A4` per-macro control-decode (`dc`, excluding `compress40_reg`, charged once as `target_compressions`)|`3 * 1,076,869,612,984,305,546`|`3,230,608,838,952,916,638`|
|`A3a/A3c` guarded write-enable (`wb`)|`3 * 162,961,485,879,006,199,808`|`488,884,457,637,018,599,424`|
|`A1/A2/A3e/A4` per-macro write-enable (`wb`, strictly excluding the 65 conditional recovery output stores in `p2_out_w_stores_direct` and excluding `compress40_reg`)|`3 * 16,641,537,790,327,861,504`|`49,924,613,370,983,584,512`|
|`run_chunk_ch0`..`ch8` + `find_next_a27_hit` + `copy_draw_3072` + `oddeven_*` universal frames|exact `Table 4.2C` sum|`4,320,152,692,075,782,144`|
|`a27_find_draws` + `a27_find_cores_ch0`..`a27_find_cores_ch8` + `a27_verify_pair` + `a27_check_draw_vs_2cores` frames|exact `Table 4.2C` sum|`21,968,100,000,000,000,000`|
|`sel8_u32` (`A32` + `A48` + `A4`) + `run_batch_p2` + `run_subwindow_p2` + `reconstruct_*` + `sha256_*` frames|exact `Table 4.2C` sum|`8,671,745,717,985,214,080`|
|Phase-2 super-macro `A4_sup` (`N_P2_SUP = 2976`): `3*dc + 3*wb` (`495,377,642,035,800,000,000,000,000,000`) + reconstruction helper frames (`6,379,756,734,600,000,000,000,000,000`)|`2976 * 501,757,398,770,400,000,000,000,000,000`|`501,757,398,770,400,000,000,000,000,000`|
|**Total `p2_ctrl_wb_frame_direct`**|`191826191697709*(3*13386474031983069066+3*179603023669334061312+34959998410060996224) + 2976*501757398770400000000000000000`|`613,928,491,514,012,387,358`/macro + `501,757,398,770,400,000,000,000,000,000`/sup|
- **Exact `p2_ctrl_wb_frame_direct` total:** `191826191697709 * (40,159,422,095,949,207,198 + 538,809,071,008,002,183,936 + 34,959,998,410,060,996,224 = 613,928,491,514,012,387,358) + 2976 * (18,055,411,891,800,000,000,000,000,000 + 477,322,230,144,000,000,000,000,000,000 + 6,379,756,734,600,000,000,000,000,000 = 501,757,398,770,400,000,000,000,000,000) = 127,009,473,378,375,543,135,188,003,176,232,700 g`.

[LEDGER-CITE:NETLIST_TOP] **12. `top_level_dispatcher` (`count = 1`, once per attack = `379,474,955,321` g, Class-77 disjoint):**
|Lowered Top-Level Operation (`r40_ch35_attack(coin0..coin7)` + one-time padded global sort)|Exact 2-Input Gate Formula|Gates|
|---|---|---:|
|Latch 256-bit fresh uniform input coins `g_coin0..g_coin7 = (coin0..coin7)`|`3 * 256` write-enable mux (`0 g` wire taps)|`768`|
|`g_r40_found = 0u`, `g_ncores = 0u`, startup ok-guards (`preprocess` + `bind`: `135 g`), `phase1_collect_routeB_cores` & `phase2_online_p2` frames + guard|`96 + 96 + 135 + 99 + 63 + 3 + 96 + 99`|`687`|
|`phase1_collect_routeB_cores` init (`hi=0, lo=0`), terminating exit compare, return|`3*128 + 639 + 320`|`1,343`|
|`phase2_online_p2` init (`mi_hi=0, mi_lo=0`), terminating exit compare, return|`3*128 + 639 + 99`|`1,122`|
|`phase1_sort_cores_global_asc` one-time control-decode (`dc`)|`3 * 15,749,261`|`47,247,783`|
|`phase1_sort_cores_global_asc` one-time write-enable (`wb`)|`3 * 566,362,624`|`1,699,087,872`|
|`ce_core_asc` + `rd_core_pay` one-time sort universal call-mux (Class-77 disjoint)|`8,898,388,758`|`8,898,388,758`|
|`wr_core_slot` + `phase1_sort_cores_global_asc` one-time sort universal call-mux (Class-77 disjoint)|`368,830,226,988`|`368,830,226,988`|
|**Total `top_level_dispatcher`**|`768+687+1343+1122+47247783+1699087872+8898388758+368830226988`|`379,474,955,321`|
- **Exact `top_level_dispatcher` total:** `768 + 687 + 1343 + 1122 + 47247783 + 1699087872 + 8898388758 + 368830226988 = 379,474,955,321 g`.

[LEDGER-CITE:NETLIST_PREPROC] **13. `preprocessing_path_witness_generation` (`count = 1`, once per attack = `2,958,385,640,912` g, Class-97 Zero-Hardcode Route-B Exhibited C99 Constructive Generator `preprocess_select_path_and_witness()` + `bind_preproc_sel()`, ZERO target hex literals, ZERO RAM arrays, enforced `u32` `for`-loop bounds, Class-77/85/87/89/91 clean):**
Decomposed unit prices (all 21 `LOCAL_NOINLINE` preprocessing callees, Class-77 disjoint, universal frame mux included; every executed op covered): `pp_carry_compat=3,618g (2*32 XOR+4*32 AND+2*63 eq=318+3300 mux)`, `pp_popcnt32=3,174g (1*154 sub+4*154 add+5*32 AND=930+2244 mux)`, `pp_msb32=1,071g (5*32 OR+32 XOR=192+879 mux)`, `pp_pow2_dim=23,960g (pp_popcnt32+154 sub+32*285+31*349 mux=pp_popcnt32+20093+693 mux)`, `pp_scatter=28,835g (33*128+32*766 AND/OR/mux=28736+99 mux)`, `pp_carry_path_ref=42,488g (32*128+31*1177+258 XOR/AND/mux=40841+1647 mux)`, `pp_gf_get=6,246g (15*125+16*63+31*96+93 mux=5952+294 mux)`, `pp_gf_set=5,121g (31*63+93+32*96 mux=5118+3 mux)`, `pp_gf_init=3,276g (34*96 mux=3264+12 mux)`, `pp_gf_add=255,887g (32*pp_gf_get+pp_gf_set+49049 XOR/AND/mux+1845 mux)`, `pp_gf_solve=233,778g (32*pp_gf_get+32832 XOR/AND/mux+1074 mux)`, `pp_gf_fixed_u=7,735,390g (33*pp_gf_solve+20704 XOR/OR/mux+12 mux)`, `pp_apply_s0_poly=27,305g (33*128+32*700 XOR/s0/mux=26624+681 mux)`, `pp_signed_pat=39,026g (33*128+32*1039 adder/mux=37472+1554 mux)`, `pp_build_sheet=15,928,649g (2*pp_carry_compat+pp_gf_init+62*pp_gf_add+45316 XOR/AND/mux+7827 mux)`, `pp_build_both=23,867,383g (3*pp_carry_compat+pp_gf_init+93*pp_gf_add+53347 XOR/AND/mux+2415 mux)`, `pp_sheet_cnt=15,982,263g (pp_apply_s0_poly+pp_build_sheet+pp_pow2_dim+318 mux+2031 mux)`, `pp_carry_union_e3=402,207,801g (25*pp_carry_path_ref+25*pp_sheet_cnt+25*532+31*73*696 mux+678 mux)`, `pp_carry_union_y4=4,135,090,353g (257*pp_carry_path_ref+257*pp_sheet_cnt+257*532+31*769*696 mux+678 mux)`, `pp_sheet_union_2c=1,005,061,995g (63*pp_build_sheet+63*pp_pow2_dim+47529 XOR/mux+99 mux)`, `pp_try_k6=257,600g (pp_gf_add+64 AND+315 neq+128 S1+64 XOR+564 ds0+564 ds1+12 mux=+1713)`, `s0_col_step=272,527g (32*512 XOR/mux+pp_gf_add+256 mux)`, `s2b_q9_step=31,903,952g (pp_signed_pat+2*pp_build_sheet+2*pp_popcnt32+1280 mux)`.
|Exhibited Zero-Hardcode Constructive Generator Stage (`preprocess_select_path_and_witness` + `bind_preproc_sel`)|Exact Decomposed Lowering Formula|Count * Per-Iter|Gates|
|---|---|---:|---:|
|Stage `S0` (`for (tr<32)`): derive exact `GF(2)^32` `s0^-1` poly `im_s0`|`32*(pp_gf_init+32*s0_col_step+pp_gf_solve+s0_ctl(512))+832`|`32 * 8,958,430 + 832`|`286,670,592`|
|Stage `S1`: closed-form `b=31` `CORE`/`2q-SG`/8 `IMG` + `dw15/dw14/dw11/x12/x14`|`1*(2*pp_msb32+pp_apply_s0_poly+s1_alu(4928))`|`1 * 34,375`|`34,375`|
|Stage `S2a` (`for (q10<512)`): top-2 `dw10` maximizing `<=3`-carry `|F_11|`|`512*(pp_signed_pat+pp_carry_compat+pp_build_both+pp_carry_union_e3+pp_popcnt32+s2a_ctl(1600))+832`|`512 * 426,122,602 + 832`|`218,174,773,056`|
|Stage `S2b` (`for (c_i<2)` x `q9<128` + `y`-side `<=4`-carry `|F_10|` + 16b shift-add `prod_c`): select `(dw10,dw9)`|`2*(128*s2b_q9_step+pp_carry_union_y4+s2b_ctl(17376))+832`|`2 * 8,218,813,585 + 832`|`16,437,628,002`|
|Stage `S3a` (`m<32,768` submasks + `<=20` `q<1024` `x13/y13` checks)|`32768*(pp_scatter+pp_apply_s0_poly+2*pp_popcnt32+s3a_o(1024))+40960*(pp_signed_pat+2*pp_carry_compat+pp_build_sheet+pp_build_both+s3a_i(512))+832`|`32,768 * 63,512 + 1,631,961,334,592`|`1,634,042,495,808`|
|Stage `S3b` (`for (q13<1024)`): select `dw13, dw4=-dw13` (`t=29 & t=16`)|`1024*(pp_signed_pat+pp_carry_compat+pp_build_both+2*pp_popcnt32+s3b_ctl(1280))+832`|`1,024 * 23,917,655 + 832`|`24,491,679,552`|
|Stage `S3c` (`for (q12<1024)`): select `dw12` maximizing `(|F_13|, dim4,|F_12|)`|`1024*(pp_signed_pat+2*pp_carry_compat+3*pp_popcnt32+2*pp_build_sheet+pp_pow2_dim+pp_sheet_union_2c+pp_msb32+s3c_ctl(1600))+832`|`1,024 * 1,037,001,708 + 832`|`1,061,889,749,824`|
|Stage `S3d` (`64` RREF checks + 2 base): extract exact `F13_BR0..2` & `F12` masks|`64*(pp_build_sheet+pp_gf_fixed_u+s3d_ctl(512))+2*(pp_build_sheet+pp_gf_fixed_u)+832`|`64 * 23,664,551 + 47,328,910`|`1,561,860,174`|
|Stage `S4` (`w=1,2,3` = `5,488` probes): derive `k6` `S1`-invariant basis + `25b-CG`|`5488*(pp_try_k6)+pp_build_both+pp_gf_solve+pp_gf_init+2*pp_msb32+4096`|`5,488 * 257,600 + 24,110,675`|`1,437,819,475`|
|Stage `S5a` (`for (t<8192)`): derive `w14_l, w4_ref, w16_ref` (`A16_M=0, E16_M=IV3`)|`8192*(w16_probe(2408))+pp_build_both+pp_build_sheet+2*pp_gf_solve+832`|`8,192 * 2,408 + 40,264,420`|`59,990,756`|
|Stage `S5b` (`for (cid<256)`): `S_17->r=17` ring + `k6` verify & `preprocess_select_path_and_witness` call-frame (`99 g`)|`256*(ring_vfy(11438))+s5b_fin(2400)+pp_entry(99)`|`256 * 11,438 + 2,499`|`2,930,627`|
|Stage `bind` (`bind_preproc_sel()`): zero-hex `unpack_outer_148b` wiring check + `68` scalar latches + `bind_preproc_sel` call-frame (`99 g`)|`1*(bind_latch(8572)+bind_fr(99))`|`1 * 8,671`|`8,671`|
|**Total `preprocessing_path_witness_generation`**|`S0+S1+S2a+S2b+S3a+S3b+S3c+S3d+S4+S5a+S5b+bind`|—|`2,958,385,640,912`|
- **Exact `preprocessing_path_witness_generation` total:** `286,670,592 + 34,375 + 218,174,773,056 + 16,437,628,002 + 1,634,042,495,808 + 24,491,679,552 + 1,061,889,749,824 + 1,561,860,174 + 1,437,819,475 + 59,990,756 + 2,930,627 + 8,671 = 2,958,385,640,912 g` (all 21 `LOCAL_NOINLINE` preprocessing callees explicitly itemized and Class-77 disjoint; counted inside `preprocessing_log2` and `B_total`).

[LEDGER-CITE:NETLIST_OUT_STORES] **14. `p2_out_w_stores_direct` (`R40_G_MACRO = 191826191697709` x `7,488,000,000` g/macro = `CAP_G1_MACRO * 6,240 g`, Class-94 conditional recovery output buffer stores — strictly excluded from `p2_ctrl_wb_frame_direct` #11):**
|Conditional Recovery Output Store (`reconstruct_and_confirm_core`, 65 fixed-destination stores per confirmation)|Exact 2-Input Write-Enable Gate Formula (`3 g/bit` 2:1 MUX)|Gates / Call|
|---|---|---:|
|`g_r40_out_m0[128]` (`32` aligned 32-bit big-endian words = 4 elements per aligned 32-bit word via `store_out_m0_u32`: `b0.w[0..15]` + `ml.w[0..15]`)|`32 * 32 = 1,024` write-enable bits x `3 g` (`1,024` 2:1 MUX2)|`3,072`|
|`g_r40_out_m1[128]` (`32` aligned 32-bit big-endian words = 4 elements per aligned 32-bit word via `store_out_m1_u32`: `b0.w[0..15]` + `mr.w[0..15]`)|`32 * 32 = 1,024` write-enable bits x `3 g` (`1,024` 2:1 MUX2)|`3,072`|
|`g_r40_found = 1u` (`1` scalar `u32` flag latch)|`32` write-enable bits x `3 g` (`32` 2:1 MUX2)|`96`|
|**Total `p2_out_w_stores_direct`**|`1,200,000 * (3072 + 3072 + 96 = 6,240 g)` per macro x `R40_G_MACRO = 191826191697709`|`7,488,000,000`/macro|
- **Exact `p2_out_w_stores_direct` total:** `3,072 + 3,072 + 96 = 6,240 g/call`; `191826191697709 * (1,200,000 * 6,240 = 7,488,000,000) = 1,530,904,076,400,067,200,000,000 g`.

---

## 5. Paid `H4 = 95.115978 b` (`+1.500000 b` Margin, Named Powered Full-Width Studies & 4-Seed 6-Disjoint-Shard Audit), `288`-Core `2q-SG` Panel (`H3/H5/H6/H9/H10`), Whole-Unit `B_det` Cap Proofs (`H7/H8`) & Sensitivity

### 5.1 Declared Factorization & Transfer Heuristic `H4 = 95.115978 b` (`rho_eff >= 0.406126` Paid `+1.300000 b` + `+0.200000 b` Reserve)

For charged links `j in {12, 11, 10}`, `rho_j = mu_prod,j / mu_Q,j`, and `rho_eff = prod_j min(1, rho_j)`. We declare **`rho_eff >= 0.406126`** and pay **`+1.300000 b`** plus `+0.200000 b` reserve (**`+1.500000 b` PAID inside `P1_G_WIN`** -> **`H4 = 95.115978 b`** exact, `p_win = 1 - (1 - 2^(-95.115978))^(2^40) = 2.561164e-17`, `lambda = P1_G_WIN * p_win = 35959.5177`, `bonf10_beta16_1f = 0.407443`, extra `+0.0823 b` fixed-program cushion -> **`+1.5823 b` total `H4` margin above EB99**, tolerating `rho_eff ~ 0.3599`).

| Sequential Full-32-Bit Link | Charged (b) | Exact Marginal / Participant-Run Receipt |
|---|---:|---|
| `1. F_13(32b)` | `18.790547` | Exact `9,472/2^32` (`18.790547 b`, 3 sheets). |
| `2. F_12(32b) \| F_13(32b)` (`CAP_I12=32`) | `16.221700` | `1B` harness (`efeee410c49d`): `14,716` (`16.0523 b` pt, `n_eff=1,506.9`), **`EB99=16.221700 b`**. Stage A (`2^43`): `304/19,055,263 = 1.0671x`. |
| `3. F_11(32b) \| F_12(32b)` (`CAP_I11=64`) | `10.938600` | `100M` harness (`86e78e4df005`): `54,678` (`10.8368 b` pt, `n_eff=3,688.6`), **`EB99=10.938600 b`**. A2-Joint (`2^36`): `lo4 1.0034`, `full32 1.0652 (0.7863)`. A2-FullF13 (`2^42`): `lo4 0.8301 (0.6735)`, `full32 0.7854/0.8953`. |
| `4. F_10(32b) \| F_11(32b)` (`CAP_I10=64`) | `15.159200` | `1B` harness (`86e78e4df005`): `30,474` (`15.0021 b` pt, `n_eff=1,778.7`), **`EB99=15.159200 b`**. A2-Joint `lo4..lo16`: `0.9595->0.8853->0.7902->0.8124 (LCB99 0.6463)`. |
| `5. Stage-3 Multi-Root (cap=32, B_TUP=64)` | `0.501692` | Cohort-B (`N_B=40,000`, `10` shards, `015d4084ce62`/`1b41fb637d7f`): `31,665/40,000 = 0.791625` (`0.33711 b`, `n_eff=1121.7`), **`EB97.5=0.501692 b`** (`0/116,342` ovf; Bernoulli `3,016/40,000`, `CP95=3.7712 b`). |
| `6. R5 (w6)` / `7. F_6(32b)` | `0.000000` / `32.004239` | Exact `Z_{2^32}` partition (`0` clip) + Axis-B (`399.9M` `R5` roots, `alpha=0.025` UCL `32.004239 b`). |
| `8. Paid Transfer + Reserve -> Total` | **`1.300000 + 0.200000 -> 95.115978`** | **`93.615978 + 0.200000 + 1.300000 = 95.115978 b` exact (`lam_LCB = 35959.5177`).** |

#### 5.1.1 Named Powered `H4` Floor Studies, 4-Seed 6-Disjoint-Shard Full-32b `F_10 | F_11` Audit & Explicit Statistical Scope (`F-CRYPTO-05`)
- **Named Powered Supporting Studies & Why the Sparse `344`-Hit Diagnostic Is NOT the Floor's Source:** The declared collective floor `rho_eff >= 0.406126` (`+1.500000 b` paid + `+0.0823 b` fixed cushion) is grounded in four named own-route production-vs-constructed studies — **(1) Own-Route Stage A (`N = 2^43`**, `32 x 2^38` disjoint windows, seed `0xcecafb6e2afe21a8`, `32/32` CPU-verified `verify_bad=0`: `304/19,055,263 = 1.0671x` point, mean `9.50`, var `106.90`, `Var/mu = 11.25x`), **(2) Confirmatory Stage A2-Joint (`N = 2^36`**, `32 x 2^31` windows, seed `0x27f88fe942ada8b1`, `10/10` CPU replay `verify_bad=0`: `F_11|F_12` `lo4 1.0034 -> lo8 0.9736 -> lo12 0.9848 -> lo16 1.0096 -> full32 1.0652 [115,534 hits, LCB99=0.7863]`; `F_10|F_11` `lo4 0.9595 [LCB99 0.8876] -> lo8 0.8853 [0.8165] -> lo12 0.7902 [0.6726] -> lo16 0.8124 [0.6463]`), **(3) Confirmatory Stage A2-FullF13 (`N = 2^42`**, `100%` full-32b `F_13`, seed `0x0587ccaffdf00705`, `n_f13=9,531,956, n_f12=952,942, n_f11_c64=104,572`: `F_11|F_12` `lo4 0.8301 [LCB99 0.6735]` / seed-matched `0.8500 [0.6890]`, `full32 0.7854/0.8953`; combined `FullF13 x Joint lo16` point `0.6744`, `LCB99 ~ 0.435 > 0.4061`), and **(4) Multi-Seed Full-32b `F_10 | F_11` 4-Seed 6-Disjoint-Shard Audit** below. The sparse `344`-hit (`17/32`-window, `Kish n_eff = 11.405`) `A2-Joint` `full32` diagnostic (`rho = 0.469571 +- 0.120745`, `LCB99 = 0.173405`) is an underpowered sparse tail diagnostic (fewer than 18 positive windows) and is **NOT** the source of the `0.406126` collective transfer floor; full-width `H4` transfer remains an explicitly declared score-critical premise (`H4-phase1-core`).
- **Explicit Statistical Caveat on Kish `n_eff` & Seed Clustering:** In the 4-seed 6-disjoint-shard full-32b `F_10 | F_11` audit below (explicitly excluding the overlapping `[2^31, 2^36)` interval so all 6 retained shards are strictly disjoint; CPU/GPU parity `verify_bad = 0`), **Kish `n_eff` is strictly a descriptive window-concentration summary and NOT an effective binomial `n` (zero Wilson interval treating Kish `n_eff` as binomial `n` is claimed)**. Because `F_10` hits cluster heavily across seeds and tid intervals (`0` hits on Seeds 1–2 vs `406` on Seed 0 `[2^36, 2^37)`), these finite shards do **not** establish a stationary pooled `0.5` floor — which is why `CH35` conservatively declares `rho_eff >= 0.406126` and pays the full `+1.500000 b` margin inside `P1_G_WIN` (plus `+0.0823 b` fixed cushion).

| Multi-Seed Full-32b `F_10 \| F_11` Audit Shard (4 Seeds, 6 Disjoint Retained) | Tid Range | `F_11` Contexts | Full-32b `F_10` Hits | Hit Wins (`hw`) | Descriptive `Kish n_eff` (NOT binomial `n`) | Status |
|---|---|---:|---:|---:|---:|---|
| Seed 0 (`0x2f16c3f1b53da671`) Shard A | `[0, 2^28)` | `83,944` | `16` | `1` | `1.000` | Retained (CPU/GPU `verify_bad=0`) |
| Seed 0 (`0x2f16c3f1b53da671`) Shard B | `[2^28, 2^31)` | `486,896` | `8` | `1` | `1.000` | Retained (disjoint) |
| Seed 0 (`0x2f16c3f1b53da671`) Overlap | `[2^31, 2^36)` | `12,936,762` | `208` | `10` | `5.349` | **EXCLUDED (overlapping interval)** |
| Seed 0 (`0x2f16c3f1b53da671`) Shard C | `[2^36, 2^37)` | `12,750,452` | `406` | `10` | `2.676` | Retained (disjoint) |
| Seed 1 (`0xb82830cfd59dab5f`) | `[0, 1.342B)` | `534,758` | `0` | `0` | `0.000` | Retained (disjoint) |
| Seed 2 (`0x92d2723c1689f9f2`) | `[0, 1.342B)` | `510,438` | `0` | `0` | `0.000` | Retained (disjoint) |
| Seed 3 (`0x177c15734b078f42`) | `[0, 895M)` | `347,214` | `16` | `1` | `1.000` | Retained (disjoint) |

Axis-B (`R5`-Subspace `F_6`) & 27-Shard Audit (`SHA-256 = e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e`):
| Disjoint Bit Interval | `d_j` | `y_j` | `n_j` | Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `-0.0003 b` | `0.99993` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `-0.0405 b` | `0.98988` |
| `8->12` | `4` | `95,839` | `1,606,866` | `+0.0675 b` | `1.01687` |
| `12->16` | `4` | `5,200` | `95,839` | `+0.2040 b` | `1.05101` |
| `16->18` | `2` | `1,335` | `5,200` | `-0.0383 b` | `0.98084` |
| `18->20` | `2` | `343` | `1,335` | `-0.0394 b` | `0.98028` |
| `20->22` | `2` | `143` | `343` | `-0.7378 b` | `0.63110` |

### 5.2 Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Back-Solving (`verify_binding_path_v1.py`)
Replayed across `256 x 64 = 16,384` standard-IV Block-0 messages on `U2#0` (`16,384/16,384` pass, `self_test_binding_ok = 256/256`; consistency check entering no bound).

### 5.3 Archival `288`-Core `2q-SG` Panel (`H3/H5/H6/H9/H10`), 100% Whole-Unit `B_det` Transfer-Free Cap Proofs (`H7/H8`) & Unified Sensitivity
1. **Archival `288`-Core `2q-SG` Panel (`96 U0 + 96 U1 + 96 U2`, `SHA-256 92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0`; the panel replay is a provenance check only and no holdout is claimed or inferred from it.):** Enumerated under one deterministic rule across `42` disjoint sequential shards (`288` produced, `288` retained, `0` discarded; `r40 = 520,949`, `F_25 = 65,233 = 0.125220`, `non_apm = bad0 = berr = 0`; `U0=24.06861 b, U1=24.07105 b, U2=24.07025 b`, `ANOVA F(2,285)=0.0332`, `TOST90=[-0.01453, +0.01782] b <= 0.10 b`; `R_2q=17.277401x +- 0.58437`, `min(R*p)` gain `+0.2829 b`). Paired two-arm in-sandbox check (`verify_h6_panel_provenance.py` Trials 1..255, enters no bound, `fail=0, nocore=0`): `E8` diff `-0.00025` (`95% CI [-0.00339, +0.00290]`, tol `+-0.01500`); `t8` diff `-0.00049` (`95% CI [-0.01954, +0.01856]`, tol `+-0.02500`).
2. **Distribution-Free 16-Knot Beta-Integral LCB (`H3/H6/H9/H10`, ZERO `H3/H9` independence premise):** Explicit closed-form derivation: per-draw online hit factor `base_hit = (|F_4| * |1q-SG| * 1/8) / 2^128 = (8192 * 202752 * 0.125) / 2^128 = 6.101346063819e-31`, `fac_prod = R40_G_MACRO * K_MACRO * WIN_P2 * base_hit = 2.876322230035e+02`, per-core online hit probability `g_i = 1 - exp(-fac_prod * R_2q_i * p_2q_i)`, order-statistic Beta-Integral lower bound `q_LCB = sum_k q_k * (g_(k) - g_(k-1)) = 1.551271871732e-05` over knots `[1, 3, 7, 14, 24, 38, 56, 78, 104, 132, 160, 188, 214, 238, 258, 272]` at `alpha = 0.01/10`, and **`bonf10_beta16_1f = 1 - exp(-lam_LCB * q_LCB) - 5e-5 = 0.407443 >> 0.39`** (pre-deduction `0.407493` minus `5e-5`; `beta16_99 = 0.410472`, `Strat10 = 0.390099`, `U2_10 = 0.394089`, `1-knot OS1 = 0.371808`, `Pearson r = -0.061215` [`L99=-0.196503`], Cauchy-Schwarz `r = -1 = 0.423603` — ALL strictly `> 0.39`).
3. **100% Transfer-Free Whole-Unit `B_det` Cap Theorem (ZERO CP99 Transfer, ZERO Palm Transfer, ZERO Tier-2 Unconditional Whole-Window Markov!):**
   - **Generic Whole-Unit `B_det` Lemma + Exact First-Hit Conditioning:** Every cap `C` in Phase 1 and Phase 2 enforces ZERO per-outer / per-subwindow truncation (so comparison cannot fire on a single hitting unit's deterministic worst-case `B_det`) and explicitly reserves the **entire hitting independent unit's deterministic worst-case maximum `B_det`** (`C_rem = C - B_det`), bounding the independent non-hitting sibling sum `S_sib` over the `N - 1` sibling units via either the Round-86 convexity Chernoff MGF bound `Pr[S_sib >= C_rem] <= exp(-C_rem*t + (mu_sib/B_det)*(exp(t*B_det)-1))` (`t = ln(C_rem/mu_sib)/B_det`) or pairwise-`H1` Chebyshev `Var(S_sib)/(C_rem - mu_sib)^2`. **Exact first-hit conditioning:** Earlier independent units remain independent conditioned on non-hit; each conditional unit mean satisfies `E[Y_j | non-hit] <= E[Y_j]/(1 - m)` (`m <= 2^-55` in Phase 1, `m <= 2^-38` in Phase 2). Applying the bounded-variable MGF/Chebyshev/Markov bound with `mu_cond <= mu/(1 - m)` (and `Var_cond <= B * mu_cond` where variance is used) leaves all numeric cap bounds unchanged at the reported precision.
   - **Phase-1 Whole-Outer `B_det` Table (ALL `B = 1` Independent Outers, Zero Block-of-Outers, Combined Tail `<= 1.43e-13`):**

| Phase-1 Counter (Exact C99 Macro Cap) | Non-Hitting Mean `mu_sib` | Whole-Outer `B_det` | Program Cap `C` | Reserve `C_rem = C - B_det` | Round-86 Convexity Chernoff Tail | Exact Derivation / Census Source |
|---|---:|---:|---:|---:|---|---|
| `nb1` (blk `2^32`) | `3,212,115,747` | `1` | `3,224,371,200` | `3,224,371,199` | `exp(-23349.9)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.747879/tr`, Fano `0.241`) |
| `nb2` (blk `2^32`) | `2,510,730,506` | `1` | `2,532,311,040` | `2,532,311,039` | `exp(-92481.2)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.584575/tr`, Fano `0.397`) |
| `nb3` (blk `2^32`) | `2,034,268,311` | `1` | `2,044,723,200` | `2,044,723,199` | `exp(-26819.9)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.473640/tr`, Fano `0.509`) |
| `nb4` (blk `2^32`) | `1,394,713,319` | `1` | `1,415,577,600` | `1,415,577,599` | `exp(-155287.7)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.324732/tr`, Fano `0.648`) |
| `nb6` (blk `2^32`) | `703,945,140` | `1` | `707,788,800` | `707,788,799` | `exp(-10474.5)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.163900/tr`, Fano `0.741`) |
| `nb12` (blk `2^32`) | `42,739,219` | `1` | `43,253,760` | `43,253,759` | `exp(-3084.9)`, union `<= 0.00e+00` | 67.1M Kreyvium census (`0.009951/tr`, Fano `1.024`) |
| `nlo2` (blk `2^32`) | `12,348,030,976` | `62` | `12,425,625,600` | `12,425,625,538` | `exp(-3924.1)`, union `<= 0.00e+00` | Exact branching `1+1+0.5+0.25+0.125=2.875/tr` (`67.1M` `nlo=7.7185` vs `7.71875`) |
| `nlo1` (blk `2^32`) | `8,455,716,864` | `248` | `8,556,380,160` | `8,556,379,912` | `exp(-2406.5)`, union `<= 0.00e+00` | Exact branching `1+0.5+0.25+0.125+0.0625+0.03125=1.96875/tr` |
| `hi20` (blk `2^32`) | `576,000,000` | `67,584` | `629,145,600` | `629,078,016` | `exp(-35.1)`, union `<= 1.43e-13` | 67.1M Kreyvium census (`0.134110/tr`, max `612<=67,584`, `E[hi20^2]=4.85`) |
| `g_win_f13` | `2.42e+06` | `9,472` | `4,000,000` | `3,990,528` | `exp(-44.6) <= 4.37e-20` | Exact `|F_13|/2^32 * 2^40 = 2,424,832` (`P1_CAP_F13_WIN=4,000,000`) |
| `g_sup_eq12` | `1.67e+17` | `9,472` | `170,000,000,000,000,000` | `169,999,999,999,990,528` | `exp(-3566970717.3) <= 0.00e+00` | Algebraic `<= |F_13|/2^32 * 2^-6 * 2^82 = 1.666e17` (`P1_SUP_EQ12=1.70e17`) |
| `g_win_f12` | `37` | `303,104` | `1,500,000` | `1,196,896` | `exp(-37.1) <= 8.06e-17` | Exact marginal `|F_13|*|F_12|/2^64 * 2^40 = 37.0` (`P1_CAP_F12_BW=1,500,000`) |
| `g_sup_ext11` | `3.99e+11` | `303,104` | `40,000,000,000,000` | `39,999,999,696,896` | `exp(-477410724.9) <= 0.00e+00` | Algebraic `E[f12]*0.002452 * 2^82 = 3.99e11` (`P1_SUP_EXT11=4.0e13`) |
| `g_sup_bw_eq10` | `9.47e+10` | `19,398,656` | `15,000,000,000,000` | `14,999,980,601,344` | `exp(-3147896.7) <= 0.00e+00` | Exact `|F_13|*|F_12|*|F_11|/2^96 * 2^82 = 9.47e10` (`P1_SUP_BW_EQ10=1.5e13`) |
| `g_sup_eq10` | `1.4e+08` | `19,398,656` | `250,000,000,000` | `249,980,601,344` | `exp(-83597.4) <= 0.00e+00` | Algebraic `E[bw10]*0.001479 * 2^82 = 1.40e8` (`P1_SUP_EQ10=2.5e11`) |
| `g_sup_s3_calls` | `3.23e+09` | `1,312,280,281,088` | `100,000,000,000,000` | `98,687,719,718,912` | `exp(-701.5) <= 0.00e+00` | Algebraic `<= 1,057 * E[f10] * 2^82 = 3.23e9` (`P1_SUP_S3_CALLS=1.0e14`) |
| `g_sup_cheq2` | `1.96e+08` | `79,456,894,976` | `10,000,000,000,000` | `9,920,543,105,024` | `exp(-1227.9) <= 0.00e+00` | Algebraic `<= 64 * E[f10] * 2^82 = 1.96e8` (`P1_SUP_CHEQ2=1.0e13`) |
| `g_sup_r5` | `1.96e+08` | `79,456,894,976` | `4,000,000,000,000` | `3,920,543,105,024` | `exp(-439.4) <= 1.42e-191` | Algebraic `<= 64 * E[f10] * 2^82 = 1.96e8` (`P1_SUP_R5=4.0e12`) |

   - **Phase-2 Whole-Subwindow `B_det_sw` & Exact Campbell Compound-Poisson Laplace Theorem (`H7/H10`):**
     1. *Deterministic Disjointness:* `dedup_check_blk8_57` enforces pairwise-distinct 57-bit keys across all `36,864` cores (`birthday <= 4.715e-09`) and `reconstruct_and_confirm_core` verifies full 64-bit `cv1.w[0..1] == (rc.A0, rc.B0)`, so single-draw winning sets satisfy `W_i cap W_j = empty` deterministically.
     2. *Whole-Subwindow `B_det_sw` Caps (`K_MACRO = 2^45`, `1` hitting `sw*` reserved on EVERY cap):* Because `g_mrg_k` is sorted ascending, each distinct draw triggers at most `1` adjacency hit per chunk -> `B_det_a27_sw = 4*9*3,072 = 110,592`, `B_det_a32_sw = B_det_a48_sw = 6*110,592 = 663,552`, and by 57-bit uniqueness `B_det_g1_sw = 65,536` exact. Under pairwise `H1` via Chebyshev with `C_rem = C - B_det_sw`: `R40_CAP_A27_MACRO = 634T` (`mu = 632.2T`, `<= 1.366e-09`), `R40_CAP_A32_MACRO = 19.82T` (`mu = 19.76T`, `<= 2.390e-08`), `R40_CAP_A48_MACRO = 320M` (`mu = 301.5M`, `<= 1.005e-06`), `R40_CAP_G1_MACRO = 1,200,000` (`mu = 589,824`, `<= 1.990e-06`). For the `2^36`-macro super-macro reconstruction guards `P2_SUP_RECON_*` (`e12=4e17, f12=3.5e18, e11=3.5e18, b10=1.2e19, e10=3.5e18, s3c=1.1e19, ch2=8e18, r5=2.5e18`), reserving `B_det_sw = 65,536 * B_det_outer` (`B_det_s3c_sw = 8.60e16`, `B_det_r5_sw = 5.21e15`) and declaring fixed-bank mean upper bounds `bar_w_f12<=50, bar_w_s3<=100, bar_w_r5<=30` in `H7`, independent-subwindow Round-86 convexity Chernoff gives `exp(-45.9)` (S3) and `exp(-98.7)` (R5), sum `<= 1.13e-20`.
     3. *Recovery & Quantile-Merge Peeling:* 3-wise `H1` 3rd factorial-moment Markov for 20-bit 3-slot draw overwrite: `C(16383,3)*2^-60 = 6.356e-07`; 2-wise `H1` 2nd factorial-moment Markov for 27-bit 2-slot chunk shadowing: `C(4095,2)*2^-54 = 4.653e-10`; 12-wise within-batch `H1` 12th-moment Markov (`mu_12 < 10395*v^6`) + independent-core Bernstein (`H10`) for `C=9, W_d=3,072, pad >= 617.8` quantile merge: `<= 8.730e-06`. Combined `eps_dyn = 1.239e-05` (`dyn_peel = 4.556e-06`), `shd_peel = 3.146e-10`, `d_TV_H10 = tv_lecam [9.210e-13] + bday57 [4.715e-09] + P(Pois>36864) [1.000e-06] = 1.005e-06`, total peeled loss **`5.561e-06`** (unpeeled `1.339e-05`) **`<< EPS_CAP_TOTAL = 5.00e-5`**.

4. **Unified Sensitivity & Re-Pricing Table (Paid `+1.500000 b` `H4` + `+0.0823 b` Fixed Cushion = `+1.5823 b` Above EB99; Phase-2 Cushion `+0.0823 b` / `-5.54%`):**

| Perturbed Heuristic & Shift | Fixed-Bound `bonf10_beta16_1f` (`>= 0.39`?) | Re-Priced (Single-Phase) | Re-Priced (Whole) |
|---|---:|---:|---:|
| `H4 / H10` (extra `+0.00 b` beyond paid `+1.50 b`, `H4_eff=95.12 b`) | `0.407443` (PASS) | `108.9129 b` (P1) | `108.9129 b` |
| `H4 / H10` (extra `+0.10 b` beyond paid `+1.50 b`, `H4_eff=95.22 b`) | `0.386307` (**BELOW 0.39**) | `108.9213 b` (P1) | `108.9306 b` |
| `H4 / H10` (extra `+0.15 b` beyond paid `+1.50 b`, `H4_eff=95.27 b`) | `0.376014` (**BELOW 0.39**) | `108.9452 b` (P1) | `108.9806 b` |
| `H4 / H10` (extra `+0.20 b` beyond paid `+1.50 b`, `H4_eff=95.32 b`) | `0.365908` (**BELOW 0.39**) | `108.9695 b` (P1) | `109.0306 b` |
| `H4 / H10` (extra `+0.30 b` beyond paid `+1.50 b`, `H4_eff=95.42 b`) | `0.346263` (**BELOW 0.39**) | `109.0196 b` (P1) | `109.1306 b` |
| `H4 / H10` (extra `+0.50 b` beyond paid `+1.50 b`, `H4_eff=95.62 b`) | `0.309281` (**BELOW 0.39**) | `109.1248 b` (P1) | `109.3306 b` |
| `H4 / H10` (extra `+1.00 b` beyond paid `+1.50 b`, `H4_eff=96.12 b`) | `0.230205` (**BELOW 0.39**) | `109.4176 b` (P1) | `109.8306 b` |
| `H1/H2/H3/H5/H9` (`+0.1000 b`, `-6.70%`) | `0.386307` (**BELOW 0.39**) | `108.9223 b` (P2) | `108.9306 b` |
| `H1/H2/H3/H5/H9` (`+0.1500 b`, `-9.87%`) | `0.376014` (**BELOW 0.39**) | `108.9491 b` (P2) | `108.9806 b` |
| `H1/H2/H3/H5/H9` (`+0.2000 b`, `-12.94%`) | `0.365908` (**BELOW 0.39**) | `108.9764 b` (P2) | `109.0306 b` |
| `H1/H2/H3/H5/H9` (`+0.3000 b`, `-18.77%`) | `0.346263` (**BELOW 0.39**) | `109.0321 b` (P2) | `109.1306 b` |
| `H1/H2/H3/H5/H9` (`+0.5000 b`, `-29.29%`) | `0.309281` (**BELOW 0.39**) | `109.1488 b` (P2) | `109.3306 b` |
| `H1/H2/H3/H5/H9` (`+1.0000 b`, `-50.00%`) | `0.230205` (**BELOW 0.39**) | `109.4690 b` (P2) | `109.8306 b` |
| `H6` (Strat10 / U2_10 / 1-knot OS1) | `Strat=0.390099, U2=0.394089, OS1=0.371808` (Strat and U2 PASS; the 1-knot OS1 diagnostic sits below 0.39 and is not the declared bound) | `108.9129 b` | `108.9129 b` |
| `H7 / H8` (`10x` cap loss `5e-4` vs `5e-5`; whole-unit `B_det` tail `5.56e-06`) | `0.406993` (PASS; `<0.39` above `0.017493`) | `108.9129 b` | `108.9129 b` |
| `H9` (pinned `W[15]` `R_c=1`, `-4.1108 b`) | `<0.39` (**BELOW 0.39**) | `113.0237 b` (whole-program re-price) | `113.0237 b` |
| `H11` (drop EVERY organizer script) | `0.407443` (PASS, `0.000000 b` shift) | `108.9129 b` | `108.9129 b` |

Raw verbatim `288`-core participant-run archival `R40-SUPER-7 + 25b-CG + 2q-SG` exact FIPS-180-4 panel (`N_0=524288, B=(2048,32,16), denom=549755813888`, `SHA-256 92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0`; compact CSV `i,c,sh,seed_hex,tid,rng_hex,R2,st3,r40,f25,e1,e0`):
```csv
i,c,sh,seed,tid,rng,R2,st3,r40,f25,e1,e0
0,U0,0,2026122640150001,190310,be5d8bdfa9a07c15,17.24975833,113488,1729,214,1535,194
1,U0,0,2026122640150001,421940,5c95059928eaf82a,17.20405224,112297,1753,230,1532,221
2,U0,0,2026122640150001,723492,facc7f52a835743f,16.4766858,110885,1772,209,1535,237
3,U0,0,2026122640150001,741345,9903f90c277ff054,17.08155777,117802,1856,202,1555,301
4,U0,0,2026122640150001,754498,373b72c5a6ca6c69,17.63691604,116718,1910,242,1690,220
5,U0,0,2026122640150001,999730,d572ec7f2614e87e,16.39174953,110659,1646,210,1418,228
6,U0,1,2026122740150001,124922,73aa6638a55f6493,18.14094066,115104,1830,217,1570,260
7,U0,1,2026122740150001,152223,11e1dff224a9e0a8,16.55147175,113878,1733,218,1483,250
8,U0,1,2026122740150001,215135,b01959aba3f45cbd,18.45351957,115862,1765,217,1512,253
9,U0,1,2026122740150001,722071,4e50d365233ed8d2,18.21056266,113404,1809,238,1563,246
10,U0,1,2026122740150001,910782,ec884d1ea28954e7,18.21997317,121340,1880,252,1637,243
11,U0,1,2026122740150001,1443612,8abfc6d821d3d0fc,17.57088463,116612,1816,266,1582,234
12,U0,2,2026122840150001,86550,28f74091a11e4d11,16.68569484,117024,1790,216,1561,229
13,U0,2,2026122840150001,140534,c72eba4b2068c926,16.41660748,114893,1766,226,1513,253
14,U0,2,2026122840150001,148281,656634049fb3453b,16.77615017,118793,1847,253,1630,217
15,U0,2,2026122840150001,526973,039dadbe1efdc150,17.39654356,111925,1737,226,1530,207
16,U0,2,2026122840150001,605567,a1d527779e483d65,17.08911379,122049,1948,240,1696,252
17,U0,2,2026122840150001,1082086,400ca1311d92b97a,17.87886679,114829,1771,241,1557,214
18,U0,3,2026122940150001,22973,de441aea9cdd358f,17.39961135,112918,1795,200,1522,273
19,U0,3,2026122940150001,72775,7c7b94a41c27b1a4,18.37805792,118646,1819,214,1567,252
20,U0,3,2026122940150001,75956,1ab30e5d9b722db9,17.63988518,118516,1870,243,1635,235
21,U0,3,2026122940150001,112426,b8ea88171abca9ce,17.06526199,115988,1782,225,1528,254
22,U0,3,2026122940150001,152701,572201d09a0725e3,16.56535571,116413,1852,214,1638,214
23,U0,3,2026122940150001,197820,f5597b8a1951a1f8,16.57261087,119410,1918,231,1693,225
24,U0,4,2026122a40150001,239597,9390f543989c1e0d,18.37563131,112897,1767,231,1536,231
25,U0,4,2026122a40150001,382919,31c86efd17e69a22,18.54896622,117441,1866,247,1616,250
26,U0,4,2026122a40150001,412845,cfffe8b697311637,16.77325008,119024,1862,222,1633,229
27,U0,4,2026122a40150001,423536,6e376270167b924c,17.19929766,114706,1785,202,1536,249
28,U0,4,2026122a40150001,424286,0c6edc2995c60e61,16.49583728,116799,1821,209,1581,240
29,U0,4,2026122a40150001,650308,aaa655e315108a76,18.45048138,115046,1781,201,1520,261
30,U0,5,2026122b40150001,15954,48ddcf9c945b068b,17.36955492,111854,1831,231,1577,254
31,U0,5,2026122b40150001,107936,e715495613a582a0,16.53404159,112480,1696,238,1435,261
32,U0,5,2026122b40150001,438994,854cc30f92effeb5,17.55494397,113750,1818,215,1596,222
33,U0,5,2026122b40150001,598633,23843cc9123a7aca,18.25745739,117773,1822,246,1572,250
34,U0,5,2026122b40150001,724618,c1bbb6829184f6df,17.45164536,112185,1662,197,1488,174
35,U0,5,2026122b40150001,730768,5ff3303c10cf72f4,17.55062342,115667,1815,210,1595,220
36,U0,6,2026122c40150001,169488,fe2aa9f59019ef09,16.47703598,114274,1823,216,1613,210
37,U0,6,2026122c40150001,189912,9c6223af0f646b1e,17.17518446,113263,1705,217,1485,220
38,U0,6,2026122c40150001,687084,3a999d688eaee733,18.49530461,111173,1768,200,1517,251
39,U0,6,2026122c40150001,856159,d8d117220df96348,16.64462003,113656,1878,233,1621,257
40,U0,6,2026122c40150001,1088228,770890db8d43df5d,17.26850537,116426,1809,218,1496,313
41,U0,6,2026122c40150001,1131253,15400a950c8e5b72,16.88268426,121442,1841,206,1601,240
42,U0,7,2026122d40150001,389867,b377844e8bd8d787,17.15605271,122305,1895,241,1629,266
43,U0,7,2026122d40150001,493255,51aefe080b23539c,17.2150509,117169,1793,228,1511,282
44,U0,7,2026122d40150001,746359,efe677c18a6dcfb1,16.56130642,115591,1820,221,1570,250
45,U0,7,2026122d40150001,808228,8e1df17b09b84bc6,17.97979798,118756,1885,247,1622,263
46,U0,7,2026122d40150001,975623,2c556b348902c7db,17.6509233,115282,1816,212,1585,231
47,U0,7,2026122d40150001,996353,ca8ce4ee084d43f0,18.50201231,113799,1735,215,1461,274
48,U0,8,2026122e40150001,352042,68c45ea78797c005,18.25539575,112171,1796,209,1547,249
49,U0,8,2026122e40150001,508266,06fbd86106e23c1a,17.52600221,115250,1791,234,1551,240
50,U0,8,2026122e40150001,774341,a533521a862cb82f,16.92638297,117605,1848,237,1606,242
51,U0,8,2026122e40150001,844582,436acbd405773444,16.75511955,113853,1778,227,1565,213
52,U0,8,2026122e40150001,1012895,e1a2458d84c1b059,17.55263573,113233,1728,231,1507,221
53,U0,8,2026122e40150001,1653009,7fd9bf47040c2c6e,16.80734099,115608,1837,241,1609,228
54,U0,8,2026122e40150001,1759529,1e1139008356a883,17.42676768,120983,1855,227,1599,256
55,U0,8,2026122e40150001,1891729,bc48b2ba02a12498,16.7905816,114559,1818,220,1605,213
56,U0,9,2026122f40150001,97272,5a802c7381eba0ad,16.78866793,117474,1889,259,1670,219
57,U0,9,2026122f40150001,123663,f8b7a62d01361cc2,17.89575442,112379,1753,220,1529,224
58,U0,9,2026122f40150001,174720,96ef1fe6808098d7,16.77516868,116359,1832,228,1569,263
59,U0,9,2026122f40150001,224482,3526999fffcb14ec,17.1297891,117856,1756,204,1525,231
60,U0,9,2026122f40150001,271407,d35e13597f159101,18.24092487,112011,1753,256,1494,259
61,U0,9,2026122f40150001,535053,71958d12fe600d16,18.03527462,117298,1853,232,1600,253
62,U0,9,2026122f40150001,597182,0fcd06cc7daa892b,16.76907749,118868,1884,211,1676,208
63,U0,9,2026122f40150001,1048769,ae048085fcf50540,17.58250473,120324,1813,205,1595,218
64,U0,10,2026123040150001,49238,4c3bfa3f7c3f8155,17.78665562,114871,1810,199,1581,229
65,U0,10,2026123040150001,239985,ea7373f8fb89fd6a,17.42299953,112032,1713,229,1486,227
66,U0,10,2026123040150001,250801,88aaedb27ad4797f,16.6971078,113336,1745,222,1563,182
67,U0,10,2026123040150001,453251,26e2676bfa1ef594,16.70225694,114344,1724,226,1525,199
68,U0,10,2026123040150001,696767,c519e125796971a9,17.74706045,114514,1803,230,1556,247
69,U0,10,2026123040150001,759608,63515adef8b3edbe,18.56283539,113466,1749,215,1521,228
70,U0,10,2026123040150001,1081166,0188d49877fe69d3,17.55898832,118468,1843,242,1595,248
71,U0,10,2026123040150001,1108464,9fc04e51f748e5e8,17.38379893,114762,1804,219,1536,268
72,U0,11,2026123140150001,136511,3df7c80b769361fd,17.84811001,116327,1832,229,1587,245
73,U0,11,2026123140150001,228756,dc2f41c4f5ddde12,17.85247001,111926,1707,212,1490,217
74,U0,11,2026123140150001,324712,7a66bb7e75285a27,17.31723485,111823,1743,218,1470,273
75,U0,11,2026123140150001,721316,189e3537f472d63c,16.93783539,114560,1694,229,1461,233
76,U0,11,2026123140150001,793711,b6d5aef173bd5251,16.9751815,114988,1758,191,1564,194
77,U0,11,2026123140150001,1042008,550d28aaf307ce66,16.57226562,116664,1839,240,1587,252
78,U0,11,2026123140150001,1112329,f344a26472524a7b,16.70374152,111469,1771,202,1565,206
79,U0,11,2026123140150001,1216343,917c1c1df19cc690,17.08057134,114597,1841,230,1596,245
80,U0,12,2026123240150001,111123,2fb395d770e742a5,17.85511364,114569,1788,218,1511,277
81,U0,12,2026123240150001,248913,cdeb0f90f031beba,17.27943497,116488,1843,218,1583,260
82,U0,12,2026123240150001,271768,6c22894a6f7c3acf,17.6470565,114542,1758,204,1506,252
83,U0,12,2026123240150001,336048,0a5a0303eec6b6e4,16.60683988,117647,1871,245,1631,240
84,U0,12,2026123240150001,422433,a8917cbd6e1132f9,18.03870739,116678,1794,253,1572,222
85,U0,12,2026123240150001,737203,46c8f676ed5baf0e,17.63315775,111802,1723,216,1454,269
86,U0,12,2026123240150001,959178,e50070306ca62b23,16.44156408,111455,1743,203,1531,212
87,U0,12,2026123240150001,1135214,8337e9e9ebf0a738,17.14804293,119011,1908,251,1695,213
88,U0,13,2026123340150001,688261,216f63a36b3b234d,16.90198864,110598,1783,207,1571,212
89,U0,13,2026123340150001,721060,bfa6dd5cea859f62,17.56019176,111982,1790,241,1592,198
90,U0,13,2026123340150001,1083700,5dde571669d01b77,16.96816801,113791,1746,226,1540,206
91,U0,13,2026123340150001,1250938,fc15d0cfe91a978c,16.40928819,117164,1864,209,1575,289
92,U0,13,2026123340150001,1270458,9a4d4a89686513a1,17.65916982,118201,1844,237,1636,208
93,U0,13,2026123340150001,1465476,3884c442e7af8fb6,17.16366793,120384,1896,208,1682,214
94,U0,13,2026123340150001,1483529,d6bc3dfc66fa0bcb,17.52833018,118505,1861,219,1624,237
95,U0,13,2026123340150001,1576894,74f3b7b5e64487e0,17.43607955,118756,1969,245,1689,280
96,U1,0,2026132640150001,1525176,132b316f658f03f5,17.75508996,114274,1742,224,1522,220
97,U1,0,2026132640150001,5232713,b162ab28e4d9800a,17.27722538,115955,1850,229,1615,235
98,U1,0,2026132640150001,6629322,4f9a24e26423fc1f,17.88289141,115868,1799,213,1551,248
99,U1,0,2026132640150001,6684006,edd19e9be36e7834,16.5323548,113613,1787,209,1553,234
100,U1,0,2026132640150001,7625041,8c09185562b8f449,17.44547033,117620,1791,214,1529,262
101,U1,0,2026132640150001,10881582,2a40920ee203705e,18.33447759,112930,1772,219,1543,229
102,U1,1,2026132740150001,2554878,c8780bc8614dec73,18.33309659,112357,1661,230,1468,193
103,U1,1,2026132740150001,10115275,66af8581e0986888,17.54473445,120443,1824,220,1628,196
104,U1,1,2026132740150001,11547439,04e6ff3b5fe2e49d,17.06094145,121886,1965,254,1692,273
105,U1,1,2026132740150001,14652389,a31e78f4df2d60b2,17.55273438,118403,1850,209,1589,261
106,U1,1,2026132740150001,17547844,4155f2ae5e77dcc7,17.18141375,119205,1813,220,1585,228
107,U1,1,2026132740150001,17733147,df8d6c67ddc258dc,17.74996054,111017,1710,200,1458,252
108,U1,2,2026132840150001,745228,7dc4e6215d0cd4f1,16.56826073,116115,1884,254,1617,267
109,U1,2,2026132840150001,5799159,1bfc5fdadc575106,17.71060211,118585,1873,241,1632,241
110,U1,2,2026132840150001,6408036,ba33d9945ba1cd1b,17.17725103,115371,1829,226,1635,194
111,U1,2,2026132840150001,7244300,586b534ddaec4930,16.54710188,116900,1890,212,1674,216
112,U1,2,2026132840150001,7931013,f6a2cd075a36c545,17.43150253,112712,1776,229,1493,283
113,U1,2,2026132840150001,8189023,94da46c0d981415a,16.93001795,115369,1860,227,1590,270
114,U1,3,2026132940150001,5881459,3311c07a58cbbd6f,17.30977746,115102,1802,240,1616,186
115,U1,3,2026132940150001,7121371,d1493a33d8163984,17.66224747,116887,1781,213,1590,191
116,U1,3,2026132940150001,7993705,6f80b3ed5760b599,17.74593592,115794,1822,244,1590,232
117,U1,3,2026132940150001,9294986,0db82da6d6ab31ae,17.45111269,115692,1826,226,1562,264
118,U1,3,2026132940150001,10258220,abefa76055f5adc3,16.85603101,117823,1897,230,1634,263
119,U1,3,2026132940150001,10557132,4a272119d54029d8,17.32307449,113002,1791,216,1552,239
120,U1,4,2026132a40150001,2017439,e85e9ad3548aa5ed,17.57008562,121876,1920,261,1662,258
121,U1,4,2026132a40150001,3291778,8696148cd3d52202,18.00461648,124731,1919,250,1656,263
122,U1,4,2026132a40150001,9088254,24cd8e46531f9e17,16.72837753,112294,1716,248,1492,224
123,U1,4,2026132a40150001,9825883,c30507ffd26a1a2c,17.31987847,114313,1821,219,1614,207
124,U1,4,2026132a40150001,13081240,613c81b951b49641,17.82709912,121364,1941,265,1660,281
125,U1,4,2026132a40150001,13243637,ff73fb72d0ff1256,17.56668245,113228,1699,227,1427,272
126,U1,5,2026132b40150001,158819,9dab752c50498e6b,17.671875,116306,1828,244,1567,261
127,U1,5,2026132b40150001,3320296,3be2eee5cf940a80,18.57357757,113862,1763,237,1530,233
128,U1,5,2026132b40150001,5759665,da1a689f4ede8695,16.52148438,117513,1833,225,1541,292
129,U1,5,2026132b40150001,6758549,7851e258ce2902aa,17.34098801,116635,1859,215,1614,245
130,U1,5,2026132b40150001,6978382,16895c124d737ebf,17.14468908,119390,1863,247,1645,218
131,U1,5,2026132b40150001,7252077,b4c0d5cbccbdfad4,16.75458688,121261,1895,248,1681,214
132,U1,6,2026132c40150001,187376,52f84f854c0876e9,16.38421323,115261,1881,233,1645,236
133,U1,6,2026132c40150001,3057772,f12fc93ecb52f2fe,17.16429924,110652,1763,233,1534,229
134,U1,6,2026132c40150001,3536608,8f6742f84a9d6f13,16.87343158,120364,1874,242,1666,208
135,U1,6,2026132c40150001,6322083,2d9ebcb1c9e7eb28,17.19883898,114190,1772,201,1575,197
136,U1,6,2026132c40150001,9500176,cbd6366b4932673d,17.05255189,113146,1717,217,1501,216
137,U1,6,2026132c40150001,10126984,6a0db024c87ce352,17.16962595,113992,1870,243,1622,248
138,U1,7,2026132d40150001,774752,084529de47c75f67,17.26919586,120029,1885,248,1610,275
139,U1,7,2026132d40150001,1783715,a67ca397c711db7c,17.17936198,112085,1793,251,1570,223
140,U1,7,2026132d40150001,3851069,44b41d51465c5791,17.42576152,115359,1808,234,1562,246
141,U1,7,2026132d40150001,6870340,e2eb970ac5a6d3a6,16.71575126,115949,1779,217,1572,207
142,U1,7,2026132d40150001,8401173,812310c444f14fbb,17.11831203,114477,1797,239,1555,242
143,U1,7,2026132d40150001,9066414,1f5a8a7dc43bcbd0,16.76198509,115047,1747,219,1520,227
144,U1,8,2026132e40150001,388897,bd920437438647e5,16.53040661,114898,1767,218,1564,203
145,U1,8,2026132e40150001,1198719,5bc97df0c2d0c3fa,16.52985421,116884,1833,256,1622,211
146,U1,8,2026132e40150001,1769703,fa00f7aa421b400f,16.42741872,116099,1889,253,1633,256
147,U1,8,2026132e40150001,4137374,98387163c165bc24,16.73812342,115629,1758,217,1539,219
148,U1,8,2026132e40150001,5570685,366feb1d40b03839,16.85521721,115354,1751,201,1533,218
149,U1,8,2026132e40150001,8959105,d4a764d6bffab44e,18.58558239,118108,1849,235,1532,317
150,U1,8,2026132e40150001,9258625,72dede903f453063,17.62819602,116834,1761,227,1544,217
151,U1,8,2026132e40150001,11794060,11165849be8fac78,17.20507812,114230,1767,226,1573,194
152,U1,9,2026132f40150001,705692,af4dd2033dda288d,17.64026989,117442,1742,210,1524,218
153,U1,9,2026132f40150001,995435,4d854bbcbd24a4a2,17.71534683,118571,1843,235,1603,240
154,U1,9,2026132f40150001,1984726,ebbcc5763c6f20b7,16.53553109,116251,1800,231,1580,220
155,U1,9,2026132f40150001,2188629,89f43f2fbbb99ccc,16.85547861,118105,1823,232,1586,237
156,U1,9,2026132f40150001,2998417,282bb8e93b0418e1,17.21279198,118145,1817,226,1587,230
157,U1,9,2026132f40150001,3218052,c66332a2ba4e94f6,16.62721946,111109,1696,215,1425,271
158,U1,9,2026132f40150001,3265234,649aac5c3999110b,16.96217053,112754,1747,214,1542,205
159,U1,9,2026132f40150001,4044284,02d22615b8e38d20,17.97624684,113761,1795,235,1527,268
160,U1,10,2026133040150001,1843799,a1099fcf382e0935,16.59652679,113669,1753,242,1538,215
161,U1,10,2026133040150001,5887138,3f411988b778854a,17.60392992,122581,1921,270,1675,246
162,U1,10,2026133040150001,5952710,dd78934236c3015f,16.38121942,119279,1881,230,1645,236
163,U1,10,2026133040150001,8133203,7bb00cfbb60d7d74,18.4749053,116358,1838,212,1586,252
164,U1,10,2026133040150001,8474575,19e786b53557f989,17.18183791,114208,1756,211,1534,222
165,U1,10,2026133040150001,14122855,b81f006eb4a2759e,16.61886443,114980,1742,204,1536,206
166,U1,10,2026133040150001,14437967,56567a2833ecf1b3,16.76274463,112939,1750,195,1518,232
167,U1,10,2026133040150001,18221994,f48df3e1b3376dc8,16.68862453,116844,1852,232,1644,208
168,U1,11,2026133140150001,1645738,92c56d9b3281e9dd,17.34147629,115737,1842,234,1621,221
169,U1,11,2026133140150001,2066317,30fce754b1cc65f2,16.79545455,114009,1752,203,1488,264
170,U1,11,2026133140150001,2340429,cf34610e3116e207,17.36191998,115455,1737,235,1515,222
171,U1,11,2026133140150001,6074118,6d6bdac7b0615e1c,17.01608862,114814,1798,232,1560,238
172,U1,11,2026133140150001,6744856,0ba354812fabda31,17.54845328,114160,1901,216,1655,246
173,U1,11,2026133140150001,6896483,a9dace3aaef65646,16.50422684,117272,1818,240,1605,213
174,U1,11,2026133140150001,7346917,481247f42e40d25b,17.44191919,115224,1824,204,1547,277
175,U1,11,2026133140150001,7583379,e649c1adad8b4e70,16.98855252,116086,1923,256,1681,242
176,U1,12,2026133240150001,680313,84813b672cd5ca85,17.2823548,110404,1663,199,1434,229
177,U1,12,2026133240150001,5194173,22b8b520ac20469a,17.21154908,115453,1820,223,1552,268
178,U1,12,2026133240150001,5323171,c0f02eda2b6ac2af,17.51008128,111609,1774,211,1536,238
179,U1,12,2026133240150001,6520788,5f27a893aab53ec4,16.39059541,112290,1800,236,1542,258
180,U1,12,2026133240150001,8417420,fd5f224d29ffbad9,17.3049637,118783,1818,219,1602,216
181,U1,12,2026133240150001,15132880,9b969c06a94a36ee,17.02469026,117070,1822,236,1621,201
182,U1,12,2026133240150001,15207507,39ce15c02894b303,17.13681739,113363,1757,248,1542,215
183,U1,12,2026133240150001,15440621,d8058f79a7df2f18,16.49843158,120392,1872,211,1653,219
184,U1,13,2026133340150001,1679336,763d09332729ab2d,17.40447443,120990,1948,255,1676,272
185,U1,13,2026133340150001,4143772,147482eca6742742,17.81640625,120437,1884,231,1679,205
186,U1,13,2026133340150001,6395256,b2abfca625bea357,17.91456558,116794,1852,254,1648,204
187,U1,13,2026133340150001,9743679,50e3765fa5091f6c,17.75003946,113780,1759,208,1491,268
188,U1,13,2026133340150001,9867253,ef1af01924539b81,17.65660511,111067,1706,221,1493,213
189,U1,13,2026133340150001,12301028,8d5269d2a39e1796,17.89356455,117594,1788,238,1581,207
190,U1,13,2026133340150001,14353166,2b89e38c22e893ab,16.76859414,113018,1782,220,1566,216
191,U1,13,2026133340150001,19826217,c9c15d45a2330fc0,17.51519097,113888,1768,227,1489,279
192,U2,0,2026142640150001,13201247,67f8d6ff217d8bd5,16.57813486,121491,1889,242,1624,265
193,U2,0,2026142640150001,233684211,063050b8a0c807ea,17.35243056,113104,1738,219,1486,252
194,U2,0,2026142640150001,821215111,a467ca72201283ff,17.87774227,112924,1742,233,1502,240
195,U2,0,2026142640150001,839441718,429f442b9f5d0014,17.12429964,119664,1860,230,1651,209
196,U2,0,2026142640150001,951928974,e0d6bde51ea77c29,16.4398477,116324,1890,238,1610,280
197,U2,0,2026142640150001,974276219,7f0e379e9df1f83e,17.43260732,119658,1845,226,1654,191
198,U2,1,2026142740150001,16752646,1d45b1581d3c7453,16.73934659,122083,1868,235,1651,217
199,U2,1,2026142740150001,60092664,bb7d2b119c86f068,17.14646465,117224,1856,224,1614,242
200,U2,1,2026142740150001,77744217,59b4a4cb1bd16c7d,18.40494792,119858,1943,255,1679,264
201,U2,1,2026142740150001,246314206,f7ec1e849b1be892,16.46952928,113630,1733,190,1502,231
202,U2,1,2026142740150001,274251833,9623983e1a6664a7,16.9550584,114672,1770,224,1575,195
203,U2,1,2026142740150001,338806964,345b11f799b0e0bc,17.68608941,118472,1822,265,1578,244
204,U2,2,2026142840150001,45001564,d2928bb118fb5cd1,17.81423611,116853,1789,267,1572,217
205,U2,2,2026142840150001,62585668,70ca056a9845d8e6,17.04753591,115725,1732,196,1454,278
206,U2,2,2026142840150001,129703996,0f017f24179054fb,16.37910354,111786,1764,199,1539,225
207,U2,2,2026142840150001,188154171,ad38f8dd96dad110,16.93982797,115535,1751,225,1546,205
208,U2,2,2026142840150001,271776366,4b70729716254d25,18.48626894,121217,1860,224,1593,267
209,U2,2,2026142840150001,319187013,e9a7ec50956fc93a,18.54849274,114099,1797,218,1558,239
210,U2,3,2026142940150001,95850976,87df660a14ba454f,17.06676136,115466,1843,214,1554,289
211,U2,3,2026142940150001,149929734,2616dfc39404c164,17.48281645,120104,1853,238,1619,234
212,U2,3,2026142940150001,246176219,c44e597d134f3d79,17.35795455,109682,1749,220,1529,220
213,U2,3,2026142940150001,252734947,6285d3369299b98e,17.2022964,112619,1789,215,1549,240
214,U2,3,2026142940150001,278752305,00bd4cf011e435a3,17.78156566,118141,1866,212,1610,256
215,U2,3,2026142940150001,390390364,9ef4c6a9912eb1b8,16.57805595,116951,1875,226,1599,276
216,U2,4,2026142a40150001,10781597,3d2c406310792dcd,17.34678819,114569,1755,221,1521,234
217,U2,4,2026142a40150001,96078953,db63ba1c8fc3a9e2,17.25854246,110222,1725,212,1487,238
218,U2,4,2026142a40150001,263326346,799b33d60f0e25f7,17.22595092,117995,1843,218,1594,249
219,U2,4,2026142a40150001,393928281,17d2ad8f8e58a20c,16.44874527,111617,1786,231,1568,218
220,U2,4,2026142a40150001,487297315,b60a27490da31e21,18.16520676,116088,1850,227,1619,231
221,U2,4,2026142a40150001,538621332,5441a1028ced9a36,17.15791706,119270,1823,260,1598,225
222,U2,5,2026142b40150001,48040985,f2791abc0c38164b,17.6899858,119721,1888,222,1637,251
223,U2,5,2026142b40150001,127467369,90b094758b829260,16.43686869,114724,1781,208,1510,271
224,U2,5,2026142b40150001,155884287,2ee80e2f0acd0e75,18.5058791,115758,1775,205,1523,252
225,U2,5,2026142b40150001,177213489,cd1f87e88a178a8a,16.48812835,119088,1770,216,1527,243
226,U2,5,2026142b40150001,291733357,6b5701a20962069f,16.38242779,114575,1809,220,1537,272
227,U2,5,2026142b40150001,314535033,098e7b5b88ac82b4,18.59363163,119916,1935,225,1675,260
228,U2,6,2026142c40150001,85710954,a7c5f51507f6fec9,16.4437934,117619,1908,254,1661,247
229,U2,6,2026142c40150001,131839289,45fd6ece87417ade,17.73745265,108934,1795,220,1568,227
230,U2,6,2026142c40150001,236319912,e434e888068bf6f3,16.50603693,116355,1843,214,1621,222
231,U2,6,2026142c40150001,238047237,826c624185d67308,16.5331834,115432,1790,192,1576,214
232,U2,6,2026142c40150001,260326230,20a3dbfb0520ef1d,16.85318517,114722,1769,215,1547,222
233,U2,6,2026142c40150001,269926657,bedb55b4846b6b32,16.93753946,119292,1852,239,1617,235
234,U2,7,2026142d40150001,97478736,5d12cf6e03b5e747,17.52103062,117595,1836,231,1616,220
235,U2,7,2026142d40150001,135000582,fb4a49278300635c,17.23674242,113506,1772,249,1509,263
236,U2,7,2026142d40150001,193939648,9981c2e1024adf71,16.49240945,115896,1819,251,1602,217
237,U2,7,2026142d40150001,255299122,37b93c9a81955b86,16.50250552,117801,1834,241,1599,235
238,U2,7,2026142d40150001,272221943,d5f0b65400dfd79b,18.17268387,117805,1780,248,1530,250
239,U2,7,2026142d40150001,362115338,7428300d802a53b0,17.17589962,117827,1811,229,1603,208
240,U2,8,2026142e40150001,28264673,125fa9c6ff74cfc5,17.02899108,118403,1871,222,1625,246
241,U2,8,2026142e40150001,133614567,b09723807ebf4bda,17.12649444,117026,1797,211,1609,188
242,U2,8,2026142e40150001,312068216,4ece9d39fe09c7ef,18.45407197,116502,1810,221,1562,248
243,U2,8,2026142e40150001,368759840,ed0616f37d544404,17.80439157,112668,1724,217,1494,230
244,U2,8,2026142e40150001,417275078,8b3d90acfc9ec019,17.9302399,116576,1823,235,1570,253
245,U2,8,2026142e40150001,464789877,29750a667be93c2e,17.730814,117476,1855,216,1647,208
246,U2,8,2026142e40150001,484164485,c7ac841ffb33b843,16.5878709,112134,1760,189,1542,218
247,U2,8,2026142e40150001,842949703,65e3fdd97a7e3458,18.21863163,114949,1787,217,1536,251
248,U2,9,2026142f40150001,127181287,041b7792f9c8b06d,17.94101168,121837,1807,211,1525,282
249,U2,9,2026142f40150001,387284151,a252f14c79132c82,17.00293955,114779,1841,229,1599,242
250,U2,9,2026142f40150001,410659518,408a6b05f85da897,17.90617109,118497,1939,256,1703,236
251,U2,9,2026142f40150001,515837741,dec1e4bf77a824ac,17.53215751,115157,1751,218,1512,239
252,U2,9,2026142f40150001,520986389,7cf95e78f6f2a0c1,17.85316051,110242,1729,203,1446,283
253,U2,9,2026142f40150001,574448727,1b30d832763d1cd6,17.59844539,112338,1820,232,1587,233
254,U2,9,2026142f40150001,725332110,b96851ebf58798eb,17.74571891,116193,1799,217,1573,226
255,U2,9,2026142f40150001,767945211,579fcba574d21500,17.70286853,118334,1838,212,1599,239
256,U2,10,2026143040150001,105117371,f5d7455ef41c9115,17.19295494,113555,1816,229,1534,282
257,U2,10,2026143040150001,122562930,940ebf1873670d2a,16.46621488,116140,1787,219,1552,235
258,U2,10,2026143040150001,420573592,324638d1f2b1893f,17.26080137,111813,1760,229,1561,199
259,U2,10,2026143040150001,430545514,d07db28b71fc0554,17.58218908,118264,1791,245,1535,256
260,U2,10,2026143040150001,434104522,6eb52c44f1468169,17.38754735,118024,1911,236,1633,278
261,U2,10,2026143040150001,519460050,0ceca5fe7090fd7e,16.93477746,114375,1773,220,1558,215
262,U2,10,2026143040150001,596251493,ab241fb7efdb7993,18.05772569,112544,1767,259,1505,262
263,U2,10,2026143040150001,662041190,495b99716f25f5a8,17.0641276,113346,1794,245,1608,186
264,U2,11,2026143140150001,29547671,e793132aee7071bd,17.30808081,113245,1749,207,1502,247
265,U2,11,2026143140150001,51946810,85ca8ce46dbaedd2,17.22378078,117741,1864,218,1599,265
266,U2,11,2026143140150001,99415518,2402069ded0569e7,16.96868095,118798,1846,245,1618,228
267,U2,11,2026143140150001,109834698,c23980576c4fe5fc,17.50844381,116592,1849,237,1619,230
268,U2,11,2026143140150001,117159266,6070fa10eb9a6211,16.70716935,117862,1877,218,1648,229
269,U2,11,2026143140150001,233586528,fea873ca6ae4de26,18.53810567,112889,1755,231,1495,260
270,U2,11,2026143140150001,493259246,9cdfed83ea2f5a3b,17.46277225,117143,1763,226,1506,257
271,U2,11,2026143140150001,632074368,3b17673d6979d650,16.54348169,119084,1914,224,1637,277
272,U2,12,2026143240150001,34909080,d94ee0f6e8c45265,16.77217487,113921,1791,239,1562,229
273,U2,12,2026143240150001,49779445,77865ab0680ece7a,16.68748027,113549,1777,241,1570,207
274,U2,12,2026143240150001,79810569,15bdd469e7594a8f,16.4407848,118192,1887,233,1634,253
275,U2,12,2026143240150001,93601352,b3f54e2366a3c6a4,18.42092803,112292,1655,206,1418,237
276,U2,12,2026143240150001,180843520,522cc7dce5ee42b9,17.20747514,117723,1810,212,1627,183
277,U2,12,2026143240150001,304513767,f06441966538bece,16.56612512,117296,1801,275,1586,215
278,U2,12,2026143240150001,321336538,8e9bbb4fe4833ae3,17.34777462,116344,1726,237,1486,240
279,U2,12,2026143240150001,459143122,2cd3350963cdb6f8,16.7029869,114738,1810,217,1544,266
280,U2,13,2026143340150001,19615419,cb0aaec2e318330d,17.34548611,113242,1750,223,1491,259
281,U2,13,2026143340150001,158324326,6942287c6262af22,17.11699021,117564,1891,245,1590,301
282,U2,13,2026143340150001,220679147,0779a235e1ad2b37,16.47737137,120013,1887,242,1655,232
283,U2,13,2026143340150001,456688274,a5b11bef60f7a74c,16.53236466,113125,1757,231,1565,192
284,U2,13,2026143340150001,498535367,43e895a8e0422361,16.43404751,111890,1768,212,1545,223
285,U2,13,2026143340150001,526690389,e2200f625f8c9f76,17.77400963,112848,1677,213,1473,204
286,U2,13,2026143340150001,569165074,8057891bded71b8b,16.69470585,117840,1911,232,1691,220
287,U2,13,2026143340150001,579283003,1e8f02d55e2197a0,16.87950304,112182,1805,231,1595,210
```

### 5.4 Ten Deterministic Organizer-Executed Checks (`H1` Tested-Scale Balance Gate + Nine `H11` Replication Checks Entering No Bound, `65,404 B <= 65,536 B`, All `<= 6.0 s`, 2x Byte-Identical)
1. **`r40-b31-routeB-consistency` (`verify_r40_b31_routeB.py`, `0.04 s`, `35b8a3317efc6c03`):** Replication (no bound): schedules, `k6`, `B_det` Chernoff (`chern_f13/eq12/f12bw`). Tr0: `{"hoist_ok":1,"core17_ok":1,"f25_linear_law_ok":1,"sched7_fips40_ok":7,"f25_partition_ok":1,"f12_aff16_ok":1,"k6_gray64_ok":1,"cg25_u2_ok":4,"b_prime_cap":8192,"b_prime_unc":137543,"r5_dfs_max_it":207692541,"chern_f13":44.577,"chern_eq12":25.539,"chern_f12bw":37.057,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`verify_fips_s26_witness.py`, `0.72 s`, `30f82bbfd63009f3`):** Replication (no bound): `256/256` structural + `10/256` hits. Tr0: `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1536,"p2_prefix_hits":412,"backsolve_s4_ok":0,"mask_hit_ok":0}`
3. **`r40-b31-h3-smc-and-h1h2` (`verify_h3_smc_tail.py`, `1.68 s`, `1f89f0e6a365895b`):** Replication (no bound): 6-core `2q-SG` + 24,576-draw `H1/H2` (`106` vs `100.34`, rat `1.0564`, CP99 `0.8328`). Tr0: `{"real_cores_ok":6,"biject_err":0,"smc_bad0":0,"smc_n_final":15,"smc_s25_eq":15,"smc_s26_eq":15,"smc_f25_40r":4,"smc_pool_b":27.263,"h1_w65k_col24":135,"h1_w65k_hit16":0,"h1_w65k_hit20":0,"h12_draws":24576,"h12_h1_cnt":1512,"h12_h2_cnt":1631,"h12_joint_obs":106,"h12_obs_over_prod":1.0564}`
4. **`r40-b31-h4-protocol-and-witnesses` (`verify_h4_protocol_and_witnesses.py`, `2.69 s`, `ea82dc4943645765`):** Replication (no bound): Stage-3 `EB97.5`, 27-shard digest, reduced-width chain (`7,970` across `249/256`). Tr0: `{"mini_tids":64,"eq13_hits":0,"f13_k4_pass":0,"r5_live_bad":0,"f6_live_k4":24,"swar_dfs_parity_ok":1,"shards_verified":27,"max_rate_err":4.8e-11,"h4_chi2_recomp":9.9012,"s3_eb975_ucl_b":0.501692,"s3_eb975_err":2.3292e-07,"partial_wits_ok":4,"rw_prod_f13":1225,"rw_prod_f12":510,"rw_prod_f11":361,"rw_prod_f10":177}`
5. **`r40-h4-f10-live` (`verify_r40_h4_f10_live.py`, `3.46 s`, `a2ca01a9f66d8ea9`):** Replication (no bound): `N=458,752`, `lo4=130,178` (`218/256`), `full32=18`, `bf=0`. Tr0: `{"n_tid":1792,"n_f11":1792,"n_eq10_ex":3,"n_f10_root":0,"n_f10_tid":0,"n_f10_c32":0,"sum_f10_c32_sq":0,"n_cap32_clip":0,"n_f10_c64":0,"sum_f10_c64_sq":0,"n_f10_xor":0,"n_f10_lo4":256,"n_deg_ovf":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`
6. **`r40-b31-iv-to-s4-binding` (`verify_binding_path_v1.py`, `2.29 s`, `1b763f095815c825`):** Replication (no bound): `16,384/16,384` std-IV back-solves. Tr0: `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
7. **`r40-b31-h6-panel-provenance` (`verify_h6_panel_provenance.py`, `1.19 s`, `a98783fa243ff038`):** Replication (no bound): 288-core provenance + two-arm `E8`/`t8` CIs (`fail=0`). Tr0: `{"prov_ok":288,"panel_digest_ok":1,"order_ok":1,"anova_f":0.0332,"tost90_max_b":0.017824,"bonf10_beta16_1f":0.4275,"beta16_99_1f":0.410472,"strat_beta_99_1f":0.390099,"u2_beta_99_1f":0.394089,"bonf10_os_1f":0.371808,"cs_floor_1f":0.423603,"recomp_cores_ok":6,"recomp_valid64_min":64,"recomp_r2q_rel_err":0.0,"complete":1}`
8. **`r40-b31-h8-mean-sample` (`verify_h8_mean_sample.py`, `2.46 s`, `5897099e4bb808af`):** Replication (no bound): live `B=1` 148b Kreyvium + `eq13` (`N=65,536` outers: `nb1=49,029[0.7481], nb2=38,316, nb4=21,435, nb6=10,805, nb12=640, nlo2=188,686[max=39<=62], nlo1=128,827[max=72<=248], hi20=7,969[0.1216/tr,max=70<=67584], f13=2/65,536 CP95<=1.10e-04, det_ok=256/256`). Tr0: `{"n":256,"nb1":187,"nb2":147,"nb4":84,"nb6":46,"nb12":4,"nlo2":756,"max_nlo2":19,"nlo1":532,"max_nlo1":22,"hi20":45,"hi20_2":597,"max_hi20":16,"f13":0,"det_ok":1}`
9. **`r40-ch35-mem-and-stack` (`verify_ch35_mem_and_stack.py`, `0.02 s`, `acf1f11499ffe590`):** Replication (no bound): `F-COST-02` `.bss` & `-fstack-usage` audit (`peak_ram_B=1,021,394<=1,024,000`, `headroom_B=27,182`, `fits_mem20=1`, `bounds_ok=256/256`). Tr0: `{"max_stack_B":4376,"peak_ram_B":1021394,"headroom_B":27182,"fits_mem20":1,"bounds_ok":1,"bss_decl_B":913176,"bss_pad_B":172,"bss_elf_B":913348,"text_B":102378,"stk_env_B":5632,"n_banks":114,"n_funcs":88}`
10. **`r40-ch35c-h1-gen-balance` (`verify_ch35c_h1_balance.py`, `0.64 s`, `7130cce26200d90a`):** Tested-scale `H1` balance check (`n_p1=n_p2=4,096` P1 ChaCha20+Kreyvium & P2 40R `compress40(IV,B_0)`, full-scale declared under `H1` `H-PRG`): `ctr_distinct_ok=1`, `bal_eps_b=0.0809`, `bal_margin_rem_b=0.0933`, `bal_bound_ok=1`. Tr0: `{"n_p1":4096,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":111,"max_bit_dev":0.01636,"max_pair_dev":0.02728,"col16":2,"col24":0,"bal_eps_b":0.0809,"bal_margin_rem_b":0.0933,"bal_bound_ok":1}`

### 5.5 Companion End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1` (Outside `R = 40` Manifest)
Pre-declared 12-seed `sha256-r31-prefix-v1` benchmark (`M=2^20`, `mem=26`, `D_31=43,779`, `predeclared_prediction.json` SHA-256 `41b18e6925166ffabbca1ab3aaeb1a766f09337c450cd5c259208c2de09d17c7`, locked `2026-12-26T10:12:07Z`, `169.17B` sweeps, `12/12` verified 128B standard-IV collisions): v3 `--addressed-memory` realized `46.883524` vs predicted `46.831470 log2 D_31` (`1.0367x`, `+0.0521 b`, 95% CI `[0.436x,1.637x]`); ALU-only `33.6392` vs `33.5509` (`1.0631x`); sweeps `14.10B` vs `13.59B` (`1.0372x`, KS `D=0.1682, p>0.80`); `8/12` at `lam=1`, `9/12` at `lam=2`, `12/12` by `2.60x`; Witness #1 (`ca11b20261226001`) digest `d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3`. Companion `r31_twophase_cal_probe.py` (`8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`, outside `R=40` manifest): `3.21-5.16 s`, 8/8 `r20` + 8/8 `r31` live collisions.

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Live C KAT & Exact Unified Memory Arithmetic (`PEAK_RAM = 1,021,394 B <= 1,024,000 B < 1 MiB`)

- **Build:** `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r40_b31_routeB_twophase_ch35.c` -> `PASS` (`0 B` `.eh_frame`, `.rodata = 0 B`, `nm -u` EMPTY, `0` varshifts).
- **Live Compiled C KAT:** `LIVE_C_KAT_CH35G_PASS preproc_zero_hex=ok krey148_2368_init16128=200 bij148=ok lazydag4_15082=5k eq13_39_56_32_44=100k a3a_q6_k27_1900001=64k ce27_186=100k mrg28_193=100k adj27_55=100k oe15_127=100k mrg7168_100=ok a3e_d20_1114070_c27_368606=9 gsort36k=ok zb0_3x2_512=ok(max_a27=16)`.
- **Verbatim `size -A` (`r40_b31_routeB_twophase_ch35.o`):**
```text
r40_b31_routeB_twophase_ch35.o  :
section                 size   addr
.text                 102378      0
.data                      4      0
.bss                  913348      0
.comment                  39      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1015801
```
- **Exact `-fstack-usage` Call-Chain DAG & Live Scalar Register Sum (verified in-sandbox by `verify_ch35_mem_and_stack.py`):** Phase-1 chain `2,872 B`, Phase-2 chain `4,376 B` (`max = 4,376 B`) + `1,024 B` live scalar register working state = **`5,400 B <= 5,632 B`** (**the `5,632 B` envelope counts the live scalar register working state in the bytes**).
- **Exact Unified Peak Static Memory Sum (`0 B` unitemized `.bss`, counting the live scalar register working state in the bytes):**
  `PEAK_RAM = .text (102,378 B) + .data (4 B) + .bss (913,348 B: 911,808 arrays + 32 coins + 972 structs + 364 scalars + 172 align pad) + .rodata (0 B) + .note.gnu.property (32 B) + .eh_frame (0 B) + stack_and_live_register_envelope (5,632 B, counting the live scalar register working state in the bytes: 4,376 B stack + 1,024 B regs = 5,400 B) = 1,021,394 B <= 1,024,000 B < 1,048,576 B` (**`27,182 B = 26.54 KiB` headroom**) => **`memory_log2_bytes = 20`** (`board_score = 108.912895625743`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] sha256-r40 D_40=60998, N_40=69058, mem=20 (PEAK_RAM=1021394<=1024000, 27182B spare, rodata=0), M=36864, A3a=1900001/64dr, K_MACRO=35184372088832, P1_G_WIN=1404030288781438735719, N_P1_SUP=319239528, B_WIN_P1=12475156059225804, B_SUP_P1=129639041916434250000000000, PREPROC=2958385640912, R40_G_MACRO=191826191697709, N_P2_SUP=2976, B_MACRO_P2=102599265305006828012163, B_SUP_P2=10851548870220300000000000000000, B_SORT_ONCE=440754516996110, B_pre=17556882870980095511383223522086933988, B_online=19713520543880119456056338926671234567, B_total=37270403414860214967440003203275164665, time_log2=108.912895625743, board_score=108.912895625743.
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: 1404030288781438735719*268560373119939+319239528*36206245650412500000000000
[LEDGER-CITE:P1_BOOL_KREY] p1_bool_kreyvium: 1404030288781438735719*2603914117513216
[LEDGER-CITE:P1_BOOL_LAZY] p1_bool_lazydag4: 1404030288781438735719*9112712239906816
[LEDGER-CITE:P1_BOOL_EQ13] p1_bool_eq13_bs: 1404030288781438735719*324480484245504+319239528*2957532160000000000000000
[LEDGER-CITE:P1_BOOL_CAPS] p1_bool_p1_caps_inc: 1404030288781438735719*163511367895808
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct (excl. compress40_reg & 65 recovery stores): 191826191697709*613928491514012387358+2976*501757398770400000000000000000
[LEDGER-CITE:P2_BOOL_A3A] p2_bool_a3a_q6_k27: 191826191697709*68454750364828558163968
[LEDGER-CITE:P2_BOOL_CE] p2_bool_ce_w_4b: 191826191697709*30376817626473339813888
[LEDGER-CITE:P2_BOOL_OE15] p2_bool_oe_ctrl15: 191826191697709*1432169041863548723200
[LEDGER-CITE:P2_BOOL_ADJ] p2_bool_adj_a27: 191826191697709*510378736930723987456
[LEDGER-CITE:P2_BOOL_A3E] p2_bool_a3e_3x2: 191826191697709*940016584000000000000 (634000000000000*1482676)
[LEDGER-CITE:P2_OUT_STORES] p2_out_w_stores_direct (65 recovery stores g_r40_out_m0/m1/found=6240g/call, excl. p2_ctrl): 191826191697709*(1200000*6240=7488000000)
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1): 379474955321
[LEDGER-CITE:PREPROC_PATH_SETUP] preprocessing_path_witness_generation (count=1, preprocess_select_path_and_witness+bind_preproc_sel, 21 pp_* callees, §4.4.1 #13): 2958385640912
[LEDGER-CITE:TARGET_COMPRESSIONS] target_compressions: 1902000153600000*191826191697709=388859480296446841539840000000 compress40_reg @ 69058g=26853857990312025983058270720000000
[LEDGER-CITE:P1_int32_add] (1*25166104+8388608*349+4000000*72+1500000*84)=3366790296 *1404030288781438735719 @154g
[LEDGER-CITE:P1_int32_and] (8388608*6+4000000*1366+1500000*1657)=7999831648 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int32_equal] (1*272+8388608*4+1500000*34)=84554704 *1404030288781438735719 @63g
[LEDGER-CITE:P1_int32_or] (8388608*324+4000000*520+1500000*640)=5757908992 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int32_select] (8388608*12+4000000*416+1500000*423)=2399163296 *1404030288781438735719 @96g
[LEDGER-CITE:P1_int32_subtract] (4000000*24+1500000*42)=159000000 *1404030288781438735719 @154g
[LEDGER-CITE:P1_int32_ucompare] (1*50332224+8388608*15+4000000*72+1500000*74)=575161344 *1404030288781438735719 @125g
[LEDGER-CITE:P1_int32_xor] (8388608*320+4000000*646+1500000*798)=6465354560 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int64_add] (1*2)=2 *1404030288781438735719 @314g
[LEDGER-CITE:P1_int64_and] (1*2+4000000*200+1500000*256)=1184000002 *1404030288781438735719 @64g
[LEDGER-CITE:P1_int64_equal] (1*2+4000000*64+1500000*32)=304000002 *1404030288781438735719 @127g
[LEDGER-CITE:P1_int64_or] (4000000*268+1500000*352)=1600000000 *1404030288781438735719 @64g
[LEDGER-CITE:P1_int64_select] (4000000*200+1500000*256)=1184000000 *1404030288781438735719 @192g
[LEDGER-CITE:P1_int64_ucompare] (1*3)=3 *1404030288781438735719 @253g
[LEDGER-CITE:P1_mem_r256_ab5] (1500000*1)=1500000 *1404030288781438735719 @23808g
[LEDGER-CITE:P1SUP_int32_add] (170000000000000000*485776+40000000000000*75497536+15000000000000*80+250000000000*75498304+100000000000000*715980808+10000000000000*1324+4000000000000*2211231072)=166063715544000000000000 *319239528 @154g
[LEDGER-CITE:P1SUP_int32_and] (170000000000000000*320064+40000000000000*171970240+15000000000000*1655+250000000000*171971584+100000000000000*1289912388+10000000000000*2451+4000000000000*4636576384)=208870276167000000000000 *319239528 @32g
[LEDGER-CITE:P1SUP_int32_equal] (170000000000000000*361792+40000000000000*58720768+15000000000000*34+250000000000*58721024+100000000000000*219496704+10000000000000*292+4000000000000*656891735)=88445391746000000000000 *319239528 @63g
[LEDGER-CITE:P1SUP_int32_or] (170000000000000000*350000+40000000000000*50332928+15000000000000*640+250000000000*50332928+100000000000000*398098432+10000000000000*516+4000000000000*1246201964)=106320566168000000000000 *319239528 @32g
[LEDGER-CITE:P1SUP_int32_select] (170000000000000000*361792+40000000000000*25167168+15000000000000*423+250000000000*25167616+100000000000000*455606528+10000000000000*1543+4000000000000*1039610067)=112236733467000000000000 *319239528 @96g
[LEDGER-CITE:P1SUP_int32_subtract] (40000000000000*50331648+15000000000000*30+250000000000*50333440+100000000000000*550830080+10000000000000*786+4000000000000*1313266244)=62361930566000000000000 *319239528 @154g
[LEDGER-CITE:P1SUP_int32_ucompare] (170000000000000000*601009+40000000000000*25165894+15000000000000*74+250000000000*25166154+100000000000000*396787724+10000000000000*40+4000000000000*830858120)=146186663688500000000000 *319239528 @125g
[LEDGER-CITE:P1SUP_int32_xor] (170000000000000000*65536+40000000000000*41944448+15000000000000*792+250000000000*41945856+100000000000000*522158080+10000000000000*526+4000000000000*964991128)=68905174036000000000000 *319239528 @32g
[LEDGER-CITE:P1SUP_int64_add] (170000000000000000*1+40000000000000*1+15000000000000*1+250000000000*1+100000000000000*41943041+10000000000000*1+4000000000000*1)=4194474169250000000000 *319239528 @314g
[LEDGER-CITE:P1SUP_int64_and] (40000000000000*800+15000000000000*256+250000000000*800+100000000000000*41943040+4000000000000*2)=4194340048000000000000 *319239528 @64g
[LEDGER-CITE:P1SUP_int64_equal] (40000000000000*4194369+15000000000000*32+250000000000*4194369)=168823832250000000000 *319239528 @127g
[LEDGER-CITE:P1SUP_int64_or] (40000000000000*896+15000000000000*352+250000000000*896+100000000000000*43778048)=4377846144000000000000 *319239528 @64g
[LEDGER-CITE:P1SUP_int64_select] (40000000000000*512+15000000000000*256+250000000000*512)=24448000000000000 *319239528 @192g
[LEDGER-CITE:P1SUP_int64_ucompare] (170000000000000000*1+40000000000000*2+15000000000000*6+250000000000*4+100000000000000*4+10000000000000*3+4000000000000*2)=170609000000000000 *319239528 @253g
[LEDGER-CITE:P1SUP_mem_r256_ab11] (4000000000000*1153)=4612000000000000 *319239528 @1572096g
[LEDGER-CITE:P1SUP_mem_r256_ab13] (4000000000000*13829)=55316000000000000 *319239528 @6290688g
[LEDGER-CITE:P1SUP_mem_r256_ab4] (100000000000000*32+10000000000000*1)=3210000000000000 *319239528 @11520g
[LEDGER-CITE:P1SUP_mem_r256_ab5] (170000000000000000*32+40000000000000*64+15000000000000*1+250000000000*128)=5442607000000000000 *319239528 @23808g
[LEDGER-CITE:P1SUP_mem_r32_ab5] (4000000000000*207692544)=830770176000000000000 *319239528 @2976g
[LEDGER-CITE:P1SUP_mem_r64_ab5] (40000000000000*4194368+250000000000*4194368+4000000000000*32)=168823440000000000000 *319239528 @5952g
[LEDGER-CITE:P1SUP_mem_r8_ab5] (40000000000000*4194304+250000000000*4194304+4000000000000*207692544)=999590912000000000000 *319239528 @744g
[LEDGER-CITE:P1SUP_mem_w256_ab11] (4000000000000*1)=4000000000000 *319239528 @1576958g
[LEDGER-CITE:P1SUP_mem_w256_ab13] (4000000000000*5)=20000000000000 *319239528 @6307838g
[LEDGER-CITE:P1SUP_mem_w256_ab4] (100000000000000*32)=3200000000000000 *319239528 @12318g
[LEDGER-CITE:P1SUP_mem_w256_ab5] (170000000000000000*32+40000000000000*64+250000000000*64)=5442576000000000000 *319239528 @24638g
[LEDGER-CITE:P1SUP_mem_w32_ab5] (4000000000000*32)=128000000000000 *319239528 @3134g
[LEDGER-CITE:P1SUP_mem_w64_ab5] (40000000000000*64+250000000000*64+4000000000000*32)=2704000000000000 *319239528 @6206g
[LEDGER-CITE:P1SUP_mem_w8_ab5] (40000000000000*8388608+250000000000*8388608+4000000000000*415385089)=1999181828000000000000 *319239528 @830g
[LEDGER-CITE:P1S_int32_add] 1*8830984=8830984 @154g
[LEDGER-CITE:P1S_int32_and] 1*163668140=163668140 @32g
[LEDGER-CITE:P1S_int32_equal] 1*240316635=240316635 @63g
[LEDGER-CITE:P1S_int32_or] 1*17809424=17809424 @32g
[LEDGER-CITE:P1S_int32_select] 1*425767334=425767334 @96g
[LEDGER-CITE:P1S_int32_subtract] 1*2207746=2207746 @154g
[LEDGER-CITE:P1S_int32_ucompare] 1*9396364=9396364 @125g
[LEDGER-CITE:P1S_mem_r256_ab11] 1*8867849=8867849 @1572096g
[LEDGER-CITE:P1S_mem_r256_ab13] 1*44339245=44339245 @6290688g
[LEDGER-CITE:P1S_mem_w256_ab11] 1*4452356=4452356 @1576958g
[LEDGER-CITE:P1S_mem_w256_ab13] 1*22261780=22261780 @6307838g
[LEDGER-CITE:P2_int32_add] (35184372088832*320+634000000000000*12+19820000000000*2+320000000*1+1200000*310970)=18907012552426240 *191826191697709 @154g
[LEDGER-CITE:P2_int32_and] (35184372088832*90+634000000000000*18+19820000000000*7+320000000*12+1200000*1857504)=14719566332794880 *191826191697709 @32g
[LEDGER-CITE:P2_int32_equal] (35184372088832*48+634000000000000*18+19820000000000*1+320000000*5+1200000*1500)=13120673260263936 *191826191697709 @63g
[LEDGER-CITE:P2_int32_or] (35184372088832*210+634000000000000*12+19820000000000*1+1200000*797792)=15017495489054720 *191826191697709 @32g
[LEDGER-CITE:P2_int32_select] (35184372088832*64+19820000000000*7+320000000*17+1200000*828)=2390546247285248 *191826191697709 @96g
[LEDGER-CITE:P2_int32_subtract] (35184372088832*16+35184372088832*900+634000000000000*6+1200000*400)=36032885313370112 *191826191697709 @154g
[LEDGER-CITE:P2_int32_ucompare] (35184372088832*120+634000000000000*24+19820000000000*1+320000000*1+1200000*65908)=19458024060259840 *191826191697709 @125g
[LEDGER-CITE:P2_int32_xor] (35184372088832*240+1200000*13147008)=8460025710919680 *191826191697709 @32g
[LEDGER-CITE:P2_int64_add] (1*35184372088834+634000000000000*1+19820000000000*1)=689004372088834 *191826191697709 @314g
[LEDGER-CITE:P2_int64_and] (1*2+35184372088832*3+1200000*2)=105553118666498 *191826191697709 @64g
[LEDGER-CITE:P2_int64_equal] (1*3)=3 *191826191697709 @127g
[LEDGER-CITE:P2_int64_or] (1200000*1)=1200000 *191826191697709 @64g
[LEDGER-CITE:P2_int64_ucompare] (1*35184372088836+35184372088832*72+634000000000000*7+19820000000000*1)=7026279162484740 *191826191697709 @253g
[LEDGER-CITE:P2_mem_r256_ab11] (320000000*1)=320000000 *191826191697709 @1572096g
[LEDGER-CITE:P2_mem_r256_ab13] (19820000000000*1+320000000*1+1200000*4)=19820324800000 *191826191697709 @6290688g
[LEDGER-CITE:P2SUP_int32_add] (400000000000000000*485776+3500000000000000000*84+3500000000000000000*75497536+12000000000000000000*80+3500000000000000000*75498304+11000000000000000000*715980808+8000000000000000000*1324+2500000000000000000*2211231072)=13932558164400000000000000000 *2976 @154g
[LEDGER-CITE:P2SUP_int32_and] (400000000000000000*320064+3500000000000000000*1657+3500000000000000000*171970240+12000000000000000000*1655+3500000000000000000*171971584+11000000000000000000*1289912388+8000000000000000000*2451+2500000000000000000*4636576384)=26984446905100000000000000000 *2976 @32g
[LEDGER-CITE:P2SUP_int32_equal] (400000000000000000*361792+3500000000000000000*34+3500000000000000000*58720768+12000000000000000000*34+3500000000000000000*58721024+11000000000000000000*219496704+8000000000000000000*292+2500000000000000000*656891735)=4467886933300000000000000000 *2976 @63g
[LEDGER-CITE:P2SUP_int32_or] (400000000000000000*350000+3500000000000000000*640+3500000000000000000*50332928+12000000000000000000*640+3500000000000000000*50332928+11000000000000000000*398098432+8000000000000000000*516+2500000000000000000*1246201964)=7847072206000000000000000000 *2976 @32g
[LEDGER-CITE:P2SUP_int32_select] (400000000000000000*361792+3500000000000000000*423+3500000000000000000*25167168+12000000000000000000*423+3500000000000000000*25167616+11000000000000000000*455606528+8000000000000000000*1543+2500000000000000000*1039610067)=7787032336800000000000000000 *2976 @96g
[LEDGER-CITE:P2SUP_int32_subtract] (3500000000000000000*42+3500000000000000000*50331648+12000000000000000000*30+3500000000000000000*50333440+11000000000000000000*550830080+8000000000000000000*786+2500000000000000000*1313266244)=9694631093000000000000000000 *2976 @154g
[LEDGER-CITE:P2SUP_int32_ucompare] (400000000000000000*601009+3500000000000000000*74+3500000000000000000*25165894+12000000000000000000*74+3500000000000000000*25166154+11000000000000000000*396787724+8000000000000000000*40+2500000000000000000*830858120)=6618214302600000000000000000 *2976 @125g
[LEDGER-CITE:P2SUP_int32_xor] (400000000000000000*65536+3500000000000000000*798+3500000000000000000*41944448+12000000000000000000*792+3500000000000000000*41945856+11000000000000000000*522158080+8000000000000000000*526+2500000000000000000*964991128)=8449875483400000000000000000 *2976 @32g
[LEDGER-CITE:P2SUP_int64_add] (400000000000000000*1+3500000000000000000*1+3500000000000000000*1+12000000000000000000*1+3500000000000000000*1+11000000000000000000*41943041+8000000000000000000*1+2500000000000000000*1)=461373484400000000000000000 *2976 @314g
[LEDGER-CITE:P2SUP_int64_and] (3500000000000000000*256+3500000000000000000*800+12000000000000000000*256+3500000000000000000*800+11000000000000000000*41943040+2500000000000000000*2)=461383013000000000000000000 *2976 @64g
[LEDGER-CITE:P2SUP_int64_equal] (3500000000000000000*32+3500000000000000000*4194369+12000000000000000000*32+3500000000000000000*4194369)=29361079000000000000000000 *2976 @127g
[LEDGER-CITE:P2SUP_int64_or] (3500000000000000000*352+3500000000000000000*896+12000000000000000000*352+3500000000000000000*896+11000000000000000000*43778048)=481570256000000000000000000 *2976 @64g
[LEDGER-CITE:P2SUP_int64_select] (3500000000000000000*256+3500000000000000000*512+12000000000000000000*256+3500000000000000000*512)=7552000000000000000000 *2976 @192g
[LEDGER-CITE:P2SUP_int64_ucompare] (400000000000000000*1+3500000000000000000*2+3500000000000000000*2+12000000000000000000*6+3500000000000000000*4+11000000000000000000*4+8000000000000000000*3+2500000000000000000*2)=173400000000000000000 *2976 @253g
[LEDGER-CITE:P2SUP_mem_r256_ab11] (2500000000000000000*1153)=2882500000000000000000 *2976 @1572096g
[LEDGER-CITE:P2SUP_mem_r256_ab13] (2500000000000000000*13829)=34572500000000000000000 *2976 @6290688g
[LEDGER-CITE:P2SUP_mem_r256_ab4] (11000000000000000000*32+8000000000000000000*1)=360000000000000000000 *2976 @11520g
[LEDGER-CITE:P2SUP_mem_r256_ab5] (400000000000000000*32+3500000000000000000*1+3500000000000000000*64+12000000000000000000*1+3500000000000000000*128)=700300000000000000000 *2976 @23808g
[LEDGER-CITE:P2SUP_mem_r32_ab5] (2500000000000000000*207692544)=519231360000000000000000000 *2976 @2976g
[LEDGER-CITE:P2SUP_mem_r64_ab5] (3500000000000000000*4194368+3500000000000000000*4194368+2500000000000000000*32)=29360656000000000000000000 *2976 @5952g
[LEDGER-CITE:P2SUP_mem_r8_ab5] (3500000000000000000*4194304+3500000000000000000*4194304+2500000000000000000*207692544)=548591488000000000000000000 *2976 @744g
[LEDGER-CITE:P2SUP_mem_w256_ab11] (2500000000000000000*1)=2500000000000000000 *2976 @1576958g
[LEDGER-CITE:P2SUP_mem_w256_ab13] (2500000000000000000*5)=12500000000000000000 *2976 @6307838g
[LEDGER-CITE:P2SUP_mem_w256_ab4] (11000000000000000000*32)=352000000000000000000 *2976 @12318g
[LEDGER-CITE:P2SUP_mem_w256_ab5] (400000000000000000*32+3500000000000000000*64+3500000000000000000*64)=460800000000000000000 *2976 @24638g
[LEDGER-CITE:P2SUP_mem_w32_ab5] (2500000000000000000*32)=80000000000000000000 *2976 @3134g
[LEDGER-CITE:P2SUP_mem_w64_ab5] (3500000000000000000*64+3500000000000000000*64+2500000000000000000*32)=528000000000000000000 *2976 @6206g
[LEDGER-CITE:P2SUP_mem_w8_ab5] (3500000000000000000*8388608+3500000000000000000*8388608+2500000000000000000*415385089)=1097182978500000000000000000 *2976 @830g

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_ch35.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == ca8f904f56e8cf17a852df3f94907438defefe052e395898a99681831fc5cdcf` (`139,491` bytes).

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#define P1_SUPER_WINS 4398046511104ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
#define P1_CAP_B1_HI 0x0CD00000u
#define P1_CAP_B2_HI 0x0A100000u
#define P1_CAP_B3_HI 0x08200000u
#define P1_CAP_B4_HI 0x05A00000u
#define P1_CAP_B6_HI 0x02D00000u
#define P1_CAP_B12_HI 0x002C0000u
#define P1_CAP_NLO2_HI 0x31600000u
#define P1_CAP_NLO1_HI 0x22000000u
#define P1_CAP_HI20_HI 0x02800000u
#define P1_CAP_F13_WIN 4000000u
#define P1_CAP_F12_BW 1500000u
#define P1_SUP_EQ12 170000000000000000ULL
#define P1_SUP_EXT11 40000000000000ULL
#define P1_SUP_BW_EQ10 15000000000000ULL
#define P1_SUP_EQ10 250000000000ULL
#define P1_SUP_S3_CALLS 100000000000000ULL
#define P1_SUP_CHEQ2 10000000000000ULL
#define P1_SUP_R5 4000000000000ULL
#define P2_SUP_RECON_E12 400000000000000000ULL
#define P2_SUP_RECON_F12 3500000000000000000ULL
#define P2_SUP_RECON_E11 3500000000000000000ULL
#define P2_SUP_RECON_B10 12000000000000000000ULL
#define P2_SUP_RECON_E10 3500000000000000000ULL
#define P2_SUP_RECON_S3C 11000000000000000000ULL
#define P2_SUP_RECON_CH2 8000000000000000000ULL
#define P2_SUP_RECON_R5 2500000000000000000ULL
#define LFSR4_TICK(lo4, hi) do { \
(lo4)=((lo4)>>1u)|((((lo4)^((lo4)>>1u))&1u)<<3u);\
if((lo4)==1u) (hi)++;\
} while(0)
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS 16u
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 16u
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS 268435456u
#endif
#ifndef P1_CAP_B0
#define P1_CAP_B0 0x0C400000u
#define P1_CAP_B2 0x0A000000u
#define P1_CAP_B6 0x05000000u
#define P1_CAP_B12 0x00800000u
#define P1_CAP_BW_FREE_LO 0x24000000u
#define P1_CAP_BW_FIX_LO 0x08400000u
#endif
#ifndef P1_CAP_EQ13
#endif
#ifndef P1_CAP_F13
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 250000u
#endif
#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12 1500000u
#endif
#ifndef P1_CAP_BW_EQ10
#define P1_CAP_BW_EQ10 4096u
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10 128u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 256u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_CAP_S3_CALLS
#define P1_CAP_S3_CALLS 192u
#endif
#ifndef P1_CAP_CHEQ2
#define P1_CAP_CHEQ2 2048u
#endif
#ifndef P1_CAP_R5
#define P1_CAP_R5 65u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_TRIAL_DFS_CAP
#endif
#ifndef P1_F12_DFS_ITERS
#endif
#ifndef P1_SUBWIN_DFS_ITERS
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_OUT_CAP_R13
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 41943040u
#define P1_S3_TOT_LEAVES 6400000u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP 33554432u
#define P1_W6_DFS_ITERS 207692544u
#endif
#define R40_WIN_DRAWS 65536u
#define R40_BATCH_DRAWS 16384u
#define R40_BATCHES_WIN 4u
#define R40_CORE_CHUNKS 9u
#define R40_CHUNK_CORES 4096u
#define R40_WIN_CHUNK_D 3072u
#define R40_MRG_ACTIVE 7168u
#define R40_MAX_CORES 36864u
#define R40_SORT_PAD 65536u
#define R40_CORE_W256 4608u
#define R40_CHUNK_W256 512u
#define R40_HI8_W256 1152u
#define R40_CAP_A27_MACRO 634000000000000ULL
#define R40_CAP_A32_MACRO 19820000000000ULL
#define R40_CAP_A48_MACRO 320000000u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_G1_MACRO 1200000u
#define R40_CAP_W15_COMP 64u
#define P1_G_WIN_HI 0x000000000000004CULL
#define P1_G_WIN_LO 0x1CD59CC682C5D567ULL
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x0000AE770403C72DULL
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K40_0 0x428a2f98u
#define SHA256_K40_1 0x71374491u
#define SHA256_K40_2 0xb5c0fbcfu
#define SHA256_K40_3 0xe9b5dba5u
#define SHA256_K40_4 0x3956c25bu
#define SHA256_K40_5 0x59f111f1u
#define SHA256_K40_6 0x923f82a4u
#define SHA256_K40_7 0xab1c5ed5u
#define SHA256_K40_8 0xd807aa98u
#define SHA256_K40_9 0x12835b01u
#define SHA256_K40_10 0x243185beu
#define SHA256_K40_11 0x550c7dc3u
#define SHA256_K40_12 0x72be5d74u
#define SHA256_K40_13 0x80deb1feu
#define SHA256_K40_14 0x9bdc06a7u
#define SHA256_K40_15 0xc19bf174u
#define SHA256_K40_16 0xe49b69c1u
#define SHA256_K40_17 0xefbe4786u
#define SHA256_K40_18 0x0fc19dc6u
#define SHA256_K40_19 0x240ca1ccu
#define SHA256_K40_20 0x2de92c6fu
#define SHA256_K40_21 0x4a7484aau
#define SHA256_K40_22 0x5cb0a9dcu
#define SHA256_K40_23 0x76f988dau
#define SHA256_K40_24 0x983e5152u
#define SHA256_K40_25 0xa831c66du
#define SHA256_K40_26 0xb00327c8u
#define SHA256_K40_27 0xbf597fc7u
#define SHA256_K40_28 0xc6e00bf3u
#define SHA256_K40_29 0xd5a79147u
#define SHA256_K40_30 0x06ca6351u
#define SHA256_K40_31 0x14292967u
#define SHA256_K40_32 0x27b70a85u
#define SHA256_K40_33 0x2e1b2138u
#define SHA256_K40_34 0x4d2c6dfcu
#define SHA256_K40_35 0x53380d13u
#define SHA256_K40_36 0x650a7354u
#define SHA256_K40_37 0x766a0abbu
#define SHA256_K40_38 0x81c2c92eu
#define SHA256_K40_39 0x92722c85u
#define B31_DK 0x80000000u
typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u64 win_lo;u32 win_hi,sub,blk,pair,half,idx;u32 w13,w12,i12;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core112_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;
} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_wlo12,d_mode,d_A0,d_B0;u32 x_s19,x_wlo19,x_sheet,x_w16;u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u64 win_lo;u32 win_hi,sub,blk,pair,half,idx;
} eq13_hi_ctx_t;
#define PREPROC_P0_TR 32u
#define PREPROC_P2_Q10 512u
#define PREPROC_P2_Q9 128u
#define PREPROC_P3_M13 32768u
#define PREPROC_P3_Q13 1024u
#define PREPROC_P3_Q12 1024u
#define PREPROC_P5_W16_LIM 8192u
#define PREPROC_P5_RING 256u
#define PREPROC_E3_CAP 24u
#define PREPROC_REF2_CAP 256u
typedef struct {
u32 ring_ca,ring_ce,ring_apm,w16_ref,w15_l,w14_l,w4_ref,w5_ref;u32 dw15,dw14,dw13,dw12,dw11,dw10,dw9,dw4;u32 f13_vm0,f13_vv0,f13_vm1,f13_vv1,f13_vm2,f13_vv2,f12_vm,f12_vv;u32 core_xa,core_me4_2q,core_ve4_2q,core_m_a19,core_a1_19,core_a2_19;u32 core_m_e20,core_e1_20,core_e2_20,core_m_e19,core_e1_19,core_e2_19,core_de18,core_de18_xor;u32 cg25_mask_u0,cg25_val_u0,cg25_mask_u2,cg25_val_u2,cg25_mask_u4;u32 k6_0,k6_1,k6_2,k6_3,k6_4,k6_5;u32 img0,img1,img2,img3,img4,img5,img6,img7;
} preproc_sel_t;
typedef struct {
u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs;
} pp_gf32_t;
static preproc_sel_t g_pre_sel;
static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_ring_ca,g_pre_ring_ce,g_pre_ring_apm,g_pre_w16_ref,g_pre_w15_l,g_pre_w14_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw13,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw9,g_pre_dw4;
static u32 g_pre_f13_vm0,g_pre_f13_vv0,g_pre_f13_vm1,g_pre_f13_vv1,g_pre_f13_vm2,g_pre_f13_vv2,g_pre_f12_vm,g_pre_f12_vv;
static u32 g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q,g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20,g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_e2_19;
static u32 g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_img0,g_pre_img1,g_pre_img2,g_pre_img3,g_pre_img4,g_pre_img5,g_pre_img6,g_pre_img7;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r,g_pre_kw14l,g_pre_kw14r,g_pre_kw13r_m1,g_pre_rhs_c;
static f12_surv_t g_surv_f12;
static eq13_hi_ctx_t g_eq13_ctx;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u;
static u32 g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;
static blk8_u32_t g_c_A38[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay0[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay1[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay2[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay3[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_a39_hi8[R40_HI8_W256] __attribute__((aligned(32)));
static u32 g_ncores=0u;
static u32 g_draw_orig_lo[R40_BATCH_DRAWS / 2u] __attribute__((aligned(32)));
static u32 g_draw_orig_hi[R40_BATCH_DRAWS / 8u] __attribute__((aligned(32)));
static u32 g_draw_k[R40_BATCH_DRAWS] __attribute__((aligned(32)));
static u32 g_mrg_k[R40_MRG_ACTIVE] __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u32 g_blk_hi20_l4=1u;
static u32 g_blk_hi20_hi=0u;
static u32 g_win_f13=0u;
static u32 g_win_f12=0u;
static u64 g_sup_eq12=0ULL;
static u64 g_sup_f12_p2=0ULL;
static u64 g_sup_ext11=0ULL;
static u64 g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL;
static u64 g_sup_s3_calls=0ULL;
static u64 g_sup_cheq2=0ULL;
static u64 g_sup_r5=0ULL;
static u32 g_macro_g1=0u;
static u64 g_macro_a27=0ULL;
static u64 g_macro_a32=0ULL;
static u32 g_macro_a48=0u;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=( idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=( idx&1u)?(x>>1u):x;
return x&1u;
}
LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&15u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_c_A38(u32 idx){ return sel8_u32(g_c_A38[idx>>3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay2(u32 idx){ return sel8_u32(g_pay2[idx>>3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay3(u32 idx){ return sel8_u32(g_pay3[idx>>3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_a39_hi8(u32 idx){
u32 v=sel8_u32(g_a39_hi8[idx>>5u],(idx>>2u)&7u);u32 s=idx&3u;
return (s==0u)?(v&0xFFu):((s==1u)?((v>>8u)&0xFFu):((s==2u)?((v>>16u)&0xFFu):(v>>24u)));
}
LOCAL_NOINLINE core112_t rd_core_pay(u32 idx){
u32 w=idx>>3u,l=idx&7u;core112_t p;p.p0=sel8_u32(g_pay0[w],l);p.p1=sel8_u32(g_pay1[w],l);p.p2=sel8_u32(g_pay2[w],l);p.p3=sel8_u32(g_pay3[w],l);
return p;
}
LOCAL_NOINLINE void wr_core_slot(u32 idx,u32 a38,u32 a39_hi8,core112_t p){
u32 w=idx>>3u,l=idx&7u;g_c_A38[w]=upd8_u32(g_c_A38[w],l,a38);g_pay0[w]=upd8_u32(g_pay0[w],l,p.p0);g_pay1[w]=upd8_u32(g_pay1[w],l,p.p1);g_pay2[w]=upd8_u32(g_pay2[w],l,p.p2);g_pay3[w]=upd8_u32(g_pay3[w],l,p.p3);u32 hw=idx>>5u,hl=(idx>>2u)&7u,s=idx&3u;blk8_u32_t hb=g_a39_hi8[hw];u32 cur_v=sel8_u32(hb,hl),b8=a39_hi8&0xFFu;u32 new_v=(s==0u)?((cur_v&0xFFFFFF00u)|b8)
: ((s==1u)?((cur_v&0xFFFF00FFu)|(b8<<8u))
: ((s==2u)?((cur_v&0xFF00FFFFu)|(b8<<16u))
: ((cur_v&0x00FFFFFFu)|(b8<<24u))));g_a39_hi8[hw]=upd8_u32(hb,hl,new_v);
}
ALWAYS_INLINE core112_t pack_core112(u32 win_hi,u64 win_lo,u32 sub,u32 blk,u32 pair,u32 half,u32 idx,u32 a39_lo17){
core112_t p;p.p0=(u32)win_lo;p.p1=(u32)(win_lo>>32u);p.p2=(((a39_lo17>>16u)&1u)<<31u)|((win_hi&0x7Fu)<<24u)|((sub&0xFu)<<20u)|((blk&0xFu)<<16u)|((pair&0x7FFFu)<<1u)|(half&1u);p.p3=((a39_lo17&0xFFFFu)<<16u)|(idx&0xFFFFu);
return p;
}
#define CHACHA20_QR(a, b, c, d) do { \
(a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);\
(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);\
(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);\
(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u);\
} while(0)
LOCAL_NOINLINE blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
u32 st0=0x61707865u,st1=0x3320646eu,st2=0x79622d32u,st3=0x6b206574u;u32 st4=g_coin0,st5=g_coin1,st6=g_coin2,st7=g_coin3;u32 st8=g_coin4,st9=g_coin5,st10=g_coin6,st11=g_coin7;u32 st12=c0,st13=c1,st14=c2,st15=c3;u32 x0=st0,x1=st1,x2=st2,x3=st3,x4=st4,x5=st5,x6=st6,x7=st7;u32 x8=st8,x9=st9,x10=st10,x11=st11,x12=st12,x13=st13,x14=st14,x15=st15;
for (u32 r=0u;r<10u;r++){
CHACHA20_QR(x0,x4,x8,x12);CHACHA20_QR(x1,x5,x9,x13);CHACHA20_QR(x2,x6,x10,x14);CHACHA20_QR(x3,x7,x11,x15);CHACHA20_QR(x0,x5,x10,x15);CHACHA20_QR(x1,x6,x11,x12);CHACHA20_QR(x2,x7,x8,x13);CHACHA20_QR(x3,x4,x9,x14);
}
blk16_t out;out.w[0]=x0+st0;out.w[1]=x1+st1;out.w[2]=x2+st2;out.w[3]=x3+st3;out.w[4]=x4+st4;out.w[5]=x5+st5;out.w[6]=x6+st6;out.w[7]=x7+st7;out.w[8]=x8+st8;out.w[9]=x9+st9;out.w[10]=x10+st10;out.w[11]=x11+st11;out.w[12]=x12+st12;out.w[13]=x13+st13;out.w[14]=x14+st14;out.w[15]=x15+st15;
return out;
}
#undef CHACHA20_QR
ALWAYS_INLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return (x<<16u)|(x>>16u);
}
ALWAYS_INLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
ALWAYS_INLINE u32 krey32_step20(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=(t1^t2^t3)&0xFFFFFu;u32 n1=(t1^(a90&a91)^b77^vw)&0xFFFFFu;u32 n2=(t2^(b81&b82)^c86)&0xFFFFFu;u32 n3=(t3^(c108&c109)^a68)&0xFFFFFu;s->a2=(s->a2>>20u)|(s->a1<<12u);s->a1=(s->a1>>20u)|(s->a0<<12u);s->a0=(s->a0>>20u)|(n3<<12u);
s->b2=(s->b2>>20u)|(s->b1<<12u);s->b1=(s->b1>>20u)|(s->b0<<12u);s->b0=(s->b0>>20u)|(n1<<12u);s->c3=(s->c3>>20u)|(s->c2<<12u);s->c2=(s->c2>>20u)|(s->c1<<12u);s->c1=(s->c1>>20u)|(s->c0<<12u);s->c0=(s->c0>>20u)|(n2<<12u);u32 rk0=(s->k0>>20u)|(s->k1<<12u),rk1=(s->k1>>20u)|(s->k2<<12u);u32 rk2=(s->k2>>20u)|(s->k3<<12u),rk3=(s->k3>>20u)|(s->k0<<12u);s->k0=rk0;s->k1=rk1;s->k2=rk2;s->k3=rk3;u32 rv0=(s->v0>>20u)|(s->v1<<12u),rv1=(s->v1>>20u)|(s->v2<<12u);u32 rv2=(s->v2>>20u)|(s->v3<<12u),rv3=(s->v3>>20u)|(s->v0<<12u);s->v0=rv0;s->v1=rv1;s->v2=rv2;s->v3=rv3;
return z;
}
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE p1_outer_t unpack_outer_148b(u32 z0,u32 z1,u32 z2,u32 z3,u32 z4){
p1_outer_t o;u32 u0=(((z4>>8u)&0x1u)<<1u)|(((z4>>9u)&0x1u)<<3u)|(((z4>>10u)&0x1u)<<5u)|(((z4>>11u)&0x1u)<<8u)|(((z4>>12u)&0x1u)<<11u)|(((z4>>13u)&0x7u)<<13u)|(((z4>>16u)&0x1u)<<17u)|(((z4>>17u)&0x1u)<<22u)|(((z4>>18u)&0x1u)<<24u)|(((z4>>19u)&0x1u)<<26u);u32 u1=((z2>>27u)&0x1Fu)|((z3&0x1u)<<5u)|(((z3>>1u)&0x3u)<<7u)|(((z3>>3u)&0xFFu)<<10u)|(((z3>>11u)&0x1u)<<19u)|(((z3>>12u)&0xFu)<<21u)|(((z3>>16u)&0x7u)<<26u)|(((z3>>19u)&0x3u)<<30u);u32 u2=((z3>>21u)&0x3u)|(((z3>>23u)&0x1u)<<3u)|(((z3>>24u)&0x3u)<<5u)|(((z3>>26u)&0x1u)<<8u)|(((z3>>27u)&0x1u)<<11u)|(((z3>>28u)&0x3u)<<14u)|(((z3>>30u)&0x3u)<<17u)|((z4&0x1u)<<20u)|(((z4>>1u)&0x1u)<<22u)|(((z4>>2u)&0xFu)<<24u)|(((z4>>6u)&0x1u)<<29u)|(((z4>>7u)&0x1u)<<31u);
u32 u3=((z1>>30u)&0x3u)|((z2&0x7Fu)<<2u)|(((z2>>7u)&0xFFu)<<10u)|(((z2>>15u)&0x3FFu)<<19u)|(((z2>>25u)&0x3u)<<30u);u32 u4=(z1&0x1FFu)|(((z1>>9u)&0xFFFFFu)<<10u)|(((z1>>29u)&0x1u)<<31u);o.A15=(u0&g_pre_u0_keep)|g_pre_u0_set;u32 db=u1&g_pre_m_a19_inv;o.AL14=db|g_pre_core_a1_19;o.AR14=db|g_pre_core_a2_19;u32 gb=(u2&g_pre_u2_keep)|g_pre_cg25_val_u2;o.EL15=gb|g_pre_core_e1_20;o.ER15=gb|g_pre_core_e2_20;u32 hb=u3&g_pre_m_e19_inv;o.EL14=hb|g_pre_core_e1_19;o.ER14=hb;o.ER13=u4|g_pre_cg25_mask_u4;o.EL13=o.ER13^g_pre_core_de18_xor;o.AL13=z0;o.AR13=z0^B31_DK;
return o;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
LOCAL_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
LOCAL_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
LOCAL_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
LOCAL_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
LOCAL_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
ALWAYS_INLINE u32 pp_s1_T(u32 m){ return ((m<<17u)|(m>>15u))^((m<<19u)|(m>>13u))^(m<<10u);}
LOCAL_NOINLINE u32 pp_carry_compat(u32 d,u32 x){
u32 c=d^x;
return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);
}
LOCAL_NOINLINE u32 pp_popcnt32(u32 x){
x=x-((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x=x+(x>>8u);x=x+(x>>16u);
return x&63u;
}
ALWAYS_INLINE u32 pp_parity32(u32 x){
x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;
return x&1u;
}
LOCAL_NOINLINE u32 pp_msb32(u32 x){
x|=x>>1u;x|=x>>2u;x|=x>>4u;x|=x>>8u;x|=x>>16u;
return x^(x>>1u);
}
LOCAL_NOINLINE u32 pp_pow2_dim(void){
u32 dim=32u-pp_popcnt32(g_pp_gf.pv),res=1u;
for (u32 k=0u;k<dim&&k<31u;k++) res <<= 1u;
return res;
}
LOCAL_NOINLINE u32 pp_scatter(u32 free_mask,u32 idx){
u32 res=0u,bit=1u;
for (u32 k=0u;k<32u;k++){
if(free_mask&bit){ if(idx&1u) res|=bit;idx >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_carry_path_ref(u32 d,u32 c_ref,u32 flip_mask){
u32 x=0u,c=0u,bit=1u;
for (u32 b=0u;b<31u;b++){
u32 db=(d&bit)!=0u?1u:0u;u32 xb=db^c;
if(xb){
x|=bit;u32 rn=(c_ref&(bit<<1u))!=0u?1u:0u;c=((flip_mask&bit)!=0u)?(rn^1u):rn;
} else {
c=db;
}
bit <<= 1u;
}
if(((d>>31u)^c)&1u) x|=0x80000000u;
return x;
}
LOCAL_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){
if(i<8u){
if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);
return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);
}
if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);
return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);
}
if(i<24u){
if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);
return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);
}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
LOCAL_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;
else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;
else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;
else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;
else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;
else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;
else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;
else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;
else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
LOCAL_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){
if(g_pp_gf.pv&bm){
m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));
} else {
pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;
return 1u;
}
}
bm >>= 1u;
}
return (u32)(vm==0u);
}
LOCAL_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){
u32 row=pp_gf_get(idx);
if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;
}
bm <<= 1u;
}
return x;
}
LOCAL_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(fm&bit) vary|=(pp_gf_solve(bit)^w0);
bit <<= 1u;
}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
LOCAL_NOINLINE u32 pp_apply_s0_poly(u32 im,u32 y){
u32 a=0u,c=y;
for (u32 k=0u;k<32u;k++){
if(im&1u) a^=c;
im >>= 1u;c=s0(c);
}
return a;
}
LOCAL_NOINLINE u32 pp_signed_pat(u32 mask,u32 pat){
u32 res=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(mask&bit){ res=(pat&1u)?(res-bit):(res+bit);pat >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_build_sheet(u32 is_s1,u32 d,u32 x,u32 tgt){
u32 y=is_s1?s1(x):s0(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(is_s1?pp_s1_T(bit):pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_build_both(u32 d,u32 x,u32 t0,u32 t1){
u32 y0=s0(x),y1=s1(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(t0,y0)||!pp_carry_compat(t1,y1)) return 0u;
pp_gf_init();u32 cx=d^x,c0=t0^y0,c1=t1^y1,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y0&bit){ if(!pp_gf_add(pp_s0_T(bit),((c0>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y1&bit){ if(!pp_gf_add(pp_s1_T(bit),((c1>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_sheet_cnt(u32 d_path,u32 xk,u32 d_other,u32 im_s0){
u32 ok=im_s0?pp_build_sheet(0u,d_other,pp_apply_s0_poly(im_s0,xk),d_path)
: pp_build_sheet(0u,d_path,xk,d_other);
return ok?pp_pow2_dim():0u;
}
LOCAL_NOINLINE u32 pp_carry_union(u32 d_path,u32 c_ref,u32 d_other,u32 im_s0,u32 cap){
u32 tot=0u,ns=0u;u32 x0=pp_carry_path_ref(d_path,c_ref,0u);tot+=pp_sheet_cnt(d_path,x0,d_other,im_s0);u32 bit1=1u;
for (u32 b1=0u;b1<31u&&ns<cap;b1++){
if(x0&bit1){
u32 x1=pp_carry_path_ref(d_path,c_ref,bit1);ns++;tot+=pp_sheet_cnt(d_path,x1,d_other,im_s0);u32 bit2=bit1<<1u;
for (u32 b2=b1+1u;b2<31u&&ns<cap;b2++){
if(x1&bit2){
u32 m12=bit1|bit2;u32 x2=pp_carry_path_ref(d_path,c_ref,m12);ns++;tot+=pp_sheet_cnt(d_path,x2,d_other,im_s0);u32 bit3=bit2<<1u;
for (u32 b3=b2+1u;b3<31u&&ns<cap;b3++){
if(x2&bit3){
u32 m123=m12|bit3;u32 x3=pp_carry_path_ref(d_path,c_ref,m123);ns++;tot+=pp_sheet_cnt(d_path,x3,d_other,im_s0);
if(im_s0){
u32 bit4=bit3<<1u;
for (u32 b4=b3+1u;b4<31u&&ns<cap;b4++){
if(x3&bit4){
u32 x4=pp_carry_path_ref(d_path,c_ref,m123|bit4);ns++;tot+=pp_sheet_cnt(d_path,x4,d_other,im_s0);
}
bit4 <<= 1u;
}
}
}
bit3 <<= 1u;
}
}
bit2 <<= 1u;
}
}
bit1 <<= 1u;
}
return tot;
}
LOCAL_NOINLINE u32 pp_sheet_union_2c(u32 d,u32 x,u32 tgt){
u32 tot=0u;
if(pp_build_sheet(0u,d,x,tgt)) tot+=pp_pow2_dim();
u32 bit=1u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if(x&bit){
if((x&b1)==0u){
u32 x1=x^b1;
if(pp_build_sheet(0u,d,x1,tgt)) tot+=pp_pow2_dim();
if(b<30u){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,d,x2,tgt)) tot+=pp_pow2_dim();
}
} else if(b<30u&&(x&(bit<<2u))==0u){
u32 xc=x^b1^(bit<<2u);
if(pp_build_sheet(0u,d,xc,tgt)) tot+=pp_pow2_dim();
if(b<29u&&(x&(bit<<3u))==0u){
u32 xc3=xc^(bit<<3u);
if(pp_build_sheet(0u,d,xc3,tgt)) tot+=pp_pow2_dim();
}
}
}
bit <<= 1u;
}
return tot;
}
ALWAYS_INLINE u32 pp_try_k6(u32 w15_0,u32 dw15,u32 t15_0,u32 t15_1,u32 v,u32 cg_forbid,u32 s1_e1){
if((v&cg_forbid)!=0u||(S1(v)&s1_e1)!=0u) return 0u;
if(ds0_add(w15_0^v,dw15)!=t15_0||ds1_add(w15_0^v,dw15)!=t15_1) return 0u;
u32 opv=g_pp_gf.pv;(void)pp_gf_add(v,0u);
return (u32)(g_pp_gf.pv!=opv);
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
u32 dk=B31_DK;u32 im_s0=0u,seed=1u;
for (u32 tr=0u;tr<PREPROC_P0_TR;tr++){
pp_gf_init();u32 bit=1u;
for (u32 b=0u;b<32u;b++){
u32 row=0u,cur=s0(seed),kbit=1u;
for (u32 k=0u;k<32u;k++){
if(cur&bit) row|=kbit;
cur=s0(cur);kbit <<= 1u;
}
(void)pp_gf_add(row,(seed&bit)!=0u?1u:0u);bit <<= 1u;
}
if(g_pp_gf.pv==0xFFFFFFFFu){ im_s0=pp_gf_solve(0u);break;}
seed=(seed<<1u)^0x1du;
}
if(im_s0==0u) return 0u;
u32 ms0=s0(dk),ms1=s1(dk);u32 r2_dk=(dk>>2u)|(dk<<30u),r11_dk=(dk>>11u)|(dk<<21u);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk);g_pre_sel.core_m_e19=s0_dk;g_pre_sel.core_e1_19=s0_dk;g_pre_sel.core_e2_19=0u;g_pre_sel.core_m_e20=s1s1_dk;g_pre_sel.core_e1_20=s1s1_dk&s0_dk;g_pre_sel.core_e2_20=s1s1_dk&(~s0_dk);g_pre_sel.core_de18=dk-g_pre_sel.core_e1_20;g_pre_sel.core_de18_xor=dk|g_pre_sel.core_e1_20;g_pre_sel.core_m_a19=s0_dk|s1_dk;g_pre_sel.ring_apm=dk|g_pre_sel.core_m_a19;g_pre_sel.core_xa=g_pre_sel.ring_apm;g_pre_sel.core_a2_19=s0_dk|r11_dk;g_pre_sel.core_a1_19=s1_dk&(~r11_dk);u32 core_ve4_1q=g_pre_sel.core_a2_19&(~g_pre_sel.core_e1_20);u32 core_me4_1q=core_ve4_1q|g_pre_sel.core_e2_20;g_pre_sel.core_ve4_2q=core_ve4_1q&(~r11_dk);
g_pre_sel.core_me4_2q=core_me4_1q&(~r11_dk);g_pre_sel.cg25_mask_u4=(dk>>1u)|g_pre_sel.core_e1_20;u32 b_hi=pp_msb32(ms1),b_lo=ms1&(0u-ms1),b_mid=ms1^b_hi^b_lo;g_pre_sel.img0=b_hi+b_mid+b_lo;g_pre_sel.img1=b_hi-b_mid+b_lo;g_pre_sel.img2=b_hi+b_mid-b_lo;g_pre_sel.img3=b_hi-b_mid-b_lo;g_pre_sel.img4=(0u-b_hi)+b_mid+b_lo;g_pre_sel.img5=(0u-b_hi)-b_mid+b_lo;g_pre_sel.img6=(0u-b_hi)+b_mid-b_lo;g_pre_sel.img7=(0u-b_hi)-b_mid-b_lo;u32 dw15=0u-ms0,dw14=s0(ms0);g_pre_sel.dw15=dw15;g_pre_sel.dw14=dw14;u32 dw11=g_pre_sel.img6;u32 x11=dw11^(0u-(b_hi<<1u));u32 x12=pp_apply_s0_poly(im_s0,x11<<1u);u32 x14_msb=pp_msb32(dw14),x14=dw14^(x14_msb<<1u)^(x14_msb>>1u);g_pre_sel.dw11=dw11;u32 x10=s1(ms0),y10=s0(x10);u32 top0_d10=0u,top0_f11=0u,top0_p10=33u;
u32 top1_d10=0u,top1_f11=0u,top1_p10=33u;
for (u32 q10=0u;q10<PREPROC_P2_Q10;q10++){
u32 d10=pp_signed_pat(x10,q10);
if((d10&dk)!=0u||!pp_carry_compat(d10,x10)) continue;
if(!pp_build_both(dw15,ms0,0u-dw14,0u-d10)) continue;
u32 f11=pp_carry_union(dw11,dw11,0u-d10,0u,PREPROC_E3_CAP);u32 p10=pp_popcnt32(d10);
if(f11>top0_f11||(f11==top0_f11&&(p10<top0_p10||(p10==top0_p10&&d10<top0_d10)))){
top1_f11=top0_f11;top1_p10=top0_p10;top1_d10=top0_d10;top0_f11=f11;top0_p10=p10;top0_d10=d10;
} else if(f11>top1_f11||(f11==top1_f11&&(p10<top1_p10||(p10==top1_p10&&d10<top1_d10)))){
top1_f11=f11;top1_p10=p10;top1_d10=d10;
}
}
if(top0_f11==0u) return 0u;
u32 best_dw10=0u,best_dw9=0u,best_t16=0u,best_prod=0u;
for (u32 c_i=0u;c_i<2u;c_i++){
u32 d10_c=(c_i==0u)?top0_d10:top1_d10;u32 f11_c=(c_i==0u)?top0_f11:top1_f11;
if(f11_c==0u) continue;
u32 c_dw9=0u,c_t16=0u,c_dim10=0u,c_popd9=33u;
for (u32 q9=0u;q9<PREPROC_P2_Q9;q9++){
u32 t16=pp_signed_pat(y10,q9);
if((t16&dk)!=0u) continue;
if(!pp_build_sheet(1u,dw14,x14,t16)) continue;
if(!pp_build_sheet(0u,d10_c,x10,t16)) continue;
u32 dim10=32u-pp_popcnt32(g_pp_gf.pv);u32 d9=dk-t16,popd9=pp_popcnt32(d9);
if(dim10>c_dim10||(dim10==c_dim10&&(popd9<c_popd9||(popd9==c_popd9&&d9<c_dw9)))){
c_dim10=dim10;c_popd9=popd9;c_dw9=d9;c_t16=t16;
}
}
if(c_dim10==0u) continue;
u32 f10_c=pp_carry_union(c_t16,c_t16^y10,d10_c,im_s0,PREPROC_REF2_CAP);u32 ma_c=f11_c>>8u,mb_c=f10_c>>4u,prod_c=0u;
for (u32 mk=0u;mk<16u;mk++){ if(mb_c&1u) prod_c+=ma_c;ma_c <<= 1u;mb_c >>= 1u;}
if(prod_c>best_prod){
best_prod=prod_c;best_dw10=d10_c;best_dw9=c_dw9;best_t16=c_t16;
}
}
if(best_prod==0u) return 0u;
g_pre_sel.dw10=best_dw10;g_pre_sel.dw9=best_dw9;u32 lsb12=x12&(0u-x12),mask_y13=x12|(lsb12<<1u);u32 y13=0u,x13=0u;
for (u32 m=1u;m<PREPROC_P3_M13;m++){
u32 cy=pp_scatter(mask_y13,m);
if(pp_popcnt32(cy)>11u) continue;
u32 cx=pp_apply_s0_poly(im_s0,cy);
if(pp_popcnt32(cx)>11u) continue;
u32 has12=0u,has13=0u;
for (u32 q=0u;q<PREPROC_P3_Q12&&!has12;q++){
u32 d12=pp_signed_pat(cy,q);
if((d12&dk)==0u&&pp_carry_compat(d12,x12)&&pp_carry_compat(0u-d12,cy)){
if(pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) has12=1u;
}
}
if(!has12) continue;
for (u32 q=0u;q<PREPROC_P3_Q13&&!has13;q++){
u32 d13=pp_signed_pat(cx,q);
if((d13&dk)==0u&&pp_carry_compat(d13,cx)){
if(pp_build_both(dw14,x14,0u-d13,best_t16)) has13=1u;
}
}
if(has13){ y13=cy;x13=cx;break;}
}
if(x13==0u||y13==0u) return 0u;
u32 best_dw13=0u,best_dim14=0u,best_pop4=33u;
for (u32 q13=0u;q13<PREPROC_P3_Q13;q13++){
u32 d13=pp_signed_pat(x13,q13);
if((d13&dk)!=0u||!pp_carry_compat(d13,x13)) continue;
if(!pp_build_both(dw14,x14,0u-d13,best_t16)) continue;
u32 dim14=32u-pp_popcnt32(g_pp_gf.pv);u32 dw4_c=0u-d13,pop4=pp_popcnt32(dw4_c);
if(dim14>best_dim14||(dim14==best_dim14&&(pop4<best_pop4||(pop4==best_pop4&&dw4_c<(0u-best_dw13))))){
best_dim14=dim14;best_pop4=pop4;best_dw13=d13;
}
}
if(best_dim14==0u) return 0u;
u32 dw13=best_dw13,dw4=0u-dw13;u32 best_dw12=0u,best_f13=0u,best_dim4=0u,best_f12=0u,best_msb12=0xFFFFFFFFu,best_popn12=33u,best_cw12=99u;
for (u32 q12=0u;q12<PREPROC_P3_Q12;q12++){
u32 d12=pp_signed_pat(y13,q12);
if((d12&dk)!=0u||!pp_carry_compat(d12,x12)||!pp_carry_compat(0u-d12,y13)) continue;
u32 pc12=pp_popcnt32(d12^x12),pc13=pp_popcnt32((0u-d12)^y13);
if(pc12>17u||pc13>17u) continue;
if(!pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) continue;
u32 f12_c=pp_pow2_dim();
if(!pp_build_sheet(0u,dw4,x13,0u-d12)) continue;
u32 dim4=32u-pp_popcnt32(g_pp_gf.pv);u32 f13_c=pp_sheet_union_2c(dw13,x13,0u-d12);u32 msb12=pp_msb32(d12),popn12=pp_popcnt32(0u-d12),cw12=pc12+pc13;u32 better=0u;
if(f13_c!=best_f13) better=(f13_c>best_f13);
else if(dim4!=best_dim4) better=(dim4>best_dim4);
else if(f12_c!=best_f12) better=(f12_c>best_f12);
else if(msb12!=best_msb12) better=(msb12<best_msb12);
else if(popn12!=best_popn12) better=(popn12<best_popn12);
else if(cw12!=best_cw12) better=(cw12<best_cw12);
else better=(d12<best_dw12);
if(better){
best_f13=f13_c;best_dim4=dim4;best_f12=f12_c;best_msb12=msb12;best_popn12=popn12;best_cw12=cw12;best_dw12=d12;
}
}
if(best_f13==0u) return 0u;
u32 dw12=best_dw12;g_pre_sel.dw13=dw13;g_pre_sel.dw4=dw4;g_pre_sel.dw12=dw12;{
if(!pp_build_sheet(0u,dw13,x13,0u-dw12)) return 0u;
pp_gf_fixed_u();g_pre_sel.f13_vm0=g_pp_vm;g_pre_sel.f13_vv0=g_pp_vv;u32 nbr=0u,bit=1u;g_pre_sel.f13_vm1=0u;g_pre_sel.f13_vv1=0u;g_pre_sel.f13_vm2=0u;g_pre_sel.f13_vv2=0u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if((x13&bit)&&((x13&b1)==0u)){
u32 x1=x13^b1;
if(pp_build_sheet(0u,dw13,x1,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
if(b<30u&&(x13&(bit<<2u))){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,dw13,x2,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
}
}
bit <<= 1u;
}
if(nbr!=2u) return 0u;
if(!pp_build_sheet(0u,dw12,x12,0u-dw11-g_pre_sel.img6)) return 0u;
pp_gf_fixed_u();g_pre_sel.f12_vm=g_pp_vm;g_pre_sel.f12_vv=g_pp_vv;
}
{
if(!pp_build_both(dw15,ms0,0u-dw14,0u-g_pre_sel.dw10)) return 0u;
u32 w15_0=pp_gf_solve(0u),t15_0=0u-dw14,t15_1=0u-g_pre_sel.dw10;u32 forbid=g_pre_sel.core_xa|g_pre_sel.core_m_e20|core_me4_1q;u32 cg_forbid=forbid|(r2_dk>>2u)|(g_pre_sel.core_e1_20>>1u)|((g_pre_sel.core_m_e20&(~g_pre_sel.core_e1_20))<<1u);u32 s1_e1=S1(g_pre_sel.core_e1_20),k6_sup=0u,nk6=0u;g_pre_sel.k6_0=0u;g_pre_sel.k6_1=0u;g_pre_sel.k6_2=0u;g_pre_sel.k6_3=0u;g_pre_sel.k6_4=0u;g_pre_sel.k6_5=0u;pp_gf_init();u32 m1=1u;
for (u32 i=0u;i<32u;i++){
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,m1,cg_forbid,s1_e1)){
if(nk6==0u) g_pre_sel.k6_0=m1;else if(nk6==1u) g_pre_sel.k6_1=m1;
else if(nk6==2u) g_pre_sel.k6_2=m1;else if(nk6==3u) g_pre_sel.k6_3=m1;
nk6++;k6_sup|=m1;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 v=m1|m2;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_4=v;nk6++;k6_sup|=v;}
m2 <<= 1u;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 m3=m2<<1u;
for (u32 l=j+1u;l<32u;l++){
u32 v=m1|m2|m3;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_5=v;nk6++;k6_sup|=v;}
m3 <<= 1u;
}
m2 <<= 1u;
}
m1 <<= 1u;
}
if(nk6!=6u) return 0u;
u32 wm=w15_0;
if(wm&pp_msb32(g_pre_sel.k6_5)) wm^=g_pre_sel.k6_5;
if(wm&pp_msb32(g_pre_sel.k6_4)) wm^=g_pre_sel.k6_4;
if(wm&g_pre_sel.k6_3) wm^=g_pre_sel.k6_3;
if(wm&g_pre_sel.k6_2) wm^=g_pre_sel.k6_2;
if(wm&g_pre_sel.k6_1) wm^=g_pre_sel.k6_1;
if(wm&g_pre_sel.k6_0) wm^=g_pre_sel.k6_0;
wm^=g_pre_sel.k6_0^g_pre_sel.k6_1^g_pre_sel.k6_2^g_pre_sel.k6_3;g_pre_sel.w15_l=wm;u32 b0=S1(1u<<6u)&S1(1u<<25u);g_pre_sel.cg25_mask_u2=k6_sup|(r2_dk>>1u);g_pre_sel.cg25_val_u2=(wm&k6_sup)|(r2_dk>>1u);g_pre_sel.cg25_mask_u0=g_pre_sel.cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|b0;g_pre_sel.cg25_val_u0=g_pre_sel.cg25_val_u2|(r11_dk>>1u)|b0;
}
{
if(!pp_build_both(dw14,x14,0u-dw13,best_t16)) return 0u;
g_pre_sel.w14_l=pp_gf_solve(0u);
if(!pp_build_sheet(0u,dw4,x13,0u-dw12)) return 0u;
g_pre_sel.w4_ref=pp_gf_solve(0u);g_pre_sel.w5_ref=0x55555555u;u32 ring_ca=SHA256_K40_16;u32 ring_ce=SHA256_K40_16+SHA256_IV_3;u32 w16_ok=0u,w16_sel=0u;
for (u32 t=0u;t<PREPROC_P5_W16_LIM;t++){
u32 a_c=(s0(t+SHA256_K40_0)&(~g_pre_sel.core_xa))|g_pre_sel.ring_apm;u32 w_c=a_c-ring_ca;u32 e_c=ring_ce+w_c;
if((e_c&g_pre_sel.core_me4_2q)==g_pre_sel.core_ve4_2q &&
ds0_add(w_c,dk)==(0u-dw15)&&ds1_add(w_c,dk)==(0u-dw11)){
w16_sel=w_c;w16_ok=1u;break;
}
}
if(!w16_ok) return 0u;
g_pre_sel.w16_ref=w16_sel;g_pre_sel.ring_ca=ring_ca;g_pre_sel.ring_ce=ring_ce;
}
{
if(ds0_add(g_pre_sel.w14_l,dw14)!=(0u-dw13)||ds1_add(g_pre_sel.w14_l,dw14)!=best_t16) return 0u;
if(ds0_add(g_pre_sel.w4_ref,dw4)!=(0u-dw12)) return 0u;
u32 ring_ok=0u;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3);u32 u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);u32 w17=u0+u1;u32 aL=g_pre_sel.ring_ca+g_pre_sel.w16_ref;u32 bL=(u0&(~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0)))|(g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0);u32 cL=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a1_19;u32 cR=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a2_19;u32 dL=u5,dR=u5^dk;u32 eL=g_pre_sel.ring_ce+g_pre_sel.w16_ref;u32 fB=(u2&(~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2)))|g_pre_sel.cg25_val_u2;u32 fL=fB|g_pre_sel.core_e1_20,fR=fB|g_pre_sel.core_e2_20;u32 gB=u3&(~g_pre_sel.core_m_e19);u32 gL=gB|g_pre_sel.core_e1_19,gR=gB;u32 hR=u4|g_pre_sel.cg25_mask_u4,hL=hR+g_pre_sel.core_de18;
u32 t2L=S0(aL)+MAJ(aL,bL,cL),t2R=S0(aL)+MAJ(aL,bL,cR);u32 t1L=hL+S1(eL)+CH(eL,fL,gL)+SHA256_K40_17+w17;u32 t1R=hR+S1(eL)+CH(eL,fR,gR)+SHA256_K40_17+w17;u32 bad=(t2L^t2R)|((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^dk);u32 kw_g=g_pre_sel.w15_l^((cid&1u)?g_pre_sel.k6_0:0u)^((cid&2u)?g_pre_sel.k6_1:0u)
^ ((cid&4u)?g_pre_sel.k6_2:0u)^((cid&8u)?g_pre_sel.k6_3:0u)
^ ((cid&16u)?g_pre_sel.k6_4:0u)^((cid&32u)?g_pre_sel.k6_5:0u);bad|=(ds0_add(kw_g,dw15)^(0u-dw14))|(ds1_add(kw_g,dw15)^(0u-g_pre_sel.dw10));
if(bad==0u) ring_ok++;
}
if(ring_ok!=PREPROC_P5_RING) return 0u;
}
if((g_pre_sel.cg25_mask_u0&g_pre_sel.core_xa)!=0u||(g_pre_sel.cg25_mask_u2&g_pre_sel.core_m_e20)!=0u) return 0u;
return 1u;
}
LOCAL_NOINLINE u32 bind_preproc_sel(void){
g_pre_u0_keep=0xFFFFFFFFu;g_pre_u0_set=0u;g_pre_m_a19_inv=0xFFFFFFFFu;g_pre_core_a1_19=0u;g_pre_core_a2_19=0u;g_pre_u2_keep=0xFFFFFFFFu;g_pre_cg25_val_u2=0u;g_pre_core_e1_20=0u;g_pre_core_e2_20=0u;g_pre_m_e19_inv=0xFFFFFFFFu;g_pre_core_e1_19=0u;g_pre_cg25_mask_u4=0u;g_pre_core_de18_xor=0u;p1_outer_t fm=unpack_outer_148b(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu);u32 wbad=((~fm.A15)^(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0))
| ((~fm.AL14)^g_pre_sel.core_m_a19)
| ((~fm.EL15)^(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2))
| ((~fm.ER14)^g_pre_sel.core_m_e19)
| ((~fm.ER13)^g_pre_sel.cg25_mask_u4);
if(wbad!=0u) return 0u;
g_pre_ring_ca=g_pre_sel.ring_ca;g_pre_ring_ce=g_pre_sel.ring_ce;g_pre_ring_apm=g_pre_sel.ring_apm;g_pre_w16_ref=g_pre_sel.w16_ref;g_pre_w15_l=g_pre_sel.w15_l;g_pre_w14_l=g_pre_sel.w14_l;g_pre_w4_ref=g_pre_sel.w4_ref;g_pre_w5_ref=g_pre_sel.w5_ref;g_pre_dw15=g_pre_sel.dw15;g_pre_dw14=g_pre_sel.dw14;g_pre_dw13=g_pre_sel.dw13;g_pre_dw12=g_pre_sel.dw12;g_pre_dw11=g_pre_sel.dw11;g_pre_dw10=g_pre_sel.dw10;g_pre_dw9=g_pre_sel.dw9;g_pre_dw4=g_pre_sel.dw4;g_pre_f13_vm0=g_pre_sel.f13_vm0;g_pre_f13_vv0=g_pre_sel.f13_vv0;g_pre_f13_vm1=g_pre_sel.f13_vm1;g_pre_f13_vv1=g_pre_sel.f13_vv1;g_pre_f13_vm2=g_pre_sel.f13_vm2;g_pre_f13_vv2=g_pre_sel.f13_vv2;g_pre_f12_vm=g_pre_sel.f12_vm;g_pre_f12_vv=g_pre_sel.f12_vv;
g_pre_core_xa=g_pre_sel.core_xa;g_pre_core_me4_2q=g_pre_sel.core_me4_2q;g_pre_core_ve4_2q=g_pre_sel.core_ve4_2q;g_pre_core_m_a19=g_pre_sel.core_m_a19;g_pre_core_a1_19=g_pre_sel.core_a1_19;g_pre_core_a2_19=g_pre_sel.core_a2_19;g_pre_core_m_e20=g_pre_sel.core_m_e20;g_pre_core_e1_20=g_pre_sel.core_e1_20;g_pre_core_e2_20=g_pre_sel.core_e2_20;g_pre_core_m_e19=g_pre_sel.core_m_e19;g_pre_core_e1_19=g_pre_sel.core_e1_19;g_pre_core_e2_19=g_pre_sel.core_e2_19;g_pre_core_de18=g_pre_sel.core_de18;g_pre_core_de18_xor=g_pre_sel.core_de18_xor;g_pre_cg25_mask_u0=g_pre_sel.cg25_mask_u0;g_pre_cg25_val_u0=g_pre_sel.cg25_val_u0;g_pre_cg25_mask_u2=g_pre_sel.cg25_mask_u2;g_pre_cg25_val_u2=g_pre_sel.cg25_val_u2;g_pre_cg25_mask_u4=g_pre_sel.cg25_mask_u4;
g_pre_k6_0=g_pre_sel.k6_0;g_pre_k6_1=g_pre_sel.k6_1;g_pre_k6_2=g_pre_sel.k6_2;g_pre_k6_3=g_pre_sel.k6_3;g_pre_k6_4=g_pre_sel.k6_4;g_pre_k6_5=g_pre_sel.k6_5;g_pre_img0=g_pre_sel.img0;g_pre_img1=g_pre_sel.img1;g_pre_img2=g_pre_sel.img2;g_pre_img3=g_pre_sel.img3;g_pre_img4=g_pre_sel.img4;g_pre_img5=g_pre_sel.img5;g_pre_img6=g_pre_sel.img6;g_pre_img7=g_pre_sel.img7;g_pre_u0_keep=~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0);g_pre_u0_set=g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0;g_pre_m_a19_inv=~g_pre_sel.core_m_a19;g_pre_u2_keep=~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2);g_pre_m_e19_inv=~g_pre_sel.core_m_e19;g_pre_kw15l=SHA256_K40_15+g_pre_sel.w15_l;g_pre_kw15r=g_pre_kw15l+g_pre_sel.dw15;g_pre_kw14l=SHA256_K40_14+g_pre_sel.w14_l;g_pre_kw14r=g_pre_kw14l+g_pre_sel.dw14;
g_pre_kw13r_m1=(SHA256_K40_13+g_pre_sel.dw13)-1u;g_pre_rhs_c=g_pre_sel.dw4+g_pre_sel.dw12;
return 1u;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w0:(s1(w14)+w9+s0(w1)+w0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){
g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){
g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);
}
typedef struct {
u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;
} lsbeq_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;
} bw_stream_t;
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=m00|(m11>>16u)|(m01<<16u);u32 nxt_hi=m10|(m01>>16u)|(m11<<16u);u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
} else {
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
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
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL);u16 v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1);u16 m10=(u16)( t2&~t1),m11=(u16)( t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid);u16 c1=(u16)( p_odd&mid);u16 c3=(u16)( p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,
u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,
u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)
| ((rhs&1u)<<4u)|((a1_mb&1u)<<5u)| ((a1_mx&1u)<<6u)| ((a2_mb&1u)<<7u)
| ((a2_mx&1u)<<8u)| ((e1_cb&1u)<<9u)| ((e1_ce&1u)<<10u)| ((e2_cb&1u)<<11u)
| ((e2_ce&1u)<<12u)| ((vfix&1u)<<13u)| ((vval&1u)<<14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));
u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;
u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 bit_u32_const(u32 x,u32 idx){
x=((idx>>4u)&1u)?(x>>16u):x;x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1;u32 se1=be1+ubit+c2,se2=be2+ubit+c3;u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))
- ((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)((u8)st.ca1&1u),ba2=(u8)((u8)st.ca2&1u),be1=(u8)((u8)st.ce1&1u),be2=(u8)((u8)st.ce2&1u),br=(u8)((u8)st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((u8)((u8)st.a1_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 A0=((u8)((u8)st.a1_mb&1u))?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((u8)((u8)st.e2_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 B0=((u8)((u8)st.e2_cb&1u))?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((u8)((u8)st.a2_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~(((u8)((u8)st.a2_mb&1u))?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));
u16 e1_ce=((u8)((u8)st.e1_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~(((u8)((u8)st.e1_cb&1u))?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),
(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,1u):0ULL;st.cur=n0|n1;st.a1_mb >>= 1u;st.a1_mx >>= 1u;st.a2_mb >>= 1u;st.a2_mx >>= 1u;st.e1_cb >>= 1u;st.e1_ce >>= 1u;st.e2_cb >>= 1u;st.e2_ce >>= 1u;st.ca1 >>= 1u;st.ca2 >>= 1u;st.ce1 >>= 1u;st.ce2 >>= 1u;st.rhs >>= 1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((sh_id==3u)?((X)>>24u):((X)>>28u)))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword,u32 nbits){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<nbits;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12
LOCAL_NOINLINE u32 extract_f12_bitslice(lsbeq_t eq_not,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=g_pre_f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u64 lim_e12=use_eq12_cap?P1_SUP_EQ12:P2_SUP_RECON_E12;
if(g_sup_eq12>=lim_e12) return 0u;
g_sup_eq12++;g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;u32 cnt=0u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 ub0=0x50u|(m0&3u)|((m0&4u)<<1u)|((m0&8u)<<4u);u32 s8=eq12_run_chunk(2u,0u,ub0,8u);if(s8&0x80u) continue;
for (u32 m1=0u;m1<16u&&cnt<P1_CAP_I12;m1++){
u32 ub1=0xA2u|(m1&1u)|((m1&6u)<<2u)|((m1&8u)<<3u);u32 s16=eq12_run_chunk(s8,1u,ub1,8u);if(s16&0x80u) continue;
for (u32 m2=0u;m2<32u&&cnt<P1_CAP_I12;m2++){
u32 ub2=((m2&1u)<<2u)|((m2&30u)<<3u);u32 s24=eq12_run_chunk(s16,2u,ub2,8u);if(s24&0x80u) continue;
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=0x8u|m3;u32 s28=eq12_run_chunk(s24,3u,ub3,4u);if(s28&0x80u) continue;
for (u32 m4=0u;m4<4u&&cnt<P1_CAP_I12;m4++){
u32 ub4=(m4&1u)|(((m1&1u)^1u)<<1u)|((m4&2u)<<1u)|(((m2>>1u)&1u)<<3u);u32 s32=eq12_run_chunk(s28,4u,ub4,4u);if(s32&0x80u) continue;u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u)|(ub4<<28u);wr_r11_10(128u+cnt,~uval);cnt++;
}
}
}
}
}
return cnt;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);u64 rev=bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));vnext=g_ext_reach[b]&rev;
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==11u){
ok=(((ds0_add(w,g_pre_dw11)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
} else if(fmode==10u){
ok=(((ds0_add(w,g_pre_dw10)+g_pre_dw9-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp];u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
}
continue;
}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){
sp++;
if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);
acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u;u32 s2=odd?(src4>>1u):src4;u32 out=(s2&1u)|((s2>>1u)&2u);u32 q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;
return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u;u32 q0=(((delta+odd)>>1u)-2u)&3u;u32 t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);
return odd?(p4<<1u):p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 o00=s3_nib_fwd(lo4,d_00),o01=s3_nib_fwd(lo4,d_01);u32 o10=s3_nib_fwd(hi4,d_10),o11=s3_nib_fwd(hi4,d_11);u32 n_lo=o00|(dw_hi_b?0u:(o01|o10));u32 n_hi=o11|(dw_hi_b?(o01|o10):0u);
return n_lo|(n_hi<<4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 t_mid=dw_hi_b?n_hi:n_lo;u32 p_lo=s3_nib_bwd(n_lo,d_00)|s3_nib_bwd(t_mid,d_01);u32 p_hi=s3_nib_bwd(t_mid,d_10)|s3_nib_bwd(n_hi,d_11);
return p_lo|(p_hi<<4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,
u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_hi_0=dW>>18u,k_lo_0=K_tgt;u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u;u32 dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u;u32 dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){
dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){
v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi >>= 8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));
}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt){
if(n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;}
}
}
sp--;stk_su >>= 5u;hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL);u32 wb=top>>3u;
if(wb>=2u){
sp--;stk_su >>= 5u;
if(sp<=11u){
hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
}
continue;
}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u;u32 sr=wb+(dw_w&1u)+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)
+ ((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns)
: bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);
if(ok_v){
sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
}
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)
| ((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u;u32 c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u;u32 nx=0u;u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 out4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
out4=s3_nib_fwd((src),del);\
} else { \
out4=((src)!=0u)?4u:0u;\
} \
u32 o16=(se2>>1u)?(out4<<4u):out4;\
o16=(se1>>1u)?(o16<<8u):o16;\
nx|=o16;\
} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u;u32 t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 nce1=se1>>1u,nce2=se2>>1u;\
u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);\
u32 p4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
p4=s3_nib_bwd(dst,del);\
} else { \
p4=((dst&4u)!=0u)?0xFu:0u;\
} \
(outv)|=p4;\
} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;
for (u32 b=0u;b<32u;b++){
cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return 0u;
ce1_w >>= 1u;ce2_w >>= 1u;rhs_w >>= 1u;msk_w >>= 1u;ec1 >>= 1u;ee1 >>= 1u;ec2 >>= 1u;ee2 >>= 1u;
}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return res;
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,
ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);
}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){
vis++;u32 w6=0u-acc;
if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){
res.ok=1u;res.w=w6;return res;
}
sp--;acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;
}
u32 packed=(u32)g_f6_stk_su[sp];u32 u=packed>>4u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
}
continue;
}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))
- ((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u);u32 rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){
u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);
if(bit_u16_const(g_f6_vnext[sp],ns)){
sp++;
if(sp<32u) g_f6_stk_su[sp]=(u8)ns;
acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
}
}
if(sp<=32u) res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE ver_res_t verify_phase1_core(void){
ver_res_t vr;vr.ok=0u;vr.A0=0u;vr.B0=0u;state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9];u32 ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9];u32 qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,g_pre_w16_ref,SHA256_K40_16);stR=sha256_round_val(stR,g_pre_w16_ref+B31_DK,SHA256_K40_16);u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);bad|=((stL.w[0]&g_pre_core_xa)^g_pre_ring_apm)|((stL.w[1]&g_pre_core_xa)^g_pre_ring_apm);bad|=((stL.w[4]&g_pre_core_me4_2q)^g_pre_core_ve4_2q);bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);bad|=((stL.w[3]^stR.w[3])^B31_DK);bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^g_pre_core_e2_19)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);bad|=((stL.w[0]-g_pre_w16_ref)^g_pre_ring_ca)|((stL.w[4]-g_pre_w16_ref)^g_pre_ring_ce);bad|=((stL.w[1]&g_pre_cg25_mask_u0)^g_pre_cg25_val_u0)|((stL.w[5]&g_pre_cg25_mask_u2)^g_pre_cg25_val_u2)|((stR.w[7]&g_pre_cg25_mask_u4)^g_pre_cg25_mask_u4);bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3];u32 st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){
u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3);u32 _nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;
}
u32 A0=st0,B0=st1;u32 a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0);u32 cv2=e2s-a2+T2_1;u32 T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2);u32 cv3=e1s-a1+T2_0;state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0];u32 ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){
u32 kr=sha256_k40_at(r);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2;u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;
}
ml0=g_pre_w16_ref-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11];u32 ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11];u32 mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];u32 sbad=0u;
u32 m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0;u32 nwr=s1(mr14)+mr9+s0(mr1)+mr0;u32 d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;
else if(t<20u) sbad|=d&P1_FIBER_MASK;
else if(t<25u) sbad|=d&m20;
else if(t==25u) sbad|=(d^B31_DK)&m20;
else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
u32 y12=cold_ds0(g_recon_tmp.wl.w[12],g_pre_dw12)+g_pre_dw11;u32 f12_ok=0u;
if(((y12+g_pre_img0)&P1_FIBER_MASK)==0u||((y12+g_pre_img1)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img2)&P1_FIBER_MASK)==0u||((y12+g_pre_img3)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img4)&P1_FIBER_MASK)==0u||((y12+g_pre_img5)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img6)&P1_FIBER_MASK)==0u||((y12+g_pre_img7)&P1_FIBER_MASK)==0u) f12_ok=1u;
if(!f12_ok) sbad|=1u;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],g_pre_dw13)+g_pre_dw12)&P1_FIBER_MASK;sbad|=(cold_ds0(g_recon_tmp.wl.w[14],g_pre_dw14)+g_pre_dw13)&P1_FIBER_MASK;sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;sbad|=(cold_ds0(g_pre_w16_ref,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;
return vr;
}
LOCAL_NOINLINE u32 dedup_check_blk8_57(u32 w,u32 a38_cv,u32 a39_lo16,u32 a39_b16,u32 a39_hi8){
u32 dup=0u,base_m=w<<3u,hi_off=(w&3u)<<1u;blk8_u32_t a38_blk=g_c_A38[w];blk8_u32_t p2_blk=g_pay2[w];blk8_u32_t p3_blk=g_pay3[w];blk8_u32_t hi_blk=g_a39_hi8[w>>2u];
for (u32 l=0u;l<8u;l++){
u32 av=sel8_u32(a38_blk,l);u32 b16=sel8_u32(p2_blk,l)>>31u;u32 pv=sel8_u32(p3_blk,l)>>16u;u32 hw=sel8_u32(hi_blk,hi_off|(l>>2u));u32 s=l&3u;u32 hv=(s==0u)?(hw&0xFFu):((s==1u)?((hw>>8u)&0xFFu):((s==2u)?((hw>>16u)&0xFFu):(hw>>24u)));
if((base_m+l)<g_ncores&&av==a38_cv&&pv==a39_lo16&&b16==a39_b16&&hv==a39_hi8) dup=1u;
}
return dup;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5);u32 T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9);u32 CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+g_pre_dw12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4);u32 T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-g_pre_dw11,CE7_L-T1_7_L,CE7_R-g_pre_dw11,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
u64 lim_ext11=mode_recon?P2_SUP_RECON_E11:P1_SUP_EXT11;u64 lim_bwe10=mode_recon?P2_SUP_RECON_B10:P1_SUP_BW_EQ10;u64 lim_eq10=mode_recon?P2_SUP_RECON_E10:P1_SUP_EQ10;u64 lim_s3c=mode_recon?P2_SUP_RECON_S3C:P1_SUP_S3_CALLS;u64 lim_ch2=mode_recon?P2_SUP_RECON_CH2:P1_SUP_CHEQ2;u64 lim_r5=mode_recon?P2_SUP_RECON_R5:P1_SUP_R5;
if(g_sup_ext11>=lim_ext11) return 0u;
g_sup_ext11++;u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
if(n11==0u) return 0u;
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&g_sup_bw_eq10<lim_bwe10&&g_sup_eq10<lim_eq10
&& g_sup_s3_calls<lim_s3c&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i11++){
u32 w11=rd_r11_10(i11);u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+g_pre_dw11);u32 AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3);u32 T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10;u32 CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-g_pre_dw9);lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};g_sup_bw_eq10++;
if(!bitwave_lsb_exists_full(eq10)) continue;
g_sup_eq10++;u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&g_sup_s3_calls<lim_s3c
&& g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i10++){
u32 w10=rd_r11_10(64u+i10);u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10);u32 AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2);u32 T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9;u32 CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-g_pre_dw9)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u;u32 K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-g_pre_dw4;g_sup_s3_calls++;u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,g_pre_dw9,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&g_sup_s3_calls<lim_s3c
&& g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i9++){
u32 w9=rd_s3(i9),w9_R=w9+g_pre_dw9,dW8=0u-cold_ds0(w9,g_pre_dw9);u32 EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1);u32 T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8;u32 CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;g_sup_s3_calls++;u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&g_sup_s3_calls<lim_s3c
&& g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8);u32 EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=g_pre_dw4) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));
if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L;u32 CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7;u32 CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;g_sup_s3_calls++;u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&g_sup_cheq2<lim_ch2
&& g_sup_r5<lim_r5;i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7);u32 E3=CE3_L-w7;u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6;u32 CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
g_sup_r5++;root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);
if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6;u32 E2=CE2_L-w6;u32 dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;g_recon_tmp.wl.w[0]=0u;g_recon_tmp.wl.w[1]=0u;g_recon_tmp.wl.w[2]=0u;g_recon_tmp.wl.w[3]=0u;g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;
g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=g_pre_w14_l;g_recon_tmp.wl.w[15]=g_pre_w15_l;g_recon_tmp.wr.w[0]=0u;g_recon_tmp.wr.w[1]=0u;g_recon_tmp.wr.w[2]=0u;g_recon_tmp.wr.w[3]=0u;g_recon_tmp.wr.w[4]=g_pre_w4_ref+g_pre_dw4;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+g_pre_dw11;g_recon_tmp.wr.w[12]=g_surv_f12.w12+g_pre_dw12;g_recon_tmp.wr.w[13]=g_surv_f12.w13+g_pre_dw13;g_recon_tmp.wr.w[14]=g_pre_w14_l+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;ver_res_t vr=verify_phase1_core();
if(!vr.ok) continue;
if(mode_recon){
if(vr.A0==A0_tgt&&vr.B0==B0_tgt){
g_recon_tmp.ok=1u;g_recon_tmp.A0=vr.A0;g_recon_tmp.B0=vr.B0;
return 1u;
}
continue;
}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;u32 a39_lo17=A39_cv&0x1FFFFu,a39_hi8=(A39_cv>>17u)&0xFFu;u32 dup=0u;
for (u32 w=0u;w<R40_CORE_W256;w++){
dup|=dedup_check_blk8_57(w,A38_cv,a39_lo17&0xFFFFu,a39_lo17>>16u,a39_hi8);
}
if(!dup&&g_ncores<R40_MAX_CORES){
core112_t pk=pack_core112(g_surv_f12.win_hi,g_surv_f12.win_lo,g_surv_f12.sub,g_surv_f12.blk,g_surv_f12.pair,g_surv_f12.half,g_surv_f12.idx,a39_lo17);wr_core_slot(g_ncores,A38_cv,a39_hi8,pk);g_ncores++;
}
return 1u;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 on_f13_root(u32 w13,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
if(!mode_recon){
if(g_win_f13>=P1_CAP_F13_WIN||g_win_f12>=P1_CAP_F12_BW) return 0u;
g_win_f13++;
} else if(g_sup_f12_p2>=P2_SUP_RECON_F12||g_sup_r5>=P2_SUP_RECON_R5){
return 0u;
}
u32 EL9_b=g_eq13_ctx.EL9_b1-1u,ER9_b=g_eq13_ctx.ER9_b1-1u;u32 T1_8_Lb=g_eq13_ctx.AL8-g_eq13_ctx.s0_AL7,T1_8_Rb=g_eq13_ctx.AR8-g_eq13_ctx.s0_AR7;u32 CE8_Lb=g_eq13_ctx.T1_12_L-g_eq13_ctx.s1_EL11-SHA256_K40_12,CE8_Rb=g_eq13_ctx.T1_12_R-g_eq13_ctx.s1_ER11-SHA256_K40_12;u32 EL9=EL9_b-w13,ER9=ER9_b-w13;u32 AL5=EL9-g_eq13_ctx.T1_9_L,AR5=ER9-g_eq13_ctx.T1_9_R;u32 T1_8_L=T1_8_Lb-cold_MAJ(g_eq13_ctx.AL7,g_eq13_ctx.AL6,AL5),T1_8_R=T1_8_Rb-cold_MAJ(g_eq13_ctx.AR7,g_eq13_ctx.AR6,AR5);u32 CE8_L=CE8_Lb-cold_CH(g_eq13_ctx.EL11,g_eq13_ctx.EL10,EL9),CE8_R=CE8_Rb-cold_CH(g_eq13_ctx.ER11,g_eq13_ctx.ER10,ER9);
u32 rhs12=((g_eq13_ctx.AR7-g_eq13_ctx.AL7)-(cold_S0(g_eq13_ctx.AR6)-cold_S0(g_eq13_ctx.AL6)))-((g_eq13_ctx.T1_11_R-g_eq13_ctx.T1_11_L)-(cold_S1(g_eq13_ctx.ER10)-cold_S1(g_eq13_ctx.EL10))-g_pre_dw11);lsbeq_t eq12_not={g_eq13_ctx.AR6,AR5,g_eq13_ctx.AL6,AL5,g_eq13_ctx.ER10,ER9,g_eq13_ctx.EL10,EL9,
(CE8_R-T1_8_R-g_pre_dw12)+1u,(CE8_L-T1_8_L)+1u,(CE8_R-g_pre_dw12)+1u,CE8_L+1u,rhs12};u32 n12=extract_f12_bitslice(eq12_not,mode_recon?0u:1u);
if(n12==0u) return 0u;
g_surv_f12.AL8=g_eq13_ctx.AL8;g_surv_f12.AR8=g_eq13_ctx.AR8;g_surv_f12.AL7=g_eq13_ctx.AL7;g_surv_f12.AR7=g_eq13_ctx.AR7;g_surv_f12.AL6=g_eq13_ctx.AL6;g_surv_f12.AR6=g_eq13_ctx.AR6;g_surv_f12.EL11=g_eq13_ctx.EL11;g_surv_f12.ER11=g_eq13_ctx.ER11;g_surv_f12.EL10=g_eq13_ctx.EL10;g_surv_f12.ER10=g_eq13_ctx.ER10;g_surv_f12.T1_12_L=g_eq13_ctx.T1_12_L;g_surv_f12.T1_12_R=g_eq13_ctx.T1_12_R;g_surv_f12.T1_11_L=g_eq13_ctx.T1_11_L;g_surv_f12.T1_11_R=g_eq13_ctx.T1_11_R;g_surv_f12.T1_10_L=g_eq13_ctx.T1_10_L;g_surv_f12.T1_10_R=g_eq13_ctx.T1_10_R;g_surv_f12.T1_9_L=g_eq13_ctx.T1_9_L;g_surv_f12.T1_9_R=g_eq13_ctx.T1_9_R;g_surv_f12.T1_8_Lb=T1_8_Lb;g_surv_f12.T1_8_Rb=T1_8_Rb;g_surv_f12.CE8_Lb=CE8_Lb;g_surv_f12.CE8_Rb=CE8_Rb;g_surv_f12.EL9_b=EL9_b;g_surv_f12.ER9_b=ER9_b;
g_surv_f12.win_lo=g_eq13_ctx.win_lo;g_surv_f12.win_hi=g_eq13_ctx.win_hi;g_surv_f12.sub=g_eq13_ctx.sub;g_surv_f12.blk=g_eq13_ctx.blk;g_surv_f12.pair=g_eq13_ctx.pair;g_surv_f12.half=g_eq13_ctx.half;g_surv_f12.idx=g_eq13_ctx.idx;g_surv_f12.w13=w13;
for (u32 i12=0u;i12<n12&&i12<P1_CAP_I12&&(mode_recon?(g_sup_f12_p2<P2_SUP_RECON_F12):(g_win_f12<P1_CAP_F12_BW));i12++){
g_surv_f12.w12=rd_r11_10(128u+i12);g_surv_f12.i12=i12;
if(mode_recon) g_sup_f12_p2++;else g_win_f12++;
if(close_f12_inner(mode_recon,A0_tgt,B0_tgt)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 eq13_hi20_suffix(void){
u32 s19=g_eq13_ctx.x_s19,w_lo19=g_eq13_ctx.x_wlo19,sheet=g_eq13_ctx.x_sheet,w16=g_eq13_ctx.x_w16;u32 mode_recon=g_eq13_ctx.d_mode,A0_tgt=g_eq13_ctx.d_A0,B0_tgt=g_eq13_ctx.d_B0;u32 w0=w_lo19&1u,w1=(w_lo19>>1u)&1u,w2=(w_lo19>>2u)&1u;u32 w6=(w_lo19>>6u)&1u,w8=(w_lo19>>8u)&1u;u32 w20=w1^1u,w21=w6^1u,w22=w1^1u,w23=w8,w28=w0,w29=w1;u32 w27=(sheet==2u)?w1:(w16^1u);u32 w31=(sheet==2u)?1u:(w1^w16);u32 w25_lo=(sheet==2u)?w1:0u,w25_hi=(sheet==2u)?(w1+1u):2u;u32 w30_lo=(sheet==0u)?0u:w2,w30_hi=(sheet==0u)?2u:(w2+1u);u32 w19=0u,w25=w25_lo,w30=w30_lo,s25=0x80u,s30=0x80u,b19=0u,b25=0u,d=0u;
while(1){
u32 st_in,wb,nb;
if(d==0u){
if(w19>=2u) return 0u;
b19=w19|(w20<<1u)|(w21<<2u)|(w22<<3u)|(w23<<4u)|(1u<<5u);st_in=s19;wb=b19;nb=6u;
} else if(d==1u){
if(w25>=w25_hi){ w19++;d=0u;continue;}
b25=w25|(w27<<2u)|(w28<<3u)|(w29<<4u);st_in=s25;wb=b25;nb=5u;
} else {
if(w30>=w30_hi){ w25++;d=1u;continue;}
st_in=s30;wb=w30|(w31<<1u);nb=2u;
}
#define SH_SFX(X) ((d == 0u) ? ((X) >> 19u) : ((d == 1u) ? ((X) >> 25u) : ((X) >> 30u)))
u32 _a1m=SH_SFX(g_eq13_ctx.w.a1_mb),_a1x=SH_SFX(g_eq13_ctx.w.a1_mx);u32 _a2m=SH_SFX(g_eq13_ctx.w.a2_mb),_a2x=SH_SFX(g_eq13_ctx.w.a2_mx);u32 _e1b=SH_SFX(g_eq13_ctx.w.e1_cb),_e1e=SH_SFX(g_eq13_ctx.w.e1_ce);u32 _e2b=SH_SFX(g_eq13_ctx.w.e2_cb),_e2e=SH_SFX(g_eq13_ctx.w.e2_ce);u32 _c1=SH_SFX(g_eq13_ctx.w.ca1),_c2=SH_SFX(g_eq13_ctx.w.ca2);u32 _ce1=SH_SFX(g_eq13_ctx.w.ce1),_ce2=SH_SFX(g_eq13_ctx.w.ce2),_rw=SH_SFX(g_eq13_ctx.w.rhs);
#undef SH_SFX
u32 _st=st_in,_wb=wb;
for (u32 _k=0u;_k<nb;_k++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR4_TICK(g_blk_hi20_l4,g_blk_hi20_hi);
_st=eq13_step_u(_st,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_wb&1u)^1u);
if(_st&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;_wb>>=1u;
}
if(d==0u){
if(_st&0x80u){ w19++;} else { s25=_st;w25=w25_lo;d=1u;}
} else if(d==1u){
if(_st&0x80u){ w25++;} else { s30=_st;w30=w30_lo;d=2u;}
} else {
if(!(_st&0x80u)){
u32 wfull=w_lo19|(b19<<19u)|(b25<<25u)|(wb<<30u);
if(on_f13_root(wfull,mode_recon,A0_tgt,B0_tgt)) return 1u;
}
w30++;
}
}
}
LOCAL_NOINLINE u32 eq13_hi20_dfs(void){
u32 st12=g_eq13_ctx.d_st12,w_lo12=g_eq13_ctx.d_wlo12,mode_recon=g_eq13_ctx.d_mode;u32 w0=w_lo12&1u,w1=(w_lo12>>1u)&1u;
for (u32 sh=0u;sh<3u;sh++){
u32 w12=(sh==0u)?1u:0u;u32 w13_lo=(sh==1u)?1u:0u,w13_hi=(sh==0u)?2u:(w13_lo+1u);u32 w14=(sh==0u)?0u:((sh==1u)?1u:(w1^1u));u32 w16_lo=(sh==2u)?(w1^1u):0u,w16_hi=(sh==2u)?(w16_lo+1u):2u;u32 w17_lo=(sh==0u)?0u:(w0^1u),w17_hi=(sh==0u)?2u:(w17_lo+1u);u32 w13=w13_lo,w15=0u,w16=w16_lo,w17=w17_lo,s15=0x80u,s17=0x80u,b12=0u,b15=0u,d=0u;
while(1){
u32 st_in,wb,nb;
if(d==0u){
if(w13>=w13_hi) break;
b12=w12|(w13<<1u)|(w14<<2u);st_in=st12;wb=b12;nb=3u;
} else if(d==1u){
if(w16>=w16_hi){ w16=w16_lo;w15++;}
if(w15>=2u){ w13++;d=0u;continue;}
b15=w15|(w16<<1u);st_in=s15;wb=b15;nb=2u;
} else {
if(w17>=w17_hi){ w16++;d=1u;continue;}
st_in=s17;wb=w17|2u;nb=2u;
}
#define SH_DFS(X) ((d == 0u) ? ((X) >> 12u) : ((d == 1u) ? ((X) >> 15u) : ((X) >> 17u)))
u32 _a1m=SH_DFS(g_eq13_ctx.w.a1_mb),_a1x=SH_DFS(g_eq13_ctx.w.a1_mx);u32 _a2m=SH_DFS(g_eq13_ctx.w.a2_mb),_a2x=SH_DFS(g_eq13_ctx.w.a2_mx);u32 _e1b=SH_DFS(g_eq13_ctx.w.e1_cb),_e1e=SH_DFS(g_eq13_ctx.w.e1_ce);u32 _e2b=SH_DFS(g_eq13_ctx.w.e2_cb),_e2e=SH_DFS(g_eq13_ctx.w.e2_ce);u32 _c1=SH_DFS(g_eq13_ctx.w.ca1),_c2=SH_DFS(g_eq13_ctx.w.ca2);u32 _ce1=SH_DFS(g_eq13_ctx.w.ce1),_ce2=SH_DFS(g_eq13_ctx.w.ce2),_rw=SH_DFS(g_eq13_ctx.w.rhs);
#undef SH_DFS
u32 _st=st_in,_wb=wb;
for (u32 _k=0u;_k<nb;_k++){
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR4_TICK(g_blk_hi20_l4,g_blk_hi20_hi);
_st=eq13_step_u(_st,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_wb&1u)^1u);
if(_st&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;_wb>>=1u;
}
if(d==0u){
if(_st&0x80u){ w13++;} else { s15=_st;w15=0u;w16=w16_lo;d=1u;}
} else if(d==1u){
if(_st&0x80u){ w16++;} else { s17=_st;w17=w17_lo;d=2u;}
} else {
if(!(_st&0x80u)){
u32 wl=w_lo12|(b12<<12u)|(b15<<15u)|(wb<<17u);g_eq13_ctx.x_s19=_st;g_eq13_ctx.x_wlo19=wl;g_eq13_ctx.x_sheet=sh;g_eq13_ctx.x_w16=w16;
if(eq13_hi20_suffix()) return 1u;
}
w17++;
}
}
}
return 0u;
}
LOCAL_NOINLINE void lazy_eval_full32_to_ctx(void){
u32 A15=g_eq13_ctx.i_A15,AL14=g_eq13_ctx.i_AL14,EL15=g_eq13_ctx.i_EL15;u32 EL14=g_eq13_ctx.i_EL14,ER13=g_eq13_ctx.i_ER13,AL13=g_eq13_ctx.i_AL13;const u32 A16_M=0u;const u32 E16_M=SHA256_IV_3;u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r,KW14L=g_pre_kw14l,KW14R=g_pre_kw14r;u32 KW13RM1=g_pre_kw13r_m1,RHSC=g_pre_rhs_c;u32 AR14=(AL14&g_pre_m_a19_inv)|g_pre_core_a2_19;u32 ER15=(EL15&(~g_pre_core_m_e20))|g_pre_core_e2_20;u32 ER14=EL14&g_pre_m_e19_inv;u32 EL13=ER13^g_pre_core_de18_xor,AR13=AL13^B31_DK;u32 a16s=A16_M-S0(A15);u32 T16aL=a16s-MAJ(A15,AL14,AL13),T16aRp=a16s-MAJ(A15,AR14,AR13),T16aR=T16aRp^B31_DK;u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 EL12=(T16aL-CH(EL15,EL14,EL13))-S1(EL15),ER12=(T16aR-CH(ER15,ER14,ER13))-S1(ER15);
u32 T15L=A15-(S0(AL14)+MAJ(AL14,AL13,AL12)),T15R=A15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-T15L,AR11=ER15-T15R;u32 EL11=T15L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12),ER11=T15R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12);u32 AL10=(EL14-AL14)+S0(AL13)+MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+S0(AR13)+MAJ(AR13,AR12,AR11);u32 EL10=(EL14-AL10)-(KW14L+S1(EL13))-CH(EL13,EL12,EL11),ER10=(ER14-AR10)-(KW14R+S1(ER13))-CH(ER13,ER12,ER11);u32 T13L=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),T13R=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));u32 AL9=EL13-T13L,AR9=ER13-T13R;u32 T12L=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),T12R=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));u32 AL8=EL12-T12L,AR8=ER12-T12R;u32 T11L=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),T11R=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));u32 AL7=EL11-T11L,AR7=ER11-T11R;
u32 T10L=AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)),T10R=AR10-(S0(AR9)+MAJ(AR9,AR8,AR7));u32 AL6=EL10-T10L,AR6=ER10-T10R;u32 T9L=AL9-(S0(AL8)+MAJ(AL8,AL7,AL6)),T9R=AR9-(S0(AR8)+MAJ(AR8,AR7,AR6));u32 EL9_b1=T13L-(SHA256_K40_13-1u)-S1(EL12)-CH(EL12,EL11,EL10);u32 ER9_b1=T13R-KW13RM1-S1(ER12)-CH(ER12,ER11,ER10);u32 s0_AL7=S0(AL7),s0_AR7=S0(AR7),s1_EL11=S1(EL11),s1_ER11=S1(ER11);u32 rhs13=RHSC-T12R+s1_ER11+T12L-s1_EL11+AR8-s0_AR7-AL8+s0_AL7;g_eq13_ctx.w.a1_mb=AR7&AR6;g_eq13_ctx.w.a1_mx=AR7^AR6;g_eq13_ctx.w.a2_mb=AL7&AL6;g_eq13_ctx.w.a2_mx=AL7^AL6;g_eq13_ctx.w.e1_cb=ER11&ER10;g_eq13_ctx.w.e1_ce=~ER11;g_eq13_ctx.w.e2_cb=EL11&EL10;g_eq13_ctx.w.e2_ce=~EL11;g_eq13_ctx.w.ca1=ER9_b1-T9R;g_eq13_ctx.w.ca2=EL9_b1-T9L;g_eq13_ctx.w.ce1=ER9_b1;g_eq13_ctx.w.ce2=EL9_b1;g_eq13_ctx.w.rhs=rhs13;
g_eq13_ctx.AL8=AL8;g_eq13_ctx.AR8=AR8;g_eq13_ctx.AL7=AL7;g_eq13_ctx.AR7=AR7;g_eq13_ctx.AL6=AL6;g_eq13_ctx.AR6=AR6;g_eq13_ctx.EL11=EL11;g_eq13_ctx.ER11=ER11;g_eq13_ctx.EL10=EL10;g_eq13_ctx.ER10=ER10;g_eq13_ctx.T1_12_L=T12L;g_eq13_ctx.T1_12_R=T12R;g_eq13_ctx.T1_11_L=T11L;g_eq13_ctx.T1_11_R=T11R;g_eq13_ctx.T1_10_L=T10L;g_eq13_ctx.T1_10_R=T10R;g_eq13_ctx.T1_9_L=T9L;g_eq13_ctx.T1_9_R=T9R;g_eq13_ctx.s0_AL7=s0_AL7;g_eq13_ctx.s0_AR7=s0_AR7;g_eq13_ctx.s1_EL11=s1_EL11;g_eq13_ctx.s1_ER11=s1_ER11;g_eq13_ctx.EL9_b1=EL9_b1;g_eq13_ctx.ER9_b1=ER9_b1;
}
LOCAL_NOINLINE u32 phase1_run_window(u64 win_hi,u64 win_lo){
g_win_f13=0u;g_win_f12=0u;const u32 A16_M=0u;const u32 E16_M=SHA256_IV_3;u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r,KW14L=g_pre_kw14l,KW14R=g_pre_kw14r;u32 KW13RM1=g_pre_kw13r_m1,RHSC=g_pre_rhs_c;
for (u32 sub=0u;sub<P1_WIN_SUBWINS&&g_win_f12<P1_CAP_F12_BW;sub++){
for (u32 blk=0u;blk<P1_WIN_BLOCKS&&g_win_f12<P1_CAP_F12_BW;blk++){
g_blk_hi20_l4=1u;g_blk_hi20_hi=0u;u32 nb1_l4=1u,nb1_hi=0u,nb2_l4=1u,nb2_hi=0u,nb3_l4=1u,nb3_hi=0u;u32 nb4_l4=1u,nb4_hi=0u,nb6_l4=1u,nb6_hi=0u,nb12_l4=1u,nb12_hi=0u;u32 nlo2_l4=1u,nlo2_hi=0u,nlo1_l4=1u,nlo1_hi=0u;
for (u32 pair=0u;pair<P1_BLK_PAIRS&&g_win_f12<P1_CAP_F12_BW;pair++){
u32 c0=(pair<<8u)|(sub<<4u)|blk|(((u32)win_lo&0x1FFu)<<23u);u32 c1=(u32)(win_lo>>9u);u32 c2=(u32)(win_lo>>41u)|((u32)win_hi<<23u);u32 c3=((u32)(win_hi>>9u))&0x7FFFFFFFu;blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
for (u32 half=0u;half<2u&&g_win_f12<P1_CAP_F12_BW;half++){
krey32_t ks=half
? krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
: krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
for (u32 idx=0u;idx<P1_KREY_OUTERS&&g_win_f12<P1_CAP_F12_BW;idx++){
u32 z0=0u,z1=0u,z2=0u,z3=0u;
for (u32 kr=0u;kr<4u;kr++){ z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
u32 z4=krey32_step20(&ks);p1_outer_t o=unpack_outer_148b(z0,z1,z2,z3,z4);u32 A15=o.A15,AL14=o.AL14,AR14=o.AR14,EL15=o.EL15,ER15=o.ER15;u32 EL14=o.EL14,ER14=o.ER14,ER13=o.ER13,EL13=o.EL13,AL13=o.AL13,AR13=o.AR13;u32 a16s=A16_M-S0(A15);u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 T16aL=a16s-(((A15^AL14)&xL14_13)^AL14),T16aRp=a16s-(((A15^AR14)&xR14_13)^AR14);u32 T16aR=T16aRp^B31_DK;u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=A15-(S0(AL14)+((xL14_13&xL13_12)^AL13)),T1_15_R=A15-(S0(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 AL10=(EL14-AL14)+S0(AL13)+((xL13_12&xL12_11)^AL12);u32 AR10=(ER14-AR14)+S0(AR13)+((xR13_12&xR12_11)^AR12);
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_14_L=EL14-AL10,T1_14_R=ER14-AR10;u32 EL11=0u,ER11=0u,AL7=0u,AR7=0u,EL10=0u,ER10=0u,AL6=0u,AR6=0u,xL7_6=0u,xR7_6=0u,EL9_b1=0u,ER9_b1=0u,rhs13=0u,ca1=0u,ca2=0u;u32 s_0=2u,s_1=0x80u,s_2=0x80u,s_3=0x80u,s_4=0x80u,s_5=0x80u,s_6=0x80u,s_7=0x80u;u32 ME=0x03FFFFFFu,MA=0x007FFFFFu,MV=1u;
for (u32 stg=0u;stg<5u;stg++){
u32 EL12=((T16aL-CH(EL15,EL14,EL13))-S1(EL15))&ME;u32 ER12=((T16aR-CH(ER15,ER14,ER13))-S1(ER15))&ME;EL11=(T1_15_L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12))&ME;ER11=(T1_15_R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12))&ME;u32 T1_13_L=(AL13-(S0(AL12)+((xL12_11&xL11_10)^AL11)))&MA;u32 T1_13_R=(AR13-(S0(AR12)+((xR12_11&xR11_10)^AR11)))&MA;u32 AL9=(EL13-T1_13_L)&MA,AR9=(ER13-T1_13_R)&MA;u32 T1_12_L=(AL12-(S0(AL11)+((xL11_10&(AL10^AL9))^AL10)))&MA;u32 T1_12_R=(AR12-(S0(AR11)+((xR11_10&(AR10^AR9))^AR10)))&MA;u32 AL8=(EL12-T1_12_L)&MA,AR8=(ER12-T1_12_R)&MA;u32 T1_11_L=(AL11-(S0(AL10)+(((AL10^AL9)&(AL9^AL8))^AL9)))&MA;u32 T1_11_R=(AR11-(S0(AR10)+(((AR10^AR9)&(AR9^AR8))^AR9)))&MA;AL7=(EL11-T1_11_L)&MA;AR7=(ER11-T1_11_R)&MA;EL10=(T1_14_L-(KW14L+S1(EL13))-CH(EL13,EL12,EL11))&MV;
ER10=(T1_14_R-(KW14R+S1(ER13))-CH(ER13,ER12,ER11))&MV;EL9_b1=(T1_13_L-(SHA256_K40_13-1u)-S1(EL12)-CH(EL12,EL11,EL10))&MV;ER9_b1=(T1_13_R-KW13RM1-S1(ER12)-CH(ER12,ER11,ER10))&MV;u32 T1_10_L=(AL10-(S0(AL9)+(((AL9^AL8)&(AL8^AL7))^AL8)))&MV;u32 T1_10_R=(AR10-(S0(AR9)+(((AR9^AR8)&(AR8^AR7))^AR8)))&MV;AL6=(EL10-T1_10_L)&MV;AR6=(ER10-T1_10_R)&MV;xL7_6=(AL7^AL6)&MV;xR7_6=(AR7^AR6)&MV;u32 T1_9_L=(AL9-(S0(AL8)+(((AL8^AL7)&xL7_6)^AL7)))&MV;u32 T1_9_R=(AR9-(S0(AR8)+(((AR8^AR7)&xR7_6)^AR7)))&MV;rhs13=(RHSC-T1_12_R+S1(ER11)+T1_12_L-S1(EL11)+AR8-S0(AR7)-AL8+S0(AL7))&MV;ca1=(ER9_b1-T1_9_R)&MV;ca2=(EL9_b1-T1_9_L)&MV;ME=(stg==3u)?0x7FFFFFFFu:((ME<<1u)|1u);MA=(stg==3u)?0x0FFFFFFFu:((MA<<1u)|1u);MV=(stg==3u)?0x0000003Fu:((MV<<1u)|1u);
if(stg<=2u){
u32 n_in=(stg==0u)?1u:((stg==1u)?2u:4u);
#define SEL012(X) ((stg == 0u) ? ((X) & 1u) : ((stg == 1u) ? (((X) >> 1u) & 1u) : (((X) >> 2u) & 1u)))
u32 ba1m=SEL012(AR7&AR6),ba1x=SEL012(xR7_6),ba2m=SEL012(AL7&AL6),ba2x=SEL012(xL7_6);u32 be1b=SEL012(ER11&ER10),be1e=SEL012(~ER11),be2b=SEL012(EL11&EL10),be2e=SEL012(~EL11);u32 bca1=SEL012(ca1),bca2=SEL012(ca2),bce1=SEL012(ER9_b1),bce2=SEL012(EL9_b1),brhs=SEL012(rhs13);
#undef SEL012
u32 n0=0x80u,n1=0x80u,n2=0x80u,n3=0x80u,n4=0x80u,n5=0x80u,n6=0x80u,n7=0x80u;
for (u32 j=0u;j<n_in;j++){
u32 ps=(j==0u)?s_0:((j==1u)?s_1:((j==2u)?s_2:s_3));
if(ps&0x80u) continue;
if(stg>0u){
if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
}
for (u32 ub=0u;ub<2u;ub++){
u32 rv=eq13_step_u(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brhs,ub);u32 dst=(j<<1u)|ub;
if(dst==0u) n0=rv;else if(dst==1u) n1=rv;else if(dst==2u) n2=rv;else if(dst==3u) n3=rv;
else if(dst==4u) n4=rv;else if(dst==5u) n5=rv;else if(dst==6u) n6=rv;else n7=rv;
}
}
s_0=n0;s_1=n1;s_2=n2;s_3=n3;s_4=n4;s_5=n5;s_6=n6;s_7=n7;
if((s_0&s_1&s_2&s_3&s_4&s_5&s_6&s_7)&0x80u) goto p1_next_tr;
if(stg==0u){ if((nb1_hi&P1_CAP_B1_HI)==P1_CAP_B1_HI) goto p1_next_tr;LFSR4_TICK(nb1_l4,nb1_hi);}
else if(stg==1u){ if((nb2_hi&P1_CAP_B2_HI)==P1_CAP_B2_HI) goto p1_next_tr;LFSR4_TICK(nb2_l4,nb2_hi);}
else { if((nb3_hi&P1_CAP_B3_HI)==P1_CAP_B3_HI) goto p1_next_tr;LFSR4_TICK(nb3_l4,nb3_hi);}
} else if(stg==3u){
u32 n0=0x80u,n1=0x80u,n2=0x80u,n3=0x80u,n4=0x80u,n5=0x80u,n6=0x80u,n7=0x80u;
for (u32 j=0u;j<8u;j++){
u32 ps=(j==0u)?s_0:((j==1u)?s_1:((j==2u)?s_2:((j==3u)?s_3 :
((j==4u)?s_4:((j==5u)?s_5:((j==6u)?s_6:s_7))))));
if(ps&0x80u) continue;
if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR4_TICK(nlo1_l4,nlo1_hi);u32 rr=eq13_step_u(ps,((AR7&AR6)>>3u)&1u,(xR7_6>>3u)&1u,((AL7&AL6)>>3u)&1u,(xL7_6>>3u)&1u,
((ER11&ER10)>>3u)&1u,((~ER11)>>3u)&1u,((EL11&EL10)>>3u)&1u,((~EL11)>>3u)&1u,
(ca1>>3u)&1u,(ca2>>3u)&1u,(ER9_b1>>3u)&1u,(EL9_b1>>3u)&1u,(rhs13>>3u)&1u,((j>>1u)&1u)^1u);
if(j==0u) n0=rr;else if(j==1u) n1=rr;else if(j==2u) n2=rr;else if(j==3u) n3=rr;
else if(j==4u) n4=rr;else if(j==5u) n5=rr;else if(j==6u) n6=rr;else n7=rr;
}
s_0=n0;s_1=n1;s_2=n2;s_3=n3;s_4=n4;s_5=n5;s_6=n6;s_7=n7;
if((s_0&s_1&s_2&s_3&s_4&s_5&s_6&s_7)&0x80u) goto p1_next_tr;
if((nb4_hi&P1_CAP_B4_HI)==P1_CAP_B4_HI) goto p1_next_tr;
LFSR4_TICK(nb4_l4,nb4_hi);
}
}
u32 have_t6=0u,have_t12=0u;
for (u32 k3=0u;k3<8u&&g_win_f12<P1_CAP_F12_BW;k3++){
u32 st4=(k3==0u)?s_0:((k3==1u)?s_1:((k3==2u)?s_2:((k3==3u)?s_3 :
((k3==4u)?s_4:((k3==5u)?s_5:((k3==6u)?s_6:s_7))))));
if(st4&0x80u) continue;
u32 u0_b=(k3>>2u)&1u,u1_b=(k3>>1u)&1u,u2_b=k3&1u;u32 w03=(u0_b^1u)|((u1_b^1u)<<1u)|((u2_b^1u)<<2u)|(u1_b<<3u)|((u1_b^1u)<<5u);
if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u4_b=0u;u4_b<2u&&g_win_f12<P1_CAP_F12_BW;u4_b++){
u32 st6=st4;u32 _a1m=(AR7&AR6)>>4u,_a1x=xR7_6>>4u,_a2m=(AL7&AL6)>>4u,_a2x=xL7_6>>4u;u32 _e1b=(ER11&ER10)>>4u,_e1e=(~ER11)>>4u,_e2b=(EL11&EL10)>>4u,_e2e=(~EL11)>>4u;u32 _c1=ca1>>4u,_c2=ca2>>4u,_ce1=ER9_b1>>4u,_ce2=EL9_b1>>4u,_rw=rhs13>>4u;
for (u32 _j=0u;_j<2u;_j++){
if(_j==1u){ if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st6=eq13_step_u(st6,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_j==0u)?u4_b:u1_b);
if(st6&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;
}
if(st6&0x80u) continue;
if(!have_t6){
if((nb6_hi&P1_CAP_B6_HI)==P1_CAP_B6_HI) goto p1_next_tr;
LFSR4_TICK(nb6_l4,nb6_hi);g_eq13_ctx.i_A15=A15;g_eq13_ctx.i_AL14=AL14;g_eq13_ctx.i_EL15=EL15;g_eq13_ctx.i_EL14=EL14;g_eq13_ctx.i_ER13=ER13;g_eq13_ctx.i_AL13=AL13;lazy_eval_full32_to_ctx();g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=(u32)win_hi;g_eq13_ctx.sub=sub;g_eq13_ctx.blk=blk;g_eq13_ctx.pair=pair;g_eq13_ctx.half=half;g_eq13_ctx.idx=idx;g_eq13_ctx.d_mode=0u;g_eq13_ctx.d_A0=0u;g_eq13_ctx.d_B0=0u;have_t6=1u;
}
if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u6_b=0u;u6_b<2u&&g_win_f12<P1_CAP_F12_BW;u6_b++){
u32 st8=st6;u32 _b1m=g_eq13_ctx.w.a1_mb>>6u,_b1x=g_eq13_ctx.w.a1_mx>>6u,_b2m=g_eq13_ctx.w.a2_mb>>6u,_b2x=g_eq13_ctx.w.a2_mx>>6u;u32 _f1b=g_eq13_ctx.w.e1_cb>>6u,_f1e=g_eq13_ctx.w.e1_ce>>6u,_f2b=g_eq13_ctx.w.e2_cb>>6u,_f2e=g_eq13_ctx.w.e2_ce>>6u;u32 _d1=g_eq13_ctx.w.ca1>>6u,_d2=g_eq13_ctx.w.ca2>>6u,_de1=g_eq13_ctx.w.ce1>>6u,_de2=g_eq13_ctx.w.ce2>>6u,_drw=g_eq13_ctx.w.rhs>>6u;
for (u32 _j=0u;_j<2u;_j++){
if(_j==1u){ if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st8=eq13_step_u(st8,_b1m&1u,_b1x&1u,_b2m&1u,_b2x&1u,_f1b&1u,_f1e&1u,_f2b&1u,_f2e&1u,
_d1&1u,_d2&1u,_de1&1u,_de2&1u,_drw&1u,(_j==0u)?u6_b:0u);
if(st8&0x80u) break;
_b1m>>=1u;_b1x>>=1u;_b2m>>=1u;_b2x>>=1u;_f1b>>=1u;_f1e>>=1u;_f2b>>=1u;_f2e>>=1u;_d1>>=1u;_d2>>=1u;_de1>>=1u;_de2>>=1u;_drw>>=1u;
}
if(st8&0x80u) continue;
if((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u8_b=0u;u8_b<2u&&g_win_f12<P1_CAP_F12_BW;u8_b++){
u32 st12=st8;u32 _g1m=g_eq13_ctx.w.a1_mb>>8u,_g1x=g_eq13_ctx.w.a1_mx>>8u,_g2m=g_eq13_ctx.w.a2_mb>>8u,_g2x=g_eq13_ctx.w.a2_mx>>8u;u32 _h1b=g_eq13_ctx.w.e1_cb>>8u,_h1e=g_eq13_ctx.w.e1_ce>>8u,_h2b=g_eq13_ctx.w.e2_cb>>8u,_h2e=g_eq13_ctx.w.e2_ce>>8u;u32 _p1=g_eq13_ctx.w.ca1>>8u,_p2=g_eq13_ctx.w.ca2>>8u,_pe1=g_eq13_ctx.w.ce1>>8u,_pe2=g_eq13_ctx.w.ce2>>8u,_prw=g_eq13_ctx.w.rhs>>8u;
for (u32 _k=0u;_k<4u;_k++){
if(_k>0u){ if((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st12=eq13_step_u(st12,_g1m&1u,_g1x&1u,_g2m&1u,_g2x&1u,_h1b&1u,_h1e&1u,_h2b&1u,_h2e&1u,
_p1&1u,_p2&1u,_pe1&1u,_pe2&1u,_prw&1u,(_k==0u)?u8_b:0u);
if(st12&0x80u) break;
_g1m>>=1u;_g1x>>=1u;_g2m>>=1u;_g2x>>=1u;_h1b>>=1u;_h1e>>=1u;_h2b>>=1u;_h2e>>=1u;_p1>>=1u;_p2>>=1u;_pe1>>=1u;_pe2>>=1u;_prw>>=1u;
}
if(st12&0x80u) continue;
if(!have_t12){
if((nb12_hi&P1_CAP_B12_HI)==P1_CAP_B12_HI) goto p1_next_tr;
LFSR4_TICK(nb12_l4,nb12_hi);have_t12=1u;
}
u32 w_lo12=w03|((u4_b^1u)<<4u)|((u6_b^1u)<<6u)|(1u<<7u)|((u8_b^1u)<<8u)|0x0E00u;g_eq13_ctx.d_st12=st12;g_eq13_ctx.d_wlo12=w_lo12;
if(eq13_hi20_dfs()) return 1u;
}
}
}
}
p1_next_tr: ;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 reconstruct_core_from_pay(core112_t pk,u32 A0_tgt,u32 B0_tgt){
g_recon_tmp.ok=0u;g_recon_tmp.A0=0u;g_recon_tmp.B0=0u;u64 win_lo=(u64)pk.p0|((u64)pk.p1<<32u);u32 win_hi=(pk.p2>>24u)&0x7Fu;u32 sub=(pk.p2>>20u)&0xFu,blk=(pk.p2>>16u)&0xFu;u32 pair=(pk.p2>>1u)&0x7FFFu,half=pk.p2&1u,idx=pk.p3&0xFFFFu;u32 c0=(pair<<8u)|(sub<<4u)|blk|(((u32)win_lo&0x1FFu)<<23u);u32 c1=(u32)(win_lo>>9u);u32 c2=(u32)(win_lo>>41u)|(win_hi<<23u);u32 c3=(win_hi>>9u)&0x7FFFFFFFu;blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);krey32_t ks=half
? krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
: krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);u32 z0=0u,z1=0u,z2=0u,z3=0u,z4=0u;
for (u32 t=0u;t<=idx;t++){
for (u32 kr=0u;kr<4u;kr++){ z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
z4=krey32_step20(&ks);
}
p1_outer_t ro=unpack_outer_148b(z0,z1,z2,z3,z4);g_eq13_ctx.i_A15=ro.A15;g_eq13_ctx.i_AL14=ro.AL14;g_eq13_ctx.i_EL15=ro.EL15;g_eq13_ctx.i_EL14=ro.EL14;g_eq13_ctx.i_ER13=ro.ER13;g_eq13_ctx.i_AL13=ro.AL13;lazy_eval_full32_to_ctx();g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=win_hi;g_eq13_ctx.sub=sub;g_eq13_ctx.blk=blk;g_eq13_ctx.pair=pair;g_eq13_ctx.half=half;g_eq13_ctx.idx=idx;g_eq13_ctx.d_mode=1u;g_eq13_ctx.d_A0=A0_tgt;g_eq13_ctx.d_B0=B0_tgt;
for (u32 m=0u;m<64u;m++){
u32 u0_b=m&1u,u1_b=(m>>1u)&1u,u2_b=(m>>2u)&1u;u32 u4_b=(m>>3u)&1u,u6_b=(m>>4u)&1u,u8_b=(m>>5u)&1u;u32 ubits=u0_b|(u1_b<<1u)|(u2_b<<2u)|((u1_b^1u)<<3u)
| (u4_b<<4u)|(u1_b<<5u)|(u6_b<<6u)|(u8_b<<8u);u32 a1m=g_eq13_ctx.w.a1_mb,a1x=g_eq13_ctx.w.a1_mx,a2m=g_eq13_ctx.w.a2_mb,a2x=g_eq13_ctx.w.a2_mx;u32 e1b=g_eq13_ctx.w.e1_cb,e1e=g_eq13_ctx.w.e1_ce,e2b=g_eq13_ctx.w.e2_cb,e2e=g_eq13_ctx.w.e2_ce;u32 c1w=g_eq13_ctx.w.ca1,c2w=g_eq13_ctx.w.ca2,ce1w=g_eq13_ctx.w.ce1,ce2w=g_eq13_ctx.w.ce2,rw=g_eq13_ctx.w.rhs;u32 st=2u,urem=ubits;
for (u32 b=0u;b<12u;b++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1w&1u,c2w&1u,ce1w&1u,ce2w&1u,rw&1u,urem&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1w>>=1u;c2w>>=1u;ce1w>>=1u;ce2w>>=1u;rw>>=1u;urem>>=1u;
}
if(!(st&0x80u)){
u32 w_lo12=(~ubits)&0xFFFu;g_eq13_ctx.d_st12=st;g_eq13_ctx.d_wlo12=w_lo12;
if(eq13_hi20_dfs()) return 1u;
}
}
return 0u;
}
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0,state8_t cv1,u32 core_idx){
if(core_idx>=R40_MAX_CORES) return 0u;
core112_t pk=rd_core_pay(core_idx);
if(!reconstruct_core_from_pay(pk,cv1.w[0],cv1.w[1])||cv1.w[0]!=g_recon_tmp.A0||cv1.w[1]!=g_recon_tmp.B0) return 0u;
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3];u32 s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,g_recon_tmp.A0,g_recon_tmp.B0);u32 e2=s4_2-T2_1+cv1.w[2];u32 w5p=g_pre_w5_ref+s4_6-e2;u32 T2_0=cold_S0(g_recon_tmp.A0)+cold_MAJ(g_recon_tmp.A0,g_recon_tmp.B0,cv1.w[2]);u32 e1=s4_3-T2_0+cv1.w[3];u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,g_pre_dw4)!=(0u-g_pre_dw12)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0;u32 b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){
u32 kr=sha256_k40_at(rr);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2;u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;
}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+g_pre_dw4;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-g_pre_dw11)) return 0u;
state8_t stL=sst,stR=sst;u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){
u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;
}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15;u32 a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL);u32 e15L_b=dL+t1_15L_b;u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15;u32 a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR);u32 e15R_b=dR+t1_15R_b;u32 r16L_k=gL+SHA256_K40_16+w16;u32 r16R_k=gR+SHA256_K40_16+w16+B31_DK;u32 w15=g_pre_w15_l;u32 n_comp=0u;
#define CHK_W15_ONE() do { \
u32 a15L=a15L_b+w15,a15R=a15R_b+w15;\
u32 e15L=e15L_b+w15,e15R=e15R_b+w15;\
u32 ok15=(u32)(a15L==a15R)&(u32)((a15L&g_pre_core_xa)==g_pre_ring_apm) \
& (u32)((e15L&g_pre_core_m_e20)==g_pre_core_e1_20)&(u32)((e15R&g_pre_core_m_e20)==g_pre_core_e2_20) \
& (u32)((e15L^e15R)==g_pre_core_m_e20);\
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL);\
u32 t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);\
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL);\
u32 a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR);\
u32 e16L=cL+t1_16L,e16R=cR+t1_16R;\
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R) \
& (u32)((a16L&g_pre_core_xa)==g_pre_core_xa)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);\
if(ok16&&n_comp<R40_CAP_W15_COMP){ \
n_comp++;\
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;\
state8_t hl=compress40_reg(cv1,g_recon_tmp.wl);\
state8_t hr=compress40_reg(cv1,g_recon_tmp.wr);\
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|\
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);\
if(diff==0u){ \
for (u32 wi=0u;wi<16u;wi++){ \
store_out_m0_u32(4u * wi,b0.w[wi]);store_out_m1_u32(4u * wi,b0.w[wi]);\
store_out_m0_u32(64u+4u * wi,g_recon_tmp.wl.w[wi]);store_out_m1_u32(64u+4u * wi,g_recon_tmp.wr.w[wi]);\
} \
g_r40_found=1u;\
return 1u;\
} \
} \
} while(0)
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
CHK_W15_ONE();u32 s=lo+1u;u32 d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
#undef CHK_W15_ONE
return 0u;
}
typedef struct { u32 fc0,ci0,hi0,fc1,ci1,hi1;} a27_core2_t;
typedef struct { u32 fd0,bi0,fd1,bi1,fd2,bi2;} a27_draw3_t;
LOCAL_NOINLINE u32 a27_check_draw_vs_2cores(blk16_t b0,u32 w15_val,u32 ch,a27_core2_t c2){
if(g_macro_a32>=R40_CAP_A32_MACRO) return 0u;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,
SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};b0.w[15]=w15_val;state8_t cv1=compress40_reg(iv,b0);u32 d_hi5=(cv1.w[1]-SHA256_IV_1)>>27u;u32 d_a39=cv1.w[0]-SHA256_IV_0;u32 d_a39_lo16=d_a39&0xFFFFu,d_a39_b16=(d_a39>>16u)&1u,d_a39_hi8=(d_a39>>17u)&0xFFu;
for (u32 slot=0u;slot<2u;slot++){
u32 fc=slot?c2.fc1:c2.fc0,ci=slot?c2.ci1:c2.ci0,hi=slot?c2.hi1:c2.hi0;
if(fc&&d_hi5==hi){
if(g_macro_a32>=R40_CAP_A32_MACRO) return 0u;
g_macro_a32++;u32 gidx=(ch<<12u)|ci;
if((rd_c_pay3(gidx)>>16u)==d_a39_lo16&&g_macro_a48<R40_CAP_A48_MACRO){
g_macro_a48++;
if((rd_c_pay2(gidx)>>31u)==d_a39_b16&&rd_c_a39_hi8(gidx)==d_a39_hi8&&g_macro_g1<R40_CAP_G1_MACRO){
g_macro_g1++;
if(reconstruct_and_confirm_core(b0,cv1,gidx)) return 1u;
}
}
}
}
return 0u;
}
LOCAL_NOINLINE a27_draw3_t a27_find_draws(u32 k27){
u32 k20=k27&0xFFFFFu;a27_draw3_t d3={0u,0u,0u,0u,0u,0u};
#define CHK_D20(val20, idx14) do { \
if((val20)==k20){ \
if(!d3.fd0){ d3.fd0=1u;d3.bi0=(u32)(idx14);} \
else if(!d3.fd1){ d3.fd1=1u;d3.bi1=(u32)(idx14);} \
else if(!d3.fd2){ d3.fd2=1u;d3.bi2=(u32)(idx14);} \
} \
} while(0)
#define CHK_D20_GRP(P_V) do { \
u32 _p=(P_V),hiw=g_draw_orig_hi[_p],base=_p<<2u,b0i=_p<<3u;\
u32 lw0=g_draw_orig_lo[base|0u],lw1=g_draw_orig_lo[base|1u];\
u32 lw2=g_draw_orig_lo[base|2u],lw3=g_draw_orig_lo[base|3u];\
CHK_D20((lw0&0xFFFFu)|((hiw&0xFu)<<16u),b0i|0u);\
CHK_D20((lw0>>16u)|(((hiw>>4u)&0xFu)<<16u),b0i|1u);\
CHK_D20((lw1&0xFFFFu)|(((hiw>>8u)&0xFu)<<16u),b0i|2u);\
CHK_D20((lw1>>16u)|(((hiw>>12u)&0xFu)<<16u),b0i|3u);\
CHK_D20((lw2&0xFFFFu)|(((hiw>>16u)&0xFu)<<16u),b0i|4u);\
CHK_D20((lw2>>16u)|(((hiw>>20u)&0xFu)<<16u),b0i|5u);\
CHK_D20((lw3&0xFFFFu)|(((hiw>>24u)&0xFu)<<16u),b0i|6u);\
CHK_D20((lw3>>16u)|(((hiw>>28u)&0xFu)<<16u),b0i|7u);\
} while(0)
for (u32 p=0u;p<2048u;p+=2u){
CHK_D20_GRP(p);CHK_D20_GRP(p|1u);
}
#undef CHK_D20_GRP
#undef CHK_D20
return d3;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch0(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[0u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch1(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[512u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch2(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[1024u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch3(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[1536u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch4(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[2048u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch5(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[2560u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch6(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[3072u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch7(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[3584u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch8(u32 k27){
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_c_A38[4096u|w];u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&0x07FFFFFFu)==k27){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE u32 a27_verify_pair(blk16_t b0,u32 batch_off,u32 ch,a27_draw3_t d3,a27_core2_t c2){
if(!d3.fd0||!c2.fc0) return 0u;
for (u32 s=0u;s<3u;s++){
u32 fd=(s==0u)?d3.fd0:((s==1u)?d3.fd1:d3.fd2);u32 bi=(s==0u)?d3.bi0:((s==1u)?d3.bi1:d3.bi2);
if(fd&&a27_check_draw_vs_2cores(b0,batch_off|((bi&0x3FC0u)<<12u)|((bi&0x3Fu)<<26u),ch,c2)) return 1u;
}
return 0u;
}
#define CE_DRAW_ASC(a, b) do { \
u32 _ka=g_draw_k[(a)],_kb=g_draw_k[(b)];\
u32 _lo=(_ka<_kb)?_ka:_kb,_hi=(_ka<_kb)?_kb:_ka;\
g_draw_k[(a)]=_lo;g_draw_k[(b)]=_hi;\
} while(0)
#define CE_MRG_ASC(a, b) do { \
u32 _ka=g_mrg_k[(a)],_kb=g_mrg_k[(b)];\
u32 _lo=(_ka<_kb)?_ka:_kb,_hi=(_ka<_kb)?_kb:_ka;\
g_mrg_k[(a)]=_lo;g_mrg_k[(b)]=_hi;\
} while(0)
#define OE_BLK8(OP, base, stride) do { \
OP((base)+0u,(base)+0u+(stride));OP((base)+1u,(base)+1u+(stride));\
OP((base)+2u,(base)+2u+(stride));OP((base)+3u,(base)+3u+(stride));\
OP((base)+4u,(base)+4u+(stride));OP((base)+5u,(base)+5u+(stride));\
OP((base)+6u,(base)+6u+(stride));OP((base)+7u,(base)+7u+(stride));\
} while(0)
#define OE_BLK16(OP, base, stride) do { OE_BLK8(OP, (base), (stride)); OE_BLK8(OP, (base)+8u, (stride)); } while (0)
#define OE_BLK32(OP, base, stride) do { OE_BLK16(OP, (base), (stride)); OE_BLK16(OP, (base)+16u, (stride)); } while (0)
#define OE_K4(OP, base) do { OP((base)+0u,(base)+4u); OP((base)+1u,(base)+5u); OP((base)+2u,(base)+6u); OP((base)+3u,(base)+7u); } while (0)
#define OE_K2(OP, base) do { OP((base)+0u,(base)+2u); OP((base)+1u,(base)+3u); } while (0)
#define OE_K2_4(OP, base) do { OE_K2(OP,(base)); OE_K2(OP,(base)+4u); OE_K2(OP,(base)+8u); OE_K2(OP,(base)+12u); } while (0)
#define OE_K1_4(OP, base) do { OP((base)+0u,(base)+1u); OP((base)+2u,(base)+3u); OP((base)+4u,(base)+5u); OP((base)+6u,(base)+7u); } while (0)
#define OE_K1_8(OP, base) do { OE_K1_4(OP,(base)); OE_K1_4(OP,(base)+8u); } while (0)
#define OE_SORT16_GREEN(OP, g) do { \
OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u);\
OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u);\
OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u);\
OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u);\
OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u);\
OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u);\
OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u);\
OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u);\
OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u);\
OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);\
OP((g)+1u,(g)+4u);OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);\
OP((g)+2u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);\
OP((g)+3u,(g)+8u);OP((g)+7u,(g)+12u);\
OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u);OP((g)+7u,(g)+9u);\
OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u);OP((g)+9u,(g)+10u);\
OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u);\
} while(0)
LOCAL_NOINLINE void oddeven_sort_16384_draws_asc(void){
for (u32 g=0u;g<R40_BATCH_DRAWS;g+=16u){ OE_SORT16_GREEN(CE_DRAW_ASC,g);}
for (u32 g=0u;g<R40_BATCH_DRAWS;g+=32u){
OE_BLK16(CE_DRAW_ASC,g,16u);OE_BLK8(CE_DRAW_ASC,g+8u,8u);OE_K4(CE_DRAW_ASC,g+4u);OE_K4(CE_DRAW_ASC,g+12u);OE_K4(CE_DRAW_ASC,g+20u);OE_K2_4(CE_DRAW_ASC,g+2u);OE_K2(CE_DRAW_ASC,g+18u);OE_K2(CE_DRAW_ASC,g+22u);OE_K2(CE_DRAW_ASC,g+26u);OE_K1_8(CE_DRAW_ASC,g+1u);OE_K1_4(CE_DRAW_ASC,g+17u);CE_DRAW_ASC(g+25u,g+26u);CE_DRAW_ASC(g+27u,g+28u);CE_DRAW_ASC(g+29u,g+30u);
}
for (u32 p=32u;p<=8192u;p <<= 1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_BATCH_DRAWS;g+=blk){
for (u32 t=0u;t<p;t+=32u){ OE_BLK32(CE_DRAW_ASC,g+t,p);}
for (u32 k=p>>1u;k>=32u;k >>= 1u){
u32 lim=blk-k,step=k<<1u;
for (u32 s=k;s<lim;s+=step){
for (u32 t=0u;t<k;t+=32u){ OE_BLK32(CE_DRAW_ASC,g+s+t,k);}
}
}
for (u32 s=16u;s<blk-48u;s+=64u){ OE_BLK16(CE_DRAW_ASC,g+s,16u);OE_BLK16(CE_DRAW_ASC,g+s+32u,16u);}
OE_BLK16(CE_DRAW_ASC,g+blk-48u,16u);
for (u32 s=8u;s<blk-56u;s+=64u){ OE_BLK8(CE_DRAW_ASC,g+s,8u);OE_BLK8(CE_DRAW_ASC,g+s+16u,8u);OE_BLK8(CE_DRAW_ASC,g+s+32u,8u);OE_BLK8(CE_DRAW_ASC,g+s+48u,8u);}
OE_BLK8(CE_DRAW_ASC,g+blk-56u,8u);OE_BLK8(CE_DRAW_ASC,g+blk-40u,8u);OE_BLK8(CE_DRAW_ASC,g+blk-24u,8u);
for (u32 s=4u;s<blk-60u;s+=64u){ OE_K4(CE_DRAW_ASC,g+s);OE_K4(CE_DRAW_ASC,g+s+8u);OE_K4(CE_DRAW_ASC,g+s+16u);OE_K4(CE_DRAW_ASC,g+s+24u);OE_K4(CE_DRAW_ASC,g+s+32u);OE_K4(CE_DRAW_ASC,g+s+40u);OE_K4(CE_DRAW_ASC,g+s+48u);OE_K4(CE_DRAW_ASC,g+s+56u);}
OE_K4(CE_DRAW_ASC,g+blk-60u);OE_K4(CE_DRAW_ASC,g+blk-52u);OE_K4(CE_DRAW_ASC,g+blk-44u);OE_K4(CE_DRAW_ASC,g+blk-36u);OE_K4(CE_DRAW_ASC,g+blk-28u);OE_K4(CE_DRAW_ASC,g+blk-20u);OE_K4(CE_DRAW_ASC,g+blk-12u);
for (u32 s=2u;s<blk-62u;s+=64u){ OE_K2_4(CE_DRAW_ASC,g+s);OE_K2_4(CE_DRAW_ASC,g+s+16u);OE_K2_4(CE_DRAW_ASC,g+s+32u);OE_K2_4(CE_DRAW_ASC,g+s+48u);}
OE_K2_4(CE_DRAW_ASC,g+blk-62u);OE_K2_4(CE_DRAW_ASC,g+blk-46u);OE_K2_4(CE_DRAW_ASC,g+blk-30u);OE_K2(CE_DRAW_ASC,g+blk-14u);OE_K2(CE_DRAW_ASC,g+blk-10u);OE_K2(CE_DRAW_ASC,g+blk-6u);
for (u32 s=1u;s<blk-63u;s+=64u){ OE_K1_8(CE_DRAW_ASC,g+s);OE_K1_8(CE_DRAW_ASC,g+s+16u);OE_K1_8(CE_DRAW_ASC,g+s+32u);OE_K1_8(CE_DRAW_ASC,g+s+48u);}
OE_K1_8(CE_DRAW_ASC,g+blk-63u);OE_K1_8(CE_DRAW_ASC,g+blk-47u);OE_K1_8(CE_DRAW_ASC,g+blk-31u);OE_K1_4(CE_DRAW_ASC,g+blk-15u);CE_DRAW_ASC(g+blk-7u,g+blk-6u);CE_DRAW_ASC(g+blk-5u,g+blk-4u);CE_DRAW_ASC(g+blk-3u,g+blk-2u);
}
}
}
LOCAL_NOINLINE void oddeven_merge_4096_3072_asc(void){
for (u32 t=0u;t<3072u;t+=32u){ OE_BLK32(CE_MRG_ASC,t,4096u);}
for (u32 k=2048u;k>=32u;k >>= 1u){
u32 lim=R40_MRG_ACTIVE-k,step=k<<1u;
for (u32 s=k;s<lim;s+=step){
u32 max_t=((s+k)<=lim)?k:(lim-s);
for (u32 t=0u;t<max_t;t+=32u){ OE_BLK32(CE_MRG_ASC,s+t,k);}
}
}
for (u32 s=16u;s<R40_MRG_ACTIVE-16u;s+=32u){ OE_BLK16(CE_MRG_ASC,s,16u);}
for (u32 s=8u;s<R40_MRG_ACTIVE-24u;s+=32u){ OE_BLK8(CE_MRG_ASC,s,8u);OE_BLK8(CE_MRG_ASC,s+16u,8u);}
OE_BLK8(CE_MRG_ASC,R40_MRG_ACTIVE-24u,8u);
for (u32 s=4u;s<R40_MRG_ACTIVE-28u;s+=32u){ OE_K4(CE_MRG_ASC,s);OE_K4(CE_MRG_ASC,s+8u);OE_K4(CE_MRG_ASC,s+16u);OE_K4(CE_MRG_ASC,s+24u);}
OE_K4(CE_MRG_ASC,R40_MRG_ACTIVE-28u);OE_K4(CE_MRG_ASC,R40_MRG_ACTIVE-20u);OE_K4(CE_MRG_ASC,R40_MRG_ACTIVE-12u);
for (u32 s=2u;s<R40_MRG_ACTIVE-30u;s+=32u){ OE_K2_4(CE_MRG_ASC,s);OE_K2_4(CE_MRG_ASC,s+16u);}
OE_K2_4(CE_MRG_ASC,R40_MRG_ACTIVE-30u);OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE-14u);OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE-10u);OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE-6u);
for (u32 s=1u;s<R40_MRG_ACTIVE-31u;s+=32u){ OE_K1_8(CE_MRG_ASC,s);OE_K1_8(CE_MRG_ASC,s+16u);}
OE_K1_8(CE_MRG_ASC,R40_MRG_ACTIVE-31u);OE_K1_4(CE_MRG_ASC,R40_MRG_ACTIVE-15u);CE_MRG_ASC(R40_MRG_ACTIVE-7u,R40_MRG_ACTIVE-6u);CE_MRG_ASC(R40_MRG_ACTIVE-5u,R40_MRG_ACTIVE-4u);CE_MRG_ASC(R40_MRG_ACTIVE-3u,R40_MRG_ACTIVE-2u);
}
#undef OE_SORT16_GREEN
#undef OE_K1_8
#undef OE_K1_4
#undef OE_K2_4
#undef OE_K2
#undef OE_K4
#undef OE_BLK32
#undef OE_BLK16
#undef OE_BLK8
#undef CE_MRG_ASC
#undef CE_DRAW_ASC
#define COPY_DRAW16(D_O, S_O) do { \
u32 _d=(D_O),_s=(S_O);\
g_mrg_k[_d+0u]=g_draw_k[_s+0u];g_mrg_k[_d+1u]=g_draw_k[_s+1u];g_mrg_k[_d+2u]=g_draw_k[_s+2u];g_mrg_k[_d+3u]=g_draw_k[_s+3u];\
g_mrg_k[_d+4u]=g_draw_k[_s+4u];g_mrg_k[_d+5u]=g_draw_k[_s+5u];g_mrg_k[_d+6u]=g_draw_k[_s+6u];g_mrg_k[_d+7u]=g_draw_k[_s+7u];\
g_mrg_k[_d+8u]=g_draw_k[_s+8u];g_mrg_k[_d+9u]=g_draw_k[_s+9u];g_mrg_k[_d+10u]=g_draw_k[_s+10u];g_mrg_k[_d+11u]=g_draw_k[_s+11u];\
g_mrg_k[_d+12u]=g_draw_k[_s+12u];g_mrg_k[_d+13u]=g_draw_k[_s+13u];g_mrg_k[_d+14u]=g_draw_k[_s+14u];g_mrg_k[_d+15u]=g_draw_k[_s+15u];\
} while(0)
LOCAL_NOINLINE void copy_draw_3072(u32 src_off){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=32u){ COPY_DRAW16(4096u+i,src_off+i);COPY_DRAW16(4096u+i+16u,src_off+i+16u);}
}
#undef COPY_DRAW16
#define ADJ_OR(idx) ((u32)((g_mrg_k[(idx)] ^ g_mrg_k[(idx) + 1u]) == 1u))
#define ADJ_OR8(p) (ADJ_OR((p)+0u) | ADJ_OR((p)+1u) | ADJ_OR((p)+2u) | ADJ_OR((p)+3u) | ADJ_OR((p)+4u) | ADJ_OR((p)+5u) | ADJ_OR((p)+6u) | ADJ_OR((p)+7u))
LOCAL_NOINLINE u32 find_next_a27_hit(u32 start_q){
u32 p=start_q&~63u;
if(start_q>p){
for (u32 q=start_q;q<p+64u&&q<R40_MRG_ACTIVE-1u;q++){
if((g_mrg_k[q]^g_mrg_k[q+1u])==1u) return q;
}
p+=64u;
}
for (;p<R40_MRG_ACTIVE-64u;p+=64u){
u32 hit=ADJ_OR8(p)|ADJ_OR8(p+8u)|ADJ_OR8(p+16u)|ADJ_OR8(p+24u)
| ADJ_OR8(p+32u)|ADJ_OR8(p+40u)|ADJ_OR8(p+48u)|ADJ_OR8(p+56u);
if(hit){
for (u32 q=p;q<p+64u;q++) if((g_mrg_k[q]^g_mrg_k[q+1u])==1u) return q;
}
}
for (u32 q=(p>start_q?p:start_q);q<R40_MRG_ACTIVE-1u;q++){
if((g_mrg_k[q]^g_mrg_k[q+1u])==1u) return q;
}
return R40_MRG_ACTIVE;
}
#undef ADJ_OR8
#undef ADJ_OR
#define COPY_CORE8(OFF, W_IDX) do { \
blk8_u32_t _ka0=g_c_A38[(OFF)|(W_IDX)];\
u32 _o=(W_IDX)<<3u;\
g_mrg_k[_o+0u]=((_ka0.v[0]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+1u]=((_ka0.v[1]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+2u]=((_ka0.v[2]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+3u]=((_ka0.v[3]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+4u]=((_ka0.v[4]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+5u]=((_ka0.v[5]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+6u]=((_ka0.v[6]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+7u]=((_ka0.v[7]&0x07FFFFFFu)<<1u)|1u;\
} while(0)
LOCAL_NOINLINE u32 run_chunk_ch0(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(0u,w);}
copy_draw_3072(0u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch0(k27);if(a27_verify_pair(b0,batch_off,0u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch1(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(512u,w);}
copy_draw_3072(1184u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch1(k27);if(a27_verify_pair(b0,batch_off,1u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch2(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1024u,w);}
copy_draw_3072(3008u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch2(k27);if(a27_verify_pair(b0,batch_off,2u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch3(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1536u,w);}
copy_draw_3072(4832u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch3(k27);if(a27_verify_pair(b0,batch_off,3u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch4(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2048u,w);}
copy_draw_3072(6656u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch4(k27);if(a27_verify_pair(b0,batch_off,4u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch5(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2560u,w);}
copy_draw_3072(8480u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch5(k27);if(a27_verify_pair(b0,batch_off,5u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch6(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3072u,w);}
copy_draw_3072(10304u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch6(k27);if(a27_verify_pair(b0,batch_off,6u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch7(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3584u,w);}
copy_draw_3072(12128u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch7(k27);if(a27_verify_pair(b0,batch_off,7u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch8(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(4096u,w);}
copy_draw_3072(13312u);oddeven_merge_4096_3072_asc();u32 q=0u;
while(g_macro_a27<R40_CAP_A27_MACRO){
q=find_next_a27_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if(d3.fd0){ a27_core2_t c2=a27_find_cores_ch8(k27);if(a27_verify_pair(b0,batch_off,8u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
#undef COPY_CORE8
LOCAL_NOINLINE void ce_core_asc(u32 ia,u32 ib){
if(ib>=R40_MAX_CORES) return;
u32 ka=rd_c_A38(ia),kb=rd_c_A38(ib);
if((ka&0x07FFFFFFu)>(kb&0x07FFFFFFu)){
u32 ha=rd_c_a39_hi8(ia),hb=rd_c_a39_hi8(ib);core112_t pa=rd_core_pay(ia),pb=rd_core_pay(ib);wr_core_slot(ia,kb,hb,pb);wr_core_slot(ib,ka,ha,pa);
}
}
LOCAL_NOINLINE void phase1_sort_cores_global_asc(void){
if(g_ncores==0u) return;
u32 a38_0=g_c_A38[0u].v[0u],hi8_0=rd_c_a39_hi8(0u);core112_t p_0=rd_core_pay(0u);
for (u32 m=g_ncores;m<R40_MAX_CORES;m++){ wr_core_slot(m,a38_0,hi8_0,p_0);}
for (u32 p=1u;p<R40_SORT_PAD;p <<= 1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){
for (u32 t=0u;t<p;t++){ ce_core_asc(g+t,g+t+p);}
}
for (u32 k=p>>1u;k>0u;k >>= 1u){
u32 lim=blk-k,step=k<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){
for (u32 s=k;s<lim;s+=step){
for (u32 t=0u;t<k;t++){ ce_core_asc(g+s+t,g+s+t+k);}
}
}
}
}
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if((lo&0x3FFFFFFFFFFULL)==0ULL){
g_sup_eq12=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
(void)phase1_run_window(hi,lo);lo++;
if(lo==0ULL) hi++;
}
phase1_sort_cores_global_asc();
return (g_ncores>0u)?1u:0u;
}
typedef struct {
blk16_t b0;u32 a15,b15,c15,e15,f15,g15;u32 a16_base,e16_base,c26,c27,c28,c29,w14;u32 c_r16,c_r17,c_r18;
} sw_hoist_t;
LOCAL_NOINLINE u32 run_batch_p2(sw_hoist_t sw,u32 batch){
u32 a15=sw.a15,b15=sw.b15,c15=sw.c15,e15=sw.e15,f15=sw.f15,g15=sw.g15;u32 c26=sw.c26,c27=sw.c27,c28=sw.c28,c29=sw.c29,w14=sw.w14;u32 c_r16=sw.c_r16,c_r17=sw.c_r17,c_r18=sw.c_r18;u32 batch_off=batch<<16u;u32 a16_b=sw.a16_base+batch_off,e16_b=sw.e16_base+batch_off;
#define R40_RND_MAJ(w, k) do { \
u32 _t1=(h+(k))+(w)+S1(e)+CH(e,f,g);\
u32 _xn=a^b;\
u32 _t2=S0(a)+((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
} while(0)
for (u32 bi_lo=0u;bi_lo<256u;bi_lo++){
u32 bi18_0=bi_lo<<18u,w15_0=batch_off|bi18_0;u32 a16_0=a16_b+bi18_0,e16_0=e16_b+bi18_0,c29_0=c29+w15_0;u32 e16_0_k19=e16_0+SHA256_K40_19;u32 lo_even=0u;
for (u32 qg=0u;qg<8u;qg++){
u32 hiw=0u;
#define A3A_ONE_LANE(QL_V) do { \
u32 q=(qg<<3u)|(QL_V);\
u32 q26=q<<26u,_bi=(bi_lo<<6u)|q;\
u32 _w15=w15_0|q26,_c29w=c29_0+q26;\
u32 a=a16_0+q26,b=a15,c=b15,d=c15;\
u32 e=e16_0+q26,f=e15,g=f15,h=g15;\
u32 w17=s1(_w15),w19=s1(w17),w21=s1(w19),w23=s1(w21),w24=w17<<1u,w25=s1(w23);\
u32 s1w24=s1(w24),s1w25=s1(w25);\
u32 s0w15=s0(_w15),s0w17=s0(w17),s0w19=s0(w19),s0w21=s0(w21),s0w23=s0(w23);\
u32 xab=a^b;\
{ u32 t1=c_r16+S1(e)+CH(e,f,g),t2=S0(a)+((xab&(b^c))^b);\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=c_r17+w17+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=c_r18+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=(e16_0_k19+q26)+w19+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=(h+SHA256_K40_20)+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
R40_RND_MAJ(w21,SHA256_K40_21);R40_RND_MAJ(_w15,SHA256_K40_22);\
R40_RND_MAJ(w23,SHA256_K40_23);R40_RND_MAJ(w24,SHA256_K40_24);R40_RND_MAJ(w25,SHA256_K40_25);\
u32 w26=s1w24+w19+c26;R40_RND_MAJ(w26,SHA256_K40_26);\
u32 w27=s1w25+c27;R40_RND_MAJ(w27,SHA256_K40_27);\
u32 w28=s1(w26)+w21+c28;R40_RND_MAJ(w28,SHA256_K40_28);\
u32 w29=s1(w27)+_c29w;R40_RND_MAJ(w29,SHA256_K40_29);\
u32 w30=s1(w28)+w23+s0w15+w14;R40_RND_MAJ(w30,SHA256_K40_30);\
u32 w31=s1(w29)+w24+_w15;R40_RND_MAJ(w31,SHA256_K40_31);\
u32 w32=s1(w30)+w25+s0w17;R40_RND_MAJ(w32,SHA256_K40_32);\
u32 w33=s1(w31)+w26+w17;R40_RND_MAJ(w33,SHA256_K40_33);\
u32 w34=s1(w32)+w27+s0w19;R40_RND_MAJ(w34,SHA256_K40_34);\
u32 w35=s1(w33)+w28+w19;R40_RND_MAJ(w35,SHA256_K40_35);\
u32 w36=s1(w34)+w29+s0w21;R40_RND_MAJ(w36,SHA256_K40_36);\
u32 w37=s1(w35)+w30+w21+s0w15;R40_RND_MAJ(w37,SHA256_K40_37);\
u32 w38=(s1(w36)+w31+s0w23+_w15)&0x07FFFFFFu;\
u32 xn_38=a^b;\
u32 a38_lo27=((h+SHA256_K40_38)+w38+S1(e)+CH(e,f,g)+S0(a)+((xn_38&xab)^b))&0x07FFFFFFu;\
g_draw_k[_bi]=a38_lo27<<1u;\
if((QL_V)&1u) g_draw_orig_lo[(bi_lo<<5u)|(q>>1u)]=lo_even|((a38_lo27&0xFFFFu)<<16u);\
else lo_even=a38_lo27&0xFFFFu;\
hiw=(hiw>>4u)|(((a38_lo27>>16u)&0xFu)<<28u);\
} while(0)
for (u32 ql=0u;ql<8u;ql+=2u){
A3A_ONE_LANE(ql);A3A_ONE_LANE(ql|1u);
}
#undef A3A_ONE_LANE
g_draw_orig_hi[(bi_lo<<3u)|qg]=hiw;
}
}
#undef R40_RND_MAJ
oddeven_sort_16384_draws_asc();
if(run_chunk_ch0(sw.b0,batch_off)) return 1u;
if(run_chunk_ch1(sw.b0,batch_off)) return 1u;
if(run_chunk_ch2(sw.b0,batch_off)) return 1u;
if(run_chunk_ch3(sw.b0,batch_off)) return 1u;
if(run_chunk_ch4(sw.b0,batch_off)) return 1u;
if(run_chunk_ch5(sw.b0,batch_off)) return 1u;
if(run_chunk_ch6(sw.b0,batch_off)) return 1u;
if(run_chunk_ch7(sw.b0,batch_off)) return 1u;
if(run_chunk_ch8(sw.b0,batch_off)) return 1u;
return 0u;
}
LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi,u64 mi_lo,u64 sw_idx){
u32 p2_c0=(u32)sw_idx;u32 p2_c1=((u32)(sw_idx>>32u)&0x1FFFu)|((u32)(mi_lo&0x0007FFFFULL)<<13u);u32 p2_c2=(u32)(mi_lo>>19u);u32 p2_c3=0x80000000u|((u32)(mi_lo>>51u))|((u32)(mi_hi&0x0003FFFFULL)<<13u);blk16_t b0;b0.w[7]=0u;b0.w[8]=0u;b0.w[9]=0u;b0.w[10]=0u;b0.w[11]=p2_c0^g_coin0;b0.w[12]=p2_c1^g_coin1;b0.w[13]=p2_c2^g_coin2;b0.w[14]=p2_c3^g_coin3;b0.w[15]=0u;b0.w[6]=0u;b0.w[5]=0u-b0.w[14];b0.w[4]=0u-b0.w[13]-s0(b0.w[5]);b0.w[3]=0u-b0.w[12]-s0(b0.w[4]);b0.w[2]=0u-b0.w[11]-s0(b0.w[3]);b0.w[1]=0u-s0(b0.w[2]);b0.w[0]=0u-s1(b0.w[14])-s0(b0.w[1]);state8_t st15={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,
SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
for (u32 r=0u;r<15u;r++){
st15=sha256_round_val(st15,qb0,sha256_k40_at(r));qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14;
}
sw_hoist_t swh;swh.b0=b0;swh.a15=st15.w[0];swh.b15=st15.w[1];swh.c15=st15.w[2];swh.e15=st15.w[4];swh.f15=st15.w[5];swh.g15=st15.w[6];u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15;u32 t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);swh.a16_base=t1_15_base+t2_15;swh.e16_base=st15.w[3]+t1_15_base;swh.c26=s0(b0.w[11]);swh.c27=s0(b0.w[12])+b0.w[11];swh.c28=s0(b0.w[13])+b0.w[12];swh.c29=s0(b0.w[14])+b0.w[13];swh.w14=b0.w[14];swh.c_r16=st15.w[6]+SHA256_K40_16;swh.c_r17=st15.w[5]+SHA256_K40_17;swh.c_r18=st15.w[4]+SHA256_K40_18;
for (u32 batch=0u;batch<R40_BATCHES_WIN;batch++){
if(run_batch_p2(swh,batch)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_p2(void){
const u64 lim_hi=R40_G_MACRO_HI,lim_lo=R40_G_MACRO_LO;u64 mi_hi=0ULL,mi_lo=0ULL;
while(mi_hi<lim_hi||(mi_hi==lim_hi&&mi_lo<lim_lo)){
if((mi_lo&0xFFFFFFFFFULL)==0ULL){
g_sup_eq12=0ULL;g_sup_f12_p2=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
g_macro_g1=0u;g_macro_a27=0ULL;g_macro_a32=0ULL;g_macro_a48=0u;
for (u64 sw=0ULL;sw<R40_K_MACRO;sw++){
if(run_subwindow_p2(mi_hi,mi_lo,sw)) return 1u;
}
u64 nlo=mi_lo+1ULL;
if(nlo<mi_lo) mi_hi++;
mi_lo=nlo;
}
return 0u;
}
u32 r40_ch35_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
g_coin0=coin0;g_coin1=coin1;g_coin2=coin2;g_coin3=coin3;
g_coin4=coin4;g_coin5=coin5;g_coin6=coin6;g_coin7=coin7;
g_r40_found=0u;
g_ncores=0u;
if(!preprocess_select_path_and_witness()||!bind_preproc_sel()) return 0u;
phase1_collect_routeB_cores();
if(g_ncores==0u) return 0u;
return phase2_online_p2();
}
```

---

## Appendix F: Phase-1 `B = 1` Kreyvium `67.1M`-Outer Native C Census (`SHA-256 a178733bac1c9486e4a4b9acb1f786668091740b02517355cf2831e01b0a8c72`) & In-Sandbox `65,536`-Outer Live Census (`H8`)

- **Participant-Run Native C `B = 1` FSE-2016 Kreyvium + BitSlice-Unified `eq13` Census (`N = 67,108,864 = 1,024` streams x `65,536` outers, SHA-256 `a178733bac1c9486e4a4b9acb1f786668091740b02517355cf2831e01b0a8c72`, ZERO per-outer cap, `0.00e+00` per-outer truncation):**
```text
KREYVIUM_KAT_200x138b: bad=0 (0=EXACT FSE 2016 BIT-PARITY!)
CENSUS_CH35_KREYVIUM_67M (N=67108864 = 1024 streams x 65536 B=1 outers):
  nb1  : tot=   50189295  mu/tr=0.747879  mu/str=  49012.98  sd/str=  108.63  Fano_str=0.2408  B_det=1
  nb2  : tot=   39230163  mu/tr=0.584575  mu/str=  38310.71  sd/str=  123.38  Fano_str=0.3974  B_det=1
  nb3  : tot=   31785426  mu/tr=0.473640  mu/str=  31040.46  sd/str=  125.72  Fano_str=0.5092  B_det=1
  nb4  : tot=   21792403  mu/tr=0.324732  mu/str=  21281.64  sd/str=  117.45  Fano_str=0.6481  B_det=1
  nb6  : tot=   10999160  mu/tr=0.163900  mu/str=  10741.37  sd/str=   89.22  Fano_str=0.7410  B_det=1
  nb12 : tot=     667781  mu/tr=0.009951  mu/str=    652.13  sd/str=   25.84  Fano_str=1.0238  B_det=1
  nlo  : tot=  517979831  mu/tr=7.718501  mu/str= 505839.68  sd/str= 2193.73  Fano_str=9.5138  B_det=310
  hi20 : tot=    8999945  mu/tr=0.134110  mu/str=   8789.01  sd/str=  568.46  Fano_str=36.7668  B_det=58240
  f13  : tot=        130  mu/tr=0.000002  mu/str=      0.13  sd/str=    0.60  Fano_str=2.8451  B_det=9472
  Per-outer second moments & maxes: E[nlo^2]=137.6709 (max=250<=310) | E[hi20^2]=4.8513 (max=612<=58240) | E[f13^2]=0.000006 (max=12<=9472)
  Exact F13 expected = 148.00 vs observed = 130 (ratio = 0.8784)
```
- **In-Sandbox Organizer-Executed Live Census (`verify_h8_mean_sample.py`, `N = 65,536` complete live `B = 1` 148-bit Kreyvium outers, enters no bound):** Exact per-stage counts: dense upstream stages (`>= 2^-7`/outer) `nb1=49,029 (0.7481/tr)`, `nb2=38,316`, `nb4=21,435`, `nb6=10,805`, `nb12=640`, `nlo2=188,686 (max=39<=62)`, `nlo1=128,827 (max=72<=248)`, `hi20=7,969 (0.1216/tr, max=70<=67,584)`; rare deep stages (`< 2^-7`/outer) remain H4-derived first moments with exact complete-outer count & CP95 upper bound `f13=2/65,536 -> CP95 <= 1.10e-04` (consistent with `2^-17.91 = 4.06e-6`), `det_ok=256/256`.
