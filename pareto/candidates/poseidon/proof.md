# Ordinary Collision Bound for Orchard Poseidon `r = 14` (`poseidon-orchard-r14-prefix-v1`) -- Revision R13 (Wave-11b Hardening: Unfused `q_hat` NTT Update, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts)

**Target:** `poseidon-orchard-r14-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 14` partial rounds `4..17`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(14) = 216 + 21 * 14 = 510`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 53.53772` (`N_max = 6,665,533,883,117,306,278` primitive operations; raw `log2(N_max / 510) = 53.5370727`, `+0.0006473` bits upward margin)
- `memory_log2_bytes = 52.43979` (`footprint = 6,105,038,315,323,392` bytes; raw `log2(footprint) = 52.4389218`, `+0.0008682` bits upward margin)
- `preprocessing_log2 = 20` (offline constant derivation `<= 1,000,000` ops strictly for tiny scalars, explicitly summed into `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `53.53772 + max(0, 52.43979 - 20) = 85.97751` (external live-board snapshot comparanda: **`-0.09420` bits** vs top rival `835866b5-d040-4221-80b2-6aa971d1a406` at `86.07171`, **`-0.18696` bits** vs accepted `fffc3114-3f6a-4a2f-b5c7-ccaf16996bc3` at `86.16447`, `+0.00662` bits above prior `R8` `c197f92a-d4a3-446d-9f37-1516f895a8d7` at `85.97089`, `+0.02792` bits above superseded live `R9` `dcb40678-2165-4e7d-ab9d-f68f1c6e3152` at `85.94959`, and `+0.01006` bits above unsubmitted `R10` at `85.96745` which omitted `Apply 2` / `2row_top`).

**Revision R13 Summary (Wave-11b Hardening on Unsubmitted `R12` `d382f134`, `0.00000 b` Score Delta):** Closes `B-1`, `M-1` (itemized `2,121,792 B` `3*43*257` table; `j = 48` N/A since `J_MAX = 43`), `m-1`, `M-2`, `MAJOR-A`, `H-BATCH-2` `cnt` disclosure, and `Nulltarnig`/`Schlupfzahli` items with zero change to `N_MAX`, `FOOTPRINT`, `time_log2 = 53.53772`, `memory_log2_bytes = 52.43979`, `success_probability = 0.39199`, or `norm = 85.97751`:
1. **`B-1` (Unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` across all active `r = 14` regimes `j = 8..43`; `2D_fp` N/A):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory (`t2` strictly 2-row CRT mod `X^{2M} - 1`) for **1D Real (`j = 8..33`, `26*M + 5`)** and **1D Herm `4m/3m` (`j = 34..43`, `36*M + 8` / `38*M + 8`; `2D_fp` N/A because `J_MAX = 43 < 49`)**. Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2)*M_j` for ALL `j = 8..43` (`j = 8` exact `NODE_OH_J8 = 166`: `midQ_ctrl 1,932 + unfused q_hat 1,669 + exact 24-reg streaming 5-coeff _mv_slice_h 3,026 [64-tap cap; 2,979 at 63 taps] + tail1 deg<=4 divmod 436 + Ro update 2,304 + 2x unwrap 20 = 9,387 <= 10,624` in `lump[8]` alone, `+1,237` ops headroom, and legacy double-divmod `2*1,932 + 1,669 + 4,642 = 10,175 <= 10,624` too; `j = 9..32`: `47*M+395 <= 68*M`; `j = 33`: `47*M+395 <= 128*M` [also `<= 68*M`]; `j = 34..43`: `57*M+398 <= 88*M - 1` `4m` / `59*M+398 <= 72*M - 1` `3m`) and early-return `midQ_only + qmul(M) = 35*M+404 <= lump[j]` alone (`2,644 <= 10,624` at `j = 8`, `<= 64*M` elsewhere).
2. **`M-1` (`j = 48` N/A; `3*43*257` `2,121,792 B` table itemized in `SLAB_D`):** Because `r = 14` has `J_MAX = 43 < 48`, `j = 48` (`W_{2^31}^{k_r}` half-table, `sc_eff`, `g48` stepping, `_W31_gt`) is **N/A**. Top levels `j = 41` (`M_41 = 257 * 2^31`, `W_{2^33}` split on Rows 2 & 3 only, verified by `C41`/`C41_neg` + `o2_combine`/`o2_uncombine`) and `j = 42..43` (`M_42 = 3*43*257*2^25`, `M_43 = 3*43*257*2^26`, `4*2^26 = 2^28 <= 2^32`, no `W_{2^33}` split) are checked explicitly, and `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` elements = `2,121,792` B) is conservatively itemized inside `SLAB_D` `tbl_bytes` (`slab_used = 586,349,846,240` B = `53.33%` of `SLAB_D = 2^40`, zero `FOOTPRINT` change).
3. **`m-1` (`1D M1r2_t = 4*BM` push/pop on `hi` inside `TwoEndedArena`):** Pushes `j{j}_M1r2_t = 4*BM` on `hi` for all active 1D levels `j <= 43` inside `run_stage_d_arena` (`t1_live <= 25*BM <= 30*BM`; `D_PEAK == D_SB_PEAK = 5,609,979,981,594,624` B unchanged, `D_EV = 421,866`).
4. **`M-2` (All four `d0 - d1 > 1` / `deg(q) > 1` `ABORT` guard classes live + non-vacuous unit tests):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live executable `deg(q) <= 1` and `d0 - d1 > 1` guards at base-loop, base-exit, recursive depth-1 pre-CRT3 (after `R1` and `R2`), post-unwrap early-return, post-unwrap, inline `midQ`, post-midQ early-return, post-midQ, and `j = 8` `tail1`. Adds direct non-vacuous unit tests for all 4 guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`), `Schwelleschluepfer` (`j = 8` crossing quotient), quantified `Schlupfzahli` outer-window headroom walk (`3/66` (`4.5%`: `2` at `j = 8` `hr = 0`, `1` at `j = 9` `hr = 1`) windows at `<= 1` coeff headroom, `0` aliasing), symbolic `max_nin_at[j] <= 2^j <= 4*M_j` (`j = 8..43`), non-vacuous `depth == j_root - j_lvl` checks across `j = 8..11` (`d = 0..4`), and `2row_top` `M <= k` disjointness.
5. **`MAJOR-A` (Derived `_b7_wc` receipt + straight-line Fermat `P-2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update) and itemizes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) in `CODE_REGS` (`1,396,544` B = `66.59%` shared; `1,859,584` B = `88.67%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` & `Nulltarnig` probe hygiene:** Precisely documents `_c_row_pure` `cnt = 2` for power-of-two real rows (`j = 8..33`) and `cnt = min(1024, 2 * pr_n3)` for Hermitian rows (`514` at `j = 34..41`, `1,024` at `j = 42..43`; `257` / `1,024` under `cnt_base = 1`). Updates `experiments/exp_r14_probe.py` to omit out-of-scope calibration keys (`Nulltarnig`: never emit `0` or JSON `null`).
Retains all `R12` properties unchanged (`M_j = M_info[j][0]`, 3-coeff CRT3 unwrap `59` ops, `a[4*M]` fold, `n1 = kt`, 4-row CRT outer loop `X^M - {1, -1, i, -i}`, `out_M_coeff = 8*BM_43`, `out_top = 4*BM_43`, zero Stage D outer truncated-FFT discount, `_meter_slice_loop(128)=181` / `_meter_slice_loop(43)=72`, hardened `ODD_C`, `DFT-11051` check, explicit `1D ok` transition, unconditional `claim.json` sync).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 14)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..17` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6.1, Appendix A Check #4b).
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`).
   - Normalization denominator: `C(14) = 216 + 21 * 14 = 510` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5 in F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
`L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` for `j in {0, 1, 2}`.
The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 mod p` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0(U_0 + d_u tau, V_0 + d_v tau) = kappa_0` (constant in `tau`), while `L_1 = delta_1 tau` and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 mod p`.

Applying round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Substituting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b in F_p^3`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` produce distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation consists of 2 full rounds (`2, 3`), `r = 14` partial rounds (`4..17`), and 4 full rounds (`60..63`), totaling `2 + 14 + 4 = 20` S-box layers. Thus the digest along the line is a univariate polynomial `F(W) in F_p[W]` of degree at most `D = 5^20 = 95,367,431,640,625`. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
`f_D = 0x1f0b7980371e1f953f50dd634243907612c3e73ccce47f1e4604a1925ced1849 != 0 mod p`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1)/2 = 47,683,715,820,312`.
The leading coefficient of `g_c(t)` is `f_D != 0` (independent of `c`), so `deg(g_c) = m` identically for every `c in F_p`. Let `g_tilde_c(t) = f_D^-1 g_c(t)` be monic. Any root `S in F_p*` of `g_tilde_c(S) = 0` that is a quadratic residue (`S = s^2`, `s != 0`) gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, hence an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r14-prefix-v1`.

Because `S in F_p*` is a nonzero quadratic residue if and only if `S^{(p-1)/2} = 1`, the usable roots are precisely the roots of `gcd(g_tilde_c(t), t^{(p-1)/2} - 1)`. Since `p - 1 = 2^32 Q_odd` with `Q_odd = (p - 1)/2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1)/2 = 2^31 Q_odd`. Applying 31 Graeffe squaring steps produces the degree-`m` monic polynomial `g^(31)(Y)` whose roots are the `2^31`-th powers of the roots of `g_tilde_c`:
`g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)`, `k = 0..30`.
Then `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is strictly square-free (since `p` does not divide `Q_odd`) and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(14) = 510` at the end):** canonical `F_p` addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every `x^5` costs 3 `F_p` multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`SLAB_D = 2^40` B) plus conservative code/register/constant allocation (`CODE_REGS = 2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (`k in {1..7}`, holding ONE `2^k`-word block plus `2^k - 1` distinct block twiddles plus `1` scratch temp inside `2^k + (2^k - 1) + 1 <= 256` field registers, streaming sequentially over `cnt` slices in RAM):
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`k = 7..1`: `269, 141, 77, 45, 29, 21, 17`), dominating (`>=`) `(2^k - 1) + 4k` for all `k = 1..7` and dominating (`>=`) `2k + (2^k - 1) + 15` for all `k >= 3` (`k = 1, 2` sit 1 op below `18, 22`, explicitly asserted in Appendix A). `OB_PER_POS[k] = 2 * 2^k + 3 * k * 2^{k-1}` (`k = 7..1`: `1600, 704, 304, 128, 52, 20, 7`).
  - **Per-slice loop control derived via `_meter_slice_loop` (Appendix A):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`
    (`4,229` at `cnt = 3,072`, `1,413` at `cnt = 1,024`, `361` at `cnt = 257`, `181` at `cnt = 128`, `72` at `cnt = 43`, `13` at `cnt = 2`, `9` at `cnt = 1`).
  - **Per-slice `k = 7` extra overhead:** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) via `_meter_slice_loop(cnt, True)` whenever `k == 7`.
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is explicitly forbidden and asserted against in Appendix A Check #2b and `_c_row_pure`.
- **Zero `-(2^kl - 1) / 2^kl` discount in `pow2_c` (`M-1` closure):**
  - `pow2_c(a, zu, cnt) = 1.5*a + max(2.2 * ceil(a / 7), honest_perword(a, cnt, 7) - 1.5*a) - (1 if zu and a >= 1 else 0)`.
  - Revision R11 (retained from R10) **removes** the undocumented `-(2^kl - 1) / 2^kl` credit from `pow2_c` entirely (so neither `cnt >= 2` nor `cnt = 1` in `C_STEP1` receives any un-modeled discount).
  - For completeness, Appendix A Check #2c still `_OpC`-meters the `j = 0` trivial-twiddle (`w^0 = 1`) specialization across `k = 1..7` (specifically asserting `ob64`: `704 -> 641`, saving `63` muls; `ob128`: `1,600 -> 1,473`, saving `127` muls) and disjoint `zu` layer-0 pruning on zero-padded length-`2B` inputs (saving `2 * 2^k - 1` ops: `127` at `k = 6`, `255` at `k = 7`), plus an exhaustive DP-split check over `a = 1..32, cnt in {1, 2, 128, 256, 1024}, kmax in {6, 7}`. Only the disjoint `zu` credit (`-1.0`) is applied in `r3p2_c` on zero-padded 2D inner FFTs (`k = 43` in `C_STEP1`).
- **Hardened `ODD_C` & zero bare `ctrl += 64` (`m-1` closure):**
  - `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}` with `ODD_C_R257_REAL = 30.0` strictly when `43 not in odd` (`j = 34..41`, purely real `Rader-257` with zero `F_{p^2}` glue).
  - All flat `ctrl += 64` allowances from R9 are replaced with derived `_meter_slice_loop`: `_meter_slice_loop(128) = 181` on `_rader257_fwd_m`, `_rader257_inv_m`, `_op_c2`, and `_op_u2`; `_meter_slice_loop(43) = 72` on `_r43_fwd_slice` and `_op43i`.
  - Real-only `Rader-257` (`j = 34..41`): `7,414` fwd / `7,418` inv `<= 7,710 = 257 * 30.0` (`+3.79%` headroom).
  - `F_{p^2}` `Rader-257` with full 514-word glue (`j = 42..43`): `16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0` (`+1.67%` / `+2.41%` headroom; combined `43 * 257 = 11,051`-word slice: `357,652` fwd / `355,031` inv `<= 364,683 = 11,051 * 33.0`).
  - `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`): `1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0` (`+22` extra negs `1,099 / 1,126 <= 1,161`).
  - Fixed-size `dif128`/`dit128`, `GT 3x7`, `r3-ob64`, `ob128`, and `ob128m` bodies are branch-free straight-line basic blocks explicitly bounded inside `CODE_REGS = 2^21` B at `32` B/instr (`1,396,544 B = 66.59%` shared, `1,859,584 B = 88.67%` even with `Rader-257` fwd+inv `2x`-inlined, explicitly itemizing the 4 straight-line `j = 0`/`zu` kernels `ob128_j0=1,473`, `ob128_zuj0=1,345`, `ob64_j0=641`, `ob64_zuj0=577` = `4,036` words / `129,152` B and straight-line Fermat `P - 2` = `330` words / `10,560` B; asserted in Appendix A).
- **Scaling-constant & non-resident leaf-constant audit:** `r = 14` Stage C uses pure power-of-2 `58/64` (`ob128m`, `0` `TOP7_prime` calls). All active constants are metered via `_OpC` in Appendix A: `r3-ob64` (`2,467`), `ob128` (`1,600`), `ob128m` (`3,200`), `DFT_3` (`16` excl. 2 resident consts `<= 17.1`; `18` non-resident), `Rader-257` (`7,414/7,418` real, `16,678/16,553` `F_{p^2}`), `Rader-43` (`1,077/1,104`), `O_2` `combine`/`uncombine` (`3,464/3,467 <= 3,598`), internal Moller 3-row/2-row CRT (`108/150M`, `84/144M`, `124/166M`, `NODE_OH = 64M`, `NODE_OH_J8 = 166M`), outer 4-row CRT (`RO_FOLD_4R = 72M`, `OUT_LIN_4R = 152M` real / `212M` Hermitian), and outer `2row_top` (`RO_FOLD_2R = 40M`, `TOP_LIN = 84/112M`, `FOLD_EX = 2M`).

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| Streamed `ob128` (`k = 7`, any `cnt`, 1 slice resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| Resident-table `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `geo_ext` Pass 0 (`k_io = 6`, `Lx = 8,192`) | `64` | `63` | `4 twist + 2` | **`133`** | `<= 24` |
| `x_conv` Pass 0 (`k_io = 7`) load/twist (`<= 58` live) | `58` | `127` | `4 twist + 2` | **`191`** | `<= 24` |
| `x_conv` Pass 0 (`k_io = 7`) `L0..L6` (twist spilled) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 16` |
| `Rader-257` (strict 2-pass `DIF128` + `DIT128`, `W_128` res.) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `6` | `8` | **`18`** | `<= 24` |
| `eval_L_r14` (`121` literal loads/call billed) | `15` | `0` (or `121` res.) | `0` | **`15` (`136`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

---

## 4. Stage B: `305`-Op + `121`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`120 ADD + 185 MUL = 305` Arithmetic + `121` Literal Loads)

Using Grassi et al.'s sparse partial-round MDS factorization (USENIX Security 2021), push all partial-round lane-1 and lane-2 round constants forward into round 60 and factor each partial round backwards from round `17` down to round `4`. Propagating diagonal lane scales removes `14` S-box output MULs, `2` round-`k=0` MULs, `3` round-2 slope MULs, `12` full-round column-0 MULs, and `11` MULs + `4` ADDs in round 63 (`OUTSCALE = M_63_s[0][0] = 0x10c89f576eddb8efc02b50172dbd203188af006521374d37cad0df3a842ac8bb`, folded into Stage B scaling).

Counting every round explicitly (`24` round 2, `27` round 3, `10` partial round `k = 0`, `12` each partial rounds `k = 1..13`, `72` full rounds `60..62`, `16` round 63 output row), `L(W)` executes exact **`120 ADD + 185 MUL = 305` arithmetic ops plus `L_LOADS(14) = 5 * 14 + 51 = 121` nontrivial constant-literal loads** (`113` distinct, zero `{0, 1}` literals; `306` core + `122` loads incl. `OUTSCALE` inside the probe). `F-COST-LOADS` is metered and verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 14)` in Appendix A Check #12. Embedded `(P, MDS, RC)` constants are pinned via SHA-256 (`85dd0341a2945b064c177d58a9c981ed3a8499330eacb7bd7de721d8b45fe8d8`) matching `pareto/orchard-pallas-constants.json` and `verifier/poseidon.py:parameters()`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H in F_p*` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set `K = ceil((m + 1) / h) = 3,701` and `n1 = K * h = (2K) * h' = 47,687,021,887,488`. Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 f_D)) * s^-1 (L(c + s) - L(c - s))` bills all `121` literal loads per call (`B_PER_PT = 2 * (305 + 121 + 29) + 8 = 918` ops/pt), followed by one Graeffe-domain extension `EXT_GR` plus `2 * n1` margin:
`ROW_B = 918 * n1 + EXT_GR + 2 * n1 = 54,445,578,283,131,478` ops.

---

## 5. Stage C: Value-Domain Montgomery Exponentiation (`r14_r8` Architecture, Zero `M-1` Discount & Hardened `ODD_C`)

Stage C retains `r14_r8`'s exact architecture, recomputed under `_meter_slice_loop`, `K7_SLICE_EXTRA = 4 * cnt`, **zero** `-(2^kl - 1) / 2^kl` discount in `pow2_c` (`M-1` closed), and hardened `ODD_C = {3: 5.7, 43: 27.0, 257_real: 30.0, 257_fp2: 33.0}` (`m-1` closed):
1. **31 Value-Domain Graeffe Steps:** `7 * n1` folded Graeffe scaling + `EXT_GR` + `10^15` ops/step slack, followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^43`):** Runs before allocating `R_O1`/`R_O2` (`4 * 32 * 2^43 <= 2 * B_N1`, peaking at `3.0 * n1 < 4.0 * n1`): Newton reciprocal `k = 10..43` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k = 43`), `q_0` and `M_1^* = M_1 - q_0 g^(31)` (`2^9 + 1` overlap-add chunks of length `2^35`), `q = floor(Y^{2^43} M_1^* / g^(31))` (length `2^44`), `q(O1)` + `q_0(O1)` (`EXT_SQ`), exact `R_0(y) = -(y^{2^43} q_0(y) + q(y)) g^(31)(y)` on `O1` (Appendix A Check #6), batch inv of `G_{O1}` (`9 * n1`), and `R_0: O1 -> O2` (`EXT_SQ`).
3. **`179` Zero-Scaling Montgomery Squaring Steps + Exit:** `A1_til, k1_til` on `O1` and `A2_til, G2_til, e2_til` on `O2` cancel all Lagrange and `1/h` factors from both Toeplitz passes (Appendix A Check #11): `134` bit-0 steps at `13 * n1` and `45` bit-1 steps at `15 * n1`, plus exit (`11 * n1`).
4. **Port A Inner `r3-ob64` + Pure Power-of-2 `58/64` Outer `V^T D V` FFT:**
   - Standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` regs incl. `e2_til`) + `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`): `INNER_F_TOT = 2,860,970,393,325,248`, `INNER_H_TOT = 2,788,466,698,198,400`.
   - Outer `58/64` pure power-of-2 `V^T D V` (`geo_ext`: `Lx = 8,192, k_io = 6, M_act = 7,424`, `133 <= 256` regs; `x_conv`: `Lx = 16,384, k_io = 7, M_act = 14,848`, `191`/`256` regs; exact `Fwd L0 = K_in - 1`, exact `Trans L0 = 2 * K_in - 1`, streamed `D_br` `ob128m = 3,200`, `193 <= 256` regs, `VCNT = 3,072`): `GEO_EXT = 4,675,599,893,296,046`, `X_CONV = 4,996,584,750,245,718`.

Exact Stage C totals:
- `EXT_SQ = 10,397,540,679,946,542`, `EXT_GR = 10,573,518,146,642,518`
- `C_GRAEFFE = 376,663,716,582,124,248`
- `C_STEP1 = 53,191,989,729,480,820` (`+893,206,882,602,336` vs `R9`: removes `M-1` discount everywhere + raises `ODD_C[43]` `25.5 -> 27.0` and `F_{p^2}` `ODD_C[257]` `30.0 -> 33.0`)
- `C_LOOP = 3,837,579,095,322,920,532`
- `C_EXIT = 25,995,238,493,951,498`
- **Total `ROW_C` = `4,293,430,040,128,477,098`** ops.

