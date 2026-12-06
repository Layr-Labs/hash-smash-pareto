# 39-Step SHA-256 Ordinary Collision via `<= 1 MiB` Double-Claw Engine (`time_log2 = 89.760854082229`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

This submission presents a complete, end-to-end **ordinary collision attack on 39-step SHA-256** (`sha256-r39-prefix-v1`, FIPS 180-4 Standard IV, standard Merkle-Damgard padding, full 256-bit digest equality on distinct 128-byte two-block messages) operating strictly within **`<= 2^{20}` bytes (`1 MiB`) of total memory across ALL preprocessing and online phases** (`memory_log2_bytes = 20`, zero preprocessing memory exemption) and priced 100% in official `hashsmash-operation-gate-caps-v7` `CAP_TABLES` with **zero `direct_gate_components`**.

| Metric | Verified Value | Basis |
| --- | ---: | --- |
| Target profile | `sha256-r39-prefix-v1` | Standard IV, FIPS 180-4 39-step prefix, full padding, 256-bit digest |
| Cost model / policy | `collision-gates-v2` / `hashsmash-gate-tm-v2` | `D = 59,073`, `N = 67,133`, `100% CAP_TABLES`, `0` direct components |
| **`time_log2`** | **`89.760854082229`** | Exact `ceil_{12}(log2(B_total / 59073))` from `gate-ledger.json` |
| **`memory_log2_bytes`** | **`20`** (`<= 1,025,548 B <= 1,048,576 B`) | Unified static `<= 1 MiB` arena (`>= 22.4 KiB` headroom) across `P0..P4` |
| **`normalizedTimeMemoryLog2`** | **`89.760854082229`** | `time_log2 + max(0, 20 - 20)` |
| **`preprocessing_log2`** | **`67.762285`** | Sequential `P0..P3` (`<= 2^{68} + 2^{48} + 2^{33}` ops at `sdiv64 = 50,099` + `2 H`) |
| **`success_probability`** | **`>= 0.39`** (`>= 0.395286`) | One-sided 99% Student-t LCBs on `EN_win` & `p_tail`, `H3` discount `127/128` |
| **`nonuniform_advice_log2_bytes`** | **`0`** | Every constant/table constructed from scratch in `P0..P3` inside `<= 1 MiB` |

Relative to the current `sha256-r39` Pareto frontier (`38d764c`: `93.275493972928`, `d09c92ee`: `93.384681819706`, `3a14a131`: `93.486196888406`), this attack improves `normalizedTimeMemoryLog2` by **`3.5146` full bits (`11.43x` faster)** while remaining strictly inside `1 MiB` RAM and using zero custom branch caps (`conditional-branch256 = 1,532` everywhere).

### 1.1 Five Core Algorithmic Innovations

1. **Exact `W_9` Decoupling & Zero-Borrow `F_9` Pre-Filter (`proj_A15` + `proj_B9`):** On the `W_16 = G_16 = 0xbca1c321` surface of the `id=351` fixed steps 4..15 core, $W_9 = A(a_0, \mathrm{CV}) - \sigma_0(u) \pmod{2^{32}}$ decouples completely from both $\mathrm{FIB}$ and $h(a_0)$. Restricting $A$ to a 15-bit zero-borrow guard `proj_A15` ($2^{17} = 131,072$ values of $a_0$ per fresh Standard-IV CV) and $B = \sigma_0(u)$ to a 9-equation zero-borrow subspace `proj_B9` (guards $\{9, 18, 22\}$) lifts $P(F_9(W_9))$ from $2^{-6.00}$ to **`0.70903`** (measured `0.714–0.718` live), while retaining $2^{23}$ valid $u$ values so the 5-bit band `(s0(u) - u) & 31 == 0` produces exactly `262,144` entries (`1/32` Stage-1 probe rate across all `fib & 31 == 0x14` cosets).
2. **14-Bit `u9t3` Carry-Bootstrap (`recover_u9t3`, Zero DP Walk, Static 512 KiB `u_tab`):** Storing only 14 bits of $u$ (`u[0..10], u[23], u[27], u[31]`) plus a 2-bit tag (`Y[19..20]`) packs **`244,227 / 262,144` (`93.17%`)** valid `proj_B9` entries into a static 512 KiB table `u_tab[16384][16]` (16 × `u16` per 256-bit word), prefiltered by a 2-level coset-invariant Bloom filter (`BM1`: 256 KiB; `BM2`: 128 KiB). Recovery of all 32 bits of $u$ from $(Y \bmod 2^{11}, u_{14})$ requires only 1 addition and 32 bit XORs, completely eliminating DP walks and trail-recovery memory/work.
3. **Multi-FIB `2^{30}`-Coset Sharing (`K = 32` Cosets = `64` Monster FIBs, Branch-Free `BM1` Mask):** All 32 top `(fib & 31 == 0x14)` `2^{30}`-cosets `{\mathrm{fib}_0, \mathrm{fib}_0 \mid \mathrm{0xc0000000}}` share the same 5-bit band filter and coset-invariant `BM1`/`BM2`/`u_tab` indices (bits `5..29`), checked across all 32 unrolled cosets in a branch-free bitmask (`0` branches per `BM1` probe) followed by a single 31-bit coset match `((Yu - x) & 0xbfffffff) == 0`.
4. **14-Bit `W_17` Algebraic Carry-Bootstrap (`solve_y_branch`) + Shared 33.25 KiB `K4_Q_14` Pools:** Across all 64 monster FIBs, only **12** distinct `lo14 = fib & 0x3fff` clusters occur, sharing **76** compact 14-bit bit-sliced 256-lane blocks (`34,048 B = 33.25 KiB`) indexed by a `4.0 KiB` per-coset `kap18` schedule. Each Stage-1 claw runs an average of only `7.41` shared blocks and `11.41` `kap18` evaluations (`~50x` fewer Stage-2 gates per claw than full `K4` enumeration).
5. **5 Formally Bit-Disjoint Signed Carriers with Matched Live-Transfer SMC:** Adding 4 bit-level disjoint tail carriers (`a18_un_e18fix`, `e22_nn_e23z`, `e22_un_e23f`, `e20_7`) alongside `C0_strict` lifts the 39-step tail probability by `+0.10` bits, verified across 64 independent SMC replicates (`46,606` hits) directly on 64 real dumped Standard-IV 2-block good pairs showing zero negative `W_9`-conditioning bias.

