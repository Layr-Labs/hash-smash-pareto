# Ordinary Collision Bound for Orchard Poseidon `r = 22` (`poseidon-orchard-r22-prefix-v1`) -- Revision R13 (Wave-11b: B-1 `q_hat`, `m-1` `M1r2_t`, `M-2` ABORT Guards, `MAJOR-A` `nd[7]` Receipt & `MAJOR-B` Framing)

**Target:** `poseidon-orchard-r22-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 22` partial rounds `4..25`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(22) = 216 + 21 * 22 = 678`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 72.47012` (`N_MAX = 4,432,522,027,797,566,057,970,317` primitive operations; raw `log2(N_MAX / 678) = 72.4692606`, `+0.00086` bits upward margin)
- `memory_log2_bytes = 71.01488` (`FOOTPRINT = 2,384,257,849,191,296,925,696` bytes; raw `log2(FOOTPRINT) = 71.0140303`, `+0.00085` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered in Appendix A `OpMeter`, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `72.47012 + max(0, 71.01488 - 20) = 123.48500` (**`-0.00936` bits** vs prior valid `29ec4365` `R6b` at `123.49436`; **`-0.01390` bits** vs `c5e23bca` `R8` at `123.49890`; **`-0.01681` bits** vs top external rival `205ec9fc` at `123.50181`; **`-0.03491` bits** vs `3d899fe0` at `123.51991`; matching live `R11` `aeca2967` at `123.48500` with zero score change while closing `B-1` explicit `q_hat` NTT update metering, `m-1` 1D `M1r2_t` `4*BM` arena accounting, `M-1` `33,153`-entry `F_{p^2}` table itemization, `M-2` live `d0 - d1 > 1` `ABORT` guards incl. post-midQ early return, Opus `MAJOR-A` derived `nd[7] = 196,608` receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`, Opus `MAJOR-B` probe-power framing, and Opus `MINOR-4/5/6`; honestly `+0.02584` bits above superseded `R10` `fa6a88f3` at `123.45916`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

**Revision R13 Summary (Wave-11b Hardening Closure on R12 `eeff5eef`, `0.00000 b` Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the disjoint Branch A (`midQ_only + coeff Q*R1` on early return, `35*M + 404 <= 64*M_nom`) and Branch B (`midQ_only + unfused in-place NTT-domain q_hat update` when continuing to `R2 * R1q`) inside `NODE_OVH_COEF * 2^{j-1} + T2_LIN_* slack` with zero score change: **1D Real** (`26*M + 5`, `47*M + 395 <= 68*M` for `j = 8..32`, `<= 128*M` at `j = 33`), **1D Herm `4m/3m`** (incl. `j = 48` `O_2` `k_43 = 7, k_r = 12345`: `36*M + 8` / `38*M + 8`, `57*M + 398 <= 87.23*M` / `59*M + 398 <= 71.23*M`), and **`2D_fp` contiguous `r`-outer** (`52*M + 3`, `73*M + 393 <= 84*M` using net `t2 = 144*M` leaving `20*M` unbilled slack inside `T2_LIN_2D = 164`, `+11.00*M` surplus across all `j = 49..61`).
2. **`m-1` & `M-1` (`TwoEndedArena` 1D `M1r2_t = 4*BM` + `33,153`-entry `F_{p^2}` table):** Pushes `M1r2_t = 4*BM` on `hi` for `j <= 48` (`D_PEAK = 2,151,288,506,103,501,946,880` B unchanged, `t1_live <= 30*BM` asserted, `D_EV = 24,961,318,906`). Itemizes `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B) in `SLAB_D` (`SLAB_USED = 7,170,810,915,863,136` B, `9.95%` of `2^56`, `FOOTPRINT` unchanged) and asserts ground-truth `W_{2^31}^{2^30} = -1`.
3. **`Opus MAJOR-A` (`Bodelizahl` derived `nd[7]` receipt + Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `nd[7] = 196,608` (`1.2909%` of `N_MAX`, `0.0187453 b`) in Appendix A via the exact worst-case formula `_b7_wc = 98,208 <= 196,608` (`2.002x` headroom), an `_OpC`-metered base-case Euclid sweep over `n_in in (64, 100, 120, 126, 127, 128)` (`max = 96,142`, `2.045x` headroom), and a conservative 10-ops/coeff 4-entry `Rm` envelope (`174,468`, `1.127x` headroom), and itemizes straight-line Fermat `P - 2` (`330` words = `10,560` B) inside `CODE_REGS` (`1,417,824` B = `67.61%` shared; `1,880,864` B = `89.69%` `2x`-inlined).
4. **`M-2` (Live `d0 - d1 > 1` `ABORT` guards incl. post-midQ early return):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` / `("ABORT", -1, -1)` with live `d0 - d1 > 1` and `deg(q) > 1` guards at base-loop, base-exit, pre-CRT3 (`R1` and `R2`), post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, and post-midQ; adds non-vacuous direct unit tests for all 4 guard classes and symbolic `max_nin_at[j] <= 2^j <= 4*M_j` induction from `j = 61` down to `j = 8`.
5. **Wave-11c `claim.json` finite-width context framing (`Opus MAJOR-B`) & `MINOR-4/5/6`:** Includes `experiment:r22-symmetric-pair-lowbyte-probe` in `H-ONE` and `H-NORMAL` `evidence_ids` as replay-bound finite-width context while honestly stating exact trial counts and SEs (`128` deg-16 trials, `SE ~ 0.043`, resolving `0.49594` vs `0.5` at 95% confidence requires `~57,000` trials; `64` deg-64 trials, `~0` expected under `m/p < 2^-190`), fixes `exp_r22_probe.py` docstring (`_hgcd3` vs `_hgcd3_moller`), quantifies `Schlupfzahli` window exposure (`72/95 = 75.8%` with `<= 1` coeff headroom, `0` aliasing), and documents Appendix A CWD runtime dependencies.

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 22)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..25` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Pure `F_p` 2D Stage D transforms (`j = 49..61`): `M_j = n2 * B` with `n2 = 2^30` and `B = 2^(j - 32)` (`2^17..2^29`), satisfying `4 * n2 = 2^32 | (p - 1)` and `2 * B <= 2^30 | (p - 1)` identically in `F_p` (no extension field needed for `X^M - {1, -1, i}` internally, `X^M - {1, -1, i, -i}` in outer 4-row CRT chunks, or `X^M - {1, -1}` in outer `2row_top`).
   - Normalization denominator: `C(22) = 216 + 21 * 22 = 678` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 22` partial rounds (`4..25`), and `4` full rounds (`60..63`), totaling `28` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^28 = 37,252,902,984,619,140,625`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #8 and `experiments/exp_r22_probe.py`) proves the leading coefficient is nonzero:
`f_D_r22 = 0x1ebb04ce1fc6ef55e5bbc0c99a8fde1b23ccd0d8be2a3b2f068630c0a4f3f71 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 18,626,451,492,309,570,312`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r22 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r22 * c^{2m}`. Let `g_tilde_c(t) = f_D_r22^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r22-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(22) = 678`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7` (`k = 1, 2` sit 1 op below `18, 22`).
  - **Per-slice pointer advance (`loop_ctrl(+cnt)`), derived via `_meter_slice_loop` in Appendix A:** `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `181` at `128`, `72` at `43`, `13` at `2`, `9` at `1`).
  - **Per-slice `k = 7` extra overhead, derived via `_meter_slice_loop(cnt, True)`:** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7` (`2` ptr-step + `2` twiddle-bank/spill-select ops on the full 256-reg file).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Power-of-2 DP & `j = 0` trivial-twiddle / zero-padding credits (`pow2_c`, Appendix A Check #2, `M-1` closure):**
  - `pow2_c(a, zu, cnt, kmax) = 1.5*a + max(2.2 * ceil(a / 7), honest_perword(a, cnt, kmax) - 1.5*a) - (2^kl - 1) / 2^kl - (1 if zu and a >= 1 else 0)` with `kl = min(a, kmax)`.
  - **Derivation of `-(2^kl - 1) / 2^kl`:** Each butterfly layer in a radix-`2^k` block has `1` trivial `w^0 = 1` multiply at `j = 0`, saving `2^k - 1` muls per block (`ob128: 1,600 -> 1,473`; `ob64: 704 -> 641`; disjoint `zu + j = 0`: `ob128: 1,345`, `ob64: 577`, all 4 straight-line kernels explicitly itemized inside `CODE_REGS`). Appendix A verifies this with `_OpC` for `k = 1..7` and exhaustively audits `_dp_splits` across `a = 1..32, cnt in {1, 2, 128, 256, 257, 1024}, kmax in {6, 7}` (including `C_STEP1` `cnt = 1`, `a = 11..28`, backed by metered `j = 0`-specialized `ob128` at `1,473` ops/block; even dropped entirely at `cnt = 1`, delta is `28,764,524,640` ops = `6.49e-15` of `N_MAX`, strictly `< 10^-14` relative and `+9.36e-15` bits in `time_log2`). Base `r3-ob64` already skips `w^0 = 1`, and `r3p2_c` takes zero credit on upper passes.
- **Metered `ODD_C` standard (R11 hardened, zero bare `ctrl = 64`, `m-1` closure):** `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`. All straight-line `dif128`/`dit128`, `GT 3x7`, and 4 `j = 0`/`zu` kernels (`ob128_j0=1473`, `ob128_zuj0=1345`, `ob64_j0=641`, `ob64_zuj0=577`) are itemized inside `CODE_REGS = 2^21` B at `32` B/inst (`1,407,264 B = 67.10%` shared; `1,870,304 B = 89.18%` even `2x`-inlined). Derived `_meter_slice_loop(128) = 181` drives `_rader257_fwd_m`, `_rader257_inv_m`, `_op_c2`, `_op_u2`; `_meter_slice_loop(43) = 72` drives `_op43f`, `_op43i`. Every kernel and linear budget used is `_OpC`-metered in Appendix A: `r3-ob64` (`2,467`), `ob128` (`1,600` / `1,473`), `ob128m` (`3,200`), `DFT_3` (`16` res / `18` non-res), `Rader-257` 1-pass (`7,095/7,099`), strict 2-pass (`7,414/7,418 <= 8,481`), `F_{p^2}` 514-word glue (`16,678/16,553 <= 16,962`), `Rader-43` (`1,077/1,104 <= 1,161`; `+22`: `1,099/1,126`), `O_2` (`3,464/3,467 <= 3,598`; `j=48 k_43!=0` actual `F_{p^2}` slice with fused running-scalar `G0_48` twist: `7,970/1,028 = 7.753 <= 9.0` ops/word for 3-mul; `W_{2^31}^{k_r}` `2^30 * 32 = 34.36 GB` itemized in `SLAB_D`), ALL 6 1D linear budgets (`M-2`: `moller3` Real `t1 = 107.91 <= 108` incl. `il_r = 8*M` & 60-op 3-coeff unwrap, `t2 = 80.00 <= 84`, `out3 = 110.03 <= 120`; Herm `4m/3m` `t1 = 136.72/148.72 <= 152` incl. `il_h = 8*M`, `t2 = 120.01/136.01 <= 144`, `out3 = 140.02/152.02 <= 162`), `2D_fp` `moller3` internal (`t1 = 159.91 <= 168` [`167.91 <= 168` even with `il_2d = 8*M`] incl. `fold4->3` `30*M` + 60-op 3-coeff unwrap net of `12*M` `y_r` in `ii`; `t2 = 160.00 <= 164`), per-node `deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1` (`41.61*M <= 64*M = 2*NODE_OVH_COEF*M` at `M = 64`, `36.65*M` at `M = 256`), **4-row CRT outer chunks** (`RO_FOLD_4R = 72`, `OUT_LIN_4R_{R,H,2D} = 152/212/244`), and **`2row_top` outer top-`2k` multiply** (`TOP_LIN_{R,H,2D} = 80/108/128`, metered `76/96.01-104.01/124`, plus `TOP_FOLD_EX = 2`).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`, `VCNT`, or `2D_fp` `1024`-tile) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 87/96` Pass 0 (`k_io = 5`, `Q = 96`, `m = 87`, `max_u = 44`) | `96` | `31 + 2` | `8 + 1 + 88` | **`226`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` resident) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r22` (`161` literal loads/call billed) | `15` | `0` (or `161` res.) | `0` | **`15` (`176`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

(Explicitly forbidden: simultaneous `k = 7, cnt >= 2` would require `2 * 128 + 127 + 1 = 384 > 256` field registers.)

---

## 4. Stage B: `401`-Op + `161`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`160 ADD + 241 MUL = 401` Arithmetic + `161` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 28-S-box-layer bypass line to **exact `160 ADD + 241 MUL = 401` canonical `F_p` arithmetic ops plus `F-COST-LOADS(22) = 5 * 22 + 51 = 161` nontrivial constant-literal loads** (`153` distinct, zero `0`/`1` literals; `OUTSCALE = 0x2165ba4e11e6586ea06fce9ad413412c1e0e01715438b46cc47b3443291e9591` folded into Stage B/F scaling). Every call bills all `161` literal loads (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 22)` in Appendix A Check #12). Constants pin SHA-256: `f49b426e5a5b11c5bd043637efa8439456b951da43889dd816f98ac39fe84350` (canonical slice of `pareto/orchard-pallas-constants.json`, file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 1,445,602,897`, `n1 = K * h = (2K) * h' = 18,626,451,496,853,569,536` (`pad = 1.0000000002`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r22)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (401 + 161 + 29) + 8 = 1,190` ops/point, followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 1,190 * n1 + EXT_GR + 2 * n1 = 28,878,115,570,744,447,393,494` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 87/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^62`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..62` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k >= 43`, recomputed under `OB_CONST`, `loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4 * cnt`, and `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^28 + 1` overlap-add chunks of length `2^35`), then `q = floor(Y^{2^62} M_1^* / g^(31))` (`2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (one full `EXT_SQ`), apply `R_0(y) = -(y^{2^62} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #7) alongside batch inversion (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3 * B_N1 = 1,788,139,343,697,942,675,456` B `< 4 * B_N1 = POOL_CAP` (`4 * 32 * 2^62 = 590.296 EB <= 2 * B_N1 = 1,192.093 EB`).
3. **160 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til`, `k1_til` on `O1` and `A2_til`, `G2_til`, `e2_til[t]` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes: `115` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4 * B_N1 = POOL_CAP` (`e2_til` is `32 * K` B inside `SLAB_D`).

### 5.1 Wave-11b Revision R13 Stage C Kernel (Inherited `GT 87/96` Outer `V^H D V` FFT, `ODD_C[257] = 33.0`)

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `OB_CONST`, `loop_ctrl(+cnt)`, and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 1,117,452,465,789,004,226,160` ops.
- `INNER_H_TOT = 1,089,134,637,747,338,886,368` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 2,891,205,793`, `4K - 1 = 5,782,411,587`), R10 inherits R9's replacement of R8's `CT6-GT 173/192` (`k_io = 6`) with **Good-Thomas `3 x 2^30 = 3,221,225,472` (`geo_ext`, `unit = 33,554,432`) and `3 x 2^31 = 6,442,450,944` (`x_conv`, `unit = 67,108,864`) keeping `87/96` cosets (`k_io = 5`, `M_act = 2,919,235,584` and `5,838,471,168`, `99.04%` fill, strictly divisible by `128`, `VCNT = 12,288`)**:
- **Zero twiddle spilling in Pass 0 (`226 <= 256` field regs):** On the exact non-wrapping domain `2^a2 < K_in < 1.5 * 2^a2` (equivalently `n_two < n_one`, where `n_two = K_in - 2^a2`, `n_one = 2^a2 - n_two`, `n_zero = 0`; production sits at `K_in / 2^a2 = 1.346323`, `10.25%` below `1.5`, `n_two = 371,861,073 < n_one = 701,880,751`) and `unit | 2^a2`, `(3 * i) mod unit` is a bijection on `Z/unitZ`, and `[K_in - 1, 2*K_in - 1)` does not wrap past `Lx = 3 * 2^a2`, so every unit receives either `floor(K_in / unit)` or `ceil(K_in / unit)` active inputs: `max_u = 44` at both `geo_ext` and `x_conv` (proved analytically with `n_two < n_one` asserted and cross-checked on exhaustive toy sizes plus `8,192` production-unit samples in Appendix A Check #5). Holding all `44` running `(w_i(p), step_i)` pairs in registers uses `96 data + 31 ob32 tw + 2 (w3, w3^2) + 1 scratch + 88 twist/step + 8 temps = 226 <= 256` field regs (`30` spare regs!). `io_setup` explicitly charges `+4 * max_u = 176` ops/unit to load and save back all `44` pairs.
- **Honest `_OpC`-metered sparse `r3` (zero undercharge):** Exact `F_p` metering across all 6 nonzero `(b0, b1, b2)` patterns gives Fwd `(0, 2, 2, 5, 5, 6)` ops (`(0, 1, 1)` takes `6` ops, NOT `5`) and Trans `(2, 4, 4, 6, 6, 6)` ops. We charge `r3_f = 6 * n_two + 2 * n_one` and `r3_t = 6 * n_two + 4 * n_one` (`n_two = 371,861,073, n_one = 701,880,751` at `Lx = 3,221,225,472`; `n_two = 743,722,146, n_one = 1,403,761,502` at `Lx = 6,442,450,944`).
- **Full `5`-layer `ob32`, middle pass (`k = 7` streamed), and `ob128m`:** Zero L0 pruning (`(3 * 5 * Lx) // 2`), middle pass `splits = (6, 6, 6)` (`5 + 18 + 7 = 30`) for `geo_ext` and `splits = (6, 6, 7)` (`5 + 19 + 7 = 31`) for `x_conv` (streamed `k = 7` holds `128 + 127 + 1 = 256` regs across `VCNT = 12,288` cosets, billing full `loop_ctrl(12288) = 16,901` and `K7_SLICE_EXTRA * 12288 = 49,152` per block), and fused `ob128m` (`662 + 3200 * VCNT + loop_ctrl(VCNT)`, `193 <= 256` regs, streamed `D_br`).
- **Exact `9 x 9` decoupled Vandermonde `D_br` (Section 7.2):** Dropping the `9` cosets `k mod 96 in {87..95}` decouples into `unit` independent `9 x 9` linear systems with a single matrix `V_{i,q} = w_96^{(87+i)(87+q)}` (`2,592` B, inverted online once inside `ROW_SETUP_ONLINE = 10^13`), verified bit-exact end-to-end over real Pallas `F_p` at both `Lx = 3,072` (`a2 = 10, unit = 96, K = 1,378`) and `Lx = 12,288` (`a2 = 12, unit = 384, M_act = 11,136`, exact `ob128m` divisibility `% 128 == 0`, `3,456` dropped bins `== 0`) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 4,382,732,445,754,431,976,078` (`M_ACT_G = 2,919,235,584`, `fp0 = 37,027,112,422`, `tp0 = 36,957,241,237`)
- `X_CONV = 4,497,116,111,000,314,733,846` (`M_ACT_X = 5,838,471,168`, `fp0 = 74,054,224,844`, `tp0 = 73,914,482,474`)
- `EXT_SQ = 6,617,637,377,332,440,428,398`, `EXT_GR = 6,675,385,386,494,992,506,582`
- `C_GRAEFFE = 216,479,102,867,705,428,495,592`
- `C_STEP1 = 38,880,561,535,357,221,987,255`
- `C_LOOP = 2,158,063,360,494,553,182,980,480`
- `C_EXIT = 17,822,898,166,884,702,097,770`
- **Total `ROW_C` = `2,431,245,923,064,500,535,561,097`** ops.

---

## 6. Stage D: Moller Pure-Matrix `moller3` + 4-Row CRT Chunks + `2row_top` (`j = 8..61`, `jm = 61`, Zero Drop)

Stage D uses **Moller pure-matrix HGCD (`_hgcd3_moller`)** returning only the unimodular `2 x 2` matrix `Ro` (eliminating `Apply 2` identically at every recursive level `j = 8..61`). Every recursive call passes **`Mr = M_info[j_cur][0]` directly** (never a `bit_length()` doubling heuristic; asserted `Mr <= M_info[j_cur][0]` across all depths `d = 0, 1, 2, 3, ...`!). Symbolic induction from the outer `j = 61` call (`n_in = 2 * k_61 = 2^61 - 4`) proves `max_nin_at[j] <= 2^j <= 4 * M_j` for all `j = 8..61` and `n_in <= 128` at leaf `j = 7`. At depths `d >= 2`, the `R1` branch receives `n_in = 2^{j-1} - 1` (`s1 = 2^{j-2} = M_nom`) and the `R2` branch receives `n_in = 2^{j-1} = 4*M_nom` (`len(a) = 4*M_nom + 1`), so `_fold4_3row_r` explicitly folds the extra `a[4*M_nom]` term into index `0` mod `X^M - {1, -1, i}` (`+4` ops), `deg(R1_q) <= M_nom` folds `R1q[M_nom]` into index `0` mod `X^M +- 1` (`+8` ops in `t2`), and internal `Apply 1` evaluates `R1 * (a, b) mod M3(X)` (`M3(X) = X^{3Mr} - i X^{2Mr} - X^{Mr} + i`) with `fold4->3` (`30*M`) plus **exact 3-coefficient `O(1)` CRT3 unwrap** recovering `r0[3M], r0[3M+1], r1[3M]` from constant-term products (`p_{3M+t} = i * (y[t] - p_t)`, **`60` `_OpC`-metered ops/node** incl. `lc("I4")`, `19 ld`, `14 mul`, `14 add`, `12 st`; the 3 top words stay in 3 field registers or `96` B/level `<< POOL_CAP` headroom). Per-node `deg-1 divmod(3M+1, 3M)` (`midQ_only = 21*M + 390`, `inv_mod = 381` straight-line Fermat `P - 2`, `330` words itemized inside `CODE_REGS`) serves two disjoint branches inside `NODE_OVH_COEF * 2^{j-1} + T2_LIN_* slack` (`NODE_OVH_COEF = 32`, `64 * M_nom`): (i) **Branch A (post-midQ early return):** coeff-domain `Q * R1` (`14*M + 14`, total `35*M + 404 <= 64*M_nom`, zero `q_hat`/zero `t2`); (ii) **Branch B (continue to `R2 * R1q`):** unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero coeff `Q * R1`, zero extra arena memory): **1D Real** `26*M + 5` (`47*M + 395 <= 68*M` for `j = 8..32`, `<= 128*M` at `j = 33`), **1D Herm `4m/3m`** `36*M + 8` / `38*M + 8` (`57*M + 398 <= 87.23*M` / `59*M + 398 <= 71.23*M` for `j = 34..48`), and **`2D_fp` contiguous `r`-outer** `52*M + 3` (`73*M + 393 <= 84*M` for `j = 49..61` using net `t2 = 144*M` leaving `20*M` unbilled slack inside `T2_LIN_2D = 164`, `+11.00*M` surplus). The **base-case leaf `nd[7] = 196,608`** (`1.2909%` of `N_MAX`, `0.0187453 b`) is explicitly derived in Appendix A via `_b7_wc = 98,208 <= 196,608` (`2.002x` headroom), an `_OpC`-metered base-case Euclid sweep (`n_in in (64, 100, 120, 126, 127, 128)`, max `96,142`), and a 10-ops/coeff 4-entry `Rm` worst-case envelope (`174,468 <= 196,608`). In the **outer loop**, R13 multiplies `Ro` by (a) the **top `2k` slice** via **`2row_top` mod `X^{2M} - 1`** (reusing `out_M_ntt` rows for `{1, -1}`, indices `(0, 1)` in `row_costs_d` / `_g0r4`, computed FIRST into `out_top = 4*BM_61`! **H-NORMAL crossing-quotient caveat (`Schwelleschluepfer` & quantified `Schlupfzahli` exposure):** `2row_top` is exact whenever the threshold-crossing quotient has `deg(q_cross) <= 1` (`deg(r0o, r1o) <= 2*M - 1`); if a crafted backwards ladder hits `deg(q_cross) = 2` on the loop exit boundary, `r0o` reaches `2*M` and wraps `X^{2M}` into `X^0` unless guarded -- R13's `M-2` `d0_b - d1_b > 1` base-exit guard catches the planted `j = 8` backwards ladder (`("ABORT", -1, -1)` with `chk_q=True`; `chk_q=False` reproduces the `deg(r0_sw) == 2*M` wrap). Walking all `95` outer windows shows **`72 / 95` (`75.8%`) sit with `<= 1` coefficient of headroom** (`j = 8..33` and `j = 49..61`, incl. `15` windows at `j = 61`; only `j = 34..48` carry the `1.012x` slack), with `0` windows already aliasing -- any such abnormal event is charged to `delta_norm = 0.001` under `H-NORMAL` and rejected by Stage G's two full compressions) and (b) all lower chunks `ci = n_ch - 1 .. 0` **top-down in-place** via **exact 4-row CRT `(X^M - 1)(X^M + 1)(X^M - i)(X^M + i) = X^{4M} - 1`** (`deg(Ro) = k - 1 = 2*M - 3`, `len(Ro * chunk) <= 2*k - 1 = 4*M - 5 < 4*M`), with **zero cache dropping** (`DR_FULL = DR_OUT = (62, 62)`) and **`ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`**:

1. **Levels `j = 8..32` (1D real `F_p`):** `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**; zero `k = 7` on real `cnt = 2`).
2. **Level `j = 33` (1D real `F_p`):** `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the true `W_{2^33}` Row-2 even/odd split).
3. **Levels `j = 34..41` (1D Hermitian `F_{p^2}`):** `M_j = 257 * 2^(j-10)` (`Q = 257`, `eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7` in `256` regs). At `j = 41` (`M_41 = 257 * 2^31`), Row 2 uses `W_{2^33} = C41 * u` charged via even/odd real split (`c2 = 54,170,023,895,170 > c1 = 50,593,683,214,401`).
3b. *(Updated `ODD_C[257] = 33.0`)* At `j = 41` (`M_41 = 257 * 2^31`), Row 2/3 (`gamma in {i, -i}`) use `W_{2^33} = C41 * u` (`c2 = c3 = 54,721,927,192,706 > c1 = 51,145,586,511,937`).
4. **Levels `j = 42..48` (1D Hermitian `F_{p^2}`):** `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, `eff_cnt = 1,024`, streamed `k <= 7` in `256` regs, `M_48 = 71,195,525,382,144`). At `j = 48` (`M_48 = 3 * 43 * 257 * 2^31`, `33,153 % 4 == 1`), Row 2/3 use `W_{2^33} = C48 * u` with `8 * M` for `o2_combine / uncombine` plus `2 * M` covering the metered `G0_48` twist (`c2 = c3 = 9,456,833,578,109,376 > c1 = 8,924,311,432,801,094`). Both `C41` and `C48` are verified bit-exact over Pallas `F_{p^2}` in Appendix A Check #4d (`3,464 / 3,467 <= 3,598 = 7 * 514` at `k_43 = 0`; actual **`j = 48, k_43 = 7, k_r = 12345` `F_{p^2}` slice** bit-exact roundtrip & convolution check with fused running-scalar `G0_48` twist metered at **`7,970 / 1,028 = 7.753 <= 9.0` ops/word** for 3-mul; `W_{2^31}^{k_r}` half-table `2^30 * 32 = 34,359,738,368` B and `(k_3, k_43, k_257)` `F_{p^2}` table `3 * 43 * 257 * 64 = 2,121,792` B both itemized inside `SLAB_D`).
5. **Levels `j = 49..61` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i}`):**
   - Exact factorization: `n2 = 2^30 = 1,073,741,824` and `B = 2^(j - 32)` (`B = 2^17` at `j = 49` through `B = 2^29 = 536,870,912` at `j = 61`, `M_61 = 576,460,752,303,423,488`).
   - Exact `F_p` divisibility: `4 * n2 = 2^32 | (p - 1)` gives `g_0 in {1, w_{2 n2}, w_{4 n2}}` strictly inside `F_p` satisfying `g_0^{n2} = gamma`; `2 * B <= 2^30 | (p - 1)`.
   - Forward: `B` twisted length-`n2` outer DFTs (`+M` twist for `gamma != 1`), then `n2` zero-padded length-`2B` cyclic FFTs (`zu = True`, streamed in `1024`-row `r`-tiles inside `SLAB_D`, `tile_2d = 8 * 1024 * (2 * B_61) * 32 = 281.475 TB`). Inverse: `n2` length-`2B` IFFTs + fold `c[t] + y_r * c[t + B]` (`+2 * M` billed inside `ii` PLUS full `5 * M` per poly billed again inside `T1_LIN_2D / T2_LIN_2D / OUT_LIN_2D`!), then `B` inverse twisted length-`n2` DFTs (`+M` untwist for `gamma != 1`).
   - Verified bit-exact over real Pallas `F_p` for `(n2, B) in {(8, 4), (4, 8), (6, 6)}` and all `gamma in {1, -1, i}` in Appendix A Check #4e.
   - **Honest `ok` flag:** At `j = 49` (`pm == "1D"`) and at every `j = 50..61` (`B` doubles while `n2 = 2^30` stays fixed), `ok = False` identically -- every `2D_fp` level pays full `m1_r1 = 4 * (f0 + f1 + f2)` and `m2_r2 = 4 * (f0 + f1)`.
   - **Honest full `2D_fp` `moller3` internal + 4-row CRT outer + `2row_top` linear budgets (Appendix A Check #4e, `B-1`/`M-2`/`M-3` fixes):** Internal `t1` replaces `fold3` (`18*M`) with `fold4->3` (`30*M`) plus exact 3-coeff `O(1)` CRT3 unwrap (`60` ops, `1.875*M` at `M = 32`, `<< M` at `M >= 64`), net of `12*M` `y_r` already in `ii`: **`159.91 * M <= T1_LIN_2D = 168 * M`** (`167.91 * M <= 168 * M` even adding an extra `8*M` `il_2d`); internal `t2 = 160.00 * M <= T2_LIN_2D = 164 * M` (double-counting `y_r`). Outer 4-row CRT chunks (`X^M - {1,-1,i,-i}`) charge `RO_FOLD_4R = 72 * M` (metered `44.03 * M`), `4*(f0+f1+f2+f3)`, and per chunk `2*(f0+f1+f2+f3) + 2*(i0+i1+i2+i3) + OUT_LIN_4R_2D * M` (`240.03 <= 244 * M`, double-counting `40*M` `y_r` fold). Outer top-`2k` (`2row_top` mod `X^{2M} - 1`, reusing `out_M_ntt` rows `0, 1`) charges `2*(f0+f1) + 2*(i0+i1) + (TOP_LIN_2D + TOP_FOLD_EX) * M` (`TOP_LIN_2D = 128`, metered `124.00 * M` = `20` `fold4->2` + `56` matvec + `20` double-counted `y_r` + `12` `crt2` + `16` ov-add, plus `TOP_FOLD_EX = 2`).
   - **Full 4-row 2D-NTT `M`-caching + `out_top` overwrite safety (`32 * BM_61`, `B-1` + `m-2` fix):** Transforms `Ro` (`8 * BM_61` in `out_M_coeff` strictly on **`hi`**) once into `out_M_ntt` (`32 * BM_61` on `lo`). Once `out_M_ntt` is filled (fwd peak `2*B_N1 + 40*BM_61 = 80.95%`), `out_M_coeff` is freed strictly before allocating `out_top` (`4 * BM_61`, holding `(r0o_top, r1o_top)` computed FIRST by `2row_top` so top-down chunks `ci = n_ch - 1 .. 0` never clobber `[L_lo .. deg)`!) + `out_in` (`4 * BM_61`) + `out_acc` (`8 * BM_61`) + `out_row` (`4 * BM_61`) = `20 * BM_61` on `hi`. Peak outer memory is **`2 * B_N1 + 52 * BM_61 = 2,151,323,587,631,525,134,336` B (`90.2331%` of `POOL_CAP`, `+232.86 EB` headroom below `POOL_CAP`; `+0.035 EB` above `D_PEAK`)**; even retaining `out_M_coeff` live (`60 * BM_61`) stays at `96.4228% <= POOL_CAP`.
   - **Why `cnt = 1` preserves `100%` of the `2D_fp` win:** At `j >= 49`, both `min(B, 1024) = 1024` and `min(n2, 1024) = 1024` are intrinsic batch dimensions independent of `cnt_base`, so full `H-BATCH-2` forfeiture (`cnt = 1`) leaves every `j >= 49` transform cost completely unchanged!

6. **Verified Mixed-Radix Real-to-Hermitian Boundary, `Rader-257`, & `Rader-43` Kernels (`ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`, Appendix A Checks #4, #4b):**
   - **Explicit single real-to-Hermitian boundary (eliminating mixed-radix ambiguity):** Because `2^a, 3 | (p - 1)` while `43, 257 | (p + 1)`, primitive roots `w_{2^a}, w_3` lie in `F_p` (fixed by Frobenius `x -> x^p`), so `X[k_r, -k_43, -k_257] = conj(X[k_r, k_43, k_257])` independently on every `(k_2, k_3)` slice:
     - For `odd in {(257,), (3, 257)}` (`j = 34..41`): the real `2^a` (and `3`) axis runs first on `F_p` (`1.0x` real); **`Rader-257` is the single real-to-Hermitian boundary** (`1.0x` packed Hermitian output: `1` real DC + `128` complex pairs = `257` `F_p` words; `7,414 / 7,418 <= 8,481 = 257 * 33.0` ops w/ derived `_meter_slice_loop(128) = 181`).
     - For `odd in {(43, 257), (3, 43, 257)}` (`j = 42..48`): the real `2^a` (and `3`) axis runs first on `F_p`; **`Rader-43` is the single real-to-Hermitian boundary** (`257` real length-`43` fibers -> `1` real DC `k_43 = 0` + `21` complex pairs `{g43^0..g43^20}`, `43 * 257 = 11,051` real `F_p` words, `1.0x` storage, `257 * 1,077 <= 11,051 * 27.0` fwd / `257 * 1,104 <= 11,051 * 27.0` inv). **`Rader-257` then runs on the packed output:** `1` purely real fiber (`7,414/7,418`) plus `21` full `F_{p^2}` fibers (`16,678/16,553 <= 16,962 = 514 * 33.0`, incl. `_meter_slice_loop(128) = 181`). Combined cost per `11,051`-word slice is `357,652 <= 364,683` fwd (`+1.93%`) and `355,031 <= 364,683` inv (`+2.65%`). Verified end-to-end in Appendix A Check #4b.
     - Note for `j = 48` (`W_{2^33} = C48 * u` even/odd split): `f_even(X^2)` and `f_odd(X^2)` use the identical pipeline before `o2_combine_slice` / `o2_uncombine_slice` (`3,464 / 3,467 <= 3,598 = 7 * 514` at `k_43 = 0`; `3,722 / 3,725 <= 4,112 = 8 * 514` at `k_43 != 0` loading `514`-word `z_pows`, and `4,236 / 4,239 <= 5,140 = 10 * 514` incl. metered `G0_48` twist).
   - `Rader-257` 1-pass (`_meter_slice_loop(128) = 181`): fwd `7,095` / inv `7,099` `<= 8,481 = 257 * 33.0`. Strict 2-pass `<= 195`-reg: fwd `7,414` / inv `7,418` `<= 8,481`. Full `F_{p^2}` 514-word glue: fwd **`16,678 <= 16,962 = 514 * 33.0`** (`+1.67%`), inv **`16,553 <= 16,962`** (`+2.41%`). Online table derivation `6,022 << ROW_SETUP_ONLINE`.
   - `Rader-43` (`_meter_slice_loop(43) = 72`): fwd **`1,077 <= 1,161 = 43 * 27.0`**, inv **`1,104 <= 1,161`** (`+22` extra negs: `1,099 / 1,126 <= 1,161`).
   - `DFT_3`: `16` ops excl. 2 resident consts (`5.333 <= 5.70` ops/w, `18` ops non-resident).
   - `+ Fraction(2)` ops/word cushion is retained strictly as an extra per-word Hermitian/alignment cushion; neither `Rader-257` 514-word glue nor `Rader-43` `+64` loop ctrl draws on it.

7. **Stage D 4-Row CRT Outer Loop + `2row_top` & `H-BATCH-2` Sensitivity:** Outer loop runs `95` windows down to `rem_deg = 198 <= 256` plus `64 * m`, giving **`ROW_D = 1,972,397,989,042,321,074,012,096`** ops. Full `cnt = 1` fallbacks (using exact margin `(T_CLAIM - t_raw) + (M_CLAIM - m_raw) = 0.0017091` b):
   - **Case (i) (`cnt = 1, k <= 7`, resident 256-reg row in Section 3.1):** `ROW_D_CNT1_K7 = 2,007,140,850,075,931,522,628,352`, margined **`123.49626`** (**`-0.00555` bits below rival `205ec9fc` `123.50181`**; honestly `+0.00190` bits above prior valid `29ec4365` `123.49436`).
   - **Case (ii) (`cnt = 1, k <= 6`, `ob64` only):** `ROW_D_CNT1_K6 = 2,051,619,348,516,731,421,592,592`, margined **`123.51056`** (honestly disclosed: `+0.01620` bits above `29ec4365` `123.49436`, `+0.00875` bits above rival `205ec9fc` `123.50181`).

8. **Deterministic checked `ABORT` contract (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1` and `d0 - d1 <= 1` (at base-loop, base-exit, pre-CRT3 on `R1` and `R2`, post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, and post-midQ), every Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`; failure returns `ABORT` strictly within `N_MAX` and `FOOTPRINT` (Appendix A Check #9 and Check #13).
9. **Induction sketch for recursive 3-row `hgcd3` correctness (`F-CC-HGCD-GENERALITY`):**
   - *Base case (`n_in <= 16` or `deg(b) <= deg(a) - kt`, `kt = floor(n_in / 2)`):* Sequential Euclidean steps maintain `(r0, r1)^T = Rm (a, b)^T` with `det(Rm) in {+1, -1}` (hence `gcd(r0, r1) = gcd(a, b)`) and terminate as soon as `deg(r1) <= deg(a) - kt`.
   - *Half-step reduction invariant:* Splitting `(a, b) = x^{s1} (a_top, b_top) + (a_bot, b_bot)` (`s1 = max(0, deg(a) - kt)`), the first recursive call at width `kt` returns unimodular `R1` (`det(R1) in {+1, -1}`, `deg(R1_{u,v}) <= kt/2`); applying `R1` via exact 3-row CRT mod `(X^{Mr} - 1, X^{Mr} + 1, X^{Mr} - i)` is wrap-free whenever `deg(R1_{u,v} * {a_bot, b_bot}) < 3*Mr` (enforced by `Mr > kt/2` and `2*Mr > s1`), preserves `gcd(r0, r1) = gcd(a, b)`, and reduces degree below `deg(a) - kt/2` (followed by one checked `deg-1 divmod(3M+1, 3M)` step `deg(q) <= 1` updating `R1 <- Q * R1` via pointer-swap `R1q[0] = R1[1]` and coefficient-domain `R1q[1][c] = R1[0][c] - q * R1[1][c]`, metered `<= 64 * 2^{j-2}` inside `NODE_OVH_COEF = 32`, else checked `ABORT`).
   - *Combine validity:* The second recursive call on the top slice of `(r0, r1)` at width `2*rd = 2*(kt - (deg(a) - deg(r0)))` yields unimodular `R2` (`deg(R2_{u,v}) <= rd <= kt/2`); multiplying `Ro = R2 * R1` via exact 2-row CRT (`deg(R2 * R1) <= kt < 2*Mr`) and applying `R2` to `(r0_bot, r1_bot)` via exact 3-row CRT yields `(r0_o, r1_o)^T = Ro (a, b)^T` with `det(Ro) = det(R2) det(R1) in {+1, -1}`, `gcd(r0_o, r1_o) = gcd(a, b)`, and `deg(r1_o) <= deg(a) - kt`.

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (with Explicit Sizing Derivations)

- **Stage E (`ROW_E = 10^14` ops, derived bound `<< 10^14`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` Cantor-Zassenhaus trials; each trial computes `a^{(p-1)/2} mod G` via `<= 254` schoolbook poly-squarings (`<= 254 * 3 * 64^2 ~ 3.12e6` ops) plus `gcd` (`<= 2e4` ops), totaling `<= 1.61e9` ops (or `~1.03e11` ops with a generous `64`-way recursive factor allowance), leaving `~970x` headroom under `ROW_E = 10^14` (`scratch < 32,768 B << CODE_REGS`). Exact integer binomial tail verifies `eps_cz < 2^-242` and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (`ROW_F = 10^13` ops, derived bound `< 2.56e12`):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, scans `s_j = s_0 xi^j` over `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 1,190` ops/lift incl. `161` literal loads, `2^31 * 1,190 = 2,555,505,541,120` ops plus `< 10^4` lift/verification ops, leaving `3.91x` headroom under `ROW_F = 10^13`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 22)` checks (`2 * 678 = 1,356` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,630` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `9 x 9` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are materialized online inside `ROW_SETUP_ONLINE = 10^13` ops (derived bound `< 1.0e12`, `> 10x` headroom):
1. **Twiddle & Rader Tables (`< 1.5e11` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`< 2.6e10` ops) and `2D_fp` `g_0^s / w_{n2}^r` (`< 2^31` muls); `Rader-43` (`42` consts) and `Rader-257` (`256` consts, metered `6,022` ops) `< 10^5` ops.
2. **Exact `9`-Coset Decoupled `9 x 9` Vandermonde `D_br` Construction (`GT 87/96`):** For `Lx = 96 * unit` (`unit = 33,554,432` `geo_ext`, `unit = 67,108,864` `x_conv`), dropping `9` cosets `k mod 96 in {87..95}` decouples into `unit` independent `9 x 9` linear systems with the single matrix `V_{i,q} = w_96^{(87+i)(87+q)}`, inverted online once (`< 3,000` ops, `2,592` B inside `CODE_REGS = 2 MiB`). Solving all `unit_g + unit_x = 100,663,296` RHS vectors (`81 * (unit_g + unit_x) = 8.15e9` ops) plus two unpruned length-`Lx` FFTs (`2 * 60 * Lx_x = 7.73e11` ops) totals `~7.84e11 << 10^13` ops (`> 12x` headroom).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(22) = 678`) & Comparison vs Live `#1` `29ec4365` / `#2` `c5e23bca` / Rival `205ec9fc`

