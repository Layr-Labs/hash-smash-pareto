# Ordinary Collision Bound for Orchard Poseidon `r = 15` (`poseidon-orchard-r15-prefix-v1`) -- Revision R11 (Wave-11b Hardening: Unfused `q_hat` NTT Update, `K3_43_257` Table, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts)

**Target:** `poseidon-orchard-r15-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 15` partial rounds `4..18`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(15) = 216 + 21 * 15 = 531`), projected by `hashsmash-orchard-tm-v1`.
**Revision R11 Summary (Wave-11b Hardening on Unsubmitted `R10` `c0fe366b`, `0.00000` b Score Delta):** Closes `B-1`, `M-1` (`j = 48` N/A; top levels `j = 42..46` + `3*43*257` table itemized), `m-1`, `M-2`, `MAJOR-A`, `H-BATCH-2` `eff_cnt` precision, and Appendix A `constants_sha256` pinning with zero change to `N_max`, `footprint`, `time_log2 = 55.96620`, `memory_log2_bytes = 54.76157`, `success_probability = 0.39199`, or `normalizedTimeMemoryLog2 = 90.72777`:
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, verifies bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory across every regime active in `r = 15`: **1D Real** (`j = 8..33`, `26*M + 5`) and **1D Herm `4m/3m`** (`j = 34..46`, calling real `_fp2_m4_op` -> `36*M + 8` and real `_fp2_m3_op` -> `40*M + 8`, strictly covering Karatsuba's `4 mul + 5 add = 9` ops per `F_{p^2}` multiply; `2D_fp` is N/A because `J_MAX = 46 < 49`). Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2)*M_j` for ALL `j = 8..46` (1D Real: `47*M+395 <= 68*M`; 1D Herm `4m`: `57*M+398 <= 87.256*M - 1`; 1D Herm `3m`: `61*M+398 <= 71.256*M - 1`, incl. `j = 45` asymmetric `kr0=False, kr1=True` and `j = 46` both-dropped `kr0=False, kr1=False`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= lump[j]` alone (`>= 63.256*M`).
2. **`M-1` (`j = 48` N/A; top levels `j = 42..46` & `K3_43_257_WORDS` itemized):** Because `J_MAX = 46 < 48`, `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB` table, `sc_eff = C48 * W_{2^31}^{k_r}`, `g48` stepping, `_W31_gt` order check) is **N/A** for `r = 15`. For the actual top levels `j = 42..46` (`odd = (3, 43, 257)`, `M_46 = 17,798,881,345,536`), `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B) is itemized inside `SLAB_D` `tbl_bytes` (`412,323,211,584` B; `slab_used = 1,106,832,816,448` B = `25.1665%` of `SLAB_D = 2^42`, zero `footprint` change), with sample `(k_3, k_43, k_257)` table identity verified in Appendix A.
3. **`m-1` (`1D M1r2_t = 4*BM` on `hi` in `TwoEndedArena` for all `j <= 46`):** Pushes `j{j}_M1r2_t = 4 * BM` on `hi` for all `j = 32..46` (`t1_live <= 25 * BM <= 30 * BM`; `D_PEAK = 30,067,691,649,761,280` B unchanged, `D_EV = 589,812`, `D_SB_EV = 589,824`, `+65,534` events), updates `_peak_stage_d_jm` (`j_max = 47` OOM), and runs `run_sub_arena()` on `j = 8..31` confirming `M1r2_t = 4 * BM` fits inside `SLAB_D - tile_c - tbl_bytes` across every `j <= 46`.
4. **`MAJOR-A` (`_b7_wc` derived base-case receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update) and itemizes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) inside `CODE_REGS` (`1,194,368` B = `56.95%` shared; `1,657,408` B = `79.03%` `2x`-inlined `< 2,097,152` B).
5. **`M-2` (All four `deg(q) <= 1` / `d0 - d1 > 1` `ABORT` guards live + non-vacuous unit tests):** Adds base-loop `d0 - d1 > 1` guard, `_check_pre_crt3_deg` helper, distinct counters (`aborts_base`, `aborts_base_exit`, `aborts_pre_crt3`, `aborts_post_midq_early`, `aborts_post_midq`), tightened anti-doubling guard `(Mr == 2^(j-2)) if j <= 33 else (2^(j-2) <= Mr < 2^(j-1))`, `_op_dq.mul >= 381 + 10*M`, `_op_mq_only.mul >= 381`, and direct non-vacuous unit tests for all four guard classes (base-exit, post-midQ early-return, post-midQ, and recursive depth-1 `aborts_pre_crt3`).
6. **`H-BATCH-2` honesty & `constants_sha256` pin:** States precisely in `claim.json` and Section 9.2 that power-of-two rows (`j = 8..33`) use `cnt = 2` (`k <= 6`), while Hermitian rows (`j = 34..46`) use intrinsic `eff_cnt = min(1024, 2 * pr_n3)` (`514` at `j = 34..41`; `1,024` at `j = 42..46`, `k <= 7` streamed 1 slice resident in 256 regs). Also executes the canonical `constants_sha256` pin (`3d146806ad0d9f06eb645c4d977df0e8865abda5949bdafd0e5a4432fe210d19`) inside Appendix A directly.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 55.96620` (`N_max = 37,354,427,691,040,440,926` primitive operations; raw `log2(N_max / 531) = 55.9653450`, `+0.0008550` bits upward margin)
- `memory_log2_bytes = 54.76157` (`footprint = 30,522,442,789,158,912` bytes; raw `log2(footprint) = 54.7607199`, `+0.0008501` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed into `N_max`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `55.96620 + max(0, 54.76157 - 20) = 90.72777` (`+0.00000` bits delta vs unsubmitted `R10` `c0fe366b` and superseded live `R9` `4c1b4269-07c9-459d-9f0a-7adeb24ed21d` at `90.72777`; `+0.03411` bits honest repair cost vs prior `R8d` `9ad90c9f-eef3-4e79-9aa3-1e3de52ccea5` at `90.69366`; **`-0.05435` bits** vs prior live `R6f` `e327ef83-6f1b-4f79-bceb-0963bd606324` at `90.78212`; **`-0.11179` bits** vs top rival `#1` `55e84dff-f30c-4977-b935-20b92b474073` at `90.83956`; **`-0.19852` bits** vs `accepted` `#1` `5184113b-c0c1-4de9-8d86-f824ce93c614` at `90.92629`; and `-0.07700` bits below rival `#1` `90.83956` even in the worst-case `cnt = 1, k <= 6` fallback).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 15)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..18` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). The digest is the canonical 32-byte little-endian encoding of the final coordinate 0. An ordinary collision requires two distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal complete final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted at Runtime):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is a bijection on `F_p` with inverse `x -> x^{d_5}` where `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0` and `(p - 1) mod 2^33 == 2^32 != 0`). No real `F_p` transform ever uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)` (and `463 | (p - 1)`). Note `(p - 1) mod 7 == 4 != 0` and `(p + 1) mod 7 == 6 != 0`, so Rader-43 uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Section 6.2, Appendix A Check #4b) rather than assuming `7 | (p - 1)`.
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` (since `5^{(p-1)/2} == -1 mod p`) up to length `2^33 * 3 * 43 * 257` (approx `2^48.02`).
   - Normalization denominator: `C(15) = 216 + 21 * 15 = 531` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, and `C_0 = (2^65 + c_{0,2})^5 in F_p`. Because `x -> x^5` is bijective on `F_p`, `(U, V) <-> (nk, rho)` is an exact bijection. After round-0 MDS multiplication and round-1 constant addition, the three inputs to round-1 S-boxes are affine forms
`L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` for `j in {0, 1, 2}`.
The `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 mod p` defines a unique base point `(U_0, V_0)` with `L_1(U_0, V_0) = L_2(U_0, V_0) = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` yields `L_0(U_0 + d_u tau, V_0 + d_v tau) = kappa_0` (constant in `tau`), while `L_1 = delta_1 tau` and `L_2 = delta_2 tau` with `delta_1, delta_2 != 0 mod p`.

Applying round-1 S-boxes yields `(kappa_0^5, delta_1^5 tau^5, delta_2^5 tau^5)`. Substituting `W = tau^5` (bijective in `tau`), the state after round-1 MDS is strictly affine in `W`: `S^(1)(W) = a + W * b in F_p^3`. The map `mu: F_p -> [0, p)^2` via `tau = W^{d_5}`, `U = U_0 + d_u tau`, `V = V_0 + d_v tau`, `nk = U^{d_5} - c_{0,0}`, `rho = V^{d_5} - c_{0,1}` is injective: distinct `W_1 != W_2` produce distinct canonical 64-byte messages `mu(W_1) != mu(W_2)`.

The remaining permutation consists of 2 full rounds (`2, 3`), `r = 15` partial rounds (`4..18`), and 4 full rounds (`60..63`), totaling `2 + 15 + 4 = 21` S-box layers. Thus the digest along the line is a univariate polynomial `F(W) in F_p[W]` of degree at most `D = 5^21 = 476,837,158,203,125`. Direct highest-power propagation on the deployed Orchard/Pallas constants confirms the leading coefficient is nonzero:
`f_D = 0x2a738673c8ae686e8f92b92654e363a65d6c4f1e9224c0e008dbdd7bca49e332 != 0 mod p`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` drawn from fresh algorithmic coins (budgeted up to `64` 255-bit rejection draws in Stage A), expand the odd part of `F(c + s)`:
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1)/2 = 238,418,579,101,562`.
The leading coefficient of `g_c(t)` is `f_D != 0` (independent of `c`), so `deg(g_c) = m` identically for every `c in F_p`. Let `g_tilde_c(t) = f_D^-1 g_c(t)` be monic. Any root `S in F_p*` of `g_tilde_c(S) = 0` that is a quadratic residue (`S = s^2`, `s != 0`) gives `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`, hence an exact ordinary collision `(mu(W_1), mu(W_2))` on `poseidon-orchard-r15-prefix-v1`.

Because `S in F_p*` is a nonzero quadratic residue if and only if `S^{(p-1)/2} = 1`, the usable roots are precisely the roots of `gcd(g_tilde_c(t), t^{(p-1)/2} - 1)`. Since `p - 1 = 2^32 Q_odd` with `Q_odd = (p - 1)/2^32` odd (223 bits, popcount 46, 128 consecutive zero bits immediately following bit 222, asserted in Appendix A), `(p - 1)/2 = 2^31 Q_odd`. Applying 31 Graeffe squaring steps produces the degree-`m` monic polynomial `g^(31)(Y)` whose roots are the `2^31`-th powers of the roots of `g_tilde_c`:
`g^(k+1)(t^2) = (-1)^m g^(k)(t) g^(k)(-t)`, `k = 0..30`.
Then `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is strictly square-free (since `p` does not divide `Q_odd`) and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero quadratic-residue roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on an explicit 256-bit word RAM with a fixed **387-word register file** (`256` field registers + `131` integer registers, `12,384` bytes counted inside memory footprint):
- **Unit charges (weight 1 each, divided once by `C(15) = 531` at the end):** canonical `F_p` addition, subtraction, multiplication; 256-bit load, store, modular add/sub, bitwise op, shift, compare, conditional branch, and uniform random word draw.
- **No unit-cost inversion or exponentiation:** every `x^5` costs 3 `F_p` multiplications; batch inversion uses Montgomery's trick (`3` MULs per element plus one scalar Fermat inversion); offline tiny-scalar derivation (`<= 1,000,000` ops, `preprocessing_log2 = 20`) is explicitly summed into `N_max`.
- **Memory (`memory_log2_bytes`):** Total bytes equal peak live two-ended pool extent (`max(Stage C, Stage D)`) plus static working slab (`slab_D = 2^42` B) plus conservative code/register/constant allocation (`2 MiB = 2,097,152` B).
- **Register-resident radix-2 pass costs** (`k in {1..7}`, holding ONE `2^k`-word block plus `2^k - 1` distinct block twiddles plus `1` scratch temp inside `2^k + (2^k - 1) + 1 <= 256` field registers, streaming sequentially over `cnt` slices in RAM):
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`k = 7..1`: `269, 141, 77, 45, 29, 21, 17`), dominating (`>=`) `(2^k - 1) + 4k` for all `k = 1..7` and dominating (`>=`) `2k + (2^k - 1) + 15` for all `k >= 3` (at `k = 1, 2`, `OB_CONST` is `17, 21` vs `18, 22`, noted explicitly rather than claiming strict dominance). `OB_PER_POS[k] = 2 * 2^k + 3 * k * 2^{k-1}` (`k = 7..1`: `1600, 704, 304, 128, 52, 20, 7`).
  - **Per-slice loop control (with explicit `+cnt` base-pointer advance):**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`
    (`1,413` at `cnt = 1,024`, `361` at `cnt = 257`, `13` at `cnt = 2`, `9` at `cnt = 1`). The `+cnt` term charges 1 explicit base-pointer advance op per streamed slice; within-slice stride offsets and 8-way unrolled group base offsets are immediate displacements folded into loads/stores.
  - **Per-slice `k = 7` extra overhead:** `K7_SLICE_EXTRA = 4` is charged **literally per slice (`4 * cnt`)** whenever `k == 7` (NOT once per block).
  - Per-block call cost:
    `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (4 * cnt if k == 7 else 0)) + 2`.
  - For Stage C/D `pow2_c` / `r3p2_c`, the ledger charges `max(2.20 * ceil(a/7), honest_perword(a, eff_cnt) - 1.5*a)` using exact DP `col_pass_ops` (calling derived `_meter_slice_loop(cnt, k == 7)` with `_k7_spill_extra_model() == 4`) at explicit legal batch widths (`cnt = 2` for Stage D real 1D nodes `Q = 1` with `k <= 6` ONLY; intrinsic `eff_cnt = min(1024, cnt * Q)` when a Hermitian 1D node is divisible by `Q in {257, 43*257}`; `cnt = 1` strictly sequential for C2N Newton `k <= 42` and 1D outer chunks; `cnt = min(B, 1024)` / `min(n2, 1024)` for 2D `k >= 43`). **Stage C `M-1` fix:** `pow2_c` accepts `apply_j0_disc`, and `best_1d_c2n` enforces `disc_cnt1 = False` (`eff_cnt == 1` gets **zero** `-(2^kl - 1)/2^kl` trivial-twiddle discount); for `eff_cnt >= 2`, the `j = 0` trivial-twiddle and disjoint `zu` layer-0 credits are `_OpC`-metered across `k = 1..7` and exhaustively audited against `_dp_splits` (Appendix A Check #2b), and the 4 straight-line `j = 0`/`zu` kernels (`129,152` B) are itemized inside `CODE_REGS`. Disabling `j = 0` credit everywhere (even `eff_cnt >= 2`) adds only `+2,994,302,309,049,540` ops (`+0.00012` bits, `90.72789`).
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident in registers (`2 * 128 + 127 + 1 = 384 > 256` field regs) is explicitly forbidden and asserted against in Appendix A Check #5b and `build_row_d`.

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131` Int; Zero Simultaneous `k = 7, cnt >= 2`)

Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` slices in RAM. In-place 3-instruction butterflies require exactly `1` scratch field register (`DIF`: `t = u - v; u = u + v; v = t * w`; `DIT`: `v = v * w; t = u - v; u = u + v; v = t`):

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 131`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| Streamed `ob128` (`k = 7`, any `cnt`, 1 slice resident) | `128` | `127` | `1` | **`256`** | `<= 24` |
| Resident-table `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`, 1-scratch) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 37/48` Pass 0 (`k_io = 4`, `Q = 48`, `m = 37`, `max_u K_u = 19`) | `48` | `15 + 2` | `8 + 1 + 38` | **`112`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` online-derived consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (2-pass even/odd `M = 128`, `W_128` res., `1.0x` storage) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `eval_L_r15` (`126` literal loads/call billed) | `15` | `0` (or `126` res.) | `0` | **`15` (`141`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

Note: the `ob128` (`k = 7`) metered simulation in Appendix A Check #5b verifies `_ob128_ops == 1600`, `128 + 127 + 1 == 256 <= 256`, `tw`-build phase `21 + 127 + 2 = 150 <= 256`, `155 <= OB_CONST[7] = 269`, and rejects `k = 7, cnt = 2` simultaneously resident (`384 > 256`). All integer loop/address/stride variables stay inside the `131`-word integer register file (`<= 32 <= 131`).

---

## 4. Stage B: `317`-Op + `126`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`125 ADD + 192 MUL = 317` Arithmetic + `126` Literal Loads)

Using the sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021), we push all partial-round lane-1 and lane-2 round constants forward into round 60, and factor each partial round's linear matrix backwards from round `18` down to round 4 as `M_curr = M_sparse^(k) * diag(1, M_hat_k)`. Propagating diagonal lane scales `(s_{0,k}, s_1, s_2)` removes 15 S-box output MULs, 2 round-`k=0` MULs, 3 round-2 slope MULs, 12 full-round column-0 MULs, and 11 MULs + 4 ADDs in round 63 (`OUTSCALE = M_63_s[0][0] = 0x35bd55d9e434c2aef91a82f93e86c977b483897d33626e065af5dec5b5ab2eda`, folded into Stage B scaling).

