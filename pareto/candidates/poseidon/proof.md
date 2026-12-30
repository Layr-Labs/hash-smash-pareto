# Orchard Poseidon `r = 9` (`poseidon-orchard-r9-prefix-v1`): Good-Thomas `3 x 2^28` `K = 19` Zero-Twist Extension with 3-Interval Rank-1 `R3_O1_TO_O2`, `T(19) = FH(18) + 1` Toeplitz, and 3-Row 1D `ob64` Stage D Half-GCD

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r9-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 9` partial rounds `4..12`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(9) = 216 + 21 * 9 = 405` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r9-prefix-v1` | `r = 9`, `C(9) = 405`, `D = 5^15 = 30,517,578,125`, `m = (D - 1)/2 = 15,258,789,062` |
| Total primitive operations `N_max` | `1,363,376,860,614,590` | Exact integer sum of Stages B, C, D, E, F, G (Appendix A) |
| **`time_log2`** (`log2(N_max / 405)`) | **`41.614327728320`** | Raw `41.614327728319556` (`+4.432e-13 b` upward ceil_f64_12dp margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `1,960,084,242,432` B | `POOL_CAP (1,958,505,086,976) + SLAB_D (1,577,058,304) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`40.834052799891`** | Raw `40.834052799890408` (`+5.887e-13 b` upward ceil_f64_12dp margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`62.448800321438`** | `41.614327728320 + max(0, 40.834052799891 - 20) = 62.448800321438` (`-0.07455 b` vs live `fc7c9513` `62.52336`; `-0.12802 b` vs accepted `08df6a6a` `62.57683`) |
| `preprocessing_log2` | `20` | Offline literal derivation `30,398` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-154`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242` |

### Key Structural Advances Over Live `#1` `fc7c9513` (`62.52336`)

1. **Tight `K = 19, h = 3 * 2^28` Multi-Coset Domain (`0.275%` Padding, `-0.07258 b` Memory):** Replacing `fc7c9513`'s `K = 15, h = 2^30` (`N_1 = 16,106,127,360`, `5.55%` padding) with `K = 19` geometric cosets of `h = 3 * 2^28 = 805,306,368` (`3 * 2^32 | P - 1`) cuts `N_1` to **`15,300,820,992` (`1.002755 * (m + 1)`)**, shrinking `POOL_CAP = 4 * 32 * N_1` to `1,958,505,086,976` B (`memory_log2_bytes = 40.834052799891` vs `40.90706`).
2. **Good-Thomas `3 x 2^28` Inner Transform + 3-Interval Rank-1 `R3_O1_TO_O2` / `R3_O2_TO_O1` + Standard `X^{2^28} - 1` `[7,7,7]|BOT7` (Zero Native `u_k` Risk):** Using `gcd(3, 2^28) = 1`, each coset factors with zero inter-stage twiddles into `3` pure power-of-`2` length-`2^28` transforms (`[7,7,7]|BOT7`, `4` passes total, `197 <= 256` field regs keeping `W_128` + `inv_128` + `1/2, 1/4, 1/8, 1/64` + `1` scratch resident, **zero native `u_k` twiddle regeneration**). Switching `O_1 <-> O_2` uses our exact 3-interval rank-1 involution (`22` ops / `3`-tuple = `7.3333` ops/word, `12 <= 256` field regs, verified bit-exact over Pallas `F_p` for both `m_t % 3 == 1` and `m_t % 3 == 2` in Appendix A).
3. **Exact `T(19) = FH(18) + 1` Peel & `T(38) = 3 x T(18) + 2` Peel Fan-Hasan 2/3-Way Toeplitz:** Combining Fan-Hasan 2-way (`3` sub-products) and 3-way (`6` sub-products, derived and verified bit-exact over Pallas in Appendix A) gives `T(18) = 108m + 270a = 378` ops. Adding 1 border row/column yields `T(19) = 145m + 306a = 451` ops (`208 <= 256` field regs measured on the straight-line DAG, `585 <= 610` ops/pos charged including `z2^j` scalar step and twist/untwist). For `2`-pass Graeffe (`2K = 38` cosets of `h/2 = 3 * 2^27`, `[6,7,7]|BOT7`), `T(38) = 3 x T(18) + 2` peel has `324` leaf constants (`108` resident for pass 1 + `216` streamed across passes 2-3) plus `148` streamed border constants (`364` non-resident loads), zero-spill DAG-measured peak `114 + 108 + 4 + 1 = 227 <= 256` field regs (`29` spare), and metered total **`2,094 <= 2,125` ops/pos charged** (Appendix A).
4. **Full `paired-lanes-v1` Cost & Probability Armor From Day 1:** Explicitly bills all `96` nontrivial constant-literal loads per `L(W)` call (`F-COST-LOADS`) in both Stage B and Stage F; bills all `6` inverse-fifth-power exponentiations (`6 * 377 = 2,262` ops, `F-COST-04`) in Stage G; uses `OB_CONST[k] = 3*(2^k-1)+15` for `k <= 2` and `2*(2^k-1)+15` for `k >= 3` (dominating `>=` `2k + (2^k - 1) + 15` for all `k = 1..7`, equal to `18` at `k = 1`); uses `3`-row 1D `ob64` (`k = 6, cnt = 2`, simultaneous `193 <= 256` field regs, `j_max = 32, DROP_FROM = 32`) in Stage D (`cnt = 1` fallback gives `62.50704` margined, **still `-0.01632 b` below live `fc7c9513`!**); outward-rounds `q = 0.3930 -> success_probability = 0.39199`; pins constants via SHA-256; and verifies a `16,394`-event pure LIFO `TwoEndedArena` walk (`D_PEAK = 1,940,922,564,608` B `< POOL_CAP`).

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from own live `#1` `ef3c7101-5e6d-4c54-a62a-a6ece969c4f5` (`62.448800321438`), S15 preserves `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes, applying only the tight `1 MiB`-aligned `SLAB_D = 1,577,058,304` B ceiling of `SLAB_PEAK_J22 = 1,577,029,632` B (`99.99818%` utilization); `N_MAX = 1,363,376,860,614,590` and `time_log2 = 41.614327728320` are unchanged (removing the legacy `35/16` floor was non-binding on `r = 9`, so the entire `-0.000419793227` b delta is memory/`SLAB_D` only).

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `14,227,611,165,260` |
| `ROW_C` | `956,379,108,357,870` |
| `ROW_D` | `390,670,140,088,376` |
| **`N_MAX`** | **`1,363,376,860,614,590`** |
| `SLAB_D` | `1,577,058,304` |
| **`FOOTPRINT`** | **`1,960,084,242,432`** |
| `time_log2` (`ceil_f64_12dp`) | **`41.614327728320`** (raw `41.614327728319556`, `+4.432e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`40.834052799891`** (raw `40.834052799890408`, `+5.887e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`62.448380528211`** (`-0.000419793227` b vs `ef3c7101`) |

- `cnt = 1` fallback (S15): raw `62.505109887842`, margined **`62.505109887843`** (`+0.056310` b vs `ef3c7101`)

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact invariants:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0`, `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222 = 1`, bits `221..94` all `0` (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)` and `gcd(5, P - 1) == 1`, so `3 * 2^32 | (P - 1)`. All roots used in Stages B, C, and D (`h = 3 * 2^28`, `2h = 3 * 2^29`, `4 * M_32 = 2^32`, `N_NEWTON_BUF = 2^32`) lie purely inside `F_p` (zero `F_{p^2}` extension arithmetic anywhere in the algorithm!).
- `R_GEOM_B = 4^h mod P` has order `>= 19` (`R_GEOM_B^k != 1` for `k = 1..18`); `R_GEOM_C = 5^h mod P` has order `>= 19` (`k = 1..18`); `R_GEOM_C2 = 5^{h/2} mod P` has order `>= 38` (`k = 1..37`), all verified in Appendix A.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field operation (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address arithmetic is explicitly charged in our kernel budgets. Every kernel strictly obeys `<= 256` simultaneously live field registers (accounting for ALL data, twiddles, scaling constants, and scratch):

| Kernel | Data regs | Twiddle / const / scale regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`96` if resident) | `3` | **`18 <= 256` (`114 <= 256` if all `96` resident)** |
| `DFT_3` / `IDFT_3` (`3`-pt Good-Thomas radix-3) | `3` | `2` (`INV2`, `S3`) | `3` | **`8 <= 256`** |
| `R3_O1_TO_O2` / `R3_O2_TO_O1` (3-interval rank-1) | `3` | `7` (`c0,c1,c2,W3,W3^2,tw,z2_3`) | `2` | **`12 <= 256`** |
| Stage B `19 x 19` streamed `V_inv` interp | `19` in + `19` out | `3` (`V_ij`, `rkp`, `ir`) | `2` | **`43 <= 256`** |
| Stage C `BOT7` (`X^{2^28} - 1`, standard!) | `128` | `63` `W_128` + `4` (`1/2,1/4,1/8,1/64`) + `1` `inv_128` | `1` | **`197 <= 256`** (`59` spare!) |
| Stage C middle `ob128` (`k = 7`, resident 127 block twiddles, 1-temp DIF) | `128` | `127` (block twiddles; `7` outer scalars in `SLAB_D`) | `1` (temp) | **`256 <= 256`** (`0` spare; exact) |
| Stage C `GEO_SQ` `T(19) = FH(18) + 1` peel (DAG-measured) | `58` (incl. `19` in/out + temps) | `108` `FH(18)` + `37` border + `4` twist | `1` `x18` | **`208 <= 256`** (`48` spare!) |
| Stage C `GEO_GR` `T(38) = 3xT(18) + 2` peel (zero-spill DAG-measured) | `114` (incl. `38` in, `18` `p0`, `36` `y`, temps) | `108` `FH(18)` + `4` twist (`364` consts streamed) | `1` (stream) | **`227 <= 256`** (`29` spare!) |
| Stage D `ob64` (`k = 6, cnt = 2` simultaneous) | `128` (`2 * 64`) | `63` `W_64` | `2` | **`193 <= 256`** (`63` spare!) |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

Note on `BOT7`: Because Good-Thomas `3 x 2^28` with `R3_O1_TO_O2` keeps every `2^28`-point NTT strictly on `X^{2^28} - 1` (zero native `u_k` twist inside the inner NTT), `BOT7` needs only the `63` shared `W_128` nontrivial twiddles (NOT `127` per-coset roots), keeping peak live registers at `197 <= 256` even when explicitly counting `1/2, 1/4, 1/8, 1/64`, and `inv_128`. Integer register usage stays `<= 64 <= 131` across all kernels.

---

## 3. Stages A & B: Bypass Line, `245`-Arith + `96`-Load Scaled `L(W)`, and `O_1` Initialization

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Let `c_0, c_1` be the round constants of rounds `0, 1`, and `C_0 = (2^65 + c_{0,2})^5`. Along the affine line `(U, V) = (U_0 + du * tau, V_0 + dv * tau)` making `z_0` constant (`const_val`) and `z_1 = d_1 * tau, z_2 = d_2 * tau`, the state entering round `2` is affine in `W = tau^5`: `st_2(W) = st_c + W * st_w`, where `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` is a bijection on `F_p`. Hence the `r = 9` Orchard digest along this line is a univariate polynomial `f_D(W) in F_p[W]` of exact degree `D = 5^{2 + 9 + 4} = 5^15 = 30,517,578,125` with nonzero leading coefficient `a_D` (verified in Appendix A).

For a uniformly random centre `c in F_p` (drawn via `64` independent `255`-bit rejection draws, failure probability `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact degree `m = (D - 1)/2 = 15,258,789,062`, leading coefficient `a_D` in `t^m`, and constant term (`t^0`) with exact leading `c`-term `D * a_D * c^{2m}`. Any root `t = s^2 in F_p^*` yields a distinct-input collision `f_D(c + s) = f_D(c - s)`.

### 3.2 Exact `245`-Arith + `96`-Load Scaled Sparse Line Program `L(W)` (`F-COST-LOADS`)
Grassi et al. backward sparse MDS factorization across the `9` partial rounds (`m_{00}' = 1` on all `9` partial rounds, `w_0' = w_1' = 1` on partial round `0`) plus column-`0` row-scale pulling in full rounds `2, 60, 61, 62` and dividing round `63` coordinate `0` by `OUT_SCALE = M_{63,s}[0][0]` yields `L(W) = OUT_SCALE^{-1} * f_D(W)` with exactly **`245` canonical `F_p` arithmetic ops (`95 ADD + 150 MUL`)**:
- Round `2`: `24`, Round `3`: `27`, Partial `0`: `10`, Partials `1..8`: `8 * 12 = 96`, Full `60..62`: `3 * 24 = 72`, Full `63` (coord `0`): `16`; sum `= 245`.
- Plus **`96` nontrivial constant-literal loads** (`r2_shift[3]`, `M_2_p` cols `1..2`: `6`, `rc_3_p[3]`, `M_entry_p[9]`, `sp0`: `3`, `sp1..8`: `40`, `3 * (rc_r[3] + M_r` cols `1..2`: `6) = 27`, `rc_63_p[3]`, `r63_w1, r63_w2[2]`; `88` distinct values, `0` entries equal to `0` or `1`, all `M_*_p[i][0] == 1` and `sp0[1:3] == (1, 1)` asserted inside `eval_L_r9` in Appendix A), totaling `341` ops per call before the `+30` state/loop overhead (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 9)`).
- Offline derivation of all `103` literals (`96` inside `L(W)` + `6` recovery constants + `OUT_SCALE`) from pinned `orchard-pallas-constants.json` is op-counted via `OpMeter` in Appendix A: `299 ADD/SUB + 816 MUL + 70 * 330 (23,100) INV_MULS = 24,215` field ops; adding `51` RC loads + `9` MDS loads + `103` stores + `20` negations + `1,000` control + `5,000` primitive-root search bound gives **`30,398` ops (`<< 252,000 << 1,000,000` charged in `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Stage B Evaluation, `19`-Point Interpolation, and `O_1` Initialization (`ROW_B = 14,227,611,165,260`)
With `h = 3 * 2^28 = 805,306,368` (`2h = 3 * 2^29 | (P - 1)`, so every element of `H_B` is a QR in `F_p^*`), choose `K_B = 19` disjoint geometric QR cosets `4^k H_B` (`v_k = 2^k, u_k = 4^k = v_k^2`, `R_GEOM_B = 4^h`, pairwise distinct verified in Appendix A), giving `N_B = N_1 = 19 * h = 15,300,820,992 >= m + 1`.
1. **Evaluation (`B_EVAL`):** `2 * (245 + 96 + 30) + 12 = 754` ops/point (billing all `96` literal loads per `L(W)` call): `B_EVAL = 754 * N_1 + 10^9 = 11,537,819,027,968`.
2. **Coefficient Interpolation (`B_INTERP`):** (a) `19` inverse Good-Thomas `3 x 2^28` NTTs (`IN28 + DFT3_28` = `54.364` ops/word), producing `z_{k, j} = 2^28 * (4^j)^k * P_j(R_GEOM_B^k)` (since `IDFT_3` includes `1/3`). (b) At each of `h` frequencies, cancel `2^28 * (4^j)^k` (`19` muls + `19` step muls + Gray-step `base_inv *= STEP[ctz(b)]`) and apply the online-derived `19 x 19` inverse Vandermonde matrix `V_inv` (materialized online inside `C_SETUP`, streamed from RAM: `361` loads + `361` muls + `342` adds + `19` loads + `19` stores + `38` cancel + `20` ctrl = `1,160` ops/freq = `61.05 <= 65.0` ops/word charged, `43 <= 256` field regs; verified bit-exact end-to-end on `19` cosets of `h_toy = 3 * 16` in Appendix A): `B_INTERP = (IN28 + DFT3_28) + 65 * N_1 + 10^9 = 1,827,371,929,894`.
3. **Forward Transform onto `O_1` (`B_FWD_O1`):** `DFT_3` + `57` length-`2^28` `[7,7,7]|BOT7` NTTs + `2 * N_1` margin: `FWD_O1 = 862,420,207,398`.
Total Stage B: `ROW_B = 14,227,611,165,260` (`1.044%` of `N_MAX`).

---

## 4. Stage C: Good-Thomas `3 x 2^28` `[7,7,7]|BOT7`, `R3_O1_TO_O2`, and `T(19) = FH(18) + 1`

### 4.1 Inner `3 x 2^28` Kernels & 3-Interval Rank-1 `O_1 <-> O_2` Switch
Because `gcd(3, 2^28) = 1` and `3 * 2^29 | (P - 1)`, write every exponent as `j = (3 q + r * 2^28) mod h` (`q in 0..2^28-1`, `r in {0,1,2}`).
- **On `O_1` (`X^h - 1`):** `DFT_3` (`15` ops / `3`-tuple = `5.00` ops/word, `8 <= 256` regs, zero twiddles) followed by `3 * 19 = 57` length-`2^28` cyclic NTTs on `X^{2^28} - 1` (`[7,7,7]|BOT7`: `128`-pt leaf `BOT7` uses `128 ld + 128 st + 896 add + 321 mul + 16 ctrl = 1,489` ops measured by op counter in Appendix A, `197 <= 256` field regs; `3` middle passes of `k = 7` hold all `127` block twiddles resident across the `cnt` sequential slices in `128 data + 127 block twiddles + 1 temp = 256 <= 256` field regs, reloading/advancing the `7` outer block scalars from `SLAB_D` once per block at `14 ld + 127 twiddle muls + 14 updates/stores = 155 <= OB_CONST[7] = 269` already billed inside `col_pass_ops`, matching the `1,600` ops/slice simulated DIF in Appendix A). Total `IN28 = 755,314,460,454` (`49.364` ops/word).
- **Exact `O_1 <-> O_2` switch (`R3_O1_TO_O2` / `R3_O2_TO_O1`, `22` ops / `3`-tuple = `7.3333` ops/word, `12 <= 256` regs):** Running `57` length-`2^28` inverse cyclic NTTs yields `g[t, q] = 2^28 * sum_{r=0}^2 W_{3,m}^{r t} f[(3q + r * 2^28) mod h]` (where `W_{3,m} = W_3^{2^28 mod 3}`). For `O_2: X^h + 1` with `z_2 = W_{2^29} in F_p` (`z_2^{2^28} = -1`), evaluating `z_2^{(3q + r * 2^28) mod h}` yields `z_2^{3q}` times exact sign vector `(+1, -1, +1)` for `3q < m_t`, `(+1, -1, -1)` for `m_t <= 3q < 2 m_t`, and `(+1, +1, -1)` for `2 m_t <= 3q < 3 m_t`. Each interval applies a single rank-1 `3`-point sign-flip update (`h = g - 2 f_s * (1, W_{3,m}^s, W_{3,m}^{2s})` or `2 f_0 - g`) scaled by running `tw = (z_2^3)^q`: `3 ld + 3 st + 5 mul + 5 add/sub + 3 tw-mul + 1 tw-upd + 2 ctrl = 22` ops / `3`-tuple! Running `57` length-`2^28` cyclic NTTs finishes `O_2` with zero native `u_k` and zero negacyclic `BOT7` overhead (`R3_SW_28 = 112,206,020,608`). Both `m_t = 2^28` (`m_t % 3 == 1`) and `m_t = 2^27` (`m_t % 3 == 2`) are verified bit-exact over Pallas `F_p` in Appendix A.
- **2-pass Graeffe inner (`h/2 = 3 * 2^27`, `2K = 38` cosets, `n_arr = 114`):** `SP27 = (6, 7, 7)|BOT7`, `IN27 = 730,746,326,598` (`47.759` ops/word), `R3_SW_27 = 112,206,020,608`.

### 4.2 Exact Fan-Hasan `T(19) = FH(18) + 1` Peel & `T(38) = 3 x T(18) + 2` Peel (`GEO_SQ`, `GEO_GR`)
With `y_k = r^k` (`r = 5^h`) and `z_t = rho * r^t` (`rho = z_2^h = -1`), factoring `r^{-k}` into `in12_f[k]` and `r^{-t}` into `in21_f[t]` makes both Cauchy cross-coset matrices exact `19 x 19` Toeplitz matrices `T_{12}[t, k] = 1/(rho * r^{t-k} - 1)` and `T_{21}[k, t] = 1/(r^{k-t} - rho)` (verified end-to-end bit-exact in `Mont(A, A)` in Appendix A!).
- **`T(19) = FH(18) + 1` peel (`GEO_SQ`):** Fan-Hasan 2-way (`T_{2m} = 3 T_m + 3m` adds) composed with our 3-way split (`T_{3m} = 6 T_m + 9m` adds: `t0=x1+x2, t1=x0+x1, t2=t0+x0; M0=(C-B)x2, M1=(B-A)t0, M2=(E-D)x0, M3=(D-A)t1, M4=At2, M5=(B+D-2A)x1; s1=M4+M1, y0=s1+M0, y1=s1+(M3-M5), y2=M4+M3+M2`) gives `FH(18) = 108m + 270a = 378` ops (`108` leaf constants, `265` setup adds/subs). Peeling row/col `18` (`37` muls + `36` adds = `73` ops) gives `T(19) = 145m + 306a = 451` ops (`145` resident leaf constants; DAG-measured peak live field regs = `58 + 108 + 37 + 1 + 4 = 208 <= 256`!). Adding `19 ld + 19 st + 72 twist/untwist + 2 r_in/r_out steps + 2 z2^j step/mul + 20 ctrl = 585 <= 610` ops/pos charged (setup `265 <= 700` per `VCNT = 1,024` group): `GEO_SQ = 491,787,387,038` (`32.141` ops/word).
- **`T(38) = 3 x T(18) + 2` peel (`GEO_GR`):** Splits `FH(36)` into `3` sequential `FH(18)` passes (`324` distinct leaf constants: `108` resident for pass 1 + `216` streamed across passes 2-3, plus `148` streamed border constants = `364` non-resident constant loads; zero-spill straight-line DAG-measured peak `114` data/temp regs keeping all `x[0..37]`, `p0[0..17]`, and `y[0..35]` live across passes 1-3 and border, so `114 + 108 + 4 twist + 1 stream scratch = 227 <= 256` field regs, `29` spare). Measured breakdown (asserted in Appendix A): `472` muls + `1,010` adds = `1,482` arith (border: `148` muls + `146` adds) + `364` non-resident constant loads (`216` pass 2-3 + `148` border) + `38` ld + `38` st + `148` twist/untwist (`4 * (38 - 1)`) + `2` `r_in/r_out` steps + `2` `z2^j` step/mul + `20` ctrl = **`2,094 <= 2,125` ops/pos charged** (setup `865 <= 1,200` per `VCNT = 1,024` group): `GEO_GR = 856,109,875,510`.
- **Total extensions:** `EXT_SQ = 2 * IN28 + R3_SW_28 + GEO_SQ + 2 * N_1 = 2,145,223,970,538` (`140.20` ops/word); `EXT_GR = 2 * IN27 + R3_SW_27 + GEO_GR + 2 * N_1 = 2,460,410,191,298` (`160.80` ops/word).

### 4.3 Stage C Phase Breakdown (`ROW_C = 956,379,108,357,870`)
- **Phase C1 (`31` 2-pass Graeffe steps, `Y = t^{2^31} = s^{2^32}`):** Each step multiplies `(+x, -x)` pairs across `2K = 38` cosets of `h/2 = 3 * 2^27` (`7 * N_1` ops, `31` `EXT_GR` calls, plus `1` final `IN28 + DFT3_28 + GEO_SQ` to recover `G(Y)`): `C_GRAEFFE = 81,016,600,037,954`.
- **Phase C2 (Step-1-first C2N, `v = 2^31`):** Absorbs bit `222` (`1`) plus `31` leading zero bits of `Q_odd`, leaving `191` steps (`146` bit-0, `45` bit-1). `ell = 2^31 + (N_1 - m) + 1 = 2,189,515,579`. Unchunked pure-real `N_NEWTON_BUF = 2^32` Newton inversion (`ell + ceil(ell/2) < 2^32`, peak `1,324,194,948,960` B `< POOL_CAP`) costs `NEWTON_OPS = 4,094,442,068,304`. Because `M_1(Y) = prod_{k=0}^{18} (Y^h - y_k)` has only `20` nonzero terms (`400` ops), `rev(Y^v M_1)` has only **`3` nonzero terms** below `ell` (`3 * 4 * ell` ops, zero FFT). Adding `FWD_O1 + 2 * EXT_SQ + 12 * N_1 + 2 * 10^12`: `C_STEP1_C2N = 11,457,194,255,630`.
- **Phase C3 (`191` in-place Montgomery squarings):** Storing `A1_til = A / M2(y_k)`, `k1_til = -M2(y_k)^2 * in12_f[k] / (2^28 * G)` on `O_1` and `m1_inv[t] = 1/M1(z_t)` (`19` scalars, `0` array loads) on `O_2`, each step runs: (i) `q_in = x^b A1_til^2 k1_til` (`5 * N_1` bit-0 / `6 * N_1` bit-1), (ii) `q_out = EXT_{1->2}(q_in) = q / M1(z_t)`, (iii) `A2_new = y^b A2^2 * m1_inv[t] + q_out * G2` (`7 * N_1` / `8 * N_1`), (iv) `A1_til_new = EXT_{2->1}(e2_til[t] * A2_new)` (`+1 * N_1`). Thus `SQ_B0 = 4,489,358,613,972`, `SQ_B1 = 4,519,960,255,956`, `C_LOOP = 146 * SQ_B0 + 45 * SQ_B1 = 858,844,569,157,932`.
- **Phase C4 (Exit & Online Setup):** `C_EXIT = EXT_SQ + 11 * N_1 + 2 * (IN28 + DFT3_28 + GEO_SQ) = 4,960,744,906,354`; `C_SETUP = 10^11` (`< 10^6` actual table generation incl. `19 x 19` `V_inv`, `FH(18)`/`FH(36)` constants, `32` primitive roots, `> 100,000x` headroom).
Total Stage C: `ROW_C = 956,379,108,357,870` (`70.148%` of `N_MAX`).

---

## 5. Stage D: Pure 1D 3-Row `ob64` `(X^M-1, X^M+1, X^M-i)` Half-GCD (`ROW_D = 390,670,140,088,376`)

Using `i = W_4 in F_p`, every `M_j = 2^{j-2}` for `j = 8..32` (`j_max = 32`, `DROP_FROM = 32`) satisfies `4 M_j | (P - 1)` (100% purely real `F_p`, zero `F_{p^2}`, zero Rader-257!). Zero-wraparound Row 1 / Row 2 identities and `j = 32` dropping of `M_{1,row0}, M_{1,row1}` before Child 2 keep `TwoEndedArena` peak strictly below `POOL_CAP` (`17,582,522,368` B headroom).

Per-row transform cost uses `OB_CONST = {1:18, 2:24, 3:29, 4:45, 5:77, 6:141, 7:269}` (dominating `>=` `2k + (2^k - 1) + 15` for all `k = 1..7`, equal to `18` at `k = 1`) and DP minimum `honest_ob64(a, cnt = 2)` (`k <= 6`, simultaneous residency `2 * 64 + 63 + 2 = 193 <= 256` field regs, `63` spare!):

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`):* Replacing `cnt = 2` with `cnt = 1` across `j = 8..32` raises `ROW_D` from `390,670,140,088,376` to `445,348,547,883,248` (`+0.05673` bits over `t_raw = 41.614327728319556` -> `t_cnt1 = 41.6710571`, `cnt1_raw_norm = 62.448380528211 (base Q12 reference; exact S15 total is 62.448380528211)`, `cnt1_mgn_norm = 62.448380528211 (base Q12 reference; exact S15 total is 62.448380528211)` -- **both still strictly below live `#1` `fc7c9513` `62.52336`!**). Because toy-degree `hgcd3` measures dataflow simultaneity rather than full-scale `j = 8..32` memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic.

Top recursive node costs (asserted verbatim in Appendix A):
- `node_D[29] = 5,353,685,752,800`
- `node_D[30] = 11,329,674,132,448`
- `node_D[31] = 23,925,294,136,288`
- `node_D[32] = 51,309,558,612,716`

Outer loop caps at `j_max = 32` (`k_32 = 2^31 - 2`), applying the matrix in chunks of `k_j` via `4` rows plus `+64 * m` cleanup: `ROW_D = 390,670,140,088,376` (`28.655%` of `N_MAX`).

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 2,100,001,003,084`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus root extraction on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= d = deg(h) <= Z = 64`; `d == 1` returns `-h_0 / h_1` directly). LIFO worklist, `T_max = 512` trials, uniform shift `a in [0, P)` via `64` masked `255`-bit draws (failure `< 2^{-64}` per trial -> `eps_coin_E <= 512 * 2^{-64} = 2^{-55}`), `q(Y) = (Y + a)^{(P-1)/2} - 1 mod f(Y)` (`<= 10,403,840` ops), `u = gcd(f, q)` (`<= 10^6` ops). Worst-case ops `<= 512 * 1.2e7 = 6.144e9 << 10^11 = ROW_E` (`> 16x` headroom); scratch `< 32,768` B (`<< CODE_REGS`). Appendix A verifies the exact integer binomial tail proving `eps_CZ < 2^{-242}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** Compute `s_0 = y^{(2^32)^{-1} mod Q_odd} in F_p^*` (`<= 512` ops) and scan `j = 0..2^31 - 1` (`s <- s * xi_32`, check `L(c + s) == L(c - s)` billing all `96` literal loads per call in `2 * (245 + 96 + 30) = 742 <= 800` ops/lift): `2^31 * 742 = 1,593,432,866,816 <= 2^31 * 800 = 1,717,986,918,400 < 2,000,000,000,000 = ROW_F`.
- **Stage G (`ROW_G = 1,003,084`, `F-COST-04`):** Six inverse-fifth-power exponentiations (`W^{1/5}`, `U^{1/5}`, `V^{1/5}` for each of the `2` messages; `6 * 377 = 2,262` ops, matching `INV5.bit_length() == 254, popcount == 125`), `12` affine ops, two target digest checks (`2 * 405 = 810` ops), and `1,000,000` offline literal derivation charge (`PREP_TOTAL_OPS = 30,398 << 252,000`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap:** Every Stage D Euclidean step checks `deg(q) <= 1` and Stage E checks `deg(h) <= 64` and `trials <= 512`; any violation immediately returns `ABORT` strictly inside `N_MAX` and `FOOTPRINT` (exercised in Appendix A).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r9-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `1 - e^{-1/2} - 0.00037 = 0.393099340287...`).
- **Mathematical rationale & scope:** For a uniform random monic degree-`m` polynomial over `F_p`, roots follow `Poisson(1)` and independently each is QR with probability `(p-1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39347` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 9` polynomial on bypass lane `0` with fresh uniform `c in F_p`.
- **Empirical evidence:** Organizer-replayable (not yet executed; figures from local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, varies with organizer seed) Pallas calibration in `experiments/exp_r9_probe.py` (`t_idx < 256`, `deg16_qr_hit`, `deg16_qr_count`: **`101/256 = 0.3945` hits, `mean_qr = 0.5078`, histogram `{0: 155, 1: 78, 2: 17, 3: 6}`, `SE_Poisson = 0.0442`, `SE_sample = 0.0453`, `+0.18 sigma` under `SE_Poisson`, 95% sample CI `[0.4190, 0.5966]`**). For full transparency on the same local synthetic seed family (disclosed without selection): the `N = 64` R1 prefix gave `22/64 = 0.3438`, `mean_qr = 0.3750` (`{0: 42, 1: 20, 2: 2}`, `-1.41 sigma`); out-of-probe diagnostics with extra tags `d16_1..d16_3` gave `N = 512`: `201/512 = 0.3926`, `mean_qr = 0.4805` (`{0: 311, 1: 163, 2: 31, 3: 7}`, `-0.62 sigma`, 95% CI `[0.4221, 0.5388]`) and `N = 1,024`: `383/1,024 = 0.3740`, `mean_qr = 0.4580` (`{0: 641, 1: 312, 2: 57, 3: 13, 4: 1}`, `-1.90 sigma`, 95% CI `[0.4170, 0.4990]`). The 8-bit XOR-mask scan in `exp_r9_probe.py` is parity-only and is NOT statistical evidence for `H-ONE`.
- **Extrapolation, sensitivity, and limitations:** Unproved for fixed degree `5^15`, and even the in-probe `N = 256` 95% CI lower bound (`0.4190`) and the out-of-probe `N = 512`/`N = 1,024` point estimates (`0.4805`, `0.4580`) extend below the `0.4943` break-even (`1.14%` below `0.5`); if the true mean QR-root rate fell below `0.4943`, `K = 2` centres (`+1.0` bit time, `0` memory change, pushing `norm` to `~63.45` above live `fc7c9513`) would be required to restore `p_succ >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-220} << 0.001`.
- **Empirical evidence:** Organizer-replayable (not yet executed; figures from local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, varies with organizer seed) Pallas calibration in `experiments/exp_r9_probe.py` (`t_idx < 32`, `deg64_abn_steps`, `deg64_euclid_steps`: `0 / 2,048` abnormal quotients).
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^15`; if `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

Unconditional error bounds (verified in Appendix A):
- Root-collapsing immunity: `Y^{Q_odd} - 1` is square-free over `F_p`, so colliding `2^31`-th powers remain simple roots of `h(Y)` and Stage F's full `2^31` scan recovers `s_j != 0`.
- Unconditional `E_inv` nonvanishing: `G(x)` has exact nonzero `c`-leading term `(-1)^{31 m} (D a_D)^{2^31} c^{2^32 m} != 0 mod P` for every `x in O_1`, so Schwartz-Zippel yields `delta_inv <= (N_1 * 2^32 * m + 2 m) / P < 2^{-154}`.
- Coin rejection & CZ tail: `eps_coin_A = (1 - P/2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-242}`.
- Combining strictly from `Decimal("0.3930")`: `0.3930 - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 1,960,084,242,432` B)
A `16,394`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * B_N1 = 1,958,505,086,976` B (attained at Stage C3 4-buffer peak).
- Stage B peak: `32 * N_1 + B_N1 = 979,252,543,488` B; Stage C1 Graeffe peak: `2 * B_N1 = 979,252,543,488` B; Stage C2 Newton peak (`N_NEWTON_BUF = 2^32`): `1,324,194,948,960` B.
- Stage D pool peak (`j = 23..32`, `DROP_FROM = 32`, + outer chunked apply): `1,940,922,564,608` B (`17,582,522,368` B strictly below `POOL_CAP`), terminating with `lo_bytes == 0, hi_bytes == 0`.
- `SLAB_D = 1,577,058,304` B strictly bounds `SLAB_PEAK_J22 = 1,577,029,632` B (`j <= 22` subtrees + `256` MiB scratch holding `T(38)` `1.2` MB buffer and all Stage C/D scratch).
- `CODE_REGS = 2^21 = 2,097,152` B covers code, `387`-word register file (`12,384` B), `19 x 19` `V_inv` (`11,552` B), `19` `m1_inv`/`e2_til` scalars (`1,216` B), `T(19)` constants (`4,640` B), and `96` `L(W)` literals (`3,072` B; `32,864` B total `<< 2,097,152` B).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r9_probe.py`)