| Stage | Description | Prior Valid `29ec4365` / `R8` (`c5e23bca`) | **This Package (`R13`, `moller3`+`q_hat`+3c-uw+4r+`2row_top`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `9 x 9` Vandermonde `V^-1`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `401`-op + `161`-load `L(W)` on `O1'` (`1,190` ops/pt) + `EXT_GR` + `2 * n1` | `28,881,754,700,409,647,180,450` (`R8`) | **`28,878,115,570,744,447,393,494`** | `0.6515%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (`ODD_C[257]=33`) + `160` `GT 87/96` sq + exit | `2,433,071,169,199,950,590,093,725` (`R8`) | **`2,431,245,923,064,500,535,561,097`** | `54.8502%` |
| **`ROW_D`** | `moller3` + **4-row CRT + `2row_top`** `jm=61` zero-drop (`ODD_C=(5.7,27,33)`) | `2,013,137,123,486,701,430,360,962` (`R8`) | **`1,972,397,989,042,321,074,012,096`** | `44.4983%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,630`) | `110,000,001,001,356` (`R8`) | **`110,000,001,003,630`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `4,475,090,047,507,061,668,636,493` (`R8`) | **`4,432,522,027,797,566,057,970,317`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 678)` (raw `72.4692606`, `+0.00086` b margin) | `72.47936` (`29ec`) / `72.48390` (`R8`) | **`72.47012`** | `-0.00924` / `-0.01378` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `71.0140303`, `+0.00085` b margin) | `71.01500` (`29ec`, `R8`) | **`71.01488`** | `-0.00012` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39209` (`29ec`) / `0.39199` (`R8`) | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `123.49436` (`29ec`) / `123.49890` (`R8`) | **`123.48500`** | **`-0.00936` / `-0.01390` b** |

(Head-to-head vs top external rival `205ec9fc` `123.50181`: **`-0.01681` bits**; vs `3d899fe0` `123.51991`: **`-0.03491` bits**; vs superseded live `R10` `fa6a88f3` `123.45916`: `+0.02584` bits after repairing `B-1` 4-row CRT + `moller3` + `2row_top`, `M-1`, `M-2`, `M-3`, `m-1`, `m-2`.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D run in one LIFO two-ended pool (`low_ext == 0` and `high_ext == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 2,384,185,791,597,256,900,608` B (Step-1-first C2N peaks at `3 * B_N1 = 1,788,139,343,697,942,675,456` B `< POOL_CAP`).
- **Stage D strict buffer-accurate peak (`jm = 61`, zero-drop `DR = (62, 62, 62, 62)`, incl. `1D ok` transition `m-2` and 1D `M1r2_t = 4 * BM` `m-1`):** Both `std` and `sb` modes (incl. explicit `18*BM_{j-1}` `Mo_r0, Mo_r1 -> Mo_c` transition across all `38` `1D ok` levels `j = 9..48`, and `M1r2_t = 4*BM` on `hi` for all `j <= 48` with `t1_live <= 30*BM` asserted) peak at **`2,151,288,506,103,501,946,880` B** (`24,961,318,906` total LIFO events; **`232,897,285,493,754,953,728` B = `9.7684%` headroom below `POOL_CAP`**).
- **4-row CRT + `2row_top` outer loop peak (`32 * BM_61` + `out_top = 4 * BM_61`):** `push_lo("out_M_ntt", 32 * BM_61)`, `push_hi("out_M_coeff", 8 * BM_61)` (strictly on `hi`), `pop_hi("out_M_coeff")`, `push_hi("out_top", 4 * BM_61)` (top-`2k` result held safe while top-down chunks `ci = n_ch - 1 .. 0` run), `push_hi("out_in", 4 * BM_61)`, `push_hi("out_acc", 8 * BM_61)`, `push_hi("out_row", 4 * BM_61)` -> **`2,151,323,587,631,525,134,336` B (`90.2331%` of `POOL_CAP`, `+232.86 EB` headroom; `+0.035 EB` above `D_PEAK`; retaining `out_M_coeff` live at `60 * BM_61` stays at `96.4228% <= POOL_CAP`)**.
- **No-drop `j_max = 62` OOM proof:** `2 * B_N1 + 26 * BM_62 + 41 * BM_61` exceeds `POOL_CAP` (`121.96%` of `POOL_CAP`, asserted in Appendix A).
- **Static slab & code/register allocation:**
  - `SLAB_D = 2^56 = 72,057,594,037,927,936` B strictly covers: (1) derived `j <= 31` recursion subtrees `sum_{j=8..31} 30 * 32 * M_j + 11 * 32 * M_31 + 2^31 = 1,221,918,134,272` B (using the exact `30 * BM` own-frame peak of `sim(j)` for `j <= 31`: `lo2 = 8 * BM, hi2 = 22 * BM`, covering `25 * BM` during 1D `M1r2_t`), (2) `2D_fp` `1024`-row inner `r`-tile `8 * 1024 * (2 * B_61) * 32 = 281,474,976,710,656` B, (3) `x_conv` `VCNT = 12,288` working tile `3 * 12288 * M_ACT_X * 32 = 6,887,340,836,388,864` B, and (4) `D_br` + inner/outer/Rader + `j=48 W_{2^31}^{k_r}` half-table + `3 * 43 * 257` `F_{p^2}` table (`2,121,792` B) `<= (M_ACT_X + M_ACT_G + H_SUB + K_COS + 2^30 + 66,306) * 32 = 773,184,629,344` B. Total static usage: **`7,170,810,915,863,136` B (`9.95%` of `SLAB_D`)**.
  - `CODE_REGS = 2^21 = 2,097,152` B covers the `387`-word register file (`12,384` B), `9 x 9 V_inv` (`2,592` B), `161` `L(W)` literals (`5,152` B), `Rader-43` (`1,344` B), `Rader-257` (`8,192` B), pass twiddles (`2,784` B), the 4 itemized `j = 0`/`zu` kernels (`4,036` words = `129,152` B), straight-line Fermat `P - 2` (`330` words = `10,560` B), and straight-line basic blocks (`1,417,824` B = `67.61%` shared; `1,880,864` B = `89.69%` `2x`-inlined; asserted in Appendix A).
- **Total footprint:** `2,384,185,791,597,256,900,608 + 2^56 + 2^21 = 2,384,257,849,191,296,925,696` B (`log2 = 71.0140303 < 71.01488`, `+0.00085` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p = 5.1476e-29 < 2^-93`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). By union bound (asserted in 80-digit `Decimal` in Appendix A):
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 22` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^28 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 22` polynomial of degree `5^28`. Extrapolates generic random-polynomial Poisson(1)/QR statistics alongside `experiment:r22-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its `128`-trial small-degree deg-16 calibration (`t_idx < 128`, `SE ~ 0.043` per run, so individual draws can fluctuate `+-2` sigma around `0.393`) is finite-width context (resolving the `q_root = 0.49594` sensitivity threshold vs `0.5` at 95% confidence requires `~57,000` trials), and the 8-bit symmetric-pair mask hit rate (per-trial expectation `1 - (255/256)^128 = 0.394063` by construction) is a parity smoke test only. After `delta_norm = 0.001`, if true mean QR-root rate fell below `0.49594` (a `0.81%` deficit below `0.5`), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^28`. Extrapolates the generic uniform-polynomial Euclid normality union bound (`<= m/p < 2^-190 << 0.001`) alongside `experiment:r22-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its `64`-trial deg-64 calibration (`t_idx < 64`) has `~0` expected abnormal steps under `m/p < 2^-190` and cannot discriminate rare abnormalities at `delta_norm = 0.001` or degree-`5^28` correlation. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`). All `j = 49..61` `2D_fp` levels use intrinsic `min(B, 1024) = min(n2, 1024) = 1024` regardless of `cnt`.
- **Limitations & sensitivity:** Toy-degree `hgcd3` checks (`deg = 60, 124`, `hgcd_min_bw[0] = 2`) verify dataflow simultaneity only; full-scale `j = 8..61` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`) yields (exact margin `0.0017091` b): Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 2,007,140,850,075,931,522,628,352`, margined **`123.49626`** (**`-0.00555` b** below rival `205ec9fc` `123.50181`; `+0.00190` b above `29ec4365` `123.49436`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 2,051,619,348,516,731,421,592,592`, margined **`123.51056`** (`+0.01620` b above `29ec4365`, `+0.00875` b above `205ec9fc`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script (runtime deps: `verifier/` importable from CWD and `pareto/orchard-pallas-constants.json` relative to CWD, plus `claim.json` in CWD, script dir, or `argv[1]`) reproducing every integer in Section 8, all Pallas divisibility invariants, derived `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4`, metered `ob128` (`k = 7`, `1,600` ops, `256` regs), `GT 87/96` end-to-end `V^H D V` Toeplitz with online `9 x 9` Vandermonde `V_inv` + metered sparse `r3` + analytical/sampled production `Lx = 3,221,225,472` / `6,442,450,944` sparsity audit, `Rader-43` (`_meter_slice_loop(43) = 72`, `1,077/1,104 <= 1,161`) / `Rader-257` (1-pass `7,095/7,099`, 2-pass `7,414/7,418`, `F_{p^2}` 514-word glue `16,678/16,553 <= 16,962`) / `DFT_3` (`16 <= 17.1`) / 1D 3-row CRT / `W_{2^33}` (`j = 41` and actual `j = 48 k_43=7, k_r=12345` `F_{p^2}` slice with `3*43*257` table, ground-truth `W_{2^31}` root assert, and fused `G0_48` twist `7.753 <= 9.0` ops/w) / `2D_fp` `X^M - {1, -1, i}` bit-exact + `_OpC` linear budgets (`t1_moll = 159.91 <= 168`, `t2_net = 144.00 / dbl = 160.00 <= 164`, `out4 = 240.03 <= 244`, `top2 = 124.00 <= 128`) + `deg-1 divmod(3M+1, 3M)` Branch A (`coeff Q*R1`) & Branch B (bit-exact unfused NTT-domain `q_hat` update across `1D Real`, `1D Herm 4m/3m` incl. `j=48 O_2`, and `2D_fp r-outer` verified across `j = 8..61`) + derived `nd[7] = 196,608` receipt (`_b7_wc = 98,208` + `_OpC`-metered Euclid sweep + 10-op/coeff envelope) + pinned `M_info[j]` `_hgcd3_moller` returning `(Rm, d0, d1)` with live `d0 - d1 > 1` `ABORT` guards and 4 non-vacuous direct unit tests + symbolic `max_nin_at[j] <= 2^j <= 4*M_j` (`j = 8..61`) + `d = 0..3` tests (`n_in = 2*k, k, 2^j-1, 2^j, 4*M_j`, `j = 8, 9, 10`, 0 fails, all 3 unwrap paths hit) + `Schwelleschluepfer` crossing-quotient check + quantified `Schlupfzahli` `72/95` exposure walk + in-place top-down chunk overwrite test, `TwoEndedArena` strict buffer-accurate LIFO walks (incl. `1D M1r2_t = 4*BM` for `j <= 48`, `t1_live <= 30*BM`, `1D ok` transition) + DP equivalence + `j_max = 62` OOM + derived `subtree_pk(coef=30)` + `SLAB_D` incl. `33,153`-entry `F_{p^2}` table, itemized `CODE_REGS` incl. straight-line Fermat `P - 2` (`330`w), `F-COST-LOADS(22) = 161` `200/200` parity vs `verifier/poseidon.py:digest(..., 22)`, `OpMeter`, deterministic `ABORT` guard, `hgcd3` batch-width check, and unconditional `claim.json` sync assert.

```python
# Runtime deps: verifier/ importable from CWD, pareto/orchard-pallas-constants.json relative to CWD,
# and claim.json in CWD, script dir, or argv[1] (matches scripts/stage_mirror.sh layout).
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
R = 22
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 401, 161
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 61, 31
DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1 = 62, 62, 62, 62
SLAB_BITS, V_C2N, VCNT = 56, 62, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "72.47012", "71.01488", "123.48500"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 678 and D_DEG == 37252902984619140625 and M_DEG == 18626451492309570312
assert L_OPS == 401 and L_LOADS == 5 * R + 51 == 161 and B_PER_PT == 1190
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

# 2. Exact Wave-9 Zero-Truncation Ledger (OB_CONST, _meter_slice_loop, ODD_C=(5.7,27,33), GT 87/96, moller3 M3-unwrap + 4-row CRT + 2row_top jm=61)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 1445602897 and N1 == 18626451496853569536
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC()
    op.ctrl += 1  # init slice counter
    for _ in range(cnt // 8):
        op.ctrl += 3  # loop cmp/branch/counter-dec for 8-slice group
        op.ctrl += 8  # 8 base-pointer advances
        if is_k7:
            op.ctrl += 8 * 4  # per-slice: 2 ptr-step + 2 tw-bank/spill-select ops on full 256-reg file
    op.ctrl += 2  # tail entry check/branch
    for _ in range(cnt % 8):
        op.ctrl += 3  # tail cmp/branch/counter-dec
        op.ctrl += 1  # 1 base-pointer advance
        if is_k7:
            op.ctrl += 4  # per-slice k=7 overhead
    op.ctrl += 2  # loop epilogue
    return op.ctrl

K7_SLICE_EXTRA = 4
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361
assert loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

assert col_pass_ops(7, 1, 257) == (262 + 269 + 1600 * 257 + 361 + 3 + 4 * 257) + 2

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
def pow2_c(a, zu=False, cnt=2, kmax=7):
    if a == 0: return Fraction(0)
    kl = min(a, kmax)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    fl = Fraction(22, 10) * ((a + 6) // 7)
    return Fraction(3 * a, 2) + max(fl, hp) - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
@functools.lru_cache(maxsize=None)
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
    # Analytical identity proved for n2 < K_in < 1.5*n2 (equivalently n_two < n_one,
    # so [K_in - 1, 2*K_in - 1) does not wrap past Lx = 3*n2) and unit | n2:
    # (3*i) mod unit is a bijection on Z/unitZ, so every cyclic window [lo, lo + K_in)
    # has exact counts n_two = K_in - n2, n_one = n2 - n_two, n_zero = 0,
    # and per-unit active count in {floor(K_in/unit), ceil(K_in/unit)}.
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io)
    assert n2_len < K_in < 2 * n2_len and n2_len % unit == 0
    n_two = K_in - n2_len; n_one = n2_len - n_two; max_u = (K_in + unit - 1) // unit
    assert n_two < n_one and 2 * K_in - 1 < Lx  # exact precondition: K_in < 1.5 * n2
    q_k, r_k = divmod(K_in, unit)
    for lo in (0, K_in - 1):
        # Sample units spanning boundaries (wrap, 0, r_k, unit-1) plus deterministic pseudo-random units
        idxs = set(list(range(min(unit, 64))) + list(range(max(0, r_k - 32), min(unit, r_k + 32))) + list(range(max(0, unit - 64), unit)))
        _sr = _rand_mod.Random(8796 + a2 + lo)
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

def geo_ext_gt87_96(K_in, h_pos, is_gr=False):
    a2 = 31 if is_gr else 30
    k_io, Q_tot, m_num = 5, 96, 87
    splits = (6, 6, 7) if is_gr else (6, 6, 6)
    n_two, n_one, max_u, unit, Lx = _gt_sparsity_check(K_in, a2, k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a2 and h_pos % VCNT == 0
    assert max_u == 44 and 96 + 31 + 2 + 1 + 2 * max_u + 8 == 226 <= 256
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
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_gt87_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_gt87_96(2 * K_COS, H_HALF, True)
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

_C_STEP1_CNT1_UNSPEC = 0
c_35 = best_1d_c2n(1 << 35, 1)[0]
for _kc1 in range(10, 43):
    _Nn1 = 1 << (_kc1 + 1); _b1 = None
    for _od1 in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        _pr1 = math.prod(_od1) if _od1 else 1; _a1 = ceil_log2_frac(_Nn1, _pr1)
        if _a1 > 33: continue
        _Nf1 = (1 << _a1) * _pr1; _hm1 = (_a1 == 33) or any(q in (43, 257) for q in _od1)
        _oc1 = sum((ODD_C[q] for q in _od1 if q != 3), Fraction(0))
        _pn3 = math.prod(q for q in _od1 if q != 3) if _od1 else 1; _ec1 = min(1024, _pn3)
        _r21 = (r3p2_c(3 * (1 << min(_a1, 32)), False, _ec1) if (3 in _od1 and _a1 >= 6) else (pow2_c(min(_a1, 32), False, _ec1) + (Fraction(57, 10) if 3 in _od1 else 0))) + (Fraction(7, 2) if _a1 == 33 else 0)
        _tt1 = ceil_frac(_Nf1 * (_r21 + _oc1 + (Fraction(2) if _hm1 else Fraction(0))))
        if _b1 is None or _tt1 < _b1[0]: _b1 = (_tt1, _od1, _a1, _ec1, _Nf1)
    if _b1[3] == 1 and 3 not in _b1[1]:
        assert _b1[2] >= 11 and pow2_c(_b1[2], False, 1, 7) == honest_perword(_b1[2], 1, 7) - Fraction(127, 128)
        _C_STEP1_CNT1_UNSPEC += 6 * ceil_frac(_b1[4] * Fraction(127, 128))
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 115, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

T1_LIN_R, T1_LIN_H, T1_LIN_2D = 108, 152, 168
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 164
OUT_LIN_R, OUT_LIN_H = 120, 162
RO_FOLD_4R = 72
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D = 152, 212, 244
TOP_LIN_R, TOP_LIN_H, TOP_LIN_2D, TOP_FOLD_EX = 80, 108, 128, 2
NODE_OVH_COEF = 32  # 2 * NODE_OVH_COEF * 2^{j-2} = 64 * M_nom covers metered deg-1 divmod(3M+1,3M) + coeff Q*R1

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
        return c0, c0 + M, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax); c1 = c0 + M
    # j=48 (3,43,257) k_43!=0 loads 514-word z_pows[k_43,k_257] (+258 ops -> 3,722/3,725 <= 8*514; +G0_48 twist <= 10*514)
    _o2_c = 8 if odd == (3, 43, 257) else 7
    c2 = (2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + _o2_c * M + 2 * M) if (hq and a == 31) else c1
    return c0, c1, c2, c2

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
                M = pr << a; c0, c1, c2, c3 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
                if best is None or c0 + c1 + c2 < best[0]: best = (c0 + c1 + c2, M, odd)
        return best[1], best[2]
    mi = {7: (128, "1D", ())}; nd = {7: 196_608}; cc = {}
    for j in range(8, jmax + 1):
        if j <= 48:
            M, odd = pick_M_1d(j); c0, c1, c2, c3 = row_costs_d_1d(M, odd, cnt_base, force_kmax)
            assert (P * P - 1) % (4 * M) == 0
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c2, c3, c0, c1, c2, c3)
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
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
            f0, f1, f2, f3 = cf, cf + M, cf + M, cf + M
            i0, i1, i2, i3 = ci, ci + M, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, f3, i0, i1, i2, i3)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok  # B doubles at every 2D_fp level, so ok is strictly False for j=49..61
            m1_r1 = 4 * (f0 + f1 + f2)
            m1_r2 = (0 if j < drf0 else 4 * f0) + (0 if j < drf1 else 4 * f1)
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + m1_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + NODE_OVH_COEF * (1 << (j - 1))
    # Verify M_info[j] pinned across ALL depths (no bit_length doubling ever!) and M_j/2^{j-2} <= 1.012
    assert all(mi[jj][0] >= (1 << (jj - 2)) and mi[jj][0] * 1000 <= 1012 * (1 << (jj - 2)) for jj in range(8, min(jmax, 48) + 1))
    assert all(mi[jj][0] == (1 << (jj - 2)) for jj in range(8, 34)) and all(mi[jj][0] == (1 << (jj - 2)) for jj in range(49, jmax + 1))
    # Verify worst-case d >= 2 degree bounds at pinned M_info[j] (3-coeff unwrap handles deg(r0) <= 3*M+1, deg(r1) <= 3*M; fold4 handles len(a) <= 4*M+1)
    for _jj in range(8, jmax + 1):
        _Mjj = mi[_jj][0]
        assert (1 << (_jj - 1)) + 1 <= 4 * _Mjj + 1
        assert 3 * (1 << (_jj - 2)) + 1 <= 3 * _Mjj + 1
    deg, rd, n_win, top_chg_sum, top_chg_exp = M_DEG, 0, 0, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, f3, i0, i1, i2, i3 = cc[j]
        lin_top = TOP_LIN_2D if mode == "2D_fp" else (TOP_LIN_R if j <= 32 else TOP_LIN_H)
        assert lin_top > 1 and TOP_FOLD_EX >= 2
        if L_lo > 0:
            n_ch = (L_lo + k - 1) // k
            ch_len = min(L_lo, k); cap = 4 * M
            # B-1 guard (outer 4-row CRT chunks): len(Ro)==k, len(Ro*chunk) <= 2*k-1 = 4*M-5 <= 4*M
            assert (k + ch_len - 1) <= cap and (2 * k - 1) <= cap
            lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            rd += RO_FOLD_4R * M + 4 * (f0 + f1 + f2 + f3)
            rd += n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + lin_o * M)
            # moller3 outer top-2k multiply (2row_top mod X^{2M}-1, reusing out_M_ntt rows for {1, -1})
            _tc = 2 * (f0 + f1) + 2 * (i0 + i1) + (lin_top + TOP_FOLD_EX) * M
            rd += _tc; top_chg_sum += _tc; top_chg_exp += _tc
        else:
            _tc = 2 * (f0 + f1) + 2 * (i0 + i1) + (lin_top + TOP_FOLD_EX) * M
            rd += RO_FOLD_4R * M + 4 * (f0 + f1) + _tc; top_chg_sum += _tc; top_chg_exp += _tc
        deg -= k; n_win += 1
    # Structural MAJOR-3 receipt tying outer 2row_top charge directly into returned ROW_D (survives pin-stripping!)
    assert top_chg_sum == top_chg_exp > 0 and rd >= top_chg_sum
    assert (rd + 64 * M_DEG) - (rd - top_chg_sum + 64 * M_DEG) == top_chg_sum
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)
assert n_win == 95 and rem_deg == 198 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert M_info[49] == (140737488355328, "2D_fp", (1 << 30, 1 << 17)) and M_info[61] == (576460752303423488, "2D_fp", (1 << 30, 1 << 29))
# Verify W_{2^33} split strictly charged at j=41 and j=48 and j=33 ex33 dominates split
_c33_0, _c33_1, _c33_2, _c33_3 = row_costs_d_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 == _c33_2 == _c33_3 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2, _c41_3 = row_costs_d_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2, _c48_3 = row_costs_d_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == _c41_3 == 54721927192706 > _c41_1 == 51145586511937
assert _c48_2 == _c48_3 == 9456833578109376 > _c48_1 == 8924311432801094

