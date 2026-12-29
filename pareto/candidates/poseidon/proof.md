# Orchard Poseidon `r = 9` (`poseidon-orchard-r9-prefix-v1`): R5 Wave-11b Hardening (Unfused `q_hat` NTT Update, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts, `Nulltarnig` Probe) and `time_log2 = 41.65050`

**Revision R5 Summary (Wave-11b Hardening + Wave-11d Alignment on Unsubmitted `R4` `9e03efb2`, `0.00000` b Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, verifies bit-exact over Pallas `F_p`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory for the sole active `r = 9` regime: **1D Real** (`j = 8..32`, `26*M + 5`; `1D Herm` and `2D_fp` are N/A because `J_MAX = 32 < 33`, zero `F_{p^2}`). Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_R - 80) * M_j` across ALL `j = 8..32` (`47*M + 395 <= 68*M`; at `M = 64`: `3,403 <= 4,352`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= lump[j]` alone (`64*M`).
2. **`M-1` (`j = 48` N/A; runtime tables itemized in `SLAB_D`):** Because `J_MAX = 32 < 48` (pure power-of-`2` `F_p`, zero `F_{p^2}`, zero `257`/`43` factors), `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB`, `3*43*257` `2.12 MB`, `sc_eff`, `g48`) is **N/A** for `r = 9`. All runtime tables inside the `256` MiB `SLAB_D = 2^31` reservation (`PRIM_ROOTS_32` `1,024` B, `TWIDDLE_BOT7_OB128` `9,088` B, `V_inv` `11,552` B, `m1_inv/e2_til` `1,216` B, `T(19)` constants `4,640` B, `T(38)` constants `15,104` B, `T(38)` scratch buffer `1,245,184` B, `96` `L(W)` literals `3,072` B, Stage E scratch `32,768` B; total `TBL_BYTES_ITEMIZED = 1,323,648` B = `0.49%` of `256` MiB) are explicitly itemized and asserted inside Appendix A.
3. **`m-1` (`1D M1r2_t = 4*BM` push/pop on `hi` in `TwoEndedArena` for all `j <= 32`):** Pushes/pops `j{j}_M1r2_t = 4 * BM` on `hi` and adds `+96` B/level to `j{j}_r` (`6*BM + 96` B) across all `j = 23..32` in both `sim_D` and `sim_D_sb` (`t1_live <= 25*BM` for `j < 32` and `<= 21*BM` at `j = 32`; `d_peak = d_peak_sb = 1,940,922,565,472` B = `99.1022%` of `POOL_CAP`, `17,582,521,504` B headroom, `+864` B vs R4; `ar.ev = 18,446`, `ar_sb.ev = 18,418`), and verifies `j = 8..22` via `run_sub_arena()` (`j = 8..18` matching `_sub_pk_ind(18)`) plus closed-form `SUB_PK_M1R2 = 1,207,948,608` B (`+ 256 MiB = 1,476,384,064` B = `68.75%` of `SLAB_D = 2,147,483,648` B; `SLAB_PEAK_J22 + 96*15 = 1,577,031,072` B = `73.44%` of `SLAB_D`).
4. **`M-2` (Live `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards + derived `Schlupfzahli`):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live guards across base-loop, base-exit, recursive pre-CRT3 (after `R1` and `R2`), post-unwrap early-return/main, inline `midQ`, and post-midQ early-return/main, verified by non-vacuous direct unit tests for all four guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`, `aborts_dbo2 == 12`, `aborts_base == 13`, `aborts_dgap == 16`). Quantifies `Schlupfzahli` across all `43` outer windows (`(43, 43, 0, 1)`: `43/43 = 100.0%` tight at `hr = 1` coeff headroom, `0` aliasing) alongside the crossing-quotient `Schwelleschluepfer` caveat.
5. **`MAJOR-A` (`_b7_wc` derived base-case receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update), asserts `_op_dq.mul >= 330 + 10 * _Mdq` inside Check #4e, and itemizes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) in `CODE_REGS` (`387,616` B = `18.48%` shared; `572,192` B = `27.28%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` precision & `Nulltarnig` probe cleanliness:** Hardens `_c_row_pure` to explicitly assert pure power-of-`2` rows, `cnt == 2` (`km == 6` strictly, zero Hermitian rows, zero cross-sibling batching), and `pw_ob >= 3*ar2/2 + 2*ceil(ar2/km)`. Applies Wave-11d prose alignment across all candidate files and omits out-of-scope calibration keys in `experiments/exp_r9_probe.py` (zero `null` inside `observations`).

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r9-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 9` partial rounds `4..12`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(9) = 216 + 21 * 9 = 405` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