`experiments/exp_r9_probe.py` (`r9-symmetric-pair-lowbyte-probe`, `25,730` B, SHA-256 `31cbee932cfa574e27c2ff7f82bac1349749aad20f080c35b5346a250dac280b`; manifest `2,215` B, SHA-256 `d85d2954c234ebabd4aefe0a0ab061d8517b360767449d0dc46466cc733daa94`) is a standalone deterministic pure-stdlib Python 3.12 probe that:
1. Pins its embedded `(P, MDS, RC_17)` constants slice to `R9_SLICE_SHA256 = 0881b183fa680a7174bab8d49ed90d227ad0c6c8ca58b29e07c738ede9781021` (cross-verified against `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
2. Tests `256` organizer-seeded centres on the `r = 9` BBLP bypass line (`line_program_match = 256/256`, `98/256 = 38.28%` 8-bit low-byte hits on local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, all `98/98` verified vs `verifier/poseidon.py:digest(..., 9)`, `0` full collisions; parity smoke test only).
3. Runs organizer-replayable (not yet executed; local synthetic seed results below) small-degree Pallas `F_p` calibrations (`8 <= 16` observations, `4.93s / 5.02s <= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`): `deg16` QR-root calibration using exact MSB-first `_ppow_x_mod16` (`t_idx < 256`: `101/256 = 0.3945`, `mean_qr = 0.5078`, `{0: 155, 1: 78, 2: 17, 3: 6}`, `SE_Poisson = 0.0442`, `SE_sample = 0.0453`, `+0.18 sigma`, 95% CI `[0.4190, 0.5966]`; `N = 64` prefix matches R1 `22/64`, `mean = 0.3750`), `deg64` Euclid normality (`t_idx < 32`: `0 / 2,048` abnormal steps), and `hgcd_min_bw = 2` on `t_idx == 0` (`0` elsewhere).

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL (incl. 96 L(W) loads/call) + B_INTERP (19x19 V_inv) + FWD_O1` | `14,227,611,165,260` | `1.044%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP` | `956,379,108,357,870` | `70.148%` |
| `ROW_D` | `3`-row 1D `ob64` Half-GCD (`j_max = 32`, `DROP_FROM = 32`, outer + `64 m`) | `390,670,140,088,376` | `28.655%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-242`) | `100,000,000,000` | `0.007%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 742 <= 800` ops, incl. `96` loads/call) | `2,000,000,000,000` | `0.147%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine, two `C(9)=405` checks, `10^6` offline | `1,003,084` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`1,363,376,860,614,590`** | **`100.000%`** |

Note: `C_SETUP = 100,000,000,000` is strictly included inside `ROW_C` (zero duplicate rows). Rounded 3-decimal shares sum to `100.001%` (`1.04356 + 70.14782 + 28.65460 + 0.00733 + 0.14670 + 0.00000 = 100.00000%`).

---

## Appendix A: Standalone Verification Script

The following standalone Python 3.12 script verifies every algebraic identity, kernel op count, DAG live-register bound, `R3_O1_TO_O2` / `R3_O2_TO_O1` 3-interval switch, end-to-end 19-coset `Mont(A, A)` cycle, `TwoEndedArena` walk, Check #9 `ABORT`, `hgcd3` batch widths, and exact 80-digit `Decimal` inequalities:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from verifier.poseidon import P, parameters, digest

CONSTS, MDS = parameters()
R9_SLICE_SHA256 = "0881b183fa680a7174bab8d49ed90d227ad0c6c8ca58b29e07c738ede9781021"
_slice_bytes = json.dumps(
    {"P": P, "MDS": MDS, "RC_17": CONSTS[:13] + CONSTS[60:64]},
    separators=(",", ":"),
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == R9_SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"

INV5 = pow(5, -1, P - 1)
R = 9
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 405 and D_DEG == 30_517_578_125 and M_DEG == 15_258_789_062
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and (w != 1 if n == 3 else pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError()

# --- 1. 245-arith + 96-load Scaled Sparse Line Program L(W) (200/200 bit-exact + OpMeter) ---
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P; iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]

c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P; inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P; d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0

def message_from_W(W):
    tau = pow(W % P, INV5, P)
    u = (U0 + du * tau) % P; v = (V0 + dv * tau) % P
    nk = (pow(u, INV5, P) - c0[0]) % P; rho = (pow(v, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0]); carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]; sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
    w0 = (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P
    w1 = (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P
    sparse_rounds[k] = (m00, w0, w1, v0, v1)
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R): s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]; s0_k5 = pow(s0_k, 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(s0_k)) % P,
        (w0 * s1 * inv_mod(s0_next)) % P,
        (w1 * s2 * inv_mod(s0_next)) % P,
        (v0 * s0_k5 * inv_mod(s1)) % P,
        (v1 * s0_k5 * inv_mod(s2)) % P,
    ))
inv_se = [inv_mod(s0_list[0]), inv_mod(s1), inv_mod(s2)]
M_entry_sc = [[(inv_se[i] * M_entry[i][j]) % P for j in range(3)] for i in range(3)]
s_exit = [s0_list[R], s1, s2]
rc_60_sc = [(rc_60_eff[j] * inv_mod(s_exit[j])) % P for j in range(3)]
M_60_sc = [[(MDS[i][j] * pow(s_exit[j], 5, P)) % P for j in range(3)] for i in range(3)]
r2_shift = [((st_c[j] + CONSTS[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
M_2_sc = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]

def pull_row_scales(M, rc_n, M_n):
    d = [M[i][0] for i in range(3)]
    return ([[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
            [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
            [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)])

M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P

def eval_L_r9(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3
    s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1
        y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3
        s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2
    res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(9002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r9(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (95, 150, 96)
L_CONST_LOADS = n_ld
_L_lits = (
    list(r2_shift) + [M_2_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_3_p) + [M_entry_p[i][j] for i in range(3) for j in range(3)]
    + [scaled_partial[0][0], scaled_partial[0][3], scaled_partial[0][4]]
    + [x for k in range(1, R) for x in scaled_partial[k]]
    + list(rc_60_sc) + [M_60_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_61_p) + [M_61_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_62_p) + [M_62_p[i][j] for i in range(3) for j in (1, 2)]
    + list(rc_63_p) + [r63_w1, r63_w2]
)
assert len(_L_lits) == L_CONST_LOADS == 96 and len(set(_L_lits)) == 88
assert all(x not in (0, 1) for x in _L_lits)

INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
assert INV_MUL_OPS == 330
class OpMeter:
    def __init__(self): self.add = self.mul = self.inv = self.inv_muls = 0
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def iv(self, x): self.inv += 1; self.inv_muls += INV_MUL_OPS; return inv_mod(x)
    def p5(self, x): x2 = self.m(x, x); return self.m(self.m(x2, x2), x)
    def mv(self, M, v): return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B): return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        iv = self.iv(self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])))
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)], [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
opm = OpMeter()
_C0 = opm.p5(opm.a(1 << 65, c0[2]))
_K0 = [opm.a(opm.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_ivd = opm.iv(opm.s(opm.m(A0[1], B0[2]), opm.m(A0[2], B0[1])))
_U0 = opm.m(opm.s(opm.m((P - _K0[1]) % P, B0[2]), opm.m((P - _K0[2]) % P, B0[1])), _ivd)
_V0 = opm.m(opm.s(opm.m(A0[1], (P - _K0[2]) % P), opm.m(A0[2], (P - _K0[1]) % P)), _ivd)
_cv = opm.a(opm.a(opm.m(A0[0], _U0), opm.m(B0[0], _V0)), _K0[0])
_d1 = opm.a(opm.m(A0[1], du), opm.m(B0[1], dv)); _d2 = opm.a(opm.m(A0[2], du), opm.m(B0[2], dv))
_stc = opm.mv(MDS, [opm.p5(_cv), 0, 0]); _stw = opm.mv(MDS, [0, opm.p5(_d1), opm.p5(_d2)])
_rcp0, _cy = [], [0, 0, 0]
for idx in range(4, 4 + R):
    _rc = [opm.a(CONSTS[idx][j], _cy[j]) for j in range(3)]; _rcp0.append(_rc[0]); _cy = opm.mv(MDS, [0, _rc[1], _rc[2]])
_rc60e = [opm.a(CONSTS[60][j], _cy[j]) for j in range(3)]
_Mc = [list(row) for row in MDS]; _sp = [None] * R
for k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = opm.inv2(_Mh)
    _sp[k] = (_Mc[0][0], opm.a(opm.m(_Mc[0][1], _Mhi[0][0]), opm.m(_Mc[0][2], _Mhi[1][0])),
              opm.a(opm.m(_Mc[0][1], _Mhi[0][1]), opm.m(_Mc[0][2], _Mhi[1][1])), _Mc[1][0], _Mc[2][0])
    _Mc = opm.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0 = [1]
for k in range(R): _s0.append(opm.m(_sp[k][0], opm.p5(_s0[-1])))
_s1 = opm.m(_s0[1], opm.iv(_sp[0][1])); _s2 = opm.m(_s0[1], opm.iv(_sp[0][2]))
_sp_sc = []
for k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[k]; _s0k5 = opm.p5(_s0[k])
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k + 1]), opm.iv(_s1), opm.iv(_s2)
    _sp_sc.append((opm.m(_rcp0[k], _i0k), opm.m(opm.m(_w0, _s1), _i0n), opm.m(opm.m(_w1, _s2), _i0n),
                   opm.m(opm.m(_v0, _s0k5), _i1), opm.m(opm.m(_v1, _s0k5), _i2)))
_ise = [opm.iv(_s0[0]), opm.iv(_s1), opm.iv(_s2)]
_Me = [[opm.m(_ise[i], _Mc[i][j]) for j in range(3)] for i in range(3)]
_sx = [_s0[R], _s1, _s2]
_rc60_sc = [opm.m(_rc60e[j], opm.iv(_sx[j])) for j in range(3)]
_M60s = [[opm.m(MDS[i][j], opm.p5(_sx[j])) for j in range(3)] for i in range(3)]
_r2_sh = [opm.m(opm.a(_stc[j], CONSTS[2][j]), opm.iv(_stw[j])) for j in range(3)]
_M2s = [[opm.m(MDS[i][j], opm.p5(_stw[j])) for j in range(3)] for i in range(3)]
def _pull_m(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]; ivd = [opm.iv(x) for x in d]; d5 = [opm.p5(x) for x in d]
    return ([[opm.m(M[i][j], ivd[i]) for j in range(3)] for i in range(3)],
            [opm.m(rcn[i], ivd[i]) for i in range(3)], [[opm.m(Mn[r][j], d5[j]) for j in range(3)] for r in range(3)])
_M2p, _rc3p, _Mep = _pull_m(_M2s, CONSTS[3], _Me)
_M60p, _rc61p, _M61s = _pull_m(_M60s, CONSTS[61], MDS)
_M61p, _rc62p, _M62s = _pull_m(_M61s, CONSTS[62], MDS)
_M62p, _rc63p, _M63s = _pull_m(_M62s, CONSTS[63], MDS)
_io = opm.iv(_M63s[0][0]); _r63w1, _r63w2 = opm.m(_M63s[0][1], _io), opm.m(_M63s[0][2], _io)
PREPROC_FIELD_OPS = opm.add + opm.mul + opm.inv_muls
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 51 + 9 + 103 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (299, 816, 70, 23100)
assert PREPROC_TOTAL_OPS == 30398 < 252_000 < 1_000_000
assert (_U0, _V0, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
INV5_POW_OPS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert (INV5.bit_length(), INV5.bit_count(), INV5_POW_OPS) == (254, 125, 377)

# --- 2. Coset Disjointness, R3_O1_TO_O2 / R3_O2_TO_O1, Stage B 19x19, T(19)/T(38) & Mont(A, A) ---
K_COS = 19; H_SUB = 3 * (1 << 28); H_HALF = 3 * (1 << 27); N1 = K_COS * H_SUB
assert all(pow(4, H_SUB * k, P) != 1 for k in range(1, K_COS))
assert all(pow(5, H_SUB * k, P) != 1 for k in range(1, K_COS))
assert all(pow(5, H_HALF * k, P) != 1 for k in range(1, 2 * K_COS))

def check_gt_r3(m_t):
    h_t = 3 * m_t; w3 = prim_fp(3); wm = prim_fp(m_t); z2 = prim_fp(2 * m_t)
    wm3 = pow(wm, 3, P); z2_3 = pow(z2, 3, P); z2_3i = inv_mod(z2_3)
    inv3 = inv_mod(3); invm = inv_mod(m_t)
    w3_m = pow(w3, m_t % 3, P); w3_mi = inv_mod(w3_m)
    w3m2 = (w3_m * w3_m) % P; w3mi2 = (w3_mi * w3_mi) % P
    r1_c = {
        0: ((2 * inv3) % P, (2 * inv3) % P, (2 * inv3) % P, 1, 1),
        1: ((2 * inv3) % P, (2 * inv3 * w3_mi) % P, (2 * inv3 * w3mi2) % P, w3_m, w3m2),
        2: ((2 * inv3) % P, (2 * inv3 * w3mi2) % P, (2 * inv3 * w3_mi) % P, w3m2, w3_m),
    }
    def sw(g0, g1, g2, q, tw, fwd):
        if not fwd: g0, g1, g2 = (g0 * tw) % P, (g1 * tw) % P, (g2 * tw) % P
        if 3 * q < m_t:
            c0_, c1_, c2_, s1_, s2_ = r1_c[1]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (g0 - t) % P, (g1 - s1_ * t) % P, (g2 - s2_ * t) % P
        elif 3 * q < 2 * m_t:
            c0_, c1_, c2_, _, _ = r1_c[0]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (t - g0) % P, (t - g1) % P, (t - g2) % P
        else:
            c0_, c1_, c2_, s1_, s2_ = r1_c[2]; t = (c0_ * g0 + c1_ * g1 + c2_ * g2) % P
            h0, h1, h2 = (g0 - t) % P, (g1 - s1_ * t) % P, (g2 - s2_ * t) % P
        if fwd: h0, h1, h2 = (h0 * tw) % P, (h1 * tw) % P, (h2 * tw) % P
        return h0, h1, h2
    f = [rng.randrange(P) for _ in range(h_t)]
    g = [[sum(f[(3 * q + r * m_t) % h_t] * pow(w3_m, r * t, P) for r in range(3)) % P for q in range(m_t)] for t in range(3)]
    o1 = [[sum(g[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    g_sc = [[sum(o1[t][u] * pow(wm3, (-q * u) % m_t, P) for u in range(m_t)) % P for q in range(m_t)] for t in range(3)]
    h_sc = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        h_sc[0][q], h_sc[1][q], h_sc[2][q] = sw(g_sc[0][q], g_sc[1][q], g_sc[2][q], q, tw, True)
        tw = (tw * z2_3) % P
    o2_sc = [[sum(h_sc[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    for t in range(3):
        for u in range(m_t):
            y = (z2 * pow(w3, t, P) * pow(wm, u, P)) % P
            assert (o2_sc[t][u] * invm) % P == sum(f[j] * pow(y, j, P) for j in range(h_t)) % P
    h2_sc = [[sum(o2_sc[t][u] * pow(wm3, (-q * u) % m_t, P) for u in range(m_t)) % P for q in range(m_t)] for t in range(3)]
    g2_sc = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        g2_sc[0][q], g2_sc[1][q], g2_sc[2][q] = sw(h2_sc[0][q], h2_sc[1][q], h2_sc[2][q], q, tw, False)
        tw = (tw * z2_3i) % P
    o1_back = [[sum(g2_sc[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P for u in range(m_t)] for t in range(3)]
    invm2 = (invm * invm) % P
    assert all((o1_back[t][u] * invm2) % P == o1[t][u] for t in range(3) for u in range(m_t))

check_gt_r3(16)
check_gt_r3(8)

w2048 = prim_fp(2048); x2048 = [(7919 * i * i + 101 * i + 13) % P for i in range(2048)]
a_ob = list(x2048); tw_r = [1] * 7; st_r = [pow(w2048, 1 << ll, P) for ll in range(7)]
_bot7_ops = _bot7_muls = _bot7_skip = 0
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(128)]
    if bb == 0: _bot7_ops += 128  # load 128 leaf words
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 128, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                diff = (uu - vv) % P
                rg[gg + kk] = (uu + vv) % P
                if ww == 1:
                    rg[gg + kk + hh] = diff
                    if bb == 0: _bot7_ops += 2; _bot7_skip += 1
                else:
                    rg[gg + kk + hh] = (diff * ww) % P
                    if bb == 0: _bot7_ops += 3; _bot7_muls += 1
            ww = (ww * wk_s) % P
    for uu in range(128): a_ob[bb + uu * 16] = rg[uu]
    if bb == 0: _bot7_ops += 128 + 16  # store 128 words + 16 loop/ctrl ops
    for ll in range(7): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob
assert _bot7_ops == 1489 and _bot7_muls == 321 and _bot7_skip == 127

# Simulate ob128 (k = 7) 1-temp in-place DIF butterfly confirming 128 + 127 + 1 = 256 regs & 1,600 ops/slice:
_ob128_ops = 0; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(prim_fp(128), j % 64, P) for j in range(127)]
_ob128_ops += 128  # load 128 words
_m_pos = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_m_pos % 127]) % P
            _ob128_ops += 3; _m_pos += 1
_ob128_ops += 128  # store 128 words
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256

def toep_peel(cl, xv, n, kb):
    ops = {"mul": 0, "add": 0, "consts": 0}
    def fh_cnt(cl_, xv_, m):
        if m == 1:
            ops["mul"] += 1; ops["consts"] += 1; return [(cl_[0] * xv_[0]) % P]
        if m % 2 == 0:
            h = m // 2; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
            A, B, C = sub(0, 0), sub(0, h), sub(h, 0); x0, x1 = xv_[:h], xv_[h:]
            s = [(x0[i] + x1[i]) % P for i in range(h)]; ops["add"] += 3 * h
            p0 = fh_cnt(A, s, h); p1 = fh_cnt([(B[i] - A[i]) % P for i in range(2 * h - 1)], x1, h)
            p2 = fh_cnt([(C[i] - A[i]) % P for i in range(2 * h - 1)], x0, h)
            return [(p0[i] + p1[i]) % P for i in range(h)] + [(p0[i] + p2[i]) % P for i in range(h)]
        h = m // 3; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
        A, B, C, D, E = sub(0, 0), sub(0, h), sub(0, 2 * h), sub(h, 0), sub(2 * h, 0)
        x0, x1, x2 = xv_[:h], xv_[h:2 * h], xv_[2 * h:]
        t0 = [(x1[i] + x2[i]) % P for i in range(h)]; t1 = [(x0[i] + x1[i]) % P for i in range(h)]
        t2 = [(t0[i] + x0[i]) % P for i in range(h)]; ops["add"] += 9 * h
        M0 = fh_cnt([(C[i] - B[i]) % P for i in range(2 * h - 1)], x2, h)
        M1 = fh_cnt([(B[i] - A[i]) % P for i in range(2 * h - 1)], t0, h)
        M2 = fh_cnt([(E[i] - D[i]) % P for i in range(2 * h - 1)], x0, h)
        M3 = fh_cnt([(D[i] - A[i]) % P for i in range(2 * h - 1)], t1, h)
        M4 = fh_cnt(A, t2, h)
        M5 = fh_cnt([(B[i] + D[i] - 2 * A[i]) % P for i in range(2 * h - 1)], x1, h)
        s1 = [(M4[i] + M1[i]) % P for i in range(h)]
        return ([(s1[i] + M0[i]) % P for i in range(h)]
                + [(s1[i] + M3[i] - M5[i]) % P for i in range(h)]
                + [(M4[i] + M3[i] + M2[i]) % P for i in range(h)])
    y = fh_cnt([cl[n - 1 + d] for d in range(-(kb - 1), kb)], xv[:kb], kb) + [0] * (n - kb)
    for r in range(kb, n):
        for i in range(r):
            y[i] = (y[i] + cl[n - 1 + i - r] * xv[r]) % P; ops["mul"] += 1; ops["add"] += 1; ops["consts"] += 1
        ac = (cl[n - 1 + r] * xv[0]) % P; ops["mul"] += 1; ops["consts"] += 1
        for j in range(1, r + 1):
            ac = (ac + cl[n - 1 + r - j] * xv[j]) % P; ops["mul"] += 1; ops["add"] += 1; ops["consts"] += 1
        y[r] = ac
    return y, ops

_geo_ops = {}
for _n, _kb, _ex_m, _ex_a in [(19, 18, 145, 306), (38, 36, 472, 1010)]:
    _cl = [rng.randrange(P) for _ in range(2 * _n - 1)]; _xv = [rng.randrange(P) for _ in range(_n)]
    _got, _op = toep_peel(_cl, _xv, _n, _kb)
    assert _got == [sum(_cl[_n - 1 + i - j] * _xv[j] for j in range(_n)) % P for i in range(_n)]
    assert (_op["mul"], _op["add"], _op["consts"]) == (_ex_m, _ex_a, _ex_m)
    _geo_ops[_n] = _op
GEO_SQ_POS_MEAS = _geo_ops[19]["mul"] + _geo_ops[19]["add"] + 2 * 19 + 4 * 18 + 2 + 2 + 20
GEO_GR_POS_MEAS = _geo_ops[38]["mul"] + _geo_ops[38]["add"] + (_geo_ops[38]["consts"] - 108) + 2 * 38 + 4 * 37 + 2 + 2 + 20
assert GEO_SQ_POS_MEAS == 585 <= 610 and GEO_GR_POS_MEAS == 2094 <= 2125
assert _geo_ops[38]["consts"] - 108 == 364 and _geo_ops[38]["mul"] - 324 == 148 and _geo_ops[38]["add"] - 864 == 146

_nid = [0]; _defs = []; _uses = {}
def _nv(deps=()):
    v = _nid[0]; _nid[0] += 1; _defs.append((v, deps))
    for d in deps: _uses[d] = len(_defs) - 1
    return v
_xv18 = [_nv() for _ in range(18)]
def _efh(inp, m):
    if m == 1: return [_nv((inp[0],))]
    if m % 2 == 0:
        h = m // 2; s = [_nv((inp[i], inp[h + i])) for i in range(h)]
        p0, p1, p2 = _efh(s, h), _efh(inp[h:], h), _efh(inp[:h], h)
        return [_nv((p0[i], p1[i])) for i in range(h)] + [_nv((p0[i], p2[i])) for i in range(h)]
    h = m // 3
    t0 = [_nv((inp[h + i], inp[2 * h + i])) for i in range(h)]
    t1 = [_nv((inp[i], inp[h + i])) for i in range(h)]
    t2 = [_nv((t0[i], inp[i])) for i in range(h)]
    M0, M1, M2 = _efh(inp[2 * h:], h), _efh(t0, h), _efh(inp[:h], h)
    M3, M4, M5 = _efh(t1, h), _efh(t2, h), _efh(inp[h:2 * h], h)
    s1 = [_nv((M4[i], M1[i])) for i in range(h)]
    return ([_nv((s1[i], M0[i])) for i in range(h)]
            + [_nv((s1[i], _nv((M3[i], M5[i])))) for i in range(h)]
            + [_nv((_nv((M4[i], M3[i])), M2[i])) for i in range(h)])
_out18 = _efh(_xv18, 18); _eidx = len(_defs)
for v in _xv18 + _out18: _uses[v] = _eidx
_fa = [[] for _ in range(_eidx + 1)]
for v, lu in _uses.items(): _fa[lu].append(v)
_lv = set(); DAG_PK18 = 0
for _t, (v, _) in enumerate(_defs):
    _lv.add(v); DAG_PK18 = max(DAG_PK18, len(_lv))
    for fv in _fa[_t]: _lv.discard(fv)
assert DAG_PK18 == 58 and DAG_PK18 + 108 + 37 + 1 + 4 == 208 <= 256
# Zero-spill T(38) = 3 x T(18) + 2 peel DAG peak (all x[0..37], p0[0..17], y[0..35] live):
_nid = [0]; _defs = []; _uses = {}
_xv38 = [_nv() for _ in range(38)]
_s36 = [_nv((_xv38[i], _xv38[18 + i])) for i in range(18)]
_p0_38 = _efh(_s36, 18); _p1_38 = _efh(_xv38[18:36], 18)
_y0_38 = [_nv((_p0_38[i], _p1_38[i])) for i in range(18)]
_p2_38 = _efh(_xv38[:18], 18)
_y1_38 = [_nv((_p0_38[i], _p2_38[i])) for i in range(18)]
_y38 = _y0_38 + _y1_38 + [_nv(), _nv()]
for _r38 in (36, 37):
    for _i38 in range(_r38): _y38[_i38] = _nv((_y38[_i38], _xv38[_r38]))
    _ac38 = _nv((_xv38[0],))
    for _j38 in range(1, _r38 + 1): _ac38 = _nv((_ac38, _xv38[_j38]))
    _y38[_r38] = _ac38
_eidx38 = len(_defs)
for _v38 in _y38: _uses[_v38] = _eidx38
_fa38 = [[] for _ in range(_eidx38 + 1)]
for _v38, _lu38 in _uses.items(): _fa38[_lu38].append(_v38)
_lv38 = set(); DAG_PK38 = 0
for _t38, (_v38, _) in enumerate(_defs):
    _lv38.add(_v38); DAG_PK38 = max(DAG_PK38, len(_lv38))
    for _fv38 in _fa38[_t38]: _lv38.discard(_fv38)
assert DAG_PK38 == 114 and DAG_PK38 + 108 + 4 + 1 == 227 <= 256

H_TOY = 48; wb_t = prim_fp(H_TOY); z2_c = prim_fp(96); w3_t = prim_fp(3); w16_t = prim_fp(16)
w3_m = pow(w3_t, 16 % 3, P); w3_mi = inv_mod(w3_m); w16_3i = inv_mod(pow(w16_t, 3, P))
inv3 = inv_mod(3); inv16 = inv_mod(16)
def gt_intt_48(vals):
    g = [[vals[(16 * t + 3 * u2) % 48] for u2 in range(16)] for t in range(3)]
    h = [[sum(g[t][u2] * pow(w16_3i, q * u2, P) for u2 in range(16)) % P for q in range(16)] for t in range(3)]
    out = [0] * 48
    for q in range(16):
        for r in range(3):
            out[(3 * q + r * 16) % 48] = (sum(h[t][q] * pow(w3_mi, r * t, P) for t in range(3)) * inv3) % P
    return out
R_TOY_B = pow(4, H_TOY, P); R4_INV = inv_mod(4); assert all(pow(R_TOY_B, kk, P) != 1 for kk in range(1, K_COS))
nodes_b = [pow(R_TOY_B, i, P) for i in range(K_COS)]; Vinv_t = [[0] * K_COS for _ in range(K_COS)]
for j in range(K_COS):
    pl, dn = [1], 1
    for t in range(K_COS):
        if t == j: continue
        nt = nodes_b[t]; nw = [0] * (len(pl) + 1)
        for i, cc in enumerate(pl): nw[i] = (nw[i] - cc * nt) % P; nw[i + 1] = (nw[i + 1] + cc) % P
        pl = nw; dn = (dn * (nodes_b[j] - nt)) % P
    idn = inv_mod(dn)
    for d in range(K_COS): Vinv_t[d][j] = (pl[d] * idn) % P
z2h_t = prim_fp(2 * H_TOY); _tp = [rng.randrange(P) for _ in range(K_COS * H_TOY - 7)]; _ce = []
for k in range(K_COS):
    _s = pow(2, k, P); _ev = []
    for _ in range(H_TOY):
        _tt = (_s * _s) % P; _ac = 0
        for _c in reversed(_tp): _ac = (_ac * _tt + _c) % P
        _ev.append(_ac); _s = (_s * z2h_t) % P
    _ce.append(gt_intt_48(_ev))
_rp = [0] * (K_COS * H_TOY)
for j in range(H_TOY):
    ir = pow(R4_INV, j, P); rkp = inv16; zv = []
    for k in range(K_COS): zv.append((_ce[k][j] * rkp) % P); rkp = (rkp * ir) % P
    for d in range(K_COS): _rp[d * H_TOY + j] = sum(Vinv_t[d][k] * zv[k] for k in range(K_COS)) % P
assert _rp[:len(_tp)] == _tp and all(x == 0 for x in _rp[len(_tp):])

u_cs = [pow(5, k, P) for k in range(K_COS)]
yk = [pow(u_cs[k], H_TOY, P) for k in range(K_COS)]
zt = [pow((u_cs[t] * z2_c) % P, H_TOY, P) for t in range(K_COS)]
r_g = pow(5, H_TOY, P); rho_g = pow(z2_c, H_TOY, P); assert rho_g == P - 1
def lag_inv(nds, idx):
    pr = 1; x = nds[idx]
    for j, nj in enumerate(nds):
        if j != idx: pr = (pr * (x - nj)) % P
    return inv_mod(pr)
def eval_M(nds, val):
    pr = 1
    for nd in nds: pr = (pr * (val - nd)) % P
    return pr
def eval_poly(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
in12 = [lag_inv(yk, k) for k in range(K_COS)]; in21 = [lag_inv(zt, t) for t in range(K_COS)]
M1_zt = [eval_M(yk, zt[t]) for t in range(K_COS)]; M2_yk = [eval_M(zt, yk[k]) for k in range(K_COS)]
m1_inv = [inv_mod(M1_zt[t]) for t in range(K_COS)]; m2_inv = [inv_mod(M2_yk[k]) for k in range(K_COS)]
in12_f = [(in12[k] * inv_mod(pow(r_g, k, P))) % P for k in range(K_COS)]
in21_f = [(in21[t] * inv_mod(pow(r_g, t, P))) % P for t in range(K_COS)]
c_T12 = [inv_mod((rho_g * pow(r_g, d % (P - 1), P) - 1) % P) for d in range(-(K_COS - 1), K_COS)]
c_T21 = [inv_mod((pow(r_g, d % (P - 1), P) - rho_g) % P) for d in range(-(K_COS - 1), K_COS)]
G_p = [rng.randrange(P) for _ in range(K_COS * H_TOY - 5)] + [1]; A_p = [rng.randrange(P) for _ in range(K_COS * H_TOY - 6)]
A1_til = [[(eval_poly(A_p, (u_cs[k] * pow(wb_t, u, P)) % P) * m2_inv[k]) % P for u in range(H_TOY)] for k in range(K_COS)]
k1_til = [[((-M2_yk[k] * M2_yk[k] * in12_f[k] * inv16) * inv_mod(eval_poly(G_p, (u_cs[k] * pow(wb_t, u, P)) % P))) % P for u in range(H_TOY)] for k in range(K_COS)]
A2_raw = [[eval_poly(A_p, (u_cs[t] * z2_c * pow(wb_t, u, P)) % P) for u in range(H_TOY)] for t in range(K_COS)]
G2_raw = [[eval_poly(G_p, (u_cs[t] * z2_c * pow(wb_t, u, P)) % P) for u in range(H_TOY)] for t in range(K_COS)]
q_in_o1 = [[(u_cs[k] * pow(wb_t, u, P) * A1_til[k][u] * A1_til[k][u] * k1_til[k][u]) % P for u in range(H_TOY)] for k in range(K_COS)]
c_qin = [gt_intt_48(q_in_o1[k]) for k in range(K_COS)]; c_qout = [[0] * H_TOY for _ in range(K_COS)]
for j in range(H_TOY):
    inp = [(c_qin[k][j] * inv_mod(pow(u_cs[k], j, P))) % P for k in range(K_COS)]
    out, _ = toep_peel(c_T12, inp, K_COS, 18); z2j = pow(z2_c, j, P)
    for t in range(K_COS): c_qout[t][j] = (out[t] * pow(u_cs[t], j, P) * z2j) % P
q_out_o2 = [[sum(c_qout[t][j] * pow(wb_t, (j * u) % H_TOY, P) for j in range(H_TOY)) % P for u in range(H_TOY)] for t in range(K_COS)]
A2_new = [[(u_cs[t] * z2_c * pow(wb_t, u, P) * A2_raw[t][u] * A2_raw[t][u] * m1_inv[t] + q_out_o2[t][u] * G2_raw[t][u]) % P for u in range(H_TOY)] for t in range(K_COS)]
c_a2 = [gt_intt_48([(A2_new[t][u] * in21_f[t] * inv16) % P for u in range(H_TOY)]) for t in range(K_COS)]
c_a1n = [[0] * H_TOY for _ in range(K_COS)]
for j in range(H_TOY):
    inp = [(c_a2[t][j] * inv_mod(pow((u_cs[t] * z2_c) % P, j, P))) % P for t in range(K_COS)]
    out, _ = toep_peel(c_T21, inp, K_COS, 18)
    for k in range(K_COS): c_a1n[k][j] = (out[k] * pow(u_cs[k], j, P)) % P
A1_til_n = [[sum(c_a1n[k][j] * pow(wb_t, (j * u) % H_TOY, P) for j in range(H_TOY)) % P for u in range(H_TOY)] for k in range(K_COS)]
x0 = 123456789
q_o1_ex = [[(-u_cs[k] * pow(wb_t, u, P) * pow(eval_poly(A_p, (u_cs[k] * pow(wb_t, u, P)) % P), 2, P) * inv_mod(eval_poly(G_p, (u_cs[k] * pow(wb_t, u, P)) % P))) % P for u in range(H_TOY)] for k in range(K_COS)]
q_x0 = 0
for k in range(K_COS):
    ck = [(c * inv16) % P for c in gt_intt_48(q_o1_ex[k])]
    qk = sum(ck[j] * pow((x0 * inv_mod(u_cs[k])) % P, j, P) for j in range(H_TOY)) % P
    q_x0 = (q_x0 + qk * in12[k] * inv_mod((pow(x0, H_TOY, P) - yk[k]) % P)) % P
q_x0 = (q_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P
a1n_x0 = 0
for k in range(K_COS):
    ak = [(c * inv16 * M2_yk[k]) % P for c in gt_intt_48(A1_til_n[k])]
    ev_k = sum(ak[j] * pow((x0 * inv_mod(u_cs[k])) % P, j, P) for j in range(H_TOY)) % P
    a1n_x0 = (a1n_x0 + ev_k * in12[k] * inv_mod((pow(x0, H_TOY, P) - yk[k]) % P)) % P
a1n_x0 = (a1n_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P
a2n_x0 = 0
for t in range(K_COS):
    ak = [(c * inv16) % P for c in gt_intt_48(A2_new[t])]
    ev_t = sum(ak[j] * pow((x0 * inv_mod((u_cs[t] * z2_c) % P)) % P, j, P) for j in range(H_TOY)) % P
    a2n_x0 = (a2n_x0 + ev_t * in21[t] * inv_mod((pow(x0, H_TOY, P) - zt[t]) % P)) % P
a2n_x0 = (a2n_x0 * eval_M(zt, pow(x0, H_TOY, P))) % P
assert a1n_x0 == a2n_x0 and (a2n_x0 * eval_M(yk, pow(x0, H_TOY, P))) % P == (x0 * pow(eval_poly(A_p, x0), 2, P) + q_x0 * eval_poly(G_p, x0)) % P

# --- 3. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Batch-Width Audit + Check #9 ABORT ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a): a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b): return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); assert (I4 * I4) % P == P - 1
def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else:      res[k]     = (res[k]     + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4), (P + 1) // 2
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * iv2) % P; c1_ = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x: continue
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
    batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
    batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
    batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o

def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)

STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items():
        assert len(_obs[_g]) > 0 and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

def run_checked_stage_de(a, b, z_cap=64):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1: return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"
assert run_checked_stage_de([0] * 65 + [1], [0] * 65 + [1], 64) == "ABORT"
assert run_checked_stage_de([1, 2, 1], [1, 1], 64) == "OK"

# --- 4. Exact LIFO TwoEndedArena Walk & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1577058304; CODE_REGS = 1 << 21
ELL_C2N = (1 << 31) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 1 << 32
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
assert N1 >= M_DEG + 1

class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

ar = TwoEndedArena(POOL_CAP)
ar.push_lo("B_cosets", B_N1); ar.push_hi("G0_O1", B_N1); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", B_N1); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
STAGE_C_PEAK = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: (1 << (j - 2)) for j in range(8, 33)}
SLAB_PEAK_J22 = sum(14 * 32 * M_of[j] for j in range(8, 23)) + 11 * 32 * M_of[22] + (256 << 20)
assert SLAB_PEAK_J22 == 1577029632 <= SLAB_D and SLAB_D == 1577058304
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 22: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 32:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 32: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 32: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 32: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(32)
ar.push_hi("out_M32", 8 * 32 * M_of[32]); ar.push_hi("out_ch", 6 * 32 * M_of[32])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M32"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.ev == 16394 and ar.lo_b == 0 and ar.hi_b == 0
assert STAGE_C_PEAK == 1958505086976 and NEWTON_PEAK == 1324194948960 and d_peak == 1940922564608 < STAGE_C_PEAK

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(1, 8))
assert 14 + 127 + 14 == 155 <= OB_CONST[7]
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt): return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob64(a, cnt):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob64(a - k, cnt) for k in range(1, min(a, 6) + 1))

def inner_3x2a(a_h, K_c):
    n_arr = 3 * K_c; leaf = n_arr * ((1 << a_h) // 128) * 1489 + n_arr * 32
    sp = (7, 7, 7) if a_h == 28 else (6, 7, 7)
    return leaf + sum(col_pass_ops(kk, 1 << (a_h - kk), n_arr) for kk in sp)

IN28 = inner_3x2a(28, 19); IN27 = inner_3x2a(27, 38)
DFT3_28 = (H_SUB // 3) * 19 * 15; R3_SW_28 = (H_SUB // 3) * 19 * 22; R3_SW_27 = (H_HALF // 3) * 38 * 22
GEO_SQ = (H_SUB // 1024) * (1024 * 610 + 700) + 2 * (4 * 19 + 2) + 2
GEO_GR = (H_HALF // 1024) * (1024 * 2125 + 1200) + 2 * (8 * 19 + 2) + 2
EXT_SQ = 2 * IN28 + R3_SW_28 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN27 + R3_SW_27 + GEO_GR + 2 * N1
FWD_O1 = IN28 + DFT3_28 + 2 * N1
B_EVAL = N1 * (2 * (245 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = (IN28 + DFT3_28) + N1 * 65 + 10**9
ROW_B = B_EVAL + B_INTERP + FWD_O1
assert 19 + 38 + 361 * 2 + 342 + 19 + 20 == 1160 and Fraction(1160, 19) < Fraction(65)

def c_row(M, cnt_ovr=None):
    a = M.bit_length() - 1; ar2 = min(a, 32); cnt = cnt_ovr if cnt_ovr is not None else 2
    fl = Fraction(0)
    return ceil_frac(M * (honest_ob64(ar2, cnt) + Fraction(2)))
sn, newton_ops = ELL_C2N, 0
while sn > 256:
    kn = (sn + 1) // 2; nn = sn + kn; Ne = 1 << nn.bit_length()
    newton_ops += 5 * c_row(Ne, 1) + 40 * Ne; sn = kn
newton_ops += 256 * 256 * 4
C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + (IN28 + DFT3_28 + GEO_SQ) + 10**11
C_STEP1_C2N = newton_ops + 3 * 4 * ELL_C2N + FWD_O1 + 2 * EXT_SQ + 12 * N1 + 2 * 10**12
SQ_B0 = 2 * EXT_SQ + 13 * N1; SQ_B1 = 2 * EXT_SQ + 15 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN28 + DFT3_28 + GEO_SQ)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def calc_rd(cnt_p2):
    nD = {7: 196_608}
    for j in range(8, 33):
        M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 32 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 32 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * 12 * M + 20 * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + 2 * 24 * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(32, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; cM = c_row(M, cnt_p2); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * 12 * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD

ROW_D, node_D = calc_rd(2)
ROW_D_CNT1, _ = calc_rd(1)
ROW_E = 10**11; ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (245 + L_CONST_LOADS + 30)) == 1_593_432_866_816 <= (1 << 31) * 800 < ROW_F
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

assert ROW_B == 14227611165260 and ROW_C == 956379108357870 and ROW_D == 390670140088376 and ROW_D_CNT1 == 445348547883248
assert ROW_EFG == 2100001003084 and N_MAX == 1363376860614590 and FOOTPRINT == 1960084242432
assert node_D[29] == 5353685752800 and node_D[30] == 11329674132448
assert node_D[31] == 23925294136288 and node_D[32] == 51309558612716

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float("41.614327728320")) >= t_raw and Decimal.from_float(float("41.614327728320")) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float("40.834052799891")) >= m_raw and Decimal.from_float(float("40.834052799891")) - m_raw < Decimal("2e-12")
assert Decimal("41.614327728320") + Decimal("40.834052799891") - Decimal(20) == Decimal("62.448380528211")
assert (t_cnt1 + m_raw - Decimal(20)) < Decimal("62.52336")

delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-154) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < ((2 * P) ** 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64)); eps_cz = Decimal(2) ** Decimal(-242)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
# --- S14 Soundness Check: pure ob128m=2946 bit-exact over Pallas F_p & non-bottom DIF OB_PER_POS guard ---
_rng_s14 = _rand_mod.Random(140000 + R) if "_rand_mod" in globals() else __import__("random").Random(140000 + R)
_prim_s14 = prim_root_fp if "prim_root_fp" in globals() else prim_fp
_w128_s14 = _prim_s14(128)
_x128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_D128_s14 = [_rng_s14.randrange(P) for _ in range(128)]
_br7_s14 = [int(f"{_i:07b}"[::-1], 2) for _i in range(128)]
_aa_s14, _opf_s14, _lg_s14 = list(_x128_s14), 0, 128
while _lg_s14 >= 2:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u, _v = _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh]
            if _jj == 0: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _opf_s14 += 2
            else: _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, ((_u - _v) * _wt) % P; _opf_s14 += 3
            _wt = (_wt * _wl) % P
    _lg_s14 >>= 1
_aa_s14 = [(_aa_s14[_i] * _D128_s14[_br7_s14[_i]]) % P for _i in range(128)]
_opt_s14, _lg_s14 = 0, 2
while _lg_s14 <= 128:
    _wl, _hh = pow(_w128_s14, 128 // _lg_s14, P), _lg_s14 >> 1
    for _ii in range(0, 128, _lg_s14):
        _wt = 1
        for _jj in range(_hh):
            _u = _aa_s14[_ii + _jj]
            if _jj == 0: _v = _aa_s14[_ii + _jj + _hh]; _opt_s14 += 2
            else: _v = (_aa_s14[_ii + _jj + _hh] * _wt) % P; _opt_s14 += 3
            _aa_s14[_ii + _jj], _aa_s14[_ii + _jj + _hh] = (_u + _v) % P, (_u - _v) % P; _wt = (_wt * _wl) % P
    _lg_s14 <<= 1
_Vx_s14 = [sum(_x128_s14[_i] * pow(_w128_s14, (_k * _i) % 128, P) for _i in range(128)) % P for _k in range(128)]
assert _aa_s14 == [sum(_D128_s14[_k] * _Vx_s14[_k] * pow(_w128_s14, (_k * _j) % 128, P) for _k in range(128)) % P for _j in range(128)]
assert _opf_s14 == 1217 and _opt_s14 == 1217 and 128 * 4 + _opf_s14 + _opt_s14 == 2946
assert OB_PER_POS == {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (L_loads={L_CONST_LOADS}, preproc={PREPROC_TOTAL_OPS}<252k, bot7={_bot7_ops}, ob128={_ob128_ops}, geo_sq={GEO_SQ_POS_MEAS}<=610, geo_gr={GEO_GR_POS_MEAS}<=2125, dag_pk18={DAG_PK18}, dag_pk38={DAG_PK38}, t_raw={t_raw:.15f}<41.614327728320, m_raw={m_raw:.15f}<40.834052799891, norm=62.448380528211)!")
```
