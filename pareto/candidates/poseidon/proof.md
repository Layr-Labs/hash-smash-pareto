# Orchard Poseidon `r = 13` Ordinary Collision (`poseidon-orchard-r13-prefix-v1`): R5 Wave-11b Hardening (Unfused `q_hat` NTT Update, `M-1` `K3_43_257` & `O2_TW`, `1D M1r2_t`, Live `d0-d1>1` Guards, `Schlupfzahli`, `_b7_wc` & Fermat `P-2` Receipts, `time_log2 = 51.14197`)

**Target:** `poseidon-orchard-r13-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, full rounds `0..3`, `r = 13` partial rounds `4..16`, full rounds `60..63`, digest = coordinate `0`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(13) = 216 + 21 * 13 = 489`, `2^20` B floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 51.14197` (`N_max = 1,214,281,475,542,296,051` primitive ops; raw `log2(N_max / 489) = 51.14111794`, `+0.000852` bits upward margin)
- `memory_log2_bytes = 50.11979` (`FOOTPRINT = 1,222,656,932,184,064` B; raw `log2(FOOTPRINT) = 50.11894108`, `+0.000849` bits upward margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `OpMeter = 32,254` ops `< 252,000 << 1,000,000` charged inside `ROW_G`, `0` B advice)
- `success_probability = 0.39199` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins; `Q_BOUND = 0.3930 < Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`)
- **Projected normalized cost:** **`81.26176`** (`+0.02891` bits honest repair cost vs superseded live `r = 13` R2 `beaa84ee` at `81.23285`, **`-0.03763` bits** below prior `r = 13` R1 `45a94a6e` at `81.29939`, **`-0.05277` bits** below top rival `#1` `9f0843f2` at `81.31453`, and **`-0.12049` bits** below `accepted` `#1` `f72f86f8` at `81.38225`).

### Summary of R5 Wave-11b Hardening vs Unsubmitted R4 (`82b20a2f`, `81.26176`, `0.00000 b` Score Delta) & Superseded Live R2 (`beaa84ee`, `81.23285`)

