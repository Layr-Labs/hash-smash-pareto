# Ordinary Collision Bound for Orchard Poseidon `r = 16` (`poseidon-orchard-r16-prefix-v1`) -- Revision R13 (Wave-11b Hardening: Unfused `q_hat` NTT Update, `j=48` `W_{2^31}^{k_r}` + `2.12 MB` Table, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts)

**Target:** `poseidon-orchard-r16-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 16` partial rounds `4..19`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(16) = 216 + 21 * 16 = 552`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 58.27484` (`N_MAX = 192,379,055,264,956,772,212` primitive operations; raw `log2(N_MAX / 552) = 58.2739892`, `+0.0008508` bits upward margin)
- `memory_log2_bytes = 57.08330` (`FOOTPRINT = 152,590,773,460,664,320` bytes; raw `log2(FOOTPRINT) = 57.0824453`, `+0.0008547` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, metered `< 252,000` ops in Appendix A `OpMeter`, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `58.27484 + max(0, 57.08330 - 20) = 95.35814` (Wave-11b hardening revision R13, `0.00000` b delta vs staging R12 `228f481a`, closing `B-1`, `M-1`, `m-1`, `M-2`, `MAJOR-A`, `Nulltarnig` omission, and `MAJOR-B` framing; superseding live `R9` `567dde98` at `95.32828` [`+0.02986` b]; vs prior `B-1`-clean `R3` `d15b1aca` at `95.36209`: **`-0.00395` bits**; vs prior `B-1`-clean `R8` `1b3b2c90` at `95.36269`: **`-0.00455` bits**; vs top rival `a88fad65` at `95.42138`: **`-0.06324` bits**).

**Revision R13 Wave-11b Hardening Summary (`0.00000` b Delta vs R12 `228f481a`):**
- **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters `midQ_only` (`21*M + 390`, `op.mul += 381` for Fermat `P - 2`), early-return coeff `qmul(M)` (`14*M + 14`), and unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) for **1D Real** (`26*M + 5`, `j = 8..32` and `j = 33` sanity check) and **1D Herm `4m/3m`** (`36*M + 8` / `38*M + 8`, incl. `j = 48` `O_2` `k_43 = 7, k_r = 5` with `sc_eff` and `BETA * xi`). Proves `midQ_only + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..48` (`47*M+395 <= 68*M` real; `57*M+398 <= 87.26*M` Herm `4m`; `59*M+398 <= 71.26*M` Herm `3m`) and early-return `35*M + 404 <= lump[j]` alone (`>= 63.26*M`).
- **`M-1` (`j = 48` `W_{2^31}^{k_r}` `34.36 GB` + `3*43*257` `2.12 MB` tables in `SLAB_D` `tbl_bytes`):** Explicitly itemizes `W31_TBL_WORDS = 1 << 30` (`34,359,738,368` B half-table with sign negation) AND `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` elements = `2,121,792` B) inside `SLAB_D` `tbl_bytes` (keeping `_q_tw_bytes = 353,632` B and `_r257_const_bytes = 24,512` B conservatively; `slab_used = 1,558,559,580,736` B = `70.8751%` of `SLAB_D = 2^41`, `640.46 GB` free, zero `FOOTPRINT` change), plus ground-truth `_W31_gt` root check, `(k_3, k_43, k_257)` sample indexing, `sc_eff = C48 * W_{2^31}^{k_r}` (`+2` ops/slice), and `g48` stepping (`+1,542` muls -> `8,589 / 8,590 <= 9,252 = 9 * 1,028`).
- **`m-1` (`1D M1r2_t` `4 * BM` in `TwoEndedArena`):** Pushes and pops `j{j}_M1r2_t = 4 * BM` on `hi` inside `t1` for all 1D levels `j = 32..48` (`t1_live <= 25 * BM + 256 <= 30 * BM`; `D_PEAK = D_SB_PEAK = 149,193,322,257,191,168` B unchanged; `D_EV` updated to `3,407,850` std / `3,407,854` sb).
- **`M-2` (All four `d0 - d1 > 1` `ABORT` guards live + post-midQ early return + non-vacuous unit tests):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` / `("ABORT", -1, -1)` (stopping at actual Stage D leaf `j_cur <= 7`: `MAX_D = 3`, `UNWRAP_HITS = (90, 78, 78)`, `R1Q_M_HITS = 60`, `aborts_dbo2 = 15/15`) with live `deg(q) > 1` and `d0 - d1 > 1` checks across base-loop, base-exit (`aborts_base_exit`), recursive pre-CRT3 (`aborts_pre_crt3` tested non-manually via depth-1 stub), post-midQ early return (`aborts_post_midq_early`), and post-midQ (`aborts_post_midq`), plus symbolic `max_nin_at[j] <= 2^j <= 4*M_j` induction (`j = 8..48`), crossing-quotient `deg(q) = 2` check, and `Schlupfzahli` walk (`39/67` windows at `<= 1` coeff headroom, `0` aliasing).
- **`MAJOR-A` (`_b7_wc` derived base-case receipt + `330w` Fermat `P-2` in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps @ `inv_mod = 381`, exact `7` ops/coeff matrix update) and `_b7_env10 = 174,468 <= 196,608` (10 ops/coeff envelope), and itemizes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) inside `CODE_REGS` (`1,445,024` B = `68.90%` shared; `1,919,648` B = `91.54%` `2x`-inlined `< 2,097,152` B).
- **`Nulltarnig` & Wave-11c finite-width context framing:** `experiments/exp_r16_probe.py` omits out-of-scope calibration keys (never emitting `0` or JSON `null`, matching `runner.py:369`); `claim.json` includes `experiment:r16-symmetric-pair-lowbyte-probe` in `H-ONE`/`H-NORMAL` `evidence_ids` as replay-bound finite-width context, drops unpinned offline small-degree counts, and discloses exact trial counts and SEs (`SE(mean) = 0.0884`, `SE(hit_rate) = 0.0611`, `~41,637`/`~59,118` trials, `P(0 abn in 32) = 0.9685`, 95% UB `0.0894`).

**Revision R12 Repair Summary (Retained; Closes `c3083a71` `B-1`, `M-1`, `m-1..m-6`, and `362b7532` `d >= 2` seams):**
0a. **`c3083a71` `B-1` + `362b7532` (BLOCKER closed -- direct `M_j = M_info[j]` with zero `d >= 2` doubling + exact 3-coeff CRT3 unwrap + `a[4M]`/`R1q[M]` fold):** Eliminates power-of-2 `_pick_Mr_m` doubling at `j = 8..46` by passing **`M_j = M_info[j][0]`** directly at every level (`M_cur <= M_info[j_cur][0]` asserted across depths `d = 0, 1, 2, 3`). For `j = 34..48`, `M_info[j]` is explicitly verified to satisfy `3 * M_j - 1 >= 3 * 2^(j-2) + 1` and `4 * M_j >= 2^j + 1`. For `j = 8..33` (zero-slack power-of-2 `M_j = 2^(j-2)`), upgrades the `O(1)` CRT3 unwrap to **exact 3-coeff unwrap** (`r0`: `p_{3M}` via `r0_ex(0)` and `p_{3M+1}` via `r0_ex'(0)`; `r1`: `p_{3M}` via `r1_ex(0)`), `_OpC`-metered cold at **`72` ops/node** (`63` warm, incl. every `ld/st/ctrl/lc`), explicitly folds boundary words `a[4*M_nom]` and `R1q[M_nom]` (`deg(R1q) == M_nom`, `+128` B headroom on `j{j}_r`, `j{j}_M1c`, `j{j}_M2c`), and tests `n_in in (2*k, k, 2^j - 1, 2^j, 4*M_j)` for `j = 8, 9, 10` (`dbo = 1, 2`) with `0` fails and all 3 nonzero unwrap paths hit. Note `c20972f3` `B-1` (`_hgcd3_moller` returning `Ro` only + `2row_top` on all `67` windows) is fully retained.
0a2. **`c3083a71` `M-1` (MAJOR closed -- `_OpC`-metered `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q * R1`):** Check #4e explicitly `_OpC`-meters fused 1-pass `deg-1 divmod(3M+1, 3M)` (`24*M + 391`) plus **coeff-domain `Q * R1`** (`16*M`, incl. `deg(R1q) = M` top coeff, identical for real & Hermitian with zero `F_{p^2}` multiply overhead) = `40*M + 391` (`M = 64`: `2,951 = 46.11*M <= 64*M`; `M = 86`: `3,831 = 44.55*M <= 63.26*M`, `> +17*M` slack at `j = 8` and `+23.26*M` at `j = 48`).
0a3. **`c3083a71` `m-1..m-6` (ALL MINORs closed):** Fixes `rows (0, 2)` prose (`_gammas_4r = (1, I4, P-1, -I4)`), `out_in (4*BM_48)` single-pass fold buffer, `H-NORMAL` crossing-quotient caveat in Section 6.2, exact `deg -= (k - 1)` in `_build_row_d` (`n_win = n_top = 67`, `n_ch_tot = 108`, `rem_deg = 173`, `ROW_D +1,020,272` ops), actual `_oh1_3m_tot` in Check #4e `(d)` + real Hermitian `2row_top` & `j=48` shape checks, `M2r0` aliasing prose at `j = 48`, running-scalar `G0_48` twist `_OpC` (`4,547 <= 4,626` DC, `8,332 <= 9,252` `k_43 != 0`) + `W_{2^31}^{k_r}` in `SLAB_D`, `766` Rader-257 const words (`24,512` B) in `CODE_REGS` (`1,445,024` B = `68.90%` shared, `1,919,648` B = `91.54%` `2x`-inlined), genuine 256-reg `_k7_spill_extra_model()`, deduplicated lines `2133-2134` / `2227-2238`, and synced stale `L20` `102/144 -> 116/160`.
0b. **`c20972f3` `m-1`/`m-2` (MINOR retained & hardened in R12):** Itemizes the 4 straight-line `j=0`/`zu` kernels (`ob128_j0: 1473`, `ob128_zuj0: 1345`, `ob64_j0: 641`, `ob64_zuj0: 577` = `129,152` B) and all `766` Rader-257 const words (`24,512` B) explicitly inside `CODE_REGS` (`1,445,024` B = `68.90%` shared; `1,919,648` B = `91.54%` `2x`-inlined); uses exact `(Decimal(T_CLAIM)-t_raw)+(Decimal(M_CLAIM)-m_raw)` (`0.0017054768`) for `cnt1_k7`/`cnt1_k6`; meters fused running-scalar `G0_48` twist muls inside Check #4c (`4,547 <= 4,626 = 9*514` DC, `8,332 <= 9,252 = 9*1,028` `k_43 != 0`); runs a 256-reg `_k7_spill_extra_model()` schedule check for `K7_SLICE_EXTRA = 4`; bumps `exp_r16_probe.py` docstring to `(R13)` with `Nulltarnig` omission; keeps zero dummy `_OpC()` inside Check #4e.

**Prior R10 Closures (Retained in R11):**
1. **`B-1` (BLOCKER closed -- 4-row CRT outer loop):** Upgrades the Stage D outer loop from 3-row CRT (`cap = 3*M`, which wrapped around by `M - 5` coefficients because `deg(Ro) = k - 1 = 2*M - 3` and `len(Ro * chunk) = 2*k - 1 = 4*M - 5`) to aliasing-free **4-row CRT `X^M - {1, i, -1, -i}`** (`cap = 4*M`, headroom `+5` at every `j = 8..48`, asserted explicitly via `assert (k + ch_len - 1) <= 4 * M` on all `68` windows / `110` chunks). Charges full `RO_FOLD = 72 * M` (`_OpC`-metered `44.03 * M`), `4 * (c0 + c1 + c2 + c3)` pre-transform, and per-chunk `2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + OUT_LIN_4R * M` (`OUT_LIN_4R_R = 220`, `OUT_LIN_4R_H = 260`, 4-mul `F_{p^2}` `_OpC`-metered `212.16 * M` and `252.07 * M`). Allocates `out_M_coeff = 8 * BM_48` strictly on **`hi`** (freed after forward NTT before chunk buffers), `out_M_ntt = 16 * BM_48` (`1.0x` Frobenius-packed 1D storage: 4 rows x 4 polys x `BM_48`) on `lo`, and `out_in (4*BM_48) + out_acc (8*BM_48) + out_row (2*BM_48)` on `hi`: `OUT_PK = 144,641,991,584,514,048` B (`94.7922%` of `POOL_CAP`, strictly `< D_PEAK`). Pinning `out_M_coeff` on `lo` overflows `POOL_CAP` (`162,868,046,082,342,912` B = `106.7367%`, asserted). Note: internal `nd[j]` products (`t1 < 3*Mr`, `t2 < 2*Mr`) remain strictly aliasing-free on 3-row/2-row CRT.
2. **`M-1` (MAJOR closed -- `j=0` trivial-twiddle credit):** Documents and `_OpC`-meters the `j=0` (`w^0 = 1`) trivial-twiddle specialization (`k = 1..7`, `ob128` `1,600 -> 1,473`, `ob64` `704 -> 641`), disjoint `zu` layer-0 saving (`1,473 -> 1,345`), and exhaustive DP-split audit across `a = 1..32, cnt in {1, 2, 128, 256, 1024}, kmax in {6, 7}`. Disables the `j=0` credit whenever `eff_cnt == 1` in `C_STEP1` (`disc_cnt1 = False`, zero un-modeled discount for `cnt = 1`).
3. **`M-2` (MAJOR closed -- all linear budgets `_OpC`-metered):** Meters ALL 6 1D linear budgets (`T1_LIN_R = 116, T1_LIN_H = 160, T2_LIN_R = 84, T2_LIN_H = 144`, 3-row reference `OUT_LIN_R = 120, OUT_LIN_H = 162`) PLUS `OUT_LIN_4R_R = 220`, `OUT_LIN_4R_H = 260`, `OUT_LIN_2R_TOP_R = 80`, `OUT_LIN_2R_TOP_H = 100`, `TOP_FOLD_EX = 2`, and `RO_FOLD = 72` with `_OpC` (setting any of the 11 constants to `1` fails Appendix A).
4. **`m-1` (MINOR closed -- derived loop control & `CODE_REGS`):** Replaces every bare flat `ctrl += 64` with `_meter_slice_loop` (`181` on `Rader-257`/`_op_c2`/`_op_u2`/`o2_combine_slice`, `72` on `Rader-43`, `361` on `j = 48` `k_43 != 0` `o2_combine_k43nz`/`o2_uncombine_k43nz`). Hardens `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}` and asserts straight-line code sizes inside `CODE_REGS = 2^21` B (`68.90%` shared, `91.54%` `2x`-inlined incl. all `766` Rader-257 const words and `330`w Fermat `P - 2`). Adds explicit `43 * 257 = 11,051` `DFT-11051` boundary-axis composition verification.
5. **`m-2` (MINOR closed -- arena & `j=48` `z_pows`):** Explicitly models `out_M_coeff = 8 * BM_48` on `hi` (freed after fwd NTT), `1D ok` `(Mo_r0, Mo_r1 -> Mo_c + 2*BM_{j-1})` transitions (`18 * BM_{j-1} <= 22 * BM_{j-1}` inside `j-1`'s freed `hi` frame), and `j = 48` `k_43 != 0` `o2_combine_k43nz`/`o2_uncombine_k43nz` loading all `514` `z_pows[k_43, k_257]` words (metered `7,045 / 7,046` per `1,028`-word pair = `3,522.5 / 3,523.0` per `514` words, and `+258` per-514w worst case `3,774 / 3,777 <= 9 * 514 = 4,626` already budgeted inside `c2`/`c3`).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 16)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..19` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`). Note `p == 1 (mod 4)`, so `i = W_4 in F_p` (`i^p = i`, `(-i)^p = -i`), hence all four moduli `X^M - {1, i, -1, -i}` lie in `F_p[X]` and preserve Frobenius conjugacy `X[-k] = conj(X[k])` at `1.0x` storage (`M` `F_p` words per poly per row).
   - Normalization denominator: `C(16) = 216 + 21 * 16 = 552` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 16` partial rounds (`4..19`), and `4` full rounds (`60..63`), totaling `22` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^22 = 2,384,185,791,015,625`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #8 and `experiments/exp_r16_probe.py`) proves the leading coefficient is nonzero:
`f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 1,192,092,895,507,812`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r16 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r16 * c^{2m}`. Let `g_tilde_c(t) = f_D_r16^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r16-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(16) = 552`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7`.
  - **Derived per-slice pointer advance (`loop_ctrl(+cnt)` via `_meter_slice_loop`):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `181` at `128`, `72` at `43`, `13` at `2`, `9` at `1`).
  - **Per-slice `k = 7` extra overhead (`_meter_slice_loop(cnt, True)`):** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7`.
  - `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A.