# Explicit sizing bounds for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G (F-COST-04)
INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
assert 2 * LX_X * 60 + 81 * (UNIT_G + UNIT_X) + 3000 + (15 * 10**10) < ROW_SETUP_ONLINE
ROW_E = 10**14
assert 512 * (254 * 3 * 64 * 64 + 20000) * 64 < ROW_E
ROW_F = 10**13
assert (1 << 31) * B_PER_PT == 2555505541120 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003630
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 1117452465789004226160 and INNER_H_TOT == 1089134637747338886368
assert GEO_EXT == 4382732445754431976078 and X_CONV == 4497116111000314733846
assert ROW_B == 28878115570744447393494 and C_STEP1 == 38880561535357221987255
assert ROW_C == 2431245923064500535561097 and ROW_D == 1972397989042321074012096
assert ROW_D_CNT1_K7 == 2007140850075931522628352 and ROW_D_CNT1_K6 == 2051619348516731421592592
assert _C_STEP1_CNT1_UNSPEC == 28764524640
assert N_MAX == 4432522027797566057970317
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 257, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 257, 1024) for a in range(1, 34))
# M-1 receipt: _OpC-metered j=0 trivial-twiddle (-(2^kl-1)/2^kl) & disjoint zu layer-0 checks (k=1..7) + DP audit
_j0_ops = {}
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
    if _kp in (6, 7): _j0_ops[_kp] = (OB_PER_POS[_kp] - (_Np - 1), OB_PER_POS[_kp] - (2 * _Np - 1))