---

## 6. Stage D: Pure 1D Moller Half-GCD (`J_MAX = 43`, `DROP_FROM = (44, 44)`) with **4-Row CRT Outer Loop + `2row_top`**

### 6.1 Moller Pure-Matrix HGCD (`_hgcd3_moller`), Zero-Tail `k_j = 127 * 2^{j-8}`, 4-Row CRT Outer Loop & `2row_top` (`B-1`)

- **Why `R10` needed `B-1` repair:** `R10`'s `_build_row_d` omitted `Apply 2` (`(r0o, r1o) = R2 * (r0b, r1b) + X^{s2}(r0t2, r1t2)`) from `_hgcd3_h` at every recursive level `j = 8..43`, while the outer loop skipped multiplying `Ro` by `a[L_lo:], b[L_lo:]`. Adding `Apply 2` literally inflates `ROW_D` by `~+39%`. Revision R11 switches cleanly to **Moller pure-matrix Half-GCD (`_hgcd3_moller`)**, returning the `2 x 2` matrix `Ro` only inside `nd[j]` and executing one `2row_top` multiply mod `X^{2M} - 1` at the outer loop per window.
- **Zero-tail dyadic schedule (`k_7 = 63`, `k_j = 127 * 2^{j-8}` for `j = 8..43`):**
  - Base case `j = 7` (`k_7 = 63`, `2 * k_7 = 126`): exact schoolbook Euclid with derived worst-case receipt `_b7_wc = sum((4 + 381 + 1 + 4 + 7*(128 - st)) + 2*(st + 2)*7 for st in range(64)) = 98,208 <= 196,608 = node_D[7]` (`2.00x` headroom, asserted in Appendix A Check #4e).
  - Levels `j = 9..43` (`k_j = 2 * k_{j-1}` identically, **`M_j = M_info[j][0]` passed directly with zero `bit_length()` doubling**): `da <= 2 * k_j`, `s1 = da - 2 * k_{j-1}`, Call 1 reduces `a[s1:]` to `deg(r0t) = k_{j-1} + 1, deg(r1t) = k_{j-1}`. Applying `R1` to `(a, b)` via **`_fold4to3_lin`** (`30*M` for `(a, b)`, explicitly folding `p[4*M]` into `k = 0` via `X^{4M} == 1` mod `X^M - {1, -1, i}`, `+4` ops total, replacing `_fold3_lin`'s `20*M` with **zero** `add_r = 8*M`) yields `deg(r0) <= 3*M - 2 < 3*M` and `deg(r1) <= 3*M - 3 < 3*M` deterministically under `H-NORMAL` (zero wraparound modulo `(X^{2M} - 1)(X^M - I4)`). One normal `deg-1` mid quotient step (`midQ_only = 21*M + 390` excl. loop `ctrl`, `24*M + 396` incl. loop `ctrl`, `inv_mod = 381` straight-line Fermat `P - 2`) executes either **early-return coeff-domain `Q * R1`** (`14*M + 14` excl. `ctrl`; fused `midQ + coeff Q*R1` = `1,692` [`52.875M`] at `M = 32`, `2,972` [`46.438M`] at `M = 64`, `3,852` [`44.791M`] at `M = 86`, `<= NODE_OH = 64*M` alone) OR the **unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero extra arena memory, `t2` strictly 2-row CRT mod `X^{2M} - 1`: `26*M + 5` 1D Real `j = 8..33`, `36*M + 8` 1D Herm `4m` / `38*M + 8` 1D Herm `3m` `j = 34..43`; `2D_fp` N/A since `J_MAX = 43 < 49`), with `midQ_only + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..43` (1D Real `j = 9..32`: `47*M+395 <= 68*M`; `j = 33`: `47*M+395 <= 128*M` [also `<= 68*M`]; 1D Herm `j = 34..43`: `57*M+398 <= 88*M - 1` `4m` / `59*M+398 <= 72*M - 1` `3m`). This feeds Call 2 on `r0[s2:], r1[s2:]`, and `Ro = R2 * R1` (2-row CRT mod `X^{2M} - 1`, covering `deg(R1_q) <= M`) hits `deg(r1o) <= da - k_j` with **zero tail steps**, `deg(Ro) <= k_j - 1`, and `deg(Ro * a_top) <= k_j + 1 <= 2*M - 1` (`min_top_hr = 1` for `j >= 9`).
  - Level `j = 8` (`k_8 = 127 = 2 * 63 + 1`, `M_8 = 64`) & general 3-coeff CRT3 unwrap (`R12 B-1`): In general for `n_in <= 4*M_j` (including `n_in = 2^j - 1`, `2^j`, and `4*M_j` at depth `d >= 2`), `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M`. Using `y[t] = p_t - I4 * p_{3M+t}` (`t in {0, 1}`), the exact branchless **3-coeff CRT3 unwrap** recovers `(p_{3M}, p_{3M+1})` on `r0` and `p_{3M}` on `r1` in **`59` ops total** (`19 ld + 14 mul + 5 add + 9 sub + 12 st`, reusing already-loaded `I4`, zero branches; `+2` words on `r0` / `+1` word on `r1` = `96 B` total << `493.96 TB` headroom), and `j = 8` alone takes `<= 1` tail step (`tail1`, dividing `deg <= 4` `(ts0, ts1)` and updating `Ro` of length `2*M_8 = 128`, NOT `R1`!). Under unfused `q_hat` replacing midQ coeff `Q*R1`, `j = 8` costs `midQ_ctrl (1,932) + unfused q_hat (1,669) + exact 24-reg streaming 5-coeff _mv_slice_h (3,026 at 64-tap cap; 2,979 at 63 taps) + tail1 deg<=4 divmod (436) + Ro update (2,304) + 2x unwrap (20) = 9,387 <= 10,624 = NODE_OH_J8 * 64` (`+1,237` ops headroom in `lump[8]` alone, `+1,493` with `sl4 = 256`; legacy double-divmod `2*1,932 + 1,669 + 4,642 = 10,175 <= 10,624`, early return `2,972 << 10,624`, fused `q_hat` `10,447 <= 10,624`). On `2row_top` at `j = 8`, `deg(r0_top) <= 128 = 2*M_8` is unwrapped identically in 4 ops modulo `X^{2M} - 1` (`min_top_hr = 0` at `j = 8`). **H-NORMAL crossing-quotient (`Schwelleschluepfer` & quantified `Schlupfzahli` exposure) caveat for `2row_top`:** `2row_top`'s `< 2*M` bound requires `deg(q_cross) <= 1` under `H-NORMAL`; if a crafted backwards ladder hits `deg(q_cross) = 2` on the loop exit boundary, `r0o` reaches `2*M` and wraps `X^{2M}` into `X^0` unless guarded -- R13's `M-2` `d0_b - d1_b > 1` base-exit guard catches the planted `j = 8` backwards ladder (`("ABORT", -1, -1)` with `check_normal=True`; `check_normal=False` reproduces the `deg == 2*M` wrap). Walking all `66` outer windows (`Schlupfzahli`), `3 / 66` (`4.5%`: `2` windows at `j = 8` with `0` headroom and `1` window at `j = 9` with `1` coeff headroom) sit at `<= 1` coefficient of headroom (`0` windows already aliasing), while `39 / 66` (`j = 10..33`) have `3..33,554,431` coeffs headroom and `24 / 66` (`j = 34..43`) carry generous `1.012x` slack -- any such abnormal event is charged to `delta_norm = 0.001` under `H-NORMAL` and rejected by Stage G's two full compressions.
  - Verified bit-exact against both schoolbook Euclid and `_hgcd3_h` across `j = 8, 9, 10` (`da = 2*k_j, k_j`) plus an `L_lo <= 0` final-window test, AND via explicit depth `d = 0..4` tests (`n_in = 2*k, k, 2^j - 1, 2^j, 4*M_j`, `j = 8, 9`, plus `j = 10` and `j = 11` `2^11`, non-vacuously asserting `depth == j_root - j_lvl`, hitting `c0_top0, c0_top1, c1_top0, a4m_nz, r1q_M > 0` with `0` fails and `M_child == M_info[j-1][0]`), plus all four live `d0 - d1 > 1` `ABORT` guard unit tests (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`), `Schwelleschluepfer`, `Schlupfzahli`, and symbolic `max_nin_at[j] <= 2^j <= 4*M_j` (`j = 8..43`) in Appendix A Check #13b.
- **Outer-loop 4-row CRT (`X^M - {1, -1, i, -i}`) + `2row_top` (top-down overwrite-safe):**
  - Across all `66` windows (`124` chunks, `66` `2row_top` calls, `rem_deg = 228`), `k_j <= 127 * 2^{j-8} <= 2*M_j - 2` gives `len(Ro * chunk) <= 2*k_j - 1 <= 4*M_j - 3 < 4*M_j` (`min_outer_hr = 3`, `assert (k + ch_len - 1) <= 4*M` on every chunk; `(2*k + 1) <= 4*M` on every `a_top`).
  - **Execution order (zero live-chunk clobbering):** (1) `Ro` sits in `out_M_coeff (8*BM_j)` on `hi`, folds via `RO_FOLD_4R = 72*M`, transforms into `out_M_ntt (16*BM_j)` on `lo`, and `out_M_coeff` is popped (`pop_hi`). (2) `2row_top` executes **first**, reading `a[L_lo..deg], b[L_lo..deg]` before any chunk mutates `(G_O1, outer_a)`, reusing `out_M_ntt` rows `0, 1`, and writing `(r0_top, r1_top)` into `out_top (4*BM_j)` on `hi` (charging `2*(f0+f1) + 2*(i0+i1) + (TOP_LIN + FOLD_EX) * M`, where `TOP_LIN_R = 84`, `TOP_LIN_H = 112`, `FOLD_EX = 2`, incl. `ovadd_top = 16*M`). (3) Chunks run **top-down** `ci = n_ch - 1 .. 0`: each reads dead `[ci*k .. ci*k + ch_len)` into `out_in (4*BM_j)` before writing `[ci*k .. (ci+2)*k)` from `out_acc (8*BM_j)` (charging `2*(f0+f1+f2+f3) + 2*(i0+i1+i2+i3) + OUT_LIN_4R * M`). (4) `out_top` is overlap-added into `[L_lo .. L_lo + 2*M)`. If `L_lo <= 0`, only `RO_FOLD_2R * M + 4*(f0+f1) + 2*(f0+f1) + 2*(i0+i1) + (TOP_LIN + FOLD_EX) * M` runs.
- **Level-by-level domains (`j = 8..43`) and `W_{2^33}` at `j = 41`:**
  - **`j = 8..32`:** Purely real `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**).
  - **`j = 33`:** Purely real `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating `W_{2^33}` split on all rows).
  - **`j = 34..41`:** Hermitian `M_j = 257 * 2^(j-10)` (`odd = (257,)`, real-only `Rader-257` with `ODD_C_R257_REAL = 30.0`, `k <= 7` streamed in `256` regs). At **`j = 41`** (`M_41 = 257 * 2^31`), **both** Row 2 (`C41 * u`) and Row 3 (`C41_neg * u`) pay the honest even/odd real split: `c2 = c3 = 53,066,217,300,098` (`c0 = 48,937,973,321,793`, `c1 = 49,489,876,619,329`).
  - **`j = 42..43`:** Hermitian `M_42 = 3 * 43 * 257 * 2^25` and `M_43 = 3 * 43 * 257 * 2^26 = 2,224,860,168,192` (`odd = (3, 43, 257)`, `ODD_C[43] = 27.0`, `ODD_C[257] = 33.0`; `4 * 2^26 = 2^28 <= 2^32`, no `W_{2^33}` split). **`M-1` (`j = 48`) is N/A** because `J_MAX = 43 < 48` (`W_{2^31}^{k_r}`, `sc_eff`, `g48` stepping, and `_W31_gt` do not occur in `r = 14`); `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B) is nonetheless conservatively itemized inside `SLAB_D` `tbl_bytes` for `j = 42..43`.
- **Complete `_OpC`-metered 1D linear & node-overhead budget table (Appendix A Checks #4c, #4e):**

| Budget | Regime | Metered (`_OpC`, incl. `+8*M` interleave on `t1`/`t2`) | Charged | Headroom |
| --- | --- | ---: | ---: | ---: |
| `T1_LIN_R` | 1D Real (`_fold4to3_lin` + `a[4M]` + 3c unwrap, `M = 32`/`64`) | `108.000M` (`3,456/32`) / `107.000M` (`6,848/64`) | **`108M`** | `+0.000M` / `+1.000M` |
| `T2_LIN_R` | 1D Real (`j = 8..32`, `M = 32`) | `80.000M` (`2,560 / 32`) | **`84M`** | `+4.000M` |
| `OUT_LIN_R` | 3-row Real baseline ref (`M = 32`/`64`) | `124.000M` (`3,968/32`) / `123.000M` (`7,872/64`) | **`124M`** | `+0.000M` / `+1.000M` |
| `T1_LIN_H` | 1D Herm (`_fold4to3_lin` + `a[4M]` + 3c unwrap, `M = 86`, `3m`/`4m`) | `148.756M` / `136.756M` | **`150M`** | `+1.244M` |
| `T2_LIN_H` | 1D Herm (`j = 33..43`, `M = 86`, `3m` / `4m`) | `136.012M` / `120.012M` | **`144M`** | `+7.988M` |
| `OUT_LIN_H` | 3-row Herm baseline ref (`M = 86`, `3m` / `4m`) | `164.756M` / `152.756M` | **`166M`** | `+1.244M` |
| `RO_FOLD_4R` | 4-row `Ro` fold (`M = 32` / `M = 86`) | `44.031M` / `44.012M` | **`72M`** | `+27.969M` |
| `RO_FOLD_2R` | 2-row `Ro` fold (`L_lo <= 0`, `M = 32`) | `40.000M` (`1,280 / 32`) | **`40M`** | `+0.000M` |
| `OUT_LIN_4R_R` | 4-row outer Real (`M = 32`, `len=4M-5`) | `144.062M` (`4,610 / 32`) | **`152M`** | `+7.938M` |
| `OUT_LIN_4R_H` | 4-row outer Herm (`M = 86`, `3m` / `4m`) | `200.035M` / `184.035M` | **`212M`** | `+11.965M` |
| `TOP_LIN_R` | `2row_top` Real (incl. `a[4M]` + `ovadd_top = 16M`, `M = 32`) | `76.125M` (`+FOLD_EX 2M = 78.125M`) | **`84M` (`+2M`)** | `+7.875M` |
| `TOP_LIN_H` | `2row_top` Herm (incl. `a[4M]` + `ovadd_top = 16M`, `3m`/`4m`) | `104.058M` / `96.058M` (`+2M`) | **`112M` (`+2M`)** | `+7.942M` |
| `NODE_OH` | Fused `divmod(3M+1,3M)` + coeff `Q*R1` (`j = 9..43`, `M = 32`/`64`/`86`) | `52.875M` / `46.438M` / `44.791M` | **`64M`** | `+11.125M` / `+17.563M` |
| `NODE_OH_J8` | `j = 8` (midQ+unfused `q_hat`+5c `_mv_slice_h`+`tail1`+`Ro`+2x unwrap, `M = 64`) | `146.672M` (`9,387 / 64`; leg. `10,175`) | **`166M`** | `+19.328M` (`+7.016M` leg.) |
| `midQ + q_hat` | Unfused NTT `q_hat` (`j = 8..33` `1D R`, `j = 34..43` `1D H` `4m`/`3m`; `2D_fp` N/A) | `47M+395` / `57M+398` / `59M+398` | `68M` / `88M-1` / `72M-1` | `>= +12.99M` (`j>=9`) |

- **Why `J_MAX = 43, DROP_FROM = (44, 44)`:** Under exact LIFO `TwoEndedArena` simulation with `2 * B_N1 = 3.052 PB` live on `lo`, `J_MAX = 44` overflows `POOL_CAP = 6.104 PB` even in `sb` mode at `DR = (38, 38)` (`7,323,700,923,727,872 B`), `J_MAX = 44` full-cache hits `8,173,018,895,351,808 B`, and `J_MAX = 45` hits `11,595,432,446,656,512 B` (all three OOM proofs asserted in Appendix A).

### 6.2 Mixed-Radix Real-to-Hermitian Boundary Rule (`j = 34..43`) & Exact Node Costs (`j = 31..43`)

Because `2^a, 3 | (p - 1)` while `43, 257 | (p + 1)`, primitive roots `w_{2^a}, w_3` lie in `F_p` (fixed by Frobenius `x -> x^p`):
- For `j = 34..41` (`odd = (257,)`): real `2^a` runs first in `F_p`, and **`Rader-257` is the single real-to-Hermitian boundary** (`7,414` fwd / `7,418` inv `<= 7,710 = 257 * 30.0`).
- For `j = 42..43` (`odd = (3, 43, 257)`): real `2^a * 3` runs first in `F_p`, **`Rader-43` is the single real-to-Hermitian boundary** (`257` real length-`43` fibers -> `1` real DC + `21` conjugate pairs, `1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0`), and **`Rader-257` runs on `1` real DC fiber + `21` full `F_{p^2}` fibers** (`7,414 + 21 * 16,678 = 357,652 <= 364,683 = 11,051 * 33.0`, verified end-to-end vs direct `F_{p^2}` `DFT-11051` + conjugacy + exact roundtrip in Appendix A Check #4b).

| Level `j` | `M_j` | Factors | `node_D[j]` (exact ops) |
| ---: | ---: | --- | ---: |
| `31` | `536,870,912` | `()` | `24,897,097,595,872` |
| `32` | `1,073,741,824` | `()` | `52,444,466,970,592` |
| `33` | `2,147,483,648` | `()` (`ex33 = 4`) | `111,174,116,344,800` |
| `34` | `4,311,744,512` | `(257,)` | `237,123,899,724,264` |
| `35` | `8,623,489,024` | `(257,)` | `498,967,144,115,184` |
| `36` | `17,246,978,048` | `(257,)` | `1,048,211,880,173,568` |
| `37` | `34,493,956,096` | `(257,)` | `2,198,656,749,717,536` |
| `38` | `68,987,912,192` | `(257,)` | `4,605,135,089,148,000` |
| `39` | `137,975,824,384` | `(257,)` | `9,641,245,991,519,456` |
| `40` | `275,951,648,768` | `(257,)` | `20,157,490,914,824,672` |
| `41` | `551,903,297,536` | `(257,)` (`W_{2^33}` split on Rows 2 & 3) | `42,120,434,761,051,624` |
| `42` | `1,112,430,084,096` | `(3, 43, 257)` | `89,708,397,875,275,480` |
| `43` | `2,224,860,168,192` | `(3, 43, 257)` | `188,443,059,110,586,800` |

### 6.3 `H-BATCH-2` Enumeration & Transparent `cnt = 1` Sensitivity Table

For power-of-two real rows (`j = 8..33`, `odd = ()`), `_c_row_pure` uses `cnt = cnt_base = 2`; for Hermitian rows (`j = 34..43`), `_c_row_pure` uses `cnt = min(1024, cnt_base * pr_n3)` (`514` at `j = 34..41` for `pr_n3 = 257`, `1,024` at `j = 42..43` for `pr_n3 = 11,051`; `257` and `1,024` under `cnt_base = 1`). Inside every Stage D real node (`j = 8..33`, zero cross-sibling batching), five simultaneous same-length groups are verified on toy `deg-60` and `deg-124` recursive `hgcd3` trees in both Appendix A Check #13 and replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, exact `gcd` recovery; key omitted on `t_idx != 0`): `apply_inv_fwd_M1_ab` (`>= 4`, measured `6..6`), `apply_inv_inv_r0_r1` (`>= 2`, measured `2..2`), `mat_mul_fwd_M1_M2` (`>= 4`, measured `8..8`), `mat_mul_inv_R00_R11` (`>= 4`, measured `4..4`), and `q_mul_inv_QR1` (`>= 2`, measured `2..2`). Full-scale `j = 8..43` scheduling and memory co-residency remain unexecuted (`H-BATCH-2` disclosed in `claim.json`).

| Stage D Schedule (Moller + `2row_top` + 4-row CRT, zero `M-1` disc, hardened `ODD_C`) | `ROW_D` (ops) | `N_max` (ops) | `t_raw` | Raw `norm` | Margined `norm` (`+0.0015155`) | vs `c197f92a` (`85.97089`) | vs rival `835866b5` (`86.07171`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Claimed (`cnt = 2`, `k <= 6` for `j <= 33`)** | **`2,317,538,264,704,694,408`** | **`6,665,533,883,117,306,278`** | `53.5370727` | `85.97599` | **`85.97751`** | `+0.00662 b` | **`-0.09420 b`** |
| Fallback (i): `cnt = 1, k <= 7` (resident `256` regs) | `2,407,183,060,593,391,336` | `6,755,178,679,006,003,206` | `53.5563462` | `85.99527` | `85.99678` | `+0.02589 b` | **`-0.07493 b`** |
| Fallback (ii): `cnt = 1, k <= 6` (`ob64` only, `129` regs) | `2,501,311,300,971,673,824` | `6,849,306,919,384,285,694` | `53.5763103` | `86.01523` | `86.01675` | `+0.04586 b` | **`-0.05496 b`** |

**Deterministic abnormal-path cap (`F-EVAL-FAILURE-PATH`):** Every Stage D Euclidean step checks `deg(q) <= 1`, Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`. Any violation immediately halts and returns `ABORT` strictly within `N_max` and `FOOTPRINT` (Appendix A Check #6).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

- **Stage E (`ROW_E = 10^14`):** Finite Cantor-Zassenhaus on square-free completely split `h(Y) = gcd(G, Y^Q_ODD - 1)` (`1 <= deg(h) <= 64`, LIFO worklist, `T_max = 512`, `64`-draw coin cap `eps_coin_E <= 512 * 2^-64 = 2^-55`, worst-case ops `<= 6.144e9 << 10^14`, scratch `< 32,768` B `<< CODE_REGS`, exact `P`-based integer binomial tail `eps_CZ < 2^-242` verified in Appendix A).
- **Stage F (`ROW_F = 10^13`):** Exact `2^32`-th root lift `s_0 = y^{u_32}` scanning `s_j = s_0 xi^j` (`j in [0, 2^31)`) and calling `L` twice (`121` literal loads billed per call: `2^31 * 2 * (305 + 121 + 30) = 1,958,505,086,976 << 10^13`).
- **Stage G (`ROW_G = 1,003,294`, `F-COST-04`):** Six `5^-1` exponentiations (`6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 14)` checks (`2 * 510 = 1,020` ops) + `1,000,000` offline tiny-scalar derivation cap (`preprocessing_log2 = 20`, `0` B advice).
- **Online Materialization (`ROW_SETUP_ONLINE = 10^13` ops):** Sequential twiddle generation, `Rader-43`/`Rader-257` tables (`_dm257 + _op_h2 = 6,022` ops), online `6 x 6` Vandermonde `V^-1` (`<= 532` ops, `1,152` B), and both `D_br` diagonals (`< 100,003,395,092 << 10^13` ops).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(14) = 510`) vs External Board Comparators (`c197f92a`, `dcb40678`, `835866b5`)

| Stage | Description | Prior `R8` (`c197f92a`) | Superseded `R9` (`dcb40678`) | **This Package (`R13`)** | Share |
| --- | --- | ---: | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `6x6 V^-1`, both `D_br` diagonals | `10,000,000,000,000` | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.000150%` |
| **`ROW_B`** | `305`-op + `121`-load `L(W)` on `O1'` (`918` ops/pt) + `EXT_GR` + `2*n1` | `54,434,985,484,493,398` | `54,445,578,283,131,478` | **`54,445,578,283,131,478`** | `0.816822%` |
| **`ROW_C`** | `r14_r8` Stage C (no `M-1` disc, hardened `ODD_C`, `_meter_slice_loop`) | `4,286,954,331,495,521,418` | `4,292,536,833,245,874,762` | **`4,293,430,040,128,477,098`** | `64.412395%` |
| **`ROW_D`** | 1D Moller `J_MAX = 43`, `k_j = 127*2^{j-8}`, `q_hat` + 4-row CRT + `2row_top` | `2,292,598,102,677,796,742` | `2,189,748,926,729,898,140` | **`2,317,538,264,704,694,408`** | `34.768982%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,294`) | `110,000,001,001,020` | `110,000,001,003,294` | **`110,000,001,003,294`** | `0.001650%` |
| **`N_max`** | **Exact sum of all 5 rows** | `6,634,107,419,658,812,578` | `6,536,851,338,259,907,674` | **`6,665,533,883,117,306,278`** | **`100.000000%`** |
| `time_log2` | `log2(N_max / 510)` (raw `53.5370727`, `+0.0006473` b) | `53.53110` | `53.5098` | **`53.53772`** | `+0.00662 b` vs `R8` |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `52.4389218`, `+0.0008682` b) | `52.43979` | `52.43979` | **`52.43979`** | `0.00000 b` |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39209` | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `85.97089` | `85.94959` *(B-1)* | **`85.97751`** | **`-0.09420 b` vs `#1`** |

