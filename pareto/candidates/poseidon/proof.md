# Ordinary Collision Bound for Orchard Poseidon `r = 21` (`poseidon-orchard-r21-prefix-v1`) -- Revision R13 (Wave-11b: `B-1` `q_hat`, `m-1` `M1r2_t`, `M-1` `F_{p^2}` Table, `M-2` ABORT Guards & `MAJOR-A` `nd[7]` Receipt)

**Target:** `poseidon-orchard-r21-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 21` partial rounds `4..24`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(21) = 216 + 21 * 21 = 657`), projected by `hashsmash-orchard-tm-v1`.
**Revision Status:** Honest **Wave-11b hardening closure** revision superseding `R12` (`0e5d8d73`, `118.81954`) and live `R11` (`d7e73b42-1d9b-4c89-9e9b-88d046c7178b`, `26795a71`, `118.81954`, `0.00000` bits score delta) to close `B-1`, `m-1`, `M-1`, `M-2`, `MAJOR-A`, `Nulltarnig`, and `pos_refute_r21_0e5d8d73` `MINOR-1..5`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 70.12660` (`N_MAX = 846,285,863,198,949,729,784,955` primitive operations; raw `log2(N_MAX / 657) = 70.1257417`, `+0.0008583` bits upward margin)
- `memory_log2_bytes = 68.69294` (`FOOTPRINT = 476,846,166,508,268,683,264` bytes; raw `log2(FOOTPRINT) = 68.6920858`, `+0.0008542` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered in Appendix A `OpMeter`, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `70.12660 + max(0, 68.69294 - 20) = 118.81954` (**`0.00000` bits** vs `R12` `0e5d8d73` and live `R11` `d7e73b42` at `118.81954`; **`-0.01472` bits** vs `R6b` `15112f2a` at `118.83426`; **`-0.02839` bits** vs `R8` `d9e5d2d3` at `118.84793`; **`-0.06471` bits** vs top external rival `0f22605b` at `118.88425`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

**Revision R13 Summary (Wave-11b Hardening Closure on `R12` `0e5d8d73`, `0.00000 b` Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the disjoint Branch A (`midQ_only + coeff Q*R1` on early return, `35*M + 404 <= 32 * 2^{j-1}`) and Branch B (`midQ_only + unfused in-place NTT-domain q_hat update` when continuing to `R2 * R1q`) inside `NODE_OVH_COEF * 2^{j-1} + T2_LIN_* slack` (`NODE_OVH_COEF = 32`) with zero score change: **1D Real** (`26*M + 5`, `47*M + 395 <= 68*M` for `j = 8..32`, `<= 128*M` at `j = 33`), **1D Herm `4m/3m`** (incl. `j = 48` `O_2` `k_43 = 7, k_r = 12345`: `36*M + 8` / `38*M + 8`, `57*M + 398 <= 87.23*M` / `59*M + 398 <= 71.23*M`), and **`2D_fp` contiguous `r`-outer** (`52*M + 3`, `73*M + 393 <= 84*M` using net `t2 = 144*M` leaving `20*M` slack inside `T2_LIN_2D = 164`, `+11.00*M` surplus across all `j = 49..59`).
2. **`m-1` & `M-1` (`TwoEndedArena` 1D `M1r2_t = 4*BM` + `33,153`-entry `F_{p^2}` table):** Pushes `M1r2_t = 4*BM` on `hi` for `j <= 48` (`D_PEAK = 459,744,427,010,997,354,496` B unchanged, `t1_live <= 30*BM` asserted, `D_EV = 5,301,338,110`, `+536,866,816` events). Itemizes `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B) in `SLAB_D` (`tables_b = 511,496,718,528` B, `slab_used = 1,437,815,859,812,544` B, `15.96%` of `2^53`, `FOOTPRINT` unchanged), asserts ground-truth `W_{2^31}^{2^30} = -1`, and pins `_sc48_nz`'s exact `43 * 2^31` multiplicative-order factor (closing Opus `MINOR-5`).
3. **`MAJOR-A` (Derived `nd[7] = 196,608` receipt + Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `nd[7] = 196,608` (`58,207,660,913,467,406` leaves, `1.3523%` of `N_MAX`, `0.0196423 b`) in Appendix A via the exact worst-case formula `_b7_wc = 98,208 <= 196,608` (`2.002x` headroom), an `_OpC`-metered base-case Euclid sweep over `n_in in (64, 100, 120, 126, 127, 128)` x `6` random inputs (`<= 196,608`), and a conservative 10-ops/coeff 4-entry `Rm` envelope (`174,468`, `1.127x` headroom), and itemizes straight-line Fermat `P - 2` (`330` words = `10,560` B) inside `CODE_REGS` (`1,423,648` B = `67.88%` shared; `1,886,688` B = `89.96%` `2x`-inlined).
4. **`M-2` (Live `d0 - d1 > 1` `ABORT` guards incl. post-midQ early return):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` / `("ABORT", -1, -1)` with live `d0 - d1 > 1` and `deg(q) > 1` guards at base-loop, base-exit, pre-CRT3 (`R1` and `R2`), post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, and post-midQ; adds non-vacuous direct unit tests for all 4 guard classes plus a recursive-step `base_j = 6` `d0 - d1 > 1` crossing test and symbolic `max_nin_at[j] <= 2^j <= 4*M_j` induction from `j = 59` down to `j = 8`.
5. **`Nulltarnig`, Wave-11c framing & Opus `MINOR-1/3/4/5` closures:** `experiments/exp_r21_probe.py` omits out-of-scope calibration keys rather than emitting `0` or `null` (matching `experiments/runner.py:369`, which rejects JSON `null`) and clarifies legacy `_hgcd3` vs `_hgcd3_moller`; `H-ONE` and `H-NORMAL` cite `experiment:r21-symmetric-pair-lowbyte-probe` in `evidence_ids` as replay-bound finite-width context (exact trial counts and SEs disclosed); tautological `Spiegelassaert` mirror asserts in `_hgcd3_moller` are replaced by direct citation of `MOLLER_LEN_OVERFLOW` and `MOLLER_T1_MISMATCH`; `_fold4to2_lin` is explicitly value-checked on `len = 4*M + 1`; and `Schlupfzahli` window exposure is quantified across all `86` outer windows (`63 / 86 = 73.3%` with `<= 1` coeff headroom, `0` aliasing).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 21)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..24` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Pure `F_p` 2D Stage D transforms (`j = 49..59`): `M_j = n2 * B` with `n2 = 2^30` and `B = 2^(j - 32)` (`2^17..2^27`), satisfying `4 * n2 = 2^32 | (p - 1)` and `2 * B <= 2^28 | (p - 1)` identically in `F_p` (no extension field needed for `X^M - {1, -1, i, -i}`).
   - Normalization denominator: `C(21) = 216 + 21 * 21 = 657` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 21` partial rounds (`4..24`), and `4` full rounds (`60..63`), totaling `27` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^27 = 7,450,580,596,923,828,125`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #8 and `experiments/exp_r21_probe.py`) proves the leading coefficient is nonzero:
`f_D_r21 = 0x36b153bb044072edf9f26b65249c0916ff2a474ed84a710a60ff678516cb3a3 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 3,725,290,298,461,914,062`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r21 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r21 * c^{2m}`. Let `g_tilde_c(t) = f_D_r21^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r21-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(21) = 657`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7` (`k = 1, 2` sit 1 op below `18, 22`).
  - **Per-slice pointer advance (`_meter_slice_loop`, derived with `_OpC` in Appendix A):** `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `181` at `128`, `72` at `43`, `13` at `2`, `9` at `1`), counting `1` loop init, `3` ops per 8-way unrolled group, `2` remainder-loop header ops, `3` ops per tail slice, `2` exit ops, and `1` explicit base-pointer advance per slice. The exact same `_meter_slice_loop` helper drives `Rader-257`/`_op_c2`/`_op_u2` (`181`, replacing `R9`'s bare `64`) and `Rader-43` (`72`, replacing `R9`'s bare `64`); inner `dif128`/`dit128` butterfly schedules are straight-line unrolled inside `CODE_REGS` (`<= 2 MiB`, asserted in Appendix A).
  - **Per-slice `k = 7` extra overhead (`_meter_slice_loop(cnt, True)`):** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7` (2 ptr-step + 2 tw-bank/spill-select ops on the full 256-reg file: `128 data + 127 tw + 1 tmp = 256`, independently verified via `_sim_k7_spill_regs()` and a `col_pass_ops` delta assert in Appendix A).
  - **Documented `j = 0` trivial-twiddle specialization & `zu` layer-0 pruning (`M-1` closure):** On any radix-2 butterfly pass of size `2^k` (`k = 1..7`), every `j = 0` butterfly multiplies by `w^0 = 1`, eliminating exactly `2^k - 1` modular multiplies per `2^k`-word block (`ob64`: `704 -> 641`, saving `63` ops; `ob128`: `1,600 -> 1,473`, saving `127` ops; `_OpC`-verified bit-exact for all `k = 1..7` in Appendix A). On zero-padded (`zu = True`) transforms, layer 0 is disjoint from `j = 0` on the remaining layers (`ob128`: `1,473 -> 1,345`, saving `128 + 127 = 255` ops total, `_OpC`-verified bit-exact for all `k = 1..7`). In `pow2_c(a, zu, cnt, kmax)`, we credit ONLY the single optimal bottom pass `kbot = max(_dp_splits(a, cnt, kmax)[1])` (e.g., `a = 30, cnt = 1024` has optimal split `(6, 6, 6, 6, 6)` so `kbot = 6` [`63/64`], NOT `7`; `a = 32, cnt = 1024` has `(6, 6, 6, 7, 7)` so `kbot = 7` [`127/128`]), and we set **`tw_disc = 0` whenever `cnt == 1`** (zero un-modeled discount in `C_STEP1` or any Stage D `cnt = 1` fallback). Appendix A exhaustively asserts `pow2_c` against `honest_perword` across all `kmax in {6, 7}`, `cnt in {1, 2, 128, 256, 257, 1024}`, and `a in 1..32`.
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Scaling-constant & leaf-constant audit (`ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`):** `r = 21` uses `GT 69/96` (`ob128m`) rather than TFT (`0` `TOP7_prime` calls). `ODD_C[257]` is raised `32.0 -> 33.0` to absorb `_meter_slice_loop(128) = 181` with positive headroom. Every kernel constant and all **15 linear budgets + `RO_FOLD4_COEF`** are metered with `_OpC` in Appendix A: `r3-ob64` (`2,467` ops), `ob128` (`1,600` ops, `1,473` w/ `j=0`, `1,345` w/ `zu+j=0`, `155 <= OB_CONST[7] = 269`), `ob128m` (streamed `D_br`, `128` RAM loads, `3,200` ops), `DFT_3` (`16` ops/3-vec resident `= 5.333 <= 5.70` ops/w; `18` ops non-resident), `Rader-257` 1-pass (`7,095 / 7,099 <= 8,481`), strict 2-pass `<= 195`-reg (`7,414 / 7,418 <= 8,481 = 257 * 33.0`), full 514-word glue `F_{p^2}` `Rader-257` (`16,678 / 16,553 <= 16,962 = 514 * 33.0`), `Rader-43` with `_meter_slice_loop(43) = 72` (`1,077 / 1,104 <= 1,161 = 43 * 27.0`; `+22` extra negs `1,099 / 1,126 <= 1,161`), `O_2` `combine`/`uncombine` (`3,464 / 3,467 <= 3,598 = 7 * 514`; `j = 48` `k_43 != 0` `full_z = True` `+258` ops plus metered `1.0 * M` `G0_48` twist `+514` muls: `4,236 / 4,239 <= 9 * 514 = 4,626`), `GT 69/96` sparse `r3` (all 6 nonzero patterns metered), `RO_FOLD4_COEF = 72` (`44.03 * M <= 72 * M`, real `_OpC` inside both 1D and `2D_fp` loops), all 6 1D linear budgets under Moller `4M -> M` fold + 26-op CRT3 wrap-fix+c0 (`T1_LIN_R = 108`, `T2_LIN_R = 84`, `OUT_LIN_R = 120`, `T1_LIN_H = 150`, `T2_LIN_H = 144`, `OUT_LIN_H = 162`, incl. `il = 8*M`), all 3 `2D_fp` budgets (`T1_LIN_2D = 164` incl. Moller `4M -> M` + wrap-fix net of `ii`'s `2*M`, `T2_LIN_2D = 164`, `OUT_LIN_2D = 184`), all 3 4-row outer budgets (`OUT_LIN_4R_R = 152`, `OUT_LIN_4R_H = 212`, `OUT_LIN_4R_2D = 232`), and all 3 outer `2row_top` (`X^{2M} - 1`) budgets (`OUT_LIN_2R_R = 80`, `OUT_LIN_2R_H = 106`, `OUT_LIN_2R_2D = 120`).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`, `VCNT`, or `2D_fp` `1024`-tile) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 69/96` Pass 0 (`k_io = 5`, `Q = 96`, `m = 69`, `max_u = 35`) | `96` | `31 + 2` | `8 + 1 + 70` | **`208`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` resident) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r21` (`156` literal loads/call billed) | `15` | `0` (or `156` res.) | `0` | **`15` (`171`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

(Explicitly forbidden: simultaneous `k = 7, cnt >= 2` would require `2 * 128 + 127 + 1 = 384 > 256` field registers.)

---

## 4. Stage B: `389`-Op + `156`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`155 ADD + 234 MUL = 389` Arithmetic + `156` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 27-S-box-layer bypass line to **exact `155 ADD + 234 MUL = 389` canonical `F_p` arithmetic ops plus `F-COST-LOADS(21) = 5 * 21 + 51 = 156` nontrivial constant-literal loads** (`148` distinct, zero `0`/`1` literals; `OUTSCALE = 0x368aecfe4b008af493a6c14a2f253b3bd0707701930cba97099c5582a0efeb37` folded into Stage B/F scaling). Every call bills all `156` literal loads (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 21)` in Appendix A Check #12). Constants pin SHA-256: `6ce59debc7b5685af79adef89144e919d240351782795013c1ebbb9bc087c5d0` (asserted in Appendix A via `sha256(json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r21": _RC_R_HEX}, separators=(",", ":"), sort_keys=True))`; matches canonical slice of `pareto/orchard-pallas-constants.json`, file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 289,120,580`, `n1 = K * h = (2K) * h' = 3,725,290,307,101,655,040` (`pad = 1.0000000023`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r21)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (389 + 156 + 29) + 8 = 1,156` ops/point (wrapper `_OpC` verified `18 <= 66` in Appendix A), followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 1,156 * n1 + EXT_GR + 2 * n1 = 5,633,657,266,922,260,829,014` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 69/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^59`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..59` (`cnt = 1` strictly sequential for 1D `k <= 42` with **`tw_disc = 0`**, zero-truncation 2D for `k >= 43`, recomputed under `OB_CONST`, `_meter_slice_loop`, `K7_SLICE_EXTRA = 4 * cnt`, and `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`), then `q_0` (`3 * c_35`, `c_35 = 2,873,616,026,829`) and `M_1^* = M_1 - q_0 g^(31)` (`2^25 + 1` overlap-add chunks of length `2^35`), then `q = floor(Y^{2^59} M_1^* / g^(31))` (`2 * fq + iq`, `fq = 187,971,241,247,189,762,048`, `iq = 192,582,927,265,617,149,952`), evaluate `q(O1)` and `q_0(O1)` (one full `EXT_SQ`), apply `R_0(y) = -(y^{2^59} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #7) alongside batch inversion (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3 * B_N1 = 357,627,869,481,758,883,840` B `< 4 * B_N1 = POOL_CAP` (`4 * 32 * 2^59 = 73,786,976,294,838,206,464` B `<= 2 * B_N1 = 238,418,579,654,505,922,560` B).
3. **163 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til`, `k1_til` on `O1` and `A2_til`, `G2_til`, `e2_til[t]` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes: `118` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4 * B_N1 = POOL_CAP` (`e2_til` is `32 * K = 9,251,858,560` B inside `SLAB_D`).

### 5.1 Good-Thomas `3 x 2^28` / `3 x 2^29` `69/96` Outer `V^H D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `OB_CONST`, `_meter_slice_loop`, and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 223,490,493,760,975,314,888` ops.
- `INNER_H_TOT = 217,826,928,023,531,503,496` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 578,241,159`, `4K - 1 = 1,156,482,319`), we use **Good-Thomas `3 x 2^28 = 805,306,368` (`geo_ext`, `unit = 8,388,608`) and `3 x 2^29 = 1,610,612,736` (`x_conv`, `unit = 16,777,216`) keeping `69/96` cosets (`k_io = 5`, `M_act = 578,813,952` and `1,157,627,904`, `99.9010%` fill, strictly divisible by `128`, `VCNT = 12,288`)**:
- **Zero twiddle spilling in Pass 0 (`208 <= 256` field regs):** Because `2^a2 < K_in < 2 * 2^a2` (`n_two = K_in - 2^a2`, `n_one = 2^a2 - n_two`, `n_zero = 0`) and `unit | 2^a2`, `(3 * i) mod unit` is a bijection on `Z/unitZ`, so every unit receives either `34` or `35` active inputs (`max_u = 35` at both `geo_ext` and `x_conv`). Holding all `35` running `(w_i(p), step_i)` pairs in registers uses `96 data + 31 ob32 tw + 2 (w3, w3^2) + 1 scratch + 70 twist/step + 8 temps = 208 <= 256` field regs (`48` spare regs). `io_setup` explicitly charges `+4 * max_u = 140` ops/unit.
- **Honest `_OpC`-metered sparse `r3`:** Exact `F_p` metering across all 6 nonzero `(b0, b1, b2)` patterns gives Fwd `(0, 2, 2, 5, 5, 6)` ops and Trans `(2, 4, 4, 6, 6, 6)` ops. We charge `r3_f = 6 * n_two + 2 * n_one` and `r3_t = 6 * n_two + 4 * n_one`.
- **Full `5`-layer `ob32`, middle pass (`k <= 6`), and `ob128m`:** Zero L0 pruning (`(3 * 5 * Lx) // 2`), middle pass `splits = (5, 5, 6)` for `geo_ext` and `(5, 6, 6)` for `x_conv` (strictly `k <= 6`, `<= 128` regs, billing full `loop_ctrl(12288) = 16,901`), and fused `ob128m` (`662 + 3200 * VCNT + loop_ctrl(VCNT)`, `193 <= 256` regs, streamed `D_br`).
- **Exact `27 x 27` decoupled Vandermonde `D_br` (Section 7.2):** Dropping the `27` cosets `k mod 96 in {69..95}` decouples into `unit` independent `27 x 27` linear systems with a single matrix `V_{i,q} = w_96^{(69+i)(69+q)}` (`23,328` B, inverted online once inside `ROW_SETUP_ONLINE = 10^13`), verified bit-exact end-to-end over real Pallas `F_p` at both `Lx = 3,072` and `Lx = 12,288` (`% 128 == 0`, `3,456` dropped bins `== 0`) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 862,064,323,658,938,911,270`, `X_CONV = 884,117,235,251,481,285,702`
- `EXT_SQ = 1,309,045,311,180,889,541,046`, `EXT_GR = 1,319,771,091,298,544,292,694`
- `C_GRAEFFE = 42,806,877,644,315,846,443,352`
- `C_STEP1 = 5,654,007,201,486,852,768,739`
- `C_LOOP = 434,977,937,733,357,546,364,356`
- `C_EXIT = 3,521,133,139,398,836,198,802`
- **Total `ROW_C` = `486,959,955,718,559,081,775,249`** ops.

---

## 6. Stage D: **Moller Pure-Matrix 3-Row HGCD (`_hgcd3_moller`)** `jm = 59` `DRf=(59,60) DRo=(60,60)` + **4-Row CRT Outer Loop & `2row_top` (`X^{2M} - 1`)**

Stage D executes **Moller's pure-matrix Half-GCD (`_hgcd3_moller`)** returning `(Ro, d0, d1)` / `("ABORT", -1, -1)` (eliminating `r0t, r1t` and omitting `Apply 2` legitimately at every recursion level `j = 8..59`). Every recursive call receives `M_j = M_info[j][0]` directly (never a `bit_length()` heuristic that could double `Mr` at depth `d >= 2`; enforced by `MOLLER_LEN_OVERFLOW` and `MOLLER_T1_MISMATCH` across `d = 0, 1, 2, 3`, and symbolic induction `max_nin_at[j] <= 2^j <= 4 * M_j` from `j = 59` down to `j = 8` with `max_nin_at[8] // 2 <= 128`):
1. `R1, d0t, d1t = _hgcd3_moller(a[s1:], b[s1:], kt, j - 1)` (`nd[j - 1]`, `Mr_child == M_{j-1}`; propagates `ABORT` and checks `_check_pre_crt3_deg(s1 + d0t, s1 + d1t)`).
2. **Full Apply 1 (3-row `4M+1 -> M` fold + exact 59-op 3-coeff CRT3 wrap recovery):** At depths `d >= 2` (both `R1` and `R2` branches), recursive inputs can reach `n_in = 2^{j-1} = 4*M_nom` (`len(a) = len(b) = 4*M_nom + 1`), producing `deg(r0_ex) <= 3*M_nom + 1` (`len <= 3*M_nom + 2`) and `deg(r1_ex) <= 3*M_nom` (`len <= 3*M_nom + 1`). `_fold4to3_lin` explicitly folds `a[4*M_nom]` and `b[4*M_nom]` into `r0[0], r1[0], r2[0]` (`X^{4M} === 1 mod (X^M - {1, -1, i})`, `+4` ops per polynomial, `+8` ops/node; zero silent drop of `a[4*M_nom]`). Because the 3-row CRT modulus is `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i` (`X^{3M+t} === i*X^{2M+t} + X^{M+t} - i*X^t` for `t in {0, 1}`, valid for all `M >= 2`), all three overflow coefficients (`c0_0 = r0[3M]`, `c0_1 = r0[3M+1]`, `c1_0 = r1[3M]`) are recovered in **exact `O(1)` (`59` `_OpC`-metered ops/node incl. every `ld`, `st`, `add`, `sub`, and `mul`, plus 3 scalar registers for `c0_0, c0_1, c1_0`)** via `p_{3M+t} = i * (y[t] - p_t)` (`_crt3_unwrap3_lin` / `_mul3_crt_exact_3c`, verified bit-exact vs exact schoolbook `R1 * (a, b)` at depths `d = 0, 1, 2, 3` for `j = 8, 9, 10` in Appendix A Check #13, hitting all 3 nonzero unwrap paths `c0_top0, c0_top1, c1_top0 > 0`). Non-power-of-2 Hermitian `M_j` (`j = 34..48`) satisfy `3*M_j - 1 >= 3*2^{j-2} + 1` and `4*M_j >= 2^j + 1` with positive slack (asserted in Appendix A).
3. Quotient step (`B-1` disjoint Branch A / Branch B + live `M-2` `ABORT` guards): checks `d0 - d1 > 1` and `deg(q) > 1` before and after `midQ`, returning `("ABORT", -1, -1)` on violation (incl. post-unwrap early return, post-midQ early return, and post-midQ). `midQ_only` (`21*M + 390` ops incl. straight-line Fermat `P - 2` `inv_mod = 381`, `330` words itemized inside `CODE_REGS`) serves two disjoint branches inside `NODE_OVH_COEF * 2^{j-1} + T2_LIN_* slack` (`NODE_OVH_COEF = 32`, `64 * M_nom`): (i) **Branch A (post-midQ early return):** coeff-domain `Q * R1` (`14*M + 14`, total `35*M + 404 <= 32 * 2^{j-1}` across all `j = 8..59`, zero `q_hat` / zero `t2`); (ii) **Branch B (continue to `R2 * R1q`):** unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero coeff `Q * R1`, zero extra arena memory): **1D Real** `26*M + 5` (`47*M + 395 <= 68*M` for `j = 8..32`, `<= 128*M` at `j = 33`), **1D Herm `4m/3m`** `36*M + 8` / `38*M + 8` (`57*M + 398 <= 87.23*M` / `59*M + 398 <= 71.23*M` for `j = 34..48`, incl. `j = 48` `O_2` `k_43 = 7, k_r = 12345`), and **`2D_fp` contiguous `r`-outer** `52*M + 3` (`73*M + 393 <= 84*M` for `j = 49..59`, using net `t2 = 144*M` leaving `20*M` slack inside `T2_LIN_2D = 164`, `+11.00*M` surplus). Combined `divmod + coeff Q*R1` (`41.09*M <= 64*M` at `M = 64`, `39.53*M <= 63*M` at `M = 86`) also remains verified in Check #4e. Base-case leaf **`nd[7] = 196,608`** (`58,207,660,913,467,406` leaves, `1.3523%` of `N_MAX`, `0.0196423 b`) is derived in Appendix A via `_b7_wc = 98,208` (`2.002x` headroom), `_OpC`-metered Euclid sweep (`n_in in (64, 100, 120, 126, 127, 128)`), and a 10-ops/coeff 4-entry `Rm` envelope (`174,468`, `1.127x` headroom). At `d >= 2`, `deg(R1q)` reaches `M_nom` (`len = M_nom + 1`), which `_mul2_h_p1` explicitly folds mod `X^M +- 1` (`X^M === +-1`) in Step 5 (`deg(Ro) <= 2*M_nom - 1 < 2*M_nom`).
4. `R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:], 2*rd, j - 1)` (`nd[j - 1]`, `Mr_child == M_{j-1}`; propagates `ABORT` and checks `_check_pre_crt3_deg(s2 + d0t2, s2 + d1t2)`).
5. **MatMul:** `Ro = R2 * R1q` (exact under 2-row CRT `X^{2M} - 1`, `len <= 2*M - 1 <= 2*M`), returned immediately with **no `Apply 2`**.

