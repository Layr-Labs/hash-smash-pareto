# Ordinary Collision Bound for Orchard Poseidon `r = 19` (`poseidon-orchard-r19-prefix-v1`) -- Revision R12

**Target:** `poseidon-orchard-r19-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 19` partial rounds `4..22`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(19) = 216 + 21 * 19 = 615`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 65.39554` (`N_MAX = 29,829,021,590,010,750,415,176` primitive operations; raw `log2(N_MAX / 615) = 65.3946921`, `+0.0008479` bits upward margin)
- `memory_log2_bytes = 64.04910` (`FOOTPRINT = 19,074,050,641,729,945,600` bytes; raw `log2(FOOTPRINT) = 64.0482451`, `+0.0008549` bits upward margin; exact `UP_MARGIN = 0.0017028` bits)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `65.39554 + max(0, 64.04910 - 20) = 109.44464` (**`-0.05432` bits** vs top external rival `6168f867` at `109.49896`; **`-0.00134` bits** vs live `R8` `701579ef` at `109.44598`; **`-0.21926` bits** vs accepted `21008caa` at `109.66390`; `+0.00998` bits vs prior `3cd8603e` at `109.43466`; `+0.03639` bits vs invalidated live `R9` `bf8762c4` at `109.40825`; `+0.00022` bits vs prior `R10` at `109.44442`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

**Revision R12 Summary (Helium XHigh `B-1`, `M-1`, `M-2`, `m-1..m-6` Closure on R11, `0.00000 b` Score Hit):**
Revision R12 closes every finding from the `Helium XHigh` cold-read refutation of `R11` (`3994b1a1`) with zero change to `N_MAX`, `FOOTPRINT`, `time_log2 = 65.39554`, `memory_log2_bytes = 64.04910`, `success_probability = 0.39199`, or `norm = 109.44464`:
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) right after `midQ` with zero extra arena memory for **1D Real** (`26*M + 5`), **1D Herm `4m/3m`** (incl. `j = 48` `O_2` `k_43 != 0` with `sc_eff` and `BETA*xi`: `36*M + 8` / `38*M + 8`), and **2D_fp contiguous `r`-outer** (`q_hat(r, t) = nq0 + nq1 * w_{2B}^t`, `52*M + 3`, proving exact `R2 * R1q mod (X^M - gamma)` even with `deg(R1q) = M` because `deg(R2_r * R1q_r) <= 2B - 1 < 2B`). Verified `midQ(3M+1, 3M) + qmul(M) + q_hat_update <= 124*M + 1,905` across all `M in {32, 64, 86, 128, 256, 512}` (`M = 512`: `31,641 / 36,764 / 37,788 / 44,951 <= 65,393`) and analytically `87*M + 410 <= 124*M + 1,905` for all `j = 8..54`. Confirmed `t2` is strictly 2-row CRT `X^{2M} - 1` (row `2` `X^M - I4` not needed after `t1`).
2. **`M-1` (`j = 48` `k_43 != 0` `2.12 MB` table + `sc_eff` + `g48` stepping):** Explicitly itemizes the `3 * 43 * 257 = 33,153` `F_{p^2}` (`2,121,792` B) `(k_3, k_43, k_257)` table in `SLAB_D` `tables_b` (`SLAB_USED = 59,034,789,892,928` B = `10.49%` of `SLAB_D`, `FOOTPRINT` unchanged), explicitly meters `sc_eff = C48 * W_{2^31}^{k_r}` (`+2` ops/slice) and fused `G0_48` twist with `g48` stepping (`+1,542` muls across `514` `F_{p^2}` elements): `_opc48 = 6,943 <= 8,224`, `+1,542 = 8,485 <= 9,252` (`_opu48 = 6,944`, `+1,542 = 8,486 <= 9,252`).
3. **`M-2` (`ABORT` guards & non-vacuous tests):** Adds the missing `if d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1` guard on the post-midQ early return, tracks distinct abort counters, and adds direct non-vacuous unit tests exercising base-exit `d0_b - d1_b > 1`, post-midQ early-return `d0 - d1 > 1`, post-midQ `d0 - d1 > 1`, and recursive (depth-1 stubbed) `aborts_pre_crt3` inside `_hgcd3_moller`.
4. **`m-1..m-6`:** Pushes 1D `M1r2_t` (`4 * BM`) on `hi` in `TwoEndedArena` for `j <= 48` (`D_PEAK = 16,995,652,097,808,531,456` unchanged, `EV = 165,666,810`, `> 2.07e18` B spare); fixes `_b7_wc` to exact `7` ops/coeff (`98,208 <= 196,608 = nd[7]`) and itemizes straight-line Fermat `P - 2` (`330` words = `10,560` B) inside `CODE_REGS` (`1,416,992 / 2,097,152` B = `67.57%`, `2x`-inlined `Rader-257`: `1,880,032` B = `89.65%`); fixes stale `158.03 -> 160.00` in Section 6.2 `M-3` note; fixes `exp_r19_probe.py:37` comment `r = 22 -> r = 19`; verifies outer `j = 54` bound `max_nin_at[j] <= 2^j <= 4 * M_j` for all `j = 8..54`; fixes `M10` root invariance against ground-truth `_W31_gt` and documents `W_{2^31}^{k_r}` half-table sign negation and removed peel-loop `Mat = M` note.

**Revision R11 Summary (Wave-11 `d >= 2` & `inv_mod` Seam Closure on R10):**
Revision R11 repairs every Wave-11 seam identified on `R10` (which itself closed both `R9` `B-1` blockers `b790c1d5` and `c20972f3` plus `M-1..M-3, m-1, m-2`):
1. **Pinned `M_info[j]` (zero `bit_length()` doubling) + 3-coeff CRT3 unwrap + `a[4*M]` fold + integer-degree `d0 - d1 > 1` `ABORT`:** Removes `M = 1 << ((max(da, n_in) + 7) // 4 - 1).bit_length()` silent doubling (`64->128`, `128->256`, `256->512`) and replaces the peel loop (which exceeded `p1 <= 2, p2 <= 2` on `n_in = 4*M`) with pinned `M = M_info[j_lvl][0]`, exact `a[4*M]`/`b[4*M]` folding into index `0` inside `_fold4to3_lin` (`+4` ops for `(a, b)`), exact 3-coeff `O(1)` CRT3 unwrap `_unwrap_crt3_3coeff` (`r0: X^{3M}, X^{3M+1}`; `r1: X^{3M}`, `_OpC`-metered at `59` ops/node, fitting unchanged `T1_LIN_R/H/2D = 108/150/164`), `R1q[M]` fold handling in `_mulmod_h`, and integer-degree `(Rm, d0, d1)` with `d0 - d1 > 1` checked `ABORT` guards before CRT3, after unwrap, inline at `deg(q) > 1`, before `R2 * R1`, and at base-case exit. Verified at depths `d = 0..3` on `n_in in {k, 2*k, 2^j - 1, 2^j, 4*M_j}` for `j = 8, 9, 10` (zero child `M` overflows).
2. **Exact `inv_mod = 381` + `4`-load metering (`Q_MID_PEEL_INV = 5 * 381 = 1,905`):** Replaces `op.ctrl += 1` inside `_meter_deg1_step` with `op.ld += 4; op.mul += 381; op.ctrl += 1` (conservatively charging `381` MULs per Fermat `p - 2` inversion, strictly above `_pow_ops(P - 2) = 330`) across `1` midQ + `4` peels (`M = 32: 5,730`, `M = 64: 9,538`, `M = 128: 17,154`, `M = 256: 32,386`, `M = 512: 62,850`), adding `Q_MID_PEEL_INV = 1,905` ops/node across ALL `j = 8..54` (`+4,435,423,761,606,069,195` ops total, `+0.0002145` bits raw, outward-rounded `time_log2: 65.39532 -> 65.39554`, `norm: 109.44442 -> 109.44464`). Also meters the `p1 = p2 = 0` coeff-domain path (`_coeff_divmod_deg1_op(3M+1, 3M) + _coeff_qr1_op`: `41.094*M` at `M = 64`, `39.535*M` at `M = 86`) and verifies worst-case base-case `j = 7` (`89,632 <= 196,608 = nd[7]`).
3. **`j = 48` `k_43 != 0` `F_{p^2}` slice & `W_{2^31}^{k_r}` in `SLAB_D`:** Adds Check #4c bit-exact `_OpC`-metered `_o2c_k43`/`_o2u_k43` on `W_{43}^7 * W_{2^31}^5 * Z257^k` (`6,941 / 6,942 <= 8 * 1,028`, `7,969 / 7,970 <= 9 * 1,028` incl. fused `G0_48` twist) alongside `full_z = True` (`3,722 / 3,725`, `+514` twist `= 4,236 / 4,239 <= 9 * 514`), and adds `W_{2^31}^{k_r}` (`2^30 * 32 = 34,359,738,368` B) to `tables_b` (`SLAB_USED = 59,034,787,771,136` B = `10.49%` of `SLAB_D = 2^49`, `FOOTPRINT` unchanged).
4. **`TOP2_LIN_R = 72` (`68*M`) & `a[4*M]` confirmation:** Confirms `2row_top` runs FIRST and overwrites `[L_lo..L_lo+2M]` (zero `ovadd_top` read-add-write; `FOLD4_EX_COEF = 4` zeroes `[L_lo+2M..deg]`), and verifies `a[4*M]` folding bit-exact against brute-force reduction mod `(X^M - 1)(X^M + 1)(X^M - I4)`.

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 19)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..22` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6, Appendix A Check #4b).
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Pure `F_p` 2D Stage D transforms (`j = 49..54`): `M_j = n2 * B` with `n2 = 2^30` and `B = 2^(j - 32)` (`2^17..2^22`), satisfying `4 * n2 = 2^32 | (p - 1)` and `2 * B <= 2^23 | (p - 1)` identically in `F_p` for all four CRT roots `{1, -1, i, -i}` (no extension field needed).
   - Normalization denominator: `C(19) = 216 + 21 * 19 = 615` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5` in `F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0 = kappa_0` (constant in `tau`), `L_1 = delta_1 tau`, and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 (mod p)`.

Applying the round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Setting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` yield distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation has `2` full rounds (`2, 3`), `r = 19` partial rounds (`4..22`), and `4` full rounds (`60..63`), totaling `25` S-box layers. Thus the digest along the line is a univariate polynomial `F(W)` of degree at most `D = 5^25 = 298,023,223,876,953,125`. Direct highest-power propagation from the `verifier/poseidon.py` constants (Appendix A Check #7 and `experiments/exp_r19_probe.py`) proves the leading coefficient is nonzero:
`f_D_r19 = 0x372bbd630869483fcfd7626b66e661fb5fbb64cebe675474f430286799f8a5cc != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 149,011,611,938,476,562`.
In `t = s^2`, the leading coefficient of `g_c(t)` at `t^m` is `f_D_r19 != 0` (independent of `c`), while `g_c(0)` viewed as a polynomial in `c` has leading term `D * f_D_r19 * c^{2m}`. Let `g_tilde_c(t) = f_D_r19^-1 * g_c(t)` be monic. Any nonzero quadratic-residue root `S = s^2 in F_p*` gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r19-prefix-v1`.

Since `p - 1 = 2^32 * Q_odd` with `Q_odd = (p - 1) / 2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1) / 2 = 2^31 * Q_odd`. Thirty-one Graeffe squaring steps `g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)` produce monic degree-`m` `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(19) = 615`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw. No unit-cost inversion or exponentiation: `x^5` costs `3` MULs, batch inversion uses Montgomery's trick, and offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed inside `N_MAX`.
- **Uniform register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`) and `>= 2*k + (2^k - 1) + 15` for all `k = 3..7`.
  - **Metered per-slice loop control (`_meter_slice_loop`, replacing flat `ctrl += 64`):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `181` at `128`, `72` at `43`, `13` at `2`, `9` at `1`), counting `1` loop init, `3` ops per 8-way unrolled group, `2` remainder-loop header ops, `3` ops per tail slice, `2` exit ops, and `1` explicit base-pointer advance per slice. Both `Rader-257` (plus `_op_c2` and `_op_u2`) and `Rader-43` call `_meter_slice_loop(128) = 181` and `_meter_slice_loop(43) = 72`, respectively.
  - **Per-slice `k = 7` extra overhead (independent guard `_K7_SPILL_OPS = (1 + 1) + (1 + 1)`):** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) whenever `k == 7` (2 ptr-step + 2 tw-bank/spill-select ops on the full 256-reg file; checked by `_meter_slice_loop(cnt, True) == loop_ctrl(cnt) + K7_SLICE_EXTRA * cnt`).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is strictly forbidden and asserted against in Appendix A and `_c_row_pure`.
- **Trivial-twiddle `j = 0` & disjoint `zu` specializations (`M-1`, `_OpC`-metered for `k = 1..7`):**
  Straight-line radix-2 DIF kernels eliminate the `j = 0` multiply (`w^0 = 1`) in every butterfly group (`2^k - 1` muls saved: `ob64: 704 -> 641`, `ob128: 1600 -> 1473`). For disjoint `zu` zero-padded transforms (`2^(k-1)` active inputs, `2^(k-1)` zeros), layer 0 additionally drops `2^k` adds/subs (`2 * 2^k - 1` total saved: `ob64_zuj0 = 577`, `ob128_zuj0 = 1345`). All four large straight-line kernels (`ob128_j0 = 1473`, `ob128_zuj0 = 1345`, `ob64_j0 = 641`, `ob64_zuj0 = 577`) are explicitly itemized inside `CODE_REGS` (Section 8.2). In `pow2_c(a, zu, cnt, kmax)`: `kbot = max(_dp_splits(a, cnt, kmax)[1])`, and `tw_disc = 0` whenever `cnt == 1` (zero un-modeled discount in `C_STEP1` or `cnt = 1` fallbacks; asserted across all `a = 1..32, kmax in {6, 7}`). Notice `fl = 2.2 * ceil(a / 7)` binds across all `j >= 49` `2D_fp` levels.