Revision R5 is a surgical Wave-11b hardening and Wave-11d prose-alignment pass on unsubmitted `R4` (package `9e03efb22d6510df1ac2f8b80190f190979da13e6457871a280432ee587e5390`, which closed Wave-11 `d >= 2` seams on `R3` `f3042ccea3c5a1db7774f82ecc63694d330884e9b17dd3005bb7f74f8d41c115`, repairing live `r = 9` `R2` `7bea7b8f-12cb-40b3-8598-9156ac3de3f3`, `62.45031`, `package_sha256: 64f15147f39b15bac8b2c838ce42f54a321b51ba177678bc74521604f7899b76`), with **zero score change** (`0.00000 b`): (i) **`B-1`** unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` (`1D Real` `j = 8..32`: `26*M + 5`, `midQ_only = 21*M + 390`, early-return `qmul = 14*M + 14`; `47*M + 395 <= 68*M` across all `j = 8..32`; `1D Herm` and `2D_fp` N/A); (ii) **`M-1`** `j = 48` N/A + all runtime tables itemized (`TBL_BYTES_ITEMIZED = 1,323,648` B `<< 256` MiB in `SLAB_D`); (iii) **`m-1`** `1D M1r2_t = 4*BM` push/pop on `hi` across all `j = 8..32` plus `+96` B/level `j{j}_r` unwrap words (`d_peak = d_peak_sb = 1,940,922,565,472` B = `99.1022%`, `SUB_PK_M1R2 + 256 MiB = 1,476,384,064` B = `68.75%` of `SLAB_D`); (iv) **`M-2`** live `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards across all 4 guard classes + derived `Schlupfzahli = (43, 43, 0, 1)`; (v) **`MAJOR-A`** derived `_b7_wc = 98,208 <= 196,608 = node_D[7]`, `_op_dq.mul >= 330 + 10*_Mdq`, and `330`w Fermat `P - 2` (`10,560` B) in `CODE_REGS` (`387,616` B shared / `572,192` B `2x`-inlined); (vi) **`H-BATCH-2`** hardened `_c_row_pure` (`cnt = 2, k <= 6` pure power-of-`2`); and (vii) **Wave-11d** prose alignment plus `Nulltarnig` omission (`zero null inside observations` in `experiments/exp_r9_probe.py`). All `R4` invariants remain intact (`M_j = M_info[j][0]`, exact `59`-op 3-coeff CRT3 unwrap, `4M + 1` fold, `len(R1q) == M + 1`, Check #4e `deg-1 divmod + coeff Q*R1`, `Schwelleschluepfer` caveat, depth `d = 0..3` tests, explicit 4-row CRT `X^M - {1, -1, i, -i}`, streaming `26*BM_32` at `w = 0`, `M-1`-clean `disc_cnt1 = False`, and unconditional `claim.json` sync). `R5` remains **`-0.03738 b`** strictly below top rival `fc7c9513` (`62.52336`) and **`-0.09085 b`** below accepted `#1` `08df6a6a` (`62.57683`).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r9-prefix-v1` | `r = 9`, `C(9) = 405`, `D = 5^15 = 30,517,578,125`, `m = (D - 1)/2 = 15,258,789,062` |
| Total primitive operations `N_max` | `1,397,390,884,175,462` | Exact integer sum of Stages B, C, D, E, F, G (Appendix A) |
| **`time_log2`** (`log2(N_max / 405)`) | **`41.65050`** | Raw `41.6498790` (`+0.00062 b` upward margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `1,960,654,667,776` B | `POOL_CAP (1,958,505,086,976) + SLAB_D (2,147,483,648) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`40.83548`** | Raw `40.8344726` (`+0.00101 b` upward margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`62.48598`** | `41.65050 + max(0, 40.83548 - 20) = 62.48598` (`+0.03567 b` honest repair vs live `7bea7b8f` `62.45031`; `-0.03738 b` vs rival `fc7c9513` `62.52336`; `-0.09085 b` vs accepted `08df6a6a` `62.57683`) |
| `preprocessing_log2` | `20` | Offline literal derivation `30,398` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-154`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242` |

### Key Structural Advances Over Live Rival `#1` `fc7c9513` (`62.52336`)

1. **Tight `K = 19, h = 3 * 2^28` Multi-Coset Domain (`0.275%` Padding, `-0.07158 b` Memory):** Replacing `fc7c9513`'s `K = 15, h = 2^30` (`N_1 = 16,106,127,360`, `5.55%` padding) with `K = 19` geometric cosets of `h = 3 * 2^28 = 805,306,368` (`3 * 2^32 | P - 1`) cuts `N_1` to **`15,300,820,992` (`1.002755 * (m + 1)`)**, shrinking `POOL_CAP = 4 * 32 * N_1` to `1,958,505,086,976` B (`memory_log2_bytes = 40.83548` vs `40.90706`).
2. **Good-Thomas `3 x 2^28` Inner Transform + 3-Interval Rank-1 `R3_O1_TO_O2` / `R3_O2_TO_O1` + Standard `X^{2^28} - 1` `[7,7,7]|BOT7` (Zero Native `u_k` Risk):** Using `gcd(3, 2^28) = 1`, each coset factors with zero inter-stage twiddles into `3` pure power-of-`2` length-`2^28` transforms (`[7,7,7]|BOT7`, `4` passes total, `197 <= 256` field regs keeping `W_128` + `inv_128` + `1/2, 1/4, 1/8, 1/64` + `1` scratch resident, **zero native `u_k` twiddle regeneration**). `DFT_3` (`16` ops/3-tuple `<= 17.1 = 3 * 5.7`, `ODD_C[3] = 5.7`), `IDFT_3` (`19` ops/3-tuple incl. `3` explicit `1/3` muls), and `R3_O1_TO_O2` / `R3_O2_TO_O1` (`22` ops/3-tuple, `12 <= 256` field regs) are all `_OpC`-metered and verified bit-exact over Pallas `F_p` in Appendix A.
3. **Exact `T(19) = FH(18) + 1` Peel & `T(38) = 3 x T(18) + 2` Peel Fan-Hasan 2/3-Way Toeplitz:** Combining Fan-Hasan 2-way (`3` sub-products) and 3-way (`6` sub-products, derived and verified bit-exact over Pallas in Appendix A) gives `T(18) = 108m + 270a = 378` ops. Adding 1 border row/column yields `T(19) = 145m + 306a = 451` ops (`208 <= 256` field regs measured on the straight-line DAG, `585 <= 610` ops/pos charged). For `2`-pass Graeffe (`2K = 38` cosets of `h/2 = 3 * 2^27`, `[6,7,7]|BOT7`), `T(38) = 3 x T(18) + 2` peel has `324` leaf constants (`108` resident + `216` streamed) plus `148` streamed border constants (`364` non-resident loads), zero-spill DAG-measured peak `114 + 108 + 4 + 1 = 227 <= 256` field regs (`29` spare), and metered total **`2,094 <= 2,125` ops/pos charged** (Appendix A).
4. **Honest Moller Pure-Matrix HGCD (`moller3` with `M_j = M_info[j][0]` + 3-Coeff CRT3 Unwrap + `2row_top`), Explicit 4-Row CRT Outer Loop, Streaming `26*BM_32` Arena, and Full `paired-lanes-v1` Armor:** Explicitly bills all `96` nontrivial constant-literal loads per `L(W)` call (`F-COST-LOADS`) in Stages B and F; bills all `6` inverse-fifth-power exponentiations (`6 * 377 = 2,262` ops, `F-COST-04`) in Stage G; preserves `M-1` cleanliness (`OB_PER_POS[k] == 3*k*2^{k-1} + 2*2^k`, zero `-(2^k - 1)/2^k` discount, `disc_cnt1 = False`); enforces `OB_CONST[k]` (`18` at `k = 1`, dominating `>= 2k + (2^k - 1) + 15` and `4k + (2^k - 1)` for all `k = 1..7`), `_meter_slice_loop(cnt)` (`+1` explicit base-pointer advance op per streamed slice), and `K7_SLICE_EXTRA = 4` ops/slice on `k = 7`; uses **100% pure real `F_p`** `moller3` (passing `M_j = M_info[j][0]` directly, exact `59`-op 3-coeff CRT3 unwrap, `4M + 1` fold, `len(R1q) == M + 1`, inline `pdeg(q) > 1` `ABORT`, Check #4e `deg-1 divmod + coeff Q*R1`) + `2row_top` (with `H-NORMAL` crossing-quotient `Schwelleschluepfer` caveat) + explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`cap = 4*M`, `43` windows, `71` chunks, `min_outer_hr = 5`) with `w = 0` streaming in `26*BM_32` (`95.6140%` of `POOL_CAP`; un-streamed `30*BM_32 = 102.6316%` and `lo`-pinned `38*BM_32 = 116.6667%` asserted to OOM); checks straight-line `CODE_REGS` (`< 2,097,152` B); verifies `16,400`-event pure LIFO `TwoEndedArena` walk; and enforces unconditional `claim.json` sync. Zero `F_{p^2}`, zero `Rader-257`, and zero `j = 0`/`zu` kernels exist in `r = 9`.

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact invariants:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0`, `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222 = 1`, bits `221..94` all `0` (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)` and `gcd(5, P - 1) == 1`, so `3 * 2^32 | (P - 1)`. All roots used in Stages B, C, and D (`h = 3 * 2^28`, `2h = 3 * 2^29`, `4 * M_32 = 2^32`, `N_NEWTON_BUF = 2^32`) lie purely inside `F_p` (zero `F_{p^2}` extension arithmetic anywhere in the algorithm!).
- `R_GEOM_B = 4^h mod P` has order `>= 19` (`R_GEOM_B^k != 1` for `k = 1..18`); `R_GEOM_C = 5^h mod P` has order `>= 19` (`k = 1..18`); `R_GEOM_C2 = 5^{h/2} mod P` has order `>= 38` (`k = 1..37`), all verified in Appendix A.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field operation (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address arithmetic is explicitly charged via `_meter_slice_loop(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`+1` explicit base-pointer advance op per streamed slice). Every kernel strictly obeys `<= 256` simultaneously live field registers:

| Kernel | Data regs | Twiddle / const / scale regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`96` if resident) | `3` | **`18 <= 256` (`114 <= 256` if all `96` resident)** |
| `DFT_3` / `IDFT_3` (`3`-pt Good-Thomas radix-3) | `3` | `2` (`INV2`, `S3`; +`1` `INV3` on `IDFT_3`) | `3` | **`8` / `9 <= 256`** |
| `R3_O1_TO_O2` / `R3_O2_TO_O1` (3-interval rank-1) | `3` | `7` (`c0,c1,c2,W3,W3^2,tw,z2_3`) | `2` | **`12 <= 256`** |
| Stage B `19 x 19` streamed `V_inv` interp | `19` in + `19` out | `3` (`V_ij`, `rkp`, `ir`) | `2` | **`43 <= 256`** |
| Stage C `BOT7` (`X^{2^28} - 1`, standard) | `128` | `63` `W_128` + `4` (`1/2,1/4,1/8,1/64`) + `1` `inv_128` | `1` | **`197 <= 256`** (`59` spare) |
| Stage C middle `ob128` (`k = 7`, resident 127 block twiddles, 1-temp DIF) | `128` | `127` (block twiddles; `7` outer scalars in `SLAB_D`) | `1` (temp) | **`256 <= 256`** (`0` spare; `+4` ops/slice billed) |
| Stage C `GEO_SQ` `T(19) = FH(18) + 1` peel (DAG-measured) | `58` (incl. `19` in/out + temps) | `108` `FH(18)` + `37` border + `4` twist | `1` `x18` | **`208 <= 256`** (`48` spare) |
| Stage C `GEO_GR` `T(38) = 3xT(18) + 2` peel (zero-spill DAG-measured) | `114` (incl. `38` in, `18` `p0`, `36` `y`, temps) | `108` `FH(18)` + `4` twist (`364` consts streamed) | `1` (stream) | **`227 <= 256`** (`29` spare) |
| Stage D `ob64` (`k = 6, cnt = 2` simultaneous) | `128` (`2 * 64`) | `63` `W_64` | `2` | **`193 <= 256`** (`63` spare) |
| Stage D `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback only) | `128` | `127` | `1` | **`256 <= 256`** (`+4` ops/slice billed) |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

Integer register usage stays `<= 64 <= 131` across all kernels. Straight-line `CODE_REGS` byte estimate (`32` B/word, incl. `387`-word register file, `96` `L(W)` literals, `19x19` `V_inv`, `19` `m1_inv`/`e2_til`, `T(19)`/`T(38)` constants, straight-line Fermat `P - 2` `330` words = `10,560` B, and all straight-line kernel bodies) is **`387,616` B** (`18.48%`) shared (**`572,192` B**, `27.28%`, even under `2x` unrolling of `BOT7`/`ob128`/`T(19)`/`T(38)`) `< 2,097,152` B in Appendix A.

---

## 3. Stages A & B: Bypass Line, `245`-Arith + `96`-Load Scaled `L(W)`, and `O_1` Initialization

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Let `c_0, c_1` be the round constants of rounds `0, 1`, and `C_0 = (2^65 + c_{0,2})^5`. Along the affine line `(U, V) = (U_0 + du * tau, V_0 + dv * tau)` making `z_0` constant (`const_val`) and `z_1 = d_1 * tau, z_2 = d_2 * tau`, the state entering round `2` is affine in `W = tau^5`: `st_2(W) = st_c + W * st_w`, where `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` is a bijection on `F_p`. Hence the `r = 9` Orchard digest along this line is a univariate polynomial `f_D(W) in F_p[W]` of exact degree `D = 5^{2 + 9 + 4} = 5^15 = 30,517,578,125` with nonzero leading coefficient `a_D` (verified in Appendix A).

For a uniformly random centre `c in F_p` (drawn via `64` independent `255`-bit rejection draws, failure probability `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact degree `m = (D - 1)/2 = 15,258,789,062`, leading coefficient `a_D` in `t^m`, and constant term (`t^0`) with exact leading `c`-term `D * a_D * c^{2m}`. Any root `t = s^2 in F_p^*` yields a distinct-input collision `f_D(c + s) = f_D(c - s)`.

### 3.2 Exact `245`-Arith + `96`-Load Scaled Sparse Line Program `L(W)` (`F-COST-LOADS`)
Grassi et al. backward sparse MDS factorization across the `9` partial rounds (`m_{00}' = 1` on all `9` partial rounds, `w_0' = w_1' = 1` on partial round `0`) plus column-`0` row-scale pulling in full rounds `2, 60, 61, 62` and dividing round `63` coordinate `0` by `OUT_SCALE = M_{63,s}[0][0]` yields `L(W) = OUT_SCALE^{-1} * f_D(W)` with exactly **`245` canonical `F_p` arithmetic ops (`95 ADD + 150 MUL`)** (`24 + 27 + 10 + 96 + 72 + 16 = 245`) plus **`96` nontrivial constant-literal loads** (`88` distinct values, `0` entries equal to `0` or `1`, all `M_*_p[i][0] == 1` and `sp0[1:3] == (1, 1)` asserted inside `eval_L_r9` in Appendix A), totaling `341` ops per call before the `+30` state/loop overhead (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 9)`).
Offline derivation of all `103` literals from pinned `orchard-pallas-constants.json` is op-counted via `OpMeter` in Appendix A: `299 ADD/SUB + 816 MUL + 70 * 330 (23,100) INV_MULS = 24,215` field ops, total **`30,398` ops (`<< 252,000 << 1,000,000` charged in `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Stage B Evaluation, `19`-Point Interpolation, and `O_1` Initialization (`ROW_B = 14,256,698,663,500`)
With `h = 3 * 2^28 = 805,306,368` (`2h = 3 * 2^29 | (P - 1)`), choose `K_B = 19` disjoint geometric QR cosets `4^k H_B` (`N_B = N_1 = 19 * h = 15,300,820,992 >= m + 1`):
1. **Evaluation (`B_EVAL`):** `2 * (245 + 96 + 30) + 12 = 754` ops/point: `B_EVAL = 754 * N_1 + 10^9 = 11,537,819,027,968`.
2. **Coefficient Interpolation (`B_INTERP`):** `19` inverse Good-Thomas `3 x 2^28` NTTs (`IN28 + IDFT3_28`, billing `_OpC`-metered `IDFT3_VEC = 19` ops/3-tuple incl. `3` explicit `1/3` muls) plus cancel and online-derived `19 x 19` `V_inv` (`1,160` ops/freq = `61.05 <= 65.0` ops/word charged, `43 <= 256` field regs; verified bit-exact end-to-end on `19` cosets of `h_toy = 3 * 16` in Appendix A): `B_INTERP = (IN28 + IDFT3_28) + 65 * N_1 + 10^9 = 1,849,566,089,510`.
3. **Forward Transform onto `O_1` (`B_FWD_O1`):** `DFT_3` (`DFT3_VEC = 16` ops/3-tuple) + `57` length-`2^28` `[7,7,7]|BOT7` NTTs + `2 * N_1` margin: `FWD_O1 = 869,313,546,022`.
Total Stage B: `ROW_B = 14,256,698,663,500` (`1.020%` of `N_MAX`).

---

## 4. Stage C: Good-Thomas `3 x 2^28` `[7,7,7]|BOT7`, `R3_O1_TO_O2`, and `T(19) = FH(18) + 1`

### 4.1 Inner `3 x 2^28` Kernels & 3-Interval Rank-1 `O_1 <-> O_2` Switch
Because `gcd(3, 2^28) = 1` and `3 * 2^29 | (P - 1)`, write every exponent as `j = (3 q + r * 2^28) mod h` (`q in 0..2^28-1`, `r in {0,1,2}`).
- **On `O_1` (`X^h - 1`):** `_OpC`-metered `DFT_3` (`16` ops/3-tuple `<= 17.1 = 3 * 5.7`, `ODD_C[3] = 5.7`, `8 <= 256` regs) / `IDFT_3` (`19` ops/3-tuple incl. `3` `1/3` muls, `9 <= 256` regs) and `57` length-`2^28` cyclic NTTs on `X^{2^28} - 1` (`[7,7,7]|BOT7`: `BOT7` `1,489` ops, `197 <= 256` regs; `3` middle `k = 7` passes with `_meter_slice_loop(57)` `+cnt` and `K7_SLICE_EXTRA = 4` ops/slice billed literally, `256 <= 256` regs, `155 <= OB_CONST[7] = 269`). Total `IN28 = 757,107,525,414` (`49.481497` ops/word).
- **Exact `O_1 <-> O_2` switch (`R3_O1_TO_O2` / `R3_O2_TO_O1`):** `_OpC`-metered at `22` ops/3-tuple (`3 ld + 5 add/sub + 9 mul + 3 st + 2 ctrl`, `12 <= 256` regs), verified bit-exact over Pallas `F_p` for both `m_t = 2^28` (`m_t % 3 == 1`) and `m_t = 2^27` (`m_t % 3 == 2`) in Appendix A (`R3_SW_28 = 112,206,020,608`).
- **2-pass Graeffe inner (`h/2 = 3 * 2^27`, `2K = 38` cosets, `n_arr = 114`):** `SP27 = (6, 7, 7)|BOT7` with `_meter_slice_loop(114)` and `K7_SLICE_EXTRA = 4`, `IN27 = 732,180,778,566` (`47.852385` ops/word), `R3_SW_27 = 112,206,020,608`.

### 4.2 Exact Fan-Hasan `T(19) = FH(18) + 1` Peel & `T(38) = 3 x T(18) + 2` Peel (`GEO_SQ`, `GEO_GR`)
Both Cauchy cross-coset matrices reduce to exact Toeplitz matrices verified end-to-end bit-exact in `Mont(A, A)` in Appendix A:
- `GEO_SQ`: `T(19) = FH(18) + 1` peel (`145m + 306a = 451`, DAG peak `208 <= 256` regs, `585 <= 610` ops/pos charged): `GEO_SQ = 491,787,387,038`.
- `GEO_GR`: `T(38) = 3 x T(18) + 2` peel (`472m + 1,010a + 364` non-resident loads, zero-spill DAG peak `227 <= 256` regs, `2,094 <= 2,125` ops/pos charged): `GEO_GR = 856,109,875,510`.
- **Total extensions:** `EXT_SQ = 2 * IN28 + R3_SW_28 + GEO_SQ + 2 * N_1 = 2,148,810,100,458` (`140.4376` ops/word); `EXT_GR = 2 * IN27 + R3_SW_27 + GEO_GR + 2 * N_1 = 2,463,279,095,234` (`160.9900` ops/word).

### 4.3 Stage C Phase Breakdown (`ROW_C = 957,928,369,188,478`)
- **Phase C1 (`31` 2-pass Graeffe steps):** `C_GRAEFFE = 31 * (7 * N_1 + EXT_GR) + (IN28 + IDFT3_28 + GEO_SQ) + 10^11 = 81,127,730,219,586`.
- **Phase C2 (Step-1-first C2N, `v = 2^31`, `N_NEWTON_BUF = 2^32`):** `NEWTON_OPS = 4,100,631,040,224`, `C_STEP1_C2N = 11,477,448,826,014`.
- **Phase C3 (`191` in-place Montgomery squarings):** `SQ_B0 = 4,496,530,873,812`, `SQ_B1 = 4,527,132,515,796`, `C_LOOP = 146 * SQ_B0 + 45 * SQ_B1 = 860,214,470,787,372`.
- **Phase C4 (Exit & Online Setup):** `C_EXIT = EXT_SQ + 11 * N_1 + 2 * (IN28 + IDFT3_28 + GEO_SQ) = 5,008,719,355,506`; `C_SETUP = 10^11`.
Total Stage C: `ROW_C = 957,928,369,188,478` (`68.551%` of `N_MAX`).

---

## 5. Stage D: Pure 1D Moller Internal 3-Row (`moller3`) / Outer 4-Row CRT `X^M - {1, -1, i, -i}` Half-GCD (`ROW_D = 423,105,815,320,400`)

Using `i = W_4 in F_p`, every `M_j = 2^{j-2}` for `j = 8..32` (`j_max = 32`, `DROP_FROM = 32`) satisfies `4 M_j | (P - 1)` (100% purely real `F_p`, zero `F_{p^2}`, zero `Rader-257`, zero `j = 0`/`zu` kernels).

### 5.1 Moller Pure-Matrix HGCD (`_hgcd3_moller` with `M_j = M_info[j][0]` + Exact 3-Coeff CRT3 Unwrap + `2row_top`), Explicit 4-Row CRT, and Streaming `26*BM_32` Arena
1. **Moller pure-matrix HGCD (`_hgcd3_moller`, `M_j = M_info[j][0]`, `B-1` `q_hat` NTT update, `M-2` live `ABORT` guards, `MAJOR-A` `_b7_wc`):** Internal recursion returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` (eliminating `Apply 2`), passing `j_lvl` explicitly and pinning **`Mr = M_info[j_lvl][0] = 2^{j_lvl - 2}`** directly (never `_pick_Mr_m` `bit_length()` doubling). Full `j = 8..32` `M_info[j]` sizing and divisibility (`4*M_j >= 2^j`, `(P - 1) % (4*M_j) == 0`, `kt_j <= 4*M_{j-1}`) are asserted in Appendix A. Inside `nd[j]`, Apply 1 computes `R1 * (a, b)` for full `(a, b)` of length `<= 4*M + 1` via **`_fold_4m_to_m_3r`** (`30.000*M`, explicitly adding any `a[4*M]` into `r0[0], r1[0], r2[0]` because `X^{4M} == 1` mod `(X^M - 1)(X^M + 1)(X^M - I4)`, `+2` ops/poly = `+4` ops total, vs `_fold3_lin = 18.000*M` for `(a, b)`, dropping `add_r = 8*M` -> net `+4*M` `t1` delta, plus `CRT3 = 26.000*M`) modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i`. At depths `d >= 2` (`n_in = 2^j - 1, 2^j`), normal `deg(q) = 1` HGCD yields `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M` (at most `1` extra word = `32` B; `j{j}_r` reserves `6*BM + 96` B across all `j = 8..32`). Appendix A performs and `_OpC`-meters the **exact 3-coeff CRT3 unwrap** (`_unwrap_crt3_3coeff`, recovering `r0: X^{3M}, X^{3M+1}` and `r1: X^{3M}` via `p_{3M+t} = I4 * (y[t] - p_t) mod p`, reusing cached `R1[0][*][0], a[0], b[0]` and already-loaded `I4`) strictly at **`59` ops/node** (`19 ld + 14 mul + 14 add + 12 st`), with all three nonzero unwrap paths (`c0_top0`, `c0_top1`, `c1_top0`), `a4m_hit`, and `r1q_len_gt_M` (`len(R1q) == M + 1`) verified positive across depth `d = 0, 1, 2, 3` tests (`n_in = 2*k, k, 2^j - 1, 2^j`, `j = 8, 9, 10`). Check #4e `_OpC`-meters **`deg-1 divmod(3M+1, 3M)` + coeff-domain `Q * R1`** (Branch A: `41.094*M` at `M = 64`, `39.535*M` at `M = 86`, `_op_dq.mul >= 330 + 10*_Mdq`, strictly `<= 63.00*M < 64.00*M`), **and (`B-1`, Branch B) the unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`, rows `0, 1`, zero extra arena memory) for the sole active `r = 9` regime: **1D Real** (`j = 8..32`: `26*M + 5`; `1D Herm` and `2D_fp` are N/A since `J_MAX = 32 < 33`, zero `F_{p^2}`). Combined with `midQ_only = 21*M + 390` (`inv_mod = 381`), Appendix A proves `midQ_only + q_hat = 47*M + 395 <= 68*M = lump[j] + (T2_LIN_R - 80)*M` across ALL `j = 8..32` (at `M = 64`: `3,403 <= 4,352`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= 64*M = lump[j]` alone, with exact measured table `{32: (1062, 462, 837), 64: (1734, 910, 1669), 86: (2196, 1218, 2241), 128: (3078, 1806, 3333), 256: (5766, 3598, 6661), 512: (11142, 7182, 13317)}`. Live **`M-2`** `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards run across base-loop, base-exit, recursive depth-1 pre-CRT3 (after `R1` and `R2`), post-unwrap early-return/main, inline `midQ`, and post-midQ early-return/main, verified by non-vacuous direct unit tests for all four guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`, `aborts_dbo2 == 12`, `aborts_base == 13`, `aborts_dgap == 16`). Appendix A also derives **`MAJOR-A`** `_b7_wc = sum((4 + 381 + 1 + 4 + 7*(128 - st)) + 2*(st + 2)*7 for st in range(64)) = 98,208 <= 196,608 = node_D[7]`. All 6 Stage D real linear budgets remain unchanged and `_OpC`-metered (`= 1` fails!): `T1_LIN_R = 108` (`106*M + 64 = 3,456 <= 3,456` at toy `M = 32` and `6,848 <= 6,912` = `107.000*M` at real `M_8 = 64`, `0` score hit), `T2_LIN_R = 84` (metered `80.000`), `RO_FOLD_2R = 36` (metered `24.000`), `RO_FOLD_4R = 76` (metered 1-pass `44.031` and streaming 1-row-at-a-time `72.031`), `OUT_2ROW_TOP_R = 84` (metered 1-pass `72.000` and streaming 1-row-at-a-time `84.000`), and `OUT_LIN_4R_R = 176` (metered 1-pass `156.062` and streaming 1-row-at-a-time `170.062`, including explicit `out_in` copy + zero of `(a_ch, b_ch)`!).
2. **Outer `2row_top` mod `X^{2M} - 1` + Explicit 4-Row CRT `X^M - {1, -1, i, -i}` (`Schwelleschluepfer` & `Schlupfzahli`):** Because `_hgcd3_moller` returns `Ro` only, each outer window first computes `Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` (`2row_top`, charged `4*(cM + cMt) + OUT_2ROW_TOP_R * M`, plus `4*(cM + cMt) + RO_FOLD_2R * M` un-shared when streaming at `w = 0`), then processes chunks `ci = n_ch - 1 .. 0` **top-down** (zero overwrite conflict verified bit-exact on `M = 64, k = 126` partial last chunk in Appendix A) using explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`OUTER_CAP = 4*M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4*M` across all **`43` windows / `71` chunks**, **`min_outer_hr = 5`**; bit-exact verified for real `M = 32`, `len = 123 < 128`), charging full `Ro` pre-transform `4*(cM + 3*cMt) + RO_FOLD_4R * M` and `OUT_LIN_4R_R = 176`. **`H-NORMAL` crossing-quotient (`Schwelleschluepfer`) caveat & `Schlupfzahli`:** `deg(r0_top) <= 2*M - 1` (and `deg(r1_top) <= 2*M - 1`) holds under `H-NORMAL`; an abnormal crossing quotient `deg(q_last) >= 2` would push `deg(r0_end) >= 2*M` and wrap mod `X^{2M} - 1`, so `_hgcd3_moller`'s inline `if check_normal and pdeg(q) > 1: return "ABORT", -1, -1` guard triggers an immediate deterministic `ABORT` before returning `Ro` (failure probability accounted inside `delta_norm = 0.001`). The quantified **`Schlupfzahli`** walk across all `43` outer windows in Appendix A confirms `(43, 43, 0, 1)` (`43/43 = 100.0%` of pure power-of-`2` windows sit tight at `hr = 2*M_j - (k_j + 1) = 1` coeff headroom, `0` aliasing).
3. **Streaming `26*BM_32` Arena at `j = 32` (`w = 0`), `1D M1r2_t` (`m-1`), & Compaction at `w = 1..5`:** Un-streamed 4-row caching on static `2*B_N1` (`2*B_N1 + 30*BM_32 = 2,010,044,694,528` B = **`102.6316%`**) and `lo`-pinned `38*BM_32` (`2,284,922,601,472` B = **`116.6667%`**) both OOM `POOL_CAP` (`1,958,505,086,976` B) and are asserted to exceed `POOL_CAP` in Appendix A. Window `w = 0` (`n_ch = 6`) therefore streams all `4` rows in a **`26*BM_32` arena** (`out_M_coeff = 8*BM_32` strictly on `hi`, `out_in = 4*BM_32`, `out_acc = 8*BM_32`, `out_row = 4*BM_32`, `out_ch_row = 2*BM_32`; **`OUT_PK_W0 = 1,872,605,741,056` B = `95.6140%`**, `85,899,345,920` B headroom), charging full un-shared `2row_top` pre-transform plus full `4*(cM + 3*cMt) + RO_FOLD_4R*M` re-transform on all `6` chunks of `w = 0`. Windows `w = 1..5` (`n_ch = 5, 4, 3, 2, 1`, `deg_w <= deg_{w-1} - k_32 + 1` under `H-NORMAL`) perform strictly downward in-place compaction (`dst = 32*(deg_w + 2) < B_N1`, billing `4*deg_w >= 2*(deg_w + 2)` copy ops), fitting `out_M_ntt = 16*BM_32` on `lo` with `out_M_coeff = 8*BM_32` on `hi` popped after pre-tx (`88.4591%`) and `out_in + out_acc + out_row = 14*BM_32` on `hi` (`w = 1` peak `1,869,915,697,792` B = **`95.4767%`**, `2row_top` reusing rows `0, 1`, chunks streaming 1 row at a time under `OUT_LIN_4R_R = 176`). At `j = 31`, cached `30*BM_31` peaks at `1,494,648,619,008` B (`76.3158%`). Inside both `sim_D` and `sim_D_sb`, `j{j}_M1r2_t = 4*BM` is explicitly pushed/popped on `hi` and `j{j}_r` reserves `6*BM + 96` B across all `j = 23..32` (`t1_live <= 25*BM` for `j < 32`, `<= 21*BM` at `j = 32`; `j = 8..22` verified in `SLAB_D - TBL_BYTES_ITEMIZED` via `run_sub_arena() == _sub_pk_ind(18)` and `SUB_PK_M1R2 = 1,207,948,608` B); single-buffer re-transforms of `M1r0`/`M1r1` plus `M2r0` inside `Mo` stay within `d_peak_sb = d_peak = 1,940,922,565,472` B (`99.1022%` of `POOL_CAP`, `17,582,521,504` B headroom).

### 5.2 `M-1` Cleanliness, `STAGE_D_BATCH_GROUPS`, and `H-BATCH-2` Sensitivity
Per-row transform cost uses `OB_PER_POS[k] == 3*k*2^{k-1} + 2*2^k` (strictly `M-1`-clean, `disc_cnt1 = False`, zero `-(2^k - 1)/2^k` discount), `OB_CONST = {1:18, 2:24, 3:29, 4:45, 5:77, 6:141, 7:269}`, `_meter_slice_loop(cnt)` (`+cnt`), and DP minimum `honest_ob(ar2, cnt, 6)` inside hardened `_c_row_pure` (pure power-of-`2` rows `j = 8..32` only, zero Hermitian rows, zero cross-sibling batching, explicitly asserting `cnt == 2`, `km == 6` strictly, and `pw_ob >= 3*ar2/2 + 2*ceil(ar2/km)`, `193 <= 256` field regs, `63` spare):

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`, exact margin `+0.0016284` b):* (i) With resident-table `k = 7` at `cnt = 1` (`256 <= 256` regs, `K7_SLICE_EXTRA = 4`), `ROW_D_CNT1_K7 = 457,418,333,426,432`, `t_cnt1_k7 = 41.6848760` (`+0.03500 b`), raw `norm = 62.51935`, exact-margined **`62.52098`** (`-0.00238 b` below rival `fc7c9513` `62.52336`). (ii) Restricted to `k <= 6` at `cnt = 1` (`129 <= 256` regs), `ROW_D_CNT1_K6 = 480,188,118,762,592`, `t_cnt1_k6 = 41.7076400` (`+0.05776 b`), raw `norm = 62.54211`, exact-margined **`62.54374`** (`+0.02038 b` above rival `fc7c9513` `62.52336`, `-0.03309 b` below accepted `08df6a6a` `62.57683`). Because toy-degree `hgcd3` measures dataflow simultaneity rather than full-scale `j = 8..32` memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic.

Top recursive node costs (asserted verbatim in Appendix A):
- `node_D[29] = 5,563,820,383,200`
- `node_D[30] = 11,769,136,528,352`
- `node_D[31] = 24,842,336,762,848`
- `node_D[32] = 53,220,349,297,388`

Total Stage D: `ROW_D = 423,105,815,320,400` (`30.278%` of `N_MAX`).

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 2,100,001,003,084`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus root extraction on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= d = deg(h) <= Z = 64`; `d == 1` returns `-h_0 / h_1` directly). LIFO worklist, `T_max = 512` trials, uniform shift `a in [0, P)` via `64` masked `255`-bit draws (`eps_coin_E <= 512 * 2^{-64} = 2^{-55}`), `q(Y) = (Y + a)^{(P-1)/2} - 1 mod f(Y)` (`<= 10,403,840` ops), `u = gcd(f, q)` (`<= 10^6` ops). Worst-case ops `<= 512 * 1.2e7 = 6.144e9 << 10^11 = ROW_E`; scratch `< 32,768` B (`<< CODE_REGS`). Appendix A verifies the exact integer binomial tail proving `eps_CZ < 2^{-242}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** Compute `s_0 = y^{(2^32)^{-1} mod Q_odd} in F_p^*` (`<= 512` ops) and scan `j = 0..2^31 - 1` (`s <- s * xi_32`, check `L(c + s) == L(c - s)` billing all `96` literal loads per call in `2 * (245 + 96 + 30) = 742 <= 800` ops/lift): `2^31 * 742 = 1,593,432,866,816 <= 2^31 * 800 = 1,717,986,918,400 < 2,000,000,000,000 = ROW_F`.
- **Stage G (`ROW_G = 1,003,084`, `F-COST-04`):** Six inverse-fifth-power exponentiations (`6 * 377 = 2,262` ops, matching `INV5.bit_length() == 254, popcount == 125`), `12` affine ops, two target digest checks (`2 * 405 = 810` ops), and `1,000,000` offline literal derivation charge (`PREP_TOTAL_OPS = 30,398 << 252,000`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap, live `d0 - d1 > 1` guards (`M-2`), and `Schwelleschluepfer` / `Schlupfzahli`:** Every Stage D step inside `_hgcd3_moller` returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` and enforces `deg(q) <= 1` and `d0 - d1 <= 1` across all four guard classes (base-loop & base-exit, recursive depth-1 pre-CRT3 after `R1` and `R2`, post-unwrap early-return/main & inline `midQ`, and post-midQ early-return/main), plus Stage E checks `deg(h) <= 64` and `trials <= 512`; any violation immediately returns `ABORT` strictly inside `N_MAX` and `FOOTPRINT`, with non-vacuous direct unit tests for all four guard classes verified in Appendix A (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`, `aborts_dbo2 == 12`, `aborts_base == 13`, `aborts_dgap == 16`). `Schlupfzahli` walk across all `43` pure power-of-`2` outer windows yields `(43, 43, 0, 1)` (`100.0%` tight at `hr = 1`, `0` aliasing).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r9-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `1 - e^{-1/2} - 0.00037 = 0.393099340287...`).
- **Mathematical rationale & scope:** For a uniform random monic degree-`m` polynomial over `F_p`, roots follow `Poisson(1)` and independently each is QR with probability `(p-1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39347` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 9` polynomial on bypass lane `0` with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r9_probe.py` (`r9-symmetric-pair-lowbyte-probe`) embeds a deterministic Pallas `F_p` calibration (`_run_cal`, `t_idx < 256`, observations `deg16_qr_hit` and `deg16_qr_count`; out-of-scope keys omitted per numeric schema with zero `null` inside `observations`; local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, exact counts vary with organizer-supplied seeds): **`101/256 = 0.3945` hits, `mean_qr = 0.5078`, histogram `{0: 155, 1: 78, 2: 17, 3: 6}`, `SE_Poisson = 0.0442`, `SE_sample = 0.0453`, `+0.18 sigma` under `SE_Poisson`, 95% sample CI `[0.4190, 0.5966]`**. On the same local synthetic seed family: the `N = 64` prefix gave `22/64 = 0.3438`, `mean_qr = 0.3750` (`{0: 42, 1: 20, 2: 2}`, `-1.41 sigma`); supplementary diagnostic runs gave `N = 512`: `201/512 = 0.3926`, `mean_qr = 0.4805` (`-0.62 sigma`, CI `[0.4221, 0.5388]`) and `N = 1,024`: `383/1,024 = 0.3740`, `mean_qr = 0.4580` (`-1.90 sigma`, CI `[0.4170, 0.4990]`). The 8-bit XOR-mask scan in `exp_r9_probe.py` is strictly a line-program parity sanity check, separate from the degree-16 calibration.
- **Extrapolation, sensitivity, and limitations:** Unproved for fixed degree `5^15`, and the lower CI bound (`0.4190`) and supplementary diagnostic point estimates (`0.4805`, `0.4580`) extend below the `0.4943` break-even; falling below `0.4943` requires `K = 2` centres (`+1.0` bit time, `0` memory change, pushing `norm` to `~63.49` above live `fc7c9513`).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-220} << 0.001`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r9_probe.py` (`r9-symmetric-pair-lowbyte-probe`) embeds a deterministic Pallas `F_p` calibration (`_run_cal`, `t_idx < 32`, observations `deg64_abn_steps` and `deg64_euclid_steps`; out-of-scope keys omitted on `t_idx >= 32` per numeric schema with zero `null` inside `observations`; local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, exact counts vary with organizer-supplied seeds): `0 / 2,048` abnormal quotients. The 8-bit XOR-mask scan in `exp_r9_probe.py` is strictly a line-program parity sanity check, separate from the degree-64 normality calibration.
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^15`; if `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

Unconditional error bounds (verified in Appendix A):
- Root-collapsing immunity: `Y^{Q_odd} - 1` is square-free over `F_p`, so colliding `2^31`-th powers remain simple roots of `h(Y)` and Stage F's full `2^31` scan recovers `s_j != 0`.
- Unconditional `E_inv` nonvanishing: `delta_inv <= (N_1 * 2^32 * m + 2 m) / P < 2^{-154}`.
- Coin rejection & CZ tail: `eps_coin_A = (1 - P/2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-242}`.
- Combining strictly from `Decimal("0.3930")`: `0.3930 - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 1,960,654,667,776` B)
A `18,446`-event (`ar_sb.ev = 18,418`) physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * B_N1 = 1,958,505,086,976` B (attained at Stage C3 4-buffer peak).
- Stage B peak: `32 * N_1 + B_N1 = 979,252,543,488` B; Stage C1 Graeffe peak: `2 * B_N1 = 979,252,543,488` B; Stage C2 Newton peak (`N_NEWTON_BUF = 2^32`): `1,324,194,948,960` B.
- Stage D pool peak (`j = 23..32`, `DROP_FROM = 32`, `j{j}_r = 6*BM + 96` B incl. `3`-word CRT3 unwrap overflow, `1D M1r2_t = 4*BM` on `hi` across all `j <= 32`, recursive `sim_D` / `sim_D_sb`): **`1,940,922,565,472` B (`99.1022%` of `POOL_CAP`, `17,582,521,504` B headroom)**, terminating with `lo_bytes == 0, hi_bytes == 0`. Outer-loop `w = 0` streaming `26*BM_32` peaks at **`1,872,605,741,056` B (`95.6140%` of `POOL_CAP`, `85,899,345,920` B headroom)**; un-streamed `30*BM_32` (`2,010,044,694,528` B = `102.6316%`) and `lo`-pin `38*BM_32` (`2,284,922,601,472` B = `116.6667%`) are asserted to exceed `POOL_CAP`. Compacted `w = 1..5` peaks at `1,869,915,697,792` B (`95.4767%`), and `j = 31` cached `30*BM_31` peaks at `1,494,648,619,008` B (`76.3158%`).
- `SLAB_D = 2^31 = 2,147,483,648` B strictly bounds both `SLAB_PEAK_J22 + 96*15 = 1,577,031,072` B (`73.44%` of `SLAB_D`; `j <= 22` subtrees + `256` MiB scratch/table reservation) and the LIFO-exact `1D M1r2_t` subtree peak `SUB_PK_M1R2 + 256 MiB = 1,476,384,064` B (`68.75%` of `SLAB_D`; `SUB_PK_M1R2 = 1,207,948,608` B, verified by `run_sub_arena() == _sub_pk_ind(18)` inside `SLAB_D - TBL_BYTES_ITEMIZED`). Inside the `256` MiB reservation, itemized `TBL_BYTES_ITEMIZED` totals `1,323,648` B (`0.49%` of `256` MiB): `32` primitive roots (`1,024` B), `W_128`/`W_64`/`ob128`/R3/BOT7 twiddles (`9,088` B), `19 x 19` `V_inv` (`11,552` B), `19` `m1_inv`/`e2_til` scalars (`1,216` B), `T(19)` constants (`4,640` B), `T(38)` constants (`15,104` B), `T(38)` scratch buffer (`1,245,184` B), `96` `L(W)` literals (`3,072` B), and Stage E scratch (`32,768` B). `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB`, `3*43*257` `2.12 MB`) is N/A (`J_MAX = 32 < 48`).
- `CODE_REGS = 2^21 = 2,097,152` B covers code, `387`-word register file (`12,384` B), `19 x 19` `V_inv` (`11,552` B), `19` `m1_inv`/`e2_til` scalars (`1,216` B), `T(19)` constants (`4,640` B), `96` `L(W)` literals (`3,072` B), and straight-line Fermat `P - 2` (`330` words = `10,560` B); straight-line `CODE_REGS` byte estimate is `387,616` B (`18.48%`) shared / `572,192` B (`27.28%`) `2x`-inlined `< 2,097,152` B verified in Appendix A.

---

## 7. Reproducible Empirical Probe (`experiments/exp_r9_probe.py`)

`experiments/exp_r9_probe.py` (`r9-symmetric-pair-lowbyte-probe`, `26,061` B, SHA-256 `f39d457ff9d72bfa19ea24f044ca682d5504992eb04d2f3c1f6e7eba1092261f`; manifest `2,362` B, SHA-256 `d71a0fb199c6015d983b6d823da5a73357bb0de1517d099eb429e9c91824a0ac`, updated in R5 for `Nulltarnig` omission and Wave-11d docstring alignment) is a standalone deterministic pure-stdlib Python 3.12 probe that:
1. Pins its embedded `(P, MDS, RC_17)` constants slice to `R9_SLICE_SHA256 = 0881b183fa680a7174bab8d49ed90d227ad0c6c8ca58b29e07c738ede9781021` (cross-verified against `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
2. Tests `256` organizer-seeded centres on the `r = 9` BBLP bypass line (`line_program_match = 256/256`, `98/256 = 38.28%` 8-bit low-byte hits on local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, all `98/98` verified vs `verifier/poseidon.py:digest(..., 9)`, `0` full collisions; 8-bit parity sanity check only, separate from the degree-16/64 Pallas calibrations).
3. Runs replay-bound, organizer-executable small-degree Pallas `F_p` calibrations (`<= 5s`, byte-identical across `PYTHONHASHSEED=0` and `1`, output `69,481` B, SHA-256 `6afda1a82988a5bb741f3ae6b51824aff059596d66adeffcbcf4f1fa3beb3509` on local synthetic seed `sha256('hashsmash-public-seed-v1|i')`, omitting out-of-scope keys per numeric schema with zero `null` inside `observations`: `8` keys on `t_idx == 0`, `7` keys on `1 <= t_idx < 32`, `5` keys on `32 <= t_idx < 256`): `deg16` QR-root calibration using exact MSB-first `_ppow_x_mod16` (`t_idx < 256`: `101/256 = 0.3945`, `mean_qr = 0.5078`, `{0: 155, 1: 78, 2: 17, 3: 6}`, `SE_Poisson = 0.0442`, `SE_sample = 0.0453`, `+0.18 sigma`, 95% CI `[0.4190, 0.5966]`; `N = 64` prefix `22/64`, `mean = 0.3750`), `deg64` Euclid normality (`t_idx < 32`: `0 / 2,048` abnormal steps), and `hgcd_min_bw = 2` on `t_idx == 0`.

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL (incl. 96 L(W) loads/call) + B_INTERP (IDFT_3 + 19x19 V_inv) + FWD_O1 (DFT_3)` | `14,256,698,663,500` | `1.020%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP` | `957,928,369,188,478` | `68.551%` |
| `ROW_D` | `moller3` (`M_j=M_info[j][0]`, `59`-op 3-coeff unwrap, `4M+1` fold, Check #4e, `B-1` `q_hat` NTT update, `M-2` live `ABORT` guards, `m-1` `1D M1r2_t`, `MAJOR-A` `_b7_wc`) + `2row_top` + 4-row CRT (`j_max = 32`, `DROP_FROM = 32`, `w = 0` streaming `26*BM_32`, `OUT_LIN_4R_R = 176`) | `423,105,815,320,400` | `30.278%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-242`) | `100,000,000,000` | `0.007%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 742 <= 800` ops, incl. `96` loads/call) | `2,000,000,000,000` | `0.143%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine, two `C(9)=405` checks, `10^6` offline | `1,003,084` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`1,397,390,884,175,462`** | **`100.000%`** |

Note: `C_SETUP = 100,000,000,000` is strictly included inside `ROW_C` (zero duplicate rows).

---

## Appendix A: Standalone Verification Script

The following standalone Python 3.12 script verifies every algebraic identity, kernel op count (`DFT_3`, `IDFT_3`, `R3_SW`, `BOT7`, `ob128`, `T(19)`, `T(38)`), DAG live-register bound, `R3_O1_TO_O2` / `R3_O2_TO_O1` 3-interval switch, end-to-end 19-coset `Mont(A, A)` cycle, `_hgcd3_moller` (`M_j = M_info[j][0]`, zero `bit_length()` doubling, `4M+1` fold, exact `59`-op 3-coeff CRT3 unwrap, `len(R1q) == M+1`, live `M-2` `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards across all 4 guard classes) across explicit depths `d = 0, 1, 2, 3` (`n_in = 2*k, k, 2^j - 1, 2^j`, `j = 8, 9, 10`), Check #4e `deg-1 divmod(3M+1, 3M) + coeff Q*R1` (`_op_dq.mul >= 330 + 10*_Mdq`), `B-1` unfused NTT-domain `q_hat` update (`1D Real` bit-exact + `_OpC`-metered `26*M + 5`, `midQ_only = 21*M + 390`, `qmul = 14*M + 14` across `j = 8..32`), outer `2row_top` + top-down partial-chunk overwrite safety + `Schlupfzahli = (43, 43, 0, 1)`, explicit 4-row CRT `X^M - {1, -1, i, -i}` bit-exact real check, ALL 6 `_OpC`-metered real linear budgets (`= 1` fails), `w = 0` streaming `26*BM_32` + un-streamed `102.6316%` OOM assertions + `w = 1..5` compacted arena + `m-1` `1D M1r2_t` (`sim_D`, `sim_D_sb`, `run_sub_arena() == _sub_pk_ind(18)`), `M-1` `j = 48` N/A & itemized `TBL_BYTES_ITEMIZED` inside `SLAB_D`, `MAJOR-A` `_b7_wc` & `330`w Fermat `P - 2` in `CODE_REGS`, hardened `_c_row_pure` (`cnt = 2, k <= 6`, `disc_cnt1 = False`), `m-1` `_meter_slice_loop` / `ODD_C[3]`, Check #9 `ABORT`, `hgcd3` batch widths, unconditional `claim.json` sync, and exact 80-digit `Decimal` inequalities:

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

def _pow_ops(n):
    return n.bit_length() - 1 + n.bit_count() - 1
INV_MUL_OPS = _pow_ops(P - 2)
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
INV5_POW_OPS = _pow_ops(INV5)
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


# --- 3b. Hardened m-1 _OpC Metering (DFT_3, IDFT_3, R3_SW) & moller3 + 2row_top + 4-row CRT ---
class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.lc_set = set()
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def lc(self, name):
        self.lc_set.add(name); self.ld += 1
    def tot(self):
        return self.add + self.mul + self.ld + self.st + self.ctrl

def _meter_slice_loop(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert _meter_slice_loop(57) == 86 and _meter_slice_loop(114) == 167 and _meter_slice_loop(2) == 13

ODD_C = {3: Fraction(57, 10)}
_W3_M = prim_fp(3); _W3_MI = inv_mod(_W3_M); _INV2_M = (P + 1) // 2
_S3_M = ((_W3_M - _W3_MI) * _INV2_M) % P; _INV3_M = inv_mod(3)
DFT3_VEC = 16; IDFT3_VEC = 19; R3_SW_VEC = 22
for _ in range(8):
    _tv3 = [rng.randrange(P) for _ in range(3)]
    _op3 = _OpC(); _op3.ld += 3
    _t1 = _op3.a(_tv3[1], _tv3[2]); _t2 = _op3.s(_tv3[1], _tv3[2])
    _u3 = _op3.s(_tv3[0], _op3.m(_INV2_M, _t1)); _v3 = _op3.m(_S3_M, _t2)
    _y3 = (_op3.a(_tv3[0], _t1), _op3.a(_u3, _v3), _op3.s(_u3, _v3))
    _op3.st += 3; _op3.ctrl += 2
    assert _y3 == tuple(sum(_tv3[n] * pow(_W3_M, n * kk, P) for n in range(3)) % P for kk in range(3))
    assert (_op3.add, _op3.mul, _op3.ld, _op3.st, _op3.ctrl) == (6, 2, 3, 3, 2)
    assert _op3.tot() <= DFT3_VEC and Fraction(_op3.tot(), 3) < ODD_C[3]
    _opi = _OpC(); _opi.ld += 3
    _t1i = _opi.a(_y3[1], _y3[2]); _t2i = _opi.s(_y3[1], _y3[2])
    _ui = _opi.s(_y3[0], _opi.m(_INV2_M, _t1i)); _vi = _opi.m(_S3_M, _t2i)
    _rc3 = (_opi.m(_opi.a(_y3[0], _t1i), _INV3_M), _opi.m(_opi.s(_ui, _vi), _INV3_M), _opi.m(_opi.a(_ui, _vi), _INV3_M))
    _opi.st += 3; _opi.ctrl += 2
    assert list(_rc3) == _tv3 and _opi.tot() <= IDFT3_VEC
_op_sw = _OpC(); _op_sw.ld += 3
_sw_t = _op_sw.a(_op_sw.a(_op_sw.m(1, 2), _op_sw.m(3, 4)), _op_sw.m(5, 6))
_ = _op_sw.m(_op_sw.s(2, _sw_t), 7); _ = _op_sw.m(_op_sw.s(4, _op_sw.m(8, _sw_t)), 7); _ = _op_sw.m(_op_sw.s(6, _op_sw.m(9, _sw_t)), 7)
_ = _op_sw.m(7, 10); _op_sw.st += 3; _op_sw.ctrl += 2
assert _op_sw.tot() <= R3_SW_VEC

# Pure-matrix Moller HGCD (M_j = M_info[j][0], zero bit_length() doubling, 4M+1 fold, exact 59-op 3-coeff CRT3 unwrap, coeff Q*R1, inline ABORT)
M_info = {j: (1 << (j - 2), "1D_fp", ()) for j in range(8, 33)}
for _jj in range(8, 33):
    _Mj = M_info[_jj][0]; assert 4 * _Mj >= (1 << _jj)
    assert (P - 1) % (4 * _Mj) == 0
    if _jj >= 9:
        _kt_j = (1 << (_jj - 1)) - 2
        assert _kt_j <= 4 * M_info[_jj - 1][0] and (1 << (_jj - 1)) <= 4 * M_info[_jj - 1][0]
_NEG_I4 = (-I4) % P
def _fold_4m_to_m_3r(p, op, Mlen, i4_val):
    # Explicitly handles len(p) == 4*Mlen + 1: X^{4M} == 1 mod (X^M-1)(X^M+1)(X^M-I4) adds p[4*M] into a0 (+2 ops)
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        if kk == 0 and len(p) > 4 * Mlen: op.ld += 1; a0 = op.a(a0, p[4 * Mlen])
        s02 = op.a(a0, a2); d02 = op.s(a0, a2); s13 = op.a(a1, a3); d13 = op.s(a1, a3)
        r0[kk] = op.a(s02, s13); r1[kk] = op.s(s02, s13); r2[kk] = op.a(d02, op.m(i4_val, d13)); op.st += 3
    return r0, r1, r2
def _unwrap_crt3_3coeff(r0_crt, r1_crt, Mlen, p0_0, p0_1, p1_0, op=None):
    # Exact 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-I4) = X^{3M} - I4*X^{2M} - X^M + I4:
    # recovers r0: X^{3M}, X^{3M+1} and r1: X^{3M} via p_{3M+t} = I4*(y[t] - p_t) mod p.
    # Full _OpC metering (cached R1[0][*][0], a[0], b[0]; I4 already in reg from fold): 19 ld + 14 mul + 14 add + 12 st = 59 ops/node.
    r0 = list(r0_crt) + [0] * max(0, 3 * Mlen - len(r0_crt))
    r1 = list(r1_crt) + [0] * max(0, 3 * Mlen - len(r1_crt))
    if op is not None:
        # p0_0 (4 ld, 2 m, 1 a), p0_1 (4 ld, 4 m, 3 a), p1_0 (2 ld, 2 m, 1 a) = 23 ops
        op.ld += 4; _ = op.a(op.m(1, 2), op.m(3, 4))
        op.ld += 4; _ = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
        op.ld += 2; _ = op.a(op.m(9, 2), op.m(10, 4))
        c_list = []
        for buf, idx, pt in ((r0, 0, p0_0), (r0, 1, p0_1), (r1, 0, p1_0)):
            op.ld += 1; cv = op.m(op.s(buf[idx], pt), I4); buf[idx] = pt; op.st += 1
            op.ld += 1; buf[Mlen + idx] = op.s(buf[Mlen + idx], cv); op.st += 1
            op.ld += 1; buf[2 * Mlen + idx] = op.s(buf[2 * Mlen + idx], op.m(I4, cv)); op.st += 1
            op.st += 1; c_list.append(cv)
        c0_0, c0_1, c1_0 = c_list
    else:
        c0_0 = (I4 * (r0[0] - p0_0)) % P
        c0_1 = (I4 * (r0[1] - p0_1)) % P
        c1_0 = (I4 * (r1[0] - p1_0)) % P
        if c0_0:
            r0[0] = p0_0; r0[Mlen] = (r0[Mlen] - c0_0) % P; r0[2 * Mlen] = (r0[2 * Mlen] - I4 * c0_0) % P
        if c0_1:
            r0[1] = p0_1; r0[Mlen + 1] = (r0[Mlen + 1] - c0_1) % P; r0[2 * Mlen + 1] = (r0[2 * Mlen + 1] - I4 * c0_1) % P
        if c1_0:
            r1[0] = p1_0; r1[Mlen] = (r1[Mlen] - c1_0) % P; r1[2 * Mlen] = (r1[2 * Mlen] - I4 * c1_0) % P
    r0 = r0 + [c0_0, c0_1]; r1 = r1 + [c1_0]
    while len(r0) > 1 and r0[-1] == 0: r0.pop()
    while len(r1) > 1 and r1[-1] == 0: r1.pop()
    return r0, r1, c0_0, c0_1, c1_0
def _coeff_divmod_deg1_op(r0, r1, op):
    da, db = len(r0) - 1, len(r1) - 1
    assert da == db + 1
    op.ld += 3; inv_lc = inv_mod(r1[db]); op.mul += 381
    q1 = op.m(r0[da], inv_lc); op.ld += 1
    q0 = op.m(op.s(r0[da - 1], op.m(q1, r1[db - 1])), inv_lc)
    rem = [0] * db; prev_r1 = r1[db - 1]
    for jj in range(db - 1, 0, -1):
        op.ld += 2; r1_jm1 = r1[jj - 1]
        rem[jj] = op.s(op.s(r0[jj], op.m(q1, r1_jm1)), op.m(q0, prev_r1)); op.st += 1; prev_r1 = r1_jm1
    op.ld += 1; rem[0] = op.s(r0[0], op.m(q0, prev_r1)); op.st += 1
    return [q0, q1], rem
def _coeff_qr1_op(R1, q, op):
    nq0, nq1 = op.s(0, q[0]), op.s(0, q[1]); new_r1 = []
    for cc in range(2):
        u, v = R1[0][cc], R1[1][cc]; Lu, Lv = len(u), len(v); Lo = max(Lu, Lv + 1); out = [0] * Lo
        op.ld += 2; prev_v = v[0]; out[0] = op.a(u[0] if Lu > 0 else 0, op.m(nq0, prev_v)); op.st += 1
        for kk in range(1, Lv):
            op.ld += 2; vk = v[kk]
            out[kk] = op.a(op.a(u[kk] if kk < Lu else 0, op.m(nq0, vk)), op.m(nq1, prev_v)); op.st += 1; prev_v = vk
        if Lv < Lu: op.ld += 1
        out[Lv] = op.a(u[Lv] if Lv < Lu else 0, op.m(nq1, prev_v)); op.st += 1
        for kk in range(Lv + 1, Lo): op.ld += 1; out[kk] = u[kk]; op.st += 1
        new_r1.append(out)
    return [R1[1], new_r1]
def _mul3_full(a, b, M):
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    iv2 = (P + 1) // 2; o = [0] * (3 * M)
    for kk in range(M):
        s_ = ((r0[kk] + r1[kk]) * iv2) % P; c1v = ((r0[kk] - r1[kk]) * iv2) % P; d_ = (r2[kk] - I4 * c1v) % P
        o[kk] = ((s_ + d_) * iv2) % P; o[M + kk] = c1v; o[2 * M + kk] = ((s_ - d_) * iv2) % P
    return o

_moller_stats = {
    "max_r0_m_3M": -999, "max_r1_m_3M": -999, "max_r0o_m_2M": -999,
    "c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4m_hit": 0, "r1q_len_gt_M": 0,
    "max_depth": 0, "nodes": 0,
    "aborts_dbo2": 0, "aborts_dgap": 0, "aborts_q": 0, "aborts_base": 0,
    "aborts_base_exit": 0, "aborts_pre_crt3": 0,
    "aborts_post_midq_early": 0, "aborts_post_midq": 0,
}
def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        st["aborts_dgap"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_lvl, st, depth=0, check_normal=True):
    st["nodes"] += 1; st["max_depth"] = max(st["max_depth"], depth)
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or j_lvl <= 7 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            if check_normal and pdeg(r0) - pdeg(r1) > 1:
                st["aborts_base"] += 1; st["aborts_dgap"] += 1
                return "ABORT", -1, -1
            q, rem = pdivmod(r0, r1)
            if check_normal and pdeg(q) > 1:
                st["aborts_q"] += 1; st["aborts_base"] += 1
                return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_e(nq, Rm[1][0])), padd(Rm[0][1], pmul_e(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = pdeg(r0), pdeg(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            st["aborts_base"] += 1; st["aborts_base_exit"] += 1; st["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    Mr = M_info[j_lvl][0]  # STRICT: M_j from schedule, NEVER _pick_Mr_m bit_length() doubling!
    assert Mr == M_info[j_lvl][0] and Mr == (1 << (j_lvl - 2))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1: st["a4m_hit"] += 1
    _fa_f = _fold_4m_to_m_3r(a, _OpC(), Mr, I4)
    assert _fa_f[0] == mulmod(a, [1], Mr, 1) and _fa_f[1] == mulmod(a, [1], Mr, P - 1) and _fa_f[2] == mulmod(a, [1], Mr, I4)
    s1 = max(0, da - kt)
    R1, d0_c1, d1_c1 = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, st, depth + 1, check_normal)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, st):
        return "ABORT", -1, -1
    _r0_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[0][0], a, Mr), _mul3_full(R1[0][1], b, Mr))]
    _r1_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[1][0], a, Mr), _mul3_full(R1[1][1], b, Mr))]
    _p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    _p0_1 = ((R1[0][0][0] * a[1] if len(a) > 1 else 0) + (R1[0][0][1] * a[0] if len(R1[0][0]) > 1 else 0) + (R1[0][1][0] * b[1] if len(b) > 1 else 0) + (R1[0][1][1] * b[0] if len(R1[0][1]) > 1 else 0)) % P
    _p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    r0, r1, _c00, _c01, _c10 = _unwrap_crt3_3coeff(_r0_m3, _r1_m3, Mr, _p0_0, _p0_1, _p1_0)
    if _c00: st["c0_top0"] += 1
    if _c01: st["c0_top1"] += 1
    if _c10: st["c1_top0"] += 1
    r0_ex = padd(pmul_e(R1[0][0], a), pmul_e(R1[0][1], b))
    r1_ex = padd(pmul_e(R1[1][0], a), pmul_e(R1[1][1], b))
    st["max_r0_m_3M"] = max(st["max_r0_m_3M"], pdeg(r0_ex) - 3 * Mr)
    st["max_r1_m_3M"] = max(st["max_r1_m_3M"], pdeg(r1_ex) - 3 * Mr)
    assert r0 == r0_ex and r1 == r1_ex and pdeg(r0_ex) <= 3 * Mr + 1 and pdeg(r1_ex) <= 3 * Mr
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            st["aborts_dgap"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        st["aborts_dgap"] += 1; return "ABORT", -1, -1
    q, rem = pdivmod(r0, r1)
    if check_normal and pdeg(q) > 1:
        st["aborts_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1 = [R1[1], [padd(R1[0][0], pmul_e(nq, R1[1][0])), padd(R1[0][1], pmul_e(nq, R1[1][1]))]]
    if max(len(R1[1][0]), len(R1[1][1])) > Mr: st["r1q_len_gt_M"] += 1
    r0, r1 = r1, rem
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            st["aborts_post_midq_early"] += 1; st["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        st["aborts_post_midq"] += 1; st["aborts_dgap"] += 1
        return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    assert 2 * rd <= 4 * (M_info[j_lvl - 1][0] if j_lvl >= 9 else 32) + 1
    R2, d0_c2, d1_c2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, st, depth + 1, check_normal)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, st):
        return "ABORT", -1, -1
    Ro = [[padd(mul2(R2[ii][0], R1[0][jj], Mr), mul2(R2[ii][1], R1[1][jj], Mr)) for jj in (0, 1)] for ii in (0, 1)]
    assert Ro == [[padd(pmul_e(R2[ii][0], R1[0][jj]), pmul_e(R2[ii][1], R1[1][jj])) for jj in (0, 1)] for ii in (0, 1)]
    return Ro, s2 + d0_c2, s2 + d1_c2

# Explicit depth d=0,1,2,3 Pallas F_p tests: n_in = 2*k, k, 2^j-1, 2^j for j = 8, 9, 10
_n_d2_tests = 0
for _jm, _nins in ((8, (2 * 126, 126, 255, 256)), (9, (2 * 254, 254, 511, 512)), (10, (2 * 510, 510, 1023, 1024))):
    _Mm = M_info[_jm][0]; _km = (1 << (_jm - 1)) - 2
    for _nin in _nins:
        _n_d2_tests += 1
        _am = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bm = [rng.randrange(P) for _ in range(_nin - 1)] + [1]
        _Rom, _d0m, _d1m = _hgcd3_moller(_am, _bm, _nin, _jm, _moller_stats, 0, True)
        assert _Rom != "ABORT"
        _r0ex_m = padd(pmul_e(_Rom[0][0], _am), pmul_e(_Rom[0][1], _bm))
        _r1ex_m = padd(pmul_e(_Rom[1][0], _am), pmul_e(_Rom[1][1], _bm))
        assert _d0m == pdeg(_r0ex_m) and _d1m == pdeg(_r1ex_m)
        assert pdeg(_r1ex_m) <= _nin - (_nin // 2) < pdeg(_r0ex_m)
        if _nin == 2 * _km and _jm in (8, 9):
            _obs_tmp = {kk: [] for kk in STAGE_D_BATCH_MIN}; _obs_tmp["tree_shapes"] = set()
            _Roh, _r0h, _r1h = hgcd3(_am, _bm, _nin, _obs_tmp)
            assert _Rom == _Roh and pdeg(_r0h) <= 2 * _Mm - 1 and pdeg(_r1h) <= 2 * _Mm - 1
            assert padd(mul2(_Rom[0][0], _am, _Mm), mul2(_Rom[0][1], _bm, _Mm)) == _r0h
            assert padd(mul2(_Rom[1][0], _am, _Mm), mul2(_Rom[1][1], _bm, _Mm)) == _r1h
            _moller_stats["max_r0o_m_2M"] = max(_moller_stats["max_r0o_m_2M"], max(len(_r0h), len(_r1h)) - 2 * _Mm)
        _am2 = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bm2 = [rng.randrange(P) for _ in range(_nin - 2)] + [1]
        assert _hgcd3_moller(_am2, _bm2, _nin, _jm, _moller_stats, 0, True) == ("ABORT", -1, -1)
        _moller_stats["aborts_dbo2"] += 1
# Non-vacuous direct unit tests for ALL 4 M-2 d0 - d1 > 1 ABORT guard classes:
# 1) Base-exit d0_b - d1_b > 1 (j_lvl=7, deg=10,9 -> last step leaves d0_b=9, d1_b=7 <= 8)
_r1_be = [rng.randrange(P) for _ in range(9)] + [1]; _rem_be = [rng.randrange(P) for _ in range(7)] + [1]
_a_be = padd(pmul_e([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, _moller_stats, 0, True) == ("ABORT", -1, -1) and _moller_stats["aborts_base_exit"] == 1
# 2) Post-midQ early-return d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+1 -> d1=13, rem=9 <= 9, gap=4)
_r1t_e = [rng.randrange(P) for _ in range(4)] + [1]; _xp_e = padd([1], pmul_e([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = padd(pmul_e([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, _moller_stats, 0, True) == ("ABORT", -1, -1) and _moller_stats["aborts_post_midq_early"] == 1
# 3) Post-midQ d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+(1+X+X^2) -> d1=13, rem=11 > 9, gap=2)
_r1t_p = [rng.randrange(P) for _ in range(4)] + [1]; _xp_p = padd([1, 1, 1], pmul_e([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = padd(pmul_e([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, _moller_stats, 0, True) == ("ABORT", -1, -1) and _moller_stats["aborts_post_midq"] == 1
# 4) Recursive (non-manual) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller (depth-1 return stub)
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([rng.randrange(P) for _ in range(252)] + [1], [rng.randrange(P) for _ in range(251)] + [1], 252, 8, _moller_stats, 0, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _moller_stats["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _moller_stats) is False
assert _moller_stats["max_depth"] >= 3 and _moller_stats["aborts_dbo2"] == _n_d2_tests == 12
assert _moller_stats["aborts_base"] == _n_d2_tests + 1 and _moller_stats["aborts_dgap"] == _n_d2_tests + 4
assert all(_moller_stats[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "a4m_hit", "r1q_len_gt_M"))
assert _moller_stats["max_r0_m_3M"] <= 1 and _moller_stats["max_r1_m_3M"] <= 0 and _moller_stats["max_r0o_m_2M"] <= 0
# Direct synthetic 3-coeff degree-(3*M+1, 3*M) CRT3 unwrap check (all 3 overflow coeffs nonzero)
_Mu = 16
_pu0 = [rng.randrange(P) for _ in range(3 * _Mu)] + [rng.randrange(1, P), rng.randrange(1, P)]
_pu1 = [rng.randrange(P) for _ in range(3 * _Mu)] + [rng.randrange(1, P)]
def _mk_crt3(pp, MM):
    cr = [0] * (3 * MM)
    for ii, cc in enumerate(pp):
        if ii < 3 * MM: cr[ii] = (cr[ii] + cc) % P
        else:
            tt = ii - 3 * MM
            cr[tt] = (cr[tt] - I4 * cc) % P; cr[MM + tt] = (cr[MM + tt] + cc) % P; cr[2 * MM + tt] = (cr[2 * MM + tt] + I4 * cc) % P
    return cr
_ur0, _ur1, _uc00, _uc01, _uc10 = _unwrap_crt3_3coeff(_mk_crt3(_pu0, _Mu), _mk_crt3(_pu1, _Mu), _Mu, _pu0[0], _pu0[1], _pu1[0])
assert _ur0 == _pu0 and _ur1 == _pu1 and _uc00 == _pu0[3 * _Mu] and _uc01 == _pu0[3 * _Mu + 1] and _uc10 == _pu1[3 * _Mu]

# Top-down in-place outer chunk overwrite safety (2row_top + 4-row CRT chunks, partial last chunk)
_Mt, _kt = 64, 126
_Llot = 2 * _kt + 37; _degt = _Llot + 2 * _kt
_at = [rng.randrange(P) for _ in range(_degt)] + [1]
_bt = [rng.randrange(P) for _ in range(_degt - 1)] + [1] + [0]
_Rot, _, _ = _hgcd3_moller(_at[_Llot:], _bt[_Llot:], 2 * _kt, 8, _moller_stats, 0, True)
assert _Rot != "ABORT"
_r0ref = padd(pmul_e(_Rot[0][0], _at), pmul_e(_Rot[0][1], _bt))
_r1ref = padd(pmul_e(_Rot[1][0], _at), pmul_e(_Rot[1][1], _bt))
_Abuf, _Bbuf = list(_at), list(_bt)
_t0t = padd(mul2(_Rot[0][0], _Abuf[_Llot:], _Mt), mul2(_Rot[0][1], _Bbuf[_Llot:], _Mt))
_t1t = padd(mul2(_Rot[1][0], _Abuf[_Llot:], _Mt), mul2(_Rot[1][1], _Bbuf[_Llot:], _Mt))
for _ix in range(_Llot, len(_Abuf)):
    _Abuf[_ix] = _t0t[_ix - _Llot] if (_ix - _Llot) < len(_t0t) else 0
    _Bbuf[_ix] = _t1t[_ix - _Llot] if (_ix - _Llot) < len(_t1t) else 0
_ncht = (_Llot + _kt - 1) // _kt
for _ci in range(_ncht - 1, -1, -1):
    _ss = _ci * _kt; _clen = min(_kt, _Llot - _ss)
    assert _clen > 0 and (_kt + _clen - 1) <= 4 * _Mt
    _ac, _bc = _Abuf[_ss:_ss + _clen], _Bbuf[_ss:_ss + _clen]
    for _ix in range(_ss, _ss + _clen): _Abuf[_ix] = 0; _Bbuf[_ix] = 0
    _p0c = padd(pmul_e(_Rot[0][0], _ac), pmul_e(_Rot[0][1], _bc))
    _p1c = padd(pmul_e(_Rot[1][0], _ac), pmul_e(_Rot[1][1], _bc))
    for _off, _val in enumerate(_p0c):
        if _ss + _off < len(_Abuf): _Abuf[_ss + _off] = (_Abuf[_ss + _off] + _val) % P
        else: assert _val == 0
    for _off, _val in enumerate(_p1c):
        if _ss + _off < len(_Bbuf): _Bbuf[_ss + _off] = (_Bbuf[_ss + _off] + _val) % P
        else: assert _val == 0
assert ptrim(_Abuf) == _r0ref and ptrim(_Bbuf) == _r1ref

# All 6 real Stage D linear budgets _OpC-checked (=1 fails!)
T1_LIN_R = 108
T2_LIN_R = 84
RO_FOLD_2R = 36
RO_FOLD_4R = 76
OUT_2ROW_TOP_R = 84
OUT_LIN_4R_R = 176

def _fold2_2m_op(p, op, Mlen):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); op.st += 2
    return r0, r1
def _fold3_2m_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); r2[kk] = op.a(a0, op.m(i4v, a1)); op.st += 3
    return r0, r1, r2
def _fold2_4m_op(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3); r0[kk] = op.a(e, o); r1[kk] = op.s(e, o); op.st += 2
    return r0, r1
def _fold2_4m_st_op(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); out = []
    for ri in range(2):
        row = [0] * Mlen
        for kk in range(Mlen):
            op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
            row[kk] = op.a(op.a(a0, a2), op.a(a1, a3)) if ri == 0 else op.s(op.a(a0, a2), op.a(a1, a3))
            op.st += 1
        out.append(row)
    return tuple(out)
def _fold3_4m_op(p, op, Mlen, i4v):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3)
        r0[kk] = op.a(e, o); r1[kk] = op.s(e, o)
        r2[kk] = op.a(op.s(a0, a2), op.m(i4v, op.s(a1, a3))); op.st += 3
    return r0, r1, r2
def _fold4_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]; t = op.m(i4v, a1)
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); r2[kk] = op.a(a0, t); r3[kk] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _fold4_st_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); out = []
    for ri in range(4):
        row = [0] * Mlen
        for kk in range(Mlen):
            op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
            if ri == 0: row[kk] = op.a(a0, a1)
            elif ri == 1: row[kk] = op.s(a0, a1)
            elif ri == 2: row[kk] = op.a(a0, op.m(i4v, a1))
            else: row[kk] = op.s(a0, op.m(i4v, a1))
            op.st += 1
        out.append(row)
    return tuple(out)
def _crt4_2p(rows, op, Mlen, neg_i4v):
    outs = []
    for p_i in range(2):
        r0, r1, r2, r3 = rows[0][p_i], rows[1][p_i], rows[2][p_i], rows[3][p_i]; o = [0] * (4 * Mlen)
        for kk in range(Mlen):
            op.ld += 4; e = op.a(r0[kk], r1[kk]); oo = op.s(r0[kk], r1[kk])
            f = op.a(r2[kk], r3[kk]); g = op.m(neg_i4v, op.s(r2[kk], r3[kk]))
            o[kk] = op.a(e, f); o[Mlen + kk] = op.a(oo, g); o[2 * Mlen + kk] = op.s(e, f); o[3 * Mlen + kk] = op.s(oo, g); op.st += 4
        outs.append(o)
    return outs

_Mm_r = 32; _wMr = prim_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
_g0_map = {1: 1, P - 1: prim_fp(2 * _Mm_r), I4: prim_fp(4 * _Mm_r), _NEG_I4: inv_mod(prim_fp(4 * _Mm_r))}
def _fwd_1dr(poly, g):
    g0 = _g0_map[g]; assert pow(g0, _Mm_r, P) == g
    pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s_] * pow(g0, s_, P) % P) * pow(_wMr, (s_ * kk) % _Mm_r, P) for s_ in range(_Mm_r)) % P for kk in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = _g0_map[g]
    return [(sum(spec[kk] * pow(_wMri, (s_ * kk) % _Mm_r, P) for kk in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s_, P) * sc) % P for s_ in range(_Mm_r)]

_rl = random.Random(900312)
_M1_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_op_f32 = _OpC()
_fold3_2m_op([1] * (2 * _Mm_r), _op_f32, _Mm_r, I4); _fold3_2m_op([1] * (2 * _Mm_r), _op_f32, _Mm_r, I4)
_f3_2m_ops = _op_f32.tot()
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_fold_4m_to_m_3r([1] * (4 * _Mm_r), _op_rt1, _Mm_r, I4); _fold_4m_to_m_3r([1] * (4 * _Mm_r), _op_rt1, _Mm_r, I4)
_f3_4m_ops = _op_rt1.tot() - 1
_op_f4m1 = _OpC()
_fold_4m_to_m_3r([1] * (4 * _Mm_r + 1), _op_f4m1, _Mm_r, I4); _fold_4m_to_m_3r([1] * (4 * _Mm_r + 1), _op_f4m1, _Mm_r, I4)
assert _op_f4m1.tot() == 30 * _Mm_r + 4
for _ in range(3 * _Mm_r):
    _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(6, 4)); _op_rt1.st += 2
_crt3_pre = _op_rt1.tot()
for _ in range(2 * _Mm_r):
    _op_rt1.ld += 3; _s = _op_rt1.a(1, 2); _c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(_c1, _c1)
    _d = _op_rt1.s(3, _op_rt1.m(I4, _c1)); _ = _op_rt1.a(_s, _d); _ = _op_rt1.s(_s, _d); _op_rt1.st += 3
_crt3_ops = _op_rt1.tot() - _crt3_pre
# Exact 3-coeff CRT3 unwrap (_OpC-metered strictly at 59 ops/node: 19 ld + 14 mul + 14 add + 12 st)
_op_uw_r = _OpC()
_unwrap_crt3_3coeff([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 4, _op_uw_r)
assert _op_uw_r.tot() == 59 and _op_uw_r.ld == 19 and _op_uw_r.mul == 14 and _op_uw_r.add == 14 and _op_uw_r.st == 12
_t1_r_mol = _op_rt1.tot() + 4 + 8 * _Mm_r + _op_uw_r.tot()
assert _f3_2m_ops == 18 * _Mm_r and _f3_4m_ops == 30 * _Mm_r and _crt3_ops == 26 * _Mm_r
assert _t1_r_mol == 3456 == T1_LIN_R * _Mm_r
assert (106 * 64 + 1 + 4 + _op_uw_r.tot()) == 6848 <= T1_LIN_R * 64
# Check #4e: coeff-domain deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 _OpC check (handles len(R1q) == M+1)
_dmqr_met = {}
for _Mdq in (64, 86):
    _r1dq = [_rl.randrange(P) for _ in range(3 * _Mdq)] + [_rl.randrange(1, P)]
    _qdq_ref = [_rl.randrange(P), _rl.randrange(1, P)]; _remdq_ref = [_rl.randrange(P) for _ in range(3 * _Mdq)]
    _r0dq = pmul_e(_qdq_ref, _r1dq)
    for _ii, _vv in enumerate(_remdq_ref): _r0dq[_ii] = (_r0dq[_ii] + _vv) % P
    _R1dq = [[[_rl.randrange(P) for _ in range(_Mdq)] for _ in range(2)] for _ in range(2)]
    _op_dq = _OpC()
    _qdq_got, _remdq_got = _coeff_divmod_deg1_op(_r0dq, _r1dq, _op_dq)
    _R1dq_got = _coeff_qr1_op(_R1dq, _qdq_got, _op_dq)
    assert _qdq_got == _qdq_ref and _remdq_got == _remdq_ref
    assert len(_R1dq_got[1][0]) == _Mdq + 1 and len(_R1dq_got[1][1]) == _Mdq + 1
    for _cc in range(2):
        _pq = pmul_e([(-_qdq_ref[0]) % P, (-_qdq_ref[1]) % P], _R1dq[1][_cc])
        assert _R1dq_got[1][_cc] == [((_R1dq[0][_cc][_ii] if _ii < len(_R1dq[0][_cc]) else 0) + (_pq[_ii] if _ii < len(_pq) else 0)) % P for _ii in range(max(len(_R1dq[0][_cc]), len(_pq)))]
    assert _op_dq.mul >= 330 + 10 * _Mdq and _op_dq.tot() <= 63 * _Mdq
    _dmqr_met[_Mdq] = round(_op_dq.tot() / _Mdq, 3)

# B-1 (Wave-11b): Unfused in-place NTT-domain q_hat update of R1q[1][0..1] + midQ-only metering
# Active regime in r=9: 1D Real (j=8..32) ONLY. 1D Herm and 2D_fp are N/A (J_MAX=32 < 33; zero F_{p^2}).
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1
    c1 = op.m(r0[L], iv); c0 = op.m(op.s(r0[L - 1], op.m(c1, r1[L - 2])), iv)
    prev = 0; out = [0] * (L - 1)
    for ii in range(L - 1):
        op.ld += 2; ri = r1[ii]
        out[ii] = op.s(op.s(r0[ii], op.m(c0, ri)), op.m(c1, prev)); op.st += 1; prev = ri
    return (c0, c1), out
def _meter_qmul(Mat, nq, op):
    c0, c1 = nq; Lm = max(len(Mat[rr][cc]) for rr in (0, 1) for cc in (0, 1))
    out = [list(Mat[1]), [None, None]]
    for idx in (0, 1):
        u = Mat[0][idx] + [0] * (Lm - len(Mat[0][idx])); v = Mat[1][idx] + [0] * (Lm - len(Mat[1][idx]))
        nu = [0] * (Lm + 1); prev = 0
        for ii in range(Lm + 1):
            op.ld += 2; ui = u[ii] if ii < Lm else 0; vi = v[ii] if ii < Lm else 0
            nu[ii] = op.a(op.a(ui, op.m(c0, vi)), op.m(c1, prev)); op.st += 1; prev = vi
        out[1][idx] = ptrim(nu)
    return out
def _meter_qhat_1d_real(Mlen, op):
    op.lc("wM"); op.lc("g0_neg"); op.ld += 2
    for ri in (0, 1):
        if ri == 1: op.mul += 1
        for _ in range(Mlen):
            op.ld += 1; op.mul += 1; op.add += 1  # q_hat = nq0 + nq1 * (g0_r * w_M^k)
            for _c in (0, 1):
                op.ld += 2; op.mul += 1; op.add += 1; op.st += 1
_qhat_met = {}
for _Mm_q in (32, 64, 86, 128, 256, 512):
    _op_mq_only = _OpC(); _op_qmul_e = _OpC()
    _mr0q = [_rl.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_rl.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq_only)
    _meter_qmul([[[_rl.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qmul_e)
    _ou1r = _OpC(); _meter_qhat_1d_real(_Mm_q, _ou1r)
    assert _op_mq_only.mul >= 381 and _op_mq_only.tot() == 21 * _Mm_q + 390
    assert _op_qmul_e.tot() == 14 * _Mm_q + 14 and _ou1r.tot() == 26 * _Mm_q + 5
    _lump_q = 64 * _Mm_q
    assert _op_mq_only.tot() + _op_qmul_e.tot() <= _lump_q
    assert _op_mq_only.tot() + _ou1r.tot() <= _lump_q + (T2_LIN_R - 80) * _Mm_q
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot())
# Exhaustive per-level B-1 check across ALL j = 8..32 (1D Real only)
for _jq in range(8, 33):
    _Mq = M_info[_jq][0]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j
    assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
# Bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q
_R1f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_rl.randrange(P), _rl.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [padd(_R1f_r[0][0], pmul_e(_nq_b1, _R1f_r[1][0])), padd(_R1f_r[0][1], pmul_e(_nq_b1, _R1f_r[1][1]))]]
assert len(_R1q_b1_ref[1][0]) == _Mm_r + 1 and len(_R1q_b1_ref[1][1]) == _Mm_r + 1
_rt2_b1 = []; _op_qh1r_chk = _OpC(); _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
for _ri_q, _g_q in enumerate((1, P - 1)):
    _g0_q = _g0_map[_g_q]
    _r1e_q = [[_fwd_1dr(_R1f_r[rr][cc], _g_q) for cc in range(2)] for rr in range(2)]
    _r2e_q = [[_fwd_1dr(_R2f_r[rr][cc], _g_q) for cc in range(2)] for rr in range(2)]
    _r1qe_q = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    if _ri_q == 1: _op_qh1r_chk.mul += 1
    _wkp_q = _g0_q
    for kk in range(_Mm_r):
        _op_qh1r_chk.ld += 1; _qh_v = _op_qh1r_chk.a(_nq_b1[0], _op_qh1r_chk.m(_nq_b1[1], _wkp_q))
        for cc in range(2):
            _op_qh1r_chk.ld += 2
            _r1qe_q[0][cc][kk] = _r1e_q[1][cc][kk]
            _r1qe_q[1][cc][kk] = _op_qh1r_chk.a(_r1e_q[0][cc][kk], _op_qh1r_chk.m(_qh_v, _r1e_q[1][cc][kk])); _op_qh1r_chk.st += 1
        _wkp_q = (_wkp_q * _wMr) % P
    for cc in range(2):
        _r1q_fold = [(_R1q_b1_ref[1][cc][kk] + (_g_q * _R1q_b1_ref[1][cc][kk + _Mm_r] if kk + _Mm_r < len(_R1q_b1_ref[1][cc]) else 0)) % P for kk in range(_Mm_r)]
        assert _r1qe_q[1][cc] == _fwd_1dr(_r1q_fold, _g_q)
    _rt2_b1.append([[_inv_1dr([(_r2e_q[rr][0][kk] * _r1qe_q[0][cc][kk] + _r2e_q[rr][1][kk] * _r1qe_q[1][cc][kk]) % P for kk in range(_Mm_r)], _g_q, _INV2_M) for cc in range(2)] for rr in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for rr in range(2):
    for cc in range(2):
        _o2_b1 = [(_rt2_b1[0][rr][cc][kk] + _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)] + [(_rt2_b1[0][rr][cc][kk] - _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)]
        _ref_b1 = padd(pmul_e(_R2f_r[rr][0], _R1q_b1_ref[0][cc]), pmul_e(_R2f_r[rr][1], _R1q_b1_ref[1][cc]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1

_op_rt2 = _OpC(); _r1d_t2 = []
for _g in (1, P - 1):
    _m1e = [[_fwd_1dr(_M1_r[rr][cc], _g) for cc in range(2)] for rr in range(2)]
    _m2e = [[_fwd_1dr(_M2_r[rr][cc], _g) for cc in range(2)] for rr in range(2)]
    _oe = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    for kk in range(_Mm_r):
        _op_rt2.ld += 8
        for rr in range(2):
            for cc in range(2): _oe[rr][cc][kk] = _op_rt2.a(_op_rt2.m(_m2e[rr][0][kk], _m1e[0][cc][kk]), _op_rt2.m(_m2e[rr][1][kk], _m1e[1][cc][kk]))
        _op_rt2.st += 4
    _r1d_t2.append([[_inv_1dr(_oe[rr][cc], _g, _INV2_M) for cc in range(2)] for rr in range(2)])
for rr in range(2):
    for cc in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for kk in range(_Mm_r):
            _op_rt2.ld += 2; _o2[kk] = _op_rt2.a(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _o2[_Mm_r + kk] = _op_rt2.s(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _op_rt2.st += 2
        _pa, _pb = pmul_e(_M2_r[rr][0], _M1_r[0][cc]), pmul_e(_M2_r[rr][1], _M1_r[1][cc])
        assert _o2 == [((_pa[kk] if kk < len(_pa) else 0) + (_pb[kk] if kk < len(_pb) else 0)) % P for kk in range(2 * _Mm_r)]
assert _op_rt2.tot() + 8 * _Mm_r <= T2_LIN_R * _Mm_r

_op_rf2 = _OpC()
for _ in range(4): _fold2_2m_op([1] * (2 * _Mm_r), _op_rf2, _Mm_r)
assert _op_rf2.tot() <= RO_FOLD_2R * _Mm_r

_Ro_r = [[[_rl.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_ach_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _bch_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
assert len(_Ro_r[0][0]) + len(_ach_r) - 1 == 4 * _Mm_r - 5 < 4 * _Mm_r
_op_rf4 = _OpC(); _op_rf4.lc("I4")
_Ro_f = [[_fold4_op(_Ro_r[rr][cc], _op_rf4, _Mm_r, I4) for cc in range(2)] for rr in range(2)]
_op_rf4s = _OpC(); _op_rf4s.lc("I4")
_Ro_fs = [[_fold4_st_op(_Ro_r[rr][cc], _op_rf4s, _Mm_r, I4) for cc in range(2)] for rr in range(2)]
assert _Ro_fs == _Ro_f and _op_rf4.tot() <= RO_FOLD_4R * _Mm_r and _op_rf4s.tot() <= RO_FOLD_4R * _Mm_r

_op_t2r = _OpC(); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_t2r.ld += 6; _ = _op_t2r.a(_op_t2r.m(1, 2), _op_t2r.m(3, 4)); _ = _op_t2r.a(_op_t2r.m(5, 2), _op_t2r.m(6, 4)); _op_t2r.st += 2
for _ in range(2 * _Mm_r): _op_t2r.ld += 2; _ = _op_t2r.a(1, 2); _ = _op_t2r.s(1, 2); _op_t2r.st += 2
for _ in range(4 * _Mm_r): _op_t2r.ld += 1; _op_t2r.st += 1
for _ in range(4 * _Mm_r): _op_t2r.st += 1
_op_t2rs = _OpC(); _fold2_4m_st_op([1] * (4 * _Mm_r), _op_t2rs, _Mm_r); _fold2_4m_st_op([1] * (4 * _Mm_r), _op_t2rs, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_t2rs.ld += 6; _ = _op_t2rs.a(_op_t2rs.m(1, 2), _op_t2rs.m(3, 4)); _ = _op_t2rs.a(_op_t2rs.m(5, 2), _op_t2rs.m(6, 4)); _op_t2rs.st += 2
for _ in range(2 * _Mm_r): _op_t2rs.ld += 2; _ = _op_t2rs.a(1, 2); _ = _op_t2rs.s(1, 2); _op_t2rs.st += 2
for _ in range(4 * _Mm_r): _op_t2rs.ld += 1; _op_t2rs.st += 1
for _ in range(4 * _Mm_r): _op_t2rs.st += 1
assert _op_t2r.tot() <= OUT_2ROW_TOP_R * _Mm_r and _op_t2rs.tot() <= OUT_2ROW_TOP_R * _Mm_r

_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
for _ in range(4 * _Mm_r): _op_o4r.ld += 1; _op_o4r.st += 2  # copy (a_ch, b_ch) into out_in + zero
_af4 = _fold4_op(_ach_r, _op_o4r, _Mm_r, I4); _bf4 = _fold4_op(_bch_r, _op_o4r, _Mm_r, I4)
_o4_rows = []
for _ri, _g in enumerate((1, P - 1, I4, _NEG_I4)):
    _me = [[_fwd_1dr(_Ro_f[rr][cc][_ri], _g) for cc in range(2)] for rr in range(2)]
    _ae, _be = _fwd_1dr(_af4[_ri], _g), _fwd_1dr(_bf4[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for kk in range(_Mm_r):
        _op_o4r.ld += 6
        _o0[kk] = _op_o4r.a(_op_o4r.m(_me[0][0][kk], _ae[kk]), _op_o4r.m(_me[0][1][kk], _be[kk]))
        _o1[kk] = _op_o4r.a(_op_o4r.m(_me[1][0][kk], _ae[kk]), _op_o4r.m(_me[1][1][kk], _be[kk]))
        _op_o4r.st += 2
    _o4_rows.append((_inv_1dr(_o0, _g, inv_mod(4)), _inv_1dr(_o1, _g, inv_mod(4))))
_o4_got = _crt4_2p(_o4_rows, _op_o4r, _Mm_r, _NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = pmul_e(_Ro_r[_pi_out][0], _ach_r), pmul_e(_Ro_r[_pi_out][1], _bch_r)
    assert len(_p0) == 4 * _Mm_r - 5
    assert _o4_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _Mm_r)]
    for _ in range(4 * _Mm_r): _op_o4r.ld += 2; _ = _op_o4r.a(1, 2); _op_o4r.st += 1
_op_o4rs = _OpC(); _op_o4rs.lc("I4"); _op_o4rs.lc("-I4")
for _ in range(4 * _Mm_r): _op_o4rs.ld += 1; _op_o4rs.st += 2
_fold4_st_op(_ach_r, _op_o4rs, _Mm_r, I4); _fold4_st_op(_bch_r, _op_o4rs, _Mm_r, I4)
for _ in range(4 * _Mm_r):
    _op_o4rs.ld += 6; _ = _op_o4rs.a(_op_o4rs.m(1, 2), _op_o4rs.m(3, 4)); _ = _op_o4rs.a(_op_o4rs.m(5, 2), _op_o4rs.m(6, 4)); _op_o4rs.st += 2
_crt4_2p(_o4_rows, _op_o4rs, _Mm_r, _NEG_I4)
for _ in range(8 * _Mm_r): _op_o4rs.ld += 2; _ = _op_o4rs.a(1, 2); _op_o4rs.st += 1
assert _op_o4r.tot() <= OUT_LIN_4R_R * _Mm_r and _op_o4rs.tot() <= OUT_LIN_4R_R * _Mm_r

# --- 4. Exact LIFO TwoEndedArena Walk (w=0 streaming 26*BM_32 + OOM asserts) & Reconciled Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1 << 31; CODE_REGS = 1 << 21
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
assert all(M_of[j] == M_info[j][0] for j in range(8, 33))
# M-1: j=48 N/A (J_MAX=32 < 48; zero F_{p^2}, zero 257/43 factors); itemize all runtime tables inside 256 MiB SLAB_D reservation
J_MAX = 32
assert J_MAX == 32 < 48
PRIM_ROOTS_32_B = 32 * 32
TWIDDLE_BOT7_OB128_B = (63 + 63 + 127 + 7 + 8 + 16) * 32
V_INV_B = 19 * 19 * 32
COSET_SCALARS_B = 2 * 19 * 32
T19_CONST_B = 145 * 32
T38_CONST_B = 472 * 32
T38_BUF_B = 1024 * 38 * 32
L_LITS_B = L_CONST_LOADS * 32
STAGE_E_SCRATCH_B = 32_768
TBL_BYTES_ITEMIZED = (
    PRIM_ROOTS_32_B + TWIDDLE_BOT7_OB128_B + V_INV_B + COSET_SCALARS_B
    + T19_CONST_B + T38_CONST_B + T38_BUF_B + L_LITS_B + STAGE_E_SCRATCH_B
)
assert TBL_BYTES_ITEMIZED == 1_323_648 < (256 << 20) < SLAB_D
SLAB_PEAK_J22 = sum(14 * 32 * M_of[j] for j in range(8, 23)) + 11 * 32 * M_of[22] + (256 << 20)
assert SLAB_PEAK_J22 == 1_577_029_632 and SLAB_PEAK_J22 + 96 * 15 == 1_577_031_072 < SLAB_D
# m-1: verify j = 8..22 w/ 1D M1r2_t = 4*BM inside SLAB_D - TBL_BYTES_ITEMIZED
def run_sub_arena():
    ar_s = TwoEndedArena(SLAB_D - TBL_BYTES_ITEMIZED)
    spk = [0]
    def sim_s(j):
        if j <= 7: return
        BM = 32 * M_of[j]; fb = ar_s.lo_b + ar_s.hi_b
        sim_s(j - 1); ar_s.push_hi(f"s{j}_M1c", 4 * BM); ar_s.push_hi(f"s{j}_M1r0", 4 * BM); ar_s.push_hi(f"s{j}_M1r1", 4 * BM)
        ar_s.push_hi(f"s{j}_r", 6 * BM + 96); ar_s.push_hi(f"s{j}_M1r2_t", 4 * BM); ar_s.push_hi(f"s{j}_s", 3 * BM)
        spk[0] = max(spk[0], ar_s.lo_b + ar_s.hi_b)
        assert ((ar_s.lo_b + ar_s.hi_b) - fb - 96) // BM <= 25
        ar_s.pop_hi(f"s{j}_s"); ar_s.pop_hi(f"s{j}_M1r2_t")
        sim_s(j - 1); ar_s.push_lo(f"s{j}_M2c", 4 * BM); ar_s.push_lo(f"s{j}_M2r0", 4 * BM)
        ar_s.pop_hi(f"s{j}_r"); ar_s.push_hi(f"s{j}_Mo", 10 * BM)
        spk[0] = max(spk[0], ar_s.lo_b + ar_s.hi_b)
        ar_s.pop_hi(f"s{j}_Mo"); ar_s.pop_lo(f"s{j}_M2r0"); ar_s.pop_lo(f"s{j}_M2c")
        ar_s.pop_hi(f"s{j}_M1r1"); ar_s.pop_hi(f"s{j}_M1r0"); ar_s.pop_hi(f"s{j}_M1c")
    sim_s(18)  # full LIFO TwoEndedArena check j=8..18 (2,048 calls)
    assert ar_s.lo_b == 0 and ar_s.hi_b == 0
    return spk[0]
def _sub_pk_ind(jm):
    if jm <= 7: return 0
    BM = 32 * M_of[jm]; c = _sub_pk_ind(jm - 1)
    return max(c, 25 * BM + 96, 18 * BM + 96 + c, 30 * BM)
assert run_sub_arena() == _sub_pk_ind(18)
SUB_PK_M1R2 = _sub_pk_ind(22)
assert SUB_PK_M1R2 == 1_207_948_608 and SUB_PK_M1R2 + (256 << 20) == 1_476_384_064 < SLAB_D
d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 22: return
    BM = 32 * M_of[j]; fb = ar.lo_b + ar.hi_b
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 32:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM + 96); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - fb - 96) // BM <= 25
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM + 96); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - fb - 96) // BM <= 21
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 32: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 32: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 32: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(32)
BM32 = 32 * M_of[32]
# w=0 streaming 26*BM_32 arena (out_M_coeff strictly on hi; top-down chunk order needs zero out_ov)
ar.push_hi("out_M_coeff", 8 * BM32)
ar.push_hi("out_in", 4 * BM32)
ar.push_hi("out_acc", 8 * BM32)
ar.push_hi("out_row", 4 * BM32)
ar.push_hi("out_ch_row", 2 * BM32)
OUT_PK_W0 = ar.lo_b + ar.hi_b
d_peak = max(d_peak, OUT_PK_W0)
ar.pop_hi("out_ch_row"); ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_M_coeff")
ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.ev == 18446 and ar.lo_b == 0 and ar.hi_b == 0

OUT_PK_UNSTREAMED = 2 * B_N1 + 30 * BM32
OUT_PK_LO_PIN = 2 * B_N1 + 38 * BM32
assert OUT_PK_UNSTREAMED == 2_010_044_694_528 > POOL_CAP
assert OUT_PK_LO_PIN == 2_284_922_601_472 > POOL_CAP
assert OUT_PK_W0 == 2 * B_N1 + 26 * BM32 == 1_872_605_741_056 <= POOL_CAP
assert 2 * B_N1 + 30 * 32 * M_of[31] == 1_494_648_619_008 < POOL_CAP

# w=1..5: strictly downward in-place compaction (dst < src = B_N1, 4*deg ops billed >= 2*(deg+2))
_k32_a = (1 << 31) - 2
_deg_w = M_DEG - _k32_a
_w15_pks = []
for _wi in range(1, 6):
    assert 32 * (_deg_w + 2) < B_N1 and 2 * (_deg_w + 2) <= 4 * _deg_w
    _arw = TwoEndedArena(POOL_CAP)
    _arw.push_lo("a_w", 32 * (_deg_w + 2)); _arw.push_lo("b_w", 32 * (_deg_w + 2))
    _arw.push_lo("out_M_ntt", 16 * BM32)
    _arw.push_hi("out_M_coeff", 8 * BM32); _arw.push_hi("out_fold", 2 * BM32)
    _pre_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_fold"); _arw.pop_hi("out_M_coeff")
    _arw.push_hi("out_in", 4 * BM32); _arw.push_hi("out_acc", 8 * BM32); _arw.push_hi("out_row", 2 * BM32)
    _app_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_row"); _arw.pop_hi("out_acc"); _arw.pop_hi("out_in")
    _arw.pop_lo("out_M_ntt"); _arw.pop_lo("b_w"); _arw.pop_lo("a_w")
    assert _arw.lo_b == 0 and _arw.hi_b == 0 and _pre_pk <= POOL_CAP and _app_pk <= POOL_CAP
    _w15_pks.append((_pre_pk, _app_pk)); _deg_w -= _k32_a
OUT_PK_W1 = _w15_pks[0][1]
assert OUT_PK_W1 == 1_869_915_697_792 <= POOL_CAP
OUT_PK = max(OUT_PK_W0, max(p for pair in _w15_pks for p in pair))
assert OUT_PK == OUT_PK_W0 == 1_872_605_741_056 < d_peak == 1_940_922_565_472 < STAGE_C_PEAK == POOL_CAP
assert POOL_CAP - d_peak == 17_582_521_504

# Single-buffer streamed re-transform check at j=32 (M2r0 + one 4*BM_32 buffer inside Mo)
ar_sb = TwoEndedArena(POOL_CAP)
ar_sb.push_lo("G_O1p", B_N1); ar_sb.push_lo("outer_a", B_N1)
d_peak_sb = 0
def sim_D_sb(j):
    global d_peak_sb
    if j <= 22: return
    BM = 32 * M_of[j]
    sim_D_sb(j - 1); ar_sb.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 32:
        ar_sb.push_hi(f"j{j}_M1r0", 4 * BM); ar_sb.push_hi(f"j{j}_M1r1", 4 * BM)
        ar_sb.push_hi(f"j{j}_r", 6 * BM + 96); ar_sb.push_hi(f"j{j}_M1r2_t", 4 * BM); ar_sb.push_hi(f"j{j}_s", 3 * BM)
        d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b); ar_sb.pop_hi(f"j{j}_s"); ar_sb.pop_hi(f"j{j}_M1r2_t")
    else:
        ar_sb.push_hi(f"j{j}_r", 6 * BM + 96); ar_sb.push_hi(f"j{j}_M1r0", 4 * BM); ar_sb.push_hi(f"j{j}_M1r2_t", 4 * BM); ar_sb.push_hi(f"j{j}_s", 3 * BM)
        d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b); ar_sb.pop_hi(f"j{j}_s"); ar_sb.pop_hi(f"j{j}_M1r2_t"); ar_sb.pop_hi(f"j{j}_M1r0")
    sim_D_sb(j - 1); ar_sb.push_lo(f"j{j}_M2c", 4 * BM); ar_sb.push_lo(f"j{j}_M2r0", 4 * BM)
    ar_sb.pop_hi(f"j{j}_r"); ar_sb.push_hi(f"j{j}_Mo", 10 * BM)
    if j >= 32: ar_sb.push_hi(f"j{j}_M1_ret", 4 * BM)
    d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b)
    if j >= 32: ar_sb.pop_hi(f"j{j}_M1_ret")
    ar_sb.pop_hi(f"j{j}_Mo"); ar_sb.pop_lo(f"j{j}_M2r0"); ar_sb.pop_lo(f"j{j}_M2c")
    if j < 32: ar_sb.pop_hi(f"j{j}_M1r1"); ar_sb.pop_hi(f"j{j}_M1r0")
    ar_sb.pop_hi(f"j{j}_M1c")
sim_D_sb(32)
ar_sb.pop_lo("outer_a"); ar_sb.pop_lo("G_O1p")
assert ar_sb.ev == 18418 and ar_sb.lo_b == 0 and ar_sb.hi_b == 0 and d_peak_sb == d_peak < POOL_CAP

# M-1 cleanliness + K7_SLICE_EXTRA + _meter_slice_loop
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
assert all(OB_PER_POS[k] == 3 * k * (1 << (k - 1)) + 2 * (1 << k) for k in range(1, 8))
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(1, 8))
assert all(4 * k + ((1 << k) - 1) <= OB_CONST[k] for k in range(1, 8))
assert 14 + 127 + 14 == 155 <= OB_CONST[7]
K7_SLICE_EXTRA = 4
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, kmax=6):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))

def inner_3x2a(a_h, K_c):
    n_arr = 3 * K_c; leaf = n_arr * ((1 << a_h) // 128) * 1489 + n_arr * 32
    sp = (7, 7, 7) if a_h == 28 else (6, 7, 7)
    return leaf + sum(col_pass_ops(kk, 1 << (a_h - kk), n_arr) for kk in sp)

IN28 = inner_3x2a(28, 19); IN27 = inner_3x2a(27, 38)
DFT3_28 = (H_SUB // 3) * 19 * DFT3_VEC
IDFT3_28 = (H_SUB // 3) * 19 * IDFT3_VEC
R3_SW_28 = (H_SUB // 3) * 19 * R3_SW_VEC
R3_SW_27 = (H_HALF // 3) * 38 * R3_SW_VEC
GEO_SQ = (H_SUB // 1024) * (1024 * 610 + 700) + 2 * (4 * 19 + 2) + 2
GEO_GR = (H_HALF // 1024) * (1024 * 2125 + 1200) + 2 * (8 * 19 + 2) + 2
EXT_SQ = 2 * IN28 + R3_SW_28 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN27 + R3_SW_27 + GEO_GR + 2 * N1
FWD_O1 = IN28 + DFT3_28 + 2 * N1
B_EVAL = N1 * (2 * (245 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = (IN28 + IDFT3_28) + N1 * 65 + 10**9
ROW_B = B_EVAL + B_INTERP + FWD_O1
assert 19 + 38 + 361 * 2 + 342 + 19 + 20 == 1160 and Fraction(1160, 19) < Fraction(65)

def _c_row_pure(M, cnt_ovr=None, km_ovr=None):
    # Pure power-of-2 1D real rows ONLY (M_j = 2^{j-2}, j=8..32; zero Hermitian rows).
    assert (M & (M - 1)) == 0
    a = M.bit_length() - 1; ar2 = min(a, 32)
    cnt = cnt_ovr if cnt_ovr is not None else 2
    if cnt_ovr is None:
        assert cnt == 2
    km = km_ovr if km_ovr is not None else 6
    assert not (cnt >= 2 and km >= 7)
    pw_ob = honest_ob(ar2, cnt, km)
    assert pw_ob >= Fraction(3 * ar2, 2) + 2 * ((ar2 + km - 1) // km)
    fl = Fraction(3 * ar2, 2) + Fraction(35, 16) * ((ar2 + 5) // 6)
    return ceil_frac(M * (max(fl, pw_ob) + Fraction(2)))
def c_row(M, cnt_ovr=None, km_ovr=6):
    return _c_row_pure(M, cnt_ovr, km_ovr)
sn, newton_ops = ELL_C2N, 0
while sn > 256:
    kn = (sn + 1) // 2; nn = sn + kn; Ne = 1 << nn.bit_length()
    newton_ops += 5 * c_row(Ne, 1, 6) + 40 * Ne; sn = kn
newton_ops += 256 * 256 * 4
C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + (IN28 + IDFT3_28 + GEO_SQ) + 10**11
C_STEP1_C2N = newton_ops + 3 * 4 * ELL_C2N + FWD_O1 + 2 * EXT_SQ + 12 * N1 + 2 * 10**12
SQ_B0 = 2 * EXT_SQ + 13 * N1; SQ_B1 = 2 * EXT_SQ + 15 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN28 + IDFT3_28 + GEO_SQ)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def calc_rd(cnt_p2=None, km_p2=None):
    nD = {7: 196_608}
    for j in range(8, 33):
        M = M_of[j]; cM = c_row(M, cnt_p2, km_p2); cMt = cM + M
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 32 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 32 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + T1_LIN_R * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + T2_LIN_R * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    n_win = n_ch_tot = 0; min_outer_hr = None
    while deg > 256:
        j = min(32, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        M = M_of[j]; cM = c_row(M, cnt_p2, km_p2); cMt = cM + M
        OUTER_CAP = 4 * M
        n_ch = (L_lo + k - 1) // k if L_lo > 0 else 0
        for _ci in range(n_ch):
            ch_len = min(k, L_lo - _ci * k)
            assert ch_len > 0 and (k + ch_len - 1) <= OUTER_CAP, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={OUTER_CAP}"
            hr = OUTER_CAP - (k + ch_len - 1)
            min_outer_hr = hr if min_outer_hr is None else min(min_outer_hr, hr)
        top_cost = 4 * (cM + cMt) + OUT_2ROW_TOP_R * M
        if j == 32 and n_ch == 6:
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost + n_ch * (2 * 4 * (cM + 3 * cMt) + (RO_FOLD_4R + OUT_LIN_4R_R) * M)
        elif j == 32:
            rd += 4 * deg + (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + OUT_LIN_4R_R * M)
        elif L_lo > 0:
            rd += (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + OUT_LIN_4R_R * M)
        else:
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost
        if L_lo > 0:
            n_win += 1; n_ch_tot += n_ch
        deg -= k
    return rd + 64 * M_DEG, nD, n_win, n_ch_tot, min_outer_hr

assert _c_row_pure(1 << 20) == c_row(1 << 20, 2, 6)
ROW_D, node_D, N_WIN_D, N_CH_D, MIN_OUTER_HR = calc_rd()
ROW_D_CNT1_K7, _, _, _, _ = calc_rd(1, 7)
ROW_D_CNT1_K6, _, _, _, _ = calc_rd(1, 6)
assert (N_WIN_D, N_CH_D, MIN_OUTER_HR) == (43, 71, 5)
# MAJOR-A: Derived base-case j=7 receipt (64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]
# M-2: Quantified Schlupfzahli outer-window headroom walk across all outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias, _sw_min_hr = M_DEG, 0, 0, 0, 10**9
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_of[_sw_j] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_min_hr = min(_sw_min_hr, _sw_hd)
    _sw_tot += 1; _sw_deg -= _sw_k
assert (_sw_tot, _sw_tight, _sw_alias, _sw_min_hr) == (43, 43, 0, 1) and _sw_tot == N_WIN_D

ROW_E = 10**11; ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (245 + L_CONST_LOADS + 30)) == 1_593_432_866_816 <= (1 << 31) * 800 < ROW_F
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

assert ROW_B == 14_256_698_663_500 and ROW_C == 957_928_369_188_478
assert ROW_D == 423_105_815_320_400 and ROW_D_CNT1_K7 == 457_418_333_426_432 and ROW_D_CNT1_K6 == 480_188_118_762_592
assert ROW_EFG == 2_100_001_003_084 and N_MAX == 1_397_390_884_175_462 and FOOTPRINT == 1_960_654_667_776
assert node_D[29] == 5_563_820_383_200 and node_D[30] == 11_769_136_528_352
assert node_D[31] == 24_842_336_762_848 and node_D[32] == 53_220_349_297_388

# Straight-line CODE_REGS byte check (32 B/word: shared + 2x-inlined BOT7/ob128/T19/T38 + 330w Fermat P-2 < 2,097,152 B)
_fermat_inv_w = _pow_ops(P - 2)
assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + L_CONST_LOADS + 19 * 19 + 38 + 145 + 472
    + (245 + L_CONST_LOADS) + 1489 + 1600 + DFT3_VEC + IDFT3_VEC + 2 * R3_SW_VEC + 585 + 2094 + _fermat_inv_w + 4096
)
_code_regs_inlined = _code_regs_est + 32 * (1489 + 1600 + 585 + 2094)
assert _code_regs_est == 387_616 and _code_regs_inlined == 572_192
assert _code_regs_est < _code_regs_inlined < CODE_REGS

# Unconditional claim.json sync & exact 80-digit Decimal inequalities
T_CLAIM = "41.65050"
M_CLAIM = "40.83548"
NORM_CLAIM = "62.48598"
_claim_file = Path.cwd() / "claim.json"
assert _claim_file.is_file(), "claim.json missing"
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_root["claim"]
assert _cl_root["rounds"] == 9 and _cl_root["submission_state"] == "ready"
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and str(_cl["memory_log2_bytes"]) == M_CLAIM
assert str(_cl["success_probability"]) == "0.39199"

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
_exact_mgn = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0005")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0009")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("62.52336")
_k7_raw = t_cnt1_k7 + m_raw - Decimal(20); _k7_mgn = _k7_raw + _exact_mgn
_k6_raw = t_cnt1_k6 + m_raw - Decimal(20); _k6_mgn = _k6_raw + _exact_mgn
assert _k7_mgn < Decimal("62.52336") < _k6_mgn < Decimal("62.57683")

delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-154) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < ((2 * P) ** 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64)); eps_cz = Decimal(2) ** Decimal(-242)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
p_succ_bound = Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
print(f"CLAIM_SYNC_OK={_claim_file.name} N_MAX={N_MAX:,} t_raw={t_raw:.7f}<{T_CLAIM} m_raw={m_raw:.7f}<{M_CLAIM} norm={NORM_CLAIM} p_succ={p_succ_bound:.18f}>0.39199")
print(f"OUT_PK_W0={OUT_PK_W0:,} ({100*OUT_PK_W0/POOL_CAP:.4f}%) OUT_PK_W1={OUT_PK_W1:,} ({100*OUT_PK_W1/POOL_CAP:.4f}%) UNSTREAMED={OUT_PK_UNSTREAMED:,} ({100*OUT_PK_UNSTREAMED/POOL_CAP:.4f}%) LO_PIN={OUT_PK_LO_PIN:,} ({100*OUT_PK_LO_PIN/POOL_CAP:.4f}%) D_PEAK={d_peak:,} D_PEAK_SB={d_peak_sb:,} EV={ar.ev} AR_SB_EV={ar_sb.ev}")
print(f"MOLLER_STATS={_moller_stats} DMQR_MET={_dmqr_met} N_WIN={N_WIN_D} N_CH={N_CH_D} MIN_OUTER_HR={MIN_OUTER_HR}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} TBL_BYTES={TBL_BYTES_ITEMIZED:,} SUB_PK_M1R2={SUB_PK_M1R2:,} SLAB_PEAK_J22_96={SLAB_PEAK_J22+96*15:,} SCHLUPFZAHLI=({_sw_tot},{_sw_tight},{_sw_alias},{_sw_min_hr})")
print(f"MOLLER3_T1_R={_t1_r_mol/_Mm_r:.3f}<={T1_LIN_R} M8_T1_R={(106*64+1+4+_op_uw_r.tot())/64:.3f}<={T1_LIN_R} UW3_OPS={_op_uw_r.tot()} T2_R={(_op_rt2.tot()+8*_Mm_r)/_Mm_r:.3f}<={T2_LIN_R} RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f}<={RO_FOLD_2R} RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f},{_op_rf4s.tot()/_Mm_r:.3f})<={RO_FOLD_4R} TOP2_R=({_op_t2r.tot()/_Mm_r:.3f},{_op_t2rs.tot()/_Mm_r:.3f})<={OUT_2ROW_TOP_R} OUT_4R_R=({_op_o4r.tot()/_Mm_r:.3f},{_op_o4rs.tot()/_Mm_r:.3f})<={OUT_LIN_4R_R}")
print(f"DFT3=16<=17.1 IDFT3=19 R3_SW=22 CODE_REGS=({_code_regs_est:,},{_code_regs_inlined:,})/{CODE_REGS:,} FERMAT_P2_B={32*_fermat_inv_w:,}")
print(f"CNT1_K7: raw={_k7_raw:.5f} mgn={_k7_mgn:.5f} | CNT1_K6: raw={_k6_raw:.5f} mgn={_k6_mgn:.5f}")
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"ALL r=9 R5 APPENDIX A CHECKS PASSED!")
```
