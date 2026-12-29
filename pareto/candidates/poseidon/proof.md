# Orchard Poseidon `r = 12` (`poseidon-orchard-r12-prefix-v1`): R12 Wave-11b Hardening (Unfused `q_hat` NTT Update, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts, `Nulltarnig` Probe) and `time_log2 = 48.92438`

**Revision R12 Summary (Wave-11b Hardening on Unsubmitted `R11` `2e17da8e`, `0.00000` b Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]`):** Explicitly implements, verifies bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory across every regime active in `r = 12`: **1D Real** (`j = 8..32`, `26*M + 5`) and **1D Herm `4m/3m`** (`j = 33..39`, calling real `_fp2_m4` -> `36*M + 8` and real Karatsuba `_fp2_m3` -> `40*M + 8`, zero add undercount; `2D_fp` is N/A because `J_MAX = 39 < 49`). Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..39` (1D Real: `47*M+395 <= 68*M`; 1D Herm `4m`: `57*M+398 <= lump[j] + 24*M - 1`; 1D Herm `3m`: `61*M+398 <= lump[j] + 8*M - 1`, incl. `j = 38` asymmetric `kr0=False, kr1=True` and `j = 39` both-dropped `kr0=False, kr1=False`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= lump[j]` alone (`>= 63.751*M`).
2. **`M-1` (`j = 48` N/A; top-level `r = 12` tables itemized in `SLAB_D`):** Because `J_MAX = 39 < 48`, `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB` table, `sc_eff`, `g48` stepping, `_W31_gt`) and the `43` factor (`j >= 42`) are **N/A** for `r = 12`. All runtime tables (`PFA-768` `119,936` B, `Rader-257` kernel `16,448` B, `Z257` `257` `F_{p^2}` table `16,448` B, `O_2` `uz_k` / inverse buffer `16,384` B [`8,256` B exact], `32` primitive roots `1,024` B, `j = 33` split roots `128` B; total `tbl_bytes = 170,368` B `<< 2 GiB` reservation inside `SLAB_D = 2^36`) are explicitly itemized and asserted inside Appendix A.
3. **`m-1` (`1D M1r2_t = 4*BM` push/pop on `hi` in `TwoEndedArena` for all `j <= 39`):** Pushes/pops `j{j}_M1r2_t = 4 * BM` on `hi` across all `j = 28..39` (`t1_live <= 25 * BM <= 30 * BM`; `d_peak = d_peak_sb = 237,318,417,940,480` B = `96.8468%` unchanged; `ar.ev = 73,738`, `+8,190` events vs R11's `65,548`), and verifies `j = 8..27` via `run_sub_arena(18)` matching `_sub_pk_ind(18)` plus closed-form `SUB_PK_M1R2 = 38,654,695,200` B (`+ 2 GiB = 40,802,178,848` B = `59.38%` of `SLAB_D = 68,719,476,736` B).
4. **`M-2` (Live `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards + derived `Schlupfzahli`):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live guards across base-loop, base-exit, recursive pre-CRT3 (after `R1` and `R2`), post-unwrap early-return/main, inline `midQ`, and post-midQ early-return/main, verified by non-vacuous direct unit tests for all four guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`). Quantifies `Schlupfzahli` across all `53` outer windows (`39 / 53 = 73.6%` tight at `<= 1` coeff headroom, `0` aliasing) alongside the crossing-quotient `deg(q_cross) = 2` tests.
5. **`MAJOR-A` (`_b7_wc` derived base-case receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update) and itemizes straight-line Fermat `P - 2` (`_pow_ops(P - 2) = 330` words = `10,560` B) in `CODE_REGS` (`990,400` B = `47.23%` shared; `1,449,408` B = `69.11%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` precision & `Nulltarnig` probe cleanliness:** States exact `c_row` batch widths (`cnt = 2` for power-of-two `j = 8..33`, `k <= 6` strictly; `cnt = 257` for Hermitian `j = 34..39`, `odd = (257,)`, `k <= 7` streamed 1 slice resident in `256` regs, conservatively `<= min(1024, 2 * 257) = 514`), removes unpinned offline count prose, and omits out-of-scope calibration keys in `experiments/exp_r12_probe.py` (zero `null` inside `observations`).

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r12-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 12` partial rounds `4..15`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(12) = 216 + 21 * 12 = 468` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r12-prefix-v1` | `r = 12`, `C(12) = 468`, `D = 5^18 = 3,814,697,265,625`, `m = (D - 1)/2 = 1,907,348,632,812` |
| Total primitive operations `N_max` | `249,887,786,586,509,512` | Exact integer sum of Section 8.1 rows (zero duplicate setup row, Appendix A) |
| **`time_log2`** (`log2(N_max / 468)`) | **`48.92438`** | Raw `48.9236933` (`+0.00069 b` upward margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `245,113,785,679,872` B | `POOL_CAP (245,045,064,105,984) + SLAB_D (68,719,476,736) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`47.80144`** | Raw `47.8004450` (`+0.00100 b` upward margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`76.72582`** | `48.92438 + max(0, 47.80144 - 20) = 76.72582` (`+0.00000 b` vs unsubmitted `R11` `2e17da8e` and superseded live `R10` `c73d9187` `76.72582`, `+0.04088 b` honest repair cost vs `a2c22290` `76.68494`, `+0.02025 b` vs prior `900d1d8d` `76.70557`, `-0.00123 b` vs rival `fc821b3b` `76.72705`, `-0.13281 b` vs accepted `089c1b6b` `76.85863`) |
| `preprocessing_log2` | `20` | Offline literal derivation counted `PREP_UB = 105,595` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q >= 0.3930`, outward-rounded below Poisson law `1 - e^{-1/2} - 2^{-350} = 0.39346934...`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-140`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242`, establishing `0.3930 - 0.001 - errors = 0.391999999999999972... > 0.39199 >= 0.39` |

### Key Structural Advances

1. **Zero `Rader-463`, Zero 2D Coset Toeplitz (100% Pure 1D `N_full = 2^32 * 3 * 257`):** Because `2^32 || (P - 1)`, `3 | (P - 1)`, and `257 | (P + 1)`, we have `2 * N_full = 2^33 * 3 * 257 | (P^2 - 1)` with zero `Rader-463` barrier (`463 - 1 = 2 * 3 * 7 * 11` lacks `7` and `11` in `P^2 - 1`). All `31` Graeffe steps run on full untruncated `O_1: X^{N_full} - 1` and `O_2: X^{N_full} + 1` inside `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP = 245.05` TB), requiring only one 1D extension per Graeffe step.
2. **Exact `O_2` Even/Odd Real Split at `2^32` (`1.0x` Storage, Zero `F_{p^2}` Power-of-2 Butterflies):** Because `W_{2^32}` and `BETA = 5` are both QNRs in `F_p`, `G0_O2 / 5` (where `G0_O2^771 = W_{2^32}`) is a verified QR in `F_p`, yielding an explicit `C_O2 in F_p` with `(C_O2 * u)^2 = G0_O2` and `(C_O2 * u)^{N_full} = -1`. Splitting `f(X) = f_e(X^2) + X * f_o(X^2)` reduces `O_2'` to two purely-real `2^31 * 3 * 257` transforms (`a_mid2 = 24 = 6+6+6+6`) plus an exact in-place `combine`/`uncombine` kernel (`3,208` ops per `514` real words = `6.24` ops/word, conservatively charged at `7 * N`), preserving `1.0x` real storage and Frobenius closure.
3. **Exact `74/128` Van der Hoeven TFT + Block-Constant Real `M_1(y_s)^{-1} in F_p`:** For the `185` Montgomery squaring steps (`v = 2^37`, `140` bit-0 + `45` bit-1), we truncate the top `7` radix-2 layers to `74/128` blocks (`N' = 74 * 2^25 * 3 * 257 = 1,914,414,563,328 = 1.003705 * (m + 1)`) using exact `Scaled-ITFT(128, 74)`. Because `B = 2^25 * 3 * 257` is even, every root `x` on block `s in {0..73}` of `O_2'` satisfies `x^B = (x^2)^{B/2} = d_s = W_{256}^{2 bitrev_7(s) + 1} in F_p`, so `M_1(x)^{-1}` remains a single purely-real block constant (`74` words = `2,368` B, `0` array loads, `1.0` real MUL per word).
4. **`k = 7` Streamed `ob128` (`MID25` + Stage D `j = 35..38`), Per-Slice `loop_ctrl` (`+cnt`) & `K7_SLICE_EXTRA * cnt`, `OB_CONST[k] = 2*(2^k-1)+15`, and Partial `j = 38` Retain (`M1r1`):** Streamed single-slice `ob128` (`128` data + `127` twiddles + `1` scratch = `256 <= 256` field regs, `0` scaling constants, explicit `+4` ops/slice safety margin billed literally as `K7_SLICE_EXTRA * cnt`, per-slice `+cnt` base-pointer advance inside `loop_ctrl(cnt)`, `no-w1`) cuts Stage C `MID25` to `(6, 6, 6, 7)` (`45.629692` ops/word) and Stage D `j = 35..38` to `(6, 6, 6, 7)`, `(6, 6, 7, 7)`, `(6, 7, 7, 7)`, `(7, 7, 7, 7)` (keeping `cnt = 2, k <= 6` on `j = 8..33` and `B_NTT_PW = 84` in Stage B). Using the online `k`-scalar bound `OB_CONST[k] = 2*(2^k-1)+15` (`(2^k-1)+4k <= 2*(2^k-1)+15` for all `k = 1..7`, incl. `28` `tw/st/wk_s` load/store ops at `k = 7`), keeping `M1r1` at `j = 38` (`DROP_FROM_R0 = 38, DROP_FROM_R1 = 39`, single-buffer streamed re-transforms into `Mo` at `j >= 38`, since full `DROP_FROM = 39` overflows `POOL_CAP` by `1.081` TB), and fixing `TOP7_prime(128, 74)` (`128 + 32 + 73 + 5 + 1 = 239 <= 256`, dead `a_hi` removed, `+7` scaling-constant loads billed on `OP_I1/OP_I2`), a `73,738`-event physically pure LIFO `TwoEndedArena` walk (incl. `1D M1r2_t = 4*BM` on `hi` across `j = 8..39`) verifies Stage D peak (`237,318,417,940,480` B = `96.8468%` of `POOL_CAP`, `7,726,646,165,504` B headroom) under **Moller pure-matrix HGCD (`_hgcd3_moller` + 3-coeff CRT3 unwrap + unfused `q_hat` NTT update + outer `2row_top`)** and the explicit **4-row CRT `X^M - {1, -1, i, -i}` outer loop** (`w = 0` streamed in `26*BM_39` with `out_M_coeff = 8*BM_39` strictly on `hi`; un-streamed `30*BM_39 = 104.0541%` and `lo`-pin `38*BM_39 = 118.4685%` asserted to OOM; `w = 1..4` compacted with `4*deg` ops billed at `<= 96.6903%`).

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Its verified exact factorization invariants are:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0` and `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222` equal to `1`, bits `221..94` equal to `128` consecutive zeros (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, and `257 | (P + 1)`, so `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a quadratic non-residue modulo `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.
- `G0_O2 = 0x389882c8b484b780ae5c7c89ad5dfbeafb92f1f618ebc44307f2abb454ec544` satisfies `G0_O2^771 == W_{2^32}`, and `C_O2 = 0x24a8b4ea38fd42fd9625814982174e7a1df8ac4048277fafc386e8366b80bd46` satisfies `5 * C_O2^2 == G0_O2` and `(C_O2 * u)^{N_full} == -1` in `F_{p^2}`.

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address control is charged explicitly via `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`, which charges `1` explicit base-pointer advance op per streamed slice (`loop_ctrl(771) = 1,073`, `loop_ctrl(257) = 361`, `loop_ctrl(2) = 13`) assuming within-slice stride-16 offsets and 8-way unrolled group base offsets are immediate displacements folded into load/store instructions. Every kernel strictly obeys `<= 256` simultaneously live field registers:

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`111` if resident) | `3` | **`18 <= 256` (`129 <= 256` if all `111` resident)** |
| Middle radix-2 pass `ob32` (`k = 5`, `cnt = 1` / `cnt = 2`, `MID25`, Stage B) | `32` / `64` | `31` | `2` | **`65` / `97 <= 256`** |
| Middle radix-2 pass `ob64` (`k = 6`, `cnt = 1`, `MID24`, Stage B odd coset, Stage D) | `64` | `63` | `2` | **`129 <= 256`** |
| Batched middle radix-2 pass `ob64` (`k = 6`, `cnt = 2`, Stage B pairs, Stage D `j = 8..33`) | `128` | `63` | `2` | **`193 <= 256`** |
| Streaming `MID25` `ob128` (`k = 7`, `cnt = 771`, slices streamed, 1-scratch) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`tw`-build phase: `21 + 127 + 2 = 150 <= 256`) |
| Streaming `MID24` `ob64` (`k = 6`, `cnt = 771`, slices streamed) | `64` (1 slice) | `63` | `2` | **`129 <= 256`** |
| Streaming Stage D `j = 34..39` `ob128`/`ob64` (`k <= 7`, `cnt = 257`, slices streamed) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`k <= 6`: `129 <= 256`; `k=7, cnt=2` excluded: `384 > 256`) |
| Resident-table `ob128` (`k = 7`, `cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`, 1-scratch) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`tw`-build phase: `21 + 127 + 2 = 150 <= 256`) |
| Online `k`-scalar DIF `ob64`/`ob128` (`k <= 7, cnt = 1`; `k <= 6, cnt = 2`) | `128` / `128` | `21` / `18` (`tw, st, wk_s`) | `2` / `3` | **`151` / `149 <= 256`** (`209` if `63` `k=6` twiddles also kept) |
| `DFT_3` (`3`-pt real NTT, `W_3 in F_p`, Stage B/C/D) | `3` | `2` (`INV2, S3`) | `3` | **`8 <= 256`** (`<= 10` w/ `2` extra loop/twiddle regs) |
| Stage B `PFA-768` (`6 x 128` Pass 2 fused `DIF128+mul+DIT128`) | `128` | `67` (`63 W_128 + 4 DFT3`) | `3` (`b_hat` + `2`) | **`198 <= 256`** |
| Real-to-Hermitian `Rader-257` (`M = 128` sequential even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| `O_2` `combine`/`uncombine` (streaming `257`-slice pairs) | `4` | `6` (`sc, BETA, inv5, uz_k` streamed) | `8` | **`18 <= 256`** |
| Fused `TOP7_full(128)` (Graeffe phase) | `128` | `64` | `2` | **`194 <= 256`** |
| Fused `TOP7_prime(128, 74)` (`FTFT` / `Scaled-ITFT`, `e0 = 64` worst case) | `128` + `32` (`tmp_e`) | `73` (`|W_256^e|`) + `5` (`1/2..1/64`) | `1` | **`239 <= 256`** (`253 <= 256` even un-folded `87` raw twiddles; `0` overlap) |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

**Streaming-schedule clarification (`cnt = 257`, `771`) and `k = 7` / `TOP7_prime` constant audit:** Under the streaming schedule for `MID25` (`k = 7`, `cnt = 771`), `MID24` (`k = 6`, `cnt = 771`), and Stage D `j = 34..39` (`k <= 7`, `cnt = 257`) -- as well as the `H-BATCH-2` fallback resident-table `k = 7, cnt = 1` configuration on Stage D `j = 8..33` -- the `2^k - 1` twiddles stay resident in the field register file while the `cnt` parallel slices stream one slice at a time. For `k = 7` (`ob128`), the exact 1-scratch in-place butterfly write ordering `t = u - v; u = u + v; v = t * ww` uses `128` data + `127` twiddles + `1` scratch = **`256 <= 256`** field registers (during the per-block twiddle-build phase before any slice is loaded, `21` `tw/st/wk_s` + `127` twiddles + `2` scratch = `150 <= 256`). Because `ob128` is an unscaled radix-128 DIF pass (`1/N_full` normalization is folded into `Rader-257` / `m_s^{-1}`), **`0` scaling constants** (`inv_sz`, `inv2`, `1/2..1/128`) are needed inside `ob128`; as an extra conservative safeguard, `col_pass_ops(7, nb, cnt)` literally bills **`+4` ops/slice** (`K7_SLICE_EXTRA * cnt` with `K7_SLICE_EXTRA = 4`). Simultaneous `cnt = 2, k = 7` is strictly excluded (`2 * 128 + 127 + 1 = 384 > 256`). For `TOP7_prime(128, 74)` (`MAJOR-1` fix), Appendix A removes the dead `a_hi` copy and instruments every actual `W_256` multiply and scaling constant (`{'1/2', '1/4', '1/8', '1/32', '1/64'}`, `0` overlap with `W_256` twiddles): `ITFT(128, 74)` at `e0 = 64` spans all `128` `buf` slots plus peak `32`-word `tmp_e` (`h = 32` in `ftft_sub`), `73` distinct `|W_256^e|` twiddles (`87` even without sign-folding `W_256^128 = -1`), `5` scaling constants, and `1` scratch = **`239 <= 256`** (`253 <= 256` un-folded; `e0 = 0`: `207 <= 256`; `FTFT`: `165` / `206 <= 256`), and `OP_I1` / `OP_I2` explicitly bill **`+7` scaling-constant loads** (`inv_64, inv_2, inv_32, inv_2, inv_8, inv_2, inv_4`). The Stage B inverse NTT stays at `cnt <= 2` (`148` pairs at `cnt = 2` + `1` odd coset at `cnt = 1`, `B_NTT_PW = 84`, strictly conservative above derived `81`). For `m-1` hardening, real `Rader-257` is `_OpC`-metered with `_meter_slice_loop(128) = 181`, `charge_2pass=True` (`+256` re-loads/stores), and `W_128` (`63` regs) resident across the `2^a` slices (`128 + 63 + 2 = 193 <= 256` regs; `7,351` fwd / `7,355` inv `<= 7,376 = ceil(28.7 * 257)`, `ODD_C[257] = 28.7`), `DFT_3` is `_OpC`-metered (`16` ops with `INV2, S3` resident `<= 17.1 = 3 * 5.7`, `ODD_C[3] = 5.7`), and `R12` asserts straight-line `CODE_REGS` fits (`990,400` B shared / `1,449,408` B `2x`-inlined, both including straight-line Fermat `P - 2` `330` words = `10,560` B, `< 2,097,152` B). `R12` preserves `M-1` cleanliness: `OB_PER_POS` carries zero `-(2^kl - 1)/2^kl` trivial-twiddle discount.

---

## 3. Stages A & B: Bypass Line, `281`-Arith + `111`-Load Scaled `L(W)`, and `O_1` Initialization

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Along the affine bypass line entering round `2`, `st_2(W) = st_c + W * st_w`, the bijection `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` maps the `r = 12` Orchard digest to a univariate polynomial `f_D(W) in F_p[W]` of exact degree `D = 5^{2 + 12 + 4} = 5^18 = 3,814,697,265,625` with nonzero leading coefficient `a_D` (verified in Appendix A). Drawing a uniform centre `c in F_p` (rejection-capped at `64` independent `255`-bit draws, `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact degree `m = (D - 1)/2 = 1,907,348,632,812`, leading coefficient `a_D` in `t^m`, and constant term (`t^0`) whose leading term in `c` is `D * a_D * c^{2m}`.

