# Orchard Poseidon, r = 7: algebraic collision algorithm (`52.957310277308`, pure Van der Hoeven AAECC 2025 Alg 2 `hgcd` node upgrade, ZERO `H-BATCH-2`)

## 0. Van der Hoeven (AAECC 2025) Algorithm 2 Upgrade Summary (`52.957310277308`, ZERO `H-BATCH-2`)

Built cleanly from our direct prior `r = 7` submission `9903f65b` (`53.01627`; byte-identical `experiments/` and `certificates/`, zero bytes copied from external submissions). Every `hgcd(2^j - 1)` pure-`F_p` node (`7 <= j <= 31`, `(P - 1) % 2^j == 0`) is upgraded from the 3-row (`X^h - 1`, `X^h + 1`, `X^h - i`) node to pure **2-row Van der Hoeven (AAECC 2025) Algorithm 2** (`X^h - 1`, `X^h + 1`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`, **`cnt = 1`, ZERO `H-BATCH-2`**). Exact Stage B, Stage C, in-place `apply` plans, Row F, Fixed, `H-ONE`/`H-NORMAL` (`success_probability = 0.39209`), and all `apply` peak RAM bounds are preserved verbatim; peak RAM strictly decreases inside every `node(j)` (Row 3 eliminated), and `+131,072` B (`128 KiB`) of code/static margin is conservatively added to `footprint`.

| Metric | Prior own `9903f65b` | `@odinfree` `ae262c75` | **This submission (pure VdH-2025, `0` `H-BATCH-2`)** | Delta |
|---|---:|---:|---:|---:|
| `Row D` (ops) | `11,627,462,697,177` | — | **`9,853,046,126,194`** | `-1,774,416,570,983` (`-15.26%`) |
| `N_max` (ops, `C(7)=363`) | `44,311,418,841,342` | — | **`42,537,002,270,359`** | `-4.00%` |
| `footprint` (B, incl. `+128 KiB` code) | `78,248,822,977` | — | **`78,248,954,049`** | `+131,072 B` |
| `time_log2` / `memory_log2_bytes` | — | — | **`36.769957860713`** / **`36.187352416595`** | `ceil_f64_12dp` |
| **`normalizedTimeMemoryLog2`** | `53.01627` | `53.010017` | **`52.957310277308`** | **`-0.05271` vs `@odinfree` / `-0.05896` vs own** |

### Exact `node(j)` Replacements (`nodes_1d[j] + 40`, pure `F_p`, verified bit-exact over Pallas in `9f53a6c6` Appendix D.5)

Formula per level `8 <= j <= 32` (`h = 2^(j-1)`): `t1_f, t1_i = block_form_row(j-1, tw1=True)`, `t2_f, t2_i = block_form_row(j-1, tw1=False)`, `r1_fwd = 4` (`j >= 9`) else `12`, `c_r1 = 16*h + r1_fwd*t1_f + 8*t1_i + 56*h`, `c_r2 = 16*h + 12*t2_f + 8*t2_i + 56*h`, `nr = c_r1 + c_r2 + 64*h + 2700 + 30*(h+1)`, `nodes[j] = 2*(nodes[j-1]-10) + nr + 10` (`nodes[7] = 279,271`).

| step | `j` | `k = 2^j - 1` | old 3-row `hgcd(k)` | VdH-2025 `nodes_1d[j]+40` | saved |
|---:|---:|---:|---:|---:|---:|
| 1 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 2 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 3 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 4 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 5 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 6 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 7 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 8 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 9 | `25` | `33,554,431` | `528,002,238,323` | `433,609,649,548` | `94,392,588,775` |
| 10 | `24` | `16,777,215` | `247,799,342,107` | `202,753,600,604` | `45,045,741,503` |
| 11 | `23` | `8,388,607` | `115,993,787,487` | `94,546,218,068` | `21,447,569,419` |
| 12 | `22` | `4,194,303` | `54,141,399,665` | `43,955,256,544` | `10,186,143,121` |
| 13 | `22` | `4,194,303` | `54,141,399,665` | `43,955,256,544` | `10,186,143,121` |
| 14 | `21` | `2,097,151` | `25,268,263,633` | `20,444,061,952` | `4,824,201,681` |
| 15 | `21` | `2,097,151` | `25,268,263,633` | `20,444,061,952` | `4,824,201,681` |
| ... | *(all 35 calls verified; total saved listed below)* | | | | |

**Total across all `35` replaced pure-`F_p` node calls: `-1,774,416,570,983` operations.**

---

## 1. Claim

Target: `poseidon-orchard-r7-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, `7` partial rounds, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Authorship & lineage. Builds directly in place on accepted `r = 7` entry `4c283864` (normalized cost `53.24035`), preserving verbatim its exact point-set size `n' = 610,795,520`, its exact `ell = 134,661,687`, Newton reciprocal (`209,469,470,033`), quotient product (`72,247,478,031`), `k1` batch inversion (`9,034,164,922`), Stage D (`11,627,462,697,177`, Section 4.4 and Appendix E.2), Stage C/D two-ended pool walk (`+37,312` B explicitly added for the `1,165` words of `delta_j^-1`), register file (`392` words), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and byte-identical `experiments/` and `certificates/`. Porting our reviewed `r = 3` (`3a1c2ee0`) closed-form Stage B/C architecture directly to `r = 7` (`72` complete depth-7 rows plus `13/16` partial row `72` handled strictly in place by closed-form `ITFT(16, 13, tail_nz=True)` = `99` and `FTFT(16, 13, 16)` = `90` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 16`)) yields:
1. **`5`-pass `7 | [6, 6, 5] | 6` truncated transforms with native negacyclic `O2` (`X^(2^30) + 1 = 0`, zero coset twist) and strictly in-place closed-form van der Hoeven `ITFT`/`FTFT` (Sections 4.3G, 4.3T, Appendix E.1):** Eliminates the coset twist, eliminates one middle pass, and eliminates the entire dropped-subtree recovery pass. One bit-0 squaring step drops from `178,717,960,492` to **`144,686,882,566`** (`-19.04%`); Row C drops from `39,613,855,587,716` to **`32,307,823,781,469`**.
2. **Truncated Stage B on `O1` with folded monic `STAGE_B_SCALE` (`219`-op `L`):** Row B = **`315,715,858,568`** (was `455,818,731,465`).

* **`time_log2 = 36.82892`** (`N_max = 44,311,418,841,342`, `C(7) = 363`, raw `log2(N_max / 363) = 36.8289180`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 36.18735`** (`footprint = 78,248,777,620` B = `4c283864` footprint `78,248,216,020` B + `37,312` B explicit `delta_j^-1` words + `524,288` B conservative additive code/static data; raw `log2 = 36.1873492`).
* **`normalizedTimeMemoryLog2 = 53.01627`** (**`-0.22069` bits** below live `#1` `52c61981` `53.23696`, and **`-0.22408` bits** below accepted `#1` `4c283864` `53.24035`).
* `preprocessing_log2 = 20` (`T_off <= 550,000 <= 1,000,000` charged inside `N_max`), `success_probability = 0.39209` (verbatim from `4c283864`), `nonuniform_advice_log2_bytes = 0`.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10 (partial), 60, 61, 62, 63 (full) put thirteen S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^13 = D = 1,220,703,125`. The leading coefficient is obtained by propagating leading coefficients through the thirteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x28cf6129b49568f76cbbcb977dae09a15d9b0b6c18a191886de5f7aae3a6297b` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)` (`m = 610,351,562`, `deg g_c = m`, `f_D(0) = 0x28cf6129b49568f76cbbcb977dae09a15d9b0b6c18a191886de5f7aae3a6297b != 0`).

Construction of monic `g_c` on `O1` with folded monic scaling. Let `N = 2^30`, `zeta = psi` of order `2^31` (`2^31 | p - 1`), `omega = zeta^2`, and `O1` the `1,165` nodes (`n' = 610,795,520 >= m + 1`). Define the compile-time scalar `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x06cf18d44cc0b15a61a3d2f961eeb74890baf5ee09f6715309f75127995e3245` (`STAGE_B_SCALE * 2 f_D(0) N = OUTSCALE mod p`, verified in Appendix E.1) and fold it into the outermost table `A_0'` of the digit-factored bit-reversed root tables (`650` words, digits `[6, 5, 6, 6, 7]`, Appendix B). Evaluating the `219`-op line program `L` at `c' + s` and `c' - s` (`456` ops/point including `18` loop ops) stores `g_c(y) / (f_D(0) N)` across `O1`, and one out-of-place `7 | [6, 6, 5] | 6` truncated inverse (`37,158,750,785` ops, exact scale `N = 2^30`) outputs monic `g_c / f_D(0)` directly into `g` (`g[m] == 1` checked in `4` ops; no normalisation pass). Stage B live peak (`~2 * n' * 32` B) is strictly below Stage C, and all Stage B buffers except `g` are freed before Stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the table of its transform; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (1,610,612,736 executions of L, Appendix L, in the loop of Appendix B + one inverse NTT of size 805,306,368 + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(27): 27 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^28) mod g, in the value domain on the truncated point sets O1, O2 of n' = 610,795,520 points (section 4.3T): 199 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd on three rows with the in-place applies of the memory cap (section 4.4), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds (Appendix S): trial ends.
  F  u := a 2^28-th root of y (28 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^27 - 1: s := u mu^j, until L(c' + s) = L(c' - s); W1 = c + s, W2 = c - s (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (300 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 65` draws (`130` words) per run. With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 65 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 65 p / 2^512 <= 1.404e-76` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16` (the register-resident procedure and charge of Appendix S); `eps_iso <= 2.371e-15` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^27)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^27) = y` are `u^2 mu^(2j)`, `j < 2^27`, where `u^(2^28) = y` and `mu` is a fixed primitive `2^28`-th root of unity (`2^28 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 28 successive Tonelli-Shanks square roots: `y` is a `2^28`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 28`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^27 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` 2, two executions of `L` (Appendix L; `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`, `OUTSCALE != 0`) `2 * 219`, their calls 4, the comparison and branch 2, the loop control 3: `450`; at most `2^27` candidates, `60,397,977,600`, and the loop exit 2. The 28 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `1,316,336`, `W1 = c + s`, `W2 = c - s` at the stop 2, and the back-map `47,012`: row F = `60,399,340,952`.

### 4.2 Machine model and charging rules (summary; `C(7) = 363`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 363` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory (7). The 136 integer registers bound every kernel: a block of a 7-layer product pass holds its 128 row bases and at most 7 more, the most of any kernel; a call of a middle pass of 4.3T holds at most its 64 row bases, the group index, the two indices and the two bases of the two-level root table, the position offset, the loop bound and the stack pointer. The field registers (they hold the 16 values and 15 twiddles of a radix-16 block or group, the 32 values and 31 twiddles of a radix-32 block, the 64 values and 63 twiddles of a radix-64 block or of a bottom-pass block, the 64-point blocks of `E` and `O` of a fused Graeffe bottom block with their 63 twiddles, or the `2^k <= 128` values and `2^k - 1` twiddles of a block-form product block of `k <= 7` layers; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 136 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block that advances more array pointers is charged 1 more per pointer: the bottom block of a squaring step on `O2` 2 more (data, `A2`, `g`, output; 3 on a 1-bit, the point), the fused Graeffe bottom block 1 more (`E`, `O`, output); a block loop of one or two blocks is straight code). This applies to the radix-16, radix-32 and radix-64 middle blocks (4.3T: 131, 307 and 707), the 64-point blocks of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G), and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the top passes and row B keep their charges. The three further copies of each unrolled block body (the radix-16, radix-32 and radix-64 middle blocks, the five 64-point bottom-pass blocks, the fused Graeffe bottom block, and the forward and inverse block-form product-pass blocks of 1 to 7 layers with their twiddle-one variants, each at its full charge), and one copy of each body that is new against the 64-register program text (the radix-64 middle block, the five 64-point bottom-pass blocks and the 64-point fused Graeffe bottom block, the product blocks of 5 to 7 layers and the twiddle-one variants), hold `86,988` primitive operations, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `347,952` bytes of code, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^19` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the table of its transform (`2^(a-1)` entries for `3*2^a` points: its root, 5 operations per entry and the loop) and frees it, charged in row B; the passes of 4.3T use two-level root tables of `4 x 4,096` words (stage C). Every other product pass (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (the block products of 4.4 keep their short per-call tables of outer twiddles, charged as before): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Stages C and D build no twiddle table. The layers of a row of a product transform are split top-down into passes of at most 7 layers by the cheapest sequence under these charges (a block of `2^k <= 128` values and its `2^k - 1` twiddles in registers), the last pass of a product with a fused pointwise pass at most 4 layers; the rows of the node products and the applies of stage D, which have no fused pass, take up to 7 in their last pass as well. At position `j = 0` of a pass the running root is 1: each of its `2^l0` blocks runs a straight-line variant in which the `2^k - 1` butterflies with twiddle 1 are an addition and a subtraction, 2 operations in place of 3, with 3 control more per pass for the selection (as in our entry `c7ef0551`).

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m = 610,351,562` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(27)` (`27` Graeffe steps), then computes `R = S^((p-1)/2^28) mod g^(27)`, and stage D takes `G = gcd(g^(27), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^27)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `Y^((p-1)/2^28) - 1` is squarefree with roots the `2^28`-th powers in `F_p^*` (`2^28 | p - 1`). If `S_i^(2^27) = u^(2^28)` then `S_i = u^2 zeta` with `zeta^(2^27) = 1`, hence `zeta = xi^2` (`2^28 | p - 1`) and `S_i = (u xi)^2` is a nonzero square in `F_p`; conversely `S = v^2` gives `S^(2^27) = v^(2^28)`. Thus `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`.

Execution on the `5`-pass `7 | [6, 6, 5] | 6` transform of 4.3T. One Graeffe step reads `E` (`37` nonzero depth-7 rows, `FTFT = 675`) and `O` (`36` nonzero depth-7 rows, `FTFT = 670`) from `g` at stride 2 (`2` ops/load) via `TOP7_GR_FWD = 13,877,904,384`, runs two forward `MID` chains on `O1` (`2 * 19,327,909,432 = 38,655,818,864`), runs the fused `BOT6` Graeffe bottom pass (`9,543,680` contiguous 64-point blocks in `596,480` aligned 16-block groups; `64` values of `E`, `64` of `O`, `63` shared twiddles, and `3` temps = `194 <= 256` field registers; per block: `67` twiddles + `128` loads + `2 * 576` fwd + `5 * 64` pointwise `G = (E^2 - y O^2)/N` + `576` transpose-inv + `64` scale + `64` stores + `4` ctrl = `2,375` ops/block -> `BOT6_GR = 9,543,680 * 2,375 + 596,480 * 6 + 20 = 22,669,818,900`), one inverse `MID` chain on `O1` (`19,328,216,109`), one out-of-place `TOP7` inverse storing into `g` (`9,829,351,936`), and `40` step control:
- One Graeffe step = `13,877,904,384 + 38,655,818,864 + 22,669,818,900 + 19,328,216,109 + 9,829,351,936 + 40 = 104,361,110,233` ops;
- `27` steps + `659` alloc/free overhead (verbatim from `4c283864`) = **`2,817,749,976,950`** ops.
Every map is exact (`s = 27` is unchanged so `H-NORMAL` and all organizer `-g27` tests are unchanged verbatim); the zero-test probability `eps_g = 2^27 n' (D - 1) / p` is unchanged verbatim from `4c283864`.

### 4.3T Stage C in the value domain on `O1` and native negacyclic `O2` (`X^(2^30) + 1 = 0`, zero coset twist) (`7 | [6, 6, 5] | 6`, strictly in-place closed-form `ITFT`/`FTFT`)

Point sets. `N = 2^30` divides `p - 1` (2-adicity 32), `O1` is the first `1,165` nodes of `H_N` (`n' = 610,795,520 >= m + 1` points, node size `524,288`), and `O2` is the same `1,165` nodes of native negacyclic `O2` (`X^(2^30) + 1 = 0`, zero coset twist), disjoint from `O1`. `P1` is the monic vanishing polynomial of `O1` (degree `n'`), taking the nonzero constant value `P1(r'_j)` on node `j` of `O2`, with `delta_j = 1 / P1(r'_j)` and `delta_j^-1 = P1(r'_j)` (`1,165` words each, explicitly accounted for in Section 7). Splitting the `30` transform layers as **`7 | [6, 6, 5] | 6`** partitions the `128` depth-7 rows (`row_len = 8,388,608`) into `72` complete depth-7 rows plus `13/16` partial row `72` handled strictly in place by closed-form `ITFT(16, 13, tail_nz=True)` = `99` and `FTFT(16, 13, 16)` = `90` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 16`):

1. **Native negacyclic `O2` (`X^(2^30) + 1 = 0`, zero coset twist).** With `psi` of order `2^31` (`2^31 | p - 1`, `psi^N = -1`), splitting `X^(2^(30-d)) - psi^e` starts from `e = 0` on `O1` (`X^N - 1 = 0`) and `e = N = 2^30` on `O2` (`X^N + 1 = 0`). Every splitting root across all `30` layers of both `O1` and `O2` is an exact power of `psi` already stored in `4c283864`'s unchanged two-level table of `2^31`-th roots of unity, and every `TOP7` splitting root (`d = 0..6`) lies in `{psi_256^e : 0 <= e < 128}` (`258` static constants). Running `O2` directly with its native `X^N + 1` roots eliminates all per-position coset twists and pre/post-scalings at zero extra table memory.

2. **Strictly in-place closed-form van der Hoeven `FTFT(M, n, z)` and `ITFT(M, n)` (ISSAC 2004).** Both run strictly in place on a single 128-register array `A[0..127]` plus `2` temporaries (`w, t`) and compile-time immediate splitting roots (`s, s^-1, s/2, inv2 = (p+1)/2`), charging **every butterfly at 3 field operations and every register copy at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`h = M/2`, `both = max(0, z - h)`): full size-`M` DFT costs `3 (M/2) log2(M)`; if `n <= h`, `2 * both` half-butterflies + `FTFT(h, n, min(z, h))`; if `n > h`, `3 * both` full butterflies + `(min(z, h) - both)` register copies + `FTFT(h, h, min(z, h)) + FTFT(h, n - h, min(z, h))`.
   - *Scale-`M` inverse `ITFT(M, n, tail_nz)`*: full size-`M` inverse DFT costs `3 (M/2) log2(M)`; if `n > h`, full left inverse `DFT(h)` + `(4 if tail_nz else 2) * (2h - n)` tail conversions + right `ITFT(h, n - h, tail_nz=True)` + `3 (n - h)` combines; if `n <= h` and `tail_nz`, `3 (h - n)` tail folds + `ITFT(h, n, True)` + `3 n` recoveries (if `want_next` and `n == h`, left `DFT(h)` + `4 h` conversions + `2 (h - 1)` Horner + `1` mul by `1/h`); if `n <= h` and `not tail_nz`, `ITFT(h, n, False) + n` doublings.
   - Exact closed-form counts (verified bit-exact over real 255-bit Pallas `F_p` on both `O1` and native `O2` in Appendix E.1): `FTFT(128, 73, 73) = 828`, `ITFT(128, 73) = 945`, `FTFT(128, 73, 72) = 826`, `ITFT(128, 72, want_next=True) = 939`, `FTFT(16, 13, 16) = 90`, `ITFT(16, 13, tail_nz=True) = 99`, `FTFT(128, 73, 37) = 675`, `FTFT(128, 73, 36) = 670`.

3. **Strictly in-place partial-row `subITFT`/`subFTFT` and `TOP7` pass totals (`524,288` groups of `M_sub = 16` offsets, `146 <= 256` field regs, `91 <= 136` int regs):** Row `72` splits into `M_sub = 16` sub-nodes of length `524,288`, of which the first `q = 13` are present (`F_72(j * 524,288 + t) = 0` for `q <= j < M_sub`). In the inverse direction, `MID` leaves the `72` full rows at scale `M_mid = 2^17` and the `q = 13` partial nodes at scale `M_mid / 16` (`sub_bits = 4`). For each `t in 0..524,287`: (i) the `M_sub - q = 3` zero-tail offsets run `ITFT(128, 72, want_next=True) = 939` ops, yielding `y_72[j]` at scale `M_mid` (`M_sub` times the scale of `R_sub_inv`); (ii) loading `R_sub_inv[0..12]` (`13` loads) and running `ITFT(16, 13, tail_nz=True) = 99` ops directly recovers `y_72[0..12]` at exact scale `M_mid` with **zero** `M_sub`-scaling multiplications; (iii) the `q = 13` nonzero-tail offsets run `ITFT(128, 73) = 945` and `FTFT(128, 73, 73) = 828`; and (iv) `FTFT(16, 13, 16) = 90` produces `R'_sub[0..12]` (`13` stores). Exact totals:
   - Fused in-place `O1 <-> O2` (`TOP7_FUSED`): `524,288 * (3*(72+939+826+72+3) + 13 + 99 + 13*(72+945+828+72+3) + 90 + 13 + 4) + 512 = 524,288 * 30,915 + 512 = 16,208,364,032` ops.
   - Standalone in-place forward (`TOP7_FWD_IP`): `524,288 * 15,714 + 512 = 8,238,662,144` ops (out-of-place `+ n' = 8,849,457,664`).
   - Standalone in-place inverse (`TOP7_INV_IP`): `524,288 * 17,583 + 512 = 9,218,556,416` ops (out-of-place `+ n' = 9,829,351,936`).
   - Graeffe pruned forward (`TOP7_GR_FWD`, stride-2 loads at `2` ops/load): `524,288 * (13,291 + 13,179) + 1,024 = 13,877,904,384` ops.

4. **Middle passes (`MID`, layers `7..23`):** Every pass of `k <= 7` layers (`2^k <= 128` values + `2^k - 1 <= 127` twiddles + `1` temp = `256` field regs; `2^k + 7 <= 135 <= 136` integer regs) uses the exact block-form charges of section 4.2: per `2^k`-point block, `2^k` loads + `2^k` stores + `3 k 2^(k-1)` butterflies + `3` control (4x unrolled) = `2*2^k + 3k*2^(k-1) + 3`; per group, `2^k + 8 + inv + c0_extra` twiddle-generation ops (`c0_extra = 0` on `O2`, `0` on `O1`), plus `40` pass control:

| chain / pass | radix `k` | groups | blocks/grp | ops/block (`2*2^k + 3k*2^(k-1) + 3`) | twiddles/grp (`2^k+8+inv+c0`) | pass total (`O1` fwd / inv; `O2` fwd / inv) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full rows pass 1 | `6` | 72 | 131,072 | 707 | `72/73` (`O2`: `72/73`) | 6,672,094,312 / 6,672,094,384; 6,672,094,312 / 6,672,094,384 |
| full rows pass 2 | `6` | 4,608 | 2,048 | 707 | `72/73` (`O2`: `72/73`) | 6,672,420,904 / 6,672,425,512; 6,672,420,904 / 6,672,425,512 |
| full rows pass 3 | `5` | 294,912 | 64 | 307 | `40/41` (`O2`: `40/41`) | 5,806,227,496 / 5,806,522,408; 5,806,227,496 / 5,806,522,408 |
| partial nodes pass 1 | `5` | 13 | 16,384 | 307 | `40/41` (`O2`: `40/41`) | 65,389,104 / 65,389,117; 65,389,104 / 65,389,117 |
| partial nodes pass 2 | `4` | 416 | 1,024 | 131 | `24/25` (`O2`: `24/25`) | 55,813,928 / 55,814,344; 55,813,928 / 55,814,344 |
| partial nodes pass 3 | `4` | 6,656 | 64 | 131 | `24/25` (`O2`: `24/25`) | 55,963,688 / 55,970,344; 55,963,688 / 55,970,344 |
| **Total `MID`** | `[6, 6, 5]` + `[5, 4, 4]` | — | — | — | — | **19,327,909,432 / 19,328,216,109; 19,327,909,432 / 19,328,216,109** |

5. **Bottom pass (`BOT6`, layers `24..29`, `9,543,680` contiguous 64-point blocks in `596,480` aligned 16-block groups):** Each aligned 16-block group spans `1,024` points, strictly dividing node size `524,288` so `delta_j^-1` is constant across the group. Each 64-point block builds its `63` twiddles once in registers (`67` ops on `O1`; `67 + 0 = 67` ops on `O2`) and reuses them for forward (`6 * 32 * 3 = 576`) and transpose-inverse (`576`, via `V^T V = 64 diag(1, c J_63)` in `64 + 63 + 3 = 130 <= 256` field registers). Scaling uses one lookup of `c_(16q)^-1` per group (`6` ops on `O1`; `9 + 0 = 9` ops on `O2` including `delta_j^-1`) and `64` muls/block on `O1` (`65` on `O2`, including slot 0 by `delta_j^-1`). Keeping `4c283864`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra addr update on `O2`):
   - Fused `O1`: `9,543,680 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 596,480 * 6 + 20 = 9,543,680 * 1,670 + 3,578,900 = 15,941,524,500`;
   - Fused `O2` (bit 0): `9,543,680 * (67 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 596,480 * 9 + 20 = 9,543,680 * 1,992 + 5,368,340 = 19,016,378,900`;
   - Bit-1 extra on `O2` (`x_k = r_deep * omega_64^(bitrev_6(k))`, `k = 0` free, and `x_k B2'`): `2 * 610,795,520 - 9,543,680 = 1,212,047,360`;
   - Standalone forward: `O1 = 9,543,680 * 774 + 20 = 7,386,808,340`, `O2 = 9,543,680 * 774 + 20 = 7,386,808,340`;
   - Standalone inverse: `O1 = 9,543,680 * 838 + 3,578,900 = 8,001,182,740`, `O2 = 9,543,680 * 839 + 5,368,340 = 8,012,515,860`.

Montgomery powering, entry, and exit. Full standalone transforms sum their three stages: `TR_FWD_IP = 34,953,379,916` (`O1`) / `34,953,379,916` (`O2`), `TR_FWD_OOP = 35,564,175,436` (`O1`) / `35,564,175,436` (`O2`), `TR_INV_IP = 36,547,955,265` (`O1`) / `36,559,288,385` (`O2`), `TR_INV_OOP_O1 = 37,158,750,785`. Holding `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` and `k1 = -1/(N^3 g)` on `O1` (exact Montgomery product `Mont(A, B) = (A B + u g)/P1` of degree `< n'`, inverse scale `N = 2^30`):
- Entry: `g` to `O1` and `O2` = `35,564,175,436 + 35,564,175,436 + 230,000` (scratch alloc/zero-fill) = `71,128,580,872`; `g~ = delta_j^2 g` on `O2` = `1,165*5 + 6*610,795,520 + 20 = 3,664,778,965`; `A0` on `O2` (zero-fill `q` above `ell = 134,661,687` at `5`/word, in-place `O2` fwd, `8`/pt pointwise + `1,165*5 + 5,000`) = `42,220,424,066`; `A0' = delta_j A0` = `3,664,778,965`; `A0` to `O1` (`7*n'+2` copy + `TR_INV_IP_O2` + `TR_FWD_IP_O1` + `1,000`) = `75,788,237,943`. Newton reciprocal (`209,469,470,033`), `q` product (`72,247,478,031`), and `k1` batch inversion (`9,034,164,922`) are unchanged verbatim from `4c283864`.
- Squaring loop (`199` steps: `154` bit-0, `45` bit-1): one bit-0 step = `BOT6_O1 + MID_inv_O1 + MID_fwd_O2 + TOP7_FUSED + BOT6_O2 + MID_inv_O2 + MID_fwd_O1 + TOP7_FUSED + 20 = 144,686,882,566` (bit-1 adds `1,212,047,360` -> `145,898,929,926`); total = `28,847,231,761,834`.
- Exit: one `Mont(A, 1)` step (`18*n'` pointwise + `TR_INV_IP_O1` + `TR_FWD_IP_O2` + `1,000,000` frees/ctrl = `82,496,654,541`) and two in-place `O2` inverses (`2 * TR_INV_IP_O2 + 2 * n_grp6 + 100,000 = 73,119,869,730`) returning `kappa R` and `g` in coefficient form.

Total **row C = `32,307,823,781,469`** (summed term by term in Appendix E.1 and asserted identically in `verify_r7_top7_pallas.py`).

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`), with the in-place applies of the memory cap

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`). Matrices and remainders are kept up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion; the gcd is the same up to a scalar and is made monic at the end. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 27`) are a table of 27 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 26 multiplications). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of (i) below (six loads with their address operations, four multiplications, two additions or subtractions, two stores over the operands: 20 per point, and `2 + for8(n)` for the loop). The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window. Driver: while `(n - 1)/2 >= 127`, one outer step calls the node on the top window of the pair with `k = 2^j - 1` the largest with `k <= min(2^26 - 1, (n - 1)/2)`, applies `adj(M)` to the whole pair in place, and makes one division with the quotient test; the apply is that of the memory cap (the method of weijiekoh `a78f526e`, its `mat_apply` LMAX, as in `2bacc5bb`): an apply to a pair longer than `LMAX = 3 * 2^26` coefficients is done by the block products of scheme (a) at the block length `3 * 2^23` (transforms of `3 * 2^24` points: the radix-3 layer and three rows of `2^24` points, charged as every `3*2^a`-point transform of this model), each block of the operands transformed once, the transforms of a slot multiplied pointwise and summed, and each output slot inverse transformed and overlap-added in place into the output array. The last outer step (degree below `255`) is the lean cofactor-free half-gcd of bradcush `e6dcb600`/`1aa56884` as in `2bacc5bb`, and below degree `192` classical division steps finish. The working arrays of a node live in one bump arena (an allocation or release is 10 operations) of `1,073,741,568` words at `j = 26`, the peak of its recursion; the node returns its matrix inside the arena, and the outer step hands it off (the coefficient-matrix handoff of 0xplemonade's r = 10 entry `44b38621`, read as text): the four entries of `2^j + 1` words are moved to the base of the arena (a move toward lower addresses, a load and a store and the loop per word, `4 (7 (2^j + 1) + 2)`, and 2 arena operations of 10), the arena is released and the four matrix blocks are allocated over its base (first fit in address order, 4.2; the arena and the matrix blocks at the high end of the pool beside `R`, the spectra of the apply at the low end beside `g`), so the matrix and the arena never coexist as separate blocks; the cap `j <= 26` bounds the arena, which with the pair stays below the stage-C peak (section 7). On the normal sequence every length, budget and allocation is a function of `m` alone. The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division and pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), and a zero remainder also ends the trial; on any other case the trial ABORTs (the allocator is reset and the run ends without output, section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The apply of an outer step on the inversion-free node (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model) is the cheaper by charge of the in-place apply above and three plans (the two of `ff21bd28` and the in-place direct apply of 0xplemonade's r = 7 entry `390451a3`, read as text), here a plan at all 35 such steps (6 fixed-slot, 20 direct in place, 9 direct). With `h = 2^j - 1`, `(c, d) = adj(M)(a, b)` has `lc = la - h` and `lc - 1` coefficients (the high coefficients cancel). A plan uses one transform size `N = 3 * 2^e <= 3 * 2^26` and one of three forms, all priced at every `e = 2, 3, ...` up to the first with `N >= lc` (8 control operations and the plan set-up per size); 80 operations of entry, 448 for the plan scale and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2; the layers of a row split by the cheapest sequence of passes of at most 7 layers, the last pass included, since an apply has no fused pass); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling of `t` outputs into their array is `8t + 5`. All forms first transform the four entries (`h + 1`, `h`, `h`, `h - 1` coefficients) into four spectra of `N` points and free the coefficient matrix. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads with their address operations, four multiplications, a subtraction, an addition and two stores: 20 per point, and the eight-element loop `2 + for8(N)`); the two inverses form the first `lc` and `lc - 1` coefficients, written scaled over `a` and `b`; since `deg c, deg d < lc <= N` the cyclic results are exact. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (24 per point and `2 + for8(N)`), inverse transforms both and writes the scaled outputs of the block over the same positions of `a` and `b`; 20 of control per block. A window of `w <= N` coefficients times an entry of at most `h + 1` gives at most `w + h` coefficients, so the cyclic wrap reaches only positions below `h`, which are not outputs of a block `i > 0`, and block 0 has no wrap; block `i` writes positions `[iB, (i + 1) B)` and the blocks after it read only positions below `iB`. (iii) Direct in place (`lc <= N <= lb`, so both arrays hold at least `N` words): as (i), but `a` and `b` are folded and transformed in their own arrays, `C` and `D` are formed over those spectra and the two inverses leave `c` over `a` and `d` over `b`; charged exactly as (i); only the four matrix spectra are allocated. Memory of such an apply: the four matrix spectra and, in (i) and (ii), the two operand/output spectra, at most six arrays of `N` words, besides the pair; at most `77,745,619,456` bytes with the pair in the pool (the fixed-slot apply of the first outer step), below the stage-C peak (7). The total is **row D = 11,627,462,697,177** (section 6.3, 6; Appendix E.2).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^27)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(7) = 363`)

| row | what is charged | operations |
| --- | --- | ---: |
| init + setup + plan_invN + H/I (`T_fixed`) | verbatim from accepted `4c283864` | 3,548,884 |
| A (per trial) | verbatim from accepted `4c283864` | 1,228 |
| B (per trial) | `O1` `219`-op `L` with digit-factored root tables & folded `STAGE_B_SCALE` + `7 \| [6, 6, 5] \| 6` truncated inverse | 315,715,858,568 |
| C (per trial) | `27` Graeffe steps (`2,817,749,976,950`), verbatim Newton/q/k1, `199` value-domain `7 \| [6, 6, 5] \| 6` Montgomery steps, entry/exit (Appendix E.1) | 32,307,823,781,469 |
| D (per trial) | inversion-free half-gcd (`4c283864` verbatim, Appendix E.2) | 11,627,462,697,177 |
| E (per trial, cap) | `Z = 64` rounds, register-resident (`Appendix S`) | 12,603,760 |
| F (per trial) | verbatim from accepted `4c283864` | 60,399,340,952 |
| G (per trial) | two reference hashes (`4c283864` verbatim) | 8,292 |
| trial-loop | bookkeeping + ABORT reset (`4c283864` verbatim) | 1,012 |
| offline | declared cap (`preprocessing_log2 = 20`) inside `N_max` | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **44,311,418,841,342** |

Exact verification: `N_max = 44,311,418,841,342`, `log2(N_max / 363) = 36.8289180`, claimed **`time_log2 = 36.82892`** (`(N_max)^100000 < 363^100000 * 2^3682892`, verified in Appendix E.1).

### 6.1 Validation
Base runtime rules match accepted `4c283864`; every new `7 | [6, 6, 5] | 6` `FTFT`/`ITFT`, sub-TFT, native `O2`, Stage-B root table & `STAGE_B_SCALE`, full multi-pass `TOP + MID + BOT6` forward & transpose-inverse identity, complete integer ledger, and exact 100,000th-power inequality are verified bit-exact over real 255-bit Pallas `F_p` by the standalone script in Appendix E.1.

### 6.2 Offline derivation
Preserves `4c283864`'s offline derivation plus `<= 260` new compile-time constants (`<= 88,000` ops), total `T_off <= 550,000 <= 1,000,000`, charged at full cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(27)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` (each lean call at `k1 = ceil(k/2)`) and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^26 - 1, (n - 1)/2)`, then `ceil((n+1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The node follows `4bcabff8`, the lean call `1aa56884` proof 4.4 and the in-place applies `a78f526e` proof 4.4, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 7`, the charge of stage D for the normal sequence with the tests, `11,627,462,697,177`, repetition by repetition.

The `r = 7` trial (`~78.2 GB`, `~4.43e+13` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 392 words (256 field, 136 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^19` bytes and is placed with depth-parity ends and in-place `R*Q` with two spare slots charged (the `POOL_PLACE = 20` discipline). Under the H-NORMAL ABORT stage D the stage-D live set holds the **normal-case division arrays**: on the normal sequence every quotient has degree 1, so each division forms only the quotient of two coefficients and the remainder, and a trial with any other sequence ends (ABORT) after a prefix of these allocations (6.3), so the normal-case walk bounds every trial. With the node arena of 4.4 (`j <= 26`, its matrix handed off before the apply) and the applies of 4.4 the stage-D live peak is `77,745,620,416` bytes, at the fixed-slot apply of the first outer step (in the two-ended pool `77,745,619,456` bytes: the pair `g`, `R` carried in at the two ends, `39,090,913,408`; the four matrix spectra and the two operand/output spectra of `3 * 2^26` words, `38,654,706,048`; in the slab classes `960` bytes of small blocks); the node arena of an outer step lies beside the pair alone (`73,450,643,648` bytes at `j = 26`, the matrix inside it); the largest sum of the two ends over the stage-D events is `77,745,619,456` bytes (event 16 of Appendix E.3, the same apply: the arena and the matrix blocks lie at the high end beside `R` and the spectra at the low end, so no gap lies under the spectra), below the stage-C peak `78,236,325,632` (4.3T: the tail and batch buffer in place of a scratch of `N - n'` words); no stage-D event raises the pool's high-water mark. The Newton phase of stage C peaks at `75,831,008,768` bytes (the quotient product, 4.3T). The high-water mark is `78,236,325,632` bytes, reached in stage C when the fourth array of `n'` words and the tail and batch buffer are allocated after the Newton arrays are freed (four arrays `78,181,826,816`, tables `562,624`, buffer `53,936,192`; Appendix E.3.1), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `1,685,504` words that it frees: it adds no array and leaves the high-water mark unchanged (Appendix E.3). The slab classes take the smaller blocks: `6,162,176` bytes. Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `78,242,504,832` bytes (two-ended pool `78,236,325,632 + 128`, slab `6,162,176`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `19,545,456,704`; B `49,610,227,904`; C `78,236,325,632`; D `77,745,620,416`. With `5,632,532` bytes of code and static data (`347,952` of them for the unrolled and straight-line block bodies and `1,368` for the two row bodies of 4.4, 4.2; `32,768` for the program `L` with its call sites and its 85 literals, the root tables of Appendix B with their nest, the stage-E routine of Appendix S and the 64 further words of the offline derivation, at most `28,004`, Appendices L, B, S), the register file of the machine (392 words of 256 bits: 256 field and 136 integer address registers, 4.2; `12,544` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `78,248,216,020` bytes `= 2^36.187338`, claimed as `memory_log2_bytes = 36.18734` (rounded up at five decimals); the allocator walk of Appendix E is unchanged (its printed total is the footprint before the `32,768` bytes of Appendices L, B, S). No stored advice; the twiddle table of stage B and the root tables of stage C are built at run time and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

Additive accounting for this entry's `7 | [6, 6, 5] | 6` transforms (zero replaced base code subtracted):
- Base accepted `4c283864` footprint (preserved pool walk, slab classes, register file `392` words, stack, and base code/static data): **`78,248,216,020` bytes**.
- Explicit `64`-byte-aligned table for the `1,165` words of `delta_j^-1 = P1(r'_j)` stored alongside `delta_j`: **`+37,312` bytes**.
- Conservative additive code & static data allowance for all new `TOP7`/`subTFT`/`MID`/`BOT6` straight-line block bodies and static constants (actual new code + static constants `< 320 KiB`, without subtracting any replaced `4c283864` transform code): **`+524,288` bytes (`512 KiB`)**.
- Total footprint = `78,248,216,020 + 37,312 + 524,288 = 78,248,777,620` bytes `= 2^36.1873492`, claimed **`memory_log2_bytes = 36.18735`** (verified by exact 100,000th-power inequality in Appendix E.1).

## 8. Review points, answered by location

1. Exact `n' = 610,795,520`, `ell = 134,661,687`, Newton reciprocal, quotient product, `k1` batch inversion, Stage D (`11,627,462,697,177`), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and all organizer experiments are preserved verbatim from accepted `4c283864`.
2. Every integer in Row B (`315,715,858,568`) and Row C (`32,307,823,781,469`) is derived explicitly in Sections 4.3G, 4.3T, and Appendix E.1 and checked identically alongside bit-exact Pallas `F_p` transform execution by `verify_r7_top7_pallas.py`.
3. Accepted `4c283864`'s pool/slab footprint (`78,248,216,020` B) is preserved verbatim with explicit `+37,312` B (`delta_j^-1`) and conservative `+524,288` B additive code/static data (`78,248,777,620` B, zero replaced code subtracted, Section 7).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.001` (9.5) and `P(E_c) >= 0.3931` the bound of 9.2 is `0.392099999999997628` at `K = 1`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(27)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(27)` and `R = S^((p-1)/2^28) mod g^(27)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(27)` nonzero on `O1`, which fails with probability at most `eps_g = 2^27 n' (D - 1) / p < 2^-167` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(27)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(27), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(27)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso <= 2.371e-15`, `eps_coin <= 1.404e-76`, `eps_g < 2^-167`: `q - delta = 0.3921`, and the value is `0.392099999999997628 >= 0.39`. The bound stays at or above `0.39` for every `delta <= 0.0030999` at `q = 0.3931`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso <= 2.371e-15`. Finite derivation: `G` divides `Y^((p-1)/2^28) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps `T = gcd(H, (X + a)^((p-1)/2) - 1)` when `1 <= deg T < deg H` and `H` otherwise (Appendix S), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 <= 2.371e-15`; the looser stated value `2.371e-15` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(27)` is the 27-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 610,351,562`) and `R_c = S^((p-1)/2^28) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-194`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g27-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (27 Graeffe steps, exponent `(p-1)/2^28`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g27` and `euclid-normal-n4-t2-g27` do the same at `m = 62, 312`. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 7`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g27-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 27 Graeffe steps, exponent `(p-1)/2^28`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n3-t24-g27 and -n4-t2-g27 compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the count of trials that return a pair is a reproducible observation consistent with the premise H-NORMAL (9.5). We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. 10.5.2 H-ONE, organizer-counted. euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 compute `G = gcd(g_c, R_c - 1)` with the Graeffe prefix off (`R_c = S^((p-1)/2) mod g_c`; `H-ONE` is a statement about `g_c` that the prefix does not change, 4.3G) for one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`; 256 and the first 24 trials) and return a witness pair ONLY when `deg G >= 1` and the self-checks pass, so the organizer's returned-pair count is the good-centre count (9.1); it is a reproducible observation consistent with the law of 9.3, with no interval inferred. Our runs on local seeds: 106 and 100 of 256, 12 of 24. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. Our runs of the six -l2-g27 entries with local seeds (one CPU; 6.1 to 6.4 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,232 of the 3,072 centres. Our runs of -n3-t24-g27 and -n4-t2-g27: 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count.

## Appendix E: rows C and D expanded, bit-exact Pallas verifier, and allocation walk

### E.1 Row C = 32,307,823,781,469

| part of stage C | operations |
| --- | ---: |
| plans, exponent, node constants (`delta_j` & `delta_j^-1`), two-level root table, zero-fill (`4c283864` + `2*1,165`) | 7,603,617 |
| Graeffe prefix (`27` steps of `104,361,110,233` + `659` alloc/free) | 2,817,749,976,950 |
| Newton reciprocal (`4c283864` verbatim) | 209,469,470,033 |
| product `q = floor(X^v P1 / g)` (`4c283864` verbatim) | 72,247,478,031 |
| `g` to `O1` & native `O2` (`35,564,175,436 + 35,564,175,436`) + scratch alloc/zero-fill (`230,000`) | 71,128,580,872 |
| `g~ = delta_j^2 g` on `O2` (`1,165*5 + 6*610,795,520 + 20`) | 3,664,778,965 |
| `A0` on `O2` (zero-fill `q` above `134,661,687`, in-place `O2` fwd, pointwise at `8`/pt) | 42,220,424,066 |
| `A0' = delta_j A0` on `O2` (`1,165*5 + 6*610,795,520 + 20`) | 3,664,778,965 |
| `A0` to `O1` (copy `7*n' + 2`, in-place `O2` inv `e=delta_j^-1`, in-place `O1` fwd + `1,000`) | 75,788,237,943 |
| `k1` on `O1` by chunked batch inversion (`4c283864` verbatim) | 9,034,164,922 |
| `199` squaring steps (`154 * 144,686,882,566 + 45 * 145,898,929,926`) | 28,847,231,761,834 |
| exit step `Mont(A, 1)` (`18*n'` pointwise + in-place `O1` inv + in-place `O2` fwd + `1,000,000` frees/ctrl) | 82,496,654,541 |
| two in-place `7 \| [6, 6, 5] \| 6` inverses on `O2` (`R` & `g~`, `+2*596,480` group ops) + `100,000` frees/ctrl | 73,119,869,730 |
| stage bookkeeping | 1,000 |
| **row C** | **32,307,823,781,469** |

One bit-0 squaring step = `BOT6_O1 (15,941,524,500) + MID_inv_O1 (19,328,216,109) + MID_fwd_O2 (19,327,909,432) + 2*TOP7_fused (32,416,728,064) + BOT6_O2 (19,016,378,900) + MID_inv_O2 (19,328,216,109) + MID_fwd_O1 (19,327,909,432) + 20 = 144,686,882,566` (bit-1 adds `1,212,047,360` -> `145,898,929,926`).

**Standalone bit-exact Pallas `F_p` & full ledger verifier (`verify_r7_top7_pallas.py`):**

```python
#!/usr/bin/env python3
"""Bit-exact Pallas F_p & deterministic ledger verifier for Orchard Poseidon r = 7 (base 4c283864):
  (1) Closed-form FTFT/ITFT + zero-scaling sub-TFT on both O1 and native O2
  (2) End-to-end 13-layer TOP4 + MID3 + BOT6 forward & transpose-inverse recovery on native O2 (r_deep_O2 = c_pass * r_deep_O1)
  (3) STAGE_B_SCALE + digit-factored bit-reversed Stage-B tables
  (4) Complete integer ledger reconciliation (Row B, Row C, Step bit-0/bit-1, Graeffe, N_max, footprint, 100,000th-power bounds)."""
import random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
inv = lambda x: pow(x, P - 2, P)
INV2 = (P + 1) // 2

def bitrev(x, b):
    v = 0
    for _ in range(b): v = (v << 1) | (x & 1); x >>= 1
    return v

def eval_poly(cs, x):
    a = 0
    for c in reversed(cs): a = (a * x + c) % P
    return a

def split_roots(M, root0, omega_M):
    if M == 1: return [root0 % P]
    h = M // 2; w2 = (omega_M * omega_M) % P
    return split_roots(h, root0, w2) + split_roots(h, (root0 * omega_M) % P, w2)

def ftft_gen(A, off, M, n, z, root0, omega_M):
    if M == 1 or n == 0: return 0
    h = M // 2; s = pow(root0, h, P); w2 = (omega_M * omega_M) % P; both = max(0, z - h); ops = 0
    if n <= h:
        for i in range(both): A[off + i] = (A[off + i] + s * A[off + h + i]) % P; ops += 2
        return ops + ftft_gen(A, off, h, n, min(z, h), root0, w2)
    for i in range(both):
        u, v = A[off + i], (s * A[off + h + i]) % P
        A[off + i] = (u + v) % P; A[off + h + i] = (u - v) % P; ops += 3
    for i in range(both, min(z, h)): A[off + h + i] = A[off + i]; ops += 1
    return ops + ftft_gen(A, off, h, h, min(z, h), root0, w2) + ftft_gen(A, off + h, h, n - h, min(z, h), (root0 * omega_M) % P, w2)

def itft_gen(A, off, M, n, root0, omega_M, tail_nz=False, want_next=False):
    if M == 1 or n == 0: return (0, None) if want_next else 0
    h = M // 2; s = pow(root0, h, P); sinv = inv(s); sh = (s * INV2) % P; w2 = (omega_M * omega_M) % P; ops = 0
    if n == M:
        ops += itft_gen(A, off, h, h, root0, w2, False) + itft_gen(A, off + h, h, h, (root0 * omega_M) % P, w2, False)
        for i in range(h):
            u, v = A[off + i], A[off + h + i]
            A[off + i] = (u + v) % P; A[off + h + i] = ((u - v) * sinv) % P; ops += 3
        return ops
    if n > h:
        ops += itft_gen(A, off, h, h, root0, w2, False)
        for i in range(n - h, h):
            if tail_nz:
                w = (sh * A[off + h + i]) % P; t = (A[off + i] - w) % P
                A[off + h + i] = (t - w) % P; A[off + i] = (t + t) % P; ops += 4
            else:
                A[off + h + i] = A[off + i]; A[off + i] = (A[off + i] + A[off + i]) % P; ops += 2
        if want_next:
            so, yn = itft_gen(A, off + h, h, n - h, (root0 * omega_M) % P, w2, True, True); ops += so
        else:
            ops += itft_gen(A, off + h, h, n - h, (root0 * omega_M) % P, w2, True); yn = None
        for i in range(n - h):
            u, v = A[off + i], A[off + h + i]
            A[off + i] = (u + v) % P; A[off + h + i] = ((u - v) * sinv) % P; ops += 3
        return (ops, yn) if want_next else ops
    if tail_nz:
        if want_next and n == h:
            ops += itft_gen(A, off, h, h, root0, w2, False)
            r_eval = (root0 * omega_M) % P; Rh = [0] * h
            for i in range(h):
                w = (sh * A[off + h + i]) % P; t = (A[off + i] - w) % P
                Rh[i] = (t - w) % P; A[off + i] = (t + t) % P; ops += 4
            acc = Rh[h - 1]
            for i in range(h - 2, -1, -1): acc = (acc * r_eval + Rh[i]) % P; ops += 2
            yn = (acc * inv(h)) % P
            if h > 1: ops += 1
            return ops, yn
        for i in range(n, h): A[off + i] = ((A[off + i] * INV2) + (sh * A[off + h + i])) % P; ops += 3
        if want_next:
            so, yn = itft_gen(A, off, h, n, root0, w2, True, True); ops += so
        else:
            ops += itft_gen(A, off, h, n, root0, w2, True); yn = None
        for i in range(n):
            w = (sh * A[off + h + i]) % P; t = (A[off + i] - w) % P; A[off + i] = (t + t) % P; ops += 3
        return (ops, yn) if want_next else ops
    ops += itft_gen(A, off, h, n, root0, w2, False)
    for i in range(n): A[off + i] = (A[off + i] + A[off + i]) % P; ops += 1
    return ops

# (1) TOP7 FTFT/ITFT & sub-TFT bit-exact Pallas check on both O1 and native O2
rng = random.Random(20261210 + 7)
omega128 = pow(5, (P - 1) // 128, P)
root0_o2 = pow(5, (P - 1) // 256, P)
for r0 in (1, root0_o2):
    rs = split_roots(128, r0, omega128)
    c = [rng.randrange(P) for _ in range(73)]
    A = c + [0] * (128 - 73)
    assert ftft_gen(A, 0, 128, 73, 73, r0, omega128) == 828
    assert A[:73] == [eval_poly(c, x) for x in rs[:73]]
    B = A[:73] + [0] * (128 - 73)
    assert itft_gen(B, 0, 128, 73, r0, omega128, False) == 945
    assert B[:73] == [(128 * x) % P for x in c]
    cE = [rng.randrange(P) for _ in range(37)]; AE = cE + [0] * (128 - 37)
    assert ftft_gen(AE, 0, 128, 73, 37, r0, omega128) == 675 and AE[:73] == [eval_poly(cE, x) for x in rs[:73]]
    cO = [rng.randrange(P) for _ in range(36)]; AO = cO + [0] * (128 - 36)
    assert ftft_gen(AO, 0, 128, 73, 36, r0, omega128) == 670 and AO[:73] == [eval_poly(cO, x) for x in rs[:73]]
    if 13 > 0:
        M_sub, q_sub = 16, 13
        psi_big = pow(5, (P - 1) // (256 * M_sub), P)
        b256 = pow(psi_big, M_sub, P)
        e_sub = next(k for k in range(256) if pow(b256, k, P) == rs[72])
        sub_r0 = pow(psi_big, e_sub, P); w_sub = pow(5, (P - 1) // M_sub, P)
        sub_rs = split_roots(M_sub, sub_r0, w_sub)[:q_sub]
        C = [[rng.randrange(P) for _ in range(M_sub)] for _ in range(72)]
        CL = [rng.randrange(P) for _ in range(q_sub)] + [0] * (M_sub - q_sub)
        Y = [[0] * M_sub for _ in range(72)]; yn_v = [0] * M_sub
        for j in range(M_sub):
            v = [C[k][j] for k in range(72)] + [CL[j]] + [0] * (128 - 73)
            fo = ftft_gen(v, 0, 128, 73, 73 if j < q_sub else 72, r0, omega128)
            assert fo == (828 if j < q_sub else 826)
            for k in range(72): Y[k][j] = v[k]
            yn_v[j] = v[72]
        Rsub = list(yn_v); assert ftft_gen(Rsub, 0, M_sub, q_sub, M_sub, sub_r0, w_sub) == 90
        assert Rsub[:q_sub] == [eval_poly(yn_v, sr) for sr in sub_rs]
        kt = [0] * M_sub; recC = [[0] * M_sub for _ in range(72)]; recCL = [0] * q_sub
        for j in range(q_sub, M_sub):
            v = [Y[k][j] for k in range(72)] + [0] * (128 - 72)
            io, ynj = itft_gen(v, 0, 128, 72, r0, omega128, False, True)
            assert io == 939
            for k in range(72): recC[k][j] = v[k]
            kt[j] = (M_sub * ynj) % P
        sa = Rsub[:q_sub] + kt[q_sub:]
        assert itft_gen(sa, 0, M_sub, q_sub, sub_r0, w_sub, True) == 99
        for j in range(q_sub):
            v = [Y[k][j] for k in range(72)] + [(sa[j] * inv(M_sub)) % P] + [0] * (128 - 73)
            assert itft_gen(v, 0, 128, 73, r0, omega128, False) == 945
            for k in range(72): recC[k][j] = v[k]
            recCL[j] = v[72]
        for k in range(72): assert recC[k] == [(128 * x) % P for x in C[k]]
        assert recCL == [(128 * x) % P for x in CL[:q_sub]]

# (2) End-to-end 13-layer native O2 check (TOP4 + MID3 + BOT6 forward & transpose-inverse using V^T V = 64 diag(1, c J))
def k_tw(k, r_deep):
    pows = [0] * k; cur = r_deep
    for idx in range(k - 1, -1, -1): pows[idx] = cur; cur = (cur * cur) % P
    return [[(pows[t] * pow(pow(5, (P - 1) // (1 << (t + 1)), P), bitrev(m, t), P)) % P for m in range(1 << t)] for t in range(k)]

def blk_fwd(vec, k, r_deep):
    a = list(vec); tw = k_tw(k, r_deep); M = 1 << k
    for t in range(k):
        step = M >> t; half = step >> 1
        for m in range(1 << t):
            s = tw[t][m]; base = m * step
            for i in range(half):
                u, v = a[base + i], (s * a[base + half + i]) % P
                a[base + i] = (u + v) % P; a[base + half + i] = (u - v) % P
    return a

def blk_inv(vec, k, r_deep):
    a = list(vec); pows_i = [0] * k; cur = inv(r_deep); M = 1 << k
    for idx in range(k - 1, -1, -1): pows_i[idx] = cur; cur = (cur * cur) % P
    for t in range(k - 1, -1, -1):
        step = M >> t; half = step >> 1; wi = inv(pow(5, (P - 1) // (1 << (t + 1)), P))
        for m in range(1 << t):
            si = (pows_i[t] * pow(wi, bitrev(m, t), P)) % P; base = m * step
            for i in range(half):
                u, v = a[base + i], a[base + half + i]
                a[base + i] = (u + v) % P; a[base + half + i] = ((u - v) * si) % P
    return a

def blk_bot6_tinv(vec, r_deep, delta_inv):
    a = list(vec); tw = k_tw(6, r_deep)
    for t in range(5, -1, -1):
        step = 64 >> t; half = step >> 1
        for m in range(1 << t):
            s = tw[t][m]; base = m * step
            for i in range(half):
                u, v = a[base + i], a[base + half + i]
                a[base + i] = (u + v) % P; a[base + half + i] = (s * (u - v)) % P
    ci = inv(pow(r_deep, 64, P)); ec = (delta_inv * ci) % P
    return [(delta_inv * a[0]) % P] + [(ec * a[64 - i]) % P for i in range(1, 64)]

c0_s = pow(5, (P - 1) // (1 << 14), P); w13 = pow(5, (P - 1) // 8192, P); w7 = pow(5, (P - 1) // 128, P); w16 = pow(5, (P - 1) // 16, P)
rs13 = split_roots(8192, c0_s, w13)
n0_s, rlen_s = 11, 512; poly_s = [rng.randrange(P) for _ in range(n0_s * rlen_s)]
c_top = pow(c0_s, 1 << 9, P); c_mid = pow(c0_s, 1 << 6, P)
rows_s = [[0] * rlen_s for _ in range(n0_s)]
for off in range(rlen_s):
    y = blk_fwd([poly_s[rr * rlen_s + off] for rr in range(n0_s)] + [0] * (16 - n0_s), 4, c_top)
    for rr in range(n0_s): rows_s[rr][off] = y[rr]
for rr in range(n0_s):
    rd = (c_mid * pow(w7, bitrev(rr, 4), P)) % P
    for off in range(64):
        y = blk_fwd([rows_s[rr][b * 64 + off] for b in range(8)], 3, rd)
        for b in range(8): rows_s[rr][b * 64 + off] = y[b]
vals_s = []
for rr in range(n0_s):
    for b in range(8):
        rd = (c0_s * pow(w13, bitrev(rr * 8 + b, 7), P)) % P
        vals_s.extend(blk_fwd(rows_s[rr][b * 64:(b + 1) * 64], 6, rd))
for idx in range(0, len(vals_s), 64):
    assert vals_s[idx] == eval_poly(poly_s, rs13[idx])
di_s = rng.randrange(1, P)
rows_r = [[0] * rlen_s for _ in range(n0_s)]
for rr in range(n0_s):
    for b in range(8):
        g_i = rr * 8 + b; rd = (c0_s * pow(w13, bitrev(g_i, 7), P)) % P
        rows_r[rr][b * 64:(b + 1) * 64] = blk_bot6_tinv(vals_s[g_i * 64:(g_i + 1) * 64], rd, di_s)
    rd_m = (c_mid * pow(w7, bitrev(rr, 4), P)) % P
    for off in range(64):
        y = blk_inv([rows_r[rr][b * 64 + off] for b in range(8)], 3, rd_m)
        for b in range(8): rows_r[rr][b * 64 + off] = y[b]
sc_s = (8192 * di_s) % P
for off in range(rlen_s):
    A = [rows_r[rr][off] for rr in range(n0_s)] + [0] * (16 - n0_s)
    itft_gen(A, 0, 16, n0_s, c_top, w16, False)
    for rr in range(n0_s): assert A[rr] == (sc_s * poly_s[rr * rlen_s + off]) % P

# Verify STAGE_B_SCALE and digit-factored bit-reversed Stage-B root tables on O1
fD0 = 0x28cf6129b49568f76cbbcb977dae09a15d9b0b6c18a191886de5f7aae3a6297b
OUTSCALE = 0x1fecbbba401dc7edfd4b72201eaca3cd33c6def815de4cfcb2f55ef6edd97bf3
STAGE_B_SCALE = 0x06cf18d44cc0b15a61a3d2f961eeb74890baf5ee09f6715309f75127995e3245
assert (STAGE_B_SCALE * 2 * fD0 * (1 << 30)) % P == OUTSCALE
zeta = pow(5, (P - 1) // (1 << 31), P)
omega = (zeta * zeta) % P
assert pow(zeta, 1 << 30, P) == P - 1 and pow(omega, 1 << 30, P) == 1
b_digits = [(6, 37), (5, 32), (6, 64), (6, 64), (7, 128)]
tabs, tabs_i = [], []
bit_pos = 0
for idx_d, (bits_d, cnt_d) in enumerate(b_digits):
    t_arr = [pow(zeta, bitrev(t, bits_d) << bit_pos, P) for t in range(cnt_d)]
    ti_arr = [(STAGE_B_SCALE * inv(x)) % P if idx_d == 0 else inv(x) for x in t_arr]
    tabs.append(t_arr); tabs_i.append(ti_arr)
    bit_pos += bits_d
assert bit_pos == 30
rng_b = random.Random(20261210 + 7)
for _ in range(256):
    k = rng_b.randrange(610795520)
    s_val, t_val = 1, 1
    rem = k; sh = 30
    for idx_d, (bits_d, _) in enumerate(b_digits):
        sh -= bits_d
        d = (rem >> sh) & ((1 << bits_d) - 1)
        s_val = (s_val * tabs[idx_d][d]) % P
        t_val = (t_val * tabs_i[idx_d][d]) % P
    assert (s_val * s_val) % P == pow(omega, bitrev(k, 30), P)
    assert (s_val * t_val) % P == STAGE_B_SCALE

# (3) Full deterministic ledger reconciliation & exact 100,000th-power inequalities
def mid_cost(ng, rl, ms, inv_d, c0x):
    t = 0
    for k in ms:
        nb = rl // (1 << k); blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3; tw = (1 << k) + 8 + int(inv_d) + c0x
        t += ng * (tw + nb * blk) + 40; ng *= (1 << k); rl //= (1 << k)
    return t

n_pts, n_nodes, n_blk6, n_grp6 = 610795520, 1165, 9543680, 596480
c0x = 0
MID_F1 = mid_cost(72, 8388608, [6, 6, 5], False, 0) + (mid_cost(13, 524288, [5, 4, 4], False, 0) if 13 > 0 else 0)
MID_I1 = mid_cost(72, 8388608, [6, 6, 5], True, 0) + (mid_cost(13, 524288, [5, 4, 4], True, 0) if 13 > 0 else 0)
MID_F2 = mid_cost(72, 8388608, [6, 6, 5], False, c0x) + (mid_cost(13, 524288, [5, 4, 4], False, c0x) if 13 > 0 else 0)
MID_I2 = mid_cost(72, 8388608, [6, 6, 5], True, c0x) + (mid_cost(13, 524288, [5, 4, 4], True, c0x) if 13 > 0 else 0)
assert (MID_F1, MID_I1, MID_F2, MID_I2) == (19327909432, 19328216109, 19327909432, 19328216109)
BOT6_O1 = n_blk6 * 1670 + n_grp6 * 6 + 20
BOT6_O2 = n_blk6 * (1992 + c0x) + n_grp6 * (9 + c0x) + 20
BOT6_B1 = 2 * n_pts - n_blk6
BOT6_GR = n_blk6 * 2375 + n_grp6 * 6 + 20
STEP_B0 = BOT6_O1 + MID_I1 + MID_F2 + 16208364032 + BOT6_O2 + MID_I2 + MID_F1 + 16208364032 + 20
STEP_B1 = STEP_B0 + BOT6_B1
GR_STEP = 13877904384 + 2 * MID_F1 + BOT6_GR + MID_I1 + 9829351936 + 40
assert (STEP_B0, STEP_B1, GR_STEP) == (144686882566, 145898929926, 104361110233)
ROW_C = (7603617 + 2817749976950 + 209469470033 + 72247478031 + 71128580872 + 3664778965
         + 42220424066 + 3664778965 + 75788237943 + 9034164922 + 28847231761834
         + 82496654541 + 73119869730 + 1000)
assert ROW_C == 32307823781469
N_MAX = 3548884 + 1228 + 315715858568 + ROW_C + 11627462697177 + 12603760 + 60399340952 + 8292 + 1012 + 1000000
assert N_MAX == 44311418841342
C_UNIT = 363; FOOTPRINT = 78248777620
assert (N_MAX ** 100000) < (C_UNIT ** 100000) * (1 << 3682892)
assert (N_MAX ** 100000) >= (C_UNIT ** 100000) * (1 << 3682891)
assert (FOOTPRINT ** 100000) < (1 << 3618735)
assert (FOOTPRINT ** 100000) >= (1 << 3618734)
print("ALL R=7 BIT-EXACT PALLAS & FULL LEDGER VERIFICATION CHECKS PASSED 100%!")
```

### E.2 Row D = 11,627,462,697,177

The Euclid driver of 4.4 makes 36 repetitions. Repetitions 1-35: the inversion-free node of budget `k = 2^j - 1` (the largest with `k <= min(2^26 - 1, (n - 1)/2)`) on the top window, the apply of `adj(M)` to the whole pair (4.4: a plan at every one of these steps), then one division with the quotient and return tests; `node` is the charge of the node (`pd_node(j) + 10`), `apply` that of the apply, the last column the repetition with the call, the arena, the matrix handoff and allocations, the division and the tests; `node` includes the fold and the two-output passes of 4.4. Repetition 36 (`(n - 1)/2 < 127`) is the lean half-gcd of `2bacc5bb`; below degree `192` the classical Euclid runs 100 steps.

| repetition | operand lengths | j | k | node | apply | repetition total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 610,351,563, 610,351,562 | 26 | 67,108,863 | 1,122,371,745,283 | 296,608,956,758 | 1,429,008,395,139 |
| 2 | 543,242,699, 543,242,698 | 26 | 67,108,863 | 1,122,371,745,283 | 246,964,606,952 | 1,378,357,412,373 |
| 3 | 476,133,835, 476,133,834 | 26 | 67,108,863 | 1,122,371,745,283 | 244,759,366,972 | 1,375,145,539,433 |
| 4 | 409,024,971, 409,024,970 | 26 | 67,108,863 | 1,122,371,745,283 | 195,115,017,192 | 1,324,494,556,693 |
| 5 | 341,916,107, 341,916,106 | 26 | 67,108,863 | 1,122,371,745,283 | 192,909,777,224 | 1,321,282,683,765 |
| 6 | 274,807,243, 274,807,242 | 26 | 67,108,863 | 1,122,371,745,283 | 143,265,427,414 | 1,270,631,700,995 |
| 7 | 207,698,379, 207,698,378 | 26 | 67,108,863 | 1,122,371,745,283 | 92,604,270,299 | 1,218,963,910,920 |
| 8 | 140,589,515, 140,589,514 | 26 | 67,108,863 | 1,122,371,745,283 | 47,119,835,560 | 1,172,472,843,221 |
| 9 | 73,480,651, 73,480,650 | 25 | 33,554,431 | 528,002,238,323 | 23,102,298,289 | 552,642,958,414 |
| 10 | 39,926,219, 39,926,218 | 24 | 16,777,215 | 247,799,342,107 | 11,386,082,118 | 260,002,425,739 |
| 11 | 23,149,003, 23,149,002 | 23 | 8,388,607 | 115,993,787,487 | 10,584,811,690 | 127,034,890,547 |
| 12 | 14,760,395, 14,760,394 | 22 | 4,194,303 | 54,141,399,665 | 5,271,656,728 | 59,688,992,691 |
| 13 | 10,566,091, 10,566,090 | 22 | 4,194,303 | 54,141,399,665 | 5,107,920,502 | 59,462,341,905 |
| 14 | 6,371,787, 6,371,786 | 21 | 2,097,151 | 25,268,263,633 | 2,407,529,947 | 27,798,637,782 |
| 15 | 4,274,635, 4,274,634 | 21 | 2,097,151 | 25,268,263,633 | 1,226,974,696 | 26,586,625,251 |
| 16 | 2,177,483, 2,177,482 | 20 | 1,048,575 | 11,757,661,425 | 596,558,009 | 12,400,517,588 |
| 17 | 1,128,907, 1,128,906 | 19 | 524,287 | 5,452,955,633 | 290,781,118 | 5,767,490,521 |
| 18 | 604,619, 604,618 | 18 | 262,143 | 2,519,612,769 | 142,463,603 | 2,674,557,950 |
| 19 | 342,475, 342,474 | 17 | 131,071 | 1,159,398,921 | 129,984,159 | 1,296,228,562 |
| 20 | 211,403, 211,402 | 16 | 65,535 | 530,981,965 | 64,321,477 | 599,330,876 |
| 21 | 145,867, 145,866 | 16 | 65,535 | 530,981,965 | 33,217,352 | 567,243,711 |
| 22 | 80,331, 80,330 | 15 | 32,767 | 241,850,975 | 15,430,442 | 258,916,787 |
| 23 | 47,563, 47,562 | 14 | 16,383 | 110,090,687 | 13,862,524 | 124,884,069 |
| 24 | 31,179, 31,178 | 13 | 8,191 | 49,805,663 | 6,961,650 | 57,345,915 |
| 25 | 22,987, 22,986 | 13 | 8,191 | 49,805,663 | 6,638,878 | 56,900,263 |
| 26 | 14,795, 14,794 | 12 | 4,095 | 22,363,679 | 3,331,524 | 25,974,797 |
| 27 | 10,699, 10,698 | 12 | 4,095 | 22,363,679 | 3,172,570 | 25,754,403 |
| 28 | 6,603, 6,602 | 11 | 2,047 | 9,946,095 | 1,586,460 | 11,662,645 |
| 29 | 4,555, 4,554 | 11 | 2,047 | 9,946,095 | 846,493 | 10,891,958 |
| 30 | 2,507, 2,506 | 10 | 1,023 | 4,366,215 | 434,662 | 4,856,215 |
| 31 | 1,483, 1,482 | 9 | 511 | 1,880,227 | 387,082 | 2,300,631 |
| 32 | 971, 970 | 8 | 255 | 784,593 | 211,080 | 1,017,987 |
| 33 | 715, 714 | 8 | 255 | 784,593 | 202,390 | 1,005,457 |
| 34 | 459, 458 | 7 | 127 | 315,111 | 106,483 | 434,564 |
| 35 | 331, 330 | 7 | 127 | 315,111 | 102,883 | 429,044 |

| part of row D | operations |
| --- | ---: |
| the 35 repetitions above (outer step: node, apply, call; then the division with the quotient and return tests) | 11,627,461,658,811 |
| repetition 36: operands 203, 202, the lean half-gcd of `1aa56884` with `k = 101` (charge 669,798), the division and tests | 658,959 |
| the classical Euclid below degree 192 (100 steps, quotient test each) | 375,070 |
| driver entry (the table of the 27 scales `1/2^a`: one allocation, 26 multiplications, 27 stores, the loop) | 355 |
| driver exit (the frees, inversion of the leading coefficient, normalisation) | 2,863 |
| stage bookkeeping (entry, exit, the free of `g`) | 1,119 |
| **row D** | **11,627,462,697,177** |

### E.3 Totals and the allocation walk of one trial

```
m = 610,351,562 | truncated point sets: n1 = 610,795,520 of N = 1,073,741,824 (TRC = 1165 of 2048 nodes) | squaring steps 199 of which with S: 45
S_C = 39,613,855,587,716
S_D normal local charges of the tree = 11,627,462,697,177
S_D of the lean stage D on the normal remainder sequence, with the quotient and return tests = 11,627,462,697,177
S_D = 11,627,462,697,177
stage D outer steps on the inversion-free half-gcd (operand lengths, j, budget k = 2^j - 1, node, apply, step total):
  610,351,563, 610,351,562 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 296,608,956,758 step 1,420,859,751,654
  543,242,699, 543,242,698 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 246,964,606,952 step 1,371,215,401,848
  476,133,835, 476,133,834 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 244,759,366,972 step 1,369,010,161,868
  409,024,971, 409,024,970 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 195,115,017,192 step 1,319,365,812,088
  341,916,107, 341,916,106 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 192,909,777,224 step 1,317,160,572,120
  274,807,243, 274,807,242 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 143,265,427,414 step 1,267,516,222,310
  207,698,379, 207,698,378 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 92,604,270,299 step 1,216,855,065,195
  140,589,515, 140,589,514 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 47,119,835,560 step 1,171,370,630,456
  73,480,651, 73,480,650 j = 25 k = 33,554,431 node 528,002,238,323 apply 23,102,298,289 step 552,044,062,129
  39,926,219, 39,926,218 j = 24 k = 16,777,215 node 247,799,342,107 apply 11,386,082,118 step 259,655,187,694
  23,149,003, 23,149,002 j = 23 k = 8,388,607 node 115,993,787,487 apply 10,584,811,690 step 126,813,481,622
  14,760,395, 14,760,394 j = 22 k = 4,194,303 node 54,141,399,665 apply 5,271,656,728 step 59,530,498,326
  10,566,091, 10,566,090 j = 22 k = 4,194,303 node 54,141,399,665 apply 5,107,920,502 step 59,366,762,100
  6,371,787, 6,371,786 j = 21 k = 2,097,151 node 25,268,263,633 apply 2,407,529,947 step 27,734,515,257
  4,274,635, 4,274,634 j = 21 k = 2,097,151 node 25,268,263,633 apply 1,226,974,696 step 26,553,960,006
  2,177,483, 2,177,482 j = 20 k = 1,048,575 node 11,757,661,425 apply 596,558,009 step 12,383,580,983
  1,128,907, 1,128,906 j = 19 k = 524,287 node 5,452,955,633 apply 290,781,118 step 5,758,418,236
  604,619, 604,618 j = 18 k = 262,143 node 2,519,612,769 apply 142,463,603 step 2,669,417,825
  342,475, 342,474 j = 17 k = 131,071 node 1,159,398,921 apply 129,984,159 step 1,293,054,517
  211,403, 211,402 j = 16 k = 65,535 node 530,981,965 apply 64,321,477 step 597,139,871
  145,867, 145,866 j = 16 k = 65,535 node 530,981,965 apply 33,217,352 step 566,035,746
  80,331, 80,330 j = 15 k = 32,767 node 241,850,975 apply 15,430,442 step 258,200,342
  47,563, 47,562 j = 14 k = 16,383 node 110,090,687 apply 13,862,524 step 124,413,384
  31,179, 31,178 j = 13 k = 8,191 node 49,805,663 apply 6,961,650 step 56,998,110
  22,987, 22,986 j = 13 k = 8,191 node 49,805,663 apply 6,638,878 step 56,675,338
  14,795, 14,794 j = 12 k = 4,095 node 22,363,679 apply 3,331,524 step 25,811,312
  10,699, 10,698 j = 12 k = 4,095 node 22,363,679 apply 3,172,570 step 25,652,358
  6,603, 6,602 j = 11 k = 2,047 node 9,946,095 apply 1,586,460 step 11,591,320
  4,555, 4,554 j = 11 k = 2,047 node 9,946,095 apply 846,493 step 10,851,353
  2,507, 2,506 j = 10 k = 1,023 node 4,366,215 apply 434,662 step 4,830,970
  1,483, 1,482 j = 9 k = 511 node 1,880,227 apply 387,082 step 2,283,066
  971, 970 j = 8 k = 255 node 784,593 apply 211,080 step 1,004,262
  715, 714 j = 8 k = 255 node 784,593 apply 202,390 step 995,572
  459, 458 j = 7 k = 127 node 315,111 apply 106,483 step 426,599
  331, 330 j = 7 k = 127 node 315,111 apply 102,883 step 422,999
peak of the live set, stage A = 19,545,456,704 bytes
peak of the live set, stage B = 49,610,227,904 bytes
peak of the live set, stage C = 78,236,325,632 bytes
peak of the live set, stage D = 77,745,620,416 bytes
two-ended pool: blocks of more than 2^19 bytes; largest sum of the two ends after each stage (bytes): init 0, A 19,545,456,704, B 49,610,227,904, C 78,236,325,632, D 78,236,325,632; at most 12 blocks; 908 blocks examined in all
slab classes (class: peak number of live blocks): 7: 2, 8: 2, 10: 1, 11: 4, 12: 2, 13: 10, 14: 6, 15: 6, 16: 8, 17: 8, 18: 4, 19: 6; slab area = 6,162,176 bytes
arena = 78,242,504,832 bytes (two-ended pool 78,236,325,632 + 128, slab classes 6,162,176, stages E and later 16,896), memory = 78,248,183,252 bytes, log2 = 36.18734
stage D on the two-ended pool (blocks of more than 2^19 bytes): after init, A, B, C: low end 19,545,456,704, high end 19,545,456,704, live 39,090,913,408, largest sum so far 78,236,325,632
  stage D: 488 pool events (243 allocations, 245 frees) on 245 distinct blocks; the first 24:
  alloc #3           34,359,730,240 bytes pool H | live     73,450,643,648 | pool low     19,545,456,704 high     53,905,186,944 sum     73,450,643,648
  free  #3           34,359,730,240 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #4            2,147,483,776 bytes pool H | live     41,238,397,184 | pool low     19,545,456,704 high     21,692,940,480 sum     41,238,397,184
  alloc #5            2,147,483,776 bytes pool H | live     43,385,880,960 | pool low     19,545,456,704 high     23,840,424,256 sum     43,385,880,960
  alloc #6            2,147,483,776 bytes pool H | live     45,533,364,736 | pool low     19,545,456,704 high     25,987,908,032 sum     45,533,364,736
  alloc #7            2,147,483,776 bytes pool H | live     47,680,848,512 | pool low     19,545,456,704 high     28,135,391,808 sum     47,680,848,512
  alloc #8            6,442,451,008 bytes pool L | live     54,123,299,520 | pool low     25,987,907,712 high     28,135,391,808 sum     54,123,299,520
  alloc #9            6,442,451,008 bytes pool L | live     60,565,750,528 | pool low     32,430,358,720 high     28,135,391,808 sum     60,565,750,528
  alloc #10           6,442,451,008 bytes pool L | live     67,008,201,536 | pool low     38,872,809,728 high     28,135,391,808 sum     67,008,201,536
  alloc #11           6,442,451,008 bytes pool L | live     73,450,652,544 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #4            2,147,483,776 bytes pool   | live     71,303,168,768 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #5            2,147,483,776 bytes pool   | live     69,155,684,992 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #6            2,147,483,776 bytes pool   | live     67,008,201,216 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #7            2,147,483,776 bytes pool   | live     64,860,717,440 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  alloc #12           6,442,451,008 bytes pool L | live     71,303,168,448 | pool low     51,757,711,744 high     19,545,456,704 sum     71,303,168,448
  alloc #13           6,442,451,008 bytes pool L | live     77,745,619,456 | pool low     58,200,162,752 high     19,545,456,704 sum     77,745,619,456
  free  #12           6,442,451,008 bytes pool   | live     71,303,168,448 | pool low     58,200,162,752 high     19,545,456,704 sum     77,745,619,456
  free  #13           6,442,451,008 bytes pool   | live     64,860,717,440 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #8            6,442,451,008 bytes pool   | live     58,418,266,432 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #9            6,442,451,008 bytes pool   | live     51,975,815,424 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #10           6,442,451,008 bytes pool   | live     45,533,364,416 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #11           6,442,451,008 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #14          34,359,730,240 bytes pool H | live     73,450,643,648 | pool low     19,545,456,704 high     53,905,186,944 sum     73,450,643,648
  free  #14          34,359,730,240 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 78,236,325,632 bytes
PEAKS {'A': 19545456704, 'B': 49610227904, 'C': 78236325632, 'D': 77745620416} 78242504832 78248183252
```

### E.3.1 The allocation trace of stage C

The same allocator on the 19 pool events of stage C (the blocks of more than `2^19` bytes). `#1` is the array of `g` carried in from stage A at the high end; `#2`, `#4`, `#10` are arrays of `n'` words, `#3` the tables, `#5` the buffer of the Graeffe prefix (freed), `#6` the Newton reciprocal (allocated first), `#7` the reversed `g`, `#8` the transform array of the doubling products (`3 * 2^26` words), `#9` the array of the quotient product (`3 * 2^27` words), `#11` the tail and batch buffer.

```
stage C on the two-ended pool (blocks of more than 2^19 bytes): after init, A, B: low end 0, high end 19,545,456,704, live 19,545,456,704, largest sum so far 49,610,227,904
  stage C: 19 pool events (10 allocations, 9 frees) on 11 distinct blocks; all 19:
  alloc #2           19,545,456,704 bytes pool L | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #3                  562,624 bytes pool L | live     39,091,476,032 | pool low     19,546,019,328 high     19,545,456,704 sum     39,091,476,032
  alloc #4           19,545,456,704 bytes pool L | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #5               53,936,192 bytes pool L | live     58,690,868,928 | pool low     39,145,412,224 high     19,545,456,704 sum     58,690,868,928
  free  #5               53,936,192 bytes pool   | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #6            4,309,174,080 bytes pool H | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  alloc #7            4,309,174,080 bytes pool H | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  alloc #8            6,442,451,008 bytes pool H | live     73,697,731,904 | pool low     39,091,476,032 high     34,606,255,872 sum     73,697,731,904
  free  #8            6,442,451,008 bytes pool   | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  free  #7            4,309,174,080 bytes pool   | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  alloc #9           12,884,901,952 bytes pool H | live     75,831,008,768 | pool low     39,091,476,032 high     36,739,532,736 sum     75,831,008,768
  free  #9           12,884,901,952 bytes pool   | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  free  #6            4,309,174,080 bytes pool   | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #10          19,545,456,704 bytes pool L | live     78,182,389,440 | pool low     58,636,932,736 high     19,545,456,704 sum     78,182,389,440
  alloc #11              53,936,192 bytes pool L | live     78,236,325,632 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #4           19,545,456,704 bytes pool   | live     58,690,868,928 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #10          19,545,456,704 bytes pool   | live     39,145,412,224 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #11              53,936,192 bytes pool   | live     39,091,476,032 | pool low     19,546,019,328 high     19,545,456,704 sum     39,091,476,032
  free  #3                  562,624 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  the 8 events that raise the high-water mark (the last 8 shown; event number first):
  [3]   alloc #4           19,545,456,704 bytes pool L | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  [4]   alloc #5               53,936,192 bytes pool L | live     58,690,868,928 | pool low     39,145,412,224 high     19,545,456,704 sum     58,690,868,928
  [6]   alloc #6            4,309,174,080 bytes pool H | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  [7]   alloc #7            4,309,174,080 bytes pool H | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  [8]   alloc #8            6,442,451,008 bytes pool H | live     73,697,731,904 | pool low     39,091,476,032 high     34,606,255,872 sum     73,697,731,904
  [11]   alloc #9           12,884,901,952 bytes pool H | live     75,831,008,768 | pool low     39,091,476,032 high     36,739,532,736 sum     75,831,008,768
  [14]   alloc #10          19,545,456,704 bytes pool L | live     78,182,389,440 | pool low     58,636,932,736 high     19,545,456,704 sum     78,182,389,440
  [15]   alloc #11              53,936,192 bytes pool L | live     78,236,325,632 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  the pool at the high-water mark (event 15): 78,236,325,632 bytes = low end 58,690,868,928 + high end 19,545,456,704
    low end, 5 blocks from its own end of the pool (bytes, block; free = unallocated):
          19,545,456,704 #2
                 562,624 #3
          19,545,456,704 #4
          19,545,456,704 #10
              53,936,192 #11
    high end, 1 blocks from its own end of the pool (bytes, block; free = unallocated):
          19,545,456,704 #1 carried in (g)
  after stage C: low end 19,545,456,704, high end 19,545,456,704; high-water mark of the pool over the trial 78,236,325,632 bytes
```

## Appendix L: the line program `L` (this entry; the form of mpjunior92 `a5cf9f85`, listing form of `4c6dc4cf` Appendix L)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`. Every lane is held as its true value divided by a known nonzero scale; an S-box of a held lane is 3 multiplications and divides the true output by the fifth power of the scale, which the next linear layer absorbs, each output lane held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_k = z0 + a_k z1 + b_k z2 + k_k` (2 multiplications, 3 additions). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P = D` at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3), `h0 = x5 + n1 h1 + n2 h2` (from the old `h1`, `h2`), `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5`: 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 219` at `r = 7`. Every constant is a closed formula of the deployed constants (6.2).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x1fecbbba401dc7edfd4b72201eaca3cd33c6def815de4cfcb2f55ef6edd97bf3`. Our program (standard library only) builds `L` from the organizer constants file, executes it with an operation counter, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 7: 195 operations executed each; also r = 0, 1, 3, 10 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2. At r = 10 it gives the `OUTSCALE` printed in `4c6dc4cf` L.2.

### L.3 Constants of `L` at r = 7

```
e1 = 0x3be50976ed9a36ed2193914455ff9b57110fbf67a5b17ed704b45f293ea16e52
e2 = 0x3f30a282c5b89b63ebabd204830a688ed50a9b6efae93b0434327bc6ee6794ba
r2_a0 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
r2_b0 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
r2_k0 = 0x2ee7536394e8e06338e11ac0050022dbb3b058a98b297c7058173227f0c5f0b5
r2_a1 = 0x2840fd97d3b51c865aebbadaaf03e4d7bb8a06a0ed729dcfdcb232668cc21036
r2_b1 = 0x24d83320489d9f6acf96dd55a02381c22b9ae568c345217a4d3a3ebc6c68733e
r2_k1 = 0x2ccbdb9536e63c46650cd03d3d3591a809a0e4a07b7c585b6e3b8c06db9ef42e
r2_a2 = 0x37d59d01327c0e9ea9ea53e1bb643c6d9e2dd42b1be96d0ae502e5ad6685ef91
r2_b2 = 0x3890183d51fa8d8e79f20615fc8cdc01a44e932c575a7833d6118362f946104a
r2_k2 = 0x007ee07c6df20f7997f9b145f92b2e13ed55421ba5fd692e198160cbd4b2086e
pf_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
pf_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
pf_a1 = 0x221100121572a8263b65bba01d0e91ad18ac96da5b81840991d951d9da018140
pf_b1 = 0x1458a80b29270e6714f9e92fa70b995bd8ec1cb2f79b0f954293ec87bfbcff87
pf_a2 = 0x287ea1b1564e611b49173c693f27aac366a375a476c7c8696cea5904782a2fbd
pf_b2 = 0x2e0f01f74fd7a79d8cbfc7311c78410741d93e542361e72796cf25408f9c2e63
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x0cd2c77285ecc53579886b87e41e55e618d190452bee78baf5347e3e5c78b44b
p0_n2 = 0x3e395c7b99c57b878930070303ef4dccdd24715f6b3862f6fdca19bb306ea6bd
p0_v1 = 0x3f8462bb470adf64f87afa4f9726f23194d816b7faac964eef0606ffda4cb990
p0_v2 = 0x257796d169d7bc7ad92d7693217696630319ec6cb1fe0d85e76dd14aa439635d
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x27e8f27046df429d25a2415d72d3d54225a82e5561d16b6db301105373badc14
p1_n2 = 0x1d63b9402fb89554964761129c38461f4fa58d895f43eb548ebecb0107c93a64
p1_v1 = 0x1840c7133a74ca105369e7de4b1d8350e6b936bff00ded6c66d684efca637d91
p1_v2 = 0x039d756c97368045562494a868f9a3d0f03c804119ceac7121eda25b774a4dfa
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x2d8f0b1f7f73ee7b226cf51727b5fa4875c32ee69be913bc0e1a179955b9ab80
p2_n2 = 0x1ee71121573d2d7a6a995fc3a7a7978cee19ba022a9c572148546fe6a8f2557a
p2_v1 = 0x04ba0b937b99a2931377f6d06fbc16b64177c37f232bf5f5a2553e2428a72a9a
p2_v2 = 0x2b0d755b6e4af9e8ebef238d3f600f72439bf184556eaf08e4b429efc51219a0
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x0d201a32cba83c546df6eaa43f225baa07c83f7594721a7ebd6f21dbc032e1a0
p3_n2 = 0x137d3e29cb61bd37bc7e60da73e7465dd08aed8ba35cbdf48b75fe557f092a99
p3_v1 = 0x11d444246430269dbba3aafcf5a63ba3eebb3c4d70e52c626a0df319dede5752
p3_v2 = 0x3abb705c206447ae40c73d275ca37a29fbad9cce161d74fbb0122940a0a8b6c8
p4_k = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
p4_n1 = 0x14e431375752848f71e798b1b7af60ee261ae1653af051e4fe536b5de22d7eb0
p4_n2 = 0x071e810b33e7810e43326059dc43b650205d2d040b68791ba55e4bc028fb743c
p4_v1 = 0x26233194407bef11393deb350811d39f1387dfbfe2068d4834cb210175f5a0ac
p4_v2 = 0x3aec311f72ff28e54003b3f23aa6bd4ffe11144fcf3c487c59ec8e2ea0222c54
p5_k = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
p5_n1 = 0x2acd945c487325319081bec60151fbd65c4fa007b40fec98f7fa4d2a6f9ed558
p5_n2 = 0x321181477fe80d7bf9732ce115b7a83776b6d905870bce45c4e27c4a6005df08
p5_v1 = 0x06f8301fa60578480f3179d8eeebbbd87b0d3e03b32054a80173495a089d400a
p5_v2 = 0x3d11e2601322259c1cceb76ef69ec60a9c7764ff76aa49b77d1665e27fd184f4
p6_k = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
p6_n1 = 0x3743c81141129a193b9151d70ef9dcd8b4b43a52387525419dcd97049a0a1fd7
p6_n2 = 0x3341b41a8c7a56cd37fe04705b4acf9771d4516d5bcb2ed0678682b908acab84
p6_v1 = 0x0ee8e589b3e12a5064a611ee4cea5583f55256d9526e870be3c1c8c364d443f5
p6_v2 = 0x12b391aef097ee6787743de3e3fd4002535eda1f5727547e19dcf492c2c3c510
x_k0 = 0x1b9fe5a4b7815a79ebc71495d3bc8a5d8f1e18b45df56e56cb8607d5eb239007
x_k1 = 0x256c96a39b9ba3ca782938aafe8e5827de0e7614952f33fa246bbe95d4f5d448
x_k2 = 0x39f553deff9c6c1ff0f47c6c3882c3961b415249e048e46aaa108bf555870b46
r60_a0 = 0x2fab9673b2b8ca7642ae3b2b4ec336bbf2009fee9d7b010d13712b8eeee5282d
r60_b0 = 0x1c76d2b5a1e94ab8e55685bdac22a89052057419379b8b0907563a640f7ce377
r60_k0 = 0x33c89ce5671792b6a6138d5ff5060832cebfc6b2f39c543e1cd379f93e8a6641
r60_a1 = 0x3ce1a17e4465606441ce9e3e4d8c15d2aeeba4c1159d269d7db5762b66c2e5a0
r60_b1 = 0x07798ecbed2fe86f4e30c6a3f0dbc7acd29c3c52d7231ab62f04bea6f02d4eac
r60_k1 = 0x021032c6348034b1b71851e527b6dfbb5651013fd7f9d765acabaa4f21ebe986
r60_a2 = 0x0a91c47a215ebc90dcbe42c32c2f548d154ec78f13cd01fc28c8ef491a2fadb3
r60_b2 = 0x3f2859e69896f2db9e23afacf047feedf12d9010b4d70a68d0cbbbee412ae0ec
r60_k2 = 0x27b2d686aca1ecdb54d760871c922e4cfe9daaeee33bf3dd0f07afe640d1aefd
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x0c7af27a93ab6da86b75d194a180925ae89bca697a82328645aaa74e07a65387
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x3c22a07e6b9d62a159c99fc1604089fb15804410bf77c729afea0d32926936d4
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x26a1442725e6b587a2eaa03de56fea139febbe4be3678955ab134ae6f40bc713
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x33b8a9f2875c683b1dd358f206c73d954971dfae6a69df16f55d00ac61537ae3
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x0c87da0d62debc6ed85a5e3967d392adcf81089ce71fe365871b6cbe434cb188
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x161ccab6b125913fcf859c4a09de3d7a71c0efa91b7d651faf15ea4ce9da8ffc
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.4 Listing of `L` at r = 7 (219 operations; `x` is input and output; `e1`, `e2` and the other names below are the constants of L.3)

```
y1 := + x e1
y2 := + x e2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * r2_a0 z1
m2 := * r2_b0 z2
s := + z0 m1
s := + s m2
x := + s r2_k0
m1 := * r2_a1 z1
m2 := * r2_b1 z2
s := + z0 m1
s := + s m2
y1 := + s r2_k1
m1 := * r2_a2 z1
m2 := * r2_b2 z2
s := + z0 m1
s := + s m2
y2 := + s r2_k2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * pf_a0 z1
m2 := * pf_b0 z2
s := + z0 m1
h0 := + s m2
m1 := * pf_a1 z1
m2 := * pf_b1 z2
s := + z0 m1
h1 := + s m2
m1 := * pf_a2 z1
m2 := * pf_b2 z2
s := + z0 m1
h2 := + s m2
u := + h0 p0_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p0_n1 h1
m2 := * p0_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p0_v1 x5
h1 := + h1 m1
m2 := * p0_v2 x5
h2 := + h2 m2
u := + h0 p1_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p1_n1 h1
m2 := * p1_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p1_v1 x5
h1 := + h1 m1
m2 := * p1_v2 x5
h2 := + h2 m2
u := + h0 p2_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p2_n1 h1
m2 := * p2_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p2_v1 x5
h1 := + h1 m1
m2 := * p2_v2 x5
h2 := + h2 m2
u := + h0 p3_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p3_n1 h1
m2 := * p3_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p3_v1 x5
h1 := + h1 m1
m2 := * p3_v2 x5
h2 := + h2 m2
u := + h0 p4_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p4_n1 h1
m2 := * p4_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p4_v1 x5
h1 := + h1 m1
m2 := * p4_v2 x5
h2 := + h2 m2
u := + h0 p5_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p5_n1 h1
m2 := * p5_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p5_v1 x5
h1 := + h1 m1
m2 := * p5_v2 x5
h2 := + h2 m2
u := + h0 p6_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p6_n1 h1
m2 := * p6_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p6_v1 x5
h1 := + h1 m1
m2 := * p6_v2 x5
h2 := + h2 m2
x := + h0 x_k0
y1 := + h1 x_k1
y2 := + h2 x_k2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * r60_a0 z1
m2 := * r60_b0 z2
s := + z0 m1
s := + s m2
x := + s r60_k0
m1 := * r60_a1 z1
m2 := * r60_b1 z2
s := + z0 m1
s := + s m2
y1 := + s r60_k1
m1 := * r60_a2 z1
m2 := * r60_b2 z2
s := + z0 m1
s := + s m2
y2 := + s r60_k2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * r61_a0 z1
m2 := * r61_b0 z2
s := + z0 m1
s := + s m2
x := + s r61_k0
m1 := * r61_a1 z1
m2 := * r61_b1 z2
s := + z0 m1
s := + s m2
y1 := + s r61_k1
m1 := * r61_a2 z1
m2 := * r61_b2 z2
s := + z0 m1
s := + s m2
y2 := + s r61_k2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * r62_a0 z1
m2 := * r62_b0 z2
s := + z0 m1
s := + s m2
x := + s r62_k0
m1 := * r62_a1 z1
m2 := * r62_b1 z2
s := + z0 m1
s := + s m2
y1 := + s r62_k1
m1 := * r62_a2 z1
m2 := * r62_b2 z2
s := + z0 m1
s := + s m2
y2 := + s r62_k2
t2 := * x x
t4 := * t2 t2
z0 := * t4 x
t2 := * y1 y1
t4 := * t2 t2
z1 := * t4 y1
t2 := * y2 y2
t4 := * t2 t2
z2 := * t4 y2
m1 := * o_a z1
m2 := * o_b z2
s := + z0 m1
x := + s m2
```

## Appendix B: the stage-B point loop on digit-factored bit-reversed root tables on `O1` (`n' = 610,795,520`)

Digits `[(6, 37), (5, 32), (6, 64), (6, 64), (7, 128)]` (bit widths summing to `30`, `650` table words total, `STAGE_B_SCALE = 0x06cf18d44cc0b15a61a3d2f961eeb74890baf5ee09f6715309f75127995e3245` folded into `A_0'`) satisfy `s^2 = omega^(rev_30(k))` and `s * t = STAGE_B_SCALE` at every `k < 610,795,520` (verified bit-exact over Pallas `F_p` in Appendix E.1). Exact Stage B ledger:
- Digit loop: `12` setup + `digit 0 (6 bits, span 16,777,216): 37 iters * 5 = 185; digit 1 (5 bits, span 524,288): 1,165 iters * 7 = 8,155; digit 2 (6 bits, span 8,192): 74,560 iters * 7 = 521,920; digit 3 (6 bits, span 128): 4,771,840 iters * 7 = 33,402,880; inner digit 4 (7 bits): 610,795,520 pts * (438+18) = 278,522,757,120` = `278,556,690,272` ops;
- Root table build (`16,000`), two-level root table (`394,216`), alloc/plan (`6,000`), out-of-place `7 | [6, 6, 5] | 6` inverse (`37,158,750,785`), monic check + cleanup (`1,295`) -> **Row B = `315,715,858,568`** ops.

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `a5cf9f85`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
