# RULING REPAIR: GLOBAL TOTAL-WORK BUDGET (controlling)

This revision replaces the refuted mean-times-BW charge with a hard global budget. It declares the independent-window / population-mean transfer as `H-global-cost-transfer`, uses `delta=2^-40`, charges exact `B=5542585300242994362398539901495`, charges the metered global driver outside B at 32 word operations per window (`BW*32`), and subtracts the budget-exhaustion event from success. Exact `BW=12481261422505394119694`, `N=5542585699643384617185830180599`, raw `log2(N/2812)=90.6710211398118081815232680271741957031199707810695259494271549011303033345044118340471534920510501215946850378912048874`, upward **90.671022**. Repair 2 (ruling cbe18cc0): every `k4D` append is now metered in `m.o` (`K4D_ST=6`, at most 944 per window, `D=5,664`), the per-claw distinct set is removed from the search, cap `c'=489005664`, charged mean `m'=444072527` (Section 5.1b).

# CONTROLLING GENERATED ROW: SHA-256 R39 S6uv stamp/gate-full full8192

- measured source: `6187ff50800f3017208aac945dcda8c340481e27de4bdc180dbf4b3374826923`
- immutable selection: `c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3`
- final aggregate: `de93a4d643081cba7af6bca05ca75dc481d33ec4473b93f4124e2ee53ced721c`
- selection / held-out: `4096 / 4096`, fresh seeds `8,700,001..8,708,192`
- controlling law: exact post-charge `stamp[943] <= cap` gate-full reachability
- selected cap: `489000000` (measured panel); filing cap `489005664` = `489000000 + 5,664` metered `k4D` shift (Section 5.1b)
- held-out mean retention: `0.9999930171643273`
- held-out Bonferroni-6 LCB: `0.9999782709059409`
- priced retention: `R = 0.99997827`
- held-out mean cost: `443455011.1437988`
- held-out cost UCB: `444066660.1166419`
- charged cost (ceil UCB + 6 + 5,664 metered `k4D` shift + 196 metered window allocations): `444072527`
- exact `BW = 12481261422505394119694`
- exact numerator: `N = 5542585699643384617185830180599`
- raw `log2(N/2812) = 90.6710211398118081815232680271741957031199707810695259494271549011303033345044118340471534920510501215946850378912048874`
- upward six-decimal claim: **`90.671022`**
- filing source: `r39joint_k8_s6uv_stamp_gatefull.py`, `65502 B`, SHA-256 `6f6a5ef0f402750ec72b8e32dd30cf49a554a4cc70f1fa61ea2cf705ccf31947`

Exact ledger:

`N = B + BW*32 + 1100000000 + 2812*2^43 = 5542585699643384617185830180599`, with `B=5542585300242994362398539901495`.

This row is a direct derivative of the S6uv submission `beadcd27-2441-46a3-b654-2953994cbb64`
(itself a derivative of accepted S6t `fa1a027e-7faa-4ccd-8502-3505b8f9ca41`).  Sections 1--4, 5.2--5.3,
the second-order overlap premises, all sixteen organizer experiments, the S6uv
retention/cost law and the preprocessing/memory accounting are inherited.
Only the class-01 tail term changes: priced as a union of five disjoint carriers
(Section 5.3a, 0 added word operations), with the resulting BW/B/N ledger.

# INHERITED ACCEPTED BASE

# INHERITED ACCEPTED BASE (historical; generated row above controls)

# 39-Round SHA-256 Ordinary Collision via `k = 8` Transplant (`Tuple 124`) and 4-Family Shared-Prefix Tree

**Track:** `sha256-r39-prefix-v1` (39-round SHA-256, ordinary full-256-bit collision, classical model, exploratory lane).
**Claimed resources:** `time_log2 = 90.671022` target compressions (`C(39) = 2,812` word ops/compression), `memory_log2_bytes = 20.0` (itemized peak walk-phase `K4_MEM = 1,041,921 B <= 2^20`, headroom `6,655 B` on top of the `30,208 B` `k4D` buffer and `2,560 B` remaining reserve; peak setup-phase `584,292 B`), `preprocessing_log2 = 43`, `nonuniform_advice_log2_bytes = 7.78135971352466` (`220 B`), `success_probability >= 0.39`.
**Normalized scalar:** `time_log2 = 90.671022` (memory `2^20.0` is reviewed separately; no Pareto memory term applies at or below `2^20`) (organizer nominal reference `sha256-r39-nominal-v2` is `128`; direct credited derivative of steph4n-gh submission `8f7d2a0b-1174-4de7-a6f8-fe3f4c86635c`, which claimed `91.290391`).

Evidence labels used throughout:
- **PROVED / EXHAUSTIVE:** exact algebraic derivation or exhaustive enumeration over the full stated finite domain.
- **MEASURED (PARTICIPANT):** full-scale or large-sample measurement run with standalone C/Python verification tools on the exact shipped algorithm and `Mach` operation model, applying **6-way Bonferroni simultaneous family-wise adjustment (`alpha_i = 0.01 / 6 = 0.001667`, `99.833%` one-sided per parameter, `>= 99%` joint FWER)** across all six measured ledger inputs. This derivative prices the class-01 `p_tail = 2^-74.368666` Bonferroni-6 lower bound of the preregistered 61,440-seed union-of-carriers tail panel (Section 5.3a). Because participant panels lack cryptographic pre-commitment (`holdout_nonce` is `null`), absence of selection bias is explicitly disclosed as a heuristic limitation alongside purely algebraic tuple selection, contiguous seed blocks, exact theoretical density cross-checks, and paired `PUB` controls.
- **ORGANIZER-EXECUTABLE:** declared in `experiments/manifest.json` (`experiments/r39joint_k8_s6uv_stamp_gatefull.py`, plain stdlib-only UTF-8 Python, `65502 B` after LF normalization, zero compressed/obfuscated blobs) for deterministic isolated Docker execution by the organizer runner as bounded executable-consistency KATs (not substituted for the full-scale statistical panels).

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
Prior 39-round Pareto entries (`d3a46ae6` at `94.0866` through `820db8f6` at `93.557064`) all used a `k = 4` transplant that froze all eight state words `(A[8..11], E[12..15])` and message words `W[12..15]` to the published semi-free-start (SFS) collision (`CV_PUB, _mpx, M_PUB`), reaching at most `12,107,808`â€“`12,574,440` valid `(a2, a3)` entries across `240`â€“`294` `kappa` groups (`285`â€“`300` bit-sliced prefix blocks, `152,850` worst-case pass ops/claw, `1,025,697 B` RAM).

We introduce two algebraic discoveries that compound multiplicatively:
1. **`k = 8` Transplant (`Tuple 124`, Section 2):** Instead of locking `(A[8..11], E[12..15], W[12..15])` to the published SFS trace, we release `E[12..15]` while constraining `(A[8..11], E[12..15], W[12..15])` so that **both** messages reconverge bit-for-bit to the exact published 256-bit states `(BA[16..19], BE[16..19])` and `(CA[16..19], CE[16..19])` after step 15 with identical `W[16] = G16` and `W[17] = W17PUB`. Across all 307 valid `k = 8` tuples and full exact `F10`-DFA beam search over fibre values, **`Tuple 124`** at fibre `FIB = 0x28b7f117` yields **62,955,816 exact valid entries** (a **5.01xâ€“5.20x expansion** over `k = 4`!), organized into only **48 `kappa` groups** (`1,088` active classes, `9,906,695` distinct `(a2, kappa)` keys) with a tighter 13-bit `E[11]` cube (`8,192` points vs `131,072`).
2. **4-Family 22/29-Bit Prefix-Factorized `k4q` Tree (Section 3):** Exhaustive inspection of all 48 `kappa` groups of `Tuple 124` proves an exact algebraic factorization:
   `kappa = FAM_LO22[f] + MID_D1[d1] + TOP_D2[d2]` (`f in 0..3`, `d1 in 0..2`, `d2 in 0..3`),
   where all 12 groups inside each family `f` have **bit-for-bit identical 18-bit `a2` prefix sets** (sizes `1,312; 4,704; 1,536; 5,376`, totaling only **12,928 unique prefixes = 52 256-lane prefix blocks = 29,952 B of prefix RAM**, `11.6x` smaller than linear storage!) AND identical low 22 bits of `kappa`. Evaluating Stage 0 (bits `0..21`) once per family block, branching 3 ways on `MID_D1` (bits `22..28`) only for surviving blocks, and branching 4 ways on `TOP_D2` (bits `29..31`) only for Stage-1 survivors cuts average `k4q` pass cost from `127,123` ops/claw (`820db8f6`) down to **22,090 ops/claw** (deterministic worst-case survivor-free pass **48,364 ops**), requires **zero ad-hoc group pruning**, keeps **100% of all 62,955,816 entries**, and drops peak walk memory to **1,041,921 B** (`6,655 B` below `1 MiB`).

---

## 2. Algebraic Derivation of the `k = 8` Transplant (`Tuple 124`)

### 2.1 Published SFS anchor and advice (`220 B` total)
From ePrint 2026/1120 Table 23 (and `d3a46ae6` Section 2.1), the 160-byte published 39-round SFS collision pair `(CV_PUB, _mpx, M_PUB)` is:
- `CV_PUB`: `aa79ff87 65c5bb49 d0a84bfd 90ccc398 fac64fb6 4ff7998a b1af5ec5 aa1ed4d5`
- `M_PUB`:  `8334d670 3813877e f19d46d5 77556fc4 902f98c7 0500282c a4235533 9100e365 e76f5fe2 5633326d 9d603088 06a64487 a94ae11e b06304ad 43660038 d80d950f`
- `_mpx` agrees with `M_PUB` on words `0..7, 13..15` and satisfies `M_PUB[i] = (_mpx[i] + K4_DL[i]) mod 2^32`, where `K4_DL[8..12] = [0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800]`, with `G16 = expand(_mpx)[16] = 0xbca1c321` and `W17PUB = expand(_mpx)[17] = 0x71e9ba98`.
- The four modular-difference `s0` filters for rounds `23..26` are `inF(w, D_i, T_i) := ((s0((w + D_i) mod 2^32) - s0(w)) mod 2^32 == T_i)` for `(D8, T8) = (0x40000000, 0x087ff000)` (density `9/128`), `(D9, T9) = (0xf7801000, 0x03010000)` (density `1/64`), `(D10, T10) = (0xc0000000, 0x087ff000)` (exact `|F10| = 301,989,888`), and `(D11, T11) = (0x0601dcd4, 0x1fff41a0)` (exact `|F11| = 200,960`).

Our `k = 8` transplant adds **60 bytes** (15 32-bit words) of nonuniform advice, for **220 bytes total** (`log2(220) = 7.78135971352466`):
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
- **Screening (`screen = 1`):** Draw a fresh 512-bit block `M0`, compute `cv = Compress_39(IV, M0)` (`2,812` ops), compute `S = k4_scr(cv)` (`69` ops; `+3` if `S > 5`; a 3-lane SWAR `Mach` implementation requires `~56 <= 69` ops), accept iff `S <= 5` (up to `DTRY = 8,192` draws), then build folded bit-sliced kernels (`DPB = 7`, `KCAP = 679` gates, `RCAP = 206` regs, `GCAP = 575,000` ops, up to `KTRY = 32` attempts).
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
| **Total Phase-W Peak RAM (`K4_MEM`, asserted in `r39joint_k8_s6uv_stamp_gatefull.py`)** | **`1,041,921`** |

**Phase S (4-family chunked builder, `584,292 B < K4_MEM < 2^20`):** `_k4build_all48()` processes **one `FAM_LO22` family (`512` candidate classes = `64 B` mask) at a time**, freeing `F[0..32]` before the 18-bit DFS and freeing `trans[0..17]` before block transposition. Exact measured maxima across all 4 families (the accepted-base historical four-family build check): `2,048` candidate class records (`57,344 B`), family `PL`+`V` (`16,384 B`), `F[0..32]` at most `1,638` states x `68 B = 111,384 B`, `trans[0..17]` at most `1,324` edges x `68 B = 90,032 B` (during DFS after `F` is freed, `max_stack = 13` entries + `pf <= 5,376 x 4 B` use `<= 49,792 B < 111,384 B`), plus resident code/completed blocks/reserve (`309,148 B`) = **`584,292 B` peak Phase-S RAM** (`464,284 B` below `1 MiB`; CPython `tracemalloc` peak `2.30 MB << 128 MiB` Docker limit).
**Phase G (kernel generation, `< 520 KiB`):** Identical to `d3a46ae6` (`~510 KiB`, generator graph `~49 KiB`, no walk table allocated during Phase G).
**Declared memory coordinate:** `memory_log2_bytes = 20.0`, giving `max(0, 20.0 - 20) = 0.0` memory penalty.

### 4.4 Setup and preprocessing cost (`preprocessing_log2 = 43`, `H3-advice-construction`)
- **One-time runtime setup (`K4_SETUP`):** `_k4build_all48()` counts `_K4_BUILD_OPS = 10,580,028` ops across `_k4st`, `PL`, DFS pop, and `_k4tr`, and adds a generous conservative `+ 2^30 + 6,512` envelope plus the `8 x 256 x 4 = 8,192`-op lane-mask table `R_INIT` (`K4_SETUP = 1,084,336,556 <= K4_SETUP_PRICED = 1,100,000,000`) covering the `8,192` `inF` checks, class sorting, and inner DFS loop bookkeeping.
- **Offline preprocessing (`preprocessing_log2 = 43`, `2,812 x 2^43 = 24,734,613,578,448,896` word ops added directly to `N_TOTAL`):** Generating the `220 B` of nonuniform advice is explicitly budgeted under `H3-advice-construction`:
  1. **Published 39-round SFS collision pair (`160 B`: `CV_PUB, _mpx, M_PUB`, ePrint 2026/1120 Table 23):** As accounted in the accepted 39-round lineage (`d3a46ae6` / `820db8f6` Section 9), selecting this pair from the 93-pair local-collision SFS campaign costs `93 x 2^36 = 2^42.5392` pair constructions plus `93 x 14 x 2^24 = 2^34.35` screens = **`2^42.545` compressions**, leaving **`2^41.1` compressions** of remaining headroom inside the declared `preprocessing_log2 = 43` budget. Furthermore, constructing fresh verified 39-round SFS collisions conforming to the Table 21 differential characteristic from the step-12..17 pin is **directly executed inside `experiments/r39joint_k8_s6uv_stamp_gatefull.py`** (`_smc` solving rounds `18..23` + `_finals` + `_verify_smc_hit` inverting `W[7..0]` and rounds `15..0` across `r39-mate-01..14`, producing `165` `T124` + `152` `PUB` verified 39-round SFS collisions at `< 2^17` compressions and `< 200 KiB` working RAM).
  2. **`Tuple 124` `60 B` offline search (`T124_A, T124_E, T124_W, FIB, E11_BASE, K4_CUBE`):** Exhaustive enumeration of all `307` `k = 8` reconverging tuples (`2^32` F11-cube scan + exact 4-family chunked `F10`-DFA beam search over fibre values) costs `< 2^32` word ops **`< 2^21` compressions** and `<= 584,292 B` working RAM (using the same 4-family chunked DFA as Phase S), fitting with `> 2^20`x margin inside the `2^41.1` remaining preprocessing headroom.
  3. **Offline mathematical analysis theorems (not algorithm preprocessing):** The exhaustive `2^32` row-19 mate proof (`230` offsets, `< 2^34` compressions) and `2^32` `s0(y) - y` `M_48 = 107` proof (`< 2^27` compressions) establish static properties of SHA-256 constants; the attack algorithm never executes them or stores their tables (and even if charged, they sit `> 2^7`x inside the `2^41.1` headroom).
- **Memory & score sensitivity:** Online Phase-W (`1,041,921 B`), Phase-S (`584,292 B`), Phase-G (`< 520 KiB`), `Tuple 124` search (`<= 584,292 B`), and live SMC collision generation (`< 200 KiB`) all run strictly inside `2^20 B`; the original 93-pair SFS campaign was run externally by the pair's authors and is charged at `2^42.545 <= 2^43` compressions under `H3-advice-construction`. Numerically, `2^43` compressions is `~2^-47.7` of total time `2^90.67` (even `2^73` preprocessing shifts `time_log2` by `< 10^-5` bits).

---

## 5. Empirical Panels (6-Way Bonferroni Simultaneous Bounds) and Exhaustive Proofs

To control multiple comparisons across all **six** empirically estimated ledger parameters (`R_SAFE_LB`, `ESW1_UB`, `EN_LB`, `MU_D`, `Q4_UB`, `p_tail`), every single one uses a **6-way Bonferroni-adjusted one-sided confidence bound (`alpha_i = 0.01 / 6 = 0.0016667`, `99.833%` per parameter, `>= 99%` simultaneous family-wise error rate)** on the exact shipped `Tuple 124` ALL-48 4-family algorithm (`g8` interval 16, `g6 = 17,000`, `W9C = 20` ops). `PI_BAR` is fixed above the list-uniform analytic reference and `EPS_KEY = 2^-7` is an explicitly declared heuristic ceiling; neither is represented as a seventh or eighth confidence interval:
- **Selection-bias controls and honest disclosure:** (1) `Tuple 124` (`FIB = 0x28b7f117`) was selected **100% deterministically by exact algebraic DFA counting** (`62,955,816` entries, `48` groups, `52` prefix blocks) before any walk or SMC simulation ran â€” zero statistical selection over tuples or fibres; (2) the accepted S6t historical Discovery (`seeds 8,000,000..8,000,127`) selected its one historical scalar (`WMAX_CAP = 428,000,000`, rounded cleanly to `5,000,000`), which is not controlling here; (3) Holdout (`8,500,000..8,500,255`) and SMC (`1..28`) used contiguous sequential seed ranges with zero seed cherry-picking, cross-checked against exact theoretical expectations (`F8` entries `4,427,108.32` vs `62,955,816 x 9/128 = 4,426,580.8`, matching to `0.012%`; `E[min(N_k, 3)] = 2.2578e-3` vs uniform `2.3066e-3`; `T124` vs `PUB` paired SMC difference `+0.01666` bits); and (4) this derivative prices `p_tail = 2^-74.368666`, the 6-way Bonferroni class-01 LCB of the preregistered 61,440-seed union-of-carriers panel (Section 5.3a), instead of the 28-seed `2^-74.71347` (whose separately reported 99.9% single-parameter LCB `2^-74.74164` was never the priced family). Nevertheless, because participant panels have no cryptographic `holdout_nonce` pre-commitment and organizer seeds are public, non-selection of these panels is explicitly declared as a heuristic premise and limitation (Section 7), not a formally verified commitment.

### 5.1 Discovery Panel (128 windows) and Disjoint Holdout Panel (256 windows)
1. **Discovery Panel (`prod_panel_t124_48_final`, seeds `8,000,000..8,000,127`, 128 full `2^26` screened windows, uncapped, 944-claw gate):**
   - Saturated `944` claws in `128/128` windows; mean `total_ops = 606,803,907`, mean `k4_ops = 20,855,081` (`22,092.2` ops/claw), `max_single_pass = 66,657`.
   - Exact pooled argmin of `(W + 6) / r(W)` occurred at `W = 469,865,014` (`kept = 114,102 / 120,832`, `r = 0.94430283`, `(W+6)/r = 497,578,746`).
   - Rounded cleanly to the nearest `5,000,000` and frozen for the historical one-choice base: **`WMAX_CAP = 470,000,000`** (`r = 0.944518` on that Discovery panel). This value is not priced by the present row.
2. **Disjoint Holdout Panel (seeds `8,500,000..8,500,255`, 256 contiguous disjoint full `2^26` screened windows, `241,664` claws; exact one-sided Bonferroni `t_{255, 1-0.01/6} = 2.963112`):**
   - Saturated `944` claws in `256/256` windows; mean `total_ops = 606,668,204`, mean `k4_ops = 20,852,592` (`22,089.6` ops/claw), `max_single_pass = 77,232`; **0 guard violations** across all 384 windows.
   - **Historical 470M-panel safe pre-`k4q` retention at `W_SAFE = 470,000,000 - B_RESERVE = 467,000,000` (`B_RESERVE = 3,000,000`, proved deterministically in Section 6.1):** Recording `M_pre(i)` (running max of `m.o + R` over every guard strictly before `k4_eval` on claw `i`, taking `max(M_pre(i), m.o_before_g11)`): `kept_safe = 226,576 / 241,664` (`0 / 241,664` monotonicity violations, `max(stamp - M_pre) = 106,062 << B_CLAW`), window mean `r_safe = 0.93756621` (s.d. `0.030207`, s.e. `0.001888`), 6-way Bonferroni lower bound (`99.833%`, `t_{255} = 2.963112`): `0.93197186`. **This 467M value and the 428M/425M S6t values below are accepted-parent history, not the controlling S6uv row.** The controlling S6uv stamp/gate-full row uses `WMAX_CAP = 489,005,664` and `W_SAFE = 486,005,664` with priced `R = 0.99997827` from the fresh panel in Section 5.1b.

   - **Accepted S6t exact-tournament 8,192-window panel (parent history; not controlling for S6uv):** preregistered before 7,936 new windows (SHA-256 `9ec05a5352c7a7f9e0873f6f1a90221e3e2d0bd0e9bcdb39e6f63366a2d536e9`); seeds `8,600,001..8,608,192`. The first 4,096 windows selected `WMAX_CAP = 428,000,000` on the frozen 400M..560M one-million grid by minimizing `(cap+6)/LCB`. The disjoint second 4,096 windows had mean safe-claw retention `0.95406277` and one-sided Bonferroni-6 LCB `0.95273896`, priced as `R_SAFE_LB = 0.95273896` without pooling. Evidence: `panel_agg8192_out_FULL.txt`, `PREREG_PANEL8192_S6.md`, and `BUILD_BINDINGS.json`.
   - **Claw-weighted `E[s_w - 1]` (upper-bounded using all `s_w` claws completed up to `WMAX_CAP`, strictly `>= s_safe`):** ratio estimator `sum s_w(s_w - 1) / sum s_w = 890.7352` (s.e. `1.7601`), 6-way Bonferroni UCB (`99.833%`): `895.9506`. **Priced conservatively:** **`ESW1_UB = 896`**.
   - **`F8`-passing entries & distinct keys per evaluated `F9` claw (first 32 holdout windows, every 8th claw of `944` = `118` claws/window -> `3,776` real screened `F9` claws; SE and exact 6-way Bonferroni `t_{31, 1-0.01/6} = 3.180018` computed over the 32 window means):**
     - `F8`-entries/claw: mean **`4,427,108.32`** (window s.d. `44,895.01`, s.e. `7,936.39`, **6-way Bonferroni LCB = `4,401,870.46`**; matches theoretical `62,955,816 x 9/128 = 4,426,580.8` to `0.012%` = `0.066` s.e.). No arrival-rank drift: ranks `1..125` mean `4,430,840.4` vs ranks `126..944` mean `4,426,522.9`. **Superseded for pricing** by the extended EN panel below (`EN_LB = 4,414,590.97`).

   - **Extended EN panel (this derivative, Section 5.2b):** the exact number of `F8`-passing valid entries was counted for **16,384 claws** (completion indices `0, 118, ..., 826` of each of the 2,048 windows `8,600,001..8,602,048` of Section 5.2a; `a1 = recover_a1(cv, a0, u)`), over **all `62,955,816` entries** (dumped from this package's exact per-class DP; per-group counts equal `G48_W`). `W8` is evaluated exactly as `kw()[8]` (checked on 20,000 random inputs; a C counter checked against this package's own Python `kw`/`inF` count). Window-mean EN `4,424,756.50` (window s.d. `156,547.82`; the exact uniform-`W8` expectation is `4,426,580.81`), one-sided 6-way Bonferroni `t_{2047} = 2.938650` lower bound `4,414,590.9723`, **priced as `EN_LB = 4,414,590.97`** (rounded down at 2 decimals). Preregistered before the panel count (SHA-256 `35145d0ba0c88c56b68c756bb331640f39c377b98710e37d6fb6f0441fbdd573`); disclosed: one window (`8,600,001`) was counted before the preregistration as a timing/control run and is part of the panel; the sampling design (8 claws x 2,048 windows) differs from the 3,776-claw holdout (118 claws x 32 windows); participant-run, no nonce. Evidence: all 16,384 per-claw counts are attached as Appendix E.2 (block SHA-256 `6702bf4e95cd13ba1efc0660ec6879b6ba7e06b0d101c30f7820a01864c76c6a`) and the Appendix E.3 aggregator (SHA-256 `0255771f0feaf53ccf158ddd57a4dc7afc51885a4c7674a9ff8ae93ced0a494b`) recomputes the window means, the Bonferroni-6 LCB and `EN_LB` from them; the counter `en_count.c` (SHA-256 `ed4136151ecc6bd758e013ad424cbc8218859622baa0da84712ab810d7b62fa0`) and claw recovery `claws_en.py` (SHA-256 `adea0b840c6f8bcee4bef30d5db96773dedd043b6540f62fd892b5b7edf0ccdc`) are bound by that preregistration hash list.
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
`de93a4d643081cba7af6bca05ca75dc481d33ec4473b93f4124e2ee53ced721c`. **Metered-container transfer (ruling cbe18cc0).** The filing source adds `K4D_ST=6` metered operations (pack `a0||u`: shift and OR 2, one word store 3, index add 1) after each completed `k4q`, where the `k4D` append executes, and changes nothing else on the search path; at most 944 appends occur per window (each follows a `k4d` admission, capped at 944), so at every point of a window the new meter is at most the measured meter plus `D=944*6=5,664`, with the same control path. With cap `c'=c+D=489005664` every evaluation counted at `stamp<=c` stays reachable (`stamp'<=stamp+D<=c'`), so each window's retention is at least its measured value and its charged cost is at most its measured charged cost plus `D`: priced `R=0.99997827` is kept and the charged mean becomes `444066667+5664=444072527`. The distinct-claw set is removed from the search (the KAT harness counts distinct claws outside it); it never charged or steered anything, so no measured value changes. Records: the 4,096 held-out window records at the frozen cap are attached as Appendix E.1 (block SHA-256 `fcbcf5f7d79fbd5e7dc5a92e26fefea3f13ac439627bde01c052e41ed92e4dbd`); the Appendix E.3 aggregator recomputes from them the held-out mean cost, UCB, retention LCB, `R`, the charged mean `444072527`, `BW`, `B`, `N` and the claimed `90.671022`.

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
2. **Inherited `16,384`-`w` `equal-G` co-hit aggregate (accepted-base historical output; generator source not shipped; MEASURED):**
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
  - **Superseded for pricing:** the 28-seed class-01 Bonferroni-6 LCB `2^-74.71347` is replaced by the 61,440-seed union-of-carriers panel bound **`p_tail = 2^-74.368666`** (Section 5.3a). The separately reported 99.9% (`alpha = 0.001`) single-parameter class-01 LCB is `2^-74.74164`; it is not the priced simultaneous family.