### 3.2 Exact `281`-Arith + `111`-Load Scaled Sparse Line Program `L(W)`
Backward Grassi et al. sparse factorization across the `12` partial rounds (`m_{00}' = 1` on all `12` partial rounds, `w_0' = w_1' = 1` on partial round `0`) plus column-`0` row-scale pulling yields `L(W) = OUT_SCALE^{-1} * f_D(W)` with **`281` canonical `F_p` arithmetic operations (`110 ADD + 171 MUL`)** = `24 + 27 + 10 + 11 * 12 + 72 + 16 = 281`, plus **`111` nontrivial constant-literal loads** (`r2_shift`: `3`, `M_2_p` cols `1..2`: `6`, `rc_3_p`: `3`, `M_entry_p`: `9`, `scaled_partial`: `3 + 11 * 5 = 58`, `rc_60..62`: `9`, `M_60..62_p` cols `1..2`: `18`, `rc_63_p`: `3`, `r63_w1, r63_w2`: `2`; `0` entries equal to `0` or `1`, `103` distinct values, with all `M_*_p[i][0] == 1` and `scaled_partial[0][1:3] == (1, 1)` verified directly inside `eval_L_r12` in Appendix A), totaling `392` ops per call before the `+30` state/loop overhead, verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 12)` in Appendix A. Because all `111` literals fit simultaneously inside the `256`-word field register file (`111 + 18 = 129 <= 256` registers, `3,552` B inside `CODE_REGS = 2,097,152` B), explicitly billing all `111` constant-literal loads per `L(W)` call in both Stage B `B_EVAL` and Stage F is strictly conservative (no zero-cost immediates or uncharged streaming assumed). Offline literal derivation is explicitly op-counted in Appendix A: `L(W)` constants (`389` adds + `966` muls + `63` inversions x `330` muls = `22,145` ops), `hom[0] != 0` check (`< 200` ops), `INV5` extended GCD (`<= 1,024` ops), `prim_fp` searches (`3, 4, 256, 1024, 2^32`: `5,326` ops), `Z_257` search (`2 * 10 * 5 * 729 = 72,900` `F_p` muls conservative upper bound in Appendix A: `5` `F_p` muls per `F_{p^2}` mul x `729` `F_{p^2}` ops per `500`-bit exponentiation), and `G0_O2` / `C_O2` Tonelli-Shanks square root (`<= 4,000` ops), totaling **`PREP_UB = 105,595 < 252,000 << 1,000,000`** charged inside `ROW_G` (`preprocessing_log2 = 20`, `0` B advice).

### 3.3 Stage B Evaluation, `297`-Pt Interpolation, and `O_1` Initialization (`ROW_B = 2,455,454,366,424,320`)
Let `H_B = 3 * 2^31 = 6,442,450,944` (all elements are QRs in `F_p` since `2^32 * 3 | (P - 1)`). Choose `K_B = 297` disjoint geometric QR cosets `u_0 r^k H_B` with `u_0 = 1, r = 49 = 7^2` (`N_B = 297 * H_B = 1,913,407,930,368 >= m + 1`; `(49^{H_B})^j != 1` for all `j = 1..296` verified in Appendix A, with `sqrt(49^k h_j) = 7^k W_{3 * 2^32}^j`):
1. **Evaluation (`B_EVAL`):** `2 * (281 + 111 + 30) + 12 = 856` ops/point (two `L(W)` calls each billed `110 ADD + 171 MUL + 111` constant-literal loads `+ 30` state/loop overhead, plus `12` ops for diff, `(2 s)^{-1}` update, mul, store, and loop control; strictly conservative since all `111` literals fit in `111 + 18 = 129 <= 256` field registers; the one-off initial `(2 s)^{-1}` inversion of `330` ops and the `<= 64` Stage A rejection draws are absorbed inside the `+10^9` additive term): `B_EVAL = 856 * N_B + 10^9 = 1,637,878,188,395,008`.
2. **Interpolation (`B_INTERP`):** On the `297 = 148 * 2 + 1` independent cosets run one inverse real `3 * 2^31` NTT using **no** `cnt = 3` pass (`3 * 64 + 63 + 2 = 257 > 256` under simultaneous residency; moved to `cnt <= 2` purely out of conservatism, not necessity, see Section 2 streaming-schedule note). Instead, schedule `148` coset pairs at `cnt = 2` (`honest_ob64(31, 2) = 73.523942`, `73.352067` pre-`+cnt`, DP pass sequence `(5, 5, 5, 5, 5, 6)`) plus `1` remainder coset at `cnt = 1` (`honest_ob64(31, 1) = 87.860383`, `87.688508` pre-`+cnt`, DP pass sequence `(5, 5, 5, 5, 5, 6)`), keeping `<= 209 <= 256` live field registers on every pass (`ob32` `k = 5, cnt = 2`: `2 * 32 = 64` data + `31` twiddle + `2` scratch = `97 <= 256`, online zero-table `64 + 15 + 3 = 82 <= 256`; `ob64` `k = 6, cnt = 2`: `2 * 64 = 128` data + `63` twiddle + `2` scratch = `193 <= 256`, online zero-table `128 + 18 + 3 = 149 <= 256`, conservative union `128 + 63 + 18 = 209 <= 256`; remainder coset `cnt = 1`: `ob32` `65 <= 256`, `ob64` `129 <= 256`; radix-3 `DFT_3` layer `+5` ops/word: `3` data + `2` constants + `3` scratch = `8 <= 256`, `<= 10` incl. extra loop/twiddle regs; note `2` live cosets occupy `2 * 32 * H_B = 412.3` GB and all `297` cosets `32 * N_B = 61.23` TB `<< POOL_CAP = 245.05` TB). Under `OB_CONST[k] = 2*(2^k-1)+15` and `loop_ctrl(cnt)` `+cnt`, `ceil_frac(honest_ob(31, 2, 6) + 5 + 2) = 81` (`80.523942`) and the exact `297`-coset blend `ceil_frac((296 * honest_ob(31, 2, 6) + honest_ob(31, 1, 6)) / 297 + 5 + 2) = 81` (`80.572212`); we conservatively retain **`B_NTT_PW = 84` ops/word** (`+3` ops/word extra margin; even fully unbatched `cnt = 1` across all `297` cosets gives `B_NTT_PW_B1 = 95` ops/word, `N_MAX_B1 = 249,908,834,073,743,560`, `t_raw_b1 = 48.9238148`, still `+0.00057 b` below `48.92438`). Follow at each of `H_B` frequencies by a **full** `297`-point Bostan-Schost geometric interpolation `y_j = f(r^j) -> c_k` (`S(X) = sum_j w_j / (X - r^j) mod X^{297}` via correlation with `r^{-C(t,2)}`, then `g(X) = M(X) S(X) mod X^{297}` with `M(X) = prod_{j=0}^{296}(X - r^j)`), executed via **two** Good-Thomas PFA `3 x (2 x 128) = 768` fixed-kernel linear convolutions (`gcd(3, 256) == 1`, zero inter-stage `3`-to-`256` twiddles, `297 + 297 - 1 = 593 <= 768`, `W_128^{-j} = -W_128^{64-j}` reusing the `63` persistent `W_128` registers, `<= 198 <= 256` field regs, `119,936` B `<< 2` GiB scratch). Appendix A executes the full inverse map bit-exact (`g_raw == c_true` and `peval(g_raw, r^j) == y_j` for all `j = 0..296`) and counts EVERY `ADD`/`SUB`/`MUL`/`LOAD`/`STORE`/`CTRL` op: **`50,501` ops = `170.04` ops/word** (`26,284` add + `12,830` mul + `6,601` ld + `3,666` st + `1,120` ctrl; even adding un-fused `a_rev`/`s_vec` transfers gives `51,095 = 172.04` ops/word `<= 180` charged, `+2,365` ops/freq headroom; precomputing `M_poly, alpha, beta, b1_hat, m_hat, W_256` once online costs `< 300,000` ops `<< C_SETUP = 10^11`): `B_INTERP = (84 + 180) * N_B + 10^9 = 505,140,693,617,152`.
3. **Forward 1D Transform onto `O_1` (`B_FWD_O1`):** Zero-pad `g_c(t)` to `N_full = 2^32 * 3 * 257 = 3,311,419,785,216` and run `TOP7_full -> MID25 (k=7: 6,6,6,7) -> DFT_3 + Rader-257`: `B_FWD_O1 = 312,435,484,412,160`.
Total Stage B: `ROW_B = 2,455,454,366,424,320`.

---

## 4. Stage C: Pure 1D `2^32 * 3 * 257`, `O_2` Even/Odd Split, and `74/128` TFT

### 4.1 Real-to-Hermitian `O_1` / `O_2` Kernels and Exact `O_2` Combine Cost
- **`DFT_3` (`16` ops / `3`-vec = `5.33` ops/word `< 5.7 = ODD_C[3]`):** `_OpC`-metered in Appendix A: `8` arith (`6` adds + `2` muls using resident `INV2, S3 = (W_3 - W_3^{-1})/2`) + `6` load/store + `2` ctrl = `16` ops (verified bit-exact).
- **Real-to-Hermitian `Rader-257` (`7,376` ops / `257`-vec = `ceil(28.7 * 257)`, `ODD_C[257] = 28.7`):** `_OpC`-metered in Appendix A with `_meter_slice_loop(128) = 181`, `charge_2pass = True` (`+256` re-loads/stores), and `W_128` (`63` regs) resident across the `2^a` slices (`128 + 63 + 2 = 193 <= 256` field regs; `+63` loop-entry load amortized in `c_row`'s `+2*M`): `7,351` fwd / `7,355` inv `<= 7,375.9` (`+21` ops/vec headroom below `7,376`). Precomputation `_dm257 = 4,868 << C_SETUP = 10^11`.
- **Odd-axis total (`3 * 257 = 771`):**
  - `ODD_VEC_FULL = 128 * 2^25 * (3 * 7,376 + 257 * 16) + 1,024 = 112,699,941,848,064`.
  - `ODD_VEC_PRIME = 74 * 2^25 * (3 * 7,376 + 257 * 16) + 1,024 = 65,154,653,881,344`.
- **Middle power-of-2 layers (`OB_CONST[k] = 2*(2^k - 1) + 15`, `k <= 7`, `cnt = 771`, twiddles resident and slices streamed, `no-w1`):**
  - Note on `w = 1` (`no-w1`): `OB_PER_POS[k] = 3 * k * 2^{k-1} + 2 * 2^k` (`OB_PER_POS[7] = 1,600`) bills a twiddle multiply on every butterfly; `w = 1` skipping only applies to block `bb == 0` (`O(1)` out of `2^{a-7}` blocks) and is **not** claimed.
  - `O_1` (`a_mid1 = 25`): DP optimum at `k <= 7` with explicit per-slice `K7_SLICE_EXTRA * cnt` (`+4` ops/slice) and `loop_ctrl(cnt)` `+cnt` is **`(6, 6, 6, 7)`** (`ob128`: `128 + 127 + 1 = 256 <= 256` field regs, `0` scaling constants; `ob64`: `129 <= 256`; **`45.629692`** ops/word vs `47.597968` in R7): `MID25_1DIR_PER_ARR = 1,180,461,441,154`.
  - `O_2` (`f_e, f_o` each `a_mid2 = 24`): DP optimum at `k <= 7` remains `4` passes of `ob64` (`(6, 6, 6, 6)`, `64 + 63 + 2 = 129 <= 256` field regs independent of `cnt`, `44.109558` ops/word): `MID24_1DIR_PER_ARR = 1,141,134,868,740`.
- **Exact `O_2` `combine`/`uncombine` kernel (`O2_COMB = 7 * N`):** For `x = (C_O2 * w * W_3^m) * zeta_{257}^k * u`, `f(+x) = f_e(x^2) + x f_o(x^2)` and `f(-x) = f_e(x^2) - x f_o(x^2)` preserve exact `1.0x` real storage (`k = 0`: `(A_0, sc * C_0)`; `k = 1..128`: `(Re+, Im+, Re-, Im-)` covering `(+x, -x, x^P, -x^P)`). Verified bit-exact across all `514` roots in Appendix A with full `10`-op `F_{p^2}` Karatsuba+`BETA` (incl. `BETA * zi` / `inv5 * z_inv` and `s1 + s2` adds): `combine = 3,077` ops, `uncombine = 3,079` ops (`+ 256` `uz_k` table loads `+ 128` ctrl `+ 1` `sc` step `+ 2/3` const loads = `3,464` / `3,467` ops = `6.75` ops/word `< 7.00` ops/word charged, `3,598` ops/slice): `O2_COMB_FULL = 7 * N_full`, `O2_COMB_PRIME = 7 * N_prime`.
- **Fused Top-7 Layers (`BLK_TOP7 = 2^25 * 3 * 257 = 25,870,467,072`):**
  - Exact `FTFT(128, 74)` and `Scaled-ITFT(128, 74)` op counts verified bit-exact in Appendix A (dead `a_hi` copy removed; **`+7` scaling-constant loads explicitly billed** on `OP_I1` and `OP_I2` for `inv_64, inv_2, inv_32, inv_2, inv_8, inv_2, inv_4`): `OP_F1 = 758, OP_I1 = 1,178 + 7 = 1,185, OP_F2 = 831, OP_I2 = 1,305 + 7 = 1,312` (peak live field regs `128 + 32 + 73 + 5 + 1 = 239 <= 256`; `253 <= 256` even un-folded).
  - `TOP7_FULL_O1_TO_O2 = 80,094,966,055,936`, `TOP7_FULL_FWD_O1 = 42,013,638,525,952`.
  - `TOP7_PRIME_O1_TO_O2 = 56,501,100,086,272`, `TOP7_PRIME_O2_TO_O1 = 57,898,105,308,160`, `TOP7_PRIME_INV_O1 = 35,002,741,949,440`, `TOP7_PRIME_FWD_O1 = 23,956,052,509,696`.
  - Normalization folding: `(N_full)^{-1}` (and the `1/2` from `O_2` `uncombine`) is pre-folded into `Rader-257` constants on `O_1' -> O_2'` and into the `74` block scalars `m_s^{-1}` on `O_2' -> O_1'` at zero extra ops.
- **Total 1D Extensions (`+ 2 * N` outer loop margin):**
  - `EXT_FULL_O1_TO_O2 = 632,461,955,485,440`.
  - `EXT_PRIME_O1_TO_O2 = 375,838,265,851,068`.
  - `EXT_PRIME_O2_TO_O1 = 377,235,271,072,956`.

### 4.2 Phase C1: `31` Full Untruncated 1D Graeffe Steps (`C_GRAEFFE = 21,025,780,322,625,172`)
Both `O_1` and `O_2` fit untruncated in `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP`). One initial `EXT_FULL_O1_TO_O2` populates `g^{(0)}` on `O_2`. Each of `31` Graeffe steps (`k = 0..30`, yielding `G(Y) = g^{(31)}(Y)` with `Y = t^{2^31} = s^{2^32}`) multiplies `(+x, -x)` pairs on `O_1` and `O_2` (`12 * N_full` honest `F_{p^2}` pointwise + mem ops), running `EXT_FULL_O1_TO_O2` on steps `0..29` (`31` calls total), followed by one `74/128` inverse on `O_1'`:
`C_GRAEFFE = 31 * (12 * N_full + EXT_FULL_O1_TO_O2) + (ODD_VEC_PRIME + 74 * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1) + 10^11 = 21,025,780,322,625,172`.

### 4.3 Phase C2: Step-1-First C2N Initialization (`C_STEP1_C2N = 1,206,357,993,308,042`)
With `v = 2^37` (absorbing bit `222` = `1` plus `37` leading zero bits of `Q_odd`, leaving `185` bits: `140` zeros, `45` ones), `M_1(Y) = prod_{r=0}^{73} (Y^B - c_r)` has `75` nonzero terms (`5,625` ops). With `ell = v + N' - m + 1 = 144,504,883,989`, unchunked 1D Rader-257 Newton inversion uses the single binding `N_NEWTON_BUF = 257 * 2^30 = 275,951,648,768` (`ell + ceil(ell/2) = 216,757,325,984 < N_NEWTON_BUF`, arena peak `144,807,593,861,792` B = `144.81` TB `< POOL_CAP`, exact Newton sum `253,604,345,720,454` ops). Because `rev(Y^v M_1)` has only `N_TERMS = 6` nonzero terms below `ell`, forming `rev(q_0)` is a `6`-term sparse linear combination (`6 * 4 * ell` ops, zero FFT). Total:
`C_STEP1_C2N = newton_ops + 6 * 4 * ell + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N' + 2 * 10^12 = 1,206,357,993,308,042`.

### 4.4 Phase C3: `185` In-Place Montgomery Squarings (`C_LOOP = 150,805,091,710,912,440`)
Because `B = 2^25 * 3 * 257` is even, on block `s in {0..73}` of `O_2'` every root `x` satisfies `x^B = (x^2)^{B/2} = d_s = W_{256}^{2 bitrev_7(s) + 1} in F_p`, so `m_s^{-1} = (N_full * prod_{r=0}^{73} (d_s - c_r))^{-1} in F_p^*` is a single purely-real block constant (`74` words = `2,368` B, `0` array loads, `1.0` real MUL/word).
Each step maintains `[G_inv_O1, R_O1 | G_O2, R_O2]` in-place (`4 * B_N1 = 245,045,064,105,984` B), using full `9`-op Karatsuba `F_{p^2}` multiply (`4.5` ops/word, `6`-op square = `3.0` ops/word):
- Bit-0 pointwise: `O_1'` `11.5` ops/word (`load R_O1 1.0 + sq 3.0 + load G_inv 1.0 + mul 4.5 + store 1.0 + ctrl 1.0`) + `O_2'` `16.5` ops/word (`load R_O2 1.0 + sq 3.0 + load q_O2 1.0 + load G_O2 1.0 + mul 4.5 + sub 1.0 + m_s^-1 1.0 + store 1.0 + copy 2.0 + ctrl 1.0`) = **`28.0 <= 30.0`** ops/word (`+2.0` headroom).
- Bit-1 pointwise: adds `x = u * (C_O2 * w * W_3^m) * zeta_{257}^k` on `O_2'` (`+6.0` ops/word, `-x` free negation) and `+5.0` ops/word on `O_1'`, totaling **`39.0 <= 40.0`** ops/word (`+1.0` headroom, charged at `40 * N'`).
Thus: `SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N' = 810,505,973,823,864`, `SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 40 * N' = 829,650,119,457,144`, `C_LOOP = 140 * SQ_B0 + 45 * SQ_B1 = 150,805,091,710,912,440`.

### 4.5 Phase C4: Montgomery Exit & Online Setup (`C_EXIT = 789,149,642,069,988`, `C_SETUP = 100,000,000,000`)
One exit reduction on `O_1'`, one `EXT_PRIME_O1_TO_O2`, one `O_2'` scale by `m_s^{-1}`, and two `74/128` inverse transforms recover `A(Y) - 1` and `G(Y)`: `C_EXIT = 789,149,642,069,988`.
Online setup (`C_SETUP = 10^11` ops, `< 10^6` actual incl. `< 300,000` Stage B `PFA-768` precomputation, `> 100,000x` headroom) materializes all runtime tables online: `74` block scalars `m_s^{-1}` (`2,368` B), `Rader-257` kernel (`16,448` B), `O_2` `uz_k` / `u^{-1} zeta^{-k}` tables (`8,256` B exact = `258` words, allocated as a `16,384` B power-of-two buffer), and `32` primitive roots `W_{2^1}..W_{2^32}` (`1,024` B). Zero giant twiddle table is stored in RAM: every `k`-layer DIF `ob32`/`ob64`/`ob128` pass (`k <= 7`) builds its `2^k - 1` block twiddles from `k` running scalars `tw[l]`, `st[l]`, and `wk_s[l]`. The per-block twiddle-build op count is `(2^k - 1) + 4 * k <= 2 * (2^k - 1) + 15 = OB_CONST[k]` for every `k = 1..7` (charging `7` `tw` steps + `120` twiddle muls + `28` `tw/st/wk_s` load/store ops = `155 <= 269 = OB_CONST[7]` at `k = 7`, `+114` ops/block headroom; note `OB_CONST[k]` is an op charge, separate from the register counts in Section 2: `150 <= 256` regs during `k = 7` twiddle build and `128 + 127 + 1 = 256 <= 256` regs during slice butterflies, verified bit-exact at `N = 1024` (`k = 6`) and `N = 2048` (`k = 7`) in Appendix A).
Total Stage C: `ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP = 173,826,479,668,915,642`.

---

## 5. Stage D: Pure 1D Moller Internal 3-Row / Outer 4-Row `(X^M-1, X^M+1, X^M-i, X^M+i)` Half-GCD (`ROW_D = 73,603,752,550,166,340`)

### 5.1 Moller Pure-Matrix HGCD (`moller3` + Exact 3-Coeff CRT3 Unwrap + `2row_top`), Outer 4-Row CRT, Streaming `26*BM` Arena, and Batch-Group Audit
Using `i = W_4 in F_p`, every `M_j` (`M_j = 2^{j-2}` for `j = 8..32`, `M_33 = 2^31`, `M_j = 257 * 2^{j-10}` for `j = 34..39`) satisfies `4 M_j | (P^2 - 1)` with Frobenius-closed `1.0x` real storage (`j = 33` Rows 2 and 3 use verified `W_{2^33}` split roots `C33` and `C33_neg`, charged `Fraction(7)` in `c_row`). **Moller pure-matrix HGCD (`_hgcd3_moller`, closing Wave-11 `d >= 2` `Mr` doubling + 3-coeff unwrap + `divmod/Q*R1` metering):** internal recursion returns the 2x2 matrix `R` only (eliminating `Apply 2` completely) and passes **`Mr = M_of[j]` directly at every depth `d >= 0`** (eliminating the `bit_length()` heuristic that silently doubled `Mr -> 2 * M_of[j]` at `d >= 2`; asserted `Mr <= M_of[j]` at all depths `d = 0..4` and verified across `j = 8..39`). Inside `nd[j]`, Apply 1 computes `R1 * (a, b)` via a `4M -> M` 3-row fold (`_fold3_4m_op`, `30*M` for `(a, b)`, explicitly handling **`len(a) == 4*M_nom + 1`** at `d >= 2` `R2` by folding `a[4*M_nom]` into `r0[0], r1[0], r2[0]` since `X^{4M} == 1` mod `X^M - 1`, `X^M + 1`, and `X^M - i`, bit-exact verified in Appendix A) modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i*X^{2M} - X^M + i`. At `d >= 2` under billed `M_of[j]`, normal `deg(q) = 1` Euclid reaches `deg(r0_ex) <= 3*M + 1` and `deg(r1_ex) <= 3*M` (and `deg(R1_q) <= M_nom`, handled cleanly in `moller3` `t2` mod `X^M +- 1`), so Appendix A performs and `_OpC`-meters the **exact 3-coeff `O(1)` CRT3 unwrap** (`r0: X^{3M}, X^{3M+1}` and `r1: X^{3M}` via `p_{3M+t} = i * (y[t] - p_t)` from constant- and linear-term products `p0_0, p0_1, p1_0`: **`59` ops/node** incl. every `ld/st/mul/add/sub`, `62` ops incl. `3` branch ctrls -- strictly cheaper than R10's `8*M` dot product, keeping `T1_LIN_R = 116` and `T1_LIN_H = 160` untouched with `0` score hit; verified bit-exact at `d = 0, 1, 2, 3` for `j = 8, 9, 10` with `n_in in {2*k, k, 2^j - 1, 2^j, 4*M_j}`, hitting all 3 nonzero unwrap paths `c0_top0, c0_top1, c1_top0`, `len(a) == 4*M_nom + 1`, and `deg(R1_q) == M_nom`). In Check #4e, **`deg-1 divmod(3M+1, 3M)` + coeff-domain `Q * R1`** (Branch A) are explicitly `_OpC`-metered (incl. `_pow_ops(P - 2) = 330` inv ops, full `ld/st/mul/add/sub/ctrl`, verified bit-exact at `M = 32, 64, 128, 256`: `1,630 / 2,910 / 5,470 / 10,590 <= 64*M`, i.e., `40*M + 350 <= 64*M` at all `M >= 15`, and `<= 63.751*M_39` at `j = 39`), **and (`B-1`, Branch B) the unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]`** (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`, rows `0, 1`, zero extra arena memory) is explicitly implemented, verified bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-metered across every active `r = 12` regime (`2D_fp` is N/A because `J_MAX = 39 < 49`): **1D Real** (`j = 8..32`: `26*M + 5`), **1D Herm `4m`** (`j = 33..39`, calling real `_fp2_m4`: `36*M + 8`), and **1D Herm `3m`** (`j = 33..39`, calling real Karatsuba `_fp2_m3` with `4 mul + 5 add = 9` ops: `40*M + 8`). Combined with `midQ_only = 21*M + 390` (`inv_mod = 381`), Appendix A proves `midQ_only + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..39` (`47*M+395 <= 68*M` for `1D Real`; `57*M+398 <= lump[j] + 24*M - 1` for `1D Herm 4m`; `61*M+398 <= lump[j] + 8*M - 1` for `1D Herm 3m`, incl. `j = 38` asymmetric `kr0=False, kr1=True` and `j = 39` both-dropped `kr0=False, kr1=False`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= lump[j]` alone (`>= 63.751*M`), with exact measured table `{32: (1062, 462, 837, 1160, 1288), 64: (1734, 910, 1669, 2312, 2568), 86: (2196, 1218, 2241, 3104, 3448), 128: (3078, 1806, 3333, 4616, 5128), 256: (5766, 3598, 6661, 9224, 10248), 512: (11142, 7182, 13317, 18440, 20488)}`. Appendix A also derives the base-case receipt `_b7_wc = sum((4 + 381 + 1 + 4 + 7*(128 - st)) + 2*(st + 2)*7 for st in range(64)) = 98,208 <= 196,608 = node_D[7]` (`MAJOR-A`). All 12 linear budgets remain `_OpC`-metered (`T1_LIN_R = 116`, `T1_LIN_H = 160`, `T2_LIN_R = 84`, `T2_LIN_H = 144`, `OUT_LIN_R = 120`, `OUT_LIN_H = 162`). The `3` extra words (`+96` B/level) for `r0[3M], r0[3M+1], r1[3M]` are explicitly included in `j{j}_r` (`6*BM + 96` B) in `sim_D` / `sim_D_sb`, and `1D M1r2_t = 4*BM` is explicitly pushed/popped on `hi` across all `j = 8..39` (`m-1`: `t1_live <= 25*BM <= 30*BM`; `SUB_PK_M1R2 = 38,654,695,200` B `+ 2 GiB = 40,802,178,848` B `<< SLAB_D`; `SLAB_PEAK_J27 + 96*20 = 44,023,388,032` B `<< SLAB_D`), leaving `d_peak = OUT_PK_W0` unchanged. **Outer 4-row CRT + `2row_top` (`H-NORMAL` crossing-quotient caveat, `Schwelleschluepfer`, and `Schlupfzahli`):** because `_hgcd3_moller` returns `Ro` only, every outer window first computes `Ro * (a[L_lo:], b[L_lo:])` modulo `X^{2M} - 1` (`2row_top`, reusing `out_M_ntt` rows `0, 1` when cached, charged `4*(cM + cMt) + OUT_2ROW_TOP_{R,H} * M` with `_OpC`-metered `OUT_2ROW_TOP_R = 76`, `OUT_2ROW_TOP_H = 104`, and `RO_FOLD_2R = 36` when un-cached at `w = 0`). The bound `deg(r0t) <= 2*M - 1 < 2*M` holds **under `H-NORMAL`** (specifically, that the crossing quotient `q_cross` taking `deg(r1)` across `da - kt` has `deg(q_cross) <= 1`); because the HGCD loop terminates before computing `q_cross`, an abnormal `deg(q_cross) >= 2` is handled under `delta_norm = 0.001` (demonstrated by a constructed `M = 64` counterexample in Appendix A) with zero overrun of the data-independent `N_MAX` or `FOOTPRINT` ledgers. Walking all `53` outer windows (`Schlupfzahli` exposure walk in Appendix A) confirms `39 / 53` (`73.6%`) sit with `<= 1` coefficient of headroom (`0` windows aliasing). After `2row_top`, outer chunks `ci = n_ch - 1 .. 0` run **top-down** (zero overwrite conflict verified bit-exact in Appendix A) using explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`cap = 4*M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4*M` on all `53` windows / `80` chunks, `min_outer_hr = 5`; bit-exact verified for real `M = 32` and Hermitian `M = 258`), charging `4*(cM + 3*cMt) + RO_FOLD_4R * M` (`RO_FOLD_4R = 72`) and `OUT_LIN_4R_R = 152` / `OUT_LIN_4R_H = 212`. **Streaming `M` arena at `j = 39`:** un-streamed 4-row caching on static `2*B_N1` (`254,979,323,461,632` B = `104.0541%`) and `lo`-pin (`290,301,134,503,936` B = `118.4685%`) both OOM `POOL_CAP`. Window `w = 0` (`n_ch = 5`) therefore runs in a **streaming `26*BM_39` arena** (`out_M_coeff = 8*BM_39` on `hi` + `out_in = 4*BM_39`, `out_acc = 8*BM_39`, `out_row = 4*BM_39`, `out_ch_row = 2*BM_39`; `OUT_PK_W0 = 237,318,417,940,480` B = **`96.8468%`** of `POOL_CAP`, `7,726,646,165,504` B headroom), charging full un-shared `4*(cM + cMt) + RO_FOLD_2R*M` for `2row_top` plus full `4*(cM + 3*cMt) + RO_FOLD_4R*M` re-transform on all `5` chunks of `w = 0` (`0` rows cached). Windows `w = 1..4` (`n_ch = 4, 3, 2, 1`, `deg_w <= deg_{w-1} - k_39 + 1` under `H-NORMAL`) compact `(a, b)` to `32*(deg_w + 2)` each on `lo` (billing `4*deg` ops), fitting `out_M_ntt = 16*BM_39` on `lo` with `out_M_coeff = 8*BM_39` on `hi` popped after pre-tx and `out_in + out_acc + out_row = 14*BM_39` on `hi` (`w = 1` peak `236,934,917,864,512` B = **`96.6903%`**). For `j <= 37`, both `M_{1,row0}` and `M_{1,row1}` are retained across Child 2; at `j = 38`, `M_{1,row1}` is retained while `M_{1,row0}` is freed before Child 2 (`DROP_FROM_R0 = 38`, re-transforming `M_{1,row0}` in Row 2 at `4 * cM` ops); at `j = 39`, both `M_{1,row0}` and `M_{1,row1}` are freed before Child 2 (`DROP_FROM_R1 = 39`, re-transforming both at `4 * cM + 4 * cMt` ops). Full `DROP_FROM = 39` (retaining both `M_{1,row0}` and `M_{1,row1}` at `j = 38`) is **rejected** because it peaks at `246,126,322,122,752` B (`1.081` TB above `POOL_CAP`). At `j >= 38`, all re-transforms (`M2r0`, `M1r0`/`M1r1`) are performed one row at a time, streamed into `Mo` (`10*BM`), with at most one `4*BM` transform buffer live (verified in Appendix A: adding `M2r0` plus one `4*BM` buffer inside `Mo` yields `237,318,417,940,480` B = `7,726,646,165,504` B headroom strictly below `POOL_CAP = 245,045,064,105,984` B; allocating all three simultaneously would overflow by `9,934,259,355,648` B).