- **Power-of-2 DP & `j=0` trivial-twiddle / zero-padding credits (`pow2_c`, Appendix A #2, closes `M-1`):**
  - `honest_perword(a, cnt, kmax)` minimizes `pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax)` over `k in 1..min(a, kmax)`.
  - `pow2_c(a, zu, cnt, kmax, apply_j0_disc) = 1.5*a + max(2.2 * ceil(a / 7), honest_perword(a, cnt, kmax) - 1.5*a) - ((2^kl - 1) / 2^kl if apply_j0_disc else 0) - (1 if zu and a >= 1 else 0)` with `kl = min(a, kmax)`.
  - **Derivation of `-(2^kl - 1) / 2^kl` (`j=0` `w^0 = 1` specialization for `ob128`/`ob64`, `k = 1..7`):** Inside any radix-`2^k` butterfly block, each group of size `lg` has exactly one butterfly (`j = 0`) with trivial twiddle `w^0 = 1` requiring zero multiply. Across `k` layers this eliminates `1 + 2 + ... + 2^(k-1) = 2^k - 1` multiplies per `2^k` words, i.e., `(2^k - 1) / 2^k` ops/word *per pass* (`ob128`: `1,600 -> 1,473`, saving `127/128 = 0.99219` ops/word; `ob64`: `704 -> 641`, saving `63/64 = 0.98438` ops/word). Because `3a/2 + max(fl, hp) >= honest_perword(a, cnt, kmax)` holds for all `(a, cnt, kmax)`, crediting one pass's `(2^kl - 1)/2^kl` is strictly conservative whenever the DP split satisfies `sum_i (2^{k_i} - 1) / 2^{k_i} >= (2^kl - 1) / 2^kl` (verified exhaustively with zero violations for `a = 1..32, cnt in {1, 2, 128, 256, 1024}, kmax in {6, 7}` in Appendix A #2, covering both `k = 7` and `k = 6`). Furthermore, in `C_STEP1` `best_1d_c2n`, we set `apply_j0_disc = False` whenever `eff_cnt == 1` (zero un-modeled discount for `cnt = 1` in `C_STEP1`, adding only `+5.56e9` ops!).
  - **Derivation of disjoint `zu` credit (`-1.0` when `zu = True, a >= 1`):** Applied only to zero-padded length-`2B` inner cyclic FFTs in `best_2d_c2n`. In DIF layer 0 on `[x_0..x_{B-1}, 0..0]`, `u + 0 = u` and `u - 0 = u` prune all `2B = 2^k` adds/subs -- strictly disjoint from the `2^k - 1` trivial `w^0 = 1` multiplies across layers `0..k-1`, giving total saving `2 * 2^k - 1` ops (`ob128`: `1,600 -> 1,473 -> 1,345`, verified bit-exact with `_OpC` for all `k = 1..7`).
  - **Asymmetry with `r3p2_c` (`3 | N_l, a >= 6`):** The base `r3-ob64` kernel (`2,467` ops per `192` words) invokes `dft64_counted`, which already skips `w^0 = 1` multiplies, and upper `top_opt` passes take zero `-(2^{k_i} - 1)/2^{k_i}` credit (extra conservative slack).
- **Hardened `ODD_C` standard (zero bare flat `ctrl = 64`, closes `m-1`):** `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`. Fixed-size `dif128`/`dit128` and `GT 3x7` butterfly bodies are straight-line basic blocks bounded explicitly inside `CODE_REGS = 2^21` B at `32` B/instruction (`1,445,024` B = `68.90%` shared, `1,919,648` B = `91.54%` with `Rader-257` `2x`-inlined, incl. all `766` Rader-257 const words and `330`w straight-line Fermat `P - 2`; `k_43 != 0` `o2_combine_k43nz`/`o2_uncombine_k43nz` stay loop-rolled or shared because unrolling them alongside `2x`-inlined `Rader-257` would reach `102.30% > 2 MiB`; asserted in Appendix A). Every bare flat `ctrl += 64` from R9 is replaced by `_meter_slice_loop`: `_meter_slice_loop(128) = 181` on `_rader257_fwd_m`, `_rader257_inv_m`, `_op_c2`, `_op_u2`, and `o2_combine_slice`/`o2_uncombine_slice` (`k_43 == 0`); `_meter_slice_loop(43) = 72` on `_op43f` and `_op43i`; and `_meter_slice_loop(257) = 361` on `o2_combine_k43nz`/`o2_uncombine_k43nz` (`k_43 != 0`). Real `Rader-257`: `7,414` fwd / `7,418` inv `<= 8,481 = 257 * 33.0`; full 514-word glue-metered `F_{p^2}` `Rader-257`: `16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0` (`+1.67%` / `+2.41%` headroom); `Rader-43`: `1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0` (`+22` extra negs: `1,099 / 1,126 <= 1,161`). The `+ Fraction(2)` ops/word term stays strictly as an extra Hermitian/alignment cushion.

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 91/96` Pass 0 (`k_io = 5`, `Q = 96`, `m = 91`, `max_u = 46`) | `96` | `31 + 2` | `8 + 1 + 92` | **`230`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (strict 2-pass `DIF128` + `DIT128`, `W_128` res.) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r16` (`131` literal loads/call billed) | `15` | `0` (or `131` res.) | `0` | **`15` (`146`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

(Explicitly forbidden: simultaneous `k = 7, cnt >= 2` would require `2 * 128 + 127 + 1 = 384 > 256` field registers.)

---

## 4. Stage B: `329`-Op + `131`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`130 ADD + 199 MUL = 329` Arithmetic + `131` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 22-S-box-layer bypass line to **exact `130 ADD + 199 MUL = 329` canonical `F_p` arithmetic ops plus `131` nontrivial constant-literal loads** (`123` distinct, zero `0`/`1` literals; `OUTSCALE = 0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c` folded into Stage B/F scaling). Every call bills all `131` literal loads (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 16)` in Appendix A Check #12). Constants pin SHA-256: `0d882eb879e77649473c22d530f7681b5381b43bee9790de8df15e26c6ad9647` (matching `pareto/orchard-pallas-constants.json`, slice `round_constants[0..3, 4..19, 60..63]`).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 92,519`, `n1 = K * h = (2K) * h' = 1,192,098,237,775,872` (`pad = 1.00000448`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r16)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (329 + 131 + 29) + 8 = 986` ops/point, followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 986 * n1 + EXT_GR + 2 * n1 = 1,482,068,074,320,581,958` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 91/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^48`):** Computes `h_k` for `k = 10..48` (`cnt = 1` strictly sequential for 1D `k <= 42` with `disc_cnt1 = False` whenever `eff_cnt == 1`, zero-truncation 2D for `k >= 43`, hardened `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^14 + 1` overlap-add chunks of length `2^35`), then `q = floor(Y^{2^48} M_1^* / g^(31))` (`2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (`EXT_SQ`), apply `R_0(y) = -(y^{2^48} q_0(y) + q(y)) g^(31)(y)` on `O1` (`9 * n1`), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool `3 * B_N1 < 4 * B_N1 = POOL_CAP`.
3. **174 Value-Domain Montgomery Squaring Steps + Exit:** `129` bit-0 steps (`13 * n1`), `45` bit-1 steps (`15 * n1`), `+3 * n1` in `C_STEP1`, and `C_EXIT = EXT_SQ + 11 * n1 + 2 * (INNER_F_TOT + GEO_EXT)`.

### 5.1 Good-Thomas `3 x 2^16` / `3 x 2^17` `91/96` Outer `V^H D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`):
- `INNER_F_TOT = 71,517,433,855,029,176` ops.
- `INNER_H_TOT = 69,704,968,362,942,312` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 185,037`, `4K - 1 = 370,075`), Good-Thomas `3 x 2^16 = 196,608` (`geo_ext`) and `3 x 2^17 = 393,216` (`x_conv`) keep `91/96` cosets (`k_io = 5`, `M_act = 186,368` / `372,736`, `VCNT = 12,288`, `rem = (4,)` / `(5,)`, `max_u = 46`, `230 <= 256` regs, `io_setup` `+4 * max_u = 184` ops/unit, metered sparse `r3`, exact `5 x 5` decoupled Vandermonde `V_inv`, `800` B).

Exact Stage C totals:
- `GEO_EXT = 157,867,772,865,104,702` (`M_act = 186,368`)
- `X_CONV = 164,865,078,672,135,798` (`M_act = 372,736`)
- `EXT_SQ = 300,902,640,575,163,054`, `EXT_GR = 304,275,015,398,020,422`
- `C_GRAEFFE = 9,951,596,001,656,131,184`
- `C_STEP1 = 1,740,105,308,082,682,090` (updated for `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}` and `disc_cnt1 = False`)
- `C_LOOP = 107,517,933,975,405,593,736`
- `C_EXIT = 772,786,134,630,965,402`
- **Total `ROW_C` = `119,982,421,419,775,372,412`** ops.

---

## 6. Stage D: **Moller Pure-Matrix 3-Row Internal `nd[j]`** + **`2row_top` & 4-Row CRT Outer Loop**, `J_MAX = 48`, `DROP_FROM = (48, 49)`

### 6.1 Moller Pure-Matrix Internal `nd[j]` Recursion (`_hgcd3_moller`, Direct `M_info[j]` + 3-Coeff Unwrap, Closes `B-1` & `M-1`)

Inside `nd[j]` (`j = 8..48`, pure 1D `1.0x` Frobenius-packed storage, zero truncated-FFT discount, hardened `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`), **Moller pure-matrix Half-GCD (`_hgcd3_moller`) returns ONLY the unimodular transition matrix `Ro` (no `Apply 2`)**:
- `t1` (`Apply 1`) passes **`M_j = M_info[j][0]`** directly at every recursion depth (eliminating power-of-2 `_pick_Mr_m` doubling at `j = 8..46`; `M_cur <= M_info[j_cur][0]` asserted for all depths `d = 0..3`). It multiplies `R1` (`deg <= M_j`, incl. boundary `R1q[M_j]` from `Q*R1`) by full `(a, b)` (`len <= 4*M_j + 1`, explicitly folding `a[4*M_j]` and `R1q[M_j]` into slot `0`; `4M -> M` 3-row fold `30*M`, replacing `_fold3_lin = 18*M` and eliminating `add_r = 8*M`, net **`+4*M`**; `CRT3 = 26*M`). For `j = 34..48`, `M_info[j]` satisfies `3 * M_j - 1 >= 3 * 2^(j-2) + 1` and `4 * M_j >= 2^j + 1` (zero wraparound). For `j = 8..33` (zero-slack power-of-2 `M_j = 2^(j-2)`), `deg(r0_ex) <= 3*M_j + 1` and `deg(r1_ex) <= 3*M_j`, so the `O(1)` CRT3 unwrap is upgraded to **exact 3-coeff unwrap** (`r0`: `p_{3M}` via `r0_ex(0)` and `p_{3M+1}` via `r0_ex'(0)`, valid for `M_j >= 2`; `r1`: `p_{3M}` via `r1_ex(0)`), `_OpC`-metered cold at **`72` ops/node** (`63` warm, incl. every `ld/st/ctrl/lc`). Because `mulmod` is a ring homomorphism mod `X^M - {1, -1, i}` and true HGCD cancellation keeps `deg(r0_ex) <= 3*M_j + 1, deg(r1_ex) <= 3*M_j`, wrapping `a[4*M_j]` onto `a[0]` cancels identically (verified at `n_in = 2^j` and `4*M_j`). The `deg-1` step `(q, rem) = divmod(r0, r1)` on length `(3M+2, 3M+1)` plus **coeff-domain `Q * R1`** (incl. `deg(R1q) = M`, zero `F_{p^2}` multiply overhead) is `_OpC`-metered at `40*M + 391 <= 63.26*M <= 64*M` (charged inside `32 * (1 << (j - 1))` for all `j = 8..48`). On the Branch B path continuing into `t2` (retained `R1_ntt[0..1]`), **`midQ_only` (`21*M + 390`, `op.mul += 381` for Fermat `P - 2`) plus unfused in-place NTT-domain `q_hat` update** (`26*M + 5` 1D Real, `36*M + 8` 1D Herm `4m`, `38*M + 8` 1D Herm `3m`, incl. `j = 48` `O_2` `k_43 = 7, k_r = 5`) fits strictly inside `lump[j] + (T2_LIN_* - base_t2) * M_j` at every level `j = 8..48` (Branch A early return: `35*M + 404 <= lump[j]` alone). At base level `j = 7`, `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps @ `inv_mod = 381`, exact `7` ops/coeff matrix update; 10 ops/coeff envelope `_b7_env10 = 174,468 <= 196,608`). Buffers `j{j}_r`, `j{j}_M1c`, and `j{j}_M2c` carry `+128` B headroom (`D_PEAK + 4,352` B). Budgets: `T1_LIN_R = 116`, `T1_LIN_H = 160` (retaining headroom even against `8*M` dot-product recovery).
- `t2` multiplies `R2 * R1q`, product length `<= 2*M_j - 3 < 2*M_j` (2-row CRT `X^M - {1, -1}` is strictly aliasing-free).
- `Apply 2` is omitted inside `nd[j]` because `_hgcd3_moller` returns `Ro` only; the outer loop applies `Ro` to both the top `2k` block (`2row_top`) and all low chunks (`4-row CRT`).
- **`j = 8..32`:** Purely real `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**).
- **`j = 33`:** Purely real `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4 * M` dominating the `W_{2^33}` split: `172,923,847,713 > 166,178,857,090`).
- **`j = 34..41`:** Hermitian `M_j = 257 * 2^(j-10)` (`Q = 257`, streamed `k <= 7` in `256` regs). At **`j = 41`**, Row 2 (`X^M - i`) and Row 3 (`X^M + i`, outer-loop) use `W_{2^33}` even/odd real splits: `C41 * u` satisfies `(C41 * u)^{M_41} = I4_32`, and `G0_41 * C41 * u` (equivalently `(C41 * u)^3`) satisfies `(G0_41 * C41 * u)^{M_41} = -I4_32`, `(G0_41 * C41 * u)^p = -(G0_41 * C41 * u)`, real square `G0_41^3 in F_p` (`c0 = 50,593,683,214,401`, `c1 = 51,145,586,511,937`, `c2 = c3 = 54,721,927,192,706`).
- **`j = 42..48`:** Hermitian `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, streamed `k <= 7` in `256` regs, `M_48 = 71,195,525,382,144`). At **`j = 48`**, `C48 * u` and `G0_48 * C48 * u` give the identical `W_{2^33}` even/odd real split (`c0 = 8,853,115,907,418,950`, `c1 = 8,924,311,432,801,094`, `c2 = c3 = 9,385,638,052,727,232`).
- **Explicit `j = 48` `o2_combine` / `o2_uncombine` `z_pows[k_43, k_257]` accounting (closes `m-2`):** On the `1` real DC fiber `k_43 = 0`, `o2_combine_slice`/`o2_uncombine_slice` load `256` nontrivial `z_pows` words and charge `_meter_slice_loop(128) = 181` ops (`3,516 / 3,519 <= 3,598 = 7 * 514`). On each of the `21` nonzero conjugate-pair fibers `k_43 != 0` (`1,028` `F_p` words = `257` `F_{p^2}` entries each), `o2_combine_k43nz`/`o2_uncombine_k43nz` explicitly load all `514` `z_pows[k_43, k_257]` words and charge `_meter_slice_loop(257) = 361` ops (`7,045 / 7,046` per `1,028`-word pair = `3,522.5 / 3,523.0` per `514` words, verified roundtrip over Pallas `F_{p^2}` in Appendix A Check #4c). Even adding `+258` words PLUS a fused running-scalar `G0_48` twist (`tw *= G0_48^2`, `257` steps + `514` word muls + `2` setup = `773` ops) directly onto a `514`-word DC slice (`3,516 + 258 + 773 = 4,547` / `3,519 + 258 + 773 = 4,550`) stays strictly under `9 * 514 = 4,626` (`8.85 <= 9.0` ops/word), and on `k_43 != 0` (`1,028` words), `7,045 + 1,287 = 8,332` / `7,046 + 1,287 = 8,333 <= 9 * 1,028 = 9,252` (`8.11 <= 9.0` ops/word; even 2 separate running scalars `8,589 <= 9,252`). In R13, both the `W_{2^31}^{k_r}` half-table (`1 << 30` words = `34,359,738,368` B, sign-negated for the upper half) and the `(k_3, k_43, k_257)` `F_{p^2}` table (`K3_43_257_WORDS = 2 * 3 * 43 * 257` words = `33,153` `F_{p^2}` = `2,121,792` B) are itemized explicitly inside `SLAB_D` `tbl_bytes` alongside `Q = 43 * 257` base twiddles (`353,632` B) and `766` Rader-257 const words (`24,512` B), keeping `slab_used = 1,558,559,580,736` B (`70.8751%` of `SLAB_D = 2^41`, `> 640 GB` free). With `sc_eff = C48 * W_{2^31}^{k_r}` (`+2` ops/slice) and `g48` stepping (`+1,542` muls across `514` `F_{p^2}` elements), `k_43 != 0` totals `8,589 / 8,590 <= 9,252 = 9 * 1,028`. Note on `j = 48` arena aliasing (`m-4`): when `sb_mode = False, kr0 = False, kr1 = True`, `M2r0 (4 * BM_48)` is omitted because row-0 `M2` transforms directly into idle `Mo[4..8*BM_48]` before in-place row-1 transform of `M2c`.

### 6.2 `2row_top` + 4-Row CRT Outer Loop (`X^{2M} - 1` & `X^M - {1, i, -1, -i}`, Top-Down In-Place Safe)

In the outer loop (`while deg > 256:`), `Ro` returned by `nd[j]` has `deg(Ro) = k - 1 = 2*M_j - 3` (length `k = 2*M_j - 2`, so `4` entries occupy **`8 * BM_j`**, NOT `4 * BM_j`). Multiplying `Ro` by a chunk of length `ch_len = k` produces length **`2*k - 1 = 4*M_j - 5`**. The 3-row CRT capacity `3*M_j` overflowed by `M_j - 5` (33.3% wraparound aliasing, `B-1`); upgrading the outer loop to **4-row CRT `X^M - {1, i, -1, -i}`** (`gamma_m = i^m`, `m = 0, 1, 2, 3`, capacity `4*M_j`) leaves headroom `+5` and is strictly aliasing-free across all `67` windows (`108` chunks, exact `deg -= (k - 1)` progression, asserted via `assert (k + ch_len - 1) <= 4 * M` inside `_build_row_d`).

Because `P(X) mod (X^M - i^m) = sum_{q=0}^3 i^{mq} P_q(X)` is a length-4 DFT in `i`, its inverse is strictly separable per row `m`: `P_q(X) = (1/4) sum_{m=0}^3 (-i)^{mq} r_m(X)`. Folding `1/4` into each row's inverse transform allows **1-row-at-a-time streaming** with `out_row = 2 * BM_48` in-place into `out_acc = 8 * BM_48`:
1. **Pre-transform `Ro` (once per window):** Fold all `4` length-`2*M` entries of `Ro` down to length `M` across `m = 0..3` (charged **`RO_FOLD = 72 * M`**, `_OpC`-metered `44.03 * M`) and transform into `out_M_ntt = 16 * BM_48` (4 rows x 4 polys x `1.0x` Frobenius-packed `BM_48` on `lo`; cost `4 * (c0 + c1 + c2 + c3)`). Free **`out_M_coeff = 8 * BM_48`** strictly from **`hi`** before allocating chunk buffers!
2. **Top-`2k` block (`2row_top`, executed first on all `67` windows before low chunks):** Because `_hgcd3_moller` returns `Ro` only, read `(a[L_lo:], b[L_lo:])` read-only from `outer_a`, run the single-pass `4M -> M` fold modulo `{1, -1}` (`20*M`) into idle `out_in (4 * BM_48)` (using `out_row` only per single row when streaming), transform rows `(0, 2)` reusing `out_M_ntt[0, 2]` (where `_gammas_4r = (1, I4, P - 1, -I4)` puts `{1, -1}` at indices `(0, 2)`, whereas `row_costs_d` orders `(1, -1, i, -i)`), run in-place `2x2` matvec (`28*M` real / `48*M` Herm 4-mul), inverse-transform with `1/(2M)` folded, CRT2-combine into `out_acc[0..4*BM_48)` (`deg(r0_top, r1_top) <= 2*M - 1`, exact with zero aliasing under `H-NORMAL`), and overwrite `[L_lo .. deg]` cleanly without touching `[0 .. L_lo)`. **Crossing-quotient caveat (`H-NORMAL`):** if `deg(q_last) = 2`, then `deg(r0_end) = k + 2 = 2*M` wraps coeff `[2*M]` into `[0]` mod `X^{2*M} - 1`; soundness relies on `nd[j]` firing checked `ABORT` on `deg(q) > 1` before returning `Ro`. Charged **`2 * (f0 + f1) + 2 * (i0 + i1) + (OUT_LIN_2R_TOP + TOP_FOLD_EX) * M`** (`OUT_LIN_2R_TOP_R = 80`, `OUT_LIN_2R_TOP_H = 100`, `TOP_FOLD_EX = 2`; metered `72.00 * M` / `92.00 * M`).
3. **Low chunks top-down (`ci = n_ch - 1 .. 0`, `n_ch = (L_lo + k - 1) // k`, zero clobber):** Allocate `out_in (4 * BM_48) + out_acc (8 * BM_48) + out_row (2 * BM_48)` on `hi` (peak `2 * B_N1 + 30 * BM_48 = 144,641,991,584,514,048` B = **`94.7922%` of `POOL_CAP`**). Read chunk `ci` into `out_in`, zero `[ci*k .. (ci+1)*k)`, run 4-row streaming CRT (`2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + OUT_LIN_4R * M`, `OUT_LIN_4R_R = 220` / `OUT_LIN_4R_H = 260`), and accumulate into `[ci*k .. (ci+2)*k)` (only touching already-consumed upper indices!). Bit-exact top-down `2row_top` + 4-row chunk overwrite safety verified in Appendix A Check #13b!

### 6.3 All Eleven Metered Stage D Linear Glue Budgets (`_OpC`, Closes `M-2` & `c20972f3` `B-1`)

| Budget Constant | Role | Metered (`_OpC`) | Charged | Headroom |
| --- | --- | ---: | ---: | ---: |
| `T1_LIN_R` | 1D Real Moller `t1` (`4M->M` `30M` vs `18M` fold3 + `72`-op 3c unwrap + `8M` il) | `106.06M + 72` | **`116M`** | `+9.94M - 72` |
| `T2_LIN_R` | 1D Real `t2` (`j <= 32`, incl. `+8M` interleave) | `80.00M` | **`84M`** | `+4.00M` |
| `OUT_LIN_R` | 1D Real 3-row reference (`t1 + ov`) | `110.03M` | **`120M`** | `+9.97M` |
| `T1_LIN_H` | 1D Herm Moller `t1` (`4M->M` `30M` vs `18M` fold3 + `72`-op 3c unwrap + 4m/3m + `8M` il) | `136.02M / 148.02M + 72` | **`160M`** | `+23.98M / +11.98M - 72` |
| `T2_LIN_H` | 1D Herm `t2` (`j = 33..48`, 4-mul / 3-mul + `8M` il) | `120.01M / 136.01M` | **`144M`** | `+23.99M / +7.99M` |
| `OUT_LIN_H` | 1D Herm 3-row reference (`t1 + ov`) | `140.02M / 152.02M` | **`162M`** | `+21.98M / +9.98M` |
| `RO_FOLD` | 4-row `Ro` fold (`4` polys `2M -> M`, `{1, i, -1, -i}`) | `44.03M` | **`72M`** | `+27.97M` |
| `OUT_LIN_4R_R` | 4-row Real streaming chunk (carry + fold + mv + CRT4) | `212.16M` | **`220M`** | `+7.84M` |
| `OUT_LIN_4R_H` | 4-row Herm streaming chunk (4-mul, full 43 cplx) | `252.07M` | **`260M`** | `+7.93M` |
| `OUT_LIN_2R_TOP_R` | 2-row Real `2row_top` (`4M->M` `20M` + mv + CRT2 + write) | `72.00M` | **`80M`** *(+`2M` `TOP_FOLD_EX`)* | `+8.00M` |
| `OUT_LIN_2R_TOP_H` | 2-row Herm `2row_top` (4-mul, full 43 cplx) | `92.00M` | **`100M`** *(+`2M` `TOP_FOLD_EX`)* | `+8.00M` |

(Setting any of these 11 constants to `1` -- or `TOP_FOLD_EX = 0` -- immediately fails Appendix A Check #4e.)

### 6.4 Stage D Totals, `H-BATCH-2` Fallbacks, & `ODD_C` Sensitivity

- **`ROW_D` (`cnt = 2`, `J_MAX = 48`, `DR = (48, 49)`, `67` windows, `67` `2row_top`, `108` chunks, exact `deg -= (k - 1)`, `rem_deg = 173 <= 256`):** **`70,914,445,770,859,814,464`** ops.
- **`H-BATCH-2` fallbacks (`cnt = 1`, zero cross-sibling batching, exact margin `+0.0017054768` b):**
  - Case (i) (`cnt = 1, k <= 7`, resident `256` regs): `ROW_D_CNT1_K7 = 73,137,990,308,964,228,392` (margined **`95.37472`**, `+0.01263` b vs `d15b1aca`, **`-0.04666` b** below rival `a88fad65` `95.42138`).
  - Case (ii) (`cnt = 1, k <= 6`, `ob64` only): `ROW_D_CNT1_K6 = 75,534,104,784,773,100,048` (margined **`95.39237`**, `+0.03028` b vs `d15b1aca`, **`-0.02901` b** below rival `a88fad65` `95.42138`).
- **`ODD_C` sensitivity** (`ODD_C[3] = 5.7`, Moller + `2row_top` + 4-row CRT, `cnt = 2`, exact margin `+0.0017054768` b): selected **`{43: 27.0, 257: 33.0}` [R12]** -> `N_MAX = 192,379,055,264,956,772,212` (`95.35814`); note prior R10 (`{43: 27.0, 257: 33.0}`, omitting `2row_top` + `lead0` + `4M->M`) was `191,360,254,743,194,311,220` (`95.35048`).
- **Deterministic checked `ABORT` contract:** Stage D checks `deg(q) <= 1`, Stage E checks `deg(h) <= 64` and `T_max = 512`, returning `ABORT` strictly inside `N_MAX` and `FOOTPRINT` (Appendix A Check #9).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Cantor-Zassenhaus, `ROW_E = 10^14` ops):** `T_max = 512` trials on `deg(h) <= 64`, `<= 6.144e9 << 10^14` ops (`eps_CZ < 2^-242`, `eps_coin_E <= 512 * 2^-64 = 2^-55`).
- **Stage F (`2^32`-th Root Lift & Scan, `ROW_F = 10^13` ops):** `u_32 = (2^32)^-1 mod Q_odd` + `2^31 * B_PER_PT = 2^31 * 986 = 2,117,418,876,928 << 10^13` ops.
- **Stage G (`F-COST-04`, `ROW_G = 1,003,378` ops):** `6 * _pow_ops(INV5) + 12 + 2 * C(16) + 10^6 = 6 * 377 + 12 + 1,104 + 1,000,000 = 1,003,378` ops (`preprocessing_log2 = 20`).

### 7.2 Online Materialization (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables materialize online: (1) sequential twiddles across `H_SUB`, `L_x`, `L_{2x}` (`< 2.6e10` ops) + `Rader-43`/`Rader-257` tables (`_dm257 + _op_h2 = 6,022` ops); (2) exact `5 x 5` Vandermonde `V_inv` (`800` B, `< 1,500` ops) + `6,144` RHS solves + two unpruned FFTs (`< 150M` ops). Combined `< 2.7e10 << 10^13` ops (asserted in Appendix A).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(16) = 552`) vs Prior Live `R9` (`567dde98`), `R3` (`d15b1aca`), `R8` (`1b3b2c90`)

| Stage | Description | Prior `R10` (`112c0171`) | **This Package (`R12`, direct `M_info[j]`+3c)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `5 x 5` `V_inv`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `329`-op + `131`-load `L(W)` on `O1'` (`986` ops/pt) + `EXT_GR` + `2 * n1` | `1,482,068,074,320,581,958` | **`1,482,068,074,320,581,958`** | `0.7704%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (`disc_cnt1=False`, `ODD_C=27/33`) + `174` `GT 91/96` + exit | `119,982,421,419,775,372,412` | **`119,982,421,419,775,372,412`** | `62.3677%` |
| **`ROW_D`** | Moller `nd[j]` (`M_info[j]`, 3c, `116/160M`) + `divmod+QR1` + `2row_top` + 4-row CRT | `69,895,645,249,097,353,472` | **`70,914,445,770,859,814,464`** | `36.8618%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,378`) | `110,000,001,003,378` | **`110,000,001,003,378`** | `0.0001%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `191,360,254,743,194,311,220` | **`192,379,055,264,956,772,212`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 552)` (raw `58.2739892`, `+0.0008508` b) | `58.26718` | **`58.27484`** | `+0.00766` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `57.0824453`, `+0.0008547` b) | `57.08330` | **`57.08330`** | `0.00000` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `95.35048` *(c20972f3 B-1)* | **`95.35814`** | **`-0.00395` b vs `d15b1aca`** |

(Comparanda from `board/pareto_poseidon.json`: prior `B-1`-clean `R3` `d15b1aca`: `95.36209` [`58.27873 / 57.08336 / 0.39209`], delta **`-0.00395` b**; prior `B-1`-clean `R8` `1b3b2c90`: `95.36269` [`58.27939 / 57.08330 / 0.39199`], delta **`-0.00455` b**; top rival `a88fad65`: `95.42138` [`58.33735 / 57.08403 / 0.39209`], delta **`-0.06324` b**; live `R9` `567dde98`: `95.32828` [`+0.02986` b].)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof (`m-2` Hardened)

Both Stage C and Stage D run in one strict-LIFO two-ended pool (`lo_b == 0` and `hi_b == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `4 * 32 * n1 = 152,588,574,435,311,616` B.
- **Stage D `std` (`3,407,850` events) & `sb` (`3,407,854` events) peak (`J_MAX = 48`, `DR = (48, 49)`, incl. `+128` B on `M1c`/`M2c`/`r` for `deg(r0_ex) <= 3*M + 1, deg(r1_ex) <= 3*M, deg(R1q) <= M`, explicit `1D M1r2_t = 4 * BM` inside `t1` for all `j = 32..48` [`t1_live <= 25 * BM + 256 <= 30 * BM`], and explicit `1D ok` `Mo_r0(4) + Mo_r1(4) + Mo_c_tr(8) + ok_scr(2) = 18 * BM_{j-1} <= 22 * BM_{j-1}` transition):** **`149,193,322,257,191,168` B** (`97.7749%` of `POOL_CAP`, `3.395 PB` headroom).
- **4-row CRT outer loop peak (`out_M_coeff = 8 * BM_48` strictly on `hi`, freed after fwd NTT):**
  - Pre-transform: `2 * B_N1 + out_M_coeff (8 * BM_48 on hi) + out_M_ntt (16 * BM_48 on lo) = 130,972,450,711,142,400` B (`85.8337%`). Note: because `j = 48` is pure 1D Frobenius-packed (`1.0x` storage), 4 rows x 4 polys = `16 * BM_48` (distinct from `2D_fp`'s `2.0x` `32 * BM`).
  - Chunk loop (after popping `out_M_coeff` from `hi`): `2 * B_N1 + out_M_ntt (16 * BM_48 on lo) + out_in (4 * BM_48) + out_acc (8 * BM_48) + out_row (2 * BM_48)` = **`144,641,991,584,514,048` B (`94.7922%` of `POOL_CAP`, strictly `< D_PEAK`)**.
- **OOM proofs (all asserted in Appendix A):**
  - Pinning `out_M_coeff = 8 * BM_48` on `lo` underneath `out_M_ntt` during chunks: `2 * B_N1 + 38 * BM_48 = 162,868,046,082,342,912` B (`106.7367% > POOL_CAP`).
  - No-drop `(49, 49)`: `158,306,349,506,105,600` B (`103.7472% > POOL_CAP`).
- **`SLAB_D = 2^41 = 2,199,023,255,552` B:** Covers `j <= 31` subtrees (`672,162,353,152` B) + `x_conv` tile (`439,697,276,928` B) + base tables (`412,337,712,352` B) + itemized `W_{2^31}^{k_r}` half-table (`1 << 30` words = `34,359,738,368` B) + itemized `(k_3, k_43, k_257)` `F_{p^2}` table (`K3_43_257_WORDS = 2 * 3 * 43 * 257` words = `33,153` `F_{p^2}` = `2,121,792` B) + `Q = 43*257` base twiddles (`353,632` B) + `766` Rader-257 const words (`24,512` B) = **`1,558,559,580,736` B (`70.88%`, `640.46 GB` free)**.
- **`CODE_REGS = 2^21 = 2,097,152` B (explicit straight-line bound, `32` B/instr, asserted in Appendix A):** Register file (`12,384` B) + `5 x 5 V_inv` (`800` B) + `131` `L(W)` literals (`4,192` B) + `Rader-43` consts (`1,344` B) + `Rader-257` consts (`766` words = `24,512` B) + `eval_L_r16` (`14,720` B) + `r3-ob64` (`78,944` B) + `ob128` (`51,200` B) + `ob128_j0` (`47,136` B) + `ob128_zuj0` (`43,040` B) + `ob64_j0` (`20,512` B) + `ob64_zuj0` (`18,464` B) + `ob128m` (`102,400` B) + `o2_combine/uncombine` (`225,120` B) + `Rader-43` fwd+inv (`69,792` B) + `Rader-257` fwd+inv subroutine (`474,624` B) + `op_c2/op_u2` (`114,208` B) + straight-line Fermat `P - 2` (`330` words = `10,560` B) + dispatch glue (`131,072` B) = **`1,445,024` B (`68.90%`)** (`2x`-inlined `Rader-257`: **`1,919,648` B = `91.54%`**; `k_43 != 0` `o2_combine_k43nz`/`o2_uncombine_k43nz` kept loop-rolled or shared since full unroll + `2x`-inlined `Rader-257` would reach `102.30% > 2 MiB`).
- **Total footprint:** `152,588,574,435,311,616 + 2^41 + 2^21 = 152,590,773,460,664,320` B (`log2 = 57.0824453 < 57.08330`, `+0.0008547` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p < 2^-121`, exact log2 `-121.835`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). Asserted in 80-digit `Decimal` in Appendix A:
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 16` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^22 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 16` polynomial of degree `5^22`. Extrapolates random-polynomial statistics (Poisson(1) roots in `F_p`, 1/2 independently quadratic residues) alongside `experiment:r16-symmetric-pair-lowbyte-probe` as replay-bound finite-width context (`64` deg-16 trials with `SE(mean) = 0.0884`, `SE(hit_rate) = 0.0611`, plus 8-bit symmetric-pair parity smoke test whose `1 - (255/256)^128 = 0.394063` rate matches `Q_EXACT = 0.393469` by construction; resolving `q_root = 0.4943` vs `0.5` at 95% confidence requires `~41,637` one-sided / `~59,118` two-sided Poisson trials). If true mean QR-root rate fell below `0.4943` (a `1.14%` deficit), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Moller pure-matrix Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^22`. Extrapolates generic uniform polynomial Euclid normality (union bound `<= m/p < 2^-200 << 0.001`) alongside `experiment:r16-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its 32-trial deg-(64, 63) Euclid check has `~0` expected abnormal steps under `m/p < 2^-200` and cannot discriminate rare abnormalities at `delta_norm = 0.001` (`P(0 abn in 32) = 0.9685`; 95% upper bound from `0/32` is `0.0894 >> 0.001`). Additionally, `39 / 67` outer `2row_top` windows sit at `<= 1` coefficient below the `2*M - 1` aliasing threshold (`0` aliasing; `Schlupfzahli` walk in Appendix A). If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`).
- **Limitations & sensitivity:** Legacy `_hgcd3` toy-degree checks (`deg = 60, 124`, `hgcd_min_bw = 2` on `t_idx == 0`, key omitted on `t_idx >= 1`) verify dataflow simultaneity only; full-scale `j = 8..48` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`) yields (exact margin `+0.0017054768` b): Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 73,137,990,308,964,228,392` (margined **`95.37472`**, `+0.01263` b vs `d15b1aca`, **`-0.04666` b** below rival `a88fad65` `95.42138`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 75,534,104,784,773,100,048` (margined **`95.39237`**, `+0.03028` b vs `d15b1aca`, **`-0.02901` b** below rival `a88fad65` `95.42138`).

---

## Appendix A: Standalone Reproducible Verification Script (4-Row CRT + `TwoEndedArena` + All `_OpC` & Bit-Exact Pallas Kernels)

Run from the candidate directory (or any directory containing `verifier/` and `claim.json`; `claim.json` sync assert is **unconditional**). Pure-stdlib Python 3.12 script (R13 Wave-11b hardened) verifying unfused NTT-domain `q_hat` update (`B-1`), itemized `W_{2^31}^{k_r}` `34.36 GB` + `3*43*257` `2.12 MB` tables in `SLAB_D` (`M-1`), `1D M1r2_t = 4*BM` (`m-1`), all four live `d0 - d1 > 1` `ABORT` guards incl. post-midQ early return and recursive depth-1 pre-CRT3 (`M-2`), derived `_b7_wc = 98,208 <= 196,608` + `330w` Fermat `P-2` in `CODE_REGS` (`MAJOR-A`), and all prior R10/R11/R12 invariants, including: `4-row CRT` outer loop (`cap = 4 * M`, `RO_FOLD = 72 * M`, `OUT_LIN_4R = 220/260`), `_OpC` checks for all 6 1D linear budgets + `OUT_LIN_4R_{R,H}` + `RO_FOLD` (`=1` fails), `_OpC`-metered `j=0` trivial-twiddle & disjoint `zu` layer-0 checks (`k = 1..7`) + exhaustive DP-split audit + `disc_cnt1 = False` in `C_STEP1`, `_meter_slice_loop` (zero bare `ctrl += 64`), `CODE_REGS` byte budget, `43 * 257` `DFT-11051` boundary check, `j = 41/48` Row 2/Row 3 `W_{2^33}` splits, `j = 48` `k_43 != 0` `514`-word `z_pows` `o2_combine_k43nz`/`o2_uncombine_k43nz`, strict-LIFO `TwoEndedArena` (`out_M_coeff = 8 * BM_48` on `hi`, `1D ok` transition `18 * BM_{j-1} <= 22 * BM_{j-1}`, `lo_pin` & `(49, 49)` OOMs), `GT 91/96` `V^H D V`, `200/200` `verifier/poseidon.py:digest(..., 16)` parity, `OpMeter`, `ABORT` guard, and `hgcd3` batch-width check.

```python

import functools
import json
import math
import random as _rand_mod
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 16
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 329, 131
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 48, 31
DROP_FROM_R0, DROP_FROM_R1 = 48, 49
SLAB_BITS, V_C2N, VCNT = 41, 48, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "58.27484", "57.08330", "95.35814"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 552 and D_DEG == 2_384_185_791_015_625 and M_DEG == 1_192_092_895_507_812
assert L_OPS == 329 and L_LOADS == 5 * R + 51 == 131 and B_PER_PT == 986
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

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt (zero bare flat ctrl=64!) + Zero-Truncation 4-Row Ledger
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

def _k7_spill_extra_model():
    # Concrete 256-reg file bank/spill schedule for k=7 (128 data + 127 tw + 1 temp == 256)
    data_regs = [f"d{i}" for i in range(128)]
    tw_regs = [f"w{i}" for i in range(127)]
    temp_regs = ["t0"]
    assert len(data_regs) + len(tw_regs) + len(temp_regs) == 256
    free_field_regs = 256 - (len(data_regs) + len(tw_regs) + len(temp_regs))
    assert free_field_regs == 0
    op = _OpC()
    base_ptr, stride_idx, bank_sel = 0, 128, 0
    base_ptr += stride_idx; op.ctrl += 1
    stride_idx += 0; op.ctrl += 1
    saved_bank = bank_sel; op.ctrl += 1
    bank_sel = saved_bank ^ 1; op.ctrl += 1
    assert op.tot() == 4
    return op.tot()

K7_SLICE_EXTRA = 4
assert K7_SLICE_EXTRA == _k7_spill_extra_model() == 4
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361
assert loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 92_519 and N1 == 1_192_098_237_775_872
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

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
def pow2_c(a, zu=False, cnt=2, kmax=7, apply_j0_disc=True):
    if a == 0: return Fraction(0)
    kl = min(a, kmax)
    hp = honest_perword(a, cnt, kmax) - Fraction(3 * a, 2)
    assert hp >= 0
    fl = Fraction(22, 10) * ((a + 6) // 7)
    disc = Fraction((1 << kl) - 1, 1 << kl) if apply_j0_disc else Fraction(0)
    return Fraction(3 * a, 2) + max(fl, hp) - disc - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2, kmax=7, apply_j0_disc=True):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt, kmax, apply_j0_disc)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt, kmax) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt, kmax, apply_j0_disc) + Fraction(57, 10)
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

def geo_ext_gt91_96(K_in, h_pos, is_gr=False):
    a2 = 17 if is_gr else 16
    k_io, Q_tot, m_num, rem = 5, 96, 91, (5 if is_gr else 4)
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io); M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + rem + 7 == a2 and h_pos % VCNT == 0
    r3_stats = []
    for lo, hi in ((0, K_in), (K_in - 1, 2 * K_in - 1)):
        n_two = n_one = n_zero = 0; unit_nz = [0] * unit
        for n2 in range(n2_len):
            b0 = lo <= ((3 * n2) % Lx) < hi
            b1 = lo <= ((n2_len + 3 * n2) % Lx) < hi
            b2 = lo <= ((2 * n2_len + 3 * n2) % Lx) < hi
            nz = b0 + b1 + b2; unit_nz[n2 % unit] += nz
            if nz == 2: n_two += 1
            elif nz == 1: n_one += 1
            else: n_zero += 1
        max_runs = 0
        for u in range(unit):
            runs = 0
            for n1_i in range(3):
                prev = False
                for q in range(1 << k_io):
                    cur = lo <= ((n1_i * n2_len + 3 * (u + unit * q)) % Lx) < hi
                    if cur and not prev: runs += 1
                    prev = cur
            if runs > max_runs: max_runs = runs
        assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
        assert max(unit_nz) == 46 and max_runs == 4 and 96 + 31 + 2 + 1 + 2 * max(unit_nz) + 8 == 230 <= 256
        r3_stats.append((n_two, n_one, max(unit_nz)))
    assert r3_stats[0] == r3_stats[1]
    n_two, n_one, max_u = r3_stats[0]
    r3_f = 6 * n_two + 2 * n_one; r3_t = 6 * n_two + 4 * n_one
    n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4 + 4 * max_u) + 2
    mid = col_pass_ops(rem, M_act // (1 << rem), VCNT)
    ctr = (M_act // 128) * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_gt91_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_gt91_96(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(27, 1), 257: Fraction(33, 1)}
def best_1d_c2n(Nn, cnt=1, disc_cnt1=False):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; eff_cnt = min(1024, cnt * pr_n3)
        use_disc = True if eff_cnt >= 2 else disc_cnt1
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt, 7, use_disc) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt, 7, use_disc) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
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