### 5.3a Extended union-of-carriers tail panel (this derivative's only priced change)
The class-01 tail bound is measured on **61,440 independent seeds** in five preregistered stages (each stage's seed range, estimator, aggregator and pooling rule were hashed and posted before its first seed: PREREG sha256 d6a46a60eac857d73bcc803c607e362676cb0b3d5c71ae5ec4f8b44765ac3c75 (n=512, seeds 100001..100512), 73fab15e07e42801d6792b1d305b3e297f30187f37bd9231018650a1fe63bb91 (n=2,048, seeds 200001..202048), 6d807efc6e98b8fc08c5cd9de5a9ecae7b0f89363d257c13d96c8ec44d0dfb9e (n=7,680, seeds 300001..307680), 7b052492775d0f4dde9c9234a565f1d5323260d70a5982074ed8ae858a8cfb2a (n=20,480, seeds 400001..420480), a78feb6af1147e6a2ffc780b00976429c4a1248f0a5b9a17a76598dd9e9ecbaf (n=30,720, seeds 500001..530720)). The estimator is a statistically equivalent rebuild of the 5.3 panel on this package's own SMC engine (`_smc`, `_finals`, `_verify_smc_hit` with their asserts; per seed 4 chunks x 40 batches x 2,048 lanes = 327,680 trials, `(a2, a3)` drawn by the exact `G48_W` entry weights and the exact per-group DP sampler). **Union of disjoint carriers** (preregistration v3, SHA-256 `0cc23ed2fb9fb0d1f08bff0171a0dec1a713ad5fd8af2cd7f62183f31d6431e5`, estimator SHA-256 `b61569f73b53ae5683d4a8dfae4f517cea081c7068800db6ebe99ecad3a5bc2e`, hashed before any union seed): on every seed, with the same RNG streams, the same estimator is run on the accepted carrier (`acc`) and on four further carriers of the same message pair that differ only in their rows 18..23 XOR words: `a18un`/`a18nn` (A18 XOR `c0000000`, A18 bit 31 of message 1 equal to 1 / 0, the row-18 linear check not imposed), `e20v`/`e20bv` (E20 XOR `03030000` / `07010000`, the same modular difference as the accepted E20, row-18/19 value conditions not imposed, their XOR kept). Every hit of every arm is a verified 39-round compression equality and is asserted to carry its own arm's rows 18..23 XOR words (and A18 bit 31 for `a18un`/`a18nn`), so no message pair is counted in two arms; the per-seed tail estimate is the sum of the five arms' class-01 estimates. Seeds are the units; the bound is the same one-sided 6-way Bonferroni `t_{n-1, 1-0.01/6}` lower bound on the linear scale. **Production cost of the added carriers: 0 word operations.** The algorithm's success test is the full 39-round compression equality of the fixed pair (`compress(s.cv,Wm) == compress(s.cv,k4_second(Wm))`, charged `2*2812` per W17 hit), which accepts a collision through any internal carrier; the per-hit XOR-word comparison of the estimator (12 XOR + 12 compare, plus 1 bit test) exists only to keep the panel arms disjoint and is not part of the algorithm, so the filing source changes only its ledger constants. No row-18 or row-19 condition sits on the production path between a W17 hit (filing source l.596) and that equality test (l.597-598); every earlier filter (claw filter on W9, the k4q screen, the rows 10-11 check) acts at row 11 or before and on message words shared by all five carriers, so the shipped walk reaches collisions through every carrier at the same cost.
- Pooled 61,440 seeds (`100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720`; `20,132,659,200` trials per arm; `t_{61439} = 2.935314`): accepted carrier alone `2,766,626` verified 39-round collisions (`691,329` class 01), class-01 mean `2^-74.438146`, Bonferroni-6 LCB `2^-74.4438298` (bit-for-bit the record of the plain extended panel on all 61,440 seeds, 0 mismatches). Union of the five carriers: `10,869,389` verified 39-round collisions (`2,716,974` class 01; 0 disjointness violations), class-01 mean **`2^-74.363259`**, s.e. `0.0018` bit, Bonferroni-6 LCB **`2^-74.3686659`**, stated rounded down at 6 decimals as **`p_tail = 2^-74.368666`**.
- Carrier shares of the accepted class-01 mean: `a18un 0.022300`, `a18nn 0.004185`, `e20v 0.008963`, `e20bv 0.017830` (sum `0.053278`). Union LCB per stage: 512 seeds `2^-74.426122`; 2,048 `2^-74.385446`; 7,680 `2^-74.378740`; 20,480 `2^-74.374333`; 30,720 `2^-74.370195`. The earlier 30,720-seed accepted-carrier bound `2^-74.4469693` (seeds `100001..420480`, `1,382,869` collisions, `345,587` class 01, class-01 mean `2^-74.438943`) is superseded, not pooled twice. The class-01 mean is stable across stages and lies below the 28-seed panel mean `2^-74.32531` of 5.3 (the 28-seed panel was on the optimistic side; the gain is the narrower confidence margin and the added carriers).
- Disclosed limitations: participant-run (no cryptographic `holdout_nonce`; seed ranges fixed and hashed before running); a statistically equivalent rebuild, not a bit replay of 5.3's seeding; the 28-seed 5.3 values are superseded, not pooled; the Bonferroni-6 family is unchanged (this input re-measured as a union of disjoint carriers). Evidence: participant panel records for seeds `100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720` (one record per seed, all five arms), with the runner, aggregator and the six preregistrations (SHA-256 `d6a46a60...`, `73fab15e...`, `6d807efc...`, `7b052492...`, `a78feb6a...`, `0cc23ed2...`), available on request.
- **Mate verification:** `11,726` mates checked across the `1,246` hits -> `972` passed `F8`, **`through19 = 0`** (`337` deviated at row 18, `635` deviated at row 19).
- **Cross-claw empirical check:** Across the `1,246` colliding `cv` clusters (`64` virtual other-claw trials per hit -> `79,744` clustered trials/arm, real hit `cv` vs uniform random `cv`): `xa18 = 40,152` vs `xu18 = 40,046` (ratio `1.00265`), **`xa20 = 0`, `xu20 = 0`**. Because blocks of 64 trials share a single hit `cv`, we do **not** claim an i.i.d. `n = 79,744` Clopper-Pearson bound; rather, `EPS_KEY = 2^-7` is a declared heuristic ceiling (`H-cross-claw`) supported by exact empirical parity with the random-`cv` baseline (`~2^-18..2^-22` row-19 survival probability, leaving >8 bits of heuristic margin even after a 32-mate union bound).
- **`W[3]` uniformity (`1,246` hits):** per-bit `chi^2 (32 df) = 28.72` (expected `32.0`, 99.9% cutoff `62.49`).

---

### 5.4 S6uv 8,192-window panel: inlined priced aggregates (CONTROLLING)

| field | controlling S6uv value |
|---|---:|
| measured source SHA-256 | `6187ff50800f3017208aac945dcda8c340481e27de4bdc180dbf4b3374826923` |
| fresh seeds | `8,700,001..8,708,192` |
| selection / held-out | `4,096 / 4,096` |
| immutable selection digest | `c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3` |
| selected stamp/gate-full cap | `489000000` (filing cap `489005664`) |
| held-out mean r / LCB | `0.9999930171643273 / 0.9999782709059409` |
| priced R | `0.99997827` |
| held-out mean cost / UCB | `443455011.1437988 / 444066660.1166419` |
| charged cost | `444066667` + `5,664` metered `k4D` shift + `196` metered window allocations = `444072527` |
| BW | `12481261422505394119694` |
| N | `5542585699643384617185830180599` |
| `log2(N/2812)` | `90.6710211398118081815232680271741957031199707810695259494271549011303033345044118340471534920510501215946850378912048874`; upward `90.671022` |

The measured panel source ran with a deliberately high ceiling so the same
records could price the frozen cap grid. The filing source changes only the
declared production cap and exact ledger constants; executable attack logic,
the S6uv terminal stop, Tuple-124 construction, KAT dispatch and collision
output are unchanged. The measured and filing source digests are stated in
the submission note.


## 6. Success-Probability Proof (`>= 0.39`) and Exact Integer Ledger

### 6.1 Window collision lower bound

The inherited accepted proof supplies the exact Tuple-124 entry construction,
`EN_LB = 4,414,590.97`, the `2^-32` W17 hit premise, the Bonferroni class-01
tail `2^-74.368666`, and the same second-order divisor
`DIV = 302963319369/67108864000000`. S6uv changes only how many of the first
944 claws are reachable under the hard cap. The controlling held-out law gives
`R = 0.99997827`.

Thus

`mu_w = 944 * 0.99997827 * 4414590.97 * 2^-32 * 2^-74.368666`.

For independent windows,
`P(no collision in BW windows) <= exp(-BW*mu_w*(1-DIV))`. With
`lambda = (-ln(0.61-2^-40)+2^-40)/(1-DIV)` and
`BW=ceil(lambda/mu_w)`, the exact window count is `12481261422505394119694` and the declared random-coin
success probability is at least 0.39.  All mate, equal-G and cross-claw overlap
deductions remain those of the accepted proof; S6uv does not alter their
events or constants.

### 6.2 Exact charged ledger

The held-out one-sided UCB is `444066660.1166419`; we use the larger mean premise `m=444066667`, plus the metered `k4D` shift `D=5,664` (Section 5.1b) and `D2=196` metered per-window allocations (pair queue 161, register-file copy 32 beyond the base 32, cap flag 3; deterministic), `m'=444072527`. For independent capped costs `0<=X_i<=c'=489005664`, Hoeffding gives `P(sum X_i > n*m+c*sqrt(n*ln(1/delta)/2)) <= delta`, with `delta=2^-40`. The exact reserve is `203409324535084854756.774800577064499710799409746867978603923836041309975234574409710475726896581415613251829751682166425` and the integer hard budget is `B=5542585300242994362398539901495`. The global driver `k4_drive` (filing source) runs at most BW windows and gives each next window `min(c,B-spent)` operations; it stops on success, on budget exhaustion, or if that truncated window does not finish, hence window work costs at most B; the probability of this budget failure is at most delta. The driver's own control work per window is metered separately: window counter add and compare (2), remaining-budget subtract, compare with c and select (3), call and return (2), meter read (1), spent update (1), success test and branch (2), budget test and branch (2), loop branch (1) = 14 v5 word operations, charged as `32` per window. This work is deterministic and charged outside B as `BW*32 = 399400365520172611830208`, so B still bounds window work only and the budget-failure and success calculations are unchanged. The collision process is amplified to `0.39+delta`, so the union bound leaves success at least `0.39`. Setup is `1,100,000,000` and unchanged advice preprocessing is `2812*2^43`, hence `N=B+BW*32+1100000000+2812*2^43=5542585699643384617185830180599`.

Dividing by the exact 39-round compression denominator `2812` gives
`log2(N/2812)=90.6710211398118081815232680271741957031199707810695259494271549011303033345044118340471534920510501215946850378912048874`, rounded upward to **90.671022**. Peak memory remains
`K4_MEM=1,041,921 <= 2^20` bytes; preprocessing and nonuniform advice remain
`2^43` compressions and 220 bytes (`log2=7.78135971352466`).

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
   terminal stop.  At measured cap `489000000` (filing cap `489005664`), retention is
   `count(stamp <= cap)/944`; the disjoint 4,096-window held-out half gives
   mean `0.9999930171643273`, Bonferroni-6 LCB `0.9999782709059409`, and priced
   `R=0.99997827`.  Cost is uncapped `ops` only when `stamp[943] <= cap`, else the
   cap; its held-out UCB plus six is `444066667`, plus `5,664` + `196` = `444072527`. *Limitation:* the finite panel
   supports but does not prove extrapolation to all fresh windows.

2. **`H2-entries` (score-critical):** Conditioned on a `W[17] == W17PUB` hit of a valid `Tuple 124` entry in `F8 x F9 x F10 x F11` (class 01: `a0` even, `W[1]` odd), the full 39-round collision tail probability across rounds `18..38`, summed over the union of the listed disjoint carriers (Section 5.3a), is at least `p_tail = 2^-74.368666`, and the paired SMC estimator across independent seeds provides a calibrated empirical basis for this bound. *Evidence:* 28-seed contiguous paired ALL-48 SMC panel (`9,175,040` trials/arm, `1,246` verified 39-round collisions, pooled mean `2^-74.37763`, class-01 mean `2^-74.32531`, 6-way Bonferroni class-01 LCB `2^-74.71347`, 99.9% single-parameter class-01 LCB `2^-74.74164`, paired diff vs `PUB` `+0.01666` bits on bit-identical carriers; this derivative prices the Bonf-6 simultaneous class-01 LCB directly) plus organizer-executable `r39-mate-01..14`. *Limitations:* Participant SMC panel lacks cryptographic `holdout_nonce` pre-commitment and samples rounds `18..23` from the exact step-16/17 pinned state with random `W[8], W[9]` in `F8 x F9` and random recovered `cv` rather than real screened walk claws. Rounds `18..38` depend on `W[2..7]` (which enter `W[18..23]`), and `cv` enters `W[0..5]` nonlinearly; `k4_scr(cv) <= 5` removes `~7.5` bits from `192`-bit `cv[0..5]` while `(a0, a1, a2, a3)` randomize `W[2..7]`. Invariance of the tail under screening and claw selection, as well as SMC estimator calibration and non-selection, are therefore explicit heuristic premises of `H2-entries`.
3. **`H3-advice-construction` (score-critical):** With `(A[8..11], E[12..15], W[12..15])` fixed to `Tuple 124` (`T124_A, T124_E, T124_W`, fibre `FIB = 0x28b7f117`, `E11_BASE = 0x08226d10`, `K4_CUBE = 0xf74400ca`; `220 B` total nonuniform advice including the `160 B` ePrint 2026/1120 Table 23 SFS collision pair), every generated entry across all `48` `kappa` groups (`1,088` classes, `62,955,816` entries) satisfies `h4ok`, `W[9] = T124_C9 - a1`, single-`W[16]` claw factorization, and exact 16-step two-message reconvergence; and constructing/selecting the `220 B` advice costs at most `2^43` compressions (`preprocessing_log2 = 43`, charged directly in `N_TOTAL`: `93 x 2^36 + 93 x 14 x 2^24 = 2^42.545` compressions for the published 93-pair SFS campaign + `< 2^21` compressions for the offline `Tuple 124` `60 B` search, leaving `> 2^41.1` compressions of headroom). *Evidence:* `r39-transplant-claw` verifies the shipped SFS collision (`sfs_collision = 1`), the full `48`-group / `1,088`-class / `52`-block import construction (`K4_MEM = 1,041,921 B`), `48/48` group samples on `h4ok`, `W[9]`, `W[16]`, and exact 16-step two-message reconvergence, `48/48` planted `k4q` recoveries, and `255/255` seeded random checks; `r39-mate-01..14` directly executes live SMC SFS collision generation (`165` `T124` + `152` `PUB` verified 39-round SFS collisions at `< 2^17` compressions and `< 200 KiB` RAM); exhaustive DFA enumeration (`62,955,816` entries, `0` failures). *Limitations:* The 93-pair SFS campaign of ePrint 2026/1120 was run externally by the pair's authors rather than re-executed in the bounded container and is charged in full at its declared `2^42.545 <= 2^43` compression cost (`~2^-47.7` of total time `2^90.67`).
4. **`H5-w17-uniform` (score-critical):** Across screened F9 claws, the `W[17]` claw offset `(u, w2b)` makes each listed key hit `W[17] == W17PUB` with probability `2^-32`, independently of its `F8` membership, rounds `18..38` tail, and other claws' `W[17]` hits. *Evidence:* Algebraic decoupling of `W[17] = u + s0(a2 + w2b) - a2 - kappa` (Section 2.3), 48/48 planted-key recovery (`r39-transplant-claw`, `r39k4-window-small`), and 100-claw random survivor match (`46` observed vs `~45.5` expected). *Limitations:* `W[17]` hits are rare (`~2^-10` per claw), so independence from deep rounds `18..38` tails is heuristic rather than proved.
5. **`H7-mate-row19` (score-critical):** Conditioned on a colliding entry `(a2, a3)` of `Tuple 124`, its `W[3]` word is approximately uniform mod `2^32`, so the exhaustive `2^32` bad-set cardinality `max_{a3} sum_{b3!=a3} |B_{b3-a3}| = 3,113,266` bounds the within-key mate collision overlap by `eps_mate / 2 = 3,113,266 / 2^33`. *Evidence:* Exhaustive `2^32` enumeration over all `230` offsets (`0` zero-Delta hits), `W[3]` per-bit `chi^2(32) = 28.72` across `1,246` real hits, `0/972` `F8`-passing mates surviving row 19 in the 28-seed panel, and live mate tracing in `r39-mate-01..14`. *Limitations:* `W[3]` uniformity is tested on `1,246` SMC hits (`32` marginal bit tests), not proved cryptographically.
6. **`H-cross-claw` (score-critical):** Conditioned on a collision at one claw of a window, another claw's key hit on the same `cv` follows the rounds `18..19` trail (and hence collides) with probability at most `EPS_KEY = 2^-7`. *Evidence:* `0 / 79,744` `xa20` hits across `1,246` colliding `cv` clusters (`xa18/xu18 = 40,152 / 40,046`, random-`cv` `xu20 = 0 / 79,744`) in the 28-seed ALL-48 panel, plus organizer-executable `r39-mate-01..14` cross-claw checks across independently sampled groups. *Limitations:* Measured on clustered virtual other-claw trials (`_xd` pins `W[17]` by solving `w[1]` without parity restriction) on SMC-sampled `cv`s rather than real screened-window claw pairs; deeper rows `20..38` are covered by event inclusion.

### 7.1 Organizer experiments (`experiments/manifest.json` + `experiments/r39joint_k8_s6uv_stamp_gatefull.py`)
All 16 declared experiments use a single clean, plain-Python stdlib file `experiments/r39joint_k8_s6uv_stamp_gatefull.py` (`65502 B <= 64 KiB` after LF normalization, SHA-256 `6f6a5ef0f402750ec72b8e32dd30cf49a554a4cc70f1fa61ea2cf705ccf31947`, zero `zlib`/`base85` blobs), serving as bounded executable-consistency KATs on the organizer's fixed public seeds (not substituted for the full-scale statistical panels):
- `r39-transplant-claw` (256 trials): Verifies the 39-round SFS collision (`sfs_collision = 1`), all import invariants (`48` groups, `1,088` classes, `52` prefix blocks, `12,928` unique prefixes, bit-identical 12-group family prefix sets, `K4_MEM = 1,041,921 B`, `K4_PASS_WC = 48,364`), exact 16-step two-message reconvergence on all `48/48` group samples (`sample_valid = sample_w9_ok = sample_trail = 48`, `sample_w16_one = 1`), `48/48` planted `k4_w17a >= 1` hits through `k4q`, and `255/255` seeded random `(cv, a0, u)` transplant/claw checks.
- `r39k4-window-small` (trials 0..3): Fresh replay of the packaged `Attack` (`2^20` on trial 0, `2^19` on trials 1..3) with all 14 guard assertions active (`g8` interval 16, `g6 = 17,000`) generated exact KAT tuples `(claws, f9, k4_lanes, k4_surv, k4_ops, ops)` = `(43, 0, 0, 0, 0, 8,085,574)`, `(19, 1, 12,928, 2, 29,921, 5,817,556)`, `(15, 0, 0, 0, 0, 7,907,594)`, `(12, 0, 0, 0, 0, 4,449,483)`. Trial 0 also reports `off_inv_ok = 1`, `screen_ok = 1`, `planted_48 = 48`; trial 1 reports `stamp_claws = 1`, `stamp_kept = 1`, `stamp_ok = 1`. Every row reports `k4_setup = 1,084,336,556` and `k4_mem = 1,041,921`.
- `r39-mate-01..14` (14 organizer-seeded runs, `81,920` trials/arm/run = `1,146,880` trials/arm total): Runs a single shared SMC carrier (`NP = 100`, `1 x 40 x 2,048` trials/arm) comparing an exact DP-sampled group of `Tuple 124` (row 0, verifying every hit via full 39-round `compress`, tracing every reached `F8`-passing mate through row 19, and running 32 cross-claw virtual trials/hit from a fresh size-proportional group `gi2`) against the paired `PUB` control on the exact same SMC carrier (row 1). Across the 14 organizer seeds, reproducible KAT totals are **`165` verified full 39-round `Tuple 124` SFS collisions** vs **`152` `PUB` collisions** (identical `l2` on `14/14` runs), **`0 / 120` `F8`-passing mates past row 19** (`1,565` mates checked), and **`0 / 5,280` cross-claw `xa20` hits** (`xa18 = 2,655` vs `xu18 = 2,620`, `xu20 = 0`).

---

## 8. Attribution and Lineage

This construction builds on:
- The 39-round SHA-256 semi-free-start differential characteristic and published collision pair of ePrint 2026/1120 (Tables 21 and 23).
- Prior Yukon `hashsmash-pareto/sha256` 39-round submissions: `744875ec` (initial accepted 39-round baseline), `0b62ed88` and human-accepted `d3a46ae6` (folded bit-sliced walk, `k = 4` fibre shifting, `Mach` cost model, second-order Bonferroni collision bound, and `row19x` mate exclusion), and in-review improvements `9835235a`, `04f61e00`, `6bf0e9ea`, `0bb19cb2`, and `820db8f6` (944-claw dedupe gate, `cv` screening, per-window hard cap with `_stamp`, and `H-cross-claw`).

Our independent contributions are: (1) releasing `E[12..15]` via the `k = 8` transplant (`Tuple 124`, `FIB = 0x28b7f117`), expanding the exact valid entry set 5.01x to `62,955,816` entries across 48 `kappa` groups; (2) discovering and proving the exact 4-family 22/29-bit shared-prefix factorization (`52` total blocks, `29,952 B` prefix RAM, `22,090` avg ops/claw, `48,364` worst-case survivor-free pass, itemized `K4_MEM = 1,041,921 B` and 4-family chunked Phase-S peak `584,292 B`); (3) restoring unconditional deterministic guard bounds across all 14 guards (`g8` interval 16, `g6 = 17,000`) and proving the accepted S6t historical `D_stop = 0` cap completion (`M_48 = 107`, `W_SAFE = 425,000,000`), while this S6uv derivative controls at `WMAX_CAP = 489,005,664` and `W_SAFE = 486,005,664`; and (4) backing every ledger input with 6-way Bonferroni simultaneous 99% FWER bounds across Discovery/Holdout, exhaustive `2^32`, `16,384`-`w`, and 28-seed paired ALL-48 measurements, and (5, this derivative) re-measuring the class-01 tail as a union of five disjoint carriers on a preregistered 61,440-seed panel, `p_tail = 2^-74.368666` (Section 5.3a).


# S6uv stamp/gate-full source derivative

The accepted S6t construction, tail, memory, advice and experiment surface is
preserved. S6uv adds a charged post-evaluation terminal gate whose 944th
completion is output-lossless, then prices its exact reachability on a fresh
preregistered 8,192-window selection/hold-out panel. The exact numerator is
`5542585699643384617185830180599` and the filing coordinate is **90.671022**. No gate-1,258 or Micro5
saving is included.

## Appendix E. Panel records for `H-global-cost-transfer` and `H-EN-transfer`

Each block below is bound by the SHA-256 of the text between its fence lines (LF line ends, final LF included). The E.3 aggregator (stdlib Python) reads this file, checks both digests, and recomputes every controlling statistic of these two premises and the Section 6 ledger: `python3 -I -B agg.py proof.md`.

### E.1 S6uv held-out panel (`H-global-cost-transfer`, Section 5.1b)

Eight held-out windows per line, seeds `8,704,097..8,708,192` in order, one space-separated item `ops,delta[,k]` per window. `ops` is the uncapped window cost (`complete[943]`), `stamp[943] = ops + delta`, and `k = #{i : stamp[i] <= 489000000}` is given only when `stamp[943] > 489000000` (2 windows); otherwise all 944 nondecreasing stamps are within the cap, `k = 944`, and the charged cost is `ops`. Derived from the 8,192 raw ledger records (944 `mpre`/`stamp`/`complete` entries each; record digest list SHA-256 `934ee0eb92ab0c2daa206a0209764f0b3f8330cf4b43ff435202fdf925e00790`; measured source `6187ff50800f3017208aac945dcda8c340481e27de4bdc180dbf4b3374826923`; full aggregate `de93a4d643081cba7af6bca05ca75dc481d33ec4473b93f4124e2ee53ced721c`). The selection half is bound by the immutable selection digest `c9cc82a66407378ebdb83be7b370e664c640a29a321bf5e689292230fb4bf6c3` and is not an input to the priced held-out values. Block SHA-256 `fcbcf5f7d79fbd5e7dc5a92e26fefea3f13ac439627bde01c052e41ed92e4dbd`.

```text s6uv-holdout
454090688,36339 444077333,53237 429165900,46309 460284116,50478 440830027,33511 453697502,33844 441839286,34354 442076544,47233
470675974,46127 419815432,41118 436146215,54467 442138266,34099 435663247,34331 430405031,33782 461710932,52451 444454475,33285
439339041,47295 444712800,33355 438179838,33983 421316426,33246 488271912,39089 430917378,48018 442717574,52934 457093537,33573
451463483,33898 451897598,50987 428219356,54904 445463579,42995 446683014,48534 441164951,32945 429398995,50795 449802204,33488
451998744,34863 425712673,34153 457934705,33774 432279510,41800 457125551,33643 439042833,37798 450971301,54057 442275511,47313
453881889,34190 418020928,54178 451709174,50551 445866622,53776 451955268,45780 415774330,38682 459713056,43373 426354007,44796
450020820,49592 426830031,33028 449038726,51579 452774028,35301 463642750,33720 442998345,37964 427673076,42928 432444081,33256
450534514,33542 452974359,53776 426426681,33666 436041570,33666 458867386,32908 454859372,40155 428093858,33339 448112721,33602
451152934,52747 478307775,33753 448212818,54133 450822040,43989 440118717,34130 451522484,33084 456124916,34207 466913499,33867
427826621,33372 440351774,32960 460388259,33596 430915346,46205 420675999,33403 435369951,54833 458836568,33074 457540831,53121
443597365,42843 442280850,36091 437843074,43722 447699809,48025 437023565,33612 435821604,33424 422072313,33867 451185234,33447
419007598,49429 439327653,45835 452854755,47495 435347585,51410 432098918,33269 460783891,39341 429626912,32815 444210860,34068
436634881,33656 443184806,33024 445868461,48904 435088842,49060 437520153,33314 461827265,39765 474011529,46030 452923643,53175
456781317,33082 444598304,33465 470030129,39542 497456039,47358,928 452636917,34161 452457468,33463 431129381,33573 428723576,33310
453192179,33463 458489499,33200 453241611,33898 437794313,33604 448066744,32550 460358687,33403 436631150,33743 466736502,49742
436661718,34127 443199229,33246 445768272,54592 421533364,54102 437267791,48085 427004746,33805 428820738,50861 442612507,32701
439702053,47647 484480608,33200 426363468,33378 414526822,50357 433948579,33811 448076073,50068 434167428,32761 436975018,34609
451833082,52056 443909458,43490 448989166,33950 460873937,34045 458485495,34068 462538708,34060 464578911,33817 450180046,47391
456810545,53474 446365871,34795 434586829,36523 433293050,50380 430682349,33416 467682498,38782 450436311,38276 426773927,43877
458434235,47567 456174266,34393 431127007,38764 436344482,33664 440611728,33045 471447893,33550 446221264,33488 468353888,33774
434989529,49194 455222683,39760 454293444,50870 459254844,34326 465432666,33579 445838109,33890 439481171,50946 467168063,50241
442670936,38818 444874247,40352 442884091,45722 440360087,38807 425108068,44617 445199984,38175 453594500,44833 449420942,34184
438361796,34012 436717154,32519 421211136,32852 438100278,33217 461660412,50202 425904047,44163 440072256,52131 420574554,33604
451244329,54547 455614368,41423 463072579,34300 423483212,38708 433657299,41613 437324884,32999 462327347,51859 459893042,33834
446049707,47676 440043687,48461 463715460,39949 452906542,34012 471258958,34161 454332972,51825 426426876,46630 425127157,52287
449221147,41042 448370293,33958 459333812,33200 441806546,46356 452217333,33136 448185035,34252 438799118,32889 439584373,39172
450500823,34159 460510353,34898 446484050,48068 453531153,32254 486291318,33602 431493200,33720 451079022,47346 426739189,33890
423960610,49573 441844304,34068 411523326,34006 476864192,48822 448494122,33556 434627992,34800 427283284,33981 452541085,33842
408657306,50576 435258225,32908 436252955,33548 423799196,33689 435873027,33751 436635418,33200 445683335,54050 455326196,42572
475755310,34014 445582833,53237 451857493,43250 452932249,34136 431409742,34594 436467359,54467 440597150,33666 442802238,46565
465634965,38070 456702587,48815 421674041,52123 447485122,33950 453081698,34594 453617800,34277 448202949,34174 453603955,36527
449725011,33728 466071813,34221 436871966,33534 445308220,32993 430687884,34331 441889401,51378 445062622,53634 467696840,33720
424080261,33223 457821452,33695 455156910,33805 442610456,33287 422451216,43040 457082386,53362 439924202,33751 470882534,34355
445884384,32090 434065059,54204 450644230,33666 440831302,33687 433690737,50910 445409345,33929 416725902,54164 439682646,33349
428357334,33720 432100192,34037 454518783,45982 447002412,41659 449369307,33557 436007985,33929 467716703,49649 433536388,48003
452145694,45598 436816474,32991 432756265,33896 428158917,32233 438083859,33262 449496522,49756 447537937,32302 411920753,36292
436583117,51324 438233862,33983 420827433,54944 438343079,42901 422813802,57807 460989966,37417 415581592,34236 443839547,42288
422461677,48619 433671207,45244 457033502,34097 455505613,34153 444527230,45616 432596545,33480 435295642,38418 438360492,32813
455329288,49313 476749244,33076 402886104,52506 435555729,33457 432737734,50293 466872113,51013 457656573,53968 428438274,52141
433477805,40639 428159548,44518 425679396,33426 421996276,34857 426869142,33084 430984150,33726 438755124,51994 427332367,44343
448042672,33819 430105833,34014 428626632,52974 441846413,33751 437211997,48333 446754960,32904 448152032,34594 425547704,33604
447325767,34238 443317962,38031 426025419,34103 435728087,50785 437601550,33124 421507118,46008 442937802,33395 475450606,34300
435523527,33101 419670137,34455 418846866,34478 432461636,33279 445262710,53340 459891443,47817 454233219,34617 435225294,42174
458399593,45501 466167618,51213 424601601,49631 433107601,44699 459971788,34360 453915252,52996 471017377,41743 428392684,54802
458807236,33331 420161347,46395 449208897,33519 434577410,54454 430276296,46956 466778672,33076 429235108,33836 452744780,41087
455804840,46832 440763149,33279 433009009,51821 438859291,34130 441195618,34014 437606252,51053 463695124,49541 428825281,33925
442481281,34540 436539593,33826 481273999,33488 466005946,46404 453610330,33014 455196947,33308 445993026,53402 450296225,33540
459283135,34238 446986488,44590 443501327,47943 442918517,42464 443795118,50442 427933791,52769 429958538,34045 458075965,34192
449379250,42361 446778651,33221 461705673,42581 436995086,34238 454713672,33279 437259493,45161 418964110,34569 445082746,41755
443783372,34192 458066899,48552 430420279,33225 461702236,34006 448968085,45152 451622549,49738 454059124,33782 446165665,50776
440712571,43931 453676882,38915 463258899,52316 446476102,52934 468542411,49368 465409468,33712 435615735,53531 427623161,34037
446655630,52124 440783114,34362 422115188,45103 451730560,33573 443079093,49912 429760638,33275 433201638,50622 451469887,38556
430938858,33171 432788783,38682 428701579,37998 413089623,48907 458918186,36987 440105411,34509 430522315,52539 443589575,41698
436164097,49225 431220639,34153 448868197,44481 431832346,33078 439453187,34486 453666926,38474 449924943,38251 433751813,34020
446175399,35270 442634828,33453 434323946,50830 464490742,33285 450591110,48869 427470841,47794 437911526,34331 439153648,48272
428881146,34880 450226474,33664 440727429,33929 444161722,52794 431976162,38315 429198291,34064 450703817,33782 450193494,46743
456908344,33950 447528007,49003 441015814,49548 456101947,48454 469232509,44694 417247136,45477 458746640,35953 430163809,42562
449857949,41269 448416737,33364 456452772,33488 445455905,53995 432307681,37522 469315989,46908 422297820,34308 456014021,33728
463688620,32541 438490238,32937 458291207,33053 447739961,48619 447265930,50420 453189225,49056 452309762,32877 437100713,33579
444352411,42464 453782811,37289 425740859,33956 422757927,33289 451749700,33225 466698293,32921 439080614,37902 427007912,46976
442321358,34942 424139565,34277 454722063,41790 460296854,32363 424646568,50379 444964810,40334 438323125,54935 422371975,43831
455563215,33859 445593620,33509 438399781,43155 452537019,52943 435172099,52693 431195036,33138 451598480,33285 441567833,33695
446489665,33813 414732853,54320 447605559,43606 439546228,51958 459642300,33161 450628801,33689 439186690,33432 434112273,33341
469796954,33395 461023192,34014 432559259,51726 438624279,44845 457502801,33565 440831130,40446 462954070,40142 422955683,34331
433882586,33836 441300714,39313 475739432,46279 448086003,42781 446499729,34035 446818621,42905 441000878,33666 449365524,43771
461149574,36195 459285805,33401 455325344,40355 444557605,43734 429936580,33372 448305648,43833 437858022,33542 437054707,34578
426930293,34300 438031968,33774 456884255,46351 484516446,33171 454223162,34215 415795011,50572 440191813,42473 433976562,33279
440773409,34414 446106474,32759 450069221,33610 430473870,49680 461611189,51561 436157304,33200 445732837,39067 422705309,35658
438018598,51378 441374473,34099 447976123,46027 443960900,33486 445644655,43575 463161373,33308 426336786,33774 426913005,45235
454751132,49915 459726712,47683 426594872,33565 426921865,38795 440240851,33403 417705032,53246 440012264,46235 450757831,33782
442098373,33339 449977008,50009 438243335,38926 415515045,33233 452722517,33401 439396028,33695 443925634,32827 431151667,49702
443041312,33871 435227463,33782 452421986,33285 439215939,33200 433766385,33016 453548724,33836 413270743,34016 426130028,34010
446155864,41637 440656762,35956 458444774,34509 430461138,33950 434495856,33403 439527348,33463 452752828,33633 450209215,42145
456696965,33078 439658118,33774 449759747,33449 414965567,37339 438315239,33053 432208556,37383 458008006,32846 459352277,35561
451464580,48481 469474260,33469 456863654,34184 428929298,33138 431404137,33596 417260260,48457 447638506,34091 446769493,39924
449913071,33643 470071210,50585 432882890,33633 443807402,33782 458461444,33341 474594083,32763 449991614,54547 451939719,34563
429799442,47295 422109286,38943 449065932,45356 443512784,33169 444464093,53505 452066799,43137 428157768,37320 450014011,32900
441163021,43462 458961751,36042 423668610,33519 451975867,42217 456704268,47459 429973718,32844 453151766,32935 439459594,50581
425945515,43601 440856255,54133 459857736,44080 432059828,33983 449262470,44869 437148768,51550 448080445,41829 440752445,34169
436643519,32583 445558569,33774 418625379,37891 415489863,54507 427552745,32469 463399050,33948 441886189,47857 434293463,55311
450914887,32993 459404144,32728 439842632,53643 476136231,47353 439614968,52849 445147741,39143 443915581,33610 431092640,43352
470152315,54445 460337218,33488 455857970,50393 460608337,33867 450046972,46669 451640293,33865 462911136,44189 446279805,33867
446584116,33898 441763595,33865 431216123,51409 456570557,34215 442532509,51548 456081292,34066 462475048,33958 438740225,51530
459192151,51499 450907396,53268 439854497,50638 422084571,33192 448128470,46707 442018955,42764 427104232,45745 430903240,36313
438769547,41501 439659288,33434 442385219,33488 456749813,42281 458643355,47839 439794728,44232 428044950,43030 434645905,32881
445052427,32931 455983697,37669 431605118,33194 473181399,33635 444568849,33633 444261342,52845 423422363,33666 451246396,32160
462239380,40083 434066907,34037 448625846,36405 463323136,36199 446248988,33728 445629905,32968 433157862,35946 458197429,33581
450402245,45194 449062903,34099 465541579,33633 433464027,33608 455972531,46622 443987594,32968 413917718,33403 440019841,40420
436809948,38983 450015035,33840 434882867,45267 452004828,33370 458589636,33310 440163536,37150 430295558,52622 452309904,32467
444042338,40412 460642434,34128 431635001,32867 423375534,50540 466901658,33981 458510589,34269 424210801,34006 445437874,33461
422158277,49586 450626866,33055 426203829,34213 426346905,33867 445905786,33370 441302584,37841 439846168,33672 430267462,54592
442930829,40702 413357388,33287 440134754,45574 422125591,39553 435851771,47805 433000501,32968 450600846,33811 451515824,37331
450277310,34153 436933615,33635 435418328,33293 468210757,54873 439104748,34269 442341720,34035 462899953,33720 432042459,49546
429546005,34339 465342853,49965 443582694,33565 437490045,33602 445314669,39734 447819415,33635 442345143,33047 446209998,33229
443781560,53612 453004612,32202 437393223,33658 442126844,39400 441441553,33751 455797224,33782 457207471,41702 425036693,38658
443214790,33581 434562833,32861 426289769,33333 424195001,34679 459823907,36635 437501565,46900 448513868,51209 416255871,34076
439254498,39362 443366986,32900 437079753,33844 459228147,33811 430055038,40781 448443411,35120 442944348,33836 461978504,46119
425003022,47736 438887214,34996 437318590,34965 444521252,43124 474924434,41119 423014159,33896 456146484,46288 442004730,33904
461463383,45812 451460603,33573 459581706,33795 458138466,33368 405091315,52814 443882370,53456 477905956,50771 449814265,50589
451060311,34068 422652807,46427 451582898,50692 432293254,53246 462412746,33362 453704097,53456 449478430,33780 430958879,33635
445697823,40192 439724986,32960 437657273,33813 476487482,54882 442556480,49078 418803091,33780 440506804,39317 426564411,44912
430582910,54944 442282365,33751 443694223,33695 441133471,34269 449218928,50495 461471177,38165 446193579,33287 452052067,52078
455735840,37472 441664998,34594 439741273,38878 448303444,33229 451409301,45696 435129649,33047 416830548,33780 436381612,34362
442692165,34045 450885265,50870 432453232,34393 438016036,52279 448505811,44777 440127390,33169 436589366,46925 463778769,45049
428440270,33231 432310762,50215 438735396,37732 444719839,33285 439057720,33813 455094988,35043 453149022,32589 455364018,33225
434399268,44305 422528325,34323 449098758,37641 456411156,33370 447616874,33488 441567283,46877 433209083,34592 444828942,34246
455919435,36161 464582924,44732 429934404,33465 447588835,40509 448494935,39348 440799972,33117 424418962,46756 440456252,51672
449674634,33579 449173388,54944 431917839,41436 420609997,33956 435857008,34478 449305487,33898 453706936,33859 470924016,41769
425665067,49390 453350085,38903 428863494,49577 418673893,52537 429958601,38761 433680152,34020 425606268,43623 433745035,40352
441700022,33604 450599125,49622 435732902,32875 448307859,34455 417195332,52327 433496262,36737 433819465,33217 424551493,33983
431412887,33426 441861056,33434 440831804,53861 439084684,33571 423720448,50339 443717358,59657 455995180,52577 438416826,33200
445132311,39968 436058340,34037 434207138,33550 428485810,33921 457798563,38963 433978082,34658 448653151,32900 438922814,34122
457817177,33399 446499275,52052 445044416,32970 440673692,33635 457291140,50576 454046622,33434 426254854,51396 470981715,45791
456303229,38254 432263139,34876 430693721,33082 465896951,54507 438124190,50416 453534979,46560 432355253,33090 441162904,46529
445890137,33194 445506694,33960 457718539,34045 444449504,48485 414400284,39762 437596217,33169 464119880,34337 444260364,33867
459874454,49243 444956993,34540 436053143,45513 459504326,33496 430493276,52716 427262895,33322 445154289,33225 436808241,33588
482734042,32869 441358187,41799 424109564,34447 413026433,43093 449222031,33409 478078415,33875 446164969,39629 426514965,51213
451361525,34099 444804266,47763 459359315,37488 439599866,33843 446891334,32792 435649059,51262 445272441,33836 442528767,39679
446912186,33666 431660490,33262 450820388,32699 454878230,33604 457723867,33223 453421031,32697 418940914,33983 450056966,33115
453512318,33757 441097959,44001 432423543,48182 426451982,34246 436022088,33316 422543178,33401 466138195,33486 447695134,33310
453744136,50821 435452557,38642 462873631,33697 450548794,32815 448836306,33587 429004202,32991 447273505,33929 438177992,33347
454951234,33169 444921336,48349 436460866,33780 449029189,33318 446698200,54516 426833789,33666 450195747,36047 439880007,35919
459785750,48251 436932307,34848 452966020,34006 436907696,50435 472095734,41461 451597298,42647 430645635,33534 438330647,33517
437617610,32999 440453272,49742 427452668,34215 464695645,33569 448218123,32753 441049213,40267 431709382,48833 464408487,32906
443549852,33542 458179353,52876 450926962,33055 423810513,34184 436377537,51855 438528046,52698 456195611,53023 442324968,33805
440886776,33836 433470055,45183 441481079,33515 448684183,33515 437779260,34764 449732410,38396 457883042,33086 442658048,33664
435380647,35419 429645957,34594 436029147,32937 441815084,33689 458852342,45789 412730303,34853 425521611,33511 451276629,46010
469395714,33457 450037602,35901 446209862,42016 460150798,52724 451581572,33658 465140667,34068 448567481,34329 434900035,34130
431018097,51329 471807068,47685 439390488,40123 439681197,34153 445631836,33055 459978119,54802 463711554,38761 431788827,35959
438194309,48373 442447984,34352 438759195,32291 460123974,33465 454791725,51935 440544829,33573 457498422,33604 444601972,33416
431740567,49256 460181480,33811 461857740,34532 428797924,45905 425779157,34097 446379655,33718 447414309,46295 457613345,33401
445474201,33455 461558921,33463 420081045,33426 425970611,34099 456755853,35066 434785349,37147 435649396,33370 441039405,54271
416996703,33517 437768965,33720 401045273,48753 433091248,45282 448525846,33755 433212243,33192 449918799,33782 458856774,33612
429183756,45224 456738213,46645 462579221,54663 453756329,33797 448804900,33867 412478680,41810 442342562,33146 441350214,33952
445699022,34416 444640727,52707 439548163,32821 441883245,32736 444241463,40817 437532535,38661 450459183,33612 450254752,34393
432745330,54195 426819397,38492 445476222,42587 429312695,39742 455463397,46007 443844832,42476 452902157,33573 459136749,33550
449582187,37407 432190265,45575 431625505,32929 442756418,33202 444605341,50184 457193051,38466 435604942,33200 425409707,53959
451486846,35499 446676755,33507 454407083,32991 423492217,39973 448310582,34130 452390557,34068 437441544,54842 448177068,46021
443047195,43217 445898380,33927 442217803,49493 422288075,33016 430767587,34826 442175132,35480 454885844,33047 435205755,47632
451200322,34091 434408946,52934 431921966,54088 462912517,34453 453698245,33950 415812468,33401 462418254,33316 415313911,42982
439686970,42477 439933430,32757 435464693,33749 454673213,51445 460302887,53510 429227966,49265 439635953,33047 457443086,33285
461796449,39344 435405232,49578 442972757,33627 436584078,37454 431231937,33772 448836623,40133 448746708,33774 441596168,32699
469344561,33633 453393592,52069 428483721,33664 427194805,52185 459222162,53009 456223538,49711 449426013,54269 444965578,38923
447374219,52078 440935518,34153 449399484,33223 450104957,46230 446924721,46676 430952934,33581 437968475,50068 442992257,48227
445564020,34246 444383980,33780 432353743,33921 436065375,33399 433497239,32900 433931889,32991 445288876,37499 446206761,40759
453981960,54490 450251667,33521 430617667,34540 441653866,54864 447130190,33322 464653866,33192 416867026,53518 436780160,42261
450934462,33726 458826260,38511 433161441,33635 439739543,44283 450645217,42431 457411686,33952 460741266,33890 441051099,34215
469760993,44959 455106383,51659 414402344,53322 454995541,43898 446578919,33751 441788521,33169 417618081,38318 429087828,33983
456575286,33138 433820953,33405 424608132,37922 455257906,48523 421442020,33184 427603510,40395 420412271,35653 439690747,53807
428771390,51580 438152810,52506 473448852,33695 444474218,51548 433194891,52546 438018889,46596 429412977,49125 445860185,32931
460119781,41301 424399965,46482 461632816,52653 472065480,33664 457977896,51989 439620930,33200 437610944,52622 436395153,47773
443275170,33573 450162861,33434 441437655,42212 433075542,45279 433217255,43235 453313441,33511 431531499,33233 431168349,39963
458152850,43833 430978148,35368 449952555,38945 459361692,47019 437140980,33548 445646236,34801 444931130,53946 454292609,45602
447762373,34300 441395723,32900 447060159,33445 449283930,40907 443453905,33913 433673395,33548 456191853,35553 454722865,47995
433835719,43429 444493459,33113 445890732,35197 444055271,34014 437554588,34331 457621105,33658 444876310,43895 445243986,43287
452554511,41478 444881531,33556 458693099,44594 442676681,37018 444767446,39558 456587531,43092 443501169,49733 439093500,51548
461093388,42018 466757141,47641 443938101,53986 436732024,34532 430645526,33279 436422538,39023 443007245,41199 433527742,34966
436634983,42224 442222043,33836 438377542,33070 446199559,34331 456517596,33867 462103663,42709 457025510,47451 460240429,33774
463714501,33720 425018921,43361 458513705,34192 421005484,34192 443542704,34215 443802104,33542 423358759,33987 454417657,33550
420564639,53232 446732082,39554 446783988,33658 450196084,53509 444659145,53232 455546515,50099 441166769,33494 445988480,47959
435869736,33279 436009191,33728 437769888,33983 451359066,43202 457846261,34159 455443808,45192 446125254,40681 440071516,35500
430230686,49002 426261601,51360 461032841,53540 437463948,54521 456969583,34161 451487472,52426 436060633,52381 443303628,33834
445306275,33194 456372333,38287 429668666,39449 435089057,33401 427140534,53706 446068206,54561 450522479,42219 454179581,41604
439442956,40643 444098899,33681 458760312,41299 432393158,45304 449636593,44305 442463971,33664 465606213,52355 439116841,54623
460982434,33635 425196484,53674 425726297,32581 447579492,47390 456984842,33024 435827075,38119 440265935,33333 449262100,37344
455586572,54873 476002202,54164 431400243,53339 448771758,49301 453587012,41934 436072939,52613 427118985,44637 430764567,34230
435151726,33418 429224732,52069 451879457,33641 447263221,53634 459800649,33958 440981185,33865 441812335,35565 431588111,33863
450025761,39567 437165766,33117 426685890,38207 448638675,34161 421517891,49405 454889099,48361 446430479,33279 434400776,35041
432483952,33836 444123449,50732 435926890,41680 425452254,49711 439688338,33604 449711299,35266 442406048,50317 442045554,33890
441133159,50036 467465863,44406 431669321,51619 446056828,48647 441925396,41729 442655663,34509 433231569,33426 447307444,39233
454957020,54209 446463488,52724 435545174,34130 444828063,33890 435174715,47460 433613781,33929 431672328,51633 458126685,52684
441894799,34337 467368140,34099 408601714,44434 448741873,54521 461391683,33171 431161762,48561 441393258,33169 439104042,48045
439075059,39797 464323474,33867 441525544,33929 441330679,32875 450030904,53408 447666322,53090 457001114,34078 437526191,33780
424348348,33347 468690797,33163 436288859,34045 462112896,54142 436481559,40637 424621017,33161 420804448,42683 419849402,52328
423963440,33890 465204336,51641 420047169,35277 439456074,33844 455143761,35431 431486228,41386 455194020,50063 432608000,43614
436723994,33223 450309187,33898 427889871,53121 452140625,54944 472025816,34176 451080226,34269 456916476,45378 442227600,47299
456742122,33571 437424831,33991 423240461,33548 447617291,33658 450413605,33579 443729819,34153 452070474,33840 451072651,33836
475275689,32960 434988605,50019 454269749,33550 429391271,34277 452830515,51324 428949917,34385 443376161,33316 441366504,39368
423121649,47216 430148651,39798 439778033,46864 453232573,34153 440982852,33316 422862437,33548 441172629,32649 461379311,33548
429533104,33517 437806484,45492 424074494,50705 454163929,34414 436678004,33681 441059284,48189 431123742,32875 448617337,33619
437672250,53348 448134775,50331 434695382,32612 443251799,33285 445145018,38407 462620246,32929 451592524,33341 462690080,34221
452091102,38382 446913007,33457 444047043,32985 455815399,33146 421888955,33517 438437582,33983 435544756,33076 444793934,33341
421991358,33461 430408845,33859 458387186,33395 471958054,33952 438288843,47500 445907786,40627 440551533,36831 455795400,54414
443587429,33252 470681039,48115 426842079,54833 443265340,41778 446784826,46815 448308429,41517 439550066,32999 451118203,32890
462597785,34470 435887753,33084 444193898,32552 449250288,32409 454440241,46093 451372931,34269 436667121,32666 413808932,33751
420000389,32836 464089818,34020 451883649,33140 437075112,47696 430494546,33929 460706454,38678 460275084,34153 430813847,37191
439369459,50870 423537791,53657 454063426,53308 439978959,33256 453833684,54913 433600436,33086 449890136,33372 457250955,33697
467445828,52305 432976237,34130 452040296,39254 446765736,33565 447666562,37132 455666963,35733 426367092,34215 463363999,33047
448694742,33403 455223099,48475 438470362,52141 458936477,33751 439610584,39630 432767171,48231 444967811,33186 442564515,33991
440507782,43278 446654157,33202 464040765,45268 438183613,42138 436795901,34563 472156283,34973 424047388,33668 478347377,33743
448005263,50364 432477555,33925 441993400,33981 461137601,49177 426565182,33904 431649991,32989 443041078,33797 450498675,33836
440386134,34223 439316504,34331 446590625,42424 447640835,33805 433728150,33285 429607147,48869 431352880,54904 456231853,33658
430437697,34184 455298437,40724 441905821,41052 446783833,33751 425921476,32960 476115836,33619 424096135,50790 447005195,33600
460153422,34416 453040083,33836 449564605,38303 444323158,33890 439254148,33455 457275617,33542 436035782,33836 442121809,50683
457254080,33643 446541464,40505 437991043,43509 455126773,33635 451756111,36372 467020089,53286 460937709,33341 439360712,50848
434904945,48529 455181539,52179 436738061,47309 420904805,49858 435797539,54663 477038986,42128 449687256,33517 443809986,36006
430200421,33720 440461494,34037 436970293,48222 445086355,33132 454719516,33689 449965273,52637 428397091,35106 426214430,48160
485026081,50518 432273669,42992 444311172,33227 434845479,33525 463041976,42206 445634320,34159 456114658,54454 460682506,48846
455526149,35635 441061459,49109 449511609,49404 458666670,38553 438971853,34043 442068756,35564 449731450,33424 456933577,39477
443374286,33111 442696918,33146 429672315,33109 433694001,34037 446657217,32993 446188267,34020 430257930,46978 433473868,33689
452454962,32844 434379895,50723 399650983,33542 434715089,33724 455500813,33293 468533249,33287 450599395,33169 414346816,33653
442689100,33635 463074867,41710 438462310,34329 425470855,34130 448393719,33163 439066633,32952 436274071,48628 436715162,43459
422682866,33364 456177841,34393 451375798,33834 437795767,33573 438237069,37989 420152083,33921 449331318,32991 459379870,33695
401244608,46462 441544770,51641 438960048,33834 465849471,33556 462458027,47863 461387921,33579 444049216,40663 452842753,33550
423051162,45134 421823892,48437 420987390,33749 457132871,33020 426766153,48196 431097601,33198 457275941,46506 448772776,40971
430747502,33834 472643088,33772 438148172,48855 431166475,32699 462400362,47669 449845124,35805 442388532,49524 449955051,41613
461093089,33695 457797299,50061 449183476,49787 470369632,34130 466124067,33285 436185870,49703 431358427,33370 453269087,42541
437946583,47279 415914734,32531 453769812,54031 425868930,33573 470246794,53552 452701394,53509 465300473,47558 460372170,50725
451151593,33873 450507131,44995 456976063,41308 441223423,33072 478059903,48503 438062440,33602 450041451,46566 437977091,48170
439696127,33469 434843044,47181 444871249,45848 456047145,33488 423082531,32651 461078948,43155 461956010,34396 447783750,44051
450217106,32838 440495668,32985 457456815,33509 436361173,33712 459782650,33457 456248726,48850 412616589,37346 435027796,33596
440660623,33480 449189191,33225 444991869,34246 483163050,34215 459497891,54782 428992000,38463 446204634,32705 459877086,39219
450302429,38761 453367429,54583 456813750,33726 447564851,33813 464342098,43496 458435984,32614 433179318,33952 441281058,50968
449226334,34037 429430221,33689 444077483,40603 444874230,47165 420173580,34538 452036039,33898 441816234,46164 445019804,54592
426318567,43231 437569619,36677 454260446,34246 444051792,33548 440859105,33115 423517825,50777 440703931,32966 436040018,33519
461017840,49537 448837037,35341 448754523,33132 445272240,54026 424321894,33488 447351883,33132 444180826,33016 475940510,54895
429410378,38157 453317174,33604 447828117,54895 435790996,53727 421543415,34159 443557007,33666 458874710,54904 442838048,33635
448732138,33666 429843432,43396 448984962,42080 457978554,32759 449738097,33743 434578782,37311 434733755,33639 447459432,33602
434109099,34037 430780021,42917 448997634,33509 435066958,34020 448985935,54771 448604348,33573 458085751,58527 464279907,33509
441937399,47943 436316950,33662 449578106,40977 453780191,34968 455923752,34434 445365288,33368 443081180,32968 443932445,33380
428746374,53705 438761289,34538 427906872,32672 427651661,48931 458554175,33720 451541130,33225 442359411,43159 441684622,50203
433325621,35423 436369574,33904 451110830,34331 447687741,54102 457660727,44752 445943212,49517 432280154,33749 458684403,47763
460793267,33109 456525811,53424 429624379,33569 456554666,49849 423985999,32703 444617782,33192 442369022,34370 433280234,33859
442948503,34300 448887526,33463 449247259,48232 457579524,33084 445693461,34393 435422362,45078 439207288,48766 456460141,34719
462268640,53090 437653388,46637 430902288,44585 434925746,44822 448318593,45363 440591284,52608 441634024,33888 442027503,33138
438417466,33797 458169506,33749 435899316,33519 444507703,33287 433995374,50211 442522619,34099 444642609,33070 486665488,53246
464021870,33405 444167693,50250 443720798,34385 465891855,33525 432219192,33107 439157457,33989 437708683,54155 440424649,33921
445749501,41904 457569787,33368 440732218,43784 454246742,33517 447203274,52225 430525862,33438 431907838,33362 459716399,33873
436290633,49283 445666050,43057 467032570,34306 460814149,33264 461786946,33751 433612294,33349 454010672,33904 439978059,39714
433784252,44546 435759639,49798 431375277,33581 445888087,44002 447423338,38715 456660794,34973 443392416,50659 440343041,33372
410261399,49093 441290790,42763 450273393,44795 455887423,32481 453185915,32005 453935295,33140 464784533,46747 462009464,33612
445979818,54895 460631067,38404 446687204,34770 419125806,33061 424748567,33084 476733439,33751 449016419,52047 471791143,53407
446639285,48872 433101211,32850 436983224,34857 423095464,33573 439413448,33859 453193422,33107 447098770,49813 453566851,34014
436504381,33944 429580414,33372 438113820,47358 448234096,32906 416140570,33604 439289627,34679 446030871,33047 434461144,34509
425533251,34045 454849922,33434 451267956,34128 438713589,44172 448862702,32761 424766668,33109 432251467,33254 432231802,49092
458529486,51454 443512124,33411 441947754,44917 436099572,34215 440122750,32968 444613810,34594 446920326,34099 438432800,47683
436874297,33231 450578645,45253 435469946,34215 440237338,33921 457134876,33246 467332441,33140 443129764,49140 441108398,33890
460549740,38871 476138949,33022 443217511,49787 448010578,33633 441039069,33494 447736597,32999 445337918,39517 439268949,33718
458019700,45067 455305567,52519 427787893,49515 453389782,33248 429446226,34246 441961854,34091 443313477,33144 442718196,33511
440473826,33364 447707520,46685 432428612,35712 454285749,40897 441269284,33813 436563312,32717 456071490,48031 439582713,35328
437641734,40370 442007882,43369 455737274,34246 423228952,53348 433478246,33550 426360364,40559 442983671,50068 427617252,48343
448947524,50389 434300678,34300 445883422,34074 434190134,44822 440295954,32587 443027012,35271 454156285,33254 449807630,43382
449300479,42440 438768848,33896 438264297,51525 467111764,32873 435938496,47250 440225991,32844 437114266,33836 437857743,33225
423417588,46052 451565748,33803 467474999,33455 450159794,54436 450632290,38537 446516141,33780 455582364,33778 459569045,33192
446672526,33780 436072574,33983 445332849,34091 427845331,33047 444930503,33550 432153710,52894 476113396,48579 422157704,34130
452976647,45560 440529255,53812 468227465,45103 454735003,39602 450930466,34339 446948961,33517 444691609,43269 451081042,47371
440676675,34609 436816463,33780 457968025,33370 433593805,44357 458531421,33302 451316198,34045 440858222,46744 480968490,49974
445455748,34097 458391277,33409 417439166,33983 434291014,33813 439956218,51371 441904205,51378 450973530,41711 443058203,38238
431077306,33084 433164257,40837 452810018,41503 468851354,33364 437836669,33867 441196944,33169 446679717,47344 442733991,45072
461898511,46473 435269951,33519 468914743,35199 457980630,33248 447469553,34066 450491802,32827 440200863,47903 449096604,51120
460625471,40010 446643810,35815 436832085,33370 446302873,45318 444395421,33339 468288391,33780 425265811,51066 429639073,33838
447477611,48436 457443463,38408 438295719,33658 451600811,33542 455458356,51530 411068312,49390 451841209,43101 453756512,33511
447909936,48451 439899842,33610 443748819,33312 449965520,52364 450485061,33577 475484622,33836 461926386,44520 432498263,36666
454153924,47282 429000370,47524 462976384,49243 398792715,33517 436362500,33548 440243491,33308 457083782,48771 442131128,33393
424505146,39152 451454387,40506 429295594,34051 439739316,33747 440987397,34269 439555402,34867 440395717,33602 432351754,34037
442190864,53812 442381265,41456 429009052,51307 438438663,34478 453464538,51650 458168140,33875 404444083,33217 450581611,36328
445083764,52475 438746561,50402 449504045,54071 446851244,34300 429962206,53799 431095749,33161 427969170,53291 425534913,34532
434529885,38625 467837747,54895 434215265,33803 428645413,32461 425400459,33927 440984780,32815 463131365,52903 431410782,47335
457740396,50638 431511394,51629 441164510,34130 405907486,32939 435557244,37360 431701522,47662 466845625,39279 464762235,33867
471472555,34337 442733843,33308 438082751,32689 427444572,54935 438220084,33604 440956712,34625 438380113,37703 435670874,47095
431648349,34014 440535625,33573 456459587,51321 435151995,38593 423571108,50487 441949557,42910 440886854,33635 456105916,46981
459368197,53705 429897764,40520 439866524,41551 430098224,50807 451600634,33103 438376170,34446 420537632,45725 440039426,34020
458343453,41956 442658379,33401 430857075,33921 447892840,32856 434212756,32875 427575961,46413 441177495,33751 430219897,45143
484305799,33774 447636213,51808 450579606,33805 432828492,33780 452596829,33314 434309662,48867 450896672,33981 431746095,51788
412586001,34008 456289445,33712 453505099,33944 440945455,40824 459874097,33921 452744910,52551 437238844,33865 444830154,45174
449253888,34744 435256692,33805 438394280,33463 421681868,33146 426988561,33842 438119170,33991 436808041,49002 427241748,51160
450952548,34416 458940476,33519 455820211,32577 447324037,33076 457284387,33107 440133148,33285 428220415,41608 421202771,33496
437919991,50077 431874759,46313 459119870,41385 452274207,33743 449232688,33983 451595916,33720 456966686,53383 448134882,45295
429927798,34408 434824969,32861 458223886,34679 452105094,34337 447770698,34043 433232625,50612 451233150,33215 438835996,34221
438744652,33927 445057079,33579 465388354,32279 453216230,50230 461736940,33689 448380809,36747 416728674,33797 464829971,33175
441639910,38205 458149296,33751 444362323,34130 438850231,33370 469236454,46988 433899053,33480 452169829,51254 420167666,33136
462427808,49463 426797540,55428 419801811,33204 461125534,33834 437748286,33664 441764417,33517 428126391,34020 426347903,33107
451863644,46917 466270190,33896 449533288,35532 436927143,43222 438244734,42121 453665017,33548 433147975,41233 440272676,33378
430943593,48985 453601808,33865 462927496,40914 427674071,54913 443163512,49992 435562132,34072 440040045,33952 455399108,33610
435558034,32438 439003422,54062 445120503,33569 433863550,33664 417809476,33432 434851251,52114 450316843,54570 451576460,43102
464823756,49047 446403923,33627 451264962,46123 417219339,33712 445888828,45670 443192107,33293 451921766,43320 439771459,33403
425118009,40315 418686149,33165 444729309,33921 455653022,33805 449124891,33658 438778124,33438 455835573,41581 429723710,33689
451661578,33130 437834139,34918 442521281,52141 425007269,48877 436588516,40365 445226214,33138 439615170,40326 446920310,34215
437326448,54121 442191908,44647 444876672,41426 456804481,33140 420855539,33534 431254241,33579 433338028,53968 450920038,44865
457691612,32827 426560807,34215 436153290,39123 453293603,38934 415850794,47492 446918558,45839 449012115,33689 459916780,37739
463984919,33480 451970686,48701 428239185,32846 441525949,32823 426654623,34161 430438364,37828 441873896,37565 456307502,42398
451623230,33803 447227797,33565 458030478,43040 436994020,49787 437401316,50527 438962904,35797 443918381,32326 447075688,34246
429108959,33486 441568279,33627 434557988,54802 444045274,39950 459492994,33184 438532260,42335 430032133,42656 460024204,33898
453668028,32991 430435213,48387 455528165,33658 474880075,34192 441808583,33689 444261398,43194 445076768,47143 436816294,48155
453258541,38096 449550426,41490 446674170,52310 428091082,35076 435199592,52733 439015149,52956 461277761,50642 448002314,36341
434854567,51882 447656175,33867 440771721,47598 428385105,34014 438750778,51276 448366597,33658 434280860,34339 454033812,34099
451335100,41140 442237552,33256 444090324,53518 459170976,35167 440174254,34354 461313196,33846 437408346,40222 428338581,53750
454557707,52270 446959736,40431 448549478,48242 418209159,32869 426585739,33780 439654197,39725 421682398,45277 435711402,48013
445808433,49230 442676613,54516 425703221,33455 447660347,33958 416676480,44670 430905532,33480 458393292,47696 460666395,45952
425369051,33573 428850117,33082 439586288,33666 447290380,33370 427041324,49800 440878126,53286 446822024,33654 442367750,33571
451555851,46832 444422127,47669 465691494,50720 433161913,34014 440080378,45678 444744146,41573 429822190,51276 450530401,47259
425692562,54561 442751522,33689 442670545,33285 432246879,34574 437222478,34006 450898586,33270 442728962,32790 439445990,33256
425043954,50443 423385184,34215 455278197,41123 448305738,49352 456344055,33867 450993247,45658 458314196,33720 421428299,33573
426653699,33952 433695301,41947 431615130,47446 443086773,33602 443348402,51886 436355602,34246 454433484,33826 442166587,45625
430259483,33146 416759169,34447 454630011,52421 444897101,48833 441073771,36189 433507259,33635 463297229,37500 440067442,45964
449628290,33316 438357787,32937 445672368,33310 444280435,32910 429063155,34190 485441801,34167 436210741,46284 437182411,33308
456717205,33084 454447981,33627 455686258,33958 433864363,51471 454499210,34006 414208623,44439 444493467,34045 435322354,32291
440816038,35299 424628761,53322 460126813,34022 451049017,41379 443093726,33511 446703272,52809 441542613,34470 447203907,45869
458413132,48106 443541155,52644 447450225,33030 447620096,44514 430657770,43716 434391801,34045 456406003,33395 454726797,33805
423378103,33975 446394614,36335 429739900,33548 434883163,38921 444013854,33743 457508568,42812 435479067,33882 459091612,33337
454963845,33952 448378749,34277 417471218,54975 461517332,54079 414798736,39486 434979678,33757 444830422,33718 458573664,32726
448735656,53892 444913615,51289 429198870,49149 437506850,33604 444788035,54882 449985465,33186 422746942,33455 444809159,45228
445970114,53580 439441089,33712 446135566,44675 449136464,40208 441451042,39346 478584359,39210 435062558,42312 441046994,33132
458002138,51696 461134910,42505 440314261,33113 440863411,50893 420723210,38238 447338447,33080 433697410,33873 413687712,33689
458923380,47964 424958735,53923 454782034,34037 447285061,35243 450323517,42562 467566679,33177 436610711,35523 443286901,33136
450576781,48262 432996818,44628 442180296,39167 460433369,33981 450173817,54913 435570687,33772 426524963,34091 457303198,54351
474755794,33099 447319593,38730 443321917,43093 451758469,49225 446040779,34880 427756096,44822 445988077,33958 465678774,53362
437271711,51891 439912658,33631 459885854,34167 446844614,48503 420040605,50839 422640951,33260 446054321,38648 439664705,44675
429580919,49181 427180207,34010 429764006,46381 459041571,32906 454593834,34068 443339099,32610 451679351,51476 453596018,33633
441047811,40913 434067250,50803 432107684,44042 437254482,33898 443355324,33432 439147679,33341 409747684,33457 447439071,33890
436173774,34656 422685545,50326 457496216,50888 450147783,33890 420450513,34306 424646543,33534 446239222,49470 471587052,45139
474617677,33604 444373796,33372 451002190,33952 444648912,33403 463234409,34888 430067194,45526 459915692,33867 468021183,34764
445779055,34454 466682209,49470 459123092,41878 459653211,33287 454487056,33774 433501366,49404 422763929,33743 442382426,35710
443266387,33602 444897103,32148 450356408,52698 432102492,32842 452825481,53705 449552833,41216 453533443,33155 447101474,33517
445674638,48332 434395324,33828 439313189,42072 431639328,33155 423425937,38987 452523071,32645 441411363,52637 457083962,37253
442133741,33221 448481563,33395 466122306,42487 445051840,33633 467634050,38401 422617737,34153 448542177,34045 434463254,33844
430291526,36282 429620224,53892 439089447,52693 428424641,38725 452164783,42281 423116194,51463 436847306,41867 465789747,33225
449439258,54935 460502602,45312 454518273,45673 419955880,35553 442360116,39215 444993071,37656 432562641,53072 449516363,52123
427683306,42906 445646035,33805 451806792,33867 461441537,40606 428552731,46225 447837489,33370 453649898,54583 449945908,34741
433652609,33451 424698022,54552 427117341,33399 449608149,50870 443879962,48146 427966319,52925 436839452,45836 448638788,37588
460669063,51090 440681270,33022 424721110,33430 441613974,54397 461045551,41448 473950236,33202 454490187,50465 449319643,42139
434493932,41979 437688932,52461 456486022,33600 438151441,46226 456319207,33743 457454669,47666 440072682,33772 428792450,38414
445259149,49952 452455953,34068 424959473,35722 429287842,33929 444232017,33368 439357085,33362 456918956,34045 438305446,38987
419260490,33697 475481230,51125 439309569,33898 449361492,33743 438000160,33579 451042530,32127 439294343,33486 434560607,33840
432862164,33333 419529458,39229 446884488,48262 433998543,32985 468883206,34045 439470473,33751 437466648,53504 431083511,35609
446822504,43785 437162518,33604 429073972,47948 439097483,33921 441856497,34975 428839954,49568 451573768,33898 455078399,33231
450976733,33600 420371433,33115 460533343,44338 436868056,47273 466760429,33927 453709557,33921 454469757,55033 454517535,43985
433944727,33921 416479790,33548 425345366,34594 451264578,34184 465296894,34012 444160592,48539 423901740,33697 447647809,37726
446054228,42464 446587597,33455 454778651,33805 447182478,33457 441524956,33619 441254004,46502 436505115,49134 453341626,33457
452230012,33627 423883833,33461 445338430,33399 440051039,33378 436900221,39233 436744575,47692 442938246,33627 444506850,54895
433598281,33455 462127894,36540 433759836,33287 459034749,53705 432489434,34393 458762233,34362 472352136,49730 423951736,33333
454835617,43480 436222550,32788 433792743,32931 437799968,41541 433601744,33809 424096898,33720 461154578,34277 446228995,33952
426594456,33689 450875672,51592 427550160,33751 440285513,54071 427275807,32935 434318631,39148 475089817,32929 466652608,33720
454663878,54516 436918320,33813 456587491,34416 433820793,33525 410703814,50986 469798458,39234 420962815,47460 443823961,43173
425329181,45591 427659369,33579 451158081,33084 444036443,44288 428019459,50197 450617388,54935 430945645,33252 439958504,35956
445106296,34097 431283612,33308 462558052,37843 438337790,33958 451245162,44090 411200961,33658 461081506,33960 430558852,52631
432336307,33921 442984774,33138 453367375,52069 466462857,37517 446711806,45918 422755368,32937 431302569,33929 432136326,34244
449575948,33805 456962330,52444 445919793,40253 464921853,50036 436512053,34010 454114915,33859 447807058,54142 456151571,45697
456160213,33664 450252570,33913 445149615,34091 461795981,33388 436054232,39314 468998640,34099 435177575,33161 450032505,33519
445009720,34978 444006053,40561 468949811,54873 440992742,33633 467428883,32869 433813468,34679 431715517,33687 443889562,40665
447456583,33403 406668290,33890 437545134,40035 418478040,43740 460619136,49273 439545529,34298 454194972,43900 448168709,52216
444324281,33457 462106966,34190 449028847,33579 457817091,34035 424566221,34153 456255759,34370 456829217,33399 417604264,34215
445757671,47580 447325112,32827 446970902,38042 428758383,37557 463044216,54351 446011625,54008 404550808,53286 459112171,33664
443990346,38283 423337702,39085 459499689,34826 423381004,33921 447325982,40151 442798551,33728 431954173,43519 452739194,38586
453323345,33401 433440865,33231 434338522,50288 421941970,38321 421163408,33983 445452131,47255 427456330,54975 458136834,33455
445356074,33457 431915484,33138 444738861,47482 431992400,49280 470198287,51629 430900724,43955 434586198,34037 433669590,33293
435409989,36220 472677565,33658 444529637,33517 417826569,43594 457376401,33463 437373736,33244 442559352,32991 421830904,41542
463074589,41449 446768656,37936 438198001,54445 455865499,34246 428982155,33084 426501458,32960 448888234,33540 416269687,35396
449825193,33068 445377418,50362 443331493,50694 422268537,46010 431345343,33687 440661603,46554 423322893,33581 452026115,48175
433289457,53705 452263132,41720 438979353,53232 447785499,48878 441875185,50573 444146752,43490 456379380,44093 431202635,33221
459197586,41760 470394193,33093 450431742,54942 468383910,34128 442344820,54445 455547115,47149 445418589,33898 442464785,47049
414377836,33782 418179028,35428 455080710,50986 424811699,49588 433352923,33486 461165136,33370 457379434,33983 445909644,33898
448148694,34107 445360625,32774 433534845,33370 476369111,40049 452812442,53036 435918492,54592 453999027,48761 445859546,41020
443272770,50644 432167160,39502 454287947,46003 441246982,46109 445719297,46226 454465788,34130 436774090,40450 442342475,33635
437578654,42127 457253930,48974 433732419,51084 437785090,33612 455742051,32732 429488863,36326 427723388,34540 436950123,48969
463167302,34043 438891585,48129 456483812,35113 456316928,41407 428171063,33401 433814220,33053 414057385,33488 424992717,34012
448767846,42647 452452000,33432 439420474,37726 474155597,33279 450011828,48776 451299832,43491 425324247,33254 434447662,34246
427311124,33511 441743892,39999 447814515,52667 441986651,51053 439343112,48766 444272494,33449 438635862,45985 430013685,45201
461443600,41729 451645650,34159 436355204,44086 436822241,49128 427654402,33873 475357202,54944 469129799,33277 453740386,52849
451261304,53840 457856680,53348 442806669,41267 443042667,42188 450839526,42942 451452990,41907 449672931,33256 436826450,54632
408728691,33641 437928565,42322 457354013,33604 465928234,34246 449228246,51619 433660902,42611 425026643,33262 462148431,46447
450867321,33457 432085110,51953 430001038,37967 425802160,50161 431466233,52381 441714205,54547 454059344,47776 454271140,47825
451811907,51629 429977556,32960 446920147,36020 437570088,49700 446021691,39259 452184523,33519 466455017,45660 461024018,48580
437809847,39507 435087535,45232 431066652,32788 435357859,48583 426980910,43262 436226199,38886 444200127,51641 436881578,33610
468095589,33047 461174161,33627 432072069,36465 456820489,32419 448327451,51160 447967835,54057 441406423,45786 448453887,33865
472084636,33426 414522634,33834 438846123,46174 468649336,33627 450480113,46284 455734730,34393 456088049,33898 442855872,41495
450833076,33635 438024787,54105 431110744,32564 448136004,32556 452177600,32943 442343993,34068 432954045,33146 434248223,33836
438303844,50679 480177865,49657 443120602,33370 477201661,45446 431338780,52234 440742708,39686 460382980,43316 463920707,54663
445358087,33664 455465873,40620 431794055,41169 450654058,43614 447190613,53268 441266953,42375 456669546,34192 425223751,33308
448093813,53121 451346188,33774 445068278,35475 439379396,41022 417624232,33890 468403541,34592 450333404,33171 451918393,33842
456929199,33252 450838545,33434 444890833,33078 449337257,46323 418978018,50393 438646105,32763 492949339,34300,933 443677648,34439
444928597,40218 431829537,46788 425414471,54142 443256600,33519 449765557,45771 467330608,48917 448784687,56639 468464043,50856
438917226,48832 443325340,37503 432696422,34020 463741480,39127 417083935,47341 433172402,33695 433137778,33453 457917008,40030
472275418,52693 440509127,54864 435501070,45232 422278018,53745 450373456,54133 442045337,34648 446881609,33896 459938726,44467
443492212,33403 441845802,41394 437561510,54975 452149699,34362 443040635,34416 444840164,46587 454333907,38548 420402571,34246
432168718,33755 443189208,33927 433083956,41711 432939607,51481 433651227,33341 451431120,33084 423094193,33550 435231673,33960
430718849,33206 436023641,43614 432857622,33028 440790498,51454 435409558,39321 454874029,43098 425428159,48423 442206033,34478
438367137,33751 459595350,33571 448376823,37917 451216393,33556 448318379,34215 433401568,32935 422421818,51557 443171568,33061
449132712,33865 419352881,50759 429901017,33132 436341345,54218 450413815,33221 439957838,52747 448857260,33509 428132384,52771
438869359,33449 460159422,36657 444428551,51785 444787720,33316 470319934,32852 445193077,33689 462557884,33666 426297384,33867
443857203,37443 451445623,44707 421413129,39840 424532022,46382 454169863,50643 432537335,54842 401434110,46009 423751707,33132
442387939,38858 443421469,49794 429119602,52020 445926933,33689 427616217,33223 422669327,34509 450015494,50246 441298421,33105
424701012,33254 428645562,43025 432165292,54802 449686399,48668 438099094,53683 442636519,54864 462959323,33354 459885423,32944
443824615,52747 450614545,40152 457826447,51775 427927729,35347 425583841,33463 430361740,50759 426095543,34035 435394255,48213
441862759,42397 446143916,33138 434582149,33751 420186982,33424 418244400,44629 457044419,33743 434368975,40969 417661192,43393
420714769,33395 458644480,53448 432179386,40368 441342558,41520 428086904,54895 436740931,33658 464872760,42798 433307555,33457
446121479,33208 440891040,35877 456168252,32937 444906491,48587 434156350,53696 431399126,33627 425619008,41642 452472125,34066
438960461,40027 447753764,33836 427884970,34572 458150746,54935 442410702,34076 441768683,53157 424156266,33672 434246976,35146
420876198,33287 430557731,33600 456735312,33426 455676865,33633 451663416,33366 448306766,52087 422058661,40382 442502667,48285
444526132,52225 441469634,50295 432842667,45080 453024347,39150 442601193,34408 434860825,34130 412732424,32732 445521207,34501
432472627,33983 437324101,33923 456130868,37454 474228742,33225 431608542,33068 452709654,34370 443546320,53067 446415002,33658
443428445,33726 461145301,38484 440415810,33540 440291274,34068 424906654,33403 436633529,54093 450509352,33664 451407947,34463
430739277,39776 462961298,33385 430776340,33194 457518489,50754 444070668,48490 444633312,33548 410315004,40224 430948518,34068
449579211,33811 457616919,32753 436024661,41933 426422158,48730 447597416,44073 445982770,50094 440132573,46561 454048654,33132
439347347,37499 471893050,48183 456632975,43806 457846190,36028 426697885,39660 442761694,54935 471965577,43226 442722688,51601
434083168,33434 429591053,53036 413869237,34221 457543582,37114 422676794,33432 436805256,53424 444619383,36193 446520379,33457
442367884,33399 444955011,47732 438345683,40695 432906811,33842 455245026,48954 436140302,33579 433134661,33223 447293930,50808
424397886,33022 453435928,43895 445364397,33890 444329980,32954 450373031,42250 425118413,37480 449314869,33921 458343769,34285
440897990,33399 463057116,55436 435052151,41100 437102469,45618 444377144,46121 442665729,52863 441045936,35830 432831475,50638
431002928,42279 455178202,40165 430156208,33780 436214462,33780 465472759,47226 444413754,33519 445913792,34130 449641388,34339
445514976,50651 442687813,47547 431830926,52653 434755260,33610 436413182,54833 444452882,47421 454022082,33291 468565200,43489
454773142,33285 456967050,33751 444242793,53036 436991888,33140 422076441,52933 470359799,42781 441381948,50977 457617448,52007
431275748,33890 455034553,38574 434151074,33347 458852159,47912 451250577,53393 433511132,53986 441614194,33952 467807934,39657
428847696,51824 435997536,33432 461090545,34045 432601720,47830 456688912,33720 437908094,33051 450806102,34770 439886243,49983
429276454,49849 436515392,33225 428370629,34982 434223536,47955 447518840,54485 435639029,43476 434329309,33836 439814592,44161
443684409,46600 454879211,34045 457887395,51472 435688207,33805 437208120,48053 435298127,34089 446321057,43057 444034109,33805
433316822,53714 447986920,45959 449638185,43601 428001669,49466 435969848,34401 461839178,34246 441770094,33813 449985815,38444
421118648,33517 458417383,54975 435452054,44942 432298698,52684 468614248,33167 438744270,33177 428894494,34482 427787061,37740
453632399,33602 438988547,33658 438083518,33318 468180189,33090 424845152,33107 449736164,33956 440361363,33014 447686252,50286
448279214,33834 452880772,50068 446159694,54320 446918649,33074 450844934,33024 445513476,32836 425747580,34269 430105430,32637
439479817,33625 430832084,48423 410030647,32898 447388827,44109 461157339,32823 443657497,32906 449994249,44990 426636263,33163
454963230,39308 444115892,34099 431825818,54873 426322623,46725 432493150,50643 446426425,38355 431619528,32643 441037325,33200
431970012,45900 442819861,43962 441043216,33378 442686267,51891 456184788,46161 453804543,33173 458326950,48254 409748467,34184
430976718,33277 444128518,34068 448639682,33024 436293599,38014 435031916,38220 440416648,39755 432054824,53371 435153584,34300
421140102,34393 439434419,33983 431813836,42004 435043992,33080 470555394,33486 428786896,38553 431349574,43895 418105139,33248
442204904,41898 440181078,52660 451216048,54882 413712922,33198 444484310,34416 426908479,46240 456678523,38874 446408856,52216
436420126,34099 437552981,53245 436451357,50067 445222573,43134 464828556,40514 445694389,34128 437491461,39055 438914389,53393
421873837,33463 430485329,34066 415811523,53402 450959090,33720 447895636,37619 458621864,50607 459995650,33254 456575161,33929
446432926,32906 462627379,32846 434391530,33873 443831555,33805 433658490,43588 426902713,33136 439987456,33639 429835611,42781
440273935,33248 429225132,33401 452768871,47140 435641886,32411 460571636,32838 421659498,33055 446995069,39826 415061463,53384
439181981,33426 452370248,53025 459605091,33780 426154082,53402 416816820,33053 441883902,33198 425112403,33712 439409119,41314
460020255,33461 435615071,40322 442637921,39736 437099938,34076 459254786,33370 435321065,45215 418035325,53362 453170131,39695
437303687,47946 441069375,33542 455895338,41753 438740689,40610 458197231,34571 475159601,52787 433548101,45651 428856338,34901
426624824,32968 444269485,45985 452316729,45318 461301271,33047 434465291,35830 464953395,53674 430683801,46390 425532204,33016
441635631,34215 430664807,34014 458756695,50767 460995685,33308 444470197,33455 430889423,46212 418873049,33113 471798885,33749
463656475,34072 413367057,34190 419115877,44826 442234850,49898 453330258,45530 436769396,34242 429490416,50607 430147014,53438
419255421,32734 443115099,44833 449811175,49346 427160927,33194 459421065,50028 434226184,33256 433960102,33517 462324688,38752
464992974,33573 424574667,33192 426899579,43551 424170448,51726 432898318,53709 430133471,34331 438043342,33782 428687000,33157
438782784,50216 433465833,40579 440725110,33687 454308481,37188 440010649,33958 459283761,48231 437667790,34696 434031229,46565
435994848,33803 468714430,34283 464886707,41158 469273917,34660 464346367,33455 458672935,54476 444094241,32722 445403921,34045
435990263,42010 419327453,33341 459369592,33372 422209284,35654 449034337,54842 438002716,50692 416685786,48797 436850433,39210
452350827,34190 445252530,46320 434092642,34269 449689171,33488 455522317,51069 449606066,33455 458362496,39420 448423488,45940
455189298,40139 440818696,34159 460059031,34192 422612303,42210 454406795,35767 415434607,34857 427232597,52559 443139553,52435
453780859,33579 443089365,33308 432962962,44260 444643252,34091 440785092,32728 466595831,39082 460631399,33610 455220976,41688
442522521,33602 429803330,33024 440446648,37692 444916032,33345 435891193,33803 433028538,38693 432909684,49486 441443609,38422
478458329,33285 466879455,36499 439631084,51530 437243388,52903 412463761,34215 433992517,42663 442664576,33749 438453990,38311
433420068,36975 437395085,54833 437229006,33339 459440380,33718 445357858,42694 432629153,46948 461978297,44435 448331934,45191
459383917,53144 463924434,33896 444408312,54490 434234990,39882 448376753,33929 458563053,33573 452012551,32846 446973815,34393
443231429,34714 439839202,33372 443772939,33200 426289943,33836 459136135,52379 460083980,42746 421700817,33403 437671409,53946
440618398,51579 466557334,34014 451140856,51749 446850035,34122 441371962,49194 438633793,33712 430492990,33171 424305731,53348
427926794,34478 411999614,33867 444310138,35787 445759770,39449 448783165,54507 433905425,33604 443465599,33757 462365256,34091
436820331,33627 450935771,51882 442619506,33689 444339629,32850 424218540,32635 460323491,34331 442256048,41691 453632858,33577
450841105,33836 432759053,53322 425456253,33720 435646656,33519 429541825,48120 415103627,33712 435100157,51873 464680365,48743
454292749,48037 437393804,33571 426951167,47117 420430833,52100 465046994,39324 454308630,40107 441150805,44871 438424474,33685
446250333,53918 419680245,52613 435893000,51440 449991020,54904 462288247,32790 429415435,33805 461660129,34035 460724659,33287
461640306,45472 434000484,33975 432855118,45798 456769782,44269 432401325,39196 428349915,48409 429061492,33743 449680637,40778
447628013,51414 441171488,44158 441892449,33395 445265955,45629 451001634,40494 449618255,34710 427663659,51900 441677852,52412
437751759,32759 453367025,52947 439812120,40485 453409592,54195 449843120,53027 438068386,45410 444702864,53852 424121358,33579
452225004,33372 436446847,41711 453728299,33028 448904722,33117 440711366,47415 426506062,33658 440598342,34385 411785198,37539
461050496,50660 450425937,46189 449420084,54975 438116157,40940 442862473,40531 458512600,33349 444053423,34362 469688479,54209
430337515,33519 447657725,33117 438124155,38914 440834986,40440 448511318,50979 413865180,33743 433523562,34045 456046830,33061
445493334,33136 458494414,43166 413722264,54142 435506222,33511 439470068,33577 436553689,34215 481401765,33720 465821313,34076
453846109,33602 438895099,33184 458338599,52372 438606053,48635 425097368,33726 431877236,34037 453095276,33565 463641463,33016
419697438,33503 445425331,33612 457809451,51485 434630357,42087 443169843,43628 422431724,33573 426609104,33279 428923991,33488
459030566,39152 440428891,39580 439474518,34246 428222094,33554 440093539,33372 453867275,52667 436370958,34625 464693017,32875
451908949,47298 447725205,32053 422912321,39403 447004974,47376 435200016,54436 451895852,33811 425387624,43224 449524814,50504
484613693,50612 430724775,33432 463035602,49248 436429656,47545 451401863,32991 435502326,32813 441662580,34538 461542320,44390
423493404,33401 473871983,33542 442361042,41660 445436977,33223 442766665,50202 439322564,51057 426860110,34300 457867936,50349
448020009,53977 435889349,33293 447536114,33254 466780659,33279 451288789,33867 447735139,33749 448141528,46636 417424959,34300
457148896,32788 424052971,44081 461303290,34130 447078871,38315 437397164,34006 440012993,33983 425727531,43737 450366355,33028
425773018,46668 447830613,33024 448925448,43168 437907654,33867 436472633,43350 439068648,33594 437065461,54632 448965090,37506
449867098,32432 445709077,38210 449408184,53495 445686753,33347 467556875,33803 425435257,50718 463525936,33689 427458974,37282
438467361,34153 428471673,52974 457496298,43331 445477036,50777 437139845,48160 425557715,39833 438751251,33805 436871671,33877
409532588,40654 479360253,39992 432781563,33681 418074838,33484 462141305,41675 454327273,33016 447292956,33813 444135810,33573
460130450,34244 478092423,32821 455812734,33221 457000181,34006 421001701,49243 463751326,35665 432740778,49950 457539837,41938
446005377,33511 444686682,52256 443528925,54583 443909544,47628 439450341,33697 448698518,43704 444438568,50993 425524818,54842
450712810,46521 446612772,34215 459652209,46270 439125826,38412 434893294,34697 455210032,38024 448049715,44746 472907033,53005
435854785,52963 436533599,38396 441800926,32378 437319368,49029 425687513,45067 440576796,33047 430565816,53874 437612750,44804
428408344,47475 427534083,33867 477104662,35836 469127945,49680 469345233,38756 439796425,47829 442721990,40028 462141809,39019
433232175,49546 418322456,33944 418235088,44351 448187453,33022 447643886,43681 432325169,48276 434665785,50808 457256037,50094
451281883,33834 462508470,33805 457199278,46614 409564676,34679 440656275,34128 460260424,33743 465063291,32910 460035275,34161
440547638,35529 442560508,34803 449740198,54521 437364965,33743 456155082,33809 438725743,33488 445413207,32678 441149439,34269
438113973,40051 435304275,38276 434538079,42501 427274004,33478 451574205,51856 442007749,33782 448798655,33486 445226912,38216
448066945,48137 460198974,33345 444407837,32703 461913994,33952 440711190,33751 434902759,33573 442732873,48387 433534106,49597
454944760,33016 435497428,33447 422665549,33138 468847724,34215 416424729,51807 432804152,53542 431231719,32788 443369418,40062
445199652,33519 422344930,33896 437346634,33525 441123200,48628 440736095,34006 449129116,38441 436653930,33287 415021258,48664
431410422,33602 434611213,33867 431544031,33424 433147061,33755 441852840,38682 449241411,33225 450889088,33084 420977049,33757
475950495,51909 429297265,33896 428035204,43762 449026664,34006 463384887,33107 437524675,44009 441994919,45962 441172763,33455
440346308,45910 457080653,38292 445322008,34037 432184012,49938 430071829,34099 431853398,42406 452693432,32498 410077350,32962
447310837,44568 445430661,33865 440990726,33432 449087072,51981 428759656,40374 460669125,51111 441849745,48100 437028330,33517
443021290,33834 423135347,49065 455067765,43160 443538314,54048 438083941,50242 452888985,33144 448137126,50847 431796997,35313
448753266,51610 448963235,33712 451403083,54975 429801223,51174 450020216,34221 440309340,45143 445910873,52863 448206189,41287
443630103,54935 427958491,45241 452151696,49943 434266949,39215 447085614,42923 475282222,47640 433204530,41883 456205802,48579
463363861,33944 470871632,33811 445853045,34478 451859963,41815 442004850,33426 478606439,33109 469431174,34068 454927888,41476
451536152,38984 454950694,39711 433393367,33364 441355622,46937 437388966,33689 429422975,41876 451424543,36324 450127901,33803
476885097,48128 427783914,33349 446874010,49818 463733822,33494 434647146,38712 449031105,32935 452509013,32125 464470745,33813
441391725,51628 451671491,33610 444192483,43424 449770921,33952 428110847,46970 445507079,47576 462324646,33898 441280604,48650
438247973,33084 439241664,48679 436276923,51133 450818104,43745 432201334,33022 440790148,46747 460515688,33896 446592434,46956
443366777,47538 462404673,33604 440209242,34826 427435396,33813 445211158,54663 451559251,41677 468743829,35626 445567700,39041
443412693,34269 421530772,50861 440402133,33581 426226013,34478 460078251,34207 443350864,49733 440263050,52577 459825003,50107
420963879,48908 454233450,36241 444404893,46747 442052905,33805 458469036,33550 436114845,33871 435069880,33828 414245301,33989
434147285,33395 454900484,44958 460163091,34060 427231091,34035 417268041,42094 454581242,33341 474217931,52457 449665429,37525
453326497,33231 457927328,48785 420157836,33115 444779222,32904 455567846,35281 451030445,51828 460867631,33803 455938682,34068
446610395,41049 451334913,33310 441431297,46465 453205123,50411 433453502,49174 451940891,34161 417481818,33921 430920552,33318
435222123,48939 443562362,54561 436989070,46467 449128653,54008 424545894,53028 455570993,53130 437675441,54490 443616295,33511
421739118,50759 438991954,34298 434130465,50483 446952338,33463 438625364,49192 444437912,33960 441332085,35170 455420008,53247
449840987,33480 427180978,41898 456588484,47135 455355216,33525 444967458,36042 448691194,33751 441207348,36971 457627275,33395
420132564,41452 441849162,48962 414988233,36213 436036332,37939 443236966,47634 452567836,51601 447110471,33666 437952554,33047
444488642,43026 461702364,34424 427108254,52461 444879569,33318 438337226,33898 435715695,33401 450160042,42990 467948665,51558
443778802,39397 448675985,33022 422957894,41114 438382735,33712 429850782,34478 437708890,34192 426706592,51605 452563375,38395
456391887,42705 463582097,33192 450151305,33890 438805474,34416 445398682,51931 440185265,33192 436953801,46730 425268180,48503
430875884,33687 455903864,54904 439994395,39316 457226469,35439 437412608,33408 457566906,44832 420564953,33362 431259814,33486
435096945,43356 440380190,51235 409658755,53643 434965503,33254 443018114,33511 430633322,33602 439087685,40860 441111384,50099
436619674,33488 422146404,49024 449557890,48967 450086485,38385 456964786,33836 427684328,34045 446345627,50192 451517346,39441
446064579,35208 442945660,34161 439240951,50014 433585171,41855 451234390,33720 457179298,34041 448286969,34068 435983690,34424
446173280,33610 449300301,43730 450997904,38054 433524057,33583 448326925,52024 454207171,49355 440253043,34741 448943196,33999
443540703,52946 419013250,34501 452616316,42473 438322031,32958 444255530,44069 448636592,33865 449583672,34020 452565522,33132
449538558,51026 431179965,33813 441075025,46824 446807454,34354 456968477,35541 421887599,40045 467795552,33465 428471424,40572
434582814,32991 437592423,33024 436297760,33542 428559515,33256 452152371,33695 465957871,40089 440364530,46739 457537243,37643
432480043,45532 463146071,33842 422182342,34507 466531568,33128 432944496,33001 429509545,50573 453219658,33749 439518597,32649
458460596,35802 426507164,33658 456808528,33260 435031270,33780 450444294,53946 454805268,34099 447028179,54975 425140147,49671
455816660,32989 459794709,35970 429054696,54383 482225853,34275 464506831,33138 457852820,53170 458767702,41423 453473843,33341
```

### E.2 EN panel (`H-EN-transfer`, Section 5.1)

Four windows per line, seeds `8,600,001..8,602,048` in order, one space-separated item per window: eight comma-separated exact numbers of `F8`-passing valid entries for the claws at completion indices `0, 118, 236, 354, 472, 590, 708, 826`. Preregistration hash list SHA-256 `35145d0ba0c88c56b68c756bb331640f39c377b98710e37d6fb6f0441fbdd573`. Block SHA-256 `6702bf4e95cd13ba1efc0660ec6879b6ba7e06b0d101c30f7820a01864c76c6a`.

```text en-claws
3808251,4005059,4902845,4505211,4677787,4418195,4413566,4220588 3999661,3862479,4459009,4552386,4717868,4713016,3470247,4334258 4727422,4344678,3903902,3808151,4926560,4128617,3947035,4725730 4492695,3824922,3636994,4509695,4954909,4277551,4234593,3518390
4865965,4339515,4467196,4121737,4982741,5067824,4145490,4931352 4508992,4257652,5079190,4318829,4142191,5121848,4505517,5022949 4479303,4171386,4801053,4299527,4722679,4079107,3903844,4636790 4261714,4255707,4060136,4652175,4326470,4526673,4275163,4445574
4826034,4121226,4341762,4379854,5069904,4310559,4619345,4056143 4620779,4595922,4792740,4214000,3963390,5078950,4098657,4703587 4596954,4593807,4167249,5227545,4908194,4064517,4352391,5221485 4837386,4239830,4955270,4159141,5008455,5451772,4146138,4190665
4490864,4828416,5083865,4599598,4607104,4191142,4711222,4791091 4044118,3870125,4489144,4261564,3534188,4791588,5125447,5407595 3995728,5060852,4606569,3765416,4075950,4348258,3757678,3485564 5135136,4977300,5014447,4025811,4488550,4112787,5383779,4916600
4633763,3542268,4881454,5113156,5146312,4184510,3832225,4817824 4903329,5028063,4618379,4562034,3789544,4424192,4283193,4613851 3652658,4575797,3627260,4152218,4242170,5254422,4307909,4719823 5282845,3800855,4326702,4818926,4633692,4791032,4482662,4291835
4577657,4246205,4822128,4337142,4549151,5736378,4816754,4591173 4735869,4678043,4243557,4104880,4701288,3930908,3935944,4189933 3715977,4898258,4895604,5114625,4827685,4322476,4135182,3896707 4314988,4280510,4753854,4665704,5112025,4389640,3743679,3471898
4342262,4225374,3973419,4285747,4022367,3960620,4454555,4254008 3759223,4659902,4254218,4473869,4017250,4465150,4464753,4260457 3768621,4606075,4496002,5116994,4071792,4921765,4565178,3726843 4270591,4615521,4723332,3990154,4668922,4527547,4431676,4285568
5466428,4233362,3596499,3884276,4636316,4385731,4373058,4802249 4699054,3819759,4003410,3634394,4761932,4247519,4394142,4331993 4290704,4100101,4761824,5105237,5361247,5119340,4542915,3992146 4837192,3435840,4173786,4466566,4578521,5253390,4835137,4023081
3291069,4806084,4023564,3928473,4542667,4482003,4542478,3455436 4373168,3674475,4415146,5056434,4779783,4049696,4467126,5015222 4117740,3898592,4466866,4376970,4351423,4657153,5074039,3997230 3973555,4469947,4623246,5079019,3849869,4599713,3483567,4400685
4450573,4301013,4710846,4387885,4107709,4216287,5097309,5218365 4566835,4699248,4321580,3851343,4408394,3786474,4309140,4762183 4386520,3402367,3954609,4106786,4104144,4488904,4175949,4332662 4645189,4282201,3849308,4429894,4542245,4340830,4535185,5141025
4441337,3686454,4463554,4681795,4238543,4361432,4125657,4028448 4536183,4914133,5057514,4030102,4568045,4976200,4318615,3672787 5078381,4651692,4237274,4437901,4060466,4945332,4598730,4888699 4516572,4635592,4234362,4199538,4539947,4330292,4261005,4629803
4100116,4354967,4076029,4305093,4824722,3832787,3677913,3768437 4679441,4335343,4329478,4289202,4083848,4035333,4572241,4591516 4357743,3616245,4840155,4803688,4280248,4877948,4775908,3915371 4336271,4595038,4421663,3984403,4547013,4415484,5400090,4003678
4358828,4624046,4527367,3997516,5214242,5038756,4183669,3966893 4110661,4567090,4142957,4869946,4543096,4291771,4514283,5345458 4629922,4281460,5101182,4243491,5076019,3910119,4083815,4301893 4909039,4872042,3785829,4732040,4277801,4274666,4730894,4108747
3103658,3415271,3991102,4645476,4167279,3894892,4865382,4036734 4010250,4639662,4955003,4943652,4124693,4390454,4375123,4151756 4312287,3890896,3990629,3725363,4359919,3954594,4256252,5257084 4940630,4661965,4043148,4624845,4046236,5054242,4435420,4027298
4585614,4664840,4176082,3764463,4609270,3672233,4321643,3719599 3906447,3845684,4908440,4219689,4392591,4694571,4403654,4067283 4062970,4238591,4530380,4815715,4427226,4065213,4791907,4829616 3855547,4858121,3646434,4727560,4117766,3814378,5166683,5072443
4382191,4761872,4721590,3925248,4543902,4155919,4329985,4902255 3923669,3709410,3756935,4499245,5076448,4343119,3864889,3739236 4074830,4369739,3909602,4509145,4532990,4221356,4112865,4527814 4419129,4487080,3906298,5154978,4514129,3874557,4409836,3951482
3957235,4809807,4665797,4719311,3813104,3956381,3915889,4436562 4000356,4091474,4666115,4666924,3832704,4073591,4551729,4362388 3688121,4421820,3907707,4719754,4172495,4535936,3898322,5038558 4883667,4478284,3840616,4975124,4602578,5186023,4018148,4709481
3737537,4378052,4166301,4120055,4443024,4156580,4811280,5054077 4105518,5432272,4746354,5000431,4914446,4317649,3985080,4039251 4408445,4793821,4970909,4342361,3837076,3939198,4386938,4921749 4450495,4642276,4273827,5012129,4391031,4868361,3918507,5163809
4274236,4693167,4108429,3620643,3828694,4195418,4549923,5263889 4689376,4538721,3427982,4413064,4329279,4190062,4276028,3984879 3964770,4783635,4514882,4416384,3670409,5051262,3977181,5119747 4499934,4815157,4917720,5057919,5072743,5075401,4034715,4287419
5194256,4599358,4291603,5116815,4190102,4370585,4032076,5252280 4403474,4510965,3599349,4701875,4717260,4474101,4815899,4505321 4657875,4854012,5094094,4551976,4631163,4821206,4030566,5241706 4397853,4151165,5148249,4356933,4508576,4038830,3700654,4360946
4787084,4240843,4548671,4125398,4122750,4370339,5049933,4655080 3865580,4673509,4246180,4074757,4589621,4070583,4985786,4603680 4660168,5122072,5265479,5054212,3855430,4268421,3731561,4677439 4198022,3954598,4727848,4114171,4834273,4390298,3922102,3643438
5139851,4312809,4851965,4636244,3823287,3931326,4276815,3930623 4269413,4459869,3815974,3979121,3929530,4305485,4260284,4833861 4230418,4639178,4529736,5041765,3446478,4820009,4837646,4086628 4330424,4373174,4547183,4479564,4490232,4854540,4667140,4725765
4578017,4418872,4449725,4182861,4989034,4805466,4737729,3737371 4514013,4665556,4067902,4324795,4139925,3743611,4536066,3775099 3659991,4161252,5262484,4273828,4838489,4968142,5066229,4378433 4320140,5201252,4759095,4022568,4354445,3853580,4545387,4096510
5008217,3724671,4108109,4313481,4641810,4393021,3867111,5077307 5112659,5067265,4505884,4663362,4565832,4863732,4340504,3909620 4563498,5150279,5027340,3608377,3558285,4409128,3945906,4864989 4144020,4103066,4557336,4194976,4912105,3957213,3671253,4184442
4629307,4603696,4183215,4163151,4749861,4794264,4004127,3938581 3572071,4433542,5048375,3655608,4287183,4450010,4693300,4995536 4603541,4908186,4185574,3729720,4595905,3816681,4950026,4382643 4063375,4481018,4240966,4572979,3844945,4535166,5309387,3809647
4116229,3849027,4218309,4218679,4258195,5140937,4576401,4711883 5185236,4274209,5099959,5128708,3766028,3681762,4584473,4699843 5157281,4707525,4341876,4891549,4392952,4446817,4429873,4186718 3759260,3585598,5083517,4005465,4261873,4175009,4739562,4669917
4049901,3578709,4912171,4269963,5019443,5149226,4952636,4418130 3624350,4013640,4359141,4212402,4600255,4745952,5358685,4100199 4182415,5084934,4424981,4024424,3280223,5517715,3526006,3823613 4342877,4903621,4366131,3933938,4540024,4659265,3928373,4215548
3413618,4424969,4591887,4622383,3880805,4647519,4835194,4538140 4839213,4205701,5020360,4703470,3835720,3688425,4291999,4443451 3872596,4090627,4177540,3721618,4005387,3867111,3987932,4208957 4482206,3927266,4587796,4363941,3935445,4375613,4392276,4583234
4485898,5356271,4462556,4236269,4682439,4294349,5158683,4300970 4205193,5229359,4401645,5021738,4318359,3806937,4644346,4010279 4302576,4644815,3871111,5192401,4173668,3894163,4875532,4186647 4689176,4633581,4053471,4618378,4451778,4879670,4553636,4353779
5087149,4144983,3542686,4677779,4741008,4505432,4196318,4928738 4879233,5227556,4420190,4319961,4479904,5221297,4235873,5353453 4525401,5439644,5018623,4595524,3881966,4761319,4703176,4142371 4977590,4242783,3851089,4978870,4095079,3963373,4374606,4618036
4203422,4410325,5185093,4270155,3831982,3883380,4309738,4664458 5125722,4471965,5494636,4077589,4075060,4319242,4473497,5220220 4850159,5066565,4521772,4328105,4646563,4432638,4140656,4547505 4617334,4869911,4501015,4364081,3898282,3969560,4617944,4370209
5006316,4008870,4155174,4968549,5068997,3924014,4842347,4206433 4448752,4897539,3781353,4664823,4578763,4723982,3894156,3813629 5005300,4202741,4560321,4883931,4777081,4876660,3547623,4499706 4730421,4756742,4621641,5013958,4296890,4433039,4333368,5004250
4032355,5018273,4579353,3693775,3523604,4889785,4106886,4597636 4627184,4101984,4333400,4167114,3901925,5251408,4748365,4124069 3940902,5005824,3663744,4191612,4442558,4398766,4281167,5361066 4372443,4897368,4231226,3957447,4112640,4232266,4796538,4032738
4191429,5009249,4371722,4677776,4249383,3964513,4524536,4018181 4155961,4084811,4207812,4622981,4594113,4349724,4126365,3705146 4319427,3934388,4586931,4985510,4462748,4512207,4391091,4212323 3978731,4349843,4832475,4383137,4557058,3699534,3700380,4077871
4976777,3806821,4275141,5105387,4499950,4250231,3657110,4424783 3962314,4161070,4558281,4285965,4674796,3963692,4694513,4403133 5080419,4299553,4125231,3865042,4309445,4534745,3955140,4860063 3869940,4254637,4550278,4471313,4450589,4425936,4357228,4518017
4735694,5025819,3781379,4232541,5409597,4418513,4545601,4208835 4767861,3938597,4570091,4677762,4117150,4072739,4895476,4501069 4197935,4349831,5530269,4328582,4790630,4490505,3624294,4639590 4796439,3944013,4828664,4598801,4562116,4630271,3979834,4879206
4450653,3781705,4707826,4497028,4360511,5030007,4002475,4222810 5133173,4944693,4629036,4775105,4840736,4070275,4383586,4213377 3982766,4599217,4933565,4118817,4844809,4362276,5280751,3749597 5689413,3963111,4149062,4550701,4085810,4136286,4090983,4745023
5003958,4715816,4902139,3853359,4908630,4130109,4005218,4937894 3855859,4685825,4028764,5799950,4378941,4731360,4761176,3928809 4902529,4407247,4704244,3954500,4341585,4719335,4074924,4608962 4842037,4171283,4794065,4550409,4446374,4800861,4292648,4063027
3783625,4436730,4135054,4574296,4226255,4110147,3927680,4285559 3763561,4420577,3948185,3686905,4202749,3810225,4699884,4237652 4593641,4052869,4491625,4428854,3488385,4098491,4658500,4795017 4212711,4666987,4266280,4115388,3659976,4132414,5303958,3868532
4355085,4137296,3848263,4414489,4895547,4769696,4899800,4321770 4861587,3602710,3996854,3717089,4828775,4957227,4346498,3806089 4361891,4830505,4424364,4636096,4812529,3851930,4162044,3980490 4327652,3704425,4335216,4904306,4704865,4218762,3649396,4858417
4395933,4689873,3999286,5283700,3972530,4151334,4654663,4856588 4260698,5126771,3807765,4343034,3861520,4573863,4248735,5110815 4153158,4634711,5819488,4613941,4547900,4590100,4562186,4396157 3957061,4145767,4272801,4156558,4521077,4565415,4408561,4853832
4315299,4874346,3984723,4322912,4560587,4425654,4470705,4754749 4573673,4725278,3408655,4229928,3951578,4455865,4757921,4186552 5156907,4287276,5665769,4809565,4037266,4773298,4381318,4798013 3757000,4700709,4133116,4871794,4967040,4786209,3950687,4492621
4439779,3930367,4471544,4511805,4359857,3858789,3921716,4316215 4819855,3857113,4269941,3965670,4256276,4896689,4044467,4745910 4517254,4975778,4671652,5169975,4534640,4418173,4626151,3852645 4993492,3507230,4534377,3999267,4157600,4875070,4269957,4661513
3864841,5122557,4716426,4271357,4234102,4506755,4265706,4390352 4356300,4527254,4686427,4647276,4657225,4243808,4312021,4982337 4707410,4138512,4561399,4895645,4741448,4476691,3904432,4292875 4410318,4455223,3890591,4600371,4652014,4006475,3612635,4615209
4890376,4547775,4446342,5096690,4692543,4409522,5337202,4295238 4178705,4523240,4394017,3963334,4475660,4100429,4938864,3702409 4172069,5116325,5377268,4112555,5253374,4569334,4907965,4280452 4473482,3672258,4233716,4469519,4525160,5091027,4404367,4211477
4238263,4660832,4543429,4273837,3953944,4785589,4740774,3780653 4366685,4279314,4654306,4388106,4237621,5179626,4556399,4723238 4045247,3919434,4831443,4436218,3532000,3710408,4860166,4275957 4050521,4175345,4306268,4158391,4059799,4398646,4146032,4772052
4700641,4111424,4539173,5013242,5002264,3813256,4584008,4280858 4150895,5136149,3897949,3690130,3554309,3851110,5350754,4344240 5021094,3994243,4777551,4434083,4278732,3684607,4375105,4348062 4739961,4842741,4453473,4267235,4577360,4634173,4530381,4524971
4503070,4409796,4061400,5095492,4365906,4537477,3737854,4965466 4405665,4826664,4506077,5162118,4827782,4490450,4222585,4525887 5180204,4114672,4597176,4541878,4615331,4746162,4580859,4054763 4952053,4930482,4323513,4995657,4356777,3841338,4158312,4601934
5337050,4624279,4462770,5082419,4448173,4669702,4774900,4601726 4410316,4906023,3927011,4034690,4967914,4384708,4185891,4541454 4971407,4953372,4306255,4965027,4701134,4767916,4864459,4290024 5130143,4278797,4789161,5201150,4245944,4379008,3826078,4762580
4093248,3910393,3767828,4698081,3750671,3891027,4043645,4616583 4581363,4571474,3911550,4641063,4822567,4753518,3166574,4592782 5562348,5633235,3991535,5163498,4075298,4652009,4670470,4323048 5119165,4967114,4870549,3880235,4207987,4429025,4628017,4404340
4225216,4417801,4719414,3934742,4499524,4243543,5312525,4079819 4717732,5034264,4928201,4978898,4258739,4372036,4129452,5105725 4746466,4681878,3864914,5082777,4397252,4079093,4628730,3962742 4083760,4371107,4688501,4701517,3794298,4003956,3750850,4192517
3581361,3702298,5476712,4008195,4472430,3531346,4634288,4603715 5253086,3734496,4503935,3810919,4166582,5033599,4837062,5004974 4463901,4140393,3376160,4467779,3876422,4378542,4763533,4668619 3936128,5295563,3638643,4614928,4218039,5327946,4891671,4536223
4539956,4959042,4848919,4048080,4540675,4012373,4798253,5142498 4374862,3800677,3829268,4168862,3817346,4146175,5051923,3608571 4456497,4733938,3445770,4684321,4012411,4832855,4235643,4672832 3925976,4340898,3777106,4687939,5069845,4099300,4732602,3946493
4844665,4062072,4678589,5153003,4185861,5355106,3338267,4461105 4930262,4435380,4656491,4254513,4669849,4332364,4276713,4366522 4446106,4604417,3556518,3591533,3939904,4258749,3840522,4023828 4401203,4584903,4849652,4302799,3918935,4454508,4455103,3971499
4256175,4943919,4024772,5206158,4119583,4009963,4220192,4163867 4315508,4892468,3966765,3750852,4034625,4449490,3724781,3825945 4199405,4560392,4499200,4334769,5057874,3627841,4083785,4848415 4049838,4650006,3551802,4119600,4609207,4072747,4153453,3915505
4418187,4658553,4576363,4384469,3848773,4659064,4042955,4203136 4991059,4233727,4309945,4500034,3597735,5204875,4477461,4208455 4027610,4382238,4756213,3815679,3963377,3915891,3973016,4009789 4707034,4585569,4876266,5034054,3896533,4408694,4688479,4629662
4421954,4174677,3868797,4576290,3839109,3627028,4968325,4572217 4796977,4351540,4240513,4359694,5312243,5095747,4731853,4451949 4793778,4221190,3616947,4421218,4260660,4280933,4367503,4932993 3950935,4355061,4002111,4231772,4469711,4580831,4968097,5011561
4548975,4463140,4139663,5192527,4302555,4626881,4241291,5574151 3782290,4911930,4551865,4746191,3718763,5219758,4101008,4481354 3768801,4778124,5170454,4492925,5140942,5076012,3691151,4669910 4386926,5371095,4704998,5476020,4386110,4769960,4350701,4690964
4730531,4188477,4852880,4155081,4341514,4577511,3793850,4531468 4815441,5254078,5213127,5951719,4753843,4367478,4351837,4239704 4456242,4521534,4290898,4207226,4282866,4971254,4980452,4367334 4126408,4669957,4168743,4086261,4177095,4426601,4592954,3936835
4354139,4072750,4521364,4508712,4385442,5374764,4582398,4295752 4728218,3780069,4450156,4707195,4581880,4831248,3816946,4909389 4138431,4421779,3905950,4357222,4161378,5465817,5193943,4349825 3981724,3583486,4276366,3962639,4545511,4581496,4687883,4628059
3717905,4521321,3550581,5095782,4050065,3466505,4316182,4422566 5094379,3889939,4750877,4261767,4285042,4370258,4752254,4836127 4241552,4014875,4410329,4195576,4012771,4836195,4352885,4010505 4750326,4365333,4648310,4104872,4047218,4632790,4201055,4577549
5073161,4071854,4967395,4684786,4679131,4429382,4053710,4160330 4108718,5186297,5093678,4182573,3608107,5116283,4091691,4939058 5457510,4216600,4844543,4048143,3597572,4962360,4883655,4165684 4142921,5146082,4481766,4622770,4189546,4416022,4299869,5098286
4850858,4738464,4028582,3699309,5068471,4385233,4922992,4474862 5568228,4755502,4923537,4457783,5123263,4073778,4471542,4211848 4979358,4879899,4838006,4422823,3919812,4434889,4474781,4022378 4106913,3988856,4483029,4891429,4546117,3799697,3452211,4967880
3184473,4277350,4480801,4621637,4462499,5090728,3847417,4636700 4315009,3704112,4196569,3822114,5216106,4442906,4100197,4257596 4327102,5577077,4510186,4890022,4553967,3799661,3995031,4563140 4106166,4168803,4360760,3749755,4153001,4920537,4830311,4809159
4218501,3964704,5218717,4541378,3578433,4526724,4539348,4102910 4203122,4694727,5408005,4670521,4817150,4055611,4801607,4334155 4438645,4200150,4346576,4757035,4145891,3651307,4594713,4509795 4148233,4091221,4993224,4663565,5046730,4060952,4839336,5156033
4068721,3815538,3840551,4367724,4722286,4552268,4108140,4264613 4212440,5404176,4775834,5084375,4337250,4886858,4407283,4410011 5098346,3826023,4299765,4418777,4502436,3990478,4387077,4523760 4264663,3947994,4239839,4549347,4924258,3562806,3948994,4418355
4733666,4097396,4267149,4349395,3556000,3983620,4874224,4474278 4868665,4046861,3596330,4263065,4606526,4565597,4795273,4547211 5296820,4880044,4914430,3548781,4335176,4333379,5080048,4272328 5459508,3874790,4254731,4374936,3899050,4350791,4533825,4560642
5328632,4186042,5093572,4429861,4585299,3495408,4226152,4453509 4464365,4332790,3661928,4819598,4055243,4124935,3676431,4338377 3917494,4008946,4037309,4904425,5178398,4669380,4207190,4282978 4676034,4236632,4444973,4553797,4290888,4270434,4373104,5218164
3739729,4653924,4405043,4658193,4345707,3952489,4605793,4305633 4666064,4195344,4238106,4761419,4956279,4902264,4584978,4817332 4513782,4609201,4708856,4413669,4365624,4458538,4632973,5049853 4875295,4348699,4510048,4812190,3859631,4816541,4892551,4774627
5110241,4698488,4610578,4641933,4294687,5378826,4290925,4889446 4147652,4191786,4286014,5150715,4501026,4741052,3744137,4735306 4969593,3932960,4400628,4393883,4552103,4047571,4103208,4383139 4141841,4600295,5257767,4309077,4359341,4674190,4184706,4177519
4627236,4405624,4185885,3851370,4865218,4366254,4264780,4823306 4471048,4172954,4175874,4991017,4053471,4515986,4606052,4581783 4755207,4035860,3868169,4544947,4270082,4926363,4410443,4803283 4456840,3987587,3984078,4330858,4824600,3842402,4146057,3662898
4215578,5198446,4158586,4544913,4235669,5264175,4033515,3771211 5227403,3404770,5309041,3875070,4588247,4686424,4624631,4621105 4412165,3863624,5021689,4692500,5465564,4561824,5091063,4680696 4683009,4898504,3944775,4536283,4885158,4229684,3886990,4530526
4750567,4847900,3507439,4618478,4140919,4166342,4208880,4717642 4137097,4582685,3852776,4951284,5387328,4650239,3914116,5230821 4234857,4532190,4076497,3811735,4251626,4958678,4128278,5099646 5077657,3690278,4890007,3579093,3919204,4868385,4570633,3746200
4556696,4513028,5074423,4771966,4711758,4580976,4681649,4622736 3739381,3907164,4366444,4357337,4492588,4460795,4149719,3938295 4141532,5337122,4123308,4018732,4380782,4579174,4890532,3652377 3429352,4522077,4458207,4097253,4871321,4642845,4218858,3883380
4725811,4751440,4909572,5248379,3831210,4028143,4374344,3865250 4851958,3651712,4306300,4874688,3687052,3993706,4993308,4919522 4766015,4729090,4395111,3660097,4406935,5397704,4332554,4273630 3880769,4670023,5133233,4286348,4939084,3986012,5255417,4962823
4790588,3805146,4076302,5462889,4750338,4225079,4230036,5137295 4302274,4462302,4449349,4679804,4886857,4147556,4848544,4402389 4590296,4691771,3924325,3714867,4284136,4674265,4803395,4933465 4267704,5232234,4359644,4693571,5129100,4749668,4329096,4483297
5449516,5387496,5639306,4073129,3841981,4393753,3735569,4060479 3674366,4807230,5241228,3982087,4436994,4425903,4347293,4867201 3836360,4637142,4407978,4921340,4898226,5020100,4765294,4655647 4099726,3485145,3770283,4089223,4640661,4545937,4538700,3870618
4008620,4750657,4779980,4109867,4457395,5015160,4946618,3721705 4251569,4000828,3999162,4017722,4115245,4229416,4860059,3769511 3785133,3803535,4187483,4862019,4670953,5109881,5090278,4692907 4767218,4323688,4554359,3808618,4678966,3873164,4247398,3810613
4590366,4308751,4637821,4690545,4144854,4719664,4981748,4714866 3831038,4362925,4006761,3839718,4939843,4252809,4231030,4263599 4502727,4782687,4660142,4415910,4497183,5128570,4189432,4679775 4460315,3858915,4348035,4129422,4030457,3983207,4746573,4978309
4666951,4585152,4694461,3913649,4065107,4017567,4668227,4795390 5111384,4075093,4977040,4610792,4927874,4514981,4332815,3504949 4704357,4676651,5036885,4339480,4466163,4356293,4525684,4527177 4536074,4282197,4588125,4260038,4086149,4140774,4804925,4525060
4545605,5086466,4807508,4608070,5067423,4287826,3952904,4024379 4789922,4937922,3750972,4728359,4777974,4108762,4600673,4889370 4088545,4285300,4558279,4636828,3875587,4236409,3920760,3805210 4500177,4005274,4513835,5161904,4448330,3766064,5168215,4242215
5335392,4311701,4798733,5377919,3987803,4753447,4548702,4799480 4183890,4823789,4436303,4006773,4036624,4436270,3879353,4917747 4658353,3885536,4306898,4139740,4022165,4005390,4318928,4598386 4525521,4422364,4742311,4472138,5220495,4835156,4338251,4349841
4527820,4467146,4126177,3900647,3651438,4025104,4100005,3868832 4443920,4478902,4340915,3949082,4395729,4284768,4879508,3631614 4978797,4715009,3993810,5069528,4436543,4464889,4372363,5001739 4397499,3550605,4991636,4784739,4003013,4483110,3628448,4731995
3578728,4155512,4327421,3749020,3849213,4755473,3701605,4310564 4396835,3484677,4537568,4548519,3716747,4525001,4396334,4647503 5146804,4390652,4221889,4664754,4339374,4527452,5040296,4506820 4576674,4539199,4546788,4578245,4180696,3796883,4287465,5266600
4135279,4554622,4575128,4809221,4938138,4329161,3590235,4992758 4610444,4014327,4389982,4802667,4660897,4195564,5009892,3294017 4398533,4662759,5247011,4355033,4987241,4854753,4581293,4739048 3998232,4623219,4251822,3808071,4454618,3678910,4623508,4628134
4980384,4665751,5019158,4755683,4498525,4374659,4732919,4721815 4592413,4198534,5097941,4045011,4443608,4301269,3511086,5568579 4305132,4181313,4728495,4848609,4233315,5044883,3868761,4574784 3749803,4353463,4654624,3679996,4787823,3937018,4846087,5036134
4095010,5145187,3978667,4101614,3810037,4801183,4250042,4486093 4643354,4319551,4886232,3864992,4634128,4484093,5024808,5211946 3629904,4396786,5413210,4317013,4297641,3790894,4722848,4944259 4328053,4385699,4723131,4885549,5072371,3959580,4339342,4220596
4901335,4943437,5002609,4625408,4206388,4154030,4709830,4182906 3844344,4503160,3981069,4437298,4836853,4469298,4322910,4435822 5151866,4569991,4829086,5070620,5122206,3890165,4180753,4710020 4470085,4730441,4289383,4890345,4043919,4501660,4965533,4886441
3717617,4548061,4713724,4061094,5241753,4322580,4790109,5085142 4520966,4064302,3839409,4460781,4820992,4474364,4303366,4264715 4009726,4315328,4408720,3674376,5073686,5143996,4726387,3574928 4041700,5127791,3972483,3754467,3710699,5263686,4270621,5278691
4869347,4704323,4448905,4772794,5051608,4913385,3915752,4566828 5136285,3988494,4134548,4698522,4048573,4703488,5233001,5086535 4470213,5119377,4064684,3960807,4694798,5180313,4246334,3636749 4216600,4904656,4419269,4126133,5083880,4624202,3582156,3975206
4555642,3835087,4878685,3993225,4942208,5332616,4172956,4675309 4022293,4608446,4659879,4069504,4177862,4757148,4103624,4943546 3910470,4160195,4567570,4699497,4944961,4435194,4308155,4128074 4572961,3918441,4879830,4562180,4782520,4406912,4333749,3677463
4143775,4308747,4715299,5244747,4036882,4401290,4486162,3856197 4839866,4502042,3979884,4673054,4174386,4164139,5151410,4990683 4366901,3553920,4161509,5223432,4278856,4372534,5015060,4739607 4424061,4224044,4267417,4338888,4842566,4418021,4125945,3554425
5385175,4839712,4040789,4492441,5167356,3829218,4835658,4564647 3921793,4347428,4714255,4950851,3922657,3864805,4356046,4831519 3896474,4628484,4296452,3906334,5249748,4201180,4922540,4421996 4538293,4749486,4645141,4443422,4107553,4851682,4438492,4742548
4674550,3765397,4399286,4609724,4656556,3930741,4835078,4333322 3632556,3842963,4012653,4361553,4739608,3523429,4100821,3355980 4024748,4039922,4544642,4585470,5009114,4166500,5001271,5137276 3608286,4802505,3873473,5406463,4472145,3851964,4079089,5120090
3542590,4451768,4345662,3911795,4154808,4186494,4588328,3742766 4638466,4390024,5002819,4408663,4197236,4653012,3859165,3603710 4044594,3761172,4145696,3988929,4782204,4157399,4557987,4921082 5095883,4534114,4811138,5033396,4226951,5252433,5012572,5199174
4429847,4474767,4897324,4430502,4677809,4701377,5045088,3552029 4681010,3793182,4981711,3708922,4850322,4242619,4266485,4214442 4379619,4411063,4377171,4617007,5495742,4530695,3823204,4652584 4273443,4498383,4693363,3990584,5014508,4232037,4147579,3882280
4723040,4731306,5090769,3856729,4404548,4783283,4679890,3851120 3726898,3856655,4620729,5011449,4440835,4438131,5302786,4194614 4475708,4556721,3863104,4422212,4010758,4412593,4444063,4757841 4670453,3776913,4196736,4847853,4116317,4092756,4563654,3761405
3912618,4744292,4653961,4266235,3869388,4171552,4201757,4729131 4820769,4545999,4198674,5035890,4176973,4564492,4073315,4520799 4720511,4090493,3542472,4026844,3643115,4783293,4801338,4896519 3616753,4491119,4540456,4474681,4399301,4971095,4271557,3886113
4122208,5054897,4693739,4632715,4891199,4409400,4932532,4045108 5355731,4396787,4737030,5262046,4394007,4864875,4406237,4240433 4075309,4579722,4153726,4070890,4218392,3870560,4550590,5287916 4084298,4612346,3563883,3808177,4168813,5086536,4142124,4587355
4207596,4789412,4275425,4758640,4021694,4742674,3660958,4903373 4676428,4551452,4730523,4604266,4854562,5360210,3966345,3783855 4796161,3751622,4421564,5021855,4228370,5384025,4893620,4741677 4066107,5395018,4688214,3860200,4672536,4859694,4587393,4882550
4333821,3771326,4835276,3992509,5237214,5025156,4162905,4174746 3641868,4533112,4745964,4576709,4434245,4092330,4401422,4502254 4859073,4452808,4060373,4495253,4087528,4754041,4596790,3727448 4981267,3874597,4863183,3681718,4599643,5373412,5226966,4223528
4801725,4402146,4443739,5260574,4520321,3944679,4201775,4425256 4025221,4016362,4488071,4580792,4696244,3826260,3936124,3651335 4417456,4782329,4449432,3733964,4696049,4284205,4667127,4272753 4208825,4055736,4944467,4438343,3648050,4966110,5013470,4028565
4795553,4258847,4686218,5065081,4295368,4212090,4128527,4957088 4172079,4574310,4424501,4241672,3744524,4385877,4647349,3988327 4411370,3815493,5205117,4391857,4851919,4111195,4403635,4184942 4283497,4719890,4669500,4205479,4160330,4157564,4703108,3796758
3999655,3946341,4527613,4054715,4531459,4732340,4430033,3383887 4409151,4587783,4091268,4181199,3525582,3883471,5317909,4581205 4263911,5014043,5127274,4574374,4256024,4152893,4435351,4977977 4451483,4354909,4624871,3872759,3667349,4678802,4584426,4561311
4420897,4263619,3957415,4821255,4156019,5130132,3851977,5283325 4340978,4704233,5069146,4381499,4387022,4522218,5158759,4185395 4484040,3884493,4369809,3718202,4423676,4182265,5013356,4798121 4213629,4645537,4588423,4457702,4189208,5110672,4411097,4459696
4804169,4149956,3901529,4529115,4219424,4874880,5214841,4946679 4581873,4658749,4113845,4909499,4584539,4110546,4728657,4323733 3710072,4743343,5148412,5227451,3987283,4603054,3794187,4439646 4195742,3955564,4726075,4430352,4523678,3911637,4231577,3789891
4024239,4275733,4169720,4435347,3849488,4139052,4232147,4732503 4720601,4387750,4303148,3635039,4587370,3935834,4807303,4116971 4843327,5073628,4942844,4439323,4423677,4422826,4285397,4962279 4788622,4418864,4414879,4611206,5034954,4212333,4281701,5051207
4359894,4052452,4505690,3945579,4215722,4656205,4827235,4356053 4546081,5000049,4071942,3520900,5150603,4431418,3949533,4646306 4067353,4084991,4427825,4910572,3660132,4880216,4386632,5091054 5137414,4355902,4650936,5055859,4616480,4404888,4340267,5073279
4013187,4388353,3999650,4847525,4733754,4043946,4236326,4239353 5306539,4557321,3819594,4239075,3578423,4526708,4605334,5488151 4525918,3843101,4034844,5257796,4760497,4763276,3604983,4222836 4134312,4935318,4909447,4964981,4012581,3977629,5414660,4614401
4101304,4859066,4965613,4984229,4083032,4462470,4412569,4522010 5112743,4029773,5037739,4331089,4494269,4216065,4033549,4654688 3715613,3986812,4714915,3924552,3856315,3904783,3742845,4534851 5037145,4535349,4407473,4393316,4477751,4625095,4646700,4555538
4263063,4551495,4079133,3931761,5065466,4501590,4813228,4348647 4353919,5094231,4016875,3927129,4730674,3826562,4565829,4546640 4927500,3971643,4752070,4744016,5093285,4166208,4911289,4052526 3925173,5081724,4988016,4428034,4947587,4812374,4715706,4168444
4979573,4006748,4672574,4792659,4156894,3950530,4292509,4282905 4892081,4330990,4195706,3602951,4108616,3645646,4285795,4244074 4164801,5010554,3978488,4333788,4807669,5296361,4521559,4354522 3914075,4376934,4729559,4833776,5023911,4580535,4244925,4597693
4720269,4319909,4553781,4626299,4200405,4179577,4745665,4579652 4336094,4211628,4497805,4417932,4747520,4718722,4412990,3977669 3926240,3980842,4529180,5088970,4513601,4333187,3703438,4984933 4899360,5034012,4118191,4465255,4868406,4650388,4219372,4212835
4422472,4821531,3952073,5308566,4130339,4671734,4342282,4964712 5396262,5066711,3719617,4653822,4370930,4930710,4873224,3812993 4101287,4688430,4528902,5125368,4906335,5213231,3606394,3953639 4250459,3485647,4171349,3605408,4533597,4068427,4923021,5090762
5253407,3442736,4311605,4619957,4615812,4603651,3975149,4886870 3768570,4180448,4725698,4579602,4273152,5199421,3886696,5042206 4627385,5188432,4077464,4933070,4640177,5334306,4104461,4774768 3877748,4564069,4623259,3934674,4404740,4508026,4457222,4358799
4042533,5071624,4554833,4798769,3913037,3951672,4129850,4534280 5149741,4104276,4389542,3919195,4089375,4181598,4978222,3974850 4199663,4797160,4310405,4131409,4506956,4500076,4321733,3958851 3854158,4740245,4775836,5147378,3965585,4530067,4777236,4111374
5180275,3574305,4379185,3749077,4557831,4530197,4197118,4017158 4795643,5056650,4089356,4488739,4261141,4692178,4655568,4996527 4355835,4332390,3733586,3765102,3907643,4642525,4241786,4356777 4981144,4993117,4360633,3659400,4224984,4204249,4791853,4041900
4944665,4354483,4976603,4044917,5182195,4719792,4846132,3681805 5118883,4791285,4651821,3866346,4605989,4837576,3941444,3841364 4258443,4458115,3488353,3954386,4479019,4049669,4349383,4521640 3955828,5098918,4504158,4473314,4534103,4175001,4355239,4642958
4822093,4103917,4831688,3516881,4877199,4598740,4223587,4965839 3666223,4743045,5089917,3789873,5207016,4643719,4800751,4449074 4253032,4078950,4896722,4194834,4575349,3714254,5053462,4565591 4647691,4289915,4291438,4438216,4350308,4304273,4785261,4287156
4009059,4640068,4284225,3726488,4296432,4428196,4081862,3784023 3915331,4346616,4261393,4258149,4011948,5358143,4256177,4691737 4278754,4380753,4997776,4951981,4182658,4416028,4973470,3711477 4318334,5204445,4716005,4323000,4181815,3487902,4373048,4087739
4668487,4439510,3896073,4517318,4043959,3725555,4752352,4405444 3706789,3838687,3535941,3926408,4365528,4064438,3406281,4408183 4321611,5079954,4302578,4735513,4463651,4536581,4667891,4271350 4415329,4852365,3826460,4352828,4718594,3939410,3799896,4582783
4714094,5252466,4876270,4782676,4892056,4490784,4740472,4848166 4993181,5127668,3574351,4369225,4823890,4982902,4464029,4978437 3848627,3857608,4947334,4976913,4242721,4675901,4134453,5525325 4826633,4205555,5013912,4492569,4291886,3932781,5359333,4598480
5359512,3787520,4328841,3845222,4435730,4477662,4838313,3897436 4792685,4627207,4578171,4714554,3742493,3626554,4471581,4611429 3783838,3981807,3950779,4606437,4077070,4511951,4540436,3880485 4145971,3834492,4975478,4252226,4254910,4526586,4684587,4500538
4304537,4542127,3869838,4641515,4223128,4361690,3814191,3830241 4336688,4262545,4315916,4939725,4588635,4566217,3806576,4398774 4223989,4801001,3737085,4708815,4425762,3922467,4003184,4455989 4941798,4783412,3590825,3878700,4112279,4012846,4708477,5192288
4931815,4203271,4466785,4786314,3886295,3984805,4427983,4618942 3797766,4397901,5500839,4133890,4907920,4472831,3972393,4055409 4562096,4086501,4107459,3791766,4311048,4192598,4740225,4333966 4487349,3983003,4110241,3669050,4570175,3774799,4200677,4278365
4858009,5204534,4385083,4580574,5012906,5035669,3998990,3442424 3383301,4519343,5117839,4874878,3711921,4633881,4941488,3915221 3867607,3861336,4696714,4282362,4268730,4403083,3494555,4819576 4738123,3675509,4740197,4271791,3578519,4095377,4283310,4390866
4445557,4248650,4502268,4243543,4335943,4252175,4606350,4555523 4417006,5102804,4972334,4348909,4485328,3922892,4277840,5240255 4187563,5159308,4585829,4699247,4283880,4018593,4159530,5040048 4544653,3714737,3846608,4890992,4737144,4929149,3977371,5290567
4350767,4507093,3791304,4144058,4420452,3899184,4237891,4416002 4845180,4695155,4202668,3806844,4222200,3948708,3749752,4335628 3905560,4071016,4784143,4903288,3888056,4390630,4480637,4079882 3553154,4399313,5163102,4851771,4800432,3508863,4645679,4905105
5487462,3973449,3716611,4042948,4333024,4069045,4906857,3906737 4548285,4676345,4663049,4227706,4392412,4291127,3917709,4230637 4184983,4455308,4879703,4258707,4569974,4084469,4593202,4041867 4593882,4058413,4091676,4188951,3653596,4501330,4655114,4582590
4240941,4838485,4533215,4633668,4161963,3870955,4090755,4414155 4545953,4478457,4759803,4651438,4557064,4324822,4442346,4714719 4052690,3890913,5201794,4378614,3686990,4654978,3823837,4487989 4327619,4086757,4491213,4917650,4915248,4740118,4043559,4057009
4397412,4407664,5091146,4865429,4795139,4205256,4521302,4358706 4329700,4919712,4302441,4537816,4376122,4434784,3866908,4160833 4202985,3705472,5139255,4436040,4370990,3821240,4015402,4257654 4222628,4229960,4274942,4061505,4045157,4788639,4579684,3950086
4569096,4175174,4676447,4286939,4761043,4547977,5226298,4826149 4409145,4478053,4724274,4774796,4575311,5184583,4344445,4214965 4246067,4465881,4580180,4308382,4235424,4510450,3912253,4821274 4971347,4240122,4447008,4379446,4123363,4008683,3883071,4974623
4044026,4802456,5284110,4338591,4334342,4459748,4213589,4555178 4209958,4007441,4143799,4509002,4574809,4762057,5026907,4667614 4330714,4721981,4436417,4446862,4094486,4465253,4438387,4359607 4273906,5199019,4320314,4959863,4134726,4491590,4629110,3738626
4173396,3865286,3718189,4529000,4779878,4410495,4169179,3697781 3787537,4993395,3695073,4378386,3695692,4423815,4725301,5183356 4233545,4432797,4069038,4935130,4488100,4050736,4235722,5014931 4745500,4537127,4246218,3608238,4468924,4974962,4472927,4599357
4258878,3814469,5258406,4715464,4992235,4105410,4403592,4585538 4243073,4909909,4336062,5555617,4319014,3854203,4338662,4920797 4148762,4010733,4600862,3934756,4813509,4146056,4814236,4720850 4929684,3960901,4360375,4259530,4057507,4354958,4041969,3779841
4963480,3768801,4415660,4045750,4524039,4850168,4642585,3991295 4545353,4713283,4298530,4358019,4261184,4335812,4280611,3862568 3503554,4789282,5063021,5159130,4364676,3632426,4794212,3970146 4697412,5192832,3893587,3337290,4785317,4425604,4589391,5258794
4700073,4900598,4532704,4201375,4999820,4420059,4279181,4790254 3958397,4722983,4026579,4587066,4603280,4006966,3985288,3981237 3484556,4699928,3932851,4117945,4828247,4033198,4325823,3794338 4965503,4836771,4736593,4180590,4475346,4947089,4255841,4784886
4999995,4495551,4702818,4932862,3818088,4423016,4817526,4097299 4701031,4951566,4935702,3850195,3746318,4185123,3428078,4966366 4811288,4660930,5427295,4459257,4365118,4454022,4434720,4630473 4614331,4297974,4093811,3911342,4649979,4308305,4040176,3787910
4051252,3503057,4104767,3880491,4636330,4480601,4080274,4446678 5678821,3975102,3968025,4890681,3716268,4419926,4540649,4209102 3328604,4706228,4434703,3820726,5167418,4987107,4177935,4549238 4293406,3674503,4493611,4419491,4233735,3538670,4316010,4597324
4008659,5357485,3586399,4834535,4761243,4771064,4606033,4406766 4788822,5029577,5332000,4641601,5018510,4802882,4681443,4300687 4409655,4806596,4344491,4136764,4616192,3560651,4787393,4403445 4538362,4370104,4867764,3946720,4667763,5048539,4267594,4214815
4498206,4052769,4412830,4238251,4874189,3855528,3864976,4429143 4828394,4046458,5093146,4553345,4488875,4621584,4297712,4041744 4762494,4560621,3505580,3942403,4767960,3869588,4259586,3983426 4216495,3915507,4634214,5425934,4841785,4126424,4689923,4677012
3937432,3747075,4494053,4359651,3832739,5094289,4531391,4776817 4844415,4471725,4120232,4411022,4476321,5068485,4423078,3548676 4640658,4343961,4511290,4463827,5215253,4806859,5039644,4399158 4388680,4989819,4659645,4270522,4881165,4793672,4898215,4926730
4548806,3989320,4355274,4227104,3911740,4413315,3941118,4395525 3860586,5748668,4075661,4722232,4728196,4918501,3868138,4525069 4278344,4098030,4745728,4322463,4369783,5015074,3943517,4699563 3847594,5051945,4645177,4607262,4523958,4370696,4290044,4240583
4163878,4925984,3741617,5209661,4293074,4900467,4617735,4327048 4216671,4791769,3648726,4627613,4463071,4620543,4520878,4316230 4461937,4776640,4763967,5109191,4064119,4459156,4082471,4496587 4627425,4500249,4256735,4004918,4867406,4850129,4549748,4207751
4662971,4321710,3915483,3505813,4973276,4527729,4275783,3843222 4846923,4643804,4800040,3778034,4036518,4993546,4264179,4510292 4461354,4553146,4259085,4847077,4786450,4935594,4421028,4040951 4071929,4504647,4715106,5251160,4143204,4720900,4780344,4309663
4020492,4533451,4432521,3687626,4957864,5101110,4702842,3501020 3549399,4244286,4102300,4635120,4641208,3846034,4230168,4403692 4815597,4807341,4735215,3720618,4853431,3978053,3449122,3917667 4475652,3953411,3952452,5174972,4354955,4506799,4574847,4320953
4292486,4691934,4689214,5345623,4327284,4019502,4257450,4158461 4183293,4851934,4334794,4753539,3971553,4366240,4745259,5143603 4164545,4028489,4148461,4735602,4946126,4517686,4932479,4416713 3527248,4538403,5492242,4778879,4084250,4527189,4313106,4834336
4218950,4393919,5288379,4208262,4235928,4695082,3770093,3963824 4463856,4649820,4743735,5116668,4483795,3713704,4471090,4184365 3538977,3343775,4683308,4368907,4286555,5061617,3791474,5020862 4657395,4838272,3925473,5008991,4546307,4002889,4403108,3655334
5313008,4426443,4532721,3325277,4804784,3794968,4257171,4550672 5420668,3735675,3651724,4377212,4040913,4161684,4488224,4193203 3579905,4885347,4808485,4511260,4315926,3726207,4127233,4304625 4388868,4421204,3772046,4094977,5078687,4666565,3940444,4371934
4993597,4554167,3533588,4054572,4991787,4542237,4320631,4899371 4142964,4459537,4214842,4647939,3937238,4879776,4619342,3828384 4134356,3752080,4110551,3443902,4623625,5098977,4115389,5232499 3728243,4316329,3887868,4478674,4821058,3763532,4425910,3912382
3707963,3984470,4070282,3941272,4312295,4928818,5033951,4853380 4473512,4183482,3841761,4045195,4486443,3911486,4060250,5099282 4847130,5056778,4666316,3732686,4166781,4741234,5496910,4671205 5076285,3762731,4573642,4296077,3683071,4849186,4006270,4313246
4290471,4119134,4567491,5199547,3861166,3991657,3960320,4530902 4175878,4694791,4355597,4443624,4535501,4627622,4083189,4925585 4850717,4810264,4751320,4567145,5124514,4871389,4742507,4136937 4014987,3784784,3994086,5053856,5247145,4082881,4941127,3934476
4584939,4798157,3590070,4656849,4960429,4620813,3635898,4714486 4736825,3999043,4236921,3578997,4426636,4635725,3729372,3809735 4773706,5496272,3512398,4774872,4491202,4695794,4731129,3975633 4174334,5212812,4693638,3986420,4232117,4611892,4375967,4017671
4479220,4658373,4217737,4888895,3722755,4431769,4169110,4685593 4503042,3800228,4006765,4634796,3631680,4983915,4330259,3749080 5042801,5327505,4970624,4592539,4526300,3955517,3912290,4241061 3958326,4753253,5144413,4246277,4880503,5043664,5235258,4377905
4324854,4312154,4632474,3770643,5030287,3550382,4491785,4803471 4716555,4449559,4693152,4340226,4074078,4651219,3451579,4598198 3578749,4078150,5597960,4885320,4752317,3955169,3593233,4695180 5104584,3919765,4780205,4289917,5000551,4433043,4718946,3134376
4058914,3953085,4480396,3797076,4970875,5231403,3915476,4988851 4482755,4940557,4322983,4621502,3596378,4321299,4007250,4573257 4239687,4761029,4295585,4181689,5413587,4825635,3291596,4193121 4389140,4476918,3777180,4708840,3770754,4027519,3919597,5044426
5155807,4641477,4291239,4445822,4455775,4269329,4743432,4940455 3944661,3878321,5077905,4314950,4397427,4716224,4434177,4238011 4195297,4263019,4473369,4146377,5205451,4325472,4041396,3961238 5474378,4335281,4097259,4519204,4765499,3954649,4587477,4914656
4608231,4514915,4351913,4604598,4472098,4734253,5099304,3886769 4556921,4382419,4341099,4577621,5283496,3795605,3570183,4723728 4044709,4349930,4321576,3932153,4963154,4254623,4449224,3572767 4790565,5224681,4789366,4046399,4442009,4216482,4892250,4133497
4557471,4882438,4756319,4646031,4187544,4522750,3971699,4998593 4474970,4466695,4191662,4245179,3759740,4508782,4282915,4604294 4903432,4785314,4374592,4735941,4016916,4477597,4393988,3689013 3478919,3983013,5070344,4253709,4871960,3858590,4463175,4523597
3693968,3983276,4231463,4501773,4573474,4726072,4696861,4680085 4252733,4691755,3989701,4125216,4077495,4413537,4593072,4569021 4557978,4378491,4466142,4508908,3983196,4765443,4467685,4774125 4838555,4288279,4210876,4582344,4057359,4017776,4553196,4511105
3975616,4455539,5404439,4193164,5158733,4034495,3860228,4492379 5168591,4511304,4432225,4134426,4076416,5238573,4501284,4182936 3928508,4841930,3867508,4914515,4023052,4295662,4419156,4464922 3740520,4271946,4591842,4053423,5256589,3976546,3752141,5141993
4445569,4183856,4555624,4227954,4676316,4739253,4014701,4299505 4298999,4231942,4435587,4297985,3896469,4186387,4446058,4955346 3577491,3935586,3974716,4585397,4566397,4731116,4534692,4661199 4273207,4786844,4835240,4717203,3955693,4689710,5189971,4352331
4426349,4074240,4953593,4288993,4410374,4552427,3655244,4209870 3911667,4092392,4134318,4229467,4949575,4866271,4333631,4126637 4749271,3855285,4752861,3831698,4524694,4653832,4550827,5017587 4506665,4305145,4240481,5054904,5009690,4404986,4919032,3702960
4072727,4574984,5030356,4211958,4808427,5131219,4373218,5195104 5265278,4693161,4480699,4264582,3890945,4642290,4216666,4773378 4716613,4132094,5388875,4437761,4169802,4680342,4605534,5218684 4174673,4126707,4027057,4117127,4515311,4139315,3149495,4694819
4436916,4622589,4392088,4528828,4871088,5303424,3776279,4640846 4001909,4066011,3621030,3939295,5281945,4250882,3592087,4683520 4423315,5058279,3976608,4713477,3992368,4748074,4534086,4027208 4936652,4471707,3814823,3718790,3283393,4268055,5063888,4627341
5587476,5263907,3561997,4740011,4525268,4267459,3725196,4626818 4275355,4397514,3838411,3753520,4413941,4237464,4947214,4730311 4123210,4754937,5209662,3858332,5188001,4270286,4263644,3871981 4520660,4910377,4540928,4144107,3852641,3753778,3943251,4277710
4857575,4046966,4233825,3940862,4585206,4133115,4130012,3465493 3947604,4710340,4386611,4151122,4134510,4202615,4379911,4484096 4848594,4527734,4359723,4426716,4366396,4259135,4358161,4649683 4245288,4071773,4723204,5068941,4666726,3917350,4600174,4134971
4661465,4002192,4506308,3908759,3985963,4131348,4313560,4834181 4336341,4094714,4377265,4092719,4229264,4180346,4009677,4465111 4552755,5074708,4187000,4063814,4543910,4791350,4358285,4155131 4750278,4520177,5289276,4363649,3801852,5316098,3790369,4734673
4874818,4765417,4382509,4745392,4058946,4415102,5097857,4372989 4019548,4519517,4233489,4600633,4986212,4663592,4819498,4543199 4215151,4548066,4670151,4713283,4752041,4674211,4226682,4412479 4722257,4095148,4373478,3877204,4884841,4077194,4279254,4553035
4127486,3784535,4542946,4831741,4393611,5099653,3757644,4322357 4606825,4939282,5476243,4391368,4263552,5009115,3674915,5423393 3820134,4528252,4162276,4119514,4339757,4511014,4407989,4065514 4221505,5165997,4644923,4208097,3958342,4807689,5267910,5068436
3719909,4734640,4120882,4809831,4817005,4606772,3872786,4014547 4583415,4691776,4933220,3985432,5046391,5007323,3881303,4552149 4977823,5544053,4467903,4277133,4594905,5254202,4700805,4166295 4562057,4742349,4120206,3650915,4570395,5141953,4945011,3884677
4223898,5080850,4798387,4481197,4473425,5107676,4594092,4712451 4374176,4736858,4982768,5213798,5004751,4251982,4100888,4392387 4438098,4483516,4422069,3905567,4483251,4804470,3595317,5199921 3742006,4261349,4764876,4948248,4435063,5024082,3634210,4000991
4345865,3648377,4257598,3970280,5176201,4501585,5073943,3651621 5621223,4059363,3992641,4231018,4967447,4749845,4633783,4796395 4423555,4823146,4483552,4513502,4197828,4916957,4919810,4475730 5141959,5483914,4742396,4535961,4392837,3981010,4315099,5002588
4857904,4233336,4476892,4552504,4811680,4695140,4608102,5022012 4282392,4404555,4186954,3525492,3430306,4159775,5102240,4590441 3815291,3849684,4356698,4198513,4117095,3991935,3736822,4834435 4840937,4143076,4769089,4523018,4264926,5134167,3625706,4204249
4960619,5132838,3930548,4349443,3745752,4645795,3950194,4379246 3958043,4339423,4958547,4359346,4639307,4785381,4366364,4344092 4305075,4287392,4137348,4639917,4717510,4386934,4148564,4651276 4271651,4368149,4905058,4474727,3634448,4527650,4387078,5300859
4582772,4238675,4616940,3951608,4701507,4992908,4257868,5150932 5052010,3679765,3711317,4478630,4643229,3950530,3617373,4419144 4834922,3809599,4169236,4552236,3478168,3765611,4182961,4482625 4366402,4623110,5266205,4828682,3812933,4299056,4717620,4226566
4564463,4138195,4864826,5522531,4835362,4222089,4094587,3862005 4774083,3777632,4994662,4697594,4339651,4409137,4528202,4627177 3750891,4758097,4403997,3836335,3437461,4440531,4327757,4518277 3795793,3634994,4925985,4150429,4300037,4003478,4086593,4578710
4453788,4773517,3707307,4163995,4053043,4288113,4893315,3920827 4833518,4577707,3789565,4537845,5225846,4652792,4394460,4798361 4247468,4840669,3472853,4368167,4517388,3767085,4010539,4346799 4069788,4244170,5043584,3564515,4180049,4278542,4587469,5309538
4194743,4832595,4963893,4211225,3726325,3634916,4731835,4826751 3927938,4575484,3992181,5167185,3802722,4226162,5182951,4467513 5090700,4530644,3875450,4651431,3527872,4729812,4146332,4330474 3726630,3904671,3566506,4557668,4338415,4004845,4694331,4607687
4130572,4150291,4219578,4288178,3538360,3784133,3839845,3545335 4959239,4713457,4315023,4719816,4337334,4323921,4519689,4361366 4161207,4291088,4163832,3498805,3893138,3812363,4096764,4150166 4087137,4310612,4750758,4598360,4406092,4476152,5273923,4737073
3811457,4886390,4592971,4758380,3838758,4791640,4788285,5141503 4617323,5255460,4899436,4614681,4010236,4075409,4464910,4592298 4460715,4096306,4009415,4646547,4641719,4114529,4521162,3463044 4690136,4023534,4011553,4126952,4690406,3907636,5186597,4568781
3821122,4237942,4204026,4390370,4261754,4480248,3908532,3851877 4454672,4555621,4160822,5214269,5119159,4427425,4243958,4351249 4832307,4366733,4038776,4742052,4915160,4813312,4611044,4253932 4071515,4728954,4636286,4782543,3728773,4947479,4688419,4603992
4273808,4383835,4395147,4369479,4387475,4320707,4487698,4246399 3785300,4901528,4895723,5483008,3827912,3995809,4361687,4661475 4020456,5059898,4368054,4781397,4636426,5082220,4502271,5016549 4374879,4556211,3706060,4106014,4218186,4623164,3931712,4783958
4666968,5039294,5183416,4224977,4543324,5434914,3828991,4477527 4328450,4732760,4292889,3800580,4531406,4548178,4264960,4846165 4502325,5330360,4667901,4073656,3272185,4280654,4132234,4465680 4693969,4273155,4978853,3955884,3959733,4185046,4881302,3441947
5222878,4313987,5402190,3699216,4278545,4643485,3611819,4102507 4331918,3991860,5081083,5531295,4338335,4691480,3939692,4398484 4656041,4977817,4334963,3773099,4637503,4072592,4484317,5100337 4254021,5192680,3548391,4564212,3943237,4156231,5125231,5081138
4067129,3962096,4577835,4702179,4481005,3684867,3486138,4545393 4139481,3812099,3742777,5084744,3300608,3804692,4648915,4039330 4379598,3713813,4487057,4398785,4534959,4732380,5254198,4391862 4782866,4822388,4888598,5212625,4748947,3922569,4089062,5593050
4307357,3694232,4300462,4159619,4734932,4272387,4921948,4504721 4688834,4577296,4365833,3863105,4498331,3892046,4526223,4706577 4359234,4438787,3625129,4666690,3739976,5130881,5058381,4441597 3809871,4899352,4879799,4360305,4401204,4674900,3782104,4415524
4554525,4338132,4700637,4157909,4960780,4003772,4101952,4698475 4961822,4697320,3882879,4343494,4739840,5229208,4756734,4995107 4678290,4898853,4507327,4444887,3946612,4354173,4492057,3819121 4501428,4138427,4538771,4228380,5244949,4532479,3884209,4332149
4880711,4389464,4315150,4958855,4544253,4560062,4793942,4821589 5054382,4249482,4850583,3966440,4479493,4545612,4242783,3840376 4728877,4400892,5200915,4882318,5219128,4331093,5335744,4732051 4500455,4222440,3993101,4810830,4562516,4304511,4911029,5230188
4422101,4326776,3850349,4724763,4730317,4556694,4371557,4200520 4622926,3939231,5189849,3883152,3778251,4225163,3878108,4942299 3760634,4941450,5237357,4875517,4699299,4056175,4412980,3811372 5088554,4578350,4456024,4093572,3867950,4581814,4264451,4293287
4377255,4622601,4359441,4980636,4128259,3939497,5044585,4241248 4023348,4029746,4189820,4460723,4726100,4421006,4900510,4382679 4327730,4761577,3869926,4743690,4202037,4154437,5054650,4447790 4315847,4073216,4326529,4907912,4515246,4442272,4391027,5265918
4429631,3776522,3768394,4902474,3664898,4761916,4313338,4492701 4627144,4915455,4498467,5181367,4657274,4318254,4852744,4716437 5265207,4473176,4174698,3929278,3872567,4612320,4153289,4966626 4323639,4884158,3700734,4657101,4647627,4323446,3484729,5006041
4165482,4373177,4449248,4148690,4330545,4419698,5046091,4712510 5101893,3969993,4336225,4095501,4453719,4354933,4368297,4017814 4341869,4549991,3678079,4149441,4239017,4214118,4084742,4279466 3739885,4213995,4392563,4374578,3703626,5090552,4502507,4055341
4504593,5229025,4298645,5217194,4711454,4741646,4472513,3847847 4456830,4774971,4524525,5447956,4306369,3634368,3904023,4074162 5170090,5118863,4382549,3776078,3973952,4440094,4315038,4129642 4714518,5310934,4352180,4215909,3788753,5637298,4598078,4621141
4383248,5035179,3941613,4584986,4873598,4409372,4331974,3828476 5030192,5099712,4769810,4249691,3941786,4487586,4577534,4077600 3715024,4408312,4328061,3694087,4019109,3954698,4295542,4703847 4605440,4205638,4024929,4977802,4344854,4931843,3943072,4900298
3643799,4766579,4468560,4156587,4487186,4220576,4121526,4542831 4702512,4665763,4556068,3634328,4814301,4032647,4729600,4240099 3950948,4148549,4759217,3513002,4548293,4482024,4825504,5159847 3829798,4773561,4272364,4067816,4612588,4766295,4572391,4795014
4816427,4540126,4671234,5005932,3858981,5043685,3512177,4528089 4031297,4574081,4171843,4582888,4353087,4883085,4522248,3788357 4543736,4509140,4721619,4568827,4726705,4864789,4384309,4153039 4842582,4579270,4476402,4458905,3742788,4730204,4844771,4836856
4205355,4795377,4559081,3561932,4631068,4207415,4293206,4028801 4061047,4355078,3525609,4455292,4110133,4439130,4033147,4864981 4457602,3999658,4593651,4226155,3891255,4991858,4197537,4711818 3857779,5220358,5091177,3482838,4172063,4077092,4343974,3657240
4526985,4042289,4721731,3749702,4611102,4305909,4177240,4083809 3863113,3875118,5325142,4090402,4807412,3863008,4617065,4548864 4603195,5017648,3939236,5137792,4312497,3788246,5089690,4131039 4342584,4647106,4841724,4443344,3574328,3987871,3722995,4126918
4377602,5679724,4950030,3946641,4210154,4073624,4547995,4377660 4842650,4395224,4783392,4910909,3984719,5036551,3861884,3993917 3926655,4154686,4122953,4156513,5007631,4276952,4198624,4230578 3950680,4068089,5707882,4390203,3785382,4986186,4144321,4798117
4762918,5294607,3676573,4334544,4744779,4548543,4044329,4191886 4640124,4578839,4606636,4904662,3894142,4283210,4098631,4049647 4359996,4502935,3233218,4421862,4357948,5127173,4262408,5050685 4632767,4493828,4418113,4224460,4567656,4704367,4983252,4389673
4934171,4592607,4335838,3844347,4716561,4485787,4348255,4634057 4513698,4960938,4579300,4262237,4125855,5537869,3984764,4055885 4662080,4092140,3669900,5431765,3614329,4061112,4471981,4433436 4772996,4205067,4185723,4749617,4379040,4612255,4144150,5168444
4084630,3890994,4017365,4879656,4432884,4535560,4051872,4350351 4708619,3878374,3805531,3434026,3875813,5106889,4185445,4674320 4127373,3628132,4467082,3889611,3960414,3875283,3985214,3937812 4056383,5281265,3818432,4129583,4668610,5341754,4372110,4556413
4350566,4187657,4310702,5643357,4799301,4358796,4669332,4098376 4178878,3674607,4035052,4837810,3566968,4893716,4053748,4346194 4510675,3927022,4583847,4312747,5204038,4294492,5214745,4374474 4507340,4696390,4862264,3806331,5312478,4584413,4320924,4754512
5382248,5181966,4424085,3806774,4718792,5433337,5276583,4006191 4164923,4337823,4565471,4311607,4220259,4917532,3945148,4271750 4160103,4501143,4729604,4234190,4130286,4174884,3850780,4272475 5102073,4245913,5091566,4753728,4551993,3599215,4031534,4238336
4809139,3770300,4527490,4317616,4197754,4123448,4621392,3836478 4889066,5444809,4991487,3704756,4389472,4863645,4332964,4283484 4707796,4586715,4457415,4570109,4173544,3899394,4076697,3898189 4728918,4335696,4305943,4429108,5295546,4512966,3539782,4813272
3452619,4227433,3956920,4799844,4549972,4472678,3752166,4446124 3948576,4266497,5162069,4857182,3757651,4248831,4232074,4880113 4514849,4956720,5329381,4305179,4741600,4173752,3799034,4765034 4399544,4115688,4842106,4702893,4316667,5120574,4190038,4849281
4396724,3869757,3829336,4457296,4264062,3764693,4385505,4455975 4089707,4695457,4276808,4565999,5582480,5244756,4146320,3784947 4123212,4416336,4258742,4990688,4578803,3763503,4350518,3463352 3969069,4450912,4377866,3965282,4846416,5209219,3771049,4368524
4594604,3643436,4945368,3504858,4970609,4598683,4333169,3909196 3503879,3750194,4706466,4624584,3922511,4369034,4288280,5017315 4568469,5149016,5096559,4673536,4369141,4398980,4168686,4149650 4385423,4235292,4296684,4604197,3883838,4771028,4850469,4313578
5060505,5222419,4562799,4681079,4375029,3815666,4545297,4141926 4713730,5021284,4414558,4083769,3993424,4877865,4119820,4987120 4633662,4410585,4837538,4303330,4700023,4121729,4109535,4100384 3839248,5146874,4069521,4224767,4760293,4028196,3811735,4844851
3686330,4184211,5286457,5150638,4509929,4288651,5066012,4592628 4145521,4790630,4182167,3828896,4011170,4033212,4637940,3904638 4990720,3960455,4993107,3791944,4195871,3924395,4509443,3640231 4940802,4441527,4703386,4379139,3608468,4329272,4315837,3878372
4648965,3680740,5214869,4364664,4221586,4672381,4526989,4685571 4458380,4940347,4375706,3927720,4509246,4626390,4265669,4440163 4909759,4824493,5200979,4069558,4507226,4587230,4228410,4268218 3920407,4092883,3590948,4410997,4606458,4534688,4312722,4438863
3801779,4626758,4620537,4502719,4280321,4392036,4012519,4299667 4297985,5309630,3531962,4635151,4155539,3840042,3354949,4656280 4960917,3773478,4468857,4704495,4891669,4128647,5183902,5072576 4465739,4838340,4553223,4701570,3605760,4091734,4874323,4338656
3787060,4639894,4735076,4980403,5330494,3537316,5292234,4130071 4663749,4408269,4742776,4655471,4656218,4221588,4067314,4245448 4059918,4485280,4395703,4813932,5193859,4848379,4211012,4364284 4601831,4671159,5019250,5394030,4835873,4549031,3995611,4448031
3636397,4531855,4913884,3911803,3720423,4024677,3990057,3216398 4549487,4471790,4589923,4243633,4549307,4641178,4478785,4097570 3894312,4850918,5236516,4693655,5157308,4471248,5101375,4308904 4364718,4228201,3654087,4521936,3849609,4701260,3600560,3980314
4537005,3470925,4830217,3751250,4949521,4031511,3816029,3886981 5091653,4725265,5027649,4460326,4457368,5071317,3772213,3862751 4847543,4359588,4360570,5032732,4168959,4198668,4594965,3741041 4591280,4801125,4528657,4154619,4411505,4224418,4178887,4586061
5272570,4711675,4940044,3827569,4100028,5300418,5300112,5133156 4086061,4181285,4134106,4042770,4420621,3752382,4926746,5241411 4220800,5163294,4235285,4979452,5116287,4619338,4743711,4469880 4135923,5020366,5207330,4079659,3222881,4434618,4037422,4833475
4048571,3860928,3992127,4716517,3977573,4980155,4989799,4095797 4209074,3725165,4281579,3414765,4640409,4367137,4260655,5069477 4496631,4230202,3369009,4201437,3804716,4126659,4383179,5376961 5188359,4751532,3946409,4259681,4789658,5319311,3623736,4717948
4368732,4072185,3869010,3702240,3893478,4848868,4773814,3788153 3785402,3951275,4707037,4527426,4129251,4467989,4053894,4541787 4570649,4748103,3683981,4767668,4483188,4425398,4627290,4540024 4284272,4251717,4255589,4660203,4600635,3695740,4879686,4840829
3642027,4740702,4538015,4553140,4346472,4801271,4771649,4627471 3845516,4577060,4795061,4264895,4253295,5083974,4405091,4321688 4285068,4349261,4038375,4779877,4823962,4887729,4395373,3802833 4514845,4379144,4488732,4480862,5136686,4506479,4292643,4288469
4626419,4359942,3533389,4346274,4349307,4056042,3903229,4616781 4694686,4550812,4113641,4098399,4103900,5005029,4756389,4819326 3991855,4312502,4923129,4236876,5153153,4551541,4062699,5057932 4347524,3894641,4873604,4365171,4782184,4202831,4750851,4606967
4770452,4215435,4677920,4364773,4283505,4770830,5408976,4702038 4752626,4032216,5215276,5088594,4735112,4155307,4544039,4556960 4934364,5167760,3949973,4692398,4848295,4395748,3570132,4645092 3973975,5212016,4521152,4247473,4132632,4676205,4750860,4474022
4586725,3974735,3972446,4976087,4630573,5096614,4648760,4622713 4496884,3964485,4419536,5174444,4377240,4006809,4452664,4713132 5114196,4815689,4908013,3857326,4417394,4605342,4838139,4791172 5291737,5055318,4251570,4200081,4289579,4741285,3775005,3930857
4827340,4532419,3826914,4529449,3954337,4849352,4359651,4624332 3932929,3967587,4592140,4152282,4654318,4659784,4489354,3865921 3887465,4833437,3769796,3923336,4924207,4278524,4605155,3800934 4796729,4833015,4527326,4698191,4543477,4499206,4934391,4359527
4802528,3948605,5160927,4679425,4967201,4129774,4925601,3636241 5351685,4133169,3768253,4811959,4453962,4764528,4460015,4443682 5258692,5001359,4667154,3729001,5090846,3883744,4529669,4006099 4169309,4554520,4454753,4090493,4121029,4749917,5238055,4264651
4290699,4003421,3753915,4670119,4574379,4277681,3469128,3517353 3935550,4795296,4554986,4895290,4176609,4673946,3685238,5060838 4148017,4398759,5048878,3703651,3756599,4537214,3933418,4942757 4824815,3600114,4321147,4640302,4598708,4512006,4489195,4703438
4092319,3982850,3949704,4382042,3827821,4277558,4854411,5096646 4360011,4780282,4796048,4774595,4896100,4897827,4142329,4730371 3546085,5069905,4792932,3781037,4138250,4329524,4352079,4844296 3926830,4320763,4357143,4523230,4120766,4597009,4610019,4346758
4394255,4053252,3928774,4282408,4621095,4852025,4981648,3830553 3900200,4623709,3989529,4575405,4524788,4350390,4879229,5099753 4476553,5089753,5102623,4087221,4513104,4273012,3955972,3912594 4287650,4163558,4790718,3803722,4693793,4080199,4418661,4684520
4486176,4119679,4670419,4310903,4745941,3507661,4089356,4098505 4041685,4016646,4515955,4269454,4255660,4662071,4974055,4612212 3962622,4280980,4265491,3900077,4003178,4163463,4166957,4231753 4842798,4781622,5378387,3925831,4568066,5055926,4090970,3927769
4112543,4536714,4510124,4415674,4718808,3487046,3863648,3518334 5166067,4749450,4252886,4452291,4594067,4523416,4652866,4414343 4462843,3892509,4516446,4053377,4543842,4709557,5091053,4677313 4746836,3896013,5123920,4892853,4745575,4843810,3795840,4668074
4116757,4822468,4335228,4528466,4332799,4722179,3865529,4525680 3701061,3738208,4083182,4282372,4207228,4874632,4395500,4356938 4474947,4962158,3499288,4775312,4454265,4393222,4171354,3758503 4147500,5234745,4883345,4192505,4404770,3663854,3846719,3764474
3527878,4828213,4581775,4051120,4328776,4947794,4940639,4526833 4651213,4162288,5021131,4519617,4573061,5195536,4496338,4845785 4493130,4005594,3671402,4074928,4625383,4712741,4051711,4795428 4729985,4168994,4817799,4039924,4348448,4312494,4780561,4104205
4766299,3588759,4114899,3864522,4973657,4442962,4544992,3956709 4314573,4405945,5196523,4135919,4474858,4482715,4996738,4772624 5154783,4490904,4227359,4795979,4950521,5090708,5103728,4264518 4239960,5028211,4569960,3631833,3649228,4151960,4866127,4400399
4333557,4265108,4021169,5473420,3942625,3801606,3727858,4545696 4528654,3678831,4149269,4018179,5249904,4498072,4799360,4332808 4335254,4769491,4270585,4247978,4309271,4338262,4250978,4594778 4536843,4145431,3726520,5003090,4879623,4790285,3616097,4466599
3399695,4360187,4333965,4543094,4293776,3844860,4245513,4809603 4394262,4157355,4219836,4306093,4883071,3909164,4075242,4699056 4310282,4865447,4724346,3299221,3576458,3434741,4199977,3559107 5654272,4692924,5021086,3663166,4708280,4536066,4605152,4113450
3886848,4013176,5239367,5061986,4288396,4396962,3691199,3824455 4316225,3748352,4190007,4692378,4646636,4435489,4660943,4058747 3381658,3761911,4428570,4590518,4229679,4148249,4409559,3875692 4911186,4516933,4786784,4813670,4279728,4315321,5407304,4424607
3771971,4890214,3970698,4952847,4546094,4752202,5226724,5204399 4168883,4975137,4851542,4283318,3966393,4438792,4904684,4195480 4239192,4327560,5150647,4034993,3777316,4463823,3745064,3784261 4292685,4110443,4161373,5016727,4254429,4157130,4859633,4332056
4917523,5261367,4113326,3514296,4328140,4448386,4945358,5214955 5098753,4502886,5149258,4493813,3880745,3482924,5451019,5242267 5387275,5475095,4263944,5049963,5035306,4227642,5321807,4688527 4640877,4501876,4741192,4119048,4835721,3736403,4606249,4089591
4262906,4273282,4650754,4793845,3990792,4208288,4421276,5210493 5160991,4909313,4090479,4547587,3892590,4885972,4430800,4026608 3787890,3750346,4432049,4365534,5097898,4738848,4496819,4329625 4530977,4833303,4086279,4248925,4515409,4663095,3871360,4800934
4854286,4376631,4098436,5055600,3696395,4408480,4346605,4536941 3893511,4027335,4005705,4873332,3550399,4144969,3817392,4515862 3949549,3698981,4515312,5110609,4867125,4247274,5228046,4413560 4387816,4022411,4439081,4553393,4163387,4187697,4365393,4434128
4206550,4261774,4305344,3948298,4728399,4479984,3996523,4361511 4526862,3426638,3066285,4770685,4326829,4753233,4942446,3594348 3747434,4975672,4472133,4947191,4631636,4716831,3704420,3707518 4556276,4925721,4771356,4316157,4309103,5206159,5060231,4251134
3779243,4904052,3963094,4399575,4696190,4129502,4237351,4473350 4211890,4548453,3909369,4398723,4407528,3445760,4518921,4304662 4808667,4089648,4194476,4307732,4369150,4369454,4018316,4756629 4690328,4237738,5132185,4666613,3613307,4328139,4397649,4763087
4533818,3783810,4055885,4086034,4546730,4575068,4591571,4137265 5018117,3972809,5222724,4137310,4302146,4301973,4278473,4432208 4305504,3625897,4429720,4314898,4631659,4175096,3964328,4418901 4428022,4288441,3581350,4203964,4371562,4348763,3867936,4506646
3558457,3590972,5330278,4499426,4920961,4097542,5234679,4266692 4357557,4666061,4200683,3673542,4222928,4231119,4209837,5205478 4633846,4224050,4610311,4226652,4631619,4101223,4147922,4131937 3530457,3830442,4602673,4944128,4109603,3743401,3697503,4034276
3998880,5059751,4496180,5159208,4135133,4343932,4787534,4665479 4998703,5067940,4779307,4427013,4539222,5085457,3970384,4146992 4856022,4404642,3851910,4675959,4528648,4494148,4678243,4365929 3777277,4570526,4200585,4276192,4229463,3600821,3649883,4358323
4167128,5217019,4006666,4366311,5070161,4860719,3423485,3854675 4541689,3756535,4446885,4298316,4500227,3595456,4480044,4126940 4522408,3921101,4836985,3984006,3773579,5027367,4216388,4200500 4323026,4308999,4583822,4313514,3889038,4297144,4739227,4142828
4574525,4540472,4118891,4053054,4461385,4266759,5244283,5027698 4300870,3670334,5043891,4963657,4534954,4350089,4308028,4363916 4974009,4927380,5157364,4633923,5163958,4773198,3592628,4018092 4196423,4883519,4577209,3432078,4938461,4585395,4549040,4699249
4083658,4503025,4443440,3994533,4724680,5032491,4790717,4211440 4640218,3693769,4486199,4395469,4278148,4011727,4110749,5051182 5459797,3588714,4111506,4216633,4229113,4314702,4130163,3478440 4176828,5356045,4167954,4640213,5176568,3929504,4350023,4225000
4592081,4651619,4062834,4884752,4197926,4570677,4548952,4887271 3970305,3991410,5158908,4536235,4052698,4195180,3595709,4060807 5201329,4118665,4165599,4100991,4428861,5127570,4121186,4678906 4832617,4927151,4858323,4213107,4712898,4274529,4137311,5063082
3907260,4418305,4000977,3889479,4768702,4352642,3949485,3934653 4218260,4409148,5251029,4461105,4847964,5322794,4563032,3769033 4578749,4000154,4563649,3953093,4847803,4960969,4440557,4099772 3991860,4997266,4266922,5060618,4671484,3927347,4055076,5064463
4064723,4186342,4224063,3673014,4279679,4935722,4286225,5013238 4440230,4806959,4147060,4520582,5085555,4262641,5424142,4739011 4011608,4596949,4054905,4229519,4034921,4253926,4628061,4709451 4619816,4479956,3907868,4525087,4366630,4452699,4518057,5410993
4771718,4889478,4505140,3889236,5337275,4510711,4980043,4342593 4976531,3464168,3432129,3630558,4284365,4616604,4055156,5067928 4256797,4417512,4326417,4472828,4786822,4518745,3790783,4609986 3771914,4714792,4172931,4395189,4999284,5351146,4650556,4875729
4703186,4736291,3541813,3963309,4818687,4410168,4015813,4160742 4347499,5105434,5352459,4892581,3709730,4531807,3960442,4883136 4415491,3229615,4516355,4377448,4444751,5203228,4402707,4579652 4193902,4897050,4379931,4377590,4489961,4401669,4720297,4837308
4562532,3965240,3984758,4461828,5287400,4175848,4864732,4565208 5397834,4339359,4027560,4840560,3563900,3759824,4013388,4288938 4948256,4609747,4924282,3831110,5108153,4457317,3966022,5068881 4869079,4454833,4193915,4640361,3664186,3453760,4935485,3923329
4456695,3842100,4146258,3943231,4726883,4748288,4051856,4900830 5256086,3958935,4599977,3725061,4724001,5049695,4262439,4208207 4379399,4572309,4157560,5091728,4273561,4036755,4031141,4434255 4693079,4954769,5245343,4089525,5073393,4151184,4467448,3902686
4668496,4698176,4532983,3896784,4580692,3827552,5001858,4887535 4286004,3418915,3841342,4750822,4395605,4076992,4105715,4265571 4769848,5070273,4659686,4306988,5154544,4549461,4862010,4928742 4636914,4198365,4214595,3959826,3801069,4715940,4974172,4908170
4924942,4088130,4298048,5086393,4091844,4250923,4505811,4833045 4788934,4294019,4423048,4457114,4230385,4829557,4115043,3895750 4823372,4176401,4702239,5041643,4159407,5027432,4511575,4274440 5125763,4517660,4112226,4607702,4190561,4888849,4040650,4959273
3764355,3869733,4305350,3994333,4004907,4636288,4134506,4988335 4203918,4378843,3692731,4439914,4189512,4603314,4437111,4747507 4931385,4298691,5031537,4520847,4314984,4168212,4662255,4663805 3597506,3866456,4629684,4601330,4223147,4857625,4359660,5038059
5012663,3442493,4360267,4417839,3510664,4494412,4167161,4397972 4838992,4002469,4189827,4289296,4540488,5042528,3304468,5045015 5074026,4363020,4199891,3828546,4172098,4024931,4857195,3993222 5091370,4500149,5233840,4877963,3924450,4345335,4791035,4833197
4744299,5542565,3824111,4081546,5090430,4507576,3842876,4594912 4687315,4580953,4287136,4818805,4465375,4995726,3485029,4145174 3990073,5059295,4632834,4436109,3817759,4382931,4769169,4121660 4171050,4970706,4804011,3833749,4938020,4076853,4463288,4966254
6081806,4405742,4560845,4679204,4116889,3960901,4322909,3621240 4142766,4585439,4285905,4840441,4065958,4432600,4719234,3534928 4427668,4918660,4042854,3826557,4325631,4386955,4564916,4441017 4171571,5065456,4406279,4372622,4194726,3698724,3519172,5191421
4133535,4588896,3907472,4894998,4133776,4313441,4145029,4898688 4491471,4233159,4526968,4066936,4360859,4860813,4997279,3929537 4285050,4138102,3810038,5043868,3888827,4065720,5211163,4331369 3846076,5248267,3985949,4565759,4711832,5219672,4060722,3773627
4357343,4947778,4540751,4074506,4357244,4564529,3980985,3624836 4073284,4664097,4192520,4972749,4490074,4358695,5306928,4801950 4655697,4226783,4118829,4416085,4003224,3850382,4732252,4799472 4418908,4443401,4332473,4349296,3917953,4887935,5134231,4769980
4343137,4372315,4016105,4397284,4081057,4532919,4312305,4340020 4695093,4857204,4831402,5114403,3833930,4324894,5638701,4130715 5409231,4018746,4098700,4585451,3983802,3692386,4712670,4670484 4040579,4480821,4050239,4495203,4750746,5111610,5293600,4540500
3622991,4461606,4508640,4643232,4025105,3849115,3726564,3922237 5247438,4680634,4055867,5197420,3943920,4838431,4246436,3960664 4750303,4050314,4277306,4772190,4478515,4037726,4770342,5028506 4295717,5159834,3568684,4684564,4920103,4185536,4770107,4993462
4459085,4089079,4581913,3832823,4734317,4157321,4499384,5056661 4506580,4683078,4379684,4629999,3541242,3871104,4937003,3935896 5037042,4261800,5210610,3947283,4794365,3866645,4581334,4775904 3727458,4290968,4247200,3809409,4333985,5139947,4324451,4663859
4050321,4215234,5372149,5017516,4575342,4591197,4507728,4592844 5269925,4410740,3742802,5369043,4480556,3226144,4656129,4802880 4528224,4040131,4208329,4071634,5163872,4871432,4788579,3231649 4530251,5031687,4129338,4476468,4000050,4386171,4086109,4594960
4024478,4545527,3618111,5301585,4064320,4441475,4008366,4166775 4192228,4290570,4753332,5161079,4642341,4583944,5007103,4486072 4323253,5310126,4305237,4130921,4496719,5059775,4242648,4298297 4154542,4636705,4422222,5145814,4503799,5058710,4324716,4496600
4391835,4520164,3957177,3729949,4660440,4054161,4787382,4362686 5383865,4792517,4250884,4210060,4842126,4794894,4160979,4082883 4771293,4933495,4251173,4964700,3775345,4790852,4634053,4680802 4336911,4571089,4644700,3730228,3749477,3759352,5184549,4458319
4694698,5029098,5486979,4751419,4811985,4357583,4476890,5353230 3922245,3930526,4491258,4245783,3599062,4574200,5456243,4466728 3762101,4043797,4496991,5055166,4145277,3985013,4442911,4484211 4318978,3426334,3952002,3915399,4770552,4911760,4145970,4646365
4712336,4147374,4330611,4432455,4466925,4369838,3798222,5103114 4507371,4330941,5272234,4651714,5655836,4677402,4938685,3778033 3821772,4369961,4517365,4129656,4261122,3969176,4792561,4777481 3907142,4896560,4241067,4057151,4262040,4148919,3997952,4349965
4595500,3769480,4754956,3424228,4629709,3829976,4376261,3664665 5491115,4337103,4487914,4766018,5228075,3503842,5071034,4022311 4178553,4755880,5223523,4751631,4731660,3828477,4605327,4740448 4780016,4823180,5179502,4478450,4208944,5289735,4459256,4342356
3908648,4593664,4395708,5096770,4809089,3915178,5049167,4332735 4890570,4023676,4749669,4349799,4758913,4664634,4113484,4700696 3932268,4508115,3877821,4116168,4521480,4864578,4103002,3889903 3855945,3625777,4938447,4008045,4465550,3716658,5249501,4418246
4667015,4541824,4013065,4439907,4115302,4437930,3979854,3546556 4205102,4964103,4422843,4024308,4692487,5175939,5172396,4073743 3674973,4655314,4922710,4646781,4116706,4218427,4375597,3964819 4436014,4650078,3534111,5174583,4820745,4574262,5014210,5024011
4218167,4178820,4459628,4684851,3893210,4191854,4436119,4761102 4234453,4888956,4385210,4639946,4811781,4151049,4515163,4229465 4994492,3819228,4585592,4739545,5252388,4132496,5105190,4635715 4554218,3938094,4248450,4490507,4295352,4531184,4378737,5341663
3686008,4569252,4862447,5180424,4528460,4424310,4183880,4037528 4452542,4353929,5072848,4029478,3854522,4385868,5029953,4940503 5168037,4354146,5152433,4765211,4882376,4208984,3815058,3913305 4521750,4647446,4740098,4910814,4553967,5151635,5198358,3584642
4908152,4284147,4007557,4974400,4690824,4644427,4797027,4620266 4769075,4569812,4759481,3761427,4272053,3947766,4691274,4187532 4891458,4712470,5037869,4507237,4843024,4760117,4265262,4079453 4206968,4367094,5106600,4607679,4365456,4784923,4530342,4311477
4144472,4963921,4919398,4280321,4485927,4232485,5186593,4385929 4526450,4535755,4089105,3899483,4350068,4600177,4268187,4670893 3888590,4159283,4015996,4081345,4057880,3956155,3521426,3541610 4272671,4813879,5259902,5327081,5178993,5002847,4234516,3945857
3667491,4183045,4847109,4029415,4529295,4851296,4530564,5029780 4692995,4269844,4341087,4114631,4253270,3537749,3574707,4223254 4438463,4377261,4176376,4633730,3467049,4948065,4378413,4193981 4165672,4785402,4724931,4747681,3758350,4327078,4548926,4006184
4782156,4935287,4336480,4504609,4790720,4617696,4156038,4670624 4248633,4374076,4121351,4448159,3935645,4589837,3655845,5303012 4723803,5277950,4823206,5296374,4633101,3932820,4029161,4059120 4194718,3981396,3975805,4613712,3412674,5024403,3593414,4383472
4603288,4184282,4670176,3711953,4583951,4524945,4130179,4997867 3865147,5190284,4269922,3874231,5003874,3901734,5323207,5085334 4441246,4195633,3956224,4338915,5086576,4661452,4033222,4278732 3835515,4955369,4707586,5082030,4797252,4882929,4480644,4401673
4460817,4400322,4716111,4598718,4215235,4155405,4710630,4580188 4850510,4037943,3545108,4498955,4500115,4026109,4940254,4370539 3863030,4334607,4916475,4329950,4167441,4584698,4119567,5009532 4884828,3832135,4140068,4025954,4431008,4437036,3973543,4473283
4727698,5065428,4316833,4800799,4186018,4061163,4411603,4533005 4568617,3917080,5174803,4107409,4481598,4454106,4346260,4407174 3838579,3615416,4393913,4463775,3975821,4978368,4298597,3758135 3760395,4155501,4695723,4985506,4894289,5309436,4295443,4785101
4457189,3998789,4539010,4842196,4998516,4448746,5066930,4366989 4082739,5003515,5017356,4478454,4845688,4211806,4589172,4429382 3836000,4478221,4236060,4182624,4896972,4736601,4580597,3977031 3951058,4783433,4681977,4629735,3889560,4345254,4544832,4528992
5232949,4108146,4204206,4798526,4351897,4070871,3563918,4336912 4414392,3666959,4345822,4529493,4593867,4962817,3842876,4665416 4830792,4168249,4509325,3756859,4801309,5161813,4704453,5112352 4599382,4515016,4295985,4121448,4873224,4642098,4356600,4036978
3750012,3642654,3778375,4315252,3617335,4033020,4920355,4941007 3397610,3964783,4286481,4779349,4019893,4809992,4748420,4305538 3865617,3994373,4125212,4595372,4050732,4486325,4895657,4179966 4017536,3819997,4402601,4929185,3950829,4924644,4681247,4363754
4164941,4255979,4235652,4192369,4439831,4712126,4592747,4579178 3927741,4245219,4379644,4196494,3961270,4242921,4537832,4524307 4262520,5006350,4139302,4268049,4136193,4148470,4554717,4560894 5159673,3762820,3632394,5195278,4250836,4885486,5165781,4753002
5003497,4359372,4743927,4550146,4447830,4686206,3960178,4512529 4472756,3825294,5337353,5211475,3670984,4356785,5109807,4072270 4584777,5234159,4619019,4566692,4325740,5149306,4350144,3811902 4449185,4740617,5169781,4255378,4967755,4189191,4102359,4226961
4547995,4470665,4511677,4878486,4030271,4350813,4592430,4356430 3909217,4647743,4328690,4507070,4271390,4955425,4048135,3894704 4145646,4092916,3418377,4255848,4646868,3510021,4883311,4372513 4094294,3366885,4357231,5062882,3618057,4337500,5028636,3676833
4590293,5630862,3776307,4268437,3995075,4945461,4378021,4241265 5076747,5357479,4260633,4579249,5128266,3869225,4511235,4407319 4215673,4622890,4362999,5049578,4459114,4523080,4349966,5705711 5165167,5059056,4900897,4059609,4008915,4524581,4163298,4202369
3836576,4093780,4725289,5028647,4010603,4323074,4586187,3904842 4889055,4798671,3755267,3823062,4381995,4995945,4540917,3580803 4747724,4413340,4698856,4751454,4803350,3510246,4437262,4627967 4013072,4910565,4247663,4596632,4680463,4732224,4859416,4327033
4623192,4383666,4828380,4421191,3689118,4164754,4461909,3948258 3534812,3886392,3855632,5093258,4900402,4059518,4738766,3768539 3672144,4474515,5096274,4189611,5406477,4351254,4732589,3861490 4784330,5390003,4002922,4906149,4643200,3887716,4086720,3680290
3841028,4708272,4141750,3579260,4777698,4262160,4737592,5240560 3992415,4298766,4876705,4075294,4446494,3765006,4757333,4503096 4204112,3691623,5091377,4300494,4268156,5050885,4392612,4343779 4591855,3952606,4640468,4408607,3935013,4285789,4414547,4400549
4494341,3862761,4911068,4474257,3314054,4225027,4383025,4645466 4512918,4978918,3787821,4563291,4380001,4884799,4439494,3880605 4614448,4526438,4161589,4385190,4829213,3970224,5038017,4564878 4702688,4287438,4409748,4892088,4420528,3902459,4381772,3541488
5295946,4751657,4489005,4537512,3992986,4348557,4643740,4057009 4072050,4523334,4398757,4312777,4684518,4583731,4455162,4749337 4659674,4359622,4000903,4887457,5157727,4454925,4451955,4437067 3823228,4511130,4446370,5068660,3514920,4185045,4481628,4201751
4447349,4664663,3628730,4744736,4223979,4351657,3988741,4182576 4142464,4202482,4506032,5242368,4026903,4489628,4470277,4493129 4073718,4485964,5002737,4787726,4708393,4688407,4333642,3997815 3833151,4640253,4660253,5939764,4679636,5017299,4798458,4296652
4475986,5063429,3856990,4800312,3801788,4472103,4151505,4840815 4623831,3888948,4777832,4230529,3548649,4968659,3833433,5243191 4891590,4106498,4663117,4456820,4559461,3963094,4122414,4093220 4437991,4773268,3963281,4366141,3787151,4212658,4734270,4360792
4262168,4172580,3898890,4288873,5120407,4086745,5080634,4010102 5026175,4577007,3752257,4681227,4106412,4048698,4172771,4486848 5231247,4120652,4983611,4018555,4312990,4710129,4682950,3722587 3965472,4669716,4374061,4195597,4323950,4561469,5087162,4460801
4811229,3705441,4559406,4095117,4260362,4490257,5095382,4873881 4718427,5352276,4919532,5074883,3807918,4636471,4702368,4326317 4484627,4205552,3980779,4788446,4947101,4091231,4549163,4484271 4585882,4672655,4671250,3455800,5376643,3937566,4643876,4058322
5053719,4018165,4326711,4084963,4601498,3807641,3976021,5019224 4520852,4451285,3531390,3909874,5169109,4855297,4520104,4946956 4382719,5193961,3624753,4733645,4970493,3749905,4479351,4835400 4667713,3807755,4473838,3928385,4377309,4294017,4789750,4019945
4035186,5430653,5229677,4155131,4463050,4301667,4361630,4147491 4068027,3994371,4125661,3955260,4018729,4484614,4333494,4473584 3741271,4178889,4065346,3699975,5305750,4581855,5072974,4955973 4663005,3949565,3944989,3599753,4520764,4655867,4522113,4509610
5101523,4414850,5371755,4273625,4286454,4364652,4303446,4641494 4055768,4091550,4503666,4046332,3853731,4989578,4898871,4314354 4996135,4343309,4617750,4820922,4582100,4943607,4652758,4667155 4275742,4962928,4913606,4228681,5313088,5281828,4382008,4568386
4558128,4404605,4736373,4466261,4387807,4600295,5069453,4679363 5539872,4144639,4865443,4756768,4539832,4220167,4333725,4353847 4559722,3957191,3638168,4950506,4384053,4290757,4561782,4184071 4563442,3767046,4391165,4999513,4874901,4157762,3553063,4483519
5135286,5102195,4398368,4841924,4325749,4089787,4728682,4161058 4449841,4559187,4212926,4565763,4319249,4173260,4002593,5036813 4445113,4365781,4130160,3629675,4578274,4338745,4228036,4172492 3667371,4719641,4894307,4289206,4179542,5228029,3870234,3751126
3719189,5216188,4694370,3837640,5467313,4123327,4386244,4355131 4847320,4729959,3669938,4318266,3532212,4540503,4513958,5535638 4857163,5247411,4619476,3140140,4899434,3834606,5183196,3895109 4164136,4267009,3916170,5718175,4099377,3911424,4824199,4045762
4885609,3861260,4996670,5165892,4587197,4198026,4704365,4239713 3868867,4196489,3512238,4790437,4371097,4793781,4703718,4788473 4674750,4406311,4662279,4526545,4013289,3475316,4175201,4225313 4158720,4814474,4905388,4016339,3821970,3872472,4487665,4564262
4992850,4008359,4401582,4795309,4597903,4090451,4925331,5307809 4266419,4978448,4229059,4885322,4083470,4937300,4844350,3920059 4720713,4263838,4535661,4610930,5009364,4396745,4994852,3556721 4902130,4656886,5125431,4494099,5041980,4601106,4288621,4189914
4512491,4662544,4126184,4260446,4603555,3901227,4417174,4183215 5544179,4386540,5196721,4223536,4396590,4166089,3644346,4203367 5093243,4569540,4659840,4396587,3770135,4700608,4052313,4533651 4897284,3459537,3784443,3730917,4368467,4885422,4294281,4285956
4056485,3785881,4296189,4340430,4773100,3742717,4117203,3571717 4010042,4506625,4606639,4217352,4809209,3896225,5724212,4456315 4278455,4070430,4304755,4325683,4512769,4137929,4842495,4516312 4044291,5376142,4499185,4944123,4156415,3712121,4024095,4987947
4244274,3921275,4770229,4482666,4879468,4201282,4362991,4874329 4584629,4114033,4246306,3428395,3925487,4330258,4626588,4054733 3835022,4265041,4721744,4345231,4429382,4394458,4046505,3613295 3643464,4424675,4625368,4651190,5180947,4063003,4611416,4251748
4540436,4202903,4266569,4738914,4802201,4553287,5031750,5134324 4566717,4723657,4488278,3837505,4141325,4055547,3909060,4829537 4920961,4677060,3719059,4927948,4286538,3790056,4655502,4675216 4660780,4390604,4401112,4701264,4183733,4509408,4525118,4833605
4093853,4312576,3731289,3156320,4383728,3329116,4231040,4602707 4682120,4764234,3850780,3936456,4395287,4406081,4077451,3941121 4801736,4470060,5037956,3737854,4170537,4979964,4579352,5088025 4625749,4492054,4662618,5044387,4577999,4515232,4223887,4867358
3624244,5011039,4098583,4494081,4052485,5002312,4229302,5006518 3784074,5414663,4661604,4271002,4422702,3810688,5174180,5150018 4658047,4802675,4746313,4810366,5135000,3963287,5296798,4868848 5146613,4264895,4731575,5051003,4397022,5295190,4674723,4371327
4071162,3978613,4535236,4618965,4631258,4459881,4636747,3663777 4118044,4236097,4459445,5124047,4699604,4973214,4177548,5601215 4588578,4206385,4084662,4065685,3647952,5055393,4581180,4674706 4954084,4627216,4780482,5105397,4372634,3805518,4715066,4334554
4519437,4534963,4168150,4827131,5084546,4679898,4292305,4722236 4442052,4248832,4222020,3753714,4749182,4358905,4940431,3942652 3320022,3885094,4553665,3920863,4449650,3981320,4049456,4622023 3740132,3839811,5258124,4728459,3903518,4896180,4582619,4162872
4067459,4218368,3816103,4654543,3984863,3922127,4896403,4534693 4125020,4634783,4502300,3868635,4317190,5403354,4467832,3896415 4151411,3941454,4438664,4306739,3929754,4731191,4125379,4295060 3089612,4166104,4321064,4128403,4669961,4181949,4403103,4647941
4300193,4186940,4822289,4073580,4571607,3858535,3810071,3735252 5002092,5178790,4101897,4588369,3912445,3656503,5418721,4336451 4922323,3872349,4622894,4652918,4499216,3701837,5063033,4199913 3817580,3897748,5129736,5076538,3558840,4981149,4184447,4386143
4009774,3732201,3981888,4325385,4243258,4879762,4448794,3844169 4246757,4159545,4339594,4705939,4180082,5096387,4500205,5294684 4838154,5148141,4706211,4170065,4086316,4029411,3788063,4170726 4997702,4400533,4137580,4485232,3597963,4734365,4536416,3899748
5124709,4929876,4930911,4711704,4425907,3933018,4221515,5226692 4412744,4173720,4952896,4170000,4948503,3908992,4945868,4124619 5115620,4534232,4735896,4764996,4698088,3687086,4115827,4157000 3588548,3860134,3767130,5157749,4522050,4722425,4402182,4243580
3773866,3772029,5003714,4597203,4232242,4540883,4614664,3911020 3971224,5236020,5037039,3815007,5121296,4664041,3745372,4665612 4190599,5281917,4733783,5452961,4809142,4373740,4555775,4574159 4003630,4048884,4439412,4063034,4497150,5005821,3599863,4415209
3558137,4539379,5013853,3722065,4631817,3840121,4302405,3509106 4251252,3549242,4043673,4541076,3627917,3602291,4289231,4538376 4151466,4695072,3892820,5094991,4978743,4774809,4221477,4088370 4664682,4173607,4436769,4133883,4735392,4713592,4164821,4097582
4347044,4359627,3721040,4067051,4716593,4277356,4436295,3987906 4512564,4189134,3897006,4489348,4576228,4464427,4365763,4721576 4550142,5245217,4170181,4879266,4173695,3807314,4612803,4316113 4240948,3965907,4275053,4978352,5058730,4322965,4557364,4511933
4641013,5197505,5250088,5167183,3781191,4675941,4877885,4307917 4954339,3954598,4300555,4087674,4485936,4175384,4007472,5128714 5005715,4379284,4670753,4115193,4301900,3855777,4364254,4247871 4134712,4526120,4017214,4746762,4335538,4794986,4423115,4028203
4800378,4900095,4654609,3876048,3976235,4829488,4704876,4772930 3506367,4480454,4826690,3813474,4522980,4244180,4834229,4402493 4411308,4143627,4331491,3969476,3903602,4934370,3817515,4707402 3978208,3622884,4320663,4789381,4540646,4450273,3925391,4456612
4366161,4423049,3447273,3597797,4980798,4426446,4298322,4271500 3790166,3773873,4676365,4431180,4543704,4965771,4406440,4518670 4474279,4382047,4394190,5289293,4515503,5371375,3877189,4329608 3944565,4185735,4320866,3779623,4887200,4824074,4087524,4371925
4422286,3947625,4424890,3927034,3497191,4597187,4379625,4595566 3541278,5229542,4591854,4016408,4430008,3996571,4929529,3831100 3971116,4785783,4650386,5203940,3973505,3745233,4497866,4930199 4400848,5076483,5012907,4624799,4817823,4168420,4579084,3808352
4065396,4958304,4918932,4649791,3909246,4851330,4747657,4725148 4591100,5294239,4501278,4372584,4031567,4597750,5426841,3762190 4749388,4747233,5006155,5189311,4156313,3911295,4582336,4608265 4797686,3951702,3988062,4231237,4642386,3514773,4444901,5256658
4896471,3947414,3953315,4631391,3474103,4003432,4585370,4243261 3961648,4018785,4471003,4820344,3723527,4891368,3884965,4286357 5174150,4243184,4449002,4584515,3930327,3971812,4257316,4924345 3859003,3615079,4858938,4719770,5543624,4474913,3870429,4171327
4445964,4781974,4670538,5183792,3789252,5162376,4834549,4276176 4229169,4058054,4140667,4265886,4674061,5003850,4732260,5144828 3895547,4054565,4289817,4197592,3737911,4246997,5413680,4577546 3796751,4906371,3666038,4454533,4440894,5012837,5105480,4376660
5335021,4776388,4851717,4765109,4526255,4572996,3549324,3982859 4369036,4720319,4030521,4842764,4425986,5392622,4300446,3900693 4636629,4723016,4114742,4354510,3976716,5084066,4839391,3999792 5340930,4946341,4414739,4663366,4511175,4158624,4435362,4024311
3980642,4346234,4080514,4656262,4055586,4941329,4219324,4634297 3754627,4595030,4145780,3831074,4577079,3837580,4394158,4676626 3905130,5311910,4058190,4905644,4057337,5175023,4499572,3677894 3814497,4055726,4740335,4119924,5038163,4182715,4216741,4297022
4405576,4000986,3583559,4405742,4486330,4693049,4367705,4618553 4397365,4903038,4937859,4208562,4299679,4647748,3909404,3705208 4091297,3917054,4832702,4470784,4845303,3968095,5048212,4749789 3780101,4094860,4097950,4252756,4568812,4989128,4808730,4663285
5123183,3906967,5026566,5380700,4418049,3886948,3800429,4916678 5031230,4522263,4678068,3978049,3502946,4298023,4682758,3534611 4745392,4109763,3810429,4551729,4571806,4878600,5047632,4317642 4141041,4941180,4881186,4058440,4300168,5213711,4475206,5222700
4476419,4354452,4219633,4195549,4164585,4855888,4908449,4417884 4282167,4087317,4116727,5023998,4146489,3812497,4320043,4324074 4007298,4343628,4402875,4886066,5033724,3574793,4682625,4838566 4939300,3995836,4465230,4420785,5135198,4333221,4336478,4609436
4305723,4928404,5323299,4943764,5113501,3171125,3988127,4504813 4506950,4419993,5127323,4420231,4583600,4472236,4265827,4042081 4118369,4013887,4347266,3870046,4512970,4280317,4759787,4410945 4343446,4753580,4411529,4406768,4431020,4887235,4143414,4188334
4183179,3727986,4716176,4543809,4485896,4771882,4107199,4168591 4473083,4044853,3038666,5011844,4358056,4619683,4434346,4463010 5168316,4435066,4517664,5063307,4720212,3432931,5521007,4721765 4605931,4267831,5024316,4457198,3495390,4302974,3860575,5362599
4314232,5015744,3736064,4593165,4107717,4435854,4823298,4826031 4082932,4391888,4353917,4954893,4930378,4376916,3974794,3825378 4409034,4338120,4968509,3788004,4221704,4608715,3995062,4535957 4281550,4525481,4815589,4351909,4401699,4862060,4661364,4424187
4938433,4204815,4095245,4720211,4429817,3956666,4446352,4535354 4600952,4965806,3963058,5156459,4783652,4343626,3724771,5034370 4118010,4308054,4399873,4922928,4885314,4281751,4649334,4591252 4386117,3939137,4589129,4178158,4430787,5242260,4780272,4704508
5067665,3971448,5010092,3894519,4795119,5064900,4333327,4542069 4860051,5310774,5016530,4527202,4536760,4418433,4395110,4378382 4984829,4785018,4645959,4653858,5178206,5104533,3959462,4695846 4483121,4163245,4438227,4434602,3538459,3493399,4494930,4449879
4001325,3566982,5237116,4409831,4193944,4004605,4165195,5014521 4893813,4680229,3940365,5100752,4556046,4662330,4929169,4634295 4601884,3917470,4498579,4508942,4340767,4510178,3725592,4807371 4231296,4176237,4600950,4041501,4049904,4430680,5044513,4575298
5188124,4450964,4120586,4769501,4377819,4170174,5156416,3785910 4178931,3892739,4533958,4607515,4565738,4276137,3802807,4641817 4676736,4151352,3907677,4527402,3698296,5070930,3932889,4404566 4565538,4519807,4601727,4766739,4647400,4702103,5001064,4668615
4519848,5324659,4753126,5210754,4337379,4503713,5393481,4088375 4471091,4355320,4740396,3896153,4384248,3736535,3619148,4528476 4976984,5084451,4312169,4036637,4686869,5120484,4460412,4273017 4362148,4204091,4389774,4004795,4061026,4350203,4539228,4589428
3607528,4264208,4945873,4005401,3889142,4473761,3725081,5262310 4960240,4324649,4071123,4606530,4202881,3668010,3453457,5058293 4627158,4990382,4440991,4597161,3791022,4478383,4318427,3710102 4993882,5106182,4734456,4674092,4089770,4333138,4720047,3731062
4414983,3638737,4283127,4343203,4462215,4916092,4647792,4389649 5219879,4357456,4513432,4075754,4589723,5067605,3243428,4560564 4753714,4091373,4628610,4399523,4933560,4284503,4340580,4868488 3876618,4234328,4753733,4145181,4488058,5129195,4019414,4403684
3489957,4852295,5344743,5231500,5346437,4328271,4055957,4838793 3649559,4171520,4935652,4077211,4547403,3908571,4410102,4529952 4586517,4568181,4097016,4418808,4140300,4724695,3971639,3667525 4428928,5001225,4665317,4420200,3934799,5637873,3713263,4015519
4271342,4384706,4725900,4496334,5322744,4751180,4736107,4638842 4124744,5111112,4098804,4890260,3867471,4811755,3433395,4583977 4665007,3893684,4237391,4463616,4589032,3865555,3834835,4566860 3803246,3827344,4245655,4624995,4082688,3873756,5351022,3883571
5478054,4538811,4132197,4516530,4351013,5105718,4030962,4650941 4783957,4635505,4305678,4528964,4404533,4668185,4496636,4706583 5644205,3974768,4800830,4911050,3210198,4743592,5050247,4166761 4159747,5082101,4238113,3484391,4266791,4969776,4565386,4558717
3826487,4451807,5206796,4228279,4596805,3998323,4582531,4294927 4275039,4871243,4792853,4318450,4531883,4401887,4216309,4423976 4727878,4257104,4596588,5267083,4663069,4048314,3952148,3621708 3845328,4878068,4484549,4140943,4240356,3793236,4598156,5516502
4155557,4391790,4343194,4280549,4051914,4008919,4105569,4543520 5124525,4017681,4097466,4280992,4485437,3677023,4886561,4248474 4602619,4134230,4094702,4646683,4607622,4295365,3729979,3581729 4653835,4469814,4364739,5409564,3824856,4651397,4021921,4108676
4779691,4972675,3961576,4863832,4288510,4034954,4705324,3863759 4028561,4010921,5232717,4740871,4610057,4084295,5006922,4802909 4001794,4589601,3649906,4609126,4329206,3926714,4777621,4338593 4778374,4788113,3419109,4719344,3760749,4716163,4989448,4630895
4809499,4544246,4266064,4528595,4583306,4109687,3947648,4850443 4286921,4325618,4584225,4110432,3469379,3588125,4419913,4577139 4012653,4416495,4524014,4755796,4273874,4101753,5221078,3972728 4730222,5085796,4158942,4503039,4506615,5138111,3915323,3566471
4384736,3908853,4674423,3755477,4573747,3906667,4063895,5152168 4513776,4582346,4770053,4231617,4787143,4271215,4629030,4315040 3867727,5044736,4993687,4990117,4744101,4424022,5548501,4438213 4136122,4513200,3897087,4837645,3991261,4627211,4280488,4065910
3756230,3872699,3867627,5062538,4662511,5003378,4636605,3468787 4339237,4762566,4699117,4642475,4174128,4519298,4891587,4806780 4227920,5061756,4557404,4124856,4963030,4421534,4091299,3983282 3733012,4551538,4646919,4140108,4612337,4237442,4997435,5290669
4988577,4238930,4379496,4203534,4759445,4817025,5386477,4124062 3871146,3654423,4098025,3553710,3699029,4154109,3918561,3882942 3784761,5371028,5344477,4738474,4084006,4811277,4973568,4720898 3932506,4097027,4764129,4041985,4380508,3802142,5137512,4506181
4308738,3858906,5008609,5054608,4379683,3958171,4812696,3655824 4974937,4395843,3853129,4618357,4868887,4407389,4395449,3887180 5175309,4380947,3867891,4664253,3578977,4772619,3986311,3595053 4606728,3665813,5183740,4392055,4294980,4177835,4025666,4289830
4875735,4684294,4675118,4435051,4077767,4877545,4331427,4508435 3606057,4264688,4085063,4436739,5192274,5126810,3620975,4716306 4800780,5104615,3958199,4342645,4314793,4055020,4439236,3302119 4478197,4377708,4977417,3851957,3907404,4136841,4598822,5147642
4016416,4301889,3912646,3911814,4517576,4139458,4728237,4304391 4254181,4101721,3645987,4989911,4682174,3880846,4658612,4330424 3757906,5250132,4071155,3829739,4389976,4544724,5375149,3568594 4821110,4546883,4448695,4950486,4240080,4051262,3930052,4199749
4694216,3690851,4710153,4301841,4871867,4060815,4323981,4308843 4554849,4426351,4365386,3966715,4119823,3440119,3947548,3971833 4695107,4483594,4283516,5043369,3262001,4283319,4536600,4441971 4552971,4170709,4148752,4509138,4481404,4615162,3903284,4323291
3862210,4159031,3757737,3606747,4210246,4334573,4284471,4249776 5092183,4526993,5129811,4809460,3952863,4411377,4902961,3833448 4674064,4361078,4292607,4181025,4997623,4639847,3750279,4440679 4266443,4982830,5214720,4217368,4714049,4684698,4964878,5124788
4308797,4420620,4340540,4283198,4069613,4081408,4301927,4039583 4661471,4385912,5463402,4813872,3564434,3597231,4492075,4223904 4553127,4514586,5069113,4537221,4990081,4055334,4392931,5018501 3954864,5108985,4300267,4031137,5206114,4306440,4938521,4000317
4429360,4233123,4021751,4181463,4561951,4065905,4161970,4448214 3504197,4958941,4424087,4348013,5073128,4437550,4103105,4653420 4048978,5228746,5157465,4878160,5054642,5071543,4913642,4499763 4756437,4173096,4813724,5182973,4352260,4494730,4204615,4646912
5195439,5282053,4713246,3840106,4742913,4742802,4680122,4507605 4630441,4247362,4662529,4232802,4402758,4033979,4670540,4254923 3869769,4465716,3497974,5016775,3290759,4176927,3885110,4242663 4690256,4650237,4918715,4078523,4182171,4853118,4542585,3973849
4037613,4833617,3905206,4285017,3866825,4111538,3844696,3665227 4676187,3584858,4882184,4857254,3655886,4338019,4428168,4676261 4743861,4074377,3665088,4246159,4915183,4549668,3890071,4174164 3748948,5141859,4692853,3609590,5490281,4938150,4123699,4340592
4768427,4510144,3668252,4095272,4700677,4436799,4423065,4178612 4574479,4301159,3794080,4795698,4254345,4478170,4511788,4128828 4283053,4885378,4226786,5045056,4915595,3650024,4140330,4331939 3453141,4694227,4985653,4503656,4636600,3694340,4530328,4455157
4196307,4817696,4430099,3729445,4482082,3593957,4282315,4367859 4325204,4351614,4931377,4598786,4088847,4045563,4626932,3683557 3627974,4429285,5140861,4725416,4354299,4203826,4407918,4096511 4882347,3863873,3677571,5000430,4159544,3733555,4989892,4633205
4445288,3974541,4143351,4162223,4316047,4308015,5199827,3881940 4138199,4230947,4850677,4736068,4225952,4015211,4146355,3854272 3923612,3912403,4531176,4711349,3819179,4456334,4047684,4371594 3900497,3989960,4541415,4607754,4591554,4613433,4030184,5015067
4380214,4682624,4255101,4876312,4349628,4740391,3906440,4251316 4418658,5000410,4871743,4051128,3688982,4416335,4413185,4506021 4372864,4047850,4701537,4680070,4752316,4960531,4017090,4880226 4596028,4639446,3895241,3783416,3802208,4540617,4335629,4833538
4263882,4161578,4691802,4382068,5002159,3517991,3567439,4077918 5161969,4032427,4167238,4841687,4242149,4115377,5103994,5051915 4295137,4467773,4090605,5005218,5542347,4590833,3502724,3999431 4256520,4213190,4225522,4253955,4381118,4242492,3589663,3790845
5094951,3660918,4976866,4762352,4746475,4291246,4323815,4489113 5116217,5054946,3960097,4354686,4737030,4558702,4399397,4260043 4796595,4066529,3796652,4340923,3683586,4255678,4361416,4388487 4681510,4121529,4167708,4440383,5068959,4492562,4657000,4458104
4317000,3857462,4264626,4708287,4631547,4400798,4197958,4055634 5023735,4027165,4297688,5168492,4763385,3757366,3708640,4094260 4503490,3848547,4838909,4112228,4321546,4339689,4919363,4425575 4675523,3833084,4344796,4502728,3800293,4365050,4495482,4222658
4777183,4428910,3873886,4584252,4352250,4697625,4518439,5139155 4275030,4947904,3730854,4487604,4609240,3868637,4574941,3832564 5085270,4634000,4664218,3756735,4485499,4332591,4464858,4463615 4090044,4483591,4739183,4852334,4553197,4504799,4211816,4762808
4311056,4312859,4682213,4187828,3944873,4836747,3761967,5250683 4748993,3681929,4553785,3979618,4410590,4177988,4539804,4298142 5011207,4796263,4355688,3871667,4344677,4311110,4013516,4419888 4874089,4234138,4885020,4450929,4646034,4207774,5019620,4499071
4725919,5060084,4236068,4712526,4781090,5306707,4575026,4112034 4891246,4933730,4017211,4375761,4499402,4450807,4005567,4512658 4107877,3779015,4839978,4856053,3771773,4546446,4032635,4584273 3504740,4878754,4447520,3701062,4197614,5036697,4251301,4359455
3582298,4389343,4662809,5089238,3441893,4003095,4487314,3433257 4385700,4774191,4756571,4189566,4202234,4833911,5298955,4475477 4409519,4990999,4970983,4365967,4891840,5210615,4271112,4343962 4855460,3478275,4284642,5019259,5213082,4706609,4200714,4131670
4183517,4111107,3874923,4834603,4105119,4557478,4075531,4518025 3854081,5027082,4146607,4096724,4366929,4774838,4147556,4372389 4810706,3405550,4235378,4125681,4354674,3669660,4828539,4031118 4054179,4073843,5019585,4991734,4160377,4401621,3829743,4451423
4385875,3711891,4575383,3994214,3386853,4203977,4723167,4462880 4362120,4364079,4123138,4688419,4413178,3914008,4329472,4738263 4164002,4862849,3951465,5016719,4296212,4256796,4239108,4879951 3510751,3654848,5044156,4333805,4526439,4995008,3544919,4947213
5218242,4993570,4834099,4343621,5125485,4998590,3979911,4108086 4436602,4381281,4561054,4526371,4921156,4125333,3713512,4653108 3646046,4032090,4204316,5037146,4275790,4256258,4118457,4228931 4010453,4075109,4457381,4550901,5361845,5131744,4026018,4486511
4242943,3775008,4381311,4341333,4987651,4277905,4342300,4850778 4735496,4005042,5181164,4261187,4647356,4972055,4416506,4473139 5329878,5002109,4783810,3751291,4221889,3958427,3750186,4816657 4836372,4149982,4051059,4208038,4769278,4628995,4319761,4513632
5005179,4851393,3845417,5093728,3990110,3648489,4202945,4331185 3723316,4423843,5151084,4082718,4353168,4350655,4396635,5201477 4322033,3755116,4139674,3900941,4532249,4751858,4195753,4024520 4458377,4105504,4239843,4966269,3872696,4238092,3600993,3879348
4558466,5266050,4324798,4104297,4826242,5119452,4430949,4259769 4485037,4892972,4830575,4819740,5133888,4035874,3844472,4345982 4176782,4434379,3653145,4936554,4019479,4272097,4724659,4051964 4392454,4775118,4596193,4197576,4753415,5091404,4340686,4738205
4232974,4321688,4515143,4661868,3553033,3588923,4258519,4793395 4305664,4589885,3803154,3877016,4244354,4016688,3917375,4334976 3678262,3677793,4816156,3840130,5445107,4508497,3915468,4134390 3936311,4000112,3973047,4498246,5130306,3406328,4218064,4697535
4103145,4347843,4707773,4810026,4487929,4491190,4884407,5068604 5123919,3928055,4384233,4927056,4368648,3978016,4298480,3882575 3603535,4466804,4018099,4613852,4158239,4251084,4371331,4384889 4488843,4444964,4268809,4308186,4054352,4408795,4287023,3886984
4382286,3920847,4342790,4949477,4181384,4643706,4714761,4085363 4014806,4087347,4165572,4878483,4694770,5229654,4313973,4365559 4723495,4455318,4035261,4344702,4245384,4149757,4689287,3375459 4994732,4598772,4631199,3712914,3470183,4426912,3739658,4458256
3650366,4145266,4018951,3963329,4371205,4058858,4130316,4759301 4184172,4588675,4850317,4923932,4554910,4255064,4246403,3255797 5244098,4862686,4294472,4336735,4281592,4690714,3878591,4690737 4754659,4386380,4713399,4159826,4524480,5046725,4755971,4256041
5011599,4526867,4034748,4288110,4386234,4501726,4758469,4624772 4777510,4744582,4645334,5078175,4302214,4685225,4653032,5469455 4582052,4881834,4457796,3553182,3902266,4624438,4727304,4854018 4010256,3656764,4261927,4253549,4403719,4734891,4221843,4930501
4062864,4684782,4936347,3560580,4577202,4588505,4576218,4119588 4390037,4719200,4036866,3794837,4270964,3669503,4810126,5015661 3973472,4853824,4369695,4130858,3834159,4264912,4303112,4292758 4485196,4710464,4218979,4344473,3303704,4900887,4316093,5048475
4150864,4033713,3560962,3824609,5529606,4469498,4315159,4409919 4160429,4047641,4346205,5215048,4454398,4072531,4379304,4919042 4247140,4796446,4823993,4077061,4361762,4326005,4668655,4800873 4229347,4729469,4128130,4439043,4649229,3943746,4358185,4053962
4464441,5231204,3189507,4363064,4398840,4935043,4866815,4254961 4025430,4493126,4393863,4626875,4645823,3942053,4909769,5153440 4428524,4396496,4687927,4102671,4767397,4329784,4147771,4369309 4503825,4418420,4023035,4773433,4501499,4268557,4661631,3993597
4657985,4722621,3803453,4034413,4205350,3935835,4517313,4154136 5005015,4335283,4240063,4910581,4113270,4988825,5117846,5123262 5120889,5286561,3537093,4497858,3864591,4588426,4784996,4163347 4299500,4587667,3982974,4702472,3448967,4510202,4312311,4511994
4105037,3799079,5353190,4615132,4392928,4630433,5175485,3750947 4004784,4179766,4582243,4545961,4479307,4806605,4790388,4807420 4133936,4688445,3833534,4517673,4780526,4414677,3953083,5016127 3599456,5180337,4740802,4139674,3737819,4609644,4659317,3578375
4819284,3856840,5076715,4007131,4122942,4015918,3900060,4518449 3860042,4549406,4994811,4763494,4322683,5321314,4161797,4531415 4573985,5246286,4286599,4202296,5127990,3857469,4490426,4108781 4168441,4183346,4611222,4159997,3716935,4329370,3682680,4278084
3596984,4749077,4157670,5082211,4702526,4703294,4448136,4497881 4562631,3785901,4195986,4429891,3748513,4326178,4154815,4660433 5149978,4397974,4853613,4309574,4125685,3448208,4332546,4481270 4829620,4390778,4879256,4491272,4541349,4558937,4410840,5617591
4591565,4827694,4618255,4525450,4746827,4373179,4911353,4232719 4360426,4785595,5001976,4754852,4478833,3735240,5256686,3829727 4396449,4755366,3928883,4966289,4525180,4854306,4629428,4261359 4610127,4208305,4452845,4968032,4983083,3865664,4395004,4709841
4454682,3857212,4536676,5177537,4066529,4096033,4329452,4028007 4312758,4203155,4181516,4931851,4607624,4081712,3529852,4642084 5169683,4790877,4815305,5000149,4714862,4175329,4113654,3638115 4313492,4525042,4043137,5493687,4818471,4450712,4214771,3410169
4249832,4043995,4632788,4623486,4652125,4703406,4254819,3653395 3794075,4557541,5036821,4445488,5110499,4114524,5161618,5084350 4594729,4976601,3604196,4992251,4631562,4338498,4331900,5405675 4679690,4343550,4586927,5373104,4462751,4154091,4338511,4613550
4411273,3374566,4440344,3901553,4732407,3897480,4687954,4563468 4561286,4458583,3882767,4677596,4597474,3958216,3901663,4439010 4265625,4627589,3577968,4247423,3691092,4156748,5247924,3801215 5101092,4183613,4203995,4892327,4902017,4246833,5226291,4103642
3966639,4601795,4077208,4723746,4011663,3617322,3494644,4311094 3963865,3814153,4390375,4385188,4075577,5137577,4850212,4697114 4267924,4615374,4329833,5001067,4681261,5239306,3952383,4916337 4442285,4050422,5567796,4143341,4249934,4851738,4818958,4870919
4042970,3815116,4963657,4089344,3893360,4731784,4323279,4170401 5092275,5089990,4814244,4990266,3717941,5301537,5045735,4502414 4298636,4221207,3871008,4181867,4830534,4852008,4162008,4449905 3480304,5039179,5167567,4050405,5026771,4460227,4696560,4537558
4631143,4375250,4413262,4591809,5026803,4253750,4420266,4635297 4435961,4777013,4161697,4639895,4074340,4490747,4326827,4075614 4678722,4834816,4206853,3571739,4680509,5178116,5015730,4443386 4421721,4370353,3909416,5034689,4849594,4634454,3696765,4746784
4064577,4458459,3716621,4060807,3860434,3749663,5189278,4212156 4037393,4123037,4214492,4443142,4410413,4367862,4183389,5087983 4501034,3802340,4923876,5032224,3936028,4395169,4558944,4564279 4811165,4587671,4326883,4799140,4755809,4233002,4425940,4307008
4283605,4817711,5519116,5243823,4326505,3846064,4775163,4284688 4873308,4074080,4375891,4451908,4768535,4797182,3927712,4610503 4462214,4775317,4485890,4556983,4006975,4284002,4863872,3665651 4359524,5506201,4683748,4449247,4481244,4846474,4410222,5028722
4155607,4592488,3746121,4504559,4105364,4516522,4073796,4396811 4643273,4590590,4448425,4218544,4318905,3491767,4599079,4666660 4022342,4543512,4915303,4932717,4951033,4969404,4701071,4841229 4766219,4307794,4194068,4396477,3966572,4559117,5102332,3628075
5244600,4092402,4272839,4455717,4161504,4158935,3665796,5175089 3778216,5016641,4606160,3854117,4375691,4861998,4534380,3798793 4613277,4417539,4125391,4557622,4433492,4305623,4160538,3899185 4871685,4658349,4353672,5009092,4871071,4189248,3608831,4490967
4324021,4384674,5039634,3794125,3918144,4592058,4099473,4766034 5631203,4112305,4545061,3678455,4706377,4636500,3769436,4971142 4110121,4424188,4800545,4977175,4501219,3826460,4408337,4813634 4680602,4556134,4896617,4614450,4118601,4452873,4294016,4757652
5029535,4903273,4000752,4688695,4145129,3790141,4509678,3966653 4716058,4478227,4892613,3730170,4516256,4193132,3614688,4526592 4168380,5256620,4715326,4669601,3668478,4739787,4598192,4387814 3983266,3726355,4633055,4120639,4800485,4455213,4855464,4562550
4766265,4026710,4584177,3360271,4796648,4776313,5253731,4540643 4920871,4258737,4360263,4748225,5225455,4478411,3961906,4543883 4954827,3496489,4493830,3770832,4600398,4635087,3851731,4338582 4827579,4790075,4458365,4634064,4621874,4469410,4924105,4089089
4596167,3906247,4576554,4116197,4965712,4755644,4721144,4292140 4450301,4034123,3869593,4191959,4264972,4610474,4359954,3757661 3823484,4497305,4690552,4314852,4506833,4851206,4636498,4256932 4388723,4341022,3972073,5114429,4646085,3660326,4044083,4418438
3959803,3941800,3811432,5140672,4019085,4635095,5181546,4661632 5401470,4853692,4678073,4105350,4707552,3951998,4198507,4660939 3814381,4127362,4306089,4286556,4845281,4768568,4519756,4244413 4596636,4772295,4410728,4135799,4262679,4389139,4436889,5130147
4396900,4179566,4763105,4478851,4459150,4772166,3646197,5390918 4095347,3867809,4479757,4148959,4151301,4424241,4683435,3948479 4975349,4798113,3936682,4259956,4600043,4582756,4509314,4704318 4203323,3941976,4854818,4739611,4431321,3836548,4510236,4138183
4935519,4447535,4516659,4408524,4320690,3766717,3927001,4052880 3873699,5020761,4603846,4782126,3782858,4533714,4324822,4019965 5005965,4472169,4602802,4468013,4825216,4458260,4315262,4067422 5457299,4573617,4491777,4559275,3826761,4239950,4128698,4381460
4584947,4380227,5110879,4612163,4449425,3744215,4361803,4257061 4524303,4731127,4118967,3959423,4354524,4418111,4791277,4234284 3637365,4122010,4011496,4696132,5137014,4547581,5250173,4422726 4649688,4603232,4639150,4351362,3866197,4664179,4889332,4624430
4107759,3882686,4051701,4442082,4301034,4140163,4635270,4000106 4067030,4172175,4751980,4691692,4139139,5380121,5232329,3803961 3712090,4424622,4242370,4610796,4279140,4332190,4765737,4505279 5413208,3950427,4874098,4806746,4661059,3542617,3919861,4397171
4302926,4862698,3746164,4918971,3991686,4836654,4552087,4279551 3756778,5017215,4622773,4673948,4626413,4026996,5188134,4469008 4333068,4266230,4123440,3658423,4368655,4685164,3977779,3233090 5180899,4161204,4996264,3808324,4422701,5331156,4293724,4188871
4902999,5015648,4121302,4011546,4106567,4903031,4483195,3670004 4405188,4283040,5214816,4521107,4526727,5205952,4370238,5300627 4186705,4592265,4279898,5099450,4322979,3963640,4788237,4361639 3496484,4664868,4288138,5338387,3876890,4467763,4843206,4671400
5006887,4693194,3603557,4482020,4115805,5277694,5358807,5308328 4985346,3608744,5386738,4249360,4050755,3725519,4433232,4064545 4981377,4718155,4391124,4204538,4756076,4793945,4606756,4559677 5031245,4649962,4197699,3703346,3923776,4553712,4274698,4948508
4792717,4370488,4422986,3915506,4046741,4724908,4194767,4309171 4778043,4941131,4764372,4405504,4310151,4313760,3848529,4454234 4420865,3933783,3814697,4359521,4493162,4045090,4317751,3972020 4598470,4920106,4440941,5842386,4187715,4318877,4863601,4114918
3864925,4070482,4268060,4531830,4483933,5223923,4282714,4829007 4688908,5302924,4017182,4716099,4236766,3921992,4553458,4168518 4819680,4423712,5167090,3690778,3680305,3474850,4356708,5195324 4457364,5119627,4644682,3720893,3892782,4437342,4310359,4024804
4273755,4102049,4006439,4226517,5408720,4409424,4020440,4235395 3718123,4209284,5142636,4086822,4334745,3791174,4499396,5111549 3765369,4897243,4201762,4507132,4974616,5168415,3892238,4123605 4390534,3859158,3982126,3524581,4788107,3932019,4312418,3665508
4473203,4544763,4732944,4298407,4412197,4359359,4834201,4730834 3766704,4697429,4035486,5292695,4524667,4941157,4248623,4628947 4205501,5077162,4111703,4235778,4668390,5362081,3868441,4291992 4185216,4392863,4907555,3800478,4331554,5025336,4615131,4718936
4147961,4541906,4743330,3449028,5389497,3934152,3683335,4224320 3955001,4710434,3823958,4893036,3992633,4174498,3834852,4509130 4758928,4660886,4890528,4619788,4709452,4659165,5182443,4460501 4545441,5190642,4365942,3858511,3570439,4192267,4702326,4663700
4353901,4850907,5032583,3389403,5071264,4936783,3985177,4877193 4068103,4906294,3772470,4268380,4826472,3738361,4367062,5183052 3856941,5079022,4330923,4541725,4463132,4385724,4916731,4882837 4084809,4724375,3946915,4047888,3692280,4464541,4735234,4971904
4401288,4050293,4006422,4347914,3967171,4031702,3942290,4666162 4568395,5209950,4525120,4285677,5129488,4231600,3959022,4194318 4178993,3558848,4335840,3624384,3750295,4778792,5285246,4230661 4662146,4894860,4870781,3553727,3768539,4654642,3806897,4150600
5225489,4963123,5491452,4708820,4116497,3860441,4035851,4459097 4175921,4767719,4684164,4616379,4840013,4651702,4572907,4943332 4484924,3360089,4506767,4047348,4774449,4449425,4129011,4964875 4546189,3974996,4262205,5094532,4269638,4021814,4262142,3991915
4242236,4522043,4436157,4640839,3706136,3856428,4078764,4795964 4516007,4523157,4505979,3900854,3669283,3895525,4638349,4078866 4101062,4528802,4738704,5159303,4911165,4267012,4619750,3997269 4046219,4637323,4669481,4406276,3555710,4910411,4069912,4848374
3779874,5057459,4414743,4600664,4399332,4465676,3728652,4052703 3869492,3690694,4305349,4693281,4885335,5680795,4036749,4498599 4986743,5102370,4512804,5169016,4093614,3730579,3996181,4596099 4377934,4933175,5142043,5236447,4247237,4517280,4016702,4611825
4465499,4417147,4496246,4189638,4338271,4990568,3573840,4887663 4554582,3831362,4371671,4868776,4926024,5256097,4696804,3878194 4665282,4624299,4571621,4513226,4496542,4460334,4995536,3485003 4446792,4234261,3720978,4302513,4584237,4430281,4628874,4065933
4631696,4611407,3972988,5373170,3689315,4788339,4142545,3978170 4463186,4355857,4581085,4465664,4651431,4620364,4156042,4927816 4621166,4010546,4485591,4428316,4910202,3506942,4631583,4003591 4871204,3944514,5013485,3809347,4152113,4510025,4291441,5515828
4354547,4701258,3951472,3855026,4736971,4161568,4925538,3803758 3944919,4658130,5231885,4073957,4520297,4218940,4855843,4541106 4576387,5456574,5230867,4937998,4179485,4212888,4627281,4538762 5016837,4436719,4689197,4944775,4672190,4106344,4321481,4711605
4593826,3884108,4863225,5048558,3798565,3979852,4379419,3946171 5253855,3962851,4384977,4059613,4522600,4783826,4959863,3987639 3880934,4789744,4036299,3782302,4708768,4518914,4403681,4684431 4387151,3792192,4122628,3627176,4511059,4644186,3900999,4918603
4135717,4213582,3773308,4305546,4667301,4344917,4497961,4826931 4624280,4272548,4432307,4845177,4901471,4803930,4374287,5331677 4141624,3826901,5343387,4550529,4879932,4689498,3868124,4008814 5096376,3772886,4182803,4524280,4522850,4467697,4745660,4226065
3809592,3693691,3758419,4612634,4216831,4015167,3783160,5124370 4437856,4230389,4166385,4065948,4472381,4112316,4176181,4375272 3933418,3919197,4476611,4326791,4799226,4285922,4430526,4274586 4689959,4194926,4730924,4247524,3740312,5100380,4866817,4081182
4799143,4398674,4891885,4363045,3648999,4647746,3807985,3904880 4878243,4669130,4949764,4912404,4307203,3999590,4757164,4438508 4472731,4264962,4368580,4104507,4275599,3527011,4202884,4182791 4575201,4324270,4341556,4194973,5147857,4155208,5025505,4077964
4785554,4927169,4589410,5283494,4557133,3914498,3674084,3473794 4647060,4071618,4560998,4217715,4409117,3966741,4288485,4355440 3567985,4675960,4984512,3839461,3450839,4299482,3842365,4118869 4136936,4439536,4709520,3516345,4239380,4520619,3435983,4140292
5328461,4193719,4941860,3977394,3497246,4532053,4747074,4187472 3743183,4168710,4558754,4369022,4938272,4703863,4486642,3869764 4731274,4226221,4274850,4939690,3945489,4485475,4934976,4665362 5610357,4456307,4414460,3856058,3799822,4740814,3903278,4468316
5107488,4599979,3715796,5012058,3828288,4007117,4284591,5191391 4394809,4846913,3606814,3897066,4695080,4730676,4780662,4526690 4456850,5256651,5369751,4324939,5140108,3590854,4178936,3628974 4510144,4542548,4759483,4691054,4191772,4530455,3470633,3822710
4941997,3658937,3655722,4091040,3798545,4525837,4984218,4978681 3847233,4758665,4080662,4191686,4716009,3653542,4215284,4417099 4102673,3752726,3772023,4205220,5016108,4113746,3601159,4498830 3770460,4944512,4430033,4853995,4009286,4181051,3845819,3953106
4082083,5316903,4200452,3651301,4337286,3739525,4218750,5029298 4842641,4874185,4715311,5112520,4830955,4719383,3811772,3708471 4713439,4828639,4625642,4838079,4436807,4277940,3451821,4956117 4431807,4596326,4023932,4386616,4082137,5069619,4631484,3604773
3948173,3784630,4533759,4555815,4057255,5010998,4048839,4119439 4454287,4198027,3909608,4255592,4532754,4506598,3937981,4661732 4548776,4157916,4926208,4497531,4819671,4136897,4351141,4372072 4305866,4317489,4902321,3681805,4086969,4276378,4996932,4631116
4538224,5270230,3720524,5276899,4027863,4313871,4528975,4150270 4744000,3675425,3747191,4486746,4667403,5207959,4671433,4737255 4679056,4677093,4504038,4439459,4534963,4335134,4239583,4477506 4520992,4627815,5148988,5291899,4572189,4168463,4254331,4588916
4245226,4082589,4830909,3829327,5300049,3992571,4289438,4685239 4165174,4055893,4128999,3994029,4734850,4478900,4967026,4286691 4647404,3854793,4952243,5095266,4160242,4317187,4878552,4363402 3978493,4846021,4896539,4434177,4288762,4315368,3926450,4237374
4871242,4390317,4005020,4828994,4184569,3964499,4736431,3982350 3678212,4318407,4524299,4500389,4854852,4675022,4788314,4391104 3993937,4489167,3852429,5044108,4522127,4297677,4165526,4138450 4458920,5289038,4056400,4642592,4584291,3895777,4715219,4964414
4247573,4263180,4872289,3965275,4605172,3878627,4524297,4664998 3783670,5255511,4624895,4613132,4459306,3693513,5185351,4596991 4450382,4036442,4242049,4827860,4759707,4612592,4050317,4648481 3770347,3967759,4386914,4804509,4706149,4309168,4910323,4271492
3881032,4060106,4467663,3713647,4100703,4024645,4948777,3789391 5178322,4066400,4901890,4237574,4668787,4324523,4737560,5081811 4377708,4333425,4087510,4110640,3633563,4503186,3896961,4523102 4985655,4733521,4247630,3958470,4375705,3786525,4678812,4662148
4571127,4681197,4589075,3702501,4849699,4046867,4377187,4214750 5085628,4589939,4997815,4220073,4473009,4956514,3943501,4833060 4325460,4475864,3907570,4009227,4406052,4744103,4469010,3982001 4386223,4578310,5029580,5186378,5313531,4398168,3939716,5676192
3967383,4647210,4544099,3965223,5287533,4455756,4212832,3831880 4370322,3747141,4079425,4858725,3893509,3668673,4969930,4536770 4793884,4162102,4477308,4084722,4177141,4887117,4503073,4655183 4407888,5081000,5054901,5163584,3830662,4570854,5033117,4867217
4307452,3691157,4426680,4647918,4586396,5622893,4018053,5061700 3939081,4886567,3724431,4309764,4914266,4366003,4636681,3868615 4385099,4271023,4338922,4465595,3718145,3988506,4570878,4208033 4789098,4266221,4264918,4353344,4876648,5452429,4839007,4447517
4083237,4451675,4872362,4801217,4202834,4075675,3653956,3728856 4817718,4914430,5355641,4226534,4866761,4208011,4103441,4729775 4015539,4108312,3350863,3899503,4792873,4900005,4313681,4932817 4790814,4873346,3947125,4155529,4298032,4307936,4449593,3546730
5283309,4524504,4029480,3579285,3943640,4701050,4887165,3988222 4636518,5202421,4642207,4254431,4679363,4488093,4452350,4521341 5080944,4351659,4531261,5109920,3727089,4199664,4593191,4764309 4780183,3758872,3511562,4127753,3849079,3882588,4426099,4262771
4549767,4735617,4436798,4429637,4228216,3794351,4193957,4259939 4099941,4132335,5115672,5058280,3873034,4409578,3981252,4610970 5022750,5137753,4392026,3773123,4079508,3857686,4425972,4098104 5152553,3915187,3863461,4353069,3764785,4954417,3518484,4771230
4541590,4262515,4768447,4850916,4094147,3947986,3681273,4194230 3534096,5153943,4587245,4212368,4309104,3900392,4605495,4557494 4639203,4201538,4906393,4185044,3846701,3935701,4881115,4361600 4080563,5071869,3953451,4758575,4875270,3750081,4124099,3785744
4726934,4592169,4286152,4685420,5240429,5335292,4872836,4262519 5171341,4462332,4779526,4821659,4120454,5123664,3781995,4860858 4531437,3783928,4545678,4276737,4318593,3782893,4159460,4474094 4417012,4710936,4898959,4403258,3729781,4613010,4693573,4572675
4260053,4455367,4807273,5068606,3734277,4370162,4149558,5177178 4408567,3957565,3942995,4995521,4729828,4838671,4041209,5034143 4042672,3774759,4179628,3681607,4552821,4662507,5017328,4485207 4986031,3524017,5326101,4351458,4477475,4561495,5330367,4809194
3974669,4489757,4073952,3658526,4298722,4257882,4594137,4701919 4079995,5175264,5153302,4195290,4437752,4143976,4817656,4371436 3960937,4204897,4605266,4486708,4357232,4390982,4330937,4501617 4161312,4174716,4012180,4324444,4191394,4831013,4049972,4376655
4886526,3504503,3804540,4605790,3607274,4379793,5337769,4070276 4617050,3829842,4530904,4298228,4516338,4021450,4763798,4934887 4201830,4595596,4501586,4226825,3825825,4679980,4029590,4605290 4793544,4516422,5020544,4300849,3791991,4047124,3903596,5091356
4501776,4047490,4629807,4400778,4027216,4875227,3539624,4641346 4489707,3798886,4271996,4130775,4575472,4904202,4685674,3949281 4353606,5359829,4816318,4114089,4479364,4720126,4812905,4947774 4072608,4744250,3435498,4671721,4258182,4118027,4366247,4331069
3847226,4357998,4615072,5384958,4837173,4615880,4539652,5048567 4906582,4734521,4911979,4253457,4458216,4380587,4007385,4323052 5197753,3888937,4584525,4515706,4702274,4950257,5201306,4346639 4436280,4845104,4325525,4309684,5280693,3950229,4055557,4755154
3786974,4125114,4292557,5062930,4532966,4882370,4216870,4545758 4694003,4590482,4760669,3824158,5062129,5120137,4413915,4431924 4533214,4465479,4235186,5631989,5225944,3846106,3919602,4162876 4385131,4681067,4418858,3863290,3711108,4470859,4523758,4737376
5023098,4575421,4170539,5352728,4282154,4201601,3716322,3499644 4633458,3689604,5389207,4170449,4217563,3915253,4407096,5409361 3918144,3400484,4775584,4585473,4100642,4952815,4552177,4007894 4239389,3983623,4809712,4966144,4279325,4304644,4790289,4628196
4170640,4834562,4270190,4208821,4094629,4370624,4491083,4208712 4937784,4227717,4518722,4259022,4239868,4619801,4717226,4390261 3923955,4587952,4698971,4511692,3718761,4952119,5345908,3954243 3839294,4159716,5138539,4298435,3578415,4676439,4450873,4343050
3614486,4516189,4772625,4268875,4636793,4476253,4311787,4238284 3981116,5003248,4169833,4086689,4767986,3895321,4391969,3853358 4252826,4647283,5299865,5003391,4806775,4401906,4891967,3820085 4747895,4779070,3960262,4723092,3783953,3914763,4403946,4475884
4505031,4494248,4183652,3429865,4047639,4295911,4299981,3967745 3740035,5297069,4046835,4632595,4958862,4016157,4759064,4654015 3942328,4739321,4802518,4025595,4199530,4376098,3791582,4335332 4817892,4634764,5454031,4411611,4783221,4941635,3868340,3801053
4034120,4271854,4376582,4277912,4714954,4049700,4272817,4310130 3821278,3866626,5082285,4711084,3972268,5076699,4596046,4705570 4641012,4464792,4094372,4589505,5053968,4288863,3652809,4505677 4066283,4018442,4313926,4097753,4266593,4546600,4121414,4192338
4663474,4703748,4495926,4511202,4836157,4691518,3627161,4763493 4430082,4261172,4403228,5250968,4917723,3676578,4920116,5237053 3919753,4324891,5247242,3480546,3606877,4004339,3325409,5010857 4196345,4559640,4220666,5065470,4390745,5050219,3580169,4359713
5185975,4848014,3867664,4870591,4843523,4773415,4980826,4602468 4211070,4539330,4737806,4069393,4101195,4624376,4191434,4556006 4034742,4639760,5236168,3985450,4137986,3781918,4810588,4568611 4477935,4113294,4205970,4406370,4389208,3777535,4438380,3758803
3994760,4106517,4771939,4228462,4885489,3976288,4920694,4886940 4101410,4060959,4293132,4481908,5063375,4405021,4440118,4882062 4492008,4540796,4596749,4610159,4027992,4841038,4159235,4275092 4399869,5027043,4416037,4617934,5226448,3689180,4354941,4686332
4868128,5091784,4012212,4284764,3633325,4373930,4700906,4074478 3937534,4006317,4000874,4440893,4577960,4001435,4986474,5301831 3586715,4206304,3971494,3951533,4633496,4162221,4808830,4328769 4426892,4089426,5169527,4353912,4474485,4581881,4477372,4692052
4981954,4457440,4197795,5017373,4443015,4474754,4021447,5123866 4984603,4239460,4409810,4358924,3893895,4447726,4186870,5169466 4790365,5193841,4681384,3818329,4613057,4337729,3893290,4166931 5269873,4899654,4017113,3922241,4690993,4304684,4725366,3941296
4598280,4863551,4645921,3965250,4350242,4283419,3673136,5314430 5169892,4144747,4106176,4388578,4725150,4107445,4450070,4725801 3535198,3482997,4924056,4587876,4372101,4505704,5084265,4020147 4300259,4321837,4690359,3966104,4132870,4788672,4112253,4824759
4224867,4184994,4039765,3992737,4188618,4955778,4710297,4529586 4905461,5070988,5379081,4098878,4023453,4318306,4683436,4588912 5025823,4149326,4282100,3949638,4679387,3545712,4402916,4282367 3776890,3788810,4119913,3967940,5175330,4265335,4400173,4716031
4068691,4467857,4115956,4691520,4518062,3854588,3837592,3946172 4009212,4120000,4930825,4408307,4357205,4580583,4253332,4391888 4614254,4241930,4021838,5353163,4028099,4303140,4711199,4619342 4195573,4404836,4472640,4514016,4427387,4244672,4879898,4621877
4043686,4156087,4780697,3964509,4293611,4003833,4554757,4242752 4816650,4566176,3931762,4865236,4057579,4105938,4100217,5303493 3469277,5154433,3928245,3574952,4374850,4375568,4668396,4889191 4724077,4352457,4513062,4014535,4044333,4300823,3521701,4325793
5095887,5360010,3891888,4246860,4110317,4964839,4641994,4095994 3852795,5059935,4321690,3886591,4360620,4098508,4818657,4140246 5222078,5215211,4028931,4507357,4161645,4793944,4081167,4840955 4329767,4483763,4282302,5080562,4429372,4103040,3492075,4951880
4884792,4513647,5485042,3506831,4902301,4467095,4801764,4802531 3672891,3725832,4373116,4264895,4346018,4454969,4307268,4485902 5123214,4390065,4661595,5139500,4446345,4323152,4629785,5013340 3636896,4812058,4214975,4652420,4362822,4151167,3624208,4055253
4593492,4843307,4304886,4094567,5426085,3722829,3725909,3946734 3986120,3923006,4257553,4312442,3852171,5091730,4720592,3636257 4130695,4132187,4186482,4137987,4609649,3620355,5274376,4000872 4801636,4576931,3963198,4605241,4953981,4748921,4416928,4225490
4855453,4764974,4311981,4005641,4778565,5383073,3699577,4896882 4152918,4450085,5077786,4389805,4711365,4638117,3895443,4122129 4678560,5089105,4974399,3863921,4216620,5156870,4544541,4240803 4126134,4263754,4076647,4032693,4033214,3718042,4237953,4882153
4987433,4445944,4640262,4084311,4342827,4269351,3945903,4992064 4787516,4438562,4562578,3954249,4383844,4698367,4252886,4538162 4572355,3885193,4122281,4744141,3848893,4553580,3847145,4737435 4451468,5230834,4713081,5029821,4878884,4333641,4319796,4105132
4451507,4414792,4872537,5126762,3684306,4728873,4444615,4501341 4597226,4769042,4325592,4853690,4338620,4829839,5025756,4965556 3960695,4572634,5308098,3936876,5193207,4729292,4467389,4489615 4430964,4449433,4657782,4723541,4376010,4295653,3890302,3870015
4127418,4904287,4383718,4851650,4118602,4000013,4965664,4997785 4967288,4395425,4256180,5027583,4268250,4289436,4427909,3849674 5173580,4048883,4244602,3909623,3792894,4395717,4029531,4701277 3691729,4819177,4893776,4701830,4516684,4160695,4254254,4104776
4737624,4324445,4459944,4450696,4816401,4625984,4258290,4627298 4847979,3291707,4463659,5410060,4497432,4783589,4808141,4441378 4237924,3794251,3801896,4855041,4400717,4763555,4184950,4693411 4489494,4728866,4800684,4559633,4648377,4732652,4610168,3841899
4239080,4386580,4219871,5250671,4037467,4688864,4422890,4368737 4725156,4881206,3585302,3947241,4681093,4541552,4266482,4855019 4574648,5332768,5195725,5111353,4391693,5023138,4301211,4185585 3946717,4467070,4805176,4049841,4923329,4408363,4413170,4253993
4112559,4756131,4130749,4685782,4243550,4629519,4786675,4068659 3947727,4219532,5000853,4458796,4149406,4220208,4826578,5238964 4409785,4776719,4659553,4045427,4696245,3942082,3772251,4910760 4314933,5007396,4331213,4925558,3758987,4536546,4129881,3950444
4727009,4262500,4190904,4504363,3444931,4627374,4192489,4694177 4309242,4709585,4219698,4809689,4664633,5093086,4857475,5256749 4070077,4249290,4471772,4569691,4500473,4349081,4872020,4573460 4898044,4200607,4699442,4510110,3922118,4728683,4191757,4156388
4548603,4925251,5032095,4699621,3614648,4520783,4596809,4000303 4450403,4547503,4576580,5487101,4389131,4010646,3826416,4039363 4737333,4604646,4707373,3725734,4344908,4125396,4288340,4382896 4321709,4416519,5292951,4147614,4836468,4822534,5373095,4175501
4640703,4732544,3763053,4674385,4767946,4761515,4142065,4435891 4020020,5347467,4576062,3706618,4509482,4570544,4681778,4352405 3610124,4180713,4462367,4217031,4918591,5433848,4551803,3965018 4536256,4474302,4973216,5106573,5092436,4386491,5086465,4046954
4414309,4629147,4361867,4610831,4916147,4515853,4845607,3819859 4462021,4071234,3967804,4518277,4512915,4507197,4188458,4679222 4409299,4439744,3858439,4683085,4433697,4342975,4404137,4527920 4889103,4544855,5178366,4417183,3649148,3876406,4634441,4196795
4316677,4505206,4849067,4935130,4571432,3867434,3764190,3783131 5304256,4594244,4578259,4686431,4427094,4517613,4559483,4155355 4759978,4130135,5000981,4887670,3978195,4268773,4269188,4426458 4661809,4584939,4509263,4612617,4245132,4298863,4321966,4064989
4376771,3499702,4256041,4510196,3993939,4206666,4967926,4548120 4342992,4241383,5320221,4177330,5053961,4861030,4516682,4625363 4898666,4179968,4245380,4554856,4334016,3867055,4680777,4321179 4760011,3620470,4450952,4511656,4737994,4886153,5159265,4380323
4218345,4503988,3657842,4552621,5134903,3677842,4448255,4365699 4277841,4034560,3826266,3884592,4063563,4029763,4390719,4948264 4159957,4956237,4909449,4144959,4577754,4886891,4577717,5379037 4294635,4454251,4632458,4594992,4320692,4767781,5008559,4754071
4492952,4829907,4450978,4291891,4359552,5157367,4242400,4805034 3970756,3828591,4318867,4630084,5041511,4287529,4672094,3813175 4472266,4592559,5154603,4430942,4007247,3894326,4535171,4785749 4062134,5286392,4412455,4317619,4979570,5027343,4246633,4077590
3594766,4774748,4741392,3611124,3845575,4599134,5493266,4572897 4374247,4949767,4485961,4221354,5025735,5310480,4884111,4989732 4591801,3976587,3512954,4186449,4535143,4495459,4690114,3968547 4942814,4355456,3824288,4081700,4283682,4106530,4284479,4287846
4421858,5204938,4273121,4722538,4629197,4917624,5139599,5088437 4715214,4209926,4946918,4666067,4749852,4191701,4872975,4780539 5189747,3848721,4262246,3814249,4626889,4499606,4719929,4530702 4176148,4708731,4334860,5229049,5041742,4223079,4377993,4430148
3888518,4903276,3799792,3866310,4628053,4736058,5198487,3446292 4523594,4564870,4691893,4935558,4514778,5006890,3805068,3817225 4368624,4394464,4998446,4167473,3687939,3812868,3942084,4534736 4414672,4671784,4501010,4651404,4549989,4339490,4504215,4023701
4295388,3652537,4018827,4641577,4361352,4196828,4304643,4260016 4428209,4167351,4925382,4210491,4219000,4607116,3702034,4974042 3975184,3941601,5184624,4372759,3865293,4336933,4434536,5001322 4771491,5136362,4858479,4439480,4014757,4208980,4154003,4763119
3906284,4621733,4074597,4383042,4061513,4985837,4452595,3972095 4222097,3649648,4776943,4593523,4541783,4441159,4851941,4068476 4044147,3944637,3652051,3546080,5250501,4187444,4389538,4818806 3669658,5021849,4216039,3935410,4846493,4300393,4298014,4183464
3955718,4547900,4913911,4647730,4446939,4480390,4306488,5102211 3961127,4603129,5256766,4941322,3648789,4287574,5043956,4027839 4630368,4161949,4867324,4230782,3876616,4765591,4839494,5053199 4879527,4765191,4158578,4725415,4388234,4549497,4648024,3940177
5307039,3918885,4285290,4368886,3794167,4380957,4249110,3867437 4384451,3866326,3537665,4319701,4160403,3393578,4616952,4145862 3884945,4952342,4236062,5066465,4643325,5182545,4410959,4667015 3800078,4299548,5251931,4441756,4236029,5462087,4432176,4335164
5148700,4175721,5305415,4231318,4415059,4012014,4629862,4460876 4014361,4042892,3990426,4600346,4095069,5186583,4326013,4369450 3939829,4863373,4500335,4509143,4614390,4228803,5035760,3527458 4519984,5262963,4434984,4702941,4438513,4948713,5143678,4427012
4073392,5021025,5376364,4713264,3926875,5021420,4315458,4875460 4048708,4187420,4973307,4515857,4854386,3707487,4067044,4258692 4395405,5006545,4702122,3887169,4431401,3566822,3744192,4711892 3441454,4135009,4507881,3723954,4314765,5002478,4706500,4163100
4003092,4514955,3879757,3688258,4662803,4500721,4664138,4064976 5156712,4572985,4712632,4986062,4402889,5397239,4270993,5059248 4116051,4803051,4601890,4809666,4001254,4352000,4491534,4516478 4838706,4932077,4384136,4057035,5204967,4694481,3619874,4298534
4660051,4028130,4547602,4212448,4093778,4283987,4668031,4701158 4904923,4009236,4038229,3862234,4669598,4042486,4110418,4706214 4688418,4006395,4364737,4280230,4400867,4148061,4412479,4182184 4281374,4182252,4021998,4496396,5297013,4603122,4382895,4221084
4363991,4945990,4841810,5190810,4853496,4521085,3915423,4682590 4408103,4550598,4259367,4477864,4535728,4093371,4331170,4483774 4505160,4263464,3806644,4643993,4947557,4730282,4572173,3667806 3988318,3768550,4748665,4617844,4747844,3944199,4706129,4477760
4635305,3867650,4409951,4440361,3709019,3610729,4955299,4600877 3753345,4593070,3993380,5071722,4166732,5138067,4467143,4139113 4595269,4129747,4489249,4073869,4551766,4665143,4174314,4101218 3533537,3597528,3861796,3716046,3969361,3963302,3983720,4321756
3790358,3675018,4554168,4405103,3887679,4722875,4769276,4995753 4610389,3892233,4931096,4083489,3883767,3970547,5211427,3948849 4615140,4689757,4211684,4479857,4332106,5145806,3939857,4324300 4600189,4514281,4086075,4469315,4127875,4505501,4852080,4929416
3930159,4148065,4966705,4385480,5174921,4890037,4113706,4205432 4508001,4328572,3413135,4109790,4193369,4246325,5198778,3427342 4688587,4166157,4207481,5143458,4078477,4623809,4265614,5231576 5121762,4348569,4077144,4871830,4731838,4319397,3733275,3932905
3972433,5085632,5109700,4555451,4524572,4482568,4774019,4551479 5111137,4655345,4486348,4772489,4802212,4442500,4317986,4202747 4692846,4564633,4195606,4466539,3642437,4735986,3941665,3713357 4153364,5407565,4884625,4792133,4587632,4510416,5170441,4911472
3967940,4141826,4426627,4098726,4165053,4514747,3932978,4355528 3904295,4663197,4295344,4639059,4724676,4506520,4259457,4527407 3680767,4728325,4234979,4712561,3841185,4024932,4441529,5103955 4331363,4329177,4865327,3867418,4234703,4440216,5113462,4998200
5190446,4051370,5036746,4438733,4640385,5108666,4208413,3991575 4793695,3756738,3805902,4263103,4394504,4462397,4146549,3696872 4092305,5476664,3805086,4313711,4847717,4899339,4738203,4254450 4637888,4503979,4206863,4306261,4417199,4678235,4246546,4128341
5011328,4259060,3872895,4532725,4477190,4493255,3908025,4248555 4628921,3720192,4561704,4431451,4083978,4198522,3576648,4560391 4836552,4821629,4951313,3764670,4996592,3794688,3663359,4636660 4798275,4717464,3894867,4986673,4039018,4541565,4975913,4502173
4391763,5489229,3991806,4605020,3519287,4415845,4504509,4181886 4012419,3398137,4328172,5076772,4121055,4212206,4803270,5262473 4598426,4069107,5349982,5078062,5054716,4673394,4411106,4177121 4390834,4476758,4633868,4716577,4331929,5101846,3697858,3602640
4362846,5022893,4357789,5429983,3963272,4230995,4368924,4021343 5209330,4758827,4096609,4543345,4457536,4208714,4793781,4614229 4012405,5397790,3532592,4067067,4048690,3656794,4171107,3904971 3753383,4796985,4926289,4607364,4781352,4032456,4262103,4612801
3993511,4120456,4065676,3696627,4221694,5385925,4481524,4822356 4627266,3499725,4687557,4355278,4447322,5417260,3671838,5090566 3866880,4007589,4809173,4153691,3744534,4137626,5290321,4539873 4670550,4843077,5001875,4565106,4638744,4446948,4709617,4713564
4309240,3707654,4681077,4793017,3984797,5055556,4452948,3533684 5118934,4741417,4432330,4307185,4117932,4677171,5317054,5262431 5398008,3998175,4070764,3729029,4620726,4553688,5044405,5323130 4570874,4789681,4318776,4549348,4065597,3850873,4655006,3663522
```

### E.3 Aggregator (SHA-256 `0255771f0feaf53ccf158ddd57a4dc7afc51885a4c7674a9ff8ae93ced0a494b`)

```python
# r39 panel aggregator v1 (stdlib only). Usage: python3 -I -B agg.py proof.md
# Recomputes R, m', EN_LB, BW, B, N and log2(N/2812) from the two record blocks of Appendix E.
import sys, math, hashlib, statistics
from decimal import Decimal as D, getcontext, ROUND_CEILING
getcontext().prec = 120
L = open(sys.argv[1], encoding="utf-8").read().split("\n")
def block(tag, sha):
    i = L.index("```text " + tag) + 1; j = L.index("```", i)
    body = "\n".join(L[i:j]) + "\n"
    assert hashlib.sha256(body.encode()).hexdigest() == sha, tag
    return [list(map(int, w.split(","))) for x in L[i:j] for w in x.split(" ")]  # one window per space-separated item
def betacf(a, b, x):
    t = 1e-300; c = 1.0; d = 1 - (a + b) * x / (a + 1); d = 1 / (d if abs(d) > t else t); h = d
    for m in range(1, 400):
        m2 = 2 * m; aa = m * (b - m) * x / ((a + m2 - 1) * (a + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > t else t); c = 1 + aa / c; h *= d * c
        aa = -(a + m) * (a + b + m) * x / ((a + m2) * (a + m2 + 1)); d = 1 + aa * d; d = 1 / (d if abs(d) > t else t); c = 1 + aa / c; e = d * c; h *= e
        if abs(e - 1) < 1e-15: break
    return h
def ibeta(a, b, x):
    lb = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    return math.exp(lb) * betacf(a, b, x) / a if x < (a + 1) / (a + b + 2) else 1 - math.exp(lb) * betacf(b, a, 1 - x) / b
def tq(p, v):  # one-sided Student-t quantile by bisection
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - 0.5 * ibeta(v / 2, 0.5, v / (v + mid * mid)) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2
def bound(x, upper):  # one-sided Bonferroni-6 Student-t bound; windows are the units
    m = statistics.mean(x); h = tq(1 - 0.01 / 6, len(x) - 1) * statistics.stdev(x) / math.sqrt(len(x))
    return m, (m + h if upper else m - h)
# E.1 S6uv held-out windows 8704097..8708192 at the frozen cap c (stamp/gate-full law)
c = 489000000; cost = []; ret = []
for r in block("s6uv-holdout", "fcbcf5f7d79fbd5e7dc5a92e26fefea3f13ac439627bde01c052e41ed92e4dbd"):
    stamp943 = r[0] + r[1]
    if stamp943 <= c: assert len(r) == 2; cost.append(r[0]); ret.append(1.0)
    else: assert len(r) == 3 and r[2] < 944; cost.append(c); ret.append(r[2] / 944)
assert len(cost) == 4096
mc, ucb = bound(cost, True); mr, lcb = bound(ret, False)
R = D(math.floor(lcb * 1e8)) / D(10**8); m1 = math.ceil(ucb) + 6 + 5664 + 196
print("held-out mean cost %r UCB %r | mean retention %r LCB %r | R %s | m' %d" % (mc, ucb, mr, lcb, R, m1))
assert (str(R), m1) == ("0.99997827", 444072527)
# E.2 EN panel: 2048 windows 8600001..8602048, 8 claw counts each (completion indices 0,118,...,826)
en = [sum(r) / 8 for r in block("en-claws", "6702bf4e95cd13ba1efc0660ec6879b6ba7e06b0d101c30f7820a01864c76c6a")]
assert len(en) == 2048
me, le = bound(en, False); EN = D(math.floor(le * 100)) / 100
print("EN window mean %r LCB %r -> EN_LB %s" % (me, le, EN)); assert str(EN) == "4414590.97"
# Section 6 ledger (DIV and p_tail are the inherited constants of Sections 5.2-5.3a)
DIV = D(302963319369) / D(67108864000000); d = D(2) ** -40
lam = (-(D("0.61") - d).ln() + d) / (1 - DIV)
mu = 944 * R * EN * D(2) ** -32 * D(2) ** D("-74.368666")
BW = int((lam / mu).to_integral_value(rounding=ROUND_CEILING))
B = int((BW * m1 + 489005664 * (BW * (1 / d).ln() / 2).sqrt()).to_integral_value(rounding=ROUND_CEILING))
N = B + BW * 32 + 1100000000 + 2812 * 2**43; t = (D(N) / 2812).ln() / D(2).ln()
print("BW %d B %d N %d log2(N/2812) %s" % (BW, B, N, str(t)[:20]))
assert (BW, B, N) == (12481261422505394119694, 5542585300242994362398539901495, 5542585699643384617185830180599)
print("upward six-decimal time_log2 %s" % (t * 10**6).to_integral_value(rounding=ROUND_CEILING).scaleb(-6))
```

Measured output on this file:

```text
held-out mean cost 443455011.1437988 UCB 444066660.1166419 | mean retention 0.9999930171643273 LCB 0.9999782709059409 | R 0.99997827 | m' 444072527
EN window mean 4424756.5 LCB 4414590.972254899 -> EN_LB 4414590.97
BW 12481261422505394119694 B 5542585300242994362398539901495 N 5542585699643384617185830180599 log2(N/2812) 90.67102113981180818
upward six-decimal time_log2 90.671022
```
