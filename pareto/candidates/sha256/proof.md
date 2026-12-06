# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw Engine (`time_log2 = 89.760853450518`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This submission presents a complete, self-contained, randomized **ordinary collision attack on 39-step SHA-256** (`sha256-r39-prefix-v1`, FIPS 180-4 Standard IV, standard Merkle-Damgard padding, full 256-bit digest equality on distinct 128-byte two-block messages) operating strictly within **`<= 2^{20}` bytes (`1 MiB`) of total memory across ALL preprocessing and online phases (`P0..P4`)** (`memory_log2_bytes = 20`, zero preprocessing memory exemption) and priced 100% in official `hashsmash-operation-gate-caps-v7` `CAP_TABLES` with **zero `direct_gate_components`**.

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `100% CAP_TABLES`, `0` direct components |
| **`time_log2`** | **`89.760853450518`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
| **`memory_log2_bytes`** | **`20`** (`<= 1,025,548 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`>= 22.49 KiB` headroom) across `P0..P4` |
| **`normalizedTimeMemoryLog2`** | **`89.760853450518`** | `time_log2 + max(0, 20 - 20)` (`-38.24` bits vs `sha256-r39-nominal-v2`) |
| **`preprocessing_log2`** | **`65.762291`** | Concrete sequential `P0..P3` (`2^{66} + 2^{48} + 2^{33}` ops at `sdiv64 = 50,099` + `2^{46} H`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.395286`) | Exact i.i.d. fresh-coin Super-Windows (`independent-uniform-random256`) |
| **`nonuniform_advice_log2_bytes`** | **`0`** | Every core, coset, and table constructed concretely in `P0..P3` inside `<= 1 MiB` |

### 1.1 Five Core Algorithmic Innovations

1. **Exact `W_9` Decoupling & Zero-Borrow `F_9` Pre-Filter (`proj_A15` + `proj_B9`):** On the `W_16 = G_16` surface of a fixed steps 4..15 core (exemplified by the `id=351` witness `G_16 = 0xbca1c321`), $W_9 = A(a_0, \mathrm{CV}) - \sigma_0(u) \pmod{2^{32}}$ decouples completely from both $\mathrm{FIB}$ and $h(a_0)$. Restricting $A$ to a 15-bit zero-borrow guard `proj_A15` ($2^{17} = 131,072$ values of $a_0$ per fresh random Standard-IV CV) and $B = \sigma_0(u)$ to a 9-equation zero-borrow subspace `proj_B9` (guards $\{9, 18, 22\}$) lifts $P(F_9(W_9))$ from $2^{-6.00}$ to **`0.70903`** (verified at `0.7143` across `32,768` organizer-seeded pairs in `r39-algebra-and-id351` and `0.7195` on fresh Standard-IV CVs in `r39-live-std-iv-pairs`), while retaining $2^{23}$ valid $u$ values so the 5-bit band `(s0(u) - u) & 31 == 0` yields exactly `262,144` entries.
2. **14-Bit `u9t3` Carry-Bootstrap (`recover_u9t3`, Zero DP Walk, Static 512 KiB `u_tab`):** Storing only 14 bits of $u$ (`u[0..10], u[23], u[27], u[31]`) plus a 2-bit tag (`Y[19..20]`) packs **`244,227 / 262,144` (`93.17%`)** valid `proj_B9` entries into a static 512 KiB table `u_tab[16384][16]` (16 × `u16` per 256-bit word), prefiltered by a 2-level coset-invariant Bloom filter (`BM1`: 256 KiB; `BM2`: 128 KiB). Exact bijective recovery of all 32 bits of $u$ from $(Y \bmod 2^{11}, u_{14})$ requires only 1 addition and 32 bit XORs, completely eliminating DP walks and trail-recovery memory/work.
3. **Multi-FIB `2^{30}`-Coset Sharing (`K = 32` Cosets = `64` Monster FIBs, Branch-Free `BM1` Mask):** All 32 top `(fib & 31 == 0x14)` `2^{30}`-cosets `{\mathrm{fib}_0, \mathrm{fib}_0 \mid \mathrm{0xc0000000}}` share the same 5-bit band filter and coset-invariant `BM1`/`BM2`/`u_tab` indices (bits `5..29`), checked across all 32 unrolled cosets in a branch-free bitmask (`0` branches per `BM1` probe) followed by a single 31-bit coset match `((Yu - x) & 0xbfffffff) == 0`.
4. **14-Bit `W_17` Algebraic Carry-Bootstrap (`solve_y_branch`) + Shared 33.25 KiB `K4_Q_14` Pools:** Across all 64 monster FIBs, only **12** distinct `lo14 = fib & 0x3fff` clusters occur, sharing **76** compact 14-bit bit-sliced 256-lane blocks (`34,048 B = 33.25 KiB`) indexed by a `4.0 KiB` per-coset `kap18` schedule. Each Stage-1 claw runs an average of only `7.41` shared blocks and `11.41` `kap18` evaluations.
5. **5 Formally Bit-Disjoint Signed Carriers with Matched Live-Transfer SMC:** Adding 4 bit-level disjoint tail carriers (`a18_un_e18fix`, `e22_nn_e23z`, `e22_un_e23f`, `e20_7`) alongside `C0_strict` lifts the 39-step tail probability by `+0.10` bits, verified across 64 independent SMC replicates (`46,606` hits) directly on 64 real live Standard-IV 2-block good pairs showing zero negative `W_9`-conditioning bias.

---

## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the fixed, keyless 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Algorithmic Probability Space, Fresh Coins & Exact Padding Proof

- **Algorithmic Probability Space (`(\Omega, \Pr)`):** Because `sha256-r39-prefix-v1` is a fixed keyless function, ALL probabilities in this attack are taken strictly over the algorithm's **fresh independent uniform random coins** drawn from the word-RAM primitive `independent-uniform-random256` (`0` gates in `old_word_ram_primitive_caps`):
  - During `P0` and `P2a`, fresh random coins sample candidate core states and coset frequency sketches.
  - During `P4` (online search), for every Super-Window `w in 0 .. G_WIN - 1` and every CV index `cvi in 0 .. 255`, the algorithm draws **two fresh independent uniform 256-bit words** `(R_lo, R_hi) <- independent-uniform-random256()` (`512` fresh uniform random bits) and unpacks them via compile-time fixed bit shifts (`0` gates) into the 64-byte first block `B_0^{(w, cvi)} ~ U({0,1}^{512})`.
  - Consequently, the `G_WIN` Super-Windows are **mathematically exact independent and identically distributed (i.i.d.) Bernoulli trials** over the algorithm's fresh random coins on the fixed target `sha256-r39-prefix-v1`, each succeeding with identical probability `p_win = Pr_{B_0^{(0..255)} ~ U({0,1}^{512})^{256}}[Super-Window finds a complete 39-step collision]`.
- **Two-Block Message Layout & Distinctness:** For each candidate good pair under `CV = compress39(IV, B_0)`, `M_a = B_0 || M_x` and `M_b = B_0 || M_y` are 128-byte (1,024-bit) messages whose 64-byte second blocks satisfy the fixed non-zero modular difference
  $$\Delta M = M_y - M_x = (0,0,0,0,0,0,0,0,\ \mathrm{0x40000000},\ \mathrm{0xf7801000},\ \mathrm{0xc0000000},\ \mathrm{0x0601dcd4},\ \mathrm{0xffefe800},\ 0,0,0) \pmod{2^{32}}.$$
  Because `(M_y[8] - M_x[8]) mod 2^{32} = 0x40000000 != 0`, `M_x != M_y` and `M_a != M_b` unconditionally for every candidate pair.
- **Full Padding Proof:** Both `M_a` and `M_b` have exact length `128` bytes (`1,024` bits). FIPS 180-4 appends the identical third padding block `B_2 = 0x80 || 0x00^55 || uint64_be(1024)` to both messages. Whenever `compress39(CV, M_x) == compress39(CV, M_y)`, applying `compress39(., B_2)` to equal chaining values yields `SHA256_39(M_a) == SHA256_39(M_b)`. The online verifier explicitly executes all 4 compressions (Block 1 and Block 2 for both `M_a` and `M_b`) and checks full 256-bit equality `dig_x == dig_y`, charging all 4 literal compressions per good pair in `target_compressions`.

---

## 3. Algebraic Core & Self-Contained Exact Proofs

### 3.1 Fixed Steps 4..15 Core Family & Intermediate Good-Pair Event