Counting every round explicitly (`24` ops round 2, `27` round 3, `10` partial round `k = 0`, `12` each partial rounds `k = 1..14`, `72` full rounds `60..62`, `16` round 63 output row), `L(W)` executes exact **`125 ADD + 192 MUL = 317` arithmetic ops plus `L_LOADS(15) = 5 * 15 + 51 = 126` nontrivial constant-literal loads** (`118` distinct, zero `{0, 1}` literals; `318` core + `127` loads incl. `OUTSCALE` inside the probe). `F-COST-LOADS` is metered and verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 15)` in Appendix A Check #12. Embedded `(P, MDS, RC)` constants are pinned via SHA-256 (`3d146806ad0d9f06eb645c4d977df0e8865abda5949bdafd0e5a4432fe210d19`) matching `pareto/orchard-pallas-constants.json` (`ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`) and `f_D_r15` in `experiments/exp_r15_probe.py`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H in F_p*` have order `h = 3 * 2^32 = 12,884,901,888` (`(p - 1) mod h == 0`) and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`. Set
`K = ceil((m + 1) / h) = 18,504`, `n1 = K * h = (2K) * h' = 238,422,224,535,552`.
Every point `x = c_i^2 (eta^2)^j` on the `2K` cosets of `H'` (domain `O1'`, size `n1`) has an explicit square root `s = c_i eta^j in F_p*` updated in 1 MUL (`s <- s * eta`, `s_inv <- s_inv * eta_inv`). Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 f_D)) * s^-1 (L(c + s) - L(c - s))` bills all `126` literal loads per call (`B_PER_PT = 2 * (317 + 126 + 29) + 8 = 952` ops/pt), followed by one Graeffe-domain extension `EXT_GR` (using the upgraded `GT 37/48` `X_CONV` and `loop_ctrl(+cnt)` / `K7_SLICE_EXTRA * cnt` `INNER_H_TOT`) plus `2 * n1` margin:
`ROW_B = 952 * n1 + EXT_GR + 2 * n1 = 287,617,648,941,378,262` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 37/48` Outer `V^T D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, each step computes `g^(k+1)(x^2) = (-1)^m g^(k)(x) g^(k)(-x)` with folded scaling (`7 * n1` ops) and one length-`2K` zero-scaling Toeplitz extension `EXT_GR` (plus `10^15` ops/step slack), followed by full interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^45`):** Before allocating `R_O1`/`R_O2`, we compute `h_k = rev(g^(31))^-1 mod t^{2^k}` for `k = 10..45` (`cnt = 1` strictly sequential for 1D `k <= 42`, zero-truncation 2D for `k >= 43`, recomputed from scratch with `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt`), then `q_0` (`3 * c_35`) and `M_1^* = M_1 - q_0 g^(31)` (`2^11 + 1` chunks of length `2^35`), then `q = floor(Y^{2^45} M_1^* / g^(31))` (one length-`2^46` product `2 * fq + iq`), evaluate `q(O1)` and `q_0(O1)` (charged as one full `EXT_SQ`), apply `R_0(y) = -(y^{2^45} q_0(y) + q(y)) g^(31)(y)` on `O1` (verified in Appendix A Check #7) alongside batch inversion of `G_{O1}` (`9 * n1` folded setup), and extend `R_0: O1 -> O2` (`EXT_SQ`). Peak pool during C2N is `3.0 * n1 < 4.0 * n1` (since `4 * 32 * 2^45 = 4.504 PB <= 2 * B_N1 = 15.259 PB`).
3. **177 Value-Domain Montgomery Squaring Steps + Exit (Zero-Scaling Lagrange Folding):** Storing `A1_til = A / M2(y_k)`, `k1_til = -M2(y_k)^2 * in12[k] / (h * G)` on `O1` and `A2_til = A / M1(z_t)`, `G2_til = G / M1(z_t)`, `e2_til[t] = M1(z_t) * in21[t] / h` on `O2` cancels all Lagrange and `1/h` factors from both Toeplitz passes (Appendix A Check #11): `13 * n1` per bit-0 step (`132` steps) and `15 * n1` per bit-1 step (`45` steps), with `+3 * n1` in `C_STEP1` and `+1 * n1` in `C_EXIT` (`11 * n1`). Stage C peak stays strictly at `4.0 * n1` (`e2_til` is `32 * K` B inside `slab_D`, `q_in` overwrites `A1_til`, `q_out` streams into `A2_til`).

### 5.1 Revision R9 Kernel Configuration: Good-Thomas `3 x 2^14` / `3 x 2^15` `37/48` Outer `V^T D V` FFT

All inner transforms keep standard `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` field regs incl. `e2_til`; native-coset `X^h - u_k^h` honestly rejected in Appendix A Check #10) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`) charging full `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt`:
- `INNER_F_TOT = 14,303,817,080,834,456` ops (`+26.08T` vs R8 pre-`+cnt` / `4*cnt`).
- `INNER_H_TOT = 13,941,233,274,721,064` ops (`+20.49T` vs R8 pre-`+cnt` / `4*cnt`).

For the outer length-`K` / length-`2K` Toeplitz convolutions, R8b replaces R8's pure power-of-2 `5/8` FFT (`Lx = 65,536, M_act = 40,960` for `geo_ext`; `Lx = 131,072, M_act = 81,920` for `x_conv`) with **Good-Thomas `3 x 2^14 = 49,152` (`geo_ext`) and `3 x 2^15 = 98,304` (`x_conv`) keeping `37/48` cosets (`M_act = 37,888 >= 2K - 1 = 37,007` and `M_act = 75,776 >= 4K - 1 = 74,015`)**:

| Outer Schedule (all full `k_io` `ob`, `+cnt`, `4*cnt`, `lp = 0`) | Pass 0 Regs (`<= 256`) | `M_act` (`geo`/`xco`) | `GEO_EXT` (ops) | `X_CONV` (ops) | Notes |
| --- | ---: | ---: | ---: | ---: | --- |
| Pure pow2 `5/8` (`R8b-simple` fallback) | `21` | `40,960` / `81,920` | `34.7e15` | `36.3e15` | Baseline outer |
| `GT 145/192` (`k_io = 6, rem = (1,)`, tw regen) | `239` | `37,120` / `74,240` | `31.8e15` | `32.9e15` | `ob2` adds extra RAM roundtrip |
| `GT 73/96` (`k_io = 5, rem = (2,)`) | `130` | `37,376` / `74,752` | `30.8e15` | `32.1e15` | Good, `ob4` |
| **`GT 37/48` (`k_io = 4, rem = (3,)` / `(4,)`) [SELECTED]** | **`112`** | **`37,888` / `75,776`** | **`30.9e15`** | **`32.3e15`** | **Optimal `ob8`/`ob16`, zero tw regen!** |
| `GT 19/24` (`k_io = 3, rem = (4,)`) | `34` | `38,912` / `77,824` | `30.8e15` | `32.2e15` | Larger `M_act` |

(Selection note: `GT 37/48` beats `GT 145/192` by `-0.019` bits under honest full-`k_io` `ob` billing with NO twiddle regeneration, uses only `112 <= 256` field registers in Pass 0 incl. all `19` active twist/step register pairs, and keeps `37,888` / `75,776` strictly divisible by `128` for `ob128m`.)

**Exact Pass 0 execution and accounting (`n = (2^a2 * n1 + 3 * n2) mod Lx`, `k mod 3 = k1`, `k mod 2^a2 = k2`, zero L0 pruning):**
1. **Input sparsity (compile-time index pattern, zero inner branches):** Because `2^a2 < K_in < 2 * 2^a2` (`K_in = 18,504` at `a2 = 14`; `2 * K_in = 37,008` at `a2 = 15`), every `n2 in [0, 2^a2)` has exact count `n_two = K_in - 2^a2` triples with 2 nonzeros (`2,120` / `4,240`), `n_one = 2^a2 - n_two` triples with 1 nonzero (`14,264` / `28,528`), and `n_zero = 0`. Every unit `u in [0, unit)` (`unit = 1,024` / `2,048`) has `max_u K_u = 19` active inputs (asserted across all `1,024` / `2,048` production units in Appendix A Check #5).
2. **Untwist & sparse `r3` (independently traced minimal-op upper bounds):** Holding `<= 19` running scalars `w_i(p)` and `<= 19` constant step scalars `step_i` in registers (`48 data + 15 tw + 8 base/step + 2 r3 const + 1 scratch + 38 = 112 <= 256` field regs), untwisting + advancing costs `2 * K_in` muls (`+6 * unit` extra slack). Independent arithmetic tracing over all triples (explicitly counting `6` ops for each of the `707` / `1,413` `{a1, a2}`-only 2-nonzero triples, verified bit-exact against `V` and `V^T` in Appendix A Check #5) gives forward `30,325 <= 39,128` (`+8,803` headroom) and transpose `60,973 <= 71,896` (`+10,923` headroom) at `Lx = 49,152`, and forward `60,651 <= 78,256` (`+17,605` headroom) and transpose `121,947 <= 143,792` (`+21,845` headroom) at `Lx = 98,304`. Forward `r3` charges `5 * n_two + 2 * n_one`; transpose `r3` (symmetric `V^T` using `+w_3`, NOT `w_3^-1`, with `1/3` folded into `D_br`) charges `7 * n_two + 4 * n_one`.
3. **Full 4-layer `ob16` in Pass 0 (zero L0 pruning):** Charges full `(3 * 4 * Lx) // 2` DIF ops (fwd) and `(3 * 4 * Lx) // 2` DIT ops (trn), single `M_act` store/load, explicit zero-fill (`Lx - K_in` fwd, `Lx - M_act` trn), and drops the `11` inactive cosets `k mod 48 in {37..47}` in registers before storing `M_act`.
4. **Middle pass & fused `ob128m`:** `geo_ext` runs `rem = (3,)` (`ob8`, `4 + 3 + 7 = 14`); `x_conv` runs `rem = (4,)` (`ob16`, `4 + 4 + 7 = 15`); both execute exact `col_pass_ops` at `VCNT = 3,072` (divides both `H_SUB` and `H_HALF`!). Center pass `ob128m` charges `662 + 3200 * VCNT + loop_ctrl(VCNT)` per `128`-pt block (`193 <= 256` regs, streamed `D_br`).
5. **Exact `11 x 11` Decoupled Vandermonde `D_br` (Section 7.2):** Dropping `dr_q = {37..47}` decouples into `unit` independent `11 x 11` linear systems with a single matrix `V_{i,j} = w_48^{-(37+i)(37+j)}`, inverted online once inside `Row_SETUP_ONLINE = 10^13` and verified bit-exact over Pallas `F_p` at both `Lx = 768` (`unit = 16, M_act = 592`) and `Lx = 6,144` (`unit = 128, M_act = 4,736`, exact `ob128m` width) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 30,900,273,581,015,622` (`M_act = 37,888`, `fp0 = 464,232`, `tp0 = 477,616`)
- `X_CONV = 32,280,380,185,019,526` (`M_act = 75,776`, `fp0 = 928,464`, `tp0 = 955,232`)
- `EXT_SQ = 59,507,907,742,684,534`, `EXT_GR = 60,162,846,734,461,654`
- `C_GRAEFFE = 1,992,989,962,154,376,136`
- `C_STEP1_C2N = 252,288,385,860,623,982` (`disc_cnt1 = False`, `ODD_C[257] = 33.0`; full `M-1`-off sensitivity `255,282,688,169,673,522`, `+2.994e15` ops = `+0.00012` b)
- `C_LOOP = 21,635,866,879,774,829,868`
- `C_EXIT = 152,538,733,536,275,762`
- **Total `Row C` = `24,033,683,961,326,105,748`** ops (`+248.05T` vs `R8d` from `ODD_C[257] = 33.0` under `_meter_slice_loop(128) = 181` and `disc_cnt1 = False`; `-5.77%` vs prior `R6f` `e327ef83`).

---

## 6. Stage D: Moller Pure-Matrix HGCD (`moller3` + `O(1)` 3-Coeff CRT3 Unwrap + `2row_top`) & Explicit 4-Row CRT `X^M - {1, -1, i, -i}` (`j_max = 46`, `DROP_FROM = (45, 46)`)

Revision R11 hardens unsubmitted `R10` (`c0fe366b`, `90.72777`, `0.00000` b delta; direct live predecessor `R9` `4c1b4269-07c9-459d-9f0a-7adeb24ed21d`, `90.72777`) by closing every Wave-11b contract item (`B-1`, `M-1` top levels `j = 42..46`, `m-1`, `M-2`, `MAJOR-A`, `H-BATCH-2` `eff_cnt` precision) on top of `R10`'s repaired Stage D state (zero `B-1` wraparound, zero `Mr` `bit_length()` doubling, explicit `a[4*M]` fold, `_OpC`-metered `59`-op 3-coeff CRT3 unwrap, zero-op integer-degree `d0 - d1 > 1` `ABORT` guard, `_OpC`-metered coeff-domain `divmod(3M+1, 3M) + Q*R1`, zero undercharged `Ro` pre-transform or linear budgets, zero un-modeled outer arena overflow, zero bare `ctrl += 64`):

- **Explicit Moller pure-matrix HGCD (`_hgcd3_moller`, `M_j = M_info[j][0]`, `n1 = kt`):** Internal recursion returns `(R, d0, d1)` -- the `2 x 2` matrix `R` plus two integer degrees (zero field ops), eliminating `Apply 2`. Every recursive call takes `j_lvl` explicitly and pins `Mr = M_info[j_lvl][0]` directly (no hardcoded `1 << (j_lvl - 2)` and no `bit_length()` doubling fallback). Passing `n1 = kt` strictly at the parent and `n1_c1 = kt // 2` (odd `2^{j-2} - 1`) at the child avoids `Mr_c1` doubling (asserted across `j = 9..46` in Appendix A Check #13). Inside `nd[j]`, Apply 1 computes `R1 * (a, b)` via a `4M + 1 -> M` 3-row fold (`_fold3_4m_op` explicitly folds `p[4*M]` into `a0` at `k = 0` since `X^{4M} == 1` mod `(X^M - 1)(X^M + 1)(X^M - i)`, costing `30 * M + 4` for `(a, b)`, dropping `add_r = 8 * M`) modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i`. Across all `n_in <= 4 * M_j`, `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M` (while `deg(t2) <= 2*M - 1 < 2*M` strictly). Because `p(X) = sum_{t=0}^{3M+1} p_t X^t` reduces to `y[t] = p_t - i * p_{3M+t}` for `t in {0, 1}`, all three overflow coefficients (`c0_0 = r0[3M]`, `c0_1 = r0[3M+1]`, `c1_0 = r1[3M]`) are recovered in **`O(1)` (`59` ops total = `19 ld + 14 mul + 14 add + 12 st`, `_OpC`-metered via `_unwrap_crt3_3coeff`)** via `p_{3M+t} = i * (y[t] - p_t)` using `p0_0, p0_1, p1_0` and unwrapped cleanly. All four `d0 - d1 > 1` `ABORT` guard classes (base-loop/base-exit, post-midQ early return, post-midQ, and recursive depth-1 pre-CRT3 via `_check_pre_crt3_deg`) are live with distinct counters and non-vacuous unit tests alongside inline `deg(q) > 1` `ABORT`. For `R1q`, intermediate `deg-1 divmod(3M+1, 3M)` (`midQ_only = 21*M + 390`, `inv_mod = 381` straight-line Fermat `P - 2`) uses either coeff-domain `Q * R1` (`14*M + 14` on early return; fused `midQ + coeff Q*R1` costs `2,630` / `2,644` ops at `M = 64` for `len(R1) = 64, 65` `<= 4,096`, `3,414` ops at `M = 86`, strictly `< 32 * 2^{j-1}` for all `j = 8..46`) OR the explicit **unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero extra arena memory, `t2` strictly 2-row CRT mod `X^{2M} - 1`: `26*M + 5` 1D Real, `36*M + 8` 1D Herm `4m`, `40*M + 8` 1D Herm `3m` calling real `_fp2_m3_op`; `2D_fp` N/A since `J_MAX = 46 < 49`). Both fit inside `lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..46` (1D Real: `47*M+395 <= 68*M`; 1D Herm `4m`: `57*M+398 <= 87.256*M - 1`; 1D Herm `3m`: `61*M+398 <= 71.256*M - 1`; early-return `35*M+404 <= 63.256*M` in `lump[j]` alone; `j = 45` asymmetric `kr0=False, kr1=True` pays `m1_r2 = 4*cM` and `j = 46` both-dropped `kr0=False, kr1=False` pays `m1_r2 = 4*cM + 4*cMt` with `q_hat` unneeded). Derived base-case `j = 7` worst case: `_b7_wc = 98,208 <= 196,608 = node_D[7]`. Verified bit-exact across depths `d = 0..3` for `n_in in {k, 2*k, 2^j - 1, 2^j, 4*M_j}` on `j = 8, 9` and `j = 10` (`(510, 1020, 1023, 1024)`), hitting `c0_top0 = 30, c0_top1 = 26, c1_top0 = 26, a4m_hit = 24, r1q_len_gt_M = 18, aborts_dbo2 = 12, aborts_base = 13, aborts_base_exit = 1, aborts_pre_crt3 = 1, aborts_post_midq_early = 1, aborts_post_midq = 1, aborts_dgap = 16, max_depth = 3`, plus symbolic `M_info[j]` sizing & divisibility checks across all `j = 8..46`.
- **Outer `2row_top` + explicit 4-row CRT `X^M - {1, -1, i, -i}`:** Because `_hgcd3_moller` returns `Ro` only, every outer window first computes `Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` (`2row_top`, `deg(r0_top) <= 2*M - 1` under `H-NORMAL`; a crossing quotient `deg(q_last) >= 2` aborts inside `delta_norm = 0.001`), then applies chunks `ci = n_ch - 1 .. 0` **top-down** (in-place overwrite safety verified bit-exact with partial last chunk) via explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`cap = 4 * M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4 * M` across all **`65` windows / `97` chunks**, **`min_outer_hr = 5`, binding at `j = 33`** [`k = 4,294,967,294`, `cap = 8,589,934,592`]; bit-exact verified for real `M = 32` [`len = 123 < 128`] and Hermitian `M = 258` [`len = 1,027 < 1,032`]).
- **All 12 `_OpC`-metered linear budgets (`= 1` fails in Appendix A):**
  - `T1_LIN_R = 112` (metered `108.000` = `3,456 <= 3,584` at `M = 32` incl. `30*M + 4` `_fold3_4m`, CRT3, `59`-op `_unwrap_crt3_3coeff`, `8*M` permute; `0` b delta), `T2_LIN_R = 84` (`80.000`), `OUT_LIN_R = 120` (`110.031`).
  - `T1_LIN_H = 152` (`4m: 136.756`, `3m: 148.756`), `T2_LIN_H = 144` (`4m: 120.012`, `3m: 136.012`), `OUT_LIN_H = 162` (`4m: 140.023`, `3m: 152.023`).
  - `RO_FOLD_2R = 36` (`24.000`), `OUT_2ROW_TOP_R = 76` (`72.000`), `OUT_2ROW_TOP_H = 104` (`4m: 92.012`, `3m: 100.012`).
  - `RO_FOLD_4R = 72` (`44.031` real, `44.012` Herm), `OUT_LIN_4R_R = 152` (`144.062`), `OUT_LIN_4R_H = 212` (`4m: 184.035`, `3m: 200.035`).
- **Level schedule & `j = 48` check:** `j = 8..32`: real `M_j = 2^{j-2}` (`cnt = 2, k <= 6`); `j = 33`: real `M_33 = 2^31` (`cnt = 2, k <= 6`, `ex33 = 4.0`); `j = 34..41`: Hermitian `M_j = 257 * 2^{j-10}` (`eff_cnt = min(1024, cnt * 257)`, streamed `k <= 7`); `j = 42..46`: Hermitian `M_j = 3 * 43 * 257 * 2^{j-17}` (`eff_cnt = 1,024`, streamed `k <= 7`, `M_46 = 17,798,881,345,536`, `4 * M_46 | p^2 - 1`). Note **`M-1` (`j = 48`) is N/A for `r = 15`** because `J_MAX = 46 < 48` (asserted in Appendix A: no `W_{2^33}`, no `W_{2^31}^{k_r}` `34.36 GB` table, no `sc_eff = C48 * W_{2^31}^{k_r}`, no `g48` twist, no `_W31_gt` root). For the actual top levels `j = 42..46` (`odd = (3, 43, 257)`), the `(k_3, k_43, k_257)` `F_{p^2}` table (`K3_43_257_WORDS = 2 * 3 * 43 * 257 = 66,306` words = `33,153` `F_{p^2}` = `2,121,792` B) is itemized in `SLAB_D` `tbl_bytes` (`412,323,211,584` B, zero `footprint` change), `j = 45` is asymmetric (`kr0=False, kr1=True`), and `j = 46` drops both rows (`kr0=False, kr1=False`). Both `j = 33 -> 34` and `j = 41 -> 42` set `ok = False`.
- **Outer-loop arena at `j = 46` (streaming `26 * BM_46` at `w = 0`, compacted `w = 1..4`):** Naive un-streamed 4-row caching at `w = 0` (`2 * B_N1 + 30 * BM_46 = 32,345,948,461,989,888` B = **`105.9896%`**) and `lo`-pinned `out_M_coeff` (`2 * B_N1 + 38 * BM_46 = 36,902,462,086,447,104` B = **`120.9201%`**) both OOM `POOL_CAP = 30,518,044,740,550,656` B (asserted in Appendix A). Therefore:
  - **`w = 0` (`n_ch = 5`, static `2 * B_N1`):** Streams all 4 rows (`0` cached NTT rows) inside `26 * BM_46` (`out_M_coeff = 8 * BM_46` strictly on `hi`, `out_in = 4 * BM_46`, `out_acc = 8 * BM_46`, `out_row = 4 * BM_46`, `out_ch_row = 2 * BM_46`), peaking at **`30,067,691,649,761,280` B (`98.5243%`**, `450,353,090,789,376` B headroom), billing un-shared `4*(cM + cMt) + RO_FOLD_2R*M` for `2row_top` plus full `4*(cM + 3*cMt) + RO_FOLD_4R*M` `Ro` re-transform on every one of the `5` chunks.
  - **`w = 1..4` (`n_ch = 4, 3, 2, 1`):** Compacts `(a, b)` on `lo` to `32 * (deg_w + 2)` each (billing `4 * deg` copy ops), caching `out_M_ntt = 16 * BM_46` on `lo` with `out_M_coeff = 8 * BM_46` on `hi` freed after pre-transform and `out_in + out_acc + out_row = 14 * BM_46` on `hi` (`w = 1` peak: **`30,093,915,340,529,600` B = `98.6102%`**, `424,129,400,021,056` B headroom; `w = 2..4 <= 91.2316%`).
  - **`j = 45`:** Full 4-row cache fits at `23,802,485,416,132,608` B (`77.9948%`).
  - **`j_max = 47` rejected:** Check #14 proves all 32 `(DROP_FROM_R0, DROP_FROM_R1, sb)` combos in `[45..48]` OOM `POOL_CAP` (`40,314,664,353,005,568` to `56,262,462,038,605,824` B).
- **Hardened `m-1` kernel metering (zero bare `ctrl += 64`, `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`):**
  - `_meter_slice_loop(cnt, is_k7)` derives `loop_ctrl(cnt)` (`181` at `cnt = 128`, `72` at `cnt = 43`, `361` at `cnt = 257`, `1,413` at `cnt = 1,024`) and `_k7_spill_extra_model() == 4`.
  - `Rader-257` (replacing flat `ctrl += 64` with `_meter_slice_loop(128) = 181`): 1-pass `7,095` fwd / `7,099` inv; 2-pass + `W_128` real `7,414` fwd / `7,418` inv (`<= 8,481 = 257 * 33.0`); full 514-word intermediate-traffic-metered `F_{p^2}` composition **`16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0`** (`32.447` / `32.204` ops/w, `+1.67%` / `+2.41%` headroom; all `257` indices checked, `_dm257 + _op_h2 = 6,022 << ROW_SETUP_ONLINE = 10^13`).
  - `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `_meter_slice_loop(43) = 72`): **`1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0`** (`+22` extra negs: `1,099 / 1,126 <= 1,161`, `+5.34%` / `+3.01%` headroom).
  - `DFT_3` (`_OpC`-metered): **`16` ops `<= 17.1 = 3 * 5.7`**, bit-exact over Pallas `F_p`.
  - `+ Fraction(2)` ops/word cushion stays strictly as an extra Hermitian/alignment cushion; zero draw by `Rader-257` glue traffic or `Rader-43` loop ctrl.
- **Stage D totals & `H-BATCH-2` sensitivity (`EXACT_MGN = 0.0017050419` b):**
  - Headline (`cnt = 2`): **`ROW_D = 13,033,006,080,771,953,580`** (`node_D[42..46] = {42: 90,542,251,208,909,512; 43: 190,113,561,935,782,288; 44: 398,501,720,280,820,960; 45: 842,378,432,276,264,952; 46: 1,786,685,685,566,890,204}`).
  - Case (i) (`cnt = 1, k <= 7`, 256-reg resident row): `ROW_D_CNT1_K7 = 13,477,715,309,133,413,196` (`t = 55.9824190`, `+0.01707` b, raw `90.74314`, margined **`90.74484`** -- `-0.03728` b vs prior `e327ef83`, **`-0.09472` b** vs rival `#1` `55e84dff`).
  - Case (ii) (`cnt = 1, k <= 6`): `ROW_D_CNT1_K6 = 13,944,849,288,695,035,388` (`t = 56.0001391`, `+0.03479` b, raw `90.76086`, margined **`90.76256`** -- `-0.01956` b vs prior `e327ef83`, **`-0.07700` b** vs rival `#1` `55e84dff`).
- **Deterministic abnormal-path cap:** Every Stage D Euclidean step checks `deg(q) <= 1` and Stage E checks `deg(h) <= 64`, halting immediately with `ABORT` inside `N_max` and `FOOTPRINT` (Appendix A Check #9).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G

- **Stage E (Finite Cantor-Zassenhaus Root Extraction of `G`):** Under `H-ONE`, `G(Y)` is monic, square-free, and splits completely over `F_p*` with `1 <= d <= 64`. Hard cap `T_max = 512` trials (`<= 6.144e9 << 10^14` ops in `ROW_E`, scratch `< 32,768 B << CODE_REGS`). Exact integer binomial tail check for `q = (p - 1)/(2p)` verifies `eps_CZ < 2^-242` (`sum(C(512, k), k<63) * (p+1)^512 * 2^242 < (2p)^512` in Appendix A) and `eps_coin_E <= 512 * 2^-64 = 2^-55`.
- **Stage F (Exact `2^32`-th Root Lift and Scan):** Computes `u_32 = (2^32)^-1 mod Q_odd`, `s_0 = y^{u_32} mod p`, and scans `s_j = s_0 xi^j` for `j in [0, 2^31)` calling `L` twice (`B_PER_PT = 952` ops/lift incl. `126` literal loads, `2^31 * 952 = 2,044,404,432,896 << 10^13` ops in `ROW_F`; Appendix A Check #12).
- **Stage G & Tiny Offline Constants (`F-COST-04`, `preprocessing_log2 = 20`):** Six `5^-1` exponentiations (`6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) + `12` affine ops + two reference `verifier/poseidon.py:digest(..., 15)` checks (`2 * 531 = 1,062` ops) + `1,000,000` ops offline tiny-scalar cap = **`ROW_G = 1,003,336` ops**.

### 7.2 Online Materialization of Twiddle, Rader, and `11 x 11` Vandermonde `D_br` Tables (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables are computed online inside `ROW_SETUP_ONLINE = 10^13` ops:
1. **Twiddle & Rader Tables (`<= 10^11` ops):** Sequential generation across `H_SUB`, `L_x`, `L_{2x}` (`< 2.6e10` ops); `Rader-43` (`42` consts) and `Rader-257` (`256` consts) `< 10^5` ops.
2. **Exact `11`-Coset Decoupled `11 x 11` Vandermonde `D_br` Construction (`GT 37/48`):** For `Lx = 48 * unit` (`unit = 1,024` `geo_ext`, `unit = 2,048` `x_conv`), dropping `11` cosets `k mod 48 in {37..47}` decouples into `unit` independent `11 x 11` linear systems with the single Vandermonde matrix `V_{i,j} = w_48^{-(37+i)(37+j)}`, inverted online once (`< 10,000` ops, `3,872` B inside `CODE_REGS = 2 MiB`). Solving all `3,072` RHS vectors (`< 3.3M` ops) plus two unpruned length-`Lx` FFTs (`< 25M` ops) totals `< 2.7e10 << 10^13` ops.

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(15) = 531`) & Comparison vs Prior `R6f` / Superseded `R8d` / Rival `#1`

| Stage | Description | Prior `R8d` (`9ad90c9f`) | **This Package (`R11`, `= R10` `c0fe366b` / `R9` `4c1b4269`)** | Share |
| --- | --- | ---: | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `11x11` Vandermonde `V^-1`, both `D_br` diagonals | `10,000,000,000,000` | **`10,000,000,000,000`** | `0.000027%` |
| **`ROW_B`** | `317`-op + `126`-load `L(W)` on `O1'` (`952` ops/pt) + `EXT_GR` + `2 * n1` | `287,617,648,941,378,262` | **`287,617,648,941,378,262`** | `0.769969%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (`disc_cnt1 = False`, `ODD_C[257] = 33`) + 177 sq + exit | `24,033,435,915,325,285,428` | **`24,033,683,961,326,105,748`** | `64.339586%` |
| **`ROW_D`** | Moller3 (`59`-op 3-coeff) + `2row_top` + 4-row CRT (`w=0` stream, `w=1..4` compact) | `12,160,356,174,414,864,788` | **`13,033,006,080,771,953,580`** | `34.890124%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,336`) | `110,000,001,003,336` | **`110,000,001,003,336`** | `0.000294%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | `36,481,529,738,682,531,814` | **`37,354,427,691,040,440,926`** | **`100.000000%`** |
| `time_log2` | `log2(N_MAX / 531)` (raw `55.9653450`, `+0.0008550` b margin) | `55.93209` | **`55.96620`** | `+0.03411` b |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `54.7607199`, `+0.0008501` b margin) | `54.76157` | **`54.76157`** | `0.00000` b |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | `0.39199` | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | `90.69366` | **`90.72777`** | **`+0.03411` b** |

Comparators verified from `board/pareto_poseidon.json`: prior live `R6f` `e327ef83-6f1b-4f79-bceb-0963bd606324` (`90.78212`, **we beat by `-0.05435` b**), top rival `#1` `0xplemonade` `55e84dff-f30c-4977-b935-20b92b474073` (`90.83956`, **we beat by `-0.11179` b**), `accepted` `#1` `Jbenisek` `5184113b-c0c1-4de9-8d86-f824ce93c614` (`90.92629`, **we beat by `-0.19852` b**). Full `M-1`-off sensitivity (`apply_j0_disc = False` everywhere, even `eff_cnt >= 2`): `N_MAX_NOM1 = 37,357,421,993,349,490,466` (`90.72789`, `+0.00012` b).

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof & `CODE_REGS`

Both Stage C and Stage D execute in one LIFO two-ended memory pool (`low_b == 0` and `high_b == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `G_O1 + G_O2 + R_O1 + R_O2 = 4 * 32 * n1 = 30,518,044,740,550,656` B (Step-1-first C2N peaks at `3 * B_N1 = 22.889 PB < POOL_CAP`).
- **Stage D `std` / `sb` arena peak (`j = 46`, `DR = (45, 46)`, `w = 0` streaming `26 * BM_46`, incl. 1D `M1r2_t = 4 * BM` on `hi` for all `j = 32..46`):** **`30,067,691,649,761,280` B (`98.5243%`**, `450,353,090,789,376` B headroom; `t1_live <= 25 * BM <= 30 * BM`; `589,812` / `589,824` events, `+65,534` from `32,767` `M1r2_t` push/pop pairs). For `j = 8..31`, `run_sub_arena()` independently verifies `M1r2_t = 4 * BM` inside `SLAB_D - tile_c - tbl_bytes`.
- **Stage D `w = 1..4` compacted peak (`w = 1` binding):** **`30,093,915,340,529,600` B (`98.6102%`**, `424,129,400,021,056` B headroom; `w = 2..4 <= 91.2316%`).
- **Asserted OOMs:** un-streamed `w = 0` (`2 * B_N1 + 30 * BM_46 = 32,345,948,461,989,888` B = **`105.9896% > POOL_CAP`**), `lo`-pinned `out_M_coeff` (`2 * B_N1 + 38 * BM_46 = 36,902,462,086,447,104` B = **`120.9201% > POOL_CAP`**), and `j_max = 47` (`40.31..56.26 PB > POOL_CAP`).
- **Static slab & `CODE_REGS`:**
  - `SLAB_D = 2^42 = 4,398,046,511,104` B strictly covers `j <= 31` subtrees (`672,162,353,152` B; full `run_sub_arena` w/ `M1r2_t = 4*BM` asserted inside `SLAB_D - tile_c - tbl_bytes`) + `x_conv` tile (`22,347,251,712` B) + tables (`412,323,211,584` B, incl. `K3_43_257_WORDS = 2 * 3 * 43 * 257` = `33,153` `F_{p^2}` = `2,121,792` B for `j = 42..46`) = `1,106,832,816,448` B (`25.17%`).
  - `CODE_REGS = 2^21 = 2,097,152` B (explicit straight-line bound, `32` B/word, asserted in Appendix A): reg file (`12,384` B) + `11x11 V_inv` (`3,872` B) + `126` `L(W)` literals (`4,032` B) + `Rader-43` consts (`1,344` B) + `Rader-257` consts (`8,192` B) + `eval_L_r15` (`14,176` B) + `r3-ob64` (`78,944` B) + `ob128` (`51,200` B) + **4 `j=0`/`zu` kernels** (`ob128_j0: 1,473` words + `ob128_zuj0: 1,345` words + `ob64_j0: 641` words + `ob64_zuj0: 577` words = `4,036` words * `32` B = **`129,152` B**) + **straight-line Fermat `P - 2`** (`_pow_ops(P - 2) = 330` words * `32` B = **`10,560` B**) + `ob128m` (`102,400` B) + `Rader-43` fwd+inv (`69,792` B) + `Rader-257` fwd+inv subroutine (`463,040` B) + `_op_c2` + `_op_u2` (`114,208` B) + dispatch glue (`131,072` B) = **`1,194,368` B (`56.95%`)** (`2x`-inlined `Rader-257`: **`1,657,408` B = `79.03%`**).
- **Total footprint:** `30,518,044,740,550,656 + 2^42 + 2^21 = 30,522,442,789,158,912` B (`log2 = 54.7607199 < 54.76157`, `+0.0008501` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

For one uniformly random centre `c in F_p` drawn from fresh independent algorithmic coins:
1. `E_root`: `g_tilde_c(t)` has `1 <= k(c) <= 64` nonzero QR roots in `F_p*`. `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1)` is square-free with `1 <= deg(G) <= k(c) <= 64`, zero extension-field roots, and Stage E + F deterministically recover a colliding pair (`eps_iso = 0`).
2. `E_norm`: Every Stage D Half-GCD Euclidean step produces `deg(q) <= 1`; otherwise immediate `ABORT` inside `ROW_D` and `FOOTPRINT` (`Pr[not E_norm] <= delta_norm = 0.001`).
3. `E_inv`: Unconditional nonvanishing proof (not a heuristic): for every fixed `y in O1`, `g_c^(31)(y)` as a polynomial in `c` has exact leading term `(-1)^{31 m} (D f_D)^{2^31} c^{2^32 m} != 0 mod p` (Appendix A Check #8), so Schwartz-Zippel gives `delta_inv <= (2^32 * m * n1 + 2 * m) / p < 2^-126`.
4. `E_coin` & CZ tail: Stage A rejection cap `eps_coin = (1 - p / 2^255)^64 < 2^-64`; Stage E `eps_coin_E <= 512 * 2^-64 = 2^-55` and exact integer tail `eps_CZ < 2^-242`.

Defining `Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - Decimal(2) ** -350 = 0.393469340287...` (no unexplained magic subtraction constant) and `Q_BOUND = Decimal("0.3930") < Q_EXACT < Decimal("0.3935")`:
`p_succ_bound = Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_CZ = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r15-prefix-v1` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree `m >= 10` over `F_p` (`p >> m`), root count converges to `Poisson(1)` and each root is independently a QR with probability `(p - 1)/(2p) approx 1/2`, giving `Poisson(1/2)` with `Pr[k >= 1] = 1 - exp(-1/2) = 0.3934693...` and `Pr[k > 64] < 2^-350`. Scope: fixed deployed Orchard/Pallas `r = 15` polynomial on bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r15_probe.py` (`r15-symmetric-pair-lowbyte-probe`, `26298` B, SHA-256 `966505048d5163777b9c9255f0f58c78129c0ed85998a49af13546736f68cd3b`; manifest `1817` B, SHA-256 `4e5719496516c02d9ac33d7fce7610f87d6539921c6be51641327ed8bdada01d`) pins `(P, MDS, RC)` SHA-256 and `f_D_r15`, checks symmetric pairs `(c + s_k, c - s_k)` against `verifier/poseidon.py:digest(..., 15)` (parity smoke test only), and executes `t_idx < 64` deg-16 QR-root calibration via `gcd(f, X^{(p-1)/2} - 1)` when run on organizer-pinned seeds (omitting `deg16_qr_*` keys on `t_idx >= 64` rather than emitting `0`, matching the numeric-only observation schema in `experiments/runner.py`). No unpinned offline trial counts are cited here. For a 64-trial sample, the theoretical Poisson(1/2) standard errors are `SE(mean) = sqrt(0.5 / 64) = 0.0884` and `SE(hit_rate) = sqrt(0.393 * 0.607 / 64) = 0.0610` -- far wider than the `0.0057` mean-rate margin above `0.4943` -- so this 64-trial probe is a finite-width sanity check only, not a high-power estimator of `q = 0.3930`.
- **Extrapolation, sensitivity, and limitations:** Unproved for the fixed deterministic Orchard `r = 15` polynomial of degree `5^21`; if true mean QR rate fell below `0.4943`, single-centre `p_succ` would fall below `0.39`, requiring `K = 2` centres (`+1.0` bit time, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD Euclidean remainder sequence of `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1`, triggering immediate `ABORT` in Stage D) with probability at most `delta_norm = 0.001`.
- **Mathematical rationale & scope:** For independent uniform monic degree-`m` polynomials over `F_p`, probability of any abnormal quotient is at most `m / p < 2^-200 << 0.001`. Scope: Stage D Half-GCD on `(g^(31), R - 1)` at `r = 15`.
- **Empirical evidence:** Replay-bound, organizer-executable calibration in `experiments/exp_r15_probe.py` executes `t_idx < 32` random monic deg-`(64, 63)` Euclidean quotient-degree checks on organizer-pinned seeds (omitting `deg64_*` keys on `t_idx >= 32` rather than emitting `0`). No unpinned offline trial counts are cited here; the primary quantitative basis is the generic union bound `m / p < 2^-200 << 0.001`.
- **Extrapolation, sensitivity, and limitations:** Unproved for degree `5^21`. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback budget).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Power-of-Two / `eff_cnt = min(1024, 2 * pr_n3)` Hermitian Batching)
- **Statement:** Every Stage D 1D transform group (`j = 8..46`, zero cross-sibling batching) contains at least `2` simultaneous same-length polynomials per row processed sequentially at the charged batched `col_pass_ops` kernel costs inside the `256`-field-register file: power-of-two rows (`j = 8..33`, `odd = ()`) use **`cnt = 2`** with `k <= 6` strictly (zero simultaneous `k = 7, cnt >= 2`), while Hermitian rows (`j = 34..46`) use intrinsic **`eff_cnt = min(1024, 2 * pr_n3)`** (`514` at `j = 34..41` for `odd = (257,)`, `pr_n3 = 257`; `1,024` at `j = 42..46` for `odd = (3, 43, 257)`, `pr_n3 = 43 * 257 = 11,051`, streamed `k <= 7` one slice resident in 256 regs).
- **Mathematical rationale & scope:** Inside every recursive Moller node, simultaneous group widths are: `apply_inv` forwards (`>= 4`), `apply_inv` inverses (`2`), `mat_mul` forwards (`>= 4`), `mat_mul` inverses (`4`), `q_mul` inverses (`2`). Scope: Stage D recursive Half-GCD 1D levels `j = 8..46` (`cnt = 2` for power-of-two `j = 8..33`, `eff_cnt = min(1024, 2 * pr_n3)` for Hermitian `j = 34..46`; C2N Newton `k <= 42` and 1D outer chunks remain strictly `cnt = 1`).
- **Empirical evidence:** Measured on the instrumented recursive `hgcd3` / `_hgcd3_moller` tree in both `experiments/exp_r15_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, omitted on `t_idx >= 1`) and Appendix A Check #13 (`deg-60` and `deg-124`, all 5 groups `min >= 2`). Toy-degree dataflow simultaneity only; full-scale `j = 8..46` scheduling and memory co-residency remain unexecuted.
- **Limitations & sensitivity:** Replacing `cnt = 2` with `cnt = 1` (with exact margin `0.0017050419` b) gives: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 13,477,715,309,133,413,196` (`+0.01707` b, raw `90.74314`, margined `90.74484`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 13,944,849,288,695,035,388` (`+0.03479` b, raw `90.76086`, margined `90.76256`). Both exceed the claimed `90.72777` headline (so `H-BATCH-2` is declared score-critical for `90.72777`), while both remain strictly below prior `e327ef83` (`90.78212`: `-0.03728` / `-0.01956` b) and top rival `#1` `55e84dff` (`90.83956`: `-0.09472` / `-0.07700` b).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Pure-stdlib Python 3.12 script (run from candidate dir; `claim.json` sync is **unconditional** across score and metadata fields) reproducing every integer in Section 8, canonical `CONSTANTS_SHA256` pin, `B-1` unfused NTT-domain `q_hat` update (`1D Real` and `1D Herm 4m/3m` calling real `_fp2_m4_op`/`_fp2_m3_op`), `M-1` top-level `j = 42..46` & `K3_43_257_WORDS` table (`j = 48` N/A), `m-1` `1D M1r2_t = 4*BM` across ALL `j = 8..46`, `MAJOR-A` `_b7_wc = 98,208 <= node_D[7]` + straight-line Fermat `P - 2` (`330`w in `CODE_REGS`), all four live `M-2` `d0 - d1 > 1` `ABORT` guards w/ non-vacuous unit tests, all Pallas divisibility invariants, `_meter_slice_loop` + `_k7_spill_extra_model() == 4`, `M-1` `j=0`/`zu` `_OpC` checks (`k = 1..7`) + exhaustive `_dp_splits` audit + `disc_cnt1 = False` + `N_MAX_NOM1`, metered `ob128` (`k = 7`, `1600` ops, `256 <= 256` regs, `384 > 256` forbidden), metered `DFT_3` (`16 <= 17.1`), `Rader-257` (`_meter_slice_loop(128) = 181`, 1-pass `7,095`/`7,099`, 2-pass+`W_128` `7,414`/`7,418`, `F_{p^2}` `16,678`/`16,553 <= 16,962`), `Rader-43` (`_meter_slice_loop(43) = 72`, `1,077`/`1,104 <= 1,161`), `CODE_REGS` (`1,183,808` / `1,646,848 < 2,097,152` B incl. 4 `j=0`/`zu` kernels = `4,036` words), `GT 37/48` `11 x 11` Vandermonde + full multi-pass `V^T D V`, `TwoEndedArena` (`w = 0` streaming `26 * BM_46`, `w = 1..4` compacted, un-streamed `105.9896%` & `lo`-pin `120.9201%` OOMs, `j_max = 47` OOM), `F-COST-LOADS = 126` (`200/200` vs `verifier/poseidon.py:digest(..., 15)`), `F-COST-04`, `Q_EXACT`, `hgcd3` batch widths, **all 12 `_OpC`-metered linear budgets**, bit-exact **4-row CRT `X^M - {1,-1,i,-i}`** (real `M = 32` & Herm `M = 258`), `_hgcd3_moller` (strict `Mr = M_info[j_lvl][0]`, zero-op `(Rm, d0, d1)` return + `d0 - d1 > 1` `ABORT` guard, `4*M+1` fold, `59`-op `_unwrap_crt3_3coeff`, coeff-domain `divmod(3M+1, 3M) + Q*R1` across `M = 64, 86` and symbolic `j = 8..46`, depth `d = 0..3` on `j = 8, 9, 10`, strengthened `n1 = kt` / odd `n1_c1` guard across `j = 9..46`), `min_outer_hr = 5` binding at `j = 33`, `2row_top` + top-down overwrite safety, and both `cnt = 1` fallback checks:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
from pathlib import Path
import random as _rand_mod
from verifier.poseidon import digest as _ref_digest_fn

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
BETA = 5
R = 15
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
L_OPS = 137 + 12 * R
L_LOADS = 5 * R + 51
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_CACHE_MAX, J_BASE = 46, 45, 31
DROP_FROM_R0, DROP_FROM_R1 = 45, 46
SLAB_BITS, V_C2N = 42, 45
T_CLAIM, M_CLAIM, NORM_CLAIM = "55.96620", "54.76157", "90.72777"

# 1. Hard Pallas invariants
assert C_NORM == 531 and L_OPS == 317 and L_LOADS == 126 and B_PER_PT == 952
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

# 2. Exact Zero-Truncation Ledger (OB_CONST, loop_ctrl +cnt, K7_SLICE_EXTRA = 4*cnt, GT 37/48, 3row-k7)
H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))

def _meter_slice_loop(cnt, is_k7=False):
    # Derived per-slice loop control (+cnt base-ptr advance, +4*cnt k=7 spill/bank select)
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
    # Full 256-reg file (128 data + 127 tw + 1 temp == 256): 2 ptr-step + 2 tw-bank/spill-select ops per slice
    assert 128 + 127 + 1 == 256
    op = _OpC(); op.ctrl += 2; op.ctrl += 2
    return op.ctrl

assert K7_SLICE_EXTRA == _k7_spill_extra_model() == 4

def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 3072, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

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
        hp = top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2)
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

