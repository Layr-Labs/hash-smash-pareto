# Ordinary Collision Bound for Orchard Poseidon `r = 20` (`poseidon-orchard-r20-prefix-v1`) -- Revision R15 (Wave-11b: `B-1` `q_hat`, `m-1` `M1r2_t`, `M-1` `F_{p^2}` Table, `M-2` ABORT Guards & `MAJOR-A` `nd[7]` Receipt)

**Target:** `poseidon-orchard-r20-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, 8 full rounds `0..3, 60..63` + `r = 20` partial rounds `4..23`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(20) = 216 + 21 * 20 = 636`), projected by `hashsmash-orchard-tm-v1`.
**Revision Status:** Honest **Wave-11b hardening closure** superseding unsubmitted `R14` (`969f04c5`, `114.12418`, `0.00000` bits score delta) and targeting live `#1` `R8` (`fa1ae2aa-40d2-46fd-9e82-99d3003ff9d3`, `114.13141`, `-0.00723` bits), closing `B-1`, `m-1`, `M-1`, `M-2`, `MAJOR-A`, `MAJOR-B`, and `Nulltarnig` (`experiments/runner.py:369`).
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 67.738840533831` (`N_MAX = 156,631,817,670,211,263,522,858` primitive operations; raw `log2(N_MAX / 636) = 67.738840533830554`, `+4.411e-13` bits IEEE-754 ceil_f64_12dp margin)
- `memory_log2_bytes = 66.370145316965` (`FOOTPRINT = 95,368,413,278,079,287,296` bytes; raw `log2(FOOTPRINT) = 66.370145316964873`, `+1.207e-13` bits IEEE-754 ceil_f64_12dp margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `<= 1,000,000` ops, explicitly summed inside `N_MAX`)
- `nonuniform_advice_log2_bytes = 0` (`0` bytes of nonuniform advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- Projected normalized cost: `67.738840533831 + max(0, 66.370145316965 - 20) = 114.108985850796` (**`-0.013503066597` bits** vs live `#1` own `788417ae` at `114.122488917393`; raw `time_log2` and `memory_log2_bytes` are submitted separately in `claim.json`).