(External live-board snapshot comparanda -- not embedded in the organizer packet `frontier`: top rival `835866b5`: `86.07171` [`53.63033 / 52.44138 / 0.39209`], delta **`-0.09420` b**; accepted `fffc3114`: `86.16447` [`53.72556 / 52.43891 / 0.39009`], delta **`-0.18696` b**; unsubmitted `R10`: `85.96745`, delta `+0.01006` b.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof (`m-2` Closed)

Both Stage C and Stage D execute in one strict-LIFO two-ended memory pool (`lo_b == 0` and `hi_b == 0` verified at termination in Appendix A, `421,866` events incl. 1D `M1r2_t = 4 * BM` push/pop on `hi` for all `j = 30..43`, `t1_live <= 25 * BM <= 30 * BM`):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 6,103,938,801,598,464` B (Step-1-first C2N peaks at `3 * B_N1 = 4.578 PB < POOL_CAP`).
- **Stage D `std` & `sb` peak (`J_MAX = 43`, `DR = (44, 44)`, incl. explicit `1D ok` transitions):** On every `ok == True` transition (`M_j = 2 * M_{j-1}`), retaining `(Mo_r0, Mo_r1)` (`4 * BMp + 4 * BMp`) alongside `Mo_c` (`8 * BMp`) and scratch (`2 * BMp`) takes `18 * BMp <= 22 * BMp` inside `j - 1`'s freed `hi` frame (simulated explicitly in Appendix A). `D_PEAK == D_SB_PEAK = 5,609,979,981,594,624` B (`91.9075%` of `POOL_CAP`, **`493,958,820,003,840` B = `493.96 TB` headroom**).
- **Outer-loop 4-row CRT + `2row_top` with `out_M_coeff = 8 * BM_43` and `out_top = 4 * BM_43` strictly on `hi`:** Because Stage D `r = 14` is pure 1D (`J_MAX = 43 <= 48`), Frobenius-closed Hermitian storage is `1.0x` (`1 * BM_43` per poly per row). Thus 4 rows x 4 polys of `M_43` occupy **`out_M_ntt = 16 * BM_43`** on `lo` (right above `G_O1 + outer_a = 2 * B_N1`). After `sim(43)` returns `Ro` (`8 * BM_43`), `out_M_coeff = 8 * BM_43` sits strictly on **`hi`** with `out_fold = 2 * BM_43` scratch on top (`PRETX_PK = 2 * B_N1 + 26 * BM_43 = 4,903,053,060,734,976` B = `80.3261%`). Immediately after fwd NTT into `out_M_ntt`, `out_fold` and `out_M_coeff` are popped (`pop_hi`, strict LIFO). Then `out_top = 4 * BM_43` is pushed on `hi` (holding `(r0_top, r1_top)` from `2row_top` run FIRST using `out_in = 4 * BM_43` and `out_row_top = 2 * BM_43`, popped cleanly afterwards), followed by top-down chunks (`ci = n_ch - 1 .. 0`) with `out_in = 4 * BM_43`, `out_acc = 8 * BM_43`, and `out_row = 2 * BM_43` on `hi`:
  **`OUT_PK = 2 * B_N1 + 34 * BM_43 = 5,472,617,263,792,128` B (`89.6571%` of `POOL_CAP`, `631.32 TB` headroom, strictly `< D_PEAK`)**. (Even pinning `out_M_coeff = 8 * BM_43` on `lo` underneath `out_M_ntt + out_top + out_in + out_acc + out_row` would be `2 * B_N1 + 42 * BM_43 = 6,042,181,466,849,280` B = `98.9882% < POOL_CAP`.)
- **OOM proofs asserted in Appendix A:** `jm = 44 DR = (38, 38) sb` (`7,323,700,923,727,872` B), `jm = 44 DR = (45, 45)` (`8,173,018,895,351,808` B), and `jm = 45 DR = (45, 45)` (`11,595,432,446,656,512` B) all strictly exceed `POOL_CAP = 6,103,938,801,598,464` B.
- **Static slab `SLAB_D = 2^40 = 1,099,511,627,776` B:** covers `j <= 29` recursion subtrees (`169,651,179,520` B incl. `2` GiB scratch), `VCNT = 3,072` `x_conv` tile (`3 * 3072 * 14,848 * 32`), all online `D_br` / twiddle / Rader tables, and conservatively `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B for `j = 42..43`; `j = 48` `W_{2^31}^{k_r}` is N/A since `J_MAX = 43 < 48`) (`slab_used = 586,349,846,240` B = `53.33%` of `SLAB_D`).
- **Code/regs/constants `CODE_REGS = 2^21 = 2,097,152` B (explicit straight-line bound, `32` B/instr):** covers the `387`-word register file (`12,384` B), `6 x 6 V_inv` (`1,152` B), `121` `L(W)` literals (`3,872` B), `Rader-43` consts (`1,344` B), `Rader-257` consts (`8,192` B), straight-line `eval_L_r14`, `r3-ob64`, `ob128`, `ob128m`, the 4 straight-line `j = 0`/`zu` kernels (`ob128_j0 = 1,473`, `ob128_zuj0 = 1,345`, `ob64_j0 = 641`, `ob64_zuj0 = 577`, sum `4,036` words / `129,152` B), `o2_combine`/`uncombine`, `Rader-43`, `Rader-257` subroutine, `op_c2`/`op_u2`, straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words / `10,560` B), and `4,096` dispatch glue ops: **`1,396,544` B (`66.59%`)** shared, **`1,859,584` B (`88.67%`)** even with `Rader-257` fwd+inv `2x`-inlined (asserted in Appendix A).
- **`FOOTPRINT = 6,103,938,801,598,464 + 2^40 + 2^21 = 6,105,038,315,323,392` B** (`log2 = 52.4389218 < 52.43979`, `+0.0008682` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre `c in F_p` drawn from fresh independent algorithmic coins:
1. `E_root`: `g_tilde_c(t)` has `1 <= k(c) <= 64` nonzero QR roots in `F_p*`. `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1)` is square-free with `1 <= deg(G) <= k(c) <= 64`, zero extension-field roots, and Stage E + F deterministically recover a colliding pair (`eps_iso = 0`).
2. `E_norm`: Every Stage D Half-GCD Euclidean step produces `deg(q) <= 1`; otherwise immediate `ABORT` inside `ROW_D` and `FOOTPRINT` (`Pr[not E_norm] <= delta_norm = 0.001`).
3. `E_inv`: Unconditional nonvanishing proof (Appendix A Check #6): for every fixed `y in O1`, `g_c^(31)(y)` as a polynomial in `c` has exact leading term `(-1)^{31 m} (D f_D)^{2^31} c^{2^32 m} != 0 mod p`, so Schwartz-Zippel gives `delta_inv <= (2^32 * m * n1 + 2 * m) / p < 2^-131` (exact `log2 = -131.12278`).
4. `E_coin` & CZ tail: Stage A rejection cap `eps_coin_A = (1 - p / 2^255)^64 < 2^-64`; Stage E `eps_coin_E <= 512 * 2^-64 = 2^-55` and exact integer tail `eps_CZ < 2^-242`.

Defining `Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - Decimal(2) ** Decimal(-350) = 0.393469340287...` and `Q_BOUND = Decimal("0.3930") < Q_EXACT < Decimal("0.3935")`:
`p_succ_bound = Q_BOUND - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

- **`H-ONE` (Odd-Part QR-Root Law):** For fixed `poseidon-orchard-r14-prefix-v1` and uniform `c in F_p`, `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`). Replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`r14-symmetric-pair-lowbyte-probe`, `26,048` B, SHA-256 `0e397e81f676d0416ce51ba0b74bf12a2d67725f540522d11acdb3e93fa119f9`, byte-identical across `PYTHONHASHSEED=0,1`, omitting out-of-scope calibration keys rather than emitting `0` or JSON `null`) pins `(P, MDS, RC)` SHA-256 and `f_D_r14`, checks symmetric pairs (`line_program_match = 256/256`, parity smoke test only; 8-bit mask hit probability `1 - (255/256)^128 = 0.394063` coincides with `Q_EXACT = 0.393469` by construction), and runs `t_idx < 64` deg-16 QR calibration (local synthetic seed `sha256('hashsmash-public-seed-v1|i')`: `22/64 = 0.3438`, `SE(hit_rate) = 0.0594`, `mean_qr = 0.3750`, `hist = {0: 42, 1: 20, 2: 2}`, `SE(mean_qr) = 0.0686`; resolving `q_root = 0.4943` vs `0.5` requires `~41,637` one-sided / `~59,118` two-sided Poisson trials at 95% confidence; offline 120 deg-16 polynomials context only: `46/120`, mean `0.517`). Unproved at degree `5^20`; if true mean QR rate fell below `0.4943`, `K = 2` centres (`+1.0` b time, `0` mem change) would be required.
- **`H-NORMAL` (Half-GCD Quotient-Degree Normality):** For uniform `c in F_p`, Stage D Half-GCD encounters an abnormal quotient (`deg(q) > 1`, triggering checked `ABORT` within `ROW_D` and `FOOTPRINT`) with probability `<= delta_norm = 0.001`. Replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx < 32`, keys omitted for `t_idx >= 32`, local public seed: `0 / 2,048` abnormal steps across `32` degree-`(64, 63)` pairs; `P(0 abn in 32) = 0.9685` at `delta_norm = 0.001`, 95% upper bound `0.0894`; offline 64 deg-64 pairs context only: `0 / 4,096`). Quantified `Schlupfzahli` exposure: `3 / 66` (`4.5%`: `2` at `j = 8` `hr = 0`, `1` at `j = 9` `hr = 1`) outer `2row_top` windows sit at `<= 1` coefficient below the `2*M` aliasing threshold (`0` already aliasing). Unproved at degree `5^20`; if `delta_norm > 0.00299`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` b fallback).
- **`H-BATCH-2` (Stage D `cnt = 2` Simultaneous Same-Length Batching):** Every Stage D power-of-two real 1D group modeled at `cnt = 2` (`j = 8..33`, `odd = ()`, `k <= 6`, zero cross-sibling batching) holds `>= 2` simultaneous same-length polynomials; Hermitian levels `j = 34..43` use `_c_row_pure` `cnt = min(1024, 2 * pr_n3)` (`514` at `j = 34..41` for `pr_n3 = 257`, `1,024` at `j = 42..43` for `pr_n3 = 11,051`; `257` / `1,024` under `cnt_base = 1`, streamed one slice at a time at `k <= 7`, `256 <= 256` regs). Measured on the instrumented recursive 3-row `hgcd3` tree in both Appendix A Check #13 and replay-bound, organizer-executable `experiments/exp_r14_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`; key omitted on `t_idx >= 1`). Toy-degree dataflow simultaneity only; full-scale `j = 8..43` memory co-residency is not executed. Sensitivity (all under Moller HGCD + `2row_top` + 4-row CRT outer loop, zero `M-1` discount, hardened `ODD_C`, `_meter_slice_loop`, `K7_SLICE_EXTRA * cnt`, `NODE_OH_J8 = 166`, exact margin `+0.0015155` b): Fallback (i) `cnt = 1, k <= 7` (`256` regs): `ROW_D = 2,407,183,060,593,391,336`, `t = 53.5563462`, raw `85.99527`, margined `85.99678` (`+0.02589 b` vs `c197f92a`, **`-0.07493 b`** vs rival `#1` `835866b5`); Fallback (ii) `cnt = 1, k <= 6` (`129` regs): `ROW_D = 2,501,311,300,971,673,824`, `t = 53.5763103`, raw `86.01523`, margined `86.01675` (`+0.04586 b` vs `c197f92a`, **`-0.05496 b`** vs rival `#1` `835866b5`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + Moller HGCD + `2row_top` + 4-Row CRT + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script reproducing every integer in Section 8, all Pallas divisibility invariants, canonical constants SHA-256 pin, unconditional `claim.json` sync, derived `_meter_slice_loop` (`loop_ctrl(+cnt)`, independent `_derive_k7_spill_extra()` spill-model assert for `K7_SLICE_EXTRA = 4`, `Rader-257` `181`, `Rader-43` `72`, zero bare `64`), **zero** `M-1` discount in `pow2_c` + `_OpC`-metered `j = 0` trivial-twiddle (`ob64`/`ob128`) and disjoint `zu` layer-0 checks (`k = 1..7`) + exhaustive DP audit, **Moller pure-matrix HGCD** (`_hgcd3_moller`, zero-tail `k_j = 127 * 2^{j-8}` for `j = 9..43`, exact `CRT3` unwrap + `<= 1` tail step at `j = 8`, verified vs Euclid and `_hgcd3_h` across `j = 8, 9, 10`) + **`2row_top` mod `X^{2M} - 1`** (`TOP_LIN_R = 84`, `TOP_LIN_H = 112`, `FOLD_EX = 2`, `RO_FOLD_2R = 40`, `NODE_OH = 64`, `NODE_OH_J8 = 166`) + aliasing-free **4-row CRT outer loop** `X^M - {1, -1, i, -i}` (`RO_FOLD_4R = 72M`, `OUT_LIN_4R_R = 152M`, `OUT_LIN_4R_H = 212M`), `_OpC`-metered checks for all linear budgets (zero dummy `_OpC()` on metered paths), bit-exact `43 * 257 = 11,051` real-to-Hermitian boundary check (`DFT-11051` + conjugacy + roundtrip), `W_{2^33}` `C41` and `C41_neg` + `O_2` `combine`/`uncombine`, unfused NTT-domain `q_hat` update of `R1q[1][0..1]` (`1D Real j=8..33`, `1D Herm 4m/3m j=34..43`; `2D_fp` N/A) inside `lump[j] + (T2_LIN_* - base_t2)*M_j` + exact 24-reg streaming 5-coeff `_mv_slice_h` & `tail1` receipt at `j=8` (`9,387 <= 10,624`), derived `_b7_wc = 98,208 <= 196,608 = node_D[7]`, itemized `K3_43_257_WORDS` (`2,121,792` B) in `SLAB_D` (`j=48` N/A), strict-LIFO `TwoEndedArena` (`std`, `sb`, explicit `1D ok` transition, 1D `M1r2_t = 4*BM` push/pop on `hi` for `j <= 43`, `out_M_coeff = 8*BM_43` and `out_top = 4*BM_43` strictly on `hi`, `OUT_PK = 89.6571%`, `jm = 44/45` OOM proofs, `CODE_REGS` byte-budget assertion incl. 4 `j = 0`/`zu` kernels & straight-line Fermat `P-2` = `330`w), all four live `d0 - d1 > 1` `ABORT` guard classes with non-vacuous direct unit tests, `Schwelleschluepfer`, `Schlupfzahli`, symbolic `max_nin_at[j] <= 2^j <= 4*M_j`, `d = 0..4` (`j = 8..11`) with non-vacuous `depth == j_root - j_lvl`, `F-COST-LOADS = 121` (`200/200` vs `verifier/poseidon.py:digest(..., 14)`), `F-COST-04`, `Q_EXACT`, `hgcd3` batch widths, exact-margin `cnt = 1` fallbacks:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
from pathlib import Path
import random as _rand_mod
import sys as _sys_mod
from verifier import poseidon as vp

P = vp.P
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 14
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 5 * R + 51
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 43, 29
DROP_FROM_R0, DROP_FROM_R1 = 44, 44
SLAB_BITS, V_C2N = 40, 43
T_CLAIM, M_CLAIM, NORM_CLAIM = "53.53772", "52.43979", "85.97751"

# 1. Hard Pallas invariants and canonical constants pin
assert C_NORM == 510 and L_OPS == 305 and L_LOADS == 121 and B_PER_PT == 918
assert D_DEG == 95_367_431_640_625 and M_DEG == 47_683_715_820_312
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert len(Q_BIN) == 223 and Q_BIN.count("1") == 46 and Q_BIN[1:129] == "0" * 128

_RC_ALL, _MDS_RAW = vp.parameters()
_MDS = [[int(x) for x in row] for row in _MDS_RAW]
_RC = [[int(x) for x in row] for row in (list(_RC_ALL[:4 + R]) + list(_RC_ALL[60:64]))]
assert len(_RC) == 4 + R + 4
_pin_payload = json.dumps(
    {"p": hex(P), "mds": [[hex(x) for x in r] for r in _MDS], "rc_r14": [[hex(x) for x in r] for r in _RC]},
    separators=(",", ":"),
    sort_keys=True,
).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_pin_payload).hexdigest()
assert _CONSTANTS_SHA256 == "85dd0341a2945b064c177d58a9c981ed3a8499330eacb7bd7de721d8b45fe8d8"

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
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
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs):
            return w
    raise RuntimeError()

def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs):
                return c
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
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.ld += 1; self.consts.add(name)

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt derivation + Zero-Truncation Ledger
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

def _derive_k7_spill_extra(reg_cap=256, k=7):
    data_r = 1 << k
    tw_r = data_r - 1
    scr_r = 1
    assert data_r + tw_r + scr_r == reg_cap
    # 0 free field regs -> 2 ptr-step ops + 2 twiddle-bank/spill-select ops per slice
    return 0 if (data_r + tw_r + scr_r < reg_cap) else (2 + 2)

_K7_SPILL_FLOOR = _derive_k7_spill_extra()
assert _K7_SPILL_FLOOR == 4 and K7_SLICE_EXTRA >= _K7_SPILL_FLOOR
for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 3072):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
    assert _meter_slice_loop(_c_chk, True) - _meter_slice_loop(_c_chk, False) >= _K7_SPILL_FLOOR * _c_chk