1. **`B-1` (Unfused in-place NTT-domain `q_hat` update across all active `r = 13` regimes, `0.00000 b` delta):** Explicitly implements, verifies bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero extra arena memory, `t2` strictly 2-row CRT mod `X^{2M} - 1`) for **1D Real (`j = 8..32`, `26*M + 5`)**, **1D Real-split (`j = 33`, verified against both Real and Herm budgets)**, and **1D Herm `4m/3m` (`j = 34..41`, calling real `_fp2_m4` -> `36*M + 8` and real Karatsuba `_fp2_m3` -> `40*M + 8`, `4 mul + 5 add = 9` ops; `2D_fp` N/A since `J_MAX = 41 < 49`)**. Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..41` (incl. `j = 41` asymmetric `kr0=False, kr1=True`) and early-return `midQ_only + qmul(M) = 35*M + 404 <= lump[j]` alone.
2. **`M-1` (`j = 48` N/A; `K3_43_257_WORDS` & `O2_TW_WORDS` itemized in `SLAB_D` `tbl_bytes`):** Because `J_MAX = 41 < 48`, `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB` table, `sc_eff = C48 * W_{2^31}^{k_r}`, `g48` stepping, `_W31_gt`) is **N/A** for `r = 13`. Itemizes `K3_43_257_WORDS = 2 * 3 * 43 * 257` (`33,153` `F_{p^2}` = `2,121,792` B, used by Stage C `k = 41, 42` `best_1d_zero` with `odd = (3, 43, 257)`) and `O2_TW_WORDS = 4 * 129` (`516` words = `16,512` B for `j = 33, 41` `O_2` `z_pows`+`z_inv_pows`) inside `SLAB_D` `tbl_bytes = 3,518,272` B (zero `FOOTPRINT` change), verifying sample `(k_3, k_43, k_257)` table identity.
3. **`m-1` (`1D M1r2_t = 4*BM` on `hi` in `TwoEndedArena` for all `j <= 41`):** Pushes `j{j}_M1r2_t = 4 * BM` on `hi` for all `j = 30..41` (`MAX_T1_BM = 25 <= 30`; `D_PEAK = D_SB_PEAK = 1,176,141,360,529,408` B unchanged, `D_EV = 73,730`, `D_SB_EV = 73,716`), and verifies `j = 8..29` via `run_sub_arena()` (`sim_s(18)` LIFO walk matching closed-form `_sub_pk_ind(18)` and `SUB_PK_M1R2 = 154,618,810,368` B; `SLAB_USED_M1R2 = 157,062,364,992` B = `28.57%` of `SLAB_D = 2^39`).
4. **`M-2` (All 4 live `deg(q) <= 1` / `d0 - d1 > 1` `ABORT` guard classes + `Schlupfzahli` + `Schwelleschluepfer`):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with `_check_pre_crt3_deg` helper, tightened anti-doubling guard, `_op_dq.mul >= 381 + 10*M`, live guards across base-loop, base-exit, recursive pre-CRT3 (`R1`/`R2`), inline `midQ`, post-midQ early-return, and post-midQ, non-vacuous unit tests for all 4 guard classes (`aborts_base_exit = 2, aborts_pre_crt3 = 1, aborts_post_midq_early = 1, aborts_post_midq = 1`), crafted `Schwelleschluepfer` crossing-quotient check (`max_deg = 4` unguarded, `ABORT` guarded), quantified `Schlupfzahli` outer-window headroom walk (`35/53 = 66.0%` windows at `hr = 1`, `j = 8..33`, `0` aliasing), symbolic `max_nin_at[j] <= 2^j <= 4*M_j`, and strengthened odd child `n1_c1 = kt // 2` guard.
5. **`MAJOR-A` (`_b7_wc` receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + `7` ops/coeff matrix update) and adds straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) into `CODE_REGS` (`1,029,504` B = `49.09%` shared; `1,525,952` B = `72.76%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` exact `cnt` disclosure & Wave-11d / `Nulltarnig` cleanliness:** States the exact `_c_row_cnt` formula implemented in `_c_row_pure` (`cnt = 2` for power-of-two `j = 8..33`, `k <= 6`; `cnt = 257` strictly intrinsic single-polynomial Rader-257 slice streaming for Hermitian `j = 34..41`, `k <= 7`). Applies `Nulltarnig` key omission in `experiments/exp_r13_probe.py` (omits out-of-scope calibration keys rather than zero-filling or emitting `null`).

### Retained R4 Wave-11 Closures (Unchanged from `82b20a2f`)

1. **Moller pure-matrix HGCD (`_hgcd3_moller`) pinned to `M_j = M_info[j_lvl][0]` + 3-coeff CRT3 unwrap (`59` ops) + `4M+1` fold + coeff `deg-1 divmod + Q*R1` + inline `ABORT`:** Internal recursion returns the 2x2 matrix `R` only (eliminating `Apply 2`), passing `M_j = M_info[j_lvl][0]` directly by level `j_lvl` (NO `_pick_Mr_m` `bit_length()` doubling ever; asserted `Mr == M_info[j_lvl][0]` across all depths `d = 0, 1, 2, 3` and full `j = 8..41` sizing/divisibility). Apply 1 computes `R1 * (a, b)` modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i` via the `_OpC`-metered `4M+1 -> M` 3-row fold (`_fold3_4m_op`, `30*M` at `4M`, `+4` ops for `a[4M], b[4M]` since `X^{4M} == 1`), dropping `add_r = 8*M` for true `t1` delta `+4*M`. At recursive depths `d >= 2` (`n_in = 2^j - 1, 2^j`), normal `deg(q) = 1` HGCD yields `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M`, recovered exactly by `_unwrap_crt3_3coeff` (`r0: X^{3M}, X^{3M+1}`; `r1: X^{3M}` via `p_{3M+t} = I4 * (y[t] - p_t) mod p`, `_OpC`-metered strictly at `59` ops/node = `19 ld + 14 mul + 14 add + 12 st`), fitting unchanged `T1_LIN_R/H = 116/160` (`0` score hit). Intermediate `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q * R1` (handling `len(R1q) == M + 1` cleanly) is `_OpC`-metered in Check #4e strictly `<= 63*M` (`<< 63.75*M` at `j = 34..41`, `<< 64.00*M` at `j <= 33`), with inline `if _pdeg(q) > 1: return "ABORT"`. Outer windows first compute `Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` (`2row_top`, `H-NORMAL` degree bound `<= 2*M - 1` with crossing-quotient `ABORT` caveat, `2*M_j <= 2*k_j` for all `j = 8..41`, top-down chunk overwrite safety verified bit-exact).
2. **Explicit 4-row CRT outer loop `X^M - {1, -1, i, -i}` & complete `_OpC`-metered linear budgets:** Harmonizes prose and Appendix A to 4-row CRT (`cap = 4*M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4*M` across all `53` windows / `87` chunks, `min_outer_hr = 5`; bit-exact verified for real `M = 32` and Hermitian `M = 258`). Replaces R2's undercharged `4*(c0+c1+2*c2)` pre-transform (`4*(c1+c2)`) and `80M/128M` outer linear terms with full `4*(c0+c1+c2+c3) + RO_FOLD_4R*M` (`RO_FOLD_4R = 72`), `RO_FOLD_2R = 36`, `OUT_2ROW_TOP_R = 76`, `OUT_2ROW_TOP_H = 104`, `OUT_LIN_4R_R = 152`, and `OUT_LIN_4R_H = 212`. All `12` linear budgets are `_OpC`-checked (setting any to `= 1` fails).
3. **Stage C `M-1` discount removed cleanly:** Eliminates `-(2^kl - 1)/2^kl` and `-zu` completely from `pow2_c6` and `r3p2_c6` (`best_1d_zero` calls `honest_ob` / `top_opt6` directly; zero trivial-twiddle discount anywhere in Stages B, C, or D).
4. **Explicit `out_M_coeff = 8*BM_41` on `hi` inside `TwoEndedArena`:** `out_M_ntt (16*BM_41)` sits on `lo`, `out_M_coeff (8*BM_41)` sits strictly on `hi` (freed after forward NTT), `out_top (4*BM_41)` sits on `hi` during `2row_top`, and top-down chunks run with `out_in (4*BM_41) + out_acc (8*BM_41) + out_row (2*BM_41)` on `hi`: `OUT_PK = 2*B_N1 + 30*BM_41 = 1,140,880,752,771,072` B (`93.3536% <= POOL_CAP`, `81.23` TB headroom); `lo`-pin `2*B_N1 + 38*BM_41 = 1,282,167,996,940,288` B (`104.9145% > POOL_CAP`) is asserted to OOM.
5. **Hardened `m-1` metering, `j = 33`/`41` `W_{2^33}` real splits, `CODE_REGS`, and unconditional `claim.json` sync:** `_meter_slice_loop(128) = 181` with `charge_2pass = True` meters real `Rader-257` (`7,351 / 7,355 <= 7,376 = ceil(28.7 * 257)` for Stage D), `F_{p^2}` `Rader-257` (`16,679 / <= 16,687 <= 16,962 = 2 * 257 * 33`), real `Rader-43` (`1,217 <= 1,419`), `F_{p^2}` `Rader-43` (`2,775 <= 2,838 = 2 * 43 * 33` for Stage C `best_1d_zero`), and `DFT_3` (`16 <= 17.1 = 3 * 5.7`). Both `j = 33` (`C33`, `C33_neg`) and `j = 41` (`C41`, `C41_neg`) use verified `W_{2^33}` real even/odd splits on Rows 2 and 3. Straight-line `CODE_REGS` (`shared` and `2x`-inlined `< 2,097,152` B) and unconditional `claim.json` sync are asserted.

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

1. **Modulus & Domain:** Pallas prime `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`. Inputs are canonical 64-byte little-endian `(nk, rho) in [0, P)^2`, initial state `[nk, rho, 2^65]`, digest = canonical 32-byte little-endian final coordinate `0`.
2. **Smooth Divisors (Asserted in Appendix A):** `gcd(5, P - 1) = 1`; `2^32 || (P - 1)` (`(P - 1) % 2^33 != 0`); `3 * 2^32 | (P - 1)`; `2 * 43 * 257 | (P + 1)`; `2^33 * 3 * 43 * 257 | (P^2 - 1)`; `BETA = 5` is QNR mod `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.
3. **Exponent Split:** `Q_ODD = (P - 1) >> 32` is a `223`-bit odd integer with `popcount = 46`, bit `222` = `1`, and `128` consecutive zero bits immediately following bit `222`. Absorbing `v = 2^42` leading zeros leaves `180` bits (`N_BIT0 = 135`, `N_BIT1 = 45`).
4. **Polynomial Degree:** `D = 5^(2 + 13 + 4) = 5^19 = 19,073,486,328,125`, `m = (D - 1) / 2 = 9,536,743,164,062`, `C(13) = 489`.
5. **Stage D `W_{2^33}` Roots (`X^M - i` and `X^M + i` at `j = 33, 41`):** With `I4 = W_{2^32}^{2^30}` (`I4^2 == -1 mod P`), `C33 = sqrt(W_{2^32} / 5)` and `C33_neg = sqrt(W_{2^32}^{-1} / 5)` in `F_p` satisfy `(C33 * u)^{2^31} == I4` and `(C33_neg * u)^{2^31} == -I4`. Likewise, `G0_41 = W_{2^32}^{257^-1 mod 2^32}` (QNR mod `P`), `C41 = sqrt(G0_41 / 5)`, and `C41_neg = sqrt(G0_41^{-1} / 5)` in `F_p` satisfy `(C41 * u)^{257 * 2^31} == I4`, `(C41_neg * u)^{257 * 2^31} == -I4`, and Frobenius anti-invariance `(C * u)^P == -(C * u)` (all verified in Appendix A). For `j = 34..40`, `4 * M_j | (P^2 - 1)` with `4 * 2^{j-10} <= 2^{32} | (P - 1)`, so all four roots of `X^M - {1, -1, i, -i}` sit in `F_p` (asserted in Appendix A).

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
| Stage D Real-to-Hermitian `Rader-257` (seq even/odd, `W_128` res.) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** | `<= 48` |
| Stage C `Rader-43` (seq `u/v`, `42` `h_rows` streamed) | `43` | `4` (`INV2,S3,W3,W3^2`) | `21` | **`68 <= 256`** | `<= 32` |
| `j = 33, 41` Row-2/3 `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `6` (`sc, BETA, inv5, uz_k`) | `8` | **`18 <= 256`** | `<= 32` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `64` | `64` | `64` | **`192 <= 256`** | `<= 32` |

**Uniform `col_pass_ops` cost model (all stages B, C, and D, zero `M-1` discount):**
- `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}` (every entry equals `3 * k * 2^{k-1} + 2 * 2^k` exactly, asserted in Appendix A; zero `-(2^kl - 1)/2^kl` trivial-twiddle discount and zero `no-w1` skipping claimed).
- `OB_CONST[k] = 2 * (2^k - 1) + 15` (`{1: 17, 2: 21, 3: 29, 4: 45, 5: 77, 6: 141, 7: 269}`), dominating `>= (2^k - 1) + 4k` for all `k = 1..7` (`k = 7`: `127 + 28 = 155 <= 269`, twiddle-build phase `21 + 127 + 2 = 150 <= 256` field regs, `0` scaling constants needed) and dominating `>= 2k + (2^k - 1) + 15` for all `k = 3..7`.
- `_meter_slice_loop(cnt) = 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2 + cnt` (`13` at `cnt = 2`, `47` at `cnt = 21`, `181` at `cnt = 128`, `361` at `cnt = 257`, `1,037` at `cnt = 741`, `1,073` at `cnt = 771`, `1,413` at `cnt = 1024`), charging `1` explicit base-pointer advance op per streamed slice with immediate-displacement within-slice offsets.
- `K7_SLICE_EXTRA = 4` charged literally per slice (`4 * cnt` when `k == 7`).
- `col_pass_ops(k, nb, cnt) = nb * ((2*2^k + 6) + OB_CONST[k] + OB_PER_POS[k]*cnt + _meter_slice_loop(cnt) + 3 + (4*cnt if k == 7 else 0)) + 2`.

---

## 4. Stage B: Literal-Load-Billed `293`-Arith + `116`-Load `L(W)` (`ROW_B = 10,420,645,334,711,866`)

Grassi et al. sparse backward factorization over the `13` partial rounds (`4..16`) plus diagonal scaling (`m_00' = 1` on all `13` partial rounds, `w_0' = w_1' = 1` on partial round `0`, column-0 row scales pulled from rounds `2, 60, 61, 62`, and `OUTSCALE = 0x28a0781f396b047fe3287cf244052bc3252f5b4256ad7e37e093d7ccf7615611` on round `63`) yields `L(W)` with **`115 ADD + 178 MUL = 293` canonical `F_p` arithmetic ops** and **`116` nontrivial constant-literal loads** (`5*13 + 51 = 116`, `108` distinct values, `0` entries equal to `0` or `1`; verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 13)` in Appendix A):
- All `116` constant-literal loads are explicitly billed on every `L(W)` call in both Stage B `B_EVAL` and Stage F (`293 + 116 + 30 = 439` ops/call; `886` ops/point in `B_EVAL`, `918` ops/lift in Stage F).
- Hardcoded `(P, MDS, RC_r13)` in `experiments/exp_r13_probe.py` are SHA-256-pinned (`9d33d6350e47f8c4aac7888cbbc9c3d8a4144c556893928b163454ce9b6ac191`) against `verifier/poseidon.py:parameters()` (`orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
- Offline derivation is metered by `OpMeter` at `32,254` ops (`+ 50,000` primitive-root search bound `< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`).

Domain: `H_SUB = 3 * 2^32 = 12,884,901,888`, `H_HALF = 3 * 2^31 = 6,442,450,944`, `K = ceil((m + 1) / H_SUB) = 741`, `N1 = 741 * H_SUB = 9,547,712,299,008` (`pad = 1.001150`). `ROW_B = 886 * N1 + EXT_GR + 2 * N1 = 10,420,645,334,711,866` ops.

---

## 5. Stage C: Standard `X^h - 1` Zero-Scaling Lagrange Folding, `93/96` Good-Thomas `V^T D V`, & Zero `M-1` Discount (`ROW_C = 802,967,653,997,143,469`)

### 5.1 Standard `X^h - 1` `r3-ob64` (Zero-Scaling Lagrange Folding) & `93/96` Outer `V^T D V`
On `h = 3 * 2^32`, standard `X^h - 1` `r3-ob64` (`2,467` ops/block, genuine `w = 1` shortcut) paired with scalar-step twist/untwist `u_k^-p = (5^-p)^k` (`4.000 + <= 0.35` ops/word) beats native-coset `X^h - u_k^h` (`+447` ops/192-block, asserted in Appendix A). Under `_meter_slice_loop(cnt)` and `K7_SLICE_EXTRA * cnt`:
- `INF = inner_ntt_std(3 * 2^32, 741, (7, 7, 6, 6)) = 572,863,140,617,384` ops.
- `INH = inner_ntt_std(3 * 2^31, 1482, (7, 6, 6, 6)) = 558,342,409,861,456` ops.
- Zero-scaling Lagrange folding (`A1_til, k1_til, A2_til, G2_til, e2_til[t]`, verified bit-exact over Pallas for `K = 2, h = 24, bit = 0, 1`) eliminates all Lagrange and `1/h` scaling from both Toeplitz passes; `e2_til[t]` is fused into the `O2` load (`229 <= 256` field regs).
- Outer `93/96` Good-Thomas `V^T D V` with register-resident `D_br` (`geo_ext`: `k_io = 5, ob16m, 48 <= 256` regs, `FWD_G = 18,590, TRN_G = 18,584`; `x_conv`: `k_io = 5, ob32m, 96 <= 256` regs, `FWD_X = 37,181, TRN_X = 37,169`): `GEO = 768,890,061,718,992`, `XCO = 825,591,993,469,850`, `EXT_SQ = 1,914,616,342,953,760`, `EXT_GR = 1,942,276,813,192,762`.

### 5.2 Stage C Newton Odd-Axis Metering (`ODD_C_FP2 = {3: 5.7, 43: 33, 257: 33}`, Zero `M-1` Discount)
For Stage C Step-1 chunked C2N Newton (`v = 2^42`, `cnt = 1`, `k <= 6`), `best_1d_zero` calls `honest_ob` / `top_opt6` **directly** with zero `-(2^kl - 1)/2^kl` or `-zu` discount (`M-1` removed cleanly) and charges hardened `F_{p^2}` odd-axis bounds `ODD_C_FP2 = {3: 5.7, 43: 33, 257: 33}`, all `_OpC`-verified bit-exact in Appendix A:
- `DFT_3`: `16` ops (`5.333 / w <= 5.7`).
- `Rader-43` (via cyclic/negacyclic `21 = 3 x 7` Karatsuba): real `1,217` ops (`28.302 / w <= 33`), `F_{p^2}` `2,775` ops (`2,779` incl. `a0` combine, `32.314 / real-w <= 33`, cap `2,838`).
- `Rader-257` (`_meter_slice_loop(128) = 181`, `charge_2pass = True`, `W_128` 63 regs resident): real `7,351` fwd / `7,355` inv (`<= 7,376 = ceil(28.7 * 257)` for Stage D), `F_{p^2}` `16,679` fwd / `<= 16,687` inv (`<= 16,962 = 2 * 257 * 33`, `32.465 / real-w <= 33`).

### 5.3 Stage C Component Totals
- `C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10^12 = 63,655,187,980,196,734`
- `C_STEP1` (`c_35 = 2,958,347,536,450`, `c2n_n = 12,417,332,461,441,540`, `fq = iq = 1,085,695,826,062,299`, `m1_star = 3,514,725,641,383,018`, `+20 * 2^42 + EXT_SQ + 10 * N1`) = `21,287,199,977,177,375`
- `C_LOOP` (`135` bit-0 at `13 * N1` + `45` bit-1 at `17 * N1`) = `713,322,118,456,853,760`
- `C_EXIT` (`EXT_SQ + 11 * N1 + 2 * (INF + GEO)`) = `4,703,147,582,915,600`
- **Total `ROW_C = 802,967,653,997,143,469`**

---

## 6. Stage D: Pure 1D Moller Internal 3-Row / Outer 4-Row CRT `(X^M-1, X^M+1, X^M-i, X^M+i)` Half-GCD (`J_MAX = 41`, `M = 257 * 2^31`, `ROW_D = 400,872,176,209,437,464`)

### 6.1 Moller Pure-Matrix HGCD (`M_info[j]` Pin + 3-Coeff `CRT3` Unwrap + `4M+1` Fold + Coeff `deg-1 divmod/Q*R1`), Outer `2row_top`, & Honest `W_{2^33}` Splits
Using `i = W_4 in F_p`, every `M_j` (`M_j = 2^{j-2}` for `j = 8..32`, `M_33 = 2^31`, `M_j = 257 * 2^{j-10}` for `j = 34..41`) satisfies `4 M_j | (P^2 - 1)` with Frobenius-closed `1.0x` real storage, zero `Rader-43`, `J_BASE = 29`, and `53` outer window steps (`87` chunks, `min_outer_hr = 5`, `rem_deg = 136 <= 256`):
- **Moller pure-matrix HGCD (`_hgcd3_moller`):** Internal recursion returns `(R, d0, d1)` -- the 2x2 matrix `R` plus two integer degrees (zero field ops, eliminating `Apply 2`), passing **`M_j = M_info[j_lvl][0]`** directly by level `j_lvl` (NO `_pick_Mr_m` `bit_length()` doubling ever; asserted `(Mr == 2^(j-2)) if j <= 33 else (2^(j-2) <= Mr < 2^(j-1))` across all depths `d = 0, 1, 2, 3`). Inside `nd[j]`, Apply 1 computes `R1 * (a, b)` modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i` via the `_OpC`-metered `4M+1 -> M` 3-row fold (`_fold3_4m_op`, `30*M` at `4M`, `+2` ops/poly = `+4` ops for `a[4M], b[4M]` since `X^{4M} == 1`, vs `_fold3_2m_op` `18*M` and `CRT3` `26*M`; dropping `add_r = 8*M` gives true `t1` delta `+4*M`). At recursive depths `d >= 2` (`n_in = 2^j - 1, 2^j`, zero slack on `j <= 33`), normal `deg(q) = 1` HGCD produces `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M` (adding at most `1` word = `32` B to `r`, zero arena change), recovered exactly by `_unwrap_crt3_3coeff` (`r0: X^{3M}, X^{3M+1}`; `r1: X^{3M}` via `p_{3M+t} = I4 * (y[t] - p_t) mod p`, `_OpC`-metered strictly at **`59` ops/node** = `19 ld + 14 mul + 14 add + 12 st`, reusing cached `R1[0][*][0], a[0], b[0]` and already-loaded `I4`). This fits unchanged `T1_LIN_R = 116`, `T1_LIN_H = 160`, `T2_LIN_R = 84`, `T2_LIN_H = 144`, `OUT_LIN_R = 120`, `OUT_LIN_H = 162`. Intermediate `deg-1 divmod(3M+1, 3M)` (`midQ_only = 21*M + 390`, `inv_mod = 381` straight-line Fermat `P - 2`) uses either **coeff-domain `Q * R1`** (`14*M + 14` on early return; fused `midQ + coeff Q*R1 = 35*M + 404 <= lump[j]` alone, `DMQR_MET = {64: 41.094, 86: 39.535} <= 63*M`, `_op_dq.mul >= 381 + 10*M`) OR the explicit **`B-1` unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** across rows `0, 1` (`X^M - 1`, `X^M + 1`, zero extra arena memory, `t2` strictly 2-row CRT mod `X^{2M} - 1`): **1D Real** (`j = 8..32`, `26*M + 5`), **1D Real-split** (`j = 33`, verified against both Real and Herm budgets), and **1D Herm `4m/3m`** (`j = 34..41`, calling real `_fp2_m4` `5 mul + 2 add = 7` -> `36*M + 8` and real Karatsuba `_fp2_m3` `4 mul + 5 add = 9` -> `40*M + 8`; `2D_fp` N/A since `J_MAX = 41 < 49`). Measured `{M: (midQ_only, qmul_e, u1r, u1h4, u1h3)}`: `32: (1062, 462, 837, 1160, 1288)`, `64: (1734, 910, 1669, 2312, 2568)`, `86: (2196, 1218, 2241, 3104, 3448)`, `128: (3078, 1806, 3333, 4616, 5128)`, `256: (5766, 3598, 6661, 9224, 10248)`, `512: (11142, 7182, 13317, 18440, 20488)`. Proved across ALL `j = 8..41` (incl. `j = 41` asymmetric `kr0=False, kr1=True`): `1D Real` `47*M+395 <= 68*M`; `1D Herm 4m` `57*M+398 <= lump[j] + 24*M - 1` (`~87.75*M - 1`); `1D Herm 3m` `61*M+398 <= lump[j] + 8*M - 1` (`~71.75*M - 1`). Derived base-case `j = 7` worst case (`MAJOR-A`): `_b7_wc = 98,208 <= 196,608 = node_D[7]`. All 4 live `M-2` `d0 - d1 > 1` / `deg(q) > 1` `ABORT` guard classes (base-loop/base-exit, recursive pre-CRT3 via `_check_pre_crt3_deg` on `R1`/`R2`, inline `midQ`, post-midQ early-return, and post-midQ) are non-vacuously unit-tested (`aborts_dbo2 = 12, aborts_base = 14, aborts_base_exit = 2, aborts_pre_crt3 = 1, aborts_post_midq_early = 1, aborts_post_midq = 1, aborts_dgap = 17, max_depth = 3, nodes = 149`), plus crafted `Schwelleschluepfer` crossing-quotient check (`ABORT` guarded, `max_deg = 4` unguarded), symbolic `max_nin_at[j] <= 2^j <= 4*M_j` (`j = 8..41`), and odd child `n1_c1 = kt // 2` guard (`j = 9..41`).
- **Outer `2row_top` + explicit 4-row CRT `X^M - {1, -1, i, -i}`:** Because `_hgcd3_moller` returns `Ro` only, every outer window first computes `Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` (`2row_top`, reusing `out_M_ntt` `{1, -1}` rows `(0, 1)` with idle `out_in (4*BM_41)` fold scratch, `2*M_j <= 2*k_j` for all `j = 8..41` so `(r0t, r1t)` write directly into `outer_a[L_lo:]` / `outer_b[L_lo:]`, charged `4*(c0+c1) + OUT_2ROW_TOP_{R,H} * M`, plus `RO_FOLD_2R = 36` when `L_lo == 0`). **`H-NORMAL` crossing-quotient (`Schwelleschluepfer`) & quantified `Schlupfzahli` exposure caveat:** `deg(r0t), deg(r1t) <= 2*M - 1 < 2*M` holds under `H-NORMAL`; an abnormal crossing quotient `deg(q_last) >= 2` would push `deg(r0_end) >= 2*M` and wrap mod `X^{2M} - 1`, so `nd[j]`'s inline `deg(q) > 1` / `d0 - d1 > 1` guards fire immediate `ABORT` before returning `Ro` (charged inside `delta_norm = 0.001`). Quantified `Schlupfzahli` outer-window headroom walk confirms `35 / 53` (`66.0%`, `j = 8..33`) windows sit at `hr = 1` coeff below aliasing (`min_hr = 1`, `0` aliasing). Then chunks `ci = n_ch - 1 .. 0` run **top-down** (zero overwrite conflict verified bit-exact in Appendix A) using explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`cap = 4*M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4*M` across all `53` windows / `87` chunks, `min_outer_hr = 5`; bit-exact verified for real `M = 32` and Hermitian `M = 258`), charging full pre-transform `4*(c0+c1+c2+c3) + RO_FOLD_4R*M` (`RO_FOLD_4R = 72`) and full chunk cost `n_ch * (4*(c0+c1+c2+c3) + OUT_LIN_4R_{R,H}*M)` (`OUT_LIN_4R_R = 152`, `OUT_LIN_4R_H = 212`). All `12` linear budgets are `_OpC`-checked for both `4m` and `3m` Hermitian multiplies (`= 1` fails).
- **Odd-axis & `ob128` kernels (all `_OpC`-metered, zero `M-1` discount):** Stage D real transforms use `DFT3_VEC = 16` (`ODD_C_REAL[3] = 5.7`), `RADER257_VEC = 7,376` (`ODD_C_REAL[257] = 28.7`, `_meter_slice_loop(128) = 181`, `charge_2pass = True`, `7,351` fwd / `7,355` inv, `193 <= 256` regs), `OB_CONST[k] = 2*(2^k-1)+15`, `K7_SLICE_EXTRA = 4 * cnt` on `k = 7` (`cnt = 257` streamed on `j = 34..41`, `256 <= 256` regs), and `k <= 6, cnt = 2` on `j = 8..33` (`k = 7, cnt >= 2` excluded at `384 > 256`).
- **Honest `W_{2^33}` splits at `j = 33` and `j = 41`:** At `j = 33` (`M = 2^31`), `c0 = 162,186,429,473`, `c1 = 164,333,913,121`, and Rows 2/3 (`X^M -/+ i`, needing `C33`/`C33_neg` in `F_{p^2}`) pay `c2 = c3 = 2 * _c_row(2^30) + 9 * M = 166,178,857,090`. At `j = 41` (`M = 257 * 2^31`), `c0 = 48,244,244,095,106`, `c1 = 48,796,147,392,642`, and Rows 2/3 (`C41`/`C41_neg` in `F_{p^2}`) pay `c2 = c3 = 2 * _c_row(257 * 2^30) + 9 * M = 52,372,731,609,348` (`o2_combine_slice`/`o2_uncombine_slice` verified bit-exact for both `C41` and `C41_neg`, `max = 3,467 < 3,598 = 7 * 514`).
- **Drop schedule (`DROP_FROM_R0 = 41, DROP_FROM_R1 = 42`):** For `j <= 40`, both `M1r0` and `M1r1` stay live across Child 2; at `j = 41`, `M1r1` stays live and `M1r0` is freed (re-transformed one row at a time into `Mo` using one `4*BM` buffer `M1_ret` with `M2r0` live, verified by `ar_sb`). No-drop `(42, 42)` peaks at `1,246,784,982,614,016` B (`24.68` TB over `POOL_CAP`, asserted rejected).

### 6.2 Level-by-Level Node Costs & DP Splits (`j = 31..41`)

| Level `j` | `M_j` | `ar2`, `cnt`, `kmax` | DP Pass Split | `node_D[j]` (exact ops) |
| ---: | ---: | --- | --- | ---: |
| `31` | `536,870,912` | `29, 2, 6` | -- | `24,945,415,977,952` |
| `32` | `1,073,741,824` | `30, 2, 6` | -- | `52,549,693,669,344` |
| `33` | `2,147,483,648` | `31, 2, 6` (`C33/C33_neg` split) | `(5, 5, 5, 5, 5, 6)` | `111,145,926,223,592` |
| `34` | `4,311,744,512` | `24, 257, 7` | `(6, 6, 6, 6)` | `236,891,365,171,744` |
| `35` | `8,623,489,024` | `25, 257, 7` | `(6, 6, 6, 7)` | `498,236,923,827,328` |
| `36` | `17,246,978,048` | `26, 257, 7` | `(6, 6, 7, 7)` | `1,046,220,910,606,656` |
| `37` | `34,493,956,096` | `27, 257, 7` | `(6, 7, 7, 7)` | `2,193,613,299,614,400` |
| `38` | `68,987,912,192` | `28, 257, 7` | `(7, 7, 7, 7)` | `4,592,924,261,033,408` |
| `39` | `137,975,824,384` | `29, 257, 7` | `(5, 6, 6, 6, 6)` | `9,612,625,472,148,416` |
| `40` | `275,951,648,768` | `30, 257, 7` | `(6, 6, 6, 6, 6)` | `20,091,844,902,041,536` |
| `41` | `551,903,297,536` | `31, 257, 7` (`C41/C41_neg` split) | `(6, 6, 6, 6, 7)` | `42,358,280,895,301,600` |

### 6.3 `H-BATCH-2` Enumeration, Instrumented `hgcd3`, & Transparent `cnt = 1` Tables
Inside every Stage D real node (`j = 8..33`, zero cross-sibling batching), five simultaneous same-length groups are verified on toy `deg-60` and `deg-124` recursive `hgcd3` trees in both Appendix A and replay-bound, organizer-executable `experiments/exp_r13_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `>= 2` distinct `(n_in, Mr)` tree shapes, exact `gcd` recovery): `apply_inv_fwd_M1_ab` (`>= 4`, measured `6..6`), `apply_inv_inv_r0_r1` (`>= 2`, measured `2..2`), `mat_mul_fwd_M1_M2` (`>= 4`, measured `8..8`), `mat_mul_inv_R00_R11` (`>= 4`, measured `4..4`), and `q_mul_inv_QR1` (`>= 2`, measured `2..2`). Full-scale `j = 8..41` scheduling and memory co-residency remain unexecuted (`H-BATCH-2` declared score-critical in `claim.json`).

**Exact `cnt = 1` fallbacks (with `exact_mgn = +0.001701` b):**

| Stage D Schedule | `ROW_D` (ops) | `N_max` (ops) | `t_raw` | Raw `norm` | Margined `norm` | vs rival `#1` `9f0843f2` (`81.31453`) | vs prior `45a94a6e` (`81.29939`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Claimed (`cnt = 2`, `k <= 6` for `j <= 33`)** | **`400,872,176,209,437,464`** | **`1,214,281,475,542,296,051`** | `51.1411179` | `81.26006` | **`81.26176`** | **`-0.05277 b`** | **`-0.03763 b`** |
| Fallback (i): `cnt = 1, k <= 7` (resident `256` regs) | `418,837,457,929,787,808` | `1,232,246,757,262,646,395` | `51.1623062` | `81.28125` | `81.28295` | **`-0.03158 b`** | **`-0.01644 b`** |
| Fallback (ii): `cnt = 1, k <= 6` (`ob64` only, `129` regs) | `436,046,874,316,902,272` | `1,249,456,173,649,760,859` | `51.1823154` | `81.30126` | `81.30296` | **`-0.01157 b`** | `+0.00357 b` |

---

## 7. Stages E, F, G & Checked `ABORT` Failure Path

- **Stage E (`ROW_E = 10^12`):** Finite Cantor-Zassenhaus on square-free completely split `h(Y) = gcd(G, Y^Q_ODD - 1)` (`1 <= deg(h) <= 64`, LIFO worklist, `T_max = 512`, `64`-draw coin cap `eps_coin_E <= 2^-55`, worst-case ops `<= 6.144e9 << 10^12`, `> 160x` headroom, `eps_CZ < 2^-242` asserted by exact `P`-based integer binomial sum in Appendix A).
- **Stage F (`ROW_F = 10^13`):** Exact `2^32`-th root lift `s_0 = y^((2^32)^-1 mod Q_ODD)` scanning `s_j = s_0 * xi^j` for `j in [0, 2^31)` and calling literal-load-billed `L(W)` twice (`2 * 439 + 40 = 918` ops/lift -> `2^31 * 918 = 1,971,390,021,632 < 10^13`, `> 5x` headroom).
- **Stage G (`ROW_G = 1,003,252`, `F-COST-04`):** Six inverse-fifth-power exponentiations (`6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) plus `12` affine ops (`2 * 6`) + two `verifier/poseidon.py:digest(..., 13)` checks (`2 * 489 = 978` ops) + `1,000,000` offline tiny-scalar derivation cap (`OpMeter = 32,254 < 252,000`).
- **Deterministic checked `ABORT` contract:** Every Stage D Euclidean step checks `deg(q) <= 1`, Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`. Any violation immediately halts and returns `ABORT` strictly within `N_max` and `FOOTPRINT`.

---

## 8. Reconciled Operation Ledger & `TwoEndedArena` Memory Proof

| Stage | Exact Charged Operations | Share |
| --- | ---: | ---: |
| `ROW_SETUP_ONLINE` (twiddles, Rader-257/43, `3x3` `V^-1`, `D_br`, `C33/C33_neg`, `C41/C41_neg`, cosets) | `10,000,000,000,000` | `0.000824%` |
| `ROW_B` (`293+116+30` `L(W)` eval on `O_1'` + `EXT_GR` + margin) | `10,420,645,334,711,866` | `0.858174%` |
| `ROW_C` (31 Graeffe + Step-1 C2N w/ zero `M-1` + `ODD_C_FP2=33` + 180 `93/96` steps + exit) | `802,967,653,997,143,469` | `66.127006%` |
| `ROW_D` (`moller3` `M_info[j]` + 3-coeff unwrap `59` ops + `4M+1` fold + `2row_top` + 4-row CRT, `j=8..41`, `DROP=(41,42)`, `C33`/`C41` splits) | `400,872,176,209,437,464` | `33.013091%` |
| `ROW_E + ROW_F + ROW_G` (`10^12 + 10^13 + 1,003,252`) | `11,000,001,003,252` | `0.000906%` |
| **`N_max`** (`C(13) = 489`) | **`1,214,281,475,542,296,051`** | **`100.000000%`** |

- **`TwoEndedArena` pool (`D_EV = 73,730`, `D_SB_EV = 73,716`, `lo_b == hi_b == 0`):** Stage C peak `C_PEAK = POOL_CAP = 4 * 32 * N1 = 1,222,107,174,273,024` B. Stage D primary recursive peak (with `m-1` `1D M1r2_t = 4*BM` pushed/popped on `hi` for all `j = 30..41`, `MAX_T1_BM = 25 <= 30`) `D_PEAK = D_SB_PEAK = 1,176,141,360,529,408` B (`96.2388%` of `POOL_CAP`, **`45,965,813,743,616` B = `45.97` TB headroom**).
- **Explicit 4-row CRT outer-loop placement (`j = 41`, `BM_41 = 17,660,905,521,152` B):** `out_M_ntt (16*BM_41)` sits on `lo`, `out_M_coeff (8*BM_41)` sits strictly on `hi` (freed after pre-transform: `PRETX_PK = 2*B_N1 + 26*BM_41 = 1,070,237,130,686,464` B = `87.5731%`), `out_top (4*BM_41)` sits on `hi` during `2row_top` (`TOP_PK = 1,070,237,130,686,464` B = `87.5731%`, writing `(r0t, r1t)` straight into `outer_a[L_lo:]` / `outer_b[L_lo:]` since `2*M_j <= 2*k_j` for all `j = 8..41`), and top-down chunks run with `out_in (4*BM_41) + out_acc (8*BM_41) + out_row (2*BM_41)` on `hi`: **`OUT_PK = 2*B_N1 + 30*BM_41 = 1,140,880,752,771,072` B (`93.3536%` of `POOL_CAP`, `81,226,421,501,952` B headroom)**. Even pinning `out_top (4*BM_41)` live during the chunk loop fits (`2*B_N1 + 34*BM_41 = 1,211,524,374,855,680` B = `99.1341%`), whereas pinning `out_M_coeff (8*BM_41)` on `lo` OOMs (`2*B_N1 + 38*BM_41 = 1,282,167,996,940,288` B = **`104.9145% > POOL_CAP`**, asserted in Appendix A) and `no-drop (42, 42)` OOMs (`1,246,784,982,614,016` B, asserted in Appendix A).
- **Static slab `SLAB_D = 2^39 = 549,755,813,888` B (`M-1`: `j = 48` N/A since `J_MAX = 41 < 48`):** covers `j <= 29` right spine (`SLAB_PEAK_J29 = 169,651,179,520` B incl. `2` GiB scratch = `30.86%`; `m-1` `run_sub_arena` `M1r2_t = 4*BM` gives `SUB_PK_M1R2 = 154,618,810,368` B, `SLAB_USED_M1R2 = 157,062,364,992` B = `28.57%`) plus `VCNT = 3,072` `x_conv` tile (`292,552,704` B) and `tw_tables = 3,518,272` B (explicitly itemizing `K3_43_257_WORDS = 2 * 3 * 43 * 257` = `33,153` `F_{p^2}` = `2,121,792` B for Stage C `k = 41, 42` `odd = (3, 43, 257)` and `O2_TW_WORDS = 4 * 129` = `16,512` B for `j = 33, 41` `O_2` `z_pows`+`z_inv_pows`, zero `FOOTPRINT` change).
- **Code/regs/constants `CODE_REGS = 2^21 = 2,097,152` B (`MAJOR-A`):** straight-line byte check in Appendix A includes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) and asserts both shared (`1,029,504` B = `49.09%`) and `2x`-inlined `Rader-257`/`Rader-43` (`1,525,952` B = `72.76%`) strictly `< 2,097,152` B.
- **`FOOTPRINT = 1,222,656,932,184,064` B** -> raw `log2(FOOTPRINT) = 50.11894108 < 50.11979` (`+0.000849` bits margin).
- **`time_log2`:** raw `log2(N_max / 489) = 51.14111794 < 51.14197` (`+0.000852` bits margin).
- **`normalizedTimeMemoryLog2 = 81.26176`** (`+0.02891` bits vs live `beaa84ee` `81.23285`, `-0.03763` bits vs prior `45a94a6e` `81.29939`, `-0.05277` bits vs rival `#1` `9f0843f2` `81.31453`, `-0.12049` bits vs `accepted` `#1` `f72f86f8` `81.38225`).

---

## 9. Success Probability (`>= 0.39199`) & Heuristic Disclosures

### 9.1 Unconditional Error Terms & Union Bound
- `delta_inv <= ((2^32 * m * N1) + 2 * m) / P < 2^-135` (exact `log2 = -135.76507`), unconditionally via nonvanishing leading term `(-1)^(31m) (D * f_D_r13)^(2^31) c^(2^32 m) != 0 mod P`.
- `eps_coin_A = (1 - P / 2^255)^64 < 2^-64`; `eps_coin_E <= 512 * 2^-64 = 2^-55`; `eps_CZ < 2^-242` (exact `P`-based integer binomial tail verified in Appendix A); `eps_iso = 0` (full `2^31`-coset scan in Stage F).
- `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`, outward-rounded below to `Q_BOUND = 0.3930 < Q_EXACT`.
- Union bound: `p_succ >= 0.3930 - 0.001 - 2^-55 - 2^-64 - 2^-135 - 2^-242 = 0.391999999999999972... > 0.39199 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics
- **`H-ONE` (Odd-Part QR-Root Law):** `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - exp(-1/2) - 2^-350 = 0.393469340287...`). Replay-bound, organizer-executable `experiments/exp_r13_probe.py` (`t_idx < 64`, local public test seed): `22/64` hits (`0.3438`), `mean_qr = 0.3750`, `sample SE = 0.0686`, `hist {0: 42, 1: 20, 2: 2}` (wide Poisson(1/2) SEs `SE(mean) = 0.0884` and `SE(hit_rate) = 0.0610` relative to the `0.0057` mean-rate margin above `0.4943`; out-of-scope calibration keys omitted per `Nulltarnig` numeric-only schema). The 8-bit XOR-mask scan (`103/256` local hits, `0` full collisions) is an 8-bit parity smoke test of the bypass-line formula `L(W)` vs `verifier/poseidon.py:digest(..., 13)`. Sensitivity: `lambda < 0.4943` requires `K = 2` centres (`+1.0` b time).
- **`H-NORMAL` (Half-GCD Quotient-Degree Normality):** `Pr[exists abnormal deg(q) > 1 or d0 - d1 > 1] <= delta_norm = 0.001` (aborted cleanly within `N_max`/`FOOTPRINT`). Replay-bound, organizer-executable `experiments/exp_r13_probe.py` (`t_idx < 32`, local public test seed): `0/2,048` abnormal quotients (`P(0 abn in 32) = 0.9685` at `delta_norm = 0.001`, 95% upper bound `0.0894`; out-of-scope keys omitted). Quantified `Schlupfzahli` outer-window headroom walk: `35 / 53` (`66.0%`, `j = 8..33`) windows sit at `hr = 1` coeff below the `2*M` aliasing threshold (`min_hr = 1`, `0` aliasing). Sensitivity: `delta_norm > 0.00299` erodes the `0.00199` margin above `0.39`.
- **`H-BATCH-2` (Stage D `cnt` Batch Width -- Exact `_c_row_pure` Formula):** Power-of-two Stage D rows (`j = 8..33`, `odd = ()`, incl. `j = 33` split `M_33 = 2^31` and `M_33 // 2 = 2^30`) use `cnt = 2` (`k <= 6` strictly, zero simultaneous `k = 7, cnt >= 2`); Hermitian Stage D rows (`j = 34..41`, `odd = (257,)`, incl. `j = 41` split `M_41 = 257 * 2^31` and `M_41 // 2 = 257 * 2^30`) use `cnt = 257` strictly intrinsic single-polynomial Rader-257 slice streaming (`k <= 7`, 1 slice resident in `256` field regs; exact `_c_row_cnt(Mx) = 257 if Mx % 257 == 0 else (cnt_ovr or 2)`). Measured on toy `deg-60` and `deg-124` `hgcd3` trees (`hgcd_min_bw = 2`, emitted on `t_idx == 0` only); full-scale `j = 8..41` Stage D scheduling and memory co-residency are not executed. Sensitivity: replacing `cnt = 2` with `cnt = 1` across `j = 8..33` leaves `r13_r5` at `81.28295` margined (`-0.03158 b` vs rival `9f0843f2`, `-0.01644 b` vs `45a94a6e`) at `k <= 7` (`256` regs) and `81.30296` margined (`-0.01157 b` vs rival `9f0843f2`, `+0.00357 b` vs `45a94a6e`) at `k <= 6` (`129` regs).

---

## 10. Reproducible Empirical Probe (`experiments/exp_r13_probe.py`)

`experiments/exp_r13_probe.py` (`r13-symmetric-pair-lowbyte-probe`, updated from `r13_r4` SHA `0f67a7cb...` solely for `Nulltarnig` omission of out-of-scope calibration keys so zero `null` or `0`-filled out-of-scope metrics appear in `observations`; `25,555` B `<= 65,536` B cap, SHA-256 `60b231362b88763a28e047691ad9017b608b76eaa7145b3752679011daa77b12`, `<= 8` numeric obs on `t_idx == 0`, `7` on `t_idx = 1..31`, `5` on `t_idx = 32..63`, `3` on `t_idx >= 64`, `5.090s / 5.254s <= 10s` across 256 trials, byte-identical `63,817` B across `PYTHONHASHSEED=0` and `1`, output SHA-256 `5ecf3ee8f1c4fab2ffcdae1107b01b3e5aa8bc2f327afc037a8444d9f7bcbf1a`) verifies the SHA-256 constants pin, cross-checks `L(W)` against the full `21`-round reference `r = 13` permutation on every trial, records `103/256` low-byte hits on local public test seed (`0` full collisions), executes replay-bound `deg-16` / `deg-64` calibrations, and measures `hgcd_min_bw = 2` on `t_idx == 0`.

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
def _meter_slice_loop(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
assert _meter_slice_loop(2) == 13 and _meter_slice_loop(21) == 47 and _meter_slice_loop(128) == 181
assert _meter_slice_loop(257) == 361 and _meter_slice_loop(741) == 1037 and _meter_slice_loop(771) == 1073

# 2. Exact operation ledger (ZERO M-1 discount; hardened ODD_C_REAL / ODD_C_FP2; moller3 + 2row_top + 4-row CRT)
H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
assert K_COS == 741
N1 = K_COS * H_SUB
assert N1 == 9_547_712_299_008
VCNT = 3 * 1024
J_MAX, J_BASE, V_C2N = 41, 29, 42
DROP_FROM_R0, DROP_FROM_R1 = 41, 42
SLAB_BITS = 39
DFT3_VEC = 16
ODD_C_REAL = {3: Fraction(57, 10), 257: Fraction(287, 10)}
ODD_C_FP2 = {3: Fraction(57, 10), 43: Fraction(33), 257: Fraction(33)}
RADER257_VEC = (257 * ODD_C_REAL[257].numerator + ODD_C_REAL[257].denominator - 1) // ODD_C_REAL[257].denominator
assert RADER257_VEC == 7376

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4
# M-1 cleanliness gate: ZERO -(2^kl - 1)/2^kl trivial-twiddle discount anywhere
assert all(OB_PER_POS[k] == 3 * k * (1 << (k - 1)) + 2 * (1 << k) for k in range(1, 8))
assert all(((1 << k) - 1) + 4 * k <= OB_CONST[k] for k in range(1, 8))
assert all(2 * k + (1 << k) - 1 + 15 <= OB_CONST[k] for k in range(3, 8))
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + _meter_slice_loop(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2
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
def pow2_c6(a, cnt=2):
    # Clean M-1 removal: zero -(2^kl-1)/2^kl and zero zu discount
    return Fraction(0) if a == 0 else honest_ob(a, cnt, 6)
def r3p2_c6(N_l, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c6(N_l.bit_length() - 1, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6: return Fraction(2467, 192) + top_opt6(a - 6, a, cnt)
    return pow2_c6(a, cnt) + ODD_C_FP2[3]
@functools.lru_cache(maxsize=None)
def best_1d_zero(Nn, cnt=1):
    best = None
    for odd in ((), (3,), (43,), (257,), (3, 43), (3, 257), (43, 257), (3, 43, 257)):
        pr = math.prod(odd) if odd else 1; a = ceil_log2_frac(Nn, pr)
        if a > 33: continue
        Nf = (1 << a) * pr; assert (P * P - 1) % Nf == 0 and Nf >= Nn
        hm = (a == 33) or any(q in (43, 257) for q in odd)
        oc = sum((ODD_C_FP2[q] for q in odd if q != 3), Fraction(0))
        pr_non3 = math.prod(q for q in odd if q != 3) if odd else 1
        eff_cnt = min(1024, cnt * pr_non3)
        r2 = (r3p2_c6(3 * (1 << min(a, 32)), eff_cnt) if (3 in odd and a >= 6)
              else (pow2_c6(min(a, 32), eff_cnt) + (ODD_C_FP2[3] if 3 in odd else 0))) + (Fraction(7, 2) if a == 33 else 0)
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
    io_setup = nb_io * (2 * k_io_data + 6 + 3 * OB_CONST[k_io] + _meter_slice_loop(VCNT) + 3 + 4) + 2
    ctr = (M_act // bs) * (((2 * bs + 6) + OB_CONST[center_k] + bs + 3) + (3 * bs + 3 * center_k * bs) * VCNT + _meter_slice_loop(VCNT)) + 2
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

c_35 = best_1d_zero(1 << 35, 1)[0]
c2n_n = sum(6 * best_1d_zero(1 << (k + 1), 1)[0] + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq = iq = best_1d_zero(1 << (V_C2N + 1), 1)[0]
m1_star = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10**12
C_STEP1 = c2n_n + m1_star + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 10 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 17 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INF + GEO)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
assert C_GRAEFFE == 63655187980196734 and C_STEP1 == 21287199977177375
assert c_35 == 2958347536450 and c2n_n == 12417332461441540 and fq == 1085695826062299 and m1_star == 3514725641383018
assert C_LOOP == 713322118456853760 and C_EXIT == 4703147582915600 and ROW_C == 802967653997143469

# 3. _OpC metering class & odd-axis kernels (DFT_3, real & F_{p^2} Rader-257, real & F_{p^2} Rader-43, C33/C41 O_2 split)
class _OpC:
    def __init__(self): self.add = self.mul = self.ld = self.st = self.ctrl = 0; self.lc_set = set()
    def tot(self): return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y): self.add += 1; return (x + y) % P
    def s(self, x, y): self.add += 1; return (x - y) % P
    def m(self, x, y): self.mul += 1; return (x * y) % P
    def lc(self, name): self.lc_set.add(name); self.ld += 1

_INV2 = (P + 1) // 2; _INV3 = inv_mod(3); _W3 = prim_root_fp(3); _S3 = ((_W3 - inv_mod(_W3)) * _INV2) % P
_d3_rng = random.Random(3003)
for _ in range(8):
    tv = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3
    t1, t2 = _d3op.a(tv[1], tv[2]), _d3op.s(tv[1], tv[2])
    u3 = _d3op.s(tv[0], _d3op.m(_INV2, t1)); v3 = _d3op.m(_S3, t2)
    y3 = (_d3op.a(tv[0], t1), _d3op.a(u3, v3), _d3op.s(u3, v3))
    _d3op.st += 3; _d3op.ctrl += 2
    assert y3 == tuple(sum(tv[n] * pow(_W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert _d3op.tot() == DFT3_VEC == 16 and Fraction(16, 3) < ODD_C_REAL[3]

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
_dm = _OpC()
cos_hat = [(v * INV128) % P for v in _dif128(cos_t, _dm)]
sin_hat = [(v * INV128) % P for v in _dif128([(sin_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
inv257 = inv_mod(257); two_i257 = (2 * inv257) % P; two_b_i257 = (2 * BETA * inv257) % P
cos_inv_t = [(cos_t[(-r) % 128] * two_i257) % P for r in range(128)]
sin_inv_t = [(sin_t[0] * two_b_i257) % P] + [((-sin_t[128 - r]) * two_b_i257) % P for r in range(1, 128)]
cos_inv_hat = [(v * INV128) % P for v in _dif128(cos_inv_t, _dm)]
sin_inv_hat = [(v * INV128) % P for v in _dif128([(sin_inv_t[j] * W256_P[j]) % P for j in range(128)], _dm)]
assert 0 < _dm.tot() == 4868 < 10**11
def _r257_fwd(vec, charge_2pass=True):
    op = _OpC(); op.ld += 257
    u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if charge_2pass: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    su = u[0]
    for _j in range(1, 128): su = op.a(su, u[_j])
    A0 = op.a(vec[0], su)
    fu = _dif128(u, op); pu = []
    for _j in range(128): op.ld += 1; pu.append(op.m(fu[_j], cos_hat[_j]))
    Re = [op.a(vec[0], x) for x in _dit128(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128(vt, op); pv = []
    for _j in range(128): op.ld += 1; pv.append(op.m(fv[_j], sin_hat[_j]))
    iv = _dit128(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return A0, Re, Im, op
def _r257_inv(A0, Re, Im, c_h, s_h, charge_2pass=True):
    op = _OpC(); op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257; out[0] = op.m(op.a(A0, op.a(sr_sum, sr_sum)), inv257); A0i = op.m(A0, inv257)
    fr = _dif128(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], c_h[j]))
    sr = _dit128(pr, op)
    if charge_2pass: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], W256_P[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], s_h[j]))
    ii = _dit128(pi, op)
    sb = [ii[0]] + [op.m(ii[j], W256I_P[j]) for j in range(1, 128)]; op.ld += 127
    if charge_2pass: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j]); out[ginv[j]] = op.s(ts, sb[j]); out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return out, op

vec257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
_A0_257, _re_257, _im_257, _r257_f2 = _r257_fwd(vec257, True)
_rec_257, _r257_i2 = _r257_inv(_A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat, True)
assert _A0_257 == sum(vec257) % P and _rec_257 == vec257
assert _r257_f2.tot() == 7351 <= 257 * ODD_C_REAL[257] and _r257_i2.tot() == 7355 <= 257 * ODD_C_REAL[257]
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc
# F_{p^2} Rader-257 bound check (<= 2 * 257 * ODD_C_FP2[257] = 16,962)
_vi257 = [(654321 * i * i + 12345 * i + 9) % P for i in range(257)]
_a0r, _rer, _imr, _or1 = _r257_fwd(vec257, True); _a0i, _rei, _imi, _or2 = _r257_fwd(_vi257, True)
_ocb257 = _OpC(); _ocb257.ld += 514
_Xr257 = [(_ocb257.a(_rer[k], _ocb257.m(BETA, _imi[k])), _ocb257.a(_imr[k], _rei[k])) for k in range(128)]
_Xn257 = [(_ocb257.s(_rer[k], _ocb257.m(BETA, _imi[k])), _ocb257.s(_rei[k], _imr[k])) for k in range(128)]
_ocb257.st += 514; _ocb257.ctrl += _meter_slice_loop(128)
assert _or1.tot() + _or2.tot() + _ocb257.tot() == 16679 <= 2 * 257 * ODD_C_FP2[257]
assert 2 * _r257_i2.tot() + _ocb257.tot() == 16687 <= 2 * 257 * ODD_C_FP2[257]
for k in (0, 1, 63, 127):
    for ei, got in ((gpows[k], _Xr257[k]), (gpows[k + 128], _Xn257[k])):
        z = fp2_pow(Z257, ei); acc = (0, 0); zp = (1, 0)
        for j in range(257): acc = fp2_add(acc, fp2_mul((vec257[j], _vi257[j]), zp)); zp = fp2_mul(zp, z)
        assert got == acc

# Bit-exact _OpC-metered real & F_{p^2} Rader-43 (verifies ODD_C_FP2[43] = 33 for Stage C best_1d_zero)
Z43 = prim_root_fp2(43); assert fp2_pow(Z43, P) == fp2_conj(Z43)
g43 = 3; gp43 = [pow(g43, j, 43) for j in range(42)]; gi43 = [pow(g43, (-j) % 42, 43) for j in range(42)]
cos43 = [fp2_pow(Z43, gp43[j])[0] for j in range(21)]; sin43 = [fp2_pow(Z43, gp43[j])[1] for j in range(21)]
def _k2(a, b, op):
    p0 = op.m(a[0], b[0]); p1 = op.m(a[1], b[1]); p2 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return [p0, op.s(op.s(p2, p0), p1), p1]
def _k3(a, b, op):
    p0 = op.m(a[0], b[0]); p1 = op.m(a[1], b[1]); p2 = op.m(a[2], b[2])
    p01 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1])); p02 = op.m(op.a(a[0], a[2]), op.a(b[0], b[2])); p12 = op.m(op.a(a[1], a[2]), op.a(b[1], b[2]))
    return [p0, op.s(op.s(p01, p0), p1), op.a(op.s(op.s(p02, p0), p2), p1), op.s(op.s(p12, p1), p2), p2]
def _k4(a, b, op):
    lo = _k2(a[:2], b[:2], op); hi = _k2(a[2:], b[2:], op)
    md = _k2([op.a(a[0], a[2]), op.a(a[1], a[3])], [op.a(b[0], b[2]), op.a(b[1], b[3])], op)
    o = [lo[0], lo[1], lo[2], 0, hi[0], hi[1], hi[2]]
    for i in range(3):
        mv = op.s(op.s(md[i], lo[i]), hi[i]); o[2 + i] = mv if (2 + i == 3) else op.a(o[2 + i], mv)
    return o
def _k7(a, b, op):
    lo = _k4(a[:4], b[:4], op); hi = _k3(a[4:], b[4:], op)
    md = _k4([op.a(a[0], a[4]), op.a(a[1], a[5]), op.a(a[2], a[6]), a[3]], [op.a(b[0], b[4]), op.a(b[1], b[5]), op.a(b[2], b[6]), b[3]], op)
    o = lo + [0] + hi
    for i in range(7):
        mv = op.s(md[i], lo[i])
        if i < 5: mv = op.s(mv, hi[i])
        o[4 + i] = mv if (4 + i == 7) else op.a(o[4 + i], mv)
    return o
def _c21_pre(h): return [[(h[j] + pow(_W3, r, P) * h[j + 7] + pow(_W3, 2 * r, P) * h[j + 14]) % P for j in range(7)] for r in range(3)]
def _c21_op(x, h_rows, neg, op):
    xs = [op.s(0, x[j]) if (neg and (j & 1)) else x[j] for j in range(21)]; s3 = []
    for j in range(7):
        a0, a1, a2 = xs[j], xs[j + 7], xs[j + 14]; t1 = op.a(a1, a2); t2 = op.s(a1, a2)
        u3 = op.s(a0, op.m(_INV2, t1)); v3 = op.m(_S3, t2); s3.append((op.a(a0, t1), op.a(u3, v3), op.s(u3, v3)))
    out_r = []
    for r in range(3):
        pr = _k7([s3[j][r] for j in range(7)], h_rows[r], op); al = pow(_W3, r, P)
        out_r.append([pr[j] if j == 6 else (op.a(pr[j], pr[j + 7]) if r == 0 else op.a(pr[j], op.m(pr[j + 7], al))) for j in range(7)])
    res = [0] * 21
    for j in range(7):
        y0, y1, y2 = out_r[0][j], out_r[1][j], out_r[2][j]; t1 = op.a(y1, y2); t2 = op.s(y1, y2)
        u3 = op.s(y0, op.m(_INV2, t1)); v3 = op.m(_S3, t2); res[j], res[j + 7], res[j + 14] = op.a(y0, t1), op.s(u3, v3), op.a(u3, v3)
    if neg:
        for j in range(1, 21, 2): res[j] = op.s(0, res[j])
    return res
cos43_pre = _c21_pre([(v * _INV3) % P for v in cos43])
sin43_pre = _c21_pre([(v * (P - _INV3 if (j & 1) else _INV3)) % P for j, v in enumerate(sin43)])
def _r43_real(v):
    o = _OpC(); o.ld += 43 + 42
    u = [o.a(v[gi43[j]], v[gi43[j + 21]]) for j in range(21)]; vv = [o.s(v[gi43[j]], v[gi43[j + 21]]) for j in range(21)]
    su = u[0]
    for j in range(1, 21): su = o.a(su, u[j])
    a0 = o.a(v[0], su); re = [o.a(v[0], x) for x in _c21_op(u, cos43_pre, False, o)]; im = _c21_op(vv, sin43_pre, True, o)
    o.st += 43; o.ctrl += _meter_slice_loop(21)
    return a0, re, im, o
_r43_rng = random.Random(4343)
_v43r = [_r43_rng.randrange(P) for _ in range(43)]; _v43i = [_r43_rng.randrange(P) for _ in range(43)]
_a43r, _re43r, _im43r, _op43r = _r43_real(_v43r); _a43i, _re43i, _im43i, _op43i = _r43_real(_v43i)
_ocb43 = _OpC(); _ocb43.ld += 84 + 2
_Xr43 = [(_ocb43.a(_re43r[k], _ocb43.m(BETA, _im43i[k])), _ocb43.a(_im43r[k], _re43i[k])) for k in range(21)]
_Xn43 = [(_ocb43.s(_re43r[k], _ocb43.m(BETA, _im43i[k])), _ocb43.s(_re43i[k], _im43r[k])) for k in range(21)]
_ocb43.st += 84 + 2; _ocb43.ctrl += _meter_slice_loop(21)
assert _a43r == sum(_v43r) % P and _op43r.tot() == 1217 <= 43 * ODD_C_FP2[43]
assert _op43r.tot() + _op43i.tot() + _ocb43.tot() == 2779 <= 2 * 43 * ODD_C_FP2[43]
for k in (0, 1, 10, 20):
    for ei, got in ((gp43[k], _Xr43[k]), (gp43[k + 21], _Xn43[k])):
        z = fp2_pow(Z43, ei); acc = (0, 0); zp = (1, 0)
        for j in range(43): acc = fp2_add(acc, fp2_mul((_v43r[j], _v43i[j]), zp)); zp = fp2_mul(zp, z)
        assert got == acc

# W_{2^33} real split roots for j=33 (C33, C33_neg) and j=41 (C41, C41_neg) + O_2 combine/uncombine
W32 = prim_root_fp(1 << 32); I4 = pow(W32, 1 << 30, P); _NEG_I4 = (-I4) % P
assert (I4 * I4) % P == P - 1
C33 = sqrt_fp((W32 * inv_mod(BETA)) % P); C33_neg = sqrt_fp((inv_mod(W32) * inv_mod(BETA)) % P)
assert fp2_pow((0, C33), 1 << 31) == (I4, 0) and fp2_pow((0, C33), P) == (0, (-C33) % P)
assert fp2_pow((0, C33_neg), 1 << 31) == (_NEG_I4, 0) and fp2_pow((0, C33_neg), P) == (0, (-C33_neg) % P)
G0_41 = pow(W32, pow(257, -1, 1 << 32), P); assert pow(G0_41, 257, P) == W32 and pow(G0_41, (P - 1) // 2, P) == P - 1
C41 = sqrt_fp((G0_41 * inv_mod(BETA)) % P); C41_neg = sqrt_fp((inv_mod(G0_41) * inv_mod(BETA)) % P)
assert fp2_pow((0, C41), 257 * (1 << 31)) == (I4, 0) and fp2_pow((0, C41), P) == (0, (-C41) % P)
assert fp2_pow((0, C41_neg), 257 * (1 << 31)) == (_NEG_I4, 0) and fp2_pow((0, C41_neg), P) == (0, (-C41_neg) % P)

def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops, out = 5, [0] * 514; out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        cs, ds = (c * sc) % P, (d * sc) % P; zr, zi = z_pows[k]; uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (cs * uzr) % P, (ds * uzi) % P; p3 = ((cs + ds) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1):2 + 4 * k] = [(a + er) % P, (b + ei) % P, (a - er) % P, (b - ei) % P]; ops += 24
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
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P; ops += 24
    return fe_h, fo_h, ops
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly): p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
_zp = [fp2_pow(Z257, k) for k in range(129)]; _zip = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
_zsq = fp2_mul(Z257, Z257); _r41 = random.Random(1341)
for _sc_v, _w_tw in ((C41, W32), (C41_neg, inv_mod(W32))):
    _asq = (BETA * _sc_v * _sc_v) % P
    def _herm_sq(poly):
        out = [0] * 257
        for k in range(129):
            v = _peval_fp2(poly, fp2_mul((_asq, 0), fp2_pow(_zsq, k)))
            if k == 0: assert v[1] == 0; out[0] = v[0]
            else: out[2 * k - 1], out[2 * k] = v[0], v[1]
        return out
    _fa, _fb = [_r41.randrange(P) for _ in range(514)], [_r41.randrange(P) for _ in range(514)]
    _ca, _op_c = o2_combine_slice(_herm_sq(_fa[0::2]), _herm_sq(_fa[1::2]), _sc_v, _zp)
    _cb, _ = o2_combine_slice(_herm_sq(_fb[0::2]), _herm_sq(_fb[1::2]), _sc_v, _zp)
    _cc = [0] * 514; _cc[0], _cc[1] = fp2_mul((_ca[0], _ca[1]), (_cb[0], _cb[1]))
    for k in range(1, 129):
        pp = fp2_mul((_ca[2 + 4 * (k - 1)], _ca[2 + 4 * (k - 1) + 1]), (_cb[2 + 4 * (k - 1)], _cb[2 + 4 * (k - 1) + 1]))
        pm = fp2_mul((_ca[2 + 4 * (k - 1) + 2], _ca[2 + 4 * (k - 1) + 3]), (_cb[2 + 4 * (k - 1) + 2], _cb[2 + 4 * (k - 1) + 3]))
        _cc[2 + 4 * (k - 1):2 + 4 * k] = [pp[0], pp[1], pm[0], pm[1]]
    _fer, _for, _op_u = o2_uncombine_slice(_cc, inv_mod(_sc_v), _zip)
    _fcw = [0] * 514
    for i in range(514):
        for j in range(514):
            k = i + j
            if k >= 514: _fcw[k - 514] = (_fcw[k - 514] + _fa[i] * _fb[j] * _w_tw) % P
            else: _fcw[k] = (_fcw[k] + _fa[i] * _fb[j]) % P
    assert _fer == [(2 * x) % P for x in _herm_sq(_fcw[0::2])] and _for == [(2 * x) % P for x in _herm_sq(_fcw[1::2])]
    assert _op_c == 3077 and _op_u == 3079 and max(_op_c + 387, _op_u + 388) == 3467 < 7 * 514

# 4. Stage D: Moller pure-matrix HGCD (M_info[j] pin + 3-coeff CRT3 unwrap + 4M+1 fold + coeff deg-1 divmod/Q*R1) + outer 2row_top + explicit 4-row CRT
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
M_info = {j: (M_of[j], "1D_real" if j <= 32 else ("1D_split" if j == 33 else "1D_herm"), () if j <= 33 else (257,)) for j in range(8, J_MAX + 1)}
for j in range(8, J_MAX + 1):
    assert (P * P - 1) % (4 * M_of[j]) == 0
    assert 4 * M_info[j][0] >= (1 << j)
    assert 2 * M_of[j] <= 2 * ((1 << (j - 1)) - 2)  # 2row_top fits inside outer_a[L_lo:deg]
    if 34 <= j <= J_MAX:
        assert (P - 1) % (4 * (1 << (j - 10))) == 0 or j == 41
        assert 3 * M_info[j][0] - 1 >= 3 * (1 << (j - 2)) + 1 and 4 * M_info[j][0] >= (1 << j) + 1
    if j >= 9:
        _kt_j = (1 << (j - 1)) - 2
        assert _kt_j <= 4 * M_info[j - 1][0] and (1 << (j - 1)) <= 4 * M_info[j - 1][0]
assert M_info[41][0] == M_of[41] == 257 * (1 << 31)

T1_LIN_R, T2_LIN_R, OUT_LIN_R = 116, 84, 120
T1_LIN_H, T2_LIN_H, OUT_LIN_H = 160, 144, 162
RO_FOLD_4R, RO_FOLD_2R = 72, 36
OUT_2ROW_TOP_R, OUT_2ROW_TOP_H = 76, 104
OUT_LIN_4R_R, OUT_LIN_4R_H = 152, 212

def _fp2_m3(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
def _fp2_m4(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(a[0], b[1]); p4 = op.m(a[1], b[0])
    return op.a(p1, op.m(BETA, p2)), op.a(p3, p4)
def _fold2_2m_op(p, op, Mlen):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1 = [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]; r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); op.st += 2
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
    # Explicitly handles len(p) == 4*Mlen + 1: X^{4M} == 1 mod (X^M-1)(X^M+1)(X^M-I4) adds p[4*M] into a0 (+2 ops)
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        if kk == 0 and len(p) > 4 * Mlen: op.ld += 1; a0 = op.a(a0, p[4 * Mlen])
        e = op.a(a0, a2); o = op.a(a1, a3)
        r0[kk] = op.a(e, o); r1[kk] = op.s(e, o); r2[kk] = op.a(op.s(a0, a2), op.m(i4v, op.s(a1, a3))); op.st += 3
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
    da, db = len(r0) - 1, len(r1) - 1
    assert da == db + 1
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
def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, yy in enumerate(b): out[i + j] = (out[i + j] + x * yy) % P
    return out

# All 12 linear budgets _OpC-checked (= 1 fails!)
_Mm_r = 32; _wMr = prim_root_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
_g0_map = {1: 1, P - 1: prim_root_fp(2 * _Mm_r), I4: prim_root_fp(4 * _Mm_r), _NEG_I4: inv_mod(prim_root_fp(4 * _Mm_r))}
def _fwd_1dr(poly, g):
    g0 = _g0_map[g]; assert pow(g0, _Mm_r, P) == g; pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * kk) % _Mm_r, P) for s in range(_Mm_r)) % P for kk in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = _g0_map[g]
    return [(sum(spec[kk] * pow(_wMri, (s * kk) % _Mm_r, P) for kk in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]

_rl = random.Random(1304)
_M1_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]

_op_f32_chk = _OpC(); _fold3_2m_op([1] * (2 * _Mm_r), _op_f32_chk, _Mm_r, I4); _fold3_2m_op([1] * (2 * _Mm_r), _op_f32_chk, _Mm_r, I4)
_op_f34_chk = _OpC(); _fold3_4m_op([1] * (4 * _Mm_r), _op_f34_chk, _Mm_r, I4); _fold3_4m_op([1] * (4 * _Mm_r), _op_f34_chk, _Mm_r, I4)
_op_f34_a4m = _OpC(); _fold3_4m_op([1] * (4 * _Mm_r + 1), _op_f34_a4m, _Mm_r, I4); _fold3_4m_op([1] * (4 * _Mm_r + 1), _op_f34_a4m, _Mm_r, I4)
_op_uw_chk = _OpC(); _unwrap_crt3_3coeff([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 4, _op_uw_chk)
assert _op_uw_chk.tot() == 59 and _op_uw_chk.ld == 19 and _op_uw_chk.mul == 14 and _op_uw_chk.add == 14 and _op_uw_chk.st == 12
_op_crt3_chk = _OpC()
for _ in range(2 * _Mm_r):
    _op_crt3_chk.ld += 3; _s = _op_crt3_chk.a(1, 2); _c1 = _op_crt3_chk.s(1, 2); _ = _op_crt3_chk.a(_c1, _c1)
    _d = _op_crt3_chk.s(3, _op_crt3_chk.m(I4, _c1)); _ = _op_crt3_chk.a(_s, _d); _ = _op_crt3_chk.s(_s, _d); _op_crt3_chk.st += 3
assert _op_f32_chk.tot() == 18 * _Mm_r and _op_f34_chk.tot() == 30 * _Mm_r and _op_f34_a4m.tot() == 30 * _Mm_r + 4 and _op_crt3_chk.tot() == 26 * _Mm_r
assert _op_f34_chk.tot() - _op_f32_chk.tot() - 8 * _Mm_r == 4 * _Mm_r

_op_rt1 = _OpC(); _op_rt1.lc("I4")
_fold3_4m_op([1] * (4 * _Mm_r + 1), _op_rt1, _Mm_r, I4); _fold3_4m_op([1] * (4 * _Mm_r + 1), _op_rt1, _Mm_r, I4)
for _ in range(3 * _Mm_r):
    _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(6, 4)); _op_rt1.st += 2
for _ in range(2 * _Mm_r):
    _op_rt1.ld += 3; _s = _op_rt1.a(1, 2); _c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(_c1, _c1)
    _d = _op_rt1.s(3, _op_rt1.m(I4, _c1)); _ = _op_rt1.a(_s, _d); _ = _op_rt1.s(_s, _d); _op_rt1.st += 3
_unwrap_crt3_3coeff([1] * (3 * _Mm_r), [1] * (3 * _Mm_r), _Mm_r, 2, 3, 4, _op_rt1)  # exact 59-op 3-coeff CRT3 unwrap

# Coeff-domain deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 _OpC check (<< 63.75*M at j=34..41 and 64.00*M at j<=33)
_dmqr_met = {}
for _Mdq in (64, 86):
    _r1dq = [_rl.randrange(P) for _ in range(3 * _Mdq)] + [_rl.randrange(1, P)]
    _qdq_ref = [_rl.randrange(P), _rl.randrange(1, P)]; _remdq_ref = [_rl.randrange(P) for _ in range(3 * _Mdq)]
    _r0dq = poly_mul(_qdq_ref, _r1dq)
    for _ii, _vv in enumerate(_remdq_ref): _r0dq[_ii] = (_r0dq[_ii] + _vv) % P
    _R1dq = [[[_rl.randrange(P) for _ in range(_Mdq)] for _ in range(2)] for _ in range(2)]
    _op_dq = _OpC()
    _qdq_got, _remdq_got = _coeff_divmod_deg1_op(_r0dq, _r1dq, _op_dq)
    _R1dq_got = _coeff_qr1_op(_R1dq, _qdq_got, _op_dq)
    assert _qdq_got == _qdq_ref and _remdq_got == _remdq_ref
    for _cc in range(2):
        _pq = poly_mul([(-_qdq_ref[0]) % P, (-_qdq_ref[1]) % P], _R1dq[1][_cc])
        assert _R1dq_got[1][_cc] == [((_R1dq[0][_cc][_ii] if _ii < len(_R1dq[0][_cc]) else 0) + (_pq[_ii] if _ii < len(_pq) else 0)) % P for _ii in range(max(len(_R1dq[0][_cc]), len(_pq)))]
        assert len(_R1dq_got[1][_cc]) == _Mdq + 1
    assert _op_dq.mul >= 381 + 10 * _Mdq and _op_dq.tot() <= 63 * _Mdq
    _dmqr_met[_Mdq] = round(_op_dq.tot() / _Mdq, 3)

# B-1 (Wave-11b): Unfused in-place NTT-domain q_hat update of R1q[1][0..1] + midQ-only metering + derived _b7_wc (MAJOR-A)
# Active regimes in r=13: 1D Real (j=8..32), 1D Real-split (j=33), 1D Herm 4m/3m (j=34..41). 2D_fp is N/A (J_MAX=41 < 49).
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
        while len(nu) > 1 and nu[-1] == 0: nu.pop()
        out[1][idx] = nu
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
    # Calls REAL _fp2_m3 (4 mul + 5 add = 9 ops) / _fp2_m4 (5 mul + 2 add = 7 ops): zero Karatsuba add undercount!
    mfn = _fp2_m3 if is_3m else _fp2_m4
    op.lc("BETA"); op.lc("C_sc"); op.ld += 4; op.mul += 2
    for _ri in (0, 1):
        for _ in range(Mlen // 2):
            op.ld += 2; op.mul += 3; op.add += 1  # load (xr,xi) + sc*(BETA*xi, xr) + nq0
            for _c in (0, 1):
                op.ld += 4
                _pr = mfn((3, 5), (7, 11), op)
                _ = (op.a(1, _pr[0]), op.a(2, _pr[1])); op.st += 2
# Verify _fp2_m3 / _fp2_m4 exact primitive op counts directly
_op_m3_u, _op_m4_u = _OpC(), _OpC()
_fp2_m3((3, 5), (7, 11), _op_m3_u); _fp2_m4((3, 5), (7, 11), _op_m4_u)
assert (_op_m3_u.mul, _op_m3_u.add, _op_m3_u.tot()) == (4, 5, 9)
assert (_op_m4_u.mul, _op_m4_u.add, _op_m4_u.tot()) == (5, 2, 7)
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
    if _Mm_q >= 64: assert _op_mq_only.tot() + _ou1h3.tot() <= _lump_q + (T2_LIN_H - 136) * _Mm_q - 1
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Exhaustive per-level B-1 check across ALL j = 8..41 (j=33 split checked vs both Real & Herm; j=41 asym kr0=False, kr1=True)
for _jq in range(8, J_MAX + 1):
    _Mq = M_info[_jq][0]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j  # early-return midQ_only + coeff qmul(M) fits lump[j] alone
    if _jq <= 32:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    elif _jq == 33:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
assert (DROP_FROM_R0, DROP_FROM_R1) == (41, 42) and J_MAX == 41 < 49  # 2D_fp N/A
# B-1 bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q (deg(R1q)=M, deg(Ro)=2M-1)
_R1f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_rl.randrange(P), _rl.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [[((_R1f_r[0][cc][ii] if ii < len(_R1f_r[0][cc]) else 0) + (poly_mul(_nq_b1, _R1f_r[1][cc])[ii] if ii < len(poly_mul(_nq_b1, _R1f_r[1][cc])) else 0)) % P for ii in range(_Mm_r + 1)] for cc in range(2)]]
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
        _pa_b1, _pb_b1 = poly_mul(_R2f_r[rr][0], _R1q_b1_ref[0][cc]), poly_mul(_R2f_r[rr][1], _R1q_b1_ref[1][cc])
        _ref_b1 = [((_pa_b1[kk] if kk < len(_pa_b1) else 0) + (_pb_b1[kk] if kk < len(_pb_b1) else 0)) % P for kk in range(max(len(_pa_b1), len(_pb_b1)))]
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# B-1 bit-exact check (1D Herm, M=86=2*43, r=0,1): unfused NTT-domain q_hat update + real _fp2_m4 / _fp2_m3 (40*M+8)
_Mh_b1 = 86; _zMh_b1 = fp2_mul((P - 1, 0), Z43); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh_b1) == (1, 0) and fp2_pow(_aMh_b1, _Mh_b1) == (P - 1, 0)
_R1h_b1 = [[[_rl.randrange(P) for _ in range(_Mh_b1)] for _ in range(2)] for _ in range(2)]
_pq_hb1 = poly_mul(_nq_b1, _R1h_b1[1][0])
_R1qh_b1 = [((_R1h_b1[0][0][ii] if ii < len(_R1h_b1[0][0]) else 0) + (_pq_hb1[ii] if ii < len(_pq_hb1) else 0)) % P for ii in range(_Mh_b1 + 1)]
assert len(_R1qh_b1) == _Mh_b1 + 1
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh_b1 // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = fp2_add(_peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_b1 // 2): assert _got_h[1] == 0
        else: assert fp2_conj(_got_h) == _peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_b1 - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_b1, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_b1, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_b1 + 8 and _oh_qh3.tot() == 40 * _Mh_b1 + 8

_op_ro3 = _OpC(); _op_ro3.lc("I4")
_afr, _bfr = _fold3_2m_op(_a_r, _op_ro3, _Mm_r, I4), _fold3_2m_op(_b_r, _op_ro3, _Mm_r, I4); _r1d_t1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, I4), (inv_mod(4), inv_mod(4), _INV2))):
    _me = [[_fwd_1dr(_M1_r[rr][cc], _g) for cc in range(2)] for rr in range(2)]
    _ae, _be = _fwd_1dr(_afr[_ri], _g), _fwd_1dr(_bfr[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for kk in range(_Mm_r):
        _op_ro3.ld += 6
        _o0[kk] = _op_ro3.a(_op_ro3.m(_me[0][0][kk], _ae[kk]), _op_ro3.m(_me[0][1][kk], _be[kk]))
        _o1[kk] = _op_ro3.a(_op_ro3.m(_me[1][0][kk], _ae[kk]), _op_ro3.m(_me[1][1][kk], _be[kk])); _op_ro3.st += 2
    _r1d_t1.append((_inv_1dr(_o0, _g, _sc), _inv_1dr(_o1, _g, _sc)))
for _pi in range(2):
    r0, r1, r2 = _r1d_t1[0][_pi], _r1d_t1[1][_pi], _r1d_t1[2][_pi]; o = [0] * (3 * _Mm_r)
    for kk in range(_Mm_r):
        _op_ro3.ld += 3; s = _op_ro3.a(r0[kk], r1[kk]); c1 = _op_ro3.s(r0[kk], r1[kk]); o1 = _op_ro3.a(c1, c1)
        d = _op_ro3.s(r2[kk], _op_ro3.m(I4, c1)); o[kk] = _op_ro3.a(s, d); o[_Mm_r + kk] = o1; o[2 * _Mm_r + kk] = _op_ro3.s(s, d); _op_ro3.st += 3
    _p0, _p1 = poly_mul(_M1_r[_pi][0], _a_r), poly_mul(_M1_r[_pi][1], _b_r)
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
        _pa, _pb = poly_mul(_M2_r[rr][0], _M1_r[0][cc]), poly_mul(_M2_r[rr][1], _M1_r[1][cc])
        assert _o2 == [((_pa[kk] if kk < len(_pa) else 0) + (_pb[kk] if kk < len(_pb) else 0)) % P for kk in range(2 * _Mm_r)]
assert _op_rt1.tot() + 8 * _Mm_r <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + 8 * _Mm_r <= T2_LIN_R * _Mm_r
assert _op_ro3.tot() + _op_rov.tot() <= OUT_LIN_R * _Mm_r

_Mh_lin = 86; _h_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, I4); _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1])); _oh1.st += 4
    for _ in range(2 * _Mh_lin):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _unwrap_crt3_3coeff([1] * (3 * _Mh_lin), [1] * (3 * _Mh_lin), _Mh_lin, 2, 3, 4, _oh1)  # exact 59-op 3-coeff CRT3 unwrap
    _oho = _OpC(); _oho.lc("I4"); _oho.lc("BETA")
    _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, I4); _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oho.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oho); _t01 = _mfn((7, 8), (3, 4), _oho); _ = (_oho.a(_t00[0], _t01[0]), _oho.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oho); _t11 = _mfn((11, 12), (3, 4), _oho); _ = (_oho.a(_t10[0], _t11[0]), _oho.a(_t10[1], _t11[1])); _oho.st += 4
    for _ in range(2 * _Mh_lin):
        _oho.ld += 3; _s = _oho.a(1, 2); _c1 = _oho.s(1, 2); _ = _oho.a(_c1, _c1)
        _d = _oho.s(3, _oho.m(I4, _c1)); _ = _oho.a(_s, _d); _ = _oho.s(_s, _d); _oho.st += 3
    _oh_ov = _OpC()
    for _ in range(2 * 3 * _Mh_lin): _oh_ov.ld += 2; _ = _oh_ov.a(1, 2); _oh_ov.st += 1
    _oh2 = _OpC(); _oh2.lc("BETA")
    for _ in range(2 * (_Mh_lin // 2)):
        _oh2.ld += 16
        for _ in range(4):
            _t0 = _mfn((1, 2), (3, 4), _oh2); _t1 = _mfn((5, 6), (7, 8), _oh2); _ = (_oh2.a(_t0[0], _t1[0]), _oh2.a(_t0[1], _t1[1]))
        _oh2.st += 8
    for _ in range(4 * _Mh_lin): _oh2.ld += 2; _ = _oh2.a(1, 2); _ = _oh2.s(1, 2); _oh2.st += 2
    assert _oh1.tot() + 8 * _Mh_lin <= T1_LIN_H * _Mh_lin and _oh2.tot() + 8 * _Mh_lin <= T2_LIN_H * _Mh_lin
    assert _oho.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh_lin
    _h_met[_lbl] = (round((_oh1.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oh2.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oho.tot() + _oh_ov.tot()) / _Mh_lin, 3))

_op_rf2 = _OpC()
for _ in range(4): _fold2_2m_op([1] * (2 * _Mm_r), _op_rf2, _Mm_r)
assert _op_rf2.tot() <= RO_FOLD_2R * _Mm_r
_op_t2r = _OpC(); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r); _fold2_4m_op([1] * (4 * _Mm_r), _op_t2r, _Mm_r)
for _ in range(2 * _Mm_r):
    _op_t2r.ld += 6; _ = _op_t2r.a(_op_t2r.m(1, 2), _op_t2r.m(3, 4)); _ = _op_t2r.a(_op_t2r.m(5, 2), _op_t2r.m(6, 4)); _op_t2r.st += 2
for _ in range(2 * _Mm_r): _op_t2r.ld += 2; _ = _op_t2r.a(1, 2); _ = _op_t2r.s(1, 2); _op_t2r.st += 2
for _ in range(4 * _Mm_r): _op_t2r.ld += 1; _op_t2r.st += 1
for _ in range(4 * _Mm_r): _op_t2r.st += 1
assert _op_t2r.tot() <= OUT_2ROW_TOP_R * _Mm_r
_t2h_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _ot = _OpC(); _ot.lc("BETA"); _fold2_4m_op([1] * (4 * _Mh_lin), _ot, _Mh_lin); _fold2_4m_op([1] * (4 * _Mh_lin), _ot, _Mh_lin)
    for _ in range(2 * (_Mh_lin // 2)):
        _ot.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _ot); _t01 = _mfn((7, 8), (3, 4), _ot); _ = (_ot.a(_t00[0], _t01[0]), _ot.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _ot); _t11 = _mfn((11, 12), (3, 4), _ot); _ = (_ot.a(_t10[0], _t11[0]), _ot.a(_t10[1], _t11[1])); _ot.st += 4
    for _ in range(2 * _Mh_lin): _ot.ld += 2; _ = _ot.a(1, 2); _ = _ot.s(1, 2); _ot.st += 2
    for _ in range(4 * _Mh_lin): _ot.ld += 1; _ot.st += 1
    for _ in range(4 * _Mh_lin): _ot.st += 1
    assert _ot.tot() <= OUT_2ROW_TOP_H * _Mh_lin
    _t2h_met[_lbl] = round(_ot.tot() / _Mh_lin, 3)

# Explicit 4-row CRT outer loop X^M - {1, -1, i, -i}: real M=32 bit-exact + Herm M=86 3m/4m + Herm M=258 bit-exact
_Ro_r = [[[_rl.randrange(P) for _ in range(2 * _Mm_r - 2)] for _ in range(2)] for _ in range(2)]
_ach_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _bch_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
assert len(_Ro_r[0][0]) + len(_ach_r) - 1 == 4 * _Mm_r - 5 < 4 * _Mm_r
_op_rf4 = _OpC(); _op_rf4.lc("I4")
_Ro_f = [[_fold4_op(_Ro_r[rr][cc], _op_rf4, _Mm_r, I4) for cc in range(2)] for rr in range(2)]
assert _op_rf4.tot() <= RO_FOLD_4R * _Mm_r
_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
_af4 = _fold4_op(_ach_r, _op_o4r, _Mm_r, I4); _bf4 = _fold4_op(_bch_r, _op_o4r, _Mm_r, I4); _o4_rows = []
for _ri, _g in enumerate((1, P - 1, I4, _NEG_I4)):
    _me = [[_fwd_1dr(_Ro_f[rr][cc][_ri], _g) for cc in range(2)] for rr in range(2)]
    _ae, _be = _fwd_1dr(_af4[_ri], _g), _fwd_1dr(_bf4[_ri], _g); _o0, _o1 = [0] * _Mm_r, [0] * _Mm_r
    for kk in range(_Mm_r):
        _op_o4r.ld += 6
        _o0[kk] = _op_o4r.a(_op_o4r.m(_me[0][0][kk], _ae[kk]), _op_o4r.m(_me[0][1][kk], _be[kk]))
        _o1[kk] = _op_o4r.a(_op_o4r.m(_me[1][0][kk], _ae[kk]), _op_o4r.m(_me[1][1][kk], _be[kk])); _op_o4r.st += 2
    _o4_rows.append((_inv_1dr(_o0, _g, inv_mod(4)), _inv_1dr(_o1, _g, inv_mod(4))))
_o4_got = _crt4_2p(_o4_rows, _op_o4r, _Mm_r, _NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = poly_mul(_Ro_r[_pi_out][0], _ach_r), poly_mul(_Ro_r[_pi_out][1], _bch_r)
    assert len(_p0) == 4 * _Mm_r - 5
    assert _o4_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _Mm_r)]
    for _ in range(4 * _Mm_r): _op_o4r.ld += 2; _ = _op_o4r.a(1, 2); _op_o4r.st += 1
assert _op_o4r.tot() <= OUT_LIN_4R_R * _Mm_r
_op_rf4h = _OpC(); _op_rf4h.lc("I4")
for _ in range(4): _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _op_rf4h, _Mh_lin, I4)
assert _op_rf4h.tot() <= RO_FOLD_4R * _Mh_lin
_o4h_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _oo = _OpC(); _oo.lc("I4"); _oo.lc("-I4"); _oo.lc("BETA")
    _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, I4)
    _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _oo, _Mh_lin, I4)
    for _ in range(4 * (_Mh_lin // 2)):
        _oo.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oo); _t01 = _mfn((7, 8), (3, 4), _oo); _ = (_oo.a(_t00[0], _t01[0]), _oo.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oo); _t11 = _mfn((11, 12), (3, 4), _oo); _ = (_oo.a(_t10[0], _t11[0]), _oo.a(_t10[1], _t11[1])); _oo.st += 4
    _crt4_2p([[[_rl.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(4)], _oo, _Mh_lin, _NEG_I4)
    for _ in range(8 * _Mh_lin): _oo.ld += 2; _ = _oo.a(1, 2); _oo.st += 1
    assert _oo.tot() <= OUT_LIN_4R_H * _Mh_lin
    _o4h_met[_lbl] = round(_oo.tot() / _Mh_lin, 3)

# Bit-exact 4-row Hermitian CRT check (M = 258 = 2*3*43 over F_{p^2})
_M_h4 = 258; _w_r4 = prim_root_fp(8); _z_odd_h = fp2_mul((_W3, 0), Z43)
def _roots_h4(alpha):
    b = {1: 1, P - 1: I4, I4: _w_r4, _NEG_I4: pow(_w_r4, 3, P)}[alpha]
    assert (b * b) % P == alpha
    return [fp2_mul((b, 0), fp2_pow(_z_odd_h, mm)) for mm in range(129)] + [fp2_mul(((-b) % P, 0), fp2_pow(_z_odd_h, mm)) for mm in range(129)]
def _eval_on_h4(poly, rts):
    return [_peval_fp2(poly, r) for r in rts]
def _interp_h4(vals, rts, inv_4M):
    MM = len(rts); r_inv = [fp2_pow(r, 4 * MM - 1) for r in rts]; r_pow = [(1, 0)] * MM; res = []
    for _ in range(MM):
        acc = (0, 0)
        for ix in range(MM): acc = fp2_add(acc, fp2_mul(vals[ix], r_pow[ix])); r_pow[ix] = fp2_mul(r_pow[ix], r_inv[ix])
        assert acc[1] == 0; res.append((acc[0] * inv_4M) % P)
    return res
_Ro_h = [[[_rl.randrange(P) for _ in range(2 * _M_h4 - 2)] for _ in range(2)] for _ in range(2)]
_ah_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]; _bh_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]
_Rf_h = [[_fold4_op(_Ro_h[rr][cc], _OpC(), _M_h4, I4) for cc in range(2)] for rr in range(2)]
_afh, _bfh = _fold4_op(_ah_h, _OpC(), _M_h4, I4), _fold4_op(_bh_h, _OpC(), _M_h4, I4); _o4h_rows = []
for _ri, _al in enumerate((1, P - 1, I4, _NEG_I4)):
    _rts = _roots_h4(_al)
    _me = [[_eval_on_h4(_Rf_h[rr][cc][_ri], _rts) for cc in range(2)] for rr in range(2)]
    _ae, _be = _eval_on_h4(_afh[_ri], _rts), _eval_on_h4(_bfh[_ri], _rts)
    _o0 = [fp2_add(fp2_mul(_me[0][0][kk], _ae[kk]), fp2_mul(_me[0][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o1 = [fp2_add(fp2_mul(_me[1][0][kk], _ae[kk]), fp2_mul(_me[1][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o4h_rows.append((_interp_h4(_o0, _rts, inv_mod(4 * _M_h4)), _interp_h4(_o1, _rts, inv_mod(4 * _M_h4))))
_o4h_got = _crt4_2p(_o4h_rows, _OpC(), _M_h4, _NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = poly_mul(_Ro_h[_pi_out][0], _ah_h), poly_mul(_Ro_h[_pi_out][1], _bh_h)
    assert len(_p0) == 4 * _M_h4 - 5 < 4 * _M_h4
    assert _o4h_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _M_h4)]

# Stage D cost recurrence & exact ledger (moller3 + 2row_top + 4-row CRT + C33/C41 real splits)
def _c_row_cnt(Mx, cnt_ovr=None):
    # Exact H-BATCH-2 cnt formula used by _c_row_pure: 2 for pow2 (j=8..33), 257 (1-row intrinsic Rader-257 stream) for Herm (j=34..41)
    hx = (Mx % 257 == 0)
    return (257 if hx else cnt_ovr) if cnt_ovr is not None else (257 if hx else 2)
def _c_row_pure(Mx, cnt_ovr=None, km_ovr=None):
    hx = (Mx % 257 == 0); px = Mx // 257 if hx else Mx; ax = px.bit_length() - 1; ar2 = min(ax, 32)
    cx = _c_row_cnt(Mx, cnt_ovr)
    kx = km_ovr if km_ovr is not None else (7 if (hx or cx == 1) else 6)
    assert not (cx >= 2 and not hx and kx >= 7)  # 2*128+127+1=384 > 256 forbidden
    pw_ob = honest_ob(ar2, cx, kx)
    assert pw_ob >= Fraction(3 * ar2, 2) + 2 * ((ar2 + kx - 1) // kx)
    pw_fl = pw_ob + (Fraction(RADER257_VEC, 257) if hx else Fraction(0)) + Fraction(2)
    return ceil_frac(Mx * pw_fl)

def row_costs_d(M, cnt_ovr=None, km_ovr=None):
    hx = (M % 257 == 0); px = M // 257 if hx else M; a = px.bit_length() - 1
    c0 = _c_row_pure(M, cnt_ovr, km_ovr); c1 = c0 + M
    if a == 31:
        # Both j=33 (M=2^31) and j=41 (M=257*2^31): Rows 2 & 3 need W_{2^33} real even/odd split
        c2 = 2 * _c_row_pure(M // 2, cnt_ovr, km_ovr) + 7 * M + 2 * M
        return c0, c1, c2, c2
    return c0, c1, c1, c1

def build_row_d(cnt_ovr=None, km_ovr=None):
    nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32)
        c0, c1, c2, c3 = row_costs_d(M, cnt_ovr, km_ovr)
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 4 * (c1 + c2) if ok else (4 * c0 + 4 * (c1 + c2))
        dr0 = (j >= DROP_FROM_R0); dr1 = (j >= DROP_FROM_R1)
        m1_r2 = (4 * c0 if dr0 else 0) + (4 * c1 if dr1 else 0)
        m2_r2 = (4 * c0 + 4 * c1) if (dr0 or not ok) else 4 * c1
        t1 = m1_r1 + 4 * c0 + 4 * (c1 + c2) + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * c0 + 4 * c1 + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd, n_win, n_ch_tot, min_hr = M_DEG, 0, 0, 0, None
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M = M_of[j]; is_r = (j <= 32)
        c0, c1, c2, c3 = row_costs_d(M, cnt_ovr, km_ovr)
        top_cost = 4 * (c0 + c1) + (OUT_2ROW_TOP_R if is_r else OUT_2ROW_TOP_H) * M
        lin_4r = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
        if L_lo > 0:
            cap = 4 * M; n_ch = (L_lo + k - 1) // k
            for _ci in range(n_ch):
                ch_len = min(k, L_lo - _ci * k)
                assert ch_len > 0 and (k + ch_len - 1) <= cap, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={cap}"
                hr = cap - (k + ch_len - 1); min_hr = hr if min_hr is None else min(min_hr, hr)
            rd += (4 * (c0 + c1 + c2 + c3) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (c0 + c1 + c2 + c3) + lin_4r * M)
            n_win += 1; n_ch_tot += n_ch
        else:
            rd += (4 * (c0 + c1) + RO_FOLD_2R * M) + top_cost
        deg -= k
    rd += 64 * M_DEG
    return rd, nd, n_win, n_ch_tot, min_hr, deg

ROW_D, node_D, N_WIN_D, N_CH_D, MIN_OUTER_HR, rem_deg = build_row_d(None, None)
ROW_D_CNT1_K7, _, _, _, _, _ = build_row_d(1, 7)
ROW_D_CNT1_K6, _, _, _, _, _ = build_row_d(1, 6)
assert ROW_D == 400_872_176_209_437_464
assert ROW_D_CNT1_K7 == 418_837_457_929_787_808
assert ROW_D_CNT1_K6 == 436_046_874_316_902_272
assert (N_WIN_D, N_CH_D, MIN_OUTER_HR, rem_deg) == (53, 87, 5, 136)
assert node_D[31] == 24_945_415_977_952 and node_D[32] == 52_549_693_669_344
assert node_D[33] == 111_145_926_223_592 and node_D[34] == 236_891_365_171_744
assert node_D[35] == 498_236_923_827_328 and node_D[36] == 1_046_220_910_606_656
assert node_D[37] == 2_193_613_299_614_400 and node_D[38] == 4_592_924_261_033_408
assert node_D[39] == 9_612_625_472_148_416 and node_D[40] == 20_091_844_902_041_536
assert node_D[41] == 42_358_280_895_301_600
assert row_costs_d(M_of[33]) == (162_186_429_473, 164_333_913_121, 166_178_857_090, 166_178_857_090)
assert row_costs_d(M_of[41]) == (48_244_244_095_106, 48_796_147_392_642, 52_372_731_609_348, 52_372_731_609_348)
# H-BATCH-2 exact cnt formula verification across all j = 8..41
assert all(_c_row_cnt(M_of[j]) == 2 for j in range(8, 34))
assert all(_c_row_cnt(M_of[j]) == 257 for j in range(34, J_MAX + 1))
assert _c_row_cnt(M_of[33] // 2) == 2 and _c_row_cnt(M_of[41] // 2) == 257
# Derived base-case j=7 receipt (MAJOR-A: 64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update <= node_D[7]=196,608)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]

INV5 = pow(5, -1, P - 1); assert _pow_ops(INV5) == 377
ROW_SETUP_ONLINE = 10**13; ROW_E = 10**12; ROW_F = 10**13
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert ROW_G == 1_003_252
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert N_MAX == 1_214_281_475_542_296_051 and (1 << 31) * (2 * L_TOT + 40) < ROW_F

# 5. Exact 80-digit outward-rounded log2, p_succ, and UNCONDITIONAL claim.json sync
getcontext().prec = 80
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1 << SLAB_BITS; CODE_REGS = 1 << 21
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS
assert POOL_CAP == 1_222_107_174_273_024 and SLAB_D == 549_755_813_888 and FOOTPRINT == 1_222_656_932_184_064
T_CLAIM, M_CLAIM, NORM_CLAIM = "51.14197", "50.11979", "81.26176"
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
_exact_mgn = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
assert Decimal(T_CLAIM) - t_raw > Decimal("0.00085")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0008")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM) < Decimal("81.29939")
assert (t_c1k7 + m_raw - Decimal(20) + _exact_mgn) < Decimal("81.29939")
assert (t_c1k6 + m_raw - Decimal(20) + _exact_mgn) < Decimal("81.31453")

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
assert _claim_file.is_file(), "claim.json missing"
_cl_doc = json.loads(_claim_file.read_text(encoding="utf-8"))
assert _cl_doc["rounds"] == R == 13 and _cl_doc["target_profile"] == "poseidon-orchard-r13-prefix-v1"
assert _cl_doc["attack_class"] == "ordinary-collision" and _cl_doc["lane"] == "exploratory" and _cl_doc["submission_state"] == "ready"
_cl = _cl_doc["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM)
assert str(_cl["memory_log2_bytes"]) == M_CLAIM
assert str(_cl["success_probability"]) == "0.39199"

u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 6. Exact LIFO TwoEndedArena (out_M_coeff = 8*BM_41 strictly on hi; OUT_PK = 93.3536%; lo-pin & no-drop OOM)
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

BM41 = 32 * M_of[J_MAX]
def run_stage_d_arena(cap, dr0, dr1, sb=False):
    ar = TwoEndedArena(cap); max_t1_bm = [0]
    ar.push_lo("G_O1p", B_N1); ar.push_lo("outer_a", B_N1)
    def sim(j):
        if j <= J_BASE: return
        BM = 32 * M_of[j]; kr0 = (j < dr0); kr1 = (j < dr1)
        frame_base = ar.lo_b + ar.hi_b
        sim(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
        if kr0: ar.push_hi(f"j{j}_M1r0", 4 * BM)
        if kr1: ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM)
        if not kr0: ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
        ar.push_hi(f"j{j}_M1r2_t", 4 * BM)  # m-1: 1D M1r2_t = 4*BM on hi for all j <= 41 (<= 48)
        ar.push_hi(f"j{j}_s", 3 * BM)
        t1_live = (ar.lo_b + ar.hi_b) - frame_base
        assert t1_live % BM == 0 and (t1_live // BM) <= 30
        max_t1_bm[0] = max(max_t1_bm[0], t1_live // BM)
        ar.pop_hi(f"j{j}_s")
        ar.pop_hi(f"j{j}_M1r2_t")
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
    pre_pk = top_pk = out_pk = 0
    if not sb:
        # Explicit 4-row outer CRT + 2row_top: out_M_ntt(16*BM) on lo, out_M_coeff(8*BM) strictly on hi
        ar.push_lo("out_M_ntt", 16 * BM41)
        ar.push_hi("out_M_coeff", 8 * BM41); ar.push_hi("out_row_pre", 2 * BM41)
        pre_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row_pre"); ar.pop_hi("out_M_coeff")
        ar.push_hi("out_top", 4 * BM41); ar.push_hi("out_in", 4 * BM41); ar.push_hi("out_row", 2 * BM41)
        top_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_in"); ar.pop_hi("out_top")
        ar.push_hi("out_in", 4 * BM41); ar.push_hi("out_acc", 8 * BM41); ar.push_hi("out_row", 2 * BM41)
        out_pk = ar.lo_b + ar.hi_b
        ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_lo("out_M_ntt")
    ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
    assert ar.lo_b == 0 and ar.hi_b == 0
    return ar.peak, ar.ev, pre_pk, top_pk, out_pk, max_t1_bm[0]

d_peak, d_ev, PRETX_PK, TOP_PK, OUT_PK, MAX_T1_BM = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, False)
d_sb_peak, d_sb_ev, _, _, _, _ = run_stage_d_arena(POOL_CAP, DROP_FROM_R0, DROP_FROM_R1, True)
d_nodrop_peak, _, _, _, _, _ = run_stage_d_arena(None, 42, 42, False)
LO_PIN_PK = 2 * B_N1 + 38 * BM41
assert d_peak == d_sb_peak == 1_176_141_360_529_408 < POOL_CAP
assert PRETX_PK == TOP_PK == 2 * B_N1 + 26 * BM41 == 1_070_237_130_686_464 < POOL_CAP
assert OUT_PK == 2 * B_N1 + 30 * BM41 == 1_140_880_752_771_072 < POOL_CAP
assert 2 * B_N1 + 34 * BM41 == 1_211_524_374_855_680 < POOL_CAP
assert LO_PIN_PK == 1_282_167_996_940_288 > POOL_CAP
assert POOL_CAP - d_peak == 45_965_813_743_616 and d_ev == 73_730 and d_sb_ev == 73_716 and MAX_T1_BM == 25
assert d_nodrop_peak == 1_246_784_982_614_016 > POOL_CAP
# M-1: j=48 is N/A (J_MAX=41 < 48); itemize K3_43_257_WORDS (Stage C k=41,42) and O2_TW_WORDS (j=33,41) in SLAB_D tbl_bytes
assert J_MAX == 41 < 48
K3_43_257_WORDS = 2 * 3 * 43 * 257  # 33,153 F_{p^2} = 2,121,792 B (Stage C k=41,42 odd=(3,43,257))
O2_TW_WORDS = 4 * 129               # 516 words = 16,512 B (j=33,41 O_2 z_pows + z_inv_pows)
assert K3_43_257_WORDS * 32 == 2_121_792 and O2_TW_WORDS * 32 == 16_512
_tbl_sample_1 = fp2_mul(fp2_mul(fp2_pow((_W3, 0), 2), fp2_pow(Z43, 7)), fp2_pow(Z257, 13))
assert fp2_pow(_tbl_sample_1, 3 * 43 * 257) == (1, 0)
sub_j29 = sum(14 * 32 * M_of[j] for j in range(8, J_BASE + 1)) + 11 * 32 * M_of[J_BASE]
SLAB_PEAK_J29 = sub_j29 + (2 << 30)
tile_c = VCNT * M_ACT_X * 32
tw_tables = (M_ACT_X + M_ACT_G + LX_G + LX_X + 1024 + K3_43_257_WORDS + O2_TW_WORDS) * 32 + 258 * 32 + 64 + (1 << 20)
assert tw_tables == 3_518_272 and tile_c == 292_552_704
assert SLAB_PEAK_J29 == 169_651_179_520 < SLAB_D and sub_j29 + tile_c + tw_tables < SLAB_D
# m-1: independently verify j = 8..29 (<= J_BASE) w/ 1D M1r2_t = 4*BM on hi inside SLAB_D - tile_c - tw_tables
def run_sub_arena():
    ar = TwoEndedArena(SLAB_D - tile_c - tw_tables); spk = [0]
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
assert run_sub_arena() == _sub_pk_ind(18)
SUB_PK_M1R2 = _sub_pk_ind(J_BASE)
SLAB_USED_M1R2 = SUB_PK_M1R2 + (2 << 30) + tile_c + tw_tables
assert SLAB_USED_M1R2 < SLAB_D

# 7. Kernel Check #1 / #1b / #2: Std X^h-1 Lagrange folding, r3-ob64 + ob128 (1600), 93/96 Good-Thomas V^T D V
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
        al, bt = pow(inv5, p_pos, P), pow(5, p_pos, P); r = inv_mod(pow(u_in[0], p_pos, P)); xp = []
        for k in range(K_nc): xp.append((ct[k][p_pos] * r) % P); r = (r * al) % P
        yp = [sum(inv_mod((y_out[t] - y_in[k]) % P) * xp[k] for k in range(K_nc)) % P for t in range(K_nc)]
        rt = pow(u_out[0], p_pos, P)
        for t in range(K_nc): oc[t][p_pos] = (yp[t] * rt) % P; rt = (rt * bt) % P
    return [fwd_u(oc[t]) for t in range(K_nc)]
G_p = [(73 * i * i + 19 * i + 5) % P for i in range(47)] + [1]; A_p = [(41 * i * i + 11 * i + 3) % P for i in range(47)]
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
assert (128 + 189 + 126 + 4) == 447 and Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

w192 = prim_root_fp(192); w3_l, w64_l = pow(w192, 64, P), pow(w192, 3, P)
c3_re, c3_im = ((w3_l + pow(w3_l, 2, P)) * _INV2) % P, ((w3_l - pow(w3_l, 2, P)) * _INV2) % P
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
x192 = [(7919 * i * i + 101 * i + 13) % P for i in range(192)]; tbl = [[0] * 64 for _ in range(3)]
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
_ob128_ops += 128
assert peak_regs == 256 and _ob128_ops == 1600 == OB_PER_POS[7]
br7 = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
assert [live_regs[f"r{br7[k]}"] for k in range(128)] == [sum(x128[n] * pow(w128, (k * n) % 128, P) for n in range(128)) % P for k in range(128)]
assert 2 * 128 + 127 + 1 == 384 > 256 and 21 + 127 + 2 == 150 <= 256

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
                rg[gg + kk] = (rg[gg + kk] + rg[gg + kk + hh]) % P; rg[gg + kk + hh] = (t * ww) % P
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

K_t, Lx_t, Q_t, m_blk = 92, 192, 96, 93; S_t = Lx_t // Q_t; M_act_t = m_blk * S_t
w96 = pow(w192, 2, P); w32 = pow(w96, 3, P); inv3_32, inv32_3 = pow(3, -1, 32), pow(32, -1, 3)
dr_t, wQ_ti, iLx_t = [93, 94, 95], inv_mod(pow(w192, S_t, P)), inv_mod(Lx_t)
tk2 = {d: (10007 * (d + 200) ** 2 + 313 * (d + 200) + 19) % P for d in range(-(K_t - 1), K_t)}
ht = [tk2[r - (K_t - 1)] for r in range(2 * K_t - 1)] + [0] * (M_act_t - (2 * K_t - 1)); cp = [0] * (3 * S_t)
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
assert l0_f == K_t - 1; res_t = {}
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
for j in range(K_t): yg[j] = (te[j] + to[j]) % P; l0_t += 1 if j == 0 else 2
assert l0_t == 2 * K_t - 1 and yg == [sum(tk2[j - i] * xt[i] for i in range(K_t)) % P for j in range(K_t)]
w96_i = inv_mod(w96); mv3 = [[pow(w96_i, (di * dj) % 96, P) for dj in dr_t] for di in dr_t]
assert (mv3[0][0] * (mv3[1][1] * mv3[2][2] - mv3[1][2] * mv3[2][1]) - mv3[0][1] * (mv3[1][0] * mv3[2][2] - mv3[1][2] * mv3[2][0]) + mv3[0][2] * (mv3[1][0] * mv3[2][1] - mv3[1][1] * mv3[2][0])) % P != 0

# 8. Kernel Check #7/#8: f_D_r13, OUTSCALE, OpMeter, 116-literal audit, 200/200 parity vs vp.digest(..., 13)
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
    def inv(self): e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1); return OpMeter(pow(self.v, e, P))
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
U0m = ((-K0m[1]) * B0m[2] - (-K0m[2]) * B0m[1]) * ivm; V0m = (A0m[1] * (-K0m[2]) - A0m[2] * (-K0m[1])) * ivm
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
    rc_m = [RCm[idx][j] + carry_m[j] for j in range(3)]; rc_p0m.append(rc_m[0]); carry_m = _om_mv(Mm, [OpMeter(0), rc_m[1], rc_m[2]])
rc_60m = [RCm[4 + R][j] + carry_m[j] for j in range(3)]
Mc_m, sp_m = [list(r) for r in Mm], [None] * R
for k in range(R - 1, -1, -1):
    Mh = [[Mc_m[1][1], Mc_m[1][2]], [Mc_m[2][1], Mc_m[2][2]]]; Mhi = _om_i2(Mh)
    sp_m[k] = (Mc_m[0][0], Mc_m[0][1] * Mhi[0][0] + Mc_m[0][2] * Mhi[1][0], Mc_m[0][1] * Mhi[0][1] + Mc_m[0][2] * Mhi[1][1], Mc_m[1][0], Mc_m[2][0])
    Mc_m = _om_mm([[OpMeter(1), OpMeter(0), OpMeter(0)], [OpMeter(0), Mh[0][0], Mh[0][1]], [OpMeter(0), Mh[1][0], Mh[1][1]]], Mm)
s0_m = [OpMeter(1)]
for k in range(R): s0_m.append(sp_m[k][0] * s0_m[-1].pow5())
s1_m, s2_m = s0_m[1] * sp_m[0][1].inv(), s0_m[1] * sp_m[0][2].inv(); sc_pm = []
for k in range(R):
    _, w0, w1, v0, v1 = sp_m[k]; sk5, isn = s0_m[k].pow5(), s0_m[k + 1].inv()
    sc_pm.append((rc_p0m[k] * s0_m[k].inv(), w0 * s1_m * isn, w1 * s2_m * isn, v0 * sk5 * s1_m.inv(), v1 * sk5 * s2_m.inv()))
ise_m = [s0_m[0].inv(), s1_m.inv(), s2_m.inv()]; Me_s = [[ise_m[i] * Mc_m[i][j] for j in range(3)] for i in range(3)]
sex_m = [s0_m[R], s1_m, s2_m]; rc60s_m = [rc_60m[j] * sex_m[j].inv() for j in range(3)]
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

# 9. Check #9: Deterministic ABORT guard + _hgcd3_moller (X^{3M} unwrap) vs _hgcd3_h + top-down 4-row chunk safety + hgcd3 batch width
def _ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def _pdivmod(a, b):
    a, b = _ptrim(a), _ptrim(b); db = len(b) - 1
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
    return ("ABORT", ops) if len(a) - 1 > max_deg_h else ("OK", ops)
assert _checked_euclid_guard([1, 0, 0, 0, 1], [1, 0, 1]) == ("ABORT", 1)
assert _checked_euclid_guard([1] + [0] * 64 + [1], [0]) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1], t_max=0) == ("ABORT", 0)
assert _checked_euclid_guard([2, 3, 1], [1, 1])[0] == "OK"

_pdeg = lambda a: -1 if (len(_ptrim(a)) == 1 and a[0] == 0) else len(_ptrim(a)) - 1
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
def _mul3_full(a, b, M, i4):
    r0, r1, r2 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1), _mulmod(a, b, M, i4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P; c1v = ((r0[k] - r1[k]) * _INV2) % P; d = (r2[k] - i4 * c1v) % P
        o[k], o[M + k], o[2 * M + k] = ((s + d) * _INV2) % P, c1v, ((s - d) * _INV2) % P
    return o
def _mul3(a, b, M, i4): return _ptrim(_mul3_full(a, b, M, i4))
def _mul2(a, b, M):
    r0, r1 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1)
    return _ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])
def _coeff_at(u, v, idx):
    acc = 0
    for ii in range(max(0, idx - len(v) + 1), min(len(u), idx + 1)): acc = (acc + u[ii] * v[idx - ii]) % P
    return acc
def _hgcd3_h(a, b, n_in, i4, bo=None):
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a), _ptrim(b), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd(Rm[0][0], poly_mul(nq, Rm[1][0])), _padd(Rm[0][1], poly_mul(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3_h(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, i4, bo)
    ab, bb = _ptrim(a[:s1]) if s1 > 0 else [0], _ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = _padd(_padd(_mul3(R1[0][0], ab, Mr, i4), _mul3(R1[0][1], bb, Mr, i4)), [0] * s1 + r0t)
    r1 = _padd(_padd(_mul3(R1[1][0], ab, Mr, i4), _mul3(R1[1][1], bb, Mr, i4)), [0] * s1 + r1t)
    if bo is not None:
        bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg(x) >= 0))
        bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg(x) >= 0))
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = _pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1 = [[_padd(_mul2(Q[i][0], R1[0][j], Mr), _mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if bo is not None: bo["q_mul_inv_QR1"].append(sum(1 for x in (R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    r0, r1 = r1, rem
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = _pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3_h(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, i4, bo)
    Ro = [[_padd(_mul2(R2[i][0], R1[0][j], Mr), _mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim(r0[:s2]) if s2 > 0 else [0], _ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = _padd(_padd(_mul3(R2[0][0], r0b, Mr, i4), _mul3(R2[0][1], r1b, Mr, i4)), [0] * s2 + r0t2)
    r1_o = _padd(_padd(_mul3(R2[1][0], r0b, Mr, i4), _mul3(R2[1][1], r1b, Mr, i4)), [0] * s2 + r1t2)
    if bo is not None:
        bo["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg(x) >= 0))
        bo["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if _pdeg(x) >= 0))
        bo["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
        bo["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg(x) >= 0))
        bo["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o

def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        st["aborts_dgap"] += 1
        return True
    return False
def _hgcd3_moller(a, b, n_in, j_lvl, st, depth=0, check_normal=True):
    st["nodes"] += 1; st["max_depth"] = max(st["max_depth"], depth)
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or j_lvl <= 7 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a), _ptrim(b), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            if check_normal and _pdeg(r0) - _pdeg(r1) > 1:
                st["aborts_base"] += 1; st["aborts_dgap"] += 1; return "ABORT", -1, -1
            q, rem = _pdivmod(r0, r1)
            if check_normal and _pdeg(q) > 1:
                st["aborts_q"] += 1; st["aborts_base"] += 1; return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd(Rm[0][0], poly_mul(nq, Rm[1][0])), _padd(Rm[0][1], poly_mul(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = _pdeg(r0), _pdeg(r1)
        if check_normal and d1_b >= 0 and d0_b - d1_b > 1:
            st["aborts_base"] += 1; st["aborts_base_exit"] += 1; st["aborts_dgap"] += 1; return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    # STRICT: pass M_j = M_info[j_lvl][0] directly (NO _pick_Mr_m bit_length() doubling ever!)
    Mr = M_info[j_lvl][0]
    assert (Mr == (1 << (j_lvl - 2))) if j_lvl <= 33 else ((1 << (j_lvl - 2)) <= Mr < (1 << (j_lvl - 1)))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1: st["a4m_hit"] += 1
    _op_fv = _OpC(); _fa_f = _fold3_4m_op(a, _op_fv, Mr, I4)
    assert _fa_f[0] == _mulmod(a, [1], Mr, 1) and _fa_f[1] == _mulmod(a, [1], Mr, P - 1) and _fa_f[2] == _mulmod(a, [1], Mr, I4)
    s1 = max(0, da - kt)
    R1, d0_c1, d1_c1 = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, st, depth + 1, check_normal)
    if R1 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, st):
        return "ABORT", -1, -1  # zero-op pre-CRT3 d0-d1>1 guard
    r0_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[0][0], a, Mr, I4), _mul3_full(R1[0][1], b, Mr, I4))]
    r1_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[1][0], a, Mr, I4), _mul3_full(R1[1][1], b, Mr, I4))]
    # Exact 3-coeff CRT3 unwrap (59 ops/node): r0: X^{3M}, X^{3M+1}; r1: X^{3M}
    _p0_0 = ((R1[0][0][0] * a[0] if (R1[0][0] and a) else 0) + (R1[0][1][0] * b[0] if (R1[0][1] and b) else 0)) % P
    _p0_1 = ((R1[0][0][0] * a[1] if (R1[0][0] and len(a) > 1) else 0)
             + (R1[0][0][1] * a[0] if (len(R1[0][0]) > 1 and a) else 0)
             + (R1[0][1][0] * b[1] if (R1[0][1] and len(b) > 1) else 0)
             + (R1[0][1][1] * b[0] if (len(R1[0][1]) > 1 and b) else 0)) % P
    _p1_0 = ((R1[1][0][0] * a[0] if (R1[1][0] and a) else 0) + (R1[1][1][0] * b[0] if (R1[1][1] and b) else 0)) % P
    r0, r1, _c00, _c01, _c10 = _unwrap_crt3_3coeff(r0_m3, r1_m3, Mr, _p0_0, _p0_1, _p1_0)
    if _c00: st["c0_top0"] += 1
    if _c01: st["c0_top1"] += 1
    if _c10: st["c1_top0"] += 1
    r0_ex = _padd(poly_mul(R1[0][0], a), poly_mul(R1[0][1], b))
    r1_ex = _padd(poly_mul(R1[1][0], a), poly_mul(R1[1][1], b))
    assert r0 == r0_ex and r1 == r1_ex and _pdeg(r0_ex) <= 3 * Mr + 1 and _pdeg(r1_ex) <= 3 * Mr
    st["max_r0_m_3M"] = max(st["max_r0_m_3M"], _pdeg(r0_ex) - 3 * Mr)
    st["max_r1_m_3M"] = max(st["max_r1_m_3M"], _pdeg(r1_ex) - 3 * Mr)
    d0_u, d1_u = _pdeg(r0), _pdeg(r1)
    if d1_u < 0 or d1_u <= da - kt: return R1, d0_u, d1_u
    q, rem = _pdivmod(r0, r1)
    if check_normal and _pdeg(q) > 1:
        st["aborts_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    # Coeff-domain Q*R1 handles len(R1q) == Mr + 1 cleanly
    R1 = [R1[1], [_padd(R1[0][0], poly_mul(nq, R1[1][0])), _padd(R1[0][1], poly_mul(nq, R1[1][1]))]]
    if max(len(R1[1][0]), len(R1[1][1])) > Mr: st["r1q_len_gt_M"] += 1
    r0, r1 = r1, rem
    d0, d1 = _pdeg(r0), _pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if check_normal and d1 >= 0 and d0 - d1 > 1:
            st["aborts_post_midq_early"] += 1; st["aborts_dgap"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if check_normal and d0 - d1 > 1:
        st["aborts_post_midq"] += 1; st["aborts_dgap"] += 1; return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    if j_lvl >= 9: assert 2 * rd <= 4 * M_info[j_lvl - 1][0] + 1
    R2, d0_c2, d1_c2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, st, depth + 1, check_normal)
    if R2 == "ABORT": return "ABORT", -1, -1
    if check_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, st):
        return "ABORT", -1, -1
    Ro = [[_padd(_mul2(R2[ii][0], R1[0][jj], Mr), _mul2(R2[ii][1], R1[1][jj], Mr)) for jj in (0, 1)] for ii in (0, 1)]
    assert Ro == [[_padd(poly_mul(R2[ii][0], R1[0][jj]), poly_mul(R2[ii][1], R1[1][jj])) for jj in (0, 1)] for ii in (0, 1)]
    return Ro, s2 + d0_c2, s2 + d1_c2

# Explicit depth d = 0, 1, 2, 3 tests: n_in = 2*k, k, 2^j - 1, 2^j for j = 8, 9, 10
_mst = {"max_r0_m_3M": -999, "max_r1_m_3M": -999, "max_r0o_m_2M": -999, "c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "a4m_hit": 0, "r1q_len_gt_M": 0, "max_depth": 0, "nodes": 0, "aborts_dbo2": 0, "aborts_q": 0, "aborts_dgap": 0, "aborts_base": 0, "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0}
for _jm in (8, 9, 10):
    _Mm = M_info[_jm][0]; _km = 2 * _Mm - 2
    for _nin in (2 * _km, _km, (1 << _jm) - 1, 1 << _jm):
        _am = [_rl.randrange(P) for _ in range(_nin)] + [1]
        _bm = [_rl.randrange(P) for _ in range(_nin - 1)] + [1]
        _Rom, _d0m, _d1m = _hgcd3_moller(_am, _bm, _nin, _jm, _mst, 0, True)
        assert _Rom != "ABORT"
        _r0ex_m = _padd(poly_mul(_Rom[0][0], _am), poly_mul(_Rom[0][1], _bm))
        _r1ex_m = _padd(poly_mul(_Rom[1][0], _am), poly_mul(_Rom[1][1], _bm))
        assert _d0m == _pdeg(_r0ex_m) and _d1m == _pdeg(_r1ex_m)
        assert _pdeg(_r1ex_m) <= _nin - (_nin // 2) < _pdeg(_r0ex_m)
        if _nin == 2 * _km and _jm in (8, 9):
            _Roh, _r0h, _r1h = _hgcd3_h(_am, _bm, _nin, I4)
            assert _Rom == _Roh and len(_r0h) <= 2 * _Mm and len(_r1h) <= 2 * _Mm
            assert _padd(_mul2(_Rom[0][0], _am, _Mm), _mul2(_Rom[0][1], _bm, _Mm)) == _r0h
            assert _padd(_mul2(_Rom[1][0], _am, _Mm), _mul2(_Rom[1][1], _bm, _Mm)) == _r1h
            _mst["max_r0o_m_2M"] = max(_mst["max_r0o_m_2M"], max(len(_r0h), len(_r1h)) - 2 * _Mm)
        _am2 = [_rl.randrange(P) for _ in range(_nin)] + [1]
        _bm2 = [_rl.randrange(P) for _ in range(_nin - 2)] + [1]
        if _hgcd3_moller(_am2, _bm2, _nin, _jm, _mst, 0, True)[0] == "ABORT": _mst["aborts_dbo2"] += 1
# Non-vacuous direct unit tests for ALL 4 M-2 d0 - d1 > 1 ABORT guard classes:
# 1) Base-exit d0_b - d1_b > 1 (j_lvl=7, deg=10,9 -> last step leaves d0_b=9, d1_b=7 <= 8)
_r1_be = [_rl.randrange(P) for _ in range(9)] + [1]; _rem_be = [_rl.randrange(P) for _ in range(7)] + [1]
_a_be = _padd(poly_mul([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, _mst, 0, True) == ("ABORT", -1, -1) and _mst["aborts_base_exit"] == 1
# 2) Post-midQ early-return d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+1 -> d1=13, rem=9 <= 9, gap=4)
_r1t_e = [_rl.randrange(P) for _ in range(4)] + [1]; _xp_e = _padd([1], poly_mul([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = _padd(poly_mul([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, _mst, 0, True) == ("ABORT", -1, -1) and _mst["aborts_post_midq_early"] == 1
# 3) Post-midQ d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+(1+X+X^2) -> d1=13, rem=11 > 9, gap=2)
_r1t_p = [_rl.randrange(P) for _ in range(4)] + [1]; _xp_p = _padd([1, 1, 1], poly_mul([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = _padd(poly_mul([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, _mst, 0, True) == ("ABORT", -1, -1) and _mst["aborts_post_midq"] == 1
# 4) Recursive (non-manual) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller (depth-1 return stub)
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([_rl.randrange(P) for _ in range(252)] + [1], [_rl.randrange(P) for _ in range(251)] + [1], 252, 8, _mst, 0, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _mst["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _mst) is False
# Crafted Schwelleschluepfer crossing-quotient (deg(q_cross) = 2) guard check
_r1_sw = [_rl.randrange(P) for _ in range(4)] + [1]; _xp_sw = _padd([1], poly_mul([2, 3, 1], _r1_sw)); _yp_sw = _r1_sw
for _cq in (5, 7): _xp_sw, _yp_sw = _padd(poly_mul([_cq, 1], _xp_sw), _yp_sw), _xp_sw
assert _hgcd3_moller([0] * 9 + _xp_sw, [0] * 9 + _yp_sw, 17, 8, _mst, 0, True) == ("ABORT", -1, -1)
_Rm_sw, _, _ = _hgcd3_moller([0] * 9 + _xp_sw, [0] * 9 + _yp_sw, 17, 8, _mst, 0, False)
assert _Rm_sw != "ABORT" and max(_pdeg(_Rm_sw[r][c]) for r in (0, 1) for c in (0, 1)) == 4
# Quantified Schlupfzahli outer-window headroom walk across ALL 53 windows (0 aliasing)
_sw_deg, _sw_tot, _sw_tight, _sw_min_hr = M_DEG, 0, 0, None
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_M = M_info[_sw_j][0]; _sw_hr = 2 * _sw_M - (_sw_k + 1)
    assert _sw_hr >= 0
    _sw_min_hr = _sw_hr if _sw_min_hr is None else min(_sw_min_hr, _sw_hr)
    if _sw_hr <= 1: _sw_tight += 1
    _sw_deg -= _sw_k; _sw_tot += 1
assert _sw_tot == N_WIN_D == 53 and _sw_tight == 35 and _sw_min_hr == 1
# Symbolic max_nin_at[j] <= 2^j <= 4*M_j induction from J_MAX=41 down to j=8 (j=7 leaf <= 128)
_max_nin = {J_MAX: (1 << J_MAX) - 4}
for _jj in range(J_MAX, 8, -1):
    _kt_j = _max_nin[_jj] // 2
    _max_nin[_jj - 1] = max(_max_nin.get(_jj - 1, 0), _kt_j, 2 * ((_kt_j + 1) // 2))
for _jj in range(8, J_MAX + 1):
    assert _max_nin[_jj] <= (1 << _jj) <= 4 * M_info[_jj][0]
assert (_max_nin[8] // 2) <= 128
# Strengthened odd child n1_c1 = kt // 2 (2^{j-2} - 1) guard across j = 9..41
for _jj in range(9, J_MAX + 1):
    _kt_j = (1 << (_jj - 1)) - 2
    assert (_kt_j & 1) == 0 and _kt_j <= 4 * M_info[_jj - 1][0]
    _kt_c1_odd = _kt_j // 2; assert (_kt_c1_odd & 1) == 1
    _mr_c1 = 1 << ((_kt_c1_odd // 2 + 1) - 1).bit_length()
    assert _mr_c1 == (1 << (_jj - 3)) <= M_info[_jj - 1][0]
assert _mst["max_depth"] >= 3 and _mst["aborts_dbo2"] == 12
assert _mst["aborts_base"] == 14 and _mst["aborts_dgap"] == 17
assert _mst["aborts_base_exit"] == 2 and _mst["aborts_pre_crt3"] == 1 and _mst["aborts_post_midq_early"] == 1 and _mst["aborts_post_midq"] == 1
assert all(_mst[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "a4m_hit", "r1q_len_gt_M"))
assert _mst["max_r0_m_3M"] <= 1 and _mst["max_r1_m_3M"] <= 0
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
            cr[tt] = (cr[tt] - I4 * cc) % P; cr[MM + tt] = (cr[MM + tt] + cc) % P; cr[2 * MM + tt] = (cr[2 * MM + tt] + I4 * cc) % P
    return cr
_ur0, _ur1, _uc00, _uc01, _uc10 = _unwrap_crt3_3coeff(_mk_crt3(_pu0, _Mu), _mk_crt3(_pu1, _Mu), _Mu, _pu0[0], _pu0[1], _pu1[0])
assert _ur0 == _pu0 and _ur1 == _pu1 and _uc00 == _pu0[3 * _Mu] and _uc01 == _pu0[3 * _Mu + 1] and _uc10 == _pu1[3 * _Mu]

# Bit-exact top-down outer chunk overwrite safety (2row_top + 4-row CRT chunks, partial last chunk)
_Mt, _kt = 64, 126; _Llot = 2 * _kt + 37; _degt = _Llot + 2 * _kt
_at = [_rl.randrange(P) for _ in range(_degt)] + [1]
_bt = [_rl.randrange(P) for _ in range(_degt - 1)] + [1] + [0]
_Rot, _, _ = _hgcd3_moller(_at[_Llot:], _bt[_Llot:], 2 * _kt, 8, _mst)
_r0ref = _padd(poly_mul(_Rot[0][0], _at), poly_mul(_Rot[0][1], _bt))
_r1ref = _padd(poly_mul(_Rot[1][0], _at), poly_mul(_Rot[1][1], _bt))
_Abuf, _Bbuf = list(_at), list(_bt)
_t0t = _padd(_mul2(_Rot[0][0], _Abuf[_Llot:], _Mt), _mul2(_Rot[0][1], _Bbuf[_Llot:], _Mt))
_t1t = _padd(_mul2(_Rot[1][0], _Abuf[_Llot:], _Mt), _mul2(_Rot[1][1], _Bbuf[_Llot:], _Mt))
for _ix in range(_Llot, len(_Abuf)):
    _Abuf[_ix] = _t0t[_ix - _Llot] if (_ix - _Llot) < len(_t0t) else 0
    _Bbuf[_ix] = _t1t[_ix - _Llot] if (_ix - _Llot) < len(_t1t) else 0
_ncht = (_Llot + _kt - 1) // _kt
for _ci in range(_ncht - 1, -1, -1):
    _ss = _ci * _kt; _clen = min(_kt, _Llot - _ss)
    assert _clen > 0 and (_kt + _clen - 1) <= 4 * _Mt
    _ac, _bc = _Abuf[_ss:_ss + _clen], _Bbuf[_ss:_ss + _clen]
    for _ix in range(_ss, _ss + _clen): _Abuf[_ix] = 0; _Bbuf[_ix] = 0
    _p0c = _padd(poly_mul(_Rot[0][0], _ac), poly_mul(_Rot[0][1], _bc))
    _p1c = _padd(poly_mul(_Rot[1][0], _ac), poly_mul(_Rot[1][1], _bc))
    for _off, _val in enumerate(_p0c):
        if _ss + _off < len(_Abuf): _Abuf[_ss + _off] = (_Abuf[_ss + _off] + _val) % P
        else: assert _val == 0
    for _off, _val in enumerate(_p1c):
        if _ss + _off < len(_Bbuf): _Bbuf[_ss + _off] = (_Bbuf[_ss + _off] + _val) % P
        else: assert _val == 0
assert _ptrim(_Abuf) == _r0ref and _ptrim(_Bbuf) == _r1ref

for deg_t in (60, 124):
    bo = {"apply_inv_fwd_M1_ab": [], "apply_inv_inv_r0_r1": [], "mat_mul_fwd_M1_M2": [], "mat_mul_inv_R00_R11": [], "q_mul_inv_QR1": [], "tree_shapes": set()}
    hr = lambda t, k: int.from_bytes(hashlib.sha256(f"appA|{deg_t}|{t}|{k}".encode()).digest(), "little") % P
    cg = [1 + (hr("g", 0) % (P - 1)), hr("g", 1), hr("g", 2), 1]
    ca = _ptrim(poly_mul(cg, [hr("a", k) for k in range(deg_t - 3)] + [1]))
    cb = _ptrim(poly_mul(cg, [hr("b", k) for k in range(deg_t - 4)] + [1]))
    while _pdeg(cb) >= 0:
        if _pdeg(ca) <= 16 or _pdeg(cb) <= 4: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = _hgcd3_h(ca, cb, _pdeg(ca), I4, bo)
            if _pdeg(cb) >= 0: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(bo["tree_shapes"]) >= 2
    assert all(min(bo[g]) >= 2 for g in ("apply_inv_fwd_M1_ab", "apply_inv_inv_r0_r1", "mat_mul_fwd_M1_M2", "mat_mul_inv_R00_R11", "q_mul_inv_QR1"))

# Straight-line CODE_REGS check (shared + 2x-inlined Rader-257/Rader-43 + Fermat P-2 = 330w < 2,097,152 B)
_r257_cw = (_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128))
_r43_cw = (_op43r.tot() - _meter_slice_loop(21))
_fermat_inv_w = _pow_ops(P - 2)
assert _fermat_inv_w == 330 and _fermat_inv_w * 32 == 10_560
_code_regs_est = 32 * (387 + 36 + L_LOADS + 42 + 256 + L_TOT + 1600 + 3200 + 3077 + 3079 + _fermat_inv_w + _r257_cw + _r43_cw + 4096)
_code_regs_inlined = _code_regs_est + 32 * (_r257_cw + _r43_cw)
assert _code_regs_est == 1_029_504 < _code_regs_inlined == 1_525_952 < CODE_REGS

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256 and 96 + 48 + 90 + 2 + 4 + 2 == 242 <= 256
assert 16 + 15 + 16 + 1 == 48 <= 256 and 32 + 31 + 32 + 1 == 96 <= 256
assert 116 + 6 == 122 <= 256 and 128 + 63 + 2 == 193 <= 256 and 43 + 4 + 21 == 68 <= 256 and 4 + 6 + 8 == 18 <= 256

c1k7_raw = t_c1k7 + m_raw - Decimal(20); c1k7_mgn = c1k7_raw + _exact_mgn
c1k6_raw = t_c1k6 + m_raw - Decimal(20); c1k6_mgn = c1k6_raw + _exact_mgn
print(f"CLAIM_SYNC_OK={_claim_file.name} N_max={N_MAX:,} ROW_D={ROW_D:,} t_raw={t_raw:.8f}<{T_CLAIM} mem={m_raw:.8f}<{M_CLAIM} norm={NORM_CLAIM} EXACT_MGN={_exact_mgn:.8f}")
print(f"PRETX_PK={PRETX_PK:,} ({100*PRETX_PK/POOL_CAP:.4f}%) OUT_PK={OUT_PK:,} ({100*OUT_PK/POOL_CAP:.4f}%) LO_PIN={LO_PIN_PK:,} ({100*LO_PIN_PK/POOL_CAP:.4f}%) D_PEAK={d_peak:,} ({100*d_peak/POOL_CAP:.4f}%) EV={d_ev} T1_MAX_BM={MAX_T1_BM}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} K3_43_257_B={K3_43_257_WORDS*32} O2_TW_B={O2_TW_WORDS*32} TBL_BYTES={tw_tables} SUB_PK_M1R2={SUB_PK_M1R2:,} SLAB_USED_M1R2={SLAB_USED_M1R2:,}")
print(f"SCHLUPFZAHLI=(tot={_sw_tot},tight={_sw_tight},min_hr={_sw_min_hr}) MOLLER_STATS={_mst} DMQR_MET={_dmqr_met}")
print(f"MOLLER3_T1_R={(_op_rt1.tot()+8*_Mm_r)/_Mm_r:.3f}<={T1_LIN_R} T2_R={(_op_rt2.tot()+8*_Mm_r)/_Mm_r:.3f}<={T2_LIN_R} OUT_R={(_op_ro3.tot()+_op_rov.tot())/_Mm_r:.3f}<={OUT_LIN_R}")
print(f"MOLLER3_H={_h_met} RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f}<={RO_FOLD_2R} TOP_R={_op_t2r.tot()/_Mm_r:.3f}<={OUT_2ROW_TOP_R} TOP_H={_t2h_met}")
print(f"RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f},{_op_rf4h.tot()/_Mh_lin:.3f})<={RO_FOLD_4R} OUT_4R_R={_op_o4r.tot()/_Mm_r:.3f}<={OUT_LIN_4R_R} OUT_4R_H={_o4h_met}")
print(f"RADER257_R=({_r257_f2.tot()},{_r257_i2.tot()})<={RADER257_VEC} RADER257_FP2={_or1.tot()+_or2.tot()+_ocb257.tot()}/{2*257*33} RADER43=({_op43r.tot()},{_op43r.tot()+_op43i.tot()+_ocb43.tot()})/{2*43*33} DFT3=16")
print(f"CODE_REGS=({_code_regs_est:,},{_code_regs_inlined:,})/{CODE_REGS:,} (fermat_p2={32*_fermat_inv_w:,}) OpMeter={OpMeter.ops} p_succ_bound={p_succ_bound:.18f}>0.39199")
print(f"CNT1_K7={ROW_D_CNT1_K7:,} t={t_c1k7:.7f} raw={c1k7_raw:.5f} mgn={c1k7_mgn:.5f} CNT1_K6={ROW_D_CNT1_K6:,} t={t_c1k6:.7f} raw={c1k6_raw:.5f} mgn={c1k6_mgn:.5f}")
print("ALL r=13 R5 APPENDIX A CHECKS PASSED!")
```