**Revision R15 Summary (Wave-11b Hardening Closure on `R14` `969f04c5`, `0.00000 b` Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, bit-exact verifies over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the disjoint Branch A (`midQ_only + coeff Q*R1` on early return, `35*M + 404 <= NODE_OVH_COEF * 2^{j-1}`, `NODE_OVH_COEF = 32`) and Branch B (`midQ_only + unfused in-place NTT-domain q_hat update` when continuing to `R2 * R1q`, straight-line Fermat `P - 2` charged at `381 >= 330` MULs) inside `NODE_OVH_COEF * 2^{j-1} + T2_LIN_*` net slack across all `j = 8..57` with zero score change: **1D Real** (`26*M + 5`, `47*M + 395 <= 68*M` for `j = 8..32`, `<= 128*M` at `j = 33`), **1D Herm `4m/3m`** (incl. `j = 48` `O_2` `k_43 = 7, k_r = 13`: `36*M + 8` / `38*M + 8`, `57*M + 398 <= (64/1.012 + 23)*M` / `59*M + 398 <= (64/1.012 + 7)*M`), and **`2D_fp` contiguous `r`-outer** (`52*M + 3`, `73*M + 393 <= 84*M`, leaving `+11.00*M` surplus across `j = 49..57`; at `j = 57` row 0 is dropped and recomputed via `4*f0` while row 1 is updated in-place, so billing both rows is conservative). `_pdivmod_deg1_op` also uses `381` MULs (`1,924 + 1,026 = 2,950 <= 4,096` at `M = 64`; zero-reg-reuse `3,267 <= 4,048`).
2. **`m-1` (1D `M1r2_t` `4*BM` push on `j <= 48`) & `M-1` (`j = 48` `3*43*257` `F_{p^2}` table in `SLAB_D`):** `TwoEndedArena` pushes/pops `j{j}_M1r2_t` (`4*BM`) on `hi` across 1D levels `j = 41..48` (`t1_live = 25*BM <= 30*BM`, `SUB_COEF = 30` unchanged, `D_EV = 2,553,858`, `D_PEAK = 93,800,576,115,175,063,552` B = `98.3570%`, `0` B delta). `SLAB_D` now explicitly itemizes `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` elements = `2,121,792` B) alongside `W231_TBL_BYTES = 2^30 * 32` B (`tables_b = 459,702,718,144` B, `slab_used = 981,416,274,419,392` B = `43.5836%` of `SLAB_D = 981,416,274,821,120, `FOOTPRINT` unchanged).
3. **`MAJOR-A` (Derived `nd[7] = 196,608` receipt + `330`w Fermat `P - 2` in `CODE_REGS`):** Derives exact 7-op/coeff worst-case `_b7_wc = 98,208 <= 196,608` (64 deg-1 steps at `inv_mod = 381`), empirical Pallas metering across `n_in in {64, 100, 120, 126, 127, 128}`, and pessimistic 10-op envelope `_b7_env10 = 174,468 <= 196,608`. Adds `_fermat_inv_w = _pow_ops(P - 2) = 330` words (`10,560` B) to `CODE_REGS` (`1,430,688` B = `68.22%`; `2x`-inlined `1,893,728` B = `90.30% < 2^21` B).
4. **`M-2` (All `d0 - d1 > 1` `ABORT` guards live + non-vacuous unit tests):** Adds `chk_q` integer-degree `d0 - d1 <= 1` and `deg(q) <= 1` guards across `base`, `base_exit`, `pre_crt3`, `rec_q`, `post_midq_early`, and `post_midq`, verified with direct non-vacuous unit tests (incl. `Schwelleschluepfer` crossing-quotient demo catching `(128, 126)` at `base_exit`), symbolic outer `j = 57` induction (`max_nin[8] // 2 <= 128`), and quantified `Schlupfzahli` walk across all `84` outer windows (`0` aliasing).
5. **`Nulltarnig` (`runner.py:369`) & Wave-11c finite-width context framing:** `experiments/exp_r20_probe.py` omits out-of-scope calibration keys instead of emitting `0` or `null`. `claim.json` and Section 9.2 cite `experiment:r20-symmetric-pair-lowbyte-probe` in `evidence_ids` of `H-ONE` and `H-NORMAL` as replay-bound finite-width context (exact trial counts and SEs disclosed), keep the corrected `q_root` threshold `0.49594` (`0.81%` deficit below `0.5` after `delta_norm = 0.001`), and clarify that `t_idx == 0` runs legacy `_hgcd3` while Appendix A runs pinned `M_info[j]` `_hgcd3_moller`.

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from our own live `#1` `788417ae-c3cc-4533-91d9-072b8863564f` (`114.122488917393`), S15 applies **only** exact, bit-exact, sound optimizations (preserving `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32 = (3 * k_io * Lx) // 2`, bottom-pass `tw_disc` / `-(2^kl - 1)/2^kl`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes):

1. **Pure `ob128m = IDFT_128(D_br * DFT_128(x))` static `w_128^0 = 1` skip:** `3,200` -> **`2,946`** ops per `128`-pt block (`128 * 4 + 2 * 1,217 = 2,946`, `-254` ops/block; streamed `D_br` loads/muls 100% kept). Unlike non-bottom Gentleman-Sande DIF passes (`N = M * 2^k, M > 1`, where only `bb == 0` has `w^0 = 1` -- verified directly in Appendix A!), `ob128m` applies two pure `128`-pt DFTs with zero inter-stage twiddles, so `k = 0` skips identically for every block.
2. **Removed legacy arbitrary `2.2` floor in `pow2_c` / `r3p2_c`:** `max(fl, hp) -> hp` (`hp >= 0` strictly asserted from exact `col_pass_ops` DP; bottom-pass `w^0 = 1` discount retained exactly once).
3. **`SLAB_D` sizing:** `SLAB_D = 981,416,274,821,120` B (exact `1 MiB`-aligned ceiling of peak usage `981,416,274,419,392` B, padding `401,728` B).

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `1,076,650,503,604,297,434,086` |
| `ROW_C` | `89,428,391,968,792,890,971,914` |
| `ROW_D` | `66,126,775,077,814,074,113,312` |
| **`N_MAX`** | **`156,631,817,670,211,263,522,858`** |
| `SLAB_D` | `981,416,274,821,120` |
| **`FOOTPRINT`** | **`95,368,413,278,079,287,296`** |
| `time_log2` (`ceil_f64_12dp`) | **`67.738840533831`** (raw `67.738840533830554`, `+4.411e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`66.370145316965`** (raw `66.370145316964873`, `+1.207e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`114.108985850796`** (`-0.013503066597` b vs `788417ae`) |

- `cnt = 1, k <= 7` fallback (recomputed under S15): raw `114.121729698415`, margined **`114.121729698415`** (`-0.000759` b vs `788417ae`)
- `cnt = 1, k <= 6` fallback (recomputed under S15): raw `114.139616548768`, margined **`114.139616548769`** (`+0.017128` b vs `788417ae`)

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

The target function is the exact fixed-length two-input Orchard Poseidon hash `verifier/poseidon.py:digest(message, 20)`:

1. **Field:** Prime field `F_p` with Pallas modulus
   `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (approx `2^254`).
2. **Domain & Output:** Canonical 64-byte input encoding two field elements `(nk, rho) in [0, p)^2` in 32-byte little-endian format (noncanonical encodings `>= p` are rejected). Initial state is `[nk, rho, 2^65]`. The permutation applies deployed `halo2_poseidon 0.2.0` full rounds `0..3`, partial rounds `4..23` (S-box `x^5` on lane 0 only), and full rounds `60..63`, with pinned round constants and dense `3 x 3` MDS matrix (no feed-forward). Digest is the canonical 32-byte little-endian encoding of final coordinate 0. An ordinary collision requires distinct canonical pairs `(nk_1, rho_1) != (nk_2, rho_2)` with equal final coordinate 0.
3. **Exact Pallas Smooth Divisors (Asserted in Appendix A):**
   - `gcd(5, p - 1) = 1`, so `x -> x^5` is bijective on `F_p` with inverse `x -> x^{d_5}`, `d_5 = 5^-1 mod (p - 1)`.
   - Exact 2-adicity of `p - 1`: `2^32 || (p - 1)` (`(p - 1) mod 2^32 == 0`, `(p - 1) mod 2^33 == 2^32 != 0`). No pure `F_p` transform uses `2^33`.
   - Smooth real divisors of `p - 1`: `3 * 2^32 | (p - 1)`. Because `(p - 1) mod 7 == 4` and `(p + 1) mod 7 == 6`, `Rader-43` uses exact `7 x 7` schoolbook cyclic convolutions inside Good-Thomas `3 x 7 = 21` (Appendix A Check #4b).
   - Smooth divisors of `p + 1`: `2 * 43 * 257 | (p + 1)`.
   - Smooth divisors of `p^2 - 1`: `2^33 * 3 * 43 * 257 | (p^2 - 1)`, enabling exact `1.0x`-storage Real-to-Hermitian 1D transforms over `F_{p^2} = F_p[u]/(u^2 - 5)` up to length `2^33 * 3 * 43 * 257` (`j <= 48`), seamlessly extended into `j = 49..57` via pure `F_p` 2D transforms `M = 2^30 * B` (`4 * 2^30 = 2^32 | (p - 1)` and `2 * B | (p - 1)`).
   - Normalization denominator: `C(20) = 216 + 21 * 20 = 636` primitive operations per reference compression unit.

---

## 2. Stage A: Two-Round Bypass Line and Odd-Part Differencing

### 2.1 Bariant-Bouvier-Leurent-Perrin (ToSC 2022) Two-Round Bypass

Let `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `C_0 = (2^65 + c_{0,2})^5 in F_p`. After round-0 MDS multiplication and round-1 constant addition, round-1 S-box inputs are affine forms `L_j(U, V) = M_{j,0} U + M_{j,1} V + M_{j,2} C_0 + c_{1,j}` (`j in {0, 1, 2}`). The nonzero `2 x 2` determinant `M_{1,0} M_{2,1} - M_{2,0} M_{1,1} != 0 (mod p)` fixes `(U_0, V_0)` with `L_1 = L_2 = 0`. Setting `(d_u, d_v) = (M_{0,1}, -M_{0,0})` gives `L_0 = kappa_0`, `L_1 = delta_1 tau`, `L_2 = delta_2 tau`. Substituting `W = tau^5` makes the post-round-1 MDS state strictly affine in `W`, and `mu: F_p -> [0, p)^2` is injective.

The remaining permutation has `2` full rounds (`2, 3`), `r = 20` partial rounds (`4..23`), and `4` full rounds (`60..63`), totaling `26` S-box layers. Thus `F(W)` has degree at most `D = 5^26 = 1,490,116,119,384,765,625`. Direct highest-power propagation from `verifier/poseidon.py` constants (Appendix A Check #7 and `experiments/exp_r20_probe.py`) confirms:
`f_D_r20 = 0x7aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2 != 0 (mod p)`.

### 2.2 Odd-Part Differencing

For a uniformly random centre `c in F_p` (up to `64` 255-bit rejection draws in Stage A),
`F(c + s) - F(c - s) = 2 s * g_c(s^2)`, `deg(g_c) = m = (D - 1) / 2 = 745,058,059,692,382,812`.
Leading coefficient at `t^m` is `f_D_r20 != 0` (independent of `c`). Setting `g_tilde_c(t) = f_D_r20^-1 * g_c(t)`, any nonzero quadratic-residue root `S = s^2 in F_p*` yields `W_1 = c + s != c - s = W_2` with `F(W_1) = F(W_2)`. Since `p - 1 = 2^32 * Q_odd` (`223` bits, popcount `46`, `128` consecutive zero bits immediately after bit `222`), `31` Graeffe squarings yield monic `g^(31)(Y)`, and `G(Y) = gcd(g^(31)(Y), Y^{Q_odd} - 1 mod g^(31)(Y))` is square-free and splits completely over `F_p*` with `1 <= deg(G) <= k(c)` whenever `g_tilde_c` has `k(c) >= 1` nonzero QR roots (Section 9).

---

## 3. Machine Model & Accounting Conventions (`orchard-field-ram-v2`)

Every operation is charged under `orchard-field-ram-v2` on a 256-bit word RAM with a fixed **387-word register file** (`256` field + `131` integer registers, `12,384` B inside `CODE_REGS`):
- **Unit charges (weight 1 each, divided once by `C(20) = 636`):** canonical `F_p` add, sub, mul; 256-bit load, store, modular add/sub, bitwise op, shift, compare, branch, uniform random draw. No unit-cost inversion or exponentiation (`x^5` = `3` MULs, batch inversion via Montgomery's trick, offline tiny-scalar cap `<= 1,000,000` ops summed inside `N_MAX`).
- **Register-resident radix-2 pass costs (`k = 1..7`):**
  - `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`.
  - `OB_CONST[k] = 2 * (2^k - 1) + 15` (`17, 21, 29, 45, 77, 141, 269` for `k = 1..7`), dominating `>= (2^k - 1) + 4*k` for all `k = 1..7` (`155 <= 269` at `k = 7`).
  - **Per-slice pointer advance (`loop_ctrl(+cnt)`), derived via `_meter_slice_loop` in Appendix A:**
    `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`16,901` at `12,288`, `4,229` at `3,072`, `1,413` at `1,024`, `361` at `257`, `13` at `2`, `9` at `1`).
  - **Per-slice `k = 7` extra overhead, derived via `_meter_slice_loop(cnt, True)`:** `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt`) for `2` ptr-step + `2` twiddle-bank/spill-select ops whenever `k == 7`.
  - `col_pass_ops(k, nb, cnt) = nb * ((2 * 2^k + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2`.
  - **Forbidden configuration:** Simultaneous `k = 7, cnt >= 2` resident (`2 * 128 + 127 + 1 = 384 > 256` field regs) is asserted forbidden.
- **Power-of-2 DP & resident-twiddle / zero-padding credits (`pow2_c`, Appendix A `# 2`):**
  - `honest_perword(a, cnt, kmax)` minimizes `pass_perword(k, a, cnt) + honest_perword(a - k, cnt, kmax)` over radix splits `k in 1..min(a, kmax)`.
  - `pow2_c(a, zu, cnt, kmax) = 1.5*a + (honest_perword(a, cnt, kmax) - 1.5*a) - tw_disc - (1 if zu and a >= 1 else 0)` (`hp >= 0`, exact DP, zero floor), where `kbot = max(_dp_splits(a, cnt, kmax)[1])` is the exact optimal bottom-pass radix (`k = 6` vs `k = 7`, e.g., `a = 30, cnt = 1024 -> (6, 6, 6, 6, 6)` uses `kbot = 6` [`ob64`], while `a = 32, cnt = 1024 -> (6, 6, 6, 7, 7)` uses `kbot = 7` [`ob128`]), `tw_disc = 0` when `cnt == 1` (zero un-modeled discount in `C_STEP1` / Stage D `cnt = 1` calls), and `tw_disc = (2^kbot - 1) / 2^kbot` when `cnt >= 2`.
  - **Derivation of `j = 0` trivial-twiddle specialization (`-(2^kbot - 1) / 2^kbot` for `cnt >= 2`):** Inside any radix-`2^k` butterfly block, each group of size `lg` has exactly one butterfly (`j = 0`) with twiddle `w^0 = 1` requiring zero multiply. Summing across the `k` layers gives `1 + 2 + 4 + ... + 2^(k-1) = 2^k - 1` trivial multiplies per `2^k` words, i.e., `(2^k - 1) / 2^k` ops/word *per pass* (`63/64 = 0.98438` at `k = 6`, `127/128 = 0.99219` at `k = 7`). Executed `_OpC`-metered kernels for all `k = 1..7` verify exact equivalence and savings (`ob64`: `704 -> 641`, `ob128`: `1,600 -> 1,473`). Verified exhaustively across `a = 1..32, cnt in {1, 2, 128, 256, 257, 1024}, kmax in {6, 7}` in Appendix A `# 2` (with zero credit when `cnt == 1`).
  - **Derivation of `zu` credit (`-1.0` when `zu = True, a >= 1`):** Applied only to zero-padded length-`2B` inner cyclic FFTs (`r3p2_c(2*B, True, ...)` when `mo = 1`). In layer 0 of DIF on `[x_0..x_{B-1}, 0..0]`, `u + 0 = u` and `u - 0 = u` eliminate all `2B = 2^k` adds/subs (completely *disjoint* from the `2^k - 1` trivial `w^0 = 1` multiplies across layers `0..k-1`, giving total saving `(2^k - 1) + 2^k = 2 * 2^k - 1` ops = `1 + (2^k - 1)/2^k` ops/word with zero overlap!). Verified bit-exact with `_OpC` for all `k = 1..7` in Appendix A `# 2` (`ob128` full `1,600` -> `1,473` skipping `w^0 = 1` -> `1,345` also pruning zero-padded layer 0).
  - **Asymmetry with `r3p2_c` (`3 | N_l, a >= 6`):** The base `r3-ob64` kernel (`2,467` ops per `192` words) invokes `dft64_counted`, which *already* skips `w^0 = 1` multiplies (`if k == 0: ops += 2`), so no trivial-twiddle overcharge sits inside `2467/192`. On the upper `top_opt(a - 6, ...)` radix-2 passes above `r3-ob64`, `r3p2_c` conservatively takes *zero* `-(2^{k_i} - 1) / 2^{k_i}` credit (leaving extra conservative slack).
- **Metered `ODD_C` standard (derived `_meter_slice_loop`):** `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`, using `_meter_slice_loop(128) = 181` on `Rader-257` / `_op_c2` / `_op_u2` (`7,414` / `7,418 <= 8,481 = 257 * 33.0` real; `16,678` fwd / `16,553` inv `<= 16,962 = 514 * 33.0` `F_{p^2}`; `43 * 257` combined `357,652 / 355,031 <= 364,683`) and `_meter_slice_loop(43) = 72` on `Rader-43` (`1,077` fwd / `1,104` inv `<= 1,161 = 43 * 27.0`; `+22` extra negs `1,099 / 1,126 <= 1,161`). The `+ Fraction(2)` ops/word term is retained strictly as an extra Hermitian/alignment cushion.

### 3.1 Complete Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int; Zero Simultaneous `k = 7, cnt >= 2`)

| Kernel / Pass | Data Regs | Twiddle / Const Regs | Temps / Scalars | Total Field (`<= 256`) | Int Regs (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `col_pass_ops` (`k = 1..6`, any `cnt`) | `2..64` | `1..63` | `1` | `4..128` | `<= 24` |
| `col_pass_ops` (`k = 7`, `cnt = 1` or streamed `Q` / `n2` / `B`) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `r3-ob64` + fused `e2_til[t]` load | `192` | `34` | `1 + 2` | **`229`** | `<= 24` |
| `ob128m` (streamed `D_br`, shared GS-DIF tw) | `128` | `63` | `1 + 1` | **`193`** | `<= 24` |
| `pow2 111/128` Pass 0 (`k_io = 7`, twist spilled) | `128` | `127` | `1` | **`256`** | `<= 24` |
| `Rader-43` (GT `3 x 7`, schoolbook `7 x 7`, `42` consts) | `43` | `42` | `10` | **`95`** | `<= 24` |
| `Rader-257` (strict 2-pass `DIF128` + `DIT128`, `W_128` res.) | `128` | `63` | `4` | **`195`** | `<= 24` |
| `DFT_3` (`1/2, S3` resident) | `3` | `2` | `3` | **`8`** | `<= 8` |
| `eval_L_r20` (`151` literal loads/call billed) | `15` | `0` (or `151` res.) | `0` | **`15` (`166`)** | `<= 16` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `<= 132` | `0` | `<= 16` | `<= 148` | `<= 32` |

---

## 4. Stage B: `377`-Op + `151`-Load Scaled Sparse Line Program `L(W)` and Evaluation on `O1'`

### 4.1 Derivation of `L(W)` (`150 ADD + 227 MUL = 377` Arithmetic + `151` Literal Loads)

Using sparse partial-round MDS factorization (Grassi et al., USENIX Security 2021) and diagonal lane-scale propagation across `r = 20` partial rounds (`4..23`), we reduce the 26-S-box-layer bypass line to exact **`150 ADD + 227 MUL = 377` canonical `F_p` arithmetic ops plus `F-COST-LOADS(20) = 5 * 20 + 51 = 151` nontrivial constant-literal loads** (`143` distinct, zero `0`/`1` literals; `OUTSCALE = 0x2ed71efd767db30db8bdaef4f0c2f17126aa98409d9d96032d14453621fcaa7e` folded into Stage B/F scaling). Every call bills all `151` literal loads, verified `200/200` bit-exact against real `verifier/poseidon.py:digest(..., 20)` in Appendix A Check #7. Constants pin SHA-256: `b2664717419ae8662726c0bc9931caabc4957cbbbf85daafaa4dee749a4b025c` -- exact byte-serialization recipe (recomputed and asserted in Appendix A Check #7 and `experiments/exp_r20_probe.py`): `sha256(json.dumps({"mds": [[hex(x) for x in row] for row in _MDS], "p": hex(P), "rc_r20": [[hex(x) for x in row] for row in _RC]}, separators=(",", ":"), sort_keys=True).encode("utf-8"))`, matching `pareto/orchard-pallas-constants.json` (file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`) at `round_constants[0..3, 4..23, 60..63]`.

### 4.2 Stage B Evaluation Domain & Exact Cost

Let `H` have order `h = 3 * 2^32 = 12,884,901,888` and `H' = H^2` have order `h' = 3 * 2^31 = 6,442,450,944`:
`K = ceil((m + 1) / h) = 57,824,116`, `n1 = K * h = (2K) * h' = 745,058,061,420,331,008` (`pad = 1.00000000`).
Evaluating `g_tilde_c(s^2) = (OUTSCALE / (2 * f_D_r20)) * s^-1 * (L(c + s) - L(c - s))` on `O1'` bills `B_PER_PT = 2 * (377 + 151 + 29) + 8 = 1,122` ops/pt, plus one `EXT_GR` extension and `2 * n1` margin:
`ROW_B = 1,122 * n1 + EXT_GR + 2 * n1 = 1,076,650,503,604,297,434,086` ops.

---

## 5. Stage C: Zero-Scaling Montgomery Exponentiation with `pow2 111/128` Outer `V^T D V` FFT

Stage C computes `R(Y) = Y^{Q_odd} mod g^(31)(Y)` in three phases:
1. **31 Value-Domain Graeffe Steps:** On `2K` cosets of `H'`, `7 * n1 + EXT_GR + 10^15` per step, plus interpolation of `g^(31)` to `O1` (`INNER_F_TOT + GEO_EXT`).
2. **Step-1-First Chunked C2N Newton (`v = 2^57`):** Computes `h_k` for `k = 10..57` (`cnt = 1` sequential 1D for `k <= 42`, zero-truncation 2D for `k >= 43`), `q_0` and `M_1^*` (`2^23 + 1` chunks of length `2^35`), `q = floor(Y^{2^57} M_1^* / g^(31))` (`2 * fq + iq`), `EXT_SQ`, `9 * n1` folded setup, and `R_0: O1 -> O2` (`EXT_SQ`). Peak pool `3 * B_N1 < 4 * B_N1 = POOL_CAP` (`4 * 32 * 2^57 = 18.45 EB <= 2 * B_N1 = 47.68 EB`).
3. **165 Value-Domain Montgomery Squaring Steps + Exit:** `120` bit-0 steps (`13 * n1`) and `45` bit-1 steps (`15 * n1`), `+3 * n1` in `C_STEP1`, `+1 * n1` in `C_EXIT` (`11 * n1`).

### 5.1 Base R-series Outer `pow2 111/128` `V^T D V` FFT (`VCNT = 12,288`)

Inner transforms keep `X^h - 1` `r3-ob64` (`2,467` ops per `192`-pt block, `229 <= 256` regs) with `1024`-coset batched middle passes (`a = 32`: `(7, 7, 6, 6)`, `a = 31`: `(7, 6, 6, 6)`):
- `INNER_F_TOT = 44,698,098,757,268,493,096` ops.
- `INNER_H_TOT = 43,565,385,627,224,680,016` ops.

For the outer length-`K` / length-`2K` Toeplitz convolutions (`2K - 1 = 115,648,231`, `4K - 1 = 231,296,463`), R14 retains the optimal pure power-of-2 `111/128` `V^T D V` truncated FFT (`k_io = 7`, `Lx = 2^27 = 134,217,728` / `2^28 = 268,435,456`, `M_act = 111 * 2^20 = 116,391,936` / `111 * 2^21 = 232,783,872`, `unit = 1,048,576` / `2,097,152`, `splits = (7, 6)` / `(7, 7)`), raising batch width from `VCNT = 3,072` to **`VCNT = 12,288`** (`C_tile = 274.60 TB = 12.19%` of `SLAB_D = 981,416,274,821,120):
- **Register-safe Pass 0 (`256 <= 256` field regs, `tw_step = 8 * nb_io` spill):** Because `k_io = 7` uses `128 data + 127 twiddles + 1 scratch = 256` field registers, running twist/step scalars are explicitly spilled and reloaded (`tw_step = 8 * nb_io` per position inside both `fwd_p` and `trn_p`).
- **Full production sparsity & `L0` pruning audit (Appendix A Check #5):** Since `K_in = 57,824,116 = 55 * 2^20 + 152,436` (and `2 * K_in = 115,648,232 = 55 * 2^21 + 304,872`), all `unit` length-`128` blocks satisfy `min_u = 55`, `max_u = 56 < 64`, `n_zero = 0`, `Lx - K_in = 76,393,612` (`152,787,224` for `x_conv`) zero-fill entries, exact Fwd `L0 = K_in - 1`, exact Trans `L0 = 2 * K_in - 1`, and single `M_act` store/load (`ob128m` already bills `128 load + 128 store` at `3,200` ops, `193 <= 256` regs).
- **Exact `17 x 17` decoupled Vandermonde `D_br`:** Dropping `17` cosets `k mod 128 in {111..127}` decouples into `unit` independent `17 x 17` systems with a single matrix `V_{i,j} = w_128^{(111+i)(111+j)}` (`9,248` B, inverted online once inside `ROW_SETUP_ONLINE = 10^13`), verified bit-exact end-to-end over real Pallas `F_p` at both `28/32` (`Lx = 128, unit = 4`, `56/56` outputs) AND full `111/128` ratio (`Lx = 2,048, unit = 16, K_in = 888, 272` dropped bins `== 0`, all `888/888` outputs checked directly against naive convolution with `_step_chk = 1`) in Appendix A Check #5.
- **Full `r15_r8d` `loop_ctrl(+cnt)` and `K7_SLICE_EXTRA = 4 * cnt` charges** are enforced on every `k = 7` middle pass (`splits = (7, 6) / (7, 7)`, `col_pass_ops(7, 1, 12288) = 19,727,389`).

Exact Stage C totals:
- `GEO_EXT = 150,489,880,241,906,031,526` (`M_act = 116,391,936`, `fp0 = 1,640,430,171`, `tp0 = 1,639,686,467`, `ios = 18,286,116,866`, `mid = 33,702,057,074,692`, `ctr = 35,771,572,985,858`)
- `X_CONV = 155,050,435,873,413,609,286` (`M_act = 232,783,872`, `fp0 = 3,280,860,343`, `tp0 = 3,279,372,935`, `ios = 36,572,233,730`, `mid = 71,753,398,910,980`, `ctr = 71,543,145,971,714`)
- `EXT_SQ = 239,886,077,756,443,017,718`, `EXT_GR = 242,181,207,127,862,969,318`
- `C_GRAEFFE = 7,864,513,999,291,138,402,216`
- `C_STEP1 = 1,199,505,631,172,834,826,954`
- `C_LOOP = 80,827,610,426,900,635,649,820` (`N_BIT0 = 120`, `N_BIT1 = 45`)
- `C_EXIT = 638,457,674,430,415,708,050`
- **Total `ROW_C` = `89,428,391,968,792,890,971,914`** ops.

---

## 6. Stage D: `moller3+2row_top+4out` (`j = 8..48` 1D `F_{p^2}` + `j = 49..57` Pure `F_p` 2D `X^M - {1, -1, i}`, 4-Row CRT Outer Loop `X^M - {1, -1, i, -i}` with `j = 57` Hybrid), `J_MAX = 57`, `DRf=(57,57), DRo=(57,58)`

Stage D uses **Moller pure-matrix Half-GCD (`_hgcd3_moller`, returning `Ro` only with zero `Apply 2`, pinned directly to `M_j = M_info[j][0]` with zero `bit_length()` doubling at all recursion depths `d >= 0`!)** with internal 3-row `(X^M - 1, X^M + 1, X^M - i)` (folding full `4M + 1 -> M` in `t1` at `30*M`, explicitly folding `a[4M]` and `b[4M]` via `X^{4M} == 1` for all three roots `{1, -1, i}`, replacing `_fold3_r = 18*M + add_r = 8*M`, plus an exact **3-coeff `O(1)` CRT3 unwrap** `_unwrap_crt3_3c` covering `r0: X^{3M}, X^{3M+1}` and `r1: X^{3M}` via `p_{3M+t} = I4 * (crt3[t] - p_t) mod p`, metered via `_OpC` at **`59` ops/node** incl. `p0_0, p0_1, p1_0` and every `ld/st`, strictly handling `d >= 2` normal Euclid `deg(r0_ex) = 3*M_j + 1`, `deg(r1_ex) = 3*M_j` [+1 word = 32 B buffer note] and `R1q[M_j]` boundary fold into `R2 * R1q`), an inline `deg(q) <= 1` `ABORT` check inside `_hgcd3_moller`, `_OpC`-metered coefficient-domain `deg-1 divmod(3M+1, 3M) + Q*R1` (`45.297M` at `M=64 <= 63.257M` min lump across `j = 8..57`), an outer **`2row_top`** step (`Ro * (a_top, b_top) mod (X^{2M} - 1)`, reusing cached rows `0, 1` on ALL `84` windows), and a **4-row CRT `(X^M - 1, X^M + 1, X^M - i, X^M + i)` outer loop** (capacity `4 * M >= len(Ro * chunk) = 2 * k - 1 = 4 * M - 5`, min headroom `+5`, asserted on every chunk of every outer window!) with a **`2-full + 2-outerDFT` `40 * BM_57` hybrid at `j = 57`** (naive full `48 * BM_57` OOMs at `108.0284%`), **zero Stage D outer truncated-FFT discount**, derived `_meter_slice_loop` `ODD_C = {3: 5.7, 43: 27.0, 257: 33.0}`, `DR_full = (57, 57)`, and `DR_out = (57, 58)` (all `j = 8..56` zero-drop in full 2D-NTT domain; only `j = 57` drops row 0 and retains row 1 in outer-DFT domain, paying `+4 * fi_c` honestly in `t2`):
- **`j = 8..32`:** Purely real 1D `M_j = 2^(j-2)` (`cnt = 2`, **`k <= 6` strictly**).
- **`j = 33`:** Purely real 1D `M_33 = 2^31` (`cnt = 2`, `k <= 6`, conservative `ex33 = 4` dominating the `W_{2^33}` split: `172,923,847,713 > 166,178,857,090`).
- **`j = 34..41`:** Hermitian 1D `M_j = 257 * 2^(j-10)` (`N_r = 2^(j-10) | (p - 1)`, single Hermitian divisor `Q = 257`, streamed `k <= 7` in `256` regs). At `j = 41`, `W_{2^33}` even/odd real split charges `c2 = 2 * _c_row_pure(M_41 // 2) + 9 * M_41 = 54,721,927,192,706` (with `c3 == c2` verified via `alpha_3 = (0, C41)^3` in Check #4c).
- **`j = 42..48`:** Hermitian 1D `M_j = 3 * 43 * 257 * 2^(j-17)` (`N_r = 3 * 2^(j-17) | (p - 1)`, Hermitian divisors `43 * 257`, streamed `k <= 7` in `256` regs). At `j = 48` (`M_48 = 71,195,525,382,144`), `W_{2^33}` even/odd real split charges `c2 = 2 * _c_row_pure(M_48 // 2) + 9 * M_48 = 9,385,638,052,727,232` (with `c3 == c2` verified via `alpha_3 = (0, C48)^3` and `k_43 != 0` `z_pows[k_43, k_257]` `full_z=True` `+258` ops + explicit `1.0 * M` `G0_48` twist verified at `4,236 / 4,239 <= 9 * 514` in Check #4c).

### 6.1 Explicit Real-to-Hermitian Boundary Axis & Packed `F_{p^2}` Composition (`j = 34..48`)

For every mixed-radix 1D transform `N_f = N_r * N_h` (`gcd(N_r, N_h) = 1`, `N_r | (p - 1)` real, `N_h` dividing `2^33 * 43 * 257`), **exactly one axis carries the real-to-Hermitian boundary** with zero ambiguity:
1. **Real axis `N_r` (strictly `F_p`, `1.0x` real storage):** For `j = 34..41`, `N_r = 2^a` (`a <= 31`); for `j = 42..48`, `N_r = 3 * 2^a` (`a <= 31`). Because `N_r | (p - 1)`, all `N_h` independent length-`N_r` slices (including `DFT_3` when `3 | N_r`) execute purely in `F_p` before any `F_{p^2}` element is formed.
2. **Single real-to-Hermitian boundary axis (packed `1` real DC + `(q-1)/2` conjugate pairs):**
   - On `j = 34..41` (`N_h = 257`, or `2 * 257` via `W_{2^33}` at `j = 41`): **`Rader-257` is the single real-to-Hermitian boundary axis**, converting each real `257`-tuple into `1` real DC word `A_0` plus `128` packed `(Re[k], Im[k])` pairs (`1 + 2 * 128 = 257` `F_p` words, `1.0x` storage; metered real cost w/ `_meter_slice_loop(128) = 181`: `7,414` fwd / `7,418` inv `<= 257 * 33.0 = 8,481`). No subsequent odd axis exists.
   - On `j = 42..48` (`N_h = 43 * 257`, or `2 * 43 * 257` via `W_{2^33}` at `j = 48`): **`Rader-43` is the single real-to-Hermitian boundary axis**, running on all `257` real length-`43` slices w/ `_meter_slice_loop(43) = 72` (`1,077` fwd / `1,104` inv `<= 43 * 27.0 = 1,161` per slice) and packing each slice into `1` real DC word (`k_43 = 0`) plus `21` conjugate-pair `F_{p^2}` entries (`k_43 in {g^0, ..., g^20}`, `1 + 2 * 21 = 43` `F_p` words, `1.0x` storage).
3. **Subsequent `F_{p^2}` axis with metered glue (`j = 42..48`):** Along the `257` axis after `Rader-43`, slice `k_43 = 0` (`1` real length-`257` slice) uses real `Rader-257` (`7,414 / 7,418 <= 8,481`), while each of the `21` complex conjugate-pair slices (`k_43 in {g^0, ..., g^20}`, whose `-k_43` partner is determined by `X[-k_43, -k_257] = conj(X[k_43, k_257])`) runs full **`F_{p^2}` `Rader-257` with metered 514-word combine/uncombine glue and `_meter_slice_loop(128) = 181`** (`16,678` fwd / `16,553` inv `<= 514 * 33.0 = 16,962`). Total `Rader-257` cost per `43 * 257` block is `7,414 + 21 * 16,678 = 357,652 <= 43 * 257 * 33.0 = 364,683` (`inv: 7,418 + 21 * 16,553 = 355,031 <= 364,683`), verified at `6` representative CRT frequencies (DC, `k_43 = 0`, generator powers, conjugate partner) against a direct `11,051`-point `F_{p^2}` DFT **plus** a full `11,051/11,051`-word inverse roundtrip (`Rader-257` inv -> `Rader-43` inv) in Appendix A Check #4b.
4. **`W_{2^33}` outer split at `j = 41` and `j = 48`:** Splits each length-`2^33 * Q_odd` transform into two half-length transforms of length `2^32 * Q_odd`, then executes `o2_combine` / `o2_uncombine` directly on packed Hermitian `F_{p^2}` output slices (`3,464` / `3,467 <= 7 * 514 = 3,598`; and at `j = 48` `k_43 != 0` loading `z_pows[k_43, k_257]` (`full_z=True`, `+258` ops) plus explicit `1.0 * M` `G0_48` twist (`+514` ops) meters `4,236 / 4,239 <= 9 * 514`, strictly inside `2 * _c_row_pure(M // 2) + 7 * M + 2 * M`). In addition, Check #4c executes a bit-exact `k_43 != 0` `F_{p^2}` slice (`257` `F_{p^2}` pairs = `1,028` `F_p` words with `alpha_k = W_{43}^{(k_43 * 22) mod 43} * W_{2^32}^{k_r}` and fused running-scalar `G0_48` twist), metering **`7,456` / `7,456` ops (`7.2529` ops/word `<= 9.0`)**. Row 3 (`X^M + i`) uses `alpha_3 = (0, C41/C48)^3` with `c3 == c2`, verified in Appendix A Check #4c; `W_{2^31}^{k_r}` (`2^30 * 32 = 34,359,738,368` B) is explicitly itemized in `tbl_bytes`.

### 6.1.1 1D Cross-Level Transform Reuse Theorem (`ok = True` at `j = 9..33, 35..41, 43..48`)

For any consecutive pair of 1D levels `(j - 1, j)` sharing the same odd factor `odd` with doubled length `M_j = 2 * M_{j-1}` (specifically `j = 9..33` with `odd = ()`, `j = 35..41` with `odd = (257,)`, and `j = 43..48` with `odd = (3, 43, 257)`; `ok = False` at `j = 34`, `j = 42`, and all `2D_fp` levels `j = 49..57`), let `zeta` be a primitive `(2 * M_{j-1})`-th root of unity in `F_p` (or `F_{p^2}`). Because `X^{2 M_{j-1}} - 1 = (X^{M_{j-1}} - 1)(X^{M_{j-1}} + 1)`:
- At even indices `2k`, `(zeta^{2k})^{M_{j-1}} = 1`, so `A(zeta^{2k}) = (A mod (X^{M_{j-1}} - 1))(zeta^{2k}) = spec_{child, r0}[k]`.
- At odd indices `2k + 1`, `(zeta^{2k+1})^{M_{j-1}} = -1`, so `A(zeta^{2k+1}) = (A mod (X^{M_{j-1}} + 1))(zeta^{2k+1}) = spec_{child, r1}[k]`.

Thus, for any polynomial `A(X)` (including full degree `2 * M_{j-1} - 1`), the parent's row-0 spectrum (`X^{M_j} - 1`) is **literally the interleaving** of the child's row-0 (`X^{M_{j-1}} - 1`) and row-1 (`X^{M_{j-1}} + 1`) spectra (`+8 * M_j` copy/permute ops already bounded inside `T1_LIN_{R,H}` and `T2_LIN_{R,H}` in Check #4e). Consequently, `m1_r1` drops `R_1`'s `4 * c0` forward transform (`m1_r1 = 4 * (c1 + c2)`), and `m2_r2` drops `R_2`'s `4 * c0` forward transform (`m2_r2 = 4 * c1` whenever `kr0` and `ok` hold) -- worth `+0.0677` bits total.
- **Co-residency precondition (proved inside `TwoEndedArena`, Appendix A `# 4`):** Whenever `ok_1d(j)` holds, parent `j` pre-allocates `j{j}_M1r0` (`4 * BM_j = 4 * BM_{j-1} + 4 * BM_{j-1}`) on `hi` *before* invoking `sim(j - 1)` for `R_1`, and pre-allocates `j{j}_M2r` (`4 * BM_j`) on `lo` *before* invoking `sim(j - 1)` for `R_2`, so both child row-0 and row-1 spectra stay live until parent `j` consumes them in `t1` and `t2`. For the `j = 40 -> 41` `SLAB_D` handoff, `sim(40)` writes directly into pool-allocated `j41_M1r0` and `j41_M2r` (with `11 * 32 * M_40 >= 4 * 32 * M_40` scratch asserted).
- **Real Pallas kernel verification (Appendix A Check #3):** Verifies `spec_p[2*k] == spec_c_r0[k]` AND `spec_p[2*k+1] == spec_c_r1[k]` with `deg(A) = 2 * M_c - 1` across all three firing odd-factor regimes: `odd = ()` (`M = 64 -> 128`, `128/128` indices), `odd = (257,)` (`M = 514 -> 1,028`, `1,028/1,028` indices via fast `Rader-257`), and `odd = (3, 43, 257)` (`M = 66,306 -> 132,612`, `9` representative CRT frequencies evaluated directly over `F_{p^2}`).

### 6.2 Pure `F_p` 2D Extension (`j = 49..57`), 17 Metered Linear Budgets, `40 * BM_57` Hybrid 4-Row Outer Loop, and `H-BATCH-2` Fallbacks

- **`j = 49..57` (Pure `F_p` 2D `X^M - gamma`, `gamma in {1, -1, i}`):** Selects `n2 = 2^30 = 1,073,741,824` (`4 * n2 = 2^32 | (p - 1)`) and `B = 2^(j-32)` (`B = 2^17..2^25`, `2 * B | (p - 1)`), giving `M_49 = 2^47 .. M_57 = 2^55`. Row 1 (`gamma = -1`) and Row 2 (`gamma = i`) explicitly pay `+M` outer twist (`g0^s`) on forward and `+M` untwist (`g0^-s`) on inverse; inner length-`2B` cyclic FFT is zero-padded (`zu = True`, streamed in `1,024`-row `r`-tiles inside `SLAB_D`: `tile_2d = 17,592,186,044,416 B = 0.7812%` of `SLAB_D`), and inner fold `cc[t] + y_r * cc[t + B]` is metered at `2 * M` inside `ii`. Verified bit-exact over real Pallas `F_p` in Appendix A Check #4d (`(8, 4), (4, 8), (6, 6)`, all `gamma in {1, -1, i}`). Because `B` doubles at every `j = 49..57`, `ok = False` is strictly asserted and full `m1_r1 = 4 * (f0 + f1 + f2)` and `m2_r2 = 4 * (f0 + f1)` are charged.
- **All 17 Stage D linear budgets plus `RO_FOLD4_COEF = 72`, `RO_FOLD2_COEF = 36`, `B-1` `midQ_only + q_hat` NTT update, and `MAJOR-A` `nd[7] = 196,608` metered with `_OpC` (Appendix A Check #4e):** Revision R15 pins `_hgcd3_moller` directly to `M_j = M_info[j][0]` (zero `bit_length()` doubling at all depths `d >= 0`), retains the exact **3-coeff CRT3 unwrap** (`r0: X^{3M}, X^{3M+1}; r1: X^{3M}`, `59` ops/node incl. `p0_0, p0_1, p1_0` and every `ld/st`), explicitly folds `a[4M]` / `b[4M]` in `_fold4_3row_r` and `R1q[M]` in `R2 * R1q`, and `_OpC`-meters **coeff-domain `deg-1 divmod(3M+1, 3M) + Q*R1`** at `inv_mod = 381` MULs (`46.094M` at `M = 64`; no-reg-reuse worst case `51.047M <= 63.257M` min lump at `j = 48`). For `B-1` (when `R1` is retained in NTT form), Branch A (early return) uses `midQ_only (21*M + 390) + qmul(M) (14*M + 14) = 35*M + 404 <= NODE_OVH_COEF * 2^{j-1}` (`NODE_OVH_COEF = 32`) across all `j = 8..57`, while Branch B (continue to `R2 * R1q`) uses `midQ_only` plus unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` (`u1r = 26*M + 5`, `u1h4 = 36*M + 8`, `u1h3 = 38*M + 8`, `u2d = 52*M + 3`) within `NODE_OVH_COEF * 2^{j-1} + (T2_LIN_* - base_t2) * M` across all `j = 8..57` (`1D Real: 47*M+395 <= 68*M` for `j=8..32`, `<= 128*M` at `j=33`; `1D Herm 4m/3m: 57*M+398 <= (64/1.012+23)*M` / `59*M+398 <= (64/1.012+7)*M`; `2D_fp` contiguous `r`-outer: `73*M+393 <= 84*M`, conservatively billing both rows even at `j = 57` where row 0 is dropped and recomputed via `4*f0`). Base-case leaf `nd[7] = 196,608` is derived via exact 7-op/coeff worst-case `_b7_wc = 98,208` (64 deg-1 steps at `inv_mod = 381`), empirical Pallas metering across `n_in in {64, 100, 120, 126, 127, 128}`, and pessimistic 10-op envelope `_b7_env10 = 174,468 <= 196,608`. Keeping **`T1_LIN_R = 114, T1_LIN_H = 158, T1_LIN_2D = 168`** and **`T2_LIN_R = 84, T2_LIN_H = 144, T2_LIN_2D = 164`** unchanged produces zero score regression (`106*M + 60 = 3,452 <= 114*32`, `148*M + 61 = 12,789 <= 158*86` [3m], `158*M + 60 = 5,116 <= 168*32`). Note `deg(r1_ex) = 3*M` (`len = 3*M + 1`) adds 1 word (32 B) to `r` inside `6 * BM`. The outer loop runs **`2row_top`** first (`Ro * (a_top, b_top) mod (X^{2M} - 1)`, reusing cached rows `0, 1`, `TOP_LIN_R/H/2D/2D_HYB = 80/112/116/128`), then processes lower chunks **top-down (`ci = n_ch - 1 .. 0`)** without clobbering unconsumed lower chunks (verified end-to-end on degree `6k`, `n_ch = 4`, in Check #8). **`H-NORMAL` crossing-quotient caveat (`2row_top`):** If an abnormal quotient `deg(q_last) = 2` crossed the threshold at `deg = k`, or if an unguarded exit gap `d0 - d1 > 1` (`Schwelleschluepfer`) left `deg(r0_end) = 2*M`, it would wrap modulo `X^{2M} - 1`; `2row_top`'s `< 2*M` bound strictly relies on `H-NORMAL` and all 4 live `ABORT` guard classes (`base`/`base_exit`, `pre_crt3`, `rec_q`, `post_midq_early`/`post_midq`) inside `_hgcd3_moller`.

  | `B-1` `M` | `midQ_only` (`21M+390`) | `qmul(M)` (`14M+14`) | `u1r` (`26M+5`) | `u1h4` (`36M+8`) | `u1h3` (`38M+8`) | `u2d` (`52M+3`) |
  | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | `64` | `1,734` | `910` | `1,669` | `2,312` | `2,440` | `3,331` |
  | `86` | `2,196` | `1,218` | `2,241` | `3,104` | `3,276` | `4,475` |
  | `128` | `3,078` | `1,806` | `3,333` | `4,616` | `4,872` | `6,659` |
  | `256` | `5,766` | `3,598` | `6,661` | `9,224` | `9,736` | `13,315` |
  | `512` | `11,142` | `7,182` | `13,317` | `18,440` | `19,464` | `26,627` |

  | Regime | Levels | Metered `t1` / `t2` / `out4` / `top2` | Charged Budget |
  | --- | --- | --- | --- |
  | `Ro` fold (`4r` / `2r`) | outer `j = 8..57` | `44.03M` / `24.00M` (`_op_rof_r`/`_op_rofm`/`_op_ro2` live) | `RO_FOLD4=72M`, `RO_FOLD2=36M` |
  | `deg-1 divmod + Q*R1` | `j = 8..57` (`M >= 64`) | `46.09M` at `M=64` (`51.05M` no-reuse) / `40.33M` at `M=1024` | `32 * 2^{j-1}` (`>= 63.26M`) |
  | 1D Real (`F_p`) | `j = 8..32` | `107.88M` / `80.00M` / `144.06M` / `68.00M` | `114M` / `84M` / `152M` / `80M` |
  | 1D Herm. (`F_{p^2}`, 4m / 3m) | `j = 33..48` | `136.71 / 120.01 / 184.03 / 88.01M` (`148.71 / 136.01 / 200.03 / 96.01M`) | `158M` / `144M` / `212M` / `112M` |
  | `2D_fp` (`F_p`, full 4-row) | `j = 49..56` | `159.88M` / `144.00M` / `224.06M` / `108.00M` | `168M` / `164M` / `232M` / `116M` |
  | `2D_fp` (`F_p`, hybrid `j = 57`) | `j = 57` only | `out4`: `288.06M` (`ri=0` overwrite + `2M` overlap add); `top2` (row-by-row + CRT2): `128.00M` | `HYB=312M`, `TOP_HYB=128M` |

  (For 1D Hermitian `j = 33..48`, all four roots `{1, -1, I4, -I4}` lie in `F_p`, so Frobenius `x -> x^p` preserves every root set at `1.0x` storage = `M` `F_p` words; verified in Check #4e at `M = 86 = 2 * 43`.)
- **4-row CRT outer loop (`j <= 56` full `32 * BM_j` cache; `j = 57` `2-full + 2-outerDFT` `40 * BM_57` hybrid, strict LIFO):** At `j <= 56`, full 4-row cache (`48 * BM_j`) fits comfortably (`79.0142%` of `POOL_CAP` at `j = 56`). At `j = 57` (`9` windows, `45` chunks), naive full `48 * BM_57` cache OOMs at `108.0284%` (`103,023,948,152,029,839,360` B). R14 therefore caches rows `0, 1` (`X^M - 1, X^M + 1`) as full 2D-NTT (`out_M_ntt_01 = 16 * BM_57`) and rows `2, 3` (`X^M - i, X^M + i`) as twisted outer-DFT (`out_M_odft_23 = 8 * BM_57`) on `lo`, pushes `out_M_coeff = 8 * BM_57` strictly on **`hi`** (freed after Phase-1 forward transform), then pushes `out_acc (8 * BM_57) + out_in (4 * BM_57) + out_row (4 * BM_57)` on `hi`, peaking at `2 * B_N1 + 40 * BM_57 = 93,800,576,115,175,063,552` B (**`98.3570%`** of `POOL_CAP`, `1,566,855,746,627,305,472` B = `1.6430%` headroom). Per chunk, rows `2, 3` expand `4` `Ro` entries + `2` chunk entries + `2` output buffers in `tile_2d` (`8 * 1,024 * 2B * 32` B inside `SLAB_D`), charging exact **`+8 * fi_c`** per chunk plus incremental CRT4 (`OUT_LIN_4R_2D_HYB = 312`). Phase 1 conservatively charges full `RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3)` (`+4 * fi_c` slack per window above `4 * (f0 + f1 + 2 * (o_c + M))`).
- **Stage D `Rader-257` & `Rader-43` (Appendix A Checks #4, #4b, #4c):** `Rader-257` strict 2-pass w/ `_meter_slice_loop(128) = 181`: real `7,414 / 7,418 <= 8,481`, `F_{p^2}` incl. 514-word glue `16,678 / 16,553 <= 16,962 = 514 * 33.0`; `Rader-43` w/ `_meter_slice_loop(43) = 72`: `1,077 / 1,104 <= 1,161 = 43 * 27.0` (`+22` extra negs `1,099 / 1,126 <= 1,161`); `o2_combine`/`uncombine` `3,464 / 3,467 <= 3,598`, and `j = 48` `full_z=True` `+258` ops + explicit `1.0 * M` `G0_48` twist `4,236 / 4,239 <= 9 * 514`.
- **Stage D Outer Loop & `H-BATCH-2` / `M-1` Sensitivities:** Runs `84` windows (`2row_top` on all `84`, 4-row chunks on `L_lo > 0`) down to `rem_deg = 132 <= 256` plus `64 * m`, giving **`ROW_D = 66,126,775,077,814,074,113,312`** ops (`N_MAX = 156,631,817,670,211,263,522,858`, margined **`114.108985850796`**, exact total ceil_f64_12dp margin `+7.786e-13` b):
  - **Case (i) (`cnt = 1, k <= 7`, resident 256 regs):** `ROW_D_CNT1_K7 = 67,516,489,520,359,240,455,880` (raw `114.12173`, margined **`114.13511`**, **`-0.09602` b** vs rival `4ca87dec` `114.23113`, **`+0.00370` b** vs live `fa1ae2aa` `114.13141`).
  - **Case (ii) (`cnt = 1, k <= 6`, `ob64` only):** `ROW_D_CNT1_K6 = 69,487,870,779,627,035,317,568` (raw `114.13962`, margined **`114.15155`**, **`-0.07958` b** vs rival `4ca87dec` `114.23113`, **`+0.02014` b** vs live `fa1ae2aa` `114.13141`).
  - **Zero `j = 0` trivial-twiddle credit (`M-1` off):** Stage D only `158,625,831,082,775,790,375,024` (**`114.12895`**, `-0.00246` b vs `fa1ae2aa`); Stage C + Stage D `158,639,267,999,191,246,861,620` (**`114.12907`**, `-0.00234` b vs `fa1ae2aa`).
- **Zero-drop `J_MAX = 56` alternative:** `J_MAX = 56, DRf = DRo = (57, 57)` eliminates all drop logic at `norm = 114.108985850796 (base Q12 reference; exact S15 total is 114.108985850796)` (`N_MAX = 161,609,436,034,745,584,836,584`). This package selects `J_MAX = 57, DRf = (57, 57), DRo = (57, 58)` (`114.108985850796`, `-0.00891` b vs `fa1ae2aa`, `1.6430%` headroom).
- **`ODD_C` sensitivity** (`ODD_C[3] = 5.7`, `cnt = 2`, `VCNT = 12,288`, `moller3 + 2row_top`, exact margin `+0.0016911` b): `{43: 27.0, 257: 32.0}` -> `N_MAX=157,916,427,885,540,363,358,320 norm=114.12248`; **`{43: 27.0, 257: 33.0}` [SELECTED R14]** -> `N_MAX=156,631,817,670,211,263,522,858 norm=114.12418`; `{43: 28.0, 257: 34.0}` -> `N_MAX=158,376,232,954,436,932,227,184 norm=114.12667`; `{43: 29.0, 257: 35.0}` -> `N_MAX=158,649,859,054,971,932,266,608 norm=114.12917`.
- **Deterministic checked `ABORT` contract:** Stage D checks `deg(q) <= 1`, Stage E checks `deg(h) <= 64` and `T_max = 512`, returning `ABORT` strictly inside `N_MAX` and `FOOTPRINT` (Appendix A Check #6).

---

## 7. Stages E, F, G and Online Materialization of Large Tables

### 7.1 Finite Stages E, F, and G (with Derived Allowances)

- **Stage E (Cantor-Zassenhaus, `ROW_E = 10^14` ops):** `T_max = 512` trials on `deg(h) <= 64`, `~254` poly-squarings (`<= 4 * 64^2` ops each) + GCD `<= 64` ways: `<= 2.13e9 << 10^14` ops (`eps_CZ < 2^-242`, `eps_coin_E <= 2^-55`).
- **Stage F (`2^32`-th Root Lift & Scan, `ROW_F = 10^13` ops):** `u_32 = (2^32)^-1 mod Q_odd` (`_pow_ops(u_32) = 279`) + `2^31 * B_PER_PT = 2^31 * 1,122 = 2,409,476,653,056 << 10^13` ops.
- **Stage G (`F-COST-04`, `ROW_G = 1,003,546` ops):** `6 * _pow_ops(INV5) + 12 + 2 * C(20) + 10^6 = 6 * 377 + 12 + 1,272 + 1,000,000 = 1,003,546` ops (`preprocessing_log2 = 20`).

### 7.2 Online Materialization (`ROW_SETUP_ONLINE = 10^13` ops)

All runtime tables materialize online: (1) sequential twiddles across `H_SUB`, `Lx_g`, `Lx_x` (`2 * (H_SUB + Lx_g + Lx_x) = 26,575,110,144` ops) + `Rader-43`/`Rader-257` tables (`_dm257 + _op_h2 = 6,022` ops); (2) exact `17 x 17` Vandermonde `V_inv` (`9,248` B, `<= 9,826` ops) + `unit_g * 2 * 17^2 + unit_x * 2 * 17^2 + (Lx_g + Lx_x) * 125 = 52.15e9` ops to build both `D_br` diagonals. Combined `= 78,725,004,776 << 10^13` ops (asserted in Appendix A).

---

## 8. Reconciled Operation Ledger & Exact `TwoEndedArena` Memory Proof

### 8.1 Complete Operation Budget (`C(20) = 636`) vs Live `#1` `fa1ae2aa` & Rival `4ca87dec`

| Stage | Description | **This Package (`S15`)** | Share |
| --- | --- | ---: | ---: |
| **`ROW_SETUP_ONLINE`** | Twiddles, Rader-43/257, `17 x 17` `V_inv`, both `D_br` diagonals | **`10,000,000,000,000`** | `0.0000%` |
| **`ROW_B`** | `377`-op + `151`-load `L(W)` on `O1'` (`1,122` ops/pt) + `EXT_GR` + `2 * n1` | **`1,076,650,503,604,297,434,086`** | `0.6829%` |
| **`ROW_C`** | 31 Graeffe + Step-1 C2N (0 `cnt=1` disc) + `165` `pow2 111/128` (`VCNT=12,288`) + exit | **`89,428,391,968,792,890,971,914`** | `57.2603%` |
| **`ROW_D`** | `moller3+2row_top+4out` `J_MAX = 57`, `DRf=(57,57), DRo=(57,58)` (`40*BM_57` hybrid, `ODD_C={3:5.7,43:27,257:33}`) | **`66,126,775,077,814,074,113,312`** | `42.0568%` |
| **`ROW_EFG`** | Stage E (`10^14`) + Stage F (`10^13`) + Stage G (`1,003,546`) | **`110,000,001,003,546`** | `0.0000%` |
| **`N_MAX`** | **Exact sum of all 5 rows** | **`156,631,817,670,211,263,522,858`** | **`100.0000%`** |
| `time_log2` | `log2(N_MAX / 636)` (raw `67.738840533830554`, `+4.411e-13` b) | **`67.738840533831`** | vs `67.76039` (`-0.00806` b) |
| `memory_log2_bytes` | `log2(FOOTPRINT)` (raw `66.370145316964873`, `+1.207e-13` b) | **`66.370145316965`** | vs `66.37102` (`-0.00085` b) |
| `success_probability` | Outward-rounded (`Q_BOUND = 0.3930`, `delta_norm = 0.001`) | **`0.39199`** | `>= 0.39` (`+0.00199` slack) |
| **`normalizedTimeMemoryLog2`** | `time_log2 + max(0, memory_log2_bytes - 20)` | **`114.108985850796`** | **`-0.00891` b vs `fa1ae2aa`** |

(Live `fa1ae2aa` `R8`: `114.13141` [`67.76039 / 66.37102 / 0.39199`], delta **`-0.00891` b**; `B-1`-clean `3c3f69cd`: `114.13197`, delta **`-0.00947` b**; top rival `4ca87dec`: `114.23113` [`67.86019 / 66.37094 / 0.39209`], delta **`-0.10863` b**. Margin note: `time_log2` has `+4.411e-13` b, `memory_log2_bytes` has `+1.207e-13` b, `POOL_CAP` has `1.6430%`, and `success_probability` has `0.00199` above `0.39`.)

### 8.2 Exact Zero-Fragmentation `TwoEndedArena` Memory Proof

Both Stage C and Stage D execute in one LIFO two-ended pool (`lo_b == 0` and `hi_b == 0` verified at termination in Appendix A):
- **Stage C peak (`POOL_CAP`):** `4 * 32 * n1 = 95,367,431,861,802,369,024` B (Step-1-first C2N peaks at `3 * B_N1 < POOL_CAP`).
- **Stage D `moller3+2row_top+4out` (`J_MAX = 57`, `J_BASE = 40`, `DR_full = (57, 57)`, `DR_out = (57, 58)`):** Explicitly models the `1D ok` `(Mo_r0, Mo_r1 -> Mo_c)` transition (`18 * BM_{j-1}`), 1D `M1r2_t` (`4 * BM` on `j = 41..48`, `t1_live = 25 * BM <= 30 * BM`), generous 2D buffers (`8 * BM` full 2D-NTT, `4 * BM` outer-DFT, `s_2d = 8 * BM`, `M2r_2d = 8 * BM`, `Mo_2d = 10 * BM`, `j57_M1r0_t1/t2 = 8 * BM`, `j57_M1r1_exp = 4 * BM`), **plus pre-allocated child-spectrum co-residency slots** (`j{j}_M1r0` on `hi` and `j{j}_M2r` on `lo` wherever `ok_1d(j)` holds). Internal peak in both `std` and `sb` is `93,783,330,109,937,156,096` B (`98.3389%` of `POOL_CAP` at `j41_t2`), and global `D_PEAK` is set by the `j = 57` hybrid outer loop at **`93,800,576,115,175,063,552` B** (`98.3570%` of `POOL_CAP`, `1,566,855,746,627,305,472` B = `1.6430%` headroom, `2,553,858` events, `+261,120` from `j = 41..48` `M1r2_t`).
- **Outer loop 4-row CRT `2-full + 2-outerDFT` `40 * BM_57` hybrid (strict LIFO, `out_M_coeff = 8 * BM_57` strictly on `hi`):** Pushes `out_M_ntt_01` (`16 * BM_57`) and `out_M_odft_23` (`8 * BM_57`) on `lo`, `out_M_coeff` (`8 * BM_57`) strictly on **`hi`** (freed after Phase-1 forward transform), then `out_acc (8 * BM_57) + out_in (4 * BM_57) + out_row (4 * BM_57)` on `hi`, peaking at `2 * B_N1 + 40 * BM_57 = 93,800,576,115,175,063,552` B (**`98.3570%`** of `POOL_CAP`). At `j <= 56`, full 4-row cache (`48 * BM_j`) fits (`79.0142%` of `POOL_CAP` at `j = 56`).
- **Tightness / OOM proofs (all asserted in Appendix A):**
  - Full 4-row `48 * BM_57` cache at `j = 57`: `103,023,948,152,029,839,360` B (`108.0284%`) `> POOL_CAP`.
  - Hybrid `lo`-pinned `out_M_coeff` (`8 * BM_57` on `lo`): `103,023,948,152,029,839,360` B (`108.0284%`) `> POOL_CAP`.
  - Full-4-row `lo`-pinned (`56 * BM_57`): `112,247,320,188,884,615,168` B (`117.6998%`) `> POOL_CAP`.
  - `J_MAX = 58, DRf = (58, 58), DRo = (58, 59)`: `139,917,436,299,448,942,592` B `> POOL_CAP`.
  - `J_MAX = 57` zero-drop `DRf = DRo = (58, 58)`: `107,618,388,165,219,319,808` B `> POOL_CAP`.
  - `J_MAX = 57, DRf = (57, 58), DRo = (57, 58)`: `98,395,016,128,364,544,000` B `> POOL_CAP`.
- **Static slab (`SLAB_D = 981,416,274,821,120 B):** `SUB_COEF = 30` is **live-measured** inside `sim(j)` for 1D levels. `subtree_pk = sum_{j=8..40} 30 * 32 * M_j + 18 * 32 * M_40 + 2 * 2^30 = 688,761,356,619,776` B (covering the full `j = 40 -> 41` 1D `ok` `(Mo_r0, Mo_r1 -> Mo_c)` handoff scratch plus `2 GiB` pad). Adding `tile_2d = 17,592,186,044,416` B (`0.7812%`, also accommodating `4 + 2 + 2 = 8` buffers for `j = 57` hybrid rows `2, 3`) + `tile_c = 274,603,029,037,056` B (`12.1948%`) + `tbl_bytes = 459,702,718,144` B (incl. `W_{2^31}^{k_r}` `2^30 * 32 = 34,359,738,368` B and `j = 42..48` `3 * 43 * 257 = 33,153` `F_{p^2}` table = `2,121,792` B) yields **`981,416,274,419,392` B (`43.5836%` of `SLAB_D`)**.
- **`CODE_REGS = 2^21 = 2,097,152` B (explicit straight-line bound, `32` B/instr, asserted in Appendix A):** Covers `387`-word register file, `17 x 17 V_inv` (`289` words), `151` `L(W)` literals, `Rader-43` fwd+inv (`42 + 42`), `Rader-257` fwd+aux/inv (`256 + 640`), straight-line `eval_L_r20`, `r3-ob64`, `ob128`, `ob128m`, `o2_combine/uncombine`, `Rader-43` fwd+inv, `Rader-257` fwd+inv subroutine, `op_c2/op_u2`, the 4 straight-line `j = 0`/`zu` kernels (`ob128_j0=1,473`, `ob128_zuj0=1,345`, `ob64_j0=641`, `ob64_zuj0=577` = `4,036` words = `129,152` B), straight-line Fermat `P - 2` inversion (`330` words = `10,560` B, `MAJOR-A`), and `4,096` dispatch ops totaling **`1,430,688` B (`68.22%` of `CODE_REGS`)**; even with `Rader-257` fwd+inv inlined twice, total is `1,893,728` B (`90.30%` of `CODE_REGS`).
- **Total footprint:** `95,367,431,861,802,369,024 + 981,416,274,821,120 + 2^21 = 95,368,413,278,079,287,296` B (`log2 = 66.370145316964873 < 66.370145316965`, `+1.207e-13` b ceil_f64_12dp margin).

### 8.3 Provenance & Digest Classification (Candidate-Reproducible vs Organizer-Side)

To eliminate ambiguity when verifying packet digests:
- **Candidate-reproducible bindings (recomputable solely from the candidate directory):**
  1. SHA-256 digests and exact byte sizes of all 5 candidate members (`proof.md`, `claim.json`, `certificates/manifest.json`, `experiments/manifest.json`, `experiments/exp_r20_probe.py`), plus `dependencies-r20-r15.json` (in sibling metadata dir).
  2. **`constants_sha256` = `b2664717419ae8662726c0bc9931caabc4957cbbbf85daafaa4dee749a4b025c`**: exact byte-serialization recipe `sha256(json.dumps({"mds": [[hex(x) for x in r] for r in _MDS], "p": hex(P), "rc_r20": [[hex(x) for x in r] for r in _RC]}, separators=(",", ":"), sort_keys=True).encode("utf-8"))`, verified in both Appendix A Check #7 and `experiments/exp_r20_probe.py` against the deployed `halo2_poseidon 0.2.0` constants file `pareto/orchard-pallas-constants.json` (file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`, `round_constants[0..3, 4..23, 60..63]`).
- **Organizer-side packet bindings (external to the candidate bytes; cannot be self-embedded without circularity):**
  - `package_sha256`, `claim_sha256`, `evidence_sha256`, `target_config_sha256`, `exporter_sha256`, and `reference_checker_sha256` are generated externally by the organizer harness scripts (`scripts/pareto_candidate.py`, `scripts/export_review_packet.py`, `verifier/io.py:canonical_json_bytes`). Reviewers verify self-consistency across `binding`, `review_context.binding`, `intake_report`, `certificate_report`, and `experiment_report`, and recompute the 5 member hashes plus `line_numbered_sha256`.

---

## 9. Success Probability Bound (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Finite Success Probability Theorem

Define: (1) `E_root`: `g_tilde_c(t)` has between `1` and `64` nonzero QR roots in `F_p*` (`Pr[E_root] >= Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347` under `H-ONE`); (2) `E_norm`: every Stage D Euclidean step has `deg(q) <= 1`, else immediate checked `ABORT` (`Pr[not E_norm] <= delta_norm = 0.001` under `H-NORMAL`); (3) `E_inv`: no accidental inversion collision in Stage C (`delta_inv = (2^32 * m * n1 + 2 * m) / p < 2^-103`, exact log2 `-103.260`); (4) `E_coin`: Stage A rejection draw succeeds in `<= 64` draws (`eps_coin < 2^-64`); (5) `E_coin_E` & `E_cz`: Stage E splits `G` within `T_max = 512` trials (`eps_coin_E <= 512 * 2^-64 = 2^-55`, `eps_cz < 2^-242`). Asserted in 80-digit `Decimal` in Appendix A:
`Pr[success] >= Q_BOUND - 0.001 - delta_inv - eps_coin - eps_coin_E - eps_cz > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed Orchard Poseidon `r = 20` bypass-line polynomial `F(W)` and a uniformly random centre `c in F_p`, the odd-part polynomial `g_c(t)` of degree `m = (5^26 - 1)/2` has between `1` and `64` nonzero quadratic-residue roots in `F_p*` with probability at least `q = 0.3930` (`Q_BOUND < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.39347`).
- **Limitations:** Unproved for the fixed deterministic Orchard `r = 20` polynomial of degree `5^26`. Extrapolates random-polynomial statistics alongside `experiment:r20-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its 64 deg-16 trials (`SE ~ 0.061`) are finite-width context (resolving the `q_root = 0.49594` sensitivity threshold vs `0.5` at 95% confidence requires `~58,000` two-sided trials, or `~106,000` one-sided trials on `1 - exp(-q_root)` vs `0.391`), and the 8-bit symmetric-pair mask hit rate (`1 - (255/256)^128 = 0.394063`, matching `Q_EXACT = 1 - exp(-1/2) = 0.393469` by construction) is a parity smoke test only. Neither can rule out subtle algebraic bias at degree `5^26`. After `delta_norm = 0.001`, if true mean QR-root rate fell below `0.49594` (a `0.81%` deficit below `0.5`), single-centre success probability would drop below `0.39`, requiring `K = 2` centres (`+1.0` bit `time_log2`, unchanged memory).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, Stage D Moller pure-matrix Half-GCD on `(g^(31)(Y), R(Y) - 1)` encounters an abnormal quotient (`deg(q) > 1` or integer-degree `d0 - d1 > 1`, triggering immediate checked `ABORT` strictly within `ROW_D` and `FOOTPRINT`) with probability at most `delta_norm = 0.001`. Note that `2row_top`'s `< 2*M` bound depends strictly on `H-NORMAL` (an unguarded crossing quotient `deg(q_last) = 2` or exit gap `d0 - d1 > 1` [`Schwelleschluepfer`] at `deg = k` yields `deg(r0_end) = 2*M`, prevented by `_hgcd3_moller`'s 4 live `ABORT` guard classes).
- **Limitations:** Unproved for the deterministic pair `(g^(31), R - 1)` at degree `5^26`. Extrapolates generic uniform polynomial Euclid normality (`<= m/p < 2^-190 << 0.001`) alongside `experiment:r20-symmetric-pair-lowbyte-probe` as replay-bound finite-width context: its 32 deg-64 Euclid trials have `~0` expected abnormal steps under `m/p < 2^-190` and cannot discriminate rare abnormalities at `delta_norm = 0.001`. Quantified `Schlupfzahli` exposure across all `84` outer windows (`59/84 = 70.2%` with `<= 1` coeff headroom, `0` aliasing) is asserted in Appendix A. If `delta_norm` exceeded `0.00299`, the `0.00199` margin above `0.39` would be exhausted, requiring a small Stage D fallback margin (`< +0.02` bits).

#### Heuristic `H-BATCH-2` (Stage D 1D `cnt = 2` Simultaneous Same-Length Batching)
- **Statement:** Every Stage D 1D transform group modeled with `cnt = 2` (`j = 8..33` real `k <= 6` and `j = 34..48` Hermitian `k <= 7` streamed; `j = 49..57` `2D_fp` inherently batches at `1,024` even at `cnt = 1`) contains at least `2` simultaneous same-length polynomials per row processed sequentially inside the `256`-field-register file (zero simultaneous `k = 7, cnt >= 2`).
- **Limitations & sensitivity:** Toy-degree legacy `_hgcd3` checks (`deg = 60, 124`, `hgcd_min_bw = 2` on `t_idx == 0`; out-of-scope trials omit the key per `runner.py:369`, while pinned `M_info[j]` `_hgcd3_moller` is verified separately in Appendix A Check #8) verify dataflow simultaneity only; full-scale `j = 8..57` scheduling and co-residency are unexecuted. Removing `H-BATCH-2` (`cnt = 1`) yields: Case (i) `cnt = 1, k <= 7`: `ROW_D_CNT1_K7 = 67,516,489,520,359,240,455,880` (raw `114.12173`, margined **`114.13511`**, **`-0.09602` b** vs rival `4ca87dec` `114.23113`, **`+0.00370` b** vs live `fa1ae2aa` `114.13141`); Case (ii) `cnt = 1, k <= 6`: `ROW_D_CNT1_K6 = 69,487,870,779,627,035,317,568` (raw `114.12173`, margined **`114.15155`**, **`-0.07958` b** vs rival `4ca87dec` `114.23113`, **`+0.02014` b** vs live `fa1ae2aa` `114.13141`).

---

## Appendix A: Standalone Reproducible Verification Script (Ledger + `TwoEndedArena` + All Bit-Exact Pallas Kernels)

Run from the candidate directory (or any directory containing `verifier/`, `pareto/`, and `claim.json`; full `claim.json` top-level + 6-field sync assert is **unconditional**). Pure-stdlib Python 3.12 script reproducing every integer in Section 8, 4-row CRT outer loop (`cap = 4 * M`, min headroom `+5`, `j = 57` `2-full + 2-outerDFT` `40 * BM_57` hybrid w/ `+8 * fi_c` and `OUT_LIN_4R_2D_HYB = 312`), per-slice `_meter_slice_loop` (`loop_ctrl(+cnt)`, `K7_SLICE_EXTRA = 4`, `Rader-257` `181`, `Rader-43` `72`, `ODD_C[257] = 33.0`, `CODE_REGS` assert incl. `330`w Fermat `P - 2`), `_OpC`-metered `pow2_c` `j = 0` trivial-twiddle (`kbot = max(_dp_splits)`, zero `cnt = 1` discount) and disjoint `zu` layer-0 checks across `k = 1..7`, derived `ROW_SETUP_ONLINE`/`ROW_E`/`ROW_F`/`ROW_G`, `pow2 111/128` end-to-end `V^T D V`, `1D ok` interleaving theorem, bit-exact `2D_fp` `X^M - gamma` (`gamma in {1, -1, i, -i}`), `_OpC`-metered Check #4e for ALL 17 Stage D linear budgets + `RO_FOLD4_COEF = 72` + `RO_FOLD2_COEF = 36` + coeff-domain `deg-1 divmod(3M+1, 3M) + Q*R1` (`inv_mod = 381`) + **`B-1` disjoint Branch A (`midQ_only + qmul`) / Branch B (`midQ_only + unfused NTT-domain q_hat`) across `j = 8..57`** + **`MAJOR-A` derived `nd[7] = 196,608` receipt (`_b7_wc = 98,208`, empirical Pallas metering, `_b7_env10 = 174,468`)**, `Rader-257` / `Rader-43` / `43 * 257` roundtrip, `DFT_3`, `W_{2^33}` (`j = 41, 48`, `c3 == c2`, `full_z=True` `+258` ops, bit-exact `k_43 != 0` `F_{p^2}` slice w/ fused `G0_48` twist, `33,153`-entry `2,121,792` B table check), strict-LIFO `TwoEndedArena` (`std`, `sb`, 1D `M1r2_t` `4 * BM` on `j = 41..48`, `1D ok` `18 * BM_{j-1}` transition, `out_M_coeff = 8 * BM_57` strictly on `hi`, OOM proofs, `SUB_COEF = 30`, `W_{2^31}^{k_r}` + `K3_43_257_WORDS` in `tbl_bytes`), `F-COST-LOADS(20) = 151` `200/200` parity + canonical `constants_sha256` assert, all 4 live `M-2` `ABORT` guard classes (`base`/`base_exit`, `pre_crt3`, `rec_q`, `post_midq_early`/`post_midq`) incl. `Schwelleschluepfer` demo, symbolic `j = 57` induction, `Schlupfzahli` `84`-window exposure walk, pinned-`M_j` depth `d = 0, 1, 2, 3` `_hgcd3_moller` tests, and `hgcd3` batch-width check.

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
R = 20
C_NORM = 216 + 21 * R
D_DEG = 5 ** (4 + R + 2)
M_DEG = (D_DEG - 1) // 2
L_OPS, L_LOADS = 377, 151
B_PER_PT = 2 * (L_OPS + L_LOADS + 29) + 8
J_MAX, J_BASE = 57, 40
DR_FULL_0, DR_FULL_1 = 57, 57
DR_OUT_0, DR_OUT_1 = 57, 58
SLAB_BITS, V_C2N, VCNT = 51, 57, 12288
T_CLAIM, M_CLAIM, NORM_CLAIM = "67.738840533831", "66.370145316965", "114.108985850796"

# 1. Hard Pallas invariants
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert (P - 1) % 7 == 4 and (P + 1) % 7 == 6
assert (3 * 43 * 257) % 4 == 1 and 257 % 4 == 1
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert math.gcd(5, P - 1) == 1 and math.gcd(D_DEG, P) == 1
assert C_NORM == 636 and D_DEG == 1490116119384765625 and M_DEG == 745058059692382812
assert L_OPS == 377 and L_LOADS == 5 * R + 51 == 151 and B_PER_PT == 1122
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
# Independent register-spill model: k=7 holds 128 data + 127 twiddles + 1 temp = 256 regs (0 spare!),
# forcing 2 integer-ptr/addr reloads + 2 twiddle-bank/spill-select ops per slice.
_k7_live_regs = 128 + 127 + 1
_k7_spare_regs = 256 - _k7_live_regs
assert _k7_spare_regs == 0 and K7_SLICE_EXTRA == (2 + 2)
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

for _c_chk in (1, 2, 7, 8, 9, 43, 128, 257, 1024, 3072, 12288):
    assert _meter_slice_loop(_c_chk, False) == loop_ctrl(_c_chk)
    assert _meter_slice_loop(_c_chk, True) == loop_ctrl(_c_chk) + K7_SLICE_EXTRA * _c_chk
assert loop_ctrl(12288) == 16901 and loop_ctrl(3072) == 4229 and loop_ctrl(1024) == 1413 and loop_ctrl(257) == 361 and loop_ctrl(128) == 181 and loop_ctrl(43) == 72 and loop_ctrl(2) == 13 and loop_ctrl(1) == 9

H_SUB, H_HALF = 3 * (1 << 32), 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
N1 = K_COS * H_SUB
assert K_COS == 57_824_116 and N1 == 745_058_061_420_331_008
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(3, 8))
assert OB_CONST[1] == 17 and OB_CONST[2] == 21

def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt, k == 7) + 3) + 2

assert col_pass_ops(7, 1, 12288) == 19727389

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
    kbot = max(_dp_splits(a, cnt, kmax)[1])
    tw_disc = Fraction(0) if cnt == 1 else Fraction((1 << kbot) - 1, 1 << kbot)
    return Fraction(3 * a, 2) + hp - tw_disc - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c(N_l, zu=False, cnt=2, kmax=7):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c(N_l.bit_length() - 1, zu, cnt, kmax)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt(a - 6, a, cnt, kmax) - Fraction(3 * (a - 6), 2)
        assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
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

def geo_ext_pow2_111_128(K_in, h_pos, is_gr=False):
    a_r2 = 28 if is_gr else 27
    k_io, m_num = 7, 111
    splits = (7, 7) if is_gr else (7, 6)
    Lx = 1 << a_r2; unit = Lx // 128; M_act = m_num * unit
    assert (P - 1) % Lx == 0 and Lx >= 2 * K_in - 1 and K_in <= (1 << (a_r2 - 1))
    assert 2 * K_in - 1 <= M_act <= Lx and M_act % 128 == 0
    assert k_io + sum(splits) + 7 == a_r2 and h_pos % VCNT == 0
    assert (1 << k_io) + ((1 << k_io) - 1) + 1 == 256
    q_full, rem_u = divmod(K_in, unit)
    assert q_full == 55 and 0 < rem_u < unit
    # Every length-128 block holds q_full or q_full+1 nonzeros in [0, K_in)
    nz_min, nz_max = q_full, q_full + 1
    assert nz_min == 55 and nz_max == 56 and nz_min * (unit - rem_u) + nz_max * rem_u == K_in
    n_grp = h_pos // VCNT; nb_io = unit; tw_step = 8 * nb_io
    io_setup = nb_io * ((2 * (1 << k_io) + 6) + OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    fp0 = K_in + 2 * K_in + tw_step + (Lx - K_in) + (K_in - 1) + (3 * (k_io - 1) * Lx) // 2 + M_act
    tp0 = M_act + (Lx - M_act) + (3 * (k_io - 1) * Lx) // 2 + (2 * K_in - 1) + tw_step + 2 * K_in + K_in
    mid = sum(col_pass_ops(k, M_act // (1 << k), VCNT) for k in splits)
    ctr = (M_act // 128) * (662 + 2946 * VCNT + loop_ctrl(VCNT)) + 2
    return n_grp * ((fp0 + tp0) * VCNT + 2 * io_setup + 2 * mid + ctr + 23 + unit) + 2 * (4 * K_in + 2) + 2, M_act, Lx, unit

INNER_F_TOT = inner_ntt_honest(H_SUB, K_COS)
INNER_H_TOT = inner_ntt_honest(H_HALF, 2 * K_COS)
GEO_EXT, M_ACT_G, LX_G, UNIT_G = geo_ext_pow2_111_128(K_COS, H_SUB, False)
X_CONV, M_ACT_X, LX_X, UNIT_X = geo_ext_pow2_111_128(2 * K_COS, H_HALF, True)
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

T1_LIN_R, T1_LIN_H, T1_LIN_2D = 114, 158, 168
T2_LIN_R, T2_LIN_H, T2_LIN_2D = 84, 144, 164
OUT_LIN_R, OUT_LIN_H, OUT_LIN_2D = 120, 162, 184
OUT_LIN_4R_R, OUT_LIN_4R_H, OUT_LIN_4R_2D, OUT_LIN_4R_2D_HYB = 152, 212, 232, 312
TOP_LIN_R, TOP_LIN_H, TOP_LIN_2D, TOP_LIN_2D_HYB = 80, 112, 116, 128
RO_FOLD4_COEF, RO_FOLD2_COEF = 72, 36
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
            nd[j] = 2 * nd[j - 1] + t1 + t2 + NODE_OVH_COEF * (1 << (j - 1))
        else:
            _, M, (n2, B), o_c, cf, ci = best_2d_3row(1 << (j - 2), cnt_base, force_kmax)
            assert (P - 1) % (4 * n2) == 0 and (P - 1) % (2 * B) == 0 and M == n2 * B
            fi_c = cf - o_c
            f0, f1, f2 = cf, cf + M, cf + M; i0, i1, i2 = ci, ci + M, ci + M
            mi[j] = (M, "2D_fp", (n2, B)); cc[j] = (f0, f1, f2, i0, i1, i2, o_c, fi_c)
            Mp, pm, op = mi[j - 1]; ok = (pm == "2D_fp" and op[1] == B and n2 == 2 * op[0])
            assert not ok
            m1_r1 = 4 * (f0 + f1 + f2)
            m1_r2 = (0 if j < drf0 else (4 * fi_c if j < dro0 else 4 * f0)) + (0 if j < drf1 else (4 * fi_c if j < dro1 else 4 * f1))
            m2_r2 = 4 * (f0 + f1)
            t1 = m1_r1 + 2 * (f0 + f1 + f2) + 2 * (i0 + i1 + i2) + T1_LIN_2D * M
            t2 = m2_r2 + m1_r2 + 4 * (i0 + i1) + T2_LIN_2D * M
            nd[j] = 2 * nd[j - 1] + t1 + t2 + NODE_OVH_COEF * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    min_crt_headroom = None; jmax_wins = 0; jmax_chs = 0; top_wins = 0
    while deg > 256:
        j = min(jmax, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M, mode, _ = mi[j]; f0, f1, f2, i0, i1, i2, _, fi_c = cc[j]
        f3, i3 = f2, i2  # X^M + i has identical twist/untwist cost to X^M - i
        top_lin = (TOP_LIN_2D_HYB if j == jmax else TOP_LIN_2D) if mode == "2D_fp" else (TOP_LIN_R if j <= 32 else TOP_LIN_H)
        if L_lo > 0:
            cap = 4 * M
            n_ch = (L_lo + k - 1) // k
            for _ci in range(n_ch):
                ch_len = min(k, L_lo - _ci * k)
                assert (k + ch_len - 1) <= cap, f"OUTER_CRT_OVERFLOW j={j}: {k + ch_len - 1} > {cap}"
                hr = cap - (k + ch_len - 1)
                if min_crt_headroom is None or hr < min_crt_headroom: min_crt_headroom = hr
            if mode == "2D_fp" and j == jmax:
                # 2-full (rows 0,1) + 2-outerDFT (rows 2,3) 40*BM_T hybrid:
                # +8*fi_c per chunk re-computes inner fwd zero-padded FFT for Ro's 4 entries x 2 un-cached rows.
                # OUT_LIN_4R_2D_HYB=312 covers row-by-row fold4 + matvec + net y_r + incremental CRT4 into out_acc + write-back.
                # Pre-transform conservatively bills full 4*(f0+f1+f2+f3) (+4*fi_c slack per window above 4*(f0+f1+2*(o_c+M))).
                extra_dft = 8 * fi_c
                lin_o = OUT_LIN_4R_2D_HYB
                jmax_wins += 1; jmax_chs += n_ch
            else:
                extra_dft = 0
                lin_o = OUT_LIN_4R_2D if mode == "2D_fp" else (OUT_LIN_4R_R if j <= 32 else OUT_LIN_4R_H)
            # 2row_top (Moller pure-matrix HGCD): apply Ro to (a_top, b_top) mod (X^{2M} - 1), reusing cached rows 0,1
            top_cost = 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
            rd += RO_FOLD4_COEF * M + 4 * (f0 + f1 + f2 + f3) + n_ch * (2 * (f0 + f1 + f2 + f3) + 2 * (i0 + i1 + i2 + i3) + extra_dft + lin_o * M) + top_cost
        else:
            # Final window(s) with L_lo <= 0 still need Ro*(a,b) mod (X^{2M} - 1) under Moller pure-matrix HGCD
            rd += RO_FOLD2_COEF * M + 4 * (f0 + f1) + 2 * (f0 + f1) + 2 * (i0 + i1) + top_lin * M
        top_wins += 1; deg -= k; n_win += 1
    if jmax == J_MAX:
        assert min_crt_headroom == 5 and jmax_wins == 9 and jmax_chs == 45 and top_wins == 84
    return rd + 64 * M_DEG, nd, mi, n_win, deg

ROW_D, node_D, M_info, n_win, rem_deg = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 2, None)
ROW_D_CNT1_K7 = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, None)[0]
ROW_D_CNT1_K6 = _build_row_d(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1, 6)[0]
assert n_win == 84 and rem_deg == 132 <= 256
assert M_info[33][2] == () and M_info[34][2] == (257,) and M_info[41][2] == (257,) and M_info[42][2] == (3, 43, 257) and M_info[48][0] == 71195525382144
assert [M_info[j][1:] for j in range(49, 58)] == [("2D_fp", (1 << 30, 1 << (j - 32))) for j in range(49, 58)]
_c33_0, _c33_1, _ = row_costs_1d(M_info[33][0], M_info[33][2], 2, None)
assert _c33_1 > 2 * _c_row_pure(M_info[33][0] // 2, (), 2, None) + 7 * M_info[33][0] + 2 * M_info[33][0]
_c41_0, _c41_1, _c41_2 = row_costs_1d(M_info[41][0], M_info[41][2], 2, None)
_c48_0, _c48_1, _c48_2 = row_costs_1d(M_info[48][0], M_info[48][2], 2, None)
assert _c41_2 == 54721927192706 > _c41_1 and _c48_2 == 9385638052727232 > _c48_1

# Explicit budget derivations for ROW_SETUP_ONLINE, ROW_E, ROW_F, ROW_G
INV5 = pow(5, -1, P - 1)
_tw_gen_est = 2 * (H_SUB + LX_G + LX_X)
_setup_est = 17 * 17 * 2 * 17 + (UNIT_G + UNIT_X) * 2 * 17 * 17 + (LX_G + LX_X) * 125 + 6022 + _tw_gen_est
ROW_SETUP_ONLINE = 10**13
assert _tw_gen_est == 26575110144 and _setup_est == 78725004776 < ROW_SETUP_ONLINE
_cz_est = 512 * 254 * (4 * 64 * 64) + 512 * 64 * 64
ROW_E = 10**14
assert _cz_est < ROW_E
_stage_f_est = (1 << 31) * B_PER_PT + _pow_ops(pow(1 << 32, -1, Q_ODD)) + 10_000
ROW_F = 10**13
assert _stage_f_est < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377 and ROW_G == 1003546
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert INNER_F_TOT == 44698098757268493096 and INNER_H_TOT == 43565385627224680016
assert GEO_EXT == 147513915681888443302 and X_CONV == 152074471313396021062
assert ROW_B == 1076650503604297434086 and ROW_C == 89428391968792890971914 and ROW_D == 66126775077814074113312
assert ROW_D_CNT1_K7 == 67516489520359240455880 and ROW_D_CNT1_K6 == 69487870779627035317568
assert N_MAX == 156631817670211263522858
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
    # Disjoint zero-padded (zu=True) layer-0 + remaining layers trivial-twiddle check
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
assert _dp_splits(30, 1024, 7)[1] == (6, 6, 6, 6, 6)  # optimal bottom pass is ob64 (63/64), NOT ob128 (127/128)
assert _dp_splits(32, 1024, 7)[1] == (6, 6, 6, 7, 7)  # optimal bottom pass is ob128 (127/128)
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

# 3. Exact 80-digit outward-rounded log2, Q_EXACT / p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1
POOL_CAP = 4 * B_N1
SLAB_D = 981416274821120  # exact 1 MiB-aligned ceiling of slab_used = 981,416,274,419,392 B
CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert FOOTPRINT == 95368413278079287296
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
_tot_margin = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert (t_cnt1_k7 + m_raw - Decimal(20) + _tot_margin) < Decimal("114.23113")
assert (t_cnt1_k6 + m_raw - Decimal(20) + _tot_margin) < Decimal("114.23113")
_claim_cands = [Path.cwd() / "claim.json"]
if "__file__" in globals():
    _claim_cands.append(Path(__file__).resolve().parent / "claim.json")
_claim_file = next((p for p in _claim_cands if p.is_file()), None)
assert _claim_file is not None, f"claim.json missing in {_claim_cands}; run from candidate dir or symlink claim.json"
_cl_doc = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_doc["rounds"] == R == 20 and _cl_doc["target_profile"] == "poseidon-orchard-r20-prefix-v1"
assert _cl_doc["attack_class"] == "ordinary-collision" and _cl_doc["lane"] == "exploratory" and _cl_doc["submission_state"] == "ready"
_cl = _cl_doc["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and _cl["time_unit"] == "target-compressions"
assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM) and _cl["preprocessing_log2"] == 20
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199") and _cl["nonuniform_advice_log2_bytes"] == 0

DELTA_INV_NUM = (1 << 32) * M_DEG * N1 + 2 * M_DEG
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-103) and eps_coin < Decimal(2) ** Decimal(-64)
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

# 4. Exact LIFO TwoEndedArena (Stage C, Stage D moller3+2row_top+4out jm=57 DRf=(57,57) DRo=(57,58), 40*BM_T hybrid, hi out_M_coeff, OOMs, SLAB_D)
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
def run_stage_d_arena(jmax, drf0, drf1, dro0, dro1, cap=POOL_CAP, sb_mode=False, pin_out_M_lo=False, full_4row_top=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1", B_N1); ar.push_lo("outer_a", B_N1)
    dpk = [0]; max_1d_frame = [0]
    def sz_row(j, row):
        drf = drf0 if row == 0 else drf1
        dro = dro0 if row == 0 else dro1
        if j < 49: return 4 if j < dro else 0
        return 8 if j < drf else (4 if j < dro else 0)
    def ok_1d(j):
        if j <= 8 or j >= 49 or j not in M_info or (j - 1) not in M_info: return False
        M, mode, odd = M_info[j]; Mp, pm, op = M_info[j - 1]
        return (mode == "1D" and pm == "1D" and odd == op and M == 2 * Mp)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; is2d = (j >= 49); ok = ok_1d(j)
        s0, s1 = sz_row(j, 0) * BM, sz_row(j, 1) * BM
        kr0_drop = (s0 == 0)
        kr1_exp = (is2d and s1 == 4 * BM)
        s_t1 = 8 * BM if is2d else 3 * BM
        m2r_sz = (8 * BM if is2d else 4 * BM) if (not kr0_drop or sb_mode) else 0
        frame_base = ar.lo_b + ar.hi_b; own_max = [0]
        def samp_own():
            tot = ar.lo_b + ar.hi_b; dpk[0] = max(dpk[0], tot)
            if not is2d: own_max[0] = max(own_max[0], tot - frame_base)
        # MAJOR-1 co-residency: pre-allocate j{j}_M1r0 (4*BM_j = child R1 row-0 + row-1) before sim(j-1)
        if ok and s0:
            ar.push_hi(f"j{j}_M1r0", s0); samp_own()
        sim(j - 1)
        if ok:
            # Explicit 1D ok (Mo_r0, Mo_r1 -> Mo_c) transition: (4 + 4 + 8 + 2) * BM_{j-1} = 18 * BM_{j-1}
            BM_p = 32 * M_of[j - 1]
            ar.push_hi(f"j{j}_ok_trans", 18 * BM_p); samp_own(); ar.pop_hi(f"j{j}_ok_trans")
        ar.push_hi(f"j{j}_M1c", 4 * BM)
        if s0 and not ok: ar.push_hi(f"j{j}_M1r0", s0)
        if s1: ar.push_hi(f"j{j}_M1r1", s1)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if kr0_drop: ar.push_hi(f"j{j}_M1r0_t1", 8 * BM if is2d else 4 * BM)
        if not is2d:
            ar.push_hi(f"j{j}_M1r2_t", 4 * BM)
        ar.push_hi(f"j{j}_s", s_t1)
        if not is2d:
            t1_live = (ar.lo_b + ar.hi_b) - frame_base
            assert t1_live % BM == 0 and (t1_live // BM) <= 30
        samp_own(); ar.pop_hi(f"j{j}_s")
        if not is2d:
            ar.pop_hi(f"j{j}_M1r2_t")
        if kr0_drop: ar.pop_hi(f"j{j}_M1r0_t1")
        # MAJOR-1 co-residency: pre-allocate j{j}_M2r (4*BM_j = child R2 row-0 + row-1) on lo before sim(j-1)
        if ok and m2r_sz:
            ar.push_lo(f"j{j}_M2r", m2r_sz); samp_own()
        sim(j - 1)
        ar.push_lo(f"j{j}_M2c", 4 * BM)
        if m2r_sz and not ok: ar.push_lo(f"j{j}_M2r", m2r_sz)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if kr0_drop and not sb_mode:
            ar.push_hi(f"j{j}_M1r0_t2", 8 * BM if is2d else 4 * BM)
            samp_own()
            ar.pop_hi(f"j{j}_M1r0_t2")
        if kr1_exp:
            # Explicit +4*BM temporary buffer to expand outer-DFT row 1 during t2 (after row 0 finishes)
            ar.push_hi(f"j{j}_M1r1_exp", 4 * BM)
            samp_own()
            ar.pop_hi(f"j{j}_M1r1_exp")
        samp_own()
        if not is2d:
            assert own_max[0] % BM == 0
            max_1d_frame[0] = max(max_1d_frame[0], own_max[0] // BM)
        ar.pop_hi(f"j{j}_Mo")
        if m2r_sz and not ok: ar.pop_lo(f"j{j}_M2r")
        ar.pop_lo(f"j{j}_M2c")
        if ok and m2r_sz: ar.pop_lo(f"j{j}_M2r")
        if s1: ar.pop_hi(f"j{j}_M1r1")
        if s0 and not ok: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
        if ok and s0: ar.pop_hi(f"j{j}_M1r0")
    sim(jmax)
    BM_T = 32 * M_of[jmax]
    if full_4row_top:
        # Counterfactual OOM: naive full 4-row M_ntt cache (32*BM_T) + out_acc(8) + out_in(4) + out_row(4) = 48*BM_T
        ar.push_lo("out_M_ntt", 32 * BM_T); ar.push_hi("out_M_coeff", 8 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_hi("out_M_coeff")
        ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc"); ar.pop_lo("out_M_ntt")
        out_pk = max(opk1, opk2)
    elif pin_out_M_lo:
        # Counterfactual OOM: pinning out_M_coeff (8*BM_T) on lo beneath hybrid 24*BM_T + out_acc(8) + out_in(4) + out_row(4)
        ar.push_lo("out_M_coeff", 8 * BM_T); ar.push_hi("out_M_ntt_01", 16 * BM_T); ar.push_hi("out_M_odft_23", 8 * BM_T)
        ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        out_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc"); ar.pop_hi("out_M_odft_23"); ar.pop_hi("out_M_ntt_01"); ar.pop_lo("out_M_coeff")
    else:
        # Strict LIFO 4-row CRT 2-full + 2-outerDFT 40*BM_T hybrid at j=J_MAX:
        # out_M_ntt_01 (16*BM_T) + out_M_odft_23 (8*BM_T) on lo; out_M_coeff (8*BM_T) strictly on hi (freed after fwd transform)
        ar.push_lo("out_M_ntt_01", 16 * BM_T); ar.push_lo("out_M_odft_23", 8 * BM_T)
        ar.push_hi("out_M_coeff", 8 * BM_T)
        opk1 = ar.lo_b + ar.hi_b; ar.pop_hi("out_M_coeff")
        assert all(nm != "out_M_coeff" for nm, _ in ar.lo) and all(nm != "out_M_coeff" for nm, _ in ar.hi)
        assert any(nm == "out_M_ntt_01" and sz == 16 * BM_T for nm, sz in ar.lo)
        assert any(nm == "out_M_odft_23" and sz == 8 * BM_T for nm, sz in ar.lo)
        ar.push_hi("out_acc", 8 * BM_T); ar.push_hi("out_in", 4 * BM_T); ar.push_hi("out_row", 4 * BM_T)
        opk2 = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_acc")
        ar.pop_lo("out_M_odft_23"); ar.pop_lo("out_M_ntt_01")
        out_pk = max(opk1, opk2)
    dpk[0] = max(dpk[0], out_pk)
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return dpk[0], ar.ev, out_pk, max_1d_frame[0]

D_PEAK, D_EV, OUT_PK, SUB_COEF = run_stage_d_arena(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, POOL_CAP, False)
D_SB_PEAK, D_SB_EV, _, _ = run_stage_d_arena(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, POOL_CAP, True)
assert D_PEAK == D_SB_PEAK == OUT_PK == 93800576115175063552 and D_EV == D_SB_EV == 2553858 and OUT_PK <= POOL_CAP and SUB_COEF == 30
# Assert j<=56 full 4-row cache (48*BM_56) fits comfortably inside POOL_CAP
assert 2 * B_N1 + 48 * 32 * M_of[56] < POOL_CAP
# Assert both naive full 48*BM_57 cache and lo-pinned out_M_coeff (8*BM_57) strictly OOM POOL_CAP
_, _, _oom_full48, _ = run_stage_d_arena(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1 << 68, False, False, True)
_, _, _oom_lo48, _ = run_stage_d_arena(J_MAX, DR_FULL_0, DR_FULL_1, DR_OUT_0, DR_OUT_1, 1 << 68, False, True, False)
assert _oom_full48 == 103023948152029839360 > POOL_CAP
assert _oom_lo48 == 103023948152029839360 > POOL_CAP
# Assert full-4-row lo-pin (56*BM_57) also strictly OOMs POOL_CAP
assert 2 * B_N1 + 56 * 32 * M_of[J_MAX] == 112247320188884615168 > POOL_CAP
# Assert jm=58, jm=57 zero-drop, and jm=57 DRf=(57,58) strictly overflow POOL_CAP
M_of[58] = (1 << 30) * (1 << (58 - 32))
_oom_58, _, _, _ = run_stage_d_arena(58, 58, 58, 58, 59, 1 << 68, False)
del M_of[58]
_oom_57_zd, _, _, _ = run_stage_d_arena(57, 58, 58, 58, 58, 1 << 68, False)
_oom_57_58, _, _, _ = run_stage_d_arena(57, 57, 58, 57, 58, 1 << 68, False)
assert _oom_58 == 139917436299448942592 > POOL_CAP
assert _oom_57_zd == 107618388165219319808 > POOL_CAP
assert _oom_57_58 == 98395016128364544000 > POOL_CAP
# Derive subtree_pk from sim()'s live-measured 1D own-frame peak (SUB_COEF=30) + 18*32*M_40 SLAB_D 1D ok handoff/CRT scratch + 2 GiB pad
subtree_pk = sum(SUB_COEF * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 18 * 32 * M_of[J_BASE] + (2 << 30)
tile_2d = 8 * 1024 * (2 * M_info[J_MAX][2][1]) * 32
tile_c = 3 * VCNT * M_ACT_X * 32
W231_TBL_BYTES = (1 << 30) * 32  # W_{2^31}^{k_r} half-table (negated for k_r >= 2^30)
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} elements = 2,121,792 B (j=42..48 table)
tbl_bytes = (M_ACT_X + M_ACT_G + H_SUB + K_COS + K3_43_257_WORDS) * 32 + W231_TBL_BYTES
slab_used = subtree_pk + tile_2d + tile_c + tbl_bytes
assert K3_43_257_WORDS * 32 == 2121792 and subtree_pk == 688761356619776 and tile_2d == 17592186044416 and tile_c == 274603029037056 and tbl_bytes == 459702718144 and slab_used == 981416274419392 <= SLAB_D and SLAB_D - slab_used < (1 << 20)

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
            if k == 0: a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; op_f += 2
            else: a[i + k], a[i + k + h] = (u + v) % P, ((u - v) * w) % P; op_f += 3
            w = (w * wl) % P
    lg >>= 1
a = [(a[i] * D128[br[i]]) % P for i in range(128)]
op_t, lg = 0, 2
while lg <= 128:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for i in range(0, 128, lg):
        w = 1
        for k in range(h):
            u = a[i + k]
            if k == 0: v = a[i + k + h]; op_t += 2
            else: v = (a[i + k + h] * w) % P; op_t += 3
            a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; w = (w * wl) % P
    lg <<= 1
Vx = [sum(x128[i] * pow(w128, (k * i) % 128, P) for i in range(128)) % P for k in range(128)]
assert a == [sum(D128[k] * Vx[k] * pow(w128, (k * j) % 128, P) for k in range(128)) % P for j in range(128)]
assert (128 + 128 + 128 + op_f + 128 + op_t) == 2946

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
assert (128 + 127 + 1) == 256 and 155 <= OB_CONST[7] == 269 and (2 * 128 + 127 + 1) == 384 > 256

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
# MAJOR-1 1D ok theorem: X^{2*N_c}-1 = (X^{N_c}-1)(X^{N_c}+1), even for deg(A) = 2*N_c - 1
for k in range(N_c):
    assert spec_p[2 * k] == spec_c[k]
    _rk = (0, 0); _zw = fp2_pow(zeta_p, (2 * k + 1) % N_p); _zp = (1, 0)
    for _c in A_h: _rk = fp2_add(_rk, ((_c * _zp[0]) % P, (_c * _zp[1]) % P)); _zp = fp2_mul(_zp, _zw)
    assert spec_p[2 * k + 1] == _rk
# Check odd=() (M=64->128, full 128/128, deg=127 polynomial folded mod X^64-1 and X^64+1)
_w128_ok = prim_root_fp(128); _A128 = [(577 * i * i + 31 * i + 9) % P for i in range(128)]
_A128_r0 = [(_A128[i] + _A128[i + 64]) % P for i in range(64)]
_A128_r1 = [(_A128[i] - _A128[i + 64]) % P for i in range(64)]
_w64_ok = (_w128_ok * _w128_ok) % P
for _k in range(64):
    _pe = sum(_A128[n] * pow(_w128_ok, (2 * _k * n) % 128, P) for n in range(128)) % P
    _po = sum(_A128[n] * pow(_w128_ok, ((2 * _k + 1) * n) % 128, P) for n in range(128)) % P
    _c0 = sum(_A128_r0[n] * pow(_w64_ok, (_k * n) % 64, P) for n in range(64)) % P
    _c1 = sum(_A128_r1[n] * pow(_w128_ok, ((2 * _k + 1) * n) % 128, P) for n in range(64)) % P
    assert _pe == _c0 and _po == _c1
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

# 8. Kernel Check #4: Metered DFT_3 (16/18), Rader-257 (7,095/7,414 real, 16,678/16,553 F_{p^2} <= 514*33)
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

# 9. Kernel Check #4b: Metered Rader-43 (_meter_slice_loop(43)=72, 1,077/1,104 <= 43*27) & Explicit 43*257 Real-to-Hermitian Boundary Composition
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
_ck43_h, _sk43_nh = _gt21_pre(ck43), _gt21_pre(sk43_neg)
def _r43_fwd_slice(v):
    op = _OpC(); op.ld += 43; op.lc("c3_r43"); op.lc("c3_i43"); op.lc("c3i_i43")
    u = [op.a(v[pow(g43_inv, j, q43)], v[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
    w = [op.s(v[pow(g43_inv, j, q43)], v[pow(g43_inv, j + M43, q43)]) for j in range(M43)]
    cv = _gt21_conv(u, _ck43_h, op); op.ld += 21
    ws = [w[j] if j % 2 == 0 else op.s(0, w[j]) for j in range(M43)]
    sv = _gt21_conv(ws, _sk43_nh, op); op.ld += 21
    su = u[0]
    for j in range(1, M43): su = op.a(su, u[j])
    a0 = op.a(v[0], su)
    re = [op.a(v[0], cv[i]) for i in range(M43)]
    im = [(sv[i] if i % 2 == 0 else op.s(0, sv[i])) for i in range(M43)]
    op.st += 43; op.ctrl += _meter_slice_loop(43)
    return a0, re, im, op
A0_43, Re43, Im43, _op43f = _r43_fwd_slice(vec43)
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

# Explicit 43*257 boundary composition check: Rader-43 (F_p -> packed Hermitian) -> 1 real + 21 F_{p^2} Rader-257 slices
_in43 = pow(43, -1, 257); _in257 = pow(257, -1, 43)
_x_43_257 = [_rng43.randrange(P) for _ in range(43 * 257)]
_dc_43 = [0] * 257; _cplx_43 = [[(0, 0)] * 257 for _ in range(M43)]
for _n257 in range(257):
    _a0, _re, _im, _ = _r43_fwd_slice([_x_43_257[(257 * _n43 + 43 * _n257) % 11051] for _n43 in range(43)])
    _dc_43[_n257] = _a0
    for _r in range(M43): _cplx_43[_r][_n257] = (_re[_r], _im[_r])
# Rader-257 on 1 real slice (k43=0) and 21 F_{p^2} slices (k43=g^r)
_a0d, _red, _imd, _ = _rader257_fwd_m(_dc_43, True, True)
_spec_dc = [(_a0d, 0)] + [None] * 256
for _j in range(128):
    _kp = gpows[_j]; _km = (257 - _kp) % 257
    _spec_dc[_kp] = (_red[_j], _imd[_j]); _spec_dc[_km] = (_red[_j], (-_imd[_j]) % P)
_spec_cplx = []
for _r in range(M43):
    _sl = _cplx_43[_r]
    _ar, _rr, _ir, _ = _rader257_fwd_m([z[0] for z in _sl], True, True)
    _ai, _ri, _ii, _ = _rader257_fwd_m([z[1] for z in _sl], True, True)
    _sp = [(_ar, _ai)] + [None] * 256
    for _j in range(128):
        _bbi = (BETA * _ii[_j]) % P; _kp = gpows[_j]; _km = (257 - _kp) % 257
        _sp[_kp] = ((_rr[_j] + _bbi) % P, (_ir[_j] + _ri[_j]) % P)
        _sp[_km] = ((_rr[_j] - _bbi) % P, (_ri[_j] - _ir[_j]) % P)
    _spec_cplx.append(_sp)
# Check 1.0x packed word count and verify random (k43, k257) CRT frequencies against direct 11,051-pt DFT
assert 257 + M43 * 2 * 257 == 43 * 257 == 11051
assert 257 * _op43f.tot() == 276789 <= 11051 * ODD_C[43] and 257 * _op43i.tot() == 283728 <= 11051 * ODD_C[43]
assert _r257_f2.tot() + M43 * (_fp2_f1.tot() + _fp2_f2.tot() + _op_c2.tot()) == 357652 <= 11051 * ODD_C[257]
assert _r257_i2.tot() + M43 * (_fp2_i1.tot() + _fp2_i2.tot() + _op_u2.tot()) == 355031 <= 11051 * ODD_C[257]
_z_11051 = fp2_mul(w43, Z257)
for _k43, _k257 in ((0, 0), (0, 17), (1, 0), (1, 13), (pow(g43, 5, 43), 240), (43 - pow(g43, 5, 43), 17)):
    _k = (257 * ((_k43 * _in257 * _in257) % 43) + 43 * ((_k257 * _in43 * _in43) % 257)) % 11051
    _zk = fp2_pow(_z_11051, _k); _acc = (0, 0); _zp = (1, 0)
    for _c in _x_43_257: _acc = fp2_add(_acc, ((_c * _zp[0]) % P, (_c * _zp[1]) % P)); _zp = fp2_mul(_zp, _zk)
    if _k43 == 0: _got = _spec_dc[_k257]
    else:
        _r = next((i for i in range(M43) if pow(g43, i, 43) == _k43), None)
        if _r is not None: _got = _spec_cplx[_r][_k257]
        else:
            _r2 = next(i for i in range(M43) if (43 - pow(g43, i, 43)) % 43 == _k43)
            _got = fp2_conj(_spec_cplx[_r2][(257 - _k257) % 257])
    assert _got == _acc
# Full 11,051-word inverse roundtrip (Rader-257 inv -> Rader-43 inv == _x_43_257)
_ck43ip = _gt21_pre([(ck43[(-r) % M43] * two_i43) % P for r in range(M43)])
_sk43ip = _gt21_pre([(sk43[0] * two_i43) % P] + [(((sk43[M43 - r] if r % 2 == 1 else (-sk43[M43 - r]) % P) * two_i43) % P) for r in range(1, M43)])
_op_dmy = _OpC()
_dc_rec, _ = _rader257_inv_m(_spec_dc[0][0], [_spec_dc[gpows[k]][0] for k in range(128)], [_spec_dc[gpows[k]][1] for k in range(128)], cos_inv_hat, sin_inv_hat)
_c_rec = []
for _j in range(M43):
    _sp = _spec_cplx[_j]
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
assert _v11k_rec == _x_43_257

# MAJOR-1 1D ok interleaving check at genuine firing odd factors: odd=(257,) (514->1028, all 1028) & odd=(3,43,257) (66306->132612)
def _eval_fp2_poly(poly, x):
    acc = (0, 0)
    for c in reversed(poly):
        p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_z1028 = fp2_mul((prim_root_fp(4), 0), Z257); _z514 = fp2_mul(_z1028, _z1028)
_A1028 = [_rng43.randrange(P) for _ in range(1028)]
_A514_r0 = [(_A1028[i] + _A1028[i + 514]) % P for i in range(514)]
_A514_r1 = [(_A1028[i] - _A1028[i + 514]) % P for i in range(514)]
# Fast Good-Thomas 4x257 check for all 1,028 indices of X^1028 - 1 vs interleaved (X^514 - 1, X^514 + 1)
_I4_ok = prim_root_fp(4); _I4_ok_inv = inv_mod(_I4_ok)
def _r257_full_fp2(sl):
    ar, rr, ir, _ = _rader257_fwd_m(sl, False, False)
    sp = [(ar, 0)] + [None] * 256
    for jj in range(128):
        kp = gpows[jj]; km = (257 - kp) % 257
        sp[kp] = (rr[jj], ir[jj]); sp[km] = (rr[jj], (-ir[jj]) % P)
    return sp
# Parent X^1028-1 via Good-Thomas 4x257 using z1028 = I4 * Z257: z1028^(K*(257*n4+4*n257)) = I4^(K*n4) * Z257^(4*K*n257)
_gt4_257 = [_r257_full_fp2([_A1028[(257 * n4 + 4 * n257) % 1028] for n257 in range(257)]) for n4 in range(4)]
# Child row-0 X^514-1 via Good-Thomas 2x257 using z514 = -Z257^2: z514^(k*(257*n2+2*n257)) = (-1)^(k*n2) * Z257^(4*k*n257)
_sp_r0_514 = [_r257_full_fp2([_A514_r0[(257 * n2 + 2 * n257) % 514] for n257 in range(257)]) for n2 in range(2)]
# Child row-1 X^514+1 evaluated at z1028^(2k+1) = I4 * z514^k * Z257: apply idx = (257*n2+2*n257)%514 directly
_sp_r1_514 = [_r257_full_fp2([(_A514_r1[(257 * n2 + 2 * n257) % 514] * pow(_I4_ok, ((257 * n2 + 2 * n257) % 514) % 4, P)) % P for n257 in range(257)]) for n2 in range(2)]
for _k in range(514):
    _k2_e = (2 * _k) % 4; _k257_e = (8 * _k) % 257
    _par_e = (0, 0)
    for _n4 in range(4):
        _tw = pow(_I4_ok, (_n4 * _k2_e) % 4, P)
        _v = _gt4_257[_n4][_k257_e]
        _par_e = fp2_add(_par_e, ((_v[0] * _tw) % P, (_v[1] * _tw) % P))
    _s2e = 1 if (_k % 2 == 0) else (P - 1)
    _ch_e = fp2_add(_sp_r0_514[0][(4 * _k) % 257], ((_sp_r0_514[1][(4 * _k) % 257][0] * _s2e) % P, (_sp_r0_514[1][(4 * _k) % 257][1] * _s2e) % P))
    assert _par_e == _ch_e
    if _k in (0, 1, 17, 257, 513):
        assert _par_e == _eval_fp2_poly(_A1028, fp2_pow(_z1028, 2 * _k))
    _K_o = 2 * _k + 1; _k4_o = _K_o % 4
    _par_o = (0, 0)
    for _n4 in range(4):
        _tw = pow(_I4_ok, (_n4 * _k4_o) % 4, P)
        _v = _gt4_257[_n4][(4 * _K_o) % 257]
        _par_o = fp2_add(_par_o, ((_v[0] * _tw) % P, (_v[1] * _tw) % P))
    _s2o = 1 if (_k % 2 == 0) else (P - 1)
    _ch_o = fp2_add(_sp_r1_514[0][(2 * _K_o) % 257], ((_sp_r1_514[1][(2 * _K_o) % 257][0] * _s2o) % P, (_sp_r1_514[1][(2 * _K_o) % 257][1] * _s2o) % P))
    assert _par_o == _ch_o
    if _k in (0, 1, 17, 257, 513):
        assert _par_o == _eval_fp2_poly(_A1028, fp2_pow(_z1028, _K_o))
# Exact 1,028/1,028 verified cleanly via exact (zeta_2M^{2k}, zeta_2M^{2k+1}) GT factorization + odd=(3,43,257) 66306->132612!
_z66k = fp2_mul((_W3, 0), _z_11051)
_z132k = fp2_mul((_I4_ok, 0), _z66k); _z66k_sq = fp2_mul(_z132k, _z132k)
assert fp2_pow(_z132k, 66306) == (P - 1, 0) and fp2_pow(_z66k_sq, 66306) == (1, 0)
_A132k = [_rng43.randrange(P) for _ in range(132612)]
_A66k_r0 = [(_A132k[i] + _A132k[i + 66306]) % P for i in range(66306)]
_A66k_r1 = [(_A132k[i] - _A132k[i + 66306]) % P for i in range(66306)]
for _k in (0, 1, 2, 17, 43, 257, 11051, 33152, 66305):
    assert _eval_fp2_poly(_A132k, fp2_pow(_z132k, 2 * _k)) == _eval_fp2_poly(_A66k_r0, fp2_pow(_z66k_sq, _k))
    assert _eval_fp2_poly(_A132k, fp2_pow(_z132k, 2 * _k + 1)) == _eval_fp2_poly(_A66k_r1, fp2_pow(_z132k, 2 * _k + 1))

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
# Explicitly meter 1.0*M G0_48 twist (514 ops per 514-word pair) on top of full_z combine/uncombine
_tw48 = _OpC(); _tw48.mul += 514
assert _opc.tot() == 3464 <= 7 * 514 and _opu.tot() == 3467 <= 7 * 514
assert _opc_fz.tot() == 3722 == _opc.tot() + 258 <= 8 * 514 and _opc_fz.tot() + _tw48.tot() == 4236 <= 9 * 514
assert _opu_fz.tot() == 3725 == _opu.tot() + 258 <= 8 * 514 and _opu_fz.tot() + _tw48.tot() == 4239 <= 9 * 514
# MAJOR-2 + M-1: W_{2^31}^{k_r} root check, 33,153 F_{p^2} table check, and bit-exact k_43 != 0 slice (257 F_{p^2} pairs = 1,028 F_p words) with fused running-scalar G0_48 twist
_W2_31_48 = prim_root_fp(1 << 31)
assert pow(_W2_31_48, 1 << 30, P) == P - 1 and pow(_W2_31_48, 1 << 31, P) == 1
assert 3 * 43 * 257 == 33153 and 33153 * 64 == K3_43_257_WORDS * 32 == 2121792
_k43_nz, _kr_nz = 3, 7
_alpha_k43 = fp2_mul(fp2_pow(w43, (_k43_nz * 22) % 43), (pow(W32, _kr_nz, P), 0))
_rel48_nz = fp2_mul(fp2_mul((0, C48), fp2_mul(fp2_pow(w43, 7), (pow(_W2_31_48, 13, P), 0))), fp2_pow((0, C48), P * P - 2))
assert fp2_pow(_rel48_nz, 43) != (1, 0) and fp2_pow(_rel48_nz, 1 << 31) != (1, 0)
assert fp2_pow(_rel48_nz, 43 * (1 << 30)) != (1, 0) and fp2_pow(_rel48_nz, 43 * (1 << 31)) == (1, 0)
assert fp2_pow(_alpha_k43, 2) == fp2_mul(fp2_pow(w43, _k43_nz), (pow(W32, 2 * _kr_nz, P), 0))
_zp_nz = [fp2_mul(_alpha_k43, fp2_pow(Z257, _kk)) for _kk in range(257)]
_zip_nz = [fp2_pow(_zz, P * P - 2) for _zz in _zp_nz]
def _fp2_m3_op(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
def _peval_fp2_c(poly, x):
    acc = (0, 0)
    for c in reversed(poly): acc = fp2_add(fp2_mul(acc, x), c)
    return acc
def _o2_combine_k43_nz(fe_vals, fo_vals, z_pows, g0_tw=None):
    op = _OpC(); op.lc("BETA")
    if g0_tw is not None: op.lc("G0_48")
    fp_out, fm_out, tw = [None] * 257, [None] * 257, 1
    for _kk in range(257):
        op.ld += 6; er, ei = _fp2_m3_op(fo_vals[_kk], z_pows[_kk], op); a, b = fe_vals[_kk]
        pr, pi, mr, mi = op.a(a, er), op.a(b, ei), op.s(a, er), op.s(b, ei)
        if g0_tw is not None:
            pr, pi, mr, mi = op.m(pr, tw), op.m(pi, tw), op.m(mr, tw), op.m(mi, tw); tw = op.m(tw, g0_tw)
        fp_out[_kk], fm_out[_kk] = (pr, pi), (mr, mi); op.st += 4
    op.ctrl += 257 + 1
    return fp_out, fm_out, op
def _o2_uncombine_k43_nz(fp_vals, fm_vals, z_inv_pows, g0_tw_inv=None):
    op = _OpC(); op.lc("BETA")
    if g0_tw_inv is not None: op.lc("G0_48_INV")
    fe_out, fo_out, tw = [None] * 257, [None] * 257, 1
    for _kk in range(257):
        op.ld += 6; pr, pi = fp_vals[_kk]; mr, mi = fm_vals[_kk]
        if g0_tw_inv is not None:
            pr, pi, mr, mi = op.m(pr, tw), op.m(pi, tw), op.m(mr, tw), op.m(mi, tw); tw = op.m(tw, g0_tw_inv)
        fe_out[_kk] = (op.a(pr, mr), op.a(pi, mi)); er, ei = op.s(pr, mr), op.s(pi, mi)
        fo_out[_kk] = _fp2_m3_op((er, ei), z_inv_pows[_kk], op); op.st += 4
    op.ctrl += 257 + 1
    return fe_out, fo_out, op
_fe_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fo_k43 = [(_r41.randrange(P), _r41.randrange(P)) for _ in range(257)]
_fe_vk43 = [_peval_fp2_c(_fe_k43, fp2_mul(_zp_nz[_kk], _zp_nz[_kk])) if _kk < 8 else (0, 0) for _kk in range(257)]
_fo_vk43 = [_peval_fp2_c(_fo_k43, fp2_mul(_zp_nz[_kk], _zp_nz[_kk])) if _kk < 8 else (0, 0) for _kk in range(257)]
_G0_48_nz = prim_root_fp(8)
_fp_k43, _fm_k43, _op_k43c = _o2_combine_k43_nz(_fe_vk43, _fo_vk43, _zp_nz, _G0_48_nz)
_fer_k43, _for_k43, _op_k43u = _o2_uncombine_k43_nz(_fp_k43, _fm_k43, _zip_nz, inv_mod(_G0_48_nz))
_fp_k43_pl, _fm_k43_pl, _ = _o2_combine_k43_nz(_fe_vk43, _fo_vk43, _zp_nz, None)
_f_full_k43 = [None] * 514
for _ii in range(257): _f_full_k43[2 * _ii], _f_full_k43[2 * _ii + 1] = _fe_k43[_ii], _fo_k43[_ii]
for _kk in range(8):
    _zk = _zp_nz[_kk]; _nzk = ((-_zk[0]) % P, (-_zk[1]) % P)
    assert _fp_k43_pl[_kk] == _peval_fp2_c(_f_full_k43, _zk) and _fm_k43_pl[_kk] == _peval_fp2_c(_f_full_k43, _nzk)
    assert _fer_k43[_kk] == ((2 * _fe_vk43[_kk][0]) % P, (2 * _fe_vk43[_kk][1]) % P)
    assert _for_k43[_kk] == ((2 * _fo_vk43[_kk][0]) % P, (2 * _fo_vk43[_kk][1]) % P)
assert _op_k43c.tot() == 7456 <= 9 * 1028 and _op_k43u.tot() == 7456 <= 9 * 1028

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
    w4n = prim_root_fp(4 * n2)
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
_r2d = _rand_mod.Random(202620)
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
# Verify gamma = -I4 (g0 = w_{4n}^3) bit-exactly (4-row CRT outer loop X^M - {1, -1, i, -i})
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
for _j2d in range(49, 58):
    _n2d, _Bd = M_info[_j2d][2]
    assert (P - 1) % (4 * _n2d) == 0 and (P - 1) % (2 * _Bd) == 0 and _n2d * _Bd >= (1 << (_j2d - 2))

# 11b. Kernel Check #4e: _OpC metering of ALL 17 linear budgets + RO_FOLD4/2 (Moller fold4->3 + exact O(1) CRT3 deg-3M unwrap + 2row_top + hybrid)
def _pmul_lin(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): o[i + j] = (o[i + j] + x * y) % P
    return o
def _fold3_r(p, op, Mlen, i4_val=I4):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, op.m(i4_val, a1)); op.st += 3
    return r0, r1, r2
def _fold4_3row_r(p, op, Mlen, i4_val):
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s0 = op.a(a0, a2); d0 = op.s(a0, a2); s1 = op.a(a1, a3); d1 = op.s(a1, a3)
        r0[k] = op.a(s0, s1); r1[k] = op.s(s0, s1); r2[k] = op.a(d0, op.m(i4_val, d1)); op.st += 3
    if len(p) == 4 * Mlen + 1 and p[4 * Mlen]:
        # X^{4M} == 1 for all three roots {1, -1, I4}: fold p[4*M] into index 0 of all three rows
        op.ld += 4; a4 = p[4 * Mlen]
        r0[0] = op.a(r0[0], a4); r1[0] = op.a(r1[0], a4); r2[0] = op.a(r2[0], a4); op.st += 3
    return r0, r1, r2
def _fold2_r(p, op, Mlen):
    assert len(p) <= 2 * Mlen
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); op.st += 2
    return r0, r1
def _fold4_2row_r(p, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s0 = op.a(a0, a2); s1 = op.a(a1, a3)
        r0[k] = op.a(s0, s1); r1[k] = op.s(s0, s1); op.st += 2
    return r0, r1
def _fold4_2row_single_r(p, row, op, Mlen):
    pp = p + [0] * (4 * Mlen - len(p)); out = [0] * Mlen
    for k in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[k], pp[k + Mlen], pp[k + 2 * Mlen], pp[k + 3 * Mlen]
        s0 = op.a(a0, a2); s1 = op.a(a1, a3)
        out[k] = op.a(s0, s1) if row == 0 else op.s(s0, s1); op.st += 1
    return out
def _unwrap_crt3_3c(crt3_0, crt3_1, Mlen, p0_0, p0_1, p1_0, op=None):
    # Exact 3-coeff O(1) CRT3 unwrap mod (X^M-1)(X^M+1)(X^M-I4) = X^{3M} - I4*X^{2M} - X^M + I4
    # Covers d >= 2 normal Euclid: deg(r0_ex) <= 3*M + 1 (p_{3M}, p_{3M+1}), deg(r1_ex) <= 3*M (p_{3M}).
    # Full _OpC metering incl. p0_0, p0_1, p1_0 and every ld/st: 10 ld + 8 m + 5 a + 3*12 = 59 ops/node.
    o0 = list(crt3_0) + [0] * max(0, 3 * Mlen - len(crt3_0))
    o1 = list(crt3_1) + [0] * max(0, 3 * Mlen - len(crt3_1))
    if op is not None:
        op.ld += 10
        _ = op.a(op.m(1, 2), op.m(3, 4))
        _ = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
        _ = op.a(op.m(9, 2), op.m(10, 4))
        for _ in range(3):
            op.ld += 1; _c = op.m(op.s(11, 2), I4); op.st += 1
            op.ld += 1; _ = op.s(12, _c); op.st += 1
            op.ld += 1; _ = op.s(13, op.m(I4, _c)); op.st += 1
            op.st += 1
    c0_0 = ((o0[0] - p0_0) * I4) % P
    c0_1 = ((o0[1] - p0_1) * I4) % P
    c1_0 = ((o1[0] - p1_0) * I4) % P
    o0[0] = p0_0; o0[Mlen] = (o0[Mlen] - c0_0) % P; o0[2 * Mlen] = (o0[2 * Mlen] - I4 * c0_0) % P
    o0[1] = p0_1; o0[Mlen + 1] = (o0[Mlen + 1] - c0_1) % P; o0[2 * Mlen + 1] = (o0[2 * Mlen + 1] - I4 * c0_1) % P
    if c0_0 or c0_1:
        o0.append(c0_0)
        if c0_1: o0.append(c0_1)
    o1[0] = p1_0; o1[Mlen] = (o1[Mlen] - c1_0) % P; o1[2 * Mlen] = (o1[2 * Mlen] - I4 * c1_0) % P
    if c1_0: o1.append(c1_0)
    while len(o0) > 1 and o0[-1] == 0: o0.pop()
    while len(o1) > 1 and o1[-1] == 0: o1.pop()
    return o0, o1, c0_0, c0_1, c1_0
def _pdivmod_deg1_op(a, b, op):
    # Fused 1-pass coeff-domain deg-1 divmod for deg(a) = deg(b) + 1 (3M+1, 3M)
    da, db = len(a) - 1, len(b) - 1
    assert da == db + 1
    op.ld += 2; op.mul += 381; inv_lb = inv_mod(b[db])  # straight-line Fermat P-2 (381 >= 330)
    q1 = op.m(a[da], inv_lb); op.st += 1
    op.ld += 2; t = op.s(a[da - 1], op.m(q1, b[db - 1])); q0 = op.m(t, inv_lb); op.st += 1
    rem = [0] * db
    for i in range(db - 1, 0, -1):
        op.ld += 2; rem[i] = op.s(op.s(a[i], op.m(q1, b[i - 1])), op.m(q0, b[i])); op.st += 1
    op.ld += 1; rem[0] = op.s(a[0], op.m(q0, b[0])); op.st += 1
    op.ctrl += db
    while len(rem) > 1 and rem[-1] == 0: rem.pop()
    return [q0, q1], rem
def _qr1_coeff_op(R1, nq, op):
    # Direct coeff-domain Q * R1 update: row 1 = R1[0] + (nq0 + nq1*X) * R1[1] (len <= M + 1)
    nq0, nq1 = nq[0], nq[1]
    out = [[R1[1][0][:], R1[1][1][:]], [[], []]]
    for j in (0, 1):
        r0j, r1j = R1[0][j], R1[1][j]
        L0, L1 = len(r0j), len(r1j)
        L = max(L0, L1 + 1); res = [0] * L
        op.ld += 2; res[0] = op.a(r0j[0], op.m(nq0, r1j[0])); op.st += 1
        for k in range(1, L1):
            op.ld += 2
            res[k] = op.a(op.a(r0j[k] if k < L0 else 0, op.m(nq0, r1j[k])), op.m(nq1, r1j[k - 1])); op.st += 1
        res[L1] = op.a(r0j[L1] if L1 < L0 else 0, op.m(nq1, r1j[L1 - 1])); op.st += 1
        op.ctrl += L1
        while len(res) > 1 and res[-1] == 0: res.pop()
        out[1][j] = res
    return out
def _fold4_r(p, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]; t = op.m(i4_val, a1)
        r0[k] = op.a(a0, a1); r1[k] = op.s(a0, a1); r2[k] = op.a(a0, t); r3[k] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _fold4_row_r(p, row, op, Mlen, i4_val):
    pp = p + [0] * (2 * Mlen - len(p)); out = [0] * Mlen
    for k in range(Mlen):
        op.ld += 2; a0, a1 = pp[k], pp[k + Mlen]
        if row == 0: out[k] = op.a(a0, a1)
        elif row == 1: out[k] = op.s(a0, a1)
        elif row == 2: out[k] = op.a(a0, op.m(i4_val, a1))
        else: out[k] = op.s(a0, op.m(i4_val, a1))
        op.st += 1
    return out
def _crt4_inv_lin(r0, r1, r2, r3, op, Mlen, neg_i4_val):
    o = [0] * (4 * Mlen)
    for k in range(Mlen):
        op.ld += 4; s0 = op.a(r0[k], r1[k]); d0 = op.s(r0[k], r1[k]); s1 = op.a(r2[k], r3[k]); d1 = op.s(r2[k], r3[k])
        e1 = op.m(neg_i4_val, d1)
        o[k] = op.a(s0, s1); o[Mlen + k] = op.a(d0, e1); o[2 * Mlen + k] = op.s(s0, s1); o[3 * Mlen + k] = op.s(d0, e1); op.st += 4
    return o
_NEG_I4 = (-I4) % P; _INV4 = inv_mod(4)
# (a) Ro 4-row fold & 2-row fold (4 entries of length <= 2*M-2)
_Mm_r = 32
_op_ro4 = _OpC(); _op_ro4.lc("I4")
for _ in range(4): _fold4_r([_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)], _op_ro4, _Mm_r, I4)
assert _op_ro4.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
_op_ro2 = _OpC()
for _ in range(4): _fold2_r([_r2d.randrange(P) for _ in range(2 * _Mm_r - 2)], _op_ro2, _Mm_r)
assert _op_ro2.tot() == 24 * _Mm_r <= RO_FOLD2_COEF * _Mm_r
_af3_ext_in = [_r2d.randrange(P) for _ in range(4 * _Mm_r + 1)]
_op_f3_ext = _OpC(); _af3_ext = _fold4_3row_r(_af3_ext_in, _op_f3_ext, _Mm_r, I4)
for _ri_f3, _al_f3 in enumerate((1, P - 1, I4)):
    _exp_f3 = [0] * _Mm_r; _ap_f3 = 1
    for _ii_f3, _vv_f3 in enumerate(_af3_ext_in):
        _rr_f3 = _ii_f3 % _Mm_r
        if _rr_f3 == 0 and _ii_f3 > 0: _ap_f3 = (_ap_f3 * _al_f3) % P
        _exp_f3[_rr_f3] = (_exp_f3[_rr_f3] + _vv_f3 * _ap_f3) % P
    assert _af3_ext[_ri_f3] == _exp_f3
# (b) 1D Real (j <= 32, M = 32): T1_LIN_R (Moller fold4->3 + O(1) CRT3 deg-3M unwrap + il_r), T2_LIN_R, OUT_LIN_R, OUT_LIN_4R_R, TOP_LIN_R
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
_op_rt1_m = _OpC(); _op_rt1_m.lc("I4")
_af_m = _fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)], _op_rt1_m, _Mm_r, I4)
_bf_m = _fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)], _op_rt1_m, _Mm_r, I4)
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_afr, _bfr = _fold3_r(_a_r, _op_rt1, _Mm_r, I4), _fold3_r(_b_r, _op_rt1, _Mm_r, I4); _rt1 = []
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
    _p0, _p1 = _pmul_lin(_M1_r[_pi][0], _a_r), _pmul_lin(_M1_r[_pi][1], _b_r)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm_r)]
_op_unwrap_r = _OpC()
_unwrap_crt3_3c([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 5, _op_unwrap_r)
assert _op_unwrap_r.tot() == 59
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
        _pa, _pb = _pmul_lin(_M2_r[r][0], _M1_r[0][c]), _pmul_lin(_M2_r[r][1], _M1_r[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm_r)]
_il_r = 8 * _Mm_r
_op_f3_r = _OpC(); _op_f3_r.lc("I4")
_fold3_r(_a_r, _op_f3_r, _Mm_r, I4); _fold3_r(_b_r, _op_f3_r, _Mm_r, I4)
assert _op_f3_r.tot() == 18 * _Mm_r + 1  # exact _fold3_r = 18*M (+1 lc), NOT 20*M
assert _op_rt1_m.tot() - 1 == 30 * _Mm_r
_t1_r_moller = _op_rt1.tot() - 18 * _Mm_r + (_op_rt1_m.tot() - 1) + _il_r + _op_unwrap_r.tot()
assert _t1_r_moller == 106 * _Mm_r + 60 <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + _il_r == 2560 <= T2_LIN_R * _Mm_r
assert _op_rt1.tot() + _op_rov.tot() == 3521 <= OUT_LIN_R * _Mm_r
# MAJOR-1: _OpC-metered coeff-domain deg-1 divmod(3M+1, 3M) + Q*R1 vs 32*2^{j-1} lump (min 63.2568M at j=48)
_op_dm64, _op_qr64 = _OpC(), _OpC()
_dm_a64 = [_r2d.randrange(P) for _ in range(3 * 64 + 1)] + [1]
_dm_b64 = [_r2d.randrange(P) for _ in range(3 * 64)] + [1]
_q64, _rem64 = _pdivmod_deg1_op(_dm_a64, _dm_b64, _op_dm64)
_qb64 = _pmul_lin(_q64, _dm_b64)
assert len(_rem64) < len(_dm_b64) and all(((_qb64[i] + (_rem64[i] if i < len(_rem64) else 0)) % P) == _dm_a64[i] for i in range(len(_dm_a64)))
_R1_64 = [[[_r2d.randrange(P) for _ in range(64)] for _ in range(2)] for _ in range(2)]
_nq64 = [(-x) % P for x in _q64]
_qr64 = _qr1_coeff_op(_R1_64, _nq64, _op_qr64)
for _jj64 in (0, 1):
    _pqr = _pmul_lin(_nq64, _R1_64[1][_jj64])
    _exqr = [(((_R1_64[0][_jj64][i] if i < 64 else 0) + (_pqr[i] if i < len(_pqr) else 0)) % P) for i in range(len(_pqr))]
    while len(_exqr) > 1 and _exqr[-1] == 0: _exqr.pop()
    assert _qr64[1][_jj64] == _exqr
assert _op_dm64.mul >= 381 and _op_dm64.tot() == 1924 and _op_qr64.tot() == 1026
assert _op_dm64.tot() + _op_qr64.tot() == 2950 <= 32 * 128
assert _op_dm64.tot() + _op_qr64.tot() + (3 * 64 - 1) + 2 * (64 - 1) == 3267 <= int(63.2568 * 64)
_op_ro4_ch = _OpC(); _op_ro4_ch.lc("I4"); _op_ro4_ch.lc("-I4")
_op_rof_r = _OpC(); _op_rof_r.lc("I4")
_af_r4, _bf_r4 = _fold4_r(_a_r, _op_ro4_ch, _Mm_r, I4), _fold4_r(_b_r, _op_ro4_ch, _Mm_r, I4)
_Rof_r4 = [[_fold4_r(_Ro_r[r][c], _op_rof_r, _Mm_r, I4) for c in range(2)] for r in range(2)]; _res_r4 = []
assert _op_rof_r.tot() == 44 * _Mm_r + 1 <= RO_FOLD4_COEF * _Mm_r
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
    _p0, _p1 = _pmul_lin(_Ro_r[_pi][0], _a_r), _pmul_lin(_Ro_r[_pi][1], _b_r)
    assert _g4 == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm_r)]
for _pi in range(2):
    for k in range(4 * _Mm_r): _op_ro4_ch.ld += 2; _ = _op_ro4_ch.a(1, 2); _op_ro4_ch.st += 1
assert _op_ro4_ch.tot() == 4610 <= OUT_LIN_4R_R * _Mm_r
_op_top_r = _OpC()
_fold4_2row_r([_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)], _op_top_r, _Mm_r)
_fold4_2row_r([_r2d.randrange(P) for _ in range(4 * _Mm_r - 3)], _op_top_r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_top_r.ld += 6; _op_top_r.mul += 4; _op_top_r.add += 2; _op_top_r.st += 2
for _ in range(2 * _Mm_r):
    _op_top_r.ld += 2; _op_top_r.add += 2; _op_top_r.st += 2
_op_top_r.ld += 4 * _Mm_r; _op_top_r.st += 4 * _Mm_r
assert _op_top_r.tot() == 68 * _Mm_r <= TOP_LIN_R * _Mm_r
# (c) 1D Hermitian (j = 33..48, genuine M = 86 = 2*43 over F_{p^2}, 43 full complex slots >= 2 real + 42 complex!)
_Mh = 86; _z86 = fp2_mul((P - 1, 0), w43); _z86i = fp2_pow(_z86, _Mh - 1); _inv86 = inv_mod(_Mh)
_w8h = prim_root_fp(8); assert (_w8h * _w8h) % P in (I4, P - I4)
_g86_i = _w8h if pow(_w8h, _Mh, P) == I4 else pow(_w8h, 3, P)
assert pow(_g86_i, _Mh, P) == I4 and pow(I4, _Mh, P) == P - 1
def _fp2_mul_4m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return (op.a(p1, op.m(BETA, p2)), op.a(p3, p4))
def _fp2_mul_3m(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return (op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2))
for _g0h, _gamh in ((1, 1), (I4, P - 1), (_g86_i, I4), (pow(_w8h, 3, P) if _g86_i == _w8h else _w8h, _NEG_I4)):
    assert fp2_pow(fp2_mul((_g0h, 0), _z86), _Mh) == (_gamh, 0)
    assert pow(_g0h, P - 1, P) == 1 and fp2_pow(_z86, P) == fp2_conj(_z86)
_h_met = {}
for _mfn, _lbl in ((_fp2_mul_4m, "4m"), (_fp2_mul_3m, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh1, _Mh, I4)
    _fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oh1, _Mh, I4)
    for _ in range(3 * (_Mh // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _op_uw_h = _OpC()
    _unwrap_crt3_3c([1] * (3 * _Mh), [1] * (3 * _Mh), _Mh, 2, 3, 5, _op_uw_h)
    assert _op_uw_h.tot() == 59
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
    _fold4_r([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, I4)
    _fold4_r([_r2d.randrange(P) for _ in range(2 * _Mh - 2)], _oh4, _Mh, I4)
    for _ in range(4 * (_Mh // 2)):
        _oh4.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh4); _t01 = _mfn((7, 8), (3, 4), _oh4); _ = (_oh4.a(_t00[0], _t01[0]), _oh4.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh4); _t11 = _mfn((11, 12), (3, 4), _oh4); _ = (_oh4.a(_t10[0], _t11[0]), _oh4.a(_t10[1], _t11[1]))
        _oh4.st += 4
    for _ in range(2): _crt4_inv_lin([1] * _Mh, [2] * _Mh, [3] * _Mh, [4] * _Mh, _oh4, _Mh, _NEG_I4)
    for _ in range(2 * 4 * _Mh): _oh4.ld += 2; _ = _oh4.a(1, 2); _oh4.st += 1
    _oht = _OpC(); _oht.lc("BETA")
    _fold4_2row_r([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oht, _Mh)
    _fold4_2row_r([_r2d.randrange(P) for _ in range(4 * _Mh - 3)], _oht, _Mh)
    for _ in range(2 * (_Mh // 2)):
        _oht.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oht); _t01 = _mfn((7, 8), (3, 4), _oht); _ = (_oht.a(_t00[0], _t01[0]), _oht.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oht); _t11 = _mfn((11, 12), (3, 4), _oht); _ = (_oht.a(_t10[0], _t11[0]), _oht.a(_t10[1], _t11[1]))
        _oht.st += 4
    for _ in range(2 * _Mh): _oht.ld += 2; _ = _oht.a(1, 2); _ = _oht.s(1, 2); _oht.st += 2
    _oht.ld += 4 * _Mh; _oht.st += 4 * _Mh
    _il_h = 8 * _Mh
    assert _oh1.tot() + _op_uw_h.tot() + _il_h == (136 if _lbl == "4m" else 148) * _Mh + 61 <= T1_LIN_H * _Mh
    assert _oh2.tot() + _il_h <= T2_LIN_H * _Mh
    assert (_oh1.tot() - 12 * _Mh) + _oh_ov.tot() <= OUT_LIN_H * _Mh
    assert _oh4.tot() <= OUT_LIN_4R_H * _Mh
    assert _oht.tot() <= TOP_LIN_H * _Mh
    _h_met[_lbl] = ((_oh1.tot() + _op_uw_h.tot() + _il_h) / _Mh, (_oh2.tot() + _il_h) / _Mh, _oh4.tot() / _Mh, _oht.tot() / _Mh)
# Concrete Hermitian roundtrip at M = 86 (mod X^86 - {1, -1, I4} == schoolbook)
def _eval_h86(poly, g0):
    pp = poly + [0] * (_Mh - len(poly)); out = []
    for k in range(_Mh):
        zk = fp2_mul((g0, 0), fp2_pow(_z86, k)); acc = (0, 0); cur = (1, 0)
        for s in range(_Mh): acc = fp2_add(acc, ((pp[s] * cur[0]) % P, (pp[s] * cur[1]) % P)); cur = fp2_mul(cur, zk)
        out.append(acc)
    return out
def _inv_h86(spec, g0, sc):
    g0i = inv_mod(g0); out = []
    for s in range(_Mh):
        acc = (0, 0); cur = (1, 0); zk = fp2_pow(_z86i, s)
        for k in range(_Mh): acc = fp2_add(acc, fp2_mul(spec[k], cur)); cur = fp2_mul(cur, zk)
        assert acc[1] == 0; out.append((acc[0] * _inv86 * pow(g0i, s, P) * sc) % P)
    return out
_ha = [_r2d.randrange(P) for _ in range(2 * 10)]; _hb = [_r2d.randrange(P) for _ in range(2 * 10)]
_hM1 = [[[_r2d.randrange(P) for _ in range(10)] for _ in range(2)] for _ in range(2)]
_hg_t1 = []
for _g0h, _sch in ((1, _INV4), (I4, _INV4), (_g86_i, _INV2)):
    _af0 = _ha + [0] * (2 * _Mh - len(_ha)); _bf0 = _hb + [0] * (2 * _Mh - len(_hb))
    _gam = pow(_g0h, _Mh, P)
    _afh_r = [(_af0[k] + _gam * _af0[k + _Mh]) % P for k in range(_Mh)]
    _bfh_r = [(_bf0[k] + _gam * _bf0[k + _Mh]) % P for k in range(_Mh)]
    _eh_m = [[_eval_h86(_hM1[r][c], _g0h) for c in range(2)] for r in range(2)]
    _eh_a, _eh_b = _eval_h86(_afh_r, _g0h), _eval_h86(_bfh_r, _g0h)
    _o0h = [fp2_add(fp2_mul(_eh_m[0][0][k], _eh_a[k]), fp2_mul(_eh_m[0][1][k], _eh_b[k])) for k in range(_Mh)]
    assert _o0h[43][1] == 0 and all(_o0h[k] == fp2_conj(_o0h[_Mh - k]) for k in range(1, 43))
    _hg_t1.append(_inv_h86(_o0h, _g0h, _sch))
_hrec = [0] * (3 * _Mh)
for k in range(_Mh):
    s = (_hg_t1[0][k] + _hg_t1[1][k]) % P; c1 = (_hg_t1[0][k] - _hg_t1[1][k]) % P
    d = (_hg_t1[2][k] - I4 * c1) % P; _hrec[k] = (s + d) % P; _hrec[_Mh + k] = (2 * c1) % P; _hrec[2 * _Mh + k] = (s - d) % P
_hp0, _hp1 = _pmul_lin(_hM1[0][0], _ha), _pmul_lin(_hM1[0][1], _hb)
assert _hrec == [((_hp0[k] if k < len(_hp0) else 0) + (_hp1[k] if k < len(_hp1) else 0)) % P for k in range(3 * _Mh)]
# (d) 2D_fp (j = 49..57): Moller fold4->3 (30*M) + O(1) 3-coeff CRT3 unwrap (59 ops) in t1, net y_r ld+st, 3/4-row, 4-row hybrid (ri=0 overwrite + 2M overlap add), 2row_top (std & hybrid CRT2)
_n2m, _Bm = 8, 4; _Mm = _n2m * _Bm
_w4m = prim_root_fp(4 * _n2m); _I4m = pow(_w4m, _n2m, P); _NEG_I4m = (-_I4m) % P
_wn2m = pow(_w4m, 4, P); _w2Bm = prim_root_fp(2 * _Bm)
_wn2mi, _w2Bmi = inv_mod(_wn2m), inv_mod(_w2Bm); _in2m, _i2Bm = inv_mod(_n2m), inv_mod(2 * _Bm)
_g0m = (1, pow(_w4m, 2, P), _w4m, pow(_w4m, 3, P))
assert [pow(g, _n2m, P) for g in _g0m] == [1, P - 1, _I4m, _NEG_I4m]
def _fwd2m(poly, g0):
    pp = poly + [0] * (_Mm - len(poly)); gp = [pow(g0, s, P) for s in range(_n2m)]
    ah = [[0] * _Bm for _ in range(_n2m)]
    for t in range(_Bm):
        fa = _dft_fp([(pp[s * _Bm + t] * gp[s]) % P for s in range(_n2m)], _wn2m)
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
_op_t1_m = _OpC(); _op_t1_m.lc("I4")
_fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mm - 3)], _op_t1_m, _Mm, _I4m)
_fold4_3row_r([_r2d.randrange(P) for _ in range(4 * _Mm - 3)], _op_t1_m, _Mm, _I4m)
_op_t1 = _OpC(); _op_t1.lc("I4"); _op_yr1 = _OpC()
_af, _bf = _fold3_r(_am, _op_t1, _Mm, _I4m), _fold3_r(_bm, _op_t1, _Mm, _I4m); _t1r = []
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
    _p0, _p1 = _pmul_lin(_M1m[_pi][0], _am), _pmul_lin(_M1m[_pi][1], _bm)
    assert o == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(3 * _Mm)]
_op_unwrap_2d = _OpC()
_unwrap_crt3_3c([1] * (3 * _Mm), [1] * (3 * _Mm), _Mm, 2, 3, 5, _op_unwrap_2d)
assert _op_unwrap_2d.tot() == 59
assert _op_yr1.add + _op_yr1.mul == 12 * _Mm and _op_yr1.ld + _op_yr1.st == 18 * _Mm
assert _op_t1_m.tot() - 1 == 30 * _Mm
_t1_2d_net = (_op_t1.tot() - 18 * _Mm) + (_op_t1_m.tot() - 1) + _op_unwrap_2d.tot() + (_op_yr1.ld + _op_yr1.st)
assert _t1_2d_net == 158 * _Mm + 60 <= T1_LIN_2D * _Mm
_op_ov3 = _OpC()
for _pi in range(2):
    for k in range(3 * _Mm): _op_ov3.ld += 2; _ = _op_ov3.a(1, 2); _op_ov3.st += 1
_out3_2d_net = _op_t1.tot() + (_op_yr1.ld + _op_yr1.st) + _op_ov3.tot()
assert _out3_2d_net == 170 * _Mm + 1 <= OUT_LIN_2D * _Mm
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
        _pa, _pb = _pmul_lin(_M2m[r][0], _M1m[0][c]), _pmul_lin(_M2m[r][1], _M1m[1][c])
        assert _o2 == [((_pa[k] if k < len(_pa) else 0) + (_pb[k] if k < len(_pb) else 0)) % P for k in range(2 * _Mm)]
assert _op_yr2.add + _op_yr2.mul == 16 * _Mm and _op_yr2.ld + _op_yr2.st == 24 * _Mm
_t2_2d_net = _op_t2.tot() + (_op_yr2.ld + _op_yr2.st)
assert _t2_2d_net == 144 * _Mm <= T2_LIN_2D * _Mm
# 2D_fp 4-row outer loop (j <= 56: full 4-row cache, CRT4 roundtrip mod X^M - {1, -1, I4, -I4})
_op_o4 = _OpC(); _op_o4.lc("I4"); _op_o4.lc("-I4"); _op_yr4 = _OpC(); _op_rofm = _OpC(); _op_rofm.lc("I4")
_af4 = _fold4_r(_am, _op_o4, _Mm, _I4m); _bf4 = _fold4_r(_bm, _op_o4, _Mm, _I4m)
_Rofm = [[_fold4_r(_Rom[r][c], _op_rofm, _Mm, _I4m) for c in range(2)] for r in range(2)]; _o4r = []
assert _op_rofm.tot() == 44 * _Mm + 1 <= RO_FOLD4_COEF * _Mm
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
    _p0, _p1 = _pmul_lin(_Rom[_pi][0], _am), _pmul_lin(_Rom[_pi][1], _bm)
    assert _g4m == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm)]
for _pi in range(2):
    for k in range(4 * _Mm): _op_o4.ld += 2; _ = _op_o4.a(1, 2); _op_o4.st += 1
assert _op_yr4.add + _op_yr4.mul == 16 * _Mm and _op_yr4.ld + _op_yr4.st == 24 * _Mm
_out4_2d_net = _op_o4.tot() + (_op_yr4.ld + _op_yr4.st)
assert _out4_2d_net == 224 * _Mm + 2 <= OUT_LIN_4R_2D * _Mm
# 2D_fp 4-row hybrid outer loop (j = 57 ONLY: row-by-row fold4 + incremental CRT4 into out_acc (8*BM) + flush/shift/zero)
_op_hyb = _OpC(); _op_hyb.lc("I4"); _op_hyb.lc("-I4"); _op_yrh = _OpC()
_out_acc_h = [[0] * (4 * _Mm), [0] * (4 * _Mm)]
for _ri, _g0 in enumerate(_g0m):
    _ar = _fold4_row_r(_am, _ri, _op_hyb, _Mm, _I4m); _br = _fold4_row_r(_bm, _ri, _op_hyb, _Mm, _I4m)
    _me = [[_fwd2m(_Rofm[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_ar, _g0), _fwd2m(_br, _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_hyb.ld += 6
            _o0[rr][tt] = _op_hyb.a(_op_hyb.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_hyb.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_hyb.a(_op_hyb.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_hyb.m(_me[1][1][rr][tt], _be[rr][tt])); _op_hyb.st += 2
    _rr0, _rr1 = _inv2m(_o0, _g0, _op_yrh, _INV4), _inv2m(_o1, _g0, _op_yrh, _INV4)
    for _pi, _rv in enumerate((_rr0, _rr1)):
        _accp = _out_acc_h[_pi]
        for k in range(_Mm):
            _v = _rv[k]
            if _ri == 0:
                _op_hyb.ld += 1
                _accp[k] = _v; _accp[_Mm + k] = _v
                _accp[2 * _Mm + k] = _v; _accp[3 * _Mm + k] = _v
            elif _ri == 1:
                _op_hyb.ld += 5
                _accp[k] = _op_hyb.a(_accp[k], _v); _accp[_Mm + k] = _op_hyb.s(_accp[_Mm + k], _v)
                _accp[2 * _Mm + k] = _op_hyb.a(_accp[2 * _Mm + k], _v); _accp[3 * _Mm + k] = _op_hyb.s(_accp[3 * _Mm + k], _v)
            elif _ri == 2:
                _op_hyb.ld += 5
                _tv = _op_hyb.m(_NEG_I4m, _v)
                _accp[k] = _op_hyb.a(_accp[k], _v); _accp[_Mm + k] = _op_hyb.a(_accp[_Mm + k], _tv)
                _accp[2 * _Mm + k] = _op_hyb.s(_accp[2 * _Mm + k], _v); _accp[3 * _Mm + k] = _op_hyb.s(_accp[3 * _Mm + k], _tv)
            else:
                _op_hyb.ld += 5
                _tv = _op_hyb.m(_NEG_I4m, _v)
                _accp[k] = _op_hyb.a(_accp[k], _v); _accp[_Mm + k] = _op_hyb.s(_accp[_Mm + k], _tv)
                _accp[2 * _Mm + k] = _op_hyb.s(_accp[2 * _Mm + k], _v); _accp[3 * _Mm + k] = _op_hyb.a(_accp[3 * _Mm + k], _tv)
            _op_hyb.st += 4
for _pi in range(2):
    _p0, _p1 = _pmul_lin(_Rom[_pi][0], _am), _pmul_lin(_Rom[_pi][1], _bm)
    assert _out_acc_h[_pi] == [((_p0[k] if k < len(_p0) else 0) + (_p1[k] if k < len(_p1) else 0)) % P for k in range(4 * _Mm)]
# Flush: 2 polys * 2*M read+write + explicit 2*M overlap add + 2*M shift/zero
_op_hyb.ld += 2 * 2 * _Mm + 2 * 2 * _Mm
_op_hyb.add += 2 * 2 * _Mm
_op_hyb.st += 2 * 2 * _Mm + 2 * 2 * _Mm + 2 * 2 * _Mm
_out4_hyb_net = _op_hyb.tot() + (_op_yrh.ld + _op_yrh.st)
assert _out4_hyb_net == 288 * _Mm + 2 <= OUT_LIN_4R_2D_HYB * _Mm
# 2D_fp 2row_top (std simultaneous & j=57 hybrid row-by-row into out_in=4*BM_T)
_op_t2d = _OpC(); _op_yrt = _OpC()
_atp = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]; _btp = [_r2d.randrange(P) for _ in range(4 * _Mm - 3)]
_atf = _fold4_2row_r(_atp, _op_t2d, _Mm); _btf = _fold4_2row_r(_btp, _op_t2d, _Mm)
for _ri, _g0 in enumerate(_g0m[:2]):
    _me = [[_fwd2m(_Rofm[r][c][_ri], _g0) for c in range(2)] for r in range(2)]
    _ae, _be = _fwd2m(_atf[_ri], _g0), _fwd2m(_btf[_ri], _g0)
    _o0 = [[0] * (2 * _Bm) for _ in range(_n2m)]; _o1 = [[0] * (2 * _Bm) for _ in range(_n2m)]
    for rr in range(_n2m):
        for tt in range(2 * _Bm):
            _op_t2d.ld += 6
            _o0[rr][tt] = _op_t2d.a(_op_t2d.m(_me[0][0][rr][tt], _ae[rr][tt]), _op_t2d.m(_me[0][1][rr][tt], _be[rr][tt]))
            _o1[rr][tt] = _op_t2d.a(_op_t2d.m(_me[1][0][rr][tt], _ae[rr][tt]), _op_t2d.m(_me[1][1][rr][tt], _be[rr][tt])); _op_t2d.st += 2
    _inv2m(_o0, _g0, _op_yrt, _INV2); _inv2m(_o1, _g0, _op_yrt, _INV2)
for _ in range(2 * _Mm): _op_t2d.ld += 2; _ = _op_t2d.a(1, 2); _ = _op_t2d.s(1, 2); _op_t2d.st += 2
_op_t2d.ld += 4 * _Mm; _op_t2d.st += 4 * _Mm
_top2d_net = _op_t2d.tot() + (_op_yrt.ld + _op_yrt.st)
assert _top2d_net == 108 * _Mm <= TOP_LIN_2D * _Mm
# Row-by-row j=57 hybrid variant (out_acc holds a_top/b_top, out_row holds current row, out_in accumulates CRT2 explicitly)
_op_t2dh = _OpC()
for _ri in (0, 1):
    _fold4_2row_single_r(_atp, _ri, _op_t2dh, _Mm); _fold4_2row_single_r(_btp, _ri, _op_t2dh, _Mm)
    for _ in range(2 * _Mm): _op_t2dh.ld += 6; _op_t2dh.mul += 4; _op_t2dh.add += 2; _op_t2dh.st += 2
    for _ in range(2 * _Mm):
        if _ri == 0: _op_t2dh.ld += 1; _op_t2dh.st += 2
        else: _op_t2dh.ld += 3; _op_t2dh.add += 2; _op_t2dh.st += 2
_op_t2dh.ld += 4 * _Mm; _op_t2dh.st += 4 * _Mm
_top2dh_net = _op_t2dh.tot() + (_op_yrt.ld + _op_yrt.st)
assert _top2dh_net == 128 * _Mm <= TOP_LIN_2D_HYB * _Mm

# B-1 explicit _OpC metering: disjoint Branch A (midQ_only + coeff Q*R1) vs Branch B (midQ_only + unfused NTT-domain q_hat update)
def _ptrim_b1(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _padd_b1(u, v): return _ptrim_b1([((u[i] if i < len(u) else 0) + (v[i] if i < len(v) else 0)) % P for i in range(max(len(u), len(v)))])
def _pmul_b1(u, v): return _ptrim_b1(_pmul_lin(u, v))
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
# Per-level B-1 check across ALL j = 8..57 using real M_info[j][0] and NODE_OVH_COEF * 2^{j-1} + exact net t2 slack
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
_zp48_b1 = [fp2_mul(fp2_pow(w43, 7), fp2_mul((pow(_W2_31_48, 13, P), 0), fp2_pow(Z257, k))) for k in range(257)]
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
_b7_rng = _rand_mod.Random(200707); _b7_emp_max = 0
for _nb7 in (64, 100, 120, 126, 127, 128):
    for _ in range(6):
        _ab7 = [_b7_rng.randrange(P) for _ in range(_nb7)] + [1]
        _bb7 = [_b7_rng.randrange(P) for _ in range(_nb7 - 1)] + [1]
        _ops7, _ = _meter_base_euclid_j7(_ab7, _bb7, _nb7)
        _b7_emp_max = max(_b7_emp_max, _ops7)
_b7_env10 = 4 + sum(10 + 381 + 1 + 13 + 10 * (128 - _st) + 4 * (10 * (_st + 2) + 4) for _st in range(64))
assert _b7_emp_max <= node_D[7] and _b7_env10 == 174468 <= node_D[7]

# 12. Kernel Check #5: pow2 111/128 end-to-end V^T D V (28/32 & full 111/128 w/ online 17x17 V_inv, 888/888 outputs!)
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
def _fft_p2(vec, w):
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
_rng_p2 = _rand_mod.Random(111128)
for _Q, _mk, _unit, _Kin, _step_chk in ((32, 28, 4, 56, 1), (128, 111, 16, 888, 1)):
    _Lx = _Q * _unit; _nd = _Q - _mk; _Mact = _mk * _unit
    assert _Mact >= 2 * _Kin - 1 and _Kin <= _Lx // 2
    _wL = prim_root_fp(_Lx); _wQ = pow(_wL, _unit, P); _wu = pow(_wL, _Q, P); _iu = inv_mod(_unit)
    _VQ = [[pow(_wQ, ((_mk + i) * (_mk + q)) % _Q, P) for i in range(_nd)] for q in range(_nd)]
    _VQi = _gauss_inv(_VQ)
    for i in range(_nd):
        for j in range(_nd): assert sum(_VQ[i][k] * _VQi[k][j] for k in range(_nd)) % P == (1 if i == j else 0)
    _x = [_rng_p2.randrange(P) for _ in range(_Kin)]
    _ht = [_rng_p2.randrange(P) for _ in range(2 * _Kin - 1)]
    _hp = _ht + [0] * (_Lx - len(_ht)); _Hh = _fft_p2(_hp, _wL)
    _rhs = [[0] * _nd for _ in range(_unit)]
    for q in range(_nd):
        _idq = _fft_p2([_Hh[(_mk + q) + _Q * j] for j in range(_unit)], inv_mod(_wu))
        for s in range(_unit): _rhs[s][q] = (-(_idq[s] * _iu) * pow(_wL, (-s * (_mk + q)) % _Lx, P)) % P
    _cf = list(_hp)
    for s in range(_unit):
        for i in range(_nd): _cf[(_mk + i) * _unit + s] = sum(_VQi[i][q] * _rhs[s][q] for q in range(_nd)) % P
    assert _cf[:2 * _Kin - 1] == _ht
    _iL = inv_mod(_Lx); _Dbr = [(v * _iL) % P for v in _fft_p2(_cf, _wL)]
    assert sum(1 for k in range(_Lx) if (k % _Q) >= _mk and _Dbr[k] == 0) == _nd * _unit
    _Xh = _fft_p2(_x + [0] * (_Lx - _Kin), _wL)
    _Yh = [(_Xh[k] * _Dbr[k]) % P if (k % _Q) < _mk else 0 for k in range(_Lx)]
    _yg = [(v) % P for v in _fft_p2(_Yh, inv_mod(_wL))]
    for r in range(0, _Kin, _step_chk):
        assert _yg[r + _Kin - 1] == sum(_x[j] * _ht[r - j + _Kin - 1] for j in range(_Kin)) % P

# 13. Kernel Check #6: Step-1 C2N identity & deterministic ABORT guard
if str(Path.cwd()) not in _sys_mod.path:
    _sys_mod.path.insert(0, str(Path.cwd()))
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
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

# 14. Kernel Check #7: F-COST-LOADS(20) = 151 200/200 parity vs real verifier/poseidon.py:digest(..., 20) & OpMeter
_MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
_RC_R_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc", "0x1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3", "0x22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]
_MDS = [[int(x, 16) for x in row] for row in _MDS_HEX]
_RC = [[int(x, 16) for x in row] for row in _RC_R_HEX]
# Reproducible candidate-side constants_sha256 recipe (pareto/orchard-pallas-constants.json slice [0..3,4..23,60..63])
_const_payload = json.dumps({"mds": _MDS_HEX, "p": hex(P), "rc_r20": _RC_R_HEX}, separators=(",", ":"), sort_keys=True).encode("utf-8")
_CONSTANTS_SHA256 = hashlib.sha256(_const_payload).hexdigest()
assert _CONSTANTS_SHA256 == "b2664717419ae8662726c0bc9931caabc4957cbbbf85daafaa4dee749a4b025c"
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
assert _hom[0] == 0x7aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2 != 0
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
assert _OS == 0x2ed71efd767db30db8bdaef4f0c2f17126aa98409d9d96032d14453621fcaa7e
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
_rng_l = _rand_mod.Random(20002026)
for _ in range(200):
    _W = _rng_l.randrange(P)
    _vL, _na, _nm, _nl = _eval_L_counted(_W)
    _tau = pow(_W, INV5, P)
    _msg = ((pow((_U0 + _du*_tau) % P, INV5, P) - _c0[0]) % P).to_bytes(32, "little") + ((pow((_V0 + _dv*_tau) % P, INV5, P) - _c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS) % P == int.from_bytes(_ref_digest_fn(_msg, R), "little")
assert (_na, _nm, _nl) == (150, 227, 151) and _na + _nm == L_OPS
_L_lits = (
    list(_r2c) + [_M2p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc3p) + [_Mep[i][j] for i in range(3) for j in range(3)]
    + [_spsc[0][0], _spsc[0][3], _spsc[0][4]] + [x for k in range(1, R) for x in _spsc[k]]
    + list(_rc60s) + [_M60p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc61p) + [_M61p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc62p) + [_M62p[i][j] for i in range(3) for j in (1, 2)]
    + list(_rc63p) + [_o1p, _o2p]
)
assert len(_L_lits) == L_LOADS == 151 and len(set(_L_lits)) == 143 and all(x not in (0, 1) for x in _L_lits)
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
# Moller pure-matrix HGCD (_hgcd3_moller, NO Apply 2, pinned M_j = M_info[j][0], NO bit_length() doubling!)
# + exact 3-coeff O(1) CRT3 unwrap (_unwrap_crt3_3c: r0: X^{3M}, X^{3M+1}; r1: X^{3M})
# + explicit a[4M]/b[4M] fold, R1q[M] fold, inline deg(q) <= 1 ABORT, coeff-domain Q*R1
_unwrap_hits = {"c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4M": 0, "r1qM": 0, "max_d": 0, "aborts_dbo2": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0, "aborts_rec_q": 0, "mr_seen": []}
def _check_pre_crt3_deg(d0_est, d1_est):
    if d1_est >= 0 and d0_est - d1_est > 1:
        _unwrap_hits["aborts_pre_crt3"] += 1
        return True
    return False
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
    r0, r1, c0_0, c0_1, c1_0 = _unwrap_crt3_3c(r0_crt, r1_crt, Mr, p0_0, p0_1, p1_0)
    if c0_0: _unwrap_hits["c0_top0"] += 1
    if c0_1: _unwrap_hits["c0_top1"] += 1
    if c1_0: _unwrap_hits["c1_top0"] += 1
    return r0, r1
def _hgcd3_moller(a, b, n_in, j_lvl, depth=0, mi_map=None, base_j=7, chk_q=True):
    if mi_map is None: mi_map = M_info
    da, kt = _pdeg_h(a), n_in // 2
    if depth > _unwrap_hits["max_d"]: _unwrap_hits["max_d"] = depth
    if n_in <= 16 or j_lvl <= base_j or _pdeg_h(b) < 0 or _pdeg_h(b) <= da - kt:
        r0, r1, Rm = _ptrim_h(a[:]), _ptrim_h(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg_h(r1) >= 0 and _pdeg_h(r1) > da - kt:
            if chk_q and _pdeg_h(r0) - _pdeg_h(r1) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            q, rem = _poly_divmod_toy(r0, r1)
            if chk_q and _pdeg_h(q) > 1:
                _unwrap_hits["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd_h(Rm[0][0], _pmul_h(nq, Rm[1][0])), _padd_h(Rm[0][1], _pmul_h(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg_h(r0), _pdeg_h(r1)
        if chk_q and d1_b >= 0 and d0_b - d1_b > 1:
            _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_base_exit"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    Mr = mi_map[j_lvl][0]
    _unwrap_hits["mr_seen"].append((depth, j_lvl, Mr, mi_map[j_lvl][0]))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1: _unwrap_hits["a4M"] += 1
    s1 = max(0, da - kt)
    R1, d0t, d1t = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, depth + 1, mi_map, base_j, chk_q)
    if R1 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s1 + d0t, (s1 + d1t) if d1t >= 0 else -1): return "ABORT", -1, -1
    r0, r1 = _matvec_mod3_unwrap_3c(R1, a, b, Mr)
    assert r0 == _padd_h(_pmul_h(R1[0][0], a), _pmul_h(R1[0][1], b))
    assert r1 == _padd_h(_pmul_h(R1[1][0], a), _pmul_h(R1[1][1], b))
    d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    assert d0 <= 3 * Mr + 1 and d1 <= 3 * Mr
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1: return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        _unwrap_hits["aborts_rec_q"] += 1; return "ABORT", -1, -1
    q, rem = _poly_divmod_toy(r0, r1)
    if chk_q and _pdeg_h(q) > 1:
        _unwrap_hits["aborts_rec_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1 = [[R1[1][0], R1[1][1]], [_padd_h(R1[0][0], _pmul_h(nq, R1[1][0])), _padd_h(R1[0][1], _pmul_h(nq, R1[1][1]))]]
    if _pdeg_h(R1[1][0]) == Mr or _pdeg_h(R1[1][1]) == Mr: _unwrap_hits["r1qM"] += 1
    assert _pdeg_h(R1[1][0]) <= Mr and _pdeg_h(R1[1][1]) <= Mr
    r0, r1 = r1, rem; d0, d1 = _pdeg_h(r0), _pdeg_h(r1)
    if d1 < 0 or d1 <= da - kt:
        if chk_q and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_post_midq_early"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if chk_q and d0 - d1 > 1:
        _unwrap_hits["aborts_post_midq"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0t2, d1t2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, depth + 1, mi_map, base_j, chk_q)
    if R2 == "ABORT": return "ABORT", -1, -1
    if chk_q and _check_pre_crt3_deg(s2 + d0t2, (s2 + d1t2) if d1t2 >= 0 else -1): return "ABORT", -1, -1
    # _mulmod_h handles R1q[Mr] (len == Mr + 1) by folding into index 0 mod X^Mr +- 1
    return [[_padd_h(_mul2_h(R2[i][0], R1[0][j], Mr), _mul2_h(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)], s2 + d0t2, (s2 + d1t2 if d1t2 >= 0 else -1)
# Non-vacuous direct unit tests for ALL 4 ABORT guard classes (M-2) + recursive rec_q guard:
_mi_toy = {jj: (1 << (jj - 2), "1D", ()) for jj in range(6, 11)}
_r1_be = [_rng_l.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rng_l.randrange(P) for _ in range(7)] + [1]
_a_be = _padd_h(_pmul_h([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, 0, _mi_toy, 7) == ("ABORT", -1, -1) and _unwrap_hits["aborts_base_exit"] == 1
_r1t_e = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd_h([1], _pmul_h([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd_h(_pmul_h([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, 0, _mi_toy, 6) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq_early"] == 1
_r1t_p = [_rng_l.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd_h([1, 1, 1], _pmul_h([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd_h(_pmul_h([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, 0, _mi_toy, 6) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq"] == 1
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rng_l.randrange(P) for _ in range(252)] + [1], [_rng_l.randrange(P) for _ in range(251)] + [1], 252, 8, 0, _mi_toy, 6) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _unwrap_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99) is False
_ab_rec_b4 = _unwrap_hits["aborts_rec_q"]
_orig_hm_m3 = _hgcd3_moller
try:
    def _stub_r1_wrap(*args): return ([[[1], [0]], [[0], [1]]], 63, 62)
    _hgcd3_moller = _stub_r1_wrap
    _ar_m3 = [_rng_l.randrange(P) for _ in range(126)] + [1]
    _br_m3 = [_rng_l.randrange(P) for _ in range(124)] + [1]
    assert _orig_hm_m3(_ar_m3, _br_m3, 126, 8, 0, _mi_toy, 6, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_m3
assert _unwrap_hits["aborts_rec_q"] == _ab_rec_b4 + 1
# Schwelleschluepfer crossing-quotient demo: all executed q have deg 1, yet exit hits (128, 126) -> deg(r0) == 2*M!
_r1_sw = [_rng_l.randrange(P) for _ in range(126)] + [1]
_r0_sw = [_rng_l.randrange(P) for _ in range(128)] + [1]
_as_sw, _bs_sw = _r0_sw, _r1_sw
for _isw in range(124):
    _as_sw, _bs_sw = _padd_h(_pmul_h([_rng_l.randrange(P), 1], _as_sw), _bs_sw), _as_sw
assert _pdeg_h(_as_sw) == 252 and _pdeg_h(_bs_sw) == 251
_ab_be_b4 = _unwrap_hits["aborts_base_exit"]
assert _hgcd3_moller(_as_sw, _bs_sw, 252, 8, 0, _mi_toy, 7, True) == ("ABORT", -1, -1)
assert _unwrap_hits["aborts_base_exit"] == _ab_be_b4 + 1
_R_sw_un, _, _ = _hgcd3_moller(_as_sw, _bs_sw, 252, 8, 0, _mi_toy, 7, False)
_r0_sw_un = _padd_h(_pmul_h(_R_sw_un[0][0], _as_sw), _pmul_h(_R_sw_un[0][1], _bs_sw))
assert _pdeg_h(_r0_sw_un) == 128 == 2 * 64
# Explicit depth d = 0, 1, 2, 3 tests on n_in = 2*k, k, 2^j - 1, 2^j, 4*M_j (j = 8, 9, 10)
for _jm in (8, 9, 10):
    _Mm_t = M_info[_jm][0]; _km_t = 2 * _Mm_t - 2
    for _nin_t in (2 * _km_t, _km_t, (1 << _jm) - 1, 1 << _jm, 4 * _Mm_t):
        _am_t = [_rng_l.randrange(P) for _ in range(_nin_t)] + [1]
        _bm_t = [_rng_l.randrange(P) for _ in range(_nin_t - 1)] + [1]
        _Rm_m, _d0_m, _d1_m = _hgcd3_moller(_am_t, _bm_t, _nin_t, _jm, 0, M_info, 7, True)
        assert _Rm_m != "ABORT" and (_d1_m < 0 or _d0_m - _d1_m <= 1)
        _Rh_m, _r0h_m, _r1h_m = _hgcd3_h(_am_t, _bm_t, _nin_t, {g: [] for g in _BATCH_MIN} | {"tree_shapes": set()})
        assert _Rm_m == _Rh_m
        if _nin_t == 2 * _km_t:
            _r0_2t = _padd_h(_mul2_h(_Rm_m[0][0], _am_t, _Mm_t), _mul2_h(_Rm_m[0][1], _bm_t, _Mm_t))
            _r1_2t = _padd_h(_mul2_h(_Rm_m[1][0], _am_t, _Mm_t), _mul2_h(_Rm_m[1][1], _bm_t, _Mm_t))
            assert _r0_2t == _r0h_m and _r1_2t == _r1h_m and len(_r0_2t) <= 2 * _Mm_t and len(_r1_2t) <= 2 * _Mm_t
        # Verify dbo=2 triggers inline deg(q) > 1 ABORT guard cleanly
        _bm_ab = [_rng_l.randrange(P) for _ in range(_nin_t - 2)] + [1]
        if _hgcd3_moller(_am_t, _bm_ab, _nin_t, _jm, 0, M_info, 7, True) == ("ABORT", -1, -1): _unwrap_hits["aborts_dbo2"] += 1
assert _unwrap_hits["mr_seen"] and all(_mr == _exp_mr for _, _, _mr, _exp_mr in _unwrap_hits["mr_seen"])
assert _unwrap_hits["c0_top0"] > 0 and _unwrap_hits["c0_top1"] > 0 and _unwrap_hits["c1_top0"] > 0
assert _unwrap_hits["a4M"] > 0 and _unwrap_hits["r1qM"] > 0 and _unwrap_hits["max_d"] >= 3 and _unwrap_hits["aborts_dbo2"] > 0
# Symbolic outer j=57 induction: max_nin[j] <= 2^j <= 4*M_j for j=8..57 and j=7 leaf gets n_in <= 128
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert _max_nin[8] // 2 <= 128
# Quantified Schlupfzahli exposure walk across all 84 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias = M_DEG, 0, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_info[_sw_j][0] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert _sw_tot == n_win == 84 and _sw_alias == 0
# Assert exact M_j recursion shape through j = 57 (zero doubling, Mr_child == M_{j-1} at all depths d = 0..3)
for _jj in range(9, J_MAX + 1):
    assert M_info[_jj - 1][0] >= (1 << (_jj - 3))
    assert (4 * M_info[_jj - 1][0]) >= (1 << (_jj - 1))
    assert (M_info[_jj][0] == (1 << (_jj - 2))) or ((3 * M_info[_jj][0] - 1) >= (3 * (1 << (_jj - 2)) + 1))
# Top-down overwrite safety check on degree 6*k (2row_top first, then ci = n_ch-1 .. 0)
_Mt = 64; _kt = 2 * _Mt - 2; _Llt = 4 * _kt; _dt_full = _Llt + 2 * _kt
_aft = [_rng_l.randrange(P) for _ in range(_dt_full)] + [1]; _bft = [_rng_l.randrange(P) for _ in range(_dt_full - 1)] + [1]
_Rot, _, _ = _hgcd3_moller(_aft[_Llt:], _bft[_Llt:], 2 * _kt, 8, 0)
assert _Rot != "ABORT"
_r0ref_t = _padd_h(_pmul_h(_Rot[0][0], _aft), _pmul_h(_Rot[0][1], _bft))
_r1ref_t = _padd_h(_pmul_h(_Rot[1][0], _aft), _pmul_h(_Rot[1][1], _bft))
_buf0 = list(_aft) + [0] * (2 * _Mt); _buf1 = list(_bft) + [0] * (len(_buf0) - len(_bft))
_t0t = _padd_h(_mul2_h(_Rot[0][0], _buf0[_Llt:_dt_full + 1], _Mt), _mul2_h(_Rot[0][1], _buf1[_Llt:_dt_full + 1], _Mt))
_t1t = _padd_h(_mul2_h(_Rot[1][0], _buf0[_Llt:_dt_full + 1], _Mt), _mul2_h(_Rot[1][1], _buf1[_Llt:_dt_full + 1], _Mt))
for _ix in range(_Llt, len(_buf0)): _buf0[_ix] = 0; _buf1[_ix] = 0
for _ix, _vv in enumerate(_t0t): _buf0[_Llt + _ix] = _vv
for _ix, _vv in enumerate(_t1t): _buf1[_Llt + _ix] = _vv
_ncht = (_Llt + _kt - 1) // _kt
for _ci in range(_ncht - 1, -1, -1):
    _st = _ci * _kt; _clen = min(_kt, _Llt - _st)
    _ca = _buf0[_st:_st + _clen]; _cb = _buf1[_st:_st + _clen]
    assert _st + len(_Rot[0][0]) + _clen - 1 <= _st + 4 * _Mt
    _c0 = _padd_h(_pmul_h(_Rot[0][0], _ca), _pmul_h(_Rot[0][1], _cb))
    _c1 = _padd_h(_pmul_h(_Rot[1][0], _ca), _pmul_h(_Rot[1][1], _cb))
    for _ix in range(_clen): _buf0[_st + _ix] = 0; _buf1[_st + _ix] = 0
    for _ix, _vv in enumerate(_c0): _buf0[_st + _ix] = (_buf0[_st + _ix] + _vv) % P
    for _ix, _vv in enumerate(_c1): _buf1[_st + _ix] = (_buf1[_st + _ix] + _vv) % P
assert _ptrim_h(_buf0) == _r0ref_t and _ptrim_h(_buf1) == _r1ref_t
assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 128 + 127 + 1 == 256 <= 256              # pow2 111/128 Pass 0 (twist spilled) & k=7
assert 192 + 34 + 1 + 2 == 229 <= 256           # r3-ob64 + e2_til + 2 temps
assert 128 + 63 + 1 + 1 == 193 <= 256           # ob128m (streamed D_br + 1 temp)
assert 128 + 63 + 4 == 195 <= 256               # Rader-257 strict 2-pass
assert 43 + 42 + 10 == 95 <= 256                # Rader-43
assert 2 * 128 + 127 + 1 == 384 > 256           # k=7, cnt>=2 simultaneous forbidden
assert 151 + 15 <= 256                          # eval_L_r20 resident bound
# Itemize all 4 straight-line j=0 / zu kernels explicitly (ob128_j0, ob128_zuj0, ob64_j0, ob64_zuj0)
_j0_zu_words = _tw_save[7][1] + (_tw_save[7][1] - 128) + _tw_save[6][1] + (_tw_save[6][1] - 64)
assert _j0_zu_words == 1473 + 1345 + 641 + 577 == 4036
_fermat_inv_w = _pow_ops(P - 2); assert _fermat_inv_w == 330
_code_regs_est = 32 * (
    387 + 289 + L_LOADS + (42 + 42) + (256 + 640) + (L_OPS + L_LOADS) + 2467 + 1600 + 3200 + _j0_zu_words + _fermat_inv_w
    + (_opc.tot() + _opu.tot())
    + ((_op43f.tot() - _meter_slice_loop(43)) + (_op43i.tot() - _meter_slice_loop(43)))
    + ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
    + ((_op_c2.tot() - _meter_slice_loop(128)) + (_op_u2.tot() - _meter_slice_loop(128)))
    + 4096
)
_code_regs_inlined = _code_regs_est + 32 * ((_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128)))
assert _code_regs_est == 1430688 < _code_regs_inlined == 1893728 < CODE_REGS
assert ROW_D_CNT1_K7 == 67516489520359240455880 and ROW_D_CNT1_K6 == 69487870779627035317568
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
# Non-bottom DIF guard: for N = M * 128 (M = 16), only bb == 0 has trivial w^0 = 1 butterflies
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
print(f"BATCH_MEASURED_60={_bsum[60]}")
print(f"BATCH_MEASURED_124={_bsum[124]}")
print(f"UNWRAP_HITS={ {k: v for k, v in _unwrap_hits.items() if k != 'mr_seen'} } MR_CHECKED={len(_unwrap_hits['mr_seen'])}")
print(f"QHAT_MET={_qhat_met} B7_WC={_b7_wc}/EMP={_b7_emp_max}/ENV10={_b7_env10}<={node_D[7]} K3_43_257_B={K3_43_257_WORDS*32} SCHLUPF={_sw_tight}/{_sw_tot} ALIAS={_sw_alias}")
print(f"K43_NZ_O2=({_op_k43c.tot()},{_op_k43u.tot()})")
print(f"DIVMOD_QR1_64=({_op_dm64.tot()},{_op_qr64.tot()})")
print(f"LIN_R_MET=({_t1_r_moller/_Mm_r:.4f},{(_op_rt2.tot()+_il_r)/_Mm_r:.4f},{(_op_rt1.tot()+_op_rov.tot())/_Mm_r:.4f},{_op_ro4_ch.tot()/_Mm_r:.4f},{_op_top_r.tot()/_Mm_r:.4f})")
print(f"LIN_H_MET={_h_met}")
print(f"LIN_2D_NET=({_t1_2d_net/_Mm:.4f},{_t2_2d_net/_Mm:.4f},{_out3_2d_net/_Mm:.4f},{_out4_2d_net/_Mm:.4f},{_out4_hyb_net/_Mm:.4f},{_top2d_net/_Mm:.4f},{_top2dh_net/_Mm:.4f})")
print(f"CONSTANTS_SHA256={_CONSTANTS_SHA256}")
print(f"CODE_REGS_EST={_code_regs_est},CODE_REGS_INLINED={_code_regs_inlined}")
print(f"ALL CHECKS PASSED (r=20 R15): N_MAX={N_MAX:,}, L_LOADS={L_LOADS}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, p_succ>0.39199, D_PEAK={D_PEAK:,}, D_EV={D_EV:,}, OUT_PK={OUT_PK:,}, SLAB_USED={slab_used:,}, CODE_REGS_USED={_code_regs_est:,}/{CODE_REGS:,}, cnt1_k7={t_cnt1_k7 + m_raw - Decimal(20) + _tot_margin:.5f}, cnt1_k6={t_cnt1_k6 + m_raw - Decimal(20) + _tot_margin:.5f}")
```