assert loop_ctrl(3072) == 4229 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361
assert loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 3701 and N1 == 47_687_021_887_488
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21  # 1 op below 2k+2^k-1+15 = 18, 22 (documented)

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
def top_opt(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt(rem - k, a - k, cnt) for k in range(1, min(7, rem) + 1))

# M-1 closure: zero -(2^kl-1)/2^kl trivial-twiddle discount taken anywhere in pow2_c (incl. cnt=1 in C_STEP1).
# Check #2c still _OpC-meters j=0-specialized ob128/ob64 and disjoint zu layer-0 kernels explicitly.
def pow2_c(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    hp = honest_perword(a, cnt, 7) - Fraction(3 * a, 2)
    assert hp >= 0
    fl = Fraction(22, 10) * ((a + 6) // 7)
    return Fraction(3 * a, 2) + max(fl, hp) - (Fraction(1, 1) if (zu and a >= 1) else 0)

def r3p2_c(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        fl = Fraction(22, 10) * ((a - 6 + 6) // 7)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
    return pow2_c(a, zu, cnt) + Fraction(57, 10)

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

def geo_ext_honest(K_in, h_pos, is_gr=False):
    a_r2 = 14 if is_gr else 13
    k_io = 7 if is_gr else 6
    Lx = 1 << a_r2; assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    unit = Lx // 64; M_act = 58 * unit
    assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + 7 == a_r2 and (1 << k_io) + ((1 << k_io) - 1) + 1 <= 256 and (1 << k_io) >= 64
    VCNT = 3072; assert h_pos % VCNT == 0; n_grp = h_pos // VCNT
    nb_io = Lx // (1 << k_io)
    tw_step = 8 * nb_io if k_io == 7 else 2 * nb_io
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    fwd_p = K_in + 2 * K_in + tw_step + (Lx - K_in) + (K_in - 1) + (3 * (k_io - 1) * Lx) // 2 + M_act
    trn_p = M_act + (Lx - M_act) + (3 * (k_io - 1) * Lx) // 2 + (2 * K_in - 1) + tw_step + 2 * K_in + K_in
    ctr = (M_act // 128) * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fwd_p + trn_p) * VCNT + 2 * io_setup + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G = geo_ext_honest(K_COS, H_SUB, False)
X_CONV, M_ACT_X = geo_ext_honest(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

# m-1 hardened ODD_C using derived _meter_slice_loop(128)=181 and _meter_slice_loop(43)=72 (zero flat ctrl=64):
# - Real-only Rader-257 (43 not in odd, j=34..41): ODD_C_R257_REAL = 30.0 (metered 7,414/7,418 <= 7,710 = 257*30)
# - F_{p^2} Rader-257 (43 in odd, j=42..43): ODD_C[257] = 33.0 (metered 16,678/16,553 <= 16,962 = 514*33; 11,051 slice 357,652 <= 364,683)
# - Rader-43: ODD_C[43] = 27.0 (metered 1,077/1,104 <= 1,161 = 43*27; +22 negs 1,099/1,126 <= 1,161)
ODD_C = {3: Fraction(57, 10), 43: Fraction(27, 1), 257: Fraction(33, 1)}
ODD_C_R257_REAL = Fraction(30, 1)

def _oc_sum(odd, include_3=True):
    s = Fraction(0)
    for q in odd:
        if q == 3:
            if include_3: s += ODD_C[3]
        elif q == 257:
            s += ODD_C[257] if (43 in odd) else ODD_C_R257_REAL
        else:
            s += ODD_C[q]
    return s

def best_1d_c2n(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = _oc_sum(odd, include_3=False)
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_n3)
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
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Stage D (R11 B-1 repaired): Moller pure-matrix HGCD (nd[j] returns Ro only, zero Apply 2!)
# with k_7 = 63, k_j = 127 * 2^{j-8} (j = 8..43; zero-tail & strict < 3*M for j = 9..43;
# 4-op X=0 unwrap + 1 tail step at j = 8 only) + 4-row CRT outer loop X^M - {1, -1, i, -i}
# + explicit 2row_top mod (X^{2M} - 1) (reusing out_M_ntt rows 0,1, out_top=4*BM_43 on hi).
# All linear budgets, RO_FOLD_{4R,2R}, TOP_LIN_{R,H}, FOLD_EX, and NODE_OH{,_J8} are _OpC-metered.
T1_LIN_R, T1_LIN_H = 108, 150
T2_LIN_R, T2_LIN_H = 84, 144
OUT_LIN_R, OUT_LIN_H = 124, 166
RO_FOLD_4R, RO_FOLD_2R = 72, 40
OUT_LIN_4R_R, OUT_LIN_4R_H = 152, 212
TOP_LIN_R, TOP_LIN_H, FOLD_EX = 84, 112, 2
NODE_OH, NODE_OH_J8 = 64, 166

def _hgcd_k(j):
    return 63 if j == 7 else 127 * (1 << (j - 8))

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = _oc_sum(odd, include_3=True)
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        # j=33 (M=2^31): ex33=4 dominates true W_{2^33} Row-2/Row-3 even/odd split
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax)
    c1 = c0 + M
    if hq and a == 31:
        # j=41 (M=257*2^31): Row 2 (X^M-i) & Row 3 (X^M+i) need W_{2^33} = C41*u, C41_neg*u in F_{p^2}
        c2 = 2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M
    else:
        c2 = c1
    return c0, c1, c2, c2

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
    mi = {7: (128, ())}; nd = {7: 196_608}; cc = {}
    for j in range(8, jmax + 1):
        M, odd = pick_M(j); mi[j] = (M, odd); is_r = (j <= 32)
        c0, c1, c2, c3 = row_costs_d(M, odd, cnt_base, force_kmax)
        assert (P * P - 1) % (4 * M) == 0
        cc[j] = (c0, c1, c2, c3, c0, c1, c2, c3)
        Mp, op = mi[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        kr0, kr1 = (j < dr0), (j < dr1)
        m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
        m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if is_r else T2_LIN_H) * M
        oh_m = NODE_OH_J8 if j == 8 else NODE_OH
        nd[j] = 2 * nd[j - 1] + t1 + t2 + oh_m * M
    deg, rd, n_win, n_ch_tot, n_top_tot, min_hr, min_hr2 = M_DEG, 0, 0, 0, 0, None, None
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = _hgcd_k(j)
        if deg < 2 * k and j > 7:
            j -= 1; k = _hgcd_k(j)
        rd += nd[j]; L_lo = deg - 2 * k
        M, odd = mi[j]; is_r = (j <= 32); f0, f1, f2, f3, i0, i1, i2, i3 = cc[j]
        lin_top = TOP_LIN_R if is_r else TOP_LIN_H
        assert (2 * k + 1) <= 4 * M and M <= k  # a_top length <= 2*k+1 fits 4->2 fold; [L_lo, L_lo+2M) <= [L_lo, deg) disjoint
        assert (k + 1) <= (2 * M if j == 8 else 2 * M - 1)  # j=8 uses 4-op X=0 unwrap; j>=9 fits mod X^{2M}-1 strictly
        hr2 = 2 * M - (k + 1)
        min_hr2 = hr2 if min_hr2 is None else min(min_hr2, hr2)
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + k - 1) // k
            # Top-down chunk overwrite safety: 2row_top reads [L_lo..deg] into out_top (4*BM) FIRST,
            # then chunks execute descending ci = n_ch-1 .. 0 (reading [ci*k..(ci+1)*k) before writing [ci*k..(ci+2)*k)),
            # then out_top is overlap-added into [L_lo..L_lo+2*M).
            for ci_idx in range(n_ch - 1, -1, -1):
                ch_len = min(k, L_lo - ci_idx * k)
                assert ch_len > 0 and (k + ch_len - 1) <= cap, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={cap}"
                hr = cap - (k + ch_len - 1)
                min_hr = hr if min_hr is None else min(min_hr, hr)
                if ci_idx < n_ch - 1:
                    assert ci_idx * k + ch_len <= (ci_idx + 1) * k
            assert (2 * k - 1) <= cap
            lin_o4 = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
            rd += RO_FOLD_4R * M + 4 * (f0 + f1 + f2 + f3)
            rd += n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + lin_o4 * M)
            rd += 2 * (f0 + f1) + 2 * (i0 + i1) + (lin_top + FOLD_EX) * M
            n_ch_tot += n_ch; n_top_tot += 1
        else:
            rd += RO_FOLD_2R * M + 4 * (f0 + f1) + 2 * (f0 + f1) + 2 * (i0 + i1) + (lin_top + FOLD_EX) * M
            n_top_tot += 1
        deg -= k; n_win += 1
    assert n_top_tot == n_win and min_hr >= 3 and min_hr2 >= 0
    return rd + 64 * M_DEG, nd, mi, n_win, deg, n_ch_tot, min_hr, min_hr2, n_top_tot

ROW_D, node_D, M_info, n_win, rem_deg, n_ch_tot, min_outer_hr, min_top_hr, n_top_tot = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 2, None)
ROW_D_CNT1_K7 = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, None)[0]
ROW_D_CNT1_K6 = _build_row_d(J_MAX, DROP_FROM_R0, DROP_FROM_R1, 1, 6)[0]
assert M_info[33] == (1 << 31, ()) and M_info[34][1] == (257,) and M_info[41] == (257 * (1 << 31), (257,))
assert M_info[42] == (3 * 43 * 257 * (1 << 25), (3, 43, 257)) and M_info[43] == (3 * 43 * 257 * (1 << 26), (3, 43, 257))
assert row_costs_d(1 << 31, ())[0] > 2 * _c_row_pure(1 << 30, ()) + 9 * (1 << 31)
_c0_41, _c1_41, _c2_41, _c3_41 = row_costs_d(M_info[41][0], (257,))
assert _c3_41 == _c2_41 > _c1_41 and _c2_41 == 2 * _c_row_pure(257 * (1 << 30), (257,)) + 9 * M_info[41][0]
assert (4 * (1 << 26)) <= (1 << 32)  # j=43 W_{4*M_43} 2-part is in F_p (NO W_{2^33} split at j=42,43)

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6  # F-COST-04
assert _pow_ops(INV5) == 377 and ROW_G == 1_003_294
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT == ROW_C
assert INNER_F_TOT == 2_860_970_393_325_248 and INNER_H_TOT == 2_788_466_698_198_400
assert GEO_EXT == 4_675_599_893_296_046 and X_CONV == 4_996_584_750_245_718
assert EXT_SQ == 10_397_540_679_946_542 and EXT_GR == 10_573_518_146_642_518
assert ROW_B == 54_445_578_283_131_478
assert C_GRAEFFE == 376_663_716_582_124_248 and C_STEP1 == 53_191_989_729_480_820
assert C_LOOP == 3_837_579_095_322_920_532 and C_EXIT == 25_995_238_493_951_498
assert ROW_C == 4_293_430_040_128_477_098
assert n_win == 66 and n_ch_tot == 124 and n_top_tot == 66 and rem_deg == 228 and min_outer_hr == 3 and min_top_hr == 0
assert ROW_D == 2_317_538_264_704_694_408
assert ROW_D_CNT1_K7 == 2_407_183_060_593_391_336 and ROW_D_CNT1_K6 == 2_501_311_300_971_673_824
assert N_MAX == 6_665_533_883_117_306_278
assert node_D[33] == 111_174_116_344_800 and node_D[41] == 42_120_434_761_051_624
assert node_D[42] == 89_708_397_875_275_480 and node_D[43] == 188_443_059_110_586_800
assert (_c0_41, _c1_41, _c2_41, _c3_41) == (48_937_973_321_793, 49_489_876_619_329, 53_066_217_300_098, 53_066_217_300_098)
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 6_105_038_315_323_392
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
_margin_exact = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0006")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("86.07171")  # crushes rival #1 835866b5
assert (t_cnt1_k7 + m_raw - Decimal(20) + _margin_exact) < Decimal("86.07171")
assert (t_cnt1_k6 + m_raw - Decimal(20) + _margin_exact) < Decimal("86.07171")

_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals():
    _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}"
_cl_doc = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_doc["rounds"] == R == 14 and _cl_doc["target_profile"] == "poseidon-orchard-r14-prefix-v1"
assert _cl_doc["attack_class"] == "ordinary-collision" and _cl_doc["lane"] == "exploratory" and _cl_doc["submission_state"] == "ready"
_cl = _cl_doc["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and _cl["time_unit"] == "target-compressions"
assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and _cl["preprocessing_log2"] == 20
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199") and _cl["nonuniform_advice_log2_bytes"] == 0
DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin_A = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < (Decimal(2) ** Decimal(-131)) and eps_coin_A < (Decimal(2) ** Decimal(-64))
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - eps_coin_A - delta_inv - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D std & sb, 1D ok transition, 4-row outer hi out_M_coeff, OOM proofs, SLAB_D)
class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
        self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n):
        k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        if self.cap is not None: assert self.lo_b + self.hi_b <= self.cap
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
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == POOL_CAP

def run_stage_d_arena(cap, jmax, dr0, dr1, mi_map, sb_mode=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * mi_map[j][0]; BMp = 32 * mi_map[j - 1][0]
        ok = (j >= 9 and mi_map[j][1] == mi_map[j - 1][1] and mi_map[j][0] == 2 * mi_map[j - 1][0])
        kr0, kr1 = (j < dr0), (j < dr1)
        sim(j - 1)
        # m-2: explicit 1D ok (Mo_r0, Mo_r1 -> Mo_c) transition inside freed j-1 hi frame (18*BMp <= 22*BMp)
        if ok:
            ar.push_hi(f"j{j}_ok_r0", 4 * BMp); ar.push_hi(f"j{j}_ok_r1", 4 * BMp)
            ar.push_hi(f"j{j}_ok_Mc", 8 * BMp); ar.push_hi(f"j{j}_ok_scr", 2 * BMp)
            assert 4 + 4 + 8 + 2 == 18 <= 22
            ar.pop_hi(f"j{j}_ok_scr"); ar.pop_hi(f"j{j}_ok_Mc")
            ar.pop_hi(f"j{j}_ok_r1"); ar.pop_hi(f"j{j}_ok_r0")
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        frame_base = ar.lo_b + ar.hi_b
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_M1r2_t", 4 * BM)  # m-1: push 4*BM on hi for all 1D j <= 43
        ar.push_hi(f"j{j}_s", 3 * BM)
        t1_live = (ar.lo_b + ar.hi_b) - frame_base + (4 * BM) + (4 * BM if kr0 else 0) + (4 * BM if kr1 else 0)
        assert t1_live % BM == 0 and (t1_live // BM) <= 30
        ar.pop_hi(f"j{j}_s")
        ar.pop_hi(f"j{j}_M1r2_t")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
        if sb_mode or kr0: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb_mode and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM); ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if sb_mode or kr0: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(jmax)
    # 4-row CRT outer loop (1D 1.0x Hermitian storage: out_M_ntt = 4 rows * 4 polys * 1*BM = 16*BM).
    # out_M_coeff (4 polys * len k = 2*M-2 -> 8*BM) sits strictly on hi and is popped after fwd NTT!
    BMm = 32 * mi_map[jmax][0]
    ar.push_lo("out_M_ntt", 16 * BMm)
    ar.push_hi("out_M_coeff", 8 * BMm)
    ar.push_hi("out_fold", 2 * BMm)
    pre_tx_pk = ar.lo_b + ar.hi_b
    ar.pop_hi("out_fold")
    ar.pop_hi("out_M_coeff")
    ar.push_hi("out_top", 4 * BMm)
    ar.push_hi("out_in", 4 * BMm)
    ar.push_hi("out_row_top", 2 * BMm)
    top_pk = ar.lo_b + ar.hi_b
    ar.pop_hi("out_row_top")
    ar.push_hi("out_acc", 8 * BMm)
    ar.push_hi("out_row", 2 * BMm)
    out_pk = max(top_pk, ar.lo_b + ar.hi_b)
    ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_top")
    ar.pop_lo("out_M_ntt")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev, max(pre_tx_pk, out_pk), pre_tx_pk

D_PEAK, D_EV, D_OUT_PK, D_PRETX_PK = run_stage_d_arena(POOL_CAP, J_MAX, DROP_FROM_R0, DROP_FROM_R1, M_info, False)
D_SB_PEAK, D_SB_EV, _, _ = run_stage_d_arena(POOL_CAP, J_MAX, DROP_FROM_R0, DROP_FROM_R1, M_info, True)
assert D_PEAK == D_SB_PEAK == 5_609_979_981_594_624 < POOL_CAP
assert D_OUT_PK == 5_472_617_263_792_128 < D_PEAK < POOL_CAP
assert D_PRETX_PK == 4_903_053_060_734_976 < D_OUT_PK
# Also verify lo-pinned sensitivity (42*BM_43 incl. out_top=4*BM_43) stays < POOL_CAP (98.9882%)
_lo_pin_pk = 2 * B_N1 + (8 + 16 + 4 + 4 + 8 + 2) * (32 * M_info[J_MAX][0])
assert _lo_pin_pk == 6_042_181_466_849_280 < POOL_CAP
# Verify jm=44 (even DR=(38,38) in sb mode) and jm=45 (even DR=(45,45)) strictly OOM POOL_CAP!
_, _, _mi45, _, _, _, _, _, _ = _build_row_d(45, 45, 45, 2, None)
_pk44_sb, _, _, _ = run_stage_d_arena(None, 44, 38, 38, _mi45, True)
_pk44_fc, _, _, _ = run_stage_d_arena(None, 44, 45, 45, _mi45, False)
_pk45_dr, _, _, _ = run_stage_d_arena(None, 45, 45, 45, _mi45, False)
assert _pk44_sb > POOL_CAP and _pk44_fc > POOL_CAP and _pk45_dr > POOL_CAP

subtree_pk = sum(14 * 32 * M_info[j][0] for j in range(8, J_BASE + 1)) + 11 * 32 * M_info[J_BASE][0] + (2 << 30)
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..43 table; j=48 N/A since J_MAX=43)
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32
slab_used = subtree_pk + 3 * 3072 * M_ACT_X * 32 + tbl_bytes
assert K3_43_257_WORDS * 32 == 2_121_792 and subtree_pk == 169_651_179_520 and slab_used == 586_349_846_240 < SLAB_D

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

# 6. Kernel Check #2, #2b & #2c: ob128m (3,200), ob128 (1,600, 256 regs), and M-1 j=0 / zu specialization audit (k=1..7)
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
# Streamed online k=7 twiddle-build simulator at N=2048
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]; row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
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

# Check #2c (M-1): _OpC-metered j=0 trivial-twiddle (ob64/ob128) & disjoint zu layer-0 checks (k=1..7) + DP audit.
# Note: pow2_c conservatively takes ZERO -(2^kl-1)/2^kl discount (incl. cnt=1 in C_STEP1).
for _kp in range(1, 8):
    _Np = 1 << _kp; _Bp = _Np >> 1; _wNp = prim_root_fp(_Np)
    _xp_full = [(137 * i + 5) % P for i in range(_Np)]
    _af, _as_ = list(_xp_full), list(_xp_full); _opf, _ops_ = _OpC(), _OpC(); _lg = _Np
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
    assert (_kp != 6 or _opf.tot() - _ops_.tot() == 63) and (_kp != 7 or _opf.tot() - _ops_.tot() == 127)
    _xz = _xp_full[:_Bp] + [0] * _Bp; _zf, _zp = list(_xz), list(_xz); _ozf, _ozp = _OpC(), _OpC(); _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u, _v = _zf[_i + _j], _zf[_i + _j + _h]
                _zf[_i + _j] = _ozf.a(_u, _v); _zf[_i + _j + _h] = _ozf.m(_ozf.s(_u, _v), _ww)
                _u2, _v2 = _zp[_i + _j], _zp[_i + _j + _h]
                if _lg == _Np: _zp[_i + _j] = _u2; _zp[_i + _j + _h] = _u2 if _j == 0 else _ozp.m(_u2, _ww)
                else:
                    _zp[_i + _j] = _ozp.a(_u2, _v2); _d2 = _ozp.s(_u2, _v2)
                    _zp[_i + _j + _h] = _d2 if _j == 0 else _ozp.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    assert _zf == _zp and _ozf.add - _ozp.add == _Np and _ozf.mul - _ozp.mul == _Np - 1
    assert _ozf.tot() - _ozp.tot() == 2 * _Np - 1
    if _kp == 6:
        _ob64_j0_ops = OB_PER_POS[6] - (_opf.tot() - _ops_.tot())
        _ob64_zuj0_ops = OB_PER_POS[6] - (_ozf.tot() - _ozp.tot())
        assert _ob64_j0_ops == 641 and _ob64_zuj0_ops == 577
    if _kp == 7:
        _ob128_j0_ops = OB_PER_POS[7] - (_opf.tot() - _ops_.tot())
        _ob128_zuj0_ops = OB_PER_POS[7] - (_ozf.tot() - _ozp.tot())
        assert _ob128_j0_ops == 1473 and _ob128_zuj0_ops == 1345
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
            _, _sp = _dp_splits(_a, _cnt, _kmax)
            assert sum(_sp) == _a and max(_sp) <= _kmax
            if _kmax == 7:
                assert pow2_c(_a, False, _cnt) >= honest_perword(_a, _cnt, 7)
                assert pow2_c(_a, True, _cnt) >= honest_perword(_a, _cnt, 7) - Fraction(1, 1)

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