Because `nd[j]` returns `Ro` only, the **outer loop** applies `Ro` across **both**:
- **Top `2k` (`2row_top` mod `X^{2M} - 1`, reusing `out_M_ntt` `{1, -1}` cached rows `(0, 1)` in Check #4e ordering):** Stream-folds `(a[L_lo:], b[L_lo:])` (`len <= 2*k + 1 <= 4*M`, `_fold4to2_lin` explicitly value-checked on `len = 4*M + 1`) into `out_in` (`4*BM_59`), computes `(top_r0, top_r1) = Ro * (a[L_lo:], b[L_lo:])` (exact `len(top_r0) <= 2*M`, `len(top_r1) <= 2*M - 1 <= 2*M`, zero wraparound under `H-NORMAL`, verified on `j = 8, 9, 10`), and charges `2*(f0 + f1) + 2*(i0 + i1) + lin_top * M` (`OUT_LIN_2R = (80, 106, 120)`). **`H-NORMAL` crossing-quotient caveat (`Schlupfzahli` exposure):** if a crossing quotient hits `deg(q_last) = 2`, then `deg(r0_end) = k + 2 = 2*M` wraps modulo `X^{2M} - 1` (demonstrated directly in Appendix A Check #13 at `M = 64, k = 126`, caught by `aborts_base_exit` with `chk_q = True` and wrapping under `chk_q = False`); walking all `86` outer windows shows **`63 / 86` (`73.3%`) sit with `<= 1` coefficient of headroom** (`0` windows already aliasing). `2row_top`'s `< 2*M` bound strictly relies on the live `deg(q) <= 1` and `d0 - d1 <= 1` `ABORT` guards inside `_hgcd3_moller` firing before returning `Ro`. Across all `86` windows on `r = 21`, `L_lo > 0` (`n_le0 = 0`; the `L_lo <= 0` fallback branch charges `RO_FOLD4_COEF * M + 4*(f0 + f1) + 2*(f0 + f1) + 2*(i0 + i1) + lin_top * M` for completeness).
- **Lower `L_lo` in 4-row CRT `X^M - {1, -1, i, -i}` chunks (`cap = 4*M`, true single-buffer in-place top-down overwrite safety):** Since `deg(Ro) = k - 1 = 2*M - 3`, multiplying `Ro` by a length-`k` chunk yields `len(Ro * chunk) = 2*k - 1 = 4*M - 5 <= 4*M` (asserted on every chunk of all `86` windows / `165` chunks, min headroom `+5`). Processing **`2row_top` FIRST** (writing `[L_lo : deg + 1]`, zeroing past `len(top)`), then iterating chunks **top-down `ci = n_ch - 1, ..., 0`** inside a **single shared buffer** (`_buf_a, _buf_b`: reading `[ci*k : ci*k + ch_len]` into `out_in`, writing 4-row product into `out_acc`, overwriting `[ci*k : ci*k + ch_len]` with `out_acc[:ch_len]`, and adding `out_acc[ch_len : ch_len + k]` into `[ci*k + ch_len : ci*k + ch_len + k]`) never clobbers any unconsumed lower coefficient (reversing chunk order fails bit-exactness on the shared buffer; Appendix A Check #13). `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`:

1. **Levels `j = 8..32` (1D real `F_p`):** `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**; zero `k = 7` on real `cnt = 2`).
2. **Level `j = 33` (1D real `F_p`):** `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the true `W_{2^33}` Row-2 even/odd split).
3. **Levels `j = 34..41` (1D Hermitian `F_{p^2}`):** `M_j = 257 * 2^(j-10)` (`Q = 257`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7` in `256` regs). At `j = 41` (`M_41 = 257 * 2^31`), Row 2 uses `W_{2^33} = C41 * u` and Row 3 uses `alpha_3 = (0, C41)^3` (`c3 == c2`, verified in Check #4c).
4. **Levels `j = 42..48` (1D Hermitian `F_{p^2}`):** `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, `eff_cnt = 1,024`, streamed `k <= 7` in `256` regs, `M_48 = 71,195,525,382,144`). At `j = 48` (`M_48 = 3 * 43 * 257 * 2^31`, `33,153 % 4 == 1`), Row 2 uses `W_{2^33} = C48 * u` and Row 3 uses `alpha_3 = (0, C48)^3` (`c3 == c2`, verified in Check #4c). At `j = 48` `k_43 = 0`, `o2_combine_slice` / `o2_uncombine_slice` load the full `z_pows` (`514` vs `256` words, `full_z = True`, `+258` ops: `3,722 / 3,725 <= 8 * 514`) and execute the `1.0 * M` `G0_48` twist multiply (`+514` muls: `4,236 / 4,239 <= 9 * 514 = 4,626`). For actual **`k_43 != 0` `F_{p^2}` slices** (`257` `F_{p^2}` pairs = `1,028` `F_p` words with `W_{43}^{k_43} * W_{257}^{k_257} * W_{2^31}^{k_r}`), fused running-scalar `G0_48` twist combine/uncombine (`_o2_combine_k43_fused` / `_o2_uncombine_k43_fused`, 3-mul `F_{p^2}`) is verified bit-exact at **`8,742 / 8,742 <= 9 * 1,028 = 9,252` ops (`8.5039 <= 9.0` ops/word)** in Check #4c, with exact ground-truth `W_{2^31}^{2^30} = -1` and multiplicative-order checks on `_sc48_nz`. Both the `W_{2^31}^{k_r}` half-table (`2^30 * 32 = 34,359,738,368` B) and the `33,153`-entry `(k_3, k_43, k_257)` `F_{p^2}` table (`3 * 43 * 257 * 64 = 2,121,792` B) are explicitly itemized in `SLAB_D` (`tables_b`).
5. **Levels `j = 49..59` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i, -i}`):**
   - Exact factorization: `n2 = 2^30 = 1,073,741,824` and `B = 2^(j - 32)` (`B = 2^17..2^27`, `M_59 = 144,115,188,075,855,872`).
   - Exact `F_p` divisibility: `4 * n2 = 2^32 | (p - 1)` gives `g_0 in {1, w_{4n}^2, w_{4n}, w_{4n}^3}` strictly inside `F_p` satisfying `g_0^{n2} = gamma in {1, -1, i, -i}`; `2 * B <= 2^28 | (p - 1)`. All four `gamma` values (incl. `-I4`) are verified bit-exact over real Pallas `F_p` in Appendix A Check #4d.
   - Forward: `B` twisted length-`n2` outer DFTs (`+M` twist for `gamma != 1`), then `n2` zero-padded length-`2B` cyclic FFTs (`zu = True`, streamed in `1024`-row `r`-tiles inside `SLAB_D`, `tile_2d = 70.369 TB`). Inverse: `n2` length-`2B` IFFTs + fold `c[t] + y_r * c[t + B]` (`+2 * M` `add+mul` billed inside `ii`, `3 * M` `ld+st` billed inside Check #4e net linear budgets), then `B` inverse twisted length-`n2` DFTs (`+M` untwist for `gamma != 1`).
   - **Top-level `j = 59` outer-DFT-domain retention (`DR_FULL = (59, 60)`, `DR_OUT = (60, 60)`):** Retains row 0 in outer-DFT domain (`4 * BM_59`), re-running only inner `2B` FFTs in `t2` (`4 * fi_c`), with explicit out-of-place `M1r0_exp1` / `M1r0_exp2` (`8 * BM_59` each) in `TwoEndedArena`.
   - **Honest `ok` flag:** `ok = False` identically for all `j = 49..59` (`B` doubles at every level).
   - **All 15 `_OpC`-metered linear budgets + `RO_FOLD4_COEF = 72` + `deg-1 divmod + Q*R1` (Appendix A Check #4e, `0` score hit):**
     - `Ro` 4-row fold (`4` entries of length `<= 2*M - 2`, real `_OpC` inside both 1D and `2D_fp` loops): `44.03 * M <= RO_FOLD4_COEF = 72 * M`.
     - `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q * R1` (incl. `381`-op `inv_mod`, ptr-swap row 0, `R1[0] - q * R1[1]` row 1): **`41.09 * M <= 64 * M`** at `M = 64` (and `39.53 * M <= 63.26 * M` at `M = 86` / `j = 48`).
     - 1D real (`j = 8..32`, smallest real level `M_8 = 64`, Moller `fold4to3` w/ `a[4M]` + 59-op 3-coeff CRT3 unwrap, incl. `il_r = 8*M`): **`t1_moller = 107.06 <= T1_LIN_R = 108`**, `t2 = 80.00 <= T2_LIN_R = 84`, `out3 = 110.03 <= OUT_LIN_R = 120`, `out4 = 144.06 <= OUT_LIN_4R_R = 152`, `2row_top = 76.00 <= OUT_LIN_2R_R = 80` (with `len = 4*M + 1` handled).
     - 1D Hermitian (`j = 33..48`, `M = 86`, Moller `fold4to3` w/ `a[4M]` + 59-op 3-coeff CRT3 unwrap, incl. `il_h = 8*M`, both 4-mul and 3-mul complex): `4m: (136.80, 120.01, 140.02, 184.03, 96.01)` and `3m: (148.80, 136.01, 152.02, 200.03, 104.01)` `<= (T1_LIN_H = 150, T2_LIN_H = 144, OUT_LIN_H = 162, OUT_LIN_4R_H = 212, OUT_LIN_2R_H = 106)`.
     - `2D_fp` (`j = 49..59`, `M = 32`, Moller `fold4to3` w/ `a[4M]` + 59-op 3-coeff CRT3 unwrap, net `y_r` `ld+st` excluding ONLY the `2*M` `add+mul` already billed inside `ii`): **`t1_moller_net = 160.13 <= T1_LIN_2D = 164`**, `t2_net = 144.00 <= T2_LIN_2D = 164` (`20*M` net slack covering `B-1` `q_hat` update `52*M + 3` inside `64*M + 20*M = 84*M`), `out3_net = 170.03 <= OUT_LIN_2D = 184`, `out4_net = 224.06 <= OUT_LIN_4R_2D = 232`, `2row_top_net = 116.00 <= OUT_LIN_2R_2D = 120`.
   - **4-row CRT outer-loop full 2D-NTT `M`-cache (`32 * BM_59` on `lo`, `out_M_coeff = 8 * BM_59` strictly on `hi`):** Transforms `M_59` once into `out_M_ntt` (`4 * 4 * 2 * BM_59 = 32 * BM_59`) on `lo` while staging `out_M_coeff = 8 * BM_59` strictly on **`hi`** (freed immediately after fwd NTT, peak `2*B_N1 + 40*BM_59 = 422,886,020,391,601,438,720` B = `88.6856%`), then allocates `out_in (4*BM_59) + out_acc (8*BM_59) + out_row (4*BM_59)` on `hi` for per-chunk accumulation: **`OUT_PK = 2*B_N1 + 48*BM_59 = 459,779,508,539,020,541,952` B (`96.4228%` of `POOL_CAP`, `+17,057,650,769,991,303,168` B = `3.5772%` headroom; `+35.08 PB` above `D_PEAK`)**. Pinning `out_M_coeff` on `lo` OOMs at `496,672,996,686,439,645,184` B (`104.1599%`, asserted in Appendix A).
   - **Why `cnt = 1` preserves `100%` of the `2D_fp` win:** At `j >= 49`, both `min(B, 1024) = 1024` and `min(n2, 1024) = 1024` are intrinsic batch dimensions independent of `cnt_base`.

6. **Verified Mixed-Radix Real-to-Hermitian Boundary, `Rader-257`, & `Rader-43` Kernels (`ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`, Appendix A Checks #4, #4b):**
   - For `odd in {(257,), (3, 257)}` (`j = 34..41`): real `2^a` (and `3`) axis first on `F_p`; `Rader-257` is the single real-to-Hermitian boundary (`7,414 / 7,418 <= 8,481 = 257 * 33.0` ops incl. `_meter_slice_loop(128) = 181`).
   - For `odd in {(43, 257), (3, 43, 257)}` (`j = 42..48`): `Rader-43` is the single real-to-Hermitian boundary (`1,077 / 1,104 <= 1,161 = 43 * 27.0` incl. `_meter_slice_loop(43) = 72`; `+22` extra negs `1,099 / 1,126 <= 1,161`); `Rader-257` then runs on `1` real DC fiber plus `21` full `F_{p^2}` fibers (`16,678 / 16,553 <= 16,962 = 514 * 33.0`, combined `357,652 / 355,031 <= 364,683 = 11,051 * 33.0`). Verified end-to-end against direct `F_{p^2}` DFT-11051 with Frobenius conjugacy and exact roundtrip.
   - `DFT_3`: `16` ops excl. 2 resident consts (`5.333 <= 5.70` ops/w, `18` ops non-resident).

7. **Stage D Outer Loop & `H-BATCH-2` / `M-1` Sensitivities:** Outer loop runs `86` windows (`86` `2row_top` calls + `165` 4-row chunks, `cap = 4*M`, min headroom `+5`, `RO_FOLD4_COEF = 72`, `OUT_LIN_4R = (152, 212, 232)`, `OUT_LIN_2R = (80, 106, 120)`) down to `rem_deg = 250 <= 256` plus `64 * m`, giving **`ROW_D = 353,692,250,093,468,386,177,104`** ops. Full `cnt = 1` fallbacks (`tw_disc = 0` when `cnt = 1`, exact margin `(Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw) = 0.0017125`):
   - **Case (i) (`cnt = 1, k <= 7`, resident 256-reg row in Section 3.1):** `ROW_D_CNT1_K7 = 360,640,822,302,748,469,206,384` (raw `118.82962`, margined **`118.83134`** -- **`-0.00292` bits strictly below live `#1` `15112f2a` `118.83426`**, `-0.05291` bits below rival `0f22605b` `118.88425`).
   - **Case (ii) (`cnt = 1, k <= 6`, `ob64` only):** `ROW_D_CNT1_K6 = 370,045,375,104,307,740,163,608` (raw `118.84544`, margined **`118.84715`** -- `+0.01289` bits vs live `#1` `15112f2a` `118.83426`, **`-0.03710` bits strictly below rival `0f22605b` `118.88425`**).
   - **Dropping `j = 0` trivial-twiddle credit completely (`M-1` stress):** Stage D only `118.82462` (`N_MAX = 849,268,368,146,710,538,900,603`, `-0.00964` b vs `15112f2a`); Stage C + Stage D `118.82470` (`N_MAX = 849,319,675,823,554,653,738,107`, `-0.00956` b vs `15112f2a`, `-0.05955` b vs `0f22605b`).

8. **Deterministic checked `ABORT` contract (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1` and `d0 - d1 <= 1` (at base-loop, base-exit, pre-CRT3 on `R1` and `R2`, post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, and post-midQ), every Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`; failure returns `ABORT` strictly within `N_MAX` and `FOOTPRINT` (Appendix A Checks #9 and #13).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (with Explicit Sizing Derivations)

- **Stage E (`ROW_E = 10^14` ops, derived bound `<< 10^14`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` Cantor-Zassenhaus trials; each trial computes `a^{(p-1)/2} mod G` via `<= 254` schoolbook poly-squarings (`<= 254 * 3 * 64^2 ~ 3.12e6` ops) plus `gcd` (`<= 2e4` ops), totaling `<= 1.61e9` ops (or `~1.03e11` ops with a generous `64`-way recursive factor allowance), leaving `~970x` headroom under `ROW_E = 10^14` (`scratch < 32,768 B << CODE_REGS`). Exact integer binomial tail verifies `eps_cz < 2^-242` and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (`ROW_F = 10^13` ops, derived bound `< 2.49e12`):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, scans `s_j = s_0 xi^j` over `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 1,156` ops/lift incl. `156` literal loads, `2^31 * 1,156 = 2,482,491,097,088` ops plus `< 10^4` lift/verification ops, leaving `4.03x` headroom under `ROW_F = 10^13`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 21)` checks (`2 * 657 = 1,314` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,588` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `27 x 27` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are materialized online inside `ROW_SETUP_ONLINE = 10^13` ops (derived bound `< 3.62e11`, `> 27x` headroom):
1. **Twiddle & Rader Tables (`< 1.5e11` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`< 6.5e9` ops) and `2D_fp` `g_0^s / w_{n2}^r` (`< 2^31` muls); `Rader-43` (`42` consts) and `Rader-257` (`256` consts, metered `6,022` ops) `< 10^5` ops.
2. **Exact `27`-Coset Decoupled `27 x 27` Vandermonde `D_br` Construction (`GT 69/96`):** Single matrix `V_{i,q} = w_96^{(69+i)(69+q)}`, inverted online once (`< 30,000` ops, `23,328` B inside `CODE_REGS = 2 MiB`). Solving all `unit_g + unit_x = 25,165,824` RHS vectors (`729 * (unit_g + unit_x) = 1.83e10` ops) plus two unpruned length-`Lx` FFTs (`2 * 60 * Lx_x = 1.93e11` ops) totals `~3.62e11 << 10^13` ops (`> 27x` headroom).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(21) = 657`) & Comparison vs Live `#1` `15112f2a` / `#2` `d9e5d2d3` / Rival `0f22605b`

| Stage | Description | Live `#2` `R8` (`d9e5d2d3`) | **This Package (`R13`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `27 x 27` Vandermonde `V^-1`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `389`-op + `156`-load `L(W)` on `O1'` (`1,156` ops/pt) + `EXT_GR` + `2 * n1` | `5,641,192,737,714,363,966,086` | **`5,633,657,266,922,260,829,014`** | `0.6657%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (`tw_disc=0` at `cnt=1`) + `163` `GT 69/96` sq + exit | `489,554,599,701,921,330,917,985` | **`486,959,955,718,559,081,775,249`** | `57.5408%` |
| **`ROW_D`** | Moller 3-row `jm=59` `DRf=(59,60) DRo=(60,60)` + **4-row CRT outer & `2row_top`** | `367,916,558,428,023,868,270,026` | **`353,692,250,093,468,386,177,104`** | `41.7935%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,588`) | `110,000,001,001,314` | **`110,000,001,003,588`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `863,112,350,987,659,564,155,411` | **`846,285,863,198,949,729,784,955`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 657)` (raw `70.1257417`, `+0.0008583` b margin) | `70.15499` | **`70.12660`** | `-0.02839` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `68.6920858`, `+0.0008542` b margin) | `68.69294` | **`68.69294`** | `0.00000` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `118.84793` | **`118.81954`** | **`-0.02839` b** |

(Head-to-head vs live `R11` `d7e73b42` `118.81954`: **`0.00000` bits**; vs `R6b` `15112f2a` `118.83426`: **`-0.01472` bits**; vs top external rival `0f22605b` `118.88425`: **`-0.06471` bits**.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in one LIFO two-ended pool (`low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 476,837,159,309,011,845,120` B (Step-1-first C2N peaks at `3 * B_N1 = 357,627,869,481,758,883,840` B `< POOL_CAP`).
- **Stage D strict buffer-accurate peak (`jm = 59`, `DR_FULL = (59, 60)`, `DR_OUT = (60, 60)`):** Every `j = 49..58` frame retains full 2D-NTT `M1r0 (8*BM)` and `M1r1 (8*BM)`; `j = 59` retains outer-DFT `M1r0 (4*BM)` and full 2D-NTT `M1r1 (8*BM)`, plus explicit out-of-place `M1r0_exp1 (8*BM)` in `t1` and `M1r0_exp2 (8*BM)` in `t2`. Every `j <= 48` frame explicitly pushes 1D `M1r2_t = 4*BM` on `hi` (`t1_live <= 30*BM` asserted, `m-1`). Every `1D ok` level (`j = 32, 33, 35..41, 43..48`) explicitly models its `(Mo_r0, Mo_r1 -> Mo_c)` transition buffer (`18 * BM_{j-1} = 9 * BM_j`). Recursive peak `D_PEAK = D_SB_PEAK = 459,744,427,010,997,354,496` B (`96.4154%` of `POOL_CAP`), exact DP equivalence (`diff = 0`, `D_EV = 5,301,338,110`, `+536,866,816` LIFO events vs `R12`).
- **4-row CRT outer loop + `2row_top` `32 * BM_59` 2D-NTT `M`-cache peak (`out_M_coeff = 8 * BM_59` strictly on `hi`):** `push_lo("out_M_ntt", 32 * BM_59)`, `push_hi("out_M_coeff", 8 * BM_59)` (`422,886,020,391,601,438,720` B = `88.6856%`), `pop_hi("out_M_coeff")`, `push_hi("out_in", 4 * BM_59)`, `push_hi("out_acc", 8 * BM_59)`, `push_hi("out_row", 4 * BM_59)` -> **`OUT_PK = 459,779,508,539,020,541,952` B (`96.4228%` of `POOL_CAP`, `+17,057,650,769,991,303,168` B = `3.5772%` headroom; `+35.08 PB` above `D_PEAK`)**. `2row_top` runs first, reusing `out_M_ntt` rows `0, 1`, stream-folding `(a[L_lo:], b[L_lo:])` directly into `out_in` (`4 * BM_59` = `(a_r0, a_r1, b_r0, b_r1)`), and writing the `4*M`-word result into `out_acc` (`8 * BM_59`) before top-down chunking (`ci = n_ch - 1 .. 0`, zero extra pool bytes). Counterfactual `lo`-pinned `out_M_coeff = 8 * BM_59` strictly OOMs at `496,672,996,686,439,645,184` B (`104.1599% > POOL_CAP`).
- **No-drop `j = 59` (`DR_FULL = (60, 60)`) OOM proof:** Exact DP yields `478,191,171,084,706,906,112` B (`100.2840%` of `POOL_CAP`, asserted `> POOL_CAP` in Appendix A).
- **Static slab & code/register allocation:**
  - `SLAB_D = 2^53 = 9,007,199,254,740,992` B strictly covers: (1) derived `j <= 31` recursion subtrees `sum_{j=8..31} SUB_COEF * 32 * M_j + 18 * 32 * M_31 + 2^31 = 1,342,177,218,560` B (`SUB_COEF = 30` live-measured from `sim()`, covering `t1_live = 25*BM` during 1D `M1r2_t`, plus `18 * 32 * M_31` `1D ok` base transition scratch), (2) `2D_fp` `1024`-row inner `r`-tile `70,368,744,177,664` B, (3) `x_conv` `VCNT = 12,288` working tile `1,365,593,441,697,792` B, and (4) `D_br` + tables + `W_{2^31}^{k_r}` half-table (`2^30 * 32 = 34,359,738,368` B) + `(k_3, k_43, k_257)` `F_{p^2}` table (`3 * 43 * 257 * 64 = 2,121,792` B) = `511,496,718,528` B. Total static usage: **`1,437,815,859,812,544` B (`15.96%` of `SLAB_D`)**.
  - `CODE_REGS = 2^21 = 2,097,152` B covers the `387`-word register file (`12,384` B), `27 x 27 V_inv` (`23,328` B), `156` `L(W)` literals (`4,992` B), `Rader-43` (`1,344` B), `Rader-257` (`8,192` B), straight-line unrolled kernels (`L(W)`, `r3-ob64`, `ob128`, `ob128m`, `o2_combine/uncombine`, `Rader-43`, `Rader-257` `dif128/dit128`, `_op_c2`, `_op_u2`), the **4 explicitly itemized `j = 0`/`zu` kernels** (`ob128_j0 = 1,473`, `ob128_zuj0 = 1,345`, `ob64_j0 = 641`, `ob64_zuj0 = 577` -> `4,036` words = `129,152` B, derived from Check `M-1`), straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B), plus `4,096` words control slack, total **`1,423,648` B** (`67.88%` of `CODE_REGS`; even `2x`-inlined `Rader-257` fits at `1,886,688` B `= 89.96% < 2 MiB`, asserted in Appendix A).
- **Total footprint:** `476,837,159,309,011,845,120 + 2^53 + 2^21 = 476,846,166,508,268,683,264` B (`log2 = 68.6920858 < 68.69294`, `+0.0008542` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p = 2.0590e-30 < 2^-98`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). By union bound (asserted in 80-digit `Decimal` in Appendix A):
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 21` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^27 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 21` polynomial of degree `5^27`. Extrapolates random-polynomial Poisson(1)/QR statistics alongside `experiment:r21-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its `64`-trial deg-16 calibration (`t_idx < 64`, `SE ~ 0.061`) is finite-width context (resolving the `q_root = 0.49594` sensitivity threshold vs `0.5` at 95% confidence requires `~57,000` trials), and the 8-bit symmetric-pair mask check is a parity smoke test only. After `delta_norm = 0.001`, if true mean QR-root rate fell below `0.49594` (a `0.81%` deficit below `0.5`), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^27`. Extrapolates the generic uniform-polynomial Euclid normality union bound (`<= m/p < 2^-192 << 0.001`) alongside `experiment:r21-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its `32`-trial deg-64 calibration (`t_idx < 32`) has `~0` expected abnormal steps under `m/p < 2^-192` and cannot discriminate rare abnormalities at `delta_norm = 0.001`. Additionally, `63 / 86` (`73.3%`) outer `2row_top` windows sit with `<= 1` coefficient of headroom (`0` aliasing; `Schlupfzahli` walk in Appendix A). If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`). All `j = 49..59` `2D_fp` levels use intrinsic `min(B, 1024) = min(n2, 1024) = 1024` regardless of `cnt`.
- **Limitations & sensitivity:** Toy-degree legacy `_hgcd3` checks (`deg = 60, 124`, `hgcd_min_bw = 2` on `t_idx == 0`; out-of-scope trials omit the key; probe does not call `_hgcd3_moller`, verified separately in Appendix A) verify dataflow simultaneity only; full-scale `j = 8..59` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`, zero `pow2_c` credit when `cnt = 1`, Moller 3-row + 4-row CRT outer loop + `2row_top`) yields: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 360,640,822,302,748,469,206,384` (raw `118.82962`, margined **`118.83134`**, **`-0.00292` b** strictly below live `#1` `15112f2a` `118.83426`, **`-0.05291` b** below rival `0f22605b` `118.88425`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 370,045,375,104,307,740,163,608` (raw `118.84544`, margined **`118.84715`**, `+0.01289` b vs live `#1` `15112f2a` `118.83426`, **`-0.03710` b** strictly below rival `0f22605b` `118.88425`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script (runtime deps: `verifier/` importable from CWD, plus `claim.json` in CWD, script dir, or `argv[1]`; `claim.json` sync assert is **unconditional**). Reproduces every integer in Section 8, all Pallas divisibility invariants, per-slice `_meter_slice_loop` derivation of `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4` (driving `Rader-257`/`_op_c2`/`_op_u2` at `181` and `Rader-43` at `72`), `_OpC`-metered `j = 0` trivial-twiddle (`ob64`/`ob128`, `k = 1..7`) and disjoint `zu` layer-0 checks + exhaustive DP-split audit (`kbot = max(_dp_splits)`, zero `cnt = 1` discount), Moller pure-matrix HGCD (`_hgcd3_moller` returning `(Rm, d0, d1)` / `("ABORT", -1, -1)` with `Mr = M_info[j]` passed directly and zero `bit_length()` doubling, live `d0 - d1 > 1` & `deg(q) > 1` `ABORT` guards incl. post-midQ early return and 4 direct unit tests, symbolic `max_nin_at[j] <= 2^j <= 4*M_j` induction, `len(a) = 4*M + 1` and `deg(R1q) = M` handling) + exact 59-op 3-coeff CRT3 unwrap (`r0: X^{3M}, X^{3M+1}; r1: X^{3M}`, bit-exact across `d = 0, 1, 2, 3` for `j = 8, 9, 10` and `n_in in (2*k, k, 2^j - 1, 2^j, 4*M_j)` hitting all 3 nonzero paths `c0_top0, c0_top1, c1_top0 > 0`) + `B-1` disjoint Branch A (`midQ_only + coeff Q*R1`) & Branch B (bit-exact unfused NTT-domain `q_hat` update across `1D Real`, `1D Herm 4m/3m` incl. `j = 48` `O_2`, and `2D_fp` contiguous `r`-outer verified for all `j = 8..59`) + `MAJOR-A` derived `nd[7] = 196,608` receipt (`_b7_wc = 98,208`, `_OpC`-metered Euclid sweep, 10-ops/coeff envelope `174,468`) + `2row_top` (`X^{2M} - 1`, `_fold4to2_lin` value-checked on `len = 4*M + 1`) + crossing-quotient `deg(q) = 2` tests (base and recursive) + `Schlupfzahli` `63/86` (`73.3%`, `0` aliasing) walk + single-buffer in-place top-down outer-loop overwrite simulation + 4-row CRT outer-loop aliasing guard `(k + ch_len - 1) <= 4*M` on every chunk of all 86 windows + `RO_FOLD4_COEF = 72`, `GT 69/96` end-to-end `V^H D V` Toeplitz with online `27 x 27` Vandermonde `V_inv` + metered sparse `r3`, `Rader-43` / `Rader-257` / `DFT_3` / `DFT-11051` / `W_{2^33}` (`j = 41, 48`, ground-truth `W_{2^31}` root, `33,153`-entry `F_{p^2}` table, `_sc48_nz` exact order, fused `G0_48` twist `8,742 <= 9,252`) / `2D_fp` `X^M - {1, -1, i, -i}` + Check #4e `_OpC` metering of ALL 15 linear budgets + `RO_FOLD4_COEF`, `_sim_k7_spill_regs()`, `TwoEndedArena` strict LIFO walks (incl. `1D M1r2_t = 4*BM` for `j <= 48` with `t1_live <= 30*BM`, `1D ok` `18*BM_{j-1}` transition, `out_M_ntt = 32*BM_59` on `lo`, `out_M_coeff = 8*BM_59` strictly on `hi`, `lo`-pin OOM, `j = 59` no-drop OOM, derived `SUB_COEF = 30`, `SLAB_D` incl. `W_{2^31}^{k_r}` + `33,153`-entry `F_{p^2}` table), itemized `CODE_REGS` byte-budget assert (incl. 4 `j = 0`/`zu` kernels + straight-line Fermat `P - 2` `330`w), `F-COST-LOADS(21) = 156` `200/200` parity vs `verifier/poseidon.py:digest(..., 21)` + `constants_sha256` assert + `B_PER_PT` wrapper `_OpC` check, deterministic `ABORT` guard, legacy `hgcd3` batch-width check, and unconditional 6-field `claim.json` sync.

```python
# Runtime deps: verifier/ importable from CWD, and claim.json in CWD, script dir, or argv[1].
import functools
import hashlib
import json
import math
import random as _rand_mod
import sys as _sys_mod
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 21
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 389, 156
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 59, 31
DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1 = 59, 60, 60, 60
SLAB_BITS, V_C2N, VCNT = 53, 59, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "70.12660", "68.69294", "118.81954"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 657 and D_DEG == 7450580596923828125 and M_DEG == 3725290298461914062
assert L_OPS == 389 and L_LOADS == 5 * R + 51 == 156 and B_PER_PT == 1156
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0]*b[0] + BETA*a[1]*b[1]) % P, (a[0]*b[1] + a[1]*b[0]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
def factor_distinct(n):
    facs, t, d = [], n, 2
    while d * d <= t:
        if t % d == 0:
            facs.append(d)
            while t % d == 0: t //= d
        d += 1
    if t > 1: facs.append(t)
    return facs
def prim_root_fp(n):
    assert (P - 1) % n == 0
    facs = factor_distinct(n)
    for base in range(2, 200):
        w = pow(base, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs): return w
    raise RuntimeError()
def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs): return c
    raise RuntimeError()
def sqrt_fp(a):
    q, s = P - 1, 0
    while q % 2 == 0: q //= 2; s += 1
    z = 2
    while pow(z, (P - 1) // 2, P) != P - 1: z += 1
    m, c, t, r = s, pow(z, q, P), pow(a, q, P), pow(a, (q + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1: tt = (tt * tt) % P; i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c, t, r = i, (b * b) % P, (t * b * b) % P, (r * b) % P
    return r
def _pow_ops(e): return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.consts = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def n(self, x): self.add += 1; return (-x) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt derivation + Zero-Truncation 4-row-outer Ledger
def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC()
    op.ctrl += 1
    for _ in range(cnt // 8):
        op.ctrl += 3
        op.ctrl += 8
        if is_k7:
            op.ctrl += 8 * 4
    op.ctrl += 2
    for _ in range(cnt % 8):
        op.ctrl += 3
        op.ctrl += 1
        if is_k7:
            op.ctrl += 4
    op.ctrl += 2
    return op.ctrl

K7_SLICE_EXTRA = 4
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 289120580 and N1 == 3725290307101655040
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

def _sim_k7_spill_regs():
    # k=7 occupies 128 data + 127 tw + 1 tmp = 256 field regs (0 spare regs):
    # each slice needs 2 ptr-step + 2 tw-bank/spill-select ops outside _meter_slice_loop base control.
    data_r, tw_r, tmp_r = 128, 127, 1
    spare = 256 - (data_r + tw_r + tmp_r)
    assert spare == 0
    return 2 + (2 if spare < 2 else 0)

_K7_REQ = _sim_k7_spill_regs()
assert K7_SLICE_EXTRA >= _K7_REQ and _meter_slice_loop(257, True) - _meter_slice_loop(257, False) >= _K7_REQ * 257
assert col_pass_ops(7, 1, 257) == (262 + 269 + 1600 * 257 + 361 + 3 + 4 * 257) + 2
assert col_pass_ops(7, 1, 257) - col_pass_ops(7, 1, 0) >= OB_PER_POS[7] * 257 + (loop_ctrl(257) - loop_ctrl(0)) + _K7_REQ * 257

def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_perword(a, cnt, kmax=7):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))
@functools.lru_cache(maxsize=None)
def top_opt(rem, a, cnt, kmax=7):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt, kmax) for k in range(1, min(kmax, rem) + 1))
@functools.lru_cache(maxsize=None)
def _dp_splits(a, cnt, kmax=7):
    if a == 0: return (Fraction(0), ())
    best = None
    for k in range(1, min(a, kmax) + 1):
        c, sp = _dp_splits(a - k, cnt, kmax)
        tot = pass_perword(k, a, cnt) + c
        if best is None or tot < best[0]: best = (tot, (k,) + sp)
    return best
def pow2_c(a, zu=False, cnt=2, kmax=7):
    if a == 0: return Fraction(0)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    fl = Fraction(22, 10) * ((a + 6) // 7)
    kbot = max(_dp_splits(a, cnt, kmax)[1])
    tw_disc = Fraction(0) if cnt == 1 else Fraction((1 << kbot) - 1, 1 << kbot)
    return Fraction(3 * a, 2) + max(fl, hp) - tw_disc - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2, kmax=7):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt, kmax)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt, kmax) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt, kmax) + Fraction(57, 10)
def inner_ntt_honest(lh, n_cos):
    assert (P - 1) % lh == 0 and lh % 3 == 0
    a = (lh // 3).bit_length() - 1
    r3_bot6 = n_cos * ((lh // 192) * 2467 + 32)
    splits = {32: (7, 7, 6, 6), 31: (7, 6, 6, 6)}[a]
    mid = 0
    for k in splits:
        n_blk = 3 * ((1 << a) >> k)
        q, rem = divmod(n_cos, 1024)
        mid += q * col_pass_ops(k, n_blk, 1024)
        if rem: mid += col_pass_ops(k, n_blk, rem)
    return r3_bot6 + mid

def _gt_sparsity_check(K_in, a2, k_io, sample_units=4096):
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io)
    assert n2_len < K_in < 2 * n2_len and n2_len % unit == 0
    n_two = K_in - n2_len; n_one = n2_len - n_two; max_u = (K_in + unit - 1) // unit
    q_k, r_k = divmod(K_in, unit)
    for lo in (0, K_in - 1):
        idxs = set(list(range(min(unit, 64))) + list(range(max(0, r_k - 32), min(unit, r_k + 32))) + list(range(max(0, unit - 64), unit)))
        _sr = _rand_mod.Random(6996 + a2 + lo)
        while len(idxs) < min(unit, sample_units):
            idxs.add(_sr.randrange(unit))
        for u in idxs:
            cnt_u = 0
            for n1_i in range(3):
                for q in range(1 << k_io):
                    if lo <= ((n1_i * n2_len + 3 * (u + unit * q)) % Lx) < lo + K_in:
                        cnt_u += 1
            t_res = (3 * u) % unit
            exp_u = q_k + (1 if ((t_res - lo) % unit) < r_k else 0)
            assert cnt_u == exp_u and cnt_u <= max_u
    return n_two, n_one, max_u, unit, Lx

def geo_ext_gt69_96(K_in, h_pos, is_gr=False):
    a2 = 29 if is_gr else 28
    k_io, Q_tot, m_num = 5, 96, 69
    splits = (5, 6, 6) if is_gr else (5, 5, 6)
    n_two, n_one, max_u, unit, Lx = _gt_sparsity_check(K_in, a2, k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a2 and h_pos % VCNT == 0
    assert max_u == 35 and 96 + 31 + 2 + 1 + 2 * max_u + 8 == 208 <= 256
    r3_f = 6 * n_two + 2 * n_one; r3_t = 6 * n_two + 4 * n_one
    n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4 + 4 * max_u) + 2
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    ctr = (M_act // 128) * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, Lx, unit

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_gt69_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_gt69_96(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(27, 1), 257: Fraction(33, 1)}
def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; eff_cnt = min(1024, cnt * pr_n3)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best
def best_2d_c2n(Nn):
    best = None
    for mo in (1, 3):
        for ao in range(18, 33):
            n2 = mo * (1 << ao)
            if (P - 1) % n2 != 0: continue
            Bn = (Nn + n2 - 1) // n2
            for mi in (1, 3):
                ai = ceil_log2_frac(Bn, mi); B = mi * (1 << ai)
                if 2 * B > 3 * (1 << 32) or (P - 1) % (2 * B) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024)))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024)))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024)) + 2))
                if best is None or (2 * o + fi + ii) < best[0]: best = (2 * o + fi + ii, o + fi, o + ii)
    return best[1:]

c_35 = best_1d_c2n(1 << 35, 1)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 118, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

T1_LIN_R, T1_LIN_H, T1_LIN_2D = 108, 150, 164
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 164
OUT_LIN_R, OUT_LIN_H, OUT_LIN_2D = 120, 162, 184
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D = 152, 212, 232
OUT_LIN_2R_R, OUT_LIN_2R_H, OUT_LIN_2R_2D = 80, 106, 120
RO_FOLD4_COEF = 72
NODE_OVH_COEF = 32

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_d_1d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax); c1 = c0 + M
    c2 = (2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M) if (hq and a == 31) else c1
    return c0, c1, c2

@functools.lru_cache(maxsize=None)
def best_2d_3row(need, cnt_base=2, force_kmax=None):
    km = force_kmax if force_kmax is not None else 7; best = None
    for mi in (1, 3):
        for ai in range(6, 32):
            B = mi * (1 << ai)
            if (P - 1) % (2 * B) != 0: continue
            n2_need = (need + B - 1) // B
            for mo in (1, 3):
                ao = ceil_log2_frac(n2_need, mo)
                if ao < 6 or ao > 30: continue
                n2 = mo * (1 << ao)
                if (P - 1) % (4 * n2) != 0: continue
                Np = n2 * B
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024), km))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024), km))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024), km) + 2))
                cf, ci = o + fi, o + ii; sc = (cf + ci) * 3 + 4 * Np
                if best is None or sc < best[0]: best = (sc, Np, (n2, B), o, cf, ci)
    return best

def _build_row_d(jmax=J_MAX, drf0=DR_FULL_0, drf1=DR_FULL_1, dro0=DR_OUT_0, dro1=DR_OUT_1, cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M_1d(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, c2 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
                if best is None or c0 + c1 + c2 < best[0]: best = (c0 + c1 + c2, M, odd)
        return best[1], best[2]
    mi = {7: (128, "1D", ())}; nd = {7: 196_608}; cc = {}
    for j in range(8, jmax + 1):
        if j <= 48:
            M, odd = pick_M_1d(j); c0, c1, c2 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
            assert (P * P - 1) % (4 * M) == 0
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c2, c0, c1, c2)
            Mp, pm, op = mi[j - 1]; ok = (j >= 9 and pm == "1D" and odd == op and M == 2 * Mp)
            m1_r1 = 4 * (c1 + c2) if ok else 4 * (c0 + c1 + c2)
            kr0, kr1 = (j < dro0), (j < dro1)
            m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
            m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
            t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if j <= 32 else T1_LIN_H) * M
            t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if j <= 32 else T2_LIN_H) * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + NODE_OVH_COEF * (1 << (j - 1))
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base, force_kmax)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0 and M == n2 * B
            fi_c = cf - o_c
            assert o_c + fi_c == cf
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok
            m1_r1 = 4 * (f0 + f1 + f2)
            m1_r2 = (0 if j < drf0 else (4 * fi_c if j < dro0 else 4 * f0)) + (0 if j < drf1 else (4 * fi_c if j < dro1 else 4 * f1))
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + m1_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + NODE_OVH_COEF * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2 = cc[j]
        f3, i3 = f2, i2
        lin_top = OUT_LIN_2R_2D if mode == "2D_fp" else (OUT_LIN_2R_R if j <= 32 else OUT_LIN_2R_H)
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + k - 1) // k
            for _ci in range(n_ch):
                ch_len = min(k, L_lo - _ci * k)
                assert (k + ch_len - 1) <= cap, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len - 1} > {cap}"
            lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            rd += RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3) + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + lin_o * M)
            # Moller 2row_top mod (X^{2M} - 1) reuses out_M_ntt rows 0, 1
            rd += 2 * (f0 + f1) + 2 * (i0 + i1) + lin_top * M
        else:
            rd += RO_FOLD4_COEF * M + 4 * (f0 + f1) + 2 * (f0 + f1) + 2 * (i0 + i1) + lin_top * M
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)
assert n_win == 86 and rem_deg == 250 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert M_info[49] == (140737488355328, "2D_fp", (1 << 30, 1 << 17)) and M_info[59] == (144115188075855872, "2D_fp", (1 << 30, 1 << 27))
_c33_0, _c33_1, _ = row_costs_d_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_d_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_d_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == 54721927192706 > _c41_1 and _c48_2 == 9385638052727232 > _c48_1

# Explicit sizing bounds for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G (F-COST-04)
INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
assert 2 * LX_X * 60 + 729 * (UNIT_G + UNIT_X) + 30000 + (15 * 10**10) < ROW_SETUP_ONLINE
ROW_E = 10**14
assert 512 * (254 * 3 * 64 * 64 + 20000) * 64 < ROW_E
ROW_F = 10**13
assert (1 << 31) * B_PER_PT == 2482491097088 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003588
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 223490493760975314888 and INNER_H_TOT == 217826928023531503496
assert GEO_EXT == 862064323658938911270 and X_CONV == 884117235251481285702
assert ROW_B == 5633657266922260829014 and ROW_C == 486959955718559081775249 and ROW_D == 353692250093468386177104
assert ROW_D_CNT1_K7 == 360640822302748469206384 and ROW_D_CNT1_K6 == 370045375104307740163608
assert N_MAX == 846285863198949729784955
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# MAJOR M-1 receipt: _OpC-metered j=0 trivial-twiddle specialization (k=1..7, incl. ob64 & ob128) + disjoint zu layer-0 + exhaustive DP audit
_tw_save = {}; _ozp_save = {}
for _kp in range(1, 8):
    _Np = 1 << _kp; _Bp = _Np >> 1; _wNp = prim_root_fp(_Np)
    _xp_full = [(137 * i + 5) % P for i in range(_Np)]
    _af, _as_ = list(_xp_full), list(_xp_full)
    _opf, _ops_ = _OpC(), _OpC()
    _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u, _v = _af[_i + _j], _af[_i + _j + _h]
                _af[_i + _j] = _opf.a(_u, _v); _af[_i + _j + _h] = _opf.m(_opf.s(_u, _v), _ww)
                _u2, _v2 = _as_[_i + _j], _as_[_i + _j + _h]
                _as_[_i + _j] = _ops_.a(_u2, _v2); _d2 = _ops_.s(_u2, _v2)
                _as_[_i + _j + _h] = _d2 if _j == 0 else _ops_.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    assert _af == _as_ and _opf.mul - _ops_.mul == _Np - 1 and _opf.tot() - _ops_.tot() == _Np - 1
    _tw_save[_kp] = (_opf.tot() + 2 * _Np, _ops_.tot() + 2 * _Np, _Np - 1)
    _xz = _xp_full[:_Bp] + [0] * _Bp
    _zf, _zp = list(_xz), list(_xz)
    _ozf, _ozp = _OpC(), _OpC()
    _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u, _v = _zf[_i + _j], _zf[_i + _j + _h]
                _zf[_i + _j] = _ozf.a(_u, _v); _zf[_i + _j + _h] = _ozf.m(_ozf.s(_u, _v), _ww)
                _u2, _v2 = _zp[_i + _j], _zp[_i + _j + _h]
                if _lg == _Np:
                    _zp[_i + _j] = _u2; _zp[_i + _j + _h] = _u2 if _j == 0 else _ozp.m(_u2, _ww)
                else:
                    _zp[_i + _j] = _ozp.a(_u2, _v2); _d2 = _ozp.s(_u2, _v2)
                    _zp[_i + _j + _h] = _d2 if _j == 0 else _ozp.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    assert _zf == _zp and _ozf.add - _ozp.add == _Np and _ozf.mul - _ozp.mul == _Np - 1
    assert _ozf.tot() - _ozp.tot() == 2 * _Np - 1
    _ozp_save[_kp] = _ozp.tot() + 2 * _Np
assert _tw_save[6] == (704, 641, 63) and _tw_save[7] == (1600, 1473, 127)
assert _ozp_save[6] == 577 and _ozp_save[7] == 1345
assert _dp_splits(30, 1024, 7)[1] == (6, 6, 6, 6, 6)
assert _dp_splits(32, 1024, 7)[1] == (6, 6, 6, 7, 7)
for _kmax in (6, 7):
    for _cnt in (1, 2, 128, 256, 257, 1024):
        for _a in range(1, 33):
            _, _sp = _dp_splits(_a, _cnt, _kmax)
            _actual_tw = sum(Fraction((1 << _kk) - 1, 1 << _kk) for _kk in _sp)
            _bot_tw = Fraction(0) if _cnt == 1 else Fraction((1 << max(_sp)) - 1, 1 << max(_sp))
            if _cnt == 1:
                assert pow2_c(_a, False, 1, _kmax) >= honest_perword(_a, 1, _kmax)
                assert pow2_c(_a, True, 1, _kmax) >= honest_perword(_a, 1, _kmax) - Fraction(1, 1)
            else:
                assert _actual_tw >= _bot_tw
                assert pow2_c(_a, False, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _bot_tw
                assert pow2_c(_a, False, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _actual_tw
                assert pow2_c(_a, True, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _bot_tw - Fraction(1, 1)

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and unconditional 6-field claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 476846166508268683264
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_exact_marg = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert _exact_marg > Decimal("0.0017")
assert (t_cnt1_k7 + m_raw - Decimal(20) + _exact_marg) < Decimal("118.83426")
assert (t_cnt1_k6 + m_raw - Decimal(20) + _exact_marg) < Decimal("118.88425")

_claim_arg = Path(_sys_mod.argv[1]) if len(_sys_mod.argv) > 1 else None
if _claim_arg is not None:
    assert _claim_arg.is_file(), f"passed claim.json path missing: {_claim_arg}"
    _claim_file = _claim_arg
elif (Path.cwd() / "claim.json").is_file():
    _claim_file = Path.cwd() / "claim.json"
elif "__file__" in globals() and (Path(__file__).resolve().parent / "claim.json").is_file():
    _claim_file = Path(__file__).resolve().parent / "claim.json"
else:
    raise AssertionError("claim.json not found in cwd, script dir, or argv[1]")
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_root["claim"]
assert _cl_root["rounds"] == R and _cl_root["target_profile"] == "poseidon-orchard-r21-prefix-v1"
assert _cl["time_unit"] == "target-compressions" and _cl["preprocessing_log2"] == 20 and _cl["nonuniform_advice_log2_bytes"] == 0
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-98) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n):
        k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena(POOL_CAP)
ac.push_lo("G_O1", B_N1); ac.push_hi("G_O2_gr", B_N1); ac.pop_hi("G_O2_gr")
ac.push_hi("c2n", 2 * B_N1); ac.pop_hi("c2n")
ac.push_lo("G_O2", B_N1); ac.push_hi("R_O1", B_N1); ac.push_hi("R_O2", B_N1)
for e, nm in (("hi", "R_O2"), ("hi", "R_O1"), ("lo", "G_O2"), ("lo", "G_O1")):
    (ac.pop_hi if e == "hi" else ac.pop_lo)(nm)
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == 4 * B_N1 == POOL_CAP

M_of = {j: M_info[j][0] for j in range(8, J_MAX + 1)}
def _rsz(j, drf, dro, BM):
    if j < drf: return 8 * BM if j >= 49 else 4 * BM
    if j < dro: return 4 * BM
    return 0
def _is_ok_1d(j):
    return (j >= 9 and j <= 48 and j in M_info and (j - 1) in M_info
            and M_info[j][1] == "1D" and M_info[j - 1][1] == "1D"
            and M_info[j][2] == M_info[j - 1][2] and M_of[j] == 2 * M_of[j - 1])

def run_live_arena(jmax, jbase, base_lo, drf0, drf1, dro0, dro1, sb_mode, do_outer=False, cap=POOL_CAP, pin_out_M_lo=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("BASE", base_lo)
    max_1d_frame = [0]
    def sim(j):
        if j <= jbase: return
        BM = 32 * M_of[j]
        s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
        odft0 = (j >= 49 and drf0 <= j < dro0)
        ok_1d = _is_ok_1d(j)
        sim(j - 1)
        frame_base = ar.lo_b + ar.hi_b
        if ok_1d:
            # Explicit 1D ok (Mo_r0, Mo_r1 -> Mo_c) transition: (4 + 4 + 8 + 2) * BM_{j-1} = 18 * BM_{j-1}
            ar.push_hi(f"j{j}_ok_trans", 18 * 32 * M_of[j - 1])
            ar.pop_hi(f"j{j}_ok_trans")
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        if s0: ar.push_hi(f"j{j}_M1r0", s0)
        if s1: ar.push_hi(f"j{j}_M1r1", s1)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        if odft0: ar.push_hi(f"j{j}_M1r0_exp1", 8 * BM)
        if j >= 49:
            ar.push_hi(f"j{j}_M1r2_t", 8 * BM); ar.push_hi(f"j{j}_row_ab", 4 * BM)
        else:
            ar.push_hi(f"j{j}_M1r2_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM)
        if j <= 48:
            t1_live = (ar.lo_b + ar.hi_b) - frame_base
            assert t1_live % BM == 0 and (t1_live // BM) <= 30
        ar.pop_hi(f"j{j}_s")
        if j >= 49:
            ar.pop_hi(f"j{j}_row_ab"); ar.pop_hi(f"j{j}_M1r2_t")
        else:
            ar.pop_hi(f"j{j}_M1r2_t")
        if odft0: ar.pop_hi(f"j{j}_M1r0_exp1")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1)
        ar.push_lo(f"j{j}_M2c", 4 * BM)
        m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
        if m2r: ar.push_lo(f"j{j}_M2r0", m2r)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if odft0: ar.push_hi(f"j{j}_M1r0_exp2", 8 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 8 * BM if j >= 49 else 4 * BM)
        if j <= 48:
            own_live = (ar.lo_b + ar.hi_b) - frame_base
            assert own_live % BM == 0
            max_1d_frame[0] = max(max_1d_frame[0], own_live // BM)
        if sb_mode and not kr0: ar.pop_hi(f"j{j}_M1_ret")
        if odft0: ar.pop_hi(f"j{j}_M1r0_exp2")
        ar.pop_hi(f"j{j}_Mo")
        if m2r: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if s1: ar.pop_hi(f"j{j}_M1r1")
        if s0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(jmax)
    out_pk = 0
    if do_outer:
        BM_T = 32 * M_of[jmax]
        if pin_out_M_lo:
            ar.push_lo("out_M_coeff", 8 * BM_T); ar.push_hi("out_M_ntt", 32 * BM_T)
            ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
            out_pk = ar.lo_b + ar.hi_b
            ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc"); ar.pop_hi("out_M_ntt"); ar.pop_lo("out_M_coeff")
        else:
            ar.push_lo("out_M_ntt", 32 * BM_T); ar.push_hi("out_M_coeff", 8 * BM_T)
            opk1 = ar.lo_b + ar.hi_b
            ar.pop_hi("out_M_coeff")
            ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_row", 4 * BM_T)
            opk2 = ar.lo_b + ar.hi_b
            ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_lo("out_M_ntt")
            out_pk = max(opk1, opk2)
    ar.pop_lo("BASE")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev - 2, out_pk, max_1d_frame[0]

@functools.lru_cache(maxsize=None)
def _arena_dp(j, jbase, drf0, drf1, dro0, dro1, sb_mode):
    if j <= jbase: return (0, 0)
    BM = 32 * M_of[j]
    s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
    odft0 = (j >= 49 and drf0 <= j < dro0)
    ok_1d = _is_ok_1d(j)
    pk_c, ev_c = _arena_dp(j - 1, jbase, drf0, drf1, dro0, dro1, sb_mode)
    hi1 = 4 * BM + s0 + s1 + 6 * BM
    t1_tmp = (4 * BM if not kr0 else 0) + (8 * BM if odft0 else 0) + ((8 * BM + 4 * BM) if j >= 49 else 4 * BM) + 3 * BM
    m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
    ok_pk = (18 * 32 * M_of[j - 1]) if ok_1d else 0
    pk = max(pk_c, ok_pk, hi1 + t1_tmp, hi1 + pk_c, 4 * BM + m2r + hi1 - 6 * BM + 10 * BM + (8 * BM if odft0 else 0) + ((8 * BM if j >= 49 else 4 * BM) if (sb_mode and not kr0) else 0))
    own_ev = 2 * (ok_1d + 1 + (s0 > 0) + (s1 > 0) + 1 + (not kr0) + odft0 + (2 if j >= 49 else 1) + 1 + 1 + (m2r > 0) + 1 + odft0 + (sb_mode and not kr0))
    return pk, 2 * ev_c + own_ev

_pk_hi_rec, _ev_hi_rec, _, _ = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, False, POOL_CAP, False)
_dp_hi = _arena_dp(J_MAX, 47, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
assert (_pk_hi_rec - 2 * B_N1, _ev_hi_rec) == _dp_hi
_pk_hi, _ev_hi, OUT_PK, _ = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, True, POOL_CAP, False)
assert (_pk_hi - 2 * B_N1, _ev_hi - 10) == (max(_dp_hi[0], OUT_PK - 2 * B_N1), _dp_hi[1])
_base_48 = 2 * B_N1 + sum((4 * 32 * M_of[j]) + _rsz(j, DR_FULL_0, DR_OUT_0, 32 * M_of[j]) + _rsz(j, DR_FULL_1, DR_OUT_1, 32 * M_of[j]) + 6 * 32 * M_of[j] for j in range(48, J_MAX + 1))
_pk_lo, _ev_lo, _, SUB_COEF = run_live_arena(47, J_BASE, _base_48, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, False, POOL_CAP, False)
assert (_pk_lo - _base_48, _ev_lo) == _arena_dp(47, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_std_rel, _dp_std_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_sb_rel, _dp_sb_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, True)
D_PEAK, D_EV = 2 * B_N1 + _dp_std_rel, _dp_std_ev + 14
D_SB_PEAK, D_SB_EV = 2 * B_N1 + _dp_sb_rel, _dp_sb_ev + 14
assert D_PEAK == _pk_lo == 459744427010997354496 and D_SB_PEAK == D_PEAK and D_SB_EV == D_EV and D_EV == 5301338110
assert OUT_PK == 2 * B_N1 + 48 * 32 * M_of[J_MAX] == 459779508539020541952 <= POOL_CAP
assert POOL_CAP - OUT_PK == 17057650769991303168 and SUB_COEF == 30
_, _, _out_oom_lo, _ = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, True, 1 << 72, True)
assert _out_oom_lo == 2 * B_N1 + 56 * 32 * M_of[J_MAX] == 496672996686439645184 > POOL_CAP
_nodrop_rel, _ = _arena_dp(J_MAX, J_BASE, 60, 60, 60, 60, False)
assert 2 * B_N1 + _nodrop_rel == 478191171084706906112 > POOL_CAP
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 18 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32  # W_{2^31}^{k_r} half-table (negated for k_r >= 2^30)
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..48 table)
tables_b = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tables_b
assert K3_43_257_WORDS * 32 == 2121792 and subtree_pk == 1342177218560 and tables_b == 511496718528 and slab_used == 1437815859812544 < SLAB_D

# 5. Kernel Check #1 & #1b: Fused r3-ob64 (2,467 ops) & DIF layer-0 pruned 64-pt (449 ops)
w192 = prim_root_fp(192); w3, w64 = pow(w192, 64, P), pow(w192, 3, P)
c3_re = ((w3 + pow(w3, 2, P)) * inv_mod(2)) % P
c3_im = ((w3 - pow(w3, 2, P)) * inv_mod(2)) % P
inv3_64 = pow(3, -1, 64)
def dft64_counted(vec):
    ops, a, j = 0, list(vec), 0
    for i in range(1, 64):
        bit = 32
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= 64:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u = a[i + k]
                if k == 0: v = a[i + k + h]; ops += 2
                else: v = (a[i + k + h] * w) % P; ops += 3
                a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P
                w = (w * wl) % P
        lg <<= 1
    return a, ops
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]
tbl = [[0] * 64 for _ in range(3)]; r3_ops = 0
for n2 in range(64):
    a0, a1, a2 = x192[3 * n2], x192[(64 + 3 * n2) % 192], x192[(128 + 3 * n2) % 192]
    s, d = (a1 + a2) % P, (a1 - a2) % P
    m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
    tbl[0][n2], tbl[1][n2], tbl[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    r3_ops += 8
dft_ops = 0
for k1 in range(3):
    tbl[k1], o = dft64_counted(tbl[k1]); assert o == 513; dft_ops += o
X_fast = [0] * 192
for k1 in range(3):
    for k2 in range(64): X_fast[(64 * k1 + 3 * ((k2 * inv3_64) % 64)) % 192] = tbl[k1][k2]
for k in range(192):
    wk = pow(w192, k, P)
    assert X_fast[k] == sum(x192[n] * pow(wk, n, P) for n in range(192)) % P
assert 192 + 192 + r3_ops + dft_ops + 32 == 2467

def dif64_pruned_l0(vec32):
    a = list(vec32) + [0] * 32; ops = 0; w = 1
    for k in range(32):
        u = a[k]
        if k == 0: a[k], a[k + 32] = u, u
        else: a[k], a[k + 32] = u, (u * w) % P; ops += 1
        w = (w * w64) % P
    lg = 32
    while lg >= 2:
        wl, h = pow(w64, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u, v = a[i + k], a[i + k + h]
                if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; ops += 2
                else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; ops += 3
                w = (w * wl) % P
        lg >>= 1
    out = [0] * 64
    for i in range(64): out[int(f"{i:06b}"[::-1], 2)] = a[i]
    return out, ops
got_p0, o_p0 = dif64_pruned_l0(x192[:32]); ref_p0, o_full = dft64_counted(x192[:32] + [0] * 32)
assert got_p0 == ref_p0 and o_full == 513 and o_p0 == 449 and o_full - o_p0 == 64

# 6. Kernel Check #2 & #2b: Fused ob128m (3,200 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
w128 = prim_root_fp(128)
x128 = [(313 * i * i + 17 * i + 5) % P for i in range(128)]
D128 = [(997 * i * i + 41 * i + 2) % P for i in range(128)]
br = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
a, op_f, lg = list(x128), 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u, v = a[i + k], a[i + k + h]
            a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P
            op_f += 3; w = (w * wl) % P
    lg >>= 1
a = [(a[i] * D128[br[i]]) % P for i in range(128)]
op_t, lg = 0, 2
while lg <= 128:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u, v = a[i + k], (a[i + k + h] * w) % P
            a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P
            op_t += 3; w = (w * wl) % P
    lg <<= 1
Vx = [sum(x128[i] * pow(w128, (k * i) % 128, P) for i in range(128)) % P for k in range(128)]
assert a == [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert (128 + 128 + 128 + op_f + 128 + op_t) == 3200

live_regs, peak_regs, _ob128_ops = {}, 0, 0
def _setr(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _setr(f"r{i}", x128[i]); _ob128_ops += 1
tw_i, lg = 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for j in range(h): _setr(f"tw{tw_i}", pow(wl, j, P)); tw_i += 1
    lg >>= 1
assert tw_i == 127 and len(live_regs) == 255
tw_o, lg = 0, 128
while lg >= 2:
    h = lg >> 1
    for i in range(0, 128, lg):
        for k in range(h):
            _setr("t0", (live_regs[f"r{i+k}"] - live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k}", (live_regs[f"r{i+k}"] + live_regs[f"r{i+k+h}"]) % P)
            _setr(f"r{i+k+h}", (live_regs["t0"] * live_regs[f"tw{tw_o+k}"]) % P)
            del live_regs["t0"]; _ob128_ops += 3
    tw_o += h; lg >>= 1
_ob128_ops += 128
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
assert _ob128_ops - 127 == 1473 and _ob128_ops - 127 - 128 == 1345
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256

# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage) + 258->516 reuse
N_c, N_p, N_r, N_h = 258, 516, 12, 43
w_r_p, w_h = prim_root_fp(N_r), prim_root_fp2(N_h)
assert fp2_pow(w_h, P) == fp2_conj(w_h)
zeta_p = fp2_mul((w_r_p, 0), w_h); zeta_c = fp2_mul(zeta_p, zeta_p)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
A_h = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
B_h = [(419 * i * i + 53 * i + 7) % P for i in range(N_c)]
spec_c, spec_p, spec_b = dft_1d_fp2(A_h, N_c, zeta_c), dft_1d_fp2(A_h, N_p, zeta_p), dft_1d_fp2(B_h, N_p, zeta_p)
A_pad = A_h + [0] * (N_p - N_c)
real_slices = [[sum(A_pad[(N_h * n_r + N_r * n_h) % N_p] * pow(w_r_p, (N_h * k_r * n_r) % N_r, P) for n_r in range(N_r)) % P for k_r in range(N_r)] for n_h in range(N_h)]
for k in range(N_p):
    k_r, k_h = k % N_r, k % N_h; acc = (0, 0)
    for n_h in range(N_h):
        wh_e = fp2_pow(w_h, (N_r * k_h * n_h) % N_h)
        acc = fp2_add(acc, ((real_slices[n_h][k_r] * wh_e[0]) % P, (real_slices[n_h][k_r] * wh_e[1]) % P))
    assert acc == spec_p[k]
for k in range(N_c): assert spec_p[2 * k] == spec_c[k]
spec_C = [fp2_mul(spec_p[k], spec_b[k]) for k in range(N_p)]
zp_inv, inv_Np = fp2_pow(zeta_p, N_p - 1), inv_mod(N_p)
C_got = []
for n in range(N_p):
    zn, acc, zp = fp2_pow(zp_inv, n), (0, 0), (1, 0)
    for k in range(N_p): acc = fp2_add(acc, fp2_mul(spec_C[k], zp)); zp = fp2_mul(zp, zn)
    assert acc[1] == 0; C_got.append((acc[0] * inv_Np) % P)
C_ref = [0] * N_p
for i in range(N_c):
    for j in range(N_c): C_ref[i + j] = (C_ref[i + j] + A_h[i] * B_h[j]) % P
assert C_got == C_ref

# 8. Kernel Check #4: Metered DFT_3, Rader-257 (_meter_slice_loop(128)=181; 7,414/7,418 real, 16,678/16,553 F_{p^2} <= 514*33)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = _rand_mod.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3; _d3op.lc("1/2"); _d3op.lc("S3")
    t1 = _d3op.a(tv[1], tv[2]); t2 = _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3)); _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.add == 6 and _d3op.mul == 2 and _d3op.tot() == 18
assert Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)

W256 = prim_root_fp(256); W128_R = (W256 * W256) % P; INV128 = inv_mod(128)
W128_P = [pow(W128_R, j, P) for j in range(64)]
W256_P = [pow(W256, j, P) for j in range(128)]; W256I_P = [pow(inv_mod(W256), j, P) for j in range(128)]
Z257 = prim_root_fp2(257); assert fp2_pow(Z257, P) == fp2_conj(Z257)
g257 = 3; gpows = [pow(g257, j, 257) for j in range(256)]; ginv = [pow(g257, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]; sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
def _dif128(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, W128_P[j * step])
        size = half; step <<= 1
    return x
def _dit128(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0: x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else: t = op.m(v, W128_P[64 - j * step]); x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x
_dm257 = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm257)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
inv257 = inv_mod(257); two_i257 = (2 * inv257) % P; two_b_i257 = (2 * BETA * inv257) % P
cos_inv_t = [(cos_t[(-r) % 128] * two_i257) % P for r in range(128)]
sin_inv_t = [(sin_t[0] * two_b_i257) % P] + [((-sin_t[128 - r]) * two_b_i257) % P for r in range(1, 128)]
cos_inv_hat = [(v * INV128) % P for v in _dif128(cos_inv_t, _dm257)]
sin_inv_hat = [(v * INV128) % P for v in _dif128([(sin_inv_t[j] * W256_P[j]) % P for j in range(128)], _dm257)]
assert _dm257.tot() == 4868 < ROW_SETUP_ONLINE
def _rader257_fwd_m(vec, charge_2pass=False, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257
    u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if charge_2pass: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su)
    fu = _dif128(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], sin_hat[j]))
    iv = _dit128(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return A0, Re, Im, op
def _rader257_inv_m(A0, Re, Im, c_hat_in, s_hat_in, charge_2pass=False, charge_w128=False, pre_doubled=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0, sr_sum if pre_doubled else op.a(sr_sum, sr_sum)), inv257)
    A0i = op.m(A0, inv257)
    fr = _dif128(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], c_hat_in[j]))
    sr = _dit128(pr, op)
    if charge_2pass: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], s_hat_in[j]))
    ii = _dit128(pi, op)
    sb = [ii[0]] + [op.m(ii[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if charge_2pass: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j])
        out[ginv[j]] = op.s(ts, sb[j])
        out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return out, op
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
A0_257, _re_257, _im_257, _r257_f1 = _rader257_fwd_m(vec257)
_rec_257, _r257_i1 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat)
_, _, _, _r257_f2 = _rader257_fwd_m(vec257, True, True)
_, _r257_i2 = _rader257_inv_m(A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat, True, True)
assert A0_257 == sum(vec257) % P and _rec_257 == vec257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc
assert _r257_f1.tot() == 7095 and _r257_i1.tot() == 7099
assert _r257_f2.tot() == 7414 <= 257 * ODD_C[257] and _r257_i2.tot() == 7418 <= 257 * ODD_C[257]
_i2_257, _i2b_257 = inv_mod(2), inv_mod(2 * BETA)
_vp2_257 = [(_rand_mod.Random(257257 + i).randrange(P), _rand_mod.Random(514514 + i).randrange(P)) for i in range(257)]
_a0r, _rer, _imr, _fp2_f1 = _rader257_fwd_m([z[0] for z in _vp2_257], True, True)
_a0i, _rei, _imi, _fp2_f2 = _rader257_fwd_m([z[1] for z in _vp2_257], True, True)
_spec257 = [(_a0r, _a0i)] + [None] * 256; _op_c2 = _OpC(); _op_c2.lc("BETA"); _op_c2.ld += 514; _op_c2.st += 514; _op_c2.ctrl += _meter_slice_loop(128)
for k in range(128):
    _bbi = _op_c2.m(BETA, _imi[k]); _kp = gpows[k]; _km = (257 - _kp) % 257
    _spec257[_kp] = (_op_c2.a(_rer[k], _bbi), _op_c2.a(_imr[k], _rei[k]))
    _spec257[_km] = (_op_c2.s(_rer[k], _bbi), _op_c2.s(_rei[k], _imr[k]))
for k in range(257):
    _zk = fp2_pow(Z257, k); _acc = (0, 0); _zp = (1, 0)
    for _c in _vp2_257: _acc = fp2_add(_acc, fp2_mul(_c, _zp)); _zp = fp2_mul(_zp, _zk)
    assert _spec257[k] == _acc
_op_u2 = _OpC(); _op_u2.ld += 514; _op_u2.st += 512; _op_u2.ctrl += _meter_slice_loop(128)
_ur, _ui, _vr, _vi = [0] * 128, [0] * 128, [0] * 128, [0] * 128
for k in range(128):
    _kp = gpows[k]; _km = (257 - _kp) % 257
    _pr, _pi = _spec257[_kp]; _mr, _mi = _spec257[_km]
    _ur[k], _ui[k] = _op_u2.a(_pr, _mr), _op_u2.a(_pi, _mi)
    _vr[k], _vi[k] = _op_u2.s(_pi, _mi), _op_u2.s(_pr, _mr)
_op_h2 = _OpC(); _op_h2.lc("1/2"); _op_h2.lc("1/(2*BETA)"); _op_h2.ld += 384; _op_h2.st += 384
_ci_h = [_op_h2.m(v, _i2_257) for v in cos_inv_hat]
_si_h = [_op_h2.m(v, _i2_257) for v in sin_inv_hat]
_si_hb = [_op_h2.m(v, _i2b_257) for v in sin_inv_hat]
assert _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16678 <= 514 * ODD_C[257]
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16553 <= 514 * ODD_C[257]

# 9. Kernel Check #4b: Metered Real-to-Hermitian Rader-43 (_meter_slice_loop(43)=72, fwd 1,077 / inv 1,104 <= 27 * 43 = 1,161)
q43, M43 = 43, 21
w3_fp = _W3; w3_inv = inv_mod(w3_fp); inv3_fp = inv_mod(3)
c3_r43 = ((w3_fp + w3_fp * w3_fp) * _INV2) % P
c3_i43 = ((w3_fp - w3_fp * w3_fp) * _INV2) % P
c3i_i43 = ((w3_inv - w3_inv * w3_inv) * _INV2) % P
w43 = prim_root_fp2(q43); assert fp2_pow(w43, P) == fp2_conj(w43)
g43 = next(g for g in range(2, q43) if all(pow(g, (q43 - 1) // f, q43) != 1 for f in factor_distinct(q43 - 1)))
g43_inv = pow(g43, q43 - 2, q43)
wp43 = [fp2_pow(w43, pow(g43, r, q43)) for r in range(M43)]
ck43, sk43 = [z[0] for z in wp43], [z[1] for z in wp43]
sk43_neg = [(z if r % 2 == 0 else (-z) % P) for r, z in enumerate(sk43)]
def _dft3_43(a0, a1, a2, cim, op):
    s = op.a(a1, a2); d = op.s(a1, a2); m1 = op.a(a0, op.m(c3_r43, s)); m2 = op.m(cim, d)
    return op.a(a0, s), op.a(m1, m2), op.s(m1, m2)
def _gt21_pre(k21):
    tb = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % P; d = (h1 - h2) % P; m1 = (h0 + c3_r43 * s) % P; m2 = (c3_i43 * d) % P
        tb[0][n2] = ((h0 + s) * inv3_fp) % P; tb[1][n2] = ((m1 + m2) * inv3_fp) % P; tb[2][n2] = ((m1 - m2) * inv3_fp) % P
    return tb
def _gt21_conv(x21, h_hat, op):
    xt = [[0] * 7 for _ in range(3)]
    for n2 in range(7): xt[0][n2], xt[1][n2], xt[2][n2] = _dft3_43(x21[(3 * n2) % 21], x21[(7 + 3 * n2) % 21], x21[(14 + 3 * n2) % 21], c3_i43, op)
    yt = [[0] * 7 for _ in range(3)]
    for k1 in range(3):
        xv, hv = xt[k1], h_hat[k1]
        for i in range(7):
            acc = op.m(xv[0], hv[i])
            for j in range(1, 7): acc = op.a(acc, op.m(xv[j], hv[(i - j) % 7]))
            yt[k1][i] = acc
    out = [0] * 21
    for n2 in range(7): out[(3 * n2) % 21], out[(7 + 3 * n2) % 21], out[(14 + 3 * n2) % 21] = _dft3_43(yt[0][n2], yt[1][n2], yt[2][n2], c3i_i43, op)
    return out
_rng43 = _rand_mod.Random(4343); vec43 = [_rng43.randrange(P) for _ in range(43)]
_op43f = _OpC(); _op43f.ld += 43
_op43f.lc("c3_r43"); _op43f.lc("c3_i43"); _op43f.lc("c3i_i43")
u43 = [_op43f.a(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
v43 = [_op43f.s(vec43[pow(g43_inv, j, q43)], vec43[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
cv43 = _gt21_conv(u43, _gt21_pre(ck43), _op43f); _op43f.ld += 21
_v43s = [v43[j] if j % 2 == 0 else _op43f.s(0, v43[j]) for j in range(M43)]
sv43 = _gt21_conv(_v43s, _gt21_pre(sk43_neg), _op43f); _op43f.ld += 21
_su43 = u43[0]
for j in range(1, M43): _su43 = _op43f.a(_su43, u43[j])
A0_43 = _op43f.a(vec43[0], _su43)
Re43 = [_op43f.a(vec43[0], cv43[i]) for i in range(M43)]
Im43 = [(sv43[i] if i % 2 == 0 else _op43f.s(0, sv43[i])) for i in range(M43)]
_op43f.st += 43; _op43f.ctrl += _meter_slice_loop(43)
for k in range(43):
    acc = (0, 0)
    for n in range(43):
        zn = fp2_pow(w43, (k * n) % 43); acc = fp2_add(acc, ((vec43[n] * zn[0]) % P, (vec43[n] * zn[1]) % P))
    if k == 0: assert acc == (A0_43, 0)
    else:
        idx = next((i for i in range(M43) if pow(g43, i, q43) == k), None)
        if idx is not None: assert acc == (Re43[idx], Im43[idx])
        else:
            idx2 = next(i for i in range(M43) if (43 - pow(g43, i, q43)) % 43 == k)
            assert acc == fp2_conj((Re43[idx2], Im43[idx2]))
inv43 = inv_mod(43); two_i43 = (2 * inv43) % P
_op43i = _OpC(); _op43i.ld += 43
_op43i.lc("c3_r43"); _op43i.lc("c3_i43"); _op43i.lc("c3i_i43"); _op43i.lc("1/43"); _op43i.lc("2/43"); _op43i.lc("BETA")
sr43 = _gt21_conv(Re43, _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)]), _op43i); _op43i.ld += 21
_im43n = [(Im43[i] if i % 2 == 0 else _op43i.s(0, Im43[i])) for i in range(M43)]
sk_inv_ker = [(sk43[0] * two_i43) % P] + [(((sk43[M43 - r] if r % 2 == 1 else (-sk43[M43 - r]) % P) * two_i43) % P) for r in range(1, M43)]
si43 = _gt21_conv(_im43n, _gt21_pre(sk_inv_ker), _op43i); _op43i.ld += 21
_sr_sum = Re43[0]
for i in range(1, M43): _sr_sum = _op43i.a(_sr_sum, Re43[i])
out43 = [0] * 43; out43[0] = _op43i.m(_op43i.a(A0_43, _op43i.a(_sr_sum, _sr_sum)), inv43)
A0_43i = _op43i.m(A0_43, inv43)
for j in range(M43):
    sv_j = si43[j] if j % 2 == 0 else _op43i.s(0, si43[j])
    sb = _op43i.m(BETA, sv_j); t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb); out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43; _op43i.ctrl += _meter_slice_loop(43)
assert out43 == vec43 and _op43f.tot() == 1077 <= 43 * ODD_C[43] and _op43i.tot() == 1104 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1099 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1126 <= 43 * ODD_C[43]
assert 257 * _op43f.tot() == 276789 <= 11051 * ODD_C[43] and 257 * _op43i.tot() == 283728 <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
assert fp2_pow((_W3, 0), P) == (_W3, 0)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_dmy = _OpC()
_v11k = [_rng43.randrange(P) for _ in range(43 * 257)]
_h43_dc = [0] * 257; _h43_c = [[(0, 0)] * 257 for _ in range(M43)]
for _n2 in range(257):
    _fib = [_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(g43_inv, j, q43)] + _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _v = [(_fib[pow(g43_inv, j, q43)] - _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _cv = _gt21_conv(_u, _ck43p, _op_dmy)
    _sv = _gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % P for j in range(M43)], _sk43np, _op_dmy)
    _h43_dc[_n2] = (_fib[0] + sum(_u)) % P
    for j in range(M43):
        _im = _sv[j] if j % 2 == 0 else (-_sv[j]) % P
        _h43_c[j][_n2] = ((_fib[0] + _cv[j]) % P, _im)
_d0, _dre, _dim, _ = _rader257_fwd_m(_h43_dc, False, False)
_f_dc = [(_d0, 0)] + [None] * 256
for _k in range(128):
    _kp = gpows[_k]; _f_dc[_kp] = (_dre[_k], _dim[_k]); _f_dc[(257 - _kp) % 257] = fp2_conj((_dre[_k], _dim[_k]))
_f_c = []
for _j in range(M43):
    _a0r, _rer, _imr, _ = _rader257_fwd_m([z[0] for z in _h43_c[_j]], False, False)
    _a0i, _rei, _imi, _ = _rader257_fwd_m([z[1] for z in _h43_c[_j]], False, False)
    _sp = [(_a0r, _a0i)] + [None] * 256
    for _k in range(128):
        _bb = (BETA * _imi[_k]) % P; _kp = gpows[_k]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rer[_k] + _bb) % P, (_imr[_k] + _rei[_k]) % P)
        _sp[_km] = ((_rer[_k] - _bb) % P, (_rei[_k] - _imr[_k]) % P)
    _f_c.append(_sp)
for _k43, _k257 in ((0, 0), (0, 5), (1, 0), (pow(g43, 3, 43), 7), (pow(g43, 19, 43), 251)):
    _k_crt = (257 * ((_k43 * _i257_43) % 43) + 43 * ((_k257 * _i43_257) % 257)) % 11051
    _w_k = fp2_pow(_z43_257, _k_crt); _acc = (0, 0); _wp = (1, 0)
    for _c in _v11k: _acc = fp2_add(_acc, ((_c * _wp[0]) % P, (_c * _wp[1]) % P)); _wp = fp2_mul(_wp, _w_k)
    if _k43 == 0: assert _f_dc[_k257] == _acc
    else:
        _j43 = next(i for i in range(M43) if pow(g43, i, q43) == _k43)
        assert _f_c[_j43][_k257] == _acc
        _mc = (257 * (((43 - _k43) * _i257_43) % 43) + 43 * (((257 - _k257) * _i43_257) % 257)) % 11051
        _w_m = fp2_pow(_z43_257, _mc); _acm = (0, 0); _wpm = (1, 0)
        for _c in _v11k: _acm = fp2_add(_acm, ((_c * _wpm[0]) % P, (_c * _wpm[1]) % P)); _wpm = fp2_mul(_wpm, _w_m)
        assert _acm == fp2_conj(_acc)
_dc_rec, _ = _rader257_inv_m(_f_dc[0][0], [_f_dc[gpows[k]][0] for k in range(128)], [_f_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _f_c[_j]
    _ur = [(_sp[gpows[k]][0] + _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _ui = [(_sp[gpows[k]][1] + _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vr = [(_sp[gpows[k]][1] - _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)]
    _vi = [(_sp[gpows[k]][0] - _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)]
    _or, _ = _rader257_inv_m(_sp[0][0], _ur, _vr, _ci_h, _si_h, False, False, True)
    _oi, _ = _rader257_inv_m(_sp[0][1], _ui, _vi, _ci_h, _si_hb, False, False, True)
    _c_rec.append((_or, _oi))
_v11k_rec = [0] * 11051
for _n2 in range(257):
    _a0 = _dc_rec[_n2]; _rr = [_c_rec[j][0][_n2] for j in range(M43)]; _ii = [_c_rec[j][1][_n2] for j in range(M43)]
    _sr = _gt21_conv(_rr, _ck43ip, _op_dmy)
    _si = _gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % P for i in range(M43)], _sk43ip, _op_dmy)
    _a0i = (_a0 * inv43) % P
    _v11k_rec[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * inv43) % P
    for j in range(M43):
        _sb = (BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % P)) % P; _ts = (_a0i + _sr[j]) % P
        _v11k_rec[(257 * pow(g43_inv, j, q43) + 43 * _n2) % 11051] = (_ts - _sb) % P
        _v11k_rec[(257 * pow(g43_inv, j + M43, q43) + 43 * _n2) % 11051] = (_ts + _sb) % P
assert _v11k_rec == _v11k

# 10. Kernel Check #4c: W_{2^33} C41 (j=41) & C48 (j=48), alpha_3=(0,C41/C48)^3 (c3==c2), O_2 combine/uncombine (incl. j=48 full_z=True +258 ops)
I4 = prim_root_fp(4); _NEG_I4 = (-I4) % P; _INV4 = inv_mod(4); assert (I4 * I4) % P == P - 1
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P); assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)
_A3_41 = fp2_pow((0, C41), 3); _A3_48 = fp2_pow((0, C48), 3)
assert fp2_pow(_A3_41, 257 * (1 << 31)) == ((-I4_32) % P, 0) and fp2_pow(_A3_41, P) == (0, (-_A3_41[1]) % P)
assert fp2_pow(_A3_48, 3 * 43 * 257 * (1 << 31)) == ((-I4_32) % P, 0) and fp2_pow(_A3_48, P) == (0, (-_A3_48[1]) % P)
def o2_combine_slice(fe_h, fo_h, sc, z_pows, full_z=False, tw48_mul=False):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + (514 if full_z else 256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    if tw48_mul:
        for _k in range(514): out[_k] = op.m(out[_k], 1)
    op.st += 514; op.ctrl += 129
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows, full_z=False, tw48_mul=False):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + (514 if full_z else 256)
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    if tw48_mul:
        for _k in range(257): fe_h[_k] = op.m(fe_h[_k], 1); fo_h[_k] = op.m(fo_h[_k], 1)
    op.st += 514; op.ctrl += 129
    return fe_h, fo_h, op
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly): p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_zp = [fp2_pow(Z257, k) for k in range(129)]; _zip = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
_zsq = fp2_mul(Z257, Z257); _asq = (BETA * C41 * C41) % P
def _herm_sq(poly):
    out = [0] * 257
    for k in range(129):
        v = _peval_fp2(poly, fp2_mul((_asq, 0), fp2_pow(_zsq, k)))
        if k == 0: assert v[1] == 0; out[0] = v[0]
        else: out[2 * k - 1], out[2 * k] = v[0], v[1]
    return out
_r41 = _rand_mod.Random(1441)
_fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
_ca, _opc = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C41, _zp)
_cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), C41, _zp)
_cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
for k in range(1, 129):
    pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
    pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
    _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
_fer, _for, _opu = o2_uncombine_slice(_cc, inv_mod(C41), _zip)
_fcw = [0] * 514
for i in range(514):
    for j in range(514):
        k = i + j
        if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * W32) % P
        else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
_, _opc_fz = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C48, _zp, True)
_, _, _opu_fz = o2_uncombine_slice(_cc, inv_mod(C48), _zip, True)
_, _opc_tw = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C48, _zp, True, True)
_, _, _opu_tw = o2_uncombine_slice(_cc, inv_mod(C48), _zip, True, True)
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
assert _opc_fz.tot() == 3722 == _opc.tot() + 258 <= 8 * 514
assert _opu_fz.tot() == 3725 == _opu.tot() + 258 <= 8 * 514
assert _opc_tw.tot() == 4236 == _opc_fz.tot() + 514 <= 9 * 514
assert _opu_tw.tot() == 4239 == _opu_fz.tot() + 514 <= 9 * 514
# Actual j=48 k_43 != 0 F_{p^2} slice (1,028 F_p words) w/ W_43^{k_43}*W_257^{k_257}*W_{2^31}^{k_r} + fused running-scalar G0_48 twist
def _fp2_add_op_c(a, b, op): return (op.a(a[0], b[0]), op.a(a[1], b[1]))
def _fp2_sub_op_c(a, b, op): return (op.s(a[0], b[0]), op.s(a[1], b[1]))
def _fp2_m3_op_c(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
def _o2_combine_k43_fused(fe, fo, sc, z_step_base, tw_start, tw_step):
    op = _OpC(); op.lc("BETA"); op.lc("tw_step"); op.lc("z_step_r"); op.lc("z_step_i")
    out_p, out_m = [None] * 257, [None] * 257
    z_step = fp2_mul(z_step_base, (tw_step, 0)); tw = tw_start; w = fp2_mul(sc, (tw_start, 0))
    for k in range(257):
        op.ld += 4
        t = _fp2_m3_op_c(fo[k], w, op)
        ft = (op.m(fe[k][0], tw), op.m(fe[k][1], tw))
        out_p[k] = _fp2_add_op_c(ft, t, op); out_m[k] = _fp2_sub_op_c(ft, t, op)
        op.st += 4; tw = op.m(tw, tw_step); w = _fp2_m3_op_c(w, z_step, op); op.ctrl += 1
    return out_p, out_m, op
def _o2_uncombine_k43_fused(ep, em, sc_inv, zi_step_base, twi_start, twi_step):
    op = _OpC(); op.lc("BETA"); op.lc("twi_step"); op.lc("zi_step_r"); op.lc("zi_step_i")
    fe_o, fo_o = [None] * 257, [None] * 257
    z_step = fp2_mul(zi_step_base, (twi_step, 0)); tw = twi_start; w = fp2_mul(sc_inv, (twi_start, 0))
    for k in range(257):
        op.ld += 4
        s = _fp2_add_op_c(ep[k], em[k], op); d = _fp2_sub_op_c(ep[k], em[k], op)
        fe_o[k] = (op.m(s[0], tw), op.m(s[1], tw)); fo_o[k] = _fp2_m3_op_c(d, w, op)
        op.st += 4; tw = op.m(tw, twi_step); w = _fp2_m3_op_c(w, z_step, op); op.ctrl += 1
    return fe_o, fo_o, op
_W2_31_48 = prim_root_fp(1 << 31)
assert pow(_W2_31_48, 1 << 30, P) == P - 1 and pow(_W2_31_48, 1 << 31, P) == 1
assert 3 * 43 * 257 == 33153 and 33153 * 64 == K3_43_257_WORDS * 32 == 2121792
_zp_full48 = [fp2_pow(Z257, k) for k in range(257)]
_sc48_nz = fp2_mul((0, C48), fp2_mul(fp2_pow(w43, 7), (pow(_W2_31_48, 13, P), 0)))
_rel48_nz = fp2_mul(_sc48_nz, fp2_pow((0, C48), P * P - 2))
assert fp2_pow(_rel48_nz, 43) != (1, 0) and fp2_pow(_rel48_nz, 1 << 31) != (1, 0)
assert fp2_pow(_rel48_nz, 43 * (1 << 30)) != (1, 0) and fp2_pow(_rel48_nz, 43 * (1 << 31)) == (1, 0)
_sc48_nzi = fp2_pow(_sc48_nz, P * P - 2)
_fe48_nz = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fo48_nz = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_tw0_48 = pow(G0_48, 12345, P); _tw0_48i = inv_mod(_tw0_48); _G0_48i = inv_mod(G0_48)
_ep48, _em48, _op_k43_c = _o2_combine_k43_fused(_fe48_nz, _fo48_nz, _sc48_nz, Z257, _tw0_48, G0_48)
_fr48, _for48, _op_k43_u = _o2_uncombine_k43_fused(_ep48, _em48, _sc48_nzi, fp2_pow(Z257, 256), _tw0_48i, _G0_48i)
_tw_chk48 = _tw0_48
for _kk in range(257):
    _tt = fp2_mul(_fo48_nz[_kk], fp2_mul(_sc48_nz, _zp_full48[_kk]))
    assert _ep48[_kk] == fp2_mul(((_fe48_nz[_kk][0] + _tt[0]) % P, (_fe48_nz[_kk][1] + _tt[1]) % P), (_tw_chk48, 0))
    assert _em48[_kk] == fp2_mul(((_fe48_nz[_kk][0] - _tt[0]) % P, (_fe48_nz[_kk][1] - _tt[1]) % P), (_tw_chk48, 0))
    assert _fr48[_kk] == fp2_add(_fe48_nz[_kk], _fe48_nz[_kk]) and _for48[_kk] == fp2_add(_fo48_nz[_kk], _fo48_nz[_kk])
    _tw_chk48 = (_tw_chk48 * G0_48) % P
assert _op_k43_c.tot() == 8742 <= 9 * 1028 and _op_k43_u.tot() == 8742 <= 9 * 1028

# 11. Kernel Check #4d: Bit-exact pure F_p 2D_fp X^M - gamma (gamma in {1, -1, I4, -I4})
def _dft_s(vec, w):
    n = len(vec)
    return [sum(vec[s] * pow(w, (r * s) % n, P) for s in range(n)) % P for r in range(n)]
def _mulmod_2d_fp(a, b, n2, B, gamma, meter_twist_fold=False):
    M = n2 * B; w4n = prim_root_fp(4 * n2); i4_loc = pow(w4n, n2, P)
    g0 = 1 if gamma == 1 else (pow(w4n, 2, P) if gamma == P - 1 else (w4n if gamma == i4_loc else pow(w4n, 3, P)))
    assert pow(g0, n2, P) == gamma and (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
    wn2, w2B = pow(w4n, 4, P), prim_root_fp(2 * B)
    inv_n2, inv_2B = inv_mod(n2), inv_mod(2 * B); wn2i, w2Bi = inv_mod(wn2), inv_mod(w2B)
    gp = [pow(g0, s, P) for s in range(n2)]; gpi = [pow(g0, P - 1 - s, P) for s in range(n2)]
    op_tw, op_fd = _OpC(), _OpC()
    Ah = [[0] * B for _ in range(n2)]; Bh = [[0] * B for _ in range(n2)]
    for t in range(B):
        ta = [op_tw.m(a[s * B + t], gp[s]) if gamma != 1 else a[s * B + t] for s in range(n2)]
        tb = [(b[s * B + t] * gp[s]) % P for s in range(n2)]
        fa, fb = _dft_s(ta, wn2), _dft_s(tb, wn2)
        for r in range(n2): Ah[r][t], Bh[r][t] = fa[r], fb[r]
    Ch = [[0] * B for _ in range(n2)]
    for r in range(n2):
        yr = (g0 * pow(wn2, r, P)) % P
        fa, fb = _dft_s(Ah[r] + [0] * B, w2B), _dft_s(Bh[r] + [0] * B, w2B)
        cc = [(x * inv_2B) % P for x in _dft_s([(fa[k] * fb[k]) % P for k in range(2 * B)], w2Bi)]
        for t in range(B): Ch[r][t] = op_fd.a(cc[t], op_fd.m(yr, cc[t + B]))
    out = [0] * M
    for t in range(B):
        col = _dft_s([Ch[r][t] for r in range(n2)], wn2i)
        for s in range(n2):
            v = (col[s] * inv_n2) % P
            out[s * B + t] = op_tw.m(v, gpi[s]) if gamma != 1 else v
    if meter_twist_fold:
        assert op_tw.mul == (0 if gamma == 1 else 2 * M) and op_fd.mul + op_fd.add == 2 * M
    return out
_r2d = _rand_mod.Random(2249)
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M = _n2 * _B; _I4 = pow(prim_root_fp(4 * _n2), _n2, P); _NI4 = (-_I4) % P
    _a = [_r2d.randrange(P) for _ in range(_M)]; _b = [_r2d.randrange(P) for _ in range(_M)]
    for _g in (1, P - 1, _I4, _NI4):
        _ref = [0] * _M
        for i in range(_M):
            for j in range(_M):
                k = i + j
                if k < _M: _ref[k] = (_ref[k] + _a[i] * _b[j]) % P
                else: _ref[k - _M] = (_ref[k - _M] + _g * _a[i] * _b[j]) % P
        assert _mulmod_2d_fp(_a, _b, _n2, _B, _g, True) == _ref
for _j2d in range(49, J_MAX + 1):
    _n2d, _Bd = M_info[_j2d][2]
    assert (P - 1) % (4 * _n2d) == 0 and (P - 1) % (2 * _Bd) == 0 and _n2d * _Bd >= (1 << (_j2d - 2))

# 11b. Kernel Check #4e: _OpC metering of ALL 12 linear budgets + RO_FOLD4_COEF + add_r=8*M (net y_r)
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
def _fold3_lin(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(i4_val, a1)); op.st += 3
    return r0, r1, r2
def _fold4_lin(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]; t = op.m(i4_val, a1)
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, t); r3[k] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _fold4to3_lin(p, op, Mlen, i4_val):
    # Explicitly handles len(p) <= 4*Mlen + 1 (at d>=2, len(a) = 4*M_nom + 1)
    assert len(p) <= 4 * Mlen + 1
    extra = p[4 * Mlen] if len(p) == 4 * Mlen + 1 else None
    pp = p[:4 * Mlen] + [0] * max(0, 4 * Mlen - len(p))
    r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s02 = op.a(a0, a2); d02 = op.s(a0, a2); s13 = op.a(a1, a3); d13 = op.s(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); r2[k] = op.a(d02, op.m(i4_val, d13)); op.st += 3
    if extra is not None:
        # X^{4M} === 1 mod (X^M - {1,-1,i})
        op.ld += 1
        r0[0] = op.a(r0[0], extra); r1[0] = op.a(r1[0], extra); r2[0] = op.a(r2[0], extra)
    return r0, r1, r2
def _fold4to2_lin(p, op, Mlen):
    assert len(p) <= 4 * Mlen + 1
    extra = p[4 * Mlen] if len(p) == 4 * Mlen + 1 else None
    pp = p[:4 * Mlen] + [0] * max(0, 4 * Mlen - len(p))
    r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s02 = op.a(a0, a2); s13 = op.a(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); op.st += 2
    if extra is not None:
        op.ld += 1
        r0[0] = op.a(r0[0], extra); r1[0] = op.a(r1[0], extra)
    return r0, r1
def _crt3_unwrap3_lin(r0_y, r1_y, R1_00, R1_01, R1_10, R1_11, a, b, op, Mlen, i4_val):
    # Exact 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-i) = X^{3M} - i*X^{2M} - X^M + i
    # r0: X^{3M}, X^{3M+1}; r1: X^{3M}. Exact _OpC metering (59 ops/node incl. every ld/st).
    assert Mlen >= 2
    op.ld += 4; r00_0, r01_0, a0, b0 = R1_00[0], R1_01[0], a[0], b[0]
    p0_0 = op.a(op.m(r00_0, a0), op.m(r01_0, b0))
    op.ld += 4
    r00_1 = R1_00[1] if len(R1_00) > 1 else 0; r01_1 = R1_01[1] if len(R1_01) > 1 else 0
    a1 = a[1] if len(a) > 1 else 0; b1 = b[1] if len(b) > 1 else 0
    p0_1 = op.a(op.a(op.m(r00_0, a1), op.m(r00_1, a0)), op.a(op.m(r01_0, b1), op.m(r01_1, b0)))
    op.ld += 2; p1_0 = op.a(op.m(R1_10[0], a0), op.m(R1_11[0], b0))
    op.ld += 3; c0_0 = op.m(i4_val, op.s(r0_y[0], p0_0))
    r0_y[0] = p0_0; r0_y[Mlen] = op.s(r0_y[Mlen], c0_0); r0_y[2 * Mlen] = op.s(r0_y[2 * Mlen], op.m(i4_val, c0_0)); op.st += 4
    op.ld += 3; c0_1 = op.m(i4_val, op.s(r0_y[1], p0_1))
    r0_y[1] = p0_1; r0_y[Mlen + 1] = op.s(r0_y[Mlen + 1], c0_1); r0_y[2 * Mlen + 1] = op.s(r0_y[2 * Mlen + 1], op.m(i4_val, c0_1)); op.st += 4
    op.ld += 3; c1_0 = op.m(i4_val, op.s(r1_y[0], p1_0))
    r1_y[0] = p1_0; r1_y[Mlen] = op.s(r1_y[Mlen], c1_0); r1_y[2 * Mlen] = op.s(r1_y[2 * Mlen], op.m(i4_val, c1_0)); op.st += 4
    return c0_0, c0_1, c1_0
def _divmod_deg1_and_qr1_op(r0, r1, R1, op):
    # Coeff-domain deg-1 divmod(3M+1, 3M) + ptr-swap coeff-domain Q*R1 (incl. 381-op inv_mod)
    d0, d1 = len(r0) - 1, len(r1) - 1
    assert 0 <= d0 - d1 <= 1
    op.mul += 254 + 127; iv = inv_mod(r1[d1])
    if d0 == d1:
        op.ld += 2; q0 = op.m(r0[d0], iv); q = [q0]; rem = [0] * d1
        for i in range(d1): op.ld += 2; rem[i] = op.s(r0[i], op.m(q0, r1[i])); op.st += 1
    else:
        op.ld += 3; q1 = op.m(r0[d0], iv); q0 = op.m(op.s(r0[d0 - 1], op.m(q1, r1[d1 - 1])), iv); q = [q0, q1]; rem = [0] * d1
        prev_r1 = 0
        for i in range(d1):
            op.ld += 2; t = op.s(r0[i], op.m(q1, prev_r1)) if i > 0 else r0[i]
            rem[i] = op.s(t, op.m(q0, r1[i])); prev_r1 = r1[i]; op.st += 1
    nq = [op.n(x) for x in q]; R1q_1 = []
    for c in (0, 1):
        u, v = R1[0][c], R1[1][c]; mlen = max(len(u), len(v) + len(nq) - 1); out = [0] * mlen
        for i in range(mlen):
            acc = u[i] if i < len(u) else 0
            if i < len(u): op.ld += 1
            for j, qv in enumerate(nq):
                if 0 <= i - j < len(v):
                    if j == 0: op.ld += 1
                    acc = op.a(acc, op.m(qv, v[i - j]))
            out[i] = acc; op.st += 1
        R1q_1.append(out)
    return q, rem, [[R1[1][0], R1[1][1]], R1q_1]
def _crt4_inv_lin(r0, r1, r2, r3, op, Mlen, neg_i4_val):
    o = [0] * (4 * Mlen)
    for k in range(Mlen):
        op.ld += 4; s0 = op.a(r0[k], r1[k]); d0 = op.s(r0[k], r1[k]); s1 = op.a(r2[k], r3[k]); d1 = op.s(r2[k], r3[k])
        e1 = op.m(neg_i4_val, d1)
        o[k] = op.a(s0, s1); o[Mlen + k] = op.a(d0, e1); o[2 * Mlen + k] = op.s(s0, s1); o[3 * Mlen + k] = op.s(d0, e1); op.st += 4
    return o
_Mm_r = 32
_op_ro4 = _OpC(); _op_ro4.lc("I4")
for _ in range(4): _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)], _op_ro4, _Mm_r, I4)
assert _op_ro4.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
_wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r); _w4Mr = prim_root_fp(4 * _Mm_r)
_g0_r4 = (1, pow(_w4Mr, 2, P), _w4Mr, pow(_w4Mr, 3, P))
def _fwd_1dr(poly, g0):
    pp = poly + [0] * (_Mm_r - len(poly))
    return _dft_s([(pp[s] * pow(g0, s, P)) % P for s in range(_Mm_r)], _wMr)
def _inv_1dr(spec, g0, sc):
    return [(v * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s, v in enumerate(_dft_s(spec, _wMri))]
_M1_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_Ro_r = [[[_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_a_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr, _bfr = _fold3_lin(_a_r, _op_rt1, _Mm_r, I4), _fold3_lin(_b_r, _op_rt1, _Mm_r, I4); _rt1 = []
for _ri, (_g0, _sc) in enumerate(zip(_g0_r4[:3], (_INV4, _INV4, _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g0), _fwd_1dr(_bfr[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1.ld += 6
        _o0[k] = _op_rt1.a(_op_rt1.m(_me[0][0][k], _ae[k]), _op_rt1.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1.a(_op_rt1.m(_me[1][0][k], _ae[k]), _op_rt1.m(_me[1][1][k], _be[k])); _op_rt1.st += 2
    _rt1.append((_inv_1dr(_o0, _g0, _sc), _inv_1dr(_o1, _g0, _sc)))
for _pi in range(2):
    r0, r1, r2 = _rt1[0][_pi], _rt1[1][_pi], _rt1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1 = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1, c1)
        d = _op_rt1.s(r2[k], _op_rt1.m(I4, c1)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _p0, _p1 = _pmul_p(_M1_r[_pi][0], _a_r), _pmul_p(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
_op_raddr = _OpC()
for _pi in range(2):
    for k in range(_Mm_r): _op_raddr.ld += 2; _ = _op_raddr.a(1, 2); _op_raddr.st += 1
_op_rov = _OpC()
for _pi in range(2):
    for k in range(3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(1, 2); _op_rov.st += 1
_op_rt2 = _OpC(); _rt2 = []
for _g0 in _g0_r4[:2]:
    _m1e = [[_fwd_1dr(_M1_r[r][c], _g0) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd_1dr(_M2_r[r][c], _g0) for c in range(2)] for r in range(2)]
    _oe = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    for k in range(_Mm_r):
        _op_rt2.ld += 8
        for r in range(2):
            for c in range(2): _oe[r][c][k] = _op_rt2.a(_op_rt2.m(_m2e[r][0][k], _m1e[0][c][k]), _op_rt2.m(_m2e[r][1][k], _m1e[1][c][k]))
        _op_rt2.st += 4
    _rt2.append([[_inv_1dr(_oe[r][c], _g0, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for k in range(_Mm_r):
            _op_rt2.ld += 2; _o2[k] = _op_rt2.a(_rt2[0][r][c][k], _rt2[1][r][c][k]); _o2[_Mm_r + k] = _op_rt2.s(_rt2[0][r][c][k], _rt2[1][r][c][k]); _op_rt2.st += 2
        _pa, _pb = _pmul_p(_M2_r[r][0], _M1_r[0][c]), _pmul_p(_M2_r[r][1], _M1_r[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm_r)]
_il_r = 8 * _Mm_r
assert _op_rt1.tot() + _il_r + _op_raddr.tot() == 3265 <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + _il_r == 2560 <= T2_LIN_R * _Mm_r
assert _op_rt1.tot() + _op_rov.tot() == 3521 <= OUT_LIN_R * _Mm_r
_op_ro4_ch = _OpC(); _op_ro4_ch.lc("I4"); _op_ro4_ch.lc("-I4")
_af_r4, _bf_r4 = _fold4_lin(_a_r, _op_ro4_ch, _Mm_r, I4), _fold4_lin(_b_r, _op_ro4_ch, _Mm_r, I4)
_op_rof_r4 = _OpC(); _op_rof_r4.lc("I4")
_Rof_r4 = [[_fold4_lin(_Ro_r[r][c], _op_rof_r4, _Mm_r, I4) for c in range(2)] for r in range(2)]; _res_r4 = []
assert _op_rof_r4.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
for _ri, _g0 in enumerate(_g0_r4):
    _me = [[_fwd_1dr(_Rof_r4[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af_r4[_ri], _g0), _fwd_1dr(_bf_r4[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_ro4_ch.ld += 6
        _o0[k] = _op_ro4_ch.a(_op_ro4_ch.m(_me[0][0][k], _ae[k]), _op_ro4_ch.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_ro4_ch.a(_op_ro4_ch.m(_me[1][0][k], _ae[k]), _op_ro4_ch.m(_me[1][1][k], _be[k])); _op_ro4_ch.st += 2
    _res_r4.append((_inv_1dr(_o0, _g0, _INV4), _inv_1dr(_o1, _g0, _INV4)))
for _pi in range(2):
    _g4 = _crt4_inv_lin(_res_r4[0][_pi], _res_r4[1][_pi], _res_r4[2][_pi], _res_r4[3][_pi], _op_ro4_ch, _Mm_r, _NEG_I4)
    _p0, _p1 = _pmul_p(_Ro_r[_pi][0], _a_r), _pmul_p(_Ro_r[_pi][1], _b_r)
    assert _g4 == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm_r)]
for _pi in range(2):
    for k in range(4 * _Mm_r): _op_ro4_ch.ld += 2; _ = _op_ro4_ch.a(1, 2); _op_ro4_ch.st += 1
assert _op_ro4_ch.tot() == 4610 <= OUT_LIN_4R_R * _Mm_r
# 1D real Moller t1 at smallest real level j=8 (M_8 = 64): fold4to3 w/ len=4M+1 + 59-op 3-coeff CRT3 unwrap
_Mm_r8 = 64
_op_rt1_m = _OpC(); _op_rt1_m.lc("I4")
_a_r8 = [_r2d.randrange(P) for _ in range(4 * _Mm_r8 + 1)]
_b_r8 = [_r2d.randrange(P) for _ in range(4 * _Mm_r8 + 1)]
_M1_r8 = [[[_r2d.randrange(P) for _ in range(_Mm_r8)] for _ in range(2)] for _ in range(2)]
_af_r8 = _fold4to3_lin(_a_r8, _op_rt1_m, _Mm_r8, I4)
_fold4to3_lin(_b_r8, _op_rt1_m, _Mm_r8, I4)
for _ri_chk, _al_chk in enumerate((1, P - 1, I4)):
    _exp_f = [0] * _Mm_r8; _ap_c = 1
    for _ii_c, _vv_c in enumerate(_a_r8):
        _rr_c = _ii_c % _Mm_r8
        if _rr_c == 0 and _ii_c > 0: _ap_c = (_ap_c * _al_chk) % P
        _exp_f[_rr_c] = (_exp_f[_rr_c] + _vv_c * _ap_c) % P
    assert _af_r8[_ri_chk] == _exp_f
for _ri in range(3):
    for k in range(_Mm_r8):
        _op_rt1_m.ld += 6
        _ = _op_rt1_m.a(_op_rt1_m.m(5, 6), _op_rt1_m.m(7, 8))
        _ = _op_rt1_m.a(_op_rt1_m.m(9, 6), _op_rt1_m.m(11, 8)); _op_rt1_m.st += 2
for _pi in range(2):
    for k in range(_Mm_r8):
        _op_rt1_m.ld += 3; _s = _op_rt1_m.a(1, 2); _c1 = _op_rt1_m.s(1, 2); _ = _op_rt1_m.a(_c1, _c1)
        _d = _op_rt1_m.s(3, _op_rt1_m.m(I4, _c1)); _ = _op_rt1_m.a(_s, _d); _ = _op_rt1_m.s(_s, _d); _op_rt1_m.st += 3
_op_u3_chk = _OpC()
_crt3_unwrap3_lin([1] * (3 * _Mm_r8), [1] * (3 * _Mm_r8), _M1_r8[0][0], _M1_r8[0][1], _M1_r8[1][0], _M1_r8[1][1], _a_r8, _b_r8, _op_u3_chk, _Mm_r8, I4)
assert _op_u3_chk.tot() == 59
_crt3_unwrap3_lin([1] * (3 * _Mm_r8), [1] * (3 * _Mm_r8), _M1_r8[0][0], _M1_r8[0][1], _M1_r8[1][0], _M1_r8[1][1], _a_r8, _b_r8, _op_rt1_m, _Mm_r8, I4)
assert _op_rt1_m.tot() + 8 * _Mm_r8 <= T1_LIN_R * _Mm_r8
# Synthetic exactness check of _crt3_unwrap3_lin (r0 len=3M+2, r1 len=3M+1)
_syn_p0 = [_r2d.randrange(P) for _ in range(3 * _Mm_r8 + 2)]
_syn_p1 = [_r2d.randrange(P) for _ in range(3 * _Mm_r8 + 1)]
_syn_y0 = list(_syn_p0[:3 * _Mm_r8]); _syn_y1 = list(_syn_p1[:3 * _Mm_r8])
_syn_y0[0] = (_syn_y0[0] - I4 * _syn_p0[3 * _Mm_r8]) % P; _syn_y0[_Mm_r8] = (_syn_y0[_Mm_r8] + _syn_p0[3 * _Mm_r8]) % P; _syn_y0[2 * _Mm_r8] = (_syn_y0[2 * _Mm_r8] + I4 * _syn_p0[3 * _Mm_r8]) % P
_syn_y0[1] = (_syn_y0[1] - I4 * _syn_p0[3 * _Mm_r8 + 1]) % P; _syn_y0[_Mm_r8 + 1] = (_syn_y0[_Mm_r8 + 1] + _syn_p0[3 * _Mm_r8 + 1]) % P; _syn_y0[2 * _Mm_r8 + 1] = (_syn_y0[2 * _Mm_r8 + 1] + I4 * _syn_p0[3 * _Mm_r8 + 1]) % P
_syn_y1[0] = (_syn_y1[0] - I4 * _syn_p1[3 * _Mm_r8]) % P; _syn_y1[_Mm_r8] = (_syn_y1[_Mm_r8] + _syn_p1[3 * _Mm_r8]) % P; _syn_y1[2 * _Mm_r8] = (_syn_y1[2 * _Mm_r8] + I4 * _syn_p1[3 * _Mm_r8]) % P
_op_syn = _OpC()
_gc00, _gc01, _gc10 = _crt3_unwrap3_lin(_syn_y0, _syn_y1, [_syn_p0[0], _syn_p0[1]], [0, 0], [_syn_p1[0]], [0], [1, 0], [0, 0], _op_syn, _Mm_r8, I4)
assert (_gc00, _gc01, _gc10) == (_syn_p0[3 * _Mm_r8], _syn_p0[3 * _Mm_r8 + 1], _syn_p1[3 * _Mm_r8])
assert _syn_y0 + [_gc00, _gc01] == _syn_p0 and _syn_y1 + [_gc10] == _syn_p1 and _op_syn.tot() == 59
# Explicit _OpC metering of deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 (<= 64*M at M=64 and <= 63.26*M at M=86)
_op_dm64 = _OpC()
_dm_r0 = [_r2d.randrange(P) for _ in range(3 * _Mm_r8 + 2)]; _dm_r1 = [_r2d.randrange(P) for _ in range(3 * _Mm_r8 + 1)]
_dm_q, _dm_rem, _dm_R1q = _divmod_deg1_and_qr1_op(_dm_r0, _dm_r1, _M1_r8, _op_dm64)
_da_t = list(_dm_r0); _ib_t = inv_mod(_dm_r1[-1]); _db_t = len(_dm_r1) - 1; _ref_q = [0] * (len(_da_t) - _db_t)
for _ii in range(len(_da_t) - 1, _db_t - 1, -1):
    _cc_t = (_da_t[_ii] * _ib_t) % P; _ref_q[_ii - _db_t] = _cc_t
    for _jj in range(_db_t + 1): _da_t[_ii - _db_t + _jj] = (_da_t[_ii - _db_t + _jj] - _cc_t * _dm_r1[_jj]) % P
assert _dm_q == _ref_q and _dm_rem == _da_t[:_db_t]
for _cc_i in (0, 1):
    _rq_ref = list(_M1_r8[0][_cc_i]) + [0]
    for _qi, _qv in enumerate(_ref_q):
        for _vi, _vv in enumerate(_M1_r8[1][_cc_i]): _rq_ref[_qi + _vi] = (_rq_ref[_qi + _vi] - _qv * _vv) % P
    assert _dm_R1q[1][_cc_i] == _rq_ref
assert _op_dm64.tot() == 2630 <= 64 * _Mm_r8
_t1_r_mol_met = (_op_rt1_m.tot() + 8 * _Mm_r8) / _Mm_r8
_dm64_met = _op_dm64.tot() / _Mm_r8
_op_top_r = _OpC()
_at_r4 = [_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)]; _bt_r4 = [_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)]
_at2_r = _fold4to2_lin(_at_r4, _op_top_r, _Mm_r); _bt2_r = _fold4to2_lin(_bt_r4, _op_top_r, _Mm_r)
_top_r_res = []
for _ri, _g0 in enumerate(_g0_r4[:2]):
    _me = [[_fwd_1dr(_Rof_r4[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_at2_r[_ri], _g0), _fwd_1dr(_bt2_r[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_top_r.ld += 6
        _o0[k] = _op_top_r.a(_op_top_r.m(_me[0][0][k], _ae[k]), _op_top_r.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_top_r.a(_op_top_r.m(_me[1][0][k], _ae[k]), _op_top_r.m(_me[1][1][k], _be[k])); _op_top_r.st += 2
    _top_r_res.append((_inv_1dr(_o0, _g0, _INV2), _inv_1dr(_o1, _g0, _INV2)))
for _pi in range(2):
    _o2t = [0] * (2 * _Mm_r)
    for k in range(_Mm_r):
        _op_top_r.ld += 2; _o2t[k] = _op_top_r.a(_top_r_res[0][_pi][k], _top_r_res[1][_pi][k])
        _o2t[_Mm_r + k] = _op_top_r.s(_top_r_res[0][_pi][k], _top_r_res[1][_pi][k]); _op_top_r.st += 2
    _p0, _p1 = _pmul_p(_Ro_r[_pi][0], _at_r4), _pmul_p(_Ro_r[_pi][1], _bt_r4)
    _ref2 = [0] * (2 * _Mm_r)
    for _px in (_p0, _p1):
        for _ix, _vx in enumerate(_px): _ref2[_ix % (2 * _Mm_r)] = (_ref2[_ix % (2 * _Mm_r)] + _vx) % P
    assert _o2t == _ref2
for _pi in range(2):
    for k in range(2 * _Mm_r): _op_top_r.ld += 2; _ = _op_top_r.a(1, 2); _op_top_r.st += 1
assert _op_top_r.tot() == 76 * _Mm_r <= OUT_LIN_2R_R * _Mm_r
_top_r_met = _op_top_r.tot() / _Mm_r
# MINOR-4 closure: explicitly value-check _fold4to2_lin on len == 4*M + 1 (X^{4M} === 1 mod X^M +- 1)
_af2_ext_in = [_r2d.randrange(P) for _ in range(4 * _Mm_r + 1)]
_op_f2_ext = _OpC(); _af2_ext = _fold4to2_lin(_af2_ext_in, _op_f2_ext, _Mm_r)
for _ri_f2, _al_f2 in enumerate((1, P - 1)):
    _exp_f2 = [0] * _Mm_r; _ap_f2 = 1
    for _ii_f2, _vv_f2 in enumerate(_af2_ext_in):
        _rr_f2 = _ii_f2 % _Mm_r
        if _rr_f2 == 0 and _ii_f2 > 0: _ap_f2 = (_ap_f2 * _al_f2) % P
        _exp_f2[_rr_f2] = (_exp_f2[_rr_f2] + _vv_f2 * _ap_f2) % P
    assert _af2_ext[_ri_f2] == _exp_f2
assert _op_f2_ext.ld == 4 * _Mm_r + 1
_Mh = 86
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return (op.a(p1, op.m(BETA, p2)), op.a(p3, p4))
def _fp2_mul_3m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
_h_met = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, I4)
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _oh_addr = _OpC()
    for _ in range(2 * _Mh): _oh_addr.ld += 2; _ = _oh_addr.a(1, 2); _oh_addr.st += 1
    _oh_ov = _OpC()
    for _ in range(2 * 3 * _Mh): _oh_ov.ld += 2; _ = _oh_ov.a(1, 2); _oh_ov.st += 1
    _oh2 = _OpC(); _oh2.lc("BETA")
    for _ in range(2 * (_Mh // 2)):
        _oh2.ld += 16
        for _ in range(4):
            _t0 = _mfn((1, 2), (3, 4), _oh2); _t1 = _mfn((5, 6), (7, 8), _oh2); _ = (_oh2.a(_t0[0], _t1[0]), _oh2.a(_t0[1], _t1[1]))
        _oh2.st += 8
    for _ in range(4 * _Mh): _oh2.ld += 2; _ = _oh2.a(1, 2); _ = _oh2.s(1, 2); _oh2.st += 2
    _oh4 = _OpC(); _oh4.lc("I4"); _oh4.lc("-I4"); _oh4.lc("BETA")
    _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, I4)
    _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, I4)
    for _ in range(4 * (_Mh // 2)):
        _oh4.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh4); _t01 = _mfn((7, 8), (3, 4), _oh4); _ = (_oh4.a(_t00[0], _t01[0]), _oh4.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh4); _t11 = _mfn((11, 12), (3, 4), _oh4); _ = (_oh4.a(_t10[0], _t11[0]), _oh4.a(_t10[1], _t11[1]))
        _oh4.st += 4
    for _ in range(2): _crt4_inv_lin([1] * _Mh, [2] * _Mh, [3] * _Mh, [4] * _Mh, _oh4, _Mh, _NEG_I4)
    for _ in range(2 * 4 * _Mh): _oh4.ld += 2; _ = _oh4.a(1, 2); _oh4.st += 1
    _il_h = 8 * _Mh
    assert _oh1.tot() + _il_h + _oh_addr.tot() <= T1_LIN_H * _Mh
    assert _oh2.tot() + _il_h <= T2_LIN_H * _Mh
    assert _oh1.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh
    assert _oh4.tot() <= OUT_LIN_4R_H * _Mh
    _oh1_m = _OpC(); _oh1_m.lc("I4"); _oh1_m.lc("BETA")
    _a_hm = [_r2d.randrange(P) for _ in range(4 * _Mh + 1)]; _b_hm = [_r2d.randrange(P) for _ in range(4 * _Mh + 1)]
    _fold4to3_lin(_a_hm, _oh1_m, _Mh, I4)
    _fold4to3_lin(_b_hm, _oh1_m, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1_m.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1_m); _t01 = _mfn((7, 8), (3, 4), _oh1_m); _ = (_oh1_m.a(_t00[0], _t01[0]), _oh1_m.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1_m); _t11 = _mfn((11, 12), (3, 4), _oh1_m); _ = (_oh1_m.a(_t10[0], _t11[0]), _oh1_m.a(_t10[1], _t11[1]))
        _oh1_m.st += 4
    for _ in range(2 * _Mh):
        _oh1_m.ld += 3; _s = _oh1_m.a(1, 2); _c1 = _oh1_m.s(1, 2); _ = _oh1_m.a(_c1, _c1)
        _d = _oh1_m.s(3, _oh1_m.m(I4, _c1)); _ = _oh1_m.a(_s, _d); _ = _oh1_m.s(_s, _d); _oh1_m.st += 3
    _crt3_unwrap3_lin([1] * (3 * _Mh), [1] * (3 * _Mh), [5, 6], [7, 8], [9], [11], _a_hm, _b_hm, _oh1_m, _Mh, I4)
    _oh2_top = _OpC(); _oh2_top.lc("BETA")
    _fold4to2_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh2_top, _Mh)
    _fold4to2_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh2_top, _Mh)
    for _ in range(2 * (_Mh // 2)):
        _oh2_top.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh2_top); _t01 = _mfn((7, 8), (3, 4), _oh2_top); _ = (_oh2_top.a(_t00[0], _t01[0]), _oh2_top.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh2_top); _t11 = _mfn((11, 12), (3, 4), _oh2_top); _ = (_oh2_top.a(_t10[0], _t11[0]), _oh2_top.a(_t10[1], _t11[1]))
        _oh2_top.st += 4
    for _ in range(2 * _Mh): _oh2_top.ld += 2; _ = _oh2_top.a(1, 2); _ = _oh2_top.s(1, 2); _oh2_top.st += 2
    for _ in range(2 * 2 * _Mh): _oh2_top.ld += 2; _ = _oh2_top.a(1, 2); _oh2_top.st += 1
    assert _oh1_m.tot() + _il_h <= T1_LIN_H * _Mh
    assert _oh2_top.tot() <= OUT_LIN_2R_H * _Mh
    _h_met[_lbl] = ((_oh1_m.tot() + _il_h) / _Mh, (_oh2.tot() + _il_h) / _Mh, (_oh1.tot() + _oh_ov.tot()) / _Mh, _oh4.tot() / _Mh, _oh2_top.tot() / _Mh)
_op_dm86 = _OpC()
_dm_r0_86 = [_r2d.randrange(P) for _ in range(3 * _Mh + 2)]; _dm_r1_86 = [_r2d.randrange(P) for _ in range(3 * _Mh + 1)]
_M1_86 = [[[_r2d.randrange(P) for _ in range(_Mh)] for _ in range(2)] for _ in range(2)]
_divmod_deg1_and_qr1_op(_dm_r0_86, _dm_r1_86, _M1_86, _op_dm86)
assert _op_dm86.tot() == 3400 <= 63 * _Mh
_dm86_met = _op_dm86.tot() / _Mh
_n2m, _Bm = 8, 4; _Mm = _n2m * _Bm
_w4m = prim_root_fp(4 * _n2m); _I4m = pow(_w4m, _n2m, P); _NEG_I4m = (-_I4m) % P
_wn2m = pow(_w4m, 4, P); _w2Bm = prim_root_fp(2 * _Bm)
_wn2mi, _w2Bmi = inv_mod(_wn2m), inv_mod(_w2Bm); _in2m, _i2Bm = inv_mod(_n2m), inv_mod(2 * _Bm)
_g0m = (1, pow(_w4m, 2, P), _w4m, pow(_w4m, 3, P))
assert [pow(g, _n2m, P) for g in _g0m] == [1, P - 1, _I4m, _NEG_I4m]
def _fwd2m(poly, g0):
    p = poly + [0] * (_Mm - len(poly)); gp = [pow(g0, s, P) for s in range(_n2m)]
    ah = [[0] * _Bm for _ in range(_n2m)]
    for t in range(_Bm):
        fa = _dft_s([(p[s * _Bm + t] * gp[s]) % P for s in range(_n2m)], _wn2m)
        for r in range(_n2m): ah[r][t] = fa[r]
    return [_dft_s(ah[r] + [0] * _Bm, _w2Bm) for r in range(_n2m)]
def _inv2m(ntt, g0, op_yr, sc):
    gpi = [pow(g0, P - 1 - s, P) for s in range(_n2m)]; ch = [[0] * _Bm for _ in range(_n2m)]
    for r in range(_n2m):
        yr = (g0 * pow(_wn2m, r, P)) % P
        cc = [(x * _i2Bm) % P for x in _dft_s(ntt[r], _w2Bmi)]
        for t in range(_Bm): op_yr.ld += 2; ch[r][t] = op_yr.a(cc[t], op_yr.m(yr, cc[t + _Bm])); op_yr.st += 1
    out = [0] * _Mm
    for t in range(_Bm):
        col = _dft_s([ch[r][t] for r in range(_n2m)], _wn2mi)
        for s in range(_n2m): out[s * _Bm + t] = (col[s] * _in2m * gpi[s] * sc) % P
    return out
_M1m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_M2m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_Rom = [[[_r2d.randrange(P) for _ in range(2 * _Mm - 2)] for _ in range(2)] for _ in range(2)]
_am = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]; _bm = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_yr1 = _OpC()
_af, _bf = _fold3_lin(_am, _op_t1, _Mm, _I4m), _fold3_lin(_bm, _op_t1, _Mm, _I4m); _t1r = []
for _ri, (_g0, _sc) in enumerate(zip(_g0m[:3], (_INV4, _INV4, _INV2))):
    _me = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af[_ri], _g0), _fwd2m(_bf[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t1.ld += 6
            _o0[rr][tt] = _op_t1.a(_op_t1.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_t1.a(_op_t1.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[1][1][rr][tt], _be[rr][tt])); _op_t1.st += 2
    _t1r.append((_inv2m(_o0, _g0, _op_yr1, _sc), _inv2m(_o1, _g0, _op_yr1, _sc)))
for _pi in range(2):
    r0, r1, r2 = _t1r[0][_pi], _t1r[1][_pi], _t1r[2][_pi]; o = [0] * (3 * _Mm)
    for k in range(_Mm):
        _op_t1.ld += 3; s = _op_t1.a(r0[k], r1[k]); c1 = _op_t1.s(r0[k], r1[k]); o1 = _op_t1.a(c1, c1)
        d = _op_t1.s(r2[k], _op_t1.m(_I4m, c1)); o[k] = _op_t1.a(s, d); o[_Mm + k] = o1; o[2 * _Mm + k] = _op_t1.s(s, d); _op_t1.st += 3
    _p0, _p1 = _pmul_p(_M1m[_pi][0], _am), _pmul_p(_M1m[_pi][1], _bm)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm)]
for _pi in range(2):
    for k in range(_Mm): _op_t1.ld += 2; _ = _op_t1.a(1, 2); _op_t1.st += 1
assert _op_yr1.add + _op_yr1.mul == 12 * _Mm and _op_yr1.ld + _op_yr1.st == 18 * _Mm
_t1_2d_net = _op_t1.tot() + (_op_yr1.ld + _op_yr1.st)
assert _t1_2d_net == 154 * _Mm + 1 <= T1_LIN_2D * _Mm
_op_ov3 = _OpC()
for _pi in range(2):
    for k in range(3 * _Mm): _op_ov3.ld += 2; _ = _op_ov3.a(1, 2); _op_ov3.st += 1
_out3_2d_net = (_op_t1.tot() - 8 * _Mm) + (_op_yr1.ld + _op_yr1.st) + _op_ov3.tot()
assert _out3_2d_net == 170 * _Mm + 1 <= OUT_LIN_2D * _Mm
assert (_op_t1.tot() - 8 * _Mm) + _op_yr1.tot() + _op_ov3.tot() <= OUT_LIN_2D * _Mm
_op_t2 = _OpC(); _op_yr2 = _OpC(); _t2r = []
for _g0 in _g0m[:2]:
    _m1e = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd2m(_M2m[r][c], _g0) for c in range(2)] for r in range(2)]
    _oe = [[[[0] * (2 * _Bm) for _ in range(_n2m)] for _ in range(2)] for _ in range(2)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t2.ld += 8
            for r in range(2):
                for c in range(2): _oe[r][c][rr][tt] = _op_t2.a(_op_t2.m(_m2e[r][0][rr][tt], _m1e[0][c][rr][tt]), _op_t2.m(_m2e[r][1][rr][tt], _m1e[1][c][rr][tt]))
            _op_t2.st += 4
    _t2r.append([[_inv2m(_oe[r][c], _g0, _op_yr2, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm)
        for k in range(_Mm):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2r[0][r][c][k], _t2r[1][r][c][k]); _o2[_Mm + k] = _op_t2.s(_t2r[0][r][c][k], _t2r[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2m[r][0], _M1m[0][c]), _pmul_p(_M2m[r][1], _M1m[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm)]
assert _op_yr2.add + _op_yr2.mul == 16 * _Mm and _op_yr2.ld + _op_yr2.st == 24 * _Mm
_t2_2d_net = _op_t2.tot() + (_op_yr2.ld + _op_yr2.st)
assert _t2_2d_net == 144 * _Mm <= T2_LIN_2D * _Mm and _op_t2.tot() + _op_yr2.tot() <= T2_LIN_2D * _Mm
_op_o4 = _OpC(); _op_o4.lc("I4"); _op_o4.lc("-I4"); _op_yr4 = _OpC()
_af4 = _fold4_lin(_am, _op_o4, _Mm, _I4m); _bf4 = _fold4_lin(_bm, _op_o4, _Mm, _I4m)
_op_rof_m = _OpC(); _op_rof_m.lc("I4")
_Rofm = [[_fold4_lin(_Rom[r][c], _op_rof_m, _Mm, _I4m) for c in range(2)] for r in range(2)]; _o4r = []
assert _op_rof_m.tot() == 44 * _Mm + 1 <= RO_FOLD4_COEF * _Mm
for _ri, _g0 in enumerate(_g0m):
    _me = [[_fwd2m(_Rofm[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af4[_ri], _g0), _fwd2m(_bf4[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_o4.ld += 6
            _o0[rr][tt] = _op_o4.a(_op_o4.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_o4.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_o4.a(_op_o4.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_o4.m(_me[1][1][rr][tt], _be[rr][tt])); _op_o4.st += 2
    _o4r.append((_inv2m(_o0, _g0, _op_yr4, _INV4), _inv2m(_o1, _g0, _op_yr4, _INV4)))
for _pi in range(2):
    _g4m = _crt4_inv_lin(_o4r[0][_pi], _o4r[1][_pi], _o4r[2][_pi], _o4r[3][_pi], _op_o4, _Mm, _NEG_I4m)
    _p0, _p1 = _pmul_p(_Rom[_pi][0], _am), _pmul_p(_Rom[_pi][1], _bm)
    assert _g4m == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm)]
for _pi in range(2):
    for k in range(4 * _Mm): _op_o4.ld += 2; _ = _op_o4.a(1, 2); _op_o4.st += 1
assert _op_yr4.add + _op_yr4.mul == 16 * _Mm and _op_yr4.ld + _op_yr4.st == 24 * _Mm
_out4_2d_net = _op_o4.tot() + (_op_yr4.ld + _op_yr4.st)
assert _out4_2d_net == 224 * _Mm + 2 <= OUT_LIN_4R_2D * _Mm
# 2D_fp Moller t1 (fold4to3 w/ len=4M+1 + 59-op 3-coeff CRT3 unwrap, zero add_r, net y_r ld+st) & 2row_top (X^{2M} - 1)
_op_t1_m2 = _OpC(); _op_t1_m2.lc("I4")
_a_2dm = [_r2d.randrange(P) for _ in range(4 * _Mm + 1)]; _b_2dm = [_r2d.randrange(P) for _ in range(4 * _Mm + 1)]
_fold4to3_lin(_a_2dm, _op_t1_m2, _Mm, _I4m)
_fold4to3_lin(_b_2dm, _op_t1_m2, _Mm, _I4m)
for _ri in range(3):
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t1_m2.ld += 6
            _ = _op_t1_m2.a(_op_t1_m2.m(5, 6), _op_t1_m2.m(7, 8))
            _ = _op_t1_m2.a(_op_t1_m2.m(9, 6), _op_t1_m2.m(11, 8)); _op_t1_m2.st += 2
for _pi in range(2):
    for k in range(_Mm):
        _op_t1_m2.ld += 3; _s = _op_t1_m2.a(1, 2); _c1 = _op_t1_m2.s(1, 2); _ = _op_t1_m2.a(_c1, _c1)
        _d = _op_t1_m2.s(3, _op_t1_m2.m(_I4m, _c1)); _ = _op_t1_m2.a(_s, _d); _ = _op_t1_m2.s(_s, _d); _op_t1_m2.st += 3
_crt3_unwrap3_lin([1] * (3 * _Mm), [1] * (3 * _Mm), _M1m[0][0], _M1m[0][1], _M1m[1][0], _M1m[1][1], _a_2dm, _b_2dm, _op_t1_m2, _Mm, _I4m)
_t1_m2_net = _op_t1_m2.tot() + (_op_yr1.ld + _op_yr1.st)
assert _t1_m2_net <= T1_LIN_2D * _Mm
_op_top_2d = _OpC(); _op_yr_top = _OpC()
_at_2d = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]; _bt_2d = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]
_at2_2d = _fold4to2_lin(_at_2d, _op_top_2d, _Mm); _bt2_2d = _fold4to2_lin(_bt_2d, _op_top_2d, _Mm)
_top_2d_res = []
for _ri, _g0 in enumerate(_g0m[:2]):
    _me = [[_fwd2m(_Rofm[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_at2_2d[_ri], _g0), _fwd2m(_bt2_2d[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_top_2d.ld += 6
            _o0[rr][tt] = _op_top_2d.a(_op_top_2d.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_top_2d.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_top_2d.a(_op_top_2d.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_top_2d.m(_me[1][1][rr][tt], _be[rr][tt])); _op_top_2d.st += 2
    _top_2d_res.append((_inv2m(_o0, _g0, _op_yr_top, _INV2), _inv2m(_o1, _g0, _op_yr_top, _INV2)))
for _pi in range(2):
    _o2m = [0] * (2 * _Mm)
    for k in range(_Mm):
        _op_top_2d.ld += 2; _o2m[k] = _op_top_2d.a(_top_2d_res[0][_pi][k], _top_2d_res[1][_pi][k])
        _o2m[_Mm + k] = _op_top_2d.s(_top_2d_res[0][_pi][k], _top_2d_res[1][_pi][k]); _op_top_2d.st += 2
    _p0, _p1 = _pmul_p(_Rom[_pi][0], _at_2d), _pmul_p(_Rom[_pi][1], _bt_2d)
    _ref2m = [0] * (2 * _Mm)
    for _px in (_p0, _p1):
        for _ix, _vx in enumerate(_px): _ref2m[_ix % (2 * _Mm)] = (_ref2m[_ix % (2 * _Mm)] + _vx) % P
    assert _o2m == _ref2m
for _pi in range(2):
    for k in range(2 * _Mm): _op_top_2d.ld += 2; _ = _op_top_2d.a(1, 2); _op_top_2d.st += 1
assert _op_yr_top.add + _op_yr_top.mul == 8 * _Mm and _op_yr_top.ld + _op_yr_top.st == 12 * _Mm
_top_2d_net = _op_top_2d.tot() + (_op_yr_top.ld + _op_yr_top.st)
assert _top_2d_net == 116 * _Mm <= OUT_LIN_2R_2D * _Mm

# B-1 explicit _OpC metering: disjoint Branch A (midQ_only + coeff Q*R1) vs Branch B (midQ_only + unfused NTT-domain q_hat update)
def _ptrim_b1(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _padd_b1(u, v): return _ptrim_b1([((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))])
def _pmul_b1(u, v): return _ptrim_b1(_pmul_p(u, v))
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # straight-line Fermat P-2 (381 >= 330)
    c1 = op.m(r0[L], iv); c0 = op.m(op.s(r0[L - 1], op.m(c1, r1[L - 2])), iv)
    prev = 0; out = [0] * (L - 1)
    for i in range(L - 1):
        op.ld += 2; ri = r1[i]
        out[i] = op.s(op.s(r0[i], op.m(c0, ri)), op.m(c1, prev)); op.st += 1; prev = ri
    return (c0, c1), out
def _meter_qmul(Mat, nq, op):
    c0, c1 = nq; Lm = max(len(Mat[r][c]) for r in (0, 1) for c in (0, 1))
    out = [[list(Mat[1][0]), list(Mat[1][1])], [None, None]]
    for idx in (0, 1):
        u = Mat[0][idx] + [0] * (Lm - len(Mat[0][idx])); v = Mat[1][idx] + [0] * (Lm - len(Mat[1][idx]))
        nu = [0] * (Lm + 1); prev = 0
        for i in range(Lm + 1):
            op.ld += 2; ui = u[i] if i < Lm else 0; vi = v[i] if i < Lm else 0
            nu[i] = op.a(op.a(ui, op.m(c0, vi)), op.m(c1, prev)); op.st += 1; prev = vi
        out[1][idx] = _ptrim_b1(nu)
    return out
def _meter_qhat_1d_real(Mlen, op):
    op.lc("wM"); op.lc("g0_neg"); op.ld += 2
    for ri in (0, 1):
        if ri == 1: op.mul += 1
        for _ in range(Mlen):
            op.ld += 1; op.mul += 1; op.add += 1
            for _c in (0, 1):
                op.ld += 2; op.mul += 1; op.add += 1; op.st += 1
def _meter_qhat_1d_herm(Mlen, is_3m, op):
    op.lc("BETA"); op.lc("C_sc"); op.ld += 4; op.mul += 2
    for _ri in (0, 1):
        for _ in range(Mlen // 2):
            op.ld += 2; op.mul += 3; op.add += 1
            for _c in (0, 1):
                op.ld += 4; op.mul += (4 if is_3m else 5); op.add += (4 if is_3m else 2)
                op.add += 2; op.st += 2
def _meter_qhat_2d_router(Mlen, op):
    op.lc("w2B"); op.ld += 2
    for _ri in (0, 1):
        for _ in range(2 * Mlen):
            op.ld += 1; op.mul += 1; op.add += 1
            for _c in (0, 1):
                op.ld += 2; op.mul += 1; op.add += 1; op.st += 1
_qhat_met = {}
for _Mm_q in (64, 86, 128, 256, 512):
    _op_mq = _OpC(); _op_qm = _OpC()
    _mr0q = [_r2d.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_r2d.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq)
    _meter_qmul([[[_r2d.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qm)
    _ou1r, _ou1h4, _ou1h3, _ou2d = _OpC(), _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r); _meter_qhat_1d_herm(_Mm_q, False, _ou1h4)
    _meter_qhat_1d_herm(_Mm_q, True, _ou1h3); _meter_qhat_2d_router(_Mm_q, _ou2d)
    assert _op_mq.mul >= 381 and _op_mq.tot() == 21 * _Mm_q + 390 and _op_qm.tot() == 14 * _Mm_q + 14
    assert _ou1r.tot() == 26 * _Mm_q + 5 and _ou1h4.tot() == 36 * _Mm_q + 8 and _ou1h3.tot() == 38 * _Mm_q + 8 and _ou2d.tot() == 52 * _Mm_q + 3
    assert (_op_mq.tot() + _op_qm.tot()) * 1012 <= 64 * _Mm_q * 1000
    assert _op_mq.tot() + _ou1r.tot() <= 68 * _Mm_q
    assert (_op_mq.tot() + _ou1h4.tot()) <= int((64 / 1.012 + (T2_LIN_H - 121)) * _Mm_q)
    assert (_op_mq.tot() + _ou1h3.tot()) <= int((64 / 1.012 + (T2_LIN_H - 137)) * _Mm_q)
    assert _op_mq.tot() + _ou2d.tot() <= 84 * _Mm_q  # 64*M + (164 - 144)*M net slack
    _qhat_met[_Mm_q] = (_op_mq.tot(), _op_qm.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot(), _ou2d.tot())
# Per-level B-1 check across ALL j = 8..59 using real M_info[j][0] and NODE_OVH_COEF * 2^{j-1} + exact net t2 slack
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lump_q = NODE_OVH_COEF * (1 << (_jq - 1)); _mq_q = 21 * _Mq + 390; _qm_q = 14 * _Mq + 14
    assert _mq_q + _qm_q <= _lump_q
    if _jq <= 32: assert _mq_q + (26 * _Mq + 5) <= _lump_q + (T2_LIN_R - 80) * _Mq
    elif _jq == 33: assert _mq_q + (26 * _Mq + 5) <= _lump_q + (T2_LIN_H - 80) * _Mq
    elif _jq <= 48: assert _mq_q + (38 * _Mq + 8) <= _lump_q + (T2_LIN_H - 137) * _Mq
    else: assert _mq_q + (52 * _Mq + 3) <= _lump_q + (T2_LIN_2D - 144) * _Mq
# Bit-exact B-1 q_hat verification: 2D_fp contiguous r-outer (n2=8, B=4, M=32), 1D Real (M=32), 1D Herm (M=86 r=0/1 & j=48 O_2)
_qq_b1 = [_r2d.randrange(P), _r2d.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1f_2d = [[[_r2d.randrange(P) for _ in range(_Mm)] for _ in range(2)] for _ in range(2)]
_R2f_2d = [[[_r2d.randrange(P) for _ in range(_Mm)] for _ in range(2)] for _ in range(2)]
_R1q_2d_ref = [[_R1f_2d[1][0], _R1f_2d[1][1]], [_padd_b1(_R1f_2d[0][0], _pmul_b1(_nq_b1, _R1f_2d[1][0])), _padd_b1(_R1f_2d[0][1], _pmul_b1(_nq_b1, _R1f_2d[1][1]))]]
assert len(_R1q_2d_ref[1][0]) == _Mm + 1
_w2Bm_p = [pow(_w2Bm, t, P) for t in range(2 * _Bm)]; _rt2_2db1 = []; _op_qh2d_chk = _OpC(); _op_qh2d_chk.lc("w2B"); _op_qh2d_chk.ld += 2
for _ri2, _g02 in enumerate(_g0m[:2]):
    _r1e2 = [[_fwd2m(_R1f_2d[r][c], _g02) for c in range(2)] for r in range(2)]
    _r2e2 = [[_fwd2m(_R2f_2d[r][c], _g02) for c in range(2)] for r in range(2)]
    _r1qe2 = [[[[0] * (2 * _Bm) for _ in range(_n2m)] for _ in range(2)] for _ in range(2)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_qh2d_chk.ld += 1; _qh2 = _op_qh2d_chk.a(_nq_b1[0], _op_qh2d_chk.m(_nq_b1[1], _w2Bm_p[tt]))
            for c in range(2):
                _op_qh2d_chk.ld += 2
                _r1qe2[0][c][rr][tt] = _r1e2[1][c][rr][tt]
                _r1qe2[1][c][rr][tt] = _op_qh2d_chk.a(_r1e2[0][c][rr][tt], _op_qh2d_chk.m(_qh2, _r1e2[1][c][rr][tt])); _op_qh2d_chk.st += 1
    _oe2 = [[[[(_r2e2[r][0][rr][tt] * _r1qe2[0][c][rr][tt] + _r2e2[r][1][rr][tt] * _r1qe2[1][c][rr][tt]) % P for tt in range(2 * _Bm)] for rr in range(_n2m)] for c in range(2)] for r in range(2)]
    _rt2_2db1.append([[_inv2m(_oe2[r][c], _g02, _OpC(), _INV2) for c in range(2)] for r in range(2)])
assert _op_qh2d_chk.tot() == 52 * _Mm + 3
for r in range(2):
    for c in range(2):
        _o2_2db1 = [(_rt2_2db1[0][r][c][k] + _rt2_2db1[1][r][c][k]) % P for k in range(_Mm)] + [(_rt2_2db1[0][r][c][k] - _rt2_2db1[1][r][c][k]) % P for k in range(_Mm)]
        _ref_2db1 = _padd_b1(_pmul_b1(_R2f_2d[r][0], _R1q_2d_ref[0][c]), _pmul_b1(_R2f_2d[r][1], _R1q_2d_ref[1][c]))
        assert len(_ref_2db1) == 2 * _Mm and _o2_2db1 == _ref_2db1
_R1f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [_padd_b1(_R1f_r[0][0], _pmul_b1(_nq_b1, _R1f_r[1][0])), _padd_b1(_R1f_r[0][1], _pmul_b1(_nq_b1, _R1f_r[1][1]))]]
assert len(_R1q_b1_ref[1][0]) == _Mm_r + 1 and len(_R1q_b1_ref[1][1]) == _Mm_r + 1
_rt2_b1 = []; _op_qh1r_chk = _OpC(); _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
for _ri_q, _g0_q in enumerate(_g0_r4[:2]):
    _r1e_q = [[_fwd_1dr(_R1f_r[r][c], _g0_q) for c in range(2)] for r in range(2)]
    _r2e_q = [[_fwd_1dr(_R2f_r[r][c], _g0_q) for c in range(2)] for r in range(2)]
    _r1qe_q = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    if _ri_q == 1: _op_qh1r_chk.mul += 1
    _wkp_q = _g0_q
    for k in range(_Mm_r):
        _op_qh1r_chk.ld += 1; _qh_v = _op_qh1r_chk.a(_nq_b1[0], _op_qh1r_chk.m(_nq_b1[1], _wkp_q))
        for c in range(2):
            _op_qh1r_chk.ld += 2
            _r1qe_q[0][c][k] = _r1e_q[1][c][k]
            _r1qe_q[1][c][k] = _op_qh1r_chk.a(_r1e_q[0][c][k], _op_qh1r_chk.m(_qh_v, _r1e_q[1][c][k])); _op_qh1r_chk.st += 1
        _wkp_q = (_wkp_q * _wMr) % P
    for c in range(2):
        _r1q_fold = [(_R1q_b1_ref[1][c][k] + (pow(_g0_q, _Mm_r, P) * _R1q_b1_ref[1][c][k + _Mm_r] if k + _Mm_r < len(_R1q_b1_ref[1][c]) else 0)) % P for k in range(_Mm_r)]
        assert _r1qe_q[1][c] == _fwd_1dr(_r1q_fold, _g0_q)
    _rt2_b1.append([[_inv_1dr([(_r2e_q[r][0][k] * _r1qe_q[0][c][k] + _r2e_q[r][1][k] * _r1qe_q[1][c][k]) % P for k in range(_Mm_r)], _g0_q, _INV2) for c in range(2)] for r in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for r in range(2):
    for c in range(2):
        _o2_b1 = [(_rt2_b1[0][r][c][k] + _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)] + [(_rt2_b1[0][r][c][k] - _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)]
        _ref_b1 = _padd_b1(_pmul_b1(_R2f_r[r][0], _R1q_b1_ref[0][c]), _pmul_b1(_R2f_r[r][1], _R1q_b1_ref[1][c]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
_z43_b1 = prim_root_fp2(43); _zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh) == (1, 0) and fp2_pow(_aMh_b1, _Mh) == (P - 1, 0)
_R1h_b1 = [[[_r2d.randrange(P) for _ in range(_Mh)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = _padd_b1(_R1h_b1[0][0], _pmul_b1(_nq_b1, _R1h_b1[1][0]))
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh // 2): assert _got_h[1] == 0
        else: assert fp2_conj(_got_h) == _peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh - _kh)))
_fa48_b1 = [_r2d.randrange(P) for _ in range(514)]; _fb48_b1 = [_r2d.randrange(P) for _ in range(514)]
_r1q48_r = _padd_b1(_fa48_b1, _pmul_b1(_nq_b1, _fb48_b1))
_zp48_b1 = [fp2_mul(fp2_pow(w43, 7), fp2_mul((pow(_W2_31_48, 13, P), 0), _zp_full48[k])) for k in range(257)]
for _sgn48 in (1, P - 1):
    for _k48 in (0, 1, 128, 256):
        _xk48 = fp2_mul((0, (_sgn48 * C48) % P), _zp48_b1[_k48])
        _qh48 = ((_nq_b1[0] + _nq_b1[1] * _xk48[0]) % P, (_nq_b1[1] * _xk48[1]) % P)
        assert fp2_add(_peval_fp2(_fa48_b1, _xk48), fp2_mul(_qh48, _peval_fp2(_fb48_b1, _xk48))) == _peval_fp2(_r1q48_r, _xk48)
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh, False, _oh_qh4); _meter_qhat_1d_herm(_Mh, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh + 8 and _oh_qh3.tot() == 38 * _Mh + 8
# MAJOR-A derived base-case leaf nd[7] = 196,608 receipt
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98208 <= node_D[7]
def _meter_base_euclid_j7(a_in, b_in, n_in):
    da, kt = len(a_in) - 1, n_in // 2
    r0, r1 = list(a_in), list(b_in); Rm = [[[1], [0]], [[0], [1]]]; op = _OpC(); op.st += 4; steps = 0
    while len(r1) > 1 or r1[0] != 0:
        while len(r1) > 1 and r1[-1] == 0: r1.pop()
        if len(r1) == 1 and r1[0] == 0: break
        if len(r1) - 1 <= da - kt: break
        op.ctrl += 2; _dr = (len(r0) - 1) - (len(r1) - 1); assert _dr <= 1
        if _dr == 1:
            _qq, _rem = _meter_deg1_step(r0, r1, op)
            _nq = ((-_qq[0]) % P, (-_qq[1]) % P); Rm = _meter_qmul(Rm, _nq, op)
            r0, r1 = r1, _ptrim_b1(_rem); steps += 1
        else:
            break
    return op.tot(), steps
_b7_rng = _rand_mod.Random(210707); _b7_emp_max = 0
for _nb7 in (64, 100, 120, 126, 127, 128):
    for _ in range(6):
        _ab7 = [_b7_rng.randrange(P) for _ in range(_nb7)] + [1]
        _bb7 = [_b7_rng.randrange(P) for _ in range(_nb7 - 1)] + [1]
        _ops7, _ = _meter_base_euclid_j7(_ab7, _bb7, _nb7)
        _b7_emp_max = max(_b7_emp_max, _ops7)
_b7_env10 = 4 + sum(10 + 381 + 1 + 13 + 10 * (128 - _st) + 4 * (10 * (_st + 2) + 4) for _st in range(64))
assert _b7_emp_max <= node_D[7] and _b7_env10 == 174468 <= node_D[7]

# 12. Kernel Check #5: Metered sparse r3 + GT 69/96 V^H D V end-to-end w/ online 27x27 V_inv
_w3_gt = _W3; _w3_gt2 = (_w3_gt * _w3_gt) % P
def _r3_fwd_op(a0, a1, a2, pat, op):
    if pat == (1, 0, 0): return (a0, a0, a0)
    if pat == (0, 1, 0): return (a1, op.m(_w3_gt, a1), op.m(_w3_gt2, a1))
    if pat == (0, 0, 1): return (a2, op.m(_w3_gt2, a2), op.m(_w3_gt, a2))
    if pat == (1, 1, 0):
        t = op.m(_w3_gt, a1); return (op.a(a0, a1), op.a(a0, t), op.s(op.s(a0, a1), t))
    if pat == (1, 0, 1):
        t = op.m(_w3_gt2, a2); return (op.a(a0, a2), op.a(a0, t), op.s(op.s(a0, a2), t))
    if pat == (0, 1, 1):
        y0 = op.a(a1, a2); t = op.m(_w3_gt, op.s(a1, a2)); y1 = op.s(t, a2); y2 = op.n(op.a(y0, y1))
        return (y0, y1, y2)
    raise ValueError(pat)
def _r3_trn_op(y0, y1, y2, pat, op):
    if pat == (1, 0, 0): return (op.a(op.a(y0, y1), y2), 0, 0)
    if pat == (0, 1, 0):
        t = op.m(_w3_gt, op.s(y1, y2)); return (0, op.s(op.a(y0, t), y2), 0)
    if pat == (0, 0, 1):
        t = op.m(_w3_gt, op.s(y2, y1)); return (0, 0, op.s(op.a(y0, t), y1))
    if pat == (1, 1, 0):
        s12 = op.a(y1, y2); d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (op.a(y0, s12), op.s(op.a(y0, t), y2), 0)
    if pat == (1, 0, 1):
        s12 = op.a(y1, y2); d21 = op.s(y2, y1); t = op.m(_w3_gt, d21)
        return (op.a(y0, s12), 0, op.s(op.a(y0, t), y1))
    if pat == (0, 1, 1):
        d12 = op.s(y1, y2); t = op.m(_w3_gt, d12)
        return (0, op.s(op.a(y0, t), y2), op.s(op.s(y0, t), y1))
    raise ValueError(pat)
_rng_gt = _rand_mod.Random(6996)
for _pat in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)):
    _v = [_rng_gt.randrange(P) if b else 0 for b in _pat]
    _of = _OpC(); _yf = _r3_fwd_op(_v[0], _v[1], _v[2], _pat, _of)
    assert _yf == tuple(sum(_v[j] * pow(_w3_gt, j * k, P) for j in range(3)) % P for k in range(3))
    assert _of.tot() <= (6 if sum(_pat) == 2 else 2)
    _y = [_rng_gt.randrange(P) for _ in range(3)]
    _ot = _OpC(); _rt = _r3_trn_op(_y[0], _y[1], _y[2], _pat, _ot)
    assert _rt == tuple((sum(_y[k] * pow(_w3_gt, j * k, P) for k in range(3)) % P) if _pat[j] else 0 for j in range(3))
    assert _ot.tot() <= (6 if sum(_pat) == 2 else 4)
def _gauss_inv(mat):
    n = len(mat)
    A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] % P != 0)
        A[col], A[piv] = A[piv], A[col]; iv = inv_mod(A[col][col])
        A[col] = [(x * iv) % P for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
def _fft_p2_gt(vec, w):
    n = len(vec); a = list(vec); j = 0
    for i in range(1, n):
        b = n >> 1
        while j & b: j ^= b; b >>= 1
        j ^= b
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= n:
        wl = pow(w, n // lg, P); h = lg >> 1
        for i in range(0, n, lg):
            ww = 1
            for k in range(h):
                u = a[i + k]; v = (a[i + k + h] * ww) % P
                a[i + k] = (u + v) % P; a[i + k + h] = (u - v) % P; ww = (ww * wl) % P
        lg <<= 1
    return a
def _fft_gt(vec, w, inv=False):
    if inv: w = inv_mod(w)
    n = len(vec); n2 = n // 3; w3l = pow(w, n2, P); w2l = pow(w, 3, P)
    i3 = pow(3, -1, n2); in2 = pow(n2, -1, 3); t = [[0] * n2 for _ in range(3)]
    for i2 in range(n2):
        a0, a1, a2v = vec[(3 * i2) % n], vec[(n2 + 3 * i2) % n], vec[(2 * n2 + 3 * i2) % n]
        for k1 in range(3): t[k1][i2] = (a0 + a1 * pow(w3l, k1, P) + a2v * pow(w3l, 2 * k1, P)) % P
    for k1 in range(3): t[k1] = _fft_p2_gt(t[k1], w2l)
    out = [0] * n
    for k1 in range(3):
        for k2 in range(n2): out[(n2 * ((k1 * in2) % 3) + 3 * ((k2 * i3) % n2)) % n] = t[k1][k2]
    if inv:
        sc = inv_mod(n); out = [(v * sc) % P for v in out]
    return out
for _a2, _Kin, _step_chk in ((10, 1103, 19), (12, 4412, 71)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 69; _Mact = _mk * _unit; _nd = 27
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 128 == 0)
    _wL = prim_root_fp(_Lx); _w96 = pow(_wL, _unit, P); _wu = pow(_wL, 96, P); _iu = inv_mod(_unit)
    _V9 = [[pow(_w96, ((_mk + i) * (_mk + q)) % 96, P) for i in range(_nd)] for q in range(_nd)]
    _V9i = _gauss_inv(_V9)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V9[i][k] * _V9i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht))
    _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + 96 * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V9i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 96) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 96) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)
    for r in range(0, _Kin, _step_chk):
        assert _yg[r + _Kin - 1] == sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P

# 13. Kernel Check #7/#8/#9/#12: Step-1 C2N, nonvanishing + f_D_r21, ABORT guard, constants_sha256, F-COST-LOADS(21)=156 parity, B_PER_PT wrapper
def poly_divmod_p(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d]); q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
def poly_eval_p(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]; M1_toy = [1]
for y in pts_o1: M1_toy = _pmul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = poly_divmod_p(a, b)
        while len(q) > 1 and q[-1] == 0: q.pop()
        while len(r) > 1 and r[-1] == 0: r.pop()
        ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"

if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
from verifier.poseidon import digest as _ref_digest_fn
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc", "0x1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3", "0x22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"], ["0x3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8", "0x30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7", "0x253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_const_payload = json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r21": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "6ce59debc7b5685af79adef89144e919d240351782795013c1ebbb9bc087c5d0"
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
_c0, _c1 = _RC[0], _RC[1]; _C0 = pow((1 << 65) + _c0[2], 5, P)
_A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
_K0 = [(_MDS[j][2] * _C0 + _c1[j]) % P for j in range(3)]
_id0 = inv_mod((_A0[1] * _B0[2] - _A0[2] * _B0[1]) % P)
_U0 = ((-_K0[1]) * _B0[2] - (-_K0[2]) * _B0[1]) * _id0 % P
_V0 = (_A0[1] * (-_K0[2]) - _A0[2] * (-_K0[1])) * _id0 % P
_du, _dv = _B0[0] % P, (-_A0[0]) % P
_stc = _mv(_MDS, [pow((_A0[0] * _U0 + _B0[0] * _V0 + _K0[0]) % P, 5, P), 0, 0])
_stw = _mv(_MDS, [0, pow((_A0[1] * _du + _B0[1] * _dv) % P, 5, P), pow((_A0[2] * _du + _B0[2] * _dv) % P, 5, P)])
_hom = list(_stw)
for _ix in range(2, 4 + R + 4):
    _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
    _hom = _mv(_MDS, _hom)
assert _hom[0] == 0x36b153bb044072edf9f26b65249c0916ff2a474ed84a710a60ff678516cb3a3 != 0
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * _hom[0]) % P, 1 << 31, P)) % P != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]
    _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
_rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
_Mc, _sp = [list(rr) for rr in _MDS], [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
    _sp[_k] = (_Mc[0][0], (_Mc[0][1] * _Mhi[0][0] + _Mc[0][2] * _Mhi[1][0]) % P, (_Mc[0][1] * _Mhi[0][1] + _Mc[0][2] * _Mhi[1][1]) % P, _Mc[1][0], _Mc[2][0])
    _Mc = _mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], _MDS)
_Me = _Mc; _s0 = [1]
for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
_s1, _s2 = (_s0[1] * inv_mod(_sp[0][1])) % P, (_s0[1] * inv_mod(_sp[0][2])) % P
_spsc = [((_rcp0[k] * inv_mod(_s0[k])) % P, (_sp[k][1] * _s1 * inv_mod(_s0[k + 1])) % P, (_sp[k][2] * _s2 * inv_mod(_s0[k + 1])) % P, (_sp[k][3] * pow(_s0[k], 5, P) * inv_mod(_s1)) % P, (_sp[k][4] * pow(_s0[k], 5, P) * inv_mod(_s2)) % P) for k in range(R)]
_ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
_Mes = [[(_ise[i] * _Me[i][j]) % P for j in range(3)] for i in range(3)]
_sex = [_s0[R], _s1, _s2]
_rc60s = [(_rc60e[j] * inv_mod(_sex[j])) % P for j in range(3)]
_M60s = [[(_MDS[i][j] * pow(_sex[j], 5, P)) % P for j in range(3)] for i in range(3)]
_r2c = [((_stc[j] + _RC[2][j]) * inv_mod(_stw[j])) % P for j in range(3)]
_M2s = [[(_MDS[i][j] * pow(_stw[j], 5, P)) % P for j in range(3)] for i in range(3)]
def _pull(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]
    return [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)], [(rcn[i] * inv_mod(d[i])) % P for i in range(3)], [[(Mn[rr][j] * pow(d[j], 5, P)) % P for j in range(3)] for rr in range(3)]
_M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
_M60p, _rc61p, _M61s = _pull(_M60s, _RC[4 + R + 1], _MDS)
_M61p, _rc62p, _M62s = _pull(_M61s, _RC[4 + R + 2], _MDS)
_M62p, _rc63p, _M63s = _pull(_M62s, _RC[4 + R + 3], _MDS)
_OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1] * inv_mod(_OS)) % P, (_M63s[0][2] * inv_mod(_OS)) % P
assert _OS == 0x368aecfe4b008af493a6c14a2f253b3bd0707701930cba97099c5582a0efeb37
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1] * t[1] + M[i][2] * t[2]) % P for i in range(3)]
    lds += 3; s = col1(_M2p, [p5((W + _r2c[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; muls += 9; adds += 6
    s = [(_Mep[i][0] * s[0] + _Mep[i][1] * s[1] + _Mep[i][2] * s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0: assert w0 == 1 and w1 == 1; y0n = (t + s[1] + s[2]) % P; adds += 2
        else: y0n = (t + w0 * s[1] + w1 * s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0 * t + s[1]) % P, (v1 * t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p * s[1] + _o2p * s[2]) % P, adds, muls, lds
_rng_l = _rand_mod.Random(21002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (155, 234, 156) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 156 and len(set(_L_lits)) == 148 and all(x not in (0, 1) for x in _L_lits)
_wop = _OpC(); _wop.ld += 2; _wop.add += 3; _wop.lc("OS/(2*fD)")
_wop.ld += 1; _wop.mul += 3; _wop.st += 1; _wop.mul += 2; _wop.st += 1; _wop.ctrl += 4
assert _wop.tot() == 18 <= 2 * 29 + 8 == 66 and L_OPS + L_LOADS + 2 <= L_OPS + L_LOADS + 29

# 14. Kernel Check #13: Instrumented recursive 3-row hgcd3 batch-width check (H-BATCH-2) + register caps + CODE_REGS byte budget
_i4_h = I4
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a):
    a = _ptrim_h(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _padd_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _pmul_h(u, v): return _ptrim_h(_pmul_p(u, v))
def _pdiv_h(a, b):
    a, b = _ptrim_h(a[:]), _ptrim_h(b[:]); db = len(b) - 1; ib = inv_mod(b[-1]); q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1; c = (a[-1] * ib) % P; q[da - db] = c; off = da - db
        for i in range(db + 1): a[off + i] = (a[off + i] - c * b[i]) % P
        _ptrim_h(a)
    return _ptrim_h(q), _ptrim_h(a)
def _mulmod_h(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            rr = i % M
            if rr == 0 and i > 0: ap = (ap * al) % P
            o[rr] = (o[rr] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def _mul3_h(a, b, M):
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h); o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return _ptrim_h(o)
def _mul2_h(a, b, M):
    r0, r1 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1)
    return _ptrim_h([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _hgcd3_h(a, b, n_in, bo):
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            q, rem = _pdiv_h(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3_h(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, bo)
    ab, bb = _ptrim_h(a[:s1]) if s1 > 0 else [0], _ptrim_h(b[:s1]) if s1 > 0 else [0]
    r0 = _padd_h(_padd_h(_mul3_h(R1[0][0], ab, Mr), _mul3_h(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = _padd_h(_padd_h(_mul3_h(R1[1][0], ab, Mr), _mul3_h(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg_h(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg_h(x) >= 0))
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1, r0, r1
    q, rem = _pdiv_h(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1q = [[_padd_h(_mul2_h(Q[i][0], R1[0][j], Mr), _mul2_h(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    bo["q_mul_inv_QR1"].append(sum(1 for x in (R1q[1][0], R1q[1][1]) if _pdeg_h(x) >= 0))
    R1, r0, r1 = R1q, r1, rem
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1, r0, r1
    dr0 = _pdeg_h(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3_h(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, bo)
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim_h(r0[:s2]) if s2 > 0 else [0], _ptrim_h(r1[:s2]) if s2 > 0 else [0]
    r0o = _padd_h(_padd_h(_mul3_h(R2[0][0], r0b, Mr), _mul3_h(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1o = _padd_h(_padd_h(_mul3_h(R2[1][0], r0b, Mr), _mul3_h(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg_h(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0o, r1o) if _pdeg_h(x) >= 0))
    bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg_h(x) >= 0))
    bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg_h(x) >= 0))
    bo["tree_shapes"].add((n_in, Mr))
    return Ro, r0o, r1o
_BATCH_MIN = {"apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2, "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2}
_bsum = {}
for _dt in (60, 124):
    _bo = {k: [] for k in _BATCH_MIN}; _bo["tree_shapes"] = set()
    _cg = [_rng_l.randrange(1, P), _rng_l.randrange(P), _rng_l.randrange(P), 1]
    _ca = _pmul_h(_cg, [_rng_l.randrange(P) for _ in range(_dt - 3)] + [1])
    _cb = _pmul_h(_cg, [_rng_l.randrange(P) for _ in range(_dt - 4)] + [1])
    while _pdeg_h(_cb) >= 0:
        if _pdeg_h(_ca) <= 16 or _pdeg_h(_cb) <= 4: _, _rem = _pdiv_h(_ca, _cb); _ca, _cb = _cb, _rem
        else:
            _, _ca, _cb = _hgcd3_h(_ca, _cb, _pdeg_h(_ca), _bo)
            if _pdeg_h(_cb) >= 0: _, _rem = _pdiv_h(_ca, _cb); _ca, _cb = _cb, _rem
    assert [(x * inv_mod(_ca[-1])) % P for x in _ca] == _cg and len(_bo["tree_shapes"]) >= 2
    for _g, _cm in _BATCH_MIN.items(): assert _bo[_g] and min(_bo[_g]) >= _cm >= 2
    _bsum[_dt] = {g: (len(_bo[g]), min(_bo[g]), max(_bo[g])) for g in _BATCH_MIN}

# Dedicated Moller pure-matrix HGCD (_hgcd3_moller) with direct M_j = M_info[j], exact 59-op 3-coeff CRT3 unwrap,
# len(a) = 4*M+1 & deg(R1q) = M handling, coeff-domain Q*R1, inline deg(q)<=1 ABORT, d=0..3 tests, & single-buffer in-place top-down sim
def _mul3_full_crt3(a, b, M):
    # Explicitly folds len(a) <= 4*M + 1 mod (X^M - {1, -1, i}) via _mulmod_h (X^{4M} === 1)
    assert len(a) <= 4 * M + 1 and len(b) <= 4 * M + 1
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    out = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        out[k], out[M + k], out[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return out
def _coeff_at_h(u, v, idx):
    acc = 0
    for ii in range(max(0, idx - len(v) + 1), min(len(u), idx + 1)): acc = (acc + u[ii] * v[idx - ii]) % P
    return acc
def _mul2_h_p1(a, b, M):
    # Explicitly handles len(b) == M + 1 (deg(R1q) == M at d >= 2): X^M === +1 mod (X^M-1), -1 mod (X^M+1)
    assert len(a) <= M and len(b) <= M + 1
    return _mul2_h(a, b, M)
_mol_stats = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "max_len_a_diff": -99, "max_dR1q_diff": -99, "depths_seen": set(), "mr_seen": [], "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0, "aborts_rec_q": 0}
def _check_pre_crt3_deg(d0_est, d1_est):
    if d1_est >= 0 and d0_est - d1_est > 1:
        _mol_stats["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_lvl, mi_map, depth=0, base_j=6, chk_q=True):
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or j_lvl <= base_j or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if chk_q and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                _mol_stats["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _pdiv_h(r0, r1)
            if chk_q and _pdeg_h(q) > 1:
                _mol_stats["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if chk_q and d1_b >= 0 and d0_b - d1_b > 1:
            _mol_stats["aborts_base"] += 1; _mol_stats["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    s1 = max(0, da - kt)
    Mr = mi_map[j_lvl][0]
    _mol_stats["mr_seen"].append((depth, j_lvl, Mr))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1, f"MOLLER_LEN_OVERFLOW d={depth} j={j_lvl} len={len(a)},{len(b)} > {4 * Mr + 1}"
    _mol_stats["max_len_a_diff"] = max(_mol_stats["max_len_a_diff"], len(a) - 4 * Mr)
    _mol_stats["depths_seen"].add(depth)
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, mi_map, depth + 1, base_j, chk_q)
    if R1 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1): return "ABORT", -1, -1
    # Full Apply 1 directly on (a, b) with length <= 4*Mr + 1 via CRT3 + exact 3-coeff unwrap
    r0_y = [(x + y) % P for x, y in zip(_mul3_full_crt3(R1[0][0], a, Mr), _mul3_full_crt3(R1[0][1], b, Mr))]
    r1_y = [(x + y) % P for x, y in zip(_mul3_full_crt3(R1[1][0], a, Mr), _mul3_full_crt3(R1[1][1], b, Mr))]
    p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    p0_1 = ((R1[0][0][0] * (a[1] if len(a) > 1 else 0)) + ((R1[0][0][1] if len(R1[0][0]) > 1 else 0) * a[0]) +
            (R1[0][1][0] * (b[1] if len(b) > 1 else 0)) + ((R1[0][1][1] if len(R1[0][1]) > 1 else 0) * b[0])) % P
    p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    c0_0 = (_i4_h * (r0_y[0] - p0_0)) % P
    c0_1 = (_i4_h * (r0_y[1] - p0_1)) % P
    c1_0 = (_i4_h * (r1_y[0] - p1_0)) % P
    assert c0_0 == (_coeff_at_h(R1[0][0], a, 3 * Mr) + _coeff_at_h(R1[0][1], b, 3 * Mr)) % P
    assert c0_1 == (_coeff_at_h(R1[0][0], a, 3 * Mr + 1) + _coeff_at_h(R1[0][1], b, 3 * Mr + 1)) % P
    assert c1_0 == (_coeff_at_h(R1[1][0], a, 3 * Mr) + _coeff_at_h(R1[1][1], b, 3 * Mr)) % P
    if c0_0:
        _mol_stats["c0_top0"] += 1
        r0_y[0] = p0_0; r0_y[Mr] = (r0_y[Mr] - c0_0) % P; r0_y[2 * Mr] = (r0_y[2 * Mr] - _i4_h * c0_0) % P
    if c0_1:
        _mol_stats["c0_top1"] += 1
        r0_y[1] = p0_1; r0_y[Mr + 1] = (r0_y[Mr + 1] - c0_1) % P; r0_y[2 * Mr + 1] = (r0_y[2 * Mr + 1] - _i4_h * c0_1) % P
    r0 = _ptrim_h(r0_y + [c0_0, c0_1])
    if c1_0:
        _mol_stats["c1_top0"] += 1
        r1_y[0] = p1_0; r1_y[Mr] = (r1_y[Mr] - c1_0) % P; r1_y[2 * Mr] = (r1_y[2 * Mr] - _i4_h * c1_0) % P
    r1 = _ptrim_h(r1_y + [c1_0])
    r0_ex = _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    r1_ex = _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    assert r0 == r0_ex and r1 == r1_ex, f"MOLLER_T1_MISMATCH d={depth} j={j_lvl} Mr={Mr}"
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    assert d0 <= 3 * Mr + 1 and d1 <= 3 * Mr
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        _mol_stats["aborts_rec_q"] += 1; return "ABORT", -1, -1
    q, rem = _pdiv_h(r0, r1)
    if chk_q and _pdeg_h(q) > 1:
        _mol_stats["aborts_rec_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1q = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    _dR1q = max(_pdeg_h(R1q[i][j]) for i in (0, 1) for j in (0, 1))
    _mol_stats["max_dR1q_diff"] = max(_mol_stats["max_dR1q_diff"], _dR1q - Mr)
    assert _dR1q <= Mr
    R1, r0, r1 = R1q, r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1:
            _mol_stats["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        _mol_stats["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, mi_map, depth + 1, base_j, chk_q)
    if R2 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1): return "ABORT", -1, -1
    assert max(_pdeg_h(R2[i][j]) for i in (0, 1) for j in (0, 1)) <= Mr - 1
    Ro = [[_padd_h(_mul2_h_p1(R2[i][0], R1[0][j], Mr), _mul2_h_p1(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    assert Ro == [[_padd_h(_pmul_h(R2[i][0], R1[0][j]), _pmul_h(R2[i][1], R1[1][j])) for j in (0, 1)] for i in (0, 1)]
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)

# Assert M_info[j] slack across all j = 8..J_MAX (non-pow2 Hermitian levels j=34..48 absorb +1 cleanly)
for _js in range(8, J_MAX + 1):
    assert M_info[_js][0] >= (1 << (_js - 2))
    if 34 <= _js <= 48:
        assert 3 * M_info[_js][0] - 1 >= 3 * (1 << (_js - 2)) + 1 and 4 * M_info[_js][0] >= (1 << _js) + 1

_rmol = _rand_mod.Random(21122026)
_mi_toy = {jj: (1 << (jj - 2), "1D", ()) for jj in range(6, 11)}
# Non-vacuous direct unit tests for ALL 4 ABORT guard classes (M-2) + MINOR-3 recursive guard:
_r1_be = [_rmol.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rmol.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, _mi_toy, 0, 7) == ("ABORT", -1, -1) and _mol_stats["aborts_base_exit"] == 1
_r1t_e = [_rmol.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, _mi_toy, 0, 6) == ("ABORT", -1, -1) and _mol_stats["aborts_post_midq_early"] == 1
_r1t_p = [_rmol.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, _mi_toy, 0, 6) == ("ABORT", -1, -1) and _mol_stats["aborts_post_midq"] == 1
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rmol.randrange(P) for _ in range(252)] + [1], [_rmol.randrange(P) for _ in range(251)] + [1], 252, 8, _mi_toy, 0, 6) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _mol_stats["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99) is False
# Explicit depth d = 0, 1, 2, 3 tests over Pallas F_p (n_in = 2*k, k, 2^j-1, 2^j, 4*M_j; j = 8, 9, 10)
for _jm in (8, 9, 10):
    _Mm_j = 1 << (_jm - 2); _km_j = (1 << (_jm - 1)) - 2
    for _nin in (2 * _km_j, _km_j, (1 << _jm) - 1, 1 << _jm, 4 * _Mm_j):
        _am_j = [_rmol.randrange(P) for _ in range(_nin)] + [1]
        _bm_j = [_rmol.randrange(P) for _ in range(_nin - 1)] + [1]
        _R_mol, _d0_mol, _d1_mol = _hgcd3_moller(_am_j, _bm_j, _nin, _jm, _mi_toy, 0, 6)
        assert _R_mol != "ABORT" and (_d1_mol < 0 or _d0_mol - _d1_mol <= 1)
        if _nin == 2 * _km_j:
            _bo_m = {kk: [] for kk in _BATCH_MIN}; _bo_m["tree_shapes"] = set()
            _R_ref, _r0_ref, _r1_ref = _hgcd3_h(_am_j, _bm_j, 2 * _km_j, _bo_m)
            assert _R_mol == _R_ref
            _tr0 = _padd_h(_mul2_h(_R_mol[0][0], _am_j, _Mm_j), _mul2_h(_R_mol[0][1], _bm_j, _Mm_j))
            _tr1 = _padd_h(_mul2_h(_R_mol[1][0], _am_j, _Mm_j), _mul2_h(_R_mol[1][1], _bm_j, _Mm_j))
            assert len(_r0_ref) <= 2 * _Mm_j and len(_r1_ref) <= 2 * _Mm_j - 1
            assert _tr0 == _r0_ref and _tr1 == _r1_ref
assert {0, 1, 2, 3}.issubset(_mol_stats["depths_seen"])
assert _mol_stats["mr_seen"] and all(_mr == _mi_toy[_jj][0] for _, _jj, _mr in _mol_stats["mr_seen"])
assert _mol_stats["c0_top0"] > 0 and _mol_stats["c0_top1"] > 0 and _mol_stats["c1_top0"] > 0
assert _mol_stats["max_len_a_diff"] == 1 and _mol_stats["max_dR1q_diff"] == 0
# Symbolic outer j=59 induction: max_nin_at[j] <= 2^j <= 4*M_j for j=8..59 and j=7 leaf gets n_in <= 128
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert _max_nin[8] // 2 <= 128
# Quantified Schlupfzahli exposure walk across all 86 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias = M_DEG, 0, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_info[_sw_j][0] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert _sw_tot == n_win == 86 and _sw_tight == 63 and _sw_alias == 0
# Crossing-quotient deg(q) = 2 demonstration: base-case ABORT (base_j=7) AND recursive-step ABORT (base_j=6, MINOR-3)
_r1_cq = [_rmol.randrange(P) for _ in range(128)] + [1]
_r0_cq = _padd_h(_pmul_h([5, 0, 1], _r1_cq), [_rmol.randrange(P) for _ in range(127)])
_q_cq, _ = _pdiv_h(_r0_cq, _r1_cq)
assert _pdeg_h(_q_cq) == 2 and _pdeg_h(_r1_cq) == 128 == 2 * 64
assert _hgcd3_moller(_r0_cq, _r1_cq, 130, 8, _mi_toy, 0, 7) == ("ABORT", -1, -1)
# MINOR-3: recursive-step guard triggered when R1 returns cleanly from d=1 (pre-CRT3 gap 1) and midQ encounters d0 - d1 == 2
_ab_rec_b4 = _mol_stats["aborts_rec_q"]
_orig_hm_m3 = _hgcd3_moller
try:
    def _stub_r1_wrap(a, b, n_in, j_lvl, mi_map, depth=0, base_j=6, chk_q=True):
        return ([[[1], [0]], [[0], [1]]], 63, 62)
    _hgcd3_moller = _stub_r1_wrap
    _ar_m3 = [_rmol.randrange(P) for _ in range(126)] + [1]
    _br_m3 = [_rmol.randrange(P) for _ in range(124)] + [1]
    assert _orig_hm_m3(_ar_m3, _br_m3, 126, 8, _mi_toy, 0, 6, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_m3
assert _mol_stats["aborts_rec_q"] == _ab_rec_b4 + 1
# Schwelleschluepfer crossing-quotient demonstration: all executed q have deg 1, yet exit hits (128, 126) -> deg(r0) == 2*M!
_r1_sw = [_rmol.randrange(P) for _ in range(126)] + [1]
_r0_sw = [_rmol.randrange(P) for _ in range(128)] + [1]
_as_sw, _bs_sw = _r0_sw, _r1_sw
for _isw in range(124):
    _as_sw, _bs_sw = _padd_h(_pmul_h([_rmol.randrange(P), 1], _as_sw), _bs_sw), _as_sw
assert _pdeg_h(_as_sw) == 252 and _pdeg_h(_bs_sw) == 251
_ab_be_b4 = _mol_stats["aborts_base_exit"]
assert _hgcd3_moller(_as_sw, _bs_sw, 252, 8, _mi_toy, 0, 7, True) == ("ABORT", -1, -1)
assert _mol_stats["aborts_base_exit"] == _ab_be_b4 + 1
_R_sw_un, _, _ = _hgcd3_moller(_as_sw, _bs_sw, 252, 8, _mi_toy, 0, 7, False)
_r0_sw_un = _padd_h(_pmul_h(_R_sw_un[0][0], _as_sw), _pmul_h(_R_sw_un[0][1], _bs_sw))
assert _pdeg_h(_r0_sw_un) == 128 == 2 * 64  # wraps X^{2M} into X^0 under mod X^{2M}-1 if unguarded!

# Bit-exact TRUE single-buffer in-place top-down outer-loop overwrite simulation (j=8, deg = 4*k + 17)
_k_td = (1 << 7) - 2; _M_td = 64; _deg_td = 4 * _k_td + 17; _L_lo = _deg_td - 2 * _k_td
_a_td = [_rmol.randrange(P) for _ in range(_deg_td)] + [1]
_b_td = [_rmol.randrange(P) for _ in range(_deg_td - 1)] + [1]
_Ro_td, _, _ = _hgcd3_moller(_a_td[_L_lo:], _b_td[_L_lo:], 2 * _k_td, 8, _mi_toy, 0, 6)
assert _Ro_td != "ABORT"
_exp_a = _padd_h(_pmul_h(_Ro_td[0][0], _a_td), _pmul_h(_Ro_td[0][1], _b_td))
_exp_b = _padd_h(_pmul_h(_Ro_td[1][0], _a_td), _pmul_h(_Ro_td[1][1], _b_td))
_buf_a = list(_a_td) + [0] * (_k_td + 2); _buf_b = list(_b_td) + [0] * (_k_td + 2)
_top0 = _padd_h(_mul2_h(_Ro_td[0][0], _buf_a[_L_lo:_deg_td + 1], _M_td), _mul2_h(_Ro_td[0][1], _buf_b[_L_lo:_deg_td + 1], _M_td))
_top1 = _padd_h(_mul2_h(_Ro_td[1][0], _buf_a[_L_lo:_deg_td + 1], _M_td), _mul2_h(_Ro_td[1][1], _buf_b[_L_lo:_deg_td + 1], _M_td))
assert len(_top0) <= 2 * _M_td and len(_top1) <= 2 * _M_td
for _ix in range(_L_lo, len(_buf_a)): _buf_a[_ix] = 0
for _ix in range(_L_lo, len(_buf_b)): _buf_b[_ix] = 0
for _ix, _vx in enumerate(_top0): _buf_a[_L_lo + _ix] = _vx
for _ix, _vx in enumerate(_top1): _buf_b[_L_lo + _ix] = _vx
_n_ch_td = (_L_lo + _k_td - 1) // _k_td
for _ci in range(_n_ch_td - 1, -1, -1):
    _lo = _ci * _k_td; _cl = min(_k_td, _L_lo - _lo)
    _ca_c = list(_buf_a[_lo:_lo + _cl]); _cb_c = list(_buf_b[_lo:_lo + _cl])
    _p0c = _padd_h(_pmul_h(_Ro_td[0][0], _ca_c), _pmul_h(_Ro_td[0][1], _cb_c))
    _p1c = _padd_h(_pmul_h(_Ro_td[1][0], _ca_c), _pmul_h(_Ro_td[1][1], _cb_c))
    assert len(_p0c) <= 4 * _M_td and len(_p1c) <= 4 * _M_td
    for _ix in range(_cl):
        _buf_a[_lo + _ix] = _p0c[_ix] if _ix < len(_p0c) else 0
        _buf_b[_lo + _ix] = _p1c[_ix] if _ix < len(_p1c) else 0
    for _ix in range(_cl, len(_p0c)): _buf_a[_lo + _ix] = (_buf_a[_lo + _ix] + _p0c[_ix]) % P
    for _ix in range(_cl, len(_p1c)): _buf_b[_lo + _ix] = (_buf_b[_lo + _ix] + _p1c[_ix]) % P
assert _ptrim_h(_buf_a) == _exp_a and _ptrim_h(_buf_b) == _exp_b

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 70 + 8 == 208 <= 256
assert 192 + 34 + 1 + 2 == 229 <= 256
assert 128 + 63 + 1 + 1 == 193 <= 256
assert 128 + 63 + 4 == 195 <= 256
assert 43 + 42 + 10 == 95 <= 256
assert 128 + 127 + 1 == 256 <= 256
assert 2 * 128 + 127 + 1 == 384 > 256
assert 156 + 15 <= 256
_ob_j0_zu_words = (_tw_save[7][1], _ozp_save[7], _tw_save[6][1], _ozp_save[6])
assert _ob_j0_zu_words == (1473, 1345, 641, 577) and sum(_ob_j0_zu_words) == 4036
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 729 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600 + 3200
    + sum(_ob_j0_zu_words) + _fermat_inv_w
    + (_opc.tot() + _opu.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1423648 < _code_regs_inlined == 1886688 < CODE_REGS
print(f"CLAIM_SYNC_OK={_claim_file.name}")
print(f"CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"GT69_96_SPARSITY=OK M_ACT_G={M_ACT_G} M_ACT_X={M_ACT_X} V27_INV=OK")
print(f"RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_fp2_f1.tot()+_fp2_f2.tot()+_op_c2.tot()},{_fp2_i1.tot()+_fp2_i2.tot()+_op_u2.tot()}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"LIN_R_MET=({_t1_r_mol_met:.4f},{(_op_rt2.tot()+_il_r)/_Mm_r:.4f},{(_op_rt1.tot()+_op_rov.tot())/_Mm_r:.4f},{_op_ro4_ch.tot()/_Mm_r:.4f},{_top_r_met:.4f})")
print(f"LIN_H_MET={_h_met}")
print(f"LIN_2D_NET=({_t1_m2_net/_Mm:.4f},{_t2_2d_net/_Mm:.4f},{_out3_2d_net/_Mm:.4f},{_out4_2d_net/_Mm:.4f},{_top_2d_net/_Mm:.4f})")
print(f"RO_FOLD4=({_op_rof_r4.tot()/_Mm_r:.4f},{_op_rof_m.tot()/_Mm:.4f})<=72 O2_TW48=({_opc_tw.tot()},{_opu_tw.tot()})<=4626 K43_NZ=({_op_k43_c.tot()},{_op_k43_u.tot()})<=9252")
print(f"DM_QR1=({_dm64_met:.4f},{_dm86_met:.4f})<=63 QHAT_MET={_qhat_met} B7_WC={_b7_wc}/EMP={_b7_emp_max}/ENV10={_b7_env10}<={node_D[7]} K3_43_257_B={K3_43_257_WORDS*32} SCHLUPF={_sw_tight}/{_sw_tot} UNWRAP3_OPS={_op_u3_chk.tot()} MOLLER_VERIFY=OK stats={ {k: v for k, v in _mol_stats.items() if k != 'mr_seen'} } MR_CHECKED={len(_mol_stats['mr_seen'])} CROSSING_Q_ABORT=OK TOP_DOWN_SIM=OK")
print(f"ARENA_PEAK={D_PEAK} OUT_PK={OUT_PK} ({OUT_PK/POOL_CAP:.4%}) HEADROOM={POOL_CAP-OUT_PK} ({(POOL_CAP-OUT_PK)/POOL_CAP:.4%}) EV={D_EV} SUB_COEF={SUB_COEF} SLAB_USED={slab_used} ({slab_used/SLAB_D:.2%}) CODE_REGS_USED={_code_regs_est}/{CODE_REGS} ({_code_regs_est/CODE_REGS:.2%}) INLINED={_code_regs_inlined} ({_code_regs_inlined/CODE_REGS:.2%})")
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"ALL CHECKS PASSED (r=21 R13): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, exact_marg={_exact_marg:.7f}, p_succ>0.39199, cnt1_k7={t_cnt1_k7+m_raw-20+_exact_marg:.5f}, cnt1_k6={t_cnt1_k6+m_raw-20+_exact_marg:.5f}")
```