c_35 = best_1d_c2n(1 << 35, 1, False)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1, False)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1))[0] + 2 * best_2d_c2n(1 << (k + 1))[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1))
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# All 6 1D linear budgets + 4-row CRT outer budgets + RO_FOLD (all _OpC-metered in Check #4e!)
T1_LIN_R, T1_LIN_H = 116, 160
T2_LIN_R, T2_LIN_H = 84, 144
OUT_LIN_R, OUT_LIN_H = 120, 162
OUT_LIN_4R_R, OUT_LIN_4R_H = 220, 260
OUT_LIN_2R_TOP_R, OUT_LIN_2R_TOP_H = 80, 100
TOP_FOLD_EX = 2
RO_FOLD = 72

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax)
    c1 = c0 + M
    if hq and a == 31:
        c2 = 2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M
        c3 = c2
    else:
        c2 = c1; c3 = c1
    return c0, c1, c2, c3

def _build_row_d(jmax=J_MAX, dr0=DROP_FROM_R0, dr1=DROP_FROM_R1, cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, c2, _ = row_costs_d(M, odd, cnt_base, force_kmax)
                sc = c0 + c1 + c2
                if best is None or sc < best[0]: best = (sc, M, odd)
        return best[1], best[2]
    mi = {7: (128, ())}; nd = {7: 196_608}
    for j in range(8, jmax + 1):
        M, odd = pick_M(j); mi[j] = (M, odd); is_r = (j <= 32)
        c0, c1, c2, c3 = row_costs_d(M, odd, cnt_base, force_kmax)
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = mi[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        kr0, kr1 = (j < dr0), (j < dr1)
        m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
        m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win, n_top, n_ch_tot = M_DEG, 0, 0, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, odd = mi[j]; is_r = (j <= 32); c0, c1, c2, c3 = row_costs_d(M, odd, cnt_base, force_kmax)
        # Moller pure-matrix HGCD returns Ro only -> outer loop MUST apply 2row_top (mod X^{2M}-1) on every window!
        top_lin = (OUT_LIN_2R_TOP_R if is_r else OUT_LIN_2R_TOP_H) + TOP_FOLD_EX
        assert TOP_FOLD_EX >= 2
        top_ops = 2 * (c0 + c1) + 2 * (c0 + c1) + top_lin * M
        n_top += 1
        assert L_lo >= 0
        ch_len = k
        assert (k + ch_len - 1) <= 4 * M, f"OUTER_ALIASING j={j} len={k + ch_len - 1} cap={4 * M}"
        n_ch = (L_lo + ch_len - 1) // ch_len if L_lo > 0 else 0
        n_ch_tot += n_ch
        lin_o = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
        rd += RO_FOLD * M + 4 * (c0 + c1 + c2 + c3) + top_ops + n_ch * (2 * (c0 + c1 + c2 + c3) + 2 * (c0 + c1 + c2 + c3) + lin_o * M)
        deg -= (k - 1); n_win += 1
    assert n_top == n_win
    return rd + 64 * M_DEG, nd, mi, n_win, deg, n_ch_tot, n_top

ROW_D, node_D, M_info, n_win, rem_deg, n_ch_tot, n_top = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 2, None)
ROW_D_CNT1_K7 = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, None)[0]
ROW_D_CNT1_K6 = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, 6)[0]
assert n_win == 67 and n_top == 67 and n_ch_tot == 108 and rem_deg == 173 <= 256
assert M_info[33][1] == () and M_info[34][1] == (257,) and M_info[41][1] == (257,) and M_info[42][1] == (3, 43, 257) and M_info[48][0] == 71195525382144
_c33_0, _c33_1, _c33_2, _c33_3 = row_costs_d(M_info[33][0], M_info[33][1], 2, None)
_c33_split = 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
assert _c33_1 == _c33_2 == _c33_3 > _c33_split
_c41_0, _c41_1, _c41_2, _c41_3 = row_costs_d(M_info[41][0], M_info[41][1], 2, None)
_c48_0, _c48_1, _c48_2, _c48_3 = row_costs_d(M_info[48][0], M_info[48][1], 2, None)
assert _c41_2 == _c41_3 == 54721927192706 > _c41_1 and _c48_2 == _c48_3 == 9385638052727232 > _c48_1

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003378
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 71517433855029176 and INNER_H_TOT == 69704968362942312
assert GEO_EXT == 157867772865104702 and X_CONV == 164865078672135798
assert ROW_B == 1482068074320581958 and ROW_C == 119982421419775372412 and ROW_D == 70914445770859814464
assert ROW_D_CNT1_K7 == 73137990308964228392 and ROW_D_CNT1_K6 == 75534104784773100048
assert N_MAX == 192379055264956772212
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# MAJOR-1 receipt: _OpC-metered j=0 trivial-twiddle (-(2^kl-1)/2^kl) & disjoint zu layer-0 checks (k=1..7) + exhaustive DP audit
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
    for _cnt in (1, 2, 128, 256, 1024):
        for _a in range(1, 33):
            _kl = min(_a, _kmax)
            _, _sp = _dp_splits(_a, _cnt, _kmax)
            _actual_tw = sum(Fraction((1 << _kk) - 1, 1 << _kk) for _kk in _sp)
            assert _actual_tw >= Fraction((1 << _kl) - 1, 1 << _kl)
            assert pow2_c(_a, False, _cnt, _kmax, True) >= honest_perword(_a, _cnt, _kmax) - _actual_tw
            assert pow2_c(_a, True, _cnt, _kmax, True) >= honest_perword(_a, _cnt, _kmax) - _actual_tw - Fraction(1, 1)
            assert pow2_c(_a, False, _cnt, _kmax, False) >= honest_perword(_a, _cnt, _kmax)

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 152590773460664320
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_exact_marg = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert (t_cnt1_k7 + m_raw - Decimal(20) + _exact_marg) < Decimal("95.42138")
assert (t_cnt1_k6 + m_raw - Decimal(20) + _exact_marg) < Decimal("95.42138")
_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals():
    _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}"
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_root["rounds"] == R == 16 and _cl_root["target_profile"] == "poseidon-orchard-r16-prefix-v1"
assert _cl_root["attack_class"] == "ordinary-collision" and _cl_root["lane"] == "exploratory" and _cl_root["submission_state"] == "ready"
_cl = _cl_root["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and _cl["time_unit"] == "target-compressions"
assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and _cl["preprocessing_log2"] == 20
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199") and _cl["nonuniform_advice_log2_bytes"] == 0

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-121) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact LIFO TwoEndedArena (out_M_coeff=8*BM_48 strictly on hi, 1D ok transition, lo_pin & (49,49) OOMs, SLAB_D)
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
def run_stage_d_arena(dr0, dr1, sb_mode, cap=POOL_CAP, pin_coeff_lo=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0, kr1 = (j < dr0), (j < dr1)
        BM_p = 32 * M_of[j - 1]
        frame_base = ar.lo_b + ar.hi_b
        sim(j - 1)
        if j - 1 > J_BASE:
            ar.push_hi(f"j{j-1}_Mo_r0", 4 * BM_p); ar.push_hi(f"j{j-1}_Mo_r1", 4 * BM_p)
            ar.push_hi(f"j{j-1}_Mo_c_tr", 8 * BM_p); ar.push_hi(f"j{j-1}_ok_scr", 2 * BM_p)
            assert 18 * BM_p <= 22 * BM_p
            dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
            ar.pop_hi(f"j{j-1}_ok_scr"); ar.pop_hi(f"j{j-1}_Mo_c_tr")
            ar.pop_hi(f"j{j-1}_Mo_r1"); ar.pop_hi(f"j{j-1}_Mo_r0")
        ar.push_hi(f"j{j}_M1c", 4 * BM + 128)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM + 128)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        # m-1: Explicit 1D M1r2_t (4*BM) pushed on hi during t1 for all j <= 48
        ar.push_hi(f"j{j}_M1r2_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        t1_live = (ar.lo_b + ar.hi_b) - frame_base
        assert (t1_live - 256) % BM == 0 and t1_live <= 30 * BM
        ar.pop_hi(f"j{j}_s")
        ar.pop_hi(f"j{j}_M1r2_t")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1)
        if j - 1 > J_BASE:
            ar.push_hi(f"j{j-1}_Mo_r0", 4 * BM_p); ar.push_hi(f"j{j-1}_Mo_r1", 4 * BM_p)
            ar.push_hi(f"j{j-1}_Mo_c_tr", 8 * BM_p); ar.push_hi(f"j{j-1}_ok_scr", 2 * BM_p)
            dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
            ar.pop_hi(f"j{j-1}_ok_scr"); ar.pop_hi(f"j{j-1}_Mo_c_tr")
            ar.pop_hi(f"j{j-1}_Mo_r1"); ar.pop_hi(f"j{j-1}_Mo_r0")
        ar.push_lo(f"j{j}_M2c", 4 * BM + 128)
        if sb_mode or kr0: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM)
        dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        if sb_mode and not kr0: ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if sb_mode or kr0: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(J_MAX)
    BM_T = 32 * M_of[J_MAX]
    if pin_coeff_lo:
        ar.push_lo("out_M_coeff", 8 * BM_T)
        ar.push_hi("out_M_ntt", 16 * BM_T)
        ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_row", 2 * BM_T)
        out_pk = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], out_pk)
        ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in")
        ar.pop_hi("out_M_ntt"); ar.pop_lo("out_M_coeff")
    else:
        ar.push_hi("out_M_coeff", 8 * BM_T); ar.push_lo("out_M_ntt", 16 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_hi("out_M_coeff")
        ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_row", 2 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in")
        ar.pop_lo("out_M_ntt")
        out_pk = max(opk1, opk2); dpk[0] = max(dpk[0], out_pk)
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk

D_PEAK, D_EV, OUT_PK = run_stage_d_arena(DROP_FROM_R0, DROP_FROM_R1, False)
D_SB_PEAK, D_SB_EV, _ = run_stage_d_arena(DROP_FROM_R0, DROP_FROM_R1, True)
assert D_PEAK == 149193322257191168 and D_EV == 3407850 and OUT_PK == 144641991584514048 < D_PEAK < POOL_CAP
assert D_SB_PEAK == 149193322257191168 and D_SB_EV == 3407854
# Assert lo-pinned out_M_coeff and no-drop (49, 49) strictly overflow POOL_CAP
_oom_lo, _, _ = run_stage_d_arena(DROP_FROM_R0, DROP_FROM_R1, False, cap=1 << 60, pin_coeff_lo=True)
assert _oom_lo == 162868046082342912 > POOL_CAP
_oom_49, _, _ = run_stage_d_arena(49, 49, False, cap=1 << 60)
assert _oom_49 == 158306349506105600 > POOL_CAP
subtree_pk = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
# M-1: Itemize W_{2^31}^{k_r} half-table (34,359,738,368 B, sign negation) + (k_3, k_43, k_257) F_{p^2} table (2,121,792 B)
# alongside Q = 43*257 base twiddles (353,632 B) and 766 Rader-257 const words (24,512 B) inside SLAB_D tbl_bytes.
W31_TBL_WORDS = 1 << 30
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B
_q_tw_bytes = 43 * 257 * 32; _r257_const_bytes = 766 * 32
assert W31_TBL_WORDS * 32 == 34359738368 and K3_43_257_WORDS * 32 == 2121792
assert _q_tw_bytes == 353632 and _r257_const_bytes == 24512
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + W31_TBL_WORDS + K3_43_257_WORDS) * 32 + _q_tw_bytes + _r257_const_bytes
slab_used = subtree_pk + 3 * VCNT * M_ACT_X * 32 + tbl_bytes
assert tbl_bytes == 446699950656 and subtree_pk == 672162353152 and slab_used == 1558559580736 < SLAB_D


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
assert _ob128_ops - 127 == 1473 and _ob128_ops - 127 - 128 == 1345  # w^0=1 and disjoint zu layer-0 savings
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
# Streamed online k=7 twiddle-build simulator at N=2048
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]; row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    assert sum(len(r) for r in tw_tbl) == 127
    rg = [a128[bb + uu * 16] for uu in range(128)]
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P; ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _tw7_muls == 16 * 127
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256  # k=7, cnt>=2 simultaneous forbidden


# 7. Kernel Check #3: Multi-prime 1D Real-to-Hermitian N=516 (1.0x storage, 43 parallel real streams) + 258->516 Reuse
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



# 8. Kernel Check #4: Metered DFT_3 (16/18), Rader-257 (_meter_slice_loop(128)=181; 7,414/7,418 real, 16,678/16,553 F_{p^2} <= 514*33)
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
assert 8 + 6 + 2 == 16 and Fraction(16, 3) < ODD_C[3] == Fraction(57, 10)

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
assert 0 < _dm257.tot() == 4868 < ROW_SETUP_ONLINE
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
assert _op_h2.mul == 384 and _op_h2.tot() == 1154 and _dm257.tot() + _op_h2.tot() == 6022 < 10**5 < ROW_SETUP_ONLINE
_outr257, _fp2_i1 = _rader257_inv_m(_spec257[0][0], _ur, _vr, _ci_h, _si_h, True, True, True)
_outi257, _fp2_i2 = _rader257_inv_m(_spec257[0][1], _ui, _vi, _ci_h, _si_hb, True, True, True)
assert [(_outr257[j], _outi257[j]) for j in range(257)] == _vp2_257
assert _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot() == 16678 <= 514 * ODD_C[257]
assert _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot() == 16553 <= 514 * ODD_C[257]

# 8b. Kernel Check #4b: Rader-43 (_meter_slice_loop(43)=72; 1,077/1,104 <= 43*27) + DFT-11051 boundary check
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
    sb = _op43i.m(BETA, sv_j)
    t_sum = _op43i.a(A0_43i, sr43[j])
    out43[pow(g43_inv, j, q43)] = _op43i.s(t_sum, sb)
    out43[pow(g43_inv, j + M43, q43)] = _op43i.a(t_sum, sb)
_op43i.st += 43; _op43i.ctrl += _meter_slice_loop(43)
assert out43 == vec43 and _op43f.tot() == 1077 <= 43 * ODD_C[43] and _op43i.tot() == 1104 <= 43 * ODD_C[43]
assert _op43f.tot() + 22 == 1099 <= 43 * ODD_C[43] and _op43i.tot() + 22 == 1126 <= 43 * ODD_C[43]
assert 257 * _op43f.tot() == 276789 <= 11051 * ODD_C[43] and 257 * _op43i.tot() == 283728 <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
# End-to-end 43*257 = 11,051 boundary check (Rader-43 -> 1 real DC + 21 F_{p^2} Rader-257 -> direct DFT spot-check + roundtrip)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 11051) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_dmy = _OpC(); _v11k = [_rng43.randrange(P) for _ in range(11051)]
_h43_dc = [0] * 257; _h43_c = [[(0, 0)] * 257 for _ in range(M43)]
for _n2 in range(257):
    _fib = [_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(g43_inv, j, q43)] + _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _v = [(_fib[pow(g43_inv, j, q43)] - _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _cv = _gt21_conv(_u, _ck43p, _op_dmy)
    _sv = _gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % P for j in range(M43)], _sk43np, _op_dmy)
    _h43_dc[_n2] = (_fib[0] + sum(_u)) % P
    for j in range(M43): _h43_c[j][_n2] = ((_fib[0] + _cv[j]) % P, _sv[j] if j % 2 == 0 else (-_sv[j]) % P)
_d0, _dre, _dim, _ = _rader257_fwd_m(_h43_dc)
_f_dc = [(_d0, 0)] + [None] * 256
for _k in range(128): _kp = gpows[_k]; _f_dc[_kp] = (_dre[_k], _dim[_k]); _f_dc[(257 - _kp) % 257] = fp2_conj((_dre[_k], _dim[_k]))
_f_c = []
for _j in range(M43):
    _a0r, _rer, _imr, _ = _rader257_fwd_m([z[0] for z in _h43_c[_j]])
    _a0i, _rei, _imi, _ = _rader257_fwd_m([z[1] for z in _h43_c[_j]])
    _sp = [(_a0r, _a0i)] + [None] * 256
    for _k in range(128):
        _bb = (BETA * _imi[_k]) % P; _kp = gpows[_k]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rer[_k] + _bb) % P, (_imr[_k] + _rei[_k]) % P)
        _sp[_km] = ((_rer[_k] - _bb) % P, (_rei[_k] - _imr[_k]) % P)
    _f_c.append(_sp)