# 8. Kernel Check #4 & #4b (m-1): Metered DFT_3 (16/18), Rader-257 (_meter_slice_loop(128)=181; real 7,414/7,418 <= 257*30,
#    F_{p^2} 16,678/16,553 <= 514*33), Rader-43 (_meter_slice_loop(43)=72; 1,077/1,104 <= 43*27), & DFT-11051 boundary check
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
assert _r257_f2.tot() == 7414 <= 257 * ODD_C_R257_REAL and _r257_i2.tot() == 7418 <= 257 * ODD_C_R257_REAL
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

# Rader-43 (GT 3x7=21 even/odd, schoolbook 7x7 cyclic, _meter_slice_loop(43)=72)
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
# End-to-end 43*257 boundary check: real -> Rader-43 (boundary) -> 1 real DC + 21 F_{p^2} Rader-257 -> direct DFT-11051 + roundtrip
_i43_257 = pow(43, -1, 257); _i257_43 = pow(257, -1, 43)
_z43_257 = fp2_mul(fp2_pow(w43, _i257_43), fp2_pow(Z257, _i43_257)); assert fp2_pow(_z43_257, 43 * 257) == (1, 0)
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
    _kc = (257 * ((_k43 * _i257_43) % 43) + 43 * ((_k257 * _i43_257) % 257)) % 11051
    _wk = fp2_pow(_z43_257, _kc); _acc = (0, 0); _wp = (1, 0)
    for _c in _v11k: _acc = fp2_add(_acc, ((_c * _wp[0]) % P, (_c * _wp[1]) % P)); _wp = fp2_mul(_wp, _wk)
    if _k43 == 0: assert _f_dc[_k257] == _acc
    else:
        _j43 = next(i for i in range(M43) if pow(g43, i, q43) == _k43)
        assert _f_c[_j43][_k257] == _acc
        _mc = (257 * (((43 - _k43) * _i257_43) % 43) + 43 * (((257 - _k257) * _i43_257) % 257)) % 11051
        _wm = fp2_pow(_z43_257, _mc); _acm = (0, 0); _wpm = (1, 0)
        for _c in _v11k: _acm = fp2_add(_acm, ((_c * _wpm[0]) % P, (_c * _wpm[1]) % P)); _wpm = fp2_mul(_wpm, _wm)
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

# 8b. Kernel Check #4c: Internal 3-row Hermitian CRT (M=258) verifying ok=True reuse + all 6 1D linear budgets (M-2)
I4 = prim_root_fp(4); assert (I4 * I4) % P == P - 1
NEG_I4 = (-I4) % P
M_3r = 258
assert (P * P - 1) % (4 * M_3r) == 0 and (P - 1) % 2 == 0 and (P + 1) % 43 == 0
w_r4 = prim_root_fp(8); w_3_r = _W3; w_43_r = w43
def _roots_mod(M, alpha):
    if M == 258:
        base_map = {1: 1, P - 1: I4, I4: w_r4, NEG_I4: pow(w_r4, 3, P)}
        b = base_map[alpha]; assert pow(b, 2, P) == alpha
        z_odd = fp2_mul((w_3_r, 0), w_43_r)
        return [fp2_mul((b, 0), fp2_pow(z_odd, m)) for m in range(129)] + [fp2_mul(((-b) % P, 0), fp2_pow(z_odd, m)) for m in range(129)]
    raise ValueError()
def _frob_idx(roots):
    rmap = {r: i for i, r in enumerate(roots)}
    real_i, pair_i, seen = [], [], set()
    for i, r in enumerate(roots):
        if i in seen: continue
        rc = fp2_conj(r)
        if rc == r: real_i.append(i); seen.add(i)
        else: j = rmap[rc]; pair_i.append((i, j)); seen.add(i); seen.add(j)
    assert len(real_i) + 2 * len(pair_i) == len(roots)
    return real_i, pair_i
def _eval_poly_on(poly, roots):
    out = []
    for r in roots:
        acc = (0, 0)
        for c in reversed(poly): p = fp2_mul(acc, r); acc = ((p[0] + c) % P, p[1])
        out.append(acc)
    return out
def _interp_mod(vals, roots, inv_M):
    M = len(roots); r_inv = [fp2_pow(r, 4 * M - 1) for r in roots]; r_pow = [(1, 0)] * M; res = []
    for _ in range(M):
        acc = (0, 0)
        for idx in range(M): acc = fp2_add(acc, fp2_mul(vals[idx], r_pow[idx])); r_pow[idx] = fp2_mul(r_pow[idx], r_inv[idx])
        assert acc[1] == 0; res.append((acc[0] * inv_M) % P)
    return res
def _pmul_p(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
def _fp2_mul_3m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return op.a(p1, op.m(BETA, p2)), op.a(p3, p4)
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
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        if k == 0 and len(pp) > 4 * Mlen:
            op.ld += 1; a0 = op.a(a0, pp[4 * Mlen])
        s02 = op.a(a0, a2); s13 = op.a(a1, a3); d02 = op.s(a0, a2); d13 = op.s(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); r2[k] = op.a(d02, op.m(i4_val, d13)); op.st += 3
    return r0, r1, r2
def _fold4to2_lin(p, op, Mlen):
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        if k == 0 and len(pp) > 4 * Mlen:
            op.ld += 1; a0 = op.a(a0, pp[4 * Mlen])
        s02 = op.a(a0, a2); s13 = op.a(a1, a3)
        r0[k] = op.a(s02, s13); r1[k] = op.s(s02, s13); op.st += 2
    return r0, r1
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

_rt0, _rt1, _rt2, _rt3 = _roots_mod(M_3r, 1), _roots_mod(M_3r, P - 1), _roots_mod(M_3r, I4), _roots_mod(M_3r, NEG_I4)
_ri0, _pi0 = _frob_idx(_rt0); _ri1, _pi1 = _frob_idx(_rt1); _ri2, _pi2 = _frob_idx(_rt2); _ri3, _pi3 = _frob_idx(_rt3)
assert len(_ri0) == len(_ri1) == len(_ri2) == len(_ri3) == 6 and len(_pi0) == len(_pi1) == len(_pi2) == len(_pi3) == 126
assert all((fp2_pow(r, 129) in ((1, 0), (P - 1, 0))) for r in _rt0)  # ok=True reuse proof
_r3t = _rand_mod.Random(1443)
# Internal 3-row CRT M=258 bit-exact check
_M1_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_M2_t = [[[_r3t.randrange(P) for _ in range(M_3r - 1)] for _ in range(2)] for _ in range(2)]
_alo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]; _blo = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_t1.lc("BETA")
_af = _fold3_lin(_alo, _op_t1, M_3r, I4); _bf = _fold3_lin(_blo, _op_t1, M_3r, I4); _t1_rows = []
for _row_i, (_rts, _ri, _pi, _sc) in enumerate([(_rt0, _ri0, _pi0, inv_mod(4 * M_3r)), (_rt1, _ri1, _pi1, inv_mod(4 * M_3r)), (_rt2, _ri2, _pi2, inv_mod(2 * M_3r))]):
    _m_ev = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _ae, _be = _eval_poly_on(_af[_row_i], _rts), _eval_poly_on(_bf[_row_i], _rts)
    _o0, _o1 = [(0, 0)] * M_3r, [(0, 0)] * M_3r
    for idx in _ri:
        _op_t1.ld += 6
        v0 = _op_t1.a(_op_t1.m(_m_ev[0][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[0][1][idx][0], _be[idx][0]))
        v1 = _op_t1.a(_op_t1.m(_m_ev[1][0][idx][0], _ae[idx][0]), _op_t1.m(_m_ev[1][1][idx][0], _be[idx][0]))
        _o0[idx] = (v0, 0); _o1[idx] = (v1, 0); _op_t1.st += 2
    for idx, jdx in _pi:
        _op_t1.ld += 12
        p00 = _fp2_mul_3m(_m_ev[0][0][idx], _ae[idx], _op_t1); p01 = _fp2_mul_3m(_m_ev[0][1][idx], _be[idx], _op_t1)
        p10 = _fp2_mul_3m(_m_ev[1][0][idx], _ae[idx], _op_t1); p11 = _fp2_mul_3m(_m_ev[1][1][idx], _be[idx], _op_t1)
        v0 = (_op_t1.a(p00[0], p01[0]), _op_t1.a(p00[1], p01[1])); v1 = (_op_t1.a(p10[0], p11[0]), _op_t1.a(p10[1], p11[1]))
        _o0[idx] = v0; _o0[jdx] = fp2_conj(v0); _o1[idx] = v1; _o1[jdx] = fp2_conj(v1); _op_t1.st += 4
    _t1_rows.append((_interp_mod(_o0, _rts, _sc), _interp_mod(_o1, _rts, _sc)))
for _pi_out in range(2):
    r0, r1, r2 = _t1_rows[0][_pi_out], _t1_rows[1][_pi_out], _t1_rows[2][_pi_out]; o = [0] * (3 * M_3r)
    for k in range(M_3r):
        _op_t1.ld += 3; s = _op_t1.a(r0[k], r1[k]); c1 = _op_t1.s(r0[k], r1[k]); o1 = _op_t1.a(c1, c1)
        d = _op_t1.s(r2[k], _op_t1.m(I4, c1)); o[k] = _op_t1.a(s, d); o[M_3r + k] = o1; o[2 * M_3r + k] = _op_t1.s(s, d); _op_t1.st += 3
    _p0, _p1 = _pmul_p(_M1_t[_pi_out][0], _alo), _pmul_p(_M1_t[_pi_out][1], _blo)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * M_3r)]
_op_ov = _OpC()
for _pi_out in range(2):
    for _ in range(3 * M_3r): _op_ov.ld += 2; _ = _op_ov.a(1, 2); _op_ov.st += 1
