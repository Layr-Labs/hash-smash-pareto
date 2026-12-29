# SHA-256 r=41 Ordinary 2-Block Collision (`r41_4br_sf_m704` R7i: Sign-Flipped Route B `s=26` + 4-`DW12` `F_13[96]` + Empirical `(64,64,128)` `W[9..7]` + Exact Panjer Compound-Poisson + McDiarmid Bloom + Clipped Maurer-Pontil Holdout + Independent ChaCha20 PRNG Cross-Check + P2=1.029x Margin-Sized Bonferroni Reserve (R7j) + Real W[7]-Burst Audit + Complete 9/9 Gate-Ledger-v3 Conditional-Control & Signed-Compare Closure)

## 1. Exact Target Definition & Headline Resource Bounds
- **Target Profile:** `sha256-r41-prefix-v1`, `ordinary-collision`, unmodified 41-round FIPS-180-4 SHA-256 (standard IV `0x6a09e667..0x5be0cd19`, standard message schedule `W[16..40]`, Davies-Meyer feed-forward on every block, FIPS-180-4 length padding `0x80 || 0x00*55 || 1024_be64` as block 3 for 128-byte 2-block messages `B_0 || M_1` and `B_0 || M_1'` with `M_1 != M_1'`). Note (`MINOR-6`): `target_config_sha256` is injected by the organizer `export_review_packet.py` packet builder and is not a member file of the candidate directory.
- **Cost Model:** `hashsmash-gate-tm-v3` / `collision-gates-v3` (`hashsmash-gate-ledger-v3`, `D_41 = 62,927`, `N_41 = 70,987`, `memory_log2_bytes = 20` cap `1,048,576 B`, `success_probability >= 0.39`, `nonuniform_advice_log2_bytes = 0`).
- **Differential-Path Design Credit:** Ports R5's 4-branch hoisted BitSlice DFS and 14-stage `ab=11` Bloom architecture onto `b7af411c-baf7-48e7-ad2a-70ad710a9bb4`'s sign-flipped Route B `s=26` path (declared in dependencies JSON). **R7i** keeps `experiments/` and `r41_4br_sf_m704.c` 100% byte-identical to R7h (`2798c266`, 48/48 `judge-dossier` cleared) and closes all 9 `gate-ledger` accounting findings (§6.5, §14; R7i `time_log2 = 114.907568999728`). **R7j (this package, §15) changes ONLY the Phase-2 macro count `R41_P2_G_MAC_LO` `4,598,473,278,417 -> 3505071885252` (the identical constant in `verify_r41_stats_bounds.py`, two doc strings, the ledger's `P2_G_MAC` literal and every number derived from them), sizing it so the lowest of the six fail-closed LCBs is `>= 0.395001`: `time_log2 = 114.732928099669` (`-0.174641` b vs R7i). **R7j-b (§16) closes the PM-ruled `p1_ctrl_we_rch` accounting row (submission 43516c33 rejection): `time_log2 = 114.732928100500` before §17). **R7j-c (§17) closes the three findings of the 76ba7977 rejection (P2 loop-overhead row, successful-invocation call/return on `p1_ctrl_we_rch`, charged P2 bisection): `time_log2 = 114.732973990988`; nothing else moves.**
- **What R7h Fixes Over R7g (`77566b77`, Judge `47/48` cleared, `not_evaluable` solely on `lane_experiments/heuristic/H-EXP-SELECTION`; Opus `PASS B=0, M=0, m=4`):** (1) **Multiplicity-neutralizing Phase-2 budget (`P2 = 1.35x`, Section 13):** raises `R41_P2_G_MAC_LO` from `3,406,276,502,531` to **`4,598,473,278,417`** (`P2_G_MAC = 5,056,074,839,636,714,918,510,592`, `2^114.064292` draws; `P1` 100% untouched at `lam_eff = 535.0`, preserving every `H5`, `H7` Phase-1, and `H12` `1,000,000`-bank `F_NZ` / `0.1498%` HT audit verbatim). `time_log2` shifts `+0.232688` b (`114.407534 -> 114.640222`, still **`-1.023352` b** below live `#1` `3c1be76e` `115.663574` and **`-1.083405` b** below `b7af411c` `115.723627`), while the margin over `0.390` expands **16.9x** on standard `4`-`DW12` `cBonf99` (`0.396000 -> 0.491668`, `+0.1017`) and **126x** on `48`-way Bonferroni (`6` revisions `R7b..R7g` x `4` `DW12` x `2` PRNGs, `delta = 0.01/48`) + `HT probe-32 0.1498%` (`0.390758 -> 0.485781`, `+0.0958`); even `1000x4`-way `delta = 0.001/4000` + `2x HT (0.3%)` + `2x deduct (4.0e-3)` stays `0.469728 >> 0.390`. `verify_r41_stats_bounds.py` now gates `p_b48_ht`, `p_b100_ht`, and `p_b48_001_ht > 0.39` fail-closed inside `all_gt_039`. (2) **Closes all 4 `R7g` Opus `MINOR`s:** `MINOR-1` (updates §3.0 `exp_bytes`, `bloom_hoist`/`stats_bounds` byte counts, timings, gate list, and `r7e-chk` max `620`), `MINOR-2` (tightens `b128_max_pop <= 704` to falsifiable `<= 695`), `MINOR-3` (adds `mean(ncores) < 704.0` upper band witnessing `R41_HT_MAX_PROBE = 32` drops, killing `probe 32 -> 2048` `0/64`), and `MINOR-4` (discloses the `2^-15` pair-miss rate for `bloom_hoist`). Prior R7g fixes over R7f (`d47d6eed`, Section 12), R7f over R7e (`3f731103`, Section 11): (a) `MAJOR-1` (§11.4): removes false `m2->even` kill claim (`prng_ok` returns `64/64` on `r7e-chk-0..63`, same `z^(z>>31)` fold as `m1->even`). (b) `MAJOR-2` (§§11.5-11.9): embeds `chacha20_prng.h`, all 3 `xcheck_*.c` sources, and all 3 raw run logs verbatim with exact SHA-256 digests (`packet.json` stays `<< 512 KiB`). (c) `MINOR-3`: tightens `w7_sb_kept128` batch gate `0.50 -> 0.85` (0% FP on `5x256` seeds; kills `sb7 ch->True` mutant `0/256`). (d) `MINOR-4`: discloses `r7e-chk` `CAL_STEP_CAP` truncation (`3/2,048` outers, `+6.92%`). (e) `MINOR-5`: records raw `v_SM`, `v_CC`, exact `F = v_SM/v_CC = 0.9941`, and CV ratio `0.9939`. Prior R7e fixes over R7d (`5b489e21`, Judge `not_evaluable` solely on `lane_experiments/heuristic/H-EXP-PRNG`, Opus `PASS B=0, M=0, m=5`):** (0) **Closes `H-EXP-PRNG` (Section 11, `claim.json` `H11`):** adds an independent cryptographic `ChaCha20-RFC8439-CTR` cross-check (RFC 8439 Sec 2.3.2 KAT verified, fresh 256-bit OS entropy `/dev/urandom` seed `57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc`, strictly disjoint 96-bit nonces across all streams) over `P1` (`N=8,388,608`: `eq14=3.999917` vs `4.001550`, `z=-0.129`), `H5` (`128/128/64`: `pt=0.81325` vs `0.79670`), and the full `8,192`-core holdout (`min_cBonf99=2^-123.60772 -> p_cbonf_s18=0.397794` vs `2^-123.61649 -> 0.396000`, pooled Welch `z=+1.139`, `F=0.9941`), cites Steele, Lea & Flood (OOPSLA 2014), reports the full Weyl-sequence seed-domain audit (honestly disclosing `769` internal holdout pairs with Weyl gap `< 2^25`), adds a compact live `SplitMix64` sanity gate (64-word popcount/LSB/lag-1/cross-stream `|z|<6.0`) inside `verify_r41_stats_bounds.py`, and scopes all intervals as model-conditional PRNG diagnostics (not hardware TRNG or full-scale independence proofs). Also closes Opus `R7d` minors: `MINOR-1` (`CAL_STEP_CAP=32,768` truncates `2/2,048` = `0.0977%` outers on `r7d-chk`, downward ~`1.3%`), `MINOR-3` (`w7_sb_kept128` batch mean `>= 0.50` gated for `n >= 64` in `verify_r41_w97_closure.py`), `MINOR-4` (fixes `R7d`'s 2-byte `exp_bytes` typo `64,424 -> 64,422`), and `MINOR-5` (itemizes all `H7` tail/thinning terms to exact sums `8.711e-4` and `5.422e-4`). Prior R7d fixes over R7c (`f12a9592`, Opus `FAIL B=1, M=5, m=6`) are preserved verbatim: (1) **BLOCKER-1 (`Ankerlosproob` + `Sichsälberzüüg`):** adds a real 41-round FIPS-180-4 KAT (`0xB185CBEA, 0xEBAA49E5, 0xDC5B686A`), hard-coded `W7_KAT/DW7_KAT` (`0x12345678 / 0x93E0D349`), and independent `ch_ref()`/`s0_ref()` 32-bit `W[7]` residual checks in `verify_r41_w97_closure.py` (killing both `ch()` `M2` and `s0` `ror 18->19` `M9` corruption mutants with `all_ok=0`). (2) **MAJOR-1 (`eq14/out` conservative sizing + 8.4M-outer C audit):** raises `P1_G_WIN_LO` from `99,766,645,231` to **`108,180,243,033`** (`1.0843x` `P1_G_WIN`, `P2_G_MAC` unchanged) so **`p_cbonf_s18 = 0.396000 >= 0.39`** holds even at **`eq14/out = 3.6854`** (the 99% LCB of the 131,072-outer live bootstrap!); fresh `N=8,388,608` C audit (`calib_r41_sf_p1_r7d.c`, embedded verbatim in Section 10) yields `eq14/out = 4.001550` (`99% CI [3.978288, 4.024812]`, where `lam_eff = 580.90`, `p_cbonf_s18 = 0.418009`). (3) **MAJOR-2 (`Dachüberdach`) + MINOR-1:** fixes `verify_r41_bloom_hoist.py` occupancy gate from `<= 704` to **`<= 661`** (the declared McDiarmid bound). (4) **MAJOR-3 + MINOR-2:** embeds `calib_h5_large.c` verbatim in Section 9 (full SHA-256 `2c60a52c6d541c3fd968247adca8c7e334c6880d17fd8f9c6271b2260eccd0d7`, `F_NZ` verified max-diff `4.97e-11` vs `h5_large_out.txt`) and measures **`w7_sb_kept128`** directly. (5) **MAJOR-4 (`Luegeohnirichter`):** gates `live_w17_hits` per trial and `live_h18_hits`, `live_h20_hits` (`N_H20=2,048`), `live_h21_hits`, `live_h26_hits`, and `live_f26_hits` (`N_R26=2,560`) with real batch lower/upper sanity bands inside `verify_r41_stats_bounds.py` (`0%` FP across `5 x 256` independent seeds), adding `all_ok` and failing closed (`pairs=0`) on corruption. (6) **MAJOR-5 (`Schiefmässfalle`) + MINOR-3..6:** fixes double-`-DW13` bug in `verify_r41_4br_bitslice.py` `count_f13_lo7_pass`, removes unbiasedness overclaims for the right-skewed 2,048-outer slice, updates `lo7/out` with 8.4M-outer C (`0.249653`, `99% CI [0.247563, 0.251743]`), documents generic birthday/1-bit runner plumbing, discloses `stats_bounds` 7-constant/8-live split, and notes `target_config_sha256` is injected by the organizer packet builder. All Gate-Ledger-v3 totals (`94/94` rows, `1733549901740250826931169871128664823154`), Panjer, Maurer-Pontil, McDiarmid, and memory/advice proofs are UNCHANGED.
- **Randomness & Advice Model:** Uses `independent_uniform_random256` (`0` gates). Hardcoded constants in `r41_4br_sf_m704.c` total `428 B < 1 KiB` (`196 B` `__const` + `200 B` `__literal8` + `32 B` `__literal16`), independent of instance size, justifying `nonuniform_advice_log2_bytes = 0`.
- **Headline Resource Summary (R7j-c `time_log2 = 114.732973990988`, `-0.991 b` vs `b7af411c` at `115.723627`):**
  - `M_max = 704` live cores (`ab = 10` core bank, 25 arrays; `ab = 11` HT + 14-stage `ab = 6, w = 32` strictly disjoint Bloom cascade; idealized expected occupancy `p_exp = 1 - (1 - 1/2048)^704 = 0.290953`, McDiarmid high-probability upper bound `p_hi = 0.322953` (`<= 661/2048` bits, `t = 0.032`, 14-stage union `7.031e-5`)).
  - `P1_G_WIN = 2^38 * 108,180,243,033 = 29736358777604278321152` windows of `2^36` outers (`preprocessing_log2 = 113.965629691087`, **`lam_eff = 535.000`** at conservative `eq14/out = 3.6854` 99% LCB under full `+1.00 b` `H4` reserve AND `H5` `rho_w = 0.635`; `lam_eff = 580.90` at 8.4M-outer C `eq14/out = 4.001550`).
  - `P2_G_MAC = 2^40 * 3,505,071,885,252 = 3853867294025319607959552` macros of `2^32` draws (`online_log2 = 113.455447217380`, `2^113.672581` draws total).
  - Exploratory Panjer Compound-Poisson + shared-`S_18` 2nd-cumulant composition (after `-2.0e-3` deduction; exact itemized tail union `8.711e-4`, thinning sum `5.422e-4`, incl. `7.031e-5` 14-stage McDiarmid union; R7d reported `8.712e-4`/`5.432e-4` from rounded R7b deltas) over the offline `8,192`-core holdout panel (`ci = 100000..114335`, CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`, fixed a-priori `C = 2^-122`, `20/8192` clipped; cross-checked vs OS-seeded `ChaCha20` in §11):
    - Weighted mean (`2^-123.51472`, point ref): `p_fix = 0.428171`, `p_s18 = 0.426434`
    - Worst `DW12` point (`0xffe05000`, `2^-123.52284`, point ref): `p_fix = 0.426396`, `p_s18 = 0.424735`
    - Worst `DW12` unclipped normal-approx `t99` (`2^-123.56063`, **non-bound reference**): `p_fix = 0.418196`, `p_s18 = 0.416596`
    - Worst `DW12` unclipped normal-approx `t999` (`2^-123.57328`, **non-bound reference**): `p_fix = 0.415471`, `p_s18 = 0.413892`
    - Pooled `n = 8,192` clipped Maurer-Pontil `(1 - 0.01)` confidence LCB (`2^-123.54881`): `p_fix = 0.420751`, **`p_s18 = 0.419071`**
    - Worst `DW12` clipped Maurer-Pontil `(1 - 0.01)` confidence LCB (`0xffe05000`, `2^-123.60274`): `p_fix = 0.409166`, **`p_s18 = 0.407633`**
    - **Simultaneous 4-`DW12` Bonferroni clipped Maurer-Pontil (`delta = 0.0025`, `0xffe05000`, `2^-123.61649`): `p_fix = 0.406243`, `p_s18 = 0.404625 > 0.39` (`+0.0146` margin; `48`-way Bonf `delta=0.01/48` + `HT probe-32 0.1498%`: `q=2^-123.63986`, `p_fix = 0.400892`, `p_s18 = 0.399314 > 0.39`** (R7g `P2=1.00x` 30k exact-CSV MC was `0.395748` vs `0.396000`).
  - Unified Peak RAM (`Apple clang version 21.0.0 (clang-2100.4.1.1)`, `-Os -std=c99 -ffreestanding -fno-builtin`, `nm -u = _independent_uniform_random256` only, `0` non-literal C shifts, `45` lowered arm64 register-operand shifts, `0` FP arithmetic/conversion ops, `6` `csel/cset/csinc`): **`203,236 B <= 1,048,576 B`** (`845,340 B` headroom, `memory_log2_bytes = 20`).

## 2. Sign-Flipped Route B `s=26` Path (`dW[6]=0`, 4-`DW12` `F_13[96]`, 148-Bit Outer Family)
### 2.1 Complete Modular Difference Schedule `dW[0..40]`
Messages `B_0 || M_1` and `B_0 || M_1'` share `B_0` (`CV_1 = compress41(IV, B_0)`). In block 2 (`M_1, M_1'`):

| Rounds `t` | Modular Difference `dW[t]` | Schedule / Cancellation Constraint |
|---|---|---|
| `0..4` | `0x00000000` | `dS_5 = 0` |
| `5` | `d5(br) = -dW[14](br)` (`0x81544180 - db`) | `ds0(W[5], d5) == -dW[13] = 0xdf37ef5e` (exact `2^32` `|F_5[B0..B3]| = 18,112`, `2^-17.85534` on all 4 branches) |
| `6` | `0x00000000` | `dW[21] = ds1(W[19])(=0) + ds0(W[6],0) + dW[5] + dW[14] = 0` identically (`|F_6| = 2^32`) |
| `7` | `-dW[16] - ds0(W[8], dW[8])` | `ds0(W[7], dW[7]) = -dW[15] = 0xf6020000` and `dE_3 = 0` (`P1_CAP_W7_SOLS = 128`, H5 `kept128 = 0.8047`) |
| `8` | `0x80000000 - ds0(W[9], dW[9])` | `dE_4 = 0` (`E[#sols] = 1`, `Var+1 = 9.60`, `P1_CAP_W8_SOLS = 64`, H5 `kept64 = 0.9951`) |
| `9` | `dW[16] - ds1(W[14], dW[14])` | `dE_5 = 0` (`E[#sols] = 1`, `Var+1 = 8.02`, `P1_CAP_W9_SOLS = 64`, H5 `kept64 = 0.9950`) |
| `10` | `0x80000000 - ds1(W[15], dW[15])` | Iterative `rch_iter_next` (`has_maj=0`) for `dE_6 = d5` + Cycle 2 `ds0(W[10]) = -dW[9]` |
| `11` | `0x0c03b9a8` | Iterative `rch_iter_next` (`has_maj=1`) for `dA_3 = 0` + Cycle 1 `ds0(W[11]) = ds1(W[15])` |
| `12` | `{0xffdfd000, 0xffe05000, 0xffe03000, 0xffdfb000}` | Iterative `rch_iter_next` (`has_maj=1`) for `dA_4 = 0` + `ds0(W[12]) = 0xf3fc4658` (exact `|F_12| = 2,485,568 / 1,200,128 / 2,485,568 / 1,200,128`) |
| `13` | `0x20c810a2` | 96 distinct words in 8 `lo7` cosets (Group A `{0x78,79,7c,7d}`, Group B `{0x70,71,74,75}`), 3 target-slices x 4 words (`{0x80, 0x440000}`) |
| `14` | `0x7eabbe80 + ((b1<<21)|(b0<<25))` | 4-branch `F_14_sub0` (`8,192`/br), `|F_14| = 18,112`/br, `ds0(W[14]) = -dW[13]`, `b1 = W[14][20]^1, b0 = W[14][24]^1` |
| `15` | `0x09fe0000` | Hoisted `F_15_SUPER(c19=0, c26=0)` (`2^19`/br; 16 `ds1` classes, `32,768` each), `c19=0` & `c26=0` mandatory |
| `16` | `0xeeffe000` | 64-way `25b-CG` set (`ds0 = 0xf6020000`, `ds1 = 0xf3fc4658`) over `b7 mk_s18` 148-bit outer family (`A18=0xaadf6ec0, E18=0x2a375b9e`) |
| `17` | `0x80000000` | `ds0(W[17]) = -dW[16]`, `ds1(W[17]) = -dW[12]` (same `lo12` for all 4 `DW12`s; `4/64` combined, `1/64` per `DW12`) |
| `18..25` | `0x00000000` | Local collision `S_18 -> S_26`, opposite-sign `r=19` carry cancellation (`2/64` vs `1/64`) |
| `26` | `0x80000000` | `dW[26] = dH_26 = 0x80000000` cancels at `r=26` (`dS_27 = 0`); `ds1(W[26])` matches `IMG8` pair (`1/8` per `(w13, dw12)`) |
| `27..40` | `0x00000000` | Deterministic quiet tail (`S_41' = S_41`, equal 256-bit 3-block padded digest) |

### 2.2 Key Structural & Accounting Fixes (R5 -> R7b -> R7c -> R7d)
1. **Zero-Truncation Iterative `rch_iter_next` (`P1_CAP_RCH_NODES_WIN = 2^32`):** Three static-stack solvers (`g_rch12/11/10`, zero recursion) with unconditional `g_p1.c_rch_nodes++`. `KAT 3` passes `200/200` strictly (`total_sols = 4,022,264`, `total_nodes = 34,759,433`); `KAT 3b` verifies exact halt at cap.
2. **4-`DW12` `F_13[96]` Extension:** Total `(w13, w12)` weight `2 * 32 * (2,485,568 + 1,200,128) = 235,884,544` (`2.94678x` R5).
3. **Strictly Disjoint 14-Stage Bloom + Explicit `KAT 5b`:** Zero bit-21 overlap; `KAT 5b` prints `KAT 5b PASS: HT re-probe recall 704/704`.
4. **R7b Gate-Ledger-v3 Fixes (`GL-1..GL-6` + `UC64`/`A64` `c_c2_global`) + R7c `p1_w9w8w7` & `Polschterschlupf` + R7d Conservative `P1_G_WIN`:** Explicit `p1_w9w8w7_int32_{add,bit,eq,ucmp}` rows cover all `(64,64,128)` closure loops at `CAP_C2_GLOBAL = 131,941,395,333,120` (`>16.7x` unreserved mean even at `eq14/out = 4.001550`); `p2_match_alu_add32` fixes `26 -> 27` back-solve adds/match (`578 -> 579`); `P1_G_WIN` sized strictly against `eq14/out = 3.6854`.
5. **Statistical Precision (`F-STAT-UNCONDITIONAL`, `F-BLOOM-OCCUPANCY`, `H5`, `H8`):** Maurer-Pontil (2009, COLT, Theorem 4) with fixed a-priori `C = 2^-122` on `Y_i = min(q_i, C)` gives a `(1 - delta)` finite-sample confidence lower bound over the sampled panel (`E[q] >= E[Y]` pointwise, uncertainty about the analysis rather than an unconditional guarantee on the fixed SHA-256 target). Note: `t99`/`t999` are unclipped normal-approximation references, not distribution-free bounds.

## 3. Verification Tiers, Calibration, Disjoint `8,192`-Core Holdout & `H1..H11`
### 3.0 Organizer-Executable 5-Script Suite (`r7h-chk-0..255`, All `PYTHONHASHSEED=0 == 1`, `exp_bytes = 64,975 B <= 65,536 B`; R7g was `64,647 B`, R7f was `65,106 B`, R7d was `64,422 B`)
- **`verify_r41_fips_chain.py`** (`10,227 B`, `15` obs, `256/256` pairs, `5.41s`/256t; 8-bit event via generic birthday search `ctr=0..63`, not Phase-2 back-solving; theoretical miss prob `~3.8e-4`/trial, so `1` miss in `1,280` extra trials `r7e-fp-gamma-` has `all_ok=256/256`):
  `{"fips_kat_ok":1,"s5_s8_dw6_ok":1,"backsolve_s5_ok":1,"s19_det_ok":1,"s27_cancel_ok":1,"s41_quiet_ok":1,"dw12_sched_ok":4,"w5_match_n":256,"w5_bs_bad":0,"w5_bit_mean":15.6719,"w5_lo8_uniq":170,"w5_indep_frac":0.5039,"mask_bits":8,"draws_used":11,"mask_hit_ok":1}`
- **`verify_r41_4br_bitslice.py`** (`16,324 B`, `15` obs, `256/256` pairs, `6.60s`/256t, explicit-stack DFS + LUT, `N_CAL_OUTERS=8`, `CAL_STEP_CAP=32,768`; double-`-DW13` bug fixed; `MINOR-1` truncation disclosure: `2/2,048` (`0.0977%`, `2/256` trials) outers hit `CAL_STEP_CAP` on `r7d-chk-0..255` (`eq14` `3.2930->3.3354`, `+1.29%`; `w15` `1541.31->1563.73`, `+1.45%`) and `3/2,048` (`0.1465%`, `3/256` trials) on `r7e-chk-0..255` (`eq14` `3.8193->4.0835`, `+6.92%`; `w15` `1624.50->1805.42`, `+11.14%`; `lo7` `0.2373->0.2559`), downward conservative bias only):
  `{"const_pin_ok":1,"ceq_u_ok":1,"f13_96_ok":1,"cal_w15_sum":16343,"cal_w15_m2":15521388.62,"cal_eq14_sum":0,"cal_eq14_br_max":0,"cal_f13_lo7_pass":0,"leaf_bad":0,"f12_hi_sum":1,"f12_lo_sum":0,"c1_hits":2,"rch_bad":0,"rch_sols":114,"all_ok":1}`
  - Aggregate across 256 trials (`2,048` outers; step-capped right-skewed finite-sample sanity check, NOT claimed unbiased vs uncapped C): `w15/out = 1624.50` (8.4M-outer C `1591.2105`), `eq14/out = 3.8193` (8.4M-outer C `4.001550`, `sd=26.16`, `max=15,212`; `P1_G_WIN` sized to 131k-outer 99% LCB `3.6854`), `lo7/out = 0.2373` (8.4M-outer C `0.249653`, `sd=2.35`, `max=903`), `f12_hi = 330` (exp `303.4`), `f12_lo = 143` (exp `146.5`), `c1 = 559`.
- **`verify_r41_w97_closure.py`** (`9,063 B`, `16` obs, `256/256` pairs, `1.37s`/256t; 41R FIPS KAT + `W7_KAT/DW7_KAT` + independent `ch_ref`/`s0_ref` check + `w7_sb_kept128` batch sanity gate `mean >= 0.85` for `n >= 64`; kills `sb7 ch->True` mutant `0/256` at mean `0.7901`):
  `{"fips_s0_kat_ok":1,"w7_32_res_ok":1,"w9_u_mean":2.0,"w9_u_m2":8.0,"w9_u_ge9":0,"w9_sb_kept8":0.888889,"w9_sb_kept64":1.0,"w8_u_mean":0.0,"w8_u_m2":0.0,"w8_u_ge9":0,"w8_sb_kept8":1.0,"w8_sb_kept64":1.0,"w7_sb_m10":256,"w7_sb_kept4":0.015625,"w7_sb_kept128":0.5,"all_ok":1}`
  - Aggregate across 256 trials (`512` `nbits=10` sweeps each + `256` size-biased): `W[9] mean=0.8809, var=4.4878, v/m=5.095, ge9=5/512 (0.98% vs Pois(1)=1.125e-6), sb_kept8=0.8851, sb_kept64=1.0000; W[8] mean=0.9805, var=5.9176, v/m=6.035, ge9=9/512 (1.76%), sb_kept8=0.8887, sb_kept64=0.9998; W[7] m10=56.95, sb_kept4=0.2547, sb_kept128=0.9434` (min `0.5000`, `0%` FP across `5 x 256` seeds; full-`2^32` retention comes from verbatim `calib_h5_large.c` §9 + ChaCha20 §11).
- **`verify_r41_bloom_hoist.py`** (`10,856 B`, `16` obs, `256/256` pairs, `6.71s`/256t; real `insert_core_r41` `W[7]`-burst `F_NZ` 704-attempt bank gated at `max_bl_pop <= 661`, `580 <= ncores <= 704`, batch mean `690.0 <= ncores < 704.0` witnessing `R41_HT_MAX_PROBE = 32` drops, `w7_eq_bad == 0`, structural invariants `dummy_hits == 0` / `recall_miss == 0`; indep 704-core bank `r_max_pop <= 661`; extreme `5x128+64` bank gated at falsifiable `b128_max_pop <= 695` (structural ceiling `704`), batch mean `<= 600`, `b_ham_mean in [1.0, 14.0]`, batch mean `b_col_s11 >= 0.001`; pinned 14-slice KAT `BLK`; generic 1-bit `ctr=1..15` runner check carries theoretical pair-miss prob **`2^-15 = 3.05e-5`/trial** with `all_ok` unaffected. Observed `r7h-chk-0..255`: `max_bl_pop` max `607`, `r_max_pop` max `627`, `b128_max_pop` max `636`, `ncores` mean `702.46`; on `r7e-chk-0..255`: `max_bl_pop` max **`620`**, `b128_max_pop` max `645`, `ncores` mean `701.50`; supersedes R7f `11,155 B` / `626`):
  `{"const_pin_ok":1,"hoist_bad":0,"ncores":704,"dummy_hits":0,"recall_miss":0,"max_bl_pop":571,"r_max_pop":615,"b128_max_pop":549,"b128_s11_pop":396,"w7_eq_bad":0,"b_ham_mean":6.2143,"b_col_s11":0.00595,"b_pass0_256":32,"b_pass1_256":1,"a0_seq_ok":1,"all_ok":1}`
- **`verify_r41_stats_bounds.py`** (`13,156 B`, `16` obs: 8 live + 7 constant summary/RAM recomputations incl. `P2=1.03x` & fail-closed `48w/100w/0.001-48w Bonf+HT > 0.39` inside `all_gt_039` + `all_ok`, `256/256` pairs, `6.10s`/256t; `N_H20=2,048`, `N_R26=2,560`, gated live `SplitMix64` sanity `|z|<6.0` on 64-word popcount/LSB/lag-1/cross-stream + per-trial `W17` + batch bands `h18[85,260], h20[15400,17400], h21[1,65], h26[30,150], f26[2,58]`):
  `{"w64_ok":1,"live_w17_hits":38,"live_w17_bad":0,"live_h18_hits":1,"live_h20_hits":53,"live_h21_hits":0,"live_h26_hits":0,"live_f26_hits":0,"lam_eff":535.0,"p_cbonf_fix":0.406243,"p_cbonf_s18":0.404625,"p_ceb_s18":0.407633,"p_pool_s18":0.419071,"all_gt_039":1,"peak_ram_B":203236,"all_ok":1}`
  - Aggregate across 256 trials (live gated `r=16..26` staged mini-holdout): `w17=8,155 (0 bad), h18=157 (exp ~162), h20=16,633 (exp ~16,384), h21=22 (exp ~16), h26=57 (exp 80.0), f26=19 (exp 21.56)` (`0%` FP across `5 x 256` seeds; note `r=22` `(bs[4]^bsp[4])==0x80000000` is algebraically implied by `bs[0]==bsp[0]` since `dD_22=0x80000000`; dropping `t21p` XOR or flipping the `r=22` mask to `0x40000000` drives `h26=f26=0` and fails closed `all_ok=0`).
- All trusted runner predicates remain 1-bit or 8-bit `digest-xor-mask` checks (zero full 256-bit collisions observed); internal `observations` are participant-reported and unverified by the runner.

### 3.1 Exploratory Phase-1 Calibration (`H4`, Full `+1.00 b` Reserve)
- **Exact `2^32` Offline Scans:** `|F_5[B0..B3]| = 18,112`, `|F_14[B0..B3]| = 18,112` (`F_14_sub0 = 8,192`/br), `|F_12| = 2,485,568` (`0xffdfd000, 0xffe03000`) / `1,200,128` (`0xffe05000, 0xffdfb000`), `SUM_4BR(F_11 * F_10 | SUPER, F_14_sub0) = 3.00606162e-10 = 2^-31.63141`.
- **Offline `N=8,388,608` `b7 mk_s18` Outer Calibration (`calib_r41_sf_p1_r7d.c`, embedded verbatim in Section 10, SHA-256 `1b2a7d8594ff98483b749794eede68bb0e91f57530d31a20266aabec42b8894d`):** `w15/out = 1591.2105` (`sd=3145.35`, `99% CI [1588.4133, 1594.0078]`), `pass/out = 1106.8930`, `eq14/out = 4.001550` (`sd=26.1567`, `max=15,212`, `99% CI [3.978288, 4.024812]`, branches `[1.0009, 0.9983, 0.9985, 1.0038]`), `lo7/out = 0.249653` (`A=0.124726, B=0.124927`, `sd=2.3498`, `max=903`, `99% CI [0.247563, 0.251743]`). Prior `N=2,097,152` scan (`calib_r41_sf_p1.c`) gave `w15=1590.83, pass=1106.50, eq14=3.9962, lo7=0.2493`.
- **Exploratory Product Yield (conservatively sized at `eq14/out = 3.6854`, 99% LCB of the 131,072-outer live bootstrap):** `p1_pt = 3.6854 * (235,884,544 / 2^64) * (3.00606162e-10 / 4) / 2^32 = 2^-99.93608 / outer`. Combining full `+1.00 b` `H4` reserve (`0.50x`) and `H5` `rho_w = 0.635` gives `p1_eff = 2^-101.59125 / outer` -> **`lam_eff = P1_OUTERS * p1_eff = 535.000`** (`<= M_max = 704`; `p_cbonf_s18 = 0.404625`). At the 131k-outer point `3.8386`, `lam_eff = 557.24, p_cbonf_s18 = 0.415791`; at the 8.4M-outer C `99% LCB` `3.9783`, `lam_eff = 577.52, p_cbonf_s18 = 0.425396`; at the 8.4M-outer C point `4.001550`, `lam_eff = 580.90, p_cbonf_s18 = 0.426940`.

### 3.1b Full-`2^32` `W[9]`, `W[8]`, `W[7]` Closure Calibration (`H5`, `calib_h5_large.c` Verbatim §9, SHA-256 `2c60a52c6d541c3fd968247adca8c7e334c6880d17fd8f9c6271b2260eccd0d7`, Raw Output SHA-256 `fa7dbe148514091e179dbecc4bcc9c0def285ff6a9af69fd74b650707fe89117`)
Using the exact size-bias identity `E[min(M, C)] / E[M] = E_SB[min(M, C) / M]` (cross-checked exact by exhaustive 8-bit bijection brute force: `0.500000 == 0.500000`, `0.125000 == 0.125000`) across all 4 `DW5_4` branches at full 32-bit width (`N_SB = 512` for `W[9]`, `512` for `W[8]`, `256` for `W[7]`; offline C, NOT organizer-executed; complemented by live `nbits=10` `verify_r41_w97_closure.py`):

| Equation | `N_SB` | `E_SB[M]=Var+1` | `max` | `E[1/M]` | `kept(R7b cap)` | `kept(64)` | `kept(128)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `W[9]` (`dE5 == 0`, real `d5`, `d9`) | `512` | `8.023` | `148` | `0.32948` | `0.89030` (`cap=8`) | **`0.99496`** | `0.99959` |
| `W[8]` (`dE4 == 0`, real `dw8`) | `512` | `9.596` | `232` | `0.32395` | `0.85267` (`cap=8`) | **`0.99510`** | `0.99908` |
| `W[7]` (`ds0 == -DW15` & `dch6`) | `256` | `8,659.305` | `264,512` | `0.07042` | `0.25173` (`cap=4`) | `0.75014` | **`0.80468`** |

- **R7b `(8,8,4)` Refuted:** `pt = 0.19110`, 20k-bootstrap `boot95 = 0.16785`, `boot99 = 0.15848`, `boot999 = 0.14827` (loss `~81%`, `~10^5x` larger than `Poisson(1)` `1.248e-6`).
- **R7c/R7d `(64,64,128)` Locked:** `pt = 0.79670`, `boot95 = 0.75711`, `boot99 = 0.74031`, `boot999 = 0.72160`. Charged conservative **`rho_w = 0.635`** (`0.797x` of `pt`, `0.0866` below `boot999`). `F_NZ` (37 atoms, max `128 = CAP_W7`) reproduces from `h5_large_out.txt` with max abs diff `4.97e-11`.
- **Zero `W[9] x W[8]` Burst Compounding:** Since `P(M_7 >= 1) ~ 0.07042 * 2^-32 ~ 1.64e-11 << 1`, two distinct `(w9, w8)` pairs from one `C2` hit almost never both trigger `M_7 >= 1` (`~10^-20`). Thus `W[9]` and `W[8]` act purely as mean retention factors, while all burst clustering arises at single-level `B = min(M_7, 128) | M_7 >= 1`.

### 3.2 Disjoint `8,192`-Core Holdout Summaries & Histograms (`H6`, `calib_r41_sf_holdout8192_r7b.c`, CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`)
Offline-run panel (`ci = 100000 + 4096*di + idx`, seed tag `0x20261229b7000000ULL`, fixed a-priori `C = 2^-122`, `20/8192` clipped). Maurer-Pontil (2009, COLT, Theorem 4) yields a **`(1 - delta)` finite-sample confidence lower bound over the sampled panel** (NOT an unconditional guarantee on the fixed SHA-256 target; `t99`/`t999` below are unclipped normal-approximation references, NOT bounds):

| `DW12` | `nz` | `clip` | `sum_Y` | `var_Y` | `q_pt` | `t99*` | `t999*` | `cEB99 (.01)` | `cBonf99 (.0025)` | `sd/m` | `F` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0xffdfd000` | `35` | `4` | `1.34693e-34` | `1.14309e-75` | `2^-123.51468` | `2^-123.55359` | `2^-123.56662` | `2^-123.59635` | `2^-123.61026` | `0.5172` | `0.9830` |
| `0xffe05000` | `34` | `3` | `1.33971e-34` | `1.07145e-75` | `2^-123.52284` | `2^-123.56063` | `2^-123.57328` | `2^-123.60274` | **`2^-123.61649`** | `0.5025` | `0.0788` |
| `0xffe03000` | `41` | `8` | `1.34712e-34` | `1.12659e-75` | `2^-123.51430` | `2^-123.55294` | `2^-123.56588` | `2^-123.59573` | `2^-123.60958` | `0.5138` | `2.7362` |
| `0xffdfb000` | `44` | `5` | `1.35432e-34` | `1.14707e-75` | `2^-123.50757` | `2^-123.54616` | `2^-123.55909` | `2^-123.58810` | `2^-123.60194` | `0.5131` | `0.3534` |

- Pooled `n = 8,192` (`sum_Y = 5.38808e-34`, `var_Y = 1.12170e-75`): `cEB99(0.01) = 2^-123.54881`.
- 1-bit `floor(log2(q))` histograms (`-999` = zero hit):
  - `0xffdfd000`: `{-999:35, -127:1, -126:155, -125:415, -124:1029, -123:409, -122:4}`
  - `0xffe05000`: `{-999:34, -126:159, -125:425, -124:1048, -123:379, -122:3}`
  - `0xffe03000`: `{-999:41, -126:130, -125:456, -124:1013, -123:400, -122:8}`
  - `0xffdfb000`: `{-999:44, -126:144, -125:417, -124:1026, -123:412, -122:5}`

### 3.3 McDiarmid Bloom Occupancy & Pure-Pairwise Cap Bounds (`H7`, `-2.0e-3` Deducted)
No i.i.d./KL-Chernoff tail is relied upon for Phase 2. For `m <= M_max = 704` cores inserted into a `B = 2,048`-bit Bloom stage under uniform independent hashing, flipping one core changes `O_s = (# set bits) / 2048` by at most `1/2048`. By **McDiarmid's Bounded-Differences Inequality**, with `p_exp = 1 - (1 - 1/2048)^704 = 0.290953` and `t = 0.032` (`p_hi = 0.322953`, `<= 661/2048` set bits; gated live `max_bl_pop <= 661`, observed `622` on public R7c seed, `<= 626` on independent audit seeds and `626` on `r7d-chk-0..255`):
`Pr[O_s >= 0.322953] <= exp(-2 * (2048 * 0.032)^2 / 704) = 5.022e-6`, so the **14-stage union failure probability is `14 * 5.022e-6 = 7.031e-5`**.
- **Phase-1 window caps (`W15..C2_GLOBAL`, `INS_ATTEMPTS=1,024`, `RCH_NODES_WIN=2^32`):** window caps tail `<= 3.17e-6` (`thin <= 3.42e-6`), Borel HT-insert `any-of-704 = 1.487e-5`, and pure Markov `rch_iter_next` `<= 1.874e-4` (`W[9..7]` cap loss is charged inside `H5` `rho_w = 0.635`, NOT doubled here!).
- **Phase-2 `BL1..BL13` sized against `p_hi = 0.322953` (Poisson-variance Cantelli):** `CAPS_BL = [1393819648, 451805184, 146931712, 48037888, 15859712, 5373952, 1835008, 720896, 327680, 196608, 131072, 131072, 131072]` (`SUM_BL_1_13 = 2065301504`, all `z >= 181.16`); subtotal Cantelli **`2.056e-4`**, 2-wise thinning **`1.275e-5`**.
- **Phase-2 `HT=131,072`, `HT_PROBES=262,144`, `MATCH=2,048`, `F5=12` (exact itemized residuals, `MINOR-5`):** `MATCH` (`mu=704`, Cantelli `704/(704+1344^2)`) = **`3.896e-4`** (`thin = 1.860e-4`); `HT` (`mu=576.66`, Cantelli) = **`3.39e-8`** (`thin = 1.92e-6`); `HT_PROBES` (`mu=957.82`, Cantelli) = **`1.40e-8`** (`thin = 0.96e-6`); `F5` (`mu=0.002969`, exact integer `1_{X>=12} <= X(X-1)/132`, `(X-12)_+ <= X(X-1)/46`, tight ratio `1.0` at **`X=23` and `X=24`**) = **`6.68e-8`** (`thin <= 6.454e-5`).
- **Combined Totals (exact sum of all 9 itemized terms above incl. `14`-stage McDiarmid `7.031e-5`):** tail union = `3.17e-6 + 1.487e-5 + 1.874e-4 + 7.031e-5 + 2.056e-4 + 3.896e-4 + 3.39e-8 + 1.40e-8 + 6.68e-8 =` **`8.711e-4 << 2.000e-3`** (`2.30x` margin); thinning sum = `3.42e-6 + 1.487e-5 + 1.874e-4 + 7.031e-5 + 1.275e-5 + 1.860e-4 + 1.92e-6 + 0.96e-6 + 6.454e-5 =` **`5.422e-4 << 2.000e-3`** (`3.69x` margin). (R7d reported `8.712e-4` / `5.432e-4` from rounded incremental R7b subtotals.)

### 3.4 Exploratory Panjer Compound-Poisson + Shared-`S_18` Composition (`H8`)
Rather than naive `Poisson(lam)`, arrivals follow a **burst-clustered Compound-Poisson process** `S = sum_{k=1}^N B_k` (`B = min(M_7, 128) | M_7 >= 1`, `37` distinct burst sizes from `calib_h5_large.c` `N_SB=256`): `E[B] = 11.4270`, `E[B^2] = 427.6654`, `Fano = 37.4260`, `lam_b = 535.0 / 11.4270 = 46.8191`, exact 6-line Panjer recursion gives `E[min(S, 704)] = 524.13`, `P(S >= 704) = 0.1218`. Including the shared-`S_18` 2nd-cumulant Jensen penalty `(1 - p_raw) * 0.5 * cv_q^2 * alpha^2 * E[min(S, 704)] * Fano` (`0.001618` at `cv_q = 0.5200` on `4`-`DW12` `cBonf99`, `0.001578` on `48`-way Bonf+HT) yields **`p_s18 = 0.404625`** (`4`-`DW12` `cBonf99`) and **`0.399314`** (`48`-way Bonf `delta=0.01/48` + `HT probe-32 0.1498%`; prior R7g `P2=1.00x` 30k MC was `0.395748` vs `0.396000`). **This composition is explicitly exploratory and model-dependent, contingent on `H1..H7` and `H10`.**

## 4. Freestanding C99 Memory & Stack Audit (`PEAK_RAM = 203,236 B <= 1,048,576 B`)
- **Source:** `r41_4br_sf_m704.c` (`73191` bytes, `1336` lines, SHA-256 `493b53ef12138eb0bced80ce472e0fe7e517fc73ad89c29d141dcf63b076c166`), embedded verbatim in Section 7.
- **Build:** `clang -Os -std=c99 -ffreestanding -fno-builtin -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow -Wframe-larger-than=4096 -c r41_4br_sf_m704.c -o r41_4br_sf_m704.o` (`0` warnings, `Apple clang version 21.0.0 (clang-2100.4.1.1)`).
- **`nm -u` (under `-Os -ffreestanding -fno-builtin`):** `_independent_uniform_random256` ONLY (note: plain `-O2` without `-fno-builtin` emits compiler-synthesized `_bzero`/`_memset`). `otool -tv`: `0` non-literal C shifts (`45` lowered arm64 register-operand shifts: `42` in `_phase1_close_w13_cand`, `3` in `_rch_iter_next`), `0` FP arithmetic/conversion ops, `6` `csel/cset/csinc`.
- **Exact Static Sizes (`size -m` + COMMON):** `__text = 104,072 B`, `__const = 196 B`, `__literal8 = 200 B`, `__literal16 = 32 B`, `__bss = 90,208 B`, `COMMON` (`g_r41_out_m0/m1`) = `256 B` -> static + COMMON = **`194,964 B`**.
- **Compiled arm64 Stack Frames (`otool -tv`, `Apple clang 21.0.0`):** `_r41_4br_sf_m704_attack` `1,216 B` + `_dfs_b4` `1,536 B` + `_dfs_b11` `1,456 B` + `_dfs_b18` `1,312 B` + `_dfs_b25` `768 B` + `_phase1_close_eq14_hit` `288 B` + `_phase1_close_w13_cand` `480 B` + `_rch_iter_next` `192 B` = **`7,248 B`** (+ `1,024 B` register working-state reserve).
- **Unified Peak RAM:** `194,964 + 7,248 + 1,024 =` **`203,236 B <= 1,048,576 B`** (`845,340 B` headroom).

## 5. Exact Boolean Netlist Gate Derivations (`direct_gate_components`)
Every direct component is exhibited verbatim in `r41_4br_sf_m704.c` (Section 7); basis: 2-input `AND/OR/XOR = 1` g, `NOT`/constants/fixed-wiring/fanout = `0` g, `bool_mux1(s,a,b) = a^(s&(b^a)) = 3` g (`select[w] = 3*w` g):
1. `bool_get_bit32(w,b5)`: `31 * 3 = 93` g exact; `bool_inc6`: `12` g (`10` g w/ `c=1`); `bool_inc15`: `29` g exact; **carry-gated `inc21(u_hi:u_lo, en)`**: `r_i=x_i^c_i, c_{i+1}=x_i&c_i` (`i=0..19`, `c_0=en`) + `r_20=x_20^c_20` = **`41` g exact** (zero branch/mux; `en=0` preserves all 21 bits).
2. `dfs_bB` header: `21` g (`9+9+3`, compile-time `B`, branch-free); **`b15` step**: `1`(act_b15)+`1`(done_w15)+`1`(we_b15)+`41`(inc21)+`49`(itemized datapath: `t15(1)+w15pb(1)+ncw15p(3)+e12b(2)+nce12(4)+e12pb(2)+nce12p(4)+a8b(2)+nca8(4)+a8pb(2)+nca8p(4)+ch14(2)+ch14p(2)+mj10(2)+mj10p(2)+p14(1)+p14p(1)+km10(2)+km10p(2)+ch13_0(1)+ch13p_0(1)+mj9(2)+mj9p(2)`)+`2`(loop)+`1`(we_b15_out)+`4`(cushion) = **`100` g/step** + `300` g x `5,981,077,504` capped-outer unwind frames (`64b` ret-PC mux `192`+`lr`+guard).
3. **`b14` parity step (`p1_dfs_b14_chk_bool`)**: `1`(act_b14)+`1`(we_b14=act_b14&~done_w15)+`23`(itemized datapath: `t14(1)+w14pb(1)+e11b(2)+e11pb(2)+a7b(2)+a7pb(2)+ch13(2)+ch13p(2)+mj9(2)+mj9p(2)+par(5)`)+`1`(we_pass=we_b14&~par)+`2`(loop ctrl) = **`28` g/step**.
4. **`b14` `par==0` carry + conditional recursion/unwind (`p1_dfs_b14_carry_bool`)**: `1`(done_pass)+`1`(abort_pass)+`1`(we_carry)+`21`(masked `u_w15` abort: `6` `and[1]` clear `u_w15_lo` + `14` `and[1]` clear `u_w15_hi[0..13]` + `1` `or[1]` set `u_w15_hi[14]`)+`41`(carry-gated `inc21(u_pass,we_carry)`)+`66`(itemized carry: `ncw14p(3)+2*sub3(24)+2*add4(18)+ceq(21)`)+`60`(`20`-bit depth-capped frame push/pop `we`-mux: `b15,b14`+`6*1b`+`4*2b`+`3b`+`active` x `3` g)+`4`(cushion) = **`195` g/step** across `CAP_PASS + 75,497,472` abort hits + `300` g x `2,558,525,440` pass/eq14 unwind frames.
5. **`bool_f13_lo7_nz` + predicated `F13_COSET_TRY_4`/`TRY_W13` (`p1_f13_lo7_bool`)**: per `eq14` leaf: `8*435`(nz, exact `<=343`)+`16`(we_coset/not)+`8`(any_hit OR)+`1`(alive)+`24`(8b `coset_pass_mask` latch)+`384`(128x `TRY_W13` alive chain) = **`3,913` g**; per passing coset (`<=ceil(CAP_F13_LO7/16)+1 = 18,253,611,009`): `2,016`(8->1 3x32b base mux)+`288`(4->1 dw12 mux)+`24`(mask clear)+`24`(prio enc)+`8`(j inc)+`7`(j==15)+`8`(guards) = **`2,375` g**; per `TRY_W13` call (`<=CAP_F13_LO7`): `2,880`(16->1 64b pair mux)+`192`(c_f13_lo7)+`96`(c_w13)+`16`(cap_sat/dA5/rch_nodes/ret we-muxes) = **`3,184` g**.
6. **`top_level_call_ctrl_bool`**: `3*(192` target-PC mux + `314` `PC+4` `add[64]` + `192` `lr` write mux) + `3*(192` ret-PC mux + `192` `lr` restore mux) + `21`(3-state phase FSM) + `96`(`ret32` mux) + `3`(active latch) = **`3,366` g**. `rch_iter_next` 12 `bool_get_bit32`: `1,116` g/iter; `bool_r40_a0_lo11`: `606` g exact (billed `613` g/draw). Complete `we`-gated control-flow audit: Section 6.5.

## 6. Exact Gate-Ledger Tables (`hashsmash-gate-ledger-v3`, `103` Rows)
**Bit-slicing / constant-shift convention:** Fixed wiring costs `0` g in `collision-gates-v3`; rows billing them anyway are conservative upper bounds. In R7i: `p1_rch_ctrl_ucmp32` is split into `p1_rch_ctrl_scmp32` (`signed_compare[32]=127`) + `p1_rch_ctrl_ucmp32` (`125`); `top_level_call_ctrl` is replaced by direct Boolean circuit `top_level_call_ctrl_bool` (`3,366` g); all guard-skippable/early-return categories use schema v3 `worst_case` (upper bound, NOT `exact`); and Section 6.5 audits EVERY control-flow line of `r41_4br_sf_m704.c`. `absolute_gate_work_bound = 2172219412705293279734423849967632338246`, **`time_log2 = 114.732973990988`** (R7j-c, §17; R7j-b before the three §17 closures: `2172150317976840784028696608267361089930` / `114.732928100500`; R7j: `2172150316725149423457350825066242800010` / `114.732928099669`).

### 6.1 Integer, Control, Randomness & Addressed-Memory Categories
| Category ID | Exact Count Expression | Basis | Unit Gate Cap | Citation Anchor |
|---|---|---|---|---|
| `rand_uniform256_draws` | `2043467022938661189955113216638976` (Upper bound (worst_case, NOT exact): P1_OUTERS (2043467015230926601904474000719872) + 2 * P2_MAC) | `worst_case` | `0` g | `[LEDGER-CITE:rand_uniform256_draws]` |
| `p0_mem_w32_ab6` | `896` (phase0_init_r41 zeroing 14 Bloom arrays g_bl0..g_bl13 (14 * 64 = 896 writes at ab=6, w=32).) | `exact` | `6270` g | `[LEDGER-CITE:p0_mem_w32_ab6]` |
| `p0_mem_w32_ab11` | `2048` (phase0_init_r41 zeroing g_ht_a0[2048] (2,048 writes at ab=11, w=32).) | `exact` | `200702` g | `[LEDGER-CITE:p0_mem_w32_ab11]` |
| `p0_mem_w16_ab11` | `2048` (phase0_init_r41 initializing g_ht_idx[2048] to 0xffff (2,048 writes at ab=11, w=16).) | `exact` | `102398` g | `[LEDGER-CITE:p0_mem_w16_ab11]` |
| `p0_int32_ctrl` | `2112` (phase0_init_r41 loop index increments (64 + 2048 = 2,112 int32 add).) | `exact` | `154` g | `[LEDGER-CITE:p0_int32_ctrl]` |
| `p0_int32_ucmp` | `2114` (phase0_init_r41 loop bound checks (65 + 2049 = 2,114 int32 unsigned_compare).) | `exact` | `125` g | `[LEDGER-CITE:p0_int32_ucmp]` |
| `p1_outer_mem_r32_ab3` | `14304269106616486213331318005039104` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `672` g | `[LEDGER-CITE:p1_outer_mem_r32_ab3]` |
| `p1_outer_int32_add` | `185955498386014320773307134065508352` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `154` g | `[LEDGER-CITE:p1_outer_int32_add]` |
| `p1_outer_int32_bit` | `339215524528333815916142684119498752` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `32` g | `[LEDGER-CITE:p1_outer_int32_bit]` |
| `p1_outer_int32_ucmp` | `4086934030461853203808948001439744` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `125` g | `[LEDGER-CITE:p1_outer_int32_ucmp]` |
| `p1_outer_int64_add` | `8173868060953442766395775159107584` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `314` g | `[LEDGER-CITE:p1_outer_int64_add]` |
| `p1_outer_int64_or` | `4086934030461853203808948001439744` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `64` g | `[LEDGER-CITE:p1_outer_int64_or]` |
| `p1_outer_int64_ucmp` | `8173868060983179125173654315335681` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase1) | `worst_case` | `253` g | `[LEDGER-CITE:p1_outer_int64_ucmp]` |
| `p1_eq14_int32_add` | `347389392589257522323760580122378240` (dfs_b32 u_eq14++ (1) + phase1_close_eq14_hit reused-invariant preamble (39 adds/subs) = 40/leaf ) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_eq14_int32_add]` |
| `p1_eq14_int32_bit` | `642670376290126416298957073226399744` (GL-4: dfs_b32 br pack (5: 2x &1u, 2x ^1u, 1x /) + phase1_close_eq14_hit guard // (1) + preamble ) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_eq14_int32_bit]` |
| `p1_eq14_int32_ucmp` | `36782406274156678834280532012957696` (dfs_b32 u_eq14 >= P1_BDET_EQ14 (<= CAP_EQ14 + WIN) + phase1_close_eq14_hit hoisted guards (c_w13) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_eq14_int32_ucmp]` |
| `p1_f13_int32_add` | `112901552591508694755222188539772928` (phase1_close_w13_cand full-32b dA5 check across 4 DW12s: 13 exact int32 adds/subs per lo7-passin) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_f13_int32_add]` |
| `p1_f13_int32_bit` | `138955757035703008929504232048951296` (phase1_close_w13_cand intra-coset Gray XOR (<=1) + 2*ch32 (6) + 2*maj32 (8) = 15, billed 16/call) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_f13_int32_bit]` |
| `p1_f13_int32_eq` | `8684734814731438058094014503059456` (phase1_close_w13_cand dA5 != 0 check (1/call at EQ32).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_f13_int32_eq]` |
| `p1_f13_int32_w13cap` | `487200502212268496013754368` (phase1_close_w13_cand c_w13 >= P1_CAP_W13 check (<= CAP_W13 per window).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_f13_int32_w13cap]` |
| `p1_f13_int64_cap` | `26054204444194314174282043509178368` (Hoisted c_f13_lo7 & c_rch_nodes guards at top of phase1_close_eq14_hit (2*CAP_EQ14) + post-inc c) | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_f13_int64_cap]` |
| `p1_f13_int64_inc` | `8684734814731438058094014503059456` (phase1_close_w13_cand c_f13_lo7++ increment (1 int64 add per call).) | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_f13_int64_inc]` |
| `p1_rch_init_w32_ab6` | `10316137587126476235174051840` (rch_iter_init writes across g_rch12/11/10 (<= 16,520 calls/win * 21 writes at ab=6, w=32 UB; 7 a) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_init_w32_ab6]` |
| `p1_rch_mem_r32_ab6` | `894016819163530388333207375314944` (rch_iter_next static-stack reads: nwb, b, w, bw_c, cy_e, bw_ka, c_eq (<= 7 reads/iter at ab=6, w) | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p1_rch_mem_r32_ab6]` |
| `p1_rch_mem_w32_ab6` | `1021733507615463300952237000359936` (rch_iter_next static-stack writes: nwb[sp] update (1) + 7 pushed frame fields b,w,bw_c,cy_e,bw_k) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_rch_mem_w32_ab6]` |
| `p1_rch_inc_add64` | `127716688689823782839863851614208` (rch_iter_next unconditional g_p1.c_rch_nodes++ (2^32/win) + g_p1.c_c2_global++ (<= CAP_C1 = 8/wi) | `program_enforced_limit` | `314` g | `[LEDGER-CITE:p1_rch_inc_add64]` |
| `p1_rch_cap_ucmp64` | `191576011123048587219718316752896` (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN (2^32 + 16,520 + 16,384) + c_c2_global >= P1_CAP_C2_GLO) | `program_enforced_limit` | `253` g | `[LEDGER-CITE:p1_rch_cap_ucmp64]` |
| `p1_rch_step_add32` | `1788033638327060776666414750629888` (rch_iter_next per-iter int32 adds/subs: bitmask32_fixed (5) + 0u-wb (1) + sp/b/wb/nsp/s (8) = 14) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_step_add32]` |
| `p1_rch_step_bit32` | `7918434684019840582379836752789504` (GL-2: rch_iter_next exact push-path int32 bitwise ops: gb(2)+nbw_c(6)+gpb(2)+ncy_e(5)+c0(3)+c1(3) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_step_bit32]` |
| `p1_rch_ctrl_scmp32` | `191575523922546374951222302998528` (R7i Item-1 split: rch_iter_next signed int32 comparison it->sp >= 0 (1/iter + loop-exit sp >= 0 ) | `program_enforced_limit` | `127` g | `[LEDGER-CITE:p1_rch_ctrl_scmp32]` |
| `p1_rch_ctrl_ucmp32` | `383150065355798737857088875134976` (R7i Item-1 split: rch_iter_next unsigned/equality/LSB checks (b==32u, wb>=2u, (s&1)!=0: 3/iter) ) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_ctrl_ucmp32]` |
| `p1_rch_sols_add32` | `1532612542539370101995302136315904` (GL-1 + GL-3: w12/w11/w10 loop bodies (<= 2^31 returned sols/win; UB 24 adds/sol) + setup adds (2) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_rch_sols_add32]` |
| `p1_rch_sols_bit32` | `2554353418824538493287707118141440` (GL-1 + GL-3: w12/w11/w10 loop bodies bitwise ops (<= 40/sol across <= 2^31 sols/win; max 18) + s) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_rch_sols_bit32]` |
| `p1_rch_sols_eq32` | `255433376903865825238059250089984` (GL-1: w12/w11/w10 loop bodies equality checks (<= 4/sol across <= 2^31 sols/win; max 3).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_rch_sols_eq32]` |
| `p1_rch_sols_ucmp32` | `127716688451932912619029625044992` (GL-1 + GL-3: w12/w11 int32 cap checks (c_w12, c_c1: <= 2 ucmp/sol across <= 2^31 sols/win; c_c2_) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_rch_sols_ucmp32]` |
| `p1_w9w8w7_int32_add` | `14258902257942030388108984320` (Explicit W[9..7] global closure loops for (C9=64,C8=64,C7=128) at CAP_C2_GLOBAL=131,941,395,333,) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_w9w8w7_int32_add]` |
| `p1_w9w8w7_int32_bit` | `25937692359397292573196288000` (Explicit W[9..7] global closure loops: 11 bitwise ops/iter across W9+W8+W7 plus hit setup (5*64*) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_w9w8w7_int32_bit]` |
| `p1_w9w8w7_int32_eq` | `7037081638113030511641231360` (Explicit W[9..7] global closure loops: 2 eq32/w9 + 2 eq32/w8 + 3 eq32/w7 (dE5,dE4,ds0,dch6,w!=0)) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p1_w9w8w7_int32_eq]` |
| `p1_w9w8w7_int32_ucmp` | `2357972032226471248102686720` (Explicit W[9..7] global closure loops: 1 ucmp32/iter (n_w{9,8,7} < P1_CAP_W{9,8,7}_SOLS).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_w9w8w7_int32_ucmp]` |
| `p1_ins_guard_ucmp` | `2048` (insert_core_r41 entry guards (g_ncores >= R41_M_MAX, g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS; <) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_guard_ucmp]` |
| `p1_ins_guard_or` | `1024` (insert_core_r41 logical // guard combine (<= 1,024 entries).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_guard_or]` |
| `p1_ins_inc_add` | `1728` (insert_core_r41 counter increments: g_p1_ins_attempts++ (<= 1,024) + g_ncores++ (<= 704).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_inc_add]` |
| `p1_ins_backsolve_add` | `12288` (insert_core_r41 S7->a0 back-solve adds/subs: t1_6(2)+a3(1)+t1_5(2)+a2(1)+a1(3)+a0(3) = 12/attemp) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_backsolve_add]` |
| `p1_ins_backsolve_bit` | `24576` (insert_core_r41 S7->a0 back-solve bitwise ops: 4*S0(8) + 4*maj32(16) = 24/attempt (<= 1,024).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_backsolve_bit]` |
| `p1_ins_hash_bit` | `3072` (insert_core_r41 HT hash h = (a0 ^ (a0>>11) ^ (a0>>21)) & 2047 (2 XOR + 1 AND = 3/attempt, <= 1,0) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_hash_bit]` |
| `p1_ins_probe_ctrl_add` | `65536` (insert_core_r41 32-probe loop: h + p and p++ (2 adds/probe * 32 probes * 1,024 attempts).) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_probe_ctrl_add]` |
| `p1_ins_probe_ctrl_and` | `32768` (insert_core_r41 32-probe loop: (h + p) & R41_HT_MASK (1 AND/probe * 32 * 1,024).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_probe_ctrl_and]` |
| `p1_ins_probe_ucmp` | `33792` (insert_core_r41 32-probe loop bound check p < 32 (<= 33 checks/attempt incl. exit * 1,024).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p1_ins_probe_ucmp]` |
| `p1_ins_ht_idx_r16` | `32768` (insert_core_r41 g_ht_idx[slot] reads (<= 32 reads/attempt * 1,024 attempts at ab=11, w=16).) | `program_enforced_limit` | `98256` g | `[LEDGER-CITE:p1_ins_ht_idx_r16]` |
| `p1_ins_ht_empty_eq16` | `32768` (insert_core_r41 empty-slot comparison g_ht_idx[slot] == 0xffffu (<= 32 * 1,024 int16 eq).) | `program_enforced_limit` | `31` g | `[LEDGER-CITE:p1_ins_ht_empty_eq16]` |
| `p1_ins_ht_a0_w32` | `704` (insert_core_r41 g_ht_a0[slot] = a0 writes (<= M_MAX = 704 successful inserts at ab=11, w=32).) | `program_enforced_limit` | `200702` g | `[LEDGER-CITE:p1_ins_ht_a0_w32]` |
| `p1_ins_ht_idx_w16` | `704` (insert_core_r41 g_ht_idx[slot] = ci writes (<= M_MAX = 704 successful inserts at ab=11, w=16).) | `program_enforced_limit` | `102398` g | `[LEDGER-CITE:p1_ins_ht_idx_w16]` |
| `p1_insert_core_mem_ab10` | `17600` (insert_core_r41 writing all 25 core arrays g_c_*[704] (incl. g_c_dw12; <= 704 * 25 = 17,600 writ) | `program_enforced_limit` | `100350` g | `[LEDGER-CITE:p1_insert_core_mem_ab10]` |
| `p1_ins_sigmas_bit` | `5632` (insert_core_r41 4 sigma computations S0/S1/s0/s1(a0) (4 * 2 = 8 XOR/insert, <= 704).) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_sigmas_bit]` |
| `p1_ins_bl_slice_bit` | `35200` (insert_core_r41 14 disjoint Bloom slice masks/packs (10*1 + 4*3) + 14 (idx11 & 31u) + 14 (bl[...) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_bl_slice_bit]` |
| `p1_ins_bl_mask_add` | `49280` (insert_core_r41 14 bitmask32_fixed calls: 5 (0u - bit) subtractions per call (14 * 5 = 70/insert) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p1_ins_bl_mask_add]` |
| `p1_ins_bl_mask_bit` | `197120` (insert_core_r41 14 bitmask32_fixed calls: 5 * (1 AND + 3 x^(m&(x^(x<<k)))) = 20 bitwise ops/call) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p1_ins_bl_mask_bit]` |
| `p1_ins_bl_rmw_r32` | `9856` (insert_core_r41 14 Bloom RMW reads (<= 704 * 14 = 9,856 reads at ab=6, w=32).) | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p1_ins_bl_rmw_r32]` |
| `p1_ins_bl_rmw_w32` | `9856` (insert_core_r41 14 Bloom RMW writes (<= 704 * 14 = 9,856 writes at ab=6, w=32).) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p1_ins_bl_rmw_w32]` |
| `p2_mac_setup_mem` | `316017118110076207852683264` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase2) | `worst_case` | `1566` g | `[LEDGER-CITE:p2_mac_setup_mem]` |
| `p2_mac_setup_k_ab6` | `57808009410379794119393280` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): Opus 3) | `worst_case` | `6048` g | `[LEDGER-CITE:p2_mac_setup_k_ab6]` |
| `p2_mac_setup_alu` | `1495300510081824007888306176` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): GL-5: ) | `worst_case` | `154` g | `[LEDGER-CITE:p2_mac_setup_alu]` |
| `p2_mac_loop_int64` | `7707734588053937750802433` (Upper bound (worst_case, NOT exact; Phase-1 cap guards or Phase-2 early return may skip): phase2) | `worst_case` | `314` g | `[LEDGER-CITE:p2_mac_loop_int64]` |
| `p2_draw_int32_add` | `3542178074066031477196636865993637888` (Upper bound (worst_case, NOT exact): per-draw r=15..39 adds: 3 (r15) + 46 (msg sched w17..kw39) ) | `worst_case` | `154` g | `[LEDGER-CITE:p2_draw_int32_add]` |
| `p2_draw_int32_bit` | `5280162643117121687970687664728834048` (Upper bound (worst_case, NOT exact): per-draw r=15..39 bitwise ops: 1 (w15_mask^ctr) + 40 (20 s1) | `worst_case` | `32` g | `[LEDGER-CITE:p2_draw_int32_bit]` |
| `p2_draw_int32_eq` | `16553244259150688885517126079610880` (Per-draw do-while loop exit check (ctr != 0u) + HT exact a0 match checks (CAP_HT_PROBES/macro).) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_draw_int32_eq]` |
| `p2_bl_mem_r32_ab6` | `24511631909529666712533370247577600` (14-stage disjoint Bloom word reads (ab=6, w=32) at McDiarmid p_hi=0.322953: Stage 0 (2^32/mac) +) | `program_enforced_limit` | `6048` g | `[LEDGER-CITE:p2_bl_mem_r32_ab6]` |
| `p2_bl_cap_ucmp` | `24515672982281366606066606042775552` (Per-stage Bloom & HT cap/loop checks (cb1..cb13, cht, pr<32, cpr>=CAP, cmatch>=CAP).) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p2_bl_cap_ucmp]` |
| `p2_bl_r40_cnt_add` | `61678901301915693161632499207503872` (Bloom/HT counter increments + full round-40 10 adds on Stage 1 (9 exact + 1 cushion; 10 * P2_CAP) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_bl_r40_cnt_add]` |
| `p2_bl_r40_hash_bit` | `92440044329229027059460469627551744` (GL-6 + McDiarmid p_hi=0.322953: round-40 15 bitops (BL1=1393819648) + Stage 1..9 & 2047u masks () | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_bl_r40_hash_bit]` |
| `p2_ht_mem_r16_ab11` | `1010268187924973383308948799488` (HT slot index reads g_ht_idx[slot] (CAP_HT_PROBES = 262,144/macro at ab=11, w=16).) | `program_enforced_limit` | `98256` g | `[LEDGER-CITE:p2_ht_mem_r16_ab11]` |
| `p2_ht_int16_eq` | `1010268187924973383308948799488` (HT empty-slot check ci16 == 0xffffu (CAP_HT_PROBES = 262,144/macro).) | `program_enforced_limit` | `31` g | `[LEDGER-CITE:p2_ht_int16_eq]` |
| `p2_ht_mem_r32_ab11` | `1010268187924973383308948799488` (HT key reads g_ht_a0[slot] (CAP_HT_PROBES = 262,144/macro at ab=11, w=32).) | `program_enforced_limit` | `196512` g | `[LEDGER-CITE:p2_ht_mem_r32_ab11]` |
| `p2_match_core_r32_ab10` | `197318005454096363927529062400` (phase2_verify_match core bank reads g_c_*[ci] (incl. g_c_dw12; UB 25 * CAP_MATCH/macro at ab=10,) | `program_enforced_limit` | `98208` g | `[LEDGER-CITE:p2_match_core_r32_ab10]` |
| `p2_match_compress41_mem_ab6` | `2018039069843418359511939809280` (Opus 39098 MAJOR-1: sha256_compress41 ab=6 accesses across all 2,120 calls/macro (2,048 head + 1) | `program_enforced_limit` | `6270` g | `[LEDGER-CITE:p2_match_compress41_mem_ab6]` |
| `p2_match_scratch_ab4` | `206382301329643915645449928704` (phase2_verify_match non-core ab=4 accesses: g_b0_w[15] + g_cv1[0..7] (9/match) + g_m1_w/g_m1p_w/) | `program_enforced_limit` | `1566` g | `[LEDGER-CITE:p2_match_scratch_ab4]` |
| `p2_match_f5_out_w8_ab7` | `11839080327245781835651743744` (phase2_verify_match output writes to g_r41_out_m0[128] and g_r41_out_m1[128] (256 byte writes pe) | `program_enforced_limit` | `3326` g | `[LEDGER-CITE:p2_match_f5_out_w8_ab7]` |
| `p2_match_alu_add32` | `4732487375186388073460602503168` (Exact phase2_verify_match + sha256_compress41 int32 adds/subs (incl. Polschterschlupf MINOR-1 fi) | `program_enforced_limit` | `154` g | `[LEDGER-CITE:p2_match_alu_add32]` |
| `p2_match_alu_bit32` | `4874587170051689658045287104512` (Exact phase2_verify_match + sha256_compress41 int32 bitwise ops: 551/compress41 + 47/match back-) | `program_enforced_limit` | `32` g | `[LEDGER-CITE:p2_match_alu_bit32]` |
| `p2_match_alu_ucmp32` | `704533187755356728170301620224` (Exact phase2_verify_match + sha256_compress41 int32 ucmp loop/cap checks: 85/compress41 + 1/matc) | `program_enforced_limit` | `125` g | `[LEDGER-CITE:p2_match_alu_ucmp32]` |
| `p2_match_alu_eq32` | `15831686843856012949497839616` (Exact phase2_verify_match int32 eq checks: 2/match (a0!=g_c_a0, ds0!=-DW13) + 1/F5 hit (diff_d!=) | `program_enforced_limit` | `63` g | `[LEDGER-CITE:p2_match_alu_eq32]` |
| `top_level_frame_add64` | `2` (r41_4br_sf_m704_attack prologue/epilogue fixed stack-offset adjustment (sub sp, sp, #0x4c0; add ) | `exact` | `314` g | `[LEDGER-CITE:top_level_frame_add64]` |
| `top_level_ret_eq32` | `1` (r41_4br_sf_m704_attack return-value status check forwarding phase2_online_r41() uint32 result (0) | `exact` | `63` g | `[LEDGER-CITE:top_level_ret_eq32]` |
### 6.2 Direct Gate Components
| Component ID | Exact Gate Expression | Citation Anchor |
|---|---|---|
| `p1_dfs_hdr_bool` | `49478466839786425811913028979430260736` g | `[LEDGER-CITE:p1_dfs_hdr_bool]` |
| `p1_dfs_b15_bool` | `333547173525647901997234396051852492800` g | `[LEDGER-CITE:p1_dfs_b15_bool]` |
| `p1_dfs_b15_inc15_bool` | `1511143857763270222108358523532345344` g | `[LEDGER-CITE:p1_dfs_b15_inc15_bool]` |
| `p1_dfs_b14_chk_bool` | `186756537455984844001253687873790541824` g | `[LEDGER-CITE:p1_dfs_b14_chk_bool]` |
| `p1_dfs_b14_carry_bool` | `459067692449486260062302070005469020160` g | `[LEDGER-CITE:p1_dfs_b14_carry_bool]` |
| `p1_dfs_pass_inc15_bool` | `1066689781950543686194135428375773184` g | `[LEDGER-CITE:p1_dfs_pass_inc15_bool]` |
| `p1_f13_lo7_bool` | `62924703304281337587138361367023583232` g | `[LEDGER-CITE:p1_f13_lo7_bool]` |
| `p1_rch_mux32_bool` | `142531824312357130482837061550211072` g | `[LEDGER-CITE:p1_rch_mux32_bool]` |
| `p2_r40_a0_lo11_bool` | `10146519436460174278138029901187383296` g | `[LEDGER-CITE:p2_r40_a0_lo11_bool]` |
| `p2_bl_mux32_bool` | `2279581767586259004265603433024716800` g | `[LEDGER-CITE:p2_bl_mux32_bool]` |
| `top_level_call_ctrl_bool` | `3366` g | `[LEDGER-CITE:top_level_call_ctrl_bool]` |
| `p1_ctrl_we_build_p0` | `22837523541200085750847680` g | `[LEDGER-CITE:p1_ctrl_we_build_p0]` |
| `p1_ctrl_we_outer` | `1217906341077632254735066504429043712` g | `[LEDGER-CITE:p1_ctrl_we_outer]` |
| `p1_ctrl_we_eq14` | `2499671026381230965779647821380583424` g | `[LEDGER-CITE:p1_ctrl_we_eq14]` |
| `p1_ctrl_we_ins` | `3888925758752491935524789944320` g | `[LEDGER-CITE:p1_ctrl_we_ins]` |
| `p1_ctrl_we_rch` | `237171142146599990105973376684130304` g | `[LEDGER-CITE:p1_ctrl_we_rch]` |
| `p1_ctrl_we_w987` | `469236434413067778372434657280` g | `[LEDGER-CITE:p1_ctrl_we_w987]` |
| `p2_ctrl_we_bl_ht_match` | `4016181226517556930014047842368225280` g | `[LEDGER-CITE:p2_ctrl_we_bl_ht_match]` |
### 6.3 Target Compressions (`N_41 = 70,987` g/compression)
| Item | Exact Count Expression | Unit Cap | Citation Anchor |
|---|---|---|---|
| `target_compressions` | `P2_MAC * 2120 = 8170198663333677568874250240` | `70987` g (`N_41`) | `[LEDGER-CITE:target_compressions]` |

### 6.4 Statement-Level Derivation of `r41_4br_sf_m704_attack()` (Top Level)
- Prologue/epilogue (`sub sp, sp, #0x4c0; add sp, sp, #0x4c0`): `top_level_frame_add64` (`2 * 314 = 628` g).
- Three unconditional static calls (`phase0_init_r41()`, `phase1_build_cores_r41()`, `phase2_online_r41()`): `top_level_call_ctrl_bool` (`3,366` g explicit PC/lr/FSM/return-mux direct circuit; replaces R7h's `top_level_call_ctrl` category).
- Return status forward: `top_level_ret_eq32` (`63` g). Total: `4,057` g exact.

### 6.5 Complete AST/Line-Audited Conditional-Control & Masked-Update Table (`r41_4br_sf_m704.c`)
Every `if`, `continue`, `break`, `return`, `while`, and `for` statement in `r41_4br_sf_m704.c` (`105` non-trivial control-flow lines; pure inline helper `return` expressions in `C:L263-444, L846-868` are branch-free SSA expressions). Every data-dependent branch lowers to explicit `and[1]`/`or[1]` enable predicates (`we`) plus `select[w] = 3*w` g masked updates (or exact carry-gated `inc21` / constant-mask `and[1]`/`or[1]`) over every live state variable mutated inside the branch, AND every addressed-memory write uses `collision-gates-v3`'s enabled decoder (`2*(M-1)+3*w*M`). Zero data-dependent branches remain uncharged.

| `proof.md` Lines | C Lines | Statement / Region | Predicate / Lowering | Live State Mutated | Owning Ledger Row(s) |
|---|---|---|---|---|---|
| `L743-749` | `C:L450-456` | `sha256_compress41` 3 fixed `for` (`16,25,41`) | none (fixed bounds) | `i` (32b) | `p2_ctrl_we_bl_ht_match` (`2,120*82*96` g/mac) |
| `L766` | `C:L473` | `sha256_complete_2blk_r41` fixed `for` (`14`) | none (fixed bound) | `i` (32b) | `p2_ctrl_we_bl_ht_match` (`14*96` g x 12 F5) |
| `L781-787` | `C:L488-494` | `phase0_init_r41` 2 fixed `for` (`64,2048`) | none (fixed bounds) | `i` (32b) | `p1_ctrl_we_build_p0` (`2112*96` g) |
| `L809` | `C:L516` | `while (it->sp >= 0)` | signed `sp>=0` (`scmp32=127`) | `alive`, `it->sp` | `p1_rch_ctrl_scmp32` + `p1_ctrl_we_rch` |
| `L810` | `C:L517` | `if (c_rch_nodes >= CAP) return 0u;` | `we_iter = alive & ~cap_hit` | `c_rch_nodes`(64b), `ret`(1b), `alive` | `p1_ctrl_we_rch` (`192+6+8` g/iter) |
| `L815-818` | `C:L522-525` | `if (b == 32u) { *w_out=...; sp--; return 1u; }` | `we_found = we_iter & b_eq32` | `w_out`(32b), `sp`(32b), `ret`(1b) | `p1_ctrl_we_rch` (`96+96+3` g/iter) |
| `L820-822` | `C:L527-529` | `if (wb >= 2u) { sp--; continue; }` | `we_pop = we_iter & ~b_eq32 & wb_ge2` | `sp`(32b), `alive` | `p1_ctrl_we_rch` (`96+2` g/iter) |
| `L843` | `C:L550` | `if (s & 1) continue;` | `we_push = ~b_eq32 & ~wb_ge2 & ~s0` | `nwb[sp]`(32b), 7x frame(32b), `sp`(32b) | `p1_ctrl_we_rch` (`96+672+96` g/iter) |
| `L854` | `C:L561` | `return 0u;` (exhausted stack) | `~alive_loop` -> `ret=0` | `ret`(1b) | `p1_ctrl_we_rch` (`ret` mux) |
| `L864` | `C:L571` | `if (g_ncores>=704 || att>=1024) return;` | `we_ins = ~(ge704|ge1024)` | `g_p1_ins_attempts`(32b) | `p1_ctrl_we_ins` (`3+96` g x 1,024) |
| `L875-904` | `C:L582-611` | `for (p<32) { if (ht_idx==0xffff) { ... break; } }` | `we_slot = we_p & empty`, `alive'&=~we_slot` | `ht_a0`(32b), `ht_idx`(16b), 25x core(32b), 14x bl(32b), `g_ncores`(32b) | `p1_ctrl_we_ins` (`3,988` g x 32 x 1,024; enabled mem writes `<=704`) |
| `L935-937` | `C:L642-644` | `if (dA5!=0) return cap_sat; if (c_w13>=CAP) cap_sat=1;` | `we_dA5`, `we_w13` | `c_f13_lo7`(64b), `c_w13`(32b), `cap_sat`(1b), `ret`(1b) | `p1_f13_lo7_bool` (`192+96+16` g x `CAP_F13_LO7`) |
| `L948-960` | `C:L655-667` | `while (rch12)` + 4 `if (...) continue;` | `we_12a..d` chained `and[1]` | `c_w12`(32b), `alive` | `p1_ctrl_we_rch` (`300` g x `<=2^31` sols) |
| `L970-982` | `C:L677-689` | `while (rch11)` + 4 `if (...) continue;` | `we_11a..d` chained `and[1]` | `c_c1`(32b), `alive` | `p1_ctrl_we_rch` (`300` g x `<=2^31` sols) |
| `L990-997` | `C:L697-704` | `while (rch10)` + 3 `if (...) continue;` | `we_10a..c` chained `and[1]` | `c_c2_global`(64b), `alive` | `p1_ctrl_we_rch` (`300` g x `<=2^31` sols + `202` g x `C2_GLOBAL`) |
| `L1012-1043` | `C:L719-750` | `W[9..7]` 3 nested `do-while` + 4 `if` + `return 1u` | `we_w9/w8/w7`, `w!=0 && n_w<CAP`, `ret=1` | `n_w`(32b), `w`(32b), `ret`(1b), `alive` | `p1_ctrl_we_w987` (`199` g x `2.358e27` iters) |
| `L1047-1048` | `C:L754-755` | `if (c_rch_nodes>=CAP) cap_sat=1; return cap_sat;` | `we_rch_cap` | `cap_sat`(1b), `ret`(1b) | `p1_f13_lo7_bool` (`16` g bundle) |
| `L1052-1064` | `C:L759-771` | `TRY_W13` / `F13_COSET_TRY_4` `if (!nz)` x8 cosets | `we_coset=alive&~nz`, 8b mask, prio enc, `j=0..15` | `coset_mask`(8b), `(w13,dw12)`(64b), `alive` | `p1_f13_lo7_bool` (`3,913`/leaf + `2,375`/coset + `3,184`/call) |
| `L1067-1070` | `C:L774-777` | `phase1_close_eq14_hit` 4 early-return guards | `we_eq14 = ~(g0|g1|g2|g3)` | `alive` | `p1_ctrl_we_eq14` (`233` g x `CAP_EQ14+WIN`) |
| `L1119-1122` | `C:L826-829` | `dfs_b32` `if (u_eq14 >= BDET_EQ14) { abort; return; }` | `abort_eq14` | `u_eq14`(32b), `u_w15`(21b), `u_pass`(21b) | `p1_ctrl_we_eq14` (`96+126+11` g) |
| `L1190-1194` | `C:L897-901` | `dfs_bB` `for b15` + `if (u_w15_hi[14]) return;` + `if (c15_hi)` | `act_b15`, `we_b15`, carry-gated `inc21` | `u_w15_lo:hi`(21b), `b15`(1b) | `p1_dfs_b15_bool` (`100` g/step + `300` g/unwind) |
| `L1217-1229` | `C:L924-936` | `dfs_bB` `for b14` + `if (par) continue;` | `act_b14`, `we_b14`, `we_pass=we_b14&~par` | `b14`(1b), `alive` (no globals on `par=1`) | `p1_dfs_b14_chk_bool` (`28` g/step x `2*CAP_W15`) |
| `L1230-1247` | `C:L937-954` | `dfs_bB` `if (u_pass_hi[14]) abort; if (cp_hi)` + `NEXT` | `abort_pass`, `we_carry`, `inc21`, 20b frame mux | `u_w15`(21b), `u_pass`(21b), 19b args+`active` | `p1_dfs_b14_carry_bool` (`195` g/step + `300` g/unwind) |
| `L1291-1294` | `C:L998-1001` | `phase1_run_outer` 4 early-return guards | `we_outer = ~(g0|g1|g2|g3)` | `c_w15`,`c_pass`,`c_eq14` (3x64b) | `p1_ctrl_we_outer` (`596` g x `P1_OUTERS`) |
| `L1371-1376` | `C:L1078-1083` | `phase1_build_cores_r41` 3 fixed `for` (`wh,wl,out`) | none (fixed bounds) | `wh`,`wl`,`out` (3x64b) | `p1_ctrl_we_build_p0` (`768` g x `P1_G_WIN` + `192` g) |
| `L1389-1445` | `C:L1096-1152` | `phase2_verify_match` 4 `if return 0` + `for(16)` + `return 1` | `we_a0`,`we_ds0`,`we_f5`,`we_diff` | `cf5`(32b), `ret`(1b), `out_m0/m1`(256B), `i`(32b) | `p2_ctrl_we_bl_ht_match` (`113`/match + `7,776`/F5) |
| `L1457-1470` | `C:L1164-1177` | `phase2_online_r41` `mh,ml,r` fixed `for` loops | none (early-ret via `alive`) | `mh,ml` (in `p2_mac_loop_int64`), `r` | `p2_mac_loop_int64` + `p2_ctrl_we_bl_ht_match` |
| `L1554` | `C:L1261` | `BL0`: `if (bl_test && cb1 < CAP)` | `we_bl0 = bl0_hit & (cb1<CAP)` | `cb1`(32b) | `p2_ctrl_we_bl_ht_match` (`97` g/draw) |
| `L1559-1587` | `C:L1266-1294` | `BL1..BL13`: 13 nested `if (bl_test && cb < CAP)` | `we_bl{s} = we_{s-1} & hit & lt` | `cb2..cb13,cht`(32b), `alive` | `p2_ctrl_we_bl_ht_match` (`99` g x `SUM_BL_1_13`/mac) |
| `L1591-1600` | `C:L1298-1307` | `for (pr<32)` + 3 `break` + `if (eq)` + `if (match) return 1u` | `we_cpr`,`we_nonempty`,`we_eq`,`we_match`,`we_hit` | `cpr`,`cmatch`,`pr`,`slot`(32b), `ret`(1b) | `p2_ctrl_we_bl_ht_match` (`98`/HT + `396`/probe) |
| `L1618-1621` | `C:L1325-1328` | `} while (ctr != 0u); return 0u;` | `we_ctr = alive & (ctr!=0)` | `ctr`(32b), `alive` | `p2_ctrl_we_bl_ht_match` (`98` g/draw) |
| `L1628` | `C:L1335` | `r41_4br_sf_m704_attack` 3 static calls + `return` | unconditional PC/lr/FSM circuit | PC(64b), `lr`(64b), FSM(2b), `ret`(32b) | `top_level_call_ctrl_bool` (`3,366` g) |

## 7. Verbatim Freestanding C99 Source (`r41_4br_sf_m704.c`, SHA-256 `493b53ef12138eb0bced80ce472e0fe7e517fc73ad89c29d141dcf63b076c166`)
```c
/* Freestanding C99 implementation of SHA-256 r=41 ordinary 2-block collision
 * algorithm R7: sign-flipped Route B s=26 differential path (|F_5| = 18,112,
 * opposite-sign r=19 carry cancellation, 148-bit outer family) + 4-branch
 * B0..B3 hoisted F_15_SUPER(c19=0,c26=0) x F_14_sub0 + 4-DW12 (8-coset F_13[96])
 * + iterative zero-recursion rch_iter_next (zero sols[16] cap, shared
 * P1_CAP_RCH_NODES_WIN = 2^32) + M_max=704 disjoint 14-stage ab=11 Bloom Phase 2
 * (sha256-r41-prefix-v1).
 *
 * Differential path design credit: b7af411c-baf7-48e7-ad2a-70ad710a9bb4.
 *
 * Build verification:
 *   clang -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables \
 *         -fno-unwind-tables -fno-jump-tables -Wall -Wextra -Werror -Wshadow \
 *         -Wframe-larger-than=4096 -c r41_4br_sf_m704.c -o r41_4br_sf_m704.o
 * External symbol: independent_uniform_random256 (0 gates in collision-gates-v3).
 * Zero stack-local arrays, zero variable shifts, zero floating-point, zero libc.
 */
#include <stdint.h>

extern void independent_uniform_random256(uint32_t out[8]);

/* ===================== Compile-Time Parameters & Caps ===================== */
#define R41_M_MAX           704u
#define R41_BL_STAGES       14u
#define R41_BL_WORDS        64u     /* 64 * 32 = 2048 bits (ab = 6 over w=32) */
#define R41_HT_SIZE         2048u   /* ab = 11 open-addressing hash table */
#define R41_HT_MASK         2047u
#define R41_HT_MAX_PROBE    32u

/* Phase-1 window budget: P1_G_WIN_HI * P1_G_WIN_LO windows of 2^36 outers each
 * Locked with +1.00 b H4 reserve (rho >= 0.50), H5 rho_w = 0.635, and eq14/out = 3.6854
 * (131k-outer live bootstrap 99% LCB) for lam_eff = 535.0 */
#define R41_P1_WIN_OUTERS   68719476736ULL          /* 2^36 outers/window */
#define R41_P1_G_WIN_HI     274877906944ULL         /* 2^38 */
#define R41_P1_G_WIN_LO     108180243033ULL         /* P1_G_WIN = 29,736,358,777,604,278,321,152 */

/* Program-enforced Phase-1 per-window caps with whole-unit per-outer B_det */
#define P1_BDET_W15         1048576u                /* 2^20 max b15 steps/outer */
#define P1_BDET_PASS        1048576u                /* 2^20 max par==0 steps/outer */
#define P1_BDET_EQ14        65536u                  /* 2^16 max eq14 leaves/outer */
#define P1_CAP_W15          112150186033152ULL      /* 1632 * 2^36 (mean 1590.8) */
#define P1_CAP_PASS         79164837199872ULL       /* 1152 * 2^36 (mean 1106.5) */
#define P1_CAP_EQ14         292057776128ULL         /* 4.25 * 2^36 (8.4M-outer C mean 4.0016; sized @ 3.6854 LCB) */
#define P1_CAP_F13_LO7      292057776128ULL         /* 4.25 * 2^36 (8.4M-outer C mean 4.0016 (w13,dw12) calls/outer) */
#define P1_CAP_W13          16384u                  /* mean 8,192/win */
#define P1_CAP_W12          128u                    /* mean 3.515/win */
#define P1_CAP_C1           8u                      /* mean 1.10e-4/win */
#define P1_CAP_C2_GLOBAL    131941395333120ULL      /* global cap (~2^46.9, >16x unreserved mean @ eq14=4.0016) */
#define P1_CAP_RCH_NODES_WIN 4294967296ULL          /* 2^32 shared loop iters/win (unconditional inc; uniform hm=1 mean 98.2757 -> Markov <= 1.874e-4) */
#define P1_CAP_W9_SOLS      64u                     /* max W[9] sols per C2 hit (H5 measured kept64=0.9950) */
#define P1_CAP_W8_SOLS      64u                     /* max W[8] sols per W[9] sol (H5 measured kept64=0.9951) */
#define P1_CAP_W7_SOLS      128u                    /* max W[7] sols per W[8] sol (H5 measured kept128=0.8047) */
#define P1_CAP_INS_ATTEMPTS 1024u                   /* max insert_core_r41 attempts (M_max=704 + 320 spare) */

/* Phase-2 macro budget (K_MACRO = 2^32 draws/macro; locked for Panjer p_s18 >= 0.395 on 48-way Bonf+HT) */
#define R41_P2_G_MAC_HI     1099511627776ULL        /* 2^40 */
#define R41_P2_G_MAC_LO     3505071885252ULL        /* P2_G_MAC = 3,853,867,294,025,319,607,959,552 */

/* Program-enforced Phase-2 per-macro 14-stage Bloom/HT/match caps (McDiarmid p_hi = 0.322953, 14-stage union 7.03e-5) */
#define P2_CAP_BL1          1393819648u
#define P2_CAP_BL2          451805184u
#define P2_CAP_BL3          146931712u
#define P2_CAP_BL4          48037888u
#define P2_CAP_BL5          15859712u
#define P2_CAP_BL6          5373952u
#define P2_CAP_BL7          1835008u
#define P2_CAP_BL8          720896u
#define P2_CAP_BL9          327680u
#define P2_CAP_BL10         196608u
#define P2_CAP_BL11         131072u
#define P2_CAP_BL12         131072u
#define P2_CAP_BL13         131072u
#define P2_CAP_HT           131072u
#define P2_CAP_HT_PROBES    262144u
#define P2_CAP_MATCH        2048u                   /* 2.91x mean (704) */
#define P2_CAP_F5           12u                     /* mean 0.00297/macro */

/* Fixed FIPS-180-4 SHA-256 constants (target specification) */
static const uint32_t SHA256_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const uint32_t SHA256_K[41] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u,
    0xa2bfe8a1u
};

/* Sign-flipped Route B s=26 differential path constants (credit: b7af411c) */
#define DW17_CONST          0x80000000u
#define DW16_CONST          0xeeffe000u
#define DW15_CONST          0x09fe0000u
#define DW14_B0             0x7eabbe80u
#define DW13_CONST          0x20c810a2u
#define DW12_REF            0xffdfd000u
#define DW12_TWIN_E05       0xffe05000u
#define DW12_TWIN_E03       0xffe03000u
#define DW12_TWIN_DFB       0xffdfb000u
#define DW11_CONST          0x0c03b9a8u
#define DS0_W12_TGT         0xf3fc4658u     /* -DW11_CONST */
#define K40_PLUS_IV0        0x0cc9cf08u     /* (0xa2bfe8a1u + 0x6a09e667u) mod 2^32 */

/* b7 outer 148-bit free family constants */
#define B7_RCA              0x0b4d133cu
#define B7_RCE              0x8aa5001au
#define B7_RW17             0x9f925b84u
#define B7_RW16             0xfd0c39adu
#define B7_A18_CONST        0xaadf6ec0u     /* B7_RCA + B7_RW17 */
#define B7_E18_CONST        0x2a375b9eu     /* B7_RCE + B7_RW17 */
#define B7_CXA              0xa2140240u
#define B7_MA19             0x22140240u
#define B7_A1_19            0x02000040u
#define B7_A2_19            0x20140200u
#define B7_ME20             0x00082200u
#define B7_E1_20            0x00000200u
#define B7_E2_20            0x00082000u
#define B7_ME19             0x20040200u
#define B7_DE18             0x7ffffe00u
#define B7_C0M              0x58a91495u
#define B7_C0V              0x50081084u
#define B7_C2M              0x50a11494u
#define B7_C2V              0x40001084u
#define B7_C4V              0x40000200u

/* F_13[96] 8-coset partition for DW13 = 0x20c810a2 across 4 DW12 values:
 * Group A (lo7 in {0x78,0x79,0x7c,0x7d}) -> targets {0x3f6000, 0x3fe000, 0x406000} (ffdfd/ffe05)
 * Group B (lo7 in {0x70,0x71,0x74,0x75}) -> targets {0x3fa000, 0x402000, 0x40a000} (ffe03/ffdfb)
 * Each target-slice within a coset has 4 words generated by {F13_G1, F13_G2} (0 mod 128). */
#define F13_G1              0x00000080u
#define F13_G2              0x00440000u
/* Group A bases: [coset][0=3f6000, 1=3fe000, 2=406000] */
#define F13_A0_T0 0x8f387c78u
#define F13_A0_T1 0x8f3a7c78u
#define F13_A0_T2 0x8fbc7c78u
#define F13_A1_T0 0x8f3a7479u
#define F13_A1_T1 0x8f387479u
#define F13_A1_T2 0x8fbe7479u
#define F13_A2_T0 0xcfb87e7cu
#define F13_A2_T1 0xcfba7e7cu
#define F13_A2_T2 0xcf3c7e7cu
#define F13_A3_T0 0xcfba767du
#define F13_A3_T1 0xcfb8767du
#define F13_A3_T2 0xcf3e767du
/* Group B bases: [coset][0=3fa000, 1=402000, 2=40a000] */
#define F13_B0_T0 0x0f3a7870u
#define F13_B0_T1 0x0fbc7870u
#define F13_B0_T2 0x0fbe7870u
#define F13_B1_T0 0x0f387071u
#define F13_B1_T1 0x0fbe7071u
#define F13_B1_T2 0x0fbc7071u
#define F13_B2_T0 0x4fba7a74u
#define F13_B2_T1 0x4f3c7a74u
#define F13_B2_T2 0x4f3e7a74u
#define F13_B3_T0 0x4fb87275u
#define F13_B3_T1 0x4f3e7275u
#define F13_B3_T2 0x4f3c7275u

/* ===================== Static .bss Storage (Zero Local Arrays) ============ */
/* Core bank: M_max = 704 (ab=10) -> 25 * 4 * 704 = 70,400 B (incl. g_c_dw12!) */
static uint32_t g_c_a0[R41_M_MAX];
static uint32_t g_c_s7_a7[R41_M_MAX];
static uint32_t g_c_s7_a6[R41_M_MAX];
static uint32_t g_c_s7_a5[R41_M_MAX];
static uint32_t g_c_s7_a4[R41_M_MAX];
static uint32_t g_c_s7_e7[R41_M_MAX];
static uint32_t g_c_s7_e6[R41_M_MAX];
static uint32_t g_c_s7_e5[R41_M_MAX];
static uint32_t g_c_s7_e4[R41_M_MAX];
static uint32_t g_c_w7[R41_M_MAX];
static uint32_t g_c_w8[R41_M_MAX];
static uint32_t g_c_w9[R41_M_MAX];
static uint32_t g_c_w10[R41_M_MAX];
static uint32_t g_c_w11[R41_M_MAX];
static uint32_t g_c_w12[R41_M_MAX];
static uint32_t g_c_w13[R41_M_MAX];
static uint32_t g_c_w14[R41_M_MAX];
static uint32_t g_c_w15[R41_M_MAX];
static uint32_t g_c_dw7[R41_M_MAX];
static uint32_t g_c_dw8[R41_M_MAX];
static uint32_t g_c_dw9[R41_M_MAX];
static uint32_t g_c_dw10[R41_M_MAX];
static uint32_t g_c_dw12[R41_M_MAX];
static uint32_t g_c_br[R41_M_MAX];
static uint32_t g_c_a1[R41_M_MAX];

/* 14-stage disjoint Bloom filter: 14 * 64 * 4 B = 3,584 B (each stage ab=6, w=32) */
static uint32_t g_bl0[R41_BL_WORDS];
static uint32_t g_bl1[R41_BL_WORDS];
static uint32_t g_bl2[R41_BL_WORDS];
static uint32_t g_bl3[R41_BL_WORDS];
static uint32_t g_bl4[R41_BL_WORDS];
static uint32_t g_bl5[R41_BL_WORDS];
static uint32_t g_bl6[R41_BL_WORDS];
static uint32_t g_bl7[R41_BL_WORDS];
static uint32_t g_bl8[R41_BL_WORDS];
static uint32_t g_bl9[R41_BL_WORDS];
static uint32_t g_bl10[R41_BL_WORDS];
static uint32_t g_bl11[R41_BL_WORDS];
static uint32_t g_bl12[R41_BL_WORDS];
static uint32_t g_bl13[R41_BL_WORDS];

/* Open-addressing hash table for exact A0_req lookup (ab=11) */
static uint32_t g_ht_a0[R41_HT_SIZE];                /* ab=11, 8,192 B */
static uint16_t g_ht_idx[R41_HT_SIZE];               /* ab=11, 4,096 B */

/* Three non-aliasing iterative zero-recursion rch_iter_next static stacks (ab=6 each) */
typedef struct {
    uint32_t b[33], w[33], bw_c[33], cy_e[33], bw_ka[33], nwb[33];
    int32_t  c_eq[33];
    int32_t  sp;
    uint32_t E, Ep, F, Fp, C, dE, M, Mp, N, Np, K_a, has_maj, tgt;
} rch_iter_t;

static rch_iter_t g_rch12;
static rch_iter_t g_rch11;
static rch_iter_t g_rch10;

/* Scratch & output buffers (static .bss, zero stack-local arrays) */
static uint32_t g_ncores;
static uint32_t g_p1_ins_attempts;
static uint32_t g_rnd[8];                            /* ab=3, 32 B */
static uint32_t g_b0_w[16];                          /* ab=4, 64 B */
static uint32_t g_w_sched[64];                       /* ab=6, 256 B */
static uint32_t g_m1_w[16];                          /* ab=4, 64 B */
static uint32_t g_m1p_w[16];                         /* ab=4, 64 B */
static uint32_t g_pad_w[16];                         /* ab=4, 64 B */
static uint32_t g_cv1[8];                            /* ab=3, 32 B */
static uint32_t g_cv2[8];                            /* ab=3, 32 B */
static uint32_t g_dig0[8];                           /* ab=3, 32 B */
static uint32_t g_dig1[8];                           /* ab=3, 32 B */

/* Output colliding 128-byte messages (256 B total) */
uint8_t g_r41_out_m0[128];
uint8_t g_r41_out_m1[128];

typedef struct {
    uint32_t C15, C15p, T1_11, T1_11p, C14, C14p, K10, K10p;
    uint32_t DCONST0, DCONST1, DCONST2, DCONST3;
    uint32_t E14, E14p, E13, E13p, A12, A12p, A11, A11p, A10, A10p, A9, A9p;
    uint32_t T1_13, T1_13p, T1_12, T1_12p, C13_base, C13p_base;
    /* Precomputed outer-invariant bit-planes */
    uint32_t CH14_0, CH14p_0, NE14, NE14p, NE13, NE13p;
    uint32_t MJ10_0, MJ10_X, MJ10p_0, MJ10p_X;
    /* Per-outer split (6+15)-bit pure-Boolean step counters */
    uint32_t u_w15_lo, u_w15_hi, u_pass_lo, u_pass_hi, u_eq14;
    /* Per-window & global caps */
    uint64_t c_w15, c_pass, c_eq14, c_f13_lo7, c_c2_global, c_rch_nodes;
    uint32_t c_w13, c_w12, c_c1;
} p1_ctx_t;

static p1_ctx_t g_p1;

/* ===================== Bitwise & Constant-Shift Helpers =================== */
static inline uint32_t ror32_2(uint32_t x)  { return (x >> 2u)  | (x << 30u); }
static inline uint32_t ror32_6(uint32_t x)  { return (x >> 6u)  | (x << 26u); }
static inline uint32_t ror32_7(uint32_t x)  { return (x >> 7u)  | (x << 25u); }
static inline uint32_t ror32_11(uint32_t x) { return (x >> 11u) | (x << 21u); }
static inline uint32_t ror32_13(uint32_t x) { return (x >> 13u) | (x << 19u); }
static inline uint32_t ror32_17(uint32_t x) { return (x >> 17u) | (x << 15u); }
static inline uint32_t ror32_18(uint32_t x) { return (x >> 18u) | (x << 14u); }
static inline uint32_t ror32_19(uint32_t x) { return (x >> 19u) | (x << 13u); }
static inline uint32_t ror32_22(uint32_t x) { return (x >> 22u) | (x << 10u); }
static inline uint32_t ror32_25(uint32_t x) { return (x >> 25u) | (x << 7u);  }

static inline uint32_t S0(uint32_t x) { return ror32_2(x) ^ ror32_13(x) ^ ror32_22(x); }
static inline uint32_t S1(uint32_t x) { return ror32_6(x) ^ ror32_11(x) ^ ror32_25(x); }
static inline uint32_t s0(uint32_t x) { return ror32_7(x) ^ ror32_18(x) ^ (x >> 3u);   }
static inline uint32_t s1(uint32_t x) { return ror32_17(x) ^ ror32_19(x) ^ (x >> 10u); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return g ^ (e & (f ^ g)); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return b ^ ((a ^ b) & (c ^ b)); }

/* ===================== Direct Boolean Netlist Primitives ================== */
static inline uint32_t bool_mux1(uint32_t s, uint32_t a, uint32_t b) {
    return a ^ (s & (b ^ a)); /* 3 gates: 2 XOR + 1 AND */
}

/* Exact 32-to-1 MUX bit extraction (31 1-bit MUXes = 93 gates, 0 var shifts) */
static inline uint32_t bool_get_bit32(uint32_t w, uint32_t b5) {
    uint32_t s0b = b5 & 1u, s1b = (b5 >> 1u) & 1u, s2b = (b5 >> 2u) & 1u;
    uint32_t s3b = (b5 >> 3u) & 1u, s4b = (b5 >> 4u) & 1u;
    uint32_t m0  = bool_mux1(s0b, (w >> 0u)&1u,  (w >> 1u)&1u);
    uint32_t m1  = bool_mux1(s0b, (w >> 2u)&1u,  (w >> 3u)&1u);
    uint32_t m2  = bool_mux1(s0b, (w >> 4u)&1u,  (w >> 5u)&1u);
    uint32_t m3  = bool_mux1(s0b, (w >> 6u)&1u,  (w >> 7u)&1u);
    uint32_t m4  = bool_mux1(s0b, (w >> 8u)&1u,  (w >> 9u)&1u);
    uint32_t m5  = bool_mux1(s0b, (w >> 10u)&1u, (w >> 11u)&1u);
    uint32_t m6  = bool_mux1(s0b, (w >> 12u)&1u, (w >> 13u)&1u);
    uint32_t m7  = bool_mux1(s0b, (w >> 14u)&1u, (w >> 15u)&1u);
    uint32_t m8  = bool_mux1(s0b, (w >> 16u)&1u, (w >> 17u)&1u);
    uint32_t m9  = bool_mux1(s0b, (w >> 18u)&1u, (w >> 19u)&1u);
    uint32_t m10 = bool_mux1(s0b, (w >> 20u)&1u, (w >> 21u)&1u);
    uint32_t m11 = bool_mux1(s0b, (w >> 22u)&1u, (w >> 23u)&1u);
    uint32_t m12 = bool_mux1(s0b, (w >> 24u)&1u, (w >> 25u)&1u);
    uint32_t m13 = bool_mux1(s0b, (w >> 26u)&1u, (w >> 27u)&1u);
    uint32_t m14 = bool_mux1(s0b, (w >> 28u)&1u, (w >> 29u)&1u);
    uint32_t m15 = bool_mux1(s0b, (w >> 30u)&1u, (w >> 31u)&1u);
    uint32_t n0 = bool_mux1(s1b, m0, m1),   n1 = bool_mux1(s1b, m2, m3);
    uint32_t n2 = bool_mux1(s1b, m4, m5),   n3 = bool_mux1(s1b, m6, m7);
    uint32_t n4 = bool_mux1(s1b, m8, m9),   n5 = bool_mux1(s1b, m10, m11);
    uint32_t n6 = bool_mux1(s1b, m12, m13), n7 = bool_mux1(s1b, m14, m15);
    uint32_t p0 = bool_mux1(s2b, n0, n1),   p1 = bool_mux1(s2b, n2, n3);
    uint32_t p2 = bool_mux1(s2b, n4, n5),   p3 = bool_mux1(s2b, n6, n7);
    uint32_t q0 = bool_mux1(s3b, p0, p1),   q1 = bool_mux1(s3b, p2, p3);
    return bool_mux1(s4b, q0, q1);
}

static inline uint32_t bitmask32_fixed(uint32_t b5) {
    uint32_t x = 1u;
    uint32_t m0 = 0u - (b5 & 1u);         x = x ^ (m0 & (x ^ (x << 1u)));
    uint32_t m1 = 0u - ((b5 >> 1u) & 1u); x = x ^ (m1 & (x ^ (x << 2u)));
    uint32_t m2 = 0u - ((b5 >> 2u) & 1u); x = x ^ (m2 & (x ^ (x << 4u)));
    uint32_t m3 = 0u - ((b5 >> 3u) & 1u); x = x ^ (m3 & (x ^ (x << 8u)));
    uint32_t m4 = 0u - ((b5 >> 4u) & 1u); x = x ^ (m4 & (x ^ (x << 16u)));
    return x;
}

static inline void bl_set(uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    bl[(idx11 >> 5u) & 63u] |= bitmask32_fixed(idx11 & 31u);
}

static inline uint32_t bl_test(const uint32_t bl[R41_BL_WORDS], uint32_t idx11) {
    return bool_get_bit32(bl[(idx11 >> 5u) & 63u], idx11 & 31u);
}

static inline uint32_t bool_inc6(uint32_t x, uint32_t *carry_out) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u; r|=(b^c)<<0u; c&=b;
    b=(x>>1u)&1u; r|=(b^c)<<1u; c&=b;
    b=(x>>2u)&1u; r|=(b^c)<<2u; c&=b;
    b=(x>>3u)&1u; r|=(b^c)<<3u; c&=b;
    b=(x>>4u)&1u; r|=(b^c)<<4u; c&=b;
    b=(x>>5u)&1u; r|=(b^c)<<5u; c&=b;
    *carry_out = c;
    return r;
}

static inline uint32_t bool_inc15(uint32_t x) {
    uint32_t r = 0u, c = 1u, b;
    b=(x>>0u)&1u;  r|=(b^c)<<0u;  c&=b;
    b=(x>>1u)&1u;  r|=(b^c)<<1u;  c&=b;
    b=(x>>2u)&1u;  r|=(b^c)<<2u;  c&=b;
    b=(x>>3u)&1u;  r|=(b^c)<<3u;  c&=b;
    b=(x>>4u)&1u;  r|=(b^c)<<4u;  c&=b;
    b=(x>>5u)&1u;  r|=(b^c)<<5u;  c&=b;
    b=(x>>6u)&1u;  r|=(b^c)<<6u;  c&=b;
    b=(x>>7u)&1u;  r|=(b^c)<<7u;  c&=b;
    b=(x>>8u)&1u;  r|=(b^c)<<8u;  c&=b;
    b=(x>>9u)&1u;  r|=(b^c)<<9u;  c&=b;
    b=(x>>10u)&1u; r|=(b^c)<<10u; c&=b;
    b=(x>>11u)&1u; r|=(b^c)<<11u; c&=b;
    b=(x>>12u)&1u; r|=(b^c)<<12u; c&=b;
    b=(x>>13u)&1u; r|=(b^c)<<13u; c&=b;
    b=(x>>14u)&1u; r|=(b^c)<<14u;
    return r;
}

static inline uint32_t bool_add7(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s;
}

static inline uint32_t bool_sub7(uint32_t x, uint32_t y) {
    uint32_t ny = (~y) & 127u, s = 0u, c = 1u;
    uint32_t x0=(x>>0u)&1u, y0=(ny>>0u)&1u, t0=x0^y0; s |= (t0^c)<<0u; c = (x0&y0)|(t0&c);
    uint32_t x1=(x>>1u)&1u, y1=(ny>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(ny>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(ny>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(ny>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(ny>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(ny>>6u)&1u; s |= (x6^y6^c)<<6u;
    return s;
}

/* Exact 7-bit Boolean early-reject for dA5 & 127u (identical across all 4 DW12 values!) */
static inline uint32_t bool_f13_lo7_nz(uint32_t w7,
                                       uint32_t c13_7, uint32_t c13p_7,
                                       uint32_t ka6_7, uint32_t ka6p_7,
                                       uint32_t e12_7, uint32_t e11_7, uint32_t e12p_7, uint32_t e11p_7,
                                       uint32_t a8_7,  uint32_t a7_7,  uint32_t a8p_7,  uint32_t a7p_7,
                                       uint32_t dck_7) {
    uint32_t wp7  = bool_add7(w7, DW13_CONST & 127u);
    uint32_t e10  = bool_sub7(c13_7,  w7);
    uint32_t e10p = bool_sub7(c13p_7, wp7);
    uint32_t a6   = bool_sub7(e10,  ka6_7);
    uint32_t a6p  = bool_sub7(e10p, ka6p_7);
    uint32_t ch0  = (e10  ^ (e12_7  & (e11_7  ^ e10)))  & 127u;
    uint32_t ch1  = (e10p ^ (e12p_7 & (e11p_7 ^ e10p))) & 127u;
    uint32_t dch  = bool_sub7(ch1, ch0);
    uint32_t mj0  = (a7_7  ^ ((a8_7  ^ a7_7)  & (a6  ^ a7_7)))  & 127u;
    uint32_t mj1  = (a7p_7 ^ ((a8p_7 ^ a7p_7) & (a6p ^ a7p_7))) & 127u;
    uint32_t dmj  = bool_sub7(mj1, mj0);
    uint32_t da5  = bool_add7(bool_sub7(dck_7, dch), dmj);
    return ((da5>>0u)|(da5>>1u)|(da5>>2u)|(da5>>3u)|(da5>>4u)|(da5>>5u)|(da5>>6u)) & 1u;
}

static inline uint32_t bool_add11(uint32_t x, uint32_t y) {
    uint32_t s = 0u, c = 0u;
    uint32_t x0=(x>>0u)&1u, y0=(y>>0u)&1u; s |= (x0^y0)<<0u; c = x0&y0;
    uint32_t x1=(x>>1u)&1u, y1=(y>>1u)&1u, t1=x1^y1; s |= (t1^c)<<1u; c = (x1&y1)|(t1&c);
    uint32_t x2=(x>>2u)&1u, y2=(y>>2u)&1u, t2=x2^y2; s |= (t2^c)<<2u; c = (x2&y2)|(t2&c);
    uint32_t x3=(x>>3u)&1u, y3=(y>>3u)&1u, t3=x3^y3; s |= (t3^c)<<3u; c = (x3&y3)|(t3&c);
    uint32_t x4=(x>>4u)&1u, y4=(y>>4u)&1u, t4=x4^y4; s |= (t4^c)<<4u; c = (x4&y4)|(t4&c);
    uint32_t x5=(x>>5u)&1u, y5=(y>>5u)&1u, t5=x5^y5; s |= (t5^c)<<5u; c = (x5&y5)|(t5&c);
    uint32_t x6=(x>>6u)&1u, y6=(y>>6u)&1u, t6=x6^y6; s |= (t6^c)<<6u; c = (x6&y6)|(t6&c);
    uint32_t x7=(x>>7u)&1u, y7=(y>>7u)&1u, t7=x7^y7; s |= (t7^c)<<7u; c = (x7&y7)|(t7&c);
    uint32_t x8=(x>>8u)&1u, y8=(y>>8u)&1u, t8=x8^y8; s |= (t8^c)<<8u; c = (x8&y8)|(t8&c);
    uint32_t x9=(x>>9u)&1u, y9=(y>>9u)&1u, t9=x9^y9; s |= (t9^c)<<9u; c = (x9&y9)|(t9&c);
    uint32_t x10=(x>>10u)&1u, y10=(y>>10u)&1u; s |= (x10^y10^c)<<10u;
    return s;
}

static inline uint32_t bool_r40_a0_lo11(uint32_t a, uint32_t b, uint32_t c,
                                        uint32_t e, uint32_t f, uint32_t g, uint32_t h,
                                        uint32_t w38, uint32_t w33, uint32_t w25, uint32_t w24) {
    uint32_t s1_38 = (ror32_17(w38) ^ ror32_19(w38) ^ (w38 >> 10u)) & 2047u;
    uint32_t s0_25 = (ror32_7(w25)  ^ ror32_18(w25) ^ (w25 >> 3u))  & 2047u;
    uint32_t w40_l = bool_add11(bool_add11(s1_38, w33 & 2047u),
                                bool_add11(s0_25, w24 & 2047u));
    uint32_t S1_e  = (ror32_6(e) ^ ror32_11(e) ^ ror32_25(e)) & 2047u;
    uint32_t ch_l  = (g ^ (e & (f ^ g))) & 2047u;
    uint32_t S0_a  = (ror32_2(a) ^ ror32_13(a) ^ ror32_22(a)) & 2047u;
    uint32_t mj_l  = (b ^ ((a ^ b) & (c ^ b))) & 2047u;
    uint32_t t1_a  = bool_add11(h & 2047u, S1_e);
    uint32_t t1_b  = bool_add11(ch_l, K40_PLUS_IV0 & 2047u);
    uint32_t t1_c  = bool_add11(t1_a, t1_b);
    uint32_t t1_d  = bool_add11(t1_c, w40_l);
    uint32_t t2_l  = bool_add11(S0_a, mj_l);
    return bool_add11(t1_d, t2_l);
}

/* ===================== Full FIPS-180-4 41-Round SHA-256 =================== */
static void sha256_compress41(const uint32_t cv_in[8], const uint32_t blk[16], uint32_t cv_out[8]) {
    uint32_t i;
    for (i = 0u; i < 16u; i++) { g_w_sched[i] = blk[i]; }
    for (i = 16u; i < 41u; i++) {
        g_w_sched[i] = s1(g_w_sched[i - 2u]) + g_w_sched[i - 7u] + s0(g_w_sched[i - 15u]) + g_w_sched[i - 16u];
    }
    uint32_t a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    uint32_t e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    for (i = 0u; i < 41u; i++) {
        uint32_t t1 = h + S1(e) + ch32(e, f, g) + SHA256_K[i] + g_w_sched[i];
        uint32_t t2 = S0(a) + maj32(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

static void sha256_complete_2blk_r41(const uint32_t b0[16], const uint32_t b1[16], uint32_t digest_out[8]) {
    uint32_t i;
    sha256_compress41(SHA256_IV, b0, g_cv1);
    sha256_compress41(g_cv1, b1, g_cv2);
    g_pad_w[0] = 0x80000000u;
    for (i = 1u; i < 15u; i++) { g_pad_w[i] = 0u; }
    g_pad_w[15] = 1024u;
    sha256_compress41(g_cv2, g_pad_w, digest_out);
}

static inline void store_be32(uint8_t *dst, uint32_t v) {
    dst[0] = (uint8_t)(v >> 24u);
    dst[1] = (uint8_t)(v >> 16u);
    dst[2] = (uint8_t)(v >> 8u);
    dst[3] = (uint8_t)(v);
}

/* ===================== Phase 0: Constructive Initialization =============== */
static void phase0_init_r41(void) {
    uint32_t i;
    for (i = 0u; i < R41_BL_WORDS; i++) {
        g_bl0[i] = 0u; g_bl1[i] = 0u; g_bl2[i] = 0u; g_bl3[i] = 0u;
        g_bl4[i] = 0u; g_bl5[i] = 0u; g_bl6[i] = 0u; g_bl7[i] = 0u;
        g_bl8[i] = 0u; g_bl9[i] = 0u; g_bl10[i] = 0u; g_bl11[i] = 0u;
        g_bl12[i] = 0u; g_bl13[i] = 0u;
    }
    for (i = 0u; i < R41_HT_SIZE; i++) {
        g_ht_a0[i] = 0u;
        g_ht_idx[i] = 0xffffu;
    }
    g_ncores = 0u;
    g_p1_ins_attempts = 0u;
    g_p1.c_c2_global = 0ULL;
}

/* ===================== Phase-1 Iterative Zero-Recursion Solver ============ */
static void rch_iter_init(rch_iter_t *it, uint32_t E, uint32_t Ep, uint32_t F, uint32_t Fp,
                          uint32_t C, uint32_t dE, uint32_t M, uint32_t Mp, uint32_t N, uint32_t Np,
                          uint32_t K_a, uint32_t has_maj, uint32_t tgt) {
    it->E = E; it->Ep = Ep; it->F = F; it->Fp = Fp; it->C = C; it->dE = dE;
    it->M = M; it->Mp = Mp; it->N = N; it->Np = Np; it->K_a = K_a;
    it->has_maj = has_maj; it->tgt = tgt;
    it->sp = 0;
    it->b[0] = 0u; it->w[0] = 0u; it->bw_c[0] = 0u; it->cy_e[0] = 0u;
    it->bw_ka[0] = 0u; it->c_eq[0] = 0; it->nwb[0] = 0u;
}

static uint32_t rch_iter_next(rch_iter_t *it, uint32_t *w_out) {
    while (it->sp >= 0) {
        if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return 0u;
        g_p1.c_rch_nodes++;
        uint32_t sp = (uint32_t)it->sp;
        uint32_t wb = it->nwb[sp];
        uint32_t b = it->b[sp];
        if (b == 32u) {
            *w_out = it->w[sp];
            it->sp--;
            return 1u;
        }
        if (wb >= 2u) {
            it->sp--;
            continue;
        }
        it->nwb[sp] = wb + 1u;
        uint32_t eb  = bool_get_bit32(it->E, b),  epb = bool_get_bit32(it->Ep, b);
        uint32_t fb  = bool_get_bit32(it->F, b),  fpb = bool_get_bit32(it->Fp, b);
        uint32_t cb  = bool_get_bit32(it->C, b),  deb = bool_get_bit32(it->dE, b);
        uint32_t mb  = bool_get_bit32(it->M, b),  mpb = bool_get_bit32(it->Mp, b);
        uint32_t nb  = bool_get_bit32(it->N, b),  npb = bool_get_bit32(it->Np, b);
        uint32_t kab = bool_get_bit32(it->K_a, b), tb = bool_get_bit32(it->tgt, b);
        uint32_t bw_c = it->bw_c[sp], cy_e = it->cy_e[sp], bw_ka = it->bw_ka[sp];
        uint32_t gb     = cb ^ wb ^ bw_c;
        uint32_t nbw_c  = ((~cb & 1u) & (wb | bw_c)) | (wb & bw_c);
        uint32_t gpb    = gb ^ deb ^ cy_e;
        uint32_t ncy_e  = (gb & deb) | (gb & cy_e) | (deb & cy_e);
        uint32_t c0     = gb ^ (eb & (fb ^ gb));
        uint32_t c1     = gpb ^ (epb & (fpb ^ gpb));
        uint32_t ab     = gb ^ kab ^ bw_ka;
        uint32_t nbw_ka = ((~gb & 1u) & (kab | bw_ka)) | (kab & bw_ka);
        uint32_t m0     = it->has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)));
        uint32_t m1     = it->has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)));
        int32_t  s      = (int32_t)c1 - (int32_t)c0 - (int32_t)m1 + (int32_t)m0 - (int32_t)tb + it->c_eq[sp];
        if (s & 1) continue;
        uint32_t nsp = sp + 1u;
        it->b[nsp] = b + 1u;
        it->w[nsp] = it->w[sp] | ((0u - wb) & bitmask32_fixed(b));
        it->bw_c[nsp] = nbw_c;
        it->cy_e[nsp] = ncy_e;
        it->bw_ka[nsp] = nbw_ka;
        it->c_eq[nsp] = s >> 1;
        it->nwb[nsp] = 0u;
        it->sp = (int32_t)nsp;
    }
    return 0u;
}

/* ===================== Phase-1 Core Insertion into Bloom + HT ============= */
static void insert_core_r41(uint32_t br, uint32_t dw12,
                            uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
                            uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4,
                            uint32_t w7, uint32_t w8, uint32_t w9, uint32_t w10,
                            uint32_t w11, uint32_t w12, uint32_t w13, uint32_t w14, uint32_t w15,
                            uint32_t dw7, uint32_t dw8, uint32_t dw9, uint32_t dw10) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    g_p1_ins_attempts++;
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = S0(a4) + maj32(a4, a3, a2) - (a5 - e5);
    uint32_t a0   = S0(a3) + maj32(a3, a2, a1) - (a4 - e4);

    uint32_t h = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
    uint32_t p;
    for (p = 0u; p < R41_HT_MAX_PROBE; p++) {
        uint32_t slot = (h + p) & R41_HT_MASK;
        if (g_ht_idx[slot] == 0xffffu) {
            uint32_t ci = g_ncores;
            g_ht_a0[slot] = a0;
            g_ht_idx[slot] = (uint16_t)ci;
            g_c_a0[ci] = a0; g_c_a1[ci] = a1; g_c_br[ci] = br; g_c_dw12[ci] = dw12;
            g_c_s7_a7[ci] = a7; g_c_s7_a6[ci] = a6; g_c_s7_a5[ci] = a5; g_c_s7_a4[ci] = a4;
            g_c_s7_e7[ci] = e7; g_c_s7_e6[ci] = e6; g_c_s7_e5[ci] = e5; g_c_s7_e4[ci] = e4;
            g_c_w7[ci] = w7; g_c_w8[ci] = w8; g_c_w9[ci] = w9; g_c_w10[ci] = w10;
            g_c_w11[ci] = w11; g_c_w12[ci] = w12; g_c_w13[ci] = w13; g_c_w14[ci] = w14; g_c_w15[ci] = w15;
            g_c_dw7[ci] = dw7; g_c_dw8[ci] = dw8; g_c_dw9[ci] = dw9; g_c_dw10[ci] = dw10;
            uint32_t x0 = S0(a0), x1 = S1(a0), x2 = s0(a0), x3 = s1(a0);
            /* 14 strictly disjoint 11-bit Bloom slices across (a0, x0, x1, x2, x3) */
            bl_set(g_bl0,  a0 & 2047u);
            bl_set(g_bl1,  (a0 >> 11u) & 2047u);
            bl_set(g_bl2,  x0 & 2047u);
            bl_set(g_bl3,  (x0 >> 11u) & 2047u);
            bl_set(g_bl4,  x1 & 2047u);
            bl_set(g_bl5,  (x1 >> 11u) & 2047u);
            bl_set(g_bl6,  x2 & 2047u);
            bl_set(g_bl7,  (x2 >> 11u) & 2047u);
            bl_set(g_bl8,  x3 & 2047u);
            bl_set(g_bl9,  (x3 >> 11u) & 2047u);
            bl_set(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u));
            bl_set(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u));
            bl_set(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u));
            bl_set(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u));
            g_ncores++;
            break;
        }
    }
}

/* ===================== Phase-1 Rare Closure (eq14 -> W13..W7) ============= */
static void step_bwd_s(uint32_t a1, uint32_t a0, uint32_t b0, uint32_t c0,
                       uint32_t e1, uint32_t e0, uint32_t f0, uint32_t g0,
                       uint32_t w, uint32_t k,
                       uint32_t *d0_out, uint32_t *h0_out) {
    uint32_t t1 = a1 - (S0(a0) + maj32(a0, b0, c0));
    *d0_out = e1 - t1;
    *h0_out = t1 - S1(e0) - ch32(e0, f0, g0) - k - w;
}

static uint32_t phase1_close_w13_cand(uint32_t w15, uint32_t w14, uint32_t br, uint32_t w13, uint32_t dw12,
                                      uint32_t d5, uint32_t ds1_15, uint32_t d10, uint32_t d9, uint32_t c2_tgt,
                                      uint32_t c13, uint32_t c13p, uint32_t ka6, uint32_t ka6p,
                                      uint32_t t1_10, uint32_t t1_10p, uint32_t t2_9, uint32_t t2_9p,
                                      uint32_t a8, uint32_t a8p, uint32_t a7, uint32_t a7p,
                                      uint32_t e12, uint32_t e12p, uint32_t e11, uint32_t e11p,
                                      uint32_t dC12_ref, uint32_t dK8) {
    g_p1.c_f13_lo7++;
    uint32_t cap_sat = (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7);
    uint32_t e10   = c13  - w13;
    uint32_t e10p  = c13p - (w13 + DW13_CONST);
    uint32_t a6    = e10  - ka6;
    uint32_t a6p   = e10p - ka6p;
    uint32_t dCh12 = ch32(e12p, e11p, e10p) - ch32(e12, e11, e10);
    uint32_t dE9   = (dC12_ref - (dw12 - DW12_REF)) - dCh12;
    uint32_t dA5   = dE9 + dK8 + (maj32(a8p, a7p, a6p) - maj32(a8, a7, a6));
    if (dA5 != 0u) return cap_sat;
    g_p1.c_w13++;
    if (g_p1.c_w13 >= P1_CAP_W13) cap_sat = 1u;

    uint32_t t2_8  = S0(a8)  + maj32(a8,  a7,  a6);
    uint32_t t2_8p = S0(a8p) + maj32(a8p, a7p, a6p);
    uint32_t c12   = g_p1.T1_12  - S1(e12)  - ch32(e12,  e11,  e10)  - SHA256_K[12];
    uint32_t c12p  = g_p1.T1_12p - S1(e12p) - ch32(e12p, e11p, e10p) - SHA256_K[12];
    uint32_t dC11  = (g_p1.T1_11p - S1(e11p)) - (g_p1.T1_11 - S1(e11)) - DW11_CONST;
    uint32_t dK7   = (S0(a7p) - a8p) - (S0(a7) - a8);
    rch_iter_init(&g_rch12, e11, e11p, e10, e10p, c12, dE9,
                  a7, a7p, a6, a6p, g_p1.A9 - t2_8, 1u, dC11 + dK7);
    uint32_t w12;
    while (rch_iter_next(&g_rch12, &w12)) {
        if ((uint32_t)(s0(w12 + dw12) - s0(w12)) != DS0_W12_TGT) continue;
        uint32_t e9  = c12  - w12;
        uint32_t e9p = c12p - (w12 + dw12);
        uint32_t a5v = e9  - (g_p1.A9  - t2_8);
        uint32_t a5p = e9p - (g_p1.A9p - t2_8p);
        if (a5v != a5p) continue;
        uint32_t c11  = g_p1.T1_11  - S1(e11)  - ch32(e11,  e10,  e9)  - SHA256_K[11];
        uint32_t c11p = g_p1.T1_11p - S1(e11p) - ch32(e11p, e10p, e9p) - SHA256_K[11];
        uint32_t dE8  = c11p - c11 - DW11_CONST;
        uint32_t dA4  = dE8 + dK7 + (maj32(a7p, a6p, a5v) - maj32(a7, a6, a5v));
        if (dA4 != 0u) continue;
        if (g_p1.c_w12 >= P1_CAP_W12) continue;
        g_p1.c_w12++;

        uint32_t dC10 = (t1_10p - S1(e10p)) - (t1_10 - S1(e10)) - d10;
        uint32_t dK6  = (S0(a6p) - a7p) - (S0(a6) - a7);
        uint32_t t2_7  = S0(a7)  + maj32(a7,  a6,  a5v);
        uint32_t t2_7p = S0(a7p) + maj32(a7p, a6p, a5v);
        rch_iter_init(&g_rch11, e10, e10p, e9, e9p, c11, dE8,
                      a6, a6p, a5v, a5v, a8 - t2_7, 1u, dC10 + dK6);
        uint32_t w11;
        while (rch_iter_next(&g_rch11, &w11)) {
            if ((uint32_t)(s0(w11 + DW11_CONST) - s0(w11)) != ds1_15) continue;
            uint32_t e8  = c11  - w11;
            uint32_t e8p = c11p - (w11 + DW11_CONST);
            uint32_t a4v = e8  - (a8  - t2_7);
            uint32_t a4p = e8p - (a8p - t2_7p);
            if (a4v != a4p) continue;
            uint32_t c10  = t1_10  - S1(e10)  - ch32(e10,  e9,  e8)  - SHA256_K[10];
            uint32_t c10p = t1_10p - S1(e10p) - ch32(e10p, e9p, e8p) - SHA256_K[10];
            uint32_t dE7  = c10p - c10 - d10;
            uint32_t dA3  = dE7 + dK6 + (maj32(a6p, a5v, a4v) - maj32(a6, a5v, a4v));
            if (dA3 != 0u) continue;
            if (g_p1.c_c1 >= P1_CAP_C1) continue;
            g_p1.c_c1++;

            uint32_t t1_9  = g_p1.A10  - t2_9;
            uint32_t t1_9p = g_p1.A10p - t2_9p;
            uint32_t dC9   = (t1_9p - S1(e9p)) - (t1_9 - S1(e9)) - d9;
            rch_iter_init(&g_rch10, e9, e9p, e8, e8p, c10, dE7, 0u, 0u, 0u, 0u, 0u, 0u, dC9 - d5);
            uint32_t w10;
            while (rch_iter_next(&g_rch10, &w10)) {
                if ((uint32_t)(s0(w10 + d10) - s0(w10)) != c2_tgt) continue;
                uint32_t e7  = c10  - w10;
                uint32_t e7p = c10p - (w10 + d10);
                uint32_t c9  = t1_9  - S1(e9)  - ch32(e9,  e8,  e7)  - SHA256_K[9];
                uint32_t c9p = t1_9p - S1(e9p) - ch32(e9p, e8p, e7p) - SHA256_K[9];
                if ((uint32_t)(c9p - c9 - d9) != d5) continue;
                if (g_p1.c_c2_global >= P1_CAP_C2_GLOBAL) continue;
                g_p1.c_c2_global++;

                uint32_t t1_8  = g_p1.A9  - t2_8;
                uint32_t t1_8p = g_p1.A9p - t2_8p;
                uint32_t dC8_b = (t1_8p - S1(e8p)) - (t1_8 - S1(e8));
                uint32_t t1_7  = a8  - t2_7;
                uint32_t t1_7p = a8p - t2_7p;
                uint32_t dC7_b = (t1_7p - S1(e7p)) - (t1_7 - S1(e7));
                uint32_t n_w9 = 0u, w9 = 0u;
                do {
                    uint32_t e6  = c9 - w9;
                    uint32_t e6p = e6 + d5;
                    uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
                    uint32_t dE5 = dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8;
                    if (dE5 == 0u) {
                        n_w9++;
                        uint32_t c8  = t1_8 - S1(e8) - ch32(e8, e7, e6) - SHA256_K[8];
                        uint32_t n_w8 = 0u, w8 = 0u;
                        do {
                            uint32_t e5  = c8 - w8;
                            uint32_t dw7 = (0u - DW16_CONST) - (s0(w8 + dw8) - s0(w8));
                            uint32_t dE4 = dC7_b - (ch32(e7p, e6p, e5) - ch32(e7, e6, e5)) - dw7;
                            if (dE4 == 0u) {
                                n_w8++;
                                uint32_t c7 = t1_7 - S1(e7) - ch32(e7, e6, e5) - SHA256_K[7];
                                uint32_t tgt_dch6 = (e7p - e7) - (S1(e6p) - S1(e6));
                                uint32_t n_w7 = 0u, w7 = 0u;
                                do {
                                    if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == (0u - DW15_CONST)) {
                                        uint32_t e4 = c7 - w7;
                                        if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt_dch6) {
                                            n_w7++;
                                            insert_core_r41(br, dw12, a7, a6, a5v, a4v, e7, e6, e5, e4,
                                                            w7, w8, w9, w10, w11, w12, w13, w14, w15,
                                                            dw7, dw8, d9, d10);
                                            if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return 1u;
                                        }
                                    }
                                    w7++;
                                } while (w7 != 0u && n_w7 < P1_CAP_W7_SOLS);
                            }
                            w8++;
                        } while (w8 != 0u && n_w8 < P1_CAP_W8_SOLS);
                    }
                    w9++;
                } while (w9 != 0u && n_w9 < P1_CAP_W9_SOLS);
            }
        }
    }
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) cap_sat = 1u;
    return cap_sat;
}

#define TRY_W13(WVAL, DW12V) do { \
    if (phase1_close_w13_cand(w15,w14,br,(WVAL),(DW12V), d5,ds1_15,d10,d9,c2_tgt, c13,c13p,ka6,ka6p, t1_10,t1_10p,t2_9,t2_9p, a8,a8p,a7,a7p, e12,e12p,e11,e11p, dC12_ref,dK8)) return; \
} while (0)

#define F13_COSET_TRY_4(T0, T1, T2, D_T0, D_T1A, D_T1B, D_T2) do { \
    if (!bool_f13_lo7_nz((T0) & 127u, c13_7, c13p_7, ka6_7, ka6p_7, \
                         e12_7, e11_7, e12p_7, e11p_7, a8_7, a7_7, a8p_7, a7p_7, dck_7)) { \
        uint32_t _w; \
        _w = (T0); TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); _w ^= F13_G2; TRY_W13(_w, D_T0); _w ^= F13_G1; TRY_W13(_w, D_T0); \
        _w = (T1); TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w ^= F13_G2; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); _w ^= F13_G1; TRY_W13(_w, D_T1A); TRY_W13(_w, D_T1B); \
        _w = (T2); TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); _w ^= F13_G2; TRY_W13(_w, D_T2); _w ^= F13_G1; TRY_W13(_w, D_T2); \
    } \
} while (0)

static void phase1_close_eq14_hit(uint32_t w15, uint32_t w14, uint32_t br) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_f13_lo7 >= P1_CAP_F13_LO7) return;
    if (g_p1.c_w13 >= P1_CAP_W13) return;
    if (g_p1.c_rch_nodes >= P1_CAP_RCH_NODES_WIN) return;
    uint32_t db  = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t d5  = 0u - d14;
    uint32_t ds1_15 = s1(w15 + DW15_CONST) - s1(w15);
    uint32_t d10 = 0x80000000u - ds1_15;
    uint32_t ds1_14 = s1(w14 + d14) - s1(w14);
    uint32_t d9  = DW16_CONST - ds1_14;
    uint32_t c2_tgt = ds1_14 - DW16_CONST;

    uint32_t e12  = g_p1.C15  - w15;
    uint32_t e12p = g_p1.C15p - (w15 + DW15_CONST);
    uint32_t e11  = g_p1.C14  - ch32(g_p1.E14,  g_p1.E13,  e12)  - w14;
    uint32_t e11p = g_p1.C14p - ch32(g_p1.E14p, g_p1.E13p, e12p) - (w14 + d14);
    uint32_t c13  = g_p1.C13_base  - ch32(g_p1.E13,  e12,  e11);
    uint32_t c13p = g_p1.C13p_base - ch32(g_p1.E13p, e12p, e11p);
    uint32_t a8   = e12  - g_p1.T1_11;
    uint32_t a8p  = e12p - g_p1.T1_11p;
    uint32_t t1_10  = g_p1.A11  - (S0(g_p1.A10)  + maj32(g_p1.A10,  g_p1.A9,  a8));
    uint32_t t1_10p = g_p1.A11p - (S0(g_p1.A10p) + maj32(g_p1.A10p, g_p1.A9p, a8p));
    uint32_t a7   = e11  - t1_10;
    uint32_t a7p  = e11p - t1_10p;
    uint32_t t2_9  = S0(g_p1.A9)  + maj32(g_p1.A9,  a8,  a7);
    uint32_t t2_9p = S0(g_p1.A9p) + maj32(g_p1.A9p, a8p, a7p);
    uint32_t ka6 = g_p1.A10 - t2_9, ka6p = g_p1.A10p - t2_9p;
    uint32_t dC12_ref = (g_p1.T1_12p - S1(e12p)) - (g_p1.T1_12 - S1(e12)) - DW12_REF;
    uint32_t dK8 = (S0(a8p) - g_p1.A9p) - (S0(a8) - g_p1.A9);
    uint32_t dck_7 = (dC12_ref + dK8) & 127u;
    uint32_t c13_7 = c13 & 127u, c13p_7 = c13p & 127u, ka6_7 = ka6 & 127u, ka6p_7 = ka6p & 127u;
    uint32_t e12_7 = e12 & 127u, e11_7 = e11 & 127u, e12p_7 = e12p & 127u, e11p_7 = e11p & 127u;
    uint32_t a8_7  = a8  & 127u, a7_7  = a7  & 127u, a8p_7  = a8p  & 127u, a7p_7  = a7p  & 127u;

    /* 8-coset lo7 early-reject over all 96 F_13 words (128 (w13, dw12) pairs; 0 B memory reads!) */
    F13_COSET_TRY_4(F13_A0_T0, F13_A0_T1, F13_A0_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A1_T0, F13_A1_T1, F13_A1_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A2_T0, F13_A2_T1, F13_A2_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_A3_T0, F13_A3_T1, F13_A3_T2, DW12_TWIN_E05, DW12_REF, DW12_TWIN_E05, DW12_REF);
    F13_COSET_TRY_4(F13_B0_T0, F13_B0_T1, F13_B0_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B1_T0, F13_B1_T1, F13_B1_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B2_T0, F13_B2_T1, F13_B2_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
    F13_COSET_TRY_4(F13_B3_T0, F13_B3_T1, F13_B3_T2, DW12_TWIN_E03, DW12_TWIN_E03, DW12_TWIN_DFB, DW12_TWIN_DFB);
}

/* ===================== Phase-1 32-Level Pure-Boolean Hoisted DFS ========== */
static void dfs_b32(uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) {
    (void)ce12; (void)cw15p; (void)ce12p; (void)ca8; (void)ca8p;
    (void)be11; (void)cw14p; (void)be11p; (void)ca7; (void)ca7p; (void)ceq_u;
    if (g_p1.u_eq14 >= P1_BDET_EQ14) {
        g_p1.u_pass_hi = (1u << 14u); g_p1.u_pass_lo = 0u;
        g_p1.u_w15_hi  = (1u << 14u); g_p1.u_w15_lo  = 0u;
        return;
    }
    g_p1.u_eq14++;
    uint32_t b1 = ((w14 >> 20u) & 1u) ^ 1u;
    uint32_t b0 = ((w14 >> 24u) & 1u) ^ 1u;
    phase1_close_eq14_hit(w15, w14, (b0 << 1u) | b1);
}

static inline uint32_t bool_sub3_borrow(uint32_t c, uint32_t x, uint32_t y, uint32_t bin) {
    uint32_t b0 = bin & 1u, b1 = (bin >> 1u) & 1u;
    uint32_t xy = x ^ y;
    uint32_t s0_b = xy ^ b0;
    uint32_t c0_b = (x & y) | (xy & b0);
    uint32_t nc   = c ^ 1u;
    uint32_t c1_b = s0_b & nc;
    uint32_t r0   = c0_b ^ b1 ^ c1_b;
    uint32_t r1   = (c0_b & b1) | ((c0_b ^ b1) & c1_b);
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_add4_carry(uint32_t e11, uint32_t km_s, uint32_t km_c, uint32_t ca7) {
    uint32_t c0 = ca7 & 1u, c1 = (ca7 >> 1u) & 1u;
    uint32_t ek = e11 ^ km_s;
    uint32_t cy = (e11 & km_s) | (ek & c0);
    uint32_t t  = km_c ^ c1;
    uint32_t r0 = t ^ cy;
    uint32_t r1 = (km_c & c1) | (t & cy);
    return r0 | (r1 << 1u);
}

static inline uint32_t bool_ceq_next_u(uint32_t dcb, uint32_t ch13, uint32_t mj9p,
                                       uint32_t ch13p, uint32_t mj9, uint32_t u) {
    uint32_t u0 = u & 1u, u1 = (u >> 1u) & 1u, u2 = (u >> 2u) & 1u;
    uint32_t nch = ch13p ^ 1u, nmj = mj9 ^ 1u;
    uint32_t p1 = dcb ^ ch13, s1 = p1 ^ mj9p, c1 = (dcb & ch13) | (p1 & mj9p);
    uint32_t p2 = nch ^ nmj,                  c2 = (nch & nmj)  | (p2 & u0);
    uint32_t q  = c1 ^ c2,    t0 = q ^ s1,    t1 = (c1 & c2)    | (q & s1);
    uint32_t nu0 = t0 ^ u1,   t2 = t0 & u1;
    uint32_t r  = t1 ^ t2,    nu1 = r ^ u2,   nu2 = (t1 & t2)   | (r & u2);
    return nu0 | (nu1 << 1u) | (nu2 << 2u);
}

#define DEF_DFS_LVL(B, NEXT, R15_LO, R15_HI, R14_LO, R14_HI, DW14_B0_BIT, DW14_B1_BIT, DW14_B2_BIT, DW14_B3_BIT) \
static void dfs_b##B(uint32_t w15, uint32_t w14, \
                     uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p, \
                     uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, uint32_t ceq_u) { \
    uint32_t b15_lo = (R15_LO), b15_hi = (R15_HI); \
    uint32_t b14_lo = (R14_LO), b14_hi = (R14_HI); \
    uint32_t c15b   = (g_p1.C15    >> (B##u)) & 1u, c15pb  = (g_p1.C15p   >> (B##u)) & 1u; \
    uint32_t t11b   = (g_p1.T1_11  >> (B##u)) & 1u, t11pb  = (g_p1.T1_11p >> (B##u)) & 1u; \
    uint32_t c14b   = (g_p1.C14    >> (B##u)) & 1u, c14pb  = (g_p1.C14p   >> (B##u)) & 1u; \
    uint32_t k10b   = (g_p1.K10    >> (B##u)) & 1u, k10pb  = (g_p1.K10p   >> (B##u)) & 1u; \
    uint32_t ch14_0 = (g_p1.CH14_0 >> (B##u)) & 1u, ch14p0 = (g_p1.CH14p_0>> (B##u)) & 1u; \
    uint32_t ne14b  = (g_p1.NE14   >> (B##u)) & 1u, ne14pb = (g_p1.NE14p  >> (B##u)) & 1u; \
    uint32_t e13b   = (g_p1.E13    >> (B##u)) & 1u, e13pb  = (g_p1.E13p   >> (B##u)) & 1u; \
    uint32_t ne13b  = (g_p1.NE13   >> (B##u)) & 1u, ne13pb = (g_p1.NE13p  >> (B##u)) & 1u; \
    uint32_t mj10_0 = (g_p1.MJ10_0 >> (B##u)) & 1u, mj10_x = (g_p1.MJ10_X >> (B##u)) & 1u; \
    uint32_t mj10p0 = (g_p1.MJ10p_0>> (B##u)) & 1u, mj10px = (g_p1.MJ10p_X>> (B##u)) & 1u; \
    uint32_t a9b    = (g_p1.A9     >> (B##u)) & 1u, a9pb   = (g_p1.A9p    >> (B##u)) & 1u; \
    uint32_t dw15b  = (DW15_CONST  >> (B##u)) & 1u; \
    uint32_t b1_br  = ((B) > 20) ? (((w14 >> 20u) & 1u) ^ 1u) : 0u; \
    uint32_t b0_br  = ((B) > 24) ? (((w14 >> 24u) & 1u) ^ 1u) : 0u; \
    uint32_t dc0 = (g_p1.DCONST0 >> (B##u)) & 1u, dc1 = (g_p1.DCONST1 >> (B##u)) & 1u; \
    uint32_t dc2 = (g_p1.DCONST2 >> (B##u)) & 1u, dc3 = (g_p1.DCONST3 >> (B##u)) & 1u; \
    uint32_t dcb   = bool_mux1(b0_br, bool_mux1(b1_br, dc0, dc1), bool_mux1(b1_br, dc2, dc3)); \
    uint32_t dw14b = bool_mux1(b0_br, bool_mux1(b1_br, (DW14_B0_BIT), (DW14_B1_BIT)), \
                                      bool_mux1(b1_br, (DW14_B2_BIT), (DW14_B3_BIT))); \
    uint32_t b15, b14; \
    for (b15 = b15_lo; b15 <= b15_hi; b15++) { \
        if ((g_p1.u_w15_hi >> 14u) & 1u) return; \
        uint32_t c15_hi; \
        g_p1.u_w15_lo = bool_inc6(g_p1.u_w15_lo, &c15_hi); \
        if (c15_hi) g_p1.u_w15_hi = bool_inc15(g_p1.u_w15_hi); \
        uint32_t t15    = b15 ^ dw15b; \
        uint32_t w15pb  = t15 ^ cw15p; \
        uint32_t ncw15p = (b15 & dw15b) | (t15 & cw15p); \
        uint32_t e12b   = c15b ^ b15 ^ ce12; \
        uint32_t nce12  = ((c15b ^ 1u) & (b15 | ce12)) | (b15 & ce12); \
        uint32_t e12pb  = c15pb ^ w15pb ^ ce12p; \
        uint32_t nce12p = ((c15pb ^ 1u) & (w15pb | ce12p)) | (w15pb & ce12p); \
        uint32_t a8b    = e12b ^ t11b ^ ca8; \
        uint32_t nca8   = ((e12b ^ 1u) & (t11b | ca8)) | (t11b & ca8); \
        uint32_t a8pb   = e12pb ^ t11pb ^ ca8p; \
        uint32_t nca8p  = ((e12pb ^ 1u) & (t11pb | ca8p)) | (t11pb & ca8p); \
        uint32_t ch14   = ch14_0 ^ (ne14b  & e12b); \
        uint32_t ch14p  = ch14p0 ^ (ne14pb & e12pb); \
        uint32_t mj10   = mj10_0 ^ (mj10_x & a8b); \
        uint32_t mj10p  = mj10p0 ^ (mj10px & a8pb); \
        uint32_t p14    = c14b  ^ ch14; \
        uint32_t p14p   = c14pb ^ ch14p; \
        uint32_t km10_s = k10b  ^ mj10,  km10_c  = k10b  & mj10; \
        uint32_t km10ps = k10pb ^ mj10p, km10pc  = k10pb & mj10p; \
        uint32_t ch13_0 = e13b  & e12b,  ch13p_0 = e13pb & e12pb; \
        uint32_t mj9_0  = a9b   & a8b,   mj9_x   = a9b   ^ a8b; \
        uint32_t mj9p_0 = a9pb  & a8pb,  mj9p_x  = a9pb  ^ a8pb; \
        for (b14 = b14_lo; b14 <= b14_hi; b14++) { \
            uint32_t t14   = b14 ^ dw14b; \
            uint32_t w14pb = t14 ^ cw14p; \
            uint32_t e11b  = p14  ^ b14   ^ (be11  & 1u); \
            uint32_t e11pb = p14p ^ w14pb ^ (be11p & 1u); \
            uint32_t a7b   = e11b  ^ km10_s ^ (ca7  & 1u); \
            uint32_t a7pb  = e11pb ^ km10ps ^ (ca7p & 1u); \
            uint32_t ch13  = ch13_0  ^ (ne13b  & e11b); \
            uint32_t ch13p = ch13p_0 ^ (ne13pb & e11pb); \
            uint32_t mj9   = mj9_0   ^ (mj9_x  & a7b); \
            uint32_t mj9p  = mj9p_0  ^ (mj9p_x & a7pb); \
            uint32_t par   = dcb ^ ch13 ^ mj9p ^ ch13p ^ mj9 ^ (ceq_u & 1u); \
            if (par) continue; \
            if ((g_p1.u_pass_hi >> 14u) & 1u) { \
                g_p1.u_w15_hi = (1u << 14u); g_p1.u_w15_lo = 0u; \
                return; \
            } \
            uint32_t cp_hi; \
            g_p1.u_pass_lo = bool_inc6(g_p1.u_pass_lo, &cp_hi); \
            if (cp_hi) g_p1.u_pass_hi = bool_inc15(g_p1.u_pass_hi); \
            uint32_t ncw14p = (b14 & dw14b) | (t14 & cw14p); \
            uint32_t nbe11  = bool_sub3_borrow(c14b,  ch14,  b14,   be11); \
            uint32_t nbe11p = bool_sub3_borrow(c14pb, ch14p, w14pb, be11p); \
            uint32_t nca7   = bool_add4_carry(e11b,  km10_s, km10_c, ca7); \
            uint32_t nca7p  = bool_add4_carry(e11pb, km10ps, km10pc, ca7p); \
            uint32_t nceq_u = bool_ceq_next_u(dcb, ch13, mj9p, ch13p, mj9, ceq_u); \
            NEXT(w15 | (b15 << (B##u)), w14 | (b14 << (B##u)), \
                 nce12, ncw15p, nce12p, nca8, nca8p, \
                 nbe11, ncw14p, nbe11p, nca7, nca7p, nceq_u); \
        } \
    } \
}

/* Sign-flipped DW14 branches: br=0: 0x7eabbe80, br=1: 0x7ecbbe80, br=2: 0x80abbe80, br=3: 0x80cbbe80
 * F15_SUPER(c19=0,c26=0) rules: w4=w0^1, w14=w10^1, w16=w12^1, w17=1, w19=w10, w21=w0^1,
 *   w23=w6^b1_br, w25=0, w26=w16^w23^w24, w27=0, w28=w13^1, w29=w8, w31=w10^b0_br
 * F14_sub0 rules (8,192/br): 4=0,5=0,7=1,8=0,9=1,11=0,14=0,15=1,18=1,19=1,20=b1^1,22=1,
 *   23=w14[12]^1,24=b0^1,25=w14[10],26=0,29=w14[10]^1,30=1,31=w14[10]^w14[27]^1 */
#define DW14B(br, bit) (((((br)==0)?0x7eabbe80u:((br)==1)?0x7ecbbe80u:((br)==2)?0x80abbe80u:0x80cbbe80u) >> (bit)) & 1u)
DEF_DFS_LVL(31, dfs_b32, ((w15>>10u)^((w14>>24u)^1u))&1u, ((w15>>10u)^((w14>>24u)^1u))&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, (((w14>>10u)^(w14>>27u))^1u)&1u, DW14B(0,31), DW14B(1,31), DW14B(2,31), DW14B(3,31))
DEF_DFS_LVL(30, dfs_b31, 0u, 1u, 1u, 1u, DW14B(0,30), DW14B(1,30), DW14B(2,30), DW14B(3,30))
DEF_DFS_LVL(29, dfs_b30, (w15>>8u)&1u, (w15>>8u)&1u, ((w14>>10u)&1u)^1u, ((w14>>10u)&1u)^1u, DW14B(0,29), DW14B(1,29), DW14B(2,29), DW14B(3,29))
DEF_DFS_LVL(28, dfs_b29, ((w15>>13u)&1u)^1u, ((w15>>13u)&1u)^1u, 0u, 1u, DW14B(0,28), DW14B(1,28), DW14B(2,28), DW14B(3,28))
DEF_DFS_LVL(27, dfs_b28, 0u, 0u, 0u, 1u, DW14B(0,27), DW14B(1,27), DW14B(2,27), DW14B(3,27))
DEF_DFS_LVL(26, dfs_b27, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, ((w15>>16u)^(w15>>23u)^(w15>>24u))&1u, 0u, 0u, DW14B(0,26), DW14B(1,26), DW14B(2,26), DW14B(3,26))
DEF_DFS_LVL(25, dfs_b26, 0u, 0u, (w14>>10u)&1u, (w14>>10u)&1u, DW14B(0,25), DW14B(1,25), DW14B(2,25), DW14B(3,25))
DEF_DFS_LVL(24, dfs_b25, 0u, 1u, 0u, 1u, DW14B(0,24), DW14B(1,24), DW14B(2,24), DW14B(3,24))
DEF_DFS_LVL(23, dfs_b24, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w15>>6u)^((w14>>20u)^1u))&1u, ((w14>>12u)&1u)^1u, ((w14>>12u)&1u)^1u, DW14B(0,23), DW14B(1,23), DW14B(2,23), DW14B(3,23))
DEF_DFS_LVL(22, dfs_b23, 0u, 1u, 1u, 1u, DW14B(0,22), DW14B(1,22), DW14B(2,22), DW14B(3,22))
DEF_DFS_LVL(21, dfs_b22, ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 1u, DW14B(0,21), DW14B(1,21), DW14B(2,21), DW14B(3,21))
DEF_DFS_LVL(20, dfs_b21, 0u, 1u, 0u, 1u, DW14B(0,20), DW14B(1,20), DW14B(2,20), DW14B(3,20))
DEF_DFS_LVL(19, dfs_b20, (w15>>10u)&1u, (w15>>10u)&1u, 1u, 1u, DW14B(0,19), DW14B(1,19), DW14B(2,19), DW14B(3,19))
DEF_DFS_LVL(18, dfs_b19, 0u, 1u, 1u, 1u, DW14B(0,18), DW14B(1,18), DW14B(2,18), DW14B(3,18))
DEF_DFS_LVL(17, dfs_b18, 1u, 1u, 0u, 1u, DW14B(0,17), DW14B(1,17), DW14B(2,17), DW14B(3,17))
DEF_DFS_LVL(16, dfs_b17, ((w15>>12u)&1u)^1u, ((w15>>12u)&1u)^1u, 0u, 1u, DW14B(0,16), DW14B(1,16), DW14B(2,16), DW14B(3,16))
DEF_DFS_LVL(15, dfs_b16, 0u, 1u, 1u, 1u, DW14B(0,15), DW14B(1,15), DW14B(2,15), DW14B(3,15))
DEF_DFS_LVL(14, dfs_b15, ((w15>>10u)&1u)^1u, ((w15>>10u)&1u)^1u, 0u, 0u, DW14B(0,14), DW14B(1,14), DW14B(2,14), DW14B(3,14))
DEF_DFS_LVL(13, dfs_b14, 0u, 1u, 0u, 1u, DW14B(0,13), DW14B(1,13), DW14B(2,13), DW14B(3,13))
DEF_DFS_LVL(12, dfs_b13, 0u, 1u, 0u, 1u, DW14B(0,12), DW14B(1,12), DW14B(2,12), DW14B(3,12))
DEF_DFS_LVL(11, dfs_b12, 0u, 1u, 0u, 0u, DW14B(0,11), DW14B(1,11), DW14B(2,11), DW14B(3,11))
DEF_DFS_LVL(10, dfs_b11, 0u, 1u, 0u, 1u, DW14B(0,10), DW14B(1,10), DW14B(2,10), DW14B(3,10))
DEF_DFS_LVL(9,  dfs_b10, 0u, 1u, 1u, 1u, DW14B(0,9),  DW14B(1,9),  DW14B(2,9),  DW14B(3,9))
DEF_DFS_LVL(8,  dfs_b9,  0u, 1u, 0u, 0u, DW14B(0,8),  DW14B(1,8),  DW14B(2,8),  DW14B(3,8))
DEF_DFS_LVL(7,  dfs_b8,  0u, 1u, 1u, 1u, DW14B(0,7),  DW14B(1,7),  DW14B(2,7),  DW14B(3,7))
DEF_DFS_LVL(6,  dfs_b7,  0u, 1u, 0u, 1u, DW14B(0,6),  DW14B(1,6),  DW14B(2,6),  DW14B(3,6))
DEF_DFS_LVL(5,  dfs_b6,  0u, 1u, 0u, 0u, DW14B(0,5),  DW14B(1,5),  DW14B(2,5),  DW14B(3,5))
DEF_DFS_LVL(4,  dfs_b5,  ((w15>>0u)&1u)^1u, ((w15>>0u)&1u)^1u, 0u, 0u, DW14B(0,4), DW14B(1,4), DW14B(2,4), DW14B(3,4))
DEF_DFS_LVL(3,  dfs_b4,  0u, 1u, 0u, 1u, DW14B(0,3),  DW14B(1,3),  DW14B(2,3),  DW14B(3,3))
DEF_DFS_LVL(2,  dfs_b3,  0u, 1u, 0u, 1u, DW14B(0,2),  DW14B(1,2),  DW14B(2,2),  DW14B(3,2))
DEF_DFS_LVL(1,  dfs_b2,  0u, 1u, 0u, 1u, DW14B(0,1),  DW14B(1,1),  DW14B(2,1),  DW14B(3,1))
DEF_DFS_LVL(0,  dfs_b1,  0u, 1u, 0u, 1u, DW14B(0,0),  DW14B(1,0),  DW14B(2,0),  DW14B(3,0))

/* ===================== Phase 1: Outer Setup & Main Window Loop ============ */
static void phase1_run_outer(void) {
    if (g_ncores >= R41_M_MAX || g_p1_ins_attempts >= P1_CAP_INS_ATTEMPTS) return;
    if (g_p1.c_w15  >= (P1_CAP_W15  - (uint64_t)P1_BDET_W15))  return;
    if (g_p1.c_pass >= (P1_CAP_PASS - (uint64_t)P1_BDET_PASS)) return;
    if (g_p1.c_eq14 >= (P1_CAP_EQ14 - (uint64_t)P1_BDET_EQ14)) return;

    independent_uniform_random256(g_rnd);
    /* b7 148-bit free outer family (A18 = B7_A18_CONST, E18 = B7_E18_CONST fixed) */
    uint32_t a16  = (g_rnd[0] & ~(B7_CXA | B7_C0M)) | (B7_CXA | B7_C0V);
    uint32_t db   = g_rnd[1] & ~B7_MA19;
    uint32_t al15 = db | B7_A1_19, ar15 = db | B7_A2_19;
    uint32_t gb   = g_rnd[2] & ~(B7_ME20 | B7_C2M);
    uint32_t el16 = gb | (B7_E1_20 | B7_C2V), er16 = gb | (B7_E2_20 | B7_C2V);
    uint32_t hb   = g_rnd[3] & ~B7_ME19;
    uint32_t el15 = hb | B7_ME19, er15 = hb;
    uint32_t er14 = g_rnd[4] | B7_C4V, el14 = er14 + B7_DE18;
    uint32_t al14 = g_rnd[5], ar14 = al14 ^ DW17_CONST;

    uint32_t d17, h17, d17p, h17p, d16, h16, d16p, h16p;
    step_bwd_s(B7_A18_CONST, a16, al15, al14, B7_E18_CONST, el16, el15, el14, B7_RW17,            SHA256_K[17], &d17,  &h17);
    step_bwd_s(B7_A18_CONST, a16, ar15, ar14, B7_E18_CONST, er16, er15, er14, B7_RW17^DW17_CONST, SHA256_K[17], &d17p, &h17p);
    step_bwd_s(a16, al15, al14, d17,  el16, el15, el14, h17,  B7_RW16,            SHA256_K[16], &d16,  &h16);
    step_bwd_s(a16, ar15, ar14, d17p, er16, er15, er14, h17p, B7_RW16+DW16_CONST, SHA256_K[16], &d16p, &h16p);

    uint32_t A16=al15, A15=al14, A14=d17,  A13=d16,  E16=el15, E15=el14, E14=h17,  E13=h16;
    uint32_t A16p=ar15,A15p=ar14,A14p=d17p,A13p=d16p,E16p=er15,E15p=er14,E14p=h17p,E13p=h16p;
    g_p1.E14=E14; g_p1.E13=E13; g_p1.E14p=E14p; g_p1.E13p=E13p;

    uint32_t T1_15  = A16  - (S0(A15)  + maj32(A15,  A14,  A13));
    uint32_t T1_15p = A16p - (S0(A15p) + maj32(A15p, A14p, A13p));
    uint32_t A12 = E16 - T1_15, A12p = E16p - T1_15p;
    g_p1.A12 = A12; g_p1.A12p = A12p;
    g_p1.C15  = T1_15  - S1(E15)  - ch32(E15,  E14,  E13)  - SHA256_K[15];
    g_p1.C15p = T1_15p - S1(E15p) - ch32(E15p, E14p, E13p) - SHA256_K[15];

    uint32_t T1_14  = A15  - (S0(A14)  + maj32(A14,  A13,  A12));
    uint32_t T1_14p = A15p - (S0(A14p) + maj32(A14p, A13p, A12p));
    uint32_t A11 = E15 - T1_14, A11p = E15p - T1_14p;
    g_p1.A11 = A11; g_p1.A11p = A11p;
    g_p1.C14  = T1_14  - S1(E14)  - SHA256_K[14];
    g_p1.C14p = T1_14p - S1(E14p) - SHA256_K[14];

    uint32_t T1_13  = A14  - (S0(A13)  + maj32(A13,  A12,  A11));
    uint32_t T1_13p = A14p - (S0(A13p) + maj32(A13p, A12p, A11p));
    uint32_t A10 = E14 - T1_13, A10p = E14p - T1_13p;
    g_p1.T1_13 = T1_13; g_p1.T1_13p = T1_13p;
    g_p1.C13_base  = T1_13  - S1(E13)  - SHA256_K[13];
    g_p1.C13p_base = T1_13p - S1(E13p) - SHA256_K[13];
    uint32_t dC13 = (T1_13p - S1(E13p)) - (T1_13 - S1(E13)) - DW13_CONST;

    uint32_t T1_12  = A13  - (S0(A12)  + maj32(A12,  A11,  A10));
    uint32_t T1_12p = A13p - (S0(A12p) + maj32(A12p, A11p, A10p));
    uint32_t A9 = E13 - T1_12, A9p = E13p - T1_12p;
    g_p1.T1_12 = T1_12; g_p1.T1_12p = T1_12p;
    g_p1.T1_11  = A12  - (S0(A11)  + maj32(A11,  A10,  A9));
    g_p1.T1_11p = A12p - (S0(A11p) + maj32(A11p, A10p, A9p));
    g_p1.K10  = S0(A10)  - A11;
    g_p1.K10p = S0(A10p) - A11p;
    uint32_t dK9 = (S0(A9p) - A10p) - (S0(A9) - A10);
    uint32_t base_dc = dC13 + dK9;
    g_p1.DCONST0 = base_dc - 0x81544180u;
    g_p1.DCONST1 = base_dc - 0x81344180u;
    g_p1.DCONST2 = base_dc - 0x7f544180u;
    g_p1.DCONST3 = base_dc - 0x7f344180u;
    g_p1.A10 = A10; g_p1.A10p = A10p; g_p1.A9 = A9; g_p1.A9p = A9p;
    g_p1.CH14_0 = E14 & E13; g_p1.CH14p_0 = E14p & E13p;
    g_p1.NE14 = ~E14; g_p1.NE14p = ~E14p; g_p1.NE13 = ~E13; g_p1.NE13p = ~E13p;
    g_p1.MJ10_0 = A10 & A9; g_p1.MJ10_X = A10 ^ A9;
    g_p1.MJ10p_0 = A10p & A9p; g_p1.MJ10p_X = A10p ^ A9p;

    g_p1.u_w15_lo = 0u; g_p1.u_w15_hi = 0u;
    g_p1.u_pass_lo = 0u; g_p1.u_pass_hi = 0u;
    g_p1.u_eq14 = 0u;
    dfs_b0(0u, 0u, 0u,0u,0u,0u,0u, 0u,0u,0u,0u,0u, 2u);
    g_p1.c_w15  += ((uint64_t)g_p1.u_w15_hi << 6u)  | (uint64_t)g_p1.u_w15_lo;
    g_p1.c_pass += ((uint64_t)g_p1.u_pass_hi << 6u) | (uint64_t)g_p1.u_pass_lo;
    g_p1.c_eq14 += (uint64_t)g_p1.u_eq14;
}

static void phase1_build_cores_r41(void) {
    uint64_t wh, wl, out;
    for (wh = 0ULL; wh < R41_P1_G_WIN_HI; wh++) {
        for (wl = 0ULL; wl < R41_P1_G_WIN_LO; wl++) {
            g_p1.c_w15 = 0ULL; g_p1.c_pass = 0ULL; g_p1.c_eq14 = 0ULL;
            g_p1.c_f13_lo7 = 0ULL; g_p1.c_w13 = 0u; g_p1.c_w12 = 0u; g_p1.c_c1 = 0u;
            g_p1.c_rch_nodes = 0ULL;
            for (out = 0ULL; out < R41_P1_WIN_OUTERS; out++) {
                phase1_run_outer();
            }
        }
    }
}

/* ===================== Phase 2: Hoisted r=15..40 + 14-Stage Bloom ========= */
static uint32_t phase2_verify_match(uint32_t ci, uint32_t w15_b0, uint32_t *cf5_io) {
    g_b0_w[15] = w15_b0;
    sha256_compress41(SHA256_IV, g_b0_w, g_cv1);
    uint32_t a0 = g_cv1[0], b0 = g_cv1[1], c0 = g_cv1[2], d0 = g_cv1[3];
    uint32_t e0 = g_cv1[4], f0 = g_cv1[5], g0 = g_cv1[6], h0 = g_cv1[7];
    if (a0 != g_c_a0[ci]) return 0u;

    uint32_t a7 = g_c_s7_a7[ci], a6 = g_c_s7_a6[ci], a5 = g_c_s7_a5[ci], a4 = g_c_s7_a4[ci];
    uint32_t e7 = g_c_s7_e7[ci], e6 = g_c_s7_e6[ci], e5 = g_c_s7_e5[ci], e4 = g_c_s7_e4[ci];
    uint32_t t1_6 = a7 - (S0(a6) + maj32(a6, a5, a4));
    uint32_t a3   = e7 - t1_6;
    uint32_t t1_5 = a6 - (S0(a5) + maj32(a5, a4, a3));
    uint32_t a2   = e6 - t1_5;
    uint32_t a1   = g_c_a1[ci];

    uint32_t e3 = a3 + b0 - (S0(a2) + maj32(a2, a1, a0));
    uint32_t e2 = a2 + c0 - (S0(a1) + maj32(a1, a0, b0));
    uint32_t e1 = a1 + d0 - (S0(a0) + maj32(a0, b0, c0));

    uint32_t w6 = t1_6 - S1(e6) - ch32(e6, e5, e4) - SHA256_K[6] - e3;
    uint32_t w5 = t1_5 - S1(e5) - ch32(e5, e4, e3) - SHA256_K[5] - e2;
    uint32_t br = g_c_br[ci];
    uint32_t db = ((br & 1u) << 21u) | (((br >> 1u) & 1u) << 25u);
    uint32_t d14 = DW14_B0 + db;
    uint32_t d5  = 0u - d14;
    if ((uint32_t)(s0(w5 + d5) - s0(w5)) != (0u - DW13_CONST)) return 0u;
    if (*cf5_io >= P2_CAP_F5) return 0u;
    (*cf5_io)++;

    uint32_t w4 = (e5 - a1) - e1 - S1(e4) - ch32(e4, e3, e2) - SHA256_K[4];
    uint32_t w3 = (e4 - a0) - e0 - S1(e3) - ch32(e3, e2, e1) - SHA256_K[3];
    uint32_t w2 = (e3 - b0) - f0 - S1(e2) - ch32(e2, e1, e0) - SHA256_K[2];
    uint32_t w1 = (e2 - c0) - g0 - S1(e1) - ch32(e1, e0, f0) - SHA256_K[1];
    uint32_t w0 = (e1 - d0) - h0 - S1(e0) - ch32(e0, f0, g0) - SHA256_K[0];

    g_m1_w[0]=w0; g_m1_w[1]=w1; g_m1_w[2]=w2; g_m1_w[3]=w3; g_m1_w[4]=w4; g_m1_w[5]=w5; g_m1_w[6]=w6;
    g_m1_w[7]=g_c_w7[ci]; g_m1_w[8]=g_c_w8[ci]; g_m1_w[9]=g_c_w9[ci]; g_m1_w[10]=g_c_w10[ci];
    g_m1_w[11]=g_c_w11[ci]; g_m1_w[12]=g_c_w12[ci]; g_m1_w[13]=g_c_w13[ci]; g_m1_w[14]=g_c_w14[ci]; g_m1_w[15]=g_c_w15[ci];

    g_m1p_w[0]=w0; g_m1p_w[1]=w1; g_m1p_w[2]=w2; g_m1p_w[3]=w3; g_m1p_w[4]=w4; g_m1p_w[5]=w5+d5; g_m1p_w[6]=w6;
    g_m1p_w[7]=g_m1_w[7]+g_c_dw7[ci]; g_m1p_w[8]=g_m1_w[8]+g_c_dw8[ci];
    g_m1p_w[9]=g_m1_w[9]+g_c_dw9[ci]; g_m1p_w[10]=g_m1_w[10]+g_c_dw10[ci];
    g_m1p_w[11]=g_m1_w[11]+DW11_CONST; g_m1p_w[12]=g_m1_w[12]+g_c_dw12[ci];
    g_m1p_w[13]=g_m1_w[13]+DW13_CONST; g_m1p_w[14]=g_m1_w[14]+d14;
    g_m1p_w[15]=g_m1_w[15]+DW15_CONST;

    sha256_complete_2blk_r41(g_b0_w, g_m1_w,  g_dig0);
    sha256_complete_2blk_r41(g_b0_w, g_m1p_w, g_dig1);
    uint32_t diff_d = (g_dig0[0]^g_dig1[0]) | (g_dig0[1]^g_dig1[1])
                    | (g_dig0[2]^g_dig1[2]) | (g_dig0[3]^g_dig1[3])
                    | (g_dig0[4]^g_dig1[4]) | (g_dig0[5]^g_dig1[5])
                    | (g_dig0[6]^g_dig1[6]) | (g_dig0[7]^g_dig1[7]);
    if (diff_d != 0u) return 0u;

    uint32_t i;
    for (i = 0u; i < 16u; i++) {
        store_be32(&g_r41_out_m0[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m0[64u + i * 4u], g_m1_w[i]);
        store_be32(&g_r41_out_m1[i * 4u],       g_b0_w[i]);
        store_be32(&g_r41_out_m1[64u + i * 4u], g_m1p_w[i]);
    }
    return 1u;
}

#define R_STEP(a,b,c,d,e,f,g,h,kw) do { \
    uint32_t _t1 = (h) + S1(e) + ch32((e),(f),(g)) + (kw); \
    uint32_t _t2 = S0(a) + maj32((a),(b),(c)); \
    (h)=(g); (g)=(f); (f)=(e); (e)=(d)+_t1; \
    (d)=(c); (c)=(b); (b)=(a); (a)=_t1+_t2; \
} while (0)

static uint32_t phase2_online_r41(void) {
    uint64_t mh, ml;
    for (mh = 0ULL; mh < R41_P2_G_MAC_HI; mh++) {
        for (ml = 0ULL; ml < R41_P2_G_MAC_LO; ml++) {
            independent_uniform_random256(g_rnd);
            g_b0_w[0]=g_rnd[0]; g_b0_w[1]=g_rnd[1]; g_b0_w[2]=g_rnd[2]; g_b0_w[3]=g_rnd[3];
            g_b0_w[4]=g_rnd[4]; g_b0_w[5]=g_rnd[5]; g_b0_w[6]=g_rnd[6]; g_b0_w[7]=g_rnd[7];
            independent_uniform_random256(g_rnd);
            g_b0_w[8]=g_rnd[0]; g_b0_w[9]=g_rnd[1]; g_b0_w[10]=g_rnd[2]; g_b0_w[11]=g_rnd[3];
            g_b0_w[12]=g_rnd[4]; g_b0_w[13]=g_rnd[5]; g_b0_w[14]=g_rnd[6];
            uint32_t w15_mask = g_rnd[7];

            uint32_t ha=SHA256_IV[0], hb=SHA256_IV[1], hc=SHA256_IV[2], hd=SHA256_IV[3];
            uint32_t he=SHA256_IV[4], hf=SHA256_IV[5], hg=SHA256_IV[6], hh=SHA256_IV[7];
            uint32_t r;
            for (r = 0u; r < 15u; r++) {
                R_STEP(ha, hb, hc, hd, he, hf, hg, hh, SHA256_K[r] + g_b0_w[r]);
            }
            uint32_t w16 = s1(g_b0_w[14]) + g_b0_w[9]  + s0(g_b0_w[1])  + g_b0_w[0];
            uint32_t c17 =                  g_b0_w[10] + s0(g_b0_w[2])  + g_b0_w[1];
            uint32_t w18 = s1(w16)        + g_b0_w[11] + s0(g_b0_w[3])  + g_b0_w[2];
            uint32_t c19 =                  g_b0_w[12] + s0(g_b0_w[4])  + g_b0_w[3];
            uint32_t w20 = s1(w18)        + g_b0_w[13] + s0(g_b0_w[5])  + g_b0_w[4];
            uint32_t c21 =                  g_b0_w[14] + s0(g_b0_w[6])  + g_b0_w[5];
            uint32_t c22 = s1(w20)                     + s0(g_b0_w[7])  + g_b0_w[6];
            uint32_t c23 =                  w16        + s0(g_b0_w[8])  + g_b0_w[7];
            uint32_t c24 =                               s0(g_b0_w[9])  + g_b0_w[8];
            uint32_t c25 =                  w18        + s0(g_b0_w[10]) + g_b0_w[9];
            uint32_t c26 =                               s0(g_b0_w[11]) + g_b0_w[10];
            uint32_t c27 =                  w20        + s0(g_b0_w[12]) + g_b0_w[11];
            uint32_t c28 =                               s0(g_b0_w[13]) + g_b0_w[12];
            uint32_t c29 =                               s0(g_b0_w[14]) + g_b0_w[13];
            uint32_t c30 =                                                g_b0_w[14];
            uint32_t c31 =                               s0(w16);
            uint32_t c33 =                               s0(w18);
            uint32_t c35 =                               s0(w20);
            uint32_t c_t1_15 = hh + S1(he) + ch32(he, hf, hg) + SHA256_K[15];
            uint32_t c_t2_15 = S0(ha) + maj32(ha, hb, hc);
            uint32_t kw16 = SHA256_K[16] + w16;
            uint32_t kw18 = SHA256_K[18] + w18;
            uint32_t kw20 = SHA256_K[20] + w20;

            uint32_t cb1=0u,cb2=0u,cb3=0u,cb4=0u,cb5=0u,cb6=0u,cb7=0u;
            uint32_t cb8=0u,cb9=0u,cb10=0u,cb11=0u,cb12=0u,cb13=0u,cht=0u,cpr=0u;
            uint32_t cmatch = 0u, cf5 = 0u;
            uint32_t ctr = 0u;
            do {
                uint32_t w15 = w15_mask ^ ctr;
                uint32_t t1_15 = c_t1_15 + w15;
                uint32_t a = t1_15 + c_t2_15, b = ha, c = hb, d = hc;
                uint32_t e = hd + t1_15,      f = he, g = hf, h = hg;
                uint32_t w17 = s1(w15) + c17;
                uint32_t w19 = s1(w17) + c19;
                uint32_t w21 = s1(w19) + c21;
                uint32_t w22 = w15 + c22;
                uint32_t w23 = s1(w21) + c23;
                uint32_t w24 = s1(w22) + w17 + c24;
                uint32_t w25 = s1(w23) + c25;
                uint32_t w26 = s1(w24) + w19 + c26;
                uint32_t w27 = s1(w25) + c27;
                uint32_t w28 = s1(w26) + w21 + c28;
                uint32_t w29 = s1(w27) + w22 + c29;
                uint32_t w30 = s1(w28) + w23 + s0(w15) + c30;
                uint32_t w31 = s1(w29) + w24 + c31 + w15;
                uint32_t w32 = s1(w30) + w25 + s0(w17) + w16;
                uint32_t w33 = s1(w31) + w26 + c33 + w17;
                uint32_t w34 = s1(w32) + w27 + s0(w19) + w18;
                uint32_t w35 = s1(w33) + w28 + c35 + w19;
                uint32_t w36 = s1(w34) + w29 + s0(w21) + w20;
                uint32_t w37 = s1(w35) + w30 + s0(w22) + w21;
                uint32_t w38 = s1(w36) + w31 + s0(w23) + w22;
                uint32_t kw39 = s1(w37) + w32 + s0(w24) + w23 + SHA256_K[39];

                R_STEP(a,b,c,d,e,f,g,h, kw16);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[17] + w17);
                R_STEP(a,b,c,d,e,f,g,h, kw18);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[19] + w19);
                R_STEP(a,b,c,d,e,f,g,h, kw20);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[21] + w21);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[22] + w22);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[23] + w23);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[24] + w24);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[25] + w25);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[26] + w26);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[27] + w27);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[28] + w28);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[29] + w29);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[30] + w30);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[31] + w31);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[32] + w32);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[33] + w33);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[34] + w34);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[35] + w35);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[36] + w36);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[37] + w37);
                R_STEP(a,b,c,d,e,f,g,h, SHA256_K[38] + w38);
                R_STEP(a,b,c,d,e,f,g,h, kw39);

                uint32_t a0_lo = bool_r40_a0_lo11(a, b, c, e, f, g, h, w38, w33, w25, w24);
                if (bl_test(g_bl0, a0_lo) && cb1 < P2_CAP_BL1) {
                    cb1++;
                    uint32_t w40 = s1(w38) + w33 + s0(w25) + w24;
                    uint32_t a0  = K40_PLUS_IV0 + h + S1(e) + ch32(e, f, g) + w40
                                 + S0(a) + maj32(a, b, c);
                    if (bl_test(g_bl1, (a0 >> 11u) & 2047u) && cb2 < P2_CAP_BL2) {
                        cb2++;
                        uint32_t x0 = S0(a0);
                        if (bl_test(g_bl2, x0 & 2047u) && cb3 < P2_CAP_BL3) {
                            cb3++;
                            if (bl_test(g_bl3, (x0 >> 11u) & 2047u) && cb4 < P2_CAP_BL4) {
                                cb4++;
                                uint32_t x1 = S1(a0);
                                if (bl_test(g_bl4, x1 & 2047u) && cb5 < P2_CAP_BL5) {
                                    cb5++;
                                    if (bl_test(g_bl5, (x1 >> 11u) & 2047u) && cb6 < P2_CAP_BL6) {
                                        cb6++;
                                        uint32_t x2 = s0(a0);
                                        if (bl_test(g_bl6, x2 & 2047u) && cb7 < P2_CAP_BL7) {
                                            cb7++;
                                            if (bl_test(g_bl7, (x2 >> 11u) & 2047u) && cb8 < P2_CAP_BL8) {
                                                cb8++;
                                                uint32_t x3 = s1(a0);
                                                if (bl_test(g_bl8, x3 & 2047u) && cb9 < P2_CAP_BL9) {
                                                    cb9++;
                                                    if (bl_test(g_bl9, (x3 >> 11u) & 2047u) && cb10 < P2_CAP_BL10) {
                                                        cb10++;
                                                        if (bl_test(g_bl10, (a0 >> 22u) | (((x0 >> 22u) & 1u) << 10u)) && cb11 < P2_CAP_BL11) {
                                                            cb11++;
                                                            if (bl_test(g_bl11, (x0 >> 23u) | (((x1 >> 22u) & 3u) << 9u)) && cb12 < P2_CAP_BL12) {
                                                                cb12++;
                                                                if (bl_test(g_bl12, (x1 >> 24u) | (((x2 >> 22u) & 7u) << 8u)) && cb13 < P2_CAP_BL13) {
                                                                    cb13++;
                                                                    if (bl_test(g_bl13, (x2 >> 25u) | (((x3 >> 22u) & 15u) << 7u)) && cht < P2_CAP_HT) {
                                                                        cht++;
                                                                        uint32_t hidx = (a0 ^ (a0 >> 11u) ^ (a0 >> 21u)) & R41_HT_MASK;
                                                                        uint32_t pr;
                                                                        for (pr = 0u; pr < R41_HT_MAX_PROBE; pr++) {
                                                                            if (cpr >= P2_CAP_HT_PROBES) break;
                                                                            cpr++;
                                                                            uint32_t slot = (hidx + pr) & R41_HT_MASK;
                                                                            uint16_t ci16 = g_ht_idx[slot];
                                                                            if (ci16 == 0xffffu) break;
                                                                            if (g_ht_a0[slot] == a0) {
                                                                                if (cmatch >= P2_CAP_MATCH) break;
                                                                                cmatch++;
                                                                                if (phase2_verify_match((uint32_t)ci16, w15, &cf5)) return 1u;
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
                                    }
                                }
                            }
                        }
                    }
                }
                ctr++;
            } while (ctr != 0u);
        }
    }
    return 0u;
}

/* ===================== Top-Level Entry Point ============================== */
uint32_t r41_4br_sf_m704_attack(void) {
    phase0_init_r41();
    phase1_build_cores_r41();
    return phase2_online_r41();
}
```

## 8. Verbatim Disjoint `8,192`-Core Holdout C Source (`calib_r41_sf_holdout8192_r7b.c`, SHA-256 `e2c66c3590c1431f081dc87b8d307663451d42ad7bad4fc4aa6df2e5146c24fd`)
Offline-run `8,192`-core (`4 * 2,048`) decoupled holdout generator (`14825` bytes, `264` lines; `ci = 100000 + 4096*di + idx`, seed tag `0x20261229b7000000ULL`, fixed a-priori `C = 2^-122`; CSV SHA-256 `de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e`). NOT organizer-executed; Tier A `verify_r41_stats_bounds.py` runs `r=16..26` staged checks live.
```c
/* Fresh disjoint 8,192-core (2,048 per DW12) decoupled holdout calibrator for
 * SHA-256 r=41 R7b sign-flipped path (DW16=0xeeffe000, DW15=0x09fe0000,
 * DW14_B0=0x7eabbe80, DW13=0x20c810a2, DW12 in {0xffdfd000, 0xffe05000,
 * 0xffe03000, 0xffdfb000}, DW11=0x0c03b9a8, DW6=0, DW5=-DW14).
 *
 * Uses a deterministic, a-priori clipping constant C = 2^-122 fixed BEFORE
 * drawing any sample, and applies Maurer & Pontil (2009, COLT, Theorem 4) to
 * Y_i = min(q_i, C) in [0, C]:
 *   E[q] >= E[Y] >= mean(Y) - sqrt(2 * V_n(Y) * ln(2/delta) / n)
 *                           - 7 * C * ln(2/delta) / (3 * (n - 1))
 * with probability >= 1 - delta. Zero sample-maximum proxy is used.
 *
 * Disjoint index range: ci = 100000 + 4096 * di + idx (idx in 0..2047),
 * seed tag 0x20261229b7000000ULL (zero overlap with R6 and R7 panels).
 *
 * Build & run:
 *   clang -O3 -std=c99 -pthread calib_r41_sf_holdout8192_r7b.c -lm -o calib_r41_sf_holdout8192_r7b
 *   ./calib_r41_sf_holdout8192_r7b calib_r41_sf_holdout8192_r7b.csv
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}

static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u},
    {0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u},
    {0xffdfb000u, 0xffe03000u},
};
static uint32_t g_w64[64];

typedef struct {
    int dw12_i, ci;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
} res_t;
typedef struct { int tid, di, s_idx, e_idx; res_t *res; } job_t;

static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t DW16=0xeeffe000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    uint32_t dw12 = DW12_4[j->di], neg_dw12 = 0u - dw12;
    uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint64_t N17 = 1ULL << 18;      /* ~163 h18 hits/core */
    const uint64_t N18_21 = 1ULL << 21;   /* ~64 h21 hits/core */
    const uint64_t N21_26 = 1ULL << 16;   /* ~510 h26 hits/core */
    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 100000 + 4096 * j->di + idx; /* Fresh disjoint indices vs R6 (10000..18191) and R7 (8192..22527) */
        uint64_t st = 0x20261229b7000000ULL ^ ((uint64_t)(ci + 1) * 0x9e3779b97f4a7c15ULL);
        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = (uint32_t)splitmix64(&st);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ 0x80000000u;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ 0x80000000u, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8]; int have_sv = 0;
        for (uint64_t k = 0; k < N17; k++) {
            uint32_t w16 = g_w64[splitmix64(&st) & 63u];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = (uint32_t)splitmix64(&st);
                if ((uint32_t)(s0(w17 ^ 0x80000000u) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ 0x80000000u) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ 0x80000000u, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (splitmix64(&st) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint64_t r0 = splitmix64(&st), r1 = splitmix64(&st);
                uint32_t W[3] = {(uint32_t)r0, (uint32_t)(r0 >> 32), (uint32_t)r1};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != 0x80000000u || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint64_t q0 = splitmix64(&st), q1 = splitmix64(&st), q2 = splitmix64(&st);
                    uint32_t Wb[6] = {(uint32_t)q0, (uint32_t)(q0 >> 32), (uint32_t)q1, (uint32_t)(q1 >> 32), (uint32_t)q2, (uint32_t)(q2 >> 32)};
                    uint32_t bs[8], bsp[8]; for (int u = 0; u < 8; u++) { bs[u] = ts[u]; bsp[u] = tsp[u]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != 0x80000000u)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==0x80000000u)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ 0x80000000u) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0 / 4294967296.0) * (18112.0 / 4294967296.0) * (1.0 / 4294967296.0) * p18 * p21 * p26 * 0.125;
        j->res[idx] = (res_t){j->di, ci, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q};
    }
    return NULL;
}

static double clipped_mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0;
    for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n;
    double ss = 0.0;
    for (int i = 0; i < n; i++) {
        double d = y[i] - mean;
        ss += d * d;
    }
    double var = ss / (double)(n - 1);
    double lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

int main(int argc, char **argv) {
    FILE *fp = (argc > 1) ? fopen(argv[1], "w") : NULL;
    if (fp) fprintf(fp, "dw12_i,dw12_hex,ci,h18,h20,h21,nB,h26,hf26_0,hf26_1,q\n");
    const uint32_t B6[6] = {0x80u, 0x400u, 0x1000u, 0x10000u, 0x800010u, 0x40200004u};
    for (int m = 0; m < 64; m++) {
        uint32_t w = 0xfd0c39adu;
        for (int k = 0; k < 6; k++) if ((m >> k) & 1) w ^= B6[k];
        g_w64[m] = w;
    }
    const double C_CLIP = ldexp(1.0, -122); /* Fixed a-priori constant C = 2^-122 */
    const int NC = 2048;
    const int NT = 16;
    double *y_all = (double*)calloc((size_t)(4 * NC), sizeof(double));
    double min_ceb99 = 1.0, min_cbonf99 = 1.0, min_t99 = 1.0, min_pt = 1.0;
    double wts[4] = {79538176.0/235884544.0, 38404096.0/235884544.0, 79538176.0/235884544.0, 38404096.0/235884544.0};
    double wmean = 0.0;
    int tot_clip = 0;
    for (int di = 0; di < 4; di++) {
        res_t *res = (res_t*)calloc((size_t)NC, sizeof(res_t));
        double *y = y_all + di * NC;
        pthread_t th[16]; job_t jb[16];
        for (int t = 0; t < NT; t++) {
            jb[t] = (job_t){t, di, t * NC / NT, (t + 1) * NC / NT, res};
            pthread_create(&th[t], NULL, wrk, &jb[t]);
        }
        for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
        uint64_t th18=0, th20=0, th21=0, tnB=0, th26=0, tf0=0, tf1=0;
        int nz = 0, nclip = 0;
        double sall = 0.0, sy = 0.0, sp18 = 0.0, sp21 = 0.0, sp26 = 0.0;
        double coh[4] = {0};
        for (int i = 0; i < NC; i++) {
            th18+=res[i].h18; th20+=res[i].h20; th21+=res[i].h21; tnB+=res[i].nB; th26+=res[i].h26;
            tf0+=res[i].hf26_0; tf1+=res[i].hf26_1;
            sall+=res[i].q; sp18+=res[i].p18; sp21+=res[i].p21; sp26+=res[i].p26;
            double yi = res[i].q < C_CLIP ? res[i].q : C_CLIP;
            if (res[i].q > C_CLIP) nclip++;
            y[i] = yi; sy += yi;
            coh[i / 512] += res[i].q / 512.0;
            if (res[i].h26 == 0) nz++;
            if (fp) fprintf(fp, "%d,%08x,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.12e\n",
                            di, DW12_4[di], res[i].ci,
                            (unsigned long long)res[i].h18, (unsigned long long)res[i].h20,
                            (unsigned long long)res[i].h21, (unsigned long long)res[i].nB,
                            (unsigned long long)res[i].h26, (unsigned long long)res[i].hf26_0,
                            (unsigned long long)res[i].hf26_1, res[i].q);
        }
        tot_clip += nclip;
        double mall = sall / NC, my = sy / NC, s2 = 0.0, s2y = 0.0, ssb = 0.0, ssw = 0.0;
        for (int i = 0; i < NC; i++) {
            s2 += (res[i].q - mall) * (res[i].q - mall);
            s2y += (y[i] - my) * (y[i] - my);
        }
        for (int c = 0; c < 4; c++) ssb += 512.0 * (coh[c] - mall) * (coh[c] - mall);
        for (int i = 0; i < NC; i++) ssw += (res[i].q - coh[i / 512]) * (res[i].q - coh[i / 512]);
        double F = (ssb / 3.0) / (ssw / (double)(NC - 4));
        double var = s2 / (NC - 1.0), vary = s2y / (NC - 1.0), se = sqrt(var / NC);
        double t99 = mall - 2.328 * se;
        double ceb99 = clipped_mp_lcb(y, NC, C_CLIP, 0.01);
        double cbonf99 = clipped_mp_lcb(y, NC, C_CLIP, 0.0025);
        double cmin = coh[0]; for (int c = 1; c < 4; c++) if (coh[c] < cmin) cmin = coh[c];
        printf("DW12=0x%08x (NC=%d, nz=%d, clip=%d): mean_h18=%.2f(2^%.4f) mean_h20=%.2f mean_h21=%.2f(2^%.4f) mean_h26=%.2f(2^%.4f, nB=%llu) f26_0=%.4f f26_1=%.4f\n",
               DW12_4[di], NC, nz, nclip, (double)th18/NC, log2(sp18/NC), (double)th20/NC, (double)th21/NC, log2(sp21/NC),
               (double)th26/NC, log2(sp26/NC), (unsigned long long)tnB, (double)tf0/(double)th26, (double)tf1/(double)th26);
        printf("  q_pt=2^%.5f  Y_mean=2^%.5f  t99=2^%.5f  cEB99(d=.01)=2^%.5f  cBonf99(d=.0025)=2^%.5f  cmin512=2^%.5f\n",
               log2(mall), log2(my), log2(t99), log2(ceb99), log2(cbonf99), log2(cmin));
        printf("  sd/m=%.4f  sdY/mY=%.4f  coh=[2^%.5f,2^%.5f,2^%.5f,2^%.5f]  F=%.4f\n",
               sqrt(var)/mall, sqrt(vary)/my, log2(coh[0]), log2(coh[1]), log2(coh[2]), log2(coh[3]), F);
        if (ceb99 < min_ceb99) min_ceb99 = ceb99;
        if (cbonf99 < min_cbonf99) min_cbonf99 = cbonf99;
        if (t99 < min_t99) min_t99 = t99;
        if (mall < min_pt) min_pt = mall;
        wmean += wts[di] * mall;
        free(res);
    }
    double pool_ceb99 = clipped_mp_lcb(y_all, 4 * NC, C_CLIP, 0.01);
    free(y_all);
    if (fp) fclose(fp);
    printf("SUMMARY (8,192 fresh disjoint cores, C=2^-122, clipped=%d/8192):\n", tot_clip);
    printf("  wmean=2^%.5f  min_pt=2^%.5f  min_t99=2^%.5f  min_cEB99=2^%.5f  min_cBonf99=2^%.5f  pool_cEB99=2^%.5f\n",
           log2(wmean), log2(min_pt), log2(min_t99), log2(min_ceb99), log2(min_cbonf99), log2(pool_ceb99));
    return 0;
}
```

## 9. Verbatim Full-`2^32` H5 `W[9..7]` Closure Calibrator C Source (`calib_h5_large.c`, SHA-256 `2c60a52c6d541c3fd968247adca8c7e334c6880d17fd8f9c6271b2260eccd0d7`)
Offline-run full-`2^32` size-biased calibrator (`5915` bytes, `136` lines; `N_SB=512/512/256`, raw output `h5_large_out.txt` SHA-256 `fa7dbe148514091e179dbecc4bcc9c0def285ff6a9af69fd74b650707fe89117`). `F_NZ` (37 atoms, max `128 = CAP_W7`) reproduces verbatim to `4.97e-11`.
```c
/* Exact full-2^32 size-biased calibration of W[9], W[8], W[7] closure multiplicities
 * across all 4 d5 branches DW5_4 = {0x81544180, 0x81344180, 0x7f544180, 0x7f344180}.
 * Outputs per-trial exact counts to stdout/csv for bootstrap LCB & burst MC. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>

static inline uint32_t ror32(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t s0(uint32_t x){ return ror32(x,7)^ror32(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return ror32(x,17)^ror32(x,19)^(x>>10); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g){ return g^(e&(f^g)); }
static inline uint64_t splitmix64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}

static uint32_t s0_inv_tab[32];
static void init_s0_inv(void){
    uint32_t A[32], B[32];
    for (int i = 0; i < 32; i++) { A[i] = s0(1u << i); B[i] = 1u << i; }
    for (int col = 0; col < 32; col++) {
        int piv = -1;
        for (int r = col; r < 32; r++) if ((A[r] >> col) & 1u) { piv = r; break; }
        uint32_t t = A[col]; A[col] = A[piv]; A[piv] = t;
        t = B[col]; B[col] = B[piv]; B[piv] = t;
        for (int r = 0; r < 32; r++) if (r != col && ((A[r] >> col) & 1u)) {
            A[r] ^= A[col]; B[r] ^= B[col];
        }
    }
    for (int col = 0; col < 32; col++) s0_inv_tab[col] = B[col];
}
static inline uint32_t s0_inv(uint32_t y){
    uint32_t x = 0;
    while (y) { int b = __builtin_ctz(y); x ^= s0_inv_tab[b]; y &= y - 1u; }
    return x;
}

static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};

#define NT 16
#define NW9 32   /* 512 exact full-2^32 size-biased W9 AND 512 W8! */
#define NW7 16   /* 256 exact full-2^32 size-biased W7! */

typedef struct {
    int tid;
    uint32_t w9_m[NW9], w8_m[NW9], w7_m[NW7], w7_ds0[NW7];
} job_t;

static void *wrk(void *arg){
    job_t *j = (job_t*)arg;
    uint64_t st = 0x20261229c0000000ULL ^ ((uint64_t)(j->tid + 1) * 0x9e3779b97f4a7c15ULL);
    const uint32_t DW16 = 0xeeffe000u, NEG_DW15 = 0xf6020000u;
    for (int t = 0; t < NW9; t++) {
        int br = (j->tid * NW9 + t) & 3;
        uint32_t dw14 = DW14_4[br], d5 = DW5_4[br];
        uint32_t w14 = (uint32_t)splitmix64(&st);
        uint32_t d9 = DW16 - (s1(w14 + dw14) - s1(w14));
        uint32_t e8 = (uint32_t)splitmix64(&st), e8p = (uint32_t)splitmix64(&st);
        uint32_t e7 = (uint32_t)splitmix64(&st), e7p = (uint32_t)splitmix64(&st);
        uint32_t c9 = (uint32_t)splitmix64(&st), w9_0 = (uint32_t)splitmix64(&st);
        uint32_t e6_0 = c9 - w9_0, e6p_0 = e6_0 + d5;
        uint32_t dw8_0 = 0x80000000u - (s0(w9_0 + d9) - s0(w9_0));
        uint32_t dC8_b = (ch32(e8p, e7p, e6p_0) - ch32(e8, e7, e6_0)) + dw8_0;
        /* Optimize inner loop by precomputing xor-diff masks: ch(e,f,g) = g ^ (e&(f^g)) */
        uint32_t d8_fg = e8 ^ e8p, e8_inv = ~e8;
        uint32_t m9 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w9 = (uint32_t)w;
            uint32_t e6 = c9 - w9, e6p = e6 + d5;
            uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
            if ((uint32_t)(dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8) == 0u) m9++;
        }
        (void)d8_fg; (void)e8_inv;
        j->w9_m[t] = m9;

        uint32_t c8 = (uint32_t)splitmix64(&st), w8_0 = (uint32_t)splitmix64(&st);
        uint32_t e5_0 = c8 - w8_0;
        uint32_t dw7_0 = (0u - DW16) - (s0(w8_0 + dw8_0) - s0(w8_0));
        uint32_t dC7_b = (ch32(e7p, e6p_0, e5_0) - ch32(e7, e6_0, e5_0)) + dw7_0;
        uint32_t m8 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w8 = (uint32_t)w;
            uint32_t e5 = c8 - w8;
            uint32_t dw7 = (0u - DW16) - (s0(w8 + dw8_0) - s0(w8));
            if ((uint32_t)(dC7_b - (ch32(e7p, e6p_0, e5) - ch32(e7, e6_0, e5)) - dw7) == 0u) m8++;
        }
        j->w8_m[t] = m8;
    }
    for (int t = 0; t < NW7; t++) {
        int br = (j->tid * NW7 + t) & 3;
        uint32_t d5 = DW5_4[br];
        uint32_t w7_0 = (uint32_t)splitmix64(&st);
        uint32_t w7p_0 = s0_inv(s0(w7_0) + NEG_DW15);
        uint32_t dw7 = w7p_0 - w7_0;
        uint32_t e6 = (uint32_t)splitmix64(&st), e6p = e6 + d5;
        uint32_t e5 = (uint32_t)splitmix64(&st), c7 = (uint32_t)splitmix64(&st);
        uint32_t e4_0 = c7 - w7_0;
        uint32_t tgt = ch32(e6p, e5, e4_0) - ch32(e6, e5, e4_0);
        uint32_t ds0_n = 0, both_n = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w7 = (uint32_t)w;
            if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == NEG_DW15) {
                ds0_n++;
                uint32_t e4 = c7 - w7;
                if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt) both_n++;
            }
        }
        j->w7_ds0[t] = ds0_n;
        j->w7_m[t] = both_n;
    }
    return NULL;
}

int main(int argc, char **argv){
    init_s0_inv();
    pthread_t th[NT]; job_t jb[NT] = {0};
    for (int i=0;i<NT;i++) { jb[i].tid=i; pthread_create(&th[i], NULL, wrk, &jb[i]); }
    for (int i=0;i<NT;i++) pthread_join(th[i], NULL);
    FILE *fp = (argc > 1) ? fopen(argv[1], "w") : stdout;
    fprintf(fp, "W9:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) fprintf(fp, " %u", jb[i].w9_m[t]);
    fprintf(fp, "\nW8:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) fprintf(fp, " %u", jb[i].w8_m[t]);
    fprintf(fp, "\nW7:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) fprintf(fp, " %u", jb[i].w7_m[t]);
    fprintf(fp, "\nW7_DS0:");
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) fprintf(fp, " %u", jb[i].w7_ds0[t]);
    fprintf(fp, "\n");
    if (fp != stdout) fclose(fp);
    return 0;
}
```

## 10. Verbatim `N=8,388,608` Phase-1 Outer Calibrator C Source (`calib_r41_sf_p1_r7d.c`, SHA-256 `1b2a7d8594ff98483b749794eede68bb0e91f57530d31a20266aabec42b8894d`)
Offline-run `8,388,608`-outer (`2^23`, seed `0x20261229d7000000ULL`) Phase-1 calibrator (`13606` bytes, `227` lines) verifying `w15/out = 1591.2105` (`99% CI [1588.4133, 1594.0078]`), `eq14/out = 4.001550` (`sd=26.1567`, `max=15,212`, `99% CI [3.978288, 4.024812]`), and `lo7/out = 0.249653` (`sd=2.3498`, `max=903`, `99% CI [0.247563, 0.251743]`). `P1_G_WIN` is sized conservatively against `eq14/out = 3.6854`.
```c
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <string.h>

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t rr(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return rr(x,2)^rr(x,13)^rr(x,22);}
static inline uint32_t S1(uint32_t x){return rr(x,6)^rr(x,11)^rr(x,25);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static inline uint64_t sm64(uint64_t *st){
    uint64_t z=(*st+=0x9e3779b97f4a7c15ULL);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return z^(z>>31);
}
static void step_bwd_s(uint32_t a1,uint32_t a0,uint32_t b0,uint32_t c0,
                       uint32_t e1,uint32_t e0,uint32_t f0,uint32_t g0,
                       uint32_t w,uint32_t k,uint32_t *d0,uint32_t *h0){
    uint32_t t1=a1-(S0(a0)+maj32(a0,b0,c0));
    *d0=e1-t1; *h0=t1-S1(e0)-ch32(e0,f0,g0)-k-w;
}
#define DW17_C 0x80000000u
#define DW16_C 0xeeffe000u
#define DW15_C 0x09fe0000u
#define DW13_C 0x20c810a2u
static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};
static const uint32_t F13_REPS[8] = {
    0x8f387c78u,0x8f3a7479u,0xcfb87e7cu,0xcfba767du,
    0x0f3a7870u,0x0f387071u,0x4fba7a74u,0x4fb87275u
};
typedef struct {
    uint32_t C15,C15p,T1_11,T1_11p,C14,C14p,K10,K10p,DC[4];
    uint32_t E14,E14p,E13,E13p,A12,A12p,A11,A11p,A10,A10p,A9,A9p;
    uint32_t T1_13,T1_13p,T1_12,T1_12p,C13_b,C13p_b;
    uint32_t CH14_0,CH14p_0,NE14,NE14p,NE13,NE13p,MJ10_0,MJ10_X,MJ10p_0,MJ10p_X;
    uint64_t n_w15, n_pass, n_eq14[4], n_lo7_a, n_lo7_b;
    uint64_t cur_eq, cur_lo7, cur_w15;
    double eq_sum, eq_sq, lo7_sum, lo7_sq, w15_sum, w15_sq;
    uint64_t max_eq, max_lo7;
} ctx_t;

static void check_eq14(ctx_t *p, uint32_t w15, uint32_t w14, uint32_t br) {
    p->n_eq14[br]++; p->cur_eq++;
    uint32_t d14 = DW14_4[br];
    uint32_t e12 = p->C15 - w15, e12p = p->C15p - (w15 + DW15_C);
    uint32_t e11 = p->C14 - ch32(p->E14,p->E13,e12) - w14;
    uint32_t e11p = p->C14p - ch32(p->E14p,p->E13p,e12p) - (w14 + d14);
    uint32_t c13 = p->C13_b - ch32(p->E13,e12,e11);
    uint32_t c13p = p->C13p_b - ch32(p->E13p,e12p,e11p);
    uint32_t a8 = e12 - p->T1_11, a8p = e12p - p->T1_11p;
    uint32_t t1_10 = p->A11 - (S0(p->A10) + maj32(p->A10,p->A9,a8));
    uint32_t t1_10p = p->A11p - (S0(p->A10p) + maj32(p->A10p,p->A9p,a8p));
    uint32_t a7 = e11 - t1_10, a7p = e11p - t1_10p;
    uint32_t t2_9 = S0(p->A9) + maj32(p->A9,a8,a7), t2_9p = S0(p->A9p) + maj32(p->A9p,a8p,a7p);
    uint32_t ka6 = p->A10 - t2_9, ka6p = p->A10p - t2_9p;
    uint32_t dC12_ref = (p->T1_12p - S1(e12p)) - (p->T1_12 - S1(e12)) - 0xffdfd000u;
    uint32_t dK8 = (S0(a8p) - p->A9p) - (S0(a8) - p->A9);
    uint32_t dck = dC12_ref + dK8;
    for (int c=0;c<8;c++) {
        uint32_t rep = F13_REPS[c];
        uint32_t e10=c13-rep, e10p=c13p-(rep+DW13_C), a6=e10-ka6, a6p=e10p-ka6p;
        if (((dck - (ch32(e12p,e11p,e10p)-ch32(e12,e11,e10)) + (maj32(a8p,a7p,a6p)-maj32(a8,a7,a6))) & 127u) == 0u) {
            if (c<4) p->n_lo7_a++; else p->n_lo7_b++;
            p->cur_lo7++;
        }
    }
}
static void dfs_lvl(ctx_t *p, int B, uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, int ceq) {
    if (B == 32) {
        uint32_t b0 = ((w14>>24u)&1u)^1u, b1 = ((w14>>20u)&1u)^1u;
        check_eq14(p, w15, w14, (b0<<1u)|b1);
        return;
    }
    uint32_t b15_lo=0, b15_hi=1, b14_lo=0, b14_hi=1;
    uint32_t b1_br=(B>20)?(((w14>>20u)&1u)^1u):0u, b0_br=(B>24)?(((w14>>24u)&1u)^1u):0u;
    switch (B) {
        case 4:  b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 14: b15_lo=b15_hi=((w15>>10)&1)^1; break;
        case 16: b15_lo=b15_hi=((w15>>12)&1)^1; break;
        case 17: b15_lo=b15_hi=1; break;
        case 19: b15_lo=b15_hi=(w15>>10)&1; break;
        case 21: b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 23: b15_lo=b15_hi=((w15>>6)&1)^b1_br; break;
        case 25: b15_lo=b15_hi=0; break;
        case 26: b15_lo=b15_hi=((w15>>16)^(w15>>23)^(w15>>24))&1; break;
        case 27: b15_lo=b15_hi=0; break;
        case 28: b15_lo=b15_hi=((w15>>13)&1)^1; break;
        case 29: b15_lo=b15_hi=(w15>>8)&1; break;
        case 31: b15_lo=b15_hi=((w15>>10)&1)^b0_br; break;
    }
    switch (B) {
        case 4: case 5: case 8: case 11: case 14: case 26: b14_lo=b14_hi=0; break;
        case 7: case 9: case 15: case 18: case 19: case 22: case 30: b14_lo=b14_hi=1; break;
        case 23: b14_lo=b14_hi=((w14>>12)&1)^1; break;
        case 25: b14_lo=b14_hi=(w14>>10)&1; break;
        case 29: b14_lo=b14_hi=((w14>>10)&1)^1; break;
        case 31: b14_lo=b14_hi=((w14>>10)^(w14>>27)^1)&1; break;
    }
    uint32_t br_idx=(b0_br<<1u)|b1_br;
    uint32_t dcb=(p->DC[br_idx]>>B)&1u, dw14b=(DW14_4[br_idx]>>B)&1u, dw15b=(DW15_C>>B)&1u;
    uint32_t c15b=(p->C15>>B)&1,c15pb=(p->C15p>>B)&1,t11b=(p->T1_11>>B)&1,t11pb=(p->T1_11p>>B)&1;
    uint32_t c14b=(p->C14>>B)&1,c14pb=(p->C14p>>B)&1,k10b=(p->K10>>B)&1,k10pb=(p->K10p>>B)&1;
    uint32_t ch14_0=(p->CH14_0>>B)&1,ch14p0=(p->CH14p_0>>B)&1,ne14b=(p->NE14>>B)&1,ne14pb=(p->NE14p>>B)&1;
    uint32_t e13b=(p->E13>>B)&1,e13pb=(p->E13p>>B)&1,ne13b=(p->NE13>>B)&1,ne13pb=(p->NE13p>>B)&1;
    uint32_t mj10_0=(p->MJ10_0>>B)&1,mj10_x=(p->MJ10_X>>B)&1,mj10p0=(p->MJ10p_0>>B)&1,mj10px=(p->MJ10p_X>>B)&1;
    uint32_t a9b=(p->A9>>B)&1,a9pb=(p->A9p>>B)&1;
    for (uint32_t b15=b15_lo;b15<=b15_hi;b15++) {
        p->n_w15++; p->cur_w15++;
        uint32_t w15pb=(b15+dw15b+cw15p)&1, ncw15p=(b15+dw15b+cw15p)>>1;
        int e12v=(int)c15b-(int)b15-(int)ce12; uint32_t e12b=e12v&1, nce12=e12v<0;
        int e12pv=(int)c15pb-(int)w15pb-(int)ce12p; uint32_t e12pb=e12pv&1, nce12p=e12pv<0;
        int a8v=(int)e12b-(int)t11b-(int)ca8; uint32_t a8b=a8v&1, nca8=a8v<0;
        int a8pv=(int)e12pb-(int)t11pb-(int)ca8p; uint32_t a8pb=a8pv&1, nca8p=a8pv<0;
        uint32_t ch14=ch14_0^(ne14b&e12b), ch14p=ch14p0^(ne14pb&e12pb);
        uint32_t mj10=mj10_0^(mj10_x&a8b), mj10p=mj10p0^(mj10px&a8pb);
        for (uint32_t b14=b14_lo;b14<=b14_hi;b14++) {
            uint32_t w14pb=(b14+dw14b+cw14p)&1, ncw14p=(b14+dw14b+cw14p)>>1;
            int e11v=(int)c14b-(int)ch14-(int)b14-(int)be11; uint32_t e11b=e11v&1, nbe11=(uint32_t)((-e11v+1)>>1);
            int e11pv=(int)c14pb-(int)ch14p-(int)w14pb-(int)be11p; uint32_t e11pb=e11pv&1, nbe11p=(uint32_t)((-e11pv+1)>>1);
            int a7v=(int)e11b+(int)k10b+(int)mj10+(int)ca7; uint32_t a7b=a7v&1, nca7=a7v>>1;
            int a7pv=(int)e11pb+(int)k10pb+(int)mj10p+(int)ca7p; uint32_t a7pb=a7pv&1, nca7p=a7pv>>1;
            uint32_t ch13=(e13b&e12b)^(ne13b&e11b), ch13p=(e13pb&e12pb)^(ne13pb&e11pb);
            uint32_t mj9=(a9b&a8b)^((a9b^a8b)&a7b), mj9p=(a9pb&a8pb)^((a9pb^a8pb)&a7pb);
            int s=(int)dcb+(int)ch13-(int)ch13p+(int)mj9p-(int)mj9+ceq;
            if (s&1) continue;
            p->n_pass++;
            dfs_lvl(p,B+1,w15|(b15<<B),w14|(b14<<B),nce12,ncw15p,nce12p,nca8,nca8p,nbe11,ncw14p,nbe11p,nca7,nca7p,s>>1);
        }
    }
}
typedef struct { int tid, nout; uint64_t seed; ctx_t acc; } job_t;
static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t RCA=0x0b4d133cu,RCE=0x8aa5001au,RW17=0x9f925b84u,RW16=0xfd0c39adu;
    const uint32_t CXA=0xa2140240u,MA19=0x22140240u,A1_19=0x02000040u,A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u,E1_20=0x00000200u,E2_20=0x00082000u,ME19=0x20040200u,DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u,C0V=0x50081084u,C2M=0x50a11494u,C2V=0x40001084u,C4V=0x40000200u;
    uint64_t rng = j->seed ^ ((uint64_t)(j->tid+1)*0x9e3779b97f4a7c15ULL);
    ctx_t p; memset(&p, 0, sizeof(p));
    for (int i = 0; i < j->nout; i++) {
        uint32_t u[6]; for(int q=0;q<6;q++) u[q]=(uint32_t)sm64(&rng);
        uint32_t A16=(u[0]&~(CXA|C0M))|(CXA|C0V);
        uint32_t db=u[1]&~MA19, AL15=db|A1_19, AR15=db|A2_19;
        uint32_t gb=u[2]&~(ME20|C2M), EL16=gb|(E1_20|C2V), ER16=gb|(E2_20|C2V);
        uint32_t hb=u[3]&~ME19, EL15=hb|ME19, ER15=hb;
        uint32_t ER14=u[4]|C4V, EL14=ER14+DE18, AL14=u[5], AR14=AL14^DW17_C;
        uint32_t A18=RCA+RW17, E18=RCE+RW17;
        uint32_t d17,h17,d17p,h17p,d16,h16,d16p,h16p;
        step_bwd_s(A18,A16,AL15,AL14,E18,EL16,EL15,EL14,RW17,K[17],&d17,&h17);
        step_bwd_s(A18,A16,AR15,AR14,E18,ER16,ER15,ER14,RW17^DW17_C,K[17],&d17p,&h17p);
        step_bwd_s(A16,AL15,AL14,d17,EL16,EL15,EL14,h17,RW16,K[16],&d16,&h16);
        step_bwd_s(A16,AR15,AR14,d17p,ER16,ER15,ER14,h17p,RW16+DW16_C,K[16],&d16p,&h16p);
        uint32_t A16s=AL15,A15=AL14,A14=d17,A13=d16,E16s=EL15,E15=EL14,E14=h17,E13=h16;
        uint32_t A16p=AR15,A15p=AR14,A14p=d17p,A13p=d16p,E16p=ER15,E15p=ER14,E14p=h17p,E13p=h16p;
        p.E14=E14; p.E13=E13; p.E14p=E14p; p.E13p=E13p;
        uint32_t T1_15=A16s-(S0(A15)+maj32(A15,A14,A13)), T1_15p=A16p-(S0(A15p)+maj32(A15p,A14p,A13p));
        uint32_t A12=E16s-T1_15, A12p=E16p-T1_15p; p.A12=A12; p.A12p=A12p;
        p.C15=T1_15-S1(E15)-ch32(E15,E14,E13)-K[15]; p.C15p=T1_15p-S1(E15p)-ch32(E15p,E14p,E13p)-K[15];
        uint32_t T1_14=A15-(S0(A14)+maj32(A14,A13,A12)), T1_14p=A15p-(S0(A14p)+maj32(A14p,A13p,A12p));
        uint32_t A11=E15-T1_14, A11p=E15p-T1_14p; p.A11=A11; p.A11p=A11p;
        p.C14=T1_14-S1(E14)-K[14]; p.C14p=T1_14p-S1(E14p)-K[14];
        uint32_t T1_13=A14-(S0(A13)+maj32(A13,A12,A11)), T1_13p=A14p-(S0(A13p)+maj32(A13p,A12p,A11p));
        uint32_t A10=E14-T1_13, A10p=E14p-T1_13p; p.T1_13=T1_13; p.T1_13p=T1_13p;
        p.C13_b=T1_13-S1(E13)-K[13]; p.C13p_b=T1_13p-S1(E13p)-K[13];
        uint32_t dC13=(T1_13p-S1(E13p))-(T1_13-S1(E13))-DW13_C;
        uint32_t T1_12=A13-(S0(A12)+maj32(A12,A11,A10)), T1_12p=A13p-(S0(A12p)+maj32(A12p,A11p,A10p));
        uint32_t A9=E13-T1_12, A9p=E13p-T1_12p; p.T1_12=T1_12; p.T1_12p=T1_12p;
        p.T1_11=A12-(S0(A11)+maj32(A11,A10,A9)); p.T1_11p=A12p-(S0(A11p)+maj32(A11p,A10p,A9p));
        p.K10=S0(A10)-A11; p.K10p=S0(A10p)-A11p;
        uint32_t base_dc=dC13+((S0(A9p)-A10p)-(S0(A9)-A10));
        for (int br=0;br<4;br++) p.DC[br]=base_dc-DW5_4[br];
        p.A10=A10; p.A10p=A10p; p.A9=A9; p.A9p=A9p;
        p.CH14_0=E14&E13; p.CH14p_0=E14p&E13p;
        p.NE14=~E14; p.NE14p=~E14p; p.NE13=~E13; p.NE13p=~E13p;
        p.MJ10_0=A10&A9; p.MJ10_X=A10^A9; p.MJ10p_0=A10p&A9p; p.MJ10p_X=A10p^A9p;
        p.cur_eq=0; p.cur_lo7=0; p.cur_w15=0;
        dfs_lvl(&p,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
        p.eq_sum += (double)p.cur_eq; p.eq_sq += (double)p.cur_eq*(double)p.cur_eq;
        p.lo7_sum += (double)p.cur_lo7; p.lo7_sq += (double)p.cur_lo7*(double)p.cur_lo7;
        p.w15_sum += (double)p.cur_w15; p.w15_sq += (double)p.cur_w15*(double)p.cur_w15;
        if (p.cur_eq > p.max_eq) p.max_eq = p.cur_eq;
        if (p.cur_lo7 > p.max_lo7) p.max_lo7 = p.cur_lo7;
    }
    j->acc = p; return NULL;
}
int main(void) {
    const int NOUT = 1 << 23, NT = 16; /* 8,388,608 fresh independent outers */
    pthread_t th[16]; job_t jb[16];
    for (int t=0;t<NT;t++){jb[t].tid=t; jb[t].nout=NOUT/NT; jb[t].seed=0x20261229d7000000ULL; pthread_create(&th[t],NULL,wrk,&jb[t]);}
    ctx_t s; memset(&s,0,sizeof(s));
    for (int t=0;t<NT;t++){
        pthread_join(th[t],NULL);
        s.n_w15+=jb[t].acc.n_w15; s.n_pass+=jb[t].acc.n_pass;
        s.n_lo7_a+=jb[t].acc.n_lo7_a; s.n_lo7_b+=jb[t].acc.n_lo7_b;
        s.eq_sum+=jb[t].acc.eq_sum; s.eq_sq+=jb[t].acc.eq_sq;
        s.lo7_sum+=jb[t].acc.lo7_sum; s.lo7_sq+=jb[t].acc.lo7_sq;
        s.w15_sum+=jb[t].acc.w15_sum; s.w15_sq+=jb[t].acc.w15_sq;
        if (jb[t].acc.max_eq>s.max_eq) s.max_eq=jb[t].acc.max_eq;
        if (jb[t].acc.max_lo7>s.max_lo7) s.max_lo7=jb[t].acc.max_lo7;
        for(int k=0;k<4;k++) s.n_eq14[k]+=jb[t].acc.n_eq14[k];
    }
    double N=(double)NOUT;
    double eq_m=s.eq_sum/N, eq_v=(s.eq_sq/N-eq_m*eq_m), eq_se=sqrt(eq_v/N);
    double l7_m=s.lo7_sum/N, l7_v=(s.lo7_sq/N-l7_m*l7_m), l7_se=sqrt(l7_v/N);
    double w_m=s.w15_sum/N, w_v=(s.w15_sq/N-w_m*w_m), w_se=sqrt(w_v/N);
    printf("N=%d fresh outers (seed 0x20261229d7000000):\n", NOUT);
    printf("  w15/out  = %.4f  sd=%.2f  se=%.4f  99%%CI=[%.4f, %.4f]\n", w_m, sqrt(w_v), w_se, w_m-2.5758*w_se, w_m+2.5758*w_se);
    printf("  pass/out = %.4f\n", s.n_pass/N);
    printf("  eq14/out = %.6f  sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", eq_m, sqrt(eq_v), eq_se, eq_m-2.5758*eq_se, eq_m+2.5758*eq_se, (unsigned long long)s.max_eq);
    printf("  eq14 br  = [%.4f, %.4f, %.4f, %.4f]\n", s.n_eq14[0]/N, s.n_eq14[1]/N, s.n_eq14[2]/N, s.n_eq14[3]/N);
    printf("  lo7/out  = %.6f  (A=%.6f B=%.6f) sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", l7_m, s.n_lo7_a/N, s.n_lo7_b/N, sqrt(l7_v), l7_se, l7_m-2.5758*l7_se, l7_m+2.5758*l7_se, (unsigned long long)s.max_lo7);
    return 0;
}
```

## 11. Offline PRNG Justification, Seed-Domain Audit & Independent `ChaCha20` Cross-Check (`H-EXP-PRNG`, `H11`)

### 11.1 Published Reference for `SplitMix64`
The three embedded offline C calibrators (`calib_r41_sf_holdout8192_r7b.c` §8, `calib_h5_large.c` §9, and `calib_r41_sf_p1_r7d.c` §10) and the live Python scripts use `SplitMix64` (Steele, Lea & Flood, *Fast Splittable Pseudorandom Number Generators*, OOPSLA 2014, validated against TestU01 including BigCrush and DieHarder; exact Stafford Mix13 constants `gamma=0x9e3779b97f4a7c15`, `m1=0xbf58476d1ce4e5b9`, `m2=0x94d049bb133111eb`, shifts `30/27/31`, also known to pass TestU01 BigCrush and PractRand).

### 11.2 Seed-Domain Disjointness & Honest Weyl-Sequence Audit Across All 3 Embedded C Calibrators
Exact initial 64-bit state formulas (`gamma = 0x9e3779b97f4a7c15ULL`, `st_{n+1} = st_n + gamma mod 2^64`):
- **Holdout (`calib_r41_sf_holdout8192_r7b.c`, §8):** `ci = 100000 + 4096*di + idx` (`di in 0..3`, `idx in 0..2047`; disjoint `ci` vs legacy R6 `10000..18191` and R7 `8192..22527`), `st = 0x20261229b7000000ULL ^ ((uint64_t)(ci + 1) * gamma)` (`8,192` streams, max `< 2^26` draws/stream).
- **H5 (`calib_h5_large.c`, §9):** `tid in 0..15`, `st = 0x20261229c0000000ULL ^ ((uint64_t)(tid + 1) * gamma)` (`16` streams, max `< 2^9` draws/stream).
- **Phase-1 (`calib_r41_sf_p1_r7d.c`, §10):** `tid in 0..15`, `st = 0x20261229d7000000ULL ^ ((uint64_t)(tid + 1) * gamma)` (`16` streams, max `< 2^22` draws/stream).

Exact modular Weyl-sequence audit (`pos = (st * gamma^-1) mod 2^64` across all `8,192 + 16 + 16 = 8,224` streams):
- `8,224 / 8,224` distinct initial 64-bit states; `0` pairwise intersections across panels (`ho & h5 = 0`, `ho & p1 = 0`, `h5 & p1 = 0`).
- Minimum **cross-panel** Weyl-step gap: `19,830,333,881,803` (`~2^44` >> max stream length `2^26`), between `p1:tid=0` and `ho:di=3,idx=1835,ci=114123` -> **provably zero cross-panel overlap**.
- Minimum **intra-panel** Weyl-step gap: `p1` = `117,619,635,859,226,634` (`> 2^56`), `h5` = `113,467,495,452,508,158` (`> 2^56`) -> **provably zero intra-panel overlap**.
- Holdout vs legacy R6/R7 `ci` range (same tag `0x20261229b7000000ULL`): `0` index overlap, min Weyl gap `77,908` (`~2^16`).
- **Honest disclosure — holdout internal Weyl-sequence shift:** Because `0x20261229b7000000ULL` has 24 zero low bits, XORing it into `(ci+1)*gamma` preserves low-bit increments and produces `769` pairs within the `8,192`-core holdout (`1,475/8,192` cores, `442` cross-`DW12`) with Weyl gap `< 2^25` (min gap `12` between `ci=105674` and `105686`; `gap=91` occurs `218` times; max `< 2^14`). Because each core consumes its first 6 draws as outer state `u[0..5]` before entering independent rounds, empirical Pearson correlation of `q` across those `769` pairs is `r = -0.06991` (`SE = 0.03611`, `z = -1.94`), and the `6,717` non-participating cores have mean `2^-123.52169` vs `2^-123.51484` overall. To verify that neither `SplitMix64` nor these Weyl shifts bias any result, Section 11.3 re-runs all three calibrators under a **cryptographically independent `ChaCha20-RFC8439-CTR` CSPRNG** with strictly disjoint 96-bit nonces and zero stream overlap.

### 11.3 Independent `ChaCha20-RFC8439-CTR` Cross-Check (OS Entropy Seed, Zero Overlap)
- **PRNG:** Self-contained RFC 8439 20-round `ChaCha20-CTR` (`chacha20_prng.h`), completely unrelated algebraically to both `SplitMix64` and `SHA-256`. Startup KAT asserts exact RFC 8439 Section 2.3.2 block-1 keystream words (`out[0]=0xe4e7f110`, `out[1]=0x15593bd1`, `out[15]=0x4e3c50a2`, matching `10 f1 e7 e4 ... a2 50 3c 4e`).
- **Fresh OS Seed (`/dev/urandom`, 256 bits, recorded verbatim):** `57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc` (`os_seed.hex` SHA-256 `1ca922e4c8a18e22a652fabb578bdddff87e1bb4d0ff395438c2f36352d8fd28`).
- **Disjoint 96-bit Nonces:** `(panel_id, stream_hi, stream_lo)` = `(1, di, ci)` for Holdout (`8,192` streams), `(2, tid, 0)` for `P1` (`64` streams), `(3, tid, 0)` for `H5` (`64` streams) -> **provably zero overlap across all `8,320` streams**.
- **Environment & Commands (`centurion`, `gcc -O3 -std=c99 -Wall -Wextra -pthread -lm`, Nomad job `sha256-r41-r7e-cc20-xcheck2-20261229T092211Z-6d89`, 64 threads):**
  - `./xcheck_p1_cc20 <SEED> 8388608 > p1_cc20.log`
  - `./xcheck_h5_cc20 <SEED> > h5_cc20.log`
  - `./xcheck_holdout8192_cc20 <SEED> holdout8192_cc20.csv > ho_cc20.log`
- **Artifact SHA-256 Digests:**
  - `chacha20_prng.h`: `9bd76a7baf21923fb755106302f2b5d99f85ab2590403a2129262a8d1dc1d6b5`
  - `xcheck_p1_cc20.c`: `2b89cd5c18afc803b1a1116952f214fa1a69180badf665b5b98eeea68a6ab177`
  - `xcheck_h5_cc20.c`: `4a541db4cea0ba317ade9c287639c9b8f063b6d13f3fecfcd5083d8c1c7c139d`
  - `xcheck_holdout8192_cc20.c`: `2ebbbe67807915589e664817304bb771b75943d7d5c9df8adf5f9eef97c11f6b`
  - `p1_cc20.log`: `14ffb31e2c1bcf0ec19d5b1b55f7f6366fed4f196af5308a8eeb4b809c363280`
  - `h5_cc20.log`: `1fe31f88ee48a1addae07a6db41aadbbd8143ce05efb939394a72bc2ae3c940b`
  - `ho_cc20.log`: `8c47d993fe0bd70f2e90a5c44830603da7b330f668518d8e01fddfa697e86377`
  - `holdout8192_cc20.csv`: `0d9329ab7cfa30dfd1e5187ada678f427e702900f75f6a26d369f70d63fdae71`

| Panel / Metric | `SplitMix64` (Claimed §§8-10) | `ChaCha20-CTR` (OS Seed, 0 Overlap) | Diff / Welch `z` |
|---|---:|---:|---:|
| `P1` `w15/out` (`N=8,388,608`) | `1591.2105` (`sd=3145.35`) | `1590.0709` (`sd=3137.06`) | `z = -0.743` |
| `P1` `pass/out` (`N=8,388,608`) | `1106.8930` | `1106.1140` | `-0.07%` |
| `P1` `eq14/out` (`N=8,388,608`) | `4.001550` (`99% CI [3.9783, 4.0248]`) | `3.999917` (`99% CI [3.9769, 4.0229]`) | `z = -0.129` |
| `P1` `eq14 br` (`N=8,388,608`) | `[1.0009, 0.9983, 0.9985, 1.0038]` | `[1.0057, 0.9949, 0.9998, 0.9995]` | uniform `~1.00` |
| `P1` `lo7/out` (`N=8,388,608`) | `0.249653` (`99% CI [0.2476, 0.2517]`) | `0.250006` (`99% CI [0.2479, 0.2521]`) | `z = +0.307` |
| `H5` `W9` `E_SB[M]` / `kept(64)` | `8.023` / `0.99496` (`n=512`) | `8.266` / `0.99427` (`n=128`) | consistent |
| `H5` `W8` `E_SB[M]` / `kept(64)` | `9.596` / `0.99510` (`n=512`) | `10.328` / `0.99328` (`n=128`) | consistent |
| `H5` `W7` `E_SB[M]` / `kept(128)` | `8,659.305` / `0.80468` (`n=256`) | `7,126.141` / `0.82348` (`n=64`) | consistent |
| `H5` combined `pt(64,64,128)` | `0.79670` (charged `rho_w=0.635`) | `0.81325` (charged `rho_w=0.635`) | `+0.01655` |
| Holdout `0xffdfd000` `q_pt` (`2048`) | `2^-123.51468` (`nz=35, clip=4`) | `2^-123.47991` (`nz=33, clip=4`) | `+0.03477 b, z=+1.522` |
| Holdout `0xffe05000` `q_pt` (`2048`) | `2^-123.52284` (`nz=34, clip=3`) | `2^-123.50583` (`nz=36, clip=2`) | `+0.01701 b, z=+0.746` |
| Holdout `0xffe03000` `q_pt` (`2048`) | `2^-123.51430` (`nz=41, clip=8`) | `2^-123.51024` (`nz=38, clip=2`) | `+0.00405 b, z=+0.177` |
| Holdout `0xffdfb000` `q_pt` (`2048`) | `2^-123.50757` (`nz=44, clip=5`) | `2^-123.51122` (`nz=38, clip=5`) | `-0.00365 b, z=-0.156` |
| Holdout pooled `q_pt` (`8192`) | `2^-123.51484` (`var=1.133883e-75`, `cv=0.5116`) | `2^-123.50175` (`var=1.140627e-75`, `cv=0.5085`) | `+0.01309 b, z=+1.139, F=v_SM/v_CC=0.9941` |
| Holdout `min_cBonf99` (`C=2^-122`) | `2^-123.61649` (`p_s18=0.396000`) | `2^-123.60772` (`p_s18=0.397794`) | `+0.00877 b` |
| Holdout `min_cEB99` (`C=2^-122`) | `2^-123.60274` (`p_s18=0.398966`) | `2^-123.59370` (`p_s18=0.400720`) | `+0.00904 b` |
| Holdout `pool_cEB99` (`C=2^-122`) | `2^-123.54881` (`p_s18=0.410262`) | `2^-123.53531` (`p_s18=0.413154`) | `+0.01350 b` |

Every single metric agrees within normal sampling error (`|z| <= 1.522`; exact pooled variance ratio `F = v_SM/v_CC = 1.133883e-75 / 1.140627e-75 = 0.9941`, raw SD ratio `0.9970`, CV ratio `cv_CC/cv_SM = 0.5085/0.5116 = 0.9939` and `(cv_CC/cv_SM)^2 = 0.9879`; `f26_0/f26_1` in `[0.1249, 0.1253]` vs exact `0.1250`), and the claimed `SplitMix64` holdout estimators retained in `H6`/`H8` are strictly **more conservative** than the fresh OS-seeded `ChaCha20-CTR` run (`+0.001794` on `p_cbonf_s18` at `eq14=3.6854`, `cv_q=0.5250`).

### 11.4 Live `SplitMix64` Sanity Gate & Honest Scoping Limitations (`H11`)
- `verify_r41_stats_bounds.py` now executes `prng_ok(dig)` per trial on two disjoint seed slices (`dig[:8]`, `dig[8:16]`), drawing 64 `uint32` words each and gating `|z| < 6.0` on bit balance (`|pb-1024|<136`), LSB balance (`8<lb<56`), lag-1 autocorrelation (`|lg-1008|<135`), and cross-stream agreement (`|xr-1024|<136`), failing closed (`all_ok=0, pairs=0`). Across `5 x 256` independent seeds: `0%` FP. Direct `prng_ok(dig)` hostile constant mutants on `r7e-chk-0..63`: `gamma->0`, `m1->0`, `m2->0`, and `shift31->0` are ALL killed directly (`prng_ok=0/64, all_ok=0/64, pairs=0/64`). Both `m1->even` (`0xBF58476D1CE4E5B8`) and `m2->even` (`0x94D049BB133111EA`) **survive** (`prng_ok=64/64, all_ok=64/64, pairs=64/64` on `r7e-chk-0..63`; `prng_ok=256/256` on `r7e-chk-0..255`), because the final step `return (z ^ (z >> 31)) & M` folds `z[31]` into output bit 0, leaving LSB balance unchanged. (R7e previously mis-attributed an accidental `h26` lower-band miss on `r7e-mut-0..63` for `m2->even` to `prng_ok`; corrected here. An exact SplitMix64 reference KAT is omitted to stay within the `65,536 B` `experiments/` cap.)
- **Explicit limitations:** Reported CIs, bootstrap intervals, and Maurer-Pontil LCBs are **model-conditional diagnostic intervals under the reproducible PRNG sampling model**, NOT claims of hardware true-randomness, and finite PRNG cross-checks do **NOT** constitute a proof of cryptographic pseudorandomness or full-scale `2^114` independence.

### 11.5 Verbatim `chacha20_prng.h` (3,376 B, 91 lines, SHA-256 `9bd76a7baf21923fb755106302f2b5d99f85ab2590403a2129262a8d1dc1d6b5`)
```c
/* Self-contained RFC 8439 ChaCha20-CTR CSPRNG for independent PRNG cross-checks.
 * Key = 256-bit OS entropy read from /dev/urandom and recorded verbatim.
 * Nonce (96-bit) = (panel_id, stream_hi, stream_lo), disjoint across all panels & streams.
 * Startup KAT verifies RFC 8439 Section 2.3.2 block 1 keystream words 0, 1, 15. */
#ifndef CHACHA20_PRNG_H
#define CHACHA20_PRNG_H
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static inline uint32_t cc_rotl(uint32_t x, int n){ return (x << n) | (x >> (32 - n)); }
#define CC_QR(a,b,c,d) do { \
    a += b; d ^= a; d = cc_rotl(d, 16); \
    c += d; b ^= c; b = cc_rotl(b, 12); \
    a += b; d ^= a; d = cc_rotl(d, 8);  \
    c += d; b ^= c; b = cc_rotl(b, 7);  \
} while (0)

typedef struct {
    uint32_t st[16];
    uint32_t buf[16];
    int pos;
} cc20_t;

static void cc20_block(const uint32_t st[16], uint32_t out[16]) {
    uint32_t x0=st[0],x1=st[1],x2=st[2],x3=st[3],x4=st[4],x5=st[5],x6=st[6],x7=st[7];
    uint32_t x8=st[8],x9=st[9],x10=st[10],x11=st[11],x12=st[12],x13=st[13],x14=st[14],x15=st[15];
    for (int i = 0; i < 10; i++) {
        CC_QR(x0,x4,x8,x12);  CC_QR(x1,x5,x9,x13);  CC_QR(x2,x6,x10,x14); CC_QR(x3,x7,x11,x15);
        CC_QR(x0,x5,x10,x15); CC_QR(x1,x6,x11,x12); CC_QR(x2,x7,x8,x13);  CC_QR(x3,x4,x9,x14);
    }
    out[0]=x0+st[0]; out[1]=x1+st[1]; out[2]=x2+st[2]; out[3]=x3+st[3];
    out[4]=x4+st[4]; out[5]=x5+st[5]; out[6]=x6+st[6]; out[7]=x7+st[7];
    out[8]=x8+st[8]; out[9]=x9+st[9]; out[10]=x10+st[10]; out[11]=x11+st[11];
    out[12]=x12+st[12]; out[13]=x13+st[13]; out[14]=x14+st[14]; out[15]=x15+st[15];
}

static inline void cc20_kat_or_die(void) {
    uint32_t key[8];
    for (int i = 0; i < 8; i++)
        key[i] = (uint32_t)(4*i) | ((uint32_t)(4*i+1)<<8) | ((uint32_t)(4*i+2)<<16) | ((uint32_t)(4*i+3)<<24);
    uint32_t st[16] = {
        0x61707865u, 0x3320646eu, 0x79622d32u, 0x6b206574u,
        key[0], key[1], key[2], key[3], key[4], key[5], key[6], key[7],
        1u, 0x09000000u, 0x4a000000u, 0x00000000u
    };
    uint32_t out[16];
    cc20_block(st, out);
    /* RFC 8439 Sec 2.3.2: 10 f1 e7 e4 d1 3b 59 15 ... a2 50 3c 4e */
    if (out[0] != 0xe4e7f110u || out[1] != 0x15593bd1u || out[15] != 0x4e3c50a2u) {
        fprintf(stderr, "FATAL ChaCha20 RFC 8439 KAT mismatch: %08x %08x %08x\n", out[0], out[1], out[15]);
        exit(9);
    }
}

static void cc20_init_hex(cc20_t *c, const char *hex64, uint32_t panel, uint32_t s_hi, uint32_t s_lo) {
    c->st[0] = 0x61707865u; c->st[1] = 0x3320646eu; c->st[2] = 0x79622d32u; c->st[3] = 0x6b206574u;
    for (int i = 0; i < 8; i++) {
        uint32_t v = 0;
        for (int b = 0; b < 4; b++) {
            unsigned int byte = 0;
            if (sscanf(hex64 + 2 * (4 * i + b), "%02x", &byte) != 1) {
                fprintf(stderr, "FATAL bad seed hex\n"); exit(9);
            }
            v |= (uint32_t)byte << (8 * b);
        }
        c->st[4 + i] = v;
    }
    c->st[12] = 0u;
    c->st[13] = panel;
    c->st[14] = s_hi;
    c->st[15] = s_lo;
    c->pos = 16;
}

static inline uint32_t cc20_u32(cc20_t *c) {
    if (c->pos >= 16) {
        cc20_block(c->st, c->buf);
        c->st[12]++;
        c->pos = 0;
    }
    return c->buf[c->pos++];
}

static inline uint64_t cc20_u64(cc20_t *c) {
    uint64_t lo = cc20_u32(c);
    uint64_t hi = cc20_u32(c);
    return lo | (hi << 32);
}

#endif
```

### 11.6 Verbatim `xcheck_p1_cc20.c` (13,725 B, 226 lines, SHA-256 `2b89cd5c18afc803b1a1116952f214fa1a69180badf665b5b98eeea68a6ab177`)
```c
/* Independent ChaCha20-CTR cross-check of calib_r41_sf_p1_r7d.c
 * Strictly disjoint 96-bit ChaCha20 nonces (panel=2, tid, 0) keyed from OS entropy. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <string.h>
#include "chacha20_prng.h"

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t rr(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return rr(x,2)^rr(x,13)^rr(x,22);}
static inline uint32_t S1(uint32_t x){return rr(x,6)^rr(x,11)^rr(x,25);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static void step_bwd_s(uint32_t a1,uint32_t a0,uint32_t b0,uint32_t c0,
                       uint32_t e1,uint32_t e0,uint32_t f0,uint32_t g0,
                       uint32_t w,uint32_t k,uint32_t *d0,uint32_t *h0){
    uint32_t t1=a1-(S0(a0)+maj32(a0,b0,c0));
    *d0=e1-t1; *h0=t1-S1(e0)-ch32(e0,f0,g0)-k-w;
}
#define DW17_C 0x80000000u
#define DW16_C 0xeeffe000u
#define DW15_C 0x09fe0000u
#define DW13_C 0x20c810a2u
static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};
static const uint32_t F13_REPS[8] = {
    0x8f387c78u,0x8f3a7479u,0xcfb87e7cu,0xcfba767du,
    0x0f3a7870u,0x0f387071u,0x4fba7a74u,0x4fb87275u
};
typedef struct {
    uint32_t C15,C15p,T1_11,T1_11p,C14,C14p,K10,K10p,DC[4];
    uint32_t E14,E14p,E13,E13p,A12,A12p,A11,A11p,A10,A10p,A9,A9p;
    uint32_t T1_13,T1_13p,T1_12,T1_12p,C13_b,C13p_b;
    uint32_t CH14_0,CH14p_0,NE14,NE14p,NE13,NE13p,MJ10_0,MJ10_X,MJ10p_0,MJ10p_X;
    uint64_t n_w15, n_pass, n_eq14[4], n_lo7_a, n_lo7_b;
    uint64_t cur_eq, cur_lo7, cur_w15;
    double eq_sum, eq_sq, lo7_sum, lo7_sq, w15_sum, w15_sq;
    uint64_t max_eq, max_lo7;
} ctx_t;

static void check_eq14(ctx_t *p, uint32_t w15, uint32_t w14, uint32_t br) {
    p->n_eq14[br]++; p->cur_eq++;
    uint32_t d14 = DW14_4[br];
    uint32_t e12 = p->C15 - w15, e12p = p->C15p - (w15 + DW15_C);
    uint32_t e11 = p->C14 - ch32(p->E14,p->E13,e12) - w14;
    uint32_t e11p = p->C14p - ch32(p->E14p,p->E13p,e12p) - (w14 + d14);
    uint32_t c13 = p->C13_b - ch32(p->E13,e12,e11);
    uint32_t c13p = p->C13p_b - ch32(p->E13p,e12p,e11p);
    uint32_t a8 = e12 - p->T1_11, a8p = e12p - p->T1_11p;
    uint32_t t1_10 = p->A11 - (S0(p->A10) + maj32(p->A10,p->A9,a8));
    uint32_t t1_10p = p->A11p - (S0(p->A10p) + maj32(p->A10p,p->A9p,a8p));
    uint32_t a7 = e11 - t1_10, a7p = e11p - t1_10p;
    uint32_t t2_9 = S0(p->A9) + maj32(p->A9,a8,a7), t2_9p = S0(p->A9p) + maj32(p->A9p,a8p,a7p);
    uint32_t ka6 = p->A10 - t2_9, ka6p = p->A10p - t2_9p;
    uint32_t dC12_ref = (p->T1_12p - S1(e12p)) - (p->T1_12 - S1(e12)) - 0xffdfd000u;
    uint32_t dK8 = (S0(a8p) - p->A9p) - (S0(a8) - p->A9);
    uint32_t dck = dC12_ref + dK8;
    for (int c=0;c<8;c++) {
        uint32_t rep = F13_REPS[c];
        uint32_t e10=c13-rep, e10p=c13p-(rep+DW13_C), a6=e10-ka6, a6p=e10p-ka6p;
        if (((dck - (ch32(e12p,e11p,e10p)-ch32(e12,e11,e10)) + (maj32(a8p,a7p,a6p)-maj32(a8,a7,a6))) & 127u) == 0u) {
            if (c<4) p->n_lo7_a++; else p->n_lo7_b++;
            p->cur_lo7++;
        }
    }
}
static void dfs_lvl(ctx_t *p, int B, uint32_t w15, uint32_t w14,
                    uint32_t ce12, uint32_t cw15p, uint32_t ce12p, uint32_t ca8, uint32_t ca8p,
                    uint32_t be11, uint32_t cw14p, uint32_t be11p, uint32_t ca7, uint32_t ca7p, int ceq) {
    if (B == 32) {
        uint32_t b0 = ((w14>>24u)&1u)^1u, b1 = ((w14>>20u)&1u)^1u;
        check_eq14(p, w15, w14, (b0<<1u)|b1); return;
    }
    uint32_t b15_lo=0, b15_hi=1, b14_lo=0, b14_hi=1;
    uint32_t b1_br=(B>20)?(((w14>>20u)&1u)^1u):0u, b0_br=(B>24)?(((w14>>24u)&1u)^1u):0u;
    switch (B) {
        case 4:  b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 14: b15_lo=b15_hi=((w15>>10)&1)^1; break;
        case 16: b15_lo=b15_hi=((w15>>12)&1)^1; break;
        case 17: b15_lo=b15_hi=1; break;
        case 19: b15_lo=b15_hi=(w15>>10)&1; break;
        case 21: b15_lo=b15_hi=((w15>>0)&1)^1; break;
        case 23: b15_lo=b15_hi=((w15>>6)&1)^b1_br; break;
        case 25: b15_lo=b15_hi=0; break;
        case 26: b15_lo=b15_hi=((w15>>16)^(w15>>23)^(w15>>24))&1; break;
        case 27: b15_lo=b15_hi=0; break;
        case 28: b15_lo=b15_hi=((w15>>13)&1)^1; break;
        case 29: b15_lo=b15_hi=(w15>>8)&1; break;
        case 31: b15_lo=b15_hi=((w15>>10)&1)^b0_br; break;
    }
    switch (B) {
        case 4: case 5: case 8: case 11: case 14: case 26: b14_lo=b14_hi=0; break;
        case 7: case 9: case 15: case 18: case 19: case 22: case 30: b14_lo=b14_hi=1; break;
        case 23: b14_lo=b14_hi=((w14>>12)&1)^1; break;
        case 25: b14_lo=b14_hi=(w14>>10)&1; break;
        case 29: b14_lo=b14_hi=((w14>>10)&1)^1; break;
        case 31: b14_lo=b14_hi=((w14>>10)^(w14>>27)^1)&1; break;
    }
    uint32_t br_idx=(b0_br<<1u)|b1_br;
    uint32_t dcb=(p->DC[br_idx]>>B)&1u, dw14b=(DW14_4[br_idx]>>B)&1u, dw15b=(DW15_C>>B)&1u;
    uint32_t c15b=(p->C15>>B)&1,c15pb=(p->C15p>>B)&1,t11b=(p->T1_11>>B)&1,t11pb=(p->T1_11p>>B)&1;
    uint32_t c14b=(p->C14>>B)&1,c14pb=(p->C14p>>B)&1,k10b=(p->K10>>B)&1,k10pb=(p->K10p>>B)&1;
    uint32_t ch14_0=(p->CH14_0>>B)&1,ch14p0=(p->CH14p_0>>B)&1,ne14b=(p->NE14>>B)&1,ne14pb=(p->NE14p>>B)&1;
    uint32_t e13b=(p->E13>>B)&1,e13pb=(p->E13p>>B)&1,ne13b=(p->NE13>>B)&1,ne13pb=(p->NE13p>>B)&1;
    uint32_t mj10_0=(p->MJ10_0>>B)&1,mj10_x=(p->MJ10_X>>B)&1,mj10p0=(p->MJ10p_0>>B)&1,mj10px=(p->MJ10p_X>>B)&1;
    uint32_t a9b=(p->A9>>B)&1,a9pb=(p->A9p>>B)&1;
    for (uint32_t b15=b15_lo;b15<=b15_hi;b15++) {
        p->n_w15++; p->cur_w15++;
        uint32_t w15pb=(b15+dw15b+cw15p)&1, ncw15p=(b15+dw15b+cw15p)>>1;
        int e12v=(int)c15b-(int)b15-(int)ce12; uint32_t e12b=e12v&1, nce12=e12v<0;
        int e12pv=(int)c15pb-(int)w15pb-(int)ce12p; uint32_t e12pb=e12pv&1, nce12p=e12pv<0;
        int a8v=(int)e12b-(int)t11b-(int)ca8; uint32_t a8b=a8v&1, nca8=a8v<0;
        int a8pv=(int)e12pb-(int)t11pb-(int)ca8p; uint32_t a8pb=a8pv&1, nca8p=a8pv<0;
        uint32_t ch14=ch14_0^(ne14b&e12b), ch14p=ch14p0^(ne14pb&e12pb);
        uint32_t mj10=mj10_0^(mj10_x&a8b), mj10p=mj10p0^(mj10px&a8pb);
        for (uint32_t b14=b14_lo;b14<=b14_hi;b14++) {
            uint32_t w14pb=(b14+dw14b+cw14p)&1, ncw14p=(b14+dw14b+cw14p)>>1;
            int e11v=(int)c14b-(int)ch14-(int)b14-(int)be11; uint32_t e11b=e11v&1, nbe11=(uint32_t)((-e11v+1)>>1);
            int e11pv=(int)c14pb-(int)ch14p-(int)w14pb-(int)be11p; uint32_t e11pb=e11pv&1, nbe11p=(uint32_t)((-e11pv+1)>>1);
            int a7v=(int)e11b+(int)k10b+(int)mj10+(int)ca7; uint32_t a7b=a7v&1, nca7=a7v>>1;
            int a7pv=(int)e11pb+(int)k10pb+(int)mj10p+(int)ca7p; uint32_t a7pb=a7pv&1, nca7p=a7pv>>1;
            uint32_t ch13=(e13b&e12b)^(ne13b&e11b), ch13p=(e13pb&e12pb)^(ne13pb&e11pb);
            uint32_t mj9=(a9b&a8b)^((a9b^a8b)&a7b), mj9p=(a9pb&a8pb)^((a9pb^a8pb)&a7pb);
            int s=(int)dcb+(int)ch13-(int)ch13p+(int)mj9p-(int)mj9+ceq;
            if (s&1) continue;
            p->n_pass++;
            dfs_lvl(p,B+1,w15|(b15<<B),w14|(b14<<B),nce12,ncw15p,nce12p,nca8,nca8p,nbe11,ncw14p,nbe11p,nca7,nca7p,s>>1);
        }
    }
}
typedef struct { int tid, nout; const char *seed_hex; ctx_t acc; } job_t;
static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t RCA=0x0b4d133cu,RCE=0x8aa5001au,RW17=0x9f925b84u,RW16=0xfd0c39adu;
    const uint32_t CXA=0xa2140240u,MA19=0x22140240u,A1_19=0x02000040u,A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u,E1_20=0x00000200u,E2_20=0x00082000u,ME19=0x20040200u,DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u,C0V=0x50081084u,C2M=0x50a11494u,C2V=0x40001084u,C4V=0x40000200u;
    cc20_t rng; cc20_init_hex(&rng, j->seed_hex, 2u, (uint32_t)j->tid, 0u);
    ctx_t p; memset(&p, 0, sizeof(p));
    for (int i = 0; i < j->nout; i++) {
        uint32_t u[6]; for(int q=0;q<6;q++) u[q]=cc20_u32(&rng);
        uint32_t A16=(u[0]&~(CXA|C0M))|(CXA|C0V);
        uint32_t db=u[1]&~MA19, AL15=db|A1_19, AR15=db|A2_19;
        uint32_t gb=u[2]&~(ME20|C2M), EL16=gb|(E1_20|C2V), ER16=gb|(E2_20|C2V);
        uint32_t hb=u[3]&~ME19, EL15=hb|ME19, ER15=hb;
        uint32_t ER14=u[4]|C4V, EL14=ER14+DE18, AL14=u[5], AR14=AL14^DW17_C;
        uint32_t A18=RCA+RW17, E18=RCE+RW17;
        uint32_t d17,h17,d17p,h17p,d16,h16,d16p,h16p;
        step_bwd_s(A18,A16,AL15,AL14,E18,EL16,EL15,EL14,RW17,K[17],&d17,&h17);
        step_bwd_s(A18,A16,AR15,AR14,E18,ER16,ER15,ER14,RW17^DW17_C,K[17],&d17p,&h17p);
        step_bwd_s(A16,AL15,AL14,d17,EL16,EL15,EL14,h17,RW16,K[16],&d16,&h16);
        step_bwd_s(A16,AR15,AR14,d17p,ER16,ER15,ER14,h17p,RW16+DW16_C,K[16],&d16p,&h16p);
        uint32_t A16s=AL15,A15=AL14,A14=d17,A13=d16,E16s=EL15,E15=EL14,E14=h17,E13=h16;
        uint32_t A16p=AR15,A15p=AR14,A14p=d17p,A13p=d16p,E16p=ER15,E15p=ER14,E14p=h17p,E13p=h16p;
        p.E14=E14; p.E13=E13; p.E14p=E14p; p.E13p=E13p;
        uint32_t T1_15=A16s-(S0(A15)+maj32(A15,A14,A13)), T1_15p=A16p-(S0(A15p)+maj32(A15p,A14p,A13p));
        uint32_t A12=E16s-T1_15, A12p=E16p-T1_15p; p.A12=A12; p.A12p=A12p;
        p.C15=T1_15-S1(E15)-ch32(E15,E14,E13)-K[15]; p.C15p=T1_15p-S1(E15p)-ch32(E15p,E14p,E13p)-K[15];
        uint32_t T1_14=A15-(S0(A14)+maj32(A14,A13,A12)), T1_14p=A15p-(S0(A14p)+maj32(A14p,A13p,A12p));
        uint32_t A11=E15-T1_14, A11p=E15p-T1_14p; p.A11=A11; p.A11p=A11p;
        p.C14=T1_14-S1(E14)-K[14]; p.C14p=T1_14p-S1(E14p)-K[14];
        uint32_t T1_13=A14-(S0(A13)+maj32(A13,A12,A11)), T1_13p=A14p-(S0(A13p)+maj32(A13p,A12p,A11p));
        uint32_t A10=E14-T1_13, A10p=E14p-T1_13p; p.T1_13=T1_13; p.T1_13p=T1_13p;
        p.C13_b=T1_13-S1(E13)-K[13]; p.C13p_b=T1_13p-S1(E13p)-K[13];
        uint32_t dC13=(T1_13p-S1(E13p))-(T1_13-S1(E13))-DW13_C;
        uint32_t T1_12=A13-(S0(A12)+maj32(A12,A11,A10)), T1_12p=A13p-(S0(A12p)+maj32(A12p,A11p,A10p));
        uint32_t A9=E13-T1_12, A9p=E13p-T1_12p; p.T1_12=T1_12; p.T1_12p=T1_12p;
        p.T1_11=A12-(S0(A11)+maj32(A11,A10,A9)); p.T1_11p=A12p-(S0(A11p)+maj32(A11p,A10p,A9p));
        p.K10=S0(A10)-A11; p.K10p=S0(A10p)-A11p;
        uint32_t base_dc=dC13+((S0(A9p)-A10p)-(S0(A9)-A10));
        for (int br=0;br<4;br++) p.DC[br]=base_dc-DW5_4[br];
        p.A10=A10; p.A10p=A10p; p.A9=A9; p.A9p=A9p;
        p.CH14_0=E14&E13; p.CH14p_0=E14p&E13p;
        p.NE14=~E14; p.NE14p=~E14p; p.NE13=~E13; p.NE13p=~E13p;
        p.MJ10_0=A10&A9; p.MJ10_X=A10^A9; p.MJ10p_0=A10p&A9p; p.MJ10p_X=A10p^A9p;
        p.cur_eq=0; p.cur_lo7=0; p.cur_w15=0;
        dfs_lvl(&p,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
        p.eq_sum += (double)p.cur_eq; p.eq_sq += (double)p.cur_eq*(double)p.cur_eq;
        p.lo7_sum += (double)p.cur_lo7; p.lo7_sq += (double)p.cur_lo7*(double)p.cur_lo7;
        p.w15_sum += (double)p.cur_w15; p.w15_sq += (double)p.cur_w15*(double)p.cur_w15;
        if (p.cur_eq > p.max_eq) p.max_eq = p.cur_eq;
        if (p.cur_lo7 > p.max_lo7) p.max_lo7 = p.cur_lo7;
    }
    j->acc = p; return NULL;
}
#define NT 64
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed> [NOUT]\n", argv[0]); return 2; }
    cc20_kat_or_die();
    const int NOUT = (argc > 2) ? atoi(argv[2]) : (1 << 23);
    pthread_t th[NT]; job_t jb[NT];
    for (int t=0;t<NT;t++){jb[t].tid=t; jb[t].nout=NOUT/NT; jb[t].seed_hex=argv[1]; pthread_create(&th[t],NULL,wrk,&jb[t]);}
    ctx_t s; memset(&s,0,sizeof(s));
    for (int t=0;t<NT;t++){
        pthread_join(th[t],NULL);
        s.n_w15+=jb[t].acc.n_w15; s.n_pass+=jb[t].acc.n_pass;
        s.n_lo7_a+=jb[t].acc.n_lo7_a; s.n_lo7_b+=jb[t].acc.n_lo7_b;
        s.eq_sum+=jb[t].acc.eq_sum; s.eq_sq+=jb[t].acc.eq_sq;
        s.lo7_sum+=jb[t].acc.lo7_sum; s.lo7_sq+=jb[t].acc.lo7_sq;
        s.w15_sum+=jb[t].acc.w15_sum; s.w15_sq+=jb[t].acc.w15_sq;
        if (jb[t].acc.max_eq>s.max_eq) s.max_eq=jb[t].acc.max_eq;
        if (jb[t].acc.max_lo7>s.max_lo7) s.max_lo7=jb[t].acc.max_lo7;
        for(int k=0;k<4;k++) s.n_eq14[k]+=jb[t].acc.n_eq14[k];
    }
    double N=(double)NOUT;
    double eq_m=s.eq_sum/N, eq_v=(s.eq_sq/N-eq_m*eq_m), eq_se=sqrt(eq_v/N);
    double l7_m=s.lo7_sum/N, l7_v=(s.lo7_sq/N-l7_m*l7_m), l7_se=sqrt(l7_v/N);
    double w_m=s.w15_sum/N, w_v=(s.w15_sq/N-w_m*w_m), w_se=sqrt(w_v/N);
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=2 N=%d\n", argv[1], NOUT);
    printf("  w15/out  = %.4f  sd=%.2f  se=%.4f  99%%CI=[%.4f, %.4f]\n", w_m, sqrt(w_v), w_se, w_m-2.5758*w_se, w_m+2.5758*w_se);
    printf("  pass/out = %.4f\n", s.n_pass/N);
    printf("  eq14/out = %.6f  sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", eq_m, sqrt(eq_v), eq_se, eq_m-2.5758*eq_se, eq_m+2.5758*eq_se, (unsigned long long)s.max_eq);
    printf("  eq14 br  = [%.4f, %.4f, %.4f, %.4f]\n", s.n_eq14[0]/N, s.n_eq14[1]/N, s.n_eq14[2]/N, s.n_eq14[3]/N);
    printf("  lo7/out  = %.6f  (A=%.6f B=%.6f) sd=%.4f  se=%.6f  99%%CI=[%.6f, %.6f]  max=%llu\n", l7_m, s.n_lo7_a/N, s.n_lo7_b/N, sqrt(l7_v), l7_se, l7_m-2.5758*l7_se, l7_m+2.5758*l7_se, (unsigned long long)s.max_lo7);
    return 0;
}
```

### 11.7 Verbatim `xcheck_h5_cc20.c` (6,162 B, 136 lines, SHA-256 `4a541db4cea0ba317ade9c287639c9b8f063b6d13f3fecfcd5083d8c1c7c139d`)
```c
/* Independent ChaCha20-CTR cross-check of calib_h5_large.c (full-2^32 W9/W8/W7)
 * Strictly disjoint 96-bit ChaCha20 nonces (panel=3, tid, 0) keyed from OS entropy.
 * Runs 128 W9, 128 W8, 64 W7 full-2^32 size-biased sweeps across 64 threads. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include "chacha20_prng.h"

static inline uint32_t ror32(uint32_t x, int n){ return (x>>n)|(x<<(32-n)); }
static inline uint32_t s0(uint32_t x){ return ror32(x,7)^ror32(x,18)^(x>>3); }
static inline uint32_t s1(uint32_t x){ return ror32(x,17)^ror32(x,19)^(x>>10); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g){ return g^(e&(f^g)); }

static uint32_t s0_inv_tab[32];
static void init_s0_inv(void){
    uint32_t A[32], B[32];
    for (int i = 0; i < 32; i++) { A[i] = s0(1u << i); B[i] = 1u << i; }
    for (int col = 0; col < 32; col++) {
        int piv = -1;
        for (int r = col; r < 32; r++) if ((A[r] >> col) & 1u) { piv = r; break; }
        uint32_t t = A[col]; A[col] = A[piv]; A[piv] = t;
        t = B[col]; B[col] = B[piv]; B[piv] = t;
        for (int r = 0; r < 32; r++) if (r != col && ((A[r] >> col) & 1u)) { A[r] ^= A[col]; B[r] ^= B[col]; }
    }
    for (int col = 0; col < 32; col++) s0_inv_tab[col] = B[col];
}
static inline uint32_t s0_inv(uint32_t y){
    uint32_t x = 0;
    while (y) { int b = __builtin_ctz(y); x ^= s0_inv_tab[b]; y &= y - 1u; }
    return x;
}

static const uint32_t DW14_4[4] = {0x7eabbe80u, 0x7ecbbe80u, 0x80abbe80u, 0x80cbbe80u};
static const uint32_t DW5_4[4]  = {0x81544180u, 0x81344180u, 0x7f544180u, 0x7f344180u};

#define NT 64
#define NW9 2  /* 128 W9, 128 W8 */
#define NW7 1  /* 64 W7 */
static const char *g_seed_hex;

typedef struct { int tid; uint32_t w9_m[NW9], w8_m[NW9], w7_m[NW7]; } job_t;

static void *wrk(void *arg){
    job_t *j = (job_t*)arg;
    cc20_t rng; cc20_init_hex(&rng, g_seed_hex, 3u, (uint32_t)j->tid, 0u);
    const uint32_t DW16 = 0xeeffe000u, NEG_DW15 = 0xf6020000u;
    for (int t = 0; t < NW9; t++) {
        int br = (j->tid * NW9 + t) & 3;
        uint32_t dw14 = DW14_4[br], d5 = DW5_4[br];
        uint32_t w14 = cc20_u32(&rng);
        uint32_t d9 = DW16 - (s1(w14 + dw14) - s1(w14));
        uint32_t e8 = cc20_u32(&rng), e8p = cc20_u32(&rng), e7 = cc20_u32(&rng), e7p = cc20_u32(&rng);
        uint32_t c9 = cc20_u32(&rng), w9_0 = cc20_u32(&rng);
        uint32_t e6_0 = c9 - w9_0, e6p_0 = e6_0 + d5;
        uint32_t dw8_0 = 0x80000000u - (s0(w9_0 + d9) - s0(w9_0));
        uint32_t dC8_b = (ch32(e8p, e7p, e6p_0) - ch32(e8, e7, e6_0)) + dw8_0;
        uint32_t m9 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w9 = (uint32_t)w;
            uint32_t e6 = c9 - w9, e6p = e6 + d5;
            uint32_t dw8 = 0x80000000u - (s0(w9 + d9) - s0(w9));
            if ((uint32_t)(dC8_b - (ch32(e8p, e7p, e6p) - ch32(e8, e7, e6)) - dw8) == 0u) m9++;
        }
        j->w9_m[t] = m9;
        uint32_t c8 = cc20_u32(&rng), w8_0 = cc20_u32(&rng);
        uint32_t e5_0 = c8 - w8_0;
        uint32_t dw7_0 = (0u - DW16) - (s0(w8_0 + dw8_0) - s0(w8_0));
        uint32_t dC7_b = (ch32(e7p, e6p_0, e5_0) - ch32(e7, e6_0, e5_0)) + dw7_0;
        uint32_t m8 = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w8 = (uint32_t)w;
            uint32_t e5 = c8 - w8;
            uint32_t dw7 = (0u - DW16) - (s0(w8 + dw8_0) - s0(w8));
            if ((uint32_t)(dC7_b - (ch32(e7p, e6p_0, e5) - ch32(e7, e6_0, e5)) - dw7) == 0u) m8++;
        }
        j->w8_m[t] = m8;
    }
    for (int t = 0; t < NW7; t++) {
        int br = (j->tid * NW7 + t) & 3;
        uint32_t d5 = DW5_4[br];
        uint32_t w7_0 = cc20_u32(&rng);
        uint32_t w7p_0 = s0_inv(s0(w7_0) + NEG_DW15);
        uint32_t dw7 = w7p_0 - w7_0;
        uint32_t e6 = cc20_u32(&rng), e6p = e6 + d5, e5 = cc20_u32(&rng), c7 = cc20_u32(&rng);
        uint32_t e4_0 = c7 - w7_0;
        uint32_t tgt = ch32(e6p, e5, e4_0) - ch32(e6, e5, e4_0);
        uint32_t both_n = 0;
        for (uint64_t w = 0; w < (1ULL << 32); w++) {
            uint32_t w7 = (uint32_t)w;
            if ((uint32_t)(s0(w7 + dw7) - s0(w7)) == NEG_DW15) {
                uint32_t e4 = c7 - w7;
                if ((uint32_t)(ch32(e6p, e5, e4) - ch32(e6, e5, e4)) == tgt) both_n++;
            }
        }
        j->w7_m[t] = both_n;
    }
    return NULL;
}

static void summarize(const char *name, const uint32_t *a, int n, uint32_t cap_old, uint32_t cap_new) {
    double sum = 0.0, s_inv = 0.0, s_old = 0.0, s_new = 0.0; uint32_t mx = 0;
    for (int i = 0; i < n; i++) {
        double m = (double)a[i];
        sum += m; s_inv += 1.0 / m;
        s_old += (m < cap_old ? m : cap_old) / m;
        s_new += (m < cap_new ? m : cap_new) / m;
        if (a[i] > mx) mx = a[i];
    }
    printf("  %s (n=%d): E_SB[M]=%.3f max=%u E[1/M]=%.5f kept(%u)=%.5f kept(%u)=%.5f\n",
           name, n, sum/n, mx, s_inv/n, cap_old, s_old/n, cap_new, s_new/n);
}

int main(int argc, char **argv){
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed>\n", argv[0]); return 2; }
    cc20_kat_or_die();
    g_seed_hex = argv[1];
    init_s0_inv();
    pthread_t th[NT]; job_t jb[NT] = {0};
    for (int i=0;i<NT;i++) { jb[i].tid=i; pthread_create(&th[i], NULL, wrk, &jb[i]); }
    for (int i=0;i<NT;i++) pthread_join(th[i], NULL);
    uint32_t w9[NT*NW9], w8[NT*NW9], w7[NT*NW7];
    for (int i=0;i<NT;i++) for (int t=0;t<NW9;t++) { w9[i*NW9+t]=jb[i].w9_m[t]; w8[i*NW9+t]=jb[i].w8_m[t]; }
    for (int i=0;i<NT;i++) for (int t=0;t<NW7;t++) { w7[i*NW7+t]=jb[i].w7_m[t]; }
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=3\n", g_seed_hex);
    summarize("W9", w9, NT*NW9, 8, 64);
    summarize("W8", w8, NT*NW9, 8, 64);
    summarize("W7", w7, NT*NW7, 4, 128);
    double k9=0, k8=0, k7=0;
    for (int i=0;i<NT*NW9;i++) { k9 += (w9[i]<64?w9[i]:64)/(double)w9[i]; k8 += (w8[i]<64?w8[i]:64)/(double)w8[i]; }
    for (int i=0;i<NT*NW7;i++) { k7 += (w7[i]<128?w7[i]:128)/(double)w7[i]; }
    k9 /= (NT*NW9); k8 /= (NT*NW9); k7 /= (NT*NW7);
    printf("  combined pt(64,64,128) = %.5f\n", k9*k8*k7);
    return 0;
}
```

### 11.8 Verbatim `xcheck_holdout8192_cc20.c` (12,829 B, 224 lines, SHA-256 `2ebbbe67807915589e664817304bb771b75943d7d5c9df8adf5f9eef97c11f6b`)
```c
/* Independent ChaCha20-CTR cross-check of calib_r41_sf_holdout8192_r7b.c
 * Same 8,192 cores (2,048/DW12), same N17/N18_21/N21_26, same C_CLIP=2^-122,
 * strictly disjoint 96-bit ChaCha20 nonces (panel=1, di, ci) keyed from OS entropy. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include "chacha20_prng.h"

static const uint32_t K[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};
static inline uint32_t ror32(uint32_t x, int n){return (x>>n)|(x<<(32-n));}
static inline uint32_t S0(uint32_t x){return ror32(x,2)^ror32(x,13)^ror32(x,22);}
static inline uint32_t S1(uint32_t x){return ror32(x,6)^ror32(x,11)^ror32(x,25);}
static inline uint32_t s0(uint32_t x){return ror32(x,7)^ror32(x,18)^(x>>3);}
static inline uint32_t s1(uint32_t x){return ror32(x,17)^ror32(x,19)^(x>>10);}
static inline uint32_t ch32(uint32_t e,uint32_t f,uint32_t g){return g^(e&(f^g));}
static inline uint32_t maj32(uint32_t a,uint32_t b,uint32_t c){return b^((a^b)&(c^b));}
static void step_bwd(const uint32_t s1_in[8], uint32_t w, uint32_t k, uint32_t out[8]) {
    uint32_t t2=S0(s1_in[1])+maj32(s1_in[1],s1_in[2],s1_in[3]), t1=s1_in[0]-t2;
    out[0]=s1_in[1];out[1]=s1_in[2];out[2]=s1_in[3];out[3]=s1_in[4]-t1;
    out[4]=s1_in[5];out[5]=s1_in[6];out[6]=s1_in[7];out[7]=t1-S1(s1_in[5])-ch32(s1_in[5],s1_in[6],s1_in[7])-k-w;
}
static void step_fwd(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1=s[7]+S1(s[4])+ch32(s[4],s[5],s[6])+k+w, t2=S0(s[0])+maj32(s[0],s[1],s[2]);
    s[7]=s[6];s[6]=s[5];s[5]=s[4];s[4]=s[3]+t1;s[3]=s[2];s[2]=s[1];s[1]=s[0];s[0]=t1+t2;
}
static const uint32_t DW12_4[4] = {0xffdfd000u, 0xffe05000u, 0xffe03000u, 0xffdfb000u};
static const uint32_t IMG_PAIR[4][2] = {
    {0xffdfd000u, 0xffe05000u},{0xffdfd000u, 0xffe05000u},
    {0xffdfb000u, 0xffe03000u},{0xffdfb000u, 0xffe03000u},
};
static uint32_t g_w64[64];
static const char *g_seed_hex;

typedef struct {
    int dw12_i, ci;
    uint64_t h18, h20, h21, nB, h26, hf26_0, hf26_1;
    double p18, p21, p26, q;
} res_t;
typedef struct { int tid, di, s_idx, e_idx; res_t *res; } job_t;

static void *wrk(void *arg) {
    job_t *j = (job_t*)arg;
    const uint32_t DW16=0xeeffe000u, CXA=0xa2140240u, CME=0x201c2000u, CVE=0x20140000u;
    const uint32_t MA19=0x22140240u, A1_19=0x02000040u, A2_19=0x20140200u;
    const uint32_t ME20=0x00082200u, E1_20=0x00000200u, E2_20=0x00082000u, ME19=0x20040200u, DE18=0x7ffffe00u;
    const uint32_t C0M=0x58a91495u, C0V=0x50081084u, C2M=0x50a11494u, C2V=0x40001084u, C4V=0x40000200u;
    const uint32_t RCA=0x0b4d133cu, RCE=0x8aa5001au, RW17=0x9f925b84u, RW16=0xfd0c39adu;
    uint32_t dw12 = DW12_4[j->di], neg_dw12 = 0u - dw12;
    uint32_t im0 = IMG_PAIR[j->di][0], im1 = IMG_PAIR[j->di][1];
    const uint64_t N17 = 1ULL << 18;
    const uint64_t N18_21 = 1ULL << 21;
    const uint64_t N21_26 = 1ULL << 16;
    for (int idx = j->s_idx; idx < j->e_idx; idx++) {
        int ci = 100000 + 4096 * j->di + idx;
        cc20_t rng;
        cc20_init_hex(&rng, g_seed_hex, 1u, (uint32_t)j->di, (uint32_t)ci);
        uint32_t u[6]; for (int i = 0; i < 6; i++) u[i] = cc20_u32(&rng);
        uint32_t A16 = (u[0] & ~(CXA | C0M)) | (CXA | C0V);
        uint32_t db = u[1] & ~MA19, AL15 = db | A1_19, AR15 = db | A2_19;
        uint32_t gb = u[2] & ~(ME20 | C2M), EL16 = gb | (E1_20 | C2V), ER16 = gb | (E2_20 | C2V);
        uint32_t hb = u[3] & ~ME19, EL15 = hb | ME19, ER15 = hb;
        uint32_t ER14 = u[4] | C4V, EL14 = ER14 + DE18, AL14 = u[5], AR14 = AL14 ^ 0x80000000u;
        uint32_t A18 = RCA + RW17, E18 = RCE + RW17;
        uint32_t L18[8] = {A18, A16, AL15, AL14, E18, EL16, EL15, EL14};
        uint32_t R18[8] = {A18, A16, AR15, AR14, E18, ER16, ER15, ER14};
        uint32_t L17[8], R17[8], L16[8], R16[8];
        step_bwd(L18, RW17, K[17], L17); step_bwd(R18, RW17 ^ 0x80000000u, K[17], R17);
        step_bwd(L17, RW16, K[16], L16); step_bwd(R17, RW16 + DW16, K[16], R16);

        uint64_t h18 = 0;
        uint32_t svL[8], svR[8]; int have_sv = 0;
        for (uint64_t k = 0; k < N17; k++) {
            uint32_t w16 = g_w64[cc20_u32(&rng) & 63u];
            uint32_t s[8], sp[8]; for (int q = 0; q < 8; q++) { s[q] = L16[q]; sp[q] = R16[q]; }
            step_fwd(s, w16, K[16]); step_fwd(sp, w16 + DW16, K[16]);
            if (s[0] != sp[0] || (s[4] & ME20) != E1_20 || (sp[4] & ME20) != E2_20 || (s[4] ^ sp[4]) != ME20) continue;
            uint32_t w17;
            for (;;) {
                w17 = cc20_u32(&rng);
                if ((uint32_t)(s0(w17 ^ 0x80000000u) - s0(w17)) == (uint32_t)(-DW16) &&
                    (uint32_t)(s1(w17 ^ 0x80000000u) - s1(w17)) == neg_dw12) break;
            }
            step_fwd(s, w17, K[17]); step_fwd(sp, w17 ^ 0x80000000u, K[17]);
            if (s[0] != sp[0] || s[4] != sp[4]) continue;
            if ((s[0] & CXA) != CXA || (s[4] & CME) != CVE) continue;
            h18++;
            if (!have_sv || (cc20_u64(&rng) % h18) == 0ULL) {
                for (int q = 0; q < 8; q++) { svL[q] = s[q]; svR[q] = sp[q]; }
                have_sv = 1;
            }
        }
        uint64_t h20 = 0, h21 = 0, nB = 0, h26 = 0, hf26_0 = 0, hf26_1 = 0;
        if (have_sv) {
            for (uint64_t m = 0; m < N18_21; m++) {
                uint32_t W[3] = {cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng)};
                uint32_t ts[8], tsp[8]; for (int q = 0; q < 8; q++) { ts[q] = svL[q]; tsp[q] = svR[q]; }
                step_fwd(ts, W[0], K[18]); step_fwd(tsp, W[0], K[18]);
                if ((uint32_t)(ts[0] - tsp[0]) != 0x80000000u || ts[4] != tsp[4]) continue;
                step_fwd(ts, W[1], K[19]); step_fwd(tsp, W[1], K[19]);
                if (ts[0] != tsp[0]) continue;
                h20++;
                step_fwd(ts, W[2], K[20]); step_fwd(tsp, W[2], K[20]);
                if (ts[0] != tsp[0]) continue;
                h21++;
                for (uint64_t q = 0; q < N21_26; q++) {
                    uint32_t Wb[6] = {cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng), cc20_u32(&rng)};
                    uint32_t bs[8], bsp[8]; for (int u = 0; u < 8; u++) { bs[u] = ts[u]; bsp[u] = tsp[u]; }
                    int ok = 1;
                    for (int r = 3; r < 8; r++) {
                        step_fwd(bs, Wb[r - 3], K[18 + r]); step_fwd(bsp, Wb[r - 3], K[18 + r]);
                        if (r == 3 && bs[0] != bsp[0]) { ok = 0; break; }
                        if (r == 4 && (bs[0] != bsp[0] || (bs[4] ^ bsp[4]) != 0x80000000u)) { ok = 0; break; }
                        if (r == 5 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 6 && (bs[0] != bsp[0] || bs[4] != bsp[4])) { ok = 0; break; }
                        if (r == 7 && !(bs[0]==bsp[0]&&bs[1]==bsp[1]&&bs[2]==bsp[2]&&bs[3]==bsp[3]&&bs[4]==bsp[4]&&bs[5]==bsp[5]&&bs[6]==bsp[6]&&(bs[7]^bsp[7])==0x80000000u)) { ok = 0; break; }
                    }
                    if (ok) {
                        h26++;
                        uint32_t dimg = s1(Wb[5] ^ 0x80000000u) - s1(Wb[5]);
                        if (dimg == im0) hf26_0++;
                        else if (dimg == im1) hf26_1++;
                    }
                }
                nB += N21_26;
            }
        }
        double p18 = (double)h18 / (double)N17;
        double p21 = have_sv ? (double)h21 / (double)N18_21 : 0.0;
        double p26 = nB ? (double)h26 / (double)nB : 0.0;
        double q = (1.0 / 4294967296.0) * (18112.0 / 4294967296.0) * (1.0 / 4294967296.0) * p18 * p21 * p26 * 0.125;
        j->res[idx] = (res_t){j->di, ci, h18, h20, h21, nB, h26, hf26_0, hf26_1, p18, p21, p26, q};
    }
    return NULL;
}

static double clipped_mp_lcb(const double *y, int n, double c_cap, double delta) {
    double sum = 0.0; for (int i = 0; i < n; i++) sum += y[i];
    double mean = sum / (double)n, ss = 0.0;
    for (int i = 0; i < n; i++) { double d = y[i] - mean; ss += d * d; }
    double var = ss / (double)(n - 1), lnd = log(2.0 / delta);
    return mean - sqrt(2.0 * var * lnd / (double)n) - (7.0 * c_cap * lnd) / (3.0 * (double)(n - 1));
}

#define NT 64
int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "Usage: %s <64-hex-seed> [csv]\n", argv[0]); return 2; }
    cc20_kat_or_die();
    g_seed_hex = argv[1];
    FILE *fp = (argc > 2) ? fopen(argv[2], "w") : NULL;
    if (fp) fprintf(fp, "dw12_i,dw12_hex,ci,h18,h20,h21,nB,h26,hf26_0,hf26_1,q\n");
    const uint32_t B6[6] = {0x80u, 0x400u, 0x1000u, 0x10000u, 0x800010u, 0x40200004u};
    for (int m = 0; m < 64; m++) {
        uint32_t w = 0xfd0c39adu;
        for (int k = 0; k < 6; k++) if ((m >> k) & 1) w ^= B6[k];
        g_w64[m] = w;
    }
    const double C_CLIP = ldexp(1.0, -122);
    const int NC = 2048;
    double *y_all = (double*)calloc((size_t)(4 * NC), sizeof(double));
    double min_ceb99 = 1.0, min_cbonf99 = 1.0, min_t99 = 1.0, min_pt = 1.0;
    double wts[4] = {79538176.0/235884544.0, 38404096.0/235884544.0, 79538176.0/235884544.0, 38404096.0/235884544.0};
    double wmean = 0.0; int tot_clip = 0;
    printf("PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=%s panel=1\n", g_seed_hex);
    for (int di = 0; di < 4; di++) {
        res_t *res = (res_t*)calloc((size_t)NC, sizeof(res_t));
        double *y = y_all + di * NC;
        pthread_t th[NT]; job_t jb[NT];
        for (int t = 0; t < NT; t++) {
            jb[t] = (job_t){t, di, t * NC / NT, (t + 1) * NC / NT, res};
            pthread_create(&th[t], NULL, wrk, &jb[t]);
        }
        for (int t = 0; t < NT; t++) pthread_join(th[t], NULL);
        uint64_t th18=0, th20=0, th21=0, tnB=0, th26=0, tf0=0, tf1=0;
        int nz = 0, nclip = 0;
        double sall = 0.0, sy = 0.0, sp18 = 0.0, sp21 = 0.0, sp26 = 0.0;
        for (int i = 0; i < NC; i++) {
            th18+=res[i].h18; th20+=res[i].h20; th21+=res[i].h21; tnB+=res[i].nB; th26+=res[i].h26;
            tf0+=res[i].hf26_0; tf1+=res[i].hf26_1;
            sall+=res[i].q; sp18+=res[i].p18; sp21+=res[i].p21; sp26+=res[i].p26;
            double yi = res[i].q < C_CLIP ? res[i].q : C_CLIP;
            if (res[i].q > C_CLIP) nclip++;
            y[i] = yi; sy += yi;
            if (res[i].h26 == 0) nz++;
            if (fp) fprintf(fp, "%d,%08x,%d,%llu,%llu,%llu,%llu,%llu,%llu,%llu,%.12e\n",
                            di, DW12_4[di], res[i].ci,
                            (unsigned long long)res[i].h18,(unsigned long long)res[i].h20,(unsigned long long)res[i].h21,
                            (unsigned long long)res[i].nB,(unsigned long long)res[i].h26,
                            (unsigned long long)res[i].hf26_0,(unsigned long long)res[i].hf26_1,res[i].q);
        }
        tot_clip += nclip;
        double mall = sall / NC, my = sy / NC, s2 = 0.0, s2y = 0.0;
        for (int i = 0; i < NC; i++) { s2 += (res[i].q - mall)*(res[i].q - mall); s2y += (y[i] - my)*(y[i] - my); }
        double var = s2 / (NC - 1.0), vary = s2y / (NC - 1.0), se = sqrt(var / NC);
        double t99 = mall - 2.328 * se;
        double ceb99 = clipped_mp_lcb(y, NC, C_CLIP, 0.01);
        double cbonf99 = clipped_mp_lcb(y, NC, C_CLIP, 0.0025);
        printf("DW12=0x%08x (NC=%d, nz=%d, clip=%d): h18=%.2f h20=%.2f h21=%.2f h26=%.2f f26_0=%.4f f26_1=%.4f\n",
               DW12_4[di], NC, nz, nclip, (double)th18/NC, (double)th20/NC, (double)th21/NC, (double)th26/NC,
               (double)tf0/(double)th26, (double)tf1/(double)th26);
        printf("  q_pt=2^%.5f Y_mean=2^%.5f t99=2^%.5f cEB99=2^%.5f cBonf99=2^%.5f sd/m=%.4f sdY/mY=%.4f\n",
               log2(mall), log2(my), log2(t99), log2(ceb99), log2(cbonf99), sqrt(var)/mall, sqrt(vary)/my);
        if (ceb99 < min_ceb99) min_ceb99 = ceb99;
        if (cbonf99 < min_cbonf99) min_cbonf99 = cbonf99;
        if (t99 < min_t99) min_t99 = t99;
        if (mall < min_pt) min_pt = mall;
        wmean += wts[di] * mall;
        free(res);
    }
    double pool_ceb99 = clipped_mp_lcb(y_all, 4 * NC, C_CLIP, 0.01);
    free(y_all); if (fp) fclose(fp);
    printf("SUMMARY_CC20 (8,192 cores, C=2^-122, clipped=%d/8192):\n", tot_clip);
    printf("  wmean=2^%.5f min_pt=2^%.5f min_t99=2^%.5f min_cEB99=2^%.5f min_cBonf99=2^%.5f pool_cEB99=2^%.5f\n",
           log2(wmean), log2(min_pt), log2(min_t99), log2(min_ceb99), log2(min_cbonf99), log2(pool_ceb99));
    return 0;
}
```

### 11.9 Exact Reproduction Recipe & Verbatim Raw Run Logs (`os_seed.hex`, `p1_cc20.log`, `h5_cc20.log`, `ho_cc20.log`)
```bash
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_p1_cc20.c -lm -o xcheck_p1_cc20
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_h5_cc20.c -lm -o xcheck_h5_cc20
gcc -O3 -std=c99 -Wall -Wextra -pthread xcheck_holdout8192_cc20.c -lm -o xcheck_holdout8192_cc20
SEED=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc
./xcheck_p1_cc20 $SEED 8388608 > p1_cc20.log
./xcheck_h5_cc20 $SEED > h5_cc20.log
./xcheck_holdout8192_cc20 $SEED holdout8192_cc20.csv > ho_cc20.log
```
```text
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=2 N=8388608
  w15/out  = 1590.0709  sd=3137.06  se=1.0831  99%CI=[1587.2810, 1592.8608]
  pass/out = 1106.1140
  eq14/out = 3.999917  sd=25.8476  se=0.008924  99%CI=[3.976930, 4.022904]  max=7738
  eq14 br  = [1.0057, 0.9949, 0.9998, 0.9995]
  lo7/out  = 0.250006  (A=0.125152 B=0.124854) sd=2.3551  se=0.000813  99%CI=[0.247912, 0.252101]  max=512
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=3
  W9 (n=128): E_SB[M]=8.266 max=108 E[1/M]=0.31692 kept(8)=0.89338 kept(64)=0.99427
  W8 (n=128): E_SB[M]=10.328 max=122 E[1/M]=0.30296 kept(8)=0.84626 kept(64)=0.99328
  W7 (n=64): E_SB[M]=7126.141 max=131456 E[1/M]=0.04689 kept(4)=0.18237 kept(128)=0.82348
  combined pt(64,64,128) = 0.81325
PRNG=ChaCha20-RFC8439-CTR (KAT OK) seed=57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc panel=1
DW12=0xffdfd000 (NC=2048, nz=33, clip=4): h18=162.99 h20=65532.07 h21=63.83 h26=521.65 f26_0=0.1251 f26_1=0.1250
  q_pt=2^-123.47991 Y_mean=2^-123.48058 t99=2^-123.51723 cEB99=2^-123.55828 cBonf99=2^-123.57174 sd/m=0.4963 sdY/mY=0.4947
DW12=0xffe05000 (NC=2048, nz=36, clip=2): h18=161.95 h20=65538.39 h21=63.97 h26=516.70 f26_0=0.1250 f26_1=0.1253
  q_pt=2^-123.50583 Y_mean=2^-123.50631 t99=2^-123.54408 cEB99=2^-123.58588 cBonf99=2^-123.59965 sd/m=0.5087 sdY/mY=0.5075
DW12=0xffe03000 (NC=2048, nz=38, clip=2): h18=164.69 h20=65545.02 h21=64.24 h26=506.14 f26_0=0.1252 f26_1=0.1249
  q_pt=2^-123.51024 Y_mean=2^-123.51086 t99=2^-123.54815 cEB99=2^-123.58996 cBonf99=2^-123.60367 sd/m=0.5041 sdY/mY=0.5024
DW12=0xffdfb000 (NC=2048, nz=38, clip=5): h18=164.44 h20=65547.96 h21=63.76 h26=506.62 f26_0=0.1249 f26_1=0.1251
  q_pt=2^-123.51122 Y_mean=2^-123.51240 t99=2^-123.55072 cEB99=2^-123.59370 cBonf99=2^-123.60772 sd/m=0.5250 sdY/mY=0.5222
SUMMARY_CC20 (8,192 cores, C=2^-122, clipped=13/8192):
  wmean=2^-123.49939 min_pt=2^-123.51122 min_t99=2^-123.55072 min_cEB99=2^-123.59370 min_cBonf99=2^-123.60772 pool_cEB99=2^-123.53531
```

## 12. R7g Real `W[7]`-Burst Bloom Audit (`H7`, `H12`), `H-EXP-SELECTION` & `MINOR-A` Clarification

### 12.1 Real `insert_core_r41` `W[7]`-Burst Bloom Occupancy & HT Probe-32 Audit (`H7`, `H12`, `F-CRYPTO-1`)
- **Exact `a0` mechanism (`r41_4br_sf_m704.c`, `proof.md:819-825`):** `g_c_a0[ci]` is NOT a forward `r=7..40` output; `insert_core_r41` back-solves `S7 -> a0` via `a0 = (S0(a3) + maj32(a3,a2,a1) - a4 + c7 - w7) mod 2^32` with `e4 = c7 - w7`. Within one `W[7]` burst, `(a7..a4, e7..e5, a3..a1, c7)` are constant and siblings vary solely through `-w7` over free bits preserving `(s0(w7+dw7)-s0(w7)) = -DW15 = 0xf6020000` and `ch(e6p,e5,e4)-ch(e6,e5,e4) = tgt_dch6`. Across `1,024` real 128-sibling bursts, mean pairwise `a0` Hamming distance is `5.503` bits (live `ns=64` mean `5.0779`), and within-burst pairwise slice collision rates are `10.8x..759.5x` uniform `1/2048` across all 14 disjoint slices (tightly collapsing `s=0,1,8,10`, reducing occupancy rather than inflating it; literal `w7=0..` C scans on 4 full-`2^32` instances confirm the identical profile: `s=1,8,10` distinct `1..32/128`, `s=2,6,11..13` up to `128/128`).
- **Distinct-within-burst analytical worst case (hypergeometric DP):** By concavity of `log(1 - b/2048)`, among partitions of `704` cores into independent distinct-slot bursts of size `b_k <= 128`, `5x128 + 64` strictly maximizes expected occupancy (`mean = 611.1943` vs `595.87` for `704` independent cores), yielding exact DP `P(pop > 661) = 1.800e-12` (`14 * P <= 2.520e-11 << 7.031e-5`). By contrast, hypothetical contiguous circular arcs of length `128` would give `P(>661) = 0.2655`, which real `W[7]` bursts do not produce.
- **Offline C audits on real `insert_core_r41` `W[7]`-burst banks (not organizer-executed):**
  - *Size-exact `H5` `F_NZ` Compound-Poisson (`lam = 535.0`, `cap = 704`, `1,000,000` banks, `122,342` reaching `704`):* `max_bl_pop = 635`, **`0 / 1,000,000 > 661`** (99% UB `< 4.605e-6`, `0 / 122,342` at `704`, 99% UB `< 3.764e-5`). Per-slice means are `86.05..412.05 << 595.87` (max `172..635`). Random Phase-2 query sequential pass rates after `s=0..5` are `0.1548, 5.153e-3, 9.438e-4, 1.937e-4, 3.125e-5, 3.125e-6` (`0.48x, 0.049x, 0.028x, 0.018x, 0.0089x, 0.0028x` of `p_hi^(s+1) = 0.322953^(s+1)`), and `0 / 320,000` after `s=6..13`.
  - *Mixed `k x 128 + (704-128k)` real `W[7]` bursts (`100,000` banks each):* `k=0..3` gave `0/100,000 > 661` (max `635, 632, 639, 646`); `k=4` gave `1/100,000` (max `664`, `s=11`); `k=5` gave `3/100,000` (max `670`, `s=11`). On `200,000` pure `5x128+64` real `W[7]`-burst banks, `s=0..10,12,13` had `0/200,000 > 661`, while `s=11` (`GF(2)^11` coset variance `sd = 59.44`, `mean = 496.36`) had `19/200,000 = 9.5e-5` (max `683`). Weighting by `H5` `Poisson(lam_128 = 46.8191 * 0.008666 = 0.405745)` (`P(N_128=4)=7.526e-4`, `P(N_128>=5)=6.546e-5`) gives `1.374e-8 << 7.031e-5` (and `W[9] x W[8]` compounding remains `~10^-20` per Section 3.1b).
  - *Burst-clustered HT `R41_HT_MAX_PROBE = 32` drop disclosure (`100,000` real `F_NZ` banks):* Because `h = (a0^(a0>>11)^(a0>>21)) & 2047` clusters burst siblings, `78,523 / 52,410,891 = 0.1498%` of insertion attempts drop (`11.76%` of banks drop `>= 1`, max `84`). Reducing `lam_eff` in Panjer `cBonf99` shifts `p_s18` by `-0.000408` (`0.396000 -> 0.395592 >> 0.39`); even adding the conservative core-loss proxy `0.000593` directly to `H7`'s itemized `8.711e-4` tail union (`0.001464`) or `5.422e-4` thinning sum (`0.001135`) remains strictly below `2.000e-3`.
- **Upgraded live `verify_r41_bloom_hoist.py` (`R7g`, `10,836 B`, `experiments/ = 64,647 B <= 65,536 B`, `16` obs, `6.86s` arm64 / `5.58s` x86_64 `ironpillar`, `PYTHONHASHSEED=0==1`, other 4 scripts byte-identical to R7f):** Directly builds BOTH a real `704`-attempt `H5` `F_NZ` `W[7]`-burst bank (gated `max_bl_pop <= 661`, `580 <= ncores <= 704`, batch mean `ncores >= 690`, `dummy_hits == 0`, `recall_miss == 0`, `w7_eq_bad == 0`) AND an independent random `704`-core bank (`r_max_pop <= 661`), plus an extreme `5x128+64` real `W[7]`-burst bank (`b128_max_pop <= 704`, batch mean `<= 600`, `b_ham_mean in [1.0, 14.0]`, batch mean `b_col_s11 >= 0.001`) and a pinned 14-slice KAT `BLK` for `0x12345678`.
  - `r7g-chk-0..255` (`256/256` pairs, `all_ok=256/256`): `ncores=[656, 702.25, 704]`, `max_bl_pop=[463, 554.92, 609] <= 661`, `r_max_pop=[600, 609.86, 624] <= 661`, `b128_max_pop=[353, 510.41, 663]` (`s11=[350, 497.90, 663]`, directly exhibiting the rare `GF(2)^11` coset tail), `b_ham_mean=[3.05, 5.08, 9.65]`, `b_col_s11=0.00331` (`6.8x` uniform `1/2048`), `b_pass0_256=37.30` (`0.45x` of `82.7`), `b_pass1_256=2.42` (`0.091x` of `26.7`).
  - `5 x 256 = 1,280` fresh seeds (`r7g-chk-`, `r7g-fp-a/b/c/d-`): `1,280/1,280` `all_ok` & `pairs` (`0%` FP). Benign comment control: byte-identical stdout. Hostile mutants: **`16/16` killed** (`all_ok=0/64, pairs=0/64`; `M3_corrupt_s0` killed via timeout because `S0I` no longer inverts corrupted `s0`; covers hoist drop, `K40`, `s0`, Bloom slice + `BLK` KAT, recall, `bpop/rpop > 661`, const-burst `a0`, burst->indep `rng`, `insert_core_r41` back-solve, `ch` drop, `consec_arc` `b128`, `a0_seq` XOR, `dummy_hits`, and `F_NZ` `w7` corruption).
- **Remaining limitation:** Offline `1M`-bank C checks are not organizer-executed, and full `2^114` joint rarity of upstream `C2` states remains a disclosed exploratory premise.

### 12.2 Experiment-Selection History (`H-EXP-SELECTION`, `F-EXP-4`) & `MINOR-A` Sample-Max Clarification
- **`H-EXP-SELECTION` (`F-EXP-4`) honest disclosure:** `holdout_nonce = null` is an organizer runner property outside participant control, and the organizer warning states no automated correction is made for participant searches or multiple comparisons. The `ChaCha20-RFC8439-CTR` cross-check (Section 11) used one single-shot pre-committed 256-bit OS entropy seed (`57bcd6d6920f08c6e78705d7fbdb4eb7b56cb781538b4aec7cdd39045f3966fc`, `/dev/urandom`, zero restarts or cherry-picking) across all three strictly disjoint-nonce panels (`panel=1` `8,192`-core holdout, `panel=2` `8,388,608`-outer `P1`, `panel=3` `H5`), matching the prior `SplitMix64` panels within `|z| <= 1.522` (`min_cBonf99 = 2^-123.60772` vs `2^-123.61649`). Quantitative uncertainty/selection buffers already applied include: `4`-`DW12` Bonferroni `delta = 0.0025` (`cBonf99`), fixed a-priori clipping `C = 2^-122`, `+1.00 b` `H4` reserve, `eq14/out = 3.6854` 99% LCB sizing (vs 8.4M-outer C `4.001550`), `H5` `rho_w = 0.635` (vs `pt = 0.79670`), and `-2.0e-3` `H7` deduction. Earlier `R7b..R7f` engineering revisions are disclosed as exploratory design history; no test eliminates all participant-level selection/multiplicity bias, so `H-EXP-SELECTION` remains a disclosed exploratory-lane limitation.
- **`MINOR-A` clarification (`proof.md:64`):** The `R7f` wording `<= 627 across 4 x 256 extra FP seeds` denotes an observed sample maximum on those four random-`a0` batches, NOT an upper bound or ceiling; the enforced gate is McDiarmid `661` (and independent Opus re-runs observed `635` on fresh seeds).

## 13. R7h Multiplicity Reserve (`H-EXP-SELECTION`), `P2 = 1.35x` Stress Analysis & `R7g` Opus Minor Closures (HISTORICAL R7h figures at `P2 = 1.35x`; R7j re-sizes `P2` to `1.029x`, see §15)

### 13.1 Exact `K`-Comparison Bonferroni Multiplicity & `HT Probe-32` Core-Loss Table (`F-EXP-3`, `F-CRYPT-3`)
To directly neutralize narrow-margin sensitivity (`R7g` `0.396000` vs `0.390`, `+0.006` margin), `R7h` raises **only** `R41_P2_G_MAC_LO` by **`1.35x`** (`3,406,276,502,531 -> 4,598,473,278,417`, `P2_G_MAC = 5,056,074,839,636,714,918,510,592`, `2^114.064292` draws) while leaving `Phase 1` (`P1_G_WIN = 2^38 * 108,180,243,033`, `lam_eff = 535.0`, `E[min(S,704)] = 524.13`, `P(S>=704) = 0.1218`) **100% byte-identical** to `R7g`. Keeping `P1` fixed strictly dominates uniform `(P1, P2)` scaling at the same `time_log2` (avoiding `M_max = 704` clipping loss) and preserves every `H5`, `H7` Phase-1, and `H12` `1,000,000`-bank `F_NZ` / `100,000`-bank `0.1498%` HT probe-32 audit verbatim. `time_log2 = 114.640221736222` (`+0.232688` b vs `R7g`), still **`-1.023352` b** below live `#1` `3c1be76e` (`115.663573594577`) and **`-1.083405` b** below `b7af411c` (`115.723627231457`).

The table below evaluates Maurer-Pontil (2009) Theorem 4 (`C = 2^-122`) and exact Panjer + shared-`S_18` (`cv_q = 0.5200`, `-2.0e-3` `H7` deduction) directly on the embedded `SplitMix64` holdout (`§8`, worst `DW12 = 0xffe05000`) and OS-seeded `ChaCha20-RFC8439-CTR` cross-check (`§11.9`, worst `DW12 = 0xffdfb000`, `n=2048, Y_mean=2^-123.51240, sdY/mY=0.5222`). Here **`K = 48`** explicitly accounts for `6` prior engineering revisions (`R7b..R7g`) x `4` `DW12`s x `2` PRNG families:

| Stress / Multiplicity Scenario | `q` LCB | `R7g` (`P2=1.00x`) | `R7h` (`P2=1.35x`) | Margin vs `0.390` |
|---|---:|---:|---:|---:|
| Standard `4`-`DW12` (`delta = 0.01/4`), `0%` HT | `2^-123.61649` | `0.396000` | **`0.491668`** | **`+0.101668` (`16.9x`)** |
| **`48`-way Bonf (`delta = 0.01/48`)**, `0%` HT | `2^-123.63986` | `0.391163` | **`0.486243`** | **`+0.096243`** |
| **`48`-way Bonf (`delta = 0.01/48`) + HT `0.1498%`** | `2^-123.63986` | `0.390758` | **`0.485781`** | **`+0.095781` (`126x`)** |
| `48`-way Bonf + Opus live HT `0.2373%` | `2^-123.63986` | `0.390522` | `0.485511` | `+0.095511` |
| `48`-way Bonf + `1.0%` HT (`6.7x` disclosed) | `2^-123.63986` | `0.388445` (fail) | `0.483142` | `+0.093142` |
| `64`-way Bonf (`delta = 0.01/64`) + HT `0.1498%` | `2^-123.64249` | `0.390217` | `0.485173` | `+0.095173` |
| `100`-way Bonf (`delta = 0.01/100`) + HT `0.1498%` | `2^-123.64654` | `0.389383` (fail) | **`0.484235`** | **`+0.094235`** |
| `400`-way (`100x4`, `delta = 0.01/400`) + HT `0.1498%` | `2^-123.65897` | `0.386834` (fail) | `0.481367` | `+0.091367` |
| `48`-way at `99.9%` (`delta = 0.001/48`) + HT `0.1498%` | `2^-123.66058` | `0.386503` (fail) | **`0.480994`** | **`+0.090994`** |
| `1000`-way at `99.9%` (`delta = 0.001/1000`) + HT `0.1498%` | `2^-123.68708` | `0.381105` (fail) | `0.474904` | `+0.084904` |
| `4000`-way (`0.001/4000`) + `2x HT (0.3%)` + `2x ded (4e-3)` | `2^-123.69896` | `0.376302` (fail) | **`0.469728`** | **`+0.079728`** |
| `ChaCha20-CTR` `§11.9` `delta = 0.01/48` + HT `0.1498%` | `2^-123.63149` | — | **`0.487700`** | **`+0.097700`** |
| `ChaCha20-CTR` `§11.9` `delta = 0.001/48` + HT `0.1498%` | `2^-123.65256` | — | `0.482827` | `+0.092827` |
| `48`-way + HT + `0.90x lam_eff` (`481.5`) | `2^-123.63986` | `0.362089` (fail) | `0.452892` | `+0.062892` |
| `48`-way + HT + `0.80x lam_eff` (`428.0`) | `2^-123.63986` | `0.330486` (fail) | `0.416154` | `+0.026154` |
| `48`-way + HT + `0.90x lam_eff` + `0.95x q` | `2^-123.71386` | `0.347818` (fail) | `0.436549` | `+0.046549` |
| `48`-way + HT + `2x cv_q (1.04)` | `2^-123.63986` | `0.386222` (fail) | `0.478822` | `+0.088822` |

### 13.2 Breakeven Slack & Conservative History Framing (`H-EXP-SELECTION`)
- **Breakeven factors to reach `0.390` (on top of `48`-way Bonf `delta = 0.01/48`, `HT probe-32 0.1498%`, `+1.00 b` `H4` reserve `0.50x`, `H5` `rho_w = 0.635` vs `pt = 0.79670`, `eq14/out = 3.6854` LCB vs `4.001550`, and `-2.0e-3` `H7` deduction):** `lam_eff` can drop a further **`-26.6%`** (`0.7340x`, i.e., `eq14/out` falling to `2.705`, `-32.4%` below the 8.4M-outer C `4.001550`); `q` can drop a further **`-26.1%`** (`0.7389x`, `-0.4366 b` below `cBonf99_48`); or **both** `lam_eff` and `q` can simultaneously drop **`-14.4%`** (`0.8564x` each) before hitting `claim.json`'s conservative `0.39` floor.
- **At the `8.4M`-outer C `eq14/out = 4.001550` (`lam_eff = 580.90`, still retaining `0.50x` `H4` reserve and `rho_w = 0.635`):** `p_s18` is **`0.426940`** (`4`-`DW12`) and **`0.421472`** (`48`-way Bonf + HT `0.1498%`; R7h values at `P2=1.35x` were `0.516571` / `0.510576`). (Without the `0.50x` `H4` reserve, `lam_eff` exceeds `M_max = 704`.)
- **Quantitative framing of `H-EXP-SELECTION`:** `holdout_nonce = null` is an organizer runner property outside participant control, and the full engineering history (`R7b..R7g`) is disclosed transparently. Rather than relying on a thin `+0.006` margin (`R7g`), `R7h` pays `+0.232688` b in committed `Phase-2` work so that `p_s18` clears `0.39` under `48`-way (`0.485781`), `100`-way (`0.484235`), `1000`-way `99.9%` (`0.474904`), and `4000`-way + `2x HT` + `2x deduct` (`0.469728`) Bonferroni reserves, cross-checked against the single-shot OS-entropy `ChaCha20-CTR` run (`0.487700` at `48`-way + HT), with `claim.json` `success_probability` held conservatively at `0.39`. Live `verify_r41_stats_bounds.py` enforces `min(p_cbonf, p_ceb, p_pool, p_b48_ht, p_b100_ht, p_b48_001_ht) > 0.39` fail-closed inside `all_gt_039`.

### 13.3 Closure of All 4 `R7g` Opus `MINOR`s & `R7h` Live Verification
- **`MINOR-1` (`Yyfriersatz`, superseded §3.0):** §3.0 lines `55, 64-67` updated directly to `R7h` exact byte sizes (`experiments/ = 64,975 B <= 65,536 B`, `bloom_hoist = 10,856 B`, `stats_bounds = 13,156 B`), timings, gate list, and reproducible `r7e-chk-0..255` `max_bl_pop = 620` (re-hashing all `94/94` `gate-ledger.json` citations).
- **`MINOR-2` (`Dachüberdach`, unfalsifiable `<= 704`):** `verify_r41_bloom_hoist.py` now gates `b128_max_pop <= 695` (`ECAP = 695 < 704`; offline `200,000`-bank max `683`, live max `663`; `704` noted as structural ceiling). Mutants `M_b128_696` and `M_b128_704` are both killed (`0/64`).
- **`MINOR-3` (`Eisytigsdeckel`, one-sided HT probe cap):** `verify_r41_bloom_hoist.py` now enforces `690.0 <= mean(ncores) < 704.0` for `n >= 64`, directly witnessing `R41_HT_MAX_PROBE = 32` drops (`P(all 64 == 704) = 0.7630^64 = 3.04e-8`, `P(all 256 == 704) = 8.50e-31`). Mutant `M_probe_2048` is killed (`0/64`).
- **`MINOR-4` (`2^-15` pair-miss disclosure):** Documented in §3.0 and `experiments/manifest.json` (`ctr=1..15` generic 1-bit runner plumbing, `3.05e-5`/trial, `all_ok` unaffected).
- **`R7h` live run & mutants (`Python`, `PYTHONHASHSEED=0 == 1`, `16` obs each):**
  - `verify_r41_bloom_hoist.py`: `r7h-chk-0..255` (`6.71s`, `det=True`, `256/256` pairs & `all_ok`; `ncores=[659, 702.46, 704]`, `max_bl_pop=[476, 554.71, 607]`, `r_max_pop=[596, 609.76, 627]`, `b128_max_pop=[354, 502.14, 636]`, `b128_s11_pop=[349, 492.10, 636]`, `b_ham_mean=[3.05, 5.18, 10.03]`, `b_col_s11=0.00561`, `p0=36.45`, `p1=2.20`, `bad=0`); `r7e-chk-0..255` + `4 x 256` fresh (`r7h-fp-a/b/c/d-`): **`1,536/1,536`** `all_ok` & pairs (`0%` FP, `nc_mean in [701.50, 702.80]`, `max_bl <= 620`, `max_b128 <= 646`). Benign comment control byte-identical; **`12/12`** hostile mutants killed (`0/64`): `M_probe_2048`, `M_probe_1`, `M_b128_696`, `M_b128_704`, `M_bpop_662`, `M_rpop_662`, `M_drop_r39`, `M_corrupt_sl11`, `M_backsolve_a4`, `M_burst_rng`, `M_a0seq_const`, `M_recall_miss`.
  - `verify_r41_stats_bounds.py`: `r7h-chk-0..255` (`6.10s`, `det=True`, `256/256` pairs & `all_ok`; `w17=8,313, h18=160, h20=16,708, h21=13, h26=91, f26=25`; `p_cbonf_s18=0.491668, p_ceb_s18=0.49503, p_pool_s18=0.507595, all_gt_039=1`). Benign comment control byte-identical; `SB_M_revert_R7g_P2` (`4598473278417 -> 3406276502531`) killed (`0/64, all_gt_039=0`), `SB_M_flip_r22` killed (`0/64`).

## 14. R7i Gate-Ledger-v3 Accounting Closure (All 9 `2798c266` Findings Fixed)
- **Base:** R7h (`ddd4a1d8`, GH run `52517192342` / submission `2798c266-4ed0-4934-b237-f5287f474d3c`), which **cleared `48/48` `judge-dossier.json`** (`eligible: true`, `status: plausible_not_refuted`, `H-EXP-SELECTION` 100% cleared). **R7i keeps `experiments/` (`64,975 B`, 0 `__pycache__`/`.pyc`) and `r41_4br_sf_m704.c` (`73,191 B`, SHA-256 `0175f06769769be1d7abbe3c28c4e430ee85de4721af8069e1f2dd16b582cc1c`) 100% byte-identical to R7h.**
- **Headline Shift:** `absolute_gate_work_bound`: `2036959901203806342449479671788569187698` -> **`2451670070498165390032618356327468005770`** (`+414710169294359047583138684538898818072`, `+20.3593%`); `time_log2`: `114.640221736222` -> **`114.907568999728`** (`+0.267347` b vs R7h; **`-0.756005` b vs live `#1` `3c1be76e`** `115.663573594577`; **`-0.816058` b vs `b7af411c`** `115.723627231457`). `memory_log2_bytes = 20`, `preprocessing_log2 = 113.407349154032`, `success_probability = 0.39` unchanged.
- **All 9 Exact `2798c266` Accounting Fixes:**
  1. `cap [p1_rch_ctrl_ucmp32]`: split signed `it->sp >= 0` into `p1_rch_ctrl_scmp32` (`signed_compare[32] = 127`); remaining `b==32u`, `wb>=2u`, `(s&1)!=0` stay in `p1_rch_ctrl_ucmp32` (`unsigned_compare[32] = 125`). Full-file signed-type grep confirmed `sp` is the ONLY signed comparison in `r41_4br_sf_m704.c` (`c_eq` never compared; `s` only `s&1` and constant `s>>1`).
  2. `cap [top_level_call_ctrl]`: removed `int32 add`-priced category and added direct component `top_level_call_ctrl_bool` (`3,366` g explicit PC-transfer, `PC+4`, `lr` save/restore mux, 3-state phase FSM, and `ret32` mux circuit; §5 item 6, §6.4).
  3. `coverage`: added 7 explicit direct `*_ctrl_we_*` components (`p1_ctrl_we_build_p0`, `p1_ctrl_we_outer`, `p1_ctrl_we_eq14`, `p1_ctrl_we_ins`, `p1_ctrl_we_rch`, `p1_ctrl_we_w987`, `p2_ctrl_we_bl_ht_match`) plus the complete 105-line AST/line-audited Section 6.5 table covering every `if`/`continue`/`break`/`return`/`while`/`for` in `r41_4br_sf_m704.c` (incl. `insert_core_r41`, `phase1_close_w13_cand`, `phase2_online_r41`, `phase2_verify_match`).
  4. `direct_component [p1_dfs_b15_bool]`: itemized to `100` g/step (`1+1+1+41+49+2+1+4` cushion; carry-gated `inc21` eliminates `if(c15_hi)` branch) plus `300` g x `5,981,077,504` capped-outer frame-unwind checks.
  5. `direct_component [p1_dfs_b14_chk_bool]`: itemized to `28` g/step (`1` `act_b14` + `1` `we_b14` + `23` parity datapath + `1` `we_pass=we_b14&~par` + `2` loop ctrl) across `2*CAP_W15` steps/win.
  6. `direct_component [p1_dfs_b14_carry_bool]`: itemized to `195` g/step (`1+1+1+21` masked `u_w15` abort + `41` carry-gated `inc21` + `66` carry datapath + `60` 20-bit depth-capped frame push/pop `we`-mux + `4` cushion) across `CAP_PASS + 75,497,472` abort hits + `300` g x `2,558,525,440` unwind frames.
  7. `direct_component [p1_f13_lo7_bool]`: itemized predicated `F13_COSET_TRY_4`/`TRY_W13` circuit: `3,913` g/eq14 leaf + `2,375` g/passing coset (`<= 18,253,611,009`/win, 8b `coset_pass_mask` + prio enc + 8->1/4->1 muxes) + `3,184` g/`TRY_W13` call (`<= CAP_F13_LO7`/win, 16->1 64b pair mux + `c_f13_lo7`/`c_w13`/`cap_sat`/`dA5`/`rch_nodes` `we`-muxes).
  - Note: `p1_ctrl_we_build_p0`, `p1_ctrl_we_outer`, `p1_ctrl_we_eq14`, `p1_ctrl_we_ins`, `p1_ctrl_we_rch`, `p1_ctrl_we_w987`, and `p2_ctrl_we_bl_ht_match` cover ALL remaining loop/branch/early-return muxes (incl. `sha256_compress41` `2,120*82*96`, `pad` `12*14*96`, and `r=0..14` `15*96` = `16,706,208` g/mac).
  8. `count_direction [rand_uniform256_draws]`: changed `count_basis` from `exact` to `worst_case` (schema v3's exact upper-bound enum; `upper_bound` is disallowed by `gate_ledger_engine.py`'s `COUNT_BASES = {exact, worst_case, program_enforced_limit, lower_bound}`), explicitly labeled as an upper bound because Phase-1 guards skip draws and Phase-2 returns `1u` early on success.
  9. `count_direction [p2_draw_int32_add]`: changed `count_basis` from `exact` to `worst_case` (upper bound, same early-return explanation). Also proactively updated `p2_draw_int32_bit`, all 4 `p2_mac_*`, and all 7 `p1_outer_*` categories from `exact` to `worst_case` so 100% of `count_basis` labels hold on every halt path.

## 15. R7j Phase-2 Budget Re-Sizing (figures in 15.4/15.5 are the R7j state BEFORE the §16 closure; §16 restates the totals) (`R41_P2_G_MAC_LO` `4,598,473,278,417 -> 3505071885252`; base R7i `390ce7d3-defc-4bf7-bb3d-3d8cd57c2e49`)

### 15.1 What R7j changes (and what it does not)
- **Changed:** (1) `R41_P2_G_MAC_LO` in the embedded C (§7, L350) `4598473278417ULL -> 3505071885252ULL` (and its comment `P2_G_MAC = 3,853,867,294,025,319,607,959,552`) plus the digit string `0.485 -> 0.395` in the comment on L348; the C source stays `73,191 B` / `1,336` lines, new SHA-256 `493b53ef12138eb0bced80ce472e0fe7e517fc73ad89c29d141dcf63b076c166` (old `0175f06769769be1d7abbe3c28c4e430ee85de4721af8069e1f2dd16b582cc1c`). (2) `experiments/verify_r41_stats_bounds.py` constant `p2_mac = (1 << 40) * 3505071885252` and the doc string `P2=1.35x -> P2=1.03x` (same byte length, `13,156 B`; `experiments/` stays `64,975 B` (`59,626 B` of `.py` + `5,349 B` manifest)), `experiments/manifest.json` hypothesis text `P2=1.35x -> P2=1.03x` (same length). (3) `gate-ledger.json`: the literal `P2_G_MAC` (`5056074839636714918510592 -> 3853867294025319607959552`) in all 28 places it occurs; `27` ledger rows carry `P2` and every printed row count on its cited proof line is re-derived (`102/102` ledger citation hashes re-hashed). (4) Headline/prose numbers that are functions of `P2` (§0 header, §3 `p_s18` list, §3.0 script output, §6 totals, §10 bounds, §13.1 prose, claim.json).
- **Unchanged (byte-identical to R7i):** `Phase 1` (`P1_G_WIN = 2^38 * 108,180,243,033`, `lam_eff = 535.0`, `eq14/out = 3.6854`, `M_max = 704`), every other C line, the other four experiment scripts, the holdout panel and every `H5`/`H7`/`H12` audit, `success_probability = 0.39` (claim), `memory_log2_bytes = 20`.

### 15.2 How `P2` is sized (measured, not assumed)
- The six fail-closed checks inside `all_gt_039` of `verify_r41_stats_bounds.py` (`p_cbonf`, `p_ceb`, `p_pool`, `p_b48_ht`, `p_b100_ht`, `p_b48_001_ht`) are evaluated by the script's own `panjer_ps18` / `mp_lcb` (unchanged), and the integer macro count `F = R41_P2_G_MAC_LO` is bisected on `[1, 4598473278417]` for the smallest `F` whose LOWEST of the six is `>= 0.395001` (visible margin policy; the contest floor is `0.39`). The binding check is the `delta = 0.001/48` + `HT 0.1498%` row. Result `F = 3505071885252` (`0.76223x` of R7h's `F`, `1.02900x` of R7g's `3,406,276,502,531`).
- Model check before use: at R7g's `F = 3,406,276,502,531` the same code reproduces R7g's printed row values exactly (`0.396000, 0.391163, 0.390758, 0.389383, 0.386503`); at R7h's `F` it reproduces every R7h printed value in §13.1 to `<= 1.0e-6`.
- Printed by the shipped script at R7j (trial 0 of the `256` organizer-form trials with seeds `r7j-chk-<i>`, `i = 0..255`): `p_cbonf_fix = 0.406243, p_cbonf_s18 = 0.404625, p_ceb_s18 = 0.407633, p_pool_s18 = 0.419071, all_gt_039 = 1`; the six fail-closed values are `p_cbonf = 0.404625`, `p_ceb = 0.407633`, `p_pool = 0.419071`, `p_b48_ht = 0.399314`, `p_b100_ht = 0.397920`, `p_b48_001_ht = 0.395001` (min `0.395001`).

### 15.3 Stress table at R7j (same scenarios as §13.1; R7g and R7h columns are the printed historical values re-derived by the same code)
| Stress / Multiplicity Scenario | `q` LCB | `R7g` (`P2=1.00x`) | `R7h` (`P2=1.35x`) | **`R7j` (`P2=1.029x`)** | `R7j` margin vs `0.390` |
|---|---:|---:|---:|---:|---:|
| Standard `4`-`DW12` (`delta = 0.01/4`), `0%` HT | `2^-123.61649` | `0.396000` | `0.491668` | **`0.404625`** | `+0.014625` |
| `48`-way Bonf (`delta = 0.01/48`), `0%` HT | `2^-123.63986` | `0.391163` | `0.486243` | **`0.399725`** | `+0.009725` |
| **`48`-way Bonf (`delta = 0.01/48`) + HT `0.1498%`** | `2^-123.63986` | `0.390758` | `0.485781` | **`0.399314`** | `+0.009314` |
| `48`-way Bonf + Opus live HT `0.2373%` | `2^-123.63986` | `0.390521` | `0.485511` | **`0.399073`** | `+0.009073` |
| `48`-way Bonf + `1.0%` HT | `2^-123.63986` | `0.388445` (fail) | `0.483142` | **`0.396966`** | `+0.006966` |
| `64`-way Bonf + HT `0.1498%` | `2^-123.64249` | `0.390217` | `0.485172` | **`0.398765`** | `+0.008765` |
| **`100`-way Bonf (`delta = 0.01/100`) + HT `0.1498%`** | `2^-123.64654` | `0.389384` (fail) | `0.484236` | **`0.397921`** | `+0.007921` |
| `400`-way (`delta = 0.01/400`) + HT `0.1498%` | `2^-123.65897` | `0.386834` (fail) | `0.481366` | **`0.395336`** | `+0.005336` |
| **`48`-way at `99.9%` (`delta = 0.001/48`) + HT `0.1498%`** | `2^-123.66058` | `0.386504` (fail) | `0.480995` | **`0.395002`** | `+0.005002` |
| `1000`-way at `99.9%` (`delta = 0.001/1000`) + HT | `2^-123.68708` | `0.381106` (fail) | `0.474905` | **`0.389529`** **(FAIL)** | `-0.000471` **(below 0.39)** |
| `4000`-way (`0.001/4000`) + `2x HT (0.3%)` + `2x ded (4e-3)` | `2^-123.69896` | `0.376303` (fail) | `0.469729` | **`0.384687`** **(FAIL)** | `-0.005313` **(below 0.39)** |
| `ChaCha20-CTR` `§11.9` `delta = 0.01/48` + HT | `2^-123.63149` | `0.392472` | `0.487700` | **`0.401050`** | `+0.011050` |
| `ChaCha20-CTR` `§11.9` `delta = 0.001/48` + HT | `2^-123.65256` | `0.388135` (fail) | `0.482826` | **`0.396654`** | `+0.006654` |
| `48`-way + HT + `0.90x lam_eff` | `2^-123.63986` | `0.362089` (fail) | `0.452892` | **`0.370210`** **(FAIL)** | `-0.019790` **(below 0.39)** |
| `48`-way + HT + `0.80x lam_eff` | `2^-123.63986` | `0.330486` (fail) | `0.416154` | **`0.338093`** **(FAIL)** | `-0.051907` **(below 0.39)** |
| `48`-way + HT + `0.90x lam_eff` + `0.95x q` | `2^-123.71386` | `0.347818` (fail) | `0.436549` | **`0.355725`** **(FAIL)** | `-0.034275` **(below 0.39)** |
| `48`-way + HT + `2x cv_q (1.04)` | `2^-123.63986` | `0.386222` (fail) | `0.478822` | **`0.394579`** | `+0.004579` |

- **Disclosure:** `5` of the `17` stress rows are BELOW `0.39` at R7j: `1000`-way `99.9%`, `4000`-way + `2x HT` + `2x ded`, and the three `lam_eff`/`q`-shrink rows (`0.90x`, `0.80x`, `0.90x + 0.95x q`). R7g printed the same rows as fails; R7h's `1.35x` reserve was bought to pass them (`+0.232688` b). R7j keeps the six fail-closed checks of the shipped script (all `>= 0.395001`) and drops that extra reserve; whether the harsher rows are required is a reviewer decision (`H-EXP-SELECTION`) and is not claimed here. `holdout_nonce = null` and the `K = 48` multiplicity argument of §13 are unchanged.

### 15.4 Ledger effect (exact integer arithmetic from `gate-ledger.json`, evaluator reproduces both totals)
- `P2` rows (`27`) scale linearly with `P2_G_MAC`: `P2 part: 1175564734552103461501589892437823717690 -> 896044980779087494926322361176598511930` gates (slope `232505406236544` g per `P2` unit incl. the `target_compressions` row); `absolute_gate_work_bound: 2451670070498165390032618356327468005770 -> 2172150316725149423457350825066242800010` (`-279519753773015966575267531261225205760`); **`time_log2: 114.907568999728 -> 114.732928099669`** (`-0.174641` b). The evaluator reproduces the R7i total `2451670070498165390032618356327468005770` exactly before the change.
- **Superseded R7i fields corrected (finding, not a scope change):** R7i's `claim.json` / §0 still printed `online_log2 = 113.840677274363` and `preprocessing_log2 = 113.407349154032` (the R7h split) although R7i's own ledger gives `P2 part` `log2(P2 part / 62927) = 113.847158141702` and `non-P2 part` `log2(rest / 62927) = 113.965551577058` (`2^113.847158141702 + 2^113.965551577058` reproduces the total). R7j prints the ledger-derived R7j values: `online_log2 = 113.455447217380`, `preprocessing_log2 = 113.965551577058`. The total `time_log2` is unaffected by this correction.

### 15.5 Executed / not executed (explicit scope)
- **Executed:** (a) evaluator of `gate-ledger.json` (sum equals totals before and after; `102/102` citation hashes re-hashed on the final `proof.md`); (b) `verify_r41_stats_bounds.py` organizer-form run, `256` trials (`5.68 s` local): pairs `256/256`, `all_ok` on every trial, aggregate `w17=8114, h18=172, h20=16154, h21=21, h26=93, f26=16` (P2-independent, same live gates as R7i); (c) hostile mutant `SB_M_revert_R7g_P2` (`3505071885252 -> 3406276502531`): pairs `0/64`, `all_gt_039 = 0` (killed); (d) integer bisection of `F` against the six checks (above).
- **Not executed / assumed:** the C source was NOT recompiled here (the platform build is Apple clang `-Os`): only one 64-bit loop-bound literal changed; both `4598473278417` (`0x42EAA5DC3D1`) and `3505071885252` (`0x33016908BC4`) have three non-zero 16-bit halfwords, so the instruction count of that immediate is the same by construction, and `PEAK_RAM = 203,236 B` is a static-data figure that does not contain that literal; the reviewer should rebuild to confirm. No re-run of the offline C calibrations (`P2` does not enter them). The `R7g`-column historical rows were not re-measured, only re-derived.

## 16. R7j-b: `p1_ctrl_we_rch` Invocation Closure (figures are the R7j-b state; the scope note below is superseded by §17 item 2) (PM review on submission `43516c33`, one ledger row)

- **Review text addressed:** direct component `p1_ctrl_we_rch` "is indexed by successful solver iterations, but `rch_iter_next` executes additional cap-failing and loop-terminating invocations; the proof ... gives no direct-gate count for their invocation, return/alive, and caller-loop control" (ledger `p1_ctrl_we_rch`; proof L169, L241, L262-267, L271-273, L808-854, L945-990).
- **Which invocations are extra.** An invocation of `rch_iter_next` (L808-855) either returns `1u` (a solution; its iteration is one of the `<= 2^32` `c_rch_nodes` iterations already billed at `1,166 g`) or returns `0u` exactly once per `rch_iter_t` instance: at `L854` (stack exhausted, terminating) or at `L810` (`c_rch_nodes >= P1_CAP_RCH_NODES_WIN`, cap-failing; no iteration body executes, the instance's caller loop ends). So extra invocations per window = number of `rch_iter_init` instances.
- **Worst-case instance count per window (from the proof's own caps, all reset per window at L1374-1375):** `rch12` instances: one per `phase1_close_w13_cand` call that passes `dA5 == 0` (L935), each increments `c_w13` (L936); every call is made through `TRY_W13`, which `return`s as soon as the callee returns `cap_sat` (L1052), and `cap_sat = 1` when `c_w13 >= P1_CAP_W13` (L937), and `phase1_close_eq14_hit` refuses new entries at `c_w13 >= P1_CAP_W13` (L1069): `<= P1_CAP_W13 = 16,384`. `rch11` instances: one per `c_w12++` (L961, guarded by `c_w12 >= P1_CAP_W12` at L960): `<= 128`. `rch10` instances: one per `c_c1++` (L983, guarded at L982): `<= 8`. Total `16,384 + 128 + 8 = 16,520` (`RARE_RCH_CALLS_WIN`, the number the ledger rows `p1_rch_init_w32_ab6`, `p1_rch_sols_add32`, `p1_rch_sols_bit32` already use).
- **Gates per extra invocation (`2,548 g`, conservative: every term billed in full, nothing shared):** `1,166 g` the complete per-iteration control block of `p1_ctrl_we_rch` (`8` pred/alive/ret + `192` `c_rch_nodes` mux + `96+96+96+672+6`, billed as if the invocation executed a whole iteration, which the `L810`/`L854` exits do not); `698 g` call (`192` target-PC mux + `314` `PC+4` `add[64]` + `192` `lr` write mux, the per-call figure of `top_level_call_ctrl_bool` §6.5 item 6); `384 g` return (`192` ret-PC mux + `192` `lr` restore mux, same item); `300 g` the caller-loop block of the `while (rch12/11/10)` that exits on the `0u` (the per-solution `300 g` of L271-273 billed once more).
- **New row total:** `p1_ctrl_we_rch = P1_G_WIN * (2^32 * 1,166 + 2^31 * 300 + 16,520 * 2,548) + 131,941,395,333,120 * 202`; the added term is `16,520 * 2,548 = 42,092,960` g/window, `P1_G_WIN * 42,092,960 = 1251691360571345783201118289920` g. Row `168075162002743713033295148416499712 -> 168076413694104284379078349534789632`.
- **Totals:** `absolute_gate_work_bound 2172150316725149423457350825066242800010 -> 2172150317976840784028696608267361089930` (`+1251691360571345783201118289920`, `+5.762e-10` relative); `time_log2 114.732928099669 -> 114.732928100500`; `preprocessing_log2 113.965551577058 -> 113.965551578473` (the row is Phase-1); `online_log2 113.455447217380` unchanged. Evaluator reproduces the R7j total before the edit and the new total after it; `102/102` citation hashes re-hashed (the row now also cites this paragraph).
- **Not changed:** every other ledger row, the C source, the experiments, `P2`, `claim.json` text lines. **Scope note for the reviewer (not widened):** if the successful invocations (`<= 2^31` solutions/window) also each need the `698 + 384 g` call/return of a non-inlined call, that is a separate, larger term that this closure does not add; the review names only the cap-failing and terminating invocations.

## 17. R7j-c: Closure of the Three `76ba7977` Findings (all `gate-ledger.json` accounting; C source, experiments and `claim.json` text unchanged)

- **Item 1 - `p2_mac_loop_int64` (proof L202, L1455-1458).** `phase2_online_r41` runs `for (mh = 0; mh < 2^40; mh++) { for (ml = 0; ml < R41_P2_G_MAC_LO; ml++) { ... } }`. Per inner macro: one `ml++` and one `ml < LO` compare (`2 * P2_MAC` int64 ops over `P2_MAC = 2^40 * LO` macros); per outer pass (`2^40` passes): `mh++`, the `mh < 2^40` compare and the reset `ml = 0` (priced as one more `add[64]`), `3 * 2^40`; plus one final exit compare, `+1`. New count `2 * P2_MAC + 3 * 2^40 + 1` (was `2 * P2_MAC + 2 * 2^40 + 1`, short by `2^40`), cap `add[64] = 314`: row `7707734588052838239174657 -> 7707734588053937750802433`.
- **Item 2 - `p1_ctrl_we_rch` successful invocations (proof L945-990, L3183-3188).** The proof does not show `rch_iter_next` inlined, so each of the at most `2^31` successful invocations per window (`RARE_RCH_SOLS_WIN`, the ledger's own bound; leaves of a branching-`<= 2` tree are visited once and each internal node is visited 3 times, so leaves `< 2^32 / 3 < 2^31`) is billed the call and return of §6.5 item 6: `698 + 384 = 1,082` g. Added term `P1_G_WIN * 2^31 * 1,082`. Row `168076413694104284379078349534789632 -> 237171142146599990105973376684130304` (`+69094728452495705726895027149340672` g). The earlier `16,520 * 2,548` extra-invocation term of §16 is kept.
- **Item 3 - the executed bisection of `R41_P2_G_MAC_LO` is preprocessing (class 97, `17d1b34c`; L3144-3147, L3176-3178).** The package states that an integer bisection against the six fail-closed LCBs of `verify_r41_stats_bounds.py` produced `R41_P2_G_MAC_LO`. It ran `43` steps (range `[1, 4,598,473,278,417] < 2^43`) plus `2` endpoint evaluations = `45` evaluations of `compute_bounds()`. One evaluation was counted by executing the unmodified function with every float wrapped in an operation-counting subclass (output identical to the shipped script: `p_cbonf_s18 = 0.404625, p_ceb_s18 = 0.407633, p_pool_s18 = 0.419071, all_gt_039 = 1`):

| float op class | count / evaluation | units each | units |
|---|---:|---:|---:|
| add / sub / neg | 163656 | 1 | 163656 |
| compare | 27 | 1 | 27 |
| mul (incl. `**2`) | 309909 | 1 | 309909 |
| div | 4293 | 2 | 8586 |
| exp | 4236 | 256 | 1084416 |
| log | 21 | 256 | 5376 |
| sqrt | 21 | 256 | 5376 |
| plain-float constants in `compute_bounds` (flat allowance) | 50 | 1 | 50 |
| **total units per evaluation** | | | **1577396** |

- **Pricing assumption (stated, conservative; the ledger has no float primitive):** one unit `U = 64 * add[64] = 64 * 314 = 20,096` g (a 64-step shift/add pass covers an IEEE-754 add, subtract, compare or a 53x53 multiply by shift-and-add); a division is `2U` (64 steps of `ucmp[64] + add[64] = 567 g`, `< 2U`); `exp`, `log`, `sqrt` are each `256U` (`<= 64` series/Newton steps of at most `4U`).
- **New direct row `p0_p2_bisection_stats_eval_direct` `[LEDGER-CITE:p0_p2_bisection_stats_eval_direct]`, exhibited generator body with an enforced loop bound (43 iterations <= 43) and gate-by-gate lowering** (this is the procedure that produced `R41_P2_G_MAC_LO`; `min_six()` is the `verify_r41_stats_bounds.py` `compute_bounds()` minimum of `p_cbonf, p_ceb, p_pool, p_b48_ht, p_b100_ht, p_b48_001_ht`):

```python
lo, hi = 1, 4598473278417            # hi passes min_six() >= 0.395001 (evaluation 1), lo = 1 fails (evaluation 2)
for step in range(43):               # enforced loop bound: 43 iterations, (hi - lo) < 2^43
    mid = (lo + hi) // 2              # add[64] 314 g + shift (wiring, 0 g)
    if min_six(mid) >= 0.395001:      # one compute_bounds() evaluation + ucmp[64] 253 g
        hi = mid
    else:
        lo = mid                      # loop-exit test hi - lo > 1: ucmp[64] 253 g
R41_P2_G_MAC_LO = hi                 # = 3505071885252
```

- **Gate lowering (gate-by-gate):** `45` evaluations `x 1577396` units `x 20,096` g `+ 43 x 820 (= 314 + 253 + 253) = 35,260` g `= 45 * 1577396 * 20,096 + 35,260 = 1426470785980` g (`1.426e+12`, not `P2`-scaled; charged in the total and in `preprocessing_log2`).
- **Totals after the three items:** `absolute_gate_work_bound 2172150317976840784028696608267361089930 -> 2172219412705293279734423849967632338246` (`+69094728452495705727241700271248316`; item 1 `+345246651121664`, item 2 `+69094728452495705726895027149340672`, item 3 `+1426470785980`); `time_log2 114.732928100500 -> 114.732973990988`; `preprocessing_log2 113.965551578473 -> 113.965629691087`; `online_log2 113.455447217380 -> 113.455447217380`. The ledger now has `103` rows (`83` categories + `19` direct components + `target_compressions`); the evaluator reproduces the R7j-b total before the edit and the new total after it; every citation hash re-hashed.
- **Not changed:** every other row, the C source, `experiments/`, `P2`, `P1`, the success model. Not executed: no recompilation; the float-op prices are an emulation upper bound, not a measured circuit.