- **Scaling-constant & leaf-constant audit (`ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`):**
  `ODD_C[257]` is raised from `32.0` to `33.0` to accommodate `_meter_slice_loop(128) = 181` on `Rader-257`, `_op_c2`, and `_op_u2`:
  - `r3-ob64`: `2,467` ops (`229 <= 256` regs); `ob128`: `1,600` ops (`256` regs, `155 <= 269`); `ob128m`: `3,200` ops (`193` regs).
  - `DFT_3`: `16` ops resident (`5.333 <= 5.70` ops/w; `18` ops non-resident).
  - `Rader-257` 1-pass: `7,095 / 7,099`; strict 2-pass `<= 195`-reg: `7,414 / 7,418 <= 8,481 = 257 * 33.0`.
  - Full `514`-word `F_{p^2}` `Rader-257` (incl. `_op_c2` / `_op_u2` with `_meter_slice_loop(128) = 181`): **`16,678 / 16,553 <= 16,962 = 514 * 33.0`**.
  - `Rader-43` (with `_meter_slice_loop(43) = 72`): **`1,077 / 1,104 <= 1,161 = 43 * 27.0`** (`+22` extra sign negs: `1,099 / 1,126 <= 1,161`).
  - `O_2` `combine`/`uncombine` (`j = 41` half-`z`: `3,464 / 3,467 <= 7 * 514`; `j = 48` `full_z = True`: **`3,722 / 3,725 <= 8 * 514`**, plus metered `G0_48` twist `514` ops = **`4,236 / 4,239 <= 9 * 514`**; explicit `k_43 != 0` `F_{p^2}` slice on `W_3^{k_3} * W_{43}^{k_43} * Z257^{k_257}` [`3 * 43 * 257 = 33,153` `F_{p^2}` = `2,121,792` B itemized in `SLAB_D` `tables_b`] with `sc_eff = C48 * W_{2^31}^{k_r}` [`+2` ops/slice] and fused `G0_48` twist with `g48` stepping [`+1,542` muls]: **`6,943 / 6,944 <= 8 * 1,028`**, **`8,485 / 8,486 <= 9 * 1,028`**; `W_{2^31}^{k_r}` is stored as a half-table via sign negation `W_{2^31}^{k_r + 2^30} = -W_{2^31}^{k_r}`).
  - All 18 linear budgets + `Q_MID_PEEL_COEF = 124` + `Q_MID_PEEL_INV = 1,905` + `RO_FOLD4_COEF = 48` + `FOLD4_EX_COEF = 4` are `_OpC`-metered in Appendix A Check #4e (Section 6.2).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `col_pass_ops` (`k = 7`, streamed `Q in {257, 43*257}`, `VCNT`, or `2D_fp` `1024`-tile) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 89/96` Pass 0 (`k_io = 5`, `Q = 96`, `m = 89`, `max_u = 45`) | `96` | `31 + 2` | `8 + 1 + 90` | **`228`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` resident) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r19` (`146` literal loads/call billed) | `15` | `0` (or `146` res.) | `0` | **`15` (`161`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

---

## 4. Stage B: `365`-Op + `146`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`145 ADD + 220 MUL = 365` Arithmetic + `146` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation, we reduce the 25-S-box-layer bypass line to **exact `145 ADD + 220 MUL = 365` canonical `F_p` arithmetic ops plus `F-COST-LOADS(19) = 5 * 19 + 51 = 146` nontrivial constant-literal loads** (`138` distinct, zero `0`/`1` literals; `OUTSCALE = 0x181180931ca189eb14c6142a02dd0d5246c4d0da38286c1eeaf085358d4767fe` folded into Stage B/F scaling). Every call bills all `146` literal loads (`F-COST-LOADS`, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 19)` in Appendix A Check #7). Constants pin SHA-256: `7ae17b592f212a3fc7bc440d53744334374d830daacd73903df6175eb48fb1fb` (asserted in Appendix A).

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set:
`K = ceil((m + 1) / h) = 11,564,824`, `n1 = K * h = (2K) * h' = 149,011,622,591,987,712` (`pad = 1.0000000715`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r19)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (365 + 146 + 29) + 8 = 1,088` ops/point, followed by one Graeffe-domain extension `EXT_GR` and a `2 * n1` margin:
`ROW_B = 1,088 * n1 + EXT_GR + 2 * n1 = 208,123,128,885,858,566,470` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 89/96` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops), one `EXT_GR` extension, and `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^55`):** Computes `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..55` (`cnt = 1` strictly sequential for 1D `k <= 42` with `tw_disc = 0`, zero-truncation 2D for `k >= 43`, recomputed under `OB_CONST`, `_meter_slice_loop`, `K7_SLICE_EXTRA = 4 * cnt`, and `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^21 + 1` overlap-add chunks of length `2^35`), then `q = floor(Y^{2^55} M_1^* / g^(31))` (`2 * fq + iq`), evaluates `q(O1)` and `q_0(O1)` (one full `EXT_SQ`), applies `R_0(y) = -(y^{2^55} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #6), and extends `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3 * B_N1 = 14,305,115,768,830,820,352` B `< 4 * B_N1 = POOL_CAP`.
3. **167 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** `122` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4 * B_N1 = POOL_CAP`.

### 5.1 Good-Thomas `3 x 2^23` / `3 x 2^24` `89/96` Outer `V^H D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `OB_CONST`, `_meter_slice_loop`, and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 8,939,620,412,905,505,776` ops.
- `INNER_H_TOT = 8,713,077,773,035,407,328` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 23,129,647`, `4K - 1 = 46,259,295`), Stage C uses Good-Thomas `3 x 2^23 = 25,165,824` (`geo_ext`, `unit = 262,144`) and `3 x 2^24 = 50,331,648` (`x_conv`, `unit = 524,288`) keeping `89/96` cosets (`k_io = 5`, `M_act = 23,330,816` and `46,661,632`, strictly divisible by `128`, `VCNT = 12,288`):
- **Zero twiddle spilling in Pass 0 (`228 <= 256` field regs):** `max_u = 45` at both `geo_ext` and `x_conv` (`96 + 31 + 2 + 1 + 90 + 8 = 228 <= 256` regs; `io_setup` bills `+4 * max_u = 180` ops/unit).
- **Metered sparse `r3`:** `r3_f = 6 * n_two + 2 * n_one`, `r3_t = 6 * n_two + 4 * n_one` (all 6 nonzero patterns metered in Appendix A Check #5).
- **Full `5`-layer `ob32`, middle pass (`k <= 6`), `ob128m` (`3,200` ops, `193` regs), and `7 x 7` Vandermonde `D_br` (Section 7.2).**

Exact Stage C totals:
- `GEO_EXT = 27,385,396,593,283,020,998` (`M_ACT_G = 23,330,816`, `LX_G = 25,165,824`, `UNIT_G = 262,144`)
- `X_CONV = 28,274,304,714,521,145,734` (`M_ACT_X = 46,661,632`, `LX_X = 50,331,648`, `UNIT_X = 524,288`)
- `EXT_SQ = 45,264,637,419,094,032,550`, `EXT_GR = 45,700,460,260,591,960,390`
- `C_GRAEFFE = 1,485,405,807,187,000,632,368`
- `C_STEP1 = 263,468,084,917,678,184,481`
- `C_LOOP = 15,455,304,176,657,891,088,532`
- `C_EXIT = 119,553,799,279,982,950,930`
- **Total `ROW_C` = `17,323,731,868,042,552,856,311`** ops.

---

## 6. Stage D: Inductive Moller Pure-Matrix HGCD (`moller3 + 2row_top`) + 4-Row CRT Outer Loop (`jm = 54`, Zero Drop)

### 6.1 Pinned Moller Pure-Matrix HGCD (`_hgcd3_moller`), 3-Coeff CRT3 Unwrap & `3*M` / `2*M` Cancellation

In Revision R9, `_build_row_d` omitted `Apply 2` inside `nd[j]` while skipping the outer top-`2k` multiply. Revision R10 introduced pure-matrix Moller HGCD (`_hgcd3_moller`) plus `2row_top`, and Revision R11 closes the remaining Wave-11 `d >= 2` and `inv_mod` seams (`M_info[j]` pinning with zero `bit_length()` doubling, exact `a[4*M]` fold, 3-coeff CRT3 unwrap, integer-degree `d0 - d1 > 1` `ABORT` guards, and `inv_mod = 381` MULs), verified bit-exact over Pallas `F_p` in Appendix A Check #8:

1. **Pinned `M = M_info[j_lvl][0]` invariant (zero doubling, zero peels):** Passing `j_lvl` explicitly fixes `M = M_info[j_lvl][0]` at every depth (`len(a), len(b) <= 4*M + 1`, asserting `M_info[j]` shape through `j = 54` with zero `bit_length()` doubling from `64->128`, `128->256`, or `256->512`). Removing the peel loop (which reached `p1 = 4, p2 = 4` on `n_in = 4*M`) keeps `deg(R1) < M` (`<= 0.996*M`), `deg(R1q) <= M` (with `R1q[M]` folded into index `0` by `_mulmod_h`), and `deg(Ro) < 2*M` across all depths `d = 0..3` on `n_in in {k, 2*k, 2^j - 1, 2^j, 4*M_j}`. From the real outer `j = 54` call (`n_in = 2 * k_54 = 2^54 - 4`), symbolic induction confirms `max_nin_at[j] <= 2^j <= 4 * M_j` for all `j = 8..54` (so standalone `n_in = 4 * M_42` or `4 * M_34` cannot occur in the real outer loop; at `j = 49 -> 48`, `kt_c1 <= 2^47 = M_49`).
2. **`3*M` CRT apply (`R1 * (a, b)` via `fold4to3` + `a[4*M]` fold + 3-coeff CRT3 unwrap):** `_fold4to3_lin` explicitly folds `p[4*M]` into `a0` at `k = 0` (`+4` ops for `(a, b)`, zero truncation). Under `H-NORMAL`, `deg(r0) <= 3*M + 1` and `deg(r1) <= 3*M`, so exact 3-coeff `O(1)` CRT3 unwrap `_unwrap_crt3_3coeff` recovers `(r0: X^{3M}, X^{3M+1}; r1: X^{3M})` via `p_{3M+t} = I4 * (y[t] - p_t) mod p` (`59` ops/node: `19 ld + 14 mul + 14 add + 12 st`), fitting unchanged `T1_LIN_R = 108` (`3,456 == 108*32` at `M = 32`; `6,848 <= 6,912` at `M_8 = 64`), `T1_LIN_H = 150` (`11,761` 4m / `12,793` 3m `<= 12,900` at `M = 86`), and `T1_LIN_2D = 164` (`5,120 <= 5,248` at `M = 32`).
3. **Integer-degree `(Rm, d0, d1)` & `d0 - d1 > 1` `ABORT` guard:** `_hgcd3_moller` returns `(Rm, d0, d1)` and returns `("ABORT", -1, -1)` whenever `d1 >= 0 and d0 - d1 > 1` (checked at base-case exit, before CRT3, after CRT3 unwrap, on post-CRT3 early return, inline at `deg(q) > 1`, on post-midQ early return, and before `R2 * R1`). All four guard classes (base-case exit, post-midQ early return, post-midQ, and recursive depth-1 pre-CRT3) are exercised directly by non-vacuous unit tests in Appendix A Check #8.
4. **Middle quotient + unfused NTT-domain `q_hat` update + conservative `inv_mod = 381` envelope (`Q_MID_PEEL_COEF = 124`, `Q_MID_PEEL_INV = 1,905`):** `_meter_deg1_step` charges `op.ld += 4; op.mul += 381; op.ctrl += 1` per straight-line Fermat `p - 2` `inv_mod` (`330` words itemized inside `CODE_REGS`, conservatively billed `381` MULs). Because the peel loop was removed in R11 (a 4-peel loop with `Mat = M` would require `147.17..149.72 * M + 1,905`, moot here), `Q_MID_PEEL_COEF * M + Q_MID_PEEL_INV = 124 * M + 1,905` funds the true worst-case `1 midQ` on `(deg 3M+1, deg 3M)` (`21*M + 393`), coefficient-domain `Q * R1` (`_meter_qmul(R1, M) = 14*M + 14` for early return), **AND** the unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` across rows `0, 1` (`X^M - 1`, `X^M + 1`, swapping row pointers `(0, 1) <-> (1, 0)` for `R1q[0][c] = R1[1][c]` and overwriting `R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]` with zero extra arena memory):
   - **1D Real (`j = 8..33`):** `q_hat(r, k) = nq0 + nq1 * g0_r * w_M^k` (`26*M + 5`), verified bit-exact with `R2 * R1q` (`deg(R1q) = M`, `deg(Ro) = 2M - 1`).
   - **1D Herm (`j = 34..48`, `4m/3m`, incl. `O_2` `k_43 != 0`):** `q_hat = nq0 + nq1 * sc_eff * (BETA*xi, xr)` (`36*M + 8` `4m`, `38*M + 8` `3m`, explicitly billing `sc_eff = C48 * W_{2^31}^{k_r}` and `BETA*xi`), verified bit-exact at `M = 86` (`r = 0, 1`) and `j = 48` `O_2` (`k_43 = 7, k_r = 5`).
   - **`2D_fp` contiguous `r`-outer (`j = 49..54`):** `q_hat(r, t) = nq0 + nq1 * w_{2B}^t` (independent of `r`, `52*M + 3`). Although `R1q_r(X) = R1[0]_r(X) + Q(X)*R1[1]_r(X)` leaves degree `B` unfolded in length-`2B` DFT domain, `deg(R2_r) <= B - 1` implies `deg(R2_r * R1q_r) <= 2B - 1 < 2B`, so length-`2B` IDFT plus `_inv2m` fold recovers exact `R2 * R1q mod (X^M - gamma)` (verified bit-exact at `n2 = 8, B = 4, M = 32` with `deg(R1q) = M, deg(Ro) = 2M - 1`).

   | `M` | `midQ` (`3M+1, 3M`, incl. `qmul(M)`) | `u1r` (1D Real) | `u1h4` / `u1h3` (1D Herm) | `u2d` (`2D_fp` `r`-outer) | Worst `midQ + u2d` | Budget `124*M + 1,905` | Slack |
   | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
   | `32` | `1,524` | `837` | `1,160` / `1,224` | `1,667` | `3,191` | `5,873` | `+2,682` |
   | `64` | `2,644` | `1,669` | `2,312` / `2,440` | `3,331` | `5,975` | `9,841` | `+3,866` |
   | `86` | `3,414` | `2,241` | `3,104` / `3,276` | `4,475` | `7,889` | `12,569` | `+4,680` |
   | `128` | `4,884` | `3,333` | `4,616` / `4,872` | `6,659` | `11,543` | `17,777` | `+6,234` |
   | `256` | `9,364` | `6,661` | `9,224` / `9,736` | `13,315` | `22,679` | `33,649` | `+10,970` |
   | `512` | `18,324` | `13,317` | `18,440` / `19,464` | `26,627` | `44,951` | `65,393` | `+20,442` |

   Analytically for all `j = 8..54`, `87*M + 410 <= 124*M + 1,905` (`37*M + 1,495` slack). Worst-case base-case `j = 7` (`64` deg-1 steps at `inv_mod = 381` and exact `7` ops/coeff): `98,208 <= 196,608 = nd[7]`.
5. **Pure-matrix output (`Ro = R2 * R1q`):** `deg(Ro) <= 2*M - 1` (`<= 2*M - 2` on `n_in = 2*k`), computed via strictly 2-row CRT mod `X^{2M} - 1` (`t2`: rows `0` and `1` only; `R1q` row `2` `X^M - I4` is never needed after `t1`; zero wraparound). No `Apply 2` exists inside `nd[j]`.

### 6.2 Complete 4-Row CRT Outer Loop, `2row_top`, Overwrite Safety & `_OpC`-Metered Linear Budgets

