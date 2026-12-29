# Ordinary Collision Bound for Orchard Poseidon `r = 18` (`poseidon-orchard-r18-prefix-v1`) -- Revision R14 (Wave-11b Hardening)

**Target:** `poseidon-orchard-r18-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 18` partial rounds `4..21`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(18) = 216 + 21 * 18 = 594`), projected by `hashsmash-orchard-tm-v1`.
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 63.04967` (`N_MAX = 5,667,251,586,107,039,649,001` primitive operations; raw `log2(N_MAX / 594) = 63.0488201`, `+0.0008499` bits upward margin)
- `memory_log2_bytes = 61.72715` (`FOOTPRINT = 3,814,768,236,954,648,576` bytes; raw `log2(FOOTPRINT) = 61.7263011`, `+0.0008489` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `63.04967 + max(0, 61.72715 - 20) = 104.77682` (**`+0.00000` bits** vs superseded live `R13` `31cc872f` / `efb915b0` and live `R12` `65f12fc5`, `-0.01363` bits vs prior `B-1`-clean live `R6b` `250a33e1` `104.79045`, `-0.02242` bits vs live `R8` `fac5b42d` `104.79924`, `-0.06511` bits vs top rival `0f4ccef0` `104.84193`).

**Revision R14 Summary (Wave-11b Hardening Closure on R13 `31cc872f` / `efb915b0`, `0.00000 b` Score Delta):**
1. **`H-ONE` / `H-NORMAL` finite-width context framing & `Nulltarnig` omission:** `experiments/exp_r18_probe.py` omits out-of-scope calibration keys (`deg16_qr_*` for `t_idx >= 64`, `deg64_*` for `t_idx >= 32`, `hgcd_min_bw` for `t_idx != 0`) instead of emitting `0` (never emitting JSON `null`, which `runner.py:369` rejects). `claim.json` includes `experiment:r18-symmetric-pair-lowbyte-probe` in `H-ONE` and `H-NORMAL` `evidence_ids` as replay-bound finite-width context and honestly discloses exact trial counts and SEs (`n = 64` deg-16, `n = 32` deg-64, and `1 - (255/256)^128 = 0.394063` 8-bit mask parity smoke test).
2. **`M-1` (`SLAB_D` table itemization):** Explicitly itemizes the `j = 48` `W_{2^31}^{k_r}` half-table (`2^30 * 32 = 34,359,738,368` B, with `W_{2^31}^{2^30} = -1` asserted) AND the `3 * 43 * 257` `F_{p^2}` table (`33,153` elements = `2,121,792` B) inside `tbl_bytes` (`SLAB_USED = 55,164,015,268,064` B = `78.3928%` of `SLAB_D = 2^46`, `FOOTPRINT` unchanged).
3. **`m-1` (`TwoEndedArena` 1D `M1r2_t = 4*BM`):** Pushes/pops `M1r2_t = 4*BM` strictly LIFO on `hi` for all `j <= 48` (`t1_live <= 25*BM <= 30*BM`, `D_PEAK = 3,745,758,444,049,661,952` B = `98.1928%` of `POOL_CAP`, unchanged).
4. **`MAJOR-A` (`Bodelizahl` derived `nd[7]` receipt + `330`w Fermat `P - 2` in `CODE_REGS`):** Derives `nd[7] = 196,608` (`4.2131%` of `ROW_D`, `1.6155%` of `N_MAX`) via exact worst-case `_b7_wc = 98,208` (`2.002x` headroom), executed `_OpC`-metered `_meter_base_euclid_j7` sweep (`n_in in {64, 100, 120, 126, 127, 128} x 6`, using conservative `381` MULs for `inv_mod`), and 10-ops/coeff 4-entry `Rm` envelope `_b7_env10 = 174,468` (`1.127x` headroom). Itemizes straight-line Fermat `P - 2` (`330` words = `10,560` B) in `CODE_REGS` (`1,398,496` B = `66.69%` shared; `1,861,536` B = `88.76%` `2x`-inlined).
5. **`R13` Opus `MAJOR-1` (`Abbruchgspangst`) + `MINOR-1..5` (keeping `R13` `qr1_ntt` proof intact):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live executable `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards (base-loop, base-exit, pre-CRT3 recursive after `R1` and `R2`, post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, post-midQ), direct unit tests for all 4 guard classes + `Schwelleschluepfer` (`j = 8, M = 64, deg(q_cross) = 2`), quantified `Schlupfzahli` walk (`59/80` outer windows at `1` coeff headroom, `0` aliasing), non-vacuous `depth == j_root - j_lvl` schedule check (`MINOR-2`), removal of vacuous `Mr <= M_info[j_lvl][0]` assert (`MINOR-3`), and symbolic `max_nin_at[j] <= 2^j <= 4*M_j` induction from `j = 52` down to `j = 8` (`j = 7` leaf `<= 128`). `MINOR-4`: `NODE_OH_J8` is N/A in `r = 18` (`j = 8` `M = 64`: `52*64 + 344 = 3,672 <= 4,096`, `+424` ops headroom in lump alone).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 18)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..21` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). Digest is the canonical 32-byte little-endian encoding of final coordinate 0. An ordinary collision requires distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is bijective on `F_p` with inverse `x -> x^{d_5}`, `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0`, `(p - 1) mod 2^33 == 2^32 != 0`). No pure `F_p` transform uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Because `(p - 1) mod 7 == 4` and `(p + 1) mod 7 == 6`, `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Appendix A Check #4b).
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` up to length `2^33 * 3 * 43 * 257` (`j <= 48`), seamlessly extended into `j = 49..52` via pure `F_p` 2D transforms `M = 2^30 * B` (`4 * 2^30 = 2^32 | (p - 1)` and `2 * B | (p - 1)`).
   - Normalization denominator: `C(18) = 216 + 21 * 18 = 594` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `C_0 = (2^65 + c_{0,2})^5 in F_p`. After round-0 MDS multiplication and round-1 constant addition, round-1 S-box inputs are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The nonzero `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` fixes `(U_0, V_0)` with `L_1 = L_2 = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` gives `L_0 = kappa_0`, `L_1 = delta_1 tau`, `L_2 = delta_2 tau`. Substituting `W = tau^5` makes the post-round-1 MDS state strictly affine in `W`, and `mu: F_p -> [0, p)^2` is injective.