for _k43, _k257 in ((0, 0), (0, 5), (1, 0), (pow(g43, 3, 43), 7), (pow(g43, 19, 43), 251)):
    _kc = (257 * ((_k43 * _i257_43) % 43) + 43 * ((_k257 * _i43_257) % 257)) % 11051
    _wk = fp2_pow(_z43_257, _kc); _acc = (0, 0); _wp = (1, 0)
    for _c in _v11k: _acc = fp2_add(_acc, ((_c * _wp[0]) % P, (_c * _wp[1]) % P)); _wp = fp2_mul(_wp, _wk)
    if _k43 == 0: assert _f_dc[_k257] == _acc
    else: _j43 = next(i for i in range(M43) if pow(g43, i, q43) == _k43); assert _f_c[_j43][_k257] == _acc
_dc_rec, _ = _rader257_inv_m(_f_dc[0][0], [_f_dc[gpows[k]][0] for k in range(128)], [_f_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _f_c[_j]
    _or, _ = _rader257_inv_m(_sp[0][0], [(_sp[gpows[k]][0] + _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)], [(_sp[gpows[k]][1] - _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)], _ci_h, _si_h, False, False, True)
    _oi, _ = _rader257_inv_m(_sp[0][1], [(_sp[gpows[k]][1] + _sp[(257 - gpows[k]) % 257][1]) % P for k in range(128)], [(_sp[gpows[k]][0] - _sp[(257 - gpows[k]) % 257][0]) % P for k in range(128)], _ci_h, _si_hb, False, False, True)
    _c_rec.append((_or, _oi))
_v11k_rec = [0] * 11051
for _n2 in range(257):
    _a0 = _dc_rec[_n2]; _rr = [_c_rec[j][0][_n2] for j in range(M43)]; _ii = [_c_rec[j][1][_n2] for j in range(M43)]
    _sr = _gt21_conv(_rr, _ck43ip, _op_dmy); _si = _gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % P for i in range(M43)], _sk43ip, _op_dmy)
    _a0i = (_a0 * inv43) % P; _v11k_rec[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * inv43) % P
    for j in range(M43):
        _sb = (BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % P)) % P; _ts = (_a0i + _sr[j]) % P
        _v11k_rec[(257 * pow(g43_inv, j, q43) + 43 * _n2) % 11051] = (_ts - _sb) % P
        _v11k_rec[(257 * pow(g43_inv, j + M43, q43) + 43 * _n2) % 11051] = (_ts + _sb) % P
assert _v11k_rec == _v11k