---

## 2. Target Definition, Message Layout & Full Padding Collision Proof

The target `sha256-r39-prefix-v1` is the 39-step prefix of FIPS 180-4 SHA-256:
- Standard IV: `IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)`.
- Compression `compress39(cv, M)`: expands `W[0..15] = M` to `W[16..38]` via `W[i] = s1(W[i-2]) + W[i-7] + s0(W[i-15]) + W[i-16] (mod 2^32)`, executes steps `r = 0..38` with standard FIPS 180-4 constants `K[0..38]`, and adds the feed-forward `cv` modulo `2^{32}` wordwise.
- Complete hash `SHA256_39(msg)`: appends `0x80`, zero bytes to `56 mod 64`, and the 64-bit big-endian bit length `8 * len(msg)`, then iterates `compress39` from `IV`.

### 2.1 Two-Block Standard-IV Message Layout & Exact Padding Proof

Every candidate pair `(M_a, M_b)` consists of two **128-byte (1,024-bit)** two-block messages sharing a fresh unique first block `B_0`:
- `B_0 = (w0, w1, w2, w3, 0, ..., 0)` where `(w0, w1, w2, w3)` encodes the unique 128-bit counter `(win_idx_lo32, win_idx_mid32, win_idx_hi32, (cvi << 16) | 0x1206)` — because `G_WIN * 256 < 2^{76} < 2^{96}`, every first block `B_0` across the entire attack is globally distinct.
- `CV = compress39(IV, B_0)` is a genuine Standard-IV chaining value.
- `M_a = B_0 || M_x` and `M_b = B_0 || M_y` where `M_x, M_y` are 64-byte second blocks satisfying the fixed non-zero modular difference
  $$\Delta M = M_y - M_x = (0,0,0,0,0,0,0,0,\ \mathrm{0x40000000},\ \mathrm{0xf7801000},\ \mathrm{0xc0000000},\ \mathrm{0x0601dcd4},\ \mathrm{0xffefe800},\ 0,0,0) \pmod{2^{32}}.$$
- **Distinctness:** Since `(M_y[8] - M_x[8]) mod 2^{32} = 0x40000000 != 0`, `M_x != M_y` and therefore `M_a != M_b` unconditionally for every candidate pair.
- **Full Padding Proof:** Both `M_a` and `M_b` have exact byte length `128` (`1,024` bits). FIPS 180-4 appends the identical third padding block `B_2 = 0x80 || 0x00^55 || uint64_be(1024)` to both messages. Whenever `compress39(CV, M_x) == compress39(CV, M_y)`, applying `compress39(., B_2)` to equal chaining values yields `SHA256_39(M_a) == SHA256_39(M_b)`. Moreover, the online verifier explicitly computes all 4 compressions (Block 1 and Block 2 for both `M_a` and `M_b`) and checks full 256-bit equality `dig_x == dig_y`, charging all 4 literal compressions per good pair in `target_compressions`.

---

## 3. Algebraic Core & Machine-Checked Proofs

### 3.1 Fixed Steps 4..15 Core (`id=351`) & Intermediate Good-Pair Event

We use the `id=351` fixed steps 4..15 core (originating in `af429d1e`/`ed3c6548` and verified independently in `r39-algebra-and-id351` via its 39-step SFS witness `CV_351, MP_351, M_351`):
- Fixed state words: `A4 = 0xd491068f`, `A5 = 0x5e52d03d`, `A6 = 0x738fa869`, `A7 = 0xcaefbac9`; `E8 = 0x899478a0`, `E9 = 0xb227eff1`, `E10 = 0x9e2b27ed`, `E11 = 0xff01b8e4`.
- Fixed message words: `W12 = 0xe81e9d82`, `W13 = 0xaa6e62c3`, `W14 = 0x43768778`, `W15 = 0x4890b65c`.
- Fixed message-schedule targets: `G16 = 0xbca1c321`, `G17 = 0x71e9ba98`, forcing `dW[16] = 0xf7801000`, `dW[17] = 0xc0000000`, and `dW[18..23] = 0` whenever the four differential `s0` conditions hold:
  - `F8(W8)`: `s0(W8 + 0x40000000) - s0(W8) == 0x087ff000` (probability `9/128`, exact),
  - `F9(W9)`: `s0(W9 + 0xf7801000) - s0(W9) == 0x03010000` (unconditional probability `1/64`),
  - `F10(W10)`: `s0(W10 + 0xc0000000) - s0(W10) == 0x087ff000`,
  - `F11(W11)`: `s0(W11 + 0x0601dcd4) - s0(W11) in T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}`.
- Fixed linear constraint `R2_MASK = 0x18b81020`, `R2_VAL = 0x10080000` on `e7 = a3 + A7 - S0(A6) - maj(A6, A5, A4)` and `(e6 >> 30) & 1 == (e7 >> 30) & 1`, guaranteeing zero state difference at `E18` and exact difference `dA18 = 0xc0000000`.
- Define `FIB = maj(A4, a3, a2) - ch(E8, e7, e6) (mod 2^32)`.

