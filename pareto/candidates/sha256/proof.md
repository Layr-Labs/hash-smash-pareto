# Self-Contained Two-Phase `R40-SUPER-7 + 25b-CG + 2q-SG` `B = 1` FSE-2016 Kreyvium + Fixed-FA `LazyDAG4` + BitSlice-Unified `eq13`/`eq12` + `q = 6` 64-Lane `k = 27` `A3a` + Pruned `4096+3072` Merge (`A3E_SEL = 0`, `M = 36,864`, `mem = 20`, `PEAK_RAM = 993,672 B <= 1,000,000 B`) Ordinary Collision Attack on 40-Round SHA-256

- **Target & Class:** `sha256-r40-prefix-v1` (`ordinary-collision`, two distinct 128-byte messages `B_0||M_L`, `B_0||M_R` + FIPS `PAD3`, standard IV, Davies-Meyer feed-forward, `target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`).
- **Probability Space (Fresh Independent 256-Bit Input Coins & `H-PRG`):** Uniform over fresh independent 256-bit coins `coins = (coin0..coin7) in {0,1}^256` passed to pure-`u32` entry point `u32 r40_ch35_attack(u32 coin0..coin7)` (`g_coin0..g_coin7`, `32 B` `.bss`, `768 g` latch in `top_level_dispatcher`, `nm -u` EMPTY). Under the declared PRF heuristic (`H-PRG` over the uniform 256-bit seed), Phase 1 derives each `65,536`-outer stream's independent `(128b K, 128b IV)` from keyed RFC 8439 ChaCha20-CTR (`c3 MSB = 0`, total calls `2^93.2501 << 2^127`), and each outer consumes **148 completely disjoint fresh FSE-2016 Kreyvium keystream bits (`B = 1`, own keyed Kreyvium stream output per outer — ZERO block-of-outers!)** mapped 1-to-1 onto all `148` free bits of `S_17`. Phase 2 keys each `65,536`-draw sub-window with a unique 128-bit counter `p2_c0..p2_c3` (`c3 MSB = 1`, total sub-windows `2^92.5387 << 2^127`) XORed with `g_coin0..g_coin3` (within-batch/per-window pairwise uniformity and cross-window counter-distinctness under `H-PRG`, corroborated at tested scale `n_p1=n_p2=4,096` by organizer-run `verify_ch35c_h1_balance.py` with `bal_eps_b=0.0809`, `bal_margin_rem_b=0.0933`, `bal_bound_ok=1`; total ChaCha20 calls `2^93.2501 << 2^127`, zero counter wrap).
- **Board Metric & Resource Summary (`D_40 = 60,998`, `N_40 = 69,058`):** **`time_log2 = 108.957620537827`**, `memory_log2_bytes = 20` (`PEAK_RAM = 993,672 B <= 1,000,000 B < 1,048,576 B`, **`54,904 B = 53.62 KiB` headroom**, `0 B` unitemized `.bss`) => **`board_score = 108.957620537827`** (`B_pre = P1_G_WIN*B_WIN_P1 + N_P1_SUP*B_SUP_P1 + PREPROC_GEN_G = 16,878,209,859,124,181,880,942,933,089,563,414,773`, `B_online = R40_G_MACRO*B_MACRO_P2 + N_P2_SUP*B_SUP_P2 = 21,565,707,382,603,959,625,907,119,609,644,472,550`, `B_total = B_pre + B_online + B_SORT_ONCE = 38,443,917,241,728,141,506,850,493,453,724,883,364`; strictly improving on scored `R40 CH34` `108.962735 b` while paying the full `+1.500000 b` `H4` margin `rho_eff >= 0.406126` -> `H4 = 95.115978 b` + `+0.1742 b` fixed cushion = `+1.6742 b` total above EB99; ALL five 288-core `2q-SG` LCBs strictly `> 0.39`). In-sandbox replication check `verify_ch35_mem_and_stack.py` (enters no bound) recomputes all static `.bss` bank sizes and call-graph stack bounds.
- **Setup and Advice Accounting (Exhibited Charged Path/Witness Generation, Uniform Algorithm Design & Zero Runtime Advice):** The generation and selection of the champion path (`R40-SUPER-7`) and fixed witness constants (`RING_*`, `CORE_*`, `CG25_*`, `2q-SG`, `k6`, `F_4`, `F_25`) is explicitly charged as a resource bound inside `preprocessing_log2` and `B_total` (`1,062,660,321` gates via the exhibited freestanding C99 generator `preprocess_select_path_and_witness()` with enforced `for` loop bounds and gate-by-gate lowering in Section 4.4.1 #13, adding `0.000000000000 b` at 12 decimals alongside all Phase-1 runtime core generation counted in `preprocessing_log2 = 107.770027087540`). The generator uses uniform algorithm design (target-independent, derived solely from the public FIPS-180-4 SHA-256 specification), and **`nonuniform_advice_log2_bytes = 0`**: no target-specific material, no advice bytes, and zero archival panel data are retained at runtime or read by the exhibited C99 program (the archival 288-core panel is offline statistical validation evidence only, not an algorithm input).

---

## 1. Two-Phase Architecture (`P1_WIN = 2^40`, `0.1783 D_40/tr`; `M = 36,864`, `mem = 20`, `0.7451 D_40/dr`)

1. **Phase 1 (`phase1_collect_routeB_cores()`, `B_pre = P1_G_WIN*B_WIN_P1 + N_P1_SUP*B_SUP_P1 + PREPROC_GEN_G = 2^107.770027 D_40`):** Runs `P1_G_WIN = 1404030288781438735719` windows of `P1_WIN = 2^40` independent `B = 1` outers (`16 x 16` blocks of `2^32` outers = `32,768` ChaCha20 pairs x `2` Kreyvium streams x `65,536` outers). Each outer consumes 148 fresh disjoint FSE-2016 Kreyvium bits (`16 g/bit` = `2,368 g/outer`, `16,128 g` warm-up per 65,536-outer stream), evaluates A16-KW16 folded 7-tier Fixed-FA `LazyDAG4` (`6,500 g` Core+T0 -> `14,031 g` full 32b) coupled to BitSlice-Unified `eq13_step_u` (`39 / 56 / 32 / 44 g`, ZERO per-outer cap -> `0.00e+00` per-outer truncation!) + `extract_f12_bitslice` + `close_f12_inner`, retaining up to `M_max = 36,864` pairwise-distinct 57-bit `(A38[31:0], A39[24:0])` cores (`g_c_A38`, `g_pay0..3`, `g_a39_hi8`, lossless `core112_t`, sorted once by `phase1_sort_cores_global_asc`).
   - **Per-Window Emission Probability (`F-CRYPTO-02`, Round-87 Non-Empty Window & Within-Batch Independence Citation):** Because every Phase-1 outer draws its own keyed PRF output (`B = 1` 148-bit FSE-2016 Kreyvium stream, zero block-of-outers; within-batch Phase-2 draws are 12-wise independent within each window and counter-distinct across windows under `H1-b0-uniform-cv1` `H-PRG`), under charged `H4 = 95.115978 b` each `2^40`-outer window emits a core with probability `p_win = 1 - (1 - 2^(-95.115978))^(2^40) = 2.561164e-17` and stops that window on admission (`I_w in {0,1}`, variance-to-mean `1 - p_win < 1`) while `phase1_collect_routeB_cores()` executes all `P1_G_WIN` windows retaining up to `36,864` distinct cores. Across `P1_G_WIN = 1404030288781438735719` disjoint windows (`H-PRG`/`H10`), `M = sum I_w ~ Binomial(P1_G_WIN, p_win)` has mean `lambda = P1_G_WIN * p_win = 35959.5177` (Le Cam coupling `d_TV <= lam^2/P1_G_WIN = 9.210e-13`, `P(Pois > 36,864) = 1.000e-06`).
2. **Phase 2 (`phase2_online_p2()`, `B_online = R40_G_MACRO*B_MACRO_P2 + N_P2_SUP*B_SUP_P2 = 2^108.123604 D_40`, `K_MACRO = 2^45`, `R40_G_MACRO = 204447659775650`):** Each `65,536`-draw sub-window (`4` batches of `16,384` draws, `12`-wise independent within-batch and counter-distinct across sub-windows under `H1-b0-uniform-cv1` `H-PRG`) evaluates 64-lane (`q = 6`, `q << 26`) `k = 27` `csa_k` compile-time constant-`w15` Fixed-FA `A3a` (`w37`/`w38` folded: **`1,906,157 g / 64 draws = 29783.70 g/draw`** worst-case across all `1,024` `w15_0`), sorts `16,384` 4 B tagged draws via Green-60 `SORT16` + `OE_BLK16` (`758,783` CEs, `CE_DRAW_27B = 186 g (27 XOR + 79 compare + 78 swap mux + 2 MSB AND/OR)`), merges `C = 9` literal-bank `4,096`-core chunks with `W_d = 3,072`-draw quantile windows (`oddeven_merge_4096_3072_asc`, `43,009` CEs/chunk, `CE_MRG_28B = 193 g (28 XOR + 82 compare + 81 swap mux + 2 MSB AND/OR)`, interior pad `>= 617.8` draws -> `12`-wise `H1` + core-Bernstein miss `<= 8.730e-06`), scans 32-pair OR-reduced `ADJ_A27 = 55 g (28 XOR + 27 AND)`, recovers draws (`20`-bit 3-slot `A3E_D20_3 = 1,114,070 g (16384*39 XOR/AND eq + 16384*8 AND/OR prio + 344022 OR index)`, 3-wise ovw `6.356e-07`) and literal-bank cores (`27`-bit 2-slot `A3E_C27_2 = 368,606 g (4096*53 XOR/AND eq + 4096*5 AND/OR prio + 49128 OR + 81910 AND/OR hi5)`, `A3E_SEL = 0`, 2-wise shd `4.653e-10`), filters 57 bits (`g_pay3`, `g_pay2[31]`, `g_a39_hi8`), and confirms full 64-bit `(cv1.w[0], cv1.w[1]) == (rc.A0, rc.B0)` + 64-step `k6` `2q-SG` Gray walk (`R_2q = 17.2774x`).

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

## 3. Phase 1 (`Appendix D`): `B = 1` Kreyvium + `LazyDAG4` + BitSlice `eq13`/`eq12` AST Matrix (`0.1783 D_40/tr`)

Every loop bills `>= iterations + 1` terminating exit tests; every `ROTL32`/`ROTR32` `|` in ChaCha20 is billed in `p1_int32_or`:

| Site ID (Per-Window `2^40` Outers) | Mult / Win | `dc` / `wb` | Primitive Ops & Direct Bool | Gates / Win |
|---|---:|---:|---|---:|
| `D0_p1_win_ctrl` | `1` | `67,112,000` / `536,890,720` | `int32_add:25,166,104, int32_equal:272, int32_ucompare:50,332,224, int64_add:2, int64_and:2, int64_equal:2, int64_ucompare:3` | `282,578,854,761` |
| `D0_p1_chacha20` | `8,388,608` | `17` / `21,952` | `int32_add:349, int32_and:6, int32_equal:4, int32_or:324, int32_select:12, int32_ucompare:15, int32_xor:320` | `1,205,711,405,056` |
| `D1a_krey_lazy0_eq0` | `1,099,511,627,776` | `4` / `16` | `Bool krey148:2368g + lazyT0:6500g + eq0:39g + idx/cap/stg:47g` | `9,910,997,812,772,864` |
| `D1_t1_b1` | `825,439,027,200` | `2` / `6` | `Bool T1:350g + lfsr4/hi28/cap/stg` | `327,314,088,919,040` |
| `D1_t2_b2` | `648,271,626,240` | `2` / `6` | `Bool T2:365g + lfsr4/hi28/cap/stg` | `266,137,111,625,728` |
| `D1_t3_b3` | `523,449,139,200` | `2` / `6` | `Bool T3:364g + lfsr4/hi28/cap/stg` | `215,416,769,085,440` |
| `D1_t4_b4` | `362,387,865,600` | `2` / `6` | `Bool T4:729g + lfsr4/hi28/stg` | `280,319,093,637,120` |
| `D1_t6_b6` | `181,193,932,800` | `2` / `6` | `Bool T6:1721g + lfsr4/hi26/cap` | `318,043,670,446,080` |
| `D1_t12_b12` | `11,072,962,560` | `2` / `6` | `Bool T12:4002g + lfsr4/hi22/cap` | `44,676,451,139,584` |
| `D1_eq13_nlo2` | `3,180,960,153,600` | `2` / `6` | `Bool eq13_pair:56g + lfsr4/hi30/cap` | `292,012,142,100,480` |
| `D1_eq13_nlo1` | `2,190,433,320,960` | `2` / `6` | `Bool eq13_var:44g + lfsr4/hi28/cap` | `167,641,163,497,472` |
| `D2_eq13_hi20` | `161,061,273,600` | `2` / `6` | `Bool eq13_hi20:44g + lfsr4/hi26/cap` | `12,283,606,466,560` |
| `D3a_f12_fwd_swar` | `4,000,000` | `46` / `1,024` | `int32_add:72, int32_and:1,366, int32_or:520, int32_select:416, int32_subtract:24, int32_ucompare:72, int32_xor:646, int64_and:200, int64_equal:64, int64_or:268, int64_select:200` | `897,736,000,000` |
| `D5a1_bw_eq11` | `1,500,000` | `66` / `1,024` | `int32_add:84, int32_and:1,657, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:42, int32_ucompare:74, int32_xor:798, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, mem_r256_ab5:1` | `434,475,000,000` |
| **P1 Win Total** | — | `dc=20,567,077,832,960` / `wb=66,288,117,468,512` | `Bool 11,575,119,348,501,248 + fr 117,677,514,537,123` | **`B_WIN_P1 = 11,955,339,925,487,308`** |

| Site ID (Per-Super-Window `2^40` Wins = `2^80` Outers) | Mult / Sup | `dc` / `wb` | Primitive Ops | Gates / Sup |
|---|---:|---:|---|---:|
| `D3b_f12_bs_sup` | `42,500,000,000,000,000` | `601,009` / `520,000` | `int32_add:485,776, int32_and:320,064, int32_equal:361,792, int32_or:350,000, int32_select:361,792, int32_ucompare:601,009, int32_xor:65,536, int64_add:1, int64_ucompare:1, mem_r256_ab5:32, mem_w256_ab5:32` + `Bool_eq12:739,383,040,000,000,000,000,000` | `10,765,712,017,500,000,000,000,000` |
| `D5a2_ext11_sup` | `20,000,000,000,000` | `4,194,368` / `8,389,632` | `int32_add:75,497,536, int32_and:171,970,240, int32_equal:58,720,768, int32_or:50,332,928, int32_select:25,167,168, int32_subtract:50,331,648, int32_ucompare:25,165,894, int32_xor:41,944,448, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:2, mem_r256_ab5:64, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `1,454,338,774,420,000,000,000,000` |
| `D5b_bw_eq10_sup` | `12,000,000,000,000` | `66` / `1,024` | `int32_add:80, int32_and:1,655, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:30, int32_ucompare:74, int32_xor:792, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:6, mem_r256_ab5:1` | `3,465,144,000,000,000,000` |
| `D6_ext10_sup` | `180,000,000,000` | `4,194,368` / `8,388,608` | `int32_add:75,498,304, int32_and:171,971,584, int32_equal:58,721,024, int32_or:50,332,928, int32_select:25,167,616, int32_subtract:50,333,440, int32_ucompare:25,166,154, int32_xor:41,945,856, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:4, mem_r256_ab5:128, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `13,089,426,085,260,000,000,000` |
| `D7_s3_swar_sup` | `100,000,000,000,000` | `355,631,116` / `14,081,327,104` | `int32_add:715,980,808, int32_and:1,289,912,388, int32_equal:219,496,704, int32_or:398,098,432, int32_select:455,606,528, int32_subtract:550,830,080, int32_ucompare:396,787,724, int32_xor:522,158,080, int64_add:41,943,041, int64_and:41,943,040, int64_or:43,778,048, int64_ucompare:4, mem_r256_ab4:32, mem_w256_ab4:32` | `43,494,716,908,600,000,000,000,000` |
| `D7b_cheq2_sup` | `10,000,000,000,000` | `64` / `1,024` | `int32_add:1,324, int32_and:2,451, int32_equal:292, int32_or:516, int32_select:1,543, int32_subtract:786, int32_ucompare:40, int32_xor:526, int64_add:1, int64_ucompare:3, mem_r256_ab4:1` | `6,240,970,000,000,000,000` |
| `D8_r5_admit_sup` | `4,000,000,000,000` | `830,844,064` / `1,661,542,400` | `int32_add:2,211,231,072, int32_and:4,636,576,384, int32_equal:656,891,735, int32_or:1,246,201,964, int32_select:1,039,610,067, int32_subtract:1,313,266,244, int32_ucompare:830,858,120, int32_xor:964,991,128, int64_add:1, int64_and:2, int64_ucompare:2, mem_r256_ab11:1,153, mem_r256_ab13:13,829, mem_r32_ab5:207,692,544, mem_r64_ab5:32, mem_r8_ab5:207,692,544, mem_w256_ab11:1, mem_w256_ab13:5, mem_w32_ab5:32, mem_w64_ab5:32, mem_w8_ab5:415,385,089` | `8,882,593,700,220,000,000,000,000` |
| **P1 Sup Total (`2^40` win)** | `N_P1_SUP=1,276,958,109` | `dc=64,514,014,134,240,000,000,000` / `wb=1,437,048,205,117,440,000,000,000` | `Bool 739,383,040,000,000,000,000,000 + fr 7,866,851,298,730,680,000,000,000` | **`B_SUP_P1 = 72,477,311,831,669,940,000,000,000`** |

- **One-Time Global Sort (`phase1_sort_cores_global_asc`, count = 1, `R40_SORT_PAD = 65,536`, `3,997,695` `ce_core_asc` [`2,207,746` active]):** `int32_add:8,830,984, int32_and:163,668,140, int32_equal:240,316,635, int32_or:17,809,424, int32_select:425,767,334, int32_subtract:2,207,746, int32_ucompare:9,396,364, mem_r256_ab11:8,867,849, mem_r256_ab13:44,339,245, mem_w256_ab11:4,452,356, mem_w256_ab13:22,261,780` + one-time dispatcher/sort direct gates (`379,474,955,252` g, Section 4.4.1 #12) => **`B_SORT_ONCE = 440,754,516,996,041` g**.

Phase-1 Universal Call-Frame Mux (`Table 3.2C`, `3*(K_f - 1)*W_a + 3*K_f*W_r + 3*K_f`):

| Callee (`LOCAL_NOINLINE`) | `K_f` | `W_a` | `W_r` | Calls | g/Call | Total | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `krey32_init_val` | `4` | `256` | `576` | `16,777,216` | `9,228` | `154,820,149,248` | phase1_run_window (2) + reconstruct_core_from_pay (2) |
| `chacha20_ctr_block` | `2` | `128` | `512` | `8,388,608` | `3,462` | `29,041,360,896` | phase1_run_window + reconstruct_core_from_pay |
| `lazy_eval_full32_to_ctx` | `2` | `192` | `0` | `181,193,932,800` | `582` | `105,454,868,889,600` | phase1_run_window (have_t6) + reconstruct_core_from_pay |
| `eq13_hi20_dfs` | `2` | `160` | `32` | `11,072,962,560` | `678` | `7,507,468,615,680` | phase1_run_window + reconstruct_core_from_pay |
| `eq13_hi20_suffix` | `1` | `224` | `32` | `40,265,318,400` | `99` | `3,986,266,521,600` | eq13_hi20_dfs (2 sites) |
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
| `eq12_run_chunk` (sup) | `5` | `128` | `32` | `3,841,320,000,000,000,000,000`/sup | `2,031` | `7,801,720,920,000,000,000,000,000`/sup | extract_f12_bitslice (5 stages) |
| `bw_ext_fwd1` (sup) | `2` | `96` | `64` | `645,760,000,000,000`/sup | `678` | `437,825,280,000,000,000`/sup | extract_lsbeq_fiber (eq11, eq10) |
| `bw_ext_rev1` (sup) | `1` | `96` | `64` | `645,760,000,000,000`/sup | `195` | `125,923,200,000,000,000`/sup | extract_lsbeq_fiber (eq11, eq10) |
| `extract_lsbeq_fiber` (sup) | `2` | `576` | `32` | `20,180,000,000,000`/sup | `1,926` | `38,866,680,000,000,000`/sup | close_f12_inner (eq11, eq10) |
| `bitwave_lsb_exists_full` (sup) | `2` | `416` | `32` | `12,000,000,000,000`/sup | `1,446` | `17,352,000,000,000,000`/sup | close_f12_inner (eq10) |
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
| `cold_S0` (sup) | `25` | `32` | `32` | `503,040,000,000,000`/sup | `4,779` | `2,404,028,160,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_S1` (sup) | `35` | `32` | `32` | `734,080,000,000,000`/sup | `6,729` | `4,939,624,320,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_MAJ` (sup) | `23` | `96` | `32` | `479,040,000,000,000`/sup | `8,613` | `4,125,971,520,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_CH` (sup) | `29` | `96` | `32` | `687,040,000,000,000`/sup | `10,935` | `7,512,782,400,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `cold_ds0` (sup) | `10` | `64` | `32` | `320,000,000,000,000`/sup | `2,718` | `869,760,000,000,000,000`/sup | close_f12_inner + verify_phase1_core |
| `sel8_u32` (sup) | `15` | `288` | `32` | `589,857,520,000,000,000`/sup | `13,581` | `8,010,854,979,120,000,000,000`/sup | close_f12_inner + dedup |

---

## 4. Phase 2 (`Appendix A`): `q = 6` 64-Lane `k = 27` `A3a`, Pruned `4096+3072` Merge & Literal-Bank `A3E_SEL = 0` AST Matrix (`K_MACRO = 2^45`, `mem = 20`)

Strictly excluding `compress40_reg` from all `p2_*` / `p2_sup_*` categories and direct components (`compress40_reg` is charged strictly once in `target_compressions` at `N_40 = 69,058 g` per Class 78):

| Site ID (Per-Macro `K_MACRO = 2^45` Sub-Windows) | Mult / Macro | `dc` / `wb` | Primitive Ops & Direct Bool | Gates / Macro |
|---|---:|---:|---|---:|
| `A1_macro_ctrl` | `1` | `70,368,744,177,674` / `2,251,799,813,685,504` | `int64_add:35,184,372,088,834, int64_and:2, int64_equal:3, int64_ucompare:35,184,372,088,836` | `26,916,044,647,959,427` |
| `A2_s15_hoist_sw` | `35,184,372,088,832` | `96` / `18,000` | `int32_add:320, int32_and:90, int32_equal:48, int32_or:210, int32_select:64, int32_subtract:16, int32_ucompare:120, int32_xor:240, int64_and:3` | `5,195,746,595,101,999,104` |
| `A3a_draw_q6_k27` | `36,028,797,018,963,968` | `0` / `0` | `Bool Fixed-FA 64-lane q=6 k=27 csa_k: 1,906,157/64 dr` | `68,676,543,639,277,300,350,976` |
| `A3a_loop_ctrl` | `36,028,797,018,963,968` | `85` / `256` |  | `36,857,459,350,400,139,264` |
| `A3b_oddeven_ce` | `161,266,021,356,789,563,392` | `0` / `0` | `Bool CE_DRAW27:186g + CE_MRG28:193g` | `30,376,817,626,473,339,813,888` |
| `A3c_oddeven_ctrl` | `35,184,372,088,832` | `595,000` / `8,925,000` | `int32_subtract:900` + `Bool OE15:595,000*127g` | `3,668,449,297,721,144,115,200` |
| `A3d_adj_scan` | `35,184,372,088,832` | `9,216` / `0` | `int64_ucompare:72` + `Bool ADJ_A27:55g + 16-way OR` | `509,659,421,980,590,342,144` |
| `A3e_a27_g1_chk` | `634,000,000,000,000` | `2,669` / `39,883` | `int32_add:12, int32_and:18, int32_equal:18, int32_or:12, int32_subtract:6, int32_ucompare:24, int64_add:1, int64_ucompare:7` + `Bool A3E_D20_3+C27_2:1,482,676g + OE15:2,597*127g + hit32*55g` | `1,237,480,508,000,000,000,000` |
| `A3e_a32_rd_pay3` | `19,820,000,000,000` | `3` / `96` | `int32_add:2, int32_and:7, int32_equal:1, int32_or:1, int32_select:7, int32_ucompare:1, int64_add:1, int64_ucompare:1, mem_r256_ab13:1` | `124,726,784,320,000,000,000` |
| `A3e_a48_rd_hi8` | `320,000,000` | `3` / `96` | `int32_add:1, int32_and:12, int32_equal:5, int32_select:17, int32_ucompare:1, mem_r256_ab11:1, mem_r256_ab13:1` | `2,517,021,120,000,000` |
| `A4_macro_recon_b` | `1,200,000` | `69,633` / `2,118,496` | `int32_add:310,970, int32_and:1,857,504, int32_equal:1,500, int32_or:797,792, int32_select:828, int32_subtract:400, int32_ucompare:65,908, int32_xor:13,147,008, int64_and:2, int64_or:1, mem_r256_ab13:4` | `712,517,432,400,000` |
| **P2 Macro Total (excl. TC)** | — | `dc=26,017,061,925,621,958,538` / `wb=349,167,190,720,008,237,312` | `Bool 103,370,351,738,582,338,396,160 + out 7,488,000,000 + fr 32,023,310,410,752,196,224 + TC 1,902,000,153,600,000*69,058` | **`B_MACRO_P2 = 104,799,132,266,326,626,116,227`** |

| Site ID (Per-Super-Macro `2^34` Macros, Whole-SW `B_det_sw` Reserved) | Mult / Sup | `dc` / `wb` | Primitive Ops (excl. `compress40_reg`) | Gates / Sup |
|---|---:|---:|---|---:|
| `A4s_eq12_p2_sup` | `100,000,000,000,000,000` | `601,009` / `520,000` | `int32_add:485,776, int32_and:320,064, int32_equal:361,792, int32_or:350,000, int32_select:361,792, int32_ucompare:601,009, int32_xor:65,536, int64_add:1, int64_ucompare:1, mem_r256_ab5:32, mem_w256_ab5:32` | `23,591,362,300,000,000,000,000,000` |
| `A4s_f12_p2_sup` | `5,000,000,000,000,000,000` | `66` / `1,024` | `int32_add:84, int32_and:1,657, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:42, int32_ucompare:74, int32_xor:798, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:2, mem_r256_ab5:1` | `1,452,350,000,000,000,000,000,000` |
| `A4s_ext11_p2_sup` | `5,000,000,000,000,000,000` | `4,194,368` / `8,389,632` | `int32_add:75,497,536, int32_and:171,970,240, int32_equal:58,720,768, int32_or:50,332,928, int32_select:25,167,168, int32_subtract:50,331,648, int32_ucompare:25,165,894, int32_xor:41,944,448, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:2, mem_r256_ab5:64, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `363,584,693,605,000,000,000,000,000,000` |
| `A4s_bw10_p2_sup` | `15,000,000,000,000,000,000` | `66` / `1,024` | `int32_add:80, int32_and:1,655, int32_equal:34, int32_or:640, int32_select:423, int32_subtract:30, int32_ucompare:74, int32_xor:792, int64_add:1, int64_and:256, int64_equal:32, int64_or:352, int64_select:256, int64_ucompare:6, mem_r256_ab5:1` | `4,331,430,000,000,000,000,000,000` |
| `A4s_eq10_p2_sup` | `5,000,000,000,000,000,000` | `4,194,368` / `8,388,608` | `int32_add:75,498,304, int32_and:171,971,584, int32_equal:58,721,024, int32_or:50,332,928, int32_select:25,167,616, int32_subtract:50,333,440, int32_ucompare:25,166,154, int32_xor:41,945,856, int64_add:1, int64_and:800, int64_equal:4,194,369, int64_or:896, int64_select:512, int64_ucompare:4, mem_r256_ab5:128, mem_r64_ab5:4,194,368, mem_r8_ab5:4,194,304, mem_w256_ab5:64, mem_w64_ab5:64, mem_w8_ab5:8,388,608` | `363,595,169,035,000,000,000,000,000,000` |
| `A4s_s3_p2_sup` | `10,000,000,000,000,000,000` | `355,631,116` / `14,081,327,104` | `int32_add:715,980,808, int32_and:1,289,912,388, int32_equal:219,496,704, int32_or:398,098,432, int32_select:455,606,528, int32_subtract:550,830,080, int32_ucompare:396,787,724, int32_xor:522,158,080, int64_add:41,943,041, int64_and:41,943,040, int64_or:43,778,048, int64_ucompare:4, mem_r256_ab4:32, mem_w256_ab4:32` | `4,349,471,690,860,000,000,000,000,000,000` |
| `A4s_cheq2_p2_sup` | `10,000,000,000,000,000,000` | `64` / `1,024` | `int32_add:1,324, int32_and:2,451, int32_equal:292, int32_or:516, int32_select:1,543, int32_subtract:786, int32_ucompare:40, int32_xor:526, int64_add:1, int64_ucompare:3, mem_r256_ab4:1` | `6,240,970,000,000,000,000,000,000` |
| `A4s_r5_p2_sup` | `3,000,000,000,000,000,000` | `830,770,336` / `1,661,542,400` | `int32_add:2,211,231,072, int32_and:4,636,576,384, int32_equal:656,891,735, int32_or:1,246,201,964, int32_select:1,039,610,067, int32_subtract:1,313,266,244, int32_ucompare:830,858,120, int32_xor:964,991,128, int64_add:1, int64_and:2, int64_ucompare:2, mem_r256_ab11:1,153, mem_r256_ab13:13,829, mem_r32_ab5:207,692,544, mem_r64_ab5:32, mem_r8_ab5:207,692,544, mem_w256_ab11:1, mem_w256_ab13:5, mem_w32_ab5:32, mem_w64_ab5:32, mem_w8_ab5:415,385,089` | `6,661,944,611,613,000,000,000,000,000,000` |
| **P2 Sup Total (`2^34` mac)** | `N_P2_SUP=11,901` | `dc=6,090,627,908,900,000,000,000,000,000` / `wb=145,881,872,160,000,000,000,000,000,000` | `fr 5,763,163,289,400,000,000,000,000,000` | **`B_SUP_P2 = 11,744,394,944,514,700,000,000,000,000,000`** |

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
| `a27_find_cores_ch0` | `1` | `32` | `192` | `634,000,000,000,000` | `579` | `367,086,000,000,000,000` | run_chunk_ch0 (conservative upper bound) |
| `a27_verify_pair` | `9` | `928` | `32` | `634,000,000,000,000` | `23,163` | `14,685,342,000,000,000,000` | run_chunk_ch0..8 |
| `a27_check_draw_vs_2cores` | `1` | `768` | `32` | `1,902,000,000,000,000` | `99` | `188,298,000,000,000,000` | a27_verify_pair (3 draw slots) |
| `sel8_u32` | `15` | `288` | `32` | `19,820,644,800,000` | `13,581` | `269,184,177,028,800,000` | rd_c_pay3/pay2/hi8/core_pay |
| `rd_core_pay` | `4` | `32` | `128` | `1,200,000` | `1,836` | `2,203,200,000` | reconstruct_and_confirm_core |
| `reconstruct_and_confirm_core` | `1` | `800` | `32` | `1,200,000` | `99` | `118,800,000` | a27_check_draw_vs_2cores |
| `reconstruct_core_from_pay` | `1` | `192` | `32` | `1,200,000` | `99` | `118,800,000` | reconstruct_and_confirm_core |
| `chacha20_ctr_block` | `2` | `128` | `512` | `1,200,000` | `3,462` | `4,154,400,000` | reconstruct_core_from_pay |
| `krey32_init_val` | `4` | `256` | `576` | `1,200,000` | `9,228` | `11,073,600,000` | reconstruct_core_from_pay |
| `lazy_eval_full32_to_ctx` | `2` | `192` | `0` | `1,200,000` | `582` | `698,400,000` | reconstruct_core_from_pay |
| `sha256_k40_at` | `7` | `32` | `32` | `527,765,599,332,480` | `1,269` | `669,734,545,552,917,120` | run_subwindow_p2 + reconstruct_and_confirm_core |
| `sha256_round_val` | `9` | `320` | `256` | `527,765,612,532,480` | `14,619` | `7,715,405,489,612,325,120` | run_subwindow_p2 + reconstruct_and_confirm_core |
| `cold_S0` | `25` | `32` | `32` | `168,000,000` | `4,779` | `802,872,000,000` | reconstruct_and_confirm_core |
| `cold_S1` | `35` | `32` | `32` | `168,000,000` | `6,729` | `1,130,472,000,000` | reconstruct_and_confirm_core |
| `cold_MAJ` | `23` | `96` | `32` | `168,000,000` | `8,613` | `1,446,984,000,000` | reconstruct_and_confirm_core |
| `cold_CH` | `29` | `96` | `32` | `168,000,000` | `10,935` | `1,837,080,000,000` | reconstruct_and_confirm_core |
| `cold_ds0` | `10` | `64` | `32` | `2,400,000` | `2,718` | `6,523,200,000` | reconstruct_and_confirm_core |
| `eq12_run_chunk` (sup) | `5` | `128` | `32` | `9,038,400,000,000,000,000,000`/sup | `2,031` | `18,356,990,400,000,000,000,000,000`/sup | extract_f12_bitslice (mode=1) |
| `close_f12_inner` (sup) | `1` | `96` | `32` | `5,000,000,000,000,000,000`/sup | `99` | `495,000,000,000,000,000,000`/sup | on_f13_root (mode=1) |
| `bitwave_lsb_exists_full` (sup) | `2` | `416` | `32` | `20,000,000,000,000,000,000`/sup | `1,446` | `28,920,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `bw_ext_fwd1` (sup) | `2` | `96` | `64` | `320,000,000,000,000,000,000`/sup | `678` | `216,960,000,000,000,000,000,000`/sup | extract_lsbeq_fiber (mode=1) |
| `bw_ext_rev1` (sup) | `1` | `96` | `64` | `320,000,000,000,000,000,000`/sup | `195` | `62,400,000,000,000,000,000,000`/sup | extract_lsbeq_fiber (mode=1) |
| `extract_lsbeq_fiber` (sup) | `2` | `576` | `32` | `10,000,000,000,000,000,000`/sup | `1,926` | `19,260,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `s3_step_fwd` (sup) | `1` | `64` | `32` | `28,835,840,000,000,000,000,000,000`/sup | `99` | `2,854,748,160,000,000,000,000,000,000`/sup | scan_ch_s0_all (mode=1) |
| `s3_step_bwd` (sup) | `1` | `64` | `32` | `28,835,840,000,000,000,000,000,000`/sup | `99` | `2,854,748,160,000,000,000,000,000,000`/sup | scan_ch_s0_all (mode=1) |
| `scan_ch_s0_all` (sup) | `3` | `320` | `32` | `10,000,000,000,000,000,000`/sup | `2,217` | `22,170,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `f6_step_fwd` (sup) | `2` | `64` | `32` | `416,000,000,000,000,000,000`/sup | `390` | `162,240,000,000,000,000,000,000`/sup | cheq2/solve (mode=1) |
| `cheq2_exists` (sup) | `1` | `192` | `32` | `10,000,000,000,000,000,000`/sup | `99` | `990,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `solve_cheq2_f6` (sup) | `1` | `224` | `96` | `3,000,000,000,000,000,000`/sup | `291` | `873,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `verify_phase1_core` (sup) | `1` | `0` | `96` | `3,000,000,000,000,000,000`/sup | `291` | `873,000,000,000,000,000,000`/sup | close_f12_inner (mode=1) |
| `sha256_k40_at` (sup) | `7` | `32` | `32` | `60,000,000,000,000,000,000`/sup | `1,269` | `76,140,000,000,000,000,000,000`/sup | verify_phase1_core (mode=1) |
| `sha256_round_val` (sup) | `9` | `320` | `256` | `90,000,000,000,000,000,000`/sup | `14,619` | `1,315,710,000,000,000,000,000,000`/sup | verify_phase1_core (mode=1) |
| `cold_S0` (sup) | `25` | `32` | `32` | `784,000,000,000,000,000,000`/sup | `4,779` | `3,746,736,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_S1` (sup) | `35` | `32` | `32` | `1,450,000,000,000,000,000,000`/sup | `6,729` | `9,757,050,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_MAJ` (sup) | `23` | `96` | `32` | `754,000,000,000,000,000,000`/sup | `8,613` | `6,494,202,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_CH` (sup) | `29` | `96` | `32` | `780,000,000,000,000,000,000`/sup | `10,935` | `8,529,300,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `cold_ds0` (sup) | `10` | `64` | `32` | `45,000,000,000,000,000,000`/sup | `2,718` | `122,310,000,000,000,000,000,000`/sup | close_f12_inner + verify (mode=1) |
| `sel8_u32` (sup) | `15` | `288` | `32` | `350,000,000,000,000,000,000`/sup | `13,581` | `4,753,350,000,000,000,000,000,000`/sup | recon sel8 |

Every ledger category count is derived verbatim as an exact sum of site `mult * per-site ops` from Tables 3.1/3.2/4.1/4.2 directly on its cited `[LEDGER-CITE:...]` anchor line in Section 7.

### 4.3 Complete `.bss` Byte-for-Byte Audit (`0 B` Unitemized, All Variable-Indexed `g_*` Covered) & Addressed-Memory Proofs
Every `LOCAL_NOINLINE` callee passes value parameters only (`0` pointer-parameter stores, `0` runtime-indexed local arrays). Packed 8-lane `blk8_u32_t` banks charge explicit lane-select & mask-merge caps outside the 256-bit word-RAM primitive: **`sel8_u32` = `3` `int32_and` (`3 * 32 = 96 g`) + `7` `int32_select` (`7 * 96 = 672 g`) = `768 g/read`**, and **`upd8_u32` = `8` `int32_equal` (`8 * 63 = 504 g`) + `8` `int32_select` (`8 * 96 = 768 g`) = `1,272 g/write`** (`RD_C32`, `WR_CORE`, `RD_R11_10`, `WR_R11_10`, `RD_S3`, `WR_S3`). All five `ab=5` scratch banks (`g_ext_reach`, `g_ext_valid`, `g_ext_stk_su`, `g_f6_vnext`, `g_f6_stk_su`) use native-width addressed-memory primitives (`ab=5, w=64/32/8`, one element per aligned word/slot, zero sub-word packing). Every `.bss` byte (`912,624 B`) is itemized below and verified in-sandbox by `verify_ch35_mem_and_stack.py`:

| Static `.bss` Bank / Symbol | Declaration & Alignment | Bytes | Access Mode | `ab` / `w` |
|---|---|---:|---|---|
| `g_c_A38`, `g_pay0`, `g_pay1`, `g_pay2`, `g_pay3` | `blk8_u32_t[4608]` x5 (32B) | `737,280` | Unified RMW `ab=13,w=256` (`8` elements per aligned 256-bit word, `sel8=768g`/`upd8=1,272g`); literal-bank `A3E_SEL=0` in P2 | `ab=13, w=256` |
| `g_a39_hi8` | `blk8_u32_t[1152]` (32B) | `36,864` | Unified RMW `ab=11,w=256` (`32` 8-bit lanes per aligned 256-bit word, `sel8=768g`/`upd8=1,272g` + 4-way mask-merge, 57b filter + 64b confirm) | `ab=11, w=256` |
| `g_draw_orig_lo`, `g_draw_orig_hi`, `g_draw_k`, `g_mrg_k` | `u32[8192+2048+16384+7168]` (32B) | `135,168` | Fixed-wire 4 B/rec `A27` sort (`p2_bool_a3a_q6_k27` & `p2_bool_ce_w_4b` write-enable / swap mux `0 g` decode), pruned `4096+3072` merge & 20b 3-slot draw recovery | fixed wire |
| `g_s3_union`, `g_r11_r10_union` | `blk8_u32_t[16]` + `[32]` (32B) | `1,536` | RMW `ab=4,w=256` (`s3:[0..95]`) & `ab=5,w=256` (`r11/r10/r12`, `8` elements per aligned 256-bit word, `sel8=768g`/`upd8=1,272g`) | `ab=4/5, w=256` |
| `g_ext_reach`, `g_ext_valid`, `g_ext_stk_su` | `u64[32]` x2 + `u8[32]` (32B aligned) | `544` | Direct native `ab=5,w=64` & `ab=5,w=8` (`one element per aligned word` / 8-bit slot, zero sub-word packing) | `ab=5, w=64/8` |
| `g_f6_vnext`, `g_f6_stk_su` | `u32[32]` + `u8[32]` (32B aligned) | `160` | Direct native `ab=5,w=32` & `ab=5,w=8` (`one element per aligned word` / 8-bit slot, zero sub-word packing) | `ab=5, w=32/8` |
| `g_r40_out_m0`, `g_r40_out_m1` | `u8[128]` x2 | `256` | Fixed-destination output buffers (`32` aligned 32-bit big-endian words = `4` elements per aligned 32-bit word via `store_out_m0_u32`/`store_out_m1_u32`; write-enable `3,072 + 3,072 + 96 = 6,240 g/call` billed in `p2_out_w_stores_direct` #14) | fixed dest |
| `g_coin0..g_coin7` + structs (`g_surv_f12`, `g_eq13_ctx`, `g_eq12_w`, `g_recon_tmp`) + scalars + align pad | `32 + 552 + 108 + 124` | `816` | Direct scalar globals + ELF 32B alignment padding (`124 B`) | scalar/pad |
| **Exact `.bss` Total (`0 B` unitemized)** | **Matches `size -A .bss` & `nm -S`** | **`912,624`** | `911,808 + 32 + 552 + 108 + 124 = 912,624 B` | **exact** |

[LEDGER-CITE:MEM_P1_mem_r256_ab11] p1_sup_mem_r256_ab11 (w=256, ab=11, g_a39_hi8[1152] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 4,612,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab13] p1_sup_mem_r256_ab13 (w=256, ab=13, g_c_A38/g_pay0/g_pay1/g_pay2/g_pay3[4608] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 55,316,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab4] p1_sup_mem_r256_ab4 (w=256, ab=4, g_s3_union[16] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 3,210,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r256_ab5] p1_sup_mem_r256_ab5 (w=256, ab=5, g_r11_r10_union[32] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 1,361,315,040,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_sup_mem_r32_ab5 (w=32, ab=5, g_f6_vnext[32], one element per aligned 32-bit word): 830,770,176,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r64_ab5] p1_sup_mem_r64_ab5 (w=64, ab=5, g_ext_reach/g_ext_valid[32], one element per aligned 64-bit word): 84,642,474,240,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_r8_ab5] p1_sup_mem_r8_ab5 (w=8, ab=5, g_ext_stk_su/g_f6_stk_su[32], one element per aligned 8-bit slot): 915,411,230,720,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab11] p1_sup_mem_w256_ab11 (w=256, ab=11, g_a39_hi8[1152] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 4,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab13] p1_sup_mem_w256_ab13 (w=256, ab=13, g_c_A38/g_pay0/g_pay1/g_pay2/g_pay3[4608] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 20,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab4] p1_sup_mem_w256_ab4 (w=256, ab=4, g_s3_union[16] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 3,200,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w256_ab5] p1_sup_mem_w256_ab5 (w=256, ab=5, g_r11_r10_union[32] — 256-bit (32-byte) aligned word-RAM bank (_Static_assert(sizeof==32u), __attribute__((aligned(32)))); packed 8-lane banks (blk8_u32_t) bill BOTH read+write RMW and full sel8 (768 g/read) / upd8 (1,272 g/write) lane-merge caps): 1,361,291,520,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_sup_mem_w32_ab5 (w=32, ab=5, g_f6_vnext[32], one element per aligned 32-bit word): 128,000,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w64_ab5] p1_sup_mem_w64_ab5 (w=64, ab=5, g_ext_reach/g_ext_valid[32], one element per aligned 64-bit word): 1,419,520,000,000,000/sup.
[LEDGER-CITE:MEM_P1_mem_w8_ab5] p1_sup_mem_w8_ab5 (w=8, ab=5, g_ext_stk_su/g_f6_stk_su[32], one element per aligned 8-bit slot): 1,830,822,465,440,000,000,000/sup.
[LEDGER-CITE:MEM_P2_FIXED_WIRE] Fixed-Wiring 4 B/rec Key-Only A27|is_core Pruned 4096+3072 Merge + Literal-Bank A3E_SEL=0 (g_draw_orig_lo/g_draw_orig_hi/g_draw_k/g_mrg_k fixed wiring; run_chunk_ch0..8 & a27_find_cores_ch0..8 use compile-time literal bank offsets [0g bank-select]; g_pay3/g_pay2 [ab=13] & g_a39_hi8 [ab=11] implement the 57-bit filter followed by full 64-bit cv1.w[0..1]==(A0,B0) confirmation inside reconstruct_and_confirm_core; one-time global sort bills all RMWs in p1_sort_mem_*; conditional recovery output stores to g_r40_out_m0/g_r40_out_m1/g_r40_found are billed separately in p2_out_w_stores_direct).

### 4.4 Direct 2-Input Boolean Circuit Specifications & Complete Netlists (14 Direct Components)
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3: 2-input AND/XOR/OR = 1 g; NOT, constants, fixed wiring, fanout = 0 g): MUX2 = 3 g (2 AND + 1 OR); wb = 3*w g (2:1 MUX per bit); dc = 3 g/site (2:1 MUX); universal call-frame mux = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f g/call; HA = 2 g (1 XOR + 1 AND), FA = 5 g (2 XOR + 2 AND + 1 OR), POP5 = 12 g (2 full-adders + 1 half-adder), ADD_W/SUB_W(w) = 5w-6 g (ripple adder), ADD_CONST_W(w, z) = 2*(w-2-z)+1 g (half-adder chain), bool_lfsr4 = 4 g/tick (1 XOR + 3 mux). All 14 direct components are exhibited gate-by-gate verbatim in Section 4.4.1 and verified by compiled C99 KAT in Section 6 (Class-77 callee-disjoint; Class-78 compress40_reg charged strictly once in target_compressions; Class-85/87 preprocessing generator exhibited and charged; Class-94 recovery output stores itemized separately in p2_out_w_stores_direct).
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed variable declarations (100% unsigned u32/u64/u16/u8; every C99 6.3.1.1 integer promotion of u8/u16 operands is conservatively priced at int32_*, including signed compare cap 127 g where applicable).
[LEDGER-CITE:PROMOTED_32BIT_EXACT] Zero int8_*/int16_* integer categories: every non-Boolean u8/u16 op is conservatively promoted to int32_*.
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 direct ctrl/wb/frame sum: P1_G_WIN=1404030288781438735719 * (3*20,567,077,832,960+3*66,288,117,468,512+117,677,514,537,123=378,243,100,441,539) + N_P1_SUP=1276958109 * (3*64,514,014,134,240,000,000,000+3*1,437,048,205,117,440,000,000,000+7,866,851,298,730,680,000,000,000=12,371,537,956,485,720,000,000,000) (plus 4 Phase-1 Boolean components = 11,575,119,348,501,248 g/win + 739,383,040,000,000,000,000,000 g/sup).
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 direct ctrl/wb/frame sum (excluding compress40_reg charged once as target_compressions and excluding 65 conditional recovery output stores in p2_out_w_stores_direct): R40_G_MACRO=204447659775650 * (3*26,017,061,925,621,958,538+3*349,167,190,720,008,237,312+32,023,310,410,752,196,224=1,157,576,068,347,642,783,774) + N_P2_SUP=11901 * (3*6,090,627,908,900,000,000,000,000,000+3*145,881,872,160,000,000,000,000,000,000+5,763,163,289,400,000,000,000,000,000=461,680,663,496,100,000,000,000,000,000) (plus 5 Phase-2 Boolean components = 103,370,351,738,582,338,396,160 g/macro + p2_out_w_stores_direct = 7,488,000,000 g (2,080 2:1 muxes = 4,160 AND + 2,080 OR per call x CAP_G1_MACRO)/macro).

#### 4.4.1 Complete Gate-by-Gate 2-Input Boolean Netlists & Exact Lowerings (All 14 Direct Components, Strictly Class-77, Class-78 & Class-94 Disjoint)
Basis: `collision-gates-v3` 2-input `AND/XOR/OR = 1 g`; `NOT (~)`, constants, fixed wire rotations/shifts, and fanout = `0 g`. Shared primitives: `HA(a,b)->(a^b,a&b) = 2 g (1 XOR + 1 AND)`; `+1 HA(a,b)->(~(a^b),a|b) = 2 g (1 XOR + 1 OR)`; `FA(a,b,c)->(p=a^b, s=p^c, co=((a^c)&p)^a) = 5 g (3 XOR + 1 AND + 1 XOR)`; `POP5 = 12 g (2 full-adders + 1 half-adder)`; `ADD_W/SUB_W(w) = 5w-6 g (ripple adder)`; `ADD_CONST_W(w, z=ctz(K)) = 2*(w-2-z)+1 g (half-adder chain)`; `bool_lfsr4 = 4 g/tick (1 XOR + 3 mux)`. **Strict Disjoint-Partition Rules:** (Class 77) No callee's call-frame event is billed in more than one direct component; (Class 78) `compress40_reg` is charged strictly once inside `target_compressions` (`N_40 = 69,058 g` full compression cost) and excluded from `p2_int*` and `p2_ctrl_wb_frame_direct`; (Class 94) the 65 conditional recovery output buffer stores (`g_r40_out_m0`, `g_r40_out_m1`, `g_r40_found`) are itemized separately in `p2_out_w_stores_direct` (#14) and strictly excluded from `p2_ctrl_wb_frame_direct` (#11).

[LEDGER-CITE:NETLIST_KREYVIUM] **1. `p1_bool_kreyvium` (`P1_G_WIN = 1404030288781438735719` x `2,603,914,117,513,216` g/win, `B = 1` per-outer independent 148-bit FSE-2016 Kreyvium):**
| Kreyvium Subcircuit (FSE 2016 Alg.1, compiled C99 KAT `krey148_2368_init16128=200 bij148=ok`) | Exact 2-Input Gate Formula | Gates | Executions / Win |
|---|---|---:|---:|
| `krey32_init_val` 1,152 warm-up bits (`z` unused: `3` `AND` + `11` `XOR` = `14 g/bit`) | `36 * 32 * 14` | `16,128` | `16,777,216` |
| `krey32_step` #1 (`z0`, 32 fresh bits: `3` `AND` + `13` `XOR` = `16 g/bit`) | `32 * 16` | `512` | `1,099,511,627,776` |
| `krey32_step` #2 (`z1`, 32 fresh bits) | `32 * 16` | `512` | `1,099,511,627,776` |
| `krey32_step` #3 (`z2`, 32 fresh bits) | `32 * 16` | `512` | `1,099,511,627,776` |
| `krey32_step` #4 (`z3`, 32 fresh bits) | `32 * 16` | `512` | `1,099,511,627,776` |
| `krey32_step20` #5 (`z4`, 20 fresh bits -> `148` disjoint bits/outer total) | `20 * 16` | `320` | `1,099,511,627,776` |
| `unpack_outer_148b` 1-to-1 fixed-wire bijection onto all `148` free `S_17` bits | wire permutation + consts (`0 g`) | `0` | `{P1_WIN:,}` |
| **Total `p1_bool_kreyvium`** | `16,777,216*16128 + 1,099,511,627,776*(512+512+512+512+320)` | `2,368.25/tr` | `2,603,914,117,513,216` |
- **Exact `p1_bool_kreyvium` total:** `16,777,216*16128 + 1,099,511,627,776*2368 = 2,603,914,117,513,216 g/win`.

[LEDGER-CITE:NETLIST_LAZYDAG4] **2. `p1_bool_lazydag4` (`P1_G_WIN = 1404030288781438735719` x `8,483,213,378,846,720` g/win, A16-KW16 folded 7-tier Fixed-FA `LazyDAG4`):**
| Fixed-FA `LazyDAG4` Tier (5,000-outer compiled C99 DAG KAT `lazydag4_14031=5k`) | Incremental Masks `(wE, wA, wV)` | Tier Gates | Cum. Gates | Executions / Win | Tier Total / Win |
|---|---|---:|---:|---:|---:|
| `Core` (`A15..AL10, AR10, T1_16_aL/R, T1_15..T1_14`, A16-KW16 folded) | `S_17..S_14` | `2,451` | `2,451` | `1,099,511,627,776` | `2,694,902,999,678,976` |
| `T0` (`b=0` survival slice, zero `ks15` adder) | `(26, 23, 1)` | `4,049` | `6,500` | `1,099,511,627,776` | `4,451,922,580,865,024` |
| `T1` (`b=1` slice, guarded by `CAP_B1`) | `(27, 24, 2)` | `350` | `6,850` | `825,439,027,200` | `288,903,659,520,000` |
| `T2` (`b=2` slice, guarded by `CAP_B2`) | `(28, 25, 3)` | `365` | `7,215` | `648,271,626,240` | `236,619,143,577,600` |
| `T3` (`b=3` slice, guarded by `CAP_B3`) | `(29, 26, 4)` | `364` | `7,579` | `523,449,139,200` | `190,535,486,668,800` |
| `T4` (`b=4..5` slice, guarded by `CAP_B4`) | `(31, 28, 6)` | `729` | `8,308` | `362,387,865,600` | `264,180,754,022,400` |
| `T6` (`b=6..11` slice, guarded by `CAP_B6`) | `(32, 32, 12)` | `1,721` | `10,029` | `181,193,932,800` | `311,834,758,348,800` |
| `T12` (`b=12..31` full 32b completion, guarded by `CAP_B12`) | `(32, 32, 32)` | `4,002` | `14,031` | `11,072,962,560` | `44,313,996,165,120` |
| **Total `p1_bool_lazydag4`** | `2451+4049+350+365+364+729+1721+4002 = 14,031` | `7,715.4/tr` | `14,031` | — | `8,483,213,378,846,720` |
- **Exact `p1_bool_lazydag4` total:** `1,099,511,627,776*6500 + 825,439,027,200*350 + 648,271,626,240*365 + 523,449,139,200*364 + 362,387,865,600*729 + 181,193,932,800*1721 + 11,072,962,560*4002 = 8,483,213,378,846,720 g/win`.

[LEDGER-CITE:NETLIST_EQ13] **3. `p1_bool_eq13_bs` (`P1_G_WIN = 1404030288781438735719` x `324,480,484,245,504` g/win + `N_P1_SUP = 1276958109` x `739,383,040,000,000,000,000,000` g/sup, BitSlice-Unified `eq13` + `eq12` scalar DFS):**
| `eq13_step_u` Subcircuit (`3+q0+s0==4` identity, compiled C99 KAT `eq13_39_56_32_44=100k`) | Exact 2-Input Gate Formula | Gates | Executions / Win |
|---|---|---:|---:|
| `b=0` pair (`u=0,1` + `both_dead`, `c0..3=0, q=2`): `A0..D0(8)+A1..D1(4)+2*(POP5:12+nq1:1)+1` | `8+4+26+1` | `39` | `1,099,511,627,776` |
| 2-branch pair `b=1,2,4,6,8`: shared `p_i=ba^c`(4)+`c0`(4)+`c1`(4)+`A0..D0`(8)+`A1..D1`(4) | `24` shared front | `24` | — |
| 2-branch pair `b=1,2,4,6,8`: `2*(POP5:12 + dead:1 + nq0:2 + nq1:1) = 32` (`pair = 24+32 = 56 g`) | `24 + 32` | `56` | `3,180,960,153,600` |
| 1-branch const `u in {0,1}` (`b=7,9,10,11`): `4*HA(8)+A..D(8)+POP5(12)+dead/nq(4)` | `8+8+12+4` | `32` | (billed @ `44`) |
| 1-branch var `u` (`b=3,5`; conservatively pricing ALL `nlo1` @ `44 g`): `4*FA(20)+A..D(8)+POP5(12)+4` | `20+8+12+4` | `44` | `2,190,433,320,960` |
| `eq13_hi20_dfs` steps (`b=12..31`, guarded by `P1_CAP_HI20_BLK = 629,145,600`/blk -> `161,061,273,600`/win) | `44` g/step (var `w`) | `44` | `161,061,273,600` |
| `extract_f12_bitslice` 5-stage scalar DFS (`<= 395,392` steps/call x `P1_SUP_EQ12 = 42,500,000,000,000,000`/sup x `N_P1_SUP = 1276958109`) | `44` g/step x `395,392` | `17,397,248` | `42,500,000,000,000,000`/sup |
| **Total `p1_bool_eq13_bs`** | `1404030288781438735719*(1,099,511,627,776*39+3,180,960,153,600*56+(2,351,494,594,560)*44) + 1276958109*(42,500,000,000,000,000*17397248)` | — | `324,480,484,245,504`/win + `739,383,040,000,000,000,000,000`/sup |
- **Exact `p1_bool_eq13_bs` total:** `1404030288781438735719 * (1,099,511,627,776*39 + 3,180,960,153,600*56 + 2,190,433,320,960*44 + 161,061,273,600*44 = 324,480,484,245,504) + 1276958109 * (42,500,000,000,000,000*17397248 = 739,383,040,000,000,000,000,000) = 456,524,589,167,741,134,559,447,543,369,957,376 g`.

[LEDGER-CITE:NETLIST_P1_CAPS] **4. `p1_bool_p1_caps_inc` (`P1_G_WIN = 1404030288781438735719` x `163,511,367,895,808` g/win):**
| Counter / Cap / Local Loop Subcircuit | Exact 2-Input Gate Formula | Gates | Executions / Win |
|---|---|---:|---:|
| `idx++` (`16`-bit `ADD_CONST_W(16,0)`) + loop guard `!(idx&65536)&&(g_win_f12<cap)` | `2*(16-2)+1 = 29` + `1` AND | `30` | `1,099,511,627,776` (`+16,777,216` exit) |
| `nb1` (`0x0CD00000`: 4 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`) | `4` chk; `4` tick + `53/15` | `4/4/53` | `1,099,511,627,776` / `825,439,027,200` |
| `nb2` (`0x0A100000`: 2 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`) | `2` chk; `4` tick + `53/15` | `2/4/53` | `825,439,027,200` / `648,271,626,240` |
| `nb3` (`0x08200000`: 1 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`) | `1` chk; `4` tick + `53/15` | `1/4/53` | `648,271,626,240` / `523,449,139,200` |
| `nb4` (`0x05A00000`: 3 AND) + `LFSR4_TICK` (4g) + `hi28++` (`53g`, `1/15`) | `3` chk; `4` tick + `53/15` | `3/4/53` | `523,449,139,200` / `362,387,865,600` |
| `nb6` (`0x02D00000`: 3 AND) + `LFSR4_TICK` (4g) + `hi26++` (`49g`, `1/15`) | `3` chk; `4` tick + `49/15` | `3/4/49` | `181,193,933,056` / `181,193,932,800` |
| `nb12` (`0x002C0000`: 2 AND) + `LFSR4_TICK` (4g) + `hi22++` (`41g`, `1/15`) | `2` chk; `4` tick + `41/15` | `2/4/41` | `11,072,962,816` / `11,072,962,560` |
| `nlo2` (`0x31600000`: 4 AND, `hi30++=57g`) + `nlo1` (`0x22000000`: 1 AND, `hi28++=53g`) + `hi20` (`0x02800000`: 1 AND, `hi26++=49g`) + `stg` (`13g`) | exact sum `102,526,238,066,176 g` | `4/1/1/13` | `3,180,960,153,600` / `161,061,273,600` |
| **Total `p1_bool_p1_caps_inc`** | `idx/exit + nb1..12 + nlo2/nlo1 + stg_ctl` | — | `163,511,367,895,808` |
- **Exact `p1_bool_p1_caps_inc` total:** `32,985,365,610,496 + 130,526,002,285,312 = 163,511,367,895,808 g/win`.

[LEDGER-CITE:NETLIST_A3A] **5. `p2_bool_a3a_q6_k27` (`R40_G_MACRO = 204447659775650` x `68,676,543,639,277,300,350,976` g/macro = `K_MACRO * 1,024 * 1,906,157` g, compile-time loop-index constant `w15 = (batch<<16)|(bi_lo<<18)|(q<<26)` worst-case across all `1,024` `w15_0`):**
| Compile-Time Constant-`w15` 64-Lane (`q = 6`) `k = 27` `A3a` (`ADD_CONST<=2w-3`, `CSA_CONST=2w-1`, exact `+3,072` `ctz` worst-case slack; 64k-draw C99 KAT `a3a_q6_k27_1906157=64k`) | Exact 2-Input Gate Formula | Gates / 64 Draws | Gates / Draw |
|---|---|---:|---:|
| Shared 64-lane base `a16_0`, `e16_0`, `c29_0` (`w15_0[15:0]=0`, `3 * ADD_CONST_W(16) <= 3*29 = 87 g`) | `3 * ADD_CONST_W(16)` worst-case | `87` | `1.36` |
| Shared top-6-bit `q<<26` `a, e, c29w` (`w17..s0w23` fixed constants per loop index = `0 g`) | `64` lanes `3 * ADD_CONST_W(6)` | `327` | `5.11` |
| Rounds `r = 16..20` (`w16=w18=w20=0`, `w17`/`K19+w19` const-folded into CSA, `CH/MAJ[25:0]` shared across 64 lanes + `128 g` cushion) | `64` lanes x 5 rounds CSA `add_many` | `318,773` | `4980.83` |
| Rounds `r = 21..25` (`K[r]+w[r]` folded into ONE constant per round -> 4-input CSA, `xab` reused) | `64` lanes x 5 rounds CSA `add_many` | `367,360` | `5740.00` |
| Rounds `r = 26..31` (`w26/w27/w31` `ADD_CONST<=61g`, `w28/w30` `CSA_CONST=63g` + 6 rounds CSA) | `64` lanes x 6 rounds + `ctz` slack | `559,770` | `8746.41` |
| Rounds `r = 32..37` (`w32` `ADD_CONST<=61g`, `w33..36` `CSA_CONST`, `K37+w21+s0w15` folded into `r=37` CSA) | `64` lanes x 6 rounds + `ctz` slack | `587,200` | `9175.00` |
| Round `r = 38` 27-bit truncation (`K38+s0w23+w15` folded directly into `r=38` 8-input CSA, Round 39 deleted) | `64` lanes x `1135.00` g | `72,640` | `1135.00` |
| **Total `p2_bool_a3a_q6_k27`** | `87+327+318773+367360+559770+587200+72640 = 1,906,157` | `1,906,157` | `29783.70` |
- **Exact `p2_bool_a3a_q6_k27` total:** `1906157 / 64 = 29783.703125 g/draw`; `36,028,797,018,963,968 * 1906157 = 68,676,543,639,277,300,350,976 g/macro`.

[LEDGER-CITE:NETLIST_CE] **6. `p2_bool_ce_w_4b` (`R40_G_MACRO = 204447659775650` x `30,376,817,626,473,339,813,888` g/macro; fixed-wire compare-exchange writes on `g_draw_k[16384]` and `g_mrg_k[7168]`, `oddeven_sort_16384_draws_asc` = `758,783` `CE_DRAW_27B` units/batch x `4` batches = `3,035,132` CEs/sw, `oddeven_merge_4096_3072_asc` = `43,009` `CE_MRG_28B` units/chunk x `36` = `1,548,324` CEs/sw; fixed-wire routing = `0 g` address-decode mux):**
| Subcircuit (`CE_DRAW_27B = 186 g (27 XOR + 79 compare + 78 swap mux + 2 MSB AND/OR)`, `CE_MRG_28B = 193 g (28 XOR + 82 compare + 81 swap mux + 2 MSB AND/OR)`, Green-60 `SORT16`, Pruned `4096+3072 = 43,009` CEs) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| `CE_DRAW_27B` (`ka[0]=kb[0]=0`): 27-bit `x[1..27] = ka^kb` | `27` XOR | `27` |
| `CE_DRAW_27B`: MSB-priority `g = (ka > kb)` (`1` AND + `26*3` mux steps) | `1 + 78` | `79` |
| `CE_DRAW_27B`: 26-bit conditional swap `dk=x&g; ka^dk, kb^dk` (`26*3`) | `78` | `78` |
| `CE_DRAW_27B`: MSB `min/max` (`ka[27]&kb[27]`, `ka[27]|kb[27]`) | `2` (total `186 g`) | `2` |
| `CE_MRG_28B` (28-bit tagged key): `x[0..27] = ka^kb` | `28` XOR | `28` |
| `CE_MRG_28B`: MSB-priority `g = (ka > kb)` (`1` AND + `27*3`) | `1 + 81` | `82` |
| `CE_MRG_28B`: 27-bit conditional swap (`27*3`) | `81` | `81` |
| `CE_MRG_28B`: MSB `min/max` (`AND` + `OR`) | `2` (total `193 g`) | `2` |
| **Total `p2_bool_ce_w_4b`** | `106,789,213,626,720,845,824*186 + 54,476,807,730,068,717,568*193` | `30,376,817,626,473,339,813,888` |
- **Exact `p2_bool_ce_w_4b` total:** `27+79+78+2 = 186 g`; `28+82+81+2 = 193 g`; `106,789,213,626,720,845,824*186 + 54,476,807,730,068,717,568*193 = 30,376,817,626,473,339,813,888 g/macro`.

[LEDGER-CITE:NETLIST_OE15] **7. `p2_bool_oe_ctrl15` (`R40_G_MACRO = 204447659775650` x `2,867,812,322,892,590,080,000` g/macro):**
| Subcircuit (`OE_CTRL15 = 127 g (ADD15 ripple adder + UCMP15 compare mux)`, 100k C KAT `oe15_127=100k`) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| 15-bit `ADD15` bit 0 `HA` (`a[0]+b[0]`) | `1 XOR + 1 AND` | `2` |
| 15-bit `ADD15` bits `1..13` (`13 x FA`) | `13 * 5` | `65` |
| 15-bit `ADD15` MSB bit 14 (`a[14]^b[14]^c13`) | `2` XOR (`ADD15 = 69 g (1 half-adder + 13 full-adders + 2 XOR)`) | `2` |
| 15-bit `UCMP15` bit 0 (`x0=a^b`, `lt0=~a&b`) | `1 XOR + 1 AND` | `2` |
| 15-bit `UCMP15` bits `1..7` (`7` carry-mux stages x `4 g`) | `7 * 4` | `28` |
| 15-bit `UCMP15` bits `8..14` (`7` carry-mux stages x `4 g`) | `7 * 4` (`UCMP15 = 58 g (1 XOR/AND + 14*4 compare mux)`) | `28` |
| Sub-window `A3a` (`<= 87,040`, disjoint wire concats = `0 g`) + `SORT16`/`OE_BLK16` + 16x `copy_draw_3072` + 32x `find_next_a27_hit` (`<= 595,000`/sw >= `593,124` exact) | `595,000` body+exit iters/sw | `127/iter` |
| `a27_find_draws` + `a27_find_cores_ch0..8` (`<=2` hit words) + hit-block loops (`2,049+513+17+18 = 2,597`) | `2,597` exact body+exit iters/hit | `127/iter` |
| **Total `p2_bool_oe_ctrl15`** | `(20,934,701,392,855,040,000 + 1,646,498,000,000,000,000) * 127` | `2,867,812,322,892,590,080,000` |
- **Exact `p2_bool_oe_ctrl15` total:** `2+65+2+2+28+28 = 127 g/iter`; `(20,934,701,392,855,040,000 + 1,646,498,000,000,000,000) * 127 = 2,867,812,322,892,590,080,000 g/macro`.

[LEDGER-CITE:NETLIST_ADJ] **8. `p2_bool_adj_a27` (`R40_G_MACRO = 204447659775650` x `509,161,565,939,108,151,296` g/macro):**
| Subcircuit (`ADJ_A27 = 55 g/pair`, 100k C KAT `adj27_55=100k`) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| Bit 0 inequality `d0 = k0[0] ^ k1[0]` (`is_core` tags differ) | `1` XOR | `1` |
| Bits `1..7` bitwise XNOR (`NOT = 0 g`) | `7` XOR | `7` |
| Bits `8..14` bitwise XNOR | `7` XOR | `7` |
| Bits `15..21` bitwise XNOR | `7` XOR | `7` |
| Bits `22..27` bitwise XNOR | `6` XOR (`total 28 XOR`) | `6` |
| 28-input balanced AND-tree layer 1 (`14` pairs) | `14` AND | `14` |
| 28-input balanced AND-tree layers `2..3` (`7 + 4`) | `11` AND | `11` |
| 28-input balanced AND-tree layer 4 (`2` AND) + 32-pair `hit` OR-reduce (`248,868` OR/sw) | `2` AND + `31/32` OR (`55 g/pair`) | `2` |
| **Total `p2_bool_adj_a27`** | `9,077,990,211,383,721,984*55 + 8,756,264,313,003,442,176*1 + 20,288,000,000,000,000*55` | `509,161,565,939,108,151,296` |
- **Exact `p2_bool_adj_a27` total:** `1+7+7+7+6+14+11+2 = 55 g/pair`; `9,077,990,211,383,721,984*55 + 8,756,264,313,003,442,176 + 20,288,000,000,000,000*55 = 509,161,565,939,108,151,296 g/macro`.

[LEDGER-CITE:NETLIST_A3E] **9. `p2_bool_a3e_3x2` (`R40_G_MACRO = 204447659775650` x `940,016,584,000,000,000,000` g/macro = `634,000,000,000,000` x `1,482,676` g, Literal-Bank `A3E_SEL = 0`):**
| Subcircuit (`a27_find_draws` `A3E_D20_3` + literal-bank `a27_find_cores_ch0..8` `A3E_C27_2`, 9-bank C KAT) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| `A3E_D20_3` 20-bit draw eq over `16,384` draws (`20 XOR + 19 AND [39 g/draw]`) | `16,384 * 39` | `638,976` |
| `A3E_D20_3` 3-slot priority encoder (`5 AND + 3 OR [8 g/draw]`) | `16,384 * 8` | `131,072` |
| `A3E_D20_3` 14-bit draw index OR-reduction (`3 * 14 * 8,191`) | `344,022` OR (`D20_3 = 1,114,070`) | `344,022` |
| Literal-bank chunk routing `run_chunk_ch{0..8}` -> `a27_find_cores_ch{0..8}` (`A3E_SEL = 0`) | compile-time literal bank address (`0 g`) | `0` |
| `A3E_C27_2` 27-bit core eq over `4,096` chunk cores (`27 XOR + 26 AND [53 g/core]`) | `4,096 * 53` | `217,088` |
| `A3E_C27_2` 2-slot priority encoder (`3 AND + 2 OR [5 g/core]`) | `4,096 * 5` | `20,480` |
| `A3E_C27_2` 12-bit core index OR-reduction (`2 * 12 * 2,047`) | `49,128` OR | `49,128` |
| `A3E_C27_2` 5-bit `hi5` capture (`2 * 5 * (4,096 AND + 4,095 OR)`) | `81,910` (`C27_2 = 368,606`) | `81,910` |
| **Total `p2_bool_a3e_3x2`** | `634,000,000,000,000 * (1114070 + 368606)` | `940,016,584,000,000,000,000` |
- **Exact `p2_bool_a3e_3x2` total:** `638976+131072+344022+0+217088+20480+49128+81910 = 1,482,676 g/call`; `634,000,000,000,000 * 1482676 = 940,016,584,000,000,000,000 g/macro`.

[LEDGER-CITE:NETLIST_P1_CTRL] **10. `p1_ctrl_wb_frame_direct` (`P1_G_WIN = 1404030288781438735719` x `378,243,100,441,539` g/win + `N_P1_SUP = 1276958109` x `12,371,537,956,485,720,000,000,000` g/sup, Class-77 callee-disjoint universal frames):**
| Component Term (`3*dc + 3*wb + sum_f [3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f]`, Table 3) | Exact Multiplier x Unit | Gates |
|---|---|---:|
| Hot `D1*` branch/cap control-decode (`dc`) | `3 * 20,244,462,567,424` | `60,733,387,702,272` |
| `D0` + `ChaCha20` + `D2..D3` per-win control-decode (`dc`) | `3 * 322,615,265,536` | `967,845,796,608` |
| Hot `D1*` guarded write-enable (`wb`) | `3 * 65,131,434,213,376` | `195,394,302,640,128` |
| `D0` + `ChaCha20` + `D2..D3` per-win write-enable (`wb`) | `3 * 1,156,683,255,136` | `3,470,049,765,408` |
| `krey32_init_val` + `chacha20_ctr_block` universal call-mux (P1 only; Class-77 disjoint) | exact `Table 3.2C` sum | `183,861,510,144` |
| `lazy_eval_full32_to_ctx` + `eq13_hi20_dfs` + `eq13_hi20_suffix` universal call-mux | exact `Table 3.2C` sum | `116,948,604,026,880` |
| `on_f13_root` + `extract_f12_bitslice` + `close_f12_inner` + `phase1_run_window` universal call-mux | exact `Table 3.2C` sum | `545,049,000,099` |
| Phase-1 super-window `D5..D8` (`N_P1_SUP = 1276958109`): `3*dc + 3*wb` (`4,504,686,657,755,040,000,000,000`) + `s3_step_fwd`..`verify_phase1_core` call-mux (`7,866,851,298,730,680,000,000,000`) | `1276958109 * 12,371,537,956,485,720,000,000,000` | `12,371,537,956,485,720,000,000,000` |
| **Total `p1_ctrl_wb_frame_direct`** | `1404030288781438735719*(3*20567077832960+3*66288117468512+117677514537123) + 1276958109*12371537956485720000000000` | `378,243,100,441,539`/win + `12,371,537,956,485,720,000,000,000`/sup |
- **Exact `p1_ctrl_wb_frame_direct` total:** `1404030288781438735719 * (61,701,233,498,880 + 198,864,352,405,536 + 117,677,514,537,123 = 378,243,100,441,539) + 1276958109 * (193,542,042,402,720,000,000,000 + 4,311,144,615,352,320,000,000,000 + 7,866,851,298,730,680,000,000,000 = 12,371,537,956,485,720,000,000,000) = 546,862,705,256,856,468,833,406,446,830,631,541 g`.

[LEDGER-CITE:NETLIST_P2_CTRL] **11. `p2_ctrl_wb_frame_direct` (`R40_G_MACRO = 204447659775650` x `1,157,576,068,347,642,783,774` g/macro + `N_P2_SUP = 11901` x `461,680,663,496,100,000,000,000,000,000` g/sup, excluding `compress40_reg` charged once as `target_compressions` — Class 77 & 78 disjoint!):**
| Component Term (`3*dc + 3*wb + sum_f [3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f]`, Table 4, excl. `compress40_reg`) | Exact Multiplier x Unit | Gates |
|---|---|---:|
| `A3a/A3c/A3d` loop & adj-scan control-decode (`dc`) | `3 * 24,321,408,312,637,652,992` | `72,964,224,937,912,958,976` |
| `A1/A2/A3e/A4` per-macro control-decode (`dc`, excluding `compress40_reg`, charged once as `target_compressions`) | `3 * 1,695,653,612,984,305,546` | `5,086,960,838,952,916,638` |
| `A3a/A3c` guarded write-enable (`wb`) | `3 * 323,243,892,929,680,375,808` | `969,731,678,789,041,127,424` |
| `A1/A2/A3e/A4` per-macro write-enable (`wb`, strictly excluding the 65 conditional recovery output stores in `p2_out_w_stores_direct` and excluding `compress40_reg`) | `3 * 25,923,297,790,327,861,504` | `77,769,893,370,983,584,512` |
| `run_chunk_ch0`..`ch8` + `find_next_a27_hit` + `copy_draw_3072` + `oddeven_*` universal frames | exact `Table 4.2C` sum | `4,320,152,692,075,782,144` |
| `a27_find_draws` + `a27_find_cores_ch0`..`ch8` + `a27_verify_pair` + `a27_check_draw_vs_2cores` frames | exact `Table 4.2C` sum | `19,031,412,000,000,000,000` |
| `sel8_u32` (`A32` + `A48` + `A4`) + `run_batch_p2` + `run_subwindow_p2` + `reconstruct_*` + `sha256_*` frames | exact `Table 4.2C` sum | `8,671,745,718,676,414,080` |
| Phase-2 super-macro `A4_sup` (`N_P2_SUP = 11901`): `3*dc + 3*wb` (`455,917,500,206,700,000,000,000,000,000`) + reconstruction helper frames (`5,763,163,289,400,000,000,000,000,000`) | `11901 * 461,680,663,496,100,000,000,000,000,000` | `461,680,663,496,100,000,000,000,000,000` |
| **Total `p2_ctrl_wb_frame_direct`** | `204447659775650*(3*26017061925621958538+3*349167190720008237312+32023310410752196224) + 11901*461680663496100000000000000000` | `1,157,576,068,347,642,783,774`/macro + `461,680,663,496,100,000,000,000,000,000`/sup |
- **Exact `p2_ctrl_wb_frame_direct` total:** `204447659775650 * (78,051,185,776,865,875,614 + 1,047,501,572,160,024,711,936 + 32,023,310,410,752,196,224 = 1,157,576,068,347,642,783,774) + 11901 * (18,271,883,726,700,000,000,000,000,000 + 437,645,616,480,000,000,000,000,000,000 + 5,763,163,289,400,000,000,000,000,000 = 461,680,663,496,100,000,000,000,000,000) = 242,158,179,762,240,528,824,686,610,300,303,100 g`.

[LEDGER-CITE:NETLIST_TOP] **12. `top_level_dispatcher` (`count = 1`, once per attack = `379,474,955,252` g, Class-77 disjoint):**
| Lowered Top-Level Operation (`r40_ch35_attack(coin0..coin7)` + one-time padded global sort) | Exact 2-Input Gate Formula | Gates |
|---|---|---:|
| Latch 256-bit fresh uniform input coins `g_coin0..g_coin7 = (coin0..coin7)` | `3 * 256` write-enable mux (`0 g` wire taps) | `768` |
| `g_r40_found = 0u`, `g_ncores = 0u`, startup ok-guard (`66 g`), `phase1_collect_routeB_cores` & `phase2_online_p2` frames + guard | `96 + 96 + 66 + 99 + 63 + 3 + 96 + 99` | `618` |
| `phase1_collect_routeB_cores` init (`hi=0, lo=0`), terminating exit compare, return | `3*128 + 639 + 320` | `1,343` |
| `phase2_online_p2` init (`mi_hi=0, mi_lo=0`), terminating exit compare, return | `3*128 + 639 + 99` | `1,122` |
| `phase1_sort_cores_global_asc` one-time control-decode (`dc`) | `3 * 15,749,261` | `47,247,783` |
| `phase1_sort_cores_global_asc` one-time write-enable (`wb`) | `3 * 566,362,624` | `1,699,087,872` |
| `ce_core_asc` + `rd_core_pay` one-time sort universal call-mux (Class-77 disjoint) | `8,898,388,758` | `8,898,388,758` |
| `wr_core_slot` + `phase1_sort_cores_global_asc` one-time sort universal call-mux (Class-77 disjoint) | `368,830,226,988` | `368,830,226,988` |
| **Total `top_level_dispatcher`** | `768+618+1343+1122+47247783+1699087872+8898388758+368830226988` | `379,474,955,252` |
- **Exact `top_level_dispatcher` total:** `768 + 618 + 1343 + 1122 + 47247783 + 1699087872 + 8898388758 + 368830226988 = 379,474,955,252 g`.

[LEDGER-CITE:NETLIST_PREPROC] **13. `preprocessing_path_witness_generation` (`count = 1`, once per attack = `1,062,660,321` g, Route-B Exhibited C99 Generator `preprocess_select_path_and_witness()`, enforced `for` loop bounds, Class-77/85/87 clean):**
| Exhibited C99 Preprocessing Generator Stage (`preprocess_select_path_and_witness`, pure `u32`, `0` RAM banks) | Enforced Loop Bound & Gate-by-Gate Lowering | Gates |
|---|---|---:|
| Stage 1 (`for (u32 pid=0u; pid<4096u; pid++)`): `R40-SUPER-7` quiet-window `s0`/`s1` backward schedule derivation (`dw15,dw11,dw14,dw10,dw12`) | `4,096 * (192+810+640+2700+1016+582 = 5,940 g/iter)` | `24,330,240` |
| Stage 1 loop init + terminating exit compare (`4,096 + 1` tests) | `125 + 3 + 96` | `224` |
| Stage 2 (`for (u32 cid=0u; cid<2048u; cid++)`): `CORE_b31` + `25b-CG` round-17 `S0/S1/CH/MAJ` cancellation & mask check | `2,048 * (2004+1258+5276+774 = 9,312 g/iter)` | `19,070,976` |
| Stage 2 loop init + terminating exit compare (`2,048 + 1` tests) | `125 + 3 + 96` | `224` |
| Stage 3 outer (`for (u32 kid=0u; kid<4096u; kid++)`): `k6` floating-`W[15]` walk base shift & count (`4,096 + 1` exit tests) | `4,096 * 1,374 + 224` | `5,628,128` |
| Stage 3 inner (`for (u32 g=0u; g<64u; g++)`): `4,096 * 64 = 262,144` Gray-walk `s0`/`s1` `2q-SG` invariant checks | `262,144 * (960+2430+390 = 3,780 g/iter)` | `990,904,320` |
| Stage 4 (`for (u32 fid=0u; fid<8192u; fid++)`): `8,192`-element `F_4` & `F_25` `s1(2^31)` linear-law check + exit | `8,192 * (64+64+270+334+924+1118 = 2,774 g/iter) + 224` | `22,724,832` |
| Stage 5: `s0/s1(B31_DK)` constants, `CG25`/`CORE` mask disjointness, return mux + single-site `preprocess_select_path_and_witness` call-mux (`1` call site, void arg, `32`-bit ret -> `99 g`, Class-77 disjoint) | `96 + 96 + 96 + 376 + 128 + 96 + 6 + 384 + 99` | `1,377` |
| **Total `preprocessing_path_witness_generation`** | `24330240+224+19070976+224+5628128+990904320+22724832+1377` | `1,062,660,321` |
- **Exact `preprocessing_path_witness_generation` total:** `24,330,464 + 19,071,200 + 5,628,128 + 990,904,320 + 22,724,832 + 1,377 = 1,062,660,321 g` (counted inside `preprocessing_log2` and `B_total`).

[LEDGER-CITE:NETLIST_OUT_STORES] **14. `p2_out_w_stores_direct` (`R40_G_MACRO = 204447659775650` x `7,488,000,000` g/macro = `CAP_G1_MACRO * 6,240 g`, Class-94 conditional recovery output buffer stores — strictly excluded from `p2_ctrl_wb_frame_direct` #11):**
| Conditional Recovery Output Store (`reconstruct_and_confirm_core`, 65 fixed-destination stores per confirmation) | Exact 2-Input Write-Enable Gate Formula (`3 g/bit` 2:1 MUX) | Gates / Call |
|---|---|---:|
| `g_r40_out_m0[128]` (`32` aligned 32-bit big-endian words = 4 elements per aligned 32-bit word via `store_out_m0_u32`: `b0.w[0..15]` + `ml.w[0..15]`) | `32 * 32 = 1,024` write-enable bits x `3 g` (`1,024` 2:1 MUX2) | `3,072` |
| `g_r40_out_m1[128]` (`32` aligned 32-bit big-endian words = 4 elements per aligned 32-bit word via `store_out_m1_u32`: `b0.w[0..15]` + `mr.w[0..15]`) | `32 * 32 = 1,024` write-enable bits x `3 g` (`1,024` 2:1 MUX2) | `3,072` |
| `g_r40_found = 1u` (`1` scalar `u32` flag latch) | `32` write-enable bits x `3 g` (`32` 2:1 MUX2) | `96` |
| **Total `p2_out_w_stores_direct`** | `1,200,000 * (3072 + 3072 + 96 = 6,240 g)` per macro x `R40_G_MACRO = 204447659775650` | `7,488,000,000`/macro |
- **Exact `p2_out_w_stores_direct` total:** `3,072 + 3,072 + 96 = 6,240 g/call`; `204447659775650 * (1,200,000 * 6,240 = 7,488,000,000) = 1,530,904,076,400,067,200,000,000 g`.

---

## 5. Paid `H4 = 95.115978 b` (`+1.500000 b` Margin, Named Powered Full-Width Studies & 4-Seed 6-Disjoint-Shard Audit), `288`-Core `2q-SG` Panel (`H3/H5/H6/H9/H10`), Whole-Unit `B_det` Cap Proofs (`H7/H8`) & Sensitivity

### 5.1 Declared Factorization & Transfer Heuristic `H4 = 95.115978 b` (`rho_eff >= 0.406126` Paid `+1.300000 b` + `+0.200000 b` Reserve)

For charged links `j in {12, 11, 10}`, `rho_j = mu_prod,j / mu_Q,j`, and `rho_eff = prod_j min(1, rho_j)`. We declare **`rho_eff >= 0.406126`** and pay **`+1.300000 b`** plus `+0.200000 b` reserve (**`+1.500000 b` PAID inside `P1_G_WIN`** -> **`H4 = 95.115978 b`** exact, `p_win = 1 - (1 - 2^(-95.115978))^(2^40) = 2.561164e-17`, `lambda = P1_G_WIN * p_win = 35959.5177`, `bonf10_beta16_1f = 0.427500`, extra `+0.1742 b` fixed-program cushion -> **`+1.6742 b` total `H4` margin above EB99**, tolerating `rho_eff ~ 0.3599`).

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
- **Named Powered Supporting Studies & Why the Sparse `344`-Hit Diagnostic Is NOT the Floor's Source:** The declared collective floor `rho_eff >= 0.406126` (`+1.500000 b` paid + `+0.1742 b` fixed cushion) is grounded in four named own-route production-vs-constructed studies — **(1) Own-Route Stage A (`N = 2^43`**, `32 x 2^38` disjoint windows, seed `0xcecafb6e2afe21a8`, `32/32` CPU-verified `verify_bad=0`: `304/19,055,263 = 1.0671x` point, mean `9.50`, var `106.90`, `Var/mu = 11.25x`), **(2) Confirmatory Stage A2-Joint (`N = 2^36`**, `32 x 2^31` windows, seed `0x27f88fe942ada8b1`, `10/10` CPU replay `verify_bad=0`: `F_11|F_12` `lo4 1.0034 -> lo8 0.9736 -> lo12 0.9848 -> lo16 1.0096 -> full32 1.0652 [115,534 hits, LCB99=0.7863]`; `F_10|F_11` `lo4 0.9595 [LCB99 0.8876] -> lo8 0.8853 [0.8165] -> lo12 0.7902 [0.6726] -> lo16 0.8124 [0.6463]`), **(3) Confirmatory Stage A2-FullF13 (`N = 2^42`**, `100%` full-32b `F_13`, seed `0x0587ccaffdf00705`, `n_f13=9,531,956, n_f12=952,942, n_f11_c64=104,572`: `F_11|F_12` `lo4 0.8301 [LCB99 0.6735]` / seed-matched `0.8500 [0.6890]`, `full32 0.7854/0.8953`; combined `FullF13 x Joint lo16` point `0.6744`, `LCB99 ~ 0.435 > 0.4061`), and **(4) Multi-Seed Full-32b `F_10 | F_11` 4-Seed 6-Disjoint-Shard Audit** below. The sparse `344`-hit (`17/32`-window, `Kish n_eff = 11.405`) `A2-Joint` `full32` diagnostic (`rho = 0.469571 +- 0.120745`, `LCB99 = 0.173405`) is an underpowered sparse tail diagnostic (fewer than 18 positive windows) and is **NOT** the source of the `0.406126` collective transfer floor; full-width `H4` transfer remains an explicitly declared score-critical premise (`H4-phase1-core`).
- **Explicit Statistical Caveat on Kish `n_eff` & Seed Clustering:** In the 4-seed 6-disjoint-shard full-32b `F_10 | F_11` audit below (explicitly excluding the overlapping `[2^31, 2^36)` interval so all 6 retained shards are strictly disjoint; CPU/GPU parity `verify_bad = 0`), **Kish `n_eff` is strictly a descriptive window-concentration summary and NOT an effective binomial `n` (zero Wilson interval treating Kish `n_eff` as binomial `n` is claimed)**. Because `F_10` hits cluster heavily across seeds and tid intervals (`0` hits on Seeds 1–2 vs `406` on Seed 0 `[2^36, 2^37)`), these finite shards do **not** establish a stationary pooled `0.5` floor — which is why `CH35` conservatively declares `rho_eff >= 0.406126` and pays the full `+1.500000 b` margin inside `P1_G_WIN` (plus `+0.1742 b` fixed cushion).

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
2. **Distribution-Free 16-Knot Beta-Integral LCB (`H3/H6/H9/H10`, ZERO `H3/H9` independence premise):** Explicit closed-form derivation: per-draw online hit factor `base_hit = (|F_4| * |1q-SG| * 1/8) / 2^128 = (8192 * 202752 * 0.125) / 2^128 = 6.101346063819e-31`, `fac_prod = R40_G_MACRO * K_MACRO * WIN_P2 * base_hit = 2.876322230035e+02`, per-core online hit probability `g_i = 1 - exp(-fac_prod * R_2q_i * p_2q_i)`, order-statistic Beta-Integral lower bound `q_LCB = sum_k q_k * (g_(k) - g_(k-1)) = 1.551271871732e-05` over knots `[1, 3, 7, 14, 24, 38, 56, 78, 104, 132, 160, 188, 214, 238, 258, 272]` at `alpha = 0.01/10`, and **`bonf10_beta16_1f = 1 - exp(-lam_LCB * q_LCB) - 5e-5 = 0.427500 >> 0.39`** (pre-deduction `0.427550` minus `5e-5`; `beta16_99 = 0.430619`, `Strat10 = 0.409623`, `U2_10 = 0.413739`, `1-knot OS1 = 0.390735`, `Pearson r = -0.061215` [`L99=-0.196503`], Cauchy-Schwarz `r = -1 = 0.444125` — ALL strictly `> 0.39`).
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
| `g_sup_eq12` | `4.17e+16` | `9,472` | `42,500,000,000,000,000` | `42,499,999,999,990,528` | `exp(-891742679.3) <= 0.00e+00` | Algebraic `<= |F_13|/2^32 * 2^-6 * 2^80 = 4.166e16` (`P1_SUP_EQ12=4.25e16`) |
| `g_win_f12` | `37` | `303,104` | `1,500,000` | `1,196,896` | `exp(-37.1) <= 8.06e-17` | Exact marginal `|F_13|*|F_12|/2^64 * 2^40 = 37.0` (`P1_CAP_F12_BW=1,500,000`) |
| `g_sup_ext11` | `9.98e+10` | `303,104` | `20,000,000,000,000` | `19,999,999,696,896` | `exp(-284112848.4) <= 0.00e+00` | Algebraic `E[f12]*0.002452 * 2^80 = 9.97e10` (`P1_SUP_EXT11=2.0e13`) |
| `g_sup_bw_eq10` | `2.37e+10` | `19,398,656` | `12,000,000,000,000` | `11,999,980,601,344` | `exp(-3235153.7) <= 0.00e+00` | Exact `|F_13|*|F_12|*|F_11|/2^96 * 2^80 = 2.37e10` (`P1_SUP_BW_EQ10=1.2e13`) |
| `g_sup_eq10` | `3.5e+07` | `19,398,656` | `180,000,000,000` | `179,980,601,344` | `exp(-69998.8) <= 0.00e+00` | Algebraic `E[bw10]*0.001479 * 2^80 = 3.50e7` (`P1_SUP_EQ10=1.8e11`) |
| `g_sup_s3_calls` | `8.07e+08` | `1,312,280,281,088` | `100,000,000,000,000` | `98,687,719,718,912` | `exp(-805.7) <= 0.00e+00` | Algebraic `<= 1,057 * E[f10] * 2^80 = 8.07e8` (`P1_SUP_S3_CALLS=1.0e14`) |
| `g_sup_cheq2` | `4.89e+07` | `79,456,894,976` | `10,000,000,000,000` | `9,920,543,105,024` | `exp(-1401.0) <= 0.00e+00` | Algebraic `<= 64 * E[f10] * 2^80 = 4.89e7` (`P1_SUP_CHEQ2=1.0e13`) |
| `g_sup_r5` | `4.89e+07` | `79,456,894,976` | `4,000,000,000,000` | `3,920,543,105,024` | `exp(-507.8) <= 2.79e-221` | Algebraic `<= 64 * E[f10] * 2^80 = 4.89e7` (`P1_SUP_R5=4.0e12`) |

   - **Phase-2 Whole-Subwindow `B_det_sw` & Exact Campbell Compound-Poisson Laplace Theorem (`H7/H10`):**
     1. *Deterministic Disjointness:* `dedup_check_blk8_57` enforces pairwise-distinct 57-bit keys across all `36,864` cores (`birthday <= 4.715e-09`) and `reconstruct_and_confirm_core` verifies full 64-bit `cv1.w[0..1] == (rc.A0, rc.B0)`, so single-draw winning sets satisfy `W_i cap W_j = empty` deterministically.
     2. *Whole-Subwindow `B_det_sw` Caps (`K_MACRO = 2^45`, `1` hitting `sw*` reserved on EVERY cap):* Because `g_mrg_k` is sorted ascending, each distinct draw triggers at most `1` adjacency hit per chunk -> `B_det_a27_sw = 4*9*3,072 = 110,592`, `B_det_a32_sw = B_det_a48_sw = 6*110,592 = 663,552`, and by 57-bit uniqueness `B_det_g1_sw = 65,536` exact. Under pairwise `H1` via Chebyshev with `C_rem = C - B_det_sw`: `R40_CAP_A27_MACRO = 634T` (`mu = 632.2T`, `<= 1.366e-09`), `R40_CAP_A32_MACRO = 19.82T` (`mu = 19.76T`, `<= 2.390e-08`), `R40_CAP_A48_MACRO = 320M` (`mu = 301.5M`, `<= 1.005e-06`), `R40_CAP_G1_MACRO = 1,200,000` (`mu = 589,824`, `<= 1.990e-06`). For the `2^34`-macro super-macro reconstruction guards `P2_SUP_RECON_*` (`f12=5e18, e11=5e18, b10=1.5e19, e10=5e18, s3c=1e19, ch2=1e19, r5=3e18`), reserving `B_det_sw = 65,536 * B_det_outer` (`B_det_s3c_sw = 8.60e16`, `B_det_r5_sw = 5.21e15`) and declaring fixed-bank mean upper bounds `bar_w_f12<=50, bar_w_s3<=100, bar_w_r5<=30` in `H7`, independent-subwindow Round-86 convexity Chernoff gives `exp(-159.4)` (S3) and `exp(-798.9)` (R5), sum `<= 5.81e-70`.
     3. *Recovery & Quantile-Merge Peeling:* 3-wise `H1` 3rd factorial-moment Markov for 20-bit 3-slot draw overwrite: `C(16383,3)*2^-60 = 6.356e-07`; 2-wise `H1` 2nd factorial-moment Markov for 27-bit 2-slot chunk shadowing: `C(4095,2)*2^-54 = 4.653e-10`; 12-wise within-batch `H1` 12th-moment Markov (`mu_12 < 10395*v^6`) + independent-core Bernstein (`H10`) for `C=9, W_d=3,072, pad >= 617.8` quantile merge: `<= 8.730e-06`. Combined `eps_dyn = 1.239e-05` (`dyn_peel = 4.556e-06`), `shd_peel = 3.146e-10`, `d_TV_H10 = tv_lecam [9.210e-13] + bday57 [4.715e-09] + P(Pois>36864) [1.000e-06] = 1.005e-06`, total peeled loss **`5.561e-06`** (unpeeled `1.339e-05`) **`<< EPS_CAP_TOTAL = 5.00e-5`**.

4. **Unified Sensitivity & Re-Pricing Table (Paid `+1.500000 b` `H4` + `+0.1742 b` Fixed Cushion = `+1.6742 b` Above EB99; Phase-2 Cushion `+0.1742 b` / `-11.37%`):**

| Perturbed Heuristic & Shift | Fixed-Bound `bonf10_beta16_1f` (`>= 0.39`?) | Re-Priced (Single-Phase) | Re-Priced (Whole) |
|---|---:|---:|---:|
| `H4 / H10` (extra `+0.00 b` beyond paid `+1.50 b`, `H4_eff=95.12 b`) | `0.427500` (PASS) | `108.9576 b` (P1) | `108.9576 b` |
| `H4 / H10` (extra `+0.10 b` beyond paid `+1.50 b`, `H4_eff=95.22 b`) | `0.405711` (PASS) | `108.9576 b` (P1) | `108.9576 b` |
| `H4 / H10` (extra `+0.15 b` beyond paid `+1.50 b`, `H4_eff=95.27 b`) | `0.395082` (PASS) | `108.9576 b` (P1) | `108.9576 b` |
| `H4 / H10` (extra `+0.20 b` beyond paid `+1.50 b`, `H4_eff=95.32 b`) | `0.384634` (**BELOW 0.39**) | `108.9690 b` (P1) | `108.9834 b` |
| `H4 / H10` (extra `+0.30 b` beyond paid `+1.50 b`, `H4_eff=95.42 b`) | `0.364295` (**BELOW 0.39**) | `109.0142 b` (P1) | `109.0834 b` |
| `H4 / H10` (extra `+0.50 b` beyond paid `+1.50 b`, `H4_eff=95.62 b`) | `0.325896` (**BELOW 0.39**) | `109.1098 b` (P1) | `109.2834 b` |
| `H4 / H10` (extra `+1.00 b` beyond paid `+1.50 b`, `H4_eff=96.12 b`) | `0.243346` (**BELOW 0.39**) | `109.3789 b` (P1) | `109.7834 b` |
| `H1/H2/H3/H5/H9` (`+0.1000 b`, `-6.70%`) | `0.405711` (PASS) | `108.9576 b` (P2) | `108.9576 b` |
| `H1/H2/H3/H5/H9` (`+0.1500 b`, `-9.87%`) | `0.395082` (PASS) | `108.9576 b` (P2) | `108.9576 b` |
| `H1/H2/H3/H5/H9` (`+0.2000 b`, `-12.94%`) | `0.384634` (**BELOW 0.39**) | `108.9721 b` (P2) | `108.9834 b` |
| `H1/H2/H3/H5/H9` (`+0.3000 b`, `-18.77%`) | `0.364295` (**BELOW 0.39**) | `109.0295 b` (P2) | `109.0834 b` |
| `H1/H2/H3/H5/H9` (`+0.5000 b`, `-29.29%`) | `0.325897` (**BELOW 0.39**) | `109.1493 b` (P2) | `109.2834 b` |
| `H1/H2/H3/H5/H9` (`+1.0000 b`, `-50.00%`) | `0.243347` (**BELOW 0.39**) | `109.4770 b` (P2) | `109.7834 b` |
| `H6` (Strat10 / U2_10 / 1-knot OS1) | `Strat=0.409623, U2=0.413739, OS1=0.390735` (all PASS) | `108.9576 b` | `108.9576 b` |
| `H7 / H8` (`10x` cap loss `5e-4` vs `5e-5`; whole-unit `B_det` tail `5.56e-06`) | `0.427050` (PASS; `<0.39` above `0.037550`) | `108.9576 b` | `108.9576 b` |
| `H9` (pinned `W[15]` `R_c=1`, `-4.1108 b`) | `<0.39` (**BELOW 0.39**) | `112.1321 b` (P2) | `113.0684 b` |
| `H11` (drop EVERY organizer script) | `0.427500` (PASS, `0.000000 b` shift) | `108.9576 b` | `108.9576 b` |

Raw verbatim `288`-core participant-run archival `R40-SUPER-7 + 25b-CG + 2q-SG` exact FIPS-180-4 panel (`N_0=524288, B=(2048,32,16), denom=549755813888`, `SHA-256 92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0`):
```json
{"i":0,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":190310,"rng":"0xbe5d8bdfa9a07c15","R2":17.24975833,"st3":113488,"r40":1729,"f25":214,"e1":1535,"e0":194}
{"i":1,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":421940,"rng":"0x5c95059928eaf82a","R2":17.20405224,"st3":112297,"r40":1753,"f25":230,"e1":1532,"e0":221}
{"i":2,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":723492,"rng":"0xfacc7f52a835743f","R2":16.4766858,"st3":110885,"r40":1772,"f25":209,"e1":1535,"e0":237}
{"i":3,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":741345,"rng":"0x9903f90c277ff054","R2":17.08155777,"st3":117802,"r40":1856,"f25":202,"e1":1555,"e0":301}
{"i":4,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":754498,"rng":"0x373b72c5a6ca6c69","R2":17.63691604,"st3":116718,"r40":1910,"f25":242,"e1":1690,"e0":220}
{"i":5,"c":"U0","sh":0,"seed":"0x2026122640150001","tid":999730,"rng":"0xd572ec7f2614e87e","R2":16.39174953,"st3":110659,"r40":1646,"f25":210,"e1":1418,"e0":228}
{"i":6,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":124922,"rng":"0x73aa6638a55f6493","R2":18.14094066,"st3":115104,"r40":1830,"f25":217,"e1":1570,"e0":260}
{"i":7,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":152223,"rng":"0x11e1dff224a9e0a8","R2":16.55147175,"st3":113878,"r40":1733,"f25":218,"e1":1483,"e0":250}
{"i":8,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":215135,"rng":"0xb01959aba3f45cbd","R2":18.45351957,"st3":115862,"r40":1765,"f25":217,"e1":1512,"e0":253}
{"i":9,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":722071,"rng":"0x4e50d365233ed8d2","R2":18.21056266,"st3":113404,"r40":1809,"f25":238,"e1":1563,"e0":246}
{"i":10,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":910782,"rng":"0xec884d1ea28954e7","R2":18.21997317,"st3":121340,"r40":1880,"f25":252,"e1":1637,"e0":243}
{"i":11,"c":"U0","sh":1,"seed":"0x2026122740150001","tid":1443612,"rng":"0x8abfc6d821d3d0fc","R2":17.57088463,"st3":116612,"r40":1816,"f25":266,"e1":1582,"e0":234}
{"i":12,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":86550,"rng":"0x28f74091a11e4d11","R2":16.68569484,"st3":117024,"r40":1790,"f25":216,"e1":1561,"e0":229}
{"i":13,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":140534,"rng":"0xc72eba4b2068c926","R2":16.41660748,"st3":114893,"r40":1766,"f25":226,"e1":1513,"e0":253}
{"i":14,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":148281,"rng":"0x656634049fb3453b","R2":16.77615017,"st3":118793,"r40":1847,"f25":253,"e1":1630,"e0":217}
{"i":15,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":526973,"rng":"0x039dadbe1efdc150","R2":17.39654356,"st3":111925,"r40":1737,"f25":226,"e1":1530,"e0":207}
{"i":16,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":605567,"rng":"0xa1d527779e483d65","R2":17.08911379,"st3":122049,"r40":1948,"f25":240,"e1":1696,"e0":252}
{"i":17,"c":"U0","sh":2,"seed":"0x2026122840150001","tid":1082086,"rng":"0x400ca1311d92b97a","R2":17.87886679,"st3":114829,"r40":1771,"f25":241,"e1":1557,"e0":214}
{"i":18,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":22973,"rng":"0xde441aea9cdd358f","R2":17.39961135,"st3":112918,"r40":1795,"f25":200,"e1":1522,"e0":273}
{"i":19,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":72775,"rng":"0x7c7b94a41c27b1a4","R2":18.37805792,"st3":118646,"r40":1819,"f25":214,"e1":1567,"e0":252}
{"i":20,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":75956,"rng":"0x1ab30e5d9b722db9","R2":17.63988518,"st3":118516,"r40":1870,"f25":243,"e1":1635,"e0":235}
{"i":21,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":112426,"rng":"0xb8ea88171abca9ce","R2":17.06526199,"st3":115988,"r40":1782,"f25":225,"e1":1528,"e0":254}
{"i":22,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":152701,"rng":"0x572201d09a0725e3","R2":16.56535571,"st3":116413,"r40":1852,"f25":214,"e1":1638,"e0":214}
{"i":23,"c":"U0","sh":3,"seed":"0x2026122940150001","tid":197820,"rng":"0xf5597b8a1951a1f8","R2":16.57261087,"st3":119410,"r40":1918,"f25":231,"e1":1693,"e0":225}
{"i":24,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":239597,"rng":"0x9390f543989c1e0d","R2":18.37563131,"st3":112897,"r40":1767,"f25":231,"e1":1536,"e0":231}
{"i":25,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":382919,"rng":"0x31c86efd17e69a22","R2":18.54896622,"st3":117441,"r40":1866,"f25":247,"e1":1616,"e0":250}
{"i":26,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":412845,"rng":"0xcfffe8b697311637","R2":16.77325008,"st3":119024,"r40":1862,"f25":222,"e1":1633,"e0":229}
{"i":27,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":423536,"rng":"0x6e376270167b924c","R2":17.19929766,"st3":114706,"r40":1785,"f25":202,"e1":1536,"e0":249}
{"i":28,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":424286,"rng":"0x0c6edc2995c60e61","R2":16.49583728,"st3":116799,"r40":1821,"f25":209,"e1":1581,"e0":240}
{"i":29,"c":"U0","sh":4,"seed":"0x2026122a40150001","tid":650308,"rng":"0xaaa655e315108a76","R2":18.45048138,"st3":115046,"r40":1781,"f25":201,"e1":1520,"e0":261}
{"i":30,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":15954,"rng":"0x48ddcf9c945b068b","R2":17.36955492,"st3":111854,"r40":1831,"f25":231,"e1":1577,"e0":254}
{"i":31,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":107936,"rng":"0xe715495613a582a0","R2":16.53404159,"st3":112480,"r40":1696,"f25":238,"e1":1435,"e0":261}
{"i":32,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":438994,"rng":"0x854cc30f92effeb5","R2":17.55494397,"st3":113750,"r40":1818,"f25":215,"e1":1596,"e0":222}
{"i":33,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":598633,"rng":"0x23843cc9123a7aca","R2":18.25745739,"st3":117773,"r40":1822,"f25":246,"e1":1572,"e0":250}
{"i":34,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":724618,"rng":"0xc1bbb6829184f6df","R2":17.45164536,"st3":112185,"r40":1662,"f25":197,"e1":1488,"e0":174}
{"i":35,"c":"U0","sh":5,"seed":"0x2026122b40150001","tid":730768,"rng":"0x5ff3303c10cf72f4","R2":17.55062342,"st3":115667,"r40":1815,"f25":210,"e1":1595,"e0":220}
{"i":36,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":169488,"rng":"0xfe2aa9f59019ef09","R2":16.47703598,"st3":114274,"r40":1823,"f25":216,"e1":1613,"e0":210}
{"i":37,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":189912,"rng":"0x9c6223af0f646b1e","R2":17.17518446,"st3":113263,"r40":1705,"f25":217,"e1":1485,"e0":220}
{"i":38,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":687084,"rng":"0x3a999d688eaee733","R2":18.49530461,"st3":111173,"r40":1768,"f25":200,"e1":1517,"e0":251}
{"i":39,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":856159,"rng":"0xd8d117220df96348","R2":16.64462003,"st3":113656,"r40":1878,"f25":233,"e1":1621,"e0":257}
{"i":40,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1088228,"rng":"0x770890db8d43df5d","R2":17.26850537,"st3":116426,"r40":1809,"f25":218,"e1":1496,"e0":313}
{"i":41,"c":"U0","sh":6,"seed":"0x2026122c40150001","tid":1131253,"rng":"0x15400a950c8e5b72","R2":16.88268426,"st3":121442,"r40":1841,"f25":206,"e1":1601,"e0":240}
{"i":42,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":389867,"rng":"0xb377844e8bd8d787","R2":17.15605271,"st3":122305,"r40":1895,"f25":241,"e1":1629,"e0":266}
{"i":43,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":493255,"rng":"0x51aefe080b23539c","R2":17.2150509,"st3":117169,"r40":1793,"f25":228,"e1":1511,"e0":282}
{"i":44,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":746359,"rng":"0xefe677c18a6dcfb1","R2":16.56130642,"st3":115591,"r40":1820,"f25":221,"e1":1570,"e0":250}
{"i":45,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":808228,"rng":"0x8e1df17b09b84bc6","R2":17.97979798,"st3":118756,"r40":1885,"f25":247,"e1":1622,"e0":263}
{"i":46,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":975623,"rng":"0x2c556b348902c7db","R2":17.6509233,"st3":115282,"r40":1816,"f25":212,"e1":1585,"e0":231}
{"i":47,"c":"U0","sh":7,"seed":"0x2026122d40150001","tid":996353,"rng":"0xca8ce4ee084d43f0","R2":18.50201231,"st3":113799,"r40":1735,"f25":215,"e1":1461,"e0":274}
{"i":48,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":352042,"rng":"0x68c45ea78797c005","R2":18.25539575,"st3":112171,"r40":1796,"f25":209,"e1":1547,"e0":249}
{"i":49,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":508266,"rng":"0x06fbd86106e23c1a","R2":17.52600221,"st3":115250,"r40":1791,"f25":234,"e1":1551,"e0":240}
{"i":50,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":774341,"rng":"0xa533521a862cb82f","R2":16.92638297,"st3":117605,"r40":1848,"f25":237,"e1":1606,"e0":242}
{"i":51,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":844582,"rng":"0x436acbd405773444","R2":16.75511955,"st3":113853,"r40":1778,"f25":227,"e1":1565,"e0":213}
{"i":52,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1012895,"rng":"0xe1a2458d84c1b059","R2":17.55263573,"st3":113233,"r40":1728,"f25":231,"e1":1507,"e0":221}
{"i":53,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1653009,"rng":"0x7fd9bf47040c2c6e","R2":16.80734099,"st3":115608,"r40":1837,"f25":241,"e1":1609,"e0":228}
{"i":54,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1759529,"rng":"0x1e1139008356a883","R2":17.42676768,"st3":120983,"r40":1855,"f25":227,"e1":1599,"e0":256}
{"i":55,"c":"U0","sh":8,"seed":"0x2026122e40150001","tid":1891729,"rng":"0xbc48b2ba02a12498","R2":16.7905816,"st3":114559,"r40":1818,"f25":220,"e1":1605,"e0":213}
{"i":56,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":97272,"rng":"0x5a802c7381eba0ad","R2":16.78866793,"st3":117474,"r40":1889,"f25":259,"e1":1670,"e0":219}
{"i":57,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":123663,"rng":"0xf8b7a62d01361cc2","R2":17.89575442,"st3":112379,"r40":1753,"f25":220,"e1":1529,"e0":224}
{"i":58,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":174720,"rng":"0x96ef1fe6808098d7","R2":16.77516868,"st3":116359,"r40":1832,"f25":228,"e1":1569,"e0":263}
{"i":59,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":224482,"rng":"0x3526999fffcb14ec","R2":17.1297891,"st3":117856,"r40":1756,"f25":204,"e1":1525,"e0":231}
{"i":60,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":271407,"rng":"0xd35e13597f159101","R2":18.24092487,"st3":112011,"r40":1753,"f25":256,"e1":1494,"e0":259}
{"i":61,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":535053,"rng":"0x71958d12fe600d16","R2":18.03527462,"st3":117298,"r40":1853,"f25":232,"e1":1600,"e0":253}
{"i":62,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":597182,"rng":"0x0fcd06cc7daa892b","R2":16.76907749,"st3":118868,"r40":1884,"f25":211,"e1":1676,"e0":208}
{"i":63,"c":"U0","sh":9,"seed":"0x2026122f40150001","tid":1048769,"rng":"0xae048085fcf50540","R2":17.58250473,"st3":120324,"r40":1813,"f25":205,"e1":1595,"e0":218}
{"i":64,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":49238,"rng":"0x4c3bfa3f7c3f8155","R2":17.78665562,"st3":114871,"r40":1810,"f25":199,"e1":1581,"e0":229}
{"i":65,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":239985,"rng":"0xea7373f8fb89fd6a","R2":17.42299953,"st3":112032,"r40":1713,"f25":229,"e1":1486,"e0":227}
{"i":66,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":250801,"rng":"0x88aaedb27ad4797f","R2":16.6971078,"st3":113336,"r40":1745,"f25":222,"e1":1563,"e0":182}
{"i":67,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":453251,"rng":"0x26e2676bfa1ef594","R2":16.70225694,"st3":114344,"r40":1724,"f25":226,"e1":1525,"e0":199}
{"i":68,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":696767,"rng":"0xc519e125796971a9","R2":17.74706045,"st3":114514,"r40":1803,"f25":230,"e1":1556,"e0":247}
{"i":69,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":759608,"rng":"0x63515adef8b3edbe","R2":18.56283539,"st3":113466,"r40":1749,"f25":215,"e1":1521,"e0":228}
{"i":70,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1081166,"rng":"0x0188d49877fe69d3","R2":17.55898832,"st3":118468,"r40":1843,"f25":242,"e1":1595,"e0":248}
{"i":71,"c":"U0","sh":10,"seed":"0x2026123040150001","tid":1108464,"rng":"0x9fc04e51f748e5e8","R2":17.38379893,"st3":114762,"r40":1804,"f25":219,"e1":1536,"e0":268}
{"i":72,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":136511,"rng":"0x3df7c80b769361fd","R2":17.84811001,"st3":116327,"r40":1832,"f25":229,"e1":1587,"e0":245}
{"i":73,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":228756,"rng":"0xdc2f41c4f5ddde12","R2":17.85247001,"st3":111926,"r40":1707,"f25":212,"e1":1490,"e0":217}
{"i":74,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":324712,"rng":"0x7a66bb7e75285a27","R2":17.31723485,"st3":111823,"r40":1743,"f25":218,"e1":1470,"e0":273}
{"i":75,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":721316,"rng":"0x189e3537f472d63c","R2":16.93783539,"st3":114560,"r40":1694,"f25":229,"e1":1461,"e0":233}
{"i":76,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":793711,"rng":"0xb6d5aef173bd5251","R2":16.9751815,"st3":114988,"r40":1758,"f25":191,"e1":1564,"e0":194}
{"i":77,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1042008,"rng":"0x550d28aaf307ce66","R2":16.57226562,"st3":116664,"r40":1839,"f25":240,"e1":1587,"e0":252}
{"i":78,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1112329,"rng":"0xf344a26472524a7b","R2":16.70374152,"st3":111469,"r40":1771,"f25":202,"e1":1565,"e0":206}
{"i":79,"c":"U0","sh":11,"seed":"0x2026123140150001","tid":1216343,"rng":"0x917c1c1df19cc690","R2":17.08057134,"st3":114597,"r40":1841,"f25":230,"e1":1596,"e0":245}
{"i":80,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":111123,"rng":"0x2fb395d770e742a5","R2":17.85511364,"st3":114569,"r40":1788,"f25":218,"e1":1511,"e0":277}
{"i":81,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":248913,"rng":"0xcdeb0f90f031beba","R2":17.27943497,"st3":116488,"r40":1843,"f25":218,"e1":1583,"e0":260}
{"i":82,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":271768,"rng":"0x6c22894a6f7c3acf","R2":17.6470565,"st3":114542,"r40":1758,"f25":204,"e1":1506,"e0":252}
{"i":83,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":336048,"rng":"0x0a5a0303eec6b6e4","R2":16.60683988,"st3":117647,"r40":1871,"f25":245,"e1":1631,"e0":240}
{"i":84,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":422433,"rng":"0xa8917cbd6e1132f9","R2":18.03870739,"st3":116678,"r40":1794,"f25":253,"e1":1572,"e0":222}
{"i":85,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":737203,"rng":"0x46c8f676ed5baf0e","R2":17.63315775,"st3":111802,"r40":1723,"f25":216,"e1":1454,"e0":269}
{"i":86,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":959178,"rng":"0xe50070306ca62b23","R2":16.44156408,"st3":111455,"r40":1743,"f25":203,"e1":1531,"e0":212}
{"i":87,"c":"U0","sh":12,"seed":"0x2026123240150001","tid":1135214,"rng":"0x8337e9e9ebf0a738","R2":17.14804293,"st3":119011,"r40":1908,"f25":251,"e1":1695,"e0":213}
{"i":88,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":688261,"rng":"0x216f63a36b3b234d","R2":16.90198864,"st3":110598,"r40":1783,"f25":207,"e1":1571,"e0":212}
{"i":89,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":721060,"rng":"0xbfa6dd5cea859f62","R2":17.56019176,"st3":111982,"r40":1790,"f25":241,"e1":1592,"e0":198}
{"i":90,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1083700,"rng":"0x5dde571669d01b77","R2":16.96816801,"st3":113791,"r40":1746,"f25":226,"e1":1540,"e0":206}
{"i":91,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1250938,"rng":"0xfc15d0cfe91a978c","R2":16.40928819,"st3":117164,"r40":1864,"f25":209,"e1":1575,"e0":289}
{"i":92,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1270458,"rng":"0x9a4d4a89686513a1","R2":17.65916982,"st3":118201,"r40":1844,"f25":237,"e1":1636,"e0":208}
{"i":93,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1465476,"rng":"0x3884c442e7af8fb6","R2":17.16366793,"st3":120384,"r40":1896,"f25":208,"e1":1682,"e0":214}
{"i":94,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1483529,"rng":"0xd6bc3dfc66fa0bcb","R2":17.52833018,"st3":118505,"r40":1861,"f25":219,"e1":1624,"e0":237}
{"i":95,"c":"U0","sh":13,"seed":"0x2026123340150001","tid":1576894,"rng":"0x74f3b7b5e64487e0","R2":17.43607955,"st3":118756,"r40":1969,"f25":245,"e1":1689,"e0":280}
{"i":96,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":1525176,"rng":"0x132b316f658f03f5","R2":17.75508996,"st3":114274,"r40":1742,"f25":224,"e1":1522,"e0":220}
{"i":97,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":5232713,"rng":"0xb162ab28e4d9800a","R2":17.27722538,"st3":115955,"r40":1850,"f25":229,"e1":1615,"e0":235}
{"i":98,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6629322,"rng":"0x4f9a24e26423fc1f","R2":17.88289141,"st3":115868,"r40":1799,"f25":213,"e1":1551,"e0":248}
{"i":99,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":6684006,"rng":"0xedd19e9be36e7834","R2":16.5323548,"st3":113613,"r40":1787,"f25":209,"e1":1553,"e0":234}
{"i":100,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":7625041,"rng":"0x8c09185562b8f449","R2":17.44547033,"st3":117620,"r40":1791,"f25":214,"e1":1529,"e0":262}
{"i":101,"c":"U1","sh":0,"seed":"0x2026132640150001","tid":10881582,"rng":"0x2a40920ee203705e","R2":18.33447759,"st3":112930,"r40":1772,"f25":219,"e1":1543,"e0":229}
{"i":102,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":2554878,"rng":"0xc8780bc8614dec73","R2":18.33309659,"st3":112357,"r40":1661,"f25":230,"e1":1468,"e0":193}
{"i":103,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":10115275,"rng":"0x66af8581e0986888","R2":17.54473445,"st3":120443,"r40":1824,"f25":220,"e1":1628,"e0":196}
{"i":104,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":11547439,"rng":"0x04e6ff3b5fe2e49d","R2":17.06094145,"st3":121886,"r40":1965,"f25":254,"e1":1692,"e0":273}
{"i":105,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":14652389,"rng":"0xa31e78f4df2d60b2","R2":17.55273438,"st3":118403,"r40":1850,"f25":209,"e1":1589,"e0":261}
{"i":106,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17547844,"rng":"0x4155f2ae5e77dcc7","R2":17.18141375,"st3":119205,"r40":1813,"f25":220,"e1":1585,"e0":228}
{"i":107,"c":"U1","sh":1,"seed":"0x2026132740150001","tid":17733147,"rng":"0xdf8d6c67ddc258dc","R2":17.74996054,"st3":111017,"r40":1710,"f25":200,"e1":1458,"e0":252}
{"i":108,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":745228,"rng":"0x7dc4e6215d0cd4f1","R2":16.56826073,"st3":116115,"r40":1884,"f25":254,"e1":1617,"e0":267}
{"i":109,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":5799159,"rng":"0x1bfc5fdadc575106","R2":17.71060211,"st3":118585,"r40":1873,"f25":241,"e1":1632,"e0":241}
{"i":110,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":6408036,"rng":"0xba33d9945ba1cd1b","R2":17.17725103,"st3":115371,"r40":1829,"f25":226,"e1":1635,"e0":194}
{"i":111,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7244300,"rng":"0x586b534ddaec4930","R2":16.54710188,"st3":116900,"r40":1890,"f25":212,"e1":1674,"e0":216}
{"i":112,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":7931013,"rng":"0xf6a2cd075a36c545","R2":17.43150253,"st3":112712,"r40":1776,"f25":229,"e1":1493,"e0":283}
{"i":113,"c":"U1","sh":2,"seed":"0x2026132840150001","tid":8189023,"rng":"0x94da46c0d981415a","R2":16.93001795,"st3":115369,"r40":1860,"f25":227,"e1":1590,"e0":270}
{"i":114,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":5881459,"rng":"0x3311c07a58cbbd6f","R2":17.30977746,"st3":115102,"r40":1802,"f25":240,"e1":1616,"e0":186}
{"i":115,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7121371,"rng":"0xd1493a33d8163984","R2":17.66224747,"st3":116887,"r40":1781,"f25":213,"e1":1590,"e0":191}
{"i":116,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":7993705,"rng":"0x6f80b3ed5760b599","R2":17.74593592,"st3":115794,"r40":1822,"f25":244,"e1":1590,"e0":232}
{"i":117,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":9294986,"rng":"0x0db82da6d6ab31ae","R2":17.45111269,"st3":115692,"r40":1826,"f25":226,"e1":1562,"e0":264}
{"i":118,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10258220,"rng":"0xabefa76055f5adc3","R2":16.85603101,"st3":117823,"r40":1897,"f25":230,"e1":1634,"e0":263}
{"i":119,"c":"U1","sh":3,"seed":"0x2026132940150001","tid":10557132,"rng":"0x4a272119d54029d8","R2":17.32307449,"st3":113002,"r40":1791,"f25":216,"e1":1552,"e0":239}
{"i":120,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":2017439,"rng":"0xe85e9ad3548aa5ed","R2":17.57008562,"st3":121876,"r40":1920,"f25":261,"e1":1662,"e0":258}
{"i":121,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":3291778,"rng":"0x8696148cd3d52202","R2":18.00461648,"st3":124731,"r40":1919,"f25":250,"e1":1656,"e0":263}
{"i":122,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9088254,"rng":"0x24cd8e46531f9e17","R2":16.72837753,"st3":112294,"r40":1716,"f25":248,"e1":1492,"e0":224}
{"i":123,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":9825883,"rng":"0xc30507ffd26a1a2c","R2":17.31987847,"st3":114313,"r40":1821,"f25":219,"e1":1614,"e0":207}
{"i":124,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13081240,"rng":"0x613c81b951b49641","R2":17.82709912,"st3":121364,"r40":1941,"f25":265,"e1":1660,"e0":281}
{"i":125,"c":"U1","sh":4,"seed":"0x2026132a40150001","tid":13243637,"rng":"0xff73fb72d0ff1256","R2":17.56668245,"st3":113228,"r40":1699,"f25":227,"e1":1427,"e0":272}
{"i":126,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":158819,"rng":"0x9dab752c50498e6b","R2":17.671875,"st3":116306,"r40":1828,"f25":244,"e1":1567,"e0":261}
{"i":127,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":3320296,"rng":"0x3be2eee5cf940a80","R2":18.57357757,"st3":113862,"r40":1763,"f25":237,"e1":1530,"e0":233}
{"i":128,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":5759665,"rng":"0xda1a689f4ede8695","R2":16.52148438,"st3":117513,"r40":1833,"f25":225,"e1":1541,"e0":292}
{"i":129,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6758549,"rng":"0x7851e258ce2902aa","R2":17.34098801,"st3":116635,"r40":1859,"f25":215,"e1":1614,"e0":245}
{"i":130,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":6978382,"rng":"0x16895c124d737ebf","R2":17.14468908,"st3":119390,"r40":1863,"f25":247,"e1":1645,"e0":218}
{"i":131,"c":"U1","sh":5,"seed":"0x2026132b40150001","tid":7252077,"rng":"0xb4c0d5cbccbdfad4","R2":16.75458688,"st3":121261,"r40":1895,"f25":248,"e1":1681,"e0":214}
{"i":132,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":187376,"rng":"0x52f84f854c0876e9","R2":16.38421323,"st3":115261,"r40":1881,"f25":233,"e1":1645,"e0":236}
{"i":133,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3057772,"rng":"0xf12fc93ecb52f2fe","R2":17.16429924,"st3":110652,"r40":1763,"f25":233,"e1":1534,"e0":229}
{"i":134,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":3536608,"rng":"0x8f6742f84a9d6f13","R2":16.87343158,"st3":120364,"r40":1874,"f25":242,"e1":1666,"e0":208}
{"i":135,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":6322083,"rng":"0x2d9ebcb1c9e7eb28","R2":17.19883898,"st3":114190,"r40":1772,"f25":201,"e1":1575,"e0":197}
{"i":136,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":9500176,"rng":"0xcbd6366b4932673d","R2":17.05255189,"st3":113146,"r40":1717,"f25":217,"e1":1501,"e0":216}
{"i":137,"c":"U1","sh":6,"seed":"0x2026132c40150001","tid":10126984,"rng":"0x6a0db024c87ce352","R2":17.16962595,"st3":113992,"r40":1870,"f25":243,"e1":1622,"e0":248}
{"i":138,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":774752,"rng":"0x084529de47c75f67","R2":17.26919586,"st3":120029,"r40":1885,"f25":248,"e1":1610,"e0":275}
{"i":139,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":1783715,"rng":"0xa67ca397c711db7c","R2":17.17936198,"st3":112085,"r40":1793,"f25":251,"e1":1570,"e0":223}
{"i":140,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":3851069,"rng":"0x44b41d51465c5791","R2":17.42576152,"st3":115359,"r40":1808,"f25":234,"e1":1562,"e0":246}
{"i":141,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":6870340,"rng":"0xe2eb970ac5a6d3a6","R2":16.71575126,"st3":115949,"r40":1779,"f25":217,"e1":1572,"e0":207}
{"i":142,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":8401173,"rng":"0x812310c444f14fbb","R2":17.11831203,"st3":114477,"r40":1797,"f25":239,"e1":1555,"e0":242}
{"i":143,"c":"U1","sh":7,"seed":"0x2026132d40150001","tid":9066414,"rng":"0x1f5a8a7dc43bcbd0","R2":16.76198509,"st3":115047,"r40":1747,"f25":219,"e1":1520,"e0":227}
{"i":144,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":388897,"rng":"0xbd920437438647e5","R2":16.53040661,"st3":114898,"r40":1767,"f25":218,"e1":1564,"e0":203}
{"i":145,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1198719,"rng":"0x5bc97df0c2d0c3fa","R2":16.52985421,"st3":116884,"r40":1833,"f25":256,"e1":1622,"e0":211}
{"i":146,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":1769703,"rng":"0xfa00f7aa421b400f","R2":16.42741872,"st3":116099,"r40":1889,"f25":253,"e1":1633,"e0":256}
{"i":147,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":4137374,"rng":"0x98387163c165bc24","R2":16.73812342,"st3":115629,"r40":1758,"f25":217,"e1":1539,"e0":219}
{"i":148,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":5570685,"rng":"0x366feb1d40b03839","R2":16.85521721,"st3":115354,"r40":1751,"f25":201,"e1":1533,"e0":218}
{"i":149,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":8959105,"rng":"0xd4a764d6bffab44e","R2":18.58558239,"st3":118108,"r40":1849,"f25":235,"e1":1532,"e0":317}
{"i":150,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":9258625,"rng":"0x72dede903f453063","R2":17.62819602,"st3":116834,"r40":1761,"f25":227,"e1":1544,"e0":217}
{"i":151,"c":"U1","sh":8,"seed":"0x2026132e40150001","tid":11794060,"rng":"0x11165849be8fac78","R2":17.20507812,"st3":114230,"r40":1767,"f25":226,"e1":1573,"e0":194}
{"i":152,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":705692,"rng":"0xaf4dd2033dda288d","R2":17.64026989,"st3":117442,"r40":1742,"f25":210,"e1":1524,"e0":218}
{"i":153,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":995435,"rng":"0x4d854bbcbd24a4a2","R2":17.71534683,"st3":118571,"r40":1843,"f25":235,"e1":1603,"e0":240}
{"i":154,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":1984726,"rng":"0xebbcc5763c6f20b7","R2":16.53553109,"st3":116251,"r40":1800,"f25":231,"e1":1580,"e0":220}
{"i":155,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2188629,"rng":"0x89f43f2fbbb99ccc","R2":16.85547861,"st3":118105,"r40":1823,"f25":232,"e1":1586,"e0":237}
{"i":156,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":2998417,"rng":"0x282bb8e93b0418e1","R2":17.21279198,"st3":118145,"r40":1817,"f25":226,"e1":1587,"e0":230}
{"i":157,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3218052,"rng":"0xc66332a2ba4e94f6","R2":16.62721946,"st3":111109,"r40":1696,"f25":215,"e1":1425,"e0":271}
{"i":158,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":3265234,"rng":"0x649aac5c3999110b","R2":16.96217053,"st3":112754,"r40":1747,"f25":214,"e1":1542,"e0":205}
{"i":159,"c":"U1","sh":9,"seed":"0x2026132f40150001","tid":4044284,"rng":"0x02d22615b8e38d20","R2":17.97624684,"st3":113761,"r40":1795,"f25":235,"e1":1527,"e0":268}
{"i":160,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":1843799,"rng":"0xa1099fcf382e0935","R2":16.59652679,"st3":113669,"r40":1753,"f25":242,"e1":1538,"e0":215}
{"i":161,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5887138,"rng":"0x3f411988b778854a","R2":17.60392992,"st3":122581,"r40":1921,"f25":270,"e1":1675,"e0":246}
{"i":162,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":5952710,"rng":"0xdd78934236c3015f","R2":16.38121942,"st3":119279,"r40":1881,"f25":230,"e1":1645,"e0":236}
{"i":163,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8133203,"rng":"0x7bb00cfbb60d7d74","R2":18.4749053,"st3":116358,"r40":1838,"f25":212,"e1":1586,"e0":252}
{"i":164,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":8474575,"rng":"0x19e786b53557f989","R2":17.18183791,"st3":114208,"r40":1756,"f25":211,"e1":1534,"e0":222}
{"i":165,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14122855,"rng":"0xb81f006eb4a2759e","R2":16.61886443,"st3":114980,"r40":1742,"f25":204,"e1":1536,"e0":206}
{"i":166,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":14437967,"rng":"0x56567a2833ecf1b3","R2":16.76274463,"st3":112939,"r40":1750,"f25":195,"e1":1518,"e0":232}
{"i":167,"c":"U1","sh":10,"seed":"0x2026133040150001","tid":18221994,"rng":"0xf48df3e1b3376dc8","R2":16.68862453,"st3":116844,"r40":1852,"f25":232,"e1":1644,"e0":208}
{"i":168,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":1645738,"rng":"0x92c56d9b3281e9dd","R2":17.34147629,"st3":115737,"r40":1842,"f25":234,"e1":1621,"e0":221}
{"i":169,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2066317,"rng":"0x30fce754b1cc65f2","R2":16.79545455,"st3":114009,"r40":1752,"f25":203,"e1":1488,"e0":264}
{"i":170,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":2340429,"rng":"0xcf34610e3116e207","R2":17.36191998,"st3":115455,"r40":1737,"f25":235,"e1":1515,"e0":222}
{"i":171,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6074118,"rng":"0x6d6bdac7b0615e1c","R2":17.01608862,"st3":114814,"r40":1798,"f25":232,"e1":1560,"e0":238}
{"i":172,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6744856,"rng":"0x0ba354812fabda31","R2":17.54845328,"st3":114160,"r40":1901,"f25":216,"e1":1655,"e0":246}
{"i":173,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":6896483,"rng":"0xa9dace3aaef65646","R2":16.50422684,"st3":117272,"r40":1818,"f25":240,"e1":1605,"e0":213}
{"i":174,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7346917,"rng":"0x481247f42e40d25b","R2":17.44191919,"st3":115224,"r40":1824,"f25":204,"e1":1547,"e0":277}
{"i":175,"c":"U1","sh":11,"seed":"0x2026133140150001","tid":7583379,"rng":"0xe649c1adad8b4e70","R2":16.98855252,"st3":116086,"r40":1923,"f25":256,"e1":1681,"e0":242}
{"i":176,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":680313,"rng":"0x84813b672cd5ca85","R2":17.2823548,"st3":110404,"r40":1663,"f25":199,"e1":1434,"e0":229}
{"i":177,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5194173,"rng":"0x22b8b520ac20469a","R2":17.21154908,"st3":115453,"r40":1820,"f25":223,"e1":1552,"e0":268}
{"i":178,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":5323171,"rng":"0xc0f02eda2b6ac2af","R2":17.51008128,"st3":111609,"r40":1774,"f25":211,"e1":1536,"e0":238}
{"i":179,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":6520788,"rng":"0x5f27a893aab53ec4","R2":16.39059541,"st3":112290,"r40":1800,"f25":236,"e1":1542,"e0":258}
{"i":180,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":8417420,"rng":"0xfd5f224d29ffbad9","R2":17.3049637,"st3":118783,"r40":1818,"f25":219,"e1":1602,"e0":216}
{"i":181,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15132880,"rng":"0x9b969c06a94a36ee","R2":17.02469026,"st3":117070,"r40":1822,"f25":236,"e1":1621,"e0":201}
{"i":182,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15207507,"rng":"0x39ce15c02894b303","R2":17.13681739,"st3":113363,"r40":1757,"f25":248,"e1":1542,"e0":215}
{"i":183,"c":"U1","sh":12,"seed":"0x2026133240150001","tid":15440621,"rng":"0xd8058f79a7df2f18","R2":16.49843158,"st3":120392,"r40":1872,"f25":211,"e1":1653,"e0":219}
{"i":184,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":1679336,"rng":"0x763d09332729ab2d","R2":17.40447443,"st3":120990,"r40":1948,"f25":255,"e1":1676,"e0":272}
{"i":185,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":4143772,"rng":"0x147482eca6742742","R2":17.81640625,"st3":120437,"r40":1884,"f25":231,"e1":1679,"e0":205}
{"i":186,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":6395256,"rng":"0xb2abfca625bea357","R2":17.91456558,"st3":116794,"r40":1852,"f25":254,"e1":1648,"e0":204}
{"i":187,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9743679,"rng":"0x50e3765fa5091f6c","R2":17.75003946,"st3":113780,"r40":1759,"f25":208,"e1":1491,"e0":268}
{"i":188,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":9867253,"rng":"0xef1af01924539b81","R2":17.65660511,"st3":111067,"r40":1706,"f25":221,"e1":1493,"e0":213}
{"i":189,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":12301028,"rng":"0x8d5269d2a39e1796","R2":17.89356455,"st3":117594,"r40":1788,"f25":238,"e1":1581,"e0":207}
{"i":190,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":14353166,"rng":"0x2b89e38c22e893ab","R2":16.76859414,"st3":113018,"r40":1782,"f25":220,"e1":1566,"e0":216}
{"i":191,"c":"U1","sh":13,"seed":"0x2026133340150001","tid":19826217,"rng":"0xc9c15d45a2330fc0","R2":17.51519097,"st3":113888,"r40":1768,"f25":227,"e1":1489,"e0":279}
{"i":192,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":13201247,"rng":"0x67f8d6ff217d8bd5","R2":16.57813486,"st3":121491,"r40":1889,"f25":242,"e1":1624,"e0":265}
{"i":193,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":233684211,"rng":"0x063050b8a0c807ea","R2":17.35243056,"st3":113104,"r40":1738,"f25":219,"e1":1486,"e0":252}
{"i":194,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":821215111,"rng":"0xa467ca72201283ff","R2":17.87774227,"st3":112924,"r40":1742,"f25":233,"e1":1502,"e0":240}
{"i":195,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":839441718,"rng":"0x429f442b9f5d0014","R2":17.12429964,"st3":119664,"r40":1860,"f25":230,"e1":1651,"e0":209}
{"i":196,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":951928974,"rng":"0xe0d6bde51ea77c29","R2":16.4398477,"st3":116324,"r40":1890,"f25":238,"e1":1610,"e0":280}
{"i":197,"c":"U2","sh":0,"seed":"0x2026142640150001","tid":974276219,"rng":"0x7f0e379e9df1f83e","R2":17.43260732,"st3":119658,"r40":1845,"f25":226,"e1":1654,"e0":191}
{"i":198,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":16752646,"rng":"0x1d45b1581d3c7453","R2":16.73934659,"st3":122083,"r40":1868,"f25":235,"e1":1651,"e0":217}
{"i":199,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":60092664,"rng":"0xbb7d2b119c86f068","R2":17.14646465,"st3":117224,"r40":1856,"f25":224,"e1":1614,"e0":242}
{"i":200,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":77744217,"rng":"0x59b4a4cb1bd16c7d","R2":18.40494792,"st3":119858,"r40":1943,"f25":255,"e1":1679,"e0":264}
{"i":201,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":246314206,"rng":"0xf7ec1e849b1be892","R2":16.46952928,"st3":113630,"r40":1733,"f25":190,"e1":1502,"e0":231}
{"i":202,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":274251833,"rng":"0x9623983e1a6664a7","R2":16.9550584,"st3":114672,"r40":1770,"f25":224,"e1":1575,"e0":195}
{"i":203,"c":"U2","sh":1,"seed":"0x2026142740150001","tid":338806964,"rng":"0x345b11f799b0e0bc","R2":17.68608941,"st3":118472,"r40":1822,"f25":265,"e1":1578,"e0":244}
{"i":204,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":45001564,"rng":"0xd2928bb118fb5cd1","R2":17.81423611,"st3":116853,"r40":1789,"f25":267,"e1":1572,"e0":217}
{"i":205,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":62585668,"rng":"0x70ca056a9845d8e6","R2":17.04753591,"st3":115725,"r40":1732,"f25":196,"e1":1454,"e0":278}
{"i":206,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":129703996,"rng":"0x0f017f24179054fb","R2":16.37910354,"st3":111786,"r40":1764,"f25":199,"e1":1539,"e0":225}
{"i":207,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":188154171,"rng":"0xad38f8dd96dad110","R2":16.93982797,"st3":115535,"r40":1751,"f25":225,"e1":1546,"e0":205}
{"i":208,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":271776366,"rng":"0x4b70729716254d25","R2":18.48626894,"st3":121217,"r40":1860,"f25":224,"e1":1593,"e0":267}
{"i":209,"c":"U2","sh":2,"seed":"0x2026142840150001","tid":319187013,"rng":"0xe9a7ec50956fc93a","R2":18.54849274,"st3":114099,"r40":1797,"f25":218,"e1":1558,"e0":239}
{"i":210,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":95850976,"rng":"0x87df660a14ba454f","R2":17.06676136,"st3":115466,"r40":1843,"f25":214,"e1":1554,"e0":289}
{"i":211,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":149929734,"rng":"0x2616dfc39404c164","R2":17.48281645,"st3":120104,"r40":1853,"f25":238,"e1":1619,"e0":234}
{"i":212,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":246176219,"rng":"0xc44e597d134f3d79","R2":17.35795455,"st3":109682,"r40":1749,"f25":220,"e1":1529,"e0":220}
{"i":213,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":252734947,"rng":"0x6285d3369299b98e","R2":17.2022964,"st3":112619,"r40":1789,"f25":215,"e1":1549,"e0":240}
{"i":214,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":278752305,"rng":"0x00bd4cf011e435a3","R2":17.78156566,"st3":118141,"r40":1866,"f25":212,"e1":1610,"e0":256}
{"i":215,"c":"U2","sh":3,"seed":"0x2026142940150001","tid":390390364,"rng":"0x9ef4c6a9912eb1b8","R2":16.57805595,"st3":116951,"r40":1875,"f25":226,"e1":1599,"e0":276}
{"i":216,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":10781597,"rng":"0x3d2c406310792dcd","R2":17.34678819,"st3":114569,"r40":1755,"f25":221,"e1":1521,"e0":234}
{"i":217,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":96078953,"rng":"0xdb63ba1c8fc3a9e2","R2":17.25854246,"st3":110222,"r40":1725,"f25":212,"e1":1487,"e0":238}
{"i":218,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":263326346,"rng":"0x799b33d60f0e25f7","R2":17.22595092,"st3":117995,"r40":1843,"f25":218,"e1":1594,"e0":249}
{"i":219,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":393928281,"rng":"0x17d2ad8f8e58a20c","R2":16.44874527,"st3":111617,"r40":1786,"f25":231,"e1":1568,"e0":218}
{"i":220,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":487297315,"rng":"0xb60a27490da31e21","R2":18.16520676,"st3":116088,"r40":1850,"f25":227,"e1":1619,"e0":231}
{"i":221,"c":"U2","sh":4,"seed":"0x2026142a40150001","tid":538621332,"rng":"0x5441a1028ced9a36","R2":17.15791706,"st3":119270,"r40":1823,"f25":260,"e1":1598,"e0":225}
{"i":222,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":48040985,"rng":"0xf2791abc0c38164b","R2":17.6899858,"st3":119721,"r40":1888,"f25":222,"e1":1637,"e0":251}
{"i":223,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":127467369,"rng":"0x90b094758b829260","R2":16.43686869,"st3":114724,"r40":1781,"f25":208,"e1":1510,"e0":271}
{"i":224,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":155884287,"rng":"0x2ee80e2f0acd0e75","R2":18.5058791,"st3":115758,"r40":1775,"f25":205,"e1":1523,"e0":252}
{"i":225,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":177213489,"rng":"0xcd1f87e88a178a8a","R2":16.48812835,"st3":119088,"r40":1770,"f25":216,"e1":1527,"e0":243}
{"i":226,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":291733357,"rng":"0x6b5701a20962069f","R2":16.38242779,"st3":114575,"r40":1809,"f25":220,"e1":1537,"e0":272}
{"i":227,"c":"U2","sh":5,"seed":"0x2026142b40150001","tid":314535033,"rng":"0x098e7b5b88ac82b4","R2":18.59363163,"st3":119916,"r40":1935,"f25":225,"e1":1675,"e0":260}
{"i":228,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":85710954,"rng":"0xa7c5f51507f6fec9","R2":16.4437934,"st3":117619,"r40":1908,"f25":254,"e1":1661,"e0":247}
{"i":229,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":131839289,"rng":"0x45fd6ece87417ade","R2":17.73745265,"st3":108934,"r40":1795,"f25":220,"e1":1568,"e0":227}
{"i":230,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":236319912,"rng":"0xe434e888068bf6f3","R2":16.50603693,"st3":116355,"r40":1843,"f25":214,"e1":1621,"e0":222}
{"i":231,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":238047237,"rng":"0x826c624185d67308","R2":16.5331834,"st3":115432,"r40":1790,"f25":192,"e1":1576,"e0":214}
{"i":232,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":260326230,"rng":"0x20a3dbfb0520ef1d","R2":16.85318517,"st3":114722,"r40":1769,"f25":215,"e1":1547,"e0":222}
{"i":233,"c":"U2","sh":6,"seed":"0x2026142c40150001","tid":269926657,"rng":"0xbedb55b4846b6b32","R2":16.93753946,"st3":119292,"r40":1852,"f25":239,"e1":1617,"e0":235}
{"i":234,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":97478736,"rng":"0x5d12cf6e03b5e747","R2":17.52103062,"st3":117595,"r40":1836,"f25":231,"e1":1616,"e0":220}
{"i":235,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":135000582,"rng":"0xfb4a49278300635c","R2":17.23674242,"st3":113506,"r40":1772,"f25":249,"e1":1509,"e0":263}
{"i":236,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":193939648,"rng":"0x9981c2e1024adf71","R2":16.49240945,"st3":115896,"r40":1819,"f25":251,"e1":1602,"e0":217}
{"i":237,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":255299122,"rng":"0x37b93c9a81955b86","R2":16.50250552,"st3":117801,"r40":1834,"f25":241,"e1":1599,"e0":235}
{"i":238,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":272221943,"rng":"0xd5f0b65400dfd79b","R2":18.17268387,"st3":117805,"r40":1780,"f25":248,"e1":1530,"e0":250}
{"i":239,"c":"U2","sh":7,"seed":"0x2026142d40150001","tid":362115338,"rng":"0x7428300d802a53b0","R2":17.17589962,"st3":117827,"r40":1811,"f25":229,"e1":1603,"e0":208}
{"i":240,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":28264673,"rng":"0x125fa9c6ff74cfc5","R2":17.02899108,"st3":118403,"r40":1871,"f25":222,"e1":1625,"e0":246}
{"i":241,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":133614567,"rng":"0xb09723807ebf4bda","R2":17.12649444,"st3":117026,"r40":1797,"f25":211,"e1":1609,"e0":188}
{"i":242,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":312068216,"rng":"0x4ece9d39fe09c7ef","R2":18.45407197,"st3":116502,"r40":1810,"f25":221,"e1":1562,"e0":248}
{"i":243,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":368759840,"rng":"0xed0616f37d544404","R2":17.80439157,"st3":112668,"r40":1724,"f25":217,"e1":1494,"e0":230}
{"i":244,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":417275078,"rng":"0x8b3d90acfc9ec019","R2":17.9302399,"st3":116576,"r40":1823,"f25":235,"e1":1570,"e0":253}
{"i":245,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":464789877,"rng":"0x29750a667be93c2e","R2":17.730814,"st3":117476,"r40":1855,"f25":216,"e1":1647,"e0":208}
{"i":246,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":484164485,"rng":"0xc7ac841ffb33b843","R2":16.5878709,"st3":112134,"r40":1760,"f25":189,"e1":1542,"e0":218}
{"i":247,"c":"U2","sh":8,"seed":"0x2026142e40150001","tid":842949703,"rng":"0x65e3fdd97a7e3458","R2":18.21863163,"st3":114949,"r40":1787,"f25":217,"e1":1536,"e0":251}
{"i":248,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":127181287,"rng":"0x041b7792f9c8b06d","R2":17.94101168,"st3":121837,"r40":1807,"f25":211,"e1":1525,"e0":282}
{"i":249,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":387284151,"rng":"0xa252f14c79132c82","R2":17.00293955,"st3":114779,"r40":1841,"f25":229,"e1":1599,"e0":242}
{"i":250,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":410659518,"rng":"0x408a6b05f85da897","R2":17.90617109,"st3":118497,"r40":1939,"f25":256,"e1":1703,"e0":236}
{"i":251,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":515837741,"rng":"0xdec1e4bf77a824ac","R2":17.53215751,"st3":115157,"r40":1751,"f25":218,"e1":1512,"e0":239}
{"i":252,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":520986389,"rng":"0x7cf95e78f6f2a0c1","R2":17.85316051,"st3":110242,"r40":1729,"f25":203,"e1":1446,"e0":283}
{"i":253,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":574448727,"rng":"0x1b30d832763d1cd6","R2":17.59844539,"st3":112338,"r40":1820,"f25":232,"e1":1587,"e0":233}
{"i":254,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":725332110,"rng":"0xb96851ebf58798eb","R2":17.74571891,"st3":116193,"r40":1799,"f25":217,"e1":1573,"e0":226}
{"i":255,"c":"U2","sh":9,"seed":"0x2026142f40150001","tid":767945211,"rng":"0x579fcba574d21500","R2":17.70286853,"st3":118334,"r40":1838,"f25":212,"e1":1599,"e0":239}
{"i":256,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":105117371,"rng":"0xf5d7455ef41c9115","R2":17.19295494,"st3":113555,"r40":1816,"f25":229,"e1":1534,"e0":282}
{"i":257,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":122562930,"rng":"0x940ebf1873670d2a","R2":16.46621488,"st3":116140,"r40":1787,"f25":219,"e1":1552,"e0":235}
{"i":258,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":420573592,"rng":"0x324638d1f2b1893f","R2":17.26080137,"st3":111813,"r40":1760,"f25":229,"e1":1561,"e0":199}
{"i":259,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":430545514,"rng":"0xd07db28b71fc0554","R2":17.58218908,"st3":118264,"r40":1791,"f25":245,"e1":1535,"e0":256}
{"i":260,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":434104522,"rng":"0x6eb52c44f1468169","R2":17.38754735,"st3":118024,"r40":1911,"f25":236,"e1":1633,"e0":278}
{"i":261,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":519460050,"rng":"0x0ceca5fe7090fd7e","R2":16.93477746,"st3":114375,"r40":1773,"f25":220,"e1":1558,"e0":215}
{"i":262,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":596251493,"rng":"0xab241fb7efdb7993","R2":18.05772569,"st3":112544,"r40":1767,"f25":259,"e1":1505,"e0":262}
{"i":263,"c":"U2","sh":10,"seed":"0x2026143040150001","tid":662041190,"rng":"0x495b99716f25f5a8","R2":17.0641276,"st3":113346,"r40":1794,"f25":245,"e1":1608,"e0":186}
{"i":264,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":29547671,"rng":"0xe793132aee7071bd","R2":17.30808081,"st3":113245,"r40":1749,"f25":207,"e1":1502,"e0":247}
{"i":265,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":51946810,"rng":"0x85ca8ce46dbaedd2","R2":17.22378078,"st3":117741,"r40":1864,"f25":218,"e1":1599,"e0":265}
{"i":266,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":99415518,"rng":"0x2402069ded0569e7","R2":16.96868095,"st3":118798,"r40":1846,"f25":245,"e1":1618,"e0":228}
{"i":267,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":109834698,"rng":"0xc23980576c4fe5fc","R2":17.50844381,"st3":116592,"r40":1849,"f25":237,"e1":1619,"e0":230}
{"i":268,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":117159266,"rng":"0x6070fa10eb9a6211","R2":16.70716935,"st3":117862,"r40":1877,"f25":218,"e1":1648,"e0":229}
{"i":269,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":233586528,"rng":"0xfea873ca6ae4de26","R2":18.53810567,"st3":112889,"r40":1755,"f25":231,"e1":1495,"e0":260}
{"i":270,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":493259246,"rng":"0x9cdfed83ea2f5a3b","R2":17.46277225,"st3":117143,"r40":1763,"f25":226,"e1":1506,"e0":257}
{"i":271,"c":"U2","sh":11,"seed":"0x2026143140150001","tid":632074368,"rng":"0x3b17673d6979d650","R2":16.54348169,"st3":119084,"r40":1914,"f25":224,"e1":1637,"e0":277}
{"i":272,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":34909080,"rng":"0xd94ee0f6e8c45265","R2":16.77217487,"st3":113921,"r40":1791,"f25":239,"e1":1562,"e0":229}
{"i":273,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":49779445,"rng":"0x77865ab0680ece7a","R2":16.68748027,"st3":113549,"r40":1777,"f25":241,"e1":1570,"e0":207}
{"i":274,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":79810569,"rng":"0x15bdd469e7594a8f","R2":16.4407848,"st3":118192,"r40":1887,"f25":233,"e1":1634,"e0":253}
{"i":275,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":93601352,"rng":"0xb3f54e2366a3c6a4","R2":18.42092803,"st3":112292,"r40":1655,"f25":206,"e1":1418,"e0":237}
{"i":276,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":180843520,"rng":"0x522cc7dce5ee42b9","R2":17.20747514,"st3":117723,"r40":1810,"f25":212,"e1":1627,"e0":183}
{"i":277,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":304513767,"rng":"0xf06441966538bece","R2":16.56612512,"st3":117296,"r40":1801,"f25":275,"e1":1586,"e0":215}
{"i":278,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":321336538,"rng":"0x8e9bbb4fe4833ae3","R2":17.34777462,"st3":116344,"r40":1726,"f25":237,"e1":1486,"e0":240}
{"i":279,"c":"U2","sh":12,"seed":"0x2026143240150001","tid":459143122,"rng":"0x2cd3350963cdb6f8","R2":16.7029869,"st3":114738,"r40":1810,"f25":217,"e1":1544,"e0":266}
{"i":280,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":19615419,"rng":"0xcb0aaec2e318330d","R2":17.34548611,"st3":113242,"r40":1750,"f25":223,"e1":1491,"e0":259}
{"i":281,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":158324326,"rng":"0x6942287c6262af22","R2":17.11699021,"st3":117564,"r40":1891,"f25":245,"e1":1590,"e0":301}
{"i":282,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":220679147,"rng":"0x0779a235e1ad2b37","R2":16.47737137,"st3":120013,"r40":1887,"f25":242,"e1":1655,"e0":232}
{"i":283,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":456688274,"rng":"0xa5b11bef60f7a74c","R2":16.53236466,"st3":113125,"r40":1757,"f25":231,"e1":1565,"e0":192}
{"i":284,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":498535367,"rng":"0x43e895a8e0422361","R2":16.43404751,"st3":111890,"r40":1768,"f25":212,"e1":1545,"e0":223}
{"i":285,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":526690389,"rng":"0xe2200f625f8c9f76","R2":17.77400963,"st3":112848,"r40":1677,"f25":213,"e1":1473,"e0":204}
{"i":286,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":569165074,"rng":"0x8057891bded71b8b","R2":16.69470585,"st3":117840,"r40":1911,"f25":232,"e1":1691,"e0":220}
{"i":287,"c":"U2","sh":13,"seed":"0x2026143340150001","tid":579283003,"rng":"0x1e8f02d55e2197a0","R2":16.87950304,"st3":112182,"r40":1805,"f25":231,"e1":1595,"e0":210}
```

### 5.4 Ten Deterministic Organizer-Executed Checks (`H1` Tested-Scale Balance Gate + Nine `H11` Replication Checks, `65,474 B <= 65,536 B`, All `<= 6.0 s`, 2x Byte-Identical)
1. **`r40-b31-routeB-consistency` (`verify_r40_b31_routeB.py`, `0.04 s`, `35b8a3317efc6c03`):** Replication check entering no bound: schedules, `k6`, whole-outer `B_det` Chernoff exponents (`chern_f13/eq12/f12bw`). Tr0: `{"hoist_ok":1,"core17_ok":1,"f25_linear_law_ok":1,"sched7_fips40_ok":7,"f25_partition_ok":1,"f12_aff16_ok":1,"k6_gray64_ok":1,"cg25_u2_ok":4,"b_prime_cap":8192,"b_prime_unc":137543,"r5_dfs_max_it":207692541,"chern_f13":44.577,"chern_eq12":25.539,"chern_f12bw":37.057,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`verify_fips_s26_witness.py`, `0.70 s`, `30f82bbfd63009f3`):** Replication check entering no bound: `256/256` structural + `10/256` 8-bit hits. Tr0: `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1,"reduced_mask_bits":8,"p2_draws":1536,"p2_prefix_hits":412,"backsolve_s4_ok":0,"mask_hit_ok":0}`
3. **`r40-b31-h3-smc-and-h1h2` (`verify_h3_smc_tail.py`, `1.66 s`, `49d6cf6a57547299`):** Replication check entering no bound: 6-core `2q-SG` + 24,576-draw Zeroed-`B_0` `H1/H2` (`106` vs `100.34`, ratio `1.0564`, CP99 `0.8328`). Tr0: `{"real_cores_ok":6,"biject_err":0,"smc_bad0":0,"smc_n_final":15,"smc_s25_eq":15,"smc_s26_eq":15,"smc_f25_40r":4,"smc_pool_b":27.263,"h1_w65k_col24":135,"h1_w65k_hit16":0,"h1_w65k_hit20":0,"h12_draws":24576,"h12_h1_cnt":1512,"h12_h2_cnt":1631,"h12_joint_obs":106,"h12_obs_over_prod":1.0564}`
4. **`r40-b31-h4-protocol-and-witnesses` (`verify_h4_protocol_and_witnesses.py`, `2.72 s`, `f6c98a98b5fc2c3b`):** Replication check entering no bound: Stage-3 `EB97.5`, 27-shard digest, live reduced-width chain (`7,970` across `249/256`). Tr0: `{"mini_tids":64,"eq13_hits":0,"f13_k4_pass":0,"r5_live_bad":0,"f6_live_k4":24,"swar_dfs_parity_ok":1,"shards_verified":27,"max_rate_err":4.8e-11,"h4_chi2_recomp":9.9012,"s3_eb975_ucl_b":0.501692,"s3_eb975_err":2.3292e-07,"partial_wits_ok":4,"rw_prod_f13":1225,"rw_prod_f12":510,"rw_prod_f11":361,"rw_prod_f10":177}`
5. **`r40-h4-f10-live` (`verify_r40_h4_f10_live.py`, `3.43 s`, `548c635086672a8c`):** Replication check entering no bound: `N=458,752`, `lo4=130,178` (`218/256`), `full32=18`, `bf=0`. Tr0: `{"n_tid":1792,"n_f11":1792,"n_eq10_ex":3,"n_f10_root":0,"n_f10_tid":0,"n_f10_c32":0,"sum_f10_c32_sq":0,"n_cap32_clip":0,"n_f10_c64":0,"sum_f10_c64_sq":0,"n_f10_xor":0,"n_f10_lo4":256,"n_deg_ovf":0,"n_bridge_fail":0,"mask_bits":32,"complete":1}`
6. **`r40-b31-iv-to-s4-binding` (`verify_binding_path_v1.py`, `2.30 s`, `974ba8526dfb29b4`):** Replication check entering no bound: `16,384/16,384` standard-IV back-solves. Tr0: `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
7. **`r40-b31-h6-panel-provenance` (`verify_h6_panel_provenance.py`, `1.18 s`, `a98783fa243ff038`):** Replication check entering no bound: 288-core provenance + two-arm `E8`/`t8` 95% CIs (`fail=0`). Tr0: `{"prov_ok":288,"panel_digest_ok":1,"order_ok":1,"anova_f":0.0332,"tost90_max_b":0.017824,"bonf10_beta16_1f":0.4275,"beta16_99_1f":0.430619,"strat_beta_99_1f":0.409623,"u2_beta_99_1f":0.413739,"bonf10_os_1f":0.390735,"cs_floor_1f":0.444125,"recomp_cores_ok":6,"recomp_valid64_min":64,"recomp_r2q_rel_err":0.0,"complete":1}`
8. **`r40-b31-h8-mean-sample` (`verify_h8_mean_sample.py`, `2.33 s`, `832194f7028bd433`):** Replication check entering no bound: live `B=1` 148-bit Kreyvium + BitSlice-Unified `eq13` exact per-stage counts from `N = 65,536` complete outers (`256`/trial x `256` trials; dense upstream stages `>= 2^-7`/outer give direct replication: `nb1=49,061 [0.7486]`, `nb2=38,365`, `nb4=21,225`, `nb6=10,772`, `nb12=662`, `nlo2=188,125 [max=34<=62]`, `nlo1=128,936 [max=77<=248]`, `hi20=8,901 [0.1358/tr, max=196<=67584]`; rare deep stages `< 2^-7`/outer are calibrated from H4 first moments below the sandbox rate floor and checked for consistency via exact count + CP95 upper bound `f13=0/65,536 -> CP95 <= 4.57e-05` vs H4 `2^-17.91 = 4.06e-6`, `det_ok=256/256`). Tr0: `{"n":256,"nb1":191,"nb2":151,"nb4":82,"nb6":43,"nb12":3,"nlo2":725,"max_nlo2":14,"nlo1":473,"max_nlo1":16,"hi20":19,"hi20_2":173,"max_hi20":12,"f13":0,"det_ok":1}`
9. **`r40-ch35-mem-and-stack` (`verify_ch35_mem_and_stack.py`, `0.01 s`, `0bf50ec558455d92`):** Replication check entering no bound: in-sandbox `F-COST-02` static `.bss` declaration & call-graph DAG `-fstack-usage` audit (`peak_ram_B=993,672<=1,000,000`, `headroom_B=54,904`, `fits_mem20=1`, `bounds_ok=256/256`). Tr0: `{"max_stack_B":4344,"peak_ram_B":993672,"headroom_B":54904,"fits_mem20":1,"bounds_ok":1,"bss_decl_B":912500,"bss_pad_B":124,"bss_elf_B":912624,"text_B":75380,"stk_env_B":5632,"n_banks":48,"n_funcs":68}`
10. **`r40-ch35c-h1-gen-balance` (`verify_ch35c_h1_balance.py`, `0.64 s`, `ff47bd9a960f1c9c`):** Organizer-run tested-scale generator balance check corroborating `H1-b0-uniform-cv1` at tested scale (`n_p1=4,096` Phase-1 ChaCha20-CTR+Kreyvium outputs, `n_p2=4,096` Phase-2 keyed 40R `compress40(IV,B_0)` `CV_1` outputs across `64` sub-windows x `64` `q<<26` draws; full-scale extrapolation declared under `H1` `H-PRG`): `ctr_distinct_ok=1`, `cross_win_hd_min=111`, `max_bit_dev=0.01636`, `max_pair_dev=0.02728`, `col16=2`, `col24=0`, `bal_eps_b=0.0809`, `bal_margin_rem_b=0.0933`, `bal_bound_ok=1`. Tr0: `{"n_p1":4096,"n_p2":4096,"ctr_distinct_ok":1,"cross_win_hd_min":111,"max_bit_dev":0.01636,"max_pair_dev":0.02728,"col16":2,"col24":0,"bal_eps_b":0.0809,"bal_margin_rem_b":0.0933,"bal_bound_ok":1}`

### 5.5 Companion End-to-End Two-Phase Calibration on `sha256-r31-prefix-v1` (Outside `R = 40` Manifest)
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
- **Organizer-Run `< 20 s` Python Sandbox Probe (companion standalone script `r31_twophase_cal_probe.py` outside this `R = 40` manifest, `8,166 B`, SHA-256 `d5ae3619677ebfdc906504e70733623b61739ddbdb628a282cda2b693ded5d37`):** Because full `sha256-r31` requires `2^33.66` Phase-2 sweeps (`~1.4e5 s` in 1-core pure Python vs `12.5 s` in 8-core C99), the self-contained Python 3.12 stdlib probe executes in **`3.21–5.16 s` on 1 CPU** (`24.32 MiB` peak RSS `<< 128 MiB`, 2x byte-identical stdout) both (i) the exact `sha256-r20` truncation of the two-phase pipeline (expanding `M = 65,536` distinct 32-bit `CV_1[0]` targets and finding 8/8 distinct fresh-seed full-32-bit-`CV_1[0]` ordinary `sha256-r20` collisions end-to-end with zero hardcoded `B_0`) and (ii) live `sha256-r31` `r=20..30` online stage calibration (`F_6`, relaxed-64 `W[20]`, and 8/8 fresh-nonce full `sha256-r31` ordinary collisions; `256/256` distinct verified `sha256-r31` collisions when executed on `sha256-r31-prefix-v1`).

---

## 6. Measured Freestanding Compilation, Verbatim `size -A`, Live C KAT & Exact Unified Memory Arithmetic (`PEAK_RAM = 993,672 B <= 1,000,000 B < 1 MiB`)

- **Build:** `gcc -Os -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -fstack-usage -c r40_b31_routeB_twophase_ch35.c` -> `PASS` (`0 B` `.eh_frame`, `.rodata = 0 B`, `nm -u` EMPTY, `0` varshifts).
- **Live Compiled C KAT:** `LIVE_C_KAT_CH35_PASS preproc_gen=ok krey148_2368_init16128=200 bij148=ok lazydag4_14031=5k eq13_39_56_32_44=100k a3a_q6_k27_1906157=64k ce27_186=100k mrg28_193=100k adj27_55=100k oe15_127=100k mrg7168_100=ok a3e_d20_1114070_c27_368606=9 gsort36k=ok zb0_3x2_512=ok(max_a27=16)`.
- **Verbatim `size -A` (`r40_b31_routeB_twophase_ch35.o`):**
```text
r40_b31_routeB_twophase_ch35.o  :
section                size   addr
.text                 75380      0
.data                     4      0
.bss                 912624      0
.comment                 39      0
.note.GNU-stack           0      0
.note.gnu.property       32      0
Total                988079
```
- **Exact `-fstack-usage` Call-Chain DAG & Live Scalar Register Sum (verified in-sandbox by `verify_ch35_mem_and_stack.py`):** Phase-1 chain `2,824 B`, Phase-2 chain `4,344 B` (`max = 4,344 B`) + `1,024 B` live scalar register working state = **`5,368 B <= 5,632 B`** (**the `5,632 B` envelope counts the live scalar register working state in the bytes**).
- **Exact Unified Peak Static Memory Sum (`0 B` unitemized `.bss`, counting the live scalar register working state in the bytes):**
  `PEAK_RAM = .text (75,380 B) + .data (4 B) + .bss (912,624 B: 911,808 arrays + 32 coins + 552 structs + 108 scalars + 124 align pad) + .rodata (0 B) + .note.gnu.property (32 B) + .eh_frame (0 B) + stack_and_live_register_envelope (5,632 B, counting the live scalar register working state in the bytes: 4,344 B stack + 1,024 B regs = 5,368 B) = 993,672 B <= 1,000,000 B < 1,048,576 B` (**`54,904 B = 53.62 KiB` headroom**) => **`memory_log2_bytes = 20`** (`board_score = 108.957620537827`).

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] Target sha256-r40 (D_40=60,998, collision-gates-v3 / hashsmash-gate-ledger-v3, memory_log2_bytes=20, PEAK_RAM=993,672<=1,000,000<=1,048,576 B, 54,904 B spare, zero static ROM [compiler .rodata=0 B], M_max=36,864=9x4,096, 57b filter + full 64b confirm, B=1 148b FSE-2016 Kreyvium + Fixed-FA 7-tier LazyDAG4 + BitSlice-Unified eq13/eq12, q=6 64-lane k=27 A3a=1,906,157/64 dr, Green-60 SORT16 + Pruned 4096+3072 merge [43,009 CEs, pad>=617.8], literal-bank A3E_SEL=0, K_MACRO=35,184,372,088,832, CAP_A27_MACRO=634,000,000,000,000, CAP_A32_MACRO=19,820,000,000,000, CAP_A48_MACRO=320,000,000, CAP_G1_MACRO=1,200,000, P1_WIN=2^40, P1_G_WIN=1404030288781438735719, N_P1_SUP=1276958109, B_WIN_P1=11,955,339,925,487,308, B_SUP_P1=72,477,311,831,669,940,000,000,000, PREPROC_GEN_G=1,062,660,321, R40_G_MACRO=204447659775650, N_P2_SUP=11901, B_MACRO_P2=104,799,132,266,326,626,116,227, B_SUP_P2=11,744,394,944,514,700,000,000,000,000,000, B_SORT_ONCE=440,754,516,996,041, B_pre=16,878,209,859,124,181,880,942,933,089,563,414,773, B_online=21,565,707,382,603,959,625,907,119,609,644,472,550, B_total=38,443,917,241,728,141,506,850,493,453,724,883,364, time_log2=108.957620537827, board_score=108.957620537827).
[LEDGER-CITE:P1_DIRECT] p1_ctrl_wb_frame_direct: P1_G_WIN=1404030288781438735719*378,243,100,441,539 + N_P1_SUP=1276958109*12,371,537,956,485,720,000,000,000 gates.
[LEDGER-CITE:P1_BOOL_KREY] p1_bool_kreyvium: P1_G_WIN=1404030288781438735719 x 2,603,914,117,513,216 gates.
[LEDGER-CITE:P1_BOOL_LAZY] p1_bool_lazydag4: P1_G_WIN=1404030288781438735719 x 8,483,213,378,846,720 gates.
[LEDGER-CITE:P1_BOOL_EQ13] p1_bool_eq13_bs: P1_G_WIN=1404030288781438735719 x 324,480,484,245,504 + N_P1_SUP=1276958109 x 739,383,040,000,000,000,000,000 gates.
[LEDGER-CITE:P1_BOOL_CAPS] p1_bool_p1_caps_inc: P1_G_WIN=1404030288781438735719 x 163,511,367,895,808 gates.
[LEDGER-CITE:P2_DIRECT] p2_ctrl_wb_frame_direct (excluding compress40_reg charged once as target_compressions and excluding 65 conditional recovery output stores in p2_out_w_stores_direct): R40_G_MACRO=204447659775650*1,157,576,068,347,642,783,774 + N_P2_SUP=11901*461,680,663,496,100,000,000,000,000,000 gates.
[LEDGER-CITE:P2_BOOL_A3A] p2_bool_a3a_q6_k27: R40_G_MACRO=204447659775650 x 68,676,543,639,277,300,350,976 gates.
[LEDGER-CITE:P2_BOOL_CE] p2_bool_ce_w_4b: R40_G_MACRO=204447659775650 x 30,376,817,626,473,339,813,888 gates.
[LEDGER-CITE:P2_BOOL_OE15] p2_bool_oe_ctrl15: R40_G_MACRO=204447659775650 x 2,867,812,322,892,590,080,000 gates.
[LEDGER-CITE:P2_BOOL_ADJ] p2_bool_adj_a27: R40_G_MACRO=204447659775650 x 509,161,565,939,108,151,296 gates.
[LEDGER-CITE:P2_BOOL_A3E] p2_bool_a3e_3x2: R40_G_MACRO=204447659775650 x 940,016,584,000,000,000,000 gates (634,000,000,000,000 x 1,482,676 g).
[LEDGER-CITE:P2_OUT_STORES] p2_out_w_stores_direct (65 conditional recovery output stores to g_r40_out_m0[128], g_r40_out_m1[128], g_r40_found = 2,080 wb bits * 3g = 6,240 g/call, strictly excluded from p2_ctrl_wb_frame_direct): R40_G_MACRO=204447659775650 x (1,200,000 * 6,240 = 7,488,000,000) gates.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] top_level_dispatcher (count=1, incl. 768 g coin latch + one-time global sort direct gates): 379,474,955,252 gates.
[LEDGER-CITE:PREPROC_PATH_SETUP] preprocessing_path_witness_generation (count=1, Route-B exhibited C99 preprocess_select_path_and_witness() with enforced for-loop bounds 4096/2048/4096x64/8192 and gate-by-gate lowering in Section 4.4.1 #13, charged in preprocessing_log2 and B_total): 1,062,660,321 gates.
[LEDGER-CITE:TARGET_COMPRESSIONS] target_compressions: multiply(1902000153600000, R40_G_MACRO=204447659775650) = 388,859,480,296,446,841,539,840,000,000 full compress40_reg calls (1,902,000,000,000,000 3-slot A27 confirms + 153,600,000 k6 confirms = 1,902,000,153,600,000/macro) @ N_40=69,058 g = 26,853,857,990,312,025,983,058,270,720,000,000 gates.
[LEDGER-CITE:P1_int32_add] (1*25166104+8388608*349+4000000*72+1500000*84)=3,366,790,296 *1404030288781438735719 @154g
[LEDGER-CITE:P1_int32_and] (8388608*6+4000000*1366+1500000*1657)=7,999,831,648 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int32_equal] (1*272+8388608*4+1500000*34)=84,554,704 *1404030288781438735719 @63g
[LEDGER-CITE:P1_int32_or] (8388608*324+4000000*520+1500000*640)=5,757,908,992 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int32_select] (8388608*12+4000000*416+1500000*423)=2,399,163,296 *1404030288781438735719 @96g
[LEDGER-CITE:P1_int32_subtract] (4000000*24+1500000*42)=159,000,000 *1404030288781438735719 @154g
[LEDGER-CITE:P1_int32_ucompare] (1*50332224+8388608*15+4000000*72+1500000*74)=575,161,344 *1404030288781438735719 @125g
[LEDGER-CITE:P1_int32_xor] (8388608*320+4000000*646+1500000*798)=6,465,354,560 *1404030288781438735719 @32g
[LEDGER-CITE:P1_int64_add] (1*2)=2 *1404030288781438735719 @314g
[LEDGER-CITE:P1_int64_and] (1*2+4000000*200+1500000*256)=1,184,000,002 *1404030288781438735719 @64g
[LEDGER-CITE:P1_int64_equal] (1*2+4000000*64+1500000*32)=304,000,002 *1404030288781438735719 @127g
[LEDGER-CITE:P1_int64_or] (4000000*268+1500000*352)=1,600,000,000 *1404030288781438735719 @64g
[LEDGER-CITE:P1_int64_select] (4000000*200+1500000*256)=1,184,000,000 *1404030288781438735719 @192g
[LEDGER-CITE:P1_int64_ucompare] (1*3)=3 *1404030288781438735719 @253g
[LEDGER-CITE:P1_mem_r256_ab5] (1500000*1)=1,500,000 *1404030288781438735719 @23808g
[LEDGER-CITE:P1SUP_int32_add] (42500000000000000*485776+20000000000000*75497536+12000000000000*80+180000000000*75498304+100000000000000*715980808+10000000000000*1324+4000000000000*2211231072)=102,612,039,702,720,000,000,000 *1276958109 @154g
[LEDGER-CITE:P1SUP_int32_and] (42500000000000000*320064+20000000000000*171970240+12000000000000*1655+180000000000*171971584+100000000000000*1289912388+10000000000000*2451+4000000000000*4636576384)=164,610,668,391,120,000,000,000 *1276958109 @32g
[LEDGER-CITE:P1SUP_int32_equal] (42500000000000000*361792+20000000000000*58720768+12000000000000*34+180000000000*58721024+100000000000000*219496704+10000000000000*292+4000000000000*656891735)=41,138,385,812,320,000,000,000 *1276958109 @63g
[LEDGER-CITE:P1SUP_int32_or] (42500000000000000*350000+20000000000000*50332928+12000000000000*640+180000000000*50332928+100000000000000*398098432+10000000000000*516+4000000000000*1246201964)=60,685,382,383,040,000,000,000 *1276958109 @32g
[LEDGER-CITE:P1SUP_int32_select] (42500000000000000*361792+20000000000000*25167168+12000000000000*423+180000000000*25167616+100000000000000*455606528+10000000000000*1543+4000000000000*1039610067)=65,603,147,104,880,000,000,000 *1276958109 @96g
[LEDGER-CITE:P1SUP_int32_subtract] (20000000000000*50331648+12000000000000*30+180000000000*50333440+100000000000000*550830080+10000000000000*786+4000000000000*1313266244)=61,351,774,175,200,000,000,000 *1276958109 @154g
[LEDGER-CITE:P1SUP_int32_ucompare] (42500000000000000*601009+20000000000000*25165894+12000000000000*74+180000000000*25166154+100000000000000*396787724+10000000000000*40+4000000000000*830858120)=69,052,936,455,720,000,000,000 *1276958109 @125g
[LEDGER-CITE:P1SUP_int32_xor] (42500000000000000*65536+20000000000000*41944448+12000000000000*792+180000000000*41945856+100000000000000*522158080+10000000000000*526+4000000000000*964991128)=59,707,506,490,080,000,000,000 *1276958109 @32g
[LEDGER-CITE:P1SUP_int64_add] (42500000000000000*1+20000000000000*1+12000000000000*1+180000000000*1+100000000000000*41943041+10000000000000*1+4000000000000*1)=4,194,346,646,180,000,000,000 *1276958109 @314g
[LEDGER-CITE:P1SUP_int64_and] (20000000000000*800+12000000000000*256+180000000000*800+100000000000000*41943040+4000000000000*2)=4,194,323,224,000,000,000,000 *1276958109 @64g
[LEDGER-CITE:P1SUP_int64_equal] (20000000000000*4194369+12000000000000*32+180000000000*4194369)=84,642,750,420,000,000,000 *1276958109 @127g
[LEDGER-CITE:P1SUP_int64_or] (20000000000000*896+12000000000000*352+180000000000*896+100000000000000*43778048)=4,377,827,105,280,000,000,000 *1276958109 @64g
[LEDGER-CITE:P1SUP_int64_select] (20000000000000*512+12000000000000*256+180000000000*512)=13,404,160,000,000,000 *1276958109 @192g
[LEDGER-CITE:P1SUP_int64_ucompare] (42500000000000000*1+20000000000000*2+12000000000000*6+180000000000*4+100000000000000*4+10000000000000*3+4000000000000*2)=43,050,720,000,000,000 *1276958109 @253g
[LEDGER-CITE:P1SUP_mem_r256_ab11] (4000000000000*1153)=4,612,000,000,000,000 *1276958109 @1572096g
[LEDGER-CITE:P1SUP_mem_r256_ab13] (4000000000000*13829)=55,316,000,000,000,000 *1276958109 @6290688g
[LEDGER-CITE:P1SUP_mem_r256_ab4] (100000000000000*32+10000000000000*1)=3,210,000,000,000,000 *1276958109 @11520g
[LEDGER-CITE:P1SUP_mem_r256_ab5] (42500000000000000*32+20000000000000*64+12000000000000*1+180000000000*128)=1,361,315,040,000,000,000 *1276958109 @23808g
[LEDGER-CITE:P1SUP_mem_r32_ab5] (4000000000000*207692544)=830,770,176,000,000,000,000 *1276958109 @2976g
[LEDGER-CITE:P1SUP_mem_r64_ab5] (20000000000000*4194368+180000000000*4194368+4000000000000*32)=84,642,474,240,000,000,000 *1276958109 @5952g
[LEDGER-CITE:P1SUP_mem_r8_ab5] (20000000000000*4194304+180000000000*4194304+4000000000000*207692544)=915,411,230,720,000,000,000 *1276958109 @744g
[LEDGER-CITE:P1SUP_mem_w256_ab11] (4000000000000*1)=4,000,000,000,000 *1276958109 @1576958g
[LEDGER-CITE:P1SUP_mem_w256_ab13] (4000000000000*5)=20,000,000,000,000 *1276958109 @6307838g
[LEDGER-CITE:P1SUP_mem_w256_ab4] (100000000000000*32)=3,200,000,000,000,000 *1276958109 @12318g
[LEDGER-CITE:P1SUP_mem_w256_ab5] (42500000000000000*32+20000000000000*64+180000000000*64)=1,361,291,520,000,000,000 *1276958109 @24638g
[LEDGER-CITE:P1SUP_mem_w32_ab5] (4000000000000*32)=128,000,000,000,000 *1276958109 @3134g
[LEDGER-CITE:P1SUP_mem_w64_ab5] (20000000000000*64+180000000000*64+4000000000000*32)=1,419,520,000,000,000 *1276958109 @6206g
[LEDGER-CITE:P1SUP_mem_w8_ab5] (20000000000000*8388608+180000000000*8388608+4000000000000*415385089)=1,830,822,465,440,000,000,000 *1276958109 @830g
[LEDGER-CITE:P1S_int32_add] 1*8,830,984=8,830,984 @154g
[LEDGER-CITE:P1S_int32_and] 1*163,668,140=163,668,140 @32g
[LEDGER-CITE:P1S_int32_equal] 1*240,316,635=240,316,635 @63g
[LEDGER-CITE:P1S_int32_or] 1*17,809,424=17,809,424 @32g
[LEDGER-CITE:P1S_int32_select] 1*425,767,334=425,767,334 @96g
[LEDGER-CITE:P1S_int32_subtract] 1*2,207,746=2,207,746 @154g
[LEDGER-CITE:P1S_int32_ucompare] 1*9,396,364=9,396,364 @125g
[LEDGER-CITE:P1S_mem_r256_ab11] 1*8,867,849=8,867,849 @1572096g
[LEDGER-CITE:P1S_mem_r256_ab13] 1*44,339,245=44,339,245 @6290688g
[LEDGER-CITE:P1S_mem_w256_ab11] 1*4,452,356=4,452,356 @1576958g
[LEDGER-CITE:P1S_mem_w256_ab13] 1*22,261,780=22,261,780 @6307838g
[LEDGER-CITE:P2_int32_add] (35184372088832*320+634000000000000*12+19820000000000*2+320000000*1+1200000*310970)=18,907,012,552,426,240 *204447659775650 @154g
[LEDGER-CITE:P2_int32_and] (35184372088832*90+634000000000000*18+19820000000000*7+320000000*12+1200000*1857504)=14,719,566,332,794,880 *204447659775650 @32g
[LEDGER-CITE:P2_int32_equal] (35184372088832*48+634000000000000*18+19820000000000*1+320000000*5+1200000*1500)=13,120,673,260,263,936 *204447659775650 @63g
[LEDGER-CITE:P2_int32_or] (35184372088832*210+634000000000000*12+19820000000000*1+1200000*797792)=15,017,495,489,054,720 *204447659775650 @32g
[LEDGER-CITE:P2_int32_select] (35184372088832*64+19820000000000*7+320000000*17+1200000*828)=2,390,546,247,285,248 *204447659775650 @96g
[LEDGER-CITE:P2_int32_subtract] (35184372088832*16+35184372088832*900+634000000000000*6+1200000*400)=36,032,885,313,370,112 *204447659775650 @154g
[LEDGER-CITE:P2_int32_ucompare] (35184372088832*120+634000000000000*24+19820000000000*1+320000000*1+1200000*65908)=19,458,024,060,259,840 *204447659775650 @125g
[LEDGER-CITE:P2_int32_xor] (35184372088832*240+1200000*13147008)=8,460,025,710,919,680 *204447659775650 @32g
[LEDGER-CITE:P2_int64_add] (1*35184372088834+634000000000000*1+19820000000000*1)=689,004,372,088,834 *204447659775650 @314g
[LEDGER-CITE:P2_int64_and] (1*2+35184372088832*3+1200000*2)=105,553,118,666,498 *204447659775650 @64g
[LEDGER-CITE:P2_int64_equal] (1*3)=3 *204447659775650 @127g
[LEDGER-CITE:P2_int64_or] (1200000*1)=1,200,000 *204447659775650 @64g
[LEDGER-CITE:P2_int64_ucompare] (1*35184372088836+35184372088832*72+634000000000000*7+19820000000000*1)=7,026,279,162,484,740 *204447659775650 @253g
[LEDGER-CITE:P2_mem_r256_ab11] (320000000*1)=320,000,000 *204447659775650 @1572096g
[LEDGER-CITE:P2_mem_r256_ab13] (19820000000000*1+320000000*1+1200000*4)=19,820,324,800,000 *204447659775650 @6290688g
[LEDGER-CITE:P2SUP_int32_add] (100000000000000000*485776+5000000000000000000*84+5000000000000000000*75497536+15000000000000000000*80+5000000000000000000*75498304+10000000000000000000*715980808+10000000000000000000*1324+3000000000000000000*2211231072)=14,548,543,933,600,000,000,000,000,000 *11901 @154g
[LEDGER-CITE:P2SUP_int32_and] (100000000000000000*320064+5000000000000000000*1657+5000000000000000000*171970240+15000000000000000000*1655+5000000000000000000*171971584+10000000000000000000*1289912388+10000000000000000000*2451+3000000000000000000*4636576384)=28,528,651,778,400,000,000,000,000,000 *11901 @32g
[LEDGER-CITE:P2SUP_int32_equal] (100000000000000000*361792+5000000000000000000*34+5000000000000000000*58720768+15000000000000000000*34+5000000000000000000*58721024+10000000000000000000*219496704+10000000000000000000*292+3000000000000000000*656891735)=4,752,890,984,200,000,000,000,000,000 *11901 @63g
[LEDGER-CITE:P2SUP_int32_or] (100000000000000000*350000+5000000000000000000*640+5000000000000000000*50332928+15000000000000000000*640+5000000000000000000*50332928+10000000000000000000*398098432+10000000000000000000*516+3000000000000000000*1246201964)=8,222,972,452,000,000,000,000,000,000 *11901 @32g
[LEDGER-CITE:P2SUP_int32_select] (100000000000000000*361792+5000000000000000000*423+5000000000000000000*25167168+15000000000000000000*423+5000000000000000000*25167616+10000000000000000000*455606528+10000000000000000000*1543+3000000000000000000*1039610067)=7,926,629,470,200,000,000,000,000,000 *11901 @96g
[LEDGER-CITE:P2SUP_int32_subtract] (5000000000000000000*42+5000000000000000000*50331648+15000000000000000000*30+5000000000000000000*50333440+10000000000000000000*550830080+10000000000000000000*786+3000000000000000000*1313266244)=9,951,433,492,000,000,000,000,000,000 *11901 @154g
[LEDGER-CITE:P2SUP_int32_ucompare] (100000000000000000*601009+5000000000000000000*74+5000000000000000000*25165894+15000000000000000000*74+5000000000000000000*25166154+10000000000000000000*396787724+10000000000000000000*40+3000000000000000000*830858120)=6,712,173,820,900,000,000,000,000,000 *11901 @125g
[LEDGER-CITE:P2SUP_int32_xor] (100000000000000000*65536+5000000000000000000*798+5000000000000000000*41944448+15000000000000000000*792+5000000000000000000*41945856+10000000000000000000*522158080+10000000000000000000*526+3000000000000000000*964991128)=8,536,033,387,600,000,000,000,000,000 *11901 @32g
[LEDGER-CITE:P2SUP_int64_add] (100000000000000000*1+5000000000000000000*1+5000000000000000000*1+15000000000000000000*1+5000000000000000000*1+10000000000000000000*41943041+10000000000000000000*1+3000000000000000000*1)=419,430,453,100,000,000,000,000,000 *11901 @314g
[LEDGER-CITE:P2SUP_int64_and] (5000000000000000000*256+5000000000000000000*800+15000000000000000000*256+5000000000000000000*800+10000000000000000000*41943040+3000000000000000000*2)=419,443,526,000,000,000,000,000,000 *11901 @64g
[LEDGER-CITE:P2SUP_int64_equal] (5000000000000000000*32+5000000000000000000*4194369+15000000000000000000*32+5000000000000000000*4194369)=41,944,330,000,000,000,000,000,000 *11901 @127g
[LEDGER-CITE:P2SUP_int64_or] (5000000000000000000*352+5000000000000000000*896+15000000000000000000*352+5000000000000000000*896+10000000000000000000*43778048)=437,796,480,000,000,000,000,000,000 *11901 @64g
[LEDGER-CITE:P2SUP_int64_select] (5000000000000000000*256+5000000000000000000*512+15000000000000000000*256+5000000000000000000*512)=10,240,000,000,000,000,000,000 *11901 @192g
[LEDGER-CITE:P2SUP_int64_ucompare] (100000000000000000*1+5000000000000000000*2+5000000000000000000*2+15000000000000000000*6+5000000000000000000*4+10000000000000000000*4+10000000000000000000*3+3000000000000000000*2)=206,100,000,000,000,000,000 *11901 @253g
[LEDGER-CITE:P2SUP_mem_r256_ab11] (3000000000000000000*1153)=3,459,000,000,000,000,000,000 *11901 @1572096g
[LEDGER-CITE:P2SUP_mem_r256_ab13] (3000000000000000000*13829)=41,487,000,000,000,000,000,000 *11901 @6290688g
[LEDGER-CITE:P2SUP_mem_r256_ab4] (10000000000000000000*32+10000000000000000000*1)=330,000,000,000,000,000,000 *11901 @11520g
[LEDGER-CITE:P2SUP_mem_r256_ab5] (100000000000000000*32+5000000000000000000*1+5000000000000000000*64+15000000000000000000*1+5000000000000000000*128)=983,200,000,000,000,000,000 *11901 @23808g
[LEDGER-CITE:P2SUP_mem_r32_ab5] (3000000000000000000*207692544)=623,077,632,000,000,000,000,000,000 *11901 @2976g
[LEDGER-CITE:P2SUP_mem_r64_ab5] (5000000000000000000*4194368+5000000000000000000*4194368+3000000000000000000*32)=41,943,776,000,000,000,000,000,000 *11901 @5952g
[LEDGER-CITE:P2SUP_mem_r8_ab5] (5000000000000000000*4194304+5000000000000000000*4194304+3000000000000000000*207692544)=665,020,672,000,000,000,000,000,000 *11901 @744g
[LEDGER-CITE:P2SUP_mem_w256_ab11] (3000000000000000000*1)=3,000,000,000,000,000,000 *11901 @1576958g
[LEDGER-CITE:P2SUP_mem_w256_ab13] (3000000000000000000*5)=15,000,000,000,000,000,000 *11901 @6307838g
[LEDGER-CITE:P2SUP_mem_w256_ab4] (10000000000000000000*32)=320,000,000,000,000,000,000 *11901 @12318g
[LEDGER-CITE:P2SUP_mem_w256_ab5] (100000000000000000*32+5000000000000000000*64+5000000000000000000*64)=643,200,000,000,000,000,000 *11901 @24638g
[LEDGER-CITE:P2SUP_mem_w32_ab5] (3000000000000000000*32)=96,000,000,000,000,000,000 *11901 @3134g
[LEDGER-CITE:P2SUP_mem_w64_ab5] (5000000000000000000*64+5000000000000000000*64+3000000000000000000*32)=736,000,000,000,000,000,000 *11901 @6206g
[LEDGER-CITE:P2SUP_mem_w8_ab5] (5000000000000000000*8388608+5000000000000000000*8388608+3000000000000000000*415385089)=1,330,041,347,000,000,000,000,000,000 *11901 @830g

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_ch35.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == 7e2deb61eb36d703281534299ac30a461ac67fb0275afde9f880f70b7b046f42` (`123,504` bytes).

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
#define P1_SUPER_WINS 1099511627776ULL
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
#define P1_SUP_EQ12 42500000000000000ULL
#define P1_SUP_EXT11 20000000000000ULL
#define P1_SUP_BW_EQ10 12000000000000ULL
#define P1_SUP_EQ10 180000000000ULL
#define P1_SUP_S3_CALLS 100000000000000ULL
#define P1_SUP_CHEQ2 10000000000000ULL
#define P1_SUP_R5 4000000000000ULL
#define P2_SUP_RECON_E12 100000000000000000ULL
#define P2_SUP_RECON_F12 5000000000000000000ULL
#define P2_SUP_RECON_E11 5000000000000000000ULL
#define P2_SUP_RECON_B10 15000000000000000000ULL
#define P2_SUP_RECON_E10 5000000000000000000ULL
#define P2_SUP_RECON_S3C 10000000000000000000ULL
#define P2_SUP_RECON_CH2 10000000000000000000ULL
#define P2_SUP_RECON_R5 3000000000000000000ULL
#define LFSR4_TICK(lo4, hi) do { \
(lo4)=((lo4) >> 1u)|((((lo4)^((lo4) >> 1u))&1u) << 3u);\
if ((lo4)==1u) (hi)++;\
} while (0)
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
#define R40_G_MACRO_LO 0x0000B9F1AE22D6A2ULL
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
#define RING_CA 0x0b4d133cu
#define RING_CE 0x8aa5001au
#define RING_APM 0xa2140240u
#define RING_W16_REF 0x9ed25b84u
#define RING_W15_L 0x3f397eabu
#define RING_W14_L 0xea045ba5u
#define RING_W4_REF 0xa1004f89u
#define RING_W5_REF 0x55555555u
#define RING_DW15 0xeeffe000u
#define RING_DW14 0x0a020000u
#define RING_DW13 0x7cfc3e80u
#define RING_DW12 0x01f59e2cu
#define RING_DW11 0xffe03000u
#define RING_DW10 0x0c03b998u
#define RING_DW9 0x4001843fu
#define RING_DW4 0x8303c180u
#define F13_VMASK_BR0 0x05045e80u
#define F13_VVAL_BR0 0x01004e80u
#define F13_VMASK_BR1 0x05047e80u
#define F13_VVAL_BR1 0x01005e80u
#define F13_VMASK_BR2 0x05043e80u
#define F13_VVAL_BR2 0x01003e80u
#define F12_VMASK 0x0e0ba674u
#define F12_VVAL 0x0800a250u
#define CORE_XA 0xa2140240u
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
#define CG25_MASK_U0 0x58a91495u
#define CG25_VAL_U0 0x10291481u
#define CG25_MASK_U2 0x50a11494u
#define CG25_VAL_U2 0x10211480u
#define CG25_MASK_U4 0x40000200u
_Static_assert((CG25_MASK_U0&CORE_XA)==0u,"CG25_MASK_U0 must be disjoint from CORE_XA");
_Static_assert((CG25_MASK_U2&CORE_M_E20)==0u,"CG25_MASK_U2 must be disjoint from CORE_M_E20");
#define K6_B0 0x00000080u
#define K6_B1 0x00000400u
#define K6_B2 0x00001000u
#define K6_B3 0x00010000u
#define K6_B4 0x00800010u
#define K6_B5 0x40200004u
#define IMG_DS1_B31_0 0x00205000u
#define IMG_DS1_B31_1 0x001fd000u
#define IMG_DS1_B31_2 0x00203000u
#define IMG_DS1_B31_3 0x001fb000u
#define IMG_DS1_B31_4 0xffe05000u
#define IMG_DS1_B31_5 0xffdfd000u
#define IMG_DS1_B31_6 0xffe03000u
#define IMG_DS1_B31_7 0xffdfb000u
typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;
u32 EL11,ER11,EL10,ER10;
u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;
u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;
u32 EL9_b,ER9_b;
u64 win_lo;
u32 win_hi,sub,blk,pair,half,idx;
u32 w13,w12,i12;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core112_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;
u32 ca1,ca2,ce1,ce2,rhs;
} eq_words_t;
typedef struct {
eq_words_t w;
u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;
u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;
u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;
u64 win_lo;
u32 win_hi,sub,blk,pair,half,idx;
} eq13_hi_ctx_t;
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
u8 g_r40_out_m0[128];
u8 g_r40_out_m1[128];
u32 g_r40_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
ALWAYS_INLINE u32 ror1(u32 x) { return (x >> 1u)|(x << 31u);}
ALWAYS_INLINE u32 rol1(u32 x) { return (x << 1u)|(x >> 31u);}
ALWAYS_INLINE u32 S0(u32 x) { return ((x >> 2u)|(x << 30u))^((x >> 13u)|(x << 19u))^((x >> 22u)|(x << 10u));}
ALWAYS_INLINE u32 S1(u32 x) { return ((x >> 6u)|(x << 26u))^((x >> 11u)|(x << 21u))^((x >> 25u)|(x << 7u));}
ALWAYS_INLINE u32 s0(u32 x) { return ((x >> 7u)|(x << 25u))^((x >> 18u)|(x << 14u))^(x >> 3u);}
ALWAYS_INLINE u32 s1(u32 x) { return ((x >> 17u)|(x << 15u))^((x >> 19u)|(x << 13u))^(x >> 10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d) { return s0(w + d) - s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d) { return s1(w + d) - s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
u32 x32=((idx >> 5u)&1u) ? (u32)(x >> 32u) : (u32)x;
x32=((idx >> 4u)&1u) ? (x32 >> 16u) : x32;
x32=((idx >> 3u)&1u) ? (x32 >> 8u) : x32;
x32=((idx >> 2u)&1u) ? (x32 >> 4u) : x32;
x32=((idx >> 1u)&1u) ? (x32 >> 2u) : x32;
x32=( idx&1u) ? (x32 >> 1u) : x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x, u32 idx) {
x=((idx >> 3u)&1u) ? (x >> 8u) : x;
x=((idx >> 2u)&1u) ? (x >> 4u) : x;
x=((idx >> 1u)&1u) ? (x >> 2u) : x;
x=( idx&1u) ? (x >> 1u) : x;
return x&1u;
}
LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w, u32 lane) {
u32 l0=(lane&1u) ? w.v[1] : w.v[0],l1=(lane&1u) ? w.v[3] : w.v[2];
u32 l2=(lane&1u) ? w.v[5] : w.v[4],l3=(lane&1u) ? w.v[7] : w.v[6];
u32 m0=(lane&2u) ? l1 : l0,m1=(lane&2u) ? l3 : l2;
return (lane&4u) ? m1 : m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w, u32 lane, u32 val) {
w.v[0]=(lane==0u) ? val : w.v[0];w.v[1]=(lane==1u) ? val : w.v[1];
w.v[2]=(lane==2u) ? val : w.v[2];w.v[3]=(lane==3u) ? val : w.v[3];
w.v[4]=(lane==4u) ? val : w.v[4];w.v[5]=(lane==5u) ? val : w.v[5];
w.v[6]=(lane==6u) ? val : w.v[6];w.v[7]=(lane==7u) ? val : w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx) { return sel8_u32(g_r11_r10_union[(idx >> 3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val) { u32 w=(idx >> 3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx) { return sel8_u32(g_s3_union[(idx >> 3u)&15u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val) { u32 w=(idx >> 3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_c_A38(u32 idx) { return sel8_u32(g_c_A38[idx >> 3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay2(u32 idx) { return sel8_u32(g_pay2[idx >> 3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay3(u32 idx) { return sel8_u32(g_pay3[idx >> 3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_a39_hi8(u32 idx) {
u32 v=sel8_u32(g_a39_hi8[idx >> 5u],(idx >> 2u)&7u);
u32 s=idx&3u;
return (s==0u) ? (v&0xFFu) : ((s==1u) ? ((v >> 8u)&0xFFu) : ((s==2u) ? ((v >> 16u)&0xFFu) : (v >> 24u)));
}
LOCAL_NOINLINE core112_t rd_core_pay(u32 idx) {
u32 w=idx >> 3u,l=idx&7u;
core112_t p;
p.p0=sel8_u32(g_pay0[w],l);p.p1=sel8_u32(g_pay1[w],l);
p.p2=sel8_u32(g_pay2[w],l);p.p3=sel8_u32(g_pay3[w],l);
return p;
}
LOCAL_NOINLINE void wr_core_slot(u32 idx, u32 a38, u32 a39_hi8, core112_t p) {
u32 w=idx >> 3u,l=idx&7u;
g_c_A38[w]=upd8_u32(g_c_A38[w],l,a38);
g_pay0[w]=upd8_u32(g_pay0[w],l,p.p0);
g_pay1[w]=upd8_u32(g_pay1[w],l,p.p1);
g_pay2[w]=upd8_u32(g_pay2[w],l,p.p2);
g_pay3[w]=upd8_u32(g_pay3[w],l,p.p3);
u32 hw=idx >> 5u,hl=(idx >> 2u)&7u,s=idx&3u;
blk8_u32_t hb=g_a39_hi8[hw];
u32 cur_v=sel8_u32(hb,hl),b8=a39_hi8&0xFFu;
u32 new_v=(s==0u) ? ((cur_v&0xFFFFFF00u)|b8)
: ((s==1u) ? ((cur_v&0xFFFF00FFu)|(b8 << 8u))
: ((s==2u) ? ((cur_v&0xFF00FFFFu)|(b8 << 16u))
: ((cur_v&0x00FFFFFFu)|(b8 << 24u))));
g_a39_hi8[hw]=upd8_u32(hb,hl,new_v);
}
ALWAYS_INLINE core112_t pack_core112(u32 win_hi, u64 win_lo, u32 sub, u32 blk, u32 pair, u32 half, u32 idx, u32 a39_lo17) {
core112_t p;
p.p0=(u32)win_lo;
p.p1=(u32)(win_lo >> 32u);
p.p2=(((a39_lo17 >> 16u)&1u) << 31u)|((win_hi&0x7Fu) << 24u)|((sub&0xFu) << 20u)|((blk&0xFu) << 16u)|((pair&0x7FFFu) << 1u)|(half&1u);
p.p3=((a39_lo17&0xFFFFu) << 16u)|(idx&0xFFFFu);
return p;
}
#define CHACHA20_QR(a, b, c, d) do { \
(a) += (b);(d) ^= (a);(d)=((d) << 16u)|((d) >> 16u);\
(c) += (d);(b) ^= (c);(b)=((b) << 12u)|((b) >> 20u);\
(a) += (b);(d) ^= (a);(d)=((d) << 8u)|((d) >> 24u);\
(c) += (d);(b) ^= (c);(b)=((b) << 7u)|((b) >> 25u);\
} while (0)
LOCAL_NOINLINE blk16_t chacha20_ctr_block(u32 c0, u32 c1, u32 c2, u32 c3) {
u32 st0=0x61707865u,st1=0x3320646eu,st2=0x79622d32u,st3=0x6b206574u;
u32 st4=g_coin0,st5=g_coin1,st6=g_coin2,st7=g_coin3;
u32 st8=g_coin4,st9=g_coin5,st10=g_coin6,st11=g_coin7;
u32 st12=c0,st13=c1,st14=c2,st15=c3;
u32 x0=st0,x1=st1,x2=st2,x3=st3,x4=st4,x5=st5,x6=st6,x7=st7;
u32 x8=st8,x9=st9,x10=st10,x11=st11,x12=st12,x13=st13,x14=st14,x15=st15;
for (u32 r = 0u; r < 10u; r++) {
CHACHA20_QR(x0,x4,x8,x12);CHACHA20_QR(x1,x5,x9,x13);
CHACHA20_QR(x2,x6,x10,x14);CHACHA20_QR(x3,x7,x11,x15);
CHACHA20_QR(x0,x5,x10,x15);CHACHA20_QR(x1,x6,x11,x12);
CHACHA20_QR(x2,x7,x8,x13);CHACHA20_QR(x3,x4,x9,x14);
}
blk16_t out;
out.w[0]=x0 + st0;out.w[1]=x1 + st1;out.w[2]=x2 + st2;out.w[3]=x3 + st3;
out.w[4]=x4 + st4;out.w[5]=x5 + st5;out.w[6]=x6 + st6;out.w[7]=x7 + st7;
out.w[8]=x8 + st8;out.w[9]=x9 + st9;out.w[10]=x10 + st10;out.w[11]=x11 + st11;
out.w[12]=x12 + st12;out.w[13]=x13 + st13;out.w[14]=x14 + st14;out.w[15]=x15 + st15;
return out;
}
#undef CHACHA20_QR
ALWAYS_INLINE u32 bitrev32_c(u32 x) {
x=((x&0x55555555u) << 1u)|((x >> 1u)&0x55555555u);
x=((x&0x33333333u) << 2u)|((x >> 2u)&0x33333333u);
x=((x&0x0F0F0F0Fu) << 4u)|((x >> 4u)&0x0F0F0F0Fu);
x=((x&0x00FF00FFu) << 8u)|((x >> 8u)&0x00FF00FFu);
return (x << 16u)|(x >> 16u);
}
ALWAYS_INLINE u32 krey32_step(krey32_t *s) {
u32 a65=(s->a2 >> 30u)|(s->a1 << 2u),a92=(s->a2 >> 3u)|(s->a1 << 29u);
u32 a90=(s->a2 >> 5u)|(s->a1 << 27u),a91=(s->a2 >> 4u)|(s->a1 << 28u),a68=(s->a2 >> 27u)|(s->a1 << 5u);
u32 b68=(s->b2 >> 27u)|(s->b1 << 5u),b83=(s->b2 >> 12u)|(s->b1 << 20u);
u32 b81=(s->b2 >> 14u)|(s->b1 << 18u),b82=(s->b2 >> 13u)|(s->b1 << 19u),b77=(s->b2 >> 18u)|(s->b1 << 14u);
u32 c65=(s->c2 >> 30u)|(s->c1 << 2u),c110=(s->c3 >> 17u)|(s->c2 << 15u);
u32 c108=(s->c3 >> 19u)|(s->c2 << 13u),c109=(s->c3 >> 18u)|(s->c2 << 14u),c86=(s->c2 >> 9u)|(s->c1 << 23u);
u32 kw=s->k0,vw=s->v0;
u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;
u32 z=t1^t2^t3;
u32 n1=t1^(a90&a91)^b77^vw;
u32 n2=t2^(b81&b82)^c86;
u32 n3=t3^(c108&c109)^a68;
s->a2=s->a1;s->a1=s->a0;s->a0=n3;
s->b2=s->b1;s->b1=s->b0;s->b0=n1;
s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;
u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
ALWAYS_INLINE u32 krey32_step20(krey32_t *s) {
u32 a65=(s->a2 >> 30u)|(s->a1 << 2u),a92=(s->a2 >> 3u)|(s->a1 << 29u);
u32 a90=(s->a2 >> 5u)|(s->a1 << 27u),a91=(s->a2 >> 4u)|(s->a1 << 28u),a68=(s->a2 >> 27u)|(s->a1 << 5u);
u32 b68=(s->b2 >> 27u)|(s->b1 << 5u),b83=(s->b2 >> 12u)|(s->b1 << 20u);
u32 b81=(s->b2 >> 14u)|(s->b1 << 18u),b82=(s->b2 >> 13u)|(s->b1 << 19u),b77=(s->b2 >> 18u)|(s->b1 << 14u);
u32 c65=(s->c2 >> 30u)|(s->c1 << 2u),c110=(s->c3 >> 17u)|(s->c2 << 15u);
u32 c108=(s->c3 >> 19u)|(s->c2 << 13u),c109=(s->c3 >> 18u)|(s->c2 << 14u),c86=(s->c2 >> 9u)|(s->c1 << 23u);
u32 kw=s->k0,vw=s->v0;
u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;
u32 z=(t1^t2^t3)&0xFFFFFu;
u32 n1=(t1^(a90&a91)^b77^vw)&0xFFFFFu;
u32 n2=(t2^(b81&b82)^c86)&0xFFFFFu;
u32 n3=(t3^(c108&c109)^a68)&0xFFFFFu;
s->a2=(s->a2 >> 20u)|(s->a1 << 12u);s->a1=(s->a1 >> 20u)|(s->a0 << 12u);s->a0=(s->a0 >> 20u)|(n3 << 12u);
s->b2=(s->b2 >> 20u)|(s->b1 << 12u);s->b1=(s->b1 >> 20u)|(s->b0 << 12u);s->b0=(s->b0 >> 20u)|(n1 << 12u);
s->c3=(s->c3 >> 20u)|(s->c2 << 12u);s->c2=(s->c2 >> 20u)|(s->c1 << 12u);s->c1=(s->c1 >> 20u)|(s->c0 << 12u);s->c0=(s->c0 >> 20u)|(n2 << 12u);
u32 rk0=(s->k0 >> 20u)|(s->k1 << 12u),rk1=(s->k1 >> 20u)|(s->k2 << 12u);
u32 rk2=(s->k2 >> 20u)|(s->k3 << 12u),rk3=(s->k3 >> 20u)|(s->k0 << 12u);
s->k0=rk0;s->k1=rk1;s->k2=rk2;s->k3=rk3;
u32 rv0=(s->v0 >> 20u)|(s->v1 << 12u),rv1=(s->v1 >> 20u)|(s->v2 << 12u);
u32 rv2=(s->v2 >> 20u)|(s->v3 << 12u),rv3=(s->v3 >> 20u)|(s->v0 << 12u);
s->v0=rv0;s->v1=rv1;s->v2=rv2;s->v3=rv3;
return z;
}
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0, u32 kw1, u32 kw2, u32 kw3, u32 vw0, u32 vw1, u32 vw2, u32 vw3) {
krey32_t s;
u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);
u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);
s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;
s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;
s.c0=(rv2 << 20u)|(rv3 >> 12u);
s.c1=(rv3 << 20u)|0x000FFFFFu;
s.c2=0xFFFFFFFFu;
s.c3=0xFFFC0000u;
s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;
s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r < 36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE p1_outer_t unpack_outer_148b(u32 z0, u32 z1, u32 z2, u32 z3, u32 z4) {
p1_outer_t o;
u32 u0=(((z4>>8u)&0x1u)<<1u)|(((z4>>9u)&0x1u)<<3u)|(((z4>>10u)&0x1u)<<5u)|(((z4>>11u)&0x1u)<<8u)|(((z4>>12u)&0x1u)<<11u)|(((z4>>13u)&0x7u)<<13u)|(((z4>>16u)&0x1u)<<17u)|(((z4>>17u)&0x1u)<<22u)|(((z4>>18u)&0x1u)<<24u)|(((z4>>19u)&0x1u)<<26u);
u32 u1=((z2>>27u)&0x1Fu)|((z3&0x1u)<<5u)|(((z3>>1u)&0x3u)<<7u)|(((z3>>3u)&0xFFu)<<10u)|(((z3>>11u)&0x1u)<<19u)|(((z3>>12u)&0xFu)<<21u)|(((z3>>16u)&0x7u)<<26u)|(((z3>>19u)&0x3u)<<30u);
u32 u2=((z3>>21u)&0x3u)|(((z3>>23u)&0x1u)<<3u)|(((z3>>24u)&0x3u)<<5u)|(((z3>>26u)&0x1u)<<8u)|(((z3>>27u)&0x1u)<<11u)|(((z3>>28u)&0x3u)<<14u)|(((z3>>30u)&0x3u)<<17u)|((z4&0x1u)<<20u)|(((z4>>1u)&0x1u)<<22u)|(((z4>>2u)&0xFu)<<24u)|(((z4>>6u)&0x1u)<<29u)|(((z4>>7u)&0x1u)<<31u);
u32 u3=((z1>>30u)&0x3u)|((z2&0x7Fu)<<2u)|(((z2>>7u)&0xFFu)<<10u)|(((z2>>15u)&0x3FFu)<<19u)|(((z2>>25u)&0x3u)<<30u);
u32 u4=(z1&0x1FFu)|(((z1>>9u)&0xFFFFFu)<<10u)|(((z1>>29u)&0x1u)<<31u);
o.A15=(u0&~(CORE_XA|CG25_MASK_U0))|(RING_APM|CG25_VAL_U0);
u32 db=u1&~CORE_M_A19;o.AL14=db|CORE_A1_19;o.AR14=db|CORE_A2_19;
u32 gb=(u2&~(CORE_M_E20|CG25_MASK_U2))|CG25_VAL_U2;o.EL15=gb|CORE_E1_20;o.ER15=gb|CORE_E2_20;
u32 hb=u3&~CORE_M_E19;o.EL14=hb|CORE_E1_19;o.ER14=hb;
o.ER13=u4|CG25_MASK_U4;o.EL13=o.ER13^0x80000200u;
o.AL13=z0;o.AR13=z0^B31_DK;
return o;
}
ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
u32 t1=*h + S1(*e) + CH(*e,*f,*g) + k + w;
u32 t2=S0(*a) + MAJ(*a,*b,*c);
*h=*g;*g=*f;*f=*e;*e=*d + t1;
*d=*c;*c=*b;*b=*a;*a=t1 + t2;
}
LOCAL_NOINLINE u32 cold_S0(u32 x) { return S0(x);}
LOCAL_NOINLINE u32 cold_S1(u32 x) { return S1(x);}
LOCAL_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c) { return MAJ(a,b,c);}
LOCAL_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g) { return CH(e,f,g);}
LOCAL_NOINLINE u32 cold_ds0(u32 w,u32 d) { return ds0_add(w,d);}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st, u32 w, u32 k) {
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r) {
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv, blk16_t m) {
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];
u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];
u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r = 0u; r < 40u; r++) {
u32 wr=(r < 16u) ? w0 : (s1(w14) + w9 + s0(w1) + w0);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));
w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;
w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;
out.w[0]=cv.w[0] + a;out.w[1]=cv.w[1] + b;out.w[2]=cv.w[2] + c;out.w[3]=cv.w[3] + d;
out.w[4]=cv.w[4] + e;out.w[5]=cv.w[5] + f;out.w[6]=cv.w[6] + g;out.w[7]=cv.w[7] + h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off, u32 v) {
g_r40_out_m0[off]=(u8)(v >> 24u);g_r40_out_m0[off + 1u]=(u8)(v >> 16u);
g_r40_out_m0[off + 2u]=(u8)(v >> 8u);g_r40_out_m0[off + 3u]=(u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off, u32 v) {
g_r40_out_m1[off]=(u8)(v >> 24u);g_r40_out_m1[off + 1u]=(u8)(v >> 16u);
g_r40_out_m1[off + 2u]=(u8)(v >> 8u);g_r40_out_m1[off + 3u]=(u8)(v);
}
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
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);
u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);
u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));
u16 p_odd=(u16)(s0_^br_m);
u16 g_sub=(u16)(((u16)(~s0_))&br_m);
u16 t1=(u16)(k1^g_sub);
u16 t2=(u16)(k2^((u16)(~k1)&g_sub));
u32 p_odd32=(u32)p_odd|((u32)p_odd << 16u);
u32 t1_32=(u32)t1|((u32)t1 << 16u),t2_32=(u32)t2|((u32)t2 << 16u);
u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;
u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);
u32 an2=act&~u2,ay2=act&u2;
u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
u32 nxt_lo=m00|(m11 >> 16u)|(m01 << 16u);
u32 nxt_hi=m10|(m01 >> 16u)|(m11 << 16u);
u64 nxt=(u64)nxt_lo|((u64)nxt_hi << 32u);
if (u == 0u) {
nxt=ba1 ? nxt : ((nxt|(nxt >> 8u))&0x00FF00FF00FF00FFULL);
nxt=ba2 ? nxt : ((nxt|(nxt >> 4u))&0x0F0F0F0F0F0F0F0FULL);
nxt=be1 ? nxt : ((nxt|(nxt >> 2u))&0x3333333333333333ULL);
nxt=be2 ? nxt : ((nxt|(nxt >> 1u))&0x5555555555555555ULL);
} else {
nxt=ba1 ? ((nxt|(nxt << 8u))&0xFF00FF00FF00FF00ULL) : nxt;
nxt=ba2 ? ((nxt|(nxt << 4u))&0xF0F0F0F0F0F0F0F0ULL) : nxt;
nxt=be1 ? ((nxt|(nxt << 2u))&0xCCCCCCCCCCCCCCCCULL) : nxt;
nxt=be2 ? ((nxt|(nxt << 1u))&0xAAAAAAAAAAAAAAAAULL) : nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
u64 v=v_nxt;
if (u == 0u) {
{ u64 t=v&0x5555555555555555ULL;v=be2 ? v : (t|(t << 1u));}
{ u64 t=v&0x3333333333333333ULL;v=be1 ? v : (t|(t << 2u));}
{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2 ? v : (t|(t << 4u));}
{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1 ? v : (t|(t << 8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2 ? (t|(t >> 1u)) : v;}
{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1 ? (t|(t >> 2u)) : v;}
{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2 ? (t|(t >> 4u)) : v;}
{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1 ? (t|(t >> 8u)) : v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);
u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);
u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));
u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);
u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));
u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v >> 16u)&0xFFFFULL);
u16 v2=(u16)((v >> 32u)&0xFFFFULL),v3=(u16)((v >> 48u)&0xFFFFULL);
u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1);
u16 m10=(u16)( t2&~t1),m11=(u16)( t2&t1);
u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));
u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));
u16 c2=(u16)((u16)(~p_odd)&mid);
u16 c1=(u16)( p_odd&mid);
u16 c3=(u16)( p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1 << 16u)|((u64)c2 << 32u)|((u64)c3 << 48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,
u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,
u32 vfix, u32 vval) {
return ((ca1&1u) << 0u)|((ca2&1u) << 1u)|((ce1&1u) << 2u)|((ce2&1u) << 3u)
| ((rhs&1u) << 4u)|((a1_mb&1u) << 5u)| ((a1_mx&1u) << 6u)| ((a2_mb&1u) << 7u)
| ((a2_mx&1u) << 8u)| ((e1_cb&1u) << 9u)| ((e1_ce&1u) << 10u)| ((e2_cb&1u) << 11u)
| ((e2_ce&1u) << 12u)| ((vfix&1u) << 13u)| ((vval&1u) << 14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur, u32 f) {
u32 ba1_=(f >> 0u)&1u,ba2_=(f >> 1u)&1u,be1_=(f >> 2u)&1u,be2_=(f >> 3u)&1u,br_=(f >> 4u)&1u;
u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur >> 16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((cur >> 16u)&0xFFFFULL)|(u32)((cur >> 32u)&0xFFFF0000ULL);
u16 br_m=br_ ? (u16)0xFFFFu : (u16)0u;
u16 a1_mx=((f >> 6u)&1u) ? (u16)0xFFFFu : (u16)0u,A0=((f >> 5u)&1u) ? (u16)0xFFFFu : (u16)(a1_mx&(ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
u16 e2_ce=((f >> 12u)&1u) ? (u16)0xFFFFu : (u16)0u,B0=((f >> 11u)&1u) ? (u16)0xFFFFu : (u16)(e2_ce&(be2_ ? (u16)0x5555u : (u16)0xAAAAu));
u16 a2_mx=((f >> 8u)&1u) ? (u16)0xFFFFu : (u16)0u,C0=(u16)(~(((f >> 7u)&1u) ? (u16)0xFFFFu : (u16)(a2_mx&(ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
u16 e1_ce=((f >> 10u)&1u) ? (u16)0xFFFFu : (u16)0u,D0=(u16)(~(((f >> 9u)&1u) ? (u16)0xFFFFu : (u16)(e1_ce&(be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
u32 vf=(f >> 13u)&1u,vv=(f >> 14u)&1u;
u64 n0=(!vf || vv==0u) ? bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u) : 0ULL;
u64 n1=(!vf || vv!=0u) ? bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u) : 0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext, u32 f) {
u32 ba1_=(f >> 0u)&1u,ba2_=(f >> 1u)&1u,be1_=(f >> 2u)&1u,be2_=(f >> 3u)&1u,br_=(f >> 4u)&1u;
u16 br_m=br_ ? (u16)0xFFFFu : (u16)0u;
u16 a1_mx=((f >> 6u)&1u) ? (u16)0xFFFFu : (u16)0u,A0=((f >> 5u)&1u) ? (u16)0xFFFFu : (u16)(a1_mx&(ba1_ ? (u16)0x00FFu : (u16)0xFF00u));
u16 e2_ce=((f >> 12u)&1u) ? (u16)0xFFFFu : (u16)0u,B0=((f >> 11u)&1u) ? (u16)0xFFFFu : (u16)(e2_ce&(be2_ ? (u16)0x5555u : (u16)0xAAAAu));
u16 a2_mx=((f >> 8u)&1u) ? (u16)0xFFFFu : (u16)0u,C0=(u16)(~(((f >> 7u)&1u) ? (u16)0xFFFFu : (u16)(a2_mx&(ba2_ ? (u16)0x0F0Fu : (u16)0xF0F0u))));
u16 e1_ce=((f >> 10u)&1u) ? (u16)0xFFFFu : (u16)0u,D0=(u16)(~(((f >> 9u)&1u) ? (u16)0xFFFFu : (u16)(e1_ce&(be1_ ? (u16)0x3333u : (u16)0xCCCCu))));
u32 vf=(f >> 13u)&1u,vv=(f >> 14u)&1u;
u64 r0=(!vf || vv==0u) ? bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u) : 0ULL;
u64 r1=(!vf || vv!=0u) ? bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u) : 0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 bit_u32_const(u32 x, u32 idx) {
x=((idx >> 4u)&1u) ? (x >> 16u) : x;
x=((idx >> 3u)&1u) ? (x >> 8u) : x;
x=((idx >> 2u)&1u) ? (x >> 4u) : x;
x=((idx >> 1u)&1u) ? (x >> 2u) : x;
x=(idx&1u) ? (x >> 1u) : x;
return x&1u;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb, u32 e1_ce, u32 e2_cb, u32 e2_ce, u32 ba1, u32 ba2, u32 be1, u32 be2, u32 br, u32 ubit) {
u32 c0=(st6 >> 2u)&1u,c1=(st6 >> 3u)&1u,c2=(st6 >> 4u)&1u,c3=(st6 >> 5u)&1u;
u32 sa1=ba1 + ubit + c0,sa2=ba2 + ubit + c1;
u32 se1=be1 + ubit + c2,se2=be2 + ubit + c3;
u32 sm=(6u + (st6&3u) + (a1_mb^(a1_mx&(sa1&1u))) + (e2_cb^(e2_ce&(se2&1u))))
- ((a2_mb^(a2_mx&(sa2&1u))) + (e1_cb^(e1_ce&(se1&1u))) + br);
if (sm&1u) return 0x80u;
return (((sm >> 1u) - 2u)&3u)|((sa1&2u) << 1u)|((sa2&2u) << 2u)|((se1&2u) << 3u)|((se2&2u) << 4u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u8 vfix, u8 vval) {
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur >> 16u)&0xFFFF0000ULL);
u32 O_lanes=(u32)((st.cur >> 16u)&0xFFFFULL)|(u32)((st.cur >> 32u)&0xFFFF0000ULL);
u8 ba1=(u8)((u8)st.ca1&1u),ba2=(u8)((u8)st.ca2&1u),be1=(u8)((u8)st.ce1&1u),be2=(u8)((u8)st.ce2&1u),br=(u8)((u8)st.rhs&1u);
u16 br_m=br ? (u16)0xFFFFu : (u16)0u;
u16 a1_mx=((u8)((u8)st.a1_mx&1u)) ? (u16)0xFFFFu : (u16)0u;
u16 A0=((u8)((u8)st.a1_mb&1u)) ? (u16)0xFFFFu : (u16)(a1_mx&(ba1 ? (u16)0x00FFu : (u16)0xFF00u));
u16 e2_ce=((u8)((u8)st.e2_ce&1u)) ? (u16)0xFFFFu : (u16)0u;
u16 B0=((u8)((u8)st.e2_cb&1u)) ? (u16)0xFFFFu : (u16)(e2_ce&(be2 ? (u16)0x5555u : (u16)0xAAAAu));
u16 a2_mx=((u8)((u8)st.a2_mx&1u)) ? (u16)0xFFFFu : (u16)0u;
u16 C0=(u16)(~(((u8)((u8)st.a2_mb&1u)) ? (u16)0xFFFFu : (u16)(a2_mx&(ba2 ? (u16)0x0F0Fu : (u16)0xF0F0u))));
u16 e1_ce=((u8)((u8)st.e1_ce&1u)) ? (u16)0xFFFFu : (u16)0u;
u16 D0=(u16)(~(((u8)((u8)st.e1_cb&1u)) ? (u16)0xFFFFu : (u16)(e1_ce&(be1 ? (u16)0x3333u : (u16)0xCCCCu))));
u64 n0=(!vfix || vval==0u) ? bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,0u) : 0ULL;
u64 n1=(!vfix || vval!=0u) ? bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),
(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,1u) : 0ULL;
st.cur=n0|n1;
st.a1_mb >>= 1u;st.a1_mx >>= 1u;st.a2_mb >>= 1u;st.a2_mx >>= 1u;
st.e1_cb >>= 1u;st.e1_ce >>= 1u;st.e2_cb >>= 1u;st.e2_ce >>= 1u;
st.ca1 >>= 1u;st.ca2 >>= 1u;st.ce1 >>= 1u;st.ce2 >>= 1u;st.rhs >>= 1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
bw_stream_t st;
st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;
st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;
st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;
st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;
st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;
st.cur=1ULL << 32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((sh_id==3u)?((X)>>24u):((X)>>28u)))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st, u32 sh_id, u32 uword, u32 nbits) {
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);
u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);
u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k = 0u; k < nbits; k++) {
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if (st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;
c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12
LOCAL_NOINLINE u32 extract_f12_bitslice(lsbeq_t eq_not, u32 use_eq12_cap) {
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;
u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;
u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;
u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;
u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;
u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;
u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=F12_VMASK,vv=F12_VVAL;
u64 cur=1ULL << 32u;
for (u32 b = 0u; b < 32u; b++) {
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if (!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);
e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);
c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u64 lim_e12=use_eq12_cap ? P1_SUP_EQ12 : P2_SUP_RECON_E12;
if (g_sup_eq12 >= lim_e12) return 0u;
g_sup_eq12++;
g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;
g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;
g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;
u32 cnt=0u;
for (u32 m0 = 0u; m0 < 16u && cnt < P1_CAP_I12; m0++) {
u32 ub0=0x50u|(m0&3u)|((m0&4u) << 1u)|((m0&8u) << 4u);
u32 s8=eq12_run_chunk(2u,0u,ub0,8u);if (s8&0x80u) continue;
for (u32 m1 = 0u; m1 < 16u && cnt < P1_CAP_I12; m1++) {
u32 ub1=0xA2u|(m1&1u)|((m1&6u) << 2u)|((m1&8u) << 3u);
u32 s16=eq12_run_chunk(s8,1u,ub1,8u);if (s16&0x80u) continue;
for (u32 m2 = 0u; m2 < 32u && cnt < P1_CAP_I12; m2++) {
u32 ub2=((m2&1u) << 2u)|((m2&30u) << 3u);
u32 s24=eq12_run_chunk(s16,2u,ub2,8u);if (s24&0x80u) continue;
for (u32 m3 = 0u; m3 < 2u && cnt < P1_CAP_I12; m3++) {
u32 ub3=0x8u|m3;
u32 s28=eq12_run_chunk(s24,3u,ub3,4u);if (s28&0x80u) continue;
for (u32 m4 = 0u; m4 < 4u && cnt < P1_CAP_I12; m4++) {
u32 ub4=(m4&1u)|(((m1&1u)^1u) << 1u)|((m4&2u) << 1u)|(((m2 >> 1u)&1u) << 3u);
u32 s32=eq12_run_chunk(s28,4u,ub4,4u);if (s32&0x80u) continue;
u32 uval=ub0|(ub1 << 8u)|(ub2 << 16u)|(ub3 << 24u)|(ub4 << 28u);
wr_r11_10(128u + cnt,~uval);
cnt++;
}
}
}
}
}
return cnt;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b < 32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL) ? 1u : 0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 base_off, u32 out_cap, u32 d_max, u32 max_iters) {
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;
u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;
u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;
u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;
u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;
u64 cur=1ULL << 32u;
for (u32 b = 0u; b < 32u; b++) {
g_ext_reach[b]=cur;
cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
if (!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);
a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);
e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);
e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);
ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step = 0u; step < 32u; step++) {
u32 b=31u - step;
g_ext_valid[b]=vnext;
a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);
a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);
e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);
e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);
ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
u64 rev=bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
vnext=g_ext_reach[b]&rev;
}
if ((vnext&(1ULL << 32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;
g_ext_stk_su[0]=2u;
for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
if (sp == 32u) {
if (vis >= d_max) { high_deg=1u;break;}
vis++;
u32 w=0u - acc;
u32 ok=0u;
if (fmode == 11u) {
ok=(((ds0_add(w,RING_DW11) + RING_DW10)&P1_FIBER_MASK)==0u) ? 1u : 0u;
} else if (fmode == 10u) {
ok=(((ds0_add(w,RING_DW10) + RING_DW9 - B31_DK)&P1_FIBER_MASK)==0u) ? 1u : 0u;
}
if (ok && cnt < out_cap) { wr_r11_10((base_off + cnt)&255u,w);cnt++;}
sp--;
acc <<= 1u;
a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);
a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);
e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);
e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);
ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
continue;
}
u32 packed=(u32)g_ext_stk_su[sp];
u32 u=packed >> 6u;
if (u >= 2u) {
sp--;
if (sp <= 32u) {
acc <<= 1u;
a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);
a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);
e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);
e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);
ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
}
continue;
}
u32 s=packed&63u;
g_ext_stk_su[sp]=(u8)(((u + 1u) << 6u)|s);
u32 c_a1=(s >> 5u)&1u,c_a2=(s >> 4u)&1u,c_e1=(s >> 3u)&1u,c_e2=(s >> 2u)&1u;
u32 sa1=(ca1_w&1u) + u + c_a1,sa2=(ca2_w&1u) + u + c_a2;
u32 se1=(ce1_w&1u) + u + c_e1,se2=(ce2_w&1u) + u + c_e2;
u32 sum_u=6u + (s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if ((sum_u & 1u) == 0u) {
u32 nceq=((sum_u >> 1u) - 2u)&3u;
u32 lane=((sa1 >> 1u) << 3u)|((sa2 >> 1u) << 2u)|((se1 >> 1u) << 1u)|(se2 >> 1u);
u32 sw=(nceq << 4u)|lane;
if (bit_u64_const(g_ext_valid[sp], sw)) {
sp++;
if (sp < 32u) g_ext_stk_su[sp]=(u8)((lane << 2u)|nceq);
acc=(acc >> 1u)|(u << 31u);
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);
a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);
e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);
e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);
ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
}
}
if (high_deg || sp <= 32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4, u32 delta) {
u32 odd=delta&1u;
u32 s2=odd ? (src4 >> 1u) : src4;
u32 out=(s2&1u)|((s2 >> 1u)&2u);
u32 q0=(((delta + odd) >> 1u) - 2u)&3u;
out=(q0&1u) ? (out << 1u) : out;
out=(q0&2u) ? (out << 2u) : out;
return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4, u32 delta) {
u32 odd=delta&1u;
u32 q0=(((delta + odd) >> 1u) - 2u)&3u;
u32 t=(q0&1u) ? (dst4 >> 1u) : dst4;
t=(q0&2u) ? (t >> 2u) : t;
u32 p4=(t&1u)|((t&2u) << 1u);
return odd ? (p4 << 1u) : p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur, u32 p) {
u32 dch_u=p&15u,s0L_b=(p >> 4u)&1u,s0R_b=(p >> 5u)&1u,dw_hi_b=(p >> 6u)&1u;
u32 lo4=cur&0xFu,hi4=(cur >> 4u)&0xFu;
u32 d_00=dch_u + s0L_b - (s0R_b^dw_hi_b);
u32 d_01=dch_u + (s0L_b^1u) - (s0R_b^(dw_hi_b^1u));
u32 d_10=dch_u + s0L_b - (s0R_b^(dw_hi_b^1u));
u32 d_11=dch_u + (s0L_b^1u) - (s0R_b^dw_hi_b);
u32 o00=s3_nib_fwd(lo4,d_00),o01=s3_nib_fwd(lo4,d_01);
u32 o10=s3_nib_fwd(hi4,d_10),o11=s3_nib_fwd(hi4,d_11);
u32 n_lo=o00|(dw_hi_b ? 0u : (o01|o10));
u32 n_hi=o11|(dw_hi_b ? (o01|o10) : 0u);
return n_lo|(n_hi << 4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt, u32 p) {
u32 dch_u=p&15u,s0L_b=(p >> 4u)&1u,s0R_b=(p >> 5u)&1u,dw_hi_b=(p >> 6u)&1u;
u32 n_lo=vnxt&0xFu,n_hi=(vnxt >> 4u)&0xFu;
u32 d_00=dch_u + s0L_b - (s0R_b^dw_hi_b);
u32 d_01=dch_u + (s0L_b^1u) - (s0R_b^(dw_hi_b^1u));
u32 d_10=dch_u + s0L_b - (s0R_b^(dw_hi_b^1u));
u32 d_11=dch_u + (s0L_b^1u) - (s0R_b^dw_hi_b);
u32 t_mid=dw_hi_b ? n_hi : n_lo;
u32 p_lo=s3_nib_bwd(n_lo,d_00)|s3_nib_bwd(t_mid,d_01);
u32 p_hi=s3_nib_bwd(t_mid,d_10)|s3_nib_bwd(n_hi,d_11);
return p_lo|(p_hi << 4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,
u32 base_off, u32 out_cap) {
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;
u32 dW_lo18=dW&0x3FFFFu;
u32 dw_hi_0=dW >> 18u,k_lo_0=K_tgt;
u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo = 0u; lo < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; lo++) {
u32 r_sum=lo + dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum >> 18u;
u32 chR=cR^(mR&(CER - r_lo18)),chL=cL^(mL&(CEL - lo));
u32 s0L=(lo >> 7u)^(lo >> 3u),s0R=(r_lo18 >> 7u)^(r_lo18 >> 3u);
u32 init_s=(cw18 << 2u)|2u;
u32 dp_cur=cw18 ? 0x40u : 0x04u;
u64 dp_lo=0ULL;u32 dp_hi=0u;
u32 dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b = 0u; b < 11u; b++) {
dp_hi=(dp_hi << 8u)|(u32)(dp_lo >> 56u);
dp_lo=(dp_lo << 8u)|(u64)dp_cur;
u32 db=6u + (cr_w&1u) - (cl_w&1u) - (kl_w&1u);
dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u) << 4u)|((sr_w&1u) << 5u)|((dw_w&1u) << 6u));
dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);
cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
if (!dp_cur) continue;
u32 v_cur=dp_cur;
u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step = 0u; step < 11u; step++) {
v_hi=(v_hi << 8u)|(u32)(v_lo >> 56u);
v_lo=(v_lo << 8u)|(u64)v_cur;
dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);
cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
u32 dp_b=(u32)(dp_lo&0xFFULL);
dp_lo=(dp_lo >> 8u)|((u64)(dp_hi&0xFFu) << 56u);
dp_hi >>= 8u;
u32 db=6u + (cr_w&1u) - (cl_w&1u) - (kl_w&1u);
v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u) << 4u)|((sr_w&1u) << 5u)|((dw_w&1u) << 6u));
}
if (!v_cur) continue;
u64 stk_su=(u64)init_s;
u32 sp=0u,hi_acc=0u;
for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES; tot_it++) {
if (sp == 11u) {
tot_leaves++;
u32 base=lo|((hi_acc >> 21u) << 18u);
for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
u32 w=base|(hi3 << 29u);
u32 r=w + dW;
u32 lhs=(cR^(mR&(CER - r))) - (cL^(mL&(CEL - w))) + s0(w) - s0(r);
if (lhs == K_tgt) {
if (n_found < out_cap) { wr_s3((base_off + n_found)&127u,w);n_found++;}
}
}
sp--;
stk_su >>= 5u;
hi_acc <<= 1u;
dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);
cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
continue;
}
u32 top=(u32)(stk_su&31ULL);
u32 wb=top >> 3u;
if (wb >= 2u) {
sp--;
stk_su >>= 5u;
if (sp <= 11u) {
hi_acc <<= 1u;
dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);
cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
}
continue;
}
u32 s=top&7u;
stk_su += 8ULL;
u32 cw=(s >> 2u)&1u;
u32 sr=wb + (dw_w&1u) + cw;
u32 rb=sr&1u,ncw=sr >> 1u;
u32 sum_u=6u + (s&3u) + (cr_w&1u) - (cl_w&1u) - (kl_w&1u)
+ ((sl_w&1u)^wb) - ((sr_w&1u)^rb);
if ((sum_u & 1u) == 0u) {
u32 ns=(ncw << 2u)|(((sum_u >> 1u) - 2u)&3u);
u32 ok_v=(sp < 8u) ? bit_u64_const(v_lo,(sp << 3u)|ns)
: bit_u64_const((u64)v_hi,((sp - 8u) << 3u)|ns);
if (ok_v) {
sp++;
stk_su=(stk_su << 5u)|(u64)ns;
hi_acc=(hi_acc >> 1u)|(wb << 31u);
dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);
cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
}
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
return (be1&1u)|((be2&1u) << 1u)|((br&1u) << 2u)|((c1b&1u) << 3u)
| ((c1e&1u) << 4u)|((c2b&1u) << 5u)|((c2e&1u) << 6u)|((rm&1u) << 7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur, u32 f) {
u32 be1=f&1u,be2=(f >> 1u)&1u,br=(f >> 2u)&1u,c1b=(f >> 3u)&1u;
u32 c1e=(f >> 4u)&1u,c2b=(f >> 5u)&1u,c2e=(f >> 6u)&1u,rm=(f >> 7u)&1u;
u32 nx=0u;
u32 n0=cur&0xFu,n1=(cur >> 4u)&0xFu,n2=(cur >> 8u)&0xFu,n3=(cur >> 12u)&0xFu;
#define F6_TR(src, ce1, ce2, u) do { \
u32 se1=be1 + (u) + (ce1),se2=be2 + (u) + (ce2);\
u32 out4;\
if (rm) { \
u32 del=6u + (c2b^(c2e&(se2&1u))) - (c1b^(c1e&(se1&1u))) - br;\
out4=s3_nib_fwd((src),del);\
} else { \
out4=((src)!=0u) ? 4u : 0u;\
} \
u32 o16=(se2 >> 1u) ? (out4 << 4u) : out4;\
o16=(se1 >> 1u) ? (o16 << 8u) : o16;\
nx |= o16;\
} while (0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);
F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);
F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);
F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt, u32 be1, u32 be2, u32 br, u32 c1b, u32 c1e, u32 c2b, u32 c2e, u32 rm) {
u32 p0=0u,p1=0u,p2=0u,p3=0u;
u32 t0=vnxt&0xFu,t1=(vnxt >> 4u)&0xFu,t2=(vnxt >> 8u)&0xFu,t3=(vnxt >> 12u)&0xFu;
#define F6_BK(outv, ce1, ce2, u) do { \
u32 se1=be1 + (u) + (ce1),se2=be2 + (u) + (ce2);\
u32 nce1=se1 >> 1u,nce2=se2 >> 1u;\
u32 dst=nce1 ? (nce2 ? t3 : t2) : (nce2 ? t1 : t0);\
u32 p4;\
if (rm) { \
u32 del=6u + (c2b^(c2e&(se2&1u))) - (c1b^(c1e&(se1&1u))) - br;\
p4=s3_nib_bwd(dst,del);\
} else { \
p4=((dst&4u)!=0u) ? 0xFu : 0u;\
} \
(outv) |= p4;\
} while (0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);
F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);
F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);
F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1 << 4u)|(p2 << 8u)|(p3 << 12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs) {
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;
u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;
u32 cur=4u;
for (u32 b = 0u; b < 32u; b++) {
cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if (!cur) return 0u;
ce1_w >>= 1u;ce2_w >>= 1u;rhs_w >>= 1u;msk_w >>= 1u;
ec1 >>= 1u;ee1 >>= 1u;ec2 >>= 1u;ee2 >>= 1u;
}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;
u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;
u32 cur=4u;
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
for (u32 b = 0u; b < 32u; b++) {
g_ext_reach[b]=(u64)cur;
cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if (!cur) return res;
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);
ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
u32 vnext=cur;
for (u32 step = 0u; step < 32u; step++) {
u32 b=31u - step;
g_f6_vnext[b]=vnext;
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);
ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,
ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);
}
if ((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;
g_f6_stk_su[0]=2u;
for (u32 iter = 0u; iter < P1_W6_DFS_ITERS && sp <= 32u && vis < P1_W6_DFS_CAP; iter++) {
if (sp == 32u) {
vis++;
u32 w6=0u - acc;
if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) {
res.ok=1u;res.w=w6;return res;
}
sp--;acc <<= 1u;
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);
ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
continue;
}
u32 packed=(u32)g_f6_stk_su[sp];
u32 u=packed >> 4u;
if (u >= 2u) {
sp--;
if (sp <= 32u) {
acc <<= 1u;
ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);
ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
}
continue;
}
u32 s=packed&15u;
g_f6_stk_su[sp]=(u8)(((u + 1u) << 4u)|s);
u32 c_e1=(s >> 3u)&1u,c_e2=(s >> 2u)&1u;
u32 se1=(ce1_w&1u) + u + c_e1,se2=(ce2_w&1u) + u + c_e2;
u32 sum_u=6u + (s&3u) + ((ec2&1u)^((ee2&1u)&(se2&1u)))
- ((ec1&1u)^((ee1&1u)&(se1&1u))) - (rhs_w&1u);
u32 rm=msk_w&1u;
if (!rm || (sum_u & 1u) == 0u) {
u32 ns=((se1 >> 1u) << 3u)|((se2 >> 1u) << 2u)|(rm ? (((sum_u >> 1u) - 2u)&3u) : 2u);
if (bit_u16_const(g_f6_vnext[sp], ns)) {
sp++;
if (sp < 32u) g_f6_stk_su[sp]=(u8)ns;
acc=(acc >> 1u)|(u << 31u);
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);
ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
}
}
if (sp <= 32u) res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE ver_res_t verify_phase1_core(void) {
ver_res_t vr;vr.ok=0u;vr.A0=0u;vr.B0=0u;
state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9];
u32 ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9];
u32 qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r = 4u; r < 16u; r++) {
u32 kr=sha256_k40_at(r);
stL=sha256_round_val(stL,ql0,kr);
stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,RING_W16_REF,SHA256_K40_16);
stR=sha256_round_val(stR,RING_W16_REF + B31_DK,SHA256_K40_16);
u32 bad=0u;
bad |= (stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad |= ((stL.w[0]&CORE_XA)^RING_APM)|((stL.w[1]&CORE_XA)^RING_APM);
bad |= ((stL.w[4]&CORE_ME4_2Q)^CORE_VE4_2Q);
bad |= ((stL.w[2]&CORE_M_A19)^CORE_A1_19)|((stR.w[2]&CORE_M_A19)^CORE_A2_19)|((stL.w[2]^stR.w[2])^CORE_M_A19);
bad |= ((stL.w[3]^stR.w[3])^B31_DK);
bad |= ((stL.w[5]&CORE_M_E20)^CORE_E1_20)|((stR.w[5]&CORE_M_E20)^CORE_E2_20)|((stL.w[5]^stR.w[5])^CORE_M_E20);
bad |= ((stL.w[6]&CORE_M_E19)^CORE_E1_19)|((stR.w[6]&CORE_M_E19)^CORE_E2_19)|((stL.w[6]^stR.w[6])^CORE_M_E19);
bad |= ((stL.w[7] - stR.w[7])^CORE_DE18);
bad |= ((stL.w[0] - RING_W16_REF)^RING_CA)|((stL.w[4] - RING_W16_REF)^RING_CE);
bad |= ((stL.w[1]&CG25_MASK_U0)^CG25_VAL_U0)|((stL.w[5]&CG25_MASK_U2)^CG25_VAL_U2)|((stR.w[7]&CG25_MASK_U4)^CG25_MASK_U4);
bad |= ((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if (bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3];
u32 st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r = 0u; r < 4u; r++) {
u32 _t1=st0 - cold_S0(st1) - cold_MAJ(st1,st2,st3);
u32 _nh=_t1 - cold_S1(st5) - cold_CH(st5,st6,st7) - sha256_k40_at(3u - r);
st0=st1;st1=st2;st2=st3;st3=st4 - _t1;
st4=st5;st5=st6;st6=st7;st7=_nh;
}
u32 A0=st0,B0=st1;
u32 a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1) + cold_MAJ(a1,A0,B0);
u32 cv2=e2s - a2 + T2_1;
u32 T2_0=cold_S0(A0) + cold_MAJ(A0,B0,cv2);
u32 cv3=e1s - a1 + T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0];
u32 ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r = 0u; r < 4u; r++) {
u32 kr=sha256_k40_at(r);
u32 _t2=cold_S0(sst.w[0]) + cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0 - _t2;
u32 _wr=_t1 - sst.w[7] - cold_S1(sst.w[4]) - cold_CH(sst.w[4],sst.w[5],sst.w[6]) - kr;
sst=sha256_round_val(sst,_wr,kr);
ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;
tg0=tg1;tg1=tg2;tg2=tg3;
}
ml0=RING_W16_REF - s1(g_recon_tmp.wl.w[14]) - g_recon_tmp.wl.w[9] - s0(ml1);
u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11];
u32 ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11];
u32 mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u;
u32 m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5]) ? P1_FIBER_MASK : 0u;
for (u32 t = 16u; t < 27u; t++) {
u32 nwl=s1(ml14) + ml9 + s0(ml1) + ml0;
u32 nwr=s1(mr14) + mr9 + s0(mr1) + mr0;
u32 d=nwr - nwl;
if (t==16u) sbad |= (d^B31_DK)&P1_FIBER_MASK;
else if (t < 20u) sbad |= d&P1_FIBER_MASK;
else if (t < 25u) sbad |= d&m20;
else if (t==25u) sbad |= (d^B31_DK)&m20;
else sbad |= d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;
ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;
mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
u32 y12=cold_ds0(g_recon_tmp.wl.w[12],RING_DW12) + RING_DW11;
u32 f12_ok=0u;
if (((y12 + IMG_DS1_B31_0)&P1_FIBER_MASK)==0u || ((y12 + IMG_DS1_B31_1)&P1_FIBER_MASK)==0u
|| ((y12 + IMG_DS1_B31_2)&P1_FIBER_MASK)==0u || ((y12 + IMG_DS1_B31_3)&P1_FIBER_MASK)==0u
|| ((y12 + IMG_DS1_B31_4)&P1_FIBER_MASK)==0u || ((y12 + IMG_DS1_B31_5)&P1_FIBER_MASK)==0u
|| ((y12 + IMG_DS1_B31_6)&P1_FIBER_MASK)==0u || ((y12 + IMG_DS1_B31_7)&P1_FIBER_MASK)==0u) f12_ok=1u;
if (!f12_ok) sbad |= 1u;
sbad |= (cold_ds0(g_recon_tmp.wl.w[13],RING_DW13) + RING_DW12)&P1_FIBER_MASK;
sbad |= (cold_ds0(g_recon_tmp.wl.w[14],RING_DW14) + RING_DW13)&P1_FIBER_MASK;
sbad |= (cold_ds0(g_recon_tmp.wl.w[15],RING_DW15) + RING_DW14)&P1_FIBER_MASK;
sbad |= (cold_ds0(RING_W16_REF,B31_DK) + RING_DW15)&P1_FIBER_MASK;
if (sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;
return vr;
}
LOCAL_NOINLINE u32 dedup_check_blk8_57(u32 w, u32 a38_cv, u32 a39_lo16, u32 a39_b16, u32 a39_hi8) {
u32 dup=0u,base_m=w << 3u,hi_off=(w&3u) << 1u;
blk8_u32_t a38_blk=g_c_A38[w];
blk8_u32_t p2_blk=g_pay2[w];
blk8_u32_t p3_blk=g_pay3[w];
blk8_u32_t hi_blk=g_a39_hi8[w >> 2u];
for (u32 l = 0u; l < 8u; l++) {
u32 av=sel8_u32(a38_blk,l);
u32 b16=sel8_u32(p2_blk,l) >> 31u;
u32 pv=sel8_u32(p3_blk,l) >> 16u;
u32 hw=sel8_u32(hi_blk,hi_off|(l >> 2u));
u32 s=l&3u;
u32 hv=(s==0u) ? (hw&0xFFu) : ((s==1u) ? ((hw >> 8u)&0xFFu) : ((s==2u) ? ((hw >> 16u)&0xFFu) : (hw >> 24u)));
if ((base_m + l) < g_ncores && av==a38_cv && pv==a39_lo16 && b16==a39_b16 && hv==a39_hi8) dup=1u;
}
return dup;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
u32 EL9=g_surv_f12.EL9_b - g_surv_f12.w13,ER9=g_surv_f12.ER9_b - g_surv_f12.w13;
u32 AL5=EL9 - g_surv_f12.T1_9_L,AR5=ER9 - g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb - cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5);
u32 T1_8_R=g_surv_f12.T1_8_Rb - cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb - cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9);
u32 CE8_R=g_surv_f12.CE8_Rb - cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L - g_surv_f12.w12,ER8=CE8_R - (g_surv_f12.w12 + RING_DW12);
u32 AL4=EL8 - T1_8_L,AR4=ER8 - T1_8_R;
u32 T1_7_L=g_surv_f12.AL7 - cold_S0(g_surv_f12.AL6) - cold_MAJ(g_surv_f12.AL6,AL5,AL4);
u32 T1_7_R=g_surv_f12.AR7 - cold_S0(g_surv_f12.AR6) - cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L - cold_S1(g_surv_f12.EL10) - cold_CH(g_surv_f12.EL10,EL9,EL8) - SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R - cold_S1(g_surv_f12.ER10) - cold_CH(g_surv_f12.ER10,ER9,ER8) - SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6 - g_surv_f12.AL6) - (cold_S0(AR5) - cold_S0(AL5))) - ((g_surv_f12.T1_10_R - g_surv_f12.T1_10_L) - (cold_S1(ER9) - cold_S1(EL9)) - RING_DW10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R - T1_7_R - RING_DW11,CE7_L - T1_7_L,CE7_R - RING_DW11,CE7_L,rhs11};
if (!bitwave_lsb_exists_full(eq11)) return 0u;
u64 lim_ext11=mode_recon ? P2_SUP_RECON_E11 : P1_SUP_EXT11;
u64 lim_bwe10=mode_recon ? P2_SUP_RECON_B10 : P1_SUP_BW_EQ10;
u64 lim_eq10=mode_recon ? P2_SUP_RECON_E10 : P1_SUP_EQ10;
u64 lim_s3c=mode_recon ? P2_SUP_RECON_S3C : P1_SUP_S3_CALLS;
u64 lim_ch2=mode_recon ? P2_SUP_RECON_CH2 : P1_SUP_CHEQ2;
u64 lim_r5=mode_recon ? P2_SUP_RECON_R5 : P1_SUP_R5;
if (g_sup_ext11 >= lim_ext11) return 0u;
g_sup_ext11++;
u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
if (n11==0u) return 0u;
for (u32 i11=0u;i11 < n11 && i11 < P1_CAP_I11 && g_sup_bw_eq10 < lim_bwe10 && g_sup_eq10 < lim_eq10
&& g_sup_s3_calls < lim_s3c && g_sup_cheq2 < lim_ch2 && g_sup_r5 < lim_r5; i11++) {
u32 w11=rd_r11_10(i11);
u32 EL7=CE7_L - w11,ER7=CE7_R - (w11 + RING_DW11);
u32 AL3=EL7 - T1_7_L,AR3=ER7 - T1_7_R;
if (AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6 - cold_S0(AL5) - cold_MAJ(AL5,AL4,AL3);
u32 T1_6_R=g_surv_f12.AR6 - cold_S0(AR5) - cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L - cold_S1(EL9) - cold_CH(EL9,EL8,EL7) - SHA256_K40_10;
u32 CE6_R=g_surv_f12.T1_10_R - cold_S1(ER9) - cold_CH(ER9,ER8,ER7) - SHA256_K40_10;
u32 rhs10=((AR5 - AL5) - (cold_S0(AR4) - cold_S0(AL4))) - ((g_surv_f12.T1_9_R - g_surv_f12.T1_9_L) - (cold_S1(ER8) - cold_S1(EL8)) - RING_DW9);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R - T1_6_R - RING_DW10,CE6_L - T1_6_L,CE6_R - RING_DW10,CE6_L,rhs10};
g_sup_bw_eq10++;
if (!bitwave_lsb_exists_full(eq10)) continue;
g_sup_eq10++;
u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for (u32 i10=0u;i10 < n10 && i10 < P1_CAP_I10 && g_sup_s3_calls < lim_s3c
&& g_sup_cheq2 < lim_ch2 && g_sup_r5 < lim_r5; i10++) {
u32 w10=rd_r11_10(64u + i10);
u32 EL6=CE6_L - w10,ER6=CE6_R - (w10 + RING_DW10);
u32 AL2=EL6 - T1_6_L,AR2=ER6 - T1_6_R;
if (AL2!=AR2) continue;
u32 T1_5_L=AL5 - cold_S0(AL4) - cold_MAJ(AL4,AL3,AL2);
u32 T1_5_R=AR5 - cold_S0(AR4) - cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L - cold_S1(EL8) - cold_CH(EL8,EL7,EL6) - SHA256_K40_9;
u32 CE5_R=g_surv_f12.T1_9_R - cold_S1(ER8) - cold_CH(ER8,ER7,ER6) - SHA256_K40_9;
if ((CE5_R - CE5_L - RING_DW9)!=(T1_5_R - T1_5_L)) continue;
u32 s3_tup=0u;
u32 K9=(T1_8_R - T1_8_L) - (cold_S1(ER7) - cold_S1(EL7)) - RING_DW4;
g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,RING_DW9,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9 < n9 && s3_tup < P1_S3_BTUP && g_sup_s3_calls < lim_s3c
&& g_sup_cheq2 < lim_ch2 && g_sup_r5 < lim_r5; i9++) {
u32 w9=rd_s3(i9),w9_R=w9 + RING_DW9,dW8=0u - cold_ds0(w9,RING_DW9);
u32 EL5=CE5_L - w9,ER5=CE5_R - w9_R,A1=EL5 - T1_5_L;
u32 T1_4_L=AL4 - cold_S0(AL3) - cold_MAJ(AL3,AL2,A1);
u32 T1_4_R=AR4 - cold_S0(AR3) - cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L - cold_S1(EL7) - cold_CH(EL7,EL6,EL5) - SHA256_K40_8;
u32 CE4_R=T1_8_R - cold_S1(ER7) - cold_CH(ER7,ER6,ER5) - SHA256_K40_8;
if ((CE4_R - CE4_L - dW8)!=(T1_4_R - T1_4_L)) continue;
u32 K8=(T1_7_R - T1_7_L) - (cold_S1(ER6) - cold_S1(EL6)) - B31_DK;
g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8 < n8 && s3_tup < P1_S3_BTUP && g_sup_s3_calls < lim_s3c
&& g_sup_cheq2 < lim_ch2 && g_sup_r5 < lim_r5; i8++) {
u32 w8=rd_s3(32u + i8),w8_R=w8 + dW8,dW7=B31_DK - cold_ds0(w8,dW8);
u32 EL4=CE4_L - w8,ER4=CE4_R - w8_R;
if ((ER4 - EL4)!=RING_DW4) continue;
u32 rhs6=(T1_5_R - T1_5_L) - (cold_S1(ER4) - cold_S1(EL4));
if ((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4 - T1_4_L;
u32 CE3_L=T1_7_L - cold_S1(EL6) - cold_CH(EL6,EL5,EL4) - SHA256_K40_7;
u32 CE3_R=T1_7_R - cold_S1(ER6) - cold_CH(ER6,ER5,ER4) - SHA256_K40_7;
if ((CE3_R - CE3_L)!=dW7) continue;
u32 K7=(T1_6_R - T1_6_L) - (cold_S1(ER5) - cold_S1(EL5)) + RING_DW15;
g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7 < n7 && s3_tup < P1_S3_BTUP && g_sup_cheq2 < lim_ch2
&& g_sup_r5 < lim_r5; i7++) {
u32 w7=rd_s3(64u + i7),w7_R=w7 + dW7,dW6=0u - RING_DW15 - cold_ds0(w7,dW7);
u32 E3=CE3_L - w7;
u32 CE2_L=T1_6_L - cold_S1(EL5) - cold_CH(EL5,EL4,E3) - SHA256_K40_6;
u32 CE2_R=T1_6_R - cold_S1(ER5) - cold_CH(ER5,ER4,E3) - SHA256_K40_6;
if ((CE2_R - CE2_L)!=dW6) continue;
s3_tup++;
g_sup_cheq2++;
if (!cheq2_exists(ER4,EL4,E3,CE2_R - dW6,CE2_L,rhs6)) continue;
g_sup_r5++;
root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R - dW6,CE2_L,rhs6,dW6);
if (!r6.ok) continue;
u32 w6=r6.w,w6_R=w6 + dW6;
u32 E2=CE2_L - w6;
u32 dW5_res=rhs6 - (cold_CH(ER4,E3,E2) - cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L - cold_S1(EL4) - cold_CH(EL4,E3,E2) - SHA256_K40_5) - RING_W5_REF;
u32 E0=(T1_4_L - cold_S1(E3) - cold_CH(E3,E2,E1) - SHA256_K40_4) - RING_W4_REF;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[0]=0u;g_recon_tmp.wl.w[1]=0u;g_recon_tmp.wl.w[2]=0u;g_recon_tmp.wl.w[3]=0u;
g_recon_tmp.wl.w[4]=RING_W4_REF;g_recon_tmp.wl.w[5]=RING_W5_REF;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;
g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;
g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=RING_W14_L;g_recon_tmp.wl.w[15]=RING_W15_L;
g_recon_tmp.wr.w[0]=0u;g_recon_tmp.wr.w[1]=0u;g_recon_tmp.wr.w[2]=0u;g_recon_tmp.wr.w[3]=0u;
g_recon_tmp.wr.w[4]=RING_W4_REF+RING_DW4;g_recon_tmp.wr.w[5]=RING_W5_REF+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;
g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+RING_DW10;g_recon_tmp.wr.w[11]=w11+RING_DW11;
g_recon_tmp.wr.w[12]=g_surv_f12.w12+RING_DW12;g_recon_tmp.wr.w[13]=g_surv_f12.w13+RING_DW13;g_recon_tmp.wr.w[14]=RING_W14_L+RING_DW14;g_recon_tmp.wr.w[15]=RING_W15_L+RING_DW15;
ver_res_t vr=verify_phase1_core();
if (!vr.ok) continue;
if (mode_recon) {
if (vr.A0 == A0_tgt && vr.B0 == B0_tgt) {
g_recon_tmp.ok=1u;g_recon_tmp.A0=vr.A0;g_recon_tmp.B0=vr.B0;
return 1u;
}
continue;
}
u32 A39_cv=vr.A0 - SHA256_IV_0,A38_cv=vr.B0 - SHA256_IV_1;
u32 a39_lo17=A39_cv&0x1FFFFu,a39_hi8=(A39_cv >> 17u)&0xFFu;
u32 dup=0u;
for (u32 w = 0u; w < R40_CORE_W256; w++) {
dup |= dedup_check_blk8_57(w,A38_cv,a39_lo17&0xFFFFu,a39_lo17 >> 16u,a39_hi8);
}
if (!dup && g_ncores < R40_MAX_CORES) {
core112_t pk=pack_core112(g_surv_f12.win_hi,g_surv_f12.win_lo,g_surv_f12.sub,g_surv_f12.blk,g_surv_f12.pair,g_surv_f12.half,g_surv_f12.idx,a39_lo17);
wr_core_slot(g_ncores,A38_cv,a39_hi8,pk);
g_ncores++;
}
return 1u;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 on_f13_root(u32 w13, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
if (!mode_recon) {
if (g_win_f13 >= P1_CAP_F13_WIN || g_win_f12 >= P1_CAP_F12_BW) return 0u;
g_win_f13++;
} else if (g_sup_f12_p2 >= P2_SUP_RECON_F12 || g_sup_r5 >= P2_SUP_RECON_R5) {
return 0u;
}
u32 EL9_b=g_eq13_ctx.EL9_b1 - 1u,ER9_b=g_eq13_ctx.ER9_b1 - 1u;
u32 T1_8_Lb=g_eq13_ctx.AL8 - g_eq13_ctx.s0_AL7,T1_8_Rb=g_eq13_ctx.AR8 - g_eq13_ctx.s0_AR7;
u32 CE8_Lb=g_eq13_ctx.T1_12_L - g_eq13_ctx.s1_EL11 - SHA256_K40_12,CE8_Rb=g_eq13_ctx.T1_12_R - g_eq13_ctx.s1_ER11 - SHA256_K40_12;
u32 EL9=EL9_b - w13,ER9=ER9_b - w13;
u32 AL5=EL9 - g_eq13_ctx.T1_9_L,AR5=ER9 - g_eq13_ctx.T1_9_R;
u32 T1_8_L=T1_8_Lb - cold_MAJ(g_eq13_ctx.AL7,g_eq13_ctx.AL6,AL5),T1_8_R=T1_8_Rb - cold_MAJ(g_eq13_ctx.AR7,g_eq13_ctx.AR6,AR5);
u32 CE8_L=CE8_Lb - cold_CH(g_eq13_ctx.EL11,g_eq13_ctx.EL10,EL9),CE8_R=CE8_Rb - cold_CH(g_eq13_ctx.ER11,g_eq13_ctx.ER10,ER9);
u32 rhs12=((g_eq13_ctx.AR7 - g_eq13_ctx.AL7) - (cold_S0(g_eq13_ctx.AR6) - cold_S0(g_eq13_ctx.AL6))) - ((g_eq13_ctx.T1_11_R - g_eq13_ctx.T1_11_L) - (cold_S1(g_eq13_ctx.ER10) - cold_S1(g_eq13_ctx.EL10)) - RING_DW11);
lsbeq_t eq12_not={g_eq13_ctx.AR6,AR5,g_eq13_ctx.AL6,AL5,g_eq13_ctx.ER10,ER9,g_eq13_ctx.EL10,EL9,
(CE8_R - T1_8_R - RING_DW12) + 1u,(CE8_L - T1_8_L) + 1u,(CE8_R - RING_DW12) + 1u,CE8_L + 1u,rhs12};
u32 n12=extract_f12_bitslice(eq12_not,mode_recon ? 0u : 1u);
if (n12==0u) return 0u;
g_surv_f12.AL8=g_eq13_ctx.AL8;g_surv_f12.AR8=g_eq13_ctx.AR8;g_surv_f12.AL7=g_eq13_ctx.AL7;g_surv_f12.AR7=g_eq13_ctx.AR7;
g_surv_f12.AL6=g_eq13_ctx.AL6;g_surv_f12.AR6=g_eq13_ctx.AR6;g_surv_f12.EL11=g_eq13_ctx.EL11;g_surv_f12.ER11=g_eq13_ctx.ER11;
g_surv_f12.EL10=g_eq13_ctx.EL10;g_surv_f12.ER10=g_eq13_ctx.ER10;
g_surv_f12.T1_12_L=g_eq13_ctx.T1_12_L;g_surv_f12.T1_12_R=g_eq13_ctx.T1_12_R;g_surv_f12.T1_11_L=g_eq13_ctx.T1_11_L;g_surv_f12.T1_11_R=g_eq13_ctx.T1_11_R;
g_surv_f12.T1_10_L=g_eq13_ctx.T1_10_L;g_surv_f12.T1_10_R=g_eq13_ctx.T1_10_R;g_surv_f12.T1_9_L=g_eq13_ctx.T1_9_L;g_surv_f12.T1_9_R=g_eq13_ctx.T1_9_R;
g_surv_f12.T1_8_Lb=T1_8_Lb;g_surv_f12.T1_8_Rb=T1_8_Rb;g_surv_f12.CE8_Lb=CE8_Lb;g_surv_f12.CE8_Rb=CE8_Rb;
g_surv_f12.EL9_b=EL9_b;g_surv_f12.ER9_b=ER9_b;
g_surv_f12.win_lo=g_eq13_ctx.win_lo;g_surv_f12.win_hi=g_eq13_ctx.win_hi;g_surv_f12.sub=g_eq13_ctx.sub;g_surv_f12.blk=g_eq13_ctx.blk;
g_surv_f12.pair=g_eq13_ctx.pair;g_surv_f12.half=g_eq13_ctx.half;g_surv_f12.idx=g_eq13_ctx.idx;
g_surv_f12.w13=w13;
for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && (mode_recon ? (g_sup_f12_p2 < P2_SUP_RECON_F12) : (g_win_f12 < P1_CAP_F12_BW)); i12++) {
g_surv_f12.w12=rd_r11_10(128u + i12);g_surv_f12.i12=i12;
if (mode_recon) g_sup_f12_p2++;else g_win_f12++;
if (close_f12_inner(mode_recon,A0_tgt,B0_tgt)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 eq13_hi20_suffix(u32 s19, u32 w_lo19, u32 sheet, u32 w16, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
u32 w0=w_lo19&1u,w1=(w_lo19 >> 1u)&1u,w2=(w_lo19 >> 2u)&1u;
u32 w6=(w_lo19 >> 6u)&1u,w8=(w_lo19 >> 8u)&1u;
u32 w20=w1^1u,w21=w6^1u,w22=w1^1u,w23=w8,w28=w0,w29=w1;
u32 w27=(sheet==2u) ? w1 : (w16^1u);
u32 w31=(sheet==2u) ? 1u : (w1^w16);
u32 w25_lo=(sheet==2u) ? w1 : 0u,w25_hi=(sheet==2u) ? (w1 + 1u) : 2u;
u32 w30_lo=(sheet==0u) ? 0u : w2,w30_hi=(sheet==0u) ? 2u : (w2 + 1u);
u32 w19=0u,w25=w25_lo,w30=w30_lo,s25=0x80u,s30=0x80u,b19=0u,b25=0u,d=0u;
while (1) {
u32 st_in,wb,nb;
if (d == 0u) {
if (w19 >= 2u) return 0u;
b19=w19|(w20<<1u)|(w21<<2u)|(w22<<3u)|(w23<<4u)|(1u<<5u);
st_in=s19;wb=b19;nb=6u;
} else if (d == 1u) {
if (w25 >= w25_hi) { w19++;d=0u;continue;}
b25=w25|(w27<<2u)|(w28<<3u)|(w29<<4u);
st_in=s25;wb=b25;nb=5u;
} else {
if (w30 >= w30_hi) { w25++;d=1u;continue;}
st_in=s30;wb=w30|(w31<<1u);nb=2u;
}
#define SH_SFX(X) ((d == 0u) ? ((X) >> 19u) : ((d == 1u) ? ((X) >> 25u) : ((X) >> 30u)))
u32 _a1m=SH_SFX(g_eq13_ctx.w.a1_mb),_a1x=SH_SFX(g_eq13_ctx.w.a1_mx);
u32 _a2m=SH_SFX(g_eq13_ctx.w.a2_mb),_a2x=SH_SFX(g_eq13_ctx.w.a2_mx);
u32 _e1b=SH_SFX(g_eq13_ctx.w.e1_cb),_e1e=SH_SFX(g_eq13_ctx.w.e1_ce);
u32 _e2b=SH_SFX(g_eq13_ctx.w.e2_cb),_e2e=SH_SFX(g_eq13_ctx.w.e2_ce);
u32 _c1=SH_SFX(g_eq13_ctx.w.ca1),_c2=SH_SFX(g_eq13_ctx.w.ca2);
u32 _ce1=SH_SFX(g_eq13_ctx.w.ce1),_ce2=SH_SFX(g_eq13_ctx.w.ce2),_rw=SH_SFX(g_eq13_ctx.w.rhs);
#undef SH_SFX
u32 _st=st_in,_wb=wb;
for (u32 _k = 0u; _k < nb; _k++) {
if (!mode_recon && (g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if (!mode_recon) LFSR4_TICK(g_blk_hi20_l4,g_blk_hi20_hi);
_st=eq13_step_u(_st,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_wb&1u)^1u);
if (_st&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;
_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;_wb>>=1u;
}
if (d == 0u) {
if (_st&0x80u) { w19++;} else { s25=_st;w25=w25_lo;d=1u;}
} else if (d == 1u) {
if (_st&0x80u) { w25++;} else { s30=_st;w30=w30_lo;d=2u;}
} else {
if (!(_st & 0x80u)) {
u32 wfull=w_lo19|(b19 << 19u)|(b25 << 25u)|(wb << 30u);
if (on_f13_root(wfull,mode_recon,A0_tgt,B0_tgt)) return 1u;
}
w30++;
}
}
}
LOCAL_NOINLINE u32 eq13_hi20_dfs(u32 st12, u32 w_lo12, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
u32 w0=w_lo12&1u,w1=(w_lo12 >> 1u)&1u;
for (u32 sh = 0u; sh < 3u; sh++) {
u32 w12=(sh==0u) ? 1u : 0u;
u32 w13_lo=(sh==1u) ? 1u : 0u,w13_hi=(sh==0u) ? 2u : (w13_lo + 1u);
u32 w14=(sh==0u) ? 0u : ((sh==1u) ? 1u : (w1^1u));
u32 w16_lo=(sh==2u) ? (w1^1u) : 0u,w16_hi=(sh==2u) ? (w16_lo + 1u) : 2u;
u32 w17_lo=(sh==0u) ? 0u : (w0^1u),w17_hi=(sh==0u) ? 2u : (w17_lo + 1u);
u32 w13=w13_lo,w15=0u,w16=w16_lo,w17=w17_lo,s15=0x80u,s17=0x80u,b12=0u,b15=0u,d=0u;
while (1) {
u32 st_in,wb,nb;
if (d == 0u) {
if (w13 >= w13_hi) break;
b12=w12|(w13 << 1u)|(w14 << 2u);
st_in=st12;wb=b12;nb=3u;
} else if (d == 1u) {
if (w16 >= w16_hi) { w16=w16_lo;w15++;}
if (w15 >= 2u) { w13++;d=0u;continue;}
b15=w15|(w16 << 1u);
st_in=s15;wb=b15;nb=2u;
} else {
if (w17 >= w17_hi) { w16++;d=1u;continue;}
st_in=s17;wb=w17|2u;nb=2u;
}
#define SH_DFS(X) ((d == 0u) ? ((X) >> 12u) : ((d == 1u) ? ((X) >> 15u) : ((X) >> 17u)))
u32 _a1m=SH_DFS(g_eq13_ctx.w.a1_mb),_a1x=SH_DFS(g_eq13_ctx.w.a1_mx);
u32 _a2m=SH_DFS(g_eq13_ctx.w.a2_mb),_a2x=SH_DFS(g_eq13_ctx.w.a2_mx);
u32 _e1b=SH_DFS(g_eq13_ctx.w.e1_cb),_e1e=SH_DFS(g_eq13_ctx.w.e1_ce);
u32 _e2b=SH_DFS(g_eq13_ctx.w.e2_cb),_e2e=SH_DFS(g_eq13_ctx.w.e2_ce);
u32 _c1=SH_DFS(g_eq13_ctx.w.ca1),_c2=SH_DFS(g_eq13_ctx.w.ca2);
u32 _ce1=SH_DFS(g_eq13_ctx.w.ce1),_ce2=SH_DFS(g_eq13_ctx.w.ce2),_rw=SH_DFS(g_eq13_ctx.w.rhs);
#undef SH_DFS
u32 _st=st_in,_wb=wb;
for (u32 _k = 0u; _k < nb; _k++) {
if (!mode_recon && (g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if (!mode_recon) LFSR4_TICK(g_blk_hi20_l4,g_blk_hi20_hi);
_st=eq13_step_u(_st,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_wb&1u)^1u);
if (_st&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;
_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;_wb>>=1u;
}
if (d == 0u) {
if (_st&0x80u) { w13++;} else { s15=_st;w15=0u;w16=w16_lo;d=1u;}
} else if (d == 1u) {
if (_st&0x80u) { w16++;} else { s17=_st;w17=w17_lo;d=2u;}
} else {
if (!(_st & 0x80u)) {
u32 wl=w_lo12|(b12 << 12u)|(b15 << 15u)|(wb << 17u);
if (eq13_hi20_suffix(_st,wl,sh,w16,mode_recon,A0_tgt,B0_tgt)) return 1u;
}
w17++;
}
}
}
return 0u;
}
LOCAL_NOINLINE void lazy_eval_full32_to_ctx(u32 A15, u32 AL14, u32 EL15, u32 EL14, u32 ER13, u32 AL13) {
const u32 A16_M=(RING_CA + RING_W16_REF) - (SHA256_K40_16 + RING_W16_REF);
const u32 E16_M=(RING_CE + RING_W16_REF) - (SHA256_K40_16 + RING_W16_REF);
const u32 KW15L=SHA256_K40_15 + RING_W15_L,KW15R=SHA256_K40_15 + RING_W15_L + RING_DW15;
const u32 KW14L=SHA256_K40_14 + RING_W14_L,KW14R=SHA256_K40_14 + RING_W14_L + RING_DW14;
const u32 KW13R=SHA256_K40_13 + RING_DW13;
u32 AR14=(AL14&~CORE_M_A19)|CORE_A2_19;
u32 ER15=(EL15&~CORE_M_E20)|CORE_E2_20;
u32 ER14=EL14&~CORE_M_E19;
u32 EL13=ER13^0x80000200u,AR13=AL13^B31_DK;
u32 a16s=A16_M - S0(A15);
u32 T16aL=a16s - MAJ(A15,AL14,AL13),T16aRp=a16s - MAJ(A15,AR14,AR13),T16aR=T16aRp^B31_DK;
u32 AL12=E16_M - T16aL,AR12=E16_M - T16aRp;
u32 EL12=(T16aL - CH(EL15,EL14,EL13)) - S1(EL15),ER12=(T16aR - CH(ER15,ER14,ER13)) - S1(ER15);
u32 T15L=A15 - (S0(AL14) + MAJ(AL14,AL13,AL12)),T15R=A15 - (S0(AR14) + MAJ(AR14,AR13,AR12));
u32 AL11=EL15 - T15L,AR11=ER15 - T15R;
u32 EL11=T15L - (KW15L + S1(EL14)) - CH(EL14,EL13,EL12),ER11=T15R - (KW15R + S1(ER14)) - CH(ER14,ER13,ER12);
u32 AL10=(EL14 - AL14) + S0(AL13) + MAJ(AL13,AL12,AL11),AR10=(ER14 - AR14) + S0(AR13) + MAJ(AR13,AR12,AR11);
u32 EL10=(EL14 - AL10) - (KW14L + S1(EL13)) - CH(EL13,EL12,EL11),ER10=(ER14 - AR10) - (KW14R + S1(ER13)) - CH(ER13,ER12,ER11);
u32 T13L=AL13 - (S0(AL12) + MAJ(AL12,AL11,AL10)),T13R=AR13 - (S0(AR12) + MAJ(AR12,AR11,AR10));
u32 AL9=EL13 - T13L,AR9=ER13 - T13R;
u32 T12L=AL12 - (S0(AL11) + MAJ(AL11,AL10,AL9)),T12R=AR12 - (S0(AR11) + MAJ(AR11,AR10,AR9));
u32 AL8=EL12 - T12L,AR8=ER12 - T12R;
u32 T11L=AL11 - (S0(AL10) + MAJ(AL10,AL9,AL8)),T11R=AR11 - (S0(AR10) + MAJ(AR10,AR9,AR8));
u32 AL7=EL11 - T11L,AR7=ER11 - T11R;
u32 T10L=AL10 - (S0(AL9) + MAJ(AL9,AL8,AL7)),T10R=AR10 - (S0(AR9) + MAJ(AR9,AR8,AR7));
u32 AL6=EL10 - T10L,AR6=ER10 - T10R;
u32 T9L=AL9 - (S0(AL8) + MAJ(AL8,AL7,AL6)),T9R=AR9 - (S0(AR8) + MAJ(AR8,AR7,AR6));
u32 EL9_b1=T13L - (SHA256_K40_13 - 1u) - S1(EL12) - CH(EL12,EL11,EL10);
u32 ER9_b1=T13R - (KW13R - 1u) - S1(ER12) - CH(ER12,ER11,ER10);
u32 s0_AL7=S0(AL7),s0_AR7=S0(AR7),s1_EL11=S1(EL11),s1_ER11=S1(ER11);
u32 rhs13=(u32)(RING_DW4 + RING_DW12) - T12R + s1_ER11 + T12L - s1_EL11 + AR8 - s0_AR7 - AL8 + s0_AL7;
g_eq13_ctx.w.a1_mb=AR7&AR6;g_eq13_ctx.w.a1_mx=AR7^AR6;g_eq13_ctx.w.a2_mb=AL7&AL6;g_eq13_ctx.w.a2_mx=AL7^AL6;
g_eq13_ctx.w.e1_cb=ER11&ER10;g_eq13_ctx.w.e1_ce=~ER11;g_eq13_ctx.w.e2_cb=EL11&EL10;g_eq13_ctx.w.e2_ce=~EL11;
g_eq13_ctx.w.ca1=ER9_b1 - T9R;g_eq13_ctx.w.ca2=EL9_b1 - T9L;
g_eq13_ctx.w.ce1=ER9_b1;g_eq13_ctx.w.ce2=EL9_b1;g_eq13_ctx.w.rhs=rhs13;
g_eq13_ctx.AL8=AL8;g_eq13_ctx.AR8=AR8;g_eq13_ctx.AL7=AL7;g_eq13_ctx.AR7=AR7;
g_eq13_ctx.AL6=AL6;g_eq13_ctx.AR6=AR6;g_eq13_ctx.EL11=EL11;g_eq13_ctx.ER11=ER11;
g_eq13_ctx.EL10=EL10;g_eq13_ctx.ER10=ER10;
g_eq13_ctx.T1_12_L=T12L;g_eq13_ctx.T1_12_R=T12R;g_eq13_ctx.T1_11_L=T11L;g_eq13_ctx.T1_11_R=T11R;
g_eq13_ctx.T1_10_L=T10L;g_eq13_ctx.T1_10_R=T10R;g_eq13_ctx.T1_9_L=T9L;g_eq13_ctx.T1_9_R=T9R;
g_eq13_ctx.s0_AL7=s0_AL7;g_eq13_ctx.s0_AR7=s0_AR7;g_eq13_ctx.s1_EL11=s1_EL11;g_eq13_ctx.s1_ER11=s1_ER11;
g_eq13_ctx.EL9_b1=EL9_b1;g_eq13_ctx.ER9_b1=ER9_b1;
}
LOCAL_NOINLINE u32 phase1_run_window(u64 win_hi, u64 win_lo) {
g_win_f13=0u;g_win_f12=0u;
const u32 A16_M=(RING_CA + RING_W16_REF) - (SHA256_K40_16 + RING_W16_REF);
const u32 E16_M=(RING_CE + RING_W16_REF) - (SHA256_K40_16 + RING_W16_REF);
const u32 KW15L=SHA256_K40_15 + RING_W15_L,KW15R=SHA256_K40_15 + RING_W15_L + RING_DW15;
const u32 KW14L=SHA256_K40_14 + RING_W14_L,KW14R=SHA256_K40_14 + RING_W14_L + RING_DW14;
const u32 KW13R=SHA256_K40_13 + RING_DW13;
for (u32 sub = 0u; sub < P1_WIN_SUBWINS && g_win_f12 < P1_CAP_F12_BW; sub++) {
for (u32 blk = 0u; blk < P1_WIN_BLOCKS && g_win_f12 < P1_CAP_F12_BW; blk++) {
g_blk_hi20_l4=1u;g_blk_hi20_hi=0u;
u32 nb1_l4=1u,nb1_hi=0u,nb2_l4=1u,nb2_hi=0u,nb3_l4=1u,nb3_hi=0u;
u32 nb4_l4=1u,nb4_hi=0u,nb6_l4=1u,nb6_hi=0u,nb12_l4=1u,nb12_hi=0u;
u32 nlo2_l4=1u,nlo2_hi=0u,nlo1_l4=1u,nlo1_hi=0u;
for (u32 pair = 0u; pair < P1_BLK_PAIRS && g_win_f12 < P1_CAP_F12_BW; pair++) {
u32 c0=(pair << 8u)|(sub << 4u)|blk|(((u32)win_lo&0x1FFu) << 23u);
u32 c1=(u32)(win_lo >> 9u);
u32 c2=(u32)(win_lo >> 41u)|((u32)win_hi << 23u);
u32 c3=((u32)(win_hi >> 9u))&0x7FFFFFFFu;
blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
for (u32 half = 0u; half < 2u && g_win_f12 < P1_CAP_F12_BW; half++) {
krey32_t ks=half
? krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
: krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
for (u32 idx = 0u; idx < P1_KREY_OUTERS && g_win_f12 < P1_CAP_F12_BW; idx++) {
u32 z0=0u,z1=0u,z2=0u,z3=0u;
for (u32 kr=0u;kr < 4u;kr++) { z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
u32 z4=krey32_step20(&ks);
p1_outer_t o=unpack_outer_148b(z0,z1,z2,z3,z4);
u32 A15=o.A15,AL14=o.AL14,AR14=o.AR14,EL15=o.EL15,ER15=o.ER15;
u32 EL14=o.EL14,ER14=o.ER14,ER13=o.ER13,EL13=o.EL13,AL13=o.AL13,AR13=o.AR13;
u32 a16s=A16_M - S0(A15);
u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T16aL=a16s - (((A15^AL14)&xL14_13)^AL14),T16aRp=a16s - (((A15^AR14)&xR14_13)^AR14);
u32 T16aR=T16aRp^B31_DK;
u32 AL12=E16_M - T16aL,AR12=E16_M - T16aRp;
u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=A15 - (S0(AL14) + ((xL14_13&xL13_12)^AL13)),T1_15_R=A15 - (S0(AR14) + ((xR14_13&xR13_12)^AR13));
u32 AL11=EL15 - T1_15_L,AR11=ER15 - T1_15_R;
u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 AL10=(EL14 - AL14) + S0(AL13) + ((xL13_12&xL12_11)^AL12);
u32 AR10=(ER14 - AR14) + S0(AR13) + ((xR13_12&xR12_11)^AR12);
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;
u32 T1_14_L=EL14 - AL10,T1_14_R=ER14 - AR10;
u32 EL11=0u,ER11=0u,AL7=0u,AR7=0u,EL10=0u,ER10=0u,AL6=0u,AR6=0u,xL7_6=0u,xR7_6=0u,EL9_b1=0u,ER9_b1=0u,rhs13=0u,ca1=0u,ca2=0u;
u32 s_0=2u,s_1=0x80u,s_2=0x80u,s_3=0x80u,s_4=0x80u,s_5=0x80u,s_6=0x80u,s_7=0x80u;
u32 ME=0x03FFFFFFu,MA=0x007FFFFFu,MV=1u;
for (u32 stg = 0u; stg < 5u; stg++) {
u32 EL12=((T16aL - CH(EL15,EL14,EL13)) - S1(EL15))&ME;
u32 ER12=((T16aR - CH(ER15,ER14,ER13)) - S1(ER15))&ME;
EL11=(T1_15_L - (KW15L + S1(EL14)) - CH(EL14,EL13,EL12))&ME;
ER11=(T1_15_R - (KW15R + S1(ER14)) - CH(ER14,ER13,ER12))&ME;
u32 T1_13_L=(AL13 - (S0(AL12) + ((xL12_11&xL11_10)^AL11)))&MA;
u32 T1_13_R=(AR13 - (S0(AR12) + ((xR12_11&xR11_10)^AR11)))&MA;
u32 AL9=(EL13 - T1_13_L)&MA,AR9=(ER13 - T1_13_R)&MA;
u32 T1_12_L=(AL12 - (S0(AL11) + ((xL11_10&(AL10^AL9))^AL10)))&MA;
u32 T1_12_R=(AR12 - (S0(AR11) + ((xR11_10&(AR10^AR9))^AR10)))&MA;
u32 AL8=(EL12 - T1_12_L)&MA,AR8=(ER12 - T1_12_R)&MA;
u32 T1_11_L=(AL11 - (S0(AL10) + (((AL10^AL9)&(AL9^AL8))^AL9)))&MA;
u32 T1_11_R=(AR11 - (S0(AR10) + (((AR10^AR9)&(AR9^AR8))^AR9)))&MA;
AL7=(EL11 - T1_11_L)&MA;AR7=(ER11 - T1_11_R)&MA;
EL10=(T1_14_L - (KW14L + S1(EL13)) - CH(EL13,EL12,EL11))&MV;
ER10=(T1_14_R - (KW14R + S1(ER13)) - CH(ER13,ER12,ER11))&MV;
EL9_b1=(T1_13_L - (SHA256_K40_13 - 1u) - S1(EL12) - CH(EL12,EL11,EL10))&MV;
ER9_b1=(T1_13_R - (KW13R - 1u) - S1(ER12) - CH(ER12,ER11,ER10))&MV;
u32 T1_10_L=(AL10 - (S0(AL9) + (((AL9^AL8)&(AL8^AL7))^AL8)))&MV;
u32 T1_10_R=(AR10 - (S0(AR9) + (((AR9^AR8)&(AR8^AR7))^AR8)))&MV;
AL6=(EL10 - T1_10_L)&MV;AR6=(ER10 - T1_10_R)&MV;
xL7_6=(AL7^AL6)&MV;xR7_6=(AR7^AR6)&MV;
u32 T1_9_L=(AL9 - (S0(AL8) + (((AL8^AL7)&xL7_6)^AL7)))&MV;
u32 T1_9_R=(AR9 - (S0(AR8) + (((AR8^AR7)&xR7_6)^AR7)))&MV;
rhs13=((u32)(RING_DW4 + RING_DW12) - T1_12_R + S1(ER11) + T1_12_L - S1(EL11) + AR8 - S0(AR7) - AL8 + S0(AL7))&MV;
ca1=(ER9_b1 - T1_9_R)&MV;ca2=(EL9_b1 - T1_9_L)&MV;
ME=(stg==3u) ? 0x7FFFFFFFu : ((ME << 1u)|1u);
MA=(stg==3u) ? 0x0FFFFFFFu : ((MA << 1u)|1u);
MV=(stg==3u) ? 0x0000003Fu : ((MV << 1u)|1u);
if (stg <= 2u) {
u32 n_in=(stg==0u) ? 1u : ((stg==1u) ? 2u : 4u);
#define SEL012(X) ((stg == 0u) ? ((X) & 1u) : ((stg == 1u) ? (((X) >> 1u) & 1u) : (((X) >> 2u) & 1u)))
u32 ba1m=SEL012(AR7&AR6),ba1x=SEL012(xR7_6),ba2m=SEL012(AL7&AL6),ba2x=SEL012(xL7_6);
u32 be1b=SEL012(ER11&ER10),be1e=SEL012(~ER11),be2b=SEL012(EL11&EL10),be2e=SEL012(~EL11);
u32 bca1=SEL012(ca1),bca2=SEL012(ca2),bce1=SEL012(ER9_b1),bce2=SEL012(EL9_b1),brhs=SEL012(rhs13);
#undef SEL012
u32 n0=0x80u,n1=0x80u,n2=0x80u,n3=0x80u,n4=0x80u,n5=0x80u,n6=0x80u,n7=0x80u;
for (u32 j = 0u; j < n_in; j++) {
u32 ps=(j==0u) ? s_0 : ((j==1u) ? s_1 : ((j==2u) ? s_2 : s_3));
if (ps&0x80u) continue;
if (stg > 0u) {
if ((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
}
for (u32 ub = 0u; ub < 2u; ub++) {
u32 rv=eq13_step_u(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brhs,ub);
u32 dst=(j << 1u)|ub;
if (dst==0u) n0=rv;else if (dst==1u) n1=rv;else if (dst==2u) n2=rv;else if (dst==3u) n3=rv;
else if (dst==4u) n4=rv;else if (dst==5u) n5=rv;else if (dst==6u) n6=rv;else n7=rv;
}
}
s_0=n0;s_1=n1;s_2=n2;s_3=n3;s_4=n4;s_5=n5;s_6=n6;s_7=n7;
if ((s_0&s_1&s_2&s_3&s_4&s_5&s_6&s_7)&0x80u) goto p1_next_tr;
if (stg==0u) { if ((nb1_hi&P1_CAP_B1_HI)==P1_CAP_B1_HI) goto p1_next_tr;LFSR4_TICK(nb1_l4,nb1_hi);}
else if (stg==1u) { if ((nb2_hi&P1_CAP_B2_HI)==P1_CAP_B2_HI) goto p1_next_tr;LFSR4_TICK(nb2_l4,nb2_hi);}
else { if ((nb3_hi&P1_CAP_B3_HI)==P1_CAP_B3_HI) goto p1_next_tr;LFSR4_TICK(nb3_l4,nb3_hi);}
} else if (stg == 3u) {
u32 n0=0x80u,n1=0x80u,n2=0x80u,n3=0x80u,n4=0x80u,n5=0x80u,n6=0x80u,n7=0x80u;
for (u32 j = 0u; j < 8u; j++) {
u32 ps=(j==0u) ? s_0 : ((j==1u) ? s_1 : ((j==2u) ? s_2 : ((j==3u) ? s_3 :
((j==4u) ? s_4 : ((j==5u) ? s_5 : ((j==6u) ? s_6 : s_7))))));
if (ps&0x80u) continue;
if ((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
LFSR4_TICK(nlo1_l4,nlo1_hi);
u32 rr=eq13_step_u(ps,((AR7&AR6) >> 3u)&1u,(xR7_6 >> 3u)&1u,((AL7&AL6) >> 3u)&1u,(xL7_6 >> 3u)&1u,
((ER11&ER10) >> 3u)&1u,((~ER11) >> 3u)&1u,((EL11&EL10) >> 3u)&1u,((~EL11) >> 3u)&1u,
(ca1 >> 3u)&1u,(ca2 >> 3u)&1u,(ER9_b1 >> 3u)&1u,(EL9_b1 >> 3u)&1u,(rhs13 >> 3u)&1u,((j >> 1u)&1u)^1u);
if (j==0u) n0=rr;else if (j==1u) n1=rr;else if (j==2u) n2=rr;else if (j==3u) n3=rr;
else if (j==4u) n4=rr;else if (j==5u) n5=rr;else if (j==6u) n6=rr;else n7=rr;
}
s_0=n0;s_1=n1;s_2=n2;s_3=n3;s_4=n4;s_5=n5;s_6=n6;s_7=n7;
if ((s_0&s_1&s_2&s_3&s_4&s_5&s_6&s_7)&0x80u) goto p1_next_tr;
if ((nb4_hi&P1_CAP_B4_HI)==P1_CAP_B4_HI) goto p1_next_tr;
LFSR4_TICK(nb4_l4,nb4_hi);
}
}
u32 have_t6=0u,have_t12=0u;
for (u32 k3 = 0u; k3 < 8u && g_win_f12 < P1_CAP_F12_BW; k3++) {
u32 st4=(k3==0u) ? s_0 : ((k3==1u) ? s_1 : ((k3==2u) ? s_2 : ((k3==3u) ? s_3 :
((k3==4u) ? s_4 : ((k3==5u) ? s_5 : ((k3==6u) ? s_6 : s_7))))));
if (st4&0x80u) continue;
u32 u0_b=(k3 >> 2u)&1u,u1_b=(k3 >> 1u)&1u,u2_b=k3&1u;
u32 w03=(u0_b^1u)|((u1_b^1u) << 1u)|((u2_b^1u) << 2u)|(u1_b << 3u)|((u1_b^1u) << 5u);
if ((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u4_b = 0u; u4_b < 2u && g_win_f12 < P1_CAP_F12_BW; u4_b++) {
u32 st6=st4;
u32 _a1m=(AR7&AR6)>>4u,_a1x=xR7_6>>4u,_a2m=(AL7&AL6)>>4u,_a2x=xL7_6>>4u;
u32 _e1b=(ER11&ER10)>>4u,_e1e=(~ER11)>>4u,_e2b=(EL11&EL10)>>4u,_e2e=(~EL11)>>4u;
u32 _c1=ca1>>4u,_c2=ca2>>4u,_ce1=ER9_b1>>4u,_ce2=EL9_b1>>4u,_rw=rhs13>>4u;
for (u32 _j = 0u; _j < 2u; _j++) {
if (_j==1u) { if ((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st6=eq13_step_u(st6,_a1m&1u,_a1x&1u,_a2m&1u,_a2x&1u,_e1b&1u,_e1e&1u,_e2b&1u,_e2e&1u,
_c1&1u,_c2&1u,_ce1&1u,_ce2&1u,_rw&1u,(_j==0u) ? u4_b : u1_b);
if (st6&0x80u) break;
_a1m>>=1u;_a1x>>=1u;_a2m>>=1u;_a2x>>=1u;_e1b>>=1u;_e1e>>=1u;_e2b>>=1u;_e2e>>=1u;
_c1>>=1u;_c2>>=1u;_ce1>>=1u;_ce2>>=1u;_rw>>=1u;
}
if (st6&0x80u) continue;
if (!have_t6) {
if ((nb6_hi&P1_CAP_B6_HI)==P1_CAP_B6_HI) goto p1_next_tr;
LFSR4_TICK(nb6_l4,nb6_hi);
lazy_eval_full32_to_ctx(A15,AL14,EL15,EL14,ER13,AL13);
g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=(u32)win_hi;g_eq13_ctx.sub=sub;
g_eq13_ctx.blk=blk;g_eq13_ctx.pair=pair;g_eq13_ctx.half=half;g_eq13_ctx.idx=idx;
have_t6=1u;
}
if ((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u6_b = 0u; u6_b < 2u && g_win_f12 < P1_CAP_F12_BW; u6_b++) {
u32 st8=st6;
u32 _b1m=g_eq13_ctx.w.a1_mb>>6u,_b1x=g_eq13_ctx.w.a1_mx>>6u,_b2m=g_eq13_ctx.w.a2_mb>>6u,_b2x=g_eq13_ctx.w.a2_mx>>6u;
u32 _f1b=g_eq13_ctx.w.e1_cb>>6u,_f1e=g_eq13_ctx.w.e1_ce>>6u,_f2b=g_eq13_ctx.w.e2_cb>>6u,_f2e=g_eq13_ctx.w.e2_ce>>6u;
u32 _d1=g_eq13_ctx.w.ca1>>6u,_d2=g_eq13_ctx.w.ca2>>6u,_de1=g_eq13_ctx.w.ce1>>6u,_de2=g_eq13_ctx.w.ce2>>6u,_drw=g_eq13_ctx.w.rhs>>6u;
for (u32 _j = 0u; _j < 2u; _j++) {
if (_j==1u) { if ((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st8=eq13_step_u(st8,_b1m&1u,_b1x&1u,_b2m&1u,_b2x&1u,_f1b&1u,_f1e&1u,_f2b&1u,_f2e&1u,
_d1&1u,_d2&1u,_de1&1u,_de2&1u,_drw&1u,(_j==0u) ? u6_b : 0u);
if (st8&0x80u) break;
_b1m>>=1u;_b1x>>=1u;_b2m>>=1u;_b2x>>=1u;_f1b>>=1u;_f1e>>=1u;_f2b>>=1u;_f2e>>=1u;
_d1>>=1u;_d2>>=1u;_de1>>=1u;_de2>>=1u;_drw>>=1u;
}
if (st8&0x80u) continue;
if ((nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 u8_b = 0u; u8_b < 2u && g_win_f12 < P1_CAP_F12_BW; u8_b++) {
u32 st12=st8;
u32 _g1m=g_eq13_ctx.w.a1_mb>>8u,_g1x=g_eq13_ctx.w.a1_mx>>8u,_g2m=g_eq13_ctx.w.a2_mb>>8u,_g2x=g_eq13_ctx.w.a2_mx>>8u;
u32 _h1b=g_eq13_ctx.w.e1_cb>>8u,_h1e=g_eq13_ctx.w.e1_ce>>8u,_h2b=g_eq13_ctx.w.e2_cb>>8u,_h2e=g_eq13_ctx.w.e2_ce>>8u;
u32 _p1=g_eq13_ctx.w.ca1>>8u,_p2=g_eq13_ctx.w.ca2>>8u,_pe1=g_eq13_ctx.w.ce1>>8u,_pe2=g_eq13_ctx.w.ce2>>8u,_prw=g_eq13_ctx.w.rhs>>8u;
for (u32 _k = 0u; _k < 4u; _k++) {
if (_k > 0u) { if ((nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;LFSR4_TICK(nlo1_l4,nlo1_hi);}
st12=eq13_step_u(st12,_g1m&1u,_g1x&1u,_g2m&1u,_g2x&1u,_h1b&1u,_h1e&1u,_h2b&1u,_h2e&1u,
_p1&1u,_p2&1u,_pe1&1u,_pe2&1u,_prw&1u,(_k==0u) ? u8_b : 0u);
if (st12&0x80u) break;
_g1m>>=1u;_g1x>>=1u;_g2m>>=1u;_g2x>>=1u;_h1b>>=1u;_h1e>>=1u;_h2b>>=1u;_h2e>>=1u;
_p1>>=1u;_p2>>=1u;_pe1>>=1u;_pe2>>=1u;_prw>>=1u;
}
if (st12&0x80u) continue;
if (!have_t12) {
if ((nb12_hi&P1_CAP_B12_HI)==P1_CAP_B12_HI) goto p1_next_tr;
LFSR4_TICK(nb12_l4,nb12_hi);
have_t12=1u;
}
u32 w_lo12=w03|((u4_b^1u) << 4u)|((u6_b^1u) << 6u)|(1u << 7u)|((u8_b^1u) << 8u)|0x0E00u;
if (eq13_hi20_dfs(st12,w_lo12,0u,0u,0u)) return 1u;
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
LOCAL_NOINLINE u32 reconstruct_core_from_pay(core112_t pk, u32 A0_tgt, u32 B0_tgt) {
g_recon_tmp.ok=0u;g_recon_tmp.A0=0u;g_recon_tmp.B0=0u;
u64 win_lo=(u64)pk.p0|((u64)pk.p1 << 32u);
u32 win_hi=(pk.p2 >> 24u)&0x7Fu;
u32 sub=(pk.p2 >> 20u)&0xFu,blk=(pk.p2 >> 16u)&0xFu;
u32 pair=(pk.p2 >> 1u)&0x7FFFu,half=pk.p2&1u,idx=pk.p3&0xFFFFu;
u32 c0=(pair << 8u)|(sub << 4u)|blk|(((u32)win_lo&0x1FFu) << 23u);
u32 c1=(u32)(win_lo >> 9u);
u32 c2=(u32)(win_lo >> 41u)|(win_hi << 23u);
u32 c3=(win_hi >> 9u)&0x7FFFFFFFu;
blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
krey32_t ks=half
? krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
: krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
u32 z0=0u,z1=0u,z2=0u,z3=0u,z4=0u;
for (u32 t = 0u; t <= idx; t++) {
for (u32 kr=0u;kr < 4u;kr++) { z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
z4=krey32_step20(&ks);
}
p1_outer_t ro=unpack_outer_148b(z0,z1,z2,z3,z4);
lazy_eval_full32_to_ctx(ro.A15,ro.AL14,ro.EL15,ro.EL14,ro.ER13,ro.AL13);
g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=win_hi;g_eq13_ctx.sub=sub;
g_eq13_ctx.blk=blk;g_eq13_ctx.pair=pair;g_eq13_ctx.half=half;g_eq13_ctx.idx=idx;
for (u32 m = 0u; m < 64u; m++) {
u32 u0_b=m&1u,u1_b=(m >> 1u)&1u,u2_b=(m >> 2u)&1u;
u32 u4_b=(m >> 3u)&1u,u6_b=(m >> 4u)&1u,u8_b=(m >> 5u)&1u;
u32 ubits=u0_b|(u1_b << 1u)|(u2_b << 2u)|((u1_b^1u) << 3u)
| (u4_b << 4u)|(u1_b << 5u)|(u6_b << 6u)|(u8_b << 8u);
u32 a1m=g_eq13_ctx.w.a1_mb,a1x=g_eq13_ctx.w.a1_mx,a2m=g_eq13_ctx.w.a2_mb,a2x=g_eq13_ctx.w.a2_mx;
u32 e1b=g_eq13_ctx.w.e1_cb,e1e=g_eq13_ctx.w.e1_ce,e2b=g_eq13_ctx.w.e2_cb,e2e=g_eq13_ctx.w.e2_ce;
u32 c1w=g_eq13_ctx.w.ca1,c2w=g_eq13_ctx.w.ca2,ce1w=g_eq13_ctx.w.ce1,ce2w=g_eq13_ctx.w.ce2,rw=g_eq13_ctx.w.rhs;
u32 st=2u,urem=ubits;
for (u32 b = 0u; b < 12u; b++) {
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1w&1u,c2w&1u,ce1w&1u,ce2w&1u,rw&1u,urem&1u);
if (st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;
c1w>>=1u;c2w>>=1u;ce1w>>=1u;ce2w>>=1u;rw>>=1u;urem>>=1u;
}
if (!(st & 0x80u)) {
u32 w_lo12=(~ubits)&0xFFFu;
if (eq13_hi20_dfs(st,w_lo12,1u,A0_tgt,B0_tgt)) return 1u;
}
}
return 0u;
}
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
if (core_idx >= R40_MAX_CORES) return 0u;
core112_t pk=rd_core_pay(core_idx);
if (!reconstruct_core_from_pay(pk,cv1.w[0],cv1.w[1]) || cv1.w[0]!=g_recon_tmp.A0 || cv1.w[1]!=g_recon_tmp.B0) return 0u;
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3];
u32 s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3) + cold_MAJ(s4_3,g_recon_tmp.A0,g_recon_tmp.B0);
u32 e2=s4_2 - T2_1 + cv1.w[2];
u32 w5p=RING_W5_REF + s4_6 - e2;
u32 T2_0=cold_S0(g_recon_tmp.A0) + cold_MAJ(g_recon_tmp.A0,g_recon_tmp.B0,cv1.w[2]);
u32 e1=s4_3 - T2_0 + cv1.w[3];
u32 w4p=RING_W4_REF + (s4_7 + cold_CH(s4_4,s4_5,s4_6)) - (e1 + cold_CH(s4_4,s4_5,e2));
if (cold_ds0(w4p,RING_DW4)!=(0u - RING_DW12)) return 0u;
state8_t sst=cv1;
u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0;
u32 b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr = 0u; rr < 4u; rr++) {
u32 kr=sha256_k40_at(rr);
u32 _t2=cold_S0(sst.w[0]) + cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0 - _t2;
u32 _wr=_t1 - sst.w[7] - cold_S1(sst.w[4]) - cold_CH(sst.w[4],sst.w[5],sst.w[6]) - kr;
sst=sha256_round_val(sst,_wr,kr);
b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;
rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;
}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;
g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;
g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p + RING_DW4;
g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14]) + g_recon_tmp.wl.w[9] + s0(g_recon_tmp.wl.w[1]) + g_recon_tmp.wl.w[0];
if (cold_ds0(w16,B31_DK)!=(0u - RING_DW15) || ds1_add(w16,B31_DK)!=(0u - RING_DW11)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr = 4u; rr < 15u; rr++) {
u32 kr=sha256_k40_at(rr);
stL=sha256_round_val(stL,ql0,kr);
stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;
}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL + cold_S1(eL) + cold_CH(eL,fL,gL) + SHA256_K40_15;
u32 a15L_b=t1_15L_b + cold_S0(aL) + cold_MAJ(aL,bL,cL);
u32 e15L_b=dL + t1_15L_b;
u32 t1_15R_b=hR + cold_S1(eR) + cold_CH(eR,fR,gR) + SHA256_K40_15 + RING_DW15;
u32 a15R_b=t1_15R_b + cold_S0(aR) + cold_MAJ(aR,bR,cR);
u32 e15R_b=dR + t1_15R_b;
u32 r16L_k=gL + SHA256_K40_16 + w16;
u32 r16R_k=gR + SHA256_K40_16 + w16 + B31_DK;
u32 w15=RING_W15_L;
u32 n_comp=0u;
#define CHK_W15_ONE() do { \
u32 a15L=a15L_b + w15,a15R=a15R_b + w15;\
u32 e15L=e15L_b + w15,e15R=e15R_b + w15;\
u32 ok15=(u32)(a15L==a15R)&(u32)((a15L&CORE_XA)==RING_APM) \
& (u32)((e15L&CORE_M_E20)==CORE_E1_20)&(u32)((e15R&CORE_M_E20)==CORE_E2_20) \
& (u32)((e15L^e15R)==CORE_M_E20);\
u32 t1_16L=r16L_k + cold_S1(e15L) + cold_CH(e15L,eL,fL);\
u32 t1_16R=r16R_k + cold_S1(e15R) + cold_CH(e15R,eR,fR);\
u32 a16L=t1_16L + cold_S0(a15L) + cold_MAJ(a15L,aL,bL);\
u32 a16R=t1_16R + cold_S0(a15R) + cold_MAJ(a15R,aR,bR);\
u32 e16L=cL + t1_16L,e16R=cR + t1_16R;\
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R) \
& (u32)((a16L&CORE_XA)==CORE_XA)&(u32)((e16L&CORE_ME4_2Q)==CORE_VE4_2Q);\
if (ok16 && n_comp < R40_CAP_W15_COMP) { \
n_comp++;\
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15 + RING_DW15;\
state8_t hl=compress40_reg(cv1,g_recon_tmp.wl);\
state8_t hr=compress40_reg(cv1,g_recon_tmp.wr);\
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|\
(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);\
if (diff==0u) { \
for (u32 wi=0u;wi < 16u;wi++) { \
store_out_m0_u32(4u * wi,b0.w[wi]);store_out_m1_u32(4u * wi,b0.w[wi]);\
store_out_m0_u32(64u + 4u * wi,g_recon_tmp.wl.w[wi]);store_out_m1_u32(64u + 4u * wi,g_recon_tmp.wr.w[wi]);\
} \
g_r40_found=1u;\
return 1u;\
} \
} \
} while (0)
for (u32 hi = 0u; hi < 4u; hi++) {
if (hi > 0u) w15 ^= ((hi&1u) ? K6_B4 : K6_B5);
for (u32 lo = 0u; lo < 16u; lo++) {
CHK_W15_ONE();
u32 s=lo + 1u;
u32 d=(s&1u) ? K6_B0 : ((s&2u) ? K6_B1 : ((s&4u) ? K6_B2 : ((s&8u) ? K6_B3 : 0u)));
w15 ^= d;
}
}
#undef CHK_W15_ONE
return 0u;
}
typedef struct { u32 fc0,ci0,hi0,fc1,ci1,hi1;} a27_core2_t;
typedef struct { u32 fd0,bi0,fd1,bi1,fd2,bi2;} a27_draw3_t;
LOCAL_NOINLINE u32 a27_check_draw_vs_2cores(blk16_t b0, u32 w15_val, u32 ch, a27_core2_t c2) {
if (g_macro_a32 >= R40_CAP_A32_MACRO) return 0u;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,
SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
b0.w[15]=w15_val;
state8_t cv1=compress40_reg(iv,b0);
u32 d_hi5=(cv1.w[1] - SHA256_IV_1) >> 27u;
u32 d_a39=cv1.w[0] - SHA256_IV_0;
u32 d_a39_lo16=d_a39&0xFFFFu,d_a39_b16=(d_a39 >> 16u)&1u,d_a39_hi8=(d_a39 >> 17u)&0xFFu;
for (u32 slot = 0u; slot < 2u; slot++) {
u32 fc=slot ? c2.fc1 : c2.fc0,ci=slot ? c2.ci1 : c2.ci0,hi=slot ? c2.hi1 : c2.hi0;
if (fc && d_hi5 == hi) {
if (g_macro_a32 >= R40_CAP_A32_MACRO) return 0u;
g_macro_a32++;
u32 gidx=(ch << 12u)|ci;
if ((rd_c_pay3(gidx) >> 16u) == d_a39_lo16 && g_macro_a48 < R40_CAP_A48_MACRO) {
g_macro_a48++;
if ((rd_c_pay2(gidx) >> 31u) == d_a39_b16 && rd_c_a39_hi8(gidx) == d_a39_hi8 && g_macro_g1 < R40_CAP_G1_MACRO) {
g_macro_g1++;
if (reconstruct_and_confirm_core(b0,cv1,gidx)) return 1u;
}
}
}
}
return 0u;
}
LOCAL_NOINLINE a27_draw3_t a27_find_draws(u32 k27) {
u32 k20=k27&0xFFFFFu;
a27_draw3_t d3={0u,0u,0u,0u,0u,0u};
#define CHK_D20(val20, idx14) do { \
if ((val20)==k20) { \
if (!d3.fd0) { d3.fd0=1u;d3.bi0=(u32)(idx14);} \
else if (!d3.fd1) { d3.fd1=1u;d3.bi1=(u32)(idx14);} \
else if (!d3.fd2) { d3.fd2=1u;d3.bi2=(u32)(idx14);} \
} \
} while (0)
for (u32 p = 0u; p < 2048u; p++) {
u32 hiw=g_draw_orig_hi[p],base=p << 2u,b0i=p << 3u;
u32 lw0=g_draw_orig_lo[base|0u],lw1=g_draw_orig_lo[base|1u];
u32 lw2=g_draw_orig_lo[base|2u],lw3=g_draw_orig_lo[base|3u];
CHK_D20((lw0&0xFFFFu)|((hiw&0xFu) << 16u),b0i|0u);
CHK_D20((lw0 >> 16u)|(((hiw >> 4u)&0xFu) << 16u),b0i|1u);
CHK_D20((lw1&0xFFFFu)|(((hiw >> 8u)&0xFu) << 16u),b0i|2u);
CHK_D20((lw1 >> 16u)|(((hiw >> 12u)&0xFu) << 16u),b0i|3u);
CHK_D20((lw2&0xFFFFu)|(((hiw >> 16u)&0xFu) << 16u),b0i|4u);
CHK_D20((lw2 >> 16u)|(((hiw >> 20u)&0xFu) << 16u),b0i|5u);
CHK_D20((lw3&0xFFFFu)|(((hiw >> 24u)&0xFu) << 16u),b0i|6u);
CHK_D20((lw3 >> 16u)|(((hiw >> 28u)&0xFu) << 16u),b0i|7u);
}
#undef CHK_D20
return d3;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch0(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[0u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch1(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[512u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch2(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[1024u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch3(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[1536u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch4(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[2048u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch5(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[2560u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch6(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[3072u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch7(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[3584u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a27_core2_t a27_find_cores_ch8(u32 k27) {
a27_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++) {
blk8_u32_t bk=g_c_A38[4096u|w];
u32 mm=(u32)((bk.v[0]&0x07FFFFFFu)==k27)|(u32)((bk.v[1]&0x07FFFFFFu)==k27)|(u32)((bk.v[2]&0x07FFFFFFu)==k27)|(u32)((bk.v[3]&0x07FFFFFFu)==k27)|(u32)((bk.v[4]&0x07FFFFFFu)==k27)|(u32)((bk.v[5]&0x07FFFFFFu)==k27)|(u32)((bk.v[6]&0x07FFFFFFu)==k27)|(u32)((bk.v[7]&0x07FFFFFFu)==k27);
if (!c2.fc1 && mm) {
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++) {
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if ((_ka&0x07FFFFFFu)==k27) { if (!c2.fc0) { c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>27u;} else if (!c2.fc1) { c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>27u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE u32 a27_verify_pair(blk16_t b0, u32 batch_off, u32 ch, a27_draw3_t d3, a27_core2_t c2) {
if (!d3.fd0 || !c2.fc0) return 0u;
for (u32 s = 0u; s < 3u; s++) {
u32 fd=(s==0u) ? d3.fd0 : ((s==1u) ? d3.fd1 : d3.fd2);
u32 bi=(s==0u) ? d3.bi0 : ((s==1u) ? d3.bi1 : d3.bi2);
if (fd && a27_check_draw_vs_2cores(b0,batch_off|((bi&0x3FC0u) << 12u)|((bi&0x3Fu) << 26u),ch,c2)) return 1u;
}
return 0u;
}
#define CE_DRAW_ASC(a, b) do { \
u32 _ka=g_draw_k[(a)],_kb=g_draw_k[(b)];\
u32 _lo=(_ka < _kb) ? _ka : _kb,_hi=(_ka < _kb) ? _kb : _ka;\
g_draw_k[(a)]=_lo;g_draw_k[(b)]=_hi;\
} while (0)
#define CE_MRG_ASC(a, b) do { \
u32 _ka=g_mrg_k[(a)],_kb=g_mrg_k[(b)];\
u32 _lo=(_ka < _kb) ? _ka : _kb,_hi=(_ka < _kb) ? _kb : _ka;\
g_mrg_k[(a)]=_lo;g_mrg_k[(b)]=_hi;\
} while (0)
#define OE_BLK8(OP, base, stride) do { \
OP((base)+0u,(base)+0u+(stride));OP((base)+1u,(base)+1u+(stride));\
OP((base)+2u,(base)+2u+(stride));OP((base)+3u,(base)+3u+(stride));\
OP((base)+4u,(base)+4u+(stride));OP((base)+5u,(base)+5u+(stride));\
OP((base)+6u,(base)+6u+(stride));OP((base)+7u,(base)+7u+(stride));\
} while (0)
#define OE_BLK16(OP, base, stride) do { OE_BLK8(OP, (base), (stride)); OE_BLK8(OP, (base)+8u, (stride)); } while (0)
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
} while (0)
LOCAL_NOINLINE void oddeven_sort_16384_draws_asc(void) {
for (u32 g=0u;g < R40_BATCH_DRAWS;g += 16u) { OE_SORT16_GREEN(CE_DRAW_ASC,g);}
for (u32 p = 16u; p <= 8192u; p <<= 1u) {
u32 blk=p << 1u;
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 t=0u;t < p;t += 16u) { OE_BLK16(CE_DRAW_ASC,g + t,p);}
}
for (u32 k = p >> 1u; k >= 32u; k >>= 1u) {
u32 lim=blk - k,step=k << 1u;
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s = k; s < lim; s += step) {
for (u32 t=0u;t < k;t += 16u) { OE_BLK16(CE_DRAW_ASC,g + s + t,k);}
}
}
}
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s=16u;s < blk - 16u;s += 32u) { OE_BLK16(CE_DRAW_ASC,g + s,16u);}
}
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s=8u;s < blk - 8u;s += 16u) { OE_BLK8(CE_DRAW_ASC,g + s,8u);}
}
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s=4u;s < blk - 12u;s += 16u) { OE_K4(CE_DRAW_ASC,g + s);OE_K4(CE_DRAW_ASC,g + s + 8u);}
OE_K4(CE_DRAW_ASC,g + blk - 12u);
}
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s=2u;s < blk - 14u;s += 16u) { OE_K2_4(CE_DRAW_ASC,g + s);}
OE_K2(CE_DRAW_ASC,g + blk - 14u);OE_K2(CE_DRAW_ASC,g + blk - 10u);OE_K2(CE_DRAW_ASC,g + blk - 6u);
}
for (u32 g = 0u; g < R40_BATCH_DRAWS; g += blk) {
for (u32 s=1u;s < blk - 15u;s += 16u) { OE_K1_8(CE_DRAW_ASC,g + s);}
OE_K1_4(CE_DRAW_ASC,g + blk - 15u);
CE_DRAW_ASC(g + blk - 7u,g + blk - 6u);CE_DRAW_ASC(g + blk - 5u,g + blk - 4u);CE_DRAW_ASC(g + blk - 3u,g + blk - 2u);
}
}
}
LOCAL_NOINLINE void oddeven_merge_4096_3072_asc(void) {
for (u32 t=0u;t < 3072u;t += 16u) { OE_BLK16(CE_MRG_ASC,t,4096u);}
for (u32 k = 2048u; k >= 32u; k >>= 1u) {
u32 lim=R40_MRG_ACTIVE - k,step=k << 1u;
for (u32 s = k; s < lim; s += step) {
u32 max_t=((s + k) <= lim) ? k : (lim - s);
for (u32 t=0u;t < max_t;t += 16u) { OE_BLK16(CE_MRG_ASC,s + t,k);}
}
}
for (u32 s=16u;s < R40_MRG_ACTIVE - 16u;s += 32u) { OE_BLK16(CE_MRG_ASC,s,16u);}
for (u32 s=8u;s < R40_MRG_ACTIVE - 8u;s += 16u) { OE_BLK8(CE_MRG_ASC,s,8u);}
for (u32 s=4u;s < R40_MRG_ACTIVE - 12u;s += 16u) { OE_K4(CE_MRG_ASC,s);OE_K4(CE_MRG_ASC,s + 8u);}
OE_K4(CE_MRG_ASC,R40_MRG_ACTIVE - 12u);
for (u32 s=2u;s < R40_MRG_ACTIVE - 14u;s += 16u) { OE_K2_4(CE_MRG_ASC,s);}
OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE - 14u);OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE - 10u);OE_K2(CE_MRG_ASC,R40_MRG_ACTIVE - 6u);
for (u32 s=1u;s < R40_MRG_ACTIVE - 15u;s += 16u) { OE_K1_8(CE_MRG_ASC,s);}
OE_K1_4(CE_MRG_ASC,R40_MRG_ACTIVE - 15u);
CE_MRG_ASC(R40_MRG_ACTIVE - 7u,R40_MRG_ACTIVE - 6u);CE_MRG_ASC(R40_MRG_ACTIVE - 5u,R40_MRG_ACTIVE - 4u);CE_MRG_ASC(R40_MRG_ACTIVE - 3u,R40_MRG_ACTIVE - 2u);
}
#undef OE_SORT16_GREEN
#undef OE_K1_8
#undef OE_K1_4
#undef OE_K2_4
#undef OE_K2
#undef OE_K4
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
} while (0)
LOCAL_NOINLINE void copy_draw_3072(u32 src_off) {
for (u32 i=0u;i < R40_WIN_CHUNK_D;i += 16u) { COPY_DRAW16(4096u + i,src_off + i);}
}
#undef COPY_DRAW16
#define ADJ_OR(idx) ((u32)((g_mrg_k[(idx)] ^ g_mrg_k[(idx) + 1u]) == 1u))
#define ADJ_OR8(p) (ADJ_OR((p)+0u) | ADJ_OR((p)+1u) | ADJ_OR((p)+2u) | ADJ_OR((p)+3u) | ADJ_OR((p)+4u) | ADJ_OR((p)+5u) | ADJ_OR((p)+6u) | ADJ_OR((p)+7u))
LOCAL_NOINLINE u32 find_next_a27_hit(u32 start_q) {
u32 p=start_q&~31u;
if (start_q > p) {
for (u32 q = start_q; q < p + 32u && q < R40_MRG_ACTIVE - 1u; q++) {
if ((g_mrg_k[q]^g_mrg_k[q + 1u])==1u) return q;
}
p += 32u;
}
for (; p < R40_MRG_ACTIVE - 32u; p += 32u) {
u32 hit=ADJ_OR8(p)|ADJ_OR8(p + 8u)|ADJ_OR8(p + 16u)|ADJ_OR8(p + 24u);
if (hit) {
for (u32 q=p;q < p + 32u;q++) if ((g_mrg_k[q]^g_mrg_k[q + 1u])==1u) return q;
}
}
for (u32 q = (p > start_q ? p : start_q); q < R40_MRG_ACTIVE - 1u; q++) {
if ((g_mrg_k[q]^g_mrg_k[q + 1u])==1u) return q;
}
return R40_MRG_ACTIVE;
}
#undef ADJ_OR8
#undef ADJ_OR
#define COPY_CORE8(OFF, W_IDX) do { \
blk8_u32_t _ka0=g_c_A38[(OFF)|(W_IDX)];\
u32 _o=(W_IDX) << 3u;\
g_mrg_k[_o+0u]=((_ka0.v[0]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+1u]=((_ka0.v[1]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+2u]=((_ka0.v[2]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+3u]=((_ka0.v[3]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+4u]=((_ka0.v[4]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+5u]=((_ka0.v[5]&0x07FFFFFFu)<<1u)|1u;\
g_mrg_k[_o+6u]=((_ka0.v[6]&0x07FFFFFFu)<<1u)|1u;g_mrg_k[_o+7u]=((_ka0.v[7]&0x07FFFFFFu)<<1u)|1u;\
} while (0)
LOCAL_NOINLINE u32 run_chunk_ch0(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(0u,w);}
copy_draw_3072(0u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch0(k27);if (a27_verify_pair(b0,batch_off,0u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch1(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(512u,w);}
copy_draw_3072(1184u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch1(k27);if (a27_verify_pair(b0,batch_off,1u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch2(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(1024u,w);}
copy_draw_3072(3008u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch2(k27);if (a27_verify_pair(b0,batch_off,2u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch3(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(1536u,w);}
copy_draw_3072(4832u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch3(k27);if (a27_verify_pair(b0,batch_off,3u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch4(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(2048u,w);}
copy_draw_3072(6656u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch4(k27);if (a27_verify_pair(b0,batch_off,4u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch5(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(2560u,w);}
copy_draw_3072(8480u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch5(k27);if (a27_verify_pair(b0,batch_off,5u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch6(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(3072u,w);}
copy_draw_3072(10304u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch6(k27);if (a27_verify_pair(b0,batch_off,6u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch7(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(3584u,w);}
copy_draw_3072(12128u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch7(k27);if (a27_verify_pair(b0,batch_off,7u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch8(blk16_t b0, u32 batch_off) {
for (u32 w=0u;w<512u;w++) { COPY_CORE8(4096u,w);}
copy_draw_3072(13312u);oddeven_merge_4096_3072_asc();u32 q=0u;
while (g_macro_a27<R40_CAP_A27_MACRO) {
q=find_next_a27_hit(q);if (q>=R40_MRG_ACTIVE) break;
g_macro_a27++;u32 k27=g_mrg_k[q]>>1u;a27_draw3_t d3=a27_find_draws(k27);
if (d3.fd0) { a27_core2_t c2=a27_find_cores_ch8(k27);if (a27_verify_pair(b0,batch_off,8u,d3,c2)) return 1u;}
q++;
}
return 0u;
}
#undef COPY_CORE8
LOCAL_NOINLINE void ce_core_asc(u32 ia, u32 ib) {
if (ib >= R40_MAX_CORES) return;
u32 ka=rd_c_A38(ia),kb=rd_c_A38(ib);
if ((ka & 0x07FFFFFFu) > (kb & 0x07FFFFFFu)) {
u32 ha=rd_c_a39_hi8(ia),hb=rd_c_a39_hi8(ib);
core112_t pa=rd_core_pay(ia),pb=rd_core_pay(ib);
wr_core_slot(ia,kb,hb,pb);
wr_core_slot(ib,ka,ha,pa);
}
}
LOCAL_NOINLINE void phase1_sort_cores_global_asc(void) {
if (g_ncores==0u) return;
u32 a38_0=g_c_A38[0u].v[0u],hi8_0=rd_c_a39_hi8(0u);
core112_t p_0=rd_core_pay(0u);
for (u32 m=g_ncores;m < R40_MAX_CORES;m++) { wr_core_slot(m,a38_0,hi8_0,p_0);}
for (u32 p = 1u; p < R40_SORT_PAD; p <<= 1u) {
u32 blk=p << 1u;
for (u32 g = 0u; g < R40_SORT_PAD; g += blk) {
for (u32 t=0u;t < p;t++) { ce_core_asc(g + t,g + t + p);}
}
for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
u32 lim=blk - k,step=k << 1u;
for (u32 g = 0u; g < R40_SORT_PAD; g += blk) {
for (u32 s = k; s < lim; s += step) {
for (u32 t=0u;t < k;t++) { ce_core_asc(g + s + t,g + s + t + k);}
}
}
}
}
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;
u64 hi=0ULL,lo=0ULL;
while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
if ((lo & 0xFFFFFFFFFFULL) == 0ULL) {
g_sup_eq12=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;
g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
(void)phase1_run_window(hi,lo);
lo++;
if (lo==0ULL) hi++;
}
phase1_sort_cores_global_asc();
return (g_ncores > 0u) ? 1u : 0u;
}
typedef struct {
blk16_t b0;
u32 a15,b15,c15,e15,f15,g15;
u32 a16_base,e16_base,c26,c27,c28,c29,w14;
u32 c_r16,c_r17,c_r18;
} sw_hoist_t;
LOCAL_NOINLINE u32 run_batch_p2(sw_hoist_t sw, u32 batch) {
u32 a15=sw.a15,b15=sw.b15,c15=sw.c15,e15=sw.e15,f15=sw.f15,g15=sw.g15;
u32 c26=sw.c26,c27=sw.c27,c28=sw.c28,c29=sw.c29,w14=sw.w14;
u32 c_r16=sw.c_r16,c_r17=sw.c_r17,c_r18=sw.c_r18;
u32 batch_off=batch << 16u;
u32 a16_b=sw.a16_base + batch_off,e16_b=sw.e16_base + batch_off;
#define R40_RND_MAJ(w, k) do { \
u32 _t1=(h + (k)) + (w) + S1(e) + CH(e,f,g);\
u32 _xn=a^b;\
u32 _t2=S0(a) + ((_xn&xab)^b);\
xab=_xn;\
h=g;g=f;f=e;e=d + _t1;d=c;c=b;b=a;a=_t1 + _t2;\
} while (0)
for (u32 bi_lo = 0u; bi_lo < 256u; bi_lo++) {
u32 bi18_0=bi_lo << 18u,w15_0=batch_off|bi18_0;
u32 a16_0=a16_b + bi18_0,e16_0=e16_b + bi18_0,c29_0=c29 + w15_0;
u32 e16_0_k19=e16_0 + SHA256_K40_19;
u32 lo_even=0u;
for (u32 qg = 0u; qg < 8u; qg++) {
u32 hiw=0u;
#define A3A_ONE_LANE(QL_V) do { \
u32 q=(qg << 3u)|(QL_V);\
u32 q26=q << 26u,_bi=(bi_lo << 6u)|q;\
u32 _w15=w15_0|q26,_c29w=c29_0 + q26;\
u32 a=a16_0 + q26,b=a15,c=b15,d=c15;\
u32 e=e16_0 + q26,f=e15,g=f15,h=g15;\
u32 w17=s1(_w15),w19=s1(w17),w21=s1(w19),w23=s1(w21),w24=w17 << 1u,w25=s1(w23);\
u32 s1w24=s1(w24),s1w25=s1(w25);\
u32 s0w15=s0(_w15),s0w17=s0(w17),s0w19=s0(w19),s0w21=s0(w21),s0w23=s0(w23);\
u32 xab=a^b;\
{ u32 t1=c_r16 + S1(e) + CH(e,f,g),t2=S0(a) + ((xab&(b^c))^b);\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=c_r17 + w17 + S1(e) + CH(e,f,g),xn=a^b,t2=S0(a) + ((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=c_r18 + S1(e) + CH(e,f,g),xn=a^b,t2=S0(a) + ((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=(e16_0_k19 + q26) + w19 + S1(e) + CH(e,f,g),xn=a^b,t2=S0(a) + ((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
{ u32 t1=(h + SHA256_K40_20) + S1(e) + CH(e,f,g),xn=a^b,t2=S0(a) + ((xn&xab)^b);xab=xn;\
h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2;} \
R40_RND_MAJ(w21,SHA256_K40_21);R40_RND_MAJ(_w15,SHA256_K40_22);\
R40_RND_MAJ(w23,SHA256_K40_23);R40_RND_MAJ(w24,SHA256_K40_24);R40_RND_MAJ(w25,SHA256_K40_25);\
u32 w26=s1w24 + w19 + c26;R40_RND_MAJ(w26,SHA256_K40_26);\
u32 w27=s1w25 + c27;R40_RND_MAJ(w27,SHA256_K40_27);\
u32 w28=s1(w26) + w21 + c28;R40_RND_MAJ(w28,SHA256_K40_28);\
u32 w29=s1(w27) + _c29w;R40_RND_MAJ(w29,SHA256_K40_29);\
u32 w30=s1(w28) + w23 + s0w15 + w14;R40_RND_MAJ(w30,SHA256_K40_30);\
u32 w31=s1(w29) + w24 + _w15;R40_RND_MAJ(w31,SHA256_K40_31);\
u32 w32=s1(w30) + w25 + s0w17;R40_RND_MAJ(w32,SHA256_K40_32);\
u32 w33=s1(w31) + w26 + w17;R40_RND_MAJ(w33,SHA256_K40_33);\
u32 w34=s1(w32) + w27 + s0w19;R40_RND_MAJ(w34,SHA256_K40_34);\
u32 w35=s1(w33) + w28 + w19;R40_RND_MAJ(w35,SHA256_K40_35);\
u32 w36=s1(w34) + w29 + s0w21;R40_RND_MAJ(w36,SHA256_K40_36);\
u32 w37=s1(w35) + w30 + w21 + s0w15;R40_RND_MAJ(w37,SHA256_K40_37);\
u32 w38=(s1(w36) + w31 + s0w23 + _w15)&0x07FFFFFFu;\
u32 xn_38=a^b;\
u32 a38_lo27=((h + SHA256_K40_38) + w38 + S1(e) + CH(e,f,g) + S0(a) + ((xn_38&xab)^b))&0x07FFFFFFu;\
g_draw_k[_bi]=a38_lo27 << 1u;\
if ((QL_V)&1u) g_draw_orig_lo[(bi_lo << 5u)|(q >> 1u)]=lo_even|((a38_lo27&0xFFFFu) << 16u);\
else lo_even=a38_lo27&0xFFFFu;\
hiw=(hiw >> 4u)|(((a38_lo27 >> 16u)&0xFu) << 28u);\
} while (0)
for (u32 ql = 0u; ql < 8u; ql++) {
A3A_ONE_LANE(ql);
}
#undef A3A_ONE_LANE
g_draw_orig_hi[(bi_lo << 3u)|qg]=hiw;
}
}
#undef R40_RND_MAJ
oddeven_sort_16384_draws_asc();
if (run_chunk_ch0(sw.b0,batch_off)) return 1u;
if (run_chunk_ch1(sw.b0,batch_off)) return 1u;
if (run_chunk_ch2(sw.b0,batch_off)) return 1u;
if (run_chunk_ch3(sw.b0,batch_off)) return 1u;
if (run_chunk_ch4(sw.b0,batch_off)) return 1u;
if (run_chunk_ch5(sw.b0,batch_off)) return 1u;
if (run_chunk_ch6(sw.b0,batch_off)) return 1u;
if (run_chunk_ch7(sw.b0,batch_off)) return 1u;
if (run_chunk_ch8(sw.b0,batch_off)) return 1u;
return 0u;
}
LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx) {
u32 p2_c0=(u32)sw_idx;
u32 p2_c1=((u32)(sw_idx >> 32u)&0x1FFFu)|((u32)(mi_lo&0x0007FFFFULL) << 13u);
u32 p2_c2=(u32)(mi_lo >> 19u);
u32 p2_c3=0x80000000u|((u32)(mi_lo >> 51u))|((u32)(mi_hi&0x0003FFFFULL) << 13u);
blk16_t b0;
b0.w[7]=0u;b0.w[8]=0u;b0.w[9]=0u;b0.w[10]=0u;
b0.w[11]=p2_c0^g_coin0;b0.w[12]=p2_c1^g_coin1;
b0.w[13]=p2_c2^g_coin2;b0.w[14]=p2_c3^g_coin3;
b0.w[15]=0u;b0.w[6]=0u;
b0.w[5]=0u - b0.w[14];
b0.w[4]=0u - b0.w[13] - s0(b0.w[5]);
b0.w[3]=0u - b0.w[12] - s0(b0.w[4]);
b0.w[2]=0u - b0.w[11] - s0(b0.w[3]);
b0.w[1]=0u - s0(b0.w[2]);
b0.w[0]=0u - s1(b0.w[14]) - s0(b0.w[1]);
state8_t st15={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,
SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
for (u32 r = 0u; r < 15u; r++) {
st15=sha256_round_val(st15,qb0,sha256_k40_at(r));
qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;
qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14;
}
sw_hoist_t swh;
swh.b0=b0;
swh.a15=st15.w[0];swh.b15=st15.w[1];swh.c15=st15.w[2];
swh.e15=st15.w[4];swh.f15=st15.w[5];swh.g15=st15.w[6];
u32 t1_15_base=st15.w[7] + S1(st15.w[4]) + CH(st15.w[4],st15.w[5],st15.w[6]) + SHA256_K40_15;
u32 t2_15=S0(st15.w[0]) + MAJ(st15.w[0],st15.w[1],st15.w[2]);
swh.a16_base=t1_15_base + t2_15;swh.e16_base=st15.w[3] + t1_15_base;
swh.c26=s0(b0.w[11]);swh.c27=s0(b0.w[12]) + b0.w[11];
swh.c28=s0(b0.w[13]) + b0.w[12];swh.c29=s0(b0.w[14]) + b0.w[13];
swh.w14=b0.w[14];
swh.c_r16=st15.w[6] + SHA256_K40_16;swh.c_r17=st15.w[5] + SHA256_K40_17;swh.c_r18=st15.w[4] + SHA256_K40_18;
for (u32 batch = 0u; batch < R40_BATCHES_WIN; batch++) {
if (run_batch_p2(swh,batch)) return 1u;
}
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_p2(void) {
const u64 lim_hi=R40_G_MACRO_HI,lim_lo=R40_G_MACRO_LO;
u64 mi_hi=0ULL,mi_lo=0ULL;
while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
if ((mi_lo & 0x3FFFFFFFFULL) == 0ULL) {
g_sup_eq12=0ULL;g_sup_f12_p2=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;
g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
g_macro_g1=0u;g_macro_a27=0ULL;g_macro_a32=0ULL;g_macro_a48=0u;
for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) {
if (run_subwindow_p2(mi_hi,mi_lo,sw)) return 1u;
}
u64 nlo=mi_lo + 1ULL;
if (nlo < mi_lo) mi_hi++;
mi_lo=nlo;
}
return 0u;
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void) {
u32 path_hits=0u,core_hits=0u,k6_hits=0u,fib_hits=0u;
for (u32 pid = 0u; pid < 4096u; pid++) {
u32 w16_c=RING_W16_REF^((pid&0xFu) << 12u);
u32 w15_c=RING_W15_L^(((pid >> 4u)&0xFu) << 8u);
u32 w4_c=RING_W4_REF^(((pid >> 8u)&0xFu) << 16u);
u32 dw15_c=0u - (s0(w16_c + B31_DK) - s0(w16_c));
u32 dw11_c=0u - (s1(w16_c + B31_DK) - s1(w16_c));
u32 dw14_c=0u - (s0(w15_c + dw15_c) - s0(w15_c));
u32 dw10_c=0u - (s1(w15_c + dw15_c) - s1(w15_c));
u32 dw12_c=0u - (s0(w4_c + RING_DW4) - s0(w4_c));
u32 m=(dw15_c^RING_DW15)|(dw11_c^RING_DW11)|(dw14_c^RING_DW14)|(dw10_c^RING_DW10)|(dw12_c^RING_DW12);
if (m==0u) path_hits++;
}
for (u32 cid = 0u; cid < 2048u; cid++) {
u32 u0=(cid << 11u)^(cid << 3u)^0x243F6A88u;
u32 u1=(cid << 17u)^(cid << 5u)^0x85A308D3u;
u32 u2=(cid << 13u)^(cid << 7u)^0x13198A2Eu;
u32 u3=(cid << 19u)^(cid << 2u)^0x03707344u;
u32 u4=(cid << 9u)^(cid << 1u)^0xA4093822u;
u32 u5=(cid << 15u)^(cid << 4u)^0x299F31D0u;
u32 w17=u0 + u1;
u32 aL=RING_CA + RING_W16_REF;
u32 bL=(u0&~(CORE_XA|CG25_MASK_U0))|(CORE_XA|CG25_VAL_U0);
u32 cL=(u1&~CORE_M_A19)|CORE_A1_19;
u32 cR=(u1&~CORE_M_A19)|CORE_A2_19;
u32 dL=u5,dR=u5^B31_DK;
u32 eL=RING_CE + RING_W16_REF;
u32 fB=(u2&~(CORE_M_E20|CG25_MASK_U2))|CG25_VAL_U2;
u32 fL=fB|CORE_E1_20,fR=fB|CORE_E2_20;
u32 gB=u3&~CORE_M_E19;
u32 gL=gB|CORE_E1_19,gR=gB;
u32 hR=u4|CG25_MASK_U4,hL=hR + CORE_DE18;
u32 t2L=S0(aL) + MAJ(aL,bL,cL);
u32 t2R=S0(aL) + MAJ(aL,bL,cR);
u32 t1L=hL + S1(eL) + CH(eL,fL,gL) + SHA256_K40_17 + w17;
u32 t1R=hR + S1(eL) + CH(eL,fR,gR) + SHA256_K40_17 + w17;
u32 ok2=(t2L^t2R)|((((dL + t1L) - (t1L + t2L))^((dR + t1R) - (t1R + t2R)))^B31_DK);
if (ok2==0u) core_hits++;
}
for (u32 kid = 0u; kid < 4096u; kid++) {
u32 w_base=RING_W15_L^((kid&0x3Fu) << 19u)^(((kid >> 6u)&0x3Fu) << 1u);
u32 k6_ok=0u;
for (u32 g = 0u; g < 64u; g++) {
u32 wg=w_base^((g&1u) ? K6_B0 : 0u)^((g&2u) ? K6_B1 : 0u)^((g&4u) ? K6_B2 : 0u)
^ ((g&8u) ? K6_B3 : 0u)^((g&16u) ? K6_B4 : 0u)^((g&32u) ? K6_B5 : 0u);
u32 d0_g=s0(wg + RING_DW15) - s0(wg);
u32 d1_g=s1(wg + RING_DW15) - s1(wg);
u32 bad_g=(d0_g^(0u - RING_DW14))|(d1_g^(0u - RING_DW10));
if (bad_g==0u) k6_ok++;
}
if (k6_ok==64u) k6_hits++;
}
for (u32 fid = 0u; fid < 8192u; fid++) {
u32 w_c=(fid << 19u)^(fid << 5u)^fid;
u32 f=s1(w_c);
u32 d1_obs=s1(w_c + B31_DK) - f;
u32 d1_law=((f&0x00200000u) ? 0xFFE00000u : 0x00200000u)
+ ((f&0x00004000u) ? 0xFFFFC000u : 0x00004000u)
+ ((f&0x00001000u) ? 0xFFFFF000u : 0x00001000u);
if (d1_obs==d1_law) fib_hits++;
}
u32 c_ok=((s1(B31_DK)^0x00205000u)|(s0(B31_DK)^0x11002000u)
| (CG25_MASK_U0&CORE_XA)|(CG25_MASK_U2&CORE_M_E20));
return (c_ok==0u && path_hits >= 1u && core_hits==2048u && k6_hits >= 1u && fib_hits==8192u) ? 1u : 0u;
}
u32 r40_ch35_attack(u32 coin0, u32 coin1, u32 coin2, u32 coin3, u32 coin4, u32 coin5, u32 coin6, u32 coin7) {
g_coin0=coin0;g_coin1=coin1;g_coin2=coin2;g_coin3=coin3;
g_coin4=coin4;g_coin5=coin5;g_coin6=coin6;g_coin7=coin7;
g_r40_found=0u;
g_ncores=0u;
if (!preprocess_select_path_and_witness()) return 0u;
phase1_collect_routeB_cores();
if (g_ncores==0u) return 0u;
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
- **In-Sandbox Organizer-Executed Live Census (`verify_h8_mean_sample.py`, `N = 65,536` complete live `B = 1` 148-bit Kreyvium outers, enters no bound):** Exact per-stage counts: dense upstream stages (`>= 2^-7`/outer) `nb1=49,061 (0.7486/tr)`, `nb2=38,365`, `nb4=21,225`, `nb6=10,772`, `nb12=662`, `nlo2=188,125 (max=34<=62)`, `nlo1=128,936 (max=77<=248)`, `hi20=8,901 (0.1358/tr, max=196<=67,584)`; rare deep stages (`< 2^-7`/outer) remain H4-derived first moments with exact complete-outer count & CP95 upper bound `f13=0/65,536 -> CP95 <= 4.57e-05` (consistent with `2^-17.91 = 4.06e-6`), `det_ok=256/256`.
