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
  - **Superseded for pricing:** the 28-seed class-01 Bonferroni-6 LCB `2^-74.71347` is replaced by the 61,440-seed union-of-carriers panel bound **`p_tail = 2^-74.368666`** (Section 5.3a). The separately reported 99.9% (`alpha = 0.001`) single-parameter class-01 LCB is `2^-74.74164`; it is not the priced simultaneous family.

### 5.3a Extended union-of-carriers tail panel (this derivative's only priced change)
The class-01 tail bound is measured on **61,440 independent seeds** in five preregistered stages (each stage's seed range, estimator, aggregator and pooling rule were hashed and posted before its first seed: PREREG sha256 d6a46a60eac857d73bcc803c607e362676cb0b3d5c71ae5ec4f8b44765ac3c75 (n=512, seeds 100001..100512), 73fab15e07e42801d6792b1d305b3e297f30187f37bd9231018650a1fe63bb91 (n=2,048, seeds 200001..202048), 6d807efc6e98b8fc08c5cd9de5a9ecae7b0f89363d257c13d96c8ec44d0dfb9e (n=7,680, seeds 300001..307680), 7b052492775d0f4dde9c9234a565f1d5323260d70a5982074ed8ae858a8cfb2a (n=20,480, seeds 400001..420480), a78feb6af1147e6a2ffc780b00976429c4a1248f0a5b9a17a76598dd9e9ecbaf (n=30,720, seeds 500001..530720)). The estimator is a statistically equivalent rebuild of the 5.3 panel on this package's own SMC engine (`_smc`, `_finals`, `_verify_smc_hit` with their asserts; per seed 4 chunks x 40 batches x 2,048 lanes = 327,680 trials, `(a2, a3)` drawn by the exact `G48_W` entry weights and the exact per-group DP sampler). **Union of disjoint carriers** (preregistration v3, SHA-256 `0cc23ed2fb9fb0d1f08bff0171a0dec1a713ad5fd8af2cd7f62183f31d6431e5`, estimator SHA-256 `b61569f73b53ae5683d4a8dfae4f517cea081c7068800db6ebe99ecad3a5bc2e`, hashed before any union seed): on every seed, with the same RNG streams, the same estimator is run on the accepted carrier (`acc`) and on four further carriers of the same message pair that differ only in their rows 18..23 XOR words: `a18un`/`a18nn` (A18 XOR `c0000000`, A18 bit 31 of message 1 equal to 1 / 0, the row-18 linear check not imposed), `e20v`/`e20bv` (E20 XOR `03030000` / `07010000`, the same modular difference as the accepted E20, row-18/19 value conditions not imposed, their XOR kept). Every hit of every arm is a verified 39-round compression equality and is asserted to carry its own arm's rows 18..23 XOR words (and A18 bit 31 for `a18un`/`a18nn`), so no message pair is counted in two arms; the per-seed tail estimate is the sum of the five arms' class-01 estimates. Seeds are the units; the bound is the same one-sided 6-way Bonferroni `t_{n-1, 1-0.01/6}` lower bound on the linear scale. **Production cost of the added carriers: 0 word operations.** The algorithm's success test is the full 39-round compression equality of the fixed pair (`compress(s.cv,Wm) == compress(s.cv,k4_second(Wm))`, charged `2*2812` per W17 hit), which accepts a collision through any internal carrier; the per-hit XOR-word comparison of the estimator (12 XOR + 12 compare, plus 1 bit test) exists only to keep the panel arms disjoint and is not part of the algorithm, so the filing source changes only its ledger constants. No row-18 or row-19 condition sits on the production path between a W17 hit (filing source l.596) and that equality test (l.597-598); every earlier filter (claw filter on W9, the k4q screen, the rows 10-11 check) acts at row 11 or before and on message words shared by all five carriers, so the shipped walk reaches collisions through every carrier at the same cost.
- Pooled 61,440 seeds (`100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720`; `20,132,659,200` trials per arm; `t_{61439} = 2.935314`): accepted carrier alone `2,766,626` verified 39-round collisions (`691,329` class 01), class-01 mean `2^-74.438146`, Bonferroni-6 LCB `2^-74.4438298` (bit-for-bit the record of the plain extended panel on all 61,440 seeds, 0 mismatches). Union of the five carriers: `10,869,389` verified 39-round collisions (`2,716,974` class 01; 0 disjointness violations), class-01 mean **`2^-74.363259`**, s.e. `0.0018` bit, Bonferroni-6 LCB **`2^-74.3686659`**, stated rounded down at 6 decimals as **`p_tail = 2^-74.368666`**.
- Carrier shares of the accepted class-01 mean: `a18un 0.022300`, `a18nn 0.004185`, `e20v 0.008963`, `e20bv 0.017830` (sum `0.053278`). Union LCB per stage: 512 seeds `2^-74.426122`; 2,048 `2^-74.385446`; 7,680 `2^-74.378740`; 20,480 `2^-74.374333`; 30,720 `2^-74.370195`. The earlier 30,720-seed accepted-carrier bound `2^-74.4469693` (seeds `100001..420480`, `1,382,869` collisions, `345,587` class 01, class-01 mean `2^-74.438943`) is superseded, not pooled twice. The class-01 mean is stable across stages and lies below the 28-seed panel mean `2^-74.32531` of 5.3 (the 28-seed panel was on the optimistic side; the gain is the narrower confidence margin and the added carriers).
- Disclosed limitations: participant-run (no cryptographic `holdout_nonce`; seed ranges fixed and hashed before running); a statistically equivalent rebuild, not a bit replay of 5.3's seeding; the 28-seed 5.3 values are superseded, not pooled; the Bonferroni-6 family is unchanged (this input re-measured as a union of disjoint carriers). Evidence: participant panel records for seeds `100001..100512`, `200001..202048`, `300001..307680`, `400001..420480`, `500001..530720` (one record per seed, all five arms), with the runner, aggregator and the six preregistrations (SHA-256 `d6a46a60...`, `73fab15e...`, `6d807efc...`, `7b052492...`, `a78feb6a...`, `0cc23ed2...`). The exact per-block sufficient statistics of all 61,440 seeds (128-seed blocks: exact sum and sum of squares of the per-seed union estimate, class-01 hits per arm) are attached as Appendix E.4 (block SHA-256 `e0553a9c9a87a286e246528101f5e926362eb6b6e22855ff7f11dce435f21c15`); the Appendix E.3 aggregator recomputes from them the union mean, its Bonferroni-6 LCB and `p_tail = 2^-74.368666`, and uses that value in the Section 6 ledger. The per-seed estimate vector is bound by SHA-256 `a641265552d328b9ced197d5450a063cea8b7a60aae2559924d73adf2aff35e8` and the 61,440 per-seed records by their digest list SHA-256 `2298ecbe09f5f6e10c6f742a796b47c3d396c5bf97c4d55ac538e42ec5f3fe1d`.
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

## Appendix E. Panel records for `H-global-cost-transfer`, `H-EN-transfer` and `H2-entries`

Each block below is bound by the SHA-256 of the text between its fence lines (LF line ends, final LF included). The E.3 aggregator (stdlib Python) reads this file, checks every block digest, and recomputes every controlling statistic of these three premises and the Section 6 ledger: `python3 -I -B agg.py proof.md`.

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
### E.3 Aggregator (SHA-256 `c76e7db33019a908722aa1505cea18f215822362777ff68f31e7bf2685409c2f`)

```python
# r39 panel aggregator v2 (stdlib only). Usage: python3 -I -B agg.py proof.md
# Recomputes R, m', EN_LB, p_tail, BW, B, N and log2(N/2812) from the record blocks of Appendix E.
import sys, math, hashlib, statistics
from fractions import Fraction as F
from decimal import Decimal as D, getcontext, ROUND_CEILING
getcontext().prec = 120
L = open(sys.argv[1], encoding="utf-8").read().split("\n")
def block(tag, sha, items=True):
    i = L.index("```text " + tag) + 1; j = L.index("```", i)
    body = "\n".join(L[i:j]) + "\n"
    assert hashlib.sha256(body.encode()).hexdigest() == sha, tag
    if not items: return [list(map(int, x.split(" "))) for x in L[i:j]]  # one block per line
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
# E.2 EN panel: 2048 windows 8600001..8602048, exact sum of the 8 claw counts per window (window mean = sum/8)
en = [r[0] / 8 for r in block("en-window-sums", "751d3777fa7254fd16b3167d51e9b2407253f9da5984372e95eddf6142c67f81")]
assert len(en) == 2048
me, le = bound(en, False); EN = D(math.floor(le * 100)) / 100
print("EN window mean %r LCB %r -> EN_LB %s" % (me, le, EN)); assert str(EN) == "4414590.97"
# E.4 tail panel: 480 blocks of 128 seeds; per block: first seed, n, exact sum S1 and sum of squares S2 of the
# per-seed union class-01 estimate x (sum of the five arms) in units 2^-K and 2^-2K, then class-01 hits per arm.
K = 142
T = block("tail-blocks", "e0553a9c9a87a286e246528101f5e926362eb6b6e22855ff7f11dce435f21c15", False)
first = [r[0] for r in T]; ns = [r[1] for r in T]
ranges = [(100001, 512), (200001, 2048), (300001, 7680), (400001, 20480), (500001, 30720)]
assert first == [a + i for a, m in ranges for i in range(0, m, 128)] and set(ns) == {128}
n = sum(ns); S1 = sum(r[2] for r in T); S2 = sum(r[3] for r in T); hits = [sum(r[4 + a] for r in T) for a in range(5)]
mean = F(S1, n << K); var = (F(S2, 1 << 2 * K) - n * mean * mean) / (n - 1)
tl = D(tq(1 - 0.01 / 6, n - 1))
lcb = D(mean.numerator) / D(mean.denominator) - tl * (D(var.numerator) / D(var.denominator)).sqrt() / D(n).sqrt()
el = lcb.ln() / D(2).ln(); em = (D(mean.numerator) / D(mean.denominator)).ln() / D(2).ln()
pt = -((-el) * 10**6).to_integral_value(rounding=ROUND_CEILING).scaleb(-6)
print("tail seeds %d class-01 hits per arm %s total %d | union mean 2^%s LCB 2^%s -> p_tail 2^%s" % (n, hits, sum(hits), str(em)[:11], str(el)[:11], pt))
assert (n, sum(hits), str(pt)) == (61440, 2716974, "-74.368666")
# Section 6 ledger (DIV is the inherited constant of Section 5.2; p_tail is recomputed above)
DIV = D(302963319369) / D(67108864000000); d = D(2) ** -40
lam = (-(D("0.61") - d).ln() + d) / (1 - DIV)
mu = 944 * R * EN * D(2) ** -32 * D(2) ** pt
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
tail seeds 61440 class-01 hits per arm [691329, 689831, 687029, 219428, 429357] total 2716974 | union mean 2^-74.3632592 LCB 2^-74.3686659 -> p_tail 2^-74.368666
BW 12481261422505394119694 B 5542585300242994362398539901495 N 5542585699643384617185830180599 log2(N/2812) 90.67102113981180818
upward six-decimal time_log2 90.671022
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

`equal_g_keys.py` (SHA-256 `361cec60ddbcc4db2dfc33e9d45ea482842bcb3a62f81e406322e9c4865b3df5`):

```
#!/usr/bin/env python3
"""Enumerate Tuple-124's distinct (a2,kappa) equal-G keys exactly.

The imported organizer experiment is the frozen definition.  This file adds
only exhaustive path enumeration to its already-shipped per-class DFA.
"""
import argparse, hashlib, importlib.util, json, struct, time
from pathlib import Path


def load(path):
    spec = importlib.util.spec_from_file_location("r39frozen", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def group_keys(m, gi):
    cs = m.K4_Q[gi][1]
    C = [m._k4class(a3) for a3 in cs]
    V = [((c["C17K"]-m.s1(m.T124_W[3])-c["t16"]) & m.M,
          c["t16"], c["a3"], c["E11"]) for c in C]
    out = set(); entries = 0
    for K, T, A, E in V:
        dp = [None] * 33
        dp[32] = {(s,a,b,c,()): 1 for s in range(3)
                  for a in (0,1) for b in (0,1) for c in (0,1)}
        for i in range(31, -1, -1):
            d = {}; bits = ((K>>i)&1, (T>>i)&1, (A>>i)&1, (E>>i)&1)
            for s in range(3):
                n = len(m._K4LV[s][i])
                for v in range(8 << n):
                    st = (s, v&1, (v>>1)&1, (v>>2)&1,
                          tuple((v>>(3+j))&1 for j in range(n)))
                    z = 0
                    for x in (0,1):
                        for ns,_ in m._k4st(i,st,x,*bits,1,None):
                            z += dp[i+1].get(ns,0)
                    if z: d[st] = z
            dp[i] = d
        starts = [((s,0,0,0,()), dp[0].get((s,0,0,0,()),0)) for s in range(3)]
        entries += sum(n for _,n in starts)
        stack = [(0, st, 0) for st,n in starts if n]
        while stack:
            i, st, a2 = stack.pop()
            if i == 32:
                out.add(a2); continue
            bits = ((K>>i)&1, (T>>i)&1, (A>>i)&1, (E>>i)&1)
            for x in (0,1):
                for ns,_ in m._k4st(i,st,x,*bits,1,None):
                    if dp[i+1].get(ns,0):
                        stack.append((i+1,ns,a2 | (x<<i)))
    assert entries == m.G48_W[gi], (gi, entries, m.G48_W[gi])
    return out, entries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--meta", required=True)
    a = ap.parse_args(); t0 = time.time(); m = load(a.source)
    out = Path(a.out); tmp = out.with_suffix(out.suffix + ".tmp")
    h = hashlib.sha256(); distinct = entries = 0; groups = []
    with tmp.open("wb") as f:
        for gi,(kap,_,_) in enumerate(m.K4_Q):
            keys, ne = group_keys(m,gi); blob = b"".join(
                struct.pack("<II",x,kap) for x in sorted(keys))
            f.write(blob); h.update(blob); distinct += len(keys); entries += ne
            groups.append({"group":gi,"kappa":kap,"entries":ne,"keys":len(keys)})
            print(f"group {gi+1}/48 entries={ne} distinct={len(keys)}", flush=True)
    assert entries == 62955816, entries
    assert distinct == 9906695, distinct
    tmp.replace(out)
    rec = {"schema":"tuple124-equal-g-keys-v1","groups":groups,
           "entries":entries,"distinct_keys":distinct,"record_bytes":out.stat().st_size,
           "record_sha256":h.hexdigest(),"seconds":time.time()-t0,
           "source":str(Path(a.source))}
    Path(a.meta).write_text(json.dumps(rec,indent=2,sort_keys=True)+"\n")
    print(json.dumps(rec,sort_keys=True))


if __name__ == "__main__": main()
```

`equal_g_panel.c` (SHA-256 `009afcf260cc36a6f4e047a44a07f767698cb0c01e2fb4b0991eeffa0f024fda`):

```
/* Exact equal-G co-hit counter for the shipped Tuple-124 key record. */
#include <errno.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint32_t a, k; } Key;
static uint32_t R(uint32_t x,unsigned n){return (x>>n)|(x<<(32-n));}
static uint32_t s0(uint32_t x){return R(x,7)^R(x,18)^(x>>3);}
static uint64_t mix(uint64_t z){z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);return z^(z>>31);}
static uint32_t word(uint64_t seed,uint64_t i){return (uint32_t)mix(seed+UINT64_C(0x9e3779b97f4a7c15)*(i+1));}

static void radix(uint32_t *a,uint32_t *b,size_t n){
  uint32_t *x=a,*y=b,*t; size_t i; uint32_t *c=calloc(65536,sizeof *c);
  if(!c){perror("calloc");exit(2);}
  for(unsigned sh=0;sh<32;sh+=16){
    memset(c,0,65536*sizeof *c); for(i=0;i<n;i++) c[(x[i]>>sh)&65535]++;
    uint32_t p=0; for(i=0;i<65536;i++){uint32_t q=c[i];c[i]=p;p+=q;}
    for(i=0;i<n;i++) y[c[(x[i]>>sh)&65535]++]=x[i]; t=x;x=y;y=t;
  }
  free(c); /* two passes leave the sorted values in a */
}
static int cmp32(const void *a,const void *b){uint32_t x=*(const uint32_t*)a,y=*(const uint32_t*)b;return (x>y)-(x<y);}
static void selftest(void){
  enum{N=10003};uint32_t *a=malloc(N*4),*b=malloc(N*4),*q=malloc(N*4);uint64_t x=7;
  if(!a||!b||!q)exit(2);for(int i=0;i<N;i++)a[i]=q[i]=(uint32_t)mix(x+=UINT64_C(0x9e3779b97f4a7c15));
  radix(a,b,N);qsort(q,N,4,cmp32);if(memcmp(a,q,N*4)||s0(0)||word(0,0)!=0x7b1dcdafU){fputs("SELFTEST FAIL\n",stderr);exit(3);}
  free(a);free(b);free(q);fputs("SELFTEST PASS\n",stderr);
}
int main(int ac,char **av){
  if(ac!=6){fprintf(stderr,"usage: %s keys.bin start count seed_hex expected_keys\n",av[0]);return 2;}
  selftest();const char *path=av[1];uint64_t start=strtoull(av[2],0,0),nr=strtoull(av[3],0,0),seed=strtoull(av[4],0,16),expect=strtoull(av[5],0,0);
  FILE *f=fopen(path,"rb");if(!f){perror(path);return 2;}if(fseek(f,0,SEEK_END)||ftell(f)!=(long)(expect*sizeof(Key))||fseek(f,0,SEEK_SET)){fputs("key size mismatch\n",stderr);return 2;}
  Key *keys=malloc(expect*sizeof *keys);uint32_t *a=malloc(expect*4),*b=malloc(expect*4);if(!keys||!a||!b){fputs("malloc failed\n",stderr);return 2;}
  if(fread(keys,sizeof *keys,expect,f)!=expect){fputs("key read failed\n",stderr);return 2;}fclose(f);
  uint64_t num=0,tail=0,tailrows=0;uint32_t maxn=0;
  for(uint64_t z=0;z<nr;z++){
    uint64_t wi=start+z;uint32_t w=word(seed,wi);
    for(size_t j=0;j<expect;j++)a[j]=keys[j].a+keys[j].k-s0(keys[j].a+w);
    radix(a,b,expect);uint64_t rn=0,rt=0;uint32_t rm=0;
    for(size_t j=0;j<expect;){size_t e=j+1;while(e<expect&&a[e]==a[j])e++;uint64_t n=e-j-1;if(n>rm)rm=(uint32_t)n;rn+=(e-j)*(n<3?n:3);if(n>=4)rt+=e-j;j=e;}
    num+=rn;tail+=rt;tailrows+=rt!=0;if(rm>maxn)maxn=rm;
    if((z&63)==63||z+1==nr)fprintf(stderr,"PROGRESS row=%"PRIu64"/%"PRIu64" numerator=%"PRIu64" max=%u tail=%"PRIu64"\n",z+1,nr,num,maxn,tail);
  }
  printf("start=%"PRIu64" rows=%"PRIu64" seed=%016"PRIx64" keys=%"PRIu64" numerator=%"PRIu64" tail_keys=%"PRIu64" tail_rows=%"PRIu64" max_other=%u mean=%.15g\n",start,nr,seed,expect,num,tail,tailrows,maxn,(double)num/(double)(expect*nr));
  free(keys);free(a);free(b);return 0;
}
```

`combine.py` (SHA-256 `1fcbc371bc5358e645c35b3ba5ea4320e8257430633970ea121c8a5e953d5ca4`):

```
#!/usr/bin/env python3
import argparse, hashlib, json, re
from decimal import Decimal, getcontext
from pathlib import Path

RX = re.compile(r"start=(\d+) rows=(\d+) seed=([0-9a-f]+) keys=(\d+) numerator=(\d+) tail_keys=(\d+) tail_rows=(\d+) max_other=(\d+)")
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--logs",nargs="+",required=True);ap.add_argument("--keys",required=True);ap.add_argument("--key-meta",required=True);ap.add_argument("--out",required=True);ap.add_argument("--sources",nargs="+",required=True);a=ap.parse_args()
    rows=[]
    for p in a.logs:
        m=RX.search(Path(p).read_text(errors="replace"));
        if not m: raise SystemExit(f"no final record: {p}")
        rows.append(dict(zip(("start","rows","seed","keys","numerator","tail_keys","tail_rows","max_other"),m.groups())))
    for r in rows:
        for k in ("start","rows","keys","numerator","tail_keys","tail_rows","max_other"):r[k]=int(r[k])
    rows.sort(key=lambda r:r["start"]); assert [r["start"] for r in rows]==[0,5462,10923]
    assert sum(r["rows"] for r in rows)==16384 and {r["keys"] for r in rows}=={9906695} and len({r["seed"] for r in rows})==1
    num=sum(r["numerator"] for r in rows); den=9906695*16384; getcontext().prec=40
    rec={"schema":"tuple124-equal-g-panel-v1","seed":rows[0]["seed"],"words":16384,"distinct_keys":9906695,
         "key_trials":den,"numerator_sum_min_N_3":num,"mean_min_N_3":str(Decimal(num)/Decimal(den)),
         "keys_with_N_ge_4":sum(r["tail_keys"] for r in rows),"words_with_any_N_ge_4":sum(r["tail_rows"] for r in rows),
         "max_N":max(r["max_other"] for r in rows),"shards":rows,"key_record_sha256":sha(a.keys),
         "source_sha256":{p:sha(p) for p in a.sources}}
    body=json.dumps(rec,indent=2,sort_keys=True)+"\n";Path(a.out).write_text(body);print(body,end="")
if __name__=="__main__":main()
```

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
