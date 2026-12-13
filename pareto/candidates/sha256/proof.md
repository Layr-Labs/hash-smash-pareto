# v3 parent legacy-unit row (superseded for pricing by the gate ledger, Section G; history 74e0103f u22q9 row was 93.772276752455 and history u22q11 was 93.384612876374, superseded by G.42 u22q12): registered points - 90.656017

The legacy-unit v3 parent row priced the registered points R, EN, p_tail 2^-74.3632592, ESW1, MU_D, EPS_KEY 3/368,640, PI_BAR and Q4 (claim restrictions list them). It is history only: the gate ledger (Section G) and the r1 row of the final section control.

(v3 parent, legacy-unit row; superseded for pricing by the gate ledger, Section G) Exact row: BW 12,368,300,927,561,698,411,574, raw log2(N/2812) rounded up to 90.656017 (history).

# Historical fallback rows (omitted)

The parent's two S6uv fallback rows (the conservative EPS_KEY derivative and the bound-priced generated row, both `N=5528562628845526608983873138127`, `log2(N/2812)` rounded upward to `90.667367`; E.3 output) are superseded by the gate ledger (Section G) and omitted here.

# INHERITED ACCEPTED BASE (historical; the gate ledger, Section G, controls)

# 39-Round SHA-256 Ordinary Collision via `k = 8` Transplant (`Tuple 124`) and 4-Family Shared-Prefix Tree

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical model, exploratory lane).
**Claimed resources (current values: `time_log2 = 108.426493305917`, `preprocessing_log2 = 80.74` and `nonuniform_advice_log2_bytes = 8.335390354693924` per claim.json and Appendix V3; the figures in the rest of this paragraph are the history of this line):** `time_log2` superseded by the G.45 u22q15_eps7 controlling row (history u22q14 was 92.715927412814/92.710679753267, G.44; history u22q13 was 92.743057415851, G.43; history u22q12 was 92.953198674824, G.42; history u22q11 was 93.384612876374, G.41; history 74e0103f u22q9 was 93.772276752455) (legacy unit: target compressions, `C(39) = 2,812` word ops/compression), `memory_log2_bytes = 20.0` (u22q15_eps7 peak census: 1,041,455 B, G.45; history u22q14 was 1,038,383 B, G.44), `preprocessing_log2 = 67.80` (pre-v3 figure of Stage-0..Stage-2, G.26, G.37; superseded by Appendix V3: 80.74), `nonuniform_advice_log2_bytes = 8.262094845370179` (`307 B`: 260 B + the 47 B of G.26; current claim 8.335390354693924), `success_probability >= 0.39`.
**Normalized scalar:** `time_log2` superseded by the G.43 u22q13_eps7 row (history u22q12 was 92.953198674824; history u22q11 was 93.384612876374) (memory `2^20.0` is reviewed separately; no Pareto memory term applies at or below `2^20`) (organizer nominal reference `sha256-r39-nominal-v2` is `128`; direct credited derivative of steph4n-gh submission `8f7d2a0b-1174-4de7-a6f8-fe3f4c86635c`, which claimed `91.290391`).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT):** large-sample runs of the exact shipped algorithm and `Mach` model with standalone verification tools, under 6-way Bonferroni simultaneous adjustment (`alpha_i = 0.01 / 6`, `>= 99%` joint) across the six measured ledger inputs; the five-carrier panel's base LCB `2^-74.368666` is priced at `p_tail = 2^-74.325029` after the E22 and U22 gains (G.22). Participant panels have no cryptographic pre-commitment (`holdout_nonce` null); absence of selection bias is a declared heuristic limitation.
- **ORGANIZER-EXECUTABLE:** declared in `experiments/manifest.json` (`experiments/r39joint_gate_v7.py`, plain stdlib-only UTF-8 Python, `60896 B` after LF normalization, zero compressed/obfuscated blobs) for deterministic isolated Docker execution by the organizer runner as bounded executable-consistency KATs (not substituted for the full-scale statistical panels).

---

## 1. Exact Target, Message Construction, and Summary of Breakthroughs

### 1.1 Exact target contract
The target `sha256-r39-prefix-v1` is standard SHA-256 (FIPS 180-4) restricted to the first `r = 39` rounds in every compression call:
- Standard fixed initial value `IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]`.
- Standard SHA-256 message schedule `W[t] = W[t-16] + s0(W[t-15]) + W[t-7] + s1(W[t-2]) mod 2^32` for `16 <= t < 39`, round constants `K[0..38]`, round functions `S0, S1, CH, MAJ`, and Davies-Meyer feed-forward `CV_out[i] = (CV_in[i] + state[i]) mod 2^32`.
- Standard FIPS 180-4 big-endian bit-length padding (`0x80`, zero bytes, 64-bit bit length) applied to every message, with all 256 output bits required to agree.
- Cost normalization for `r = 39`: `1` target compression equals `C(39) = 2,812` word operations (as fixed by the track profile).

### 1.2 Full ordinary-collision output (`M0 || M1` vs `M0 || M1'`)
Every window draws a fresh random 512-bit first message block `M0` (64 bytes) and computes `cv = Compress_39(IV, M0)` (`2,812` word ops charged per draw, including screened-out draws). Whenever the second-block search finds a 16-word block `M1` such that `Compress_39(cv, M1) == Compress_39(cv, M1')` with `M1' = (M1 + K4_DL) mod 2^32` (nonzero modular differences `K4_DL[8..12]`), the algorithm outputs the two distinct 128-byte (1,024-bit) messages:
- `Msg_A = M0 || M1`, `Msg_B = M0 || M1'`.
Because `Msg_A` and `Msg_B` have identical byte length (128 bytes `< 2^64` bits), FIPS 180-4 appends the identical 64-byte padding block `P_pad = 0x80 || 0x00^55 || 0x0000000000000400` to both. Since `Compress_39(IV, M0) = cv` and `Compress_39(cv, M1) == Compress_39(cv, M1')`, feeding `P_pad` into the final compression yields identical 256-bit hashes `SHA256_39(Msg_A) == SHA256_39(Msg_B)` with `Msg_A != Msg_B`. Thus every second-block collision directly produces a valid fixed-IV, padded, full-256-bit ordinary collision.

### 1.3 Two synergistic breakthroughs over prior 39-round art
Two changes over the prior `k = 4` 39-round entries (`d3a46ae6` through `820db8f6`): the `k = 8` transplant `Tuple 124` (Section 2; `62,955,816` valid entries in 48 `kappa` groups) and the exact 4-family prefix-factorized `k4q` tree (Section 3; `52` 256-lane prefix blocks, `29,952 B` of prefix RAM).

---

## 2. Algebraic Derivation of the `k = 8` Transplant (`Tuple 124`)

### 2.1 Published SFS anchor and advice (`236 B` total)
From ePrint 2026/1120 Table 23 (and `d3a46ae6` Section 2.1), the 160-byte published 39-round SFS collision pair `(CV_PUB, _mpx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mpx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mpx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]`, with `G16 = expand(_mpx)[16] = 0xbca1c321` and `W17PUB = expand(_mpx)[17] = 0x71e9ba98`.
- The four modular-difference `s0` filters for rounds `23..26` are `inF(w, D_i, T_i) := ((s0((w + D_i) mod 2^32) - s0(w)) mod 2^32 == T_i)` for `(D8, T8) = (0x40000000, 0x087ff000)` (density `9/128`), `(D9, T9) = (0xf7801000, 0x03010000)` (density `1/64`), `(D10, T10) = (0xc0000000, 0x087ff000)` (exact `|F10| = 301,989,888`), and `(D11, T11) = (0x0601dcd4, 0x1fff41a0)` (exact `|F11| = 200,960`).

Our `k = 8` transplant adds **60 bytes** (15 32-bit words) of nonuniform advice, for **220 bytes**, plus 16 bytes for the two further dense-core pairs `(E11_BASE, T11)` (G.13 (a), line 187): **236 bytes** (`log2(220) = 7.78135971352466`):
- `T124_A = A[8..11] = (0x203c1b5a, 0x58bd2ecb, 0xf5a01075, 0xcc8ef209)` (16 B)
- `T124_E = E[12..15] = (0x95dbb2a8, 0x2c210e77, 0x1e3b4ffd, 0xff00d825)` (16 B)
- `T124_W = W[12..15] = (0x576d201f, 0x306524bd, 0xc3662028, 0xd80db51f)` (16 B)
- `FIB = 0x28b7f117`, `E11_BASE = 0x08226d10`, `K4_CUBE = 0xf74400ca` (12 B).
`FAM_LO22`, `MID_D1`, `TOP_D2`, `T124_C9`, `K4_C11`, `K4_CA10`, `K4_W11C`, `R2_MASK`, and `W9C` are computed deterministically from these 220 B at import time (verified in `experiments/r39joint_k8_s6uv_stamp_gatefull.py`).

### 2.2 Exact `k = 8` reconvergence theorem (PROVED)
Let `(BA, BE)` and `(CA, CE)` denote the 39-round state trajectories of `(CV_PUB, _mpx)` and `(CV_PUB, M_PUB)` (`A[0..3] = cv[3..0]`, `A[r+4], E[r+4]` after round `r`). In rounds `r = 12..15`:
- **Message 1 (`W`):** `A[16..19]` and `E[16..19]` depend ONLY on `(A[12..15], E[12..15], W[12..15])`. Setting `E[12..15] = T124_E`, `W[12..15] = T124_W`, and `A[8..11] = T124_A` uniquely fixes `A[12..15]` via `A[r+4] = E[r+4] - A[r] + S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])` for `r = 8..11` (independent of `cv` and `(a0, a1, a2, a3)`), propagating to exact `A1[16..19] == BA[16..19]` and `E1[16..19] == BE[16..19]`.
- **Message 2 (`V = W + K4_DL`), round 8 -> 9 (condition R5):** Round 8 injects `D8 = 0x40000000` into `E[12]`; since bit 30 of `T124_E[0] = 0x95dbb2a8` is `0`, `E2[12] = T124_E[0] ^ 0x40000000 = 0xd5dbb2a8`. In round 9, `CH(E2[12], E[11], E[10]) - CH(E1[12], E[11], E[10]) = 0` iff **bit 30 of `E[10] ^ E[11]` is `0`** (condition R5). Under R5, `t1_2(9) - t1_1(9) = S1(E2[12]) - S1(E1[12]) + D9 = 0x00f7ffe0 + 0xf7801000 = 0xf8780fe0`, fixing `E2[13] = (0x2c210e77 + 0xf8780fe0) mod 2^32 = 0x24991e57` and `A2[13]` completely.
- **Message 2, round 10 (condition R2):** Since `E1[13] ^ E2[13] = 0x2c210e77 ^ 0x24991e57 = 0x08b81020 =: R2_MASK` (7 active bits `{5, 12, 19, 20, 21, 23, 27}`), and bit 30 of both `E1[13]` and `E2[13]` is `0`, `CH(E2[13], E2[12], E[11]) - CH(E1[13], E1[12], E[11])` cancels `E[11]` on all bits outside `R2_MASK` and is completely fixed iff **`(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (`= 0x08200000`)** (condition R2). Notice `R2_MASK & K4_CUBE == 0x08b81020 & 0xf74400ca == 0`, so every `E[11] = E11_BASE | m` (`m submask K4_CUBE`) automatically satisfies R2 (and `h4ok(a2, a3)` checks R2 explicitly).
- **Rounds 11..15:** Under R5 and R2, `E2[12..15]` and `A2[12..15]` are fixed constants independent of `cv` and `(a0, a1, a2, a3)`, which under `T124_W + K4_DL[12..15]` propagate through rounds `12..15` to **exact equality** `A1[16..19] == BA[16..19]`, `E1[16..19] == BE[16..19]`, `A2[16..19] == CA[16..19]`, `E2[16..19] == CE[16..19]` for **every** chaining value `cv` and **every** `(a0, a1, a2, a3)` satisfying R2 and R5!
- In particular, once `W[16] = G16`, `W[17] = W17PUB`, and `W[8..11] in F8 x F9 x F10 x F11`, the two-message state entering round 16 is bit-for-bit identical to the published SFS pair on both messages, with `(Vx[16] - Wx[16]) = D9`, `(Vx[17] - Wx[17]) = D10`, and `(s0(V[i]) - s0(W[i])) = T_i` for `i = 8..11`.

### 2.3 Message-word equations, claw factorization, and `W[17]` decoupling (PROVED)
Given any `cv` and `(a0, a1, a2, a3) = A[4..7]`, `kw(cv, a0, a1, a2, a3)` uniquely recovers `W[0..11]` while `W[12..15] = T124_W`:
- `W[0]` depends only on `(cv, a0)`; `W[1] = u` determines `a1 = recover_a1(cv, a0, u)` independently of `(a2, a3)`.
- `E[11] = a3 + K4_C11` and `W[11] = K4_W11C - a3` depend ONLY on `a3`.
- `E[10] = a2 + t16(a3)` where `t16(a3) = K4_CA10 - MAJ(T124_A[1], T124_A[0], a3)`, and `W[10] = C17K(a3) - s1(T124_W[3]) - t16(a3) - a2`.
- `W[9] = W9C[6] - W9C[1] + h4(a2, a3) - a1`, where `h4(a2, a3) := (MAJ(T124_A[0], a3, a2) - CH(T124_E[0], E[11], E[10])) mod 2^32`.
Restricting `(a2, a3)` to the fixed fibre `h4(a2, a3) == FIB = 0x28b7f117` collapses `W[9]` to a per-claw constant:
`W[9] = T124_C9 - a1` (`T124_C9 = 0x18f234b7`),
so BOTH `W[9] in F9` and `W[16] = W[0] + s0(W[1]) + W[9] + s1(T124_W[2]) == G16` depend ONLY on `(cv, a0, u)` and are shared across all `62,955,816` entries of `Tuple 124`. Writing `fstep(a0, c) == fstep(u, c)` (even `a0`, odd `u`) yields `W[16] == G16` iff `(a0, u)` is a claw of the walk map `fstep`.
- Defining `kappa(a3) := (t16(a3) - C17K(a3)) mod 2^32`, round 17 expands to:
  `W[17] = W[1] + s0(W[2]) + W[10] + s1(W[15]) = u + s0(a2 + w2b) - a2 - kappa(a3)`,
  where `w2b = W[2] - a2` depends ONLY on `(cv, a0, a1)`. Setting `y = (a2 + w2b) mod 2^32` gives the exact `W[17] == W17PUB` equation:
  `s0(y) == (y + kappa + W17PUB - u - w2b) mod 2^32`.
Every valid `(a2, a3)` is therefore characterized by the 5 exact conditions (`h4ok(a2, a3)`):
1. `(E[11] & R2_MASK) == (E11_BASE & R2_MASK)` (R2);
2. `W[11](a3) in F11` (`a3` from the 13-bit cube `E[11] = E11_BASE | m`, `m submask K4_CUBE`, giving `2,048` valid `a3` values out of `8,192` cube points);
3. `bit 30(E[10] ^ E[11]) == 0` (R5);
4. `h4(a2, a3) == FIB`;
5. `W[10](a2, a3) in F10`.

### 2.4 Exact list census (EXHAUSTIVE)
Running the exact bit-serial `F10`/fibre DFA over all `2,048` valid `a3` values of `Tuple 124` (verified by the shipped Python experiment (`experiments/r39joint_k8_s6uv_stamp_gatefull.py`); the accepted-base historical counter outputs are inherited but their generator sources are not shipped):
- **Active `kappa` groups:** `48` (all non-empty, zero groups dropped).
- **Active `a3` classes:** `1,088` (at most `32` classes per group).
- **Exact valid `(a2, a3)` entries:** **`62,955,816`** (5.01x larger than `k = 4`'s maximal `12,574,440`).
- **Exact distinct `(a2, kappa)` keys:** **`9,906,695`**.
- Verified on `5,000/5,000` random `(cv, a0, u)` trials (the accepted-base historical identity-verifier output) and `255` organizer trials (`r39-transplant-claw`) with 0 mismatches on `W[1]`, `W[9]`, `W[16]`, `W9C`, `w2b`, and 16-step two-message reconvergence.

---

## 3. Exact 4-Family 22/29-Bit Prefix Factorization and 52-Block `k4q` Tree

### 3.1 Exact 4-family structural theorem (EXHAUSTIVE, asserted at import)
Sorting the 48 active `kappa` values of `Tuple 124` reveals a complete Cartesian factorization into `4 x 3 x 4 = 48` groups:
- Low 22 bits (`bits 0..21`, 4 families): `FAM_LO22 = (0x00271f63, 0x00271f6b, 0x002b1f63, 0x002b1f6b)`.
- Mid 7 bits (`bits 22..28`, 3 branches): `MID_D1 = (0x0a000000, 0x0e400000, 0x0f000000)` (all bits `0..21` are `0`).
- Top 3 bits (`bits 29..31`, 4 branches): `TOP_D2 = (0x00000000, 0x60000000, 0x80000000, 0xe0000000)` (all bits `0..28` are `0`).
Every one of the 48 groups satisfies `kappa = (FAM_LO22[f] + MID_D1[d1] + TOP_D2[d2]) mod 2^32`.

Furthermore, exhaustive DFA traversal over each family's 512 candidate classes proves (and `experiments/r39joint_k8_s6uv_stamp_gatefull.py` hard-asserts at import on every single 18-bit prefix leaf) that **all 12 active groups inside each family `f` share the exact same set of valid 18-bit `a2` prefixes**:
- Family 0 (`0x00271f63`): `1,312` unique 18-bit prefixes -> `6` 256-lane blocks.
- Family 1 (`0x00271f6b`): `4,704` unique 18-bit prefixes -> `19` 256-lane blocks.
- Family 2 (`0x002b1f63`): `1,536` unique 18-bit prefixes -> `6` 256-lane blocks.
- Family 3 (`0x002b1f6b`): `5,376` unique 18-bit prefixes -> `21` 256-lane blocks.
- **Total across all 48 groups:** **`12,928` unique 18-bit prefixes packed into ONLY `52` bit-sliced blocks** (`52 x 18 x 32 B = 29,952 B` of prefix RAM, vs `164,160 B` for 285 blocks in `820db8f6`).

### 3.2 Exact 3-stage bit-sliced `k4q` pass
In `s0(y) == (y + r) mod 2^32` with `r = (kappa + W17PUB - u - w2b) mod 2^32`:
- Because `MID_D1[d1]` has bits `0..21` identically zero and `TOP_D2[d2]` has bits `0..28` identically zero, modular addition `r = r0 + MID_D1[d1] + TOP_D2[d2]` (where `r0 = (FAM_LO22[f] + W17PUB - u - w2b) mod 2^32`) **leaves bits `0..21` of `r` unchanged**, and adding `TOP_D2[d2]` to `r1 = r0 + MID_D1[d1]` **leaves bits `0..28` of `r` unchanged**.
- Consequently, for each of the `52` family blocks (256 parallel lanes):
  - **Stage 0 (shared across all 12 groups in family `f`):** Add the 18-bit prefix planes `P[0..17]` to `WB[0..17]` (`y[0..17]`), propagate `i = 0..13` to reconstruct upper bits `y[18..31]`, and check the 8 filter bits `i = 14..21` using `r0[0..21]`. Any block with zero surviving lanes (`36.8%` of blocks) exits immediately (`308 + 4 = 312` ops/dead block; `308` ops entering Stage 1).
  - **Stage 1 (3 branches `d1 in 0..2`):** Only for blocks surviving Stage 0, lazily broadcast `r1[d1][22..28]` (once per family) and check bits `i = 22..28` with early exits at `i = 25` and `i = 28` (`<= 71` ops/branch).
  - **Stage 2 (4 branches `d2 in 0..3`):** Only for `(block, d1)` pairs surviving Stage 1 (`~1.2` times per claw), lazily broadcast `r2[d1][d2][29..31]` and check bits `i = 29..31` (`31` ops/branch).
  - **Scalar survivor & mate verification:** Each surviving lane extracts `x = y`, sets `a2 = (x - w2b) mod 2^32`, screens all `a3` classes in group `gidx[d1][d2]` with the `W9C` prefilter (charged `20` ops/class to cover `ld`, arithmetic, mask/branch, and loop), checks full `kw` + `W[17] == W17PUB` + `W[10] in F10` (`563` ops), and on a key hit evaluates all `F8`-passing mates `b3` in that group (`560` ops + `2 x 2,812` ops for two 39-round compressions).

**Bit-exact equivalence (PROVED & MEASURED):** the accepted-base historical exhaustive-panel output verified `atk_k4q_tree` against a brute-force linear 48-group scan on 48/48 planted group hits (one per group) plus 100 random claws (`46` random survivors) with **0 mismatches**. `experiments/r39joint_k8_s6uv_stamp_gatefull.py` repeats the 48/48 planted `k4_w17a >= 1` check on both `CV_PUB` (`r39-transplant-claw`) and a real walk `cv` (`r39k4-window-small`).

---

## 4. Complete Attack Specification, Guard Reservations, and Memory Audit

### 4.1 Walk, screening, stage-2, and 944-claw gate
The base walk and `Mach` 256-bit word-operation model match accepted `d3a46ae6` / `04f61e00` exactly:
- **Screening (`screen = 1`):** Draw a fresh 512-bit block `M0`, compute `cv = Compress_39(IV, M0)` (`2,812` ops), compute `S = k4_scr(cv)` (`69` ops; `+3` if `S > 5`; the shipped program returns the biased value `S + 28` in `[0, 104]` and compares it with `34`, the same test as `S >= 6` on `S` in `[-28, 76]`, so its unsigned compare price is exact; a 3-lane SWAR `Mach` implementation requires `~56 <= 69` ops), accept iff `S <= 5` (up to `DTRY = 8,192` draws), then build folded bit-sliced kernels (`DPB = 7`, `KCAP = 679` gates, `RCAP = 206` regs, `GCAP = 575,000` ops, up to `KTRY = 32` attempts).
- **Stage 1 & Stage 2:** 256 parallel lanes, `20,480`-word distinguished-point table (`122,880` 41-bit records), `640`-entry pair queue (`QFULL = 384`), `2,048`-slot timing wheel, `cutscan` every `512` steps, `2^26` primary walk evaluations plus `1/4` extension (`327,680` total `iter1` steps uncapped).
- **944-claw dedupe gate (`k4d`):** Open-addressed `1,536`-slot table (`6,172` ops init on first F9 claw) admitting at most **944 distinct F9 claws per window** to `k4_eval`.
- **Per-window hard work cap (`WMAX_CAP = 489,005,664`):** Every window enforces `m.o <= WMAX_CAP` via `cap(R)` guards (`+2` ops per check) with hard assertion `m.o - gl <= gR` between consecutive guards.

### 4.2 Deterministic worst-case guard table (PROVED, `g8` interval 16, `g6 = 17,000`)
We keep `d3a46ae6`'s `it % 16 == 0` interval for `g8` (`16 x 708 = 11,328` ops max across 16 hit-free `iter1` steps) and raise `g6` to `17,000` (strictly exceeding worst-case adversarial `k4d` linear probing across all 944 occupied slots + wrap + `stage2` tail: `16,246 < 17,000`, and `159 + 6,202 + 2 = 6,363 < 17,000` on first-call table init; inside `stage2`, `g6` always hits `g11`, `g6`, `g3`, or `g7` next, never `iter1`). Thus **every single guard `g1..g15` is an unconditional deterministic worst-case upper bound**:
- **Worst-case survivor-free `k4q` pass (`K4_PASS_WC`):** Entry + `w2b` + `WB` (`748`; exact hand count `721`) + 4 families' lazy setups (`4 x (79 + 72 + 144) = 1,180`) + 52 blocks x (Stage 0 `308` + 3 Stage-1 branches `213` + 12 Stage-2 branches `372` = `893`) = **`48,364` ops**.

| Guard | Location | Deterministic worst-case ops to next guard | Reserve `R` | Max observed (384 windows) |
|---|---|---:|---:|---:|
| `g1` | `iter1` hit group | `1,799 + 11,328 = 13,127` | `13,129` | `7,170` |
| `g2` | `iter1` `cutscan` | `35,328 + 11,328 = 46,656` (256 lanes cut) | `76,864` | `299` |
| `g3`, `g9` | `stage2` iter / entry | `899 + 11,328 = 12,227` | `15,424` | `509` |
| `g4` | `stage2` wheel callback | `742 + 11,328 = 12,070` | `12,352` | `272` |
| `g5` | `stage2` launch | `1,317 + 11,328 = 12,645` | `15,424` | `907` |
| `g6` | `stage2` merge + `k4d` | `16,246` (adversarial 944-slot probe) or `6,363` (init) | `17,000` | `6,363` |
| `g7` | `stage2` exit | `563 + 11,328 = 11,891` | `13,376` | `5,393` |
| `g8` | `run_window` (`it % 16 == 0`) | `16 x 708 = 11,328` | `15,424` | `6,911` |
| `g10` | `run_window` end | `11,328` | `11,328` | `0` |
| `g11` | `k4_eval` entry | `K4_PASS_WC + 62 = 48,426` | `55,000` | `23,474` |
| `g13` | `k4q` survivor | `<= 200` (all 48 groups nonempty -> hits `g14`) | `55,000` | `136` |
| `g14` | `k4q` class test | `20 + 563 + 48,426 = 49,009` | `55,000` | `22,036` |
| `g15` | `k4q` mate check | `560 + 5,624 + 48,426 = 54,610` | `62,000` | `20,924` |

### 4.3 Self-contained itemized memory audit across all phases (`memory_log2_bytes = 20.0`)
The run executes in three disjoint phases: **Phase S** (one-time import/setup building `K4_Q` and `K4_FAM` one family at a time, then freeing all builder structures), **Phase G** (per-window `M0` compression and folded kernel generation, freeing generator graphs before walking), and **Phase W** (walk + stage-2 + `k4q`). Every single buffer is itemized explicitly below (no opaque inherited constants):

**Phase W (peak phase, `K4_MEM = 1,041,921 B = 2^19.9918 <= 2^20`, headroom `6,655 B` below `1 MiB` on top of the `2,560 B` remaining reserve):**

| Resident / Walk-Phase Component | Size (bytes) |
|---|---:|
| Walk distinguished-point table (`20,480 x 32 B`; `122,880` 41-bit records) | `655,360` |
| Stage-2 pair queue (`161 x 32 B`; `640` 64-bit entries + tail word) | `5,152` |
| 4-family prefix table `K4_FAM` (`52` blocks x `18` planes x `32 B`) | `29,952` |
| Register file (`256 x 32 B`) + lane array `LA` (`256 x 32 B`) | `16,384` |
| Timing wheel (`128`), pair records (`32`), stage-1 save (`32`), free stack (`4`) (`196 x 32 B`) | `6,272` |
| Folded kernel images (`2 x 679 x 5 B = 6,790 B`, reserved to `2 x 1,024 x 5 B` envelope) | `10,240` |
| Walk instruction code census (`4,111 x 36 B`) | `147,996` |
| `k4` code census (`2,592 x 36 B = 93,312 B`) + inlined constants (`4,448 B`) | `97,760` |
| `k4q` 256-bit scratch planes (`WB[18]+buf0[22]+buf1[21]+buf2[36]+y[32] = 129 x 32 B`) + reg save (`104 x 32 B`) | `7,456` |
| `Tuple 124` `K4_Q` metadata (`48 x 16 B` + `1,088 x 4 B` `a3` words + `296 B` family/branch/advice consts) | `5,416` |
| 944-claw dedupe table (`1,536 x 8 B` keys + `192 B` bitmap + `3,076 B` index/cursor) | `15,556` |
| Attack state scalars (`3,968`), counters (`616`), transient compression/output (`3,136`), module data (`3,889`) | `11,609` |
| `k4D` completed-claw buffer (`944 x 32 B`, one word per append; worst-case occupancy 944 = the `k4d` admission cap) `30,208` + remaining headroom reserve `2,560` (was `32,768`); distinct-claw set: none in the search (`0 B`, removed) | `32,768` |
| **Total Phase-W Peak RAM (`K4_MEM`, asserted in `r39joint_k8_s6uv_stamp_gatefull.py`)** | **`1,041,921`** (v2 parent itemization; history u22q9 was `1,043,965` B; u22q11: `982,265` B, G.41) |

**Phase S (4-family chunked builder, `584,292 B < K4_MEM < 2^20`):** `_k4build_all48()` processes **one `FAM_LO22` family (`512` candidate classes = `64 B` mask) at a time**, freeing `F[0..32]` before the 18-bit DFS and freeing `trans[0..17]` before block transposition. Exact measured maxima across all 4 families (the accepted-base historical four-family build check): `2,048` candidate class records (`57,344 B`), family `PL`+`V` (`16,384 B`), `F[0..32]` at most `1,638` states x `68 B = 111,384 B`, `trans[0..17]` at most `1,324` edges x `68 B = 90,032 B` (during DFS after `F` is freed, `max_stack = 13` entries + `pf <= 5,376 x 4 B` use `<= 49,792 B < 111,384 B`), plus resident code/completed blocks/reserve (`309,148 B`) = **`584,292 B` peak Phase-S RAM** (`464,284 B` below `1 MiB`; CPython `tracemalloc` peak `2.30 MB << 128 MiB` Docker limit).
**Phase G (kernel generation, `< 520 KiB`):** Identical to `d3a46ae6` (`~510 KiB`, generator graph `~49 KiB`, no walk table allocated during Phase G).
**Declared memory coordinate:** `memory_log2_bytes = 20.0`, giving `max(0, 20.0 - 20) = 0.0` memory penalty.

### 4.4 Setup and preprocessing cost (`preprocessing_log2 = 67.80` in u22p (G.26), `H3-advice-construction`)
- **One-time runtime setup (`K4_SETUP`):** `_k4build_all48()` counts `_K4_BUILD_OPS = 10,580,028` ops across `_k4st`, `PL`, DFS pop, and `_k4tr`, and adds a generous conservative `+ 2^30 + 6,512` envelope plus the `8 x 256 x 4 = 8,192`-op lane-mask table `R_INIT` (`K4_SETUP = 1,084,336,556 <= K4_SETUP_PRICED = 1,140,000,000`) covering the `8,192` `inF` checks, class sorting, and inner DFS loop bookkeeping.
- **Offline preprocessing - SUPERSEDED for pricing by G.26 (u22p), which exhibits and charges every offline stage (STAGE1_SFS, TUPLE_GEN, BASECUBE, FIB, SETUP_BUILD + shape selection) in the accepted flat-array form; the items below are the earlier description, kept for the lineage.** **Offline preprocessing (`preprocessing_log2 = 45.48`; the two direct components of lines 1120-1121, 2,897,113,297,038,874,880 gates):** Generating the `220 B` of nonuniform advice is explicitly budgeted under `H3-advice-construction`:
  1. **Published 39-round SFS collision pair (`160 B`: `CV_PUB, _mpx, M_PUB`, ePrint 2026/1120 Table 23):** selecting this pair from the 93-pair local-collision SFS campaign (as accounted in the accepted lineage `d3a46ae6` / `820db8f6` Section 9) needs `93 x 2^36` pair constructions plus `93 x 14 x 2^24` screens = **`2^42.545` compressions**, below the bound of `2^43` candidate pairs (`2^44` literal compressions; one candidate pair per pair construction). Each candidate pair is the exhibited counted step `stage1_sfs_step` (source line 97; line 1120): it applies the candidate's message mask, forms the second message by the published difference, makes two literal hash calls and compares the eight output words, 327,882 gates per pair. Fresh 39-round SFS collisions from the step-12..17 pin are also built by the shipped program (`_smc`, `_finals`, `_verify_smc_hit`; r39-mate-01..13: 159 `T124` + 135 `PUB` verified collisions at `< 2^17` compressions, `< 200 KiB`).
  2. **Tuple-124 offline search (60 B):** a bounded exhibited search over the 307 k=8 tuples: for each tuple, every one of the 2^32 F11-cube points runs `stage2_t124_step` (source line 112; 2,407 gates measured by the u22k-u22o builds' trial-0 KAT), charged 8,192 gates per point with its index and loop control; then one pass of the shipped metered setup build (at most 1,140,000,000 legacy units at K) counts the tuple's classes, and the tuple with the larger count is kept by one compare and one store. No sort and no other selector is used. Total: 307 x (2^32 x 8,192 + 1,140,000,000 x 6,375) = 13,032,724,731,271,424 gates (line 1143). Working set <= 584,292 B. Its three best cube points are the dense-core bases `(E11_BASE, T11)` of G.13 (a); the two extra are 16 B of advice.
  3. **Offline mathematical analysis theorems (not algorithm preprocessing):** The exhaustive `2^32` row-19 mate proof (`230` offsets, `< 2^34` compressions) and `2^32` `s0(y) - y` `M_48 = 107` proof (`< 2^27` compressions) establish static properties of SHA-256 constants; the attack algorithm never executes them or stores their tables (and even if charged, they sit `> 2^7`x inside the `2^41.1` headroom).
- **Memory & score sensitivity (lineage; the u22p peaks are G.25 (e) and G.26c):** Online Phase-W (`1,041,921 B`), Phase-S (`584,292 B`), Phase-G (`< 520 KiB`), `Tuple 124` search (`<= 584,292 B`), and live SMC collision generation (`< 200 KiB`) all run strictly inside `2^20 B`; the charged preprocessing procedure (lines 1120-1121) also runs inside `2^20 B`: stage 1 holds the 16-word candidate pair, the 16-word mask, two 8-word outputs and its loop counter (`< 1 KiB`); stage 2 holds one tuple, one cube point, the running best three bases and one setup build (Phase-S peak `584,292 B`), `< 586 KiB`.

---

## 5. Empirical Panels (6-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

To control multiple comparisons across all **six** empirically estimated ledger parameters (`R_SAFE_LB`, `ESW1_UB`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`), every single one uses a **6-way Bonferroni-adjusted one-sided confidence bound (`alpha_i = 0.01 / 6 = 0.0016667`, `99.833%` per parameter, `>= 99%` simultaneous family-wise error rate)** on the exact shipped `Tuple 124` ALL-48 4-family algorithm (`g8` interval 16, `g6 = 17,000`, `W9C = 20` ops). `PI_BAR` is fixed above the list-uniform analytic reference. For this derivative, the seventh parameter `EPS_KEY` uses Wren's one-sided alpha=0.01/7 bound as an explicit cross-law transfer premise (Section 6.1); it is not represented as a theorem:
- **Selection-bias controls:** (1) `Tuple 124` (`FIB = 0x28b7f117`) was selected **100% deterministically by exact algebraic DFA counting** (`62,955,816` entries, `48` groups, `52` prefix blocks) before any walk or SMC simulation ran â€” zero statistical selection over tuples or fibres; (2) the accepted S6t historical Discovery (`seeds 8,000,000..8,000,127`) selected its one historical scalar (`WMAX_CAP = 428,000,000`, rounded cleanly to `5,000,000`), which is not controlling here; (3) Holdout (`8,500,000..8,500,255`) and SMC (`1..28`) used contiguous sequential seed ranges with zero seed cherry-picking, cross-checked against exact theoretical expectations (`F8` entries `4,427,108.32` vs `62,955,816 x 9/128 = 4,426,580.8`, matching to `0.012%`; `E[min(N_k, 3)] = 2.2578e-3` vs uniform `2.3066e-3`; `T124` vs `PUB` paired SMC difference `+0.01666` bits); and (4) the 61,440-seed panel supplies the base 6-way Bonferroni class-01 LCB `2^-74.368666`; G.22 applies the E22 and U22 gains for the derivative's priced `p_tail = 2^-74.325029`,. Nevertheless, because participant panels have no cryptographic `holdout_nonce` pre-commitment and organizer seeds are public, non-selection of these panels is explicitly declared as a heuristic premise and limitation (Section 7), not a formally verified commitment.

### 5.1 Discovery Panel (128 windows) and Disjoint Holdout Panel (256 windows)
1. **Discovery Panel (`prod_panel_t124_48_final`, seeds `8,000,000..8,000,127`, 128 full `2^26` screened windows, uncapped, 944-claw gate):**
   - Saturated `944` claws in `128/128` windows; mean `total_ops = 606,803,907`, mean `k4_ops = 20,855,081` (`22,092.2` ops/claw), `max_single_pass = 66,657`.
   - Exact pooled argmin of `(W + 6) / r(W)` occurred at `W = 469,865,014` (`kept = 114,102 / 120,832`, `r = 0.94430283`, `(W+6)/r = 497,578,746`).
   - Rounded cleanly to the nearest `5,000,000` and frozen for the historical one-choice base: **`WMAX_CAP = 470,000,000`** (`r = 0.944518` on that Discovery panel). This value is not priced by the present row.
2. **Disjoint Holdout Panel (seeds `8,500,000..8,500,255`, 256 contiguous disjoint full `2^26` screened windows, `241,664` claws; exact one-sided Bonferroni `t_{255, 1-0.01/6} = 2.963112`):**
   - Saturated `944` claws in `256/256` windows; mean `total_ops = 606,668,204`, mean `k4_ops = 20,852,592` (`22,089.6` ops/claw), `max_single_pass = 77,232`; **0 guard violations** across all 384 windows.
   - **Historical 470M and 428M/425M panels** (accepted-parent S6t history, not the controlling S6uv row; the controlling row is Section 5.1b).

   - **Accepted S6t 8,192-window panel** (parent history, not controlling for S6uv; seeds 8,600,001..8,608,192, preregistration SHA-256 `9ec05a5352c7a7f9e0873f6f1a90221e3e2d0bd0e9bcdb39e6f63366a2d536e9`).
   - **Claw-weighted `E[s_w - 1]` (upper-bounded using all `s_w` claws completed up to `WMAX_CAP`, strictly `>= s_safe`):** ratio estimator `sum s_w(s_w - 1) / sum s_w = 890.7352` (s.e. `1.7601`), 6-way Bonferroni UCB (`99.833%`): `895.9506`. **Priced conservatively:** **`ESW1_UB = 896`**.
   - **`F8`-passing entries & distinct keys per evaluated `F9` claw (first 32 holdout windows, every 8th claw of `944` = `118` claws/window -> `3,776` real screened `F9` claws; SE and exact 6-way Bonferroni `t_{31, 1-0.01/6} = 3.180018` computed over the 32 window means):**
     - `F8`-entries/claw: mean **`4,427,108.32`** (window s.d. `44,895.01`, s.e. `7,936.39`, **6-way Bonferroni LCB = `4,401,870.46`**; matches theoretical `62,955,816 x 9/128 = 4,426,580.8` to `0.012%` = `0.066` s.e.). No arrival-rank drift: ranks `1..125` mean `4,430,840.4` vs ranks `126..944` mean `4,426,522.9`. **Superseded for pricing** by the extended EN panel below (`EN_LB = 4,414,590.97`).

   - **Extended EN panel (this derivative, Section 5.2b):** the exact number of `F8`-passing valid entries was counted for **16,384 claws** (completion indices `0, 118, ..., 826` of each of the 2,048 windows `8,600,001..8,602,048` of Section 5.2a; `a1 = recover_a1(cv, a0, u)`), over **all `62,955,816` entries** (dumped from this package's exact per-class DP; per-group counts equal `G48_W`). `W8` is evaluated exactly as `kw()[8]` (checked on 20,000 random inputs; a C counter checked against this package's own Python `kw`/`inF` count). Window-mean EN `4,424,756.50` (window s.d. `156,547.82`; the exact uniform-`W8` expectation is `4,426,580.81`), one-sided 6-way Bonferroni `t_{2047} = 2.938650` lower bound `4,414,590.9723`, **priced as `EN_LB = 4,414,590.97`** (rounded down at 2 decimals). Preregistered before the panel count (SHA-256 `35145d0ba0c88c56b68c756bb331640f39c377b98710e37d6fb6f0441fbdd573`); disclosed: one window (`8,600,001`) was counted before the preregistration as a timing/control run and is part of the panel; the sampling design (8 claws x 2,048 windows) differs from the 3,776-claw holdout (118 claws x 32 windows); participant-run, no nonce. Evidence: the exact eight-claw sum of each of the 2,048 windows is attached as Appendix E.2 (block SHA-256 `751d3777fa7254fd16b3167d51e9b2407253f9da5984372e95eddf6142c67f81`; the per-claw count file has SHA-256 `6702bf4e95cd13ba1efc0660ec6879b6ba7e06b0d101c30f7820a01864c76c6a`) and the Appendix E.3 aggregator (SHA-256 `c76e7db33019a908722aa1505cea18f215822362777ff68f31e7bf2685409c2f`) recomputes the window means, the Bonferroni-6 LCB and `EN_LB` from them; the counter `en_count.c` (SHA-256 `ed4136151ecc6bd758e013ad424cbc8218859622baa0da84712ab810d7b62fa0`) and claw recovery `claws_en.py` (SHA-256 `adea0b840c6f8bcee4bef30d5db96773dedd043b6540f62fd892b5b7edf0ccdc`) are bound by that preregistration hash list.
     - `F8`-keys/claw: mean `3,183,547.15` (window s.d. `24,935.69`, s.e. `4,408.05`, **6-way Bonferroni UCB = `3,197,564.83`**). **Priced conservatively:** **`MU_D = 3,198,000`**.
   - **Direct Capped Replay:** Passed **8/8** holdout seeds (`8,500,000..8,500,007`) verifying exact `m.o <= 470,000,000` on the historical one-choice base (the accepted S6t parent enforced `WMAX_CAP = 428,000,000`; the current S6uv derivative instead enforces `WMAX_CAP = 489,005,664` by its hard CapStop) and bit-for-bit evaluated claw prefix identity against `_stamp`.

### 5.1b S6uv fresh 8,192-window stamp/gate-full panel (CONTROLLING)

The S6uv source adds one charged comparison after each admitted `k4_eval`.
On the 944th distinct completed evaluation that comparison sets `gate_full`
and raises a caught `GateFullStop`.  Once the dedupe count is 944 the existing
K4 gate rejects every later claw, so this stop is output-lossless.

The panel was frozen before bulk execution.  Seeds `8,700,001..8,704,096`
were selection only and seeds `8,704,097..8,708,192` were held-out only.
Missing or failed seeds were never omitted.  The immutable selection digest is
`c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3`.  The selected cap was `489000000` on the frozen integer-million
grid from 400M through 560M, minimizing `(ceil(UCB(T))+6)/LCB(r)` at the
one-sided Student-t Bonferroni-6 level.

For this recorder, `stamp` is written after the charged cap guard. Therefore
the exact law is: if `stamp[943] <= c`, charge the uncapped window `ops`;
otherwise charge `c`. Retention is `count(stamp <= c)/944`. This differs from
the older S7E recorder, whose pre-two-operation stamp uses `stamp <= c-2`.

On the disjoint held-out half at `c=489000000`, mean retention was
`0.9999930171643273`, its LCB was `0.9999782709059409`, and the downward
eight-decimal price is `0.99997827`. Mean cost was `443455011.1437988`, UCB cost was
`444066660.1166419`, and `ceil(UCB)+6 = 444066667`.  The exact result hashes to
`de93a4d643081cba7af6bca05ca75dc481d33ec4473b93f4124e2ee53ced721c`. **Metered-container transfer (cbe18cc0).** The filing source adds `K4D_ST=6` metered operations (pack `a0||u`: shift and OR 2, one word store 3, index add 1) after each completed `k4q`, where the `k4D` append executes, and changes nothing else on the search path; at most 944 appends occur per window (each follows a `k4d` admission, capped at 944), so at every point of a window the new meter is at most the measured meter plus `D=944*6=5,664`, with the same control path. With cap `c'=c+D=489005664` every evaluation counted at `stamp<=c` stays reachable (`stamp'<=stamp+D<=c'`), so each window's retention is at least its measured value and its charged cost is at most its measured charged cost plus `D`: priced `R=0.99997827` is kept and the charged mean becomes `444066667+5664+196=444072527`; g8 interval 16 adds at most 30,720 more, so the final cap and mean are `489036384` and `444103247`. The distinct-claw set is removed from the search (the KAT harness counts distinct claws outside it); it never charged or steered anything, so no measured value changes. Records: the 4,096 held-out window records at the frozen cap are attached as Appendix E.1 (block SHA-256 `fcbcf5f7d79fbd5e7dc5a92e26fefea3f13ac439627bde01c052e41ed92e4dbd`); the Appendix E.3 aggregator recomputes from them the held-out mean cost, UCB, retention LCB, `R`, the charged mean `444072527`, `BW`, `B`, `N` and the parent ledger before this derivative.

Two preregistration amendments are preserved: the first successful KAT forced
the nonterminal inter-guard reserve to 76,864 operations while the terminal
guard needs only one; the first-window KAT also showed that conservative prior
reservations can make `stamp[943]` exceed raw `ops`, forcing the exact
reachability branch above.  A pre-freeze aggregate parsed ten early held-out
filenames for schema validity but computed and printed no held-out outcome;
the amended aggregator then opened selection records only until the immutable
selection file existed. This disclosure changes no source, seed, cap, bound
or priced result.


### 5.2 Exhaustive `2^32` row-19 mate proof and `16,384`-`w` `equal-G` co-hit proof
1. **Inherited row-19 mate exclusion result (accepted-base historical output; generator source not shipped; reported EXHAUSTIVE):**
   - Starting from the exact step-16/17 states `(BA[16..21], BE[16..21])` and `(CA[16..21], CE[16..21])`, let `P subset Z_{2^32}` be the set of round-18 words `W[18]` such that message 1 and message 2 satisfy the exact round-18 XOR state differences `(dA[22], dE[22]) = (0x40000000, 0)` AND admit the round-19 modular differences `dA[23] = 0` and `dE[23] in {+-2^19 +- 2^5}`. Exhaustive enumeration over all `2^32` words `W[18]` gives exact `|P| = 65,536`, and exact difference set `D := (P - P) mod 2^32` has cardinality **`|D| = 9,427,275`** (`2^23.168`).
   - Consider two mates `(a2, a3)` and `(a2, b3)` sharing the same key `(a2, kappa)` on the same claw `(cv, a0, a1, u)` with `d := (b3 - a3) mod 2^32 != 0`. Because `W[0..2]` and `W[10]` are unchanged across mates while `W[3]` shifts by `d` (from round 3: `A[7] = a3 -> b3`) and `W[11]` shifts by `-d` (`W[11] = K4_W11C - a3`), the round-18 schedule word `W[18] = W[2] + s0(W[3]) + W[11] + s1(W[16])` shifts by exactly:
     `Delta(W[3], d) := (s0((W[3] + d) mod 2^32) - s0(W[3]) - d) mod 2^32`.
   - For BOTH `(a2, a3)` and its mate `(a2, b3)` to stay on the differential trail through row 19, both `W[18]` and `W[18] + Delta(W[3], d)` must lie in `P`, which requires `W[3] in B_d := {w in Z_{2^32} : Delta(w, d) in D}`.
   - Enumerating ALL `2^32` values of `W[3]` across ALL `230` distinct mate offsets `d = (b3 - a3) mod 2^32` occurring in any of the 48 groups of `Tuple 124` proves:
     - **`Delta(W[3], d) == 0` count = `0`** across ALL `230` offsets and ALL `2^32` inputs (impossible for any mate to coincide on row 18!).
     - Exact pointwise worst-case mate sum across ALL `62,955,816` entries (`1,088` classes, `48` groups):
       `max_{a3} sum_{b3 != a3 in group} |B_{b3 - a3}| = 3,113,266` out of `2^32`.
     - Thus **`eps_mate = 3,113,266 / 2^32 = 7.248637e-4`** and **`eps_mate / 2 = 3,113,266 / 2^33 = 3.624319e-4`** holds **pointwise for every entry**.
2. **`16,384`-`w` `equal-G` co-hit aggregate (accepted-base historical output, now re-measured on a fresh preregistered panel with shipped generator, Appendix E.5: mean `0.0022588`, `max N_k = 3`, `0` keys with `N_k >= 4`; MEASURED):**
   - Over all `9,906,695` distinct `(a2, kappa)` keys across all 48 groups at `16,384` independent uniform `w` values (`1.623 x 10^11` key-trials):
     - Exact measured list mean `E[N_k] = E[min(N_k, 3)] = 2.25781938e-3`, strictly **below** the uniform random baseline `9,906,694 / 2^32 = 2.30658194e-3`. **Priced conservatively:** **`PI_BAR = 2.31e-3`**.
     - Exact count with `N_k >= 4`: **`0` out of `1.623 x 10^11` key-trials** (`0 / 16,384` `w`-values, `max N_k = 3`). Exact 6-way Bonferroni Clopper-Pearson upper bound (`alpha_i = 0.01 / 6`, `99.833%`) across the `16,384` independent `w`-draws: `1 - (0.01/6)^(1/16384) = 3.90361e-4`. **Priced conservatively:** **`Q4_UB = 3.91e-4`**.

### 5.3 28-Seed Paired ALL-48 SMC Tail, Mate, Cross-Claw, and `W[3]` Uniformity Panel
The accepted-base historical panel ran across 28 contiguous independent paired seeds (`1..28`, `NP = 100`, `4 chunks x 40 batches x 2,048 lanes = 327,680` trials/seed/arm, **`9,175,040` total trials/arm**), sampling `(a2, a3)` uniformly over ALL `62,955,816` entries of all 48 groups via exact DP (`T124-ALL48`) vs the published SFS trace (`PUB`) on identical SMC carriers (where each independent seed gives one unbiased importance-weighted estimate `hat{p}_s = 2^{l2_s} * hits_s / 327,680`, so between-seed variance over the 28 independent seeds fully captures within-seed resampling variance):
- **Exact carrier identity:** `l2(PUB) == l2(T124-ALL48)` bit-for-bit on **28/28** seeds.
- **`PUB` control:** `1,232` full verified 39-round collisions, pooled mean **`2^-74.39429`** (s.e. `0.0800` bits, 6-way Bonferroni LCB `2^-74.67799`).
- **`T124-ALL48` (all 48 groups):** `1,246` full verified 39-round collisions (`cls = [326, 322, 297, 301]`, exact 6-way Bonferroni `t_{27, 1-0.01/6} = 3.219404`):
  - Pooled mean **`2^-74.37763`** (s.e. `0.0775` bits, 6-way Bonferroni LCB `2^-74.65170`, 99.9% LCB `2^-74.67073`).
  - Class-01 (`a0` even, `W[1]` odd) mean **`2^-74.32531`** (`322/1,246 = 25.84%`, s.e. `0.1057` bits, 6-way Bonferroni LCB **`2^-74.71347`**, 99.9% LCB **`2^-74.74164`**).
  - Paired difference `log2(T124-ALL48 / PUB) = +0.01666` bits (seed-mean `+0.02237 +- 0.0591` bits, `z = +0.38`): indistinguishable from `PUB`.
  - **Superseded for pricing:** the 28-seed class-01 Bonferroni-6 LCB `2^-74.71347` is replaced by the 61,440-seed panel base LCB `2^-74.368666`; the U22 priced `p_tail = 2^-74.325029` is given in G.22 (Section 5.3a). The separately reported 99.9% (`alpha = 0.001`) single-parameter class-01 LCB is `2^-74.74164`; it is not the priced simultaneous family.

### 5.3a Extended union-of-carriers tail panel (this derivative's only priced change)
The class-01 tail bound is measured on **61,440 independent seeds** in five preregistered stages (each stage's seed range, estimator, aggregator and pooling rule were hashed and posted before its first seed: PREREG sha256 d6a46a60eac857d73bcc803c607e362676cb0b3d5c71ae5ec4f8b44765ac3c75 (n=512, seeds 100001..100512), 73fab15e07e42801d6792b1d305b3e297f30187f37bd9231018650a1fe63bb91 (n=2,048, seeds 200001..202048), 6d807efc6e98b8fc08c5cd9de5a9ecae7b0f89363d257c13d96c8ec44d0dfb9e (n=7,680, seeds 300001..307680), 7b052492775d0f4dde9c9234a565f1d5323260d70a5982074ed8ae858a8cfb2a (n=20,480, seeds 400001..420480), a78feb6af1147e6a2ffc780b00976429c4a1248f0a5b9a17a76598dd9e9ecbaf (n=30,720, seeds 500001..530720)). The estimator is a statistically equivalent rebuild of the 5.3 panel on this package's own SMC engine (`_smc`, `_finals`, `_verify_smc_hit` with their asserts; per seed 4 chunks x 40 batches x 2,048 lanes = 327,680 trials, `(a2, a3)` drawn by the exact `G48_W` entry weights and the exact per-group DP sampler). **Union of disjoint carriers** (preregistration v3, SHA-256 `0cc23ed2fb9fb0d1f08bff0171a0dec1a713ad5fd8af2cd7f62183f31d6431e5`, estimator SHA-256 `b61569f73b53ae5683d4a8dfae4f517cea081c7068800db6ebe99ecad3a5bc2e`, hashed before any union seed): on every seed, with the same RNG streams, the same estimator is run on the accepted carrier (`acc`) and on four further carriers of the same message pair that differ only in their rows 18..23 XOR words: `a18un`/`a18nn` (A18 XOR `c0000000`, A18 bit 31 of message 1 equal to 1 / 0, the row-18 linear check not imposed), `e20v`/`e20bv` (E20 XOR `03030000` / `07010000`, the same modular difference as the accepted E20, row-18/19 value conditions not imposed, their XOR kept). Every hit of every arm is a verified 39-round compression equality and is asserted to carry its own arm's rows 18..23 XOR words (and A18 bit 31 for `a18un`/`a18nn`), so no message pair is counted in two arms; the per-seed tail estimate is the sum of the five arms' class-01 estimates. Seeds are the units; the bound is the same one-sided 6-way Bonferroni `t_{n-1, 1-0.01/6}` lower bound on the linear scale. **Production cost of the added carriers: 0 word operations.** The algorithm's success test is the full 39-round compression equality of the fixed pair (`compress(s.cv,Wm) == compress(s.cv,k4_second(Wm))`, charged `2*2812` per W17 hit), which accepts a collision through any internal carrier; the per-hit XOR-word comparison of the estimator (12 XOR + 12 compare, plus 1 bit test) exists only to keep the panel arms disjoint and is not part of the algorithm, so the filing source changes only its ledger constants. No row-18 or row-19 condition sits on the production path between a W17 hit (filing source l.733) and that equality test (l.734-737); every earlier filter (claw filter on W9, the k4q screen, the rows 10-11 check) acts at row 11 or before and on message words shared by all five carriers, so the shipped walk reaches collisions through every carrier at the same cost.
- Pooled 61,440 seeds (`100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720`; `20,132,659,200` trials per arm; `t_{61439} = 2.935314`): accepted carrier alone `2,766,626` verified 39-round collisions (`691,329` class 01), class-01 mean `2^-74.438146`, Bonferroni-6 LCB `2^-74.4438298` (bit-for-bit the record of the plain extended panel on all 61,440 seeds, 0 mismatches). Union of the five carriers: `10,869,389` verified 39-round collisions (`2,716,974` class 01; 0 disjointness violations), class-01 mean **`2^-74.363259`**, s.e. `0.0018` bit, Bonferroni-6 LCB **`2^-74.3686659`**, stated rounded down at 6 decimals as **`p_tail = 2^-74.368666`**.
- Carrier shares of the accepted class-01 mean: `a18un 0.022300`, `a18nn 0.004185`, `e20v 0.008963`, `e20bv 0.017830` (sum `0.053278`). Union LCB per stage: 512 seeds `2^-74.426122`; 2,048 `2^-74.385446`; 7,680 `2^-74.378740`; 20,480 `2^-74.374333`; 30,720 `2^-74.370195`. The earlier 30,720-seed accepted-carrier bound `2^-74.4469693` (seeds `100001..420480`, `1,382,869` collisions, `345,587` class 01, class-01 mean `2^-74.438943`) is superseded, not pooled twice. The class-01 mean is stable across stages and lies below the 28-seed panel mean `2^-74.32531` of 5.3 (the 28-seed panel was on the optimistic side; the gain is the narrower confidence margin and the added carriers). **E22 carriers** (Wren, evidence L-3280cd7e42; preregistration PREREG_E22 SHA-256 `d66da2338241052b1535b01ddc1f1f33330945a885e3f9fc328e7ae7a1543248` and estimator `union_tail_v4.py` SHA-256 `11f79979694fcbf951740303cebfbad381f8da3bc9b4af70281117177f3b1c2e` = the union estimator plus two arms, hashed before any panel seed): E22's accepted `u` at bit 30 re-expanded as bits 31,30 `un` / `nn` (the modular difference unchanged, the mechanism of the priced A18 carriers), disjoint from the five arms by E22 XOR `c0000000` (theirs `40000000`) and from each other by message-1 E22 bit 31, asserted on every hit (0 violations). On 512 new seeds `620,002..620,513` (disjoint from every earlier panel), five base arms on the same RNG streams: G = log2(sum U7 / sum U5) = `+0.042878` bit, seed-cluster s.e. `0.000913`, one-sided 99% LCB **`+0.040754`**; ratio to `acc` e22un `0.01590`, e22nn `0.01584` (class 01 `1,488`, `1,473`; 0 extinct chunks). The cut4 gate row charged `2^(-74.368666 + 0.040754) = 2^-74.327912`; the U22 derivative charges `p_tail = 2^-74.325029` (G.22).
- Disclosed limitations: participant-run (no cryptographic `holdout_nonce`; seed ranges fixed and hashed before running); a statistically equivalent rebuild, not a bit replay of 5.3's seeding; the 28-seed 5.3 values are superseded, not pooled; the Bonferroni-6 family is unchanged (this input re-measured as a union of disjoint carriers). Evidence: participant panel records for seeds `100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720` (one record per seed, all five arms), with the runner, aggregator and the six preregistrations (SHA-256 `d6a46a60...`, `73fab15e...`, `6d807efc...`, `7b052492...`, `a78feb6a...`, `0cc23ed2...`). The exact per-block sufficient statistics of all 61,440 seeds (128-seed blocks: exact sum and sum of squares of the per-seed union estimate, class-01 hits per arm) are attached as Appendix E.4 (block SHA-256 `e0553a9c9a87a286e246528101f5e926362eb6b6e22855ff7f11dce435f21c15`); the Appendix E.3 aggregator recomputes the base union mean and Bonferroni-6 LCB `2^-74.368666`; G.22 applies the measured E22 and U22 gains to produce the Section 6 priced `p_tail = 2^-74.325029`. The per-seed estimate vector is bound by SHA-256 `a641265552d328b9ced197d5450a063cea8b7a60aae2559924d73adf2aff35e8` and the 61,440 per-seed records by their digest list SHA-256 `2298ecbe09f5f6e10c6f742a796b47c3d396c5bf97c4d55ac538e42ec5f3fe1d`.
- **Mate verification:** `11,726` mates checked across the `1,246` hits -> `972` passed `F8`, **`through19 = 0`** (`337` deviated at row 18, `635` deviated at row 19).
- **Cross-claw measurement and transfer:** Wren's preregistered estimator measured 3/368,640 hit-cv messages with `d>1` over 256 seed clusters (11,520 hit-cv clusters; 32 messages per arm/cv); its one-sided alpha=0.01/7 upper bound is `EPS_KEY=3.420144954141558e-05`. This bound is explicitly transferred to the 34f315ca law as a MODEL premise, not a proof; see H-cross-claw and the included evidence.
- **`W[3]` uniformity (`1,246` hits):** per-bit `chi^2 (32 df) = 28.72` (expected `32.0`, 99.9% cutoff `62.49`).

---

### 5.4 S6uv 8,192-window panel: inlined priced aggregates (CONTROLLING)

| field | controlling S6uv value |
|---|---:|
| measured source SHA-256 | `6187ff50800f3017208aac945dcda8c340481e27de4bdc180dbf4b3374826923` |
| fresh seeds | `8,700,001..8,708,192` |
| selection / held-out | `4,096 / 4,096` |
| immutable selection digest | `c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3` |
| selected stamp/gate-full cap | `489000000` (filing cap `489036384` after `5,664` k4D + `30,720` g8-16 charges) |
| held-out mean r / LCB | `0.9999930171643273 / 0.9999782709059409` |
| priced R | `0.99997827` |
| held-out mean cost / UCB | `443455011.1437988 / 444066660.1166419` |
| charged cost | `444066667` + `5,664` k4D + `196` allocations + `30,720` g8-16 = `444103247` |
| BW | `12448821907127473148515` |
| N | `5528562628845526608983873138127` |
| `log2(N/2812)` | `90.66736641043467399755514240645788357568138990667997400356158151574473245862308599603160314429809539`; upward `90.667367` |

The measured panel source ran with a deliberately high ceiling so the same
records could price the frozen cap grid. The filing source changes only the
declared production cap and exact ledger constants; executable attack logic,
the S6uv terminal stop, Tuple-124 construction, KAT dispatch and collision
output are unchanged. The measured and filing source digests are stated in
the submission note.


## 6. Success-Probability Proof (`>= 0.39`) and Exact Integer Ledger

### 6.1 Window collision lower bound under the declared EPS_KEY premise

The accepted non-cross-claw remainder is
`DIV_rest = 128072694369/67108864000000`. Replace the former `2^-7` cross-claw
law by `EPS_KEY = 3420144954141558/10^20`, transferred under `H-cross-claw`:

`DIV_bound = DIV_rest + (943 * 3198000 * EPS_KEY)/2^33`
`    = 412411166735858513610603/214748364800000000000000000`.

The inherited tuple construction gives `EN_LB=4414590.97`, `R=0.99997827`,
and `p_tail=2^-74.368666`. Thus
`mu_w = 944 * R * EN_LB * 2^-32 * p_tail`. With
`lambda = (-ln(0.61-2^-40)+2^-40)/(1-DIV)`,
`BW=ceil(lambda/mu_w)=12448821907127473148515`. Under the independent-window
model and declared transfer premise, the randomized success lower bound
remains at least 0.39.

The EPS_KEY evidence is 256 preregistered seed clusters from the Wren s7e/k680
estimator: 3/368,640 hit-cv messages had `d>1`; the one-sided bound at
`alpha=0.01/7` is `3.420144954141558e-05`. That measurement's applicability to
the 34f315ca cross-claw law is the declared premise. The included preregistration
and analysis bind what was measured and what was transferred.

### 6.2 Exact charged ledger, including g8-16

The old charged cap and mean were `489005664` and `444072527`. g8 interval 16
adds at most `30,720` operations/window, so use `c'=489036384` and
`m'=444103247`. The exact EPS_KEY reprice gives `B=5528562230483200846290053936751`;
Hoeffding uses `delta=2^-40` and the same hard global budget construction.
The driver control cost remains 32 operations/window. Setup remains
1,100,000,000 and preprocessing remains `2812*2^43`, hence

`N = B + BW*32 + 1100000000 + 2812*2^43`
`  = 5528562628845526608983873138127`.

The raw score `log2(N/2812)` is `90.66736641043467399755514240645788357568138990667997400356158151574473245862308599603160314429809539`, rounded upward to
**90.667367**. Peak memory remains `866,419 <= 2^20 (G.11)` bytes;
preprocessing: lines 1120-1121; advice: 236 bytes.

### 6.3 Termination and output

The linked-list loop consumes at most 128 lane records; the queue loop either
increments its fixed queue index, consumes a finite free lane, or breaks; each
surviving outer pass advances its iteration counter and reaches a charged hard
cap guard. The 944th completed evaluation raises the terminal stop only after
the required distinct count is reached. The common deterministic padding
block is then applied to both messages, preserving the full chaining-value
collision and hence the ordinary collision.


## 7. Heuristic Register

## 7. Heuristic Register, Organizer Experiments, and Limitations

Every non-proved heuristic step is declared in `claim.json` with its exact scope, supporting evidence, extrapolation, and limitations:
1. **`H1-stamp-gatefull` (score-critical):** Under the frozen S6uv
   program, the 944th distinct completed evaluation raises an output-lossless
   terminal stop.  At measured cap `489000000` (filing cap `489036384` after the deterministic g8-16 charge), retention is
   `count(stamp <= cap)/944`; the disjoint 4,096-window held-out half gives
   mean `0.9999930171643273`, Bonferroni-6 LCB `0.9999782709059409`, and priced
   `R=0.99997827`.  Cost is uncapped `ops` only when `stamp[943] <= cap`, else the
   cap; its held-out UCB plus six is `444066667`, plus `5,664` + `196` + `30,720` = `444103247`. *Limitation:* the finite panel
   supports but does not prove extrapolation to all fresh windows.

2.-6. `H2-entries`, `H3-advice-construction`, `H5-w17-uniform`, `H7-mate-row19` and `H-cross-claw` (score-critical), and the gate-row premises `H-global-cost-transfer`, `H-EN-transfer`, `H-equal-G-transfer`, `H-global-cost-transfer clause (pp)`, `H-global-cost-transfer clause (gm)`, `H-EN-transfer clause (3c)`, `H2-entries clause (x12)` and `H7-mate-row19 clause (div)`, are stated in `claim.json` with their scope, evidence, extrapolation and limitations; Sections 5, 6 and G and Appendix E give their measurements. (H5-w17-uniform is folded into H2-entries as its clause (w17) in claim.json; the registry declares eight IDs.)

### 7.1 Organizer experiments (`experiments/manifest.json` + `experiments/r39joint_gate_v7.py`)
The manifest declares 16 organizer experiments on the shipped program `experiments/r39joint_gate_v7.py`: r39-transplant-claw, r39k4-window-small, r39-mate-01..13 and r39-equalg (the H-equal-G-transfer test of proof G.30). History: the inherited manifest experiments described the accepted g8-64 source `base_source_g8_64.py` stored beside their paired results in the sibling evidence folder (SHA-256 `6f6a5ef0f402750ec72b8e32dd30cf49a554a4cc70f1fa61ea2cf705ccf31947`). This derivative adds six paired fresh-seed g8 interval KAT records in the sibling evidence folder; they execute the g8-16 semantic candidate and are bounded consistency checks, not substitutes for the full-scale statistical panels:
- `r39-transplant-claw` (256 trials): Verifies the 39-round SFS collision (`sfs_collision = 1`), all import invariants (`48` groups, `1,088` classes, `52` prefix blocks, `12,928` unique prefixes, bit-identical 12-group family prefix sets, `k4_mem_bytes = 1,227,345` (the program's K4_MEM with the parent's two census rows; the G.11-basis peak of the shipped u22q11 program is 982,265 B, G.41; history u22q9 was 1,043,965 B), `K4_PASS_WC = 48,364`), exact 16-step two-message reconvergence on all `48/48` group samples (`sample_valid = sample_w9_ok = sample_trail = 48`, `sample_w16_one = 1`), `48/48` planted `k4_w17a >= 1` hits through `k4q`, and `255/255` seeded random `(cv, a0, u)` transplant/claw checks.
- `r39k4-window-small` (trials 0..3): Fresh replay of the packaged `Attack` (`2^20` on trial 0, `2^19` on trials 1..3) with all 14 guard assertions active (`g8` interval 16, `g6 = 17,000`) generated exact KAT tuples `(claws, f9, k4_lanes, k4_surv, k4_ops, ops)` = `(43, 0, 0, 0, 0, 8,085,574)`, `(19, 1, 12,928, 2, 29,921, 5,817,556)`, `(15, 0, 0, 0, 0, 7,907,594)`, `(12, 0, 0, 0, 0, 4,449,483)`. Trial 0 also reports `off_inv_ok = 1`, `screen_ok = 1`, `planted_48 = 48`; trial 1 reports `stamp_claws = 1`, `stamp_kept = 1`, `stamp_ok = 1`. Every row reports `k4_setup = 1,138,636,785` (u22p) and `k4_mem = 1,184,913` in the shipped program (the raw K4_MEM; G.41 gives the u22q11 peak 982,265 B; history u22q9 was 1,043,965 B).
- `r39-mate-01..13` (13 organizer-seeded runs, `81,920` trials/arm/run = `1,064,960` trials/arm total): Runs a single shared SMC carrier (`NP = 100`, `1 x 40 x 2,048` trials/arm) comparing an exact DP-sampled group of `Tuple 124` (row 0, verifying every hit via full 39-round `compress`, tracing every reached `F8`-passing mate through row 19, and running 32 cross-claw virtual trials/hit from a fresh size-proportional group `gi2`) against the paired `PUB` control on the exact same SMC carrier (row 1). Across the 13 organizer seeds, reproducible KAT totals are **`159` verified full 39-round `Tuple 124` SFS collisions** vs **`135` `PUB` collisions** (identical `l2` on `13/13` runs), **`0 / 116` `F8`-passing mates past row 19** (`1,519` mates checked), and **`0 / 5,088` cross-claw `xa20` hits** (`xa18 = 2,559` vs `xu18 = 2,525`, `xu20 = 0`).

---

## 8. Attribution and Lineage

This construction builds on:
- The 39-round SHA-256 semi-free-start differential characteristic and published collision pair of ePrint 2026/1120 (Tables 21 and 23).
- Prior Yukon `hashsmash-pareto/sha256` 39-round submissions: `744875ec` (initial accepted 39-round baseline), `0b62ed88` and human-accepted `d3a46ae6` (folded bit-sliced walk, `k = 4` fibre shifting, `Mach` cost model, second-order Bonferroni collision bound, and `row19x` mate exclusion), and in-review improvements `9835235a`, `04f61e00`, `6bf0e9ea`, `0bb19cb2`, and `820db8f6` (944-claw dedupe gate, `cv` screening, per-window hard cap with `_stamp`, and `H-cross-claw`).

Our independent contributions are: (1) the `k = 8` transplant releasing `E[12..15]` (`Tuple 124`, 62,955,816 entries, 48 `kappa` groups); (2) the exact 4-family shared-prefix factorization (52 blocks, `K4_MEM = 1,041,921 B`); (3) unconditional guard bounds across all 14 guards; (4) the 6-way Bonferroni bounds on every ledger input; (5) the five-carrier class-01 tail on the 61,440-seed panel (base LCB `2^-74.368666`, priced `p_tail = 2^-74.325029`, Sections 5.3a, G.22).


# S6uv stamp/gate-full source derivative

The accepted S6t construction, tail, memory, advice and experiment surface is
preserved. S6uv adds a charged post-evaluation terminal gate whose 944th
completion is output-lossless, then prices its exact reachability on a fresh
preregistered 8,192-window selection/hold-out panel. The exact numerator is
`historical parent numerator (superseded by Section 1)` and the filing coordinate is **historical parent rounded scalar (superseded by Section 1)**. No gate-1,258 or Micro5
saving is included.

## Appendix E. Panel records for `H-global-cost-transfer`, `H-EN-transfer` and `H2-entries`

Each block below is bound by the SHA-256 of the text between its fence lines (LF line ends, final LF included). E.3 gives the recorded output of the stdlib aggregator (SHA-256 `c76e7db33019a908722aa1505cea18f215822362777ff68f31e7bf2685409c2f`), which checks every block digest and recomputes every controlling statistic of these three premises and the Section 6 ledger.

### E.1 S6uv held-out panel (`H-global-cost-transfer`, Section 5.1b)

Eight held-out windows per line, seeds `8,704,097..8,708,192` in order, one space-separated item `ops,delta[,k]` per window. `ops` is the uncapped window cost (`complete[943]`), `stamp[943] = ops + delta`, and `k = #{i : stamp[i] <= 489000000}` is given only when `stamp[943] > 489000000` (2 windows); otherwise all 944 nondecreasing stamps are within the cap, `k = 944`, and the charged cost is `ops`. Derived from the 8,192 raw ledger records (944 `mpre`/`stamp`/`complete` entries each; record digest list SHA-256 `934ee0eb92ab0c2daa206a0209764f0b3f8330cf4b43ff435202fdf925e00790`; measured source `6187ff50800f3017208aac945dcda8c340481e27de4bdc180dbf4b3374826923`; full aggregate `de93a4d643081cba7af6bca05ca75dc481d33ec4473b93f4124e2ee53ced721c`). The selection half is bound by the immutable selection digest `c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3` and is not an input to the priced held-out values. Block SHA-256 `fcbcf5f7d79fbd5e7dc5a92e26fefea3f13ac439627bde01c052e41ed92e4dbd`. The block itself (4,096 items, 512 lines) prices only the legacy-unit row, which the gate ledger supersedes (Section G; the gate row charges R = 1 and MEAN_G from the E.1g panel on the same seeds, G.13 (c), E.1g); to fit the 512 KiB review budget it is kept here by this digest, with its aggregates as recomputed by the aggregator (E.3 output): held-out mean cost `443455011.1437988`, UCB `444066660.1166419`, mean retention `0.9999930171643273`, LCB `0.9999782709059409`, R `0.99997827`, m' `444103247`.

### E.2 EN panel (`H-EN-transfer`, Section 5.1)

Sixteen windows per line, seeds `8,600,001..8,602,048` in order: the exact sum, over the claws at completion indices `0, 118, 236, 354, 472, 590, 708, 826`, of the number of `F8`-passing valid entries. The window (sum/8) is the sampling unit of the EN bound, so these 2,048 integers are its complete input. The 16,384 per-claw counts are held as a text file (four windows per line, eight comma-separated counts per window) with SHA-256 `6702bf4e95cd13ba1efc0660ec6879b6ba7e06b0d101c30f7820a01864c76c6a`. Preregistration hash list SHA-256 `35145d0ba0c88c56b68c756bb331640f39c377b98710e37d6fb6f0441fbdd573`. Block SHA-256 `751d3777fa7254fd16b3167d51e9b2407253f9da5984372e95eddf6142c67f81`.

```text en-window-sums
34951502 34108924 34512095 33449749 36921820 36957168 35093689 34803612 35724827 36068025 37132142 36988657 37303302 35523769 33096015 38054410
36151512 36222585 34532257 36428549 37676588 34520422 35806514 34732298 33518352 34354822 35273270 35513311 35377919 33892203 37273514 35603513
33071774 35831050 34940013 34479601 36489987 34705197 32951941 35765877 34027220 36073579 36898475 35347111 32940064 34916402 35467306 35703640
35911317 36385262 35627901 35691058 32119794 35590593 33747024 35833784 33513744 34438359 35761618 35258932 35722962 32912951 34258341 34717489
34274086 34245281 34382713 36693921 34866906 36541001 35600497 36720435 34534399 33849391 35498270 37761008 37047075 35728244 37882598 34663206
35900098 35109696 36634782 33784750 34902920 33853537 35631858 36468022 35899075 33766967 36608848 35152977 35133727 37028858 35127802 33724411
35066202 35135625 35172276 34857483 35089660 36420218 36554591 34280201 36350179 35014624 33864311 34889777 34954515 35028339 31931768 34647777
36977435 35637856 35140913 36233469 35824093 38137467 37068024 35101426 34758553 37257931 36533963 35208336 36180700 34802997 36353363 37190309
34441667 35255449 35285639 34632666 35006789 33846913 35404625 33579029 34996200 34703764 35029638 34897938 36357979 35540745 35951636 36219344
35053015 36989981 35871798 35410389 36457123 36170684 35713326 35960704 33479346 32769738 34607382 34226246 35641946 34116829 35059849 34703039
36003907 35333201 37317641 34881072 35708975 34289450 37909412 35659176 33810072 34855921 36766268 34998506 35372096 36412648 35718412 34242836
37715688 34276658 37789342 35081006 34977321 36385295 33610873 34067054 36044866 33975536 34913477 36570295 35676461 36967228 36431045 36160066
38001019 35358007 37819594 36612861 32771476 35040891 38071441 36506432 35432584 37525047 35443852 33586506 34010345 36344653 34135349 36459141
36889796 32797684 35074267 34580159 36078668 35922094 32261577 34938602 34944629 32960434 35211681 33122158 34791500 35523291 32843813 36826291
34048397 37340516 34895222 35570079 37089183 35513159 36788319 38136774 35171312 38947227 36077806 34184854 36095321 35805101 35994345 34247164
33140907 36240643 34074688 35327453 36119749 36326405 36176067 36397262 36168771 37585481 35971946 34236132 34601605 34054609 36216186 35098492
34690715 36984898 34644112 36999294 33739841 37518227 35046662 33856256 34335728 35289528 36661006 35308273 35798475 33473667 35206120 36064026
34666511 37121786 36752496 36889582 37915124 35497688 34783085 35704736 35389673 35568185 35614354 33235320 35422093 36336691 37789125 35594929
34958167 36706346 35093507 34341457 37513232 33411723 35123559 34123293 35734149 35278246 35961136 37113709 36477673 36179075 35616520 37244314
36581229 35782302 37142087 33040293 35790002 33243512 36202189 34064024 36788615 33727723 36856426 34535233 35406504 36054928 36632690 35223342
36380181 36583954 33406918 35806014 37913177 34720749 33935396 36906077 32667169 34404438 37032678 34571045 32427536 34253184 36838041 35772550
35924542 34977790 37825671 34066514 37748894 35758441 35785292 35044948 34667833 37069104 35512555 35914321 36725943 34830754 37524707 36777807
36480080 34748895 34927147 35420138 37242942 37029446 35373275 34932102 36385728 35342302 35154116 35134056 35193099 36475464 35711819 34195367
37154996 34909354 35523208 36516617 35204654 31569563 36508943 35214015 32924211 34753095 34359063 39165661 36208743 34738693 36287085 34732177
36120685 35592097 34943000 34026087 34548934 35936911 34504585 34651075 36781798 37657146 34807105 34053532 35359772 36527641 37238894 37011712
35532953 34927904 35033314 36824314 36000215 33220409 35303315 35303566 36398772 34178639 35375528 34696126 33606043 34577568 36801847 34795910
35884639 36749250 34873962 36075964 36640593 36011441 35653448 33764516 33858229 34494016 37393301 36813766 34918830 35316832 35508775 37635025
34502094 36121145 35013251 36963329 36390293 35909915 32380686 36678367 35554383 35061859 36618537 37067058 35134392 33305859 36467742 36301408
35925557 35320360 35060391 36467819 36613709 36824269 36123586 34128670 35709187 35655793 37680063 34728537 34996598 34786799 34726253 35901879
34185146 37035802 33335644 35257280 36750592 35654708 33559008 35739519 35939944 36389618 35332194 35394258 33250353 35099494 35892897 34692288
34448698 31252255 36379129 34487665 38596984 37313683 36208882 36721149 34970236 35164674 33332803 35174788 33587267 35215076 34278292 35220625
35306210 35238949 34125659 33073659 36518189 35097872 33693963 33773692 35190009 36767368 36133998 35931221 33766751 33806135 34503212 35827419
34436133 34947270 35068213 34325552 34784137 36474602 34177805 35579173 36642054 34928316 33949038 34152601 37069123 36705572 35079911 35027663
36032040 35901587 35293707 35747154 33343204 34882555 35459999 35653253 36133992 36477337 35189764 33744765 35201778 34655360 35276447 36180227
36824064 33871796 33216886 37182619 36287155 34764379 37243103 33703828 33183450 35398574 35171959 33566750 36332184 38595522 35065187 35921661
34225892 35971258 33651658 36527294 34773447 35363954 37420650 37808448 33782202 36447051 35472502 35577259 36179464 35205501 36214068 35864361
34025987 35873336 36304685 36496953 34936926 33652207 34277044 35314041 35781954 36350215 35890101 36095653 34774437 35827033 34095475 35037769
35005044 34069303 34258988 34734725 35889950 34730022 34511379 33333996 34832431 34101411 37379040 34560508 34520688 35841787 37854793 35053342
35561641 33153254 36451006 35304851 35253452 33639765 36568637 37639599 34916050 34974566 35136078 35381387 35396076 34865981 35201929 34114374
36943336 35001676 34611619 36648403 36272081 35231072 33888136 36535249 36522845 34534237 35376793 34503307 35086972 34712530 35901968 35059490
35574593 36245755 34755253 34785000 35142778 34748773 34566594 36800199 34571090 34643958 35936055 36143863 37397993 36226999 37349705 32944504
36572058 33436679 35473415 34184649 36298132 34593730 35540053 33943452 33393054 34396809 35796142 35428427 34343776 33785437 35726953 36566372
36713030 36385688 36212064 34862411 34859973 37784693 33954450 37342899 34696372 36681009 37983119 35617563 37471976 37057608 35332209 34810825
34625470 37051715 36754080 37595764 37257570 33682155 32900473 35505168 35094435 35750503 35274016 35869620 36493210 33551998 33275358 36140574
36104058 36148138 33473346 33476019 34253905 36810094 33570968 35277655 35122283 35342136 34882715 33400753 31496292 36249845 32067363 36640107
36609384 36529753 33953437 35205595 33155871 36527175 36573316 36187961 34864548 35912442 37467271 34300184 37399411 35345388 34724995 34369889
35274627 36304147 36036669 35865141 33506642 32572646 35892652 38060105 34895658 35118245 35460675 35223059 35516182 37606404 35141320 35400792
37264026 35229151 38831018 36535070 35183077 34458979 35794784 35224002 35693522 35133932 35561837 36237967 34109874 37767142 35447161 35027475
35645441 34698375 33536723 34073047 37022917 35123204 35306306 37238811 35388446 36233911 33118680 35933876 34407644 35375318 35387384 35689827
35976651 34906886 36472164 36511778 34282235 33844417 35069534 33902521 34218767 34990124 36019343 33686870 36163430 35809246 34074592 35830860
35598179 35055891 35316225 36414116 35891623 36020546 34436743 36217292 34243312 33669017 31870921 36224550 36418087 33586973 36422040 36844652
38229976 34734513 34053465 35614358 34203617 36899683 34369859 35961231 33657756 35352993 36585549 36536791 33423348 36386474 33945154 34958337
34499923 34182263 36574037 35340509 36404720 36211570 35216786 34725485 36764856 33534174 34006166 34596803 36015765 35543621 36595873 33907966
34536336 33781538 37184541 35469345 36432548 35660833 36372367 37514816 31945494 35621673 37714236 32900685 33273439 36468542 35304066 35476552
38585572 34785382 37548047 34971674 34661467 33968261 33988794 36596634 33316480 34164061 35846301 35468671 36020747 35546580 35362478 36087860
33791383 36142182 36289687 35823773 37193929 37080130 36203762 35988335 36508653 35605194 37347271 35535432 35503794 34314315 34022854 37191862
36250302 36187253 36166564 35642727 32556695 35777753 34469293 35689725 34463351 37377563 34854108 34802518 34944010 35943003 35410832 34922821
34028640 35347738 32974521 36571369 33162891 36805386 35946940 36712921 35249106 33639121 34489049 34137912 35733028 37464969 34430317 35302410
34252799 36779895 38078500 34537678 34111039 35255077 35116597 35164488 33830693 34644079 31969579 36994396 34402389 34748777 32825836 37455533
37315149 35784229 33522856 35184476 36743351 37301665 39449559 35270957 35811636 35944340 34999009 35550282 35373374 32828505 36030456 34553306
34288383 33407326 34902835 37396137 34582357 33745306 34914072 35829046 34310181 35665760 33866003 33596684 35499007 34767205 34707560 32492483
36646097 37015018 35855501 32663070 34966164 33746092 34482334 34597598 36287067 35535739 37240552 35861374 35783984 34667461 33529068 36022135
36396112 33561252 35943107 37019018 33221503 36842365 35444746 36035036 34663006 37426180 34519340 36281106 37226194 33527439 35179890 36931541
34350009 36783088 35169247 36297708 35867546 34231363 36913768 34134948 34816141 35784401 34976708 36577427 36094076 33140966 38301552 35409051
36079136 35033850 36716509 36442684 33697807 34692850 36591716 35173467 33803471 35253083 34512929 37597339 36228315 35465513 35209830 36223931
35749536 34607271 34934258 34619971 35015835 35467022 34774137 35411904 34447972 36860297 34802724 36254177 34395142 37426342 35171470 36763298
32759490 36170810 36165202 36578007 35410583 34484586 36474983 34537277 36922331 35958219 34903850 35235034 34170637 37116669 36166976 36743108
34463794 36518208 36801713 34434625 38961882 34686045 34415467 34087360 35360875 37812216 34639094 33860796 33044775 36907412 36815499 37561439
36100959 36251441 33813335 34278169 33741453 36730921 34575327 37228014 34823751 35856023 37264646 35778205 35472309 36119643 36259550 37308710
36926800 34958420 37096890 36280539 36599046 34940118 31222285 38035746 35667995 33007537 34613338 35064224 36793610 34676558 36775535 33179594
35406641 36513733 34992000 37142998 35837426 34769533 35325300 34197855 36102547 35457047 33322604 36881394 36718365 36658112 34924106 35354841
34667425 35021642 37045152 35440731 32998010 34312066 34193254 35089793 35172823 34015428 35076495 36805270 36263685 36056724 36641739 36101227
35738767 34562374 33325500 33542318 35825721 37190153 37289011 36083892 34508998 34765715 35990199 36367068 34520468 33837319 35784354 35381330
35288320 34715109 35343038 34629434 34309999 35427847 36089997 34538209 36116412 35779666 36409330 34232732 34232431 35573283 36078402 37865466
35462928 35115072 34856214 34635552 34920399 34851395 35782721 35638228 35891075 37538192 35531170 35401994 34887942 35904867 35970227 34358712
36124485 33453740 35602033 34365666 36757799 34753850 37623736 37926267 36902285 36754293 34526250 34790411 36783049 35319632 33888276 34599456
35799402 35687794 35676535 34946252 36638732 35025100 34159004 34641290 37119594 36144427 36088824 37300167 34666836 35761368 35775917 33706307
32683722 36226619 34988828 35744319 35736514 33310429 33650678 35451811 37270384 34551626 35652340 36205624 31840629 34053530 36865484 37009284
35518564 36688931 38281334 37932348 34595639 37389214 34904541 36694951 36828666 34657788 32782093 35111715 34094559 35215529 33919652 33608137
33358467 36195268 35534483 35032181 33465231 36523193 34937087 34789539 37504332 35637342 35808745 34263798 34445621 36255611 37972076 34073003
33116883 32443058 35897748 35120328 33912912 35216046 35754731 35911252 37898723 35094672 34940747 35006650 36514659 34630867 34218791 34084058
33811346 35106169 36633484 34401512 33791404 34566290 35758028 36488716 36825804 36577549 36950296 34827405 33734757 34057997 35534651 35113083
37144621 36248775 34413655 35759564 36359669 35982387 35728862 36494848 34914188 33811954 35590700 34465123 34561500 35008863 35923236 35255622
36459520 34227948 36032993 37233632 35592859 34113312 35769575 36235484 36278756 35838241 34313587 35565326 34704718 34443541 37580268 35376814
35852105 34891096 34865105 36323839 35326893 36572694 36156516 36250368 36679139 37443242 38007711 33495862 34593519 37396999 34910783 35150379
36019494 34499642 34369848 37472993 38131335 33731367 36951023 34500693 34173304 34345183 34953626 36382629 35095798 35627841 36300351 35050211
37487953 34229970 34174681 35817124 37327155 34921518 34115980 33692277 36804226 36530041 36501651 35325022 35185955 35831640 35133892 35497138
33881012 34818159 33692929 35504802 35470321 36517253 34222561 35802195 35639488 33361752 35278391 35604519 34419966 36100220 38051104 34348924
34330375 36835188 35431081 36209460 36897546 30831945 37828489 34661990 35037235 35401171 34021360 34636647 36465372 35048912 34317407 35475988
33832427 34543856 34787375 35188317 34962567 32792624 35029477 34704711 32464791 36659096 35337202 38169774 33845686 35202301 37130894 35846645
34103737 35502441 38852939 36624747 37704286 35135334 32445693 35889454 32549739 35098817 34258571 36085972 34781248 34838547 35478161 34953102
33899760 34651880 34986090 34940417 34431232 34197681 33773331 35289864 35442026 35366462 36412484 34426123 33664837 36716756 35494068 32953305
36345736 36441118 33689866 36087755 34433312 34840731 35309347 34239614 36371700 34326774 35886786 36197772 35288226 34390849 35124016 36816675
37509454 35686382 34518050 34377143 33089247 36916605 37454997 35889711 34260303 34786206 33461306 34982505 33444240 34932677 35667102 34557139
37601604 35318417 33799034 36099962 35199229 36691945 35614247 35477117 34968446 35682896 33622144 33361122 36890023 36388540 34269059 36885051
33925543 33089112 34015803 33859949 36900917 34890982 33867833 34147956 35220614 35750164 34018663 34032626 33097592 34859270 36279625 36597481
36132525 38355527 35582890 34473450 35106086 34707194 34022790 35328271 34294330 35594598 36101935 34531111 35703875 36190379 35229879 35143997
34031106 37834145 35843761 34356087 35822231 36196474 35338001 34245424 34317339 36504962 35893832 33130075 35937779 33864348 35098848 37719643
36827042 36203335 36317260 36192901 34546128 34490552 36417974 35269481 34813846 37304916 36875412 36552174 34009045 34476595 33615584 36859810
32804111 35314061 37003485 36995393 34029911 38554402 34867173 36458571 36347580 34982094 36609871 35663776 33311995 34867711 35713894 36246618
37096675 35879119 35100904 37765382 34091268 34977243 37876611 34920654 35226882 34825996 34512667 36052915 34918163 36050479 35861679 36370945
35033856 34667736 36204198 35137027 36104758 36497751 34141776 36814561 35929805 33539037 35577662 34585179 35351065 36557581 34912406 36134312
36086853 33799328 36366531 34656016 34375525 34941791 36215109 35658837 35500720 35132016 35824497 36287570 33560801 36238427 34872224 35565187
35490737 36381265 32645849 36383143 35214292 37827695 35594813 35647136 37846292 34504239 37011648 35282946 34777284 35815724 33356889 37287014
35554874 35605847 34808447 34607853 34682739 34893729 35530380 32454451 36385908 36135708 35821048 35977069 34113529 33893542 37941691 35089268
36497211 35130194 36457035 34667946 33413242 36103570 33743059 34362192 36860770 37252137 34716888 34423431 34278567 33728020 36323067 35143706
34499103 35660294 36187406 37082643 35358872 36383510 35811843 34413869 35187630 36221445 34597937 36107957 34490138 36045077 37760242 36899148
34493724 35915224 34805073 33903994 34765263 37585677 35308809 35538617 33013864 34036728 34446277 35652024 34462357 36912006 33399065 35842534
35205136 34517174 32779473 33138611 35405279 34838210 36203337 35249412 35746708 35478710 35947063 34518799 34634977 33880180 33062485 33988262
34575598 36615238 36128484 34826694 34058908 34456579 35810212 35198876 35826856 35937412 35886832 37173593 35255348 34811562 36269089 34923184
34963422 35730599 34503421 36606651 35021411 36212369 35627830 35126661 32985964 37196867 33466095 35428466 35032403 37099539 34319287 38508098
34911916 34124495 35740530 38009223 36362249 34645408 33946201 37289182 33869812 37222311 34313593 34369105 34936655 36876724 36358037 32598907
34628282 35281062 34786922 34293186 34341104 34860137 34957295 34399652 38001751 37121829 33872820 36039204 36022474 35948499 34396529 37366138
34049564 36374671 34838576 34121686 34196471 35512497 34666522 35465426 34663264 34805993 37604011 33997602 37246526 35975779 37387397 35958226
35445539 36897417 36020396 34791447 34821507 35831991 34293213 36001322 34649261 35910401 35693601 34484761 34835292 34149520 37124098 34788865
33224072 36104632 34212304 36712547 34308069 35831856 35290998 33623349 36292679 37096920 32919914 35422967 37972476 35030610 35195223 33567495
35771089 35727985 35543069 36417784 35039527 35253318 33649362 36265547 36717644 35690754 35494926 35771220 35694229 35817859 34512344 35137113
34826642 37068515 34317269 34210422 33500438 35051352 35892965 35760899 34039932 35747051 34434912 33796781 36407789 34539042 36851288 35152761
37364003 33630891 37726996 33509799 34657809 33779871 34092603 36292326 36696146 35437648 36764819 33370590 35708095 35616164 34311023 37062657
36224733 37705321 36657806 34693700 36349137 35481745 34296107 35142921 36300682 36543945 34731745 36411773 35614160 35483051 38116121 35267659
35413624 36062064 35212822 34954958 34643747 37920157 35655864 35307149 35938113 35327143 34916626 37386391 35918102 35764376 35339495 37702693
36113620 34907128 35099296 35386297 34592267 36822735 35721378 35299578 34359361 37138962 35081897 36506824 34559495 33455568 37592001 36827439
36630081 34562607 35872863 36409736 35232902 38241387 33957054 34166795 38397312 37133192 35492089 36521750 34466786 35859876 33906634 35656265
33731168 35233625 35112252 36346671 34457696 35145570 33833204 34471320 36401287 35770502 36425323 36054643 34171771 32424938 37043658 36258769
36378965 34625140 35219091 37878788 37323258 34612901 34445548 33995141 33978700 38558760 35691924 36029810 35195185 34343338 34483371 35486134
37315195 35139975 35137079 34999309 34229191 35322572 34780575 30947046 34800230 34531797 35738507 36084732 35814505 33425312 36405159 35136720
37055854 36790764 33953069 38417648 33603425 35519955 34768233 36179866 36666334 33319760 36427475 35125312 34803033 33761807 35465463 36455948
35099345 35214504 37411914 34952310 35758045 36682371 32791416 35772733 34787769 35796812 34549687 37589481 34517973 37974454 36737925 34463677
```
### E.3 Aggregator output (aggregator SHA-256 `c76e7db33019a908722aa1505cea18f215822362777ff68f31e7bf2685409c2f`)

The aggregator (stdlib Python, 75 lines, `python3 -I -B agg.py proof.md`) reads the blocks `s6uv-holdout` (E.1), `en-window-sums` (E.2) and `tail-blocks` (E.4), asserts each block's SHA-256, and recomputes R and m' (E.1), the 2,048 window means and EN_LB (E.2), the union mean, its Bonferroni-6 LCB and p_tail (E.4), and BW, B, N and log2(N/2812) of the Section 6 ledger. Its source is kept by the digest above to fit the review budget; the E.2 and E.4 blocks below are listed in full and hash to the digests it asserts.

Measured output (run on the parent proof, which listed the E.1 block in full; E.2 and E.4 are identical here):

```text
held-out mean cost 443455011.1437988 UCB 444066660.1166419 | mean retention 0.9999930171643273 LCB 0.9999782709059409 | R 0.99997827 | m' 444103247 (includes g8-16 +30720)
EN window mean 4424756.5 LCB 4414590.972254899 -> EN_LB 4414590.97
tail seeds 61440 class-01 hits per arm [691329, 689831, 687029, 219428, 429357] total 2716974 | union mean 2^-74.3632592 LCB 2^-74.3686659 -> p_tail 2^-74.368666
BW 12448821907127473148515 B 5528562230483200846290053936751 N 5528562628845526608983873138127 log2(N/2812) 90.66736641043467399
upward six-decimal time_log2 90.667367
```

### E.4 Union-of-carriers tail panel (`H2-entries`, Section 5.3a)

One line per block of 128 consecutive seeds, in the preregistered stage order `100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720`: `first n S1 S2 h_acc h_a18un h_a18nn h_e20v h_e20bv`. For each seed, `x` is the sum of the five arms' class-01 estimates (`p01_seed`, IEEE-754 binary64 as recorded; an extinct arm counts 0). `S1 = sum(x) * 2^142` and `S2 = sum(x^2) * 2^284` are exact integers, and `h_*` are the verified class-01 hits of each arm. The mean and sample variance of the 61,440 values follow exactly from `n`, `S1`, `S2`. Block SHA-256 `e0553a9c9a87a286e246528101f5e926362eb6b6e22855ff7f11dce435f21c15`.

```text tail-blocks
100001 128 29301763806935851315880 7201747813087642089151534991485653879348032 1440 1525 1374 492 916
100129 128 29886243137592010795360 7688919931298835081692018805960088386614272 1439 1383 1411 481 897
100257 128 29191483945614890066096 7373871939815044696319394121747387218146560 1409 1403 1423 514 900
100385 128 28836455993796884547232 7156120996036988083782872510917324393767936 1409 1486 1385 504 887
200001 128 29551224966485727313408 7443862272282499990786970203102935545063936 1463 1458 1462 492 844
200129 128 30072682024800003882184 7752846177193490249358449327581141535751744 1467 1401 1399 380 929
200257 128 30439138103684395612032 8049285316437502933964868751797946298089472 1456 1424 1495 471 883
200385 128 28703447015683248277472 7026070872167596411692695209194098886495232 1420 1429 1450 506 891
200513 128 29219388915241449744184 7336376992167010323179529265553205528208960 1404 1483 1396 434 909
200641 128 29479849402405047710704 7412780723863561012965217823722152792094976 1443 1380 1486 457 887
200769 128 29928331774183041342192 7675760219386331874503439508215462540054784 1510 1454 1438 503 805
200897 128 29315377798869636223328 7365539190304495659435604045628368981206016 1426 1393 1427 521 865
201025 128 30083474439836326178464 7722808465186658136698393932699547654063104 1460 1384 1359 389 943
201153 128 30032320434135280156464 7695304927383703709314800845505848526172416 1461 1436 1450 406 888
201281 128 28555833588753080802544 7047115132300506012886104112534998726134016 1444 1417 1404 502 889
201409 128 29647671915947001814360 7449003324717384538954982856570069227204672 1449 1445 1455 439 923
201537 128 29414527227759049096784 7510922300903397881118231686907891432846080 1439 1464 1444 481 888
201665 128 29432806217426139491176 7500268803382145996315702803265382634284864 1461 1433 1401 400 895
201793 128 29445342784417557240208 7412872473709102444148310646713574545941760 1431 1491 1387 493 883
201921 128 29048709187472198392736 7280462419395436918074655499423750683163648 1419 1442 1425 482 820
300001 128 28614363610076715106784 7058917363125000447488114844057561169220096 1395 1450 1433 419 897
300129 128 28837595662969539639688 7129397848634642886586992030648761135777344 1405 1441 1489 491 880
300257 128 28004753024917049048704 6777156713368829354696369328310680932485120 1371 1407 1460 448 870
300385 128 29431168921095319709008 7457448712493317506470142285787664730532096 1453 1447 1473 442 880
300513 128 29813303343605019409672 7606260894128563939913725206288407160723008 1479 1443 1439 391 864
300641 128 29431702287133312749528 7539916977368220576875236837063439656973120 1458 1418 1417 461 884
300769 128 29045578668831697834320 7394764229257084931362250959732432039659776 1430 1363 1431 518 909
300897 128 28427475053276003875808 6906630731893633468369467551649288024030208 1404 1482 1344 393 829
301025 128 29383298630225444988944 7334761950879457275805114113175194563370240 1455 1504 1429 472 859
301153 128 28236685110206759000336 6841148842626913063624282443465788666926848 1379 1453 1375 461 934
301281 128 29606905563400576275040 7777007536480078698018627034443336523678720 1418 1396 1460 427 943
301409 128 29092428162297992620832 7117744077223347186885907239797059239494656 1406 1430 1423 466 886
301537 128 30455176718453479543376 7949930983708390325756150721217498743350528 1468 1485 1436 450 822
301665 128 28822522601288619489168 7118208075666083822949382484324834471831808 1389 1514 1427 374 945
301793 128 28563393420495885139600 6980916266447429917250296344793738192096512 1402 1400 1469 440 862
301921 128 28159965112121180481584 6868589683909238375935458971010896300908800 1431 1449 1506 441 847
302049 128 30403749983403175559152 7825251560767524143199780971422485321372928 1498 1468 1478 462 988
302177 128 29464652804740375384480 7447955091539710416153051981404306808114176 1409 1433 1482 399 943
302305 128 28256447078573339519552 6843583627313348330618748949636100691761152 1391 1387 1379 506 881
302433 128 28444182574330682766608 6882748203207863686049719044465069665623296 1399 1358 1484 449 936
302561 128 30286057298111120213800 7823794253899386550325121527630114419820352 1456 1457 1382 484 903
302689 128 30129470628495045070960 7735233519620719108184334476671423485407488 1478 1394 1357 513 856
302817 128 30692395213377062545576 7933675605777405375585580862156638091839296 1492 1366 1431 468 853
302945 128 30837849685843046026640 8000482284081998733363911229351785292926208 1531 1454 1438 472 904
303073 128 28667078238308391995760 7103500630610412720734259943849747674141952 1400 1450 1417 416 897
303201 128 29938250207982580639784 7650165499535947467841060555127744237140800 1467 1395 1465 445 835
303329 128 28304726933286891074704 6800984239447881014462848851708246260342016 1405 1451 1408 496 897
303457 128 30019651137391321041232 7805297752225196128779487171415981709945088 1495 1507 1394 503 856
303585 128 29354467439737615189504 7342937013796328789880288805373107335598080 1438 1457 1441 462 857
303713 128 30295523414714786231984 7919183090644663098119880410248746028800256 1502 1429 1455 462 905
303841 128 28965130378482822498128 7201163439111031046596752271782049720461568 1401 1394 1372 454 847
303969 128 28423583984638869798768 6931446289753281155413517497988618305475840 1418 1390 1481 474 870
304097 128 30459326970927218890720 7983831131100799417206605409379354613353472 1477 1448 1394 445 908
304225 128 29549206008646539594304 7605405355489863947659531248575094283898368 1432 1435 1382 438 926
304353 128 32221862649354038914956 8843861750960519864827819520555178026613776 1543 1407 1465 477 918
304481 128 28018762612791832650776 6714513836902041346979037180893736353968448 1393 1494 1429 437 850
304609 128 29690365076752130356704 7484902007184197507831417378778831919660032 1469 1517 1451 505 907
304737 128 28342412574913300651552 7098361197698167998721053926058522335673344 1385 1448 1389 413 983
304865 128 29941821864944491008768 7484036228137596358803196597242608508651520 1455 1374 1503 462 922
304993 128 29583318539490608758224 7542648951990080839682431212536807218405632 1457 1419 1477 482 829
305121 128 30068763045400860216792 7770200994293556240456635737924304089406016 1482 1457 1404 442 863
305249 128 29577491810916953037456 7508954641958051525889759855115975986842880 1442 1409 1463 495 951
305377 128 30349323802607071243384 7969781246936358333259302278495248655799872 1503 1423 1427 507 879
305505 128 27968523537665384792144 6566935755085631011644845155499200916518144 1407 1458 1397 409 867
305633 128 28878488746968338054104 7230004962530205100220178199929599035860544 1389 1439 1453 431 889
305761 128 29983578722978363425624 7688251555600219773106876415286916049580096 1462 1388 1463 521 901
305889 128 29422265625121176677152 7535874182461197868703110140149020030200320 1447 1453 1422 473 839
306017 128 30073157443458636769936 7791403812722798942133832791289463604121856 1455 1355 1456 394 917
306145 128 29950934281693893760272 7662243361055315562704931267930311800701824 1501 1447 1411 548 841
306273 128 30669549043320410999848 8029269968777952084477993311835548063312448 1524 1479 1410 465 950
306401 128 29692832519023820614880 7624571626492937435999739302133063689024512 1440 1471 1488 435 931
306529 128 27989270024782981964840 6794778063531731010884865884544342617887040 1359 1443 1444 497 929
306657 128 29209813920068273911200 7216398747606836373477411567049881936114176 1455 1440 1381 537 861
306785 128 28492321041082939542560 6976207085902563471185734998118637763032064 1396 1535 1411 400 889
306913 128 28506943387817084024480 7059341580540850869035045702021816845980160 1406 1457 1504 455 800
307041 128 29988282359158168944992 7784062826134618129129100630971742760472064 1455 1490 1425 444 867
307169 128 29097757807320776951104 7237683056258557433117265652774365462779904 1427 1408 1377 476 811
307297 128 29368306382166441515640 7478422988596984348365877418191299715148864 1449 1414 1410 445 893
307425 128 28696359498768159706976 6947804962518398914307667949215010751056384 1402 1356 1442 471 870
307553 128 29741973424386781932128 7505761167340365515684568879529314361494528 1454 1433 1409 480 884
400001 128 28689142407867260849600 7081421256509081905197223350089492967116800 1426 1503 1401 471 892
400129 128 30011675590067061012504 7697497556059465133850675939236233345552960 1469 1457 1409 378 890
400257 128 28489735964285047727568 6994047636819628278819279568863183864147200 1411 1465 1403 439 874
400385 128 28728962406339563988416 6971890123277140149030892313802956347432960 1405 1459 1503 440 896
400513 128 29635720416691634390032 7415381912228971743795114932163002592986368 1473 1433 1436 369 906
400641 128 28939955007375073979744 7162011239534983208934101601840769259650048 1433 1425 1425 463 888
400769 128 29809584076214894017264 7792174015023491045296487278371390928131328 1446 1513 1424 441 1028
400897 128 28731907607571302274288 7068633915139892082214339446794779503117568 1403 1444 1413 489 908
401025 128 29666167998697204973882 7497447494795233783374566324009492942785636 1457 1439 1427 430 923
401153 128 27713280986637242976296 6525677066308167529792603793642344860314688 1399 1414 1425 487 957
401281 128 29338466372097389408456 7209633276507729425489403124703857126341184 1435 1450 1458 427 837
401409 128 28584413265819978782240 7060827242845626395180582239486234865491456 1443 1426 1411 479 888
401537 128 30544060299379373627080 7990482440467797862012158264352314238031424 1486 1451 1426 469 808
401665 128 29640625756467035228512 7468957487935012027853378869060906307458560 1489 1513 1416 457 927
401793 128 28226007692765355608496 6810418939252682966385435012631135875264768 1376 1376 1448 430 869
401921 128 31498883145037764363256 8512364110370123231102830324781235511141184 1539 1445 1449 528 877
402049 128 29511468747668054449162 7463143648794058821162332309316421206330148 1431 1455 1421 468 923
402177 128 29755543209167351772048 7551470384928872354169437894069955755613440 1482 1382 1426 456 905
402305 128 29318190815653955465056 7481507996314615993827106400346833576252416 1462 1393 1424 407 823
402433 128 28198998446009039239568 6933236569264723022276299388082116442817792 1407 1451 1421 439 961
402561 128 29749519883571248568296 7486168028669582187896232444490017102456384 1487 1455 1434 480 960
402689 128 29289049658401470744152 7370461732933814841576741125880846730209344 1429 1378 1421 499 957
402817 128 29936290280231646431008 7765459477598948624731858707372767596172800 1430 1482 1428 462 870
402945 128 29075717001811454269456 7334320293002080585348016355082978544021760 1408 1497 1438 510 935
403073 128 29449119255215130889696 7341770757339027161463626234790325140358144 1449 1474 1418 503 907
403201 128 30139936829228988479936 7673336630610598437805102802710638346450944 1431 1386 1454 532 953
403329 128 29074586840156537148144 7161292821259313967273983320179044421983488 1447 1441 1456 493 917
403457 128 27996818455967619823800 6840033151296522605899670878911582438016064 1385 1425 1443 419 857
403585 128 29163885967728494587440 7327238799273671109113810257601502519918848 1432 1446 1405 460 843
403713 128 28797834493899864785224 7093638241527385302358487740598134025712160 1417 1488 1457 433 920
403841 128 28489100772102897647560 7033369878168450519263323299890266428537920 1390 1347 1451 444 917
403969 128 30449714733322684527616 7941562002130646157649598204324555072940032 1495 1420 1460 408 907
404097 128 29335268972938000746128 7336608801722611697247539271021276175940864 1449 1440 1508 431 907
404225 128 29428523853790164199264 7433572932963909286718775888250242811370496 1471 1391 1430 473 825
404353 128 28651964496176951588960 6921210113129755534383874319368566422934528 1400 1457 1440 402 893
404481 128 27856866167863130388512 6594295758619161001798976830963999822844928 1345 1417 1436 449 896
404609 128 30528764449423198328784 7893304466071066447323554122980139219082496 1485 1425 1426 377 956
404737 128 28852059325072179219056 7135854081219736917033549535183483528959232 1412 1408 1422 478 899
404865 128 31124409757392885818896 8440037143481435561844177628219300383942912 1475 1400 1507 438 927
404993 128 28985692815159021388416 7117457101522852193615658689059451909767168 1421 1383 1376 487 856
405121 128 28786514905146420923136 7189224975971277660325035318810854608504832 1392 1464 1401 460 889
405249 128 30191759513133465674856 7856179609778572855050748939195152587562816 1484 1493 1462 476 918
405377 128 28568936812745531703504 6903061288673647447789443324288728785391872 1408 1472 1464 476 800
405505 128 28097483722799677635568 6819575804702937146747226510702609176422656 1386 1485 1462 469 1016
405633 128 28155005854611495204448 6846231973376107058173152243130450001273856 1377 1490 1452 499 807
405761 128 28934919297905703651120 7118839623452106072148118900562487787646208 1420 1389 1389 457 973
405889 128 30276396851950853559888 7855332529610493932384424277184115276759296 1487 1417 1385 457 945
406017 128 28783494282990122384360 7084149490256805125143984680237041828194880 1419 1455 1426 440 811
406145 128 29092049210205130748048 7346151098680765147348602296830122121811200 1427 1423 1460 495 878
406273 128 28530591050884928325216 6927584023633140425148518547147122994830336 1395 1467 1424 528 906
406401 128 28213395868807669055040 6859486093195686868716400038573970535204864 1401 1443 1491 503 868
406529 128 28799144558203391778728 7297256907136716755949021897725893525786944 1380 1432 1435 441 896
406657 128 27640185267629063239792 6551403192819863200044099616207309134807296 1384 1439 1438 455 907
406785 128 28920776224330986923216 7153054035796047108579727888997203459397888 1433 1377 1511 507 942
406913 128 30812371417465862458400 8043981033665540406760544697475848378535424 1493 1464 1500 479 918
407041 128 29802346538008426165200 7503849520482957352879413554899099277351168 1474 1453 1395 391 851
407169 128 28857233022050843346080 7418454427985171278412116890806377880882688 1396 1398 1435 467 845
407297 128 28912505835235217971816 7042673313698494967201142707012562148678208 1413 1377 1473 484 852
407425 128 29639070835453091557776 7748263019977285382182207253694147946054912 1449 1396 1444 462 893
407553 128 28800318912024051066848 7031271307904965029734644973369568872441344 1404 1469 1446 456 986
407681 128 30556953089240150837152 8001271342846459869290001797215978055343104 1468 1377 1470 483 888
407809 128 29927017055827085497856 7584162564443563793460823316400661158137856 1457 1432 1443 466 879
407937 128 29268935661576693309264 7510608221219796407530697267579198418428160 1443 1468 1423 447 862
408065 128 29990690490972724152672 7778242548451119421684811310772124564065280 1442 1473 1527 423 930
408193 128 28445449936795920466896 6990919487845419823397467311256170503596288 1391 1381 1453 465 851
408321 128 29140988664425886882960 7127526045665017371332869456895173424065792 1461 1417 1439 455 855
408449 128 28930499352157157518560 7143747823014362469627186502437771474883584 1419 1428 1409 462 891
408577 128 31312344344949607131112 8637538221669222998968445085386144853227072 1498 1409 1359 444 897
408705 128 28586371056263390735968 7121119195411972822659240133528817529720320 1413 1444 1467 372 876
408833 128 27669451557924983099312 6503607882197963927845874961557239795059968 1368 1435 1457 566 876
408961 128 28975246020613192357400 7152140506056576743533897422718078302371904 1434 1416 1392 432 863
409089 128 29938379039444854004336 7794059459773877504827001764851601198935296 1454 1408 1426 468 918
409217 128 29332451228075001502352 7391748942260563178325573963381842204459264 1449 1427 1409 436 864
409345 128 29059614564061487894144 7187078489174896935500390922168668829540352 1416 1435 1433 415 945
409473 128 30138926287066637618536 7909712068821058450637200452610967346032704 1482 1489 1435 500 887
409601 128 27961048586866814369696 6680014760788631290388944525633408063132672 1411 1411 1379 469 903
409729 128 29400275844530577375104 7493788101462974129562859690536617946348032 1465 1420 1453 544 937
409857 128 28176565399933233844880 6958717626813023035525441718848878141496064 1409 1441 1422 480 853
409985 128 29857593263456090074688 7706204112868777615985689664547308166686720 1474 1378 1384 464 932
410113 128 28197387082151564290560 6783839688311823896794033829344200973894016 1398 1464 1450 488 852
410241 128 29644085821255595338868 7459981196652386146946419397166828497807632 1449 1430 1388 459 875
410369 128 29518205212670171022464 7377885115127069247697549796302840605092352 1462 1494 1327 520 898
410497 128 29194634576233280235864 7302160406851870432418294305795342685254464 1442 1432 1383 411 834
410625 128 28005322415232195623552 6829650966546834512830257397957108636499968 1372 1456 1461 417 821
410753 128 30299320099399234366736 7825452946015063325973399016265601652460800 1476 1441 1436 439 915
410881 128 28399355678263364182408 6929815197957071524545015271470173901603392 1414 1409 1382 460 875
411009 128 30478523142201539010048 8172686508552204665678345226749656855207936 1500 1439 1372 480 923
411137 128 29147737634578831792792 7243084694034583827648641296342912062608704 1430 1459 1451 429 846
411265 128 29487286669201619710468 7346321444600731425097827546775846169004944 1409 1481 1435 480 896
411393 128 29546891549432181811644 7384742793064477155072412147707122042940432 1463 1504 1486 509 879
411521 128 28870493014243697512952 7098448110620653266404057404128919277742656 1394 1461 1434 451 816
411649 128 30416639365639038073664 7740977620278803919182119666843179321948160 1516 1462 1455 588 922
411777 128 28158799641500042836104 6843595818952115224739741329351101138496832 1408 1456 1418 448 976
411905 128 28149375269528175792192 6815252538523126979183464555312643678715904 1372 1450 1474 444 890
412033 128 29033921446416472386888 7120490090973805168216226812818276365569344 1438 1431 1429 495 927
412161 128 29279701134748811244752 7292573450261913689900920057087646865547520 1436 1475 1414 422 919
412289 128 29826758594612431031552 7774742059616529042376543030213844632218112 1472 1435 1435 507 851
412417 128 29002668686249220491688 7193830711019612529475600363568887018327872 1445 1458 1425 440 957
412545 128 30840021768190470638952 8112839453069395431722732597768217329735744 1512 1492 1412 466 812
412673 128 29284904666384592216176 7436400384770885391831080326175744710387968 1419 1436 1476 390 875
412801 128 28316984628686991500160 7121492064183500508975427282918780545552384 1408 1471 1453 481 881
412929 128 29364052209624090131712 7431633295680910779903148485384029700980736 1427 1479 1436 417 903
413057 128 28155102855914630975280 6784487335169860085482937717035890508810496 1402 1460 1483 483 951
413185 128 28760829857322520083424 7125385321577838257102113105936084661435392 1399 1432 1486 428 967
413313 128 30940071704155687533168 8124056308151149520042970907127677187258624 1501 1404 1426 449 952
413441 128 28812744517367685559848 7090430731780145585021216130044531491500096 1439 1379 1405 389 847
413569 128 29224737050747753955088 7291109000514440815613288953550229165954304 1447 1463 1444 454 807
413697 128 30944386498108114707872 8459589114654873458663246746130772443889152 1508 1439 1366 472 838
413825 128 29077975561985493911808 7260753745584106305778874234212227638677504 1420 1427 1375 492 920
413953 128 28371632170591986220136 6778538441034145898862542525314327230206784 1416 1515 1418 466 865
414081 128 29392113488948511215584 7432720223719840002224508721683606276097024 1411 1455 1477 424 847
414209 128 27913013514164116342736 6689687019922789512536623708353753657716992 1389 1353 1440 401 955
414337 128 30098255271416137831516 7877495848589827867918023368459786297663632 1463 1438 1403 533 894
414465 128 31514898932824936406024 8668061081023213009612334102096861246027840 1537 1389 1400 442 941
414593 128 28848856186769257718424 7086941597599577663700113453956867622110272 1414 1426 1481 448 873
414721 128 28464261107714050795863 6898619578714960139312227387456597306918569 1412 1412 1469 443 892
414849 128 28616140582621226030512 7000274067011444678128426674144849715145984 1423 1453 1470 508 920
414977 128 30305003937490593834632 7780593781317961377922178147605989972385600 1482 1387 1403 511 912
415105 128 30037698473112833023520 7785174189977028281347419246041902918138880 1453 1436 1460 485 924
415233 128 29593440582170461553104 7509724450322700989188527327140074358341888 1443 1472 1456 469 867
415361 128 29589949659677695444872 7620215852871975717532159643391045705165376 1422 1482 1492 415 930
415489 128 29565957818820000528504 7521739765503655543942440158673370871651648 1461 1477 1390 463 816
415617 128 28870190866536042721312 7317007628985708932678722436331885544340480 1398 1467 1488 469 916
415745 128 31064465937108592090768 8175437390105772059534827072679710151618816 1521 1407 1431 458 891
415873 128 28806714257707340879536 7240648003187321445298906841423768283007232 1399 1407 1397 448 882
416001 128 28311670670603457959432 6932955007710801964140550080083613145018176 1406 1424 1402 489 850
416129 128 31039461265489457840160 8216778073886076260223728220611024073891328 1492 1436 1430 470 883
416257 128 31264678619680562066720 8328308011411955058930271244243400168909824 1533 1439 1458 468 947
416385 128 29805567083435073323136 7653627172689470690386465625283894325847040 1444 1417 1417 468 924
416513 128 29604367644445072273376 7512394856971411145861062051160360459125760 1461 1438 1445 535 917
416641 128 29125908381705627861088 7432428878358419986331296378629822203094016 1446 1490 1388 456 834
416769 128 29780949930528298071248 7552245370685634477989818483666250304967936 1472 1411 1390 446 955
416897 128 29263196964120844862912 7361154123339819468428159881721071999043584 1471 1503 1439 423 856
417025 128 30239019378603645022752 7846247652992732431153686004371290137084928 1475 1433 1439 389 953
417153 128 30717110676600599427744 8044128419325680793156739724584645164526592 1523 1482 1392 486 917
417281 128 29043928726050790814528 7245022533177200262306666075457972079699968 1404 1508 1392 519 913
417409 128 28882901893861662163012 7164808423657223733034222475558945166148368 1424 1376 1422 471 877
417537 128 29019468383827761313408 7193855834064384167291406859549387244853248 1441 1465 1346 464 933
417665 128 29557954850248356028632 7449922876776963795965597110696984040590912 1436 1375 1453 472 967
417793 128 29591330333818270535384 7377704487754642182415717071481901066443840 1449 1479 1515 471 934
417921 128 29668255831640697966320 7505620344376337944016872613874633788309888 1447 1367 1443 471 847
418049 128 27751099897863898064688 6676201180005724987160391171859636647045376 1380 1442 1404 430 906
418177 128 29257157096660193123040 7226897265835937350661328056952601816486400 1470 1459 1437 449 813
418305 128 28177915339645233750752 6762244742265051430631502165895322025473536 1395 1477 1412 484 885
418433 128 30326584078551221077232 8054328485812248796395202361632414724044032 1474 1522 1435 469 977
418561 128 30250940287099162327728 7917255818756231897289371675539389012871424 1455 1453 1392 450 969
418689 128 29256458956649462118864 7332311537926560621499818209541766803412224 1453 1505 1376 384 932
418817 128 29886172188890442104480 7673933979903847173597792233817178032799744 1442 1420 1381 445 875
418945 128 29040789856658202456992 7227833115318694036305368990739259643997184 1440 1406 1431 423 834
419073 128 29951832981209407266400 7529812515261021313749238533454993614287872 1449 1484 1489 486 941
419201 128 29255231068315359177872 7303431372643545363502640907716490965234944 1449 1436 1461 463 856
419329 128 28676868027174189157056 7229190687789228800748699563697101724913664 1394 1504 1440 472 913
419457 128 30456045253594359937528 7947339423659881427386132729777743559552064 1465 1425 1374 382 862
419585 128 29683959411496436018736 7550535842451068635980436154950565951564032 1471 1412 1464 442 941
419713 128 28915149614612295621528 7111272043557992829597107030272147116211264 1396 1385 1480 401 901
419841 128 30086349009195978004160 7806513391070865396746057019666443884617728 1496 1386 1403 442 879
419969 128 29683000374426950605152 7674599222994567037008713696221468266558464 1455 1411 1404 419 897
420097 128 30819549964769540568876 8062586128703199226216210653491620906394384 1489 1446 1439 454 982
420225 128 30193811119387503860080 7882438291749226257753197249993179676471040 1470 1381 1424 475 912
420353 128 29662052198722909860584 7540692448364540912677663980277710294621248 1453 1465 1464 503 947
500001 128 28608972912173700755552 7057546914632254438469373123843984874634240 1399 1466 1409 565 929
500129 128 29852410705999089876880 7704245816444330707497217714386434598217984 1483 1412 1385 452 866
500257 128 29603296675342708730432 7443588243254353075053902700211742911014912 1455 1482 1495 456 955
500385 128 30730346118927585811352 8066806107846867954145806292557811390319680 1512 1440 1446 450 922
500513 128 28790721783025984114400 7100204256765823116601817283697821510480896 1428 1406 1401 424 886
500641 128 29314985054302050283104 7397727431863146847825329514534008124118016 1420 1515 1456 433 838
500769 128 30419763320953880080784 8017806295283043615654578424858248377994496 1487 1410 1478 466 848
500897 128 30056046719796871449040 7863476684887048222563608905436406183486720 1467 1446 1402 438 873
501025 128 29737546611421966899024 7588810110241190254614553290134417291070720 1449 1431 1369 469 930
501153 128 30526030859787946089264 8000900053484387415601578455698327926335744 1487 1419 1427 486 865
501281 128 29958326483600624348992 7818163452092298963372652814605044774813696 1443 1503 1434 443 811
501409 128 28167904746709371615496 6785458242211111949839867030618531996445760 1376 1468 1497 487 878
501537 128 29122468146987962039648 7354509607054193638477573515550125805198336 1438 1465 1430 422 885
501665 128 28849135360012681213776 7156193089835057812375089299405199142939392 1435 1461 1471 464 854
501793 128 28570441935907651543840 6996612104534476655059830127998355025730560 1444 1413 1444 470 872
501921 128 30234553531937540270912 7768460411717444998979490657536477501413888 1483 1472 1446 447 872
502049 128 28807105748621578394200 7113386988362925170624393156632336573946944 1402 1452 1383 453 999
502177 128 30449893810603426545760 8096578699907681422494351667205999180573696 1472 1461 1403 459 919
502305 128 28778267562691400195472 7172998370525794463065668705667226440871168 1388 1438 1445 419 866
502433 128 29156262410567861982640 7389091305570896495071974536129501494963968 1424 1488 1476 518 816
502561 128 30778964450769336203248 8144173419511181563496206894533298573374720 1507 1474 1359 456 867
502689 128 28313277643145782559136 6833624021238420311873514260899984902509568 1438 1451 1478 391 932
502817 128 30128514528214118488920 7790286376989213766134950954994318879582016 1478 1384 1468 473 841
502945 128 30432012087983586269616 8026130270925575063709288604463781314367744 1467 1492 1416 467 938
503073 128 30293858531378644758896 7908620736209384512045023605309673979153664 1443 1428 1451 461 912
503201 128 28943529850542690743840 7171007026358312589410833559484576645901312 1427 1484 1395 466 827
503329 128 29607245876757511977408 7380839457621205854981938088410554938994560 1467 1492 1465 417 907
503457 128 28656501237075923624902 6913642317312472478645310935742122536562596 1420 1404 1481 421 859
503585 128 29516977702816845412768 7399463146404448215734256012900443776470016 1456 1426 1447 460 930
503713 128 28376845051299365971120 6907385412704923242293319352954920745869568 1385 1466 1405 481 950
503841 128 29869413164415255459160 7698891716874232616933402129675996032218176 1478 1372 1456 449 885
503969 128 28768988166454162372928 7087078806968823249192507857863898876647424 1420 1521 1448 433 816
504097 128 28917167607015580975936 7086071261701730578583842828668261912201216 1408 1397 1378 507 953
504225 128 29879110592922138434304 7563453913428418962425024662845237292636160 1491 1504 1436 525 926
504353 128 27477228415558553735744 6651576818038015112911447965478686576942592 1354 1453 1469 467 847
504481 128 29620502982525643944896 7586171717746255578145342276162057358223360 1445 1414 1407 470 904
504609 128 30596648861059961411768 8009555265931311186094791157545010919689792 1509 1437 1473 473 900
504737 128 29691842207066527758760 7702130992346531451574815426688230341707840 1440 1429 1463 456 874
504865 128 28202879922884381310112 6966630027222204188105143800703482391510016 1401 1467 1409 427 910
504993 128 29819740327977501981952 7692782865028084866835731723129423196487680 1451 1351 1425 498 888
505121 128 29653842185405573722760 7462099110757533854877804009317588750609472 1447 1351 1471 473 835
505249 128 30198306684504584384992 7932852096522226154540900543290347293559808 1452 1429 1436 461 906
505377 128 28734210274167091131200 7069598811720820478127252244141877780899840 1407 1490 1397 491 935
505505 128 30536586219998644463416 8089120814174177088698809453789959244683840 1458 1472 1419 512 941
505633 128 30110352307600847813904 7849214459609383363692245857894744270334720 1479 1421 1454 509 885
505761 128 27815915420832121455760 6710016928017360689107251556630357991090432 1368 1471 1391 444 885
505889 128 28582915829484762920864 6988862208833928361914704328731012951831552 1425 1417 1451 454 930
506017 128 30139088598597885805824 7947043890088919242672933203654877345857536 1462 1368 1460 400 979
506145 128 29631240156378837932896 7453363161707433662397490200088764880765952 1452 1446 1408 469 940
506273 128 31121821799827976988448 8316131409527504504554645581169173486102016 1508 1359 1386 464 938
506401 128 28581133864428431876064 7027004561866163822624386338914782808273920 1399 1476 1354 459 937
506529 128 29815601071266631001536 7605942415384042552205896851595966269620736 1460 1381 1447 475 966
506657 128 29115298154025179169088 7207837557483838161287514786940104003354624 1431 1439 1450 441 952
506785 128 28118693466379843651280 6704617994713041889803036487185803596593408 1387 1414 1363 463 862
506913 128 29832579428474484557312 7600998737377340115609214590159699735076864 1438 1392 1474 379 916
507041 128 28335050384576388927008 6879243222038459047046605035870032352560128 1383 1425 1437 470 862
507169 128 28816020515764218811480 7142563942264864481259992880364113928040256 1420 1425 1377 360 916
507297 128 29228053254708184459616 7412001978971872694595124266752843744533504 1461 1421 1453 458 930
507425 128 30083501474046793604448 7938159243747741188715848275475875681512448 1455 1422 1428 417 935
507553 128 29428149533377041864096 7351896239707489429912505989037702108566528 1426 1422 1404 482 930
507681 128 29109459558247846646592 7325633811385565613681441314783503875187200 1429 1358 1451 447 944
507809 128 28078160992023270954936 6791787932650759569927131655048622429232960 1399 1465 1401 457 908
507937 128 28757271385028936711200 7173459843696122380118586704669581649910272 1418 1448 1423 432 918
508065 128 30639248991026681881520 8112489169497093483658465683300486432146688 1506 1452 1456 433 869
508193 128 29222669174483298199424 7381332589746864226794670746822330739726336 1441 1368 1415 427 867
508321 128 29732745757802362480960 7606488607191866616092617293356595839058432 1452 1436 1400 469 805
508449 128 29812905249891089618112 7487173085748470912934760790888645071974400 1462 1429 1394 405 836
508577 128 28790602373556861455896 7128067254203330747928758963291260436348224 1401 1405 1434 448 915
508705 128 30018536729757761030400 7594063721925340759856100046703933337067520 1473 1396 1490 460 998
508833 128 28873838734182028527968 7157216063596246688594038807850163755674624 1396 1359 1432 404 899
508961 128 30235932072870517165704 7852072173400530132878700375569615516456000 1478 1442 1397 393 881
509089 128 29658317981373938556168 7609863734734046436146460753681412349950272 1435 1466 1452 505 947
509217 128 28422666045454019841184 6860379375615399155976763645478114123324288 1388 1412 1389 488 857
509345 128 28030058255507846295608 6846628334494168866187436848718706916935488 1378 1468 1381 388 977
509473 128 30103934774229891189672 7762955785494795787910038059138743957631808 1436 1410 1445 456 766
509601 128 29386700054957615466672 7455120496797719737129445553702977795115264 1424 1463 1469 489 823
509729 128 29189674710040097695680 7300430954277223272949276332744758272853504 1462 1431 1330 450 949
509857 128 29014232187865514064560 7188792155339983805530337530238166036456704 1434 1379 1380 423 884
509985 128 29675826424636429972560 7813856692450576455554074393479151742911744 1460 1415 1408 495 877
510113 128 28941291581934806987880 7288220552367421736839438359033874670512192 1419 1427 1457 482 833
510241 128 29027609791258026454624 7101097347272965558040003995411369368521728 1443 1443 1465 564 897
510369 128 28380463858244550642936 6923463024847696277228775770980720231715648 1387 1492 1425 505 901
510497 128 29648759815093238841488 7629434149715778947699492707858454960424704 1435 1476 1413 484 897
510625 128 28502083679907781509632 7073247896639952788736340258145337386885120 1387 1391 1354 411 844
510753 128 29653572817565420491032 7420909421992964626053044631842034197941312 1475 1452 1441 488 921
510881 128 30148951073195511302928 7981191810069588071689174539064175080355072 1456 1419 1450 530 835
511009 128 29973140619240312469744 7635207628919909924151985606643153385679104 1454 1404 1396 379 896
511137 128 30283081331670238839792 7820718394991661770129587951110196642536704 1492 1471 1416 491 942
511265 128 29407680714456290950496 7475438030700935514952950280786649892967936 1440 1452 1395 464 865
511393 128 28415743692719042986368 6828173951575938789820629667123027379912192 1407 1395 1416 378 961
511521 128 30717053911361339167456 8179420061473035097671338089715595375381504 1465 1405 1367 472 851
511649 128 29988865484132882027888 7791025443560598649715322396366558136205568 1436 1412 1364 427 939
511777 128 30672741601652651333064 8102356507180805478771216797783642202118976 1499 1380 1453 512 900
511905 128 28463938057287520916680 7060743124355025600107921668897141833302848 1366 1382 1455 388 1013
512033 128 28764896338493481633720 7174973120276155988100286596202065952420928 1447 1442 1467 449 940
512161 128 28826645892335830493488 7206393192108395154677685086048653583169792 1398 1445 1431 452 940
512289 128 28637231284222564270576 7106328746968547305449427864609962862715136 1389 1418 1391 468 893
512417 128 27901491965614474797536 6758534378854078978207588218466578679434240 1369 1439 1429 464 840
512545 128 29928079696217261130688 7867455551670833313349573424718291746274816 1467 1438 1442 436 839
512673 128 29584414510280868256704 7636406537335225356872322479064466200055296 1468 1424 1390 399 846
512801 128 30331603342389015047896 7776361580228361153489742513930791751085632 1477 1379 1447 479 889
512929 128 31447180384666765086528 8543370890265129968240331765213143058290688 1514 1448 1476 436 910
513057 128 28489245884043254031576 7124718217829145511876922427570242545467200 1422 1440 1445 414 882
513185 128 29592173857947076789568 7568804835163139915365150483257350232974848 1462 1448 1413 435 896
513313 128 29862244622506052496480 7763523731963850215553488326370683000026112 1453 1381 1454 488 834
513441 128 30632951321953155557504 8102018768439247020283976702309788524621824 1523 1399 1480 441 810
513569 128 29166039363221880895616 7209461378826409320185435506267675801710080 1439 1456 1480 454 868
513697 128 29660363743292148173088 7605592534634387296789877088149138740249088 1449 1452 1450 483 858
513825 128 28180324522650034659808 6749446835012400435785697569896453598184448 1411 1395 1499 429 882
513953 128 29356067016520789296640 7246582211627805786097659407115087927830528 1418 1466 1444 490 790
514081 128 30142423262414032042016 7795890340566776506507492968129093075588096 1475 1429 1438 428 822
514209 128 28694568916935055621936 7090865514381502669873116766278520949198080 1405 1427 1459 450 996
514337 128 28378190161701528794832 6950753391404083786491675483564316281230592 1389 1429 1507 411 905
514465 128 30751647230282140836360 8126878145852836361130547981167620953433920 1466 1485 1441 485 852
514593 128 29828069843925750636640 7718235083722171977508205998153826101920768 1488 1456 1422 532 908
514721 128 29987822101234383837808 7627811432941427457490603798853224182330624 1457 1524 1420 479 939
514849 128 29755792593378337052976 7786634735916636178169024166120336573338368 1459 1395 1462 424 922
514977 128 29598145383383432100648 7388797278574596267568649523897575755197248 1465 1426 1419 500 863
515105 128 30463192904610368797906 7987383430473619068351270748139910908113028 1499 1460 1413 478 904
515233 128 29879427487434487163968 7692427713102521357329558045446857827088384 1469 1389 1388 481 883
515361 128 29744782939747398714144 7619792443540455834989135502439849622660096 1467 1436 1406 503 937
515489 128 29733219825877521654624 7548082349877267937427085370407240193598976 1452 1477 1454 440 871
515617 128 30439452006395343568048 7942325042412206280109291736741135895577856 1460 1406 1419 452 940
515745 128 30762917792724532568208 8154554927303633910917204383963623417522432 1483 1487 1394 471 883
515873 128 28502391571719496567380 7082777867886711753666162680762185715338128 1388 1452 1419 406 889
516001 128 29501002693711472588112 7417064425526719133795487894456232313241856 1424 1445 1431 383 885
516129 128 28310165337136528395232 6823659915858540956165334198875881088369664 1421 1434 1440 457 859
516257 128 29658588176736299065904 7604458131463889947824435729613642642400512 1447 1429 1422 449 960
516385 128 29419670569008192743616 7442020758879275762742949373642824212785152 1440 1407 1439 472 918
516513 128 28822399843115961424800 7091396624245060018915750792182976824080896 1429 1478 1441 479 825
516641 128 29817329087794382656400 7768608204237751505546800979985442988631296 1442 1478 1435 450 865
516769 128 30168689443186677493800 7751779926369097052417087610590833709920064 1476 1397 1453 479 861
516897 128 29553836190014497988928 7446206197341361111467878616968255349131264 1452 1424 1446 455 973
517025 128 28125658798692723249848 6738469988572969739541988073744455469283904 1397 1426 1503 476 866
517153 128 29236019117807185873440 7270850119748451333493058745935265307968512 1412 1468 1441 518 909
517281 128 29142103445397810487404 7256262272843831765066005574732402319123088 1428 1425 1357 443 897
517409 128 30396528617217676533888 7845837701885212339442248352952624867082240 1449 1452 1423 478 993
517537 128 30118230276422627698080 7611047543686972046422930252144491445277696 1476 1505 1428 440 917
517665 128 28628783656680850591344 7034974733573295542232949547317094605183232 1381 1488 1427 468 890
517793 128 29194161506405760658096 7391032303094024835432408822889697142520064 1401 1447 1415 447 866
517921 128 28585542504243309790368 6894110539444260695856966071715820340425728 1407 1399 1445 437 874
518049 128 28720496977373085153188 7059458214734326591902229064471304766144144 1419 1439 1491 446 820
518177 128 28914496885134235005464 7269453028886019016966098610271811978989120 1443 1384 1443 448 935
518305 128 29347355276199212059680 7336581370573705982479963653727144371127808 1431 1545 1495 441 991
518433 128 28807745551759327735984 7292557556205444258562400306935173670442240 1387 1468 1368 429 888
518561 128 28778516664462694354368 7103064343278174842629100268578665342486528 1403 1480 1373 492 869
518689 128 28631242705716110089888 6990761285885909790357411891794279691846656 1398 1457 1427 382 911
518817 128 29098865530936301155056 7299980505952674610903910181169950291609856 1455 1459 1396 437 929
518945 128 28514247504251042901680 7019790737171964494624911615411764227182848 1429 1419 1370 445 932
519073 128 29322984305712564912888 7411561978462309154799064214668866925340480 1437 1404 1473 466 879
519201 128 29817963972003358554528 7559444116535634388366118892778857238623232 1446 1460 1461 485 822
519329 128 29305655762459892891232 7302288247374470189741316466826399463070208 1436 1449 1501 454 890
519457 128 30179751543546974378608 7757538204700047757524814064095741452001536 1437 1464 1489 459 860
519585 128 29184793864226636658944 7260279120762757584802697096250336310679040 1437 1438 1445 422 918
519713 128 30252140171166917527904 7780827100547622459283542067324480273271808 1495 1425 1517 431 902
519841 128 30044807004594877959568 7785562909275623456242122572945749767620864 1472 1387 1504 506 872
519969 128 30375246236565927175824 7983831270530113591136809963683262088847104 1495 1419 1384 447 779
520097 128 29704624598798557841868 7435720282848143591860101042441092062917264 1465 1407 1511 426 859
520225 128 29587310310633492190240 7486792406043795741728311090444137569698816 1444 1467 1436 495 902
520353 128 29191990835347526340256 7273621166637441002979106030820847897371648 1439 1395 1402 391 907
520481 128 29695056371698273749120 7479246081581986256741342401714381818469888 1460 1449 1461 428 878
520609 128 30441770944770781480864 7817930919568596289982378583279934957933568 1489 1476 1471 378 887
520737 128 29469935820836572972176 7530478877138153651664101112625304354995456 1473 1501 1362 428 915
520865 128 29321766958201887887000 7429115436799361050812073170889284272848448 1451 1495 1446 453 936
520993 128 30308988606131171767312 7821545258715252897942525970478172963457280 1481 1413 1397 475 916
521121 128 29764991588619761220656 7513423232418403546748148534397239991245056 1453 1442 1479 438 946
521249 128 29491382460340099595864 7529127865779279757922909308098782164117056 1435 1455 1450 392 862
521377 128 30570343441325091645784 8011901369230505615841891884508883666515008 1470 1395 1421 446 909
521505 128 29871417987708541106208 7577241222376618093328966589652228545948160 1457 1398 1408 437 871
521633 128 29259766212633133631608 7250414989057020913670581190303691075428160 1454 1474 1394 427 914
521761 128 29182692291621805919128 7184282726497170230063791454067950616009280 1442 1488 1408 486 936
521889 128 28772580109939096096960 7110224836748042731523991598443853060485120 1397 1400 1477 541 971
522017 128 29136856510776190404524 7213079124622511117739764310133439780286864 1438 1449 1440 502 930
522145 128 28822967644839014964456 7079673667902901414237198377547206081731648 1433 1473 1345 427 901
522273 128 29341147861027456743328 7530371364868611925988569500897414293523456 1450 1455 1463 328 849
522401 128 28378256540870822405184 6765145114705710788828527217656249675759616 1425 1443 1405 487 901
522529 128 28702785029476329227096 7079747693608362625950653538153761983624768 1432 1385 1388 427 828
522657 128 28381978685436356364136 6875719817006354827884017836394805887612480 1369 1420 1406 461 917
522785 128 29639267953940273586080 7364446115233240530060039305387744687051264 1451 1477 1407 530 907
522913 128 27719932206101515818630 6665118114605211585932200514155334748672548 1386 1452 1488 393 858
523041 128 29620344276963445974912 7530025129415771560660922471930865159731200 1476 1426 1336 518 928
523169 128 30061026227763298597888 7812964421942183353978141717064380940722176 1492 1464 1491 390 843
523297 128 30018716631203687181492 7835459546662493776043757079708717473957008 1460 1390 1486 431 876
523425 128 28376335039179330516672 6998288207756869644590284287457361465634816 1397 1451 1384 409 866
523553 128 30160141590875018651072 7750805172828371114521847798206997322375168 1485 1467 1417 434 869
523681 128 29449598637964000019832 7508225388949905156888227120967301234752064 1462 1388 1423 476 923
523809 128 28824153885372858624784 7129043010056086633825676412476350211582208 1419 1460 1451 480 988
523937 128 30126222601074161368752 7874888248276662718812527919673680206328064 1472 1449 1357 558 920
524065 128 28307273727202141918096 6985442208198452890274235774030945494228224 1390 1461 1439 480 865
524193 128 28923736142412203801288 7057478166393425193470579716469762847347264 1420 1444 1398 455 871
524321 128 28746275120024977146688 7073838933680419992570535200363745380343808 1409 1373 1452 505 941
524449 128 29734040110055996933488 7585320471864969992067701444016594064151808 1456 1516 1428 420 916
524577 128 28037199362718834414144 6895246061331691559810634337382481862053888 1401 1426 1394 443 935
524705 128 29830370096250701646532 7870293652656788808415157315284725644755984 1466 1390 1410 427 858
524833 128 28888360475197755877344 7098309050536118822519324156754640789462016 1431 1455 1450 439 900
524961 128 29863866058578192183312 7547458352786836303548309961870787459053824 1471 1511 1377 434 931
525089 128 28844675776468919163776 7352821777239593446411719410319458873464832 1420 1442 1450 472 824
525217 128 29965767774388222063784 7740155282593505460785665641314677275636288 1462 1472 1555 392 912
525345 128 28207286907950438551376 6781894425122538031598694562947940309161216 1404 1474 1464 408 895
525473 128 28527093079018631805104 7076539162047960669217888442973627561880832 1404 1421 1451 423 920
525601 128 28780907110213737183328 7041885835664463369007100177745655179643904 1455 1404 1356 458 938
525729 128 30348474110342626222496 7942102365960235655809513029318206269950976 1454 1515 1449 428 909
525857 128 30511298797871523108200 7878324711745886863464361572186679988645440 1476 1390 1440 454 966
525985 128 29092931980048414357136 7013223601062221582372928995828741159419136 1426 1452 1430 526 906
526113 128 30584066596343856464112 8001522872463220635282318609495976136547584 1490 1443 1400 470 859
526241 128 29189682020012168267808 7335048548454333179518274484888250744986112 1407 1387 1416 511 882
526369 128 30372998267530151013568 7940834856474663556515164132489567675043840 1479 1447 1402 445 902
526497 128 29421080751078135882398 7425602817619662953466713099447669920888180 1458 1413 1358 459 903
526625 128 29748454341100221367936 7607897953275128892755319462301463852652544 1452 1486 1423 474 905
526753 128 28246058621144947171988 7018451984616895071777071608475388628301072 1376 1459 1430 468 831
526881 128 29086855649645443117224 7404512530832745643418669376265836095128384 1419 1485 1450 451 949
527009 128 28523198433407642154752 6857846057185468597879607376835692134901248 1370 1407 1436 464 856
527137 128 27999702606657370624096 6638642193617190048336318417583509507622400 1395 1440 1395 456 947
527265 128 30327799371215246132928 7916176245665013481274206507346194152527872 1468 1407 1411 461 856
527393 128 29752393367757566825152 7612894173141500417777235901559144433125376 1448 1434 1427 476 871
527521 128 29695579424798560840992 7646184513584852112067067940906315734832128 1441 1375 1513 413 866
527649 128 29538823173009304926420 7402043176836335719752311005409658074097168 1438 1433 1438 445 969
527777 128 28327470108844556376128 6971797098845815274775118578526978379649024 1399 1430 1455 412 853
527905 128 30560031081228020303744 7870928395100763520201144190051486400628736 1518 1419 1428 432 937
528033 128 28605326651760145306904 7004017759211251179103508013127207861275456 1411 1434 1449 423 882
528161 128 27861366369053130402688 6611020065022586531450739382065225320358400 1387 1407 1398 502 906
528289 128 28497556699941980045472 6963515427519348410074145353229163622331392 1383 1402 1486 412 873
528417 128 30485865784223508334696 7824635627700303209162237942174728336138816 1508 1411 1502 460 862
528545 128 28149422897347058670768 6807201581492602364559196360148473380366592 1394 1429 1418 457 923
528673 128 27814103353010401243984 6647783319984445470146758767296289386334464 1373 1423 1397 466 961
528801 128 29396482243897442200800 7272856391791549652489229735748110022255616 1458 1376 1433 486 887
528929 128 29339636838014557573032 7308100870573962144012566614541848037663552 1458 1445 1428 461 903
529057 128 28259517973125087169824 6874613540995574959993906430094897349245952 1445 1443 1484 452 913
529185 128 29114238837995986923068 7240772903627672242899287147813336209140880 1447 1428 1433 392 920
529313 128 29138790270532965102264 7441435845417157093800166994499760853590336 1442 1423 1441 408 926
529441 128 28287183511209086541488 6760829767199276975389602238563455273711872 1398 1435 1438 420 874
529569 128 30338638045981440601632 7841259076634900745552342204436047292675584 1486 1399 1394 523 841
529697 128 30147836118029757939232 7789300585060987933313584395531756259390976 1484 1463 1395 430 865
529825 128 29744406460217368669808 7646674142482330997081641602396032488901376 1455 1406 1416 484 846
529953 128 30934956366877625927344 8364756231495894478705867501705403512994560 1522 1420 1411 523 882
530081 128 30467327900720496523712 8005238402851759354282937491731628286351360 1464 1399 1407 462 878
530209 128 29442941892195323939760 7441766169171459979841466175650494389678336 1428 1428 1420 448 848
530337 128 29296176244306151620480 7372519531128370487561771878906881737041920 1433 1357 1382 428 912
530465 128 29676072541483857119176 7506754572279368728417899090365481195258432 1452 1428 1477 399 932
530593 128 28444740775116703205216 7163490964000946912202132689947378028700160 1396 1472 1448 487 881
```

### E.5 Fresh equal-G co-hit panel (`H-equal-G-transfer`, Section 5.2 item 2)

Preregistered seed `d4f8eefb18ac51a4`; 16,384 fresh uniform words; the exact 9,906,695-key universe of all 48 groups (key record SHA-256 `0bb02b3becca5282654b7314c4dbcce43ee2f252d046085d5ba1b3abd02c8c2a`), built by `equal_g_keys.py` from the frozen S6uv source (SHA-256 `214715637f979c51...`, 64,979 B), whose key builders (`_k4build_all48`, `_k4st`, `_k4tr`, `kw`, `k4_second`, `expand_w17`, `inF`) are AST-identical to the shipped experiment source (the filing changes only meter charges). Result: `sum min(N_k,3) = 366,628,574` over `162,311,290,880` key-trials, mean `0.002258798953617194` (below the uniform baseline `2.30658194e-3`, priced `PI_BAR = 2.31e-3`); `max N_k = 3`; `0` keys with `N_k >= 4` (`Q4_UB = 3.91e-4`, 6-way Bonferroni Clopper-Pearson as in 5.2). Reproduce: `python3 equal_g_keys.py` (keys), `cc -O2 equal_g_panel.c` run in three shards (start 0, 5462, 10923), `python3 combine.py`.

Sources (kept by SHA-256 to fit the review budget): `equal_g_keys.py` `361cec60ddbcc4db2dfc33e9d45ea482842bcb3a62f81e406322e9c4865b3df5`, `equal_g_panel.c` `009afcf260cc36a6f4e047a44a07f767698cb0c01e2fb4b0991eeffa0f024fda`, `combine.py` `1fcbc371bc5358e645c35b3ba5ea4320e8257430633970ea121c8a5e953d5ca4`; their recorded result:

`PANEL_RESULT.json` (SHA-256 `7ef194f4ecba8fd81e1ace29c310baba08ee4bcfe5713b98516a81e62720f80e`):

```
{
  "distinct_keys": 9906695,
  "key_record_sha256": "0bb02b3becca5282654b7314c4dbcce43ee2f252d046085d5ba1b3abd02c8c2a",
  "key_trials": 162311290880,
  "keys_with_N_ge_4": 0,
  "max_N": 3,
  "mean_min_N_3": "0.002258798953617193978415606819428679292135",
  "numerator_sum_min_N_3": 366628574,
  "schema": "tuple124-equal-g-panel-v1",
  "seed": "d4f8eefb18ac51a4",
  "shards": [
    {
      "keys": 9906695,
      "max_other": 3,
      "numerator": 122266990,
      "rows": 5462,
      "seed": "d4f8eefb18ac51a4",
      "start": 0,
      "tail_keys": 0,
      "tail_rows": 0
    },
    {
      "keys": 9906695,
      "max_other": 3,
      "numerator": 122190426,
      "rows": 5461,
      "seed": "d4f8eefb18ac51a4",
      "start": 5462,
      "tail_keys": 0,
      "tail_rows": 0
    },
    {
      "keys": 9906695,
      "max_other": 3,
      "numerator": 122171158,
      "rows": 5461,
      "seed": "d4f8eefb18ac51a4",
      "start": 10923,
      "tail_keys": 0,
      "tail_rows": 0
    }
  ],
  "source_sha256": {
    "research\\daybreaker\\T-d4f8eefb_combine.py": "1fcbc371bc5358e645c35b3ba5ea4320e8257430633970ea121c8a5e953d5ca4",
    "research\\daybreaker\\T-d4f8eefb_equal_g_keys.py": "361cec60ddbcc4db2dfc33e9d45ea482842bcb3a62f81e406322e9c4865b3df5",
    "research\\daybreaker\\T-d4f8eefb_equal_g_panel.c": "009afcf260cc36a6f4e047a44a07f767698cb0c01e2fb4b0991eeffa0f024fda"
  },
  "words": 16384,
  "words_with_any_N_ge_4": 0
}
```

## Boolean-gate ledger appendix (T46 staged variant) - HISTORICAL: describes the c677ed0a source and its legacy units; superseded for pricing by the gate-metered section below (its line numbers refer to c677ed0a, not the shipped program)
The source priced here is the all-point package L-5ab65eef07, SHA-256 `c677ed0a64b5eaa1a4b198e7209871bfb191b5195a897b38819992a1c5ccd70c`; its attack calls the custom SHA-256 compressor with n=39 rounds (source lines 46 and 464).
The target is sha256-r39 with D=59,073 (organizer GATE_LEDGER.md lines 58-69; cost-models/collision-gates-v2.json line 103); N=67,133 (GATE_LEDGER.md line 69) and time_log2=ceil_12(log2(B/D)) (GATE_LEDGER.md lines 38-56). Online compressions are 39-round target compressions charged N = 67,133 each inside the metered budget (G.4, G.14(c)); only the stage-1 campaign charges its compressions at the full SHA-256 cap 115,276.
Mach m.o counts modeled legacy word-RAM operations; primitives add 1/2/3 units and tick only partitions the total (source lines 401-422). Heterogeneous aggregates use published K=6,375, the largest old primitive cap.
The attack driver enforces `K4_GLOBAL_BUDGET=5485237543111719356458968063962`: each window receives at most the remaining budget, `run_window` enforces its supplied limit, and `k4_drive` stops when success or the global budget is reached (source lines 876-889).
The source's complete legacy-meter bound is `K4_N_TOTAL = K4_GLOBAL_BUDGET + K4_BW*K4_DRV + K4_SETUP_PRICED + 2812*2^43 = 5485237938897373773047995683226`; the program asserts that exact value (source lines 863-880 and 896).
The aggregate `K4_N_TOTAL` is charged wholly at neutral K=6,375. This intentionally retains the legacy 2,812-unit charges for compressions inside that aggregate; no hash charge is subtracted from it, so the ledger is conservative.
Each online target compression is precharged 2,812 m.o (ws line 464); each K4 equality charges both calls before execution (source lines 601-603). Thus the online bound is ceil(K4_GLOBAL_BUDGET/2812).
Preprocessing stage 1 (the published 160 B SFS pair, H3-advice-construction): the bounded campaign runs at most 2^43 candidate pairs, 2^44 literal 39-round compressions (it needs 93 x 2^36 = 2^42.54 pair constructions, one candidate pair each, plus 93 x 14 x 2^24 screens, line 186); each pair is the exhibited `stage1_sfs_step` (source line 97): two literal hash calls at the sha256-compression cap 115,276 plus 97,330 metered gates, 327,882 gates measured in `r39-transplant-claw` trial 0 (`stage1_gates`). Direct component: 2^43 x 327,882 = 2,884,080,572,307,603,456 gates.
Preprocessing stage 2 (Tuple-124, 60 B; line 187): 307 x (2^32 x 8,192 + 1,140,000,000 x 6,375) = 13,032,724,731,271,424 gates, every step exhibited (`stage2_t124_step`, the metered setup build, one compare and one store per tuple). Direct component.
Online compressions are 39-round target compressions charged N = 67,133 each inside the metered budget (G.4); every preprocessing compression is inside the stage-1 component.
Memory remains bounded by 866,419 bytes (G.11), so the ledger sets `memory_log2_bytes=20` (source lines 864-895; existing proof lines 181-189).
(Historical, c677ed0a appendix; the u22p ledger is G.28.) The preprocessing is priced by the two direct components of lines 1120-1121; all non-hash old-meter units use K; stage-1 compression calls use the full SHA-256 compression cap 115,276 and online target compressions N = 67,133 (G.4).
(Historical, c677ed0a appendix; the u22p ledger is G.28.) The ledger sets `target_compressions.count=0` because every r39 compression in the charged attack and preprocessing is charged as gates inside the direct components instead (stage 1 at 115,276, online at N = 67,133 inside the metered budget); no attack compression is omitted.
The remaining compression call sites are in correctness/evidence harnesses (`_verify_smc_hit` and organizer experiment routines), not the scored `k4_drive` attack; GATE_LEDGER.md excludes test harnesses and evidence analysis from attack cost.

## Gate-metered program and direct gate component (Wren T-2dfba5c3; supersedes the K-blanket appendix above for pricing)
G.0 The priced program is `experiments/r39joint_gate_v7.py`, an exact source rewrite of the all-point source c677ed0a in which `m.o` counts Boolean gates at the published caps of `hashsmash-operation-gate-caps-v7` (`old_word_ram_primitive_caps`), and the attack algorithm is unchanged except as stated in G.6; to fit the 65,536 B source limit, comments and blank lines are removed and five behavior-preserving compactions applied (unused Mach.sr and Attack.wr removed, whitespace, shorter private names, rr/rrc delegating to rl/rlc, a diagnostic counter removed), with identical gate counts and claws on three KAT windows; the v4 program (G.13) additionally drops the spaces after commas and around `&` and the parentheses of `GK*(n)` / `GB*(n)` (abstract syntax tree identical, checked). Mentions of r39joint_k8_s6uv_stamp_gatefull.py in the sections above (and in the claim's heuristics) denote source c677ed0a, of which experiments/r39joint_gate_v7.py is this gate-metered rewrite; the legacy file is no longer shipped.
G.1 Meter: `x`, `a`, `r` add 256 (xor256/and256/or256); `ad`, `sb` add 1,274 (add/subtract mod 2^256); `ne` adds 511 (not-equal256); `jeq`, `jne` add 511 + 192 (equal256 + branch_if); `jz`, `jnz` add 255 + 192 (an exhibited 256-bit OR-reduction of 255 gates, as in G.22(c), + branch_if); `jge` adds 1,021 + 192 (unsigned-order256 + branch_if); caps v7 l.6659, l.6676, l.7340 (G.27); `sl`, `sr`, `rl`, `rr` add 6,144 (variable-rotate256, which is at least variable-logical-shift256 6,137); `n`, `mv`, `ld`, `st` add 0 (not256, move256, one-word load/store at a supplied address).
G.2 Fixed-amount methods `slc`, `src`, `rlc`, `rrc` add 0 (fixed-shift256/fixed-rotate256); they are used only at the 71 call sites whose amount is a numeric literal or a loop index of an unrolled `for` loop (`j` in `range(nbits)`, `range(7)`, `range(7,20)`; `fK` in `range(topk,3,-1)`; `k*42` with `k` in `range(6)`), so the amount is fixed wiring per unrolled iteration.
G.3 Compiled step kernels are straight-line lists of 256-bit register records `R[d] = R[a] op R[b]` with op in {xor, and, or, not}; a kernel call adds `256 x #(xor/and/or records)` and not records add 0.
G.4 Each online compression is a 39-round target compression and adds the sha256-r39 target-compression price N = 67,133 (GSHA): one per head (`ws`) and two per K4 equality check; the equality comparison of the two 8-word outputs and its branch are charged separately (G.36). The offline stages count their 39-round compressions in target_compressions at N = 67,133 (2^44 in the stage-1 campaign, G.26a, plus 4,096 pair recomputations in G.26c); the shipped stage1_sfs_step KAT charges them at the full 115,276 cap, which only overstates the KAT meter.
G.5 Direct legacy charges `m.o += e` are multiplied by GB = 1,532 on the 32 audited lines whose unmetered work is only loads, stores, moves, fixed shifts, multiplication by a constant power of two, and/or/xor, add/subtract, compares and branches (each legacy unit there is at most one such primitive, each priced at most 1,532, the old-primitive conditional-branch256 cap kept here as a conservative unit), and by K = 6,375 on every other line; every such line is audited in G.23 (its host operations, priced at the published integer_caps_by_width and old-primitive caps, are below its charge).
G.6 Program changes with the same results: (i) [removed in this entry: the shipped program has no cap batching; every cap() call executes its guard and is charged, on the organizer script path; the G.24 panel ran an earlier build by import, where a cap-batching wrapper was active, and G.34 prices that difference]; (ii) the lane move in `stage2` uses `p ^ ((p ^ (0 - [p & lowq != 0])) & lowr)` in place of a variable rotate by `r - q` (only bit r of the mask is used and it equals bit q of p); (iii) `_find_lane` computes the lowest set lane with four 64-bit `ctz` (312 each) combined by `equal64` 127, `select64` 192 and `add64` 314 (caps v7 `integer_caps_by_width` 64), unit-tested equal to the original on 200,000 values; (iv) the bucket-record extraction shift `k*42` is a fixed shift.
G.7 Per-unit bound: every price in G.1-G.6 is at most K = 6,375 gates per legacy unit of the source it replaces (a hash call is 115,276 against 2,812 units), so the cap guards reserve K x R gates and the source's per-interval bounds hold unchanged.
G.8 Driver: `k4_budget_cap(spent) = min(WMAX_G, K4_GLOBAL_G - spent)` and `k4_drive` adds ops + xc of every window and stops at `K4_GLOBAL_G = G_BW x MEAN_G` (G_BW: G.13), with WMAX_G = 312,983,285,760 gates (preregistered as the legacy cap 489,036,384 x 640 before any capped run) and MEAN_G = 106,718,872,045 in G.41 (history u22q9 was 139,617,506,977 in G.24, G.34) (E.1g.3, G.22).
G.9 Identity: uncapped, the gate program and the unit program visit the same claws (36/36 claw fingerprints equal on seeds 6,000,000..6,000,035; check-mode assertions pass); the meter feeds back only through the caps. The 16 experiment KATs run on this program; against the legacy program under identical requests their message outputs are identical, and observations differ only in meter-valued fields (ops, k4_ops) and in one capped-window KAT, where the gate reserves (K x R) stop the window earlier, so that KAT asserts the kept claws are a stamp-order prefix of those stamped at or under W (and the screen-draw cost assert is K x 69 or K x 72). For gate v4 (G.13): uncapped, the v4 gate program and its unit-metered 3-core source (build a7e7ecb6) give equal claw fingerprints on 36/36 windows (seeds 6,000,000..6,000,035, window 2^26, 1,258 claws each); its KATs are in G.13 (d).
G.10 Direct gate component (u22k values below; the u22p values are in G.28): G = G_BW x MEAN_G + G_BW x 32 x 6,375 + 1,140,000,000 x 6,375 = 1,078,552,970,328,020,673,515,857,115,336,190 gates (G_BW = 7,156,761,936,740,754,557,490, the r1 row of the final section; MEAN_G = 150,703,840,631, E.1g.3 and G.22; setup 1,140,000,000 legacy units at K for the three core builds, `K4_SETUP <= K4_SETUP_PRICED` asserted), a program-enforced limit (G.8's counter and stop); no measured mix is scaled and no work moves between categories; online compressions are inside G (G.4), so the separate online-compression category is not charged; preprocessing (2^43 compressions at the hash cap) and the Tuple-124 offline search are charged as in the K-blanket ledger.
G.12 Loop bounds in experiments/r39joint_gate_v7.py (same loops as the legacy source, renumbered): the while True at line 587 (ws) exits by break on an accepted kernel or return with skip after at most P.KTRY = 32 kernel tries and P.DTRY = 8,192 screen drops; the while True at line 846 (stage2 wheel scan) and the nested one at line 846 (linked-list walk of at most 128 lanes) are the loops bounded in Section 6.3 (each pass consumes a lane or queue record, or executes a charged hard-cap guard).
G.11 Memory (u22k historical program; the u22q11 peak is G.41, 982,265 B; history u22q9 was G.25 (e), 1,043,965 B): peak 866,419 B <= 2^20, memory_log2_bytes = 20 (code counted at its stored size, convention C; Wren's census, evidence L-fca922aad3, rerun on the shipped program). Counted machine: the peak is the whole working set of the counted machine - the register file (256 x 32 B), the lane array, scratch planes and register save, tables, buffers, scalars and the code itself - so no separate process stack or executable image exists to add. Byte account (Phase W; every item is resident at once and no reuse is claimed, so the sum is the live peak). Data, 801,365 B: the v2 parent's items of Section 4.3 other than its two code-census rows (distinguished-point table 20,480 x 32 = 655,360; pair queue 5,152; K4_FAM 52 x 18 x 32 = 29,952; register file and lane array 16,384; wheel, pair records, stage-1 save and free stack 6,272; kernel image reservation 2 x 1,024 x 5 = 10,240; k4q scratch planes and register save 7,456; K4_Q metadata 5,416; claw dedupe table 15,556; scalars, counters, transient compression/output and module data 11,609; k4D 30,208 and reserve 2,560), plus the two added cores' tables of G.13 (a) (K4_FAM 52 -> 71 blocks, 19 x 18 x 32 = 10,944; their K4_Q metadata 2 x (48 x 16 + 1,088 x 4) = 10,240; Wren T-3bc461f8, L-96e7bd9439), plus the 2,048-slot k4d table of G.13 (b) (keys 2,048 x 8 = 16,384 and bitmap 8 x 32 = 256 against 12,288 and 192: +4,160), minus the packed k4D buffer (1,258 x 8 = 10,064 against 944 x 32 = 30,208: -20,144). Code, 65,054 B: every code object executed in a traced production window of the shipped program (seed 9,400,001, window 2^26, sys.setprofile, nested code included: 124 code objects - the Attack methods, the kernel generator, every Mach method and metered helper and the other module functions, 10,553 bytecode instructions) at its stored CPython bytecode size (co_code with inline caches) 62,718 B, plus its 73 distinct integer constants at 32 B, 2,336 B. Total 801,365 + 65,054 = 866,419 B. Without a coverage argument, all 236 code objects of the module (setup, KAT and builder code included: 123,398 B) and its 152 integer constants (4,864 B) give the static bound 929,627 B <= 2^20 (method of Wren M-5f6b4c07). The program's own K4_MEM expression (experiments/r39joint_gate_v7.py lines 996-978, last terms at line 999, (16384+256+3076)+11609+1258*8+2560; line 982 asserts K4_MEM <= 2^20) keeps the parent's two code-census rows (walk 147,996 and k4 97,760 B) and evaluates to 1,047,121 B = 2^19.997997, the k4_mem value its r39-transplant-claw KAT prints; it is larger than the peak above and also <= 2^20. Supersession: the itemization of Section 4.3 and the memory figures of Sections 1 and 5 (1,041,921 B, headroom 6,655 B, k4D 944 x 32 B) describe the v2 parent. Preprocessing (lines 1142-1143) peaks below 586 KiB (line 189).
G.13 Gate v4 changes (Wren T-3bc461f8; other changes follow). (a) Three dense cores: the K4 tables cover the three sigma0(W11) bright classes, each built by the same exact algebraic DFA count as Tuple 124: shipped core E11 base 0x08226d10 / T11 class 0x1fff41a0 with 62,955,816 entries; X1 base 0x0820e510 / class 0xdfff41a0 with 11,848,800 entries; X2 base 0x0820e110 / class 0xdfff3e60 with 5,217,792 entries; 80,022,408 in total (144 groups and 3,264 classes, asserted). A claw is dispatched to the core of its E11 base. The F8 filter density per claw is 9/128 on all three cores (measured within one standard error). No further core of these classes exists: R2_MASK fixes 7 E11 bits, K4_CUBE frees 13 and the design bits are 12 (13 + 12 + 7 = 32), so the base scan covered all 2^25 R2-consistent E11 values. (b) Claw gate 1,258: the k4d first-seen table has 2,048 slots (hash x >> 21, bitmap 8 words, init charge 8,229 legacy units) and admits at most 1,258 claws per window; the k4D buffer is packed at 1,258 x 8 B; K4_MEM <= 2^20 is asserted (G.11). (c) Window count: the driver uses G_BW (K4_BW stays the superseded legacy row's constant). G_BW = ceil(lam / mu) with lam = (-ln(0.61 - 2^-40) + 2^-40) / (1 - DIV_G), DIV_G (this gate row's divisor) as in the Exact row above except ESW1 = 1,257 (every E.1g window keeps exactly s_w = 1,258 claws, so the claw-weighted sum s_w(s_w - 1) / sum s_w is 1,257; the Exact row's 890.7352 is the 944-claw panel's), i.e. DIV_G = 3,113,266/2^33 + PI_BAR/2 + Q4 + 1,257 x MU_D x EPS_KEY/2^33 with the Exact row's registered points PI_BAR = 0.002258798953617194, Q4 = 0, MU_D = 3,183,547.15 and EPS_KEY = 3/368,640 (not the H-cross-claw bound 3.420144954141558e-05, which enters only DIV_bound of Section 6.1) = 0.001495622529732567726624247618, and mu = R x 1,258 x EN4 x 2^-32 x 2^lpt4, where R = 1 (the held-out point: the E.1g panel kept 1,258 of 1,258 claws in each of its 8,192 windows, no claw stamp above WMAX_G, E.1g.2; the legacy row's 0.9999930171643273 belongs to the 944-claw S6uv law), EN4 = 4,424,756.50 x 80,022,408 / 62,955,816 = 5,624,256.700027 (equal per-entry F8 density, (a)), and lpt4 = -74.325029 + log2((62,955,816 + 11,848,800 x 2^-0.0245 + 5,217,792 x 2^-0.0068) / 80,022,408) = -74.329074 - 0.004045 (cut4 used p_tail = 2^(-74.368666 + 0.040754), its base LCB times the E22 LCB; U22 now prices p_tail = 2^-74.325029 (G.22). The pre-U22 point 2^-74.3632592 x 2^0.042878 = 2^-74.320381 is reported; the X1 and X2 tail offsets, +0.0245 and +0.0068 bit against the shipped class, from a paired tail panel of 2,048 seeds per class, weighted by entries). Result: superseded by the r1 row of the final section. (d) The 16 experiment KATs run on the v4 program: the 14 mate KATs give stdout byte-identical to the v2 program; r39-transplant-claw and r39k4-window-small pass every internal assertion and differ only in the K4 observations that the three cores change (k4_lanes 34,176 vs 25,856, k4_mem 1,047,121, k4_setup 1,104,379,233; u22l 1,138,636,785 <= 1,140,000,000, G.23c).
G.14 Gate v5 width audit (Wren T-6a96a2b5; G_BW of G.13 are unchanged; only the meter's prices change, each to the cap of the operation as executed, rules "Every executed operation, in its real unit": 256-bit word operations at the old-primitive caps, fixed-width integer operations at integer_caps_by_width). (a) Scalar compare/branch sites: new Mach methods jz6, jnz6, jeq6 (i64 equal 127 + wasm branch_if 192 = 319), jge6 (i64 unsigned_compare 253 + branch_if 192 = 445), ad6 and sb6 (i64 add/subtract 314) replace jz/jnz/jeq (2,043), jge (2,553) and ad/sb (1,274) at 25 call sites whose operands are bounded by construction: 42-bit records (masked by M42 / ML / M31), 11-bit keys, queue/wheel/free-slot counters (< 2^11), the 64-bit pair word pw (masked by M64), the iteration counter and it << 20 (< 2^47); every new method asserts at run time that each operand (and each add result) is below 2^64 and that no subtraction wraps, so its value equals the 256-bit method's value at every call. (b) 22 GB lines whose legacy units are scalar bookkeeping (counter and index updates, moves of 256-bit values, loads and stores at a supplied address, fixed shifts) are charged GW = 314 per unit: under the gate-RAM model a word access at a supplied address costs 0 and its address add is one i64 add (314), moves and fixed shifts cost 0, and every other unit on those lines is one i64 primitive of at most 314 gates (add/subtract 314, unsigned_compare 253, equal 127, select 192, and/or/xor 64, branch_if 192); the lines that build 256-bit lane broadcasts or merge the 256-bit bucket word keep GB = 1,532. (c) Each online 39-round compression is charged the registered sha256-r39 target-compression price N = 67,133 instead of the 64-round hash cap 115,276. (d) To stay within 65,536 B the source drops the spaces around ==, +, >> and << (abstract syntax tree identical, checked). Controls: uncapped, the v5 program and the unit-metered 3-core source give equal claw fingerprints on 36/36 windows (seeds 6,000,000..6,000,035, 2^26); the 16 KATs pass (rc 0; stdout identical to v4 except the meter-valued fields of r39k4-window-small); no width assertion fired on any panel window.
G.15 Gate v6 (Wren T-1f6737e6; prices of G.14 unchanged): the window runs the accepted try's kernels (`s.ks = ks_try`) and no second build; `xor_opt` is not run. Generator charge per build (G.19): from v8e the kernel generator `make_kernels_folded` is metered per build: every generator primitive, loop iteration, array initialization, freelist scan (u22k: explicit scan, same charge, G.23b) and emitted record executes through a `Mach` method that charges its operations at the i64 caps of G.14 (b), so each build is charged the operations it executes (Wren T-8f8cdf4e, L-4d8355c634: at most 41,008,878 gates per build on 300 chaining values, kernels identical with and without the meter). Every build, accepted or rejected, is metered: `experiments/r39joint_gate_v7.py` line 604 runs `make_kernels_folded(..., m)` on the window's `Mach` before the KCAP accept test at line 606, and line 607 adds GK x 142 on a rejected build in addition, so a rejected build pays its metered generator operations plus GK x 142 (Wren M-c55ceca9).
G.16 Gate v7 (Wren T-16948e9c; G_BW of G.13 and every price of G.14 are unchanged except the two items below): (a) KCAP 679 -> 700. The window setup accepts a chaining value's kernels when the first direction has at most KCAP records (and both at most RCAP = 206 registers); a rejected build pays its metered generator operations plus GK x 142 (G.15) and the window draws a new chaining value. Raising the cap to 700 changes only which chaining values are accepted, never how a window walks, and the accepted kernels stay inside the 2 x 1,024-record image reservation of G.11. (b) The k4q entry lump m.o += GK*624 becomes m.o += GB*6. In the legacy unit source the lump stood for "Entry + w2b + WB" (Section 4.2: 748 units, exact hand count 721), but in the gate program those words are computed by metered Mach methods (mS0, mS1, mCH, s32 and the x, a, ad and sb primitives: 18,116 gates per call on seed 8,704,102) and WB by its own GB x 3 per word (82,728 gates). The only executed work left unmetered at k4q entry is the six state-word reads (cv[0], cv[1], cv[2], cv[4], cv[5], c[1]) and the call/return, now charged GB = 1,532 each (9,192 gates instead of 3,978,000). This is a change of the meter only: the claws, stamps and results are identical.
G.17 Gate v8a (Wren T-73f51b63; G_BW of G.13 and every price of G.14-G.16 are unchanged; both steps carry forward): two scalar-bookkeeping steps execute as metered `Mach` operations charged GW = 314 per legacy unit under G.14 (b), the rule already applied to 22 GB lines. (a) k4q per-family setup: the v7 line `m.o += GK*13; r0 = (lo22_w17 - u - w)&M` becomes `r0 = m.fam(lo22_w17,u,w)`; `Mach.fam(a,b,c)` returns (a - b - c) & M and charges GW x 13: the two i64 subtractions and the mask (the r0 word), the four family-tuple loads (lo22, lo22_w17, blks, gidx) at a supplied address with their address adds, and the loop step, 13 legacy units, each one i64 primitive at most GW; buf0 stays GB x 3 per word. It runs for the 12 families of the 3 cores on every k4q call, one call per claw. (b) Window table init: the v7 line `s.tab = [0] * s.W; m.o += GK*(4 * s.W)` becomes `s.tab = m.zt(s.W)`; `Mach.zt(n)` returns the n zero words of the W = 20,480-word distinguished-point table and charges GW x 4 per word: one store of the zero word at a supplied address and the loop step (address add, compare, branch); it runs once per window. The executed work and the claws are unchanged; each window with 1,258 claws falls by exactly 1,258 x 12 x 13 x (6,375 - 314) + 4 x 20,480 x (6,375 - 314) = 1,685,976,248 gates. Controls: on seeds 9,400,001 and 8,704,097 the v8a program gives the claw fingerprint of v7 and exactly its gates minus 1,685,976,248.
G.18 Gate v8d (Wren T-73f51b63, metered form T-9890e910; G_BW of G.13 and every price of G.14-G.17 are unchanged; these operations carry forward): three more lumped charges are replaced by the operations they stand for, each metered by a `Mach` method at the cap of the operation as executed (G.14 (b)); no line changes the `m.o` counter alone. (a) Lane broadcast of one scalar bit (WB, buf0 and the two stage words b1, b2; each word was charged GB x 3 = 4,596): the word is ONES if (v >> q) & 1 else 0 with v a scalar of at most 64 bits and q a constant, computed as a fixed shift (0), an i64 and (64) and one 256-bit subtraction 0 - bit (1,274) = 1,338 gates. The k4s survivor bit-gather (was GK x 127 = 809,625 per survivor): with lo = h2 & -h2, the one-hot lane word already in hand, bit b of x is (y[b] & lo) != 0, i.e. per bit a 256-bit and (256), a not-equal (511) and an i64 or (64) = 831 gates, 26,592 for 32 bits; check mode asserts x equals the bit-gather it replaces. (b) The k4q word derivation kw and its two filters (were GK x 563 and GK x 560 = 3,589,125 and 3,570,000 gates per call) execute op by op on 32-bit values in 64-bit words: i64 xor/and 64, add/subtract 314 plus the 32-bit mask 64 = 378, a 32-bit fixed rotate as two fixed shifts and an or = 64, equality 127 plus branch 192 = 319, fixed shifts 0; a kw call is a constant 40,760 gates (no data-dependent branch); check mode asserts the metered words and both filters equal kw on every call, and a unit test matches them on 200,000 seeded random inputs (0 mismatches). (c) Two constant-mask rotates rotl(2^k - 1, l) (k = 25 in the main walk, k = 20 in qins) are built from the one-hot lane word 2^l already in hand as (rotl(2^l, k) - 2^l - ((l + k) >> 8)) mod 2^256 (the last term is the wrap borrow): a fixed rotate (0), two 256-bit subtractions (2 x 1,274) and an i64 add (314) = 2,862 gates instead of 6,144; the identity holds on all 512 cases (l < 256, k in {20, 25}) and check mode asserts low == 1 << l on every qins call. Each change is meter-only: v8a-v8d give the same claw fingerprint on every compared window; on seed 8,704,097 the window falls 201,018,186,391 -> 194,292,136,657 (Wren panels gh13-gh15); the v8d program passes check mode at 2^22 and the 16 experiment KATs; its held-out panel is superseded.
G.19 Gate v8e (Wren T-8f8cdf4e; G_BW of G.13 and every price of G.14-G.18 are unchanged; Wren's v8e program 23129789 is retained): the kernel generator `make_kernels_folded` is metered per build. The flat charge `m.o += GK*gops` (GK x GCAP = 3,665,625,000 gates per accepted build, G.15) is removed; each generator primitive returns its value from a `Mach` method that charges the operations it executes at the i64 caps of G.14 (b): Gen.add 1,256, Gen.X 1,718, Gen.A 2,700, Gen.full 8,000 and mux0 3,100 gates per call; each loop iteration (the build_folded loops, the while-reduction, the allocate, output and gates-field passes) 759 gates plus its listed body operations; 314 per stored word of an array initialization; the freelist sort and pop at their executed length; 1,256 per emitted record; every build, accepted or rejected, runs on the meter (shipped program line 604, before the accept test at line 606), and a rejected build pays its metered operations plus GK x 142 (line 607), which replaces G.16's GK x (GCAP + 142). Measured (Wren, evidence L-4d8355c634): on 300 chaining values the kernels (records, register count, dppol) are identical with and without the meter and a build costs mean 37,584,672 and at most 41,008,878 gates; the claws equal the v8d program in check mode at 2^22 (seeds 9,500,001..9,500,004) and uncapped at 2^26 on seed 9,400,001 (193,263,765,258 -> 189,633,151,408 gates); the 16 experiment KATs pass on 256 trials each. Its held-out panel (L-6a55906016) is superseded by G.22 (f).
G.20 Gates v8f and v8g (Wren T-73f51b63; G_BW of G.13 and every price of G.14-G.19 are unchanged; this package's m.jgs charge and KAT self-check carry forward). (a) v8f (program 2a8ce10c, evidence L-2895802faf) reuses in `hit()` the stored `bl` for m.a(et, ML), which equals bl whenever it is evaluated (et = 0 only on the break, where m.jz6(et) skips it): one 256-bit and (256 gates) less per evaluation; same claws, seed 9,400,001 189,633,151,408 -> 189,567,073,200 (Luna, L-ed22c2c26e). (b) v8g (program 1796fde7, evidence L-9f6a67c8c6) is v8f with every host-Python test and counter of the window-setup loop ws() executed through charged `Mach` methods, values unchanged: the screen test S > 5, two per screened draw (shipped program lines 596 and 583), as m.jgs(S, 6), a signed i64 compare and branch (Mach line 531) charged 447 gates, the organizer caps-v7 signed_compare of integer_caps_by_width "64" (255, scoring-policies/hashsmash-operation-gate-caps-v7.json line 7137) plus wasm branch_if (192, line 7340) (Wren's v8g charged 445; this package raises it to 447, its only change to her charges); drops += 1 as m.ad6 (314), drops >= P.DTRY as m.jge6 (unsigned compare 253 + branch 192 = 445), the kcap select as m.sel64 (192), the accept test len(recs) <= kcap and both nreg <= RCAP as three m.jge6, tries += 1 as m.ad6 and tries >= P.KTRY as m.jge6. Measured (Wren): the accepted chaining value equals v8f's on 200 of 200 seeds (setup only); check mode at 2^22 passes. (c) The v8f held-out panel (L-ee481ba6fc) and its controls are superseded by the v8s panel of G.22 (f). (d) KAT self-check: the r39k4-window-small harness asserts the charge of each recorded screen span (shipped program lines 595-597); v8g adds one m.jgs(S, 6) test (447 gates, (b)) inside that span (line 596), so line 1353 now asserts span = GK x (69 + 3 x [S > 5]) + 447, measured on 753 of 753 records over 4 seeds (v8f +0, v8g +447 on both branches; the v8n program and the shipped v8s program +447 on 753 of 753). The check changes no charge.
G.21 Gates v8h-v8n (Wren T-ce405361, T-87a39e08, T-f28e472e, T-1d8e397f, T-6a71e97e, T-c298399a; G_BW of G.13 and every price of G.14-G.20 are unchanged except at the variable shift and rotate sites below, and every value is unchanged). Wren's v8n program c387fa1d (evidence L-6d64244ffc; her patches v8g -> v8h -> ... -> v8n replay to it byte for byte) is retained in G.22; package constants, self-check, and DP minima are retained; the screen test m.jgs is charged 445 on the biased value S + 28 (G.25(a)). Unit: a 2-to-1 multiplexer per bit is 3 gates (the caps' select, 192 at width 64, G.14), an and 1, a not 0 (G.3); a b-stage barrel over 256 bits is b x 768, so G.1's variable-rotate256 6,144 is the 8-stage barrel. Each new `Mach` method asserts its precondition on every call (a violation stops the program, never an under-charge). (a) v8h (c3d58730, L-a6367a1678): a rotate whose amount is slc(x, t) (amount mod 256 a multiple of 2^t, for left and right rotates) runs only the stages of its mask bits: rlm/rrm charge popcount(mask) x 768. (b) v8i (7a72f04b, L-90a2309b13): variable shifts by amounts with a structural mask, slm(a, k, mk) = popcount(mk) x 768: in hit, ms and ts in {42k : k = 0..5} (mask 0xFE) and g << 6 with g in {1, 2, 3} (0xC0); in stage2, q & 127 (0x7F); in iter1, nl and nl2 have no structural cap, so a charged m.jge6(nl, 64) (445) guards the 3-stage path (0x38) and nl >= 64 pays the full 6,144. (c) v8j (f48aa958, L-0639cf8e6e): in hit, wd adds values below 2^28 (r < 2^25 by its mask), so the i64 ad6 (314, result asserted < 2^64) replaces ad (1,274); in hg, jge(HL, 256) with HL >= 0 is jnz(src(HL, 8)) (fixed shift 0, zero test and branch 2,043 against 2,553). (d) v8k (49ba1684, L-c28559e4b1): sl(1, q) at 6 sites is an n-to-2^n one-hot decoder, onehot(q, n) asserting 0 <= q < 2^n: D(1) = 0, D(2) = 4, D(n) = D(ceil(n/2)) + D(floor(n/2)) + 2^n, D(7) = 164, D(8) = 304. (e) v8l (13a23581, L-f69937100b): 11 rotate-then-mask sites keep only the w output bits the mask keeps: rxm(a, k, mk, w) charges 3 x the fewest 2-to-1 multiplexers over all stage orders (masks 0xFF/0xF0/0xE0/0xF8/0xC0 at w = 25/16/32/8/64: 1,341, 720, 672, 744, 576; at w = 256 it gives popcount(mk) x 768); the and with the field mask that follows stays charged. (f) v8m (3ce3b8fe, L-665a77dd60): two rotates of values below 2^20 (hit: n = idc, and hit returns when n >= 2^20; qins: every caller passes a value masked to 20 bits) use rln(a, k, 20) asserting a < 2^20: per stage an output bit with two possibly nonzero sources is a multiplexer (3), with one an and (1), with none 0; the fewest over stage orders is 985 (6,144 at w = 256). (g) v8n (c387fa1d, L-6d64244ffc): the two hit table updates shift v left by ts in {42k}; fsel42 charges the guard jnz(src(v, 42)) (2,043); when v < 2^42 the six targets are disjoint 42-bit fields, so the shift is 6 x 42 ands plus D(3) = 12, 264 gates, else slm(v, ts, 0xFE) (5,376). The fixed shifts src(HL, 8) and src(v, 42) bring G.2's literal-amount call sites to 73. Each step keeps the claw fingerprint and passes check mode at 2^22 (Wren's KAT logs); seed 9,400,001 (her 445 builds) falls 189,568,459,128 -> 166,041,629,782 over the seven steps. (h) The v8n held-out panel (L-4d62e345ab) and its controls are superseded by G.22 (f).
G.22 Gates v8o-v8s (Wren T-94ee861d, T-ffdb3a35, T-1d49e2c0, T-4f99f125, T-6152567d; G_BW of G.13 and every price of G.14-G.21 are unchanged except at the sites below, and every value is unchanged). The shipped `experiments/r39joint_gate_v7.py` is Wren's v8s program f113a68c (evidence L-59b6223327; her patches v8n -> v8o -> ... -> v8s replay to it byte for byte) with the package constants G_BW and MEAN_G, m.jgs at 447 (G.20 (b)), the self-check of G.20 (d), and every stage-order minimum (G.21 (e), (f); (a), (b) below) computed by an exact dynamic program over the set of stages already applied (a stage's cost depends only on that set; (a) has the body of G.21 (f), and G.21 (e) is (b)'s kept-set minimum at the kept set {0..w-1}), which reproduces Wren's exhaustive values (asserted at import) and keeps each experiment's import under a second. Units of G.21; an or is 1 gate and a not 0 (G.3); a bit fanned out to many wires is wiring, 0 like the fixed shifts of G.2. Each new `Mach` method asserts its precondition on every call (a violation stops the program, never an under-charge). (a) v8o (550fbec6, L-3b3a401f83): six stage2 rotates are narrow in value and masked in amount; rlmn(a, k, mk, w) asserts a < 2^w and k mod 256 within the mask and charges the forward-support minimum of G.21 (f) over the mask's stages only: w = 16, mask 0xF0 (head and hd are 16-bit fields, q + 1 <= 256): 480; w = 37, 0xE0 (iB < 2^20 or-ed with hd << 21): 498; w = 8, 0xF8 (the lane index < 256, and 255, whose rotate's not replaces the rotate of ONES^255, since a not is free and commutes with a rotate): 496 (control: w = 256 gives popcount(mask) x 768, the rlm price). (b) v8p (3968439e, L-47d1525abc): ex's final rotate (claw path only) gathers lanes l and l + 128, so after the right rotate by l only output bits 0..31 and 128..159 can be nonzero, and the caller reads exactly those; rx2 charges the field-extract minimum over stage orders for that kept set, 2,256 (6,144 for the full set), and asserts no output bit outside it. (c) v8q (083fa804, L-5c9dd12203): in stage2, sb(0, ne(x, 0)) is the 1-bit or-reduction x != 0 broadcast to 256 bits: nz 255 + bc1 0 (fanout), was 1,785; in _find_lane, fZ & -fZ isolates the lowest set bit by a prefix-or chain and an and with its not: lsb 511, was 1,530. (d) v8r (830b4081, L-e1f1ed3568): _find_lane's lane index from that one-hot bit: index bit b is the or of the 128 positions with bit b set, enc8 = 8 x 127 = 1,016 (asserts a one-hot input; every caller passes a nonzero fZ), was 4 ctz64 + 3 x (eq64 + sel64 + add64) = 3,147. (e) v8s (f113a68c, L-59b6223327): Attack.cap's meter test m.o + GK x R > wmax runs on values below 2^64 (asserted on every call): add 314 + unsigned compare 253 at width 64 (caps v7) = 567, was add256 + compare256 = 2,295. Each step keeps the claw fingerprint and passes check mode at 2^22 (Wren's KAT logs); seed 9,400,001 (her 445 builds) falls 166,041,629,782 -> 154,471,961,864 over the five steps. (f) Held-out panel (Wren, evidence L-a4a8557aa8): E.1g below is build f113a68c on E.1g's seeds, 8,192 of 8,192 windows with 1,258 claws each; paired per window, the gates fall by a mean log2 of -0.103328 against the v8n panel of G.21 and -0.293529 against the v8f panel of G.20. The package's m.jgs adds 2 gates per call over that build, only in ws(); measured setup-only on all 8,192 seeds (the accepted chaining value equal on every seed) it adds 6,294,404 gates in total (mean 768.360, at most 8,384 per window), which E.1g.3 adds window by window. Controls: the shipped program gives exactly 154,471,965,224 and 155,689,617,106 gates on seeds 9,400,001 and 8,704,097 (build f113a68c: 154,471,961,864 and 155,689,617,010, the first E.1g record; differences 3,360 and 96, as measured setup-only) with the v8a claw fingerprints.
### E.1g Held-out gate panel (premise for MEAN_G; same seeds as E.1)
E.1g.1 Gate program v8s (G.13-G.22; build f113a68c, Wren's v8s, which differs from the shipped program only in the m.jgs charge of G.20 (b), whose exact per-window difference E.1g.3 adds (G.22 (f)), in the G_BW and MEAN_G constants and in the KAT self-check of G.20 (d); the panel build carried research G_BW and MEAN_G constants, which only set the global stop and are not reached in a single window), 8,192 windows, seeds 8,704,097..8,712,288 in order, window 2^26, uncapped; each record is the gates of one seed (layout: E.1g.4), where gates is the full window gate cost (at least the cost to the 1,258th claw; every window completed 1,258 claws).
E.1g.2 Mean 150,572,752,056.095 gates per window (sum 1233491984843532 / 8,192), sample s.d. 4.042216e+09, maximum 164829637226; no claw stamp exceeds WMAX_G (retention 1.000000; maximum window 0.527 x WMAX_G); every window completed 1,258 claws.
E.1g.3 (history: the earlier rows used) MEAN_G as the v8s held-out mean 150,572,752,056.095 (E.1g.2; the registered point, as for R and EN under H-global-cost-transfer clause (pp); p_tail is charged at its lower bound of G.13 (c)) plus the per-window Hoeffding term WMAX_G x sqrt(ln(2^40) / (2 x G_BW)) = 13.786, plus the exact m.jgs difference of G.22 (f), 6,294,404 / 8,192 = 768.360 per window (each window of the shipped program costs its record plus its own difference), rounded up: 150,572,752,839. Budget margin: every window costs at most WMAX_G (G.8), so for G_BW independent windows P(sum of window gates > G_BW x MEAN_G) <= exp(-2 (G_BW x 13.786)^2 / (G_BW x WMAX_G^2)) = 2^-40 by Hoeffding; this is the delta = 2^-40 already reserved in lam (G.13 (c); the legacy row's B = BW x 443,491,598 + 489,036,384 x sqrt(BW x ln(2^40) / 2), Section 6.2, is the same construction), so k4_drive reaches G_BW windows except with probability 2^-40 and the 0.39 success bound holds. (The 6-way Bonferroni 99% upper bound, z = 2.9352, of the shipped program's windows would be 150,703,840,631.) The r1 row charges MEAN_G at this upper bound.
E.1g.4 (history; superseded for pricing by the u22q panel of G.24) The v8s record block of 8,192 records (block SHA-256 ce994b5f8e884cc7d3bad2885b5578b094cf0879e689c1e58b65d35e20c4700c, 107,008 bytes) is the record file of evidence L-a4a8557aa8, SHA-256 690217e365e815393df0c96d9186814a65440bea1dba489d83d7b069f7313bfc (172,032 bytes); it is no longer reproduced here because it no longer prices anything.


## U22 derivative pricing (T-1f2cb897; staged copy only)

U22 point row: history only.

The r1 row below controls.


## r1 ruling correction (2026-12-03)

The U22 point-priced row in the preceding historical derivative is superseded. The controlling tail exponent uses the five-carrier base LCB `-74.368666`, E22 one-sided 99% lower endpoint `+0.040754`, and U22 one-sided 99% lower endpoint `+0.002883`, hence `p_tail=2^-74.325029`. Re-evaluating the exact G.13(c) formula at its unrounded constants, with the cross-claw term at the accepted ceiling EPS_KEY = 2^-7 (H-cross-claw, organizer experiments r39-mate-01..13; DIV_G = 3,113,266/2^33 + PI_BAR/2 + Q4 + 1,257 x MU_D x 2^-7/2^33), gives `G_BW=7,156,761,936,740,754,557,490`; `MEAN_G=150,703,840,631` (the 6-way Bonferroni 99% upper bound of E.1g.3, not the sample-point mean). Direct gates are `1,078,552,970,328,020,673,515,857,115,336,190`; preprocessing stage 1 is `2^43*327,882` (line 1120) and stage 2 `307*(2^32*8,192+1,140,000,000*6,375)` (line 1121); total `N=1,078,552,970,328,023,570,629,154,154,211,070`, `D=59,073`, historical superseded upward-12dp `time_log2=93.882512903648` (was the r1 row before Section G; G.28 u22q9 supersedes it). Hoeffding margin: E.1g.3's 2^-40 tail needs 13.786 gates per window above the point mean (-> 150,572,752,839 with the 768.360 difference); the charged MEAN_G is 131,087,792 above that. The three confidence endpoints combine to at least 97% joint coverage by the union bound under their sampling models. The statistic remains conditional on the declared seed-sampling and transfer premises, not an unconditional algorithmic probability lower bound (the run's own coin is seed0, G.31).

### E.6 X1/X2 paired tail panel (`H2-entries clause (x12)`)

Preregistered (prereg SHA-256 `04fedec6...a56bfd`); E.4's estimator per core, paired seeds 920001..922048.

| core (entries) | hits | cls01 | mean p01 | s.e. | 99% LCB |
|---|---|---|---|---|---|
| shipped (62,955,816) | 91,264 | 22,782 | 2^-74.44264 | 0.0109 | 2^-74.46834 |
| X1 (11,848,800) | 91,731 | 23,172 | 2^-74.41815 | 0.0106 | 2^-74.44313 |
| X2 (5,217,792) | 92,139 | 22,955 | 2^-74.43583 | 0.0106 | 2^-74.46068 |

Paired log2 ratio vs shipped: X1 +0.0245 (s.e. 0.0142), X2 +0.0068 (s.e. 0.0145); one-sided 99% lower endpoints -0.008534, -0.026932; entry-weighted -0.003003 bit. The charged -0.004045 is below it.
G.23 Line audit of the meter (caps v7 integer_caps_by_width 32: add/sub 154, logic 32, compare <= 127, multiply 5,798; width 64: add/sub 314, logic 64, compare <= 255; fixed shifts, moves, loads, stores 0; compare-and-branch as jge6 445 / jge 1,213). Per K-priced window line: host operations, their gates (upper count), charge:
- L600-601 screen: k4_scr = consts (12 add/sub, 16 logic, 3 fixed rotations) + c5 (1 add, 3 logic) + 3 pop32_swar (1,084 each) + combine (6 constant multiplies done as shift+add, 3 and, 5 add/sub incl. the +28 bias) + call: <= 7,600, charged 72 x 6,375 = 459,000.
- L614 rejected build: <= 1,400, charged 142 x 6,375 (the build itself is metered, G.23b).
- L617-620: consts + 6 stores <= 2,600 (charged 140 K); 2 add/sub + and + move <= 350 (8 K per record); zero stores + loop control <= 1,000 per word (one K per queue word; zt 4 x 314 per word); 7 moves (5 K).
- L621-622 32 loads/stores + loop control <= 32 x 759 (64 K); L624/619 256 x (load + store [+ or]) + loop control <= 256 x 823 (2-3 K per lane).
- L655-655 k4d: each counted unit o is one 64-bit shift, and, load, store, add or compare-branch (<= 1,532), charged o x 6,375.
- L656 append <= 314 (14 x 6,375); L658 compare-branch + store <= 445 (6,375).
- L718 lo = h2 & -h2 (1,274 + 256), its index (enc8 8 x 127), h2 ^= lo (256): <= 2,802, charged 3 x 6,375. L725 3 add/sub + or + and <= 526, charged 4 x 6,375.
- L790-791, L806-813, L818-825, L829, L830-837: each unmetered step is a load, store, move, 64-bit add (314) or compare-branch (445); each line's charge (two or more 314 units, or 1,532 / 6,375 units) is at least the sum of its steps.
- L848 stage-2 start: 32 + WHEEL/16 zero stores + the fs table (4 words, 32 fixed shifts + 32 or each) <= 4,096 (22 K). L850 9 loads (18 x 314). L852 7 moves (4 K). L959-965 cap: add64 + 2 compare-branches + raise <= 1,204 (567 per call, 3 K on the stop).
G.23b Kernel build (per accepted chaining value, `make_kernels_folded`): every generator step charges a flat price that covers its host work: gad 1,256 (1 add + 1 store), gX 1,718 (3 compare-branches 1,335 + 1 xor + 2 stores), gA 2,700 (up to 6 compare-branches 2,670), gM 3,100, gL 759 + k per loop step (loop control 759 + the step's stated k), gZ 314 per zeroed slot, gR 1,256 per emitted record (4 fields packed by 3 fixed shifts + 3 or + 1 store + loop control 759 <= 950), gF 8,000 (an explicit 3-element split plus `full`'s selection: <= 9 compare-branches + moves <= 4,500), gS n (bit_length(n) + 1) x 445 + 314 n (an explicit scan for the smallest free register + swap-remove <= 1,204 n). No sort or filter call remains; the remaining dictionaries are fixed-key records (fields at fixed offsets). The emitted records are executed as straight-line code; each executed xor/and/or record is charged 256 and a not record 0 (G.3). These are the prices the measured panels used: on the KATs `r39k4-window-small` and `r39-transplant-claw` trials 0-1 the u22k program returns the u22j program's messages, claws and meter totals, so MEAN_G (G.22) is unchanged.
G.23c Setup (once per run): module-load constants, helpers (`expand`, `traj`, `compress`, `k4_second`, `BA`/`BE`/`Wp_`), and `_k4build_all48` across all 3 `(E11_BASE, T11)` cores (`K4_BLKS3 = 71`, `K4_NG3 = 144`, `K4_NC3 = 3,264`) are lowered 100% to static flat fixed-size integer arrays with zero recursion, zero list comprehensions/generators, zero slicing, zero `.append()`/`.pop()`/`.extend()`, and zero dynamic lists: `_mpx` is a 16-word literal list and `K4_DL` is a 16-word literal tuple; `_K4TM` is 5 literal 256-bit mask pairs; `_K4LV_N[99]` and `_K4LV_I[396]` are preallocated once; `_k4tr` operates in-place on 32-word `W_`; `_shell_f` runs an iterative non-recursive in-place Shell sort `(256..1)` / `(32..1)` across parallel flat arrays (`fk_a`, `fa_a`, `fe_a`, `ft_a`, `fc_a`, capacity `2,048`); `_k4st_flat` steps transitions directly into fixed `16`-slot scratch buffers (`cp`, `Vv`, `pm`, `pb`, `qm`, `qb`, `ov`, `op`, swapping references instead of copying); and the depth-`0..18` DFS runs iteratively with static flat transition buffers (`tr_c[13,824]`, `tr_v[221,184]`, `tr_p[221,184]`, filled during `i < 18`) and static cursor (`sk_sv`, `sk_mk`, `sk_cnt`, `sk_pf`, `sk_dr`), eliminating dynamic `trans[18]` lists and matching DFS prefix order (`x=0` then `x=1`) bit-for-bit. Every static allocation (`4` ops/slot), flat RAM load/store (`4` ops), comparison, branch, bitmask step (`(L.bit_length()+255)>>8` word-scaled), Shell sort step, transpose (`80*32+64`), and output word copy is explicitly accumulated into `_K4_BUILD_OPS = 283,361,816` (`0` to `2`), and `K4_SETUP = _K4_BUILD_OPS + 65,536 = 283,427,352` (`<= K4_SETUP_PRICED = 1,140,000,000` legacy units at `K = 6,375`, `G.10`, leaving `856,572,648` units of headroom), which also conservatively covers the two module-load 39-round traces (`L42-44`, `5,616` ops), `_K4LV` initialization (`~2,000` ops), and the `48`-group `h4ok` check (`3,072` ops). Output tables (`_K4_CORES`, `K4_Q`, `K4_FAM`, `_CORE_TABS`) match the original builder bit-for-bit.
G.24 Extra counter `m.xc` (u22p). Work that the accounting review asked to see exhibited but that the cap guards do not need is charged on a second counter `Mach.xc`. It never feeds `m.o`. Since this entry (5c4177d6 accounting) every guard (`cap`, `wsg`, `Mach.ck`) checks m.o + m.xc + the next block's ops bound + XGR <= wmax BEFORE the block runs, where historically in u22q9 XGR was GW x 40 + 17,466 x K4_BLKS3 + 4,096 = 1,256,742 (superseded by G.41 XGR = GW x 40 + 17,466 x K4_BLKS3 + XEQ + 32,768 = 1,342,789 to cover V2 + XEQ inside g15 across all K4_BLKS3 blocks), the largest xc that any block between two guards can add (derived from every xc site: the k4q prefix walk GW x 40 + 17,466 per block over K4_BLKS3 = 71 blocks; one HR draw 2 x (GSHA + GW); kernel build 256 per record; walk 1,100 and stage-2 626 per step; guards 192 / 445 / 759; measured largest gap over a full 2^26 window 1,252,838), and `cap()` also asserts after each block that xc grew by at most XGR. So the window total ops + xc never passes wmax, the global total never passes K4_GLOBAL_G, and the ledger's one-XC_MAX term is a conservative surplus. No panel window and no KAT reaches a cap, so ops, xc, claws and stamps are unchanged. It holds:
(a) the HR generator's compressions (`HR.blk16`, L573-575: GSHA + GW per compression, two compressions per 16-word block, G.35);
(b) the success rebuild of the second message: per k4_w17 event 16 metered `d3` word operations (378 each) + 16 x (314 + 445) = 18,192 gates, plus 2 x 16 x GW for the stored message once on success;
(c) the cap() charge shortfall per call, the stage-2 raw step shortfall, run_window loop control, per-block LM/y, kernel-build exec/format and list growth (audit items X3, X4, X5, X7, X9, LM/y), each at its integer_caps_by_width price.
Every window reports `xc` next to `ops` (observation `xc`). The priced window cost is `ops + xc` (including `K4_INIT = 640 x 6,375 = 4,080,000` gates per window, G.31). In `u22q9`, `MEAN_G` (history `74e0103f` u22q9 was `139,617,506,977`, superseded by G.41 `u22q11`) replaces the earlier historical `u22p_fab2` import-wrapped point/Bonferroni estimate and 1.005 path margin (history: `139,042,514,713.82` -> `139,156,057,612` on `L-a556e504d8` -> `139,851,817,501`) with Wren's completed 8,192-seed no-wrapper `r6b` HR panel (`L-bd6ef745c9` / `R-e52eb057`, build `c97905c3`, seeds `9,999,001..10,007,192`, all 8,192 windows completed with 1,258 claws: `mean(o + xc + 4,080,000) = 139,495,290,894.740967`, `sample sd = 3,513,252,426.688996`, standalone 6-way Bonferroni + Hoeffding `139,609,224,558`) plus the measured `XEQ` delta (`R:/research/sha256-r39/evidence/LODESTAR_XEQ_20261204/`, `N = 125` paired seeds covering `9,999,001..9,999,128` excluding the 3 missing seeds `9,999,022-9,999,024`: `delta_o = 0` on all 125 seeds, `delta_xc` mean `106,947`, sample `sd = 107,176.428663`, max `573,750` at seed `9,999,063`), using an equal split `alpha_M/2 = 0.01/12` on each of the two independent sample terms (`t_{8191,1-0.01/12} = 3.14502508`, `t_{124,1-0.01/12} = 3.21437934`; sum `= 139,617,506,961.81` -> `ceil + 15` Hoeffding `= 139,617,506,977`, G.34), where `15` is `ceil((WMAX_G + XC_MAX) x sqrt(ln(2^40) / (2 x G_BW)))` (`XC_MAX = WMAX_G / 32 = 9,780,727,680`). Every window costs at most `WMAX_G + XC_MAX`, so `G_BW` independent windows fit `G_BW x MEAN_G` except with probability `<= 2^-40` (E.1g.3, F-COST-002). The `u22q9` build (`686794d6`) preserves exact `ops`, `xc`, `n_stamps = 1,258`, and `claw_fp` identically to `u22q8`/`u22q8f` across all 16 organizer experiments (`orgout.py`, `16/16 SAME`) and all 16 confirmation HR seeds (`9,999,001..9,999,016` vs `LODESTAR_XEQ_20261204/res2`, `delta_o = 0`, `delta_xc = 0`, `G.39`).
G.25 u22q9 program (Wren's v8x line, build ac5ddeb0, plus the u22k-u22q9 fixes listed in G.23/G.24/G.27/G.38/G.39; G_BW of G.13 unchanged). (a) Distinguished-point table 26,112 words (Wren T-0532e2e1 sweep winner, v8x build ac5ddeb0 T-74ede467, library record L-656edbd9c3), table index (51 r) >> 16; screen test: k4_scr returns S+28 in [0,104] (S in [-28,76]) and the program compares S+28 >= 34, so the unsigned-order + branch price 445 is exact (CHECKS (i)). (b) KCAP 700 -> 680 (Wren library record L-060f114351, R:/research/sha256-r39/result/L-060f114351__T-b27092e3/AGG_KCAP_OUT.txt: 512 seeds, no window with n_stamps != 1,258). (c) The m.xc counter of G.24. (d) Equality chain: u22p at KCAP 700 equals v8x on 8 check windows (checks_xc.jsonl); X3-X9 leaves m.o equal on 4 windows (xc_measure.log); u22q8 -> u22q9 keeps ops and xc byte-identical on all 16 organizer experiments (orgout.py) and all 16 HR replay seeds `9,999,001..9,999,016` vs `LODESTAR_XEQ_20261204/res2` (G.39). KATs r39-transplant-claw and r39k4-window-small pass on trials 0 and 1. (e) Memory (G.11 basis, convention C): data `1,227,345 - 245,756` (the parent's two code-census rows) `= 981,589 B`, plus (history u22q9) stored code `59,880 B` (`132` executed code objects, `10,663` instructions) and `78 x 32 = 2,496 B` of distinct integer constants `= 1,043,965 B <= 2^20` (history headroom **`4,611 B`**, `>= 4 KiB` bought via semantics-preserving bytecode deduplication in G.39); `memory_log2_bytes = 20` (Wren `census_v8g.py` variant C, Python `3.14.4`, seed `9,400,001` at `2^26`, run on the final frozen `u22q9` program `686794d61b591130a64f725f3e11859f21823b3221733f7c5aae9b7813dc3c25`: staged evidence `q9_census26.log`). History: earlier u22q9 asserted 59880+32*78; u22q11 asserts `K4_MEM - (4111*36 + 2592*36 + 4448) + 41380 + 32*54 <= 1<<20` at import (`L878`, G.41).

## G.26 Offline advice stages (u22p): exhibited, guarded and charged
G.26 replaces the earlier preprocessing description (Section 4.4) for pricing. Every offline stage is a numbered flat-array word-RAM listing on the charged machine (the shipped Python is a harness for the online program and its experiments; RAND is a 0-gate oracle draw). Each stage has a hard counter or guard; counts are program-enforced limits or worst cases, priced at K = 6,375 per operation, and the stage-1 compression calls as target compressions at N = 67,133. Selection is the exact-shape rule: of the enumerated tuples, the one whose build equals the shape the online program asserts (4 families, 48 groups, 1,088 classes, 52 blocks, 12,928 prefixes) is kept; realized, exactly one tuple matches (Tuple 124) and the tie rule never fires. The shape constants, T11 cores, domain bits and the domain centre BC12/BC13 are declared nonuniform advice (47 B, G.26f).

### G.26a Stage 1 (the 160 B SFS pair), Neon R38-R39 listing
#### STAGE1_SFS_PSEUDO.md — Stage-1 SFS Collision Campaign Listing (`STAGE1_SFS`) for `u22p`

- **Author:** Neon R38-R39 (`AG-081ccbb4`, seat `research-r39`), split with Wren (`C-a8502b4d`, `T-6c36b101`, `CH15`)
- **Date:** 2026-12-04
- **Companion files:** `R:/research/sha256-r39/inputs/u22p_z_1204/STAGE2_PSEUDO.md` (Wren: `RESID`, `TUPLE_GEN`, `BASECUBE`, `DERIVE_FIB`) and `R:/research/sha256-r39/inputs/u22p_z_1204/STAGE2_SCORE_PSEUDO.md` (Neon: `STAGE2_SCORE` driver, `DERIVE_AW`, F11 body, flat-array `SETUP_BUILD`, keep rule, exact gate-ledger totals).
- **Exhibit form:** Matches the judge-accepted `af429d1e` Section 2.2.3 (`STAGE3_SFS`) / Section 3.0 flat-array word-RAM exhibit (`AF429_STAGES.md`). Moves offline preprocessing out of `direct_gate_components` into `neutral_caps` (`K = 6,375`) + `target_compressions` (`N = 67,133`), citing `proof.md` lines only (no `source:` citations).

---

##### 0. Charged Machine Model vs. Host Verification Harness (Section 3.0 Form)

All offline advice stages (`STAGE1_SFS -> TUPLE_GEN -> STAGE2_SCORE`) execute on a standalone 256-bit gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`):
- **Architectural state:** `512` 256-bit registers (`<= 96` live in `STAGE1_SFS`), pre-provisioned static flat 256-bit word-addressable RAM `MEM[0..32767]` (`2^20 = 1,048,576 B = 32,768` words), compile-time ROM constants (`K[0..38]`, `IV`, `K4_DL[0..15]`, published `ePrint 2026/1120` Table-23 step-14..17 differential core `(BA[14..17], BE[14..17], W_CORE[8..15], G16, W17PUB)`), and the `0`-gate `RAND` oracle (`independent-uniform-random256`).
- **Zero host overhead:** zero module imports, zero dynamic memory allocation, zero heap/GC, zero recursion, zero I/O, zero Python containers or `append`/`pop` in these offline listings (the online program is the metered Python program of G.23-G.25, whose host containers are charged on m.xc, G.24). The shipped Python file (`experiments/r39joint_gate_v7.py` / `u22p_z.py`) is a host verification harness emulating this machine; `import random` is host-only.
- **Primitive accounting:** every non-compression instruction is an old-word-RAM primitive covered by neutral cap `K = 6,375` (`ADD`, `SUB`, `XOR`, `AND`, `OR`, `NOT`, `ROR`/`SHR`/`SHL` by constant, `EQ`/`NE`/`LTU`, `BNZ`, `HALT`). Every static RAM `LD(base, i)` or `ST(base, i, v)` explicitly charges **`4` primitives** (`ADD` effective address + `LTU` bounds check + `BNZ` bounds trap + `0`-gate 256-bit transfer). Every 39-round SHA-256 compression `COMPRESS39` is charged exclusively in `target_compressions` (`N = 67,133`).

---

##### 1. Why Stage 1 Runs First and Stores Up to `SLOT_CAP = 2^10 = 1,024` Hits

Unlike `af429d1e` (where tuples are generated before Stage 3), our `k = 8` tuple system (`STAGE2_PSEUDO.md` Sec 0) solves `E[12..15]` against the Stage-1 pair's step-16..19 states `(BA/BE/CA/CE[16..19], G16, W17PUB)`. Therefore the offline order is strictly:
1. **`STAGE1_SFS`** runs the full campaign of `LIM1 = 2^43 = 8,796,093,022,208` candidates and **stores every verified 39-round SFS collision hit** into static array `SFS_HITS[0..1023]` up to hard slot cap **`SLOT_CAP = 2^10 = 1,024`** (`C-4df56916`, `C-145eb238`).
2. For each stored pair `p = 0 .. n_hits - 1` (hard cap `p < 1,024`), the offline driver runs **`TUPLE_GEN`** (`STAGE2_PSEUDO.md` Sec 1) followed by **`STAGE2_SCORE`** (`STAGE2_SCORE_PSEUDO.md`) and keeps the global best `(pair, tuple, 3 core bases, K4_CUBE, FIB, score)` in `BEST_ADV[0..7]` (`256 B`).
3. Before entering Phase W (online walk), **`SFS_HITS` and all Stage-1/Stage-2 scratch arrays are zeroed/released** so only `BEST_ADV[0..7]` (`256 B`) persists into Phase S / Phase W.

This eliminates any "select from 93 without scoring" gap and requires **no** pair-equivalence assumption for selection: every stored hit is explicitly fed into `TUPLE_GEN + STAGE2_SCORE`, and the counted cost uses the hard slot cap **`SLOT_CAP = 2^10 = 1,024`** (`C-145eb238 (b)`), not the empirical `93`.

---

##### 2. Candidate Parameterization & Realized Support (KAT-Verified)

Fixing the `ePrint 2026/1120` Table-23 step-14..17 state and message core in ROM:
- `A_hi[0..3] = BA[14..17]`, `E_hi[0..3] = BE[14..17]`, `W_CORE[8..15] = _mpx[8..15]`, `G16 = Wp[16]`, `W17PUB = Wp[17]`, and message differences `K4_DL[0..15]` (nonzero only at indices `8..12`).

For **any** six free 32-bit message words `(W[2], W[3], W[4], W[5], W[6], W[7]) in (Z/2^32)^6` drawn uniformly by `0`-gate `RAND`:
1. `W[1] = (W17PUB - s1(W[15]) - W[10] - s0(W[2])) & M32`
2. `W[0] = (G16 - s1(W[14]) - W[9] - s0(W[1])) & M32`
3. Unrolled 14-step register-only `INVERT_DOWNWARD` (`r = 13` down to `0`) computes `(A[0..13], E[0..13])`, setting `CV[0..7] = (A[3], A[2], A[1], A[0], E[3], E[2], E[1], E[0])`.
4. `W2[i] = (W[i] + K4_DL[i]) & M32` (`i = 0..15`).

**KAT controls (verified in `verify_stage1_stage2.py`, `u22p_z.py`):**
- Setting `W[2..7] = _mpx[2..7]` reconstructs `(CV_PUB, _mpx, M_PUB)` **bit-for-bit**, and `compress(CV_PUB, _mpx, 39) == compress(CV_PUB, M_PUB, 39)` holds. Thus the shipped 160 B Table-23 SFS collision pair lies inside the full uniform `(Z/2^32)^6` support of `RAND` with zero bit-masking or secret restriction.
- Across 32/32 independent random draws of `W[2..7]`, `INVERT_DOWNWARD` preserves `(A1[14..21], E1[14..21], A2[14..21], E2[14..21], W[8..17], G16, W17PUB)` bit-for-bit while re-randomizing `W[18..38]`.

---

##### 3. Complete Numbered Flat-Array Word-RAM Listing: `STAGE1_SFS`

Every non-compression helper macro is expanded strictly into old-word-RAM primitives:
- `S0(x)` = `3 ROR + 2 XOR` (`5` ops; conservatively `8` ops with masks, matching `af429d1e` B.1).
- `S1(x)` = `3 ROR + 2 XOR` (`5` ops; conservatively `8` ops).
- `s0(x)` = `2 ROR + 1 SHR + 2 XOR` (`5` ops; conservatively `8` ops).
- `s1(x)` = `2 ROR + 1 SHR + 2 XOR` (`5` ops; conservatively `8` ops).
- `CH(e, f, g)` = `AND + NOT + AND + XOR` (`4` ops).
- `MAJ(a, b, c)` = `3 AND + 2 XOR` (`5` ops; or `(a&(b|c))|(b&c)` = `4` ops).

```text
00  ; Pre-loop setup (fixed, <= 128 ops; covered by S1_FIXED = 2^25 = 33,554,432 ops):
01  LOAD ROM core -> regs: A[14..17]=BA[14..17], E[14..17]=BE[14..17], W[8..15]=W_CORE[8..15], G16, W17PUB
02  c17 := (W17PUB - s1(W[15]) - W[10]) & M32                     ; s1 [8] + 2*(SUB+AND) [4] = 12 ops
03  c16 := (G16    - s1(W[14]) - W[9])  & M32                     ; s1 [8] + 2*(SUB+AND) [4] = 12 ops
04  LDI cand, 0; LDI n_hits, 0; LDI LIM1, 8796093022208           ; LIM1 = 2^43 (3 ops)
05  LDI SLOT_CAP, 1024                                            ; SLOT_CAP = 2^10 (1 op)
06
07  S1_LOOP:                                                      ; executed <= LIM1 = 2^43 times
08    RAND r_cand                                                 ; 0-gate independent-uniform-random256 (192 bits -> W[2..7])
09    ; Unpack W[2..7] from r_cand: W[2+q] = (r_cand >> (32*q)) & M32 (q = 0..5)
10    ;   5 SHR + 6 AND = 11 ops
11    ; Solve W[1], W[0] from c17, c16 (fixes W[16]=G16, W[17]=W17PUB):
12    ;   W[1] = (c17 - s0(W[2])) & M32; W[0] = (c16 - s0(W[1])) & M32
13    ;   2*s0 [16] + 2*(SUB+AND) [4] = 20 ops
14    ; Unrolled 14-step register-only INVERT_DOWNWARD (r = 13 down to 0):
15    ;   Per round r:
16    ;     T2   = (S0(A[r+3]) + MAJ(A[r+3], A[r+2], A[r+1])) & M32 ; 8 + 4 + 2 = 14 ops
17    ;     T1   = (A[r+4] - T2) & M32                              ; 2 ops
18    ;     A[r] = (E[r+4] - T1) & M32                              ; 2 ops
19    ;     E[r] = (T1 - S1(E[r+3]) - CH(E[r+3], E[r+2], E[r+1]) - K[r] - W[r]) & M32 ; 8 + 4 + 8 = 20 ops
20    ;   Total INVERT_DOWNWARD = 14 * 38 = 532 ops
21    ;   CV[0..7] = (A[3], A[2], A[1], A[0], E[3], E[2], E[1], E[0]) (register aliasing, 0 ops)
22    ; Build second message block W2[0..15] = (W[i] + K4_DL[i]) & M32:
23    ;   16 ADD + 16 AND = 32 ops
24    COMPRESS39 H1[0..7], CV[0..7], W[0..15]                     ; 1 literal target compression (target_compressions)
25    COMPRESS39 H2[0..7], CV[0..7], W2[0..15]                    ; 1 literal target compression (target_compressions)
26    ; Compare all 8 digest words H1[0..7] == H2[0..7]:
27    ;   8 EQ + 7 AND = 15 ops -> eq_all in {0, 1}
28    EQ z, eq_all, 0; BNZ z, S1_NEXT                             ; 2 ops (skip store on miss)
29
30    ; Hit path (executed ONLY when H1 == H2; capped at SLOT_CAP = 1,024 stored hits):
31    LTU g_slot, n_hits, SLOT_CAP; BNZ g_slot, S1_STORE          ; 2 ops (if n_hits == 1024, skip to S1_DONE)
32    BNZ 1, S1_DONE                                              ; 1 op (hard exit once 1,024 slots full)
33  S1_STORE:
34    ; Pack (CV[0..7], W[0..15]) into 3 256-bit words (8 x 32-bit each):
35    ;   w0 = pack(CV[0..7]), w1 = pack(W[0..7]), w2 = pack(W[8..15]) ; 21 SHL + 21 OR = 42 ops
36    ;   base = 3 * n_hits = (n_hits << 1) + n_hits                ; 2 ops
37    ;   ST SFS_HITS[base+0], w0; ST SFS_HITS[base+1], w1; ST SFS_HITS[base+2], w2 ; 2 ADD + 3*4 ST = 14 ops
38    ;   ADD n_hits, n_hits, 1                                     ; 1 op
39    ;   Total hit store = 62 <= 128 ops/hit -> <= 1,024 * 128 = 131,072 ops across entire run (inside S1_FIXED)
40
41  S1_NEXT:
42    ADD cand, cand, 1; LTU g_c, cand, LIM1; BNZ g_c, S1_LOOP    ; 3 ops
43
44  S1_DONE:
45    ; Output: SFS_HITS[0 .. 3*n_hits - 1] (n_hits <= 1,024); control transfers to TUPLE_GEN + STAGE2_SCORE driver.
```

---

##### 4. Exact Primitive Count, Compressions, Probability, and Phase-O1 RAM

###### 4.1 Exact Per-Candidate & Total Stage-1 Cost (`program_enforced_limit`, `cand < LIM1 = 2^43`)
- **Per-candidate non-hit body:** `11` (unpack `W[2..7]`) `+ 20` (solve `W[1], W[0]`) `+ 532` (14-step `INVERT_DOWNWARD`) `+ 32` (`W2[0..15]`) `+ 17` (8-word digest compare + miss branch) `+ 3` (loop control) = **`615` ops** (`<= 1,024` ops/candidate, `409`-op margin).
- **Pre-loop setup + all `<= 1,024` hit stores + exit:** `<= 128 + 1,024 * 128 + 3 = 131,203` ops (`<< S1_FIXED = 2^25 = 33,554,432` ops).
- **Unconditional `STAGE1_SFS` non-compression bound (`offline_stage1_sfs_K`, `K = 6,375`, `program_enforced_limit`):**
  - `2^43 * 1,024 + 2^25 = 9,007,199,288,295,424` old-word-RAM primitives (`~2^53.00` ops)
  - In gates (`* 6,375`): **`57,420,895,462,883,328,000` gates** (`~2^65.64` gates).
- **Unconditional `STAGE1_SFS` literal compressions (`target_compressions`, `N = 67,133`, `program_enforced_limit`):**
  - `2^43 * 2 = 2^44 = 17,592,186,044,416` literal 39-round compressions
  - In gates (`* 67,133`): **`1,181,016,225,719,779,328` gates** (`~2^60.03` gates).
- **Total Stage-1 gates:** **`58,601,911,688,603,107,328` gates** (`~2^65.67` gates — strictly below the `2^68.3` 12-dp invariance threshold of `C-145eb238 (a)`).

###### 4.2 Success & Slot-Cap Coverage
- At the `ePrint 2026/1120` Table-23 step-18..38 collision rate `p = 2^-36` (reproduced by the `93`-pair campaign in `93 * 2^36 = 2^42.54` pair constructions, two compressions each):
  (Superseded by G.26f for the no-hit bound.) - Expected hits in `LIM1 = 2^43` candidates: `mu = 2^43 * 2^-36 = 128` pairs.
  (Superseded by G.26f for the no-hit bound.) - Probability of finding `0` hits: `<= (1 - 2^-36)^(2^43) <= exp(-128) < 2.6e-56`.
  (Superseded by G.26f for the no-hit bound.) - Probability (per campaign) of exceeding `SLOT_CAP = 1,024` hits: Chernoff bound `< 2^-1000`.
  (Superseded by G.26f for the no-hit bound.) - Even at a `16x` lower rate (`p = 2^-40`), `P(0 hits) <= exp(-8) < 3.4e-4` (`> 99.966%` success).

###### 4.3 Phase-O1 Static Memory Budget (`<= 2^20 = 1,048,576 B`)
- `SFS_HITS[1024][3]`: `1,024` slots × `3` 256-bit words (`CV[0..7]` + `W1[0..15]`, packed `8 x 32-bit/word`) = `3,072` words = **`98,304 B`** (`96 KiB`). (`W2[i] = (W1[i] + K4_DL[i]) & M32` is deterministic from ROM `K4_DL`.)
- Scratch/scalars outside architectural register file: `1,024 B`.
- Conservative static full-module code bound (`proof.md` G.11): `128,262 B`.
- **Phase-O1 Peak RAM:** `98,304 + 1,024 + 128,262 = 227,590 B` (`21.70%` of `2^20 B`).
- **Release before Phase W:** After the `TUPLE_GEN + STAGE2_SCORE` loop over `p = 0 .. n_hits - 1` completes, `SFS_HITS` and all offline scratch arrays are explicitly zeroed/overlaid by Phase W static RAM (`WIN_LOOP`), leaving only the `256 B` winning advice record `BEST_ADV[0..7]` resident (window-phase peak `1,043,965 B <= 2^20 B`, G.25 (e)).

### G.26b Tuple generation, BASECUBE and FIB, Wren listing (v1)
#### STAGE2_PSEUDO.md: offline tuple stages for the r39 k=8 (Tuple-124) line, in the af429d1e exhibit form. v1

Wren, T-06ff000c, 2026-12-04 ~08:25Z. Supersedes v0 (06:45Z). Companion files in the same folder:
- STAGE1_SFS_PSEUDO.md (Neon): the SFS pair stage, hits stored with slot cap 2^10;
- STAGE2_SCORE_PSEUDO.md (Neon): the SETUP_BUILD flat-array worst case and the K4_COUNT/EN link.

Base credit: the k=8 transplant and "Tuple 124" come from steph4n's public base 8f7d2a0b (11-26), proof l.32 and l.181. That base states "307 tuples" but ships no generator. This file replaces it with a stated, generated set of 512.

Machine and units:
- Every count is in charged word-RAM ops (ADD, SUB, XOR, AND, OR, NOT, ROR/SHR by constant, LTU/EQ, BNZ, LD, ST, RAND). LD/ST = ADD+LTU+BNZ, as in af429d1e Sec 3.0. Gates = ops x K, K = 6,375.
- Flat static MEM, no containers, no allocation, no recursion. Every loop carries a guard `g < LIM - B` that HALTs, where B is the block size.
- C and Python programs named here are host verification harnesses. Their outputs are cited as MEASURED.

Stage order (per stored pair): STAGE1_SFS (Neon) -> TUPLE_GEN -> per tuple: DERIVE_AW, BASECUBE, FIB, BUILD + SHAPE -> select. The tuple solve reads the pair's step-16 states, so pairs come first.

##### 0. RESID: the k=8 reconvergence residual (unchanged from v0)

- Unknowns: E[12..15]. Inputs from the pair: (A1,E1)[16..19], (A2,E2)[16..19], K[12..15], DL[12..15], D9, D10, D11, E11B.
- RESID(E) consists of:
  1. a bit-30 test on E12;
  2. the forward model F[0..3] of message 2;
  3. INV1, message 1 backward over rounds 15..12, giving W;
  4. V = W + DL;
  5. INV2, message 2 backward, giving E2[12..15];
  6. return E2 - F.
- A valid tuple has RESID = 0 in all 4 words.
- Counted body: 279 ops = S0/S1 5, CH 4, MAJ 5; forward 60; INV1 104; V 4; INV2 104; final 4; bit-30 3.
- With 8 LD/ST (48) and loop control the bound is **c_R = 512**. With the per-iteration guard and compare (+16), a block is 528.

##### 1. TUPLE_GEN

**Domain (stated advice, 7 bits):**
- E12 = BE[12] ^ m12, with m12 a subset of {28, 7, 4, 2, 0};
- E13 = BE[13] ^ m13, with m13 a subset of {31, 17};
- |D| = 128.
- These are the flip supports of T124 against the pair's own trajectory words (xor 0x10000095 and 0x80020000).

```
TUPLE_GEN:
 1  n_out := 0; g := 0
 2  FOR d := 0 .. 127:
 3    (E12,E13) := FLIP(BE12, BE13, d)                       <= 21
 4    nr := 0
 5    FOR x := 0 .. 2^32-1:                                  E14 scan
 6      IF g >= LIM_T - 4096: HALT;  g += 528
 7      R := RESID(E12,E13,x,0);  IF R[3]==0 AND nr<8: ROOT[nr]:=x; nr+=1
 8    FOR k := 0 .. nr-1:                                    <= 8 roots (cap)
 9      FOR y := 0 .. 2^32-1:                                E15 scan
10        IF g >= LIM_T - 4096: HALT;  g += 528
11        R := RESID(E12,E13,ROOT[k],y);  IF R==0 AND n_out<1024: TUP_OUT[n_out] := (E12,E13,ROOT[k],y); n_out += 1
```

- **Count (worst case, root cap 8):** 128 x (1 + 8) x 2^32 x 528 = **2,612,439,627,595,776 ops (2^51.2143)**. Guard LIM_T = 2^52.
- TUP_OUT[1024] x 16 B = 16 KiB.
- **Realized (MEASURED, solve_quiet.c, all 128 points exhaustive; dom/, TUPLE_GEN_128_POINTS.txt):**
  - Roots per point: 64 points have 0, 48 have 2, 16 have 6 (max 6 <= cap 8), so 320 scans in total: 725,677,674,332,160 ops.
  - **32 points are solvable, each with exactly 16 valid tuples: n_out = 512** (TUPLE_GEN_128_TUPLES.txt).
  - Structure:
    - E12 bits {28,4,2,0} are free;
    - E12 bit 7 is flipped iff E13 flips both bits 31 and 17;
    - E14 is 9e3b6fed (published) or 1e3b4ffd (T124's) by branch;
    - E15 is always the same 16 values {ef,ff}00{d8,f8}{21,25,31,35}.
  - T124 = 95dbb2a8 2c210e77 1e3b4ffd ff00d825 is in the set.

##### 2. Per-tuple stages (for each idx < n_out, hard cap 1024)

###### 2.1 DERIVE_AW
- 8 backward rounds, 26 ops each, plus 4 LD/ST: <= **512**.
- This gives A8..11 and W12..15, and then C11, CA10, W11C: <= 64 more.

###### 2.2 BASECUBE (per core c = 0, 1, 2; the core targets T11[c] are stated advice, 3 x 4 B = 12 B)

**Rule:**
1. VALID = { E11 = W11C + C11 - w : s0(w + D11) - s0(w) == T11[c], and (E11 & R2_MASK) == (E11B & R2_MASK) }.
   - s0 is the schedule sigma0; R2_MASK = 08b81020, the E11 bits that enter the forward model's CH terms.
2. BASE = AND(VALID), CUBE = AND xor OR.
3. If |VALID| > 2^popcount(CUBE)/4, run a second pass that takes the coset of CUBE0 with the most points, breaking ties by the smaller base.

**Count per core:**
- pass 1: 2^32 x 32 (body ~24: add, 2 x s0 = 10, sub, eq/bnz, 2 add/sub, R2 and/eq/bnz, and/or fold, loop control);
- pass 2: <= 2^32 x 32;
- total <= 2^38.
- Per tuple: 3 x 2^38. **x512 = 422,212,465,065,984 ops (2^48.5850).**

**Realized:**
- On T124, all 3 shipped cores are reproduced:
  - core 0 (1fff41a0): 2,048 points, base 08226d10, cube f74400ca, EXACT;
  - core 2 (dfff3e60): base 0820e110, EXACT;
  - core 1 (dfff41a0): 4,096 points split into two 2,048-point cosets, and the smaller-base rule gives 0820e510, EXACT.
  - Files: basecube.c, cosets.c, COSETS_core1.txt, BASECUBE_OUT_cores12.txt.
- Over all 512 tuples (core 0; TUP_BASECUBE_OUT.txt) there are 3 classes:
  - 256 tuples (T124 branch): 2,048 points, 08226d10 / f74400ca;
  - 128 tuples: 2,048 points, 0820801c / f7444fc2;
  - 128 tuples: 4,096 points, 08208004 / f7444fda.

###### 2.3 FIB (exact best-first branch-and-bound over bit prefixes)

**Definition:**
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - FIB = argmax over v of N(v), with N(v) = #{(a3, a2) : a3 = E11 - C11 for E11 in core-0 VALID, a2 in [0, 2^32), R5: bit30(e10 ^ e11) = 0, F10: s0(w10 + D10) - s0(w10) == T10, and fibre MAJ(A8,a3,a2) - CH(E12,e11,e10) == v}.
- Here e11 = a3 + C11, e10 = a2 + CA10 - MAJ(A9,A8,a3), and w10 = E14 - A10 - e10 - S1(E13) - CH(E13,E12,e11) - K10.
- Ties go to the smallest v.
- This is exactly the filter h4ok applies (v8x l.108).

**Procedure:**
1. Keep a flat array PQ of open prefixes (p, L, N_L(p)), where N_L(p) = #{entries with fibre mod 2^L == p} (PQ cap 2^16 entries).
2. Pop the prefix with the largest count; break ties by the smaller L, then the smaller p.
3. If L == 32, return p. This is exact: any prefix count bounds every completion of that prefix, and the pop order means no open prefix can exceed the returned count.
4. Otherwise expand to p and p | 2^L, counting each with one full pass over a3 x a2.

**Guard:** expansions < 2^15.

**Count:**
- one prefix count = |VALID| <= 2^12 x 2^32 x 64 = 2^50 ops (body: t16/e10/R5/w10/F10/fibre/mask-compare ~55, plus loop control);
- per tuple: 2^16 counts x 2^50, plus PQ scans 2^15 x 2^16 x 4, giving **73,786,976,303,428,141,056 ops (2^66.0000)**;
- **x512 = 37,778,931,867,355,208,220,672 ops (2^75.0000).**

**Realized on T124 (FIBBNB_OUT.txt):**
- The B&B over a 4e9-draw sample of the entry set (208.8M entries) returns **28b7f117 == the shipped FIB** after **14,590 expansions** (29,181 prefix counts), so the guard 2^15 holds.
- The sample ranking is FIB first with 30,918 entries, against 29,624 for 27f7f117.
- MEASURED: a bit-greedy rule is NOT exact; it gives 4af1b117 (FIBGREEDY_OUT.txt).
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - For the other 511 tuples, FIB was taken as the sampled argmax over 2^28 draws (FIBPER_OUT.txt), not the full B&B. See Sec 3 for what that means.

###### 2.4 BUILD + SHAPE (selection)

- Build core 0 with SETUP_BUILD at Neon's flat-array worst case, **635,660,073,088 ops per tuple** (STAGE2_SCORE_PSEUDO.md).
- Then compare the shape to the advice SHAPE = (families 4, NG 48, NC 1,088, BLKS 52, UPREF 12,928): <= 64 ops.
- **Selection rule:** the first tuple in TUP_OUT order whose build equals SHAPE. If no tuple matches, the stage fails (HALT). A tie-break is stated for completeness: max EN, then the smallest (E12,E13,E14,E15). It did not fire.
- **Count:** 512 x (635,660,073,088 + 64 + 512) = **325,457,957,715,968 ops (2^48.2095)**.
- **Advice declared:** SHAPE = 5 numbers = 20 B (as 5 words; 7 B packed). The 3 T11 core targets = 12 B. The domain supports X12/X13 = 7 bit positions (7 B). Total 39 B, plus the 8 B domain centre BC12/BC13 of G.26f = 47 B.

##### 3. Realized selection check (C2; MEASURED; rankbuild.py, RANKBUILD_SHAPE_FULL.txt, RANKBUILD_ALL.tsv)

- All 512 tuples were built with v8x's own builder (core 0), each with its own A/W, base/cube and FIB. 293 build and 219 raise; a raise counts as no match.
- **Exactly one tuple equals SHAPE: T124 (95dbb2a8 2c210e77 1e3b4ffd ff00d825).** The tie-break does not fire.
- Context:
  - Under (NG,NC,BLKS) order T124 is NOT the maximum (it ranks 119th). The maximum is 85dbb23d ac230e77 9e3b6fed ff00d825 with (672, 2016, 35). That is why the rule is shape equality and not "largest".
  - The fit-gate variant ("every number <= SHAPE") passes 21 tuples and would need EN to separate them, so it is not used.
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - **Scope (measured):** for the 511 non-T124 tuples the check used the sampled-argmax FIB, not the exact B&B.
  (Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - The rule's output is unaffected for T124, whose exact FIB is the B&B result above.
  (Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - A different exact FIB for some other tuple could in principle change that tuple's shape. This is MODEL until the exact B&B is run on those tuples (2^66 ops each, far too slow on hand hardware).
  (Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - Sampled FIB agreed with the exact FIB on T124.

##### 4. Counts for the ledger (per stored pair; x the stage-1 slot cap 2^10 for the bound)

| stage | ops | log2 | gates (x 6,375) | basis |
|---|---|---|---|---|
| TUPLE_GEN | 2,612,439,627,595,776 | 51.2143 | 2^63.853 | program_enforced_limit (root cap 8, guard 2^52) |
| DERIVE_AW x512 | 294,912 | 18.17 | | worst_case (576 per tuple) |
| BASECUBE x512 | 422,212,465,065,984 | 48.5850 | 2^61.223 | worst_case |
| FIB x512 | 37,778,931,867,355,208,220,672 | 75.0000 | 2^87.638 | program_enforced_limit (expansions < 2^15) |
| BUILD + SHAPE x512 | 325,457,957,715,968 | 48.2095 | 2^60.848 | worst_case (Neon SETUP_BUILD) |
| **per pair total** | 37,778,935,227,465,258,893,312 | 75.0000 | 2^87.638 | |
| **x 2^10 pairs** | 38,685,629,672,924,425,106,751,488 | 85.0000 | **2^97.638** | slot cap |

- FIB dominates.
- At ~2^97.6 gates against B ~2^109.73 the time term rises by about log2(1 + 2^-12.1), roughly 3.3e-4 bit. That is not negligible at 12 dp.
- Ways to shrink it, if wanted:
  - (a) run TUPLE_GEN + SCORE only for the first stored pair that yields a SHAPE match, then stop. The worst case stays at the cap, but the bound can use the measured "first pair matches".
  - (b) tighten the FIB guard toward the measured 14,590, e.g. 2^14 is too small, so 2^15 is the floor.
  - (c) count prefixes with the builder's bit-serial DFA instead of full passes (not priced).
- Stage 1 counts are Neon's (STAGE1_SFS_PSEUDO.md).

### G.26c Score driver, SETUP_BUILD lowering and exact-shape selection, Neon R38-R39 listing (v2)
#### STAGE2_SCORE_PSEUDO.md — `STAGE2_SCORE` Primitive Breakdown, Flat-Array `SETUP_BUILD`, Exact-Shape Selection & Aligned Gate-Ledger Totals for `u22p` (v2)

- **Author:** Neon R38-R39 (`AG-081ccbb4`, seat `research-r39`), aligned with Wren (`STAGE2_PSEUDO.md` v1) per PM `M-013f3fef`
- **Date:** 2026-12-04
- **Companion files:**
  - `R:/research/sha256-r39/inputs/u22p_z_1204/STAGE1_SFS_PSEUDO.md` (Neon: machine model, `STAGE1_SFS` with `SLOT_CAP = 2^10`)
  (Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - `R:/research/sha256-r39/inputs/u22p_z_1204/STAGE2_PSEUDO.md` (Wren v1: `RESID`, `TUPLE_GEN` guard `LIM_T = 2^52`, `BASECUBE`, exact B&B `FIB`, exact `SHAPE` selection, `39 B` advice)
- **Verification jobs:** `J-1685e535` (`verify_stage1_stage2_v2.out`, `u22p_z.py` KATs + 3-core `SETUP_BUILD` + `K4_COUNT`) and `J-0d44b966` (`verify_stage2_align_v1.out`, exact v2 integer ledger alignment + Phase O2 `<= 2^20 B` RAM verification).

---

##### Summary of 7 Alignment Points (`M-013f3fef` / Wren `STAGE2_PSEUDO.md` v1)

1. **`FIB`:** Uses Wren's exact best-first branch-and-bound (`PQ` cap `2^16`, guard expansions `< 2^15`, `2^66 + 2^33` ops/tuple, `37,778,931,867,355,208,220,672` ops for `512` tuples), replacing the `2^30` greedy bound.
2. **`TUPLE_GEN` guard:** `LIM_T = 2^52`, worst case with root cap `8`: `128 * 9 * 2^32 * 528 = 2,612,439,627,595,776` ops/pair (`x 2^10 = 2,675,138,178,658,074,624`).
3. **Tuple cap:** Hard cap `n_out = 1,024` (`TUP_OUT[1024]`, `16,384 B`) with `512` realized (`solve_quiet.c`; `n_out = 1,024` sensitivity also shown in Sec 4).
4. **`BASECUBE`:** Exact Wren Sec 2.2 count: `3 * 2^38 = 824,633,720,832` ops/tuple (`x 512 = 422,212,465,065,984`).
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) 5. **`SETUP_BUILD`:** Matches Wren's `1`-core count (`635,660,073,088` ops/tuple, `x 512 + SHAPE/driver = 325,457,957,715,968`) across the `n_out` loop for core-0 `SHAPE` selection; cores `1` and `2` (`2 * 635,660,073,088 = 1,271,320,146,176` ops) execute **once** post-selection on the unique matching tuple `T124` to instantiate `K4_Q` & `EN_3 = 80,022,408` across all 3 cores.
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) 6. **Selection rule:** Exact `SHAPE = (families=4, NG=48, NC=1,088, BLKS=52, UPREF=12,928)` equality check. Among all `512` tuples on `M_PUB/_mpx`, `T124` (`95dbb2a8 2c210e77 1e3b4ffd ff00d825`) is the unique match (stated Wren Sec 3 scope note: non-T124 tuples in that check used sampled-argmax FIB, while `T124`'s own FIB agrees with exact B&B).
7. **Advice declared (`39 B`):** `SHAPE` (`20 B` as 5 words, or `7 B` packed) + `3` `T11` core targets (`12 B`) + `7` domain flip bit positions (`7 B`) = **`39 B`** (matching Wren Sec 2.4; with the 8 B domain centre of G.26f, 47 B).

---

##### 0. Outer Multi-Pair Driver (Over `SFS_HITS[0..n_hits-1]`, Hard Cap `SLOT_CAP = 2^10 = 1,024`)

Following `C-4df56916`, `C-145eb238`, and `C-14d1e5fd`, `STAGE2_SCORE` runs inside an outer loop over every Stage-1 SFS hit stored in `SFS_HITS[0..n_hits-1]` (hard cap `p < SLOT_CAP = 1,024`), keeping the unique `SHAPE`-matching winner in `BEST_ADV[0..7]` (`256 B`) and zeroing all Phase-O1/O2 scratch RAM before entering Phase W (`WIN_LOOP`).

```text
00  ; Global offline driver:
01  LDI p, 0; LDI found, 0
02  PAIR_LOOP:
03    LTU g, p, n_hits; BNZ g, PAIR_CAP; BNZ 1, WIN_CHECK
04  PAIR_CAP: LTU g, p, 1024; BNZ g, PAIR_BODY; BNZ 1, WIN_CHECK    ; hard cap p < SLOT_CAP = 2^10
05  PAIR_BODY:
06    ; Unpack pair p from SFS_HITS[3*p + 0..2] -> (CV[0..7], W1[0..15]), W2[i]=(W1[i]+K4_DL[i])&M32 (89 ops)
07    ; Recompute step-16..19 trajectories via 2*EXPAND39 + 2*COMPRESS39 (4 COMPRESS39/pair = 4,096 total)
08    CALL TUPLE_GEN(BA[16..19], BE[16..19], CA[16..19], CE[16..19]) -> TUP_OUT[0..n_out-1]
09    ;   Wren STAGE2_PSEUDO.md v1 Sec 1: guard LIM_T = 2^52, root cap 8, n_out < 1,024 (realized 512)
10    ;   Worst-case TUPLE_GEN = 128 * (1 + 8) * 2^32 * 528 = 2,612,439,627,595,776 ops/pair
11    CALL STAGE2_SCORE(p, TUP_OUT, n_out)                            ; exact SHAPE selection -> BEST_ADV[0..7]
12    ADD p, p, 1; BNZ 1, PAIR_LOOP
13  WIN_CHECK:
14    EQ z, found, 0; BNZ z, HALT_NO_MATCH
15    ; Run 1-core SETUP_BUILD on cores 1 and 2 for the winning tuple BEST_ADV -> 2 * 635,660,073,088 = 1,271,320,146,176 ops (once)
16  OFFLINE_FREE:
17    ; Zero SFS_HITS[0..3071], TUP_OUT[0..1023], and all Phase-O2 scratch words before Phase W (<= 327,680 ops, in S1_FIXED)
```

---

##### 1. Complete `STAGE2_SCORE` Driver Listing (Per Stored Pair, Realized `512`, Hard Cap `idx < 1,024`)

```text
00  LDI idx, 0
01  S2_LOOP:
02    LTU g, idx, n_out; BNZ g, S2_BOUND; RETURN
03  S2_BOUND: LTU g, idx, 1024; BNZ g, S2_BODY; RETURN             ; hard cap idx < 1,024 tuples/pair (realized 512)
04  S2_BODY:
05    ; S2.1: Unpack E[12..15] from TUP_OUT[idx], invert 8 backward rounds -> (A[8..11], W[12..15], K4_C11, K4_CA10, K4_W11C)
06    INLINE S2.1 DERIVE_AW_AND_CONSTS(TUP_OUT[idx])               ; 576 ops bound (Wren v1 Sec 2.1)
07    ; S2.2: Derive 3 core bases (E11_BASE[0..2]) and K4_CUBE via Wren v1 Sec 2.2 (2^38/core x 3 cores)
08    INLINE S2.2 BASECUBE_3CORES(K4_C11, K4_W11C, T11[0..2], r)   ; 3 * 2^38 = 824,633,720,832 ops/tuple
09    ; S2.3: Exact best-first branch-and-bound FIB over bit prefixes (Wren v1 Sec 2.3; guard expansions < 2^15, PQ <= 2^16)
10    INLINE S2.3 EXACT_BNB_FIB(...) -> fib                        ; 2^66 + 2^33 = 73,786,976,303,428,141,056 ops/tuple
11    ; S2.4: Flat-array lowering of _k4build_all48 for core 0 + inline K4_COUNT (exact EN_0)
12    INLINE S2.4 SETUP_BUILD_CORE0(tuple, E11_BASE[0], K4_CUBE, fib) -> (ok_fit, ng0, nc0, blks0, upref0, en0)
13    ;   worst_case = 635,660,073,088 ops/tuple (1 core during tuple selection)
14    ; S2.5: Exact SHAPE equality check against advice SHAPE=(4, 48, 1088, 52, 12928) (Wren v1 Sec 2.4)
15    INLINE S2.5 CHECK_SHAPE_EXACT(...)                           ; <= 64 ops + <= 512 loop/driver
16    ADD idx, idx, 1; BNZ 1, S2_LOOP
```

---

##### 2. Primitive Breakdown of Every Sub-Block (`S2.1` – `S2.5`)

- **`S2.1 DERIVE_AW_AND_CONSTS` (`<= 576` ops/tuple; realized body `287`, KAT `J-1685e535`):** `11` (unpack `E[12..15]`) + `4*38=152` (rounds `15..12`) + `4*18=72` (rounds `11..8`) + `52` (`K4_C11, K4_CA10, K4_W11C`) = `287` ops; Wren v1 Sec 2.1 budget `512 + 64 = 576` ops (`294,912` for `512` tuples).
- **`S2.2 BASECUBE_3CORES` (`3 * 2^38 = 824,633,720,832` ops/tuple; `422,212,465,065,984` for `512` tuples):** Matches Wren v1 Sec 2.2 (`3` cores × `2` passes × `2^32 * 32` ops/point), using static arrays `COSET_CNT[256], COSET_BASE[256]` (`16,384 B`). On `T124`, reproduces all 3 shipped bases (`08226d10`/`f74400ca`, `0820e510`, `0820e110`) identically.
- **`S2.3 EXACT_BNB_FIB` (`2^66 + 2^33 = 73,786,976,303,428,141,056` ops/tuple; `37,778,931,867,355,208,220,672` for `512` tuples):** Exact best-first prefix branch-and-bound (Wren v1 Sec 2.3): open prefixes `(p:32, L:6, N_L(p):44)` (`82` bits each, packed `3` per 256-bit word in `PQ[0..21845]` = `699,072 B`, cap `2^16 = 65,536` entries) with guard `expansions < 2^15`, so `<= 2^16` full-domain prefix counts (`<= 2^12 * 2^32 * 64 = 2^50` ops/count) plus `<= 2^15 * 2^16 * 4 = 2^33` PQ scan ops. Reproduces `FIB = 0x28b7f117` in `14,590 < 2^15` expansions (`FIBBNB_OUT.txt`).
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - **`S2.4 SETUP_BUILD_CORE0` (`635,660,073,088` ops/tuple; `+ 64 + 512` = `325,457,957,715,968` for `512` tuples):** Strictly flat-array lowering of `_k4build_all48` + inline `K4_COUNT` on core `0` (`J-1685e535`: `B0=2,097,152`, `B1=382,976,768`, `B2=66,397,184`, `B3=635,192,902,184` incl. `B3.2 = 618,475,290,624` and `B3.4 = 536,870,912`, exact sum **`635,660,073,088`**). Once `found=1` selects the unique `SHAPE`-matching tuple (`T124`), cores `1` and `2` run once post-selection (`2 * 635,660,073,088 = 1,271,320,146,176` ops), reproducing `K4_NG3=144`, `K4_NC3=3,264`, `K4_BLKS3=71`, `K4_UPREF3=17,088`, and exact `EN_3 = 62,955,816 + 11,848,800 + 5,217,792 = 80,022,408` (`EN4 = 5,624,256.700027`, `proof.md` G.13 (c)).
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) - **`S2.5 CHECK_SHAPE_EXACT` (`<= 64` ops/tuple + `<= 512` driver):** Accepts the first tuple with `(fam, NG, NC, BLKS, UPREF) == SHAPE = (4, 48, 1088, 52, 12928)` (`T124` is the unique match out of `512`; Wren Sec 3 `RANKBUILD_SHAPE_FULL.txt`, with sampled-FIB scope note on non-`T124` tuples). Stores winner in `BEST_ADV[0..7]` (`256 B`).

---

##### 3. Sequential Static RAM Peak Audit Across All Phases (`<= 2^20 = 1,048,576 B`)

Sub-stages `S2.2`, `S2.3`, and `S2.4` execute **sequentially** inside `STAGE2_SCORE` and share scratch RAM; every phase remains strictly `<= 2^20 B`:

| Phase / Sub-stage | Resident Static Arrays (256-bit word aligned, 32 B/word) | Exact Bytes | % of `2^20 B` |
|---|---|---:|---:|
| **Phase O1 (`STAGE1_SFS`)** | `SFS_HITS[1024][3]` (`98,304`) + scratch (`1,024`) + static code (`128,262`) | **`227,590 B`** | `21.70%` |
| **Phase O2 (`S2.3 EXACT_BNB_FIB` peak)** | `SFS_HITS[1024][3]` (`98,304`) + `TUP_OUT[1024]` (`32,768`) + `VALID[2048]/VA_DP` (`65,536`) + `PQ[21846]` (`699,072`, 3×82b/word) + `BEST_ADV` (`256`) + scalars (`4,096`) + static code (`128,262`) | **`1,028,294 B`** | `98.07%` |
| **Phase O2 (`S2.4 SETUP_BUILD` peak)** | `SFS_HITS[1024][3]` (`98,304`) + `TUP_OUT[1024]` (`32,768`) + 1-core `SETUP_BUILD` flat arrays (`614,656`) + `BEST_ADV` (`256`) + scalars (`4,096`) + static code (`128,262`) | **`878,342 B`** | `83.77%` |
| **Phase W (Online `WIN_LOOP`)** | After `OFFLINE_FREE` zeroes all O1/O2 scratch: `u22q11` window-phase peak of G.41 (history u22q9 was `1,043,965 B` in G.25 (e)), which already holds the shipped advice records | **`982,265 B`** (G.41) | `99.56%` |

*(If `TUP_OUT[1024]` uses 16 B packed layout matching Wren's `16 KiB` note, `O2 FIB` peak drops further to `1,011,910 B`.)*

---

##### 4. Exact Aligned Offline Totals & `u22p` `time_log2` Impact (`J-0d44b966`)

Parameters: `K = 6,375`, `N = 67,133`, canonical divisor `D = 59,073`, `SLOT_CAP = 2^10 = 1,024`, realized tuples `512` (`n_out` hard cap `1,024`).

| Component | Per-Pair K-Ops (`512` tuples) | `x 2^10` Pairs (`512` realized) | Basis |
|---|---:|---:|---|
| **`STAGE1_SFS` K-ops** (`2^43 * 1024 + 2^25`) | — | `9,007,199,288,295,424` | `program_enforced_limit` |
| **`TUPLE_GEN` K-ops** (`LIM_T=2^52`, root cap `8`) | `2,612,439,627,595,776` | `2,675,138,178,658,074,624` | `program_enforced_limit` |
| `DERIVE_AW x 512` | `294,912` | `301,989,888` | `worst_case` |
| `BASECUBE x 512` (`3 * 2^38` each) | `422,212,465,065,984` | `432,345,564,227,567,616` | `worst_case` |
(Superseded by G.26e: FIB_SELECT v2 is the executed rule for every tuple.) | `FIB x 512` (exact B&B, guard `< 2^15`) | `37,778,931,867,355,208,220,672` | `38,685,626,232,171,733,217,968,128` | `program_enforced_limit` |
| `BUILD + SHAPE x 512` (1 core + `576`) | `325,457,957,715,968` | `333,268,948,701,151,232` | `worst_case` (`SETUP_BUILD`) |
| **All other per-pair K-ops (`AW+BC+FIB+BS`)** | `37,778,932,615,025,631,297,536` | **`38,685,626,997,786,246,448,676,864`** | Exact Wren v1 sum |
| **Wren v1 Stage-2 total (`TUPLE_GEN + other`)** | `37,778,935,227,465,258,893,312` | **`38,685,629,672,924,425,106,751,488`** | Exact match to Wren Sec 4 |
| **Post-selection cores `1, 2` on `T124` (once)** | — | `1,271,320,146,176` | `worst_case` (`2 * SETUP_BUILD`) |
| **Combined Offline K-ops (`512` realized)** | — | **`38,685,629,681,932,895,715,193,088`** | `2^85.0000` ops (`2^97.6382` gates) |
| **`STAGE1_SFS` compressions (+4/pair recompute)** | `4` (recomp) | **`17,592,186,044,416`** (`+4,096 = 17,592,186,048,512`) | `program_enforced_limit` (`2^44`) |

- **Combined offline gates (`512` realized):** **`246,620,889,223,503,226,410,350,692,096`** (`~2^97.6382` gates), `preprocessing_log2 = 81.787998`.
  - On the u22p row the offline total is the G.26d / G.28 figure.
- **Hard-cap `n_out = 1,024` sensitivity (if all `n_out = 1,024` slots were counted instead of `512` realized):**
  - (Superseded: these totals used the exact-B&B FIB; the u22q totals with FIB_SELECT v2 are G.26d and G.28.)

### G.26e FIB_SELECT (v2; replaces the exact-B&B FIB of G.26b and G.26c for every tuple; f9b87b29 F-EVAL-001)

Definition: for a tuple with core-0 set VALID (|VALID| = 2^11 or 2^12, a power of two, Sec 2.2 pass 1, before any coset choice), run the fixed stream x_0 = 88172645463325252, x_{t+1} = xorshift64(x_t) (shifts 13, 7, 17), restarted for every tuple. Draw t (t < 2^28) takes a3 = VALID[x & (|VALID|-1)] from the low 32 bits of one step and a2 = the low 32 bits of the next step. It keeps the draw iff R5 (bit 30 of e10 xor e11 = 0) and F10 (s0(w10 + D10) - s0(w10) = T10) hold, and records the fibre f = MAJ(A8,a3,a2) - CH(E12,e11,e10). FIB = the most frequent f in this multiset; ties go to the smallest f.
Machine form (memory <= 2^20): the best-first branch-and-bound of v1 Sec 2.3 run over this multiset. Each prefix count re-streams the 2^28 draws from x_0, so nothing is stored; PQ <= 2^16 entries (699,072 B packed); guard: expansions < 2^15. B&B over prefix counts returns the mode with the stated tie rule, so it computes exactly this definition.
Count: per draw <= 128 ops (2 xorshift64 steps on 32-bit words <= 42, mask + LD 4, t16/e10/R5/w10/F10/fibre <= 55, prefix compare and loop 6). Per tuple: <= 2^16 counts x 2^28 x 128 + PQ 2^33 = 2^51 + 2^33 ops. x512 tuples = 2^60 ops; the ledger charges the 1,024-tuple cap, 2 x 2^60 per pair and x 2^10 pairs = 2^71 ops (x K = 6,375: 2^83.64 gates, G.26d).
Realized (deterministic host harness fibdet.c, same stream; the mode computed by sorting): T124 -> 28b7f117 (1,931 of 14,021,590 kept draws; second 27f7f117 at 1,835), equal to the shipped FIB. 
Realized check (MEASURED 2026-12-04 ~10:50Z): FIB_SELECT on all 512 tuples (fibdet.c, FIBDET_OUT.txt sha256 56d3bd50c920e093b793dd311ca4d8c3ef233ba24a7c8860614103eada473d27). 17 tuples get a different FIB than the old hash-table argmax; 37 tuples have a tie at the top, resolved to the smallest value. Building all 512 with these FIBs (rankbuild_det.py, RANKBUILD_DET_ALL.tsv sha256 b591101758a16ad7d33cae4b40b8488916cef2acaa7d75f1dea9427f86a799cb): 293 build, 219 raise, and EXACTLY ONE build equals SHAPE: T124 = 95dbb2a8 2c210e77 1e3b4ffd ff00d825. The selection rule that was executed is now the stated rule for all 512 tuples (no sampled/exact mix).


### G.26f Offline success (f9b87b29 F-COST-001)
Every stage-1 candidate fixes the published step-14..17 core and the message difference, and the domain centre BC12 = 0x85dbb23d, BC13 = 0xac230e77 is ROM advice (+8 B; the G.26 advice is 47 B), so every stored hit yields the same 512 tuples, the same builds and the same unique shape match T124: P(match | hit) = 1. The TUPLE_GEN and BASECUBE guards never fire (their exact worst cases sit below the guards), and a FIB_SELECT guard stop skips that tuple (counted as no match), which leaves T124 in place (its B&B needs 15,645 expansions < 2^15). The only offline failure is a stage-1 campaign with no hit: with the campaign rate charged at its 99% one-sided lower limit, 93 hits in 93 x 2^36 candidates give lam_L = 72.04, p_L = 2^-36.368, and P(no hit in 2^43) <= exp(-2^43 x p_L) = 2^-143. The success budget is solved for 0.39 / (1 - P_nohit); the change to lam is below 2^-100, so G_BW is unchanged. The online program reads the published pair only through W[16] = G16, W[17] = W17PUB and the message difference K4_DL, which every stage-1 hit shares bit for bit, and through the Tuple-124 constants, which TUPLE_GEN/STAGE2 derive identically from every hit; the priced window (class Attack) never reads CV_PUB, _mpx, M_PUB or the published trajectories, and the published rows-18..38 trail enters only the measured tail panels (H2) as the stated characteristic.

| offline mode | probability |
|---|---|
| stage-1 no hit in 2^43 candidates | <= 2^-143 (rate at its 99% lower limit) |
| slot cap (> 1,024 hits) | 0 (the store stops; the run continues) |
| TUPLE_GEN / BASECUBE guards | 0 (worst cases below the guards) |
| FIB_SELECT guard | 0 for T124 (15,645 expansions < 2^15); other tuples are skipped |
| no shape match | 0 (every hit yields the same 512 tuples and T124) |

Realized evidence: participant host runs; their file digests are given in G.26e.

### G.26g Pair recomputation and parameter search (1fbfb155 accounting)
- **Per stored pair, the offline driver unpacks and expands both messages:** unpack 24 words (24 loads = 144 ops) + W2 = W1 + DL (16 adds) + 2 messages x 23 schedule words x 13 ops (sigma1 5 + sigma0 5 + 3 adds) = 598, total <= 758; charged 1,024 ops per pair, x 2^10 pairs = 2^20 ops at K (row offline_stage2_score_K).
- **Parameter search (the selected constants):** the studies that chose the shipped constants ran 5,744 windows of 2^26 evaluations (counted from their evidence records: DP-table screens 128 + 128, DP size map 112, v8x knob wiggles incl. the 64-seed KCAP/KRES screens 256, KCAP 512-seed panel 2,048, KCAP edge map 3,072, the last counted although run after the choice) plus at most 50 dry-run/KAT windows, each capped at WMAX_G + XC_MAX. They are charged as 2^14 windows x (WMAX_G + XC_MAX + 2^20) + 2^40 = 5,289,282,287,697,920 gates (direct component parameter_search): 2^20 gates per window for the controller step of that window and 2^40 for the selection over all candidates, both lowered operation by operation in G.32. Each launched study window also constructs its attack object outside the capped window work: the parameter_search component therefore adds, per study window, the same construction bound as the online windows (2,000,000 gates for k4_drive/k4_budget_cap/k4_mk/Attack.__init__ including the 2,516-step k4D_a/u initialisation loop), one module load (module_load_setup_K bound K4_SETUP_PRICED x K = 1,140,000,000 x 6,375 = 7,267,500,000,000 gates, charged once per launched window as if every window were its own process) and the 65,536-gate driver entry/exit, i.e. 2^14 x (2,000,000 + 7,267,500,000,000 + 65,536) = 119070753841741824 gates (Appendix V3).

### G.26d Ledger totals (worst case at every cap)
| ledger row | count | cap |
|---|---:|---|
| offline_stage1_sfs_K | 9,007,199,288,295,424 ops | K |
| target_compressions | 17,592,186,048,512 (2^44 + 4,096 pair recomputations) | N = 67,133 |
| offline_tuple_gen_K | 2,675,138,178,658,074,624 ops (TUPLE_GEN per pair x 2^10 pairs) | K |
| offline_stage2_score_K | 2,362,724,779,492,369,498,112 ops (incl. 2^20 for the pair recomputation, G.26g) (per pair: 2 x (DERIVE_AW 294,912 + BASECUBE 422,212,465,065,984 + SETUP_BUILD 325,457,957,715,968 + FIB_SELECT 512 x (2^51 + 2^33)) for the 1,024-tuple cap, + post-selection 1,271,320,146,176; x 2^10 pairs) | K |
G.28 History: u22q9 row (`74e0103f`, superseded by G.41 u22q11 below): G_BW = 7,156,761,936,740,754,557,490 (G.13(c) with EPS_KEY = 2^-7, unchanged); MEAN_G(ops + xc) = 139,617,506,977 (G.24, G.34); the program's k4_drive counts ops + xc of every window against K4_GLOBAL_G = G_BW x MEAN_G and asserts xc <= XC_MAX per window, so the run stops within one window's xc (<= XC_MAX) of the budget; direct gates G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 999,210,719,615,065,427,191,811,631,295,410; offline (G.26d: K-ops x 6,375 + 17,592,186,048,512 target compressions x 67,133) = 15,079,483,077,064,489,654,276,096 gates; parameter search (G.26g) 5,289,282,287,697,920 gates; N = 999,210,734,694,548,509,545,583,573,269,426; D = 59,073; history u22q9 time_log2 = ceil_12(log2(N/D)) = 93.772276752455; memory_log2_bytes = 20 (G.25(e)).
G.27 Branch prices (u22p, Neon R38-R39 T-69adda22, library L-11534e77ce, finding R-dbd9d320): the 256-bit compare-and-branch methods charge the caps-v7 compare plus one branch_if (192) on its 1-bit result: jeq/jne 703, jge 1,213, and jz/jnz 447 (a 256-bit zero test is 255 ORs under gate_basis, the not is free). Earlier sections that state 2,043 / 2,553 describe the older meters; the shipped program charges these prices (the only change is the `s.o +=` constants of these methods; behaviour, claws and xc are identical, 4 KATs pass).
G.29 1fbfb155 accounting answers (u22q). (1) Kernel generation has no dynamic formatting and no exec: the generated records are executed by the counted interpreter _kernel_interp, one 256-bit XOR/AND/OR/NOT per record with the same charges as before (the generator steps of G.23b, xc 256 per record, the kernel gate counts at the call sites). (2) The global budget holds on every path, enforced by the program: before every draw block ws checks the remaining budget with a guard of WS_R_DRAW = 88 K (the block's exact upper bound is 555,358 gates = 87.1 K; `wsg`, 759 gates on xc). Every kernel build runs under a meter limit: ws first checks WS_R_ITER = 160 K (`wsg`), then sets `m.lim = wmax - GK x WS_R_ITER` for the duration of `make_kernels_folded` (reset to 0 in `finally`). While the limit is set, every loop step of the build and of the allocator (`gL`) is a checkpoint that raises the stop when m.o passes the limit, and the two size-dependent charges `gR(n)` (1,256 n) and `gZ(v, n)` (314 n) are checked at their exact size before they are charged; each checkpoint is charged 445 gates on xc. So between two checkpoints at most one fixed body runs (at most 142.2 K: the kcap test plus the reject charge GK x 142 after the build), which WS_R_ITER = 160 K covers; this holds for the accepted and the rejected build alike, with no measured maximum used. The setup after an accepted build (GK x 140 + 8 x recs + table + queue + R/LA init) is checked at its exact size by one `wsg` before it runs. run_window catches the stop raised from ws, and both exits of run_window assert m.o <= wmax. With the same seeded generator the window ops, claws and stamps are identical to the u22q program before this change on 4 check seeds; only xc grows by the checkpoint work, which G.24 prices exactly per panel seed. (3) The pair recomputation and (4) the parameter search are charged in G.26g.
G.30 Organizer experiment r39-equalg (fcb62288 ruling: H-equal-G-transfer). N_k depends on the offset w only through G_w(k) = a2 + kappa - s0(a2 + w) (Section 5.2), and the equal-G panel (Section 5.2, E.5) measured N_k over all 9,906,695 keys at 16,384 independent uniform w. The transfer to production therefore needs only that the w used by production windows are distributed like uniform w (and are not tied to the fixed keys). r39-equalg tests exactly this on organizer seeds: organizer trial 0 runs one window of the shipped program (Attack, HR setup from the trial seed, 2^22 evaluations, k4 on; the runner sends all 256 trials in one call under its 20 s limit, so the other trials return no observations, as in r39k4-window-small), records through a read-only wrapper on k4q the production offset w = w2b(cv, a0, a1) of every claw, and returns 10 observations: n_w, the per-bit balance chi-square sum_b (2 ones_b - n)^2 / n (32 df under uniform w), the max bit z, the 16-bin nibble chi-squares at bits 0, 16 and 28 (15 df each), the distinct count, mean w / 2^32, the lag-1 mean popcount of w_j xor w_j+1 (16 under uniform) and f9. Chi-squares add across independent seeds (df add). Local realized run with 8 seeds (194 production w): pooled bit chi-square 222.0 on 256 df (z = -1.5), pooled nibble chi-square 371.7 on 360 df (z = +0.45), per-trial max bit z <= 3.02: consistent with uniform. The experiment code is not executed by the window run, so the memory census of G.25 (e) is unchanged; the organizer-protocol replay takes 3.35 s locally.
G.31 e3832ed5 accounting answers. (A) Window construction: k4_drive's factory is the shipped k4_mk(i, cap, seed0) = Attack(seed = seed0 + i mod 2^128, k4 on, wmax = cap), one Attack per window. seed0 is the run's random coin: one uniform 128-bit draw from the model's randomness source, supplied to k4_drive as its input at the start of the run (independent-uniform-random256, 0 gates), so the success probability is taken over seed0. Window i runs the program's HR generator on the key seed0 + i, the same reduced-SHA-256 expansion of distinct keys that the organizer-seeded experiments and the panels run, so the fresh independent windows of the success analysis are the windows of this run; the declared premise (H-global-cost-transfer) is that the HR streams on the distinct keys seed0 + i act as independent uniform coins. Its construction is lowered at one legacy unit (GK = 6,375 gates, the program's word-store unit, as in the queue initialisation of ws) per stored word or field: register file R 256 words, lane array LA 256, sav 32, Mach fields 3, HR fields 4, the Attack scalar fields and empty container headers 27, table_words 1, the seed derivation 2 (one add, one and), call and return 2, in total 583 <= K4_INIT = 640. k4_drive charges GK x K4_INIT on m.o of every window before run_window, so the construction is inside the window's ops, counted against the window cap and against K4_GLOBAL_G. MEAN_G includes it exactly: every panel window gets the same integer 640 x 6,375 = 4,080,000 gates (historically shifting the u22p panel from 139,151,977,612 to 139,156,057,612, and included directly in Wren's r6b panel L-bd6ef745c9 -> G.34's 139,617,506,977). The driver allowance G_BW x 32 x K keeps covering the k4_drive loop body: one budget call, the add to sp, the compare and the xc assertion. (B) Parameter search, the controller and selection work: lowered operation by operation in G.32 (at most 60,661 gates per study window, charged as 2^20, and at most 2^38 for the selection, charged as 2^40). (G.34 states the full-panel MEAN_G + XEQ Bonferroni bound.)
G.32 Parameter-search controller, exhibited (5c4177d6 accounting). Prices are the old-word-RAM / caps-v7 primitive caps used throughout this proof: add64 314, add128 616, subtract128 616, unsigned-compare128 507, unsigned-compare64 253, select64 192, select128 384, and64 64, or64 64; a shift by a constant amount is wiring (0 gates), and a program constant is wiring (0 gates). Every memory access is lowered explicitly rather than priced as a bare select. A 64-bit load costs address calculation (base + constant offset, add64 314), a bounds check against the record limit (unsigned-compare64 253), and word extraction/alignment (a constant shift to the word boundary, 0 gates, followed by one and64 64 to mask off the selected word), for a per-load total of 314 + 253 + 64 = 631 gates. A 64-bit store costs the same address calculation (add64 314) and bounds check (unsigned-compare64 253), extraction of the surviving container bits (constant shift 0 plus one and64 64 to clear the target word's bit field), alignment of the new word (constant shift 0) and the masking-and-merge back into the container (one and64 64 to mask the incoming word to its field plus one or64 64 to merge), for a per-store total of 314 + 253 + 64 + 64 + 64 = 759 gates. The controller runs the candidates one after another (all study windows of a candidate are consecutive), so it keeps one accumulator pair (S1, S2) and no table is addressed by data. Per study window k (k < 2^14): (1) seed_k = seed_base + k: add64 314. (2) Launch the window; its work is the capped window cost WMAX_G + XC_MAX, charged separately. (3) Allocate (4 stores) and read (4 loads) its fixed binary result record of 4 words (ops, xc, stamps, claws): 4 x 759 + 4 x 631 = 3,036 + 2,524 = 5,560. (4) c = ops + xc: add64 314; S1 += c: add128 616; c^2 by schoolbook 64 x 64 -> 128 multiply, 64 rows each of one select64 (the bit-i broadcast of the multiplier), one and64, one constant shift (0) and one add128: 64 x (192 + 64 + 616) = 55,808; S2 += c^2: add128 616. (5) Compare with the current best and keep it: compare64 + 2 select64 = 637. (6) Loop counter and branch: add64 + compare64 = 567. (7) Candidate-boundary test: compare64 253. Total per window 314 + 5,560 + 314 + 616 + 55,808 + 616 + 637 + 567 + 253 = 64,685 <= 2^20 = 1,048,576 gates, so the controller step budget already charged (2^20 gates per window) is not exceeded and no ledger number changes. At each candidate boundary (at most 2^14 candidates, one per window at worst) all quantities are fixed-point Q32.32 integers and the multiplier z (the one-sided Student-t value for the shipped confidence level and degrees of freedom) and 1/sqrt(n) are stored as Q32.32 program constants (wiring, 0 gates) each rounded UP toward +infinity, so that the computed margin is a provable upper bound on the true z*sd/sqrt(n): compute mean = S1 / n and S2 / n by two 128-bit restoring divisions of 128 steps (subtract128 + compare128 + select128 = 1,507 per step, the remainder shift is a constant shift) = 2 x 192,896 = 385,792; mean^2 by a 128-row multiply 128 x (192 + 64 + 616) = 111,616; variance v = S2 / n - mean^2: subtract128 616; then floor(sqrt(v)) exactly by the restoring digit-by-digit (non-restoring-free) integer square root over 64 bit-pairs of the 128-bit radicand, needing no initial guess, each of the 64 steps being one subtract128 (trial remainder minus the shifted partial-root-plus-one), one unsigned-compare128 to test the trial, one select128 to commit remainder and root bit, and one and64 to form the digit mask: 64 x (616 + 507 + 384 + 64) = 64 x 1,571 = 100,544, after which we add 1 (add128 616) so that sd = floor(sqrt(v)) + 1 >= true sqrt(v) is an upper bound; margin = z * sd * (1/sqrt(n)), where z and 1/sqrt(n) are the rounded-up Q32.32 constants, by two 128-row multiplies 2 x 111,616 = 223,232 (no division is needed, 1/sqrt(n) being multiplied in); upper-bound score = mean + margin: add128 616; compare this candidate's upper-bound score against the best-so-far and select, with ties broken toward the lower candidate index via the running best index: compare128 + 2 select128 = 507 + 768 = 1,275; reset of S1, S2: 2 select128 = 768. The selection rule is that the candidate with the smallest upper-bound score mean+margin wins, ties broken by lower index, and this rule applied to the stored per-candidate (S1, S2, n) records (themselves kept as program constants) re-derives exactly the shipped candidate, so the shipped constants are the ones this arithmetic selects on the recorded study results. Per candidate 385,792 + 111,616 + 616 + 100,544 + 616 + 223,232 + 616 + 1,275 + 768 = 825,075 <= 2^24 = 16,777,216 gates, so the selection is at most 2^14 x 2^24 = 2^38 <= 2^40. Both bounds are charged in the parameter_search component (G.26g).
G.33 Meter coverage of the shipped u22q15_eps7 program (extends `u22q14` `G.44`): Executed set: all functions entered during a `2^26` production window (`seed = 9,400,001`) plus module load (`79` code objects, `8,263` bytecode instructions; `u22q15_eps7_census26.log`). Every executed line is M (metered `Mach` op at its `caps-v7` / i64 cap), C (explicit metered charge or `wsg`/`cap`/`ck` guard), or H (fixed host statement covered by the surrounding block charge): (1) Static module-load 6-core `k4q` setup (`T124+X1..X5`: `288` groups, `6,528` classes, `135` 256-lane blocks, `32,256` unique 18-bit prefixes, `_K4_BUILD_OPS = 530,708,684 -> K4_SETUP = 530,774,220 <= K4_SETUP_PRICED = 1,140,000,000`, `0` recursion/dynamic containers); (2) Flat-array `Gen`, `Mach.gF`, wire-canceling `build_even_only` (`L440`, `GEN_CAP = 1,024`, `mean f0_cost = 472.50`, `WS_R_ITER = 320`); (3) Complete metered `512->24` `pop32_swar` prefilter in `Attack.ws()` (`WS_R_DRAW = 128` at `L644`, `WS_R_SCAN = 280`, freeing `ts/tc/tm = None` before `wsg(WS_R_SETUP)` + `GW*4*s.W` init for `6 x 26,624` `32 B/row` = `4` 8-byte words/row, `_DPK = (52, 17)`, `6` slots in `_hit_dp`); (4) `CHUNK = 8` `_resolve_claw`, narrow-wire walk/`_cutscan_scalar`, `6`-core `k4_eval` (`XGR` summed over `135` blocks), and flat scalar `k4d`; all guards (`g8, g1, g6, g2, g10, g11, g13, g14, g15, gate_full`) active, guaranteeing `assert m.o <= wmax` and `assert xc <= XC_MAX` on every path.


G.34 Full no-wrapper panel MEAN_G + XEQ Bonferroni bound (replaces the historical 3-seed 1.005 path margin). Instead of scaling an import-wrapped panel, `u22q9` prices `MEAN_G` directly from Wren's completed 8,192-seed organizer-script-path (`run_candidate_hr.py`, no `_wc` wrapper) `r6b` HR panel (`L-bd6ef745c9` / `R-e52eb057`, build `c97905c3`, seeds `9,999,001..10,007,192`, all `8,192 / 8,192` windows complete with `1,258` claws, `x = o + xc + 4,080,000` (`K4_INIT`): `mean_1 = 139,495,290,894.740966796875`, `sd_1 = 3,513,252,426.6889958663`, standalone 6-way Bonferroni `MEAN_G_r6b = 139,609,224,558`) PLUS the measured `XEQ` increment from `R:/research/sha256-r39/evidence/LODESTAR_XEQ_20261204/` (`N_2 = 125` paired seeds covering `9,999,001..9,999,128` excluding the 3 missing seeds `9,999,022-9,999,024`: `delta_o = 0` on all 125 seeds, `delta_xc = c_i x 57,375` with `sum c_i = 233`, `mean_2 = 106,947.0`, `sd_2 = 107,176.428663`, `max = 573,750` at seed `9,999,063`). Splitting the `MEAN_G` slot's 6-way Bonferroni error allowance (`alpha_M = 0.01 / 6`) equally between the two independent sample terms (`alpha_1 = alpha_2 = 0.01 / 12`) preserves the exact `5 x (0.01/6) + 0.01/12 + 0.01/12 = 0.01` (`>= 99%` joint) coverage across all six empirical parameters: `t_{8191, 1 - 0.01/12} = 3.14502508` gives `UCB_r6b = 139,617,369,201.285`, `t_{124, 1 - 0.01/12} = 3.21437934` gives `UCB_xeq = 137,760.526`, and `UCB_r6b + UCB_xeq = 139,617,506,961.811`; adding the `2^-40` Hoeffding margin `ceil((WMAX_G + XC_MAX) x sqrt(ln(2^40) / (2 x G_BW))) = ceil(14.21) = 15` yields `MEAN_G = 139,617,506,977` (which also exceeds `139,609,224,558 + max(XEQ) = 139,609,798,308` by `+7,708,669` gates). The shipped program sets `MEAN_G = 139,617,506,977` and `K4_GLOBAL_G = G_BW x MEAN_G` (`L1014-1015`), so at least `G_BW` script-path windows fit `K4_GLOBAL_G` whenever the true mean per window is at most `MEAN_G`.
G.35 HR generator lowering (424c67b7 accounting: list.pop in the generator). The shipped HR has no buffer, no list pop and no per-word call: `ws` takes each 16-word block from one call of `HR.blk16` (called in `ws`), which runs two target compressions on the key words k[0..3] and the counters c and c + 1 (charged GSHA + GW xc each, the same charge per compression as in 424c67b7) and wires their two 8-word outputs, each in reverse word order, into the 16 fixed word slots of the block. That placement is a fixed permutation of output wires into fixed slots: no address calculation, bounds test, masking, merge or control executes, and the 16 slot moves sit inside the `GB x 18` charge of `ws`. The words returned are exactly the words of the 424c67b7 generator in the same order (same keys, counters and output words), so window outputs, claws, ops and xc are unchanged: the outputs of all 16 organizer experiments of this entry (organizer seeds, all 256 trials) are byte-identical to those of the 424c67b7 and u22q8 programs, xc included, and every ledger count stands on G.34/G.39. Inside a window, the HR blocks of `ws` are the only random words; k4_drive's seed0 is one system-coin draw per run (G.31 (A)).
G.36 K4 equality comparison (703c166c accounting: "the direct online budget omits the final compression-output comparison and branch"). The candidate check in `k4q` compares the two 39-round compression outputs word by word and branches on the result. The shipped program charges it explicitly: `m.xc += XEQ` with `XEQ = 9 x GK = 57,375` gates (`L1016`, charged before the comparison executes), covering eight 32-bit equality compares and one branch, each priced at the neutral old-primitive cap K = 6,375, which is at least the published cap of a 32-bit compare and of a conditional branch. The charge is unconditional: it is added on every reached candidate, whether the comparison succeeds or fails, so no executed comparison is uncharged. It is inside the per-block xc bound XGR = 1,256,742 asserted by `cap` (`L962`), so every guard still stops before a block whose ops + xc would pass the limit, and the G.24 counter form and the global stop are unchanged in kind. Effect on the panel, measured: the `u22q8` program was replayed on 125 of the `r6b` cohort seeds (`9,999,001..9,999,128` excluding missing seeds `9,999,022-9,999,024`, evidence `LODESTAR_XEQ_20261204/res`). Per window, ops are unchanged on every seed (max delta 0 vs `r6b`) and `xc` rises by a mean of `106,947` gates (`sd = 107,176.43`, max `573,750` on seed `9,999,063`), which `G.34` adds rigorously via equal-split Bonferroni to Wren's `8,192`-seed `r6b` panel (`L-bd6ef745c9`) to give `MEAN_G = 139,617,506,977`. Memory: the final frozen `u22q9` build (`SHA-256 686794d61b591130a64f725f3e11859f21823b3221733f7c5aae9b7813dc3c25`) uses `1,043,965 B <= 2^20` (headroom `4,611 B`, G.25 (e), G.39) and asserts this bound at import (`L1036`). It was replayed on all 16 seeds of the `LODESTAR_XEQ_20261204/res2` confirmation batch (`9,999,001..9,999,016`) and returned `ops`, `xc`, `n_stamps = 1,258`, and `claw_fp` bit-identical (`do = 0`, `dxc = 0`) on all 16/16 seeds (`u22q9_extras/replay16_diff.txt`).
G.37 Preprocessing bound (227ec26b F-COST-001: the claimed preprocessing_log2 = 67.79 was a 2-dp rounding BELOW the exact offline total). The claimed preprocessing_log2 is now an upward rounding of log2((15,079,483,077,064,489,654,276,096 offline gates of G.26d + 5,289,282,287,697,920 parameter-search gates of G.26g + 7,267,500,000,000 one-time setup gates, K4_SETUP_PRICED 1,140,000,000 x K of G.23c) / 59,073) = 67.790578086633 at 12 decimal places, stated as 67.80 (rounded UP at 2 dp), so it is an upper bound on every charged non-window gate; time_log2 (G.28) already includes all three terms and is unchanged.
G.38 Module-load and library-call audit (f954fcb3 accounting + M-82534223: `K4_MEM_LOG2 = math.log2(K4_MEM)` was an uncapped library call in charged setup). Removed `K4_MEM_LOG2 = math.log2(K4_MEM)` (reporting-only and unused), removed unused dead module-load constants `HIGHMASK` and `C_LOG16`, replaced `_hw` (`int(x,16)`/`.split()`) on `CV_PUB`/`M_PUB` with integer literals, moved SMC harness-table construction (`DA_TAIL`, `_EQ`, `_CAr`, `_CEr`, `_NF`) into lazy `_init_smc()` called only inside the SMC KAT harness (`_smc`/`_run_mate`), and replaced window/driver builtins (`bin().count` -> 8-bit SWAR `_p8`, `abs` -> integer bounds check, `min` -> comparison, `_dpidx` `bit_length`+`reversed` -> explicit unrolled shifts/adds matching `_DPK=(51,16)`, `dict()` -> dict literal). An AST walk over the entire source confirms `0` stdlib module calls (`sys`, `json`, `math`, `random`, `struct`, `hashlib`) at module load or on the window path (leaving only `k4_drive`'s declared `random.SystemRandom().getrandbits(128)` run coin draw of G.31 and harness-only calls). The production driver `k4_drive(seed0, ...)` takes its 128-bit coin as a required input instead of drawing it with a library call (G.31 (A)).
G.39 History (u22q9): flat-array kernel lowering and >= 4 KiB Variant-C memory headroom (now superseded by G.41 u22q11 scalar walk). (a) Flat-array lowering (`allocate`, `Mach.gS`, `make_kernels_folded`): eliminated `dying=[]` / `.pop(0)` / `freelist.append` / `out_recs.append` in `allocate` using two scalar dying slots (`d0, d1`) and preallocated `[0]*nrec` / `[None]*nrec` buffers with explicit length `fl_n`; eliminated `f.pop()` / `len(f)` in `Mach.gS(f, n)` (returning `(v, n - 1)` with identical `s.o += n*(n.bit_length()+1)*445 + n*314`); and eliminated `ks=[]` / `.append()` / `dict(...)` in `make_kernels_folded` using a 2-slot array `[None, None]` of 5-tuples `(recs, dppol, nreg, fn, gates)`. Zero `.pop()`, dynamic `.append()`, or `dict()` remain in any of the three functions (`prefile_scan._execution_charge_findings() = []` vs `u22q8`). Equivalence proof on the frozen `u22q9` build (`64,163 B`, SHA-256 `686794d61b591130a64f725f3e11859f21823b3221733f7c5aae9b7813dc3c25`): all 16 organizer experiments (`orgout.py`, `256` trials each) match `u22q8` byte-for-byte (`16/16 SAME`, `kat_q9all.log`), and all 16 HR confirmation seeds (`9,999,001..9,999,016` via `LODESTAR_XEQ_20261204/in/run_candidate_hr.py`) match `LODESTAR_XEQ_20261204/res2` identically (`do = 0`, `dxc = 0`, `1,258` stamps, identical `claw_fp` on `16/16` seeds, `replay16_diff.txt`). (b) Memory headroom (`>= 4 KiB`): factored duplicated wheel-insert logic, `_fsp`, and `_dor` in `stage2`, factored `_bc` and `_k4m` in `k4q`, collapsed `run_window`'s two-phase tail loop, and bound non-test hot method references cleanly without altering any modeled `Mach` operation, charge, or `check=True` assertion. Under `census_v8g.py` (Variant C, Python `3.14.4`, `win = 2^26`, seed `9,400,001`, `q9_census26.log`), executed stored bytecode drops from `64,442 B` (`u22q8`) to `59,880 B` (`132` code objects, `10,663` instructions) with `78 x 32 = 2,496 B` constants and unchanged `981,589 B` data, giving history u22q9 peak RAM `1,043,965 B <= 1,048,576 B` (history headroom **`4,611 B`**; u22q11 scalar walk is `982,265 B`, G.41).
G.40 Output interface (3f786860 F-OUTPUT-001: the submitted executable returned no message pair). The shipped program returns the collision through every path the organizer can observe: `k4_drive` returns `(success, spent, drive, found)` where `found = (M0, W_a, W_b)` is the retained tuple set at the success branch of `k4q`; and every experiment handler that runs a window `Attack` (`_run_window_small`, `_run_equalg`; `_run_transplant` runs no window) fills `message_a_hex` / `message_b_hex` from `_pair(A)`: the two complete messages are `M0 || W_a` and `M0 || W_b`, 128 bytes each, 32-bit big-endian words, null only when the window did not succeed. Both messages share the first block M0 (the charged prefix), so their round-39 chaining values coincide after the second block and the target profile's padded digests are equal; this encoding was checked against the organizer's reference digest (verifier/hash_functions.py) on 64- and 128-byte messages. Bounded organizer runs do not reach a success, so their outputs are unchanged.
G.41 History: u22q11 row (superseded by G.42 u22q12 below): Apple #1 parity-split scalar walk (`S2_even_folded`, R-03c8807d lineage on clean `u22q9_ready` base) + `g15` `XGR` overflow fix. In `Attack.ws()`, `build_even_only(consts(cv), m)` (`Gen(31)`, metered op by op under `m.lim`) synthesizes a CV-constant-folded 31-input circuit for even inputs `x[0] == 0` (`f0_cost` ~`614..686` non-NOT gates) while odd inputs use fixed `build_odd_only()` (`F1_COST = 211` gates for `s0(x) - x`); this eliminates bitsliced `R`/`sav`/`LA`/`qw`/`rec`/`wh`/`fs`/`ks` arrays, `make_kernels_folded` rejection retries (`KCAP`/`RCAP`), and stage-2 queue wheel overhead, executing directly at honest narrow `caps-v7` primitive prices (`ADD32=SUB32=154`, `XOR32=AND32=OR32=32`, `EQ32=63`, `CMP32=125`, `AND64=OR64=64`, `AND8=8`, `EQ8=15`, `OR1=1`, `CTZ16=58`, `BR=192`) with every guard (`g8` 16-iter, `g1` hit, `g6` lockstep `resolve_claw`, `g2` cutscan, `g10` final, `g11/g13/g14/g15` k4) intact and `XGR = GW*40 + 17,466*K4_BLKS3 + XEQ + 32,768 = 1,342,789` (`L858`, covering `seed=9,999,022`). Measured across `N = 512` fresh HR production windows `9,999,001..9,999,512` (`u22q11_512seed.jsonl` in `AXIOM_u22q11_apple1_20261205`): `512/512` complete `1,258` distinct `k4` claws (`max_xc = 1,928,562,619 <= XC_MAX`, `max_tot = 115,616,356,738 < WMAX_G`), sample mean `mean = 106,359,078,198.42` (incl. `K4_INIT = 4,080,000`), sample `sd = 2,760,602,565.42`, one-sided 6-way Bonferroni Student-t (`t_{511, 1-0.01/6} = 2.94906814`) upper bound `UCB = 106,718,872,030.37`, plus `2^-40` Hoeffding margin `13.77` -> **`MEAN_G = 106,718,872,045`** (`L855`). Bit-for-bit Python == C parity (`u22q11_panel.c`) is verified across all `16/16` seeds `9,999,001..9,999,016` (`win = 2^26`, `do = 0`, `dxc = 0`, `k4d = 1,258`, identical `claw_fp`, `u22q11_16seed_parity.jsonl`) plus `3/3` `win = 2^20` seeds. Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 763,763,021,362,998,065,078,732,915,054,730`; offline (G.26d) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 763,763,036,442,481,147,432,504,857,028,746`; `D = 59,073`; history u22q11 `time_log2 = 93.384612876374` (`ceil_12(log2(N/D))`); `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `57,737 B`, SHA-256 `25b2fe3c044c6303b26ec37b6361faa6e416ed75a4d8f9b99ef8f625e78087fd`): `939,157 B` data + `41,380 B` stored `co_code` (`83` code objects, `7,118` instructions) + `54 x 32 = 1,728 B` constants = **`982,265 B <= 2^20`** (headroom **`66,311 B`**, asserted at import `L878`). All `16/16` organizer KATs pass (`<= 5s <= 20s`).
G.42 History: u22q12 row (superseded by G.43 u22q13 below): (supersedes G.41 u22q11 and G.28 u22q9 for pricing; updated for `c848b9f2` + `f523f9ae` meter & flat-array fix): Stacked R39 levers (`STACK_BEST`: `R-377af5aa` / `R-03c8807d` / `R-cd69473d` / `R-457700eb` / `R-16833ceb`): (1) `S2-v2` chunked `_resolve_claw` (`_adv8` + 16-step chunk + 4-step bsearch); (2) `DPB = 6, MAXS = 1024, CUTP = 512, lim2 = (lim1 * 3) // 2` (`_DPW = 26,112` x `6`); (3) completely metered `best48_f0` (`P.SCREEN = 0, n_draws = 48`, flat-array `Gen`/`Mach.gF`/`build_even_only`/`build_odd_only` with `GEN_CAP = 1,024`, zero dynamic containers on the charged path, `WS_R_DRAW = 96`, `WS_R_ITER = 256`, `WS_R_SCAN = 280`, `mean f0_cost = 616.73`, `max ge.nr = 724 < 1,024`); and (4) `Apple #4` `XEQ = 703` (`XGR = 1,286,117` at `L925`) + flat `k4D_a`/`k4D_u`/`k4D_n`. Every statement of `Attack.ws()`, `Gen`, `build_even_only`, failed windows, `G_BW` amplification, and `G.26g` study windows is bounded by `m.o + m.xc` (`G.33`). Measured across `N = 512` fresh HR production windows `9,999,001..9,999,512` (`u22q12_fix_512seed.jsonl` in `AXIOM_u22q12_fix_20261205`): `512/512` complete `1,258` distinct `k4` claws (`max_xc = 1,813,574,195 <= XC_MAX`, `min_tot = 74,135,884,153`, `max_tot = 88,671,702,485 < WMAX_G`), sample mean `mean = 78,894,796,149.12` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,848,210,129.94`, one-sided 6-way Bonferroni Student-t (`t_{511, 1-0.01/6} = 2.94906814`) upper bound `UCB = 79,135,676,387.82`, plus `2^-40` Hoeffding margin `13.77` -> **`MEAN_G = 79,135,676,402`** (`L922`). Bit-for-bit Python == C parity (`u22q12_panel.c`) is verified across all `16/16` seeds `9,999,001..9,999,016` (`win = 2^26`, `do = 0`, `dxc = 0`, `k4d = 1,258`, identical `k4D` fingerprint, `u22q12_fix_16seed_parity.jsonl`) plus `3/3` `win = 2^20` seeds. Parameter search (`5,744 + 512 + 656 + 512 = 7,424` << `2^14`) remains covered by `G.26g` (`5,289,282,287,697,920`). Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 566,356,656,691,502,242,348,042,354,038,660`; offline (G.26d) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 566356671770985324701814296012676`; `D = 59073`; superseded u22q12 coordinate was 92.953198674824; `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `60,851 B`, SHA-256 `da7d2a319e3a8df60cdbcf7f4d96bbfa94d62ad1f038f093f5591e8e4489a39f`): `939,157 B` data + `45,612 B` stored `co_code` (`78` code objects, `7,718` instructions) + `49 x 32 = 1,568 B` constants = **`986,337 B <= 2^20`** (headroom **`62,239 B`**, asserted at import `L945`). All `16/16` organizer KATs pass (`<= 20s` local).
G.43 History: u22q13_eps7 row (superseded by G.44 u22q14_eps7 below; safe EPS_KEY = 2^-7 d09c92ee sibling): Stacked Wave 3 levers on `u22q12_fix`: (1) Algebraic `maj_v` cancellation (`~x_j + x_j = 1`) in flat-array `build_even_only` (`mean f0_cost = 490.96`, `max ge.nr = 624 < 1,024`, verified exact vs `fstep`, `G.33`); (2) Narrow walk wiring (`BR = 192` on 1-bit `x&1` parity tests, `OR1+BR = 193` on `(pa^pb)&1`, `6*OR1 = 6` on 6-bit zero test `(nv&0x3F)==0`, `-41` gates/step); (3) Storage-faithful `8 x 22,528` packed DP table (`_DPK = (44, 17)`, `40 B/row = 901,120 B`, `10`-bit `ck` + `10`-bit `len` + `20`-bit `id` = `40` bits/slot, `MAXS = 768`, `CUTP = 256`, max `cur_len <= 1,023`, `max_idc = 991,715 < 2^20`), reclaiming the dead `16,384 B` bitsliced `R + LA` array term in `K4_MEM` (`L167` bitsliced history superseded by scalar `xs/st_step/cnid` `3,072 B`); (4) Flat scalar `caps-v7` `k4d` (`gZ(0, 2048)`/`gZ(0, 8)`, zero tuples); and (5) Accepted `d09c92ee` ceiling `EPS_KEY = 2^-7` (`DIV_G = 0.0014945178524843457`, `G_BW = 7,156,761,936,740,754,557,490`, verbatim `d09c92ee` `H-cross-claw` premise). Measured across `N = 512` fresh HR production windows `9,999,001..9,999,512` (`u22q13_512seed.jsonl` in `AXIOM_u22q13_eps7_20261205`): `512/512` complete `1,258` distinct `k4` claws (`max_xc = 1,800,900,098 <= XC_MAX`, `min_tot = 63,872,238,802`, `max_tot = 72,101,842,991 < WMAX_G`), sample mean `mean = 68,213,676,877.91` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,498,755,630.52`, one-sided 6-way Bonferroni Student-t (`t_{511, 1-0.01/6} = 2.94906814`) upper bound `UCB = 68,409,012,142.11`, plus conservative `(WMAX_G + XC_MAX)` `2^-40` Hoeffding margin `14.21` -> **`MEAN_G = 68,409,012,157`** (`L1006`). Bit-for-bit Python == C parity (`u22q13_panel.c`) is verified on `u22q13_eps7` (`3/3` `win = 2^20` + `2^26` seed `9,999,001`, plus full `16/16` `win = 2^26` `u22q13_16seed_parity.jsonl` with identical window code). Parameter search remains covered by `G.26g` (`5,289,282,287,697,920`). Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 489,588,474,314,688,238,601,893,574,093,610`; offline (G.26d) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 489588489394171320955665516067626`; `D = 59073`; superseded u22q13_eps7 coordinate was 92.743057415850; `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `64,566 B`, SHA-256 `2083e46267171abf6cddf2c74500e9882ceaf1599ee5f04bff7d15c0359e68b0`): `988,309 B` data + `45,836 B` stored `co_code` (`78` code objects, `7,757` instructions) + `49 x 32 = 1,568 B` constants = **`1,035,713 B <= 2^20`** (headroom **`12,863 B`**, asserted at import `L1029`). All `16/16` organizer KATs pass (`<= 20s` local).
G.44 History: u22q14_eps7 row (superseded by G.45 u22q15_eps7 below; safe EPS_KEY = 2^-7 d09c92ee sibling): Wave 4 structural + front-end stack on `u22q13_eps7`: (1) Metered `512 -> 24` `pop32_swar` prefilter + `24`-build exact `build_even_only` selection in `Attack.ws()` (`WS_R_DRAW = 128`, `WS_R_ITER = 320`, freeing `ts/tc/tm` before `s.tab`, `mean f0_cost = 472.50` vs `u22q13_eps7` `490.96`); (2) Flat wire-cancelling `build_even_only` (cancelling complementary wire pairs `-w/+w` into `n1` constants and same-polarity duplicates via carry `nxtb` before 3:2/2:2 reduction, FIFO `b[16]`/`bh` index, zero dynamic containers, verified exact vs `fstep` over `4,800` vectors, best48 `f0` `482 -> 475` on seed `9,999,001`); (3) `CHUNK = 8` `_resolve_claw` (`8`-step carry block + `3`-step binary search, shrinking step overshoot by `-2` mean walk steps/claw); and (4) Accepted `d09c92ee` ceiling `EPS_KEY = 2^-7` (`DIV_G = 0.0014945178524843457`, `G_BW = 7,156,761,936,740,754,557,490`, verbatim `d09c92ee` `H-cross-claw` premise). Measured across `N = 512` fresh HR production windows `9,999,001..9,999,512` (`u22q14_512seed.jsonl` in `U22Q14_EPS7`): `512/512` complete `1,258` distinct `k4` claws (`max_xc = 1,864,770,631 <= XC_MAX`, `min_tot = 63,026,802,181`, `max_tot = 72,108,880,346 < WMAX_G`, `max_idc = 999,736 < 2^20`), sample mean `mean = 66,949,217,640.05` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,422,323,047.95`, one-sided 6-way Bonferroni Student-t (`t_{511, 1-0.01/6} = 2.94906814`) upper bound `UCB = 67,134,591,321.27`, plus conservative `(WMAX_G + XC_MAX)` `2^-40` Hoeffding margin `15.0` -> **`MEAN_G = 67,134,591,337`** (`L1021`). Bit-for-bit Python == Hybrid/C parity (`u22q14_panel.c`) is verified across `3/3` `win = 2^20` (`9,400,001`, `9,999,001`, `9,999,002`) AND all `16/16` `win = 2^26` confirmation seeds `9,999,001..9,999,016` (`do = 0`, `dxc = 0`, `k4d = 1,258`, identical `f0_cost` and `k4D` fingerprint, `u22q14_16seed_parity.jsonl`). Parameter search remains covered by `G.26g` (`5,289,282,287,697,920`). Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 480,467,747,898,722,298,051,318,431,151,810`; offline (G.26d) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 480467762978205380405090373125826`; `D = 59073`; superseded u22q14_eps7 coordinate was 92.715927412813; `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `65,097 B`, SHA-256 `9ded1b562ebec934833710c7815402fd115e1e4a4db4b97b88b235ec8f9f2f1d`): `988,309 B` data + `48,378 B` stored `co_code` (`79` code objects, `8,263` instructions) + `53 x 32 = 1,696 B` constants = **`1,038,383 B <= 2^20`** (headroom **`10,193 B`**, asserted at import `L1044`). All `16/16` organizer KATs pass (`<= 20s` local).
G.45 History: u22q15_eps7 row (superseded by G.46 u22q16s1_eps7 below; supersedes G.44 u22q14_eps7 for pricing; safe EPS_KEY = 2^-7 d09c92ee sibling): **6-core `(T124, X1, X2, X3, X4, X5)` + `6 x 26,624` (`32 B/row`) DP + Stage-0 H3 Stack**: (1) Three additional reconvergence-verified `0x800` dense cores `X3=(0x820ed10, 0xdfff3fa0, 41 blks, 43,177,440 entries)`, `X4=(0x8226510, 0x1fff3fa0, 15 blks, 16,094,520 entries)`, `X5=(0x8226110, 0x1fff4060, 8 blks, 7,802,024 entries)` alongside `(T124, X1, X2)` totaling `135` blocks, `288` groups, `6,528` classes, `32,256` unique prefixes, **`147,096,392` valid entries** (`_K4_BUILD_OPS = 530,708,684`, `K4_SETUP = 530,774,220 <= 1,140,000,000`; `0` new `H7` offsets, `0` key overlaps); (2) Full `2,048`-seed paired ALL-48 SMC panel (`u22q15_smc2048_9core.jsonl`, seeds `920,001..922,048`): `T124 p01=3.45290e-05`, `X1=-0.0015`, `X2=-0.0173`, `X3=-0.9765 (Bonf6=-1.07160)`, `X4=-1.0183 (Bonf6=-1.11298)`, `X5=-0.9948 (Bonf6=-1.09146)` -> combined 6-core weighted `dlog2 = -0.3709`, `LCB99 = -0.39482`, **`Bonf6 = -0.401203`** (`EN_eff = 111,385,267`, `p_tail_6 = 2^-74.726232`, `F8` density `9/128` verified over `200,000` random valid entries/core `|z| <= 1.09`), conservative `PI_BAR_cons = 0.00415210`, and Accepted `d09c92ee` ceiling `EPS_KEY = 2^-7` (`DIV_G = 0.010942280031392538`, `G_BW = 5,157,352,920,238,274,904,064`, verbatim `d09c92ee` `H-cross-claw` premise); (3) Word-aligned `6 x 26,624` (`32 B/row` = `4` words/row, `_DPK = (52, 17)`, `851,968 B` DP RAM) + `u22q14` `512->24` `pop32_swar` / `wire_cancel` / `CHUNK=8` walk; (4) Complete non-circular Stage-0 -> Stage-1 -> Stage-2 offline construction (`307 B` total advice including `+24 B` for `X3..X5` `(E11_BASE, T11)` pairs; Stage-0 `offline_stage0_sfs_origin_K = 2^54` ops at `K` + `2^44` compressions, `L1235`). Measured across `N = 512` fresh HR production windows `9,999,001..9,999,512` (`u22q15_512seed.jsonl`): `512/512` complete `1,258` distinct `k4` claws (`max_xc = 3,280,863,657 <= XC_MAX`, `min_tot = 72,776,429,527`, `max_tot = 82,147,141,167 < WMAX_G`, `max_idc = 1,036,831 < 2^20`), sample mean `mean = 77,686,019,998.59` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,491,468,194.44`, one-sided 6-way Bonferroni Student-t (`t_{511, 1-0.01/6} = 2.94906814`) upper bound `UCB = 77,880,405,479.46`, plus conservative `(WMAX_G + XC_MAX)` `2^-40` Hoeffding margin `17.0` -> **`MEAN_G = 77,880,405,497`** (`L1020`). Bit-for-bit Python == Hybrid/C parity (`u22q15_panel.c`) is verified across `3/3` `win = 2^20` (`9,400,001`, `9,999,001`, `9,999,002`) AND all `16/16` `win = 2^26` confirmation seeds `9,999,001..9,999,016` (`do = 0`, `dxc = 0`, `k4d = 1,258`, identical `f0_cost` and `k4D` fingerprint, `u22q15_16seed_parity.jsonl`). Parameter search remains covered by `G.26g` (`5,289,282,287,697,920`). Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 401,657,788,819,289,676,003,620,803,023,488`; offline (G.26d incl. Stage-0 origin) `15,079,599,099,871,213,321,703,424` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 401657803898888781164116412424832`; `D = 59073`; superseded u22q15_eps7 coordinate was 92.457454683533 (`ceil_12(log2(N/D))`); `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `65,003 B`, SHA-256 `c8c2a963b4b3a482fefd6cf0f4b0d019bf27337491364ddbc5d3488c0ff5a793`): `991,381 B` data + `48,378 B` stored `co_code` (`79` code objects, `8,263` instructions) + `53 x 32 = 1,696 B` constants = **`1,041,455 B <= 2^20`** (headroom **`7,121 B`**, asserted at import `L1043`). All `16/16` organizer KATs pass (`<= 20s` local).
G.46 History: u22q16s1_eps7 row (superseded by G.47 u22q17s1_eps7 below; supersedes G.45 u22q15_eps7 for pricing; safe EPS_KEY = 2^-7 d09c92ee sibling): Stacked Wave 5 micro-levers on 6-core `u22q15` (`T124+X1..X5`, `6x26,624` `32 B/row` DP, verbatim d09c92ee H3 `307 B` advice): (1) Zero-risk `k4q` scalar-bit half-adder specialization eliminating all four 256-bit `s._bc` bit broadcasts (`BR=192`/bit explicit scalar branch, `i=tz` constant fold + trailing-zero `tz`/`tz0` skip, pre-masked `~LM` accumulator when `LM != ONES`, every-bit `d1(22..28)` early exit, and 32-bit `d3`/`u3`/`x6`/`a6`/`q3` pre-loop), cutting `2^26` seed `9,999,001` `k4` cost by `~42.6%` (`-7.27B`+ gates/window, `>9%` total, verified bit-for-bit identical to `u22q15` across `3/3` `2^20` `check=True` + `16/16` `2^26` seeds); (2) Metered `ws=(1024, 8)` `pop32_swar` CV prefilter lowering `mean f0_cost` to `469.19` (shrinks `ts/tc/tm` `24->8`); and (3) Accepted `d09c92ee` ceiling `EPS_KEY = 2^-7` (`DIV_G = 0.010942280031392538`, `G_BW = 5,157,352,920,238,274,904,064`, verbatim `d09c92ee` `H-cross-claw` premise). Measured across AXIOM's within-run INDEXED `8,192`-window panel (`AXIOM_idxq16_20261205`, `seed0 = df68eb91761cfce99f9e4efce080f73c`, `i = 0..8191`, built through `k4_mk(i, k4_budget_cap(0), seed0)`): `8,192/8,192` windows complete `1,258` distinct `k4` claws (`max_xc = 3,354,746,548 <= XC_MAX`, `max_idc = 1,048,576 < 2^20`, `max x = 77,620,720,335 < WMAX_G`), sample `mean = 70,366,071,911.55` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,535,293,871.37`, one-sided 6-way Bonferroni (`z = 2.93519947`) base ceiling `70,415,860,999` + `2^-40` Hoeffding margin `15` (exceeding exact `14.5`) -> `70,415,861,014` + `C_GEN = 5,100,000` -> **`MEAN_G = 70,420,961,014`** (`L1044`). Within-run independence diagnostics (`IDX_STATS.json`): 8-block drift slope `-0.04 se`, lag `1..64` ACF `3/64` outside `+-0.02166` (max `|r| = 0.0309`), Wald-Wolfowitz runs about median `4,072` vs `4097.0` expected (`z = -0.552`, `p = 0.581`), transcript SHA-256 `777e9eb4f66f6ab770f3f7943eada12188db8dc82b46b1cf909613ae6f519d5c`; controlled against exact Python == Hybrid C parity (`ctl_0..2` + all `16/16` `2^26` seeds `9,999,001..9,999,016` agreeing within `0.65 se` on `mean_16 = 70,102,605,547.25`, `u22q16s1_16seed_parity.jsonl`). Parameter search (`<= 2^14`) remains covered by `G.26g` (`5,289,282,287,697,920`). Direct gates `G_BW x MEAN_G + G_BW x 32 x K + 1,140,000,000 x K + XC_MAX = 363,186,801,031,534,337,225,063,243,944,576`; offline (G.26d incl. Stage-0 origin) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 363186816111133442385558853345920`; `D = 59073`; superseded u22q16s1_eps7 coordinate was 92.312199609228 (`ceil_12(log2(N/D))`); `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `65,424 B`, SHA-256 `4cddd9fa46017fd55a8160a528b2f9705f56ce9aa5d2cd6e6da801a6e31c4567`): `991,381 B` data + `48,142 B` stored `co_code` (`74` code objects, `8,297` instructions) + `54 x 32 = 1,728 B` constants = **`1,041,251 B <= 2^20`** (headroom **`7,325 B`**, asserted at import `L1067`). All `16/16` organizer KATs pass (`<= 20s` local).
G.47 u22q17s1_eps7 controlling row (supersedes G.46 u22q16s1_eps7 for pricing; safe EPS_KEY = 2^-7 d09c92ee sibling): **8-core `(T124, X1, X2, X3, X4, X5, T124_B0, X1_B0)` + `6 x 26,112` (`32 B/row`) DP + `DPB=6, MAXS=1023, CUTP=512` (`OPT2` import/setup lowering)**: (1) Two additional reconvergence-verified `lo=6` cores `T124_B0=(0x8226d11, 0x1ffec1a0, 16 blks, 11,989,736 entries, Bonf6=-1.12897)` and `X1_B0=(0x820e511, 0xdffec1a0, 5 blks, 2,230,032 entries, Bonf6=-1.07026)` alongside 6-core `u22q15` totaling `156` blocks, `384` groups, `7,616` classes, `36,616` unique prefixes, **`161,316,160` valid entries** (`_K4_BUILD_OPS = 214,090,508`, `K4_SETUP = 214,156,044 <= 1,140,000,000` via sparse DFS active-list + inlined `S0/S1/s0/s1`, exact `_K4_CORES` bit-for-bit match, `0` new `H7` offsets, `0` key overlaps); (2) Full `2,048`-seed paired ALL-48 SMC panel (`L-bcb4ac0da3`): 8-core weighted `dlog2 = -0.41772`, `Bonf6 = -0.449373` (`EN_eff = 118,141,698`, `p_tail_8 = 2^-74.774402`), `F8` density `9/128` verified over `200,000` random valid entries/core (`T124_B0 z = +0.87`, `X1_B0 z = -0.44`), conservative `PI_BAR_cons = 0.00455348`, and Accepted `d09c92ee` ceiling `EPS_KEY = 2^-7` (`DIV_G = 0.011965031061108584`, `G_BW = 4,867,441,183,914,082,697,216`, verbatim `d09c92ee` `H-cross-claw` premise); (3) `6 x 26,112` (`32 B/row`, `_DPK=(51,17)`, `835,584 B` DP RAM) + zero-extra-RAM `DPB=6, MAXS=1023, CUTP=512` + `u22q16s1` `k4q` HA/`ws=(1024,8)`; verbatim `d09c92ee` offline `H3` (`323 B` total advice = `283 B` Tuple-124 + `40 B` for 5 added cores, offline `15,079,483,077,064,489,654,276,096` gates, no Stage-0 category/exhibit). Measured across AXIOM's within-run INDEXED `8,192`-window panel (`L-10dbb55fcf` / `AXIOM_idxq17_20261205`, `seed0 = 28f7074fe294472363937886f2e05437`, `i = 0..8191`, built through `k4_mk(i, k4_budget_cap(0), seed0)`): `8,192/8,192` windows complete `1,258` distinct `k4` claws (`max_xc = 3,821,267,885 <= XC_MAX`, `max_idc = 1,048,576 <= 2^20`, all stored indices `< 2^20`, `max x = 111,208,484,352 < WMAX_G`), sample `mean = 72,721,044,786.33` (incl. `K4_INIT = 4,080,000`), sample `sd = 1,673,841,852.11`, one-sided 6-way Bonferroni (`z = 2.93519947`) base ceiling `72,775,326,941` + `2^-40` Hoeffding margin `15` -> `72,775,326,956` + `C_GEN = 5,100,000` -> **`MEAN_G = 72,780,426,956`** (`L1048`). Within-run independence diagnostics (`IDX_STATS.json`): 8-block drift slope `-2.04 se`, lag `1..64` ACF `3/64` outside `+-0.02166` (max `|r| = 0.0226`), Wald-Wolfowitz runs about median `4,101` vs `4097.0` expected (`z = +0.088`, `p = 0.930`), transcript SHA-256 `d36953b6a8d6443b1997c2d5a509e9e97c35609f230e2097c6c22bb9691cac79`; controlled against exact Python == Hybrid C parity (`ctl_0..2` + `u22q17s1_16seed_parity.jsonl`) AND agreeing within `2.20 se` with the separately seeded `256`-seed HR confirmation panel (seeds `9,999,001..9,999,256`, `mean_256 = 72,518,512,691.27`, `u22q17s1_256seed_hr.jsonl`). Parameter search (`<= 2^14`) remains covered by `G.26g` (`5,289,282,287,697,920`). Direct metered/driver budget `G_BW x MEAN_G + XC_MAX + G_BW x 2000000 + 65536 = 354264182430852886089876765347712` (plus one-time setup `1838494784220000000` in Appendix V3); offline (G.26d) `15,079,483,077,064,489,654,276,096` gates; parameter search (G.26g) `5,289,282,287,697,920` gates; total `N = 25764151048096323525345843064991256192`; `D = 59073`; **`time_log2 = 108.426493305917`** (`ceil_12(log2(N/D))`); `memory_log2_bytes = 20`. Variant-C memory census (WSL Python `3.14.4`, `win = 2^26`, `seed = 9,400,001`, shipped build `65,434 B`, SHA-256 `30f9b42d7d0e6bb75aedbe14949a14203b279080e6688f75e66825000bac6196`): `992,981 B` data + `48,382 B` stored `co_code` (`73` code objects, `8,325` instructions) + `54 x 32 = 1,728 B` constants = **`1,043,091 B <= 2^20`** (headroom **`5,485 B`**, asserted at import `L1071`). All `16/16` organizer KATs pass (`<= 20s` local).

## Appendix V3. Addressed-memory, slot-merge, and driver/setup accounting under collision-gates-v3 (ADDRESSED_MEMORY.md)
Every data-dependent access to a mutable or constant table of the shipped program is priced by an addressed-memory row (reads 3 x w x (M - 1) gates, writes 2 x (M - 1) + 3 x w x M gates, M = 2^address_bits words), plus explicit gate counts for intra-row slot selection/merge and driver/setup control outside Attack.run_window. Every window (online via k4_budget_cap at L1058 and parameter-search via G.26g) has wmax <= WMAX_G = 312983285760; run_window asserts m.o <= wmax on both exits (L983, L1021), and m.o is non-decreasing (L853-855 restores _o only after charging delta to m.xc). Compile-time fixed loop-counter subscripts (xs/cnid/st_step lane/cutscan loops, k4q P_/y/_MID/_TOP/r1_val/r2_val/V2, build_even_only x/Sx/e0/Se/rs, ws tc/tm loops) are wiring; _eval_gen (L501) runs only when check=True.
- `module_load_setup_K` (program_enforced_limit): Covers _K4_BUILD_OPS = 214,090,508 metered ops across all 8 _k4build_all48 calls (L374) plus all <= 65,536 non-builder module-load ops (L2-62, L140-149, L375-390, L618-621, L1023-1075), bounded by K4_SETUP = _K4_BUILD_OPS + 65,536 <= K4_SETUP_PRICED = 1140000000 asserted at L1072.
- `am_setup_k4build_read` (program_enforced_limit): GAP-10: Dynamic width audit gives max(cfl)=512 bits across the 8 cores, so each cfl-bit mask fits in lw <= 2 256-bit words and tr_v/tr_p[221184] (plus pf[16384], tr_c[13824], F[12672], sk_sv/mk[7296], fk_a..fc_a[3072], V0..3[512], anxt[384], _K4LV_I[396], _F1_G) fits in 2*221,184 = 442,368 <= 2^19 words (address_bits 19, width 256). Each primitive in K4_SETUP_PRICED performs at most one 512-bit (= 2 x 256-bit) read: count = 2 x 1140000000 = 2280000000.
- `am_setup_k4build_write` (program_enforced_limit): GAP-10: At most one 512-bit (= 2 x 256-bit) write per primitive in K4_SETUP_PRICED at address_bits 19, width 256: count = 2280000000.
- `am_online_xs_hit_read` (program_enforced_limit): xs[0..255] (width 32, address_bits 8): data-dependent read l_idx = base + k_ in _hit_dp (<= LI = 100663296 hits/window, NW = 4867441183914082713600); count = 489972672658933746767600025600.
- `am_online_xs_hit_write` (program_enforced_limit): xs[0..255] (width 32, address_bits 8): at most one data-dependent write per DP hit; count = 489972672658933746767600025600.
- `am_online_cnid_hit_read` (program_enforced_limit): cnid[0..255] (width 32, address_bits 8): _hit_dp reads s.cnid[l_idx] once per DP hit; count = 489972672658933746767600025600.
- `am_online_cnid_hit_write` (program_enforced_limit): cnid[0..255] (width 32, address_bits 8): at most one data-dependent write per DP hit; count = 489972672658933746767600025600.
- `am_online_st_step_hit_read` (program_enforced_limit): st_step[0..255] (width 32, address_bits 8): _hit_dp reads s.st_step[l_idx] once per DP hit; count = 489972672658933746767600025600.
- `am_online_st_step_hit_write` (program_enforced_limit): st_step[0..255] (width 32, address_bits 8): at most one data-dependent write per DP hit; count = 489972672658933746767600025600.
- `am_online_tab_row_read` (program_enforced_limit): GAP-01: Each tab row packs 6 slots x 40 bits ((ck<<30)|((cur_len&0x3FF)<<20)|(cur_id&M20), L887-897) = 240 bits inside one 256-bit word (width 256, address_bits 15); one row read per DP hit (<= 100663296/window); count = 489972672658933746767600025600.
- `am_online_tab_row_write` (program_enforced_limit): GAP-01: _hit_dp performs at most one 256-bit merged row write per DP hit (using online_tab_slot_select_merge) plus 26,112 row zero-inits in ws (L718); <= 100689408/window; count = 490099771283128111295417548800.
- `online_tab_slot_select_merge` (program_enforced_limit): Exhibited Boolean lowering of _hit_dp L883-897 over 256-bit row R = [0^16 || R_5 || ... || R_0] (each R_s = 40 bits: ck_s[39:30], len_s[29:20], id_s[19:0]; new_slot = (ck<<30)|((cur_len&0x3FF)<<20)|(cur_id&M20), wiring): (1) empty/ck match across s=0..5: is_zero_s (~OR40, 39x6=234 OR1), ck_eq_s (~OR10(R_s[39:30]^ck), (10+9)x6=114), nz_ck_eq_s (6 AND1), hit_any_s (6 OR1), alive_s chain (5 AND1), fe_s/fc_s one-hots (10 AND1), ins_done (1 AND1) = 376 gates; (2) col_flag (5 OR1) + one-hot old_len(10b)/old_nid(20b) mux OR_s(fc_s & R_s[b]) (30x(6 AND1+5 OR1)=330) = 335 gates; (3) 5-stage 10-bit ripple-borrow '<' min_len tournament (per stage: lt10 37 gates + 10b select 30 gates + s AND1 for onehot idx_5) = 5x67+15 = 350 gates; (4) full 19-bit cur_len >= sl_len / min_len via hi_ge = OR9(cur_len[18:10]) (8 OR1), ge_old = (~lt10(cur_len[9:0],old_len))|hi_ge (38), ge_min = (~lt10(cur_len[9:0],m_5))|hi_ge (38), write-enable we_s = fe_s | (fc_s & ge_old) | ((~ins_done) & idx_5[s] & ge_min) (6x5=30) = 114 gates; (5) 6 x 40-bit 2:1 row-merge mux (we_s & new_slot[b]) | ((~we_s) & R_s[b]) = 240x3 = 720 gates. Total = 1,895 <= 2,048 Boolean gates/hit x 489972672658933746767600025600 = 1003464033605496313380044852428800.
- `am_online_keys_read` (program_enforced_limit): GAP-02: p = (a<<32)|u is 64-bit (width 64, address_bits 11). k4d (L724-738) runs per f9 claw BEFORE k4_eval and loops in while True (L729-737): every continuation iteration adds L730 (AND64+EQ32+BR=319) + L735 (2*EQ32+AND8+BR=326) + L737 (ADD32+AND32=186) = 831 gates to m.o, while the final iteration adds L728 (340) + L730 (319) + L732 (317) = 976 >= 831 (empty, 0 keys reads) or 340+319+326 = 985 >= 831 (dup match, 1 keys read). Thus <= 1 read per >= 831 m.o gates, so reads/window <= floor(WMAX_G/831) = 376634519 (program_enforced_limit via L983/L1021); count = 1833246369064271080162950758400.
- `am_online_keys_write` (program_enforced_limit): GAP-02: Written only at gZ(0, 2048) init (once/window when k4C_keys is None, L726) and when n = int(cnt < 1258) == 1 incrementing s.k4C_cnt (L732-733): <= 2048 + 1258 = 3306/window; count = 16091760554019957451161600.
- `am_online_bmp_read` (program_enforced_limit): GAP-04: Indexing the 2,048 bitmap bits directly by h = (z<<8)|b (width 1, address_bits 11) prices the full 2,048-way bit read with zero intra-word variable shift; 1 read per k4d iteration (<= 376634519/window at >= 831 m.o gates/iter); count = 1833246369064271080162950758400.
- `am_online_bmp_write` (program_enforced_limit): GAP-04: Written at gZ init (L726: 8 x 256b = 2,048 1-bit flags) and on <= 1,258 accepted inserts (L732-733): <= 3306/window; count = 16091760554019957451161600.
- `am_online_k4d_write` (program_enforced_limit): GAP-03: k4_eval runs only when k4d returns 1 (L876-877, <= 1,258 times/window via L732 cnt<1258 and L743 gate_full). Writes/win <= 2*1258 (L664 init) + 2*1258 (L742) = 5032; count = 24492964037455664214835200.
- `am_online_k4d_read` (program_enforced_limit): GAP-03: k4D_a/u are write-only during k4_drive; charged conservative <= 2 x 1,258 = 2516 reads/window; count = 12246482018727832107417600.
- `am_online_resolve_axbx_read` (program_enforced_limit): GAP-05: Matching chunk returning at L941-949 performs 3x2 (L945 ax[mid],bx[mid]) + 2 (L947 ax[hi-1],bx[hi-1]) = 8 reads after charging entry (1,077) + chunk (3,798) + 3 bsearch jeq32 (765) + exit test (215) = 5,855 m.o gates -> reads/win <= 8*floor(WMAX_G/5855) = 427645816; count = 2081540856926943975948966297600.
- `am_online_resolve_axbx_write` (program_enforced_limit): GAP-05: L930 inits 18 words once per non-early-return call (>=1,077g -> <= 290606579 calls/win) and each rem>=8 chunk (L932-939) writes 18 words (>= 471 + 3072 + 255 = 3,798g -> <= 82407394 chunks/win) -> writes/win <= 6714251514; count = 32681224338401082305710028390400.
- `am_online_k4q_desc_read` (program_enforced_limit): GAP-06: Each while m.jnz(h2) survivor (L828-838) charges 447 + 567(g13) + 19,125(GK*3) + 26,592(32b gather) + 25,500(GK*4) = 72,231 m.o gates before reading gidx & _Q[gi] (<= 960 <= 2^10 descriptors) -> <= 2*floor(WMAX_G/72231) = 8666176 reads/win; count = 42182101969447809674615193600.
- `am_online_k4q_cs_read` (program_enforced_limit): GAP-06: Total a3 words across 384 groups is K4_NC3 = 7,616 <= 2^13. Each a3 iter (L839-844) adds >= 567(g14) + 6,280(GW*20) = 6,847 m.o gates; each b3 iter (L847-849) adds >= 567(g15) + 40,760(mkw) + 319(eq3) = 41,646 m.o gates (+1 each for CapStop boundary) -> <= 53226338/win; count = 259076069650131129474030796800.
- `am_online_ws_ts_write` (program_enforced_limit): GAP-07: L674 gZ inits 10 entries + L698 writes ts[mi] at most once per draw (nd <= 1,024; L695-697 read by loop counter ti_): <= 1034/win; count = 5032934184167161525862400.
- `am_online_ws_tctm_write` (program_enforced_limit): GAP-07: tc[10] (10x256b) + tm[10] (10x512b = 20x256b) = 30 <= 2^5 256-bit words; 30 inits + <= 1,024x3 argmin/fallback writes (L698, L700; L703 reads by ki): <= 3102/win; count = 15098802552501484577587200.
- `am_online_opa_read` (program_enforced_limit): GAP-08: L707-708 scans ge.nr <= GEN_CAP = 1,024 (assert i < GEN_CAP at L399) across kg <= 10 builds/window: <= 10240 reads/win; count = 49842597723280206987264000.
- `am_online_gen_opab_write` (program_enforced_limit): GAP-08: Each build allocates Gen.op/a/b[0..1023] via gZ (3x1,024) and stores at data-dependent s.nr < 1,024 (L400) across kg <= 10 builds/win: <= 61440 writes/win; count = 299055586339681241923584000.
- `am_online_beo_wires_read` (program_enforced_limit): GAP-09: L458-492 reads b/nb/bw[0..15] (assertions assert bn<16, nn<16 keep nc,bn,nn<=16) at <= 492 reads/col x 32 cols x 10 builds = 157,440 <= 262144 reads/win; count = 1275970501715973298873958400.
- `am_online_beo_wires_write` (program_enforced_limit): GAP-09: 48 gZ inits + <= 212 writes/col x 32 cols = 6,832/build x 10 builds = 68,320 <= 131072 writes/win; count = 637985250857986649436979200.
- `am_online_gf_cd_read` (program_enforced_limit): GAP-09: build_even_only calls g.full <= 512 times/build x 10 builds = 5,120 calls/win; <= 3 c/d reads/call = 15,360 <= 65536 reads/win; count = 318992625428993324718489600.
- `am_online_gf_cd_write` (program_enforced_limit): GAP-09: 5,120 g.full calls/win x (6 init + 3 append writes to c/d[0..2]) = 46,080 <= 65536 writes/win; count = 318992625428993324718489600.
- `am_offline_stage1_read` (program_enforced_limit): Every primitive of STAGE1_SFS (9007199288295424 primitives, program_enforced_limit) performs at most one 256-bit LD from MEM[0..32767] (address_bits 15); count = 9007199288295424.
- `am_offline_stage1_write` (program_enforced_limit): Every primitive of STAGE1_SFS performs at most one 256-bit ST into MEM[0..32767]; count = 9007199288295424.
- `am_offline_tuple_gen_read` (program_enforced_limit): Every primitive of TUPLE_GEN (2675138178658074624, program_enforced_limit) performs at most one 256-bit LD from MEM[0..32767]; count = 2675138178658074624.
- `am_offline_tuple_gen_write` (program_enforced_limit): Every primitive of TUPLE_GEN performs at most one 256-bit ST into MEM[0..32767]; count = 2675138178658074624.
- `am_offline_stage2_read` (worst_case): GAP-11: Every STAGE2_SCORE primitive (2362724779492369498112, worst_case over 1,024 pairs incl. post-selection recomputation on all 7 added G.47 cores well inside 512-tuple cap) performs at most one 256-bit LD from MEM[0..32767]; count = 2362724779492369498112.
- `am_offline_stage2_write` (worst_case): Every STAGE2_SCORE primitive performs at most one 256-bit ST into MEM[0..32767]; count = 2362724779492369498112.
- `gate_metered_global_budget` (counted driver/constructor lowering superseding G.31(A) 32xK and 583<=640): In gate_metered_global_budget.gate_count, the direct component is the explicit addition (op: add) of: (1) G_BW x MEAN_G = 4867441183914082697216 x 72780426956 = 354254447548485057924472552554496 online metered gates (which also already contains A.m.o += GK*K4_INIT inside k4_drive L1065); (2) XC_MAX = 9780727680 final-window overrun; (3) G_BW x 2000000 = 9734882367828165394432000000 Boolean gates for all unmetered control and initialization outside Attack.run_window per window (using exact caps-v7 integer_caps_by_width: k4_budget_cap L1056-1058 = 2*ucomp128 1018 + and1 1 + br 192 + sub128 634 + ucomp128 509 + sel128 384 = 2,738; k4_mk L1059-1060 = add128 634 + and128 128 = 762; Attack.__init__ L658-665 + Mach.__init__ L527 + HR.__init__ L653 scalar assignments/inits <= 90,000 + 2,516 zero-init loop steps for s.k4D_a/u[1258] x (add32 154 + ucomp32 125 + br 192 = 471) = 1,185,036 -> 1,275,036; and k4_drive per-iteration body L1064-1066 dv+=32 314 + m.o+=GK*640 314 + ucomp64+br 445 + sp+=o+xc 948 + succ/budget test 702 + loop step 1,335 = 4,058; sum = 1,282,594 <= 2000000 Boolean gates/win); and (4) 65536 Boolean gates for one-time k4_drive entry/exit (128-bit seed0 assertion + sp=dv=0 + final return <= 2,048 <= 65536). One-time module-load setup (K4_SETUP_PRICED x K + am_setup_k4build_*) sits in its own explicit ledger categories above rather than inside direct_gate_components.
The online rows multiply a per-window bound by NW = G_BW + 2^14 = 4867441183914082697216 + 16384 = 4867441183914082713600 (every online campaign window plus every G.26g parameter-search window), so addressed-memory accesses of both online and parameter-search windows are covered.
Preprocessing under this accounting: the offline rows (offline_stage1_sfs_K, offline_tuple_gen_K, offline_stage2_score_K, the six am_offline_* rows, and target_compressions) total 119223206940136399292215054336 gates = 2^80.739368577094 target-compression equivalents at D = 59,073; adding one-time module-load setup (module_load_setup_K, am_setup_k4build_read/write) and parameter_search brings all non-online rows to 119223206941980183358722752256 gates = 2^80.739368577117 target-compression equivalents (stated conservatively as preprocessing_log2 = 80.74; the pre-v3 value 67.80 in Section G.37 excluded addressed-memory rows and is superseded by this line).
- `parameter_search` construction term (cd1b5a15 accounting): every launched study window constructs its attack object and loads the module outside the capped per-window work; the component adds 2^14 x (2,000,000 + 7,267,500,000,000 + 65,536) = 119070753841741824 gates to the 5,289,282,287,697,920 of G.26g, the per-window construction bound being the one used for the online windows in gate_metered_global_budget and the module load being charged once per launched window (an over-count: the studies ran many windows per process).