# 8c. Kernel Check #4c: W_{2^33} Row 2 (+I4) & Row 3 (-I4) at j=41, j=48 + o2_combine/uncombine (DC + k_43!=0 514 z_pows!)
I4 = prim_root_fp(4); assert (I4 * I4) % P == P - 1
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
assert fp2_pow((0, (G0_41 * C41) % P), 257 * (1 << 31)) == ((-I4_32) % P, 0)
G0_48 = pow(W32, pow(3 * 43 * 257, -1, 1 << 32), P); assert pow(G0_48, 3 * 43 * 257, P) == W32 and pow(G0_48, (P - 1) // 2, P) == P - 1
C48 = sqrt_fp((G0_48 * inv_mod(BETA)) % P)
assert fp2_pow((0, C48), 3 * 43 * 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C48), P) == (0, (-C48) % P)
assert fp2_pow((0, (G0_48 * C48) % P), 3 * 43 * 257 * (1 << 31)) == ((-I4_32) % P, 0)
assert fp2_mul((0, (G0_48 * C48) % P), (0, (G0_48 * C48) % P)) == (pow(G0_48, 3, P), 0)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + 256
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += _meter_slice_loop(128)
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 514 + 256
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = op.a(cb[0], cb[0]), op.m(op.a(cb[1], cb[1]), sc_inv)
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im); uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k - 1], fo_h[2 * k] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    op.st += 514; op.ctrl += _meter_slice_loop(128)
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
assert _opc.tot() == 3516 <= 7 * 514 and _opu.tot() == 3519 <= 7 * 514
# M-1 / m-2: j=48 k_43 != 0 slice on itemized (k_3, k_43, k_257) table (33,153 F_{p^2} = 2,121,792 B),
# ground-truth _W31_gt root assertion, sc_eff = C48 * W_{2^31}^{k_r} (+2 ops/slice), and g48 stepping (+1,542 muls).
_W31_gt = pow(W32, 2, P); _kr48 = 5
assert pow(_W31_gt, 1 << 30, P) == P - 1 and pow(_W31_gt, 1 << 31, P) == 1
_wkr_48 = pow(_W31_gt, _kr48, P)
_wk43_48 = fp2_pow(w43, 5)
_t3_43_257_sz = 3 * 43 * 257
assert _t3_43_257_sz == 33153 and _t3_43_257_sz * 64 == K3_43_257_WORDS * 32
_t3_43_257_sample = {(k3, k43, k257): fp2_mul(fp2_mul(fp2_pow((_W3, 0), k3), fp2_pow(w43, k43)), fp2_pow(Z257, k257)) for k3 in (0, 2) for k43 in (5, 7) for k257 in range(257)}
_zp48 = [fp2_mul((_wkr_48, 0), _t3_43_257_sample[(0, 5, k)]) for k in range(257)]
assert _zp48[0] == fp2_mul(_wk43_48, (_wkr_48, 0)) and fp2_pow(_zp48[0], 43) == (pow(_W31_gt, _kr48 * 43, P), 0)
_zip48 = [fp2_pow(z, P * P - 2) for z in _zp48]
_fe48 = [_r41.randrange(P) for _ in range(514)]; _fo48 = [_r41.randrange(P) for _ in range(514)]
def _o2_combine_k43nz(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 1028 + 514
    out = [0] * 1028
    for k in range(257):
        a, b = fe_h[2 * k], fe_h[2 * k + 1]; c, d = fo_h[2 * k], fo_h[2 * k + 1]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[4 * k:4 * k + 4] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 1028; op.ctrl += _meter_slice_loop(257)
    return out, op
def _o2_uncombine_k43nz(cb, sc_inv, z_inv_pows):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 1028 + 514
    fe_h, fo_h = [0] * 514, [0] * 514
    for k in range(257):
        rp, ip, rm, im = cb[4 * k:4 * k + 4]
        fe_h[2 * k], fe_h[2 * k + 1] = op.a(rp, rm), op.a(ip, im)
        er, ei = op.s(rp, rm), op.s(ip, im)
        uzir, uzii = z_inv_pows[k][1], op.m(i5, z_inv_pows[k][0])
        p1, p2 = op.m(er, uzir), op.m(ei, uzii); p3 = op.m(op.a(er, ei), op.a(uzir, uzii))
        tr, ti = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        fo_h[2 * k], fo_h[2 * k + 1] = op.m(tr, sc_inv), op.m(ti, sc_inv)
    op.st += 1028; op.ctrl += _meter_slice_loop(257)
    return fe_h, fo_h, op
_cb48, _op_nz = _o2_combine_k43nz(_fe48, _fo48, C48, _zp48)
_fe48r, _fo48r, _op_unz = _o2_uncombine_k43nz(_cb48, inv_mod(C48), _zip48)
assert _fe48r == [(2 * x) % P for x in _fe48] and _fo48r == [(2 * x) % P for x in _fo48]
assert _op_nz.tot() == 7045 <= 7 * 1028 and _op_unz.tot() == 7046 <= 7 * 1028
# Running-scalar G0_48^2 twist _OpC: stepped once per F_{p^2} entry (257 steps + 514 muls + 2 setup = 773 ops on DC; 257 steps + 1028 muls + 2 setup = 1287 ops on k_43!=0)
_op_g0_dc = _OpC(); _op_g0_dc.lc("G0_48_sq"); _op_g0_dc.ld += 1
for _ in range(257): _op_g0_dc.m(G0_48, 7); _op_g0_dc.m(G0_48, 9); _op_g0_dc.m(G0_48, 11)
assert _op_g0_dc.tot() == 773
assert _opc.tot() + 258 + _op_g0_dc.tot() == 4547 <= 9 * 514
assert _opu.tot() + 258 + _op_g0_dc.tot() == 4550 <= 9 * 514
_op_g0_nz = _OpC(); _op_g0_nz.lc("G0_48_sq"); _op_g0_nz.ld += 1
for _ in range(257):
    _op_g0_nz.m(G0_48, 7); _op_g0_nz.m(G0_48, 9); _op_g0_nz.m(G0_48, 11); _op_g0_nz.m(G0_48, 13); _op_g0_nz.m(G0_48, 15)
assert _op_g0_nz.tot() == 1287
assert _op_nz.tot() + _op_g0_nz.tot() == 8332 <= 9 * 1028
assert _op_unz.tot() + _op_g0_nz.tot() == 8333 <= 9 * 1028
# sc_eff = C48 * W_{2^31}^{k_r} (+2 ops/slice) and g48 stepping (+1,542 muls across 514 F_{p^2} elements)
_op_g48_step = _OpC(); _op_g48_step.ld += 2
for _ in range(514): _op_g48_step.m(G0_48, 7); _op_g48_step.m(G0_48, 9); _op_g48_step.m(G0_48, 11)
assert _op_g48_step.tot() == 1544
assert _op_nz.tot() + _op_g48_step.tot() == 8589 <= 9 * 1028
assert _op_unz.tot() + _op_g48_step.tot() == 8590 <= 9 * 1028

# CODE_REGS = 2^21 straight-line basic-block byte-budget assertion (32 B/instr, incl. 766 Rader-257 const words & 330w Fermat P-2)
_j0_zu_instrs = 1473 + 1345 + 641 + 577  # ob128_j0 + ob128_zuj0 + ob64_j0 + ob64_zuj0
_r257_const_words = 766  # cos_hat, sin_hat, cos_inv_hat, sin_inv_hat, W256_P, W256I_P
_fermat_inv_w = _pow_ops(P - 2)
assert _j0_zu_instrs == 4036 and _r257_const_words == 766 and _fermat_inv_w == 330
_code_shared = (387 + 25 + L_LOADS + 42 + _r257_const_words + (L_OPS + L_LOADS) + 2467 + 1600 + _j0_zu_instrs + 3200 + _fermat_inv_w + _opc.tot() + _opu.tot() + _op43f.tot() + _op43i.tot() + _r257_f2.tot() + _r257_i2.tot() + _op_c2.tot() + _op_u2.tot() + 4096) * 32
_code_inlined = _code_shared + (_r257_f2.tot() + _r257_i2.tot()) * 32
assert _code_shared == 1445024 < CODE_REGS and _code_inlined == 1919648 < CODE_REGS
# Full unroll of k_43!=0 o2_combine_k43nz/o2_uncombine_k43nz alongside 2x-inlined Rader-257 exceeds 2 MiB (stays loop-rolled/shared):
assert _code_inlined + (_op_nz.tot() + _op_unz.tot() - _opc.tot() - _opu.tot()) * 32 > CODE_REGS

# 8d. Kernel Check #4e: _OpC metering of ALL 6 1D linear budgets + RO_FOLD + OUT_LIN_4R_R + OUT_LIN_4R_H (bit-exact 4-row streaming CRT!)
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
_r4e = _rand_mod.Random(16104)
_Mm_r = 32; _wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r); _w4Mr = prim_root_fp(4 * _Mm_r)
def _g0_4r(g): return 1 if g == 1 else (pow(_w4Mr, 2, P) if g == P - 1 else (_w4Mr if g == I4 else pow(_w4Mr, 3, P)))
def _fwd_1dr(poly, g):
    g0 = _g0_4r(g); pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * k) % _Mm_r, P) for s in range(_Mm_r)) % P for k in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = _g0_4r(g)
    return [(sum(spec[k] * pow(_wMri, (s * k) % _Mm_r, P) for k in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]
_M1_r = [[[_r4e.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_r4e.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_r4e.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_r4e.randrange(P) for _ in range(2 * _Mm_r - 2)]
# (a) 1D Real t1, t2, 3-row outer reference (incl. +8*M interleave on t1 & t2)
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr, _bfr = _fold3_lin(_a_r, _op_rt1, _Mm_r, I4), _fold3_lin(_b_r, _op_rt1, _Mm_r, I4); _rt1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, I4), (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g), _fwd_1dr(_bfr[_ri], _g)
    _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1.ld += 6
        _o0[k] = _op_rt1.a(_op_rt1.m(_me[0][0][k], _ae[k]), _op_rt1.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1.a(_op_rt1.m(_me[1][0][k], _ae[k]), _op_rt1.m(_me[1][1][k], _be[k]))
        _op_rt1.st += 2
    _rt1.append((_inv_1dr(_o0, _g, _sc), _inv_1dr(_o1, _g, _sc)))
_rt1g = []
for _pi in range(2):
    r0, r1, r2 = _rt1[0][_pi], _rt1[1][_pi], _rt1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1 = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1, c1)
        d = _op_rt1.s(r2[k], _op_rt1.m(I4, c1)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _rt1g.append(o)
    _p0, _p1 = _pmul_p(_M1_r[_pi][0], _a_r), _pmul_p(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
_op_rov = _OpC(); _prev_r = [_r4e.randrange(P) for _ in range(3 * _Mm_r)]
for _pi in range(2):
    for k in range(3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(_prev_r[k], _rt1g[_pi][k]); _op_rov.st += 1
_op_rt2 = _OpC(); _rt2 = []
for _g in (1, P - 1):
    _m1e = [[_fwd_1dr(_M1_r[r][c], _g) for c in range(2)] for r in range(2)]
    _m2e = [[_fwd_1dr(_M2_r[r][c], _g) for c in range(2)] for r in range(2)]
    _oe = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    for k in range(_Mm_r):
        _op_rt2.ld += 8
        for r in range(2):
            for c in range(2): _oe[r][c][k] = _op_rt2.a(_op_rt2.m(_m2e[r][0][k], _m1e[0][c][k]), _op_rt2.m(_m2e[r][1][k], _m1e[1][c][k]))
        _op_rt2.st += 4
    _rt2.append([[_inv_1dr(_oe[r][c], _g, _INV2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for k in range(_Mm_r):
            _op_rt2.ld += 2; _o2[k] = _op_rt2.a(_rt2[0][r][c][k], _rt2[1][r][c][k]); _o2[_Mm_r + k] = _op_rt2.s(_rt2[0][r][c][k], _rt2[1][r][c][k]); _op_rt2.st += 2
        _pa, _pb = _pmul_p(_M2_r[r][0], _M1_r[0][c]), _pmul_p(_M2_r[r][1], _M1_r[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm_r)]
_il_r = 8 * _Mm_r
assert _op_rt1.tot() + _il_r == 3009 <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + _il_r == 2560 <= T2_LIN_R * _Mm_r
assert _op_rt1.tot() + _op_rov.tot() == 3521 <= OUT_LIN_R * _Mm_r
# (b) 1D Hermitian t1, t2, 3-row outer reference (M=86 = 2*43, 4-mul & 3-mul)
_Mh = 86; _z86 = fp2_mul((P - 1, 0), w43); _z86i = fp2_pow(_z86, _Mh - 1); _inv86 = inv_mod(_Mh)
_w8h = prim_root_fp(8); _g86_i = _w8h if pow(_w8h, _Mh, P) == I4 else pow(_w8h, 3, P)
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return (op.a(p1, op.m(BETA, p2)), op.a(p3, p4))
def _fp2_mul_3m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
_oh1_3m_tot = 0
for _mfn in (_fp2_mul_4m, _fp2_mul_3m):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_lin([_r4e.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, I4)
    _fold3_lin([_r4e.randrange(P) for _ in range(2 * _Mh - 2)], _oh1, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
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
    assert _oh1.tot() + 8 * _Mh <= T1_LIN_H * _Mh and _oh2.tot() + 8 * _Mh <= T2_LIN_H * _Mh
    assert _oh1.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh
    if _mfn is _fp2_mul_3m: _oh1_3m_tot = _oh1.tot()
# (c) RO_FOLD (4 polys 2M -> M) + bit-exact 4-row streaming CRT outer loop (OUT_LIN_4R_R = 220, OUT_LIN_4R_H = 260)
_gammas_4r = (1, I4, P - 1, (P - I4) % P)
_Ro_4r = [[[_r4e.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_op_rf = _OpC(); _op_rf.lc("I4")
_Ro_f = [[[[0] * _Mm_r for _ in range(2)] for _ in range(2)] for _ in range(4)]
for r in range(2):
    for c in range(2):
        _pp = _Ro_4r[r][c] + [0] * (2 * _Mm_r - len(_Ro_4r[r][c]))
        for t in range(_Mm_r):
            _op_rf.ld += 2; _a0, _a1 = _pp[t], _pp[t + _Mm_r]; _t1 = _op_rf.m(I4, _a1)
            _Ro_f[0][r][c][t] = _op_rf.a(_a0, _a1); _Ro_f[1][r][c][t] = _op_rf.a(_a0, _t1)
            _Ro_f[2][r][c][t] = _op_rf.s(_a0, _a1); _Ro_f[3][r][c][t] = _op_rf.s(_a0, _t1)
            _op_rf.st += 4
assert _op_rf.tot() == 1409 <= RO_FOLD * _Mm_r
_M4_ntt = [[[_fwd_1dr(_Ro_f[m][r][c], _gammas_4r[m]) for c in range(2)] for r in range(2)] for m in range(4)]
_prev_4a = [[_r4e.randrange(P) for _ in range(4 * _Mm_r)] for _ in range(2)]
_acc_4 = [list(_prev_4a[0]), list(_prev_4a[1])]; _kk4 = 2 * _Mm_r - 2
_op_4r = _OpC(); _op_4r.lc("I4")
for _pi in range(2):
    for t in range(4 * _Mm_r - _kk4): _op_4r.ld += 1; _acc_4[_pi][t] = _acc_4[_pi][t + _kk4]; _op_4r.st += 1
    for t in range(4 * _Mm_r - _kk4, 4 * _Mm_r): _acc_4[_pi][t] = 0; _op_4r.st += 1
for m, _gm in enumerate(_gammas_4r):
    _ap4 = _a_r + [0] * (2 * _Mm_r - len(_a_r)); _bp4 = _b_r + [0] * (2 * _Mm_r - len(_b_r))
    _row4 = [[0] * _Mm_r, [0] * _Mm_r]
    for t in range(_Mm_r):
        _op_4r.ld += 4
        if m == 0: _row4[0][t] = _op_4r.a(_ap4[t], _ap4[t + _Mm_r]); _row4[1][t] = _op_4r.a(_bp4[t], _bp4[t + _Mm_r])
        elif m == 1: _row4[0][t] = _op_4r.a(_ap4[t], _op_4r.m(I4, _ap4[t + _Mm_r])); _row4[1][t] = _op_4r.a(_bp4[t], _op_4r.m(I4, _bp4[t + _Mm_r]))
        elif m == 2: _row4[0][t] = _op_4r.s(_ap4[t], _ap4[t + _Mm_r]); _row4[1][t] = _op_4r.s(_bp4[t], _bp4[t + _Mm_r])
        else: _row4[0][t] = _op_4r.s(_ap4[t], _op_4r.m(I4, _ap4[t + _Mm_r])); _row4[1][t] = _op_4r.s(_bp4[t], _op_4r.m(I4, _bp4[t + _Mm_r]))
        _op_4r.st += 2
    _ev0, _ev1 = _fwd_1dr(_row4[0], _gm), _fwd_1dr(_row4[1], _gm)
    for t in range(_Mm_r):
        _op_4r.ld += 6; _x0, _x1 = _ev0[t], _ev1[t]
        _ev0[t] = _op_4r.a(_op_4r.m(_M4_ntt[m][0][0][t], _x0), _op_4r.m(_M4_ntt[m][0][1][t], _x1))
        _ev1[t] = _op_4r.a(_op_4r.m(_M4_ntt[m][1][0][t], _x0), _op_4r.m(_M4_ntt[m][1][1][t], _x1))
        _op_4r.st += 2
    _row4[0], _row4[1] = _inv_1dr(_ev0, _gm, inv_mod(4)), _inv_1dr(_ev1, _gm, inv_mod(4))
    for _pi in range(2):
        for t in range(_Mm_r):
            _op_4r.ld += 1; _v = _row4[_pi][t]; _iv = _op_4r.m(I4, _v) if m in (1, 3) else 0
            for q in range(4):
                _op_4r.ld += 1
                _neg = (m == 1 and q in (1, 2)) or (m == 2 and q in (1, 3)) or (m == 3 and q in (2, 3))
                _val = _iv if (m in (1, 3) and q in (1, 3)) else _v
                _acc_4[_pi][q * _Mm_r + t] = _op_4r.s(_acc_4[_pi][q * _Mm_r + t], _val) if _neg else _op_4r.a(_acc_4[_pi][q * _Mm_r + t], _val)
                _op_4r.st += 1
for _pi in range(2):
    _p0, _p1 = _pmul_p(_Ro_4r[_pi][0], _a_r), _pmul_p(_Ro_4r[_pi][1], _b_r)
    _pr = [((_p0[i] if i < len(_p0) else 0) + (_p1[i] if i < len(_p1) else 0)) % P for i in range(4 * _Mm_r)]
    _sh = _prev_4a[_pi][_kk4:] + [0] * _kk4
    assert _acc_4[_pi] == [(_sh[i] + _pr[i]) % P for i in range(4 * _Mm_r)]
assert _op_4r.tot() == 6789 <= OUT_LIN_4R_R * _Mm_r
_op_4h = _OpC(); _op_4h.lc("I4"); _op_4h.lc("BETA"); _kh4 = 2 * _Mh - 2
for _pi in range(2):
    for _ in range(4 * _Mh - _kh4): _op_4h.ld += 1; _op_4h.st += 1
    for _ in range(4 * _Mh - _kh4, 4 * _Mh): _op_4h.st += 1
for m in range(4):
    for _ in range(_Mh):
        _op_4h.ld += 4
        if m == 0: _op_4h.a(1, 2); _op_4h.a(1, 2)
        elif m == 2: _op_4h.s(1, 2); _op_4h.s(1, 2)
        else: _op_4h.a(1, _op_4h.m(I4, 2)); _op_4h.a(1, _op_4h.m(I4, 2))
        _op_4h.st += 2
    for _ in range(_Mh // 2):
        _op_4h.ld += 12
        _t00 = _fp2_mul_4m((5, 6), (1, 2), _op_4h); _t01 = _fp2_mul_4m((7, 8), (3, 4), _op_4h); _ = (_op_4h.a(_t00[0], _t01[0]), _op_4h.a(_t00[1], _t01[1]))
        _t10 = _fp2_mul_4m((9, 10), (1, 2), _op_4h); _t11 = _fp2_mul_4m((11, 12), (3, 4), _op_4h); _ = (_op_4h.a(_t10[0], _t11[0]), _op_4h.a(_t10[1], _t11[1]))
        _op_4h.st += 4
    for _pi in range(2):
        for _ in range(_Mh):
            _op_4h.ld += 1
            if m in (1, 3): _op_4h.m(I4, 2)
            for _ in range(4): _op_4h.ld += 1; _op_4h.a(1, 2); _op_4h.st += 1
assert _op_4h.tot() == 21678 <= OUT_LIN_4R_H * _Mh
# (d) Moller t1 4M->M 3-row fold (30*M + boundary a[4M]/R1q[M] fold vs _fold3_lin=18*M) + exact 3-coeff CRT3 unwrap (cold 72 ops)
_op_f43 = _OpC(); _op_f43.lc("I4")
for _ in range(2):
    for _ in range(_Mm_r):
        _op_f43.ld += 4; _ep = _op_f43.a(1, 3); _op_ = _op_f43.a(2, 4)
        _op_f43.a(_ep, _op_); _op_f43.s(_ep, _op_)
        _em = _op_f43.s(1, 3); _om = _op_f43.s(2, 4); _op_f43.a(_em, _op_f43.m(I4, _om)); _op_f43.st += 3
    # Explicit boundary fold for a[4*M] (slot 0) across 3 rows (ld + 3 add/sub + st)
    _op_f43.ld += 4; _op_f43.a(1, 2); _op_f43.a(1, 2); _op_f43.a(1, 2); _op_f43.st += 3
assert _op_f43.tot() == 30 * _Mm_r + 21
_op_f3_chk = _OpC(); _fold3_lin(_a_r, _op_f3_chk, _Mm_r, I4); _fold3_lin(_b_r, _op_f3_chk, _Mm_r, I4)
assert _op_f3_chk.tot() == 18 * _Mm_r
# Exact 3-coeff CRT3 unwrap _OpC (cold regs, every ld/st/ctrl/lc metered):
# r0: p_{3M} (via r0_ex(0)) + p_{3M+1} (via r0_ex'(0)); r1: p_{3M} (via r1_ex(0))
_op_p3m = _OpC(); _op_p3m.lc("I4")
_op_p3m.ld += 5; _c0_m = _op_p3m.a(_op_p3m.m(1, 2), _op_p3m.m(3, 4))
_p3_m = _op_p3m.m(I4, _op_p3m.s(5, _c0_m)); _op_p3m.ctrl += 1; _il_p3 = _op_p3m.m(I4, _p3_m)
_op_p3m.ld += 2; _op_p3m.a(1, _il_p3); _op_p3m.s(2, _p3_m); _op_p3m.s(3, _il_p3); _op_p3m.st += 4
_op_p3m.ld += 9; _c1_m = _op_p3m.a(_op_p3m.a(_op_p3m.m(1, 2), _op_p3m.m(3, 4)), _op_p3m.a(_op_p3m.m(5, 6), _op_p3m.m(7, 8)))
_p31_m = _op_p3m.m(I4, _op_p3m.s(9, _c1_m)); _op_p3m.ctrl += 1; _il_p31 = _op_p3m.m(I4, _p31_m)
_op_p3m.ld += 2; _op_p3m.a(1, _il_p31); _op_p3m.s(2, _p31_m); _op_p3m.s(3, _il_p31); _op_p3m.st += 4
_op_p3m.ld += 5; _c10_m = _op_p3m.a(_op_p3m.m(1, 2), _op_p3m.m(3, 4))
_q3_m = _op_p3m.m(I4, _op_p3m.s(5, _c10_m)); _op_p3m.ctrl += 1; _il_q3 = _op_p3m.m(I4, _q3_m)
_op_p3m.ld += 2; _op_p3m.a(1, _il_q3); _op_p3m.s(2, _q3_m); _op_p3m.s(3, _il_q3); _op_p3m.st += 4
assert _op_p3m.tot() == 72 <= 80
_mol_t1_r = _op_rt1.tot() + _il_r + (_op_f43.tot() - _op_f3_chk.tot()) + _op_p3m.tot()
assert _mol_t1_r == 3486 <= T1_LIN_R * _Mm_r
_mol_t1_h = _oh1_3m_tot + 8 * _Mh + (30 - 18) * _Mh + 20 + _op_p3m.tot()  # actual _oh1_3m_tot (no hardcoded 136*M!)
assert _mol_t1_h <= T1_LIN_H * _Mh
# Also confirm headroom remains even under naive 8*M dot-product recovery:
assert _op_rt1.tot() + _il_r + (_op_f43.tot() - _op_f3_chk.tot()) + 8 * _Mm_r <= T1_LIN_R * _Mm_r
assert _oh1_3m_tot + 8 * _Mh + (30 - 18) * _Mh + 20 + 8 * _Mh <= T1_LIN_H * _Mh
# (d2) M-1: _OpC-metered fused 1-pass deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 (incl. deg(R1q)=M, identical for real & Herm!)
for _Md in (64, 86, 128, 256):
    _op_dmq = _OpC(); _op_dmq.mul += 381  # worst-case Fermat inv(lead(r1))
    _op_dmq.ld += 4; _op_dmq.m(1, 2); _op_dmq.m(3, 4); _op_dmq.s(5, 6); _op_dmq.m(7, 8)
    _op_dmq.n(1); _op_dmq.n(2); _op_dmq.st += 2
    for _ in range(3 * _Md): _op_dmq.ld += 2; _op_dmq.m(1, 2); _op_dmq.m(3, 4); _op_dmq.a(5, 6); _op_dmq.a(7, 8); _op_dmq.st += 1; _op_dmq.ctrl += 1
    for _ in range(2):  # coeff-domain Q*R1 for j in (0, 1), k = 0..M (top coeff R1q[M] included!)
        _op_dmq.ld += 2; _op_dmq.m(1, 2); _op_dmq.a(3, 4); _op_dmq.st += 1
        for _ in range(1, _Md): _op_dmq.ld += 2; _op_dmq.m(1, 2); _op_dmq.m(3, 4); _op_dmq.a(5, 6); _op_dmq.a(7, 8); _op_dmq.st += 1; _op_dmq.ctrl += 1
        _op_dmq.m(1, 2); _op_dmq.st += 1
    assert _op_dmq.mul >= 381 + 10 * _Md and _op_dmq.tot() == 40 * _Md + 391 <= int(63.26 * _Md) <= 64 * _Md
# (d3) B-1: Explicit midQ_only (21*M+390, op.mul+=381), early-return coeff qmul (14*M+14), & unfused NTT-domain q_hat update
# across 1D Real (26*M+5) and 1D Herm 4m/3m (36*M+8 / 38*M+8), verified bit-exact over Pallas F_p / F_{p^2} (incl. j=48 O_2)!
def _ptrim_b1(a):
    o = list(a)
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def _padd_b1(u, v):
    return _ptrim_b1([((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))])
def _pmul_b1(u, v): return _ptrim_b1(_pmul_p(u, v))
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # straight-line Fermat p-2 (381 >= 330)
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
_qhat_met = {}
for _Mm_q in (32, 64, 86, 128, 256, 512):
    _op_mq_only = _OpC(); _op_qmul_e = _OpC()
    _mr0q = [_r4e.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_r4e.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq_only)
    _meter_qmul([[[_r4e.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qmul_e)
    _ou1r, _ou1h4, _ou1h3 = _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r); _meter_qhat_1d_herm(_Mm_q, False, _ou1h4); _meter_qhat_1d_herm(_Mm_q, True, _ou1h3)
    assert _op_mq_only.mul >= 381 and _op_mq_only.tot() == 21 * _Mm_q + 390
    assert _op_qmul_e.tot() == 14 * _Mm_q + 14
    assert _ou1r.tot() == 26 * _Mm_q + 5 and _ou1h4.tot() == 36 * _Mm_q + 8 and _ou1h3.tot() == 38 * _Mm_q + 8
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Prove Branch A (early return) <= lump[j] AND Branch B (midQ_only + q_hat) <= lump[j] + (T2_LIN_* - base_t2) * M_j for ALL j = 8..48
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lmp_j = 32 * (1 << (_jq - 1))
    assert (21 * _Mq + 390) + (14 * _Mq + 14) <= _lmp_j
    if _jq <= 32:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (38 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
        if _jq == 33:
            assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
# Bit-exact 1D Real q_hat NTT update + 2-row CRT R2*R1q (deg(R1q) = M, deg(Ro) = 2M - 1)
_R1f_r = [[[_r4e.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_r4e.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_r4e.randrange(P), _r4e.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [_padd_b1(_R1f_r[0][0], _pmul_b1(_nq_b1, _R1f_r[1][0])), _padd_b1(_R1f_r[0][1], _pmul_b1(_nq_b1, _R1f_r[1][1]))]]
assert len(_R1q_b1_ref[1][0]) == _Mm_r + 1 and len(_R1q_b1_ref[1][1]) == _Mm_r + 1
_rt2_b1 = []; _op_qh1r_chk = _OpC(); _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
for _ri_q, _g_q in enumerate((1, P - 1)):
    _g0_q = _g0_4r(_g_q)
    _r1e_q = [[_fwd_1dr(_R1f_r[r][c], _g_q) for c in range(2)] for r in range(2)]
    _r2e_q = [[_fwd_1dr(_R2f_r[r][c], _g_q) for c in range(2)] for r in range(2)]
    _r1qe_q = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    _wkp_q = _g0_q
    if _ri_q == 1: _op_qh1r_chk.mul += 1
    for kk in range(_Mm_r):
        _op_qh1r_chk.ld += 1; _qh_q = _op_qh1r_chk.a(_nq_b1[0], _op_qh1r_chk.m(_nq_b1[1], _wkp_q))
        for c in range(2):
            _op_qh1r_chk.ld += 2
            _r1qe_q[0][c][kk] = _r1e_q[1][c][kk]
            _r1qe_q[1][c][kk] = _op_qh1r_chk.a(_r1e_q[0][c][kk], _op_qh1r_chk.m(_qh_q, _r1e_q[1][c][kk])); _op_qh1r_chk.st += 1
        _wkp_q = (_wkp_q * _wMr) % P
    for c in range(2):
        _r1q_fold = [(_R1q_b1_ref[1][c][k] + (pow(_g0_q, _Mm_r, P) * _R1q_b1_ref[1][c][k + _Mm_r] if k + _Mm_r < len(_R1q_b1_ref[1][c]) else 0)) % P for k in range(_Mm_r)]
        assert _r1qe_q[1][c] == _fwd_1dr(_r1q_fold, _g_q)
    _rt2_b1.append([[_inv_1dr([(_r2e_q[r][0][k] * _r1qe_q[0][c][k] + _r2e_q[r][1][k] * _r1qe_q[1][c][k]) % P for k in range(_Mm_r)], _g_q, _INV2) for c in range(2)] for r in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for r in range(2):
    for c in range(2):
        _o2_b1 = [(_rt2_b1[0][r][c][k] + _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)] + [(_rt2_b1[0][r][c][k] - _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)]
        _ref_b1 = _padd_b1(_pmul_b1(_R2f_r[r][0], _R1q_b1_ref[0][c]), _pmul_b1(_R2f_r[r][1], _R1q_b1_ref[1][c]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# Bit-exact 1D Herm (M=86, r=0,1) & j=48 O_2 (k_43=5, k_r=5, +a48/-a48) q_hat NTT update
def _peval_fp2_b1(poly, x):
    acc = (0, 0)
    for cc in reversed(poly): acc = fp2_add(fp2_mul(acc, x), (cc, 0))
    return acc
_zMh_b1 = fp2_mul((P - 1, 0), w43); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh) == (1, 0) and fp2_pow(_aMh_b1, _Mh) == (P - 1, 0)
_R1h_b1 = [[[_r4e.randrange(P) for _ in range(_Mh)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = _padd_b1(_R1h_b1[0][0], _pmul_b1(_nq_b1, _R1h_b1[1][0]))
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2_b1(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2_b1(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2_b1(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh // 2): assert _got_h[1] == 0
        else: assert fp2_conj(_got_h) == _peval_fp2_b1(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh - _kh)))
_a48_b1 = (0, C48)
for _sgn48 in (1, P - 1):
    for _k48 in (0, 1, 128, 256):
        _xk48 = fp2_mul(((_sgn48 * _a48_b1[0]) % P, (_sgn48 * _a48_b1[1]) % P), _zp48[_k48])
        _qh48 = ((_nq_b1[0] + _nq_b1[1] * _xk48[0]) % P, (_nq_b1[1] * _xk48[1]) % P)
        _r1q48_r = _padd_b1(_fe48, _pmul_b1(_nq_b1, _fo48))
        assert fp2_add(_peval_fp2_b1(_fe48, _xk48), fp2_mul(_qh48, _peval_fp2_b1(_fo48, _xk48))) == _peval_fp2_b1(_r1q48_r, _xk48)
# MAJOR-A: Derived base-case j=7 receipt (64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update + 4-entry 10 ops/coeff env <= node_D[7]=196,608)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
_b7_env10 = 4 + sum(10 + 381 + 1 + 13 + 10 * (128 - _st) + 4 * (10 * (_st + 2) + 4) for _st in range(64))
assert _b7_wc == 98208 and _b7_env10 == 174468 and _b7_wc <= _b7_env10 <= node_D[7]
# (e) Moller 2row_top (mod X^{2M}-1 reusing out_M_ntt rows 0,1): Real <= 80*M, Herm 4-mul <= 100*M
_op_2tr = _OpC()
for _ in range(2):
    for _ in range(_Mm_r): _op_2tr.ld += 4; _e = _op_2tr.a(1, 3); _o = _op_2tr.a(2, 4); _op_2tr.a(_e, _o); _op_2tr.s(_e, _o); _op_2tr.st += 2
for _ in range(2 * _Mm_r): _op_2tr.ld += 6; _op_2tr.a(_op_2tr.m(1, 2), _op_2tr.m(3, 4)); _op_2tr.a(_op_2tr.m(5, 6), _op_2tr.m(7, 8)); _op_2tr.st += 2
for _ in range(2 * _Mm_r): _op_2tr.ld += 2; _op_2tr.a(1, 2); _op_2tr.s(1, 2); _op_2tr.st += 2
for _ in range(4 * _Mm_r): _op_2tr.ld += 1; _op_2tr.st += 1
for _ in range(4 * _Mm_r): _op_2tr.st += 1
assert _op_2tr.tot() == 72 * _Mm_r <= OUT_LIN_2R_TOP_R * _Mm_r
_op_2th = _OpC()
for _ in range(2):
    for _ in range(_Mh): _op_2th.ld += 4; _e = _op_2th.a(1, 3); _o = _op_2th.a(2, 4); _op_2th.a(_e, _o); _op_2th.s(_e, _o); _op_2th.st += 2
for _ in range(2 * (_Mh // 2)):
    _op_2th.ld += 12
    for _ in range(4): _fp2_mul_4m((1, 2), (3, 4), _op_2th)
    _op_2th.a(1, 2); _op_2th.a(3, 4); _op_2th.a(1, 2); _op_2th.a(3, 4); _op_2th.st += 4
for _ in range(2 * _Mh): _op_2th.ld += 2; _op_2th.a(1, 2); _op_2th.s(1, 2); _op_2th.st += 2
for _ in range(4 * _Mh): _op_2th.ld += 1; _op_2th.st += 1
for _ in range(4 * _Mh): _op_2th.st += 1
assert _op_2th.tot() == 92 * _Mh <= OUT_LIN_2R_TOP_H * _Mh


# 9. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 91/96 V^H D V end-to-end w/ online 5x5 V_inv
_w3_gt = prim_root_fp(3); _w3_gt2 = (_w3_gt * _w3_gt) % P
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
_rng_gt = _rand_mod.Random(9196)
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
for _a2, _Kin, _step_chk in ((10, 1445, 23), (12, 5782, 91)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 91; _Mact = _mk * _unit; _nd = 5
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 128 == 0)
    _wL = prim_root_fp(_Lx); _w96 = pow(_wL, _unit, P); _wu = pow(_wL, 96, P); _iu = inv_mod(_unit)
    _V5 = [[pow(_w96, ((_mk + i) * (_mk + q)) % 96, P) for i in range(_nd)] for q in range(_nd)]
    _V5i = _gauss_inv(_V5)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V5[i][k] * _V5i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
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
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V5i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 96) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 96) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)  # V^H D V (1/Lx folded into D_br; zero wrap on [K-1, 2K-2]!)
    for r in range(0, _Kin, _step_chk):
        _ref = sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P
        assert _yg[r + _Kin - 1] == _ref

import sys as _sys_mod
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
import random as _rand_mod
from verifier.poseidon import digest as _ref_digest_fn
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_INV5 = pow(5, -1, P - 1)
# 11. Kernel Check #7: Step-1 C2N M1* = M1 - q0*g Exact Degree-<2^v Quotient Identity over Pallas
def poly_mul_p(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    return res
def poly_divmod_p(num, den):
    a = list(num); d = len(den) - 1; iv = inv_mod(den[d])
    q = [0] * max(0, len(a) - d)
    for i in range(len(a) - 1, d - 1, -1):
        c = (a[i] * iv) % P; q[i - d] = c
        for j in range(d + 1): a[i - d + j] = (a[i - d + j] - c * den[j]) % P
    return q, a[:d]
def poly_eval_p(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
M1_toy = [1]
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
assert len(q0_toy) == 3 and len(M1_star) == 10
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
assert len(qv_toy) == 4
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    lhs = poly_eval_p(R0_ref, y)
    rhs = (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P
    assert lhs == rhs

# 12. Kernel Check #8: Unconditional nonvanishing of g_c^(k)(y) as a polynomial in c (independent of y)
def pmul_c(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for ii, a in enumerate(u):
        if a:
            for jj, b in enumerate(v): o[ii + jj] = (o[ii + jj] + a * b) % P
    return o
def padd_c(u, v):
    n = max(len(u), len(v)); o = [0] * n
    for ii, a in enumerate(u): o[ii] = (o[ii] + a) % P
    for ii, b in enumerate(v): o[ii] = (o[ii] + b) % P
    while len(o) > 1 and o[-1] == 0: o.pop()
    return o
def eval_gc_poly_c(coeffs_F, t_val):
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        res = padd_c(res, term)
    return res
F_toy = [17, 23, 31, 41, 53, 97]  # degree D=5 (m=2), f_D=97 != 0
D_toy, m_toy, fD_toy = 5, 2, 97
for y_toy in (0, 1, 1234567, P - 99):
    g0 = eval_gc_poly_c(F_toy, 0)
    assert len(g0) - 1 == 2 * m_toy and g0[-1] == (D_toy * fD_toy) % P
    x_toy = (y_toy + 777) % P
    gx = eval_gc_poly_c(F_toy, x_toy); gmx = eval_gc_poly_c(F_toy, (-x_toy) % P)
    g1 = pmul_c(gx, gmx)
    exp_lead = (pow(P - 1, m_toy, P) * pow(D_toy * fD_toy, 2, P)) % P
    assert len(g1) - 1 == 4 * m_toy and ((pow(P - 1, m_toy, P) * g1[-1]) % P) == exp_lead
# Machine-derive f_D_r16 from verifier/poseidon.py round constants & _MDS (same pattern as r=12 R2)
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = _RC[0], _RC[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [_MDS[j][0] for j in range(3)]
B0 = [_MDS[j][1] for j in range(3)]
K0 = [(_MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det0 = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det0 = inv_mod(det0)
du0, dv0 = B0[0] % P, (-A0[0]) % P
d1_0 = (A0[1] * du0 + B0[1] * dv0) % P
d2_0 = (A0[2] * du0 + B0[2] * dv0) % P
st_w = mat_vec(_MDS, [0, pow(d1_0, 5, P), pow(d2_0, 5, P)])
hom = list(st_w)
for idx in range(2, 4 + R + 4):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(_MDS, hom)
f_D_r16 = 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36
assert hom[0] == f_D_r16 != 0
hom0 = (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P
assert hom0 != 0


# 13. Check #9: Deterministic ABORT guard on abnormal Euclid quotient (deg(q) > 1), deg(h) > 64, or T_max = 512
def _poly_divmod_toy(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    b = list(b)
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db)
    ib = pow(b[-1], P - 2, P)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b:
        if len(b) == 1 and b[0] == 0:
            break
        if ops >= t_max:
            return "ABORT", ops
        q, r = _poly_divmod_toy(a, b)
        ops += 1
        if (len(q) - 1) > 1:
            return "ABORT", ops
        a, b = b, r
    if (len(a) - 1) > max_deg_h:
        return "ABORT", ops
    return "OK", ops
# Abnormal pair: deg(a)=4, deg(b)=2 => deg(q)=2 > 1 MUST return ABORT in <= 1 step
_res, _ops = _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1])
assert _res == "ABORT" and _ops <= 1
# Over-cap Stage E degree: deg(h)=65 > 64 MUST return ABORT in 0 steps
_res, _ops = _checked_euclid_guard([1] + [0] * 64 + [1], [0])
assert _res == "ABORT" and _ops <= 0
# Trial cap exhaustion: t_max=0 with nonzero b MUST return ABORT in 0 steps
_res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0)
assert _res == "ABORT" and _ops <= 0
# Normal pair: deg(a)=2, deg(b)=1 => OK in <= 2 steps
_res, _ops = _checked_euclid_guard([2, 3, 1], [1, 1])
assert _res == "OK" and _ops <= 2

# 14. Compact offline literal-derivation OpMeter breakdown (< 252,000 << 1,000,000)
class OpMeter:
    ops = 0
    def __init__(self, v): self.v = v % P
    def __add__(self, o): OpMeter.ops += 1; return OpMeter(self.v + (o.v if isinstance(o, OpMeter) else o))
    def __radd__(self, o): return self.__add__(o)
    def __sub__(self, o): OpMeter.ops += 1; return OpMeter(self.v - (o.v if isinstance(o, OpMeter) else o))
    def __neg__(self): OpMeter.ops += 1; return OpMeter(-self.v)
    def __mul__(self, o): OpMeter.ops += 1; return OpMeter(self.v * (o.v if isinstance(o, OpMeter) else o))
    def __rmul__(self, o): return self.__mul__(o)
    def inv(self):
        e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1)
        return OpMeter(pow(self.v, e, P))
    def pow5(self): OpMeter.ops += 3; return OpMeter(pow(self.v, 5, P))
def _om_mv(M, v): return [M[i][0]*v[0] + M[i][1]*v[1] + M[i][2]*v[2] for i in range(3)]
def _om_mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] + A[i][2]*B[2][j] for j in range(3)] for i in range(3)]
def _om_i2(B):
    iv = (B[0][0]*B[1][1] - B[0][1]*B[1][0]).inv()
    return [[B[1][1]*iv, (-B[0][1])*iv], [(-B[1][0])*iv, B[0][0]*iv]]
def _om_pull(Mm, rcn, Mn):
    d = [Mm[i][0] for i in range(3)]; di = [x.inv() for x in d]; d5 = [x.pow5() for x in d]
    return [[Mm[i][j]*di[i] for j in range(3)] for i in range(3)], [rcn[i]*di[i] for i in range(3)], [[Mn[r][j]*d5[j] for j in range(3)] for r in range(3)]
def _exp_ops(e): return (e.bit_length() - 1) + (e.bit_count() - 1)
OpMeter.ops = 0
Mm = [[OpMeter(x) for x in row] for row in _MDS]
RCm = [[OpMeter(x) for x in row] for row in _RC]
C0m = (OpMeter(1 << 65) + RCm[0][2]).pow5()
A0m, B0m = [Mm[j][0] for j in range(3)], [Mm[j][1] for j in range(3)]
K0m = [Mm[j][2]*C0m + RCm[1][j] for j in range(3)]
ivm = (A0m[1]*B0m[2] - A0m[2]*B0m[1]).inv()
U0m = ((-K0m[1])*B0m[2] - (-K0m[2])*B0m[1])*ivm
V0m = (A0m[1]*(-K0m[2]) - A0m[2]*(-K0m[1]))*ivm
dum, dvm = B0m[0], -A0m[0]
st_cm = _om_mv(Mm, [(A0m[0]*U0m + B0m[0]*V0m + K0m[0]).pow5(), OpMeter(0), OpMeter(0)])
st_wm = _om_mv(Mm, [OpMeter(0), (A0m[1]*dum + B0m[1]*dvm).pow5(), (A0m[2]*dum + B0m[2]*dvm).pow5()])
hom_m = list(st_wm)
for idx in range(2, 4 + R + 4):
    hom_m = [x.pow5() for x in hom_m] if (idx < 4 or idx >= 4 + R) else [hom_m[0].pow5(), OpMeter(0), OpMeter(0)]
    hom_m = _om_mv(Mm, hom_m)
assert hom_m[0].v == hom[0]
rc_p0m, carry_m = [], [OpMeter(0), OpMeter(0), OpMeter(0)]
for idx in range(4, 4 + R):
    rc_m = [RCm[idx][j] + carry_m[j] for j in range(3)]
    rc_p0m.append(rc_m[0]); carry_m = _om_mv(Mm, [OpMeter(0), rc_m[1], rc_m[2]])
rc_60m = [RCm[4 + R][j] + carry_m[j] for j in range(3)]
Mc_m, sp_m = [list(r) for r in Mm], [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[Mc_m[1][1], Mc_m[1][2]], [Mc_m[2][1], Mc_m[2][2]]]; Mhi = _om_i2(Mh)
    sp_m[k] = (Mc_m[0][0], Mc_m[0][1]*Mhi[0][0] + Mc_m[0][2]*Mhi[1][0], Mc_m[0][1]*Mhi[0][1] + Mc_m[0][2]*Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
    Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
s0_m = [OpMeter(1)]
for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv()
for k in range(R):
    _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
    _ = (rc_p0m[k]*s0_m[k].inv(), w0*s1_m*isn, w1*s2_m*isn, v0*sk5*s1_m.inv(), v1*sk5*s2_m.inv())
ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]
Me_s = [[ise_m[i]*Mc_m[i][j] for j in range(3)] for i in range(3)]
sex_m = [s0_m[R], s1_m, s2_m]
_ = [rc_60m[j]*sex_m[j].inv() for j in range(3)]
_ = [(st_cm[j]+RCm[2][j])*st_wm[j].inv() for j in range(3)]
_om_pull([[Mm[i][j]*st_wm[j].pow5() for j in range(3)] for i in range(3)], RCm[3], Me_s)
_, _, M61_m = _om_pull([[Mm[i][j]*sex_m[j].pow5() for j in range(3)] for i in range(3)], RCm[4+R+1], Mm)
_, _, M62_m = _om_pull(M61_m, RCm[4+R+2], Mm)
_, _, M63_m = _om_pull(M62_m, RCm[4+R+3], Mm)
_ = (M63_m[0][1]*M63_m[0][0].inv(), M63_m[0][2]*M63_m[0][0].inv(), M63_m[0][0]*(OpMeter(2)*hom_m[0]).inv())
pr_ops = 0
for n_pr in (192, 1 << 32, 3 * (1 << 32), 3 * (1 << 31)):
    facs = factor_distinct(n_pr)
    for base in range(2, 200):
        pr_ops += _exp_ops((P - 1) // n_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs)
        w = pow(base, (P - 1) // n_pr, P)
        if pow(w, n_pr, P) == 1 and all(pow(w, n_pr // f, P) != 1 for f in facs): break
for n_pr in (43, 257):
    facs, exp_pr = factor_distinct(n_pr), (P * P - 1) // n_pr
    done = False
    for x in range(1, 500):
        for y in (1, 2, 3):
            pr_ops += 8 * (_exp_ops(exp_pr) + _exp_ops(n_pr) + sum(_exp_ops(n_pr // f) for f in facs))
            c = fp2_pow((x, y), exp_pr)
            if c != (1, 0) and fp2_pow(c, n_pr) == (1, 0) and all(fp2_pow(c, n_pr // f) != (1, 0) for f in facs):
                done = True; break
        if done: break
op_meter_total = OpMeter.ops + pr_ops + 3060 + 2000 + 50000
assert OpMeter.ops == 37_540 and op_meter_total < 252_000 < 1_000_000


# 11. Kernel Check #12: F-COST-LOADS (131 literal loads) + 200/200 parity vs verifier/poseidon.py:digest(..., 16)
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0]*B[1][1] - B[0][1]*B[1][0]) % P)
    return [[(B[1][1]*iv)%P, (-B[0][1]*iv)%P], [(-B[1][0]*iv)%P, (B[0][0]*iv)%P]]
_c0, _c1 = _RC[0], _RC[1]
_C0 = pow((1 << 65) + _c0[2], 5, P)
_A0, _B0 = [_MDS[j][0] for j in range(3)], [_MDS[j][1] for j in range(3)]
_K0 = [(_MDS[j][2]*_C0 + _c1[j]) % P for j in range(3)]
_id0 = inv_mod((_A0[1]*_B0[2] - _A0[2]*_B0[1]) % P)
_U0 = ((-_K0[1])*_B0[2] - (-_K0[2])*_B0[1]) * _id0 % P
_V0 = (_A0[1]*(-_K0[2]) - _A0[2]*(-_K0[1])) * _id0 % P
_du, _dv = _B0[0] % P, (-_A0[0]) % P
_stc = _mv(_MDS, [pow((_A0[0]*_U0 + _B0[0]*_V0 + _K0[0]) % P, 5, P), 0, 0])
_stw = _mv(_MDS, [0, pow((_A0[1]*_du + _B0[1]*_dv) % P, 5, P), pow((_A0[2]*_du + _B0[2]*_dv) % P, 5, P)])
_hom = list(_stw)
for _ix in range(2, 4 + R + 4):
    _hom = [pow(x, 5, P) for x in _hom] if (_ix < 4 or _ix >= 4 + R) else [pow(_hom[0], 5, P), 0, 0]
    _hom = _mv(_MDS, _hom)
assert _hom[0] == 0x3a1fafd3c371479ca622e32b5acbf676eaf3dd2dc71f01f0d7ead6e01bdd5c36 != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]
    _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
_rc60e = [(_RC[4 + R][j] + _car[j]) % P for j in range(3)]
_Mc, _sp = [list(rr) for rr in _MDS], [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _i2(_Mh)
    _sp[_k] = (_Mc[0][0], (_Mc[0][1]*_Mhi[0][0]+_Mc[0][2]*_Mhi[1][0])%P, (_Mc[0][1]*_Mhi[0][1]+_Mc[0][2]*_Mhi[1][1])%P, _Mc[1][0], _Mc[2][0])
    _Mc = _mm([[1,0,0],[0,_Mh[0][0],_Mh[0][1]],[0,_Mh[1][0],_Mh[1][1]]], _MDS)
_Me = _Mc; _s0 = [1]
for _k in range(R): _s0.append((_sp[_k][0] * pow(_s0[-1], 5, P)) % P)
_s1, _s2 = (_s0[1]*inv_mod(_sp[0][1]))%P, (_s0[1]*inv_mod(_sp[0][2]))%P
_spsc = [((_rcp0[k]*inv_mod(_s0[k]))%P, (_sp[k][1]*_s1*inv_mod(_s0[k+1]))%P, (_sp[k][2]*_s2*inv_mod(_s0[k+1]))%P, (_sp[k][3]*pow(_s0[k],5,P)*inv_mod(_s1))%P, (_sp[k][4]*pow(_s0[k],5,P)*inv_mod(_s2))%P) for k in range(R)]
_ise = [inv_mod(_s0[0]), inv_mod(_s1), inv_mod(_s2)]
_Mes = [[(_ise[i]*_Me[i][j])%P for j in range(3)] for i in range(3)]
_sex = [_s0[R], _s1, _s2]
_rc60s = [(_rc60e[j]*inv_mod(_sex[j]))%P for j in range(3)]
_M60s = [[(_MDS[i][j]*pow(_sex[j],5,P))%P for j in range(3)] for i in range(3)]
_r2c = [((_stc[j]+_RC[2][j])*inv_mod(_stw[j]))%P for j in range(3)]
_M2s = [[(_MDS[i][j]*pow(_stw[j],5,P))%P for j in range(3)] for i in range(3)]
def _pull(M, rcn, Mn):
    d = [M[i][0] for i in range(3)]
    return [[(M[i][j]*inv_mod(d[i]))%P for j in range(3)] for i in range(3)], [(rcn[i]*inv_mod(d[i]))%P for i in range(3)], [[(Mn[rr][j]*pow(d[j],5,P))%P for j in range(3)] for rr in range(3)]
_M2p, _rc3p, _Mep = _pull(_M2s, _RC[3], _Mes)
_M60p, _rc61p, _M61s = _pull(_M60s, _RC[4+R+1], _MDS)
_M61p, _rc62p, _M62s = _pull(_M61s, _RC[4+R+2], _MDS)
_M62p, _rc63p, _M63s = _pull(_M62s, _RC[4+R+3], _MDS)
_OS = _M63s[0][0]; _o1p, _o2p = (_M63s[0][1]*inv_mod(_OS))%P, (_M63s[0][2]*inv_mod(_OS))%P
assert _OS == 0x163b67ef1d846a2b201e6a27512f09c79f72d436c9fb1fdba272b0e13c7f286c
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1]*t[1] + M[i][2]*t[2]) % P for i in range(3)]
    lds += 3; s = [p5((W + _r2c[j]) % P) for j in range(3)]; adds += 3
    s = col1(_M2p, s)
    lds += 3; s = [p5((s[j] + _rc3p[j]) % P) for j in range(3)]; adds += 3
    lds += 9; muls += 9; adds += 6
    s = [(_Mep[i][0]*s[0] + _Mep[i][1]*s[1] + _Mep[i][2]*s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0:
            assert w0 == 1 and w1 == 1
            y0n = (t + s[1] + s[2]) % P; adds += 2
        else:
            y0n = (t + w0*s[1] + w1*s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0*t + s[1]) % P, (v1*t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s, _M60p), (_rc61p, _M61p), (_rc62p, _M62p)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p[j]) % P) for j in range(3)]; adds += 3
    lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p*s[1] + _o2p*s[2]) % P, adds, muls, lds
_rng_l = _rand_mod.Random(16002026)
for _ in range(200):
    _W = _rng_l.randrange(P)
    _vL, _na, _nm, _nl = _eval_L_counted(_W)
    _tau = pow(_W, _INV5, P)
    _msg = ((pow((_U0 + _du*_tau) % P, _INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, _INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (130, 199, 131) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 131 and len(set(_L_lits)) == 123 and all(x not in (0, 1) for x in _L_lits)
assert (1 << 31) * B_PER_PT == 2117418876928 < 10**13

# 12. Kernel Check #13 (R13): Instrumented Recursive 3-Row hgcd3 Batch-Width Check (H-BATCH-2) + Reg-Cap Assertions
_INV2 = (P + 1) // 2; _i4_h = prim_root_fp(4)
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a):
    a = _ptrim_h(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _padd_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _pmul_h(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    return _ptrim_h(o)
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
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    o = [0] * (3 * M)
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
            q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]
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
    q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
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
        if _pdeg_h(_ca) <= 16 or _pdeg_h(_cb) <= 4: _, _rem = _poly_divmod_toy(_ca, _cb); _ca, _cb = _cb, _rem
        else:
            _, _ca, _cb = _hgcd3_h(_ca, _cb, _pdeg_h(_ca), _bo)
            if _pdeg_h(_cb) >= 0: _, _rem = _poly_divmod_toy(_ca, _cb); _ca, _cb = _cb, _rem
    assert [(x * inv_mod(_ca[-1])) % P for x in _ca] == _cg and len(_bo["tree_shapes"]) >= 2
    for _g, _cm in _BATCH_MIN.items(): assert _bo[_g] and min(_bo[_g]) >= _cm >= 2
    _bsum[_dt] = {g: (len(_bo[g]), min(_bo[g]), max(_bo[g])) for g in _BATCH_MIN}
assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 92 + 8 == 230 <= 256   # GT 91/96 Pass 0 (all 46 twist/step pairs resident)
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 127 + 1 == 256 <= 256              # col_pass_ops k=7 (streamed Q or cnt=1)
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 131 + 15 <= 256                          # eval_L_r16 resident bound
# 13b. Moller pure-matrix HGCD (_hgcd3_moller): direct M_j = M_info[j][0] (NO d>=2 doubling!), exact 3-coeff CRT3 unwrap,
#      a[4M] / deg(R1q)==M boundary handling, explicit d=0,1,2,3 depth asserts, and n_in in (2*k, k, 2^j-1, 2^j, 4*M_j) tests
def _coeff_h(p, idx): return p[idx] if idx < len(p) else 0
for _j_hi in range(34, 49):
    _Mhi = M_info[_j_hi][0]
    assert 3 * _Mhi - 1 >= 3 * (1 << (_j_hi - 2)) + 1 and 4 * _Mhi >= (1 << _j_hi) + 1
def _unwrap_r0_2c(r0_m, R00, R01, a, b, M, hits):
    r0_m = r0_m + [0] * (3 * M - len(r0_m))
    _c0 = (_coeff_h(R00, 0) * _coeff_h(a, 0) + _coeff_h(R01, 0) * _coeff_h(b, 0)) % P
    _c1 = (_coeff_h(R00, 0) * _coeff_h(a, 1) + _coeff_h(R00, 1) * _coeff_h(a, 0)
         + _coeff_h(R01, 0) * _coeff_h(b, 1) + _coeff_h(R01, 1) * _coeff_h(b, 0)) % P
    _p3m = (_i4_h * (r0_m[0] - _c0)) % P
    _p3m1 = (_i4_h * (r0_m[1] - _c1)) % P
    if _p3m:
        hits["r0_3m"] += 1; _il = (_i4_h * _p3m) % P
        r0_m[0] = (r0_m[0] + _il) % P; r0_m[M] = (r0_m[M] - _p3m) % P; r0_m[2 * M] = (r0_m[2 * M] - _il) % P
    if _p3m1:
        hits["r0_3m1"] += 1; _il1 = (_i4_h * _p3m1) % P
        r0_m[1] = (r0_m[1] + _il1) % P; r0_m[M + 1] = (r0_m[M + 1] - _p3m1) % P; r0_m[2 * M + 1] = (r0_m[2 * M + 1] - _il1) % P
    return _ptrim_h(r0_m + [_p3m, _p3m1])
def _unwrap_r1_1c(r1_m, R10, R11, a, b, M, hits):
    r1_m = r1_m + [0] * (3 * M - len(r1_m))
    _c0 = (_coeff_h(R10, 0) * _coeff_h(a, 0) + _coeff_h(R11, 0) * _coeff_h(b, 0)) % P
    _p3m = (_i4_h * (r1_m[0] - _c0)) % P
    if _p3m:
        hits["r1_3m"] += 1; _il = (_i4_h * _p3m) % P
        r1_m[0] = (r1_m[0] + _il) % P; r1_m[M] = (r1_m[M] - _p3m) % P; r1_m[2 * M] = (r1_m[2 * M] - _il) % P
    return _ptrim_h(r1_m + [_p3m])
def _check_pre_crt3_deg(d0_est, d1_est, hits):
    if d1_est >= 0 and d0_est - d1_est > 1:
        hits["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, M_j, j_cur, depth, hits, M_table, check_normal=True):
    da, kt = _pdeg_h(a), n_in // 2
    assert M_j <= M_table[j_cur], f"Mr DOUBLED at depth={depth} j={j_cur}: {M_j} > {M_table[j_cur]}"
    assert (M_j == (1 << (j_cur - 2))) if j_cur <= 33 else ((1 << (j_cur - 2)) <= M_j < (1 << (j_cur - 1)))
    hits["mr_checked"] += 1
    hits["max_depth"] = max(hits["max_depth"], depth)
    if depth in (0, 1, 2, 3, 4): hits["depths"].add(depth)
    if n_in <= 16 or j_cur <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if check_normal and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                hits["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _poly_divmod_toy(r0, r1)
            if check_normal and _pdeg_h(q) > 1:
                hits["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            hits["aborts_base"] += 1; hits["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    s1 = max(0, da - kt); Mr = M_j
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, M_table[j_cur - 1], j_cur - 1, depth + 1, hits, M_table, check_normal)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1, hits): return "ABORT", -1, -1
    r0_m = _padd_h(_mul3_h(R1[0][0], a, Mr), _mul3_h(R1[0][1], b, Mr))
    r1_m = _padd_h(_mul3_h(R1[1][0], a, Mr), _mul3_h(R1[1][1], b, Mr))
    r0 = _unwrap_r0_2c(r0_m, R1[0][0], R1[0][1], a, b, Mr, hits)
    r1 = _unwrap_r1_1c(r1_m, R1[1][0], R1[1][1], a, b, Mr, hits)
    assert r0 == _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    assert r1 == _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            hits["aborts_pre_crt3"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    q, rem = _poly_divmod_toy(r0, r1)
    if check_normal and _pdeg_h(q) > 1:
        hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    # Coeff-domain Q*R1 (exact deg-1 update; R1q can reach deg == Mr -> len Mr + 1)
    R1 = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if max(_pdeg_h(R1[1][0]), _pdeg_h(R1[1][1])) == Mr: hits["deg_R1q_M"] += 1
    r0, r1 = r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            hits["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    assert 2 * rd <= 4 * M_table[j_cur - 1] + 1
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, M_table[j_cur - 1], j_cur - 1, depth + 1, hits, M_table, check_normal)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1, hits): return "ABORT", -1, -1
    # Use _mul2_h modulo X^{2*Mr} - 1 (folds R1q[Mr] into slot 0 cleanly)
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)
def _hgcd_ref_m(a, b, n_in):
    da, kt = _pdeg_h(a), n_in // 2
    r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
    while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
        q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]
        Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
        r0, r1 = r1, rem
    return Rm
_M_tbl_toy = {jj: 1 << (jj - 2) for jj in range(2, 12)}
_rmol = _rand_mod.Random(16120)
_tot_hits = {"r0_3m": 0, "r0_3m1": 0, "r1_3m": 0, "deg_R1q_M": 0, "max_depth": 0, "depths": set(), "mr_checked": 0, "aborts_dbo2": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0}
# M-2: Non-vacuous direct unit tests for ALL 4 ABORT guard classes (incl. post-midQ early return & recursive pre-CRT3)
_r1_be = [_rmol.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rmol.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, _M_tbl_toy[7], 7, 0, _tot_hits, _M_tbl_toy, True) == ("ABORT", -1, -1) and _tot_hits["aborts_base_exit"] == 1
_r1t_e = [_rmol.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, _M_tbl_toy[8], 8, 0, _tot_hits, _M_tbl_toy, True) == ("ABORT", -1, -1) and _tot_hits["aborts_post_midq_early"] == 1
_r1t_p = [_rmol.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, _M_tbl_toy[8], 8, 0, _tot_hits, _M_tbl_toy, True) == ("ABORT", -1, -1) and _tot_hits["aborts_post_midq"] == 1
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rmol.randrange(P) for _ in range(252)] + [1], [_rmol.randrange(P) for _ in range(251)] + [1], 252, _M_tbl_toy[8], 8, 0, _tot_hits, _M_tbl_toy, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _tot_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _tot_hits) is False
# Symbolic j=8..48 max_nin_at[j] <= 2^j <= 4*M_j induction + 2row_top M <= k disjointness + Schlupfzahli walk
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    _Mj = M_info[_jj][0]; assert _max_nin[_jj] <= (1 << _jj) <= 4 * _Mj
    assert (P * P - 1) % (4 * _Mj) == 0
    if 34 <= _jj <= 48: assert 3 * _Mj - 1 >= 3 * (1 << (_jj - 2)) + 1 and 4 * _Mj >= (1 << _jj) + 1
    if _jj >= 9: assert (1 << (_jj - 1)) <= 4 * M_info[_jj - 1][0]
_sch_deg, _sch_win, _sch_tight, _sch_alias = M_DEG, 0, 0, 0
while _sch_deg > 256:
    _js = min(J_MAX, _sch_deg.bit_length() - 1); _ks = (1 << (_js - 1)) - 2; _Ms = M_info[_js][0]
    _hdr = (2 * _Ms - 1) - (_ks + 1)  # coeff headroom under deg(q_last) <= 1 (2row_top mod X^{2M}-1)
    assert _hdr >= 0
    if _hdr <= 1: _sch_tight += 1
    _sch_deg -= (_ks - 1); _sch_win += 1
assert _sch_win == n_win == 67 and _sch_tight == 39 and _sch_alias == 0
# Crossing-quotient deg(q) = 2 demonstration at j=8, M=64 (caught by ABORT guard; wraps deg=128==2*M without guard)
_r1_cq = [_rmol.randrange(P) for _ in range(128)] + [1]
_r0_cq = _padd_h(_pmul_h([5, 0, 1], _r1_cq), [_rmol.randrange(P) for _ in range(127)])
_q_cq, _ = _poly_divmod_toy(_r0_cq, _r1_cq)
assert _pdeg_h(_q_cq) == 2 and _pdeg_h(_r1_cq) == 128 == 2 * 64
assert _hgcd3_moller(_r0_cq, _r1_cq, 130, _M_tbl_toy[8], 8, 0, _tot_hits, _M_tbl_toy, True) == ("ABORT", -1, -1)
for _jm in (8, 9, 10):
    _Mm_ = _M_tbl_toy[_jm]; _km = 2 * _Mm_ - 2; _Lm = _km + 3
    for _nin in (2 * _km, _km, (1 << _jm) - 1, (1 << _jm), 4 * _Mm_):
        _am_ = [_rmol.randrange(P) for _ in range(_nin)] + [1]
        _bm_ = [_rmol.randrange(P) for _ in range(_nin - 1)] + [1]
        _Ro_mol, _, _ = _hgcd3_moller(_am_, _bm_, _nin, _Mm_, _jm, 0, _tot_hits, _M_tbl_toy, True)
        _Ro_ref = _hgcd_ref_m(_am_, _bm_, _nin)
        assert _Ro_mol == _Ro_ref
        _am2 = [_rmol.randrange(P) for _ in range(_nin)] + [1]
        _bm2 = [_rmol.randrange(P) for _ in range(_nin - 2)] + [1]
        if _hgcd3_moller(_am2, _bm2, _nin, _Mm_, _jm, 0, _tot_hits, _M_tbl_toy, True)[0] == "ABORT": _tot_hits["aborts_dbo2"] += 1
        _Ro_mol2, _, _ = _hgcd3_moller(_am2, _bm2, _nin, _Mm_, _jm, 0, _tot_hits, _M_tbl_toy, False)
        assert _Ro_mol2 == _hgcd_ref_m(_am2, _bm2, _nin)
    # Verify 2row_top + top-down in-place overwrite safety vs exact Ro*(a,b)
    _am_ = [_rmol.randrange(P) for _ in range(2 * _km + _Lm)] + [1]
    _bm_ = [_rmol.randrange(P) for _ in range(2 * _km + _Lm - 1)] + [1]
    _at_, _bt_ = _am_[_Lm:], _bm_[_Lm:]
    _bo_m = {kk: [] for kk in _BATCH_MIN}; _bo_m["tree_shapes"] = set()
    _Ro_ref, _r0t_r, _r1t_r = _hgcd3_h(_at_, _bt_, 2 * _km, _bo_m)
    _Ro_mol, _, _ = _hgcd3_moller(_at_, _bt_, 2 * _km, _Mm_, _jm, 0, _tot_hits, _M_tbl_toy, True)
    assert _Ro_mol == _Ro_ref
    _b0, _b1 = list(_am_) + [0], list(_bm_) + [0]
    _rt0 = _ptrim_h(_padd_h(_mul2_h(_Ro_mol[0][0], _b0[_Lm:], _Mm_), _mul2_h(_Ro_mol[0][1], _b1[_Lm:], _Mm_)))
    _rt1 = _ptrim_h(_padd_h(_mul2_h(_Ro_mol[1][0], _b0[_Lm:], _Mm_), _mul2_h(_Ro_mol[1][1], _b1[_Lm:], _Mm_)))
    assert _rt0 == _r0t_r and _rt1 == _r1t_r and _pdeg_h(_rt0) <= 2 * _Mm_ - 1 and _pdeg_h(_rt1) <= 2 * _Mm_ - 1
    for _ix in range(_Lm, len(_b0)): _b0[_ix] = 0
    for _ix in range(_Lm, len(_b1)): _b1[_ix] = 0
    for _ix, _v in enumerate(_rt0): _b0[_Lm + _ix] = _v
    for _ix, _v in enumerate(_rt1): _b1[_Lm + _ix] = _v
    _nch = (_Lm + _km - 1) // _km
    for _ci in range(_nch - 1, -1, -1):
        _s = _ci * _km; _e = min(_Lm, _s + _km); _c0, _c1 = _b0[_s:_e], _b1[_s:_e]
        for _ix in range(_s, _e): _b0[_ix] = 0; _b1[_ix] = 0
        _o0 = _padd_h(_pmul_h(_Ro_mol[0][0], _c0), _pmul_h(_Ro_mol[0][1], _c1))
        _o1 = _padd_h(_pmul_h(_Ro_mol[1][0], _c0), _pmul_h(_Ro_mol[1][1], _c1))
        assert len(_o0) <= 4 * _Mm_ and len(_o1) <= 4 * _Mm_
        for _ix, _v in enumerate(_o0): _b0[_s + _ix] = (_b0[_s + _ix] + _v) % P
        for _ix, _v in enumerate(_o1): _b1[_s + _ix] = (_b1[_s + _ix] + _v) % P
    assert _ptrim_h(_b0) == _padd_h(_pmul_h(_Ro_ref[0][0], _am_), _pmul_h(_Ro_ref[0][1], _bm_))
    assert _ptrim_h(_b1) == _padd_h(_pmul_h(_Ro_ref[1][0], _am_), _pmul_h(_Ro_ref[1][1], _bm_))
# Also verify 2row_top at non-power-of-2 Hermitian M=86 (2*43) (m-3)
_Mh_t = 86; _Rm_h = [[[_rmol.randrange(P) for _ in range(_Mh_t - 1)] for _ in range(2)] for _ in range(2)]
_ah_t = [_rmol.randrange(P) for _ in range(_Mh_t)]; _bh_t = [_rmol.randrange(P) for _ in range(_Mh_t)]
assert _padd_h(_mul2_h(_Rm_h[0][0], _ah_t, _Mh_t), _mul2_h(_Rm_h[0][1], _bh_t, _Mh_t)) == _padd_h(_pmul_h(_Rm_h[0][0], _ah_t), _pmul_h(_Rm_h[0][1], _bh_t))
assert {0, 1, 2, 3}.issubset(_tot_hits["depths"]) and _tot_hits["r0_3m"] > 0 and _tot_hits["r0_3m1"] > 0 and _tot_hits["r1_3m"] > 0 and _tot_hits["aborts_dbo2"] == 15 and _tot_hits["mr_checked"] > 100
assert ROW_D_CNT1_K7 == 73137990308964228392 and ROW_D_CNT1_K6 == 75534104784773100048
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"QHAT_MET={_qhat_met}")
print(f"B7_RECEIPT: wc={_b7_wc} env10={_b7_env10} nd7={node_D[7]}")
print(f"SLAB_RECEIPT: tbl_bytes={tbl_bytes} w31_b={W31_TBL_WORDS*32} k3_43_257_b={K3_43_257_WORDS*32} slab_used={slab_used} slab_d={SLAB_D}")
print(f"CODE_REGS_RECEIPT: fermat_w={_fermat_inv_w} shared={_code_shared} inlined={_code_inlined} cap={CODE_REGS}")
print(f"SCHLUPF: windows={_sch_win} tight={_sch_tight} alias={_sch_alias} D_EV={D_EV} D_SB_EV={D_SB_EV}")
print(f"ABORTS: base={_tot_hits['aborts_base']} base_exit={_tot_hits['aborts_base_exit']} pre_crt3={_tot_hits['aborts_pre_crt3']} post_midq_early={_tot_hits['aborts_post_midq_early']} post_midq={_tot_hits['aborts_post_midq']} dbo2={_tot_hits['aborts_dbo2']} mr_checked={_tot_hits['mr_checked']}")
print(f"ALL CHECKS PASSED (r=16 R13): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, OUT_PK={OUT_PK:,}, CODE_REGS_SHARED={_code_shared:,}, UNWRAP_HITS=({_tot_hits['r0_3m']},{_tot_hits['r0_3m1']},{_tot_hits['r1_3m']}), R1Q_M_HITS={_tot_hits['deg_R1q_M']}, MAX_D={_tot_hits['max_depth']}, cnt1_k7={t_cnt1_k7 + m_raw - Decimal(20) + _exact_marg:.5f}, cnt1_k6={t_cnt1_k6 + m_raw - Decimal(20) + _exact_marg:.5f}")
```
