# Orchard Poseidon `r = 11` (`poseidon-orchard-r11-prefix-v1`): 100% Pure 1D Real-to-Hermitian `2^31 * 257` Stage C with Exact `89/128` Van der Hoeven TFT, Block-Constant Real `M_1^{-1}`, and 3-Row 1D `(X^M-1, X^M+1, X^M-i)` Stage D Half-GCD

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r11-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 11` partial rounds `4..14`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(11) = 216 + 21 * 11 = 447` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r11-prefix-v1` | `r = 11`, `C(11) = 447`, `D = 5^17 = 762,939,453,125`, `m = (D - 1)/2 = 381,469,726,562` |
| Total primitive operations `N_max` | `44,161,791,334,067,817` | Exact integer sum of Stages B, C, D, E, F, G (Appendix A) |
| **`time_log2`** (`log2(N_max / 447)`) | **`46.49048`** | Raw `46.489517190...` (`+0.00096 b` margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `49,188,115,054,592` B | `POOL_CAP (49,119,393,480,704) + SLAB_D (68,719,476,736) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`45.48440`** | Raw `45.483375003...` (`+0.00102 b` margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`71.97488`** | `46.49048 + max(0, 45.48440 - 20) = 71.97488` (`-0.09323 b` vs live `72.06811`) |
| `preprocessing_log2` | `20` | Offline literal derivation `33,898` ops (`< 252,000`, charged at `1,000,000` inside `N_max`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-145`, `eps_coin < 2^-64` |

### Key Structural Advances

1. **Zero 2D Coset Toeplitz in Stage C (100% Pure 1D `N_full = 2^31 * 257`):** Because `2^32 || (P - 1)` and `257 | (P + 1)`, we have `2 * N_full = 2^32 * 257 | (P^2 - 1)` with the entire power-of-2 factor `2^32` purely real in `F_p`. All `31` Graeffe steps run on full untruncated `O_1: X^{N_full} - 1` and `O_2: X^{N_full} + 1` inside `2 * 32 * N_full = 35.32` TB (`<< 49.12` TB), requiring only **one** 1D extension per Graeffe step (zero `geo_ext`, zero `x_conv`).
2. **Exact `89/128` Van der Hoeven TFT + Block-Constant Purely-Real `M_1(y_s)^{-1} in F_p`:** For the `185` Montgomery squaring steps (`v = 2^37`, `140` bit-0 + `45` bit-1), we truncate the top `7` radix-2 layers to `89/128` blocks (`N' = 89 * 2^24 * 257 = 383,745,261,568 = 1.005965 * m`) using exact Scaled-`ITFT(128, 89)` (zero `INV2` multiplications inside the butterflies, `1/N_full` absorbed at zero ops). Because `M_1(X) = prod_{r=0}^{88} (X^B - c_r)` with `B = 2^24 * 257` and `c_r = W_{128}^{bitrev(r)} in F_p`, on every block `s in {0..88}` of `O_2'` the vanishing factor `M_1(y)` is a **single purely-real constant** `m_s = prod_{r=0}^{88} (d_s - c_r) in F_p^*` (`2,848` B total, `0` array loads, `1.0` real MUL per real word!). Moreover, `rev(Y^v M_1)` has only `33` nonzero terms below `ell = 139,714,488,479`, making Step-1-first `q_0` formation a `33`-term sparse linear combination.
3. **100% Pure 1D 3-Row `(X^M - 1, X^M + 1, X^M - i)` Half-GCD in Stage D (`j = 8..37`):** Because `i = W_4 in F_p` satisfies `i^P = i`, the roots of `X^M - i` for `M = 2^a * 257` (`4M | P^2 - 1`) are closed under Frobenius conjugation (`1.0x` real-to-Hermitian storage) and arise via a **purely-real shift** `r_i in F_p` (`r_i^M = i`). Combining `R_1 * [a_bot, b_bot] + X^{s_1} * [r_{0,top}, r_{1,top}]` gives strictly zero wraparound on `3 * M_j` (Row 1) and `2 * M_j` (Row 2) with exact 1D child reuse `X^{M/2}-1 U X^{M/2}+1 = X^M - 1`, eliminating all 2D nodes in Stage D.
4. **Tight `TwoEndedArena` Memory (`49.188` TB, raw `45.48338 < 45.48440` claimed):** All `185` squaring steps run in-place inside `4.0000 * 32 * N' = 49,119,393,480,704` B (`POOL_CAP`). A `16,338`-event physically pure LIFO `TwoEndedArena` walk verifies Stage D pool peak (`47,717,086,658,560` B) stays `1.40` TB strictly below Stage C peak, while `SLAB_D = 2^36` B (`68.72` GB) strictly bounds all `j <= 27` subtrees plus tables (`44.02` GB).

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is
`P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Its verified exact factorization invariants are:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0` and `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222` equal to `1`, bits `221..94` equal to `128` consecutive zeros (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, and `257 | (P + 1)`, so `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a quadratic non-residue modulo `P` (`5^{(P-1)/2} == P - 1 mod P`), defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.

### Register-File Audit (`387` words = `256` field + `131` integer)

Under `orchard-field-ram-v2`, every field operation (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive operation; integer loop/address arithmetic is explicitly charged in our kernel operation budgets. Every kernel strictly obeys `<= 256` simultaneously live field registers (counting all data, twiddles, and constants):

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`106` if resident) | `3` | **`18 <= 256` (`124 <= 256` if all `106` resident)** |
| Stage B `radix-3` DIF pass (`B_INTERP` Part a) | `3` | `4` (`-1/2`, `c_2`, `omega_B^{-1}`, `tw_q`) | `3` | **`10 <= 256`** |
| Stage B `Bostan-Schost 60-pt` (`4` x `128`-pt NTT) | `128` (`buf`) | `64` (`W128_POW`, shared fwd/inv) | `6` | **`198 <= 256`** |
| Middle radix-2 pass `ob64` (6 layers, online running twiddles) | `64` | `63` | `18` | **`145 <= 256`** |
| Real-to-Hermitian `Rader-257` (`M = 128` sequential even/odd) | `128` | `63` (`W_{128}` powers) | `2` | **`193 <= 256`** |
| Fused `TOP7_full(128)` (Graeffe phase, layer-7 `(w, w*i)` pairs) | `128` | `64` (`63` + `W_{256}^{64}`) | `2` | **`194 <= 256`** |
| Fused `TOP7_prime(128, 89)` (Squaring phase; 1-scratch in-place butterfly) | `128` | `127` (`W_{256}` table) | `1` | **`256 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

---

## 3. Stages A & B: Bypass Line, `269`-Arith + `106`-Load Scaled `L(W)`, and `O_1` Initialization

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Let `c_0, c_1` be the round constants of rounds `0, 1`, and `C_0 = (2^65 + c_{0,2})^5`. Writing `(U, V) = ((nk + c_{0,0})^5, (rho + c_{0,1})^5)`, the state entering round `1`'s S-box is `z = MDS * [U, V, C_0]^T + c_1`. Choosing `(U_0, V_0)` so `z_1 = z_2 = 0` and direction `(du, dv) = (MDS[0][1], -MDS[0][0])` makes `z_0` constant (`const_val`) along the line `(U, V) = (U_0 + du * tau, V_0 + dv * tau)` while `z_1 = d_1 * tau` and `z_2 = d_2 * tau`. After round `1`'s S-box and MDS, the state entering round `2` is affine in `W = tau^5`:
`st_2(W) = st_c + W * st_w`,
where `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` is a bijection on `F_p`. Hence the `r = 11` Orchard digest along this line is a univariate polynomial `f_D(W) in F_p[W]` of degree `D = 5^{2 + 11 + 4} = 5^{17} = 762,939,453,125` with nonzero leading coefficient `a_D` (verified in Appendix A).

For a uniformly random centre `c in F_p` (drawn via `64` independent `255`-bit rejection draws, failure probability `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial
`g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (where `t = s^2`)
has degree `m = (D - 1) / 2 = 381,469,726,562` and nonzero leading coefficient `a_D` in `t^m` and constant term (`t^0`) `D * a_D * c^{2m}` (which is its leading term in `c^{2m}`). Any root `t = s^2 in F_p^*` of `g_c(t)` yields a distinct-input collision `f_D(c + s) = f_D(c - s)` with `c + s != c - s`.

### 3.2 Exact `269`-Arith + `106`-Load Scaled Sparse Line Program `L(W)`
Applying the Grassi et al. backward sparse factorization across the `11` partial rounds (`M_curr = M_sparse * diag(1, M_hat)` pushed backwards into round `3`), pulling lane-`0` constants backwards while propagating lane-`(1, 2)` constants into round `60`, rescaling the partial-round state so `m_{00}' = 1` on all `11` partial rounds and `w_0' = w_1' = 1` on partial round `0`, pulling column-`0` row scales out of rounds `2, 60, 61, 62`, and dividing round `63` coordinate `0` by `OUT_SCALE = M_{63,s}[0][0]` produces a straight-line program `L(W) = OUT_SCALE^{-1} * f_D(W)` with exactly **`269` canonical `F_p` arithmetic operations (`105 ADD + 164 MUL`)**:
- Round `2`: `3 ADD + 9 MUL + 6 MUL + 6 ADD = 24` ops.
- Round `3`: `3 ADD + 9 MUL + 9 MUL + 6 ADD = 27` ops.
- Partial round `0` (`w_0' = w_1' = 1`): `1 ADD + 3 MUL + 2 ADD + 2 MUL + 2 ADD = 10` ops.
- Partial rounds `1..10`: `10 * (1 ADD + 3 MUL + 2 MUL + 2 ADD + 2 MUL + 2 ADD) = 120` ops.
- Rounds `60, 61, 62`: `3 * (3 ADD + 9 MUL + 6 MUL + 6 ADD) = 72` ops.
- Round `63` (scaled coord `0` only): `3 ADD + 9 MUL + 2 MUL + 2 ADD = 16` ops.
Total = `24 + 27 + 10 + 120 + 72 + 16 = 269` arithmetic ops, plus **`106` nontrivial constant-literal loads** (`r2_shift[3]`, `M_2_p` cols `1..2`: `6`, `rc_3_p[3]`, `M_entry_p[9]`, `sp0`: `3`, `sp1..10`: `50`, `3 * (rc_r[3] + M_r` cols `1..2`: `6) = 27`, `rc_63_p[3]`, `r63_w1, r63_w2[2]`; `98` distinct values, `0` entries equal to `0` or `1`, with all `M_*_p[i][0] == 1` and `sp0[1:3] == (1, 1)` verified directly inside `eval_L_r11` in Appendix A), totaling `375` ops per call before the `+30` state/loop overhead (verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 11)` in Appendix A). Because all `106` literals fit simultaneously inside the `256`-word field register file (`106 + 18 = 124 <= 256` registers, `3,392` B inside `CODE_REGS = 2,097,152` B), explicitly billing all `106` constant-literal loads per `L(W)` call in both Stage B `B_EVAL` and Stage F is strictly conservative (no zero-cost immediates or uncharged streaming assumed). Offline derivation of all `113` literals (`106` inside `L(W)` plus `6` recovery constants `U0,V0,du,dv,c0[0],c0[1]` and `OUT_SCALE`) from the pinned `orchard-pallas-constants.json` is op-counted via `OpMeter` in Appendix A, which also asserts exact equality of all `113` `OpMeter`-derived literals against the `200/200`-verified `L(W)` literals: `359 ADD/SUB + 940 MUL + 80 * 330 (26,400) INV_MULS = 27,699` canonical field ops (using `(P-2).bit_length() = 255`, `popcount(P-2) = 77`, so `inv_mod` takes `254 + 76 = 330` muls/squarings); adding `57` RC loads + `9` MDS loads + `113` stores + `20` negations + `1,000` control ops + `5,000` primitive-root search bound (`INV5`, `W_{2^{32}}`, `W_3`, `Z_{257}`) gives **`33,898` ops (`<< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Stage B Evaluation and `O_1` Initialization (`ROW_B = 439,444,674,321,408`)
Because `2^{32} | (P - 1)` and `3 | (P - 1)`, the multiplicative subgroup `H_B` of order `3 * 2^{31} = 6,442,450,944` satisfies `H_B | (P - 1)/2`, so every element of `H_B` is a quadratic residue in `F_p^*`. Choose concrete parameters `K_B = 60`, `N_B = 60 * H_B = 386,547,056,640 >= m + 1`, `u_0 = 1` (`v_0 = 1`), `q_r = 2`, `r = q_r^2 = 4`, `v_k = 2^k mod P`, `u_k = 4^k = v_k^2`, `omega_B = prim_fp(H_B)`, and `zeta_{2 H_B} = prim_fp(2 H_B)` (valid since `2 H_B = 3 * 2^{32} | (P - 1)`) with `omega_B = zeta_{2 H_B}^2`, giving online-derived square roots `s_{k,i} = 2^k * zeta_{2 H_B}^i in F_p^*` (`s_{k,i}^2 = 4^k * omega_B^i`). Writing `R = 4^{H_B} mod P`, Appendix A verifies `R^k != 1 mod P` for all `k in {1..59}`, proving that all `60` cosets `4^k H_B` are pairwise disjoint in `QR(F_p^*)` (`N_B` distinct evaluation points) and that the `60` geometric nodes `R^0, R^1, ..., R^{59}` are pairwise distinct in `F_p^*`.
1. **Evaluation (`B_EVAL`):** At each of the `N_B` points, evaluate `L(c + s)` and `L(c - s)` (`2 * (269 + 106 + 30) = 810` ops, billing all `106` constant-literal loads per `L(W)` call alongside arithmetic and address/loop overhead; strictly conservative since all `106` literals fit in `106 + 18 = 124 <= 256` field registers), subtract, update `(2 s)^{-1}` by `1` MUL, step `s` by `zeta_{2 H_B}` (`1` MUL), multiply, and store (`822` ops/point): `B_EVAL = 822 * N_B + 10^9 = 317,742,680,558,080`.
2. **Coefficient Interpolation (`B_INTERP`, exact derived `170.32 <= 190` ops/word):** Grouping `g_c(t) = sum_{l=0}^{N_B-1} c_l t^l` modulo `H_B` gives `P_j(X) = sum_{d=0}^{59} c_{d H_B + j} X^d` satisfying `g_c(4^k omega_B^i) = sum_{j=0}^{H_B-1} (4^k)^j P_j(R^k) omega_B^{i j}`. Recovery runs in two finite, register-audited, Appendix-A-verified phases:
   - *Phase (a) — `60` inverse real `3 * 2^{31}` NTTs (`66.4057 <= 75` ops/word, `145 <= 256` field regs):* First run one in-place radix-`3` DIF layer over `q = 0..2^{31}-1` (`3` loads + `3` stores + `4` add/sub + `2` mul using `-1/2` and `(W_3^{-1} - W_3^{-2})/2` + `2` twiddle muls by `tw_q = omega_B^{-q}, tw_q^2` + `2` `tw_q` update muls + `4` ctrl = `22` ops / `3` words = `7.3333` ops/word, `10 <= 256` field regs). Second, run three length-`2^{31}` DIF `ob64` inverse NTTs with root `omega_B^{-3}` in split `(5, 5, 5, 5, 5, 6)`, batching `cnt = 60` simultaneously-live cosets inside `B_cosets` at each block offset (`<= 64` data + `63` twiddles + `18` scratch = `145 <= 256` field regs, zero extra RAM): exact `col_pass_ops` yields `59.0724` ops/word (strictly conservative because post-pass-0 sub-arrays share twiddles). Total Phase (a) = `59.0724 + 7.3333 = 66.4057 <= 75.0` ops/word (even unbatched across cosets at `cnt = 3` it is `75.9066` ops/word, leaving `75.9066 + 103.9167 = 179.8233 < 190.0`). This produces `z_{k, j} = H_B * (4^j)^k * P_j(R^k)` at slot `lane * 2^{31} + b` for `j = 3 * bitrev_{31}(b) + lane`.
   - *Phase (b) — Exact `60`-point Bostan-Schost geometric interpolation via `4` length-`128` real NTTs (`103.92 <= 115` ops/word, `198 <= 256` field regs):* Online setup in `C_SETUP` (`< 50,000` ops, `471` words = `15,072` B `<< CODE_REGS`) builds `d_k = prod_{t != k}(R^k - R^t)`, `ALPHA[k] = d_k^{-1} R^{-k(k-1)/2}`, `BETA_C[r] = 128^{-1} R^{-r(r-1)/2}`, `b_m = R^{m(m-1)/2}` (`m = 0..118`), `rev(M)(T) = prod_{k=0}^{59}(1 - R^k T)`, `B_HAT_br = DIF_{128}(b)`, `M_HAT_br = 128^{-1} DIF_{128}(rev(M))`, `W128_POW[0..63]`, and the `31`-word Gray-step table `STEP[z] = 4^{-3(2^{30-z} - sum_{t<z} 2^{30-t})}`. For each frequency `(b, lane)`, update `base_inv *= STEP[ctz(b)]` (`1` load + `1` mul per `b`, `0.01` ops/word), step `rk_pow` from `H_B^{-1}` by `inv_rj = base_inv * 4^{-lane}` across `k = 0..59` to cancel `H_B * (4^j)^k`, multiply by `ALPHA[k]`, reverse into `buf[59 - k]` (zero-pad `60..127`), compute exact power sums `S_r = sum_{k=0}^{59} w_k R^{kr}` via `DIF_{128}` -> pointwise mul with streamed `B_HAT_br` -> `DIT_{128}` (sharing `W128_POW[0..63]` via `W_{128}^{-t} = -W_{128}^{64-t}` at zero extra ops/regs; wrapped indices satisfy `59 + 118 - 128 = 49 < 59`, strictly disjoint from `[59..118]`), extract in-place `buf[r] = buf[59 + r] * BETA_C[r]` (safe since `59 + r >= r`), zero-pad `60..127`, compute `rev(P_j)(T) = rev(M)(T) * S(T) mod T^{60}` (degree `59 + 60 = 119 < 128`, zero wraparound) via `DIF_{128}` -> pointwise mul with streamed `M_HAT_br` -> `DIT_{128}`, and store natural-order coefficients `c_{(59-d) H_B + j} = buf[d]` directly into write-only `G0_O1` (while `B_cosets` is read-only; matching `TwoEndedArena` with `0` extra bytes). Executed op count in Appendix A (`10/10` bit-exact with production `R = 4^{H_B}` AND end-to-end `60`-coset recovery at `H_{toy} = 3 * 16`): `1,792 ADD + 1,792 SUB + 1,779 MUL + 436 LOAD + 60 STORE + 136 ZERO + 240 CTRL = 6,235` ops/freq = **`103.92` ops/word** (`112.38` even without `j == 0` mul skipping, strictly `<= 115.0`). Peak live field regs: `128 (buf) + 64 (W128_POW) + 6 = 198 <= 256`.
   - Combining Phases (a)+(b) yields `66.4057 + 103.9167 = 170.3224` (`170.32` ops/word; `170.33` including `+2/180` setup/loop rounding, or `179.82` / `179.83` even at `cnt = 3`), strictly below the charged **`B_INTERP = 190 * N_B + 10^9 = 73,444,940,761,600`**.
3. **Forward 1D Transform onto `O_1` (`B_FWD_O1`):** Zero-pad the `m + 1` real coefficients of `g_c(t)` in `G0_O1` to `N_full = 2^{31} * 257 = 551,903,297,536` (`N_full - N_B = 165.36e9` zero stores, `0.30 * N_full`, strictly inside `+2 * N_full`) and execute one full 1D Real-to-Hermitian forward transform (`TOP7_full` -> `Mid24` -> `Rader-257`):
   `B_FWD_O1 = RADER257_1DIR_FULL + MID24_1DIR_FULL + TOP7_FULL_FWD_O1 + 2 * N_full = 48,257,053,001,728`.
Total Stage B: `ROW_B = 439,444,674,321,408` (`0.995%` of `N_MAX`; `ROW_C = 69.982%`, `ROW_D = 29.018%`, `ROW_EFG = 0.005%`, sum `= 100.000%`).

---

## 4. Stage C: 100% Pure 1D Real-to-Hermitian `2^31 * 257` & `89/128` Van der Hoeven TFT

### 4.1 Real-to-Hermitian `1.0x` Storage and Primitive Kernel Costs
Since `N_full = 2^{31} * 257` and `2 * N_full = 2^{32} * 257 | (P^2 - 1)`:
- The roots of `O_1: X^{N_full} - 1` and `O_2: X^{N_full} + 1` factor via Chinese Remainder Theorem into `2^{31}` purely-real `F_p` factors (`X^{2^{31}} - 1` and `X^{2^{31}} + 1`, since `2^{32} | (P - 1)`) tensored with `257`-th roots of unity in `F_{p^2}` (`257 | (P + 1)`).
- For any real polynomial `f in F_p[X]`, Frobenius conjugation acts trivially on the `2^{31}`-part and maps `zeta_{257}^k -> zeta_{257}^{-k}`. Thus each `257`-vector holds `1` real component (`k = 0`) plus `128` conjugate pairs `(re_k, im_k)` (`k = 1..128`) = exactly **`257` real `F_p` words (`1.0x` storage)**!
- **Real-to-Hermitian `Rader-257` (`7,196` ops / 257-vector = `28.000` ops/word):** Using primitive root `g = 3` mod `257`, split the `256`-point cyclic convolution into `M = 128` even (`u_j = a[g^{-j}] + a[g^{-(j+128)}]`, real cyclic length-`128` NTT) and `M = 128` odd (`v_j = a[g^{-j}] - a[g^{-(j+128)}]`, real negacyclic length-`128` NTT), run sequentially in `193 <= 256` field registers. Residency invariant: within each sequential convolution, the `128`-word working buffer and `63` `W_{128}` powers stay register-resident across forward -> pointwise -> inverse with no re-staging to RAM. Formula: `6,978` (`641 + 2 * 2,944 + 449`) + `65` reloads/ctrl (`64` paired `(k, 63-k)` layer-6 negacyclic twiddle loads reusing `psi^{128-e} = -psi^{-e}` across DIF/DIT + `1` loop control op) = `7,043 <= 7,196` charged (`+153` ops/vector margin above `7,043`, `+218` above `6,978` covering ~`126` sequential twiddle reloads; under the conservative `+1` reconstruction, `6,979 + 65 = 7,044 <= 7,196` charged, leaving `+152` ops/vector margin; convolution identity and twiddle-pairing verified bit-exact in Appendix A):
  - `RADER257_1DIR_FULL  = 128 * 2^{24} * 7,196 + 1,024 = 15,453,292,332,032`.
  - `RADER257_1DIR_PRIME =  89 * 2^{24} * 7,196 + 1,024 = 10,744,867,324,928`.
- **Middle `24` Radix-2 Layers (`ob64`, `4` passes of `6` layers, explicit `cnt = 257`-stream batching):** All `128 * 257` parallel arrays batch `257` streams at a time (`64 data + 63 twiddles + 18 running/scratch = 145 <= 256` field regs); exact `4 * col_pass_ops(6, 2^18, 257)` yields overhead `8.0929 < 8.7500` ops/word (`4 * 2.1875`), so charging `64 + 64 + 576 + 12 = 716` ops/block (`11.1875` ops/word/pass) is strictly conservative:
  - `MID24_1DIR_FULL  = 128 * 257 * (4 * 2^{18} * 716 + 256) = 24,697,680,986,112`.
  - `MID24_1DIR_PRIME =  89 * 257 * (4 * 2^{18} * 716 + 256) = 17,172,606,310,656`.
- **Fused Top-7 Layers (`BLK_TOP7 = 2^{24} * 257 = 4,311,744,512` columns):**
  - *Full `128/128` (Graeffe phase):* `128` loads + `128` stores + `1,344` inv + `128` `O_1 -> O_2` twist + `1,344` fwd + `24` ctrl = `3,096` ops/col (`194 <= 256` regs):
    - `TOP7_FULL_O1_TO_O2 = 13,349,161,010,176`, `TOP7_FULL_FWD_O1 = 7,002,273,088,512`.
  - *Truncated `89/128` van der Hoeven TFT (Squaring phase):* Exact bit-exact op counts verified in Appendix A for `FTFT(128, 89)` and `Scaled-ITFT(128, 89)` (returning `128 * coeffs`, zero `INV2` muls inside butterflies; peak working buffer spans all `128` slots `0..127` with up to `127` folded-distinct `W_{256}` twiddles and **exactly `1` scratch register** using the write ordering `buf[k+h] = buf[k] - t` before `buf[k] = buf[k] + t` in the forward butterfly and `t = buf[k] - buf[k+h]; buf[k] = buf[k] + buf[k+h]; buf[k+h] = z^{-1} * t` in the inverse butterfly, giving `128 + 127 + 1 = 256 <= 256` field regs; dead `a_hi` save/restore removed): `OP_F1 = 884`, `OP_I1 = 1,294`, `OP_F2 = 972`, `OP_I2 = 1,421`:
    - `TOP7_PRIME_O1_TO_O2 = BLK_TOP7 * (89 + 89 + 1,294 + 972 + 20) + 1,024 = 10,624,138,478,592`.
    - `TOP7_PRIME_O2_TO_O1 = BLK_TOP7 * (89 + 89 + 1,421 + 884 + 20) + 1,024 = 10,792,296,514,560`.
    - `TOP7_PRIME_INV_O1   = BLK_TOP7 * (89 + 89 + 1,294 + 20) + 1,024 = 6,433,122,812,928`.
  - **Normalization folding:** The unnormalized inverse `Rader-257 -> Mid24 -> Scaled-ITFT(128, 89)` scales coefficients by `N_full = 2^{31} * 257`. On `O_1' -> O_2'`, `(N_full)^{-1} mod P` is pre-folded into the Rader-257 convolution constants `(C_hat, S_hat)` at zero extra ops. On `O_2' -> O_1'`, `(N_full)^{-1} mod P` is pre-folded into the `89` block scalars `m_s^{-1}` at zero extra ops.
- **Total 1D Extensions (`+ 2 * N` outer loop margin):**
  - `EXT_FULL_O1_TO_O2  = 94,754,914,241,536`.
  - `EXT_PRIME_O1_TO_O2 = 67,226,576,272,896`.
  - `EXT_PRIME_O2_TO_O1 = 67,394,734,308,864`.

### 4.2 Phase C1: `31` Full Untruncated 1D Graeffe Steps (`C_GRAEFFE = 3,177,160,964,619,520`)
Because only one polynomial `g^{(k)}` is live during Graeffe, both `O_1` and `O_2` fit untruncated in `2 * 32 * N_full = 35,321,811,042,304` B (`13.80` TB below `POOL_CAP`). One initial `EXT_FULL_O1_TO_O2` populates `g^{(0)}` on `O_2`. In each of `31` steps (`k = 0..30`), bit-reversed adjacent pairs `(2j, 2j+1)` correspond to `(x, -x)` on `O_1` and `(y, -y)` on `O_2`, and their squares map contiguously to slots `0..N_full/2 - 1` and `N_full/2..N_full - 1` of `O_1` (`12 * N_full` honest `F_{p^2}` pointwise + mem ops per step; verified bit-exact in Appendix A). Steps `0..29` each run one `EXT_FULL_O1_TO_O2` (`1 + 30 = 31` total). After step `30`, `G(Y) = g^{(31)}(Y)` sits on `O_1`; taking its first `89` blocks gives `G` on `O_1'` at zero ops, and one `89/128` inverse transform yields `G` in coefficient form:
`C_GRAEFFE = 31 * (12 * N_full + EXT_FULL_O1_TO_O2) + (RADER257_1DIR_PRIME + MID24_1DIR_PRIME + TOP7_PRIME_INV_O1) + 10^11 = 3,177,160,964,619,520`.

### 4.3 Phase C2: Step-1-First C2N Initialization (`C_STEP1_C2N = 446,302,687,793,131`)
With `v = 2^{37}`, we absorb bit `222` (`1`) plus `37` leading zero bits of `Q_odd`, leaving `185` bits (`140` zeros, `45` ones). Let `O_1'` be the first `89` depth-7 blocks of `O_1` (`B = 2^{24} * 257`, `c_r = W_{128}^{bitrev_7(r)} in F_p`), with vanishing polynomial
`M_1(Y) = prod_{r=0}^{88} (Y^B - c_r) = sum_{j=0}^{89} mu_j Y^{j B} in F_p[Y]`,
which is monic of degree `N' = 89 B` and has only `90` nonzero terms (`7,921` ops to compute). We compute `R_0(Y) = Y^v M_1(Y) mod G(Y)` as follows:
1. Let `ell = v + N' - m + 1 = 139,714,488,479`. Compute `H(Z) = rev(G)(Z)^{-1} mod Z^{ell}` via unchunked 1D Rader-257 Newton iteration (`N_NEWTON_BUF = 257 * 2^{30} = 275,951,648,768`, strictly holding `ell + ceil(ell/2) = 209,571,732,719` with `66.38e9` headroom; arena peak `46,691,465,892,832` B = `46.69 TB < 49.12 TB = POOL_CAP`, `2.43 TB` headroom; exact Newton sum `254,986,988,953,839` ops computed in Appendix A).
2. Because `rev_{v+N'}(Y^v M_1(Y)) = sum_{j=0}^{89} mu_{89-j} Z^{j B}` has only `33` terms with `j B < ell`, `rev(q_0)(Z) = H(Z) * rev(Y^v M_1)(Z) mod Z^{ell}` takes only `33` shifted scalar-adds (`<= 20 * 10^{12}` ops, zero FFT!).
3. Forward-transform `q_0` onto `O_1'`, compute `R_0(x) = -q_0(x) G(x)` on `O_1'` (exact because `M_1(x) = 0` on `O_1'`), extend `G` to `O_2'`, batch-invert `G` in-place on `O_1'` to `G_inv_O1` (`10 * N'`), and extend `R_0` to `O_2'`.
Explicit first-principles total: `C_STEP1_C2N = newton_ops + 33 * 4 * ell + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N' + 2 * 10^{12} = 446,302,687,793,131` ops.

### 4.4 Phase C3: `185` In-Place Montgomery Squarings with Block-Constant Real `m_s^{-1}` (`C_LOOP = 27,138,339,879,951,360`)
On block `s in {0..88}` of `O_2'`, every root `y` satisfies `y^B = d_s = W_{256}^{2 bitrev_7(s) + 1} in F_p`, so `M_1(y) = prod_{r=0}^{88} (d_s - c_r) in F_p^*` is a **purely-real block constant**! Precomputing the `89` scaled scalars `m_s^{-1} = (N_full * prod_{r=0}^{88} (d_s - c_r))^{-1} in F_p^*` takes `7,921` ops and `2,848` B.

Each squaring step maintains the exact `4`-buffer in-place cycle `[G_inv_O1, R_O1 | G_O2, R_O2]` (`4 * B_N1 = 49,119,393,480,704` B):
1. **On `O_1'`:** Overwrite `R_O1` in-place with `q_O1[x] = x^b * R_O1[x]^2 * G_inv_O1[x]` (`b in {0, 1}`). Honest `F_{p^2}` per-real-word cost (`1` real + `128` conjugate pairs per `257`-vector):
   - Bit-0 `O_1'`: load `R_O1` (`1.0`) + `F_{p^2}` square (`3.0`) + load `G_inv_O1` (`1.0`) + `F_{p^2}` mul (`3.5`) + store `q_O1` (`1.0`) + ctrl (`1.5`) = `11.0` ops/word.
   - Bit-0 `O_2'`: load `R_O2` (`1.0`) + `F_{p^2}` square (`3.0`) + load `q_O2` (`1.0`) + load `G_O2` (`1.0`) + `F_{p^2}` mul (`3.5`) + sub (`1.0`) + real scalar `m_s^{-1}` (`1.0`, register-held, `0` array loads) + store `R_O2` (`1.0`) + copy to `R_O1` (`2.0`) + ctrl (`1.5`) = `16.0` ops/word; total bit-0 pointwise `= 27.0 <= 30.0` ops/word.
   - Bit-1 (`b = 1`): factor each root `x = w_j * zeta_{257}^k` where `w_j in F_p` is updated once per `257`-vector (`< 0.01` ops/word) and `zeta_{257}^k` sits in a `257`-word table; multiplying `R^2` by `x` on `O_1'` and `y` on `O_2'` adds `3.5` (`F_{p^2}` mul) + `0.5` (table/scale) = `+4.0` ops/word on each domain (`15.0 + 20.0 = 35.0 <= 36.0` ops/word total).
2. **In-place `EXT_PRIME_O1_TO_O2`:** Transforms `q_O1 -> q_O2` in-place inside the `R_O1` slot.
3. **On `O_2'`:** Overwrites `R_O2` in-place with `R_new_O2[y] = ((y^b R_O2[y]^2 - q_O2[y] G_O2[y]) * m_s^{-1})`, then copies `R_new_O2` into the now-dead `q_O2` slot.
4. **In-place `EXT_PRIME_O2_TO_O1`:** Transforms the copy `R_new_O2 -> R_new_O1` in-place.

Thus:
- `SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N' = 146,133,668,428,800`.
- `SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 36 * N' = 148,436,139,998,208`.
- `C_LOOP = 140 * SQ_B0 + 45 * SQ_B1 = 27,138,339,879,951,360`.

### 4.5 Phase C4: Montgomery Exit & Online Setup (`C_EXIT = 143,602,674,401,280`, `C_SETUP = 100,000,000,000`)
After `185` steps, `R_{185}(Y) == Y^{Q_odd} M_1(Y) mod G(Y)`. One exit reduction `q_exit = R_{185} G^{-1}` on `O_1'`, one `EXT_PRIME_O1_TO_O2`, and `A(y) = (R_{185}(y) - q_exit(y) G(y)) m_s^{-1}` on `O_2'` recovers `A(Y) = Y^{Q_odd} mod G(Y)` of degree `< m`; two `89/128` inverse transforms recover the real coefficients of `A(Y) - 1` and `G(Y)`:
`C_EXIT = EXT_PRIME_O1_TO_O2 + 20 * N' + 2 * (RADER257_1DIR_PRIME + MID24_1DIR_PRIME + TOP7_PRIME_INV_O1) = 143,602,674,401,280`.
Online materialization of ALL runtime tables is explicitly charged inside `C_SETUP = 10^{11}` ops (`preprocessing_log2 = 20` covers ONLY tiny scalar constants: `P, BETA, INV5, W_{2^{32}}, W_{257}, g=3, W_3`, `113` `L(W)`/recovery literals, `33,898` ops `<< 252,000`): (i) `89` block scalars `m_s^{-1}` (`7,921` ops, `2,848` B); (ii) Rader-`257` convolution kernel `(C_hat, S_hat)` (`< 10^4` ops, `16,448` B); (iii) the `32` primitive roots `W_{2^1}..W_{2^{32}}` (`32` squarings, `1,024` B); (iv) Stage B `Bostan-Schost` and coset tables (`ALPHA[60], BETA_C[60], B_HAT_br[128], M_HAT_br[128], W128_POW[64], STEP[31]`: `471` words = `15,072` B, `< 50,000` ops, plus `omega_B, zeta_{2 H_B}, R = 4^{H_B}`). **Zero giant twiddle table is stored in RAM:** in every `k`-layer DIF `ob64` pass (`k <= 6`), maintaining `k` running scalars `tw[l] = W^{2^l b}` (`l = 0..k-1`, stepped by `k` MULs across offsets `b`) plus inner `w_k_step[l]` (`<= 2^k - 1` MULs per block) uses `k + (2^k - 1) + 15 <= 2*(2^k - 1) + 15 = OB_CONST[k]` ops per block (since `k <= 2^k - 1` for all `k >= 1`) and `<= 64 + 63 + 18 = 145 <= 256` field registers (verified bit-exact over Pallas in Appendix A). Total online setup work is `< 10^6 << 10^{11} = C_SETUP` ops (`> 100,000x` headroom).
Total Stage C: `ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP = 30,905,506,206,765,291`.

---

## 5. Stage D: 100% Pure 1D 3-Row `(X^M-1, X^M+1, X^M-i)` Half-GCD (`ROW_D = 12,814,740,451,980,224`)

### 5.1 3-Row 1D Real-to-Hermitian CRT and Zero-Wraparound Identity
Let `i = W_4 in F_p` (`i^2 = -1 mod P`). For any `M` with `4 M | (P^2 - 1)` of the form `M = 2^a` (`a <= 30`) or `M = 257 * 2^a` (`a <= 30`), since `gcd(257, 2^{a+2}) = 1` and `2^{a+2} | (P - 1)`, there exist **purely-real shifts** `r_{-1}, r_i in F_p` satisfying `r_{-1}^M = -1` and `r_i^M = i`. At the sole exception `j = 33` (`M_{33} = 2^{31}`, `a = 31`, where no real `r_i` exists since `2^{33}` does not divide `P - 1`), `Y_0 = W_{2^{32}} in F_p` satisfies `Y_0^{2^{30}} = i` and `Y_0 / 5 = c^2` is QR in `F_p`, so `alpha_k = (c * W_{2^{31}}^k) * u` is purely imaginary in `F_{p^2}` and decomposes cleanly into two real length-`2^{30}` NTTs plus real twist, conservatively overcharged at `+4` ops/word via `4*[j == 33]`. Because `X^M - 1`, `X^M + 1`, and `X^M - i` all have coefficients in `F_p`, their root sets are Frobenius-closed (`1.0x` real-to-Hermitian storage), and exact `3`-row CRT reconstructs any polynomial of degree `< 3 M` from its residues `(r_0, r_1, r_2)` in `7` real `F_p` ops/coeff:
`s = (r_0 + r_1)/2`, `c_1 = (r_0 - r_1)/2`, `d = r_2 - i c_1`, `c_0 = (s + d)/2`, `c_2 = (s - d)/2`.

Inside `node(j)` (`j = 8..37`) targeting degree drop `k_j = 2^{j-1} - 2` on input degree `n_j <= 2^j - 4`:
- Row size: `M_j = 2^{j-2}` for `j = 8..32` (purely real `F_p`), `M_{33} = 2^{31}` (`2^{33}` Hermitian), and `M_j = 257 * 2^{j-10}` for `j = 34..37` (`1.0039x` tight above `2^{j-2}`).
- **Zero-wraparound Row 1 identity:** Writing `a = a_bot + X^{s_1} a_top` with `deg(a_bot) < 2 M_j` and Child 1 returning `(R_1, r_{0,top}, r_{1,top})` with `deg(R_1) < M_j`,
  `R_1 [a, b]^T = R_1 [a_bot, b_bot]^T + X^{s_1} [r_{0,top}, r_{1,top}]^T`,
  where `deg(R_1 * a_bot) < 3 M_j` strictly -- zero wraparound ever (verified on a complete recursive Half-GCD in Appendix A)!
- **Zero-wraparound Row 2 identity:** `deg(R_2 * R_1) <= k_j < 2 M_j`, computed on `2` rows `(X^{M_j} - 1, X^{M_j} + 1)`.
- **Exact 1D child reuse & `j >= 34` memory discipline:** Whenever `2 M_{j-1} = M_j` (`j != 34`), the child's `2` rows `(X^{M_j/2} - 1, X^{M_j/2} + 1)` are identically Row 0 (`X^{M_j} - 1`) of the parent (`0` ops!). For `j < 34`, `M_{1,\text{row0}}` and `M_{1,\text{row1}}` are retained across Child 2 (`0` transforms of `M_1` in Row 2, `4` transforms of `M_2`). For `j >= 34`, to keep the `TwoEndedArena` peak `1.40` TB below `POOL_CAP`, `M_{1,\text{row0}}` is freed before Child 2, `M_{1,\text{row1}}` is streamed, and both `M_1` and `M_2` are freshly transformed in Row 2 (`4 cM + 4 cM_tw` each, explicitly charged in the op count!).

### 5.2 Exact Level-by-Level and Outer-Loop Costs
Per single-row transform of length `M` (`ob64` passes `k <= 6` + `Rader-257` + `+2.0` scale/margin, plus `+M` explicit real-twist MUL on `X^M + 1` and `X^M - i`), using explicit `col_pass_ops` DP minimum `honest_ob64(a_real, cnt)` over `k in {1..6}` with the uniform conservative setup table `OB_CONST[k] = 2 * (2^k - 1) + 15` (`{6: 141, 5: 77, 4: 45, 3: 29, 2: 21, 1: 17}`) and `OB_PER_POS[k] = 2 * 2^k + 3 * k * 2^{k-1}` (note `k=1` is `7`), rather than bare `2.1875` (with legal batch width `cnt = 2` for pure power-of-2 levels `j = 8..33`, measured via the instrumented recursive `hgcd3` tree in Appendix A and `experiments/exp_r11_probe.py` on `t_idx == 0` at toy degrees `60` and `124` -- zero cross-sibling batching, zero single-vector fallback -- and intrinsic `cnt = 257` for `j = 34..37` since each length-`257 * 2^{j-10}` row holds `257` parallel slices):
`c_1d_row(M) = ceil(M * (max(1.5 * a_real + 2.1875 * ceil(a_real/6), honest_ob64(a_real, cnt)) + 4*[j==33] + 28*[257|M] + 2.0))`.

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` (`Q @ R1`) | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`):* Replacing `cnt = 2` with `cnt = 1` across `j = 8..33` raises `ROW_D` from `12,814,740,451,980,224` to `14,148,362,541,740,608` (`+1,333,622,089,760,384` ops, `+0.04292 b` over `t_raw = 46.4895172` -> `t_cnt1 = 46.5324396`, exceeding the claimed `time_log2 = 46.49048` and `norm = 71.97488`; note honestly that `cnt1_raw_norm = 72.01581` and `cnt1_mgn_norm = 72.01781` both remain below live `72.06811` at `r = 11`). Because the instrumented `hgcd3` run measures dataflow simultaneity at toy degrees (`60` and `124`) rather than executed full-scale `j = 8..37` scheduling or memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic.

With base `node_D[7] = 196,608`, the top recursive node costs are:
- `node_D[31] = 23,925,294,136,288`
- `node_D[32] = 50,425,161,252,832`
- `node_D[33] = 106,921,830,286,304`
- `node_D[34] = 230,572,155,537,344`
- `node_D[35] = 493,422,038,880,128`
- `node_D[36] = 1,052,537,833,922,304`
- `node_D[37] = 2,238,739,781,271,040`

The outer loop caps at `j_max = 37` (`k_j = 2^{j-1} - 2`), applying the returned matrix `M` to the low `L_lo = deg - 2 k_j` coefficients in chunks of `k_j` via `4` rows `(X^{M_j} - 1, X^{M_j} + 1, X^{M_j} - i, X^{M_j} + i)` processed row-by-row, plus `+64 * m` cleanup:
`ROW_D = 12,814,740,451,980,224`.

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 2,100,001,000,894`)
- **Stage E (`ROW_E = 10^{11}`):** Finite Cantor-Zassenhaus root extraction on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= d = deg(h) <= Z = 64`; if `d == 1`, return `-h_0 / h_1` directly in `0` trials). Maintain a LIFO worklist initialized with `[h]`. While non-empty and trials `< T_max = 512`, pop `f` of degree `d' >= 2`, draw uniform `a in [0, P)` (rejection-capped at `64` masked `255`-bit draws, failure `< 2^{-64}` per trial), compute `q(Y) = (Y + a)^{(P-1)/2} - 1 mod f(Y)` (`254` squarings + `<= 254` multiplies mod `f`, `<= 5*(d')^2 <= 20,480` ops each -> `<= 10,403,840` ops), and compute `u = gcd(f, q)` (`<= 10^6` ops); if `1 <= deg(u) < d'`, push `u` and `f/u` (exact synthetic division), else re-push `f`. Worst-case ops across `512` trials: `<= 512 * 1.2e7 = 6.144e9 << 10^{11} = ROW_E` (`> 16x` headroom); scratch `< 32,768` B (`<< CODE_REGS`). Each trial splits with probability `>= (P - 1)/(2P) > 0.4999999` independently (for any two distinct roots `r_1 != r_2`, `sum_u chi(u(u+r_2-r_1)) = -1` gives `(P-1)/2` values of `a` with `chi(r_1+a) != chi(r_2+a)` in `{+1,-1}`). Thus `eps_CZ <= Pr[Binomial(512, (P-1)/(2P)) < 63] < 2^{-240}` (exact integer assertion in Appendix A) and `eps_coin_E <= 512 * 2^{-64} = 2^{-55}`.
- **Stage F (`ROW_F = 2 * 10^{12}`):** Given a root `y in F_p^*` of `h(Y)` (`y^{Q_odd} = 1`), compute `s_0 = y^{(2^{32})^{-1} mod Q_odd} in F_p^*` (`<= 512` ops). Every `2^{32}`-th root of `y` in `F_p^*` has the form `s_j = s_0 xi^j` (`xi` a primitive `2^{32}`-th root of unity in `F_p^*`). Since `s` and `-s = s xi^{2^{31}}` define the same unordered pair `{c + s, c - s}`, scanning `j = 0, 1, ..., 2^{31} - 1` (updating `s <- s * xi` in `1` MUL and checking `L(c + s) == L(c - s)` billing all `106` constant-literal loads per call in `2 * (269 + 106 + 30) = 810 <= 900` ops/lift; strictly conservative since all `106` literals fit in `124 <= 256` field registers) costs `2^{31} * 810 = 1,739,461,754,880 <= 2^{31} * 900 = 1,932,735,283,200 < 2,000,000,000,000 = ROW_F`.
- **Stage G (`ROW_G = 1,000,894`):** Recover canonical 64-byte inputs `(nk_1, rho_1), (nk_2, rho_2)` via two `5^{-1}` exponentiations, verify `digest(m_1, 11) == digest(m_2, 11)` (`2 * 447 = 894` ops), plus the `1,000,000` offline literal derivation charge.

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap (ensures `N_max` and `FOOTPRINT` hold unconditionally):** Every Stage D Euclidean step checks `deg(q) <= 1` (single integer comparison, absorbed in `+20 * M`) and every Stage E entry checks `deg(h) <= 64`. If any check fails, the procedure aborts cleanly and returns `ABORT` without exceeding `N_max` or `FOOTPRINT`; these aborted events are subtracted inside `delta_norm = 0.001` below.

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r11-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t) = (f_D(c + sqrt(t)) - f_D(c - sqrt(t))) / (2 sqrt(t))` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `1 - e^{-1/2} - 0.00037 = 0.393099340287...`).
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree `m >= 10` over `F_p` (`p >> m`), the number of roots in `F_p` converges to `Poisson(1)`, and independently each root is a nonzero quadratic residue with probability `(p - 1)/(2p) ~ 1/2`, giving `k(c) ~ Poisson(1/2)` with `Pr[k(c) >= 1] = 1 - e^{-1/2} = 0.3934693...` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 11` polynomial on bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:**
  1. Organizer-executed `experiments/exp_r11_probe.py` (`r11-symmetric-pair-lowbyte-probe`) verifies the bypass line and `269`-arith + `106`-load `L(W)` against the pinned Orchard constants digest (canonical `(P, MDS, RC_19)` SHA-256 `7cbec6b1...a84f1` matching `pareto/orchard-pallas-constants.json`; deterministic parity smoke test only; provides **no** statistical estimate of `H-ONE`, and the `39.41%` random 8-bit expectation is unrelated coincidence).
  2. **Organizer-executed, replay-bound** calibration inside `experiments/exp_r11_probe.py` (`t_idx < 64`, observations `deg16_qr_hit`, `deg16_qr_count`) evaluates `64` organizer-seeded random monic degree-`16` Pallas polynomials via `gcd(f, X^{(P-1)/2} - 1)` (on local synthetic test seed `sha256("hashsmash-public-seed-v1|i")`, varies by organizer seed: `22/64` hits = `0.3438`, `mean_qr = 0.3750`, histogram `{0: 42, 1: 20, 2: 2}`, `SE_Poisson = 0.0884`, `SE_sample = 0.0686`, `-1.41 sigma` under `SE_Poisson`; offline `random.Random(2026122911)` context only: `48/120` hits = `0.4000 +- 0.0447`, mean `0.483` QR roots vs theoretical `0.3935` and `0.500`).
- **Extrapolation, sensitivity, and limitations:** `H-ONE` is unproved for the deterministic Orchard round-`11` polynomial of degree `5^{17}`; small-degree and 8-bit checks cannot rule out algebraic bias at degree `5^{17}`. Sensitivity: `1 - e^{-lambda}` drops below `0.39` once `lambda < 0.4943` (`1.14%` deficit); restoring `p_succ >= 0.39` requires `K = 2` centres (`+1.0` bit in `time_log2`, zero memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E budget overflow with probability at most `delta_norm = 0.001` (aborted deterministically as above; toy `ABORT` paths exercised in Appendix A).
- **Mathematical rationale & scope:** For independent uniform monic degree-`m` polynomials over `F_p`, a single Euclidean step has quotient degree `>= 2` with probability `1/p`, so the union bound gives `<= m / p < 2^{-215} << 0.001`. Scope: Stage D Half-GCD on `(G, Y^{Q_odd} - 1 mod G)` at `r = 11`.
- **Empirical evidence:** **Organizer-executed, replay-bound** calibration inside `experiments/exp_r11_probe.py` (`t_idx < 32`, observations `deg64_abn_steps`, `deg64_euclid_steps`) runs `32` organizer-seeded random monic degree-`(64, 63)` Pallas Euclidean pairs (`0 / 2,048` abnormal quotients on local synthetic test seed `sha256("hashsmash-public-seed-v1|i")`, varies by organizer seed; offline `random.Random(2026122911)` context only: `0 / 4,096` abnormal quotients across `64` pairs).
- **Extrapolation, sensitivity, and limitations:** `H-NORMAL` is unproved for the deterministic pair `(G, Y^{Q_odd} - 1 mod G)` at degree `5^{17}`. Sensitivity: if `delta_norm` exceeded `0.0030`, the `0.00199` margin (truncated from `0.00199999999999997...`) above `0.39` would be exhausted, requiring a small fallback budget (`< +0.02` bits).

**Unconditional algebraic error bounds (no `eps_iso` needed):**
1. *Root-collapsing immunity:* Even if two distinct roots `t_1, t_2` of `g_c(t)` share the same `2^{31}`-th power `y = t_1^{2^{31}} = t_2^{2^{31}}`, the polynomial `Y^{Q_odd} - 1` is **squarefree** over `F_p`, so `y` remains a simple root of `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)`, Stage E still recovers `y`, and Stage F's full scan `j = 0..2^{31}-1` still finds `s_j != 0` with `L(c + s_j) = L(c - s_j)`.
2. *Inversion non-vanishing (`delta_inv`):* Because expanding `(c+s)^D - (c-s)^D` with odd `D = 5^{17}` (`gcd(D, P) = 1`, `a_D != 0 mod P`) and dividing by `2s` gives `g_c(t)` exact `c`-leading term `D * a_D * c^{2m}` (independent of `t = s^2`), by induction over `31` Graeffe steps `g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)`, for **every** fixed `x in O_1'` the value `G(x) = prod_{j=0}^{2^{31}-1} g_c(zeta_j)` is unconditionally a nonzero polynomial in `c` of degree `2^{32} m` with exact leading term `(-1)^{31 m} (D a_D)^{2^{31}} c^{2^{32} m} != 0 mod P` (independent of `x`; for monicized `g_c`, `a_D` cancels leaving `(-1)^{31 m} D^{2^{31}} c^{2^{32} m} != 0`). By Schwartz-Zippel over `F_p` and a union bound over `N'` points of `O_1'` plus `g_c(0)`:
   `delta_inv <= (N' * 2^{32} * m + 2 m) / P < 2^{-145}` (exact `log2 = -145.04586`).
3. *Coin-rejection bound (`eps_coin`):* `64` independent `255`-bit draws (`P / 2^{255} > 1/2`) fail with probability `eps_coin = (1 - P / 2^{255})^{64} < 2^{-64}`.

Combining (`eps_CZ < 2^{-240}`, `eps_coin_E <= 2^{-55}` from Stage E, `delta_inv < 2^{-145}`, `eps_coin_A < 2^{-64}`, outward-rounded threshold `q = 0.3930 < 1 - e^{-1/2} - 0.00037 = 0.393099340287...`): `p_succ >= 0.3930 - 0.001 - 2^{-55} - 2^{-64} - 2^{-145} - 2^{-240} = 0.391999999999999972... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 49,188,115,054,592` B)
A `16,338`-event physically pure LIFO `TwoEndedArena` simulation (Appendix A) verifies every allocation across Stages B, C, and D:
- `POOL_CAP = 4 * 32 * N' = 49,119,393,480,704` B (attained at Stage C squaring 4-buffer peak `ev#20`).
- Stage C Graeffe peak: `2 * 32 * N_full = 35,321,811,042,304` B (`13.80` TB below `POOL_CAP`).
- Stage D pool peak (`j = 28..37` + outer chunked `apply_inv`): `47,717,086,658,560` B (`1.40` TB strictly below `POOL_CAP`), terminating with `lo_bytes == 0, hi_bytes == 0`.
- `SLAB_D = 2^{36} = 68,719,476,736` B strictly bounds every non-pool allocation (`SLAB_PEAK_J27 = 44,023,386,112` B = `64.06%` of `SLAB_D`): all `j <= 27` recursion subtrees (`sum_{j=8}^{27} 14*32*M_j + 11*32*M_27 = 41,875,902,464` B) plus `2` GiB (`2,147,483,648` B) reserved for Stage C/D scratch, Rader-`257` tables (`16,448` B), and the `32` primitive roots (`1,024` B; zero giant twiddle table needed thanks to the online `k`-scalar DIF recurrence in Section 4.5).
- `CODE_REGS = 2^{21} = 2,097,152` B covers program code, `387`-word register file (`12,384` B), the `89` block scalars (`2,848` B), the `471`-word Stage B `Bostan-Schost`/coset tables (`15,072` B), and the `106` `L(W)` field literals (`3,392` B; `33,696` B total `<< 2,097,152` B).
- `FOOTPRINT = 49,119,393,480,704 + 68,719,476,736 + 2,097,152 = 49,188,115,054,592` B (raw `45.483375003... < 45.48440` claimed, `+0.00102 b` margin).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r11_probe.py`)

`experiments/exp_r11_probe.py` (`r11-symmetric-pair-lowbyte-probe`) is a standalone deterministic pure-stdlib Python 3.12 probe (`25,607` B `<= 65,536` B cap, `8 <= 16` numeric observations, `5.85s / 5.79s <= 10s` on 256 trials, byte-identical across `PYTHONHASHSEED=0` and `1`) that verifies its hardcoded `(P, MDS, RC)` tables against the pinned `halo2_poseidon 0.2.0` SHA-256 digest (`7cbec6b1cc696401d46363ffdb6c539a467c76d0dbdb4d91cce68ffe7e6a84f1`), cross-checks the `269`-arith + `106`-load scaled sparse line program `L(W)` against the full `19`-round reference Orchard permutation on every trial, scans up to `128` symmetric pairs `(c + s_k, c - s_k)` per organizer-seeded centre `c` for 8-bit low-byte digest agreement (`104/256` hits on local synthetic test seed `sha256("hashsmash-public-seed-v1|i")`, varies by organizer seed; all `104/104` verified vs `verifier/poseidon.py:digest(..., 11)`, `0` full collisions), runs replay-bound small-degree Pallas `F_p` calibrations (`t_idx < 64`: random monic degree-`16` QR-root count via `gcd(f, X^{(P-1)/2} - 1)`; `t_idx < 32`: random monic degree-`(64, 63)` Euclidean quotient-degree normality check), and executes on `t_idx == 0` an instrumented recursive 3-row `hgcd3` batch-width measurement on toy `deg-60` and `deg-124` trees (`hgcd_min_bw = 2`, `0` on `t_idx > 0`; verifies exact `gcd` recovery, `>= 2` distinct `(n_in, Mr)` tree shapes, and all `5` Stage D batch groups `>= 2`). The 8-bit low-byte probe verifies line-program correctness and symmetric-pair parity only and does not establish `H-ONE` or `H-NORMAL` at full 255-bit width (nor is any random 8-bit collision rate cited as evidence for `H-ONE`). The small-degree calibrations (`deg16_qr_hit`, `deg16_qr_count`, `deg64_abn_steps`, `deg64_euclid_steps`) execute deterministically inside the organizer sandbox as finite-width context for `H-ONE` and `H-NORMAL` (extrapolated to degree `m = (5^{17} - 1)/2`), and `hgcd_min_bw` measures toy-degree dataflow simultaneity for `H-BATCH-2` (full-scale `j = 8..37` Stage D scheduling and memory co-residency remain unexecuted).

---

## Appendix A: Standalone Verification Script (Bit-Exact Kernels, `TwoEndedArena`, and Ledger)

The following archival Python 3.12 reference script documents the exact rational ledger, arena simulation, and Pallas kernel checks (included for static inspection): (1) `200/200` bit-exact parity of the `269`-arith + `106`-load `r = 11` line program `L(W)`, nonzero `a_D`, and `OpMeter` literal-derivation count (`33,898 << 252,000 << 1,000,000`) with exact equality asserted for all `113` derived literals, (2) concrete QR coset distinctness (`R = 4^{H_B}`), `3 * 2^{31}` `ob64` + radix-`3` inverse NTT (`66.4057 <= 75` ops/word at `cnt = 60`), `10/10` bit-exact `60`-point Bostan-Schost geometric interpolation (`6,235` ops/freq = `103.92 <= 115` ops/word, `198 <= 256` regs), and end-to-end `60`-coset Stage B recovery, (3) bit-exact `Scaled-ITFT(128, 89)` op counts, `128 + 127 + 1 = 256 <= 256` register-budget check (peak index `127`, dead `a_hi` save/restore removed, 1-scratch write ordering `buf[k+h] = buf[k] - t` before `buf[k] = buf[k] + t`), full 1D Graeffe step, and `89/128` TFT Montgomery squaring with `89` block-constant real `m_s^{-1}`, (4) bit-exact Real-to-Hermitian `Rader-257` (formula `6,978 + 65 reloads/ctrl = 7,043 <= 7,196` charged; conservative note `6,979 + 65 = 7,044 <= 7,196`, `193` resident regs) + `3`-row `(X^M-1, X^M+1, X^M-i)` CRT + instrumented recursive `hgcd3` batch-width measurements on toy `deg-60` and `deg-124` trees (full-scale `j = 8..37` remains unexecuted) + toy checked `ABORT` assertions (`deg(q) > 1` and `deg(h) > 64`), and (5) the `16,338`-event LIFO `TwoEndedArena` walk plus 80-digit `Decimal` `log2` checks asserting `ROW_B/C/D/EFG`, `ROW_D_CNT1`, `N_MAX`, `FOOTPRINT`, and every top node `node_D[31..37]`.

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import math, random, sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from verifier.poseidon import P, parameters, digest

CONSTS, MDS = parameters()
INV5 = pow(5, -1, P - 1)
R = 11
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
BETA = 5

assert C_NORM == 447 and D_DEG == 762_939_453_125 and M_DEG == 381_469_726_562
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and pow(w, n // 2, P) == P - 1:
            return w
    raise RuntimeError()

# --- 1. 269-arith + 106-load Scaled Sparse Line Program L(W) (200/200 bit-exact + nonzero a_D) ---
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P
    iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]

c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]
B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P
inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P
d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

# Leading coefficient a_D check (propagate homogeneous top degree through rounds 2..63):
hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    if idx < 4 or idx >= 60:
        hom = [pow(x, 5, P) for x in hom]
    else:
        hom = [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0, "Leading coeff a_D vanished!"

def message_from_W(W):
    tau = pow(W % P, INV5, P)
    u = (U0 + du * tau) % P
    v = (V0 + dv * tau) % P
    nk = (pow(u, INV5, P) - c0[0]) % P
    rho = (pow(v, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0])
    carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]
sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
    w0 = (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P
    w1 = (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P
    sparse_rounds[k] = (m00, w0, w1, v0, v1)
    M_hat_3 = [[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]]
    M_curr = mat_mul(M_hat_3, MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R):
    s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]
    s0_k5 = pow(s0_k, 5, P)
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

def eval_L_r11(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1]*v[1] + M[i][2]*v[2]) % P for i in range(3)]
    lds += 3
    s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0]*s[0] + M_entry_p[i][1]*s[1] + M_entry_p[i][2]*s[2]) % P for i in range(3)]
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

rng = random.Random(11002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r11(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (105, 164, 106)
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
assert len(_L_lits) == L_CONST_LOADS == 106 and len(set(_L_lits)) == 98
assert all(x not in (0, 1) for x in _L_lits)

# --- 1b. Exact OpMeter for deriving all 113 L(W) + recovery literals (F-PREPROCESS-DERIVATION) ---
INV_MUL_OPS = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
assert (P - 2).bit_length() == 255 and (P - 2).bit_count() == 77 and INV_MUL_OPS == 330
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
PREPROC_FIELD_OPS = opm.add + opm.mul + opm.inv_muls
PREPROC_TOTAL_OPS = PREPROC_FIELD_OPS + 57 + 9 + 113 + 20 + 1000 + 5000
assert (opm.add, opm.mul, opm.inv, opm.inv_muls) == (359, 940, 80, 26400)
assert PREPROC_FIELD_OPS == 27699 and PREPROC_TOTAL_OPS == 33898 < 252_000 < 1_000_000
assert (_U0, _V0, _du, _dv, _r2_sh, _M2p, _rc3p, _Mep, _sp_sc) == (U0, V0, du, dv, r2_shift, M_2_p, rc_3_p, M_entry_p, scaled_partial)
assert (_rc60_sc, _M60p, _rc61p, _M61p, _rc62p, _M62p, _rc63p, _M63s[0][0], _r63w1, _r63w2) == (rc_60_sc, M_60_p, rc_61_p, M_61_p, rc_62_p, M_62_p, rc_63_p, OUT_SCALE, r63_w1, r63_w2)
assert 3 + 6 + 3 + 9 + 3 + 10 * 5 + 3 * 9 + 3 + 2 == 106  # literals in eval_L_r11 (+ 7 recovery/scale = 113)

# --- 2. Scaled-ITFT(128, 89), Full 1D Graeffe, and 89/128 Block-Constant Montgomery Squaring ---
W256 = prim_fp(256)
W128 = (W256 * W256) % P

def ftft_128(coeffs, n_out, e0=0, stats=None):
    buf = list(coeffs) + [0] * (128 - len(coeffs))
    ops = 0
    def rec(off, size, n_in, n_o, e):
        nonlocal ops
        if n_o == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); need_bot = (n_o > h)
        if stats is not None and e % 128 != 0: stats["tw"].add(e % 128)
        for k in range(h):
            if stats is not None: stats["max_idx"] = max(stats["max_idx"], off + k, off + h + k)
            if k + h < n_in:
                t = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P  # 1 scratch reg
                if need_bot:
                    buf[off + h + k] = (buf[off + k] - t) % P  # write buf[k+h] before buf[k]
                    buf[off + k] = (buf[off + k] + t) % P
                    ops += (2 if z == 1 else 3)
                else:
                    buf[off + k] = (buf[off + k] + t) % P; ops += (1 if z == 1 else 2)
            elif k < n_in and need_bot:
                buf[off + h + k] = buf[off + k]; ops += 1
        if h > 1:
            rec(off, h, min(h, n_in), min(h, n_o), e // 2)
            rec(off + h, h, min(h, n_in), max(0, n_o - h), (e + 128) // 2)
    rec(0, 128, len(coeffs), n_out, e0)
    return buf[:n_out], ops

def itft_128_scaled(vals, n_in, e0=0, stats=None):
    buf = list(vals) + [0] * (128 - n_in)
    ops = 0
    def ftft_sub(c_in, size, n_o, e_sub):
        b = list(c_in); op = 0
        def r2(off, sz, no, e):
            nonlocal op
            if no == 0 or sz == 1: return
            h = sz >> 1; z = pow(W256, e, P)
            if stats is not None and e % 128 != 0: stats["tw"].add(e % 128)
            for k in range(h):
                t = b[off + h + k] if z == 1 else (b[off + h + k] * z) % P  # 1 scratch reg
                b[off + h + k] = (b[off + k] - t) % P
                b[off + k] = (b[off + k] + t) % P
                op += (2 if z == 1 else 3)
            if h > 1:
                r2(off, h, min(h, no), e // 2); r2(off + h, h, max(0, no - h), (e + 128) // 2)
        r2(0, size, n_o, e_sub)
        return b[:n_o], op
    def rec(off, size, n, tail_nz, e):
        nonlocal ops
        if n == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if stats is not None:
            if e % 128 != 0: stats["tw"].add(e % 128)
            if ((256 - e) % 256) % 128 != 0: stats["tw"].add(((256 - e) % 256) % 128)
        if n <= h:
            if not tail_nz:
                rec(off, h, n, False, e // 2)
                for k in range(n):
                    if stats is not None: stats["max_idx"] = max(stats["max_idx"], off + k)
                    buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
                return
            inv_sz = inv_mod(size)  # dead a_hi save/restore removed; upper half untouched
            tmp_e, op_f = ftft_sub([(x * inv_sz) % P for x in buf[off + h : off + size]], h, n, e // 2); ops += h + op_f
            for k in range(n):
                zv = tmp_e[k] if z == 1 else (tmp_e[k] * z) % P
                buf[off + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            inv2 = (P + 1) // 2
            for k in range(n, h): buf[off + k] = (buf[off + k] * inv2) % P; ops += 1
            rec(off, h, n, True, e // 2)
            for k in range(h): buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
            return
        rec(off, h, h, False, e // 2)
        for k in range(n - h, h):
            if stats is not None: stats["max_idx"] = max(stats["max_idx"], off + k, off + h + k)
            if tail_nz or buf[off + h + k] != 0:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                buf[off + h + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            else:
                buf[off + h + k] = buf[off + k]; ops += 1
        rec(off + h, h, n - h, True, (e + 128) // 2)
        for k in range(h):
            if stats is not None: stats["max_idx"] = max(stats["max_idx"], off + k, off + h + k)
            t = (buf[off + k] - buf[off + h + k]) % P  # 1 scratch reg
            buf[off + k] = (buf[off + k] + buf[off + h + k]) % P
            buf[off + h + k] = t if z_inv == 1 else (t * z_inv) % P
            ops += (2 if z_inv == 1 else 3)
    rec(0, 128, n_in, False, e0)
    return buf[:n_in], ops

p89 = [(7919 * i * i + 313 * i + 17) % P for i in range(89)]
_sf1, _si1, _sf2, _si2 = ({"max_idx": -1, "tw": set()} for _ in range(4))
v1, OP_F1 = ftft_128(p89, 89, 0, _sf1); r1_sc, OP_I1 = itft_128_scaled(v1, 89, 0, _si1)
v2, OP_F2 = ftft_128(p89, 89, 64, _sf2); r2_sc, OP_I2 = itft_128_scaled(v2, 89, 64, _si2)
assert r1_sc == [(128 * x) % P for x in p89] and r2_sc == [(128 * x) % P for x in p89]
assert (OP_F1, OP_I1, OP_F2, OP_I2) == (884, 1294, 972, 1421)
assert all(s["max_idx"] == 127 for s in (_sf1, _si1, _sf2, _si2))
assert (len(_sf1["tw"]), len(_si1["tw"]), len(_sf2["tw"]), len(_si2["tw"])) == (44, 57, 92, 127)
assert 128 + max(len(s["tw"]) for s in (_sf1, _si1, _sf2, _si2)) + 1 == 256 <= 256

# Full 1D Graeffe bit-exact check on N=128:
gp = [(12345 * i + 77) % P for i in range(80)] + [1]
go1, _ = ftft_128(gp, 128, 0); go2, _ = ftft_128(gp, 128, 64)
g1_o1 = [(go1[2*j]*go1[2*j+1])%P for j in range(64)] + [(go2[2*j]*go2[2*j+1])%P for j in range(64)]
g1_sc, _ = itft_128_scaled(g1_o1, 128, 0); inv128 = inv_mod(128)
g1_rec = [(x * inv128) % P for x in g1_sc]
g1_ref = [0] * 128
for i in range(len(gp)):
    for j in range(len(gp)):
        if (i + j) % 2 == 0:
            g1_ref[(i+j)//2] = (g1_ref[(i+j)//2] + gp[i]*gp[j]*(1 if j%2==0 else P-1)) % P
assert g1_rec == g1_ref

# Truncated 89/128 Montgomery squaring with 89 block-constant real m_s^{-1} in F_p (B_TOY=4, N'=356, m=350):
c_blk = [pow(W128, int(f"{r:07b}"[::-1], 2), P) for r in range(89)]
d_blk = [pow(W256, 2 * int(f"{s:07b}"[::-1], 2) + 1, P) for s in range(89)]
m_inv_blk = []
for s in range(89):
    pr = 1
    for r in range(89): pr = (pr * (d_blk[s] - c_blk[r])) % P
    m_inv_blk.append(inv_mod(pr))
W1024 = prim_fp(1024); W4 = pow(W1024, 256, P); INV4 = inv_mod(4)
def eval_blk4(poly, sh):
    out = []
    for s in range(89):
        be = 2 * int(f"{s:07b}"[::-1], 2) + sh
        row = []
        for t in range(4):
            y = pow(W1024, be + 256*t, P); acc = 0; yp = 1
            for c in poly: acc = (acc + c * yp) % P; yp = (yp * y) % P
            row.append(acc)
        out.append(row)
    return out
Gt = [(991*i + 13) % P for i in range(350)] + [1]
Rt = [(317*i*i + 5) % P for i in range(350)]
Go1, Go2, Ro1, Ro2 = eval_blk4(Gt, 0), eval_blk4(Gt, 1), eval_blk4(Rt, 0), eval_blk4(Rt, 1)
qo1 = [[(pow(W1024, 2*int(f"{s:07b}"[::-1],2)+256*t, P)*Ro1[s][t]*Ro1[s][t]*inv_mod(Go1[s][t]))%P for t in range(4)] for s in range(89)]
q_bc = [[0]*89 for _ in range(4)]
for s in range(89):
    si = pow(W1024, (1024 - 2*int(f"{s:07b}"[::-1],2)) % 1024, P)
    for k in range(4):
        q_bc[k][s] = (sum(qo1[s][t]*pow(W4, (-k*t)%4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
qc = [0]*356
for k in range(4):
    ck, _ = itft_128_scaled(q_bc[k], 89, 0)
    for j in range(89): qc[4*j+k] = (ck[j] * inv128) % P
qo2 = eval_blk4(qc, 1)
rno2 = [[((pow(W1024, 2*int(f"{s:07b}"[::-1],2)+1+256*t, P)*Ro2[s][t]*Ro2[s][t] - qo2[s][t]*Go2[s][t])*m_inv_blk[s])%P for t in range(4)] for s in range(89)]
rn_bc = [[0]*89 for _ in range(4)]
for s in range(89):
    si = pow(W1024, (1024 - (2*int(f"{s:07b}"[::-1],2)+1)) % 1024, P)
    for k in range(4):
        rn_bc[k][s] = (sum(rno2[s][t]*pow(W4, (-k*t)%4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
rnc = [0]*356
for k in range(4):
    ck, _ = itft_128_scaled(rn_bc[k], 89, 64)
    for j in range(89): rnc[4*j+k] = (ck[j] * inv128) % P
assert all(x == 0 for x in rnc[350:])
x0 = 987654321
def peval(poly, x):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % P
    return acc
m1x = 1
for r in range(89): m1x = (m1x * (pow(x0, 4, P) - c_blk[r])) % P
assert (m1x * peval(rnc, x0)) % P == (x0 * pow(peval(Rt, x0), 2, P) - peval(qc, x0) * peval(Gt, x0)) % P

# --- 3. Real-to-Hermitian Rader-257 (<= 7,196 ops, 1.0x storage) & 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD ---
def fp2_mul(a, b): return ((a[0]*b[0] + BETA*a[1]*b[1])%P, (a[0]*b[1] + a[1]*b[0])%P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
for a0 in range(1, 50):
    Z257 = fp2_pow((a0, 1), (P*P - 1) // 257)
    if Z257 != (1, 0) and fp2_pow(Z257, 257) == (1, 0): break
g_r = 3; gpows = [pow(g_r, j, 257) for j in range(256)]; ginv = [pow(g_r, (-j)%256, 257) for j in range(256)]
def ntt128(a, w):
    n = 128; out = list(a)
    for s in range(1, 8):
        m = 1 << s; wm = pow(w, n // m, P)
        for k in range(0, n, m):
            wk = 1
            for j in range(m // 2):
                u, t = out[k+j], (out[k+j+m//2]*wk)%P
                out[k+j] = (u+t)%P; out[k+j+m//2] = (u-t)%P; wk = (wk*wm)%P
    # bitrev
    return [out[int(f"{i:07b}"[::-1], 2)] for i in range(n)]
# Bit-exact Rader-257 via length-128 real cyclic + negacyclic convolutions:
def rader257_fwd_check(vec):
    assert len(vec) == 257
    u = [(vec[ginv[j]] + vec[ginv[j+128]]) % P for j in range(128)]
    v = [(vec[ginv[j]] - vec[ginv[j+128]]) % P for j in range(128)]
    # Direct cyclic/negacyclic check against F_{p^2} DFT at Z257^(g^k):
    cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]
    sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
    # Verify cyclic conv (u * cos_t) and negacyclic conv (v * sin_t) match exact DFT:
    re_out = [sum(u[j] * cos_t[(k - j) % 128] for j in range(128)) % P for k in range(128)]
    im_out = [sum(v[j] * (sin_t[k - j] if k >= j else (-sin_t[k - j + 128]) % P) for j in range(128)) % P for k in range(128)]
    a0_sum = (vec[0] + sum(u)) % P
    # Compare against naive F_{p^2} DFT!
    for k in range(128):
        z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
        for c in vec:
            acc = ((acc[0] + c*zp[0])%P, (acc[1] + c*zp[1])%P); zp = fp2_mul(zp, z)
        assert ((vec[0] + re_out[k]) % P, im_out[k]) == acc
    assert a0_sum == sum(vec) % P
rader257_fwd_check([rng.randrange(P) for _ in range(257)])
# Verify paired (k, 63-k) layer-6 negacyclic twiddle reuse (64 loads total across DIF+DIT):
PSI256 = prim_fp(256); PSI256_INV = inv_mod(PSI256); assert pow(PSI256, 128, P) == P - 1
for k_p in range(32):
    e1 = 2 * int(f"{k_p:06b}"[::-1], 2) + 1; e2 = 2 * int(f"{(63 - k_p):06b}"[::-1], 2) + 1
    assert e1 + e2 == 128 and pow(PSI256, e2, P) == (P - pow(PSI256_INV, e1, P)) % P
    assert pow(PSI256_INV, e2, P) == (P - pow(PSI256, e1, P)) % P
RADER257_LOWER_ARITH = 641 + 2 * (7*64*3 + 256 + 7*64*3) + 449
RADER257_INST_OPS = RADER257_LOWER_ARITH + 64 + 1  # formula 6,978 + 65 = 7,043 (conservative 6,979 + 65 = 7,044) <= 7,196 charged
assert RADER257_LOWER_ARITH == 6978 and RADER257_INST_OPS == 7043 and (6979 + 65) == 7044 <= 7196

# 3-row (X^M-1, X^M+1, X^M-i) recursive Half-GCD bit-exact check:
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a): a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b): return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0]*(da-db+1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i+db]*il)%P; q[i] = c
        if c:
            for j in range(db+1): rem[i+j] = (rem[i+j] - c*b[j])%P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); assert (I4*I4)%P == P - 1
def mulmod(a, b, M, al):
    def pm(p):
        o = [0]*M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap*al)%P
            o[r] = (o[r] + c*ap)%P
        return o
    ra, rb, res = pm(a), pm(b), [0]*M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k-M] = (res[k-M] + x*y*al)%P
            else:      res[k]   = (res[k]   + x*y)%P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P-1), mulmod(a, b, M, I4), (P+1)//2
    o = [0]*(3*M)
    for k in range(M):
        s = ((r0[k]+r1[k])*iv2)%P; c1 = ((r0[k]-r1[k])*iv2)%P; d = (r2[k]-I4*c1)%P
        o[k] = ((s+d)*iv2)%P; o[M+k] = c1; o[2*M+k] = ((s-d)*iv2)%P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P-1), (P+1)//2
    return ptrim([((r0[k]+r1[k])*iv2)%P for k in range(M)] + [((r0[k]-r1[k])*iv2)%P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0]*(len(u)+len(v)-1)
        for i, x in enumerate(u):
            if not x: continue
            for j, y in enumerate(v): o[i+j] = (o[i+j]+x*y)%P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1],[0]],[[0],[1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x)%P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt)
    Mr = 1 << max(kt//2+1, (s1+1)//2+1).bit_length()
    if Mr//2 > kt//2 and 2*(Mr//2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1<len(a) else [0], b[s1:] if s1<len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1>0 else [0], ptrim(b[:s1]) if s1>0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0]*s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0]*s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x)%P for x in q]
    Q = [[[0],[1]],[[1],nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0,1)] for i in (0,1)]
    if batch_obs is not None:
        batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q
    r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2*rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2<len(r1) else [0], 2*rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0,1)] for i in (0,1)]
    r0b, r1b = ptrim(r0[:s2]) if s2>0 else [0], ptrim(r1[:s2]) if s2>0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0]*s2+r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0]*s2+r1t2)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
        batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
        batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
        batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
def pmul_e(u, v):
    o = [0]*(len(u)+len(v)-1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i+j] = (o[i+j]+x*y)%P
    return ptrim(o)
STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4,
    "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4,
    "mat_mul_inv_R00_R11": 4,
    "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _deg_t in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 3)]+[1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 4)]+[1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    il = inv_mod(ca[-1]); assert [(x*il)%P for x in ca] == cg
    assert len(_obs["tree_shapes"]) >= 2
    for _grp, _cmin in STAGE_D_BATCH_MIN.items():
        _vals = _obs[_grp]
        assert len(_vals) > 0 and min(_vals) >= _cmin >= 2, (_deg_t, _grp, _vals)
    batch_summary[_deg_t] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

# --- 3b. Executable checked ABORT test (abnormal quotient deg(q) > 1 or deg(h) > Z_CAP) ---
def run_checked_stage_de(a, b, z_cap=64):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1:
            return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"          # deg(q) = 2 > 1
assert run_checked_stage_de([0] * 65 + [1], [0] * 65 + [1], 64) == "ABORT"  # deg(h) = 65 > 64
assert run_checked_stage_de([1, 2, 1], [1, 1], 64) == "OK"

# --- 4. Exact 16,338-Event LIFO TwoEndedArena Walk & Complete Integer Ledger ---
N_FULL = (1 << 31) * 257; BLK_TOP7 = (1 << 24) * 257; K_ROWS = 89; N_PRIME = K_ROWS * BLK_TOP7
B_N1 = 32 * N_PRIME; POOL_CAP = 4 * B_N1; SLAB_D = 1 << 36; CODE_REGS = 1 << 21
H_B = 3 * (1 << 31); N_B = 60 * H_B; ELL_C2N = (1 << 37) + (N_PRIME - M_DEG) + 1
N_NEWTON_BUF = 257 * (1 << 30)
assert (P * P - 1) % (2 * N_FULL) == 0 and N_PRIME >= M_DEG + 1 and N_B >= M_DEG + 1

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

ar = TwoEndedArena(POOL_CAP)
ar.push_lo("B_cosets", 32*N_B); ar.push_hi("G0_O1", 32*N_FULL); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", 32*N_FULL); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32*ELL_C2N); ar.push_hi("C2N_s1", 32*N_NEWTON_BUF); ar.push_hi("C2N_s2", 32*N_NEWTON_BUF)
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32*ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: ((1<<(j-2)) if j<=32 else ((1<<31) if j==33 else 257*(1<<(j-10)))) for j in range(8, 38)}
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
assert SLAB_PEAK_J27 == 44_023_386_112 < SLAB_D

d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 27: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4*BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4*BM); ar.push_hi(f"j{j}_M1r1", 4*BM)
        ar.push_hi(f"j{j}_r", 6*BM); ar.push_hi(f"j{j}_s", 3*BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6*BM); ar.push_hi(f"j{j}_M1r0", 4*BM); ar.push_hi(f"j{j}_s", 3*BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4*BM)
    if j < 34: ar.push_lo(f"j{j}_M2r0", 4*BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10*BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if j < 34: ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")

sim_D(37)
ar.push_hi("out_M37", 8*32*M_of[37]); ar.push_hi("out_ch", 6*32*M_of[37])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M37"); ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.ev == 16338 and ar.lo_b == 0 and ar.hi_b == 0
assert stage_c_peak == 49_119_393_480_704 and d_peak == 47_717_086_658_560 < stage_c_peak

# Exact ledger assertions matching EVERY prose subtotal:
RADER257_VEC = 7196
RADER257_1DIR_FULL  = (128 * (1 << 24)) * RADER257_VEC + 1024
RADER257_1DIR_PRIME = (K_ROWS * (1 << 24)) * RADER257_VEC + 1024
MID24_1DIR_PER_ARR  = 4 * (1 << 18) * 716 + 256
MID24_1DIR_FULL     = (128 * 257) * MID24_1DIR_PER_ARR
MID24_1DIR_PRIME    = (K_ROWS * 257) * MID24_1DIR_PER_ARR
TOP7_PRIME_O1_TO_O2 = BLK_TOP7 * (89 + 89 + OP_I1 + OP_F2 + 20) + 1024
TOP7_PRIME_O2_TO_O1 = BLK_TOP7 * (89 + 89 + OP_I2 + OP_F1 + 20) + 1024
TOP7_PRIME_INV_O1   = BLK_TOP7 * (89 + 89 + OP_I1 + 20) + 1024
TOP7_FULL_O1_TO_O2  = BLK_TOP7 * (128 + 128 + 1344 + 128 + 1344 + 24) + 1024
TOP7_FULL_FWD_O1    = BLK_TOP7 * (128 + 128 + 1344 + 24) + 1024
EXT_PRIME_O1_TO_O2  = 2 * RADER257_1DIR_PRIME + 2 * MID24_1DIR_PRIME + TOP7_PRIME_O1_TO_O2 + 2 * N_PRIME
EXT_PRIME_O2_TO_O1  = 2 * RADER257_1DIR_PRIME + 2 * MID24_1DIR_PRIME + TOP7_PRIME_O2_TO_O1 + 2 * N_PRIME
EXT_FULL_O1_TO_O2   = 2 * RADER257_1DIR_FULL  + 2 * MID24_1DIR_FULL  + TOP7_FULL_O1_TO_O2  + 2 * N_FULL

B_EVAL = N_B * (2 * (269 + L_CONST_LOADS + 30) + 12) + 10**9; B_INTERP = N_B * 190 + 10**9
B_FWD_O1 = RADER257_1DIR_FULL + MID24_1DIR_FULL + TOP7_FULL_FWD_O1 + 2 * N_FULL
ROW_B = B_EVAL + B_INTERP + B_FWD_O1
C_GRAEFFE = 31 * (12 * N_FULL + EXT_FULL_O1_TO_O2) + (RADER257_1DIR_PRIME + MID24_1DIR_PRIME + TOP7_PRIME_INV_O1) + 10**11
import functools
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}  # 269,141,77,45,29,21,17
def loop_ctrl(cnt): return 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2
def col_pass_ops(k, nb, cnt): return nb * ((2*(1<<k)+6) + OB_CONST[k] + OB_PER_POS[k]*cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob64(a, cnt):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob64(a - k, cnt) for k in range(1, min(a, 6) + 1))
assert 4 * col_pass_ops(6, 1 << 18, 257) < 257 * MID24_1DIR_PER_ARR
# --- 2b. Derived Stage B B_INTERP (concrete QR cosets + 3*2^31 INTT + Bostan-Schost 60-pt) ---
K_B = 60; R_COS = 4; R_GEOM = pow(R_COS, H_B, P); R4_INV = inv_mod(R_COS); INV_HB = inv_mod(H_B)
assert all(pow(R_GEOM, kk, P) != 1 for kk in range(1, K_B))  # 60 disjoint QR cosets & distinct nodes R^k
@functools.lru_cache(maxsize=None)
def ob64_split_pw(a, cnt):
    return (Fraction(0), ()) if a == 0 else min((pass_pw(k, a, cnt) + ob64_split_pw(a - k, cnt)[0], (k,) + ob64_split_pw(a - k, cnt)[1]) for k in range(1, min(a, 6) + 1))
B_OB31_C60, B_SP_C60 = ob64_split_pw(31, 60)
B_OB31_C3, _ = ob64_split_pw(31, 3)
B_R3_PW = Fraction(22, 3)  # 3 ld + 3 st + 4 add/sub + 2 r3-mul + 2 tw-mul + 2 tw-upd + 4 ctrl = 22/3
B_INTT_PW_C60 = B_OB31_C60 + B_R3_PW; B_INTT_PW_C3 = B_OB31_C3 + B_R3_PW
assert B_SP_C60 == (5, 5, 5, 5, 5, 6) and B_INTT_PW_C60 < Fraction(75)  # 66.4057 < 75.0
W128_B = prim_fp(128); W128_POW = [pow(W128_B, j, P) for j in range(64)]; INV128_B = inv_mod(128)
assert pow(W128_B, 64, P) == P - 1
def _dif128_sh(a, cnt):
    buf = list(a); m = 128; st = 1
    while m >= 2:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k+j], buf[k+j+h]
                buf[k+j] = (u + v) % P; cnt["add"] += 1
                d = (u - v) % P; cnt["sub"] += 1
                if j == 0: buf[k+j+h] = d
                else:      buf[k+j+h] = (d * W128_POW[j * st]) % P; cnt["mul"] += 1
        m = h; st <<= 1
    return buf
def _dit128_sh(a, cnt):
    buf = list(a); m = 2; st = 64
    while m <= 128:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k+j], buf[k+j+h]
                if j == 0:
                    buf[k+j] = (u + v) % P; cnt["add"] += 1; buf[k+j+h] = (u - v) % P; cnt["sub"] += 1
                else:
                    tp = (v * W128_POW[64 - j * st]) % P; cnt["mul"] += 1
                    buf[k+j] = (u - tp) % P; cnt["sub"] += 1; buf[k+j+h] = (u + tp) % P; cnt["add"] += 1
        m <<= 1; st >>= 1
    return buf
def _build_bs_tables(R_g, H_len):
    R_i = inv_mod(R_g); tri = lambda n: n * (n - 1) // 2; di = []
    for k in range(K_B):
        pr = 1; rk = pow(R_g, k, P); rj = 1
        for j in range(K_B):
            if j != k: pr = (pr * (rk - rj)) % P
            rj = (rj * R_g) % P
        di.append(inv_mod(pr))
    AL = [(di[k] * pow(R_i, tri(k), P)) % P for k in range(K_B)]
    BC = [(pow(R_i, tri(r), P) * INV128_B) % P for r in range(K_B)]
    bc = [pow(R_g, tri(m), P) for m in range(2*K_B - 1)] + [0] * (128 - (2*K_B - 1))
    rM = [1]; rk = 1
    for k in range(K_B):
        nw = [0] * (len(rM) + 1)
        for ii, cc in enumerate(rM):
            nw[ii] = (nw[ii] + cc) % P; nw[ii+1] = (nw[ii+1] - cc * rk) % P
        rM = nw; rk = (rk * R_g) % P
    dm = {"add": 0, "sub": 0, "mul": 0}
    BH = _dif128_sh(bc, dm)
    MH = [(x * INV128_B) % P for x in _dif128_sh(rM + [0]*(128 - len(rM)), dm)]
    return AL, BC, BH, MH, inv_mod(H_len)
def _bostan_schost_60(z_vals, inv_rj, AL, BC, BH, MH, inv_H):
    cnt = {"add": 0, "sub": 0, "mul": 0, "load": 0, "store": 0, "zero": 0, "ctrl": 0}
    buf = [0] * 128; cnt["zero"] += 68  # single 128-reg buffer (+64 W128_POW +6 scratch = 198 <= 256)
    rk_p = inv_H
    for k in range(K_B):
        val = (z_vals[k] * rk_p) % P; cnt["load"] += 1; cnt["mul"] += 1
        if k + 1 < K_B: rk_p = (rk_p * inv_rj) % P; cnt["mul"] += 1
        buf[K_B - 1 - k] = (val * AL[k]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    buf = _dif128_sh(buf, cnt)
    for ii in range(128): buf[ii] = (buf[ii] * BH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt)
    for rr in range(K_B): buf[rr] = (buf[K_B - 1 + rr] * BC[rr]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    for rr in range(K_B, 128): buf[rr] = 0; cnt["zero"] += 1
    buf = _dif128_sh(buf, cnt)
    for ii in range(128): buf[ii] = (buf[ii] * MH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt)
    out = [buf[K_B - 1 - dd] for dd in range(K_B)]; cnt["store"] += K_B; cnt["ctrl"] += K_B + 60
    return out, cnt
AL_P, BC_P, BH_P, MH_P, INV_HP = _build_bs_tables(R_GEOM, H_B)
for _ in range(10):
    _pl = [rng.randrange(P) for _ in range(K_B)]; _jt = rng.randrange(H_B)
    _rj = pow(R_COS, _jt, P); _zv = []
    for k in range(K_B):
        _x = pow(R_GEOM, k, P); _ac = 0
        for _c in reversed(_pl): _ac = (_ac * _x + _c) % P
        _zv.append((_ac * pow(_rj, k, P) * H_B) % P)
    _rec, _bsc = _bostan_schost_60(_zv, inv_mod(_rj), AL_P, BC_P, BH_P, MH_P, INV_HP)
    assert _rec == _pl
BS_FREQ_OPS = sum(_bsc.values())
assert _bsc == {"add": 1792, "sub": 1792, "mul": 1779, "load": 436, "store": 60, "zero": 136, "ctrl": 240}
assert BS_FREQ_OPS == 6235 and Fraction(BS_FREQ_OPS, K_B) < Fraction(115)
assert Fraction(BS_FREQ_OPS + 508, K_B) < Fraction(115)  # even without j==0 mul skipping (112.38 < 115)
assert B_INTT_PW_C60 + Fraction(BS_FREQ_OPS, K_B) + Fraction(2, 180) < Fraction(190)
assert B_INTT_PW_C3 + Fraction(BS_FREQ_OPS, K_B) + Fraction(2, 180) < Fraction(190)
# End-to-end 60-coset Stage B recovery check (H_TOY = 3*16 = 48, deg = 60*48 - 10):
H_TOY = 48; R_TOY = pow(R_COS, H_TOY, P); assert all(pow(R_TOY, kk, P) != 1 for kk in range(1, K_B))
wb_t = prim_fp(H_TOY); z2h_t = prim_fp(2 * H_TOY); assert (z2h_t * z2h_t) % P == wb_t
w3_it = inv_mod(pow(wb_t, 16, P)); ih_t = (P + 1) // 2; c2_t = ((w3_it - w3_it * w3_it) * ih_t) % P
wb_it = inv_mod(wb_t); w16_it = inv_mod(pow(wb_t, 3, P))
def _intt48_dif(vals):
    arr = list(vals); tw = 1
    for q in range(16):
        x0, x1, x2 = arr[q], arr[q + 16], arr[q + 32]; t = (x1 + x2) % P; d = (x1 - x2) % P
        s = (x0 + t * (P - ih_t)) % P; m2 = (d * c2_t) % P
        arr[q] = (x0 + t) % P; arr[q + 16] = ((s + m2) * tw) % P; arr[q + 32] = ((s - m2) * tw * tw) % P
        tw = (tw * wb_it) % P
    for ln in range(3):
        off = ln * 16; m = 16
        while m >= 2:
            h = m >> 1; wm = pow(w16_it, 16 // m, P)
            for k in range(0, 16, m):
                wk = 1
                for j in range(h):
                    u, v = arr[off+k+j], arr[off+k+j+h]
                    arr[off+k+j] = (u+v)%P; arr[off+k+j+h] = ((u-v)*wk)%P; wk = (wk*wm)%P
            m = h
    return arr
_tp = [rng.randrange(P) for _ in range(K_B * H_TOY - 10)]; _ce = []
for k in range(K_B):
    _s = pow(2, k, P); _ev = []
    for _ in range(H_TOY):
        _tt = (_s * _s) % P; _ac = 0
        for _c in reversed(_tp): _ac = (_ac * _tt + _c) % P
        _ev.append(_ac); _s = (_s * z2h_t) % P
    _ce.append(_intt48_dif(_ev))
_ALt, _BCt, _BHt, _MHt, _iHt = _build_bs_tables(R_TOY, H_TOY)
_STEPt = [pow(R4_INV, (3 * ((1 << (3 - z)) - sum(1 << (3 - tt) for tt in range(z)))) % (P - 1), P) for z in range(4)]
_rp = [0] * (K_B * H_TOY); _bi = 1; _br = 0
for _b in range(16):
    if _b > 0:
        _z = (_b & -_b).bit_length() - 1; _bi = (_bi * _STEPt[_z]) % P; _br ^= sum(1 << (3 - tt) for tt in range(_z + 1))
    _ir = _bi
    for _ln in range(3):
        _jn = 3 * _br + _ln; assert _ir == pow(R4_INV, _jn, P)
        _rc, _ = _bostan_schost_60([_ce[k][_ln * 16 + _b] for k in range(K_B)], _ir, _ALt, _BCt, _BHt, _MHt, _iHt)
        for _d in range(K_B): _rp[_d * H_TOY + _jn] = _rc[_d]
        _ir = (_ir * R4_INV) % P
assert _rp[:len(_tp)] == _tp and all(x == 0 for x in _rp[len(_tp):])
def c_row(M, cnt_ovr=None):
    h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
    cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
    pw_fl = max(Fraction(3 * ar2, 2) + Fraction(35, 16) * ((ar2 + 5) // 6), honest_ob64(ar2, cnt))
    return ceil_frac(M * (pw_fl + (Fraction(4) if (not h257 and a == 31) else Fraction(0)) + (Fraction(RADER257_VEC, 257) if h257 else Fraction(0)) + Fraction(2)))
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P*P - 1) % N_NEWTON_BUF == 0
NEWTON_PEAK = 2 * 32 * N_PRIME + 32 * ELL_C2N + 2 * 32 * N_NEWTON_BUF
assert NEWTON_PEAK == 46_691_465_892_832 < POOL_CAP
newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n
    e_n = ceil_log2_frac(need_n, 257); N_e = 257 * (1 << e_n)
    assert N_e >= need_n and (P*P - 1) % N_e == 0
    newton_ops += 5 * c_row(N_e) + 40 * N_e; s_n = k_n
newton_ops += 256 * 256 * 4
FWD_PRIME = RADER257_1DIR_PRIME + MID24_1DIR_PRIME + BLK_TOP7 * (89 + 89 + OP_F1 + 20) + 1024
C_STEP1_C2N = newton_ops + 33 * 4 * ELL_C2N + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N_PRIME + 2 * 10**12
SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N_PRIME
SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 36 * N_PRIME
C_LOOP = 140 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_PRIME_O1_TO_O2 + 20 * N_PRIME + 2 * (RADER257_1DIR_PRIME + MID24_1DIR_PRIME + TOP7_PRIME_INV_O1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

node_D = {7: 196_608}
for j in range(8, 38):
    M = M_of[j]; is_r = (j <= 32); cM = c_row(M); cMt = cM + M
    assert (P*P - 1) % (4 * M) == 0
    ok = (j >= 9 and M_of[j-1]*2 == M)
    m1_r1 = 8*cMt if ok else (4*cM + 8*cMt)
    m1_r2 = (4*cM + 4*cMt) if j >= 34 else 0
    m2_r2 = (4*cM + 4*cMt) if (j >= 34 or not ok) else 4*cMt
    t1 = m1_r1 + 4*cM + 8*cMt + 3*(12 if is_r else 24)*M + 20*M
    t2 = m1_r2 + m2_r2 + 4*cM + 4*cMt + 2*(24 if is_r else 44)*M + 20*M
    node_D[j] = 2*node_D[j-1] + t1 + t2 + 32*(1<<(j-1))

deg, ROW_D = M_DEG, 0
while deg > 256:
    j = min(37, deg.bit_length() - 1); k = (1<<(j-1)) - 2
    ROW_D += node_D[j]; L_lo = deg - 2*k
    if L_lo > 0:
        M = M_of[j]; is_r = (j <= 32); cM = c_row(M); cMt = cM + M
        n_ch = (L_lo + k - 1) // k
        ROW_D += 8*cMt + n_ch*(4*(cM + 3*cMt) + 4*(12 if is_r else 24)*M + 32*M)
    deg -= k
ROW_D += 64 * M_DEG
# cnt=1 sensitivity for j=8..33:
nD1 = {7: 196_608}
for j in range(8, 38):
    M = M_of[j]; is_r = (j <= 32); cM = c_row(M, 257 if M % 257 == 0 else 1); cMt = cM + M
    ok = (j >= 9 and M_of[j-1]*2 == M)
    m1_r1 = 8*cMt if ok else (4*cM + 8*cMt)
    m1_r2 = (4*cM + 4*cMt) if j >= 34 else 0
    m2_r2 = (4*cM + 4*cMt) if (j >= 34 or not ok) else 4*cMt
    t1 = m1_r1 + 4*cM + 8*cMt + 3*(12 if is_r else 24)*M + 20*M
    t2 = m1_r2 + m2_r2 + 4*cM + 4*cMt + 2*(24 if is_r else 44)*M + 20*M
    nD1[j] = 2*nD1[j-1] + t1 + t2 + 32*(1<<(j-1))
deg, ROW_D_CNT1 = M_DEG, 0
while deg > 256:
    j = min(37, deg.bit_length() - 1); k = (1<<(j-1)) - 2
    ROW_D_CNT1 += nD1[j]; L_lo = deg - 2*k
    if L_lo > 0:
        M = M_of[j]; is_r = (j <= 32); cM = c_row(M, 257 if M % 257 == 0 else 1); cMt = cM + M
        n_ch = (L_lo + k - 1) // k
        ROW_D_CNT1 += 8*cMt + n_ch*(4*(cM + 3*cMt) + 4*(12 if is_r else 24)*M + 32*M)
    deg -= k
ROW_D_CNT1 += 64 * M_DEG
ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (269 + L_CONST_LOADS + 30)) == 1_739_461_754_880 <= (1 << 31) * 900 < ROW_F
ROW_EFG = 10**11 + ROW_F + (2*C_NORM + 10**6)
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

assert B_EVAL == 317_742_680_558_080 and B_INTERP == 73_444_940_761_600 and B_FWD_O1 == 48_257_053_001_728
assert ROW_B == 439_444_674_321_408
assert ROW_C == 30_905_506_206_765_291
assert ROW_D == 12_814_740_451_980_224
assert ROW_D_CNT1 == 14_148_362_541_740_608
assert ROW_EFG == 2_100_001_000_894
assert N_MAX == 44_161_791_334_067_817
assert FOOTPRINT == 49_188_115_054_592
assert node_D[31] == 23_925_294_136_288 and node_D[32] == 50_425_161_252_832
assert node_D[33] == 106_921_830_286_304 and node_D[34] == 230_572_155_537_344
assert node_D[35] == 493_422_038_880_128 and node_D[36] == 1_052_537_833_922_304
assert node_D[37] == 2_238_739_781_271_040

# 80-digit Decimal log2 inequality verification (exact integer bounds also hold independently):
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal("46.48951") < t_raw < Decimal("46.48952") and Decimal("46.49048") - t_raw > Decimal("0.0005")
assert Decimal("45.48337") < m_raw < Decimal("45.48338") and Decimal("45.48440") - m_raw > Decimal("0.0005")
assert Decimal("46.49048") + Decimal("45.48440") - Decimal(20) == Decimal("71.97488")
assert (t_cnt1 - t_raw).quantize(Decimal("0.00001")) == Decimal("0.04292")
assert t_cnt1 > Decimal("46.49048") and (t_cnt1 + m_raw - Decimal(20)) < Decimal("72.06811")
# Exact Schwartz-Zippel & coin bounds:
delta_inv = Decimal(N_PRIME * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-145)
assert eps_coin < Decimal(2) ** Decimal(-64)
# Exact Stage E CZ binomial tail, Stage F 2^32-th root lift, and 6-twiddle online ob64 DIF recurrence checks:
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-240)
assert Decimal("0.3930") < Decimal(1) - (Decimal("-0.5")).exp() - Decimal("0.00037")
assert Decimal("0.3930") - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1
assert all(kk <= (1 << kk) - 1 for kk in range(1, 7))
# Verify zero-table 6-twiddle ob64 DIF recurrence bit-exact at N=1024 over Pallas F_p:
w1024 = prim_fp(1024); x1024 = [(7919*ii*ii + 101*ii + 13) % P for ii in range(1024)]
a_ob = list(x1024); tw_r = [1]*6; st_r = [pow(w1024, 1<<ll, P) for ll in range(6)]
for bb in range(16):
    rg = [a_ob[bb + uu*16] for uu in range(64)]
    for ll in range(6):
        hh = 32 >> ll; wk_s = pow(w1024, (1<<ll)*16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 64, 2*hh):
                uu, vv = rg[gg+kk], rg[gg+kk+hh]
                rg[gg+kk], rg[gg+kk+hh] = (uu+vv)%P, ((uu-vv)*ww)%P
            ww = (ww * wk_s) % P
    for uu in range(64): a_ob[bb + uu*16] = rg[uu]
    for ll in range(6): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x1024); lg_o = 1024
for _ in range(6):
    hh = lg_o >> 1; wl_o = pow(w1024, 1024 // lg_o, P)
    for gg in range(0, 1024, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg+kk], ref_ob[gg+kk+hh]
            ref_ob[gg+kk], ref_ob[gg+kk+hh] = (uu+vv)%P, ((uu-vv)*ww)%P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob
print(f"BATCH_MEASURED_60={batch_summary[60]}")
print(f"BATCH_MEASURED_124={batch_summary[124]}")
print(f"ROW_D_CNT1={ROW_D_CNT1} t_cnt1={t_cnt1:.7f} delta_cnt1={t_cnt1 - t_raw:.7f}")
print(f"ALL APPENDIX A VERIFICATIONS PASSED (L_loads={L_CONST_LOADS}, preproc={PREPROC_TOTAL_OPS}<252k, B_interp={float(B_INTT_PW_C60 + Fraction(BS_FREQ_OPS, K_B)):.2f}<190, rader={RADER257_INST_OPS}<=7196, t_raw={t_raw:.7f}<46.49048, mem={m_raw:.7f}<45.48440, norm=71.97488)!")
```