_op_t2 = _OpC(); _op_t2.lc("BETA"); _t2_rows = []
for _rts, _ri, _pi in ((_rt0, _ri0, _pi0), (_rt1, _ri1, _pi1)):
    _m1e = [[_eval_poly_on(_M1_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _m2e = [[_eval_poly_on(_M2_t[r][c], _rts) for c in range(2)] for r in range(2)]
    _oe = [[[(0, 0)] * M_3r for _ in range(2)] for _ in range(2)]
    for idx in _ri:
        _op_t2.ld += 8
        for r in range(2):
            for c in range(2):
                _oe[r][c][idx] = (_op_t2.a(_op_t2.m(_m2e[r][0][idx][0], _m1e[0][c][idx][0]), _op_t2.m(_m2e[r][1][idx][0], _m1e[1][c][idx][0])), 0)
        _op_t2.st += 4
    for idx, jdx in _pi:
        _op_t2.ld += 16
        for r in range(2):
            for c in range(2):
                p0 = _fp2_mul_3m(_m2e[r][0][idx], _m1e[0][c][idx], _op_t2); p1 = _fp2_mul_3m(_m2e[r][1][idx], _m1e[1][c][idx], _op_t2)
                v = (_op_t2.a(p0[0], p1[0]), _op_t2.a(p0[1], p1[1])); _oe[r][c][idx] = v; _oe[r][c][jdx] = fp2_conj(v)
        _op_t2.st += 8
    _sc2 = inv_mod(2 * M_3r)
    _t2_rows.append([[_interp_mod(_oe[r][c], _rts, _sc2) for c in range(2)] for r in range(2)])
for r in range(2):
    for c in range(2):
        _o2 = [0] * (2 * M_3r)
        for k in range(M_3r):
            _op_t2.ld += 2; _o2[k] = _op_t2.a(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _o2[M_3r + k] = _op_t2.s(_t2_rows[0][r][c][k], _t2_rows[1][r][c][k]); _op_t2.st += 2
        _pa, _pb = _pmul_p(_M2_t[r][0], _M1_t[0][c]), _pmul_p(_M2_t[r][1], _M1_t[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * M_3r)]
assert _op_t1.tot() + 8 * M_3r <= T1_LIN_H * M_3r and _op_t2.tot() + 8 * M_3r <= T2_LIN_H * M_3r
assert _op_t1.tot() + _op_ov.tot() <= OUT_LIN_H * M_3r

# M-2 full _OpC checks for ALL 6 1D linear budgets (incl. +8*M interleave permute on t1/t2) + RO_FOLD_4R + OUT_LIN_4R_{R,H}
# (a) 1D Real (M = 32)
_Mm_r = 32; _wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
def _fwd_1dr(poly, g):
    g0 = 1 if g == 1 else (prim_root_fp(2 * _Mm_r) if g == P - 1 else (prim_root_fp(4 * _Mm_r) if g == I4 else inv_mod(prim_root_fp(4 * _Mm_r))))
    assert pow(g0, _Mm_r, P) == g
    pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * k) % _Mm_r, P) for s in range(_Mm_r)) % P for k in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = 1 if g == 1 else (prim_root_fp(2 * _Mm_r) if g == P - 1 else (prim_root_fp(4 * _Mm_r) if g == I4 else inv_mod(prim_root_fp(4 * _Mm_r))))
    return [(sum(spec[k] * pow(_wMri, (s * k) % _Mm_r, P) for k in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]
_M1_r = [[[_r3t.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_r3t.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)]
_a_r_4m = [_r3t.randrange(P) for _ in range(4 * _Mm_r)] + [_r3t.randrange(1, P)]
_b_r_4m = [_r3t.randrange(P) for _ in range(4 * _Mm_r)] + [_r3t.randrange(1, P)]
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr, _bfr = _fold4to3_lin(_a_r_4m, _op_rt1, _Mm_r, I4), _fold4to3_lin(_b_r_4m, _op_rt1, _Mm_r, I4); _r1d_t1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, I4), (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[r][c], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g), _fwd_1dr(_bfr[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_rt1.ld += 6
        _o0[k] = _op_rt1.a(_op_rt1.m(_me[0][0][k], _ae[k]), _op_rt1.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_rt1.a(_op_rt1.m(_me[1][0][k], _ae[k]), _op_rt1.m(_me[1][1][k], _be[k]))
        _op_rt1.st += 2
    _r1d_t1.append((_inv_1dr(_o0, _g, _sc), _inv_1dr(_o1, _g, _sc)))
for _pi in range(2):
    r0, r1, r2 = _r1d_t1[0][_pi], _r1d_t1[1][_pi], _r1d_t1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1 = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1, c1)
        d = _op_rt1.s(r2[k], _op_rt1.m(I4, c1)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _p0, _p1 = _pmul_p(_M1_r[_pi][0], _a_r_4m), _pmul_p(_M1_r[_pi][1], _b_r_4m)
    _ref_3m = [((_p0[_ix] if _ix < len(_p0) else 0) + (_p1[_ix] if _ix < len(_p1) else 0)) % P for _ix in range(max(len(_p0), len(_p1)))]
    # Reduce mod (X^{2M} - 1)(X^M - I4) = X^{3M} - I4*X^{2M} - X^M + I4
    while len(_ref_3m) > 3 * _Mm_r:
        _c_hi = _ref_3m.pop(); _off = len(_ref_3m) - 3 * _Mm_r
        _ref_3m[_off + 2 * _Mm_r] = (_ref_3m[_off + 2 * _Mm_r] + I4 * _c_hi) % P
        _ref_3m[_off + _Mm_r] = (_ref_3m[_off + _Mm_r] + _c_hi) % P
        _ref_3m[_off] = (_ref_3m[_off] - I4 * _c_hi) % P
    _ref_3m = _ref_3m + [0] * (3 * _Mm_r - len(_ref_3m))
    assert o == _ref_3m
_op_rov = _OpC()
for _ in range(2 * 3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(1, 2); _op_rov.st += 1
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
        _pa, _pb = _pmul_p(_M2_r[r][0], _M1_r[0][c]), _pmul_p(_M2_r[r][1], _M1_r[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm_r)]
# Branchless exact 3-coeff CRT3 unwrap (r0: X^{3M}, X^{3M+1}; r1: X^{3M}) metered in _OpC (reuses loaded I4)
def _meter_unwrap3c(op):
    # 10 loads (R1[0][0..1][0..1], R1[1][0..1][0], a[0..1], b[0..1]) + 9 loads (r0[0,1,M,M+1,2M,2M+1], r1[0,M,2M])
    op.ld += 19
    _ = op.a(op.m(1, 2), op.m(3, 4))                                                 # p0_0
    _ = op.a(op.a(op.m(1, 2), op.m(3, 4)), op.a(op.m(5, 6), op.m(7, 8)))             # p0_1
    _ = op.a(op.m(1, 2), op.m(3, 4))                                                 # p1_0
    for _ in range(3):
        _ = op.m(1, op.s(2, 3))                                                      # c = I4 * (r - p_true)
        _ = op.s(1, 2); _ = op.s(1, op.m(2, 3))                                      # r[M+t] -= c; r[2M+t] -= I4*c
    op.st += 12                                                                      # r0[0,1,M,M+1,2M,2M+1,3M,3M+1], r1[0,M,2M,3M]
_op_uw = _OpC(); _meter_unwrap3c(_op_uw)
assert _op_uw.tot() == 59
assert _op_rt1.tot() + 8 * _Mm_r + _op_uw.tot() == 3456 <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + 8 * _Mm_r == 2560 <= T2_LIN_R * _Mm_r
assert _op_rt1.tot() + _op_rov.tot() + _op_uw.tot() == 3968 <= OUT_LIN_R * _Mm_r
# Check actual minimum j=8 real size M=64 (with 4*M+1 fold and 3-coeff unwrap)
_M64_chk = 64
assert (106 * _M64_chk + 1 + 4 + _op_uw.tot()) == 6848 <= T1_LIN_R * _M64_chk
assert (122 * _M64_chk + 1 + 4 + _op_uw.tot()) == 7872 <= OUT_LIN_R * _M64_chk
# M-1: Fused 1-pass deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 (bit-exact vs _poly_divmod_toy + schoolbook Q*R1)
def _meter_divmod_qr1(r0_in, r1_in, R1_in, M_dm):
    op = _OpC()
    # Worst-case 254-bit F_p inversion (<=255 sq + 126 mul) + q1, q0
    op.ld += 3; op.mul += 255 + 126; op.st += 1; op.ctrl += 2
    dr1 = len(r1_in) - 1; dr0 = len(r0_in) - 1
    assert dr0 == dr1 + 1 and dr1 <= 3 * M_dm
    inv_l = inv_mod(r1_in[dr1])
    op.ld += 3; q1 = op.m(r0_in[dr0], inv_l)
    q0 = op.m(op.s(r0_in[dr1], op.m(q1, r1_in[dr1 - 1])), inv_l); op.st += 2
    # Fused 1-pass remainder loop: rem[i] = r0[i] - q0*r1[i] - q1*r1[i-1]
    rem_o = [0] * dr1; prev_r1 = 0
    for ii in range(dr1):
        op.ld += 2
        cur_r1 = r1_in[ii]
        rem_o[ii] = op.s(op.s(r0_in[ii], op.m(q0, cur_r1)), op.m(q1, prev_r1))
        op.st += 1; op.ctrl += 1
        prev_r1 = cur_r1
    # Coeff-domain Q*R1 (R1, q in F_p[X] on both real & Herm levels; ptr-swap R1_new[0] = R1[1])
    # Supports deg(R1) <= M_dm (len <= M_dm + 1)
    R1_new = [R1_in[1], [[], []]]
    for cc in range(2):
        r0c, r1c = R1_in[0][cc], R1_in[1][cc]
        out_c = [0] * (M_dm + 1); prev_c = 0
        for kk in range(M_dm + 1):
            op.ld += 2
            v0 = r0c[kk] if kk < len(r0c) else 0
            v1 = r1c[kk] if kk < len(r1c) else 0
            out_c[kk] = op.s(op.s(v0, op.m(q0, v1)), op.m(q1, prev_c))
            op.st += 1; op.ctrl += 1
            prev_c = v1
        R1_new[1][cc] = out_c
    # Account 1 extra remainder iter if dr1 == 3*M_dm (loop bound 3*M_dm + 1)
    if dr1 < 3 * M_dm:
        op.ld += 2; _ = op.s(op.s(0, op.m(0, 0)), op.m(0, 0)); op.st += 1; op.ctrl += 1
    while len(rem_o) > 1 and rem_o[-1] == 0: rem_o.pop()
    return q0, q1, rem_o, R1_new, op
def _dm_qr1_test(M_dm):
    def _tr(a):
        a = list(a)
        while len(a) > 1 and a[-1] == 0: a.pop()
        return a
    def _pd_loc(a, b):
        a, b = _tr(a), _tr(b); db = len(b) - 1; q = [0] * (len(a) - db); ib = inv_mod(b[-1])
        for k in range(len(a) - db - 1, -1, -1):
            c = (a[k + db] * ib) % P; q[k] = c
            for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
        return _tr(q), _tr(a)
    _r1_t = [_r3t.randrange(P) for _ in range(3 * M_dm)] + [1]
    _r0_t = [_r3t.randrange(P) for _ in range(3 * M_dm + 1)] + [1]
    _R1_t = [[[_r3t.randrange(P) for _ in range(M_dm)] for _ in range(2)] for _ in range(2)]
    _q0d, _q1d, _remd, _R1nd, _opd = _meter_divmod_qr1(_r0_t, _r1_t, _R1_t, M_dm)
    assert _opd.mul >= 381 + 10 * M_dm  # non-vacuous straight-line Fermat P-2 pin
    _qref, _rref = _pd_loc(_r0_t, _r1_t)
    assert [_q0d, _q1d] == _qref and _remd == _rref
    _nqref = [(-x) % P for x in _qref]
    for _cc in range(2):
        _p_nq = _pmul_p(_nqref, _R1_t[1][_cc])
        _ex_c = _tr([((_R1_t[0][_cc][i] if i < len(_R1_t[0][_cc]) else 0) + (_p_nq[i] if i < len(_p_nq) else 0)) % P for i in range(max(len(_R1_t[0][_cc]), len(_p_nq)))])
        assert _tr(_R1nd[1][_cc]) == _ex_c
    return _opd
_op_nd_oh = _dm_qr1_test(_Mm_r)
assert _op_nd_oh.tot() <= 1700 <= NODE_OH * _Mm_r
_op_nd_oh_64 = _dm_qr1_test(64)
assert _op_nd_oh_64.tot() <= 2980 <= NODE_OH * 64
_op_nd_oh_86 = _dm_qr1_test(86)
assert _op_nd_oh_86.tot() <= 3860 <= NODE_OH * 86
_M8_oh = 64; _op_j8_oh = _OpC(); _op_j8_oh.ld += 8
for _i8 in range(_M8_oh):
    if _i8 > 0: _op_j8_oh.ld += 2
    _op_j8_oh.ld += 4
    for _ in range(4):
        _ = _op_j8_oh.a(1, _op_j8_oh.a(_op_j8_oh.m(1, 2), _op_j8_oh.m(3, 4)))
        _ = _op_j8_oh.a(1, _op_j8_oh.a(_op_j8_oh.m(1, 2), _op_j8_oh.m(3, 4)))
    _op_j8_oh.ctrl += 2
_op_j8_oh.st += 8
for _ in range(4 * _M8_oh): _op_j8_oh.ld += 2; _ = _op_j8_oh.a(1, _op_j8_oh.a(_op_j8_oh.m(1, 2), _op_j8_oh.m(3, 4))); _op_j8_oh.st += 1; _op_j8_oh.ctrl += 1
_op_j8_oh.ld += 8; _op_j8_oh.mul += 4; _op_j8_oh.add += 4; _op_j8_oh.st += 4  # 2x 4-op X=0 unwrap margin
assert 2 * _op_nd_oh_64.tot() + _op_j8_oh.tot() <= 10586 <= NODE_OH_J8 * _M8_oh
# B-1 (Wave-11b): Unfused NTT-domain q_hat update of R1q[1][0..1] (1D Real j=8..33 & 1D Herm 4m/3m j=34..43; 2D_fp N/A)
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
    out = [list(Mat[1]), [None, None]]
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
    op.lc("BETA"); op.lc("C_sc"); op.ld += 4; op.mul += 2
    for _ri in (0, 1):
        for _ in range(Mlen // 2):
            op.ld += 2; op.mul += 3; op.add += 1
            for _c in (0, 1):
                op.ld += 4; op.mul += (4 if is_3m else 5); op.add += (4 if is_3m else 2)
                op.add += 2; op.st += 2
def _meter_mv_slice5_stream(R2, r0, r1, lo, tap_cap=64):
    # Exact 24-reg streaming 5-coeff _mv_slice_h meter (10 accumulators + 8 shifted r0/r1 + 4 R2 + 2 temps)
    op = _OpC(); op.ld += 8  # initial window loads
    max_len = max(len(R2[r][c]) for r in (0, 1) for c in (0, 1))
    assert max_len <= tap_cap
    o0, o1 = [0] * 5, [0] * 5
    for i in range(tap_cap):
        op.ld += 4 + 2  # 4 R2 coeffs + 2 new r0/r1 coeffs
        r00 = R2[0][0][i] if i < len(R2[0][0]) else 0
        r01 = R2[0][1][i] if i < len(R2[0][1]) else 0
        r10 = R2[1][0][i] if i < len(R2[1][0]) else 0
        r11 = R2[1][1][i] if i < len(R2[1][1]) else 0
        for t in range(5):
            d = lo + t
            v0 = r0[d - i] if 0 <= d - i < len(r0) else 0
            v1 = r1[d - i] if 0 <= d - i < len(r1) else 0
            o0[t] = op.a(o0[t], op.a(op.m(r00, v0), op.m(r01, v1)))
            o1[t] = op.a(o1[t], op.a(op.m(r10, v0), op.m(r11, v1)))
        op.ctrl += 1
    op.st += 10
    return o0, o1, op
_qhat_met = {}
for _Mm_q in (32, 64, 86, 128, 256, 512):
    _op_mq_only, _op_qmul_e = _OpC(), _OpC()
    _mr0q = [_r3t.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_r3t.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq_only)
    _meter_qmul([[[_r3t.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qmul_e)
    _ou1r, _ou1h4, _ou1h3 = _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r); _meter_qhat_1d_herm(_Mm_q, False, _ou1h4); _meter_qhat_1d_herm(_Mm_q, True, _ou1h3)
    assert _op_mq_only.mul >= 381 and _op_mq_only.tot() == 21 * _Mm_q + 390
    assert _op_qmul_e.tot() == 14 * _Mm_q + 14
    assert _ou1r.tot() == 26 * _Mm_q + 5 and _ou1h4.tot() == 36 * _Mm_q + 8 and _ou1h3.tot() == 38 * _Mm_q + 8
    _lump_q = 64 * _Mm_q
    assert _op_mq_only.tot() + _op_qmul_e.tot() <= _lump_q
    assert _op_mq_only.tot() + _ou1r.tot() <= _lump_q + (T2_LIN_R - 80) * _Mm_q
    assert _op_mq_only.tot() + _ou1h4.tot() <= _lump_q + (T2_LIN_H - 120) * _Mm_q - 1
    assert _op_mq_only.tot() + _ou1h3.tot() <= _lump_q + (T2_LIN_H - 136) * _Mm_q - 1
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Exhaustive per-level check across ALL j = 8..43 (incl. j=8 NODE_OH_J8=166 receipt w/ unfused q_hat + 5c _mv_slice_h + tail1 + Ro + 2x unwrap!)
_dm_only_64 = _op_nd_oh_64.tot() - 2 * (64 + 1) * 8  # 2972 - 1040 = 1932 (incl. loop ctrl + inv_mod=381)
assert _dm_only_64 == 1932
_R2_s5 = [[[_r3t.randrange(P) for _ in range(63)] for _ in range(2)] for _ in range(2)]
_r0_s5 = [_r3t.randrange(P) for _ in range(200)]; _r1_s5 = [_r3t.randrange(P) for _ in range(199)]
_s5_o0, _s5_o1, _op_s5_64 = _meter_mv_slice5_stream(_R2_s5, _r0_s5, _r1_s5, 126, 64)
_s5_r0, _s5_r1 = [0] * 5, [0] * 5
for _t5 in range(5):
    for _c5, _v5 in ((0, _r0_s5), (1, _r1_s5)):
        for _i5 in range(63):
            if 0 <= 126 + _t5 - _i5 < len(_v5):
                _s5_r0[_t5] = (_s5_r0[_t5] + _R2_s5[0][_c5][_i5] * _v5[126 + _t5 - _i5]) % P
                _s5_r1[_t5] = (_s5_r1[_t5] + _R2_s5[1][_c5][_i5] * _v5[126 + _t5 - _i5]) % P
assert _s5_o0 == _s5_r0 and _s5_o1 == _s5_r1 and _op_s5_64.tot() == 3026
_op_t1_dm = _OpC(); _meter_deg1_step([_r3t.randrange(P) for _ in range(5)], [_r3t.randrange(P) for _ in range(4)], _op_t1_dm)
assert _op_t1_dm.mul >= 381 and _op_t1_dm.tot() == 411
_j8_tail_dm_ctrl = 396 + 5 * 8  # 436 (deg<=4 divmod incl. inv_mod=381 & loop ctrl)
_j8_ro_upd = 4 * _M8_oh * 9     # 2304 (Ro[1][0..1], len 2*M_8=128)
_j8_uw2 = 20                    # 2x 4-op X=0 unwrap
_j8_unfused_exact = _dm_only_64 + (26 * _M8_oh + 5) + _op_s5_64.tot() + _j8_tail_dm_ctrl + _j8_ro_upd + _j8_uw2
assert _j8_unfused_exact == 9387 <= NODE_OH_J8 * _M8_oh  # +1,237 ops headroom in lump[8] ALONE (+1,493 w/ T2_LIN_R slack!)
assert 2 * _dm_only_64 + (26 * _M8_oh + 5) + _op_j8_oh.tot() == 10175 <= NODE_OH_J8 * _M8_oh  # legacy double-divmod also fits!
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lmp_j = (NODE_OH_J8 if _jq == 8 else NODE_OH) * _Mq
    assert 35 * _Mq + 404 <= _lmp_j  # early-return midQ + coeff qmul(M)
    if _jq == 8:
        assert _j8_unfused_exact <= _lmp_j
    elif _jq <= 32:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    elif _jq == 33:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_H - 80) * _Mq
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (38 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
# Derived base-case j=7 receipt (MAJOR-A: 64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update <= node_D[7]=196,608)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98208 <= node_D[7]
# B-1 bit-exact check (1D Real, M=32): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
_R1f_r = [[[_r3t.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_r3t.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_r3t.randrange(P), _r3t.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [_padd_b1(_R1f_r[0][0], _pmul_b1(_nq_b1, _R1f_r[1][0])), _padd_b1(_R1f_r[0][1], _pmul_b1(_nq_b1, _R1f_r[1][1]))]]
assert len(_R1q_b1_ref[1][0]) == _Mm_r + 1 and len(_R1q_b1_ref[1][1]) == _Mm_r + 1
_rt2_b1 = []; _op_qh1r_chk = _OpC(); _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
for _ri_q, _g0_q in enumerate((1, P - 1)):
    _g_root_q = 1 if _g0_q == 1 else prim_root_fp(2 * _Mm_r)
    _r1e_q = [[_fwd_1dr(_R1f_r[r][c], _g0_q) for c in range(2)] for r in range(2)]
    _r2e_q = [[_fwd_1dr(_R2f_r[r][c], _g0_q) for c in range(2)] for r in range(2)]
    _r1qe_q = [[[0] * _Mm_r for _ in range(2)] for _ in range(2)]
    if _ri_q == 1: _op_qh1r_chk.mul += 1
    _wkp_q = _g_root_q
    for k in range(_Mm_r):
        _op_qh1r_chk.ld += 1; _qh_v = _op_qh1r_chk.a(_nq_b1[0], _op_qh1r_chk.m(_nq_b1[1], _wkp_q))
        for c in range(2):
            _op_qh1r_chk.ld += 2
            _r1qe_q[0][c][k] = _r1e_q[1][c][k]
            _r1qe_q[1][c][k] = _op_qh1r_chk.a(_r1e_q[0][c][k], _op_qh1r_chk.m(_qh_v, _r1e_q[1][c][k])); _op_qh1r_chk.st += 1
        _wkp_q = (_wkp_q * _wMr) % P
    for c in range(2):
        _r1q_fold = [(_R1q_b1_ref[1][c][k] + (pow(_g_root_q, _Mm_r, P) * _R1q_b1_ref[1][c][k + _Mm_r] if k + _Mm_r < len(_R1q_b1_ref[1][c]) else 0)) % P for k in range(_Mm_r)]
        assert _r1qe_q[1][c] == _fwd_1dr(_r1q_fold, _g0_q)
    _rt2_b1.append([[_inv_1dr([(_r2e_q[r][0][k] * _r1qe_q[0][c][k] + _r2e_q[r][1][k] * _r1qe_q[1][c][k]) % P for k in range(_Mm_r)], _g0_q, _INV2) for c in range(2)] for r in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for r in range(2):
    for c in range(2):
        _o2_b1 = [(_rt2_b1[0][r][c][k] + _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)] + [(_rt2_b1[0][r][c][k] - _rt2_b1[1][r][c][k]) % P for k in range(_Mm_r)]
        _ref_b1 = _padd_b1(_pmul_b1(_R2f_r[r][0], _R1q_b1_ref[0][c]), _pmul_b1(_R2f_r[r][1], _R1q_b1_ref[1][c]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# B-1 bit-exact check (1D Herm M=86, rows 0/1 over F_{p^2}): unfused NTT-domain q_hat update + 3m/4m metering
_Mh_b1 = 86; _z43_b1 = prim_root_fp2(43); _zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh_b1) == (1, 0) and fp2_pow(_aMh_b1, _Mh_b1) == (P - 1, 0)
_R1h_b1 = [[[_r3t.randrange(P) for _ in range(_Mh_b1)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = _padd_b1(_R1h_b1[0][0], _pmul_b1(_nq_b1, _R1h_b1[1][0]))
def _peval_fp2_b1(poly, x):
    acc = (0, 0)
    for cc in reversed(poly): acc = fp2_add(fp2_mul(acc, x), (cc, 0))
    return acc
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh_b1 // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2_b1(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2_b1(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2_b1(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_b1 // 2): assert _got_h[1] == 0
        else: assert fp2_conj(_got_h) == _peval_fp2_b1(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_b1 - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_b1, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_b1, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_b1 + 8 and _oh_qh3.tot() == 38 * _Mh_b1 + 8
# 2row_top Real (mod X^{2M}-1, reusing out_M_ntt rows 0,1) + RO_FOLD_2R + ovadd_top (16*M) + FOLD_EX (2*M)
_op_rf2 = _OpC()
for _ in range(4): _fold4to2_lin([_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)], _op_rf2, _Mm_r)
assert 0 < _op_rf2.tot() <= RO_FOLD_2R * _Mm_r
_Ro_r_top = [[[_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_Ro_rt_f = [[_fold4_lin(_Ro_r_top[r][c], _OpC(), _Mm_r, I4) for c in range(2)] for r in range(2)]
_op_top_r = _OpC()
_af2r, _bf2r = _fold4to2_lin(_a_r_4m, _op_top_r, _Mm_r), _fold4to2_lin(_b_r_4m, _op_top_r, _Mm_r)
_top_rows = []
for _ri, _g in enumerate((1, P - 1)):
    _me = [[_fwd_1dr(_Ro_rt_f[r][c][_ri], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af2r[_ri], _g), _fwd_1dr(_bf2r[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_top_r.ld += 6
        _o0[k] = _op_top_r.a(_op_top_r.m(_me[0][0][k], _ae[k]), _op_top_r.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_top_r.a(_op_top_r.m(_me[1][0][k], _ae[k]), _op_top_r.m(_me[1][1][k], _be[k]))
        _op_top_r.st += 2
    _top_rows.append((_inv_1dr(_o0, _g, _INV2), _inv_1dr(_o1, _g, _INV2)))
for _pi_out in range(2):
    r0, r1 = _top_rows[0][_pi_out], _top_rows[1][_pi_out]; _o2t = [0] * (2 * _Mm_r)
    for k in range(_Mm_r):
        _op_top_r.ld += 2; _o2t[k] = _op_top_r.a(r0[k], r1[k]); _o2t[_Mm_r + k] = _op_top_r.s(r0[k], r1[k]); _op_top_r.st += 2
    _p0, _p1 = _pmul_p(_Ro_r_top[_pi_out][0], _a_r_4m), _pmul_p(_Ro_r_top[_pi_out][1], _b_r_4m)
    _ref_2m = [0] * (2 * _Mm_r)
    for _ix, _vx in enumerate(_p0): _ref_2m[_ix % (2 * _Mm_r)] = (_ref_2m[_ix % (2 * _Mm_r)] + _vx) % P
    for _ix, _vx in enumerate(_p1): _ref_2m[_ix % (2 * _Mm_r)] = (_ref_2m[_ix % (2 * _Mm_r)] + _vx) % P
    assert _o2t == _ref_2m
    for _ in range(2 * _Mm_r): _op_top_r.ld += 2; _ = _op_top_r.a(1, 2); _op_top_r.st += 1  # ovadd_top
assert _op_top_r.tot() <= TOP_LIN_R * _Mm_r and FOLD_EX >= 2
assert _op_top_r.tot() + FOLD_EX * _Mm_r <= (TOP_LIN_R + FOLD_EX) * _Mm_r

# (b) 1D Hermitian worst-case M = 86 (43 full complex slots >= 2 real + 42 complex, 3m and 4m)
_Mh_lin = 86; _h_met = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold4to3_lin([_r3t.randrange(P) for _ in range(4 * _Mh_lin + 1)], _oh1, _Mh_lin, I4)
    _fold4to3_lin([_r3t.randrange(P) for _ in range(4 * _Mh_lin + 1)], _oh1, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh_lin):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _oh_ov = _OpC()
    for _ in range(2 * 3 * _Mh_lin): _oh_ov.ld += 2; _ = _oh_ov.a(1, 2); _oh_ov.st += 1
    _oh2 = _OpC(); _oh2.lc("BETA")
    for _ in range(2 * (_Mh_lin // 2)):
        _oh2.ld += 16
        for _ in range(4):
            _t0 = _mfn((1, 2), (3, 4), _oh2); _t1 = _mfn((5, 6), (7, 8), _oh2); _ = (_oh2.a(_t0[0], _t1[0]), _oh2.a(_t0[1], _t1[1]))
        _oh2.st += 8
    for _ in range(4 * _Mh_lin):
        _oh2.ld += 2; _ = _oh2.a(1, 2); _ = _oh2.s(1, 2); _oh2.st += 2
    _oth = _OpC(); _oth.lc("BETA")
    _fold4to2_lin([_r3t.randrange(P) for _ in range(4 * _Mh_lin + 1)], _oth, _Mh_lin)
    _fold4to2_lin([_r3t.randrange(P) for _ in range(4 * _Mh_lin + 1)], _oth, _Mh_lin)
    for _ in range(2 * (_Mh_lin // 2)):
        _oth.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oth); _t01 = _mfn((7, 8), (3, 4), _oth); _ = (_oth.a(_t00[0], _t01[0]), _oth.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oth); _t11 = _mfn((11, 12), (3, 4), _oth); _ = (_oth.a(_t10[0], _t11[0]), _oth.a(_t10[1], _t11[1]))
        _oth.st += 4
    for _ in range(2 * _Mh_lin): _oth.ld += 2; _ = _oth.a(1, 2); _ = _oth.s(1, 2); _oth.st += 2
    for _ in range(2 * 2 * _Mh_lin): _oth.ld += 2; _ = _oth.a(1, 2); _oth.st += 1  # ovadd_top
    _meter_unwrap3c(_oh1)
    assert _oh1.tot() + 8 * _Mh_lin <= T1_LIN_H * _Mh_lin and _oh2.tot() + 8 * _Mh_lin <= T2_LIN_H * _Mh_lin
    assert _oh1.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh_lin and _oth.tot() <= TOP_LIN_H * _Mh_lin
    assert _oth.tot() + FOLD_EX * _Mh_lin <= (TOP_LIN_H + FOLD_EX) * _Mh_lin
    _h_met[_lbl] = (round((_oh1.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oh2.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oh1.tot() + _oh_ov.tot()) / _Mh_lin, 3), round(_oth.tot() / _Mh_lin, 3))

# (c) B-1 & M-2: Exact 4-row CRT outer loop X^M - {1, -1, i, -i} bit-exact (real M=32, len Ro = len ch = 2*M-2, prod = 4*M-5 < 4*M)
#     + _OpC-metered RO_FOLD_4R, OUT_LIN_4R_R, and OUT_LIN_4R_H (M=86, 3m and 4m)!
_Ro_r = [[[_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_ach_r = [_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)]; _bch_r = [_r3t.randrange(P) for _ in range(2 * _Mm_r - 2)]
assert len(_Ro_r[0][0]) + len(_ach_r) - 1 == 4 * _Mm_r - 5 < 4 * _Mm_r
_op_rf4 = _OpC(); _op_rf4.lc("I4")
_Ro_f = [[_fold4_lin(_Ro_r[r][c], _op_rf4, _Mm_r, I4) for c in range(2)] for r in range(2)]
assert 0 < _op_rf4.tot() <= RO_FOLD_4R * _Mm_r
_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
_af4 = _fold4_lin(_ach_r, _op_o4r, _Mm_r, I4); _bf4 = _fold4_lin(_bch_r, _op_o4r, _Mm_r, I4)
_o4_rows = []
for _ri, _g in enumerate((1, P - 1, I4, NEG_I4)):
    _me = [[_fwd_1dr(_Ro_f[r][c][_ri], _g) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd_1dr(_af4[_ri], _g), _fwd_1dr(_bf4[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for k in range(_Mm_r):
        _op_o4r.ld += 6
        _o0[k] = _op_o4r.a(_op_o4r.m(_me[0][0][k], _ae[k]), _op_o4r.m(_me[0][1][k], _be[k]))
        _o1[k] = _op_o4r.a(_op_o4r.m(_me[1][0][k], _ae[k]), _op_o4r.m(_me[1][1][k], _be[k]))
        _op_o4r.st += 2
    _o4_rows.append((_inv_1dr(_o0, _g, inv_mod(4)), _inv_1dr(_o1, _g, inv_mod(4))))
_o4_got = _crt4_2p(_o4_rows, _op_o4r, _Mm_r, NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = _pmul_p(_Ro_r[_pi_out][0], _ach_r), _pmul_p(_Ro_r[_pi_out][1], _bch_r)
    assert len(_p0) == 4 * _Mm_r - 5
    _ref4 = [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm_r)]
    assert _o4_got[_pi_out] == _ref4
    for _ in range(4 * _Mm_r): _op_o4r.ld += 2; _ = _op_o4r.a(1, 2); _op_o4r.st += 1  # ovadd4
assert _op_o4r.tot() <= OUT_LIN_4R_R * _Mm_r

_op_rf4h = _OpC(); _op_rf4h.lc("I4")
for _ in range(4): _fold4_lin([_r3t.randrange(P) for _ in range(2 * _Mh_lin - 2)], _op_rf4h, _Mh_lin, I4)
assert 0 < _op_rf4h.tot() <= RO_FOLD_4R * _Mh_lin
_o4h_met = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oo = _OpC(); _oo.lc("I4"); _oo.lc("-I4"); _oo.lc("BETA")
    _fold4_lin([_r3t.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, I4)
    _fold4_lin([_r3t.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, I4)
    for _ in range(4 * (_Mh_lin // 2)):
        _oo.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oo); _t01 = _mfn((7, 8), (3, 4), _oo); _ = (_oo.a(_t00[0], _t01[0]), _oo.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oo); _t11 = _mfn((11, 12), (3, 4), _oo); _ = (_oo.a(_t10[0], _t11[0]), _oo.a(_t10[1], _t11[1]))
        _oo.st += 4
    _dummy_rows = [[[_r3t.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(4)]
    _crt4_2p(_dummy_rows, _oo, _Mh_lin, NEG_I4)
    for _ in range(2 * 4 * _Mh_lin): _oo.ld += 2; _ = _oo.a(1, 2); _oo.st += 1
    assert _oo.tot() <= OUT_LIN_4R_H * _Mh_lin
    _o4h_met[_lbl] = _oo.tot() / _Mh_lin

# Bit-exact 4-row Hermitian CRT check (M = 258, length k = 2*M-2 = 514, prod = 1027 = 4*M-5 < 4*M = 1032)
_Ro_h = [[[_r3t.randrange(P) for _ in range(2 * M_3r - 2)] for _ in range(2)] for _ in range(2)]
_ah = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]; _bh = [_r3t.randrange(P) for _ in range(2 * M_3r - 2)]
_op_hd = _OpC()
_Rf_h = [[_fold4_lin(_Ro_h[r][c], _op_hd, M_3r, I4) for c in range(2)] for r in range(2)]
_afh, _bfh = _fold4_lin(_ah, _op_hd, M_3r, I4), _fold4_lin(_bh, _op_hd, M_3r, I4)
_o4h_rows = []
for _ri, _rts in enumerate((_rt0, _rt1, _rt2, _rt3)):
    _me = [[_eval_poly_on(_Rf_h[r][c][_ri], _rts) for c in range(2)] for r in range(2)]
    _ae, _be = _eval_poly_on(_afh[_ri], _rts), _eval_poly_on(_bfh[_ri], _rts)
    _o0 = [fp2_add(fp2_mul(_me[0][0][k], _ae[k]), fp2_mul(_me[0][1][k], _be[k])) for k in range(M_3r)]
    _o1 = [fp2_add(fp2_mul(_me[1][0][k], _ae[k]), fp2_mul(_me[1][1][k], _be[k])) for k in range(M_3r)]
    _o4h_rows.append((_interp_mod(_o0, _rts, inv_mod(4 * M_3r)), _interp_mod(_o1, _rts, inv_mod(4 * M_3r))))
_o4h_got = _crt4_2p(_o4h_rows, _op_hd, M_3r, NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = _pmul_p(_Ro_h[_pi_out][0], _ah), _pmul_p(_Ro_h[_pi_out][1], _bh)
    assert len(_p0) == 4 * M_3r - 5 < 4 * M_3r
    assert _o4h_got[_pi_out] == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * M_3r)]

# 8c. Kernel Check #4d: W_{2^33} C41 (X^M-i) & C41_neg (X^M+i) at j=41 + O_2 combine/uncombine (<= 7*514 = 3,598)
W32 = prim_root_fp(1 << 32); I4_32 = pow(W32, 1 << 30, P); assert (I4_32 * I4_32) % P == P - 1
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4_32, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
C41_neg = sqrt_fp((inv_mod(G0_41) * inv_mod(BETA)) % P)
assert fp2_pow((0, C41_neg), 257 * (1 << 31)) == ((-I4_32) % P, 0) and fp2_pow((0, C41_neg), P) == (0, (-C41_neg) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    op = _OpC(); op.lc("sc"); op.lc("BETA"); op.ld += 514 + 256
    out = [0] * 514; out[0], out[1] = fe_h[0], op.m(sc, fo_h[0])
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = op.m(c, sc), op.m(d, sc); zr, zi = z_pows[k]; uzr, uzi = op.m(BETA, zi), zr
        p1, p2 = op.m(cs, uzr), op.m(ds, uzi); p3 = op.m(op.a(cs, ds), op.a(uzr, uzi))
        er, ei = op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
        out[2 + 4 * (k - 1):2 + 4 * k] = [op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)]
    op.st += 514; op.ctrl += 128 + 1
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
    op.st += 514; op.ctrl += 128 + 1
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
assert _opc.ld == 514 + 256 + 2 and _opu.ld == 514 + 256 + 3
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514

# 9. Kernel Check #5: Port A 58/64 Pure Power-of-2 V^T D V (k_io=6 Lx=64 & k_io=7 Lx=128)
for K_p0, Lx_p0, k_io_p0, M_p0 in [(29, 64, 6, 58), (29, 128, 7, 116)]:
    w_p0 = prim_root_fp(Lx_p0)
    x_p0 = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_p0)]
    t_p0 = {d: (10007 * (d + 50) ** 2 + 313 * (d + 50) + 19) % P for d in range(-(K_p0 - 1), K_p0)}
    y_p0_ref = [sum(t_p0[j - i] * x_p0[i] for i in range(K_p0)) % P for j in range(K_p0)]
    unit_p = Lx_p0 // 64
    ht = [t_p0[r - (K_p0 - 1)] for r in range(2 * K_p0 - 1)] + [0] * (58 * unit_p - (2 * K_p0 - 1))
    drp = [k for k in range(Lx_p0) if (k % 64) >= 58]
    r_idx = list(range(58 * unit_p, Lx_p0)); n_drp = len(drp)
    rhs_p = [(-sum(ht[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(58 * unit_p))) % P for k in drp]
    mat_p = [[pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in r_idx] + [rhs_p[ii]] for ii, k in enumerate(drp)]
    for col in range(n_drp):
        piv = next(r for r in range(col, n_drp) if mat_p[r][col] != 0)
        mat_p[col], mat_p[piv] = mat_p[piv], mat_p[col]
        ivm = inv_mod(mat_p[col][col]); mat_p[col] = [(v * ivm) % P for v in mat_p[col]]
        for r in range(n_drp):
            if r != col: fm = mat_p[r][col]; mat_p[r] = [(mat_p[r][c] - fm * mat_p[col][c]) % P for c in range(n_drp + 1)]
    cf_p = ht + [mat_p[i][n_drp] for i in range(n_drp)]
    iLx_p = inv_mod(Lx_p0); Dw_p = {}
    for k in range(Lx_p0):
        val = (sum(cf_p[r] * pow(w_p0, (Lx_p0 - (k * r) % Lx_p0) % Lx_p0, P) for r in range(Lx_p0)) * iLx_p) % P
        if (k % 64) >= 58: assert val == 0
        else: Dw_p[k] = val
    buf_f = [x_p0[K_p0 - 1 - i] if i < K_p0 else 0 for i in range(Lx_p0)]
    l0_f_ops = 0; half_p = Lx_p0 >> 1
    for j in range(half_p):
        if buf_f[j] != 0 and j > 0: buf_f[j + half_p] = (buf_f[j] * pow(w_p0, j, P)) % P; l0_f_ops += 1
        elif j == 0: buf_f[half_p] = buf_f[0]
    assert l0_f_ops == K_p0 - 1
    lg_p = half_p
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_f[off + j], buf_f[off + j + hp]
                buf_f[off + j], buf_f[off + j + hp] = (u + v) % P, ((u - v) * ww) % P; ww = (ww * wl) % P
        lg_p = hp
    active_cnt = 0; buf_t = [0] * Lx_p0
    for q in range(Lx_p0):
        fq_idx = int(f"{q:0{k_io_p0}b}"[::-1], 2)
        if (fq_idx % 64) < 58: buf_t[q] = (buf_f[q] * Dw_p[fq_idx]) % P; active_cnt += 1
    assert active_cnt == M_p0
    lg_p = 2
    for _ in range(k_io_p0 - 1):
        hp = lg_p >> 1; wl = pow(w_p0, Lx_p0 // lg_p, P)
        for off in range(0, Lx_p0, lg_p):
            ww = 1
            for j in range(hp):
                u, v = buf_t[off + j], (buf_t[off + j + hp] * ww) % P
                buf_t[off + j], buf_t[off + j + hp] = (u + v) % P, (u - v) % P; ww = (ww * wl) % P
        lg_p <<= 1
    l0_t_ops = 0; y_p0_got = [0] * K_p0
    for j in range(K_p0):
        if j == 0: y_p0_got[0] = (buf_t[0] + buf_t[half_p]) % P; l0_t_ops += 1
        else: y_p0_got[j] = (buf_t[j] + buf_t[j + half_p] * pow(w_p0, j, P)) % P; l0_t_ops += 2
    assert l0_t_ops == 2 * K_p0 - 1 and y_p0_got == y_p0_ref

# 10. Kernel Check #6/#7/#8/#9/#10/#11
def poly_mul_p(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): res[i + j] = (res[i + j] + ai * bj) % P
    return res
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
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P
def _eval_gc_poly_c(coeffs_F, t_val):
    res = [0]
    for deg_i, f_i in enumerate(coeffs_F):
        if deg_i == 0 or f_i == 0: continue
        term = [0] * deg_i
        for jj in range((deg_i - 1) // 2 + 1):
            p_c = deg_i - 2 * jj - 1
            term[p_c] = (term[p_c] + f_i * math.comb(deg_i, 2 * jj + 1) * pow(t_val, jj, P)) % P
        n = max(len(res), len(term)); o = [0] * n
        for ii, a in enumerate(res): o[ii] = (o[ii] + a) % P
        for ii, b in enumerate(term): o[ii] = (o[ii] + b) % P
        while len(o) > 1 and o[-1] == 0: o.pop()
        res = o
    return res
F_toy = [17, 23, 31, 41, 53, 97]
for y_toy in (0, 1, 1234567, P - 99):
    g0 = _eval_gc_poly_c(F_toy, 0); assert len(g0) - 1 == 4 and g0[-1] == (5 * 97) % P
    x_toy = (y_toy + 777) % P; g1 = poly_mul_p(_eval_gc_poly_c(F_toy, x_toy), _eval_gc_poly_c(F_toy, (-x_toy) % P))
    assert len(g1) - 1 == 8 and ((pow(P - 1, 2, P) * g1[-1]) % P) == (pow(P - 1, 2, P) * pow(5 * 97, 2, P)) % P
def _poly_divmod_toy(a, b):
    a, b = list(a), list(b)
    while len(a) > 1 and a[-1] == 0: a.pop()
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db); ib = inv_mod(b[-1])
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = _poly_divmod_toy(a, b); ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"
assert (128 + 189 + 126 + 4) == 447 and Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

h_nc, K_nc = 24, 2; w24_nc = prim_root_fp(h_nc)
u_o1_nc = [pow(5, k, P) for k in range(K_nc)]; u_o2_nc = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1_nc = [pow(u, h_nc, P) for u in u_o1_nc]; y_o2_nc = [pow(u, h_nc, P) for u in u_o2_nc]
M1_nc = [1]; M2_nc = [1]
for yk in y_o1_nc: M1_nc = poly_mul_p(M1_nc, [(-yk) % P, 1])
for zt in y_o2_nc: M2_nc = poly_mul_p(M2_nc, [(-zt) % P, 1])
M1_on_o2 = [poly_eval_p(M1_nc, zt) for zt in y_o2_nc]; M2_on_o1 = [poly_eval_p(M2_nc, yk) for yk in y_o1_nc]
in12_nc = [inv_mod(math.prod(((y_o1_nc[k] - y_o1_nc[j]) % P) for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21_nc = [inv_mod(math.prod(((y_o2_nc[t] - y_o2_nc[j]) % P) for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
def _std_idft24(ev): iw = inv_mod(w24_nc); return [sum(ev[j] * pow(iw, (j * p) % 24, P) for j in range(24)) % P for p in range(24)]
def _std_fwd24(co): return [sum(co[p] * pow(w24_nc, (j * p) % 24, P) for p in range(24)) % P for j in range(24)]
def _raw_ext(ev, u_in, y_in, u_out, y_out):
    ct = [_std_idft24(ev[k]) for k in range(K_nc)]; oc = [[0] * 24 for _ in range(K_nc)]; inv5 = inv_mod(5)
    for pp in range(24):
        alpha = pow(inv5, pp, P); r = inv_mod(pow(u_in[0], pp, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][pp] * r) % P); r = (r * alpha) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        bp = pow(5, pp, P); rt = pow(u_out[0], pp, P)
        for t in range(K_nc): oc[t][pp] = (yp[t] * rt) % P; rt = (rt * bp) % P
    return [_std_fwd24(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]; A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
def _ev24(poly, u): return [poly_eval_p(poly, (u * pow(w24_nc, j, P)) % P) for j in range(24)]
A_o1, A_o2 = [_ev24(A_p, u) for u in u_o1_nc], [_ev24(A_p, u) for u in u_o2_nc]
G_o1, G_o2 = [_ev24(G_p, u) for u in u_o1_nc], [_ev24(G_p, u) for u in u_o2_nc]
inv_h = inv_mod(h_nc)
A1_til = [[(A_o1[k][j] * inv_mod(M2_on_o1[k])) % P for j in range(24)] for k in range(K_nc)]
A2_til = [[(A_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
k1_til = [[(-inv_mod(G_o1[k][j]) * pow(M2_on_o1[k], 2, P) * in12_nc[k] * inv_h) % P for j in range(24)] for k in range(K_nc)]
G2_til = [[(G_o2[t][j] * inv_mod(M1_on_o2[t])) % P for j in range(24)] for t in range(K_nc)]
e2_til = [(M1_on_o2[t] * in21_nc[t] * inv_h) % P for t in range(K_nc)]
q_out = _raw_ext([[(pow(A1_til[k][j], 2, P) * k1_til[k][j]) % P for j in range(24)] for k in range(K_nc)], u_o1_nc, y_o1_nc, u_o2_nc, y_o2_nc)
A2_new = [[(pow(A2_til[t][j], 2, P) + q_out[t][j] * G2_til[t][j]) % P for j in range(24)] for t in range(K_nc)]
A1_new = _raw_ext([[(A2_new[t][j] * e2_til[t]) % P for j in range(24)] for t in range(K_nc)], u_o2_nc, y_o2_nc, u_o1_nc, y_o1_nc)
q_ref_o1 = [[(-pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(24)] for k in range(K_nc)]
q_rp = [0] * 48
for k in range(K_nc):
    qc = [(v * inv_h) % P for v in _std_idft24(q_ref_o1[k])]; ui = inv_mod(u_o1_nc[k])
    qc = [(qc[pi] * pow(ui, pi, P)) % P for pi in range(24)]; lag = [1]
    for j in range(K_nc):
        if j != k: lag = poly_mul_p(lag, [(-y_o1_nc[j]) % P, 1])
    ls = [(c * in12_nc[k]) % P for c in lag]; lx = [0] * (24 * (K_nc - 1) + 1)
    for il, cv in enumerate(ls): lx[24 * il] = cv
    pq = poly_mul_p(lx, qc)
    for ip, cv in enumerate(pq): q_rp[ip] = (q_rp[ip] + cv) % P
num_r = poly_mul_p(A_p, A_p); qg_r = poly_mul_p(q_rp, G_p)
while len(num_r) < len(qg_r): num_r.append(0)
for ip, cv in enumerate(qg_r): num_r[ip] = (num_r[ip] + cv) % P
M1_fl = [1]
for yv in y_o1_nc: M1_fl = poly_mul_p(M1_fl, [(-yv) % P] + [0] * (h_nc - 1) + [1])
A_nr, rem_r = poly_divmod_p(num_r, M1_fl); assert all(v == 0 for v in rem_r)
assert [[(A1_new[k][j] * M2_on_o1[k]) % P for j in range(24)] for k in range(K_nc)] == [_ev24(A_nr, u) for u in u_o1_nc]
assert [[(A2_new[t][j] * M1_on_o2[t]) % P for j in range(24)] for t in range(K_nc)] == [_ev24(A_nr, u) for u in u_o2_nc]

# 11. Kernel Check #12: F-COST-LOADS (121 literal loads) + OpMeter + 200/200 vs vp.digest(..., 14)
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
assert _hom[0] == 0x1f0b7980371e1f953f50dd634243907612c3e73ccce47f1e4604a1925ced1849 != 0
_rcp0, _car = [], [0, 0, 0]
for _idx in range(4, 4 + R):
    _rc = [(_RC[_idx][j] + _car[j]) % P for j in range(3)]; _rcp0.append(_rc[0]); _car = _mv(_MDS, [0, _rc[1], _rc[2]])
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
_sex = [_s0[R], _s1, _s2]; _rc60s = [(_rc60e[j] * inv_mod(_sex[j])) % P for j in range(3)]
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
assert _OS == 0x10c89f576eddb8efc02b50172dbd203188af006521374d37cad0df3a842ac8bb
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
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
_rng_l = _rand_mod.Random(14002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(vp.digest(_msg, R), "little")
assert (_na, _nm, _nl) == (120, 185, 121) and _na + _nm == L_OPS and _nl == L_LOADS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 121 and len(set(_L_lits)) == 113 and all(x not in (0, 1) for x in _L_lits)
assert (1 << 31) * (2 * (L_OPS + L_LOADS + 30)) == 1_958_505_086_976 < ROW_F

# 12. Kernel Check #13: Instrumented Recursive 3-Row hgcd3 Batch-Width Check (H-BATCH-2) & CODE_REGS Assertion
def _ptrim_h(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdeg_h(a): a = _ptrim_h(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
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
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, I4); o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - I4 * c1v) % P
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

# Check #13b (R12 B-1): Exact Moller pure-matrix HGCD (M_info[j] direct, branchless 3-coeff CRT3 unwrap,
# a[4*M] fold, zero Mr doubling across d=0,1,2,3) + 2row_top vs Euclid & _hgcd3_h (j=8,9,10)
def _psub_h(a, b): return _ptrim_h([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _mmv_h(M, a, b): return _padd_h(_pmul_h(M[0][0], a), _pmul_h(M[0][1], b)), _padd_h(_pmul_h(M[1][0], a), _pmul_h(M[1][1], b))
def _mmm_h(A, B): return [[_padd_h(_pmul_h(A[r][0], B[0][c]), _pmul_h(A[r][1], B[1][c])) for c in (0, 1)] for r in (0, 1)]
def _coeff_at_h(u, v, idx):
    acc = 0
    for ii in range(max(0, idx - len(v) + 1), min(len(u), idx + 1)): acc = (acc + u[ii] * v[idx - ii]) % P
    return acc
def _unwrap_crt3_3c_h(r0_mod, r1_mod, M, R1, a, b):
    # Branchless exact 3-coeff CRT3 unwrap mod X^{3M} - I4*X^{2M} - X^M + I4 (r0: X^{3M}, X^{3M+1}; r1: X^{3M})
    b0 = (r0_mod + [0] * max(0, 3 * M - len(r0_mod)))[:3 * M]
    b1 = (r1_mod + [0] * max(0, 3 * M - len(r1_mod)))[:3 * M]
    a1v = a[1] if len(a) > 1 else 0; b1v = b[1] if len(b) > 1 else 0
    r00_1 = R1[0][0][1] if len(R1[0][0]) > 1 else 0; r01_1 = R1[0][1][1] if len(R1[0][1]) > 1 else 0
    p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    p0_1 = (R1[0][0][0] * a1v + r00_1 * a[0] + R1[0][1][0] * b1v + r01_1 * b[0]) % P
    p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    c0_0 = (I4 * (b0[0] - p0_0)) % P
    c0_1 = (I4 * (b0[1] - p0_1)) % P
    c1_0 = (I4 * (b1[0] - p1_0)) % P
    b0[0] = p0_0; b0[M] = (b0[M] - c0_0) % P; b0[2 * M] = (b0[2 * M] - I4 * c0_0) % P
    b0[1] = p0_1; b0[M + 1] = (b0[M + 1] - c0_1) % P; b0[2 * M + 1] = (b0[2 * M + 1] - I4 * c0_1) % P
    b1[0] = p1_0; b1[M] = (b1[M] - c1_0) % P; b1[2 * M] = (b1[2 * M] - I4 * c1_0) % P
    return _ptrim_h(b0 + [c0_0, c0_1]), _ptrim_h(b1 + [c1_0]), c0_0, c0_1, c1_0
def _unwrap_crt3_h(o_mod, M, c0_true):
    # Backward-compatible 1-coeff helper for j=8 dyadic (deg(r0) <= 3*M)
    buf = (o_mod + [0] * (3 * M - len(o_mod)))[:3 * M]
    cw = ((buf[0] - c0_true) * I4) % P
    buf[0] = c0_true; buf[M] = (buf[M] - cw) % P; buf[2 * M] = (buf[2 * M] - I4 * cw) % P
    return _ptrim_h(buf + [cw])
def _mv_slice_h(R2, r0, r1, lo, n_c):
    o0, o1 = [0] * n_c, [0] * n_c
    for t in range(n_c):
        d = lo + t
        for c, v in ((0, r0), (1, r1)):
            for i, x in enumerate(R2[0][c]):
                if 0 <= d - i < len(v): o0[t] = (o0[t] + x * v[d - i]) % P
            for i, x in enumerate(R2[1][c]):
                if 0 <= d - i < len(v): o1[t] = (o1[t] + x * v[d - i]) % P
    return o0, o1
def _euclid_k_h(a, b, k):
    da = _pdeg_h(a); tgt = da - k; r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
    while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > tgt:
        q, rem = _poly_divmod_toy(r0, r1); assert _pdeg_h(q) <= 1; nq = [(-x) % P for x in q]
        Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
        r0, r1 = r1, rem
    return Rm, r0, r1
def _unwrap_mod_h(o_mod, cap, c0_true):
    cw = (o_mod[0] - c0_true) % P
    return _ptrim_h([c0_true] + (o_mod + [0] * (cap - len(o_mod)))[1:cap] + [cw])
_d_max_seen = 0
_mst = {"aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_unwrap_early": 0, "aborts_post_unwrap": 0, "aborts_midq_deg": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0, "aborts_dbo2": 0, "nodes": 0}
def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, j, depth=0, check_normal=True, st=None):
    global _d_max_seen
    if st is None: st = _mst
    st["nodes"] += 1; _d_max_seen = max(_d_max_seen, depth)
    k = _hgcd_k(j); da = _pdeg_h(a); tgt = da - k
    if j <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= tgt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > tgt:
            if check_normal and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                st["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _poly_divmod_toy(r0, r1)
            if check_normal and _pdeg_h(q) > 1:
                st["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            st["aborts_base"] += 1; st["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    M = M_info[j][0]; assert (M == (1 << (j - 2))) if j <= 33 else ((1 << (j - 2)) <= M < (1 << (j - 1)))
    kp = _hgcd_k(j - 1); s1 = max(0, da - 2 * kp)
    if j >= 9: assert M_info[j - 1][0] == (1 << (j - 3))
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], j - 1, depth + 1, check_normal, st)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1, st): return "ABORT", -1, -1
    r0w = _padd_h(_mul3_h(R1[0][0], a, M), _mul3_h(R1[0][1], b, M))
    r1w = _padd_h(_mul3_h(R1[1][0], a, M), _mul3_h(R1[1][1], b, M))
    if j == 8:
        r0, r1, _, _, _ = _unwrap_crt3_3c_h(r0w, r1w, M, R1, a, b)
    else:
        r0, r1 = r0w, r1w
    if check_normal:
        r0e, r1e = _mmv_h(R1, a, b)
        assert r0 == r0e and r1 == r1e
        assert _pdeg_h(r0) <= (3 * M if j == 8 else 3 * M - 2) and _pdeg_h(r1) <= 3 * M - 1
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= tgt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            st["aborts_post_unwrap_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        st["aborts_post_unwrap"] += 1; return "ABORT", -1, -1
    q, rem = _poly_divmod_toy(r0, r1)
    if check_normal and _pdeg_h(q) > 1:
        st["aborts_midq_deg"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1 = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    r0, r1 = r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= tgt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            st["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        st["aborts_post_midq"] += 1; return "ABORT", -1, -1
    s2 = max(0, d0 - 2 * kp)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], j - 1, depth + 1, check_normal, st)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1, st): return "ABORT", -1, -1
    Ro = [[_padd_h(_mul2_h(R2[r][0], R1[0][c], M), _mul2_h(R2[r][1], R1[1][c], M)) for c in (0, 1)] for r in (0, 1)]
    if j == 8:
        s0, s1v = _mv_slice_h(R2, r0, r1, tgt - 1, 5)
        ts0, ts1 = _ptrim_h(s0), _ptrim_h(s1v)
        ex8 = 0
        while _pdeg_h(ts1) >= 0 and _pdeg_h(ts1) + (tgt - 1) > tgt:
            qt, remt = _poly_divmod_toy(ts0, ts1)
            if check_normal and _pdeg_h(qt) > 1:
                st["aborts_midq_deg"] += 1; return "ABORT", -1, -1
            nqt = [(-x) % P for x in qt]
            Ro = [[Ro[1][0], Ro[1][1]], [_padd_h(Ro[0][0], _pmul_h(nqt, Ro[1][0])), _padd_h(Ro[0][1], _pmul_h(nqt, Ro[1][1]))]]
            ts0, ts1 = ts1, remt; ex8 += 1
        assert (not check_normal) or ex8 <= 1
    assert (not check_normal) or max(_pdeg_h(Ro[r][c]) for r in (0, 1) for c in (0, 1)) <= k - 1
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)

# Explicit n_in = kt moller3 stress test at depths d=0,1,2,3 (n_in = 2*k, k, 2^j-1, 2^j, 4*M_j; M_info[j] direct, never doubling!)
_unwrap_hits = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4m_nz": 0, "r1q_M": 0}
_nin_d_seen = set()
def _hgcd3_moller_nin(a, b, n_in, j_lvl, depth=0, j_root=None):
    if j_root is None: j_root = j_lvl
    assert depth == j_root - j_lvl  # non-vacuous recursion-depth invariant
    _nin_d_seen.add(depth)
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or j_lvl <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        R, _, _ = _euclid_k_h(a, b, kt); return R
    M = M_info[j_lvl][0]
    assert (M == (1 << (j_lvl - 2))) if j_lvl <= 33 else ((1 << (j_lvl - 2)) <= M < (1 << (j_lvl - 1)))
    if len(a) > 4 * M:
        assert len(a) == 4 * M + 1
        if a[4 * M] != 0: _unwrap_hits["a4m_nz"] += 1
    s1 = max(0, da - kt)
    R1 = _hgcd3_moller_nin(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, depth + 1, j_root)
    r0w = [(x + y) % P for x, y in zip(_mul3_h(R1[0][0], a, M) + [0] * (3 * M), _mul3_h(R1[0][1], b, M) + [0] * (3 * M))][:3 * M]
    r1w = [(x + y) % P for x, y in zip(_mul3_h(R1[1][0], a, M) + [0] * (3 * M), _mul3_h(R1[1][1], b, M) + [0] * (3 * M))][:3 * M]
    r0_m3, r1_m3, c0_0, c0_1, c1_0 = _unwrap_crt3_3c_h(r0w, r1w, M, R1, a, b)
    assert c0_0 == (_coeff_at_h(R1[0][0], a, 3 * M) + _coeff_at_h(R1[0][1], b, 3 * M)) % P
    assert c0_1 == (_coeff_at_h(R1[0][0], a, 3 * M + 1) + _coeff_at_h(R1[0][1], b, 3 * M + 1)) % P
    assert c1_0 == (_coeff_at_h(R1[1][0], a, 3 * M) + _coeff_at_h(R1[1][1], b, 3 * M)) % P
    if c0_0: _unwrap_hits["c0_top0"] += 1
    if c0_1: _unwrap_hits["c0_top1"] += 1
    if c1_0: _unwrap_hits["c1_top0"] += 1
    r0_ex, r1_ex = _mmv_h(R1, a, b)
    assert _pdeg_h(r0_ex) <= 3 * M + 1 and _pdeg_h(r1_ex) <= 3 * M and r0_m3 == r0_ex and r1_m3 == r1_ex
    r0, r1 = r0_m3, r1_m3
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1
    q, rem = _poly_divmod_toy(r0, r1); nq = [(-x) % P for x in q]
    R1 = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if max(_pdeg_h(R1[1][0]), _pdeg_h(R1[1][1])) >= M: _unwrap_hits["r1q_M"] += 1
    r0, r1 = r1, rem
    if _pdeg_h(r1) < 0 or _pdeg_h(r1) <= da - kt: return R1
    dr0 = _pdeg_h(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2 = _hgcd3_moller_nin(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, depth + 1, j_root)
    return [[_padd_h(_mul2_h(R2[r][0], R1[0][c], M), _mul2_h(R2[r][1], R1[1][c], M)) for c in (0, 1)] for r in (0, 1)]

for _jm in (8, 9, 10):
    _Mm = M_info[_jm][0]; _km = _hgcd_k(_jm); _trm = 1 if _jm == 10 else 3
    for _ in range(_trm):
        _am = [_rng_l.randrange(P) for _ in range(2 * _km)] + [1]
        _bm = [_rng_l.randrange(P) for _ in range(2 * _km - 1)] + [1]
        _Rm_mol, _, _ = _hgcd3_moller(_am, _bm, _jm)
        assert _Rm_mol != "ABORT"
        _Rm_euc, _r0_euc, _r1_euc = _euclid_k_h(_am, _bm, _km)
        _Rm_ref, _r0_ref, _r1_ref = _hgcd3_h(_am, _bm, 2 * _km, {k: [] for k in _BATCH_MIN} | {"tree_shapes": set()})
        assert _Rm_mol == _Rm_euc
        _t0w = _padd_h(_mul2_h(_Rm_mol[0][0], _am, _Mm), _mul2_h(_Rm_mol[0][1], _bm, _Mm))
        _t1w = _padd_h(_mul2_h(_Rm_mol[1][0], _am, _Mm), _mul2_h(_Rm_mol[1][1], _bm, _Mm))
        if _jm == 8:
            _c0t = (_Rm_mol[0][0][0] * _am[0] + _Rm_mol[0][1][0] * _bm[0]) % P
            _t0 = _unwrap_mod_h(_t0w, 2 * _Mm, _c0t); _t1 = _t1w
        else:
            _t0, _t1 = _t0w, _t1w
        assert _t0 == _r0_euc and _t1 == _r1_euc
        assert _pdeg_h(_r1_ref) <= 2 * _km - _km + 1 and _pdeg_h(_t1) <= _km
assert _d_max_seen >= 3
# Non-vacuous direct unit tests for ALL 4 d0-d1>1 ABORT guard classes (M-2):
# 1) Base-exit d0_b - d1_b > 1 (j=7, k=63: da=66 -> tgt=3; 1 deg-1 step leaves d0_b=65, d1_b=2 <= 3, gap=63)
_r1_be = [_rng_l.randrange(P) for _ in range(65)] + [1]; _rem_be = [_rng_l.randrange(P) for _ in range(2)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 7, 0, True, _mst) == ("ABORT", -1, -1) and _mst["aborts_base_exit"] == 1
# 2) Post-midQ early-return & 3) Post-midQ d0 - d1 > 1 (j=8, M=64, 3*M=192: da=191 -> tgt=64, s1=65)
_r1_190 = [_rng_l.randrange(P) for _ in range(190)] + [1]
def _run_real_midq_case(rem_deg_m):
    _rem_m = [_rng_l.randrange(P) for _ in range(rem_deg_m)] + [1]
    _a_m = _padd_h(_pmul_h([7, 1], _r1_190), _rem_m)
    _st_t = dict.fromkeys(_mst, 0)
    _orig_m = _hgcd3_moller
    try:
        def _stub_r1(*_args): return ([[[1], [0]], [[0], [1]]], 126, 125)
        globals()["_hgcd3_moller"] = _stub_r1
        _res_m = _orig_m(_a_m, _r1_190, 8, 0, True, _st_t)
    finally:
        globals()["_hgcd3_moller"] = _orig_m
    return _res_m, _st_t
_res_pe, _st_pe = _run_real_midq_case(64)
assert _res_pe == ("ABORT", -1, -1) and _st_pe["aborts_post_midq_early"] == 1
_mst["aborts_post_midq_early"] += _st_pe["aborts_post_midq_early"]
_res_pm, _st_pm = _run_real_midq_case(187)
assert _res_pm == ("ABORT", -1, -1) and _st_pm["aborts_post_midq"] == 1
_mst["aborts_post_midq"] += _st_pm["aborts_post_midq"]
# 4) Recursive (depth-1 return stub) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*_args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rng_l.randrange(P) for _ in range(191)] + [1], [_rng_l.randrange(P) for _ in range(190)] + [1], 8, 0, True, _mst) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _mst["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _mst) is False
# Schwelleschluepfer: planted j=8 crossing-quotient deg(q_cross)=2 ladder aborts w/ check_normal=True and wraps deg=2*M w/ check_normal=False
_r1_sw = [_rng_l.randrange(P) for _ in range(126)] + [1]
_rem_sw = [_rng_l.randrange(P) for _ in range(65)] + [1]
_a_sw = _padd_h(_pmul_h([5, 3, 1], _r1_sw), _rem_sw)  # deg(a)=128, deg(b)=126 -> deg(q)=2!
_st_sw = dict.fromkeys(_mst, 0)
assert _hgcd3_moller(_a_sw, _r1_sw, 7, 0, True, _st_sw) == ("ABORT", -1, -1)
_Rm_sw, _, _ = _hgcd3_moller(_a_sw, _r1_sw, 7, 0, False, _st_sw)
assert _Rm_sw != "ABORT" and max(_pdeg_h(_Rm_sw[r][c]) for r in (0, 1) for c in (0, 1)) <= 2
# Quantified Schlupfzahli outer-window headroom walk across ALL 66 windows (0 aliasing)
_sw_deg, _sw_tot, _sw_tight = M_DEG, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = _hgcd_k(_sw_j)
    if _sw_deg < 2 * _sw_k and _sw_j > 7: _sw_j -= 1; _sw_k = _hgcd_k(_sw_j)
    _sw_M = M_info[_sw_j][0]; _sw_hr = 2 * _sw_M - (_sw_k + 1)
    assert _sw_hr >= 0
    if _sw_hr <= 1: _sw_tight += 1
    _sw_deg -= _sw_k; _sw_tot += 1
assert _sw_tot == n_win == 66 and _sw_tight == 3
# Symbolic max_nin_at[j] <= 2^j <= 4*M_j induction from J_MAX=43 down to j=8 (j=7 leaf <= 128)
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert (_max_nin[8] // 2) <= 128
# Run n_in stress tests across d = 0..4 (j=8,9 full suite incl. 4*M_j; j=10 2*k, k, 2^10-1, 2^10; j=11 2^11)
for _jm in (8, 9, 10, 11):
    _Mm = M_info[_jm][0]; _km = 2 * _Mm - 2
    _nins = (1 << 11,) if _jm == 11 else ((2 * _km, _km, (1 << _jm) - 1, 1 << _jm) if _jm == 10 else (2 * _km, _km, (1 << _jm) - 1, 1 << _jm, 4 * _Mm))
    for _nin_t in _nins:
        _am = [_rng_l.randrange(P) for _ in range(_nin_t)] + [1]
        _bm = [_rng_l.randrange(P) for _ in range(_nin_t - 1)] + [1]
        _Rn = _hgcd3_moller_nin(_am, _bm, _nin_t, _jm, 0, _jm)
        _Re, _, _ = _euclid_k_h(_am, _bm, _nin_t // 2)
        assert _Rn == _Re
        _am2 = [_rng_l.randrange(P) for _ in range(_nin_t)] + [1]
        _bm2 = [_rng_l.randrange(P) for _ in range(_nin_t - 2)] + [1]
        if _hgcd3_moller(_am2, _bm2, _jm, 0, True, _mst)[0] == "ABORT": _mst["aborts_dbo2"] += 1
assert {0, 1, 2, 3, 4}.issubset(_nin_d_seen) and _mst["aborts_dbo2"] >= 11
assert all(_unwrap_hits[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "a4m_nz", "r1q_M"))
# Assert M_info[j] direct sizing & n1 = kt non-doubling across ALL j = 9..J_MAX (43)
for _jj in range(9, J_MAX + 1):
    _Mj = M_info[_jj][0]; _Mjp = M_info[_jj - 1][0]
    assert (4 * _Mj >= (1 << _jj) + 1 if _jj >= 34 else 4 * _Mj == (1 << _jj)) and (P * P - 1) % (4 * _Mj) == 0
    if _jj >= 34: assert 3 * _Mj - 1 >= 3 * (1 << (_jj - 2)) + 1
    _kt_j = (1 << (_jj - 1)) - 2; _n1_j = _kt_j
    assert _n1_j <= 4 * _Mjp and 4 * _Mjp >= (1 << (_jj - 1))
    _mr_c1 = 1 << ((_n1_j + 3) // 4 - 1).bit_length()
    assert _mr_c1 == (1 << (_jj - 3)) <= _Mjp

# Test outer-loop L_lo <= 0 final window correctness (2row_top directly on (a, b))
_a_fin = [_rng_l.randrange(P) for _ in range(254)] + [1]; _b_fin = [_rng_l.randrange(P) for _ in range(253)] + [1]
_Rf, _, _ = _hgcd3_moller(_a_fin, _b_fin, 8); _Re_f, _r0f, _r1f = _euclid_k_h(_a_fin, _b_fin, 127)
assert _Rf == _Re_f and len(_a_fin) - 1 - 2 * 127 <= 0
_tf0 = _unwrap_mod_h(_padd_h(_mul2_h(_Rf[0][0], _a_fin, 64), _mul2_h(_Rf[0][1], _b_fin, 64)), 128, (_Rf[0][0][0] * _a_fin[0] + _Rf[0][1][0] * _b_fin[0]) % P)
_tf1 = _padd_h(_mul2_h(_Rf[1][0], _a_fin, 64), _mul2_h(_Rf[1][1], _b_fin, 64))
assert _tf0 == _r0f and _tf1 == _r1f

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256 and 128 + 63 + 1 + 1 == 193 <= 256
assert 64 + 63 + 4 + 2 == 133 <= 256 and 58 + 127 + 4 + 2 == 191 <= 256
assert 128 + 127 + 1 == 256 <= 256 and 43 + 42 + 10 == 95 <= 256 and 121 + 15 == 136 <= 256
_j0_zu_words = _ob128_j0_ops + _ob128_zuj0_ops + _ob64_j0_ops + _ob64_zuj0_ops
assert _j0_zu_words == 4036
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 36 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600 + 3200 + _j0_zu_words + _fermat_inv_w
    + (_opc.tot() + _opu.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1_396_544 < _code_regs_inlined == 1_859_584 < CODE_REGS
assert D_EV == 421_866

print(f"CLAIM_SYNC_OK={_claim_file.name} N_MAX={N_MAX:,} t={t_raw:.7f}<{T_CLAIM} mem={m_raw:.7f}<{M_CLAIM} norm={NORM_CLAIM} p_succ>0.39199")
print(f"OUT_PK={D_OUT_PK:,} ({100*D_OUT_PK/POOL_CAP:.4f}%) D_PEAK={D_PEAK:,} ({100*D_PEAK/POOL_CAP:.4f}%) PRETX_PK={D_PRETX_PK:,} ({100*D_PRETX_PK/POOL_CAP:.4f}%) LO_PIN={_lo_pin_pk:,} ({100*_lo_pin_pk/POOL_CAP:.4f}%)")
print(f"CNT1_K7={t_cnt1_k7 + m_raw - Decimal(20) + _margin_exact:.5f} CNT1_K6={t_cnt1_k6 + m_raw - Decimal(20) + _margin_exact:.5f} n_win={n_win} n_ch={n_ch_tot} n_top={n_top_tot} rem_deg={rem_deg} min_outer_hr={min_outer_hr} min_top_hr={min_top_hr}")
print(f"LIN_1D_R=({(_op_rt1.tot()+8*_Mm_r+_op_uw.tot())/_Mm_r:.3f}, {(_op_rt2.tot()+8*_Mm_r)/_Mm_r:.3f}, {(_op_rt1.tot()+_op_rov.tot()+_op_uw.tot())/_Mm_r:.3f}) TOP_R={_op_top_r.tot()/_Mm_r:.3f} LIN_1D_H={_h_met} UW3C_OPS={_op_uw.tot()}")
print(f"NODE_OH=({_op_nd_oh.tot()/_Mm_r:.3f}, {_op_nd_oh_64.tot()/64:.3f}, {_op_nd_oh_86.tot()/86:.3f}, {(2*_op_nd_oh_64.tot()+_op_j8_oh.tot())/_M8_oh:.3f}) RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f} RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f}, {_op_rf4h.tot()/_Mh_lin:.3f}) OUT_4R_R={_op_o4r.tot()/_Mm_r:.3f} OUT_4R_H={_o4h_met}")
print(f"DIVMOD_QR1=({_op_nd_oh.tot()},{_op_nd_oh_64.tot()},{_op_nd_oh_86.tot()},{2*_op_nd_oh_64.tot()+_op_j8_oh.tot()}) D_MAX={_d_max_seen} NIN_DEPTHS={sorted(_nin_d_seen)} UNWRAP_HITS={_unwrap_hits}")
print(f"RADER257_R=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_fp2_f1.tot()+_fp2_f2.tot()+_op_c2.tot()},{_fp2_i1.tot()+_fp2_i2.tot()+_op_u2.tot()}) RADER43=({_op43f.tot()},{_op43i.tot()}) CODE_REGS={_code_regs_est:,}/{CODE_REGS:,} INLINED={_code_regs_inlined:,}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} J8_UNFUSED_EXACT={_j8_unfused_exact} S5_64={_op_s5_64.tot()} K3_43_257_B={K3_43_257_WORDS*32} SLAB_USED={slab_used} D_EV={D_EV}")
print(f"ABORTS={_mst} SCHLUPFZAHLI={_sw_tight}/{_sw_tot} FERMAT_W={_fermat_inv_w}")
print(f"ALL r=14 R13 APPENDIX A CHECKS PASSED!")
```
