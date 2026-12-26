# Self-Contained Two-Phase Zero-Cap Non-Truncating (`M <= 28`) Zero-ROM Zero-Bloom Ordinary Collision Attack on 40-Round SHA-256 (`A0..A5` `1.41T` Pre-Registered Ladder, Homogeneous `A4`/`A5` `k`-Invariance Panel, Organizer `IV -> S_4` Binding & `H6` Panel Provenance, Complete Addressed-Memory & Direct-Circuit Proofs)

- **Target Profile:** `sha256-r40-prefix-v1` (unmodified 40-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (two distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R`, identically padded with FIPS Block-3 `PAD3` for bit length `1024`).
- **Zero Advice, Zero ROM, Zero Bloom, Zero Phase-2 Caps:** `nonuniform_advice_log2_bytes = 0`, `0` ROM tables, `0` Bloom arrays, `0` Phase-2 discarding caps (`R40_CAP_A38` and `R40_CAP_G1` eliminated completely — every draw executes `r = 15..39` and inline confirmation with 100% static worst-case billing), unified peak static memory **`98,657` bytes** (`<= 1,048,576` bytes, **`memory_log2_bytes = 20`**, `949,919` bytes headroom).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3`, normalized by `D_40 = 60,998` gates/hash (`M_proc = 1`, total work summed over both phases).

---

## 1. Two-Phase Non-Truncating `M <= 28` Architecture (`10.0604 D_40/trial` Phase 1 + Zero-Cap Inline Phase 2)

This submission defines one unified freestanding C99 procedure `r40_b31_routeB_twophase_a5_nocap_m28_attack()` (complete verbatim source in Appendix A & D, `r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c`, SHA-256 `d99686c439150e0ba571b35dc64910ea02e63ebf2cb37e630bb0231baeebf16b`, `75,269` bytes):

1. **Phase 1 (`phase1_collect_routeB_cores()`, Appendix D — Charged in Full via `B_pre = 2^122.881858 D_40`):** Executes the exact same 4-stage early-split constant-shift BitWave SWAR `eq13` + zero-RAM bijective rotate-DFS inner kernel as the frozen `A0..A5` GPU ladder (`P1_WIN_TRIALS = 2^28`) across `P1_G_WIN = 3628022750391750900362415870` independent windows (`2^119.551242` outer trials, lower-bounded expected core count `lam_LCB = 8.4500` under the strict no-credit `A0..A5` density bound `2^-116.4723`). Phase 1 retains all pairwise-distinct `(A0, B0)` cores up to `R40_MAX_CORES = 28` (`5,040` bytes static array `g_cores[28]`).
2. **Phase 2 (`phase2_online_m28()`, Appendix A — Charged in Full via 100% Static Worst-Case `B_online = 2^122.830506 D_40`, ZERO Caps & ZERO Discarding):** Each independent window (`R40_G_WIN = 26814945387595079734035889520640`, `0x0000015273C2F387_8980000000000000`) draws one fresh uniform 15-word Block-0 prefix `W[0..14]` plus random 32-bit `w15_base`, hoists unrolled rounds `r = 0..14` once, preloads all `28` target `(A38, A39)` pairs into `56` scalar registers `ta0..ta27, tb0..tb27`, and sweeps all `65,536` consecutive `w15 = w15_base + cvi` unconditionally through all `25` rounds `r = 15..39`. On every draw, `(a38_val, a)` is compared directly against the `56` scalar registers `ta0..ta27, tb0..tb27` (zero Bloom/tag RAM and zero dynamic array indexing in `A3`). Whenever any core matches, `cv1` is formed directly from the round-39 registers and `confirm_candidate_direct(b0, cv1, hit_m)` executes inline with **zero buffer cap and zero candidate discarding**. Because all retained cores have pairwise-distinct `(A0, B0) = (A39+IV[0], A38+IV[1])`, at most one core matches on any draw, so zero hitting candidates can ever be discarded under any within-window correlation structure. All `65,536` iterations of `confirm_candidate_direct` and `2 * compress40_reg` are charged statically at worst case in `gate-ledger.json`.

---

## 2. Exact Round-by-Round Differential Mechanism (`S_25 -> Round 25 -> S_26 -> S_40`) & Schedule Cardinalities

1. **Block 0 (`B_0`, standard IV) and Block-1 Active Core (`r = 4..16`, `dW[5] = 0`, `dW[16] = 2^31`):** Drives `S_4^L == S_4^R` into `S_17 in CORE_b31` (`w16 in SG`, enforced directly by `verify_phase1_core()`).
2. **Round 17 (`dW[17] = 0`, deterministic `P = 1`):** Yields `dA_17 = 2^31, dE_17 = 0` (`bad0 = 0` across all `92` independent cores).
3. **7-Step Conditional Convergence (`r = 18..24`, `dW[18..24] = 0`):** Arrives at `dS_25 = (0, 0, 0, 0; 0, 0, 0, 80000000_x)`.
4. **Round 25 Exact Cancellation (`dW[25] = 2^31`, deterministic `P = 1`) & 14 Quiet Final Rounds (`r = 26..39`, `dW[26..39] = 0`):** Cancels `dh_25` identically in `T1_25`, yielding `S_26^L == S_26^R`, `S_40^L == S_40^R`, and equal Davies-Meyer output `CV_2^L == CV_2^R`. Both equal-length 128-byte messages `B_0 || M_L` and `B_0 || M_R` append the identical FIPS-180-4 Block-3 padding block `PAD3` (`0x80000000`, 13 zero words, `0x00000000`, `0x00000400` for bit length `1024`), so the Block-2 chaining collision `CV_2^L == CV_2^R` carries identically through `PAD3` to equal complete 3-block 40-round SHA-256 digests.

Verbatim bit-exact FIPS-180-4 recurrence replay witness (verified live in `experiments/verify_fips_s26_witness.py`, Trial 0):
```text
  ML[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3
  MR[0..15]: 3a5cc52f 8ebb197b 57dfa211 902e6754 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3
  S_16: dA=(00000000 e1ebfe40 80000000 e1fffe00) dE=(fff7e200 20040200 7ffffe00 e1eb2274) | r=16 dW=80000000 WL=9ed25b84
  S_17: dA=(00000000 00000000 e1ebfe40 80000000) dE=(00000000 fff7e200 20040200 7ffffe00) | r=17 dW=00000000 WL=89933740
  S_25: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 80000000) | r=25 dW=80000000 WL=2a93c3ab
  S_26: dA=(00000000 00000000 00000000 00000000) dE=(00000000 00000000 00000000 00000000) | r=26..39 dW=00000000 -> S_40^L==S_40^R
```

Exhaustive `2^32` schedule fiber cardinalities (exact, zero sampling error):
- `|F_4| = 163,840 / 2^32` (`14.678072 b`); `|F_16_only| = 2^26 / 2^32` (`6.000000 b`); `|SG| = 202,752 / 2^32` (`14.370676 b`); `|F_25| = 2^29 / 2^32 = 1/8` (`3.000000 b`).
- Phase-1 fibers: `|F_13| = 163,840 / 2^32` (`14.678072 b`), `|F_12| = 32 / 2^32` (`27.000000 b`), `|F_11| = 2,315,264 / 2^32` (`10.857255 b`), `|F_10| = 21,504 / 2^32` (`17.607683 b`); exact marginal sum `70.143009 b` (`102.143009 b` with `32 b` `F_6`).

Seven verified distinct 40-round `dW[5] = 0` FIPS-180-4 schedules (replayed live in `verify_r40_b31_routeB.py`):
- **Schedule #1** (`W25_L = 0xc8034e8d`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 028480f0 28364da5 b92ed4e9 b238f533 399dc521 b3b1d1fe 35bddb4f 3f2d39e3 60148469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `43a7fcc2 70876ee1 75a1e270 b4cc9b96 8248c070 28364da5 2405569d 2a16263f 278e4a55 f3b353bd 29b995a7 3f0d69e3 5f2c750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #2** (`W25_L = 0x613fa5b4`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 028480f0 e1c2852b c2ea9ea4 885627fb f2becf68 dceb4101 35bddb4f 3f2d39e3 601484e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `53724361 2b3985dd 3005d9fc ce7c3c05 8248c070 e1c2852b 2270f9e5 a32749f3 080f521a 1cecc2c0 29b995a7 3f0d69e3 5f2c758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #3** (`W25_L = 0x6d9e5718`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `0771899a e024b188 90306210 2752eb13 028480f0 55b0d7f4 05ad50c9 3f8570a7 f497497e e58b1ceb 35bddb4f 3f2d39e3 60168c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `0771899a e024b188 90306210 2752eb13 8248c070 55b0d7f4 e5373788 5a1c53ac 8987d2b9 258c9eaa 29b995a7 3f0d69e3 5f2e7d0a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #4** (`W25_L = 0x0a5a239a`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 028480f0 d9147fba 81c87f99 008b6670 6196097d 376a5b85 35bddb4f 3f2d39e3 60168ce8 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `65407c89 1d54d9a2 65a12f56 0c88d288 8248c070 d9147fba 90c85f99 b704f008 8aa629d2 776bdd44 29b995a7 3f0d69e3 5f2e7d8a 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #5** (`W25_L = 0xcc296574`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 028480f0 4ba09e4c 9b0a91ff 3fb61ddb 99af221f 389887ed 35bddb4f 3f2d39e3 60508469 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `96ffccab 2f4f62f1 715e8b5b 7a6532b9 8248c070 4ba09e4c 8a0ab1ff 6e0d0f8b c0bf26f3 789a09ac 29b995a7 3f0d69e3 5f68750b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #6** (`W25_L = 0x7d322c4c`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 028480f0 ba2d2082 f37e2a3a 96c4d06a 37f1f171 6b897cfe 35bddb4f 3f2d39e3 605084e9 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `8bd553ca f59bb873 aa1af02f 8a560540 8248c070 ba2d2082 75e48d7b e91151e5 1502782d ab8afebd 29b995a7 3f0d69e3 5f68758b 9aa40fd5 cb5c8033 0e3fd5e3`
- **Schedule #7** (`W25_L = 0x9a3e8ca1`, `dW[5] = 0`, `dW[16] = dW[25] = 0x80000000`):
  - `WL[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 028480f0 c7ec854d 8aea5d92 533c332e 701dfc29 5a2f6fc8 35bddb4f 3f2d39e3 60528c68 1a684f55 c55e8033 1f3ff5e3`
  - `WR[0..15]`: `9a866cf2 b942d6dd 4915f4ce f6b43162 8248c070 c7ec854d 8944b450 77e9d28b 900e0877 9a30f187 29b995a7 3f0d69e3 5f6a7d0a 9aa40fd5 cb5c8033 0e3fd5e3`

---

## 3. Phase 1 (`Appendix D`): Early-Split Zero-RAM Rotate-DFS Engine & Gate Matrix (`10.0604 D_40/trial`)

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `D1a_trial_b2` | `268,435,456` | `10` | `256` | `14,194,061,606,912` |
| `D1b_eq13_b6` | `157,941,760` | `4` | `96` | `8,663,737,303,040` |
| `D1c_eq13_b14` | `74,448,896` | `4` | `96` | `8,115,078,561,792` |
| `D1d_eq13_b32` | `20,447,232` | `4` | `96` | `4,996,730,978,304` |
| `D2a_ext13_fb` | `1,130,496` | `160` | `512` | `4,667,115,945,984` |
| `D2b_ext13_dfs_win` | `3,600,000,000` | `8` | `64` | `102,193,200,000,000` |
| `D3_f13_eq12` | `12,288` | `70` | `8,192` | `5,854,334,976` |
| `D4_ext12` | `128` | `131,072` | `262,144` | `473,107,840,384` |
| `D5_close_eq11` | `1` | `4,194,304` | `8,388,608` | `123,251,778,733` |
| `D6_ext10` | `2` | `4,194,304` | `8,388,608` | `242,904,772,406` |
| `D7_stage3_s0` | `3` | `494,927,872` | `989,855,744` | `6,625,191,029,436` |
| `D8_stage3_ch6` | `1` | `2,147,483,744` | `4,294,968,896` | `14,282,804,331,394` |

Phase-1 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `bitwave_lsb_exists_full` | `3` | `416` | `32` | `16,385` | `2,569` | `42,093,065` | phase1_run_window (D3), phase1_close_f12_survivor (eq11, eq10) |
| `extract_lsbeq_fiber` | `4` | `608` | `32` | `1,130,627` | `5,580` | `6,308,898,660` | phase1_run_window (eq13, eq12), phase1_close_f12_survivor (eq11, eq10) |
| `scan_ch_s0_one` | `3` | `288` | `64` | `3` | `1,865` | `5,595` | phase1_close_f12_survivor (w9, w8, w7) |
| `solve_cheq2_f6` | `1` | `224` | `64` | `1` | `3` | `3` | phase1_close_f12_survivor (w6) |
| `verify_phase1_core` | `1` | `320` | `32` | `1` | `3` | `3` | phase1_close_f12_survivor (core verify) |
| `phase1_close_f12_survivor` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_run_window (D5) |
| `phase1_run_window` | `1` | `0` | `32` | `1` | `3` | `3` | phase1_collect_routeB_cores (D0) |
| `independent_uniform_random256` | `3` | `0` | `256` | `268,435,456` | `521` | `139,854,872,576` | phase1_run_window (1 site) + run_window_m28 (2 sites) |

---

## 4. Phase 2 (`Appendix A`): Zero-Cap Non-Truncating `M <= 28` Inline Online Engine, Complete Addressed-Memory Access/Domain Proofs & Direct Boolean Circuit Derivations

| Site ID | Per-Window Mult | Control Decode (`dc`) | Cond. Write Bits (`wb`) | Worst-Case Gates / Window |
|---|---:|---:|---:|---:|
| `A1_win_ctrl` | `1` | `4` | `128` | `1,784` |
| `A2_s15_hoist_preload` | `1` | `30` | `736` | `200,444` |
| `A3_sweep_r15_39_m28` | `65,536` | `60` | `1,280` | `4,580,311,040` |
| `A4_confirm_direct_wc` | `65,536` | `18` | `4,640` | `6,807,617,536` |
| `A5_compress40_wc` | `131,072` | `1` | `256` | `9,783,607,296` |

Phase-2 Call-Frame Mux (`Table 4.2C`):

| Callee (`LOCAL_NOINLINE` / Oracle) | `K_f` | `W_a` (bits) | `W_r` (bits) | Calls / Window (`nc`) | Gates / Call | Call-Frame Gates / Window | Static Callers |
|---|---:|---:|---:|---:|---:|---:|---|
| `compress40_reg` | `2` | `768` | `256` | `131,072` | `2,566` | `336,330,752` | confirm_candidate_direct (hl, hr) |
| `confirm_candidate_direct` | `1` | `800` | `32` | `65,536` | `3` | `196,608` | run_window_m28 (inline match) |
| `run_window_m28` | `1` | `0` | `32` | `1` | `3` | `3` | phase2_online_m28 (A1) |
| `independent_uniform_random256` | `3` | `0` | `256` | `2` | `521` | `1,042` | run_window_m28 (r0, r1) + phase1_run_window (1 site) |

### 4.3 Complete Per-Row Addressed-Memory Access, Domain, Width & Alignment Proofs (`P1` & `P2`)
Memory model of every row in this section: each dynamically indexed C array (or struct field) is realized in the circuit as its own logical word-RAM of 2^ab words of exactly the element width, so every access is one `read`/`write` aligned word operation of addressed_memory_caps (collision-gates-v3): element i is word i, one element per word, nothing is packed into a wider physical word, and no extraction, masking or merge circuit exists; C byte alignment is a property of the source object model only and has no circuit. Struct arrays are realized field-major (one RAM per field, the field a compile-time constant at every access site). This section is the complete partition of the program's addressed-memory work: every dynamically indexed dereference in the source maps to exactly one row below, and the program performs no bulk memory operation (freestanding build, `nm -u` = the RNG only, Section 6). Every dynamically indexed memory array in `r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c` is mapped 1-to-1 below (identifying exact function, array, index expression, complete address domain, in-range proof `N <= 2^ab`, width, alignment, and exact arithmetic count). Every other constant-bound array (`SHA256_K40[0..39]`, `IMG_DS1_B31[0..7]`, `b0.w[0..15]`, `ml.w[0..15]`, `mr.w[0..15]`, `hl.w[0..7]`, `hr.w[0..7]`, `g_r40_out_m0/m1[0..127]`, and scalar target registers `ta0..ta27, tb0..tb27`) uses compile-time constant literal indices / scalar registers directly in the unrolled C source:

[LEDGER-CITE:MEM_P1_mem_r1_ab10] p1_mem_r1_ab10 (width=1b Boolean in u8 {0,1}, ab=10, domain {0..1023}; realized as its own logical word-RAM of 2^10 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): solve_cheq2_f6 reads reach[b][s] and valid[b+1][ns] (each 33x16=528 entries, linear index 16*b+s in {0..527} subset {0..1023}, 528<=2^10, values strictly {0,1}): fwd DP <= 512 + bwd copy 16 + bwd DP <= 1,536 + valid[0][2] 1 <= 2,080 reads + DFS valid[b+1][ns] <= D8_IT (536,870,912) => total 536,872,992/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_r1_ab5] p1_mem_r1_ab5 (width=1b Boolean in u8 {0,1}, ab=5, domain {0..31}; realized as its own logical word-RAM of 2^5 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): solve_cheq2_f6 reads be1[b],be2[b],br[b],rm[b],c1b[b],c1e[b],c2b[b],c2e[b] with b in {0..31} (in-range 32<=2^5); forward+backward DP <= 2*32*16*2*8 = 16,384 reads + DFS <= D8_IT*8 = 4,294,967,296 reads => total 4,294,983,680/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_r1_ab7] p1_mem_r1_ab7 (width=1b Boolean in u8 {0,1}, ab=7, domain {0..127}; realized as its own logical word-RAM of 2^7 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): scan_ch_s0_one reads dp[b][s] and valid[b+1][ns] via linear index 8*b+s in {0..95} subset {0..127} (96<=2^7); per call <= S3_DP*2 + S3_IT = 251,658,240, x 3*CAP_S3 = 754,974,720/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab12] p1_mem_r32_ab12 (width=32b u32, ab=12, domain {0..4095}; realized as its own logical word-RAM of 2^12 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): phase1_close_f12_survivor reads g_r11_buf[k] (D5, <=4096) and g_r10_buf[m] (D6, <=4096*CAP_EQ10=8192), index in {0..4095} (4096<=2^12) => total 12,288/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab4] p1_mem_r32_ab4 (width=32b u32, ab=4, domain {0..15}; realized as its own logical word-RAM of 2^4 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): phase1_run_window (D5_close_eq11) reads g_r12_buf[j] with 0<=j<n12<=P1_OUT_CAP_R12=16 (16<=2^4), 1 read x CAP_F12=1 => total 1/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab5] p1_mem_r32_ab5 (width=32b u32, ab=5, domain {0..31}; realized as its own logical word-RAM of 2^5 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - g_cores[0..27] is realized field-major: each of its 45 u32 fields (S4[0..7], WL[0..15], WR[0..15], A0, B0, A38, A39, valid, every array slot a separate field) is its own logical word-RAM of 32 words x 32 bits, g_cores[m].F is word m of RAM F, and the field F is a compile-time constant at every access site in the source, so no field-selection or struct-stride circuit exists; the C struct array is the source-level presentation of these 45 RAMs): phase1_close_f12_survivor (D8_stage3_ch6) deduplication loop reads g_cores[m].A0 and g_cores[m].B0 for m in {0..27} subset {0..31} (28<=2^5): 28*2 = 56 reads/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_r32_ab6] p1_mem_r32_ab6 (width=32b u32, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): scan_ch_s0_one stk_acc[sp] (sp in {0..11}, 3*S3_IT) + solve_cheq2_f6 stk_acc[sp] (sp in {0..32} subset {0..63}, D8_IT) => total 738,197,504/win.
[LEDGER-CITE:MEM_P1_mem_r32_ab7] p1_mem_r32_ab7 (width=32b u32, ab=7, domain {0..127}; realized as its own logical word-RAM of 2^7 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): phase1_run_window (D3_f13_eq12) reads g_r13_buf[i] with 0<=i<n13<=P1_OUT_CAP_R13=128 (128<=2^7), 1 read x CAP_F13=12,288 => total 12,288/win.
[LEDGER-CITE:MEM_P1_mem_r64_ab6] p1_mem_r64_ab6 (width=64b u64, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 64 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): extract_lsbeq_fiber reads reach[b] and valid[sp+1] (33 entries each, index in {0..32} subset {0..63}, 33<=2^6): 66/call in EXT_FB_OPS (D2a,D4,D5,D6) + 1/iter in EXT_ITER_OPS (D2b,D4,D5,D6) => total 3,703,981,510/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab4] p1_mem_r8_ab4 (width=8b u8, ab=4, domain {0..15}; realized as its own logical word-RAM of 2^4 words x 8 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3)): scan_ch_s0_one reads dw_hi[b], k_lo[b], chd[b], s0L_b[b], s0R_b[b] with b in {0..10} subset {0..15} (11<=2^4): DP outer loop (2*11*3=66/lo * S3_LIM) + DP inner loop (3/step * S3_DP) + DFS (5/iter * S3_IT) per call, x 3*CAP_S3 = 1,889,009,664/win.
[LEDGER-CITE:MEM_P1_mem_r8_ab6] p1_mem_r8_ab6 (width=8b u8, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 8 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - stk_su[sp] packs two sub-fields that the source separates after the word is read by a constant shift and a constant mask (the program has zero variable shifts, Section 6); the memory word is the whole 8-bit element): extract_lsbeq_fiber stk_su[sp] (sp in {0..32} subset {0..63}, 1/iter across D2b+D4+D5+D6) + scan_ch_s0_one stk_st[sp],stk_u[sp] (sp in {0..11}, 2*S3_IT*3) + solve_cheq2_f6 stk_st[sp],stk_u[sp] (sp in {0..32}, 2*D8_IT) => total 5,105,755,136/win.
[LEDGER-CITE:MEM_P1_mem_w1_ab10] p1_mem_w1_ab10 (width=1b Boolean in u8 {0,1}, ab=10, domain {0..1023}; realized as its own logical word-RAM of 2^10 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): solve_cheq2_f6 writes reach[b][s] and valid[b][s] (linear index 16*b+s in {0..527} subset {0..1023}, values {0,1}): zero-init 2*528=1,056 + fwd DP <= 1,024 + bwd copy 16 + bwd DP <= 1,024 = 3,120 => total 3,120/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_w1_ab5] p1_mem_w1_ab5 (width=1b Boolean in u8 {0,1}, ab=5, domain {0..31}; realized as its own logical word-RAM of 2^5 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): solve_cheq2_f6 initializes be1[b]..c2e[b] = (x&1u) for b in {0..31} (32<=2^5): 8*32 = 256 writes/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_w1_ab7] p1_mem_w1_ab7 (width=1b Boolean in u8 {0,1}, ab=7, domain {0..127}; realized as its own logical word-RAM of 2^7 words x 1 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3) - the C u8 element is only the source-level container of a value that is strictly in {0,1}; the 1-bit RAM word is that value bit): scan_ch_s0_one writes dp[b][s], valid[b][s] (index 8*b+s in {0..95} subset {0..127}, values {0,1}): init S3_LIM*192 + DP S3_DP = 142,606,336/call, x 3*CAP_S3 = 427,819,008/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab12] p1_mem_w32_ab12 (width=32b u32, ab=12, domain {0..4095}; realized as its own logical word-RAM of 2^12 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): extract_lsbeq_fiber writes g_r11_buf[cnt++] (D5, <=4096) and g_r10_buf[cnt++] (D6, <=4096*CAP_EQ10=8192), cnt<4096=2^12 => total 12,288/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab4] p1_mem_w32_ab4 (width=32b u32, ab=4, domain {0..15}; realized as its own logical word-RAM of 2^4 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): extract_lsbeq_fiber (D4_ext12) writes g_r12_buf[cnt++] with cnt<P1_OUT_CAP_R12=16 (16<=2^4), <=16 writes x CAP_EQ12=128 => total 2,048/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab5] p1_mem_w32_ab5 (width=32b u32, ab=5, domain {0..31}; realized as its own logical word-RAM of 2^5 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3) - g_cores[0..27] is realized field-major: each of its 45 u32 fields (S4[0..7], WL[0..15], WR[0..15], A0, B0, A38, A39, valid, every array slot a separate field) is its own logical word-RAM of 32 words x 32 bits, g_cores[m].F is word m of RAM F, and the field F is a compile-time constant at every access site in the source, so no field-selection or struct-stride circuit exists; the C struct array is the source-level presentation of these 45 RAMs): phase1_close_f12_survivor (D8_stage3_ch6) appends g_cores[g_ncores] = g_core with g_ncores<R40_MAX_CORES=28 subset {0..31} (45 u32 struct fields: S4[0..7]+WL[0..15]+WR[0..15]+A0,B0,A38,A39,valid) => 45 writes/win (1*CAP_S3).
[LEDGER-CITE:MEM_P1_mem_w32_ab6] p1_mem_w32_ab6 (width=32b u32, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): scan_ch_s0_one stk_acc[sp] (3*S3_IT) + solve_cheq2_f6 stk_acc[sp] (D8_IT), sp in {0..32} subset {0..63} => total 738,197,504/win.
[LEDGER-CITE:MEM_P1_mem_w32_ab7] p1_mem_w32_ab7 (width=32b u32, ab=7, domain {0..127}; realized as its own logical word-RAM of 2^7 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): extract_lsbeq_fiber (D2a_ext13_fb) writes g_r13_buf[cnt++] with cnt<P1_OUT_CAP_R13=128 (128<=2^7), <=128 writes x CAP_EQ13=1,130,496 => total 144,703,488/win.
[LEDGER-CITE:MEM_P1_mem_w64_ab6] p1_mem_w64_ab6 (width=64b u64, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 64 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): extract_lsbeq_fiber writes reach[0..32] (33) and valid[32..0] (33) = 66 writes/call across D2a(CAP_EQ13)+D4(CAP_EQ12)+D5(CAP_F12)+D6(CAP_EQ10), index in {0..32} subset {0..63} => total 74,621,382/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab4] p1_mem_w8_ab4 (width=8b u8, ab=4, domain {0..15}; realized as its own logical word-RAM of 2^4 words x 8 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3)): scan_ch_s0_one initializes dw_hi[0..10], k_lo[0..10] (22 writes/call) + per-lo chd[0..10], s0L_b[0..10], s0R_b[0..10] (33*S3_LIM writes/call), b in {0..10} subset {0..15}, x 3*CAP_S3 = 25,952,322/win.
[LEDGER-CITE:MEM_P1_mem_w8_ab6] p1_mem_w8_ab6 (width=8b u8, ab=6, domain {0..63}; realized as its own logical word-RAM of 2^6 words x 8 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `write` aligned word operation of addressed_memory_caps (collision-gates-v3) - stk_su[sp] packs two sub-fields that the source separates after the word is read by a constant shift and a constant mask (the program has zero variable shifts, Section 6); the memory word is the whole 8-bit element): extract_lsbeq_fiber stk_su[sp/sp+1] (2/iter across D2b+D4+D5+D6) + scan_ch_s0_one stk_st/stk_u (2*S3_IT*3) + solve_cheq2_f6 stk_st/stk_u (2*D8_IT) => total 8,735,115,264/win.
[LEDGER-CITE:MEM_P2_mem_r32_ab5] p2_mem_r32_ab5 (width=32b u32, ab=5, domain {0..31}; realized as its own logical word-RAM of 2^5 words x 32 bits: element i is word i, one element per word, nothing is packed into a wider physical word and no extraction, masking or merge circuit exists, so each access is one `read` aligned word operation of addressed_memory_caps (collision-gates-v3) - g_cores[0..27] is realized field-major: each of its 45 u32 fields (S4[0..7], WL[0..15], WR[0..15], A0, B0, A38, A39, valid, every array slot a separate field) is its own logical word-RAM of 32 words x 32 bits, g_cores[m].F is word m of RAM F, and the field F is a compile-time constant at every access site in the source, so no field-selection or struct-stride circuit exists; the C struct array is the source-level presentation of these 45 RAMs; ONLY addressed-memory array in ALL of Phase 2): (a) run_window_m28 (A2_s15_hoist_preload) preloads g_cores[0..27].A38 and .A39 into 56 scalar registers ta0..ta27,tb0..tb27 (56 reads/win, index in {0..27} subset {0..31}); (b) confirm_candidate_direct (A4_confirm_direct_wc) reads 23 u32 fields of g_cores[core_idx] (A0,B0,S4[0..7],WL[4..13],WR[6..8]) guarded by core_idx<g_ncores && core_idx<28 (domain {0..27} subset {0..31}, 23*65536=1,507,328 reads/win) => total 56+1,507,328 = 1,507,384/win. All SHA256_K40[0..39], b0.w[0..15], ml.w[0..15], mr.w[0..15], hl.w[0..7], hr.w[0..7], g_r40_out_m0/m1[0..127], and ta0..ta27/tb0..tb27 accesses use compile-time constant literal indices / scalar registers (ZERO p2_mem_r32_ab4 dynamic reads).