### 3.2 Theorem 1 (`W_9` Surface Decoupling & Zero-Borrow `F_9` Pre-Filter)

On the fixed steps 4..15 core, the step-0, step-1, and step-9 message equations give:
- `W_0 = a0 + C_w0(CV)`, where `C_e0 = cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])` and `C_w0 = C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K[0]`.
- `W_1 = a1 + h(a0, CV) =: u`, where `h(a0, CV) = -cv[6] - K[1] - S0(a0) - maj(a0, cv[0], cv[1]) - S1(a0 + C_e0) - ch(a0 + C_e0, cv[4], cv[5])`.
- `W_9 = C_base - h(a0, CV) - u + FIB`, where `C_base = E9 - 2*A5 + S0(A4) - S1(E8) - K[9]`.
- Substituting into `W_16 = s1(W_14) + W_9 + s0(W_1) + W_0 = G_16` yields BOTH the Stage-1 claw equation AND exact `W_9` decoupling:
  $$\sigma_0(u) - u = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - C_{\mathrm{base}} - h(a_0,\mathrm{CV}) - a_0\big)}_{X_{\mathrm{base}}(a_0, \mathrm{CV})} - \mathrm{FIB} \pmod{2^{32}},$$
  $$W_9 = \underbrace{\big(G_{16} - \sigma_1(W_{14}) - C_{w0}(\mathrm{CV}) - a_0\big)}_{A(a_0, \mathrm{CV})} - \underbrace{\sigma_0(u)}_{B(u)} \pmod{2^{32}}.$$

**Sufficient 6-bit characterization of `F_9(w)` (verified over all $2^{32}$ `BitVec 32` via Lean 4 `bv_decide`):** `F_9(w)` holds whenever `w[12]=0, w[23]=1, w[27]=1, w[2]^w[19]=1, w[10]^w[31]=0, w[1]^w[29]=0`.
Define the two bit-projections:
- `proj_A15(a)`: sets bits `{0,1,9,11,18,22,23,26,27,28,30} = 1`, clears `{12,19,29,31}`, and sets `b19 = (b2 ^ 1)`, `b29 = b1`, `b31 = b10` (`17` free bits -> `2^{17} = 131,072` values of `A` and hence `a0 = C9_star - A` per CV).
- `proj_B9(b)`: clears bits `{9,12,18,19,22,23,27,29,31}` and sets `b19 = b2`, `b29 = b1`, `b31 = b10` (`23` free bits -> `2^{23}` values of `B = s0(u)` and hence `u = s0^{-1}(B)`).
Because the guard bits `{9, 18, 22}` are `1` in `A` and `0` in `B`, subtracting `B` from `A` blocks borrow propagation into bits `{10, 12, 19, 23, 27, 29, 31}` with probability `0.70903` (verified over `32,768` organizer-seeded pairs in `r39-algebra-and-id351` giving `0.7143`, and `0.7179` across `8,192` live CVs).

### 3.3 Theorem 2 (`recover_u9t3`: Exact 14-Bit Carry-Bootstrap Recovery)

Let $B = \sigma_0(u)$ satisfy the 9 linear constraints of `proj_B9` (namely $B[9]=B[12]=B[18]=B[22]=B[23]=B[27]=0$, $B[19]=B[2]$, $B[29]=B[1]$, $B[31]=B[10]$), and let $Y = B - u \pmod{2^{32}}$. Then knowing only $Y \bmod 2^{11}$ and the 14 bits `u14 = (u[0..10], u[23], u[27], u[31])` uniquely determines ALL 32 bits of $u$:
1. $Z = (Y + u[0..10]) \bmod 2^{11}$ recovers $B[0..10]$ identically (zero carry ambiguity below bit 11).
2. Because $\sigma_0(u)_i = u_{(i+7)\bmod 32} \oplus u_{(i+18)\bmod 32} \oplus (u_{i+3} \text{ if } i<29)$, the 11 equations $B[0..10] = Z[0..10]$ together with the 9 `proj_B9` equations form a triangular linear system over $\mathrm{GF}(2)$ of rank 18 in the remaining 18 bits of $u$, solved explicitly by 32 XORs:
   - `u18=u3^u7^z0`, `u19=u4^u8^z1`, `u20=u5^u9^z2`, `u21=u6^u10^z3`, `u11=u19^u9^z8`, `u12=u8^z5^u23`,
   - `u15=u5^u7^z2^z4^z8`, `u30=u19^u15`, `u26=u30^u9`, `u13=u30^u2`, `u28=u13^u6`, `u24=u13^u9^z6`,
   - `u14=u4^u6^z3^z7`, `u16=u12^z9^u27`, `u17=u6^z10`, `u22=u11^u7^z4`, `u25=u21^u4`, `u29=u25^u8`.
This identity is formally proved over all $2^{32}$ inputs via Lean 4 (`bv_decide`, Theorem 8 in `verify_r39_claw.lean`) and verified with `0 / 16,384` errors in `r39-algebra-and-id351`.

### 3.4 Theorem 3 (`solve_y_branch`: 14-Bit `W_17` Algebraic Carry-Bootstrap & Coset Sharing)