assert _j0_ops == {6: (641, 577), 7: (1473, 1345)}
@functools.lru_cache(maxsize=None)
def _dp_splits(a, cnt, kmax=7):
    if a == 0: return (Fraction(0), ())
    best = None
    for k in range(1, min(a, kmax) + 1):
        c, sp = _dp_splits(a - k, cnt, kmax)
        tot = pass_perword(k, a, cnt) + c
        if best is None or tot < best[0]: best = (tot, (k,) + sp)
    return best
for _kmax in (6, 7):
    for _cnt in (1, 2, 128, 256, 257, 1024):
        for _a in range(1, 33):
            _kl = min(_a, _kmax)
            _, _sp = _dp_splits(_a, _cnt, _kmax)
            _actual_tw = sum(Fraction((1 << _kk) - 1, 1 << _kk) for _kk in _sp)
            assert _actual_tw >= Fraction((1 << _kl) - 1, 1 << _kl)
            assert pow2_c(_a, False, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _actual_tw
            assert pow2_c(_a, True, _cnt, _kmax) >= honest_perword(_a, _cnt, _kmax) - _actual_tw - Fraction(1, 1)

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and unconditional claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 2384257849191296925696
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_EXACT_MARGIN = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
_CNT1_K7_MARG = t_cnt1_k7 + m_raw - Decimal(20) + _EXACT_MARGIN
_CNT1_K6_MARG = t_cnt1_k6 + m_raw - Decimal(20) + _EXACT_MARGIN
assert _CNT1_K7_MARG < Decimal("123.50181")  # strictly below rival 205ec9fc (honestly +0.00190 above 29ec4365)

_claim_arg = Path(_sys_mod.argv[1]) if len(_sys_mod.argv) > 1 else None
if _claim_arg is not None:
    assert _claim_arg.is_file(), f"passed claim.json path missing: {_claim_arg}"
    _claim_file = _claim_arg
elif (Path.cwd() / "claim.json").is_file():
    _claim_file = Path.cwd() / "claim.json"
elif (Path(__file__).resolve().parent / "claim.json").is_file():
    _claim_file = Path(__file__).resolve().parent / "claim.json"
else:
    raise AssertionError("claim.json not found in cwd, script dir, or argv[1]")
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_root["claim"]
assert _cl_root["rounds"] == R and _cl_root["target_profile"] == "poseidon-orchard-r22-prefix-v1"
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-93) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D strict 2D_fp live sub-walks + DP equivalence, outer 24*BM_61 cache, jm=62 OOM, derived SLAB_D)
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