Because `nd[j]` returns `Ro` only (not `(r0o, r1o)`), every outer window `j = min(54, deg.bit_length() - 1)`, `k = 2^(j-1) - 2`, `L_lo = deg - 2*k` executes:
1. **4-row transform of `Ro`:** `RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3)` (`_op_ro4 = 44*M + 1 <= RO_FOLD4_COEF * M = 48*M`, no dummy `_OpC()`).
2. **`2row_top` multiply on `(a[L_lo:], b[L_lo:])` FIRST:** Length `2*k = 4*M - 4` folded `4 -> 2` mod `X^{2M} - 1` (`_fold4to2_lin`, reusing `out_M_ntt` rows `0, 1` -- zero extra NTT memory!), inverse-CRT2 into `(r0o, r1o)` (`deg(r0o) <= 2*M - 1`, `deg(r1o) <= 2*M - 2`), written directly to `a_ip[L_lo..L_lo+2M], b_ip[L_lo..L_lo+2M]` (`2*(f0+f1) + 2*(i0+i1) + TOP2_LIN_* * M`), plus metered tail-zeroing `FOLD4_EX_COEF = 4` (`_op_fex = 4*M - 7` stores zeroing `a_ip[L_lo+2M..deg]` and `b_ip[L_lo+2M..deg-1]`).
3. **Top-down in-place 4-row CRT chunks (`ci = n_ch - 1 .. 0`):** Every chunk has length `ch_len <= k`, so `(k + ch_len - 1) <= 4*M` (asserted on every window: `n_win = 77`, `rem_deg = 249 <= 256`, `n_ch_tot = 198`, `outer_min_hd = 5`). Reading chunk `ci` from `[st..en)` into `out_in` (`4*BM_54`) and zeroing `[st..en)` before adding `Ro * chunk` into `[st..st+2k)` never clobbers any lower unconsumed chunk `0..ci-1` (verified bit-exact at `j = 8, 9` in Appendix A Check #8). Because `deg(r0o) <= 2*M - 1 = k + 1`, the outer degree bound advances conservatively by `deg -= (k - 1)`.

All 18 linear budgets + `Q_MID_PEEL_COEF` + `Q_MID_PEEL_INV` + `RO_FOLD4_COEF` + `FOLD4_EX_COEF` are `_OpC`-metered in Appendix A Check #4e (`= 1` fails every budget; `2row_top` executes FIRST overwriting `[L_lo..L_lo+2M]` with zero `ovadd_top` read-add-write):

| Linear Budget | 1D Real (`j <= 32`) | 1D Herm. 4m / 3m (`j = 33..48`) | Pure `F_p` `2D_fp` Net `y_r` (`j = 49..54`) |
| --- | ---: | ---: | ---: |
| `T1_LIN_*` (`fold4to3` + `a[4M]` + 59-op unwrap3) | `108.00 <= 108` (`M_8=64`: `107.00`) | `136.76 / 148.76 <= 150` | `160.00 <= 164` (`+8*M` legacy `add_r` fails) |
| `T2_LIN_*` (2-row `R2 * R1q`) | `80.00 <= 84` | `120.01 / 136.01 <= 144` | `144.00 <= 164` |
| `OUT_LIN_*` (3-row legacy ref) | `110.03 <= 120` | `140.02 / 152.02 <= 162` | `170.03 <= 184` |
| `OUT_LIN_4R_*` (4-row outer chunk) | `144.06 <= 152` | `184.03 / 200.03 <= 212` | `224.06 <= 232` |
| `TOP2_LIN_*` (`2row_top` FIRST mod `X^{2M}-1`) | `68.00 <= 72` | `88.01 / 96.01 <= 100` | `108.00 <= 112` |
| `Q_MID_PEEL` (`inv=381`) / `RO_FOLD4` / `FOLD4_EX` | `M=64: 9,538 <= 9,841` (`124*M+1,905`) | `44.03 <= 48` | `4.00 - 7/M <= 4` |

*(Reconciliation note `M-3`: in `2D_fp`, `_inv2m` executes `y_r` `add+mul` = `12*M` in `t1`/`o3`, `16*M` in `t2`/`o4`, `8*M` in `top2` already billed inside `ii`. Only the unbilled `ld+st` = `18*M` / `24*M` / `12*M` is added to `_OpC`, giving `160.00` (with `+4` `a[4*M]` fold and `59`-op `_unwrap_crt3_3coeff`), `144.00`, `170.03`, `224.06`, `108.00`.)*

### 6.3 Level Architecture (`j = 8..54`), Mixed-Radix Boundary & `H-BATCH-2` Sensitivity

1. **Levels `j = 8..32` (1D real `F_p`):** `M_j = 2^(j-2)` (`cnt = 2`, `k <= 6` strictly).
2. **Level `j = 33` (1D real `F_p`):** `M_33 = 2^31` (`c0 = 170,776,364,065`, `c1 = 172,923,847,713 > 2 * pure_half + 9*M`).
3. **Levels `j = 34..41` (1D Hermitian `F_{p^2}`, `Q = 257`):** `j = 41` (`M_41 = 257 * 2^31`): `c0 = 50,593,683,214,401`, `c1 = 51,145,586,511,937`, `c2 = 54,721,927,192,706` (`W_{2^33} = C41 * u` even/odd split, `o2_combine/uncombine = 3,464/3,467 <= 7 * 514`).
4. **Levels `j = 42..48` (1D Hermitian `F_{p^2}`, `Q = 43 * 257`):** `Rader-43` (`1,077 / 1,104 <= 1,161 = 43 * 27.0` with `_meter_slice_loop(43) = 72`) is the single real-to-Hermitian boundary (`257` real fibers -> `1` real DC + `21` complex pairs), followed by `Rader-257` (`1` real + `21` `F_{p^2}` fibers, `357,652 / 355,031 <= 11,051 * 33.0 = 364,683`). At `j = 48` (`M_48 = 71,195,525,382,144`): `c0 = 8,853,115,907,418,950`, `c1 = 8,924,311,432,801,094`, `c2 = 9,385,638,052,727,232` (`full_z = True` `o2_combine/uncombine = 3,722/3,725` + metered `G0_48` twist `514` = `4,236/4,239 <= 9 * 514`; explicit `k_43 != 0` `F_{p^2}` `_o2c_k43`/`_o2u_k43` using the itemized `3 * 43 * 257 = 33,153` `F_{p^2}` [`2,121,792` B] table in `SLAB_D` `tables_b`, `sc_eff = C48 * W_{2^31}^{k_r}` [`+2` ops/slice], and fused `G0_48` twist with `g48` stepping [`+1,542` muls] = `6,943/6,944 <= 8 * 1,028`, `8,485/8,486 <= 9 * 1,028`).
5. **Levels `j = 49..54` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i, -i}`):** `n2 = 2^30`, `B = 2^(j-32)` (`B = 2^17..2^22`, `M_54 = 4,503,599,627,370,496`), `ok = False` identically. All `4` roots verified bit-exact over Pallas `F_p` in Appendix A Check #4d (exact `2*M` tw/untw and `2*M` fold checks). Outer loop `out_M_ntt` uses `32 * BM_54` (`4` rows `x 2*M` per entry), freeing `out_M_coeff = 8 * BM_54` on `hi` before `out_in (4) + out_acc (8) + out_row (4)`.
6. **Stage D Totals & `H-BATCH-2` / `M-1` Sensitivity:**
   - Baseline (`cnt = 2`): **`ROW_D = 12,297,166,473,082,337,988,891`**.
   - **Case (i) (`cnt = 1, k <= 7`):** `ROW_D_CNT1_K7 = 12,575,109,364,230,146,054,811` (raw `109.45632`, margined **`109.45802`**, **`-0.04094` b** vs `6168f867` `109.49896`, `+0.02336` b vs `3cd8603e` `109.43466`).
   - **Case (ii) (`cnt = 1, k <= 6`):** `ROW_D_CNT1_K6 = 12,896,557,370,849,749,975,539` (raw `109.47164`, margined **`109.47334`**, **`-0.02562` b** vs `6168f867` `109.49896`, `+0.03868` b vs `3cd8603e` `109.43466`).
   - **`M-1` `tw_disc = 0` stress (`cnt = 2`):** D-only `N = 29,911,765,311,170,754,228,552` (raw `109.44693`, margined `109.44864`); C+D `N = 29,915,119,807,114,574,550,540` (raw `109.44710`, margined `109.44880`).
   - **`ODD_C` sensitivity (`cnt = 2`, exact `UP_MARGIN = 0.0017028`):** `(28, 34)` -> `29,883,892,608,344,317,187,596` (raw `109.44559`, margined `109.44729`); `(29, 35)` -> `29,938,763,626,639,013,947,628` (raw `109.44824`, margined `109.44994`).
7. **Deterministic checked `ABORT` contract:** Every Stage D Euclidean step checks `deg(q) <= 1` and integer-degree `d0 - d1 <= 1` (checked at base-case exit, before CRT3, after unwrap, and before `R2 * R1`; crossing quotient `deg(q_last) >= 2` aborts cleanly under `H-NORMAL`), every Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`; failure returns `ABORT` strictly within `N_MAX` and `FOOTPRINT` (Appendix A Checks #6 and #8).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (`ROW_EFG = 110,000,001,003,504` ops)

- **Stage E (`ROW_E = 10^14` ops):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` Cantor-Zassenhaus trials (`<= 1.61e9` ops, `~1.03e11` with `64`-way allowance, `~970x` headroom). Exact integer binomial tail verifies `eps_cz < 2^-242` and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (`ROW_F = 10^13` ops):** Scans `s_j = s_0 xi^j` over `j in [0, 2^31)` calling `L` twice (`2^31 * 1,088 = 2,336,462,209,024` ops, `4.28x` headroom).
- **Stage G & Tiny Offline Constants (`preprocessing_log2 = 20`):** `6 * 377 + 12 + 2 * 615 + 1,000,000 = 1,003,504` ops.

### 7.2 Online Materialization of Twiddle, Rader, and `7 x 7` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

Sequential generation of twiddles (`< 1.5e11` ops), `Rader-43` (`42` consts) and `Rader-257` (`4,868 + 1,154 = 6,022` ops), online `7 x 7` `V_inv` (`< 3,000` ops, `1,568` B), `49 * (unit_g + unit_x) = 38,535,168` RHS ops, and two unpruned length-`Lx` FFTs (`<= 6,039,797,760` ops) total `< 1.6e11 << 10^13` ops (`> 64x` headroom).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(19) = 615`)