A fixed steps 4..15 core consists of 14 32-bit words `(A4..A7, E8..E11, W12..W15, G16, G17)` matching the fixed differential `DELTA` on steps 12..18. A concrete witness of this core family (`id=351`, verified directly via its 39-step SFS collision `CV_351, MP_351, M_351` in organizer experiment `r39-algebra-and-id351`) is:
- `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`;
- `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`; `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`.
Under `W16 = G16` and `W17 = G17`, the message schedule differences satisfy `dW[16] = 0xf7801000`, `dW[17] = 0xc0000000`, and `dW[18..23] = 0` whenever the four differential `s0` conditions hold:
- `F8(W8)`: `s0(W8 + 0x40000000) - s0(W8) == 0x087ff000` (exact probability `9/128`),
- `F9(W9)`: `s0(W9 + 0xf7801000) - s0(W9) == 0x03010000` (unconditional probability `1/64`),
- `F10(W10)`: `s0(W10 + 0xc0000000) - s0(W10) == 0x087ff000`,
- `F11(W11)`: `s0(W11 + 0x0601dcd4) - s0(W11) in T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}`.
Together with `R2_MASK = 0x18b81020`, `R2_VAL = 0x10080000` on `e7 = a3 + A7 - S0(A6) - maj(A6, A5, A4)` and `(e6 >> 30) & 1 == (e7 >> 30) & 1`, these enforce `dE[12..18] = 0`, `dA[12..17] = 0`, and `dA[18] = 0xc0000000`. Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.

### 3.2 Theorem 1 (`W_9` Surface Decoupling & Zero-Borrow `F_9` Pre-Filter)

On any fixed steps 4..15 core, the step-0, step-1, and step-9 message equations give:
- `W_0 = a0 + C_w0(CV)`, where `C_e0 = cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])` and `C_w0 = C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K[0]`.
- `W_1 = a1 + h(a0, CV) =: u`, where `h(a0, CV) = -cv[6] - K[1] - S0(a0) - maj(a0, cv[0], cv[1]) - S1(a0 + C_e0) - ch(a0 + C_e0, cv[4], cv[5])`.
- `W_9 = C_base - h(a0, CV) - u + FIB`, where `C_base = E9 - 2*A5 + S0(A4) - S1(E8) - K[9]`.
Substituting into `W_16 = s1(W_14) + W_9 + s0(W_1) + W_0 = G_16` cancels `FIB` and `h(a0, CV)` simultaneously:
$$\sigma_0(u) - u = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - C_{\mathrm{base}} - h(a_0,\mathrm{CV}) - a_0\big)}_{X_{\mathrm{base}}(a_0, \mathrm{CV})} - \mathrm{FIB} \pmod{2^{32}},$$
$$W_9 = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - a_0\big)}_{A(a_0, \mathrm{CV})} - \underbrace{\sigma_0(u)}_{B(u)} \pmod{2^{32}}.$$
**Proof of Sufficient 6-Bit `F_9(w)` Condition:** Writing `0xf7801000 = +2^{12} - 2^{23} - 2^{27} (mod 2^{32})`, when `w[12] = 0`, `w[23] = 1`, and `w[27] = 1`, adding `0xf7801000` flips bits `{12, 23, 27}` with zero carry/borrow propagation (`(w + 0xf7801000) == w ^ 0x08801000`). Under `s0(x) = rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)`, flipping bits `{12, 23, 27}` flips `s0(w)` at exact positions `{5, 9, 16, 20, 24, 26}` with signs canceling except at `{16, 24, 26}` (giving `+2^{16} + 2^{24} + 2^{25} = 0x03010000` whenever `s0(w)[16] = 0`, `s0(w)[24] = 1`, `s0(w)[26] = 0`, which given `w[12]=0, w[23]=1, w[27]=1` reduces linearly to `w[2]^w[19] = 1`, `w[10]^w[31] = 0`, `w[1]^w[29] = 0`).

Define:
- `proj_A15(a)`: sets bits `{0,1,9,11,18,22,23,26,27,28,30} = 1`, clears `{12,19,29,31}`, and sets `b19 = (b2 ^ 1)`, `b29 = b1`, `b31 = b10` (`17` free bits -> `2^{17} = 131,072` values of `A` and `a0 = C9_star - A` per CV).
- `proj_B9(b)`: clears bits `{9,12,18,19,22,23,27,29,31}` and sets `b19 = b2`, `b29 = b1`, `b31 = b10` (`23` free bits -> `2^{23}` values of `B = s0(u)` and `u = s0^{-1}(B)`).
Guard bits `{9, 18, 22}` equal `1` in `A` and `0` in `B`, blocking borrow chains into bits `{10, 12, 19, 23, 27, 29, 31}` so `F_9(A - B)` holds with probability `0.70903` (verified empirically in `r39-algebra-and-id351` at `23,405 / 32,768 = 0.7143` and in `r39-live-std-iv-pairs` at `2,763 / 3,840 = 0.7195` on fresh Standard-IV CVs with `0` decoupling errors).

### 3.3 Theorem 2 (`recover_u9t3`: Exact 14-Bit Carry-Bootstrap Recovery)

Let $B = \sigma_0(u)$ satisfy the 9 linear constraints of `proj_B9` ($B[9]=B[12]=B[18]=B[22]=B[23]=B[27]=0$, $B[19]=B[2]$, $B[29]=B[1]$, $B[31]=B[10]$), and let $Y = B - u \pmod{2^{32}}$. Given ONLY $Y \bmod 2^{11}$ and the 14 bits `u14 = (u[0..10], u[23], u[27], u[31])`:
1. $Z = (Y + u[0..10]) \bmod 2^{11}$ equals $B[0..10]$ identically (modular addition below bit 11 depends only on bits `0..10`).
2. Since $\sigma_0(u)_i = u_{(i+7)\bmod 32} \oplus u_{(i+18)\bmod 32} \oplus (u_{i+3} \text{ if } i<29)$, substituting $B[0..10] = Z[0..10]$ and the 9 `proj_B9` equations yields a triangular rank-18 GF(2) back-substitution determining every remaining bit of $u$ in 32 XORs:
   - `u18=u3^u7^z0`, `u19=u4^u8^z1`, `u20=u5^u9^z2`, `u21=u6^u10^z3` (from `B[0..3]`),
   - `u11=u19^u9^z8` (from `B[8] = u15^u26^u11` combined with `B[19]=B[2]`, `B[12]=0`), `u12=u8^z5^u23` (from `B[5]`),
   - `u15=u5^u7^z2^z4^z8`, `u30=u19^u15`, `u26=u30^u9`, `u13=u30^u2`, `u28=u13^u6`, `u24=u13^u9^z6`,
   - `u14=u4^u6^z3^z7`, `u16=u12^z9^u27`, `u17=u6^z10`, `u22=u11^u7^z4`, `u25=u21^u4`, `u29=u25^u8`.
Direct substitution into `s0(u)` verifies all 32 equations identically over GF(2) (verified with `0 / 16,384` errors in `r39-algebra-and-id351` and `256 / 256` coset round-trips in `r39-e2e-claw-kernel`).

### 3.4 Theorem 3 (`solve_y_branch`: 14-Bit `W_17` Algebraic Carry-Bootstrap & Coset Sharing)

In Stage 2, setting `y := W_2 = a2 + C_w2` and `W_10 = kap(a3) - a2`, the equation `W_17 = s1(W_15) + W_10 + s0(W_2) + W_1 = G_17` becomes
$$\sigma_0(y) - y = \underbrace{\big(G_{17} - \sigma_1(W_{15}) - u - C_{w2}\big)}_{\mathrm{const}_2} - \mathrm{kap}(a_3) =: r \pmod{2^{32}}.$$
Given ONLY `y14 = y & 0x3fff`, `r18 = r & 0x3ffff`, and `y17 in {0, 1}`:
- `sum14 = y14 + (r18 & 0x3fff)`, `Z14 = sum14 & 0x3fff`, `c14 = sum14 >> 14` recovers `s0(y)[0..13] = Z14` and carry `c14` into bit 14 identically.
- From `s0(y)[0..6] = Z14[0..6]`: `y[18..24] = (Z14 ^ (y14 >> 7) ^ (y14 >> 3)) & 0x7f`.
- From `s0(y)[14..17]`: `lhs14 = y21 ^ y0 ^ y17`, `lhs15 = y22 ^ y1 ^ y18`, `lhs16 = y23 ^ y2 ^ y19`, `lhs17 = y24 ^ y3 ^ y20` depend only on `(y14, y[18..24], y17)`. Subtracting `(r18 >> 14) & 0xf` and `c14` yields `y[14..17] = (lhs - ((r18 >> 14) & 0xf) - c14) & 0xf`. Because `y[14..17] + ((r18 >> 14) & 0xf) + c14 = lhs + 16 * bw`, the 4-bit borrow `bw` equals the exact carry `c_hi` into bit 18 of `y + r`!
- Testing `y[14..17][3] == y17` rejects 50%; `s0(y)[7..13] = Z14[7..13]` then yields `y[25..31]` directly in 13 XORs; finally testing `s0(y)[18..29] == (y + r)[18..29]` filters by $2^{-12}$.
Because `y17` takes one of `{0, 1}`, for every 32-bit `y`, `y in {solve_y_branch(y14, r18, 0), solve_y_branch(y14, r18, 1)}` with zero false negatives (`0 / 16,384` errors in `r39-algebra-and-id351`).

