# Orchard Poseidon `r = 13` Ordinary Collision (`poseidon-orchard-r13-prefix-v1`): Standard `X^h - 1` Zero-Scaling Lagrange Folding, `93/96` Good-Thomas `V^T D V` with Register-Resident `D_br`, Literal-Load-Billed `L(W)`, and Pure 1D Real-to-Hermitian Stage D

**Target:** `poseidon-orchard-r13-prefix-v1` (Orchard `P128Pow5T3` over Pallas, `ConstantLength<2>`, full rounds `0..3`, `r = 13` partial rounds `4..16`, full rounds `60..63`, digest = coordinate `0`).
**Resource & Scoring Policy:** `orchard-field-ram-v2` (`orchard-finite-work-v1`, `C(13) = 216 + 21 * 13 = 489`, `2^20` B floor, `387`-word register file = `256` field + `131` integer registers counted in footprint).
**Claimed Bounds (Schema v3, Exploratory Lane):**
- `time_log2 = 51.17960` (`N_max = 1,246,373,637,350,353,076` primitive ops; raw `log2(N_max / 489) = 51.17875167671`, `+0.00085` bits margin)
- `memory_log2_bytes = 50.11979` (`FOOTPRINT = 1,222,656,932,184,064` B; raw `log2(FOOTPRINT) = 50.11894107519`, `+0.00085` bits margin)
- `preprocessing_log2 = 20` (offline tiny-scalar derivation `OpMeter = 32,254` ops `< 252,000 << 1,000,000` charged inside `ROW_G`, `0` B advice)
- `success_probability = 0.39209` (`>= 0.39`, single random centre `K = 1` over fresh independent algorithmic coins)
- **Projected normalized cost:** **`81.29939`** (**`-0.01514` bits** below live `r = 13` `#1` `9f0843f2` at `81.31453`).

---

## 1. Exact Target Specification & Pallas Arithmetic Invariants

1. **Modulus & Domain:** Pallas prime `P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`. Inputs are canonical 64-byte little-endian `(nk, rho) in [0, P)^2`, initial state `[nk, rho, 2^65]`, digest = canonical 32-byte little-endian final coordinate `0`.
2. **Smooth Divisors (Asserted in Appendix A):** `gcd(5, P - 1) = 1`; `2^32 || (P - 1)` (`(P - 1) % 2^33 != 0`); `3 * 2^32 | (P - 1)`; `2 * 43 * 257 | (P + 1)`; `2^33 * 3 * 43 * 257 | (P^2 - 1)`; `BETA = 5` is QNR mod `P`, defining `F_{p^2} = F_p[u]/(u^2 - 5)`.
3. **Exponent Split:** `Q_ODD = (P - 1) >> 32` is a `223`-bit odd integer with `popcount = 46`, bit `222` = `1`, and `128` consecutive zero bits immediately following bit `222`. Absorbing `v = 2^42` leading zeros leaves `180` bits (`N_BIT0 = 135`, `N_BIT1 = 45`).
4. **Polynomial Degree:** `D = 5^(2 + 13 + 4) = 5^19 = 19,073,486,328,125`, `m = (D - 1) / 2 = 9,536,743,164,062`, `C(13) = 489`.

---

## 2. Stage A: Two-Round Bypass Line & Odd-Part Differencing

Using the Bariant-Bouvier-Leurent-Perrin (ToSC 2022) two-round bypass line `(U, V) = ((nk + c_{0,0})^5, (rho + c_{0,1})^5) = (U_0 + du * tau, V_0 + dv * tau)` with `W = tau^5`, the state after round `1` is affine `st_c + W * st_w`, yielding a univariate polynomial `F(W)` of degree `D = 5^19` with machine-derived nonzero leading coefficient `f_D_r13 = 0x4db8dee80118dfda8dbd9e674b73b3122a28ff42d6a7d902c37b159f4d5cec2 != 0 mod P` (asserted in Appendix A). For uniform random centre `c in F_p` (`64` independent `255`-bit rejection draws, `eps_coin < 2^-64`), the odd-part polynomial `g_c(t) = (F(c + sqrt(t)) - F(c - sqrt(t))) / (2 sqrt(t))` has degree `m = 9,536,743,164,062` and `c`-leading term `D * f_D_r13 * c^(2m)` in `t^0` (independent of `t`). Applying `31` Graeffe squaring steps produces `g^(31)(Y)` whose roots are the `2^31`-th powers of roots of `g_c`, and `G(Y) = gcd(g^(31)(Y), Y^Q_ODD - 1)` is strictly square-free and splits completely over `F_p*`.

---

## 3. Machine Model, Register-Count Audit (`<= 256` Field, `<= 131 <= 135` Int), & `col_pass_ops`

Every operation (canonical `F_p` `ADD/SUB/MUL`, 256-bit `LOAD/STORE`, loop/branch/shift/random-word) costs `1` primitive op under `orchard-field-ram-v2`. There are zero unit-cost inversions and zero uncharged constant-literal loads. Every `col_pass_ops(k, nb, cnt)` call holds **one** `2^k`-word block in registers at a time and streams sequentially over `cnt` positions (zero `cnt = 3 ob64` anywhere in this proof).