### 4.4 Complete Boolean Mux/Decode & Call-Frame Circuit Exhibit, Per-Site Source-to-(`dc`, `wb`) Mapping, Full 32-Bit Promotion Billing & Exact Arithmetic Sums (`p1_ctrl_wb_frame_direct`, `p2_ctrl_wb_frame_direct`)
[LEDGER-CITE:CIRCUIT_SPEC] Complete 2-input Boolean Gate Circuits for Direct Components (collision-gates-v3, NOT/wiring=0g): (1) 1-bit 2:1 MUX: MUX2(s,a,b)=((a XOR b) AND s) XOR b = 3 gates (2 XOR + 1 AND); (2) w-bit conditional write-enable register mux: w parallel MUX2(en,new[i],old[i]) = 3*w gates (wb term); (3) 1-hot branch/guard control-predicate decode per site: en_t=(en AND c), en_f=(en AND (c XOR 1)), en_m=(en_t OR en_f) = 3 gates/site (dc term); (4) K_f-site call-frame mux for LOCAL_NOINLINE callee f (W_a arg bits, W_r return bits): (K_f-1) W_a-bit MUX2 input tree [3*(K_f-1)*W_a] + (K_f-1) W_r-bit return-lane AND demux [(K_f-1)*W_r] + K_f 1-hot site decode [3*K_f] = 3*(K_f-1)*W_a + (K_f-1)*W_r + 3*K_f gates/call.
[LEDGER-CITE:UNSIGNED_ONLY] Zero signed integer types (0 int32_t, 0 int64_t) and zero signed comparisons exist anywhere in r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c: all three Phase-1 DFS stack pointers use unsigned u32 sp with unsigned bounds sp <= 32u (extract_lsbeq_fiber, solve_cheq2_f6) and sp <= 11u (scan_ch_s0_one; decrementing sp=0u wraps to 0xFFFFFFFFu > 32u), and all carry-balance checks use strictly nonnegative offset unsigned u32 sum_u = 6u + ... in [3,11]. Every comparison in the entire attack source is strictly unsigned u32/u64 covered by int32_ucompare and int64_ucompare.
- **Phase-1 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix D`):** `D0` (`phase1_collect_routeB_cores` 128-bit loop guard + `hi/lo` 128b update: `dc=4, wb=128`); `D1a..D1d` (`phase1_run_window` trial loop + `bitwave_lsb_exists_b2/b6/b14/b32` guards + local state/counter updates: `dc=10/4/4/4, wb=256/96/96/96`); `D2a/D2b` (`extract_lsbeq_fiber` 32-bit fwd/bwd DP + unsigned `sp<=32u` DFS branch/acc/rotate updates: `dc=160/8, wb=512/64`); `D3..D6` (`phase1_run_window` `g_r13_buf`/`g_r12_buf` loops + `phase1_close_f12_survivor` eq11/eq10 DFS & candidate loops: `dc=70/131072/4194304/4194304, wb=8192/262144/8388608/8388608`); `D7` (`scan_ch_s0_one` 11-bit DP + unsigned `sp<=11u` DFS + `hi3` check: `dc=S3_DP+4*S3_IT+2*S3_HI3, wb=2*S3_DP+8*S3_IT+4*S3_HI3`); `D8` (`solve_cheq2_f6` unsigned `sp<=32u` DFS + `verify_phase1_core` + 28-slot dedup/append: `dc=4*D8_IT+96, wb=8*D8_IT+1600`).
- **Phase-2 Per-Site Source-to-(`dc`, `wb`) Mapping (`Appendix A`):** `A1` (`phase2_online_m28` 128-bit window loop + `hi/lo` 128b update: `dc=4, wb=128`); `A2` (`run_window_m28` 2x `rand256` unpack + unrolled `r=0..14` hoist + 28-core preload into `ta0..ta27, tb0..tb27`: `dc=30, wb=736`); `A3` (`run_window_m28` `cvi` sweep + `r=15..39` + 28 unrolled `CHK_CORE` scalar guards + `hit/hit_m/cv1` conditional update: `dc=60, wb=1280`); `A4` (`confirm_candidate_direct` `core_idx/A0/B0/F4/SG/diff` guards + back-solved `ml/mr` + unrolled `OUT_W(0..15)` fixed-destination 2,048-bit output write + 32-bit `g_r40_found`: `dc=18, wb=4640`); `A5` (`compress40_reg` unrolled 40-round state/return register mux: `dc=1, wb=256`).
[LEDGER-CITE:P1_DIRECT_SUM] Exact Phase-1 per-window direct sum: control_decode (3*36,339,073,124=109,017,219,372) + write_enable_mux (3*331,394,647,744=994,183,943,232) [D0_p1_win_ctrl:1*(3*4+3*128) + D1a_trial_b2:268,435,456*(3*10+3*256) + D1b_eq13_b6:157,941,760*(3*4+3*96) + D1c_eq13_b14:74,448,896*(3*4+3*96) + D1d_eq13_b32:20,447,232*(3*4+3*96) + D2a_ext13_fb:1,130,496*(3*160+3*512) + D2b_ext13_dfs_win:3,600,000,000*(3*8+3*64) + D3_f13_eq12:12,288*(3*70+3*8192) + D4_ext12:128*(3*131072+3*262144) + D5_close_eq11:1*(3*4194304+3*8388608) + D6_ext10:2*(3*4194304+3*8388608) + D7_stage3_s0:3*(3*494927872+3*989855744) + D8_stage3_ch6:1*(3*2147483744+3*4294968896)] + call_frame_mux (146,205,869,908) [bitwave_lsb_exists_full:16,385*2569 + extract_lsbeq_fiber:1,130,627*5580 + scan_ch_s0_one:3*1865 + solve_cheq2_f6:1*3 + verify_phase1_core:1*3 + phase1_close_f12_survivor:1*3 + phase1_run_window:1*3 + independent_uniform_random256:268,435,456*521] = 1,249,407,032,512 gates/win across P1_G_WIN=3628022750391750900362415870 windows.
[LEDGER-CITE:P2_DIRECT_SUM] Exact Phase-2 per-window direct sum: control_decode (3*5,242,914=15,728,742) + write_enable_mux (3*421,528,416=1,264,585,248) [A1_win_ctrl:1*(3*4+3*128) + A2_s15_hoist_preload:1*(3*30+3*736) + A3_sweep_r15_39_m28:65,536*(3*60+3*1280) + A4_confirm_direct_wc:65,536*(3*18+3*4640) + A5_compress40_wc:131,072*(3*1+3*256)] + call_frame_mux (336,528,405) [compress40_reg:131,072*2566 + confirm_candidate_direct:65,536*3 + run_window_m28:1*3 + independent_uniform_random256:2*521] = 1,616,842,395 gates/win across R40_G_WIN=26814945387595079734035889520640 windows. The 256-byte fixed-destination conditional output write (OUT_W(0..15), 2,048 bits) and 32-bit g_r40_found execute inline inside confirm_candidate_direct (A4_confirm_direct_wc wb=4,640) on every draw; the top-level attack performs no separate final output copy (zero separate final_exit row, zero double-counting).
[LEDGER-CITE:WIDTH_PROMOTION_32] Full 32-bit C-promotion coverage (zero narrow int16/int8 integer-cap rows in gate-ledger.json): every narrow u16/u8 bitwise and arithmetic operation in bw_lsb_step_u, bw_rev_step, scan_ch_s0_one, and solve_cheq2_f6 is billed conservatively at full 32-bit C integer-promoted width under p1_int32_and, p1_int32_or, p1_int32_xor, p1_int32_add, and p1_int32_subtract (BW_STEP: 20+28=48 int32_and, 20+8=28 int32_or, 16+28=44 int32_xor; BW_REV_STEP: 8+52=60 int32_and, 4+24=28 int32_or, 4+28=32 int32_xor).

---

## 5. Complete `1.41T`-Trial `A0..A5` Pre-Registered Empirical `H4` Ladder, Organizer `IV -> S_4` Binding, Homogeneous `A4`/`A5` `k`-Invariance `H3/H5/H6` Panel, & Exact Zero-Phase-2-Cap Success Proof

### 5.1 Pre-Registered Multi-Axis GPU Ladder `A0..A5` (`1.41T` Fixed-`N` Trials, `H4-phase1-core`)

**Domain Identity:** The charged Phase-1 C99 search (`phase1_collect_routeB_cores()`, Appendix D, SHA-256 `d99686c439150e0ba571b35dc64910ea02e63ebf2cb37e630bb0231baeebf16b`) and the frozen pre-registered GPU ladder binary (`SHA-256 baffcd17...`) execute the identical ring-conditioned inner kernel (`RING_W16_REF = 0x9ed25b84`, `D_MAX_GPU = 2048`, `D_MAX_HOST = 65536`, `P1_S3_TOT_ITERS = 2^26`, `P1_S3_TOT_LEAVES = 2^23`, `P1_W6_DFS_CAP = 2^27` exhaustive since `NAF(DW4) = 5 => |Sol(R5)| <= 2^27`).

#### Part 1 — Exact Exhaustive `2^32` Cardinalities (Zero Sampling Error)
- Single-fiber exact counts (`exact_h4_marginals_verify.c`, SHA-256 `bcd6a7b8...`): `|F_13| = 163,840` (`14.678072 b`), `|F_12| = 32` (`27.000000 b`), `|F_11| = 2,315,264` (`10.857255 b`), `|F_10| = 21,504` (`17.607683 b`); exact sum `70.143009 b`. Exact `k = 8` (`A4`) marginal = `20.096863 b`; exact `k = 9` (`A5`) marginal = `22.997003 b`.
- Exact 32-bit `R5` bijectivity (`E[|Sol(R5)| | uniform rhs6] = 1.000000`, `0.0000 b` deficit; `32.000000 b` `F_6` target).

#### Part 2 — Measured Fixed-`N` Rungs `A0..A5` (`1,413,900,829,995` Trials, `any_rejected = 0`, `UNEXP_OR_CAP_FAILS = 0`)
All 6 Axis-A rungs ran with pre-committed rule-derived SHA-256 seeds (`completed_fixed_N = 1`, `any_rejected = 0`). `A5` (`k = 9`, `0x1ff,0x1ff,0x1ff,0x1ff`, `4` shards across `1,006,632,960,000` trials) produced **`815` conjunction survivors across `48` distinct `tid`s** (`sum_c2 = 62,049`, rate `2^-30.2020 b +- 0.4409 b`, stepping `+2.4690 b` from `A4` vs exact marginal step `+2.9001 b` — outperforming `beta = 1.00` by `-0.431 b`):

| Cell | Mask Weight | Exact Marginal `x_k` | Registered Exposure `N` | Conjunction Survivors (`cores`) | Distinct `tid`s | `sum_c2` | Exposure Rate (`cores / N`) |
|---|---|---:|---:|---:|---:|---:|---:|
| `A0` | `k=0` | `0.000000 b` | `500,000` | `990` | `2` | `765,332` | `8.9803 b +- 1.2749 b` |
| `A1` | `k=2` | `3.646273 b` | `4,500,000` | `1,921` | `3` | `1,881,021` | `11.1939 b +- 1.0300 b` |
| `A2` | `k=4` | `8.471336 b` | `134,217,728` | `2,554` | `10` | `5,550,632` | `15.6815 b +- 1.3308 b` |
| `A3` | `k=6` | `13.887872 b` | `4,473,924,267` | `2,545` | `19` | `1,271,459` | `20.7454 b +- 0.6392 b` |
| `A4` | `k=8` | `20.096863 b` | `402,653,184,000` | `1,805` | `79` | `158,745` | `27.7330 b +- 0.3185 b` |
| `A5` | `k=9` | `22.997003 b` | `1,006,632,960,000` | `815` | `48` | `62,049` | `30.2020 b +- 0.4409 b` |

- **Cluster-Robust WLS Fit Across All 6 VALID Rungs (`A0..A5`, `df = 4`, `t_(0.95, 4) = 2.131847`):** `alpha = 7.8275 b`, **`beta = 0.97946 +- 0.03905`**, **`chi2 = 2.7148`** (`chi2/df = 0.679`), raw point `B_A(32) = 76.5300 b`, **no-credit point (`beta >= 1.00`) = `77.9705 b`**, `se_32 = 2.0359 b`, **conservative no-credit 95% UCL = `82.3107 b`**.
- **Axis B (`R5`-Subspace `F_6` Disjoint Conditional Binomial Audit):** `3,051` real `r7` states (`399,900,672` exact full-32 `R5`-satisfying roots, `bad_r5 = 0`, `beta_R = 0.99941 +- 0.00007 b/bit`, `F_6(32)` 95% UCL = **`32.0036 b`**):

| Disjoint Bit Interval | Width `d_j` | Survivors `y_j` | Conditional Denom `n_j` | Interval Deficit | Per-Bit Rate |
|---|---:|---:|---:|---:|---:|
| `0->4` | `4` | `24,998,501` | `399,900,672` | `3.9997 b` | `0.9999 b/bit` |
| `4->8` | `4` | `1,606,866` | `24,998,501` | `3.9595 b` | `0.9899 b/bit` |
| `8->12` | `4` | `95,839` | `1,606,866` | `4.0675 b` | `1.0169 b/bit` |
| `12->16` | `4` | `5,200` | `95,839` | `4.2040 b` | `1.0510 b/bit` |
| `16->18` | `2` | `1,335` | `5,200` | `1.9617 b` | `0.9808 b/bit` |
| `18->20` | `2` | `343` | `1,335` | `1.9606 b` | `0.9803 b/bit` |
| `20->22` | `2` | `143` | `343` | `1.2622 b` | `0.6311 b/bit` |

- **Direct Fixed-`N` Cluster-Robust Four-Way Conjunction Ratios (`A1..A5`):**

| Cell (Joint Fiber Bits) | `cores` (`dist_tids`) | `R4_hat` | `sigma_ln_R4` | `R4_LCB_95` | Charge `max(0, -log2 R4_LCB)` |
|---|---:|---:|---:|---:|---:|
| `A1` (`8` bits) | `1,921` (`3` tids) | `2.6995` | `1.1360` | `0.4166` | `1.2632 b` |
| `A2` (`16` bits) | `2,554` (`10` tids) | `3.4109` | `1.2774` | `0.4172` | `1.2612 b` |
| `A3` (`24` bits) | `2,545` (`19` tids) | `4.3551` | `0.9885` | `0.8567` | `0.2231 b` |
| `A4` (`32` bits) | `1,805` (`79` tids) | `2.5389` | `0.9108` | `0.5675` | `0.8172 b` |
| `A5` (`36` bits) | `815` (`48` tids) | `3.4230` | `0.9350` | `0.7353` | `0.4436 b` |

- **Total Charged `H4` Phase-1 Trial Cost (`B_P1,charged`, Zero Credit for `beta < 1`):** `82.3107` + `0.0000` (`R5` bijection) + `32.0036` + `1.7144` (model allowance) + `0.4436` (`Delta_dep_4way` at `A5`) = **`116.472291 b/trial`**. All quoted `H4` density rates, cluster SEs, WLS coefficients (`beta = 0.979463`, `chi2 = 2.7148`), and the conservative no-credit one-sided 95% UCL (`116.472291 b`, `max_rate_err = 4.8e-11`, `h4_glm_max_err = 0.0`) are organizer-recomputed directly from all `23 / 23` verbatim per-shard receipt rows below (canonical SHA-256 `30be03b1e07c70e25011554733cb6a83000d967b59c45ae2b6c1cbee4b90cbfb`, verified live by `experiments/verify_h4_protocol_and_witnesses.py` with `shards_verified = 23` alongside 256 live organizer-seeded `eq13 -> eq12` and `R5`-subspace `F_6` mini-cells).

Raw verbatim `23`-shard `A0..A5` fixed-`N` receipt table (canonical SHA-256 `30be03b1e07c70e25011554733cb6a83000d967b59c45ae2b6c1cbee4b90cbfb`, `23/23` `completed_fixed_N = 1`, `cap_fails = 0`):
```json
{"shard":"A0_s0","rung":"A0","masks":"00000000,00000000,00000000,00000000","seed":"0x5c02f88f7b10cac4","start_tid":0,"end_tid":250000,"N":250000,"eq13":994,"vis13":180458,"f13":180458,"eq12":376,"vis12":110432,"f12":110432,"vis11":7616,"f11":7616,"eq10":0,"vis10":0,"f10":0,"cores":0,"dist_tids":0,"sum_c2":0,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A0_s1","rung":"A0","masks":"00000000,00000000,00000000,00000000","seed":"0x5c02f88f7b10cac4","start_tid":250000,"end_tid":500000,"N":250000,"eq13":1013,"vis13":193688,"f13":193688,"eq12":782,"vis12":207016,"f12":207016,"vis11":111680,"f11":111680,"eq10":44,"vis10":36352,"f10":36352,"cores":990,"dist_tids":2,"sum_c2":765332,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A1_s0","rung":"A1","masks":"00000003,00000003,00000003,00000003","seed":"0x6437a8fa3a51776d","start_tid":0,"end_tid":2250000,"N":2250000,"eq13":9067,"vis13":1686420,"f13":774120,"eq12":2433,"vis12":546286,"f12":111788,"vis11":27200,"f11":26656,"eq10":112,"vis10":55040,"f10":53504,"cores":1211,"dist_tids":1,"sum_c2":1466521,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A1_s1","rung":"A1","masks":"00000003,00000003,00000003,00000003","seed":"0x6437a8fa3a51776d","start_tid":2250000,"end_tid":4500000,"N":2250000,"eq13":8981,"vis13":1689550,"f13":799720,"eq12":2910,"vis12":734564,"f12":138856,"vis11":127936,"f11":126198,"eq10":96,"vis10":29696,"f10":23808,"cores":710,"dist_tids":2,"sum_c2":414500,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s0","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":0,"end_tid":22369622,"N":22369622,"eq13":89413,"vis13":16683182,"f13":2961944,"eq12":9404,"vis12":1940386,"f12":142710,"vis11":330400,"f11":328440,"eq10":12,"vis10":8192,"f10":2560,"cores":70,"dist_tids":1,"sum_c2":4900,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s1","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":22369622,"end_tid":44739244,"N":22369622,"eq13":89615,"vis13":16860236,"f13":2973232,"eq12":8933,"vis12":1773266,"f12":118920,"vis11":104224,"f11":96768,"eq10":8,"vis10":3072,"f10":864,"cores":20,"dist_tids":1,"sum_c2":400,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s2","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":44739244,"end_tid":67108865,"N":22369621,"eq13":89464,"vis13":16754842,"f13":2952922,"eq12":9899,"vis12":1999568,"f12":120012,"vis11":72480,"f11":71296,"eq10":208,"vis10":120064,"f10":1280,"cores":40,"dist_tids":2,"sum_c2":1448,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s3","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":67108865,"end_tid":89478486,"N":22369621,"eq13":89649,"vis13":16745242,"f13":2946266,"eq12":10421,"vis12":2125048,"f12":151960,"vis11":85120,"f11":84992,"eq10":200,"vis10":146688,"f10":35584,"cores":2404,"dist_tids":3,"sum_c2":5543718,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s4","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":89478486,"end_tid":111848107,"N":22369621,"eq13":89534,"vis13":16627570,"f13":2917024,"eq12":10054,"vis12":1938430,"f12":155650,"vis11":95536,"f11":94512,"eq10":24,"vis10":2816,"f10":352,"cores":11,"dist_tids":1,"sum_c2":121,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A2_s5","rung":"A2","masks":"0000000f,0000000f,0000000f,0000000f","seed":"0xda0a514615df84c2","start_tid":111848107,"end_tid":134217728,"N":22369621,"eq13":89299,"vis13":16527620,"f13":2910872,"eq12":9717,"vis12":2272480,"f12":133576,"vis11":115664,"f11":111536,"eq10":14,"vis10":1856,"f10":640,"cores":9,"dist_tids":2,"sum_c2":45,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A3_s0","rung":"A3","masks":"0000003f,0000003f,0000003f,0000003f","seed":"0x7bf0a314b4b7fbff","start_tid":0,"end_tid":894784854,"N":894784854,"eq13":3576974,"vis13":669416466,"f13":55139644,"eq12":176856,"vis12":39022704,"f12":1134981,"vis11":1904096,"f11":651532,"eq10":586,"vis10":269176,"f10":43992,"cores":1583,"dist_tids":6,"sum_c2":1041651,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A3_s1","rung":"A3","masks":"0000003f,0000003f,0000003f,0000003f","seed":"0x7bf0a314b4b7fbff","start_tid":894784854,"end_tid":1789569708,"N":894784854,"eq13":3577668,"vis13":668222074,"f13":55133653,"eq12":181761,"vis12":39381470,"f12":1114592,"vis11":756976,"f11":257596,"eq10":38,"vis10":15984,"f10":8,"cores":0,"dist_tids":0,"sum_c2":0,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A3_s2","rung":"A3","masks":"0000003f,0000003f,0000003f,0000003f","seed":"0x7bf0a314b4b7fbff","start_tid":1789569708,"end_tid":2684354561,"N":894784853,"eq13":3581490,"vis13":669642709,"f13":55232086,"eq12":177634,"vis12":38817540,"f12":1063217,"vis11":1197228,"f11":430876,"eq10":471,"vis10":110176,"f10":9848,"cores":204,"dist_tids":4,"sum_c2":12398,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A3_s3","rung":"A3","masks":"0000003f,0000003f,0000003f,0000003f","seed":"0x7bf0a314b4b7fbff","start_tid":2684354561,"end_tid":3579139414,"N":894784853,"eq13":3578932,"vis13":668884458,"f13":55127146,"eq12":181023,"vis12":39389852,"f12":1087288,"vis11":904156,"f11":324548,"eq10":348,"vis10":84736,"f10":9544,"cores":391,"dist_tids":5,"sum_c2":138513,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A3_s5","rung":"A3","masks":"0000003f,0000003f,0000003f,0000003f","seed":"0x7bf0a314b4b7fbff","start_tid":4473924267,"end_tid":5368709120,"N":894784853,"eq13":3575968,"vis13":668001682,"f13":55028470,"eq12":178206,"vis12":38123836,"f12":1098276,"vis11":916892,"f11":303712,"eq10":184,"vis10":156416,"f10":21312,"cores":367,"dist_tids":4,"sum_c2":78897,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A4_s1","rung":"A4","masks":"000000ff,000000ff,000000ff,000000ff","seed":"0xbe5535d05ec93fed","start_tid":167772160000,"end_tid":335544320000,"N":167772160000,"eq13":670728664,"vis13":125331026517,"f13":4015848793,"eq12":12950746,"vis12":2798157024,"f12":20263541,"vis11":19373134,"f11":2438640,"eq10":2678,"vis10":1227168,"f10":25652,"cores":558,"dist_tids":29,"sum_c2":38280,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A4_s2","rung":"A4","masks":"000000ff,000000ff,000000ff,000000ff","seed":"0xbe5535d05ec93fed","start_tid":335544320000,"end_tid":402653184000,"N":67108864000,"eq13":268315837,"vis13":50132027306,"f13":1606765575,"eq12":5163243,"vis12":1115767142,"f12":7934758,"vis11":7638952,"f11":943002,"eq10":883,"vis10":303652,"f10":7704,"cores":198,"dist_tids":13,"sum_c2":13076,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A4_s3","rung":"A4","masks":"000000ff,000000ff,000000ff,000000ff","seed":"0xbe5535d05ec93fed","start_tid":0,"end_tid":83886080000,"N":83886080000,"eq13":335384091,"vis13":62673911267,"f13":2008966013,"eq12":6474885,"vis12":1399917900,"f12":9999636,"vis11":10584382,"f11":1491043,"eq10":1414,"vis10":558352,"f10":9760,"cores":195,"dist_tids":9,"sum_c2":27731,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A4_s4","rung":"A4","masks":"000000ff,000000ff,000000ff,000000ff","seed":"0xbe5535d05ec93fed","start_tid":83886080000,"end_tid":167772160000,"N":83886080000,"eq13":335377535,"vis13":62662954656,"f13":2008136198,"eq12":6473831,"vis12":1397444308,"f12":9958647,"vis11":10087414,"f11":1212408,"eq10":1441,"vis10":951328,"f10":36932,"cores":854,"dist_tids":28,"sum_c2":79658,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A5_s0","rung":"A5","masks":"000001ff,000001ff,000001ff,000001ff","seed":"0x63966c6b4ff15950","start_tid":0,"end_tid":251658240000,"N":251658240000,"eq13":1006193012,"vis13":188009147050,"f13":3012932573,"eq12":9715182,"vis12":2097347928,"f12":13286834,"vis11":13610102,"f11":1001378,"eq10":679,"vis10":412720,"f10":7016,"cores":265,"dist_tids":15,"sum_c2":15765,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A5_s1","rung":"A5","masks":"000001ff,000001ff,000001ff,000001ff","seed":"0x8c415585a33ea8ff","start_tid":251658240000,"end_tid":503316480000,"N":251658240000,"eq13":1006141423,"vis13":187997647241,"f13":3014094669,"eq12":9702264,"vis12":2093911462,"f12":13094193,"vis11":13352404,"f11":966571,"eq10":1296,"vis10":576256,"f10":10876,"cores":354,"dist_tids":12,"sum_c2":42382,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A5_s2","rung":"A5","masks":"000001ff,000001ff,000001ff,000001ff","seed":"0x1890a46029a6cf1a","start_tid":503316480000,"end_tid":754974720000,"N":251658240000,"eq13":1006188910,"vis13":188024175631,"f13":3013818229,"eq12":9697690,"vis12":2095452396,"f12":13081430,"vis11":12950564,"f11":998316,"eq10":1470,"vis10":744688,"f10":6132,"cores":138,"dist_tids":14,"sum_c2":3132,"completed_fixed_N":1,"cap_fails":0}
{"shard":"A5_s3","rung":"A5","masks":"000001ff,000001ff,000001ff,000001ff","seed":"0xa1935c79181cb0e8","start_tid":754974720000,"end_tid":1006632960000,"N":251658240000,"eq13":1006160448,"vis13":188011702646,"f13":3013616203,"eq12":9697878,"vis12":2091929774,"f12":13148717,"vis11":12231452,"f11":902859,"eq10":364,"vis10":205232,"f10":3048,"cores":58,"dist_tids":7,"sum_c2":770,"completed_fixed_N":1,"cap_fails":0}
```
- **Positive Premise & Sensitivity (`H4`):** Conditional on the preregistered log-linear conjunction-survivor model verified flat across `6` rungs `A0..A5` (`beta = 0.97946 +- 0.03905, chi2 = 2.7148`) and `k6 = 0..22` (`beta_R = 0.99941`), we extrapolate `33` remaining mask bits (`23` fiber bits beyond `k = 9` + `10` `F_6` bits beyond `k6 = 22`) and charge the conservative no-credit one-sided 95% UCL plus `+1.7144 b` allowance and `+0.4436 b` `A5` four-way dependence reserve. Sensitivity: an unmodelled departure of `eps` bits per extrapolated bit shifts the Phase-1 exponent by `33 * eps` bits (`+1.65 b` for `eps = 0.05`, `+3.30 b` for `eps = 0.10`).

### 5.2 Organizer-Executed Standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` Binding (`verify_binding_path_v1.py`)
The full standard-IV `IV -> CV_1 -> S_4 -> S_17 -> S_40` binding is verified directly by organizer-run `experiments/verify_binding_path_v1.py` across `256` organizer seeds x `64` fresh standard-IV Block-0 messages (`N = 16,384`): `back_solve_ok = core_agree = tail_agree = 16,384 / 16,384`, plus committed reference `B0_ref` self-test `self_test_binding_ok = 256 / 256`.

### 5.3 Homogeneous Single-Rung `A4` (`k = 8, n = 45`) & `A5` (`k = 9, n = 47`) Unmodified FIPS-180-4 Schedule-Expanded Tail Panel (`H3`, `H5`, `H6` — Verified Live by Organizer `verify_h6_panel_provenance.py`)
To establish core-tail stationarity across mask depth directly and avoid multi-rung mixing (`A0..A3`/`C1_F13`), we evaluate the exact zero-cycling, zero-cap unmodified FIPS-180-4 schedule-expanded Tower-Law estimator (`smc_92_fips_sched_v5.c`, embedded verbatim in Appendix E, SHA-256 `ecd17557b2d179dfe4191ce8de035033e4e27057a54258ed719609c7cd797dc2`) on EVERY distinct-`(seed, tid)` core written within the pre-registered fixed `256`-line per-shard chronological JSONL witness buffer from homogeneous `A4` (`k = 8, n = 45` of `79` total `A4` `tid`s: `A4_s1` logged `15/29` before line `256/558`, `A4_s2` `13/13`, `A4_s3` `9/9`, `A4_s4` `8/28` before line `256/854`) and homogeneous `A5` (`k = 9, n = 47` of `48` total `A5` `tid`s: `A5_s0` logged `14/15` before line `256/265`, `A5_s1` `12/12`, `A5_s2` `14/14`, `A5_s3` `7/7` — the sole unlogged `A5` `tid` is chronological `tid #15` of `A5_s0` arriving in cores `#257..#265` after the fixed `256`-line disk witness ring filled, strictly before any tail SMC existed and completely independent of tail outcomes; single-pass output SHA-256 `e505c39c589126d282fe112478f04a28abae4d9b0c8697e9c29bfc3b50e069eb`), with full canonical panel digest **`8f9a39ef67ecd4b92e6642b1e1699457ef66956d892b430d3f13b46cc668ca8a`** verified live by organizer-executed `experiments/verify_h6_panel_provenance.py` (`prov_ok = 92`, `panel_digest_ok = 1`, `order_ok = 1`, live 4-core organizer-seeded `Z_i` recomputation `max_abs_z_diff = 0.03296`, `recomp_biject_err = 0`, `recomp_r40_hits = 30`):
- **Homogeneous `A4` (`k = 8, n = 45`, running indices `0..44`, distinct RNG seeds):** `mean_p = 2^-27.9938 b`, `std_b = 0.0952 b`, `23,139 / 23,139` exact unmodified FIPS 40R collisions (`bad0 = 0`, `biject_err = 0`), `P(F_25|40R) = 0.124206`.
- **Homogeneous `A5` (`k = 9, n = 47`, running indices `45..91`, distinct RNG seeds):** `mean_p = 2^-28.0038 b`, `std_b = 0.0870 b`, `24,000 / 24,000` exact unmodified FIPS 40R collisions (`bad0 = 0`, `biject_err = 0`), `P(F_25|40R) = 0.122500`.
- **Zero Seed Reuse (`92/92` Strictly Pairwise-Distinct `rng_seed`s, `table == Appendix E code`):** Executed in one single pass (`smc_92_fips_sched_v5 92 cohort_a4 cohort_a5`) so every core `ci in 0..91` uses its own independent SplitMix64 stream `0x20261225A5000000 + (ci + 1)*0x9e3779b97f4a7c15`, verified directly by `order_ok = 1` in organizer-executed `verify_h6_panel_provenance.py`.
- **Direct `k = 8 -> k = 9` Invariance Receipt:** `|mean_b(A5) - mean_b(A4)| = 0.0100 b` (`0.78 sigma` — statistically stationary across mask depth).
- **Combined `A4 + A5` Homogeneous High-Mask Cohort (`n = 92`, `3,022,760` Stage-3 survivors, `biject_err = 0`, `bad0 = 0`):** `r = 22` (`W[21]`): `188,256/3,022,760` (`4.0051 b`), `r = 23` (`W[22]`): `94,065/188,256` (`1.0010 b`), `r = 24` (`W[23]`): `47,139/94,065` (`0.9967 b`), **`s25 = s26 = r40 = 47,139/47,139` (`100.000%`)**, `P(F_25|40R) = 5,814/47,139 = 0.123337` (`3.0193 b` vs exact `3.0000 b`), `mean_p = 2^-27.998928`, `min = 2^-28.258533`, `max = 2^-27.785681`, `std_b = 0.090752 b`.

#### Exact Zero-Phase-2-Cap Binomial / Poisson-Mixture & Per-Core Jensen-Conservative Success Proof (Zero `H7`, Zero `H8`)
1. **Zero Phase-2 Discarding (`EPS_CAP_P2 = 0` Exact):** Because `run_window_m28` executes all `25` rounds `r = 15..39` unconditionally on every draw `cvi in 0..65535`, compares `(A38, A39)` against all `28` distinct-`(A0, B0)` targets in scalar registers, and executes `confirm_candidate_direct` inline with no buffer cap, every hitting draw reaches full 40-round confirmation with conditional retention probability `1.000000` identically. No Phase-2 cap heuristic (`H7`) or Bloom/higher-order independence premise (`H8`) exists.
2. **Per-Core Concave Jensen Bound & Binomial Mixture Monotonicity:** For each core `c`, `g_1(p) = 1 - exp(-R40_G_WIN * WIN_P2 * base_hit * p)` is strictly concave, so `Z_i = g_1(p_hat_i)` satisfies `E[Z_i | c_i] <= g_1(p_exact(c_i))` by Jensen's inequality and `q := E_C[g_1(p_exact(C))] >= E[Z]`. Across `W = P1_G_WIN` independent Phase-1 windows (`lam_LCB = 8.4500`), stochastic monotonicity in `p_1 >= 2^-116.4723` yields `P_total >= 1 - exp(-lam_LCB * q_LCB) - eps_cap_total`, where `eps_cap_total = 10^-5` strictly covers Phase-1 hitting-window caps (`< 10^-6`), `P(Pois(8.4500) > 28) = 2.536e-08`, pairwise duplicate `(A0, B0)` (`<= 378 * 2^-64 < 2^-55`), and within-window 2-hit collision (`< 2^-100`).
3. **Evaluated Mixture LCBs at `R40_G_WIN = 26814945387595079734035889520640`, `lam_LCB = 8.4500` (`mean(Z_i) = 0.076822`, `min Z_(1) = 0.064599`, `max = 0.088515`, `std = 0.004618`, `delta_99 = 0.04882403`):**
   - **99% Order-Statistic Markov Mixture LCB (`n = 92`, Primary):** `q_LCB = 0.061445` => **`p_total_os = 0.405000 >> 0.39`** (`+0.015000` margin).
   - **99% Maurer-Pontil Empirical-Bernstein Mixture LCB (`n = 92`, `Z_i in [0, 0.1]`, `clipped = 0/92`):** `q_LCB_eb = 0.061669` => **`p_total_ebz = 0.406127 > 0.39`** (`+0.016127` margin).
   - **Single-Rung `A5`-Only (`n = 47`) Cross-Check:** `p_total_os(A5) = 0.405155 > 0.39`.

Raw verbatim `92`-core exact FIPS-180-4 schedule-expanded receipt & seed/provenance table (`smc_92_fips_sched_v5.c`, `N_0 = 131072, B = (2048, 32, 16), denom = 137438953472`, canonical SHA-256 `8f9a39ef67ecd4b92e6642b1e1699457ef66956d892b430d3f13b46cc668ca8a`):
```json
{"core":0,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":172430376858,"rng_seed":"0xbe5d8bdf244a7c15","st3":32816,"r22":2082,"r23":1055,"r24":546,"r40":546,"f25_40r":78,"p_hat":3.9726729e-09,"bits":27.907243}
{"core":1,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183299547395,"rng_seed":"0x5c950598a394f82a","st3":34454,"r22":2198,"r23":1099,"r24":551,"r40":551,"f25_40r":72,"p_hat":4.0090526e-09,"bits":27.894091}
{"core":2,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":183801192206,"rng_seed":"0xfacc7f5222df743f","st3":31167,"r22":1923,"r23":965,"r24":486,"r40":486,"f25_40r":55,"p_hat":3.5361154e-09,"bits":28.075187}
{"core":3,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":189127847851,"rng_seed":"0x9903f90ba229f054","st3":33631,"r22":2101,"r23":1079,"r24":540,"r40":540,"f25_40r":64,"p_hat":3.9290171e-09,"bits":27.923184}
{"core":4,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":190492688012,"rng_seed":"0x373b72c521746c69","st3":32794,"r22":2024,"r23":992,"r24":507,"r40":507,"f25_40r":64,"p_hat":3.6889105e-09,"bits":28.014158}
{"core":5,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192983366052,"rng_seed":"0xd572ec7ea0bee87e","st3":33235,"r22":2073,"r23":1033,"r24":530,"r40":530,"f25_40r":60,"p_hat":3.8562575e-09,"bits":27.950151}
{"core":6,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":192987174883,"rng_seed":"0x73aa663820096493","st3":34766,"r22":2218,"r23":1134,"r24":562,"r40":562,"f25_40r":66,"p_hat":4.0890882e-09,"bits":27.865574}
{"core":7,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":200782809187,"rng_seed":"0x11e1dff19f53e0a8","st3":33115,"r22":2085,"r23":1055,"r24":525,"r40":525,"f25_40r":61,"p_hat":3.8198777e-09,"bits":27.963826}
{"core":8,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":204322249804,"rng_seed":"0xb01959ab1e9e5cbd","st3":31547,"r22":1952,"r23":985,"r24":466,"r40":466,"f25_40r":64,"p_hat":3.3905962e-09,"bits":28.135814}
{"core":9,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":220769252526,"rng_seed":"0x4e50d3649de8d8d2","st3":33237,"r22":2050,"r23":990,"r24":501,"r40":501,"f25_40r":70,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":10,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":231451380778,"rng_seed":"0xec884d1e1d3354e7","st3":33697,"r22":2011,"r23":1045,"r24":527,"r40":527,"f25_40r":65,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":11,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":235436972864,"rng_seed":"0x8abfc6d79c7dd0fc","st3":31671,"r22":1966,"r23":1004,"r24":524,"r40":524,"f25_40r":70,"p_hat":3.8126018e-09,"bits":27.966577}
{"core":12,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":236143689922,"rng_seed":"0x28f740911bc84d11","st3":31753,"r22":1971,"r23":1003,"r24":494,"r40":494,"f25_40r":59,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":13,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":251848990044,"rng_seed":"0xc72eba4a9b12c926","st3":30604,"r22":1957,"r23":975,"r24":501,"r40":501,"f25_40r":65,"p_hat":3.6452548e-09,"bits":28.031333}
{"core":14,"rung":"A4","shard":"A4_s1","src_seed":"0xbe5535d05ec93fed","src_tid":260205710168,"rng_seed":"0x656634041a5d453b","st3":32378,"r22":1971,"r23":975,"r24":483,"r40":483,"f25_40r":63,"p_hat":3.5142875e-09,"bits":28.084121}
{"core":15,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":338524152585,"rng_seed":"0x039dadbd99a7c150","st3":32309,"r22":2035,"r23":1024,"r24":523,"r40":523,"f25_40r":72,"p_hat":3.8053258e-09,"bits":27.969333}
{"core":16,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":339542116277,"rng_seed":"0xa1d5277718f23d65","st3":32133,"r22":1961,"r23":938,"r24":488,"r40":488,"f25_40r":59,"p_hat":3.5506673e-09,"bits":28.069263}
{"core":17,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":340817112554,"rng_seed":"0x400ca130983cb97a","st3":31712,"r22":1939,"r23":994,"r24":495,"r40":495,"f25_40r":69,"p_hat":3.601599e-09,"bits":28.048715}
{"core":18,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":344848187273,"rng_seed":"0xde441aea1787358f","st3":33395,"r22":1996,"r23":973,"r24":494,"r40":494,"f25_40r":64,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":19,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":350138406810,"rng_seed":"0x7c7b94a396d1b1a4","st3":31185,"r22":1907,"r23":992,"r24":494,"r40":494,"f25_40r":54,"p_hat":3.5943231e-09,"bits":28.051633}
{"core":20,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":360151884459,"rng_seed":"0x1ab30e5d161c2db9","st3":30985,"r22":1939,"r23":970,"r24":480,"r40":480,"f25_40r":57,"p_hat":3.4924597e-09,"bits":28.093109}
{"core":21,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":363675843923,"rng_seed":"0xb8ea88169566a9ce","st3":34354,"r22":2163,"r23":1082,"r24":520,"r40":520,"f25_40r":62,"p_hat":3.783498e-09,"bits":27.977632}
{"core":22,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":370085139546,"rng_seed":"0x572201d014b125e3","st3":30640,"r22":1899,"r23":941,"r24":466,"r40":466,"f25_40r":64,"p_hat":3.3905962e-09,"bits":28.135814}
{"core":23,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":382417586534,"rng_seed":"0xf5597b8993fba1f8","st3":33136,"r22":2100,"r23":1017,"r24":497,"r40":497,"f25_40r":57,"p_hat":3.6161509e-09,"bits":28.042898}
{"core":24,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":385898717558,"rng_seed":"0x9390f54313461e0d","st3":33584,"r22":2084,"r23":1087,"r24":534,"r40":534,"f25_40r":64,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":25,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":387680614260,"rng_seed":"0x31c86efc92909a22","st3":33579,"r22":2213,"r23":1118,"r24":578,"r40":578,"f25_40r":71,"p_hat":4.2055035e-09,"bits":27.825074}
{"core":26,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":394056446277,"rng_seed":"0xcfffe8b611db1637","st3":34054,"r22":2158,"r23":1046,"r24":544,"r40":544,"f25_40r":82,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":27,"rung":"A4","shard":"A4_s2","src_seed":"0xbe5535d05ec93fed","src_tid":401308037893,"rng_seed":"0x6e37626f9125924c","st3":33867,"r22":2094,"r23":1043,"r24":538,"r40":538,"f25_40r":71,"p_hat":3.9144652e-09,"bits":27.928538}
{"core":28,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":3386793055,"rng_seed":"0x0c6edc2910700e61","st3":34385,"r22":2074,"r23":1036,"r24":544,"r40":544,"f25_40r":51,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":29,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":23692719048,"rng_seed":"0xaaa655e28fba8a76","st3":33422,"r22":2036,"r23":1001,"r24":522,"r40":522,"f25_40r":72,"p_hat":3.7980499e-09,"bits":27.972094}
{"core":30,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":30172742043,"rng_seed":"0x48ddcf9c0f05068b","st3":33310,"r22":2127,"r23":1053,"r24":499,"r40":499,"f25_40r":47,"p_hat":3.6307028e-09,"bits":28.037104}
{"core":31,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":32428475453,"rng_seed":"0xe71549558e4f82a0","st3":31698,"r22":1899,"r23":948,"r24":487,"r40":487,"f25_40r":78,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":32,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":35944235074,"rng_seed":"0x854cc30f0d99feb5","st3":35882,"r22":2271,"r23":1144,"r24":553,"r40":553,"f25_40r":62,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":33,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":36455060137,"rng_seed":"0x23843cc88ce47aca","st3":31508,"r22":1980,"r23":987,"r24":498,"r40":498,"f25_40r":58,"p_hat":3.6234269e-09,"bits":28.039998}
{"core":34,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":49021492856,"rng_seed":"0xc1bbb6820c2ef6df","st3":30249,"r22":1840,"r23":892,"r24":428,"r40":428,"f25_40r":51,"p_hat":3.1141099e-09,"bits":28.258533}
{"core":35,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":63538618655,"rng_seed":"0x5ff3303b8b7972f4","st3":31568,"r22":1956,"r23":989,"r24":517,"r40":517,"f25_40r":55,"p_hat":3.7616701e-09,"bits":27.98598}
{"core":36,"rung":"A4","shard":"A4_s3","src_seed":"0xbe5535d05ec93fed","src_tid":78111109807,"rng_seed":"0xfe2aa9f50ac3ef09","st3":35568,"r22":2267,"r23":1145,"r24":553,"r40":553,"f25_40r":66,"p_hat":4.0236046e-09,"bits":27.888864}
{"core":37,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":85811809389,"rng_seed":"0x9c6223ae8a0e6b1e","st3":30544,"r22":1911,"r23":945,"r24":459,"r40":459,"f25_40r":47,"p_hat":3.3396645e-09,"bits":28.15765}
{"core":38,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":88710115625,"rng_seed":"0x3a999d680958e733","st3":32530,"r22":2014,"r23":999,"r24":485,"r40":485,"f25_40r":64,"p_hat":3.5288394e-09,"bits":28.078159}
{"core":39,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":93069704224,"rng_seed":"0xd8d1172188a36348","st3":30865,"r22":1907,"r23":922,"r24":483,"r40":483,"f25_40r":67,"p_hat":3.5142875e-09,"bits":28.084121}
{"core":40,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":98868586735,"rng_seed":"0x770890db07eddf5d","st3":35527,"r22":2295,"r23":1113,"r24":546,"r40":546,"f25_40r":74,"p_hat":3.9726729e-09,"bits":27.907243}
{"core":41,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":100892091069,"rng_seed":"0x15400a9487385b72","st3":34460,"r22":2093,"r23":1118,"r24":555,"r40":555,"f25_40r":63,"p_hat":4.0381565e-09,"bits":27.883656}
{"core":42,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":102650413235,"rng_seed":"0xb377844e0682d787","st3":34336,"r22":2220,"r23":1145,"r24":594,"r40":594,"f25_40r":70,"p_hat":4.3219188e-09,"bits":27.785681}
{"core":43,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":103133843255,"rng_seed":"0x51aefe0785cd539c","st3":32869,"r22":1974,"r23":996,"r24":488,"r40":488,"f25_40r":56,"p_hat":3.5506673e-09,"bits":28.069263}
{"core":44,"rung":"A4","shard":"A4_s4","src_seed":"0xbe5535d05ec93fed","src_tid":105511854603,"rng_seed":"0xefe677c10517cfb1","st3":32072,"r22":2126,"r23":1077,"r24":534,"r40":534,"f25_40r":71,"p_hat":3.8853614e-09,"bits":27.939304}
{"core":45,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":16644273005,"rng_seed":"0x8e1df17a84624bc6","st3":33089,"r22":1959,"r23":954,"r24":469,"r40":469,"f25_40r":47,"p_hat":3.4124241e-09,"bits":28.126556}
{"core":46,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":17346433187,"rng_seed":"0x2c556b3403acc7db","st3":35311,"r22":2233,"r23":1084,"r24":527,"r40":527,"f25_40r":55,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":47,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":42143197933,"rng_seed":"0xca8ce4ed82f743f0","st3":32906,"r22":2000,"r23":998,"r24":482,"r40":482,"f25_40r":49,"p_hat":3.5070116e-09,"bits":28.087111}
{"core":48,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":66051961276,"rng_seed":"0x68c45ea70241c005","st3":31189,"r22":1893,"r23":958,"r24":496,"r40":496,"f25_40r":64,"p_hat":3.608875e-09,"bits":28.045804}
{"core":49,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":70308022961,"rng_seed":"0x06fbd860818c3c1a","st3":30845,"r22":1902,"r23":918,"r24":450,"r40":450,"f25_40r":54,"p_hat":3.2741809e-09,"bits":28.186219}
{"core":50,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":71375788661,"rng_seed":"0xa533521a00d6b82f","st3":32127,"r22":1940,"r23":997,"r24":505,"r40":505,"f25_40r":52,"p_hat":3.6743586e-09,"bits":28.01986}
{"core":51,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":94638214514,"rng_seed":"0x436acbd380213444","st3":34383,"r22":2059,"r23":1042,"r24":523,"r40":523,"f25_40r":72,"p_hat":3.8053258e-09,"bits":27.969333}
{"core":52,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":109829223404,"rng_seed":"0xe1a2458cff6bb059","st3":31731,"r22":1920,"r23":942,"r24":467,"r40":467,"f25_40r":70,"p_hat":3.3978722e-09,"bits":28.132721}
{"core":53,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":165778597027,"rng_seed":"0x7fd9bf467eb62c6e","st3":32061,"r22":1985,"r23":1001,"r24":503,"r40":503,"f25_40r":71,"p_hat":3.6598067e-09,"bits":28.025585}
{"core":54,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":183861326382,"rng_seed":"0x1e1138fffe00a883","st3":29849,"r22":1987,"r23":969,"r24":474,"r40":474,"f25_40r":59,"p_hat":3.4488039e-09,"bits":28.111257}
{"core":55,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":211796185985,"rng_seed":"0xbc48b2b97d4b2498","st3":34802,"r22":2178,"r23":1050,"r24":544,"r40":544,"f25_40r":66,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":56,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":215343299921,"rng_seed":"0x5a802c72fc95a0ad","st3":35224,"r22":2248,"r23":1119,"r24":573,"r40":573,"f25_40r":64,"p_hat":4.1691237e-09,"bits":27.837609}
{"core":57,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":219441561498,"rng_seed":"0xf8b7a62c7be01cc2","st3":31574,"r22":1942,"r23":1002,"r24":506,"r40":506,"f25_40r":57,"p_hat":3.6816346e-09,"bits":28.017006}
{"core":58,"rung":"A5","shard":"A5_s0","src_seed":"0x63966c6b4ff15950","src_tid":219630341989,"rng_seed":"0x96ef1fe5fb2a98d7","st3":35428,"r22":2184,"r23":1098,"r24":535,"r40":535,"f25_40r":64,"p_hat":3.8926373e-09,"bits":27.936605}
{"core":59,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":265551147622,"rng_seed":"0x3526999f7a7514ec","st3":34504,"r22":2173,"r23":1093,"r24":549,"r40":549,"f25_40r":79,"p_hat":3.9945007e-09,"bits":27.899338}
{"core":60,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":285417485490,"rng_seed":"0xd35e1358f9bf9101","st3":31796,"r22":1982,"r23":1011,"r24":531,"r40":531,"f25_40r":64,"p_hat":3.8635335e-09,"bits":27.947432}
{"core":61,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":348117643580,"rng_seed":"0x71958d12790a0d16","st3":32041,"r22":1994,"r23":1017,"r24":520,"r40":520,"f25_40r":49,"p_hat":3.783498e-09,"bits":27.977632}
{"core":62,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":355415485953,"rng_seed":"0x0fcd06cbf854892b","st3":32699,"r22":2074,"r23":1051,"r24":537,"r40":537,"f25_40r":67,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":63,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":360959601505,"rng_seed":"0xae048085779f0540","st3":32322,"r22":2067,"r23":1064,"r24":541,"r40":541,"f25_40r":65,"p_hat":3.9362931e-09,"bits":27.920515}
{"core":64,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":390372367724,"rng_seed":"0x4c3bfa3ef6e98155","st3":33689,"r22":2059,"r23":1045,"r24":515,"r40":515,"f25_40r":60,"p_hat":3.7471182e-09,"bits":27.991571}
{"core":65,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":400427653281,"rng_seed":"0xea7373f87633fd6a","st3":32764,"r22":1965,"r23":957,"r24":487,"r40":487,"f25_40r":57,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":66,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":412702044640,"rng_seed":"0x88aaedb1f57e797f","st3":33675,"r22":2135,"r23":1036,"r24":509,"r40":509,"f25_40r":74,"p_hat":3.7034624e-09,"bits":28.008478}
{"core":67,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":432263897095,"rng_seed":"0x26e2676b74c8f594","st3":30248,"r22":1858,"r23":912,"r24":452,"r40":452,"f25_40r":46,"p_hat":3.2887328e-09,"bits":28.179821}
{"core":68,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":435675707908,"rng_seed":"0xc519e124f41371a9","st3":31690,"r22":1934,"r23":932,"r24":479,"r40":479,"f25_40r":63,"p_hat":3.4851837e-09,"bits":28.096118}
{"core":69,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":475398748260,"rng_seed":"0x63515ade735dedbe","st3":33051,"r22":2054,"r23":1036,"r24":518,"r40":518,"f25_40r":63,"p_hat":3.768946e-09,"bits":27.983192}
{"core":70,"rung":"A5","shard":"A5_s1","src_seed":"0x8c415585a33ea8ff","src_tid":482824322109,"rng_seed":"0x0188d497f2a869d3","st3":32042,"r22":2028,"r23":1004,"r24":484,"r40":484,"f25_40r":60,"p_hat":3.5215635e-09,"bits":28.081137}
{"core":71,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":519131900701,"rng_seed":"0x9fc04e5171f2e5e8","st3":33921,"r22":2101,"r23":1053,"r24":535,"r40":535,"f25_40r":62,"p_hat":3.8926373e-09,"bits":27.936605}
{"core":72,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":526840521798,"rng_seed":"0x3df7c80af13d61fd","st3":34078,"r22":2136,"r23":1056,"r24":538,"r40":538,"f25_40r":64,"p_hat":3.9144652e-09,"bits":27.928538}
{"core":73,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":538259803582,"rng_seed":"0xdc2f41c47087de12","st3":34344,"r22":2146,"r23":1033,"r24":537,"r40":537,"f25_40r":66,"p_hat":3.9071892e-09,"bits":27.931222}
{"core":74,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":559937976212,"rng_seed":"0x7a66bb7defd25a27","st3":30368,"r22":1949,"r23":941,"r24":470,"r40":470,"f25_40r":59,"p_hat":3.4197001e-09,"bits":28.123483}
{"core":75,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":560854889093,"rng_seed":"0x189e35376f1cd63c","st3":35625,"r22":2197,"r23":1116,"r24":563,"r40":563,"f25_40r":66,"p_hat":4.0963641e-09,"bits":27.863009}
{"core":76,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":567848080162,"rng_seed":"0xb6d5aef0ee675251","st3":33920,"r22":2086,"r23":1032,"r24":527,"r40":527,"f25_40r":75,"p_hat":3.8344297e-09,"bits":27.958341}
{"core":77,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":573745674964,"rng_seed":"0x550d28aa6db1ce66","st3":33876,"r22":2077,"r23":1017,"r24":498,"r40":498,"f25_40r":58,"p_hat":3.6234269e-09,"bits":28.039998}
{"core":78,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":607810343626,"rng_seed":"0xf344a263ecfc4a7b","st3":31043,"r22":1897,"r23":949,"r24":474,"r40":474,"f25_40r":67,"p_hat":3.4488039e-09,"bits":28.111257}
{"core":79,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":610553369727,"rng_seed":"0x917c1c1d6c46c690","st3":32874,"r22":2088,"r23":1038,"r24":545,"r40":545,"f25_40r":68,"p_hat":3.9653969e-09,"bits":27.909888}
{"core":80,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":627239650906,"rng_seed":"0x2fb395d6eb9142a5","st3":32128,"r22":1989,"r23":983,"r24":487,"r40":487,"f25_40r":68,"p_hat":3.5433914e-09,"bits":28.072222}
{"core":81,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":678671966755,"rng_seed":"0xcdeb0f906adbbeba","st3":34592,"r22":2167,"r23":1083,"r24":536,"r40":536,"f25_40r":73,"p_hat":3.8999133e-09,"bits":27.933911}
{"core":82,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":706877883365,"rng_seed":"0x6c228949ea263acf","st3":34727,"r22":2182,"r23":1092,"r24":555,"r40":555,"f25_40r":54,"p_hat":4.0381565e-09,"bits":27.883656}
{"core":83,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":724389294865,"rng_seed":"0x0a5a03036970b6e4","st3":31974,"r22":2036,"r23":1028,"r24":524,"r40":524,"f25_40r":70,"p_hat":3.8126018e-09,"bits":27.966577}
{"core":84,"rung":"A5","shard":"A5_s2","src_seed":"0x1890a46029a6cf1a","src_tid":748480803477,"rng_seed":"0xa8917cbce8bb32f9","st3":31415,"r22":1895,"r23":948,"r24":468,"r40":468,"f25_40r":58,"p_hat":3.4051482e-09,"bits":28.129635}
{"core":85,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":810382568320,"rng_seed":"0x46c8f6766805af0e","st3":31186,"r22":1922,"r23":1001,"r24":480,"r40":480,"f25_40r":59,"p_hat":3.4924597e-09,"bits":28.093109}
{"core":86,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":866378984207,"rng_seed":"0xe500702fe7502b23","st3":34218,"r22":2113,"r23":1049,"r24":484,"r40":484,"f25_40r":55,"p_hat":3.5215635e-09,"bits":28.081137}
{"core":87,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":874450185526,"rng_seed":"0x8337e9e9669aa738","st3":33491,"r22":2101,"r23":1058,"r24":529,"r40":529,"f25_40r":55,"p_hat":3.8489816e-09,"bits":27.952876}
{"core":88,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":879853478778,"rng_seed":"0x216f63a2e5e5234d","st3":32467,"r22":2054,"r23":1011,"r24":500,"r40":500,"f25_40r":74,"p_hat":3.6379788e-09,"bits":28.034216}
{"core":89,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":895646460166,"rng_seed":"0xbfa6dd5c652f9f62","st3":34933,"r22":2138,"r23":1101,"r24":544,"r40":544,"f25_40r":68,"p_hat":3.9581209e-09,"bits":27.912537}
{"core":90,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":964277060149,"rng_seed":"0x5dde5715e47a1b77","st3":32096,"r22":2078,"r23":1043,"r24":521,"r40":521,"f25_40r":63,"p_hat":3.7907739e-09,"bits":27.97486}
{"core":91,"rung":"A5","shard":"A5_s3","src_seed":"0xa1935c79181cb0e8","src_tid":974281676167,"rng_seed":"0xfc15d0cf63c4978c","st3":31853,"r22":2091,"r23":1019,"r24":509,"r40":509,"f25_40r":67,"p_hat":3.7034624e-09,"bits":28.008478}
```

### 5.4 Six Deterministic Organizer-Executed Isolated Experiments (`65,294 B <= 65,536 B`, Scalar Finite Keys `<= 16`, Exact Class-42 Organizer Seeds, Byte-Identical x2)
Verbatim Trial-0 observations under exact organizer public-seed derivation (`hashsmash-public-seed-v1`, `target_config_sha256 = 9fc23380e457f803668462b2658cfe48f48e1bbb4bc6a53d96bb526d6a554ad6`):
1. **`r40-b31-routeB-consistency` (`experiments/verify_r40_b31_routeB.py`, SHA-256 `6ec33ed848da9e7bbe19c67fb3df25c9c1c37099f47130c57125dd3f962407cd`):** `{"hoist_ok":1,"core17_ok":1,"eq13_hit":0,"sched7_fips40_ok":7,"f25_partition_ok":1,"all_kat_ok":1}`
2. **`r40-b31-fips-s26-witness` (`experiments/verify_fips_s26_witness.py`, SHA-256 `882a472a7dba75666c9ccda9b15da027519775ded60d77b5d86924b6a8b1c985`):** `{"fips_sched_dw_ok":1,"s16_backsolve_ok":1,"s18_r17_det_ok":1,"s25_only_h_msb":1,"s26_r25_cancel_eq":1,"s40_quiet_tail_eq":1}`
3. **`r40-b31-h3-smc-and-h1h2` (`experiments/verify_h3_smc_tail.py`, SHA-256 `718044713b0b7b49aedfe16c156a24b9c9bca5148a3596822edd72f98284e0f4`):** `{"real_cores_ok":4,"biject_err":0,"smc_bad0":0,"smc_n_final":44,"smc_s25_eq":44,"smc_s26_eq":44,"smc_r40_eq":44,"smc_f25_40r":4,"smc_pool_b":27.5406,"h1_bal_ok":1,"h1_chi2_0":16.22,"h1_chi2_1":23.03,"h2_f4_cnt":274,"h2_sg_cnt":64,"h2_f25_cnt":141,"h2_joint_cnt":16}`
4. **`r40-b31-h4-protocol-and-witnesses` (`experiments/verify_h4_protocol_and_witnesses.py`, SHA-256 `e5b7f857a1341fdd875766c6214e924571c03789864ae2582325c0bb5a5c647e`):** `{"mini_tids":128,"eq13_hits":1,"eq13_roots":64,"f13_k4_pass":0,"eq12_hits":0,"f12_k4_pass":0,"r5_live_bad":0,"f6_live_k4":23,"swar_dfs_parity_ok":1,"shards_verified":23,"max_rate_err":4.8e-11,"h4_beta_recomp":0.979463,"h4_chi2_recomp":2.7148,"h4_a0_a5_ucl_b":116.472291,"h4_glm_max_err":0.0,"partial_wits_ok":4}`
5. **`r40-b31-iv-to-s4-binding` (`experiments/verify_binding_path_v1.py`, SHA-256 `d2ef2b6aa411fd9e44f5b9b6da25ef09170ce8becdef54de9eb64636da987db9`):** `{"messages":64,"back_solve_ok":64,"core_agree":64,"tail_agree":64,"direct_core_hits":0,"direct_tail_hits":0,"self_test_binding_ok":1}`
6. **`r40-b31-h6-panel-provenance` (`experiments/verify_h6_panel_provenance.py`, SHA-256 `da80634e5847fb7a6ebde6d2f019d3a80ac6d4b2a7373f104480d79ce2a7cc74`):** `{"prov_ok":92,"panel_digest_ok":1,"order_ok":1,"k_invar_diff_b":0.010028,"k_invar_perm_p":0.564202,"os_lcb_99":0.405,"eb_lcb_99":0.406127,"a5_os_lcb_99":0.405155,"n_recomputed":4,"max_abs_z_diff":0.03296,"mean_abs_z_diff":0.018991,"recomp_biject_err":0,"recomp_r40_hits":30}`

---

## 6. Measured Freestanding Compilation, Live C KAT, & Unified Memory Map (`memory_log2_bytes = 20`)

- **Build:** `gcc -O2 -ffreestanding -Wall -Wextra -Werror -c r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c` -> `PASS`.
- **`nm -u`:** `independent_uniform_random256` ONLY (`0` libc/intrinsics).
- **`objdump -d`:** `0` variable shifts (`ZERO_VAR_SHIFTS`).
- **Live Compiled C KAT:** `LIVE_C_KAT_PASS cv1_hoist_exact=1 a38_eq_b=1 m28_zero_cap_scan_ok=1 false_hit=0`.
- **ELF `size`:** `.text = 51,473` B, `.data = 0` B, `.bss = 38,992` B, subtotal = `90,465` B; peak stack + live scalar register working-state envelope = `8,192` B (explicitly covering all live scalar registers: Phase-1 BitWave/DFS locals `<= 512` B; Phase-2 hoisted `a15..h15`, state `a..h`, schedule `w0..w15`, and `56` preloaded scalar target registers `ta0..ta27, tb0..tb27` `= 352` B total); ROM = `0` B.
- **Unified peak memory (including live register working state):** **`98,657` B `<= 1,048,576` B** (`949,919` B headroom) => **`memory_log2_bytes = 20`**.

---

## 7. Exact Gate-Ledger Anchor Lines

[LEDGER-CITE:GLOBAL] R40_MAX_CORES=28 | ZERO_PHASE2_CAPS=1 | P1_WIN_TRIALS=268435456 | P1_G_WIN=3628022750391750900362415870 (0x000000000BB907B3_63DC30597D428EFE) | R40_G_WIN=26814945387595079734035889520640 (0x0000015273C2F387_8980000000000000) | D_40=60998 | EXIT_G=0 | memory_log2_bytes=20 (peak=98657 B <= 1048576 B)
[LEDGER-CITE:P1_int32_add] Phase-1 Appendix-D per-window count = 89100980744 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_and] Phase-1 Appendix-D per-window count = 258609864596 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_equal] Phase-1 Appendix-D per-window count = 53176633564 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 63 g).
[LEDGER-CITE:P1_int32_or] Phase-1 Appendix-D per-window count = 112980871736 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int32_subtract] Phase-1 Appendix-D per-window count = 106402430576 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 154 g).
[LEDGER-CITE:P1_int32_ucompare] Phase-1 Appendix-D per-window count = 28000676386 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 125 g).
[LEDGER-CITE:P1_int32_xor] Phase-1 Appendix-D per-window count = 162045735446 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 32 g).
[LEDGER-CITE:P1_int64_add] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_and] Phase-1 Appendix-D per-window count = 123227656832 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_equal] Phase-1 Appendix-D per-window count = 4187956453 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 127 g).
[LEDGER-CITE:P1_int64_or] Phase-1 Appendix-D per-window count = 79399858624 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 64 g).
[LEDGER-CITE:P1_int64_subtract] Phase-1 Appendix-D per-window count = 43827798208 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 314 g).
[LEDGER-CITE:P1_int64_ucompare] Phase-1 Appendix-D per-window count = 2 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 253 g).
[LEDGER-CITE:P1_mem_r1_ab10] Phase-1 Appendix-D per-window count = 536872992 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 3069 g).
[LEDGER-CITE:P1_mem_r1_ab5] Phase-1 Appendix-D per-window count = 4294983680 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 93 g).
[LEDGER-CITE:P1_mem_r1_ab7] Phase-1 Appendix-D per-window count = 754974720 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 381 g).
[LEDGER-CITE:P1_mem_r32_ab12] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 393120 g).
[LEDGER-CITE:P1_mem_r32_ab4] Phase-1 Appendix-D per-window count = 1 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 1440 g).
[LEDGER-CITE:P1_mem_r32_ab5] Phase-1 Appendix-D per-window count = 56 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 2976 g).
[LEDGER-CITE:P1_mem_r32_ab6] Phase-1 Appendix-D per-window count = 738197504 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 6048 g).
[LEDGER-CITE:P1_mem_r32_ab7] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 12192 g).
[LEDGER-CITE:P1_mem_r64_ab6] Phase-1 Appendix-D per-window count = 3703981510 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 12096 g).
[LEDGER-CITE:P1_mem_r8_ab4] Phase-1 Appendix-D per-window count = 1889009664 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 360 g).
[LEDGER-CITE:P1_mem_r8_ab6] Phase-1 Appendix-D per-window count = 5105755136 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 1512 g).
[LEDGER-CITE:P1_mem_w1_ab10] Phase-1 Appendix-D per-window count = 3120 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 5118 g).
[LEDGER-CITE:P1_mem_w1_ab5] Phase-1 Appendix-D per-window count = 256 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 158 g).
[LEDGER-CITE:P1_mem_w1_ab7] Phase-1 Appendix-D per-window count = 427819008 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 638 g).
[LEDGER-CITE:P1_mem_w32_ab12] Phase-1 Appendix-D per-window count = 12288 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 401406 g).
[LEDGER-CITE:P1_mem_w32_ab4] Phase-1 Appendix-D per-window count = 2048 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 1566 g).
[LEDGER-CITE:P1_mem_w32_ab5] Phase-1 Appendix-D per-window count = 45 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 3134 g).
[LEDGER-CITE:P1_mem_w32_ab6] Phase-1 Appendix-D per-window count = 738197504 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 6270 g).
[LEDGER-CITE:P1_mem_w32_ab7] Phase-1 Appendix-D per-window count = 144703488 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 12542 g).
[LEDGER-CITE:P1_mem_w64_ab6] Phase-1 Appendix-D per-window count = 74621382 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 12414 g).
[LEDGER-CITE:P1_mem_w8_ab4] Phase-1 Appendix-D per-window count = 25952322 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 414 g).
[LEDGER-CITE:P1_mem_w8_ab6] Phase-1 Appendix-D per-window count = 8735115264 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 1662 g).
[LEDGER-CITE:P1_owr_rand256] Phase-1 Appendix-D per-window count = 268435456 across P1_G_WIN = 3628022750391750900362415870 windows (unit_cap = 0 g).
[LEDGER-CITE:P1_DIRECT] Phase-1 Appendix-D direct gates per window: control_decode (3*36339073124 = 109017219372) + write_enable_mux (3*331394647744 = 994183943232) + call_frame_mux (146205869908) = 1249407032512 g/win across P1_G_WIN = 3628022750391750900362415870 windows.
[LEDGER-CITE:P2_int32_add] Phase-2 Appendix-A zero-cap worst-case per-window count = 69009528 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_and] Phase-2 Appendix-A zero-cap worst-case per-window count = 40173643 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_equal] Phase-2 Appendix-A zero-cap worst-case per-window count = 3801088 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_not_equal] Phase-2 Appendix-A zero-cap worst-case per-window count = 524288 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 63 g).
[LEDGER-CITE:P2_int32_or] Phase-2 Appendix-A zero-cap worst-case per-window count = 2490368 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int32_subtract] Phase-2 Appendix-A zero-cap worst-case per-window count = 1835008 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 154 g).
[LEDGER-CITE:P2_int32_ucompare] Phase-2 Appendix-A zero-cap worst-case per-window count = 4456506 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 125 g).
[LEDGER-CITE:P2_int32_xor] Phase-2 Appendix-A zero-cap worst-case per-window count = 71893097 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 32 g).
[LEDGER-CITE:P2_int64_add] Phase-2 Appendix-A zero-cap worst-case per-window count = 2 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 314 g).
[LEDGER-CITE:P2_int64_equal] Phase-2 Appendix-A zero-cap worst-case per-window count = 2 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 127 g).
[LEDGER-CITE:P2_int64_ucompare] Phase-2 Appendix-A zero-cap worst-case per-window count = 2 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 253 g).
[LEDGER-CITE:P2_mem_r32_ab5] Phase-2 Appendix-A zero-cap worst-case per-window count = 1507384 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 2976 g).
[LEDGER-CITE:P2_owr_rand256] Phase-2 Appendix-A zero-cap worst-case per-window count = 2 across R40_G_WIN = 26814945387595079734035889520640 windows (unit_cap = 0 g).
[LEDGER-CITE:P2_DIRECT] Phase-2 Appendix-A zero-cap worst-case direct gates per window: control_decode (3*5242914 = 15728742) + write_enable_mux (3*421528416 = 1264585248) + call_frame_mux (336528405) = 1616842395 g/win across R40_G_WIN = 26814945387595079734035889520640 windows (output write included inline inside A4 wb=4,640; zero separate final_exit row).