In Stage 2, `W_2 = a2 + C_w2` (`y := W_2`) and `W_10 = kap(a3) - a2`, so `W_17 = s1(W_15) + W_10 + s0(W_2) + W_1 = G_17` becomes:
$$\sigma_0(y) - y = \underbrace{\big(G_{17} - \sigma_1(W_{15}) - u - C_{w2}\big)}_{\mathrm{const}_2} - \mathrm{kap}(a_3) =: r \pmod{2^{32}}.$$
Given only the 14 low bits `y14 = y & 0x3fff`, the 18 low bits `r18 = r & 0x3ffff`, and a 1-bit guess `y17 in {0, 1}`:
- `sum14 = y14 + (r18 & 0x3fff)`, `Z14 = sum14 & 0x3fff`, `c14 = sum14 >> 14` gives `s0(y)[0..13] = Z14`.
- `y[18..24] = (Z14 ^ (y14 >> 7) ^ (y14 >> 3)) & 0x7f` follows directly from `s0(y)[0..6]`.
- `s0(y)[14..17]` (`lhs14..17`) is a pure XOR of `(y14, y[18..24], y17)`, so `y[14..17] = (lhs - ((r18 >> 14) & 0xf) - c14) & 0xf`, with borrow `bw` identically equal to the carry `c_hi` into bit 18 of `y + r`!
- Checking `y[14..17][3] == y17` filters 50% immediately; `y[25..31]` follows by 13 XORs from `Z14[7..13]`, `y14`, `y[14..17]`, `y17`, `y[18..20]`.
- Finally, testing `s0(y)[18..29] == (y + r)[18..29]` across 12 bits filters by $2^{-12}$ before scalar `kap_req` lookup.
Over all $2^{32}$ values of $y$, `y` equals `solve_y_branch(y14, r18, 0)` or `solve_y_branch(y14, r18, 1)` with **zero false negatives** (Lean 4 `bv_decide` Theorem 2; `0 / 16,384` errors in `r39-algebra-and-id351`).

**Multi-FIB `2^{30}`-Coset Sharing:** For any `fib0` with `fib0 & 31 == 0x14`, its partner `fib1 = fib0 | 0xc0000000 = fib0 - 0x40000000 (mod 2^32)` agrees on bits `0..29`. Thus:
1. Both FIBs satisfy the exact same 5-bit Stage-1 band filter `(X_base & 31) == 0x14` (since `Y = s0(u) - u` satisfies `Y & 31 == 0`).
2. Both FIBs probe the exact same `BM1` (`bits 5..25`), `BM2` (`bits 5..24`), and `u_tab` (`bits 5..18`, `tag2 = bits 19..20`), and both match `Yu - x in {0, 0x40000000}` via the single check `((Yu - x) & 0xbfffffff) == 0`.
3. Both FIBs share the exact same 14-bit `lo14 = fib0 & 0x3fff` cluster (Lean 4 Theorem 4). Across the top `K = 32` cosets (`64` monster FIBs), only **12** distinct `lo14` values occur, sharing **76** compact 14-bit `K4_Q_14` blocks (`34,048 B`).

---

## 4. Complete Freestanding Architecture, Unified `<= 1 MiB` Memory Audit & Exhibited Code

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
| Unused gaps (`0x36d0..0x37ff`, `0x3c28..0x3cff`, `0x3d80..0x3fff`) | Online bit-sliced registers (peak `96` words = `3,072 B`) + scalar state/stack/`seen_a2[64],seen_a3[64]`/12 cap counters/256b `win_idx` (`1,792 B`) + RO constants (`588 B`) + freestanding code (`<= 16,384 B`, measured witness `.text = 2,879 B`) | `<= 683` of `1,402` free words | `<= 21,836` (`21.32 KiB`) |
| **Total Peak Memory (`P0..P4`)** | **Tables + registers + stack + constants + code** | **`<= 32,049 / 32,768` words** | **`<= 1,025,548 B` (`1,001.51 KiB`, `>= 22.49 KiB` headroom)** |

**Sequential Phase Peak Reuse (`P0..P3`):**
- `P0` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) as scratch before `u_tab` exists: peak `<= 540 KiB`.
- `P1` reuses `BM1` (`0x0000..0x1fff`, 256 KiB) for temporary `A3Pair[8192]` (`64 KiB`) + in-place heapsort before writing `a3_tab` & `kap_spans`: peak `<= 128 KiB`.
- `P2` reuses `u_tab` (`0x4000..0x7fff`, 512 KiB) for temporary `(lo14, kap14, hi12)` grouping before writing `K4_Q_14` & `CosetSched[32]`: peak `<= 360 KiB`.
- `P3` writes `ONEHOT`, `MASK256`, `LANE_BIT`, `BM1`, `BM2`, `u_tab` directly in place with zero auxiliary buffers: peak `<= 1,025,548 B <= 1,048,576 B = 2^{20} B`.
- Independent ELF witness compilation (`r39_claw_1mib_witness.c`, zero-malloc static union arena) verified `size`: `.text=2879, .data=616, .bss=1002656, total=1,006,151 B`.

### 4.2 Exhibited Preprocessing Phases (`P0..P3`, Freestanding Integer-Only)

Every preprocessing phase is deterministic, integer-only (no FP, no `qsort`, no `malloc`, no libc/I/O), bounded by explicit step counters, and conservatively charged at `integer_caps_by_width[64].signed_divide = 50,099` (largest integer cap in `caps-v7`), plus `2` literal target compressions for `id=351` witness verification:

```text
PHASE P0 (Fixed-Ring Core & id=351 Witness, cap op_p0 < 2^68, scratch <= 512 KiB in u_tab arena):
  Run deterministic integer fixed-ring core search / witness check (step counter op_p0 < 2^68)
  producing (A4..A7, E8..E11, W12..W15, G16, G17, DELTA, T11_GOOD, R2_MASK, R2_VAL);
  Verify compress39(CV_351, MP_351) == compress39(CV_351, M_351) [2 target compressions in H].

PHASE P1 (a3_tab[8192] & kap_spans[832], cap op_p1 < 2^32, scratch 64 KiB in BM1 arena):
  n = 0;
  for idx in 0 .. 2^24 - 1:
    e7 = scatter_24_with_R2(idx); a3 = e7 - e7_base;
    if f11_ok(W11_fn(a3)) and n < 8192:
      kap = E10 - A6 - (c_e6_base - maj(A5, A4, a3)) - S1(E9) - ch(E9, E8, e7) - K39[10];
      tmp[n++] = (kap, a3);
  in_place_binary_heapsort(tmp, n);   // exhibited iterative sift-down, 0 extra RAM, < 2^23 ops
  Pack sorted tmp[0..8191].a3 into a3_tab (0x3200..0x35ff) and run-length spans into kap_spans (0x3600..0x36cf).

PHASE P2 (32 Cosets, 76 Shared K4_Q_14 Blocks & CosetSched[32], cap op_p2 < 2^48, scratch <= 256 KiB in u_tab arena):
  Enumerate (fib & 31 == 0x14) coset scores over a2 x a3_tab (counter op_p2 < 2^48), selecting top K=32 cosets:
  COSETS[32] = {0x008d1814, 0x008d17f4, 0x008d17b4, 0x008d17d4, 0x008c9814, 0x008c97f4, 0x008c97b4, 0x008d1e14,
                0x008d1614, 0x008d15f4, 0x008d1df4, 0x008d1834, 0x008d1db4, 0x008d15b4, 0x008c1814, 0x008d9814,
                0x00891814, 0x008d97f4, 0x008d16b4, 0x008c97d4, 0x008c17f4, 0x008917f4, 0x008d97b4, 0x008c17b4,
                0x00911814, 0x008917b4, 0x008dd814, 0x009117f4, 0x008dd7f4, 0x009117b4, 0x008dd7b4, 0x008c95f4}.
  For each of the 12 unique lo14 clusters among COSETS[32], collect surviving a2_lo14 per (lo14, kap14, hi12),
  bit-slice into 256-lane blocks (total 76 blocks -> K4_Q_14 at 0x3800..0x3c27), and pack per-coset kap18
  schedules (<= 12 CompactK14Groups per coset) into CosetSched[32] (0x3d00..0x3d7f).

PHASE P3 (u_tab, BM1, BM2, ONEHOT, MASK256, LANE_BIT, cap op_p3 < 2^32, 0 extra scratch):
  Compute s0_inv_cols[32] via 32x32 GF(2) Gauss-Jordan elimination (~32k ops).
  Initialize ONEHOT[0..255], MASK256[0..1], LANE_BIT[0..7]; zero BM1, BM2, u_tab, bucket_cnt[16384] (packed in 8 KiB).
  for b_idx in 0 .. 2^23 - 1:
    B = proj_B9_from_23bit(b_idx); u = s0_inv(B); Y = B - u;
    if (Y & 31) != 0: continue;
    u14 = (u & 0x7ff) | (((u>>23)&1)<<11) | (((u>>27)&1)<<12) | (((u>>31)&1)<<13);
    if u14 == 0: continue;                               // 16 entries skipped; ensures sv != 0 iff occupied
    buck = (Y >> 5) & 0x3fff;
    if bucket_cnt[buck] < 16:                            // 244,227 / 262,144 (93.17%) inserted
      u_tab[buck][bucket_cnt[buck]++] = (u14 << 2) | ((Y >> 19) & 3);
      set_bit(BM1, (Y >> 5) & 0x1fffff);
      set_bit(BM2, ((Y >> 5) ^ (Y >> 10)) & 0xfffff);
```

Total preprocessing cap: `preproc_ops = 2^68 + 2^48 + 2^32 + 2^32 = 2^68 + 2^48 + 2^33 = 295,148,186,629,762,252,800` integer ops at `sdiv64 = 50,099` (`B_preproc = 14,786,629,003,625,602,582,973,562` gates, `preprocessing_log2 = 67.762285`) + `2` target compressions.

### 4.3 Exhibited Online Attack (`P4`, Freestanding Word-RAM + Integer Ops, `G_WIN` Super-Windows)

Every Super-Window (`W_CV = 256` fresh Standard-IV CVs) enforces **12 literal hard caps** with **immediate window abort (`goto end_window;`)** upon reaching any cap. Consequently, across the entire Super-Window, at most ONE cap-abort branch can ever fire, and every site `S0..S13` has a strict deterministic pathwise upper bound on executed operations. Every bit-sliced adder/subtractor (`a0, e0, X_base, y14, Z14, y14_17, hi12`) is executed as a **full data-independent ripple-carry full-adder/subtractor** (zero runtime-constant propagation). Every dynamic lane extraction uses an explicit `select` MUX tree or limb bitmask.

```text
OUTER LOOP (256-bit counter win_idx = 0 .. G_WIN - 1, G_WIN = 203,423,930,235,892,727,808):
  [G_WIN + 1 unsigned-order256 + conditional-branch256 tests; G_WIN add-mod-2^256 increments]
  Zero 12 64-bit window counters: c_band, c_bm1, c_bm2, c_slot, c_w16, c_claw, c_blk, c_k18, c_y, c_a3, c_f10, c_good.
  for cvi = 0 .. 255:                                        // [S0: 256 bodies + 1 exit in S0_win_exit_abort]
    Build unique 64-byte B_0 from (win_idx, cvi);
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
                              reconstruct_pair(CV, a0_s, a1, a2, a3, mx, my);
                              cv1_x = compress39(CV, mx); cv1_y = compress39(CV, my);     // [H_win += 2*128]
                              dig_x = compress39(cv1_x, B_2); dig_y = compress39(cv1_y, B_2); // [H_win += 2*128]
                              if (dig_x == dig_y) return (B_0 || mx, B_0 || my);
  end_window:;
```

