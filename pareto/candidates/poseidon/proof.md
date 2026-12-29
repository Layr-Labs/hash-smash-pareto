# Orchard Poseidon `r = 11` (`poseidon-orchard-r11-prefix-v1`): R16 Wave-11b Hardening (Unfused `q_hat` NTT Update, `1D M1r2_t`, Live `d0-d1>1` ABORT Guards, `_b7_wc` & Fermat `P-2` Receipts, `Nulltarnig` Probe) and `time_log2 = 46.47760`

**Revision R16 Summary (Wave-11b Hardening on Unsubmitted `R15` `1f92ddc3`, `0.00000` b Score Delta):**
1. **`B-1` (Unfused NTT-domain `q_hat` update of `R1q[1][0..1]` + `midQ_only` metering):** Explicitly implements, verifies bit-exact over Pallas `F_p` / `F_{p^2}`, and `_OpC`-meters the unfused in-place NTT-domain `q_hat` update (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` by pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`) across rows `0, 1` (`X^M - 1`, `X^M + 1`) with zero extra arena memory across every regime active in `r = 11`: **1D Real** (`j = 8..33`, `26*M + 5`) and **1D Herm `4m/3m`** (`j = 34..37`, calling real `_fp2_m4` -> `36*M + 8` and real Karatsuba `_fp2_m3` -> `40*M + 8`, zero add undercount; `2D_fp` is N/A because `J_MAX = 37 < 49`). Proves `midQ_only (21*M + 390) + q_hat <= lump[j] + (T2_LIN_* - base_t2) * M_j` across ALL `j = 8..37` (1D Real `j = 8..33`: `47*M+395 <= 76*M`; 1D Herm `j = 34..36` `4m/3m`: `57*M+398 <= lump[j] + 24*M - 1` / `61*M+398 <= lump[j] + 8*M - 1`; 1D Herm streaming `j = 37` `4m/3m`: `57*M+398 <= lump[37] + 20*M - 1` / `61*M+398 <= lump[37] + 4*M - 1`) and early-return `midQ_only + coeff qmul(M) = 35*M + 404 <= lump[j]` alone (`>= 63.751*M`).
2. **`M-1` (`j = 48` N/A; top-level `r = 11` tables itemized in `SLAB_D`):** Because `J_MAX = 37 < 48`, `j = 48` (`W_{2^33}`, `W_{2^31}^{k_r}` `34.36 GB` table, `sc_eff`, `g48` stepping, `_W31_gt`) and the `43` factor (`j >= 42`) are **N/A** for `r = 11`. All runtime tables (`L_LITS_B = 3,392` B, `W128_POW_B = 2,048` B, `FH16_TBL_B = 2,592` B, `KHAT128_B = 4,096` B, `BS60_TBL_B = 12,032` B, `VINV30_TBL_B = 28,800` B, `R257_KERNEL_B = 16,384` B, `W256_TBL_B = 12,288` B, `Z257_TBL_B = 16,448` B, `O2_UZ_BUF_B = 16,384` B [`8,256` B exact], `PRIM_ROOTS_32_B = 1,024` B, `J33_SPLIT_ROOTS_B = 128` B, `DFT3_ROOTS_B = 64` B; total `TBL_BYTES_ITEMIZED = 115,680` B `<< 2 GiB` reservation inside `SLAB_D = 2^36`) are explicitly itemized and asserted inside Appendix A.
3. **`m-1` (`1D M1r2_t = 4*BM` push/pop on `hi` in `TwoEndedArena` for all `j <= 37`):** Pushes/pops `j{j}_M1r2_t = 4 * BM` on `hi` across all `j = 28..37` (`t1_live <= 25 * BM <= 30 * BM`; `j = 37` `t1 + 4*BM = 47,918,950,121,472` B = `96.8490%` of `POOL_CAP`; `d_peak = 49,022,756,716,544` B = `99.0799%` unchanged; `ar.ev = 22,572`, `+2,046` events vs R15's `20,526`), and verifies `j = 8..27` via `run_sub_arena()` matching `_sub_pk_ind(18) = 75,486,144` B plus closed-form `SUB_PK_M1R2 = 38,654,695,200` B (`+ 2 GiB = 40,802,178,848` B = `59.37%` of `SLAB_D = 68,719,476,736` B; `SLAB_PEAK_J27_OVF = 44,023,388,032` B = `64.06%`).
4. **`M-2` (Live `deg(q) <= 1` and `d0 - d1 > 1` `ABORT` guards + derived `Schlupfzahli`):** Upgrades `_hgcd3_moller` to return `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live guards across base-loop, base-exit, recursive pre-CRT3 (after `R1` and `R2`), post-unwrap early-return/main, inline `midQ`, and post-midQ early-return/main, verified by non-vacuous direct unit tests for all four guard classes (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`). Quantifies `Schlupfzahli` across all `48` outer windows (`40 / 48 = 83.3%` tight at `<= 1` coeff headroom, `min_hd = 1`, `0` aliasing) alongside the constructed `M = 64` `Schwelleschluepfer` crossing-quotient counterexample.
5. **`MAJOR-A` (`_b7_wc` derived base-case receipt + straight-line Fermat `P - 2` `330`w in `CODE_REGS`):** Derives `_b7_wc = 98,208 <= 196,608 = node_D[7]` (`64` deg-1 steps at `inv_mod = 381` + exact `7` ops/coeff matrix update) and itemizes straight-line Fermat `P - 2` (`_fermat_inv_w = 330` words = `10,560` B) in `CODE_REGS` (`1,136,704` B = `54.20%` shared; `1,595,712` B = `76.09%` `2x`-inlined `< 2,097,152` B).
6. **`H-BATCH-2` precision & `Nulltarnig` probe cleanliness:** Extracts pure module-level `_c_row_pure` stating exact `cnt` widths (`cnt = 2` for power-of-two `j = 8..33`, `k <= 6` strictly; `cnt = min(1024, 2 * 257) = 514` conservatively for Hermitian `j = 34..37`, `odd = (257,)`, `k <= 7` streamed 1 slice resident in `256` regs, `257` under `cnt_base = 1`), removes flat-grep phrases, and omits out-of-scope calibration keys in `experiments/exp_r11_probe.py` (zero `null` inside `observations`).

## 1. Headline Claim & Target Specification

We give a randomized algebraic collision-finding algorithm for `poseidon-orchard-r11-prefix-v1` (Orchard `P128Pow5T3` over the Pallas scalar field `F_p`, with `4` initial full rounds `0..3`, `r = 11` partial rounds `4..14`, and `4` final full rounds `60..63`; initial state `[nk, rho, 2^65]`; digest = canonical 32-byte little-endian encoding of state coordinate `0`), evaluated under `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (`C(11) = 216 + 21 * 11 = 447` canonical `F_p` ops per target compression, `2^20` B memory floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).

This Wave-11b revision **R16** hardens unsubmitted `R15` (`1f92ddc3`, itself repairing the depth `d >= 2` `moller3` defects on top of `R14` `57fe25f0` and superseded live `R13` `8c0bd892-8437-4d53-a523-0fb406c025b1`, `71.91880`) with **zero score increase** (`71.97240`): closes `B-1` (unfused NTT-domain `q_hat` update across `1D Real j = 8..33` and `1D Herm 4m/3m j = 34..37` calling real `_fp2_m3` = `40*M+8` and `_fp2_m4` = `36*M+8`), `M-1` (`j = 48` N/A, `115,680` B runtime tables itemized in `SLAB_D`), `m-1` (`1D M1r2_t = 4*BM` on all `j <= 37`, `ar.ev = 22,572`), `M-2` (all 4 live `ABORT` guard classes + `Schlupfzahli (48, 40, 0)` + `Schwelleschluepfer`), `MAJOR-A` (`_b7_wc = 98,208` + `330`w Fermat `P - 2` in `CODE_REGS`), `H-BATCH-2` (pure `_c_row_pure` exact `cnt`), and Wave-11d / `Nulltarnig` probe hygiene. All `R15` invariants (`M_j = M_info[j]` direct sizing, exact 3-coeff CRT3 unwrap `65` ops, `a[4M]` `7` ops, `R1_q[M]` `20` ops, metered `divmod + Q*R1`, `n1 = kt`, explicit `4`-row CRT `X^M - {1, -1, i, -i}`, streaming `20*BM_37` arena at `94.6181%`, `18` `_OpC` linear budgets, `M-1` cleanliness / `disc_cnt1 = False`, `K7_SLICE_EXTRA = 4`, `_meter_slice_loop(128) = 181`, `ODD_C = {3: 5.7, 257: 28.7}`, `DFT3 = 16`, `j = 33` `C33/C33_neg`, unconditional `claim.json` sync) remain intact. **R16** achieves **`71.97240`**, **`-0.00248` b** below live `R12` `f23b237b` (`71.97488`), **`-0.09571` b** below top rival `#1` `19a955ea` (`72.06811`), and **`-0.17278` b** below `accepted` `#1` `0c5e9659` (`72.14518`).

| Metric | Value | Verification |
| --- | ---: | --- |
| Target profile | `poseidon-orchard-r11-prefix-v1` | `r = 11`, `C(11) = 447`, `D = 5^17 = 762,939,453,125`, `m = (D - 1)/2 = 381,469,726,562` |
| Total primitive operations `N_max` | `43,777,477,615,850,940` | Exact integer sum of Section 8 rows (zero duplicate setup row, Appendix A) |
| **`time_log2`** (`log2(N_max / 447)`) | **`46.47760`** | Raw `46.4769073` (`+0.00069 b` upward margin); exact 80-digit Decimal check verified |
| Total memory footprint `FOOTPRINT` | `49,546,744,823,808` B | `POOL_CAP (49,478,023,249,920) + SLAB_D (68,719,476,736) + CODE_REGS (2,097,152)` |
| **`memory_log2_bytes`** | **`45.49480`** | Raw `45.4938555` (`+0.00094 b` upward margin); exact 80-digit Decimal check verified |
| **`normalizedTimeMemoryLog2`** | **`71.97240`** | `46.47760 + max(0, 45.49480 - 20) = 71.97240` (`-0.00248 b` vs `f23b237b`, `-0.09571 b` vs `19a955ea`, `-0.17278 b` vs `0c5e9659`) |
| `preprocessing_log2` | `20` | Offline literal derivation `33,898` ops (`<< 252,000`, charged at `1,000,000` inside `ROW_G`), `0` B advice |
| `success_probability` | `0.39199` | Conditional on `H-ONE` (`q = 0.3930` outward-rounded below `Q_EXACT = 0.393469340287...`) and `H-NORMAL` (`delta = 0.001`); proved `delta_inv < 2^-145`, `eps_coin < 2^-64`, `eps_coin_E <= 2^-55`, `eps_CZ < 2^-242` |

### Key Structural Architecture

1. **Pure-`F_p` Good-Thomas `3 x 2^32` Multi-Coset Domain (`K = 30, h = 3 * 2^32, N_1 = 386,547,056,640`):** Eliminates all `F_{p^2}` arithmetic, `Rader-257`, and `O_2` even/odd splits from Stages B and C (`pad = 1.01331x`). Setting `a_0 = 4^{2^{31}} mod P`, `O_1 = {a_0^{2k} H}` and `O_2 = {a_0^{2k+1} H}` are pairwise disjoint over Pallas `F_p`, and production `EXT_SQ` / `EXT_GR` execute and bill full `_OpC`-metered `IDFT_3 + DFT_3` (`16` ops per `3`-tuple = `5.333 <= 5.7 = ODD_C[3]`).
2. **Direct `60`-Coset QR Stage B (`B_INTERP = 0, B_FWD_O1 = 0`):** Evaluating `g_c(t)` directly on `S^(0) = {4^j H_{h/2} : j = 0..59}` supplies Graeffe step `0` immediately in value form (`ROW_B = 317,742,680,558,080`). All `31` Graeffe steps keep all `120` cosets `(S^(s), T^(s))` pairwise disjoint in Good-Thomas `(2t % 3, 2u)` / `(2t % 3, 2u + 1)` layout.
3. **Pure-Real `16/20` Montgomery + `T(30) = FH(32)` + `T(60)` via `128`-pt `BOT7`:** `FH(32) = 3 x FH(16)` (`81` resident + `162` streamed non-resident leaf constants, DAG peak `64 + 81 + 1 + 4 = 150 <= 256` field regs, `182 <= 256` pinned IO) runs `T(30)` in metered `1,248 <= 1,300` ops/pos. `T(60)` embeds into `128`-pt cyclic convolution (`W128_POW[0..63]` shared, `128` streamed `khat128` loads, `197 <= 256` regs) in metered `3,404 <= 3,500` ops/pos. Stage C `C_LOOP` executes `191` pure-real Montgomery squarings (`146` bit-0 at `16` ops/word + `45` bit-1 at `20` ops/word), with `ell = 7,224,813,727 < H` and `newton_ops = 10,253,480,346,504` (updated for `ODD_C[3] = 5.7`). `ROW_C = 29,224,334,833,841,148`.
4. **Honest Moller Internal `3`-Row / Outer `4`-Row CRT Stage D (`j_max = 37`, Streaming `20 * BM_37`):** Internal recursion uses `_hgcd3_moller` with `n1 = kt` and **`M_j = M_info[j]` passed directly** (zero `bit_length()` doubling ever; asserted `Mr <= M_info[j_cur]` and `Mr_child == M_{j-1}` at depths `d = 0..3`), `_fold3_lin = 18 * M`, `_fold4to3_lin = 30 * M`, `CRT3 <= 26 * M` (true `t1` delta `+4 * M`), exact **`O(1)` 3-coeff CRT3 unwrap** (`r0: X^{3M}, X^{3M+1}; r1: X^{3M}`, `_OpC`-metered `65` ops incl. `ld/st/ctrl`), explicit `a[4*M]` (`7` ops) and `R1_q[M]` (`20` ops) boundary folds, and `_OpC`-metered fused 1-pass `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q*R1` (`53.125*M` at `M=32`, `44.884*M` at `M=86`, `<= 63.751*M`). Only `j < 34` retains Child 1 `M1r0/M2r0` NTTs in `TwoEndedArena` (`T2_LIN_R = 92` incl. `+8*M` out-of-place copy + `20` ops `R1_q[M]`); `j >= 34` drops and re-transforms `M1r0` (`4*cM + 8*cMt`). At `j = 37`, internal `t2` streams `M2_p (2*BM) + M1_q (2*BM)` (`20*BM_37`, `T2_LIN_H_STREAM = 196`, extra `4*cM + 4*cMt`), and all `4` outer windows (`w = 0..3`, `n_ch = 4, 3, 2, 1`) execute `2row_top` mod `X^{2M} - 1` followed by top-down **4-row CRT `X^M - {1, -1, i, -i}`** chunks inside **`20 * BM_37`** (`out_M_coeff = 8*BM_37` strictly on `hi`, `OUT_PK = 46,815,143,526,400` B = **`94.6181%`** of `POOL_CAP`, `2.66 TB` headroom; un-streamed `30*BM_37 = 116.9271%`, `26*BM_37 = 108.0035%`, and `lo`-pin `38*BM_37 = 134.7743%` all asserted to OOM). `d_peak = 49,022,756,716,544` B (`99.0799%` of `POOL_CAP`, `455,266,533,376` B headroom). `ROW_D = 14,233,300,100,448,544`.

---

## 2. Field Invariants, Register File, and Cost Model

The Pallas prime is `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`.
Verified exact factorization invariants:
- `2^32 || (P - 1)` (`(P - 1) % 2^32 == 0` and `(P - 1) % 2^33 != 0`), so `P - 1 = 2^32 * Q_odd` where `Q_odd` is a `223`-bit odd integer with bit `222 = 1`, bits `221..94` all `0` (`Q_odd >> 94 == 2^128`), and `popcount(Q_odd) = 46`.
- `3 | (P - 1)`, `gcd(5, P - 1) == 1`, and `257 | (P + 1)`, so `3 * 2^32 | (P - 1)` and `2^33 * 3 * 257 | (P^2 - 1)`.
- `BETA = 5` is a verified QNR mod `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)` with Frobenius conjugation `(a + b u)^P = a - b u`.
- At `j = 33` (`M_33 = 2^31`), Rows 2 and 3 (`X^{2^31} - i` and `X^{2^31} + i`) use verified `W_{2^33}` real split roots `C33` and `C33_neg` (`fp2_pow((0, C33), 2^31) == (i, 0)`, Frobenius-closed, `1.0x` real storage, `ex33 = 7` ops/word in `c_row`).
- All `60` Graeffe coset pairs `(S^(s), T^(s))` (`s = 0..31`, `120` cosets of `H_{h/2} = 3 * 2^31`) are pairwise disjoint; `O_1` and `O_2` are pairwise disjoint with `R_C^k != 1` (`k = 1..29`), `RHO_C not in {1, -1}`, and `R_G31^k != 1` (`k = 1..59`).