Per-row transform cost uses `OB_CONST[k] = 2*(2^k - 1) + 15`, `loop_ctrl(cnt)` with `+cnt` per-slice base-pointer advance, and DP minimum `honest_ob(ar2, cnt, kmax)` (with `K7_SLICE_EXTRA * cnt` = `+4` ops/slice safety margin on `k = 7`): `k <= 7, cnt = 257` for Hermitian rows `j = 34..39` (`odd = (257,)`, conservatively billed at `cnt = 257 <= min(1024, 2 * 257) = 514` parallel slices per row, streamed one slice at a time with `2^k + (2^k - 1) + 1 <= 256` field regs independent of `cnt`, choosing `(6, 6, 6, 6)` at `j = 34`, `(6, 6, 6, 7)` at `j = 35`, `(6, 6, 7, 7)` at `j = 36`, `(6, 7, 7, 7)` at `j = 37`, `(7, 7, 7, 7)` at `j = 38`, and `(5, 6, 6, 6, 6)` at `j = 39`), and `k <= 6, cnt = 2` for power-of-two rows `j = 8..33` (`k = 7` excluded at `cnt = 2` because `2 * 128 + 127 + 1 = 384 > 256`; modeled on the five simultaneous same-length batch groups enumerated and measured on the recursive Half-GCD tree in Appendix A and `experiments/exp_r12_probe.py` at `t_idx == 0`, zero cross-sibling batching):

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Sensitivity note (`cnt = 2 -> 1`, **score-critical under R12**):* Under R12's `moller3 + 2row_top`, unfused `q_hat` NTT update, 4-row CRT outer loop, `26*BM_39` streaming at `w = 0`, hardened `Rader-257 = 7,376` / `DFT_3 = 16`, and all 12 `_OpC`-metered linear budgets (using exact `_exact_mgn = (T_CLAIM - t_raw) + (M_CLAIM - m_raw) = 0.0016818`): (i) allowing resident-table `k = 7` at `cnt = 1` (`256 <= 256` regs), `ROW_D` rises from `73,603,752,550,166,340` to `77,152,112,555,516,036` (`+0.02034 b`; raw+raw `norm = 76.74448`, margined `norm = 76.74616`, **`+0.01911 b` above** rival `fc821b3b` `76.72705`); (ii) restricting `cnt = 1` to `k <= 6`, `ROW_D` rises to `80,554,020,278,126,052` (`+0.03958 b`; raw+raw `norm = 76.76372`, margined `norm = 76.76540`, **`+0.03835 b` above** rival `fc821b3b` `76.72705`). Thus `H-BATCH-2` is strictly score-critical vs `fc821b3b` (`76.72705`), while both fallbacks remain strictly below accepted `#1` `089c1b6b` (`76.85863`). Both Appendix A and the replay-bound, organizer-executable `experiments/exp_r12_probe.py` (`t_idx == 0`, recording `hgcd_min_bw = 2`, key omitted on `t_idx > 0`) instrument the real `hgcd3` recursion to enumerate / measure the per-group same-length operand widths `>= 2` on the modeled `(j, n_2)` recursion tree (`Q @ R1` also produces `2` simultaneous `nq * R1[1][j]` products); because this measures dataflow simultaneity at toy degree (`60` and `124`) rather than executed full-scale `j = 8..39` memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic. Both `ROW_D_CNT1_K7` / `t_cnt1_k7` and `ROW_D_CNT1_K6` / `t_cnt1_k6` are asserted and printed in Appendix A.

### 5.2 Exact Level-by-Level Node Costs (`j_max = 39`, `DROP_FROM_R0 = 38`, `DROP_FROM_R1 = 39`)
Every printed value below is asserted verbatim in Appendix A:
- `node_D[31] = 24,945,415,977,952`
- `node_D[32] = 52,549,693,669,344`
- `node_D[33] = 111,612,203,008,992`
- `node_D[34] = 237,823,851,633,704`
- `node_D[35] = 500,101,789,377,072`
- `node_D[36] = 1,049,950,426,957,792`
- `node_D[37] = 2,201,071,902,819,968`
- `node_D[38] = 4,652,508,288,726,376`
- `node_D[39] = 9,872,114,863,597,924`

Outer loop caps at `j_max = 39` (`k_39 = 2^38 - 2`), executing `2row_top` mod `X^{2M} - 1` followed by top-down chunks `ci = n_ch - 1 .. 0` via explicit **4-row CRT `X^M - {1, -1, i, -i}`** (`cap = 4*M`, `53` windows, `80` chunks, `min_outer_hr = 5`, `w = 0` streamed in `26*BM_39` and `w = 1..4` compacted with `4*deg` copy ops) plus `+64 * m` cleanup: `ROW_D = 73,603,752,550,166,340`.

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_E + ROW_F + ROW_G = 2,100,001,003,210`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus root extraction on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= d = deg(h) <= Z = 64`; `d == 1` returns `-h_0 / h_1` directly). LIFO worklist, `T_max = 512` trials, uniform shift `a in [0, P)` via `64` masked `255`-bit draws (failure `< 2^{-64}` per trial -> `eps_coin_E <= 512 * 2^{-64} = 2^{-55}`), `q(Y) = (Y + a)^{(P-1)/2} - 1 mod f(Y)` (`<= 10,403,840` ops), `u = gcd(f, q)` (`<= 10^6` ops). Worst-case ops: `<= 512 * 1.2e7 = 6.144e9 << 10^11 = ROW_E` (`> 16x` headroom); scratch `< 32,768` B (`<< CODE_REGS`). Each trial splits with probability `>= q_CZ = (P - 1)/(2 P)`; Appendix A verifies the exact integer binomial tail `sum_{k=0}^{62} C(512, k) (P + 1)^{512} 2^{242} < (2 P)^{512}`, proving `eps_CZ < 2^{-242}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** Compute `s_0 = y^{(2^32)^{-1} mod Q_odd} in F_p^*` (`<= 512` ops) and scan `j = 0..2^31 - 1` (`s <- s * xi_32`, check `L(c + s) == L(c - s)` billing all `111` constant-literal loads per call in `2 * (281 + 111 + 30) = 844 <= 900` ops/lift; strictly conservative since all `111` literals fit in `129 <= 256` field registers): `2^31 * 844 = 1,812,476,198,912 <= 2^31 * 900 = 1,932,735,283,200 < 2,000,000,000,000 = ROW_F`. Verified algebraically over Pallas in Appendix A.
- **Stage G (`ROW_G = 1,003,210`):** Six inverse-fifth-power exponentiations (`W^{1/5}` plus separate inverse-fifth powers for `U` and `V` for each of the `2` messages; `6 * _pow_ops(INV5) = 6 * 377 = 2,262` ops) plus `12` affine ops (`2 * 6` in `message_from_W`), two target digest checks (`2 * 468 = 936` ops), and `1,000,000` offline literal derivation charge.

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap, live `d0 - d1 > 1` guards, and `H-NORMAL` crossing-quotient caveat (`Schwelleschluepfer` / `Schlupfzahli`):** Every Stage D step inside `_hgcd3_moller` returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` and enforces `deg(q) <= 1` and `d0 - d1 <= 1` across all four guard classes (base-loop & base-exit, recursive depth-1 pre-CRT3 after `R1` and `R2`, post-unwrap early-return/main & inline `midQ`, and post-midQ early-return/main), plus Stage E checks `deg(h) <= 64` and `trials <= 512`; all guards have dedicated non-vacuous direct unit tests in Appendix A (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`). **Caveat on `2row_top`:** the outer `2row_top` degree bound `deg(r0t) <= 2*M - 1` depends on `H-NORMAL` holding for the *crossing quotient* `q_cross` that reduces `deg(r1)` across the stopping threshold `da - kt`. An abnormal `deg(q_cross) >= 2` is charged inside `delta_norm = 0.001` (constructed `M = 64` counterexample in Appendix A; `Schlupfzahli` walk shows `39 / 53 = 73.6%` of outer windows sit with `<= 1` coeff headroom and `0` aliasing) and cannot cause any overrun of `N_MAX` or `FOOTPRINT`, both of which are strictly data-independent.

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r12-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t) = (f_D(c + sqrt(t)) - f_D(c - sqrt(t))) / (2 sqrt(t))` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below exact `q_exact = 1 - e^{-1/2} - 2^{-350} = 0.393469340287...`).
- **Mathematical rationale & scope:** For a uniform random monic polynomial of degree `m >= 10` over `F_p`, roots in `F_p` follow `Poisson(1)` and independently each root is QR with probability `(p - 1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39347` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 12` polynomial on bypass lane 0 with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) embeds a deterministic Pallas `F_p` calibration (`_run_cal`, `t_idx < 64`, observations `deg16_qr_hit` and `deg16_qr_count`; keys omitted for `t_idx >= 64` per numeric schema with zero `null` inside `observations`) evaluating `64` organizer-seeded random monic degree-`16` Pallas polynomials via `deg gcd(f, X^{(P-1)/2} - 1)`. For `64` trials, theoretical Poisson(1/2) standard errors are `SE(mean) = sqrt(0.5/64) = 0.0884` and `SE(hit_rate) = sqrt(q_exact*(1-q_exact)/64) = 0.0611` (wider than the `0.0057` mean-rate margin above `0.4943`; exact counts vary with organizer-supplied seeds). On our local synthetic test seed (`hashsmash-organizer-r12-audit/{0..63}`): **`26/64 = 0.4062` hits**, **`mean_qr = 0.5156`** (histogram `{0: 38, 1: 19, 2: 7}`, `SE_sample = 0.0862`, `+0.18 sigma` above `0.50`). The probe's 8-bit XOR-mask collision scan is strictly a line-program parity sanity check, separate from the degree-16 calibration.
- **Extrapolation, sensitivity, and limitations:** Unproved for degree `5^{18}`; `H-ONE` rests on the `Poisson(1/2)` law `1 - e^{-1/2} = 0.39347` rather than small-sample calibration. Sensitivity: `1 - e^{-lambda} < 0.39` once `lambda < 0.4943` (`1.14%` deficit); restoring `p_succ >= 0.39` if false requires `K = 2` centres (`+1.0` bit time, `0` memory change).

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-214} << 0.001`.
- **Empirical evidence:** Replay-bound, organizer-executable `experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) embeds a deterministic Pallas `F_p` calibration (`_run_cal`, `t_idx < 32`, observations `deg64_abn_steps` and `deg64_euclid_steps`; keys omitted for `t_idx >= 32` per numeric schema with zero `null` inside `observations`) running `32` organizer-seeded random monic degree-`(64, 63)` Euclidean pairs (`64` division steps per pair to the degree-`0` divisor inclusive = `2,048` quotients). On our local synthetic test seed (`hashsmash-organizer-r12-audit/{0..31}`; exact counts vary with organizer-supplied seeds): **`0 / 2,048` abnormal quotients (`0.00%`)**. The probe's 8-bit XOR-mask scan is strictly a line-program parity sanity check, separate from the degree-64 normality calibration.
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^{18}`; if `delta_norm > 0.003`, fallback budget `< +0.02` bits.

Unconditional error bounds (verified in Appendix A):
- Root-collapsing immunity: `Y^{Q_odd} - 1` is square-free over `F_p`, so colliding `2^31`-th powers remain simple roots of `h(Y)` and Stage F's full `2^31` scan recovers `s_j != 0`.
- **Unconditional `E_inv` nonvanishing (not a heuristic):** Expanding `(c + s)^D - (c - s)^D` with odd `D = 5^{18}` (`gcd(D, P) = 1`, `f_D != 0 mod P`) and dividing by `2s` yields exact leading `c`-term `D f_D c^{2m}` (independent of `t = s^2`). By induction over `31` Graeffe steps `g^{(k+1)}(x^2) = (-1)^m g^{(k)}(x) g^{(k)}(-x)`, for **every** fixed `y in O_1`, `g_c^{(31)}(y)` viewed as a polynomial in `c` has exact nonzero leading term `(-1)^{31 m} (D f_D)^{2^{31}} c^{2^{32} m} != 0 mod P` (independent of `y`; for monicized `g_c`, `f_D` cancels leaving `(-1)^{31 m} D^{2^{31}} c^{2^{32} m} != 0`). Thus Schwartz-Zippel applies unconditionally: `delta_inv <= (N' * 2^32 * m + 2 * m) / P < 2^{-140}` (exact integer assertion; raw `2^{-140.4}`).
- `eps_coin_A = (1 - P / 2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-242}`.
- Combining strictly from the stated `H-ONE` lower bound `q >= 0.3930` (NOT the tighter unstated Poisson value `q_exact = 1 - e^{-1/2} - 2^{-350} = 0.393469340287...`): `p_succ >= 0.3930 - 0.001 - 2^{-55} - 2^{-64} - 2^{-140} - 2^{-242} = 0.391999999999999972... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 245,113,785,679,872` B)
A `73,738`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * 32 * N' = 245,045,064,105,984` B (`245.05` TB, attained at Stage C3 4-buffer peak).
- Stage C1 Graeffe peak: `2 * 32 * N_full = 211,930,866,253,824` B (`211.93` TB, `33.11` TB below `POOL_CAP`).
- Stage C2 Newton peak (`N_NEWTON_BUF = 257 * 2^30`): `144,807,593,861,792` B (`144.81` TB, `100.24` TB below `POOL_CAP`).
- Stage D pool peak (`j = 28..39`, `DROP_FROM_R0 = 38`, `DROP_FROM_R1 = 39`, `j{j}_r = 6*BM + 96` B incl. `3`-word CRT3 unwrap overflow, `1D M1r2_t = 4*BM` on `hi` across all `j <= 39`, + 4-row CRT outer loop): **`237,318,417,940,480` B (`96.8468%` of `POOL_CAP`, `7,726,646,165,504` B headroom)**, attained both by the explicit `w = 0` streaming `26*BM_39` arena (`out_M_coeff = 8*BM_39` + `out_in 4*BM + out_acc 8*BM + out_row 4*BM + out_ch_row 2*BM`; note `TwoEndedArena` enforces aggregate `lo_b + hi_b <= POOL_CAP` and LIFO pop discipline -- placing `out_M_coeff` on `hi` is an architectural convention while the binding requirement is the `26*BM_39` live-buffer count) and the `j >= 38` single-buffer streamed re-transform walk `ar_sb`. Un-streamed `w = 0` (`2*B_N1 + 30*BM_39 = 254,979,323,461,632` B = `104.0541%`) and `lo`-pinned `38*BM_39` (`290,301,134,503,936` B = `118.4685%`) both OOM `POOL_CAP` and are asserted to exceed `POOL_CAP`. Compacted `w = 1..4` peaks at `236,934,917,864,512` B (`96.6903%`), and `j = 38` un-streamed peaks at `188,750,927,757,312` B (`77.0270%`). Terminates with `lo_bytes == 0, hi_bytes == 0`.
- `SLAB_D = 2^36 = 68,719,476,736` B strictly bounds both `SLAB_PEAK_J27 + 96*20 = 44,023,388,032` B (`64.06%` of `SLAB_D`, additive upper bound across `j = 8..27` plus `2` GiB scratch/table reservation) and the LIFO-exact `1D M1r2_t` subtree peak `SUB_PK_M1R2 + 2 GiB = 40,802,178,848` B (`59.38%` of `SLAB_D`; `SUB_PK_M1R2 = 38,654,695,200` B, verified by `run_sub_arena(18) == _sub_pk_ind(18)`). Inside the `2` GiB (`2,147,483,648` B) reservation, itemized `tbl_bytes` totals `170,368` B (`< 0.01%` of `2` GiB): Stage B `PFA-768` buffers (`119,936` B), `Rader-257` kernel (`16,448` B), `j = 34..39` odd `Z257` table (`257` `F_{p^2}` = `16,448` B; `j = 48` and factor `43` are N/A since `J_MAX = 39 < 48`), `O_2` `uz_k` / inverse tables (`8,256` B exact = `258` words, allocated as a `16,384` B power-of-two buffer), `32` primitive roots (`1,024` B), and `j = 33` split roots `C33, C33_neg, I4, -I4` (`128` B).
- `CODE_REGS = 2^21 = 2,097,152` B covers code (straight-line estimate `990,400` B shared / `1,449,408` B `2x`-inlined `Rader-257`, both explicitly including straight-line Fermat `P - 2` = `330` words = `10,560` B; `TOP7_prime` and Stage B `PFA-768` interpolation stay loop-rolled rather than straight-line; note `FOOTPRINT` slack to `47.80144` is `1.69e11` B, five orders of magnitude above `CODE_REGS`), `387`-word register file (`12,384` B), `74` block scalars (`2,368` B), `111` `L(W)` field literals (`3,552` B), and `5` `ITFT` scaling constants (`160` B; `18,464` B total `<< 2,097,152` B).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r12_probe.py`)

`experiments/exp_r12_probe.py` (`r12-symmetric-pair-lowbyte-probe`) is a standalone deterministic Python 3.12 probe that:
1. Pins its embedded `(RC[0..15, 60..63], MDS)` constants slice to `R12_SLICE_SHA256 = c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a` (cross-verified in Appendix A against `verifier/poseidon.py:parameters()` from `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`), so mutating any shared constant fails immediately.
2. Takes `256` organizer-seeded centres `c` on the `r = 12` BBLP bypass line, cross-checks the `281`-arith scaled sparse line program `L(W)` against the full `20`-round reference Orchard permutation on all `256/256` trials, and scans up to `128` symmetric pairs `(c + s_k, c - s_k)` per centre for 8-bit low-byte digest agreement (random-pair expectation `1 - (255/256)^128 = 39.41%`; `102/256 = 39.84%` on our local synthetic test seed `hashsmash-organizer-r12-audit/{0..255}` -- exact counts vary with organizer-supplied seeds, and all `102/102` local hits were verified under `verifier/poseidon.py:digest(..., 12)`). Note: the random 8-bit expectation `39.41%` is numerically close to `H-ONE`'s Poisson `39.347%` purely by coincidence; this finite XOR-mask scan verifies line-program parity only, separate from the degree-16/64 Pallas calibrations below.
Note (standalone Appendix A harness): when executing the extracted Appendix A script outside the full repository against a trimmed `verifier/` shim lacking `.certificates`/`.intake`/`.score`, install an empty `verifier` package stub whose `__path__` points at `verifier/` so `verifier.poseidon` imports unmodified.
3. Runs replay-bound small-degree Pallas `F_p` calibrations (`_run_cal` and `_run_hgcd_cal`, up to `8` numeric observations `<= 16`, out-of-scope keys omitted with zero `null` inside `observations`, runtime `~5.5s <= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`): `t_idx < 64` random monic degree-`16` QR-root counts (`deg16_qr_hit`, `deg16_qr_count`; on our local synthetic test seed, varies with organizer-supplied seeds: `26/64 = 0.4062`, `mean_qr = 0.5156`, `{0: 38, 1: 19, 2: 7}`, `SE_mean = 0.0884`, `SE_hit = 0.0611`, `SE_sample = 0.0862`), `t_idx < 32` random monic degree-`(64, 63)` Euclidean pairs (`deg64_abn_steps`, `deg64_euclid_steps`; on our local synthetic test seed, varies with organizer-supplied seeds: `0 / 2,048` abnormal steps), and `t_idx == 0` instrumented recursive 3-row `hgcd3` batch-width measurement on toy `deg-60` and `deg-124` trees (`hgcd_min_bw = 2`, key omitted on `t_idx > 0`; verifies exact `gcd` recovery, `>= 2` distinct `(n_in, Mr)` tree shapes, and all `5` Stage D batch groups `>= 2`, measuring toy-degree dataflow simultaneity only while full-scale `j = 8..39` Stage D scheduling and memory co-residency remain unexecuted).

---

## 8. Reconciled Operation-Count Summary Table

### 8.1 Exact Stage Subtotals (Zero Duplicate Rows; Sum Equals `N_MAX` Verbatim)

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | `B_EVAL (incl. 111 L(W) loads/call) + B_INTERP (B_NTT_PW=84, cnt=2/1) + B_FWD_O1 (MID25 k=7, Rader-257=7,376, DFT3=16)` | `2,455,454,366,424,320` | `0.983%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP (MID25 k=7, TOP7 +7 const loads, Rader-257=7,376, DFT3=16)` | `173,826,479,668,915,642` | `69.562%` |
| `ROW_D` | `moller3` + `2row_top` + Outer `4`-row CRT Half-GCD (`j_max = 39`, `DROP_FROM_R0 = 38`, `DROP_FROM_R1 = 39`, `w = 0` streamed `26*BM`, `RO_FOLD_4R = 72`, `OUT_LIN_4R = 152/212`) | `73,603,752,550,166,340` | `29.455%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-242`, `eps_coin_E <= 2^-55`) | `100,000,000,000` | `< 0.001%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 844 <= 900` ops, incl. `111` `L(W)` loads/call) | `2,000,000,000,000` | `0.001%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine ops, two `C(12)=468` checks, `10^6` offline charge (`PREP_UB = 105,595`) | `1,003,210` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`249,887,786,586,509,512`** | **`100.000%`** |

Note: online setup `C_SETUP = 100,000,000,000` ops is strictly included inside `ROW_C` above (not listed twice).

---

## Appendix A: Standalone Verification Script (Bit-Exact Kernels, `O_2` Split, `TwoEndedArena`, and Ledger)

The following archival Python 3.12 script verifies every algebraic identity, kernel op bound (including exact `111` constant-literal loads in `eval_L_r12`, `F_p`-mul unit `_prep_z257`, `_OpC`-metered `Rader-257` / `DFT_3` with `_meter_slice_loop(128) = 181`, all 12 linear budgets, bit-exact `_fold3_4m_op` incl. `len(p) == 4*M + 1`, exact 3-coeff `O(1)` CRT3 unwrap (`59` ops/node), `_OpC`-metered Branch A `deg-1 divmod(3M+1, 3M) + Q*R1` (`<= 64*M`), **Branch B (`B-1`) bit-exact unfused in-place NTT-domain `q_hat` update across `1D Real` (`26*M+5`) and `1D Herm 4m/3m` (`36*M+8` / `40*M+8`, real Karatsuba `_fp2_m3`) for all `j = 8..39`**, **`MAJOR-A` derived `_b7_wc = 98,208 <= 196,608 = node_D[7]` + straight-line Fermat `P - 2` (`330`w = `10,560` B) in `CODE_REGS`**, **`M-1` `j = 48` N/A & itemized `SLAB_D` `tbl_bytes` (`170,368` B)**, bit-exact `_hgcd3_moller` returning `(Rm, d0, d1)` / `("ABORT", -1, -1)` with `Mr = M_of[j]` passed directly across depths `d = 0, 1, 2, 3` (`j = 8, 9, 10`, `n_in in {2*k, k, 2^j - 1, 2^j, 4*M_j}`, hitting all 3 nonzero unwrap paths, `len_a_4M1`, and `deg_R1q_M`) + **all 4 live `d0 - d1 > 1` `ABORT` guard classes with non-vacuous direct unit tests**, `Schwelleschluepfer` crossing-quotient counterexample + **`Schlupfzahli` `39/53` (`73.6%`, `0` aliasing) walk**, `2row_top`, top-down chunk overwrite safety, 4-row CRT outer loop for real `M = 32` and Hermitian `M = 258`, `j = 33` `C33/C33_neg`, and **`H-BATCH-2` `c_row` `cnt` check**), `73,738`-event `TwoEndedArena` walk (incl. `j{j}_r = 6*BM + 96` B, **`m-1` `1D M1r2_t = 4*BM` on `hi` for `j = 8..39`**, `SUB_PK_M1R2`, `w = 0` streaming `26*BM_39`, and un-streamed `104.0541%` OOM assertion), instrumented recursive Half-GCD batch-width measurements, `node_D` subtotal, unconditional `claim.json` sync, and exact `Fraction` / `Decimal` inequality cited above:

```python
from decimal import Decimal, getcontext
from fractions import Fraction
import functools
import hashlib
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from verifier.poseidon import P, parameters, digest

CONSTS, MDS = parameters()
R12_SLICE_SHA256 = "c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a"
_slice_bytes = json.dumps(
    {
        "mds": [[hex(x) for x in row] for row in MDS],
        "rc_r12": [[hex(x) for x in row] for row in (CONSTS[:16] + CONSTS[60:64])],
    },
    separators=(",", ":"),
    sort_keys=True,
).encode("ascii")
assert hashlib.sha256(_slice_bytes).hexdigest() == R12_SLICE_SHA256
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == (
        "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"
    )
INV5 = pow(5, -1, P - 1)
R = 12
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
BETA = 5

assert C_NORM == 468 and D_DEG == 3_814_697_265_625 and M_DEG == 1_907_348_632_812
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert (P - 1) % (1 << 32) == 0 and (P - 1) % (1 << 33) != 0
assert (P - 1) % 3 == 0 and (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46


def inv_mod(a):
    return pow(a % P, P - 2, P)


def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if w != 1 and pow(w, n, P) == 1 and (n % 2 == 1 or pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError(n)


def sqrt_fp(a):
    a %= P
    assert pow(a, (P - 1) // 2, P) == 1
    c = pow(BETA, Q_ODD, P)
    m, t, r = 32, pow(a, Q_ODD, P), pow(a, (Q_ODD + 1) // 2, P)
    while t != 1:
        i, tt = 1, (t * t) % P
        while tt != 1:
            tt = (tt * tt) % P
            i += 1
        b = pow(c, 1 << (m - i - 1), P)
        m, c = i, (b * b) % P
        t, r = (t * c) % P, (r * b) % P
    assert (r * r) % P == a
    return r


def fp2_mul(a, b):
    return ((a[0] * b[0] + BETA * a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)


def fp2_pow(a, e):
    r, b = (1, 0), a
    while e:
        if e & 1:
            r = fp2_mul(r, b)
        b = fp2_mul(b, b)
        e >>= 1
    return r


# --- 1. 281-op Scaled Sparse Line Program L(W) (200/200 bit-exact + nonzero a_D) ---
def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]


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

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0


def message_from_W(W):
    tau = pow(W % P, INV5, P)
    nk = (pow((U0 + du * tau) % P, INV5, P) - c0[0]) % P
    rho = (pow((V0 + dv * tau) % P, INV5, P) - c0[1]) % P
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
    Mh = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    Mhi = inv_2x2(Mh)
    w0 = (M_curr[0][1] * Mhi[0][0] + M_curr[0][2] * Mhi[1][0]) % P
    w1 = (M_curr[0][1] * Mhi[0][1] + M_curr[0][2] * Mhi[1][1]) % P
    sparse_rounds[k] = (M_curr[0][0], w0, w1, M_curr[1][0], M_curr[2][0])
    M_curr = mat_mul([[1, 0, 0], [0, Mh[0][0], Mh[0][1]], [0, Mh[1][0], Mh[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R):
    s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    sk, sn, sk5 = s0_list[k], s0_list[k + 1], pow(s0_list[k], 5, P)
    scaled_partial.append((
        (rc_partial_0[k] * inv_mod(sk)) % P,
        (w0 * s1 * inv_mod(sn)) % P,
        (w1 * s2 * inv_mod(sn)) % P,
        (v0 * sk5 * inv_mod(s1)) % P,
        (v1 * sk5 * inv_mod(s2)) % P,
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
    return (
        [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)],
        [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)],
        [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)],
    )


M_2_p, rc_3_p, M_entry_p = pull_row_scales(M_2_sc, CONSTS[3], M_entry_sc)
M_60_p, rc_61_p, M_61_s = pull_row_scales(M_60_sc, CONSTS[61], MDS)
M_61_p, rc_62_p, M_62_s = pull_row_scales(M_61_s, CONSTS[62], MDS)
M_62_p, rc_63_p, M_63_s = pull_row_scales(M_62_s, CONSTS[63], MDS)
OUT_SCALE = M_63_s[0][0]
r63_w1 = (M_63_s[0][1] * inv_mod(OUT_SCALE)) % P
r63_w2 = (M_63_s[0][2] * inv_mod(OUT_SCALE)) % P


def eval_L_r12(W):
    adds = muls = lds = 0
    def p5(x):
        nonlocal muls
        x2 = (x * x) % P; x4 = (x2 * x2) % P; muls += 3
        return (x4 * x) % P
    def col1(M, v):
        nonlocal adds, muls, lds
        assert M[0][0] == 1 and M[1][0] == 1 and M[2][0] == 1
        lds += 6; muls += 6; adds += 6
        return [(v[0] + M[i][1] * v[1] + M[i][2] * v[2]) % P for i in range(3)]
    lds += 3
    s = col1(M_2_p, [p5((W + r2_shift[j]) % P) for j in range(3)]); adds += 3
    lds += 3
    s = [p5((s[j] + rc_3_p[j]) % P) for j in range(3)]; adds += 3
    lds += 9
    s = [(M_entry_p[i][0] * s[0] + M_entry_p[i][1] * s[1] + M_entry_p[i][2] * s[2]) % P for i in range(3)]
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
    return (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P, adds + 2, muls + 2, lds


rng = random.Random(12002026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r12(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (110, 171, 111)
L_CONST_LOADS = n_ld

# --- 2. DFT_3, Rader-257, and O_2 Even/Odd Split ---
W3 = prim_fp(3)
W3_INV = inv_mod(W3)
INV2 = (P + 1) // 2
S3 = ((W3 - W3_INV) * INV2) % P


def dft3_check(x0, x1, x2):
    t1 = (x1 + x2) % P
    t2 = (x1 - x2) % P
    y0 = (x0 + t1) % P
    u = (x0 - INV2 * t1) % P
    v = (S3 * t2) % P
    return (y0, (u + v) % P, (u - v) % P), 7


for _ in range(8):
    tv = [rng.randrange(P) for _ in range(3)]
    got, op3 = dft3_check(*tv)
    ref = tuple(sum(tv[n] * pow(W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert got == ref and op3 == 7

# Hardened m-1 _OpC metering: _meter_slice_loop(128)=181, ODD_C = {3: 5.7, 257: 28.7}
# Real Rader-257 charges 2pass (+256) and W256/W256I (+254) per slice; W128 (63 regs) stays resident across 2^a slices (128+63+2=193<=256 regs)
def _meter_slice_loop(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt

assert _meter_slice_loop(128) == 181

class _OpC:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
        self.lc_set = set()
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def lc(self, name):
        self.lc_set.add(name); self.ld += 1
    def tot(self):
        return self.add + self.mul + self.ld + self.st + self.ctrl

ODD_C = {3: Fraction(57, 10), 257: Fraction(287, 10)}
# Metered DFT_3 (INV2, S3 resident in field regs across loop: 3+2+3=8<=256; 3 ld + 6 add + 2 mul + 3 st + 2 ctrl = 16 <= 3*5.7 = 17.1)
_d3_rng = random.Random(3003)
for _ in range(8):
    _tv3 = [_d3_rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3
    _t1 = _d3op.a(_tv3[1], _tv3[2]); _t2 = _d3op.s(_tv3[1], _tv3[2])
    _u3 = _d3op.s(_tv3[0], _d3op.m(INV2, _t1)); _v3 = _d3op.m(S3, _t2)
    _y3 = (_d3op.a(_tv3[0], _t1), _d3op.a(_u3, _v3), _d3op.s(_u3, _v3))
    _d3op.st += 3; _d3op.ctrl += 2
    assert _y3 == tuple(sum(_tv3[n] * pow(W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert (_d3op.add, _d3op.mul, _d3op.ld, _d3op.st, _d3op.ctrl) == (6, 2, 3, 3, 2)
    assert _d3op.tot() == 16 and Fraction(16, 3) < ODD_C[3]
DFT3_VEC = 16

for a0 in range(1, 50):
    Z257 = fp2_pow((a0, 1), (P * P - 1) // 257)
    if Z257 != (1, 0) and fp2_pow(Z257, 257) == (1, 0):
        break
assert fp2_pow(Z257, P) == (Z257[0], (-Z257[1]) % P)

W256_R = prim_fp(256)
W128_R = (W256_R * W256_R) % P
INV128_R = inv_mod(128)
W128_RP = [pow(W128_R, j, P) for j in range(64)]
W256_RP = [pow(W256_R, j, P) for j in range(128)]
W256I_RP = [pow(inv_mod(W256_R), j, P) for j in range(128)]

def _dif128_m(row, op):
    x = list(row); size = 128; step = 1
    while size >= 2:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                x[k + j] = op.a(u, v); d = op.s(u, v)
                x[k + j + half] = d if j == 0 else op.m(d, W128_RP[j * step])
        size = half; step <<= 1
    return x

def _dit128_m(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0:
                    x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else:
                    t = op.m(v, W128_RP[64 - j * step])
                    x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x

g_r = 3
gpows = [pow(g_r, j, 257) for j in range(256)]
ginv = [pow(g_r, (-j) % 256, 257) for j in range(256)]
cos_t = [fp2_pow(Z257, gpows[j])[0] for j in range(128)]
sin_t = [fp2_pow(Z257, gpows[j])[1] for j in range(128)]
_dm257 = _OpC()
cos_hat = [(v * INV128_R) % P for v in _dif128_m(cos_t, _dm257)]
sin_hat = [(v * INV128_R) % P for v in _dif128_m([(sin_t[j] * W256_RP[j]) % P for j in range(128)], _dm257)]
inv257 = inv_mod(257); two_i257 = (2 * inv257) % P; two_b_i257 = (2 * BETA * inv257) % P
cos_inv_t = [(cos_t[(-r) % 128] * two_i257) % P for r in range(128)]
sin_inv_t = [(sin_t[0] * two_b_i257) % P] + [((-sin_t[128 - r]) * two_b_i257) % P for r in range(1, 128)]
cos_inv_hat = [(v * INV128_R) % P for v in _dif128_m(cos_inv_t, _dm257)]
sin_inv_hat = [(v * INV128_R) % P for v in _dif128_m([(sin_inv_t[j] * W256_RP[j]) % P for j in range(128)], _dm257)]
assert 0 < _dm257.tot() == 4868 < 10**11

def _rader257_fwd_m(vec, charge_2pass=True, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257
    u = [op.a(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    if charge_2pass: op.ld += 256
    v = [op.s(vec[ginv[j]], vec[ginv[j + 128]]) for j in range(128)]
    su = u[0]
    for j in range(1, 128): su = op.a(su, u[j])
    A0 = op.a(vec[0], su)
    fu = _dif128_m(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128_m(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_RP[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128_m(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], sin_hat[j]))
    iv = _dit128_m(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_RP[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return A0, Re, Im, op

def _rader257_inv_m(A0, Re, Im, c_hat_in, s_hat_in, charge_2pass=True, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0, op.a(sr_sum, sr_sum)), inv257)
    A0i = op.m(A0, inv257)
    fr = _dif128_m(Re, op); pr = []
    for j in range(128): op.ld += 1; pr.append(op.m(fr[j], c_hat_in[j]))
    sr = _dit128_m(pr, op)
    if charge_2pass: op.st += 128
    vt = [Im[0]] + [op.m(Im[j], W256_RP[j]) for j in range(1, 128)]; op.ld += 127
    fi = _dif128_m(vt, op); pi = []
    for j in range(128): op.ld += 1; pi.append(op.m(fi[j], s_hat_in[j]))
    ii = _dit128_m(pi, op)
    sb = [ii[0]] + [op.m(ii[j], W256I_RP[j]) for j in range(1, 128)]; op.ld += 127
    if charge_2pass: op.ld += 128
    for j in range(128):
        ts = op.a(A0i, sr[j])
        out[ginv[j]] = op.s(ts, sb[j])
        out[ginv[j + 128]] = op.a(ts, sb[j])
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return out, op

vec257 = [rng.randrange(P) for _ in range(257)]
_A0_257, _re_257, _im_257, _r257_f2 = _rader257_fwd_m(vec257, True, False)
_rec_257, _r257_i2 = _rader257_inv_m(_A0_257, _re_257, _im_257, cos_inv_hat, sin_inv_hat, True, False)
assert _A0_257 == sum(vec257) % P and _rec_257 == vec257
for k in range(128):
    z = fp2_pow(Z257, gpows[k]); acc = (0, 0); zp = (1, 0)
    for c in vec257:
        acc = ((acc[0] + c * zp[0]) % P, (acc[1] + c * zp[1]) % P)
        zp = fp2_mul(zp, z)
    assert (_re_257[k], _im_257[k]) == acc
assert 128 + 63 + 2 == 193 <= 256  # W128 (63 regs) resident across all 2^a slices; +63 loop-entry load << M
RADER257_VEC = (257 * ODD_C[257].numerator + ODD_C[257].denominator - 1) // ODD_C[257].denominator
assert RADER257_VEC == 7376
assert _r257_f2.tot() == 7351 <= 257 * ODD_C[257] and _r257_i2.tot() == 7355 <= 257 * ODD_C[257]
assert _r257_f2.tot() + 63 == 7414 and _r257_i2.tot() + 63 == 7418

# Exact O_2 root C_O2 (5 * C_O2^2 = G0_O2, G0_O2^771 = W_{2^32}, (C_O2*u)^(2^32*771) = -1)
W32 = prim_fp(1 << 32)
G0_O2 = pow(W32, pow(771, -1, 1 << 32), P)
assert pow(G0_O2, 771, P) == W32 and pow(G0_O2, (P - 1) // 2, P) == P - 1
C_O2 = sqrt_fp((G0_O2 * inv_mod(BETA)) % P)
assert (BETA * C_O2 * C_O2) % P == G0_O2
assert fp2_pow((0, C_O2), (1 << 32) * 771) == (P - 1, 0)
# j=33 (M=2^31) Row 2 (X^{2^31}-i) & Row 3 (X^{2^31}+i) W_{2^33} real split roots
I4_32 = pow(W32, 1 << 30, P)
assert (I4_32 * I4_32) % P == P - 1
C33 = sqrt_fp((W32 * inv_mod(BETA)) % P)
C33_neg = sqrt_fp((inv_mod(W32) * inv_mod(BETA)) % P)
assert fp2_pow((0, C33), 1 << 31) == (I4_32, 0) and fp2_pow((0, C33), P) == (0, (-C33) % P)
assert fp2_pow((0, C33_neg), 1 << 31) == ((-I4_32) % P, 0) and fp2_pow((0, C33_neg), P) == (0, (-C33_neg) % P)


# Exact O_2 combine/uncombine kernel (1.0x real storage: 514 real words per 257-slice pair)
def o2_combine_slice(fe_h, fo_h, sc, z_pows):
    ops = 0
    out = [0] * 514
    out[0], out[1] = fe_h[0], (sc * fo_h[0]) % P
    ops += 2 + 1 + 2
    for k in range(1, 129):
        a, b, c, d = fe_h[2 * k - 1], fe_h[2 * k], fo_h[2 * k - 1], fo_h[2 * k]
        c_sc, d_sc = (c * sc) % P, (d * sc) % P
        zr, zi = z_pows[k]
        uzr, uzi = (BETA * zi) % P, zr
        p1, p2 = (c_sc * uzr) % P, (d_sc * uzi) % P
        p3 = ((c_sc + d_sc) * (uzr + uzi)) % P
        er, ei = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        out[2 + 4 * (k - 1)] = (a + er) % P
        out[2 + 4 * (k - 1) + 1] = (b + ei) % P
        out[2 + 4 * (k - 1) + 2] = (a - er) % P
        out[2 + 4 * (k - 1) + 3] = (b - ei) % P
        ops += 4 + 2 + 10 + 4 + 4  # 4 loads + 2 sc + 10 fp2(Karatsuba+BETA*zi+s1+s2) + 4 add/sub + 4 stores
    return out, ops


def o2_uncombine_slice(comb, sc_inv, z_inv_pows):
    inv5 = inv_mod(BETA)
    ops = 0
    fe_h, fo_h = [0] * 257, [0] * 257
    fe_h[0] = (comb[0] + comb[0]) % P
    fo_h[0] = ((comb[1] + comb[1]) * sc_inv) % P
    ops += 2 + 3 + 2
    for k in range(1, 129):
        rp, ip = comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1]
        rm, im = comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3]
        fe_h[2 * k - 1], fe_h[2 * k] = (rp + rm) % P, (ip + im) % P
        er, ei = (rp - rm) % P, (ip - im) % P
        uzir, uzii = z_inv_pows[k][1], (inv5 * z_inv_pows[k][0]) % P
        p1, p2 = (er * uzir) % P, (ei * uzii) % P
        p3 = ((er + ei) * (uzir + uzii)) % P
        tr, ti = (p1 + BETA * p2) % P, (p3 - p1 - p2) % P
        fo_h[2 * k - 1], fo_h[2 * k] = (tr * sc_inv) % P, (ti * sc_inv) % P
        ops += 4 + 4 + 10 + 2 + 4  # 4 loads + 4 add/sub + 10 fp2(Karatsuba+inv5*z+s1+s2) + 2 sc_inv + 4 stores
    return fe_h, fo_h, ops


def peval_fp2(poly, x):
    acc = (0, 0)
    for a in reversed(poly):
        p = fp2_mul(acc, x)
        acc = ((p[0] + a) % P, p[1])
    return acc


def herm_eval_at_sq(poly, y_base, z_sq):
    out, zk = [0] * 257, (1, 0)
    for k in range(129):
        val = peval_fp2(poly, fp2_mul((y_base, 0), zk))
        if k == 0:
            assert val[1] == 0
            out[0] = val[0]
        else:
            out[2 * k - 1], out[2 * k] = val[0], val[1]
        zk = fp2_mul(zk, z_sq)
    return out


poly_t = [rng.randrange(P) for _ in range(514)]
fe_t, fo_t = poly_t[0::2], poly_t[1::2]
w_t, m_t = pow(W32, 17, P), 2
sc_t = (C_O2 * w_t * pow(W3, m_t, P)) % P
y_base_t = (G0_O2 * w_t * w_t * pow(W3, 2 * m_t, P)) % P
z_pows = [fp2_pow(Z257, k) for k in range(129)]
z_inv_pows = [fp2_pow(Z257, (257 - k) % 257) for k in range(129)]
z_sq = fp2_mul(Z257, Z257)
fe_h = herm_eval_at_sq(fe_t, y_base_t, z_sq)
fo_h = herm_eval_at_sq(fo_t, y_base_t, z_sq)
comb, ops_comb = o2_combine_slice(fe_h, fo_h, sc_t, z_pows)
for k in range(129):
    xk = fp2_mul((0, sc_t), z_pows[k])
    nxk = ((-xk[0]) % P, (-xk[1]) % P)
    vp, vm = peval_fp2(poly_t, xk), peval_fp2(poly_t, nxk)
    if k == 0:
        assert vp == (comb[0], comb[1]) and vm == (comb[0], (-comb[1]) % P)
    else:
        assert vp == (comb[2 + 4 * (k - 1)], comb[2 + 4 * (k - 1) + 1])
        assert vm == (comb[2 + 4 * (k - 1) + 2], comb[2 + 4 * (k - 1) + 3])
fe_r, fo_r, ops_unc = o2_uncombine_slice(comb, inv_mod(sc_t), z_inv_pows)
assert fe_r == [(2 * x) % P for x in fe_h] and fo_r == [(2 * x) % P for x in fo_h]
# Add 256 table loads (uz_k) + 128 loop ctrl + 1 running-scalar sc update + 3 const loads (BETA, inv5, sc/sc_inv)
O2_COMB_EXACT = max(ops_comb + 387, ops_unc + 388)
assert ops_comb == 3077 and ops_unc == 3079 and O2_COMB_EXACT == 3467 < 7 * 514

# --- 3. Scaled-ITFT(128, 74), Full 1D Graeffe, and 74/128 Block-Constant Montgomery Squaring ---
W256 = prim_fp(256)
W128 = (W256 * W256) % P


def ftft_128(coeffs, n_out, e0=0):
    buf = list(coeffs) + [0] * (128 - len(coeffs))
    ops = 0
    def rec(off, size, n_in, n_o, e):
        nonlocal ops
        if n_o == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); need_bot = (n_o > h)
        for k in range(h):
            if k + h < n_in:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                u = buf[off + k]
                if need_bot:
                    buf[off + k] = (u + zv) % P; buf[off + h + k] = (u - zv) % P
                    ops += (2 if z == 1 else 3)
                else:
                    buf[off + k] = (u + zv) % P; ops += (1 if z == 1 else 2)
            elif k < n_in and need_bot:
                buf[off + h + k] = buf[off + k]; ops += 1
        if h > 1:
            rec(off, h, min(h, n_in), min(h, n_o), e // 2)
            rec(off + h, h, min(h, n_in), max(0, n_o - h), (e + 128) // 2)
    rec(0, 128, len(coeffs), n_out, e0)
    return buf[:n_out], ops


def itft_128_scaled(vals, n_in, e0=0):
    buf = list(vals) + [0] * (128 - n_in)
    ops = 0
    def ftft_sub(c_in, size, n_o, e_sub):
        b = list(c_in); op = 0
        def r2(off, sz, no, e):
            nonlocal op
            if no == 0 or sz == 1:
                return
            h = sz >> 1; z = pow(W256, e, P)
            for k in range(h):
                zv = b[off + h + k] if z == 1 else (b[off + h + k] * z) % P
                u = b[off + k]; b[off + k] = (u + zv) % P; b[off + h + k] = (u - zv) % P
                op += (2 if z == 1 else 3)
            if h > 1:
                r2(off, h, min(h, no), e // 2); r2(off + h, h, max(0, no - h), (e + 128) // 2)
        r2(0, size, n_o, e_sub)
        return b[:n_o], op
    def rec(off, size, n, tail_nz, e):
        nonlocal ops
        if n == 0 or size == 1:
            return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if n <= h:
            if not tail_nz:
                rec(off, h, n, False, e // 2)
                for k in range(n):
                    buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
                return
            inv_sz = inv_mod(size)
            tmp_e, op_f = ftft_sub([(x * inv_sz) % P for x in buf[off + h : off + size]], h, n, e // 2); ops += h + op_f
            for k in range(n):
                zv = tmp_e[k] if z == 1 else (tmp_e[k] * z) % P
                buf[off + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            inv2 = (P + 1) // 2
            for k in range(n, h):
                buf[off + k] = (buf[off + k] * inv2) % P; ops += 1
            rec(off, h, n, True, e // 2)
            for k in range(h):
                buf[off + k] = (buf[off + k] + buf[off + k]) % P; ops += 1
            return
        rec(off, h, h, False, e // 2)
        for k in range(n - h, h):
            if tail_nz or buf[off + h + k] != 0:
                zv = buf[off + h + k] if z == 1 else (buf[off + h + k] * z) % P
                buf[off + h + k] = (buf[off + k] - zv) % P; ops += (1 if z == 1 else 2)
            else:
                buf[off + h + k] = buf[off + k]; ops += 1
        rec(off + h, h, n - h, True, (e + 128) // 2)
        for k in range(h):
            ut, ub = buf[off + k], buf[off + h + k]
            buf[off + k] = (ut + ub) % P; diff = (ut - ub) % P
            buf[off + h + k] = diff if z_inv == 1 else (diff * z_inv) % P
            ops += (2 if z_inv == 1 else 3)
    rec(0, 128, n_in, False, e0)
    return buf[:n_in], ops


p74 = [(7919 * i * i + 313 * i + 17) % P for i in range(74)]
v1, OP_F1 = ftft_128(p74, 74, 0)
r1_sc, OP_I1 = itft_128_scaled(v1, 74, 0)
v2, OP_F2 = ftft_128(p74, 74, 64)
r2_sc, OP_I2 = itft_128_scaled(v2, 74, 64)
assert r1_sc == [(128 * x) % P for x in p74] and r2_sc == [(128 * x) % P for x in p74]
assert (OP_F1, OP_I1, OP_F2, OP_I2) == (758, 1178, 831, 1305)

# MAJOR-1 register & scaling-constant audit for FTFT(128, 74) and Scaled-ITFT(128, 74)
def _audit_top7_regs(n_in, e0):
    f_raw, f_abs = set(), set()
    def _af(off, size, ni, no, e):
        if no == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); nb = (no > h)
        for k in range(h):
            if k + h < ni and z != 1: f_raw.add(e % 256); f_abs.add(e % 128)
        if h > 1:
            _af(off, h, min(h, ni), min(h, no), e // 2)
            _af(off + h, h, min(h, ni), max(0, no - h), (e + 128) // 2)
    _af(0, 128, n_in, n_in, e0)
    i_raw, i_abs, c_set, c_loads, tmp_pk = set(), set(), {}, 0, 0
    def _asub(size, no, e_sub):
        def _r2(off, sz, n_o, e):
            if n_o == 0 or sz == 1: return
            h = sz >> 1; z = pow(W256, e, P)
            for k in range(h):
                if z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
            if h > 1:
                _r2(off, h, min(h, n_o), e // 2); _r2(off + h, h, max(0, n_o - h), (e + 128) // 2)
        _r2(0, size, no, e_sub)
    def _ai(off, size, n, tail_nz, e):
        nonlocal c_loads, tmp_pk
        if n == 0 or size == 1: return
        h = size >> 1; z = pow(W256, e, P); z_inv = pow(W256, (256 - e) % 256, P)
        if n <= h:
            if not tail_nz: _ai(off, h, n, False, e // 2); return
            c_set[f"1/{size}"] = inv_mod(size); c_loads += 1
            tmp_pk = max(tmp_pk, h); _asub(h, n, e // 2)
            if z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
            if n < h: c_set["1/2"] = (P + 1) // 2; c_loads += 1
            _ai(off, h, n, True, e // 2); return
        _ai(off, h, h, False, e // 2)
        if n - h < h and z != 1: i_raw.add(e % 256); i_abs.add(e % 128)
        _ai(off + h, h, n - h, True, (e + 128) // 2)
        if z_inv != 1: i_raw.add((256 - e) % 256); i_abs.add((256 - e) % 128)
    _ai(0, 128, n_in, False, e0)
    tw_vals = {pow(W256, ex, P) for ex in i_raw} | {(-pow(W256, ex, P)) % P for ex in i_raw}
    assert all(v not in tw_vals for v in c_set.values())
    assert 128 + len(f_abs) + 1 <= 256
    assert 128 + tmp_pk + len(i_abs) + len(c_set) + 1 <= 256
    assert 128 + tmp_pk + len(i_raw) + len(c_set) + 1 <= 256
    return len(f_abs), len(i_abs), len(i_raw), len(c_set), c_loads, tmp_pk

_T7_A0 = _audit_top7_regs(74, 0)
_T7_A64 = _audit_top7_regs(74, 64)
assert _T7_A0 == (36, 41, 49, 5, 7, 32)
assert _T7_A64 == (77, 73, 87, 5, 7, 32)
assert 128 + 32 + 73 + 5 + 1 == 239 <= 256 and 128 + 32 + 87 + 5 + 1 == 253 <= 256
OP_I1_CHARGED = OP_I1 + _T7_A0[4]   # 1178 + 7 = 1185 (explicit scaling-constant loads)
OP_I2_CHARGED = OP_I2 + _T7_A64[4]  # 1305 + 7 = 1312 (explicit scaling-constant loads)

# Verify 74/128 Montgomery squaring with 74 purely-real block constants m_s^-1 in F_p (B_TOY=4, N'=296)
inv128 = inv_mod(128)
c_blk = [pow(W128, int(f"{r:07b}"[::-1], 2), P) for r in range(74)]
d_blk = [pow(W256, 2 * int(f"{s:07b}"[::-1], 2) + 1, P) for s in range(74)]
m_inv_blk = []
for s in range(74):
    pr = 1
    for r in range(74):
        pr = (pr * (d_blk[s] - c_blk[r])) % P
    m_inv_blk.append(inv_mod(pr))
W1024 = prim_fp(1024); W4 = pow(W1024, 256, P); INV4 = inv_mod(4)


def eval_blk4(poly, sh):
    out = []
    for s in range(74):
        be = 2 * int(f"{s:07b}"[::-1], 2) + sh
        row = []
        for t in range(4):
            y = pow(W1024, be + 256 * t, P); acc = 0; yp = 1
            for c in poly:
                acc = (acc + c * yp) % P; yp = (yp * y) % P
            row.append(acc)
        out.append(row)
    return out


Gt = [(991 * i + 13) % P for i in range(290)] + [1]
Rt = [(317 * i * i + 5) % P for i in range(290)]
Go1, Go2, Ro1, Ro2 = eval_blk4(Gt, 0), eval_blk4(Gt, 1), eval_blk4(Rt, 0), eval_blk4(Rt, 1)
qo1 = [[(pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 256 * t, P) * Ro1[s][t] * Ro1[s][t] * inv_mod(Go1[s][t])) % P for t in range(4)] for s in range(74)]
q_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - 2 * int(f"{s:07b}"[::-1], 2)) % 1024, P)
    for k in range(4):
        q_bc[k][s] = (sum(qo1[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
qc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(q_bc[k], 74, 0)
    for j in range(74):
        qc[4 * j + k] = (ck[j] * inv128) % P
qo2 = eval_blk4(qc, 1)
rno2 = [[((pow(W1024, 2 * int(f"{s:07b}"[::-1], 2) + 1 + 256 * t, P) * Ro2[s][t] * Ro2[s][t] - qo2[s][t] * Go2[s][t]) * m_inv_blk[s]) % P for t in range(4)] for s in range(74)]
rn_bc = [[0] * 74 for _ in range(4)]
for s in range(74):
    si = pow(W1024, (1024 - (2 * int(f"{s:07b}"[::-1], 2) + 1)) % 1024, P)
    for k in range(4):
        rn_bc[k][s] = (sum(rno2[s][t] * pow(W4, (-k * t) % 4, P) for t in range(4)) * INV4 * pow(si, k, P)) % P
rnc = [0] * 296
for k in range(4):
    ck, _ = itft_128_scaled(rn_bc[k], 74, 64)
    for j in range(74):
        rnc[4 * j + k] = (ck[j] * inv128) % P
assert all(x == 0 for x in rnc[290:])
x0 = 987654321


def peval(poly, x):
    acc = 0
    for c in reversed(poly):
        acc = (acc * x + c) % P
    return acc


m1x = 1
for r in range(74):
    m1x = (m1x * (pow(x0, 4, P) - c_blk[r])) % P
assert (m1x * peval(rnc, x0)) % P == (x0 * pow(peval(Rt, x0), 2, P) - peval(qc, x0) * peval(Gt, x0)) % P

# --- 4. Full Op-Counted 297-pt Bostan-Schost Geometric Interpolation (PFA 3 x (2 x 128) = 768) ---
# Disjoint QR cosets u_0 * r^k * H_B with u_0 = 1, r = 49 = 7^2, H_B = 3 * 2^31
H_B_CHK = 3 * (1 << 31)
U0_B, R_B = 1, 49
assert pow(U0_B, (P - 1) // 2, P) == 1 and pow(R_B, (P - 1) // 2, P) == 1
_r_hb = pow(R_B, H_B_CHK, P)
_cur = _r_hb
for _j in range(1, 297):
    assert _cur != 1
    _cur = (_cur * _r_hb) % P

W256_P = [pow(W256, j, P) for j in range(128)]
W256_I = inv_mod(W256)
W256I_P = [pow(W256_I, j, P) for j in range(128)]
W128_P = [pow(W128, j, P) for j in range(64)]  # 63 persistent non-1 regs; W128^{-j} = -W128^{64-j}
for _j in range(1, 64):
    assert pow(inv_mod(W128), _j, P) == (P - W128_P[64 - _j]) % P
W3_POW = {(k, j): pow(W3, (k * j) % 3, P) for k in range(3) for j in range(3)}
W3I_POW = {(k, j): pow(W3_INV, (k * j) % 3, P) for k in range(3) for j in range(3)}
INV768 = inv_mod(768)


class OpCnt:
    def __init__(self):
        self.add = self.mul = self.ld = self.st = self.ctrl = 0
    def total(self):
        return self.add + self.mul + self.ld + self.st + self.ctrl
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def l(self, v=1):
        self.ld += v
    def w(self, v=1):
        self.st += v
    def c(self, v=1):
        self.ctrl += v


def dif128_op(row, op):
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


def dit128_op(row, op):
    x = list(row); size = 2; step = 64
    while size <= 128:
        half = size >> 1
        for k in range(0, 128, size):
            for j in range(half):
                u, v = x[k + j], x[k + j + half]
                if j == 0:
                    x[k + j] = op.a(u, v); x[k + j + half] = op.s(u, v)
                else:
                    t = op.m(v, W128_P[64 - j * step])
                    x[k + j] = op.s(u, t); x[k + j + half] = op.a(u, t)
        size <<= 1; step >>= 1
    return x


def pfa768_precomp(b):
    grid = [[0] * 256 for _ in range(3)]
    for n, val in enumerate(b):
        grid[n % 3][n % 256] = val % P
    bh = [[sum(grid[r][n2] * W3_POW[(k1, r)] for r in range(3)) % P for n2 in range(256)] for k1 in range(3)]
    out = []; op_dum = OpCnt()
    for k1 in range(3):
        top = [(bh[k1][j] + bh[k1][j + 128]) % P for j in range(128)]
        bot = [((bh[k1][j] - bh[k1][j + 128]) * W256_P[j]) % P for j in range(128)]
        out.append([(v * INV768) % P for v in dif128_op(top, op_dum) + dif128_op(bot, op_dum)])
    return out


def dft3_1nz(val, pos, op):
    if pos == 0:
        return [val, val, val]
    return [val, op.m(val, W3_POW[(1, pos)]), op.m(val, W3_POW[(2, pos)])]


def dft3_2nz(va, pa, vb, pb, op):
    c = [0, 0, 0]; c[pa] = va; c[pb] = vb; pm = 3 - pa - pb
    if pm == 2:
        u = op.s(c[0], op.m(INV2, c[1])); v = op.m(S3, c[1])
        return [op.a(c[0], c[1]), op.a(u, v), op.s(u, v)]
    if pm == 1:
        u = op.s(c[0], op.m(INV2, c[2])); v = op.m(S3, c[2])
        return [op.a(c[0], c[2]), op.s(u, v), op.a(u, v)]
    t1 = op.a(c[1], c[2]); t2 = op.s(c[1], c[2])
    u = op.m(INV2, t1); v = op.m(S3, t2)
    return [t1, op.s(v, u), op.s(0, op.a(u, v))]


def pfa768_conv_op(a297, b_hat, op):
    buf = [[0] * 256 for _ in range(3)]
    for n2 in range(128):
        v0 = a297[n2]; v1 = a297[n2 + 128]; op.l(2)
        if n2 < 41:
            v2 = a297[n2 + 256]; op.l()
            glo = dft3_2nz(v0, n2 % 3, v2, (n2 + 256) % 3, op)
        else:
            glo = dft3_1nz(v0, n2 % 3, op)
        ghi = dft3_1nz(v1, (n2 + 128) % 3, op)
        if n2 > 0:
            w = W256_P[n2]; op.l()
        for k1 in range(3):
            buf[k1][n2] = op.a(glo[k1], ghi[k1]); op.w()
            d = op.s(glo[k1], ghi[k1])
            buf[k1][n2 + 128] = d if n2 == 0 else op.m(d, w); op.w()
        op.c(2)
    for k1 in range(3):
        for off in (0, 128):
            row = buf[k1][off:off + 128]; op.l(128)
            f = dif128_op(row, op)
            p = []
            for j in range(128):
                op.l(); p.append(op.m(f[j], b_hat[k1][off + j]))
            buf[k1][off:off + 128] = dit128_op(p, op); op.w(128)
            op.c(8)
    out = [0] * 297
    for n2 in range(128):
        if n2 > 0:
            wi = W256I_P[n2]; op.l()
        glo = [0, 0, 0]; ghi = [0, 0, 0]
        for k1 in range(3):
            u = buf[k1][n2]; v = buf[k1][n2 + 128]; op.l(2)
            t = v if n2 == 0 else op.m(v, wi)
            glo[k1] = op.a(u, t); ghi[k1] = op.s(u, t)
        if n2 < 41:
            t1 = op.a(glo[1], glo[2]); t2 = op.s(glo[1], glo[2])
            u3 = op.s(glo[0], op.m(INV2, t1)); v3 = op.m(S3, t2)
            ilo = [op.a(glo[0], t1), op.s(u3, v3), op.a(u3, v3)]
            out[n2] = ilo[n2 % 3]; op.w(); out[n2 + 256] = ilo[(n2 + 256) % 3]; op.w()
        else:
            jlo = n2 % 3
            out[n2] = op.a(glo[0], op.a(glo[1], glo[2])) if jlo == 0 else op.a(
                glo[0], op.a(op.m(glo[1], W3I_POW[(1, jlo)]), op.m(glo[2], W3I_POW[(2, jlo)]))
            )
            op.w()
        jhi = (n2 + 128) % 3
        out[n2 + 128] = op.a(ghi[0], op.a(ghi[1], ghi[2])) if jhi == 0 else op.a(
            ghi[0], op.a(op.m(ghi[1], W3I_POW[(1, jhi)]), op.m(ghi[2], W3I_POW[(2, jhi)]))
        )
        op.w(); op.c(2)
    return out, op


K_BS = 297
M_poly_bs = [1]
for _j in range(K_BS):
    _rj = pow(R_B, _j, P); _nxt = [0] * (len(M_poly_bs) + 1)
    for _i, _c in enumerate(M_poly_bs):
        _nxt[_i] = (_nxt[_i] - _c * _rj) % P; _nxt[_i + 1] = (_nxt[_i + 1] + _c) % P
    M_poly_bs = _nxt
Mp_bs = [(i * M_poly_bs[i]) % P for i in range(1, len(M_poly_bs))]
alpha_bs = [((-pow(R_B, -j + j * (j - 1) // 2, P)) * inv_mod(peval(Mp_bs, pow(R_B, j, P)))) % P for j in range(K_BS)]
h_wrap_bs = [0] * 768
for _d in range(-(K_BS - 1), K_BS):
    h_wrap_bs[_d % 768] = pow(R_B, -((K_BS - 1 + _d) * (K_BS - 2 + _d) // 2), P)
b1_hat_bs = pfa768_precomp(h_wrap_bs)
beta_bs = [pow(R_B, k * (k - 1) // 2, P) for k in range(K_BS)]
m_hat_bs = pfa768_precomp(M_poly_bs[:K_BS])

c_true_bs = [rng.randrange(P) for _ in range(K_BS)]
y_vals_bs = [peval(c_true_bs, pow(R_B, j, P)) for j in range(K_BS)]
op_bs = OpCnt()
a_rev_bs = []
for _u in range(K_BS):
    op_bs.l(2)
    a_rev_bs.append(op_bs.m(y_vals_bs[K_BS - 1 - _u], alpha_bs[K_BS - 1 - _u]))
s_raw_bs, op_bs = pfa768_conv_op(a_rev_bs, b1_hat_bs, op_bs)
s_vec_bs = []
for _k in range(K_BS):
    op_bs.l(); s_vec_bs.append(op_bs.m(s_raw_bs[_k], beta_bs[_k]))
c_got_bs, op_bs = pfa768_conv_op(s_vec_bs, m_hat_bs, op_bs)
assert c_got_bs == c_true_bs
assert all(peval(c_got_bs, pow(R_B, j, P)) == y_vals_bs[j] for j in range(K_BS))
B_INTERP_OP = 180
assert (op_bs.add, op_bs.mul, op_bs.ld, op_bs.st, op_bs.ctrl) == (26284, 12830, 6601, 3666, 1120)
assert op_bs.total() == 50501 and op_bs.total() + 2 * K_BS == 51095 <= B_INTERP_OP * K_BS

# --- 4b. Preprocessing Literal Derivation Op Breakdown (< 252,000 ops << ROW_G 1,000,000) ---
def _pow_ops(e):
    return 0 if e <= 1 else (e.bit_length() - 1 + e.bit_count() - 1)


_inv_ops = _pow_ops(P - 2)
assert _inv_ops == 330


class PrepCnt:
    def __init__(self):
        self.add = self.mul = self.inv = 0
    def a(self, x, y):
        self.add += 1; return (x + y) % P
    def s(self, x, y):
        self.add += 1; return (x - y) % P
    def m(self, x, y):
        self.mul += 1; return (x * y) % P
    def p5(self, x):
        self.mul += 3; x2 = (x * x) % P; return (((x2 * x2) % P) * x) % P
    def invm(self, x):
        self.inv += 1; return pow(x % P, P - 2, P)
    def mv(self, M, v):
        return [self.a(self.a(self.m(M[i][0], v[0]), self.m(M[i][1], v[1])), self.m(M[i][2], v[2])) for i in range(3)]
    def mm(self, A, B):
        return [[self.a(self.a(self.m(A[i][0], B[0][j]), self.m(A[i][1], B[1][j])), self.m(A[i][2], B[2][j])) for j in range(3)] for i in range(3)]
    def inv2(self, B):
        d = self.s(self.m(B[0][0], B[1][1]), self.m(B[0][1], B[1][0])); iv = self.invm(d)
        return [[self.m(B[1][1], iv), self.m((P - B[0][1]) % P, iv)],
                [self.m((P - B[1][0]) % P, iv), self.m(B[0][0], iv)]]
    def tot(self):
        return self.add + self.mul + self.inv * _inv_ops


_pc = PrepCnt()
_C0 = _pc.p5(_pc.a(1 << 65, c0[2]))
_K0 = [_pc.a(_pc.m(MDS[j][2], _C0), c1[j]) for j in range(3)]
_det = _pc.s(_pc.m(A0[1], B0[2]), _pc.m(A0[2], B0[1])); _id = _pc.invm(_det)
_U0 = _pc.m(_pc.s(_pc.m((P - _K0[1]) % P, B0[2]), _pc.m((P - _K0[2]) % P, B0[1])), _id)
_V0 = _pc.m(_pc.s(_pc.m(A0[1], (P - _K0[2]) % P), _pc.m(A0[2], (P - _K0[1]) % P)), _id)
_cv = _pc.a(_pc.a(_pc.m(A0[0], _U0), _pc.m(B0[0], _V0)), _K0[0])
_d1 = _pc.a(_pc.m(A0[1], du), _pc.m(B0[1], dv)); _d2 = _pc.a(_pc.m(A0[2], du), _pc.m(B0[2], dv))
_stc = _pc.mv(MDS, [_pc.p5(_cv), 0, 0]); _stw = _pc.mv(MDS, [0, _pc.p5(_d1), _pc.p5(_d2)])
_rcp, _cry = [], [0, 0, 0]
for _ix in range(4, 4 + R):
    _rc = [_pc.a(CONSTS[_ix][j], _cry[j]) for j in range(3)]
    _rcp.append(_rc[0]); _cry = _pc.mv(MDS, [0, _rc[1], _rc[2]])
_rc60 = [_pc.a(CONSTS[60][j], _cry[j]) for j in range(3)]
_Mc = [list(r) for r in MDS]; _sp = [None] * R
for _k in range(R - 1, -1, -1):
    _Mh = [[_Mc[1][1], _Mc[1][2]], [_Mc[2][1], _Mc[2][2]]]; _Mhi = _pc.inv2(_Mh)
    _w0 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][0]), _pc.m(_Mc[0][2], _Mhi[1][0]))
    _w1 = _pc.a(_pc.m(_Mc[0][1], _Mhi[0][1]), _pc.m(_Mc[0][2], _Mhi[1][1]))
    _sp[_k] = (_Mc[0][0], _w0, _w1, _Mc[1][0], _Mc[2][0])
    _Mc = _pc.mm([[1, 0, 0], [0, _Mh[0][0], _Mh[0][1]], [0, _Mh[1][0], _Mh[1][1]]], MDS)
_s0l = [1]
for _k in range(R):
    _s0l.append(_pc.m(_sp[_k][0], _pc.p5(_s0l[-1])))
_s1 = _pc.m(_s0l[1], _pc.invm(_sp[0][1])); _s2 = _pc.m(_s0l[1], _pc.invm(_sp[0][2]))
_is1, _is2 = _pc.invm(_s1), _pc.invm(_s2)
for _k in range(R):
    _m00, _w0, _w1, _v0, _v1 = _sp[_k]
    _ski, _sni, _sk5 = _pc.invm(_s0l[_k]), _pc.invm(_s0l[_k + 1]), _pc.p5(_s0l[_k])
    _pc.m(_rcp[_k], _ski); _pc.m(_pc.m(_w0, _s1), _sni); _pc.m(_pc.m(_w1, _s2), _sni)
    _pc.m(_pc.m(_v0, _sk5), _is1); _pc.m(_pc.m(_v1, _sk5), _is2)
for _i in range(3):
    _ie = _pc.invm(_s0l[0] if _i == 0 else (_s1 if _i == 1 else _s2))
    for _j in range(3):
        _pc.m(_ie, _Mc[_i][_j])
for _j in range(3):
    _pc.m(_rc60[_j], _pc.invm(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2)))
    _s5 = _pc.p5(_s0l[R] if _j == 0 else (_s1 if _j == 1 else _s2))
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _j in range(3):
    _pc.m(_pc.a(_stc[_j], CONSTS[2][_j]), _pc.invm(_stw[_j]))
    _s5 = _pc.p5(_stw[_j])
    for _i in range(3):
        _pc.m(MDS[_i][_j], _s5)
for _ in range(4):
    for _i in range(3):
        _iv = _pc.invm(1)
        for _j in range(3):
            _pc.m(1, _iv)
        _pc.m(1, _iv); _p5d = _pc.p5(1)
        for _r in range(3):
            _pc.m(1, _p5d)
_pc.invm(1); _pc.m(1, 1); _pc.m(1, 1)
assert _pc.tot() == 22145
def _prim_fp_ops(n):
    ops = 0; e = (P - 1) // n
    for b in range(2, 200):
        w = pow(b, e, P); ops += _pow_ops(e)
        if w != 1:
            ops += _pow_ops(n)
            if pow(w, n, P) == 1:
                if n % 2 == 1:
                    return ops
                ops += _pow_ops(n // 2)
                if pow(w, n // 2, P) == P - 1:
                    return ops
    raise RuntimeError(n)
_prep_prim = sum(_prim_fp_ops(n) for n in (3, 4, 256, 1024, 1 << 32))
_prep_z257 = 2 * 10 * 5 * _pow_ops((P * P - 1) // 257)  # 5 F_p muls per F_{p^2} mul x 729 F_{p^2} ops/exp
_prep_total_ub = _pc.tot() + 200 + 1024 + _prep_prim + _prep_z257 + 4000
assert _prep_prim == 5326 and _prep_z257 == 72_900 and _prep_total_ub == 105_595 < 252_000 < 1_000_000

# --- 5. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Bit-Exact Check & Stage D Batch Audit ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pdeg(a):
    a = ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1


def padd(a, b):
    return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])


def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db:
        return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1):
                rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)


I4 = prim_fp(4)
assert (I4 * I4) % P == P - 1


def mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M; ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0:
                ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x:
            continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M:
                res[k - M] = (res[k - M] + x * y * al) % P
            else:
                res[k] = (res[k] + x * y) % P
    return res


def mul3(a, b, M):
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P
        c1v = ((r0[k] - r1[k]) * INV2) % P
        d = (r2[k] - I4 * c1v) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * INV2) % P
    return ptrim(o)


def mul2(a, b, M):
    r0, r1 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * INV2) % P for k in range(M)])


def hgcd3(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x:
                continue
            for j, y in enumerate(v):
                o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt)
    Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1:
        Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
    Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None:
        batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q
    r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt:
        return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
        batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
        batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
        batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o


def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            o[i + j] = (o[i + j] + x * y) % P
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
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}
    _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_deg_t - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4:
            _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0:
                _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    il = inv_mod(ca[-1])
    assert [(x * il) % P for x in ca] == cg
    assert len(_obs["tree_shapes"]) >= 2
    for _grp, _cmin in STAGE_D_BATCH_MIN.items():
        _vals = _obs[_grp]
        assert len(_vals) > 0 and min(_vals) >= _cmin >= 2, (_deg_t, _grp, _vals)
    batch_summary[_deg_t] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

# --- 5b. Pure-Matrix Moller HGCD (exact M_of[j] + 3-coeff O(1) CRT3 unwrap + len=4M+1 + deg(R1_q)=M) + 2row_top ---
_M_OF_FULL = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, 40)}

def _fold3_4m_exact(p, Mlen, i4v):
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p))
    r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = (a0 + a2) % P; o = (a1 + a3) % P
        r0[kk] = (e + o) % P; r1[kk] = (e - o) % P
        r2[kk] = ((a0 - a2) + i4v * (a1 - a3)) % P
    if len(p) == 4 * Mlen + 1:
        a4 = p[4 * Mlen]  # X^{4M} == 1 mod (X^M-1), (X^M+1), (X^M-i)
        r0[0] = (r0[0] + a4) % P; r1[0] = (r1[0] + a4) % P; r2[0] = (r2[0] + a4) % P
    return r0, r1, r2

def _mulmod_from_res(ra, rb, M, al):
    res = [0] * M
    for i, x in enumerate(ra):
        if not x: continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M: res[k - M] = (res[k - M] + x * y * al) % P
            else: res[k] = (res[k] + x * y) % P
    return res

def _mul3_full(a, b, M):
    af, bf = _fold3_4m_exact(a, M, I4), _fold3_4m_exact(b, M, I4)
    r0 = _mulmod_from_res(af[0], bf[0], M, 1)
    r1 = _mulmod_from_res(af[1], bf[1], M, P - 1)
    r2 = _mulmod_from_res(af[2], bf[2], M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P; c1v = ((r0[k] - r1[k]) * INV2) % P; d = (r2[k] - I4 * c1v) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1v; o[2 * M + k] = ((s - d) * INV2) % P
    return o

def _coeff_at(u, v, idx):
    acc = 0
    for ii in range(max(0, idx - len(v) + 1), min(len(u), idx + 1)):
        acc = (acc + u[ii] * v[idx - ii]) % P
    return acc

_unwrap_hits = {
    "c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "len_a_4M1": 0, "deg_R1q_M": 0,
    "aborts_dbo2": 0, "aborts_dgap": 0, "aborts_q": 0, "aborts_base": 0,
    "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0,
}
_depths_seen = set()


def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        st["aborts_dgap"] += 1
        return True
    return False


def _hgcd3_moller(a, b, n_in, j_lvl, depth=0, enforce_normal=True):
    da, kt = pdeg(a), n_in // 2
    _depths_seen.add((j_lvl, depth))
    if n_in <= 16 or j_lvl <= 7 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            if enforce_normal and pdeg(r0) - pdeg(r1) > 1:
                _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_dgap"] += 1
                return "ABORT", -1, -1
            q, rem = pdivmod(r0, r1)
            if enforce_normal and pdeg(q) > 1:
                _unwrap_hits["aborts_q"] += 1; _unwrap_hits["aborts_base"] += 1
                return "ABORT", -1, -1
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_e(nq, Rm[1][0])), padd(Rm[0][1], pmul_e(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        d0_b, d1_b = pdeg(r0), pdeg(r1)
        if enforce_normal and d1_b >= 0 and d0_b - d1_b > 1:
            _unwrap_hits["aborts_base"] += 1; _unwrap_hits["aborts_base_exit"] += 1; _unwrap_hits["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return Rm, d0_b, d1_b
    # Pass M_j = _M_OF_FULL[j_lvl] directly! NEVER double Mr via bit_length().
    Mr = _M_OF_FULL[j_lvl]
    assert (Mr == (1 << (j_lvl - 2))) if j_lvl <= 33 else ((1 << (j_lvl - 2)) <= Mr < (1 << (j_lvl - 1)))
    assert len(a) <= 4 * Mr + 1 and len(b) <= 4 * Mr + 1
    if len(a) == 4 * Mr + 1 or len(b) == 4 * Mr + 1:
        _unwrap_hits["len_a_4M1"] += 1
    s1 = max(0, da - kt)
    R1, d0_c1, d1_c1 = _hgcd3_moller(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, j_lvl - 1, depth + 1, enforce_normal)
    if R1 == "ABORT":
        return "ABORT", -1, -1
    if enforce_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1
    # Apply 1 mod (X^M-1)(X^M+1)(X^M-i) = X^{3M} - i*X^{2M} - X^M + i with exact O(1) 3-coeff CRT3 unwrap
    r0_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[0][0], a, Mr), _mul3_full(R1[0][1], b, Mr))]
    r1_m3 = [(x + y) % P for x, y in zip(_mul3_full(R1[1][0], a, Mr), _mul3_full(R1[1][1], b, Mr))]
    a0, a1 = a[0], (a[1] if len(a) > 1 else 0)
    b0, b1 = b[0], (b[1] if len(b) > 1 else 0)
    p0_0 = (R1[0][0][0] * a0 + R1[0][1][0] * b0) % P
    p0_1 = (R1[0][0][0] * a1 + (R1[0][0][1] * a0 if len(R1[0][0]) > 1 else 0) + R1[0][1][0] * b1 + (R1[0][1][1] * b0 if len(R1[0][1]) > 1 else 0)) % P
    p1_0 = (R1[1][0][0] * a0 + R1[1][1][0] * b0) % P
    c0_0 = (I4 * (r0_m3[0] - p0_0)) % P
    c0_1 = (I4 * (r0_m3[1] - p0_1)) % P
    c1_0 = (I4 * (r1_m3[0] - p1_0)) % P
    assert c0_0 == (_coeff_at(R1[0][0], a, 3 * Mr) + _coeff_at(R1[0][1], b, 3 * Mr)) % P
    assert c0_1 == (_coeff_at(R1[0][0], a, 3 * Mr + 1) + _coeff_at(R1[0][1], b, 3 * Mr + 1)) % P
    assert c1_0 == (_coeff_at(R1[1][0], a, 3 * Mr) + _coeff_at(R1[1][1], b, 3 * Mr)) % P
    if c0_0:
        _unwrap_hits["c0_top0"] += 1
        r0_m3[0] = (r0_m3[0] + I4 * c0_0) % P
        r0_m3[Mr] = (r0_m3[Mr] - c0_0) % P
        r0_m3[2 * Mr] = (r0_m3[2 * Mr] - I4 * c0_0) % P
        assert r0_m3[0] == p0_0
    if c0_1:
        _unwrap_hits["c0_top1"] += 1
        r0_m3[1] = (r0_m3[1] + I4 * c0_1) % P
        r0_m3[Mr + 1] = (r0_m3[Mr + 1] - c0_1) % P
        r0_m3[2 * Mr + 1] = (r0_m3[2 * Mr + 1] - I4 * c0_1) % P
        assert r0_m3[1] == p0_1
    if c1_0:
        _unwrap_hits["c1_top0"] += 1
        r1_m3[0] = (r1_m3[0] + I4 * c1_0) % P
        r1_m3[Mr] = (r1_m3[Mr] - c1_0) % P
        r1_m3[2 * Mr] = (r1_m3[2 * Mr] - I4 * c1_0) % P
        assert r1_m3[0] == p1_0
    r0_m3 = ptrim(r0_m3 + [c0_0, c0_1])
    r1_m3 = ptrim(r1_m3 + [c1_0])
    r0_ex = padd(pmul_e(R1[0][0], a), pmul_e(R1[0][1], b))
    r1_ex = padd(pmul_e(R1[1][0], a), pmul_e(R1[1][1], b))
    assert pdeg(r0_ex) <= 3 * Mr + 1 and pdeg(r1_ex) <= 3 * Mr
    assert r0_m3 == r0_ex and r1_m3 == r1_ex
    r0, r1 = r0_m3, r1_m3
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if enforce_normal and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
        return R1, d0, d1
    if enforce_normal and d0 - d1 > 1:
        _unwrap_hits["aborts_dgap"] += 1; return "ABORT", -1, -1
    q, rem = pdivmod(r0, r1)
    if enforce_normal and pdeg(q) > 1:
        _unwrap_hits["aborts_q"] += 1; return "ABORT", -1, -1
    nq = [(-x) % P for x in q]
    R1 = [[R1[1][0], R1[1][1]], [padd(R1[0][0], pmul_e(nq, R1[1][0])), padd(R1[0][1], pmul_e(nq, R1[1][1]))]]
    if max(pdeg(R1[1][0]), pdeg(R1[1][1])) == Mr:
        _unwrap_hits["deg_R1q_M"] += 1
    assert max(pdeg(R1[1][0]), pdeg(R1[1][1])) <= Mr
    r0, r1 = r1, rem
    d0, d1 = pdeg(r0), pdeg(r1)
    if d1 < 0 or d1 <= da - kt:
        if enforce_normal and d1 >= 0 and d0 - d1 > 1:
            _unwrap_hits["aborts_post_midq_early"] += 1; _unwrap_hits["aborts_dgap"] += 1
            return "ABORT", -1, -1
        return R1, d0, d1
    if enforce_normal and d0 - d1 > 1:
        _unwrap_hits["aborts_post_midq"] += 1; _unwrap_hits["aborts_dgap"] += 1
        return "ABORT", -1, -1
    dr0 = d0; rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, d0_c2, d1_c2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_lvl - 1, depth + 1, enforce_normal)
    if R2 == "ABORT":
        return "ABORT", -1, -1
    if enforce_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1
    Ro = [[padd(mul2(R2[ii][0], R1[0][jj], Mr), mul2(R2[ii][1], R1[1][jj], Mr)) for jj in (0, 1)] for ii in (0, 1)]
    return Ro, s2 + d0_c2, s2 + d1_c2

def _hgcd_ref_plain(a, b, n_in):
    da, kt = pdeg(a), n_in // 2
    r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
    while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
        q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
        Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_e(nq, Rm[1][0])), padd(Rm[0][1], pmul_e(nq, Rm[1][1]))]]
        r0, r1 = r1, rem
    return Rm

# Explicit depth d = 0, 1, 2, 3 tests over Pallas F_p: n_in = 2*k, k, 2^j - 1, 2^j, 4*M_j for j = 8, 9, 10!
_n_dbo2_exp = 0
for _jm in (8, 9, 10):
    _Mm = _M_OF_FULL[_jm]; _km = 2 * _Mm - 2
    for _nin in (2 * _km, _km, (1 << _jm) - 1, 1 << _jm, 4 * _Mm):
        if _nin > 4 * _Mm:
            continue
        _j_call = (_jm - 1) if _nin == _km else _jm
        _am = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bm1 = [rng.randrange(P) for _ in range(_nin - 1)] + [1]
        _Rom, _d0m, _d1m = _hgcd3_moller(_am, _bm1, _nin, _j_call, 0, True)
        _Ref = _hgcd_ref_plain(_am, _bm1, _nin)
        assert _Rom == _Ref
        _r0ex = padd(pmul_e(_Rom[0][0], _am), pmul_e(_Rom[0][1], _bm1))
        _r1ex = padd(pmul_e(_Rom[1][0], _am), pmul_e(_Rom[1][1], _bm1))
        assert _d0m == pdeg(_r0ex) and _d1m == pdeg(_r1ex)
        if _nin == 2 * _km:
            assert pdeg(_r0ex) <= 2 * _Mm - 1 and pdeg(_r1ex) <= 2 * _Mm - 1
            assert padd(mul2(_Rom[0][0], _am, _Mm), mul2(_Rom[0][1], _bm1, _Mm)) == _r0ex
            assert padd(mul2(_Rom[1][0], _am, _Mm), mul2(_Rom[1][1], _bm1, _Mm)) == _r1ex
        # dbo == 2: inline deg(q) > 1 / d0-d1>1 guard MUST abort; verify algebra with enforce_normal=False on j <= 9
        _bm2 = [rng.randrange(P) for _ in range(_nin - 2)] + [1]
        _n_dbo2_exp += 1
        assert _hgcd3_moller(_am, _bm2, _nin, _j_call, 0, True) == ("ABORT", -1, -1)
        _unwrap_hits["aborts_dbo2"] += 1
        if _j_call <= 9:
            _Rom_f, _, _ = _hgcd3_moller(_am, _bm2, _nin, _j_call, 0, False)
            assert _Rom_f == _hgcd_ref_plain(_am, _bm2, _nin)
# Non-vacuous direct unit tests for ALL 4 M-2 d0 - d1 > 1 ABORT guard classes:
# 1) Base-exit d0_b - d1_b > 1 (j_lvl=7, deg=10,9 -> last step leaves d0_b=9, d1_b=7 <= 8)
_r1_be = [rng.randrange(P) for _ in range(9)] + [1]; _rem_be = [rng.randrange(P) for _ in range(7)] + [1]
_a_be = padd(pmul_e([3, 1], _r1_be), _rem_be)
assert _hgcd3_moller(_a_be, _r1_be, 4, 7, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_base_exit"] == 1
# 2) Post-midQ early-return d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+1 -> d1=13, rem=9 <= 9, gap=4)
_r1t_e = [rng.randrange(P) for _ in range(4)] + [1]; _xp_e = padd([1], pmul_e([2, 1], _r1t_e)); _yp_e = _r1t_e
for _cq in (5, 7, 11): _xp_e, _yp_e = padd(pmul_e([_cq, 1], _xp_e), _yp_e), _xp_e
assert _hgcd3_moller([0] * 9 + _xp_e, [0] * 9 + _yp_e, 17, 8, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq_early"] == 1
# 3) Post-midQ d0 - d1 > 1 (j_lvl=8, n_in=17, s1=9, r0t=q*r1t+(1+X+X^2) -> d1=13, rem=11 > 9, gap=2)
_r1t_p = [rng.randrange(P) for _ in range(4)] + [1]; _xp_p = padd([1, 1, 1], pmul_e([2, 1], _r1t_p)); _yp_p = _r1t_p
for _cq in (5, 7, 11): _xp_p, _yp_p = padd(pmul_e([_cq, 1], _xp_p), _yp_p), _xp_p
assert _hgcd3_moller([0] * 9 + _xp_p, [0] * 9 + _yp_p, 17, 8, 0, True) == ("ABORT", -1, -1) and _unwrap_hits["aborts_post_midq"] == 1
# 4) Recursive (non-manual) pre-CRT3 d0 - d1 > 1 guard inside _hgcd3_moller (depth-1 return stub)
_orig_hm_rec = _hgcd3_moller
try:
    def _stub_hm_gap(*args): return ([[[1], [0]], [[0], [1]]], 126, 124)
    _hgcd3_moller = _stub_hm_gap
    assert _orig_hm_rec([rng.randrange(P) for _ in range(252)] + [1], [rng.randrange(P) for _ in range(251)] + [1], 252, 8, 0, True) == ("ABORT", -1, -1)
finally:
    _hgcd3_moller = _orig_hm_rec
assert _unwrap_hits["aborts_pre_crt3"] == 1 and _check_pre_crt3_deg(100, 99, _unwrap_hits) is False
assert _unwrap_hits["aborts_dbo2"] == _n_dbo2_exp and _unwrap_hits["aborts_base"] == _n_dbo2_exp + 1 and _unwrap_hits["aborts_dgap"] == _n_dbo2_exp + 4
assert all(_unwrap_hits[k] > 0 for k in ("c0_top0", "c0_top1", "c1_top0", "len_a_4M1", "deg_R1q_M"))
assert max(dd for (_, dd) in _depths_seen) >= 3
# Assert exact M_of[j] sizing bounds (no doubling!) across ALL j = 8..39 for d >= 2 worst-case children
for _jj in range(8, 40):
    _mj = _M_OF_FULL[_jj]
    assert 3 * _mj + 1 >= 3 * (1 << (_jj - 2)) + 1 and 4 * _mj + 1 >= (1 << _jj) + 1
    assert (P * P - 1) % (4 * _mj) == 0

# Verify top-down in-place outer chunk overwrite safety (2row_top + 4-row CRT chunks, partial last chunk)
_Mt, _kt = 64, 126
_Llot = 2 * _kt + 37; _degt = _Llot + 2 * _kt
_at = [rng.randrange(P) for _ in range(_degt)] + [1]
_bt = [rng.randrange(P) for _ in range(_degt - 1)] + [1] + [0]
_Rot, _, _ = _hgcd3_moller(_at[_Llot:], _bt[_Llot:], 2 * _kt, 8, 0, True)
assert _Rot != "ABORT"
_r0ref = padd(pmul_e(_Rot[0][0], _at), pmul_e(_Rot[0][1], _bt))
_r1ref = padd(pmul_e(_Rot[1][0], _at), pmul_e(_Rot[1][1], _bt))
_Abuf, _Bbuf = list(_at), list(_bt)
_t0t = padd(mul2(_Rot[0][0], _Abuf[_Llot:], _Mt), mul2(_Rot[0][1], _Bbuf[_Llot:], _Mt))
_t1t = padd(mul2(_Rot[1][0], _Abuf[_Llot:], _Mt), mul2(_Rot[1][1], _Bbuf[_Llot:], _Mt))
for _ix in range(_Llot, len(_Abuf)):
    _Abuf[_ix] = _t0t[_ix - _Llot] if (_ix - _Llot) < len(_t0t) else 0
    _Bbuf[_ix] = _t1t[_ix - _Llot] if (_ix - _Llot) < len(_t1t) else 0
_ncht = (_Llot + _kt - 1) // _kt
for _ci in range(_ncht - 1, -1, -1):
    _ss = _ci * _kt; _clen = min(_kt, _Llot - _ss)
    assert _clen > 0 and (_kt + _clen - 1) <= 4 * _Mt
    _ac, _bc = _Abuf[_ss:_ss + _clen], _Bbuf[_ss:_ss + _clen]
    for _ix in range(_ss, _ss + _clen): _Abuf[_ix] = 0; _Bbuf[_ix] = 0
    _p0c = padd(pmul_e(_Rot[0][0], _ac), pmul_e(_Rot[0][1], _bc))
    _p1c = padd(pmul_e(_Rot[1][0], _ac), pmul_e(_Rot[1][1], _bc))
    for _off, _val in enumerate(_p0c):
        if _ss + _off < len(_Abuf): _Abuf[_ss + _off] = (_Abuf[_ss + _off] + _val) % P
        else: assert _val == 0
    for _off, _val in enumerate(_p1c):
        if _ss + _off < len(_Bbuf): _Bbuf[_ss + _off] = (_Bbuf[_ss + _off] + _val) % P
        else: assert _val == 0
assert ptrim(_Abuf) == _r0ref and ptrim(_Bbuf) == _r1ref

# Constructed Schwelleschluepfer crossing-quotient counterexample (deg(q_cross) == 2 unseen inside HGCD loop)
_Mc = 64; _kc = 2 * _Mc - 2
_rc_prev, _rc_curr = [1], [rng.randrange(P) for _ in range(_kc)] + [1]
_qc_cross = [rng.randrange(P), rng.randrange(P), 1]
_rc0, _rc1 = padd(pmul_e(_qc_cross, _rc_curr), _rc_prev), _rc_curr
for _ in range(_kc - 2):
    _qc1 = [rng.randrange(P), 1]
    _rc0, _rc1 = padd(pmul_e(_qc1, _rc0), _rc1), _rc0
_rr0, _rr1, _Rmc, _max_dqc = _rc0[:], _rc1[:], [[[1], [0]], [[0], [1]]], 0
while pdeg(_rr1) >= 0 and pdeg(_rr1) > _kc:
    _qq, _rrm = pdivmod(_rr0, _rr1); _max_dqc = max(_max_dqc, pdeg(_qq)); _nqq = [(-x) % P for x in _qq]
    _Rmc = [[_Rmc[1][0], _Rmc[1][1]], [padd(_Rmc[0][0], pmul_e(_nqq, _Rmc[1][0])), padd(_Rmc[0][1], pmul_e(_nqq, _Rmc[1][1]))]]
    _rr0, _rr1 = _rr1, _rrm
_r0c_ex = padd(pmul_e(_Rmc[0][0], _rc0), pmul_e(_Rmc[0][1], _rc1))
_r0c_cy = padd(mul2(_Rmc[0][0], _rc0, _Mc), mul2(_Rmc[0][1], _rc1, _Mc))
assert _max_dqc == 1 and pdeg(_r0c_ex) == 2 * _Mc and _r0c_cy != _r0c_ex


# Executable checked ABORT guards (Stage D quotient deg <= 1; Stage E deg(h) <= 64, trials <= 512)
def checked_euclid_step(a, b):
    q, r = pdivmod(a, b)
    if pdeg(q) > 1:
        return "ABORT", None, None
    return "OK", q, r


def checked_stage_e_guard(h, max_deg=64):
    return "ABORT" if pdeg(h) > max_deg else "OK"


def checked_stage_e_trials(trials, max_trials=512):
    return "ABORT" if trials > max_trials else "OK"


assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 1])[0] == "ABORT"
assert checked_euclid_step([1, 0, 0, 0, 0, 1], [2, 0, 0, 0, 1])[0] == "OK"
assert checked_stage_e_guard([0] * 65 + [1]) == "ABORT"
assert checked_stage_e_guard([0] * 64 + [1]) == "OK"
assert checked_stage_e_trials(513) == "ABORT"
assert checked_stage_e_trials(512) == "OK"

# --- 6. Exact 73,738-Event LIFO TwoEndedArena Walk & Zero-Float Fraction Ledger ---
N_FULL = (1 << 32) * 3 * 257
BLK_TOP7 = (1 << 25) * 3 * 257
K_ROWS = 74
N_PRIME = K_ROWS * BLK_TOP7
B_N1 = 32 * N_PRIME
POOL_CAP = 4 * B_N1
SLAB_D = 1 << 36
CODE_REGS = 1 << 21
H_B = 3 * (1 << 31)
K_B = (M_DEG + 1 + H_B - 1) // H_B
N_B = K_B * H_B
ELL_C2N = (1 << 37) + (N_PRIME - M_DEG) + 1
N_NEWTON_BUF = 257 * (1 << 30)
J_MAX = 39
DROP_FROM_R0 = 38
DROP_FROM_R1 = 39
assert (P * P - 1) % (2 * N_FULL) == 0 and N_PRIME >= M_DEG + 1 and N_B >= M_DEG + 1
assert K_B == 297 and ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P * P - 1) % N_NEWTON_BUF == 0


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
ar.push_lo("B_cosets", 32 * N_B); ar.push_hi("G0_O1", 32 * N_FULL); ar.pop_lo("B_cosets")
ar.push_lo("G0_O2", 32 * N_FULL); ar.pop_lo("G0_O2")
ar.push_lo("G_O1p", B_N1); ar.pop_hi("G0_O1"); ar.push_hi("G_coeff", B_N1)
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
newton_peak = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.pop_lo("q0"); ar.push_lo("R_O1", B_N1); ar.push_hi("R_O2", B_N1)
stage_c_peak = ar.peak
ar.pop_hi("R_O2"); ar.pop_lo("R_O1"); ar.push_lo("outer_a", B_N1); ar.pop_hi("G_O2")

M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
# M-1: j=48 N/A (J_MAX=39 < 48); itemize all runtime tables inside 2 GiB SLAB_D reservation
assert J_MAX == 39 < 48 and all((M_of[jj] % 257 == 0 and (M_of[jj] // 257) == (1 << (jj - 10))) for jj in range(34, J_MAX + 1))
assert fp2_pow(Z257, 257) == (1, 0) and fp2_pow(fp2_mul(fp2_pow((W3, 0), 2), fp2_pow(Z257, 13)), 3 * 257) == (1, 0)
PFA768_TBL_B = 119_936
R257_KERNEL_B = 16_448
Z257_TBL_B = 257 * 64  # 16,448 B (odd factor 257 F_{p^2} roots; no factor 43 since J_MAX=39 < 42)
O2_UZ_BUF_B = 16_384   # power-of-two buffer covering 258 words = 8,256 B exact
PRIM_ROOTS_32_B = 32 * 32
J33_SPLIT_ROOTS_B = 4 * 32  # C33, C33_neg, I4, -I4
TBL_BYTES_ITEMIZED = PFA768_TBL_B + R257_KERNEL_B + Z257_TBL_B + O2_UZ_BUF_B + PRIM_ROOTS_32_B + J33_SPLIT_ROOTS_B
assert Z257_TBL_B == 16_448 and TBL_BYTES_ITEMIZED == 170_368 < (2 << 30)
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
assert SLAB_PEAK_J27 + 96 * 20 == 44_023_388_032 < SLAB_D
# m-1: verify j = 8..27 w/ 1D M1r2_t = 4*BM inside SLAB_D - TBL_BYTES_ITEMIZED
def run_sub_arena():
    ar_s = TwoEndedArena(SLAB_D - TBL_BYTES_ITEMIZED)
    spk = [0]
    def sim_s(j):
        if j <= 7: return
        BM = 32 * M_of[j]; fb = ar_s.lo_b + ar_s.hi_b
        sim_s(j - 1); ar_s.push_hi(f"s{j}_M1c", 4 * BM); ar_s.push_hi(f"s{j}_M1r0", 4 * BM); ar_s.push_hi(f"s{j}_M1r1", 4 * BM)
        ar_s.push_hi(f"s{j}_r", 6 * BM + 96); ar_s.push_hi(f"s{j}_M1r2_t", 4 * BM); ar_s.push_hi(f"s{j}_s", 3 * BM)
        spk[0] = max(spk[0], ar_s.lo_b + ar_s.hi_b)
        assert ((ar_s.lo_b + ar_s.hi_b) - fb - 96) // BM <= 30
        ar_s.pop_hi(f"s{j}_s"); ar_s.pop_hi(f"s{j}_M1r2_t")
        sim_s(j - 1); ar_s.push_lo(f"s{j}_M2c", 4 * BM); ar_s.push_lo(f"s{j}_M2r0", 4 * BM)
        ar_s.pop_hi(f"s{j}_r"); ar_s.push_hi(f"s{j}_Mo", 10 * BM)
        spk[0] = max(spk[0], ar_s.lo_b + ar_s.hi_b)
        ar_s.pop_hi(f"s{j}_Mo"); ar_s.pop_lo(f"s{j}_M2r0"); ar_s.pop_lo(f"s{j}_M2c")
        ar_s.pop_hi(f"s{j}_M1r1"); ar_s.pop_hi(f"s{j}_M1r0"); ar_s.pop_hi(f"s{j}_M1c")
    sim_s(18)  # full LIFO TwoEndedArena check j=8..18 (2,048 calls)
    assert ar_s.lo_b == 0 and ar_s.hi_b == 0
    return spk[0]
def _sub_pk_ind(jm):
    if jm <= 7: return 0
    BM = 32 * M_of[jm]; c = _sub_pk_ind(jm - 1)
    return max(c, 25 * BM + 96, 18 * BM + 96 + c, 30 * BM)
assert run_sub_arena() == _sub_pk_ind(18)
SUB_PK_M1R2 = _sub_pk_ind(27)
assert SUB_PK_M1R2 == 38_654_695_200 and SUB_PK_M1R2 + (2 << 30) == 40_802_178_848 < SLAB_D

d_peak = 0


def sim_D(j):
    global d_peak
    if j <= 27:
        return
    BM = 32 * M_of[j]
    keep_r0 = (j < DROP_FROM_R0)
    keep_r1 = (j < DROP_FROM_R1)
    frame_base = ar.lo_b + ar.hi_b
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if keep_r0:
        ar.push_hi(f"j{j}_M1r0", 4 * BM)
    if keep_r1:
        ar.push_hi(f"j{j}_M1r1", 4 * BM)
    ar.push_hi(f"j{j}_r", 6 * BM + 96)  # +3 words for exact CRT3 unwrap (r0[3M], r0[3M+1], r1[3M])
    if not keep_r0:
        ar.push_hi(f"j{j}_M1r0_t", 4 * BM)
    ar.push_hi(f"j{j}_M1r2_t", 4 * BM)  # m-1: 1D M1r2_t = 4*BM on hi for all j <= 39
    ar.push_hi(f"j{j}_s", 3 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b)
    assert ((ar.lo_b + ar.hi_b) - frame_base - 96) // BM <= 30
    ar.pop_hi(f"j{j}_s")
    ar.pop_hi(f"j{j}_M1r2_t")
    if not keep_r0:
        ar.pop_hi(f"j{j}_M1r0_t")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if keep_r0:
        ar.push_lo(f"j{j}_M2r0", 4 * BM)
    ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
    d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo")
    if keep_r0:
        ar.pop_lo(f"j{j}_M2r0")
    ar.pop_lo(f"j{j}_M2c")
    if keep_r1:
        ar.pop_hi(f"j{j}_M1r1")
    if keep_r0:
        ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")


sim_D(J_MAX)
# Explicit Wave-10 4-row CRT outer-loop arena at j=39 (top-down chunk order: out_in holds chunk safely, zero out_ov needed):
# w=0 (n_ch=5, static 2*B_N1): MUST stream all 4 rows with out_M_coeff=8*BM_39 strictly on hi (26*BM_39 = 96.8468%)!
BM39 = 32 * M_of[J_MAX]
ar.push_hi("out_M_coeff", 8 * BM39)
ar.push_hi("out_in", 4 * BM39)
ar.push_hi("out_acc", 8 * BM39)
ar.push_hi("out_row", 4 * BM39)
ar.push_hi("out_ch_row", 2 * BM39)
OUT_PK_W0 = ar.lo_b + ar.hi_b
d_peak = max(d_peak, OUT_PK_W0)
ar.pop_hi("out_ch_row"); ar.pop_hi("out_row"); ar.pop_hi("out_acc"); ar.pop_hi("out_in"); ar.pop_hi("out_M_coeff")
ar.pop_lo("outer_a"); ar.pop_lo("G_O1p")
assert ar.lo_b == 0 and ar.hi_b == 0
# Assert un-streamed 4-row cache at w=0 (30*BM_39 = 104.0541%) and lo-pinned (38*BM_39 = 118.4685%) BOTH OOM POOL_CAP!
OUT_PK_UNSTREAMED = 2 * B_N1 + 30 * BM39
OUT_PK_LO_PIN = 2 * B_N1 + 38 * BM39
assert OUT_PK_UNSTREAMED == 254_979_323_461_632 > POOL_CAP
assert OUT_PK_LO_PIN == 290_301_134_503_936 > POOL_CAP
assert OUT_PK_W0 == 2 * B_N1 + 26 * BM39 == 237_318_417_940_480 <= POOL_CAP
# w=1..4 (n_ch=4,3,2,1): compact (a, b) to 32*(deg_w+2) each on lo (4*deg copy ops billed) so all 4 rows (16*BM_39) fit!
_k39_a = (1 << (J_MAX - 1)) - 2
_deg_w = M_DEG - _k39_a + 1
_w14_pks = []
for _wi in range(1, 5):
    _arw = TwoEndedArena(POOL_CAP)
    _arw.push_lo("a_w", 32 * (_deg_w + 2))
    _arw.push_lo("b_w", 32 * (_deg_w + 2))
    _arw.push_lo("out_M_ntt", 16 * BM39)
    _arw.push_hi("out_M_coeff", 8 * BM39)
    _arw.push_hi("out_fold", 2 * BM39)
    _pre_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_fold"); _arw.pop_hi("out_M_coeff")
    _arw.push_hi("out_in", 4 * BM39)
    _arw.push_hi("out_acc", 8 * BM39)
    _arw.push_hi("out_row", 2 * BM39)
    _app_pk = _arw.lo_b + _arw.hi_b
    _arw.pop_hi("out_row"); _arw.pop_hi("out_acc"); _arw.pop_hi("out_in")
    _arw.pop_lo("out_M_ntt"); _arw.pop_lo("b_w"); _arw.pop_lo("a_w")
    assert _arw.lo_b == 0 and _arw.hi_b == 0 and _pre_pk <= POOL_CAP and _app_pk <= POOL_CAP
    _w14_pks.append((_pre_pk, _app_pk))
    _deg_w -= _k39_a
OUT_PK_W1 = _w14_pks[0][1]
assert OUT_PK_W1 == 236_934_917_864_512 <= POOL_CAP
OUT_PK = max(OUT_PK_W0, max(p for pair in _w14_pks for p in pair))
assert OUT_PK == OUT_PK_W0 == 237_318_417_940_480 < stage_c_peak == POOL_CAP
assert 2 * B_N1 + 30 * 32 * M_of[38] == 188_750_927_757_312 < POOL_CAP

# Single-buffer streamed re-transform counter-check for j >= 38 (M2r0 + one 4*BM buffer in Mo)
ar_sb = TwoEndedArena(POOL_CAP)
ar_sb.push_lo("G_O1p", B_N1); ar_sb.push_lo("outer_a", B_N1)
d_peak_sb = 0


def sim_D_sb(j):
    global d_peak_sb
    if j <= 27:
        return
    BM = 32 * M_of[j]
    keep_r0 = (j < DROP_FROM_R0)
    keep_r1 = (j < DROP_FROM_R1)
    sim_D_sb(j - 1); ar_sb.push_hi(f"j{j}_M1c", 4 * BM)
    if keep_r0:
        ar_sb.push_hi(f"j{j}_M1r0", 4 * BM)
    if keep_r1:
        ar_sb.push_hi(f"j{j}_M1r1", 4 * BM)
    ar_sb.push_hi(f"j{j}_r", 6 * BM + 96)  # +3 words for exact CRT3 unwrap (r0[3M], r0[3M+1], r1[3M])
    if not keep_r0:
        ar_sb.push_hi(f"j{j}_M1r0_t", 4 * BM)
    ar_sb.push_hi(f"j{j}_M1r2_t", 4 * BM)  # m-1: 1D M1r2_t = 4*BM on hi for all j <= 39
    ar_sb.push_hi(f"j{j}_s", 3 * BM)
    d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b); ar_sb.pop_hi(f"j{j}_s")
    ar_sb.pop_hi(f"j{j}_M1r2_t")
    if not keep_r0:
        ar_sb.pop_hi(f"j{j}_M1r0_t")
    sim_D_sb(j - 1); ar_sb.push_lo(f"j{j}_M2c", 4 * BM)
    ar_sb.push_lo(f"j{j}_M2r0", 4 * BM)
    ar_sb.pop_hi(f"j{j}_r"); ar_sb.push_hi(f"j{j}_Mo", 10 * BM)
    if not keep_r0:
        ar_sb.push_hi(f"j{j}_M1_ret", 4 * BM)
    d_peak_sb = max(d_peak_sb, ar_sb.lo_b + ar_sb.hi_b)
    if not keep_r0:
        ar_sb.pop_hi(f"j{j}_M1_ret")
    ar_sb.pop_hi(f"j{j}_Mo")
    ar_sb.pop_lo(f"j{j}_M2r0")
    ar_sb.pop_lo(f"j{j}_M2c")
    if keep_r1:
        ar_sb.pop_hi(f"j{j}_M1r1")
    if keep_r0:
        ar_sb.pop_hi(f"j{j}_M1r0")
    ar_sb.pop_hi(f"j{j}_M1c")


sim_D_sb(J_MAX)
ar_sb.pop_lo("outer_a"); ar_sb.pop_lo("G_O1p")
assert ar_sb.lo_b == 0 and ar_sb.hi_b == 0
assert d_peak_sb == 237_318_417_940_480 and POOL_CAP - d_peak_sb == 7_726_646_165_504

# Exact zero-float Fraction ledger with OB_CONST = 2*(2^k-1)+15, loop_ctrl (+cnt), and k=7 K7_SLICE_EXTRA * cnt
OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
K7_SLICE_EXTRA = 4


def loop_ctrl(cnt):
    # Charge 1 explicit base-pointer advance op per streamed slice (+cnt)
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt


assert loop_ctrl(771) == 1073 and loop_ctrl(257) == 361 and loop_ctrl(2) == 13


def col_pass_ops(k, nb, cnt):
    # K7_SLICE_EXTRA = 4 is charged literally per slice (* cnt)
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + (K7_SLICE_EXTRA * cnt if k == 7 else 0)) + 2


def ceil_frac(fr):
    return (fr.numerator + fr.denominator - 1) // fr.denominator


def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num:
        a += 1
    return a


def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)


@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, kmax=6):
    if a == 0:
        return Fraction(0)
    return min(pass_pw(k, a, cnt) + honest_ob(a - k, cnt, kmax) for k in range(1, min(a, kmax) + 1))


# Verify zero-table online DIF ob64 (N=1024, k=6) and 1-scratch ob128 (N=2048, k=7) bit-exact
w1024 = prim_fp(1024); x1024 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(1024)]
a_ob = list(x1024); tw_r = [1] * 6; st_r = [pow(w1024, 1 << ll, P) for ll in range(6)]
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(64)]
    for ll in range(6):
        hh = 32 >> ll; wk_s = pow(w1024, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 64, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                rg[gg + kk], rg[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wk_s) % P
    for uu in range(64):
        a_ob[bb + uu * 16] = rg[uu]
    for ll in range(6):
        tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x1024); lg_o = 1024
for _ in range(6):
    hh = lg_o >> 1; wl_o = pow(w1024, 1024 // lg_o, P)
    for gg in range(0, 1024, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob
# Streamed ob128 (k=7, 1-scratch write ordering: t = u - v; u = u + v; v = t * ww) at N=2048
w2048 = prim_fp(2048); x2048 = [(7919 * ii * ii + 101 * ii + 13) % P for ii in range(2048)]
a128 = list(x2048); tw7 = [1] * 7; st7 = [pow(w2048, 1 << ll, P) for ll in range(7)]
_tw7_muls = 0
for bb in range(16):
    tw_tbl = []
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw7[ll]
        row_tw = [ww]
        for _kk in range(1, hh):
            ww = (ww * wk_s) % P; row_tw.append(ww); _tw7_muls += 1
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
    for uu in range(128):
        a128[bb + uu * 16] = rg[uu]
    for ll in range(7):
        tw7[ll] = (tw7[ll] * st7[ll]) % P; _tw7_muls += 1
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
assert a128 == ref128 and _tw7_muls == 16 * 127
assert all(((1 << kk) - 1) + 4 * kk <= OB_CONST[kk] for kk in range(1, 8))
# Register-cap gates for k=7 streamed vs k=7 cnt=2
assert 128 + 127 + 1 == 256 <= 256 and 21 + 127 + 2 == 150 <= 256
assert 2 * 128 + 127 + 1 == 384 > 256

ODD_VEC_FULL = 128 * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
ODD_VEC_PRIME = K_ROWS * (1 << 25) * (3 * RADER257_VEC + 257 * DFT3_VEC) + 1024
MID25_1DIR_PER_ARR = ceil_frac((1 << 25) * 771 * honest_ob(25, 771, 7))
MID24_1DIR_PER_ARR = 2 * ceil_frac((1 << 24) * 771 * honest_ob(24, 771, 7))
assert honest_ob(25, 771, 7) < honest_ob(25, 771, 6)
assert honest_ob(24, 771, 7) == honest_ob(24, 771, 6)
O2_COMB_FULL = 7 * N_FULL
O2_COMB_PRIME = 7 * N_PRIME
TOP7_FULL_O1_TO_O2 = BLK_TOP7 * (128 + 128 + 1344 + 128 + 1344 + 24) + 1024
TOP7_FULL_FWD_O1 = BLK_TOP7 * (128 + 128 + 1344 + 24) + 1024
TOP7_PRIME_O1_TO_O2 = BLK_TOP7 * (2 * K_ROWS + OP_I1_CHARGED + OP_F2 + 20) + 1024
TOP7_PRIME_O2_TO_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I2_CHARGED + OP_F1 + 20) + 1024
TOP7_PRIME_INV_O1 = BLK_TOP7 * (2 * K_ROWS + OP_I1_CHARGED + 20) + 1024
TOP7_PRIME_FWD_O1 = BLK_TOP7 * (2 * K_ROWS + OP_F1 + 20) + 1024
EXT_FULL_O1_TO_O2 = 2 * ODD_VEC_FULL + 128 * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_FULL_O1_TO_O2 + O2_COMB_FULL + 2 * N_FULL
EXT_PRIME_O1_TO_O2 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O1_TO_O2 + O2_COMB_PRIME + 2 * N_PRIME
EXT_PRIME_O2_TO_O1 = 2 * ODD_VEC_PRIME + K_ROWS * (MID25_1DIR_PER_ARR + MID24_1DIR_PER_ARR) + TOP7_PRIME_O2_TO_O1 + O2_COMB_PRIME + 2 * N_PRIME

# Stage B inverse real 3*2^31 NTT: exclude cnt=3 (3*64+63+2=257 > 256); keep conservative B_NTT_PW = 84 (derived 81)
assert 3 * 64 + 63 + 2 == 257 > 256
assert 2 * 64 + 63 + 2 == 193 <= 256 and 2 * 32 + 31 + 2 == 97 <= 256
assert 2 * 64 + 18 + 3 == 149 <= 256 and 2 * 64 + 63 + 18 == 209 <= 256
assert 1 * 64 + 63 + 2 == 129 <= 256 and 1 * 32 + 31 + 2 == 65 <= 256
assert 3 + 2 + 3 == 8 <= 256
B_NTT_PW_DERIVED = ceil_frac((296 * honest_ob(31, 2, 6) + honest_ob(31, 1, 6)) / 297 + 5 + 2)
B_NTT_PW = 84
assert B_NTT_PW_DERIVED == 81 <= B_NTT_PW
B_NTT_PW_B1 = ceil_frac(honest_ob(31, 1, 6) + 5 + 2)
assert B_NTT_PW_B1 == 95
B_EVAL = N_B * (2 * (281 + L_CONST_LOADS + 30) + 12) + 10**9
B_INTERP = N_B * (B_NTT_PW + B_INTERP_OP) + 10**9
B_FWD_O1 = ODD_VEC_FULL + 128 * MID25_1DIR_PER_ARR + TOP7_FULL_FWD_O1 + 2 * N_FULL
ROW_B = B_EVAL + B_INTERP + B_FWD_O1

C_GRAEFFE = 31 * (12 * N_FULL + EXT_FULL_O1_TO_O2) + (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1) + 10**11


# M-1 cleanliness gate: OB_PER_POS carries ZERO -(2^kl - 1)/2^kl trivial-twiddle discount
assert all(OB_PER_POS[k] == 3 * k * (1 << (k - 1)) + 2 * (1 << k) for k in range(1, 8))

def c_row(M, cnt_ovr=None, kmax_ovr=None):
    h257 = (M % 257 == 0); p2 = M // 257 if h257 else M; a = p2.bit_length() - 1; ar2 = min(a, 32)
    cnt = cnt_ovr if cnt_ovr is not None else (257 if h257 else 2)
    if cnt_ovr is None:
        assert cnt == 2 if not h257 else (cnt == 257 and cnt <= min(1024, 2 * 257))
    km = kmax_ovr if kmax_ovr is not None else (7 if (h257 or cnt == 1) else 6)
    assert not (cnt >= 2 and not h257 and km >= 7)
    pw_ob = honest_ob(ar2, cnt, km)
    assert pw_ob >= Fraction(3 * ar2, 2) + 2 * ((ar2 + km - 1) // km)
    pw_fl = pw_ob + (Fraction(7) if (not h257 and a == 31) else Fraction(0)) + (ODD_C[257] if h257 else Fraction(0)) + Fraction(2)
    return ceil_frac(M * pw_fl)


newton_ops, s_n = 0, ELL_C2N
while s_n > 256:
    k_n = (s_n + 1) // 2; need_n = s_n + k_n
    ee = ceil_log2_frac(need_n, 257); N_e = 257 * (1 << ee)
    assert N_e >= need_n and (P * P - 1) % N_e == 0
    newton_ops += 5 * c_row(N_e) + 40 * N_e
    s_n = k_n
newton_ops += 256 * 256 * 4
N_TERMS = (ELL_C2N + BLK_TOP7 - 1) // BLK_TOP7
assert N_TERMS == 6
FWD_PRIME = ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_FWD_O1
C_STEP1_C2N = newton_ops + N_TERMS * 4 * ELL_C2N + FWD_PRIME + 2 * EXT_PRIME_O1_TO_O2 + 10 * N_PRIME + 2 * 10**12
SQ_B0 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 30 * N_PRIME
SQ_B1 = EXT_PRIME_O1_TO_O2 + EXT_PRIME_O2_TO_O1 + 40 * N_PRIME
C_LOOP = 140 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_PRIME_O1_TO_O2 + 20 * N_PRIME + 2 * (ODD_VEC_PRIME + K_ROWS * MID25_1DIR_PER_ARR + TOP7_PRIME_INV_O1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP


# Explicit linear budgets (moller3 + 2row_top + 4-row outer CRT): ALL 12 constants are _OpC-checked below!
T1_LIN_R = 116
T2_LIN_R = 84
OUT_LIN_R = 120
T1_LIN_H = 160
T2_LIN_H = 144
OUT_LIN_H = 162
RO_FOLD_4R = 72
RO_FOLD_2R = 36
OUT_2ROW_TOP_R = 76
OUT_2ROW_TOP_H = 104
OUT_LIN_4R_R = 152
OUT_LIN_4R_H = 212

_NEG_I4 = (-I4) % P
def _fp2_add_h(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def _fp2_m3(a, b, op):
    p1 = op.m(a[0], b[0]); p2 = op.m(a[1], b[1]); p3 = op.m(op.a(a[0], a[1]), op.a(b[0], b[1]))
    return op.a(p1, op.m(BETA, p2)), op.s(op.s(p3, p1), p2)
def _fp2_m4(a, b, op):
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
    assert len(p) <= 4 * Mlen + 1
    pp = p + [0] * max(0, 4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3)
        r0[kk] = op.a(e, o); r1[kk] = op.s(e, o)
        r2[kk] = op.a(op.s(a0, a2), op.m(i4v, op.s(a1, a3))); op.st += 3
    if len(p) == 4 * Mlen + 1:
        op.ld += 1; a4 = p[4 * Mlen]  # X^{4M} == 1 mod (X^M-1), (X^M+1), (X^M-i)
        r0[0] = op.a(r0[0], a4); r1[0] = op.a(r1[0], a4); r2[0] = op.a(r2[0], a4)
    return r0, r1, r2
def _unwrap_crt3_3c_op(op):
    # Exact O(1) 3-coeff CRT3 unwrap (r0: X^{3M}, X^{3M+1}; r1: X^{3M}): 59 ops (+3 branch ctrl = 62)
    op.ld += 19
    p0_0 = op.a(op.m(1, 2), op.m(3, 4))
    p0_1 = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
    p1_0 = op.a(op.m(9, 2), op.m(10, 4))
    c0_0 = op.m(I4, op.s(11, p0_0)); c0_1 = op.m(I4, op.s(12, p0_1)); c1_0 = op.m(I4, op.s(13, p1_0))
    ic00 = op.m(I4, c0_0); _ = op.s(14, c0_0); _ = op.s(15, ic00)  # r0_m3[0] = p0_0 directly
    ic01 = op.m(I4, c0_1); _ = op.s(16, c0_1); _ = op.s(17, ic01)  # r0_m3[1] = p0_1 directly
    ic10 = op.m(I4, c1_0); _ = op.s(18, c1_0); _ = op.s(19, ic10)  # r1_m3[0] = p1_0 directly
    op.st += 12; op.ctrl += 3
def _deg1_divmod_qr1_op(r0, r1, R1, op):
    dr0, dr1 = pdeg(r0), pdeg(r1)
    assert dr0 == dr1 + 1
    op.ld += 2; op.mul += _pow_ops(P - 2); op.ctrl += 1
    inv_l = inv_mod(r1[dr1])
    op.ld += 2
    q1 = op.m(r0[dr0], inv_l)
    prev_b = r1[dr1 - 1]
    q0 = op.m(op.s(r0[dr1], op.m(q1, prev_b)), inv_l)
    op.st += 2
    rem = [0] * dr1
    for i in range(dr1 - 1, -1, -1):
        op.ld += 1; cur_b = prev_b
        if i > 0: op.ld += 1; prev_b = r1[i - 1]
        else: prev_b = 0
        t = op.s(r0[i], op.m(q0, cur_b))
        rem[i] = op.s(t, op.m(q1, prev_b)) if i > 0 else t
        op.st += 1
    op.ctrl += dr1
    nq0, nq1 = op.s(0, q0), op.s(0, q1); op.ctrl += 2
    new_r1 = []
    for jj in (0, 1):
        u, v = R1[0][jj], R1[1][jj]; ln = max(len(u), len(v) + 1); out = [0] * ln; pv = 0
        for kk in range(ln):
            uk = u[kk] if kk < len(u) else 0; vk = v[kk] if kk < len(v) else 0
            op.ld += 2
            t = op.a(uk, op.m(nq0, vk)) if kk < len(v) else uk
            out[kk] = op.a(t, op.m(nq1, pv)) if kk > 0 else t
            pv = vk; op.st += 1
        op.ctrl += ln
        new_r1.append(ptrim(out))
    return [q0, q1], ptrim(rem), [[R1[1][0], R1[1][1]], new_r1]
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
def _pmul_lin(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for ii, xx in enumerate(a):
        if xx:
            for jj, yy in enumerate(b): o[ii + jj] = (o[ii + jj] + xx * yy) % P
    return o

_Mm_r = 32; _wMr = prim_fp(_Mm_r); _wMri = inv_mod(_wMr); _iMr = inv_mod(_Mm_r)
_g0_map = {1: 1, P - 1: prim_fp(2 * _Mm_r), I4: prim_fp(4 * _Mm_r), _NEG_I4: inv_mod(prim_fp(4 * _Mm_r))}
def _fwd_1dr(poly, g):
    g0 = _g0_map[g]; assert pow(g0, _Mm_r, P) == g
    pp = poly + [0] * (_Mm_r - len(poly))
    return [sum((pp[s] * pow(g0, s, P) % P) * pow(_wMr, (s * kk) % _Mm_r, P) for s in range(_Mm_r)) % P for kk in range(_Mm_r)]
def _inv_1dr(spec, g, sc):
    g0 = _g0_map[g]
    return [(sum(spec[kk] * pow(_wMri, (s * kk) % _Mm_r, P) for kk in range(_Mm_r)) * _iMr * pow(g0, P - 1 - s, P) * sc) % P for s in range(_Mm_r)]

_rl = random.Random(1204)
_M1_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
# 1D Real moller3 t1 (fold3_4m incl. len=4M+1 bit-exact + matvec + CRT3 + 3-coeff O(1) unwrap + 8*M permute), t2, out
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_ap41 = [_rl.randrange(P) for _ in range(4 * _Mm_r + 1)]; _bp41 = [_rl.randrange(P) for _ in range(4 * _Mm_r + 1)]
_af41 = _fold3_4m_op(_ap41, _op_rt1, _Mm_r, I4); _bf41 = _fold3_4m_op(_bp41, _op_rt1, _Mm_r, I4)
assert _af41 == _fold3_4m_exact(_ap41, _Mm_r, I4) and _bf41 == _fold3_4m_exact(_bp41, _Mm_r, I4)
# Bit-exact verification of _fold3_4m_op mod (X^M-1, X^M+1, X^M-i) at len=4*M+1
for _ri_f, _al_f in enumerate((1, P - 1, I4)):
    _ref_f = [0] * _Mm_r; _apow = 1
    for _ii_f, _cv_f in enumerate(_ap41):
        _rr_f = _ii_f % _Mm_r
        if _rr_f == 0 and _ii_f > 0: _apow = (_apow * _al_f) % P
        _ref_f[_rr_f] = (_ref_f[_rr_f] + _cv_f * _apow) % P
    assert _af41[_ri_f] == _ref_f
for _ in range(3 * _Mm_r):
    _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(6, 4)); _op_rt1.st += 2
for _ in range(2 * _Mm_r):
    _op_rt1.ld += 3; _s = _op_rt1.a(1, 2); _c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(_c1, _c1)
    _d = _op_rt1.s(3, _op_rt1.m(I4, _c1)); _ = _op_rt1.a(_s, _d); _ = _op_rt1.s(_s, _d); _op_rt1.st += 3
_op_u3 = _OpC(); _unwrap_crt3_3c_op(_op_u3)
assert _op_u3.tot() == 62 and _op_u3.ctrl == 3  # 59 core ops + 3 branch ctrls
_unwrap_crt3_3c_op(_op_rt1)
# _OpC-metered deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 bit-exact check (<= 64*M at M = 32, 64, 128, 256)
_dq_met = {}
for _Mdq in (32, 64, 128, 256):
    _op_dq = _OpC()
    _r0dq = [_rl.randrange(P) for _ in range(3 * _Mdq + 2)]
    _r1dq = [_rl.randrange(P) for _ in range(3 * _Mdq + 1)]
    _R1dq = [[[_rl.randrange(P) for _ in range(_Mdq)] for _ in range(2)] for _ in range(2)]
    _qg, _remg, _Rng = _deg1_divmod_qr1_op(_r0dq, _r1dq, _R1dq, _op_dq)
    _qref, _remref = pdivmod(_r0dq, _r1dq)
    assert _qg == _qref and _remg == _remref
    _nqref = [(-x) % P for x in _qref]
    for _jj in (0, 1):
        assert _Rng[1][_jj] == padd(_R1dq[0][_jj], pmul_e(_nqref, _R1dq[1][_jj]))
    assert _op_dq.mul >= 330 + 10 * _Mdq and _op_dq.tot() <= 64 * _Mdq
    _dq_met[_Mdq] = _op_dq.tot()
assert _dq_met[32] == 1630 and _dq_met[64] == 2910 and _dq_met[128] == 5470 and _dq_met[256] == 10590
assert 40 * _M_OF_FULL[39] + 350 <= 32 * (1 << 38)
_op_ro3 = _OpC(); _op_ro3.lc("I4")
_afr, _bfr = _fold3_2m_op(_a_r, _op_ro3, _Mm_r, I4), _fold3_2m_op(_b_r, _op_ro3, _Mm_r, I4); _r1d_t1 = []
for _ri, (_g, _sc) in enumerate(zip((1, P - 1, I4), (inv_mod(4), inv_mod(4), INV2))):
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
        d = _op_ro3.s(r2[kk], _op_ro3.m(I4, c1)); o[kk] = _op_ro3.a(s, d); o[_Mm_r + kk] = o1; o[2 * _Mm_r + kk] = _op_ro3.s(s, d); _op_ro3.st += 3
    _p0, _p1 = _pmul_lin(_M1_r[_pi][0], _a_r), _pmul_lin(_M1_r[_pi][1], _b_r)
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
    _r1d_t2.append([[_inv_1dr(_oe[rr][cc], _g, INV2) for cc in range(2)] for rr in range(2)])
for rr in range(2):
    for cc in range(2):
        _o2 = [0] * (2 * _Mm_r)
        for kk in range(_Mm_r):
            _op_rt2.ld += 2; _o2[kk] = _op_rt2.a(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _o2[_Mm_r + kk] = _op_rt2.s(_r1d_t2[0][rr][cc][kk], _r1d_t2[1][rr][cc][kk]); _op_rt2.st += 2
        _pa, _pb = _pmul_lin(_M2_r[rr][0], _M1_r[0][cc]), _pmul_lin(_M2_r[rr][1], _M1_r[1][cc])
        assert _o2 == [((_pa[kk] if kk < len(_pa) else 0) + (_pb[kk] if kk < len(_pb) else 0)) % P for kk in range(2 * _Mm_r)]
assert _op_rt1.tot() + 8 * _Mm_r <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + 8 * _Mm_r <= T2_LIN_R * _Mm_r
assert _op_ro3.tot() + _op_rov.tot() <= OUT_LIN_R * _Mm_r

# 1D Hermitian worst-case M=86 (3m and 4m) for moller3 t1, t2, out
_Mh_lin = 86; _h_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, I4)
    _fold3_4m_op([1] * (4 * _Mh_lin + 1), _oh1, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh_lin):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _unwrap_crt3_3c_op(_oh1)
    _oho = _OpC(); _oho.lc("I4"); _oho.lc("BETA")
    _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, I4); _fold3_2m_op([1] * (2 * _Mh_lin), _oho, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oho.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oho); _t01 = _mfn((7, 8), (3, 4), _oho); _ = (_oho.a(_t00[0], _t01[0]), _oho.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oho); _t11 = _mfn((11, 12), (3, 4), _oho); _ = (_oho.a(_t10[0], _t11[0]), _oho.a(_t10[1], _t11[1]))
        _oho.st += 4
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
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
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
_Ro_f = [[_fold4_op(_Ro_r[rr][cc], _op_rf4, _Mm_r, I4) for cc in range(2)] for rr in range(2)]
assert _op_rf4.tot() <= RO_FOLD_4R * _Mm_r
_op_o4r = _OpC(); _op_o4r.lc("I4"); _op_o4r.lc("-I4")
_af4 = _fold4_op(_ach_r, _op_o4r, _Mm_r, I4); _bf4 = _fold4_op(_bch_r, _op_o4r, _Mm_r, I4)
_o4_rows = []
for _ri, _g in enumerate((1, P - 1, I4, _NEG_I4)):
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
    _p0, _p1 = _pmul_lin(_Ro_r[_pi_out][0], _ach_r), _pmul_lin(_Ro_r[_pi_out][1], _bch_r)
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
        _t10 = _mfn((9, 10), (1, 2), _oo); _t11 = _mfn((11, 12), (3, 4), _oo); _ = (_oo.a(_t10[0], _t11[0]), _oo.a(_t10[1], _t11[1]))
        _oo.st += 4
    _dummy_rows = [[[_rl.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(4)]
    _crt4_2p(_dummy_rows, _oo, _Mh_lin, _NEG_I4)
    for _ in range(2 * 4 * _Mh_lin): _oo.ld += 2; _ = _oo.a(1, 2); _oo.st += 1
    assert _oo.tot() <= OUT_LIN_4R_H * _Mh_lin
    _o4h_met[_lbl] = round(_oo.tot() / _Mh_lin, 3)

# Bit-exact 4-row Hermitian CRT check (M=258 = 2*3*43 over F_{p^2})
def _prim_fp2_h(n):
    for a0 in range(1, 80):
        z = fp2_pow((a0, 1), (P * P - 1) // n)
        if z != (1, 0) and fp2_pow(z, n) == (1, 0) and all(fp2_pow(z, n // f) != (1, 0) for f in (2, 3, 7, 43) if n % f == 0):
            return z
    raise RuntimeError(n)
_M_h4 = 258
_w_r4 = prim_fp(8); _z_odd_h = fp2_mul((W3, 0), _prim_fp2_h(43))
def _roots_h4(alpha):
    b = {1: 1, P - 1: I4, I4: _w_r4, _NEG_I4: pow(_w_r4, 3, P)}[alpha]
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
        for ix in range(MM): acc = _fp2_add_h(acc, fp2_mul(vals[ix], r_pow[ix])); r_pow[ix] = fp2_mul(r_pow[ix], r_inv[ix])
        assert acc[1] == 0; res.append((acc[0] * inv_4M) % P)
    return res
_Ro_h = [[[_rl.randrange(P) for _ in range(2 * _M_h4 - 2)] for _ in range(2)] for _ in range(2)]
_ah_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]; _bh_h = [_rl.randrange(P) for _ in range(2 * _M_h4 - 2)]
_op_hd = _OpC()
_Rf_h = [[_fold4_op(_Ro_h[rr][cc], _op_hd, _M_h4, I4) for cc in range(2)] for rr in range(2)]
_afh, _bfh = _fold4_op(_ah_h, _op_hd, _M_h4, I4), _fold4_op(_bh_h, _op_hd, _M_h4, I4)
_o4h_rows = []
for _ri, _al in enumerate((1, P - 1, I4, _NEG_I4)):
    _rts = _roots_h4(_al)
    _me = [[_eval_on_h4(_Rf_h[rr][cc][_ri], _rts) for cc in range(2)] for rr in range(2)]
    _ae, _be = _eval_on_h4(_afh[_ri], _rts), _eval_on_h4(_bfh[_ri], _rts)
    _o0 = [_fp2_add_h(fp2_mul(_me[0][0][kk], _ae[kk]), fp2_mul(_me[0][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o1 = [_fp2_add_h(fp2_mul(_me[1][0][kk], _ae[kk]), fp2_mul(_me[1][1][kk], _be[kk])) for kk in range(_M_h4)]
    _o4h_rows.append((_interp_h4(_o0, _rts, inv_mod(4 * _M_h4)), _interp_h4(_o1, _rts, inv_mod(4 * _M_h4))))
_o4h_got = _crt4_2p(_o4h_rows, _op_hd, _M_h4, _NEG_I4)
for _pi_out in range(2):
    _p0, _p1 = _pmul_lin(_Ro_h[_pi_out][0], _ah_h), _pmul_lin(_Ro_h[_pi_out][1], _bh_h)
    assert len(_p0) == 4 * _M_h4 - 5 < 4 * _M_h4
    assert _o4h_got[_pi_out] == [((_p0[kk] if kk < len(_p0) else 0) + (_p1[kk] if kk < len(_p1) else 0)) % P for kk in range(4 * _M_h4)]

# B-1 (Wave-11b): Unfused in-place NTT-domain q_hat update of R1q[1][0..1] + midQ-only metering
# Active regimes in r=12: 1D Real (j=8..32) & 1D Herm 4m/3m (j=33..39). 2D_fp is N/A (J_MAX=39 < 49).
def _meter_deg1_step(r0, r1, op):
    L = len(r1); op.ld += 4; iv = inv_mod(r1[-1]); op.mul += 381; op.ctrl += 1  # Fermat P-2 (381 >= 330)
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
        out[1][idx] = ptrim(nu)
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
    # Calls REAL Karatsuba _fp2_m3 (4 mul + 5 add = 9 ops) / _fp2_m4 (5 mul + 2 add = 7 ops): zero add undercount!
    mfn = _fp2_m3 if is_3m else _fp2_m4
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
    if _Mm_q >= 64: assert _op_mq_only.tot() + _ou1h3.tot() <= _lump_q + (T2_LIN_H - 136) * _Mm_q - 1
    _qhat_met[_Mm_q] = (_op_mq_only.tot(), _op_qmul_e.tot(), _ou1r.tot(), _ou1h4.tot(), _ou1h3.tot())
# Exhaustive per-level check across ALL j = 8..39 (incl. j=38 asym kr0=False/kr1=True & j=39 both-dropped)
for _jq in range(8, J_MAX + 1):
    _Mq = M_of[_jq]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j
    if _jq <= 32:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
assert (DROP_FROM_R0, DROP_FROM_R1) == (38, 39)
# Bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q
_R1f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_qq_b1 = [_rl.randrange(P), _rl.randrange(1, P)]; _nq_b1 = [(-_qq_b1[0]) % P, (-_qq_b1[1]) % P]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [padd(_R1f_r[0][0], pmul_e(_nq_b1, _R1f_r[1][0])), padd(_R1f_r[0][1], pmul_e(_nq_b1, _R1f_r[1][1]))]]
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
    _rt2_b1.append([[_inv_1dr([(_r2e_q[rr][0][kk] * _r1qe_q[0][cc][kk] + _r2e_q[rr][1][kk] * _r1qe_q[1][cc][kk]) % P for kk in range(_Mm_r)], _g_q, INV2) for cc in range(2)] for rr in range(2)])
assert _op_qh1r_chk.tot() == 26 * _Mm_r + 5
for rr in range(2):
    for cc in range(2):
        _o2_b1 = [(_rt2_b1[0][rr][cc][kk] + _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)] + [(_rt2_b1[0][rr][cc][kk] - _rt2_b1[1][rr][cc][kk]) % P for kk in range(_Mm_r)]
        _ref_b1 = padd(pmul_e(_R2f_r[rr][0], _R1q_b1_ref[0][cc]), pmul_e(_R2f_r[rr][1], _R1q_b1_ref[1][cc]))
        assert len(_ref_b1) == 2 * _Mm_r and _o2_b1 == _ref_b1
# Bit-exact check (1D Herm, M=86=2*43, r=0,1): unfused NTT-domain q_hat update + real _fp2_m4 / _fp2_m3
_z43_b1 = _prim_fp2_h(43); _zMh_b1 = fp2_mul((P - 1, 0), _z43_b1); _aMh_b1 = (I4, 0)
assert fp2_pow(_zMh_b1, _Mh_lin) == (1, 0) and fp2_pow(_aMh_b1, _Mh_lin) == (P - 1, 0)
_R1h_b1 = [[[_rl.randrange(P) for _ in range(_Mh_lin)] for _ in range(2)] for _ in range(2)]
_R1qh_b1 = padd(_R1h_b1[0][0], pmul_e(_nq_b1, _R1h_b1[1][0]))
assert len(_R1qh_b1) == _Mh_lin + 1
for _al_h in ((1, 0), _aMh_b1):
    for _kh in range(_Mh_lin // 2 + 1):
        _xk_h = fp2_mul(_al_h, fp2_pow(_zMh_b1, _kh))
        _qh_h = ((_nq_b1[0] + _nq_b1[1] * _xk_h[0]) % P, (_nq_b1[1] * _xk_h[1]) % P)
        _got_h = _fp2_add_h(peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_lin // 2): assert _got_h[1] == 0
        else: assert (_got_h[0], (-_got_h[1]) % P) == peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_lin - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_lin, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_lin, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_lin + 8 and _oh_qh3.tot() == 40 * _Mh_lin + 8

def _build_row_d(cnt_ovr=None, km_ovr=None):
    nd = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M = M_of[j]; is_r = (j <= 32)
        cM = c_row(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None, km_ovr)
        cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        ok = (j >= 9 and M_of[j - 1] * 2 == M)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        drop_r0 = (j >= DROP_FROM_R0); drop_r1 = (j >= DROP_FROM_R1)
        m1_r2 = (4 * cM if drop_r0 else 0) + (4 * cMt if drop_r1 else 0)
        m2_r2 = (4 * cM + 4 * cMt) if (drop_r0 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + (T2_LIN_R if is_r else T2_LIN_H) * M
        nd[j] = 2 * nd[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    n_win = n_ch_tot = 0; min_outer_hr = None
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nd[j]; L_lo = deg - 2 * k
        M = M_of[j]; is_r = (j <= 32)
        cM = c_row(M, (257 if M % 257 == 0 else cnt_ovr) if cnt_ovr is not None else None, km_ovr)
        cMt = cM + M
        OUTER_CAP = 4 * M
        n_ch = (L_lo + k - 1) // k if L_lo > 0 else 0
        for _ci in range(n_ch):
            ch_len = min(k, L_lo - _ci * k)
            assert ch_len > 0 and (k + ch_len - 1) <= OUTER_CAP, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={OUTER_CAP}"
            hr = OUTER_CAP - (k + ch_len - 1)
            min_outer_hr = hr if min_outer_hr is None else min(min_outer_hr, hr)
        top_cost = 4 * (cM + cMt) + (OUT_2ROW_TOP_R if is_r else OUT_2ROW_TOP_H) * M
        lin_4r = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
        if j == J_MAX and n_ch == 5:
            # w=0: un-shared 2row_top (4*(cM+cMt)+RO_FOLD_2R*M + top_cost) + streaming 26*BM_39 4-row chunks (0 cached rows)
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost + n_ch * (2 * 4 * (cM + 3 * cMt) + (RO_FOLD_4R + lin_4r) * M)
        elif j == J_MAX:
            # w=1..4: explicit 4*deg compaction + 4-row pre-tx + 2row_top reusing rows 0,1 + cached 4-row chunks (<=96.6903%)
            rd += 4 * deg + (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + lin_4r * M)
        elif L_lo > 0:
            rd += (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + lin_4r * M)
        else:
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost
        if L_lo > 0:
            n_win += 1; n_ch_tot += n_ch
        deg -= k
    rd += 64 * M_DEG
    return rd, nd, n_win, n_ch_tot, min_outer_hr


ROW_D, node_D, N_WIN_D, N_CH_D, MIN_OUTER_HR = _build_row_d(None, None)
ROW_D_CNT1_K7, _, _, _, _ = _build_row_d(1, 7)
ROW_D_CNT1_K6, _, _, _, _ = _build_row_d(1, 6)
assert (N_WIN_D, N_CH_D, MIN_OUTER_HR) == (53, 80, 5)
# MAJOR-A: Derived base-case j=7 receipt (64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]
# M-2: Quantified Schlupfzahli outer-window headroom walk across all 53 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias = M_DEG, 0, 0, 0
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_of[_sw_j] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_tot += 1; _sw_deg -= _sw_k
assert (_sw_tot, _sw_tight, _sw_alias) == (53, 39, 0) and _sw_tot == N_WIN_D

ROW_E = 10**11
ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (281 + L_CONST_LOADS + 30)) == 1_812_476_198_912 <= (1 << 31) * 900 < ROW_F
ROW_G = 6 * _pow_ops(INV5) + 12 + 2 * C_NORM + 10**6
assert _pow_ops(INV5) == 377
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

# Exact 80-digit Decimal + exact integer probability bounds
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_cnt1_k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_cnt1_k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
DELTA_INV_NUM = N_PRIME * (1 << 32) * M_DEG + 2 * M_DEG
assert DELTA_INV_NUM * (1 << 140) < P
delta_inv = Decimal(DELTA_INV_NUM) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
assert delta_inv < Decimal(2) ** Decimal(-140)
assert eps_coin < Decimal(2) ** Decimal(-64)
# Stage E CZ binomial tail for q = (P-1)/(2P): exact integer inequality (2^-242 margin!)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_BOUND = Decimal("0.3930")
Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - (Decimal(2) ** Decimal(-350))
assert Q_BOUND < Q_EXACT < Decimal("0.3935")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
# Stage F 2^32-th root lift check
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

T_CLAIM = "48.92438"
M_CLAIM = "47.80144"
NORM_CLAIM = "76.72582"
_claim_file = Path.cwd() / "claim.json"
assert _claim_file.is_file(), "claim.json missing"
_cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and str(_cl["memory_log2_bytes"]) == M_CLAIM
assert str(_cl["success_probability"]) == "0.39199"
assert N_PRIME == 1_914_414_563_328
assert (Decimal(N_PRIME) / Decimal(M_DEG + 1)).quantize(Decimal("0.000001")) == Decimal("1.003705")
assert 2 * 32 * N_FULL == 211_930_866_253_824 < POOL_CAP
assert POOL_CAP - 2 * 32 * N_FULL == 33_114_197_852_160
assert ROW_B == 2_455_454_366_424_320
assert B_EVAL == 1_637_878_188_395_008 and B_INTERP == 505_140_693_617_152 and B_FWD_O1 == 312_435_484_412_160
assert C_GRAEFFE == 21_025_780_322_625_172
assert C_STEP1_C2N == 1_206_357_993_308_042
assert newton_ops == 253_604_345_720_454
assert C_LOOP == 150_805_091_710_912_440
assert C_EXIT == 789_149_642_069_988
assert C_SETUP == 100_000_000_000
assert C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP == ROW_C == 173_826_479_668_915_642
assert ROW_D == 73_603_752_550_166_340
assert ROW_D_CNT1_K7 == 77_152_112_555_516_036
assert ROW_D_CNT1_K6 == 80_554_020_278_126_052
assert ROW_E == 100_000_000_000 and ROW_F == 2_000_000_000_000 and ROW_G == 1_003_210
assert ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G == N_MAX == 249_887_786_586_509_512
N_MAX_B1 = N_MAX + (B_NTT_PW_B1 - B_NTT_PW) * N_B
assert N_MAX_B1 == 249_908_834_073_743_560
t_raw_b1 = (Decimal(N_MAX_B1) / Decimal(C_NORM)).ln() / Decimal(2).ln()
assert Decimal(T_CLAIM) - t_raw_b1 > Decimal("0.0005")
assert POOL_CAP == 245045064105984 and SLAB_D == 68719476736 and CODE_REGS == 2097152
assert FOOTPRINT == 245113785679872
assert SLAB_PEAK_J27 == 44023386112
assert newton_peak == 144807593861792 and stage_c_peak == 245045064105984
assert d_peak == 237_318_417_940_480 and POOL_CAP - d_peak == 7_726_646_165_504
assert d_peak_sb == 237_318_417_940_480 and POOL_CAP - d_peak_sb == 7_726_646_165_504
assert ar.ev == 73738
assert node_D[31] == 24_945_415_977_952
assert node_D[32] == 52_549_693_669_344
assert node_D[33] == 111_612_203_008_992
assert node_D[34] == 237_823_851_633_704
assert node_D[35] == 500_101_789_377_072
assert node_D[36] == 1_049_950_426_957_792
assert node_D[37] == 2_201_071_902_819_968
assert node_D[38] == 4_652_508_288_726_376
assert node_D[39] == 9_872_114_863_597_924
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0006")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0005")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("76.72705")
# Straight-line CODE_REGS byte check (32 B/word: shared + 2x-inlined Rader-257 + 330w Fermat P-2 < 2,097,152 B)
_fermat_inv_w = _pow_ops(P - 2)
assert _fermat_inv_w == 330
_r257_code_words = (_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128))
_code_regs_est = 32 * (
    387 + 36 + L_CONST_LOADS + 42 + 256 + (281 + L_CONST_LOADS) + 1600 + 3200
    + (ops_comb + ops_unc) + _r257_code_words + _fermat_inv_w + 4096
)
_code_regs_inlined = _code_regs_est + 32 * _r257_code_words
assert _code_regs_est == 990_400 and _code_regs_inlined == 1_449_408
assert _code_regs_est < _code_regs_inlined < CODE_REGS
_exact_mgn = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
d_cnt1_k7 = t_cnt1_k7 - t_raw
cnt1_k7_raw = t_cnt1_k7 + m_raw - Decimal(20)
cnt1_k7_mgn = cnt1_k7_raw + _exact_mgn
d_cnt1_k6 = t_cnt1_k6 - t_raw
cnt1_k6_raw = t_cnt1_k6 + m_raw - Decimal(20)
cnt1_k6_mgn = cnt1_k6_raw + _exact_mgn
assert d_cnt1_k7.quantize(Decimal("0.00001")) == Decimal("0.02034")
assert cnt1_k7_mgn > Decimal("76.72705") and cnt1_k6_mgn > Decimal("76.72705")
print(f"CLAIM_SYNC_OK={_claim_file.name} N_MAX={N_MAX:,} t_raw={t_raw:.7f}<{T_CLAIM} mem={m_raw:.7f}<{M_CLAIM} norm={NORM_CLAIM} p_succ={p_succ_bound:.18f}>0.39199")
print(f"EXACT_MGN={_exact_mgn:.10f} T_MGN={Decimal(T_CLAIM)-t_raw:.7f} B1_MGN={Decimal(T_CLAIM)-t_raw_b1:.7f} M_MGN={Decimal(M_CLAIM)-m_raw:.7f}")
print(f"OUT_PK={OUT_PK:,} ({100*OUT_PK/POOL_CAP:.4f}%) OUT_PK_W1={OUT_PK_W1:,} ({100*OUT_PK_W1/POOL_CAP:.4f}%) UNSTREAMED={OUT_PK_UNSTREAMED:,} ({100*OUT_PK_UNSTREAMED/POOL_CAP:.4f}%) LO_PIN={OUT_PK_LO_PIN:,} ({100*OUT_PK_LO_PIN/POOL_CAP:.4f}%) EV={ar.ev}")
print(f"N_WIN={N_WIN_D} N_CH={N_CH_D} MIN_OUTER_HR={MIN_OUTER_HR}")
print(f"MOLLER3_T1_R={(_op_rt1.tot()+8*_Mm_r)/_Mm_r:.3f}<={T1_LIN_R} T2_R={(_op_rt2.tot()+8*_Mm_r)/_Mm_r:.3f}<={T2_LIN_R} OUT_R={(_op_ro3.tot()+_op_rov.tot())/_Mm_r:.3f}<={OUT_LIN_R}")
print(f"MOLLER3_H={_h_met} RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f}<={RO_FOLD_2R} TOP_R={_op_t2r.tot()/_Mm_r:.3f}<={OUT_2ROW_TOP_R} TOP_H={_t2h_met}")
print(f"RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f},{_op_rf4h.tot()/_Mh_lin:.3f})<={RO_FOLD_4R} OUT_4R_R={_op_o4r.tot()/_Mm_r:.3f}<={OUT_LIN_4R_R} OUT_4R_H={_o4h_met}")
print(f"RADER257_R=({_r257_f2.tot()},{_r257_i2.tot()})<={RADER257_VEC} DFT3=16 CODE_REGS=({_code_regs_est:,},{_code_regs_inlined:,})/{CODE_REGS:,} FERMAT_P2_B={32*_fermat_inv_w:,}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} TBL_BYTES={TBL_BYTES_ITEMIZED:,} SUB_PK_M1R2={SUB_PK_M1R2:,} SCHLUPFZAHLI=({_sw_tot},{_sw_tight},{_sw_alias})")
print(f"UNWRAP_3C_OPS={_op_u3.tot()} (59+3ctrl) UNWRAP_HITS={_unwrap_hits} MAX_DEPTH={max(dd for (_, dd) in _depths_seen)} DIVMOD_QR1={_dq_met}")
print(f"ROW_D_CNT1_K7={ROW_D_CNT1_K7} t_cnt1_k7={t_cnt1_k7:.7f} dt={d_cnt1_k7:.7f} raw={cnt1_k7_raw:.5f} mgn={cnt1_k7_mgn:.5f}")
print(f"ROW_D_CNT1_K6={ROW_D_CNT1_K6} t_cnt1_k6={t_cnt1_k6:.7f} dt={d_cnt1_k6:.7f} raw={cnt1_k6_raw:.5f} mgn={cnt1_k6_mgn:.5f}")
print(f"B_NTT_PW={B_NTT_PW} (derived={B_NTT_PW_DERIVED}) B_NTT_PW_B1={B_NTT_PW_B1} t_raw_b1={t_raw_b1:.7f}")
print(f"ALL r=12 R12 APPENDIX A CHECKS PASSED!")
```