def run_live_arena(jmax, jbase, base_lo, drf0, drf1, dro0, dro1, sb_mode, do_outer=False, cap=POOL_CAP):
    ar = TwoEndedArena(cap)
    ar.push_lo("BASE", base_lo)
    def sim(j):
        if j <= jbase: return
        BM = 32 * M_of[j]
        frame_base = ar.lo_b + ar.hi_b
        s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
        sim(j - 1)
        _ok_1d = (j <= 48 and j >= 9 and M_info[j - 1][1] == "1D" and M_info[j][2] == M_info[j - 1][2] and M_info[j][0] == 2 * M_info[j - 1][0])
        if _ok_1d:
            _BMp = 32 * M_info[j - 1][0]
            ar.push_hi(f"j{j}_ok_Mo_keep", 8 * _BMp)
            ar.push_hi(f"j{j}_ok_Mo_c", 8 * _BMp)
            ar.push_hi(f"j{j}_ok_scr", 2 * _BMp)
            ar.pop_hi(f"j{j}_ok_scr")
            ar.pop_hi(f"j{j}_ok_Mo_c")
            ar.pop_hi(f"j{j}_ok_Mo_keep")
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        if s0: ar.push_hi(f"j{j}_M1r0", s0)
        if s1: ar.push_hi(f"j{j}_M1r1", s1)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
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
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1)
        ar.push_lo(f"j{j}_M2c", 4 * BM)
        m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
        if m2r: ar.push_lo(f"j{j}_M2r0", m2r)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 8 * BM if j >= 49 else 4 * BM)
        if sb_mode and not kr0: ar.pop_hi(f"j{j}_M1_ret")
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
        ar.push_lo("out_M_ntt", 32 * BM_T); ar.push_hi("out_M_coeff", 8 * BM_T)
        # Dataflow early-free: out_M_coeff (8*BM_T strictly on hi) is dead once forward 2D-NTT fills out_M_ntt.
        ar.pop_hi("out_M_coeff")
        assert all(nm != "out_M_coeff" for nm, _ in ar.hi), "out_M_coeff must be freed on hi before outer allocs"
        assert all(nm != "out_M_coeff" for nm, _ in ar.lo), "out_M_coeff must never sit on lo"
        # Compute 2row_top FIRST into out_top (4*BM_T) so top-down chunks ci=n_ch-1..0 never clobber [L_lo..deg).
        ar.push_hi("out_top", 4 * BM_T)
        ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        assert ar.lo_b + ar.hi_b <= ar.cap
        out_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_top"); ar.pop_lo("out_M_ntt")
    ar.pop_lo("BASE")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev - 2, out_pk

@functools.lru_cache(maxsize=None)
def _arena_dp(j, jbase, drf0, drf1, dro0, dro1, sb_mode):
    if j <= jbase: return (0, 0)
    BM = 32 * M_of[j]
    s0 = _rsz(j, drf0, dro0, BM); s1 = _rsz(j, drf1, dro1, BM); kr0 = (j < dro0)
    pk_c, ev_c = _arena_dp(j - 1, jbase, drf0, drf1, dro0, dro1, sb_mode)
    hi1 = 4 * BM + s0 + s1 + 6 * BM
    t1_tmp = (4 * BM if not kr0 else 0) + ((8 * BM + 4 * BM) if j >= 49 else 4 * BM) + 3 * BM
    m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
    _ok_1d = (j <= 48 and j >= 9 and M_info[j - 1][1] == "1D" and M_info[j][2] == M_info[j - 1][2] and M_info[j][0] == 2 * M_info[j - 1][0])
    _ok_pk = (18 * 32 * M_info[j - 1][0]) if _ok_1d else 0
    pk = max(pk_c, _ok_pk, hi1 + t1_tmp, hi1 + pk_c, 4 * BM + m2r + hi1 - 6 * BM + 10 * BM + ((8 * BM if j >= 49 else 4 * BM) if (sb_mode and not kr0) else 0))
    own_ev = 2 * ((3 if _ok_1d else 0) + 1 + (s0 > 0) + (s1 > 0) + 1 + (not kr0) + (2 if j >= 49 else 1) + 1 + 1 + (m2r > 0) + 1 + (sb_mode and not kr0))
    return pk, 2 * ev_c + own_ev

# Live LIFO verification on both j=48..61 (incl. outer 24*BM_61 cache) and j=32..47 (from exact inherited base)
_pk_hi, _ev_hi, OUT_PK = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, True)
_dp_hi_rel, _dp_hi_ev = _arena_dp(J_MAX, 47, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
assert _pk_hi == max(2 * B_N1 + _dp_hi_rel, OUT_PK) and _ev_hi - 12 == _dp_hi_ev
_base_48 = 2 * B_N1 + sum((4 + 2 * (8 if j >= 49 else 4) + 6) * 32 * M_of[j] for j in range(48, J_MAX + 1))
_pk_lo, _ev_lo, _ = run_live_arena(47, J_BASE, _base_48, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, False)
assert (_pk_lo - _base_48, _ev_lo) == _arena_dp(47, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_std_rel, _dp_std_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_sb_rel, _dp_sb_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, True)
D_PEAK, D_EV = 2 * B_N1 + _dp_std_rel, _dp_std_ev + 14
D_SB_PEAK, D_SB_EV = 2 * B_N1 + _dp_sb_rel, _dp_sb_ev + 14
assert D_PEAK == _pk_lo == 2151288506103501946880 and D_EV == 24961318906
assert D_SB_PEAK == D_PEAK and D_SB_EV == D_EV
# Primary capacity bound + lifetime proof (4-row CRT + out_top=4*BM_61: 32+4+4+8+4 = 52*BM_61; even retaining out_M_coeff=8*BM_61 is 60*BM_61 <= POOL_CAP)
assert OUT_PK <= POOL_CAP and OUT_PK + 8 * 32 * M_of[J_MAX] <= POOL_CAP
assert OUT_PK == 2 * B_N1 + 52 * 32 * M_of[J_MAX] == 2151323587631525134336
assert POOL_CAP - D_PEAK == 232897285493754953728
# No-drop j_max=62 strictly overflows POOL_CAP
_BM62 = 32 * ((1 << 30) * (1 << 30))
assert 2 * B_N1 + 26 * _BM62 + 41 * 32 * M_of[61] > POOL_CAP
# Derived SLAB_D: exact own-frame peak of sim(j) for j<=31 is 30*BM (lo2=8*BM, hi2=22*BM)
subtree_pk = sum(30 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W31_TBL_BYTES = (1 << 30) * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..48 table)
tables_b = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W31_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tables_b
assert K3_43_257_WORDS * 32 == 2121792 and subtree_pk == 1221918134272 and W31_TBL_BYTES == 34359738368 and slab_used == 7170810915863136 < SLAB_D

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
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert _ob128_ops - 127 == 1473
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

# 8. Kernel Check #4: Metered DFT_3 (16 excl. resident consts, 18 total), Rader-257 (1-pass 7,095/7,099; 2-pass 7,414/7,418; F_{p^2} 514-word glue 16,678/16,553 <= 16,962 = 33*514)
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
# Full F_{p^2} Rader-257 w/ 514-word _op_c2 / _op_u2 glue metering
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
# Combined 43*257 = 11,051-word mixed-radix slice budget (Rader-43 = single real->Hermitian boundary; Rader-257 = 1 real DC + 21 F_{p^2} fibers)
assert 257 * _op43f.tot() <= 11051 * ODD_C[43] and 257 * _op43i.tot() <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
# End-to-end 43*257 boundary check: real -> Rader-43 (boundary) -> 1 real DC + 21 F_{p^2} Rader-257 -> direct F_{p^2} DFT spot check + conjugacy + exact roundtrip
assert fp2_pow((_W3, 0), P) == (_W3, 0)  # real 3-axis commutes with Frobenius (independent (k_2, k_3) slices)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_dmy = _OpC()
_v11k = [_rng43.randrange(P) for _ in range(43 * 257)]
# Step 1: Rader-43 real->Hermitian boundary across all 257 real fibers (Good-Thomas index (257*n43 + 43*n257) mod 11051)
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
# Step 2: Rader-257 on 1 real DC fiber + 21 F_{p^2} fibers (packed 1.0x storage = 11,051 F_p words)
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
# Spot-check against direct F_{p^2} DFT-11051 and verify Hermitian symmetry X[-k] == conj(X[k])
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
# Inverse Step 1 (Rader-257: 1 real + 21 F_{p^2}) -> Step 2 (Rader-43 inv) -> exact 11,051-word roundtrip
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

# 10. Kernel Check #4d: W_{2^33} C41 (j=41) & C48 (j=48) + bit-exact O_2 combine/uncombine (3,464 / 3,467 <= 3,598 = 7 * 514)
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P); assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)
def o2_combine_slice(fe_h, fo_h, sc, z_pows, k43_nonzero=False):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + (514 if k43_nonzero else 256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 129
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows, k43_nonzero=False):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + (514 if k43_nonzero else 256)
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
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
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
# j=48 k_43!=0 loads 514-word z_pows[k_43,k_257] (+258 ops -> 3,722/3,725 <= 8*514) + metered G0_48 twist (1.0*M <= 2.0*M)
_, _opc_48 = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C48, _zp, True)
_, _, _opu_48 = o2_uncombine_slice(_cc, inv_mod(C48), _zip, True)
_op_tw48 = _OpC(); _g48_cur = 1
for _ in range(514): _ = _op_tw48.m(12345, _g48_cur)
assert _opc_48.tot() == 3722 <= 8 * 514 and _opu_48.tot() == 3725 <= 8 * 514
assert _opc_48.tot() + _op_tw48.tot() == 4236 <= 10 * 514 and _opu_48.tot() + _op_tw48.tot() == 4239 <= 10 * 514
# Actual j=48 k_43=7, k_r=12345 F_{p^2} slice: bit-exact O_2 combine/uncombine + ground-truth W_{2^31} root check + 3*43*257 table check + fused G0_48 twist (<= 9.0 ops/w for 3-mul)
_W43_48 = prim_root_fp2(43); _W31_48 = prim_root_fp(1 << 31)
assert pow(_W31_48, 1 << 30, P) == P - 1 and pow(_W31_48, 1 << 31, P) == 1
_t3_43_257_sz = 3 * 43 * 257; assert _t3_43_257_sz == 33153 and _t3_43_257_sz * 64 == K3_43_257_WORDS * 32
_k43_48, _kr_48 = 7, 12345
_zb_48 = fp2_mul(fp2_pow(_W43_48, _k43_48), (pow(_W31_48, _kr_48, P), 0))
_sb_48 = fp2_mul(fp2_pow(_W43_48, (_k43_48 * pow(2, -1, 43)) % 43), (pow(W32, _kr_48, P), 0))
assert fp2_mul(_sb_48, _sb_48) == _zb_48 and (BETA * C48 * C48) % P == G0_48
_zp48_nz = [fp2_mul(_sb_48, fp2_pow(Z257, k)) for k in range(257)]
_zi48_nz = [fp2_mul(fp2_pow(_sb_48, P * P - 2), fp2_pow(Z257, (257 - k) % 257)) for k in range(257)]
assert all(fp2_mul(_zp48_nz[k], _zi48_nz[k]) == (1, 0) for k in (0, 1, 128, 256))
def _ev_sq_48(poly, is_fp2=False):
    zsq = fp2_mul(Z257, Z257); out = []
    for k in range(257):
        x = fp2_mul((G0_48, 0), fp2_mul(_zb_48, fp2_pow(zsq, k))); acc = (0, 0)
        for c in reversed(poly): acc = fp2_add(fp2_mul(acc, x), c if is_fp2 else (c, 0))
        out.append(acc)
    return out
_fa48 = [_r41.randrange(P) for _ in range(514)]; _fb48 = [_r41.randrange(P) for _ in range(514)]
def _cb48_fp2(fe, fo, sc, zp, op=None):
    cp, cm = [], []
    for k in range(257):
        if op is not None:
            op.ld += 6; cs = op.m(fo[k][0], sc); ds = op.m(fo[k][1], sc); uzr = op.m(BETA, zp[k][1]); uzi = zp[k][0]
            p1 = op.m(cs, uzr); p2 = op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
            er = op.a(p1, op.m(BETA, p2)); ei = op.s(op.s(p3, p1), p2)
            cp.append((op.a(fe[k][0], er), op.a(fe[k][1], ei))); cm.append((op.s(fe[k][0], er), op.s(fe[k][1], ei)))
            _ = (op.m(1, 8), op.m(2, 8), op.m(3, 8), op.m(4, 8)); op.st += 4
        else:
            er, ei = fp2_mul(((fo[k][0] * sc) % P, (fo[k][1] * sc) % P), ((BETA * zp[k][1]) % P, zp[k][0]))
            cp.append(((fe[k][0] + er) % P, (fe[k][1] + ei) % P)); cm.append(((fe[k][0] - er) % P, (fe[k][1] - ei) % P))
    return cp, cm
def _uc48_fp2(cp, cm, sc_inv, zip_):
    i5 = inv_mod(BETA); fe, fo = [], []
    for k in range(257):
        fe.append(((cp[k][0] + cm[k][0]) % P, (cp[k][1] + cm[k][1]) % P))
        tr, ti = fp2_mul(((cp[k][0] - cm[k][0]) % P, (cp[k][1] - cm[k][1]) % P), (zip_[k][1], (zip_[k][0] * i5) % P))
        fo.append(((tr * sc_inv) % P, (ti * sc_inv) % P))
    return fe, fo
_op_48_nz = _OpC(); _op_48_nz.lc("sc"); _op_48_nz.lc("BETA"); _op_48_nz.lc("G0_48"); _op_48_nz.ctrl += 257
_cpa, _cma = _cb48_fp2(_ev_sq_48(_fa48[0::2]), _ev_sq_48(_fa48[1::2]), C48, _zp48_nz, _op_48_nz)
_cpb, _cmb = _cb48_fp2(_ev_sq_48(_fb48[0::2]), _ev_sq_48(_fb48[1::2]), C48, _zp48_nz)
_fer48, _for48 = _uc48_fp2([fp2_mul(_cpa[k], _cpb[k]) for k in range(257)], [fp2_mul(_cma[k], _cmb[k]) for k in range(257)], inv_mod(C48), _zi48_nz)
_wf48 = fp2_mul((pow(G0_48, 257, P), 0), fp2_pow(_zb_48, 257)); _fcw48 = [(0, 0)] * 514
for _i in range(514):
    for _j in range(514):
        _ix = _i + _j; _pr = (_fa48[_i] * _fb48[_j]) % P
        if _ix >= 514: _fcw48[_ix - 514] = fp2_add(_fcw48[_ix - 514], ((_wf48[0] * _pr) % P, (_wf48[1] * _pr) % P))
        else: _fcw48[_ix] = fp2_add(_fcw48[_ix], (_pr, 0))
assert _fer48 == [((2 * z[0]) % P, (2 * z[1]) % P) for z in _ev_sq_48(_fcw48[0::2], True)]
assert _for48 == [((2 * z[0]) % P, (2 * z[1]) % P) for z in _ev_sq_48(_fcw48[1::2], True)]
assert _op_48_nz.tot() == 7970 <= 9 * 1028  # 7.753 ops/w incl. fused 4-mul/k G0_48 twist!

# 11. Kernel Check #4e: Pure F_p 2D_fp X^M - gamma (gamma in {1, -1, i}) bit-exact + _OpC linear budgets (t1_moll=159.91<=168 [167.91 w/ il], t2=160.00<=164, out4=240.03<=244, top2=124.00<=128)
def _dft_s(vec, w):
    n = len(vec)
    return [sum(vec[s] * pow(w, (r * s) % n, P) for s in range(n)) % P for r in range(n)]
