# Orchard Poseidon `r = 10` (`poseidon-orchard-r10-prefix-v1`): Revision R5 -- Wave-11b Hardening (Unfused `q_hat` NTT Update, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts, `Nulltarnig` Probe) and `time_log2 = 43.97655`

**Revision R5 Summary (Wave-11b Hardening on Unsubmitted `R4` `2dde669b`, `0.00000` b Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, verifies bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory across every regime active in `r = 10`: **1D Real** (`j = 8..32`, `26*M + 5`), **`j = 33`** (real rows `0, 1`, conservatively budgeted under `T2_LIN_H = 124`), and **1D Herm `4m`** (`j = 34`, calling real `_fp2_mul_4m` -> `36*M + 8`; `j = 34` also drops both `M1r0, M1r1` and pays `qmul_e = 14*M + 14` on early return/drop). Also implements and `_OpC`-meters real Karatsuba `_fp2_m3_op` (`4 mul + 5 add = 9` ops -> `40*M + 8`, zero add undercount; note `r = 10`'s `T2_LIN_H = 124` is strictly `4m`, `120*M + 1` base vs `3m` `136*M + 1`, and `2D_fp` is N/A because `J_MAX = 34 < 49`). Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..34` (`47*M+395 <= 68*M` for `1D Real`; `57*M+398 <= lump[j] + 4*M - 1` for `4m` `j = 33..34`; `61*M+398 <= lump[j]` alone for `3m` `j = 33..34`; and early-return `midQ_only + qmul_e = 35*M + 404 <= lump[j]` alone).
2. **`M-1` (`j = 48` N/A; top-level `r = 10` runtime tables itemized in `SLAB_D`):** Because `J_MAX = 34 < 42 < 48`, `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB` table, `sc_eff`, `g48` stepping, `_W31_gt`) and the `43` factor (`j >= 42`) are **N/A** for `r = 10`. All runtime tables (`Z257` `257` `F_{p^2}` roots `16,448` B, `Rader-257` kernel `16,448` B, `GEO18`/`GEO36` constants `10,784` B, `ob128` twiddles `4,064` B, `BOT6` twiddles `2,016` B, `32` primitive roots `1,024` B, `j = 33` split roots `128` B; total `TBL_BYTES_ITEMIZED = 50,912` B `<< 2 GiB` reservation inside `SLAB_D = 2^34`) are explicitly itemized and asserted inside Appendix A.
3. **`m-1` (`1D M1r2_t = 4*BM` push/pop on `hi` in `TwoEndedArena` for all `j <= 34`):** Pushes/pops `j{j}_M1r2_t = 4 * BM` on `hi` across all `j = 26..34` (`t1` frame delta `25*BM + 96 <= 30*BM` for `j < 34` and `21*BM <= 30*BM` for `j = 34`; `d_peak` internal `8,798,240,506,528` B = `88.9106% < OUT_PK = 9,638,980,354,048` B = `97.4067%` unchanged; `ar.ev = 9,238`, `+1,022` events vs R4's `8,216`), and verifies `j = 8..25` via `run_sub_arena(18)` matching `_sub_pk_ind(18)` plus closed-form `SUB_PK_M1R2 = 9,663,665,760` B (`+ 2 GiB = 11,811,149,408` B = `68.75%` of `SLAB_D = 17,179,869,184` B; additive `SLAB_PEAK_J25 + 96*18 = 12,616,439,488` B `< SLAB_D`).
4. **`M-2` (Live `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards + `Schwelleschluepfer` & derived `Schlupfzahli`):** Upgrades `hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live guards across base-loop, base-exit, recursive pre-CRT3 (after `R1` and `R2`), post-unwrap early-return/main, inline `midQ`, and post-midQ early-return/main, verified by non-vacuous direct unit tests for all four guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`). Adds the constructed `M = 64` `Schwelleschluepfer` crossing-quotient `deg(q_cross) == 2` counterexample (correcting R4's prose: `q_cross` is unseen inside the loop and is charged inside `delta_norm = 0.001`) and quantifies `Schlupfzahli` across all `46` outer windows (`39 / 46 = 84.8%` tight at `<= 1` coeff headroom, `min_hd = 1`, `0` aliasing).
5. **`MAJOR-A` (`_b7_wc` derived base-case receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update), asserts `_odm.mul >= 330 + 6 * _Mdm`, and itemizes straight-line Fermat `P - 2` (`_fermat_inv_w = 330` words = `10,560` B) in `CODE_REGS` (`907,424` B = `43.27%` shared; `1,370,464` B = `65.35%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` precision & `Nulltarnig` probe cleanliness:** Asserts exact `c_row` batch widths inside `make_c_row` (`cnt = 2` for power-of-two `j = 8..33`, streaming `1` slice at a time in `128 + 127 + 1 = 256` field regs, zero register-resident `k = 7, cnt >= 2`; `cnt = 257 <= min(1024, 2 * 257) = 514` for Hermitian `j = 34`, streamed `1` slice resident in `256` regs), transparently discloses the `k <= 6, cnt = 2` comparison (`ROW_D_K6_CNT2 = 2,352,227,926,095,816`, `67.16494`) alongside `cnt = 1` fallbacks, omits out-of-scope calibration keys in `experiments/exp_r10_probe.py` (`Nulltarnig`: zero `null` inside `observations`), and removes Wave-11d flat-grep phrases across all files.

## 1. Headline Claim & Target Specification

We present Revision R5, hardening unsubmitted R4 (`2dde669b947eba681c05abc741855f01c8d49307220fb0fd91fa0b5c339c550f`) across all Wave-11b and Wave-11d audit items (closing all depth `d >= 2` seams surfaced by `pos_refute_r16_c3083a71` and `pos_refute_r20_fbb28c69` on top of R3 (`03307ed991c8b6ce892afbcfedc3cb22ca7d60a5dbde115f964a60c629046970`), R2 (`e32303cd66b48a7e35cdd130d17d2112906eeefd964ad9c73a99cd6b9e333b1f`), and live R1 (`7d2c0b5b-5d79-4f06-a539-5c047e24b083`, `9c6a753a3ee3a3b5df1ad4f47ea606b0d9657d7ec8cab6286f51391ebe6c0b80`)), with **zero score regression** (`67.14998`, `-0.00252 b` vs rival `#1` `c0c5cb57`), targeting `poseidon-orchard-r10-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 10` partial rounds `4..13`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(10) = 216 + 21 * 10 = 426` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r10-prefix-v1` | `r = 10`, `C(10) = 426`, `D = 5^16 = 152,587,890,625`, `m = (D - 1)/2 = 76,293,945,312` |
| Total primitive operations `N_MAX` | `7,369,318,566,648,819` | Exact integer sum of Stages B, C, D, E, F, G (Appendix A) |
| **`time_log2`** (`log2(N_MAX / 426)`) | **`43.97655`** | Raw `43.9757430` (`+0.0008070 b` margin); 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `9,912,786,616,320` B | `POOL_CAP (9,895,604,649,984) + SLAB_D (17,179,869,184) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`43.17343`** | Raw `43.1724278` (`+0.0010022 b` margin); 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`67.14998`** | `43.97655 + max(0, 43.17343 - 20) = 67.14998` (`-0.00252 b` vs rival `#1` `c0c5cb57` `67.15250`, `+0.02607 b` vs live R1 `7d2c0b5b` `67.12391`) |
| `preprocessing_log2` | `20` | Offline literal derivation `32,148` ops (`<< 252,000 << 1,000,000` charged inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta_norm = 0.001`); proved `delta_inv < 2^-148`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_cz < 2^-240` |

### Summary of R4 Wave-11 `d >= 2` Fix (`M_info[j]` Direct, 3-Coeff CRT3 Unwrap `59` ops, `a[4M]`/`R1q[M]`, Metered `divmod + Q*R1`, `TOP2_LIN = 76/98`) vs R3 (`03307ed9`), R2 (`e32303cd`) & R1 (`7d2c0b5b`)

R3 switched `n1 = kt` and raised `TOP2_LIN = 76/98`, **but** still carried a `bit_length()` `Mr` heuristic inside `hgcd3_moller` (which silently doubled `Mr -> 2*M_j` at recursion depths `d >= 2` when `n_in in {2^j - 1, 2^j}`), only unwrapped 1 overflow coefficient on `r0` (leaving `r0: X^{3M+1}` and `r1: X^{3M}` wrapped at `d >= 2` for `j = 8..33`), truncated `a[4*M]` (`len = 4*M + 1`), used NTT `mul2` for `Q * R1` (ignoring `len(R1q) == M + 1`), lacked `_OpC` metering for `deg-1 divmod(3M+1, 3M) + Q*R1`, lacked inline `if pdeg(q) > 1: return "ABORT"`, and omitted the `H-NORMAL` crossing-quotient caveat on `2row_top`. R4 closes every one of these seams with zero score hit:

1. **Direct `M_j = M_info[j_lvl][0]` Sizing (No `bit_length()` Doubling Ever) + Exact 3-Coeff CRT3 Unwrap (`59` ops/node):** Passes `j_lvl` explicitly into `hgcd3_moller` and pins **`Mr = M_info[j_lvl][0]`** (asserted at **all** depths `d = 0, 1, 2, 3`, eliminating the `d >= 2` `2x` `Mr` doubling; `M_34` has full slack `3*M_34 - 1 >= 3*2^32 + 1` and `4*M_34 >= 2^34 + 1`, while `j = 8..33` use `M_j = 2^{j-2}`). Upgrades `_crt3_fix_lin` to **`_unwrap_crt3_3coeff`**, recovering all three overflow coefficients (`r0: X^{3M}, X^{3M+1}` and `r1: X^{3M}`) via `p_{3M+t} = I4 * (y[t] - p_t) mod p`, `_OpC`-metered strictly at **`59` ops/node** (`19 ld + 14 mul + 14 add + 12 st = 59`, reusing cached `R1[0][*][0], a[0], b[0]` and already-loaded `I4`). Handles **`len(a) == 4*M + 1`** inside `_fold3_from_4M` (`X^{4M} == 1 mod (X^M-1)(X^M+1)(X^M-I4)` adds `p[4*M]` into `a0`, `+2` ops/poly = `+4` ops for `(a, b)`) and **`len(R1q) == M + 1`** via coeff-domain `Q * R1`, plus **`if pdeg(q) > 1: return "ABORT"`** inline inside `hgcd3_moller` (both base case and recursive step). Fits unchanged `T1_LIN_R = 108` (`3,393 + 4 + 59 = 3,456 <= 3,456` at `M = 32`, `6,848 <= 6,912` at smallest real `M_8 = 64`) and `T1_LIN_H = 140` `4m` (`11,698 + 4 + 59 = 11,761 <= 12,040` at `M = 86`). Note `r` buffer holds `len(r0) + len(r1) <= (3*M + 2) + (3*M + 1) = 6*M + 3` (`+96` B = `+3` words at `j <= 33`, reflected explicitly in `sim_D` with zero effect on `OUT_PK`).
2. **Explicit `_OpC`-Metered `deg-1 divmod(3M+1, 3M)` + Coeff-Domain `Q * R1` (`M-1` Closure):** Replaces the unmetered `32 * 2^{j-1}` lump claim with explicit bit-exact `_OpC` metering (`_coeff_divmod_deg1_op` + `_coeff_qr1_op`): `1,524 <= 2,048` (`47.625*M <= 64*M`) at `M = 32`, `2,644 <= 4,096` (`41.312*M <= 64*M`) at smallest real `M_8 = 64`, and `3,414 <= 5,482` (`39.698*M <= 63.751*M` at `j = 34`) at Hermitian `M = 86`.
3. **Explicit 4-Row Outer CRT `X^M - {1, -1, i, -i}`, `2row_top` Crossing-Quotient Caveat & Top-Down Chunk Overwrite Safety:** Lower chunks (`L_lo = deg - 2*k`, `80` chunks across `46` windows) run 4-row CRT `X^M - {1, -1, i, -i}` (`cap = 4 * M`), asserting `ch_len > 0 and (k + ch_len - 1) <= 4 * M` on every chunk (`min_outer_hr == 5`; `3 * M` overflows by `M - 5` for every `j >= 8`). In the outer loop, **`2row_top`** computes `Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` reusing `out_M_ntt` `{1, -1}` rows `(0, 1)` (`TOP2_LIN_R = 76`, `TOP2_LIN_H = 98` `4m`, `FOLD_EX_TOP2 = 2`, verified `top_mgn == 0`). **`H-NORMAL` crossing-quotient caveat (threshold-slippage / Schwelleschluepfer):** `deg(r0_top) <= 2*M - 1` holds only under normal quotients `deg(q) <= 1`; an abnormal crossing quotient `deg(q_last) >= 2` produces `deg(r0_end) >= 2*M` and wraps mod `X^{2M} - 1`, and because the HGCD loop terminates before computing `q_cross`, an abnormal `deg(q_cross) >= 2` is NOT caught by `if pdeg(q) > 1` inside the loop and is instead charged inside `delta_norm = 0.001` (demonstrated by a constructed `M = 64` counterexample in Appendix A; `Schlupfzahli`: `39 / 46 = 84.8%` tight at `<= 1` coeff headroom, `min_hd = 1`, `0` aliasing).
4. **Full 4-Row `Ro` Pre-Transform & Complete `_OpC`-Metered `4m` Linear Budgets (incl. `16*M` `out_top` Add):** Under `orchard-field-ram-v2` (1:1 add/mul cost), `4m` `F_{p^2}` multiplication (`7` ops excl. loads) is strictly cheaper than `3m` Karatsuba (`9` ops with `BETA = 5` mul). R4 bills `RO_FOLD_4R = 72`, `OUT_LIN_4R_R = 152` / `OUT_LIN_4R_H = 192` (`4m`), `T1_LIN_R = 108` / `T1_LIN_H = 140` (incl. `30*M + 4` `4M+1 -> M` fold, `+8*M` perm, and `59`-op `_unwrap_crt3_3coeff`), `T2_LIN_R = 84` / `T2_LIN_H = 124`, `OUT_LIN_R = 120` / `OUT_LIN_H = 162`, and **`TOP2_LIN_R = 76` / `TOP2_LIN_H = 98` (`+ FOLD_EX_TOP2 = 2`)** explicitly including **`_op_ov2` = `16*M` (`4*M` x `(2 ld + 1 add + 1 st)`)** for adding `out_top` into `[L_lo .. L_lo + 2*M)`. Setting any linear budget to `1` immediately fails Appendix A.
5. **Explicit `out_M_coeff = 8 * BM_34` & `out_top = 4 * BM_34` on `hi` inside `TwoEndedArena`:** Models `out_M_ntt = 16 * BM_34` on `lo` and `out_M_coeff = 8 * BM_34` strictly on `hi` (plus `out_row_pre = 2 * BM_34`, `PRETX_PK = 8,535,173,758,976` B = `86.2522%`), frees `out_M_coeff` immediately via `pop_hi` after forward NTT, pushes `out_top = 4 * BM_34` on `hi` during `2row_top` and the chunk loop, and pushes `out_in = 4 * BM_34`, `out_acc = 8 * BM_34`, `out_row = 2 * BM_34` on `hi`. Peak outer-loop footprint is **`OUT_PK = 2 * B_N1 + 34 * BM_34 = 9,638,980,354,048` B (`97.4067%` of `POOL_CAP`, `256.62 GB` headroom)**. By contrast, `lo`-pinning `out_M_coeff` (`42 * BM_34`) would reach `10,742,786,949,120` B (`108.5612% > POOL_CAP`).
6. **Hardened `m-1` Metering, Exact `j = 33` `W_{2^33}` Split, Zero `M-1` Discount & `CODE_REGS`:** Derives `_meter_slice_loop(cnt, is_k7)` via `_OpC` (`loop_ctrl(cnt) = 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2 + cnt`, `K7_SLICE_EXTRA = 4`), charges `4 * cnt` on every `k = 7` pass on top of resident `OB_CONST[7] = 269` (zero `-(2^kl - 1)/2^kl` `M-1` discount; R1's redundant `extra_k7 = 127/128` per-word reload surcharge is retired and reported as a sensitivity below), replaces flat `ctrl += 64` in `Rader-257` with `_meter_slice_loop(128) = 181`, hardens `RADER257_VEC = 257 * 33 = 8,481` (real `7,414/7,418 <= 7,710 = 257*30`; `F_{p^2}` `16,678/16,553 <= 16,962 = 514*33`), replaces `ex33 = 4` with the exact `j = 33` `W_{2^33}` `F_{p^2}` split (`C33`, `C33_neg`, `c2 = c3 = 2 * cr_d(2^30) + 9 * M_33`), asserts straight-line `CODE_REGS` (`<= 2^21` B), and enforces unconditional `claim.json` sync.

### Audit Bridge from R1 (`67.12391`) to R2 (`67.14998`)

| Step | `ROW_D` (ops) | `N_MAX` (ops) | `t_raw` | Norm (`+mgn`) | vs Rival `#1` (`67.15250`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| R1 baseline (`7d2c0b5b`, hybrid 4-row-ish, `e7=127/128`) | `2,151,275,810,171,584` | `7,236,569,930,033,437` | `43.949518` | `67.12391` | `-0.02859` |
| + 4-row `Ro` pre-tx (`72M`) & `OUT_LIN_4R=152/212` | `2,187,900,364,424,512` | `7,273,194,484,286,365` | `43.956801` | `67.13119` | `-0.02131` |
| + `_OpC` 1D linear (`T1=102/144`, `T2=84/144`) | `2,252,529,140,247,744` | `7,337,823,260,109,597` | `43.969564` | `67.14395` | `-0.00855` |
| + `m-1` (`loop_ctrl(+cnt)`, `k7x4`, `R257=33.0`, exact `j=33`) | `2,271,368,346,108,384` | `7,365,255,621,777,339` | `43.974947` | `67.14933` | `-0.00317` |
| + `moller3 + 2row_top` (`4m`, `e7=127/128` sensitivity) | `2,300,374,241,692,176` | `7,394,261,517,361,131` | `43.980618` | `67.15485` | `+0.00235` |
| R2 (`n1=kt+(kt&1)`, `TOP2=72/92`, `Mr`-doubling bug) | `2,275,209,278,969,624` | `7,369,096,554,638,579` | `43.975700` | `67.14998` *(bug)* | `-0.00252` |
| R3 (`n1=kt`, `Mr_c1==M_{j-1}`, 1-coeff uw, `TOP2=76/98`, `bit_length` `d>=2` seam) | `2,275,431,290,979,864` | `7,369,318,566,648,819` | `43.975743` | `67.14998` *(d>=2)* | `-0.00252` |
| R4 (`M_info[j]` direct, 3-coeff uw `59` ops, `a[4M]`/`R1q[M]`, metered `divmod+Q*R1`) | `2,275,431,290,979,864` | `7,369,318,566,648,819` | `43.975743` | `67.14998` | `-0.00252` |
| **R5 (Wave-11b: `q_hat` NTT, `1D M1r2_t`, `M-2` live guards, `_b7_wc`, `330`w Fermat, `Nulltarnig`)** | **`2,275,431,290,979,864`** | **`7,369,318,566,648,819`** | **`43.975743`** | **`67.14998`** | **`-0.00252`** |

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact invariants:
- `2^32 || (P - 1)` (`P - 1 = 2^32 * Q_odd`, `Q_odd` is `223`-bit odd, bit `222 = 1`, bits `221..94` are `128` consecutive zeros, `popcount(Q_odd) = 46`).
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, `257 | (P + 1)`, hence `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a quadratic non-residue mod `P` (`5^{(P-1)/2} == P - 1 mod P`), defining `F_{p^2} = F_p[u] / (u^2 - 5)`.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`), 256-bit `LOAD`/`STORE`, and integer loop/address op counts as `1` primitive op under `orchard-field-ram-v2`. Zero unit-cost inversions, zero uncharged immediates, zero `cnt = 3` `ob64` passes, and zero simultaneous `k = 7, cnt >= 2` register-resident configurations anywhere.

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`101` resident) | `3` | **`18 <= 256` (`107 <= 256` resident)** |
| Stage C `BOT6-FIRST` (`X^64 - 1` + `u_k^{j_0 n_blk}`) | `64` | `63` (`W_64`) + `63` (`u_k` pows) | `1` | **`191 <= 256`** |
| Stage C / D `ob128` (`k = 7`, 1-temp butterfly, seq slices) | `128` | `127` (`tw[0..126]`) | `1` (`t0`) | **`256 <= 256`** |
| Stage C / D `ob64` (`k <= 6`, seq slices) | `64` | `63` | `18` | **`145 <= 256`** |
| Stage C `GEO18` (`Lx = 32 + 6`-term `18 x 18` Toeplitz) | `32` | `32` (`B_hat`) + `15` (`W_32`) + `3` (`d`) | `3` (`a[0..2]`) + `2` | **`87 <= 256`** |
| Stage C `GEO36` (`[[A, B], [C, A]]`, sequential `3` kernels) | `32` | `32` (active `B_hat`) + `15` + `3` | `36` (buf) + `5` | **`123 <= 256`** |
| Stage D Real-to-Hermitian `Rader-257` (seq even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

Uniform pass model (`_meter_slice_loop` derived in Appendix A):
- `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`
- `OB_CONST[k] = 2 * (2^k - 1) + 15` (`k = 7..1`: `269, 141, 77, 45, 29, 21, 17`)
- `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`361` at `cnt = 257`, `181` at `cnt = 128`, `13` at `cnt = 2`, `9` at `cnt = 1`)
- `K7_SLICE_EXTRA = 4` (charged as `4 * cnt` via `_meter_slice_loop(cnt, True)` on every `k = 7` pass)
- `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`
- **No `M-1` discount & resident `tw[0..126]`:** `make_c_row` charges full `OB_PER_POS[k]` (zero `-(2^kl - 1) / 2^kl` reduction anywhere) plus `K7_SLICE_EXTRA = 4` ops/slice across both Stages C and D. Because `tw[0..126]` fits inside `128 + 127 + 1 = 256` field regs and is loaded once per block under `OB_CONST[7] = 269`, no extra per-slice `127/128` reload is needed (same model as `r14_r10` and `r21_r10`).

---

## 3. Stages A & B: Bypass Line, `257`-Arith + `101`-Load `L(W)`, and Direct `36`-Coset QR Evaluation

### 3.1 Two-Round Bypass Line & Leading Coefficient
Along the Bariant-Bouvier-Leurent-Perrin lane-0 bypass line entering round `2`, `st_2(W) = st_c + W * st_w` where `W = tau^5 -> (nk, rho)` is a bijection on `F_p`. Thus the `r = 10` Orchard digest is a univariate polynomial `f_D(W) in F_p[W]` of degree `D = 5^16 = 152,587,890,625`. Appendix A verifies directly from the homogeneous degree-`5^16` monomial map that `a_D != 0 mod P` and `D * a_D != 0 mod P`. For a uniformly random centre `c in F_p` (`64` independent `255`-bit rejection draws, `eps_coin < 2^-64`), `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has degree `m = (D - 1)/2 = 76,293,945,312`, exact `t^m` leading coefficient `a_D`, and exact `c^{2m}` constant-term leading term `D * a_D * c^{2m}`.

### 3.2 Exact `257`-Arith + `101`-Load Scaled Sparse Line Program `L(W)`
Backward Grassi et al. sparse factorization across `r = 10` partial rounds yields `L(W) = OUT_SCALE^-1 * f_D(W)` with exactly **`257` arithmetic ops (`100 ADD + 157 MUL`)** plus **`101` nontrivial constant-literal loads** (`93` distinct values, `0` entries equal to `0` or `1`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 10)` in Appendix A). `OpMeter` counts offline derivation of all `108` literals at `329 ADD/SUB + 878 MUL + 75 * 330 (24750) INV_MULS = 25,957` field ops + `54` RC loads + `9` MDS loads + `108` stores + `20` negs + `1,000` ctrl + `5,000` primitive-root search bound = **`32,148` ops (`<< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Direct `36`-Coset QR Stage B (`ROW_B = 61,075,434,949,120`, `0.829%`)
Let `H' = <W_{2^31}>` of order `2^31` and `zeta = W_{2^32}`. Evaluating `g_c(t) = (L(c + s) - L(c - s)) / (2 s)` at `s_{k,i} = 2^k * zeta^i` (`k = 0..35`, `i = 0..2^31 - 1`) places `t_{k,i} = 4^k * W_{2^31}^i` on `36` pairwise-disjoint QR cosets `S = S_0 U S_1`, totaling `N1 = 36 * 2^31 = 77,309,411,328 >= m + 1` distinct points. Appendix A verifies `4^{d * 2^{31+s}} not in {1, -1} mod P` for all `d in 1..35` and `s in 0..31`. Each point bills `2 * (257 + 101 + 30) + 14 = 790` ops (`B_INTERP = 0`, `B_FWD_O1 = 0`, `+10^9` init margin): **`ROW_B = 61,075,434,949,120`**.

---

## 4. Stage C: Strict Native-Coset `BOT6-FIRST`, `Lx = 32 + 6` Toeplitz, `[[A, B], [C, A]]` Graeffe & `v = 2^34` C2N (`ROW_C = 5,031,015,327,634,801`, `68.272%`)

- **`BOT6-FIRST` (`714 <= 720` ops/block, `191 <= 256` regs) + remaining layers (`[7, 6, 7, 6]` / `[7, 6, 6, 6]`):** Recomputed under `_meter_slice_loop(cnt, k == 7)` (incl. `+cnt` and `K7_SLICE_EXTRA = 4 * cnt`) plus explicit per-coset twiddle-build muls: `INF = 4,665,609,552,456` (`60.350` ops/w), `INH = 4,511,611,487,368` (`58.358` ops/w).
- **`GEO18` (`479` ops/pos, `87 <= 256` regs) & `GEO36` (`1,649` ops/pos, `123 <= 256` regs):** `GEO18_H = 2,057,290,334,784`, `EXT_SQ = 11,388,509,439,696`, `GEO36_HALF = 3,541,210,535,552`, `EXT2 = 12,564,433,510,288`.
- **Phase C1 (`C_GRAEFFE = 433,099,994,244,520`):** Initial `EXT2`, `31` steps of `11 * N1 + 10^5 + EXT2`, `1 * INF`, `+10^10`.
- **Phase C2 (`C_STEP1_C2N = 61,541,633,309,417`):** `v = 2^34`, `ell = 18,195,335,201`, unchunked Rader-257 Newton reciprocal (`N_NEWTON_BUF = 257 * 2^27`, `k <= 6`, hardened `RADER257_VEC = 257 * 33 = 8,481`, `newton_ops = 31,962,004,060,269`). Verified `4 * H_SUB < ell <= 5 * H_SUB` (`5` nonzero terms in `rev(Y^v M_1)`). Plus `INF + 2 * EXT_SQ + 10 * N1 + 10^12`.
- **Phase C3 (`C_LOOP = 4,514,007,783,309,696`):** `143` bit-0 (`2 * EXT_SQ + 15 * N1`) + `45` bit-1 (`2 * EXT_SQ + 19 * N1`).
- **Phase C4 (`C_EXIT = 22,265,916,771,168`, `C_SETUP = 10^11`):** `EXT_SQ + 20 * N1 + 2 * INF + 10^11`. Total **`ROW_C = 5,031,015,327,634,801`**.

---

## 5. Stage D: Moller Pure-Matrix HGCD (`moller3`, `M_info[j]` Direct) + 3-Coeff CRT3 Unwrap (`59` ops) + `2row_top` + 4-Row Outer CRT (`ROW_D = 2,275,431,290,979,864`, `30.877%`)

### 5.1 Moller Pure-Matrix HGCD (`_hgcd3_moller`, Returning `Ro` Only) & `2row_top`
- **Internal recursive `nd[j]` (`j = 8..34`, `M_j = 2^{j-2}` for `j <= 32`, `2^31` for `j = 33`, `257 * 2^{j-10}` for `j = 34`):**
  1. Direct schedule sizing: passes `j_lvl` explicitly and pins **`Mr = M_info[j_lvl][0]`** (never `bit_length()` doubling, which doubled `Mr -> 2*M_j` at every depth `d >= 2` when `n_in in {2^j - 1, 2^j}`!). Child 1 (`nd[j - 1]`) calls `hgcd3_moller` on `(a[s1:], b[s1:])` with **`n1 = kt`** (`s1 = max(0, da - kt)`), guaranteeing **`Mr_c1 == M_{j-1}` (`ratio == 1.0`)** at **all** depths `d = 0, 1, 2, 3` (verified algebraically for `j = 8..34` and dynamically on `j = 8, 9, 10` in Appendix A), returning `R1` only.
  2. Apply 1 (`t1`): evaluates `(r0, r1) = R1 * (a, b) mod (X^{3Mr} - i X^{2Mr} - X^{Mr} + i)` using the `4M+1 -> M` 3-row fold (`_fold3_from_4M`, `30*M + 4` for `(a, b)`, explicitly folding `p[4*M]` into `a0` via `X^{4M} == 1`, minus `add_r = 8*M`) plus exact **`O(1)` 3-coeff CRT3 unwrap** (`_unwrap_crt3_3coeff`: `r0: X^{3M}, X^{3M+1}` and `r1: X^{3M}` via `p_{3M+t} = I4 * (y[t] - p_t) mod p`, `_OpC`-metered strictly at **`59` ops/node** = `19 ld + 14 mul + 14 add + 12 st`). Under normal quotients (`H-NORMAL`), `d >= 2` yields `deg(r0_ex) <= 3*Mr + 1` and `deg(r1_ex) <= 3*Mr` (adding `+3` words = `+96` B to `r` above `6*BM` for `j <= 33`, reflected in `sim_D`, zero `OUT_PK` impact), recovered bit-exact after `_unwrap_crt3_3coeff`. Cost: `m1_r1 + 4*(c0+c1+c2) + (T1_LIN_R if is_r else T1_LIN_H) * M`.
  3. Quotient step (`Branch A` coeff-domain and `B-1` `Branch B` unfused NTT-domain `q_hat`): `q, rem = pdivmod(r0, r1); if pdeg(q) > 1: return ("ABORT", -1, -1); R1 = Q * R1`. Branch A uses direct **coeff-domain** `deg-1 divmod(3M+1, 3M)` (`midQ_only = 21*M + 390`, `inv_mod = 381`) + `-q * R1[1][c] + R1[0][c]` (`qmul_e = 14*M + 14`, handling `len(R1q) == M + 1` cleanly without NTT wraparound; `_OpC`-metered at `47.625*M` at `M = 32`, `41.312*M` at smallest real `M_8 = 64`, `39.698*M` at `M = 86`, all strictly `<= 32 * 2^{j-1}` = `63.751*M` at `j = 34` and `64.000*M` elsewhere). Branch B (`B-1`) performs the **unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero extra arena memory): `26*M + 5` (`1D Real`, `j = 8..32` and real rows `0, 1` of `j = 33`), `36*M + 8` (`1D Herm 4m`, `_fp2_mul_4m`), and `40*M + 8` (`1D Herm 3m`, real Karatsuba `_fp2_m3_op` = `4 mul + 5 add = 9` ops; `T2_LIN_H = 124` in `r = 10` is strictly `4m`, `j = 34` drops both `M1r0, M1r1`, and `2D_fp` is N/A since `J_MAX = 34 < 49`). Measured `{M: (midQ_only, qmul_e, u1r, u1h4, u1h3)}` table: `{32: (1062, 462, 837, 1160, 1288), 64: (1734, 910, 1669, 2312, 2568), 86: (2196, 1218, 2241, 3104, 3448), 128: (3078, 1806, 3333, 4616, 5128), 256: (5766, 3598, 6661, 9224, 10248), 512: (11142, 7182, 13317, 18440, 20488)}`. Verified `midQ_only + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..34` (`47*M+395 <= 68*M` Real; `57*M+398 <= lump[j] + 4*M - 1` Herm `4m`; `61*M+398 <= lump[j]` alone Herm `3m`). Derived base-case `j = 7` worst case (`MAJOR-A`): `_b7_wc = 98,208 <= 196,608 = node_D[7]`.
  4. Child 2 (`nd[j - 1]`): calls `hgcd3_moller` on `(r0[s2:], r1[s2:])` with `n2 = 2 * rd`, returning `R2` only (no Apply 2).
  5. MatMul (`t2`): `Ro = R2 * R1 mod (X^{2Mr} - 1)` (2-row CRT, verified strictly aliasing-free). Cost: `m2_r2 + m1_r2 + 4*(c0+c1) + (T2_LIN_R if is_r else T2_LIN_H) * M`.
  - **`j = 33` (`M_33 = 2^31`):** `c0, c1` remain in `F_p`; Row 2 (`X^{2^31} - i`) and Row 3 (`X^{2^31} + i`) use `W_{2^33} = C33 * u`, `C33_neg * u` in `F_{p^2}` via pure-`F_p` even/odd split (`c2 = c3 = 2 * cr_d(2^30) + 9 * M_33`, `c0 = 149,829,193,793`, `c1 = 151,976,677,441`, `c2 = c3 = 166,178,857,090`).
  - **`j = 34` (`M_34 = 257 * 2^24`):** `4 * M_34 = 257 * 2^26 | P^2 - 1` (`2^26 <= 2^32`, no `W_{2^33}` split); `Rader-257` billed at `ODD_C[257] = 33.0` (`RADER257_VEC = 8,481`).
  - Top node costs (`k_max = 7`, `e7 = 0`, `K7_SLICE_EXTRA = 4`, `node_D[7] = 196,608`):
    - `node_D[31] = 23,838,068,179,936`, `node_D[32] = 50,326,408,138,720`, `node_D[33] = 106,316,882,160,104`, `node_D[34] = 230,673,029,616,592`.
- **Outer loop (`46` windows, `80` lower chunks, `rem_deg = 188`):**
  1. `Ro` 4-row pre-fold & forward NTT (`out_M_ntt = 16 * BM_34` on `lo`, `out_M_coeff = 8 * BM_34` on `hi` freed immediately after): `RO_FOLD_4R * M + 4 * (c0 + c1 + c2 + c3)`.
  2. **`2row_top` (reusing `out_M_ntt` `{1, -1}` rows `0, 1` for `X^{2M} - 1`):** computes `(rt0, rt1) = Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` into `out_top = 4 * BM_34` on `hi`, verified `top_mgn == 0` (`deg <= 2*M - 1 < 2*M`). **`H-NORMAL` crossing-quotient caveat (threshold-slippage / Schwelleschluepfer):** if `deg(q_last) >= 2`, `deg(r0_end) = k + 2 >= 2*M` would wrap mod `X^{2M} - 1`; because the HGCD loop terminates before computing `q_cross`, an abnormal `deg(q_cross) >= 2` is NOT detected inside the loop and is charged inside `delta_norm = 0.001` (constructed `M = 64` counterexample in Appendix A; `Schlupfzahli` walk across all `46` outer windows gives `39 / 46 = 84.8%` tight at `<= 1` coeff headroom, `min_hd = 1`, `0` aliasing) with zero overrun of data-independent `N_MAX` or `FOOTPRINT`. Cost: `2*(c0+c1) + 2*(c0+c1) + (TOP2_LIN_R if is_r else TOP2_LIN_H + FOLD_EX_TOP2) * M` (always charged on every window, incl. `L_lo <= 0` where `Ro` rows `0, 1` are transformed in `2*(c0+c1)` + `RO_FOLD_4R*M`).
  3. **Lower chunks (`L_lo > 0`, `80` chunks, top-down `ci = n_ch - 1 .. 0`):** 4-row CRT `X^M - {1, -1, i, -i}` (`cap = 4 * M`), asserting `ch_len > 0 and (k + ch_len - 1) <= 4 * M` (`min_outer_hr == 5`). Writing chunk `ci` into `[ci*k .. ci*k + 2*k - 1)` only touches consumed high slots, while `out_top` (`4 * BM_34` on `hi`) holds `(rt0, rt1)` safely until added into `[L_lo .. L_lo + 2*M)` (strictly `< deg` since `L_lo + 2*M = deg - 2*M + 4 < deg`). Cost per chunk: `4*(c0+c1+c2+c3) + (OUT_LIN_4R_R if is_r else OUT_LIN_4R_H) * M`.

### 5.2 Complete `_OpC`-Metered Linear & `Rader-257` Budget Table (`4m` `F_{p^2}`)

| Constant | Budget (`* M` or `/ vec`) | `_OpC`-Metered Actual | Scope |
| --- | ---: | ---: | --- |
| `T1_LIN_R` (`moller3` + `59`-op uw) | `108` | `108.000` (`3,456 / 32`, incl. `30M+4` `4M+1` fold, `+8M` perm, `59`-op `_unwrap_crt3_3coeff`; `6,848 <= 6,912` at `M_8=64`) | Internal 3-row `t1` Real (`M = 32`) |
| `T1_LIN_H` (`moller3`, `4m` + `59`-op uw) | `140` | `136.756` (`11,761 / 86`, incl. `30M+4` `4M+1` fold, `+8M` perm, `59`-op `_unwrap_crt3_3coeff`) | Internal 3-row `t1` Herm (`M = 86`) |
| `divmod(3M+1,3M) + Q*R1` (Branch A) | `63.751` (`j=34`) / `64.0` | `47.625` (`M=32`), `41.312` (`M=64`), `39.698` (`M=86`) | Coeff-domain fused `deg-1` + `Q*R1` |
| `midQ_only + q_hat` Real (`B-1`, `u1r`) | `68.0` (`lump + 4M`) | `47*M + 395` (`26*M + 5` `q_hat`) | `j = 8..32` & real rows `0, 1` of `j = 33` |
| `midQ_only + q_hat` Herm `4m` (`B-1`, `u1h4`) | `67.751` (`j=34`) / `68.0` | `57*M + 398` (`36*M + 8` `q_hat`, `_fp2_mul_4m`) | `j = 33..34` (`T2_LIN_H = 124` is `4m`) |
| `midQ_only + q_hat` Herm `3m` (`B-1`, `u1h3`) | `63.751` (`j=34`) / `64.0` | `61*M + 398` (`40*M + 8` `q_hat`, `_fp2_m3_op`) | Metered primitive check (`4 mul + 5 add = 9`) |
| `T2_LIN_R` | `84` | `80.000` (incl. `+8M` perm) | Internal 2-row `t2` Real (`M = 32`) |
| `T2_LIN_H` (`4m`) | `124` | `120.012` (incl. `+8M` perm) | Internal 2-row `t2` Herm (`M = 86`) |
| `OUT_LIN_R` / `OUT_LIN_H` | `120` / `162` | `110.031` / `140.023` (`4m`) | 1D 3-row reference (`M = 32` / `86`) |
| `RO_FOLD_4R` | `72` | `44.031` Real / `44.012` Herm | 4-row `Ro` pre-fold (`4` entries, len `2M-2`) |
| `OUT_LIN_4R_R` | `152` | `144.062` (`4,610 / 32`) | 4-row outer Real (`len = 4M - 5`) |
| `OUT_LIN_4R_H` (`4m`) | `192` | `184.035` (`M = 86`) | 4-row outer Herm (`M = 86`) |
| `TOP2_LIN_R` (`+ FOLD_EX_TOP2=2`) | `76` (+ `2`) | `76.000` (`2,432 / 32`, incl. `20M` fold & `+16M` `out_top` add) | Outer `2row_top` Real (`M = 32`) |
| `TOP2_LIN_H` (`4m`, `+ FOLD_EX_TOP2=2`) | `98` (+ `2`) | `96.012` (`8,257 / 86`, incl. `20M` fold & `+16M` `out_top` add) | Outer `2row_top` Herm (`M = 86`) |
| `ODD_C_R257_REAL` | `30.0` (`7,710`) | `7,414` fwd / `7,418` inv (`ctrl = 181`) | Real `Rader-257` slices (DC/Nyquist) |
| `ODD_C[257]` (`RADER257_VEC`) | `33.0` (`8,481` / `16,962`) | `16,678` fwd / `16,553` inv (`ctrl = 181`) | `F_{p^2}` `Rader-257` slices (Stage C + `j=34`) |

### 5.3 Stage D Batch-Width Evidence (`H-BATCH-2`) & `cnt = 1` Sensitivities

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `11` calls, `6..6` (`deg-60`: `4` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` (`Q @ R1`) | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity (`cnt = 2 -> 1`, exact margin `MGN = (T_CLAIM - t_raw) + (M_CLAIM - m_raw) = 0.0018092` b):*
- **Streaming `k = 7, cnt = 2` disclosure vs `k <= 6, cnt = 2`:** In `make_c_row`, Stage D `j = 8..33` streams **one slice at a time** (`128 data + 127 twiddles + 1 temp = 256 <= 256` field regs, independent of `cnt`, zero simultaneous register-resident `k = 7, cnt >= 2`, paying `128 ld + 128 st + 1,344 = 1,600` ops/slice + `OB_CONST[7] = 269` + `loop_ctrl(2) = 13` + `K7_SLICE_EXTRA * 2 = 8`). Restricting power-of-two `j = 8..33` to `k <= 6` at `cnt = 2` gives `ROW_D_K6_CNT2 = 2,352,227,926,095,816` (`+76,796,635,115,952` ops, `+0.01496` b, `t_k6_cnt2 = 43.990700`, raw norm `67.16313`, margined `67.16494`).
- **`cnt = 1, k <= 7`**: `ROW_D_CNT1_K7 = 2,497,665,672,267,240` (`+222,234,381,287,376` ops, `t_cnt1_k7 = 44.018607`, raw norm `67.19103`, margined `67.19284`, exceeding `67.14998` and rival `#1` `67.15250`).
- **`cnt = 1, k <= 6`**: `ROW_D_CNT1_K6 = 2,620,108,150,611,344` (`+344,676,859,631,480` ops, `t_cnt1_k6 = 44.041690`, raw norm `67.21412`, margined `67.21593`, exceeding `67.14998` and rival `#1` `67.15250`).
- *(Transparency note: adding R1's redundant `extra_k7 = 127/128` surcharge on top of `OB_CONST[7] = 269` and `K7_SLICE_EXTRA = 4` yields `N_MAX = 7,394,261,517,361,131`, `t_raw = 43.98062`, norm `~67.15485`.)*

Because toy `hgcd3` measures dataflow simultaneity only rather than full-scale `j = 8..34` scheduling or memory co-residency, `H-BATCH-2` is disclosed as a score-critical heuristic.

---

## 6. Stages E, F, G, Success Probability (`0.39199`), and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 1,796,513,085,034`, `0.024%`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= deg(h) <= Z = 64`), `T_max = 512` trials, rejection-capped `64` masked `255`-bit draws (`eps_coin_E <= 512 * 2^-64 = 2^-55`). Worst-case ops `<= 512 * 1.2e7 = 6.144e9 << 10^11`; `eps_cz <= Pr[Binomial(512, (P-1)/(2P)) < 63] < 2^-240`.
- **Stage F (`ROW_F = 1,696,512,081,920`):** `2^31` lifts at `790` ops/lift including all `101` literal loads per `L(W)` call.
- **Stage G (`ROW_G = 1,003,114`, `F-COST-04`):** `6 * 377 = 2262` inv-fifth muls + `2 * 426 = 852` verify + `1,000,000` offline literal-derivation charge (`>> 32,148`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap & live `d0 - d1 > 1` guards (`M-2`):** Every Stage D step inside `hgcd3_moller` returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` and enforces `deg(q) <= 1` and `d0 - d1 <= 1` across all four guard classes (base-loop & base-exit, recursive depth-1 pre-CRT3 after `R1` and `R2`, post-unwrap early-return/main & inline `midQ`, and post-midQ early-return/main), plus every Stage E entry checks `deg(h) <= 64` and `trials <= 512`. Any failure returns `ABORT` immediately without exceeding `N_MAX` or `FOOTPRINT`, with non-vacuous direct unit tests in Appendix A (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r10-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `1 - exp(-1/2) - 0.00037 = 0.393099340287...`).
- **Scope & rationale:** Fixed deployed Orchard/Pallas `r = 10` polynomial along bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:** Organizer-executed `experiments/exp_r10_probe.py` (`r10-symmetric-pair-lowbyte-probe`) pins `(P, MDS, RC_18)` SHA-256 (`042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7`), verifies `257`-arith + `101`-load `L(W)` bit-for-bit on all `256` trials (the 8-bit hit rate `91/256` is strictly a line-program parity sanity check, separate from the degree-16/64 Pallas calibrations), and runs replay-bound `t_idx < 64` deg-`16` Pallas QR-root calibration (`deg16_qr_hit`, `deg16_qr_count`; keys omitted for `t_idx >= 64` per numeric schema with zero `null` inside `observations`). For `64` trials, theoretical Poisson(1/2) standard errors are `SE(mean) = sqrt(0.5/64) = 0.0884` and `SE(hit_rate) = sqrt(0.39347*0.60653/64) = 0.0611` (wider than the `0.0057` mean-rate margin above `0.4943`); on local synthetic test seed: `22/64 = 0.3438`, `mean_qr = 0.3750`, histogram `{0: 42, 1: 20, 2: 2}`, `SE_sample = 0.0686`, `-1.41 sigma` (varies with organizer seeds).
- **Limitations & sensitivity:** Unproved for fixed degree `5^16`. If mean QR-root rate fell below `0.4943` (`1.14%` deficit), `K = 2` centres (`+1.0` bit time, 0 memory) would be required.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality & `moller3` Cancellation)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `moller3`/`2row_top` degree overflow (`deg(R1*(a,b)) >= 3*Mr` or `deg(Ro*(a_top,b_top)) >= 2*M`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001`; abnormal events trigger deterministic `ABORT` within `N_MAX` and `FOOTPRINT`.
- **Scope & rationale:** Generic uniform monic pairs have abnormal-quotient probability `<= m / p < 2^-217 << 0.001`.
- **Empirical evidence:** Replay-bound `t_idx < 32` deg-`(64, 63)` Pallas Euclidean calibration in `experiments/exp_r10_probe.py` (`deg64_abn_steps`, `deg64_euclid_steps`; keys omitted for `t_idx >= 32` per numeric schema with zero `null` inside `observations`; `0/2048` abnormal quotients on local synthetic test seed, varies with organizer seeds) plus Appendix A `hgcd3_moller` verification across depths `d = 0, 1, 2, 3` on `j = 8, 9, 10` (`n_in in {2*k, k, 2^j - 1, 2^j}`, `Mr == M_info[j_lvl][0]`, 3-coeff CRT3 unwrap `59` ops/node, `a[4M]` + `R1q[M]` folds, live `deg(q) > 1` and `d0 - d1 > 1` `ABORT` guards across all 4 guard classes, `Schwelleschluepfer` `M = 64` counterexample, `Schlupfzahli` `39/46` tight / `0` aliasing, `top_mgn == 0`).
- **Limitations & sensitivity:** Unproved for fixed degree `5^16`. If `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

**Unconditional error bounds:** `delta_inv <= (N1 * 2^32 * m + 2 m) / P < 2^-148`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_cz < 2^-240`. Combining outward-rounded `q = 0.3930`: `0.3930 - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 9,912,786,616,320` B)
A `9,238`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * 32 * N1 = 9,895,604,649,984` B (attained at Stage C squaring 4-buffer peak).
- Stage C Graeffe peak: `4,947,802,324,992` B (`2.0 * B_N1`).
- Stage C Step-1 C2N peak (`v = 2^34`, `N_NEWTON_BUF = 257 * 2^27`): `7,737,666,241,568` B (`< POOL_CAP`).
- Stage D internal recursive peak (`j = 26..34`, incl. `+96` B = `+3` words on `j{j}_r` at `j <= 33` for `len(r0) <= 3*M + 2, len(r1) <= 3*M + 1`, and **`m-1` `1D M1r2_t = 4*BM` push/pop on `hi` across all `j = 26..34`**): `8,798,240,506,528` B (`88.9106%` of `POOL_CAP`, strictly below `OUT_PK`).
- Stage D 4-row outer CRT pre-transform (`out_M_ntt = 16 * BM_34` on `lo`, `out_M_coeff = 8 * BM_34` + `out_row_pre = 2 * BM_34` strictly on `hi`): **`PRETX_PK = 8,535,173,758,976` B (`86.2522%` of `POOL_CAP`)**.
- `out_M_coeff` is freed via `pop_hi` immediately after forward NTT, then `out_top = 4 * BM_34` is pushed on `hi` for `2row_top` (`2 * B_N1 + 26 * BM_34`) and held safely across the top-down chunk loop alongside `out_in (4*BM_34) + out_acc (8*BM_34) + out_row (2*BM_34)`.
- Stage D 4-row outer CRT + `out_top` peak: **`OUT_PK = 2 * B_N1 + 34 * BM_34 = 9,638,980,354,048` B (`97.4067%` of `POOL_CAP`, `256.62 GB` headroom)**, ending `lo_b == hi_b == 0`.
- `LO_PIN` sensitivity (pinning `out_M_coeff = 8 * BM_34` underneath `out_M_ntt` on `lo`, `42 * BM_34`): `10,742,786,949,120` B (`108.5612% > POOL_CAP`).
- `SLAB_D = 2^34 = 17,179,869,184` B strictly bounds both `SLAB_PEAK_J25 + 96*18 = 12,616,439,488` B (`73.44%`, additive upper bound across `j = 8..25` plus `2` GiB scratch/table reservation) and the LIFO-exact `1D M1r2_t` subtree peak `SUB_PK_M1R2 + 2 GiB = 11,811,149,408` B (`68.75%`; `SUB_PK_M1R2 = 9,663,665,760` B, verified by `run_sub_arena(18) == _sub_pk_ind(18)`). Inside the `2` GiB reservation, itemized `TBL_BYTES_ITEMIZED = 50,912` B (`< 0.01%`): `Z257` `F_{p^2}` table (`16,448` B; `j = 48` and factor `43` are N/A since `J_MAX = 34 < 42 < 48`), `Rader-257` kernel (`16,448` B), `GEO18`/`GEO36` constants (`10,784` B), `ob128` twiddles (`4,064` B), `BOT6` twiddles (`2,016` B), `32` primitive roots (`1,024` B), and `j = 33` split roots (`128` B).
- `CODE_REGS = 2^21 = 2,097,152` B covers code, `387`-word register file, `101` `L(W)` literals, `GEO18`/`GEO36`, `ob64`/`ob128`, `BOT6`, and `Rader-257` real/`F_{p^2}` straight-line bodies and straight-line Fermat `P - 2` (`330` words = `10,560` B, `MAJOR-A`: `907,424` B = `43.27%` shared / `1,370,464` B = `65.35%` `2x`-inlined `< 2,097,152` B, asserted in Appendix A).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r10_probe.py`)

`experiments/exp_r10_probe.py` (`r10-symmetric-pair-lowbyte-probe`, `25,595` B, total `experiments/` `<= 65,536` B, `<= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`, up to `8 <= 16` numeric observations, out-of-scope calibration keys omitted with zero `null` inside `observations`) pins `(P, MDS, RC_18)` SHA-256 (`042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7`), cross-checks `257`-arith + `101`-load `L(W)` on all `256` trials, runs the 8-bit line-program parity sanity check (`91/256` on local synthetic test seed, separate from the degree-16/64 Pallas calibrations), runs replay-bound `_run_cal` (`t_idx < 64` deg-16 QR roots, `t_idx < 32` deg-(64, 63) Euclid normality), and executes instrumented internal recursive 3-row `hgcd3` on `t_idx == 0` (`hgcd_min_bw = 2`, key omitted on `t_idx >= 1`; outer loop uses `2row_top` + 4-row CRT `X^M - {1, -1, i, -i}`).

---

## Appendix A. Self-Contained Verification Script

```python
# Appendix A: Self-contained Python 3.12 verification script for poseidon-orchard-r10-prefix-v1 (R5)
import functools
import hashlib
import json
import math
import random
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from verifier.poseidon import P, digest, parameters

R = 10
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
T_CLAIM, M_CLAIM, NORM_CLAIM = "43.97655", "43.17343", "67.14998"
assert C_NORM == 426 and D_DEG == 152_587_890_625 and M_DEG == 76_293_945_312
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and math.gcd(5, P - 1) == 1 and (P + 1) % 257 == 0
assert (P * P - 1) % ((1 << 33) * 3 * 257) == 0
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46
assert (Q_ODD >> 94) == (1 << 128)
BETA = 5
assert pow(BETA, (P - 1) // 2, P) == P - 1
_INV2 = (P + 1) // 2

def inv_mod(a): return pow(a % P, P - 2, P)
def sqrt_fp(a):
    a %= P
    if a == 0: return 0
    assert pow(a, (P - 1) // 2, P) == 1
    q, s = P - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1: z += 1
    mm, cc, tt, rr = s, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while tt != 1:
        i, t2 = 1, (tt * tt) % P
        while t2 != 1: t2 = (t2 * t2) % P; i += 1
        b = pow(cc, 1 << (mm - i - 1), P)
        mm, cc, tt, rr = i, (b * b) % P, (tt * b * b) % P, (rr * b) % P
    return rr
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
def fp2_pow(a, e):
    r = (1, 0)
    while e > 0:
        if e & 1: r = fp2_mul(r, a)
        a = fp2_mul(a, a); e >>= 1
    return r
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    iv = inv_mod(B[0][0] * B[1][1] - B[0][1] * B[1][0])
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
def prim_fp(n):
    assert (P - 1) % n == 0
    facs = []; t, d = n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError(f"no primitive {n}-th root")

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# Derived per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA = 4 (m-1 closure):
def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC(); op.ctrl += 1
    for _ in range(cnt // 8):
        op.ctrl += 3 + 8
        if is_k7: op.ctrl += 8 * 4
    op.ctrl += 2
    for _ in range(cnt % 8):
        op.ctrl += 3 + 1
        if is_k7: op.ctrl += 4
    op.ctrl += 2
    return op.ctrl
K7_SLICE_EXTRA = 4
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

# --- 1. Bypass line, a_D != 0, 257-arith + 101-load L(W), and OpMeter ---
RC_ALL, MDS = parameters()
CONSTS = {i: RC_ALL[i] for i in range(4 + R)}
for i in range(60, 64): CONSTS[i] = RC_ALL[i]
INV5 = pow(5, -1, P - 1)
c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
inv_det = inv_mod(A0[1] * B0[2] - A0[2] * B0[1])
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P; d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])
def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

_h = list(st_w)
for _ in range(2): _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
for _ in range(R): _h = mat_vec(MDS, [pow(_h[0], 5, P), 0, 0])
for _ in range(4): _h = mat_vec(MDS, [pow(x, 5, P) for x in _h])
A_D_LEAD = _h[0]
assert A_D_LEAD != 0 and (D_DEG * A_D_LEAD) % P != 0

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0]); carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]
M_curr, sparse = [list(row) for row in MDS], [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    sparse[k] = (
        M_curr[0][0],
        (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P,
        (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P,
        M_curr[1][0], M_curr[2][0],
    )
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr
s0_list = [1]
for k in range(R): s0_list.append((sparse[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse[0][1])) % P; s2 = (s0_list[1] * inv_mod(sparse[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]; s0_k5 = pow(s0_k, 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(s0_k)) % P, (w0 * s1 * inv_mod(s0_next)) % P,
        (w1 * s2 * inv_mod(s0_next)) % P, (v0 * s0_k5 * inv_mod(s1)) % P, (v1 * s0_k5 * inv_mod(s2)) % P,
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
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P; r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P

def eval_L_r10(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls; x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3; s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
    muls += 9; adds += 6
    for k, (ck, w0, w1, v0, v1) in enumerate(scaled_partial):
        t = p5((s[0] + ck) % P); adds += 1; lds += 1; y1, y2 = s[1], s[2]
        if k == 0:
            assert w0 == 1 and w1 == 1
            s0_n = (t + y1 + y2) % P; adds += 2
        else:
            s0_n = (t + w0 * y1 + w1 * y2) % P; lds += 2; muls += 2; adds += 2
        s = [s0_n, (v0 * t + y1) % P, (v1 * t + y2) % P]; lds += 2; muls += 2; adds += 2
    for rc_r, M_r in ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + rc_63_p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(10002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r10(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (100, 157, 101)
L_ARITH, L_CONST_LOADS = n_add + n_mul, n_ld
assert L_ARITH == 257 and L_CONST_LOADS == 101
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
assert len(_L_lits) == L_CONST_LOADS == 101 and len(set(_L_lits)) == 93 and all(x not in (0, 1) for x in _L_lits)

INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
INV5_MULS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert INV_MUL_OPS == 330 and INV5_MULS == 377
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
_du, _dv = B0[0] % P, (P - A0[0]) % P
_cv = opm.a(opm.a(opm.m(A0[0], _U0), opm.m(B0[0], _V0)), _K0[0])
_d1 = opm.a(opm.m(A0[1], _du), opm.m(B0[1], _dv)); _d2 = opm.a(opm.m(A0[2], _du), opm.m(B0[2], _dv))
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
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k+1]), opm.iv(_s1), opm.iv(_s2)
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
PREPROC_TOTAL_OPS = opm.add + opm.mul + opm.inv_muls + 54 + 9 + 108 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (329, 878, 75, 24750)
assert PREPROC_TOTAL_OPS == 32148 < 252_000 < 1_000_000
assert (_U0, _V0, _du, _dv, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, du, dv, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
_blob = json.dumps({"P": P, "MDS": MDS, "RC_18": [CONSTS[i] for i in (*range(4 + R), *range(60, 64))]}, separators=(",", ":")).encode()
assert hashlib.sha256(_blob).hexdigest() == "042264ac981c37e9183a8448f0e9158b8e55d752ff52f9f3859af98d83b926a7"

# --- 2. Stage B 36 QR cosets of H' = 2^31 & Stage C O1/O2 coset distinctness ---
K_COS, H_SUB, H_HALF = 18, 1 << 32, 1 << 31
N1 = K_COS * H_SUB
assert N1 == 77_309_411_328 and N1 >= M_DEG + 1
for s in range(32):
    rs = pow(4, H_HALF << s, P)
    for d in range(1, 36):
        v = pow(rs, d, P); assert v != 1 and v != P - 1
for d in range(1, 18):
    assert pow(4, (1 << 63) * d, P) != 1 and (pow(5, H_SUB, P) * pow(4, (1 << 63) * d, P)) % P != 1
assert pow(5, H_SUB, P) != 1

# --- 3. Native-Coset BOT6-FIRST (X^h - u_k^h), Lx=32+6 Toeplitz, & end-to-end Mont(A, A) ---
def _br(x, b):
    r = 0
    for _ in range(b): r = (r << 1) | (x & 1); x >>= 1
    return r
def native_fwd_bot6_first(coeffs, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64 = pow(W_h, h // 64, P); n_blk = h // 64
    buf = list(coeffs); ops_bot = 0
    u_step = pow(u_k, n_blk, P); u_pows = [pow(u_step, j, P) for j in range(64)]
    for j1 in range(n_blk):
        blk = [buf[j1]] + [(buf[j1 + j0 * n_blk] * u_pows[j0]) % P for j0 in range(1, 64)]; ops_bot += 63
        m = 64
        while m >= 2:
            half = m >> 1; wm = pow(W_64, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    blk[k + j] = (u + v) % P; d = (u - v) % P
                    if j == 0: blk[k + j + half] = d; ops_bot += 2
                    else: blk[k + j + half] = (d * wk) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m = half
        for t in range(64): buf[j1 + t * n_blk] = blk[t]
    ops_rem = 0
    for t in range(64):
        def crt_dif(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1; r = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]; tv = (r * v) % P
                arr[off + q] = (u + tv) % P; arr[off + q + half] = (u - tv) % P; ops_rem += 3
            crt_dif(arr, off, half, eu >> 1, ew >> 1)
            crt_dif(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dif(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    return buf, ops_bot // n_blk, ops_rem
def native_inv_bot6_first_scaled(vals, u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); W_64_i = inv_mod(pow(W_h, h // 64, P)); n_blk = h // 64
    buf = list(vals); ops_rem = 0
    for t in range(64):
        def crt_dit(arr, off, size, eu, ew):
            nonlocal ops_rem
            if size == 1: return
            half = size >> 1
            crt_dit(arr, off, half, eu >> 1, ew >> 1)
            crt_dit(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
            r_inv = inv_mod((pow(u_k, eu, P) * pow(W_h, ew, P)) % P)
            for q in range(half):
                u, v = arr[off + q], arr[off + q + half]
                arr[off + q] = (u + v) % P; arr[off + q + half] = ((u - v) * r_inv) % P; ops_rem += 3
        sub = [buf[j1 + t * n_blk] for j1 in range(n_blk)]
        crt_dit(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): buf[j1 + t * n_blk] = sub[j1]
    u_step_i = inv_mod(pow(u_k, n_blk, P)); u_pows_i = [pow(u_step_i, j, P) for j in range(64)]
    ops_bot = 0
    for j1 in range(n_blk):
        blk = [buf[j1 + t * n_blk] for t in range(64)]
        m = 2
        while m <= 64:
            half = m >> 1; wm = pow(W_64_i, 64 // m, P)
            for k in range(0, 64, m):
                wk = 1
                for j in range(half):
                    u, v = blk[k + j], blk[k + j + half]
                    if j == 0: blk[k + j] = (u + v) % P; blk[k + j + half] = (u - v) % P; ops_bot += 2
                    else:
                        tv = (v * wk) % P; blk[k + j] = (u + tv) % P; blk[k + j + half] = (u - tv) % P; ops_bot += 3
                    wk = (wk * wm) % P
            m <<= 1
        buf[j1] = blk[0]
        for j0 in range(1, 64): buf[j1 + j0 * n_blk] = (blk[j0] * u_pows_i[j0]) % P; ops_bot += 1
    return buf, ops_bot // n_blk, ops_rem
def native_eval_points(u_k, h_bits):
    h = 1 << h_bits; W_h = prim_fp(h); n_blk = h // 64; pts = [0] * h
    for t in range(64):
        def rec(arr, off, size, eu, ew):
            if size == 1: arr[off] = (pow(u_k, eu, P) * pow(W_h, ew, P)) % P; return
            half = size >> 1
            if size == 2: rec(arr, off, 1, eu, ew); rec(arr, off + 1, 1, eu, ew + (h >> 1))
            else: rec(arr, off, half, eu >> 1, ew >> 1); rec(arr, off + half, half, eu >> 1, (ew + (h >> 1)) >> 1)
        sub = [0] * n_blk; rec(sub, 0, n_blk, n_blk >> 1, _br(t, 6) * (n_blk >> 1))
        for j1 in range(n_blk): pts[j1 + t * n_blk] = sub[j1]
    return pts
def heval(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
def pmod_x_h_c(poly, h, c):
    out = [0] * h
    for i, a in enumerate(poly):
        q, r = divmod(i, h); out[r] = (out[r] + a * pow(c, q, P)) % P
    return out
def pmul_exact(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o

W32 = prim_fp(32); INV32 = inv_mod(32)
def dif32_full(x):
    buf = list(x); m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                buf[k + j] = (u + v) % P; buf[k + j + h] = ((u - v) * wk) % P; wk = (wk * wm) % P
        m = h
    return buf
def dif32_pruned(a18):
    buf = list(a18) + [0] * 14; nz = [i < 18 for i in range(32)]; ops = 0; m = 32
    while m >= 2:
        h = m >> 1; wm = pow(W32, 32 // m, P)
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nz[k + j], nz[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu and nv:
                    buf[k + j] = (u + v) % P; d = (u - v) % P; ops += 2
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                elif nu:
                    buf[k + j] = u; buf[k + j + h] = u if j == 0 else (u * wk) % P; ops += (0 if j == 0 else 1)
                elif nv:
                    buf[k + j] = v; d = (P - v) % P; ops += 1
                    buf[k + j + h] = d if j == 0 else (d * wk) % P; ops += (0 if j == 0 else 1)
                nz[k + j] = nz[k + j + h] = (nu or nv); wk = (wk * wm) % P
        m = h
    return buf, ops
_out_set = set(range(17, 32)) | {0, 1, 2}
_need32 = {}; _nl = [i in _out_set for i in range(32)]; _m = 32
while _m >= 2:
    _h = _m >> 1; _need32[_m] = list(_nl); _pv = [False] * 32
    for _k in range(0, 32, _m):
        for _j in range(_h):
            if _nl[_k + _j] or _nl[_k + _j + _h]: _pv[_k + _j] = _pv[_k + _j + _h] = True
    _nl = _pv; _m = _h
def dit32_pruned(freq):
    buf = list(freq); ops = 0; m = 2
    while m <= 32:
        h = m >> 1; wm = pow(W32, (32 - 32 // m) % 32, P); nl = _need32[m]
        for k in range(0, 32, m):
            wk = 1
            for j in range(h):
                nu, nv = nl[k + j], nl[k + j + h]; u, v = buf[k + j], buf[k + j + h]
                if nu or nv:
                    tv = v if j == 0 else (v * wk) % P
                    if j != 0: ops += 1
                    if nu: buf[k + j] = (u + tv) % P; ops += 1
                    if nv: buf[k + j + h] = (u - tv) % P; ops += 1
                wk = (wk * wm) % P
        m <<= 1
    return buf, ops
def toep18_lx32(h35, a18):
    Bh = [(x * INV32) % P for x in dif32_full(h35[:32])]
    Ah, fo = dif32_pruned(a18); c, io = dit32_pruned([(Ah[i] * Bh[i]) % P for i in range(32)])
    y = [c[(t + 17) % 32] for t in range(18)]
    y[15] = (y[15] + a18[0] * (h35[32] - h35[0])) % P
    y[16] = (y[16] + a18[0] * (h35[33] - h35[1]) + a18[1] * (h35[32] - h35[0])) % P
    y[17] = (y[17] + a18[0] * (h35[34] - h35[2]) + a18[1] * (h35[33] - h35[1]) + a18[2] * (h35[32] - h35[0])) % P
    assert fo == 181 and io == 195; return y
GEO18_POS = 181 + 32 + 195 + 12 + 36 + 3 + 20
assert GEO18_POS == 479

h_t, hb_t = 256, 8; inv_h_t = inv_mod(h_t)
for u_chk in (1, 5):
    pc = [rng.randrange(P) for _ in range(h_t)]
    fv, fb, _ = native_fwd_bot6_first(pc, u_chk, hb_t)
    rc_s, ib, _ = native_inv_bot6_first_scaled(fv, u_chk, hb_t)
    assert [(x * inv_h_t) % P for x in rc_s] == pc and fb == ib == 576 and fb + 128 + 10 == 714 <= 720
    assert set(native_eval_points(u_chk, hb_t)) == {(u_chk * pow(prim_fp(h_t), i, P)) % P for i in range(h_t)}

r_step_t = pow(4, 1 << 20, P); w_sh_t = pow(5, 1 << 20, P)
u_o1 = [pow(r_step_t, k, P) for k in range(18)]; u_o2 = [(w_sh_t * x) % P for x in u_o1]
x_h = [pow(u, h_t, P) for u in u_o1]; y_h = [pow(v, h_t, P) for v in u_o2]
r_h = pow(r_step_t, h_t, P); w_h = pow(w_sh_t, h_t, P)
M1_y = [1] * 18; M2_x = [1] * 18; in12 = [1] * 18; in21 = [1] * 18
for i in range(18):
    for j in range(18):
        M1_y[i] = (M1_y[i] * (y_h[i] - x_h[j])) % P; M2_x[i] = (M2_x[i] * (x_h[i] - y_h[j])) % P
        if i != j: in12[i] = (in12[i] * (x_h[i] - x_h[j])) % P; in21[i] = (in21[i] * (y_h[i] - y_h[j])) % P
    in12[i] = inv_mod(in12[i]); in21[i] = inv_mod(in21[i])
h12_k = [inv_mod((w_h * pow(r_h, d - 17, P) - 1) % P) for d in range(35)]
h21_k = [inv_mod((pow(r_h, d - 17, P) - w_h) % P) for d in range(35)]
inv_rh = inv_mod(r_h)
G_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]; A_poly = [rng.randrange(P) for _ in range(18 * h_t - 5)]
G_o1_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
G_o2_c = [native_fwd_bot6_first(pmod_x_h_c(G_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
A_o1_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, x_h[k]), u_o1[k], hb_t)[0] for k in range(18)]
A_o2_c = [native_fwd_bot6_first(pmod_x_h_c(A_poly, h_t, y_h[k]), u_o2[k], hb_t)[0] for k in range(18)]
k1_c = [((-M2_x[k] * M2_x[k]) * in12[k] * inv_h_t * pow(inv_rh, k, P)) % P for k in range(18)]
G2_til = [inv_mod(M1_y[t]) for t in range(18)]
e2_til = [(M1_y[t] * in21[t] * inv_h_t * pow(inv_rh, t, P)) % P for t in range(18)]
for bit_b in (0, 1):
    A1_til = [[(A_o1_c[k][i] * inv_mod(M2_x[k])) % P for i in range(h_t)] for k in range(18)]
    A2_til = [[(A_o2_c[t][i] * inv_mod(M1_y[t])) % P for i in range(h_t)] for t in range(18)]
    x_o1 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o1[k], hb_t)[0] for k in range(18)] if bit_b else [[1] * h_t] * 18
    x_o2 = [native_fwd_bot6_first([0, 1] + [0] * (h_t - 2), u_o2[t], hb_t)[0] for t in range(18)] if bit_b else [[1] * h_t] * 18
    q_o1_s = [[(x_o1[k][i] * A1_til[k][i] * A1_til[k][i] * inv_mod(G_o1_c[k][i]) * k1_c[k]) % P for i in range(h_t)] for k in range(18)]
    q_o1_cf = [native_inv_bot6_first_scaled(q_o1_s[k], u_o1[k], hb_t)[0] for k in range(18)]
    q_o2_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h12_k, [q_o1_cf[k][pos] for k in range(18)])
        for t in range(18): q_o2_cf[t][pos] = out18[t]
    q_o2_ev = [native_fwd_bot6_first(q_o2_cf[t], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o2_til = [[(x_o2[t][i] * A2_til[t][i] * A2_til[t][i] + q_o2_ev[t][i] * G_o2_c[t][i] * G2_til[t]) % P for i in range(h_t)] for t in range(18)]
    Rnew_o2_cf = [native_inv_bot6_first_scaled([(Rnew_o2_til[t][i] * e2_til[t]) % P for i in range(h_t)], u_o2[t], hb_t)[0] for t in range(18)]
    Rnew_o1_cf = [[0] * h_t for _ in range(18)]
    for pos in range(h_t):
        out18 = toep18_lx32(h21_k, [Rnew_o2_cf[t][pos] for t in range(18)])
        for k in range(18): Rnew_o1_cf[k][pos] = out18[k]
    Rnew_o1_ev = [native_fwd_bot6_first(Rnew_o1_cf[k], u_o1[k], hb_t)[0] for k in range(18)]
    for k in range(18):
        for i in range(h_t):
            assert (M1_y[k] * M1_y[k] * Rnew_o2_til[k][i]) % P == (x_o2[k][i] * A_o2_c[k][i] * A_o2_c[k][i] + q_o2_ev[k][i] * M1_y[k] * G_o2_c[k][i]) % P
    z_r = rng.randrange(1, P); zh_r = pow(z_r, h_t, P); m1_zr = m2_zr = 1
    for j in range(18): m1_zr = (m1_zr * (zh_r - x_h[j])) % P; m2_zr = (m2_zr * (zh_r - y_h[j])) % P
    r_from_o1 = (m1_zr * sum((in12[k] * M2_x[k] * inv_mod(zh_r - x_h[k]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o1_ev[k], u_o1[k], hb_t)[0]], z_r)) % P for k in range(18))) % P
    r_from_o2 = (m2_zr * sum((in21[t] * M1_y[t] * inv_mod(zh_r - y_h[t]) * heval([((x * inv_h_t) % P) for x in native_inv_bot6_first_scaled(Rnew_o2_til[t], u_o2[t], hb_t)[0]], z_r)) % P for t in range(18))) % P
    a_zr = heval(A_poly, z_r); g_zr = heval(G_poly, z_r); zb = z_r if bit_b else 1
    q_zr = (m1_zr * sum((inv_mod(zh_r - x_h[k]) * heval([((x * pow(r_h, k, P)) % P) for x in q_o1_cf[k]], z_r)) % P for k in range(18))) % P
    assert r_from_o1 == r_from_o2 == (((zb * a_zr * a_zr + q_zr * g_zr) % P) * inv_mod(m1_zr)) % P

_cb = rng.randrange(1, P); _a_sh = pow(r_step_t, 18, P)
S0 = [(_cb * pow(r_step_t, k, P)) % P for k in range(18)]; S1 = [(_a_sh * x) % P for x in S0]
T0 = [(w_sh_t * x) % P for x in S0]; T1 = [(w_sh_t * x) % P for x in S1]; S_all = S0 + S1
w_S = [inv_mod(math.prod((S_all[i] - S_all[j]) % P for j in range(36) if j != i) % P) for i in range(36)]
MS_T0 = [math.prod((z - x) % P for x in S_all) % P for z in T0]; MS_T1 = [math.prod((z - x) % P for x in S_all) % P for z in T1]
_ri = inv_mod(r_step_t); _ic = inv_mod(_cb); _ia = inv_mod(_a_sh)
_hA = [inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - 1) % P) for d in range(35)]
_hBmA = [(inv_mod((w_sh_t * pow(r_step_t, d - 17, P) - _a_sh) % P) - _hA[d]) % P for d in range(35)]
_haCmA = [((_a_sh * inv_mod((w_sh_t * _a_sh * pow(r_step_t, d - 17, P) - 1) % P)) - _hA[d]) % P for d in range(35)]
_pl36 = [rng.randrange(P) for _ in range(36)]
_s0t = [(w_S[k] * heval(_pl36, S0[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_s1t = [(w_S[18 + k] * heval(_pl36, S1[k]) * pow(_ri, k, P) * _ic) % P for k in range(18)]
_p0 = toep18_lx32(_hA, [(_s0t[k] + _s1t[k]) % P for k in range(18)])
_p1 = toep18_lx32(_hBmA, _s1t); _p2 = toep18_lx32(_haCmA, _s0t)
assert [((_p0[t] + _p1[t]) * MS_T0[t]) % P for t in range(18)] == [heval(_pl36, z) for z in T0]
assert [((_p0[t] + _p2[t]) * MS_T1[t] * _ia) % P for t in range(18)] == [heval(_pl36, z) for z in T1]

# --- 4. _OpC-Metered Rader-257 (m-1: _meter_slice_loop(128)=181, ODD_C[257]=33.0), ob128, j=33 W_{2^33} ---
ODD_C_R257_REAL = Fraction(30, 1); ODD_C_257_FP2 = Fraction(33, 1)
RADER257_VEC = 257 * int(ODD_C_257_FP2); assert RADER257_VEC == 8481
W128 = prim_fp(128); W128I = inv_mod(W128); INV128 = inv_mod(128)
W256 = prim_fp(256); PSI256_P = [pow(W256, j, P) for j in range(128)]; PSI256I_P = [inv_mod(x) for x in PSI256_P]
for k_p in range(64): assert pow(PSI256I_P[1], 2 * (63 - k_p) + 1, P) == (P - pow(PSI256_P[1], 2 * k_p + 1, P)) % P
def _dif128(arr, op):
    a = list(arr); lg = 128
    while lg >= 2:
        h = lg >> 1; wl = pow(W128, 128 // lg, P)
        for i in range(0, 128, lg):
            w = 1
            for j in range(h):
                u, v = a[i + j], a[i + j + h]; a[i + j] = op.a(u, v); d = op.s(u, v)
                a[i + j + h] = d if j == 0 else op.m(d, w); w = (w * wl) % P
        lg >>= 1
    return a
def _dit128(arr, op):
    a = list(arr); lg = 2
    while lg <= 128:
        h = lg >> 1; wl = pow(W128I, 128 // lg, P)
        for i in range(0, 128, lg):
            w = 1
            for j in range(h):
                u, v = a[i + j], a[i + j + h]; tv = v if j == 0 else op.m(v, w)
                a[i + j] = op.a(u, tv); a[i + j + h] = op.s(u, tv); w = (w * wl) % P
        lg <<= 1
    return a
def _dif128_br(arr, op): out = _dif128(arr, op); return [out[_br(i, 7)] for i in range(128)]
def _dit128_br(arr, op): return _dit128([arr[_br(i, 7)] for i in range(128)], op)
def _cc128_s(t): return [(v * INV128) % P for v in _dif128_br(t, _OpC())]
g257 = 3; gpows = [pow(g257, k, 257) for k in range(256)]; ginv = [pow(g257, 256 - k, 257) for k in range(256)]
assert len(set(gpows)) == 256 and all(gpows[j + 128] == 257 - gpows[j] for j in range(128))
_Z257 = next(c for b in range(1, 50) if (c := fp2_pow((b, 1), (P * P - 1) // 257)) != (1, 0))
assert fp2_pow(_Z257, 257) == (1, 0)
_cos_t = [fp2_pow(_Z257, gpows[r])[0] for r in range(128)]; _sin_t = [fp2_pow(_Z257, gpows[r])[1] for r in range(128)]
_i257 = inv_mod(257); _two_i257 = (2 * _i257) % P; _two_b_i257 = (2 * BETA * _i257) % P
_cos_hat = _cc128_s(_cos_t); _sin_hat = _cc128_s([(_sin_t[j] * PSI256_P[j]) % P for j in range(128)])
_cos_inv_t = [(_cos_t[(-r) % 128] * _two_i257) % P for r in range(128)]
_sin_inv_t = [(_sin_t[0] * _two_b_i257) % P] + [((-_sin_t[128 - r]) * _two_b_i257) % P for r in range(1, 128)]
_cos_inv_hat = _cc128_s(_cos_inv_t); _sin_inv_hat = _cc128_s([(_sin_inv_t[j] * PSI256_P[j]) % P for j in range(128)])
def _rader257_fwd_m(vec, c2p=False, cw=False):
    op = _OpC()
    if cw: op.ld += 63
    op.ld += 257; u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if c2p: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]; su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su); fu = _dif128_br(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], _cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128_br(pu, op)]
    vt = [v[0]] + [op.m(v[j], PSI256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128_br(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], _sin_hat[j]))
    iv = _dit128_br(pv, op); Im = [iv[0]] + [op.m(iv[j], PSI256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += _meter_slice_loop(128); return A0, Re, Im, op
def _rader257_inv_m(A0, Re, Im, chi, shi, c2p=False, cw=False, pred=False):
    op = _OpC()
    if cw: op.ld += 63
    op.ld += 257; op.lc("1/257"); sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257; out[0] = op.m(op.a(A0, sr_sum if pred else op.a(sr_sum, sr_sum)), _i257); A0i = op.m(A0, _i257)
    fr = _dif128_br(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], chi[j]))
    sr = _dit128_br(pr, op)
    if c2p: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], PSI256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128_br(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], shi[j]))
    ii = _dit128_br(pi, op); sb = [ii[0]] + [op.m(ii[j], PSI256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if c2p: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j]); out[ginv[j]] = op.s(ts, sb[j]); out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += _meter_slice_loop(128); return out, op
_v257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_a0r, _rer, _imr, _r257_f2 = _rader257_fwd_m(_v257, True, True)
_rec257, _r257_i2 = _rader257_inv_m(_a0r, _rer, _imr, _cos_inv_hat, _sin_inv_hat, True, True)
assert _a0r == sum(_v257) % P and _rec257 == _v257
assert _r257_f2.tot() == 7414 <= 257 * ODD_C_R257_REAL and _r257_i2.tot() == 7418 <= 257 * ODD_C_R257_REAL
_i2b_257 = inv_mod(2 * BETA); _vp2_257 = [(rng.randrange(P), rng.randrange(P)) for _ in range(257)]
_a0r2, _rer2, _imr2, _fp2_f1 = _rader257_fwd_m([z[0] for z in _vp2_257], True, True)
_a0i2, _rei2, _imi2, _fp2_f2 = _rader257_fwd_m([z[1] for z in _vp2_257], True, True)
_spec257 = [(_a0r2, _a0i2)] + [None] * 256
_op_c2 = _OpC(); _op_c2.lc("BETA"); _op_c2.ld += 514; _op_c2.st += 514; _op_c2.ctrl += _meter_slice_loop(128)
for k in range(128):
    _bbi = _op_c2.m(BETA, _imi2[k]); _kp = gpows[k]; _km = (257 - _kp) % 257
    _spec257[_kp] = (_op_c2.a(_rer2[k], _bbi), _op_c2.a(_imr2[k], _rei2[k]))
    _spec257[_km] = (_op_c2.s(_rer2[k], _bbi), _op_c2.s(_rei2[k], _imr2[k]))
for k in range(257):
    _zk = fp2_pow(_Z257, k); _acc = (0, 0); _zp = (1, 0)
    for _c in _vp2_257: _acc = fp2_add(_acc, fp2_mul(_c, _zp)); _zp = fp2_mul(_zp, _zk)
    assert _spec257[k] == _acc
_op_u2 = _OpC(); _op_u2.ld += 514; _op_u2.st += 512; _op_u2.ctrl += _meter_slice_loop(128)
_ur, _ui, _vr, _vi = [0] * 128, [0] * 128, [0] * 128, [0] * 128
for k in range(128):
    _kp = gpows[k]; _km = (257 - _kp) % 257; _pr, _pi = _spec257[_kp]; _mr, _mi = _spec257[_km]
    _ur[k], _ui[k] = _op_u2.a(_pr, _mr), _op_u2.a(_pi, _mi); _vr[k], _vi[k] = _op_u2.s(_pi, _mi), _op_u2.s(_pr, _mr)
_ci_h = [(v * _INV2) % P for v in _cos_inv_hat]; _si_h = [(v * _INV2) % P for v in _sin_inv_hat]; _si_hb = [(v * _i2b_257) % P for v in _sin_inv_hat]
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16678 <= 514 * ODD_C_257_FP2
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16553 <= 514 * ODD_C_257_FP2

_ob128_ops = 128; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(W128, j % 64, P) for j in range(127)]; _mp = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_mp % 127]) % P; _ob128_ops += 3; _mp += 1
_ob128_ops += 128
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256 and (2 * 128 + 127 + 1) == 384 > 256

W2_32 = prim_fp(1 << 32); I4 = pow(W2_32, 1 << 30, P); NEG_I4 = (P - I4) % P
assert (I4 * I4) % P == P - 1 and pow(W2_32, (P - 1) // 2, P) == P - 1
C33 = sqrt_fp((W2_32 * inv_mod(BETA)) % P); C33_neg = sqrt_fp((inv_mod(W2_32) * inv_mod(BETA)) % P)
assert fp2_pow((0, C33), 1 << 31) == (I4, 0) and fp2_pow((0, C33), P) == (0, (P - C33) % P)
assert fp2_pow((0, C33_neg), 1 << 31) == (NEG_I4, 0) and fp2_pow((0, C33_neg), P) == (0, (P - C33_neg) % P)

# --- 5. B-1 (moller3 + 2row_top + 4-row CRT) & M-2 (ALL _OpC linear budgets, 4m F_{p^2}) ---
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return op.a(p1, op.m(BETA, p2)), op.a(p3, p4)
def _fp2_m3_op(a, b, op):
    # Real Karatsuba F_{p^2} multiply: 4 mul (incl. BETA*p2) + 5 add/sub = 9 ops (zero add undercount)
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
def _fold3_lin(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(i4_val, a1)); op.st += 3
    return r0, r1, r2
def _fold3_from_4M(p, op, Mlen, i4_val):
    # Explicitly handles len(p) == 4*Mlen + 1: X^{4M} == 1 mod (X^M-1)(X^M+1)(X^M-I4) adds p[4*M] into a0 (+2 ops)
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        if k == 0 and len(p) > 4 * Mlen: op.ld += 1; a0 = op.a(a0, p[4 * Mlen])
        e = op.a(a0, a2); o = op.a(a1, a3); r0[k] = op.a(e, o); r1[k] = op.s(e, o)
        r2[k] = op.a(op.s(a0, a2), op.m(i4_val, op.s(a1, a3))); op.st += 3
    return r0, r1, r2
def _fold2_from_4M(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3); r0[k] = op.a(e, o); r1[k] = op.s(e, o); op.st += 2
    return r0, r1
def _fold4_lin(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]; t = op.m(i4_val, a1)
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, t); r3[k] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _unwrap_crt3_3coeff(r0_crt, r1_crt, Mlen, p0_0, p0_1, p1_0, op=None):
    # Exact 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-I4) = X^{3M} - I4*X^{2M} - X^M + I4:
    # recovers r0: X^{3M}, X^{3M+1} and r1: X^{3M} via p_{3M+t} = I4*(y[t] - p_t) mod p.
    # Strict _OpC metering (cached R1[0][*][0], a[0], b[0]; I4 already in reg from fold): 19 ld + 14 mul + 14 add + 12 st = 59 ops/node.
    r0 = list(r0_crt) + [0] * max(0, 3 * Mlen - len(r0_crt))
    r1 = list(r1_crt) + [0] * max(0, 3 * Mlen - len(r1_crt))
    if op is not None:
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
def _crt4_2p(rows, op, Mlen, neg_i4_val):
    outs = []
    for p_i in range(2):
        r0, r1, r2, r3 = rows[0][p_i], rows[1][p_i], rows[2][p_i], rows[3][p_i]; o = [0] * (4 * Mlen)
        for k in range(Mlen):
            op.ld += 4; e = op.a(r0[k], r1[k]); oo = op.s(r0[k], r1[k])
            f = op.a(r2[k], r3[k]); g = op.m(neg_i4_val, op.s(r2[k], r3[k]))
            o[k] = op.a(e, f); o[Mlen + k] = op.a(oo, g); o[2 * Mlen + k] = op.s(e, f); o[3 * Mlen + k] = op.s(oo, g); op.st += 4
        outs.append(o)
    return outs

T1_LIN_R, T1_LIN_H = 108, 140
T2_LIN_R, T2_LIN_H = 84, 124
OUT_LIN_R, OUT_LIN_H = 120, 162
RO_FOLD_4R = 72
OUT_LIN_4R_R, OUT_LIN_4R_H = 152, 192
TOP2_LIN_R, TOP2_LIN_H, FOLD_EX_TOP2 = 76, 98, 2

_Mm_r = 32; _wMr = prim_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
def _fwd_1dr(poly, g):
    g0 = 1 if g == 1 else (prim_fp(2 * _Mm_r) if g == P - 1 else (prim_fp(4 * _Mm_r) if g == I4 else inv_mod(prim_fp(4 * _Mm_r))))
    assert pow(g0, _Mm_r, P) == g; pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * k) % _Mm_r, P) for s in range(_Mm_r)) % P for k in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = 1 if g == 1 else (prim_fp(2 * _Mm_r) if g == P - 1 else (prim_fp(4 * _Mm_r) if g == I4 else inv_mod(prim_fp(4 * _Mm_r))))
    return [(sum(spec[k] * pow(_wMri, (s * k) % _Mm_r, P) for k in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]
_M1_r = [[[rng.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[rng.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [rng.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [rng.randrange(P) for _ in range(2 * _Mm_r - 2)]
_a_4r = [rng.randrange(P) for _ in range(4 * _Mm_r + 1)]; _b_4r = [rng.randrange(P) for _ in range(4 * _Mm_r + 1)]

# Real 1D moller3 T1 (4M+1 -> M 3-row fold, 30M+4, no add_r, +8M perm, +59-op _unwrap_crt3_3coeff)
_op_m3r = _OpC(); _op_m3r.lc("I4")
_fold3_from_4M(_a_4r, _op_m3r, _Mm_r, I4); _fold3_from_4M(_b_4r, _op_m3r, _Mm_r, I4)
for _ in range(3 * _Mm_r):
    _op_m3r.ld += 6; _ = _op_m3r.a(_op_m3r.m(1, 2), _op_m3r.m(3, 4)); _ = _op_m3r.a(_op_m3r.m(5, 2), _op_m3r.m(6, 4)); _op_m3r.st += 2
for _ in range(2 * _Mm_r):
    _op_m3r.ld += 3; s = _op_m3r.a(1, 2); c1v = _op_m3r.s(1, 2); _ = _op_m3r.a(c1v, c1v); d = _op_m3r.s(3, _op_m3r.m(I4, c1v))
    _ = _op_m3r.a(s, d); _ = _op_m3r.s(s, d); _op_m3r.st += 3
_op_uw_r = _OpC()
_unwrap_crt3_3coeff([7] * (3 * _Mm_r), [8] * (3 * _Mm_r), _Mm_r, 11, 12, 13, _op_uw_r)
assert (_op_uw_r.ld, _op_uw_r.mul, _op_uw_r.add, _op_uw_r.st, _op_uw_r.ctrl) == (19, 14, 14, 12, 0)
assert _op_uw_r.tot() == 59
assert _op_m3r.tot() + 8 * _Mm_r + _op_uw_r.tot() == 3456 == T1_LIN_R * _Mm_r

# Real 1D ref OUT_LIN_R (2M->M) & T2_LIN_R (bit-exact):
_op_rt1 = _OpC(); _op_rt1.lc("I4"); _afr, _bfr = _fold3_lin(_a_r, _op_rt1, _Mm_r, I4), _fold3_lin(_b_r, _op_rt1, _Mm_r, I4); _r1d_t1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, I4), (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g), _fwd_1dr(_bfr[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1.ld += 6; _o0[k] = _op_rt1.a(_op_rt1.m(_me[0][0][k], _ae[k]), _op_rt1.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1.a(_op_rt1.m(_me[1][0][k], _ae[k]), _op_rt1.m(_me[1][1][k], _be[k])); _op_rt1.st += 2
    _r1d_t1.append((_inv_1dr(_o0, _g, _sc), _inv_1dr(_o1, _g, _sc)))
for _pi in range(2):
    r0, r1, r2 = _r1d_t1[0][_pi], _r1d_t1[1][_pi], _r1d_t1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1v = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1v, c1v)
        d = _op_rt1.s(r2[k], _op_rt1.m(I4, c1v)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _p0, _p1 = pmul_exact(_M1_r[_pi][0], _a_r), pmul_exact(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
_op_rov = _OpC()
for _ in range(2 * 3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(1, 2); _op_rov.st += 1
assert _op_rt1.tot() + _op_rov.tot() == 3521 <= OUT_LIN_R * _Mm_r
_op_rt2 = _OpC(); _r1d_t2 = []
for _g in (1, P - 1):
    _m1e = [[_fwd_1dr(_M1_r[r][c], _g) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd_1dr(_M2_r[r][c], _g) for c in range(2)] for r in range(2)]
    _oe = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    for k in range(_Mm_r):
        _op_rt2.ld += 8
        for r in range(2):
            for c in range(2): _oe[r][c][k] = _op_rt2.a(_op_rt2.m(_m2e[r][0][k], _m1e[0][c][k]), _op_rt2.m(_m2e[r][1][k], _m1e[1][c][k]))
        _op_rt2.st += 4
    _r1d_t2.append([[_inv_1dr(_oe[r][c], _g, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for k in range(_Mm_r):
            _op_rt2.ld += 2; _o2[k] = _op_rt2.a(_r1d_t2[0][r][c][k], _r1d_t2[1][r][c][k]); _o2[_Mm_r + k] = _op_rt2.s(_r1d_t2[0][r][c][k], _r1d_t2[1][r][c][k]); _op_rt2.st += 2
        _pa, _pb = pmul_exact(_M2_r[r][0], _M1_r[0][c]), pmul_exact(_M2_r[r][1], _M1_r[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm_r)]
assert _op_rt2.tot() + 8 * _Mm_r == 2560 <= T2_LIN_R * _Mm_r

# Real 2row_top TOP2_LIN_R (fold 4M->2M 20M, matvec, CRT2, +16M out_top read-add-write, +FOLD_EX_TOP2=2M):
_op_t2r = _OpC(); _fold2_from_4M(_a_4r[:4 * _Mm_r - 3], _op_t2r, _Mm_r); _fold2_from_4M(_b_4r[:4 * _Mm_r - 3], _op_t2r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_t2r.ld += 6; _ = _op_t2r.a(_op_t2r.m(1, 2), _op_t2r.m(3, 4)); _ = _op_t2r.a(_op_t2r.m(5, 2), _op_t2r.m(6, 4)); _op_t2r.st += 2
for _ in range(2 * _Mm_r): _op_t2r.ld += 2; _ = _op_t2r.a(1, 2); _ = _op_t2r.s(1, 2); _op_t2r.st += 2
_op_ov2r = _OpC()
for _ in range(4 * _Mm_r): _op_ov2r.ld += 2; _ = _op_ov2r.a(1, 2); _op_ov2r.st += 1
assert _op_t2r.tot() + _op_ov2r.tot() == 2432 <= TOP2_LIN_R * _Mm_r and FOLD_EX_TOP2 >= 2

# Hermitian (M = 86, 4m F_{p^2}): moller3 T1_LIN_H, T2_LIN_H, OUT_LIN_H, RO_FOLD_4R, OUT_LIN_4R_H, TOP2_LIN_H
_Mh_lin = 86
_om3h = _OpC(); _om3h.lc("I4"); _om3h.lc("BETA")
_fold3_from_4M([rng.randrange(P) for _ in range(4 * _Mh_lin + 1)], _om3h, _Mh_lin, I4)
_fold3_from_4M([rng.randrange(P) for _ in range(4 * _Mh_lin + 1)], _om3h, _Mh_lin, I4)
for _ in range(3 * (_Mh_lin // 2)):
    _om3h.ld += 12
    _t00 = _fp2_mul_4m((5, 6), (1, 2), _om3h); _t01 = _fp2_mul_4m((7, 8), (3, 4), _om3h); _ = (_om3h.a(_t00[0], _t01[0]), _om3h.a(_t00[1], _t01[1]))
    _t10 = _fp2_mul_4m((9, 10), (1, 2), _om3h); _t11 = _fp2_mul_4m((11, 12), (3, 4), _om3h); _ = (_om3h.a(_t10[0], _t11[0]), _om3h.a(_t10[1], _t11[1]))
    _om3h.st += 4
for _ in range(2 * _Mh_lin):
    _om3h.ld += 3; s = _om3h.a(1, 2); c1v = _om3h.s(1, 2); _ = _om3h.a(c1v, c1v)
    d = _om3h.s(3, _om3h.m(I4, c1v)); _ = _om3h.a(s, d); _ = _om3h.s(s, d); _om3h.st += 3
assert _om3h.tot() + 8 * _Mh_lin + _op_uw_r.tot() == 11761 <= T1_LIN_H * _Mh_lin

_oh2 = _OpC(); _oh2.lc("BETA")
for _ in range(2 * (_Mh_lin // 2)):
    _oh2.ld += 16
    for _ in range(4):
        _t0 = _fp2_mul_4m((1, 2), (3, 4), _oh2); _t1 = _fp2_mul_4m((5, 6), (7, 8), _oh2); _ = (_oh2.a(_t0[0], _t1[0]), _oh2.a(_t0[1], _t1[1]))
    _oh2.st += 8
for _ in range(4 * _Mh_lin): _oh2.ld += 2; _ = _oh2.a(1, 2); _ = _oh2.s(1, 2); _oh2.st += 2
assert _oh2.tot() + 8 * _Mh_lin <= T2_LIN_H * _Mh_lin

_oht_ref = _OpC(); _oht_ref.lc("I4"); _oht_ref.lc("BETA")
_fold3_lin([rng.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oht_ref, _Mh_lin, I4)
_fold3_lin([rng.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oht_ref, _Mh_lin, I4)
for _ in range(3 * (_Mh_lin // 2)):
    _oht_ref.ld += 12
    _t00 = _fp2_mul_4m((5, 6), (1, 2), _oht_ref); _t01 = _fp2_mul_4m((7, 8), (3, 4), _oht_ref); _ = (_oht_ref.a(_t00[0], _t01[0]), _oht_ref.a(_t00[1], _t01[1]))
    _t10 = _fp2_mul_4m((9, 10), (1, 2), _oht_ref); _t11 = _fp2_mul_4m((11, 12), (3, 4), _oht_ref); _ = (_oht_ref.a(_t10[0], _t11[0]), _oht_ref.a(_t10[1], _t11[1]))
    _oht_ref.st += 4
for _ in range(2 * _Mh_lin):
    _oht_ref.ld += 3; s = _oht_ref.a(1, 2); c1v = _oht_ref.s(1, 2); _ = _oht_ref.a(c1v, c1v)
    d = _oht_ref.s(3, _oht_ref.m(I4, c1v)); _ = _oht_ref.a(s, d); _ = _oht_ref.s(s, d); _oht_ref.st += 3
_oh_ov = _OpC()
for _ in range(2 * 3 * _Mh_lin): _oh_ov.ld += 2; _ = _oh_ov.a(1, 2); _oh_ov.st += 1
assert _oht_ref.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh_lin

_ot2h = _OpC(); _ot2h.lc("BETA")
_fold2_from_4M([rng.randrange(P) for _ in range(4 * _Mh_lin - 3)], _ot2h, _Mh_lin)
_fold2_from_4M([rng.randrange(P) for _ in range(4 * _Mh_lin - 3)], _ot2h, _Mh_lin)
for _ in range(2 * (_Mh_lin // 2)):
    _ot2h.ld += 12
    _t00 = _fp2_mul_4m((5, 6), (1, 2), _ot2h); _t01 = _fp2_mul_4m((7, 8), (3, 4), _ot2h); _ = (_ot2h.a(_t00[0], _t01[0]), _ot2h.a(_t00[1], _t01[1]))
    _t10 = _fp2_mul_4m((9, 10), (1, 2), _ot2h); _t11 = _fp2_mul_4m((11, 12), (3, 4), _ot2h); _ = (_ot2h.a(_t10[0], _t11[0]), _ot2h.a(_t10[1], _t11[1]))
    _ot2h.st += 4
for _ in range(2 * _Mh_lin): _ot2h.ld += 2; _ = _ot2h.a(1, 2); _ = _ot2h.s(1, 2); _ot2h.st += 2
_op_ov2h = _OpC()
for _ in range(4 * _Mh_lin): _op_ov2h.ld += 2; _ = _op_ov2h.a(1, 2); _op_ov2h.st += 1
assert _ot2h.tot() + _op_ov2h.tot() <= TOP2_LIN_H * _Mh_lin

# Bit-exact 4-row CRT outer loop (Real M=32 & Herm M=258) + RO_FOLD_4R & OUT_LIN_4R_{R,H}
_Ro_r = [[[rng.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_ach_r = [rng.randrange(P) for _ in range(2 * _Mm_r - 2)]; _bch_r = [rng.randrange(P) for _ in range(2 * _Mm_r - 2)]
assert len(_Ro_r[0][0]) + len(_ach_r) - 1 == 4 * _Mm_r - 5 < 4 * _Mm_r
_op_rf4 = _OpC(); _op_rf4.lc("I4")
_Ro_f = [[_fold4_lin(_Ro_r[r][c], _op_rf4, _Mm_r, I4) for c in range(2)] for r in range(2)]
assert _op_rf4.tot() <= RO_FOLD_4R * _Mm_r
_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
_af4 = _fold4_lin(_ach_r, _op_o4r, _Mm_r, I4); _bf4 = _fold4_lin(_bch_r, _op_o4r, _Mm_r, I4); _o4_rows = []
for _ri, _g in enumerate((1, P - 1, I4, NEG_I4)):
    _me = [[_fwd_1dr(_Ro_f[r][c][_ri], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af4[_ri], _g), _fwd_1dr(_bf4[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_o4r.ld += 6; _o0[k] = _op_o4r.a(_op_o4r.m(_me[0][0][k], _ae[k]), _op_o4r.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_o4r.a(_op_o4r.m(_me[1][0][k], _ae[k]), _op_o4r.m(_me[1][1][k], _be[k])); _op_o4r.st += 2
    _o4_rows.append((_inv_1dr(_o0, _g, inv_mod(4)), _inv_1dr(_o1, _g, inv_mod(4))))
_o4_got = _crt4_2p(_o4_rows, _op_o4r, _Mm_r, NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = pmul_exact(_Ro_r[_pi_out][0], _ach_r), pmul_exact(_Ro_r[_pi_out][1], _bch_r)
    assert len(_p0) == 4 * _Mm_r - 5
    assert _o4_got[_pi_out] == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm_r)]
    for _ in range(4 * _Mm_r): _op_o4r.ld += 2; _ = _op_o4r.a(1, 2); _op_o4r.st += 1
assert _op_o4r.tot() <= OUT_LIN_4R_R * _Mm_r

_op_rf4h = _OpC(); _op_rf4h.lc("I4")
for _ in range(4): _fold4_lin([rng.randrange(P) for _ in range(2 * _Mh_lin - 2)], _op_rf4h, _Mh_lin, I4)
assert _op_rf4h.tot() <= RO_FOLD_4R * _Mh_lin
_oo4h = _OpC(); _oo4h.lc("I4"); _oo4h.lc("-I4"); _oo4h.lc("BETA")
_fold4_lin([rng.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo4h, _Mh_lin, I4)
_fold4_lin([rng.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo4h, _Mh_lin, I4)
for _ in range(4 * (_Mh_lin // 2)):
    _oo4h.ld += 12
    _t00 = _fp2_mul_4m((5, 6), (1, 2), _oo4h); _t01 = _fp2_mul_4m((7, 8), (3, 4), _oo4h); _ = (_oo4h.a(_t00[0], _t01[0]), _oo4h.a(_t00[1], _t01[1]))
    _t10 = _fp2_mul_4m((9, 10), (1, 2), _oo4h); _t11 = _fp2_mul_4m((11, 12), (3, 4), _oo4h); _ = (_oo4h.a(_t10[0], _t11[0]), _oo4h.a(_t10[1], _t11[1]))
    _oo4h.st += 4
_crt4_2p([[[rng.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(4)], _oo4h, _Mh_lin, NEG_I4)
for _ in range(2 * 4 * _Mh_lin): _oo4h.ld += 2; _ = _oo4h.a(1, 2); _oo4h.st += 1
assert _oo4h.tot() <= OUT_LIN_4R_H * _Mh_lin

# Polynomial helpers + _OpC-metered deg-1 divmod(3M+1, 3M) & coeff-domain Q*R1 + hgcd3_moller (M_info[j] direct):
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

# M-1 closure: exact _OpC metering of deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 (incl. len(R1q) == M+1)
_dmqr_met = {}
for _Mdm in (32, 64, 86):
    _r0_dm = [rng.randrange(P) for _ in range(3 * _Mdm + 1)] + [rng.randrange(1, P)]
    _r1_dm = [rng.randrange(P) for _ in range(3 * _Mdm)] + [rng.randrange(1, P)]
    _odm = _OpC(); _q_dm, _rem_dm = _coeff_divmod_deg1_op(_r0_dm, _r1_dm, _odm)
    _q_ref, _rem_ref = pdivmod(_r0_dm, _r1_dm)
    assert ptrim(_q_dm) == _q_ref and ptrim(_rem_dm) == _rem_ref
    _R1_dm = [[[rng.randrange(P) for _ in range(_Mdm)] for _ in range(2)],
              [[rng.randrange(P) for _ in range(_Mdm)] + [rng.randrange(1, P)] for _ in range(2)]]
    _oqr = _OpC(); _R1q_dm = _coeff_qr1_op(_R1_dm, _q_dm, _oqr)
    _nq_dm = [(-x) % P for x in _q_dm]
    _R1q_ref = [_R1_dm[1], [padd(_R1_dm[0][c], pmul_exact(_nq_dm, _R1_dm[1][c])) for c in (0, 1)]]
    assert [[ptrim(x) for x in row] for row in _R1q_dm] == _R1q_ref
    _dm_cap = ((32 * (1 << 33)) / (257 * (1 << 24))) if _Mdm == 86 else 64.0
    assert _odm.mul >= 330 + 6 * _Mdm and _odm.tot() + _oqr.tot() <= int(_dm_cap * _Mdm), f"DMQR_OVER {_Mdm}"
    _dmqr_met[_Mdm] = round((_odm.tot() + _oqr.tot()) / _Mdm, 3)
def _pmulmod_al(a, b, Mlen, al):
    def pm(p):
        o = [0] * Mlen; ap = 1
        for i, c in enumerate(p):
            r = i % Mlen
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * Mlen
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            kk = i + j
            if kk >= Mlen: res[kk - Mlen] = (res[kk - Mlen] + x * y * al) % P
            else: res[kk] = (res[kk] + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2 = _pmulmod_al(a, b, M, 1), _pmulmod_al(a, b, M, P - 1), _pmulmod_al(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - I4 * c1v) % P
        o[k] = ((s + d) * _INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * _INV2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1 = _pmulmod_al(a, b, M, 1), _pmulmod_al(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])

# Hermitian 4-row CRT bit-exact check (M = 258, prod = 1027 = 4M-5 < 4M = 1032)
_Mh_t = 258; _k_ht = 2 * _Mh_t - 2; _i4_iv = inv_mod(4)
_Ro_h = [[[rng.randrange(P) for _ in range(_k_ht)] for _ in range(2)] for _ in range(2)]
_ah = [rng.randrange(P) for _ in range(_k_ht)]; _bh = [rng.randrange(P) for _ in range(_k_ht)]; _rows_h = []
for _al in (1, P - 1, I4, NEG_I4):
    _r_pair = []
    for _pi in range(2):
        _t0 = _pmulmod_al(_Ro_h[_pi][0], _ah, _Mh_t, _al); _t1 = _pmulmod_al(_Ro_h[_pi][1], _bh, _Mh_t, _al)
        _r_pair.append([((_t0[k] + _t1[k]) * _i4_iv) % P for k in range(_Mh_t)])
    _rows_h.append(_r_pair)
_got_h = _crt4_2p(_rows_h, _OpC(), _Mh_t, NEG_I4)
for _pi in range(2):
    _p0, _p1 = pmul_exact(_Ro_h[_pi][0], _ah), pmul_exact(_Ro_h[_pi][1], _bh)
    assert len(_p0) == 4 * _Mh_t - 5 == 1027 < 1032 == 4 * _Mh_t
    assert _got_h[_pi] == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mh_t)]

# Exact M_of / M_info schedule sizing & divisibility across ALL j = 8..34 (zero bit_length() doubling)
J_MAX = 34
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
M_info = {j: (M_of[j],) for j in M_of}
M_info_toy = {**M_info, 5: (8,), 6: (16,), 7: (32,)}
for _jj in range(8, J_MAX + 1):
    _Mj = M_info[_jj][0]; assert 4 * _Mj >= (1 << _jj)
    assert (P * P - 1) % (4 * _Mj) == 0
    if _jj <= 32: assert (P - 1) % (4 * _Mj) == 0
    elif _jj == 33: assert (P - 1) % (2 * _Mj) == 0 and (P - 1) % (4 * _Mj) != 0
    if _jj == 34: assert 3 * _Mj - 1 >= 3 * (1 << 32) + 1 and 4 * _Mj >= (1 << 34) + 1
    if _jj >= 9:
        _kt_j = (1 << (_jj - 1)) - 2
        assert _kt_j <= 4 * M_info[_jj - 1][0] and (1 << (_jj - 1)) <= 4 * M_info[_jj - 1][0]

def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        if st is not None:
            st["aborts_pre_crt3"] += 1; st["aborts_dgap"] += 1
        return True
    return False

def hgcd3_moller(a, b, n_in, j_lvl, stats=None, batch_obs=None, depth=0, check_normal=True, M_tbl=None, j_base=7):
    if M_tbl is None: M_tbl = M_info
    if stats is not None:
        stats["nodes"] += 1; stats["max_depth"] = max(stats["max_depth"], depth)
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or j_lvl <= j_base or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            if check_normal and pdeg(r0) - pdeg(r1) > 1:
                if stats is not None: stats["aborts_base"] += 1; stats["aborts_dgap"] += 1
                return "ABORT", -1, -1
            q, rem = pdivmod(r0, r1)
            if check_normal and pdeg(q) > 1:
                if stats is not None: stats["aborts_q"] += 1; stats["aborts_base"] += 1
                return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_exact(nq, Rm[1][0])), padd(Rm[0][1], pmul_exact(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = pdeg(r0), pdeg(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            if stats is not None: stats["aborts_base"] += 1; stats["aborts_base_exit"] += 1; stats["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    Mr = M_tbl[j_lvl][0]  # STRICT: M_j from schedule, NEVER bit_length() doubling!
    assert Mr == M_tbl[j_lvl][0] and (Mr == (1 << (j_lvl - 2)) if j_lvl <= 33 else Mr >= (1 << (j_lvl - 2)))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if stats is not None and len(a) == 4 * Mr + 1: stats["a4m_hit"] += 1
    # Verify explicit 4M+1 fold matches mod (X^M-1, X^M+1, X^M-I4)
    _op_fv = _OpC(); _fa_f = _fold3_from_4M(a, _op_fv, Mr, I4)
    assert _fa_f[0] == _pmulmod_al(a, [1], Mr, 1) and _fa_f[1] == _pmulmod_al(a, [1], Mr, P - 1) and _fa_f[2] == _pmulmod_al(a, [1], Mr, I4)
    if depth == 0 and stats is not None: stats["mr_log"].append((n_in, Mr))
    if depth == 1 and stats is not None: stats["mr_c1_log"].append((n_in, Mr))
    if stats is not None: stats["mr_depth_ok"][depth] = stats["mr_depth_ok"].get(depth, 0) + 1
    n1 = kt; s1 = max(0, da - n1)
    R1, d0_c1, d1_c1 = hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], n1, j_lvl - 1, stats, batch_obs, depth + 1, check_normal, M_tbl, j_base)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, stats):
        return "ABORT", -1, -1
    _r0_m3 = padd(mul3(R1[0][0], a, Mr), mul3(R1[0][1], b, Mr))
    _r1_m3 = padd(mul3(R1[1][0], a, Mr), mul3(R1[1][1], b, Mr))
    _p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    _p0_1 = ((R1[0][0][0] * a[1] if len(a) > 1 else 0) + (R1[0][0][1] * a[0] if len(R1[0][0]) > 1 else 0) + (R1[0][1][0] * b[1] if len(b) > 1 else 0) + (R1[0][1][1] * b[0] if len(R1[0][1]) > 1 else 0)) % P
    _p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    r0, r1, _c00, _c01, _c10 = _unwrap_crt3_3coeff(_r0_m3, _r1_m3, Mr, _p0_0, _p0_1, _p1_0)
    if stats is not None:
        if _c00: stats["c0_top0"] += 1
        if _c01: stats["c0_top1"] += 1
        if _c10: stats["c1_top0"] += 1
    r0_ex = padd(pmul_exact(R1[0][0], a), pmul_exact(R1[0][1], b))
    r1_ex = padd(pmul_exact(R1[1][0], a), pmul_exact(R1[1][1], b))
    assert r0 == r0_ex and r1 == r1_ex and pdeg(r0_ex) <= 3 * Mr + 1 and pdeg(r1_ex) <= 3 * Mr
    if stats is not None:
        stats["t1_mgn"] = max(stats["t1_mgn"], max(pdeg(r0_ex), pdeg(r1_ex)) - (3 * Mr - 1))
        stats["max_r0_m_3M"] = max(stats["max_r0_m_3M"], pdeg(r0_ex) - 3 * Mr)
        stats["max_r1_m_3M"] = max(stats["max_r1_m_3M"], pdeg(r1_ex) - 3 * Mr)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], a, b) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            if stats is not None: stats["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        if stats is not None: stats["aborts_dgap"] += 1
        return "ABORT", -1, -1
    q, rem = pdivmod(r0, r1)
    if check_normal and pdeg(q) > 1:
        if stats is not None: stats["aborts_q"] += 1
        return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1_q = [R1[1], [padd(R1[0][0], pmul_exact(nq, R1[1][0])), padd(R1[0][1], pmul_exact(nq, R1[1][1]))]]
    if stats is not None and max(len(R1_q[1][0]), len(R1_q[1][1])) > Mr: stats["r1q_len_gt_M"] += 1
    if batch_obs is not None: batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1, r0, r1 = R1_q, r1, rem
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            if stats is not None: stats["aborts_post_midq_early"] += 1; stats["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        if stats is not None: stats["aborts_post_midq"] += 1; stats["aborts_dgap"] += 1
        return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    if j_lvl - 1 > j_base: assert 2 * rd <= 4 * M_tbl[j_lvl - 1][0] + 1
    R2, d0_c2, d1_c2 = hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, stats, batch_obs, depth + 1, check_normal, M_tbl, j_base)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, stats):
        return "ABORT", -1, -1
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    assert Ro == [[padd(pmul_exact(R2[i][0], R1[0][j]), pmul_exact(R2[i][1], R1[1][j])) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None:
        batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
        batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
        batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1

_m_stats = {"t1_mgn": -999, "top_mgn": -999, "max_r0_m_3M": -999, "max_r1_m_3M": -999,
            "c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4m_hit": 0, "r1q_len_gt_M": 0,
            "max_depth": 0, "nodes": 0, "aborts_dbo2": 0, "aborts_dgap": 0, "aborts_q": 0,
            "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0,
            "aborts_post_midq_early": 0, "aborts_post_midq": 0,
            "mr_log": [], "mr_c1_log": [], "mr_depth_ok": {}}
# Explicit depth d = 0, 1, 2, 3 tests: n_in = 2*k, k, 2^j - 1, 2^j for j = 8, 9, 10
for _jt in (8, 9, 10):
    _Mj = M_info[_jt][0]; _kj = 2 * _Mj - 2
    for _nin in (2 * _kj, _kj, (1 << _jt) - 1, 1 << _jt):
        _af = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bf = [rng.randrange(P) for _ in range(_nin - 1)] + [1]
        _m_stats["mr_log"].clear(); _m_stats["mr_c1_log"].clear()
        _Ro, _d0m, _d1m = hgcd3_moller(_af, _bf, _nin, _jt, _m_stats, None, 0, True)
        assert _Ro != "ABORT"
        assert _m_stats["mr_log"][0][1] == _Mj
        if _jt >= 9: assert _m_stats["mr_c1_log"][0][1] == _Mj // 2
        _r0ex_m = padd(pmul_exact(_Ro[0][0], _af), pmul_exact(_Ro[0][1], _bf))
        _r1ex_m = padd(pmul_exact(_Ro[1][0], _af), pmul_exact(_Ro[1][1], _bf))
        assert _d0m == pdeg(_r0ex_m) and _d1m == pdeg(_r1ex_m)
        assert pdeg(_r1ex_m) <= _nin - (_nin // 2) < pdeg(_r0ex_m)
        if _nin == 2 * _kj:
            _L_lo = 2 * _kj + 7
            _aw = [rng.randrange(P) for _ in range(_L_lo)] + _af
            _bw = [rng.randrange(P) for _ in range(_L_lo)] + _bf
            _rt0 = padd(mul2(_Ro[0][0], _aw[_L_lo:], _Mj), mul2(_Ro[0][1], _bw[_L_lo:], _Mj))
            _rt1 = padd(mul2(_Ro[1][0], _aw[_L_lo:], _Mj), mul2(_Ro[1][1], _bw[_L_lo:], _Mj))
            assert _rt0 == _r0ex_m and _rt1 == _r1ex_m and max(pdeg(_r0ex_m), pdeg(_r1ex_m)) <= 2 * _Mj - 1
            _m_stats["top_mgn"] = max(_m_stats["top_mgn"], max(pdeg(_r0ex_m), pdeg(_r1ex_m)) - (2 * _Mj - 1))
            if _jt in (8, 9):
                _nch = (_L_lo + _kj - 1) // _kj; _acc0 = [0] * (_L_lo + 2 * _Mj); _acc1 = [0] * (_L_lo + 2 * _Mj)
                for _ci in range(_nch - 1, -1, -1):
                    _lo = _ci * _kj; _hi = min(_L_lo, _lo + _kj); _ca, _cb = _aw[_lo:_hi], _bw[_lo:_hi]
                    assert len(_ca) + max(len(_Ro[0][0]), len(_Ro[0][1])) - 1 <= 4 * _Mj
                    _p0 = padd(pmul_exact(_Ro[0][0], _ca), pmul_exact(_Ro[0][1], _cb))
                    _p1 = padd(pmul_exact(_Ro[1][0], _ca), pmul_exact(_Ro[1][1], _cb))
                    for _ix, _v in enumerate(_p0): _acc0[_lo + _ix] = (_acc0[_lo + _ix] + _v) % P
                    for _ix, _v in enumerate(_p1): _acc1[_lo + _ix] = (_acc1[_lo + _ix] + _v) % P
                for _ix, _v in enumerate(_rt0): _acc0[_L_lo + _ix] = (_acc0[_L_lo + _ix] + _v) % P
                for _ix, _v in enumerate(_rt1): _acc1[_L_lo + _ix] = (_acc1[_L_lo + _ix] + _v) % P
                assert ptrim(_acc0) == padd(pmul_exact(_Ro[0][0], _aw), pmul_exact(_Ro[0][1], _bw))
                assert ptrim(_acc1) == padd(pmul_exact(_Ro[1][0], _aw), pmul_exact(_Ro[1][1], _bw))
        _af2 = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bf2 = [rng.randrange(P) for _ in range(_nin - 2)] + [1]
        assert hgcd3_moller(_af2, _bf2, _nin, _jt, _m_stats, None, 0, True) == ("ABORT", -1, -1)
        _m_stats["aborts_dbo2"] += 1
# Non-vacuous direct unit tests for ALL 4 M-2 d0 - d1 > 1 ABORT guard classes:
_r1_be = [rng.randrange(P) for _ in range(9)] + [1]; _rem_be = [rng.randrange(P) for _ in range(7)] + [1]
_a_be = padd(pmul_exact([3, 1], _r1_be), _rem_be)
assert hgcd3_moller(_a_be, _r1_be, 4, 7, _m_stats, None, 0, True) == ("ABORT", -1, -1) and _m_stats["aborts_base_exit"] == 1
_r1t_e = [rng.randrange(P) for _ in range(4)] + [1]; _xp_e = padd([1], pmul_exact([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = padd(pmul_exact([_cq, 1], _xp_e), _yp_e), _xp_e
assert hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, _m_stats, None, 0, True) == ("ABORT", -1, -1) and _m_stats["aborts_post_midq_early"] == 1
_r1t_p = [rng.randrange(P) for _ in range(4)] + [1]; _xp_p = padd([1, 1, 1], pmul_exact([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = padd(pmul_exact([_cq, 1], _xp_p), _yp_p), _xp_p
assert hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, _m_stats, None, 0, True) == ("ABORT", -1, -1) and _m_stats["aborts_post_midq"] == 1
_orig_hm_rec = hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([rng.randrange(P) for _ in range(252)] + [1], [rng.randrange(P) for _ in range(251)] + [1], 252, 8, _m_stats, None, 0, True) == ("ABORT", -1, -1)
finally:
    hgcd3_moller = _orig_hm_rec
assert _m_stats["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _m_stats) is False
assert _m_stats["aborts_dbo2"] == 12 and _m_stats["aborts_base"] == 13 and _m_stats["aborts_dgap"] == 16
assert _m_stats["max_depth"] >= 3
# Constructed Schwelleschluepfer crossing-quotient counterexample (deg(q_cross) == 2 unseen inside HGCD loop)
_Mc = 64; _kc = 2 * _Mc - 2
_rc_prev, _rc_curr = [1], [rng.randrange(P) for _ in range(_kc)] + [1]
_qc_cross = [rng.randrange(P), rng.randrange(P), 1]
_rc0, _rc1 = padd(pmul_exact(_qc_cross, _rc_curr), _rc_prev), _rc_curr
for _ in range(_kc - 2):
    _qc1 = [rng.randrange(P), 1]
    _rc0, _rc1 = padd(pmul_exact(_qc1, _rc0), _rc1), _rc0
_rr0, _rr1, _Rmc, _max_dqc = _rc0[:], _rc1[:], [[[1], [0]], [[0], [1]]], 0
while pdeg(_rr1) >= 0 and pdeg(_rr1) > _kc:
    _qq, _rrm = pdivmod(_rr0, _rr1); _max_dqc = max(_max_dqc, pdeg(_qq)); _nqq = [(-x) % P for x in _qq]
    _Rmc = [[_Rmc[1][0], _Rmc[1][1]], [padd(_Rmc[0][0], pmul_exact(_nqq, _Rmc[1][0])), padd(_Rmc[0][1], pmul_exact(_nqq, _Rmc[1][1]))]]
    _rr0, _rr1 = _rr1, _rrm
_r0c_ex = padd(pmul_exact(_Rmc[0][0], _rc0), pmul_exact(_Rmc[0][1], _rc1))
_r0c_cy = padd(mul2(_Rmc[0][0], _rc0, _Mc), mul2(_Rmc[0][1], _rc1, _Mc))
assert _max_dqc == 1 and pdeg(_r0c_ex) == 2 * _Mc and _r0c_cy != _r0c_ex
assert all(_m_stats[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "a4m_hit", "r1q_len_gt_M"))
assert _m_stats["max_r0_m_3M"] <= 1 and _m_stats["max_r1_m_3M"] <= 0 and _m_stats["top_mgn"] <= 0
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

STAGE_D_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
batch_summary = {}
for _dt, _j_dt in ((60, 6), (124, 7)):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_exact(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _jl = _j_dt
            while _jl > 5 and pdeg(ca) + 1 <= 4 * M_info_toy[_jl - 1][0]: _jl -= 1
            Rm, _, _ = hgcd3_moller(ca, cb, pdeg(ca), _jl, None, _obs, 0, True, M_info_toy, 4)
            assert Rm != "ABORT"
            ca, cb = padd(pmul_exact(Rm[0][0], ca), pmul_exact(Rm[0][1], cb)), padd(pmul_exact(Rm[1][0], ca), pmul_exact(Rm[1][1], cb))
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items(): assert _obs[_g] and min(_obs[_g]) >= _cm >= 2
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

# --- 6. Exact LIFO TwoEndedArena Walk (out_M_coeff & out_top on hi), Complete Ledger, CODE_REGS & claim.json Sync ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1 << 34; CODE_REGS = 1 << 21
ELL_C2N = (1 << 34) + (N1 - M_DEG) + 1; N_NEWTON_BUF = 257 << 27
assert 4 * H_SUB < ELL_C2N <= 5 * H_SUB
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0
class TwoEndedArena:
    def __init__(self, cap): self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1; assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

ar = TwoEndedArena(POOL_CAP)
ar.push_lo("G0_O1", B_N1); ar.push_hi("G0_O2", B_N1); graeffe_peak = ar.peak
ar.push_lo("O1_repack", B_N1); ar.pop_hi("G0_O2"); ar.pop_lo("O1_repack"); ar.pop_lo("G0_O1")
ar.push_lo("G_O1", B_N1); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.peak; ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak; ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")
# M-1: j=48 and factor 43 are N/A (J_MAX=34 < 42 < 48); itemize all runtime tables inside 2 GiB SLAB_D reservation
assert J_MAX == 34 < 42 < 48 and (M_of[34] % 257 == 0 and (M_of[34] // 257) == (1 << 24))
assert fp2_pow(_Z257, 257) == (1, 0)
Z257_TBL_B = 257 * 64       # 16,448 B (odd factor 257 F_{p^2} roots; no factor 43 since J_MAX=34 < 42)
R257_KERNEL_B = 16_448      # Rader-257 128-pt cos/sin hats + twiddles
GEO18_36_TBL_B = 337 * 32   # 10,784 B (h12/h21/hA/hBmA/haCmA, k1/G2/e2, w_S, MS_T0/T1, M1_y/M2_x)
OB128_TW_B = 127 * 32       # 4,064 B
BOT6_TW_B = 63 * 32         # 2,016 B
PRIM_ROOTS_32_B = 32 * 32   # 1,024 B
J33_SPLIT_ROOTS_B = 4 * 32  # 128 B (C33, C33_neg, I4, -I4)
TBL_BYTES_ITEMIZED = Z257_TBL_B + R257_KERNEL_B + GEO18_36_TBL_B + OB128_TW_B + BOT6_TW_B + PRIM_ROOTS_32_B + J33_SPLIT_ROOTS_B
assert Z257_TBL_B == 16_448 and TBL_BYTES_ITEMIZED == 50_912 < (2 << 30)

# m-1: verify j = 8..25 w/ 1D M1r2_t = 4*BM inside SLAB_D - TBL_BYTES_ITEMIZED
def run_sub_arena():
    ar_s = TwoEndedArena(SLAB_D - TBL_BYTES_ITEMIZED)
    spk = [0]
    def sim_s(j):
        if j <= 7: return
        BM = 32 * M_of[j]; fb = ar_s.lo_b + ar_s.hi_b
        sim_s(j - 1); ar_s.push_hi(f"s{j}_M1c", 4 * BM); ar_s.push_hi(f"s{j}_M1r0", 4 * BM); ar_s.push_hi(f"s{j}_M1r1", 4 * BM)
        ar_s.push_hi(f"s{j}_r", 6 * BM + 96); ar_s.push_hi(f"s{j}_M1r2_t", 4 * BM); ar_s.push_hi(f"s{j}_s", 3 * BM)
        spk[0] = max(spk[0], ar_s.lo_b + ar_s.hi_b)
        assert ((ar_s.lo_b + ar_s.hi_b) - fb - 96) // BM <= 30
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
SUB_PK_M1R2 = _sub_pk_ind(25)
assert SUB_PK_M1R2 == 9_663_665_760 and SUB_PK_M1R2 + (2 << 30) == 11_811_149_408 < SLAB_D

d_peak = 0
d_int_peak = 0
def sim_D(j):
    global d_peak, d_int_peak
    if j <= 25: return
    BM = 32 * M_of[j]; fb = ar.lo_b + ar.hi_b
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM + 96); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); d_int_peak = max(d_int_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - fb - 96) // BM <= 30
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); d_int_peak = max(d_int_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - fb) // BM <= 30
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34: ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); d_int_peak = max(d_int_peak, ar.lo_b + ar.hi_b)
    ar.pop_hi(f"j{j}_Mo")
    if j < 34: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(J_MAX)
# Explicit 4-row outer CRT + 2row_top arena: out_M_ntt (16*BM) on lo; out_M_coeff (8*BM) on hi (freed after fwd NTT); out_top (4*BM) on hi
_BM34 = 32 * M_of[J_MAX]
ar.push_lo("out_M_ntt", 16 * _BM34)
ar.push_hi("out_M_coeff", 8 * _BM34); ar.push_hi("out_row_pre", 2 * _BM34)
PRETX_PK = ar.lo_b + ar.hi_b
ar.pop_hi("out_row_pre"); ar.pop_hi("out_M_coeff")
ar.push_hi("out_top", 4 * _BM34)
ar.push_hi("out_in", 4 * _BM34); ar.push_hi("out_row", 2 * _BM34)
TOP_PK = ar.lo_b + ar.hi_b
ar.pop_hi("out_row"); ar.pop_hi("out_in")
ar.push_hi("out_in", 4 * _BM34); ar.push_hi("out_acc", 8 * _BM34); ar.push_hi("out_row", 2 * _BM34)
OUT_PK = ar.lo_b + ar.hi_b; d_peak = max(d_peak, OUT_PK)
ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_top"); ar.pop_lo("out_M_ntt")
ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
_LO_PIN_PK = 2 * B_N1 + 42 * _BM34
SLAB_PEAK_J25 = sum(14 * 32 * M_of[j] for j in range(8, 26)) + 11 * 32 * M_of[25] + (2 << 30)
assert ar.ev == 9238 and ar.lo_b == 0 and ar.hi_b == 0
assert graeffe_peak == 4947802324992 and newton_peak == 7737666241568 < POOL_CAP
assert stage_c_peak == POOL_CAP == 9895604649984
assert d_int_peak == 8798240506528 < OUT_PK == d_peak == 9638980354048 < POOL_CAP
assert PRETX_PK == TOP_PK == 8535173758976 < OUT_PK == d_peak == 9638980354048 < POOL_CAP
assert _LO_PIN_PK == 10742786949120 > POOL_CAP
assert SLAB_PEAK_J25 + 96 * 18 == 12616439488 < SLAB_D == 17179869184

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def inner_nat_strict(h_bits, n_cos, splits, bot_ops=720):
    hh = 1 << h_bits; assert sum(splits) + 6 == h_bits
    mid = sum(col_pass_ops(k, hh >> k, n_cos) for k in splits)
    d = 0; tw_ex = 0
    for k in splits: tw_ex += ((1 << k) - 1) * (64 * (1 << d)) * n_cos; d += k
    return mid + tw_ex + n_cos * ((hh >> 6) * bot_ops + 32 + 64)
INF = inner_nat_strict(32, 18, (7, 6, 7, 6), 720); INH = inner_nat_strict(31, 36, (7, 6, 6, 6), 720)
GEO18_H = GEO18_POS * H_SUB + 10**6; GEO36_POS = 3 * GEO18_POS + 18 * 3 + 36 * 2 + 54 + 32
GEO36_HALF = GEO36_POS * H_HALF + 10**7; EXT_SQ = 2 * INF + GEO18_H; EXT2 = 2 * INH + GEO36_HALF
ROW_B = N1 * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14) + 10**9
C_GRAEFFE = EXT2 + 31 * (11 * N1 + 10**5 + EXT2) + INF + 10**10

def make_c_row(k_max, extra_k7=Fraction(0), reg_res_k7=False):
    @functools.lru_cache(None)
    def dp(aa, cnt):
        if aa == 0: return Fraction(0)
        return min(Fraction(col_pass_ops(k, max(1, (1 << aa) >> k), cnt), max(1, (1 << aa) >> k) * (1 << k) * cnt)
                   + (extra_k7 if k == 7 else Fraction(0)) + dp(aa - k, cnt) for k in range(1, min(aa, k_max) + 1))
    def cr(M, cnt_ovr=None):
        h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
        cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
        if cnt_ovr is None:
            assert cnt == 2 if not h257 else (cnt == 257 and cnt <= min(1024, 2 * 257))
        # Sequential slice streaming fits ob128 in 128+127+1=256 regs for ANY cnt; simultaneous reg-res k=7, cnt>=2 is forbidden!
        assert not (reg_res_k7 and cnt >= 2 and k_max >= 7)
        pw = max(Fraction(3 * ar2, 2) + Fraction(35, 16) * ((ar2 + k_max - 1) // k_max), dp(ar2, cnt))
        pw += (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)
        return ceil_frac(M * pw)
    return cr

cr_newt = make_c_row(6, Fraction(0))
newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n; a_e = 0
    while (257 << a_e) < need_n: a_e += 1
    N_e = 257 << a_e; newton_ops += 5 * cr_newt(N_e) + 40 * N_e; s_n = k_n
newton_ops += 256 * 256 * 4
C_STEP1_C2N = newton_ops + 5 * 4 * ELL_C2N + INF + 2 * EXT_SQ + 10 * N1 + 10**12
C_LOOP = 143 * (2 * EXT_SQ + 15 * N1) + 45 * (2 * EXT_SQ + 19 * N1)
C_EXIT = EXT_SQ + 20 * N1 + 2 * INF; C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

cr_d = make_c_row(7, Fraction(0)); cr_d6 = make_c_row(6, Fraction(0))
def row_costs_d(M, cr_fn, cnt_ovr=None):
    h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1
    c_ov = (257 if h257 else cnt_ovr) if cnt_ovr is not None else None
    c0 = cr_fn(M, c_ov); c1 = c0 + M
    c2 = (2 * cr_fn(M // 2, c_ov) + 9 * M) if ((not h257) and a == 31) else c1
    return c0, c1, c2, c2

def compute_d(cr_fn, cnt_ovr=None):
    nD = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32); c0, c1, c2, c3 = row_costs_d(M, cr_fn, cnt_ovr)
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 4 * (c1 + c2) if ok else 4 * (c0 + c1 + c2)
        m1_r2 = (4 * (c0 + c1)) if j >= 34 else 0
        m2_r2 = 4 * (c0 + c1) if (j >= 34 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if is_r else T2_LIN_H) * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win, n_ch_tot, min_hr = M_DEG, 0, 0, 0, None
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2; rd += nD[j]; L_lo = deg - 2 * k
        M = M_of[j]; is_r = (j <= 32); c0, c1, c2, c3 = row_costs_d(M, cr_fn, cnt_ovr)
        # 2row_top: Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1), reusing out_M_ntt rows 0, 1
        rd += 2 * (c0 + c1) + 2 * (c0 + c1) + ((TOP2_LIN_R if is_r else TOP2_LIN_H) + FOLD_EX_TOP2) * M
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + k - 1) // k
            for _ci in range(n_ch):
                ch_len = min(k, L_lo - _ci * k)
                assert ch_len > 0 and (k + ch_len - 1) <= cap, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={cap}"
                hr = cap - (k + ch_len - 1); min_hr = hr if min_hr is None else min(min_hr, hr)
            assert (2 * k - 1) <= cap
            rd += RO_FOLD_4R * M + 4 * (c0 + c1 + c2 + c3) + n_ch * (4 * (c0 + c1 + c2 + c3) + (OUT_LIN_4R_R if is_r else OUT_LIN_4R_H) * M)
            n_ch_tot += n_ch
        else:
            rd += RO_FOLD_4R * M + 2 * (c0 + c1)
        deg -= k; n_win += 1
    assert min_hr == 5
    return rd + 64 * M_DEG, nD, n_win, deg, n_ch_tot, min_hr

ROW_D, node_D, n_win, rem_deg, n_ch_tot, min_outer_hr = compute_d(cr_d, None)
ROW_D_CNT1_K7, _, _, _, _, _ = compute_d(cr_d, 1)
ROW_D_CNT1_K6, _, _, _, _, _ = compute_d(cr_d6, 1)
# --- 7. Wave-11b Closures: B-1 Unfused NTT q_hat (1D Real + 1D Herm 4m/3m), MAJOR-A _b7_wc, M-2 Schlupfzahli ---
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # Fermat P-2 (381 >= 330)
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
def _meter_qhat_1d_herm(Mlen, is_3m, op):
    # Calls REAL Karatsuba _fp2_m3_op (4 mul + 5 add = 9 ops) / _fp2_mul_4m (5 mul + 2 add = 7 ops): zero add undercount!
    mfn = _fp2_m3_op if is_3m else _fp2_mul_4m
    op.lc("BETA"); op.lc("C_sc"); op.ld += 4; op.mul += 2
    for _ri in (0, 1):
        for _ in range(Mlen // 2):
            op.ld += 2; op.mul += 3; op.add += 1  # load (xr,xi) + sc*(BETA*xi, xr) + nq0
            for _c in (0, 1):
                op.ld += 4
                _pr = mfn((3, 5), (7, 11), op)
                _ = (op.a(1, _pr[0]), op.a(2, _pr[1])); op.st += 2
_qhat_met = {}
for _Mm_q in (32, 64, 86, 128, 256, 512):
    _op_mq_only = _OpC(); _op_qmul_e = _OpC()
    _mr0q = [rng.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [rng.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq_only)
    _meter_qmul([[[rng.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qmul_e)
    _ou1r, _ou1h4, _ou1h3 = _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r); _meter_qhat_1d_herm(_Mm_q, False, _ou1h4); _meter_qhat_1d_herm(_Mm_q, True, _ou1h3)
    assert _op_mq_only.mul >= 381 and _op_mq_only.tot() == 21 * _Mm_q + 390
    assert _op_qmul_e.tot() == 14 * _Mm_q + 14
    assert _ou1r.tot() == 26 * _Mm_q + 5 and _ou1h4.tot() == 36 * _Mm_q + 8 and _ou1h3.tot() == 40 * _Mm_q + 8
    _lump_q = 64 * _Mm_q
    assert _op_mq_only.tot() + _op_qmul_e.tot() <= _lump_q
    assert _op_mq_only.tot() + _ou1r.tot() <= _lump_q + (T2_LIN_R - 80) * _Mm_q
    if _Mm_q >= 64: assert _op_mq_only.tot() + _ou1h4.tot() <= _lump_q + (T2_LIN_H - 120) * _Mm_q - 1
    if _Mm_q >= 256: assert _op_mq_only.tot() + _ou1h3.tot() <= _lump_q  # 1D Herm starts at j=33 (M_33=2^31)
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Exhaustive per-level check across ALL j = 8..34 (2D_fp N/A since J_MAX=34 < 49; T2_LIN_H=124 is strictly 4m)
for _jq in range(8, J_MAX + 1):
    _Mq = M_of[_jq]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j
    if _jq <= 32:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j  # even 3m fits lump[33..34] alone; j=34 also drops M1r0,M1r1
# Bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q
_g0_map = {1: 1, P - 1: prim_fp(2 * _Mm_r)}
_R1f_r = [[[rng.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[rng.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [rng.randrange(P), rng.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [padd(_R1f_r[0][0], pmul_exact(_nq_b1, _R1f_r[1][0])), padd(_R1f_r[0][1], pmul_exact(_nq_b1, _R1f_r[1][1]))]]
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
    _rt2_b1.append([[_inv_1dr([(_r2e_q[rr][0][kk] * _r1qe_q[0][cc][kk] + _r2e_q[rr][1][kk] * _r1qe_q[1][cc][kk]) % P for kk in range(_Mm_r)], _g_q, _INV2) for cc in range(2)] for rr in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for rr in range(2):
    for cc in range(2):
        _o2_b1 = [(_rt2_b1[0][rr][cc][kk] + _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)] + [(_rt2_b1[0][rr][cc][kk] - _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)]
        _ref_b1 = padd(pmul_exact(_R2f_r[rr][0], _R1q_b1_ref[0][cc]), pmul_exact(_R2f_r[rr][1], _R1q_b1_ref[1][cc]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# Bit-exact check (1D Herm, M=86=2*43, r=0,1): unfused NTT-domain q_hat update + real _fp2_mul_4m / _fp2_m3_op
def _peval_fp2(poly, x):
    acc = (0, 0)
    for cc in reversed(poly): acc = fp2_add(fp2_mul(acc, x), (cc, 0))
    return acc
_z43_b1 = next(c for b in range(1, 50) if (c := fp2_pow((b, 1), (P * P - 1) // 43)) != (1, 0))
_zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh_lin) == (1, 0) and fp2_pow(_aMh_b1, _Mh_lin) == (P - 1, 0)
_R1h_b1 = [[[rng.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = padd(_R1h_b1[0][0], pmul_exact(_nq_b1, _R1h_b1[1][0]))
assert len(_R1qh_b1) == _Mh_lin + 1
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh_lin // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_lin // 2): assert _got_h[1] == 0
        else: assert (_got_h[0], (-_got_h[1]) % P) == _peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_lin - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_lin, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_lin, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_lin + 8 and _oh_qh3.tot() == 40 * _Mh_lin + 8

# MAJOR-A: Derived base-case j=7 receipt (64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]
# M-2: Quantified Schlupfzahli outer-window headroom walk across all 46 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias, _sw_min = M_DEG, 0, 0, 0, None
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_of[_sw_j] - (_sw_k + 1)
    _sw_min = _sw_hd if _sw_min is None else min(_sw_min, _sw_hd)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert (_sw_tot, _sw_tight, _sw_alias, _sw_min) == (46, 39, 0, 1) and _sw_tot == n_win
# Transparency sensitivity: k<=6 at cnt=2 (power-of-two j=8..33)
ROW_D_K6_CNT2, _, _, _, _, _ = compute_d(cr_d6, None)
assert ROW_D_K6_CNT2 == 2_352_227_926_095_816

ROW_E = 10**11; ROW_F = (1 << 31) * (2 * (L_ARITH + L_CONST_LOADS + 30) + 14)
ROW_G = 1_000_000 + 6 * INV5_MULS + 2 * C_NORM; ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG; FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert INF == 4665609552456 and INH == 4511611487368 and newton_ops == 31962004060269
assert ROW_B == 61075434949120 and ROW_C == 5031015327634801
assert ROW_D == 2275431290979864 and ROW_EFG == 1796513085034
assert N_MAX == 7369318566648819 and FOOTPRINT == 9912786616320
assert n_win == 46 and n_ch_tot == 80 and rem_deg == 188 and min_outer_hr == 5
assert node_D[31] == 23838068179936 and node_D[32] == 50326408138720
assert node_D[33] == 106316882160104 and node_D[34] == 230673029616592
assert row_costs_d(M_of[33], cr_d) == (149829193793, 151976677441, 166178857090, 166178857090)

_fermat_inv_w = INV_MUL_OPS
assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + L_CONST_LOADS + 256 + (L_ARITH + L_CONST_LOADS) + 720 + 479 + 1649 + 704 + 1600
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + _fermat_inv_w + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 907_424 and _code_regs_inlined == 1_370_464
assert _code_regs_est < _code_regs_inlined < CODE_REGS

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
_mgn_tot = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0005") and Decimal(M_CLAIM) - m_raw > Decimal("0.0005")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM) < Decimal("67.15250")
assert t_cnt1_k7 > Decimal(T_CLAIM) and t_cnt1_k6 > Decimal(T_CLAIM)

_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals(): _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}"
_cl_doc = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_doc["rounds"] == R == 10 and _cl_doc["target_profile"] == "poseidon-orchard-r10-prefix-v1"
assert _cl_doc["attack_class"] == "ordinary-collision" and _cl_doc["lane"] == "exploratory" and _cl_doc["submission_state"] == "ready"
_cl = _cl_doc["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and _cl["time_unit"] == "target-compressions"
assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and _cl["preprocessing_log2"] == 20
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199") and _cl["nonuniform_advice_log2_bytes"] == 0

delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-148) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64)); eps_cz = Decimal(2) ** Decimal(-240)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

print(f"CLAIM_SYNC_OK={_claim_file.name}")
print(f"N_MAX={N_MAX:,} t_raw={t_raw:.7f}<{T_CLAIM} m_raw={m_raw:.7f}<{M_CLAIM} norm={NORM_CLAIM} mgn={_mgn_tot:.7f}")
print(f"OUT_PK={OUT_PK:,} ({100*OUT_PK/POOL_CAP:.4f}%) PRETX_PK={PRETX_PK:,} ({100*PRETX_PK/POOL_CAP:.4f}%) LO_PIN={_LO_PIN_PK:,} ({100*_LO_PIN_PK/POOL_CAP:.4f}%)")
print(f"CNT1_K7={ROW_D_CNT1_K7:,} t={t_cnt1_k7:.6f} raw={t_cnt1_k7+m_raw-20:.5f} mgn={t_cnt1_k7+m_raw-20+_mgn_tot:.5f}")
print(f"CNT1_K6={ROW_D_CNT1_K6:,} t={t_cnt1_k6:.6f} raw={t_cnt1_k6+m_raw-20:.5f} mgn={t_cnt1_k6+m_raw-20+_mgn_tot:.5f}")
print(f"LIN_M_R=({_op_m3r.tot()+8*_Mm_r}/{_Mm_r},{_op_t2r.tot()+8*_Mm_r}/{_Mm_r},{_op_o4r.tot()}/{_Mm_r}) LIN_M_H=({_om3h.tot()+8*_Mh_lin}/{_Mh_lin},{_oh2.tot()+8*_Mh_lin}/{_Mh_lin},{_ot2h.tot()+8*_Mh_lin}/{_Mh_lin},{_oo4h.tot()}/{_Mh_lin})")
t_k6_cnt2 = (Decimal(N_MAX - ROW_D + ROW_D_K6_CNT2) / Decimal(C_NORM)).ln() / Decimal(2).ln()
print(f"CODE_REGS_EST={_code_regs_est:,} INLINED={_code_regs_inlined:,} CAP={CODE_REGS:,} FERMAT_P2_B={32*_fermat_inv_w:,}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} TBL_BYTES={TBL_BYTES_ITEMIZED:,} SUB_PK_M1R2={SUB_PK_M1R2:,} D_INT_PK={d_int_peak:,} SCHLUPFZAHLI=({_sw_tot},{_sw_tight},{_sw_alias},{_sw_min})")
print(f"K6_CNT2={ROW_D_K6_CNT2:,} t={t_k6_cnt2:.6f} raw={t_k6_cnt2+m_raw-20:.5f} mgn={t_k6_cnt2+m_raw-20+_mgn_tot:.5f}")
print(f"MOLLER_STATS={_m_stats} DMQR_MET={_dmqr_met} BATCH_60={batch_summary[60]} BATCH_124={batch_summary[124]}")
print(f"ALL R10 R5 APPENDIX A CHECKS PASSED!")
```
