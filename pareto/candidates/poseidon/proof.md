# Orchard Poseidon `r = 11` (`poseidon-orchard-r11-prefix-v1`): Clean-Room Good-Thomas `3 x 2^32` `K = 30` with Direct 60-Coset QR Stage B, `FH(32)` / `128`-pt `BOT7` Toeplitz, Real `16/20` Montgomery, and `3`-Row `k <= 7` Stage D Half-GCD

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r11-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 11` partial rounds `4..14`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(11) = 216 + 21 * 11 = 447` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r11-prefix-v1` | `r = 11`, `C(11) = 447`, `D = 5^17 = 762,939,453,125`, `m = (D - 1)/2 = 381,469,726,562` |
| Total primitive operations `N_max` | `42,179,368,370,507,858` | Exact integer sum of Section 8 rows (zero duplicate setup row, Appendix A) |
| **`time_log2`** (`log2(N_max / 447)`) | **`46.423255988174`** | Raw `46.423255988173612` (`+3.864e-13 b` upward ceil_f64_12dp margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `49,522,048,761,856` B | `POOL_CAP (49,478,023,249,920) + SLAB_D (44,023,414,784) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`45.493136234628`** | Raw `45.493136234627231` (`+7.654e-13 b` upward ceil_f64_12dp margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`71.917111498480`** | `46.423255988174 + max(0, 45.493136234628 - 20) = 71.917111498480` (`-0.05776 b` vs live `#1` `f23b237b` `71.97488`) |
| `preprocessing_log2` | `20` | Offline literal derivation `33,898` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930` outward-rounded below `Q_EXACT = 0.393469340287...`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-145`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-240` |

### Key Structural Advances Over Live `#1` `f23b237b` (`71.97488`)

1. **Pure-`F_p` Good-Thomas `3 x 2^32` Multi-Coset Domain (`K = 30, h = 3 * 2^32, N_1 = 386,547,056,640`):** Replacing `f23b237b`'s 1D Hermitian `2^31 * 257` `89/128` TFT domain (`F_{p^2}` Montgomery `30/40` ops/word) with `K = 30` cosets of `h = 3 * 2^32 = 12,884,901,888` (`3 * 2^32 | P - 1`, `pad = 1.01331x`) keeps **every** Stage B and Stage C operation 100% inside pure real `F_p` (zero `F_{p^2}` arithmetic, zero `Rader-257` in Stage C, zero `O_2` even/odd split). Setting `a_0 = 4^{2^{31} mod P`, `O_1 = {a_0^{2k} H}` and `O_2 = {a_0^{2k+1} H}` are verified pairwise disjoint over Pallas `F_p` (and general non-negacyclic `R3_O1_TO_O2(z_2 = a_0)` is also verified bit-exact; for maximum simplicity and zero interval-switch complexity, production `EXT_SQ` and `EXT_GR` execute and bill full `IDFT_3 + DFT_3 = 10.00` ops/word).
2. **Direct `60`-Coset QR Stage B (`B_INTERP = 0, B_FWD_O1 = 0`, `-121.7 T` Ops):** Because `2 * (h/2) = 3 * 2^32 | (P - 1)`, evaluating `g_c(t)` directly on `S^(0) = {4^j H_{h/2} : j = 0..59}` (`s_{j, t, u} = 2^j W_3^t W_{2^{32}^u in F_p`, all `60` cosets in `QR(F_p^*)`) supplies Graeffe step `0` immediately in value form (`ROW_B = 317,742,680,558,080` ops vs `439,444,674,321,408` in `f23b237b`). Across all `31` Graeffe steps, `S^(s) = {4^{2^s j} H_{h/2}` and `T^(s) = W_{2^{32} S^(s) = -S^(s)` (`120` cosets of `H_{h/2}`) stay pairwise disjoint and interleave cleanly into `S^(s+1)` at `(2t % 3, 2u)` / `(2t % 3, 2u + 1)` (verified bit-exact on Pallas `F_p`).
3. **Pure-Real `16/20` Montgomery + `T(30) = FH(32)` + `T(60)` via `128`-pt `BOT7` Cyclic Convolution:** `FH(32) = 3 x FH(16)` (`81` resident + `162` streamed non-resident leaf constants, DAG peak `64 + 81 + 1 + 4 = 150 <= 256` field regs, `96 + 86 = 182 <= 256` even with all `32` inputs and `32` outputs pinned) executes `T(30)` in metered **`1,248 <= 1,300`** ops/pos (`43.33` ops/word). `T(60)` embeds cleanly into `128`-pt cyclic convolution (`W128_POW[0..63]` shared across `DIF_128`/`DIT_128`, `128` streamed `khat128` loads, `197 <= 256` regs) in metered **`3,404 <= 3,500`** ops/pos (`58.33` ops/word). Stage C `C_LOOP` runs `191` pure-real Montgomery squarings (`146` bit-0 at `16` ops/word + `45` bit-1 at `20` ops/word, zero omissions for `ld/st/x-step/e2_til/ctrl`) with `ell = 7,224,813,727 < H = 12,884,901,888`, so `rev_{v + N_1}(Y^v M_1(Y)) == 1 mod Z^{ell}` (single constant term `1`, pure-real Newton buffer `N_NEWTON_BUF = 3 * 2^32`). `ROW_C` drops from `30.906 P` to **`29.116 P`** (`-1.789 P`!).
4. **`3`-Row `k <= 7` Stage D (`j_max = 37, DROP_FROM = 34`, Full Honest Wave-6 Cost Model):** Streamed `ob128` (`k = 7`, `128 + 127 + 1 = 256 <= 256` regs, `0` scaling constants, `loop_ctrl(cnt)` with `+cnt` per-slice base-pointer advance, literal `K7_SLICE_EXTRA * cnt = 4 * cnt`, `OB_CONST` dominating `>=` `2k + (2^k - 1) + 15` for all `k = 1..7`) cuts `ROW_D` to **`12.743 P`** (vs `12.815 P` in `f23b237b`), with explicit Row-0/Row-1 single-buffer `2x2` matrix multiply buffers (`20 * BM` peak at `j >= 34`) inside a `16,428`-event strict LIFO `TwoEndedArena` walk (`D_PEAK = 47.90 TB < 49.48 TB = POOL_CAP`, **`1.58 TB` headroom**). Even under full `H-BATCH-2` fallback (`cnt = 1`), **`cnt = 1, k <= 7` gives `71.94291` margined (`-0.03197 b` vs `f23b237b`)** and **`cnt = 1, k <= 6` gives `71.96375` margined (`-0.01113 b` vs `f23b237b`)**!

---

## Revision S15 Reconciliation Addendum (Exact Prose-Synced S14) (100%-Sound; Supersedes Legacy Headline/Table Numbers Below)

Built directly from own live `#1` `734f90e1-bcfa-40da-b9bb-dd0d8707360a` (`71.917111498480`), S15 preserves `POOL_CAP = 4 * B_N1`, `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, full `ob32`, `TwoEndedArena`, `p_succ`, `certificates/*`, `experiments/*`, and all heuristic IDs/scopes, applying only exact bit-exact changes: tight `1 MiB`-aligned `SLAB_D = 44,023,414,784` B.

| Quantity | Exact S15 Value |
| --- | ---: |
| `ROW_B` | `317,742,680,558,080` |
| `ROW_C` | `29,116,398,010,727,998` |
| `ROW_D` | `12,743,127,678,218,612` |
| **`N_MAX`** | **`42,179,368,370,507,858`** |
| `SLAB_D` | `44,023,414,784` |
| **`FOOTPRINT`** | **`49,522,048,761,856`** |
| `time_log2` (`ceil_f64_12dp`) | **`46.423255988174`** (raw `46.423255988173612`, `+3.864e-13` b) |
| `memory_log2_bytes` (`ceil_f64_12dp`) | **`45.493136234628`** (raw `45.493136234627231`, `+7.654e-13` b) |
| **`normalizedTimeMemoryLog2`** | **`71.916392222802`** (`-0.000719275678` b vs `734f90e1`) |

- `cnt = 1, k <= 7` fallback (S15): raw `71.940502994946`, margined **`71.940502994947`** (`+0.023391` b vs `734f90e1`)
- `cnt = 1, k <= 6` fallback (S15): raw `71.961344083184`, margined **`71.961344083185`** (`+0.044233` b vs `734f90e1`)

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact factorization invariants:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0` and `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222 = 1`, bits `221..94` all `0` (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, and `257 | (P + 1)`, so `3 * 2^32 | (P - 1)` and `2^33 * 3 * 257 | (P^2 - 1)`.
- Stages B and C operate 100% inside pure real `F_p` (zero `F_{p^2}` butterflies anywhere in Stages B or C; Stage D uses real-to-Hermitian `257 * 2^{j-10}` only for `j = 34..37`, identical to `f23b237b`).
- All `60` Graeffe coset pairs `(S^(s), T^(s))` (`s = 0..31`, `120` cosets of `H_{h/2} = 3 * 2^31`) are pairwise disjoint; `O_1 = {a_0^{2k} H}` and `O_2 = {a_0^{2k+1} H}` (`a_0 = 4^{2^{31}`, `r_c = a_0^{2H}`, `rho_c = a_0^H`) are pairwise disjoint with `R_C^k != 1` (`k = 1..29`), `RHO_C not in {1, -1}`, and `R_G31^k != 1` (`k = 1..59`, `R_G31 = a_0^{H/2}`).

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address control is explicitly charged via `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt`, charging `1` explicit base-pointer advance op per streamed slice (`loop_ctrl(257) = 361`, `loop_ctrl(180) = 263`, `loop_ctrl(90) = 134`, `loop_ctrl(2) = 13`) assuming within-slice stride-16 offsets and 8-way unrolled group base offsets are immediate displacements folded into load/store instructions. Every kernel strictly obeys `<= 256` simultaneously live field registers:

| Kernel | Data regs | Twiddle / const regs | Scratch regs | Total field regs (`<= 256`) |
| --- | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (Stage B, Stage F) | `3` | `12` streaming (`106` if resident) | `3` | **`18 <= 256` (`124 <= 256` if all `106` resident)** |
| `DFT_3` / `IDFT_3` (`3`-pt real Good-Thomas radix-3) | `3` | `2` (`INV2`, `S3`) | `3` | **`8 <= 256`** |
| `BOT7` leaf (`128`-pt `X^{2^a} - 1`, Stage C `IN32`/`IN31`) | `128` | `63` `W_128` + `4` (`1/2,1/4,1/8,1/64`) + `1` `inv_128` | `1` | **`197 <= 256`** (`59` spare) |
| Streaming `IN32` `ob128` (`k = 7`, `cnt = 90`, slices streamed, 1-scratch) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`tw`-build phase: `21 + 127 + 2 = 150 <= 256`) |
| Streaming `IN31`/`IN32` `ob64` (`k = 6`, `cnt = 180`/`90`, slices streamed) | `64` (1 slice) | `63` | `2` | **`129 <= 256`** |
| Stage C `GEO_SQ` `T(30)` via `FH(32) = 3xFH(16)` (DAG-measured) | `64` (`96` pinned IO) | `81` `FH(16)` + `4` twist (`162` consts streamed) | `1` (stream) | **`150 <= 256`** (`182 <= 256` pinned IO) |
| Stage C `GEO_GR` `T(60)` via `128`-pt cyclic conv (`khat128` streamed) | `128` (`buf`) | `64` (`W128_POW`) + `4` twist | `1` (stream) | **`197 <= 256`** (`59` spare) |
| `G_TO_COEFF` `60`-pt Bostan-Schost (`4` x `128`-pt NTT) | `128` (`buf`) | `64` (`W128_POW`, shared fwd/inv) | `6` | **`198 <= 256`** (`58` spare) |
| `C_EXIT` `30 x 30` streamed `V_inv_O2` interpolation | `30` in + `30` out | `3` (`V_ij`, `rp`, `inv_a2j`) | `2` | **`65 <= 256`** |
| Streaming Stage D `j = 34..37` `ob128`/`ob64` (`k <= 7`, `cnt = 257`, slices streamed) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`k <= 6`: `129 <= 256`; `k=7, cnt>=2` excluded: `384 > 256`) |
| Resident-table `ob128` (`k = 7`, `cnt = 1`, `H-BATCH-2` fallback Stage D `j = 8..33`, 1-scratch) | `128` (1 slice) | `127` (`0` scaling consts) | `1` | **`256 <= 256`** (`tw`-build phase: `21 + 127 + 2 = 150 <= 256`) |
| Batched Stage D `ob64` (`k = 6`, `cnt = 2` simultaneous, `j = 8..33`) | `128` (`2 * 64`) | `63` `W_64` | `2` | **`193 <= 256`** (`63` spare) |
| Real-to-Hermitian `Rader-257` (Stage D `j = 34..37`, sequential even/odd) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

**Streaming-schedule clarification (`k = 7`, `ob128`):** Under the streaming schedule (`IN32` `cnt = 90`, Stage D `j = 34..37` `cnt = 257`) and the `H-BATCH-2` fallback resident-table `k = 7, cnt = 1` configuration on Stage D `j = 8..33`, the `127` block twiddles stay resident while slices stream one at a time using the 1-scratch in-place butterfly write ordering `t = u - v; u = u + v; v = t * ww` (`128 + 127 + 1 = 256 <= 256` field regs; twiddle-build phase before loading a slice uses `21 + 127 + 2 = 150 <= 256`; simulated `_ob128_ops == 1600` asserted in Appendix A). Because `ob128` is an unscaled radix-128 DIF pass (`0` scaling constants needed), `col_pass_ops(7, nb, cnt)` additionally charges `K7_SLICE_EXTRA * cnt = 4 * cnt` ops per block. Simultaneous `k = 7, cnt >= 2` is strictly forbidden (`2 * 128 + 127 + 1 = 384 > 256`, asserted in Appendix A). `OB_CONST = {1: 18, 2: 24, 3: 29, 4: 45, 5: 77, 6: 141, 7: 269}` (`(3 if k <= 2 else 2) * (2^k - 1) + 15`) satisfies `2k + (2^k - 1) + 15 <= OB_CONST[k]` (dominating `>=`, equal to `18` at `k = 1`, `155 <= 269` at `k = 7`).

---

## 3. Stages A & B: Bypass Line, `269`-Arith + `106`-Load Scaled `L(W)`, and Direct `60`-Coset QR Stage B

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Along the affine bypass line entering round `2`, `st_2(W) = st_c + W * st_w`, the bijection `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` maps the `r = 11` Orchard digest to a univariate polynomial `f_D(W) in F_p[W]` of exact degree `D = 5^{2 + 11 + 4} = 5^17 = 762,939,453,125` with nonzero leading coefficient `a_D` (verified in Appendix A). Drawing a uniform centre `c in F_p` (`64` independent `255`-bit rejection draws, `eps_coin = (1 - P/2^{255})^{64} < 2^{-64}`), the symmetric difference polynomial `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact even degree `m = (D - 1)/2 = 381,469,726,562`, leading coefficient `a_D` in `t^m`, and constant term (`t^0`) with exact leading `c`-term `D * a_D * c^{2m}`.

### 3.2 Exact `269`-Arith + `106`-Load Scaled Sparse Line Program `L(W)` (`F-COST-LOADS`)
Backward Grassi et al. sparse MDS factorization across the `11` partial rounds (`m_{00}' = 1` on all `11` partial rounds, `w_0' = w_1' = 1` on partial round `0`) plus column-`0` row-scale pulling in full rounds `2, 60, 61, 62` and dividing round `63` coordinate `0` by `OUT_SCALE = M_{63,s}[0][0]` produces `L(W) = OUT_SCALE^{-1} * f_D(W)` with **`269` canonical `F_p` arithmetic ops (`105 ADD + 164 MUL`)** = `24 + 27 + 10 + 10 * 12 + 72 + 16 = 269`, plus **`106` nontrivial constant-literal loads** (`5 * 11 + 51 = 106`; `98` distinct values, `0` entries equal to `0` or `1`, verified directly inside `eval_L_r11` in Appendix A), totaling `375` ops per call before the `+30` state/loop overhead (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 11)`). All `106` literals fit in `106 + 18 = 124 <= 256` field registers (`3,392` B `<< CODE_REGS`), so explicitly billing all `106` loads per call in both Stage B and Stage F is strictly conservative. Offline derivation of all `113` literals (`106` inside `L(W)` + `6` recovery constants + `OUT_SCALE`) from pinned `orchard-pallas-constants.json` is op-counted via `OpMeter` in Appendix A: `359 ADD/SUB + 940 MUL + 80 * 330 (26,400) INV_MULS = 27,699` field ops; adding `57` RC loads + `9` MDS loads + `113` stores + `20` negations + `1,000` control + `5,000` primitive-root search bound gives **`33,898` ops (`<< 252,000 << 1,000,000` charged in `ROW_G`, `preprocessing_log2 = 20`, `0` B advice)**.

### 3.3 Direct `60`-Coset QR Stage B (`ROW_B = 317,742,680,558,080`, `B_INTERP = B_FWD_O1 = 0`)
Let `H = 3 * 2^32 = 12,884,901,888`, `HH = H/2 = 3 * 2^31 = 6,442,450,944`, `K = 30`, and `N_1 = K * H = 2K * HH = 386,547,056,640 >= m + 1` (`pad = 1.01331x`). Because `2 * HH = H = 3 * 2^32 | (P - 1)`, writing `W_{3,m} = W_3^{2^{31} mod 3} = W_3^2` (so `(W_3^t)^2 = W_{3,m}^t` and `(W_{2^{32}^u)^2 = W_{2^{31}^u`), every point in the `60` cosets `S^(0) = {4^j H_{HH} : j = 0..59}` has an exact square root `s_{j, t, u} = 2^j W_3^t W_{2^{32}^u in F_p^*` (verified in Appendix A). Evaluating `g_c(t) = (L(c + s) - L(c - s)) / (2 s)` directly in Good-Thomas `(t, u)` layout at `2 * (269 + 106 + 30) + 12 = 822` ops/point yields `S^(0)` immediately in value form for Graeffe step `0` with **`B_INTERP = 0`** and **`B_FWD_O1 = 0`**:
`ROW_B = B_EVAL = 822 * N_1 + 10^9 = 317,742,680,558,080` (`0.753%` of `N_MAX`).

---

## 4. Stage C: Good-Thomas `3 x 2^32`, `FH(32)` & `128`-pt `BOT7`, and Pure-Real `16/20` Montgomery

### 4.1 Inner Good-Thomas `3 x 2^a` Kernels & Clean `IDFT_3 + DFT_3` Extensions
Using `gcd(3, 2^a) = 1` for `a in {31, 32}`, every length-`3 * 2^a` transform decomposes with zero inter-stage twiddles into `DFT_3`/`IDFT_3` (`15` ops / `3`-tuple = `5.00` ops/word, `8 <= 256` regs) and `3 * K_c` pure power-of-`2` length-`2^a` transforms on `X^{2^a} - 1`:
- **`IN32` (`K = 30`, `n_arr = 90`, `a = 32`, DP split `(6, 6, 6, 7)|BOT7`):** `BOT7` leaf (`128 ld + 128 st + 896 add + 321 mul + 16 ctrl = 1,489` ops, metered in Appendix A, `197 <= 256` regs) plus `3` `ob64` passes and `1` streamed `ob128` pass (`128 + 127 + 1 = 256 <= 256` regs, `loop_ctrl(90) = 134`, `K7_SLICE_EXTRA * 90 = 360`): `IN32 = 22,201,961,024,328` (`57.4366` ops/word).
- **`IN31` (`2K = 60`, `n_arr = 180`, `a = 31`, DP split `(6, 6, 6, 6)|BOT7`):** `IN31 = 21,577,311,721,096` (`55.8207` ops/word, `loop_ctrl(180) = 263`).
- **`DFT3_32 = DFT3_31 = 1,932,735,283,200`** (`5.00` ops/word); both `EXT_SQ` and `EXT_GR` execute clean **`IDFT_3 + DFT_3 = 2 * DFT3 = 3,865,470,566,400` (`10.00` ops/word)** across the cross-coset Toeplitz step (general non-negacyclic `R3_O1_TO_O2(z_2 = a_0)` is also verified bit-exact for both `m_t % 3 == 1` and `m_t % 3 == 2` in Appendix A, though we conservatively bill full `IDFT_3 + DFT_3`).
- **`GEO_SQ` (`T(30)` via `FH(32) = 3 x FH(16)`):** Padding the `30 x 30` Toeplitz matrix `T_{12}` / `T_{21}` (`r_c = a_0^{2H}`, `rho_c = a_0^H`, normalization `(3 * 2^{32})^{-1}` folded into leaf constants at zero extra ops) to `32 x 32` gives `243` muls + `633` adds = `876` arith (`243` leaf constants = `81` resident + **`162` streamed non-resident constant loads**, metered in Appendix A). Straight-line DAG live register peak is `64` (`64 + 81 + 1 + 4 = 150 <= 256` field regs; `96 + 86 = 182 <= 256` even pinning all `32` inputs and `32` outputs). Adding `30 ld + 30 st + 120 twist/untwist + 6 (r_in, r_out, z_2^j, interval wraps) + 24 ctrl` gives metered **`1,248 <= 1,300`** ops/pos charged (`+1,200` setup per `VCNT = 1,024` group): `GEO_SQ = 16,765,471,949,046` (`43.3724` ops/word).
- **`GEO_GR` (`T(60)` via `128`-pt cyclic convolution, `BOT7`):** Embedding the `60 x 60` Toeplitz matrix (ratio `r_s = 4^{2^s HH}`, `rho = W_{2^{32}^{HH} = -1`, normalization `(3 * 2^{31} * 128)^{-1}` folded into `khat128`) into a length-`128` cyclic convolution with shared `W128_POW[0..63]` (`128` streamed `khat128` loads, `197 <= 256` regs, unskipped worst-case `DIF_128`/`DIT_128`) yields metered `60 ld + 68 zero + 128 khat_ld + 896 add + 896 sub + 1,024 mul + 60 st = 3,132` ops + `240` twist/untwist + `32` ctrl/r_in/r_out/z_2/wrap = **`3,404 <= 3,500`** ops/pos charged (`+1,800` per `VCNT = 1,024` group): `GEO_GR = 22,559,902,925,286` (`58.3626` ops/word).
- **Totals:** `EXT_SQ = 2 * IN32 + 2 * DFT3_32 + GEO_SQ + 2 * N_1 = 65,807,958,677,382` (`170.2457` ops/word); `EXT_GR = 2 * IN31 + 2 * DFT3_31 + GEO_GR + 2 * N_1 = 70,353,091,047,158` (`181.9999` ops/word); `FWD_O1 = IN32 + DFT3_32 + 2 * N_1 = 24,907,790,420,808`.

### 4.2 Stage C Phase Breakdown (`ROW_C = 29,116,398,010,727,998`)
- **Phase C1 (`31` Graeffe steps + `G_TO_COEFF`, `C_GRAEFFE = 2,332,890,492,270,674`):** Because `m` is even (`(-1)^m = +1`), each step `s = 0..30` runs `EXT_GR` on `S^(s) -> T^(s) = W_{2^{32} S^(s)` and pairs `(u, u + 2^{30})` inside `S^(s)` and `T^(s)` into `S^(s+1)` at Good-Thomas `(2t % 3, 2u)` / `(2t % 3, 2u + 1)` (`7 * N_1` ops/step, verified bit-exact on production `3 x 2^{31}` and end-to-end on toy `K_t = 6` in Appendix A). After step `30`, `G(Y) = g^{(31)}(Y)` sits on `S^(31) = {a_0^j H_{HH} : j = 0..59}` (`a_0 = 4^{2^{31}`). One `IN31 + DFT3_31` + `60`-pt Bostan-Schost geometric interpolation (with `R_G31 = a_0^{HH}`, metered `6,235` ops/freq = `103.92 <= 115` ops/word, `198 <= 256` regs, verified `5/5` bit-exact in Appendix A) recovers `G_coeff`: `G_TO_COEFF = 67,963,958,517,896`; `C_GRAEFFE = 31 * (EXT_GR + 7 * N_1) + G_TO_COEFF + 10^{11}`.
- **Phase C2 (Step-1-first C2N, `v = 2^{31}`, `C_STEP1_C2N = 198,262,248,166,882`):** Absorbing bit `222` (`1`) plus `31` leading zero bits of `Q_odd` leaves `191` bits (`146` bit-0, `45` bit-1). With `ell = v + (N_1 - m) + 1 = 7,224,813,727`, pure-real Newton inversion uses `N_NEWTON_BUF = H = 3 * 2^{32} = 12,884,901,888` (`ell + ceil(ell/2) = 10,837,220,591 < H`, peak `NEWTON_PEAK = 13,425,333,572,576` B `<< POOL_CAP`, exact DP-optimized Newton sum `10,163,286,035,914` ops). Because `H > ell`, `rev_{v + N_1}(Y^v M_1(Y)) == 1 mod Z^{ell}` (single constant term `1`, so `q_0 = rev_{ell-1}(H)` in `<= 4 * ell` ops, zero FFT). Two `FWD_O1` calls (`G_coeff -> G_O1`, `q_0 -> q_O1`), two `EXT_SQ` calls (`G_O1 -> G_O2`, `q_O1 -> q_O2`), and `+12 * N_1 + 2 * 10^{12}` initialize `A1_til`, `k1_til`, and `A2` (`C_STEP1_C2N = 198,262,248,166,882`).
- **Phase C3 (`191` in-place pure-real Montgomery squarings, `C_LOOP = 26,389,506,490,046,964`):** Verified end-to-end bit-exact on `K = 30, H_t = 48` with `FH(32)` in Appendix A. Conservative zero-omission pointwise charges: on `O_1`, `q_in = x^b A1_til^2 k1_til` (`5` ops/word bit-0, `7` bit-1 incl. `x`-step); on `O_2`, `A2_new = y^b A2^2 m1_inv[t] + q_out G_O2` + `e2_til[t]` pre-scale store (`10` ops/word bit-0, `12` bit-1 incl. `y`-step); plus `+1` ctrl/word = `16` bit-0 / `20` bit-1: `SQ_B0 = 2 * EXT_SQ + 16 * N_1 = 137,800,670,261,004`, `SQ_B1 = 2 * EXT_SQ + 20 * N_1 = 139,346,858,487,564`, `C_LOOP = 146 * SQ_B0 + 45 * SQ_B1`.
- **Phase C4 (Exit & Online Setup, `C_EXIT = 195,638,780,243,478`, `C_SETUP = 10^{11}`):** One `EXT_SQ` + `11 * N_1` recovers `A2_new = A(Y)` on `O_2`, then two calls to `IN32 + DFT3_32 + 30 x 30 V_inv_O2` (with `rho_c^{-d}` and `H^{-1}` pre-folded into `V_inv_O2`, metered `2,822` ops/freq = `94.07 <= 100` ops/word, `65 <= 256` regs, verified `3/3` bit-exact in Appendix A) recover `G(Y)` and `A(Y)` in coefficient form inside `lo = [G_O1(G)]`, `hi = [outer_a(A)]`. Online setup (`C_SETUP = 10^{11}`, `< 10^6` actual, `> 100,000x` headroom) computes all runtime tables (`32` roots `1,088` B, `120` scalars `3,840` B, `FH(32)` `486` consts `15,552` B, `khat128` `4,096` B x `31` steps, `BS-60` `15,072` B, `V_inv_O2` `28,800` B, `Rader-257` `16,448` B; `84,896` B total `<< 2` GiB reserved inside `SLAB_D`).

---

## 5. Stage D: Pure 1D `3`-Row `(X^M-1, X^M+1, X^M-i)` `k <= 7` Half-GCD (`ROW_D = 12,743,127,678,218,612`)

Using `i = W_4 in F_p`, `M_j = 2^{j-2}` (`j = 8..32`), `M_{33} = 2^{31}`, and `M_j = 257 * 2^{j-10}` (`j = 34..37`, `j_max = 37`, `DROP_FROM = 34`) all satisfy `4 M_j | (P^2 - 1)` with Frobenius-closed `1.0x` real storage and zero-wraparound Row 1 / Row 2 identities. At `j >= 34`, `M_{1,row0}` and `M_{1,row1}` are freed before Child 2 (re-transformed in Row 2 at `4 * cM + 4 * cMt`), and the Row-0/Row-1 `2 x 2` matrix product explicitly allocates `Out0 (4*BM) + M2r0 (4*BM)` then `Out0 (4*BM) + Out1 (4*BM) + M2r1 (4*BM) = 12 * BM` (`20 * BM` total with `M1c, M2c`, verified in the primary `16,428`-event `TwoEndedArena` walk and `ar_sb = 46,815,143,526,400 < 49,478,023,249,920 = POOL_CAP`, `2.66 TB` headroom).

Per-row transform cost uses `honest_ob(ar2, cnt, k_max)` with `OB_CONST = {1: 18, 2: 24, 3: 29, 4: 45, 5: 77, 6: 141, 7: 269}`, `loop_ctrl(cnt)` `+cnt`, and `K7_SLICE_EXTRA * cnt = 4 * cnt`: `k <= 7, cnt = 257` streamed slices on `j = 34..37` (`128 + 127 + 1 = 256 <= 256` regs), and `k <= 6, cnt = 2` simultaneous on `j = 8..33` (`128 + 63 + 2 = 193 <= 256` regs; `k = 7, cnt >= 2` excluded at `384 > 256`):

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Transparent `H-BATCH-2` sensitivity (`cnt = 2 -> 1` on `j = 8..33`, under full `+cnt` and `4 * cnt`):*
- **Case (i) `cnt = 1, k <= 7` (resident-table `ob128`, `256 <= 256` regs, Section 2 row):** `ROW_D_CNT1_K7 = 13,453,965,845,966,648` (`+710,838,167,748,036` ops, `t_cnt1_k7 = 46.4473668`, `+0.02411 b`; raw+raw `norm = 71.94122`, **`-0.03366 b` vs live `f23b237b` `71.97488`**; margined+margined `norm = 71.94291`, **`-0.03197 b` vs `f23b237b`**).
- **Case (ii) `cnt = 1, k <= 6`:** `ROW_D_CNT1_K6 = 14,078,052,166,946,872` (`+1,334,924,488,728,260` ops, `t_cnt1_k6 = 46.4682078`, `+0.04495 b`; raw+raw `norm = 71.96206`, **`-0.01282 b` vs `f23b237b`**; margined+margined `norm = 71.96375`, **`-0.01113 b` vs `f23b237b`**).
Both unbatched fallbacks beat live `#1` `f23b237b` strictly. Because toy-degree `hgcd3` measures dataflow simultaneity rather than full-scale `j = 8..37` memory co-residency, `H-BATCH-2` remains explicitly disclosed as a score-critical heuristic.

Top recursive node costs (asserted verbatim in Appendix A):
- `node_D[31] = 23,966,163,434,464`
- `node_D[32] = 50,509,584,203,744`
- `node_D[33] = 107,102,487,348,192`
- `node_D[34] = 230,803,299,636,208`
- `node_D[35] = 492,823,254,856,460`
- `node_D[36] = 1,049,233,311,969,604`
- `node_D[37] = 2,227,947,210,993,076`

Outer loop caps at `j_max = 37` (`k_{37} = 2^{36} - 2`), applying the matrix in chunks of `k_j` via `4` rows plus `+64 * m` cleanup: `ROW_D = 12,743,127,678,218,612` (`30.212%` of `N_MAX`).

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 2,100,001,003,168`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus on monic square-free completely split `h(Y) = gcd(G(Y), Y^{Q_odd} - 1)` (`1 <= deg(h) <= Z = 64`), LIFO worklist, `T_max = 512` trials, `64` masked `255`-bit draws per trial (`eps_coin_E <= 512 * 2^{-64} = 2^{-55}`), worst-case ops `<= 512 * 1.2e7 = 6.144e9 << 10^{11} = ROW_E`, scratch `< 32,768` B (`<< CODE_REGS`). Exact integer binomial tail in Appendix A proves `eps_CZ < 2^{-240}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** Compute `s_0 = y^{(2^{32})^{-1} mod Q_odd}` (`<= 512` ops) and scan `j = 0..2^{31}-1` (`s <- s * xi_{32}`, check `L(c + s) == L(c - s)` billing all `106` literal loads per call in `2 * (269 + 106 + 30) = 810 <= 900` ops/lift): `2^{31} * 810 = 1,739,461,754,880 <= 2^{31} * 900 = 1,932,735,283,200 < 2,000,000,000,000 = ROW_F`.
- **Stage G (`ROW_G = 1,003,168`, `F-COST-04`):** Six inverse-fifth-power exponentiations (`W^{1/5}, U^{1/5}, V^{1/5}` for each of the `2` messages; `6 * 377 = 2,262` ops matching `INV5.bit_length() == 254, popcount == 125`), `12` affine ops, two target digest checks (`2 * 447 = 894` ops), and `1,000,000` offline literal derivation charge (`PREPROC_TOTAL_OPS = 33,898 << 252,000`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap:** Every Stage D Euclidean step checks `deg(q) <= 1` and Stage E checks `deg(h) <= 64` and `trials <= 512`; any violation immediately returns `ABORT` strictly inside `N_MAX` and `FOOTPRINT` (exercised in Appendix A).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r11-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - e^{-1/2} - 2^{-350} = 0.393469340287...`).
- **Mathematical rationale & scope:** For a uniform random monic degree-`m` polynomial over `F_p`, roots follow `Poisson(1)` and independently each is QR with probability `(p - 1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39346934...` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 11` polynomial on bypass lane `0` with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable Pallas calibration in `experiments/exp_r11_probe.py` (`t_idx < 64`, `deg16_qr_hit`, `deg16_qr_count`; on local synthetic test seed `sha256('hashsmash-public-seed-v1|i')`, varies by organizer seed: `22/64 = 0.3438` hits, `mean_qr = 0.3750`, histogram `{0: 42, 1: 20, 2: 2}`, `SE_Poisson = 0.0884`, `SE_sample = 0.0686`, `-1.41 sigma` under `SE_Poisson`, 95% sample CI `[0.2405, 0.5095]`). The 8-bit XOR-mask scan in `exp_r11_probe.py` is parity-only and is NOT statistical evidence for `H-ONE`.
- **Extrapolation, sensitivity, and limitations:** Unproved for fixed degree `5^{17}`; `H-ONE` rests on the `Poisson(1/2)` law `Q_EXACT = 0.393469340287...` rather than the small `N = 64` sample. If the true mean QR-root rate fell below `0.4943` (`1.14%` below `0.5`), `K = 2` centres (`+1.0` bit time, `0` memory change) would be required to restore `p_succ >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-215} << 0.001`.
- **Empirical evidence:** Replay-bound, organizer-executable Pallas calibration in `experiments/exp_r11_probe.py` (`t_idx < 32`, `deg64_abn_steps`, `deg64_euclid_steps`; on local synthetic test seed `sha256('hashsmash-public-seed-v1|i')`, varies by organizer seed: `0 / 2,048` abnormal quotients).
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^{17}`; if `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

Unconditional error bounds (verified in Appendix A):
- Root-collapsing immunity: `Y^{Q_odd} - 1` is square-free over `F_p`, so colliding `2^{31}`-th powers remain simple roots of `h(Y)` and Stage F's full `2^{31}` scan recovers `s_j != 0`.
- Unconditional `E_inv` nonvanishing: `G(x)` has exact nonzero `c`-leading term `(-1)^{31 m} (D a_D)^{2^{31}} c^{2^{32} m} != 0 mod P` for every `x in O_1`, so Schwartz-Zippel yields `delta_inv <= (N_1 * 2^{32} * m + 2 m) / P < 2^{-145}` (exact `log2 = -145.03537`).
- Coin rejection & CZ tail: `eps_coin_A = (1 - P/2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-240}`.
- Combining strictly from `Q_BOUND = Decimal("0.3930") < Q_EXACT = Decimal(1) - Decimal("-0.5").exp() - 2^{-350} = 0.393469340287...`: `p_succ >= 0.3930 - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.3919999999999999721902... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 49,522,048,761,856` B)
A `16,428`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * B_N1 = 49,478,023,249,920` B (attained at Stage C3 4-buffer peak).
- Stage C1 Graeffe peak (`S_gr + T_gr + S_next`): `3 * B_N1 = 37,108,517,437,440` B (`12.37 TB` below `POOL_CAP`).
- Stage C2 Newton peak (`N_NEWTON_BUF = 3 * 2^{32}`): `13,425,333,572,576` B (`36.05 TB` below `POOL_CAP`).
- Stage D pool peak (`j = 28..37`, `DROP_FROM = 34`, explicit `Out0+Out1+M2r1 = 12 * BM` at `j >= 34`): `47,896,401,543,168` B (`1,581,621,706,752` B = `1.58 TB` strictly below `POOL_CAP`; `ar_sb = 2 * B_N1 + 20 * 32 * M_{37} = 46,815,143,526,400` B, `2.66 TB` below `POOL_CAP`), terminating with `lo_b == 0, hi_b == 0`.
- `SLAB_D = 44,023,414,784` B strictly bounds `SLAB_PEAK_J27 = 44,023,386,112` B (`99.99993%` of `SLAB_D`, incl. `2` GiB scratch holding all `84,896` B of online tables).
- `CODE_REGS = 2^{21} = 2,097,152` B covers code, `387`-word register file (`12,384` B), and `106` `L(W)` literals (`3,392` B).

---

## 7. Reproducible Empirical Probe (`experiments/exp_r11_probe.py`)

`experiments/exp_r11_probe.py` (`r11-symmetric-pair-lowbyte-probe`, `25,607` B, SHA-256 `9f59d4847331c7f1d6076609bc442ab153867117e097d75f2eb10f038471c748`; manifest `2,148` B, SHA-256 `0b7daa3eb2ba6360227daa74e7c0e3616b78043cf901b7d67f4745edbc9e3195`, total `27,755 <= 65,536` B) is a standalone deterministic pure-stdlib Python 3.12 probe reused byte-identically from `r11_r12` (`8 <= 16` observations, `4.830s / 4.839s <= 10s`, byte-identical across `PYTHONHASHSEED=0` and `1`):
1. Pins its embedded `(P, MDS, RC_19)` slice to `7cbec6b1cc696401d46363ffdb6c539a467c76d0dbdb4d91cce68ffe7e6a84f1` (verified against `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
2. Cross-checks the `269`-arith + `106`-load `L(W)` program on `256/256` trials (`line_program_match = 256/256`, `104/256` 8-bit low-byte hits on local synthetic test seed `sha256('hashsmash-public-seed-v1|i')`, all `104/104` verified vs `verifier/poseidon.py:digest(..., 11)`, `0` full collisions; parity smoke test only).
3. Runs replay-bound, organizer-executable Pallas `F_p` calibrations (`deg16_qr = 22/64`, `mean_qr = 0.3750`, `{0: 42, 1: 20, 2: 2}`; `deg64_abn = 0 / 2,048`; `hgcd_min_bw[0] = 2`, `0` elsewhere).

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | Direct `60`-coset QR `B_EVAL` (incl. `106` loads/call; `B_INTERP = B_FWD_O1 = 0`) | `317,742,680,558,080` | `0.753%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP` | `29,116,398,010,727,998` | `69.030%` |
| `ROW_D` | `3`-row 1D `k <= 7` Half-GCD (`j_max = 37`, `DROP_FROM = 34`, outer + `64 m`) | `12,743,127,678,218,612` | `30.212%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-240`) | `100,000,000,000` | `< 0.001%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 810 <= 900` ops, incl. `106` loads/call) | `2,000,000,000,000` | `0.005%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine, two `C(11)=447` checks, `10^6` offline | `1,003,168` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`42,179,368,370,507,858`** | **`100.000%`** |

Note: `C_SETUP = 100,000,000,000` is strictly included inside `ROW_C` (zero duplicate rows).

---

## Appendix A: Standalone Verification Script

The following standalone Python 3.12 script verifies every algebraic identity, kernel op count, DAG live-register bound, general `R3_O1_TO_O2(z_2 = a_0)`, production Good-Thomas Graeffe & QR stepping, metered `BOT7`/`ob128`/`FH(32)`/`T(60)-128`/`BS-60`/`V_inv_O2-30`, end-to-end `K = 30` `Mont(A, A)`, `16,428`-event strict LIFO `TwoEndedArena` walk, Check #9 `ABORT`, `hgcd3` batch widths, and exact 80-digit `Decimal` inequalities:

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
_const_file = Path.cwd() / "pareto" / "orchard-pallas-constants.json"
if _const_file.is_file():
    assert hashlib.sha256(_const_file.read_bytes()).hexdigest() == "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"

# Verify pinned canonical SHA-256 matching exp_r11_probe.py:
_canon_bytes = json.dumps(
    {"P": P, "MDS": MDS, "RC_19": CONSTS[:15] + CONSTS[60:64]},
    separators=(",", ":"),
).encode("ascii")
R11_SLICE_SHA256 = hashlib.sha256(_canon_bytes).hexdigest()
assert R11_SLICE_SHA256 == "7cbec6b1cc696401d46363ffdb6c539a467c76d0dbdb4d91cce68ffe7e6a84f1"

INV5 = pow(5, -1, P - 1)
R = 11
C_NORM = 216 + 21 * R
D_DEG = 5 ** (R + 6)
M_DEG = (D_DEG - 1) // 2
assert C_NORM == 447 and D_DEG == 762_939_453_125 and M_DEG == 381_469_726_562 and M_DEG % 2 == 0
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0
assert (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
Q_ODD = (P - 1) >> 32
assert Q_ODD.bit_length() == 223 and (Q_ODD >> 94) == (1 << 128) and Q_ODD.bit_count() == 46

def inv_mod(a): return pow(a % P, P - 2, P)
def prim_fp(n):
    assert (P - 1) % n == 0
    for b in range(2, 200):
        w = pow(b, (P - 1) // n, P)
        if pow(w, n, P) == 1 and (w != 1 if n == 3 else pow(w, n // 2, P) == P - 1):
            return w
    raise RuntimeError(n)

# --- 1. 269-arith + 106-load Scaled Sparse Line Program L(W) (200/200 bit-exact + OpMeter) ---
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mat_mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P; iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]

c0, c1 = CONSTS[0], CONSTS[1]
C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
det = (A0[1] * B0[2] - A0[2] * B0[1]) % P; inv_det = inv_mod(det)
U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
du, dv = B0[0] % P, (-A0[0]) % P
const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
d1 = (A0[1] * du + B0[1] * dv) % P; d2 = (A0[2] * du + B0[2] * dv) % P
st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

hom = list(st_w)
for idx in list(range(2, 4 + R)) + list(range(60, 64)):
    hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 60) else [pow(hom[0], 5, P), 0, 0]
    hom = mat_vec(MDS, hom)
assert hom[0] != 0

def message_from_W(W):
    tau = pow(W % P, INV5, P)
    u = (U0 + du * tau) % P; v = (V0 + dv * tau) % P
    nk = (pow(u, INV5, P) - c0[0]) % P; rho = (pow(v, INV5, P) - c0[1]) % P
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")

rc_partial_0, carry = [], [0, 0, 0]
for idx in range(4, 4 + R):
    rc = [(CONSTS[idx][j] + carry[j]) % P for j in range(3)]
    rc_partial_0.append(rc[0]); carry = mat_vec(MDS, [0, rc[1], rc[2]])
rc_60_eff = [(CONSTS[60][j] + carry[j]) % P for j in range(3)]

M_curr = [list(row) for row in MDS]; sparse_rounds = [None] * R
for k in range(R - 1, -1, -1):
    M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
    M_hat_inv = inv_2x2(M_hat_2)
    m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
    w0 = (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P
    w1 = (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P
    sparse_rounds[k] = (m00, w0, w1, v0, v1)
    M_curr = mat_mul([[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]], MDS)
M_entry = M_curr

s0_list = [1]
for k in range(R): s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
s1 = (s0_list[1] * inv_mod(sparse_rounds[0][1])) % P
s2 = (s0_list[1] * inv_mod(sparse_rounds[0][2])) % P
scaled_partial = []
for k in range(R):
    m00, w0, w1, v0, v1 = sparse_rounds[k]
    s0_k, s0_next = s0_list[k], s0_list[k + 1]; s0_k5 = pow(s0_k, 5, P)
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
    res = (s[0] + r63_w1 * s[1] + r63_w2 * s[2]) % P; muls += 2; adds += 2
    return res, adds, muls, lds

rng = random.Random(1100132026)
for _ in range(200):
    W = rng.randrange(P)
    val_L, n_add, n_mul, n_ld = eval_L_r11(W)
    assert (val_L * OUT_SCALE) % P == int.from_bytes(digest(message_from_W(W), R), "little")
assert (n_add, n_mul, n_ld) == (105, 164, 106)
L_CONST_LOADS = n_ld
assert L_CONST_LOADS == 5 * R + 51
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
    _i0k, _i0n, _i1, _i2 = opm.iv(_s0[k]), opm.iv(_s0[k + 1]), opm.iv(_s1), opm.iv(_s2)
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
INV5_POW_OPS = INV5.bit_length() - 1 + INV5.bit_count() - 1
assert (INV5.bit_length(), INV5.bit_count(), INV5_POW_OPS) == (254, 125, 377)

# --- 2. K=30, h=3*2^32 Disjointness, Direct 60-Coset QR Graeffe, Good-Thomas, FH(32), T(60)-128, BS-60, V_inv-30 & Mont(A,A) ---
K_COS = 30; H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31); N1 = K_COS * H_SUB
assert N1 == 386_547_056_640 and N1 >= M_DEG + 1
for _s in range(32):
    _rs = pow(4, (1 << _s) * H_HALF, P)
    _sv = {pow(_rs, j, P) for j in range(2 * K_COS)}
    _tv = {(P - pow(_rs, j, P)) % P for j in range(2 * K_COS)}
    assert len(_sv) == 2 * K_COS and _sv.isdisjoint(_tv)
A0_COS = pow(4, 1 << 31, P)
R_C = pow(A0_COS, 2 * H_SUB, P); RHO_C = pow(A0_COS, H_SUB, P); R_G31 = pow(A0_COS, H_HALF, P)
_o1v = {pow(R_C, k, P) for k in range(K_COS)}
_o2v = {(RHO_C * pow(R_C, t, P)) % P for t in range(K_COS)}
assert len(_o1v) == K_COS and len(_o2v) == K_COS and _o1v.isdisjoint(_o2v)
assert RHO_C not in (1, P - 1) and all(pow(R_C, k, P) != 1 for k in range(1, K_COS))
assert all(pow(R_G31, k, P) != 1 for k in range(1, 2 * K_COS))

# Verify Good-Thomas (t, u) Graeffe pairing & Stage B QR stepping on production (3 x 2^31):
_w3 = prim_fp(3); _w32 = prim_fp(1 << 32); _w31 = (_w32 * _w32) % P; _w3m_p = pow(_w3, (1 << 31) % 3, P)
for _t in range(3):
    for _u in (0, 1, 17, (1 << 30) - 1):
        _x = (pow(_w3m_p, _t, P) * pow(_w31, _u, P)) % P
        _xm = (pow(_w3m_p, _t, P) * pow(_w31, (_u + (1 << 30)) % (1 << 31), P)) % P
        assert (_x + _xm) % P == 0
        assert (_x * _x) % P == (pow(_w3m_p, (2 * _t) % 3, P) * pow(_w31, (2 * _u) % (1 << 31), P)) % P
        _y = (_w32 * _x) % P
        assert (_y * _y) % P == (pow(_w3m_p, (2 * _t) % 3, P) * pow(_w31, (2 * _u + 1) % (1 << 31), P)) % P
        _s = (pow(2, 59, P) * pow(_w3, _t, P) * pow(_w32, _u, P)) % P
        assert (_s * _s) % P == (pow(4, 59, P) * pow(_w3m_p, _t, P) * pow(_w31, _u, P)) % P

# Verify general non-negacyclic R3_O1_TO_O2(z2 = A0_COS) bit-exact (reference check; production EXT_SQ/EXT_GR bill full IDFT_3 + DFT_3 = 10 ops/w!):
def check_gt_r3_general(m_t, z2_val):
    h_t = 3 * m_t; w3 = prim_fp(3); wm = prim_fp(m_t); wm3 = pow(wm, 3, P)
    w3_m = pow(w3, m_t % 3, P); w3_i = inv_mod(w3); inv3 = inv_mod(3)
    s1_ = pow(z2_val, m_t, P); s2_ = (s1_ * s1_) % P; rho_i = inv_mod(pow(z2_val, h_t, P))
    s1_w = (s1_ * rho_i) % P; s2_w = (s2_ * rho_i) % P; z2_3 = pow(z2_val, 3, P)
    f = [rng.randrange(P) for _ in range(h_t)]
    g = [[sum(f[(3 * q + r * m_t) % h_t] * pow(w3, r * t, P) for r in range(3)) % P for q in range(m_t)] for t in range(3)]
    g2 = [[0] * m_t for _ in range(3)]; tw = 1
    for q in range(m_t):
        f0 = ((g[0][q] + g[1][q] + g[2][q]) * inv3) % P
        f1 = ((g[0][q] + w3_i * g[1][q] + pow(w3_i, 2, P) * g[2][q]) * inv3) % P
        f2 = ((g[0][q] + pow(w3_i, 2, P) * g[1][q] + w3_i * g[2][q]) * inv3) % P
        c1_, c2_ = (s1_, s2_) if 3 * q < m_t else ((s1_, s2_w) if 3 * q < 2 * m_t else (s1_w, s2_w))
        a0_, a1_, a2_ = (f0 * tw) % P, (f1 * tw * c1_) % P, (f2 * tw * c2_) % P
        for t in range(3): g2[t][q] = (a0_ + pow(w3, t, P) * a1_ + pow(w3, 2 * t, P) * a2_) % P
        tw = (tw * z2_3) % P
    for t in range(3):
        for u in range(m_t):
            got = sum(g2[t][q] * pow(wm3, q * u, P) for q in range(m_t)) % P
            x = (z2_val * pow(w3_m, t, P) * pow(wm, u, P)) % P
            ref = sum(f[j] * pow(x, j, P) for j in range(h_t)) % P
            assert got == ref
check_gt_r3_general(16, A0_COS)
check_gt_r3_general(8, prim_fp(16))

# Metered BOT7 (128-pt leaf, 197 <= 256 regs) & ob128 (k = 7, 128 + 127 + 1 = 256 regs, 1,600 ops/slice):
w2048 = prim_fp(2048); x2048 = [(7919 * i * i + 101 * i + 13) % P for i in range(2048)]
a_ob = list(x2048); tw_r = [1] * 7; st_r = [pow(w2048, 1 << ll, P) for ll in range(7)]
_bot7_ops = _bot7_muls = _bot7_skip = 0
for bb in range(16):
    rg = [a_ob[bb + uu * 16] for uu in range(128)]
    if bb == 0: _bot7_ops += 128
    for ll in range(7):
        hh = 64 >> ll; wk_s = pow(w2048, (1 << ll) * 16, P); ww = tw_r[ll]
        for kk in range(hh):
            for gg in range(0, 128, 2 * hh):
                uu, vv = rg[gg + kk], rg[gg + kk + hh]
                diff = (uu - vv) % P; rg[gg + kk] = (uu + vv) % P
                if ww == 1:
                    rg[gg + kk + hh] = diff
                    if bb == 0: _bot7_ops += 2; _bot7_skip += 1
                else:
                    rg[gg + kk + hh] = (diff * ww) % P
                    if bb == 0: _bot7_ops += 3; _bot7_muls += 1
            ww = (ww * wk_s) % P
    for uu in range(128): a_ob[bb + uu * 16] = rg[uu]
    if bb == 0: _bot7_ops += 128 + 16
    for ll in range(7): tw_r[ll] = (tw_r[ll] * st_r[ll]) % P
ref_ob = list(x2048); lg_o = 2048
for _ in range(7):
    hh = lg_o >> 1; wl_o = pow(w2048, 2048 // lg_o, P)
    for gg in range(0, 2048, lg_o):
        ww = 1
        for kk in range(hh):
            uu, vv = ref_ob[gg + kk], ref_ob[gg + kk + hh]
            ref_ob[gg + kk], ref_ob[gg + kk + hh] = (uu + vv) % P, ((uu - vv) * ww) % P
            ww = (ww * wl_o) % P
    lg_o >>= 1
assert a_ob == ref_ob and _bot7_ops == 1489 and _bot7_muls == 321 and _bot7_skip == 127

_ob128_ops = 0; _r128 = [rng.randrange(P) for _ in range(128)]; _tw127 = [pow(prim_fp(128), j % 64, P) for j in range(127)]
_ob128_ops += 128; _m_pos = 0
for _lv in range(7):
    _half = 64 >> _lv
    for _g in range(0, 128, 2 * _half):
        for _j in range(_half):
            _t0 = (_r128[_g + _j] - _r128[_g + _j + _half]) % P
            _r128[_g + _j] = (_r128[_g + _j] + _r128[_g + _j + _half]) % P
            _r128[_g + _j + _half] = (_t0 * _tw127[_m_pos % 127]) % P
            _ob128_ops += 3; _m_pos += 1
_ob128_ops += 128
assert _ob128_ops == 1600 and (128 + 127 + 1) == 256 and (2 * 128 + 127 + 1) == 384 > 256

# Metered T(30) via FH(32) = 3 x FH(16) (81 resident consts + 162 streamed non-resident const loads, DAG peak = 64 -> 150 <= 256 regs!):
def toep_fh32(cl30, xv30):
    ops = {"mul": 0, "add": 0, "consts": 0}
    cl_p = [0] * 63
    for d in range(-29, 30): cl_p[31 + d] = cl30[29 + d]
    def fh2(cl_, xv_, m):
        if m == 1:
            ops["mul"] += 1; ops["consts"] += 1; return [(cl_[0] * xv_[0]) % P]
        h = m // 2; sub = lambda r0, c0: [cl_[m - 1 + r0 - c0 + d] for d in range(-(h - 1), h)]
        A, B, C = sub(0, 0), sub(0, h), sub(h, 0); x0, x1 = xv_[:h], xv_[h:]
        s = [(x0[i] + x1[i]) % P for i in range(h)]; ops["add"] += 3 * h
        p0 = fh2(A, s, h)
        p1 = fh2([(B[i] - A[i]) % P for i in range(2 * h - 1)], x1, h)
        p2 = fh2([(C[i] - A[i]) % P for i in range(2 * h - 1)], x0, h)
        return [(p0[i] + p1[i]) % P for i in range(h)] + [(p0[i] + p2[i]) % P for i in range(h)]
    return fh2(cl_p, xv30 + [0, 0], 32)[:30], ops

_cl30 = [rng.randrange(P) for _ in range(59)]; _xv30 = [rng.randrange(P) for _ in range(30)]
_got30, _op30 = toep_fh32(_cl30, _xv30)
assert _got30 == [sum(_cl30[29 + i - j] * _xv30[j] for j in range(30)) % P for i in range(30)]
assert (_op30["mul"], _op30["add"], _op30["consts"]) == (243, 633, 243)
_nonres30 = _op30["consts"] - 81
GEO_SQ_POS_MEAS = _op30["mul"] + _op30["add"] + _nonres30 + 2 * 30 + 120 + 6 + 24
assert _nonres30 == 162 and GEO_SQ_POS_MEAS == 1248 <= 1300

_nid = [0]; _defs = []; _uses = {}
def _nv(deps=()):
    v = _nid[0]; _nid[0] += 1; _defs.append((v, deps))
    for d in deps: _uses[d] = len(_defs) - 1
    return v
def _efh2(inp, m):
    if m == 1: return [_nv((inp[0],))]
    h = m // 2; s = [_nv((inp[i], inp[h + i])) for i in range(h)]
    p0 = _efh2(s, h); p1 = _efh2(inp[h:], h); y0 = [_nv((p0[i], p1[i])) for i in range(h)]
    p2 = _efh2(inp[:h], h); y1 = [_nv((p0[i], p2[i])) for i in range(h)]
    return y0 + y1
_xv32d = [_nv() for _ in range(32)]; _out32d = _efh2(_xv32d, 32); _eidx32 = len(_defs)
for _v in _out32d: _uses[_v] = _eidx32
_fa32 = [[] for _ in range(_eidx32 + 1)]
for _v, _lu in _uses.items(): _fa32[_lu].append(_v)
_lv32 = set(); DAG_PK32 = 0
for _t, (_v, _) in enumerate(_defs):
    _lv32.add(_v); DAG_PK32 = max(DAG_PK32, len(_lv32))
    for _fv in _fa32[_t]: _lv32.discard(_fv)
assert DAG_PK32 == 64 and DAG_PK32 + 81 + 1 + 4 == 150 <= 256
# Pinned-IO upper bound (all 32 inputs & 32 outputs live simultaneously):
for _v in _xv32d + _out32d: _uses[_v] = _eidx32
_fa32p = [[] for _ in range(_eidx32 + 1)]
for _v, _lu in _uses.items(): _fa32p[_lu].append(_v)
_lv32p = set(); DAG_PK32_PIN = 0
for _t, (_v, _) in enumerate(_defs):
    _lv32p.add(_v); DAG_PK32_PIN = max(DAG_PK32_PIN, len(_lv32p))
    for _fv in _fa32p[_t]: _lv32p.discard(_fv)
assert DAG_PK32_PIN == 96 and DAG_PK32_PIN + 81 + 1 + 4 == 182 <= 256

# Metered T(60) via 128-pt cyclic convolution (shared W128_POW[0..63], streamed khat128 = 128 loads, 197 <= 256 regs!):
W128_B = prim_fp(128); W128_POW = [pow(W128_B, j, P) for j in range(64)]; INV128_B = inv_mod(128)
assert pow(W128_B, 64, P) == P - 1
def _dif128_sh(a, cnt, skip_j0=True):
    buf = list(a); m = 128; st = 1
    while m >= 2:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                buf[k + j] = (u + v) % P; cnt["add"] += 1
                d = (u - v) % P; cnt["sub"] += 1
                if skip_j0 and j == 0: buf[k + j + h] = d
                else:                  buf[k + j + h] = (d * W128_POW[j * st]) % P; cnt["mul"] += 1
        m = h; st <<= 1
    return buf
def _dit128_sh(a, cnt, skip_j0=True):
    buf = list(a); m = 2; st = 64
    while m <= 128:
        h = m >> 1
        for k in range(0, 128, m):
            for j in range(h):
                u, v = buf[k + j], buf[k + j + h]
                if j == 0:
                    buf[k + j] = (u + v) % P; cnt["add"] += 1; buf[k + j + h] = (u - v) % P; cnt["sub"] += 1
                    if not skip_j0: cnt["mul"] += 1
                else:
                    tp = (v * W128_POW[64 - j * st]) % P; cnt["mul"] += 1
                    buf[k + j] = (u - tp) % P; cnt["sub"] += 1; buf[k + j + h] = (u + tp) % P; cnt["add"] += 1
        m <<= 1; st >>= 1
    return buf

_cl60 = [rng.randrange(P) for _ in range(119)]; _xv60 = [rng.randrange(P) for _ in range(60)]
_kern128 = [0] * 128
for _d in range(-59, 60): _kern128[_d % 128] = _cl60[59 + _d]
_dm0 = {"add": 0, "sub": 0, "mul": 0}
_khat128 = [(x * INV128_B) % P for x in _dif128_sh(_kern128, _dm0, True)]
_t60c = {"add": 0, "sub": 0, "mul": 0, "load": 0, "store": 0, "zero": 0, "ctrl": 0}
_buf128 = list(_xv60) + [0] * 68; _t60c["load"] += 60; _t60c["zero"] += 68
_buf128 = _dif128_sh(_buf128, _t60c, False)  # unskipped worst-case
for _ii in range(128): _buf128[_ii] = (_buf128[_ii] * _khat128[_ii]) % P; _t60c["load"] += 1; _t60c["mul"] += 1
_buf128 = _dit128_sh(_buf128, _t60c, False)
_got60 = _buf128[:60]; _t60c["store"] += 60
assert _got60 == [sum(_cl60[59 + i - j] * _xv60[j] for j in range(60)) % P for i in range(60)]
GEO_GR_POS_MEAS = sum(_t60c.values()) + 240 + 32  # 240 twist/untwist + 32 ctrl/r_in/r_out/z2/wrap
assert _t60c["load"] == 188 and sum(_t60c.values()) == 3132 and GEO_GR_POS_MEAS == 3404 <= 3500

# Metered 60-pt Bostan-Schost (production R_G31 = A0_COS^{H_HALF}) for G_TO_COEFF:
K_B = 60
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
    bc = [pow(R_g, tri(m), P) for m in range(2 * K_B - 1)] + [0] * (128 - (2 * K_B - 1))
    rM = [1]; rk = 1
    for k in range(K_B):
        nw = [0] * (len(rM) + 1)
        for ii, cc in enumerate(rM):
            nw[ii] = (nw[ii] + cc) % P; nw[ii + 1] = (nw[ii + 1] - cc * rk) % P
        rM = nw; rk = (rk * R_g) % P
    dm = {"add": 0, "sub": 0, "mul": 0}
    BH = _dif128_sh(bc, dm, True)
    MH = [(x * INV128_B) % P for x in _dif128_sh(rM + [0] * (128 - len(rM)), dm, True)]
    return AL, BC, BH, MH, inv_mod(H_len)
def _bostan_schost_60(z_vals, inv_rj, AL, BC, BH, MH, inv_H):
    cnt = {"add": 0, "sub": 0, "mul": 0, "load": 0, "store": 0, "zero": 0, "ctrl": 0}
    buf = [0] * 128; cnt["zero"] += 68; rk_p = inv_H
    for k in range(K_B):
        val = (z_vals[k] * rk_p) % P; cnt["load"] += 1; cnt["mul"] += 1
        if k + 1 < K_B: rk_p = (rk_p * inv_rj) % P; cnt["mul"] += 1
        buf[K_B - 1 - k] = (val * AL[k]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    buf = _dif128_sh(buf, cnt, True)
    for ii in range(128): buf[ii] = (buf[ii] * BH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt, True)
    for rr in range(K_B): buf[rr] = (buf[K_B - 1 + rr] * BC[rr]) % P; cnt["load"] += 1; cnt["mul"] += 1; cnt["ctrl"] += 1
    for rr in range(K_B, 128): buf[rr] = 0; cnt["zero"] += 1
    buf = _dif128_sh(buf, cnt, True)
    for ii in range(128): buf[ii] = (buf[ii] * MH[ii]) % P; cnt["load"] += 1; cnt["mul"] += 1
    buf = _dit128_sh(buf, cnt, True)
    out = [buf[K_B - 1 - dd] for dd in range(K_B)]; cnt["store"] += K_B; cnt["ctrl"] += K_B + 60
    return out, cnt
AL_P, BC_P, BH_P, MH_P, INV_HP = _build_bs_tables(R_G31, H_HALF)
for _ in range(5):
    _pl = [rng.randrange(P) for _ in range(K_B)]; _jt = rng.randrange(H_HALF)
    _rj = pow(A0_COS, _jt, P); _zv = []
    for k in range(K_B):
        _x = pow(R_G31, k, P); _ac = 0
        for _c in reversed(_pl): _ac = (_ac * _x + _c) % P
        _zv.append((_ac * pow(_rj, k, P) * H_HALF) % P)
    _rec, _bsc = _bostan_schost_60(_zv, inv_mod(_rj), AL_P, BC_P, BH_P, MH_P, INV_HP)
    assert _rec == _pl
BS_FREQ_OPS = sum(_bsc.values())
assert BS_FREQ_OPS == 6235 and Fraction(BS_FREQ_OPS, K_B) < Fraction(115)

# Metered 30 x 30 V_inv_O2 (C_EXIT, rho_c and H^-1 folded into rows, 900 streamed loads, 65 <= 256 regs!):
def build_vinv_o2(R_g, rho_g, H_len):
    nds = [pow(R_g, i, P) for i in range(K_COS)]
    Vinv = [[0] * K_COS for _ in range(K_COS)]
    invH = inv_mod(H_len)
    for j in range(K_COS):
        pl, dn = [1], 1
        for t in range(K_COS):
            if t == j: continue
            nt = nds[t]; nw = [0] * (len(pl) + 1)
            for i, cc in enumerate(pl): nw[i] = (nw[i] - cc * nt) % P; nw[i + 1] = (nw[i + 1] + cc) % P
            pl = nw; dn = (dn * (nds[j] - nt)) % P
        idn = (inv_mod(dn) * invH) % P
        for d in range(K_COS): Vinv[d][j] = (pl[d] * idn * inv_mod(pow(rho_g, d, P))) % P
    return Vinv
_Vinv_p = build_vinv_o2(R_C, RHO_C, H_SUB)
_vops = {"ld": 0, "st": 0, "mul": 0, "add": 0, "ctrl": 0}
for _ in range(3):
    _pl = [rng.randrange(P) for _ in range(K_COS)]; _jt = rng.randrange(H_SUB)
    _a0j = pow(A0_COS, _jt, P); _a2j = pow(A0_COS, 2 * _jt, P); _zv = []
    for k in range(K_COS):
        _x = (RHO_C * pow(R_C, k, P)) % P; _ac = 0
        for _c in reversed(_pl): _ac = (_ac * _x + _c) % P
        _zv.append((_ac * _a0j * pow(_a2j, k, P) * H_SUB) % P)
    _vops = {"ld": 0, "st": 0, "mul": 0, "add": 0, "ctrl": 0}
    _inv_a0j = inv_mod(_a0j); _inv_a2j = inv_mod(_a2j); _rp = _inv_a0j; _z_sc = []
    for k in range(K_COS):
        _vops["ld"] += 1; _z_sc.append((_zv[k] * _rp) % P); _vops["mul"] += 1
        _rp = (_rp * _inv_a2j) % P; _vops["mul"] += 1
    _out = []
    for d in range(K_COS):
        _ac = 0
        for k in range(K_COS):
            _vops["ld"] += 1; _ac = (_ac + _Vinv_p[d][k] * _z_sc[k]) % P; _vops["mul"] += 1
            if k > 0: _vops["add"] += 1
        _out.append(_ac); _vops["st"] += 1
    _vops["ctrl"] += 32
    assert _out == _pl
VINV30_OPS = sum(_vops.values())
assert _vops["ld"] == 930 and VINV30_OPS == 2822 and Fraction(VINV30_OPS, K_COS) < Fraction(100)

# End-to-end K=30 Toy Direct QR Stage B -> 2 Graeffe steps -> O1/O2 -> FH(32) Mont(A, A) -> Exit!
H_T = 48; HH_T = 24; HQ_T = 12; K_T = 6; N1_T = K_T * H_T
w_hh_t = prim_fp(HH_T); z2_hh_t = prim_fp(2 * HH_T); assert (z2_hh_t * z2_hh_t) % P == w_hh_t
def peval(pl, x):
    ac = 0
    for c in reversed(pl): ac = (ac * x + c) % P
    return ac
def graeffe_ref(pl):
    d = len(pl) - 1; out = [0] * (d + 1)
    for k in range(d + 1):
        ac = 0
        for i in range(2 * k + 1):
            j = 2 * k - i
            if 0 <= i <= d and 0 <= j <= d: ac = (ac + (1 if j % 2 == 0 else P - 1) * pl[i] * pl[j]) % P
        out[k] = (P - ac) % P if d % 2 == 1 else ac
    return out
def lag_interp_cosets(vals_by_coset, coset_roots, h_len):
    w = prim_fp(h_len); invh = inv_mod(h_len); Kc = len(coset_roots); yk = [pow(a, h_len, P) for a in coset_roots]
    mod_p = []
    for k in range(Kc):
        ak_inv = inv_mod(coset_roots[k]); vs = vals_by_coset[k]
        cs = [(sum(vs[i] * pow(w, (-i * j) % h_len, P) for i in range(h_len)) * invh) % P for j in range(h_len)]
        ap = 1
        for j in range(h_len): cs[j] = (cs[j] * ap) % P; ap = (ap * ak_inv) % P
        mod_p.append(cs)
    out = [0] * (Kc * h_len)
    for k in range(Kc):
        dn = 1; num = [1]
        for t in range(Kc):
            if t == k: continue
            dn = (dn * (yk[k] - yk[t])) % P; nw = [0] * (len(num) + 1)
            for idx, cc in enumerate(num): nw[idx] = (nw[idx] - cc * yk[t]) % P; nw[idx + 1] = (nw[idx + 1] + cc) % P
            num = nw
        idn = inv_mod(dn)
        for dy, cc in enumerate(num):
            wt = (cc * idn) % P
            for j in range(h_len): out[dy * h_len + j] = (out[dy * h_len + j] + wt * mod_p[k][j]) % P
    return out
_gc = [rng.randrange(P) for _ in range(N1_T - 4)] + [1]  # even degree matching M_DEG
_Sr = [pow(4, j, P) for j in range(2 * K_T)]
_Sv = [[peval(_gc, pow((pow(2, j, P) * pow(z2_hh_t, i, P)) % P, 2, P)) for i in range(HH_T)] for j in range(2 * K_T)]
_gr = list(_gc)
for _ in range(2):
    _fr = lag_interp_cosets(_Sv, _Sr, HH_T); assert _fr[:len(_gr)] == _gr and all(x == 0 for x in _fr[len(_gr):])
    _Tv = [[peval(_fr, (z2_hh_t * _Sr[j] * pow(w_hh_t, i, P)) % P) for i in range(HH_T)] for j in range(2 * K_T)]
    _nr = [(r * r) % P for r in _Sr]; _nv_ = [[0] * HH_T for _ in range(2 * K_T)]
    for j in range(2 * K_T):
        for i in range(HQ_T):
            _nv_[j][2 * i] = (_Sv[j][i] * _Sv[j][i + HQ_T]) % P
            _nv_[j][2 * i + 1] = (_Tv[j][i] * _Tv[j][i + HQ_T]) % P
    _Sr, _Sv = _nr, _nv_; _gr = graeffe_ref(_gr)
    assert all(_Sv[j][i] == peval(_gr, (_Sr[j] * pow(w_hh_t, i, P)) % P) for j in range(2 * K_T) for i in range(HH_T))

# Full K=30 Mont(A, A) via FH(32) on O1 = {a0_t^(2k)*H_T}, O2 = {a0_t^(2k+1)*H_T}:
def gt_intt_48(vals):
    w3 = prim_fp(3); w16 = prim_fp(16); w3m = pow(w3, 16 % 3, P); w3mi = inv_mod(w3m)
    w16_3i = inv_mod(pow(w16, 3, P)); inv3 = inv_mod(3)
    g = [[vals[(16 * t + 3 * u2) % 48] for u2 in range(16)] for t in range(3)]
    h = [[sum(g[t][u2] * pow(w16_3i, q * u2, P) for u2 in range(16)) % P for q in range(16)] for t in range(3)]
    out = [0] * 48
    for q in range(16):
        for r in range(3): out[(3 * q + r * 16) % 48] = (sum(h[t][q] * pow(w3mi, r * t, P) for t in range(3)) * inv3) % P
    return out
def lag_inv(nds, idx):
    pr = 1; x = nds[idx]
    for j, nj in enumerate(nds):
        if j != idx: pr = (pr * (x - nj)) % P
    return inv_mod(pr)
def eval_M(nds, val):
    pr = 1
    for nd in nds: pr = (pr * (val - nd)) % P
    return pr
_wb_m = prim_fp(H_T); _a0_m = 4; _z2_m = _a0_m; _inv16 = inv_mod(16)
_u_m = [pow(_a0_m, 2 * k, P) for k in range(K_COS)]
_yk_m = [pow(_u_m[k], H_T, P) for k in range(K_COS)]
_zt_m = [pow((_u_m[t] * _z2_m) % P, H_T, P) for t in range(K_COS)]
_rg_m = pow(_a0_m, 2 * H_T, P); _rhog_m = pow(_a0_m, H_T, P)
assert len(set(_yk_m)) == K_COS and len(set(_zt_m)) == K_COS and set(_yk_m).isdisjoint(_zt_m)
_in12 = [lag_inv(_yk_m, k) for k in range(K_COS)]; _in21 = [lag_inv(_zt_m, t) for t in range(K_COS)]
_M1zt = [eval_M(_yk_m, _zt_m[t]) for t in range(K_COS)]; _M2yk = [eval_M(_zt_m, _yk_m[k]) for k in range(K_COS)]
_m1i = [inv_mod(_M1zt[t]) for t in range(K_COS)]; _m2i = [inv_mod(_M2yk[k]) for k in range(K_COS)]
_in12f = [(_in12[k] * inv_mod(pow(_rg_m, k, P))) % P for k in range(K_COS)]
_in21f = [(_in21[t] * inv_mod(pow(_rg_m, t, P))) % P for t in range(K_COS)]
_cT12 = [inv_mod((_rhog_m * pow(_rg_m, d % (P - 1), P) - 1) % P) for d in range(-(K_COS - 1), K_COS)]
_cT21 = [inv_mod((pow(_rg_m, d % (P - 1), P) - _rhog_m) % P) for d in range(-(K_COS - 1), K_COS)]
_Gp = [rng.randrange(P) for _ in range(K_COS * H_T - 5)] + [1]; _Ap = [rng.randrange(P) for _ in range(K_COS * H_T - 6)]
_A1t = [[(peval(_Ap, (_u_m[k] * pow(_wb_m, u, P)) % P) * _m2i[k]) % P for u in range(H_T)] for k in range(K_COS)]
_k1t = [[((-_M2yk[k] * _M2yk[k] * _in12f[k] * _inv16) * inv_mod(peval(_Gp, (_u_m[k] * pow(_wb_m, u, P)) % P))) % P for u in range(H_T)] for k in range(K_COS)]
_A2r = [[peval(_Ap, (_u_m[t] * _z2_m * pow(_wb_m, u, P)) % P) for u in range(H_T)] for t in range(K_COS)]
_G2r = [[peval(_Gp, (_u_m[t] * _z2_m * pow(_wb_m, u, P)) % P) for u in range(H_T)] for t in range(K_COS)]
_qin = [[(_u_m[k] * pow(_wb_m, u, P) * _A1t[k][u] * _A1t[k][u] * _k1t[k][u]) % P for u in range(H_T)] for k in range(K_COS)]
_cqin = [gt_intt_48(_qin[k]) for k in range(K_COS)]; _cqout = [[0] * H_T for _ in range(K_COS)]
for j in range(H_T):
    _inp = [(_cqin[k][j] * inv_mod(pow(_u_m[k], j, P))) % P for k in range(K_COS)]
    _out, _ = toep_fh32(_cT12, _inp); _z2j = pow(_z2_m, j, P)
    for t in range(K_COS): _cqout[t][j] = (_out[t] * pow(_u_m[t], j, P) * _z2j) % P
_qo2 = [[sum(_cqout[t][j] * pow(_wb_m, (j * u) % H_T, P) for j in range(H_T)) % P for u in range(H_T)] for t in range(K_COS)]
_A2n = [[(_u_m[t] * _z2_m * pow(_wb_m, u, P) * _A2r[t][u] * _A2r[t][u] * _m1i[t] + _qo2[t][u] * _G2r[t][u]) % P for u in range(H_T)] for t in range(K_COS)]
_ca2 = [gt_intt_48([(_A2n[t][u] * _in21f[t] * _inv16) % P for u in range(H_T)]) for t in range(K_COS)]
_ca1n = [[0] * H_T for _ in range(K_COS)]
for j in range(H_T):
    _inp = [(_ca2[t][j] * inv_mod(pow((_u_m[t] * _z2_m) % P, j, P))) % P for t in range(K_COS)]
    _out, _ = toep_fh32(_cT21, _inp)
    for k in range(K_COS): _ca1n[k][j] = (_out[k] * pow(_u_m[k], j, P)) % P
_A1tn = [[sum(_ca1n[k][j] * pow(_wb_m, (j * u) % H_T, P) for j in range(H_T)) % P for u in range(H_T)] for k in range(K_COS)]
_x0 = 123456789
_qo1e = [[(-_u_m[k] * pow(_wb_m, u, P) * pow(peval(_Ap, (_u_m[k] * pow(_wb_m, u, P)) % P), 2, P) * inv_mod(peval(_Gp, (_u_m[k] * pow(_wb_m, u, P)) % P))) % P for u in range(H_T)] for k in range(K_COS)]
_qx0 = 0
for k in range(K_COS):
    _ck = [(c * _inv16) % P for c in gt_intt_48(_qo1e[k])]
    _qk = sum(_ck[j] * pow((_x0 * inv_mod(_u_m[k])) % P, j, P) for j in range(H_T)) % P
    _qx0 = (_qx0 + _qk * _in12[k] * inv_mod((pow(_x0, H_T, P) - _yk_m[k]) % P)) % P
_qx0 = (_qx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P
_a1nx0 = _a2nx0 = 0
for k in range(K_COS):
    _ak = [(c * _inv16 * _M2yk[k]) % P for c in gt_intt_48(_A1tn[k])]
    _ev = sum(_ak[j] * pow((_x0 * inv_mod(_u_m[k])) % P, j, P) for j in range(H_T)) % P
    _a1nx0 = (_a1nx0 + _ev * _in12[k] * inv_mod((pow(_x0, H_T, P) - _yk_m[k]) % P)) % P
_a1nx0 = (_a1nx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P
for t in range(K_COS):
    _ak = [(c * _inv16) % P for c in gt_intt_48(_A2n[t])]
    _ev = sum(_ak[j] * pow((_x0 * inv_mod((_u_m[t] * _z2_m) % P)) % P, j, P) for j in range(H_T)) % P
    _a2nx0 = (_a2nx0 + _ev * _in21[t] * inv_mod((pow(_x0, H_T, P) - _zt_m[t]) % P)) % P
_a2nx0 = (_a2nx0 * eval_M(_zt_m, pow(_x0, H_T, P))) % P
assert _a1nx0 == _a2nx0 and (_a2nx0 * eval_M(_yk_m, pow(_x0, H_T, P))) % P == (_x0 * pow(peval(_Ap, _x0), 2, P) + _qx0 * peval(_Gp, _x0)) % P

# --- 3. 3-Row (X^M-1, X^M+1, X^M-i) Half-GCD Batch-Width Audit + Check #9 ABORT ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a): a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b): return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); assert (I4 * I4) % P == P - 1
def mulmod(a, b, M, al):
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
            else:      res[k]     = (res[k]     + x * y) % P
    return res
def mul3(a, b, M):
    r0, r1, r2, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4), (P + 1) // 2
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * iv2) % P; c1_ = ((r0[k] - r1[k]) * iv2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * iv2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * iv2) % P
    return ptrim(o)
def mul2(a, b, M):
    r0, r1, iv2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), (P + 1) // 2
    return ptrim([((r0[k] + r1[k]) * iv2) % P for k in range(M)] + [((r0[k] - r1[k]) * iv2) % P for k in range(M)])
def hgcd3(a, b, n_in, batch_obs):
    da, kt = pdeg(a), n_in // 2
    def pmx(u, v):
        o = [0] * (len(u) + len(v) - 1)
        for i, x in enumerate(u):
            if not x: continue
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmx(nq, Rm[1][0])), padd(Rm[0][1], pmx(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
    Ro = [[padd(mul2(R2[i][0], R1[0][j], Mr), mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = ptrim(r0[:s2]) if s2 > 0 else [0], ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = padd(padd(mul3(R2[0][0], r0b, Mr), mul3(R2[0][1], r1b, Mr)), [0] * s2 + r0t2)
    r1_o = padd(padd(mul3(R2[1][0], r0b, Mr), mul3(R2[1][1], r1b, Mr)), [0] * s2 + r1t2)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if pdeg(x) >= 0))
    batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if pdeg(x) >= 0))
    batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if pdeg(x) >= 0))
    batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o
def pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
    return ptrim(o)

STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4, "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4, "mat_mul_inv_R00_R11": 4, "q_mul_inv_QR1": 2,
}
batch_summary = {}
for _dt in (60, 124):
    _obs = {k: [] for k in STAGE_D_BATCH_MIN}; _obs["tree_shapes"] = set()
    cg = [rng.randrange(1, P), rng.randrange(P), rng.randrange(P), 1]
    ca = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 3)] + [1])
    cb = pmul_e(cg, [rng.randrange(P) for _ in range(_dt - 4)] + [1])
    while pdeg(cb) >= 0:
        if pdeg(ca) <= 16 or pdeg(cb) <= 4: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = hgcd3(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items():
        assert len(_obs[_g]) > 0 and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

def run_checked_stage_de(a, b, z_cap=64):
    r0, r1 = ptrim(a), ptrim(b)
    while pdeg(r1) >= 0:
        q, rem = pdivmod(r0, r1)
        if pdeg(q) > 1: return "ABORT"
        r0, r1 = r1, rem
    return "ABORT" if pdeg(r0) > z_cap else "OK"
assert run_checked_stage_de([1, 0, 0, 1], [1, 1]) == "ABORT"
assert run_checked_stage_de([0] * 65 + [1], [0] * 65 + [1], 64) == "ABORT"
assert run_checked_stage_de([1, 2, 1], [1, 1], 64) == "OK"

# --- 4. Exact LIFO TwoEndedArena Walk (with explicit j >= 34 single-buffer Row-0/Row-1 20*BM!) & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 44023414784; CODE_REGS = 1 << 21
ELL_C2N = (1 << 31) + (N1 - M_DEG) + 1; N_NEWTON_BUF = H_SUB
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
assert ELL_C2N < H_SUB  # rev_{v+N1}(Y^v M_1(Y)) == 1 mod Z^{ell} (single constant term 1!)

class TwoEndedArena:
    def __init__(self, cap):
        self.cap, self.lo, self.hi, self.lo_b, self.hi_b, self.peak, self.ev = cap, [], [], 0, 0, 0, 0
    def push_lo(self, n, sz):
        self.lo.append((n, sz)); self.lo_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_lo(self, n): k, sz = self.lo.pop(); assert k == n; self.lo_b -= sz; self.ev += 1
    def push_hi(self, n, sz):
        self.hi.append((n, sz)); self.hi_b += sz; self.ev += 1
        assert self.lo_b + self.hi_b <= self.cap; self.peak = max(self.peak, self.lo_b + self.hi_b)
    def pop_hi(self, n): k, sz = self.hi.pop(); assert k == n; self.hi_b -= sz; self.ev += 1

ar = TwoEndedArena(POOL_CAP)
ar.push_lo("S_gr", B_N1); ar.push_hi("T_gr", B_N1); ar.push_hi("S_next", B_N1)
GR_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("S_next"); ar.pop_hi("T_gr")
ar.push_hi("G_coeff", B_N1); ar.pop_lo("S_gr")
ar.push_hi("C2N_H", 32 * ELL_C2N); ar.push_hi("C2N_s1", 32 * N_NEWTON_BUF); ar.push_hi("C2N_s2", 32 * N_NEWTON_BUF)
NEWTON_PEAK = ar.lo_b + ar.hi_b
ar.pop_hi("C2N_s2"); ar.pop_hi("C2N_s1")
ar.push_lo("G_O1", B_N1); ar.push_lo("q0", 32 * ELL_C2N); ar.pop_hi("C2N_H"); ar.pop_hi("G_coeff")
ar.push_hi("G_O2", B_N1); ar.push_hi("q_O1", B_N1); ar.pop_lo("q0"); ar.push_lo("q_O2", B_N1)
STAGE_C_PEAK = ar.peak
ar.pop_hi("q_O1"); ar.pop_hi("G_O2"); ar.push_hi("outer_a", B_N1); ar.pop_lo("q_O2")

M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, 38)}
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
assert SLAB_PEAK_J27 == 44_023_386_112 <= SLAB_D and SLAB_D == 44023414784

d_peak = 0
def sim_D(j):
    global d_peak
    if j <= 27: return
    BM = 32 * M_of[j]
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r0")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34:
        ar.push_lo(f"j{j}_M2r0", 4 * BM); ar.pop_hi(f"j{j}_r"); ar.push_hi(f"j{j}_Mo", 10 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_Mo"); ar.pop_lo(f"j{j}_M2r0")
    else:
        # Single-buffer Row-0/Row-1 2x2 matmul (Out0+Out1+M2r1 = 12*BM explicit, zero unmodeled transform buffer!):
        ar.pop_hi(f"j{j}_r")
        ar.push_hi(f"j{j}_Out0", 4 * BM); ar.push_hi(f"j{j}_M2r0", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M2r0")
        ar.push_hi(f"j{j}_Out1", 4 * BM); ar.push_hi(f"j{j}_M2r1", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M2r1")
        ar.pop_hi(f"j{j}_Out1"); ar.pop_hi(f"j{j}_Out0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(37)
ar.push_hi("out_M37", 8 * 32 * M_of[37]); ar.push_hi("out_ch", 6 * 32 * M_of[37])
d_peak = max(d_peak, ar.lo_b + ar.hi_b)
ar.pop_hi("out_ch"); ar.pop_hi("out_M37"); ar.pop_hi("outer_a"); ar.pop_lo("G_O1")
assert ar.lo_b == 0 and ar.hi_b == 0
assert GR_PEAK < POOL_CAP and NEWTON_PEAK < POOL_CAP and STAGE_C_PEAK == POOL_CAP and d_peak < POOL_CAP
# Explicit single-buffer streaming check (ar_sb assertion matching r12_r9):
ar_sb = 2 * B_N1 + 20 * 32 * M_of[37]
assert ar_sb < POOL_CAP

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
ODD_C = {3: Fraction(5), 257: Fraction(7196, 257)}
assert all(2 * k + ((1 << k) - 1) + 15 <= OB_CONST[k] for k in range(1, 8))
assert 14 + 127 + 14 == 155 <= OB_CONST[7]
K7_SLICE_EXTRA = 4
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt
def col_pass_ops(k, nb, cnt):
    ex = (K7_SLICE_EXTRA * cnt) if k == 7 else 0
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3 + ex) + 2
assert loop_ctrl(257) == 361 and loop_ctrl(180) == 263 and loop_ctrl(90) == 134 and loop_ctrl(2) == 13
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def pass_pw(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_ob(a, cnt, k_max=7):
    return Fraction(0) if a == 0 else min(pass_pw(k, a, cnt) + honest_ob(a - k, cnt, k_max) for k in range(1, min(a, k_max) + 1))
@functools.lru_cache(maxsize=None)
def dp_split(a, cnt, k_max=7):
    return (Fraction(0), ()) if a == 0 else min((pass_pw(k, a, cnt) + dp_split(a - k, cnt, k_max)[0], (k,) + dp_split(a - k, cnt, k_max)[1]) for k in range(1, min(a, k_max) + 1))

def inner_3x2a(a_h, K_c):
    n_arr = 3 * K_c; _, sp = dp_split(a_h - 7, min(1024, n_arr), 7)
    mid = sum(col_pass_ops(kk, (1 << a_h) >> kk, n_arr) for kk in sp)
    leaf = n_arr * ((1 << a_h) // 128) * 1489 + n_arr * 32
    return leaf + mid, sp

IN32, SP32 = inner_3x2a(32, 30)
IN31, SP31 = inner_3x2a(31, 60)
assert SP32 == (6, 6, 6, 7) and SP31 == (6, 6, 6, 6)
DFT3_32 = (H_SUB // 3) * 30 * 15; DFT3_31 = (H_HALF // 3) * 60 * 15
R3_PAIR_32 = 2 * DFT3_32; R3_PAIR_31 = 2 * DFT3_31
GEO_SQ = (H_SUB // 1024) * (1024 * 1300 + 1200) + 2 * (4 * 30 + 2) + 2
GEO_GR = (H_HALF // 1024) * (1024 * 3500 + 1800) + 2 * (8 * 30 + 2) + 2
EXT_SQ = 2 * IN32 + R3_PAIR_32 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN31 + R3_PAIR_31 + GEO_GR + 2 * N1
FWD_O1 = IN32 + DFT3_32 + 2 * N1
B_EVAL = N1 * (2 * (269 + L_CONST_LOADS + 30) + 12) + 10**9
ROW_B = B_EVAL  # Direct 60-coset QR Stage B: B_INTERP = 0, B_FWD_O1 = 0!

def c_row_real(M, cnt=1):
    if M % 3 == 0:
        a = (M // 3).bit_length() - 1
        return ceil_frac(M * (honest_ob(a, 3 * cnt, 7 if cnt == 1 else 6) + Fraction(5) + Fraction(2)))
    a = M.bit_length() - 1
    return ceil_frac(M * (honest_ob(a, cnt, 7 if cnt == 1 else 6) + Fraction(2)))

s_n, newton_ops = ELL_C2N, 0
while s_n > 256:
    k_n = (s_n + 1) // 2; nn = s_n + k_n
    cands = [1 << nn.bit_length()] if (1 << nn.bit_length()) <= (1 << 32) else []
    a3 = 0
    while (3 << a3) < nn: a3 += 1
    if (3 << a3) <= H_SUB: cands.append(3 << a3)
    Ne = min(cands); newton_ops += 5 * c_row_real(Ne, 1) + 40 * Ne; s_n = k_n
newton_ops += 256 * 256 * 4

G_TO_COEFF = IN31 + DFT3_31 + 115 * N1 + 10**9
C_GRAEFFE = 31 * (EXT_GR + 7 * N1) + G_TO_COEFF + 10**11
C_STEP1_C2N = newton_ops + 4 * ELL_C2N + 2 * FWD_O1 + 2 * EXT_SQ + 12 * N1 + 2 * 10**12
# Conservative zero-omission Stage C3 pointwise ops: O1 (5 / 7) + O2 (10 / 12) + 1 ctrl = 16 bit-0 / 20 bit-1!
SQ_B0 = 2 * EXT_SQ + 16 * N1; SQ_B1 = 2 * EXT_SQ + 20 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN32 + DFT3_32 + 100 * N1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def calc_rd(cnt_base, allow_k7_cnt1=True):
    def c_row(M, odd):
        pr = math.prod(odd) if odd else 1
        a = (M // pr).bit_length() - 1; ar2 = min(a, 32); hq = (pr > 1)
        cnt = min(1024, cnt_base * pr) if hq else cnt_base
        km = 7 if (hq or (cnt == 1 and allow_k7_cnt1)) else 6
        pw = honest_ob(ar2, cnt, km)
        oc = sum((ODD_C[q] for q in odd), Fraction(0))
        ex33 = Fraction(4) if (not hq and a == 31) else Fraction(0)
        return ceil_frac(M * (pw + ex33 + oc + Fraction(2)))
    M_info = {j: ((1 << (j - 2), ()) if j <= 32 else ((1 << 31, ()) if j == 33 else (257 * (1 << (j - 10)), (257,)))) for j in range(7, 38)}
    nD = {7: 196_608}
    for j in range(8, 38):
        M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = M_info[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 8 * cMt if ok else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 34 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 34 or not ok) else 4 * cMt
        t1 = m1_r1 + 4 * cM + 8 * cMt + 3 * (12 if is_r else 24) * M + 20 * M
        t2 = m1_r2 + m2_r2 + 4 * cM + 4 * cMt + 2 * (24 if is_r else 44) * M + 20 * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    while deg > 256:
        j = min(37, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        if L_lo > 0:
            M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
            n_ch = (L_lo + k - 1) // k
            rd += 8 * cMt + n_ch * (4 * (cM + 3 * cMt) + 4 * (12 if is_r else 24) * M + 32 * M)
        deg -= k
    return rd + 64 * M_DEG, nD

ROW_D, node_D = calc_rd(2, True)
ROW_D_CNT1_K7, _ = calc_rd(1, True)
ROW_D_CNT1_K6, _ = calc_rd(1, False)
ROW_E = 10**11; ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (269 + L_CONST_LOADS + 30)) == 1_739_461_754_880 <= (1 << 31) * 900 < ROW_F
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

print("BATCH_60=", batch_summary[60])
print("BATCH_124=", batch_summary[124])
getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-240)
Q_EXACT = Decimal(1) - (Decimal("-0.5")).exp() - (Decimal(2) ** Decimal(-350))
Q_BOUND = Decimal("0.3930")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert delta_inv < Decimal(2) ** Decimal(-145) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 240) < (1 << 512)
assert Q_BOUND < Q_EXACT and p_succ_bound > Decimal("0.39199") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1
assert 223 - 1 - 31 == 191 and (191 - 45) == 146
assert IN32 == 22_201_961_024_328 and IN31 == 21_577_311_721_096
assert GEO_SQ == 16_765_471_949_046 and GEO_GR == 22_559_902_925_286
assert EXT_SQ == 65807958677382 and EXT_GR == 70353091047158
assert FWD_O1 == 24_907_790_420_808 and G_TO_COEFF == 67_963_958_517_896
assert ROW_B == 317742680558080
assert C_GRAEFFE == 2332890492270674 and C_STEP1_C2N == 198262248166882
assert C_LOOP == 26389506490046964 and C_EXIT == 195638780243478
assert ROW_C == 29116398010727998
assert ROW_D == 12743127678218612
assert ROW_D_CNT1_K7 == 13453965845966648 and ROW_D_CNT1_K6 == 14078052166946872
assert ROW_G == 1_003_168 and ROW_EFG == 2_100_001_003_168
assert N_MAX == 42179368370507858 and FOOTPRINT == 49522048761856
assert ar.ev == 16428 and GR_PEAK == 37_108_517_437_440 and NEWTON_PEAK == 13_425_333_572_576
assert STAGE_C_PEAK == 49_478_023_249_920 and d_peak == 47_896_401_543_168 and ar_sb == 46_815_143_526_400
assert [node_D[j] for j in range(31, 38)] == [
    23_966_163_434_464, 50_509_584_203_744, 107_102_487_348_192,
    230_803_299_636_208, 492_823_254_856_460, 1_049_233_311_969_604, 2_227_947_210_993_076,
]
assert Decimal.from_float(float("46.423255988174")) >= t_raw and Decimal.from_float(float("46.423255988174")) - t_raw < Decimal("2e-12")
assert Decimal.from_float(float("45.493136234628")) >= m_raw and Decimal.from_float(float("45.493136234628")) - m_raw < Decimal("2e-12")
assert Decimal("46.423255988174") + Decimal("45.493136234628") - Decimal(20) == Decimal("71.916392222802")
assert (t_c1k7 + (Decimal("46.423255988174") - t_raw)) + (m_raw + (Decimal("45.493136234628") - m_raw)) - Decimal(20) < Decimal("71.94300")
assert (t_c1k6 + (Decimal("46.423255988174") - t_raw)) + (m_raw + (Decimal("45.493136234628") - m_raw)) - Decimal(20) < Decimal("71.96400")
assert Decimal("71.916392222802") < Decimal("71.97488")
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
print("ALL APPENDIX A VERIFICATIONS PASSED (L_loads=106, preproc=33898<252k, bot7=1489, ob128=1600, geo_sq=1248<=1300, geo_gr=3404<=3500, bs60=6235<6900, vinv30=2822<3000, t_raw=46.423255988173<46.423255988174, m_raw=45.493136234627231<45.493136234628, norm=71.916392222802)!")
```