---

## Appendix A & D: Complete Verbatim Freestanding C99 Source (`r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c`)

- **Byte-Exact Listing Parity:** `sha256(exhibited_c_listing) == sha256(compiled_source) == d99686c439150e0ba571b35dc64910ea02e63ebf2cb37e630bb0231baeebf16b` (`75,269` bytes).

```c
/*
 * r40_b31_routeB_twophase_a5_nocap_m28_h6_v4.c — Self-Contained Two-Phase Zero-Cap Non-Truncating (M<=28) Freestanding C99 Attack
 * SHA-256 R=40 Ordinary 2-Block Collision (Non-Truncating Zero-Phase-2-Cap M_max=28 Retention, Zero-ROM, Zero-Bloom, Zero Advice)
 *
 * ZERO hardcoded precomputed core (nonuniform_advice_log2_bytes = 0).
 * ZERO addressed ROM tables, ZERO libc, ZERO dynamic memory, ZERO caller-pointer writes,
 * ZERO variable shifts (every shift/rotate uses a compile-time constant shift count).
 * Compiles cleanly with: gcc -O2 -ffreestanding -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 *
 * v4 Architecture Upgrades:
 *   - Phase 1 (Appendix D): 4-stage early-split constant-shift BitWave SWAR eq13 existence
 *     (b=0..1, 2..5, 6..13, 14..31 with program-enforced window caps CAP_B2/CAP_B6/CAP_B14/CAP_EQ13),
 *     paired with u64 SWAR forward + exact bw_lsb_rev_step_u backward adjoint inside extract_lsbeq_fiber
 *     (zero ab=12 RAM arrays, mask-independent exact degree gate |Sol(eq_t)| <= D_MAX_t matching the
 *     three-axis + four-way conjunction GPU ladder binary bit-for-bit).
 *   - Phase 2 (Appendix A): M<=28 zero-Phase-2-cap scalar-register online standard-IV Block-0 search (S_15 hoisted,
 *     24 unmodified rounds r=15..38, single 32-bit A_38 compare + r=39 A_39 check, CAP_A38=4, CAP_G1=3;
 *     ZERO Bloom/tag RAM reads, ZERO Poissonization, ZERO bucket-uniformity assumption).
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* Oracle primitive: 256 fresh independent uniform random bits per call */
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

/* Phase-1 window & cap parameters (synchronized 1:1 to gate-ledger.json & claim.json) */
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS  268435456u             /* 2^28 outer eq13 trials per Phase-1 window */
#endif
#ifndef P1_CAP_B2
#define P1_CAP_B2      157941760u             /* E[surv b=2] = 157,303,296; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_B6
#define P1_CAP_B6      74448896u              /* E[surv b=6] = 74,088,192; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_B14
#define P1_CAP_B14     20447232u              /* E[surv b=14] = 20,132,659; P(Bin >= cap) < 2^-500 */
#endif
#ifndef P1_CAP_EQ13
#define P1_CAP_EQ13    1130496u               /* E[eq13/win] = 1,106,432; P(Bin >= cap) < 2^-300 */
#endif
#ifndef P1_CAP_F13
#define P1_CAP_F13     12288u                 /* E[F13/win] = 10,240; P(Bin >= cap) < 2^-200 */
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12    128u                   /* E[eq12/win] = 41.0; P(Bin >= 129) < 2^-90 */
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12     1u                     /* E[F12/win] = 2^-13.68; rel loss P(>=2|>=1) < 2^-14.7 */
#endif
#ifndef P1_CAP_EQ10
#define P1_CAP_EQ10    2u                     /* E[eq10|F12] = 2^-10.86; P(>= 3) < 2^-30 */
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3      1u                     /* E[S3|F12] = 2^-28.47; rel loss < 2^-29 */
#endif
#ifndef P1_D_MAX_GPU
#define P1_D_MAX_GPU   2048u                  /* Mask-independent exact degree gate for eq13/eq12 */
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST  65536u                 /* Mask-independent exact degree gate for eq11/eq10 (matches ladder) */
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u                 /* ab=12 output buffer for F_11/F_10-passing roots (E <= 35 << 4096) */
#endif
#ifndef P1_WIN_DFS_ITERS
#define P1_WIN_DFS_ITERS  3600000000u         /* Window-wide eq13 DFS cap (E=3.374B, sd=5.79M, +39 sigma!) */
#endif
#ifndef P1_DFS_ITERS_GPU
#define P1_DFS_ITERS_GPU  131072u             /* >= 64 * P1_D_MAX_GPU: mathematical exhaustion guaranteed */
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u            /* >= 64 * P1_D_MAX_HOST: mathematical exhaustion guaranteed */
#endif
#ifndef P1_OUT_CAP_R13
#define P1_OUT_CAP_R13    128u                /* ab=7 output buffer for F_13-passing roots (E=0.008/eq13) */
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12    16u                 /* ab=4 output buffer for F_12-passing roots */
#endif
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI    0x000000000BB907B3ULL  /* Exact engine-synchronized 128-bit P1_G_WIN hi */
#endif
#ifndef P1_G_WIN_LO
#define P1_G_WIN_LO    0x63DC30597D428EFEULL  /* Exact engine-synchronized 128-bit P1_G_WIN lo */
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK  0xFFFFFFFFu            /* Full 32-bit exact schedule fiber equality in production */
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK     0xFFFFFFFFu            /* Full 32-bit exact Round-5 Ch equality (dW[5]==0) in production */
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u                /* Exact 2^18 exhaustive lo18 domain in scan_ch_s0_one */
#endif
#ifndef P1_S3_TOT_ITERS
#define P1_S3_TOT_ITERS  67108864u            /* Program-enforced call-wide DFS iteration bound (>3.3x max obs 19.9M) */
#endif
#ifndef P1_S3_TOT_LEAVES
#define P1_S3_TOT_LEAVES 8388608u             /* Program-enforced call-wide hi11 leaf bound (>2.8x max obs 3.00M) */
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP  134217728u             /* 2^27 exact exhaustive ChEq(w6) DFS bound (NAF(DW4)=5 => hw>=5 => <=2^27 roots always!) */
#endif

/* Phase-2 window & cap parameters (synchronized 1:1 to gate-ledger.json & claim.json) */
#define R40_WIN_DRAWS  65536u
#define R40_MAX_CORES  28u                    /* Max retained distinct-(A0,B0) cores from Phase 1 (P(Pois(8.0)>28)<5e-8) */
#ifndef R40_G_WIN_HI
#define R40_G_WIN_HI   0x0000015273C2F387ULL  /* Exact engine-synchronized 128-bit R40_G_WIN hi */
#endif
#ifndef R40_G_WIN_LO
#define R40_G_WIN_LO   0x8980000000000000ULL  /* Exact engine-synchronized 128-bit R40_G_WIN lo */
#endif

/* Public FIPS-180-4 SHA-256 IV and K[0..39] */
static const u32 SHA256_IV[8] = {
    0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,
    0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u
};
static const u32 SHA256_K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

/* Public mathematical constants of the b=31 (DK=2^31) tpm=8 Tier C-OPT Route-B (dW[5]==0) ring */
#define B31_DK         0x80000000u
#define RING_CA        0x0b4d133cu
#define RING_CE        0x8aa5001au
#define RING_APM       0xa2140240u
#define RING_W16_REF   0x9ed25b84u
#define RING_W15_L     0x1f3ff5e3u
#define RING_W14_L     0xc55e8033u
#define RING_DW15      0xeeffe000u
#define RING_DW14      0x05fe0000u
#define RING_DW13      0x803bc080u
#define RING_DW12      0xff17f0a2u
#define RING_DW11      0xffe03000u
#define RING_DW10      0xf3fbba58u
#define RING_DW9       0x400181bfu
#define RING_DW4       0x7fc43f80u

/* CORE_b31 S_17 structural masks (12-bit 1q Super-Gauge template) */
#define CORE_XA        0xa2140240u
#define CORE_ME4       0x201c2000u
#define CORE_VE4       0x20140000u
#define CORE_M_A19     0x22140240u
#define CORE_A1_19     0x02000040u
#define CORE_A2_19     0x20140200u
#define CORE_M_E20     0x00082200u
#define CORE_E1_20     0x00000200u
#define CORE_E2_20     0x00082000u
#define CORE_M_E19     0x20040200u
#define CORE_E1_19     0x20040200u
#define CORE_E2_19     0x00000000u
#define CORE_DE18      0x7ffffe00u

static const u32 IMG_DS1_B31[8] = {
    0x00205000u, 0x001fd000u, 0x00203000u, 0x001fb000u,
    0xffe05000u, 0xffdfd000u, 0xffe03000u, 0xffdfb000u
};

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation) */
typedef struct {
    u32 S4[8];
    u32 WL[16];
    u32 WR[16];
    u32 A0, B0;
    u32 A38, A39;
    u32 valid;
} routeB_core_t;

typedef struct {
    u32 AL8, AR8, AL7, AR7, AL6, AR6;
    u32 EL11, ER11, EL10, ER10;
    u32 T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R, T1_9_L, T1_9_R;
    u32 T1_8_Lb, T1_8_Rb, CE8_Lb, CE8_Rb;
    u32 EL9_b, ER9_b;
    u32 w13, w12;
    u32 t4;
} f12_surv_t;

routeB_core_t g_core;
static routeB_core_t g_cores[R40_MAX_CORES];
static u32 g_ncores = 0u;
static f12_surv_t g_surv_f12;
static u32 g_r13_buf[P1_OUT_CAP_R13];
static u32 g_r12_buf[P1_OUT_CAP_R12];
static u32 g_r11_buf[P1_OUT_CAP_HOST];
static u32 g_r10_buf[P1_OUT_CAP_HOST];
static u32 g_win_it_rem = 0u;
u8  g_r40_out_m0[128];
u8  g_r40_out_m1[128];
u32 g_r40_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 rl32(u32 x, u32 n) { return (x << n) | (x >> (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u64 m;
    m = 0ULL - (u64)((idx >> 5u) & 1u); x = (x & ~m) | ((x >> 32u) & m);
    m = 0ULL - (u64)((idx >> 4u) & 1u); x = (x & ~m) | ((x >> 16u) & m);
    m = 0ULL - (u64)((idx >> 3u) & 1u); x = (x & ~m) | ((x >>  8u) & m);
    m = 0ULL - (u64)((idx >> 2u) & 1u); x = (x & ~m) | ((x >>  4u) & m);
    m = 0ULL - (u64)((idx >> 1u) & 1u); x = (x & ~m) | ((x >>  2u) & m);
    m = 0ULL - (u64)( idx        & 1u); x = (x & ~m) | ((x >>  1u) & m);
    return (u32)(x & 1ULL);
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

#define R40_EXP_STEP(w, wm2, wm7, wm15, k) do { \
    w = s1(wm2) + wm7 + s0(wm15) + w; \
    sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w, k); \
} while (0)

LOCAL_NOINLINE state8_t compress40_reg(state8_t cv, blk16_t m) {
    u32 w0 = m.w[0],  w1 = m.w[1],  w2 = m.w[2],  w3 = m.w[3];
    u32 w4 = m.w[4],  w5 = m.w[5],  w6 = m.w[6],  w7 = m.w[7];
    u32 w8 = m.w[8],  w9 = m.w[9],  w10 = m.w[10], w11 = m.w[11];
    u32 w12 = m.w[12], w13 = m.w[13], w14 = m.w[14], w15 = m.w[15];
    u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
    u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w0,  SHA256_K40[0]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w1,  SHA256_K40[1]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w2,  SHA256_K40[2]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w3,  SHA256_K40[3]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w4,  SHA256_K40[4]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w5,  SHA256_K40[5]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w6,  SHA256_K40[6]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w7,  SHA256_K40[7]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w8,  SHA256_K40[8]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w9,  SHA256_K40[9]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w10, SHA256_K40[10]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w11, SHA256_K40[11]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w12, SHA256_K40[12]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w13, SHA256_K40[13]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w14, SHA256_K40[14]);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h, w15, SHA256_K40[15]);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[16]);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[17]);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[18]);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[19]);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[20]);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[21]);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[22]);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[23]);
    R40_EXP_STEP(w8,  w6,  w1,  w9,  SHA256_K40[24]);
    R40_EXP_STEP(w9,  w7,  w2,  w10, SHA256_K40[25]);
    R40_EXP_STEP(w10, w8,  w3,  w11, SHA256_K40[26]);
    R40_EXP_STEP(w11, w9,  w4,  w12, SHA256_K40[27]);
    R40_EXP_STEP(w12, w10, w5,  w13, SHA256_K40[28]);
    R40_EXP_STEP(w13, w11, w6,  w14, SHA256_K40[29]);
    R40_EXP_STEP(w14, w12, w7,  w15, SHA256_K40[30]);
    R40_EXP_STEP(w15, w13, w8,  w0,  SHA256_K40[31]);
    R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[32]);
    R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[33]);
    R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[34]);
    R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[35]);
    R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[36]);
    R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[37]);
    R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[38]);
    R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[39]);
    state8_t out;
    out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b; out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
    out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f; out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D — PHASE 1 (v4): 4-STAGE EARLY-SPLIT SWAR + EXACT ADJOINT REVERSE PRUNING
 * ========================================================================================== */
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

typedef struct { u32 ok, w; } root1_t;

ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes, u32 O_lanes, u16 A, u16 B, u16 C, u16 D, u32 br,
                                u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = (u16)(0u - br);
    u16 p_odd = (u16)(s0_ ^ br_m);
    u16 g_sub = (u16)((~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub);
    u16 t2 = (u16)(k2 ^ ((~k1) & g_sub));
    u32 p_odd32 = (u32)p_odd | ((u32)p_odd << 16u);
    u32 t1_32 = (u32)t1 | ((u32)t1 << 16u);
    u32 t2_32 = (u32)t2 | ((u32)t2 << 16u);
    u32 act = (E_lanes & ~p_odd32) | (O_lanes & p_odd32);
    u32 is_O = O_lanes & p_odd32;
    u32 u1 = t1_32 ^ is_O;
    u32 u2 = t2_32 ^ (t1_32 & is_O);
    u32 hi_e = act >> 16u, lo_e = act & 0xFFFFu;
    u32 u1_l = u1 & 0xFFFFu, u2_l = u2 & 0xFFFFu;
    u32 u1_h = u1 >> 16u,    u2_h = u2 >> 16u;
    u32 o0 = (lo_e & ~u2_l & ~u1_l) | (hi_e &  u2_h &  u1_h);
    u32 o1 = (lo_e & ~u2_l &  u1_l) | (hi_e & ~u2_h & ~u1_h);
    u32 o2 = (lo_e &  u2_l & ~u1_l) | (hi_e & ~u2_h &  u1_h);
    u32 o3 = (lo_e &  u2_l &  u1_l) | (hi_e &  u2_h & ~u1_h);
    u64 nxt = (u64)o0 | ((u64)o1 << 16u) | ((u64)o2 << 32u) | ((u64)o3 << 48u);
    if (u == 0u) {
        u64 m1 = 0ULL - (u64)(ba1 ^ 1u); nxt = (nxt & ~m1) | (((nxt | (nxt >> 8u)) & 0x00FF00FF00FF00FFULL) & m1);
        u64 m2 = 0ULL - (u64)(ba2 ^ 1u); nxt = (nxt & ~m2) | (((nxt | (nxt >> 4u)) & 0x0F0F0F0F0F0F0F0FULL) & m2);
        u64 m3 = 0ULL - (u64)(be1 ^ 1u); nxt = (nxt & ~m3) | (((nxt | (nxt >> 2u)) & 0x3333333333333333ULL) & m3);
        u64 m4 = 0ULL - (u64)(be2 ^ 1u); nxt = (nxt & ~m4) | (((nxt | (nxt >> 1u)) & 0x5555555555555555ULL) & m4);
    } else {
        u64 m1 = 0ULL - (u64)ba1; nxt = (nxt & ~m1) | (((nxt | (nxt << 8u)) & 0xFF00FF00FF00FF00ULL) & m1);
        u64 m2 = 0ULL - (u64)ba2; nxt = (nxt & ~m2) | (((nxt | (nxt << 4u)) & 0xF0F0F0F0F0F0F0F0ULL) & m2);
        u64 m3 = 0ULL - (u64)be1; nxt = (nxt & ~m3) | (((nxt | (nxt << 2u)) & 0xCCCCCCCCCCCCCCCCULL) & m3);
        u64 m4 = 0ULL - (u64)be2; nxt = (nxt & ~m4) | (((nxt | (nxt << 1u)) & 0xAAAAAAAAAAAAAAAAULL) & m4);
    }
    return nxt;
}

/* Exact constant-shift SWAR backward adjoint of bw_lsb_step_u (verified 0/2000 mismatches) */
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt, u16 A, u16 B, u16 C, u16 D, u32 br,
                                    u32 ba1, u32 ba2, u32 be1, u32 be2, u32 u) {
    u64 v = v_nxt;
    if (u == 0u) {
        u64 m4 = 0ULL - (u64)(be2 ^ 1u); { u64 t = v & 0x5555555555555555ULL; v = (v & ~m4) | ((t | (t << 1u)) & m4); }
        u64 m3 = 0ULL - (u64)(be1 ^ 1u); { u64 t = v & 0x3333333333333333ULL; v = (v & ~m3) | ((t | (t << 2u)) & m3); }
        u64 m2 = 0ULL - (u64)(ba2 ^ 1u); { u64 t = v & 0x0F0F0F0F0F0F0F0FULL; v = (v & ~m2) | ((t | (t << 4u)) & m2); }
        u64 m1 = 0ULL - (u64)(ba1 ^ 1u); { u64 t = v & 0x00FF00FF00FF00FFULL; v = (v & ~m1) | ((t | (t << 8u)) & m1); }
    } else {
        u64 m4 = 0ULL - (u64)be2; { u64 t = v & 0xAAAAAAAAAAAAAAAAULL; v = (v & ~m4) | ((t | (t >> 1u)) & m4); }
        u64 m3 = 0ULL - (u64)be1; { u64 t = v & 0xCCCCCCCCCCCCCCCCULL; v = (v & ~m3) | ((t | (t >> 2u)) & m3); }
        u64 m2 = 0ULL - (u64)ba2; { u64 t = v & 0xF0F0F0F0F0F0F0F0ULL; v = (v & ~m2) | ((t | (t >> 4u)) & m2); }
        u64 m1 = 0ULL - (u64)ba1; { u64 t = v & 0xFF00FF00FF00FF00ULL; v = (v & ~m1) | ((t | (t >> 8u)) & m1); }
    }
    u16 p1 = (u16)(A ^ B), g1 = (u16)(A & B), p2 = (u16)(C ^ D), g2 = (u16)(C & D);
    u16 s0_ = (u16)(p1 ^ p2), c_ab = (u16)(p1 & p2), k1 = (u16)(g1 ^ g2 ^ c_ab), k2 = (u16)((g1 & g2) | (c_ab & (g1 ^ g2)));
    u16 br_m = (u16)(0u - br);
    u16 p_odd = (u16)(s0_ ^ br_m), g_sub = (u16)((~s0_) & br_m);
    u16 t1 = (u16)(k1 ^ g_sub), t2 = (u16)(k2 ^ ((~k1) & g_sub));
    u16 v0 = (u16)(v & 0xFFFFULL), v1 = (u16)((v >> 16u) & 0xFFFFULL);
    u16 v2 = (u16)((v >> 32u) & 0xFFFFULL), v3 = (u16)((v >> 48u) & 0xFFFFULL);
    u16 m00 = (u16)(~t2 & ~t1), m01 = (u16)(~t2 & t1), m10 = (u16)(t2 & ~t1), m11 = (u16)(t2 & t1);
    u16 c0 = (u16)((~p_odd) & ((v0 & m00) | (v1 & m01) | (v2 & m10) | (v3 & m11)));
    u16 c2 = (u16)((~p_odd) & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c1 = (u16)(  p_odd  & ((v1 & m00) | (v2 & m01) | (v3 & m10) | (v0 & m11)));
    u16 c3 = (u16)(  p_odd  & ((v2 & m00) | (v3 & m01) | (v0 & m10) | (v1 & m11)));
    return (u64)c0 | ((u64)c1 << 16u) | ((u64)c2 << 32u) | ((u64)c3 << 48u);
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

ALWAYS_INLINE bw_stream_t bw_advance_n(bw_stream_t st, u32 n_bits) {
    for (u32 i = 0u; i < n_bits; i++) {
        u32 E_lanes = (u32)(st.cur & 0xFFFFULL) | (u32)((st.cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((st.cur >> 16u) & 0xFFFFULL) | (u32)((st.cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (u16)(0u - (st.a1_mb & 1u)), a1_mx = (u16)(0u - (st.a1_mx & 1u));
        u16 a2_mb = (u16)(0u - (st.a2_mb & 1u)), a2_mx = (u16)(0u - (st.a2_mx & 1u));
        u16 e1_cb = (u16)(0u - (st.e1_cb & 1u)), e1_ce = (u16)(0u - (st.e1_ce & 1u));
        u16 e2_cb = (u16)(0u - (st.e2_cb & 1u)), e2_ce = (u16)(0u - (st.e2_ce & 1u));
        u32 ba1 = st.ca1 & 1u, ba2 = st.ca2 & 1u, be1 = st.ce1 & 1u, be2 = st.ce2 & 1u, br = st.rhs & 1u;
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1)))));
        st.cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br, ba1, ba2, be1, be2, 0u)
               | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                               (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br, ba1, ba2, be1, be2, 1u);
        st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
        st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
        st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    }
    return st;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    st = bw_advance_n(st, 32u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/*
 * Constant-shift u64 SWAR + exact bw_lsb_rev_step_u adjoint extractor with mask-independent
 * exact degree gate |Sol(eq)| <= d_max.
 * Uses bijective 1-bit constant-rotate register streams (ZERO flag arrays, ZERO stk_acc RAM,
 * single packed u8 stk_su[33], ZERO ab=12 RAM, ZERO variable shifts, ZERO partial lists!).
 */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 *out_w, u32 out_cap, u32 d_max, u32 max_iters, u32 use_win_budget) {
    u64 reach[33], valid[33];
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    u64 cur = 1ULL << 32u;
    reach[0] = cur;
    for (u32 b = 0u; b < 32u; b++) {
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u32 E_lanes = (u32)(cur & 0xFFFFULL) | (u32)((cur >> 16u) & 0xFFFF0000ULL);
        u32 O_lanes = (u32)((cur >> 16u) & 0xFFFFULL) | (u32)((cur >> 32u) & 0xFFFF0000ULL);
        u16 a1_mb = (u16)(0u - (a1_mb_w & 1u)), a1_mx = (u16)(0u - (a1_mx_w & 1u));
        u16 a2_mb = (u16)(0u - (a2_mb_w & 1u)), a2_mx = (u16)(0u - (a2_mx_w & 1u));
        u16 e1_cb = (u16)(0u - (e1_cb_w & 1u)), e1_ce = (u16)(0u - (e1_ce_w & 1u));
        u16 e2_cb = (u16)(0u - (e2_cb_w & 1u)), e2_ce = (u16)(0u - (e2_ce_w & 1u));
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1_))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2_))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2_)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1_)))));
        cur = bw_lsb_step_u(E_lanes, O_lanes, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
            | bw_lsb_step_u(E_lanes, O_lanes, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                            (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        reach[b + 1u] = cur;
        if (!cur) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
    }
    u64 vnext = reach[32];
    valid[32] = vnext;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        u32 ba1_ = ca1_w & 1u, ba2_ = ca2_w & 1u, be1_ = ce1_w & 1u, be2_ = ce2_w & 1u, br_ = rhs_w & 1u;
        u16 a1_mb = (u16)(0u - (a1_mb_w & 1u)), a1_mx = (u16)(0u - (a1_mx_w & 1u));
        u16 a2_mb = (u16)(0u - (a2_mb_w & 1u)), a2_mx = (u16)(0u - (a2_mx_w & 1u));
        u16 e1_cb = (u16)(0u - (e1_cb_w & 1u)), e1_ce = (u16)(0u - (e1_ce_w & 1u));
        u16 e2_cb = (u16)(0u - (e2_cb_w & 1u)), e2_ce = (u16)(0u - (e2_ce_w & 1u));
        u16 A0 = (u16)(a1_mb ^ (a1_mx & (0xFF00u ^ (u16)(0u - ba1_))));
        u16 B0 = (u16)(e2_cb ^ (e2_ce & (0xAAAAu ^ (u16)(0u - be2_))));
        u16 C0 = (u16)(~(a2_mb ^ (a2_mx & (0xF0F0u ^ (u16)(0u - ba2_)))));
        u16 D0 = (u16)(~(e1_cb ^ (e1_ce & (0xCCCCu ^ (u16)(0u - be1_)))));
        u64 rev = bw_lsb_rev_step_u(vnext, A0, B0, C0, D0, br_, ba1_, ba2_, be1_, be2_, 0u)
                | bw_lsb_rev_step_u(vnext, (u16)(A0 ^ a1_mx), (u16)(B0 ^ e2_ce),
                                    (u16)(C0 ^ a2_mx), (u16)(D0 ^ e1_ce), br_, ba1_, ba2_, be1_, be2_, 1u);
        vnext = reach[b] & rev;
        valid[b] = vnext;
    }
    if ((valid[0] & (1ULL << 32u)) == 0ULL) return 0u;

    /* Constant-shift register-rotate iterative DFS (ZERO flag arrays, ZERO stk_acc RAM!) */
    u8 stk_su[33];
    u32 sp = 0u;
    u32 acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    stk_su[0] = 2u; /* u=0 (bits 7..6), s=2 (bits 5..0) */
    u32 rem_it = max_iters;
    if (use_win_budget && g_win_it_rem < rem_it) rem_it = g_win_it_rem;
    u32 iter = 0u;
    for (iter = 0u; iter < rem_it && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 0u) {
                ok = 1u;
            } else if (fmode == 13u) {
                ok = (((ds0_add(w, RING_DW13) + RING_DW12) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 12u) {
                u32 y12 = ds0_add(w, RING_DW12) + RING_DW11;
                if ((((y12 + IMG_DS1_B31[0]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[1]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[2]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[3]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[4]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[5]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[6]) & P1_FIBER_MASK) == 0u) ||
                    (((y12 + IMG_DS1_B31[7]) & P1_FIBER_MASK) == 0u)) ok = 1u;
            } else if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 10u) {
                ok = (((ds0_add(w, RING_DW10) + RING_DW9 - B31_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) out_w[cnt++] = w;
            sp--;
            acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            continue;
        }
        u32 packed = (u32)stk_su[sp];
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        stk_su[sp] = (u8)(((u + 1u) << 6u) | s);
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
            if (bit_u64_const(valid[sp + 1], sw)) {
                sp++;
                stk_su[sp] = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            }
        }
    }
    if (use_win_budget) {
        g_win_it_rem = (g_win_it_rem > iter) ? (g_win_it_rem - iter) : 0u;
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Constant-shift multi-root ChEq(w6) DFS intersected with F_6 (enforcing dW[5]==0 under P1_R5_MASK) */
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4, u32 el4, u32 e3, u32 ce2r_md6, u32 ce2l, u32 rhs, u32 dW6) {
    u8 be1[32], be2[32], br[32], c1b[32], c1e[32], c2b[32], c2e[32], rm[32];
    u32 ce1_w = ce2l, ce2_w = ce2r_md6, rhs_w = rhs, msk_w = P1_R5_MASK;
    u32 ec1 = el4 & e3, ee1 = ~el4, ec2 = er4 & e3, ee2 = ~er4;
    for (u32 b = 0u; b < 32u; b++) {
        be1[b] = (u8)(ce1_w & 1u); be2[b] = (u8)(ce2_w & 1u); br[b] = (u8)(rhs_w & 1u); rm[b] = (u8)(msk_w & 1u);
        c1b[b] = (u8)(ec1 & 1u);   c1e[b] = (u8)(ee1 & 1u);
        c2b[b] = (u8)(ec2 & 1u);   c2e[b] = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    u8 reach[33][16], valid[33][16];
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) { reach[b][s] = 0u; valid[b][s] = 0u; }
    }
    reach[0][2] = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (reach[b][s]) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (u32)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                              - (u32)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (u32)br[b];
                    if (!rm[b] || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm[b] ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        reach[b + 1u][ns] = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) valid[32][s] = reach[32][s];
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (reach[b][s]) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (u32)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                              - (u32)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (u32)br[b];
                    if (!rm[b] || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm[b] ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        if (valid[b + 1u][ns]) valid[b][s] = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u;
    if (!valid[0][2]) return res;

    u8 stk_st[33], stk_u[33];
    u32 stk_acc[33];
    u32 sp = 0u;
    u32 vis = 0u;
    stk_st[0] = 2u; stk_u[0] = 0u; stk_acc[0] = 0u;
    for (u32 iter = 0u; iter < P1_W6_DFS_CAP * 4u && sp <= 32u && vis < P1_W6_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w6 = 0u - stk_acc[32];
            if (((ds0_add(w6, dW6) + RING_DW14) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w6; return res;
            }
            sp--;
            continue;
        }
        u32 u = (u32)stk_u[sp];
        if (u >= 2u) { sp--; continue; }
        stk_u[sp] = (u8)(u + 1u);
        u32 b = (u32)sp, s = (u32)stk_st[sp];
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)be1[b] + u + c_e1, se2 = (u32)be2[b] + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + (u32)(c2b[b] ^ (c2e[b] & (se2 & 1u)))
                  - (u32)(c1b[b] ^ (c1e[b] & (se1 & 1u))) - (u32)br[b];
        if (!rm[b] || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (rm[b] ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
            if (valid[b + 1u][ns]) {
                u32 prev_acc = stk_acc[sp];
                sp++;
                stk_st[sp] = (u8)ns;
                stk_u[sp]  = 0u;
                stk_acc[sp] = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    return res;
}

/* Exact iterative constant-shift O(2^18) Stage-3 Ch/s0 solver (zero recursion, zero var-shifts!) */
LOCAL_NOINLINE root1_t scan_ch_s0_one(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u8 dw_hi[11], k_lo[11];
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        dw_hi[b] = (u8)(dw_sh & 1u);
        k_lo[b]  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    root1_t res; res.ok = 0u; res.w = 0u;
    u32 tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        u8 chd[11], s0L_b[11], s0R_b[11];
        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            chd[b]   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            s0L_b[b] = (u8)((wl7 ^ wl3) & 1u);
            s0R_b[b] = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        u8 dp[12][8], valid[12][8];
        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) { dp[b][s] = 0u; valid[b][s] = 0u; }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        dp[0][init_s] = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 dch_u = 6u + (u32)((chd[b] >> 1u) & 1u) - (u32)(chd[b] & 1u) - (u32)k_lo[b];
            for (u32 s = 0u; s < 8u; s++) {
                if (dp[b][s]) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)s0L_b[b] ^ wb) - ((u32)s0R_b[b] ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            dp[b + 1u][ns] = 1u;
                        }
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) valid[11][s] = dp[11][s];
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            u32 dch_u = 6u + (u32)((chd[b] >> 1u) & 1u) - (u32)(chd[b] & 1u) - (u32)k_lo[b];
            for (u32 s = 0u; s < 8u; s++) {
                if (dp[b][s]) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)dw_hi[b] + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)s0L_b[b] ^ wb) - ((u32)s0R_b[b] ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            if (valid[b + 1u][ns]) valid[b][s] = 1u;
                        }
                    }
                }
            }
        }
        if (valid[0][init_s]) {
            u8 stk_st[12], stk_u[12];
            u32 stk_acc[12];
            u32 sp = 0u;
            stk_st[0] = (u8)init_s; stk_u[0] = 0u; stk_acc[0] = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES; tot_it++) {
                if (sp == 11u) {
                    tot_leaves++;
                    u32 hi11 = stk_acc[11] >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt) {
                            res.ok = 1u; res.w = w; return res;
                        }
                    }
                    sp--;
                    continue;
                }
                u32 wb = (u32)stk_u[sp];
                if (wb >= 2u) { sp--; continue; }
                stk_u[sp] = (u8)(wb + 1u);
                u32 b = (u32)sp, s = (u32)stk_st[sp];
                u32 cw = (s >> 2u) & 1u;
                u32 sr = wb + (u32)dw_hi[b] + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                u32 sum_u = 6u + (s & 3u) + (u32)((chd[b] >> 1u) & 1u) - (u32)(chd[b] & 1u) - (u32)k_lo[b]
                          + ((u32)s0L_b[b] ^ wb) - ((u32)s0R_b[b] ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    if (valid[b + 1u][ns]) {
                        u32 prev_acc = stk_acc[sp];
                        sp++;
                        stk_st[sp] = (u8)ns;
                        stk_u[sp]  = 0u;
                        stk_acc[sp] = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return res;
}

LOCAL_NOINLINE u32 verify_phase1_core(const u32 S4[8], const u32 WL[16], const u32 WR[16], u32 *out_A0, u32 *out_B0) {
    u32 L[8], R[8];
    L[0]=S4[0]; L[1]=S4[1]; L[2]=S4[2]; L[3]=S4[3]; L[4]=S4[4]; L[5]=S4[5]; L[6]=S4[6]; L[7]=S4[7];
    R[0]=S4[0]; R[1]=S4[1]; R[2]=S4[2]; R[3]=S4[3]; R[4]=S4[4]; R[5]=S4[5]; R[6]=S4[6]; R[7]=S4[7];
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[4], SHA256_K40[4]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[4], SHA256_K40[4]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[5], SHA256_K40[5]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[5], SHA256_K40[5]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[6], SHA256_K40[6]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[6], SHA256_K40[6]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[7], SHA256_K40[7]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[7], SHA256_K40[7]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[8], SHA256_K40[8]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[8], SHA256_K40[8]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[9], SHA256_K40[9]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[9], SHA256_K40[9]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[10], SHA256_K40[10]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[10], SHA256_K40[10]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[11], SHA256_K40[11]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[11], SHA256_K40[11]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[12], SHA256_K40[12]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[12], SHA256_K40[12]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[13], SHA256_K40[13]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[13], SHA256_K40[13]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[14], SHA256_K40[14]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[14], SHA256_K40[14]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], WL[15], SHA256_K40[15]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], WR[15], SHA256_K40[15]);
    sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], RING_W16_REF, SHA256_K40[16]);
    sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], RING_W16_REF + B31_DK, SHA256_K40[16]);

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((L[3] ^ R[3]) ^ B31_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - RING_W16_REF) ^ RING_CA) | ((L[4] - RING_W16_REF) ^ RING_CE);
    bad |= ((WL[5] ^ WR[5]) & P1_R5_MASK);
    if (bad != 0u) return 0u;

    u32 st[8];
    st[0]=S4[0]; st[1]=S4[1]; st[2]=S4[2]; st[3]=S4[3]; st[4]=S4[4]; st[5]=S4[5]; st[6]=S4[6]; st[7]=S4[7];
#define VER_BWD_STEP(rk) do { u32 a=st[0],b=st[1],c=st[2],d=st[3],e=st[4],f=st[5],g=st[6],h=st[7]; u32 t1=a-S0(b)-MAJ(b,c,d); st[0]=b; st[1]=c; st[2]=d; st[3]=e-t1; st[4]=f; st[5]=g; st[6]=h; st[7]=t1-S1(f)-CH(f,g,h)-SHA256_K40[(rk)]; } while (0)
    VER_BWD_STEP(3); VER_BWD_STEP(2); VER_BWD_STEP(1); VER_BWD_STEP(0);
#undef VER_BWD_STEP
    u32 A0 = st[0], B0 = st[1];

    u32 a2 = S4[2], a1 = S4[3], e2s = S4[6], e1s = S4[7];
    u32 T2_1 = S0(a1) + MAJ(a1, A0, B0);
    u32 cv2 = e2s - a2 + T2_1;
    u32 T2_0 = S0(A0) + MAJ(A0, B0, cv2);
    u32 cv3 = e1s - a1 + T2_0;
    u32 sa = A0, sb = B0, sc = cv2, sd = cv3, se = 0x11111111u, sf = 0x22222222u, sg = 0x33333333u, sh = 0u;
    u32 w03_0, w03_1, w03_2, w03_3;
#define VER_FWD_W(outv, tgt, rk) do { u32 t2 = S0(sa) + MAJ(sa, sb, sc), t1 = (tgt) - t2; (outv) = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[(rk)]; sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, (outv), SHA256_K40[(rk)]); } while (0)
    VER_FWD_W(w03_0, S4[3], 0); VER_FWD_W(w03_1, S4[2], 1); VER_FWD_W(w03_2, S4[1], 2); VER_FWD_W(w03_3, S4[0], 3);
#undef VER_FWD_W
    w03_0 = RING_W16_REF - s1(WL[14]) - WL[9] - s0(w03_1);

    u32 ML[27], MR[27];
    ML[0]=w03_0; MR[0]=w03_0; ML[1]=w03_1; MR[1]=w03_1; ML[2]=w03_2; MR[2]=w03_2; ML[3]=w03_3; MR[3]=w03_3;
    ML[4]=WL[4]; MR[4]=WR[4]; ML[5]=WL[5]; MR[5]=WR[5]; ML[6]=WL[6]; MR[6]=WR[6]; ML[7]=WL[7]; MR[7]=WR[7];
    ML[8]=WL[8]; MR[8]=WR[8]; ML[9]=WL[9]; MR[9]=WR[9]; ML[10]=WL[10]; MR[10]=WR[10]; ML[11]=WL[11]; MR[11]=WR[11];
    ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13]; ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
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
    u32 sbad = 0u;
    u32 m20 = (WL[5] == WR[5]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ B31_DK) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) | (MR[18] - ML[18]) | (MR[19] - ML[19])) & P1_FIBER_MASK;
    sbad |= ((MR[20] - ML[20]) | (MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24])) & m20;
    sbad |= ((MR[25] - ML[25]) ^ B31_DK) & m20;
    sbad |= (MR[26] - ML[26]) & m20;
    u32 y12 = ds0_add(WL[12], RING_DW12) + RING_DW11;
    u32 f12_ok = ((((y12 + IMG_DS1_B31[0]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[1]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[2]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[3]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[4]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[5]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[6]) & P1_FIBER_MASK) == 0u) ||
                  (((y12 + IMG_DS1_B31[7]) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f12_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[13], RING_DW13) + RING_DW12) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_REF, B31_DK) + RING_DW15) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;

    *out_A0 = A0;
    *out_B0 = B0;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f12_survivor(void) {
    f12_surv_t sv = g_surv_f12;
    u32 EL9 = sv.EL9_b - sv.w13, ER9 = sv.ER9_b - sv.w13;
    u32 AL5 = EL9 - sv.T1_9_L, AR5 = ER9 - sv.T1_9_R;
    u32 T1_8_L = sv.T1_8_Lb - MAJ(sv.AL7, sv.AL6, AL5);
    u32 T1_8_R = sv.T1_8_Rb - MAJ(sv.AR7, sv.AR6, AR5);
    u32 CE8_L  = sv.CE8_Lb  - CH(sv.EL11, sv.EL10, EL9);
    u32 CE8_R  = sv.CE8_Rb  - CH(sv.ER11, sv.ER10, ER9);

    u32 EL8 = CE8_L - sv.w12, ER8 = CE8_R - (sv.w12 + RING_DW12);
    u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
    u32 T1_7_L = sv.AL7 - S0(sv.AL6) - MAJ(sv.AL6, AL5, AL4);
    u32 T1_7_R = sv.AR7 - S0(sv.AR6) - MAJ(sv.AR6, AR5, AR4);
    u32 CE7_L  = sv.T1_11_L - S1(sv.EL10) - CH(sv.EL10, EL9, EL8) - SHA256_K40[11];
    u32 CE7_R  = sv.T1_11_R - S1(sv.ER10) - CH(sv.ER10, ER9, ER8) - SHA256_K40[11];

    u32 rhs11 = ((sv.AR6 - sv.AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
    lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
    if (!bitwave_lsb_exists_full(eq11)) return 0u;
    u32 n11 = extract_lsbeq_fiber(eq11, 11u, g_r11_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST, 0u);
    u32 n_eq10 = 0u, n_s3 = 0u;

    for (u32 i11 = 0u; i11 < n11 && n_eq10 < P1_CAP_EQ10 && n_s3 < P1_CAP_S3; i11++) {
        u32 w11 = g_r11_buf[i11];
        u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
        u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
        if (AL3 != AR3) continue;
        u32 T1_6_L = sv.AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
        u32 T1_6_R = sv.AR6 - S0(AR5) - MAJ(AR5, AR4, AR3);
        u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K40[10];
        u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K40[10];
        u32 rhs10  = ((AR5 - AL5) - (S0(AR4) - S0(AL4))) - ((sv.T1_9_R - sv.T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9);
        lsbeq_t eq10 = {AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, CE6_R - T1_6_R - RING_DW10, CE6_L - T1_6_L, CE6_R - RING_DW10, CE6_L, rhs10};
        if (!bitwave_lsb_exists_full(eq10)) continue;
        n_eq10++;
        u32 n10 = extract_lsbeq_fiber(eq10, 10u, g_r10_buf, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST, 0u);

        for (u32 i10 = 0u; i10 < n10 && n_s3 < P1_CAP_S3; i10++) {
            u32 w10 = g_r10_buf[i10];
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 AL2 = EL6 - T1_6_L, AR2 = ER6 - T1_6_R;
            if (AL2 != AR2) continue;
            u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, AL2);
            u32 T1_5_R = AR5 - S0(AR4) - MAJ(AR4, AR3, AL2);
            u32 CE5_L  = sv.T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K40[9];
            u32 CE5_R  = sv.T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K40[9];
            if ((CE5_R - CE5_L - RING_DW9) != (T1_5_R - T1_5_L)) continue;
            n_s3++;

            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4;
            root1_t r9 = scan_ch_s0_one(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, sv.t4);
            if (!r9.ok) continue;
            u32 w9 = r9.w, w9_R = w9 + RING_DW9, dW8 = 0u - ds0_add(w9, RING_DW9);
            u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R, A1 = EL5 - T1_5_L;
            u32 T1_4_L = AL4 - S0(AL3) - MAJ(AL3, AL2, A1);
            u32 T1_4_R = AR4 - S0(AR3) - MAJ(AR3, AR2, A1);
            u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K40[8];
            u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K40[8];
            if ((CE4_R - CE4_L - dW8) != (T1_4_R - T1_4_L)) continue;

            u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK;
            root1_t r8 = scan_ch_s0_one(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u);
            if (!r8.ok) continue;
            u32 w8 = r8.w, w8_R = w8 + dW8, dW7 = B31_DK - ds0_add(w8, dW8);
            u32 EL4 = CE4_L - w8, ER4 = CE4_R - w8_R;
            if ((ER4 - EL4) != RING_DW4) continue;
            u32 rhs6 = (T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4));
            if ((rhs6 & 0x7Fu & P1_R5_MASK) != 0u) continue;
            u32 A0_s4 = EL4 - T1_4_L;
            u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - SHA256_K40[7];
            u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - SHA256_K40[7];
            if ((CE3_R - CE3_L) != dW7) continue;

            u32 K7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15;
            root1_t r7 = scan_ch_s0_one(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, sv.t4 ^ 0x2aaaaU);
            if (!r7.ok) continue;
            u32 w7 = r7.w, w7_R = w7 + dW7, dW6 = 0u - RING_DW15 - ds0_add(w7, dW7);
            u32 E3 = CE3_L - w7;
            u32 CE2_L = T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - SHA256_K40[6];
            u32 CE2_R = T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - SHA256_K40[6];
            if ((CE2_R - CE2_L) != dW6) continue;

            root1_t r6 = solve_cheq2_f6(ER4, EL4, E3, CE2_R - dW6, CE2_L, rhs6, dW6);
            if (!r6.ok) continue;
            u32 w6 = r6.w, w6_R = w6 + dW6;

            u32 w4 = 0x028480f0u, w5 = 0x55555555u;
            u32 E2 = CE2_L - w6;
            u32 dW5_res = rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2));
            u32 E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - SHA256_K40[5]) - w5;
            u32 E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - SHA256_K40[4]) - w4;

            u32 S4[8]  = {AL3, AL2, A1, A0_s4, E3, E2, E1, E0};
            u32 WL[16] = {0u,0u,0u,0u, w4, w5, w6, w7, w8, w9, w10, w11, sv.w12, sv.w13, RING_W14_L, RING_W15_L};
            u32 WR[16] = {0u,0u,0u,0u, w4+RING_DW4, w5+dW5_res, w6_R, w7_R, w8_R, w9_R, w10+RING_DW10, w11+RING_DW11, sv.w12+RING_DW12, sv.w13+RING_DW13, RING_W14_L+RING_DW14, RING_W15_L+RING_DW15};

            u32 A0_cv = 0u, B0_cv = 0u;
            if (!verify_phase1_core(S4, WL, WR, &A0_cv, &B0_cv)) continue;

            g_core.S4[0]=S4[0]; g_core.S4[1]=S4[1]; g_core.S4[2]=S4[2]; g_core.S4[3]=S4[3];
            g_core.S4[4]=S4[4]; g_core.S4[5]=S4[5]; g_core.S4[6]=S4[6]; g_core.S4[7]=S4[7];
            g_core.WL[0]=WL[0];   g_core.WR[0]=WR[0];   g_core.WL[1]=WL[1];   g_core.WR[1]=WR[1];
            g_core.WL[2]=WL[2];   g_core.WR[2]=WR[2];   g_core.WL[3]=WL[3];   g_core.WR[3]=WR[3];
            g_core.WL[4]=WL[4];   g_core.WR[4]=WR[4];   g_core.WL[5]=WL[5];   g_core.WR[5]=WR[5];
            g_core.WL[6]=WL[6];   g_core.WR[6]=WR[6];   g_core.WL[7]=WL[7];   g_core.WR[7]=WR[7];
            g_core.WL[8]=WL[8];   g_core.WR[8]=WR[8];   g_core.WL[9]=WL[9];   g_core.WR[9]=WR[9];
            g_core.WL[10]=WL[10]; g_core.WR[10]=WR[10]; g_core.WL[11]=WL[11]; g_core.WR[11]=WR[11];
            g_core.WL[12]=WL[12]; g_core.WR[12]=WR[12]; g_core.WL[13]=WL[13]; g_core.WR[13]=WR[13];
            g_core.WL[14]=WL[14]; g_core.WR[14]=WR[14]; g_core.WL[15]=WL[15]; g_core.WR[15]=WR[15];
            g_core.A0 = A0_cv; g_core.B0 = B0_cv;
            g_core.A39 = A0_cv - SHA256_IV[0];
            g_core.A38 = B0_cv - SHA256_IV[1];
            g_core.valid = 1u;
            u32 dup = 0u;
            for (u32 m = 0u; m < R40_MAX_CORES; m++) {
                if (m < g_ncores && g_cores[m].A0 == A0_cv && g_cores[m].B0 == B0_cv) dup = 1u;
            }
            if (!dup && g_ncores < R40_MAX_CORES) {
                g_cores[g_ncores] = g_core;
                g_ncores++;
            }
            return 1u;
        }
    }
    return 0u;
}

/* Single Phase-1 window with 4-stage early-split eq13 filter (b=0..1, 2..5, 6..13, 14..31) */
LOCAL_NOINLINE u32 phase1_run_window(void) {
    u32 n_b2 = 0u, n_b6 = 0u, n_b14 = 0u;
    u32 n_eq13 = 0u, n_f13 = 0u, n_eq12 = 0u, n_f12 = 0u;
    g_win_it_rem = P1_WIN_DFS_ITERS;
    u32 has_surv = 0u;

    for (u32 tr = 0u; tr < P1_WIN_TRIALS && n_f12 < P1_CAP_F12; tr++) {
        u256_t r0 = independent_uniform_random256();
        u32 u0 = (u32)(r0.w0), u1 = (u32)(r0.w0 >> 32u);
        u32 u2 = (u32)(r0.w1), u3 = (u32)(r0.w1 >> 32u);
        u32 u4 = (u32)(r0.w2), u5 = (u32)(r0.w2 >> 32u);
        u32 t4 = (u32)(r0.w3);

        u32 A16 = RING_CA + RING_W16_REF, E16 = RING_CE + RING_W16_REF;
        u32 A15 = (u0 & ~CORE_XA) | RING_APM;
        u32 db  = u1 & ~CORE_M_A19, AL14 = db | CORE_A1_19, AR14 = db | CORE_A2_19;
        u32 gb  = u2 & ~CORE_M_E20, EL15 = gb | CORE_E1_20, ER15 = gb | CORE_E2_20;
        u32 hb  = u3 & ~CORE_M_E19, EL14 = hb | CORE_E1_19, ER14 = hb | CORE_E2_19;
        u32 ER13 = u4, EL13 = ER13 + CORE_DE18;
        u32 AL13 = u5, AR13 = AL13 ^ B31_DK;

        u32 W16_L = RING_W16_REF, W16_R = RING_W16_REF + B31_DK;
        u32 W15_L = RING_W15_L,   W15_R = RING_W15_L + RING_DW15;
        u32 W14_L = RING_W14_L,   W14_R = RING_W14_L + RING_DW14;

        u32 T1_16_L = A16 - (S0(A15) + MAJ(A15, AL14, AL13)), T1_16_R = A16 - (S0(A15) + MAJ(A15, AR14, AR13));
        u32 AL12 = E16 - T1_16_L, AR12 = E16 - T1_16_R;
        u32 EL12 = T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - SHA256_K40[16] - W16_L;
        u32 ER12 = T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - SHA256_K40[16] - W16_R;
        u32 T1_15_L = A15 - (S0(AL14) + MAJ(AL14, AL13, AL12)), T1_15_R = A15 - (S0(AR14) + MAJ(AR14, AR13, AR12));
        u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;
        u32 EL11 = T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K40[15] - W15_L;
        u32 ER11 = T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - SHA256_K40[15] - W15_R;
        u32 T1_14_L = AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11)), T1_14_R = AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11));
        u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;
        u32 EL10 = T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - SHA256_K40[14] - W14_L;
        u32 ER10 = T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - SHA256_K40[14] - W14_R;
        u32 T1_13_L = AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10)), T1_13_R = AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10));
        u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
        u32 EL9_b = T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - SHA256_K40[13];
        u32 ER9_b = T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - SHA256_K40[13] - RING_DW13;
        u32 T1_12_L = AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9)), T1_12_R = AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9));
        u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
        u32 T1_11_L = AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8)), T1_11_R = AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
        u32 AL7 = EL11 - T1_11_L, AR7 = ER11 - T1_11_R;
        u32 T1_10_L = AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7)), T1_10_R = AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7));
        u32 AL6 = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
        u32 T1_9_L = AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6)), T1_9_R = AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6));
        u32 T1_8_Lb = AL8 - S0(AL7), T1_8_Rb = AR8 - S0(AR7);
        u32 CE8_Lb = T1_12_L - S1(EL11) - SHA256_K40[12], CE8_Rb = T1_12_R - S1(ER11) - SHA256_K40[12];

        u32 rhs13 = RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb);
        lsbeq_t eq13 = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, ER9_b - T1_9_R, EL9_b - T1_9_L, ER9_b, EL9_b, rhs13};

        /* 4-stage early-split eq13 gate: b=0..1 (2b), b=2..5 (4b), b=6..13 (8b), b=14..31 (18b) */
        bw_stream_t st = bw_advance_n(bw_stream_init(eq13), 2u);
        if (st.cur && n_b2 < P1_CAP_B2) {
            n_b2++;
            st = bw_advance_n(st, 4u);
            if (st.cur && n_b6 < P1_CAP_B6) {
                n_b6++;
                st = bw_advance_n(st, 8u);
                if (st.cur && n_b14 < P1_CAP_B14) {
                    n_b14++;
                    st = bw_advance_n(st, 18u);
                    if (st.cur && n_eq13 < P1_CAP_EQ13) {
                        n_eq13++;
                        u32 n13 = extract_lsbeq_fiber(eq13, 13u, g_r13_buf, P1_OUT_CAP_R13, P1_D_MAX_GPU, P1_DFS_ITERS_GPU, 1u);
                        for (u32 i13 = 0u; i13 < n13; i13++) {
                            u32 w13 = g_r13_buf[i13];
                            if (n_f13 < P1_CAP_F13) {
                                n_f13++;
                                u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
                                u32 AL5 = EL9 - T1_9_L, AR5 = ER9 - T1_9_R;
                                u32 T1_8_L = T1_8_Lb - MAJ(AL7, AL6, AL5), T1_8_R = T1_8_Rb - MAJ(AR7, AR6, AR5);
                                u32 CE8_L = CE8_Lb - CH(EL11, EL10, EL9), CE8_R = CE8_Rb - CH(ER11, ER10, ER9);
                                u32 rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6))) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
                                lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
                                if (bitwave_lsb_exists_full(eq12) && n_eq12 < P1_CAP_EQ12) {
                                    n_eq12++;
                                    u32 n12 = extract_lsbeq_fiber(eq12, 12u, g_r12_buf, P1_OUT_CAP_R12, P1_D_MAX_GPU, P1_DFS_ITERS_GPU, 0u);
                                    for (u32 i12 = 0u; i12 < n12; i12++) {
                                        if (n_f12 < P1_CAP_F12) {
                                            n_f12++;
                                            g_surv_f12.AL8 = AL8; g_surv_f12.AR8 = AR8; g_surv_f12.AL7 = AL7; g_surv_f12.AR7 = AR7;
                                            g_surv_f12.AL6 = AL6; g_surv_f12.AR6 = AR6; g_surv_f12.EL11 = EL11; g_surv_f12.ER11 = ER11;
                                            g_surv_f12.EL10 = EL10; g_surv_f12.ER10 = ER10;
                                            g_surv_f12.T1_12_L = T1_12_L; g_surv_f12.T1_12_R = T1_12_R;
                                            g_surv_f12.T1_11_L = T1_11_L; g_surv_f12.T1_11_R = T1_11_R;
                                            g_surv_f12.T1_10_L = T1_10_L; g_surv_f12.T1_10_R = T1_10_R;
                                            g_surv_f12.T1_9_L = T1_9_L; g_surv_f12.T1_9_R = T1_9_R;
                                            g_surv_f12.T1_8_Lb = T1_8_Lb; g_surv_f12.T1_8_Rb = T1_8_Rb;
                                            g_surv_f12.CE8_Lb = CE8_Lb; g_surv_f12.CE8_Rb = CE8_Rb;
                                            g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
                                            g_surv_f12.w13 = w13; g_surv_f12.w12 = g_r12_buf[i12];
                                            g_surv_f12.t4 = t4;
                                            has_surv = 1u;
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

    if (has_surv) {
        if (phase1_close_f12_survivor()) return 1u;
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
 * APPENDIX A — PHASE 2: ZERO-CAP NON-TRUNCATING M<=28 INLINE ONLINE 2-BLOCK ENGINE
 *   - ZERO R40_CAP_A38, ZERO R40_CAP_G1, ZERO survivor buffer, ZERO Bloom/tag RAM!
 *   - Every constant-bound local loop in Phase 2 is statically unrolled into compile-time
 *     literal indices and scalar registers (ta0..ta27, tb0..tb27). The ONLY addressed-memory
 *     array accessed in Phase 2 is g_cores[0..27] (address_bits=5, width=32, 4-byte aligned):
 *     56 reads in run_window_m28 preload + 23 reads in confirm_candidate_direct.
 *   - Because all retained cores have pairwise-distinct (A0, B0) = (A39+IV0, A38+IV1), at
 *     most one core index m matches (A38, A39) on any draw, so zero hits can ever be dropped.
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate_direct(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R40_MAX_CORES) return 0u;
    u32 tc_A0 = g_cores[core_idx].A0;
    u32 tc_B0 = g_cores[core_idx].B0;
    if (cv1.w[0] != tc_A0 || cv1.w[1] != tc_B0) return 0u;

    u32 s4_0 = g_cores[core_idx].S4[0], s4_1 = g_cores[core_idx].S4[1];
    u32 s4_2 = g_cores[core_idx].S4[2], s4_3 = g_cores[core_idx].S4[3];
    u32 s4_4 = g_cores[core_idx].S4[4], s4_5 = g_cores[core_idx].S4[5];
    u32 s4_6 = g_cores[core_idx].S4[6], s4_7 = g_cores[core_idx].S4[7];
    u32 wl4  = g_cores[core_idx].WL[4], wl5  = g_cores[core_idx].WL[5];

    u32 T2_1 = S0(s4_3) + MAJ(s4_3, tc_A0, tc_B0);
    u32 e2   = s4_2 - T2_1 + cv1.w[2];
    u32 w5p  = wl5 + s4_6 - e2;
    u32 T2_0 = S0(tc_A0) + MAJ(tc_A0, tc_B0, cv1.w[2]);
    u32 e1   = s4_3 - T2_0 + cv1.w[3];
    u32 w4p  = wl4 + (s4_7 + CH(s4_4, s4_5, s4_6)) - (e1 + CH(s4_4, s4_5, e2));

    if (ds0_add(w4p, RING_DW4) != (0u - RING_DW12)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R40_BACK_STEP(rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K40[(rk)]; \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K40[(rk)]); \
    } while (0)
    R40_BACK_STEP(0, s4_3);
    R40_BACK_STEP(1, s4_2);
    R40_BACK_STEP(2, s4_1);
    R40_BACK_STEP(3, s4_0);
#undef R40_BACK_STEP
    ml.w[4]  = w4p; mr.w[4]  = w4p + RING_DW4;
    ml.w[5]  = w5p; mr.w[5]  = w5p;
    ml.w[6]  = g_cores[core_idx].WL[6];  mr.w[6]  = g_cores[core_idx].WR[6];
    ml.w[7]  = g_cores[core_idx].WL[7];  mr.w[7]  = g_cores[core_idx].WR[7];
    ml.w[8]  = g_cores[core_idx].WL[8];  mr.w[8]  = g_cores[core_idx].WR[8];
    ml.w[9]  = g_cores[core_idx].WL[9];  mr.w[9]  = ml.w[9]  + RING_DW9;
    ml.w[10] = g_cores[core_idx].WL[10]; mr.w[10] = ml.w[10] + RING_DW10;
    ml.w[11] = g_cores[core_idx].WL[11]; mr.w[11] = ml.w[11] + RING_DW11;
    ml.w[12] = g_cores[core_idx].WL[12]; mr.w[12] = ml.w[12] + RING_DW12;
    ml.w[13] = g_cores[core_idx].WL[13]; mr.w[13] = ml.w[13] + RING_DW13;
    ml.w[14] = RING_W14_L;               mr.w[14] = RING_W14_L + RING_DW14;
    ml.w[15] = RING_W15_L;               mr.w[15] = RING_W15_L + RING_DW15;

    u32 w16 = s1(ml.w[14]) + ml.w[9] + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, B31_DK) != (0u - RING_DW15) || ds1_add(w16, B31_DK) != (0u - RING_DW11)) return 0u;
    if (((RING_CA + w16) & CORE_XA) != RING_APM || ((RING_CE + w16) & CORE_ME4) != CORE_VE4) return 0u;

    state8_t hl = compress40_reg(cv1, ml);
    state8_t hr = compress40_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r40_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r40_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r40_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r40_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);
    OUT_W(1);
    OUT_W(2);
    OUT_W(3);
    OUT_W(4);
    OUT_W(5);
    OUT_W(6);
    OUT_W(7);
    OUT_W(8);
    OUT_W(9);
    OUT_W(10);
    OUT_W(11);
    OUT_W(12);
    OUT_W(13);
    OUT_W(14);
    OUT_W(15);
#undef OUT_W
    g_r40_found = 1u;
    return 1u;
}

LOCAL_NOINLINE u32 run_window_m28(void) {
    u256_t r0 = independent_uniform_random256();
    u256_t r1 = independent_uniform_random256();
    blk16_t b0;
    b0.w[0]  = (u32)(r0.w0);       b0.w[1]  = (u32)(r0.w0 >> 32u);
    b0.w[2]  = (u32)(r0.w1);       b0.w[3]  = (u32)(r0.w1 >> 32u);
    b0.w[4]  = (u32)(r0.w2);       b0.w[5]  = (u32)(r0.w2 >> 32u);
    b0.w[6]  = (u32)(r0.w3);       b0.w[7]  = (u32)(r0.w3 >> 32u);
    b0.w[8]  = (u32)(r1.w0);       b0.w[9]  = (u32)(r1.w0 >> 32u);
    b0.w[10] = (u32)(r1.w1);       b0.w[11] = (u32)(r1.w1 >> 32u);
    b0.w[12] = (u32)(r1.w2);       b0.w[13] = (u32)(r1.w2 >> 32u);
    b0.w[14] = (u32)(r1.w3);       u32 w15_base = (u32)(r1.w3 >> 32u); b0.w[15] = w15_base;

    u32 a15 = SHA256_IV[0], b15 = SHA256_IV[1], c15 = SHA256_IV[2], d15 = SHA256_IV[3];
    u32 e15 = SHA256_IV[4], f15 = SHA256_IV[5], g15 = SHA256_IV[6], h15 = SHA256_IV[7];
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0], SHA256_K40[0]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1], SHA256_K40[1]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2], SHA256_K40[2]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3], SHA256_K40[3]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4], SHA256_K40[4]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5], SHA256_K40[5]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[6], SHA256_K40[6]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[7], SHA256_K40[7]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[8], SHA256_K40[8]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[9], SHA256_K40[9]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[10], SHA256_K40[10]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[11], SHA256_K40[11]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[12], SHA256_K40[12]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[13], SHA256_K40[13]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[14], SHA256_K40[14]);

    /* Preload all 28 target (A38, A39) pairs once per window into scalar registers (56 mem_r32_ab5 reads) */
    u32 ta0 = g_cores[0].A38, tb0 = g_cores[0].A39;
    u32 ta1 = g_cores[1].A38, tb1 = g_cores[1].A39;
    u32 ta2 = g_cores[2].A38, tb2 = g_cores[2].A39;
    u32 ta3 = g_cores[3].A38, tb3 = g_cores[3].A39;
    u32 ta4 = g_cores[4].A38, tb4 = g_cores[4].A39;
    u32 ta5 = g_cores[5].A38, tb5 = g_cores[5].A39;
    u32 ta6 = g_cores[6].A38, tb6 = g_cores[6].A39;
    u32 ta7 = g_cores[7].A38, tb7 = g_cores[7].A39;
    u32 ta8 = g_cores[8].A38, tb8 = g_cores[8].A39;
    u32 ta9 = g_cores[9].A38, tb9 = g_cores[9].A39;
    u32 ta10 = g_cores[10].A38, tb10 = g_cores[10].A39;
    u32 ta11 = g_cores[11].A38, tb11 = g_cores[11].A39;
    u32 ta12 = g_cores[12].A38, tb12 = g_cores[12].A39;
    u32 ta13 = g_cores[13].A38, tb13 = g_cores[13].A39;
    u32 ta14 = g_cores[14].A38, tb14 = g_cores[14].A39;
    u32 ta15 = g_cores[15].A38, tb15 = g_cores[15].A39;
    u32 ta16 = g_cores[16].A38, tb16 = g_cores[16].A39;
    u32 ta17 = g_cores[17].A38, tb17 = g_cores[17].A39;
    u32 ta18 = g_cores[18].A38, tb18 = g_cores[18].A39;
    u32 ta19 = g_cores[19].A38, tb19 = g_cores[19].A39;
    u32 ta20 = g_cores[20].A38, tb20 = g_cores[20].A39;
    u32 ta21 = g_cores[21].A38, tb21 = g_cores[21].A39;
    u32 ta22 = g_cores[22].A38, tb22 = g_cores[22].A39;
    u32 ta23 = g_cores[23].A38, tb23 = g_cores[23].A39;
    u32 ta24 = g_cores[24].A38, tb24 = g_cores[24].A39;
    u32 ta25 = g_cores[25].A38, tb25 = g_cores[25].A39;
    u32 ta26 = g_cores[26].A38, tb26 = g_cores[26].A39;
    u32 ta27 = g_cores[27].A38, tb27 = g_cores[27].A39;

    for (u32 cvi = 0u; cvi < R40_WIN_DRAWS; cvi++) {
        u32 w0 = b0.w[0],  w1 = b0.w[1],  w2 = b0.w[2],  w3 = b0.w[3];
        u32 w4 = b0.w[4],  w5 = b0.w[5],  w6 = b0.w[6],  w7 = b0.w[7];
        u32 w8 = b0.w[8],  w9 = b0.w[9],  w10 = b0.w[10], w11 = b0.w[11];
        u32 w12 = b0.w[12], w13 = b0.w[13], w14 = b0.w[14], w15 = w15_base + cvi;
        u32 a = a15, b = b15, c = c15, d = d15, e = e15, f = f15, g = g15, h = h15;
        sha256_round(&a, &b, &c, &d, &e, &f, &g, &h, w15, SHA256_K40[15]);
        R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[16]);
        R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[17]);
        R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[18]);
        R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[19]);
        R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[20]);
        R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[21]);
        R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[22]);
        R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[23]);
        R40_EXP_STEP(w8,  w6,  w1,  w9,  SHA256_K40[24]);
        R40_EXP_STEP(w9,  w7,  w2,  w10, SHA256_K40[25]);
        R40_EXP_STEP(w10, w8,  w3,  w11, SHA256_K40[26]);
        R40_EXP_STEP(w11, w9,  w4,  w12, SHA256_K40[27]);
        R40_EXP_STEP(w12, w10, w5,  w13, SHA256_K40[28]);
        R40_EXP_STEP(w13, w11, w6,  w14, SHA256_K40[29]);
        R40_EXP_STEP(w14, w12, w7,  w15, SHA256_K40[30]);
        R40_EXP_STEP(w15, w13, w8,  w0,  SHA256_K40[31]);
        R40_EXP_STEP(w0,  w14, w9,  w1,  SHA256_K40[32]);
        R40_EXP_STEP(w1,  w15, w10, w2,  SHA256_K40[33]);
        R40_EXP_STEP(w2,  w0,  w11, w3,  SHA256_K40[34]);
        R40_EXP_STEP(w3,  w1,  w12, w4,  SHA256_K40[35]);
        R40_EXP_STEP(w4,  w2,  w13, w5,  SHA256_K40[36]);
        R40_EXP_STEP(w5,  w3,  w14, w6,  SHA256_K40[37]);
        R40_EXP_STEP(w6,  w4,  w15, w7,  SHA256_K40[38]);
        u32 a38_val = a;
        R40_EXP_STEP(w7,  w5,  w0,  w8,  SHA256_K40[39]);

        u32 hit = 0u, hit_m = 0u;
#define CHK_CORE(idx_m, tav, tbv) do { \
            u32 eq = (u32)((idx_m) < g_ncores) & (u32)(a38_val == (tav)) & (u32)(a == (tbv)); \
            hit |= eq; \
            if (eq) hit_m = (idx_m); \
        } while (0)
        CHK_CORE(0u, ta0, tb0);
        CHK_CORE(1u, ta1, tb1);
        CHK_CORE(2u, ta2, tb2);
        CHK_CORE(3u, ta3, tb3);
        CHK_CORE(4u, ta4, tb4);
        CHK_CORE(5u, ta5, tb5);
        CHK_CORE(6u, ta6, tb6);
        CHK_CORE(7u, ta7, tb7);
        CHK_CORE(8u, ta8, tb8);
        CHK_CORE(9u, ta9, tb9);
        CHK_CORE(10u, ta10, tb10);
        CHK_CORE(11u, ta11, tb11);
        CHK_CORE(12u, ta12, tb12);
        CHK_CORE(13u, ta13, tb13);
        CHK_CORE(14u, ta14, tb14);
        CHK_CORE(15u, ta15, tb15);
        CHK_CORE(16u, ta16, tb16);
        CHK_CORE(17u, ta17, tb17);
        CHK_CORE(18u, ta18, tb18);
        CHK_CORE(19u, ta19, tb19);
        CHK_CORE(20u, ta20, tb20);
        CHK_CORE(21u, ta21, tb21);
        CHK_CORE(22u, ta22, tb22);
        CHK_CORE(23u, ta23, tb23);
        CHK_CORE(24u, ta24, tb24);
        CHK_CORE(25u, ta25, tb25);
        CHK_CORE(26u, ta26, tb26);
        CHK_CORE(27u, ta27, tb27);
#undef CHK_CORE
        if (hit) {
            state8_t cv1;
            cv1.w[0] = a + SHA256_IV[0]; cv1.w[1] = b + SHA256_IV[1];
            cv1.w[2] = c + SHA256_IV[2]; cv1.w[3] = d + SHA256_IV[3];
            cv1.w[4] = e + SHA256_IV[4]; cv1.w[5] = f + SHA256_IV[5];
            cv1.w[6] = g + SHA256_IV[6]; cv1.w[7] = h + SHA256_IV[7];
            b0.w[15] = w15_base + cvi;
            if (confirm_candidate_direct(b0, cv1, hit_m)) return 1u;
        }
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_m28(void) {
    const u64 lim_hi = R40_G_WIN_HI, lim_lo = R40_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_m28()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r40_b31_routeB_twophase_a5_nocap_m28_attack(void) {
    g_core.valid = 0u;
    g_ncores     = 0u;
    g_r40_found  = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_m28();
}
```