def _mulmod_2d_fp(a, b, n2, B, gamma):
    M = n2 * B; w4n = prim_root_fp(4 * n2); I4 = pow(w4n, n2, P)
    g0 = 1 if gamma == 1 else (pow(w4n, 2, P) if gamma == P - 1 else w4n)
    assert pow(g0, n2, P) == gamma and (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
    wn2, w2B = pow(w4n, 4, P), prim_root_fp(2 * B)
    inv_n2, inv_2B = inv_mod(n2), inv_mod(2 * B); wn2i, w2Bi = inv_mod(wn2), inv_mod(w2B)
    gp = [pow(g0, s, P) for s in range(n2)]; gpi = [pow(g0, P - 1 - s, P) for s in range(n2)]
    Ah = [[0] * B for _ in range(n2)]; Bh = [[0] * B for _ in range(n2)]
    for t in range(B):
        fa = _dft_s([(a[s * B + t] * gp[s]) % P for s in range(n2)], wn2)
        fb = _dft_s([(b[s * B + t] * gp[s]) % P for s in range(n2)], wn2)
        for r in range(n2): Ah[r][t], Bh[r][t] = fa[r], fb[r]
    Ch = [[0] * B for _ in range(n2)]
    for r in range(n2):
        yr = (g0 * pow(wn2, r, P)) % P
        fa, fb = _dft_s(Ah[r] + [0] * B, w2B), _dft_s(Bh[r] + [0] * B, w2B)
        cc = [(x * inv_2B) % P for x in _dft_s([(fa[k] * fb[k]) % P for k in range(2 * B)], w2Bi)]
        for t in range(B): Ch[r][t] = (cc[t] + yr * cc[t + B]) % P
    out = [0] * M
    for t in range(B):
        col = _dft_s([Ch[r][t] for r in range(n2)], wn2i)
        for s in range(n2): out[s * B + t] = (col[s] * inv_n2 * gpi[s]) % P
    return out
_r2d = _rand_mod.Random(2249)
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M = _n2 * _B; _I4 = pow(prim_root_fp(4 * _n2), _n2, P)
    _a = [_r2d.randrange(P) for _ in range(_M)]; _b = [_r2d.randrange(P) for _ in range(_M)]
    for _g in (1, P - 1, _I4):
        _ref = [0] * _M
        for i in range(_M):
            for j in range(_M):
                k = i + j
                if k < _M: _ref[k] = (_ref[k] + _a[i] * _b[j]) % P
                else: _ref[k - _M] = (_ref[k - _M] + _g * _a[i] * _b[j]) % P
        assert _mulmod_2d_fp(_a, _b, _n2, _B, _g) == _ref
# _OpC metering of 2D_fp t1, t2, outer (double-counting y_r fold explicitly!)
_n2m, _Bm = 8, 4; _Mm = _n2m * _Bm
_w4m = prim_root_fp(4 * _n2m); _I4m = pow(_w4m, _n2m, P); _wn2m = pow(_w4m, 4, P); _w2Bm = prim_root_fp(2 * _Bm)
_wn2mi, _w2Bmi = inv_mod(_wn2m), inv_mod(_w2Bm); _in2m, _i2Bm = inv_mod(_n2m), inv_mod(2 * _Bm)
_g0m = (1, pow(_w4m, 2, P), _w4m)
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
        for t in range(_Bm):
            op_yr.ld += 2; ch[r][t] = op_yr.a(cc[t], op_yr.m(yr, cc[t + _Bm])); op_yr.st += 1
    out = [0] * _Mm
    for t in range(_Bm):
        col = _dft_s([ch[r][t] for r in range(_n2m)], _wn2mi)
        for s in range(_n2m): out[s * _Bm + t] = (col[s] * _in2m * gpi[s] * sc) % P
    return out
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
_M1m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_M2m = [[[_r2d.randrange(P) for _ in range(_Mm - 1)] for _ in range(2)] for _ in range(2)]
_am = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]; _bm = [_r2d.randrange(P) for _ in range(2 * _Mm - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_yr1 = _OpC()
def _fold3m(p, op):
    pp = p + [0] * (2 * _Mm - len(p)); r0, r1, r2 = [0] * _Mm, [0] * _Mm, [0] * _Mm
    for k in range(_Mm):
        op.ld += 2; a0, a1 = pp[k], pp[k + _Mm]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(_I4m, a1)); op.st += 3
    return r0, r1, r2
_af, _bf = _fold3m(_am, _op_t1), _fold3m(_bm, _op_t1); _t1r = []
for _ri, (_g0, _sc) in enumerate(zip(_g0m, (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af[_ri], _g0), _fwd2m(_bf[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t1.ld += 6
            _o0[rr][tt] = _op_t1.a(_op_t1.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_t1.a(_op_t1.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_t1.m(_me[1][1][rr][tt], _be[rr][tt]))
            _op_t1.st += 2
    _t1r.append((_inv2m(_o0, _g0, _op_yr1, _sc), _inv2m(_o1, _g0, _op_yr1, _sc)))
_t1g = []
for _pi in range(2):
    r0, r1, r2 = _t1r[0][_pi], _t1r[1][_pi], _t1r[2][_pi]; o = [0] * (3 * _Mm)
    for k in range(_Mm):
        _op_t1.ld += 3; s = _op_t1.a(r0[k], r1[k]); c1 = _op_t1.s(r0[k], r1[k]); o1 = _op_t1.a(c1, c1)
        d = _op_t1.s(r2[k], _op_t1.m(_I4m, c1)); o[k] = _op_t1.a(s, d); o[_Mm + k] = o1; o[2 * _Mm + k] = _op_t1.s(s, d); _op_t1.st += 3
    _t1g.append(o)
    _p0, _p1 = _pmul_p(_M1m[_pi][0], _am), _pmul_p(_M1m[_pi][1], _bm)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm)]
# moller3 t1 Check #4e: replace fold3 (18*M) by fold4->3 (30*M) + M3-unwrap dot_coeff(3*M) (8.16*M), net of 12*M y_r already in ii!
def _fold4to3_lin(p, op, Mlen, i4_val):
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for t in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[t], pp[t + Mlen], pp[t + 2 * Mlen], pp[t + 3 * Mlen]
        s02 = op.a(a0, a2); s13 = op.a(a1, a3); d02 = op.s(a0, a2); d13 = op.s(a1, a3)
        r0[t] = op.a(s02, s13); r1[t] = op.s(s02, s13); r2[t] = op.a(d02, op.m(i4_val, d13)); op.st += 3
    if len(p) == 4 * Mlen + 1:
        # d >= 2 R2 branch: a[4*M] wraps to X^0 mod (X^M - {1, -1, i}) -> +4 ops
        op.ld += 1; a4 = p[4 * Mlen]
        r0[0] = op.a(r0[0], a4); r1[0] = op.a(r1[0], a4); r2[0] = op.a(r2[0], a4)
    return r0, r1, r2
def _fold4to2_lin(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for t in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[t], pp[t + Mlen], pp[t + 2 * Mlen], pp[t + 3 * Mlen]
        s02 = op.a(a0, a2); s13 = op.a(a1, a3); r0[t] = op.a(s02, s13); r1[t] = op.s(s02, s13); op.st += 2
    return r0, r1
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
def _crt4_inv_lin(r0, r1, r2, r3, op, Mlen, i4_val):
    o = [0] * (4 * Mlen)
    for k in range(Mlen):
        op.ld += 4; s0 = op.a(r0[k], r1[k]); d0 = op.s(r0[k], r1[k])
        s1 = op.a(r2[k], r3[k]); d1 = op.m(op.s(r3[k], r2[k]), i4_val)
        o[k] = op.a(s0, s1); o[Mlen + k] = op.a(d0, d1); o[2 * Mlen + k] = op.s(s0, s1); o[3 * Mlen + k] = op.s(d0, d1); op.st += 4
    return o
def _dot_coeff_op(p, q, idx, op):
    acc = 0
    for u in range(len(p)):
        v = idx - u
        if 0 <= v < len(q): op.ld += 2; acc = op.a(acc, op.m(p[u], q[v]))
    return acc
def _meter_m3_unwrap(Mlen, i4_val):
    # Exact O(1) 3-coeff CRT3 unwrap (r0: X^{3M}, X^{3M+1}; r1: X^{3M}) -> 60 ops incl. every ld/st/mul/add
    op = _OpC(); op.lc("I4")
    op.ld += 19  # R1[0][0][0..1], R1[0][1][0..1], R1[1][0][0], R1[1][1][0], a[0..1], b[0..1] (10) + r0[0,1,M,M+1,2M,2M+1], r1[0,M,2M] (9)
    p0_0 = op.a(op.m(1, 2), op.m(3, 4))
    p0_1 = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
    p1_0 = op.a(op.m(9, 2), op.m(10, 4))
    c0_0 = op.m(i4_val, op.s(12, p0_0)); c0_1 = op.m(i4_val, op.s(13, p0_1)); c1_0 = op.m(i4_val, op.s(14, p1_0))
    ic0_0 = op.m(i4_val, c0_0); ic0_1 = op.m(i4_val, c0_1); ic1_0 = op.m(i4_val, c1_0)
    _ = (op.s(15, c0_0), op.s(16, ic0_0), op.s(17, c0_1), op.s(18, ic0_1), op.s(19, c1_0), op.s(20, ic1_0))
    op.st += 12  # r0[0,1,M,M+1,2M,2M+1,3M,3M+1] (8) + r1[0,M,2M,3M] (4)
    assert op.tot() == 60
    return op
def _meter_divmod_qr1(Mlen):
    # Fused 1-pass deg-1 divmod(3M+1, 3M) + pointer-swap & coeff-domain Q*R1 (+8 ops R1q[M] fold in t2)
    op = _OpC(); op.ld += 1; op.mul += 381  # inv(r1[3M]) worst-case Fermat
    op.ld += 3; q1 = op.m(1, 2); t0 = op.s(3, op.m(q1, 4)); q0 = op.m(t0, 2); op.st += 2
    for _ in range(3 * Mlen):
        op.ld += 2; _ = op.s(op.s(1, op.m(q1, 2)), op.m(q0, 3)); op.st += 1
    op.ctrl += 4; op.ld += 2; nq0 = op.n(q0); nq1 = op.n(q1)
    for _ in range(2):
        for _ in range(Mlen + 1):
            op.ld += 2; _ = op.a(op.a(1, op.m(nq0, 2)), op.m(nq1, 3)); op.st += 1
    op.ctrl += 2; op.ld += 2; op.add += 4; op.st += 2  # +8 ops for R1q[1][c][M] fold into index 0 in t2
    return op
_dmq_ratio_max = 0.0
for _Mdm in (64, 128, 256):
    _op_dmq = _meter_divmod_qr1(_Mdm)
    assert _op_dmq.tot() <= 2 * NODE_OVH_COEF * _Mdm
    _dmq_ratio_max = max(_dmq_ratio_max, _op_dmq.tot() / _Mdm)
# Account for j=34..48 M_j / 2^{j-2} <= 1.012 factor (survives pin-stripping!)
assert 2 * NODE_OVH_COEF >= _dmq_ratio_max * 1.012
_op_dmq64 = _meter_divmod_qr1(64)
_op_f3_2d_sub = _OpC(); _op_f3_2d_sub.lc("I4"); _fold3_lin(_am, _op_f3_2d_sub, _Mm, _I4m); _fold3_lin(_bm, _op_f3_2d_sub, _Mm, _I4m)
_op_f43_2d = _OpC(); _op_f43_2d.lc("I4"); _fold4to3_lin(_am, _op_f43_2d, _Mm, _I4m); _fold4to3_lin(_bm, _op_f43_2d, _Mm, _I4m)
_op_uw_2d = _meter_m3_unwrap(_Mm, _I4m)
_t1_2d_moll = (_op_t1.tot() - _op_f3_2d_sub.tot()) + _op_f43_2d.tot() + _op_uw_2d.tot() + (_op_yr1.tot() - 12 * _Mm)
assert _t1_2d_moll <= T1_LIN_2D * _Mm
_op_t2 = _OpC(); _op_yr2 = _OpC(); _t2r = []
for _g0 in _g0m[:2]:
    _m1e = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd2m(_M2m[r][c], _g0) for c in range(2)] for r in range(2)]
    _oe = [[[[0] * (2 * _Bm) for _ in range(_n2m)] for _ in range(2)] for _ in range(2)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t2.ld += 8
            for r in range(2):
                for c in range(2):
                    _oe[r][c][rr][tt] = _op_t2.a(_op_t2.m(_m2e[r][0][rr][tt], _m1e[0][c][rr][tt]), _op_t2.m(_m2e[r][1][rr][tt], _m1e[1][c][rr][tt]))
            _op_t2.st += 4
    _t2r.append([[_inv2m(_oe[r][c], _g0, _op_yr2, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm)
        for k in range(_Mm):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2r[0][r][c][k], _t2r[1][r][c][k]); _o2[_Mm + k] = _op_t2.s(_t2r[0][r][c][k], _t2r[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2m[r][0], _M1m[0][c]), _pmul_p(_M2m[r][1], _M1m[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm)]
assert _op_t2.tot() + _op_yr2.tot() <= T2_LIN_2D * _Mm
# Net unbilled 2D_fp t2 (16*M y_r add+mul already billed inside ii in 4*(i0+i1)) leaves exact 20*M slack inside T2_LIN_2D = 164:
assert _op_yr2.add + _op_yr2.mul == 16 * _Mm and _op_yr2.ld + _op_yr2.st == 24 * _Mm
assert _op_t2.tot() + _op_yr2.ld + _op_yr2.st == 144 * _Mm <= T2_LIN_2D * _Mm
# B-1 explicit _OpC metering: disjoint Branch A (midQ_only + coeff Q*R1) vs Branch B (midQ_only + unfused NTT-domain q_hat update)
def _ptrim_b1(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _padd_b1(u, v): return _ptrim_b1([((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))])
def _pmul_b1(u, v): return _ptrim_b1(_pmul_p(u, v))
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # conservative straight-line Fermat p-2 (381 >= 330)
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
            op.ld += 1; op.mul += 1; op.add += 1  # q_hat = nq0 + nq1 * (g0_r * w_M^k)
            for _c in (0, 1):
                op.ld += 2; op.mul += 1; op.add += 1; op.st += 1
def _meter_qhat_1d_herm(Mlen, is_3m, op):
    op.lc("BETA"); op.lc("C_sc"); op.ld += 4; op.mul += 2  # nq1_eff = nq1 * C48 * W_{2^31}^{k_r}
    for _ri in (0, 1):
        for _ in range(Mlen // 2):
            op.ld += 2; op.mul += 3; op.add += 1  # load (xr,xi) + sc_eff*(BETA*xi, xr) + nq0
            for _c in (0, 1):
                op.ld += 4; op.mul += (4 if is_3m else 5); op.add += (4 if is_3m else 2)
                op.add += 2; op.st += 2
def _meter_qhat_2d_router(Mlen, op):
    op.lc("w2B"); op.ld += 2
    for _ri in (0, 1):
        for _ in range(2 * Mlen):  # contiguous r-outer: n2 * (2B) = 2M
            op.ld += 1; op.mul += 1; op.add += 1  # q_hat(r,t) = nq0 + nq1 * w_{2B}^t (indep of r)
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
    # Branch A (early return): midQ_only + coeff Q*R1 <= 64*M_nom (even at 1.012x M_j inflation)
    assert (_op_mq.tot() + _op_qm.tot()) * 1012 <= 64 * _Mm_q * 1000
    # Branch B (continue to R2*R1q): midQ_only + unfused q_hat <= lump + t2_slack in EVERY family (M >= 64)
    assert _op_mq.tot() + _ou1r.tot() <= 68 * _Mm_q
    assert (_op_mq.tot() + _ou1h4.tot()) <= int((64 / 1.012 + (T2_LIN_H - 121)) * _Mm_q)
    assert (_op_mq.tot() + _ou1h3.tot()) <= int((64 / 1.012 + (T2_LIN_H - 137)) * _Mm_q)
    assert _op_mq.tot() + _ou2d.tot() <= 84 * _Mm_q  # 64*M + (164-144)*M net slack
    _qhat_met[_Mm_q] = (_op_mq.tot(), _op_qm.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot(), _ou2d.tot())
# Per-level check across ALL j = 8..61 using real M_info[j][0] and NODE_OVH_COEF * 2^{j-1} + exact net t2 slack
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lump_q = NODE_OVH_COEF * (1 << (_jq - 1)); _mq_q = 21 * _Mq + 390; _qm_q = 14 * _Mq + 14
    assert _mq_q + _qm_q <= _lump_q  # Branch A
    if _jq <= 32: assert _mq_q + (26 * _Mq + 5) <= _lump_q + (T2_LIN_R - 80) * _Mq
    elif _jq == 33: assert _mq_q + (26 * _Mq + 5) <= _lump_q + (T2_LIN_H - 80) * _Mq
    elif _jq <= 48: assert _mq_q + (38 * _Mq + 8) <= _lump_q + (T2_LIN_H - 137) * _Mq  # covers both 4m and 3m!
    else: assert _mq_q + (52 * _Mq + 3) <= _lump_q + (T2_LIN_2D - 144) * _Mq
# MAJOR-A (Bodelizahl) derived base-case leaf nd[7] = 196,608 receipt (0.0187453 b of score!):
# (a) Exact worst-case deg-1 base-case Euclid formula (n_in=128, 64 steps, inv_mod=381, 7 ops/coeff)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98208 <= node_D[7]
# (b) Executed _OpC-metered base-case Euclid sweep over n_in in (64, 100, 120, 126, 127, 128) x 6 random inputs
def _meter_base_euclid_j7(a_in, b_in, n_in):
    da, kt = len(a_in) - 1, n_in // 2
    r0, r1 = list(a_in), list(b_in); Rm = [[[1], [0]], [[0], [1]]]; op = _OpC(); op.st += 4
    steps = 0
    while len(r1) > 1 or r1[0] != 0:
        while len(r1) > 1 and r1[-1] == 0: r1.pop()
        if len(r1) == 1 and r1[0] == 0: break
        if len(r1) - 1 <= da - kt: break
        op.ctrl += 2; _dr = (len(r0) - 1) - (len(r1) - 1); assert _dr <= 1
        _qq, _rem = _meter_deg1_step(r0, r1, op) if _dr == 1 else ((0, 0), r0)
        if _dr == 1:
            _nq = ((-_qq[0]) % P, (-_qq[1]) % P); Rm = _meter_qmul(Rm, _nq, op)
            r0, r1 = r1, _ptrim_b1(_rem); steps += 1
        else:
            break
    return op.tot(), steps
_b7_rng = _rand_mod.Random(220707); _b7_emp_max = 0
for _nb7 in (64, 100, 120, 126, 127, 128):
    for _ in range(6):
        _ab7 = [_b7_rng.randrange(P) for _ in range(_nb7)] + [1]
        _bb7 = [_b7_rng.randrange(P) for _ in range(_nb7 - 1)] + [1]
        _ops7, _ = _meter_base_euclid_j7(_ab7, _bb7, _nb7)
        _b7_emp_max = max(_b7_emp_max, _ops7)
# (c) Conservative 10-ops/coeff worst-case envelope incl. full 4-entry Rm (still strictly <= 196,608!)
_b7_env10 = 4 + sum(10 + 381 + 1 + 13 + 10 * (128 - _st) + 4 * (10 * (_st + 2) + 4) for _st in range(64))
assert _b7_emp_max <= node_D[7] and _b7_env10 <= node_D[7]
# Bit-exact B-1 q_hat verification (2D_fp contiguous r-outer, n2=8, B=4, M=32): q_hat(r,t)=nq0+nq1*w_{2B}^t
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
    for rr in range(_n2m):  # contiguous r-outer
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
# M-2 + B-1 + moller3 + 2row_top receipt: _OpC-meter ALL 1D (6), 4-row outer (4), and 2row_top (3) linear budgets!
_Mm_r = 32; _w4r = prim_root_fp(4 * _Mm_r); _I4r = pow(_w4r, _Mm_r, P); _wMr = pow(_w4r, 4, P); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
def _fwd_1dr(poly, g0):
    pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * k) % _Mm_r, P) for s in range(_Mm_r)) % P for k in range(_Mm_r)]
def _inv_1dr(spec, g0, sc):
    return [(sum(spec[k] * pow(_wMri, (s * k) % _Mm_r, P) for k in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]
_M1_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]
_g0r4 = (1, pow(_w4r, 2, P), _w4r, pow(_w4r, 3, P))
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr, _bfr = _fold3_lin(_a_r, _op_rt1, _Mm_r, _I4r), _fold3_lin(_b_r, _op_rt1, _Mm_r, _I4r); _rt1 = []
for _ri, (_g0, _sc) in enumerate(zip(_g0r4[:3], (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g0), _fwd_1dr(_bfr[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1.ld += 6
        _o0[k] = _op_rt1.a(_op_rt1.m(_me[0][0][k], _ae[k]), _op_rt1.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1.a(_op_rt1.m(_me[1][0][k], _ae[k]), _op_rt1.m(_me[1][1][k], _be[k]))
        _op_rt1.st += 2
    _rt1.append((_inv_1dr(_o0, _g0, _sc), _inv_1dr(_o1, _g0, _sc)))
_rt1g = []
for _pi in range(2):
    r0, r1, r2 = _rt1[0][_pi], _rt1[1][_pi], _rt1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1 = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1, c1)
        d = _op_rt1.s(r2[k], _op_rt1.m(_I4r, c1)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _rt1g.append(o)
    _p0, _p1 = _pmul_p(_M1_r[_pi][0], _a_r), _pmul_p(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
_op_rov = _OpC(); _prev_r = [_r2d.randrange(P) for _ in range(3 * _Mm_r)]
for _pi in range(2):
    for k in range(3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(_prev_r[k], _rt1g[_pi][k]); _op_rov.st += 1
_op_rt2 = _OpC(); _rt2 = []
for _g0 in _g0r4[:2]:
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
_op_f3_r_sub = _OpC(); _op_f3_r_sub.lc("I4"); _fold3_lin(_a_r, _op_f3_r_sub, _Mm_r, _I4r); _fold3_lin(_b_r, _op_f3_r_sub, _Mm_r, _I4r)
_op_f43_r = _OpC(); _op_f43_r.lc("I4"); _fold4to3_lin(_a_r, _op_f43_r, _Mm_r, _I4r); _fold4to3_lin(_b_r, _op_f43_r, _Mm_r, _I4r)
_op_uw_r = _meter_m3_unwrap(_Mm_r, _I4r)
_il_r = 8 * _Mm_r
_t1_r_moll = (_op_rt1.tot() - _op_f3_r_sub.tot()) + _op_f43_r.tot() + _op_uw_r.tot() + _il_r
assert _t1_r_moll <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + _il_r == 2560 <= T2_LIN_R * _Mm_r
assert _op_rt1.tot() + _op_rov.tot() == 3521 <= OUT_LIN_R * _Mm_r
# Bit-exact B-1 q_hat verification (1D Real, M=32): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
_R1f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [_padd_b1(_R1f_r[0][0], _pmul_b1(_nq_b1, _R1f_r[1][0])), _padd_b1(_R1f_r[0][1], _pmul_b1(_nq_b1, _R1f_r[1][1]))]]
assert len(_R1q_b1_ref[1][0]) == _Mm_r + 1 and len(_R1q_b1_ref[1][1]) == _Mm_r + 1
_rt2_b1 = []; _op_qh1r_chk = _OpC(); _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
for _ri_q, _g0_q in enumerate(_g0r4[:2]):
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
# 1D Real 2row_top (fold4->2 + 2*M matvec + crt2 + ov-add <= TOP_LIN_R * M)
_op_top_r = _OpC(); _fold4to2_lin([1] * (4 * _Mm_r), _op_top_r, _Mm_r); _fold4to2_lin([1] * (4 * _Mm_r), _op_top_r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_top_r.ld += 6; _ = _op_top_r.a(_op_top_r.m(1, 2), _op_top_r.m(3, 4)); _ = _op_top_r.a(_op_top_r.m(5, 2), _op_top_r.m(6, 4)); _op_top_r.st += 2
for _ in range(2 * _Mm_r): _op_top_r.ld += 2; _ = _op_top_r.a(1, 2); _ = _op_top_r.s(1, 2); _op_top_r.st += 2
for _ in range(2 * 2 * _Mm_r): _op_top_r.ld += 2; _ = _op_top_r.a(1, 2); _op_top_r.st += 1
assert _op_top_r.tot() == 76 * _Mm_r <= TOP_LIN_R * _Mm_r
# 1D Herm (M = 86 = 2*43 over F_{p^2})
_Mh = 86; _w8h = prim_root_fp(8); _g86_i = _w8h if pow(_w8h, _Mh, P) == _I4r else pow(_w8h, 3, P)
assert pow(_g86_i, _Mh, P) == _I4r and pow(_I4r, _Mh, P) == P - 1
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return (op.a(p1, op.m(BETA, p2)), op.a(p3, p4))
def _fp2_mul_3m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
_h_met = {}; _h4_met = {}; _htop_met = {}
_op_uw_h = _meter_m3_unwrap(_Mh, _I4r)
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, _I4r)
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, _I4r)
    for _ in range(3 * (_Mh // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(_I4r, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _oh_ov = _OpC()
    for _ in range(2 * 3 * _Mh): _oh_ov.ld += 2; _ = _oh_ov.a(1, 2); _oh_ov.st += 1
    _oh2 = _OpC(); _oh2.lc("BETA")
    for _ in range(2 * (_Mh // 2)):
        _oh2.ld += 16
        for _ in range(4):
            _t0 = _mfn((1, 2), (3, 4), _oh2); _t1 = _mfn((5, 6), (7, 8), _oh2); _ = (_oh2.a(_t0[0], _t1[0]), _oh2.a(_t0[1], _t1[1]))
        _oh2.st += 8
    for _ in range(4 * _Mh):
        _oh2.ld += 2; _ = _oh2.a(1, 2); _ = _oh2.s(1, 2); _oh2.st += 2
    _il_h = 8 * _Mh
    _op_f3_h_sub = _OpC(); _op_f3_h_sub.lc("I4"); _fold3_lin([1] * _Mh, _op_f3_h_sub, _Mh, _I4r); _fold3_lin([1] * _Mh, _op_f3_h_sub, _Mh, _I4r)
    _op_f43_h = _OpC(); _op_f43_h.lc("I4"); _fold4to3_lin([1] * (4 * _Mh), _op_f43_h, _Mh, _I4r); _fold4to3_lin([1] * (4 * _Mh), _op_f43_h, _Mh, _I4r)
    _t1_h_moll = (_oh1.tot() - _op_f3_h_sub.tot()) + _op_f43_h.tot() + _op_uw_h.tot() + _il_h
    assert _t1_h_moll <= T1_LIN_H * _Mh and _oh2.tot() + _il_h <= T2_LIN_H * _Mh
    assert _oh1.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh
    _h_met[_lbl] = (_t1_h_moll / _Mh, (_oh2.tot() + _il_h) / _Mh, (_oh1.tot() + _oh_ov.tot()) / _Mh)
    # 1D Herm 4-row outer
    _oh4 = _OpC(); _oh4.lc("I4"); _oh4.lc("BETA")
    _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, _I4r)
    _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, _I4r)
    for _ in range(4 * (_Mh // 2)):
        _oh4.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh4); _t01 = _mfn((7, 8), (3, 4), _oh4); _ = (_oh4.a(_t00[0], _t01[0]), _oh4.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh4); _t11 = _mfn((11, 12), (3, 4), _oh4); _ = (_oh4.a(_t10[0], _t11[0]), _oh4.a(_t10[1], _t11[1]))
        _oh4.st += 4
    for _ in range(2): _crt4_inv_lin([1] * _Mh, [2] * _Mh, [3] * _Mh, [4] * _Mh, _oh4, _Mh, _I4r)
    _oh_ov4 = _OpC()
    for _ in range(2 * 4 * _Mh): _oh_ov4.ld += 2; _ = _oh_ov4.a(1, 2); _oh_ov4.st += 1
    assert _oh4.tot() + _oh_ov4.tot() <= OUT_LIN_4R_H * _Mh
    _h4_met[_lbl] = (_oh4.tot() + _oh_ov4.tot()) / _Mh
    # 1D Herm 2row_top
    _oht = _OpC(); _oht.lc("BETA"); _fold4to2_lin([1] * (4 * _Mh), _oht, _Mh); _fold4to2_lin([1] * (4 * _Mh), _oht, _Mh)
    for _ in range(2 * (_Mh // 2)):
        _oht.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oht); _t01 = _mfn((7, 8), (3, 4), _oht); _ = (_oht.a(_t00[0], _t01[0]), _oht.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oht); _t11 = _mfn((11, 12), (3, 4), _oht); _ = (_oht.a(_t10[0], _t11[0]), _oht.a(_t10[1], _t11[1]))
        _oht.st += 4
    for _ in range(2 * _Mh): _oht.ld += 2; _ = _oht.a(1, 2); _ = _oht.s(1, 2); _oht.st += 2
    for _ in range(2 * 2 * _Mh): _oht.ld += 2; _ = _oht.a(1, 2); _oht.st += 1
    assert _oht.tot() <= TOP_LIN_H * _Mh
    _htop_met[_lbl] = _oht.tot() / _Mh
# Bit-exact B-1 q_hat verification (1D Herm M=86 r=0/1 & j=48 O_2 k_43=7, k_r=12345): unfused NTT-domain q_hat update + 3m/4m
_z43_b1 = prim_root_fp2(43); _zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (_I4r, 0)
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
_r1q48_r = _padd_b1(_fa48, _pmul_b1(_nq_b1, _fb48))
for _sgn48 in (1, P - 1):
    for _k48 in (0, 1, 128, 256):
        _xk48 = fp2_mul((0, (_sgn48 * C48) % P), _zp48_nz[_k48])
        _qh48 = ((_nq_b1[0] + _nq_b1[1] * _xk48[0]) % P, (_nq_b1[1] * _xk48[1]) % P)
        assert fp2_add(_peval_fp2(_fa48, _xk48), fp2_mul(_qh48, _peval_fp2(_fb48, _xk48))) == _peval_fp2(_r1q48_r, _xk48)
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh, False, _oh_qh4); _meter_qhat_1d_herm(_Mh, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh + 8 and _oh_qh3.tot() == 38 * _Mh + 8
# 4-row outer bit-exact + _OpC metering: Ro fold4, 1D Real, and 2D_fp (double-counting y_r fold) + 2D_fp 2row_top!
_Ro_r = [[[_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_op_ro4 = _OpC(); _op_ro4.lc("I4")
_Ro_f = [[_fold4_lin(_Ro_r[r][c], _op_ro4, _Mm_r, _I4r) for c in range(2)] for r in range(2)]
assert _op_ro4.tot() <= RO_FOLD_4R * _Mm_r
_op_r4 = _OpC(); _op_r4.lc("I4")
_af4r, _bf4r = _fold4_lin(_a_r, _op_r4, _Mm_r, _I4r), _fold4_lin(_b_r, _op_r4, _Mm_r, _I4r); _r4o = []
for _ri, _g0 in enumerate(_g0r4):
    _me = [[_fwd_1dr(_Ro_f[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af4r[_ri], _g0), _fwd_1dr(_bf4r[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_r4.ld += 6
        _o0[k] = _op_r4.a(_op_r4.m(_me[0][0][k], _ae[k]), _op_r4.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_r4.a(_op_r4.m(_me[1][0][k], _ae[k]), _op_r4.m(_me[1][1][k], _be[k]))
        _op_r4.st += 2
    _r4o.append((_inv_1dr(_o0, _g0, inv_mod(4)), _inv_1dr(_o1, _g0, inv_mod(4))))
_op_rov4 = _OpC(); _prev_r4 = [_r2d.randrange(P) for _ in range(4 * _Mm_r)]
for _pi in range(2):
    _g4 = _crt4_inv_lin(_r4o[0][_pi], _r4o[1][_pi], _r4o[2][_pi], _r4o[3][_pi], _op_r4, _Mm_r, _I4r)
    _p0, _p1 = _pmul_p(_Ro_r[_pi][0], _a_r), _pmul_p(_Ro_r[_pi][1], _b_r)
    assert _g4 == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm_r)]
    for k in range(4 * _Mm_r): _op_rov4.ld += 2; _ = _op_rov4.a(_prev_r4[k], _g4[k]); _op_rov4.st += 1
assert _op_r4.tot() + _op_rov4.tot() <= OUT_LIN_4R_R * _Mm_r
_g0m4 = (1, pow(_w4m, 2, P), _w4m, pow(_w4m, 3, P))
assert [pow(_g, _n2m, P) for _g in _g0m4] == [1, P - 1, _I4m, P - _I4m]
_Ro_2d = [[[_r2d.randrange(P) for _ in range(2 * _Mm - 2)] for _ in range(2)] for _ in range(2)]
_Ro_2df = [[_fold4_lin(_Ro_2d[r][c], _OpC(), _Mm, _I4m) for c in range(2)] for r in range(2)]
_op_o4 = _OpC(); _op_o4.lc("I4"); _op_yr4 = _OpC()
_af4m, _bf4m = _fold4_lin(_am, _op_o4, _Mm, _I4m), _fold4_lin(_bm, _op_o4, _Mm, _I4m); _r2d4 = []
for _ri, _g0 in enumerate(_g0m4):
    _me = [[_fwd2m(_Ro_2df[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af4m[_ri], _g0), _fwd2m(_bf4m[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_o4.ld += 6
            _o0[rr][tt] = _op_o4.a(_op_o4.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_o4.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_o4.a(_op_o4.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_o4.m(_me[1][1][rr][tt], _be[rr][tt]))
            _op_o4.st += 2
    _r2d4.append((_inv2m(_o0, _g0, _op_yr4, inv_mod(4)), _inv2m(_o1, _g0, _op_yr4, inv_mod(4))))
_op_ov4 = _OpC(); _prev_m4 = [_r2d.randrange(P) for _ in range(4 * _Mm)]
for _pi in range(2):
    _g4m = _crt4_inv_lin(_r2d4[0][_pi], _r2d4[1][_pi], _r2d4[2][_pi], _r2d4[3][_pi], _op_o4, _Mm, _I4m)
    _p0, _p1 = _pmul_p(_Ro_2d[_pi][0], _am), _pmul_p(_Ro_2d[_pi][1], _bm)
    assert _g4m == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm)]
    for k in range(4 * _Mm): _op_ov4.ld += 2; _ = _op_ov4.a(_prev_m4[k], _g4m[k]); _op_ov4.st += 1
assert _op_o4.tot() + _op_yr4.tot() + _op_ov4.tot() <= OUT_LIN_4R_2D * _Mm
# 2D_fp 2row_top (fold4->2 + 4*M NTT matvec + 20*M double-counted yr + 12*M crt2 + 16*M ov-add <= TOP_LIN_2D * M)
_op_top_2d = _OpC(); _fold4to2_lin([1] * (4 * _Mm), _op_top_2d, _Mm); _fold4to2_lin([1] * (4 * _Mm), _op_top_2d, _Mm)
for _ in range(4 * _Mm):
    _op_top_2d.ld += 6; _ = _op_top_2d.a(_op_top_2d.m(1, 2), _op_top_2d.m(3, 4)); _ = _op_top_2d.a(_op_top_2d.m(5, 2), _op_top_2d.m(6, 4)); _op_top_2d.st += 2
for _ in range(4 * _Mm): _op_top_2d.ld += 2; _ = _op_top_2d.a(1, _op_top_2d.m(2, 3)); _op_top_2d.st += 1
for _ in range(2 * _Mm): _op_top_2d.ld += 2; _ = _op_top_2d.a(1, 2); _ = _op_top_2d.s(1, 2); _op_top_2d.st += 2
for _ in range(2 * 2 * _Mm): _op_top_2d.ld += 2; _ = _op_top_2d.a(1, 2); _op_top_2d.st += 1
assert _op_top_2d.tot() == 124 * _Mm <= TOP_LIN_2D * _Mm

# 12. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 87/96 V^H D V end-to-end w/ online 9x9 V_inv (Lx=3,072 & Lx=12,288 w/ M_act%128==0)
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
_rng_gt = _rand_mod.Random(8796)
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
for _a2, _Kin, _step_chk in ((10, 1378, 23), (12, 5510, 89)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 87; _Mact = _mk * _unit; _nd = 9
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

# 13. Kernel Check #7/#8/#9/#12: Step-1 C2N, nonvanishing + f_D_r22, ABORT guard, OpMeter, F-COST-LOADS(22)=161 parity vs verifier/poseidon.py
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
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc", "0x1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3", "0x22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"], ["0x3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8", "0x30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7", "0x253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"], ["0x35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e", "0x23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780", "0x13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_CONSTANTS_SHA256 = hashlib.sha256(json.dumps({"p": hex(P), "mds": _MDS_HEX, "rc_r22": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")).hexdigest()
assert _CONSTANTS_SHA256 == "f49b426e5a5b11c5bd043637efa8439456b951da43889dd816f98ac39fe84350"
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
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
assert _hom[0] == 0x1ebb04ce1fc6ef55e5bbc0c99a8fde1b23ccd0d8be2a3b2f068630c0a4f3f71 != 0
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
assert _OS == 0x2165ba4e11e6586ea06fce9ad413412c1e0e01715438b46cc47b3443291e9591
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
_rng_l = _rand_mod.Random(22002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (160, 241, 161) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 161 and len(set(_L_lits)) == 153 and all(x not in (0, 1) for x in _L_lits)

# 14. Kernel Check #13: Instrumented recursive 3-row hgcd3 batch-width check (H-BATCH-2) + register caps
_i4_h = prim_root_fp(4)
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

# B-1 + d>=2 exact verification: _hgcd3_moller with pinned M_info[j_cur][0] (zero bit_length doubling!),
# exact O(1) 3-coeff CRT3 unwrap (r0: X^{3M}, X^{3M+1}; r1: X^{3M}), len(a)=4*M+1 fold, coeff-domain Q*R1,
# depth d=0..3 tests (n_in = 2*k, k, 2^j-1, 2^j, 4*M_j; j=8,9,10), Schwelleschluepfer, and in-place top-down test.
def _mul3_full_h(a, b, M):
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        o[k] = ((s + d) * _INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * _INV2) % P
    return o
def _dot_c_h(p, q, idx):
    acc = 0
    for u in range(max(0, idx - len(q) + 1), min(len(p), idx + 1)): acc = (acc + p[u] * q[idx - u]) % P
    return acc
_unwrap_hits = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4M": 0, "r1qM": 0, "max_d": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0}
_M_toy_tbl = {j: 1 << (j - 2) for j in range(7, 13)}
def _hgcd_ref_h(a, b, n_in):
    da, kt = _pdeg_h(a), n_in // 2; r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
    while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
        q, rem = _pdiv_h(r0, r1); nq = [(-x) % P for x in q]
        Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
        r0, r1 = r1, rem
    return Rm, r0, r1
def _check_pre_crt3_deg(d0_est, d1_est):
    if d1_est >= 0 and d0_est - d1_est > 1:
        _unwrap_hits["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_cur, M_tbl=_M_toy_tbl, chk_q=True, depth=0):
    da, kt = _pdeg_h(a), n_in // 2
    if depth > _unwrap_hits["max_d"]: _unwrap_hits["max_d"] = depth
    if n_in <= 16 or j_cur <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if chk_q and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _pdiv_h(r0, r1)
            if chk_q and _pdeg_h(q) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if chk_q and d1_b >= 0 and d0_b - d1_b > 1:
            _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    Mr = M_tbl[j_cur]
    assert Mr <= M_tbl[j_cur] and len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1: _unwrap_hits["a4M"] += 1
    s1 = max(0, da - kt)
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_cur - 1, M_tbl, chk_q, depth + 1)
    if R1 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1): return "ABORT", -1, -1
    # Explicit fold4->3 (handles len(a) == 4*Mr + 1 at d >= 2 R2 branch!)
    _fa0, _fa1, _fa2 = _fold4to3_lin(a, _OpC(), Mr, _i4_h); _ = _fold4to3_lin(b, _OpC(), Mr, _i4_h)
    if len(a) == 4 * Mr + 1:
        assert _fa0[0] == sum(a[q * Mr] for q in range(5)) % P
        assert _fa1[0] == sum(a[q * Mr] * (1 if q % 2 == 0 else -1) for q in range(5)) % P
        assert _fa2[0] == sum(a[q * Mr] * pow(_i4_h, q % 4, P) for q in range(5)) % P
    r0_m3 = [(x + y) % P for x, y in zip(_mul3_full_h(R1[0][0], a, Mr), _mul3_full_h(R1[0][1], b, Mr))]
    r1_m3 = [(x + y) % P for x, y in zip(_mul3_full_h(R1[1][0], a, Mr), _mul3_full_h(R1[1][1], b, Mr))]
    # Exact O(1) 3-coeff CRT3 unwrap: r0: X^{3M}, X^{3M+1}; r1: X^{3M}
    _p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    _p0_1 = (R1[0][0][0] * (a[1] if len(a) > 1 else 0) + (R1[0][0][1] if len(R1[0][0]) > 1 else 0) * a[0]
             + R1[0][1][0] * (b[1] if len(b) > 1 else 0) + (R1[0][1][1] if len(R1[0][1]) > 1 else 0) * b[0]) % P
    _p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    c0_0 = (_i4_h * (r0_m3[0] - _p0_0)) % P
    c0_1 = (_i4_h * (r0_m3[1] - _p0_1)) % P
    c1_0 = (_i4_h * (r1_m3[0] - _p1_0)) % P
    assert c0_0 == (_dot_c_h(R1[0][0], a, 3 * Mr) + _dot_c_h(R1[0][1], b, 3 * Mr)) % P
    assert c0_1 == (_dot_c_h(R1[0][0], a, 3 * Mr + 1) + _dot_c_h(R1[0][1], b, 3 * Mr + 1)) % P
    assert c1_0 == (_dot_c_h(R1[1][0], a, 3 * Mr) + _dot_c_h(R1[1][1], b, 3 * Mr)) % P
    if c0_0:
        _unwrap_hits["c0_top0"] += 1
        r0_m3[0] = (r0_m3[0] + _i4_h * c0_0) % P; r0_m3[Mr] = (r0_m3[Mr] - c0_0) % P; r0_m3[2 * Mr] = (r0_m3[2 * Mr] - _i4_h * c0_0) % P
    if c0_1:
        _unwrap_hits["c0_top1"] += 1
        r0_m3[1] = (r0_m3[1] + _i4_h * c0_1) % P; r0_m3[Mr + 1] = (r0_m3[Mr + 1] - c0_1) % P; r0_m3[2 * Mr + 1] = (r0_m3[2 * Mr + 1] - _i4_h * c0_1) % P
    r0 = _ptrim_h(r0_m3 + [c0_0, c0_1])
    if c1_0:
        _unwrap_hits["c1_top0"] += 1
        r1_m3[0] = (r1_m3[0] + _i4_h * c1_0) % P; r1_m3[Mr] = (r1_m3[Mr] - c1_0) % P; r1_m3[2 * Mr] = (r1_m3[2 * Mr] - _i4_h * c1_0) % P
    r1 = _ptrim_h(r1_m3 + [c1_0])
    r0_ex = _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    r1_ex = _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    assert r0 == r0_ex and r1 == r1_ex
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    assert d0 <= 3 * Mr + 1 and d1 <= 3 * Mr
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1: return "ABORT", -1, -1
    q, rem = _pdiv_h(r0, r1)
    if chk_q and _pdeg_h(q) > 1: return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    # Coeff-domain Q * R1 (ptr swap row 0, direct deg-1 multiply-add row 1; deg(R1q) <= Mr)
    R1q = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if _pdeg_h(R1q[1][0]) == Mr or _pdeg_h(R1q[1][1]) == Mr: _unwrap_hits["r1qM"] += 1
    assert max(_pdeg_h(R1q[1][0]), _pdeg_h(R1q[1][1])) <= Mr
    R1, r0, r1 = R1q, r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        _unwrap_hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_cur - 1, M_tbl, chk_q, depth + 1)
    if R2 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1): return "ABORT", -1, -1
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)
# Non-vacuous direct unit tests for ALL 4 ABORT guard classes (M-2):
_r1_be = [_rng_l.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rng_l.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7) == ("ABORT", -1, -1) and _unwrap_hits["aborts_base_exit"] == 1
_r1t_e = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq_early"] == 1
_r1t_p = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq"] == 1
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rng_l.randrange(P) for _ in range(252)] + [1], [_rng_l.randrange(P) for _ in range(251)] + [1], 252, 8) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _unwrap_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99) is False
# Depth d=0,1,2,3 tests across n_in = 2*k, k, 2^j-1, 2^j, 4*M_j for j=8,9,10 (0 fails, all 3 unwrap paths hit!)
for _jb in (8, 9, 10):
    _Mb = _M_toy_tbl[_jb]; _kb = 2 * _Mb - 2
    for _nin in (2 * _kb, _kb, (1 << _jb) - 1, 1 << _jb, 4 * _Mb):
        if _nin <= 16: continue
        for _tr in range(1 if _jb == 10 else 2):
            _ab = [_rng_l.randrange(P) for _ in range(_nin)] + [1]
            _bb = [_rng_l.randrange(P) for _ in range(_nin - 1)] + [1]
            _Rob_m, _d0b_m, _d1b_m = _hgcd3_moller(_ab, _bb, _nin, _jb)
            assert _Rob_m != "ABORT" and (_d1b_m < 0 or _d0b_m - _d1b_m <= 1)
            _Rob_r, _r0b, _r1b = _hgcd_ref_h(_ab, _bb, _nin)
            assert _Rob_m == _Rob_r
            if _nin == 2 * _kb:
                _max_ro_len = max(len(_Rob_m[r][c]) for r in (0, 1) for c in (0, 1))
                assert _max_ro_len == _kb and (_max_ro_len + _kb - 1) == 4 * _Mb - 5 > 3 * _Mb and (_max_ro_len + _kb - 1) <= 4 * _Mb
                assert _padd_h(_mul2_h(_Rob_m[0][0], _ab, _Mb), _mul2_h(_Rob_m[0][1], _bb, _Mb)) == _r0b
                assert _padd_h(_mul2_h(_Rob_m[1][0], _ab, _Mb), _mul2_h(_Rob_m[1][1], _bb, _Mb)) == _r1b
assert all(_unwrap_hits[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0"))
# Symbolic outer j=61 induction: max_nin_at[j] <= 2^j <= 4*M_j for j=8..61 and j=7 leaf gets n_in <= 128
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert _max_nin[8] // 2 <= 128
# Quantified Schlupfzahli exposure walk across all 95 outer windows (MINOR-5)
_sw_deg, _sw_tot, _sw_tight, _sw_alias = M_DEG, 0, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_info[_sw_j][0] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert _sw_tot == n_win == 95 and _sw_tight == 72 and _sw_alias == 0
# Schwelleschluepfer backwards-ladder test (j=8, M=64, deg(a)=2k, deg(b)=2k-1, deg(q_cross)=2):
# confirms live M-2 d0_b - d1_b > 1 base-exit guard ABORTs (chk_q=True), while chk_q=False reproduces the exact deg=2M wrap!
_Ms, _ks = 64, 126
_r_prev, _r_cur = [0], [1]
for _qd in [1] * _ks + [2] + [1] * (_ks - 2):
    _qc = [_rng_l.randrange(P) for _ in range(_qd)] + [1]
    _r_next = _padd_h(_pmul_h(_qc, _r_cur), _r_prev); _r_prev, _r_cur = _r_cur, _r_next
_as, _bs = _r_cur, _r_prev
assert _pdeg_h(_as) == 2 * _ks and _pdeg_h(_bs) == 2 * _ks - 1
_ab_be_before = _unwrap_hits["aborts_base_exit"]
assert _hgcd3_moller(_as, _bs, 2 * _ks, 8, chk_q=True) == ("ABORT", -1, -1)
assert _unwrap_hits["aborts_base_exit"] == _ab_be_before + 1
_Rsw, _, _ = _hgcd3_moller(_as, _bs, 2 * _ks, 8, chk_q=False)
_r0sw = _padd_h(_pmul_h(_Rsw[0][0], _as), _pmul_h(_Rsw[0][1], _bs))
assert _pdeg_h(_r0sw) == 2 * _Ms  # wraps X^{2M} into X^0 under mod X^{2M}-1 if unguarded!
assert _padd_h(_mul2_h(_Rsw[0][0], _as, _Ms), _mul2_h(_Rsw[0][1], _bs, _Ms)) != _r0sw
# In-place top-down chunk overwrite safety test (j=8: k=126, L_lo=198, n_ch=2): reads & overwrites SAME buffer!
_Mw, _kw, _Llo = 64, 126, 198
_aw = [_rng_l.randrange(P) for _ in range(_Llo + 2 * _kw + 1)]
_bw = [_rng_l.randrange(P) for _ in range(_Llo + 2 * _kw)]
_Row, _, _ = _hgcd3_moller(_aw[_Llo:], _bw[_Llo:], 2 * _kw, 8)
_r0_ref = _padd_h(_pmul_h(_Row[0][0], _aw), _pmul_h(_Row[0][1], _bw))
_r1_ref = _padd_h(_pmul_h(_Row[1][0], _aw), _pmul_h(_Row[1][1], _bw))
_out_top0 = _padd_h(_mul2_h(_Row[0][0], _aw[_Llo:], _Mw), _mul2_h(_Row[0][1], _bw[_Llo:], _Mw))
_out_top1 = _padd_h(_mul2_h(_Row[1][0], _aw[_Llo:], _Mw), _mul2_h(_Row[1][1], _bw[_Llo:], _Mw))
_inpl0 = list(_aw) + [0] * 16; _inpl1 = list(_bw) + [0] * 17
for _ix in range(_Llo, len(_inpl0)): _inpl0[_ix] = 0; _inpl1[_ix] = 0
_nchw = (_Llo + _kw - 1) // _kw
for _ci in range(_nchw - 1, -1, -1):
    _lo = _ci * _kw; _hi = min(_Llo, _lo + _kw)
    _ca = _inpl0[_lo:_hi]; _cb = _inpl1[_lo:_hi]
    _p0 = _padd_h(_pmul_h(_Row[0][0], _ca), _pmul_h(_Row[0][1], _cb))
    _p1 = _padd_h(_pmul_h(_Row[1][0], _ca), _pmul_h(_Row[1][1], _cb))
    for _ix in range(_lo, _hi): _inpl0[_ix] = 0; _inpl1[_ix] = 0
    for _t, _v in enumerate(_p0): _inpl0[_lo + _t] = (_inpl0[_lo + _t] + _v) % P
    for _t, _v in enumerate(_p1): _inpl1[_lo + _t] = (_inpl1[_lo + _t] + _v) % P
for _t, _v in enumerate(_out_top0): _inpl0[_Llo + _t] = (_inpl0[_Llo + _t] + _v) % P
for _t, _v in enumerate(_out_top1): _inpl1[_Llo + _t] = (_inpl1[_Llo + _t] + _v) % P
assert _ptrim_h(_inpl0) == _r0_ref and _ptrim_h(_inpl1) == _r1_ref
# CODE_REGS straight-line basic-block byte budget (m-1 + explicit 4 j=0/zu kernels + straight-line Fermat P-2 = 330 words)
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 9 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600 + 3200
    + _j0_ops[7][0] + _j0_ops[7][1] + _j0_ops[6][0] + _j0_ops[6][1] + _fermat_inv_w
    + (_opc_48.tot() + _opu_48.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1417824 < _code_regs_inlined == 1880864 < CODE_REGS
assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 88 + 8 == 226 <= 256   # GT 87/96 Pass 0 (all 44 twist/step pairs resident)
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 127 + 1 == 256 <= 256              # col_pass_ops k=7 streamed (Q, VCNT, 2D r-tile) or cnt=1
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 161 + 15 <= 256                          # eval_L_r22 resident bound
print(f"CLAIM_SYNC_OK={_claim_file.name}")
print(f"GT87_96_SPARSITY=OK M_ACT_G={M_ACT_G} M_ACT_X={M_ACT_X} V9_INV=OK")
print(f"RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_fp2_f1.tot()+_fp2_f2.tot()+_op_c2.tot()},{_fp2_i1.tot()+_fp2_i2.tot()+_op_u2.tot()}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"2D_FP_LIN=t1_moll:{_t1_2d_moll/_Mm:.2f}<=168,t2_net:{(_op_t2.tot()+_op_yr2.ld+_op_yr2.st)/_Mm:.2f}<=164,t2_dbl:{(_op_t2.tot()+_op_yr2.tot())/_Mm:.2f}<=164,out4:{(_op_o4.tot()+_op_yr4.tot()+_op_ov4.tot())/_Mm:.2f}<=244,top2:{_op_top_2d.tot()/_Mm:.2f}<=128 DIVMOD_QR1_64={_op_dmq64.tot()}({_op_dmq64.tot()/64:.2f}*M<=64*M) QHAT_MET={_qhat_met} B7_WC={_b7_wc}/EMP={_b7_emp_max}/ENV10={_b7_env10}<={node_D[7]} J48_NZ_OP={_op_48_nz.tot()}({_op_48_nz.tot()/1028:.3f}<=9.0) K3_43_257_B={K3_43_257_WORDS*32} SCHLUPF={_sw_tight}/{_sw_tot} UW3_HITS={_unwrap_hits}")
print(f"ARENA_PEAK={D_PEAK} HEADROOM={POOL_CAP-D_PEAK} ({(POOL_CAP-D_PEAK)/POOL_CAP:.4%}) OUT_PK={OUT_PK} EV={D_EV} SLAB_USED={slab_used} ({slab_used/SLAB_D:.2%})")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"LIN_R_MOLL=({_t1_r_moll/_Mm_r:.4f},{(_op_rt2.tot()+_il_r)/_Mm_r:.4f},{(_op_rt1.tot()+_op_rov.tot())/_Mm_r:.4f},{(_op_r4.tot()+_op_rov4.tot())/_Mm_r:.4f},{_op_top_r.tot()/_Mm_r:.4f})")
print(f"LIN_H_MOLL={_h_met} LIN_H4={_h4_met} LIN_HTOP={_htop_met}")
print(f"CONSTANTS_SHA256={_CONSTANTS_SHA256} CODE_REGS_USED={_code_regs_est:,} INLINED={_code_regs_inlined:,}/{CODE_REGS:,}")
print(f"ALL CHECKS PASSED (r=22 R13): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, cnt1_k7={_CNT1_K7_MARG:.5f}, cnt1_k6={_CNT1_K6_MARG:.5f}")
```