### Register-File Audit (`387` words = `256` field + `131` integer)

Every field op (`ADD`, `SUB`, `MUL`) and memory load/store counts as `1` primitive op; loop/address control is explicitly charged via `loop_ctrl(cnt) = 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2 + cnt` (`loop_ctrl(257) = 361`, `loop_ctrl(180) = 263`, `loop_ctrl(90) = 134`, `loop_ctrl(2) = 13`, `_meter_slice_loop(128) = 181`). Every kernel strictly obeys `<= 256` simultaneously live field registers:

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
| Real-to-Hermitian `Rader-257` (Stage D `j = 34..37`, `W_128` resident) | `128` | `63` (`W_128` powers) | `2` | **`193 <= 256`** |
| Stage E Cantor-Zassenhaus (`deg(h) <= Z = 64`) | `64` | `64` | `64` | **`192 <= 256`** |

**`M-1` cleanliness and `m-1` hardening:** `OB_PER_POS[k] = 3 * k * 2^{k-1} + 2 * 2^k` carries **zero** `-(2^kl - 1)/2^kl` trivial-twiddle discount (asserted verbatim in Appendix A). `OB_CONST = {1: 18, 2: 24, 3: 29, 4: 45, 5: 77, 6: 141, 7: 269}` satisfies `2k + (2^k - 1) + 15 <= OB_CONST[k]` for all `k = 1..7`, and `col_pass_ops(7, nb, cnt)` charges `K7_SLICE_EXTRA * cnt = 4 * cnt`. Real `Rader-257` is `_OpC`-metered with `_meter_slice_loop(128) = 181`, `charge_2pass = True`, and `W_128` (`63` regs) resident (`193 <= 256` regs; `7,351` fwd / `7,355` inv `<= 7,376 = ceil(28.7 * 257)`, `ODD_C[257] = 28.7`, precomp `_dm257 = 4,868 << C_SETUP = 10^11`). `DFT_3` is `_OpC`-metered at `16` ops per `3`-tuple (`5.333 <= 5.7 = ODD_C[3]`). Straight-line `CODE_REGS` byte estimate (incl. `_fermat_inv_w = 330` words = `10,560` B straight-line Fermat `P - 2`) is `1,136,704` B (`54.20%`) shared / `1,595,712` B (`76.09%`) `2x`-inlined `Rader-257`, both strictly `< 2,097,152` B.

---

## 3. Stages A & B: Bypass Line, `269`-Arith + `106`-Load Scaled `L(W)`, and Direct `60`-Coset QR Stage B

### 3.1 Bariant-Bouvier-Leurent-Perrin Two-Round Bypass Line
Along `st_2(W) = st_c + W * st_w`, `W -> tau = W^{5^{-1} mod (P-1)} -> (nk, rho)` maps the `r = 11` Orchard digest to `f_D(W) in F_p[W]` of exact degree `D = 5^17 = 762,939,453,125` with nonzero leading coefficient `a_D`. Drawing a uniform centre `c in F_p` (`64` independent `255`-bit draws, `eps_coin < 2^{-64}`), `g_c(t) = (f_D(c + s) - f_D(c - s)) / (2 s)` (`t = s^2`) has exact even degree `m = 381,469,726,562`, leading coefficient `a_D`, and constant term with leading `c`-term `D * a_D * c^{2m}`.

### 3.2 Exact `269`-Arith + `106`-Load Scaled Sparse Line Program `L(W)` (`F-COST-LOADS`)
Backward sparse MDS factorization across the `11` partial rounds plus column-`0` row-scale pulling produces `L(W) = OUT_SCALE^{-1} * f_D(W)` with **`269` canonical `F_p` arithmetic ops (`105 ADD + 164 MUL`)** plus **`106` nontrivial constant-literal loads** (`98` distinct, `0` in `{0, 1}`), totaling `375` ops per call before `+30` state/loop overhead (`200/200` bit-exact vs `verifier/poseidon.py:digest(..., 11)`). Offline derivation of all `113` literals is `OpMeter`-counted at **`33,898` ops (`<< 252,000 << 1,000,000` in `ROW_G`)**.

### 3.3 Direct `60`-Coset QR Stage B (`ROW_B = 317,742,680,558,080`, `B_INTERP = B_FWD_O1 = 0`)
With `H = 3 * 2^32`, `HH = H/2 = 3 * 2^31`, `K = 30`, and `N_1 = K * H = 386,547,056,640 >= m + 1` (`pad = 1.01331x`), evaluating `g_c(t)` directly on `S^(0) = {4^j H_{HH} : j = 0..59}` at `2 * (269 + 106 + 30) + 12 = 822` ops/point yields:
`ROW_B = B_EVAL = 822 * N_1 + 10^9 = 317,742,680,558,080` (`0.726%` of `N_MAX`).

---

## 4. Stage C: Good-Thomas `3 x 2^32`, `FH(32)` & `128`-pt `BOT7`, and Pure-Real `16/20` Montgomery