def geo_ext_gt37_48(K_in, h_pos, is_gr=False):
    a2 = 15 if is_gr else 14
    k_io, Q_tot, m_num, rem = 4, 48, 37, (4 if is_gr else 3)
    Lx = 3 * (1 << a2); n2_len = 1 << a2; unit = 1 << (a2 - k_io)
    M_act = m_num * unit
    assert (P - 1) % Lx == 0 and M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % 128 == 0
    assert k_io + rem + 7 == a2
    # Independently trace minimal-op r3 butterfly & max active inputs per unit across FULL production Lx!
    _w3_g = prim_root_fp(3); _w3_2g = (_w3_g * _w3_g) % P; _i2_g = (P + 1) // 2
    _c3rg = ((_w3_g + _w3_2g) * _i2_g) % P; _c3ig = ((_w3_g - _w3_2g) * _i2_g) % P
    def _tr_r3f(x0, x1, x2, b0, b1, b2):
        op = _OpC()
        if (b0, b1, b2) == (1, 0, 0): return (x0, x0, x0), op.tot()
        if (b0, b1, b2) == (0, 1, 0): return (x1, op.m(_w3_g, x1), op.m(_w3_2g, x1)), op.tot()
        if (b0, b1, b2) == (0, 0, 1): return (x2, op.m(_w3_2g, x2), op.m(_w3_g, x2)), op.tot()
        if (b0, b1, b2) == (1, 1, 0): return (op.a(x0, x1), op.a(x0, op.m(_w3_g, x1)), op.a(x0, op.m(_w3_2g, x1))), op.tot()
        if (b0, b1, b2) == (1, 0, 1): return (op.a(x0, x2), op.a(x0, op.m(_w3_2g, x2)), op.a(x0, op.m(_w3_g, x2))), op.tot()
        if (b0, b1, b2) == (0, 1, 1):
            s = op.a(x1, x2); d = op.s(x1, x2); m1 = op.m(_c3rg, s); m2 = op.m(_c3ig, d)
            return (s, op.a(m1, m2), op.s(m1, m2)), op.tot()
        s = op.a(x1, x2); d = op.s(x1, x2); m1 = op.a(x0, op.m(_c3rg, s)); m2 = op.m(_c3ig, d)
        return (op.a(x0, s), op.a(m1, m2), op.s(m1, m2)), op.tot()
    def _tr_r3t(y0, y1, y2, b0, b1, b2):
        op = _OpC(); out = [0, 0, 0]
        if b0 and not (b1 or b2): out[0] = op.a(y0, op.a(y1, y2)); return tuple(out), op.tot()
        if b1 and not (b0 or b2): out[1] = op.a(y0, op.a(op.m(_w3_g, y1), op.m(_w3_2g, y2))); return tuple(out), op.tot()
        if b2 and not (b0 or b1): out[2] = op.a(y0, op.a(op.m(_w3_2g, y1), op.m(_w3_g, y2))); return tuple(out), op.tot()
        if b0 and b1 and not b2: out[0] = op.a(y0, op.a(y1, y2)); out[1] = op.a(y0, op.a(op.m(_w3_g, y1), op.m(_w3_2g, y2))); return tuple(out), op.tot()
        if b0 and b2 and not b1: out[0] = op.a(y0, op.a(y1, y2)); out[2] = op.a(y0, op.a(op.m(_w3_2g, y1), op.m(_w3_g, y2))); return tuple(out), op.tot()
        s12 = op.a(y1, y2); d12 = op.s(y1, y2); m1 = op.a(y0, op.m(_c3rg, s12)); m2 = op.m(_c3ig, d12)
        if b0: out[0] = op.a(y0, s12)
        if b1: out[1] = op.a(m1, m2)
        if b2: out[2] = op.s(m1, m2)
        return tuple(out), op.tot()
    _ta_g = _rand_mod.Random(3748); _tx = [_ta_g.randrange(P) for _ in range(3)]
    n_two = n_one = n_zero = r3f_ex = r3t_ex = 0
    unit_nz = [0] * unit
    for n2 in range(n2_len):
        i0, i1, i2 = (3 * n2) % Lx, (n2_len + 3 * n2) % Lx, (2 * n2_len + 3 * n2) % Lx
        b0, b1, b2 = int(i0 < K_in), int(i1 < K_in), int(i2 < K_in)
        nz = b0 + b1 + b2; unit_nz[n2 % unit] += nz
        if nz == 2: n_two += 1
        elif nz == 1: n_one += 1
        else: n_zero += 1
        _yf, _cf = _tr_r3f(_tx[0], _tx[1], _tx[2], b0, b1, b2)
        _xv = (_tx[0] if b0 else 0, _tx[1] if b1 else 0, _tx[2] if b2 else 0)
        assert _yf == ((_xv[0] + _xv[1] + _xv[2]) % P, (_xv[0] + _w3_g * _xv[1] + _w3_2g * _xv[2]) % P, (_xv[0] + _w3_2g * _xv[1] + _w3_g * _xv[2]) % P)
        _yt, _ct = _tr_r3t(_tx[0], _tx[1], _tx[2], b0, b1, b2)
        assert _yt == ((_tx[0] + _tx[1] + _tx[2]) % P if b0 else 0, (_tx[0] + _w3_g * _tx[1] + _w3_2g * _tx[2]) % P if b1 else 0, (_tx[0] + _w3_2g * _tx[1] + _w3_g * _tx[2]) % P if b2 else 0)
        r3f_ex += _cf; r3t_ex += _ct
    assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
    max_u = max(unit_nz)
    assert max_u == 19 and 48 + 15 + 8 + 2 + 1 + 2 * max_u == 112 <= 256
    r3_f = 5 * n_two + 2 * n_one; r3_t = 7 * n_two + 4 * n_one
    assert r3f_ex <= r3_f and r3t_ex <= r3_t
    VCNT = 3072; assert h_pos % VCNT == 0; n_grp = h_pos // VCNT
    fp0 = K_in + 2 * K_in + 6 * unit + (Lx - K_in) + r3_f + (3 * k_io * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * k_io * Lx) // 2 + r3_t + 6 * unit + 2 * K_in + K_in
    io_setup = unit * ((2 * Q_tot + 6) + (2 * k_io + 15) + loop_ctrl(VCNT) + 3 + 4) + 2
    mid = col_pass_ops(rem, M_act // (1 << rem), VCNT)
    ctr = (M_act // 128) * (662 + 3200 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, r3f_ex, r3t_ex

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, R3F_G, R3T_G = geo_ext_gt37_48(K_COS, H_SUB, False)
X_CONV, M_ACT_X, R3F_X, R3T_X = geo_ext_gt37_48(2 * K_COS, H_HALF, True)
EXT_SQ = 2 * INNER_F_TOT + GEO_EXT
EXT_GR = 2 * INNER_H_TOT + X_CONV
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1

ODD_C = {3: Fraction(57, 10), 43: Fraction(27), 257: Fraction(33)}
assert J_MAX == 46 < 48  # j=48 z_pows / G0_48 twist does not apply to r=15

def best_1d_c2n(Nn, cnt=1, disc_cnt1=False, allow_disc=True):
    best = None
    for odd in ((), (3,), (257,), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1
        a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_n3)
        use_disc = allow_disc and (True if eff_cnt >= 2 else disc_cnt1)
        r2 = (r3p2_c(3 * (1 << min(a, 32)), False, eff_cnt, 7, use_disc) if (3 in odd and a >= 6) else (pow2_c(min(a, 32), False, eff_cnt, 7, use_disc) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        # Extra per-word Hermitian/alignment cushion (ODD_C[257]=33 & ODD_C[43]=27 already cover all glue/ctrl)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best

def best_2d_c2n(Nn, allow_disc=True):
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
                o = ceil_frac(Np * r3p2_c(n2, False, min(B, 1024), 7, allow_disc))
                fi = ceil_frac(Np * 2 * r3p2_c(2 * B, True, min(n2, 1024), 7, allow_disc))
                ii = ceil_frac(Np * (2 * r3p2_c(2 * B, False, min(n2, 1024), 7, allow_disc) + 2))
                if best is None or (2 * o + fi + ii) < best[0]: best = (2 * o + fi + ii, o + fi, o + ii)
    return best[1:]

c_35 = best_1d_c2n(1 << 35, 1, False, True)[0]
c2n_n = sum((6 * best_1d_c2n(1 << (k + 1), 1, False, True)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1), True)[0] + 2 * best_2d_c2n(1 << (k + 1), True)[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_2d_c2n(1 << (V_C2N + 1), True)
m1_star_ops = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_STEP1 = c2n_n + m1_star_ops + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
# Full M-1-off sensitivity (disabling j=0 trivial-twiddle credit even for eff_cnt >= 2)
_c_35_nm = best_1d_c2n(1 << 35, 1, False, False)[0]
_c2n_nm = sum((6 * best_1d_c2n(1 << (k + 1), 1, False, False)[0] if k <= 42 else (4 * best_2d_c2n(1 << (k + 1), False)[0] + 2 * best_2d_c2n(1 << (k + 1), False)[1])) + 16 * (1 << k) for k in range(10, V_C2N + 1))
_fq_nm, _iq_nm = best_2d_c2n(1 << (V_C2N + 1), False)
_m1s_nm = 3 * _c_35_nm + ((1 << (V_C2N - 34)) + 1) * (2 * _c_35_nm + 16 * (1 << 34)) + EXT_SQ
C_STEP1_NOM1 = _c2n_nm + _m1s_nm + 2 * _fq_nm + _iq_nm + 20 * (1 << V_C2N) + EXT_SQ + 9 * N1
C_GRAEFFE = 31 * (7 * N1 + EXT_GR + 10**15) + INNER_F_TOT + GEO_EXT
C_LOOP = 132 * (2 * EXT_SQ + 13 * N1) + 45 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

# Explicit linear budgets (moller3 + O(1) 3-coeff CRT3 unwrap + 2row_top + 4-row outer CRT): ALL 12 are _OpC-checked below!
T1_LIN_R = 112
T2_LIN_R = 84
OUT_LIN_R = 120
T1_LIN_H = 152
T2_LIN_H = 144
OUT_LIN_H = 162
RO_FOLD_4R = 72
RO_FOLD_2R = 36
OUT_2ROW_TOP_R = 76
OUT_2ROW_TOP_H = 104
OUT_LIN_4R_R = 152
OUT_LIN_4R_H = 212

def _build_row_d(cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def c_row(M, odd):
        pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
        pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
        cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
        km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
        assert not (cnt >= 2 and not hq and km >= 7)
        pw = honest_perword(ar2, cnt, km)
        oc = sum((ODD_C[q] for q in odd), Fraction(0))
        ex33 = Fraction(4) if (not hq and a == 31) else Fraction(0)
        # Extra per-word Hermitian/alignment cushion (ODD_C[257]=33 & ODD_C[43]=27 already cover all glue/ctrl)
        return ceil_frac(M * (pw + ex33 + oc + Fraction(2)))
    def pick_M(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr * (1 << a); cm = c_row(M, odd)
                if best is None or cm < best[0]: best = (cm, M, odd)
        return best[1], best[2]
    mi = {7: (128, ())}; nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M, odd = pick_M(j); mi[j] = (M, odd); is_r = (j <= 32)
        cM = c_row(M, odd); cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = mi[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        kr0, kr1 = (j < DROP_FROM_R0), (j < DROP_FROM_R1)
        m1_r2 = (0 if kr0 else 4 * cM) + (0 if kr1 else 4 * cMt)
        m2_r2 = (4 * cM + 4 * cMt) if (not kr0 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win, n_ch_tot, min_outer_hr, min_outer_j, w_jmax = M_DEG, 0, 0, 0, None, None, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, odd = mi[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
        OUTER_CAP = 4 * M
        n_ch = (L_lo + k - 1) // k if L_lo > 0 else 0
        for _ci in range(n_ch):
            ch_len = min(k, L_lo - _ci * k)
            assert ch_len > 0 and (k + ch_len - 1) <= OUTER_CAP, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={OUTER_CAP}"
            hr = OUTER_CAP - (k + ch_len - 1)
            if min_outer_hr is None or hr < min_outer_hr:
                min_outer_hr, min_outer_j = hr, j
        top_cost = 4 * (cM + cMt) + (OUT_2ROW_TOP_R if is_r else OUT_2ROW_TOP_H) * M
        lin_4r = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
        if j == J_MAX and w_jmax == 0:
            assert n_ch == 5
            # w=0: un-shared 2row_top + streaming 26*BM_46 4-row chunks (0 cached rows, full Ro re-transform per chunk)
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost + n_ch * (2 * 4 * (cM + 3 * cMt) + (RO_FOLD_4R + lin_4r) * M)
            w_jmax += 1
        elif j == J_MAX:
            assert w_jmax in (1, 2, 3, 4) and n_ch > 0
            # w=1..4: explicit 4*deg compaction + 4-row pre-tx + 2row_top reusing rows 0,1 + cached 4-row chunks (<=98.6102%)
            rd += 4 * deg + (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + lin_4r * M)
            w_jmax += 1
        elif L_lo > 0:
            rd += (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + lin_4r * M)
        else:
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost
        deg -= k; n_win += 1; n_ch_tot += n_ch
    assert w_jmax == 5
    return rd + 64 * M_DEG, nd, mi, n_win, n_ch_tot, min_outer_hr, min_outer_j

ROW_D, node_D, M_info, n_win, N_CH_D, MIN_OUTER_HR, MIN_OUTER_J = _build_row_d(2, None)
ROW_D_CNT1_K7, _, _, _, _, _, _ = _build_row_d(1, None)
ROW_D_CNT1_K6, _, _, _, _, _, _ = _build_row_d(1, 6)
assert (n_win, N_CH_D, MIN_OUTER_HR, MIN_OUTER_J) == (65, 97, 5, 33)
assert M_info[33][1] == () and M_info[34][1] == (257,) and M_info[41][1] == (257,) and M_info[42][1] == (3, 43, 257) and M_info[46][0] == 17_798_881_345_536

INV5 = pow(5, -1, P - 1)
ROW_SETUP_ONLINE = 10**13
ROW_E, ROW_F = 10**14, 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1_003_336
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
N_MAX_NOM1 = N_MAX - C_STEP1 + C_STEP1_NOM1
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))

# 2b. M-1 receipt: _OpC-metered j=0 trivial-twiddle (-(2^kl-1)/2^kl) & disjoint zu layer-0 checks (k=1..7) + exhaustive DP audit
for _kp in range(1, 8):
    _Np = 1 << _kp; _Bp = _Np >> 1; _wNp = prim_root_fp(_Np)
    _xp_full = [(137 * i + 5) % P for i in range(_Np)]
    _af, _as_ = list(_xp_full), list(_xp_full)
    _opf, _ops_ = _OpC(), _OpC(); _lg = _Np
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
    _xz = _xp_full[:_Bp] + [0] * _Bp; _zf, _zp = list(_xz), list(_xz)
    _ozf, _ozp = _OpC(), _OpC(); _lg = _Np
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
    assert _zf == _zp and _ozf.add - _ozp.add == _Np and _ozf.mul - _ozp.mul == _Np - 1 and _ozf.tot() - _ozp.tot() == 2 * _Np - 1
@functools.lru_cache(maxsize=None)
def _dp_splits(a, cnt, kmax=7):
    if a == 0: return (Fraction(0), ())
    best = None
    for k in range(1, min(a, kmax) + 1):
        c, sp = _dp_splits(a - k, cnt, kmax); tot = pass_perword(k, a, cnt) + c
        if best is None or tot < best[0]: best = (tot, (k,) + sp)
    return best
for _kmax in (6, 7):
    for _cnt in (1, 2, 128, 256, 1024):
        for _a in range(1, 33):
            _kl = min(_a, _kmax); _, _sp = _dp_splits(_a, _cnt, _kmax)
            _actual_tw = sum(Fraction((1 << _kk) - 1, 1 << _kk) for _kk in _sp)
            assert _actual_tw >= Fraction((1 << _kl) - 1, 1 << _kl)
            assert pow2_c(_a, False, _cnt, _kmax, True) >= honest_perword(_a, _cnt, _kmax) - _actual_tw
            assert pow2_c(_a, True, _cnt, _kmax, True) >= honest_perword(_a, _cnt, _kmax) - _actual_tw - Fraction(1, 1)
            assert pow2_c(_a, False, _cnt, _kmax, False) >= honest_perword(_a, _cnt, _kmax)

# 3. Exact 80-digit outward-rounded log2 & Q_EXACT / p_succ checks
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 30_522_442_789_158_912
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_exact_mgn = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
t_nom1 = (Decimal(N_MAX_NOM1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert (t_cnt1_k7 + m_raw - Decimal(20) + _exact_mgn) < Decimal("90.78212") < Decimal("90.83956")
assert (t_cnt1_k6 + m_raw - Decimal(20) + _exact_mgn) < Decimal("90.78212") < Decimal("90.83956")
_claim_file = Path.cwd() / "claim.json"
assert _claim_file.is_file(), "claim.json missing"
_cl_full = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_full["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and str(_cl["memory_log2_bytes"]) == M_CLAIM and str(_cl["success_probability"]) == "0.39199"
assert _cl["preprocessing_log2"] == 20 and _cl["nonuniform_advice_log2_bytes"] == 0 and _cl["time_unit"] == "target-compressions"
assert _cl_full["rounds"] == R and _cl_full["target_profile"] == "poseidon-orchard-r15-prefix-v1" and _cl_full["attack_class"] == "ordinary-collision"
assert _cl_full["submission_state"] == "ready" and _cl_full["lane"] == "exploratory" and _cl_full["baseline_improved"] == "poseidon-orchard-r15-nominal-v2"

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-126) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact TwoEndedArena Walk (Stage C + Stage D std + Stage D single-buffer sb + SLAB_D)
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
def run_stage_d_arena(sb_mode):
    ar = TwoEndedArena(POOL_CAP)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0, kr1 = (j < DROP_FROM_R0), (j < DROP_FROM_R1)
        frame_base = ar.lo_b + ar.hi_b
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_M1r2_t", 4 * BM)  # m-1: 1D M1r2_t = 4*BM on hi for all j <= 46
        ar.push_hi(f"j{j}_s", 3 * BM); dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        t1_live = (ar.lo_b + ar.hi_b) - frame_base
        assert t1_live % BM == 0 and (t1_live // BM) <= 30
        ar.pop_hi(f"j{j}_s")
        ar.pop_hi(f"j{j}_M1r2_t")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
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
    BM46 = 32 * M_of[J_MAX]
    # w=0 streaming 26*BM_46 arena (out_M_coeff=8*BM_46 strictly on hi; 0 cached NTT rows)
    ar.push_hi("out_M_coeff", 8 * BM46)
    ar.push_hi("out_in", 4 * BM46)
    ar.push_hi("out_acc", 8 * BM46)
    ar.push_hi("out_row", 4 * BM46)
    ar.push_hi("out_ch_row", 2 * BM46)
    _ow0 = ar.lo_b + ar.hi_b
    dpk[0] = max(dpk[0], _ow0)
    ar.pop_hi("out_ch_row"); ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_M_coeff")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0 and dpk[0] < POOL_CAP
    return dpk[0], ar.ev, _ow0

D_PEAK, D_EV, OUT_PK_W0 = run_stage_d_arena(False)
D_SB_PEAK, D_SB_EV, _ = run_stage_d_arena(True)
BM46 = 32 * M_of[J_MAX]
OUT_PK_UNSTREAMED = 2 * B_N1 + 30 * BM46
OUT_PK_LO_PIN = 2 * B_N1 + 38 * BM46
assert OUT_PK_UNSTREAMED == 32_345_948_461_989_888 > POOL_CAP  # 105.9896% OOM!
assert OUT_PK_LO_PIN == 36_902_462_086_447_104 > POOL_CAP      # 120.9201% OOM!
assert OUT_PK_W0 == 2 * B_N1 + 26 * BM46 == 30_067_691_649_761_280 <= POOL_CAP  # 98.5243%
# w=1..4 compacted (a, b) on lo (4*deg copy ops billed) + 16*BM_46 cached NTT rows + 14*BM_46 apply on hi
_k46_a = (1 << (J_MAX - 1)) - 2
_deg_w = M_DEG - _k46_a + 1
_w14_pks = []
for _wi in range(1, 5):
    _arw = TwoEndedArena(POOL_CAP)
    _arw.push_lo("a_w", 32 * (_deg_w + 2))
    _arw.push_lo("b_w", 32 * (_deg_w + 2))
    _arw.push_lo("out_M_ntt", 16 * BM46)
    _arw.push_hi("out_M_coeff", 8 * BM46)
    _arw.push_hi("out_fold", 2 * BM46)
    _pre_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_fold"); _arw.pop_hi("out_M_coeff")
    _arw.push_hi("out_in", 4 * BM46)
    _arw.push_hi("out_acc", 8 * BM46)
    _arw.push_hi("out_row", 2 * BM46)
    _app_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_row"); _arw.pop_hi("out_acc"); _arw.pop_hi("out_in")
    _arw.pop_lo("out_M_ntt"); _arw.pop_lo("b_w"); _arw.pop_lo("a_w")
    assert _arw.lo_b == 0 and _arw.hi_b == 0 and _pre_pk <= POOL_CAP and _app_pk <= POOL_CAP
    _w14_pks.append((_pre_pk, _app_pk))
    _deg_w -= _k46_a
OUT_PK_W1 = _w14_pks[0][1]
OUT_PK = max(OUT_PK_W0, max(p for pair in _w14_pks for p in pair))
assert OUT_PK == OUT_PK_W1 == 30_093_915_340_529_600 < POOL_CAP
assert D_PEAK == OUT_PK_W0 == 30_067_691_649_761_280 and D_EV == 589_812
assert D_SB_PEAK == OUT_PK_W0 == 30_067_691_649_761_280 and D_SB_EV == 589_824
assert 2 * B_N1 + 30 * 32 * M_of[45] == 23_802_485_416_132_608 < POOL_CAP
# 4b. Check #14: Verify j_max = 47 OOMs POOL_CAP across all DROP_FROM / sb combinations
_M47 = {**M_of, 47: 3 * 43 * 257 * (1 << 30)}
def _peak_stage_d_jm(jm, dr0, dr1, sb_mode):
    lo_b, hi_b = 2 * B_N1, 0; pk = lo_b
    def rec(j):
        nonlocal lo_b, hi_b, pk
        if j <= J_BASE: return
        BM = 32 * _M47[j]; kr0, kr1 = (j < dr0), (j < dr1)
        rec(j - 1); hi_b += 4 * BM
        if kr0: hi_b += 4 * BM
        if kr1: hi_b += 4 * BM
        hi_b += 6 * BM
        if not kr0: hi_b += 4 * BM
        hi_b += 4 * BM  # m-1: 1D M1r2_t
        hi_b += 3 * BM; pk = max(pk, lo_b + hi_b); hi_b -= 3 * BM
        hi_b -= 4 * BM
        if not kr0: hi_b -= 4 * BM
        rec(j - 1); lo_b += 4 * BM
        if sb_mode or kr0: lo_b += 4 * BM
        hi_b -= 6 * BM; hi_b += 10 * BM
        if sb_mode and not kr0: hi_b += 4 * BM
        pk = max(pk, lo_b + hi_b)
        if sb_mode and not kr0: hi_b -= 4 * BM
        hi_b -= 10 * BM
        if sb_mode or kr0: lo_b -= 4 * BM
        lo_b -= 4 * BM
        if kr1: hi_b -= 4 * BM
        if kr0: hi_b -= 4 * BM
        hi_b -= 4 * BM
    rec(jm); pk = max(pk, lo_b + hi_b + 14 * 32 * _M47[jm]); return pk
_jm47_peaks = [_peak_stage_d_jm(47, d0, d1, sb) for d0 in range(45, 49) for d1 in range(45, 49) for sb in (False, True)]
assert len(_jm47_peaks) == 32 and min(_jm47_peaks) > POOL_CAP
assert 40_300_000_000_000_000 < min(_jm47_peaks) < 40_320_000_000_000_000
assert 56_250_000_000_000_000 < max(_jm47_peaks) < 56_270_000_000_000_000
assert min(_peak_stage_d_jm(47, d0, d1, sb) for d0 in range(32, 49) for d1 in range(d0, 49) for sb in (False, True)) > POOL_CAP
subtree_pk = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE] + (2 << 30)
tile_c = 3 * 3072 * M_ACT_X * 32
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..46 odd twiddle table; j=48 N/A)
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32
slab_used = subtree_pk + tile_c + tbl_bytes
assert K3_43_257_WORDS * 32 == 2_121_792 and tbl_bytes == 412_323_211_584
assert subtree_pk == 672_162_353_152 and tile_c == 22_347_251_712 and slab_used == 1_106_832_816_448 < SLAB_D
# m-1: independently verify j = 8..31 (<= J_BASE) w/ 1D M1r2_t = 4*BM inside SLAB_D - tile_c - tbl_bytes
def run_sub_arena(sb_mode=False):
    ar = TwoEndedArena(SLAB_D - tile_c - tbl_bytes)
    spk = [0]
    def sim_s(j):
        if j <= 7: return
        BM = 32 * M_of[j]; fb = ar.lo_b + ar.hi_b
        sim_s(j - 1); ar.push_hi(f"s{j}_M1c", 4 * BM); ar.push_hi(f"s{j}_M1r0", 4 * BM); ar.push_hi(f"s{j}_M1r1", 4 * BM)
        ar.push_hi(f"s{j}_r", 6 * BM); ar.push_hi(f"s{j}_M1r2_t", 4 * BM); ar.push_hi(f"s{j}_s", 3 * BM)
        spk[0] = max(spk[0], ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - fb) // BM <= 30
        ar.pop_hi(f"s{j}_s"); ar.pop_hi(f"s{j}_M1r2_t")
        sim_s(j - 1); ar.push_lo(f"s{j}_M2c", 4 * BM); ar.push_lo(f"s{j}_M2r0", 4 * BM)
        ar.pop_hi(f"s{j}_r"); ar.push_hi(f"s{j}_Mo", 10 * BM)
        spk[0] = max(spk[0], ar.lo_b + ar.hi_b)
        ar.pop_hi(f"s{j}_Mo"); ar.pop_lo(f"s{j}_M2r0"); ar.pop_lo(f"s{j}_M2c")
        ar.pop_hi(f"s{j}_M1r1"); ar.pop_hi(f"s{j}_M1r0"); ar.pop_hi(f"s{j}_M1c")
    sim_s(18)  # full LIFO TwoEndedArena check j=8..18 (2,048 calls)
    assert ar.lo_b == 0 and ar.hi_b == 0
    return spk[0]
def _sub_pk_ind(jm):
    if jm <= 7: return 0
    BM = 32 * M_of[jm]; c = _sub_pk_ind(jm - 1)
    return max(c, 25 * BM, 18 * BM + c, 30 * BM)
assert run_sub_arena(False) == _sub_pk_ind(18)
SUB_PK_M1R2 = _sub_pk_ind(J_BASE)
assert SUB_PK_M1R2 + tile_c + tbl_bytes < SLAB_D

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

# 6. Kernel Check #2: Fused center pass ob128m (streamed D_br, exact 3,200 ops, 193 <= 256 regs)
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
y_ref = [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert a == y_ref and (128 + 128 + 128 + op_f + 128 + op_t) == 3200

# 6b. Kernel Check #2b: Metered streamed ob128 (k = 7, 128+127+1 = 256 regs, _ob128_ops == 1600, 384 > 256 forbidden)
w2048 = prim_root_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]
_ob128_ops = 0; _tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]
        row_tw = [ww]
        for _kk in range(1, hh): ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
        tw_tbl.append(row_tw)
    assert sum(len(r) for r in tw_tbl) == 127
    rg = [a128[bb + uu * 16] for uu in range(128)]
    if bb == 0: _ob128_ops += 128
    for ll in range(7):
        hh = 64 >> ll
        for kk in range(hh):
            ww = tw_tbl[ll][kk]
            for gg in range(0, 128, 2 * hh):
                t = (rg[gg + kk] - rg[gg + kk + hh]) % P
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P
                rg[gg + kk + hh] = (t * ww) % P
                if bb == 0: _ob128_ops += 3
    for uu in range(128): a128[bb + uu * 16] = rg[uu]
    if bb == 0: _ob128_ops += 128
    for ll in range(7): tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
ref128 = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref128[gg + kk], ref128[gg + kk + hh]
            ref128[gg + kk], ref128[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a128 == ref128 and _ob128_ops == 1600 and _tw7_muls == 16 * 127
assert (128 + 127 + 1) == 256 and (21 + 127 + 2) == 150 <= 256 and 155 <= OB_CONST[7] == 269
assert (2 * 128 + 127 + 1) == 384 > 256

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

# 8. Kernel Check #4: Metered Real-to-Hermitian & F_{p^2} Rader-257 (M=128, 1.0x storage, _meter_slice_loop(128)=181, <= 33.0 ops/w)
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
assert _r257_f1.ld == 767 and _r257_f1.tot() == 7095 and _r257_i1.ld == 768 and _r257_i1.tot() == 7099
assert _r257_f2.ld == 1086 and _r257_f2.tot() == 7414 <= 257 * ODD_C[257]
assert _r257_i2.ld == 959 and _r257_i2.st == 385 and _r257_i2.tot() == 7418 <= 257 * ODD_C[257]
# F_{p^2} Rader-257 (for odd=(3,43,257) when Rader-43 runs first): 2 real-to-Hermitian + u-combine/folded-uncombine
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
_r257_fp2_fops = _fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()
_r257_fp2_iops = _fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()
assert _r257_fp2_fops == 16678 <= 514 * ODD_C[257] and _r257_fp2_iops == 16553 <= 514 * ODD_C[257]

# 8b. Kernel Check #4b: _OpC-metered Real-to-Hermitian Rader-43 (GT 3x7, schoolbook 7x7, _dft3_43=8 ops, _meter_slice_loop(43)=72 ctrl, fwd 1,077 / inv 1,104 <= 27*43)
q43, M43 = 43, 21
w3_fp = prim_root_fp(3); w3_inv = inv_mod(w3_fp); inv3_fp = inv_mod(3)
c3_r43 = ((w3_fp + w3_fp * w3_fp) * inv_mod(2)) % P
c3_i43 = ((w3_fp - w3_fp * w3_fp) * inv_mod(2)) % P
c3i_i43 = ((w3_inv - w3_inv * w3_inv) * inv_mod(2)) % P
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
    tbl = [[0] * 7 for _ in range(3)]
    for n2 in range(7):
        h0, h1, h2 = k21[(3 * n2) % 21], k21[(7 + 3 * n2) % 21], k21[(14 + 3 * n2) % 21]
        s = (h1 + h2) % P; d = (h1 - h2) % P; m1 = (h0 + c3_r43 * s) % P; m2 = (c3_i43 * d) % P
        tbl[0][n2] = ((h0 + s) * inv3_fp) % P; tbl[1][n2] = ((m1 + m2) * inv3_fp) % P; tbl[2][n2] = ((m1 - m2) * inv3_fp) % P
    return tbl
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
_rng43 = _rand_mod.Random(4343)
vec43 = [_rng43.randrange(P) for _ in range(43)]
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
# Metered DFT_3 (INV2, S3 resident: 3+2+3=8<=256 regs; 16 <= 3*5.7 = 17.1)
_inv2_d3 = (P + 1) // 2; _s3_d3 = ((w3_fp - w3_inv) * _inv2_d3) % P
for _ in range(8):
    _tv3 = [_rng43.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3
    _t1 = _d3op.a(_tv3[1], _tv3[2]); _t2 = _d3op.s(_tv3[1], _tv3[2])
    _u3 = _d3op.s(_tv3[0], _d3op.m(_inv2_d3, _t1)); _v3 = _d3op.m(_s3_d3, _t2)
    _y3 = (_d3op.a(_tv3[0], _t1), _d3op.a(_u3, _v3), _d3op.s(_u3, _v3))
    _d3op.st += 3; _d3op.ctrl += 2
    assert _y3 == tuple(sum(_tv3[n] * pow(w3_fp, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.tot() == 16 and Fraction(16, 3) < ODD_C[3]
# Straight-line CODE_REGS = 2^21 B check (incl. 4 j=0/zu kernels + straight-line Fermat P-2 = 330w)
_r257_code_words = (_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128))
_j0_zu_words = 1473 + 1345 + 641 + 577
_fermat_inv_w = _pow_ops(P - 2)
assert _fermat_inv_w == 330 and _fermat_inv_w * 32 == 10_560
_code_regs_shared = 32 * (
    387 + 121 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600
    + _j0_zu_words + _fermat_inv_w + 3200 + (_op43f.tot() + _op43i.tot())
    + _r257_code_words + (_op_c2.tot() + _op_u2.tot()) + 4096
)
_code_regs_inlined = _code_regs_shared + 32 * _r257_code_words
assert _code_regs_shared == 1_194_368 < _code_regs_inlined == 1_657_408 < CODE_REGS

# 9. Kernel Check #5: Good-Thomas 37/48 Multi-Pass V^T D V (11x11 Vandermonde, Lx=768 & Lx=6,144 w/ unit=128)
Q_gt, m_gt = 48, 37; dr_gt = list(range(m_gt, Q_gt)); w48 = prim_root_fp(Q_gt)
def _invert_mat(mat):
    n = len(mat); A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0); A[col], A[piv] = A[piv], A[col]
        iv = inv_mod(A[col][col]); A[col] = [(v * iv) % P for v in A[col]]
        for r in range(n):
            if r != col: f = A[r][col]; A[r] = [(A[r][c] - f * A[col][c]) % P for c in range(2 * n)]
    return [row[n:] for row in A]
V11 = [[pow(w48, (Q_gt - (a * b) % Q_gt) % Q_gt, P) for b in dr_gt] for a in dr_gt]
V11_inv = _invert_mat(V11)
for i in range(11):
    for j in range(11): assert sum(V11_inv[i][k] * V11[k][j] for k in range(11)) % P == (1 if i == j else 0)
for a2_t, K_t in ((8, 290), (11, 2313)):
    Lx_t = 3 * (1 << a2_t); unit_t = 1 << (a2_t - 4); M_t = 37 * unit_t
    n2_len = 1 << a2_t; inv3_n2 = pow(3, -1, n2_len); inv3_16 = pow(3, -1, 16)
    wL = prim_root_fp(Lx_t); w3_t = pow(wL, n2_len, P); w2_t = pow(wL, 3, P); w48_t = pow(wL, unit_t, P)
    c3_re_t = ((w3_t + w3_t * w3_t) * inv_mod(2)) % P; c3_im_t = ((w3_t - w3_t * w3_t) * inv_mod(2)) % P
    t_ker = {d: (10007 * (d + 5000)**2 + 313 * (d + 5000) + 19) % P for d in range(-(K_t - 1), K_t)}
    x_in = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_t)]
    h_tgt = [t_ker[r - (K_t - 1)] for r in range(2 * K_t - 1)] + [0] * (M_t - (2 * K_t - 1))
    c_full = list(h_tgt) + [0] * (Lx_t - M_t)
    for s in range(unit_t):
        rhs_s = [(-sum(h_tgt[s + b * unit_t] * pow(w48_t, (Q_gt - (a * b) % Q_gt) % Q_gt, P) for b in range(m_gt))) % P for a in dr_gt]
        sol_s = [sum(V11_inv[i][j] * rhs_s[j] for j in range(11)) % P for i in range(11)]
        for i, b in enumerate(dr_gt): c_full[s + b * unit_t] = sol_s[i]
    def _gt_dft(arr, w3v, w2v):
        tb = [[0] * n2_len for _ in range(3)]
        c3r = ((w3v + w3v * w3v) * inv_mod(2)) % P; c3i = ((w3v - w3v * w3v) * inv_mod(2)) % P
        for n2 in range(n2_len):
            a0, a1, a2 = arr[(3 * n2) % Lx_t], arr[(n2_len + 3 * n2) % Lx_t], arr[(2 * n2_len + 3 * n2) % Lx_t]
            s = (a1 + a2) % P; d = (a1 - a2) % P; m1 = (a0 + c3r * s) % P; m2 = (c3i * d) % P
            tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
        res = [0] * Lx_t
        for k1 in range(3):
            v = list(tb[k1]); lg = n2_len
            while lg >= 2:
                hp = lg >> 1; wl = pow(w2v, n2_len // lg, P)
                for off in range(0, n2_len, lg):
                    ww = 1
                    for j in range(hp):
                        u, y = v[off + j], v[off + j + hp]
                        v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
                lg = hp
            for idx in range(n2_len):
                k2 = int(f"{idx:0{a2_t}b}"[::-1], 2)
                res[(k1 + 3 * (((k2 - k1) * inv3_n2) % n2_len)) % Lx_t] = v[idx]
        return res
    c_hat = _gt_dft(c_full, inv_mod(w3_t), inv_mod(w2_t)); iLx = inv_mod(Lx_t); D_w = {}
    for k in range(Lx_t):
        val = (c_hat[k] * iLx) % P
        if (k % Q_gt) in dr_gt: assert val == 0
        else: D_w[k] = val
    x_pad = [x_in[K_t - 1 - i] for i in range(K_t)] + [0] * (Lx_t - K_t)
    tb = [[0] * n2_len for _ in range(3)]
    for n2 in range(n2_len):
        a0, a1, a2 = x_pad[(3 * n2) % Lx_t], x_pad[(n2_len + 3 * n2) % Lx_t], x_pad[(2 * n2_len + 3 * n2) % Lx_t]
        s = (a1 + a2) % P; d = (a1 - a2) % P; m1 = (a0 + c3_re_t * s) % P; m2 = (c3_im_t * d) % P
        tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    for k1 in range(3):
        v = tb[k1]; lg = n2_len
        for _ in range(4):
            hp = lg >> 1; wl = pow(w2_t, n2_len // lg, P)
            for off in range(0, n2_len, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], v[off + j + hp]
                    v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
            lg = hp
    active = {}
    for k1 in range(3):
        for q2 in range(16):
            k2_lo = int(f"{q2:04b}"[::-1], 2)
            km48 = (k1 + 3 * (((k2_lo - k1) * inv3_16) % 16)) % 48
            if km48 < m_gt: active[km48] = list(tb[k1][q2 * unit_t : (q2 + 1) * unit_t])
    w_u = pow(w2_t, 16, P); out_tb = [[0] * n2_len for _ in range(3)]
    for km48, sub in active.items():
        v = list(sub); lg = unit_t
        while lg >= 2:
            hp = lg >> 1; wl = pow(w_u, unit_t // lg, P)
            for off in range(0, unit_t, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], v[off + j + hp]
                    v[off + j], v[off + j + hp] = (u + y) % P, ((u - y) * ww) % P; ww = (ww * wl) % P
            lg = hp
        nb = unit_t.bit_length() - 1; k1_v, k2_lo_v = km48 % 3, km48 % 16
        for idx in range(unit_t):
            m_pos = int(f"{idx:0{nb}b}"[::-1], 2)
            v[idx] = (v[idx] * D_w[(k1_v + 3 * (((k2_lo_v + 16 * m_pos - k1_v) * inv3_n2) % n2_len)) % Lx_t]) % P
        lg = 2
        while lg <= unit_t:
            hp = lg >> 1; wl = pow(w_u, unit_t // lg, P)
            for off in range(0, unit_t, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], (v[off + j + hp] * ww) % P
                    v[off + j], v[off + j + hp] = (u + y) % P, (u - y) % P; ww = (ww * wl) % P
            lg <<= 1
        out_tb[k1_v][int(f"{k2_lo_v:04b}"[::-1], 2) * unit_t : (int(f"{k2_lo_v:04b}"[::-1], 2) + 1) * unit_t] = v
    for k1 in range(3):
        v = out_tb[k1]; lg = 2 * unit_t
        for _ in range(4):
            hp = lg >> 1; wl = pow(w2_t, n2_len // lg, P)
            for off in range(0, n2_len, lg):
                ww = 1
                for j in range(hp):
                    u, y = v[off + j], (v[off + j + hp] * ww) % P
                    v[off + j], v[off + j + hp] = (u + y) % P, (u - y) % P; ww = (ww * wl) % P
            lg <<= 1
    y_got = [0] * K_t; w3_2 = (w3_t * w3_t) % P
    for n2 in range(n2_len):
        i0, i1, i2 = (3 * n2) % Lx_t, (n2_len + 3 * n2) % Lx_t, (2 * n2_len + 3 * n2) % Lx_t
        b0, b1, b2 = out_tb[0][n2], out_tb[1][n2], out_tb[2][n2]
        if i0 < K_t: y_got[i0] = (b0 + b1 + b2) % P
        if i1 < K_t: y_got[i1] = (b0 + w3_t * b1 + w3_2 * b2) % P
        if i2 < K_t: y_got[i2] = (b0 + w3_2 * b1 + w3_t * b2) % P
    for j in sorted(set(list(range(5)) + list(range(K_t - 5, K_t)) + [i * (K_t // 15) for i in range(1, 15)])):
        assert y_got[j] == sum(t_ker[j - i] * x_in[i] for i in range(K_t)) % P

# 10. Kernel Check #6 (2D C1 Counterexample), #7 (Step-1 C2N), #8 (Nonvanishing), #9 (ABORT), #10 (Native-Coset), #11 (Zero-Scale Mont)
B2, n2_1t, n2_2t = 8, 12, 8
w24 = prim_root_fp(24); w_o1, w_o2, w_i2 = pow(w24, 2, P), pow(w24, 3, P), prim_root_fp(2 * B2)
def poly_eval_2d(poly, Bs, n2, wo):
    rows = []
    for k in range(n2):
        yk, row, yp = pow(wo, k, P), [0] * Bs, 1
        for blk in range(0, len(poly), Bs):
            for r in range(min(Bs, len(poly) - blk)): row[r] = (row[r] + poly[blk + r] * yp) % P
            yp = (yp * yk) % P
        rows.append(row)
    return rows
def dft_fp(vec, w):
    n = len(vec); return [sum(vec[j] * pow(w, (k * j) % n, P) for j in range(n)) % P for k in range(n)]
M1t = [(19 * i + 3) % P for i in range(33)]; M2t = [(23 * i + 7) % P for i in range(33)]
m1_in1 = [dft_fp(row + [0] * B2, w_i2) for row in poly_eval_2d(M1t, B2, n2_1t, w_o1)]
m1_out2_full = poly_eval_2d(M1t, B2, n2_2t, w_o2)
m1_in2 = [m1_in1[3 * (k // 2)] if k % 2 == 0 else dft_fp(m1_out2_full[k] + [0] * B2, w_i2) for k in range(n2_2t)]
m2_in2 = [dft_fp(row + [0] * B2, w_i2) for row in poly_eval_2d(M2t, B2, n2_2t, w_o2)]
wi_inv, inv_2B2, wo2_inv, inv_n2t = inv_mod(w_i2), inv_mod(2 * B2), inv_mod(w_o2), inv_mod(n2_2t)
f_rows = []
for k in range(n2_2t):
    ph = [(m1_in2[k][r] * m2_in2[k][r]) % P for r in range(2 * B2)]
    pc = [(v * inv_2B2) % P for v in dft_fp(ph, wi_inv)]; yk = pow(w_o2, k, P)
    f_rows.append([(pc[r] + pc[r + B2] * yk) % P for r in range(B2)])
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert [(m1_in2[1][r] * m2_in2[1][r]) % P for r in range(2 * B2)] != dft_fp(f_rows[1] + [0] * B2, w_i2)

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
    q = [0] * (len(a) - db); ib = pow(b[-1], P - 2, P)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a
def _checked_euclid_guard(a, b, max_deg_h=64):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        q, r = _poly_divmod_toy(a, b); ops += 1
        if (len(q) - 1) > 1: return "ABORT", ops
        a, b = b, r
    return ("ABORT", ops) if (len(a) - 1) > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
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
A_o1 = [_ev24(A_p, u) for u in u_o1_nc]; A_o2 = [_ev24(A_p, u) for u in u_o2_nc]
G_o1 = [_ev24(G_p, u) for u in u_o1_nc]; G_o2 = [_ev24(G_p, u) for u in u_o2_nc]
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

# 11. Kernel Check #12: F-COST-LOADS Literal-Load Audit (126 loads, 200/200 bit-exact vs verifier/poseidon.py:digest)
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_const_payload = json.dumps({"p": hex(P), "mds": _MDS_HEX, "rc_r15": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "3d146806ad0d9f06eb645c4d977df0e8865abda5949bdafd0e5a4432fe210d19"
_INV5 = pow(5, -1, P - 1)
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
assert _hom[0] == 0x2a738673c8ae686e8f92b92654e363a65d6c4f1e9224c0e008dbdd7bca49e332 != 0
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
assert _OS == 0x35bd55d9e434c2aef91a82f93e86c977b483897d33626e065af5dec5b5ab2eda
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
_rng_l = _rand_mod.Random(15002026)
for _ in range(200):
    _W = _rng_l.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, _INV5, P)
    _msg = ((pow((_U0 + _du * _tau) % P, _INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv * _tau) % P, _INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (125, 192, 126) and _na + _nm == L_OPS and (1 << 31) * B_PER_PT == 2_044_404_432_896 < 10**13

# 12. Kernel Check #13: Instrumented Recursive hgcd3 Batch-Width Check (H-BATCH-2)
_INV2 = (P + 1) // 2; _i4_h = prim_root_fp(4)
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

print(f"ROW_B={ROW_B} ROW_C={ROW_C} ROW_D={ROW_D} ROW_G={ROW_G} N_MAX={N_MAX}")
print(f"ROW_D_CNT1_K7={ROW_D_CNT1_K7} t_cnt1_k7={t_cnt1_k7:.7f} mgn_norm_k7={t_cnt1_k7 + m_raw - 20 + _exact_mgn:.5f}")
print(f"ROW_D_CNT1_K6={ROW_D_CNT1_K6} t_cnt1_k6={t_cnt1_k6:.7f} mgn_norm_k6={t_cnt1_k6 + m_raw - 20 + _exact_mgn:.5f}")
print(f"GT_R3_GEO=({R3F_G},{R3T_G}) GT_R3_XCO=({R3F_X},{R3T_X}) OB128_OPS={_ob128_ops} RADER257_DM_H2=({_dm257.tot()},{_op_h2.tot()}) RADER257_1P=({_r257_f1.tot()},{_r257_i1.tot()}) RADER257_2P=({_r257_f2.tot()},{_r257_i2.tot()}) RADER257_FP2=({_r257_fp2_fops},{_r257_fp2_iops}) RADER43=({_op43f.tot()},{_op43i.tot()})")
print(f"D_PEAK={D_PEAK} HEADROOM={POOL_CAP - D_PEAK} EV={D_EV} D_SB_PEAK={D_SB_PEAK} SB_HEADROOM={POOL_CAP - D_SB_PEAK} JM47_RANGE=({min(_jm47_peaks)},{max(_jm47_peaks)}) SLAB_USED={slab_used}")
print(f"BATCH_MEASURED_124={_bsum[124]}")

# 13. Wave-10/Wave-11 Fix: All 12 _OpC Linear Budgets + 4-Row CRT (Real & Herm) + Moller3 (M_info[j], 4M+1 fold, 59-op 3-coeff unwrap, d0-d1>1 ABORT, coeff Q*R1) + 2row_top + Top-Down Safety
_NEG_I4 = (-_i4_h) % P
def _fp2_m3_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
def _fp2_m4_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return op.a(p1, op.m(BETA, p2)), op.a(p3, p4)
def _fold2_2m_op(p, op, Mlen):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); op.st += 2
    return r0, r1
def _fold2_4m_op(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3); r0[kk] = op.a(e, o); r1[kk] = op.s(e, o); op.st += 2
    return r0, r1
def _fold3_2m_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); r2[kk] = op.a(a0, op.m(i4v, a1)); op.st += 3
    return r0, r1, r2
def _fold3_4m_op(p, op, Mlen, i4v):
    # Explicitly handles len(p) == 4*Mlen + 1: X^{4M} == 1 mod (X^M-1)(X^M+1)(X^M-i4v) adds p[4*M] into a0 (+2 ops)
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        if kk == 0 and len(p) > 4 * Mlen: op.ld += 1; a0 = op.a(a0, p[4 * Mlen])
        e = op.a(a0, a2); o = op.a(a1, a3)
        r0[kk] = op.a(e, o); r1[kk] = op.s(e, o)
        r2[kk] = op.a(op.s(a0, a2), op.m(i4v, op.s(a1, a3))); op.st += 3
    return r0, r1, r2
def _unwrap_crt3_3coeff(r0_crt, r1_crt, Mlen, p0_0, p0_1, p1_0, op=None):
    # Exact 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-I4) = X^{3M} - I4*X^{2M} - X^M + I4:
    # recovers r0: X^{3M}, X^{3M+1} and r1: X^{3M} via p_{3M+t} = I4*(y[t] - p_t) mod p.
    # Full _OpC metering (cached R1[0][*][0], a[0], b[0]; I4 already in reg from fold): 19 ld + 14 mul + 14 add + 12 st = 59 ops/node.
    r0 = list(r0_crt) + [0] * max(0, 3 * Mlen - len(r0_crt))
    r1 = list(r1_crt) + [0] * max(0, 3 * Mlen - len(r1_crt))
    if op is not None:
        op.ld += 4; _ = op.a(op.m(1, 2), op.m(3, 4))
        op.ld += 4; _ = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
        op.ld += 2; _ = op.a(op.m(9, 2), op.m(10, 4))
        c_list = []
        for buf, idx, pt in ((r0, 0, p0_0), (r0, 1, p0_1), (r1, 0, p1_0)):
            op.ld += 1; cv = op.m(op.s(buf[idx], pt), _i4_h); buf[idx] = pt; op.st += 1
            op.ld += 1; buf[Mlen + idx] = op.s(buf[Mlen + idx], cv); op.st += 1
            op.ld += 1; buf[2 * Mlen + idx] = op.s(buf[2 * Mlen + idx], op.m(_i4_h, cv)); op.st += 1
            op.st += 1; c_list.append(cv)
        c0_0, c0_1, c1_0 = c_list
    else:
        c0_0 = (_i4_h * (r0[0] - p0_0)) % P
        c0_1 = (_i4_h * (r0[1] - p0_1)) % P
        c1_0 = (_i4_h * (r1[0] - p1_0)) % P
        if c0_0:
            r0[0] = p0_0; r0[Mlen] = (r0[Mlen] - c0_0) % P; r0[2 * Mlen] = (r0[2 * Mlen] - _i4_h * c0_0) % P
        if c0_1:
            r0[1] = p0_1; r0[Mlen + 1] = (r0[Mlen + 1] - c0_1) % P; r0[2 * Mlen + 1] = (r0[2 * Mlen + 1] - _i4_h * c0_1) % P
        if c1_0:
            r1[0] = p1_0; r1[Mlen] = (r1[Mlen] - c1_0) % P; r1[2 * Mlen] = (r1[2 * Mlen] - _i4_h * c1_0) % P
    r0 = r0 + [c0_0, c0_1]; r1 = r1 + [c1_0]
    while len(r0) > 1 and r0[-1] == 0: r0.pop()
    while len(r1) > 1 and r1[-1] == 0: r1.pop()
    return r0, r1, c0_0, c0_1, c1_0
def _coeff_divmod_deg1_op(r0, r1, op):
    da, db = len(r0) - 1, len(r1) - 1
    assert 0 <= da - db <= 1 and db >= 1
    op.ld += 2; inv_lc = inv_mod(r1[db]); op.mul += 381
    if da == db:
        q0 = op.m(r0[da], inv_lc); rem = [0] * db
        for jj in range(db):
            op.ld += 2; rem[jj] = op.s(r0[jj], op.m(q0, r1[jj])); op.st += 1
        return [q0], rem
    op.ld += 2; q1 = op.m(r0[da], inv_lc)
    q0 = op.m(op.s(r0[da - 1], op.m(q1, r1[db - 1])), inv_lc)
    rem = [0] * db; prev_r1 = r1[db - 1]
    for jj in range(db - 1, 0, -1):
        op.ld += 2; r1_jm1 = r1[jj - 1]
        rem[jj] = op.s(op.s(r0[jj], op.m(q1, r1_jm1)), op.m(q0, prev_r1)); op.st += 1; prev_r1 = r1_jm1
    op.ld += 1; rem[0] = op.s(r0[0], op.m(q0, prev_r1)); op.st += 1
    return [q0, q1], rem
def _coeff_qr1_op(R1, q, op):
    nq0 = op.s(0, q[0]); nq1 = op.s(0, q[1]) if len(q) > 1 else 0; new_r1 = []
    for cc in range(2):
        u, v = R1[0][cc], R1[1][cc]; Lu, Lv = len(u), len(v); assert Lv >= 1
        Lo = max(Lu, Lv + len(q) - 1); out = [0] * Lo
        if len(q) == 1:
            for kk in range(Lo):
                uk = u[kk] if kk < Lu else 0
                if kk < Lu: op.ld += 1
                if kk < Lv: op.ld += 1; out[kk] = op.a(uk, op.m(nq0, v[kk]))
                else: out[kk] = uk
                op.st += 1
        else:
            op.ld += 2; prev_v = v[0]; out[0] = op.a(u[0] if Lu > 0 else 0, op.m(nq0, prev_v)); op.st += 1
            for kk in range(1, Lv):
                op.ld += 2; vk = v[kk]
                out[kk] = op.a(op.a(u[kk] if kk < Lu else 0, op.m(nq0, vk)), op.m(nq1, prev_v)); op.st += 1; prev_v = vk
            if Lv < Lu: op.ld += 1
            out[Lv] = op.a(u[Lv] if Lv < Lu else 0, op.m(nq1, prev_v)); op.st += 1
            for kk in range(Lv + 1, Lo): op.ld += 1; out[kk] = u[kk]; op.st += 1
        new_r1.append(out)
    return [R1[1], new_r1]
def _fold4_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]; t = op.m(i4v, a1)
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); r2[kk] = op.a(a0, t); r3[kk] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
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

_Mm_r = 32; _wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
_g0_map = {1: 1, P - 1: prim_root_fp(2 * _Mm_r), _i4_h: prim_root_fp(4 * _Mm_r), _NEG_I4: inv_mod(prim_root_fp(4 * _Mm_r))}
def _fwd_1dr(poly, g):
    g0 = _g0_map[g]; assert pow(g0, _Mm_r, P) == g
    pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * kk) % _Mm_r, P) for s in range(_Mm_r)) % P for kk in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = _g0_map[g]
    return [(sum(spec[kk] * pow(_wMri, (s * kk) % _Mm_r, P) for kk in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]

_rl = _rand_mod.Random(1509)
_M1_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
# 1D Real moller3 t1 (4M+1 fold3_4m + matvec + CRT3 + _OpC-metered 59-op 3-coeff CRT3 unwrap + 8*M permute), t2, out
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_fold3_4m_op([1] * (4 * _Mm_r + 1), _op_rt1, _Mm_r, _i4_h); _fold3_4m_op([1] * (4 * _Mm_r + 1), _op_rt1, _Mm_r, _i4_h)
for _ in range(3 * _Mm_r):
    _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(6, 4)); _op_rt1.st += 2
for _ in range(2 * _Mm_r):
    _op_rt1.ld += 3; _s = _op_rt1.a(1, 2); _c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(_c1, _c1)
    _d = _op_rt1.s(3, _op_rt1.m(_i4_h, _c1)); _ = _op_rt1.a(_s, _d); _ = _op_rt1.s(_s, _d); _op_rt1.st += 3
# Full _OpC-metered O(1) 3-coeff CRT3 unwrap (c0_0, c0_1, c1_0): 19 ld + 14 mul + 14 add + 12 st = 59 ops
_op_uw_r = _OpC()
_unwrap_crt3_3coeff([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 4, _op_uw_r)
assert _op_uw_r.tot() == 59 and _op_uw_r.ld == 19 and _op_uw_r.mul == 14 and _op_uw_r.add == 14 and _op_uw_r.st == 12
_op_rt1.ld += _op_uw_r.ld; _op_rt1.mul += _op_uw_r.mul; _op_rt1.add += _op_uw_r.add; _op_rt1.st += _op_uw_r.st
assert _op_rt1.tot() + 8 * _Mm_r == 3456 <= T1_LIN_R * _Mm_r
_op_ro3 = _OpC(); _op_ro3.lc("I4")
_afr, _bfr = _fold3_2m_op(_a_r, _op_ro3, _Mm_r, _i4_h), _fold3_2m_op(_b_r, _op_ro3, _Mm_r, _i4_h); _r1d_t1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, _i4_h), (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[rr][cc], _g) for cc in range(2)] for rr in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g), _fwd_1dr(_bfr[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for kk in range(_Mm_r):
        _op_ro3.ld += 6
        _o0[kk] = _op_ro3.a(_op_ro3.m(_me[0][0][kk], _ae[kk]), _op_ro3.m(_me[0][1][kk], _be[kk]))
        _o1[kk] = _op_ro3.a(_op_ro3.m(_me[1][0][kk], _ae[kk]), _op_ro3.m(_me[1][1][kk], _be[kk]))
        _op_ro3.st += 2
    _r1d_t1.append((_inv_1dr(_o0, _g, _sc), _inv_1dr(_o1, _g, _sc)))
for _pi in range(2):
    r0, r1, r2 = _r1d_t1[0][_pi], _r1d_t1[1][_pi], _r1d_t1[2][_pi]; o = [0] * (3 * _Mm_r)
    for kk in range(_Mm_r):
        _op_ro3.ld += 3; s = _op_ro3.a(r0[kk], r1[kk]); c1 = _op_ro3.s(r0[kk], r1[kk]); o1 = _op_ro3.a(c1, c1)
        d = _op_ro3.s(r2[kk], _op_ro3.m(_i4_h, c1)); o[kk] = _op_ro3.a(s, d); o[_Mm_r + kk] = o1; o[2 * _Mm_r + kk] = _op_ro3.s(s, d); _op_ro3.st += 3
    _p0, _p1 = _pmul_h(_M1_r[_pi][0], _a_r), _pmul_h(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(3 * _Mm_r)]
_op_rov = _OpC()
for _ in range(2 * 3 * _Mm_r): _op_rov.ld += 2; _ = _op_rov.a(1, 2); _op_rov.st += 1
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
    _r1d_t2.append([[_inv_1dr(_oe[rr][cc], _g, _INV2) for cc in range(2)] for rr in range(2)])
for rr in range(2):
    for cc in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for kk in range(_Mm_r):
            _op_rt2.ld += 2; _o2[kk] = _op_rt2.a(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _o2[_Mm_r + kk] = _op_rt2.s(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _op_rt2.st += 2
        _pa, _pb = _pmul_h(_M2_r[rr][0], _M1_r[0][cc]), _pmul_h(_M2_r[rr][1], _M1_r[1][cc])
        assert _o2 == [((_pa[kk] if kk < len(_pa) else 0) + (_pb[kk] if kk < len(_pb) else 0)) % P for kk in range(2 * _Mm_r)]
assert _op_rt1.tot() + 8 * _Mm_r <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + 8 * _Mm_r <= T2_LIN_R * _Mm_r
assert _op_ro3.tot() + _op_rov.tot() <= OUT_LIN_R * _Mm_r

# 1D Hermitian worst-case M=86 (3m and 4m) for moller3 t1 (3-coeff unwrap), t2, out
_Mh_lin = 86; _h_met = {}
for _mfn, _lbl in ((_fp2_m4_op, "4m"), (_fp2_m3_op, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, _i4_h); _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, _i4_h)
    for _ in range(3 * (_Mh_lin // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh_lin):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(_i4_h, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    # Full _OpC-metered O(1) 3-coeff CRT3 unwrap (59 ops << M)
    _op_uw_h = _OpC()
    _unwrap_crt3_3coeff([1] * (3 * _Mh_lin), [1] * (3 * _Mh_lin), _Mh_lin, 2, 3, 4, _op_uw_h)
    assert _op_uw_h.tot() == 59
    _oh1.ld += _op_uw_h.ld; _oh1.mul += _op_uw_h.mul; _oh1.add += _op_uw_h.add; _oh1.st += _op_uw_h.st
    _oho = _OpC(); _oho.lc("I4"); _oho.lc("BETA")
    _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, _i4_h); _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, _i4_h)
    for _ in range(3 * (_Mh_lin // 2)):
        _oho.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oho); _t01 = _mfn((7, 8), (3, 4), _oho); _ = (_oho.a(_t00[0], _t01[0]), _oho.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oho); _t11 = _mfn((11, 12), (3, 4), _oho); _ = (_oho.a(_t10[0], _t11[0]), _oho.a(_t10[1], _t11[1]))
        _oho.st += 4
    for _ in range(2 * _Mh_lin):
        _oho.ld += 3; _s = _oho.a(1, 2); _c1 = _oho.s(1, 2); _ = _oho.a(_c1, _c1)
        _d = _oho.s(3, _oho.m(_i4_h, _c1)); _ = _oho.a(_s, _d); _ = _oho.s(_s, _d); _oho.st += 3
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
    assert _oh1.tot() + 8 * _Mh_lin <= T1_LIN_H * _Mh_lin and _oh2.tot() + 8 * _Mh_lin <= T2_LIN_H * _Mh_lin
    assert _oho.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh_lin
    _h_met[_lbl] = (round((_oh1.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oh2.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oho.tot() + _oh_ov.tot()) / _Mh_lin, 3))

# Outer 2row_top (RO_FOLD_2R, OUT_2ROW_TOP_R, OUT_2ROW_TOP_H) _OpC checks
_op_rf2 = _OpC()
for _ in range(4): _fold2_2m_op([1] * (2 * _Mm_r), _op_rf2, _Mm_r)
assert _op_rf2.tot() <= RO_FOLD_2R * _Mm_r
_op_t2r = _OpC(); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_t2r.ld += 6; _ = _op_t2r.a(_op_t2r.m(1, 2), _op_t2r.m(3, 4)); _ = _op_t2r.a(_op_t2r.m(5, 2), _op_t2r.m(6, 4)); _op_t2r.st += 2
for _ in range(2 * _Mm_r): _op_t2r.ld += 2; _ = _op_t2r.a(1, 2); _ = _op_t2r.s(1, 2); _op_t2r.st += 2
for _ in range(2 * 2 * _Mm_r): _op_t2r.ld += 1; _op_t2r.st += 1
for _ in range(2 * 2 * _Mm_r): _op_t2r.st += 1
assert _op_t2r.tot() <= OUT_2ROW_TOP_R * _Mm_r
_t2h_met = {}
for _mfn, _lbl in ((_fp2_m4_op, "4m"), (_fp2_m3_op, "3m")):
    _ot = _OpC(); _ot.lc("BETA"); _fold2_4m_op([1] * (4 * _Mh_lin), _ot, _Mh_lin); _fold2_4m_op([1] * (4 * _Mh_lin), _ot, _Mh_lin)
    for _ in range(2 * (_Mh_lin // 2)):
        _ot.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _ot); _t01 = _mfn((7, 8), (3, 4), _ot); _ = (_ot.a(_t00[0], _t01[0]), _ot.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _ot); _t11 = _mfn((11, 12), (3, 4), _ot); _ = (_ot.a(_t10[0], _t11[0]), _ot.a(_t10[1], _t11[1]))
        _ot.st += 4
    for _ in range(2 * _Mh_lin): _ot.ld += 2; _ = _ot.a(1, 2); _ = _ot.s(1, 2); _ot.st += 2
    for _ in range(2 * 2 * _Mh_lin): _ot.ld += 1; _ot.st += 1
    for _ in range(2 * 2 * _Mh_lin): _ot.st += 1
    assert _ot.tot() <= OUT_2ROW_TOP_H * _Mh_lin
    _t2h_met[_lbl] = round(_ot.tot() / _Mh_lin, 3)

# Explicit 4-row CRT outer loop X^M - {1, -1, i, -i}: real M=32 bit-exact + Herm M=86 3m/4m + Herm M=258 bit-exact
_Ro_r = [[[_rl.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_ach_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _bch_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
assert len(_Ro_r[0][0]) + len(_ach_r) - 1 == 4 * _Mm_r - 5 < 4 * _Mm_r
_op_rf4 = _OpC(); _op_rf4.lc("I4")
_Ro_f = [[_fold4_op(_Ro_r[rr][cc], _op_rf4, _Mm_r, _i4_h) for cc in range(2)] for rr in range(2)]
assert _op_rf4.tot() <= RO_FOLD_4R * _Mm_r
_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
_af4 = _fold4_op(_ach_r, _op_o4r, _Mm_r, _i4_h); _bf4 = _fold4_op(_bch_r, _op_o4r, _Mm_r, _i4_h)
_o4_rows = []
for _ri, _g in enumerate((1, P - 1, _i4_h, _NEG_I4)):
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
    _p0, _p1 = _pmul_h(_Ro_r[_pi_out][0], _ach_r), _pmul_h(_Ro_r[_pi_out][1], _bch_r)
    assert len(_p0) == 4 * _Mm_r - 5
    assert _o4_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _Mm_r)]
    for _ in range(4 * _Mm_r): _op_o4r.ld += 2; _ = _op_o4r.a(1, 2); _op_o4r.st += 1
assert _op_o4r.tot() <= OUT_LIN_4R_R * _Mm_r

_op_rf4h = _OpC(); _op_rf4h.lc("I4")
for _ in range(4): _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _op_rf4h, _Mh_lin, _i4_h)
assert _op_rf4h.tot() <= RO_FOLD_4R * _Mh_lin
_o4h_met = {}
for _mfn, _lbl in ((_fp2_m4_op, "4m"), (_fp2_m3_op, "3m")):
    _oo = _OpC(); _oo.lc("I4"); _oo.lc("-I4"); _oo.lc("BETA")
    _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, _i4_h)
    _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, _i4_h)
    for _ in range(4 * (_Mh_lin // 2)):
        _oo.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oo); _t01 = _mfn((7, 8), (3, 4), _oo); _ = (_oo.a(_t00[0], _t01[0]), _oo.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oo); _t11 = _mfn((11, 12), (3, 4), _oo); _ = (_oo.a(_t10[0], _t11[0]), _oo.a(_t10[1], _t11[1]))
        _oo.st += 4
    _dummy_rows = [[[_rl.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(4)]
    _crt4_2p(_dummy_rows, _oo, _Mh_lin, _NEG_I4)
    for _ in range(2 * 4 * _Mh_lin): _oo.ld += 2; _ = _oo.a(1, 2); _oo.st += 1
    assert _oo.tot() <= OUT_LIN_4R_H * _Mh_lin
    _o4h_met[_lbl] = round(_oo.tot() / _Mh_lin, 3)

# Bit-exact 4-row Hermitian CRT check (M=258 = 2*3*43 over F_{p^2})
_M_h4 = 258; _w_r4 = prim_root_fp(8); _z_odd_h = fp2_mul((w3_fp, 0), w43)
def _roots_h4(alpha):
    b = {1: 1, P - 1: _i4_h, _i4_h: _w_r4, _NEG_I4: pow(_w_r4, 3, P)}[alpha]
    assert (b * b) % P == alpha
    return [fp2_mul((b, 0), fp2_pow(_z_odd_h, mm)) for mm in range(129)] + [fp2_mul(((-b) % P, 0), fp2_pow(_z_odd_h, mm)) for mm in range(129)]
def _eval_on_h4(poly, rts):
    out = []
    for r in rts:
        acc = (0, 0)
        for c in reversed(poly): p = fp2_mul(acc, r); acc = ((p[0] + c) % P, p[1])
        out.append(acc)
    return out
def _interp_h4(vals, rts, inv_4M):
    MM = len(rts); r_inv = [fp2_pow(r, 4 * MM - 1) for r in rts]; r_pow = [(1, 0)] * MM; res = []
    for _ in range(MM):
        acc = (0, 0)
        for ix in range(MM): acc = fp2_add(acc, fp2_mul(vals[ix], r_pow[ix])); r_pow[ix] = fp2_mul(r_pow[ix], r_inv[ix])
        assert acc[1] == 0; res.append((acc[0] * inv_4M) % P)
    return res
_Ro_h = [[[_rl.randrange(P) for _ in range(2 * _M_h4 - 2)] for _ in range(2)] for _ in range(2)]
_ah_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]; _bh_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]
_op_hd = _OpC()
_Rf_h = [[_fold4_op(_Ro_h[rr][cc], _op_hd, _M_h4, _i4_h) for cc in range(2)] for rr in range(2)]
_afh, _bfh = _fold4_op(_ah_h, _op_hd, _M_h4, _i4_h), _fold4_op(_bh_h, _op_hd, _M_h4, _i4_h)
_o4h_rows = []
for _ri, _al in enumerate((1, P - 1, _i4_h, _NEG_I4)):
    _rts = _roots_h4(_al)
    _me = [[_eval_on_h4(_Rf_h[rr][cc][_ri], _rts) for cc in range(2)] for rr in range(2)]
    _ae, _be = _eval_on_h4(_afh[_ri], _rts), _eval_on_h4(_bfh[_ri], _rts)
    _o0 = [fp2_add(fp2_mul(_me[0][0][kk], _ae[kk]), fp2_mul(_me[0][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o1 = [fp2_add(fp2_mul(_me[1][0][kk], _ae[kk]), fp2_mul(_me[1][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o4h_rows.append((_interp_h4(_o0, _rts, inv_mod(4 * _M_h4)), _interp_h4(_o1, _rts, inv_mod(4 * _M_h4))))
_o4h_got = _crt4_2p(_o4h_rows, _op_hd, _M_h4, _NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = _pmul_h(_Ro_h[_pi_out][0], _ah_h), _pmul_h(_Ro_h[_pi_out][1], _bh_h)
    assert len(_p0) == 4 * _M_h4 - 5 < 4 * _M_h4
    assert _o4h_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _M_h4)]

# Coeff-domain deg-1 divmod(3M+1, 3M) + Q*R1 _OpC checks (incl. len(R1[1][c])==M+1, M=64 & M=86, and symbolic j=8..46 <= 32*2^{j-1})
_dmqr_met = {}
for _Mdq, _r1len_extra in ((64, 0), (64, 1), (86, 1)):
    _r1dq = [_rl.randrange(P) for _ in range(3 * _Mdq)] + [_rl.randrange(1, P)]
    _qdq_ref = [_rl.randrange(P), _rl.randrange(1, P)]; _remdq_ref = [_rl.randrange(P) for _ in range(3 * _Mdq)]
    _r0dq = _pmul_h(_qdq_ref, _r1dq)
    for _ii, _vv in enumerate(_remdq_ref): _r0dq[_ii] = (_r0dq[_ii] + _vv) % P
    _R1dq = [[[_rl.randrange(P) for _ in range(_Mdq + _r1len_extra)] for _ in range(2)] for _ in range(2)]
    _op_dq = _OpC()
    _qdq_got, _remdq_got = _coeff_divmod_deg1_op(_r0dq, _r1dq, _op_dq)
    _R1dq_got = _coeff_qr1_op(_R1dq, _qdq_got, _op_dq)
    assert _qdq_got == _qdq_ref and _remdq_got == _remdq_ref
    assert (_qdq_got, _remdq_got) == _poly_divmod_toy(_r0dq, _r1dq)
    for _cc in range(2):
        _pq = _pmul_h([(-_qdq_ref[0]) % P, (-_qdq_ref[1]) % P], _R1dq[1][_cc])
        assert _ptrim_h(_R1dq_got[1][_cc]) == _padd_h(_R1dq[0][_cc], _pq)
    _lim_dq = 32 * (2 * _Mdq) if _Mdq == 64 else 64 * _Mdq
    assert _op_dq.mul >= 381 + 10 * _Mdq and _op_dq.tot() <= 40 * _Mdq + 391 <= _lim_dq
    _dmqr_met[(_Mdq, _r1len_extra)] = _op_dq.tot()
# Also test deg-0 quotient branch (da == db) in _coeff_divmod_deg1_op / _coeff_qr1_op
_r1d0 = [_rl.randrange(P) for _ in range(192)] + [_rl.randrange(1, P)]
_q0d0 = [_rl.randrange(1, P)]; _remd0 = [_rl.randrange(P) for _ in range(192)]
_r0d0 = [(_q0d0[0] * _r1d0[ii] + (_remd0[ii] if ii < 192 else 0)) % P for ii in range(193)]
_op_d0 = _OpC(); _q0g, _r0g = _coeff_divmod_deg1_op(_r0d0, _r1d0, _op_d0)
_R1d0 = [[[_rl.randrange(P) for _ in range(64)] for _ in range(2)] for _ in range(2)]
_R1d0g = _coeff_qr1_op(_R1d0, _q0g, _op_d0)
assert _q0g == _q0d0 and _r0g == _remd0 and _op_d0.tot() <= 40 * 64 + 391
for _cc in range(2):
    assert _ptrim_h(_R1d0g[1][_cc]) == _padd_h(_R1d0[0][_cc], _pmul_h([(-_q0d0[0]) % P], _R1d0[1][_cc]))
# Symbolic j = 8..46 upper bound: deg-1 divmod(3*M_j+1, 3*M_j) + Q*R1 (len(R1)=M_j+1) <= 32 * 2^{j-1}
for _jj_dm in range(8, J_MAX + 1):
    _Mj_dm = M_info[_jj_dm][0]
    _dm_ub = 381 + 8 + 7 * (3 * _Mj_dm - 1) + 4
    _qr_ub = 2 + 2 * (5 + 7 * _Mj_dm + 4 + 1)
    assert _dm_ub + _qr_ub <= 40 * _Mj_dm + 391 <= 32 * (1 << (_jj_dm - 1))


# B-1 (Wave-11b): Unfused in-place NTT-domain q_hat update of R1q[1][0..1] + midQ-only metering + derived _b7_wc (MAJOR-A)
# Regimes active in r=15: 1D Real (j=8..33) & 1D Herm 4m/3m (j=34..46). 2D_fp is N/A (J_MAX=46 < 49).
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # straight-line Fermat P-2 (381 >= 330)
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
        out[1][idx] = _ptrim_h(nu)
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
    # Calls REAL _fp2_m3_op (4 mul + 5 add = 9 ops) / _fp2_m4_op (5 mul + 2 add = 7 ops): zero add undercount!
    mfn = _fp2_m3_op if is_3m else _fp2_m4_op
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
    _mr0q = [_rl.randrange(P) for _ in range(3 * _Mm_q + 2)]; _mr1q = [_rl.randrange(P) for _ in range(3 * _Mm_q + 1)]
    _qqmq, _ = _meter_deg1_step(_mr0q, _mr1q, _op_mq_only)
    _meter_qmul([[[_rl.randrange(P) for _ in range(_Mm_q)] for _ in range(2)] for _ in range(2)], ((-_qqmq[0]) % P, (-_qqmq[1]) % P), _op_qmul_e)
    _ou1r, _ou1h4, _ou1h3 = _OpC(), _OpC(), _OpC()
    _meter_qhat_1d_real(_Mm_q, _ou1r); _meter_qhat_1d_herm(_Mm_q, False, _ou1h4); _meter_qhat_1d_herm(_Mm_q, True, _ou1h3)
    assert _op_mq_only.mul >= 381 and _op_mq_only.tot() == 21 * _Mm_q + 390
    assert _op_qmul_e.tot() == 14 * _Mm_q + 14
    assert _ou1r.tot() == 26 * _Mm_q + 5 and _ou1h4.tot() == 36 * _Mm_q + 8 and _ou1h3.tot() == 40 * _Mm_q + 8
    _lump_q = 64 * _Mm_q
    assert _op_mq_only.tot() + _op_qmul_e.tot() <= _lump_q
    assert _op_mq_only.tot() + _ou1r.tot() <= _lump_q + (T2_LIN_R - 80) * _Mm_q
    assert _op_mq_only.tot() + _ou1h4.tot() <= _lump_q + (T2_LIN_H - 120) * _Mm_q - 1
    if _Mm_q >= 64: assert _op_mq_only.tot() + _ou1h3.tot() <= _lump_q + (T2_LIN_H - 136) * _Mm_q - 1  # 1D Herm starts at j=34 (M>=4.31e9); at toy M=32 const 398 > 11*32=352
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Exhaustive per-level check across ALL j = 8..46 (incl. j=45 asym kr0=False/kr1=True & j=46 both-dropped kr0=False/kr1=False)
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j  # early-return midQ_only + coeff qmul(M)
    if _jq <= 33:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
assert (DROP_FROM_R0, DROP_FROM_R1) == (45, 46)
# Derived base-case j=7 receipt (MAJOR-A: 64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update <= node_D[7]=196,608)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]
# B-1 bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
_R1f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_rl.randrange(P), _rl.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [_padd_h(_R1f_r[0][0], _pmul_h(_nq_b1, _R1f_r[1][0])), _padd_h(_R1f_r[0][1], _pmul_h(_nq_b1, _R1f_r[1][1]))]]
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
        _ref_b1 = _padd_h(_pmul_h(_R2f_r[rr][0], _R1q_b1_ref[0][cc]), _pmul_h(_R2f_r[rr][1], _R1q_b1_ref[1][cc]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# B-1 bit-exact check (1D Herm, M=86=2*43, r=0,1): unfused NTT-domain q_hat update + real _fp2_m4_op / _fp2_m3_op
def _peval_fp2(poly, x):
    acc = (0, 0)
    for cc in reversed(poly): acc = fp2_add(fp2_mul(acc, x), (cc, 0))
    return acc
_z43_b1 = prim_root_fp2(43); _zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (_i4_h, 0)
assert fp2_pow(_zMh_b1, _Mh_lin) == (1, 0) and fp2_pow(_aMh_b1, _Mh_lin) == (P - 1, 0)
_R1h_b1 = [[[_rl.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = _padd_h(_R1h_b1[0][0], _pmul_h(_nq_b1, _R1h_b1[1][0]))
assert len(_R1qh_b1) == _Mh_lin + 1
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh_lin // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_lin // 2): assert _got_h[1] == 0
        else: assert fp2_conj(_got_h) == _peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_lin - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_lin, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_lin, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_lin + 8 and _oh_qh3.tot() == 40 * _Mh_lin + 8
# M-1 top-level check (j=42..46 odd=(3,43,257) table identity; j=48 N/A since J_MAX=46<48)
_W3_tbl = prim_root_fp(3); _Z257_tbl = prim_root_fp2(257)
_t3_43_257_sz = 3 * 43 * 257
assert _t3_43_257_sz == 33_153 and _t3_43_257_sz * 64 == K3_43_257_WORDS * 32 == 2_121_792
_tbl_sample_1 = fp2_mul(fp2_mul(fp2_pow((_W3_tbl, 0), 2), fp2_pow(_z43_b1, 7)), fp2_pow(_Z257_tbl, 13))
assert fp2_pow(_tbl_sample_1, 3 * 43 * 257) == (1, 0)
assert J_MAX == 46 < 48 and all(M_info[jj][1] == (3, 43, 257) for jj in range(42, 47))

# Pure-matrix Moller HGCD with strict M_info[j_lvl][0], 4M+1 fold, 59-op 3-coeff CRT3 unwrap, zero-op (Rm,d0,d1) return & ALL 4 d0-d1>1 ABORT guards, coeff Q*R1
def _mul3_full_h(a, b, M):
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        o[k] = ((s + d) * _INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * _INV2) % P
    return o
def _coeff_at_h(u, v, idx):
    acc = 0
    for ii in range(max(0, idx - len(v) + 1), min(len(u), idx + 1)): acc = (acc + u[ii] * v[idx - ii]) % P
    return acc
_unwrap_hits = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4m_hit": 0, "r1q_len_gt_M": 0, "aborts_dbo2": 0, "aborts_dgap": 0, "aborts_q": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0, "max_depth": 0, "nodes": 0, "max_r0_m_3M": -999, "max_r1_m_3M": -999}
def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        st["aborts_dgap"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_lvl, depth=0, check_normal=True):
    _unwrap_hits["nodes"] += 1; _unwrap_hits["max_depth"] = max(_unwrap_hits["max_depth"], depth)
    da, kt = _pdeg_h(a), n_in // 2
    if n_in <= 16 or j_lvl <= 7 or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if check_normal and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
            q, rem = _poly_divmod_toy(r0, r1)
            if check_normal and _pdeg_h(q) > 1:
                _unwrap_hits["aborts_q"] += 1; _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_base_exit"] += 1; _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    Mr = M_info[j_lvl][0]  # STRICT: M_j from M_info[j_lvl][0], NEVER 1<<(j-2) or bit_length() doubling!
    assert (Mr == (1 << (j_lvl - 2))) if j_lvl <= 33 else ((1 << (j_lvl - 2)) <= Mr < (1 << (j_lvl - 1)))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1: _unwrap_hits["a4m_hit"] += 1
    _op_fv = _OpC(); _fa_f = _fold3_4m_op(a, _op_fv, Mr, _i4_h)
    assert _fa_f[0] == _mulmod_h(a, [1], Mr, 1) and _fa_f[1] == _mulmod_h(a, [1], Mr, P - 1) and _fa_f[2] == _mulmod_h(a, [1], Mr, _i4_h)
    s1 = max(0, da - kt)
    n1_c = kt  # strictly n1 = kt (never doubled)
    assert n1_c == kt and kt <= 4 * M_info[j_lvl - 1][0]
    R1, d0_c1, d1_c1 = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], n1_c, j_lvl - 1, depth + 1, check_normal)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1  # zero-op pre-CRT3 d0-d1>1 guard
    _m00a = _mul3_full_h(R1[0][0], a, Mr); _m01b = _mul3_full_h(R1[0][1], b, Mr)
    _m10a = _mul3_full_h(R1[1][0], a, Mr); _m11b = _mul3_full_h(R1[1][1], b, Mr)
    r0_m3 = [(x + y) % P for x, y in zip(_m00a, _m01b)]
    r1_m3 = [(x + y) % P for x, y in zip(_m10a, _m11b)]
    # Exact O(1) 3-coeff CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-i) = X^{3M} - i*X^{2M} - X^M + i (59 ops metered above)
    _p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    _p0_1 = ((R1[0][0][0] * a[1] if len(a) > 1 else 0) + (R1[0][0][1] * a[0] if len(R1[0][0]) > 1 else 0) + (R1[0][1][0] * b[1] if len(b) > 1 else 0) + (R1[0][1][1] * b[0] if len(R1[0][1]) > 1 else 0)) % P
    _p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    r0_m3, r1_m3, c0_0, c0_1, c1_0 = _unwrap_crt3_3coeff(r0_m3, r1_m3, Mr, _p0_0, _p0_1, _p1_0)
    assert c0_0 == (_coeff_at_h(R1[0][0], a, 3 * Mr) + _coeff_at_h(R1[0][1], b, 3 * Mr)) % P
    assert c0_1 == (_coeff_at_h(R1[0][0], a, 3 * Mr + 1) + _coeff_at_h(R1[0][1], b, 3 * Mr + 1)) % P
    assert c1_0 == (_coeff_at_h(R1[1][0], a, 3 * Mr) + _coeff_at_h(R1[1][1], b, 3 * Mr)) % P
    if c0_0: _unwrap_hits["c0_top0"] += 1
    if c0_1: _unwrap_hits["c0_top1"] += 1
    if c1_0: _unwrap_hits["c1_top0"] += 1
    r0_ex = _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    r1_ex = _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    assert _pdeg_h(r0_ex) <= 3 * Mr + 1 and _pdeg_h(r1_ex) <= 3 * Mr and r0_m3 == r0_ex and r1_m3 == r1_ex
    _unwrap_hits["max_r0_m_3M"] = max(_unwrap_hits["max_r0_m_3M"], _pdeg_h(r0_ex) - 3 * Mr)
    _unwrap_hits["max_r1_m_3M"] = max(_unwrap_hits["max_r1_m_3M"], _pdeg_h(r1_ex) - 3 * Mr)
    r0, r1 = r0_m3, r1_m3
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
    q, rem = _poly_divmod_toy(r0, r1)
    if check_normal and _pdeg_h(q) > 1:
        _unwrap_hits["aborts_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    # Coeff-domain Q*R1 (zero unmetered _mul2_h wrap; handles len(R1q) == Mr + 1 cleanly)
    R1 = [R1[1], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if max(len(R1[1][0]), len(R1[1][1])) > Mr: _unwrap_hits["r1q_len_gt_M"] += 1
    r0, r1 = r1, rem
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_post_midq_early"] += 1; _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        _unwrap_hits["aborts_post_midq"] += 1; _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    assert 2 * rd <= 4 * M_info[j_lvl - 1][0] + 1
    R2, d0_c2, d1_c2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, depth + 1, check_normal)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1
    Ro = [[_padd_h(_mul2_h(R2[ii][0], R1[0][jj], Mr), _mul2_h(R2[ii][1], R1[1][jj], Mr)) for jj in (0, 1)] for ii in (0, 1)]
    assert Ro == [[_padd_h(_pmul_h(R2[ii][0], R1[0][jj]), _pmul_h(R2[ii][1], R1[1][jj])) for jj in (0, 1)] for ii in (0, 1)]
    return Ro, s2 + d0_c2, s2 + d1_c2

# Symbolic M_info[j] schedule sizing & divisibility check across ALL j = 8..46
for _jj in range(8, J_MAX + 1):
    _Mj = M_info[_jj][0]; assert 4 * _Mj >= (1 << _jj)
    assert (P * P - 1) % (4 * _Mj) == 0
    if _jj >= 34: assert 3 * _Mj - 1 >= 3 * (1 << (_jj - 2)) + 1 and 4 * _Mj >= (1 << _jj) + 1
    if _jj >= 9:
        _kt_j = (1 << (_jj - 1)) - 2
        assert _kt_j <= 4 * M_info[_jj - 1][0] and (1 << (_jj - 1)) <= 4 * M_info[_jj - 1][0]
# Depth d = 0..3 Pallas F_p tests: n_in in {k, 2*k, 2^j-1, 2^j, 4*M_j} on j = 8, 9 + j = 10 (d = 3)
_n_dbo2_exp = 0
for _jm, _nins in ((8, (126, 252, 255, 256)), (9, (254, 508, 511, 512)), (10, (510, 1020, 1023, 1024))):
    _Mm = M_info[_jm][0]; _km = (1 << (_jm - 1)) - 2
    assert 4 * _Mm in _nins and _km in _nins and 2 * _km in _nins and ((1 << _jm) - 1) in _nins and (1 << _jm) in _nins
    for _nin_t in _nins:
        _am = [_rl.randrange(P) for _ in range(_nin_t)] + [1]
        _bm = [_rl.randrange(P) for _ in range(_nin_t - 1)] + [1]
        _Rom, _d0m, _d1m = _hgcd3_moller(_am, _bm, _nin_t, _jm)
        assert _Rom != "ABORT"
        _r0ex = _padd_h(_pmul_h(_Rom[0][0], _am), _pmul_h(_Rom[0][1], _bm))
        _r1ex = _padd_h(_pmul_h(_Rom[1][0], _am), _pmul_h(_Rom[1][1], _bm))
        _kt_t = _nin_t // 2
        assert _d0m == _pdeg_h(_r0ex) and _d1m == _pdeg_h(_r1ex)
        assert _pdeg_h(_r1ex) <= _nin_t - _kt_t < _pdeg_h(_r0ex)
        if _nin_t == 2 * _km:
            assert _pdeg_h(_r0ex) <= 2 * _Mm - 1 and _pdeg_h(_r1ex) <= 2 * _Mm - 1
            assert _padd_h(_mul2_h(_Rom[0][0], _am, _Mm), _mul2_h(_Rom[0][1], _bm, _Mm)) == _r0ex
            assert _padd_h(_mul2_h(_Rom[1][0], _am, _Mm), _mul2_h(_Rom[1][1], _bm, _Mm)) == _r1ex
            if _jm in (8, 9):
                _Roh, _r0h, _r1h = _hgcd3_h(_am, _bm, _nin_t, {k: [] for k in _BATCH_MIN} | {"tree_shapes": set()})
                assert _Rom == _Roh and _r0ex == _r0h and _r1ex == _r1h
        # dbo = 2 abnormal quotient test (caught by inline deg(q) > 1 ABORT guard!)
        _am2 = [_rl.randrange(P) for _ in range(_nin_t)] + [1]
        _bm2 = [_rl.randrange(P) for _ in range(_nin_t - 2)] + [1]
        _n_dbo2_exp += 1
        _res2, _, _ = _hgcd3_moller(_am2, _bm2, _nin_t, _jm)
        assert _res2 == "ABORT"
        _unwrap_hits["aborts_dbo2"] += 1
# Non-vacuous direct unit tests for ALL 4 M-2 d0 - d1 > 1 ABORT guard classes:
# 1) Base-exit d0_b - d1_b > 1 (j_lvl=7, deg=10,9 -> last step leaves d0_b=9, d1_b=7 <= 8)
_r1_be = [_rl.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rl.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_base_exit"] == 1
# 2) Post-midQ early-return d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+1 -> d1=13, rem=9 <= 9, gap=4)
_r1t_e = [_rl.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq_early"] == 1
# 3) Post-midQ d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+(1+X+X^2) -> d1=13, rem=11 > 9, gap=2)
_r1t_p = [_rl.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq"] == 1
# 4) Recursive (non-manual) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller (depth-1 return stub)
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rl.randrange(P) for _ in range(252)] + [1], [_rl.randrange(P) for _ in range(251)] + [1], 252, 8, 0, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _unwrap_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _unwrap_hits) is False
# Direct synthetic 3-coeff degree-(3*M+1, 3*M) CRT3 unwrap check (all 3 overflow coeffs nonzero)
_Mu = 16
_pu0 = [_rl.randrange(P) for _ in range(3 * _Mu)] + [_rl.randrange(1, P), _rl.randrange(1, P)]
_pu1 = [_rl.randrange(P) for _ in range(3 * _Mu)] + [_rl.randrange(1, P)]
def _mk_crt3(pp, MM):
    cr = [0] * (3 * MM)
    for ii, cc in enumerate(pp):
        if ii < 3 * MM: cr[ii] = (cr[ii] + cc) % P
        else:
            tt = ii - 3 * MM
            cr[tt] = (cr[tt] - _i4_h * cc) % P; cr[MM + tt] = (cr[MM + tt] + cc) % P; cr[2 * MM + tt] = (cr[2 * MM + tt] + _i4_h * cc) % P
    return cr
_ur0, _ur1, _uc00, _uc01, _uc10 = _unwrap_crt3_3coeff(_mk_crt3(_pu0, _Mu), _mk_crt3(_pu1, _Mu), _Mu, _pu0[0], _pu0[1], _pu1[0])
assert _ur0 == _pu0 and _ur1 == _pu1 and _uc00 == _pu0[3 * _Mu] and _uc01 == _pu0[3 * _Mu + 1] and _uc10 == _pu1[3 * _Mu]
# Strengthened MIN-4 guard: check parent n1 = kt (even) AND odd child n1_c1 = kt // 2 (2^{j-2} - 1, where +(n1_c1 & 1) ACTUALLY doubles Mr_c1!)
for _jj in range(9, J_MAX + 1):
    _kt_j = (1 << (_jj - 1)) - 2
    assert (_kt_j & 1) == 0 and _kt_j <= 4 * M_info[_jj - 1][0] and 4 * M_info[_jj - 1][0] >= (1 << (_jj - 1))
    assert (P * P - 1) % (4 * M_info[_jj - 1][0]) == 0
    _kt_c1_odd = _kt_j // 2
    _n1_c1 = _kt_c1_odd  # odd: 2^{j-2} - 1; adding (_kt_c1_odd & 1) flips Mr_c1 from 2^{j-3} to 2^{j-2}!
    assert (_kt_c1_odd & 1) == 1
    _mr_c1 = 1 << ((_n1_c1 // 2 + 1) - 1).bit_length()
    assert _mr_c1 == (1 << (_jj - 3)) <= M_info[_jj - 1][0]
    _n1_c1_bad = _kt_c1_odd + (_kt_c1_odd & 1)
    assert _n1_c1_bad == (1 << (_jj - 2)) and (1 << ((_n1_c1_bad // 2 + 1) - 1).bit_length()) == 2 * _mr_c1
assert _unwrap_hits["max_depth"] >= 3 and _unwrap_hits["aborts_dbo2"] == _n_dbo2_exp and _unwrap_hits["aborts_base"] == _n_dbo2_exp + 1 and _unwrap_hits["aborts_dgap"] == _n_dbo2_exp + 4 and _unwrap_hits["aborts_base_exit"] == 1 and _unwrap_hits["aborts_pre_crt3"] == 1 and _unwrap_hits["aborts_post_midq_early"] == 1 and _unwrap_hits["aborts_post_midq"] == 1
assert _unwrap_hits["max_r0_m_3M"] <= 1 and _unwrap_hits["max_r1_m_3M"] <= 0
assert all(_unwrap_hits[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "a4m_hit", "r1q_len_gt_M"))

# Top-down in-place outer chunk overwrite safety (2row_top + 4-row CRT chunks, partial last chunk)
_Mt, _kt = 64, 126; _Llot = 2 * _kt + 37; _degt = _Llot + 2 * _kt
_at = [_rl.randrange(P) for _ in range(_degt)] + [1]; _bt = [_rl.randrange(P) for _ in range(_degt - 1)] + [1] + [0]
_Rot, _, _ = _hgcd3_moller(_at[_Llot:], _bt[_Llot:], 2 * _kt, 8)
_r0ref = _padd_h(_pmul_h(_Rot[0][0], _at), _pmul_h(_Rot[0][1], _bt))
_r1ref = _padd_h(_pmul_h(_Rot[1][0], _at), _pmul_h(_Rot[1][1], _bt))
_Abuf, _Bbuf = list(_at), list(_bt)
_t0t = _padd_h(_mul2_h(_Rot[0][0], _Abuf[_Llot:], _Mt), _mul2_h(_Rot[0][1], _Bbuf[_Llot:], _Mt))
_t1t = _padd_h(_mul2_h(_Rot[1][0], _Abuf[_Llot:], _Mt), _mul2_h(_Rot[1][1], _Bbuf[_Llot:], _Mt))
for _ix in range(_Llot, len(_Abuf)):
    _Abuf[_ix] = _t0t[_ix - _Llot] if (_ix - _Llot) < len(_t0t) else 0
    _Bbuf[_ix] = _t1t[_ix - _Llot] if (_ix - _Llot) < len(_t1t) else 0
_ncht = (_Llot + _kt - 1) // _kt
for _ci in range(_ncht - 1, -1, -1):
    _ss = _ci * _kt; _clen = min(_kt, _Llot - _ss)
    assert _clen > 0 and (_kt + _clen - 1) <= 4 * _Mt
    _ac, _bc = _Abuf[_ss:_ss + _clen], _Bbuf[_ss:_ss + _clen]
    for _ix in range(_ss, _ss + _clen): _Abuf[_ix] = 0; _Bbuf[_ix] = 0
    _p0c = _padd_h(_pmul_h(_Rot[0][0], _ac), _pmul_h(_Rot[0][1], _bc))
    _p1c = _padd_h(_pmul_h(_Rot[1][0], _ac), _pmul_h(_Rot[1][1], _bc))
    for _off, _val in enumerate(_p0c):
        if _ss + _off < len(_Abuf): _Abuf[_ss + _off] = (_Abuf[_ss + _off] + _val) % P
        else: assert _val == 0
    for _off, _val in enumerate(_p1c):
        if _ss + _off < len(_Bbuf): _Bbuf[_ss + _off] = (_Bbuf[_ss + _off] + _val) % P
        else: assert _val == 0
assert _ptrim_h(_Abuf) == _r0ref and _ptrim_h(_Bbuf) == _r1ref
assert ROW_B == 287_617_648_941_378_262 and C_STEP1 == 252_288_385_860_623_982 and C_STEP1_NOM1 == 255_282_688_169_673_522
assert ROW_C == 24_033_683_961_326_105_748 and ROW_D == 13_033_006_080_771_953_580
assert ROW_D_CNT1_K7 == 13_477_715_309_133_413_196 and ROW_D_CNT1_K6 == 13_944_849_288_695_035_388
assert N_MAX == 37_354_427_691_040_440_926 and N_MAX_NOM1 == 37_357_421_993_349_490_466
assert best_1d_c2n(1 << 11, 1, False, True)[0] > best_1d_c2n(1 << 11, 1, True, True)[0]

print(f"CLAIM_SYNC_OK={_claim_file.name} N_MAX={N_MAX:,} N_MAX_NOM1={N_MAX_NOM1:,} C_STEP1={C_STEP1:,} C_STEP1_NOM1={C_STEP1_NOM1:,}")
print(f"EXACT_MGN={_exact_mgn:.10f} T_MGN={Decimal(T_CLAIM)-t_raw:.7f} M_MGN={Decimal(M_CLAIM)-m_raw:.7f} NOM1_MGN_NORM={t_nom1 + m_raw - 20 + _exact_mgn:.5f}")
print(f"OUT_PK={OUT_PK:,} ({100*OUT_PK/POOL_CAP:.4f}%) OUT_PK_W0={OUT_PK_W0:,} ({100*OUT_PK_W0/POOL_CAP:.4f}%) OUT_PK_W1={OUT_PK_W1:,} ({100*OUT_PK_W1/POOL_CAP:.4f}%)")
print(f"UNSTREAMED={OUT_PK_UNSTREAMED:,} ({100*OUT_PK_UNSTREAMED/POOL_CAP:.4f}%) LO_PIN={OUT_PK_LO_PIN:,} ({100*OUT_PK_LO_PIN/POOL_CAP:.4f}%)")
print(f"N_WIN={n_win} N_CH={N_CH_D} MIN_OUTER_HR={MIN_OUTER_HR} MIN_OUTER_J={MIN_OUTER_J} UNWRAP_HITS={_unwrap_hits} DMQR_MET={_dmqr_met}")
print(f"MOLLER3_T1_R={(_op_rt1.tot()+8*_Mm_r)/_Mm_r:.3f}<={T1_LIN_R} UW_R=({_op_uw_r.ld},{_op_uw_r.mul},{_op_uw_r.add},{_op_uw_r.st},{_op_uw_r.tot()}) T2_R={(_op_rt2.tot()+8*_Mm_r)/_Mm_r:.3f}<={T2_LIN_R} OUT_R={(_op_ro3.tot()+_op_rov.tot())/_Mm_r:.3f}<={OUT_LIN_R}")
print(f"MOLLER3_H={_h_met} RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f}<={RO_FOLD_2R} TOP_R={_op_t2r.tot()/_Mm_r:.3f}<={OUT_2ROW_TOP_R} TOP_H={_t2h_met}")
print(f"RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f},{_op_rf4h.tot()/_Mh_lin:.3f})<={RO_FOLD_4R} OUT_4R_R={_op_o4r.tot()/_Mm_r:.3f}<={OUT_LIN_4R_R} OUT_4R_H={_o4h_met}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} K3_43_257_B={K3_43_257_WORDS*32} SUB_PK_M1R2={SUB_PK_M1R2} CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"CODE_REGS=({_code_regs_shared:,},{_code_regs_inlined:,})/{CODE_REGS:,} (j0_zu={32*_j0_zu_words:,}, fermat_p2={32*_fermat_inv_w:,})")
print(f"M_INFO_VALS={ {j: M_info[j] for j in range(34, 47)} }")
print(f"NODE_D_42_46={ {j: node_D[j] for j in range(42, 47)} }")
print(f"NODE_D_33_41={ {j: node_D[j] for j in range(33, 42)} }")
print(f"C_BREAKDOWN=({C_GRAEFFE},{C_STEP1},{C_LOOP},{C_EXIT}) INNER=({INNER_F_TOT},{INNER_H_TOT}) EXT=({EXT_SQ},{EXT_GR}) GEO_XCO=({GEO_EXT},{X_CONV})")
print(f"CNT1_EXACT_K7=(raw={t_cnt1_k7 + m_raw - 20:.5f}, mgn={t_cnt1_k7 + m_raw - 20 + _exact_mgn:.5f}) CNT1_EXACT_K6=(raw={t_cnt1_k6 + m_raw - 20:.5f}, mgn={t_cnt1_k6 + m_raw - 20 + _exact_mgn:.5f})")
print(f"ALL R11 r=15 CHECKS PASSED!")

```