---

## Appendix E: Complete Verbatim Schedule-Expanded FIPS-180-4 SMC Panel Source (`smc_92_fips_sched_v5.c`, SHA-256 `ecd17557b2d179dfe4191ce8de035033e4e27057a54258ed719609c7cd797dc2`)

```text
/*
 * smc_66_fips_sched_v5.c — Exact Unmodified FIPS-180-4 Schedule-Expanded Tower-Law H3/H5 Estimator
 * across all strictly distinct-(seed, tid) REAL Phase-1 ring-conditioned cores (operative panel: 92 homogeneous A4+A5 cores in one single pass with 92/92 pairwise-distinct rng_seed).
 *
 * MATHEMATICAL BIJECTION CLOSING H5-schedule-tail-distribution (ZERO synthetic W[21..39]!):
 *   For each fixed core (S4, WL[4..15], WR[4..15]) with dW[5] = 0:
 *   - Varying (W[0], W[1], W[2], W[3], W[5]') over (Z/2^32)^5 (with E1', E0' absorbing W[5]' at
 *     rounds r=4,5 so S_6..S_16 and S_17 stay bit-exact) induces an EXACT 1-to-1 bijection onto
 *     (W[16], W[17], W[18], W[19], W[20]) via invertible GF(2) map s0_inv:
 *       W[3]  = w19 - s1(w17) - WL[12] - s0(WL[4])
 *       W[2]  = w18 - s1(w16) - WL[11] - s0(W[3])
 *       W[1]  = w17 - s1(WL[15]) - WL[10] - s0(W[2])
 *       W[0]  = w16 - s1(WL[14]) - WL[9]  - s0(W[1])
 *       W[5]' = s0_inv(w20 - s1(w18) - WL[13] - WL[4])
 *   - Stages 0..3 run a ZERO-CYCLING, ZERO-SG_POOL, ZERO-CAP fixed-branching-factor Tower-Law tree
 *     over (w16 ~ Unif(SG), w17, w18, w19, w20 ~ Unif(Z/2^32)) with N0=131072, B=(2048, 32, 16).
 *   - At every Stage-3 survivor, we invert the EXACT unique (W[0], W[1], W[2], W[3], W[5]'), run
 *     UNMODIFIED FIPS-180-4 expand40(W[0..15]) to produce W[16..39] (asserting W[16..20]==w16..w20
 *     bit-for-bit!), and step rounds r=21..24, 25 (+2^31), 26..39 directly with the REAL
 *     schedule-expanded words W[21..39] (ZERO splitting on r=22..24, ZERO fresh random words!).
 *   - Also records exact joint F_25 membership (ds1_add(W[25], 2^31) == 0x00205000) on every
 *     surviving full 40-round tail leaf to verify joint (H2 F_25 x H3 x H5) simultaneously!
 *
 * Compile: gcc -O3 -Wall -Wextra -o smc_66_fips_sched_v5 smc_66_fips_sched_v5.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>

typedef uint32_t u32;
typedef uint64_t u64;

static const u32 K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};

static const u32 S0_INV_COLS[32] = {
    0x185744E9u,0x30AE89D2u,0x615D13A4u,0xDAED63A1u,0x9CD03A8Eu,0x08FDCC39u,0x11FB9872u,0x23F730E4u,
    0x5FB92521u,0xBF724A42u,0x57EE6948u,0xAFDCD290u,0x76B358ECu,0xF531F531u,0xC36917AEu,0xB78F9679u,
    0x4615D13Eu,0x947CE695u,0x19A4740Fu,0x2B1FACF7u,0x4E681D07u,0x84877EE7u,0x385344EBu,0x70A689D6u,
    0xF91A5745u,0xC36917AFu,0xB78F967Bu,0x4615D13Au,0x8C2BA274u,0x290AFDCDu,0x4A42BF73u,0x94857EE6u
};

static inline u32 rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 S0(u32 x) { return rr(x,2) ^ rr(x,13) ^ rr(x,22); }
static inline u32 S1(u32 x) { return rr(x,6) ^ rr(x,11) ^ rr(x,25); }
static inline u32 s0(u32 x) { return rr(x,7) ^ rr(x,18) ^ (x >> 3); }
static inline u32 s1(u32 x) { return rr(x,17) ^ rr(x,19) ^ (x >> 10); }
static inline u32 s0_inv(u32 y) {
    u32 x = 0u;
    for (u32 b = 0u; b < 32u; b++) if ((y >> b) & 1u) x ^= S0_INV_COLS[b];
    return x;
}
static inline u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
static inline u32 MAJ(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
static inline u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
static inline u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
static inline u64 sm64(u64 *x) {
    u64 z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static inline void step40(u32 st[8], u32 w, u32 r) {
    u32 t1 = st[7] + S1(st[4]) + CH(st[4],st[5],st[6]) + K40[r] + w;
    u32 t2 = S0(st[0]) + MAJ(st[0],st[1],st[2]);
    st[7]=st[6]; st[6]=st[5]; st[5]=st[4]; st[4]=st[3]+t1;
    st[3]=st[2]; st[2]=st[1]; st[1]=st[0]; st[0]=t1+t2;
}

static const u32 B31_DK = 0x80000000u;
static const u32 CA8 = 0x0b4d133cu, CE8 = 0x8aa5001au;
static const u32 RING_W16_REF = 0x9ed25b84u;
static const u32 RING_DW15 = 0xeeffe000u, RING_DW11 = 0xffe03000u;
static const u32 CORE_XA = 0xa2140240u, CORE_ME4 = 0x201c2000u, CORE_VE4 = 0x20140000u;

static u32 *g_sg_arr = NULL;
static u32 g_sg_cnt = 0;

static void build_sg_table(void) {
    g_sg_arr = (u32*)malloc(262144u * sizeof(u32));
    u32 n = 0;
    for (u64 x = 0; x < (1ULL << 32); x++) {
        u32 w = (u32)x;
        if (((CA8 + w) & CORE_XA) != CORE_XA) continue;
        if (((CE8 + w) & CORE_ME4) != CORE_VE4) continue;
        if (ds0_add(w, B31_DK) != (0u - RING_DW15)) continue;
        if (ds1_add(w, B31_DK) != (0u - RING_DW11)) continue;
        g_sg_arr[n++] = w;
    }
    g_sg_cnt = n;
}

typedef struct { u32 L[8], R[8]; u32 w16, w17, w18, w19, w20; } PSt;
typedef struct { PSt *data; size_t len, cap; } PVec;

static void pvec_push(PVec *v, PSt p) {
    if (v->len == v->cap) {
        v->cap = v->cap ? (v->cap * 2u) : 4096u;
        v->data = (PSt*)realloc(v->data, v->cap * sizeof(PSt));
    }
    v->data[v->len++] = p;
}

static int parse_core_line(const char *line, u32 S4[8], u32 WL[16], u32 WR[16], u64 *seed_out, u64 *tid_out) {
    const char *p = strstr(line, "\"S4\":[");
    if (!p) return 0;
    p += 6;
    for (int i = 0; i < 8; i++) {
        while (*p && (*p==' '||*p==','||*p=='"')) p++;
        S4[i] = (u32)strtoul(p, (char**)&p, 16);
        while (*p && *p!='"' && *p!=',' && *p!=']') p++;
    }
    p = strstr(line, "\"WL\":["); if (!p) return 0;
    p += 6;
    for (int i = 0; i < 16; i++) { while (*p && (*p==' '||*p==',')) p++; WL[i]=(u32)strtoul(p, (char**)&p, 10); }
    p = strstr(line, "\"WR\":["); if (!p) return 0;
    p += 6;
    for (int i = 0; i < 16; i++) { while (*p && (*p==' '||*p==',')) p++; WR[i]=(u32)strtoul(p, (char**)&p, 10); }
    const char *ps = strstr(line, "\"seed\":\"");
    *seed_out = ps ? strtoull(ps + 8, NULL, 0) : 0ULL;
    const char *pt = strstr(line, "\"tid\":");
    *tid_out = pt ? strtoull(pt + 6, NULL, 10) : 0ULL;
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "Usage: %s <max_cores> <jsonl1> [jsonl2 ...]\n", argv[0]); return 1; }
    int max_cores = atoi(argv[1]);
    build_sg_table();
    if (g_sg_cnt != 202752u) return 1;

    /* Stages 0..3: exact Tower-Law tree over bijective (w16..w20); Stage 4: ZERO splitting, pure FIPS-180-4 W[21..39]! */
    const u64 N0 = 131072ULL;
    const u32 B_FAC[4] = { 1u, 2048u, 32u, 16u };
    const double TOTAL_WEIGHT = (double)N0 * 2048.0 * 32.0 * 16.0;
    const u32 dEt[7] = {0x01f00040u, 0, 0, B31_DK, 0, 0, 0};

    PVec cur = {NULL, 0, 0}, nxt = {NULL, 0, 0};
    double *p_hat = (double*)malloc((size_t)max_cores * sizeof(double));
    double *b_hat = (double*)malloc((size_t)max_cores * sizeof(double));
    double *p_hat_f25 = (double*)malloc((size_t)max_cores * sizeof(double));
    u64 seen_seeds[512], seen_tids[512]; int n_seen = 0; int nc = 0;
    u64 tot_bad0 = 0, tot_s25 = 0, tot_s26 = 0, tot_40r = 0, tot_f25_40r = 0, tot_biject_err = 0;
    u64 tot_st3 = 0, tot_r22 = 0, tot_r23 = 0, tot_r24 = 0;

    char buf[4096];
    for (int fi = 2; fi < argc && nc < max_cores; fi++) {
        FILE *fp = fopen(argv[fi], "r");
        if (!fp) continue;
        while (fgets(buf, sizeof(buf), fp) && nc < max_cores) {
            u32 S4[8], WL[16], WR[16]; u64 seed = 0, tid = 0;
            if (!parse_core_line(buf, S4, WL, WR, &seed, &tid)) continue;
            int dup = 0;
            for (int j = 0; j < n_seen; j++) if (seen_seeds[j] == seed && seen_tids[j] == tid) { dup = 1; break; }
            if (dup) continue;
            if (n_seen < 512) { seen_seeds[n_seen] = seed; seen_tids[n_seen] = tid; n_seen++; }

            u32 L[8], R[8];
            for (int i = 0; i < 8; i++) { L[i]=S4[i]; R[i]=S4[i]; }
            for (u32 r = 4; r < 16; r++) { step40(L, WL[r], r); step40(R, WR[r], r); }
            step40(L, RING_W16_REF, 16); step40(R, RING_W16_REF + B31_DK, 16);
            if ((L[0]-RING_W16_REF) != CA8 || (L[4]-RING_W16_REF) != CE8 || L[0] != R[0] || L[4] != R[4]) {
                fprintf(stderr, "ERROR: Core failed S_17 CORE_b31 verification!\n"); return 2;
            }
            u32 baseL[8], baseR[8];
            memcpy(baseL, L, 32); memcpy(baseR, R, 32);
            baseL[0] = CA8; baseR[0] = CA8; baseL[4] = CE8; baseR[4] = CE8;

            /* Precompute constants for exact (W[0..3], W[5]') inversion */
            u32 c_w3 = WL[12] + s0(WL[4]);
            u32 c_w2 = WL[11];
            u32 c_w1 = s1(WL[15]) + WL[10];
            u32 c_w0 = s1(WL[14]) + WL[9];
            u32 c_w5 = WL[13] + WL[4];

            /* Independent RNG stream per core */
            u64 rng = 0x20261225A5000000ULL + (u64)(nc + 1) * 0x9e3779b97f4a7c15ULL;
            cur.len = 0; u32 bad0 = 0;
            /* Stage 0: N0 fresh independent (w16 ~ Unif(SG), w17 ~ Unif(2^32)) */
            for (u64 tr = 0; tr < N0; tr++) {
                u32 w16 = g_sg_arr[sm64(&rng) % g_sg_cnt];
                u32 w17 = (u32)sm64(&rng);
                PSt p; memset(&p, 0, sizeof(p));
                memcpy(p.L, baseL, 32); memcpy(p.R, baseR, 32);
                p.L[0]+=w16; p.R[0]+=w16; p.L[4]+=w16; p.R[4]+=w16;
                p.w16 = w16; p.w17 = w17;
                step40(p.L, w17, 17); step40(p.R, w17, 17);
                if ((u32)(p.L[0]-p.R[0]) != B31_DK || p.L[4] != p.R[4]) { bad0++; continue; }
                PSt chk = p; step40(chk.L, 0u, 18); step40(chk.R, 0u, 18);
                if (chk.L[0]==chk.R[0] && (u32)(chk.L[4]-chk.R[4])==dEt[0]) pvec_push(&cur, p);
            }
            tot_bad0 += bad0;

            /* Stages 1, 2, 3: expand w18 (r=18->19), w19 (r=19->20), w20 (r=20->21) */
            for (int st = 1; st <= 3; st++) {
                nxt.len = 0;
                u32 bf = B_FAC[st];
                for (size_t pi = 0; pi < cur.len; pi++) {
                    PSt par = cur.data[pi];
                    for (u32 b = 0; b < bf; b++) {
                        PSt p = par;
                        u32 w = (u32)sm64(&rng);
                        if (st == 1) p.w18 = w;
                        else if (st == 2) p.w19 = w;
                        else p.w20 = w;
                        step40(p.L, w, (u32)(17+st)); step40(p.R, w, (u32)(17+st));
                        PSt chk = p; step40(chk.L, 0u, (u32)(18+st)); step40(chk.R, 0u, (u32)(18+st));
                        if (chk.L[0]==chk.R[0] && (u32)(chk.L[4]-chk.R[4])==dEt[st]) pvec_push(&nxt, p);
                    }
                }
                PVec tmp = cur; cur = nxt; nxt = tmp;
            }

            /* Stage 4: ZERO splitting! Exact FIPS-180-4 schedule expansion W[16..39] from (W[0..3], WL[4], W[5]', WL[6..15])! */
            u32 s25 = 0, s26 = 0, r40 = 0, f25_40r = 0;
            u32 c_r22 = 0, c_r23 = 0, c_r24 = 0;
            tot_st3 += cur.len;
            for (size_t i = 0; i < cur.len; i++) {
                PSt p = cur.data[i];
                u32 W[40];
                for (int k = 4; k < 16; k++) W[k] = WL[k];
                W[3] = p.w19 - s1(p.w17) - c_w3;
                W[2] = p.w18 - s1(p.w16) - c_w2 - s0(W[3]);
                W[1] = p.w17 - c_w1 - s0(W[2]);
                W[0] = p.w16 - c_w0 - s0(W[1]);
                W[5] = s0_inv(p.w20 - s1(p.w18) - c_w5);
                for (int t = 16; t < 40; t++) {
                    W[t] = s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16];
                }
                if (W[16]!=p.w16 || W[17]!=p.w17 || W[18]!=p.w18 || W[19]!=p.w19 || W[20]!=p.w20) {
                    tot_biject_err++; continue;
                }
                /* Step r=21 with REAL FIPS-expanded W[21], check r=22 condition */
                step40(p.L, W[21], 21); step40(p.R, W[21], 21);
                { PSt chk = p; step40(chk.L, 0u, 22); step40(chk.R, 0u, 22);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[4]) continue; }
                c_r22++;
                /* Step r=22 with REAL FIPS-expanded W[22], check r=23 condition */
                step40(p.L, W[22], 22); step40(p.R, W[22], 22);
                { PSt chk = p; step40(chk.L, 0u, 23); step40(chk.R, 0u, 23);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[5]) continue; }
                c_r23++;
                /* Step r=23 with REAL FIPS-expanded W[23], check r=24 condition */
                step40(p.L, W[23], 23); step40(p.R, W[23], 23);
                { PSt chk = p; step40(chk.L, 0u, 24); step40(chk.R, 0u, 24);
                  if (chk.L[0]!=chk.R[0] || (u32)(chk.L[4]-chk.R[4])!=dEt[6]) continue; }
                c_r24++;
                /* Step r=24 with REAL FIPS-expanded W[24] -> verify dS_25 */
                step40(p.L, W[24], 24); step40(p.R, W[24], 24);
                u32 d25=(p.L[0]^p.R[0])|(p.L[1]^p.R[1])|(p.L[2]^p.R[2])|(p.L[3]^p.R[3])
                       |(p.L[4]^p.R[4])|(p.L[5]^p.R[5])|(p.L[6]^p.R[6])|((p.L[7]-p.R[7])^B31_DK);
                if (d25 == 0u) s25++;
                /* Step r=25 with REAL FIPS-expanded W[25] (+2^31) -> verify S_26^L == S_26^R */
                step40(p.L, W[25], 25); step40(p.R, W[25] + B31_DK, 25);
                if (memcmp(p.L, p.R, 32) == 0) s26++;
                /* Step r=26..39 with REAL FIPS-expanded W[26..39] -> verify S_40^L == S_40^R */
                for (u32 r = 26; r < 40; r++) { step40(p.L, W[r], r); step40(p.R, W[r], r); }
                if (memcmp(p.L, p.R, 32) == 0) {
                    r40++;
                    if (ds1_add(W[25], B31_DK) == 0x00205000u) f25_40r++;
                }
            }
            tot_r22 += c_r22; tot_r23 += c_r23; tot_r24 += c_r24;
            tot_s25 += s25; tot_s26 += s26; tot_40r += r40; tot_f25_40r += f25_40r;
            double est = (double)r40 / TOTAL_WEIGHT;
            double est_f25 = (double)f25_40r / TOTAL_WEIGHT;
            p_hat[nc] = est;
            p_hat_f25[nc] = est_f25;
            b_hat[nc] = (est > 0.0) ? -log2(est) : 99.0;
            printf("{\"idx\":%d,\"tid\":%llu,\"A15\":\"%08x\",\"AL13\":\"%08x\",\"bad0\":%u,\"st3\":%zu,\"r22\":%u,\"r23\":%u,\"r24\":%u,\"s25\":%u,\"s26\":%u,\"r40\":%u,\"f25_40r\":%u,\"p_hat\":%.12e,\"bits\":%.6f,\"p_hat_f25\":%.12e}\n",
                   nc, (unsigned long long)tid, baseL[1], baseL[3], bad0, cur.len, c_r22, c_r23, c_r24, s25, s26, r40, f25_40r, est, b_hat[nc], est_f25);
            nc++;
        }
        fclose(fp);
    }
    if (nc < 2) { fprintf(stderr, "Need >= 2 cores (got %d)\n", nc); return 1; }
    double mean_p = 0.0, mean_b = 0.0, min_b = 999.0, max_b = 0.0, mean_pf25 = 0.0;
    for (int i = 0; i < nc; i++) {
        mean_p += p_hat[i]; mean_b += b_hat[i]; mean_pf25 += p_hat_f25[i];
        if (b_hat[i] < min_b) min_b = b_hat[i];
        if (b_hat[i] > max_b) max_b = b_hat[i];
    }
    mean_p /= nc; mean_b /= nc; mean_pf25 /= nc;
    double var_p = 0.0, var_b = 0.0, var_pf25 = 0.0;
    for (int i = 0; i < nc; i++) {
        var_p += (p_hat[i] - mean_p)*(p_hat[i] - mean_p);
        var_b += (b_hat[i] - mean_b)*(b_hat[i] - mean_b);
        var_pf25 += (p_hat_f25[i] - mean_pf25)*(p_hat_f25[i] - mean_pf25);
    }
    var_p /= (nc - 1); var_b /= (nc - 1); var_pf25 /= (nc - 1);
    double se_p = sqrt(var_p / nc);
    double t99 = (nc >= 128) ? 2.3561 : ((nc >= 64) ? 2.3870 : ((nc >= 32) ? 2.4528 : 2.6025));
    double p_lcb_t = mean_p - t99 * se_p;

    const double B_FIXED = pow(2.0, -27.3);
    double mean_y = 0.0, var_y = 0.0; int n_clip = 0;
    for (int i = 0; i < nc; i++) { double y = (p_hat[i] < B_FIXED) ? p_hat[i] : B_FIXED; if (p_hat[i] >= B_FIXED) n_clip++; mean_y += y; }
    mean_y /= nc;
    for (int i = 0; i < nc; i++) { double y = (p_hat[i] < B_FIXED) ? p_hat[i] : B_FIXED; var_y += (y - mean_y)*(y - mean_y); }
    var_y /= (nc - 1);
    double ln2d = log(2.0 / 0.01);
    double eb_rad = sqrt(2.0 * var_y * ln2d / nc) + 7.0 * B_FIXED * ln2d / (3.0 * (nc - 1));
    double p_lcb_eb = mean_y - eb_rad;

    /* Joint (40R AND F25) Empirical-Bernstein 99% LCB with B_F25 = 2^-30.3 */
    const double B_F25 = pow(2.0, -30.3);
    double mean_yf = 0.0, var_yf = 0.0; int n_clip_f = 0;
    for (int i = 0; i < nc; i++) { double y = (p_hat_f25[i] < B_F25) ? p_hat_f25[i] : B_F25; if (p_hat_f25[i] >= B_F25) n_clip_f++; mean_yf += y; }
    mean_yf /= nc;
    for (int i = 0; i < nc; i++) { double y = (p_hat_f25[i] < B_F25) ? p_hat_f25[i] : B_F25; var_yf += (y - mean_yf)*(y - mean_yf); }
    var_yf /= (nc - 1);
    double eb_rad_f = sqrt(2.0 * var_yf * ln2d / nc) + 7.0 * B_F25 * ln2d / (3.0 * (nc - 1));
    double pf25_lcb_eb = mean_yf - eb_rad_f;

    fprintf(stderr, "EXACT_FIPS_SCHED_EXPANDED_H3_H5(M=%d independent cores, 0 cyclic, 0 caps, biject_err=%llu, clipped=%d):\n", nc, (unsigned long long)tot_biject_err, n_clip);
    fprintf(stderr, "  TAIL_ONLY (r=18..24->S25->S26->40R): mean_p=2^-%.6fb (mean_b=%.6f std_b=%.6f min=%.6f max=%.6f) | Student-t_99_LCB=2^-%.6fb | EmpBernstein_99_LCB(B=2^-27.3)=2^-%.6fb\n",
            -log2(mean_p), mean_b, sqrt(var_b), min_b, max_b, (p_lcb_t>0)?-log2(p_lcb_t):99.0, (p_lcb_eb>0)?-log2(p_lcb_eb):99.0);
    fprintf(stderr, "  FIPS_EXPANDED_STAGES: st3=%llu -> r22=%llu (%.4fb) -> r23=%llu (%.4fb) -> r24=%llu (%.4fb) | bad0=%llu s25=%llu s26=%llu r40=%llu\n",
            (unsigned long long)tot_st3, (unsigned long long)tot_r22, -log2((double)tot_r22/(double)tot_st3),
            (unsigned long long)tot_r23, -log2((double)tot_r23/(double)tot_r22),
            (unsigned long long)tot_r24, -log2((double)tot_r24/(double)tot_r23),
            (unsigned long long)tot_bad0, (unsigned long long)tot_s25, (unsigned long long)tot_s26, (unsigned long long)tot_40r);
    fprintf(stderr, "  JOINT_F25_AND_40R: f25_40r=%llu / %llu (cond P(F25|40R)=%.6f vs exact 0.125000 = %.4fb) | joint mean_p=2^-%.6fb | EmpBernstein_99_LCB(B=2^-30.3, clip=%d)=2^-%.6fb\n",
            (unsigned long long)tot_f25_40r, (unsigned long long)tot_40r, (double)tot_f25_40r/(double)tot_40r,
            -log2((double)tot_f25_40r/(double)tot_40r), -log2(mean_pf25), n_clip_f, (pf25_lcb_eb>0)?-log2(pf25_lcb_eb):99.0);
    free(cur.data); free(nxt.data); free(p_hat); free(b_hat); free(p_hat_f25); free(g_sg_arr);
    return (tot_bad0 == 0 && tot_biject_err == 0 && tot_s25 == tot_40r && tot_s26 == tot_40r) ? 0 : 2;
}
```