**Multi-FIB `2^{30}`-Coset Sharing:** For any `fib0` with `fib0 & 31 == 0x14`, its partner `fib1 = fib0 | 0xc0000000 = fib0 - 0x40000000 (mod 2^{32})` agrees on bits `0..29`. Thus both share the exact same 5-bit band filter `(X_base & 31) == 0x14`, the exact same `BM1`/`BM2`/`u_tab` probes, the single 31-bit match `((Yu - x) & 0xbfffffff) == 0` (`Yu - x in {0, 0x40000000}`), and the exact same 14-bit prefix `lo14 = fib0 & 0x3fff` (since `e6 = a2 + c_e6_base - maj(A5, A4, a3)` and `h4 = maj(A4, a3, a2) - ch(E8, e7, e6)` depend modulo `2^{14}` ONLY on `a2 & 0x3fff`).

---

## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code (`P0..P4`)

All five phases (`P0, P1, P2, P3` preprocessing and `P4` online search) execute sequentially in a single freestanding, integer-only, zero-malloc, zero-FP, zero-libc address space of **32,768 aligned 256-bit words (`0x0000..0x7fff` = `1,048,576 B = 2^{20} B = 1 MiB`)**.

### 4.1 Exact Static Memory Map (`<= 1,025,548 B <= 1,048,576 B = 2^{20} B`)