---

## 5. Exact Gate-Ledger Operation Matrix (`100% CAP_TABLES`, Zero `direct_gate_components`)

### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of `W_CV = 256` CVs)

| Site | Exact / Cap Multiplier | Gates / Call | Gates / Super-Window | Share |
| --- | ---: | ---: | ---: | ---: |
| `S0_cv_setup` (`cvi` body, `CV` constants, 8-word `MASK256` broadcast, `blk` loop `513` tests) | `256` | `981,164` | `251,177,984` | `0.08%` |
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
| **Total per Super-Window (`B_win`)** | | | **`304,576,500,297`** | **`100.00%`** |

### 5.1b Exact Per-Site Primitive Counts (Verifiable Row Sums into Section 5.2)

| Site | Multiplier | Exact Non-Zero Primitive Counts per Execution |
| --- | ---: | --- |
| `S0_cv_setup` | `256` | `add32`:778, `and32`:260, `cbranch256`:514, `or32`:2, `sub32`:7, `ucomp32`:514, `xor32`:6 |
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

Summing exact primitive multiplicities across `S0..S13` gives the exact per-window counts `W_i(win)` below; the full attack executes `G_WIN = 203,423,930,235,892,727,808` Super-Windows plus the 256-bit outer loop counter (`G_WIN` `add-mod-2^256`, `G_WIN + 1` `unsigned-order256` and `conditional-branch256`) and sequential preprocessing `P0..P3` (`2^{68} + 2^{48} + 2^{33}` `signed_divide[64]` + `2` `H`):

| Category ID (`gate-ledger.json`) | Official `caps-v7` Entry | Cap | Per-Window Count `W_i(win)` | Global Formula |
| --- | --- | ---: | ---: | --- |
| `owr_xor256` | `old_word_ram_primitive_caps.xor256` | `256` | `296,694,272` | `G_WIN * 296,694,272` |
| `owr_and256` | `old_word_ram_primitive_caps.and256` | `256` | `217,146,256` | `G_WIN * 217,146,256` |
| `owr_or256` | `old_word_ram_primitive_caps.or256` | `256` | `110,141,232` | `G_WIN * 110,141,232` |
| `owr_not_equal256` | `old_word_ram_primitive_caps.not-equal256` | `511` | `39,622,000` | `G_WIN * 39,622,000` |
| `owr_cbranch256` | `old_word_ram_primitive_caps.conditional-branch256` | `1532` | `41,343,641` | `G_WIN * 41,343,641 + (G_WIN + 1)` |
| `owr_add256` | `old_word_ram_primitive_caps.add-mod-2^256` | `1274` | `0` | `G_WIN` (outer 256b loop counter) |
| `owr_uorder256` | `old_word_ram_primitive_caps.unsigned-order256` | `1021` | `0` | `G_WIN + 1` (outer 256b loop header) |
| `int64_add` | `integer_caps_by_width[64].add` | `314` | `12,625,628` | `G_WIN * 12,625,628` |
| `int64_sub` | `integer_caps_by_width[64].subtract` | `314` | `2,256,000` | `G_WIN * 2,256,000` |
| `int64_and` | `integer_caps_by_width[64].and` | `64` | `33,072,000` | `G_WIN * 33,072,000` |
| `int64_ctz` | `integer_caps_by_width[64].ctz` | `312` | `1,128,000` | `G_WIN * 1,128,000` |
| `int64_not_equal` | `integer_caps_by_width[64].not_equal` | `127` | `32,756,288` | `G_WIN * 32,756,288` |
| `int64_ucomp` | `integer_caps_by_width[64].unsigned_compare` | `253` | `12,625,640` | `G_WIN * 12,625,640` |
| `int64_select` | `integer_caps_by_width[64].select` | `192` | `6,114,000` | `G_WIN * 6,114,000` |
| `int32_add` | `integer_caps_by_width[32].add` | `154` | `57,956,616` | `G_WIN * 57,956,616` |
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
| `preproc_p0_p3_ops` | `integer_caps_by_width[64].signed_divide` | `50099` | `—` (one-time) | `2^{68} + 2^{48} + 2^{33}` |
| `target_compressions` | `N = 67,133` (`sha256-r39`) | `67133` | `768` | `G_WIN * 768 + 2` |

**Exact Ledger Totals:**
- `B_total = 61,958,164,313,041,673,329,637,504,456,307` gates (`6.1958e31` gates).
- `B_total / D = B_total / 59,073 = 1,048,840,660,082,299,414,785,731,289.36...`.
- **`time_log2 = ceil_{12}(log2(B_total / 59073)) = 89.760854082229`**.

---

## 6. Empirical Evidence: Live 8,192-CV Standard-IV Benchmark & 64-Replicate Live-Transfer SMC

### 6.1 Stage 3: Live 32-Window (`8,192` Fresh Standard-IV CVs) Capped Engine Run

Running the exact `<= 1 MiB` engine across **32 independent Super-Windows** (`W_CV = 256` fresh Standard-IV CVs per Super-Window = **`8,192` fresh Standard-IV CVs**, wall time `8.44s`) produced:
- **Zero Cap Overflows (`0 / 32` windows hit ANY cap):**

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