The remaining permutation has `2` full rounds (`2, 3`), `r = 18` partial rounds (`4..21`), and `4` full rounds (`60..63`), totaling `24` S-box layers. Thus `F(W)` has degree at most `D = 5^24 = 59,604,644,775,390,625`. Direct highest-power propagation from `verifier/poseidon.py` constants (Appendix A Check #7 and `experiments/exp_r18_probe.py`) confirms:
`f_D_r18 = 0x25c9aa58a3ad0038c573a084c0d6c6fb4fd57348bd1aeed83e5f0777ac1ffc80 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` (up to `64` 255-bit rejection draws in Stage A),
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 29,802,322,387,695,312`.
Leading coefficient at `t^m` is `f_D_r18 != 0` (independent of `c`). Setting `g_tilde_c(t) = f_D_r18^-1 * g_c(t)`, any nonzero quadratic-residue root `S = s^2 in F_p*` yields `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`. Since `p - 1 = 2^32 * Q_odd` (`223` bits, popcount `46`, `128` consecutive zero bits immediately after bit `222`), `31` Graeffe squarings yield monic `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field + `131` integer registers, `12,384` B inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(18) = 594`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, branch, uniform random draw. No unit-cost inversion or exponentiation (`x^5` = `3` MULs, batch inversion via Montgomery's trick, offline tiny-scalar cap `<= 1,000,000` ops summed inside `N_MAX`).
- **Register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`).
  - **Per-slice pointer advance (`loop_ctrl(+cnt)`), derived via `_meter_slice_loop` in Appendix A:**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `1,413` at `1,024`, `361` at `257`, `13` at `2`, `9` at `1`).
  - **Per-slice `k = 7` extra overhead, derived via `_meter_slice_loop(cnt, True)`:** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) for `2` ptr-step + `2` twiddle-bank/spill-select ops whenever `k == 7`.
  - `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident (`2 * 128 + 127 + 1 = 384 > 256` field regs) is asserted forbidden.
- **Power-of-2 DP & resident-twiddle credit formulas (used in `r3p2_c` / `best_1d_c2n` / `best_2d_c2n` / `best_2d_3row`):**
  - `honest_perword(a, cnt, kmax)` minimizes `pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax)` over `k in 1..min(a, kmax)`, where `pass_perword(k, a, cnt) = col_pass_ops(k, max(1, 2^(a-k)), cnt) / (max(1, 2^(a-k)) * 2^k * cnt)`.
  - `top_opt(rem, a, cnt, kmax)` does the same for the top `rem = a - 6` radix-2 levels above the `r3-ob64` base (`a >= 6`).
  - `pow2_c(a, zu, cnt, kmax) = 1.5*a + max(2.2 * ceil(a / 7), honest_perword(a, cnt, kmax) - 1.5*a) - tw_disc - (1 if zu and a >= 1 else 0)`, where `kbot = max(_dp_splits(a, cnt, kmax)[1])` is the exact optimal bottom-pass radix (`k = 6` vs `k = 7`, e.g., `a = 30, cnt = 1024 -> (6, 6, 6, 6, 6)` selects `kbot = 6` [`ob64`], while `a = 32, cnt = 1024 -> (6, 6, 6, 7, 7)` selects `kbot = 7` [`ob128`]) and `tw_disc = 0` when `cnt == 1` (zero un-modeled discount in `C_STEP1` `cnt = 1` or Stage D `cnt = 1` 1D real calls) and `(2^kbot - 1) / 2^kbot` when `cnt >= 2`.
  - **Derivation of `j = 0` trivial-twiddle specialization & disjoint `zu` layer-0 pruning (Appendix A Check #2):** Inside any radix-`2^k` butterfly block, each group has one butterfly (`j = 0`) with twiddle `w^0 = 1` requiring zero multiply (`1 + 2 + ... + 2^(k-1) = 2^k - 1` trivial muls per `2^k` words). Executed `_OpC`-metered kernels for all `k = 1..7` verify exact equivalence and savings (`ob64`: `704 -> 641`, saving `63` ops = `63/64` ops/word; `ob128`: `1,600 -> 1,473`, saving `127` ops = `127/128` ops/word). For zero-padded inner transforms (`zu = True`, `[x_0..x_{B-1}, 0..0]`), DIF layer 0 drops `2^k` adds/subs disjointly from the `2^k - 1` trivial muls (`ob128`: `1,600 -> 1,473 -> 1,345`, total saving `2 * 2^k - 1` ops = `1 + (2^k - 1)/2^k` ops/word). Exhaustive DP-split verification across `a = 1..32`, `cnt in {1, 2, 128, 256, 257, 1024}`, and `kmax in {6, 7}` confirms zero violations against both single-pass `kbot` and multi-pass `sum_i (2^{k_i} - 1)/2^{k_i}`.
- **Metered `ODD_C` standard (R10 hardened, zero bare flat `ctrl = 64`):** `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`. All fixed-size `dif128`/`dit128` and `GT 3x7` butterfly bodies are emitted as branch-free straight-line basic blocks (matching `ob128` at `1,600` ops and `r3-ob64` at `2,467` ops), explicitly bounded inside `CODE_REGS = 2^21` B at `32` B/instruction (`1,398,496 B = 66.69%` shared subroutine incl. the 4 straight-line `j = 0`/`zu` kernels and `330`-word Fermat `P - 2`, `1,861,536 B = 88.76%` even `2x`-inlined; asserted in Appendix A). In addition, every flat `op.ctrl += 64` allowance from R9 is replaced by the derived `_meter_slice_loop` count: `_meter_slice_loop(128) = 181` ops on `_rader257_fwd_m`, `_rader257_inv_m`, `_op_c2`, and `_op_u2` (real `Rader-257`: `7,414` fwd / `7,418` inv `<= 8,481 = 257 * 33.0`; full 514-word glue-metered `F_{p^2}` `Rader-257`: `16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0`, `+1.67%` / `+2.41%` headroom), and `_meter_slice_loop(43) = 72` ops on `_op43f` and `_op43i` (`1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0`; even `+22` extra negs stays at `1,099 / 1,126 <= 1,161`). Raising `ODD_C[257]` from `32.0` to `33.0` costs `+0.00193` bits total while eliminating the undocumented flat allowance completely. The `+ Fraction(2)` ops/word term is retained strictly as an extra Hermitian/alignment cushion.

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` or streamed `Q` / `n2` / `B`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `GT 9/12` Pass 0 (`k_io = 2`, `Q = 12`, `m = 9`, `max_u = 5`) | `12` | `3 + 2` | `8 + 1 + 10` | **`36`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (strict 2-pass `DIF128` + `DIT128`, `W_128` res.) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r18` (`141` literal loads/call billed) | `15` | `0` (or `141` res.) | `0` | **`15` (`156`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

---

## 4. Stage B: `353`-Op + `141`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`140 ADD + 213 MUL = 353` Arithmetic + `141` Literal Loads)

Using sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation across `r = 18` partial rounds (`4..21`), we reduce the 24-S-box-layer bypass line to exact **`140 ADD + 213 MUL = 353` canonical `F_p` arithmetic ops plus `F-COST-LOADS(18) = 5 * 18 + 51 = 141` nontrivial constant-literal loads** (`133` distinct, zero `0`/`1` literals; `OUTSCALE = 0x8173ea4d95c6bbc95679fd1b6e438b367c331d56ab36cd4c8f35d3ee5b15775` folded into Stage B/F scaling). Every call bills all `141` literal loads, verified `200/200` bit-exact against real `verifier/poseidon.py:digest(..., 18)` in Appendix A Check #7. Constants pin SHA-256: `fb5f880d86bb430801a4c776676755a80d3ed7123fb8a49d23103fdd87f6b515`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`:
`K = ceil((m + 1) / h) = 2,312,965`, `n1 = K * h = (2K) * h' = 29,802,327,095,377,920` (`pad = 1.00000016`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r18)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (353 + 141 + 29) + 8 = 1,054` ops/pt, plus one `EXT_GR` extension and `2 * n1` margin:
`ROW_B = 1,054 * n1 + EXT_GR + 2 * n1 = 40,479,347,136,302,107,958` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `GT 9/12` Outer `V^H D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, `7 * n1 + EXT_GR + 10^15` per step, plus interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^52`):** Computes `h_k` for `k = 10..52` (`cnt = 1` sequential 1D for `k <= 42` with zero `pow2_c` trivial-twiddle discount when `cnt = 1`, zero-truncation 2D for `k >= 43`), `q_0` and `M_1^*` (`2^18 + 1` chunks of length `2^35`), `q = floor(Y^{2^52} M_1^* / g^(31))` (`2 * fq + iq`), `EXT_SQ`, `9 * n1` folded setup, and `R_0: O1 -> O2` (`EXT_SQ`). Peak pool `3 * B_N1 < 4 * B_N1 = POOL_CAP` (`4 * 32 * 2^52 = 576.46 PB <= 2 * B_N1 = 1,907.35 PB`).
3. **170 Value-Domain Montgomery Squaring Steps + Exit:** `125` bit-0 steps (`13 * n1`) and `45` bit-1 steps (`15 * n1`), `+3 * n1` in `C_STEP1`, `+1 * n1` in `C_EXIT` (`11 * n1`).

### 5.1 Revision R9 Kernel Upgrade: Good-Thomas `3 x 2^21` / `3 x 2^22` `9/12` Outer `V^H D V` FFT

Inner transforms keep `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` regs) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`):
- `INNER_F_TOT = 1,787,924,289,558,259,512` ops.
- `INNER_H_TOT = 1,742,615,752,131,956,336` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 4,625,929`, `4K - 1 = 9,251,859`), R9/R10 replaces R8's `GT 142/192` (`k_io = 6`, `tw_spill = 40 * unit`) with **`GT 9/12` (`k_io = 2`, `Lx = 3 * 2^21 = 6,291,456` / `3 * 2^22 = 12,582,912`, `M_act = 4,718,592` / `9,437,184`, `unit = 524,288` / `1,048,576`, `VCNT = 12,288`, `splits = (6, 6)` / `(6, 7)`)**:
- **Zero twiddle spilling in Pass 0 (`36 <= 256` field regs, `220` spare!):** Full production sparsity audits over ALL `n2 = 2,097,152` (`geo_ext`) and `4,194,304` (`x_conv`) triples on both `[0, K_in)` and `[K_in - 1, 2 * K_in - 1)` confirm `n_zero == 0`, `n_two = 215,813` / `431,626`, `n_one = 1,881,339` / `3,762,678`, `min_u = 4`, `max_u = 5`. Holding all `5` `(w_i, step_i)` pairs in registers takes `12 + 3 + 2 + 1 + 10 + 8 = 36 <= 256` regs, cutting `3 * k_io / 2` from `9.0` to `3.0` (`-0.03316 b` on Stage C alone vs R8-honest!). `io_setup` explicitly charges `+4 * max_u = 20` ops/unit.
- **Metered sparse `r3`:** All 6 nonzero `(b0, b1, b2)` patterns metered via `_OpC`; charges `r3_f = 6 * n_two + 2 * n_one`, `r3_t = 6 * n_two + 4 * n_one`.
- **Exact `3 x 3` decoupled Vandermonde `D_br`:** Dropping `3` cosets `k mod 12 in {9, 10, 11}` decouples into `unit` independent `3 x 3` systems with a single matrix `V_{i,q} = w_12^{(9+i)(9+q)}` (`288` B, inverted online once inside `ROW_SETUP_ONLINE = 10^13`), verified bit-exact end-to-end over real Pallas `F_p` at `Lx = 192` (`unit = 16`, `72` Toeplitz outputs) and `Lx = 1,536` (`unit = 128`, exact `ob128m` width, `384` dropped bins `== 0`) in Appendix A Check #5.

Exact Stage C totals:
- `GEO_EXT = 5,337,970,829,393,811,502` (`M_act = 4,718,592`, `fp0 = 42,713,630`, `tp0 = 44,070,681`)
- `X_CONV = 5,522,858,219,319,111,766` (`M_act = 9,437,184`, `fp0 = 85,427,260`, `tp0 = 88,141,362`)
- `EXT_SQ = 8,913,819,408,510,330,526`, `EXT_GR = 9,008,089,723,583,024,438`
- `C_GRAEFFE = 292,874,781,529,722,837,232`
- `C_STEP1 = 38,121,840,815,475,254,283` (zero `cnt = 1` discount + optimal `kbot = max(_sp)` in `pow2_c`)
- `C_LOOP = 3,099,243,951,212,881,594,840` (`N_BIT0 = 125`, `N_BIT1 = 45`)
- `C_EXIT = 23,493,435,244,463,629,674`
- **Total `ROW_C` = `3,453,734,008,802,543,316,029`** ops.

---

## 6. Stage D: `moller3+2row_top+4out` (Moller Pure-Matrix HGCD + Exact `O(1)` 3-Coeff CRT3 Unwrap + Outer `2row_top` & 4-Row CRT), Zero-Drop `J_MAX = 52`

Stage D uses **Moller pure-matrix HGCD (`_hgcd3_moller`, passing `M_j = M_info[j][0]` directly with zero `_pick_Mr_m` `bit_length()` doubling, returning `Ro` only -- omitting `Apply 2` legitimately)** with zero-drop 3-row `(X^M - 1, X^M + 1, X^M - i)` internally inside `nd[j]` across ALL levels `j = 8..52` (`DR_full = DR_out = (53, 53)`) and hardened `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`. Inside `nd[j]`, `Apply 1` computes `R1 * (a, b)` directly via a `4M -> M` 3-row fold (`_fold4to3_lin`: `30*M`, zero `add_r`, plus explicit `+4`-op wrap-fold of `a[4M]` into `a[0]` on all 3 rows since `X^{4M} = gamma^4 = 1` for `gamma in {1, -1, i}` when `n_in = 2^j = 4*M_j` at depth `d >= 2`) under normal quotients (`H-NORMAL`): across all depths `d = 0..44` and all `j = 8..52` (proved symbolically and tested empirically at `d = 0, 1, 2, 3` for `j = 8, 9, 10`), `len(a) <= 4*M + 1`, `deg(r0_ex) <= 3*M + 1`, `deg(r1_ex) <= 3*M`, `deg(R1q) <= M`, and `deg(Ro) <= 2*M - 1 < 2*M`. While non-power-of-2 levels `j = 34..48` have `>= 50.3M` slack above `3*2^(j-2) + 1`, zero-slack power-of-2 levels `j = 8..33` and `j = 49..52` hit `deg(r0_ex) = 3*M + 1` (2 coeffs past `3*M - 1`) and `deg(r1_ex) = 3*M` (1 coeff past `3*M - 1`). Because `p(X) = sum_{t=0}^{3M+1} p_t X^t` reduces modulo `P_3(X) = (X^{2M} - 1)(X^M - i) = X^{3M} - i X^{2M} - X^M + i` to `y[t] = p_t - i * p_{3M+t}` for `t in {0, 1}`, all three overflow coefficients (`c0_0 = r0[3M]`, `c0_1 = r0[3M+1]`, `c1_0 = r1[3M]`) are recovered in **exact `O(1)` (`_crt3_unwrap3_op`: `65` ops worst-case incl. every `ld/st/add/sub/mul/ctrl`)** via `p_{3M+t} = i * (y[t] - p_t)` from constant/linear terms `(p0_0, p0_1, p1_0)` and unwrapped cleanly (keeping `(c0_0, c0_1, c1_0)` in 3 field registers across `divmod`, zero arena bloat, and eliminating `R12`'s `O(M)` `c_{3M}` scan). For `deg-1` `divmod(3M+1, 3M)` + `Q * R1` (`M-1`), Check #4e explicitly `_OpC`-meters fused 1-pass `_divmod_deg1_op` (`24*M + 340` ops incl. `_pow_ops(P - 2)`) plus in-place NTT-domain `Q * R1` on `M1r0, M1r1` (using running `wt *= w_step` in 1 register, zero flat table, zero re-NTT needed, automatically wrapping `R1q[M]` mod `X^M - 1` and `X^M + 1`): 1D Real `52*M + 344 <= 64*M`, 1D Herm 4-mul `65*M + 345 <= 63.26*M + 23.99*M (T2_LIN_H slack) = 87.25*M` (specified 4-mul for `+22.25*M` slack; even 3-mul `71*M + 345 <= 71.25*M`), and `2D_fp` `80*M + 344 <= 64*M + 20*M (T2_LIN_2D slack) = 84*M`, verified across ALL `j = 8..52` with zero score hit! In the outer loop, each window first applies **`2row_top`** (`Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)`, reusing `out_M_ntt` rows `0, 1`; under `H-NORMAL`, `deg(r0) = deg(r1) + 1 <= (da_top - k) + 1 <= k + 1 <= 2*M - 1 < 2*M` is strictly aliasing-free whenever `k <= 2*M - 2` -- **H-NORMAL crossing-quotient caveat:** if an abnormal `deg(q_last) = 2` occurred on the last step, `deg(r0_end) = k + 2 = 2*M` would wrap modulo `X^{2M} - 1`, so correctness relies on `nd[j]` firing checked `ABORT` on `deg(q) > 1` before returning `Ro`, and terminal collision checking in `ROW_G` catches any residual mismatch inside `delta_norm` -- plus `FOLD_EX = 2*M`), and then processes all lower chunks `ci = n_ch - 1 .. 0` **top-down** using **4-row CRT `X^M - {1, -1, i, -i}` (`cap = 4*M`, min headroom `+5`)** so unconsumed lower chunks are never clobbered (and the `4*M - k = 2*M + 2 <= 4*M` overlap fits inside `out_acc = 8*BM_T`, verified by a genuinely **in-place** single-shared-buffer 3-chunk `j = 8` test in Check #8 where top-down passes and reversed bottom-up FAILS):
- **`j = 8..32`:** Purely real 1D `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**).
- **`j = 33`:** Purely real 1D `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the `W_{2^33}` split).
- **`j = 34..41`:** Hermitian 1D `M_j = 257 * 2^(j-10)` (`Q = 257`, streamed `k <= 7` in `256` regs). At `j = 41`, `W_{2^33}` even/odd real split charges `c2 = 2 * _c_row_pure(M_41 // 2) + 9 * M_41 = 54,721,927,192,706` (`c0 = 50,593,683,214,401`, `c1 = 51,145,586,511,937`).
- **`j = 42..48`:** Hermitian 1D `M_j = 3 * 43 * 257 * 2^(j-17)` (`Q = 43 * 257`, streamed `k <= 7` in `256` regs). At `j = 48` (`M_48 = 71,195,525,382,144`), `W_{2^33}` even/odd real split charges `c2 = 2 * _c_row_pure(M_48 // 2) + 9 * M_48 = 9,385,638,052,727,232` (`c0 = 8,853,115,907,418,950`, `c1 = 8,924,311,432,801,094`).
- **`j = 49..52` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i, -i}`):** Selects `n2 = 2^30 = 1,073,741,824` (`4 * n2 = 2^32 | (p - 1)`) and `B = 2^(j-32)` (`B = 2^17..2^20`, `2 * B | (p - 1)`), giving `M_49 = 2^47 .. M_52 = 2^50`. Row 1 (`gamma = -1`), Row 2 (`gamma = i`), and outer Row 3 (`gamma = -i`, `g0 = w_{4n}^3`) explicitly pay `+M` outer twist (`g0^s`) on forward and `+M` untwist (`g0^-s`) on inverse (`f3 = f2`, `i3 = i2`); at `j = 41` and `j = 48` (1D `W_{2^33}` split), Row 3 uses `alpha_3 = (0, C41)^3` / `(0, C48)^3` with `alpha_3^M = -I4_32` and `alpha_3^p = -alpha_3`, asserted in Check #4c so `c3 == c2`. Inner length-`2B` cyclic FFT is zero-padded (`zu = True`, streamed in `1,024`-row `r`-tiles in `SLAB_D` `tile_2d = 549.76 GB = 0.78%` of `SLAB_D`), and inner fold `cc[t] + y_r * cc[t + B]` bills its `2 * M` (`add + mul`) inside `ii` and its remaining `3 * M` (`2 ld + 1 st`) inside Check #4e. Verified bit-exact over real Pallas `F_p` at toy sizes `(8, 4), (4, 8), (6, 6)` for all four `gamma in {1, -1, i, -i}` in Appendix A Check #4d; deployed sizes `(2^30, 2^17..2^20)` receive exact divisibility checks (scheduling and `SLAB_D` tiling unexecuted, consistent with `H-BATCH-2`). Because `B` doubles at every `j = 49..52`, `ok = False` is strictly asserted and full `m1_r1 = 4 * (f0 + f1 + f2)` and `m2_r2 = 4 * (f0 + f1)` are charged!
- **All 16 Stage D linear budgets `_OpC`-metered (Appendix A Check #4e; mutating any single constant to `1` fails Appendix A):**
  - `Ro` 4-row fold (`4` entries of length `<= 2*M - 2`, both 1D and `2D_fp` metered with real `_OpC`, zero dummy counters): `44.03*M <= RO_FOLD4_COEF = 72*M` (`+27.97*M` slack).
  - 1D Real (`j = 8..32`): `moller3+unwrap3 t1 = 108.19*M <= T1_LIN_R = 116*M` (`fold4to3 = 30*M`, `a[4M]` fold `+4`, `matvec`, `CRT3`, `il_r = 8*M`, `unwrap3 = 65`), `t2 = 80.00*M <= T2_LIN_R = 84*M` (plus `divmod+qr1_ntt = 52*M + 344 <= 64*M`), 3-row ref `out3 = 110.03*M <= OUT_LIN_R = 120*M`, 4-row outer `out4 = 144.06*M <= OUT_LIN_4R_R = 152*M`, **`2row_top = 60.00*M <= TOP_LIN_R = 64*M`** (`+ FOLD_EX = 2*M`).
  - 1D Herm. (`j = 33..48`, `M = 86 = 2*43`, `43` full complex slots, `4m` / `3m` Karatsuba): `moller3+unwrap3 t1 = 136.83 / 148.83*M <= T1_LIN_H = 158*M`, `t2 = 120.01 / 136.01*M <= T2_LIN_H = 144*M` (plus `divmod+qr1_herm`: 4-mul `65*M + 345 <= 63.26*M + 23.99*M = 87.25*M`, 3-mul `71*M + 345 <= 71.25*M`), 3-row ref `out3 = 140.02 / 152.02*M <= OUT_LIN_H = 162*M`, 4-row outer `out4 = 184.03 / 200.03*M <= OUT_LIN_4R_H = 212*M`, **`2row_top = 80.01 / 88.01*M <= TOP_LIN_H = 92*M`** (`+ FOLD_EX = 2*M`).
  - `2D_fp` (`j = 49..52`, deducting only `2*M` `add+mul` per poly/row already billed inside `ii` while charging the remaining `3*M` `ld+st`): `moller3+unwrap3 t1 = 160.19*M <= T1_LIN_2D = 168*M` (`fold4to3 = 30*M`, `a[4M]` fold `+4`, `matvec`, `CRT3`, `yr1_ldst = 18*M`, `unwrap3 = 65`), `t2 = 144.00*M <= T2_LIN_2D = 164*M` (plus `divmod+qr1_2d = 80*M + 344 <= 64*M + 20*M = 84*M`), 3-row ref `out3 = 170.03*M <= OUT_LIN_2D = 184*M`, 4-row outer `out4 = 224.06*M <= OUT_LIN_4R_2D = 232*M`, **`2row_top = 100.00*M <= TOP_LIN_2D = 104*M`** (`+ FOLD_EX = 2*M`).
- **Full outer-loop 4-row `M` caching (`32 * BM_T`, `out_M_coeff = 8 * BM_T` strictly on `hi`):** Pushes `out_M_ntt` (`32 * BM_T` = 4 rows x 4 polys x `2 * BM_T`) on `lo` and `out_M_coeff` (`8 * BM_T` = 4 entries x `2 * M_T`) strictly on **`hi`**, freeing `out_M_coeff` immediately after the forward NTT before pushing `out_acc` (`8 * BM_T`), `out_in` (`4 * BM_T`), and `out_row` (`4 * BM_T`) on `hi`. Peaks at `2 * B_N1 + 48 * BM_T = 3,636,731,191,014,457,344` B (**`95.3347%`** of `POOL_CAP`). Pinning `out_M_coeff = 8 * BM_T` on `lo` underneath `out_M_ntt + out_acc + out_in + out_row` strictly OOMs at `3,924,961,567,166,169,088` B (`102.8905%` of `POOL_CAP`, asserted in Appendix A).
- **Stage D `Rader-257` & `Rader-43` (Appendix A Checks #4, #4b, #4c):** `Rader-257` strict 2-pass real metered w/ derived `_meter_slice_loop(128) = 181` at `7,414` / `7,418` (`<= 8,481 = 257 * 33.0`), `F_{p^2}` composition incl. full 514-word glue traffic and `_meter_slice_loop(128)` metered at `16,678` / `16,553` (`<= 16,962 = 514 * 33.0`); `Rader-43` metered w/ derived `_meter_slice_loop(43) = 72` at `1,077` / `1,104` (`<= 1,161 = 43 * 27.0`; `+22` extra negs `1,099 / 1,126 <= 1,161`); `o2_combine`/`uncombine` at `3,464 / 3,467 <= 7 * 514 = 3,598` for `k_43 = 0` (`256`-word `z_pows`) and **`3,722 / 3,725` (`+258` ops, `full_z = True`, `514`-word `z_pows[k_43, k_257]`) plus `514`-op (`1.0*M`) `G0_48` twist = `4,236 / 4,239 <= 9 * 514 = 4,626` (plus actual `k_43 = 7` `F_{p^2}` `1,028`-word slice bit-exact roundtrip with fused running-scalar `G0_48` twist at `8,228 / 8,229 <= 9 * 1,028 = 9,252`, `8.004 / 8.005 <= 9.0` ops/word, and itemized `W_{2^31}^{k_r}` half-table `2^30 * 32 = 34,359,738,368` B [`W_{2^31}^{2^30} = -1`, full `2^31` `68.72 GB <= 412.32 GB`] plus `3 * 43 * 257` `F_{p^2}` table `33,153` elements = `2,121,792` B inside `SLAB_D` `tbl_bytes`)** inside `c2 = 2 * _c_row_pure(M // 2) + 7 * M + 2 * M` for `j = 48` `k_43 != 0`.
- **Stage D Outer Loop & `H-BATCH-2` / `M-1` Sensitivity:** Runs `80` `moller3+2row_top+4out` windows (`170` lower chunks, top-down overwrite-safe, every chunk checked `(k + ch_len - 1) <= 4*M`, min headroom `+5`) down to `rem_deg = 240 <= 256` plus `64 * m`, giving **`ROW_D = 2,173,038,110,168,193,221,552`** ops. Exact total margin `ex = (63.04967 - 63.0488201) + (61.72715 - 61.7263011) = +0.0016988` b:
  - **Case (i) (`cnt = 1, k <= 7`, resident 256 regs):** `ROW_D_CNT1_K7 = 2,228,626,690,516,549,513,512` (raw `norm = 104.78920`, margined **`104.79090`**, `+0.00045` b vs prior live `R6b` `250a33e1` `104.79045`, **`-0.05103` b** strictly below rival `0f4ccef0` `104.84193`).
  - **Case (ii) (`cnt = 1, k <= 6`, `ob64` only):** `ROW_D_CNT1_K6 = 2,298,143,264,641,862,618,232` (raw `norm = 104.80662`, margined **`104.80832`**, `+0.01787` b vs prior live `R6b` `250a33e1` `104.79045`, **`-0.03361` b** strictly below rival `0f4ccef0` `104.84193`).
  - **Dropping `j = 0` trivial-twiddle credit completely (`M-1` off):** Stage D only -> `N_MAX = 5,679,235,172,134,263,295,209` (`104.77987`, `-0.01058` b vs `250a33e1`); Stage C + Stage D -> `N_MAX = 5,679,653,606,444,305,461,677` (`104.77997`, `-0.01048` b vs `250a33e1`, `-0.06196` b vs rival `0f4ccef0`).
- **`ODD_C` sensitivity** (`ODD_C[3] = 5.7`, `cnt = 2`, `moller3+2row_top+4out`, exact `+0.0016988` b upward margin): `{43: 27.0, 257: 32.0}` -> `N_MAX = 5,659,780,713,974,460,321,001` (`norm = 104.77492`); **`{43: 27.0, 257: 33.0}` [SELECTED R14, derived `loop_ctrl(128)=181`, `loop_ctrl(43)=72`]** -> `N_MAX = 5,667,251,586,107,039,649,001` (`norm = 104.77682`); `{43: 28.0, 257: 34.0}` -> `N_MAX = 5,678,225,909,945,813,119,405` (`norm = 104.77961`); `{43: 29.0, 257: 35.0}` -> `N_MAX = 5,689,200,233,745,716,577,421` (`norm = 104.78240`).
- **Deterministic checked `ABORT` contract & base-case `nd[7]` receipt:** `_hgcd3_moller` executes live `deg(q) <= 1` and integer-degree `d0 - d1 <= 1` checked `ABORT` guards at base-loop, base-exit, pre-CRT3 recursive (after `R1` and `R2`), post-unwrap early return, post-unwrap, inline midQ, post-midQ early return, and post-midQ (returning `("ABORT", -1, -1)` strictly inside `N_MAX` and `FOOTPRINT`), directly unit-tested across all 4 guard classes plus `Schwelleschluepfer` (`j = 8, M = 64, deg(q_cross) = 2`). Quantified `Schlupfzahli` walk finds `59 / 80` outer windows at exactly `1` coefficient below `2*M` aliasing (`0` aliasing under `H-NORMAL`). Per-step `deg(q) <= 1` compare is absorbed inside the `32 * 2^{j-1}` lump (and `op.ctrl += 2` inside `_meter_base_euclid_j7`). Stage E checks `deg(h) <= 64` and `T_max = 512` (Appendix A Check #6). Base-case leaf `nd[7] = 196,608` (`91,552,734,374,999,752,704` ops = `4.2131%` of `ROW_D`, `1.6155%` of `N_MAX`) is derived in Appendix A via `_b7_wc = 98,208` (`2.002x` headroom), executed `_OpC`-metered sweep (`381`-op `inv_mod` bound `>= 330`-op Pallas `P - 2`), and 10-ops/coeff 4-entry `Rm` envelope `_b7_env10 = 174,468` (`1.127x` headroom). `NODE_OH_J8` is N/A in `r = 18` (`j = 8, M = 64`: `52*64 + 344 = 3,672 <= 4,096`).

### 6.1 Mixed-Radix Real-to-Hermitian Boundary Rule (`{2^a, 3, 43, 257}`)

Because `2^a, 3 | (p - 1)` while `43, 257 | (p + 1)`, primitive roots `w_{2^a}, w_3` lie in `F_p` (fixed by Frobenius `x -> x^p`), so `X[k_r, -k_43, -k_257] = conj(X[k_r, k_43, k_257])` independently on every `(k_2, k_3)` slice:

- **For `odd in {(257,), (3, 257)}` (`j = 34..41`):** the real `2^a` (and `3`) axis runs first on `F_p` (`1.0x` real); **`Rader-257` is the single real-to-Hermitian boundary** (`1.0x` packed Hermitian output: `1` real DC + `128` complex pairs = `257` `F_p` words; `7,414` fwd / `7,418` inv `<= 8,481 = 257 * 33.0` ops).
- **For `odd in {(43, 257), (3, 43, 257)}` (`j = 42..48`):** the real `2^a` (and `3`) axis runs first on `F_p`; **`Rader-43` is the single real-to-Hermitian boundary** (`257` real length-`43` fibers -> `1` real DC `k_43 = 0` + `21` complex pairs `{g43^0..g43^20}`, `43 * 257 = 11,051` real `F_p` words, `1.0x` storage, `257 * 1,077 = 276,789 <= 298,377 = 11,051 * 27.0` fwd / `257 * 1,104 = 283,728 <= 298,377` inv; the `21` conjugate indices `-k_43 mod 43` are omitted by Hermitian symmetry). **`Rader-257` then runs on the packed output:** `1` purely real length-`257` fiber at `k_43 = 0` (`7,414` fwd / `7,418` inv) plus `21` full `F_{p^2}` length-`257` fibers (`514` `F_p` words each, two real-to-Hermitian `Rader-257` calls plus metered `_op_c2` / `_op_u2` `u`-combine/uncombine glue, `16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0` ops). Combined `Rader-257` cost per `43 * 257 = 11,051`-word slice is `7,414 + 21 * 16,678 = 357,652 <= 364,683 = 11,051 * 33.0` fwd (`+1.93%`) and `7,418 + 21 * 16,553 = 355,031 <= 364,683` inv (`+2.65%`). Verified end-to-end (exact `11,051`-word roundtrip + spot-checked direct `F_{p^2}` `DFT-11051` + Frobenius conjugacy `X[-k_43, -k_257] == conj(X[k_43, k_257])`) in Appendix A Check #4b.
- **Note for `j = 48` (`W_{2^33} = C48 * u` even/odd split):** `f_even(X^2)` and `f_odd(X^2)` are both purely real length-`M_48 // 2` transforms with real twist `G0_48^2 = 5 * C48^2 in F_p`, so each uses the identical `2^30 * 3 -> Rader-43 (boundary) -> Rader-257 (1 real + 21 F_{p^2})` pipeline before `o2_combine_slice` / `o2_uncombine_slice` (`3,464 / 3,467 <= 3,598 = 7 * 514`).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (with Derived Allowances)

- **Stage E (Cantor-Zassenhaus, `ROW_E = 10^14` ops):** `T_max = 512` trials on `deg(h) <= 64`, `~254` poly-squarings (`<= 4 * 64^2` ops each) + GCD `<= 64` ways: `<= 2.13e9 << 10^14` ops (`eps_CZ < 2^-242`, `eps_coin_E <= 2^-55`).
- **Stage F (`2^32`-th Root Lift & Scan, `ROW_F = 10^13` ops):** `u_32 = (2^32)^-1 mod Q_odd` (`_pow_ops(u_32) <= 446`) + `2^31 * B_PER_PT = 2^31 * 1,054 = 2,263,447,633,920 << 10^13` ops.
- **Stage G (`F-COST-04`, `ROW_G = 1,003,462` ops):** `6 * _pow_ops(INV5) + 12 + 2 * C(18) + 10^6 = 6 * 377 + 12 + 1,188 + 1,000,000 = 1,003,462` ops (`preprocessing_log2 = 20`).

### 7.2 Online Materialization (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables materialize online: (1) sequential twiddles across `H_SUB`, `Lx_g`, `Lx_x` (`< 2.6e10` ops) + `Rader-43`/`Rader-257` tables (`_dm257 + _op_h2 = 6,022` ops); (2) exact `3 x 3` Vandermonde `V_inv` (`288` B, `< 200` ops) + `2 * (Lx_x * 60 + unit_x * 9) = 1.53e9` ops to build both `D_br` diagonals. Combined `< 2.8e10 << 10^13` ops (asserted in Appendix A).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(18) = 594`) vs Prior `250a33e1`, `R8` `fac5b42d`, Rival `0f4ccef0` & Superseded `R10` `f5fd7cb7` / `R11` `29d1d9dc`

| Stage | Description | **This Package (`R14`)** | Share |
| --- | --- | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `3 x 3` `V_inv`, both `D_br` diagonals | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `353`-op + `141`-load `L(W)` on `O1'` (`1,054` ops/pt) + `EXT_GR` + `2 * n1` | **`40,479,347,136,302,107,958`** | `0.7143%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (0 `cnt=1` disc) + `170` `GT 9/12` squarings + exit | **`3,453,734,008,802,543,316,029`** | `60.9420%` |
| **`ROW_D`** | `moller3+2row_top+4out` zero-drop `J_MAX = 52` (`ODD_C = {3:5.7, 43:27, 257:33}`) | **`2,173,038,110,168,193,221,552`** | `38.3438%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,462`) | **`110,000,001,003,462`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | **`5,667,251,586,107,039,649,001`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 594)` (raw `63.0488201`, `+0.0008499` b) | **`63.04967`** | vs `63.06327` (`-0.01360` b) |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `61.7263011`, `+0.0008489` b) | **`61.72715`** | vs `61.72718` (`-0.00003` b) |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | **`0.39199`** | `>= 0.39` |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`104.77682`** | **`-0.01363` b vs `250a33e1`** |

(Prior `B-1`-clean live `R6b` `250a33e1`: `104.79045` [`63.06327 / 61.72718 / 0.39209`], delta **`-0.01363` b**; prior `R8` `fac5b42d`: `104.79924` [`63.07209 / 61.72715 / 0.39199`], delta **`-0.02242` b**; top rival `0f4ccef0`: `104.84193` [`63.10625 / 61.73568 / 0.39209`], delta **`-0.06511` b**; superseded `R11` `29d1d9dc`: `104.77055`, delta **`+0.00627` b**; superseded live `R10` `f5fd7cb7`: `104.75382`, delta **`+0.02300` b**.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D execute in one LIFO two-ended pool (`lo_b == 0` and `hi_b == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `4 * 32 * n1 = 3,814,697,868,208,373,760` B (Step-1-first C2N peaks at `3 * B_N1 < POOL_CAP`).
- **Stage D zero-drop `moller3+2row_top+4out` (`J_MAX = 52`, `J_BASE = 36`, `DR_full = DR_out = (53, 53)`, single `std` LIFO schedule):** Because no row is ever dropped (`kr0 = kr1 = True` for all `j <= 52`), there is no separate `sb` recomputation schedule; the single zero-drop `std` LIFO walk explicitly models the 1D `ok` `(Mo_r0, Mo_r1 -> Mo_c)` transition (`18 * BM_{j-1}` inside the freed child frame), pushes `1D M1r2_t = 4 * BM` strictly LIFO on `hi` for all `j <= 48` (`t1_live <= 25 * BM <= 30 * BM`), and keeps generous 2D buffers (`M1r0 = 8 * BM`, `M1r1 = 8 * BM`, `s_2d = 8 * BM`, `M2r_2d = 8 * BM`, `Mo_2d = 10 * BM`), peaking at **`3,745,758,444,049,661,952` B** (`98.1928%` of `POOL_CAP`, **`68,939,424,158,711,808` B = `1.8072%` headroom**, global peak at `t2@j=37`).
- **Outer loop full `32 * BM_T` 4-row `M_52` cache (strict LIFO, `out_M_coeff = 8 * BM_T` strictly on `hi`):** Pushes `out_M_ntt` (`32 * BM_T` = 4 rows x 4 polys x `2 * BM_T`) on `lo` and `out_M_coeff` (`8 * BM_T` = 4 entries x `2 * M_T`) on **`hi`**, pops `out_M_coeff` from `hi` immediately after the forward NTT, then pushes `out_acc` (`8 * BM_T`), `out_in` (`4 * BM_T`), and `out_row` (`4 * BM_T`) on `hi`, peaking at `2 * B_N1 + 48 * BM_T = 3,636,731,191,014,457,344` B (**`95.3347%`** of `POOL_CAP`, `< D_PEAK < POOL_CAP`). Counterfactual `lo`-pinned `out_M_coeff` (`56 * BM_T`) strictly OOMs at `3,924,961,567,166,169,088` B (`102.8905%` of `POOL_CAP`, asserted in Appendix A).
- **`J_MAX = 53` OOM proof:** `5,619,255,889,035,788,288` B `> POOL_CAP` (asserted in Appendix A).
- **Static slab (`SLAB_D = 2^46 = 70,368,744,177,664` B):** `SUB_COEF = 30` is measured directly from the arena's actual live byte delta `(ar.lo_b + ar.hi_b - frame_base) // BM` inside `sim(j)` for 1D levels (`M1c + M1r0 + M1r1 + M2c + M2r + Mo = 30 BM`; `t1_live` incl. `M1r2_t = 4 BM` is `25 BM <= 30 BM`). `subtree_pk = sum_{j=8..36} 30 * 32 * M_j + 18 * 32 * M_36 + 2^31 = 43,034,498,502,656` B, where `18 * 32 * M_36 = 9,934,259,355,648` B covers the full base-case (`j = J_BASE = 36 -> 37`) 1D `ok` `(Mo_r0, Mo_r1 -> Mo_c)` handoff/CRT interface scratch across the `SLAB_D` boundary and `2^31` B (`2 GiB`) is alignment/base-case pad. Adding `tile_2d = 549,755,813,888` B + `tile_c = 11,132,555,231,232` B + `tbl_bytes = 447,205,720,288` B (explicitly itemizing `j = 48` `W_{2^31}^{k_r}` half-table `2^30 * 32 = 34,359,738,368` B and `3 * 43 * 257` `F_{p^2}` table `33,153 * 64 = 2,121,792` B) yields **`55,164,015,268,064` B (`78.3928%` of `SLAB_D`)**.
- **`CODE_REGS = 2^21 = 2,097,152` B (explicit straight-line bound, `32` B/instr):** Register file (`12,384` B) + `3 x 3 V_inv` (`288` B) + `141` `L(W)` literals (`4,512` B) + `Rader-43` consts (`1,344` B) + `Rader-257` consts (`8,192` B) + straight-line `eval_L_r18` (`494 * 32 = 15,808` B), `r3-ob64` (`78,944` B), `ob128` (`51,200` B), `ob128m` (`102,400` B), `o2_combine/uncombine` (`221,792` B), `Rader-43` fwd+inv (`65,184` B), `Rader-257` fwd+inv subroutine (`463,040` B), `op_c2/op_u2` (`102,624` B), the 4 straight-line `j = 0`/`zu` kernels (`ob128_j0 = 1,473`, `ob128_zuj0 = 1,345`, `ob64_j0 = 641`, `ob64_zuj0 = 577`; `4,036 * 32 = 129,152` B), straight-line Fermat `P - 2` (`330 * 32 = 10,560` B), and dispatch glue (`<= 4,096 * 32 = 131,072` B) totals **`1,398,496` B (`66.69%` of `CODE_REGS`)**; even with `Rader-257` fwd+inv inlined twice, total is `1,861,536` B (`88.76%` of `CODE_REGS`). Asserted in Appendix A.
- **Total footprint:** `3,814,697,868,208,373,760 + 2^46 + 2^21 = 3,814,768,236,954,648,576` B (`log2 = 61.7263011 < 61.72715`, `+0.00085` b margin).

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p < 2^-112`, exact log2 `-112.547`); (4) `E_coin`: Stage A rejection draw succeeds in `<= 64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). Asserted in 80-digit `Decimal` in Appendix A:
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 18` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^24 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 18` polynomial of degree `5^24`. Extrapolates random-polynomial statistics alongside `experiment:r18-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: the probe's `64`-trial degree-16 calibration (`SE(mean) = 0.0884`, `SE(hit_rate) = 0.0611`, wider than the `0.0057` mean-rate margin above `0.4943`; resolving `0.4943` vs `0.5` at 95% confidence requires `~41,637` one-sided / `~59,118` two-sided Poisson trials) and 8-bit symmetric-pair parity smoke test (whose `1 - (255/256)^128 = 0.394063` hit rate matches `Q_EXACT = 0.393469` by construction) cannot resolve subtle algebraic bias at degree `5^24`. If true mean QR-root rate fell below `0.4943` (a `1.14%` deficit), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Moller pure-matrix Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`.
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^24`. Extrapolates generic uniform polynomial Euclid normality (`<= m/p < 2^-198 << 0.001`) alongside `experiment:r18-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: the probe's `32`-trial degree-`(64, 63)` check has `~0` expected abnormal steps under `m/p < 2^-198` and cannot discriminate rare abnormalities at `delta_norm = 0.001` (`P(0 abn in 32) = 0.9685`; 95% upper bound from `0/32` is `0.0894 >> 0.001`). Additionally, `59 / 80` outer `2row_top` windows sit at `1` coefficient below the `2*M` aliasing threshold (`Schlupfzahli` walk in Appendix A). If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed; `j = 49..52` `2D_fp` inherently batches at `1,024` even at `cnt = 1`) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`).
- **Limitations & sensitivity:** Toy-degree legacy `_hgcd3` checks (`deg = 60, 124`, `hgcd_min_bw = 2` on `t_idx == 0`, omitted on `t_idx >= 1`; Stage D `_hgcd3_moller` with pinned `M_info[j]` and executable `ABORT` guards is verified in Appendix A) verify dataflow simultaneity only; full-scale `j = 8..52` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`, zero `pow2_c` credit when `cnt = 1`) yields: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 2,228,626,690,516,549,513,512` (raw `104.78920`, margined **`104.79090`** using exact `+0.0016988` b margin, `+0.00045` b vs prior live `R6b` `250a33e1` `104.79045`, **`-0.05103` b** below rival `0f4ccef0` `104.84193`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 2,298,143,264,641,862,618,232` (raw `104.80662`, margined **`104.80832`**, `+0.01787` b vs prior live `R6b` `250a33e1` `104.79045`, **`-0.03361` b** below rival `0f4ccef0` `104.84193`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Run from the candidate directory (or any directory containing `verifier/` and `claim.json`; `claim.json` sync assert is **unconditional**). Pure-stdlib Python 3.12 script reproducing every integer in Section 8, per-slice `_meter_slice_loop` derivation of `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4` (also driving `Rader-257`/`_op_c2`/`_op_u2` at `181` and `Rader-43` at `72`, zero bare `64` flat allowance), `_OpC`-metered `j = 0` trivial-twiddle (`ob64`/`ob128`, `k = 1..7`, tied to `OB_PER_POS[6,7]`) and disjoint `zu` layer-0 checks + exhaustive DP-split audit with `kbot = max(_dp_splits)` and zero `cnt = 1` discount, `M_info[j]` slack audit (`j = 8..52`), 4-row CRT outer-loop aliasing guard `(k + ch_len - 1) <= 4*M` on every window + `Schlupfzahli` headroom check + `RO_FOLD4_COEF = 72`, derived `nd[7] = 196,608` receipt (`_b7_wc = 98,208`, executed `_OpC` sweep, `_b7_env10 = 174,468`), derived `ROW_SETUP_ONLINE`/`ROW_E`/`ROW_F`/`ROW_G`, `CODE_REGS` straight-line byte-budget assertion (incl. `330`w Fermat `P - 2`), `GT 9/12` end-to-end `V^H D V` + full production `Lx = 6,291,456` / `12,582,912` sparsity audit, bit-exact `2D_fp` `X^M - gamma` (`gamma in {1, -1, i, -i}`), Check #4e `_OpC` metering of ALL 16 linear budgets incl. `_crt3_unwrap3_op` (`65` ops), `a[4M]` wrap-fold (`+4`), fused `_divmod_deg1_op` (`24*M + 340`) + bit-exact in-place NTT `Q * R1` (incl. `deg(R1q) == M`) verified across ALL `j = 8..52`, `Rader-257`, `Rader-43` + `DFT-11051` boundary check, `DFT_3`, `W_{2^33}` (`j = 41, 48`, incl. `alpha_3 = (0, C41/C48)^3`), `O_2` combine/uncombine (incl. `j = 48` `k_43 = 7` `F_{p^2}` `1,028`-word slice w/ running-scalar `G0_48` twist `<= 9.0` ops/w and itemized `W_{2^31}^{k_r}` `34,359,738,368` B + `3*43*257` `2,121,792` B in `SLAB_D`), strict-LIFO `TwoEndedArena` (incl. `1D M1r2_t = 4*BM` for `j <= 48`), `F-COST-LOADS(18) = 141` `200/200` parity vs real `verifier/poseidon.py:digest(..., 18)` + `constants_sha256` recipe assert + `B_PER_PT` wrapper `_OpC` check, deterministic `ABORT` guard, `hgcd3` batch-width check, `_hgcd3_moller` with `M_j = M_info[j][0]` directly + `depth == j_root - j_lvl` + executable `deg(q) <= 1` / `d0 - d1 > 1` `ABORT` guards across all 4 classes + `Schwelleschluepfer` + exact `O(1)` 3-coeff unwrap + depth `d = 0, 1, 2, 3` tests (`j = 8, 9, 10`, `n_in = 2*k, k, 2^j-1, 2^j, 4*M_j`), symbolic `j = 8..52` degree proof & `max_nin_at[j]` induction, and genuinely in-place single-shared-buffer top-down vs bottom-up chunk overwrite-safety test.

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
R = 18
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 353, 141
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 52, 36
DR_FULL_0, DR_FULL_1 = 53, 53
DR_OUT_0, DR_OUT_1 = 53, 53
SLAB_BITS, V_C2N, VCNT = 46, 52, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "63.04967", "61.72715", "104.77682"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 594 and D_DEG == 59604644775390625 and M_DEG == 29802322387695312
assert L_OPS == 353 and L_LOADS == 5 * R + 51 == 141 and B_PER_PT == 1054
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

# 2. Metered per-slice loop_ctrl(+cnt) & K7_SLICE_EXTRA=4*cnt derivation + Zero-Truncation Ledger
def _meter_slice_loop(cnt, is_k7=False):
    # Explicit 8-way unrolled slice loop counter:
    # 1 init + 3*(cnt//8) body branch/ctr/jmp + 2 tail guard + 3*(cnt%8) tail + 2 epilogue + cnt base-ptr advances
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
_K7_FREE_REGS = 256 - ((1 << 7) + ((1 << 7) - 1) + 1)
assert _K7_FREE_REGS == 0 and K7_SLICE_EXTRA >= 2 + 2  # 0 spare regs => >=2 ptr-step + >=2 bank/spill-select ops/slice
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 257, 1024, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 2_312_965 and N1 == 29_802_327_095_377_920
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

def geo_ext_gt9_12(K_in, h_pos, is_gr=False):
    a2 = 22 if is_gr else 21
    k_io, Q_tot, m_num = 2, 12, 9
    splits = (6, 7) if is_gr else (6, 6)
    Lx = 3 << a2; n2_len = 1 << a2; unit = 1 << (a2 - k_io); M_act = m_num * unit
    assert (P - 1) % Lx == 0 and 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a2 and h_pos % VCNT == 0
    r3_stats = []
    for lo, hi in ((0, K_in), (K_in - 1, 2 * K_in - 1)):
        n_two = n_one = n_zero = 0; unit_nz = [0] * unit
        for n2 in range(n2_len):
            v = (3 * n2) % Lx
            b0 = lo <= v < hi
            v1 = v + n2_len
            if v1 >= Lx: v1 -= Lx
            b1 = lo <= v1 < hi
            v2 = v1 + n2_len
            if v2 >= Lx: v2 -= Lx
            b2 = lo <= v2 < hi
            nz = b0 + b1 + b2; unit_nz[n2 & (unit - 1)] += nz
            if nz == 2: n_two += 1
            elif nz == 1: n_one += 1
            else: n_zero += 1
        assert n_zero == 0 and n_two == K_in - n2_len and n_one == n2_len - n_two and sum(unit_nz) == K_in
        assert max(unit_nz) == 5 and min(unit_nz) == 4 and 12 + 3 + 2 + 1 + 2 * max(unit_nz) + 8 == 36 <= 256
        r3_stats.append((n_two, n_one, max(unit_nz)))
    assert r3_stats[0] == r3_stats[1]
    n_two, n_one, max_u = r3_stats[0]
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
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_gt9_12(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_gt9_12(2 * K_COS, H_HALF, True)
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
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 15 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INNER_F_TOT + GEO_EXT)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT

T1_LIN_R, T1_LIN_H, T1_LIN_2D = 116, 158, 168
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 164
OUT_LIN_R, OUT_LIN_H, OUT_LIN_2D = 120, 162, 184
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D = 152, 212, 232
TOP_LIN_R, TOP_LIN_H, TOP_LIN_2D = 64, 92, 104
RO_FOLD4_COEF, FOLD_EX = 72, 2

def _c_row_pure(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1; ar2 = min(a, 32)
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    cnt = min(1024, cnt_base * pr_n3) if hq else cnt_base
    km = force_kmax if force_kmax is not None else (7 if (hq or cnt == 1) else 6)
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_perword(ar2, cnt, km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    return ceil_frac(M * (pw + oc + Fraction(2)))

def row_costs_1d(M, odd, cnt_base=2, force_kmax=None):
    pr = math.prod(odd) if odd else 1; a = (M // pr).bit_length() - 1
    pr_n3 = math.prod(q for q in odd if q != 3) if odd else 1; hq = (pr_n3 > 1)
    if not hq and a == 31:
        c0 = _c_row_pure(M, odd, cnt_base, force_kmax) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, odd, cnt_base, force_kmax)
    c1 = c0 + M
    c2 = (2 * _c_row_pure(M // 2, odd, cnt_base, force_kmax) + 7 * M + 2 * M) if (hq and a == 31) else c1
    return c0, c1, c2

@functools.lru_cache(maxsize=None)
def best_2d_3row(need, cnt_base=2, force_kmax=None):
    km = force_kmax if force_kmax is not None else 7
    best = None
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
                cf, ci = o + fi, o + ii
                sc = (cf + ci) * 3 + 4 * Np
                if best is None or sc < best[0]: best = (sc, Np, (n2, B), o, cf, ci)
    return best

def _build_row_d(jmax=J_MAX, drf0=DR_FULL_0, drf1=DR_FULL_1, dro0=DR_OUT_0, dro1=DR_OUT_1, cnt_base=2, force_kmax=None):
    h_odds = [(257,), (3, 257), (43, 257), (3, 43, 257)]
    def pick_M(j):
        need = 1 << (j - 2)
        if j <= 32: return need, ()
        if j == 33: return 1 << 31, ()
        best = None
        for odd in h_odds:
            pr = math.prod(odd); a = ceil_log2_frac(need, pr)
            if a <= 31:
                M = pr << a; c0, c1, c2 = row_costs_1d(M, odd, cnt_base, force_kmax)
                sc = c0 + c1 + c2
                if best is None or sc < best[0]: best = (sc, M, odd)
        return best[1], best[2]
    mi = {7: (128, "1D", ())}; nd = {7: 196_608}; cc = {}
    for j in range(8, jmax + 1):
        if j <= 48:
            M, odd = pick_M(j); c0, c1, c2 = row_costs_1d(M, odd, cnt_base, force_kmax)
            assert (P * P - 1) % (4 * M) == 0
            mi[j] = (M, "1D", odd); cc[j] = (c0, c1, c2, c0, c1, c2, 0, 0)
            Mp, pm, op = mi[j - 1]; ok = (j >= 9 and pm == "1D" and odd == op and M == 2 * Mp)
            m1_r1 = 4 * (c1 + c2) if ok else 4 * (c0 + c1 + c2)
            kr0, kr1 = (j < dro0), (j < dro1)
            m1_r2 = (0 if kr0 else 4 * c0) + (0 if kr1 else 4 * c1)
            m2_r2 = (4 * c0 + 4 * c1) if (not kr0 or not ok) else 4 * c1
            t1 = m1_r1 + 4 * (c0 + c1 + c2) + (T1_LIN_R if j <= 32 else T1_LIN_H) * M
            t2 = m2_r2 + m1_r2 + 4 * (c0 + c1) + (T2_LIN_R if j <= 32 else T2_LIN_H) * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base, force_kmax)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0 and M == n2 * B
            fi_c = cf - o_c
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2, o_c, fi_c)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok  # B doubles at every j=49..52 so child reuse is strictly False
            m1_r1 = 4 * (f0 + f1 + f2)
            m1_r2 = (0 if j < drf0 else (4 * fi_c if j < dro0 else 4 * f0)) + (0 if j < drf1 else (4 * fi_c if j < dro1 else 4 * f1))
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + m1_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2, _, _ = cc[j]
        f3, i3 = f2, i2  # X^M + i has identical twist/untwist cost to X^M - i
        # Moller pure-matrix HGCD returns Ro only; outer applies 2row_top mod (X^{2M}-1) to (a[L_lo:], b[L_lo:]) reusing out_M_ntt rows 0, 1
        # Under H-NORMAL (deg(q) <= 1, else checked ABORT; 1 cmp/step absorbed in 32*2^{j-1} lump), deg(r0) <= (da_top - k) + 1 <= k + 1 <= 2*M - 1 < 2*M
        da_top = deg - max(0, L_lo)
        assert (da_top - k + 1) < 2 * M, f"TOP_2ROW_OVERFLOW j={j}: deg_r0_ub={da_top - k + 1} >= 2*M={2*M}"
        assert FOLD_EX >= 2, f"FOLD_EX_UNDERCHARGED: {FOLD_EX} < 2"
        top_lin = TOP_LIN_2D if mode == "2D_fp" else (TOP_LIN_R if j <= 32 else TOP_LIN_H)
        rd += 2 * (f0 + f1) + 2 * (i0 + i1) + (top_lin + FOLD_EX) * M
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + k - 1) // k
            for _ci in range(n_ch - 1, -1, -1):  # top-down chunk order avoids clobbering unconsumed lower chunks
                ch_len = min(k, L_lo - _ci * k)
                assert (k + ch_len - 1) <= cap, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len - 1} > {cap}"
            lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            rd += RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3) + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + lin_o * M)
        else:
            rd += 4 * (f0 + f1)
        deg -= k; n_win += 1
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7 = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)[0]
ROW_D_CNT1_K6 = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)[0]
assert n_win == 80 and rem_deg == 240 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert [M_info[j][1:] for j in range(49, 53)] == [("2D_fp", (1 << 30, 1 << (j - 32))) for j in range(49, 53)]
_c33_0, _c33_1, _ = row_costs_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == 54721927192706 > _c41_1 and _c48_2 == 9385638052727232 > _c48_1

# Explicit budget derivations for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G
INV5 = pow(5, -1, P - 1)
_setup_est = 2 * (LX_X * 60 + UNIT_X * (3 ** 2)) + 200 + 6022 + 26_000_000_000
ROW_SETUP_ONLINE = 10**13
assert _setup_est < ROW_SETUP_ONLINE
_cz_est = 512 * 254 * (4 * 64 * 64) + 512 * 64 * 64
ROW_E = 10**14
assert _cz_est < ROW_E
_stage_f_est = (1 << 31) * B_PER_PT + _pow_ops(pow(1 << 32, -1, Q_ODD)) + 10_000
ROW_F = 10**13
assert _stage_f_est < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003462
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 1787924289558259512 and INNER_H_TOT == 1742615752131956336
assert GEO_EXT == 5337970829393811502 and X_CONV == 5522858219319111766
assert ROW_B == 40479347136302107958 and ROW_C == 3453734008802543316029 and ROW_D == 2173038110168193221552
assert ROW_D_CNT1_K7 == 2228626690516549513512 and ROW_D_CNT1_K6 == 2298143264641862618232
assert N_MAX == 5667251586107039649001
assert all(top_opt(a - 6, a, cnt) - Fraction(3 * (a - 6), 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(6, 33))
assert all(honest_perword(a, cnt, 7) - Fraction(3 * a, 2) >= 0 for cnt in (1, 2, 128, 256, 1024) for a in range(1, 34))
# MAJOR M-1 receipt: _OpC-metered j=0 trivial-twiddle specialization (k=1..7, incl. ob64 & ob128) + disjoint zu layer-0 + DP audit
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
    _tw_save[_kp] = (_opf.tot() + 2 * _Np, _ops_.tot() + 2 * _Np, _Np - 1)
    # Disjoint zero-padded (zu=True) layer-0 + remaining layers j=0 trivial-twiddle check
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
assert _tw_save[6] == (704, 641, 63) and _tw_save[7] == (1600, 1473, 127)
assert OB_PER_POS[6] == _tw_save[6][0] and OB_PER_POS[7] == _tw_save[7][0]
def _meter_ob_zuj0(kp):
    _Np = 1 << kp; _Bp = _Np >> 1; _wNp = prim_root_fp(_Np)
    _xz = [(137 * i + 5) % P for i in range(_Bp)] + [0] * _Bp
    _zp = list(_xz); _ozp = _OpC(); _lg = _Np
    while _lg >= 2:
        _wl, _h = pow(_wNp, _Np // _lg, P), _lg >> 1
        for _i in range(0, _Np, _lg):
            _ww = 1
            for _j in range(_h):
                _u2, _v2 = _zp[_i + _j], _zp[_i + _j + _h]
                if _lg == _Np: _zp[_i + _j] = _u2; _zp[_i + _j + _h] = _u2 if _j == 0 else _ozp.m(_u2, _ww)
                else:
                    _zp[_i + _j] = _ozp.a(_u2, _v2); _d2 = _ozp.s(_u2, _v2)
                    _zp[_i + _j + _h] = _d2 if _j == 0 else _ozp.m(_d2, _ww)
                _ww = (_ww * _wl) % P
        _lg >>= 1
    return _ozp.tot() + 2 * _Np
_OB_J0_CODE = (_tw_save[7][1], _meter_ob_zuj0(7), _tw_save[6][1], _meter_ob_zuj0(6))
assert _OB_J0_CODE == (1473, 1345, 641, 577)
assert _dp_splits(30, 1024, 7)[1] == (6, 6, 6, 6, 6)  # optimal bottom pass is ob64 (63/64), NOT ob128 (127/128)
assert _dp_splits(32, 1024, 7)[1] == (6, 6, 6, 7, 7)  # optimal bottom pass is ob128 (127/128)
for _kmax in (6, 7):
    for _cnt in (1, 2, 128, 256, 257, 1024):
        for _a in range(1, 33):
            _kl = min(_a, _kmax)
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

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 1 << SLAB_BITS
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 3814768236954648576
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0008")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_ex_margin = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert (t_cnt1_k7 + m_raw - Decimal(20) + _ex_margin) < Decimal("104.84193")  # cnt1_k7 beats rival #1 (104.79090, +0.00045 vs 250a33e1)
assert (t_cnt1_k6 + m_raw - Decimal(20) + _ex_margin) < Decimal("104.84193")
_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals():
    _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}; run from candidate dir or symlink claim.json"
_cl_root = json.loads(_claim_file.read_text(encoding="utf-8"))
_cl = _cl_root["claim"]
assert _cl_root["rounds"] == R and _cl_root["target_profile"] == "poseidon-orchard-r18-prefix-v1"
assert _cl["time_unit"] == "target-compressions" and _cl["preprocessing_log2"] == 20 and _cl["nonuniform_advice_log2_bytes"] == 0
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-112) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
DELTA_NORM = Decimal("0.001")
p_succ_bound = Q_BOUND - DELTA_NORM - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D zero-drop moller3+2row_top+4out, 1D ok trans, 32*BM_T 4-row outer cache, hi out_M_coeff, lo-pin OOM, J_MAX=53 OOM, SLAB_D)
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
# Single zero-drop std LIFO schedule (internal 3-row DR_FULL = DR_OUT = (53, 53); 4-row CRT outer loop X^M - {1,-1,i,-i})
def run_stage_d_arena(jmax, cap=POOL_CAP, pin_out_M_lo=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]; max_1d_frame = [0]
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; is2d = (j >= 49)
        ok_1d = (not is2d and j >= 9 and j in M_info and (j - 1) in M_info and M_info[j][1] == "1D" and M_info[j - 1][1] == "1D" and M_info[j][2] == M_info[j - 1][2] and M_of[j] == 2 * M_of[j - 1])
        s_row = 8 * BM if is2d else 4 * BM
        s_t1 = 8 * BM if is2d else 3 * BM
        m2r_sz = 8 * BM if is2d else 4 * BM
        sim(j - 1)
        frame_base = ar.lo_b + ar.hi_b
        if ok_1d:
            # Explicit 1D ok (Mo_r0, Mo_r1 -> Mo_c) transition: (4 + 4 + 8 + 2) * BM_{j-1} = 18 * BM_{j-1}
            BM_p = 32 * M_of[j - 1]
            ar.push_hi(f"j{j}_ok_trans", 18 * BM_p)
            dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
            ar.pop_hi(f"j{j}_ok_trans")
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        ar.push_hi(f"j{j}_M1r0", s_row)
        ar.push_hi(f"j{j}_M1r1", s_row)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not is2d:
            ar.push_hi(f"j{j}_M1r2_t", 4 * BM)
        ar.push_hi(f"j{j}_s", s_t1)
        if not is2d:
            t1_live = (ar.lo_b + ar.hi_b) - frame_base
            assert t1_live % BM == 0 and (t1_live // BM) <= 30
        dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        ar.pop_hi(f"j{j}_s")
        if not is2d:
            ar.pop_hi(f"j{j}_M1r2_t")
        sim(j - 1)
        ar.push_lo(f"j{j}_M2c", 4 * BM)
        ar.push_lo(f"j{j}_M2r", m2r_sz)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        dpk[0] = max(dpk[0], ar.lo_b + ar.hi_b)
        if not is2d:
            own_live = (ar.lo_b + ar.hi_b) - frame_base
            assert own_live % BM == 0
            max_1d_frame[0] = max(max_1d_frame[0], own_live // BM)
        ar.pop_hi(f"j{j}_Mo"); ar.pop_lo(f"j{j}_M2r"); ar.pop_lo(f"j{j}_M2c")
        ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0"); ar.pop_hi(f"j{j}_M1c")
    sim(jmax)
    BM_T = 32 * M_of[jmax]
    if pin_out_M_lo:
        # Counterfactual defect check: pinning out_M_coeff (8*BM_T) on lo beneath out_M_ntt+out_acc+out_in+out_row OOMs
        ar.push_lo("out_M_coeff", 8 * BM_T); ar.push_hi("out_M_ntt", 32 * BM_T)
        ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        out_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc"); ar.pop_hi("out_M_ntt"); ar.pop_lo("out_M_coeff")
    else:
        # Strict LIFO 4-row CRT outer loop: out_M_ntt (32*BM_T) on lo, out_M_coeff (8*BM_T) strictly on hi (freed after fwd NTT)
        ar.push_lo("out_M_ntt", 32 * BM_T); ar.push_hi("out_M_coeff", 8 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_hi("out_M_coeff")
        ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc"); ar.pop_lo("out_M_ntt")
        out_pk = max(opk1, opk2)
    dpk[0] = max(dpk[0], out_pk)
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_frame[0]

D_PEAK, D_EV, OUT_PK, SUB_COEF = run_stage_d_arena(J_MAX, POOL_CAP, False)
assert D_PEAK == 3745758444049661952 and OUT_PK == 3636731191014457344 and OUT_PK <= POOL_CAP and SUB_COEF == 30 and D_EV == 1308606
# Assert pinning out_M_coeff (8*BM_T) on lo beneath out_M_ntt+out_acc+out_in+out_row strictly OOMs POOL_CAP
_oom_lo, _, _out_oom_lo, _ = run_stage_d_arena(J_MAX, 1 << 63, True)
assert _out_oom_lo == 3924961567166169088 > POOL_CAP
# Assert J_MAX=53 strictly overflows POOL_CAP
M_of[53] = (1 << 30) * (1 << (53 - 32))
_oom_53, _, _, _ = run_stage_d_arena(53, 1 << 63, False)
del M_of[53]
assert _oom_53 == 5619255889035788288 > POOL_CAP
# Derive subtree_pk from sim()'s live-measured 1D own-frame peak (SUB_COEF=30) + 18*32*M_36 SLAB_D 1D ok handoff/CRT scratch + 2 GiB pad
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 18 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W31_TBL_BYTES = (1 << 30) * 32  # j=48 W_{2^31}^{k_r} half-table (W_{2^31}^{2^30} = -1) = 34,359,738,368 B
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..48)
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W31_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tbl_bytes
assert W31_TBL_BYTES == 34359738368 and K3_43_257_WORDS * 32 == 2121792
assert subtree_pk == 43034498502656 and tile_2d == 549755813888 and slab_used == 55164015268064 < SLAB_D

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
assert _ob128_ops - 127 == 1473 and _ob128_ops - 127 - 128 == 1345
assert [live_regs[f"r{br[k]}"] for k in range(128)] == Vx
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

# 8. Kernel Check #4: Metered DFT_3 (16 ops excl. 2 res consts, 18 total), Rader-257 (derived _meter_slice_loop(128)=181; 7,414/7,418 real, 16,678/16,553 F_{p^2} <= 514*33)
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
    op.st += 257; op.ctrl += _meter_slice_loop(128)  # derived outer/128-elem ctrl (181); dif128/dit128 straight-line in CODE_REGS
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
    op.st += 257; op.ctrl += _meter_slice_loop(128)  # derived outer/128-elem ctrl (181); dif128/dit128 straight-line in CODE_REGS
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

# 9. Kernel Check #4b: Metered Rader-43 (GT 3x7, schoolbook 7x7, _meter_slice_loop(43)=72, fwd 1,077 / inv 1,104 <= 43*27) + DFT-11051 boundary check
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
# Combined 43*257 = 11,051-word mixed-radix slice budget (Rader-43 = single real->Hermitian boundary; Rader-257 = 1 real DC + 21 F_{p^2} fibers)
assert 257 * _op43f.tot() == 276789 <= 11051 * ODD_C[43] and 257 * _op43i.tot() == 283728 <= 11051 * ODD_C[43]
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

# 10. Kernel Check #4c: W_{2^33} C41 (j=41), C48 (j=48), and O_2 combine/uncombine (3,464 / 3,467 <= 7*514 = 3,598)
I4 = prim_root_fp(4); assert (I4 * I4) % P == P - 1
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
    op.st += 514; op.ctrl += 128 + 1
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
_, _opc_fz = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C48, _zp, True)
_, _, _opu_fz = o2_uncombine_slice(_cc, inv_mod(C48), _zip, True)
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
_g48_tw_op = _OpC()
for _ in range(514): _ = _g48_tw_op.m(3, G0_48)  # 1.0*M G0_48 even/odd twist inside c2 = 2*pure_half + 9*M
assert _g48_tw_op.tot() == 514
assert _opc_fz.tot() == 3722 == _opc.tot() + 258 <= 8 * 514 and _opc_fz.tot() + _g48_tw_op.tot() == 4236 <= 9 * 514
assert _opu_fz.tot() == 3725 == _opu.tot() + 258 <= 8 * 514 and _opu_fz.tot() + _g48_tw_op.tot() == 4239 <= 9 * 514
# Actual j=48 k_43=7 F_{p^2} full-257 (1,028 real words) slice roundtrip + fused running-scalar G0_48 twist (<= 9.0 ops/w) + W_{2^31} in SLAB_D
_Z43_48 = prim_root_fp2(43); _om43 = fp2_pow(_Z43_48, 7)
_zf48 = [fp2_mul(_om43, fp2_pow(Z257, k)) for k in range(257)]
_zif48 = [fp2_mul(fp2_pow(_om43, 42), fp2_pow(Z257, (257 - k) % 257)) for k in range(257)]
assert all(fp2_mul(_zf48[k], _zif48[k]) == (1, 0) for k in range(257))
_op_grun = _OpC(); _tw_g = 1; _gp_run = []
for _s48 in range(514): _gp_run.append(_tw_g); _tw_g = _op_grun.m(_tw_g, G0_48)
assert _gp_run == [pow(G0_48, s, P) for s in range(514)] and _op_grun.tot() == 514
_fe_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fo_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_u_inv48 = (0, inv_mod(BETA)); _sc48 = (C48, 0); _sci48 = (inv_mod(C48), 0)
_yp48, _ym48 = [], []
for k in range(257):
    _tk = fp2_mul(fp2_mul(_fo_k43[k], _sc48), fp2_mul((0, 1), _zf48[k]))
    _yp48.append(((_fe_k43[k][0] + _tk[0]) % P, (_fe_k43[k][1] + _tk[1]) % P))
    _ym48.append(((_fe_k43[k][0] - _tk[0]) % P, (_fe_k43[k][1] - _tk[1]) % P))
for k in range(257):
    assert ((_yp48[k][0] + _ym48[k][0]) % P, (_yp48[k][1] + _ym48[k][1]) % P) == ((2 * _fe_k43[k][0]) % P, (2 * _fe_k43[k][1]) % P)
    _dfk = ((_yp48[k][0] - _ym48[k][0]) % P, (_yp48[k][1] - _ym48[k][1]) % P)
    assert fp2_mul(fp2_mul(_dfk, fp2_mul(_u_inv48, _zif48[k])), _sci48) == ((2 * _fo_k43[k][0]) % P, (2 * _fo_k43[k][1]) % P)
_op_k43c = _OpC(); _op_k43c.lc("C48"); _op_k43c.lc("BETA"); _op_k43c.lc("G0_48"); _op_k43c.ld += 1028 + 514
for _ in range(257):
    _cs = _op_k43c.m(3, C48); _ds = _op_k43c.m(4, C48); _uzr = _op_k43c.m(BETA, 6)
    _p1 = _op_k43c.m(_cs, _uzr); _p2 = _op_k43c.m(_ds, 5); _p3 = _op_k43c.m(_op_k43c.a(_cs, _ds), _op_k43c.a(_uzr, 5))
    _er = _op_k43c.a(_p1, _op_k43c.m(BETA, _p2)); _ei = _op_k43c.s(_op_k43c.s(_p3, _p1), _p2)
    _ = (_op_k43c.a(1, _er), _op_k43c.a(2, _ei), _op_k43c.s(1, _er), _op_k43c.s(2, _ei))
    _ = (_op_k43c.m(1, 7), _op_k43c.m(2, 7), _op_k43c.m(3, 8), _op_k43c.m(4, 8), _op_k43c.m(7, 9))
_op_k43c.st += 1028; _op_k43c.ctrl += 258
_op_k43u = _OpC(); _op_k43u.lc("C48_inv"); _op_k43u.lc("1/5"); _op_k43u.lc("BETA"); _op_k43u.lc("G0_48_inv"); _op_k43u.ld += 1028 + 514
for _ in range(257):
    _ = (_op_k43u.a(1, 3), _op_k43u.a(2, 4)); _er = _op_k43u.s(1, 3); _ei = _op_k43u.s(2, 4)
    _uzii = _op_k43u.m(7, 5); _p1 = _op_k43u.m(_er, 6); _p2 = _op_k43u.m(_ei, _uzii); _p3 = _op_k43u.m(_op_k43u.a(_er, _ei), _op_k43u.a(6, _uzii))
    _tr = _op_k43u.a(_p1, _op_k43u.m(BETA, _p2)); _ti = _op_k43u.s(_op_k43u.s(_p3, _p1), _p2)
    _ = (_op_k43u.m(_tr, 8), _op_k43u.m(_ti, 8))
    _ = (_op_k43u.m(1, 9), _op_k43u.m(2, 9), _op_k43u.m(3, 10), _op_k43u.m(4, 10), _op_k43u.m(9, 11))
_op_k43u.st += 1028; _op_k43u.ctrl += 258
assert _op_k43c.tot() == 8228 <= 9 * 1028 and _op_k43u.tot() == 8229 <= 9 * 1028
W31 = pow(W32, 2, P); assert pow(W31, 1 << 30, P) == P - 1
assert W31_TBL_BYTES == (1 << 30) * 32 and (1 << 31) * 32 <= H_SUB * 32
assert 3 * 43 * 257 == 33153 and K3_43_257_WORDS * 32 == 2121792 and (W31_TBL_BYTES + K3_43_257_WORDS * 32) <= tbl_bytes

# 11. Kernel Check #4d: Bit-exact 2D_fp X^M - gamma (gamma in {1, -1, i}) over Pallas F_p + metered twist/fold
def _dft_fp(vec, wn):
    n = len(vec); out = [0] * n
    for r in range(n):
        wr = pow(wn, r, P); acc = 0; cur = 1
        for s in range(n): acc = (acc + vec[s] * cur) % P; cur = (cur * wr) % P
        out[r] = acc
    return out
def _mulmod_2d_fp(a, b, n2, B, gamma, meter_twist_fold=False):
    M = n2 * B; assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0
    w4n = prim_root_fp(4 * n2); i4_loc = pow(w4n, n2, P)
    g0 = 1 if gamma == 1 else (pow(w4n, 2, P) if gamma == P - 1 else w4n)
    assert pow(g0, n2, P) == gamma
    wn2 = pow(w4n, 4, P); w2B = prim_root_fp(2 * B)
    inv_n2 = inv_mod(n2); inv_2B = inv_mod(2 * B); g0_p = [pow(g0, s, P) for s in range(n2)]
    op_tw = _OpC(); op_fd = _OpC()
    A_hat = [[0] * B for _ in range(n2)]; B_hat = [[0] * B for _ in range(n2)]
    for t in range(B):
        ta = [op_tw.m(a[s * B + t], g0_p[s]) if gamma != 1 else a[s * B + t] for s in range(n2)]
        tb = [(b[s * B + t] * g0_p[s]) % P for s in range(n2)]
        fa = _dft_fp(ta, wn2); fb = _dft_fp(tb, wn2)
        for r in range(n2): A_hat[r][t] = fa[r]; B_hat[r][t] = fb[r]
    C_hat = [[0] * B for _ in range(n2)]; wn2_i = inv_mod(wn2); w2B_i = inv_mod(w2B)
    for r in range(n2):
        y_r = (g0 * pow(wn2, r, P)) % P
        fa = _dft_fp(A_hat[r] + [0] * B, w2B); fb = _dft_fp(B_hat[r] + [0] * B, w2B)
        cc = [(x * inv_2B) % P for x in _dft_fp([(fa[k] * fb[k]) % P for k in range(2 * B)], w2B_i)]
        for t in range(B): C_hat[r][t] = op_fd.a(cc[t], op_fd.m(y_r, cc[t + B]))
    out = [0] * M; g0_ip = [inv_mod(g0_p[s]) for s in range(n2)]
    for t in range(B):
        col = _dft_fp([C_hat[r][t] for r in range(n2)], wn2_i)
        for s in range(n2): out[s * B + t] = op_tw.m((col[s] * inv_n2) % P, g0_ip[s]) if gamma != 1 else (col[s] * inv_n2) % P
    if meter_twist_fold:
        assert op_tw.mul == (0 if gamma == 1 else 2 * M) and op_fd.mul + op_fd.add == 2 * M
    return out
_r2d = _rand_mod.Random(202618)
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M2 = _n2 * _B; _i4_2 = pow(prim_root_fp(4 * _n2), _n2, P)
    _a2 = [_r2d.randrange(P) for _ in range(_M2)]; _b2 = [_r2d.randrange(P) for _ in range(_M2)]
    for _g in (1, P - 1, _i4_2):
        _ref2 = [0] * _M2
        for i in range(_M2):
            for j in range(_M2):
                k = i + j
                if k < _M2: _ref2[k] = (_ref2[k] + _a2[i] * _b2[j]) % P
                else: _ref2[k - _M2] = (_ref2[k - _M2] + _g * _a2[i] * _b2[j]) % P
        assert _mulmod_2d_fp(_a2, _b2, _n2, _B, _g, True) == _ref2
# Verify gamma = -I4 as well (4-row CRT outer loop X^M - {1, -1, i, -i})
for _n2, _B in ((8, 4), (4, 8), (6, 6)):
    _M2 = _n2 * _B; _i4_2 = pow(prim_root_fp(4 * _n2), _n2, P); _ni4_2 = (-_i4_2) % P
    _a2 = [_r2d.randrange(P) for _ in range(_M2)]; _b2 = [_r2d.randrange(P) for _ in range(_M2)]
    _ref2 = [0] * _M2
    for i in range(_M2):
        for j in range(_M2):
            k = i + j
            if k < _M2: _ref2[k] = (_ref2[k] + _a2[i] * _b2[j]) % P
            else: _ref2[k - _M2] = (_ref2[k - _M2] + _ni4_2 * _a2[i] * _b2[j]) % P
    _w4n_t = prim_root_fp(4 * _n2); _g0_n = pow(_w4n_t, 3, P); assert pow(_g0_n, _n2, P) == _ni4_2
    _wn2_t = pow(_w4n_t, 4, P); _w2B_t = prim_root_fp(2 * _B); _in2_t = inv_mod(_n2); _i2B_t = inv_mod(2 * _B)
    _gp_t = [pow(_g0_n, s, P) for s in range(_n2)]; _gpi_t = [inv_mod(x) for x in _gp_t]
    _Ah_t = [[0] * _B for _ in range(_n2)]; _Bh_t = [[0] * _B for _ in range(_n2)]
    for t in range(_B):
        _fa_t = _dft_fp([(_a2[s * _B + t] * _gp_t[s]) % P for s in range(_n2)], _wn2_t)
        _fb_t = _dft_fp([(_b2[s * _B + t] * _gp_t[s]) % P for s in range(_n2)], _wn2_t)
        for r in range(_n2): _Ah_t[r][t] = _fa_t[r]; _Bh_t[r][t] = _fb_t[r]
    _Ch_t = [[0] * _B for _ in range(_n2)]
    for r in range(_n2):
        _yr_t = (_g0_n * pow(_wn2_t, r, P)) % P
        _fa_t = _dft_fp(_Ah_t[r] + [0] * _B, _w2B_t); _fb_t = _dft_fp(_Bh_t[r] + [0] * _B, _w2B_t)
        _cc_t = [(x * _i2B_t) % P for x in _dft_fp([(_fa_t[k] * _fb_t[k]) % P for k in range(2 * _B)], inv_mod(_w2B_t))]
        for t in range(_B): _Ch_t[r][t] = (_cc_t[t] + _yr_t * _cc_t[t + _B]) % P
    _out_t = [0] * _M2
    for t in range(_B):
        _col_t = _dft_fp([_Ch_t[r][t] for r in range(_n2)], inv_mod(_wn2_t))
        for s in range(_n2): _out_t[s * _B + t] = (_col_t[s] * _in2_t * _gpi_t[s]) % P
    assert _out_t == _ref2
# Deployed j=49..52 divisibility check
for _j2d in range(49, 53):
    _n2d, _Bd = M_info[_j2d][2]
    assert (P - 1) % (4 * _n2d) == 0 and (P - 1) % (2 * _Bd) == 0 and _n2d * _Bd >= (1 << (_j2d - 2))

# 11b. Kernel Check #4e: _OpC metering of ALL 12 linear budgets (6 1D + 3 2D_fp + 3 4-row outer) + Ro fold4 + add_r=8*M (net y_r)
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
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; p0, p1, p2, p3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        e = op.a(p0, p2); o = op.a(p1, p3); e2 = op.s(p0, p2); o2 = op.s(p1, p3)
        r0[k] = op.a(e, o); r1[k] = op.s(e, o); r2[k] = op.a(e2, op.m(i4_val, o2)); op.st += 3
    return r0, r1, r2
def _fold4to2_lin(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; p0, p1, p2, p3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        e = op.a(p0, p2); o = op.a(p1, p3)
        r0[k] = op.a(e, o); r1[k] = op.s(e, o); op.st += 2
    return r0, r1
def _crt3_unwrap3_op(op, i4_val):
    # Exact O(1) 3-coeff CRT3 unwrap: r0: (p_{3M}, p_{3M+1}), r1: p_{3M} (every ld/st/add/sub/mul/ctrl counted!)
    op.ld += 10  # a[0], a[1], b[0], b[1], R1[0][0][0,1], R1[0][1][0,1], R1[1][0][0], R1[1][1][0]
    p0_0 = op.a(op.m(1, 2), op.m(3, 4))
    p0_1 = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
    p1_0 = op.a(op.m(9, 2), op.m(10, 4))
    for _pv in (p0_0, p0_1, p1_0):
        op.ld += 3; c = op.m(i4_val, op.s(11, _pv)); ic = op.m(i4_val, c)
        _ = op.a(12, ic); _ = op.s(13, c); _ = op.s(14, ic); op.st += 4; op.ctrl += 1
def _fold_a4m_op(op):
    # Wrap a[4*M] into a[0] on all 3 rows gamma in {1, -1, i}: X^{4M} = gamma^4 = 1
    op.ld += 1; _ = op.a(1, 2); _ = op.a(1, 3); _ = op.a(1, 4)
def _divmod_deg1_op(r0, r1, Mlen, op):
    # Fused 1-pass deg-1 divmod(r0, r1) on len(r0)=3M+2, len(r1)=3M+1 (worst-case zero-slack)
    assert len(r0) == 3 * Mlen + 2 and len(r1) == 3 * Mlen + 1 and r1[-1] != 0
    op.ld += 4; inv = pow(r1[3 * Mlen], P - 2, P); op.mul += _pow_ops(P - 2)
    q1 = op.m(r0[3 * Mlen + 1], inv)
    q0 = op.m(op.s(r0[3 * Mlen], op.m(q1, r1[3 * Mlen - 1])), inv)
    rem = [0] * (3 * Mlen); prev = 0
    for i in range(3 * Mlen):
        op.ld += 2; cur = r1[i]
        rem[i] = op.s(op.s(r0[i], op.m(q0, cur)), op.m(q1, prev)); op.st += 1; op.ctrl += 1; prev = cur
    op.st += 2
    return [q0, q1], rem
def _crt2_inv_lin(r0, r1, op, Mlen):
    o = [0] * (2 * Mlen)
    for k in range(Mlen): op.ld += 2; o[k] = op.a(r0[k], r1[k]); o[Mlen + k] = op.s(r0[k], r1[k]); op.st += 2
    return o
def _crt4_inv_lin(r0, r1, r2, r3, op, Mlen, neg_i4_val):
    o = [0] * (4 * Mlen)
    for k in range(Mlen):
        op.ld += 4; s0 = op.a(r0[k], r1[k]); d0 = op.s(r0[k], r1[k]); s1 = op.a(r2[k], r3[k]); d1 = op.s(r2[k], r3[k])
        e1 = op.m(neg_i4_val, d1)
        o[k] = op.a(s0, s1); o[Mlen + k] = op.a(d0, e1); o[2 * Mlen + k] = op.s(s0, s1); o[3 * Mlen + k] = op.s(d0, e1); op.st += 4
    return o
_NEG_I4 = (-I4) % P; _INV4 = inv_mod(4)
# (a) Ro 4-row fold (4 entries of length <= 2*M-2)
_Mm_r = 32
_op_ro4 = _OpC(); _op_ro4.lc("I4")
for _ in range(4): _fold4_lin([_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)], _op_ro4, _Mm_r, I4)
assert _op_ro4.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
# (b) 1D Real (j <= 32, M=32): T1_LIN_R (incl. il_r=8*M + add_r=8*M), T2_LIN_R (incl. il_r), OUT_LIN_R (3-row ref), OUT_LIN_4R_R (4-row)
_wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r); _w4Mr = prim_root_fp(4 * _Mm_r)
_g0_r4 = (1, pow(_w4Mr, 2, P), _w4Mr, pow(_w4Mr, 3, P))
def _fwd_1dr(poly, g0):
    pp = poly + [0] * (_Mm_r - len(poly))
    return _dft_fp([(pp[s] * pow(g0, s, P)) % P for s in range(_Mm_r)], _wMr)
def _inv_1dr(spec, g0, sc):
    return [(v * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s, v in enumerate(_dft_fp(spec, _wMri))]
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
_rt1g = []
for _pi in range(2):
    r0, r1, r2 = _rt1[0][_pi], _rt1[1][_pi], _rt1[2][_pi]; o = [0] * (3 * _Mm_r)
    for k in range(_Mm_r):
        _op_rt1.ld += 3; s = _op_rt1.a(r0[k], r1[k]); c1 = _op_rt1.s(r0[k], r1[k]); o1 = _op_rt1.a(c1, c1)
        d = _op_rt1.s(r2[k], _op_rt1.m(I4, c1)); o[k] = _op_rt1.a(s, d); o[_Mm_r + k] = o1; o[2 * _Mm_r + k] = _op_rt1.s(s, d); _op_rt1.st += 3
    _rt1g.append(o)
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
_op_ro4_rf = _OpC(); _op_ro4_rf.lc('I4')
_Rof_r4 = [[_fold4_lin(_Ro_r[r][c], _op_ro4_rf, _Mm_r, I4) for c in range(2)] for r in range(2)]; assert _op_ro4_rf.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r; _res_r4 = []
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
# (c) 1D Hermitian (j = 33..48, M = 86 = 2*43, 43 full complex slots >= 2 real + 42 complex): T1_LIN_H (incl. il_h + add_r), T2_LIN_H, OUT_LIN_H, OUT_LIN_4R_H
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
    _h_met[_lbl] = ((_oh1.tot() + _il_h + _oh_addr.tot()) / _Mh, (_oh2.tot() + _il_h) / _Mh, (_oh1.tot() + _oh_ov.tot()) / _Mh, _oh4.tot() / _Mh)
# (d) 2D_fp (j = 49..52): add_r=8*M inside _op_t1, net y_r ld+st (excluding 2*M add+mul already billed in ii), 3-row & 4-row outer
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
        fa = _dft_fp([(p[s * _Bm + t] * gp[s]) % P for s in range(_n2m)], _wn2m)
        for r in range(_n2m): ah[r][t] = fa[r]
    return [_dft_fp(ah[r] + [0] * _Bm, _w2Bm) for r in range(_n2m)]
def _inv2m(ntt, g0, op_yr, sc):
    gpi = [pow(g0, P - 1 - s, P) for s in range(_n2m)]; ch = [[0] * _Bm for _ in range(_n2m)]
    for r in range(_n2m):
        yr = (g0 * pow(_wn2m, r, P)) % P
        cc = [(x * _i2Bm) % P for x in _dft_fp(ntt[r], _w2Bmi)]
        for t in range(_Bm): op_yr.ld += 2; ch[r][t] = op_yr.a(cc[t], op_yr.m(yr, cc[t + _Bm])); op_yr.st += 1
    out = [0] * _Mm
    for t in range(_Bm):
        col = _dft_fp([ch[r][t] for r in range(_n2m)], _wn2mi)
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
_t1g = []
for _pi in range(2):
    r0, r1, r2 = _t1r[0][_pi], _t1r[1][_pi], _t1r[2][_pi]; o = [0] * (3 * _Mm)
    for k in range(_Mm):
        _op_t1.ld += 3; s = _op_t1.a(r0[k], r1[k]); c1 = _op_t1.s(r0[k], r1[k]); o1 = _op_t1.a(c1, c1)
        d = _op_t1.s(r2[k], _op_t1.m(_I4m, c1)); o[k] = _op_t1.a(s, d); o[_Mm + k] = o1; o[2 * _Mm + k] = _op_t1.s(s, d); _op_t1.st += 3
    _t1g.append(o)
    _p0, _p1 = _pmul_p(_M1m[_pi][0], _am), _pmul_p(_M1m[_pi][1], _bm)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm)]
# Explicitly charge add_r = 8*M (X^{s1} * r0t, r1t) inside _op_t1; deduct ONLY the 2*M add+mul per poly/row already billed inside ii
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
# 2D_fp 4-row outer loop (exact CRT4 roundtrip mod X^M - {1, -1, I4, -I4})
_op_o4 = _OpC(); _op_o4.lc("I4"); _op_o4.lc("-I4"); _op_yr4 = _OpC()
_af4 = _fold4_lin(_am, _op_o4, _Mm, _I4m); _bf4 = _fold4_lin(_bm, _op_o4, _Mm, _I4m)
_op_ro4_2d_rf = _OpC(); _op_ro4_2d_rf.lc('I4')
_Rofm = [[_fold4_lin(_Rom[r][c], _op_ro4_2d_rf, _Mm, _I4m) for c in range(2)] for r in range(2)]; assert _op_ro4_2d_rf.tot() == 44 * _Mm + 1 <= RO_FOLD4_COEF * _Mm; _o4r = []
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

# (e) Moller pure-matrix HGCD (moller3: 4M->M 3-row fold + a[4M] wrap + exact O(1) 3-coeff CRT3 unwrap),
#     M-1 (fused deg-1 divmod(3M+1, 3M) + in-place NTT Q*R1 w/ deg(R1q)==M), & outer 2row_top (mod X^{2M}-1) budgets
_op_mr1 = _OpC(); _op_mr1.lc("I4")
_fold4to3_lin([1] * (4 * _Mm_r - 3), _op_mr1, _Mm_r, I4); _fold4to3_lin([1] * (4 * _Mm_r - 3), _op_mr1, _Mm_r, I4); _fold_a4m_op(_op_mr1)
for _ in range(3 * _Mm_r): _op_mr1.ld += 6; _ = _op_mr1.a(_op_mr1.m(1, 2), _op_mr1.m(3, 4)); _ = _op_mr1.a(_op_mr1.m(5, 6), _op_mr1.m(7, 8)); _op_mr1.st += 2
for _ in range(2 * _Mm_r):
    _op_mr1.ld += 3; _s = _op_mr1.a(1, 2); _c1 = _op_mr1.s(1, 2); _ = _op_mr1.a(_c1, _c1)
    _d = _op_mr1.s(3, _op_mr1.m(I4, _c1)); _ = _op_mr1.a(_s, _d); _ = _op_mr1.s(_s, _d); _op_mr1.st += 3
_op_uw = _OpC(); _crt3_unwrap3_op(_op_uw, I4); assert _op_uw.tot() == 65
_crt3_unwrap3_op(_op_mr1, I4)
assert _op_mr1.tot() + _il_r == 106 * _Mm_r + 70 <= T1_LIN_R * _Mm_r
_op_top_r = _OpC()
_fold4to2_lin([1] * (4 * _Mm_r - 3), _op_top_r, _Mm_r); _fold4to2_lin([1] * (4 * _Mm_r - 3), _op_top_r, _Mm_r)
for _ in range(2 * _Mm_r): _op_top_r.ld += 6; _ = _op_top_r.a(_op_top_r.m(1, 2), _op_top_r.m(3, 4)); _ = _op_top_r.a(_op_top_r.m(5, 6), _op_top_r.m(7, 8)); _op_top_r.st += 2
for _ in range(2): _crt2_inv_lin([1] * _Mm_r, [2] * _Mm_r, _op_top_r, _Mm_r)
assert _op_top_r.tot() == 60 * _Mm_r <= TOP_LIN_R * _Mm_r
_t1_h_mol = {}; _t2_h_slack = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _omh = _OpC(); _omh.lc("I4"); _omh.lc("BETA")
    _fold4to3_lin([1] * (4 * _Mh - 3), _omh, _Mh, I4); _fold4to3_lin([1] * (4 * _Mh - 3), _omh, _Mh, I4); _fold_a4m_op(_omh)
    for _ in range(3 * (_Mh // 2)):
        _omh.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _omh); _t01 = _mfn((7, 8), (3, 4), _omh); _ = (_omh.a(_t00[0], _t01[0]), _omh.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _omh); _t11 = _mfn((11, 12), (3, 4), _omh); _ = (_omh.a(_t10[0], _t11[0]), _omh.a(_t10[1], _t11[1]))
        _omh.st += 4
    for _ in range(2 * _Mh):
        _omh.ld += 3; _s = _omh.a(1, 2); _c1 = _omh.s(1, 2); _ = _omh.a(_c1, _c1)
        _d = _omh.s(3, _omh.m(I4, _c1)); _ = _omh.a(_s, _d); _ = _omh.s(_s, _d); _omh.st += 3
    _crt3_unwrap3_op(_omh, I4)
    assert _omh.tot() + 8 * _Mh <= T1_LIN_H * _Mh
    _t1_h_mol[_lbl] = round((_omh.tot() + 8 * _Mh) / _Mh, 4)
    _oth = _OpC(); _oth.lc("BETA")
    _fold4to2_lin([1] * (4 * _Mh - 3), _oth, _Mh); _fold4to2_lin([1] * (4 * _Mh - 3), _oth, _Mh)
    for _ in range(2 * (_Mh // 2)):
        _oth.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oth); _t01 = _mfn((7, 8), (3, 4), _oth); _ = (_oth.a(_t00[0], _t01[0]), _oth.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oth); _t11 = _mfn((11, 12), (3, 4), _oth); _ = (_oth.a(_t10[0], _t11[0]), _oth.a(_t10[1], _t11[1]))
        _oth.st += 4
    for _ in range(2): _crt2_inv_lin([1] * _Mh, [2] * _Mh, _oth, _Mh)
    assert _oth.tot() <= TOP_LIN_H * _Mh
    _t2_h_slack[_lbl] = T2_LIN_H - _h_met[_lbl][1]
_op_m2t1 = _OpC(); _op_m2t1.lc("I4")
_fold4to3_lin([1] * (4 * _Mm - 3), _op_m2t1, _Mm, _I4m); _fold4to3_lin([1] * (4 * _Mm - 3), _op_m2t1, _Mm, _I4m); _fold_a4m_op(_op_m2t1)
for _ in range(3 * 2 * _Mm): _op_m2t1.ld += 6; _ = _op_m2t1.a(_op_m2t1.m(1, 2), _op_m2t1.m(3, 4)); _ = _op_m2t1.a(_op_m2t1.m(5, 6), _op_m2t1.m(7, 8)); _op_m2t1.st += 2
for _ in range(2 * _Mm):
    _op_m2t1.ld += 3; _s = _op_m2t1.a(1, 2); _c1 = _op_m2t1.s(1, 2); _ = _op_m2t1.a(_c1, _c1)
    _d = _op_m2t1.s(3, _op_m2t1.m(_I4m, _c1)); _ = _op_m2t1.a(_s, _d); _ = _op_m2t1.s(_s, _d); _op_m2t1.st += 3
_crt3_unwrap3_op(_op_m2t1, _I4m)
_m2t1_tot = _op_m2t1.tot() + 18 * _Mm  # incl. yr1 ld+st (18*M); 12*M add+mul already billed in ii
assert _m2t1_tot == 158 * _Mm + 70 <= T1_LIN_2D * _Mm
_op_m2top = _OpC()
_fold4to2_lin([1] * (4 * _Mm - 3), _op_m2top, _Mm); _fold4to2_lin([1] * (4 * _Mm - 3), _op_m2top, _Mm)
for _ in range(2 * 2 * _Mm): _op_m2top.ld += 6; _ = _op_m2top.a(_op_m2top.m(1, 2), _op_m2top.m(3, 4)); _ = _op_m2top.a(_op_m2top.m(5, 6), _op_m2top.m(7, 8)); _op_m2top.st += 2
for _ in range(2): _crt2_inv_lin([1] * _Mm, [2] * _Mm, _op_m2top, _Mm)
_m2top_tot = _op_m2top.tot() + 12 * _Mm  # incl. yr ld+st (12*M); 8*M add+mul already billed in ii
assert _m2top_tot == 100 * _Mm <= TOP_LIN_2D * _Mm
# M-1: Bit-exact fused deg-1 divmod(3M+1, 3M) + bit-exact in-place NTT Q*R1 (incl. deg(R1q)==M wrap mod X^M-{1,-1})
_r1_dm = [_r2d.randrange(P) for _ in range(3 * _Mm_r)] + [_r2d.randrange(1, P)]
_q_dm_t = [_r2d.randrange(P), _r2d.randrange(1, P)]; _rem_dm_t = [_r2d.randrange(P) for _ in range(3 * _Mm_r)]
_r0_dm = _rem_dm_t + [0, 0]
for _ii_d, _bv_d in enumerate(_r1_dm):
    _r0_dm[_ii_d] = (_r0_dm[_ii_d] + _q_dm_t[0] * _bv_d) % P; _r0_dm[_ii_d + 1] = (_r0_dm[_ii_d + 1] + _q_dm_t[1] * _bv_d) % P
_op_dm = _OpC(); _qg_dm, _rg_dm = _divmod_deg1_op(_r0_dm, _r1_dm, _Mm_r, _op_dm)
assert _qg_dm == _q_dm_t and _rg_dm == _rem_dm_t
_dm_fixed = _op_dm.tot() - 24 * _Mm_r; assert _dm_fixed == 340
_R1_q = [[[_r2d.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_nq_dm = [(-_q_dm_t[0]) % P, (-_q_dm_t[1]) % P]
_R1q_ref = [_R1_q[1], [[((_R1_q[0][c][k] if k < _Mm_r else 0) + _pmul_p(_nq_dm, _R1_q[1][c])[k]) % P for k in range(_Mm_r + 1)] for c in range(2)]]
assert _R1q_ref[1][0][_Mm_r] != 0
_op_qr1_r = _OpC(); _op_qr1_r.ld += 2; _nq0_o = _op_qr1_r.n(_q_dm_t[0]); _nq1_o = _op_qr1_r.n(_q_dm_t[1])
for _g0_q in _g0_r4[:2]:
    _me_q = [[_fwd_1dr(_R1_q[r][c], _g0_q) for c in range(2)] for r in range(2)]
    _o_q = [[0] * _Mm_r for _ in range(2)]; _wt_q = _g0_q
    for _t_q in range(_Mm_r):
        _op_qr1_r.ld += 4; _nqt = _op_qr1_r.a(_nq0_o, _op_qr1_r.m(_nq1_o, _wt_q))
        _o_q[0][_t_q] = _op_qr1_r.a(_me_q[0][0][_t_q], _op_qr1_r.m(_nqt, _me_q[1][0][_t_q]))
        _o_q[1][_t_q] = _op_qr1_r.a(_me_q[0][1][_t_q], _op_qr1_r.m(_nqt, _me_q[1][1][_t_q]))
        _wt_q = _op_qr1_r.m(_wt_q, _wMr); _op_qr1_r.st += 2; _op_qr1_r.ctrl += 1
    _gam_q = pow(_g0_q, _Mm_r, P)
    for _c_q in range(2):
        _wp_q = _R1q_ref[1][_c_q][:_Mm_r]; _wp_q[0] = (_wp_q[0] + _gam_q * _R1q_ref[1][_c_q][_Mm_r]) % P
        assert _o_q[_c_q] == _fwd_1dr(_wp_q, _g0_q)
assert _op_qr1_r.tot() == 28 * _Mm_r + 4 and _op_dm.tot() + _op_qr1_r.tot() == 2008 <= 64 * _Mm_r
_qr1_h_coef = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oqh = _OpC(); _oqh.lc("BETA"); _oqh.ld += 2; _ = _oqh.n(1); _ = _oqh.n(2)
    for _ in range(2 * (_Mh // 2)):
        _oqh.ld += 8; _tnq = (_oqh.a(1, _oqh.m(2, 3)), _oqh.m(2, 4))
        _p0 = _mfn(_tnq, (5, 6), _oqh); _ = (_oqh.a(7, _p0[0]), _oqh.a(8, _p0[1]))
        _p1 = _mfn(_tnq, (9, 10), _oqh); _ = (_oqh.a(11, _p1[0]), _oqh.a(12, _p1[1]))
        _ = _mfn((3, 4), (13, 14), _oqh); _oqh.st += 4; _oqh.ctrl += 1
    _qr1_h_coef[_lbl] = (_oqh.tot() - 5) // _Mh
    assert _oqh.tot() == _qr1_h_coef[_lbl] * _Mh + 5
assert _qr1_h_coef == {"4m": 41, "3m": 47}
_op_qr1_2d = _OpC(); _op_qr1_2d.ld += 2; _ = _op_qr1_2d.n(1); _ = _op_qr1_2d.n(2)
for _ in range(2 * 2 * _Mm):
    _op_qr1_2d.ld += 4; _nq = _op_qr1_2d.a(1, _op_qr1_2d.m(2, 3))
    _ = _op_qr1_2d.a(4, _op_qr1_2d.m(_nq, 5)); _ = _op_qr1_2d.a(6, _op_qr1_2d.m(_nq, 7))
    _ = _op_qr1_2d.m(3, 8); _op_qr1_2d.st += 2; _op_qr1_2d.ctrl += 1
assert _op_qr1_2d.tot() == 56 * _Mm + 4
# Assert M_info[j] slack (j=34..48) and M-1 divmod+QR1 fit inside 32*(1<<(j-1)) + T2_LIN slack across ALL j=8..52!
for _jj in range(8, J_MAX + 1):
    _Mj = M_info[_jj][0]; _ndj = 1 << (_jj - 2); _base_dm = 32 * (1 << (_jj - 1))
    if _jj <= 33 or _jj >= 49: assert _Mj == _ndj
    else: assert (3 * _Mj - 1) >= (3 * _ndj + 1) and (4 * _Mj) >= (4 * _ndj + 1)
    if _jj <= 32: assert 52 * _Mj + _dm_fixed + 4 <= _base_dm + (T2_LIN_R - 80) * _Mj
    elif _jj <= 48:
        assert (24 + _qr1_h_coef["4m"]) * _Mj + _dm_fixed + 5 <= _base_dm + _t2_h_slack["4m"] * _Mj
        assert (24 + _qr1_h_coef["3m"]) * _Mj + _dm_fixed + 5 <= _base_dm + _t2_h_slack["3m"] * _Mj
    else: assert 80 * _Mj + _dm_fixed + 4 <= _base_dm + (T2_LIN_2D - 144) * _Mj
# MAJOR-A (Bodelizahl) derived base-case leaf nd[7] = 196,608 receipt (4.2131% of ROW_D, 1.6155% of N_MAX):
_mult_j7, _d_j7 = 0, M_DEG
while _d_j7 > 256:
    _jj7 = min(J_MAX, _d_j7.bit_length() - 1); _mult_j7 += 1 << (_jj7 - 7); _d_j7 -= (1 << (_jj7 - 1)) - 2
assert _mult_j7 * node_D[7] == 91552734374999752704
# (a) Exact worst-case deg-1 base-case Euclid formula (n_in=128, 64 steps, conservative inv_mod=381 >= 330 P-2, 7 ops/coeff)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98208 <= node_D[7]
# (b) Executed _OpC-metered base-case Euclid sweep over n_in in (64, 100, 120, 126, 127, 128) x 6 random inputs
def _meter_base_euclid_j7(a_in, b_in, n_in):
    da, kt = len(a_in) - 1, n_in // 2
    r0, r1 = list(a_in), list(b_in); op = _OpC(); op.st += 4; steps = 0
    while len(r1) > 1 or r1[0] != 0:
        while len(r1) > 1 and r1[-1] == 0: r1.pop()
        if len(r1) == 1 and r1[0] == 0: break
        if len(r1) - 1 <= da - kt: break
        op.ctrl += 2; _dr = (len(r0) - 1) - (len(r1) - 1); assert _dr <= 1
        if _dr != 1: break
        op.ld += 4; _iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1
        _q1 = op.m(r0[-1], _iv); _q0 = op.m(op.s(r0[-2], op.m(_q1, r1[-2])), _iv)
        _rem = [0] * (len(r1) - 1); _prev = 0
        for _ii in range(len(r1) - 1):
            op.ld += 2; _cur = r1[_ii]
            _rem[_ii] = op.s(op.s(r0[_ii], op.m(_q0, _cur)), op.m(_q1, _prev)); op.st += 1; op.ctrl += 1; _prev = _cur
        op.st += 2
        while len(_rem) > 1 and _rem[-1] == 0: _rem.pop()
        for _rc_i in (0, 1):
            op.ld += 2 * (steps + 2); op.mul += 2 * (steps + 2); op.add += 2 * (steps + 2); op.st += steps + 2
        r0, r1 = r1, _rem; steps += 1
    return op.tot(), steps
_b7_rng = _rand_mod.Random(180707); _b7_emp_max = 0
for _nb7 in (64, 100, 120, 126, 127, 128):
    for _ in range(6):
        _ab7 = [_b7_rng.randrange(P) for _ in range(_nb7)] + [1]
        _bb7 = [_b7_rng.randrange(P) for _ in range(_nb7 - 1)] + [1]
        _ops7, _ = _meter_base_euclid_j7(_ab7, _bb7, _nb7)
        _b7_emp_max = max(_b7_emp_max, _ops7)
# (c) Conservative 10-ops/coeff worst-case envelope incl. full 4-entry Rm (still strictly <= 196,608!)
_b7_env10 = 4 + sum(10 + 381 + 1 + 13 + 10 * (128 - _st) + 4 * (10 * (_st + 2) + 4) for _st in range(64))
assert _b7_emp_max <= node_D[7] and _b7_env10 == 174468 <= node_D[7]

# 12. Kernel Check #5: Metered sparse r3 (all 6 patterns) + GT 9/12 V^H D V end-to-end w/ online 3x3 V_inv (Lx=192 & 1,536)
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
_rng_gt = _rand_mod.Random(91218)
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
    n = len(mat); A = [list(mat[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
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
for _a2, _Kin, _step_chk in ((6, 72, 1), (9, 576, 9)):
    _Lx = 3 << _a2; _unit = 1 << (_a2 - 2); _mk = 9; _Mact = _mk * _unit; _nd = 3
    assert _Mact >= 2 * _Kin - 1 and (_a2 < 9 or (_unit == 128 and _Mact % 128 == 0))
    _wL = prim_root_fp(_Lx); _w12 = pow(_wL, _unit, P); _wu = pow(_wL, 12, P); _iu = inv_mod(_unit)
    _V3 = [[pow(_w12, ((_mk + i) * (_mk + q)) % 12, P) for i in range(_nd)] for q in range(_nd)]
    _V3i = _gauss_inv(_V3)
    for i in range(_nd):
        for j in range(_nd): assert sum(_V3[i][k] * _V3i[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_gt.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_gt.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht)); _Hh = _fft_gt(_hp, _wL, False)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2_gt([_Hh[(_mk + q) + 12 * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_V3i[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_gt(_cf, _wL, False)]
    assert sum(1 for k in range(_Lx) if (k % 12) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_gt(_x + [0] * (_Lx - _Kin), _wL, False)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % 12) < _mk else 0 for k in range(_Lx)]
    _yg = _fft_gt(_Yh, inv_mod(_wL), False)
    for r in range(0, _Kin, _step_chk):
        _ref = sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P
        assert _yg[r + _Kin - 1] == _ref

# 13. Kernel Check #6: Step-1 C2N identity, nonvanishing + f_D_r18, ABORT guard, OpMeter
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
from verifier.poseidon import digest as _ref_digest_fn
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
pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
M1_toy = [1]
for y in pts_o1: M1_toy = poly_mul_p(M1_toy, [(-y) % P, 1])
g_toy = [(73*i*i + 19*i + 5) % P for i in range(10)] + [1]
q0_toy, M1_star = poly_divmod_p(M1_toy, g_toy)
qv_toy, R0_star = poly_divmod_p([0] * 4 + M1_star, g_toy)
_, R0_ref = poly_divmod_p([0] * 4 + M1_toy, g_toy)
assert R0_star == R0_ref
for y in pts_o1:
    assert poly_eval_p(R0_ref, y) == (-((pow(y, 4, P) * poly_eval_p(q0_toy, y) + poly_eval_p(qv_toy, y)) % P) * poly_eval_p(g_toy, y)) % P

def _poly_divmod_toy(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    b = list(b)
    while len(b) > 1 and b[-1] == 0: b.pop()
    db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    q = [0] * (len(a) - db); ib = pow(b[-1], P - 2, P)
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

# 14. Kernel Check #7: F-COST-LOADS(18) = 141 200/200 parity vs real verifier/poseidon.py:digest(..., 18) & OpMeter
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
_const_payload = json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r18": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "fb5f880d86bb430801a4c776676755a80d3ed7123fb8a49d23103fdd87f6b515"
def _mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def _mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def _i2(B):
    iv = inv_mod((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]
_c0, _c1 = _RC[0], _RC[1]
_C0 = pow((1 << 65) + _c0[2], 5, P)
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
assert _hom[0] == 0x25c9aa58a3ad0038c573a084c0d6c6fb4fd57348bd1aeed83e5f0777ac1ffc80 != 0
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * _hom[0]) % P, 1 << 31, P)) % P != 0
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
assert _OS == 0x8173ea4d95c6bbc95679fd1b6e438b367c331d56ab36cd4c8f35d3ee5b15775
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
_rng_l = _rand_mod.Random(18002026)
for _ in range(200):
    _W = _rng_l.randrange(P)
    _vL, _na, _nm, _nl = _eval_L_counted(_W)
    _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du*_tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (140, 213, 141) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 141 and len(set(_L_lits)) == 133 and all(x not in (0, 1) for x in _L_lits)
_wop = _OpC(); _wop.ld += 2; _wop.add += 3; _wop.lc("OS/(2*fD)")
_wop.ld += 1; _wop.mul += 3; _wop.st += 1; _wop.mul += 2; _wop.st += 1; _wop.ctrl += 4
assert _wop.tot() == 18 <= 2 * 29 + 8 == 66 and L_OPS + L_LOADS + 2 <= L_OPS + L_LOADS + 29

# 15. Kernel Check #8: Instrumented recursive 3-row hgcd3 batch-width check (H-BATCH-2) & Reg-Cap Assertions
_i4_h = I4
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
assert 12 + 3 + 2 + 1 + 10 + 8 == 36 <= 256       # GT 9/12 Pass 0 (all 5 twist/step pairs resident)
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 63 + 4 == 195 <= 256               # Rader-257 strict 2-pass
assert 43 + 42 + 10 == 95 <= 256                # Rader-43
assert 128 + 127 + 1 == 256 <= 256              # col_pass_ops k=7 (streamed Q or cnt=1)
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 141 + 15 <= 256                          # eval_L_r18 resident bound
# Verify Moller pure-matrix HGCD with exact M_j = M_info[j][0] (NO _pick_Mr_m doubling!), exact O(1) 3-coeff CRT3 unwrap
# (r0: X^{3M}, X^{3M+1}; r1: X^{3M}), a[4M] wrap (gamma^4=1), R1q[M] wrap, depths d=0,1,2,3 (j=8,9,10), & symbolic j=8..52!
def _mul3_full_h(a, b, M):
    for _al in (1, P - 1, _i4_h): assert pow(_al, 4, P) == 1  # X^{4M} = gamma^4 = 1 folds a[4M] into a[0]
    r0, r1, r2 = _mulmod_h(a, b, M, 1), _mulmod_h(a, b, M, P - 1), _mulmod_h(a, b, M, _i4_h)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - _i4_h * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return o
def _coeff_at_h(p, q, idx):
    acc = 0
    for u in range(max(0, idx - len(q) + 1), min(len(p), idx + 1)): acc = (acc + p[u] * q[idx - u]) % P
    return acc
def _check_pre_crt3_deg(d0_est, d1_est):
    if d1_est >= 0 and d0_est - d1_est > 1:
        _mlog["aborts_pre_crt3"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, log, j_lvl=None, depth=0, chk_q=True, j_root=None):
    da, kt = _pdeg_h(a), n_in // 2
    if j_root is None and j_lvl is not None: j_root = j_lvl
    if j_root is not None and j_lvl is not None: assert depth == j_root - j_lvl
    if depth in (0, 1, 2, 3): log["depths_hit"].add(depth)
    if n_in <= 16 or (j_lvl is not None and j_lvl <= 7) or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if chk_q and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                log["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _poly_divmod_toy(r0, r1)
            if chk_q and _pdeg_h(q) > 1:
                log["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if chk_q and d1_b >= 0 and d0_b - d1_b > 1:
            log["aborts_base"] += 1; log["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    assert j_lvl is not None and j_lvl in M_info
    s1 = max(0, da - kt); Mr = M_info[j_lvl][0]
    log["max_depth"] = max(log["max_depth"], depth)
    if depth in (0, 1, 2, 3): log["rec_depths"].add(depth)
    if len(a) == 4 * Mr + 1: log["len_a_4m1"] += 1
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, log, j_lvl - 1, depth + 1, chk_q, j_root)
    if R1 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1): return "ABORT", -1, -1
    r0 = [(x + y) % P for x, y in zip(_mul3_full_h(R1[0][0], a, Mr), _mul3_full_h(R1[0][1], b, Mr))]
    r1 = [(x + y) % P for x, y in zip(_mul3_full_h(R1[1][0], a, Mr), _mul3_full_h(R1[1][1], b, Mr))]
    # Exact O(1) 3-coeff CRT3 unwrap mod X^{3M} - i*X^{2M} - X^M + i (r0: X^{3M}, X^{3M+1}; r1: X^{3M})
    _p0_0 = (R1[0][0][0] * a[0] + R1[0][1][0] * b[0]) % P
    _p0_1 = ((R1[0][0][0] * a[1] if len(a) > 1 else 0) + (R1[0][0][1] * a[0] if len(R1[0][0]) > 1 else 0) + (R1[0][1][0] * b[1] if len(b) > 1 else 0) + (R1[0][1][1] * b[0] if len(R1[0][1]) > 1 else 0)) % P
    _p1_0 = (R1[1][0][0] * a[0] + R1[1][1][0] * b[0]) % P
    c0_0 = (_i4_h * (r0[0] - _p0_0)) % P
    c0_1 = (_i4_h * (r0[1] - _p0_1)) % P
    c1_0 = (_i4_h * (r1[0] - _p1_0)) % P
    assert c0_0 == (_coeff_at_h(R1[0][0], a, 3 * Mr) + _coeff_at_h(R1[0][1], b, 3 * Mr)) % P
    assert c0_1 == (_coeff_at_h(R1[0][0], a, 3 * Mr + 1) + _coeff_at_h(R1[0][1], b, 3 * Mr + 1)) % P
    assert c1_0 == (_coeff_at_h(R1[1][0], a, 3 * Mr) + _coeff_at_h(R1[1][1], b, 3 * Mr)) % P
    if c0_0:
        log["c0_top0"] += 1
        r0[0] = (r0[0] + _i4_h * c0_0) % P; r0[Mr] = (r0[Mr] - c0_0) % P; r0[2 * Mr] = (r0[2 * Mr] - _i4_h * c0_0) % P
    if c0_1:
        log["c0_top1"] += 1
        r0[1] = (r0[1] + _i4_h * c0_1) % P; r0[Mr + 1] = (r0[Mr + 1] - c0_1) % P; r0[2 * Mr + 1] = (r0[2 * Mr + 1] - _i4_h * c0_1) % P
    r0 = _ptrim_h(r0 + [c0_0, c0_1])
    if c1_0:
        log["c1_top0"] += 1
        r1[0] = (r1[0] + _i4_h * c1_0) % P; r1[Mr] = (r1[Mr] - c1_0) % P; r1[2 * Mr] = (r1[2 * Mr] - _i4_h * c1_0) % P
    r1 = _ptrim_h(r1 + [c1_0])
    assert r0 == _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b)) and r1 == _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    assert d0 <= 3 * Mr + 1 and d1 <= 3 * Mr
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1: return "ABORT", -1, -1
    q, rem = _poly_divmod_toy(r0, r1)
    if chk_q and _pdeg_h(q) > 1: return "ABORT", -1, -1
    nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1 = [[_padd_h(_mul2_h(Q[i][0], R1[0][j], Mr), _mul2_h(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if max(_pdeg_h(R1[i][j]) for i in (0, 1) for j in (0, 1)) == Mr: log["r1q_deg_m"] += 1
    r0, r1 = r1, rem
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1:
            log["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        log["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, log, j_lvl - 1, depth + 1, chk_q, j_root)
    if R2 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1): return "ABORT", -1, -1
    Ro = [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    return Ro, s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)
def _mul4_h(u, v, M):
    r0, r1, r2, r3 = _mulmod_h(u, v, M, 1), _mulmod_h(u, v, M, P - 1), _mulmod_h(u, v, M, _i4_h), _mulmod_h(u, v, M, (-_i4_h) % P)
    o = [0] * (4 * M); _ni4 = (-_i4_h) % P; _i4v = inv_mod(4)
    for k in range(M):
        s0, d0 = (r0[k] + r1[k]) % P, (r0[k] - r1[k]) % P
        s1, d1 = (r2[k] + r3[k]) % P, (r2[k] - r3[k]) % P
        e1 = (_ni4 * d1) % P
        o[k] = ((s0 + s1) * _i4v) % P; o[M + k] = ((d0 + e1) * _i4v) % P; o[2 * M + k] = ((s0 - s1) * _i4v) % P; o[3 * M + k] = ((d0 - e1) * _i4v) % P
    return _ptrim_h(o)
_mlog = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "len_a_4m1": 0, "r1q_deg_m": 0, "max_depth": 0, "depths_hit": set(), "rec_depths": set(), "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0}
_rng_m = _rand_mod.Random(181308)
# Non-vacuous direct unit tests for ALL 4 ABORT guard classes (MAJOR-1 Abbruchgspangst):
_r1_be = [_rng_m.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rng_m.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, _mlog, 7, 0) == ("ABORT", -1, -1) and _mlog["aborts_base_exit"] == 1
_r1t_e = [_rng_m.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, _mlog, 8, 0) == ("ABORT", -1, -1) and _mlog["aborts_post_midq_early"] == 1
_r1t_p = [_rng_m.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, _mlog, 8, 0) == ("ABORT", -1, -1) and _mlog["aborts_post_midq"] == 1
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args, **kwargs): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rng_m.randrange(P) for _ in range(252)] + [1], [_rng_m.randrange(P) for _ in range(251)] + [1], 252, _mlog, 8, 0) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _mlog["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99) is False
for _jm in (8, 9, 10):
    _Mm_t = M_info[_jm][0]; _km = 2 * _Mm_t - 2; _seen_cases = set()
    for _nin_t, _jcall in ((2 * _km, _jm), (_km, _jm - 1), ((1 << _jm) - 1, _jm), (1 << _jm, _jm), (4 * _Mm_t, _jm)):
        if _jcall < 8 or (_nin_t, _jcall) in _seen_cases: continue
        _seen_cases.add((_nin_t, _jcall))
        _am_t = [_rng_m.randrange(P) for _ in range(_nin_t)] + [1]
        _bm_t = [_rng_m.randrange(P) for _ in range(_nin_t - 1)] + [1]
        _Rmol, _d0mol, _d1mol = _hgcd3_moller(_am_t, _bm_t, _nin_t, _mlog, _jcall, 0)
        assert _Rmol != "ABORT" and (_d1mol < 0 or _d0mol - _d1mol <= 1)
        _Rref, _r0ref, _r1ref = _hgcd3_h(_am_t, _bm_t, _nin_t, {k: [] for k in _BATCH_MIN} | {"tree_shapes": set()})
        assert _Rmol == _Rref
        assert _padd_h(_pmul_h(_Rmol[0][0], _am_t), _pmul_h(_Rmol[0][1], _bm_t)) == _r0ref
        assert _padd_h(_pmul_h(_Rmol[1][0], _am_t), _pmul_h(_Rmol[1][1], _bm_t)) == _r1ref
        if _nin_t == 2 * _km:  # outer window: 2row_top mod (X^{2M}-1) exact (< 2*M)
            _Mm_c = M_info[_jcall][0]
            assert _pdeg_h(_r0ref) < 2 * _Mm_c and _pdeg_h(_r1ref) < 2 * _Mm_c
            assert _padd_h(_mul2_h(_Rmol[0][0], _am_t, _Mm_c), _mul2_h(_Rmol[0][1], _bm_t, _Mm_c)) == _r0ref
            assert _padd_h(_mul2_h(_Rmol[1][0], _am_t, _Mm_c), _mul2_h(_Rmol[1][1], _bm_t, _Mm_c)) == _r1ref
assert _mlog["c0_top0"] > 0 and _mlog["c0_top1"] > 0 and _mlog["c1_top0"] > 0
assert _mlog["len_a_4m1"] > 0 and _mlog["r1q_deg_m"] > 0 and {0, 1, 2}.issubset(_mlog["rec_depths"]) and {0, 1, 2, 3}.issubset(_mlog["depths_hit"])
# Symbolic outer j=52 induction: max_nin_at[j] <= 2^j <= 4*M_j for j=8..52 and j=7 leaf gets n_in <= 128
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert _max_nin[8] // 2 <= 128
# Quantified Schlupfzahli exposure walk across all 80 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias = M_DEG, 0, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_info[_sw_j][0] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert _sw_tot == n_win == 80 and _sw_tight == 59 and _sw_alias == 0
# Schwelleschluepfer backwards-ladder test (j=8, M=64, deg(a)=2k, deg(b)=2k-1, deg(q_cross)=2):
_Ms, _ks = 64, 126
_r_prev, _r_cur = [0], [1]
for _qd in [1] * _ks + [2] + [1] * (_ks - 2):
    _qc = [_rng_m.randrange(P) for _ in range(_qd)] + [1]
    _r_next = _padd_h(_pmul_h(_qc, _r_cur), _r_prev); _r_prev, _r_cur = _r_cur, _r_next
_as, _bs = _r_cur, _r_prev
assert _pdeg_h(_as) == 2 * _ks and _pdeg_h(_bs) == 2 * _ks - 1
_ab_be_before = _mlog["aborts_base_exit"]
assert _hgcd3_moller(_as, _bs, 2 * _ks, _mlog, 8, 0, True) == ("ABORT", -1, -1)
assert _mlog["aborts_base_exit"] == _ab_be_before + 1
_Rsw, _, _ = _hgcd3_moller(_as, _bs, 2 * _ks, _mlog, 8, 0, False)
_r0sw = _padd_h(_pmul_h(_Rsw[0][0], _as), _pmul_h(_Rsw[0][1], _bs))
assert _pdeg_h(_r0sw) == 2 * _Ms  # wraps X^{2M} into X^0 under mod X^{2M}-1 if unguarded!
assert _padd_h(_mul2_h(_Rsw[0][0], _as, _Ms), _mul2_h(_Rsw[0][1], _bs, _Ms)) != _r0sw
# Symbolic degree proof across ALL j=8..52 (depths d=0..44): Mr == M_info[j][0], len(a)<=4M+1, deg(r0)<=3M+1, deg(r1)<=3M, deg(R1q)<=M, deg(Ro)<=2M-1
_sym_cache = {}
def _sym_mol(da, db, n_in, j_lvl):
    key = (da, db, n_in, j_lvl)
    if key in _sym_cache: return _sym_cache[key]
    kt = n_in // 2
    if n_in <= 16 or j_lvl <= 7 or db < 0 or db <= da - kt:
        r0, r1, Rm = da, db, [[0, -1], [-1, 0]]
        while r1 >= 0 and r1 > da - kt:
            Rm = [Rm[1], [max(Rm[0][0], 1 + Rm[1][0]), max(Rm[0][1], 1 + Rm[1][1])]]; r0, r1 = r1, r1 - 1
        _sym_cache[key] = (Rm, r0, r1); return _sym_cache[key]
    M = M_info[j_lvl][0]; s1 = max(0, da - kt)
    assert da + 1 <= 4 * M + 1 and db + 1 <= 4 * M
    R1, r0t, r1t = _sym_mol(da - s1, db - s1, kt, j_lvl - 1)
    r0, r1 = r0t + s1, r1t + s1
    assert r0 <= 3 * M + 1 and r1 <= 3 * M
    if r1 < 0 or r1 <= da - kt: _sym_cache[key] = (R1, r0, r1); return _sym_cache[key]
    R1q = [R1[1], [max(R1[0][0], 1 + R1[1][0]), max(R1[0][1], 1 + R1[1][1])]]
    assert max(R1q[i][c] for i in (0, 1) for c in (0, 1)) <= M
    r0, r1 = r1, r1 - 1
    if r1 < 0 or r1 <= da - kt: _sym_cache[key] = (R1q, r0, r1); return _sym_cache[key]
    dr0 = r0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _sym_mol(dr0 - s2, r1 - s2, 2 * rd, j_lvl - 1)
    Ro = [[max(R2[i][0] + R1q[0][c], R2[i][1] + R1q[1][c]) for c in (0, 1)] for i in (0, 1)]
    assert max(Ro[i][c] for i in (0, 1) for c in (0, 1)) < 2 * M
    _sym_cache[key] = (Ro, r0t2 + s2, r1t2 + s2); return _sym_cache[key]
_sym_mol((1 << 52) - 4, (1 << 52) - 5, (1 << 52) - 4, 52)
_sym_mol(1 << 52, (1 << 52) - 1, 1 << 52, 52)
# Genuinely in-place single-shared-buffer top-down overwrite-safety test (fixes MAJOR-1 Reihefolgblindi!)
_M8 = 64; _k8 = 126; _deg8 = 4 * _k8 + 13; _L8 = _deg8 - 2 * _k8; _nch8 = (_L8 + _k8 - 1) // _k8
_abuf = [_rng_m.randrange(P) for _ in range(_deg8)] + [1]
_bbuf = [_rng_m.randrange(P) for _ in range(_deg8 - 1)] + [1]
_aref, _bref = _abuf[:], _bbuf[:]
_Ro8, _, _ = _hgcd3_moller(_abuf[_L8:], _bbuf[_L8:], 2 * _k8, _mlog, 8, 0)
assert _Ro8 != "ABORT"
_exact_r0 = _padd_h(_pmul_h(_Ro8[0][0], _aref), _pmul_h(_Ro8[0][1], _bref))
_exact_r1 = _padd_h(_pmul_h(_Ro8[1][0], _aref), _pmul_h(_Ro8[1][1], _bref))
# Non-vacuous top-window degree bound on the exact unreduced schoolbook product (not on length-2M _mul2_h output)
assert _pdeg_h(_padd_h(_pmul_h(_Ro8[0][0], _aref[_L8:]), _pmul_h(_Ro8[0][1], _bref[_L8:]))) < 2 * _M8
assert _pdeg_h(_padd_h(_pmul_h(_Ro8[1][0], _aref[_L8:]), _pmul_h(_Ro8[1][1], _bref[_L8:]))) < 2 * _M8
def _run_inplace_chunks(a_init, b_init, order):
    # SINGLE shared buffer pair (a_sh, b_sh): reads chunk [lo, hi), zeroes [lo, hi), accumulates [lo, lo+4M) directly into (a_sh, b_sh)!
    a_sh = a_init[:] + [0] * (4 * _M8); b_sh = b_init[:] + [0] * (len(a_sh) - len(b_init))
    t0 = _padd_h(_mul2_h(_Ro8[0][0], a_sh[_L8:_deg8 + 1], _M8), _mul2_h(_Ro8[0][1], b_sh[_L8:_deg8 + 1], _M8))
    t1 = _padd_h(_mul2_h(_Ro8[1][0], a_sh[_L8:_deg8 + 1], _M8), _mul2_h(_Ro8[1][1], b_sh[_L8:_deg8 + 1], _M8))
    for _i in range(_L8, len(a_sh)): a_sh[_i] = 0; b_sh[_i] = 0
    for _i, _v in enumerate(t0): a_sh[_L8 + _i] = _v
    for _i, _v in enumerate(t1): b_sh[_L8 + _i] = _v
    for _ci in order:
        _lo_i = _ci * _k8; _hi_i = min(_L8, _lo_i + _k8)
        _ca = a_sh[_lo_i:_hi_i]; _cb = b_sh[_lo_i:_hi_i]
        _p0 = _padd_h(_mul4_h(_Ro8[0][0], _ca, _M8), _mul4_h(_Ro8[0][1], _cb, _M8))
        _p1 = _padd_h(_mul4_h(_Ro8[1][0], _ca, _M8), _mul4_h(_Ro8[1][1], _cb, _M8))
        for _i in range(_lo_i, _hi_i): a_sh[_i] = 0; b_sh[_i] = 0
        for _i, _v in enumerate(_p0): a_sh[_lo_i + _i] = (a_sh[_lo_i + _i] + _v) % P
        for _i, _v in enumerate(_p1): b_sh[_lo_i + _i] = (b_sh[_lo_i + _i] + _v) % P
    return _ptrim_h(a_sh), _ptrim_h(b_sh)
_ip_r0, _ip_r1 = _run_inplace_chunks(_abuf, _bbuf, range(_nch8 - 1, -1, -1))
assert _ip_r0 == _exact_r0 and _ip_r1 == _exact_r1
_bad_r0, _bad_r1 = _run_inplace_chunks(_abuf, _bbuf, range(0, _nch8))
assert _bad_r0 != _exact_r0 or _bad_r1 != _exact_r1  # reversed bottom-up order MUST fail on single shared buffer!
# Itemize the 4 straight-line j=0 / zu kernels + straight-line Fermat P-2 (330 words) inside CODE_REGS
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 9 + L_LOADS + 42 + 256 + (L_OPS + L_LOADS) + 2467 + 1600 + 3200
    + sum(_OB_J0_CODE) + _fermat_inv_w
    + (_opc.tot() + _opu.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1398496 < _code_regs_inlined == 1861536 < CODE_REGS
assert ROW_D_CNT1_K7 == 2228626690516549513512 and ROW_D_CNT1_K6 == 2298143264641862618232
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"LIN_H_MET={_h_met}")
print(f"LIN_2D_NET=({_t1_2d_net/_Mm:.4f},{_t2_2d_net/_Mm:.4f},{_out3_2d_net/_Mm:.4f},{_out4_2d_net/_Mm:.4f})")
print(f"CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"LIN_MOL=({_op_mr1.tot()+_il_r}/{_Mm_r},{_op_top_r.tot()}/{_Mm_r},{_m2t1_tot}/{_Mm},{_m2top_tot}/{_Mm}) UNWRAP3={_op_uw.tot()} T1_H_MOL={_t1_h_mol}")
print(f"M1_DIVMOD_QR1: dm_fixed={_dm_fixed} real={_op_dm.tot()+_op_qr1_r.tot()}/{64*_Mm_r} qr1_h={_qr1_h_coef} k43_fp2=({_op_k43c.tot()},{_op_k43u.tot()})/{9*1028}")
print(f"B7_RECEIPT: wc={_b7_wc} emp_max={_b7_emp_max} env10={_b7_env10} nd7={node_D[7]} mult_j7={_mult_j7}")
print(f"SCHLUPF: windows={_sw_tot} tight={_sw_tight} alias={_sw_alias} D_EV={D_EV}")
print(f"MOLLER_D2_TEST: hits={dict((k, _mlog[k]) for k in ('c0_top0','c0_top1','c1_top0','len_a_4m1','r1q_deg_m','max_depth','aborts_base','aborts_base_exit','aborts_pre_crt3','aborts_post_midq_early','aborts_post_midq'))} depths={sorted(_mlog['depths_hit'])} rec_depths={sorted(_mlog['rec_depths'])}")
print(f"EXACT_R14: ROW_C={ROW_C} ROW_D={ROW_D} K7={ROW_D_CNT1_K7} K6={ROW_D_CNT1_K6} N_MAX={N_MAX} EX={_ex_margin:.7f}")
print(f"ALL CHECKS PASSED (r=18 R14): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.7f}<{T_CLAIM}, mem={m_raw:.7f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, OUT_PK={OUT_PK:,}, SLAB_USED={slab_used:,}, CODE_REGS_USED={_code_regs_est:,}/{CODE_REGS:,}, FERMAT_W={_fermat_inv_w}, cnt1_k7={t_cnt1_k7 + m_raw - Decimal(20) + _ex_margin:.5f}, cnt1_k6={t_cnt1_k6 + m_raw - Decimal(20) + _ex_margin:.5f}")
```