| Word Addr Range (`256b` words) | Resident Object | Dimensions | Bytes |
| --- | --- | --- | ---: |
| `0x0000..0x1fff` | `BM1` (Level-1 coset-invariant Bloom filter) | `8,192` words (`2^{21}` bits) | `262,144` |
| `0x2000..0x2fff` | `BM2` (Level-2 coset-invariant Bloom filter) | `4,096` words (`2^{20}` bits) | `131,072` |
| `0x3000..0x30ff` | `ONEHOT` (single-bit 256b masks `0..255`) | `256` words | `8,192` |
| `0x3100..0x3103` | `TAG2_BCAST` (reserved alignment / 4 words) | `4` words | `128` |
| `0x3104..0x3105` | `MASK256` (`{0^{256}, 1^{256}}` 1b→256b broadcast) | `2` words | `64` |
| `0x3108..0x310f` | `LANE_BIT` (bit-lane constant masks) | `8` words | `256` |
| `0x3200..0x35ff` | `a3_tab` (`8,192` sorted `u32`, 8 per 256b word) | `1,024` words | `32,768` |
| `0x3600..0x36cf` | `kap_spans` (`832` `{kap:u32,start:u16,cnt:u16}`, 4/word) | `208` words | `6,656` |
| `0x3800..0x3c27` | `K4_Q_14` (`76` shared 14-bit blocks × 14 words) | `1,064` words | `34,048` |
| `0x3d00..0x3d7f` | `CosetSched[32]` (`32` cosets × 4 aligned words = `128 B`/coset) | `128` words | `4,096` |
| `0x4000..0x7fff` | `u_tab` (`16,384` buckets × `16` `u16` slots = 1 word/bucket) | `16,384` words | `524,288` |
| **Subtotal Static Tables** | | **`31,366` words** | **`1,003,712` (`980.19 KiB`)** |
| Unused gaps (`0x36d0..0x37ff`, `0x3c28..0x3cff`, `0x3d80..0x3fff`) | Online bit-sliced registers (peak `96` words = `3,072 B`) + scalar state/stack/`seen_a2[64],seen_a3[64]`/12 cap counters/256b `win_idx` (`1,792 B`) + RO constants (`K39, IV, DELTA, T11_GOOD, a15_free, s0_inv_cols`: `588 B`) + freestanding code (`<= 16,384 B`) | `<= 683` of `1,402` free words | `<= 21,836` (`21.32 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + registers + stack + constants + code** | **`<= 32,049 / 32,768` words** | **`<= 1,025,548 B` (`1,001.51 KiB`, `>= 22.49 KiB` headroom)** |

**Sequential Phase Peak Reuse (`P0..P3` — Zero Preprocessing Memory Exemption):**
- `P0` uses `< 4 KiB` scalar state (zero heap/tables): peak `<= 22 KiB`.
- `P1` reuses `BM1` (`0x0000..0x1fff`, 256 KiB) for temporary `A3Pair[8192]` (`64 KiB`) + in-place binary heapsort before writing `a3_tab` & `kap_spans`: peak `<= 128 KiB`.
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) first for `cnt[131072]` (`512 KiB` exact bucket counter in `P2a`) and then for `(lo14, kap14, hi12)` grouping (`<= 256 KiB` in `P2b`) before writing `K4_Q_14` & `CosetSched[32]`: peak `<= 620 KiB`.
- `P3` writes `ONEHOT`, `MASK256`, `LANE_BIT`, `BM1`, `BM2`, `u_tab` directly in place (storing `bucket_cnt[16384]` as 4-bit nibbles = `8,192 B` inside unused words `0x36d0..0x37cf`): peak `<= 1,025,548 B <= 1,048,576 B = 2^{20} B`.

### 4.2 Concrete Exhibited Preprocessing Phases (`P0..P3`, Freestanding Integer-Only)

Every preprocessing phase is completely exhibited below in concrete freestanding integer-only operations (zero FP, zero `qsort`, zero `malloc`, zero libc/I/O, zero unexhibited bodies), bounded by explicit loop limits and step caps, and conservatively charged at `integer_caps_by_width[64].signed_divide = 50,099` (which strictly exceeds every 16/32/64-bit integer cap and every covered 256-bit word-RAM cap `<= 6,375`), with random word draws counted in `owr_rand256` (`0` gates) and target compressions counted in `target_compressions` (`N = 67,133`):

```text
PHASE P0 (Concrete Randomized Fixed-Core Finder, N_P0 = 2^56 trials, CAP_P0 = 2^66 int ops, CAP_P0_H = 2^46 H, < 4 KiB RAM):
  Fixed differential constants (40 B RO): DELTA[8..12]={0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800},
    T8=0x087ff000, T9=0x03010000, T10=0x087ff000, T11_GOOD={0x2000be60,0xe000be60,0xdfff3e60}, R2_MASK=0x18b81020, R2_VAL=0x10080000.
  h_p0 = 0; found_core = 0;
  for trial = 0 .. 2^56 - 1:                                 // <= 919 < 1,024 integer ops/trial -> <= 2^66 int ops!
    (R0, R1) = independent_uniform_random256() x 2;          // 2^57 rand256 draws total
    Unpack 16 u32 words (A4..A7, E4..E7, W8..W15) via fixed shifts (0 gates);
    E7 = (E7 & ~R2_MASK) | R2_VAL;                           // project onto R2_MASK
    if (!f8_ok(W8) || !f9_ok(W9) || !f10_ok(W10) || !f11_ok(W11)) continue;
    Set M[0..7]=0, M[8..15]=W8..W15; M'[0..15] = M[0..15] + DELTA[0..15];
    Expand W[16..23] and W'[16..23] via standard SHA-256 schedule (16 steps);
    if ((W'[16]-W[16]) != 0xf7801000 || (W'[17]-W[17]) != 0xc0000000) continue;
    if (any r in 18..23: W'[r] != W[r]) continue;
    Propagate SHA-256 steps r = 8..18 forward for (A, E) and (A', E') starting from (A4..A7, E4..E7);
    if (any r in 12..18: E'[r] != E[r]) continue;
    if (any r in 12..17: A'[r] != A[r]) continue;
    if ((A'[18] - A[18]) != 0xc0000000) continue;
    if (h_p0 + 2 > 2^46) break;                              // hard cap CAP_P0_H = 2^46 compressions
    Step backward r = 7..0 with W[0..7]=0 to obtain CV_cand = (A[-1..-4], E[-1..-4]);
    h_p0 += 2;
    if (compress39(CV_cand, M) == compress39(CV_cand, M')):  // 2 literal target compressions in H
      Store core (A4..A7, E8..E11, W12..W15, G16=W[16], G17=W[17]); found_core = 1; break;
  // Exact op bound: 2^56 trials x <= 919 (< 1,024) int ops = <= 2^66 int ops + <= 2^46 H.
  // Concrete verified witness of this core family: id=351 (checked in experiment r39-algebra-and-id351).

PHASE P1 (a3_tab[8192] & kap_spans[832] via Exhibited In-Place Heapsort, CAP_P1 = 2^32 int ops, <= 128 KiB RAM in BM1):
  n = 0; e7_base = A7 - S0(A6) - maj(A6, A5, A4); c_e6_base = A6 - S0(A5);
  for idx = 0 .. 2^24 - 1:                                   // 2^24 x <= 128 int ops <= 2^31 ops
    e7 = scatter_24bits_with_R2(idx, R2_MASK, R2_VAL); a3 = e7 - e7_base;
    w11 = E11 - A7 - e7 - S1(E10) - ch(E10, E9, E8) - K39[11];
    if (f11_ok(w11) && n < 8192):
      kap = E10 - A6 - (c_e6_base - maj(A5, A4, a3)) - S1(E9) - ch(E9, E8, e7) - K39[10];
      tmp[n++] = (kap, a3);                                  // 64 KiB scratch in BM1 arena
  // Exhibited iterative in-place binary heapsort on tmp[0..n-1] by (kap, a3) (< 2^22 int ops, 0 extra RAM):
  for i = (n >> 1) - 1 downto 0: sift_down(tmp, i, n);       // standard iterative parent/child swap loop
  for end = n - 1 downto 1: swap(tmp[0], tmp[end]); sift_down(tmp, 0, end);
  // Pack sorted a3_tab (0x3200..0x35ff) and run-length kap_spans (0x3600..0x36cf) (< 2^19 ops):
  n_spans = 0; i = 0;
  while (i < n && n_spans < 832):
    j = i; while (j < n && tmp[j].kap == tmp[i].kap) j++;
    for q = i .. j - 1: a3_tab[q] = tmp[q].a3;
    kap_spans[n_spans++] = {kap: tmp[i].kap, start: i, count: j - i}; i = j;
  // Exact op bound: <= 2^31 + 2^22 + 2^19 < CAP_P1 = 2^32 int ops.

PHASE P2 (32 Cosets, 76 Shared K4_Q_14 Blocks & CosetSched[32], CAP_P2 = 2^48 int ops, <= 620 KiB RAM in u_tab arena):
  // P2a: Exact 256-bucket streaming top-32 coset finder in cnt[131072] (512 KiB in u_tab arena):
  Initialize top32[0..31] = {(score: 0, fib0: 0)};           // 256 B min-heap
  for r = 0 .. 255:                                          // 256 passes x 2^28 rand probes = 2^36 probes
    for k = 0 .. 131071: cnt[k] = 0;                         // 512 KiB exact counters for bucket r
    for p = 0 .. 2^28 - 1:                                   // 2^36 total probes x <= 128 int ops <= 2^43 ops
      R = independent_uniform_random256();                   // 2^36 rand256 draws total
      a2 = (u32)R; a3_idx = (u32)(R >> 32) & 0x1fff;         // uniform a2 in [0,2^32), a3_idx in [0,8192)
      a3 = a3_tab[a3_idx]; e7 = a3 + e7_base; e6 = a2 + c_e6_base - maj(A5, A4, a3);
      if (((e6 >> 30) & 1) != ((e7 >> 30) & 1)) continue;
      kap = E10 - A6 - (c_e6_base - maj(A5, A4, a3)) - S1(E9) - ch(E9, E8, e7) - K39[10];
      if (!f10_ok(kap - a2)) continue;
      fib = maj(A4, a3, a2) - ch(E8, e7, e6);
      if ((fib & 31) != 0x14) continue;
      if (((fib >> 22) & 0xff) == r): cnt[(fib >> 5) & 0x1ffff]++;
    for k = 0 .. 131071:                                     // 256 x 131,072 x <= 64 ops <= 2^31 ops
      fib0 = (r << 22) | (k << 5) | 0x14;
      if (cnt[k] > top32[0].score): replace top32[0] = (cnt[k], fib0) and sift_down(top32, 0, 32);
  Sort top32 descending by score into COSETS[0..31].
  // P2b: Exact K4_Q_14[76] & CosetSched[32] builder (<= 256 KiB scratch in u_tab arena):
  n_p14_blks = 0;
  for ci = 0 .. 31:                                          // 32 x 8,192 x 16,384 = 2^32 steps x <= 64 ops <= 2^38 ops
    lo14_t = COSETS[ci] & 0x3fff; clear scratch group map (<= 256 KiB in u_tab arena);
    for a3_idx = 0 .. 8191:
      a3 = a3_tab[a3_idx]; e7 = a3 + e7_base; kap = kap_of(a3);
      for a2_lo = 0 .. 16383:
        e6_lo = (a2_lo + c_e6_base - maj(A5, A4, a3)) & 0x3fff;
        if (((maj(A4, a3, a2_lo) - ch(E8, e7, e6_lo)) & 0x3fff) == lo14_t):
          Record a2_lo into group (lo14_t, kap & 0x3fff, (kap >> 18) & 0xfff) and bitmask k18_hi4 = (kap >> 14) & 0xf;
    Reuse existing K4_Q_14 block if (lo14_t, kap14, hi12) already emitted, else bit-slice surviving a2_lo into
      256-lane P14Blocks in K4_Q_14 (0x3800..0x3c27, <= 76 blocks); pack <= 12 CompactK14Groups into CosetSched[ci].
  // Exact op bound: <= 2^43 + 2^38 + 2^31 < CAP_P2 = 2^48 int ops.

PHASE P3 (u_tab[16384][16], BM1, BM2, ONEHOT, MASK256, LANE_BIT, CAP_P3 = 2^32 int ops, 0 extra scratch -> <= 1 MiB):
  Build s0_inv_cols[32] via 32x32 GF(2) Gauss-Jordan elimination (<= 2^16 ops).
  Initialize ONEHOT[0..255], MASK256[0..1], LANE_BIT[0..7]; zero BM1, BM2, u_tab, bucket_cnt[16384] (8 KiB nibble array).
  for b_idx = 0 .. 2^23 - 1:                                 // 2^23 x <= 256 int ops <= 2^31 ops
    B = proj_B9_from_23bit(b_idx); u = s0_inv(B); Y = B - u;
    if ((Y & 31) != 0) continue;
    u14 = (u & 0x7ff) | (((u >> 23) & 1) << 11) | (((u >> 27) & 1) << 12) | (((u >> 31) & 1) << 13);
    if (u14 == 0) continue;                                  // 16 entries skipped; ensures sv != 0 iff occupied
    buck = (Y >> 5) & 0x3fff;
    if (bucket_cnt[buck] < 16):                              // 244,227 / 262,144 (93.17%) inserted
      u_tab[buck][bucket_cnt[buck]++] = (u14 << 2) | ((Y >> 19) & 3);
      set_bit(BM1, (Y >> 5) & 0x1fffff);
      set_bit(BM2, ((Y >> 5) ^ (Y >> 10)) & 0xfffff);
  // Exact op bound: <= 2^31 + 2^20 < CAP_P3 = 2^32 int ops.
```

Total preprocessing caps charged in `gate-ledger.json`:
- Integer operations: `CAP_P0 + CAP_P1 + CAP_P2 + CAP_P3 = 2^{66} + 2^{48} + 2^{32} + 2^{32} = 2^{66} + 2^{48} + 2^{33} = 73,787,258,038,314,532,864` at `integer_caps_by_width[64].signed_divide = 50,099` (`3,696,667,827,540,947,916,134,400` gates).
- Target compressions (`P0`): `CAP_P0_H = 2^{46} = 70,368,744,177,664` at `N = 67,133` (`4,724,064,902,879,117,312` gates).
- Fresh random word draws (`P0 + P2a`): `2^{57} + 2^{36}` at `independent-uniform-random256 = 0` gates.
- Total `B_preproc = 3,696,672,551,505,207,545,036,800` gates (`preprocessing_log2 = 65.762291`, 24 full bits below `time_log2 = 89.760853`).

### 4.3 Exhibited Online Attack (`P4`, Freestanding Word-RAM + Integer Ops, `G_WIN` I.I.D. Fresh-Coin Super-Windows)

Every Super-Window (`W_CV = 256` fresh uniform random Standard-IV first blocks) enforces **12 literal hard caps** with **immediate window abort (`goto end_window;`)** upon reaching any cap. Consequently, at most ONE cap-abort branch can fire per Super-Window, and every site `S0..S13` has a strict deterministic pathwise upper bound. Every bit-sliced adder/subtractor (`a0, e0, X_base, y14, Z14, y14_17, hi12`) executes as a **full data-independent ripple-carry full-adder/subtractor** (zero runtime-constant propagation). Every dynamic lane extraction uses an explicit `select` MUX tree or limb bitmask.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 203,423,930,235,892,727,808):
  [G_WIN + 1 unsigned-order256 + conditional-branch256 tests; G_WIN add-mod-2^256 increments]
  Zero 12 64-bit window counters: c_band, c_bm1, c_bm2, c_slot, c_w16, c_claw, c_blk, c_k18, c_y, c_a3, c_f10, c_good.
  for cvi = 0 .. 255:                                        // [S0: 256 bodies + 1 exit in S0_win_exit_abort]
    (R_lo, R_hi) = independent_uniform_random256() x 2;      // [owr_rand256 += 512/window, 0 gates; exact i.i.d. coins!]
    B_0[0..15] = unpack_16x_u32(R_lo, R_hi);                 // fixed bit shifts + wrap = 0 gates
    CV = compress39(FIPS_IV, B_0);                           // [H_win += 256 target compressions]
    Compute C_e0, C_w0, C_h0, C9_star, C_X0;
    Broadcast cv[0], cv[1], cv[4], cv[5], C_e0, C_h0, C9_star, C_X0 into 256b masks via MASK256[2].
    for blk = 0 .. 511:                                      // [S1: 131,072 blocks/window; 513 tests/CV in S0]
      Load 9 upper free-bit masks from MASK256[(blk>>k)&1]; form A[0..31] from FREE8[0..7] & constants.
      a0     = sub32_bs_full(C9_star, A);                    // 32b full subtractor (157 256b bitwise ops)
      e0     = add32_bs_full(a0, C_e0);                      // 32b full adder (157 ops)
      X_base = C_X0 + S0(a0) + maj(a0,cv0,cv1) + S1(e0) + ch(e0,cv4,cv5) - a0; // 5x 32b full add/sub + S0,S1,maj,ch
      band_mask = (~X_base[0]) & (~X_base[1]) & X_base[2] & (~X_base[3]) & X_base[4];
      for unrolled limb in {0, 1, 2, 3}:                     // 4 limb exits per block in S1
        m = extract_u64_limb(band_mask, limb);               // fixed shift + wrap = 0 gates
        while (m != 0):                                      // [S2: <= CAP_BAND = 1,056,000]
          if (c_band >= CAP_BAND) goto end_window; c_band++;
          bit = ctz64(m); mask64 = m & (-m); m &= m - 1;
          idx = (blk << 8) | (limb << 6) | bit;
          X_val = 0x14 | extract_27bits_limb(X_base[5..31], limb, mask64);
          bm1_mask = 0;
          for unrolled ci in 0 .. 31:                        // branch-free 32-coset BM1 check
            x = X_val - COSETS[ci]; h1 = (x >> 5) & 0x1fffff;
            hit = (BM1[h1 >> 8] & ONEHOT[0x3000 | (h1 & 0xff)]) != 0;
            bm1_mask |= (hit << ci);
          while (bm1_mask != 0):                             // [S3: <= CAP_BM1 = 3,760,000; 1 exit in S2]
            if (c_bm1 >= CAP_BM1) goto end_window; c_bm1++;
            ci = ctz32(bm1_mask); bm1_mask &= bm1_mask - 1;
            fib0 = (u32)CosetSched[0x3d00 + (ci << 2)]; x = X_val - fib0;
            h2 = ((x >> 5) ^ (x >> 10)) & 0xfffff;
            if ((BM2[0x2000 | (h2 >> 8)] & ONEHOT[0x3000 | (h2 & 0xff)]) == 0) continue;
            if (c_bm2 >= CAP_BM2) goto end_window; c_bm2++;  // [S4: <= CAP_BM2 = 960,000]
            buck = (x >> 5) & 0x3fff; q_tag2 = (x >> 19) & 3;
            slots_w = u_tab[0x4000 | buck]; slot_mask = 0;
            for unrolled s in 0 .. 15:                       // branch-free 16-slot scan
              sv = (u16)(slots_w >> (16*s));
              slot_mask |= ((sv != 0) & ((sv & 3) == q_tag2)) << s;
            while (slot_mask != 0):                          // [S5: <= CAP_SLOT = 4,280,000; 1 exit in S4]
              if (c_slot >= CAP_SLOT) goto end_window; c_slot++;
              s = ctz16(slot_mask); slot_mask &= slot_mask - 1;
              sv = mux16_u16(slots_w, s);                    // explicit 15-select16 MUX tree
              u = recover_u9t3(x, sv >> 2);                  // Theorem 2 (1 add32 + 32 xor32)
              s0u = s0(u); Yu = s0u - u; diff = Yu - x;
              if ((diff & 0xbfffffff) != 0) continue;        // single exact 31-bit coset match!
              if (c_w16 >= CAP_W16) goto end_window; c_w16++; // [S6: <= CAP_W16 = 125,000]
              fib = fib0 | ((diff >> 30) ? 0xc0000000 : 0);
              A_val = proj_A15_from_17bit(idx); a0_s = C9_star - A_val; e0_s = a0_s + C_e0; w9 = A_val - s0u;
              if ((s0(w9 + DELTA[9]) - s0(w9)) != T9) continue;
              if (c_claw >= CAP_CLAW) goto end_window; c_claw++; // [S7: <= CAP_CLAW = 90,000]
              Compute scalar h_a0, a1 = u - h_a0, e1, C_w2, const2 = G17 - s1(W15P) - u - C_w2;
              Broadcast C_w2[0..13] via MASK256; load n_groups from CosetSched[ci]; n_seen = 0;
              for gi = 0 .. n_groups - 1:                    // every group has n_blk >= 1 -> <= CAP_S2BLK
                Extract grp64 = CosetSched[ci].grp[gi] via 3-select64 MUX; unpack (kap14, hi12, n_blk, n_k18, blk_st, k18_hi4);
                r14_const = (const2 - kap14) & 0x3fff; broadcast r14_const[0..13] via MASK256;
                for bi = 0 .. n_blk - 1:                     // [S8: <= CAP_S2BLK = 670,000]
                  if (c_blk >= CAP_S2BLK) goto end_window; c_blk++;
                  Load 14 words of K4_Q_14[blk_st + bi] at 0x3800 + (blk_id<<3)+(blk_id<<2)+(blk_id<<1)+0..13;
                  y14 = add14_bs_full(a2_lo14, C_w2_lo14);   // 14b full adder (67 ops)
                  (Z14, c14) = add14_bs_full(y14, r14_const);// 14b full adder (67 ops)
                  Compute y18_24[0..6], lhs14b, lhs15, lhs16, lhs17 (21 xor256);
                  for ki = 0 .. n_k18 - 1:                   // [S9: <= CAP_S2K18 = 1,035,000; 1 exit in S8]
                    if (c_k18 >= CAP_S2K18) goto end_window; c_k18++;
                    k18_hi4 = select4_u32(bk >> 8, ki); kap_lo30 = (hi12<<18) | (k18_hi4<<14) | kap14;
                    r_lo30 = (const2 - kap_lo30) & 0x3fffffff; broadcast r14_17[0..3], r18_29[0..11] via MASK256;
                    for unrolled y17 in {0, 1}:              // 2 unrolled branches, 141 256b bitwise ops each
                      (y14_17, bw) = sub4_bs_full(lhs(y17), r14_17, c14);
                      alive = (y17 ? y14_17[3] : ~y14_17[3]); Compute y25..31 (14 xor256);
                      Verify s0(y)[18..29] == add12_bs_full(y[18..29], r18_29, bw);
                      hit = alive & (~diff_or);
                      if (hit != 0):                         // [S10: <= CAP_S2Y = 72,000]
                        for unrolled limb2 in {0, 1, 2, 3}:
                          hm = extract_u64_limb(hit, limb2);
                          while (hm != 0):
                            if (c_y >= CAP_S2Y) goto end_window; c_y++;
                            bit2 = ctz64(hm); m64 = hm & (-hm); hm &= hm - 1;
                            y = extract_32bits_limb(ybits[0..31], limb2, m64);
                            a2 = y - C_w2; kap_req = const2 - (s0(y) - y);
                            (found, a3_st, a3_cn) = bsearch10_branchfree(kap_spans[832], kap_req);
                            if (!found) continue;
                            for q = 0 .. a3_cn - 1:          // [S11: <= CAP_S2A3 = 576,000; 1 exit in S10]
                              if (c_a3 >= CAP_S2A3) goto end_window; c_a3++;
                              a3 = load_a3_mux(a3_tab, a3_st + q);
                              e7 = a3 + e7_base; e6 = a2 + c_e6_base - maj(A5, A4, a3);
                              if (((e6>>30)&1) != ((e7>>30)&1)) continue;
                              if ((maj(A4, a3, a2) - ch(E8, e7, e6)) != fib) continue;
                              if (!f10_ok(kap_req - a2)) continue;
                              if (c_f10 >= CAP_F10) goto end_window; c_f10++; // [S12: <= CAP_F10 = 1,500]
                              if (is_dup_seen(seen_a2, seen_a3, n_seen, a2, a3)) continue; // bounded <= 64
                              if (n_seen < 64) { seen_a2[n_seen]=a2; seen_a3[n_seen]=a3; n_seen++; }
                              Compute e4, e5, w8; if (!f8_ok(w8)) continue;
                              if (c_good >= CAP_GOOD) goto end_window; c_good++; // [S13: <= CAP_GOOD = 128]
                              reconstruct_pair(CV, a0_s, a1, a2, a3, mx, my); // exact: 24 add32, 76 sub32, 68 xor32, 48 and32 (charged conservatively at 100/100/80/80)
                              cv1_x = compress39(CV, mx); cv1_y = compress39(CV, my);     // [H_win += 2*128]
                              dig_x = compress39(cv1_x, B_2); dig_y = compress39(cv1_y, B_2); // [H_win += 2*128]
                              if (dig_x == dig_y) return (B_0 || mx, B_0 || my);
  end_window:;
```

---

## 5. Exact Gate-Ledger Operation Matrix (`100% CAP_TABLES`, Zero `direct_gate_components`)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 256` Fresh-Coin CVs)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`2` `rand256`, `cvi` body, `CV` constants, 8-word `MASK256` broadcast, `blk` `513` tests) | `256` | `980,856` | `251,099,136` | `0.08%` |
| `S0_win_exit_abort` (1 final `cvi` exit + 12 cap-abort check headroom) | `1` | `23,077` | `23,077` | `0.00%` |
| `S1_bitslice_xbase` (9 `MASK256`, 7×32b full add/sub, `S0,S1,maj,ch`, 5b band, 4 limb exits) | `131,072` | `380,790` | `49,910,906,880` | `16.39%` |
| `S2_band_bm1_mask` (27-bit limb extract + 32 unrolled branch-free `BM1` probes + exit) | `1,056,000` | `46,106` | `48,687,936,000` | `15.99%` |
| `S3_bm1_to_bm2` (`ctz32`, `CosetSched[ci].fib0`, `BM2 & ONEHOT` check) | `3,760,000` | `6,784` | `25,507,840,000` | `8.37%` |
| `S4_bm2_utab_scan` (`u_tab[buck]` load + branch-free 16-slot `u16` tag scan + exit) | `960,000` | `5,518` | `5,297,280,000` | `1.74%` |
| `S5_slot_recover` (15-`select16` MUX + `recover_u9t3` + `s0(u)` + 31b coset match) | `4,280,000` | `9,307` | `39,833,960,000` | `13.08%` |
| `S6_w16_to_f9` (`fib` bit-30 select + scalar `proj_A15`, `a0`, `e0`, `w9` + `F9(w9)`) | `125,000` | `6,217` | `777,125,000` | `0.26%` |
| `S7_claw_s2_setup` (scalar `h_a0, a1, e1, C_w2, const2` + 14-bit `C_w2` broadcast + `gi` exit) | `90,000` | `9,746` | `877,140,000` | `0.29%` |
| `S8_s2_p14_block` (`gi/bi` headers + `CosetSched` MUX + `r14` broadcast + 2×14b full add + `y18..24, lhs` + `ki` exit) | `670,000` | `55,295` | `37,047,650,000` | `12.16%` |
| `S9_s2_k18_eval` (`k18_hi4` MUX + 16b `r` broadcast + 2 unrolled `y17` branches: 4b full sub + 12b full add + `s0`) | `1,035,000` | `83,894` | `86,830,290,000` | `28.51%` |
| `S10_s2_y_bsearch` (4 limb exits + 32b extract + 10-step branch-free binary search `kap_spans[832]` + `q` exit) | `72,000` | `37,613` | `2,708,136,000` | `0.89%` |
| `S11_s2_a3_check` (`a3_tab` MUX + `e7, e6` bit-30 + `FIB` + `F10`) | `576,000` | `11,425` | `6,580,800,000` | `2.16%` |
| `S12_f10_dedup_f8` (bounded `<= 64` `seen_a2/a3` dedup + `e4, e5, w8` + `F8(w8)`) | `1,500` | `139,681` | `209,521,500` | `0.07%` |
| `S13_good_pair_verify` (`reconstruct_pair` + 8-word digest equality check) | `128` | `40,279` | `5,155,712` | `0.00%` |
| `H_win` (literal 39-step compressions: `256` Block-0 + `4 × 128` Block-1/2 verify) | `768` | `67,133` | `51,558,144` | `0.02%` |
| **Total per Super-Window (`B_win`)** | | | **`304,576,421,449`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `256` | `add32`:776, `and32`:260, `cbranch256`:514, `or32`:2, `rand256`:2, `sub32`:7, `ucomp32`:514, `xor32`:6 |
| `S0_win_exit_abort` | `1` | `cbranch256`:13, `ucomp32`:1, `ucomp64`:12 |
| `S1_bitslice_xbase` | `131,072` | `add32`:9, `and256`:573, `and32`:9, `cbranch256`:4, `not_equal64`:4, `or256`:281, `xor256`:601 |
| `S2_band_bm1_mask` | `1,056,000` | `add64`:1, `and256`:32, `and32`:64, `and64`:29, `cbranch256`:3, `ctz64`:1, `not_equal256`:32, `not_equal32`:1, `not_equal64`:28, `or32`:94, `sub32`:32, `sub64`:2, `ucomp64`:1 |
| `S3_bm1_to_bm2` | `3,760,000` | `add32`:1, `add64`:1, `and256`:1, `and32`:3, `cbranch256`:3, `ctz32`:1, `not_equal256`:1, `not_equal32`:1, `or32`:2, `sub32`:2, `ucomp64`:1, `xor32`:1 |
| `S4_bm2_utab_scan` | `960,000` | `add64`:1, `and16`:32, `and32`:2, `cbranch256`:2, `equal16`:16, `not_equal16`:17, `or16`:16, `or32`:1, `ucomp64`:1 |
| `S5_slot_recover` | `4,280,000` | `add32`:1, `add64`:1, `and16`:1, `and32`:30, `cbranch256`:3, `ctz16`:1, `equal32`:1, `not_equal16`:1, `or32`:21, `select16`:15, `sub16`:1, `sub32`:2, `ucomp64`:1, `xor32`:34 |
| `S6_w16_to_f9` | `125,000` | `add32`:2, `add64`:1, `and32`:18, `cbranch256`:2, `equal32`:2, `or32`:22, `select32`:1, `sub32`:4, `ucomp64`:1, `xor32`:5 |
| `S7_claw_s2_setup` | `90,000` | `add32`:16, `add64`:1, `and32`:24, `cbranch256`:2, `sub32`:15, `ucomp32`:1, `ucomp64`:1, `xor32`:14 |
| `S8_s2_p14_block` | `670,000` | `add32`:35, `add64`:1, `and256`:54, `and32`:24, `cbranch256`:5, `or256`:26, `select64`:3, `sub32`:1, `ucomp32`:4, `ucomp64`:1, `xor256`:75 |
| `S9_s2_k18_eval` | `1,035,000` | `add32`:17, `add64`:1, `and256`:66, `and32`:23, `cbranch256`:4, `not_equal256`:2, `or256`:54, `or32`:2, `select32`:3, `sub32`:1, `ucomp32`:1, `ucomp64`:1, `xor256`:162 |
| `S10_s2_y_bsearch` | `72,000` | `add32`:31, `add64`:1, `and32`:23, `and64`:34, `cbranch256`:8, `ctz64`:1, `equal32`:1, `not_equal64`:37, `or32`:32, `select32`:21, `select64`:33, `sub32`:3, `sub64`:2, `ucomp32`:12, `ucomp64`:1, `xor32`:2 |
| `S11_s2_a3_check` | `576,000` | `add32`:6, `add64`:1, `and32`:12, `cbranch256`:5, `equal32`:3, `select32`:1, `select64`:3, `sub32`:4, `ucomp32`:1, `ucomp64`:1, `xor32`:9 |
| `S12_f10_dedup_f8` | `1,500` | `add32`:68, `add64`:1, `and32`:72, `cbranch256`:69, `equal32`:130, `or32`:64, `sub32`:11, `ucomp32`:66, `ucomp64`:1, `xor32`:14 |
| `S13_good_pair_verify` | `128` | `add32`:100, `add64`:1, `and32`:87, `cbranch256`:2, `equal32`:8, `sub32`:100, `ucomp64`:1, `xor32`:80 |

### 5.2 Per-Window Primitive Totals (`win_ops`) & Global Attack Totals (`G_WIN = 203,423,930,235,892,727,808`)

Summing exact primitive multiplicities across `S0..S13` gives the exact per-window counts `W_i(win)` below; the full attack executes `G_WIN = 203,423,930,235,892,727,808` i.i.d. fresh-coin Super-Windows plus the 256-bit outer loop counter and concrete preprocessing `P0..P3`:

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `296,694,272` | `G_WIN * 296,694,272` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `217,146,256` | `G_WIN * 217,146,256` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `110,141,232` | `G_WIN * 110,141,232` |
| `owr_not_equal256` | `old_word_ram_primitive_caps.not-equal256` | `511` | `39,622,000` | `G_WIN * 39,622,000` |
| `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256` | `1532` | `41,343,641` | `G_WIN * 41,343,641 + (G_WIN + 1)` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `owr_rand256` | `old_word_ram_primitive_caps.independent-uniform-random256` | `0` | `512` | `G_WIN * 512 + 2^{57} + 2^{36}` |
| `int64_add` | `integer_caps_by_width[64].add` | `314` | `12,625,628` | `G_WIN * 12,625,628` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `2,256,000` | `G_WIN * 2,256,000` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `33,072,000` | `G_WIN * 33,072,000` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `1,128,000` | `G_WIN * 1,128,000` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `32,756,288` | `G_WIN * 32,756,288` |
| `int64_ucomp` | `integer_caps_by_width[64].unsigned_compare` | `253` | `12,625,640` | `G_WIN * 12,625,640` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `6,114,000` | `G_WIN * 6,114,000` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `57,956,104` | `G_WIN * 57,956,104` |
| `int32_sub` | `integer_caps_by_width[32].subtract` | `154` | `55,978,092` | `G_WIN * 55,978,092` |
| `int32_and` | `integer_caps_by_width[32].and` | `32` | `263,412,344` | `G_WIN * 263,412,344` |
| `int32_or` | `integer_caps_by_width[32].or` | `32` | `204,844,512` | `G_WIN * 204,844,512` |
| `int32_xor` | `integer_caps_by_width[32].xor` | `32` | `156,525,776` | `G_WIN * 156,525,776` |
| `int32_ctz` | `integer_caps_by_width[32].ctz` | `137` | `3,760,000` | `G_WIN * 3,760,000` |
| `int32_equal` | `integer_caps_by_width[32].equal` | `63` | `6,526,024` | `G_WIN * 6,526,024` |
| `int32_not_equal` | `integer_caps_by_width[32].not_equal` | `63` | `4,816,000` | `G_WIN * 4,816,000` |
| `int32_ucomp` | `integer_caps_by_width[32].unsigned_compare` | `125` | `5,475,585` | `G_WIN * 5,475,585` |
| `int32_select` | `integer_caps_by_width[32].select` | `96` | `5,318,000` | `G_WIN * 5,318,000` |
| `int16_sub` | `integer_caps_by_width[16].subtract` | `74` | `4,280,000` | `G_WIN * 4,280,000` |
| `int16_and` | `integer_caps_by_width[16].and` | `16` | `35,000,000` | `G_WIN * 35,000,000` |
| `int16_or` | `integer_caps_by_width[16].or` | `16` | `15,360,000` | `G_WIN * 15,360,000` |
| `int16_ctz` | `integer_caps_by_width[16].ctz` | `58` | `4,280,000` | `G_WIN * 4,280,000` |
| `int16_equal` | `integer_caps_by_width[16].equal` | `31` | `15,360,000` | `G_WIN * 15,360,000` |
| `int16_not_equal` | `integer_caps_by_width[16].not_equal` | `31` | `20,600,000` | `G_WIN * 20,600,000` |
| `int16_select` | `integer_caps_by_width[16].select` | `48` | `64,200,000` | `G_WIN * 64,200,000` |
| `preproc_p0_p3_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{66} + 2^{48} + 2^{33}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `768` | `G_WIN * 768 + 2^{46}` |

**Exact Ledger Totals:**
- `B_total = 61,958,137,183,515,169,969,572,664,314,361` gates (`6.1958e31` gates).
- `B_total / D = B_total / 59,073 = 1,048,840,200,828,046,145,778,488,722.67...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 89.760853450518`**.

---

## 6. Empirical Evidence: Organizer Experiments, Live 8,192-CV Benchmark & 64-Replicate SMC

### 6.1 Organizer-Executed Deterministic Experiments (`experiments/manifest.json`)

Four self-contained deterministic stdlib-only Python scripts are executed by the organizer's isolated runner:
1. `r39-algebra-and-id351`: Verifies FIPS 180-4 64-round `'abc'`, the `id=351` 39-step SFS witness, pairwise bit-level disjointness of all 10 pairs among the 5 signed carriers, `0 / 16,384` errors on `recover_u9t3`, `0 / 16,384` errors on `solve_y_branch`, and live `F_9(proj_A15(a) - proj_B9(b))` pass rate (`23,405 / 32,768 = 0.7143`).
2. `r39-live-std-iv-pairs`: Re-verifies all 11 FIPS 180-4 39-step intermediate good-pair predicates on 16 distinct 128-byte Standard-IV 2-block good pairs (8 with `T11 = 0x2000be60`, 8 with `T11 = 0xe000be60`, 16 distinct monster FIBs; submitted to the organizer hash checker under a bounded 1-bit transport event strictly for distinctness/hashing checks, `0` repeated pairs) and checks `W_9` decoupling (`0` errors) and live `F_9` rate (`0.7195`) on 240 fresh organizer-seeded Standard-IV CVs.
3. `r39-smc-tail-probe`: Verifies `dW[18..23] = 0`, `F_9(W_9)`, and step-18 carrier entry into `C0_strict` (with `rel18`) and `a18_un_e18fix` across `16,384` organizer-seeded draws directly on 8 live Standard-IV 2-block good pairs (`0` dead heads).
4. `r39-e2e-claw-kernel`: Executable bounded reference of the `P1/P3/P4` Double-Claw kernel across 256 organizer-seeded fresh Standard-IV CVs (verifying `P1` `R2_MASK`/`T11_GOOD` filtering, `P3` `BM1`/`BM2`/`u_tab` insertion, `P4` Stage-1 `X_base` 5-bit band pass rate `~1/32`, and `256/256` exact 31-bit `2^{30}`-coset round-trips via `recover_u9t3`).

### 6.2 Participant-Reported Full-Scale Live Benchmark (`8,192` Standard-IV CVs)

Running the full `<= 1 MiB` engine offline across **32 independent Super-Windows** (`W_CV = 256` fresh Standard-IV CVs per Super-Window = **`8,192` CVs**, wall time `8.44s`) produced **zero cap overflows (`0 / 32` windows hit ANY cap)**:

| Counter | Hard Cap | Max Observed (32 Windows) | Margin |
| --- | ---: | ---: | ---: |
| `CAP_BAND` | `1,056,000` | `1,048,830` | `+57 sigma` |
| `CAP_BM1` | `3,760,000` | `3,734,709` | `+16 sigma` |
| `CAP_BM2` | `960,000` | `950,725` | `+12 sigma` |
| `CAP_SLOT` | `4,280,000` | `4,221,227` | `+16 sigma` |
| `CAP_W16` | `125,000` | `122,798` | `+7.9 sigma` |
| `CAP_CLAW` | `90,000` | `88,376` | `+7.6 sigma` |
| `CAP_S2BLK` | `670,000` | `642,593` | `+9.0 sigma` |
| `CAP_S2K18` | `1,035,000` | `956,930` | `+15+ sigma` |
| `CAP_S2Y` | `72,000` | `61,773` | `+6.6 sigma` |
| `CAP_S2A3` | `576,000` | `494,184` | `+6.6 sigma` |
| `CAP_F10` | `1,500` | `1,029` | `+9.5 sigma` |
| `CAP_GOOD` | `128` | `81` | `+6.5 sigma` |

- Live Stage-1 claws: **`2,805,581`** (`87,674` claws/window); live `F10 + W17` hits: **`29,024`** (`emp EN/win = 273.905B`, ratio `1.0147`); live verified Standard-IV 2-block good pairs: **`2,058`** (`0` failures, `0` duplicates; `emp EN/win = 276.220B`, ratio `1.0232`; `F8` pass rate `2,058 / 29,024 = 0.07091` vs exact `9/128 = 0.07031`).
- Analytical per-window `EN` (`W_CV = 256` CVs): mean = `269.944B`, SD = `1.016B`, one-sided 99% Student-t LCB (`df = 31, t = 2.452824`) = `269.5039B`. We conservatively price **`EN_LB = 269,500,000,000`**, giving **`mu_gp = EN_LB / 2^{32} = 62.747858`** distinct good pairs per Super-Window.

### 6.3 Participant-Reported 64-Replicate 5-Carrier Signed-Disjoint SMC & Live-Transfer Audit

We evaluate the union of 5 formally bit-level disjoint signed differential carriers over rows 18..38 (all 10/10 pairs proved bit-disjoint in `r39-algebra-and-id351`): `C0_strict`, `a18_un_e18fix`, `e22_nn_e23z`, `e22_un_e23f`, `e20_7`. Using **64 independent SMC replicates** (`524,288` trials × `512` particles per replicate per carrier = `46,606` total 39-step collision hits) directly on **64 distinct real Standard-IV 2-block good pairs**:

| SMC Mode (64 Replicates × 5 Disjoint Carriers) | Total 39-Step Hits | 5-Carrier Union Mean | One-Sided 99% t-LCB (`df = 63`) | `SE / mean` |
| --- | ---: | ---: | ---: | ---: |
| **Mode 1:** Frozen live `mx[9]` (64 real Std-IV good pairs) | `15,335` | `2^{-74.3204}` | **`2^{-74.3969}`** | `0.0216` |
| **Mode 2:** Engine `9-eq B + 15-bit A-guard` `F_9(W_9)` | `15,630` | `2^{-74.2626}` | **`2^{-74.3437}`** | `0.0229` |
| **Mode 0:** Uniform `F_9(W_9)` control | `15,641` | `2^{-74.3342}` | **`2^{-74.4146}`** | `0.0227` |

Both the frozen live Standard-IV pairs (`-74.3204`) and engine `proj_A15 - proj_B9` distribution (`-74.2626`) slightly outperform the uniform `F_9(W_9)` control (`-74.3342`), confirming zero negative `W_9`-conditioning bias. We conservatively price **`p_tail_LB = 2^{-74.4146}`**, strictly below ALL THREE 64-replicate 99% t-LCBs.

### 6.4 Algorithmic Success Probability over Fresh Coins (`P >= 0.395286 > 0.39`)

Conditioned on `P0..P3` succeeding (disclosed as `H5-offline-core-and-coset-construction`) and operating on fresh independent random coins `B_0^{(w, cvi)} ~ U({0,1}^{512})`:
- Under `H4`, one fresh-coin Super-Window produces an expected `mu_gp >= 62.747858` distinct verified good pairs before hitting any of the 12 hard caps.
- Under `H1` and `H2`, each good pair completes to a full 39-step SHA-256 collision with probability `p_tail >= p_tail_LB = 2^{-74.4146}`.
- Under `H3`, within-window correlation across the `<= 128` good pairs produced inside one Super-Window reduces single-window collision probability by at most a factor of `1/128`, giving:
  $$p_{\mathrm{win}} = \Pr_{B_0^{(0..255)} \sim U(\{0,1\}^{512})^{256}}[\text{window finds a 39-step collision}] \ge \mu_{\mathrm{gp}} \cdot p_{\mathrm{tail,LB}} \cdot \frac{127}{128} = 2^{-68.454421}.$$
- Because the `G_WIN = ceil(0.503 / p_win_LB) = 203,423,930,235,892,727,808` (`2^{67.463051}`) Super-Windows draw **disjoint fresh independent random coins**, they are **exact i.i.d. Bernoulli(`p_win`) trials** over the algorithm's random coins on the fixed target `sha256-r39-prefix-v1`. Unconditionally over the `G_WIN` fresh-coin repetitions:
  $$\Pr_{\text{coins}}[\text{at least one complete 39-step SHA-256 collision}] = 1 - (1 - p_{\mathrm{win}})^{G_{\mathrm{WIN}}} \ge 1 - e^{-0.503} = 0.395286 > 0.39.$$

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane and explicitly discloses all five heuristic dependencies in `claim.json`:

1. **`H1-tail-smc-transfer` (score-critical):** Conditional on a verified Standard-IV 2-block good pair produced by the engine, the steps 18..38 collision probability across the 5 formally bit-disjoint signed carriers is at least `p_tail_LB = 2^{-74.4146}`. *Evidence:* Participant-reported 64-replicate matched live-transfer SMC (`46,606` hits) plus organizer-executed `r39-algebra-and-id351` (10/10 carrier disjointness) and `r39-smc-tail-probe` (bounded step-18 entry). *Limitation:* Full `2^{-74.4}` collisions cannot be directly observed at small scale; relies on SMC resampling validity over steps 18..23 and steps 24..38 forward propagation.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Restricting `W_9 = proj_A15(a) - proj_B9(b)` introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)`. *Evidence:* Matched 64-replicate SMC comparing Mode 1 (`2^{-74.3204}`), Mode 2 (`2^{-74.2626}`), and Mode 0 (`2^{-74.3342}`), plus organizer-executed `r39-algebra-and-id351`, `r39-live-std-iv-pairs`, and `r39-smc-tail-probe`. *Limitation:* Verified on 64 live pairs and engine-sampled `W_9`, not exhaustively across all `2^{512}` first blocks.
3. **`H3-within-window-independence` (score-critical):** Within a single fresh-coin Super-Window (`256` i.i.d. uniform first blocks `B_0`, capped at `<= 128` good pairs), within-window correlation among pairs reduces the single-window collision probability by at most `1/128` (`0.78%`), while across the `G_WIN` Super-Windows independence holds **exactly** by fresh `independent-uniform-random256` coins. *Evidence:* `2,058 / 2,058` distinct pairs (`0` duplicates) across 32 live windows and organizer-executed `r39-live-std-iv-pairs`. *Limitation:* Assumes negligible second-moment overlap among `<= 128` good pairs inside one window.
4. **`H4-superwindow-yield-stability` (supporting):** Over fresh uniform first blocks `B_0 ~ U({0,1}^{512})`, the expected distinct good-pair yield of a capped `W_CV = 256` Super-Window is at least `EN_LB / 2^{32} = 62.747858`, with negligible cap-abort rate. *Evidence:* 32-window (`8,192`-CV) live benchmark (`0 / 32` cap overflows, `+6.5 sigma` to `+57 sigma` margins, analytical 99% t-LCB `269.5039B > 269.50B`) plus organizer-executed `r39-live-std-iv-pairs` and `r39-e2e-claw-kernel`. *Limitation:* Extrapolates 32 live 256-CV windows to the true uniform first-block distribution.
5. **`H5-offline-core-and-coset-construction` (score-critical):** Within the exhibited concrete preprocessing budgets (`P0`: `2^{56}` trials / `<= 2^{66}` integer ops + `<= 2^{46}` target compressions; `P2a`: `256 × 2^{28} = 2^{36}` fresh random `(a2, a3)` probes), `P0` finds a valid fixed steps 4..15 core of the `id=351` family with tail probability `>= p_tail_LB`, and `P2` selects 32 monster cosets achieving window yield `>= EN_LB` within `76` shared `K4_Q_14` blocks. *Evidence:* Concrete existence of the `id=351` witness (verified in `r39-algebra-and-id351`), the 16 live Standard-IV 2-block good pairs across 16 distinct monster FIBs (verified in `r39-live-std-iv-pairs`), and the `P1/P3/P4` kernel check (`r39-e2e-claw-kernel`). *Limitation:* Full `2^{56}`-trial `P0` and `2^{36}`-probe `P2a` runs exceed the bounded 20-second organizer container budget and are not re-executed end-to-end inside Docker.

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`89.760853`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline** | `100% CAP_TABLES`, `cbranch256 = 1,532`, 99% t-LCBs, data-independent FAs | **`89.760853`** | `0.000` |
| `wasm.control.branch_if = 192` | Price 1-bit branches at `192` (alternative custom lowering) | `89.469` | `-0.292` |
| Mode-1 mean `p_tail` (`2^{-74.3204}`) | Use 64-rep Mode-1 point estimate instead of uniform 99% t-LCB | `89.667` | `-0.094` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail = 2^{-74.6646}` (`-0.25` bits worse than LCB) | `90.011` | `+0.250` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail = 2^{-75.4146}` (`-1.00` bit worse than LCB) | `90.761` | `+1.000` |

---

## 8. Prior Art & Lineage Attribution

This submission improves the nominal `sha256-r39-nominal-v2` birthday security reference (`128.0` bits) by `38.24` bits and builds directly on the public `sha256-r39` research lineage on `mooselumph/hashsmash-pareto/sha256`:
1. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903:** Foundational 39-step SHA-256 `k = 4` claw-and-list framework and `W_17` decoupling.
2. **`d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** The `id=351` fixed steps 4..15 core (`A4..A7, E8..E11, W12..W15`, `G16, G17`, `DELTA`) and 39-step SFS witness.
3. **`34f315ca` (`Jbenisek`), `ed3c6548` (`seshubonam`), `7178e6ba` (`soispoke`), `3a14a131` (`soispoke`):** The `K4` prefix-table methodology, `F9`-focused Stage-1 analysis, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledger structure, and multi-carrier SMC methodology.
4. **`d09c92ee` (`Jbenisek`) & `38d764c9` (`mitchuski`):** Subsequent public `hashsmash-gate-tm-v2` refinements (note: we do not adopt custom `branch_if = 192` direct components; we price every online branch in official `CAP_TABLES` at `conditional-branch256 = 1,532`).