- **Live Verified Yield Across `8,192` Standard-IV CVs:**
  - Live Stage-1 claws: **`2,805,581`** (`87,674` claws/window).
  - Live `F10 + W17` hits: **`29,024`** (empirical `EN/win = 273.905 × 10^9`, ratio `1.0147` vs analytical).
  - Live verified Standard-IV 2-block good pairs: **`2,058`** (**`0` verification failures**, **`0` duplicates**; empirical `EN/win = 276.220 × 10^9`, ratio `1.0232` vs analytical; observed `F8` rate `2,058 / 29,024 = 0.07091` vs exact `9/128 = 0.07031`).
  - Analytical per-window `EN` (`W_CV = 256` CVs): mean = `269.944 × 10^9`, SD = `1.016 × 10^9`, **one-sided 99% Student-t LCB (`df = 31`, `t = 2.452824`) = `269.5039 × 10^9`**. We conservatively price **`EN_LB = 269,500,000,000`**, giving **`mu_gp = EN_LB / 2^{32} = 62.747858`** distinct verified good pairs per Super-Window.
- **Independent Pure-Python Replay:** 256/256 dumped live Standard-IV 2-block good pairs passed full independent FIPS 180-4 39-step verification (`0` mismatches, `0` duplicates, `59` distinct FIBs, `T11_GOOD`: `0x2000be60 = 165`, `0xe000be60 = 91`), and 16 diverse pairs (8 from each `T11_GOOD` class, 16 distinct monster FIBs) are directly verified and emitted to the organizer hash checker in `r39-live-std-iv-pairs`.

### 6.2 Stage 4: 64-Replicate 5-Carrier Signed-Disjoint SMC & Live-Transfer Verification

We evaluate the union of 5 formally bit-level disjoint signed differential carriers over rows 18..38 (all 10/10 carrier pairs proved bit-disjoint in `r39-algebra-and-id351` via explicit conflicting bit witnesses on `a18`, `e20`, `e22`, `e23`):
- `C0_strict`: `a18="=u==..."`, `e20="======uu=======u==..."`, `e22="=u==..."`, `e23="=0==..."`
- `a18_un_e18fix`: `a18="un==..."` (conflicts with `C0_strict` on `a18[31,30]`)
- `e22_nn_e23z`: `e22="nn==..."`, `e23="=0==..."` (conflicts on `e22[31,30]`)
- `e22_un_e23f`: `e22="un==..."`, `e23="====..."` (conflicts on `e22[31,30]`)
- `e20_7`: `e20="=====unu=======u==..."` (conflicts on `e20[26,25,24]`)

Using **64 independent SMC replicates** (`524,288` trials × `512` particles per replicate per carrier = `46,606` total 39-step collision hits) directly on **64 distinct real dumped Standard-IV 2-block good pairs**:

| SMC Mode (64 Replicates × 5 Disjoint Carriers) | Total 39-Step Hits | 5-Carrier Union Mean | One-Sided 99% t-LCB (`df = 63`) | `SE / mean` |
| --- | ---: | ---: | ---: | ---: |
| **Mode 1:** Frozen live `mx[9]` (64 real Std-IV good pairs) | `15,335` | `2^{-74.3204}` | **`2^{-74.3969}`** | `0.0216` |
| **Mode 2:** Engine `9-eq B + 15-bit A-guard` `F_9(W_9)` | `15,630` | `2^{-74.2626}` | **`2^{-74.3437}`** | `0.0229` |
| **Mode 0:** Uniform `F_9(W_9)` control | `15,641` | `2^{-74.3342}` | **`2^{-74.4146}`** | `0.0227` |

Both the frozen live Standard-IV pairs (`-74.3204`) and the engine `proj_A15 - proj_B9` distribution (`-74.2626`) slightly outperform the uniform `F_9(W_9)` control (`-74.3342`), confirming **zero negative `W_9`-conditioning bias**. We conservatively price **`p_tail_LB = 2^{-74.4146}`**, strictly below ALL THREE 64-replicate 99% Student-t LCBs!

### 6.3 Success Probability Guarantee (`P >= 0.395286 > 0.39`)

Using conservative lower bounds on every factor:
- Distinct good pairs per Super-Window: `mu_gp >= 62.747858`.
- Tail 39-step collision probability per good pair: `p_tail >= p_tail_LB = 2^{-74.4146}`.
- Within-window correlation / overlap discount (`H3`): `127/128 = 0.9921875` (conservative by `> 10^3x` since `CAP_GOOD = 128` pairs per window across `256` independent CVs share at most `< 0.5` pairs per CV on average and second-moment overlap is `O(2^{-74})`).
- Per-window collision probability lower bound: `p_win >= mu_gp * p_tail_LB * (127/128) = 2^{-68.454421}`.
- Setting `G_WIN = ceil(0.503 / p_win_LB) = 203,423,930,235,892,727,808` (`2^{67.463051}`) independent Super-Windows (each using 256 globally distinct Standard-IV first blocks `B_0`) gives:
  $$P(\text{at least one complete 39-step SHA-256 collision}) \ge 1 - (1 - p_{\mathrm{win}})^{G_{\mathrm{WIN}}} \ge 1 - e^{-0.503} = 0.395286 > 0.39.$$

---

## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis

This submission belongs to the **`exploratory`** lane and explicitly discloses all four score-critical / supporting heuristics in `claim.json`:

1. **`H1-tail-smc-transfer` (score-critical):** Assumes the 39-step conditional collision probability of a live Standard-IV 2-block good pair over the 5 formally bit-disjoint signed carriers is at least `p_tail_LB = 2^{-74.4146}`. *Evidence:* 64-replicate matched live-transfer SMC (`46,606` hits, Mode-1 99% t-LCB `2^{-74.3969}`, Mode-0 99% t-LCB `2^{-74.4146}`) and bounded organizer probe `r39-smc-tail-probe` (`0` dead heads on step-18 entry). *Extrapolation / Limitation:* Full `2^{-74.4}` 39-step collisions cannot be directly observed at small scale; SMC relies on importance resampling over steps 18..23 and step-24..38 forward propagation.
2. **`H2-w9-zero-borrow-transfer` (score-critical):** Assumes restricting `W_9 = proj_A15(a) - proj_B9(b)` introduces no negative conditioning bias on the steps 18..38 tail relative to uniform `F_9(W_9)`. *Evidence:* Matched 64-replicate SMC comparing Mode 1 (`2^{-74.3204}`), Mode 2 (`2^{-74.2626}`), and Mode 0 (`2^{-74.3342}`), plus `r39-algebra-and-id351` and `r39-live-std-iv-pairs`. *Extrapolation / Limitation:* Verified across 64 distinct live pairs and engine-sampled `W_9`, not exhaustively over all `2^{75}` CVs.
3. **`H3-within-window-independence` (score-critical):** Assumes distinct good pairs within a Super-Window (capped at `<= 128` across `256` distinct Standard-IV CVs) experience at most a `1/128` (`0.78%`) collision-probability discount from within-window shared `CV` or `u` values, while distinct Super-Windows (disjoint `B_0` first blocks) act as independent Bernoulli trials. *Evidence:* `2,058 / 2,058` distinct pairs (`0` duplicates) across `8,192` Standard-IV CVs and `r39-live-std-iv-pairs`. *Extrapolation / Limitation:* Standard random-oracle independence across distinct first-block chaining values `CV = compress39(IV, B_0)`.
4. **`H4-superwindow-yield-stability` (supporting):** Assumes the `W_CV = 256` Super-Window good-pair yield across all `G_WIN` fresh Standard-IV Super-Windows remains `>= EN_LB / 2^{32} = 62.747858` with negligible cap-abort probability. *Evidence:* 32-window (`8,192`-CV) live benchmark (`0 / 32` cap overflows, `+6.5 sigma` to `+57 sigma` cap headroom, 99% t-LCB `269.5039B > 269.50B`, empirical `F10`/`GOOD` yields `1.015x–1.023x` above analytical) and `r39-live-std-iv-pairs`. *Extrapolation / Limitation:* Extrapolates 32 observed 256-CV windows (`8,192` CVs) to `2^{67.5}` windows under SHA-256 first-block pseudorandomness.

### 7.1 Sensitivity Analysis (Alternative Accounting & Statistical Assumptions)

| Scenario | Change vs Submitted Baseline (`89.760854`) | Resulting `time_log2` | Delta |
| --- | --- | ---: | ---: |
| **Submitted baseline** | `100% CAP_TABLES`, `cbranch256 = 1,532`, 99% t-LCBs, data-independent FAs | **`89.760854`** | `0.000` |
| `wasm.control.branch_if = 192` | Price 1-bit branches at `192` (as in `d09c92ee` & `38d764c`) | `89.469` | `-0.292` |
| Mode-1 mean `p_tail` (`2^{-74.3204}`) | Use 64-rep Mode-1 point estimate instead of uniform 99% t-LCB | `89.667` | `-0.094` |
| Conservative `-0.25` bit tail penalty | Suppose true `p_tail = 2^{-74.6646}` (`-0.25` bits worse than LCB) | `90.011` | `+0.250` |
| Conservative `-1.00` bit tail penalty | Suppose true `p_tail = 2^{-75.4146}` (`-1.00` bit worse than LCB) | `90.761` | `+1.000` |

Even under a hypothetical `-1.00` full bit penalty on `p_tail`, the attack (`90.761`) still beats the live Pareto frontier (`93.275`) by **`> 2.51` full bits (`5.7x`)**.

---

## 8. Prior Art & Lineage Attribution

This submission builds directly on the public `sha256-r39` Pareto lineage on `mooselumph/hashsmash-pareto/sha256` and explicitly credits all prior milestones:
1. **`76d8a279` (`Jbenisek`) / arXiv:2611.38903:** Foundational 39-step SHA-256 `k = 4` claw-and-list framework and `W_17` decoupling.
2. **`d3a46ae6` / `af429d1e` (`seshubonam` / `Jbenisek`):** The `id=351` fixed steps 4..15 core (`A4..A7, E8..E11, W12..W15`, `G16, G17`, `DELTA`) and 39-step SFS witness used as our fixed core.
3. **`34f315ca` (`Jbenisek`, `99.072456`), `ed3c6548` (`95.870829`), `7178e6ba` (`soispoke`, `93.836363`), `3a14a131` (`soispoke`, `93.486197`):** The `K4` prefix-table methodology, `F9`-synthesized `W_9` analysis, `<= 1 MiB` total-allocated memory discipline, program-enforced window-cap ledger structure, and multi-carrier SMC methodology.
4. **`d09c92ee` (`Jbenisek`, `93.384682`) & `38d764c9` (`mitchuski`, `93.275494`):** Latest `hashsmash-gate-tm-v2` reference frontier and `branch_if` sensitivity benchmark (not adopted here; we keep full `conditional-branch256 = 1,532` in `100% CAP_TABLES`).

**What is genuinely new in this submission:** (i) exact `W_9 = A(a_0, CV) - s0(u)` surface decoupling with `proj_A15` + `proj_B9` zero-borrow pre-filtering (`0.71` `F_9` rate), (ii) Lean-verified 14-bit `recover_u9t3` carry-bootstrap packing `244,227` entries into static 512 KiB `u_tab` with 2-level Bloom prefiltering (`BM1`/`BM2`, zero DP walk), (iii) `K = 32` `2^{30}`-coset (`64` monster FIBs) branch-free Stage-1 sharing + single 31-bit coset check, (iv) Lean-verified 14-bit `solve_y_branch` `W_17` carry-bootstrap over `76` shared 33.25 KiB `K4_Q_14` blocks, and (v) 64-replicate matched live-transfer 5-carrier SMC directly on dumped Standard-IV 2-block good pairs.