### 4.1 Inner Good-Thomas `3 x 2^a` Kernels & `_OpC`-Metered `DFT_3` (`16` ops/`3`-tuple)
- **`IN32` (`K = 30`, `n_arr = 90`, `a = 32`, DP `(6, 6, 6, 7)|BOT7`):** `IN32 = 22,201,961,024,328`.
- **`IN31` (`2K = 60`, `n_arr = 180`, `a = 31`, DP `(6, 6, 6, 6)|BOT7`):** `IN31 = 21,577,311,721,096`.
- **`DFT3_32 = DFT3_31 = 2,061,584,302,080`** (`16` ops per `3`-tuple = `5.333 <= 5.7 = ODD_C[3]`, hardened from R13's `15`); `EXT_SQ` and `EXT_GR` execute full `IDFT_3 + DFT_3 = 2 * DFT3 = 4,123,168,604,160`.
- **`GEO_SQ` (`T(30)` via `FH(32)`):** metered `1,248 <= 1,300` ops/pos (`81` resident + `162` streamed const loads, DAG `150 <= 256` regs): `GEO_SQ = 16,765,471,949,046`.
- **`GEO_GR` (`T(60)` via `128`-pt cyclic conv):** metered `3,404 <= 3,500` ops/pos (`197 <= 256` regs): `GEO_GR = 22,559,902,925,286`.
- **Totals:** `EXT_SQ = 66,065,656,715,142`; `EXT_GR = 70,610,789,084,918`; `FWD_O1 = 25,036,639,439,688`.

### 4.2 Stage C Phase Breakdown (`ROW_C = 29,224,334,833,841,148`)
- **Phase C1 (`31` Graeffe steps + `G_TO_COEFF`):** `G_TO_COEFF = IN31 + DFT3_31 + 115 * N_1 + 10^9 = 68,092,807,536,776`; `C_GRAEFFE = 31 * (EXT_GR + 7 * N_1) + G_TO_COEFF + 10^{11} = 2,341,007,980,460,114`.
- **Phase C2 (Step-1-first C2N, `v = 2^{31}`, `ell = 7,224,813,727 < H`):** `newton_ops = 10,253,480,346,504` (using `ODD_C[3] = 5.7` in `c_row_real`); `C_STEP1_C2N = 199,125,536,590,752`.
- **Phase C3 (`191` pure-real Montgomery squarings, `146` bit-0 + `45` bit-1):** `SQ_B0 = 138,316,066,336,524`, `SQ_B1 = 139,862,254,563,084`, `C_LOOP = 26,487,947,140,471,284`.
- **Phase C4 (Exit & Online Setup):** `C_EXIT = 196,154,176,318,998`, `C_SETUP = 100,000,000,000`.

---

## 5. Stage D: Moller Internal `3`-Row / Outer `4`-Row CRT `(X^M-1, X^M+1, X^M-i, X^M+i)` Half-GCD (`ROW_D = 14,233,300,100,448,544`)

### 5.1 Moller Pure-Matrix HGCD (`_hgcd3_moller`), `M_info[j]` Direct Sizing, Exact 3-Coeff CRT3 Unwrap, Outer `2row_top`, Streaming `20 * BM_37`, and `18` `_OpC` Linear Budgets
- **Internal Moller recursion (`_hgcd3_moller`):** Uses `i = W_4 in F_p`, `M_j = 2^{j-2}` (`j = 8..32`), `M_{33} = 2^{31}` (`C33/C33_neg` split roots, `ex33 = 7`), and `M_j = 257 * 2^{j-10}` (`j = 34..37`, verified `3*M_j - 1 >= 3*2^{j-2} + 1` and `4*M_j >= 2^j + 1`). Always passes `n1 = kt` (never `kt + (kt & 1)`) and **`M_j = M_info[j]` directly** (no `bit_length()` `_choose_Mr` doubling ever; asserted `Mr <= M_info[j_cur]` and `Mr_child == M_{j-1}` at depths `d = 0, 1, 2, 3`). Returns matrix `R` only (eliminating `Apply 2`). Apply 1 uses `_fold4to3_lin = 30 * M` (vs `_fold3_lin = 18 * M`, `CRT3 <= 26 * M`, true `t1` delta `+4 * M` after dropping `add_r = 8 * M`) modulo `(X^M - 1)(X^M + 1)(X^M - i) = X^{3M} - i X^{2M} - X^M + i`. At depth `d >= 2` on real levels `j = 8..33` (`M_j = 2^{j-2}`, `n_in = 2^j - 1` or `2^j`), `R2` receives `len(a) = 4*M_j + 1` (explicitly folded into slot `0` across all 3 rows as `+a[4*M_j]` since `g^4 = 1` for `g in {1, -1, i}`, `_OpC`-metered `7` ops), normal `deg(q) = 1` HGCD yields `deg(r0_ex) <= 3*M_j + 1` and `deg(r1_ex) <= 3*M_j`, and `R1_q = Q * R1` can reach `deg(R1_q) = M_j` (explicitly folded in `t2` mod `X^M - {1, -1}`, `_OpC`-metered `20` ops). All three overflow coefficients (`c0_0 = r0[3M]`, `c0_1 = r0[3M+1]`, `c1_0 = r1[3M]`) are recovered in `O(1)` via `p_{3M+t} = i * (y[t] - p_t)` (`t in {0, 1}` on `r0`, `t = 0` on `r1`) using low-degree products `p0_0, p0_1, p1_0` (`_OpC`-metered **`65` ops** incl. `19 ld, 14 mul, 14 add, 12 st, 6 ctrl`; `+7` ops for `a[4*M_j]` fold = `72` ops total, inside `T1_LIN_R = 116` and `T1_LIN_H = 160`). At `j = 8..33` the extra overflow words (`+96` B on `r`, `+128` B on `M1c/M2c`) are negligible (`<< 455 GB` headroom); at `j = 34..37`, `M_j = 257 * 2^{j-10}` provides `> 16M` words of slack (`deg(r0_ex) <= 3*M_j - 1`, `deg(r1_ex) <= 3*M_j - 1`, `deg(R1_q) <= M_j - 1`, zero extra words needed). Verified bit-exact at depths `d = 0, 1, 2, 3` over Pallas `F_p` for `j = 8, 9, 10` across `n_in in (2*k, k, 2^j - 1, 2^j, 4*M_j)` and `dbo in {1, 2}` (hitting all three nonzero unwrap paths: `c0_top0 = 90, c0_top1 = 78, c1_top0 = 78`, `len_a_4M1 = 60`, `deg_R1q_M = 60`, `0` fails), and verbatim against `_hgcd3_h` on `j = 8, 9` (`n_in = 2*k`).
- **Metered `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q*R1`, unfused NTT-domain `q_hat` update (`B-1`), and derived `_b7_wc` (`MAJOR-A`):** Inside `nD[j]`, the explicit `+ 32 * (1 << (j - 1))` term (`64.000*M` for `j <= 33`, `63.751*M` for `j = 34..37`) covers Branch A fused 1-pass `deg-1 divmod(3M+1, 3M)` (`inv_mod = 381 >= 330` Fermat `P - 2`) plus coeff-domain ptr-swap `Q*R1` (`53.125*M` at `M = 32`, `44.884*M` at `M = 86`, `40.000*M` asymptotic) **and** Branch B (`B-1`) unfused in-place NTT-domain `q_hat` update of `R1q[1][0..1]` (`R1q_ntt[r][0][c] = R1_ntt[r][1][c]` pointer swap; `R1q_ntt[r][1][c] = R1_ntt[r][0][c] + q_hat * R1_ntt[r][1][c]`, zero extra arena memory): `midQ_only = 21*M + 390`, early-return `qmul(M) = 14*M + 14` (`35*M + 404 <= lump[j]` alone), `u1r = 26*M + 5` (1D Real `j = 8..33`), `u1h4 = 36*M + 8` (1D Herm `4m` via `_fp2_m4`), and `u1h3 = 40*M + 8` (1D Herm `3m` via Karatsuba `_fp2_m3`, `4 mul + 5 add = 9` ops, zero add undercount; `2D_fp` is N/A because `J_MAX = 37 < 49`). Verified across ALL `j = 8..37` (`1D Real j = 8..33`: `47*M+395 <= lump[j] + (T2_LIN_R - 80)*M`; `1D Herm j = 34..36`: `57*M+398 <= lump[j] + (T2_LIN_H - 120)*M - 1` / `61*M+398 <= lump[j] + (T2_LIN_H - 136)*M - 1`; `1D Herm j = 37` streaming: `57*M+398 <= lump[37] + (T2_LIN_H_STREAM - 176)*M - 1` / `61*M+398 <= lump[37] + (T2_LIN_H_STREAM - 192)*M - 1`). Base-case `j = 7` worst case is derived directly: `_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - st)) + 2 * (st + 2) * 7 for st in range(64)) = 98,208 <= 196,608 = node_D[7]`.
- **Physical `M1r0/M2r0` retention, `1D M1r2_t = 4*BM` (`m-1`), & `j = 37` streaming `t2`:** Only `j < 34` retains Child 1's `M1r0/M2r0` NTTs in `TwoEndedArena` (`m1_r1 = 8*cMt` when `ok and j < 34`, billing `+8*M` out-of-place `Out0/Out1` copy inside `T2_LIN_R = 92`). For `j >= 34`, `M1r0/M1r1` are dropped and re-transformed (`m1_r1 = 4*cM + 8*cMt`, `m1_r2 = 4*cM + 4*cMt`). All `j = 28..37` explicitly push/pop `j{j}_M1r2_t = 4 * BM` on `hi` inside `sim_D` (`t1_live <= 25 * BM <= 30 * BM`; `j = 37` `t1 + 4*BM = 47,918,950,121,472` B = `96.8490%` of `POOL_CAP`), and `j = 8..27` are verified by `run_sub_arena()` matching `_sub_pk_ind(18) = 75,486,144` B plus `SUB_PK_M1R2 = 38,654,695,200` B (`+ 2 GiB = 40,802,178,848` B = `59.37%` of `SLAB_D`). At `j = 34..36`, `t2` uses explicit `M1c(4)+M2c(4)+Out0/1(4)+M2r(4)+M1r(4) = 24 * BM` (`j = 36` inside `j = 37` sets `d_peak = 49,022,756,716,544` B = **`99.0799%`** of `POOL_CAP`, `455,266,533,376` B headroom). At `j = 37`, `t2` streams `M2_p (2*BM) + M1_q (2*BM)` inside **`20 * BM_37`**, re-transforming `M1` twice across `p = 0, 1` (`+4*cM + 4*cMt`, `T2_LIN_H_STREAM = 196`, `CRT2` directly into `(M1c, Out0)`).
- **Outer `2row_top` + explicit `4`-row CRT `X^M - {1, -1, i, -i}`, live `ABORT` guards (`M-2`), & `Schlupfzahli`:** Every outer window first evaluates `2row_top = Ro * (a[L_lo:], b[L_lo:]) mod (X^{2M} - 1)` (`deg <= 2*M - 1` under `H-NORMAL`), then applies chunks `ci = n_ch - 1 .. 0` **top-down** (zero overwrite conflict verified bit-exact over Pallas) modulo `X^M - {1, -1, i, -i}` (`cap = 4 * M`, asserted `ch_len > 0 and (k + ch_len - 1) <= 4 * M` on all `48` windows / `69` chunks, `min_outer_hr = 5`; bit-exact verified for cached real `M = 32`, streamed `20 * BM` real `M = 32`, and Hermitian `M = 258`). *`H-NORMAL` crossing-quotient caveat (`Schwelleschluepfer` / `Schlupfzahli`):* `_hgcd3_moller` returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` with live `deg(q) <= 1` and `d0 - d1 <= 1` guards across all four guard classes (base-loop & base-exit, recursive pre-CRT3 after `R1` and `R2`, post-unwrap early-return/main & inline `midQ`, and post-midQ early-return/main), all directly unit-tested in Appendix A (`aborts_base_exit == 1`, `aborts_pre_crt3 == 1`, `aborts_post_midq_early == 1`, `aborts_post_midq == 1`). Quantified `Schlupfzahli` walk across all `48` outer windows shows **`40 / 48` (`83.3%`)** tight at `<= 1` coeff headroom (`min_hd = 1`, `0` aliasing), alongside a constructed `M = 64` `Schwelleschluepfer` crossing-quotient counterexample (`deg(q_cross) = 2` -> `deg(r0_ex) = 2*M` wraps unless `ABORT` fires inside `delta_norm = 0.001`).
- **Streaming `20 * BM_37` outer arena (`94.6181%`):** Un-streamed `30 * BM_37` (`57,853,209,477,120` B = **`116.9271%`**), `26 * BM_37` (`53,437,983,096,832` B = **`108.0035%`**), and `lo`-pinned `38 * BM_37` (`66,683,662,237,696` B = **`134.7743%`**) all OOM `POOL_CAP` and are asserted to exceed `POOL_CAP`. All `4` `j = 37` windows (`w = 0..3`, `n_ch = 4, 3, 2, 1`, zero compaction needed) stream `1` row and `1` matrix entry at a time using **`out_M_coeff (8*BM_37) + out_acc (8*BM_37) + out_q_row (1*BM_37) + out_m_entry (1*BM_37) + out_pad (2*BM_37) = 20 * BM_37`** strictly on `hi` (`OUT_PK = 46,815,143,526,400` B = **`94.6181%`**, `2,662,879,723,520` B headroom), billing full un-shared `4*(cM + cMt) + RO_FOLD_2R*M` for `2row_top` and full `8*(cM + 3*cMt) + (RO_FOLD_4R_S + OUT_LIN_4R_S)*M` per chunk. `j = 36` cached `30 * BM_36` is `41,296,110,551,040` B (`83.4635%`).
- **All `18` `_OpC`-metered linear budgets (setting any to `1` fails Appendix A):**
  `T1_LIN_R = 116` (`108.281`, incl. `65`-op 3-coeff unwrap + `7`-op `a[4M]` fold), `T2_LIN_R = 92` (`88.625`, incl. `+8*M` `M1r0/M2r0` copy + `20`-op `R1_q[M]` fold), `OUT_LIN_R = 120` (`110.031`), `T1_LIN_H = 160` (`4m: 136.860, 3m: 148.860`, incl. `65` + `7` ops), `T2_LIN_H = 144` (`4m: 120.244, 3m: 136.244`, incl. `20`-op `R1_q[M]` fold), `T2_LIN_H_STREAM = 196` (`4m: 176.244, 3m: 192.244`, incl. `20`-op `R1_q[M]` fold), `OUT_LIN_H = 162` (`4m: 140.023, 3m: 152.023`), `RO_FOLD_2R = 36` (`24.000`), `RO_FOLD_4R = 72` (`44.031, 44.012`), `RO_FOLD_4R_S = 80` (`72.031, 72.012`), `OUT_2ROW_TOP_R = 76` (`72.000`), `OUT_2ROW_TOP_H = 104` (`4m: 92.012, 3m: 100.012`), `OUT_2ROW_TOP_S_R = 88` (`84.000`), `OUT_2ROW_TOP_S_H = 116` (`4m: 104.012, 3m: 112.012`), `OUT_LIN_4R_R = 152` (`144.062`), `OUT_LIN_4R_H = 212` (`4m: 184.035, 3m: 200.035`), `OUT_LIN_4R_S_R = 208` (`202.062`), `OUT_LIN_4R_S_H = 264` (`4m: 242.035, 3m: 258.035`).

**`H-BATCH-2` exact `cnt` widths (`_c_row_pure`):** Power-of-two real rows (`j = 8..33`, `odd = ()`) use `cnt = 2` with `k <= 6` strictly (`193 <= 256` field regs; zero simultaneous `k = 7, cnt >= 2`). Hermitian rows (`j = 34..37`, `odd = (257,)`) conservatively bill `cnt = min(1024, 2 * 257) = 514` (`257` under `cnt_base = 1`; `k <= 7` streamed 1 slice resident in `256` regs), asserted inside pure module-level `_c_row_pure`.

| `STAGE_D_BATCH_GROUPS` | Measured on `deg-124` tree (`calls`, `min..max`) | Claimed min width |
| --- | --- | ---: |
| `apply_inv_fwd_M1_ab` | `22` calls, `6..6` (`deg-60`: `8` calls, `6..6`) | `4 >= 2` |
| `apply_inv_inv_r0_r1` | `22` calls, `2..2` (`deg-60`: `8` calls, `2..2`) | `2 >= 2` |
| `mat_mul_fwd_M1_M2` | `11` calls, `8..8` (`deg-60`: `4` calls, `8..8`) | `4 >= 2` |
| `mat_mul_inv_R00_R11` | `11` calls, `4..4` (`deg-60`: `4` calls, `4..4`) | `4 >= 2` |
| `q_mul_inv_QR1` | `11` calls, `2..2` (`deg-60`: `4` calls, `2..2`) | `2 >= 2` |

*Transparent `H-BATCH-2` sensitivity (`cnt = 2 -> 1` on `j = 8..33`, exact margin `+0.0016372`):*
- **Case (i) `cnt = 1, k <= 7` (resident-table `ob128`, `256 <= 256` regs):** `ROW_D_CNT1_K7 = 14,945,277,191,441,808`, `t = 46.5001819`, raw `norm = 71.99404`, margined **`norm = 71.99567`** (`+0.02079 b` above `f23b237b` `71.97488`, **`-0.07244 b` below rival `#1` `19a955ea` `72.06811`**, **`-0.14951 b` below `accepted` `#1` `0c5e9659` `72.14518`**).
- **Case (ii) `cnt = 1, k <= 6`:** `ROW_D_CNT1_K6 = 15,569,765,246,740,784`, `t = 46.5202919`, raw `norm = 72.01415`, margined **`norm = 72.01578`** (`+0.04090 b` above `f23b237b`, **`-0.05233 b` below rival `#1` `19a955ea`**, **`-0.12940 b` below `accepted` `#1` `0c5e9659`**).
Thus `H-BATCH-2` is strictly score-critical vs live `f23b237b` (`71.97488`), while both unbatched fallbacks remain far below rival `#1` `19a955ea` (`72.06811`) and `accepted` `#1` `0c5e9659` (`72.14518`).

Top recursive node costs (asserted verbatim in Appendix A):
- `node_D[31] = 25,048,495,193,056`
- `node_D[32] = 52,764,442,034,144`
- `node_D[33] = 112,041,699,738,592`
- `node_D[34] = 241,275,020,461,888`
- `node_D[35] = 517,562,447,167,776`
- `node_D[36] = 1,106,408,060,738,384`
- `node_D[37] = 2,381,736,161,441,848`

Outer loop caps at `j_max = 37` (`k_{37} = 2^{36} - 2`, `48` windows, `69` chunks, `min_outer_hr = 5`) plus `+64 * m` cleanup: `ROW_D = 14,233,300,100,448,544` (`32.513%` of `N_MAX`).

---

## 6. Stages E, F, G, Success Probability, and Memory Proof

### 6.1 Stages E, F, G (`ROW_EFG = 2,100,001,003,168`)
- **Stage E (`ROW_E = 100,000,000,000`):** Finite Cantor-Zassenhaus on monic square-free completely split `h(Y)` (`1 <= deg(h) <= Z = 64`), LIFO worklist, `T_max = 512` trials, `eps_coin_E <= 512 * 2^{-64} = 2^{-55}`, worst-case ops `<= 6.144e9 << 10^{11}`, scratch `< 32,768` B. Exact integer binomial tail for `q_CZ = (P - 1)/(2 P)` proves `eps_CZ < 2^{-242}`.
- **Stage F (`ROW_F = 2,000,000,000,000`):** `s_0 = y^{(2^{32})^{-1} mod Q_odd}` and `2^{31}` lifts billing all `106` literal loads per call (`2^{31} * 810 = 1,739,461,754,880 <= 2^{31} * 900 < ROW_F`).
- **Stage G (`ROW_G = 1,003,168`):** Six `INV5` exponentiations (`6 * 377 = 2,262`), `12` affine ops, two target digest checks (`2 * 447 = 894`), and `1,000,000` offline literal derivation charge (`PREPROC_TOTAL_OPS = 33,898 << 252,000`).

### 6.2 Success Probability (`p_succ >= 0.39199`) and Checked Abnormal-Path Abort

**Deterministic abnormal-path cap & live `d0 - d1 > 1` guards (`M-2`):** Every Stage D step inside `_hgcd3_moller` returns `(Rm, d0, d1)` or `("ABORT", -1, -1)` and enforces `deg(q) <= 1` and `d0 - d1 <= 1` across all four guard classes (base-loop & base-exit, recursive pre-CRT3 after `R1` and `R2`, post-unwrap early-return/main & inline `midQ`, and post-midQ early-return/main), plus Stage E checks `deg(h) <= 64` and `trials <= 512`; any violation returns `ABORT` strictly inside `N_MAX` and `FOOTPRINT` (all four guard classes directly unit-tested in Appendix A).

#### Heuristic `H-ONE` (Odd-Part Quadratic-Residue Root Law)
- **Statement:** For the fixed `poseidon-orchard-r11-prefix-v1` bypass-line polynomial `f_D(W)` and a uniformly random centre `c in F_p`, the number `k(c)` of nonzero quadratic-residue roots of `g_c(t)` satisfies `Pr[1 <= k(c) <= 64] >= q = 0.3930` (outward-rounded below `Q_EXACT = 1 - e^{-1/2} - 2^{-350} = 0.393469340287...`).
- **Mathematical rationale & scope:** For a uniform random monic degree-`m` polynomial over `F_p`, roots follow `Poisson(1)` and independently each is QR with probability `(p - 1)/(2p) ~ 1/2`, giving `1 - e^{-1/2} = 0.39346934...` and `Pr[k(c) > 64] < 2^{-350}`. Scope: fixed deployed Orchard/Pallas `r = 11` polynomial on bypass lane `0` with fresh uniform `c in F_p`.
- **Empirical evidence:** Replay-bound, organizer-executable Pallas calibration in `experiments/exp_r11_probe.py` (`t_idx < 64`, `deg16_qr_hit`, `deg16_qr_count`; out-of-scope calibration keys omitted with zero `null` inside `observations`; on synthetic test seed `sha256('hashsmash-public-seed-v1|i')`, varies by organizer seed: `22/64 = 0.3438` hits, `mean_qr = 0.3750`, histogram `{0: 42, 1: 20, 2: 2}`, `SE_Poisson = 0.0884`, `SE_sample = 0.0686`, `-1.41 sigma` under `SE_Poisson`, 95% sample CI `[0.2405, 0.5095]`). The 8-bit XOR-mask scan in `exp_r11_probe.py` is an 8-bit parity sanity check only, separate from the degree-16/64 Pallas calibrations.
- **Extrapolation, sensitivity, and limitations:** Unproved for fixed degree `5^{17}`; `H-ONE` rests on the `Poisson(1/2)` law `Q_EXACT = 0.393469340287...` rather than the small `N = 64` sample. If the true mean QR-root rate fell below `0.4943` (`1.14%` below `0.5`), `K = 2` centres (`+1.0` bit time, `0` memory change) would be required to restore `p_succ >= 0.39`.

#### Heuristic `H-NORMAL` (Half-GCD Quotient-Degree Normality)
- **Statement:** For a uniformly random centre `c in F_p`, the Stage D Half-GCD remainder sequence of `(G(Y), Y^{Q_odd} - 1 mod G(Y))` encounters abnormal quotients (`deg(q) > 1`), `deg(h) > 64`, or Stage E overflow with probability at most `delta_norm = 0.001` (triggering deterministic `ABORT`).
- **Mathematical rationale & scope:** Generic uniform Euclid normality gives union bound `<= m / p < 2^{-215} << 0.001`.
- **Empirical evidence:** Replay-bound, organizer-executable Pallas calibration in `experiments/exp_r11_probe.py` (`t_idx < 32`, `deg64_abn_steps`, `deg64_euclid_steps`; on local synthetic test seed `sha256('hashsmash-public-seed-v1|i')`, varies by organizer seed: `0 / 2,048` abnormal quotients).
- **Extrapolation, sensitivity, and limitations:** Unproved for deterministic degree `5^{17}`; if `delta_norm > 0.0030`, the `0.00199` margin above `0.39` would be exhausted (`< +0.02` bits fallback).

Unconditional error bounds (verified in Appendix A):
- `delta_inv <= (N_1 * 2^{32} * m + 2 m) / P < 2^{-145}` (exact `log2 = -145.03537`).
- `eps_coin_A = (1 - P/2^{255})^{64} < 2^{-64}`, `eps_coin_E <= 2^{-55}`, `eps_CZ < 2^{-242}`.
- `p_succ >= 0.3930 - 0.001 - delta_inv - eps_coin_A - eps_coin_E - eps_CZ = 0.3919999999999999721902... > 0.39199 >= 0.39`.

### 6.3 Exact Memory Footprint (`FOOTPRINT = 49,546,744,823,808` B)
A `22,572`-event physically pure LIFO `TwoEndedArena` walk (Appendix A) verifies:
- `POOL_CAP = 4 * B_N1 = 49,478,023,249,920` B (attained at Stage C3 4-buffer peak).
- Stage C1 Graeffe peak: `3 * B_N1 = 37,108,517,437,440` B; Stage C2 Newton peak: `13,425,333,572,576` B.
- Stage D internal peak (`d_peak`, `j = 36` `24 * BM_36` inside `j = 37` `t1`; all `j = 28..37` include `1D M1r2_t = 4 * BM` on `hi`, `j = 37` `t1 + 4*BM = 47,918,950,121,472` B = `96.8490%`): `49,022,756,716,544` B (`99.0799%` of `POOL_CAP`, `455,266,533,376` B headroom).
- Stage D outer streaming peak (`j = 37`, all `4` windows `w = 0..3`, `20 * BM_37` strictly on `hi`): **`46,815,143,526,400` B (`94.6181%` of `POOL_CAP`, `2,662,879,723,520` B headroom)**.
- Asserted OOMs at `j = 37`: un-streamed `30 * BM_37` = `57,853,209,477,120` B (`116.9271%`), `26 * BM_37` = `53,437,983,096,832` B (`108.0035%`), `lo`-pin `38 * BM_37` = `66,683,662,237,696` B (`134.7743%`). `j = 36` cached `30 * BM_36` = `41,296,110,551,040` B (`83.4635%`).
- `SLAB_D = 2^{36} = 68,719,476,736` B bounds `SLAB_PEAK_J27_OVF = 44,023,388,032` B (`64.06%`, incl. `+96 * 20` overflow words and `2 GiB` table reservation) and `SUB_PK_M1R2 + 2 GiB = 40,802,178,848` B (`59.37%`, with `j = 8..18` verified by `run_sub_arena()` inside `SLAB_D - TBL_BYTES_ITEMIZED`, `TBL_BYTES_ITEMIZED = 115,680` B; `j = 48` N/A).
- `CODE_REGS = 2^{21} = 2,097,152` B bounds straight-line code + tables incl. `330`w Fermat `P - 2` (`10,560` B): `1,136,704` B (`54.20%`) shared / `1,595,712` B (`76.09%`) `2x`-inlined `Rader-257`.

---

## 7. Reproducible Empirical Probe (`experiments/exp_r11_probe.py`)

`experiments/exp_r11_probe.py` (`r11-symmetric-pair-lowbyte-probe`, updated for Wave-11b `Nulltarnig` key omission and Wave-11d docstring alignment; `experiments/manifest.json` updated in sync) performs:
1. Pins `(P, MDS, RC_19)` slice to `7cbec6b1cc696401d46363ffdb6c539a467c76d0dbdb4d91cce68ffe7e6a84f1` (matching `pareto/orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
2. Cross-checks `269`-arith + `106`-load `L(W)` on `256/256` trials (`104/256` 8-bit low-byte hits on synthetic test seed, 8-bit parity sanity check only, `0` full collisions).
3. Runs replay-bound, organizer-executable Pallas `F_p` calibrations (`deg16_qr = 22/64`, `mean_qr = 0.3750`, `{0: 42, 1: 20, 2: 2}`; `deg64_abn = 0 / 2,048`; internal 3-row `hgcd3` `hgcd_min_bw = 2` on `t_idx == 0`). Out-of-scope calibration keys are omitted rather than zero-filled or null-filled (`Nulltarnig`: zero `null` inside `observations`).

---

## 8. Reconciled Operation-Count Summary Table

| Stage | Formula | Exact ops | Share of `N_MAX` |
| --- | --- | ---: | ---: |
| `ROW_B` | Direct `60`-coset QR `B_EVAL` (incl. `106` loads/call; `B_INTERP = B_FWD_O1 = 0`) | `317,742,680,558,080` | `0.726%` |
| `ROW_C` | `C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP` (`DFT3 = 16`, `ODD_C[3] = 5.7`) | `29,224,334,833,841,148` | `66.757%` |
| `ROW_D` | `moller3` (`M_info[j]` direct, 3-coeff `CRT3` unwrap + `a[4M]`/`R1_q[M]` folds, metered `divmod+Q*R1`) + `2row_top` + Outer `4`-row CRT (`j_max = 37`, `20 * BM_37` stream, `18` `_OpC` budgets, `Rader-257 = 7,376`) | `14,233,300,100,448,544` | `32.513%` |
| `ROW_E` | Finite Cantor-Zassenhaus (`T_max = 512`, `deg(h) <= 64`, `eps_CZ < 2^-242`) | `100,000,000,000` | `< 0.001%` |
| `ROW_F` | `2^32`-th root lift scan (`2^31` lifts at `<= 810 <= 900` ops, incl. `106` loads/call) | `2,000,000,000,000` | `0.005%` |
| `ROW_G` | Six `5^-1` exps (`6 * 377 = 2,262`) + `12` affine, two `C(11)=447` checks, `10^6` offline | `1,003,168` | `< 0.001%` |
| **`N_MAX`** | **Exact sum `ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G`** | **`43,777,477,615,850,940`** | **`100.000%`** |

Note: `C_SETUP = 100,000,000,000` is strictly included inside `ROW_C` (zero duplicate rows).

---

## Appendix A: Standalone Verification Script

The following standalone Python 3.12 script verifies every algebraic identity, kernel op count, `_OpC`-metered `DFT_3` / `Rader-257` (`_meter_slice_loop(128) = 181`, `ODD_C = {3: 5.7, 257: 28.7}`), `j = 33` `C33/C33_neg`, `CODE_REGS` byte check (incl. `330`w Fermat `P - 2`), `_b7_wc = 98,208 <= node_D[7]`, `_hgcd3_moller` passing `M_j = M_info[j]` directly with `n1 = kt`, live `(Rm, d0, d1)` / `("ABORT", -1, -1)` guards across all 4 `M-2` guard classes (`aborts_base_exit`, `aborts_pre_crt3`, `aborts_post_midq_early`, `aborts_post_midq`), `Schlupfzahli (48, 40, 0)` + `Schwelleschluepfer` crossing-quotient counterexample, exact 3-coeff `CRT3` unwrap (`r0: X^{3M}, X^{3M+1}; r1: X^{3M}`, `65` ops) + explicit `a[4*M]` (`7` ops) and `R1_q[M]` (`20` ops) folds verified at depths `d = 0, 1, 2, 3` (`j = 8, 9, 10`, `n_in = 2*k, k, 2^j - 1, 2^j, 4*M_j`, hitting all 3 nonzero unwrap paths) and vs `_hgcd3_h` (`j = 8, 9`), Branch A fused 1-pass `deg-1 divmod(3M+1, 3M)` + coeff-domain `Q*R1` metering AND Branch B unfused NTT-domain `q_hat` update (`B-1`, `1D Real` + `1D Herm 4m/3m` calling real `_fp2_m4` / Karatsuba `_fp2_m3` across all `j = 8..37`), outer `2row_top` + top-down overwrite safety, explicit `4`-row CRT `X^M - {1, -1, i, -i}` (cached real `M = 32`, streamed `20 * BM` real `M = 32`, Hermitian `M = 258`), all `18` `_OpC`-metered linear budgets, `M-1` itemized `SLAB_D` tables (`TBL_BYTES_ITEMIZED = 115,680` B, `j = 48` N/A), `m-1` `1D M1r2_t = 4*BM` on all `j <= 37` (`run_sub_arena()` + `SUB_PK_M1R2`), `22,572`-event strict LIFO `TwoEndedArena` walk (with un-streamed `116.9271%` OOM assertions), `_c_row_pure` exact `cnt` checks + `M-1` cleanliness (`disc_cnt1 = False`), unconditional `claim.json` sync, and exact 80-digit `Decimal` inequalities:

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
BETA = 5
assert C_NORM == 447 and D_DEG == 762_939_453_125 and M_DEG == 381_469_726_562 and M_DEG % 2 == 0
assert pow(BETA, (P - 1) // 2, P) == P - 1
assert (P - 1) % (3 * (1 << 32)) == 0 and (P - 1) % (1 << 33) != 0
assert (P + 1) % 257 == 0 and math.gcd(5, P - 1) == 1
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

# --- 1. 269-arith + 106-load Scaled Sparse Line Program L(W) (200/200 bit-exact + OpMeter) ---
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
for k in range(R):
    s0_list.append((sparse_rounds[k][0] * pow(s0_list[-1], 5, P)) % P)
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

rng = random.Random(1100142026)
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

# --- 1b. Hardened m-1 _OpC Metering: _meter_slice_loop, DFT_3, Rader-257, C33/C33_neg ---
W3 = prim_fp(3); W3_INV = inv_mod(W3); INV2 = (P + 1) // 2; S3 = ((W3 - W3_INV) * INV2) % P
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
for _ in range(8):
    _tv3 = [rng.randrange(P) for _ in range(3)]
    _d3op = _OpC(); _d3op.ld += 3
    _t1 = _d3op.a(_tv3[1], _tv3[2]); _t2 = _d3op.s(_tv3[1], _tv3[2])
    _u3 = _d3op.s(_tv3[0], _d3op.m(INV2, _t1)); _v3 = _d3op.m(S3, _t2)
    _y3 = (_d3op.a(_tv3[0], _t1), _d3op.a(_u3, _v3), _d3op.s(_u3, _v3))
    _d3op.st += 3; _d3op.ctrl += 2
    assert _y3 == tuple(sum(_tv3[n] * pow(W3, n * k, P) for n in range(3)) % P for k in range(3))
    assert (_d3op.add, _d3op.mul, _d3op.ld, _d3op.st, _d3op.ctrl) == (6, 2, 3, 3, 2)
    assert _d3op.tot() == 16 and Fraction(16, 3) < ODD_C[3]
DFT3_VEC = 16

for _a0z in range(1, 50):
    Z257 = fp2_pow((_a0z, 1), (P * P - 1) // 257)
    if Z257 != (1, 0) and fp2_pow(Z257, 257) == (1, 0):
        break
assert fp2_pow(Z257, P) == (Z257[0], (-Z257[1]) % P)

W256_R = prim_fp(256); W128_R = (W256_R * W256_R) % P; INV128_R = inv_mod(128)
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
    A0_ = op.a(vec[0], su)
    fu = _dif128_m(u, op); pu = []
    for j in range(128): op.ld += 1; pu.append(op.m(fu[j], cos_hat[j]))
    Re = [op.a(vec[0], x) for x in _dit128_m(pu, op)]
    vt = [v[0]] + [op.m(v[j], W256_RP[j]) for j in range(1, 128)]; op.ld += 127
    fv = _dif128_m(vt, op); pv = []
    for j in range(128): op.ld += 1; pv.append(op.m(fv[j], sin_hat[j]))
    iv = _dit128_m(pv, op)
    Im = [iv[0]] + [op.m(iv[j], W256I_RP[j]) for j in range(1, 128)]; op.ld += 127
    op.st += 257; op.ctrl += _meter_slice_loop(128)
    return A0_, Re, Im, op

def _rader257_inv_m(A0_, Re, Im, c_hat_in, s_hat_in, charge_2pass=True, charge_w128=False):
    op = _OpC()
    if charge_w128: op.ld += 63
    op.ld += 257; op.lc("1/257")
    sr_sum = Re[0]
    for i in range(1, 128): sr_sum = op.a(sr_sum, Re[i])
    out = [0] * 257
    out[0] = op.m(op.a(A0_, op.a(sr_sum, sr_sum)), inv257)
    A0i = op.m(A0_, inv257)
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
assert 128 + 63 + 2 == 193 <= 256
RADER257_VEC = (257 * ODD_C[257].numerator + ODD_C[257].denominator - 1) // ODD_C[257].denominator
assert RADER257_VEC == 7376
assert _r257_f2.tot() == 7351 <= 257 * ODD_C[257] and _r257_i2.tot() == 7355 <= 257 * ODD_C[257]

W32 = prim_fp(1 << 32)
I4_32 = pow(W32, 1 << 30, P)
assert (I4_32 * I4_32) % P == P - 1
C33 = sqrt_fp((W32 * inv_mod(BETA)) % P)
C33_neg = sqrt_fp((inv_mod(W32) * inv_mod(BETA)) % P)
assert fp2_pow((0, C33), 1 << 31) == (I4_32, 0) and fp2_pow((0, C33), P) == (0, (-C33) % P)
assert fp2_pow((0, C33_neg), 1 << 31) == ((-I4_32) % P, 0) and fp2_pow((0, C33_neg), P) == (0, (-C33_neg) % P)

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
for _v in _xv32d + _out32d: _uses[_v] = _eidx32
_fa32p = [[] for _ in range(_eidx32 + 1)]
for _v, _lu in _uses.items(): _fa32p[_lu].append(_v)
_lv32p = set(); DAG_PK32_PIN = 0
for _t, (_v, _) in enumerate(_defs):
    _lv32p.add(_v); DAG_PK32_PIN = max(DAG_PK32_PIN, len(_lv32p))
    for _fv in _fa32p[_t]: _lv32p.discard(_fv)
assert DAG_PK32_PIN == 96 and DAG_PK32_PIN + 81 + 1 + 4 == 182 <= 256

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
_buf128 = _dif128_sh(_buf128, _t60c, False)
for _ii in range(128): _buf128[_ii] = (_buf128[_ii] * _khat128[_ii]) % P; _t60c["load"] += 1; _t60c["mul"] += 1
_buf128 = _dit128_sh(_buf128, _t60c, False)
_got60 = _buf128[:60]; _t60c["store"] += 60
assert _got60 == [sum(_cl60[59 + i - j] * _xv60[j] for j in range(60)) % P for i in range(60)]
GEO_GR_POS_MEAS = sum(_t60c.values()) + 240 + 32
assert _t60c["load"] == 188 and sum(_t60c.values()) == 3132 and GEO_GR_POS_MEAS == 3404 <= 3500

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
_gc = [rng.randrange(P) for _ in range(N1_T - 4)] + [1]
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

# --- 3. 3-Row Reference hgcd3, Moller Pure-Matrix HGCD (_hgcd3_moller + O(1) p_{3M}=I4*(y[0]-c0) unwrap), Outer 2row_top & 4-Row CRT ---
def ptrim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def pdeg(a):
    a = ptrim(a); return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1
def padd(a, b):
    return ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])
def pdivmod(a, b):
    a, b = ptrim(a), ptrim(b); da, db = pdeg(a), pdeg(b)
    if da < db: return [0], a
    q, rem, il = [0] * (da - db + 1), list(a), inv_mod(b[-1])
    for i in range(da - db, -1, -1):
        c = (rem[i + db] * il) % P; q[i] = c
        if c:
            for j in range(db + 1): rem[i + j] = (rem[i + j] - c * b[j]) % P
    return ptrim(q), ptrim(rem)
I4 = prim_fp(4); _NEG_I4 = (-I4) % P; assert (I4 * I4) % P == P - 1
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
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P; c1_ = ((r0[k] - r1[k]) * INV2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * INV2) % P
    return ptrim(o)
def mul3_full(a, b, M):
    r0, r1, r2 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1), mulmod(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P; c1_ = ((r0[k] - r1[k]) * INV2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * INV2) % P
    return o
def mul2(a, b, M):
    r0, r1 = mulmod(a, b, M, 1), mulmod(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * INV2) % P for k in range(M)])
def pmul_e(u, v):
    lu, lv = len(u), len(v)
    if lu * lv <= 1024:
        o = [0] * (lu + lv - 1)
        for i, x in enumerate(u):
            if not x: continue
            for j, y in enumerate(v): o[i + j] = (o[i + j] + x * y) % P
        return ptrim(o)
    n = 1 << (lu + lv - 2).bit_length()
    w = prim_fp(n); wi = inv_mod(w); invn = inv_mod(n)
    def _ntt_loc(a, inv):
        a = list(a); j = 0
        for i in range(1, n):
            bit = n >> 1
            while j & bit: j ^= bit; bit >>= 1
            j ^= bit
            if i < j: a[i], a[j] = a[j], a[i]
        ln = 2
        while ln <= n:
            wl = pow(wi if inv else w, n // ln, P); half = ln >> 1
            for i in range(0, n, ln):
                cur = 1
                for k in range(half):
                    uu, vv = a[i + k], (a[i + k + half] * cur) % P
                    a[i + k] = (uu + vv) % P; a[i + k + half] = (uu - vv) % P
                    cur = (cur * wl) % P
            ln <<= 1
        return [(x * invn) % P for x in a] if inv else a
    fu = _ntt_loc(u + [0] * (n - lu), False)
    fv = _ntt_loc(v + [0] * (n - lv), False)
    return ptrim(_ntt_loc([(x * y) % P for x, y in zip(fu, fv)], True)[:lu + lv - 1])

def _fold_mod_g(poly, M, g):
    # Explicitly folds blocks >= 4 (e.g. a[4*M] wraps to a[0] with g^4=1, R1_q[M] wraps to slot 0 with g^1)
    out = [0] * M; gp = 1
    for i in range(0, len(poly), M):
        blk = poly[i:i + M]
        for k, c in enumerate(blk):
            out[k] = (out[k] + c * gp) % P
        gp = (gp * g) % P
    return out

def _mulmod_fold(a, b, M, g):
    p = pmul_e(_fold_mod_g(a, M, g), _fold_mod_g(b, M, g))
    return [((p[k] if k < len(p) else 0) + (g * p[k + M] if k + M < len(p) else 0)) % P for k in range(M)]

def mul3_full_fold(a, b, M):
    r0, r1, r2 = _mulmod_fold(a, b, M, 1), _mulmod_fold(a, b, M, P - 1), _mulmod_fold(a, b, M, I4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * INV2) % P; c1_ = ((r0[k] - r1[k]) * INV2) % P; d = (r2[k] - I4 * c1_) % P
        o[k] = ((s + d) * INV2) % P; o[M + k] = c1_; o[2 * M + k] = ((s - d) * INV2) % P
    return o

def mul2_fold(a, b, M):
    r0, r1 = _mulmod_fold(a, b, M, 1), _mulmod_fold(a, b, M, P - 1)
    return ptrim([((r0[k] + r1[k]) * INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * INV2) % P for k in range(M)])

def _hgcd3_h(a, b, n_in, batch_obs=None):
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or pdeg(b) < 0 or pdeg(b) <= da - kt:
        r0, r1, Rm = ptrim(a), ptrim(b), [[[1], [0]], [[0], [1]]]
        while pdeg(r1) >= 0 and pdeg(r1) > da - kt:
            q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [padd(Rm[0][0], pmul_e(nq, Rm[1][0])), padd(Rm[0][1], pmul_e(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt); Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1: Mr //= 2
    R1, r0t, r1t = _hgcd3_h(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, batch_obs)
    ab, bb = ptrim(a[:s1]) if s1 > 0 else [0], ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = padd(padd(mul3(R1[0][0], ab, Mr), mul3(R1[0][1], bb, Mr)), [0] * s1 + r0t)
    r1 = padd(padd(mul3(R1[1][0], ab, Mr), mul3(R1[1][1], bb, Mr)), [0] * s1 + r1t)
    if batch_obs is not None:
        batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if pdeg(x) >= 0))
        batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if pdeg(x) >= 0))
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    q, rem = pdivmod(r0, r1); nq = [(-x) % P for x in q]; Q = [[[0], [1]], [[1], nq]]
    R1_q = [[padd(mul2(Q[i][0], R1[0][j], Mr), mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    if batch_obs is not None:
        batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if pdeg(x) >= 0))
    R1 = R1_q; r0, r1 = r1, rem
    if pdeg(r1) < 0 or pdeg(r1) <= da - kt: return R1, r0, r1
    dr0 = pdeg(r0); rd = kt - (da - dr0); s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3_h(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, batch_obs)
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

M_INFO_MAP = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(7, 38)}
for _jv in range(8, 38):
    _Mv = M_INFO_MAP[_jv]
    assert (P * P - 1) % (4 * _Mv) == 0
    assert _jv == 34 or _Mv == 2 * M_INFO_MAP[_jv - 1]
    if _jv >= 34:
        assert 3 * _Mv - 1 >= 3 * (1 << (_jv - 2)) + 1 and 4 * _Mv >= (1 << _jv) + 1
    else:
        assert _Mv == (1 << (_jv - 2))

_unwrap_hits = {
    "c0_top0": 0, "c0_top1": 0, "c1_top0": 0, "len_a_4M1": 0, "deg_R1q_M": 0, "calls": 0, "max_d": 0,
    "aborts_dbo2": 0, "aborts_dgap": 0, "aborts_q": 0, "aborts_base": 0,
    "aborts_base_exit": 0, "aborts_pre_crt3": 0, "aborts_post_midq_early": 0, "aborts_post_midq": 0,
}

def _check_pre_crt3_deg(d0_est, d1_est, st):
    if d1_est >= 0 and d0_est - d1_est > 1:
        st["aborts_pre_crt3"] += 1
        st["aborts_dgap"] += 1
        return True
    return False

def _hgcd3_moller(a, b, n_in, j_cur, depth=0, enforce_normal=True):
    # ALWAYS use n1 = kt and M_j = M_INFO_MAP[j_cur] directly (zero bit_length() doubling ever!)
    _unwrap_hits["calls"] += 1
    _unwrap_hits["max_d"] = max(_unwrap_hits["max_d"], depth)
    da, kt = pdeg(a), n_in // 2
    if n_in <= 16 or j_cur <= 7 or pdeg(b) < 0 or pdeg(b) <= da - kt:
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
    Mr = M_INFO_MAP[j_cur]
    assert Mr <= M_INFO_MAP[j_cur]
    s1 = max(0, da - kt)
    a_hi = a[s1:] if s1 < len(a) else [0]
    b_hi = b[s1:] if s1 < len(b) else [0]
    R1, d0_c1, d1_c1 = _hgcd3_moller(a_hi, b_hi, kt, j_cur - 1, depth + 1, enforce_normal)
    if R1 == "ABORT":
        return "ABORT", -1, -1
    if enforce_normal and _check_pre_crt3_deg(s1 + d0_c1, (s1 + d1_c1) if d1_c1 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1
    if len(a) >= 4 * Mr + 1: _unwrap_hits["len_a_4M1"] += 1
    r0_m3 = [(x + y) % P for x, y in zip(mul3_full_fold(R1[0][0], a, Mr), mul3_full_fold(R1[0][1], b, Mr))]
    r1_m3 = [(x + y) % P for x, y in zip(mul3_full_fold(R1[1][0], a, Mr), mul3_full_fold(R1[1][1], b, Mr))]
    # Exact O(1) 3-coeff CRT3 unwrap mod (X^{3M} - i*X^{2M} - X^M + i):
    # y[t] = p_t - i*p_{3M+t} => p_{3M+t} = i*(y[t] - p_t) for r0 (t=0,1) and r1 (t=0)
    a0, a1 = a[0], (a[1] if len(a) > 1 else 0)
    b0, b1 = b[0], (b[1] if len(b) > 1 else 0)
    p0_0 = (R1[0][0][0] * a0 + R1[0][1][0] * b0) % P
    p0_1 = (R1[0][0][0] * a1 + (R1[0][0][1] * a0 if len(R1[0][0]) > 1 else 0)
            + R1[0][1][0] * b1 + (R1[0][1][1] * b0 if len(R1[0][1]) > 1 else 0)) % P
    p1_0 = (R1[1][0][0] * a0 + R1[1][1][0] * b0) % P
    c0_0 = (I4 * (r0_m3[0] - p0_0)) % P
    c0_1 = (I4 * (r0_m3[1] - p0_1)) % P
    c1_0 = (I4 * (r1_m3[0] - p1_0)) % P
    if c0_0:
        _unwrap_hits["c0_top0"] += 1
        r0_m3[0] = p0_0; r0_m3[Mr] = (r0_m3[Mr] - c0_0) % P; r0_m3[2 * Mr] = (r0_m3[2 * Mr] - I4 * c0_0) % P
    if c0_1:
        _unwrap_hits["c0_top1"] += 1
        r0_m3[1] = p0_1; r0_m3[Mr + 1] = (r0_m3[Mr + 1] - c0_1) % P; r0_m3[2 * Mr + 1] = (r0_m3[2 * Mr + 1] - I4 * c0_1) % P
    r0_m3 = ptrim(r0_m3 + [c0_0, c0_1])
    if c1_0:
        _unwrap_hits["c1_top0"] += 1
        r1_m3[0] = p1_0; r1_m3[Mr] = (r1_m3[Mr] - c1_0) % P; r1_m3[2 * Mr] = (r1_m3[2 * Mr] - I4 * c1_0) % P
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
    assert pdeg(q) <= 1 or not enforce_normal
    # Coeff-domain Q * R1 (handles deg(R1_q) == M_nom!)
    R1 = [[R1[1][0], R1[1][1]], [padd(R1[0][0], pmul_e(nq, R1[1][0])), padd(R1[0][1], pmul_e(nq, R1[1][1]))]]
    _d_r1q = max(pdeg(R1[ii][jj]) for ii in (0, 1) for jj in (0, 1))
    assert _d_r1q <= Mr
    if _d_r1q == Mr: _unwrap_hits["deg_R1q_M"] += 1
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
    assert 2 * rd <= 4 * M_INFO_MAP[j_cur - 1] + 2
    R2, d0_c2, d1_c2 = _hgcd3_moller(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, j_cur - 1, depth + 1, enforce_normal)
    if R2 == "ABORT":
        return "ABORT", -1, -1
    if enforce_normal and _check_pre_crt3_deg(s2 + d0_c2, (s2 + d1_c2) if d1_c2 >= 0 else -1, _unwrap_hits):
        return "ABORT", -1, -1
    Ro = [[padd(mul2_fold(R2[ii][0], R1[0][jj], Mr), mul2_fold(R2[ii][1], R1[1][jj], Mr)) for jj in (0, 1)] for ii in (0, 1)]
    Ro_ex = [[padd(pmul_e(R2[ii][0], R1[0][jj]), pmul_e(R2[ii][1], R1[1][jj])) for jj in (0, 1)] for ii in (0, 1)]
    assert all(pdeg(Ro_ex[ii][jj]) <= 2 * Mr - 1 for ii in (0, 1) for jj in (0, 1))
    assert Ro == Ro_ex
    return Ro, s2 + d0_c2, s2 + d1_c2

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
            _, ca, cb = _hgcd3_h(ca, cb, pdeg(ca), _obs)
            if pdeg(cb) >= 0: _, rem = pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_obs["tree_shapes"]) >= 2
    for _g, _cm in STAGE_D_BATCH_MIN.items():
        assert len(_obs[_g]) > 0 and min(_obs[_g]) >= _cm >= 2
    batch_summary[_dt] = {g: (len(_obs[g]), min(_obs[g]), max(_obs[g])) for g in STAGE_D_BATCH_MIN}

# Explicit depth d = 0, 1, 2, 3 tests for j = 8, 9, 10 across n_in = 2*k, k, 2^j - 1, 2^j, 4*M_j
_n_dbo2_exp = 0
for _jm in (8, 9, 10):
    _Mm = M_INFO_MAP[_jm]; _km = 2 * _Mm - 2
    for _nin in (2 * _km, _km, (1 << _jm) - 1, 1 << _jm, 4 * _Mm):
        _j_call = (_jm - 1) if _nin == _km else _jm
        _am = [rng.randrange(P) for _ in range(_nin)] + [1]
        _bm1 = [rng.randrange(P) for _ in range(_nin - 1)] + [1]
        _Rom, _d0m, _d1m = _hgcd3_moller(_am, _bm1, _nin, _j_call, 1 if _nin == _km else 0, True)
        _r0ex = padd(pmul_e(_Rom[0][0], _am), pmul_e(_Rom[0][1], _bm1))
        _r1ex = padd(pmul_e(_Rom[1][0], _am), pmul_e(_Rom[1][1], _bm1))
        assert _d0m == pdeg(_r0ex) and _d1m == pdeg(_r1ex)
        if _jm in (8, 9) and _nin == 2 * _km:
            _Roh, _r0h, _r1h = _hgcd3_h(_am, _bm1, _nin)
            assert _Rom == _Roh and _r0ex == _r0h and _r1ex == _r1h
            assert pdeg(_r0ex) <= 2 * _Mm - 1 and pdeg(_r1ex) <= 2 * _Mm - 1
            assert padd(mul2_fold(_Rom[0][0], _am, _Mm), mul2_fold(_Rom[0][1], _bm1, _Mm)) == _r0ex
            assert padd(mul2_fold(_Rom[1][0], _am, _Mm), mul2_fold(_Rom[1][1], _bm1, _Mm)) == _r1ex
        # dbo == 2: live guard MUST ABORT when enforce_normal=True; check algebra w/ enforce_normal=False
        _bm2 = [rng.randrange(P) for _ in range(_nin - 2)] + [1]
        _n_dbo2_exp += 1
        assert _hgcd3_moller(_am, _bm2, _nin, _j_call, 1 if _nin == _km else 0, True) == ("ABORT", -1, -1)
        _unwrap_hits["aborts_dbo2"] += 1
        _Rom_f, _d0f, _d1f = _hgcd3_moller(_am, _bm2, _nin, _j_call, 1 if _nin == _km else 0, False)
        if _jm in (8, 9) and _nin == 2 * _km:
            _Roh2, _r0h2, _r1h2 = _hgcd3_h(_am, _bm2, _nin)
            assert _Rom_f == _Roh2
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
assert _unwrap_hits["max_d"] == 3 and _unwrap_hits["len_a_4M1"] > 0 and _unwrap_hits["deg_R1q_M"] > 0
assert _unwrap_hits["c0_top0"] > 0 and _unwrap_hits["c0_top1"] > 0 and _unwrap_hits["c1_top0"] > 0

_Mt, _kt = 64, 126
_Llot = 2 * _kt + 37; _degt = _Llot + 2 * _kt
_at = [rng.randrange(P) for _ in range(_degt)] + [1]
_bt = [rng.randrange(P) for _ in range(_degt - 1)] + [1] + [0]
_Rot, _, _ = _hgcd3_moller(_at[_Llot:], _bt[_Llot:], 2 * _kt, 8, 0, True)
assert _Rot != "ABORT"
_r0ref = padd(pmul_e(_Rot[0][0], _at), pmul_e(_Rot[0][1], _bt))
_r1ref = padd(pmul_e(_Rot[1][0], _at), pmul_e(_Rot[1][1], _bt))
_t0t_ex = padd(pmul_e(_Rot[0][0], _at[_Llot:]), pmul_e(_Rot[0][1], _bt[_Llot:]))
_t1t_ex = padd(pmul_e(_Rot[1][0], _at[_Llot:]), pmul_e(_Rot[1][1], _bt[_Llot:]))
assert pdeg(_t0t_ex) <= 2 * _Mt - 1 and pdeg(_t1t_ex) <= 2 * _Mt - 1
_Abuf, _Bbuf = list(_at), list(_bt)
_t0t = padd(mul2(_Rot[0][0], _Abuf[_Llot:], _Mt), mul2(_Rot[0][1], _Bbuf[_Llot:], _Mt))
_t1t = padd(mul2(_Rot[1][0], _Abuf[_Llot:], _Mt), mul2(_Rot[1][1], _Bbuf[_Llot:], _Mt))
assert _t0t == _t0t_ex and _t1t == _t1t_ex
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

# --- 3b. ALL 18 _OpC-Metered Linear Budgets + Exact 3-Coeff CRT3 Unwrap + Boundary Folds + divmod/Q*R1 + Bit-Exact 4-Row CRT ---
T1_LIN_R = 116
T2_LIN_R = 92
OUT_LIN_R = 120
T1_LIN_H = 160
T2_LIN_H = 144
T2_LIN_H_STREAM = 196
OUT_LIN_H = 162
RO_FOLD_4R = 72
RO_FOLD_2R = 36
RO_FOLD_4R_S = 80
OUT_2ROW_TOP_R = 76
OUT_2ROW_TOP_H = 104
OUT_2ROW_TOP_S_R = 88
OUT_2ROW_TOP_S_H = 116
OUT_LIN_4R_R = 152
OUT_LIN_4R_H = 212
OUT_LIN_4R_S_R = 208
OUT_LIN_4R_S_H = 264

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
    pp = p + [0] * (4 * Mlen - len(p)); r0, r1, r2 = [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 4; a0, a1, a2, a3 = pp[kk], pp[kk + Mlen], pp[kk + 2 * Mlen], pp[kk + 3 * Mlen]
        e = op.a(a0, a2); o = op.a(a1, a3)
        r0[kk] = op.a(e, o); r1[kk] = op.s(e, o)
        r2[kk] = op.a(op.s(a0, a2), op.m(i4v, op.s(a1, a3))); op.st += 3
    return r0, r1, r2
def _fold4_op(p, op, Mlen, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); r0, r1, r2, r3 = [0] * Mlen, [0] * Mlen, [0] * Mlen, [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]; t = op.m(i4v, a1)
        r0[kk] = op.a(a0, a1); r1[kk] = op.s(a0, a1); r2[kk] = op.a(a0, t); r3[kk] = op.s(a0, t); op.st += 4
    return r0, r1, r2, r3
def _fold_1row_op(p, op, Mlen, r_idx, i4v):
    pp = p + [0] * (2 * Mlen - len(p)); out = [0] * Mlen
    for kk in range(Mlen):
        op.ld += 2; a0, a1 = pp[kk], pp[kk + Mlen]
        if r_idx == 0: out[kk] = op.a(a0, a1)
        elif r_idx == 1: out[kk] = op.s(a0, a1)
        elif r_idx == 2: out[kk] = op.a(a0, op.m(i4v, a1))
        else: out[kk] = op.s(a0, op.m(i4v, a1))
        op.st += 1
    return out
def _unwrap_deg3m_3c_op(op):
    # Exact O(1) 3-coeff CRT3 unwrap: r0: X^{3M}, X^{3M+1}; r1: X^{3M} (19 ld, 14 mul, 14 add, 12 st, 6 ctrl = 65 ops)
    op.ld += 19
    p0_0 = op.a(op.m(1, 2), op.m(3, 4))
    p0_1 = op.a(op.a(op.m(1, 5), op.m(6, 2)), op.a(op.m(3, 7), op.m(8, 4)))
    p1_0 = op.a(op.m(9, 2), op.m(10, 4))
    c0_0 = op.m(I4, op.s(11, p0_0))
    c0_1 = op.m(I4, op.s(12, p0_1))
    c1_0 = op.m(I4, op.s(13, p1_0))
    _ = (p0_0, op.s(14, c0_0), op.s(15, op.m(I4, c0_0)), c0_0)
    _ = (p0_1, op.s(16, c0_1), op.s(17, op.m(I4, c0_1)), c0_1)
    _ = (p1_0, op.s(18, c1_0), op.s(19, op.m(I4, c1_0)), c1_0)
    op.st += 12; op.ctrl += 6
def _fold_a4m_op(op):
    # Explicit fold of a[4*M] into slot 0 of all 3 CRT3 rows (g^4 = 1 for g in {1, -1, i})
    op.ld += 1; _ = op.a(1, 2); _ = op.a(1, 3); _ = op.a(1, 4); op.st += 3
def _fold2_r1q_m_op(op):
    # Explicit fold of R1_q[M] into slot 0 of both CRT2 rows (X^M - 1, X^M + 1) across 4 matrix entries
    for _ in range(4):
        op.ld += 1; _ = op.a(1, 2); _ = op.s(3, 2); op.st += 2
def _meter_divmod_qr1_coeff(Mlen, inv_ops=381):
    od = _OpC(); od.ld += 4; od.mul += inv_ops + 2; od.add += 1
    for _ in range(3 * Mlen + 1):
        od.ld += 2; _ = od.s(od.s(1, od.m(2, 3)), od.m(4, 5)); od.st += 1; od.ctrl += 1
    od.st += 2; od.ctrl += 6
    oq = _OpC(); oq.ld += 2
    for _ in range(2):
        for _ in range(Mlen):
            oq.ld += 2; _ = oq.s(oq.s(1, oq.m(2, 3)), oq.m(4, 5)); oq.st += 1; oq.ctrl += 1
        oq.ld += 1; _ = oq.s(0, oq.m(1, 2)); oq.st += 1
    oq.ctrl += 6
    return od, oq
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

# Assert exact peer cross-audit fold3/fold4to3/CRT3 constants: _fold3_lin = 18*M, _fold4to3_lin = 30*M, CRT3 <= 26*M, net t1 delta = +4*M
_op_f3c = _OpC(); _fold3_2m_op([1] * (2 * _Mm_r), _op_f3c, _Mm_r, I4); _fold3_2m_op([1] * (2 * _Mm_r), _op_f3c, _Mm_r, I4)
_op_f43c = _OpC(); _fold3_4m_op([1] * (4 * _Mm_r), _op_f43c, _Mm_r, I4); _fold3_4m_op([1] * (4 * _Mm_r), _op_f43c, _Mm_r, I4)
_op_c3c = _OpC()
for _ in range(2 * _Mm_r):
    _op_c3c.ld += 3; _s = _op_c3c.a(1, 2); _c1 = _op_c3c.s(1, 2); _ = _op_c3c.a(_c1, _c1)
    _d = _op_c3c.s(3, _op_c3c.m(I4, _c1)); _ = _op_c3c.a(_s, _d); _ = _op_c3c.s(_s, _d); _op_c3c.st += 3
assert _op_f3c.tot() == 18 * _Mm_r and _op_f43c.tot() == 30 * _Mm_r and _op_c3c.tot() <= 26 * _Mm_r
assert (_op_f43c.tot() - _op_f3c.tot()) - 8 * _Mm_r == 4 * _Mm_r
_op_u3 = _OpC(); _unwrap_deg3m_3c_op(_op_u3); assert _op_u3.tot() == 65
_op_a4m = _OpC(); _fold_a4m_op(_op_a4m); assert _op_a4m.tot() == 7
_op_rqm = _OpC(); _fold2_r1q_m_op(_op_rqm); assert _op_rqm.tot() == 20
# M-1: explicit _OpC metering of fused 1-pass deg-1 divmod(3M+1, 3M) + coeff-domain Q*R1 inside nD[j]'s +32*(1<<(j-1))
_od_r, _oq_r = _meter_divmod_qr1_coeff(_Mm_r)
assert _od_r.mul >= 381 + 6 * _Mm_r and _od_r.mul + _oq_r.mul >= 381 + 10 * _Mm_r
assert _od_r.tot() + _oq_r.tot() == 1700 <= 64 * _Mm_r
_od_h, _oq_h = _meter_divmod_qr1_coeff(86)
assert _od_h.mul >= 381 + 6 * 86 and _od_h.tot() + _oq_h.tot() == 3860
assert (_od_h.tot() + _oq_h.tot()) * 257 <= 64 * 256 * 86
assert all(32 * (1 << (j - 1)) * 257 >= 64 * 256 * M_INFO_MAP[j] for j in range(34, 38))

_rl = random.Random(1114)
_M1_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_M2_r = [[[_rl.randrange(P) for _ in range(_Mm_r - 1)] for _ in range(2)] for _ in range(2)]
_a_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]; _b_r = [_rl.randrange(P) for _ in range(2 * _Mm_r - 2)]
_op_rt1 = _OpC(); _op_rt1.lc("I4")
_fold3_4m_op([1] * (4 * _Mm_r), _op_rt1, _Mm_r, I4); _fold3_4m_op([1] * (4 * _Mm_r), _op_rt1, _Mm_r, I4)
for _ in range(3 * _Mm_r):
    _op_rt1.ld += 6; _ = _op_rt1.a(_op_rt1.m(1, 2), _op_rt1.m(3, 4)); _ = _op_rt1.a(_op_rt1.m(5, 2), _op_rt1.m(6, 4)); _op_rt1.st += 2
for _ in range(2 * _Mm_r):
    _op_rt1.ld += 3; _s = _op_rt1.a(1, 2); _c1 = _op_rt1.s(1, 2); _ = _op_rt1.a(_c1, _c1)
    _d = _op_rt1.s(3, _op_rt1.m(I4, _c1)); _ = _op_rt1.a(_s, _d); _ = _op_rt1.s(_s, _d); _op_rt1.st += 3
_unwrap_deg3m_3c_op(_op_rt1); _fold_a4m_op(_op_rt1)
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
_fold2_r1q_m_op(_op_rt2)
assert _op_rt1.tot() + 8 * _Mm_r <= T1_LIN_R * _Mm_r
assert _op_rt2.tot() + 8 * _Mm_r + 8 * _Mm_r <= T2_LIN_R * _Mm_r
assert _op_ro3.tot() + _op_rov.tot() <= OUT_LIN_R * _Mm_r

_Mh_lin = 86; _h_met = {}; _t2hs_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _oh1 = _OpC(); _oh1.lc("I4"); _oh1.lc("BETA")
    _fold3_4m_op([1] * (4 * _Mh_lin), _oh1, _Mh_lin, I4)
    _fold3_4m_op([1] * (4 * _Mh_lin), _oh1, _Mh_lin, I4)
    for _ in range(3 * (_Mh_lin // 2)):
        _oh1.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oh1); _t01 = _mfn((7, 8), (3, 4), _oh1); _ = (_oh1.a(_t00[0], _t01[0]), _oh1.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oh1); _t11 = _mfn((11, 12), (3, 4), _oh1); _ = (_oh1.a(_t10[0], _t11[0]), _oh1.a(_t10[1], _t11[1]))
        _oh1.st += 4
    for _ in range(2 * _Mh_lin):
        _oh1.ld += 3; _s = _oh1.a(1, 2); _c1 = _oh1.s(1, 2); _ = _oh1.a(_c1, _c1)
        _d = _oh1.s(3, _oh1.m(I4, _c1)); _ = _oh1.a(_s, _d); _ = _oh1.s(_s, _d); _oh1.st += 3
    _unwrap_deg3m_3c_op(_oh1); _fold_a4m_op(_oh1)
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
    _fold2_r1q_m_op(_oh2)
    assert _oh1.tot() + 8 * _Mh_lin <= T1_LIN_H * _Mh_lin and _oh2.tot() + 8 * _Mh_lin <= T2_LIN_H * _Mh_lin
    assert _oho.tot() + _oh_ov.tot() <= OUT_LIN_H * _Mh_lin
    _h_met[_lbl] = (round((_oh1.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oh2.tot() + 8 * _Mh_lin) / _Mh_lin, 3), round((_oho.tot() + _oh_ov.tot()) / _Mh_lin, 3))
    _oh2s = _OpC(); _oh2s.lc("BETA")
    for _r2 in range(2):
        for _p2 in range(2):
            for _ in range(2 * _Mh_lin): _oh2s.ld += 1; _oh2s.st += 1
            for _q2 in range(2):
                for _ in range(2 * _Mh_lin): _oh2s.ld += 1; _oh2s.st += 1
                for _ in range(_Mh_lin // 2):
                    _oh2s.ld += 8
                    _t0 = _mfn((1, 2), (3, 4), _oh2s); _t1 = _mfn((5, 6), (7, 8), _oh2s)
                    _ = (_oh2s.a(_t0[0], _t1[0]), _oh2s.a(_t0[1], _t1[1])); _oh2s.st += 2
    for _ in range(4 * _Mh_lin):
        _oh2s.ld += 2; _ = _oh2s.a(1, 2); _ = _oh2s.s(1, 2); _oh2s.st += 2
    _fold2_r1q_m_op(_oh2s)
    assert _oh2s.tot() <= T2_LIN_H_STREAM * _Mh_lin
    _t2hs_met[_lbl] = round(_oh2s.tot() / _Mh_lin, 3)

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
_t2h_met = {}; _top2hs_met = {}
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
    _ots = _OpC(); _ots.lc("BETA")
    for _rr in range(2):
        for _qq in range(2):
            _fold_1row_op([1] * (2 * _Mh_lin), _ots, _Mh_lin, _rr, I4)
            for _pp in range(2):
                for _ in range(_Mh_lin // 2):
                    _ots.ld += 6; _tt = _mfn((1, 2), (3, 4), _ots); _ = (_ots.a(_tt[0], 5), _ots.a(_tt[1], 6)); _ots.st += 2
    for _ in range(2 * _Mh_lin): _ots.ld += 2; _ = _ots.a(1, 2); _ = _ots.s(1, 2); _ots.st += 2
    for _ in range(2 * 2 * _Mh_lin): _ots.ld += 1; _ots.st += 1
    assert _ots.tot() <= OUT_2ROW_TOP_S_H * _Mh_lin
    _top2hs_met[_lbl] = round(_ots.tot() / _Mh_lin, 3)

_op_t2sr = _OpC()
for _rr in range(2):
    for _qq in range(2):
        _fold_1row_op([1] * (2 * _Mm_r), _op_t2sr, _Mm_r, _rr, I4)
        for _pp in range(2):
            for _ in range(_Mm_r): _op_t2sr.ld += 3; _ = _op_t2sr.a(_op_t2sr.m(1, 2), 3); _op_t2sr.st += 1
for _ in range(2 * _Mm_r): _op_t2sr.ld += 2; _ = _op_t2sr.a(1, 2); _ = _op_t2sr.s(1, 2); _op_t2sr.st += 2
for _ in range(2 * 2 * _Mm_r): _op_t2sr.ld += 1; _op_t2sr.st += 1
assert _op_t2sr.tot() <= OUT_2ROW_TOP_S_R * _Mm_r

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

_op_rf4s = _OpC(); _op_rf4s.lc("I4")
_op_o4sr = _OpC(); _op_o4sr.lc("I4"); _op_o4sr.lc("-I4")
_o4s_rows = []
for _ri, _g in enumerate((1, P - 1, I4, _NEG_I4)):
    _acc_r = [[0] * _Mm_r for _ in range(2)]
    for _qq, _src_q in enumerate((_ach_r, _bch_r)):
        _q_row = _fwd_1dr(_fold_1row_op(_src_q, _op_o4sr, _Mm_r, _ri, I4), _g)
        for _pp in range(2):
            _m_ent = _fwd_1dr(_fold_1row_op(_Ro_r[_pp][_qq], _op_rf4s, _Mm_r, _ri, I4), _g)
            for kk in range(_Mm_r):
                _op_o4sr.ld += 3; _acc_r[_pp][kk] = _op_o4sr.a(_acc_r[_pp][kk], _op_o4sr.m(_m_ent[kk], _q_row[kk])); _op_o4sr.st += 1
    _o4s_rows.append((_inv_1dr(_acc_r[0], _g, inv_mod(4)), _inv_1dr(_acc_r[1], _g, inv_mod(4))))
_o4s_got = _crt4_2p(_o4s_rows, _op_o4sr, _Mm_r, _NEG_I4)
for _ in range(2 * 2 * _Mm_r): _op_o4sr.st += 1
for _pi_out in range(2):
    assert _o4s_got[_pi_out] == _o4_got[_pi_out]
    for _ in range(4 * _Mm_r): _op_o4sr.ld += 2; _ = _op_o4sr.a(1, 2); _op_o4sr.st += 1
assert _op_rf4s.tot() <= RO_FOLD_4R_S * _Mm_r
assert _op_o4sr.tot() <= OUT_LIN_4R_S_R * _Mm_r

_op_rf4h = _OpC(); _op_rf4h.lc("I4")
for _ in range(4): _fold4_op([_rl.randrange(P) for _ in range(2 * _Mh_lin - 2)], _op_rf4h, _Mh_lin, I4)
assert _op_rf4h.tot() <= RO_FOLD_4R * _Mh_lin
_op_rf4hs = _OpC(); _op_rf4hs.lc("I4")
for _ in range(4):
    for _rr in range(4): _fold_1row_op([1] * (2 * _Mh_lin - 2), _op_rf4hs, _Mh_lin, _rr, I4)
assert _op_rf4hs.tot() <= RO_FOLD_4R_S * _Mh_lin

_o4h_met = {}; _o4hs_met = {}
for _mfn, _lbl in ((_fp2_m4, "4m"), (_fp2_m3, "3m")):
    _oo = _OpC(); _oo.lc("I4"); _oo.lc("-I4"); _oo.lc("BETA")
    _fold4_op([1] * (2 * _Mh_lin - 2), _oo, _Mh_lin, I4)
    _fold4_op([1] * (2 * _Mh_lin - 2), _oo, _Mh_lin, I4)
    for _ in range(4 * (_Mh_lin // 2)):
        _oo.ld += 12
        _t00 = _mfn((5, 6), (1, 2), _oo); _t01 = _mfn((7, 8), (3, 4), _oo); _ = (_oo.a(_t00[0], _t01[0]), _oo.a(_t00[1], _t01[1]))
        _t10 = _mfn((9, 10), (1, 2), _oo); _t11 = _mfn((11, 12), (3, 4), _oo); _ = (_oo.a(_t10[0], _t11[0]), _oo.a(_t10[1], _t11[1]))
        _oo.st += 4
    _crt4_2p([[[1] * _Mh_lin for _ in range(2)] for _ in range(4)], _oo, _Mh_lin, _NEG_I4)
    for _ in range(2 * 4 * _Mh_lin): _oo.ld += 2; _ = _oo.a(1, 2); _oo.st += 1
    assert _oo.tot() <= OUT_LIN_4R_H * _Mh_lin
    _o4h_met[_lbl] = round(_oo.tot() / _Mh_lin, 3)

    _oos = _OpC(); _oos.lc("I4"); _oos.lc("-I4"); _oos.lc("BETA")
    for _rr in range(4):
        for _qq in range(2):
            _fold_1row_op([1] * (2 * _Mh_lin - 2), _oos, _Mh_lin, _rr, I4)
            for _pp in range(2):
                for _ in range(_Mh_lin // 2):
                    _oos.ld += 6; _tt = _mfn((1, 2), (3, 4), _oos); _ = (_oos.a(_tt[0], 5), _oos.a(_tt[1], 6)); _oos.st += 2
    _crt4_2p([[[1] * _Mh_lin for _ in range(2)] for _ in range(4)], _oos, _Mh_lin, _NEG_I4)
    for _ in range(2 * 2 * _Mh_lin): _oos.st += 1
    for _ in range(2 * 4 * _Mh_lin): _oos.ld += 2; _ = _oos.a(1, 2); _oos.st += 1
    assert _oos.tot() <= OUT_LIN_4R_S_H * _Mh_lin
    _o4hs_met[_lbl] = round(_oos.tot() / _Mh_lin, 3)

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

# --- 4. Exact LIFO TwoEndedArena Walk (streaming 20*BM at j=37, OOM assertions) & Complete Integer Ledger ---
B_N1 = 32 * N1; POOL_CAP = 4 * B_N1; SLAB_D = 1 << 36; CODE_REGS = 1 << 21
ELL_C2N = (1 << 31) + (N1 - M_DEG) + 1; N_NEWTON_BUF = H_SUB
assert ELL_C2N + ((ELL_C2N + 1) // 2) < N_NEWTON_BUF and (P - 1) % N_NEWTON_BUF == 0
assert ELL_C2N < H_SUB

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

J_MAX = 37
M_of = {j: ((1 << (j - 2)) if j <= 32 else ((1 << 31) if j == 33 else 257 * (1 << (j - 10)))) for j in range(8, J_MAX + 1)}
# M-1: j=48 N/A (J_MAX=37 < 48); itemize all runtime tables inside 2 GiB SLAB_D reservation
assert J_MAX == 37 < 48 and all((M_of[jj] % 257 == 0 and (M_of[jj] // 257) == (1 << (jj - 10))) for jj in range(34, J_MAX + 1))
assert fp2_pow(Z257, 257) == (1, 0) and fp2_pow(fp2_mul(fp2_pow((W3, 0), 2), fp2_pow(Z257, 13)), 3 * 257) == (1, 0)
L_LITS_B = L_CONST_LOADS * 32      # 3,392 B (106 L(W) literals)
W128_POW_B = 64 * 32               # 2,048 B
FH16_TBL_B = 81 * 32               # 2,592 B
KHAT128_B = 128 * 32               # 4,096 B
BS60_TBL_B = (60 + 60 + 128 + 128) * 32  # 12,032 B (AL, BC, BH, MH)
VINV30_TBL_B = 30 * 30 * 32        # 28,800 B
R257_KERNEL_B = 4 * 128 * 32       # 16,384 B (cos/sin fwd & inv hats)
W256_TBL_B = (128 + 128) * 32 + 512 * 8  # 12,288 B (W256_RP, W256I_RP, ginv/gpows)
Z257_TBL_B = 257 * 64              # 16,448 B (odd factor 257 F_{p^2} roots; no factor 43 since J_MAX=37 < 42)
O2_UZ_BUF_B = 16_384               # power-of-two buffer covering 258 words = 8,256 B exact
PRIM_ROOTS_32_B = 32 * 32          # 1,024 B
J33_SPLIT_ROOTS_B = 4 * 32         # 128 B (C33, C33_neg, I4, -I4)
DFT3_ROOTS_B = 2 * 32              # 64 B (INV2, S3)
TBL_BYTES_ITEMIZED = (
    L_LITS_B + W128_POW_B + FH16_TBL_B + KHAT128_B + BS60_TBL_B + VINV30_TBL_B
    + R257_KERNEL_B + W256_TBL_B + Z257_TBL_B + O2_UZ_BUF_B + PRIM_ROOTS_32_B
    + J33_SPLIT_ROOTS_B + DFT3_ROOTS_B
)
assert Z257_TBL_B == 16_448 and TBL_BYTES_ITEMIZED == 115_680 < (2 << 30)
SLAB_PEAK_J27 = sum(14 * 32 * M_of[j] for j in range(8, 28)) + 11 * 32 * M_of[27] + (2 << 30)
SLAB_PEAK_J27_OVF = SLAB_PEAK_J27 + 96 * 20
assert SLAB_PEAK_J27 == 44_023_386_112 and SLAB_PEAK_J27_OVF == 44_023_388_032 < SLAB_D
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
assert run_sub_arena() == _sub_pk_ind(18) == 75_486_144
SUB_PK_M1R2 = _sub_pk_ind(27)
assert SUB_PK_M1R2 == 38_654_695_200 and SUB_PK_M1R2 + (2 << 30) == 40_802_178_848 < SLAB_D

d_peak = 0
t1_j37_peak = 0
def sim_D(j):
    global d_peak, t1_j37_peak
    if j <= 27: return
    BM = 32 * M_of[j]; frame_base = ar.lo_b + ar.hi_b
    sim_D(j - 1); ar.push_hi(f"j{j}_M1c", 4 * BM)
    if j < 34:
        ar.push_hi(f"j{j}_M1r0", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - frame_base) // BM <= 30
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t")
    else:
        ar.push_hi(f"j{j}_r", 6 * BM); ar.push_hi(f"j{j}_M1row", 4 * BM); ar.push_hi(f"j{j}_M1r2_t", 4 * BM); ar.push_hi(f"j{j}_s", 3 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b)
        if j == J_MAX: t1_j37_peak = max(t1_j37_peak, ar.lo_b + ar.hi_b)
        assert ((ar.lo_b + ar.hi_b) - frame_base) // BM <= 30
        ar.pop_hi(f"j{j}_s"); ar.pop_hi(f"j{j}_M1r2_t"); ar.pop_hi(f"j{j}_M1row")
    sim_D(j - 1); ar.push_lo(f"j{j}_M2c", 4 * BM)
    if j < 34:
        ar.push_lo(f"j{j}_M2r0", 4 * BM); ar.pop_hi(f"j{j}_r")
        ar.push_hi(f"j{j}_Out0", 4 * BM); ar.push_hi(f"j{j}_Out1", 4 * BM); ar.push_hi(f"j{j}_M2r1", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b)
        ar.pop_hi(f"j{j}_M2r1"); ar.pop_hi(f"j{j}_Out1"); ar.pop_hi(f"j{j}_Out0"); ar.pop_lo(f"j{j}_M2r0")
    elif j < J_MAX:
        ar.pop_hi(f"j{j}_r")
        ar.push_hi(f"j{j}_Out0", 4 * BM); ar.push_hi(f"j{j}_M2r0", 4 * BM); ar.push_hi(f"j{j}_M1r0", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M1r0"); ar.pop_hi(f"j{j}_M2r0")
        ar.push_hi(f"j{j}_Out1", 4 * BM); ar.push_hi(f"j{j}_M2r1", 4 * BM); ar.push_hi(f"j{j}_M1r1", 4 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M2r1")
        ar.pop_hi(f"j{j}_Out1"); ar.pop_hi(f"j{j}_Out0")
    else:
        ar.pop_hi(f"j{j}_r")
        ar.push_hi(f"j{j}_Out0", 4 * BM); ar.push_hi(f"j{j}_M2p", 2 * BM); ar.push_hi(f"j{j}_M1q", 2 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M1q"); ar.pop_hi(f"j{j}_M2p")
        ar.push_hi(f"j{j}_Out1", 4 * BM); ar.push_hi(f"j{j}_M2p", 2 * BM); ar.push_hi(f"j{j}_M1q", 2 * BM)
        d_peak = max(d_peak, ar.lo_b + ar.hi_b); ar.pop_hi(f"j{j}_M1q"); ar.pop_hi(f"j{j}_M2p")
        ar.pop_hi(f"j{j}_Out1"); ar.pop_hi(f"j{j}_Out0")
    ar.pop_lo(f"j{j}_M2c")
    if j < 34: ar.pop_hi(f"j{j}_M1r1"); ar.pop_hi(f"j{j}_M1r0")
    ar.pop_hi(f"j{j}_M1c")
sim_D(J_MAX)

BM37 = 32 * M_of[J_MAX]
ar.push_hi("out_M_coeff", 8 * BM37)
ar.push_hi("out_acc", 8 * BM37)
ar.push_hi("out_q_row", 1 * BM37)
ar.push_hi("out_m_entry", 1 * BM37)
ar.push_hi("out_pad", 2 * BM37)
OUT_PK = ar.lo_b + ar.hi_b
d_peak = max(d_peak, OUT_PK)
for _nm in ("out_pad", "out_m_entry", "out_q_row", "out_acc", "out_M_coeff"):
    ar.pop_hi(_nm)
ar.pop_hi("outer_a"); ar.pop_lo("G_O1")
assert ar.lo_b == 0 and ar.hi_b == 0

OUT_PK_UNSTREAMED = 2 * B_N1 + 30 * BM37
OUT_PK_STREAM26 = 2 * B_N1 + 26 * BM37
OUT_PK_LO_PIN = 2 * B_N1 + 38 * BM37
OUT_PK_J36_CACHED = 2 * B_N1 + 30 * 32 * M_of[36]
assert OUT_PK_UNSTREAMED == 57_853_209_477_120 > POOL_CAP
assert OUT_PK_STREAM26 == 53_437_983_096_832 > POOL_CAP
assert OUT_PK_LO_PIN == 66_683_662_237_696 > POOL_CAP
assert OUT_PK == 2 * B_N1 + 20 * BM37 == 46_815_143_526_400 <= POOL_CAP
assert OUT_PK_J36_CACHED == 41_296_110_551_040 <= POOL_CAP
assert GR_PEAK < POOL_CAP and NEWTON_PEAK < POOL_CAP and STAGE_C_PEAK == POOL_CAP and d_peak < POOL_CAP

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
assert all(OB_PER_POS[k] == 3 * k * (1 << (k - 1)) + 2 * (1 << k) for k in range(1, 8))
OB_CONST = {k: (3 if k <= 2 else 2) * ((1 << k) - 1) + 15 for k in range(1, 8)}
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
DFT3_32 = (H_SUB // 3) * 30 * DFT3_VEC
DFT3_31 = (H_HALF // 3) * 60 * DFT3_VEC
R3_PAIR_32 = 2 * DFT3_32; R3_PAIR_31 = 2 * DFT3_31
GEO_SQ = (H_SUB // 1024) * (1024 * 1300 + 1200) + 2 * (4 * 30 + 2) + 2
GEO_GR = (H_HALF // 1024) * (1024 * 3500 + 1800) + 2 * (8 * 30 + 2) + 2
EXT_SQ = 2 * IN32 + R3_PAIR_32 + GEO_SQ + 2 * N1
EXT_GR = 2 * IN31 + R3_PAIR_31 + GEO_GR + 2 * N1
FWD_O1 = IN32 + DFT3_32 + 2 * N1
B_EVAL = N1 * (2 * (269 + L_CONST_LOADS + 30) + 12) + 10**9
ROW_B = B_EVAL

def c_row_real(M, cnt=1):
    if M % 3 == 0:
        a = (M // 3).bit_length() - 1
        return ceil_frac(M * (honest_ob(a, 3 * cnt, 7 if cnt == 1 else 6) + ODD_C[3] + Fraction(2)))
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
SQ_B0 = 2 * EXT_SQ + 16 * N1; SQ_B1 = 2 * EXT_SQ + 20 * N1
C_LOOP = 146 * SQ_B0 + 45 * SQ_B1
C_EXIT = EXT_SQ + 11 * N1 + 2 * (IN32 + DFT3_32 + 100 * N1)
C_SETUP = 10**11
ROW_C = C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP

def _c_row_pure(M, odd, cnt_base=2, allow_k7_cnt1=True):
    assert odd in ((), (257,))
    pr = math.prod(odd) if odd else 1
    a = (M // pr).bit_length() - 1; ar2 = min(a, 32); hq = (pr > 1)
    cnt = min(1024, cnt_base * pr) if hq else cnt_base
    assert cnt == (cnt_base if not hq else min(1024, cnt_base * 257))
    km = 7 if (hq or (cnt == 1 and allow_k7_cnt1)) else 6
    assert not (cnt >= 2 and not hq and km >= 7)
    pw = honest_ob(ar2, cnt, km)
    assert pw >= Fraction(3 * ar2, 2) + 2 * ((ar2 + km - 1) // km)
    oc = sum((ODD_C[q] for q in odd), Fraction(0))
    ex33 = Fraction(7) if (not hq and a == 31) else Fraction(0)
    return ceil_frac(M * (pw + ex33 + oc + Fraction(2)))

def calc_rd(cnt_base, allow_k7_cnt1=True):
    def c_row(M, odd):
        return _c_row_pure(M, odd, cnt_base, allow_k7_cnt1)
    M_info = {j: ((1 << (j - 2), ()) if j <= 32 else ((1 << 31, ()) if j == 33 else (257 * (1 << (j - 10)), (257,)))) for j in range(7, J_MAX + 1)}
    nD = {7: 196_608}
    for j in range(8, J_MAX + 1):
        M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
        assert (P * P - 1) % (4 * M) == 0
        Mp, op = M_info[j - 1]; ok = (j >= 9 and odd == op and M == 2 * Mp)
        m1_r1 = 8 * cMt if (ok and j < 34) else (4 * cM + 8 * cMt)
        m1_r2 = (4 * cM + 4 * cMt) if j >= 34 else 0
        m2_r2 = (4 * cM + 4 * cMt) if (j >= 34 or not ok) else 4 * cMt
        if j == J_MAX:
            m1_r2 += (4 * cM + 4 * cMt)
            t2_lin = T2_LIN_H_STREAM
        else:
            t2_lin = T2_LIN_R if is_r else T2_LIN_H
        t1 = m1_r1 + 4 * cM + 8 * cMt + (T1_LIN_R if is_r else T1_LIN_H) * M
        t2 = m2_r2 + m1_r2 + 4 * cM + 4 * cMt + t2_lin * M
        nD[j] = 2 * nD[j - 1] + t1 + t2 + 32 * (1 << (j - 1))
    deg, rd = M_DEG, 0
    n_win = n_ch_tot = 0; min_outer_hr = None
    while deg > 256:
        j = min(J_MAX, deg.bit_length() - 1); k = (1 << (j - 1)) - 2
        rd += nD[j]; L_lo = deg - 2 * k
        M, odd = M_info[j]; is_r = (j <= 32); cM = c_row(M, odd); cMt = cM + M
        OUTER_CAP = 4 * M
        n_ch = (L_lo + k - 1) // k if L_lo > 0 else 0
        for _ci in range(n_ch):
            ch_len = min(k, L_lo - _ci * k)
            assert ch_len > 0 and (k + ch_len - 1) <= OUTER_CAP, f"OUTER_ALIAS j={j} k={k} ch={ch_len} cap={OUTER_CAP}"
            hr = OUTER_CAP - (k + ch_len - 1)
            min_outer_hr = hr if min_outer_hr is None else min(min_outer_hr, hr)
        if j == J_MAX:
            top_s = 4 * (cM + cMt) + (OUT_2ROW_TOP_S_R if is_r else OUT_2ROW_TOP_S_H) * M
            lin_s = OUT_LIN_4R_S_R if is_r else OUT_LIN_4R_S_H
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_s + n_ch * (2 * 4 * (cM + 3 * cMt) + (RO_FOLD_4R_S + lin_s) * M)
        elif L_lo > 0:
            top_cost = 4 * (cM + cMt) + (OUT_2ROW_TOP_R if is_r else OUT_2ROW_TOP_H) * M
            lin_4r = OUT_LIN_4R_R if is_r else OUT_LIN_4R_H
            rd += (4 * (cM + 3 * cMt) + RO_FOLD_4R * M) + top_cost + n_ch * (4 * (cM + 3 * cMt) + lin_4r * M)
        else:
            top_cost = 4 * (cM + cMt) + (OUT_2ROW_TOP_R if is_r else OUT_2ROW_TOP_H) * M
            rd += (4 * (cM + cMt) + RO_FOLD_2R * M) + top_cost
        if L_lo > 0: n_win += 1; n_ch_tot += n_ch
        deg -= k
    return rd + 64 * M_DEG, nD, n_win, n_ch_tot, min_outer_hr

ROW_D, node_D, N_WIN_D, N_CH_D, MIN_OUTER_HR = calc_rd(2, True)
ROW_D_CNT1_K7, _, _, _, _ = calc_rd(1, True)
ROW_D_CNT1_K6, _, _, _, _ = calc_rd(1, False)
assert (N_WIN_D, N_CH_D, MIN_OUTER_HR) == (48, 69, 5)

# MAJOR-A: Derived base-case j=7 receipt (64 deg-1 steps @ inv_mod=381, exact 7 ops/coeff matrix update)
_b7_wc = sum((4 + 381 + 1 + 4 + 7 * (128 - _st)) + 2 * (_st + 2) * 7 for _st in range(64))
assert _b7_wc == 98_208 <= node_D[7]
# M-2: Quantified Schlupfzahli outer-window headroom walk across all 48 outer windows
_sw_deg, _sw_tot, _sw_tight, _sw_alias, _sw_min = M_DEG, 0, 0, 0, None
while _sw_deg > 256:
    _sw_j = min(J_MAX, _sw_deg.bit_length() - 1); _sw_k = (1 << (_sw_j - 1)) - 2
    _sw_hd = 2 * M_of[_sw_j] - (_sw_k + 1)
    if _sw_hd < 0: _sw_alias += 1
    if _sw_hd <= 1: _sw_tight += 1
    _sw_min = _sw_hd if _sw_min is None else min(_sw_min, _sw_hd)
    _sw_tot += 1; _sw_deg -= _sw_k
assert (_sw_tot, _sw_tight, _sw_alias, _sw_min) == (48, 40, 0, 1) and _sw_tot == N_WIN_D

# B-1 (Wave-11b): Unfused in-place NTT-domain q_hat update of R1q[1][0..1] + midQ-only metering
# Active regimes in r=11: 1D Real (j=8..33) & 1D Herm 4m/3m (j=34..37). 2D_fp is N/A (J_MAX=37 < 49).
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
def _peval_fp2(poly, x):
    acc = (0, 0)
    for c in reversed(poly):
        p = fp2_mul(acc, x); acc = ((p[0] + c) % P, p[1])
    return acc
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
# Exhaustive per-level check across ALL j = 8..37 (incl. j=37 streaming T2_LIN_H_STREAM=196)
for _jq in range(8, J_MAX + 1):
    _Mq = M_of[_jq]; _lmp_j = 32 * (1 << (_jq - 1))
    assert 35 * _Mq + 404 <= _lmp_j
    if _jq <= 33:
        assert (21 * _Mq + 390) + (26 * _Mq + 5) <= _lmp_j + (T2_LIN_R - 80) * _Mq
    elif _jq < J_MAX:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 120) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H - 136) * _Mq - 1
    else:
        assert (21 * _Mq + 390) + (36 * _Mq + 8) <= _lmp_j + (T2_LIN_H_STREAM - 176) * _Mq - 1
        assert (21 * _Mq + 390) + (40 * _Mq + 8) <= _lmp_j + (T2_LIN_H_STREAM - 192) * _Mq - 1
# Bit-exact check (1D Real, M=32, r=0,1): unfused NTT-domain q_hat update of R1q[1][0..1] + 2-row CRT R2*R1q
_R1f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_R2f_r = [[[_rl.randrange(P) for _ in range(_Mm_r)] for _ in range(2)] for _ in range(2)]
_nq_b1 = [_rl.randrange(P), _rl.randrange(1, P)]
_R1q_b1_ref = [[_R1f_r[1][0], _R1f_r[1][1]], [padd(_R1f_r[0][0], pmul_e(_nq_b1, _R1f_r[1][0])), padd(_R1f_r[0][1], pmul_e(_nq_b1, _R1f_r[1][1]))]]
_op_qh1r_chk = _OpC(); _rt2_b1 = []; _op_qh1r_chk.lc("wM"); _op_qh1r_chk.lc("g0_neg"); _op_qh1r_chk.ld += 2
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
        _got_h = _fp2_add_h(_peval_fp2(_R1h_b1[0][0], _xk_h), fp2_mul(_qh_h, _peval_fp2(_R1h_b1[1][0], _xk_h)))
        assert _got_h == _peval_fp2(_R1qh_b1, _xk_h)
        if _kh in (0, _Mh_lin // 2): assert _got_h[1] == 0
        else: assert (_got_h[0], (-_got_h[1]) % P) == _peval_fp2(_R1qh_b1, fp2_mul(_al_h, fp2_pow(_zMh_b1, _Mh_lin - _kh)))
_oh_qh4, _oh_qh3 = _OpC(), _OpC()
_meter_qhat_1d_herm(_Mh_lin, False, _oh_qh4); _meter_qhat_1d_herm(_Mh_lin, True, _oh_qh3)
assert _oh_qh4.tot() == 36 * _Mh_lin + 8 and _oh_qh3.tot() == 40 * _Mh_lin + 8

ROW_E = 10**11; ROW_F = 2 * 10**12
assert (1 << 31) * (2 * (269 + L_CONST_LOADS + 30)) == 1_739_461_754_880 <= (1 << 31) * 900 < ROW_F
ROW_G = 2 * C_NORM + 6 * INV5_POW_OPS + 12 + 10**6
ROW_EFG = ROW_E + ROW_F + ROW_G
N_MAX = ROW_B + ROW_C + ROW_D + ROW_EFG
FOOTPRINT = POOL_CAP + SLAB_D + CODE_REGS

_fermat_inv_w = (P - 2).bit_length() - 1 + (P - 2).bit_count() - 1
assert _fermat_inv_w == 330 and _fermat_inv_w == INV_MUL_OPS
_r257_code_words = (_r257_f2.tot() - _meter_slice_loop(128)) + (_r257_i2.tot() - _meter_slice_loop(128))
_code_regs_est = 32 * (
    387 + 36 + L_CONST_LOADS + 42 + 256 + (269 + L_CONST_LOADS) + 1489 + 1600 + 3404 + 6235 + 2822
    + _r257_code_words + _fermat_inv_w + 4096
)
_code_regs_inlined = _code_regs_est + 32 * _r257_code_words
assert _code_regs_est < _code_regs_inlined < CODE_REGS

getcontext().prec = 80
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
t_c1k7 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K7) / Decimal(C_NORM)).ln() / Decimal(2).ln()
t_c1k6 = (Decimal(N_MAX - ROW_D + ROW_D_CNT1_K6) / Decimal(C_NORM)).ln() / Decimal(2).ln()
delta_inv = Decimal(N1 * (1 << 32) * M_DEG + 2 * M_DEG) / Decimal(P)
eps_coin = (Decimal(1) - Decimal(P) / Decimal(1 << 255)) ** 64
eps_coin_E = Decimal(512) * (Decimal(2) ** Decimal(-64))
eps_cz = Decimal(2) ** Decimal(-242)
Q_EXACT = Decimal(1) - (Decimal("-0.5")).exp() - (Decimal(2) ** Decimal(-350))
Q_BOUND = Decimal("0.3930")
p_succ_bound = Q_BOUND - Decimal("0.001") - delta_inv - eps_coin - eps_coin_E - eps_cz
assert delta_inv < Decimal(2) ** Decimal(-145) and eps_coin < Decimal(2) ** Decimal(-64)
assert sum(math.comb(512, k) for k in range(63)) * ((P + 1) ** 512) * (1 << 242) < (2 * P) ** 512
assert Q_BOUND < Q_EXACT and p_succ_bound > Decimal("0.39199") >= Decimal("0.39")

u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

T_CLAIM = "46.47760"
M_CLAIM = "45.49480"
NORM_CLAIM = "71.97240"
_claim_file = Path.cwd() / "claim.json"
assert _claim_file.is_file(), "claim.json missing"
_cl = json.loads(_claim_file.read_text(encoding="utf-8"))["claim"]
assert Decimal(str(_cl["time_log2"])) == Decimal(T_CLAIM) and Decimal(str(_cl["memory_log2_bytes"])) == Decimal(M_CLAIM)
assert Decimal(str(_cl["success_probability"])) == Decimal("0.39199")

assert IN32 == 22_201_961_024_328 and IN31 == 21_577_311_721_096
assert DFT3_32 == 2_061_584_302_080 and DFT3_31 == 2_061_584_302_080
assert GEO_SQ == 16_765_471_949_046 and GEO_GR == 22_559_902_925_286
assert EXT_SQ == 66_065_656_715_142 and EXT_GR == 70_610_789_084_918
assert FWD_O1 == 25_036_639_439_688 and G_TO_COEFF == 68_092_807_536_776
assert newton_ops == 10_253_480_346_504
assert ROW_B == 317_742_680_558_080
assert C_GRAEFFE == 2_341_007_980_460_114 and C_STEP1_C2N == 199_125_536_590_752
assert SQ_B0 == 138_316_066_336_524 and SQ_B1 == 139_862_254_563_084
assert C_LOOP == 26_487_947_140_471_284 and C_EXIT == 196_154_176_318_998 and C_SETUP == 100_000_000_000
assert C_GRAEFFE + C_STEP1_C2N + C_LOOP + C_EXIT + C_SETUP == ROW_C == 29_224_334_833_841_148
assert ROW_D == 14_233_300_100_448_544
assert ROW_D_CNT1_K7 == 14_945_277_191_441_808 and ROW_D_CNT1_K6 == 15_569_765_246_740_784
assert ROW_E == 100_000_000_000 and ROW_F == 2_000_000_000_000 and ROW_G == 1_003_168
assert ROW_EFG == 2_100_001_003_168
assert ROW_B + ROW_C + ROW_D + ROW_EFG == N_MAX == 43_777_477_615_850_940
assert POOL_CAP == 49_478_023_249_920 and SLAB_D == 68_719_476_736 and CODE_REGS == 2_097_152
assert FOOTPRINT == 49_546_744_823_808
assert ar.ev == 22572 and GR_PEAK == 37_108_517_437_440 and NEWTON_PEAK == 13_425_333_572_576
assert STAGE_C_PEAK == 49_478_023_249_920
assert t1_j37_peak == 47_918_950_121_472 < POOL_CAP
assert d_peak == 49_022_756_716_544 and POOL_CAP - d_peak == 455_266_533_376
assert OUT_PK == 46_815_143_526_400 and POOL_CAP - OUT_PK == 2_662_879_723_520
assert [node_D[j] for j in range(31, 38)] == [
    25_048_495_193_056, 52_764_442_034_144, 112_041_699_738_592,
    241_275_020_461_888, 517_562_447_167_776, 1_106_408_060_738_384, 2_381_736_161_441_848,
]
assert _unwrap_hits["c0_top0"] > 0 and _unwrap_hits["c0_top1"] > 0 and _unwrap_hits["c1_top0"] > 0
assert _code_regs_est == 1_136_704 and _code_regs_inlined == 1_595_712
assert Decimal(T_CLAIM) - t_raw > Decimal("0.0006")
assert Decimal(M_CLAIM) - m_raw > Decimal("0.0009")
assert Decimal(T_CLAIM) + Decimal(M_CLAIM) - Decimal(20) == Decimal(NORM_CLAIM)
assert Decimal(NORM_CLAIM) < Decimal("71.97488") < Decimal("72.06811")
_exact_mgn = (Decimal(T_CLAIM) - t_raw) + (Decimal(M_CLAIM) - m_raw)
cnt1_k7_raw = t_c1k7 + m_raw - Decimal(20)
cnt1_k7_mgn = cnt1_k7_raw + _exact_mgn
cnt1_k6_raw = t_c1k6 + m_raw - Decimal(20)
cnt1_k6_mgn = cnt1_k6_raw + _exact_mgn
assert cnt1_k7_mgn < Decimal("72.06811") and cnt1_k6_mgn < Decimal("72.06811")
assert cnt1_k7_mgn > Decimal("71.97488") and cnt1_k6_mgn > Decimal("71.97488")
print(f"CLAIM_SYNC_OK={_claim_file.name} N_MAX={N_MAX:,} t_raw={t_raw:.7f}<{T_CLAIM} mem={m_raw:.7f}<{M_CLAIM} norm={NORM_CLAIM} p_succ={p_succ_bound:.18f}>0.39199")
print(f"EXACT_MGN={_exact_mgn:.10f} T_MGN={Decimal(T_CLAIM)-t_raw:.7f} M_MGN={Decimal(M_CLAIM)-m_raw:.7f}")
print(f"OUT_PK={OUT_PK:,} ({100*OUT_PK/POOL_CAP:.4f}%) D_PEAK={d_peak:,} ({100*d_peak/POOL_CAP:.4f}%) UNSTREAMED={OUT_PK_UNSTREAMED:,} ({100*OUT_PK_UNSTREAMED/POOL_CAP:.4f}%) STR26={OUT_PK_STREAM26:,} ({100*OUT_PK_STREAM26/POOL_CAP:.4f}%) LO_PIN={OUT_PK_LO_PIN:,} ({100*OUT_PK_LO_PIN/POOL_CAP:.4f}%) EV={ar.ev}")
print(f"N_WIN={N_WIN_D} N_CH={N_CH_D} MIN_OUTER_HR={MIN_OUTER_HR} UNWRAP3_STATS={_unwrap_hits}")
print(f"UNWRAP3_OP={_op_u3.tot()} A4M_OP={_op_a4m.tot()} R1Q_M_OP={_op_rqm.tot()} DIVMOD_QR1_R={(_od_r.tot()+_oq_r.tot())/_Mm_r:.3f}<=64.000 DIVMOD_QR1_H={(_od_h.tot()+_oq_h.tot())/86:.3f}<=63.751")
print(f"MOLLER3_T1_R={(_op_rt1.tot()+8*_Mm_r)/_Mm_r:.3f}<={T1_LIN_R} T2_R={(_op_rt2.tot()+16*_Mm_r)/_Mm_r:.3f}<={T2_LIN_R} OUT_R={(_op_ro3.tot()+_op_rov.tot())/_Mm_r:.3f}<={OUT_LIN_R}")
print(f"MOLLER3_H={_h_met} T2_H_STR={_t2hs_met}<={T2_LIN_H_STREAM}")
print(f"RO_FOLD_2R={_op_rf2.tot()/_Mm_r:.3f}<={RO_FOLD_2R} TOP_R={_op_t2r.tot()/_Mm_r:.3f}<={OUT_2ROW_TOP_R} TOP_H={_t2h_met} TOP_S_R={_op_t2sr.tot()/_Mm_r:.3f}<={OUT_2ROW_TOP_S_R} TOP_S_H={_top2hs_met}")
print(f"RO_FOLD_4R=({_op_rf4.tot()/_Mm_r:.3f},{_op_rf4h.tot()/_Mh_lin:.3f})<={RO_FOLD_4R} RO_FOLD_4R_S=({_op_rf4s.tot()/_Mm_r:.3f},{_op_rf4hs.tot()/_Mh_lin:.3f})<={RO_FOLD_4R_S}")
print(f"OUT_4R_R={_op_o4r.tot()/_Mm_r:.3f}<={OUT_LIN_4R_R} OUT_4R_H={_o4h_met} OUT_4R_S_R={_op_o4sr.tot()/_Mm_r:.3f}<={OUT_LIN_4R_S_R} OUT_4R_S_H={_o4hs_met}")
print(f"RADER257_R=({_r257_f2.tot()},{_r257_i2.tot()})<={RADER257_VEC} DFT3=16 CODE_REGS=({_code_regs_est:,},{_code_regs_inlined:,})/{CODE_REGS:,} FERMAT_P2_B={32*_fermat_inv_w:,}")
print(f"B7_WC={_b7_wc} QHAT_MET={_qhat_met} TBL_BYTES={TBL_BYTES_ITEMIZED:,} SUB_PK_M1R2={SUB_PK_M1R2:,} T1_J37_PEAK={t1_j37_peak:,} ({100*t1_j37_peak/POOL_CAP:.4f}%) SCHLUPFZAHLI=({_sw_tot},{_sw_tight},{_sw_alias},{_sw_min})")
print(f"CNT1_K7 raw={cnt1_k7_raw:.5f} mgn={cnt1_k7_mgn:.5f} CNT1_K6 raw={cnt1_k6_raw:.5f} mgn={cnt1_k6_mgn:.5f}")
print(f"BATCH_60={batch_summary[60]} BATCH_124={batch_summary[124]}")
print("ALL r=11 R16 APPENDIX A CHECKS PASSED!")
```