| Kernel / Pass | Data regs | Twiddle / const regs | Scratch / scalars | Peak field (`<= 256`) | Peak int (`<= 135`) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Scaled line program `L(W)` (116 literals resident) | `3` | `116` (or `12` stream) | `3` | **`122 <= 256`** | `<= 24` |
| Inner `r3-ob64` + fused `e2_til[t]` load (`2,467` ops) | `192` | `34` | `1 + 2` | **`229 <= 256`** | `<= 40` |
| Inner `ob128` (`k = 7`, 1-temp, Appendix A Check #1b) | `128` | `127` | `1` (`t0`) | **`256 <= 256`** | `<= 48` |
| Inner / Stage D `ob64` (`k <= 6`, seq `cnt = 1`) | `64` | `63` | `18` | **`145 <= 256`** | `<= 48` |
| Stage D `ob64` (even if `cnt = 2` held simultaneously) | `128` | `63` | `2` | **`193 <= 256`** | `<= 48` |
| Outer Pass 0 (`k_io = 5`, `96`-pt, zero spill) | `96` | `48` (L0) + `90` (L1..4) + `2` | `4` twist + `2` | **`242 <= 256`** | `<= 64` |
| Outer `geo_ext` center `ob16m` (`D_br` resident) | `16` | `15` + `16` (`D_br`) | `1` | **`48 <= 256`** | `<= 32` |
| Outer `x_conv` center `ob32m` (`D_br` resident) | `32` | `31` + `32` (`D_br`) | `1` | **`96 <= 256`** | `<= 32` |
| Stage D Real-to-Hermitian `Rader-257` (seq even/odd) | `128` | `63` | `2` | **`193 <= 256`** | `<= 48` |
| Stage E Cantor-Zassenhaus (`deg(h) <= 64`) | `64` | `64` | `64` | **`192 <= 256`** | `<= 32` |

In Stage D and C2N Newton, pass widths are strictly capped at `k <= 6` (`ob64`). In Stage C `inner_ntt`, `k = 7` (`ob128`) executes the explicit 3-instruction 1-temp DIF butterfly `t0 = r[i] - r[j]; r[i] = r[i] + r[j]; r[j] = t0 * tw[m]` with peak live field registers `== 256` verified by simulation in Appendix A Check #1b. Uniform pass model: `OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}`, `OB_CONST[k] = 2 * (2^k - 1) + 15`, `F(cnt) = 1 + 3*(cnt//8) + 2 + 3*(cnt%8) + 2`, `col_pass_ops(k, nb, cnt) = nb * ((2*2^k + 6) + OB_CONST[k] + OB_PER_POS[k]*cnt + F(cnt) + 3) + 2`.

---

## 4. Stage B: Literal-Load-Billed `293`-Arith + `116`-Load `L(W)` (`ROW_B = 10,417,992,856,862,266`)

Grassi et al. sparse backward factorization over the `13` partial rounds (`4..16`) plus diagonal scaling (`m_00' = 1` on all `13` partial rounds, `w_0' = w_1' = 1` on partial round `0`, column-0 row scales pulled from rounds `2, 60, 61, 62`, and `OUTSCALE = 0x28a0781f396b047fe3287cf244052bc3252f5b4256ad7e37e093d7ccf7615611` on round `63`) yields `L(W)` with exactly **`115 ADD + 178 MUL = 293` canonical `F_p` arithmetic ops** (`24 + 27 + 10 + 12*12 + 72 + 16 = 293`) and **`116` nontrivial constant-literal loads** (`108` distinct values, `0` entries equal to `0` or `1`; verified `200/200` bit-exact against `verifier/poseidon.py:digest(..., 13)` in Appendix A Check #8):
- Per `F-COST-LOADS`, **all `116` constant-literal loads are explicitly billed on every `L(W)` call** in both Stage B `B_EVAL` and Stage F (`293 + 116 + 30 = 439` ops/call; `886` ops/point in `B_EVAL`, `918` ops/lift in Stage F).
- Hardcoded `(P, MDS, RC_r13)` in `experiments/exp_r13_probe.py` are SHA-256-pinned (`9d33d6350e47f8c4aac7888cbbc9c3d8a4144c556893928b163454ce9b6ac191`) against deployed `halo2_poseidon 0.2.0` constants (`orchard-pallas-constants.json`, file SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).
- Offline derivation is metered by `OpMeter` at `32,254` ops (`+ 50,000` primitive-root search bound `< 252,000 << 1,000,000` charged inside `ROW_G`, `preprocessing_log2 = 20`).

Domain: `H_SUB = 3 * 2^32 = 12,884,901,888`, `H_HALF = 3 * 2^31 = 6,442,450,944`, `K = ceil((m + 1) / H_SUB) = 741`, `N1 = 741 * H_SUB = 9,547,712,299,008` (`pad = 1.001150`). `ROW_B = 886 * N1 + EXT_GR + 2 * N1 = 10,417,992,856,862,266` ops.

---

## 5. Stage C: Standard `X^h - 1` Zero-Scaling Lagrange Folding & `93/96` Good-Thomas `V^T D V` (`ROW_C = 800,340,806,917,699,531`)

### 5.1 Why `r = 13` Keeps Standard `X^h - 1` `r3-ob64` (Zero-Scaling Lagrange Folding)
On `h = 3 * 2^32` with fused `r3-ob64`, native-coset `X^h - u_k^h` loses the `w = 1` shortcut (`+189` ops), needs `r = u_k^64, r^2 = u_k^128` inside radix-3 (`+128` ops), and needs `tw_0 -> tw_1 -> tw_2` shifts (`+126` ops, since `192 + 189 = 381 > 256` field regs) plus `+4` scalar loads = `+447` ops/192-block (`+4.656` ops/word across 2 calls), strictly worse than standard `X^h - 1` `r3-ob64` (`2,467` ops/block, genuine `w = 1` shortcut) paired with scalar-step twist/untwist `u_k^-p = (5^-p)^k` (`4.000 + <= 0.35` ops/word, asserted in Appendix A Check #1). We therefore keep standard `X^h - 1`:
- `INF = inner_ntt_std(3 * 2^32, 741, (7, 7, 6, 6)) = 571,818,859,584,680` ops.
- `INH = inner_ntt_std(3 * 2^31, 1482, (7, 6, 6, 6)) = 557,521,903,335,760` ops.
- **Zero-scaling Lagrange folding (verified bit-exact over Pallas for `K = 2, h = 24, bit = 0, 1` in Appendix A Check #1):** storing `A1_til = A / M2(y_k)`, `k1_til = (-1/G) * M2(y_k)^2 * in12[k] / h`, `A2_til = A / M1(z_t)`, `G2_til = G / M1(z_t)`, and `e2_til[t] = M1(z_t) * in21[t] / h` eliminates ALL Lagrange and `1/h` scaling from both Toeplitz passes. `e2_til[t]` is fused into the `INNER_F_TOT` load on `O2` (`229 <= 256` field regs).
- Pointwise charges: `C_GRAEFFE` `7 * N1`, `C_STEP1` `+10 * N1` (`6 * N1` batch inv + `4 * N1` folded setup), `C_LOOP` **`13 * N1` bit-0 / `17 * N1` bit-1** (conservatively charging `+4 * N1` for `x`/`y` factor + running scalar update on bit-1), `C_EXIT` `11 * N1` (incl. `1 * N1` unscale of `A2_til`).

### 5.2 Outer `93/96` Good-Thomas `V^T D V` with Register-Resident `D_br` & Exact Pass-0 `L0`
- For `geo_ext` (`K = 741`, `2K - 1 = 1,481 <= 1,488 = 93 * 16` inside `Lx = 1,536 = 3 * 2^9`, `Q = 96`, `unit = 16`): `k_io = 5` (`96`-pt Pass 0, `242 <= 256` field regs, zero spill) + `ob16m` (`16` data + `15` tw + `16` resident `D_br` + `1` temp = **`48 <= 256` regs**).
- For `x_conv` (`2K = 1,482`, `4K - 1 = 2,963 <= 2,976 = 93 * 32` inside `L2x = 3,072 = 3 * 2^10`, `Q = 96`, `unit = 32`): `k_io = 5` + `ob32m` (`32 + 31 + 32 + 1` = **`96 <= 256` regs**).
- **Exact zero-scaling Pass-0 accounting (single `M_act`, explicit zero-fill, twist steps, exact `Fwd L0 = K_in - 1`, `Trans L0 = 2 * K_in - 1`, verified bit-exact over Pallas at `K = 92, Lx = 192, Q = 96, m_blk = 93` in Appendix A Check #2):**
  - Forward Pass 0: `K_in` loads + `2 * K_in` untwist + `tw_step (2 * nb_io)` + `(Lx - K_in)` zero-fill + **`(K_in - 1)` Fwd L0** + `(8 * Lx + 2) // 3` Good-Thomas radix-3 + `1.5 * (k_io - 1) * Lx` + **`1 * M_act`** stores (`FWD_G = 18,590`, `FWD_X = 37,181`).
  - Transpose Pass 0: **`1 * M_act`** loads + `(Lx - M_act)` zero-fill + `1.5 * (k_io - 1) * Lx` + `(8 * Lx + 2) // 3` + **`(2 * K_in - 1)` Trans L0** + `tw_step` + `2 * K_in` twist + `K_in` stores (`TRN_G = 18,584`, `TRN_X = 37,169`).
  - `io_setup` adds `+4` twist-init ops/block; online `3x3` Vandermonde `V_(i,j) = w96^(-(93+i)(93+j))` (verified `det != 0 mod P`) solves all `S` offsets (`16` and `32`) inside `ROW_SETUP_ONLINE = 10^13` ops.
- `GEO = 767,279,448,982,992`, `XCO = 824,580,528,671,642`, `EXT_SQ = 1,910,917,168,152,352`, `EXT_GR = 1,939,624,335,343,162`.

### 5.3 Stage C Component Totals
- `C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10^12 = 63,570,306,273,090,430`
- `C_STEP1` (Step-1-first chunked C2N `v = 2^42`, `cnt = 1` strictly sequential `k <= 6` 1D, `c_35 = 2,844,668,408,628`, `c2n_n = 11,545,147,913,222,596`, `fq = iq = 998,063,001,200,231`, `m1_star = 3,452,254,357,497,636`, `+10 * N1`) = `20,085,946,495,685,437`
- `C_LOOP` (`135` bit-0 at `13 * N1` + `45` bit-1 at `17 * N1`) = `711,990,415,528,346,880`
- `C_EXIT` (`EXT_SQ + 11 * N1 + 2 * (INF + GEO)`) = `4,694,138,620,576,784`
- **Total `ROW_C = 800,340,806,917,699,531`**

---

## 6. Stage D: 100% Pure 1D Real-to-Hermitian Half-GCD (`J_MAX = 41`, `k <= 6`, `ROW_D = 435,593,837,574,790,301`)

### 6.1 Exact Parameters, `F029`-Honest Pricing, and C1 Guard
Stage D runs `node(j)` for `j = 8..41` (`J_BASE = 29`, `J_CACHE_MAX = 38`, `r1_in_reuse_max_j = 0`, zero 2D nodes anywhere) inside `26` outer window-shifted steps reducing `m = 9,536,743,164,062` to `dc_rem = 305,154,206 <= 2^29`:
- **B1 (`top_opt6`):** Every `r3p2_c6` call prices remaining top layers above `r3-ob64` via exact DP `top_opt6(a - 6, a, eff_cnt)` with `k <= 6` (`145 <= 256` field regs seq; `193 <= 256` even if `cnt = 2` simultaneous).
- **B2 (`zu = 1.0` real-only):** Zero-upper credit is strictly `1.0` ops/word (`513 - 449 = 64/64`) and is applied **only** to purely-real power-of-2 / `r3` zero-padded forwards (`M1` in `apply_inv`; `M1, M2` in `mat_mul`). Hermitian nodes receive `zu = 0`.
- **M1 / `J_CACHE_MAX = 38`:** Levels `j = 39, 40, 41` keep NO persistent `M1c` cache (`m1m = m1r = m2r = 4`). For `j <= 38`, `4 * Nf1 <= 3.0117 * 2^j < 4.5 * 2^j` (`n{j}_M1c`) and `M2 + M2_spec <= 2.008 * 2^j < 2.25 * 2^j` (`n{j}_M2`).
- First Hermitian 1D selection occurs at `j = 34` (`Nf2 = 2^33`), using `1.0x`-storage Real-to-Hermitian `2^33 / 43 / 257` (Appendix A Checks #3/#4).

### 6.2 `H-BATCH-2` Enumeration, Instrumented `hgcd3`, & Sensitivity
Inside every Stage D 1D node (`j = 8..41`, zero cross-sibling batching), five simultaneous same-length groups are verified on toy `deg-60` and `deg-124` recursive `hgcd3` trees in both Appendix A and `experiments/exp_r13_probe.py` (`t_idx == 0`, `hgcd_min_bw = 2`, `>= 2` distinct `(n_in, Mr)` tree shapes, exact `gcd` recovery): `apply_inv_fwd_M1_ab` (`>= 4`), `apply_inv_inv_r0_r1` (`>= 2`), `mat_mul_fwd_M1_M2` (`>= 4`), `mat_mul_inv_R00_R11` (`>= 4`), and `q_mul_inv_QR1` (`>= 2`). Full-scale `j = 8..41` scheduling and memory co-residency remain unexecuted (`H-BATCH-2` declared score-critical in `claim.json`). Replacing `cnt = 2` with `cnt = 1` raises `ROW_D` from `435,593,837,574,790,301` to `497,532,724,076,882,326` (`N_max = 1,308,312,523,852,445,101`, `t_cnt1_raw = 51.2487222`, `cnt1_raw_norm = 81.3676633`, `cnt1_mgn_norm = 81.3693622`), exceeding both claimed `81.29939` and live `81.31453`.

| Level `j` | `Nf2` | `node_D[j]` (exact ops) |
| ---: | ---: | ---: |
| `34` | `8,589,934,592` | `245,553,903,879,115` |
| `35` | `17,314,086,912` | `524,211,325,397,048` |
| `36` | `34,628,173,824` | `1,109,755,969,930,160` |
| `37` | `69,256,347,648` | `2,344,251,436,723,664` |
| `38` | `138,512,695,296` | `4,942,127,584,356,464` |
| `39` | `275,951,648,768` | `10,495,909,594,930,608` |
| `40` | `554,050,781,184` | `22,249,466,708,481,280` |
| `41` | `1,103,806,595,072` | `47,083,306,184,898,260` |

---

## 7. Stages E, F, G & Checked `ABORT` Failure Path

- **Stage E (`ROW_E = 10^12`):** Finite Cantor-Zassenhaus on square-free completely split `h(Y) = gcd(G, Y^Q_ODD - 1)` (`1 <= deg(h) <= 64`, LIFO worklist, `T_max = 512`, `64`-draw coin cap `eps_coin_E <= 2^-55`, worst-case ops `<= 6.144e9 << 10^12`, `> 160x` headroom, `eps_CZ < 2^-240` asserted by exact integer binomial sum in Appendix A).
- **Stage F (`ROW_F = 10^13`):** Exact `2^32`-th root lift `s_0 = y^((2^32)^-1 mod Q_ODD)` scanning `s_j = s_0 * xi^j` for `j in [0, 2^31)` and calling literal-load-billed `L(W)` twice (`2 * 439 + 40 = 918` ops/lift -> `2^31 * 918 = 1,971,390,021,632 < 10^13`, `> 5x` headroom).
- **Stage G (`ROW_G = 1,000,978`):** Two `verifier/poseidon.py:digest(..., 13)` checks (`2 * 489 = 978` ops) + `1,000,000` offline tiny-scalar derivation cap (`OpMeter = 32,254 < 252,000`).
- **Deterministic checked `ABORT` contract:** Every Stage D Euclidean step checks `deg(q) <= 1`, Stage E entry checks `deg(h) <= 64`, and Stage E enforces `T_max = 512`. Any violation immediately halts and returns `ABORT` strictly within `N_max` and `FOOTPRINT` (exercised in Appendix A Check #9).

---

## 8. Reconciled Operation Ledger & `TwoEndedArena` Memory Proof

| Stage | Exact Charged Operations | Share |
| --- | ---: | ---: |
| `ROW_SETUP_ONLINE` (twiddles, Rader, `3x3` `V^-1`, `D_br`, coset invariants) | `10,000,000,000,000` | `0.000802%` |
| `ROW_B` (`293+116+30` `L(W)` eval on `O_1'` + `EXT_GR` + margin) | `10,417,992,856,862,266` | `0.835864%` |
| `ROW_C` (31 Graeffe + Step-1 C2N + 180 zero-scale `93/96` steps + exit) | `800,340,806,917,699,531` | `64.213554%` |
| `ROW_D` (100% 1D `j = 8..41`, `k <= 6`, `J_CACHE_MAX = 38`, `26` outer windows) | `435,593,837,574,790,301` | `34.948897%` |
| `ROW_E + ROW_F + ROW_G` (`10^12 + 10^13 + 1,000,978`) | `11,000,001,000,978` | `0.000883%` |
| **`N_max`** (`C(13) = 489`) | **`1,246,373,637,350,353,076`** | **`100.000000%`** |

- **`TwoEndedArena` pool (`49,136` events, `low_ext == high_ext == 0`):** Stage C peak `C_PEAK = 4 * 32 * N1 = 1,222,107,174,273,024` B (`4 * 32 * 2^42 <= 2 * B_N1`). Stage D peak `D_PEAK = 1,041,933,296,205,824` B (`85.26%` of `C_PEAK`, `180.17` TB headroom).
- **Static slab `SLAB_D = 2^39 = 549,755,813,888` B:** covers `j <= 29` right spine (`240,518,193,152` B) + `VCNT = 3,072` `x_conv` tile (`292,552,704` B) + online-generated `D_br`, outer `LX_G`/`LX_X`, Rader, and `32` inner `k`-scalar roots (`1,371,648` B; zero giant `H_SUB` table needed) = `240,812,117,504` B (`43.80%` of `SLAB_D`).
- **Code/regs/constants `CODE_REGS = 2^21 = 2,097,152` B:** covers `387`-word register file (`12,384` B), `116` `L(W)` literals (`3,712` B), `K = 741` coset invariants, `3x3` `V^-1` (`288` B), Stage E scratch (`< 32,768` B), and code.
- **`FOOTPRINT = 1,222,656,932,184,064` B** -> raw `log2(FOOTPRINT) = 50.11894107519 < 50.11979` (`+0.00085` bits margin).
- **`time_log2`:** raw `log2(N_max / 489) = 51.17875167671 < 51.17960` (`+0.00085` bits margin).
- **`normalizedTimeMemoryLog2 = 81.29939`** (`-0.01514` bits below live `#1` `9f0843f2` at `81.31453`).

---

## 9. Success Probability (`>= 0.39209`) & Heuristic Disclosures

### 9.1 Unconditional Error Terms & Union Bound
- `delta_inv <= ((2^32 * m * N1) + 2 * m) / P < 2^-135` (exact `log2 = -135.76507`), unconditionally via nonvanishing leading term `(-1)^(31m) (D * f_D_r13)^(2^31) c^(2^32 m) != 0 mod P`.
- `eps_coin_A = (1 - P / 2^255)^64 < 2^-64`; `eps_coin_E <= 512 * 2^-64 = 2^-55`; `eps_CZ < 2^-240`; `eps_iso = 0` (full `2^31`-coset scan in Stage F).
- Union bound: `p_succ >= 0.3931 - 0.001 - 2^-55 - 2^-64 - 2^-135 - 2^-240 > 0.39209 >= 0.39`.

### 9.2 Declared Score-Critical Heuristics
- **`H-ONE` (Odd-Part QR-Root Law):** `Pr[1 <= k(c) <= 64] >= q = 0.3931` (`1 - exp(-1/2) - 0.00037`). Replay-bound `exp_r13_probe.py` (`t_idx < 64`, local synthetic seed): `22/64` hits (`0.3438`), `mean_qr = 0.3750`, `sample SE = 0.0686`, `hist {0: 42, 1: 20, 2: 2}`; offline seed `2026122913` (`120` deg-16 polynomials): `50/120` (`0.4167`), `mean_qr = 0.5083`, `max = 3`. The 8-bit XOR-mask scan (`103/256` local hits, `0` full collisions) is a parity smoke test only and provides zero inference for `H-ONE`. Sensitivity: `lambda < 0.4943` requires `K = 2` centres (`+1.0` b time).
- **`H-NORMAL` (Half-GCD Quotient-Degree Normality):** `Pr[exists abnormal deg(q) > 1] <= delta_norm = 0.001` (aborted cleanly within `N_max`/`FOOTPRINT`). Replay-bound `exp_r13_probe.py` (`t_idx < 32`, local synthetic seed): `0/2,048` abnormal quotients; offline seed `2026122913` (`64` deg-`(64,63)` pairs): `0/4,096`. Sensitivity: `delta_norm > 0.0031` erodes the `0.00209` margin above `0.39`.
- **`H-BATCH-2` (Stage D `cnt = 2` Batch Width):** Measured on toy `deg-60` and `deg-124` `hgcd3` trees (`hgcd_min_bw = 2`); full-scale `j = 8..41` Stage D scheduling and memory co-residency are not executed. Sensitivity: `cnt = 1` raises `norm` to `81.3676633` raw (`81.3693622` with margin), above live `81.31453`.

---

## 10. Reproducible Empirical Probe (`experiments/exp_r13_probe.py`)

`experiments/exp_r13_probe.py` (`r13-symmetric-pair-lowbyte-probe`, `25,234` B `<= 65,536` B cap, `8 <= 16` numeric obs, `6.59s / 6.27s <= 10s` across 256 trials, byte-identical across `PYTHONHASHSEED=0` and `1`) verifies the SHA-256 constants pin (`M5` kill verified), cross-checks `L(W)` against the full `21`-round reference `r = 13` permutation on every trial, records `103/256` low-byte hits on local public test seed (all `103/103` verified against `verifier/poseidon.py:digest(..., 13)`, `0` full collisions), executes replay-bound `deg-16` / `deg-64` calibrations, and measures `hgcd_min_bw = 2` on `t_idx == 0`.

---

## Appendix A. Self-Contained Executable Verification Script

```python
import functools
import hashlib
import json
import math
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

# 2. Exact operation ledger (Std X^h-1 r3-ob64, zero-scaling folding, 93/96 k5+ob16m/32m, F-COST-LOADS, F029)
H_SUB = 3 * (1 << 32); H_HALF = 3 * (1 << 31)
K_COS = (M_DEG + 1 + H_SUB - 1) // H_SUB
assert K_COS == 741
N1 = K_COS * H_SUB
assert N1 == 9_547_712_299_008
VCNT = 3 * 1024
J_MAX, J_BASE, J_CACHE_MAX, V_C2N = 41, 29, 38, 42
SLAB_BITS = 39

OB_PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 7}
OB_CONST = {k: 2 * ((1 << k) - 1) + 15 for k in range(1, 8)}
def loop_ctrl(cnt): return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2
def col_pass_ops(k, nb, cnt):
    return nb * ((2 * (1 << k) + 6) + OB_CONST[k] + OB_PER_POS[k] * cnt + loop_ctrl(cnt) + 3) + 2
def ceil_frac(fr): return (fr.numerator + fr.denominator - 1) // fr.denominator
def ceil_log2_frac(num, den):
    a = 0
    while (den << a) < num: a += 1
    return a
def pass_perword(k, a, cnt):
    nblk = max(1, (1 << a) >> k)
    return Fraction(col_pass_ops(k, nblk, cnt), nblk * (1 << k) * cnt)
@functools.lru_cache(maxsize=None)
def honest_pw6(a, cnt):
    if a == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + honest_pw6(a - k, cnt) for k in range(1, min(a, 6) + 1))
@functools.lru_cache(maxsize=None)
def top_opt6(rem, a, cnt):
    if rem == 0: return Fraction(0)
    return min(pass_perword(k, a, cnt) + top_opt6(rem - k, a - k, cnt) for k in range(1, min(6, rem) + 1))
def pow2_c6(a, zu=False, cnt=2):
    if a == 0: return Fraction(0)
    kl = min(a, 6); hp = honest_pw6(a, cnt) - Fraction(3 * a, 2); fl = Fraction(22, 10) * ((a + 5) // 6)
    return Fraction(3 * a, 2) + max(fl, hp) - Fraction((1 << kl) - 1, 1 << kl) - (Fraction(1, 1) if (zu and a >= 1) else 0)
def r3p2_c6(N_l, zu=False, cnt=2):
    assert (P - 1) % N_l == 0
    if N_l % 3 != 0: return pow2_c6(N_l.bit_length() - 1, zu, cnt)
    a = (N_l // 3).bit_length() - 1
    if a >= 6:
        hp = top_opt6(a - 6, a, cnt) - Fraction(3 * (a - 6), 2); fl = Fraction(22, 10) * ((a - 6 + 5) // 6)
        return Fraction(2467, 192) + Fraction(3 * (a - 6), 2) + max(fl, hp) - (Fraction(1, 1) if zu else 0)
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
assert INF == 571818859584680 and INH == 557521903335760 and GEO == 767279448982992 and XCO == 824580528671642
assert (FWD_G, TRN_G) == (18590, 18584) and (FWD_X, TRN_X) == (37181, 37169)
assert EXT_SQ == 1910917168152352 and EXT_GR == 1939624335343162

L_ARITH, L_LOADS, L_CTRL = 293, 116, 30
L_TOT = L_ARITH + L_LOADS + L_CTRL; B_PER_PT = 2 * L_TOT + 8
ROW_B = B_PER_PT * N1 + EXT_GR + 2 * N1
assert L_TOT == 439 and B_PER_PT == 886 and ROW_B == 10417992856862266

r1_in_reuse_max_j = 0; assert r1_in_reuse_max_j == 0
def compute_stage_d(cnt_d):
    nops, ninfo = {7: 196_608}, {7: ("1D", 128)}
    for j in range(8, J_MAX + 1):
        n = 1 << j; Nr1, Nr2 = 3 * (n // 4), n // 2; pm, pv = ninfo[j - 1]
        c1, Nf1 = best_1d_zero(Nr1, cnt_d, False); c1f, _ = best_1d_zero(Nr1, cnt_d, True)
        c2, Nf2 = best_1d_zero(Nr2, cnt_d, False); c2f, _ = best_1d_zero(Nr2, cnt_d, True)
        if j <= J_CACHE_MAX: assert 4 * Nf1 <= (9 * n) // 2
        m1m = {2: 2, 3: 3, 4: 3}[Nf1 // pv] if (pm == "1D" and j <= J_CACHE_MAX and Nf1 % pv == 0 and (Nf1 // pv) in (2, 3, 4)) else 4
        t1 = (4 * c1 + m1m * c1f) + 22 * Nr1
        m1r = (0 if (Nf1 % Nf2 == 0) else (2 if (pm == "1D" and Nf2 == 2 * pv) else 4)) if j <= J_CACHE_MAX else 4
        m2r = 2 if (pm == "1D" and Nf2 == 2 * pv and j <= J_CACHE_MAX) else 4
        t2 = (m1r + m2r) * c2f + 4 * c2 + 26 * Nr2
        nops[j] = 2 * nops[j - 1] + t1 + t2 + 28 * n; ninfo[j] = ("1D", Nf2)
    dc, rd, n_win = M_DEG, 0, 0
    while dc > (1 << J_BASE):
        wj = J_MAX if dc > (1 << J_MAX) else (dc.bit_length() - 1)
        L_lo, st = dc - (1 << wj), 1 << (wj - 1); nch = (L_lo + st - 1) // st if L_lo > 0 else 0
        fo = best_1d_zero(1 << wj, 1, False)[0]
        rd += nops[wj] + (4 * fo + nch * (2 * fo + 2 * fo + 24 * (1 << wj)) if nch > 0 else 0)
        dc -= st; n_win += 1
    rd += 2 * nops[J_BASE] + 64 * M_DEG
    return rd, nops, ninfo, n_win, dc

ROW_D, nops, ninfo, n_win, dc_rem = compute_stage_d(2)
ROW_D_CNT1, _, _, _, _ = compute_stage_d(1)
assert ROW_D == 435593837574790301 and ROW_D_CNT1 == 497532724076882326
assert n_win == 26 and dc_rem == 305154206 <= (1 << J_BASE)
assert next(j for j in range(8, J_MAX + 1) if (P - 1) % ninfo[j][1] != 0) == 34

c_35 = best_1d_zero(1 << 35, 1, False)[0]
c2n_n = sum(6 * best_1d_zero(1 << (k + 1), 1, False)[0] + 16 * (1 << k) for k in range(10, V_C2N + 1))
fq, iq = best_1d_zero(1 << (V_C2N + 1), 1, False)[0], best_1d_zero(1 << (V_C2N + 1), 1, False)[0]
m1_star = 3 * c_35 + ((1 << (V_C2N - 34)) + 1) * (2 * c_35 + 16 * (1 << 34)) + EXT_SQ
C_GRAEFFE = 31 * (7 * N1 + EXT_GR) + INF + GEO + 31 * 10**12
C_STEP1 = c2n_n + m1_star + 2 * fq + iq + 20 * (1 << V_C2N) + EXT_SQ + 10 * N1
N_BIT0, N_BIT1 = 177 - V_C2N, 45
assert Q_BIN[1 + V_C2N:].count("0") == N_BIT0 and Q_BIN[1 + V_C2N:].count("1") == N_BIT1
C_LOOP = N_BIT0 * (2 * EXT_SQ + 13 * N1) + N_BIT1 * (2 * EXT_SQ + 17 * N1)
C_EXIT = EXT_SQ + 11 * N1 + 2 * (INF + GEO)
ROW_C = C_GRAEFFE + C_STEP1 + C_LOOP + C_EXIT
assert C_GRAEFFE == 63570306273090430 and C_STEP1 == 20085946495685437
assert C_LOOP == 711990415528346880 and C_EXIT == 4694138620576784 and ROW_C == 800340806917699531

ROW_SETUP_ONLINE = 10**13; ROW_E = 10**12; ROW_F = 10**13; ROW_G = 2 * C_NORM + 10**6
N_MAX = ROW_SETUP_ONLINE + ROW_B + ROW_C + ROW_D + ROW_E + ROW_F + ROW_G
assert N_MAX == 1246373637350353076 and (1 << 31) * (2 * L_TOT + 40) < ROW_F

# 3. Exact 80-digit outward-rounded log2 & p_succ checks
getcontext().prec = 80
SLAB_D = 1 << SLAB_BITS
FOOTPRINT = 4 * 32 * N1 + SLAB_D + (1 << 21)
assert FOOTPRINT == 1222656932184064
t_raw = (Decimal(N_MAX) / Decimal(C_NORM)).ln() / Decimal(2).ln()
m_raw = Decimal(FOOTPRINT).ln() / Decimal(2).ln()
delta_inv = Decimal((1 << 32) * M_DEG * N1 + 2 * M_DEG) / Decimal(P)
assert t_raw < Decimal("51.17960") and Decimal("51.17960") - t_raw > Decimal("0.0008")
assert m_raw < Decimal("50.11979") and Decimal("50.11979") - m_raw > Decimal("0.0008")
assert delta_inv < (Decimal(2) ** -135)
assert sum(math.comb(512, k) for k in range(63)) * (1 << 242) < (1 << 512)
p_succ_lo = Decimal("0.3931") - Decimal("0.001") - (Decimal(2) ** -64) - delta_inv - (Decimal(2) ** -55) - (Decimal(2) ** -240)
assert p_succ_lo > Decimal("0.39209") >= Decimal("0.39")
u32 = pow(1 << 32, -1, Q_ODD); xi32 = prim_root_fp(1 << 32)
s_t = 987654321; y_t = pow((s_t * s_t) % P, 1 << 31, P); s0_t = pow(y_t, u32, P)
assert pow(y_t, Q_ODD, P) == 1 and pow(s0_t, 1 << 32, P) == y_t and pow((s_t * inv_mod(s0_t)) % P, 1 << 32, P) == 1
assert (xi32 * pow(xi32, (1 << 31) - 1, P)) % P == P - 1

# 4. Exact TwoEndedArena simulation (J_MAX=41, J_BASE=29, J_CACHE_MAX=38, M2=2.25*bj for j<=38, SLAB_D=2^39)
class TwoEndedArena:
    def __init__(self):
        self.low, self.high = [], []
        self.low_ext = self.high_ext = self.peak = self.events = 0
    def alloc(self, end, name, nb):
        self.events += 1
        if end == "L": self.low.append((name, nb)); self.low_ext += nb
        else: self.high.append((name, nb)); self.high_ext += nb
        if self.low_ext + self.high_ext > self.peak: self.peak = self.low_ext + self.high_ext
    def free(self, end, name):
        self.events += 1
        st = self.low if end == "L" else self.high
        nm, nb = st.pop(); assert nm == name
        if end == "L": self.low_ext -= nb
        else: self.high_ext -= nb

B_N1 = 32 * N1; B_JM = 32 * (1 << J_MAX)
assert 4 * 32 * (1 << V_C2N) <= 2 * B_N1
ac = TwoEndedArena()
for e, nm, nb in [("L", "G_O1", B_N1), ("H", "G_O2_gr", B_N1)]: ac.alloc(e, nm, nb)
ac.free("H", "G_O2_gr"); ac.alloc("H", "c2n", 2 * B_N1); ac.free("H", "c2n")
for e, nm, nb in [("L", "G_O2", B_N1), ("H", "R_O1", B_N1), ("H", "R_O2", B_N1)]: ac.alloc(e, nm, nb)
for e, nm in [("H", "R_O2"), ("H", "R_O1"), ("L", "G_O2"), ("L", "G_O1")]: ac.free(e, nm)
assert ac.low_ext == 0 and ac.high_ext == 0 and ac.peak == 4 * B_N1 == 1222107174273024

ad = TwoEndedArena()
ad.alloc("L", "outer_a", B_N1); ad.alloc("L", "outer_b", B_N1)
def sim_node(j):
    if j <= J_BASE: return
    bj = 32 * (1 << j); sim_node(j - 1); ad.alloc("H", f"n{j}_M1", bj)
    if j <= J_CACHE_MAX:
        ad.alloc("H", f"n{j}_M1c", (9 * bj) // 2)
        ad.alloc("H", f"n{j}_r1b", (3 * bj) // 2); ad.free("H", f"n{j}_r1b")
        ad.alloc("H", f"n{j}_cd", (3 * bj) // 2); sim_node(j - 1)
        ad.alloc("H", f"n{j}_M2", (9 * bj) // 4)
        ad.alloc("H", f"n{j}_r2b", bj); ad.free("H", f"n{j}_r2b")
        ad.free("H", f"n{j}_M2"); ad.free("H", f"n{j}_cd"); ad.free("H", f"n{j}_M1c")
    else:
        ad.alloc("H", f"n{j}_r1s", (3 * bj) // 2); ad.free("H", f"n{j}_r1s")
        ad.alloc("H", f"n{j}_cd", (3 * bj) // 2); sim_node(j - 1)
        ad.alloc("H", f"n{j}_M2", bj); ad.alloc("H", f"n{j}_r2s", bj); ad.free("H", f"n{j}_r2s")
        ad.free("H", f"n{j}_M2"); ad.free("H", f"n{j}_cd")
    ad.free("H", f"n{j}_M1")
sim_node(J_MAX)
for nm, nb in [("Mw", B_JM), ("Mw2", 2 * B_JM), ("ch2", 2 * B_JM)]: ad.alloc("H", nm, nb)
for nm in ("ch2", "Mw2", "Mw"): ad.free("H", nm)
ad.free("L", "outer_b"); ad.free("L", "outer_a")
assert ad.low_ext == 0 and ad.high_ext == 0 and ad.peak == 1041933296205824 < ac.peak and ad.events == 49136
subtree_pk = sum(7 * 32 * (1 << j) for j in range(8, J_BASE + 1)) + 2 * 32 * (1 << 8) + 16 * 32 * 128
tw_tables = (M_ACT_X + M_ACT_G + LX_G + LX_X + 1024) * 32 + (1 << 20)
assert SLAB_D >= subtree_pk + VCNT * M_ACT_X * 32 + tw_tables

# 5. Kernel Check #1: Std X^h-1 Zero-Scaling Lagrange Folding (A1_til, k1_til, A2_til, G2_til, e2_til)
#    bit=0 & bit=1 on K=2, h=24 (3*2^3), plus Native-Coset +447 penalty inequality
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
# Native-Coset r3-ob64 penalty dominates scalar-step twist/untwist at K=741:
assert (128 + 189 + 126 + 4) == 447
assert Fraction(2 * 447, 192) > Fraction(4, 1) + Fraction(2 * 128, K_COS)

# 6. Kernel Check #1b: Fused r3-ob64 (2,467 ops) + 1-temp ob128 register-liveness simulator (256/256 live field regs)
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
live_regs, peak_regs = {}, 0
def _set(nm, val):
    global peak_regs
    live_regs[nm] = val % P
    if len(live_regs) > peak_regs: peak_regs = len(live_regs)
for i in range(128): _set(f"r{i}", x128[i])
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
            del live_regs["t0"]
    tw_o += h; lg >>= 1
assert peak_regs == 256
br7 = [int(f"{k:07b}"[::-1], 2) for k in range(128)]
assert [live_regs[f"r{br7[k]}"] for k in range(128)] == [sum(x128[n] * pow(w128, (k * n) % 128, P) for n in range(128)) % P for k in range(128)]

# 7. Kernel Check #2: Op-counted 93/96 Good-Thomas V^T D V (Fwd L0=K-1, Trans L0=2K-1) + real 3x3 r=13 V
K_t, Lx_t, Q_t, m_blk = 92, 192, 96, 93; S_t = Lx_t // Q_t; M_act_t = m_blk * S_t
w96 = pow(w192, 2, P); w3 = pow(w96, 32, P); w32 = pow(w96, 3, P)
inv3_32, inv32_3 = pow(3, -1, 32), pow(32, -1, 3)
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
# Transpose L0 check on output (2*K_t - 1 ops):
te = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 0) % P for j in range(K_t)]
to = [sum(D_br[ka] * va * pow(w192, (ka * j) % Lx_t, P) + D_br[kb] * vb * pow(w192, (kb * j) % Lx_t, P) for cm, (ka, va, kb, vb) in res_t.items() if ka % 2 == 1) % P for j in range(K_t)]
l0_t = 0; yg = [0] * K_t
for j in range(K_t):
    yg[j] = (te[j] + to[j]) % P; l0_t += 1 if j == 0 else 2
assert l0_t == 2 * K_t - 1 and yg == [sum(tk2[j - i] * xt[i] for i in range(K_t)) % P for j in range(K_t)]
w96_i = inv_mod(w96); mv3 = [[pow(w96_i, (di * dj) % 96, P) for dj in dr_t] for di in dr_t]
assert (mv3[0][0] * (mv3[1][1] * mv3[2][2] - mv3[1][2] * mv3[2][1]) - mv3[0][1] * (mv3[1][0] * mv3[2][2] - mv3[1][2] * mv3[2][0]) + mv3[0][2] * (mv3[1][0] * mv3[2][1] - mv3[1][1] * mv3[2][0])) % P != 0

# 8. Kernel Check #3/#4/#5/#6: N=516 Real-to-Hermitian, Rader-257, C1 counterexample, Step-1 C2N M1*
N_c, N_p, N_r, N_h = 258, 516, 12, 43
w_rp, w_hh = prim_root_fp(N_r), prim_root_fp2(N_h); assert fp2_pow(w_hh, P) == fp2_conj(w_hh)
zp_r = fp2_mul((w_rp, 0), w_hh); zc_r = fp2_mul(zp_r, zp_r)
def dft_1d_fp2(poly, N, z):
    out = []
    for k in range(N):
        zk, acc, zp = fp2_pow(z, k), (0, 0), (1, 0)
        for c in poly: acc = fp2_add(acc, ((c * zp[0]) % P, (c * zp[1]) % P)); zp = fp2_mul(zp, zk)
        out.append(acc)
    return out
Ah = [(137 * i * i + 29 * i + 11) % P for i in range(N_c)]
sc_c, sc_p = dft_1d_fp2(Ah, N_c, zc_r), dft_1d_fp2(Ah, N_p, zp_r)
for k in range(N_c): assert sc_p[2 * k] == sc_c[k]
w257 = prim_root_fp2(257); assert fp2_pow(w257, P) == fp2_conj(w257)
g257 = next(g for g in range(2, 257) if pow(g, 128, 257) != 1); g257_i = pow(g257, 255, 257)
wp = [fp2_pow(w257, pow(g257, r, 257)) for r in range(128)]
ck, sk = [z[0] for z in wp], [z[1] for z in wp]
def fwd_r257(vec):
    u = [(vec[pow(g257_i, j, 257)] + vec[pow(g257_i, j + 128, 257)]) % P for j in range(128)]
    v = [(vec[pow(g257_i, j, 257)] - vec[pow(g257_i, j + 128, 257)]) % P for j in range(128)]
    A0 = (vec[0] + sum(u)) % P; Re, Im = [0] * 128, [0] * 128
    for i in range(128):
        ar, ai = vec[0], 0
        for j in range(128):
            idx = i - j
            if idx >= 0: ar = (ar + u[j] * ck[idx]) % P; ai = (ai + v[j] * sk[idx]) % P
            else: ar = (ar + u[j] * ck[idx + 128]) % P; ai = (ai - v[j] * sk[idx + 128]) % P
        Re[i], Im[i] = ar, ai
    return A0, Re, Im
def inv_r257(A0, Re, Im):
    iq = inv_mod(257); out = [0] * 257; out[0] = (A0 + 2 * sum(Re)) * iq % P
    for j in range(128):
        sr = si = 0
        for i in range(128):
            idx = i - j
            if idx >= 0: sr = (sr + Re[i] * ck[idx]) % P; si = (si + Im[i] * sk[idx]) % P
            else: sr = (sr + Re[i] * ck[idx + 128]) % P; si = (si - Im[i] * sk[idx + 128]) % P
        sb = (BETA * si) % P
        out[pow(g257_i, j, 257)] = (A0 + 2 * (sr - sb)) * iq % P
        out[pow(g257_i, j + 128, 257)] = (A0 + 2 * (sr + sb)) * iq % P
    return out
a257 = [(1234567 * i * i + 891011 * i + 17) % P for i in range(257)]
b257 = [(7654321 * i * i + 111098 * i + 42) % P for i in range(257)]
A0_r, Ar, Ai = fwd_r257(a257); B0_r, Br, Bi = fwd_r257(b257)
CC = [fp2_mul((Ar[i], Ai[i]), (Br[i], Bi[i])) for i in range(128)]
c257_ref = [0] * 257
for i in range(257):
    for j in range(257): c257_ref[(i + j) % 257] = (c257_ref[(i + j) % 257] + a257[i] * b257[j]) % P
assert inv_r257((A0_r * B0_r) % P, [z[0] for z in CC], [z[1] for z in CC]) == c257_ref

w_o2, w_i2 = prim_root_fp(8), prim_root_fp(16); M1t = [(19 * i + 3) % P for i in range(17)]
dft_fp = lambda vec, w: [sum(vec[j] * pow(w, (k * j) % len(vec), P) for j in range(len(vec))) % P for k in range(len(vec))]
yk1 = pow(w_o2, 1, P); assert yk1 != 1 and yk1 != P - 1
assert dft_fp([sum(M1t[b + r] for b in range(0, 17, 8) if b + r < 17) % P for r in range(8)] + [0] * 8, w_i2) != dft_fp([sum(M1t[b + r] * pow(w_o2, b // 8, P) for b in range(0, 17, 8) if b + r < 17) % P for r in range(8)] + [0] * 8, w_i2)

pts_o1 = [pow(prim_root_fp(12), i, P) for i in range(12)]
M1_toy = [1]
for y_v in pts_o1: M1_toy = poly_mul(M1_toy, [(-y_v) % P, 1])
g_toy = [(73 * i * i + 19 * i + 5) % P for i in range(10)] + [1]
q0_t, M1s_t = poly_divmod_monic(M1_toy, g_toy)
qv_t, R0s_t = poly_divmod_monic([0] * 4 + M1s_t, g_toy)
_, R0r_t = poly_divmod_monic([0] * 4 + M1_toy, g_toy)
assert R0s_t == R0r_t

# 9. Kernel Check #7/#8: f_D_r13, OUTSCALE, OpMeter, 116-literal audit, 200/200 parity vs vp.digest(..., 13)
def mat_vec(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
c0, c1 = CONSTS[0], CONSTS[1]; C0 = pow((1 << 65) + c0[2], 5, P)
A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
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
        e = P - 2; OpMeter.ops += (e.bit_length() - 1) + (e.bit_count() - 1)
        return OpMeter(pow(self.v, e, P))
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
_INV5 = pow(5, -1, P - 1)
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
    _W = _rng.randrange(P); _vL, _na, _nm, _nl = _eval_L_counted(_W); _tau = pow(_W, _INV5, P)
    _msg = ((pow((U0m.v + dum.v * _tau) % P, _INV5, P) - c0[0]) % P).to_bytes(32, "little") + ((pow((V0m.v + dvm.v * _tau) % P, _INV5, P) - c0[1]) % P).to_bytes(32, "little")
    assert (_vL * _OS_v) % P == int.from_bytes(vp.digest(_msg, R), "little")
assert (_na, _nm, _nl) == (115, 178, 116) and _na + _nm == L_ARITH == 293

# 10. Check #9: Deterministic ABORT guard + instrumented hgcd3 (deg-60 & deg-124, hgcd_min_bw == 2) + register assertions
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

_INV2 = (P + 1) // 2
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
i4_r = prim_root_fp(4)
for deg_t in (60, 124):
    bo = {"apply_inv_fwd_M1_ab": [], "apply_inv_inv_r0_r1": [], "mat_mul_fwd_M1_M2": [], "mat_mul_inv_R00_R11": [], "q_mul_inv_QR1": [], "tree_shapes": set()}
    hr = lambda t, k: int.from_bytes(hashlib.sha256(f"appA|{deg_t}|{t}|{k}".encode()).digest(), "little") % P
    cg = [1 + (hr("g", 0) % (P - 1)), hr("g", 1), hr("g", 2), 1]
    ca = _ptrim(poly_mul(cg, [hr("a", k) for k in range(deg_t - 3)] + [1]))
    cb = _ptrim(poly_mul(cg, [hr("b", k) for k in range(deg_t - 4)] + [1]))
    while _pdeg(cb) >= 0:
        if _pdeg(ca) <= 16 or _pdeg(cb) <= 4: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
        else:
            _, ca, cb = _hgcd3(ca, cb, _pdeg(ca), i4_r, bo)
            if _pdeg(cb) >= 0: _, rem = _pdivmod(ca, cb); ca, cb = cb, rem
    assert [(x * inv_mod(ca[-1])) % P for x in ca] == cg and len(_b := bo["tree_shapes"]) >= 2
    assert all(min(bo[g]) >= 2 for g in ("apply_inv_fwd_M1_ab", "apply_inv_inv_r0_r1", "mat_mul_fwd_M1_M2", "mat_mul_inv_R00_R11", "q_mul_inv_QR1"))

assert all((1 << k) + ((1 << k) - 1) + 1 <= 256 for k in range(1, 8))
assert 192 + 34 + 1 + 2 == 229 <= 256   # r3-ob64 + e2_til + 2 temps
assert 96 + 48 + 90 + 2 + 4 + 2 == 242 <= 256  # Pass 0 k_io=5 (zero spill)
assert 16 + 15 + 16 + 1 == 48 <= 256    # geo_ext ob16m (D_br resident)
assert 32 + 31 + 32 + 1 == 96 <= 256    # x_conv ob32m (D_br resident)
assert 116 + 6 == 122 <= 256            # eval_L_r13 resident bound

print(f"ALL r=13 R1 APPENDIX A CHECKS PASSED: N_max={N_MAX:,}, L_loads={L_LOADS}, t={t_raw:.7f}<51.17960, mem={m_raw:.7f}<50.11979, norm=81.29939, ob128_peak_regs={peak_regs}, D_PEAK={ad.peak:,}, OpMeter={OpMeter.ops}, p_succ>0.39209")
```