| Stage | Description | Live `R8` (`701579ef`) | Prior `R10` | **This Package (`R12`)** | Share |
| --- | --- | ---: | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `7 x 7` `V^-1`, both `D_br` | `10,000,000,000,000` | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `365`-op + `146`-load `L(W)` on `O1'` + `EXT_GR` + `2*n1` | `208,213,220,318,161,802,854` | `208,123,128,885,858,566,470` | **`208,123,128,885,858,566,470`** | `0.6977%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N + `167` `GT 89/96` steps + exit | `17,352,932,066,056,598,644,471` | `17,323,731,868,042,552,856,311` | **`17,323,731,868,042,552,856,311`** | `58.0768%` |
| **`ROW_D`** | Moller3 + `inv=381` + `2row_top` + 4-row CRT `jm=54` | `12,295,488,424,298,651,451,054` | `12,292,731,049,320,731,919,696` | **`12,297,166,473,082,337,988,891`** | `41.2255%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,504`) | `110,000,001,001,230` | `110,000,001,003,504` | **`110,000,001,003,504`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `29,856,633,830,673,412,899,609` | `29,824,586,166,249,144,345,981` | **`29,829,021,590,010,750,415,176`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 615)` (raw `65.3946921`, `+0.0008479` b) | `65.39688` | `65.39532` | **`65.39554`** | `-0.00134` b vs `R8` |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `64.0482451`, `+0.0008549` b) | `64.04910` | `64.04910` | **`64.04910`** | `0.00000` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39199` | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `109.44598` | `109.44442` | **`109.44464`** | **`-0.00134` b vs `R8`** |

Head-to-head deltas (exact board values verified): **`-0.05432` b** vs top external rival `6168f867` (`109.49896`), **`-0.00134` b** vs live `R8` `701579ef` (`109.44598`), **`-0.21926` b** vs accepted `21008caa` (`109.66390`), `+0.00998` b vs prior `3cd8603e` (`109.43466`), `+0.03639` b vs invalidated live `R9` `bf8762c4` (`109.40825`), `+0.00022` b vs prior `R10` (`109.44442`).

### 8.2 Exact Zero-Fragmentation `TwoEndedArena`, `SLAB_D` & Itemized `CODE_REGS` Proof

- **Stage C peak (`POOL_CAP`):** `4 * B_N1 = 19,073,487,691,774,427,136` B.
- **Stage D recursion peak (`jm = 54`, zero-drop, incl. explicit `1D ok` `18*BM_{j-1}` transition on `hi` and 1D `M1r2_t = 4*BM` on `hi` for `j <= 48`):** Both `std` and `sb` modes peak at **`16,995,652,097,808,531,456` B (`89.1062%` of `POOL_CAP`, `165,666,810` LIFO events; `+2,077,835,593,965,895,680` B headroom)**. Verified by two live `TwoEndedArena` walks plus exact DP equivalence.
- **4-row CRT outer loop peak (`out_M_coeff` strictly on `hi`):** `push_lo("out_M_ntt", 32*BM_54)`, `push_hi("out_M_coeff", 8*BM_54)`, `pop_hi("out_M_coeff")` (after forward NTT), `push_hi("out_in", 4*BM_54)`, `push_hi("out_acc", 8*BM_54)`, `push_hi("out_row", 4*BM_54)` -> **`OUT_PK = 16,454,272,873,528,295,424` B (`86.2678%` of `POOL_CAP`)**. Counterfactual pinning `out_M_coeff` on `lo` (`pin_out_M_lo = True`) yields `17,607,194,378,135,142,400` B (`92.3124%` of `POOL_CAP`, `+8*BM_54`).
- **No-drop `j_max = 55` OOM proof:** `2*B_N1 + 26*BM_55 + 41*BM_54 > POOL_CAP` (asserted in Appendix A).
- **Static slab (`SLAB_D = 2^49 = 562,949,953,421,312` B):** `subtree_pk = sum_{j=8..31} 30*32*M_j + 18*32*M_31 + 2^31 = 1,342,177,218,560` B (`SUB_COEF = 30`, incl. `18*BM_31` `1D ok` transition and `25*BM <= 30*BM` peak during 1D `M1r2_t`), `tile_2d = 2,199,023,255,552` B, `tile_c = 55,044,300,865,536` B, `tables_b = 449,288,553,280` B (incl. `W_{2^31}^{k_r}` half-table w/ sign negation `2^30 * 32 = 34,359,738,368` B and `(k_3, k_43, k_257)` `F_{p^2}` table `3 * 43 * 257 * 64 = 2,121,792` B) -> **`slab_used = 59,034,789,892,928` B (`10.49%` of `SLAB_D`)**.
- **Itemized `CODE_REGS = 2^21 = 2,097,152` B (incl. all 4 straight-line `j = 0` / `zu` kernels and straight-line Fermat `P - 2`):**
  `387` regs + `49` `V_inv` + `146` `L(W)` literals + `42` `Rader-43` consts + `256` `Rader-257` consts + `511` `L(W)` ops + `2,467` `r3-ob64` + `1,600` `ob128` + `3,200` `ob128m` + **`1,473` `ob128_j0` + `1,345` `ob128_zuj0` + `641` `ob64_j0` + `577` `ob64_zuj0` + `330` straight-line Fermat `P - 2`** + `7,447` `O_2` `full_z` + `2,037` `Rader-43` bodies + `14,470` `Rader-257` bodies + `3,207` `_op_c2/_op_u2` bodies + `4,096` dispatch/ctrl = **`44,281` words = `1,416,992` B (`67.57%` of `CODE_REGS`)**; even `2x`-inlining `Rader-257` uses **`1,880,032` B (`89.65%` of `CODE_REGS`)**.
- **Total footprint:** `19,073,487,691,774,427,136 + 2^49 + 2^21 = 19,074,050,641,729,945,600` B (`log2 = 64.0482451 < 64.04910`, `+0.0008549` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p = 3.2944e-33 < 2^-107`); (4) `E_coin`: Stage A rejection draw succeeds within `64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). By union bound (asserted in 80-digit `Decimal` in Appendix A):
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 19` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^25 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 19` polynomial of degree `5^25`. Replay-bound, organizer-executable small-degree Pallas calibrations (`experiments/exp_r19_probe.py`, `t_idx < 64`) and the 8-bit symmetric-pair parity smoke test cannot rule out subtle algebraic bias at degree `5^25`. After `delta_norm = 0.001`, if true mean QR-root rate fell below `0.49594` (a `0.81%` deficit below `0.5`), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Moller pure-matrix Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, including any crossing quotient `deg(q_last) >= 2` so `deg(r0_top) <= 2*M - 1`, `deg(r0) <= 3*M + 1`, `deg(r1) <= 3*M`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^25`. Replay-bound, organizer-executable Pallas calibrations (`t_idx < 32`) cannot rule out correlated structure at degree `5^25`. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`). All `j = 49..54` `2D_fp` levels use intrinsic `min(B, 1024) = min(n2, 1024) = 1024` regardless of `cnt`.
- **Limitations & sensitivity:** Toy-degree `_hgcd3_h` (`deg = 60, 124`) and pinned `_hgcd3_moller` (`j = 8, 9`) checks (`min >= 2` across all 5 batch groups) verify dataflow simultaneity only; full-scale `j = 8..54` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`, `tw_disc = 0`) yields: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 12,575,109,364,230,146,054,811` (raw `109.45632`, margined **`109.45802`**, **`-0.04094` b** vs `6168f867` `109.49896`, `+0.02336` b vs `3cd8603e` `109.43466`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 12,896,557,370,849,749,975,539` (raw `109.47164`, margined **`109.47334`**, **`-0.02562` b** vs `6168f867` `109.49896`, `+0.03868` b vs `3cd8603e` `109.43466`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + Inductive Moller3 + 4-Row CRT + `2row_top` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, `_meter_slice_loop`, independent `_K7_SPILL_OPS = (1+1)+(1+1)`, `j=0`/`zu` trivial-twiddle kernels (`ob64: 641/577`, `ob128: 1473/1345`), `tw_disc = 0` for `cnt = 1`, `ODD_C = (5.7, 27.0, 33.0)`, `GT 89/96` end-to-end `V^H D V`, `Rader-257` (`7,414/7,418`, `F_{p^2}` `16,678/16,553 <= 514*33`), `Rader-43` (`1,077/1,104 <= 1,161`), `DFT_3`, `W_{2^33}` (`j = 41`, `j = 48` `full_z=True` + metered `G0_48` twist `514`, and explicit `k_43 != 0` `F_{p^2}` `_o2c_k43`/`_o2u_k43` with itemized `3*43*257` table, `sc_eff`, ground-truth `_W31_gt` root assertion, and fused `G0_48` `g48` stepping `1,542` muls), `2D_fp` `X^M - {1, -1, i, -i}` bit-exact, `_OpC` metering of all 18 linear budgets + `Q_MID_PEEL_COEF = 124` + `Q_MID_PEEL_INV = 1,905` (`inv_mod = 381` + `4` loads, worst-case `midQ(3M+1, 3M) + qmul(M)` + unfused NTT-domain `q_hat` update for 1D Real, 1D Herm `4m/3m` incl. `j = 48` `O_2`, and `2D_fp` `r`-outer verified bit-exact incl. `deg(R1q) = M, deg(Ro) = 2M - 1`, across `M = 32..512` and analytically for `j = 8..54`, base-case `j = 7` `98,208 <= 196,608`) + `_coeff_divmod_deg1_op`/`_coeff_qr1_op` + `a[4*M]` fold + `_unwrap_crt3_3coeff` (`59` ops) + `RO_FOLD4_COEF = 48` + `FOLD4_EX_COEF = 4`, pinned `M_info[j]` `_hgcd3_moller` (`d = 0..3` on `n_in in {k, 2*k, 2^j - 1, 2^j, 4*M_j}`, symbolic outer `j = 54` bound `max_nin_at[j] <= 2^j <= 4*M_j`, integer-degree `(Rm, d0, d1)` + non-vacuous unit tests for base-exit, post-midQ early-return, post-midQ, and recursive depth-1 `aborts_pre_crt3`) + `2row_top` FIRST + top-down 4-row CRT chunk overwrite (`j = 8, 9`) + `hgcd3` batch-width check, `TwoEndedArena` (`1D ok` `18*BM_{j-1}`, 1D `M1r2_t = 4*BM`, `out_M_coeff` strictly on `hi`, `OUT_PK = 86.2678%`, `OUT_LO_CF = 92.3124%`, `jm = 55` OOM, `SLAB_USED = 10.49%` incl. `W_{2^31}^{k_r}` half-table and `3*43*257` `F_{p^2}` table), itemized `CODE_REGS` incl. straight-line Fermat `P - 2` (`67.57%` shared, `89.65%` `2x`-inlined), `_CONSTANTS_SHA256` pin, `F-COST-LOADS(19) = 146` `200/200` parity vs `verifier/poseidon.py:digest(..., 19)`, deterministic `ABORT` guard, exact `UP_MARGIN` `cnt1` bounds, and unconditional `claim.json` sync assert.

```python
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
R = 19
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 365, 146
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 54, 31
DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1 = 55, 55, 55, 55
SLAB_BITS, V_C2N, VCNT = 49, 55, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "65.39554", "64.04910", "109.44464"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 615 and D_DEG == 298023223876953125 and M_DEG == 149011611938476562
assert L_OPS == 365 and L_LOADS == 5 * R + 51 == 146 and B_PER_PT == 1088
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

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt + Inductive Moller3 + 4-row CRT outer loop Ledger
def _meter_slice_loop(cnt, is_k7=False):
    op = _OpC()
    op.ctrl += 1
    for _ in range(cnt // 8):
        op.ctrl += 3
        op.ctrl += 8
        if is_k7:
            op.ctrl += 8 * 4  # 2 ptr-step + 2 tw-bank/spill-select ops on full 256-reg file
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

# Independent spill-model guard for k=7 (2 ptr-step + 2 tw-bank/spill-select ops per slice)
_K7_SPILL_OPS = (1 + 1) + (1 + 1)
assert K7_SLICE_EXTRA == _K7_SPILL_OPS
for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 11564824 and N1 == 149011622591987712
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
        _sr = _rand_mod.Random(8996 + a2 + lo)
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

def geo_ext_gt89_96(K_in, h_pos, is_gr=False):
    a2 = 24 if is_gr else 23
    k_io, Q_tot, m_num = 5, 96, 89
    splits = (6, 6) if is_gr else (5, 6)
    n_two, n_one, max_u, unit, Lx = _gt_sparsity_check(K_in, a2, k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a2 and h_pos % VCNT == 0
    assert max_u == 45 and 96 + 31 + 2 + 1 + 2 * max_u + 8 == 228 <= 256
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
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_gt89_96(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_gt89_96(2 * K_COS, H_HALF, True)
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
N_BIT0, N_BIT1 = 122, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Stage D linear budgets (all 18 + Q_MID_PEEL_COEF + RO_FOLD4_COEF + FOLD4_EX_COEF metered in Check #4e!)
Q_MID_PEEL_COEF = 124
Q_MID_PEEL_INV = 5 * 381  # exact 1 midQ + 4 peels * 381 MULs/inv_mod (conservative vs _pow_ops(P-2)=330)
T1_LIN_R, T1_LIN_H, T1_LIN_2D = 108, 150, 164
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 164
OUT_LIN_R, OUT_LIN_H, OUT_LIN_2D = 120, 162, 184
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D = 152, 212, 232
TOP2_LIN_R, TOP2_LIN_H, TOP2_LIN_2D = 72, 100, 112
RO_FOLD4_COEF = 48
FOLD4_EX_COEF = 4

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
            m2_r2 = (4 * c0 + 4 * c1) if not ok else 4 * c1
            # Pure-matrix inductive Moller HGCD (returns Ro only; zero Apply 2; Q_MID_PEEL_COEF covers mid Q + <=4 deg-1 peels)
            t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if j <= 32 else T1_LIN_H) * M
            t2 = m2_r2 + 4 * (c0 + c1) + (T2_LIN_R if j <= 32 else T2_LIN_H) * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + Q_MID_PEEL_COEF * M + Q_MID_PEEL_INV
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base, force_kmax)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0 and M == n2 * B
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok
            m1_r1 = 4 * (f0 + f1 + f2)
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + Q_MID_PEEL_COEF * M + Q_MID_PEEL_INV
    deg, rd, n_win, n_ch_tot, min_hd = M_DEG, 0, 0, 0, 10**30
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2 = cc[j]
        f3, i3 = f2, i2
        L_lo = deg - 2 * k
        t2lin = TOP2_LIN_2D if mode == "2D_fp" else (TOP2_LIN_R if j <= 32 else TOP2_LIN_H)
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + k - 1) // k
            n_ch_tot += n_ch
            for _ci in range(n_ch):
                ch_len = min(k, L_lo - _ci * k)
                assert (k + ch_len - 1) <= cap, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len - 1} > {cap}"
                min_hd = min(min_hd, cap - (k + ch_len - 1))
            lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            # 2row_top FIRST (mod X^{2M}-1 reusing out_M_ntt rows 0,1) + top-down 4-row CRT chunks ci=n_ch-1..0
            rd += (RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3) + FOLD4_EX_COEF * M
                   + 2 * (f0 + f1) + 2 * (i0 + i1) + t2lin * M
                   + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + lin_o * M))
        else:
            rd += RO_FOLD4_COEF * M + 4 * (f0 + f1) + 2 * (f0 + f1) + 2 * (i0 + i1) + t2lin * M
        deg -= (k - 1); n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win, deg, n_ch_tot, min_hd

ROW_D, node_D, M_info, n_win, rem_deg, n_ch_tot, outer_min_hd = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7, _, _, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)
ROW_D_CNT1_K6, _, _, _, _, _, _ = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)
assert n_win == 77 and rem_deg == 249 <= 256 and n_ch_tot == 198 and outer_min_hd == 5
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert M_info[49] == (140737488355328, "2D_fp", (1 << 30, 1 << 17)) and M_info[54] == (4503599627370496, "2D_fp", (1 << 30, 1 << 22))
_c33_0, _c33_1, _ = row_costs_d_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_d_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_d_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == 54721927192706 > _c41_1 == 51145586511937 > _c41_0 == 50593683214401
assert _c48_2 == 9385638052727232 > _c48_1 == 8924311432801094 > _c48_0 == 8853115907418950

# Explicit sizing bounds for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G (F-COST-04)
INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
assert 2 * LX_X * 60 + 49 * (UNIT_G + UNIT_X) + 3000 + (15 * 10**10) < ROW_SETUP_ONLINE
ROW_E = 10**14
assert 512 * (254 * 3 * 64 * 64 + 20000) * 64 < ROW_E
ROW_F = 10**13
assert (1 << 31) * B_PER_PT == 2336462209024 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003504
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 8939620412905505776 and INNER_H_TOT == 8713077773035407328
assert GEO_EXT == 27385396593283020998 and X_CONV == 28274304714521145734
assert ROW_B == 208123128885858566470 and ROW_C == 17323731868042552856311 and ROW_D == 12297166473082337988891
assert ROW_D_CNT1_K7 == 12575109364230146054811 and ROW_D_CNT1_K6 == 12896557370849749975539
assert N_MAX == 29829021590010750415176
assert _pow_ops(P - 2) == 330 < 381  # conservative 381 MULs/inv_mod in _meter_deg1_step
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# MAJOR M-1 receipt: _OpC-metered j=0 trivial-twiddle (k=1..7, ob64/ob128) + disjoint zu layer-0 + DP audit (tw_disc=0 when cnt=1)
_tw_save = {}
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
    _tw_save[_kp] = (_opf.tot() + 2 * _Np, _ops_.tot() + 2 * _Np, _ozp.tot() + 2 * _Np)
assert _tw_save[6] == (704, 641, 577) and _tw_save[7] == (1600, 1473, 1345)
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
assert FOOTPRINT == 19074050641729945600
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
UP_MARGIN = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert (t_cnt1_k7 + m_raw - Decimal(20) + UP_MARGIN) < Decimal("109.49896")
assert (t_cnt1_k6 + m_raw - Decimal(20) + UP_MARGIN) < Decimal("109.49896")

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
assert _cl_root["rounds"] == R and _cl_root["target_profile"] == "poseidon-orchard-r19-prefix-v1"
assert _cl_root["attack_class"] == "ordinary-collision" and _cl_root["lane"] == "exploratory" and _cl_root["submission_state"] == "ready"
assert _cl["time_unit"] == "target-compressions" and _cl["preprocessing_log2"] == 20 and _cl["nonuniform_advice_log2_bytes"] == 0
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-107) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D 1D ok 18*BM_{j-1}, out_M_ntt=32*BM_54 on lo, out_M_coeff=8*BM_54 strictly on hi, jm=55 OOM)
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
    return (9 <= j <= 48 and j in M_info and (j - 1) in M_info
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
        if j <= 48:
            own_live = (ar.lo_b + ar.hi_b) - frame_base
            assert own_live % BM == 0
            max_1d_frame[0] = max(max_1d_frame[0], own_live // BM)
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
        if pin_out_M_lo:
            ar.push_lo("out_M_coeff", 8 * BM_T); ar.push_hi("out_M_ntt", 32 * BM_T)
            ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_row", 4 * BM_T)
            out_pk = ar.lo_b + ar.hi_b
            ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_M_ntt"); ar.pop_lo("out_M_coeff")
        else:
            ar.push_lo("out_M_ntt", 32 * BM_T); ar.push_hi("out_M_coeff", 8 * BM_T)
            opk1 = ar.lo_b + ar.hi_b
            ar.pop_hi("out_M_coeff")  # freed after 4-row fwd NTT, BEFORE out_in/out_acc/out_row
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
    ok_1d = _is_ok_1d(j)
    pk_c, ev_c = _arena_dp(j - 1, jbase, drf0, drf1, dro0, dro1, sb_mode)
    hi1 = 4 * BM + s0 + s1 + 6 * BM
    t1_tmp = (4 * BM if not kr0 else 0) + ((8 * BM + 4 * BM) if j >= 49 else 4 * BM) + 3 * BM
    m2r = (8 * BM if j >= 49 else 4 * BM) if (sb_mode or kr0) else 0
    ok_pk = (18 * 32 * M_of[j - 1]) if ok_1d else 0
    pk = max(pk_c, ok_pk, hi1 + t1_tmp, hi1 + pk_c, 4 * BM + m2r + hi1 - 6 * BM + 10 * BM + ((8 * BM if j >= 49 else 4 * BM) if (sb_mode and not kr0) else 0))
    own_ev = 2 * (ok_1d + 1 + (s0 > 0) + (s1 > 0) + 1 + (not kr0) + (2 if j >= 49 else 1) + 1 + 1 + (m2r > 0) + 1 + (sb_mode and not kr0))
    return pk, 2 * ev_c + own_ev

_pk_hi, _ev_hi, OUT_PK, _ = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, True, POOL_CAP, False)
_dp_hi = _arena_dp(J_MAX, 47, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
assert (_pk_hi - 2 * B_N1, _ev_hi - 10) == (max(_dp_hi[0], OUT_PK - 2 * B_N1), _dp_hi[1])
_base_48 = 2 * B_N1 + sum((4 + 2 * (8 if j >= 49 else 4) + 6) * 32 * M_of[j] for j in range(48, J_MAX + 1))
_pk_lo, _ev_lo, _, SUB_COEF = run_live_arena(47, J_BASE, _base_48, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, False, POOL_CAP, False)
assert (_pk_lo - _base_48, _ev_lo) == _arena_dp(47, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_std_rel, _dp_std_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False)
_dp_sb_rel, _dp_sb_ev = _arena_dp(J_MAX, J_BASE, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, True)
D_PEAK, D_EV = 2 * B_N1 + _dp_std_rel, _dp_std_ev + 14
D_SB_PEAK, D_SB_EV = 2 * B_N1 + _dp_sb_rel, _dp_sb_ev + 14
assert D_PEAK == _pk_lo == 16995652097808531456 and D_SB_PEAK == D_PEAK and D_SB_EV == D_EV
assert OUT_PK == 2 * B_N1 + 48 * 32 * M_of[J_MAX] == 16454272873528295424 < D_PEAK < POOL_CAP
_, _, _out_pk_lo_cf, _ = run_live_arena(J_MAX, 47, 2 * B_N1, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, False, True, 1 << 70, True)
assert _out_pk_lo_cf == 2 * B_N1 + 56 * 32 * M_of[J_MAX] == 17607194378135142400 == OUT_PK + 8 * 32 * M_of[J_MAX]
_BM55 = 32 * ((1 << 30) * (1 << 23))
assert 2 * B_N1 + 26 * _BM55 + 41 * 32 * M_of[54] > POOL_CAP
assert SUB_COEF == 30
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 18 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..48 table)
tables_b = (M_ACT_X + M_ACT_G + H_SUB + K_COS + (1 << 30) + K3_43_257_WORDS) * 32  # W_{2^31}^{k_r} half-table (negation, 34,359,738,368 B) + (k_3, k_43, k_257) F_{p^2} table (2,121,792 B)
slab_used = subtree_pk + tile_2d + tile_c + tables_b
assert K3_43_257_WORDS * 32 == 2121792 and subtree_pk == 1342177218560 and slab_used == 59034789892928 < SLAB_D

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

# 6. Kernel Check #2: Fused ob128m (3,200 ops, 193 regs) & metered 1-temp ob128 (k=7, 1,600 ops, 256 regs)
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

# 8. Kernel Check #4: Metered DFT_3 (16/18), Rader-257 (_meter_slice_loop(128)=181; 7,414/7,418 real, 16,678/16,553 F_{p^2} <= 514*33)
_INV2 = (P + 1) // 2; _INV4 = inv_mod(4); _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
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

# 9. Kernel Check #4b: Metered Rader-43 (_meter_slice_loop(43)=72, 1,077/1,104 <= 1,161) + DFT-11051 boundary check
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
assert 257 * _op43f.tot() <= 11051 * ODD_C[43] and 257 * _op43i.tot() <= 11051 * ODD_C[43]
assert _r257_f2.tot() + 21 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + 21 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
assert fp2_pow((_W3, 0), P) == (_W3, 0)
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
_ck43p, _sk43np = _gt21_pre(ck43), _gt21_pre(sk43_neg)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre(sk_inv_ker)
_op_11k = _OpC(); _v11k = [_rng43.randrange(P) for _ in range(43 * 257)]
_h43_dc = [0] * 257; _h43_c = [[(0, 0)] * 257 for _ in range(M43)]
for _n2 in range(257):
    _fib = [_v11k[(257 * _n1 + 43 * _n2) % 11051] for _n1 in range(43)]
    _u = [(_fib[pow(g43_inv, j, q43)] + _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _v = [(_fib[pow(g43_inv, j, q43)] - _fib[pow(g43_inv, j + M43, q43)]) % P for j in range(M43)]
    _cv = _gt21_conv(_u, _ck43p, _op_11k)
    _sv = _gt21_conv([_v[j] if j % 2 == 0 else (-_v[j]) % P for j in range(M43)], _sk43np, _op_11k)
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
    _sr = _gt21_conv(_rr, _ck43ip, _op_11k)
    _si = _gt21_conv([_ii[i] if i % 2 == 0 else (-_ii[i]) % P for i in range(M43)], _sk43ip, _op_11k)
    _a0i = (_a0 * inv43) % P
    _v11k_rec[(43 * _n2) % 11051] = ((_a0 + 2 * sum(_rr)) * inv43) % P
    for j in range(M43):
        _sb = (BETA * (_si[j] if j % 2 == 0 else (-_si[j]) % P)) % P; _ts = (_a0i + _sr[j]) % P
        _v11k_rec[(257 * pow(g43_inv, j, q43) + 43 * _n2) % 11051] = (_ts - _sb) % P
        _v11k_rec[(257 * pow(g43_inv, j + M43, q43) + 43 * _n2) % 11051] = (_ts + _sb) % P
assert _v11k_rec == _v11k

# 10. Kernel Check #4c: W_{2^33} C41 (j=41) & C48 (j=48), alpha_3=(0,C41/C48)^3, O_2 combine/uncombine (full_z=True +258), metered G0_48 twist (1.0*M)
I4 = prim_root_fp(4); _NEG_I4 = (-I4) % P; assert (I4 * I4) % P == P - 1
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
def o2_combine_slice(fe_h, fo_h, sc, z_pows, full_z=False):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + (514 if full_z else 256)
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 129
    return out, op
def o2_uncombine_slice(cb, sc_inv, z_inv_pows, full_z=False):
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
# Meter real G0_48 twist (1 mul per coeff across 514-word pair = 1.0 * M)
_op_g48_tw = _OpC(); _g48_s = 1
for _idx in range(514): _ = _op_g48_tw.m(_fa[_idx], _g48_s); _g48_s = (_g48_s * G0_48) % P
assert _op_g48_tw.tot() == 514
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
assert _opc_fz.tot() == 3722 == _opc.tot() + 258 <= 8 * 514
assert _opu_fz.tot() == 3725 == _opu.tot() + 258 <= 8 * 514
assert _opc_fz.tot() + _op_g48_tw.tot() == 4236 <= 9 * 514 and _opu_fz.tot() + _op_g48_tw.tot() == 4239 <= 9 * 514
# Actual j=48 k_43 != 0 complex F_{p^2} o2_combine/uncombine on (k_3, k_43, k_257) table (33,153 F_{p^2} = 2,121,792 B),
# sc_eff = C48 * W_{2^31}^{k_r} (+2 ops/slice), ground-truth root assertion (kills M10), & fused G0_48 twist w/ g48 stepping (+1,542 muls).
_Z43_c = prim_root_fp2(43); _WKR_c = pow(W32, 2, P); _W31_gt = pow(W32, 2, P); _kr48 = 5
assert pow(_W31_gt, 1 << 30, P) == P - 1 and pow(_W31_gt, 1 << 31, P) == 1
_zb48 = fp2_mul(fp2_pow(_Z43_c, 7), (pow(_WKR_c, _kr48, P), 0))
assert fp2_pow(_zb48, 43) == (pow(_W31_gt, _kr48 * 43, P), 0)
assert fp2_pow(_zb48, 1 << 31) == fp2_pow(_Z43_c, (7 * (1 << 31)) % 43)
_t3_43_257_sz = 3 * 43 * 257; assert _t3_43_257_sz == 33153 and _t3_43_257_sz * 64 == K3_43_257_WORDS * 32
_t3_43_257_sample = {(k3, k43, k257): fp2_mul(fp2_mul(fp2_pow((_W3, 0), k3), fp2_pow(_Z43_c, k43)), fp2_pow(Z257, k257)) for k3 in (0, 2) for k43 in (7,) for k257 in range(257)}
_wkr_48 = pow(_WKR_c, _kr48, P)
_zp48 = [fp2_mul((_wkr_48, 0), _t3_43_257_sample[(0, 7, k)]) for k in range(257)]
assert _zp48[0] == fp2_mul(fp2_pow(_Z43_c, 7), (pow(_W31_gt, _kr48, P), 0))
_zi48 = [fp2_mul(fp2_pow(_zb48, P * P - 2), fp2_pow(Z257, (257 - k) % 257)) for k in range(257)]
_a48 = (0, C48); _a48sq = ((BETA * C48 * C48) % P, 0); assert _a48sq == (G0_48, 0)
def _fp2_m3_c(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
def _peval2_c(poly, x):
    acc = (0, 0)
    for cc in reversed(poly): acc = fp2_add(fp2_mul(acc, x), cc)
    return acc
def _o2c_k43(fe, fo, sc, wkr_val, zp_tbl):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 1; sc_eff = op.m(sc, wkr_val)  # sc_eff = C48 * W_{2^31}^{k_r}
    op.ld += 1028 + 514
    out_p, out_m = [(0, 0)] * 257, [(0, 0)] * 257
    for k in range(257):
        a, b = fe[k]; c, d = fo[k]; cs, ds = op.m(c, sc_eff), op.m(d, sc_eff)
        zr, zi = zp_tbl[k]; er, ei = _fp2_m3_c((cs, ds), (op.m(BETA, zi), zr), op)
        out_p[k] = (op.a(a, er), op.a(b, ei)); out_m[k] = (op.s(a, er), op.s(b, ei))
    op.st += 1028; op.ctrl += 257
    return out_p, out_m, op
def _o2u_k43(cp, cm, sci, wkri_val, zi_tbl):
    i5 = inv_mod(BETA); op = _OpC(); op.lc("sc_inv"); op.lc("1/5"); op.lc("BETA"); op.ld += 1; sci_eff = op.m(sci, wkri_val)
    op.ld += 1028 + 514
    fe, fo = [(0, 0)] * 257, [(0, 0)] * 257
    for k in range(257):
        rp, ip = cp[k]; rm, im = cm[k]
        fe[k] = (op.a(rp, rm), op.a(ip, im)); er, ei = op.s(rp, rm), op.s(ip, im)
        tr, ti = _fp2_m3_c((er, ei), (zi_tbl[k][1], op.m(i5, zi_tbl[k][0])), op)
        fo[k] = (op.m(tr, sci_eff), op.m(ti, sci_eff))
    op.st += 1028; op.ctrl += 257
    return fe, fo, op
_fa48 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(514)]
_fb48 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(514)]
_ztbl48 = [_t3_43_257_sample[(0, 7, k)] for k in range(257)]
_zitbl48 = [fp2_mul(fp2_pow(fp2_pow(_Z43_c, 7), P * P - 2), fp2_pow(Z257, (257 - k) % 257)) for k in range(257)]
_r2k48 = [fp2_mul(_a48sq, fp2_mul(_zp48[k], _zp48[k])) for k in range(257)]
_cpa48, _cma48, _opc48 = _o2c_k43([_peval2_c(_fa48[0::2], x) for x in _r2k48], [_peval2_c(_fa48[1::2], x) for x in _r2k48], C48, _wkr_48, _ztbl48)
_cpb48, _cmb48, _ = _o2c_k43([_peval2_c(_fb48[0::2], x) for x in _r2k48], [_peval2_c(_fb48[1::2], x) for x in _r2k48], C48, _wkr_48, _ztbl48)
_fer48, _for48, _opu48 = _o2u_k43([fp2_mul(_cpa48[k], _cpb48[k]) for k in range(257)], [fp2_mul(_cma48[k], _cmb48[k]) for k in range(257)], inv_mod(C48), inv_mod(_wkr_48), _zitbl48)
_fac48 = fp2_pow(fp2_mul(_a48, _zb48), 514); _fc48 = [(0, 0)] * 514
for _ii in range(514):
    for _jj in range(514):
        _ix = _ii + _jj; _pr = fp2_mul(_fa48[_ii], _fb48[_jj])
        if _ix >= 514: _fc48[_ix - 514] = fp2_add(_fc48[_ix - 514], fp2_mul(_pr, _fac48))
        else: _fc48[_ix] = fp2_add(_fc48[_ix], _pr)
assert _fer48 == [((2 * x[0]) % P, (2 * x[1]) % P) for x in (_peval2_c(_fc48[0::2], y) for y in _r2k48)]
assert _for48 == [((2 * x[0]) % P, (2 * x[1]) % P) for x in (_peval2_c(_fc48[1::2], y) for y in _r2k48)]
# Meter fused G0_48 twist w/ g48 stepping across 514 F_{p^2} elements (step + 2 real muls per coeff = 1,542 muls)
_op_g48_step = _OpC(); _g48_fs = 1
for _idx in range(514):
    _ = (_op_g48_step.m(_fa48[_idx][0], _g48_fs), _op_g48_step.m(_fa48[_idx][1], _g48_fs))
    _g48_fs = _op_g48_step.m(_g48_fs, G0_48)
assert _op_g48_step.tot() == 1542
assert _opc48.tot() == 6943 <= 8 * 1028 and _opc48.tot() + _op_g48_step.tot() == 8485 <= 9 * 1028
assert _opu48.tot() == 6944 <= 8 * 1028 and _opu48.tot() + _op_g48_step.tot() == 8486 <= 9 * 1028
# Verify k_3 = 2, k_43 = 7 entry in (k_3, k_43, k_257) table matches explicit product
assert _t3_43_257_sample[(2, 7, 13)] == fp2_mul(fp2_mul(fp2_pow((_W3, 0), 2), fp2_pow(_Z43_c, 7)), fp2_pow(Z257, 13))

# 11. Kernel Check #4d: Pure F_p 2D_fp X^M - gamma (gamma in {1, -1, I4, -I4}) bit-exact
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
_r2d = _rand_mod.Random(1949)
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

# 11b. Kernel Check #4e: _OpC metering of ALL 18 linear budgets + Q_MID_PEEL_COEF + RO_FOLD4_COEF + FOLD4_EX_COEF (NO dummy _OpC!)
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
def _fold4to3_lin(p, op, Mlen, i4_val):
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        if k == 0 and len(p) > 4 * Mlen:
            op.ld += 1; a0 = op.a(a0, p[4 * Mlen])  # X^{4M} == 1 folds a[4M] into index 0
        s02 = op.a(a0, a2); s13 = op.a(a1, a3); d02 = op.s(a0, a2); d13 = op.s(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); r2[k] = op.a(d02, op.m(i4_val, d13)); op.st += 3
    return r0, r1, r2
def _unwrap_crt3_3coeff(r0_crt, r1_crt, Mlen, p0_0, p0_1, p1_0, op=None):
    # Exact 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-I4) = X^{3M} - I4*X^{2M} - X^M + I4:
    # recovers r0: X^{3M}, X^{3M+1} and r1: X^{3M} via p_{3M+t} = I4*(y[t] - p_t) mod p (59 ops/node).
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
    da, db = len(r0) - 1, len(r1) - 1; assert da == db + 1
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
def _fold4to2_lin(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s02 = op.a(a0, a2); s13 = op.a(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); op.st += 2
    return r0, r1
def _fold4_lin(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]; t = op.m(i4_val, a1)
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, t); r3[k] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _crt4_inv_lin(r0, r1, r2, r3, op, Mlen, neg_i4_val):
    o = [0] * (4 * Mlen)
    for k in range(Mlen):
        op.ld += 4; s0 = op.a(r0[k], r1[k]); d0 = op.s(r0[k], r1[k]); s1 = op.a(r2[k], r3[k]); d1 = op.s(r2[k], r3[k])
        e1 = op.m(neg_i4_val, d1)
        o[k] = op.a(s0, s1); o[Mlen + k] = op.a(d0, e1); o[2 * Mlen + k] = op.s(s0, s1); o[3 * Mlen + k] = op.s(d0, e1); op.st += 4
    return o
# Meter mid Q step + 4 inductive deg-1 peels against Q_MID_PEEL_COEF
def _ptrim_l(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # conservative Fermat p-2 (381 >= 330)
    c1 = op.m(r0[L], iv); c0 = op.m(op.s(r0[L - 1], op.m(c1, r1[L - 2])), iv)
    prev = 0; out = [0] * (L - 1)
    for i in range(L - 1):
        op.ld += 2; ri = r1[i]
        out[i] = op.s(op.s(r0[i], op.m(c0, ri)), op.m(c1, prev)); op.st += 1; prev = ri
    return (c0, c1), out
def _meter_qmul(Mat, nq, op, right=False):
    c0, c1 = nq; Lm = max(len(Mat[r][c]) for r in (0, 1) for c in (0, 1))
    out = [[None, None], [None, None]]
    for idx in (0, 1):
        if right:
            u = Mat[idx][0] + [0] * (Lm - len(Mat[idx][0])); v = Mat[idx][1] + [0] * (Lm - len(Mat[idx][1])); out[idx][0] = v
        else:
            if idx == 0: out[0] = list(Mat[1])
            u = Mat[0][idx] + [0] * (Lm - len(Mat[0][idx])); v = Mat[1][idx] + [0] * (Lm - len(Mat[1][idx]))
        nu = [0] * (Lm + 1); prev = 0
        for i in range(Lm + 1):
            op.ld += 2; ui = u[i] if i < Lm else 0; vi = v[i] if i < Lm else 0
            nu[i] = op.a(op.a(ui, op.m(c0, vi)), op.m(c1, prev)); op.st += 1; prev = vi
        if right: out[idx][1] = _ptrim_l(nu)
        else: out[1][idx] = _ptrim_l(nu)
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
# Meter TRUE worst-case midQ (deg 3M+1, 3M) + coeff qmul(M) + unfused NTT-domain q_hat update (B-1, zero score hit!)
_qmp_met = {}
for _Mm_q in (32, 64, 86, 128, 256, 512):
    _op_mq = _OpC()
    _mr0q = [_r2d.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_r2d.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq)
    _meter_qmul([[[_r2d.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_mq, False)
    _ou1r, _ou1h4, _ou1h3, _ou2d = _OpC(), _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r)
    _meter_qhat_1d_herm(_Mm_q, False, _ou1h4)
    _meter_qhat_1d_herm(_Mm_q, True, _ou1h3)
    _meter_qhat_2d_router(_Mm_q, _ou2d)
    assert _op_mq.mul >= 381
    assert _ou1r.tot() >= 26 * _Mm_q and _ou1h4.tot() >= 36 * _Mm_q and _ou1h3.tot() >= 38 * _Mm_q and _ou2d.tot() >= 52 * _Mm_q
    _bud_q = Q_MID_PEEL_COEF * _Mm_q + Q_MID_PEEL_INV
    assert _op_mq.tot() + _ou1r.tot() <= _bud_q
    assert _op_mq.tot() + _ou1h4.tot() <= _bud_q
    assert _op_mq.tot() + _ou1h3.tot() <= _bud_q
    assert _op_mq.tot() + _ou2d.tot() <= _bud_q
    _qmp_met[_Mm_q] = (_op_mq.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot(), _ou2d.tot(), _op_mq.tot() + _ou2d.tot(), _bud_q)
    if _Mm_q == 32: _op_midq = _op_mq
# Analytical bound across ALL j = 8..54 (M_8 .. M_54)
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]
    assert 87 * _Mq + 410 <= Q_MID_PEEL_COEF * _Mq + Q_MID_PEEL_INV
# Verify worst-case base-case j=7 (n_in<=128, <=64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff) fits nd[7]=196,608
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98208 <= node_D[7]
_Mm_r = 32
# Verify explicit a[4*M] fold in _fold4to3_lin against exact polynomial reduction mod (X^M-1)(X^M+1)(X^M-I4)
_p4m1 = [_r2d.randrange(P) for _ in range(4 * _Mm_r + 1)]; _op_f4m1 = _OpC()
_fr0, _fr1, _fr2 = _fold4to3_lin(_p4m1, _op_f4m1, _Mm_r, I4)
for _ri, _rr in enumerate((1, P - 1, I4)):
    _ref_f = [0] * _Mm_r
    for _idx, _cv in enumerate(_p4m1): _ref_f[_idx % _Mm_r] = (_ref_f[_idx % _Mm_r] + _cv * pow(_rr, _idx // _Mm_r, P)) % P
    assert (_fr0, _fr1, _fr2)[_ri] == _ref_f
# Verify _unwrap_crt3_3coeff exact 59 ops/node + coeff-domain deg-1 divmod(3M+1,3M) + Q*R1
_op_uw_r = _OpC()
_unwrap_crt3_3coeff([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 4, _op_uw_r)
assert _op_uw_r.tot() == 59 and _op_uw_r.ld == 19 and _op_uw_r.mul == 14 and _op_uw_r.add == 14 and _op_uw_r.st == 12
_dmqr_met = {}
for _Mdq in (64, 86):
    _r1dq = [_r2d.randrange(P) for _ in range(3 * _Mdq)] + [_r2d.randrange(1, P)]
    _qdq_ref = [_r2d.randrange(P), _r2d.randrange(1, P)]; _remdq_ref = [_r2d.randrange(P) for _ in range(3 * _Mdq)]
    _r0dq = _pmul_p(_qdq_ref, _r1dq)
    for _ii, _vv in enumerate(_remdq_ref): _r0dq[_ii] = (_r0dq[_ii] + _vv) % P
    _R1dq = [[[_r2d.randrange(P) for _ in range(_Mdq)] for _ in range(2)] for _ in range(2)]
    _op_dq = _OpC()
    _qdq_got, _remdq_got = _coeff_divmod_deg1_op(_r0dq, _r1dq, _op_dq)
    _R1dq_got = _coeff_qr1_op(_R1dq, _qdq_got, _op_dq)
    assert _qdq_got == _qdq_ref and _remdq_got == _remdq_ref
    for _cc in range(2):
        _pq = _pmul_p([(-_qdq_ref[0]) % P, (-_qdq_ref[1]) % P], _R1dq[1][_cc])
        assert _R1dq_got[1][_cc] == [((_R1dq[0][_cc][_ii] if _ii < len(_R1dq[0][_cc]) else 0) + (_pq[_ii] if _ii < len(_pq) else 0)) % P for _ii in range(max(len(_R1dq[0][_cc]), len(_pq)))]
    assert _op_dq.tot() <= 63 * _Mdq and _op_dq.tot() <= Q_MID_PEEL_COEF * _Mdq + Q_MID_PEEL_INV
    _dmqr_met[_Mdq] = (_op_dq.tot(), round(_op_dq.tot() / _Mdq, 3))
# Metered 4-row Ro fold + fold_ex (NO dummy _OpC!)
_Ro_r = [[[_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_op_ro4 = _OpC(); _op_ro4.lc("I4")
_Rof_r4 = [[_fold4_lin(_Ro_r[r][c], _op_ro4, _Mm_r, I4) for c in range(2)] for r in range(2)]
assert _op_ro4.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
_op_fex = _OpC()
for _idx_z in range(2 * _Mm_r, 4 * _Mm_r - 3): _op_fex.st += 1  # zero a_ip[L_lo+2M..deg]
for _idx_z in range(2 * _Mm_r, 4 * _Mm_r - 4): _op_fex.st += 1  # zero b_ip[L_lo+2M..deg-1]
assert _op_fex.tot() == 4 * _Mm_r - 7 <= FOLD4_EX_COEF * _Mm_r
# (a) 1D Real (j <= 32)
_wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r); _w4Mr = prim_root_fp(4 * _Mm_r)
_g0_r4 = (1, pow(_w4Mr, 2, P), _w4Mr, pow(_w4Mr, 3, P))
def _fwd_1dr(poly, g0):
    pp = poly + [0] * (_Mm_r - len(poly))
    return _dft_s([(pp[s] * pow(g0, s, P)) % P for s in range(_Mm_r)], _wMr)
def _inv_1dr(spec, g0, sc):
    return [(v * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s, v in enumerate(_dft_s(spec, _wMri))]
_M1_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_r2d.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)]
_at_r = [_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)]; _bt_r = [_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)]
# Moller t1: fold4to3 (no add_r needed)
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr_m, _bfr_m = _fold4to3_lin(_at_r, _op_rt1, _Mm_r, I4), _fold4to3_lin(_bt_r, _op_rt1, _Mm_r, I4)
for _ri in range(3):
    for k in range(_Mm_r):
        _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(7, 4)); _op_rt1.st += 2
for _pi in range(2):
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(1, 2); c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(c1, c1); d = _op_rt1.s(3, _op_rt1.m(I4, c1)); _ = _op_rt1.a(s, d); _ = _op_rt1.s(s, d); _op_rt1.st += 3
_op_rt1_3 = _OpC(); _op_rt1_3.lc("I4")
_afr3, _bfr3 = _fold3_lin(_a_r, _op_rt1_3, _Mm_r, I4), _fold3_lin(_b_r, _op_rt1_3, _Mm_r, I4); _rt1 = []
for _ri, (_g0, _sc) in enumerate(zip(_g0_r4[:3], (_INV4, _INV4, _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr3[_ri], _g0), _fwd_1dr(_bfr3[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1_3.ld += 6
        _o0[k] = _op_rt1_3.a(_op_rt1_3.m(_me[0][0][k], _ae[k]), _op_rt1_3.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1_3.a(_op_rt1_3.m(_me[1][0][k], _ae[k]), _op_rt1_3.m(_me[1][1][k], _be[k])); _op_rt1_3.st += 2
    _rt1.append((_inv_1dr(_o0, _g0, _sc), _inv_1dr(_o1, _g0, _sc)))
for _pi in range(2):
    r0, r1, r2 = _rt1[0][_pi], _rt1[1][_pi], _rt1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1_3.ld += 3; s = _op_rt1_3.a(r0[k], r1[k]); c1 = _op_rt1_3.s(r0[k], r1[k]); o1 = _op_rt1_3.a(c1, c1)
        d = _op_rt1_3.s(r2[k], _op_rt1_3.m(I4, c1)); o[k] = _op_rt1_3.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1_3.s(s, d); _op_rt1_3.st += 3
    _p0, _p1 = _pmul_p(_M1_r[_pi][0], _a_r), _pmul_p(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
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
assert _op_rt1.tot() + _il_r == 106 * _Mm_r + 1 and _op_rt1.tot() + _il_r + 4 + _op_uw_r.tot() == 3456 == T1_LIN_R * _Mm_r
assert 106 * 64 + 1 + 4 + _op_uw_r.tot() == 6848 <= T1_LIN_R * 64
assert _op_rt2.tot() + _il_r == 80 * _Mm_r <= T2_LIN_R * _Mm_r
assert _op_rt1_3.tot() + _op_rov.tot() == 110 * _Mm_r + 1 <= OUT_LIN_R * _Mm_r
_op_ro4_ch = _OpC(); _op_ro4_ch.lc("I4"); _op_ro4_ch.lc("-I4")
_af_r4, _bf_r4 = _fold4_lin(_a_r, _op_ro4_ch, _Mm_r, I4), _fold4_lin(_b_r, _op_ro4_ch, _Mm_r, I4); _res_r4 = []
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
assert _op_ro4_ch.tot() == 144 * _Mm_r + 2 <= OUT_LIN_4R_R * _Mm_r
# 1D Real 2row_top (reusing _Rof_r4 rows 0, 1 mod X^{2M}-1)
_op_t2r_top = _OpC()
_af_t2, _bf_t2 = _fold4to2_lin(_at_r, _op_t2r_top, _Mm_r), _fold4to2_lin(_bt_r, _op_t2r_top, _Mm_r); _rt2_top = []
for _ri, _g0 in enumerate(_g0_r4[:2]):
    _me = [[_fwd_1dr(_Rof_r4[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af_t2[_ri], _g0), _fwd_1dr(_bf_t2[_ri], _g0); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_t2r_top.ld += 6
        _o0[k] = _op_t2r_top.a(_op_t2r_top.m(_me[0][0][k], _ae[k]), _op_t2r_top.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_t2r_top.a(_op_t2r_top.m(_me[1][0][k], _ae[k]), _op_t2r_top.m(_me[1][1][k], _be[k])); _op_t2r_top.st += 2
    _rt2_top.append((_inv_1dr(_o0, _g0, _INV2), _inv_1dr(_o1, _g0, _INV2)))
for _pi in range(2):
    _o2t = [0] * (2 * _Mm_r)
    for k in range(_Mm_r):
        _op_t2r_top.ld += 2; _o2t[k] = _op_t2r_top.a(_rt2_top[0][_pi][k], _rt2_top[1][_pi][k]); _o2t[_Mm_r + k] = _op_t2r_top.s(_rt2_top[0][_pi][k], _rt2_top[1][_pi][k]); _op_t2r_top.st += 2
    _p0, _p1 = _pmul_p(_Ro_r[_pi][0], _at_r), _pmul_p(_Ro_r[_pi][1], _bt_r)
    _ref2t = [0] * (2 * _Mm_r)
    for idx, val in enumerate(_p0): _ref2t[idx % (2 * _Mm_r)] = (_ref2t[idx % (2 * _Mm_r)] + val) % P
    for idx, val in enumerate(_p1): _ref2t[idx % (2 * _Mm_r)] = (_ref2t[idx % (2 * _Mm_r)] + val) % P
    assert _o2t == _ref2t
_op_t2r_top.ld += 4 * _Mm_r; _op_t2r_top.st += 4 * _Mm_r
assert _op_t2r_top.tot() == 68 * _Mm_r <= TOP2_LIN_R * _Mm_r
# B-1 bit-exact check (1D Real): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
def _padd_b1(u, v): return _ptrim_l([((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))])
def _pmul_b1(u, v): return _ptrim_l(_pmul_p(u, v))
_R1f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_r2d.randrange(P), _r2d.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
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
# (b) 1D Hermitian (j = 33..48, 4-mul & 3-mul)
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
    _fold4to3_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh1, _Mh, I4)
    _fold4to3_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh1, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _oh1_3 = _OpC(); _oh1_3.lc("I4"); _oh1_3.lc("BETA")
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1_3, _Mh, I4)
    _fold3_lin([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh1_3, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1_3.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1_3); _t01 = _mfn((7, 8), (3, 4), _oh1_3); _ = (_oh1_3.a(_t00[0], _t01[0]), _oh1_3.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1_3); _t11 = _mfn((11, 12), (3, 4), _oh1_3); _ = (_oh1_3.a(_t10[0], _t11[0]), _oh1_3.a(_t10[1], _t11[1]))
        _oh1_3.st += 4
    for _ in range(2 * _Mh):
        _oh1_3.ld += 3; _s = _oh1_3.a(1, 2); _c1 = _oh1_3.s(1, 2); _ = _oh1_3.a(_c1, _c1)
        _d = _oh1_3.s(3, _oh1_3.m(I4, _c1)); _ = _oh1_3.a(_s, _d); _ = _oh1_3.s(_s, _d); _oh1_3.st += 3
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
    _oht2 = _OpC(); _oht2.lc("BETA")
    _fold4to2_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oht2, _Mh)
    _fold4to2_lin([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oht2, _Mh)
    for _ in range(2 * (_Mh // 2)):
        _oht2.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oht2); _t01 = _mfn((7, 8), (3, 4), _oht2); _ = (_oht2.a(_t00[0], _t01[0]), _oht2.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oht2); _t11 = _mfn((11, 12), (3, 4), _oht2); _ = (_oht2.a(_t10[0], _t11[0]), _oht2.a(_t10[1], _t11[1]))
        _oht2.st += 4
    for _ in range(2 * _Mh): _oht2.ld += 2; _ = _oht2.a(1, 2); _ = _oht2.s(1, 2); _oht2.st += 2
    _oht2.ld += 4 * _Mh; _oht2.st += 4 * _Mh
    _il_h = 8 * _Mh
    assert _oh1.tot() + _il_h + 4 + _op_uw_r.tot() <= T1_LIN_H * _Mh
    assert _oh2.tot() + _il_h <= T2_LIN_H * _Mh
    assert _oh1_3.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh
    assert _oh4.tot() <= OUT_LIN_4R_H * _Mh
    assert _oht2.tot() <= TOP2_LIN_H * _Mh
    _h_met[_lbl] = ((_oh1.tot() + _il_h + 4 + _op_uw_r.tot()) / _Mh, (_oh2.tot() + _il_h) / _Mh, (_oh1_3.tot() + _oh_ov.tot()) / _Mh, _oh4.tot() / _Mh, _oht2.tot() / _Mh)
# B-1 bit-exact check (1D Herm M=86 r=0/1 & j=48 O_2 k_43=7, k_r=5): unfused NTT-domain q_hat update + 3m/4m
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
for _sgn48 in (1, P - 1):
    for _k48 in (0, 1, 128, 256):
        _xk48 = fp2_mul(((_sgn48 * _a48[0]) % P, (_sgn48 * _a48[1]) % P), _zp48[_k48])
        _qh48 = ((_nq_b1[0] + _nq_b1[1] * _xk48[0]) % P, (_nq_b1[1] * _xk48[1]) % P)
        _fa48_r = [x[0] for x in _fa48]; _fb48_r = [x[0] for x in _fb48]
        _r1q48_r = _padd_b1(_fa48_r, _pmul_b1(_nq_b1, _fb48_r))
        assert fp2_add(_peval_fp2(_fa48_r, _xk48), fp2_mul(_qh48, _peval_fp2(_fb48_r, _xk48))) == _peval_fp2(_r1q48_r, _xk48)
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh, False, _oh_qh4); _meter_qhat_1d_herm(_Mh, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh + 8 and _oh_qh3.tot() == 38 * _Mh + 8
# (c) 2D_fp (j = 49..54, Moller t1 fold4to3 w/ no add_r, net y_r ld+st, 2row_top)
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
_atm = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]; _btm = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_yr1 = _OpC()
_af_m, _bf_m = _fold4to3_lin(_atm, _op_t1, _Mm, _I4m), _fold4to3_lin(_btm, _op_t1, _Mm, _I4m); _t1r = []
for _ri, (_g0, _sc) in enumerate(zip(_g0m[:3], (_INV4, _INV4, _INV2))):
    _me = [[_fwd2m(_M1m[r][c], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af_m[_ri], _g0), _fwd2m(_bf_m[_ri], _g0)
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
    _p0, _p1 = _pmul_p(_M1m[_pi][0], _atm), _pmul_p(_M1m[_pi][1], _btm)
    _ref3 = [0] * (3 * _Mm)
    for _src in (_p0, _p1):
        _buf = list(_src) + [0] * max(0, 3 * _Mm - len(_src))
        for _idx in range(len(_buf) - 1, 3 * _Mm - 1, -1):
            _c = _buf[_idx]
            if _c:
                _buf[_idx - _Mm] = (_buf[_idx - _Mm] + _I4m * _c) % P
                _buf[_idx - 2 * _Mm] = (_buf[_idx - 2 * _Mm] + _c) % P
                _buf[_idx - 3 * _Mm] = (_buf[_idx - 3 * _Mm] - _I4m * _c) % P
        for _idx in range(3 * _Mm): _ref3[_idx] = (_ref3[_idx] + _buf[_idx]) % P
    assert o == _ref3
assert _op_yr1.add + _op_yr1.mul == 12 * _Mm and _op_yr1.ld + _op_yr1.st == 18 * _Mm
_t1_2d_net = _op_t1.tot() + (_op_yr1.ld + _op_yr1.st)
assert _t1_2d_net == 158 * _Mm + 1 and _t1_2d_net + 4 + _op_uw_r.tot() == 5120 <= T1_LIN_2D * _Mm
# out3 2D_fp (for M-2 completeness)
_op_o3 = _OpC(); _op_o3.lc("I4")
_fold3_lin(_am, _op_o3, _Mm, _I4m); _fold3_lin(_bm, _op_o3, _Mm, _I4m)
for _ in range(3 * 2 * _Mm):
    _op_o3.ld += 6; _ = _op_o3.a(_op_o3.m(1, 2), _op_o3.m(3, 4)); _ = _op_o3.a(_op_o3.m(5, 2), _op_o3.m(7, 4)); _op_o3.st += 2
for _ in range(2 * _Mm):
    _op_o3.ld += 3; _s = _op_o3.a(1, 2); _c1 = _op_o3.s(1, 2); _ = _op_o3.a(_c1, _c1); _d = _op_o3.s(3, _op_o3.m(_I4m, _c1)); _ = _op_o3.a(_s, _d); _ = _op_o3.s(_s, _d); _op_o3.st += 3
for _ in range(2 * 3 * _Mm): _op_o3.ld += 2; _ = _op_o3.a(1, 2); _op_o3.st += 1
assert _op_o3.tot() + (_op_yr1.ld + _op_yr1.st) == 170 * _Mm + 1 <= OUT_LIN_2D * _Mm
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
assert _op_yr2.add + _op_yr2.mul == 16 * _Mm and _op_yr2.ld + _op_yr2.st == 24 * _Mm
assert _op_t2.tot() + (_op_yr2.ld + _op_yr2.st) == 144 * _Mm <= T2_LIN_2D * _Mm
# Metered 4-row Ro fold (2D_fp) + 4-row outer chunk + 2row_top (NO dummy _OpC!)
_op_ro4m = _OpC(); _op_ro4m.lc("I4")
_Rofm = [[_fold4_lin(_Rom[r][c], _op_ro4m, _Mm, _I4m) for c in range(2)] for r in range(2)]
assert _op_ro4m.tot() == 44 * _Mm + 1 <= RO_FOLD4_COEF * _Mm
_op_o4 = _OpC(); _op_o4.lc("I4"); _op_o4.lc("-I4"); _op_yr4 = _OpC()
_af4 = _fold4_lin(_am, _op_o4, _Mm, _I4m); _bf4 = _fold4_lin(_bm, _op_o4, _Mm, _I4m); _o4r = []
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
assert _op_o4.tot() + (_op_yr4.ld + _op_yr4.st) == 224 * _Mm + 2 <= OUT_LIN_4R_2D * _Mm
_op_t2d_top = _OpC(); _op_yr_t2d = _OpC()
_af_t2d, _bf_t2d = _fold4to2_lin(_atm, _op_t2d_top, _Mm), _fold4to2_lin(_btm, _op_t2d_top, _Mm); _t2dr = []
for _ri, _g0 in enumerate(_g0m[:2]):
    _me = [[_fwd2m(_Rofm[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_af_t2d[_ri], _g0), _fwd2m(_bf_t2d[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t2d_top.ld += 6
            _o0[rr][tt] = _op_t2d_top.a(_op_t2d_top.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_t2d_top.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_t2d_top.a(_op_t2d_top.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_t2d_top.m(_me[1][1][rr][tt], _be[rr][tt])); _op_t2d_top.st += 2
    _t2dr.append((_inv2m(_o0, _g0, _op_yr_t2d, _INV2), _inv2m(_o1, _g0, _op_yr_t2d, _INV2)))
for _pi in range(2):
    _o2d = [0] * (2 * _Mm)
    for k in range(_Mm):
        _op_t2d_top.ld += 2; _o2d[k] = _op_t2d_top.a(_t2dr[0][_pi][k], _t2dr[1][_pi][k]); _o2d[_Mm + k] = _op_t2d_top.s(_t2dr[0][_pi][k], _t2dr[1][_pi][k]); _op_t2d_top.st += 2
    _p0, _p1 = _pmul_p(_Rom[_pi][0], _atm), _pmul_p(_Rom[_pi][1], _btm)
    _ref2d = [0] * (2 * _Mm)
    for idx, val in enumerate(_p0): _ref2d[idx % (2 * _Mm)] = (_ref2d[idx % (2 * _Mm)] + val) % P
    for idx, val in enumerate(_p1): _ref2d[idx % (2 * _Mm)] = (_ref2d[idx % (2 * _Mm)] + val) % P
    assert _o2d == _ref2d
_op_t2d_top.ld += 4 * _Mm; _op_t2d_top.st += 4 * _Mm
assert _op_yr_t2d.add + _op_yr_t2d.mul == 8 * _Mm and _op_yr_t2d.ld + _op_yr_t2d.st == 12 * _Mm
assert _op_t2d_top.tot() + (_op_yr_t2d.ld + _op_yr_t2d.st) == 108 * _Mm <= TOP2_LIN_2D * _Mm
# B-1 bit-exact check (2D_fp r-outer, n2=8, B=4, M=32): q_hat(r,t) = nq0 + nq1*w_{2B}^t (indep of r) + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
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

# 12. Kernel Check #5: Metered sparse r3 + GT 89/96 V^H D V end-to-end w/ online 7x7 V_inv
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
_rng_gt = _rand_mod.Random(8996)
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
for _a2, _Kin, _step_chk in ((10, 1410, 23), (12, 5640, 89)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 5); _mk = 89; _Mact = _mk * _unit; _nd = 7
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 12 or _Mact % 128 == 0)
    _wL = prim_root_fp(_Lx); _w96 = pow(_wL, _unit, P); _wu = pow(_wL, 96, P); _iu = inv_mod(_unit)
    _V7 = [[pow(_w96, ((_mk + i) * (_mk + q)) % 96, P) for i in range(_nd)] for q in range(_nd)]
    _V7i = _gauss_inv(_V7)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V7[i][k] * _V7i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht)); _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + 96 * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V7i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 96) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 96) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)
    for r in range(0, _Kin, _step_chk):
        assert _yg[r + _Kin - 1] == sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P

# 13. Kernel Check #6 & #7: Step-1 C2N, ABORT guard, constants_sha256, f_D_r19, F-COST-LOADS(19)=146 200/200 parity, B_PER_PT wrapper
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
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_const_payload = json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r19": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "7ae17b592f212a3fc7bc440d53744334374d830daacd73903df6175eb48fb1fb"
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
assert _hom[0] == 0x372bbd630869483fcfd7626b66e661fb5fbb64cebe675474f430286799f8a5cc != 0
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
assert _OS == 0x181180931ca189eb14c6142a02dd0d5246c4d0da38286c1eeaf085358d4767fe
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
_rng_l = _rand_mod.Random(19002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (145, 220, 146) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 146 and len(set(_L_lits)) == 138 and all(x not in (0, 1) for x in _L_lits)
_wop = _OpC(); _wop.ld += 2; _wop.add += 3; _wop.lc("OS/(2*fD)")
_wop.ld += 1; _wop.mul += 3; _wop.st += 1; _wop.mul += 2; _wop.st += 1; _wop.ctrl += 4
assert _wop.tot() == 18 <= 2 * 29 + 8 == 66

# 14. Kernel Check #8: Pinned M_info[j] Moller pure-matrix HGCD (_hgcd3_moller) + 3-coeff CRT3 unwrap + integer-degree (Rm, d0, d1) & d0-d1>1 ABORT + 2row_top + 4-row CRT overwrite + hgcd3 batch-width
def _ptrim_h(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a):
    a = _ptrim_h(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def _padd_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _pmul_h(u, v): return _ptrim_h(_pmul_p(u, v))
def _pdiv_h(a, b):
    a, b = _ptrim_h(a), _ptrim_h(b); db = len(b) - 1; ib = inv_mod(b[-1]); q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1; c = (a[-1] * ib) % P; q[da - db] = c; off = da - db
        for i in range(db + 1): a[off + i] = (a[off + i] - c * b[i]) % P
        a = _ptrim_h(a)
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
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, I4); o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - I4 * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return _ptrim_h(o)
def _mul2_h(a, b, M):
    r0, r1 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1)
    return _ptrim_h([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _mul4_h(a, b, M):
    r0, r1, r2, r3 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, I4), _mulmod_h(a, b, M, _NEG_I4)
    o = [0] * (4 * M)
    for k in range(M):
        s0 = (r0[k] + r1[k]) % P; d0 = (r0[k] - r1[k]) % P; s1 = (r2[k] + r3[k]) % P; d1 = (r2[k] - r3[k]) % P; e1 = (_NEG_I4 * d1) % P
        o[k] = ((s0 + s1) * _INV4) % P; o[M + k] = ((d0 + e1) * _INV4) % P; o[2 * M + k] = ((s0 - s1) * _INV4) % P; o[3 * M + k] = ((d0 - e1) * _INV4) % P
    return _ptrim_h(o)
def _hgcd3_h(a, b, n_in, bo):
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a), _ptrim_h(b), [[[1], [0]], [[0], [1]]]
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
_unwrap_hits = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4M": 0, "r1qM": 0, "max_d": 0, "aborts_dbo2": 0, "aborts_pre_crt3": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0}
def _matvec_mod3_unwrap_3c(R1, a, b, Mr):
    a0, a1 = a[0], (a[1] if len(a) > 1 else 0)
    b0, b1 = b[0], (b[1] if len(b) > 1 else 0)
    r00_0, r00_1 = R1[0][0][0], (R1[0][0][1] if len(R1[0][0]) > 1 else 0)
    r01_0, r01_1 = R1[0][1][0], (R1[0][1][1] if len(R1[0][1]) > 1 else 0)
    r10_0, r11_0 = R1[1][0][0], R1[1][1][0]
    p0_0 = (r00_0 * a0 + r01_0 * b0) % P
    p0_1 = (r00_0 * a1 + r00_1 * a0 + r01_0 * b1 + r01_1 * b0) % P
    p1_0 = (r10_0 * a0 + r11_0 * b0) % P
    r0_crt = _padd_h(_mul3_h(R1[0][0], a, Mr), _mul3_h(R1[0][1], b, Mr))
    r1_crt = _padd_h(_mul3_h(R1[1][0], a, Mr), _mul3_h(R1[1][1], b, Mr))
    r0, r1, c0_0, c0_1, c1_0 = _unwrap_crt3_3coeff(r0_crt, r1_crt, Mr, p0_0, p0_1, p1_0)
    if c0_0: _unwrap_hits["c0_top0"] += 1
    if c0_1: _unwrap_hits["c0_top1"] += 1
    if c1_0: _unwrap_hits["c1_top0"] += 1
    return r0, r1
def _check_pre_crt3_deg(d0_est, d1_est):
    if d1_est >= 0 and d0_est - d1_est > 1:
        _unwrap_hits["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_lvl, depth=0, bo=None):
    da, kt = _pdeg_h(a), n_in // 2
    if depth > _unwrap_hits["max_d"]: _unwrap_hits["max_d"] = depth
    if n_in <= 16 or j_lvl <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a), _ptrim_h(b), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if _pdeg_h(r0) - _pdeg_h(r1) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _pdiv_h(r0, r1)
            if _pdeg_h(q) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if d1_b >= 0 and d0_b - d1_b > 1:
            _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    M = M_info[j_lvl][0]
    assert M == M_info[j_lvl][0] and len(a) <= 4 * M + 1 and len(b) <= 4 * M + 1
    if len(a) == 4 * M + 1: _unwrap_hits["a4M"] += 1
    s1 = max(0, da - kt)
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, depth + 1, bo)
    if R1 == "ABORT": return "ABORT", -1, -1
    if _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1): return "ABORT", -1, -1
    r0, r1 = _matvec_mod3_unwrap_3c(R1, a, b, M)
    assert r0 == _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    assert r1 == _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    assert d0 <= 3 * M + 1 and d1 <= 3 * M
    if bo is not None:
        bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], a, b) if _pdeg_h(x) >= 0))
        bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg_h(x) >= 0))
    if d1 < 0 or d1 <= da - kt:
        if d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1
        return R1, d0, d1
    if d0 - d1 > 1: return "ABORT", -1, -1
    q, rem = _pdiv_h(r0, r1)
    if _pdeg_h(q) > 1: return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1 = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if _pdeg_h(R1[1][0]) == M or _pdeg_h(R1[1][1]) == M: _unwrap_hits["r1qM"] += 1
    assert _pdeg_h(R1[1][0]) <= M and _pdeg_h(R1[1][1]) <= M
    if bo is not None: bo["q_mul_inv_QR1"].append(sum(1 for x in (R1[1][0], R1[1][1]) if _pdeg_h(x) >= 0))
    r0, r1 = r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if d0 - d1 > 1:
        _unwrap_hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, depth + 1, bo)
    if R2 == "ABORT": return "ABORT", -1, -1
    if _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1): return "ABORT", -1, -1
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], M), _mul2_h(R2[i][1], R1[1][j], M)) for j in (0, 1)] for i in (0, 1)]
    assert all(Ro[i][j] == _padd_h(_pmul_h(R2[i][0], R1[0][j]), _pmul_h(R2[i][1], R1[1][j])) and _pdeg_h(Ro[i][j]) < 2 * M for i in (0, 1) for j in (0, 1))
    if bo is not None:
        bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg_h(x) >= 0))
        bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg_h(x) >= 0))
        bo["tree_shapes"].add((n_in, M))
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)

# Non-vacuous direct unit tests for ALL 4 ABORT guard classes (M-2):
# 1) Base-exit d0_b - d1_b > 1 (j_lvl=7, deg=10,9 -> last step leaves d0_b=9, d1_b=7 <= 8)
_r1_be = [_rng_l.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rng_l.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, 0) == ("ABORT", -1, -1) and _unwrap_hits["aborts_base_exit"] == 1
# 2) Post-midQ early-return d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+1 -> d1=13, rem=9 <= 9, gap=4)
_r1t_e = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, 0) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq_early"] == 1
# 3) Post-midQ d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+(1+X+X^2) -> d1=13, rem=11 > 9, gap=2)
_r1t_p = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, 0) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq"] == 1
# 4) Recursive (non-manual!) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller (depth-1 return stub)
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rng_l.randrange(P) for _ in range(252)] + [1], [_rng_l.randrange(P) for _ in range(251)] + [1], 252, 8, 0) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _unwrap_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99) is False
# Depth d = 0..3 tests on n_in in {k, 2*k, 2^j - 1, 2^j, 4*M_j} for j = 8, 9, 10 (pinned M_info[j], zero doubling!)
_bo_mol = {k: [] for k in _BATCH_MIN}; _bo_mol["tree_shapes"] = set()
for _jm in (8, 9, 10):
    _Mm_t = M_info[_jm][0]; _km_t = 2 * _Mm_t - 2
    for _nin_t in (_km_t, 2 * _km_t, (1 << _jm) - 1, 1 << _jm, 4 * _Mm_t):
        _am_t = [_rng_l.randrange(P) for _ in range(_nin_t)] + [1]
        _bm_t = [_rng_l.randrange(P) for _ in range(_nin_t - 1)] + [1]
        _Rm_m, _d0_m, _d1_m = _hgcd3_moller(_am_t, _bm_t, _nin_t, _jm, 0, _bo_mol if (_jm in (8, 9) and _nin_t == 2 * _km_t) else None)
        assert _Rm_m != "ABORT" and (_d1_m < 0 or _d0_m - _d1_m <= 1)
        _r0_ref_m = _padd_h(_pmul_h(_Rm_m[0][0], _am_t), _pmul_h(_Rm_m[0][1], _bm_t))
        _r1_ref_m = _padd_h(_pmul_h(_Rm_m[1][0], _am_t), _pmul_h(_Rm_m[1][1], _bm_t))
        assert _d0_m == _pdeg_h(_r0_ref_m) and _pdeg_h(_r1_ref_m) <= _nin_t - _nin_t // 2 < _d0_m
        if _nin_t == 2 * _km_t:
            _Rh_m, _r0h_m, _r1h_m = _hgcd3_h(_am_t, _bm_t, _nin_t, {g: [] for g in _BATCH_MIN} | {"tree_shapes": set()})
            assert _Rm_m == _Rh_m
            _r0_2t = _padd_h(_mul2_h(_Rm_m[0][0], _am_t, _Mm_t), _mul2_h(_Rm_m[0][1], _bm_t, _Mm_t))
            _r1_2t = _padd_h(_mul2_h(_Rm_m[1][0], _am_t, _Mm_t), _mul2_h(_Rm_m[1][1], _bm_t, _Mm_t))
            assert _r0_2t == _r0h_m and _r1_2t == _r1h_m and len(_r0_2t) <= 2 * _Mm_t and len(_r1_2t) <= 2 * _Mm_t
        _bm_ab = [_rng_l.randrange(P) for _ in range(_nin_t - 2)] + [1]
        if _hgcd3_moller(_am_t, _bm_ab, _nin_t, _jm, 0)[0] == "ABORT": _unwrap_hits["aborts_dbo2"] += 1
assert _unwrap_hits["c0_top0"] > 0 and _unwrap_hits["c0_top1"] > 0 and _unwrap_hits["c1_top0"] > 0
assert _unwrap_hits["a4M"] > 0 and _unwrap_hits["r1qM"] > 0 and _unwrap_hits["max_d"] >= 3
assert _unwrap_hits["aborts_dbo2"] == 15 and _unwrap_hits["aborts_base"] > 0
for _g, _cm in _BATCH_MIN.items(): assert _bo_mol[_g] and min(_bo_mol[_g]) >= _cm >= 2
# Assert exact M_info[j] recursion shape AND outer j=54 bound max_nin_at[j] <= 2^j <= 4*M_j through j = 54 (m-5)
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
for _jj in range(9, J_MAX + 1):
    assert M_info[_jj - 1][0] >= (1 << (_jj - 3))
    assert (4 * M_info[_jj - 1][0]) >= (1 << (_jj - 1))
    assert (M_info[_jj][0] == (1 << (_jj - 2))) or ((3 * M_info[_jj][0] - 1) >= (3 * (1 << (_jj - 2)) + 1))

# Verify pinned _hgcd3_moller + 2row_top FIRST + top-down in-place 4-row CRT chunk overwrite at j=8 (M=64, k=126) & j=9 (M=128, k=254)
for _jo in (8, 9):
    _Mo = M_info[_jo][0]; _ko = 2 * _Mo - 2; _da_o = 4 * _ko + 17
    _af = [_rng_l.randrange(P) for _ in range(_da_o)] + [1]; _bf = [_rng_l.randrange(P) for _ in range(_da_o - 1)] + [1]
    _Llo = _da_o - 2 * _ko; _at, _bt = _af[_Llo:], _bf[_Llo:]
    _Ro_o, _, _ = _hgcd3_moller(_at, _bt, 2 * _ko, _jo, 0)
    assert _Ro_o != "ABORT" and max(_pdeg_h(_Ro_o[r][c]) for r in (0, 1) for c in (0, 1)) <= _ko - 1
    _r0o = _padd_h(_mul2_h(_Ro_o[0][0], _at, _Mo), _mul2_h(_Ro_o[0][1], _bt, _Mo))
    _r1o = _padd_h(_mul2_h(_Ro_o[1][0], _at, _Mo), _mul2_h(_Ro_o[1][1], _bt, _Mo))
    assert _r0o == _padd_h(_pmul_h(_Ro_o[0][0], _at), _pmul_h(_Ro_o[0][1], _bt)) and _pdeg_h(_r0o) <= 2 * _Mo - 1
    assert _r1o == _padd_h(_pmul_h(_Ro_o[1][0], _at), _pmul_h(_Ro_o[1][1], _bt)) and _pdeg_h(_r1o) <= 2 * _Mo - 2
    _ref0 = _padd_h(_pmul_h(_Ro_o[0][0], _af), _pmul_h(_Ro_o[0][1], _bf))
    _ref1 = _padd_h(_pmul_h(_Ro_o[1][0], _af), _pmul_h(_Ro_o[1][1], _bf))
    _aip = list(_af) + [0] * 4; _bip = list(_bf) + [0] * (len(_af) + 4 - len(_bf))
    # 2row_top FIRST overwrites [L_lo..L_lo+2M]; FOLD4_EX zeroes [L_lo+2M..deg] (zero ovadd_top needed)
    for _idx in range(_Llo, len(_aip)): _aip[_idx] = 0; _bip[_idx] = 0
    for _idx, _v in enumerate(_r0o): _aip[_Llo + _idx] = _v
    for _idx, _v in enumerate(_r1o): _bip[_Llo + _idx] = _v
    _nch_o = (_Llo + _ko - 1) // _ko
    for _ci in range(_nch_o - 1, -1, -1):
        _st = _ci * _ko; _en = min(_Llo, _st + _ko); _cha, _chb = _aip[_st:_en], _bip[_st:_en]
        assert (_ko + len(_cha) - 1) <= 4 * _Mo
        for _idx in range(_st, _en): _aip[_idx] = 0; _bip[_idx] = 0
        _p0 = _padd_h(_mul4_h(_Ro_o[0][0], _cha, _Mo), _mul4_h(_Ro_o[0][1], _chb, _Mo))
        _p1 = _padd_h(_mul4_h(_Ro_o[1][0], _cha, _Mo), _mul4_h(_Ro_o[1][1], _chb, _Mo))
        for _idx, _v in enumerate(_p0): _aip[_st + _idx] = (_aip[_st + _idx] + _v) % P
        for _idx, _v in enumerate(_p1): _bip[_st + _idx] = (_bip[_st + _idx] + _v) % P
    assert _ptrim_h(_aip) == _ref0 and _ptrim_h(_bip) == _ref1
    assert _pdeg_h(_ref0) <= _da_o - (_ko - 1)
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

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 96 + 31 + 2 + 1 + 90 + 8 == 228 <= 256
assert 192 + 34 + 1 + 2 == 229 <= 256
assert 128 + 63 + 1 + 1 == 193 <= 256
assert 128 + 127 + 1 == 256 <= 256
assert 2 * 128 + 127 + 1 == 384 > 256
assert 146 + 15 <= 256
# Itemized CODE_REGS (incl. all 4 straight-line j=0 / zu kernels AND straight-line Fermat P-2 = 330 words!)
_ob128_j0_w, _ob128_zuj0_w, _ob64_j0_w, _ob64_zuj0_w = _tw_save[7][1], _tw_save[7][2], _tw_save[6][1], _tw_save[6][2]
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 49 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600 + 3200
    + _ob128_j0_w + _ob128_zuj0_w + _ob64_j0_w + _ob64_zuj0_w + _fermat_inv_w
    + (_opc_fz.tot() + _opu_fz.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1416992 and _code_regs_inlined == 1880032 and _code_regs_est < _code_regs_inlined < CODE_REGS
print(f"CLAIM_SYNC_OK={_claim_file.name} CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"GT89_96_SPARSITY=OK M_ACT_G={M_ACT_G} M_ACT_X={M_ACT_X} V7_INV=OK")
print(f"RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_fp2_f1.tot()+_fp2_f2.tot()+_op_c2.tot()},{_fp2_i1.tot()+_fp2_i2.tot()+_op_u2.tot()}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"O2_FULLZ=({_opc_fz.tot()},{_opu_fz.tot()}) G0_48_TW={_op_g48_tw.tot()} G0_48_STEP={_op_g48_step.tot()} K43_NZ_O2=({_opc48.tot()},{_opu48.tot()}) K3_43_257_B={K3_43_257_WORDS*32} UNWRAP_HITS={_unwrap_hits}")
print(f"Q_MID_PEEL_QHAT={_qmp_met} BUDGET=124*M+{Q_MID_PEEL_INV} DMQR={_dmqr_met} B7_WC={_b7_wc} RO_FOLD4={_op_ro4.tot()/_Mm_r:.2f}<={RO_FOLD4_COEF} FOLD4_EX={FOLD4_EX_COEF}")
print(f"LIN_R=t1:{(_op_rt1.tot()+_il_r+4+_op_uw_r.tot())/_Mm_r:.2f}<={T1_LIN_R},t2:{(_op_rt2.tot()+_il_r)/_Mm_r:.2f}<={T2_LIN_R},o3:{(_op_rt1_3.tot()+_op_rov.tot())/_Mm_r:.2f}<={OUT_LIN_R},o4:{_op_ro4_ch.tot()/_Mm_r:.2f}<={OUT_LIN_4R_R},top2:{_op_t2r_top.tot()/_Mm_r:.2f}<={TOP2_LIN_R}")
print(f"LIN_H={_h_met}")
print(f"LIN_2D_NET=t1:{(_t1_2d_net+4+_op_uw_r.tot())/_Mm:.2f}<={T1_LIN_2D},t2:{(_op_t2.tot()+_op_yr2.ld+_op_yr2.st)/_Mm:.2f}<={T2_LIN_2D},o3:{(_op_o3.tot()+_op_yr1.ld+_op_yr1.st)/_Mm:.2f}<={OUT_LIN_2D},o4:{(_op_o4.tot()+_op_yr4.ld+_op_yr4.st)/_Mm:.2f}<={OUT_LIN_4R_2D},top2:{(_op_t2d_top.tot()+_op_yr_t2d.ld+_op_yr_t2d.st)/_Mm:.2f}<={TOP2_LIN_2D}")
print(f"ARENA_PEAK={D_PEAK} OUT_PK={OUT_PK} ({OUT_PK/POOL_CAP:.4%}) OUT_LO_CF={_out_pk_lo_cf} ({_out_pk_lo_cf/POOL_CAP:.4%}) EV={D_EV} SUB_COEF={SUB_COEF} SLAB_USED={slab_used} ({slab_used/SLAB_D:.2%})")
print(f"CODE_REGS_USED={_code_regs_est}/{CODE_REGS} ({_code_regs_est/CODE_REGS:.2%}) INLINED={_code_regs_inlined} ({_code_regs_inlined/CODE_REGS:.2%})")
print(f"J0_KERNELS=({_ob128_j0_w},{_ob128_zuj0_w},{_ob64_j0_w},{_ob64_zuj0_w}) N_WIN={n_win} REM_DEG={rem_deg} N_CH={n_ch_tot} MIN_HD={outer_min_hd}")
print(f"ALL CHECKS PASSED (r=19 R12): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, UP_MARGIN={UP_MARGIN:.7f}, p_succ>0.39199, cnt1_k7={t_cnt1_k7+m_raw-20+UP_MARGIN:.5f}, cnt1_k6={t_cnt1_k6+m_raw-20+UP_MARGIN:.5f}")
```
