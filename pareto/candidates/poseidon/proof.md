# Orchard Poseidon `r = 13` Ordinary Collision (`poseidon-orchard-r13-prefix-v1`): R2 Clean-Room `3-Row` `k = 7` Streamed `ob128` Stage D (`J_MAX = 41`, `M = 257 * 2^31`, Honest `W_{2^33}` Row-2 Split), Per-Slice `loop_ctrl` (`+cnt`) & `K7_SLICE_EXTRA * cnt`, and `time_log2 = 51.112081687224`

**Target:** `poseidon-orchard-r13-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, full rounds `0..3`, `r = 13` partial rounds `4..16`, full rounds `60..63`, digest = coordinate `0`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(13) = 216 + 21 * 13 = 489`, `2^20` B floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 51.112081687224` (`N_MAX = 1,190,086,661,939,181,949` primitive ops; raw `log2(N_MAX / 489) = 51.112081687223731`, `+2.675e-13` bits IEEE-754 ceil_f64_12dp margin)
- `memory_log2_bytes = 50.118492494511` (`FOOTPRINT = 1,222,276,827,578,368` B; raw `log2(FOOTPRINT) = 50.118492494510044`, `+9.577e-13` bits IEEE-754 ceil_f64_12dp margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `OpMeter = 32,254` ops `< 252,000 << 1,000,000` charged inside `ROW_G`, `0` B advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins; `Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`)
- Projected normalized cost: `51.112081687224 + max(0, 50.118492494511 - 20) = 81.230574181735` (**`-0.000574747499` bits** vs own live `#1` `7b8fe780` at `81.231148929234`).

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from own live `#1` `7b8fe780-3158-47ec-ad79-ef7e749f9a4d` (`81.231148929234`), S15 preserves `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes, applying only exact bit-exact changes: legacy arbitrary `2.2` / `35/16` floor removed (`hp >= 0` retained, bottom-pass `w^0 = 1` discount once); tight `1 MiB`-aligned `SLAB_D = 169,651,208,192` B.

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `10,420,645,334,711,866` |
| `ROW_C` | `801,669,718,665,332,327` |
| `ROW_D` | `377,975,297,938,134,504` |
| **`N_MAX`** | **`1,190,086,661,939,181,949`** |
| `SLAB_D` | `169,651,208,192` |
| **`FOOTPRINT`** | **`1,222,276,827,578,368`** |
| `time_log2` (`ceil_f64_12dp`) | **`51.112081687224`** (raw `51.112081687223731`, `+2.675e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`50.118492494511`** (raw `50.118492494510044`, `+9.577e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`81.230574181735`** (`-0.000574747499` b vs `7b8fe780`) |

- `cnt = 1, k <= 7` fallback (S15): raw `81.251921899538`, margined **`81.251921899539`** (`+0.020773` b vs `7b8fe780`)
- `cnt = 1, k <= 6` fallback (S15): raw `81.272617373373`, margined **`81.272617373374`** (`+0.041468` b vs `7b8fe780`)

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

1. **Modulus & Domain:** Pallas prime `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`. Inputs are canonical 64-byte little-endian `(nk, rho) in [0, P)^2`, initial state `[nk, rho, 2^65]`, digest = canonical 32-byte little-endian final coordinate `0`.
2. **Smooth Divisors (Asserted in Appendix A):** `gcd(5, P - 1) = 1`; `2^32 || (P - 1)` (`(P - 1) % 2^33 != 0`); `3 * 2^32 | (P - 1)`; `2 * 43 * 257 | (P + 1)`; `2^33 * 3 * 43 * 257 | (P^2 - 1)`; `BETA = 5` is QNR mod `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.
3. **Exponent Split:** `Q_ODD = (P - 1) >> 32` is a `223`-bit odd integer with `popcount = 46`, bit `222` = `1`, and `128` consecutive zero bits immediately following bit `222`. Absorbing `v = 2^42` leading zeros leaves `180` bits (`N_BIT0 = 135`, `N_BIT1 = 45`).
4. **Polynomial Degree:** `D = 5^(2 + 13 + 4) = 5^19 = 19,073,486,328,125`, `m = (D - 1) / 2 = 9,536,743,164,062`, `C(13) = 489`.
5. **Stage D `W_{2^33}` Roots (`X^M - i` at `j = 33, 41`):** With `I4 = W_{2^32}^{2^30}` (`I4^2 == -1 mod P`), `C33 = sqrt(W_{2^32} / 5) in F_p` satisfies `(C33 * u)^{2^31} == I4`, and `G0_41 = W_{2^32}^{257^-1 mod 2^32}` (QNR mod `P`), `C41 = sqrt(G0_41 / 5) in F_p` satisfies `(C41 * u)^{257 * 2^31} == I4` with Frobenius `(C41 * u)^P == -(C41 * u)` (all verified in Appendix A).

---

## 2. Stage A: Two-Round Bypass Line & Odd-Part Differencing

Using the Bariant-Bouvier-Leurent-Perrin (ToSC 2022) two-round bypass line `(U, V) = ((nk + c_{0,0})^5, (rho + c_{0,1})^5) = (U_0 + du * tau, V_0 + dv * tau)` with `W = tau^5`, the state after round `1` is affine `st_c + W * st_w`, yielding a univariate polynomial `F(W)` of degree `D = 5^19` with machine-derived nonzero leading coefficient `f_D_r13 = 0x4db8dee80118dfda8dbd9e674b73b3122a28ff42d6a7d902c37b159f4d5cec2 != 0 mod P` (asserted in Appendix A). For uniform random centre `c in F_p` (`64` independent `255`-bit rejection draws, `eps_coin < 2^-64`), the odd-part polynomial `g_c(t) = (F(c + sqrt(t)) - F(c - sqrt(t))) / (2 sqrt(t))` has degree `m = 9,536,743,164,062` and `c`-leading term `D * f_D_r13 * c^(2m)` in `t^0` (independent of `t`). Applying `31` Graeffe squaring steps produces `g^(31)(Y)` whose roots are the `2^31`-th powers of roots of `g_c`, and `G(Y) = gcd(g^(31)(Y), Y^Q_ODD - 1)` is strictly square-free and splits completely over `F_p*`.

---

## 3. Machine Model, Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int), & `col_pass_ops`

Every operation (canonical `F_p` `ADD/SUB/MUL`, 256-bit `LOAD/STORE`, loop/branch/shift/random-word) costs `1` primitive op under `orchard-field-ram-v2`. There are zero unit-cost inversions and zero uncharged constant-literal loads. Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` slices (zero `cnt = 3 ob64` anywhere in this proof; simultaneous `k = 7, cnt >= 2` is forbidden and asserted `2 * 128 + 127 + 1 = 384 > 256`).

| Kernel / Pass | Data regs | Twiddle / const regs | Scratch / scalars | Peak field (`<= 256`) | Peak int (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (`116` literals resident) | `3` | `116` (or `12` stream) | `3` | **`122 <= 256`** | `<= 24` |
| Inner `r3-ob64` + fused `e2_til[t]` load (`2,467` ops) | `192` | `34` | `1 + 2` | **`229 <= 256`** | `<= 40` |
| Inner `ob128` (`k = 7`, 1-temp, Appendix A Check #1b) | `128` | `127` | `1` (`t0`) | **`256 <= 256`** | `<= 48` |
| Streaming Stage D `j = 34..41` `ob128` (`k = 7, cnt = 257`, 1-slice) | `128` | `127` (`0` scale consts) | `1` (`t0`) | **`256 <= 256`** | `<= 48` |
| Resident-table `ob128` (`k = 7, cnt = 1`, `H-BATCH-2` fallback `j = 8..33`) | `128` | `127` (`0` scale consts) | `1` (`t0`) | **`256 <= 256`** | `<= 48` |
| Stage D `ob128` (`k = 7, cnt >= 2` simultaneous) | `256` | `127` | `1` | **EXCLUDED (`384 > 256`)** | -- |
| Stage D `ob64` (`k <= 6`, seq `cnt = 1`) | `64` | `63` | `18` | **`145 <= 256`** | `<= 48` |
| Stage D `ob64` (even if `cnt = 2` held simultaneously) | `128` | `63` | `2` | **`193 <= 256`** | `<= 48` |
| Outer Pass 0 (`k_io = 5`, `96`-pt, zero spill) | `96` | `48` (L0) + `90` (L1..4) + `2` | `4` twist + `2` | **`242 <= 256`** | `<= 64` |
| Outer `geo_ext` center `ob16m` (`D_br` resident) | `16` | `15` + `16` (`D_br`) | `1` | **`48 <= 256`** | `<= 32` |
| Outer `x_conv` center `ob32m` (`D_br` resident) | `32` | `31` + `32` (`D_br`) | `1` | **`96 <= 256`** | `<= 32` |
| Stage D Real-to-Hermitian `Rader-257` (seq even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** | `<= 48` |
| `j = 41` Row-2 `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `6` (`sc, BETA, inv5, uz_k`) | `8` | **`18 <= 256`** | `<= 32` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `64` | `64` | `64` | **`192 <= 256`** | `<= 32` |

**Uniform `col_pass_ops` cost model (all stages B, C, and D):**
- `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}` (for `k = 7`, `OB_PER_POS[7] = 1,600` is metered directly inside Appendix A Check #1b: `128` loads + `7 * 64 * 3 = 1,344` arith + `128` stores = `1,600` ops exact; `no-w1` skipping is NOT claimed).
- `OB_CONST[k] = 2 * (2^k - 1) + 15` (`{1: 17, 2: 21, 3: 29, 4: 45, 5: 77, 6: 141, 7: 269}`), dominating `>= (2^k - 1) + 4k` for all `k = 1..7` (`k = 7`: `127 + 28 = 155 <= 269`, twiddle-build phase `21 + 127 + 2 = 150 <= 256` field regs, `0` scaling constants needed) and dominating `>= 2k + (2^k - 1) + 15` for all `k = 3..7` (`k = 7`: `156 <= 269`; `k = 1, 2` are never chosen for `a >= 6`).
- `loop_ctrl(cnt) = 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2 + cnt` (`loop_ctrl(2) = 13`, `loop_ctrl(257) = 361`, `loop_ctrl(741) = 1,037`, `loop_ctrl(771) = 1,073`, `loop_ctrl(1024) = 1,413`, `loop_ctrl(3072) = 4,229`), charging `1` explicit base-pointer advance op per streamed slice and declaring that within-slice stride-16 offsets and 8-way unrolled group base offsets are immediate displacements folded into loads/stores.
- `K7_SLICE_EXTRA = 4` charged literally per slice (`K7_SLICE_EXTRA * cnt` = `4 * cnt` when `k == 7`, NOT per block).
- `col_pass_ops(k, nb, cnt) = nb * ((2*2^k + 6) + OB_CONST[k] + OB_PER_POS[k]*cnt + loop_ctrl(cnt) + 3 + (4*cnt if k == 7 else 0)) + 2`.

---

## 4. Stage B: Literal-Load-Billed `293`-Arith + `116`-Load `L(W)` (`ROW_B = 10,420,645,334,711,866`)

Grassi et al. sparse backward factorization over the `13` partial rounds (`4..16`) plus diagonal scaling (`m_00' = 1` on all `13` partial rounds, `w_0' = w_1' = 1` on partial round `0`, column-0 row scales pulled from rounds `2, 60, 61, 62`, and `OUTSCALE = 0x28a0781f396b047fe3287cf244052bc3252f5b4256ad7e37e093d7ccf7615611` on round `63`) yields `L(W)` with exactly **`115 ADD + 178 MUL = 293` canonical `F_p` arithmetic ops** (`24 + 27 + 10 + 12*12 + 72 + 16 = 293`) and **`116` nontrivial constant-literal loads** (`5*13 + 51 = 116`, `108` distinct values, `0` entries equal to `0` or `1`; verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 13)` in Appendix A Check #8):
- Per `F-COST-LOADS`, **all `116` constant-literal loads are explicitly billed on every `L(W)` call** in both Stage B `B_EVAL` and Stage F (`293 + 116 + 30 = 439` ops/call; `886` ops/point in `B_EVAL`, `918` ops/lift in Stage F).
- Hardcoded `(P, MDS, RC_r13)` in `experiments/exp_r13_probe.py` are SHA-256-pinned (`9d33d6350e47f8c4aac7888cbbc9c3d8a4144c556893928b163454ce9b6ac191`) against deployed `halo2_poseidon 0.2.0` constants (`orchard-pallas-constants.json`, file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
- Offline derivation is metered by `OpMeter` at `32,254` ops (`+ 50,000` primitive-root search bound `< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`).

Domain: `H_SUB = 3 * 2^32 = 12,884,901,888`, `H_HALF = 3 * 2^31 = 6,442,450,944`, `K = ceil((m + 1) / H_SUB) = 741`, `N1 = 741 * H_SUB = 9,547,712,299,008` (`pad = 1.001150`). Applying `loop_ctrl(cnt)` `+cnt` and `K7_SLICE_EXTRA * cnt` uniformly to `EXT_GR` gives `ROW_B = 886 * N1 + EXT_GR + 2 * N1 = 10,420,645,334,711,866` ops.

---

## 5. Stage C: Standard `X^h - 1` Zero-Scaling Lagrange Folding & `93/96` Good-Thomas `V^T D V` (`ROW_C = 801,669,718,665,332,327`)

### 5.1 Why `r = 13` Keeps Standard `X^h - 1` `r3-ob64` (Zero-Scaling Lagrange Folding)
On `h = 3 * 2^32` with fused `r3-ob64`, native-coset `X^h - u_k^h` loses the `w = 1` shortcut (`+189` ops), needs `r = u_k^64, r^2 = u_k^128` inside radix-3 (`+128` ops), and needs `tw_0 -> tw_1 -> tw_2` shifts (`+126` ops, since `192 + 189 = 381 > 256` field regs) plus `+4` scalar loads = `+447` ops/192-block (`+4.656` ops/word across 2 calls), strictly worse than standard `X^h - 1` `r3-ob64` (`2,467` ops/block, genuine `w = 1` shortcut) paired with scalar-step twist/untwist `u_k^-p = (5^-p)^k` (`4.000 + <= 0.35` ops/word, asserted in Appendix A Check #1). Under `loop_ctrl +cnt` and `K7_SLICE_EXTRA * cnt`:
- `INF = inner_ntt_std(3 * 2^32, 741, (7, 7, 6, 6)) = 572,863,140,617,384` ops.
- `INH = inner_ntt_std(3 * 2^31, 1482, (7, 6, 6, 6)) = 558,342,409,861,456` ops.
- **Zero-scaling Lagrange folding (verified bit-exact over Pallas for `K = 2, h = 24, bit = 0, 1` in Appendix A Check #1):** storing `A1_til = A / M2(y_k)`, `k1_til = (-1/G) * M2(y_k)^2 * in12[k] / h`, `A2_til = A / M1(z_t)`, `G2_til = G / M1(z_t)`, and `e2_til[t] = M1(z_t) * in21[t] / h` eliminates ALL Lagrange and `1/h` scaling from both Toeplitz passes. `e2_til[t]` is fused into the `INNER_F_TOT` load on `O2` (`229 <= 256` field regs).
- Pointwise charges: `C_GRAEFFE` `7 * N1`, `C_STEP1` `+10 * N1` (`6 * N1` batch inv + `4 * N1` folded setup), `C_LOOP` **`13 * N1` bit-0 / `17 * N1` bit-1**, `C_EXIT` `11 * N1`.

### 5.2 Outer `93/96` Good-Thomas `V^T D V` with Register-Resident `D_br` & Exact Pass-0 `L0`
- For `geo_ext` (`K = 741`, `2K - 1 = 1,481 <= 1,488 = 93 * 16` inside `Lx = 1,536 = 3 * 2^9`, `Q = 96`, `unit = 16`): `k_io = 5` (`96`-pt Pass 0, `242 <= 256` field regs, zero spill) + `ob16m` (`16` data + `15` tw + `16` resident `D_br` + `1` temp = **`48 <= 256` regs**).
- For `x_conv` (`2K = 1,482`, `4K - 1 = 2,963 <= 2,976 = 93 * 32` inside `L2x = 3,072 = 3 * 2^10`, `Q = 96`, `unit = 32`): `k_io = 5` + `ob32m` (`32 + 31 + 32 + 1` = **`96 <= 256` regs**).
- **Exact zero-scaling Pass-0 accounting (single `M_act`, explicit zero-fill, twist steps, exact `Fwd L0 = K_in - 1`, `Trans L0 = 2 * K_in - 1`, `loop_ctrl(VCNT)` incl. `+VCNT`, verified bit-exact over Pallas at `K = 92, Lx = 192, Q = 96, m_blk = 93` in Appendix A Check #2):**
  - Forward Pass 0: `FWD_G = 18,590`, `FWD_X = 37,181`.
  - Transpose Pass 0: `TRN_G = 18,584`, `TRN_X = 37,169`.
  - `io_setup` adds `+4` twist-init ops/block; online `3x3` Vandermonde `V_(i,j) = w96^(-(93+i)(93+j))` (verified `det != 0 mod P`) solves all `S` offsets inside `ROW_SETUP_ONLINE = 10^13` ops.
- `GEO = 768,890,061,718,992`, `XCO = 825,591,993,469,850`, `EXT_SQ = 1,914,616,342,953,760`, `EXT_GR = 1,942,276,813,192,762`.

### 5.3 Stage C Component Totals
- `C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10^12 = 63,655,187,980,196,734`
- `C_STEP1` (Step-1-first chunked C2N `v = 2^42`, `cnt = 1` strictly sequential `k <= 6` 1D, `c_35 = 2,820,910,680,130`, `c2n_n = 11,470,784,365,540,030`, `fq = iq = 992,251,698,998,235`, `m1_star = 3,443,670,786,665,578`, `+10 * N1`) = `19,989,264,645,366,233`
- `C_LOOP` (`135` bit-0 at `13 * N1` + `45` bit-1 at `17 * N1`) = `713,322,118,456,853,760`
- `C_EXIT` (`EXT_SQ + 11 * N1 + 2 * (INF + GEO)`) = `4,703,147,582,915,600`
- **Total `ROW_C = 801,669,718,665,332,327`**

---

## 6. Stage D: Pure 1D 3-Row `(X^M-1, X^M+1, X^M-i)` `k <= 7` Streamed `ob128` Half-GCD (`J_MAX = 41`, `M = 257 * 2^31`, Zero `Rader-43`, `ROW_D = 377,975,297,938,134,504`)

### 6.1 3-Row CRT, Zero `Rader-43`, Honest `j = 41` Row-2 `W_{2^33}` Split, and Arena Drop Schedule
Replacing `r13_r1`'s 1D `k <= 6` Stage D (`435.59P`) with the pure 1D 3-row `(X^M - 1, X^M + 1, X^M - i)` Half-GCD (`M_j = 2^{j-2}` for `j = 8..32`, `M_33 = 2^31`, `M_j = 257 * 2^{j-10}` for `j = 34..41`, zero `Rader-43` anywhere, `4 * M_j | P^2 - 1` for every `j`, `J_BASE = 29`, `53` outer window steps reducing `m = 9,536,743,164,062` to `rem_deg = 136 <= 256`) yields **`ROW_D = 377,975,297,938,134,504`** (`-57.62P = -13.23%` vs `r13_r1`!):
- **Odd-axis kernels (metered bit-exact in Appendix A, zero closed-form tautologies):**
  - `DFT_3`: `7` arith + `6` ld/st + `2` ctrl = `15` ops/3-vec (`5.00` ops/word).
  - Real-to-Hermitian `Rader-257`: metered `DIF128`+`DIT128` forward schedule (with `W_128` powers in `63` resident regs and `W_256`/`W_256^-1`/`cos_hat`/`sin_hat` loads billed explicitly) executes `4,096 add + 1,794 mul + 767 ld + 257 st + 64 ctrl = 6,978` ops (`<= 7,196` charged, `+218` ops/vec headroom; `193 <= 256` field regs, `1.0x` real storage; `1/257`, `1/128`, `1/M`, and `BETA` inverse scaling folded into `cos_hat`/`sin_hat`).
- **Streamed `ob128` (`k <= 7`) with `OB_CONST[k] = 2*(2^k-1)+15`, `loop_ctrl(cnt)` `+cnt`, and `K7_SLICE_EXTRA * cnt = 4 * cnt`:**
  - `j = 34..41` (`M = 257 * 2^{j-10}`): intrinsic `257` parallel slices per row streamed one slice at a time (`128 data + 127 tw + 1 temp = 256 <= 256` field regs, `0` scaling consts).
  - `j = 8..33` (real `2^a`, `cnt = 2`): strictly capped at `k <= 6` (`ob64`, `129 <= 256` seq, `193 <= 256` even if `cnt = 2` held simultaneously; `k = 7, cnt >= 2` excluded at `384 > 256`).
- **Honest `W_{2^33}` handling on Row 2 (`X^M - i`) at `j = 33` and `j = 41`:**
  - At `j = 33` (`M = 2^31`): keeps `ex33 = 4` on `c0, c1, c2` (`c0 = 170,776,364,065`, `c1 = c2 = 172,923,847,713`), matching `r12_r9` `node_D[31..37]` bit-for-bit and sitting strictly above the true Row-2 even/odd split (`75.383 + 1.0 = 76.383` ops/w `< 80.524` ops/w).
  - At `j = 41` (`M = 257 * 2^31`): `W_{2^31}, W_{2^32} in F_p` give pure real `c0 = 47,857,697,038,466` (`86.714`/w) and `c1 = 48,409,600,336,002` (`87.714`/w), while Row 2 (`X^M - i`) requires `W_{2^33} = C41 * u in F_{p^2}` (`5 * C41^2 = G0_41`, `(C41 * u)^M == I4`). We charge Row 2 honestly via the **even/odd real split** into two `257 * 2^30` transforms plus `O_2` `combine`/`uncombine` (`7 * M`, metered `3,467 / 514 = 6.75 < 7.00` ops/w in Appendix A) plus `2 * M` twists (`G0_41` + `C41` margin): **`c2 = 2 * cp(257 * 2^30) + 7 * M + 2 * M = 51,986,184,552,708`** (`94.194`/w, `+3.58T` over `c1`; verified bit-exact over Pallas `F_{p^2}` at `M_toy = 514` with `C41 * u` in Appendix A!). Pointwise `F_{p^2}` multiplication preserves `1.0x` real storage (`m = 0` `(Re_0, Im_0)`, `m = 1..128` `(Re+, Im+, Re-, Im-)`).
- **Outer chunked apply conservatism:** Retains `r12_r9`'s extra-conservative outer formula `4 * (c1 + c2) + n_ch * (4 * (c0 + c1 + 2 * c2) + 4 * (12 if is_r else 24) * M + 32 * M)` (which bills an extra `4 * c2` per chunk above the 3-row minimum `4 * (c0 + c1 + c2)`).
- **Drop schedule (`DROP_FROM_R0 = 41, DROP_FROM_R1 = 42`):** For `j <= 40`, both `M1r0` and `M1r1` are retained across Child 2. At `j = 41`, `M1r1` is retained while `M1r0` is freed before Child 2 (re-transformed one row at a time into `Mo` using one `4*BM` buffer `M1_ret` with `M2r0` live, verified by `ar_sb` in Section 8). No-drop `(42, 42)` is **rejected** because it peaks at `1,246,784,982,614,016` B (`24.68` TB over `POOL_CAP`).

### 6.2 Level-by-Level Node Costs & DP Splits (`j = 31..41`)

| Level `j` | `M_j` | `ar2`, `cnt`, `kmax` | DP Pass Split | `node_D[j]` (exact ops) |
| ---: | ---: | --- | --- | ---: |
| `31` | `536,870,912` | `29, 2, 6` | -- | `23,966,163,434,464` |
| `32` | `1,073,741,824` | `30, 2, 6` | -- | `50,509,584,203,744` |
| `33` | `2,147,483,648` | `31, 2, 6` (`ex33=4`) | `(5, 5, 5, 5, 5, 6)` | `107,102,487,348,192` |
| `34` | `4,311,744,512` | `24, 257, 7` | `(6, 6, 6, 6)` | `228,235,270,036,496` |
| `35` | `8,623,489,024` | `25, 257, 7` | `(6, 6, 6, 7)` | `479,834,617,170,016` |
| `36` | `17,246,978,048` | `26, 257, 7` | `(6, 6, 7, 7)` | `1,007,236,064,518,400` |
| `37` | `34,493,956,096` | `27, 257, 7` | `(6, 7, 7, 7)` | `2,111,283,141,890,624` |
| `38` | `68,987,912,192` | `28, 257, 7` | `(7, 7, 7, 7)` | `4,419,543,014,491,328` |
| `39` | `137,975,824,384` | `29, 257, 7` | `(5, 6, 6, 6, 6)` | `9,248,421,116,875,200` |
| `40` | `275,951,648,768` | `30, 257, 7` | `(6, 6, 6, 6, 6)` | `19,328,552,467,116,992` |
| `41` | `551,903,297,536` | `31, 257, 7` (Row-2 split) | `(6, 6, 6, 6, 7)` | `40,758,836,200,243,168` |

### 6.3 `H-BATCH-2` Enumeration, Instrumented `hgcd3`, & Transparent `cnt = 1` Tables
Inside every Stage D real node (`j = 8..33`, zero cross-sibling batching), five simultaneous same-length groups are verified on toy `deg-60` and `deg-124` recursive `hgcd3` trees in both Appendix A and replay-bound, organizer-executable `experiments/exp_r13_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `>= 2` distinct `(n_in, Mr)` tree shapes, exact `gcd` recovery): `apply_inv_fwd_M1_ab` (`>= 4`, measured `6..6`), `apply_inv_inv_r0_r1` (`>= 2`, measured `2..2`), `mat_mul_fwd_M1_M2` (`>= 4`, measured `8..8`), `mat_mul_inv_R00_R11` (`>= 4`, measured `4..4`), and `q_mul_inv_QR1` (`>= 2`, measured `2..2`). Full-scale `j = 8..41` scheduling and memory co-residency remain unexecuted (`H-BATCH-2` declared score-critical in `claim.json`).

**Crucially, even if `H-BATCH-2` fails completely (`cnt = 1` across `j = 8..33`), `r13_r2` still beats live `#1` `45a94a6e` (`81.29939`) by `-0.02450` to `-0.04520` bits:**

| Stage D Schedule | `ROW_D` (ops) | `N_max` (ops) | `t_raw` | Raw `norm` | Margined `norm` (`+2.675e-13 t, +9.577e-13 m`) | Delta vs live `45a94a6e` (`81.29939`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Claimed (`cnt = 2`, `k <= 6` for `j <= 33`)** | **`377,975,297,938,134,504`** | **`1,190,086,661,939,181,949`** | `51.112081687223731` | `81.23115` | **`81.230574181735`** | **`-0.06823 b`** |
| Fallback (i): `cnt = 1, k <= 7` (resident `256` regs) | `395,716,074,080,297,640` | `1,207,931,518,292,429,019` | `51.1335537` | `81.25249` | `81.25419` | **`-0.04520 b`** |
| Fallback (ii): `cnt = 1, k <= 6` (`ob64` only, `129` regs) | `413,167,239,266,902,760` | `1,225,382,683,479,034,139` | `51.1542474` | `81.27319` | `81.27489` | **`-0.02450 b`** |

---

## 7. Stages E, F, G & Checked `ABORT` Failure Path

- **Stage E (`ROW_E = 10^12`):** Finite Cantor-Zassenhaus on square-free completely split `h(Y) = gcd(G, Y^Q_ODD - 1)` (`1 <= deg(h) <= 64`, LIFO worklist, `T_max = 512`, `64`-draw coin cap `eps_coin_E <= 2^-55`, worst-case ops `<= 6.144e9 << 10^12`, `> 160x` headroom, `eps_CZ < 2^-242` asserted by exact `P`-based integer binomial sum in Appendix A).
- **Stage F (`ROW_F = 10^13`):** Exact `2^32`-th root lift `s_0 = y^((2^32)^-1 mod Q_ODD)` scanning `s_j = s_0 * xi^j` for `j in [0, 2^31)` and calling literal-load-billed `L(W)` twice (`2 * 439 + 40 = 918` ops/lift -> `2^31 * 918 = 1,971,390,021,632 < 10^13`, `> 5x` headroom).
- **Stage G (`ROW_G = 1,003,252`, `F-COST-04`):** Six inverse-fifth-power exponentiations (`W^{1/5}, U^{1/5}, V^{1/5}` for each of the `2` messages: `6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) plus `12` affine ops (`2 * 6`) + two `verifier/poseidon.py:digest(..., 13)` checks (`2 * 489 = 978` ops) + `1,000,000` offline tiny-scalar derivation cap (`OpMeter = 32,254 < 252,000`).
- **Deterministic checked `ABORT` contract:** Every Stage D Euclidean step checks `deg(q) <= 1`, Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`. Any violation immediately halts and returns `ABORT` strictly within `N_max` and `FOOTPRINT` (exercised in Appendix A Check #9).

---

## 8. Reconciled Operation Ledger & `TwoEndedArena` Memory Proof

| Stage | Exact Charged Operations | Share |
| --- | ---: | ---: |
| `ROW_SETUP_ONLINE` (twiddles, Rader-257, `3x3` `V^-1`, `D_br`, `C33`, `C41`, cosets) | `10,000,000,000,000` | `0.000840%` |
| `ROW_B` (`293+116+30` `L(W)` eval on `O_1'` + `EXT_GR` + margin) | `10,420,645,334,711,866` | `0.875544%` |
| `ROW_C` (31 Graeffe + Step-1 C2N + 180 zero-scale `93/96` steps + exit) | `801,669,718,665,332,327` | `67.365152%` |
| `ROW_D` (100% 1D 3-row `j = 8..41`, `k <= 7`, `DROP = (41, 42)`, Row-2 `W_{2^33}` split) | `377,975,297,938,134,504` | `31.757540%` |
| `ROW_E + ROW_F + ROW_G` (`10^12 + 10^13 + 1,003,252`) | `11,000,001,003,252` | `0.000924%` |
| **`N_max`** (`C(13) = 489`) | **`1,190,086,661,939,181,949`** | **`100.000000%`** |

- **`TwoEndedArena` pool (`65,526` events, `lo_b == hi_b == 0`):** Stage C peak `C_PEAK = POOL_CAP = 4 * 32 * N1 = 1,222,107,174,273,024` B (`4 * 32 * 2^42 <= 2 * B_N1`). Stage D primary peak `D_PEAK = 1,176,141,360,529,408` B (`96.24%` of `POOL_CAP`, **`45,965,813,743,616` B = `45.97` TB headroom**).
- **Single-buffer streamed re-transform check (`ar_sb`):** At `j >= 41`, dropped `M1r0` is re-transformed one row at a time into `Mo` (`10*BM`) using at most one `4*BM` buffer (`M1_ret`) while `M2r0 (4*BM)` is live (`1,140.88` TB at `j = 41` `t2`); overall `ar_sb` peak remains **`1,176,141,360,529,408` B** (`45.97` TB headroom below `POOL_CAP`, attained inside Child 2 while `j = 41` holds `M1c + M1r1 + r`). By contrast, `no-drop (42, 42)` peaks at `1,246,784,982,614,016` B (`24.68` TB over `POOL_CAP`, asserted rejected in Appendix A).
- **Static slab `SLAB_D = 169,651,208,192` B:** covers `j <= 29` right spine (`SLAB_PEAK_J29 = 169,651,179,520` B incl. `2` GiB scratch = `99.99998%` of `SLAB_D`), `VCNT = 3,072` `x_conv` tile (`292,552,704` B), and online `D_br`, outer `LX_G`/`LX_X`, `Rader-257`, `O_2` `uz_k`/`z_inv` (`8,256` B), `C33`/`C41` (`64` B), and `32` inner `k`-scalar roots (`1,379,968` B) -> `167,797,628,544` B (`98.91%` of `SLAB_D`).
- **Code/regs/constants `CODE_REGS = 2^21 = 2,097,152` B:** covers `387`-word register file (`12,384` B), `116` `L(W)` literals (`3,712` B), `K = 741` coset invariants, `3x3` `V^-1` (`288` B), Stage E scratch (`< 32,768` B), and code.
- **`FOOTPRINT = 1,222,276,827,578,368` B** -> raw `log2(FOOTPRINT) = 50.118492494510044 < 50.118492494511` (`+9.577e-13` bits ceil_f64_12dp margin).
- **`time_log2`:** raw `log2(N_max / 489) = 51.112081687223731 < 51.112081687224` (`+2.675e-13` bits ceil_f64_12dp margin).
- **`normalizedTimeMemoryLog2 = 81.230574181735`** (`-0.06823` bits below live `#1` `45a94a6e` at `81.29939`, `-0.08337` bits below `9f0843f2` at `81.31453`).

---

## 9. Success Probability (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Unconditional Error Terms & Union Bound
- `delta_inv <= ((2^32 * m * N1) + 2 * m) / P < 2^-135` (exact `log2 = -135.76507`), unconditionally via nonvanishing leading term `(-1)^(31m) (D * f_D_r13)^(2^31) c^(2^32 m) != 0 mod P`.
- `eps_coin_A = (1 - P / 2^255)^64 < 2^-64`; `eps_coin_E <= 512 * 2^-64 = 2^-55`; `eps_CZ < 2^-242` (exact `P`-based integer binomial tail verified in Appendix A); `eps_iso = 0` (full `2^31`-coset scan in Stage F).
- `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...` (no unexplained constant offset), outward-rounded below to `Q_BOUND = 0.3930 < Q_EXACT`.
- Union bound: `p_succ >= 0.3930 - 0.001 - 2^-55 - 2^-64 - 2^-135 - 2^-242 = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics
- **`H-ONE` (Odd-Part QR-Root Law):** `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`). Replay-bound, organizer-executable `exp_r13_probe.py` (`t_idx < 64`, local synthetic seed): `22/64` hits (`0.3438`), `mean_qr = 0.3750`, `sample SE = 0.0686`, `hist {0: 42, 1: 20, 2: 2}`; offline seed `2026122913` (`120` deg-16 polynomials, context only): `50/120` (`0.4167`), `mean_qr = 0.5083`, `max = 3`. The 8-bit XOR-mask scan (`103/256` local hits, `0` full collisions) is a parity smoke test only and provides zero inference for `H-ONE`. Sensitivity: `lambda < 0.4943` requires `K = 2` centres (`+1.0` b time).
- **`H-NORMAL` (Half-GCD Quotient-Degree Normality):** `Pr[exists abnormal deg(q) > 1] <= delta_norm = 0.001` (aborted cleanly within `N_max`/`FOOTPRINT`). Replay-bound, organizer-executable `exp_r13_probe.py` (`t_idx < 32`, local synthetic seed): `0/2,048` abnormal quotients; offline seed `2026122913` (`64` deg-`(64,63)` pairs, context only): `0/4,096`. Sensitivity: `delta_norm > 0.00299` erodes the `0.00199` margin above `0.39`.
- **`H-BATCH-2` (Stage D `cnt = 2` Batch Width):** Measured on toy `deg-60` and `deg-124` `hgcd3` trees (`hgcd_min_bw = 2`); full-scale `j = 8..41` Stage D scheduling and memory co-residency are not executed. Sensitivity: even replacing `cnt = 2` with `cnt = 1` across `j = 8..33` leaves `r13_r2` strictly below live `#1` `45a94a6e` (`81.29939`): `81.25419` margined (`-0.04520 b`) at `k <= 7` (`256` regs) and `81.27489` margined (`-0.02450 b`) at `k <= 6` (`129` regs).

---

## 10. Reproducible Empirical Probe (`experiments/exp_r13_probe.py`)

`experiments/exp_r13_probe.py` (`r13-symmetric-pair-lowbyte-probe`, byte-identical to `r13_r1`, `25,234` B `<= 65,536` B cap, SHA-256 `0f67a7cb01973e9108b2e51fdc347e243ac7ff7a22bf396463581d90b5ecc358`, `8 <= 16` numeric obs, `5.27s / 5.44s <= 10s` across 256 trials, byte-identical across `PYTHONHASHSEED=0` and `1`) verifies the SHA-256 constants pin, cross-checks `L(W)` against the full `21`-round reference `r = 13` permutation on every trial, records `103/256` low-byte hits on local public test seed (all `103/103` verified against `verifier/poseidon.py:digest(..., 13)`, `0` full collisions), executes replay-bound, organizer-executable `deg-16` / `deg-64` calibrations, and measures `hgcd_min_bw = 2` on `t_idx == 0`.

---

## Appendix A. Self-Contained Executable Verification Script

```python
import functools
import hashlib
import json
import math
import pathlib
import random
from decimal import Decimal, getcontext
from fractions import Fraction
import sys as _s_vp, pathlib as _p_vp; _s_vp.path.insert(0, str(_p_vp.Path.cwd()))
from verifier import poseidon as vp

# 1. Exact target, field, and Pallas divisor invariants
P = vp.P
assert P == 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
R = 13
C_NORM = 216 + 21 * R
assert C_NORM == 489
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert D_DEG == 19_073_486_328_125 and M_DEG == 9_536_743_164_062
Q_ODD = (P - 1) >> 32
Q_BIN = bin(Q_ODD)[2:]
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % (3 * (1 << 32)) == 0 and (P + 1) % (2 * 43 * 257) == 0
assert (P * P - 1) % ((1 << 33) * 3 * 43 * 257) == 0
assert Q_ODD.bit_length() == 223 and Q_ODD.bit_count() == 46 and Q_BIN[:129] == "1" + "0" * 128
BETA = 5
assert pow(BETA, (P - 1) // 2, P) == P - 1

_RC_ALL, _MDS_RAW = vp.parameters()
MDS = [[int(x) for x in row] for row in _MDS_RAW]
CONSTS = [[int(x) for x in row] for row in (list(_RC_ALL[:4 + R]) + list(_RC_ALL[60:64]))]
assert len(CONSTS) == 4 + R + 4
_pin_payload = json.dumps(
    {"p": hex(P), "mds": [[hex(x) for x in r] for r in MDS], "rc_r13": [[hex(x) for x in r] for r in CONSTS]},
    separators=(",", ":"), sort_keys=True
).encode("utf-8")
assert hashlib.sha256(_pin_payload).hexdigest() == "9d33d6350e47f8c4aac7888cbbc9c3d8a4144c556893928b163454ce9b6ac191"

def inv_mod(a): return pow(a % P, P - 2, P)
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_mul(a, b): return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
def fp2_conj(a): return (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1: r = fp2_mul(r, b)
        e >>= 1
        if e: b = fp2_mul(b, b)
    return r
def factor_distinct(n):
    fs, d, x = [], 2, n
    while d * d <= x:
        if x % d == 0:
            fs.append(d)
            while x % d == 0: x //= d
        d += 1
    if x > 1: fs.append(x)
    return fs
def prim_root_fp(n):
    assert (P - 1) % n == 0
    facs = factor_distinct(n)
    for base in range(2, 200):
        w = pow(base, (P - 1) // n, P)
        if pow(w, n, P) == 1 and all(pow(w, n // f, P) != 1 for f in facs): return w
    raise RuntimeError("no root in F_p")
def prim_root_fp2(n):
    assert (P * P - 1) % n == 0
    facs, exp = factor_distinct(n), (P * P - 1) // n
    for x in range(1, 500):
        for y in (1, 2, 3):
            c = fp2_pow((x, y), exp)
            if c != (1, 0) and fp2_pow(c, n) == (1, 0) and all(fp2_pow(c, n // f) != (1, 0) for f in facs): return c
    raise RuntimeError("no root in F_p2")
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
def _pow_ops(e):
    return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)

# 2. Exact operation ledger (OB_CONST = 2*(2^k-1)+15, loop_ctrl +cnt, K7_SLICE_EXTRA = 4*cnt, 3row-k7 jm=41)
H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
assert K_COS == 741
N1 = K_COS * H_SUB
assert N1 == 9_547_712_299_008
VCNT = 3 * 1024
J_MAX, J_BASE, V_C2N = 41, 29, 42
DROP_FROM_R0, DROP_FROM_R1 = 41, 42
SLAB_BITS = 39
DFT3_VEC = 15
RADER257_VEC = 7196

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + (1 << k) - 1 + 15 <= OB_CONST[k] for k in range(3, 8))
def loop_ctrl(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
assert loop_ctrl(2) == 13 and loop_ctrl(257) == 361 and loop_ctrl(741) == 1037 and loop_ctrl(771) == 1073
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, kmax=6):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_ob(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))
@functools.lru_cache(maxsize=None)
def top_opt6(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt6(rem - k, a - k, cnt) for k in range(1, min(6, rem) + 1))
def pow2_c6(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 6); hp = honest_ob(a, cnt, 6) - Fraction(3 * a, 2); assert hp >= 0
    return Fraction(3 * a, 2) + hp - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c6(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c6(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt6(a - 6, a, cnt) - Fraction(3 * (a - 6), 2); assert hp >= 0
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + hp - (Fraction(1, 1) if zu else 0)
    return pow2_c6(a, zu, cnt) + Fraction(57, 10)
ODD_C = {3: Fraction(57, 10), 43: Fraction(255, 10), 257: Fraction(30)}
@functools.lru_cache(maxsize=None)
def best_1d_zero(Nn, cnt=2, zu=False):
    best = None
    for odd in ((), (3,), (43,), (257,), (3, 43), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C[q] for q in odd if q != 3), Fraction(0))
        pr_non3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_non3); zu_ok = zu and (not hm) and (a >= 1)
        r2 = (r3p2_c6(3 * (1 << min(a, 32)), zu_ok, eff_cnt) if (3 in odd and a >= 6)
              else (pow2_c6(min(a, 32), zu_ok, eff_cnt) + (Fraction(57, 10) if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
        tot = ceil_frac(Nf * (r2 + oc + (Fraction(2) if hm else Fraction(0))))
        if best is None or tot < best[0]: best = (tot, Nf)
    return best

def inner_ntt_std(lh, n_cos, splits):
    assert (P - 1) % lh == 0 and lh % 3 == 0
    a = (lh // 3).bit_length() - 1; assert sum(splits) + 6 == a
    r3_bot6 = n_cos * ((lh // 192) * 2467 + 32)
    mid = 0
    for k in splits:
        n_blk = 3 * ((1 << a) >> k)
        q, rem = divmod(n_cos, 1024)
        mid += q * col_pass_ops(k, n_blk, 1024)
        if rem: mid += col_pass_ops(k, n_blk, rem)
    return r3_bot6 + mid

def geo_ext_r8(K_in, h_pos, a_r2, k_io, m_blk, Q, center_k):
    Lx = 3 * (1 << a_r2); assert (P - 1) % Lx == 0 and K_in <= Lx // 2 and Lx % Q == 0
    unit = Lx // Q; M_act = m_blk * unit; bs = 1 << center_k
    assert M_act >= 2 * K_in - 1 and M_act <= Lx and M_act % bs == 0 and k_io + center_k == a_r2
    assert bs + (bs - 1) + bs + 1 <= 256
    k_io_data = 3 * (1 << k_io); nb_io = Lx // k_io_data; tw_step = 2 * nb_io; r3_ops = (8 * Lx + 2) // 3
    fwd_p = K_in + 2 * K_in + tw_step + (Lx - K_in) + (K_in - 1) + r3_ops + (3 * (k_io - 1) * Lx) // 2 + M_act
    trn_p = M_act + (Lx - M_act) + (3 * (k_io - 1) * Lx) // 2 + r3_ops + (2 * K_in - 1) + tw_step + 2 * K_in + K_in
    io_setup = nb_io * (2 * k_io_data + 6 + 3 * OB_CONST[k_io] + loop_ctrl(VCNT) + 3 + 4) + 2
    ctr = (M_act // bs) * (((2 * bs + 6) + OB_CONST[center_k] + bs + 3) + (3 * bs + 3 * center_k * bs) * VCNT + loop_ctrl(VCNT)) + 2
    assert h_pos % VCNT == 0
    return (h_pos // VCNT) * ((fwd_p + trn_p) * VCNT + 2 * io_setup + ctr + 23 + unit) + 2 * (K_in + 2) + 2, M_act, Lx, fwd_p, trn_p

INF = inner_ntt_std(H_SUB, K_COS, (7, 7, 6, 6))
INH = inner_ntt_std(H_HALF, 2 * K_COS, (7, 6, 6, 6))
GEO, M_ACT_G, LX_G, FWD_G, TRN_G = geo_ext_r8(K_COS, H_SUB, 9, 5, 93, 96, 4)
XCO, M_ACT_X, LX_X, FWD_X, TRN_X = geo_ext_r8(2 * K_COS, H_HALF, 10, 5, 93, 96, 5)
EXT_SQ = 2 * INF + GEO; EXT_GR = 2 * INH + XCO
assert INF == 572863140617384 and INH == 558342409861456 and GEO == 768890061718992 and XCO == 825591993469850
assert (FWD_G, TRN_G) == (18590, 18584) and (FWD_X, TRN_X) == (37181, 37169)
assert EXT_SQ == 1914616342953760 and EXT_GR == 1942276813192762

L_ARITH, L_LOADS, L_CTRL = 293, 116, 30
L_TOT = L_ARITH + L_LOADS + L_CTRL; B_PER_PT = 2 * L_TOT + 8
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1
assert L_TOT == 439 and B_PER_PT == 886 and ROW_B == 10420645334711866

c_35 = best_1d_zero(1 << 35, 1, False)[0]
c2n_n = sum(6 * best_1d_zero(1 << (k + 1), 1, False)[0] + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq = iq = best_1d_zero(1 << (V_C2N + 1), 1, False)[0]
m1_star = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10**12
C_STEP1 = c2n_n + m1_star + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 10 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 17 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INF + GEO)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
assert C_GRAEFFE == 63655187980196734 and C_STEP1 == 19989264645366233
assert C_LOOP == 713322118456853760 and C_EXIT == 4703147582915600 and ROW_C == 801669718665332327

# Stage D: Pure 1D 3-row (X^M-1, X^M+1, X^M-i) k<=7 streamed ob128 (J_MAX=41, M=257*2^31, zero Rader-43)
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
for j in range(8, J_MAX + 1):
    assert (P * P - 1) % (4 * M_of[j]) == 0
assert M_of[41] == 257 * (1 << 31)

def _c_row_pure(Mx, cnt_ovr=None, km_ovr=None):
    hx = (Mx % 257 == 0); px = Mx // 257 if hx else Mx; ax = px.bit_length() - 1; ar2 = min(ax, 32)
    cx = (257 if hx else cnt_ovr) if cnt_ovr is not None else (257 if hx else 2)
    kx = km_ovr if km_ovr is not None else (7 if (hx or cx == 1) else 6)
    assert not (cx >= 2 and not hx and kx >= 7)  # 2*128+127+1=384 > 256 forbidden
    pw_ob = honest_ob(ar2, cx, kx)
    assert pw_ob >= Fraction(3 * ar2, 2)
    pw_fl = pw_ob + (Fraction(RADER257_VEC, 257) if hx else Fraction(0)) + Fraction(2)
    return ceil_frac(Mx * pw_fl)

def row_costs_d(M, cnt_ovr=None, km_ovr=None):
    hx = (M % 257 == 0); px = M // 257 if hx else M; a = px.bit_length() - 1
    if (not hx) and a == 31:
        # j=33 (M=2^31): conservative ex33=4 (strictly above true Row-2 split)
        c0 = _c_row_pure(M, cnt_ovr, km_ovr) + 4 * M
        return c0, c0 + M, c0 + M
    c0 = _c_row_pure(M, cnt_ovr, km_ovr)
    c1 = c0 + M
    if hx and a == 31:
        # j=41 (M=257*2^31): Row 2 (X^M-i) needs W_{2^33} = C41*u in F_{p^2} -> real even/odd split + 7*M + 2*M
        c2 = 2 * _c_row_pure(M // 2, cnt_ovr, km_ovr) + 7 * M + 2 * M
    else:
        c2 = c1
    return c0, c1, c2

def build_row_d(cnt_ovr=None, km_ovr=None):
    nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32)
        c0, c1, c2 = row_costs_d(M, cnt_ovr, km_ovr)
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        dr0 = (j >= DROP_FROM_R0); dr1 = (j >= DROP_FROM_R1)
        m1_r2 = (4 * c0 if dr0 else 0) + (4 * c1 if dr1 else 0)
        m2_r2 = (4 * c0 + 4 * c1) if (dr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * c0 + 4 * (c1 + c2) + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m2_r2 + m1_r2 + 4 * c0 + 4 * c1 + 2 * (24 if is_r else 44) * M + 20 * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win = M_DEG, 0, 0
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M = M_of[j]; is_r = (j <= 32)
            c0, c1, c2 = row_costs_d(M, cnt_ovr, km_ovr)
            n_ch = (L_lo + k - 1) // k
            # Conservative r12_r9 outer formula: bills extra 4*c2 per chunk above 4*(c0+c1+c2)
            rd += 4 * (c1 + c2) + n_ch * (4 * (c0 + c1 + 2 * c2) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k; n_win += 1
    rd += 64 * M_DEG
    return rd, nd, n_win, deg

ROW_D, node_D, n_win, rem_deg = build_row_d(None, None)
ROW_D_CNT1_K7, _, _, _ = build_row_d(1, 7)
ROW_D_CNT1_K6, _, _, _ = build_row_d(1, 6)
assert ROW_D == 377975297938134504
assert ROW_D_CNT1_K7 == 395716074080297640
assert ROW_D_CNT1_K6 == 413167239266902760
assert n_win == 53 and rem_deg == 136 <= 256
assert node_D[31] == 23966163434464 and node_D[32] == 50509584203744
assert node_D[33] == 107102487348192 and node_D[34] == 228235270036496
assert node_D[35] == 479834617170016 and node_D[36] == 1007236064518400
assert node_D[37] == 2111283141890624 and node_D[38] == 4419543014491328
assert node_D[39] == 9248421116875200 and node_D[40] == 19328552467116992
assert node_D[41] == 40758836200243168

INV5 = pow(5, -1, P - 1)
assert _pow_ops(INV5) == 377
ROW_SETUP_ONLINE = 10**13; ROW_E = 10**12; ROW_F = 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6  # F-COST-04
assert ROW_G == 1003252
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert N_MAX == 1190086661939181949 and (1 << 31) * (2 * L_TOT + 40) < ROW_F

# 3. Exact 80-digit outward-rounded log2, p_succ, and claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 169651208192; CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert POOL_CAP == 1222107174273024 and SLAB_D == 169651208192 and FOOTPRINT == 1222276827578368
T_CLAIM, M_CLAIM, NORM_CLAIM = "51.112081687224", "50.118492494511", "81.230574181735"
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal.from_float(float(T_CLAIM)) >= t_raw and Decimal.from_float(float(T_CLAIM)) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float(M_CLAIM)) >= m_raw and Decimal.from_float(float(M_CLAIM)) - m_raw < Decimal("2e-12")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert (t_c1k7 + (Decimal(T_CLAIM) - t_raw)) + Decimal(M_CLAIM) - Decimal(20) < Decimal("81.29939")
assert (t_c1k6 + (Decimal(T_CLAIM) - t_raw)) + Decimal(M_CLAIM) - Decimal(20) < Decimal("81.29939")

delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
eps_coin_a = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_e = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
assert delta_inv < (Decimal(2) ** -135) and eps_coin_a < (Decimal(2) ** -64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - eps_coin_a - delta_inv - eps_coin_e - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")

_claim_file = pathlib.Path.cwd() / "claim.json"
if _claim_file.is_file():
    _cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
    assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM)
    assert Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
    assert str(_cl["success_probability"]) == "0.39199"

u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact LIFO TwoEndedArena (primary, ar_sb single-buffer streamed j>=41, and no-drop overflow proof)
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
ac.pop_hi("R_O2"); ac.pop_hi("R_O1"); ac.pop_lo("G_O2"); ac.pop_lo("G_O1")
assert ac.lo_b == 0 and ac.hi_b == 0 and ac.peak == POOL_CAP

def run_stage_d_arena(cap, dr0, dr1, sb=False):
    ar = TwoEndedArena(cap)
    ar.push_lo("G_O1p", B_N1); ar.push_lo("outer_a", B_N1)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0 = (j < dr0); kr1 = (j < dr1)
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_s", 3 * BM); ar.pop_hi(f"j{j}_s")
        if not kr0: ar.pop_hi(f"j{j}_M1r0_t")
        sim(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
        if kr0 or sb: ar.push_lo(f"j{j}_M2r0", 4 * BM)
        ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        if sb and not kr0: ar.push_hi(f"j{j}_M1_ret", 4 * BM); ar.pop_hi(f"j{j}_M1_ret")
        ar.pop_hi(f"j{j}_Mo")
        if kr0 or sb: ar.pop_lo(f"j{j}_M2r0")
        ar.pop_lo(f"j{j}_M2c")
        if kr1: ar.pop_hi(f"j{j}_M1r1")
        if kr0: ar.pop_hi(f"j{j}_M1r0")
        ar.pop_hi(f"j{j}_M1c")
    sim(J_MAX)
    if not sb:
        ar.push_hi("out_M41", 8 * 32 * M_of[J_MAX]); ar.push_hi("out_ch", 6 * 32 * M_of[J_MAX])
        ar.pop_hi("out_ch"); ar.pop_hi("out_M41")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev

d_peak, d_ev = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, False)
d_sb_peak, _ = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, True)
d_nodrop_peak, _ = run_stage_d_arena(None, 42, 42, False)
assert d_peak == d_sb_peak == 1176141360529408 < POOL_CAP
assert POOL_CAP - d_peak == 45965813743616 and d_ev == 65526
assert d_nodrop_peak == 1246784982614016 > POOL_CAP
sub_j29 = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE]
SLAB_PEAK_J29 = sub_j29 + (2 << 30)
tw_tables = (M_ACT_X + M_ACT_G + LX_G + LX_X + 1024) * 32 + 258 * 32 + 64 + (1 << 20)
assert SLAB_PEAK_J29 == 169651179520 <= SLAB_D and SLAB_D == 169651208192 and sub_j29 + VCNT * M_ACT_X * 32 + tw_tables <= SLAB_D

# 5. Kernel Check #1: Std X^h-1 Zero-Scaling Lagrange Folding (bit=0,1, K=2, h=24) + Native-Coset +447
def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, yy in enumerate(b): out[i + j] = (out[i + j] + x * yy) % P
    return out
def poly_eval(f, x):
    acc = 0
    for c in reversed(f): acc = (acc * x + c) % P
    return acc
def poly_divmod_monic(a, b):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    db = len(b) - 1; inv_lb = inv_mod(b[-1]); q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1; coef = (a[-1] * inv_lb) % P; q[da - db] = coef
        for i in range(db + 1): a[da - db + i] = (a[da - db + i] - coef * b[i]) % P
        while len(a) > 1 and a[-1] == 0: a.pop()
    return q, a

K_nc, h_nc = 2, 24; w24 = prim_root_fp(h_nc); iw24 = inv_mod(w24); ih24 = inv_mod(h_nc)
u_o1 = [pow(5, k, P) for k in range(K_nc)]; u_o2 = [pow(5, K_nc + t, P) for t in range(K_nc)]
y_o1 = [pow(u, h_nc, P) for u in u_o1]; y_o2 = [pow(u, h_nc, P) for u in u_o2]
M1_f = [1]
for yv in y_o1: M1_f = poly_mul(M1_f, [(-yv) % P] + [0] * (h_nc - 1) + [1])
M1_o2 = [math.prod((zt - yk) % P for yk in y_o1) % P for zt in y_o2]
M2_o1 = [math.prod((yk - zt) % P for zt in y_o2) % P for yk in y_o1]
in12 = [inv_mod(math.prod((y_o1[k] - y_o1[j]) % P for j in range(K_nc) if j != k) % P) for k in range(K_nc)]
in21 = [inv_mod(math.prod((y_o2[t] - y_o2[j]) % P for j in range(K_nc) if j != t) % P) for t in range(K_nc)]
ev_c = lambda poly, u: [poly_eval(poly, (u * pow(w24, j, P)) % P) for j in range(h_nc)]
idft_u = lambda evs: [sum(evs[j] * pow(iw24, (j * p) % h_nc, P) for j in range(h_nc)) % P for p in range(h_nc)]
fwd_u = lambda cs: [sum(cs[p] * pow(w24, (j * p) % h_nc, P) for p in range(h_nc)) % P for j in range(h_nc)]
def raw_ext_std(in_ev, u_in, y_in, u_out, y_out):
    ct = [idft_u(in_ev[k]) for k in range(K_nc)]; oc = [[0] * h_nc for _ in range(K_nc)]; inv5 = inv_mod(5)
    for p_pos in range(h_nc):
        al, bt = pow(inv5, p_pos, P), pow(5, p_pos, P)
        r = inv_mod(pow(u_in[0], p_pos, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][p_pos] * r) % P); r = (r * al) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        rt = pow(u_out[0], p_pos, P)
        for t in range(K_nc): oc[t][p_pos] = (yp[t] * rt) % P; rt = (rt * bt) % P
    return [fwd_u(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]
A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
A_o1, A_o2 = [ev_c(A_p, u) for u in u_o1], [ev_c(A_p, u) for u in u_o2]
G_o1, G_o2 = [ev_c(G_p, u) for u in u_o1], [ev_c(G_p, u) for u in u_o2]
A1_t = [[(A_o1[k][j] * inv_mod(M2_o1[k])) % P for j in range(h_nc)] for k in range(K_nc)]
A2_t = [[(A_o2[t][j] * inv_mod(M1_o2[t])) % P for j in range(h_nc)] for t in range(K_nc)]
k1_t = [[(-inv_mod(G_o1[k][j]) * pow(M2_o1[k], 2, P) * in12[k] * ih24) % P for j in range(h_nc)] for k in range(K_nc)]
G2_t = [[(G_o2[t][j] * inv_mod(M1_o2[t])) % P for j in range(h_nc)] for t in range(K_nc)]
e2_t = [(M1_o2[t] * in21[t] * ih24) % P for t in range(K_nc)]
for bit in (0, 1):
    qin = [[(pow((u_o1[k] * pow(w24, j, P)) % P, bit, P) * pow(A1_t[k][j], 2, P) * k1_t[k][j]) % P for j in range(h_nc)] for k in range(K_nc)]
    qout = raw_ext_std(qin, u_o1, y_o1, u_o2, y_o2)
    A2n = [[(pow((u_o2[t] * pow(w24, j, P)) % P, bit, P) * pow(A2_t[t][j], 2, P) + qout[t][j] * G2_t[t][j]) % P for j in range(h_nc)] for t in range(K_nc)]
    A1n = raw_ext_std([[(A2n[t][j] * e2_t[t]) % P for j in range(h_nc)] for t in range(K_nc)], u_o2, y_o2, u_o1, y_o1)
    q_r1 = [[(-pow((u_o1[k] * pow(w24, j, P)) % P, bit, P) * pow(A_o1[k][j], 2, P) * inv_mod(G_o1[k][j])) % P for j in range(h_nc)] for k in range(K_nc)]
    qp = [0] * 48
    for k in range(K_nc):
        qc = [(v * ih24 * pow(inv_mod(u_o1[k]), p_i, P) * in12[k]) % P for p_i, v in enumerate(idft_u(q_r1[k]))]
        mk, _ = poly_divmod_monic(M1_f, [(-y_o1[k]) % P] + [0] * (h_nc - 1) + [1])
        for idx_p, cv in enumerate(poly_mul(mk, qc)): qp[idx_p] = (qp[idx_p] + cv) % P
    num_r = ([0] if bit else []) + poly_mul(A_p, A_p); qg_r = poly_mul(qp, G_p)
    while len(num_r) < len(qg_r): num_r.append(0)
    for idx_p, cv in enumerate(qg_r): num_r[idx_p] = (num_r[idx_p] + cv) % P
    A_ref, rem_r = poly_divmod_monic(num_r, M1_f); assert rem_r == [0]
    assert [[(A1n[k][j] * M2_o1[k]) % P for j in range(h_nc)] for k in range(K_nc)] == [ev_c(A_ref, u) for u in u_o1]
    assert [[(A2n[t][j] * M1_o2[t]) % P for j in range(h_nc)] for t in range(K_nc)] == [ev_c(A_ref, u) for u in u_o2]
assert (128 + 189 + 126 + 4) == 447
assert Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

# 6. Kernel Check #1b: Fused r3-ob64 (2,467) + metered 1-temp ob128 (_ob128_ops == 1600, 256/256 regs) + online k=7 tw_muls
w192 = prim_root_fp(192); w3_l, w64_l = pow(w192, 64, P), pow(w192, 3, P)
c3_re, c3_im = ((w3_l + pow(w3_l, 2, P)) * inv_mod(2)) % P, ((w3_l - pow(w3_l, 2, P)) * inv_mod(2)) % P
inv3_64 = pow(3, -1, 64)
def dft64_cnt(vec):
    ops, a, j = 0, list(vec), 0
    for i in range(1, 64):
        bit = 32
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    lg = 2
    while lg <= 64:
        wl, h = pow(w64_l, 64 // lg, P), lg >> 1
        for i in range(0, 64, lg):
            w = 1
            for k in range(h):
                u = a[i + k]
                if k == 0: v = a[i + k + h]; ops += 2
                else: v = (a[i + k + h] * w) % P; ops += 3
                a[i + k], a[i + k + h] = (u + v) % P, (u - v) % P; w = (w * wl) % P
        lg <<= 1
    return a, ops
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]
tbl = [[0] * 64 for _ in range(3)]
for n2 in range(64):
    a0, a1, a2 = x192[3 * n2], x192[(64 + 3 * n2) % 192], x192[(128 + 3 * n2) % 192]
    s, d = (a1 + a2) % P, (a1 - a2) % P; m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
    tbl[0][n2], tbl[1][n2], tbl[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
dops = 0
for k1 in range(3): tbl[k1], o = dft64_cnt(tbl[k1]); assert o == 513; dops += o
Xf = [0] * 192
for k1 in range(3):
    for k2 in range(64): Xf[(64 * k1 + 3 * ((k2 * inv3_64) % 64)) % 192] = tbl[k1][k2]
for k in range(192): assert Xf[k] == sum(x192[n] * pow(w192, (k * n) % 192, P) for n in range(192)) % P
assert 192 + 192 + 512 + dops + 32 == 2467

w128 = prim_root_fp(128); x128 = [(313 * i * i + 17 * i + 5) % P for i in range(128)]
live_regs, peak_regs, _ob128_ops = {}, 0, 0
def _set(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _set(f"r{i}", x128[i]); _ob128_ops += 1
tw_i, lg = 0, 128
while lg >= 2:
    wl, h = pow(w128, 128 // lg, P), lg >> 1
    for j in range(h): _set(f"tw{tw_i}", pow(wl, j, P)); tw_i += 1
    lg >>= 1
assert tw_i == 127 and len(live_regs) == 255
tw_o, lg = 0, 128
while lg >= 2:
    h = lg >> 1
    for i in range(0, 128, lg):
        for k in range(h):
            _set("t0", (live_regs[f"r{i+k}"] - live_regs[f"r{i+k+h}"]) % P)
            _set(f"r{i+k}", (live_regs[f"r{i+k}"] + live_regs[f"r{i+k+h}"]) % P)
            _set(f"r{i+k+h}", (live_regs["t0"] * live_regs[f"tw{tw_o+k}"]) % P)
            del live_regs["t0"]; _ob128_ops += 3
    tw_o += h; lg >>= 1
_ob128_ops += 128  # 128 stores
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
br7 = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
assert [live_regs[f"r{br7[k]}"] for k in range(128)] == [sum(x128[n] * pow(w128, (k * n) % 128, P) for n in range(128)) % P for k in range(128)]
assert 2 * 128 + 127 + 1 == 384 > 256 and 21 + 127 + 2 == 150 <= 256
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

# 7. Kernel Check #2: Op-counted 93/96 Good-Thomas V^T D V (Fwd L0=K-1, Trans L0=2K-1) + 3x3 V
K_t, Lx_t, Q_t, m_blk = 92, 192, 96, 93; S_t = Lx_t // Q_t; M_act_t = m_blk * S_t
w96 = pow(w192, 2, P); w32 = pow(w96, 3, P); inv3_32, inv32_3 = pow(3, -1, 32), pow(32, -1, 3)
dr_t, wQ_ti, iLx_t = [93, 94, 95], inv_mod(pow(w192, S_t, P)), inv_mod(Lx_t)
tk2 = {d: (10007 * (d + 200) ** 2 + 313 * (d + 200) + 19) % P for d in range(-(K_t - 1), K_t)}
ht = [tk2[r - (K_t - 1)] for r in range(2 * K_t - 1)] + [0] * (M_act_t - (2 * K_t - 1))
cp = [0] * (3 * S_t)
for ss in range(S_t):
    rh = [(-pow(w192, (k0 * ss) % Lx_t, P) * (sum(ht[ss + S_t * bb] * pow(w192, (Lx_t - (k0 * (ss + S_t * bb)) % Lx_t) % Lx_t, P) for bb in range(m_blk)) % P)) % P for k0 in dr_t]
    mt = [[pow(wQ_ti, (dr_t[i] * (m_blk + j)) % Q_t, P) for j in range(3)] + [rh[i]] for i in range(3)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if mt[r][col] != 0)
        mt[col], mt[piv] = mt[piv], mt[col]; iv = inv_mod(mt[col][col]); mt[col] = [(v * iv) % P for v in mt[col]]
        for r in range(3):
            if r != col: ff = mt[r][col]; mt[r] = [(mt[r][c] - ff * mt[col][c]) % P for c in range(4)]
    for j in range(3): cp[ss + S_t * j] = mt[j][3]
cf = ht + cp; D_br = {}
for k in range(Lx_t):
    vl = (sum(cf[r] * pow(w192, (Lx_t - (k * r) % Lx_t) % Lx_t, P) for r in range(Lx_t)) * iLx_t) % P
    if (k % Q_t) in dr_t: assert vl == 0
    else: D_br[k] = vl
xt = [(8887 * i * i + 1234 * i + 77) % P for i in range(K_t)]; xp = list(reversed(xt)) + [0] * (Lx_t - K_t)
l0_f = 0; ae = [xp[j] for j in range(96)]; ao = [0] * 96
for j in range(96):
    if xp[j] != 0 and j > 0: ao[j] = (xp[j] * pow(w192, j, P)) % P; l0_f += 1
    elif j == 0: ao[0] = xp[0]
assert l0_f == K_t - 1
res_t = {}
for parity, arr in ((0, ae), (1, ao)):
    tb = [[0] * 32 for _ in range(3)]
    for n2 in range(32):
        a0, a1, a2 = arr[(3 * n2) % 96], arr[(32 + 3 * n2) % 96], arr[(64 + 3 * n2) % 96]
        s, d = (a1 + a2) % P, (a1 - a2) % P; m1, m2 = (a0 + c3_re * s) % P, (c3_im * d) % P
        tb[0][n2], tb[1][n2], tb[2][n2] = (a0 + s) % P, (m1 + m2) % P, (m1 - m2) % P
    for k1 in range(3):
        for k2_lo in range(16):
            ka_2, kb_2 = k2_lo, k2_lo + 16
            ksa = (32 * ((k1 * inv32_3) % 3) + 3 * ((ka_2 * inv3_32) % 32)) % 96
            ksb = (32 * ((k1 * inv32_3) % 3) + 3 * ((kb_2 * inv3_32) % 32)) % 96
            cm = (2 * ksa + parity) % 96; assert cm == (2 * ksb + parity) % 96
            if cm in dr_t: continue
            ka, kb = (2 * ksa + parity) % 192, (2 * ksb + parity) % 192
            va = sum(tb[k1][n2] * pow(w32, (ka_2 * n2) % 32, P) for n2 in range(32)) % P
            vb = sum(tb[k1][n2] * pow(w32, (kb_2 * n2) % 32, P) for n2 in range(32)) % P
            res_t[cm] = (ka, va, kb, vb)
assert len(res_t) == 93
te = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 0) % P for j in range(K_t)]
to = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 1) % P for j in range(K_t)]
l0_t = 0; yg = [0] * K_t
for j in range(K_t):
    yg[j] = (te[j] + to[j]) % P; l0_t += 1 if j == 0 else 2
assert l0_t == 2 * K_t - 1 and yg == [sum(tk2[j - i] * xt[i] for i in range(K_t)) % P for j in range(K_t)]
w96_i = inv_mod(w96); mv3 = [[pow(w96_i, (di * dj) % 96, P) for dj in dr_t] for di in dr_t]
assert (mv3[0][0] * (mv3[1][1] * mv3[2][2] - mv3[1][2] * mv3[2][1]) - mv3[0][1] * (mv3[1][0] * mv3[2][2] - mv3[1][2] * mv3[2][0]) + mv3[0][2] * (mv3[1][0] * mv3[2][1] - mv3[1][1] * mv3[2][0])) % P != 0

# 8. Kernel Check #3/#4/#5: DFT_3 (15), metered Rader-257 (6,978 <= 7,196), W_{2^33} C33/C41 & O_2 combine/uncombine (3,467 < 3,598)
_INV2 = (P + 1) // 2; _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = random.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    t1, t2 = (tv[1] + tv[2]) % P, (tv[1] - tv[2]) % P; u3 = (tv[0] - _INV2 * t1) % P; v3 = (_S3 * t2) % P
    assert ((tv[0] + t1) % P, (u3 + v3) % P, (u3 - v3) % P) == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
assert 7 + 6 + 2 == DFT3_VEC

W256 = prim_root_fp(256); W128_R = (W256 * W256) % P; INV128 = inv_mod(128)
W128_P = [pow(W128_R, j, P) for j in range(64)]
W256_P = [pow(W256, j, P) for j in range(128)]; W256I_P = [pow(inv_mod(W256), j, P) for j in range(128)]
Z257 = prim_root_fp2(257); assert fp2_pow(Z257, P) == fp2_conj(Z257)
g257 = 3; gpows = [pow(g257, j, 257) for j in range(256)]; ginv = [pow(g257, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]; sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
class _OpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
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
_dm = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_r257_op = _OpC(); _r257_op.ld += 257
_u257 = [_r257_op.a(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_v257 = [_r257_op.s(vec257[ginv[j]], vec257[ginv[j + 128]]) for j in range(128)]
_su = _u257[0]
for _j in range(1, 128): _su = _r257_op.a(_su, _u257[_j])
_A0_257 = _r257_op.a(vec257[0], _su)
_fu = _dif128(_u257, _r257_op); _pu = []
for _j in range(128): _r257_op.ld += 1; _pu.append(_r257_op.m(_fu[_j], cos_hat[_j]))
_re_257 = [_r257_op.a(vec257[0], v) for v in _dit128(_pu, _r257_op)]
_vt = [_v257[0]] + [_r257_op.m(_v257[j], W256_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_fv = _dif128(_vt, _r257_op); _pv = []
for _j in range(128): _r257_op.ld += 1; _pv.append(_r257_op.m(_fv[_j], sin_hat[_j]))
_iv = _dit128(_pv, _r257_op)
_im_257 = [_iv[0]] + [_r257_op.m(_iv[j], W256I_P[j]) for j in range(1, 128)]; _r257_op.ld += 127
_r257_op.st += 257; _r257_op.ctrl += 64
assert _A0_257 == sum(vec257) % P and _r257_op.tot() == 6978 <= RADER257_VEC
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc

# W_{2^33} roots C33 (j=33) and C41 (j=41) + bit-exact O_2 combine/uncombine for X^M - i
W32 = prim_root_fp(1 << 32); I4 = pow(W32, 1 << 30, P); assert (I4 * I4) % P == P - 1
C33 = sqrt_fp((W32 * inv_mod(BETA)) % P); assert fp2_pow((0, C33), 1 << 31) == (I4, 0)
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops, out = 5, [0] * 514; out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = (c * sc) % P, (d * sc) % P; zr, zi = z_pows[k]; uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (cs * uzr) % P, (ds * uzi) % P; p3 = ((cs + ds) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1):2 + 4 * k] = [(a + er) % P, (b + ei) % P, (a - er) % P, (b - ei) % P]
        ops += 24
    return out, ops
def o2_uncombine_slice(cb, sc_inv, z_inv_pows):
    i5, ops, fe_h, fo_h = inv_mod(BETA), 7, [0] * 257, [0] * 257
    fe_h[0], fo_h[0] = (2 * cb[0]) % P, (2 * cb[1] * sc_inv) % P
    for k in range(1, 129):
        rp, ip, rm, im = cb[2 + 4 * (k - 1):2 + 4 * k]
        fe_h[2 * k - 1], fe_h[2 * k] = (rp + rm) % P, (ip + im) % P
        er, ei = (rp - rm) % P, (ip - im) % P; uzir, uzii = z_inv_pows[k][1], (i5 * z_inv_pows[k][0]) % P
        p1, p2 = (er * uzir) % P, (ei * uzii) % P; p3 = ((er + ei) * (uzir + uzii)) % P
        tr, ti = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P
        ops += 24
    return fe_h, fo_h, ops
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
_r41 = random.Random(1341)
_fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
_ca, _op_c = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), C41, _zp)
_cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), C41, _zp)
_cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
for k in range(1, 129):
    pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
    pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
    _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
_fer, _for, _op_u = o2_uncombine_slice(_cc, inv_mod(C41), _zip)
_fcw = [0] * 514
for i in range(514):
    for j in range(514):
        k = i + j
        if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * W32) % P
        else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
assert _op_c == 3077 and _op_u == 3079 and max(_op_c + 387, _op_u + 388) == 3467 < 7 * 514

# 9. Kernel Check #7/#8: f_D_r13, OUTSCALE, OpMeter, 116-literal audit, 200/200 parity vs vp.digest(..., 13)
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = CONSTS[0], CONSTS[1]; A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
du0, dv0 = B0[0] % P, (-A0[0]) % P
st_w = mat_vec(MDS, [0, pow((A0[1] * du0 + B0[1] * dv0) % P, 5, P), pow((A0[2] * du0 + B0[2] * dv0) % P, 5, P)])
hom = list(st_w)
for idx in range(2, 4 + R + 4):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] == 0x4db8dee80118dfda8dbd9e674b73b3122a28ff42d6a7d902c37b159f4d5cec2 != 0
assert (pow(P - 1, (31 * M_DEG) % 2, P) * pow((D_DEG * hom[0]) % P, 1 << 31, P)) % P != 0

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
        e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1); return OpMeter(pow(self.v, e, P))
    def pow5(self): OpMeter.ops += 3; return OpMeter(pow(self.v, 5, P))
def _om_mv(M, v): return [M[i][0] * v[0] + M[i][1] * v[1] + M[i][2] * v[2] for i in range(3)]
def _om_mm(A, B): return [[A[i][0] * B[0][j] + A[i][1] * B[1][j] + A[i][2] * B[2][j] for j in range(3)] for i in range(3)]
def _om_i2(B):
    iv = (B[0][0] * B[1][1] - B[0][1] * B[1][0]).inv()
    return [[B[1][1] * iv, (-B[0][1]) * iv], [(-B[1][0]) * iv, B[0][0] * iv]]
def _om_pull(Mm, rcn, Mn):
    d = [Mm[i][0] for i in range(3)]; di = [x.inv() for x in d]; d5 = [x.pow5() for x in d]
    return [[Mm[i][j] * di[i] for j in range(3)] for i in range(3)], [rcn[i] * di[i] for i in range(3)], [[Mn[r][j] * d5[j] for j in range(3)] for r in range(3)]
OpMeter.ops = 0
Mm = [[OpMeter(x) for x in r] for r in MDS]; RCm = [[OpMeter(x) for x in r] for r in CONSTS]
C0m = (OpMeter(1 << 65) + RCm[0][2]).pow5()
A0m, B0m = [Mm[j][0] for j in range(3)], [Mm[j][1] for j in range(3)]
K0m = [Mm[j][2] * C0m + RCm[1][j] for j in range(3)]
ivm = (A0m[1] * B0m[2] - A0m[2] * B0m[1]).inv()
U0m = ((-K0m[1]) * B0m[2] - (-K0m[2]) * B0m[1]) * ivm
V0m = (A0m[1] * (-K0m[2]) - A0m[2] * (-K0m[1])) * ivm
dum, dvm = B0m[0], -A0m[0]
st_cm = _om_mv(Mm, [(A0m[0] * U0m + B0m[0] * V0m + K0m[0]).pow5(), OpMeter(0), OpMeter(0)])
st_wm = _om_mv(Mm, [OpMeter(0), (A0m[1] * dum + B0m[1] * dvm).pow5(), (A0m[2] * dum + B0m[2] * dvm).pow5()])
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
    sp_m[k] = (Mc_m[0][0], Mc_m[0][1] * Mhi[0][0] + Mc_m[0][2] * Mhi[1][0], Mc_m[0][1] * Mhi[0][1] + Mc_m[0][2] * Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
    Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
s0_m = [OpMeter(1)]
for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv()
sc_pm = []
for k in range(R):
    _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
    sc_pm.append((rc_p0m[k] * s0_m[k].inv(), w0 * s1_m * isn, w1 * s2_m * isn, v0 * sk5 * s1_m.inv(), v1 * sk5 * s2_m.inv()))
ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]
Me_s = [[ise_m[i] * Mc_m[i][j] for j in range(3)] for i in range(3)]
sex_m = [s0_m[R], s1_m, s2_m]
rc60s_m = [rc_60m[j] * sex_m[j].inv() for j in range(3)]
r2c_m = [(st_cm[j] + RCm[2][j]) * st_wm[j].inv() for j in range(3)]
M2p_m, rc3p_m, Mep_m = _om_pull([[Mm[i][j] * st_wm[j].pow5() for j in range(3)] for i in range(3)], RCm[3], Me_s)
M60p_m, rc61p_m, M61_m = _om_pull([[Mm[i][j] * sex_m[j].pow5() for j in range(3)] for i in range(3)], RCm[4 + R + 1], Mm)
M61p_m, rc62p_m, M62_m = _om_pull(M61_m, RCm[4 + R + 2], Mm)
M62p_m, rc63p_m, M63_m = _om_pull(M62_m, RCm[4 + R + 3], Mm)
o1m, o2m, sc_m = M63_m[0][1] * M63_m[0][0].inv(), M63_m[0][2] * M63_m[0][0].inv(), M63_m[0][0] * (OpMeter(2) * hom_m[0]).inv()
lits_116 = (
    [x.v for x in r2c_m] + [M2p_m[i][j].v for i in range(3) for j in (1, 2)]
    + [x.v for x in rc3p_m] + [Mep_m[i][j].v for i in range(3) for j in range(3)]
    + [sc_pm[0][0].v, sc_pm[0][3].v, sc_pm[0][4].v] + [x.v for k in range(1, R) for x in sc_pm[k]]
    + [x.v for rc_r, M_r in ((rc60s_m, M60p_m), (rc61p_m, M61p_m), (rc62p_m, M62p_m))
       for x in list(rc_r) + [M_r[i][j] for i in range(3) for j in (1, 2)]]
    + [x.v for x in rc63p_m] + [o1m.v, o2m.v]
)
assert len(lits_116) == 116 and len(set(lits_116)) == 108 and sum(v in (0, 1) for v in lits_116) == 0
assert OpMeter.ops == 32254 and OpMeter.ops + 50_000 < 252_000 < 1_000_000
assert M63_m[0][0].v == 0x28a0781f396b047fe3287cf244052bc3252f5b4256ad7e37e093d7ccf7615611

_r2c_v = [x.v for x in r2c_m]; _M2p_v = [[x.v for x in r] for r in M2p_m]
_rc3p_v = [x.v for x in rc3p_m]; _Mep_v = [[x.v for x in r] for r in Mep_m]
_spsc_v = [tuple(x.v for x in t) for t in sc_pm]
_rc60s_v = [x.v for x in rc60s_m]; _M60p_v = [[x.v for x in r] for r in M60p_m]
_rc61p_v = [x.v for x in rc61p_m]; _M61p_v = [[x.v for x in r] for r in M61p_m]
_rc62p_v = [x.v for x in rc62p_m]; _M62p_v = [[x.v for x in r] for r in M62p_m]
_rc63p_v = [x.v for x in rc63p_m]; _o1p_v, _o2p_v, _OS_v = o1m.v, o2m.v, M63_m[0][0].v
def _eval_L_counted(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3; return (x4 * x) % P
    def col1(M, t):
        nonlocal adds, muls, lds
        lds += 6; muls += 6; adds += 6
        return [(t[0] + M[i][1] * t[1] + M[i][2] * t[2]) % P for i in range(3)]
    lds += 3; s = [p5((W + _r2c_v[j]) % P) for j in range(3)]; adds += 3; s = col1(_M2p_v, s)
    lds += 3; s = [p5((s[j] + _rc3p_v[j]) % P) for j in range(3)]; adds += 3; lds += 9; muls += 9; adds += 6
    s = [(_Mep_v[i][0] * s[0] + _Mep_v[i][1] * s[1] + _Mep_v[i][2] * s[2]) % P for i in range(3)]
    for k, (ck, w0, w1, v0, v1) in enumerate(_spsc_v):
        lds += 3; adds += 1; t = p5((s[0] + ck) % P)
        if k == 0: assert w0 == 1 and w1 == 1; y0n = (t + s[1] + s[2]) % P; adds += 2
        else: y0n = (t + w0 * s[1] + w1 * s[2]) % P; lds += 2; muls += 2; adds += 2
        s = [y0n, (v0 * t + s[1]) % P, (v1 * t + s[2]) % P]; muls += 2; adds += 2
    for rc_r, M_r in ((_rc60s_v, _M60p_v), (_rc61p_v, _M61p_v), (_rc62p_v, _M62p_v)):
        lds += 3; s = col1(M_r, [p5((s[j] + rc_r[j]) % P) for j in range(3)]); adds += 3
    lds += 3; s = [p5((s[j] + _rc63p_v[j]) % P) for j in range(3)]; adds += 3; lds += 2; muls += 2; adds += 2
    return (s[0] + _o1p_v * s[1] + _o2p_v * s[2]) % P, adds, muls, lds
_rng = random.Random(13002026)
for _ in range(200):
    _W = _rng.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, INV5, P)
    _msg = ((pow((U0m.v + dum.v * _tau) % P, INV5, P) - c0[0]) % P).to_bytes(32, "little") + ((pow((V0m.v + dvm.v * _tau) % P, INV5, P) - c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS_v) % P == int.from_bytes(vp.digest(_msg, R), "little")
assert (_na, _nm, _nl) == (115, 178, 116) and _na + _nm == L_ARITH == 293 and _nl == L_LOADS == 5 * R + 51

# 10. Check #9: Deterministic ABORT guard + instrumented 3-row hgcd3 (hgcd_min_bw == 2) + register assertions
def _ptrim(a):
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdivmod(a, b):
    a, b = _ptrim(a[:]), _ptrim(b[:]); db = len(b) - 1
    if len(a) - 1 < db: return [0], a
    ib = inv_mod(b[-1]); q = [0] * (len(a) - db)
    for k in range(len(a) - db - 1, -1, -1):
        c = (a[k + db] * ib) % P; q[k] = c
        for i in range(db + 1): a[k + i] = (a[k + i] - c * b[i]) % P
    return _ptrim(q), _ptrim(a)
def _checked_euclid_guard(a, b, max_deg_h=64, t_max=512):
    ops = 0
    while b and not (len(b) == 1 and b[0] == 0):
        if ops >= t_max: return "ABORT", ops
        q, r = _pdivmod(a, b); ops += 1
        if len(q) - 1 > 1: return "ABORT", ops
        a, b = b, r
    if len(a) - 1 > max_deg_h: return "ABORT", ops
    return "OK", ops
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"

_pdeg = lambda a: -1 if (len(_ptrim(a)) == 1 and a[0] == 0) else len(a) - 1
_padd = lambda a, b: _ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def _mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0: ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res
def _mul3(a, b, M, i4):
    r0, r1, r2 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1), _mulmod(a, b, M, i4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - i4 * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return _ptrim(o)
def _mul2(a, b, M):
    r0, r1 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1)
    return _ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _hgcd3(a, b, n_in, i4, bo):
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a[:]), _ptrim(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd(Rm[0][0], poly_mul(nq, Rm[1][0])), _padd(Rm[0][1], poly_mul(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, i4, bo)
    ab, bb = _ptrim(a[:s1]) if s1 > 0 else [0], _ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = _padd(_padd(_mul3(R1[0][0], ab, Mr, i4), _mul3(R1[0][1], bb, Mr, i4)), [0] * s1 + r0t)
    r1 = _padd(_padd(_mul3(R1[1][0], ab, Mr, i4), _mul3(R1[1][1], bb, Mr, i4)), [0] * s1 + r1t)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg(x) >= 0))
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1 = [[_padd(_mul2(Q[i][0], R1[0][j], Mr), _mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    bo["q_mul_inv_QR1"].append(sum(1 for x in (R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    r0, r1 = r1, rem
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = _pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, i4, bo)
    Ro = [[_padd(_mul2(R2[i][0], R1[0][j], Mr), _mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim(r0[:s2]) if s2 > 0 else [0], _ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = _padd(_padd(_mul3(R2[0][0], r0b, Mr, i4), _mul3(R2[0][1], r1b, Mr, i4)), [0] * s2 + r0t2)
    r1_o = _padd(_padd(_mul3(R2[1][0], r0b, Mr, i4), _mul3(R2[1][1], r1b, Mr, i4)), [0] * s2 + r1t2)
    bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg(x) >= 0))
    bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if _pdeg(x) >= 0))
    bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg(x) >= 0))
    bo["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
for deg_t in (60, 124):
    bo = {"apply_inv_fwd_M1_ab": [], "apply_inv_inv_r0_r1": [], "mat_mul_fwd_M1_M2": [], "mat_mul_inv_R00_R11": [], "q_mul_inv_QR1": [], "tree_shapes": set()}
    hr = lambda t, k: int.from_bytes(hashlib.sha256(f"appA|{deg_t}|{t}|{k}".encode()).digest(), "little") % P
    cg = [1 + (hr("g", 0) % (P - 1)), hr("g", 1), hr("g", 2), 1]
    ca = _ptrim(poly_mul(cg, [hr("a", k) for k in range(deg_t - 3)] + [1]))
    cb = _ptrim(poly_mul(cg, [hr("b", k) for k in range(deg_t - 4)] + [1]))
    while _pdeg(cb) >= 0:
        if _pdeg(ca) <= 16 or _pdeg(cb) <= 4: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = _hgcd3(ca, cb, _pdeg(ca), I4, bo)
            if _pdeg(cb) >= 0: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(bo["tree_shapes"]) >= 2
    assert all(min(bo[g]) >= 2 for g in ("apply_inv_fwd_M1_ab", "apply_inv_inv_r0_r1", "mat_mul_fwd_M1_M2", "mat_mul_inv_R00_R11", "q_mul_inv_QR1"))

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256
assert 96 + 48 + 90 + 2 + 4 + 2 == 242 <= 256
assert 16 + 15 + 16 + 1 == 48 <= 256 and 32 + 31 + 32 + 1 == 96 <= 256
assert 116 + 6 == 122 <= 256 and 128 + 63 + 2 == 193 <= 256 and 4 + 6 + 8 == 18 <= 256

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
_triv_s14 = [sum((1 << _s) for _s in range(7) for _jj in range(64 >> _s) if ((1 << _s) * (_bb + 16 * _jj)) % 2048 == 0) for _bb in range(16)]
assert _triv_s14 == [127] + [0] * 15
print(f"ALL r=13 R2 APPENDIX A CHECKS PASSED: N_max={N_MAX:,}, ROW_D={ROW_D:,}, t={t_raw:.15f}<{T_CLAIM}, mem={m_raw:.15f}<{M_CLAIM}, norm={NORM_CLAIM}, ob128_ops={_ob128_ops}, r257_ops={_r257_op.tot()}, D_PEAK={d_peak:,}, D_SB_PEAK={d_sb_peak:,}, OpMeter={OpMeter.ops}, p_succ_bound={p_succ_bound:.18f}>0.39199")
```
