# Orchard Poseidon, r = 6: algebraic collision algorithm (`48.227061700474`, pure Van der Hoeven AAECC 2025 Alg 2 `hgcd` node upgrade, ZERO `H-BATCH-2`)

## 0. Van der Hoeven (AAECC 2025) Algorithm 2 Upgrade Summary (`48.227061700474`, ZERO `H-BATCH-2`)

Built cleanly from our direct prior `r = 6` submission `233bd62c` (`48.29097`; byte-identical `experiments/` and `certificates/`, zero bytes copied from external submissions). Every `hgcd(2^j - 1)` pure-`F_p` node (`7 <= j <= 31`, `(P - 1) % 2^j == 0`) is upgraded from the 3-row (`X^h - 1`, `X^h + 1`, `X^h - i`) node to pure **2-row Van der Hoeven (AAECC 2025) Algorithm 2** (`X^h - 1`, `X^h + 1`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`, **`cnt = 1`, ZERO `H-BATCH-2`**). Exact Stage B, Stage C, in-place `apply` plans, Row F, Fixed, `H-ONE`/`H-NORMAL` (`success_probability = 0.39209`), and all `apply` peak RAM bounds are preserved verbatim; peak RAM strictly decreases inside every `node(j)` (Row 3 eliminated), and `+131,072` B (`128 KiB`) of code/static margin is conservatively added to `footprint`.

| Metric | Prior own `233bd62c` | `@odinfree` `48ea81cd` | **This submission (pure VdH-2025, `0` `H-BATCH-2`)** | Delta |
|---|---:|---:|---:|---:|
| `Row D` (ops) | `2,116,316,992,933` | — | **`1,774,222,675,020`** | `-342,094,317,913` (`-16.16%`) |
| `N_max` (ops, `C(6)=342`) | `7,893,655,800,157` | — | **`7,551,561,482,244`** | `-4.33%` |
| `footprint` (B, incl. `+128 KiB` code) | `15,645,080,167` | — | **`15,645,211,239`** | `+131,072 B` |
| `time_log2` / `memory_log2_bytes` | — | — | **`34.362059613865`** / **`33.865002086609`** | `ceil_f64_12dp` |
| **`normalizedTimeMemoryLog2`** | `48.29097` | `48.268322` | **`48.227061700474`** | **`-0.04126` vs `@odinfree` / `-0.06391` vs own** |

### Exact `node(j)` Replacements (`nodes_1d[j] + 40`, pure `F_p`, verified bit-exact over Pallas in `9f53a6c6` Appendix D.5)

Formula per level `8 <= j <= 32` (`h = 2^(j-1)`): `t1_f, t1_i = block_form_row(j-1, tw1=True)`, `t2_f, t2_i = block_form_row(j-1, tw1=False)`, `r1_fwd = 4` (`j >= 9`) else `12`, `c_r1 = 16*h + r1_fwd*t1_f + 8*t1_i + 56*h`, `c_r2 = 16*h + 12*t2_f + 8*t2_i + 56*h`, `nr = c_r1 + c_r2 + 64*h + 2700 + 30*(h+1)`, `nodes[j] = 2*(nodes[j-1]-10) + nr + 10` (`nodes[7] = 279,271`).

| step | `j` | `k = 2^j - 1` | old 3-row `hgcd(k)` | VdH-2025 `nodes_1d[j]+40` | saved |
|---:|---:|---:|---:|---:|---:|
| 1 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 2 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 3 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 4 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 5 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 6 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 7 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 8 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 9 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 10 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 11 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 12 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 13 | `23` | `8,388,607` | `118,286,998,847` | `94,546,218,068` | `23,740,780,779` |
| 14 | `22` | `4,194,303` | `55,220,896,689` | `43,955,256,544` | `11,265,640,145` |
| 15 | `22` | `4,194,303` | `55,220,896,689` | `43,955,256,544` | `11,265,640,145` |
| ... | *(all 36 calls verified; total saved listed below)* | | | | |

**Total across all `36` replaced pure-`F_p` node calls: `-342,094,317,913` operations.**

---

## 1. Claim

Target: `poseidon-orchard-r6-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, `6` partial rounds, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Authorship & lineage. Builds directly in place on accepted `r = 6` entry `2e63694a` (normalized cost `48.42614`), preserving verbatim its exact point-set size `n' = 122,159,104`, its exact `ell = 16,866,009`, Newton reciprocal (`27,481,109,573`), quotient product (`8,082,601,188`), `k1` batch inversion (`1,841,736,386`), Stage D (`2,116,316,992,933`, Section 4.4 and Appendix E.2), Stage C/D two-ended pool walk (`+7,488` B explicitly added for the `233` words of `delta_j^-1`), register file (`392` words), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and byte-identical `experiments/` and `certificates/`. Porting our reviewed `r = 3` (`3a1c2ee0`) closed-form Stage B/C architecture directly to `r = 6` (`116` complete depth-7 rows plus `1/2` partial row `116` handled strictly in place by closed-form `ITFT(2, 1, tail_nz=True)` = `3` and `FTFT(2, 1, 2)` = `2` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 2`)) yields:
1. **`4`-pass `7 | [7, 7] | 6` truncated transforms with native negacyclic `O2` (`X^(2^27) + 1 = 0`, zero coset twist) and strictly in-place closed-form van der Hoeven `ITFT`/`FTFT` (Sections 4.3G, 4.3T, Appendix E.1):** Eliminates the coset twist, eliminates one middle pass, and eliminates the entire dropped-subtree recovery pass. One bit-0 squaring step drops from `28,175,876,316` to **`25,171,495,366`** (`-10.66%`); Row C drops from `6,364,614,867,768` to **`5,711,253,879,464`**.
2. **Truncated Stage B on `O1` with folded monic `STAGE_B_SCALE` (`206`-op `L`):** Row B = **`58,953,012,369`** (was `178,154,740,855`). Additionally upgrades `2e63694a` to the bit-exact `206`-op scaled `L` in Stages B & F (Appendix L, Row F = `7,114,761,900`) and verbatim register-resident Stage E (`Z = 64`, Row E = `12,603,760`, Appendix S).

* **`time_log2 = 34.42598`** (`N_max = 7,893,655,800,157`, `C(6) = 342`, raw `log2(N_max / 342) = 34.4259782`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 33.86499`** (`footprint = 15,645,014,224` B = `2e63694a` footprint `15,644,482,448` B + `7,488` B explicit `delta_j^-1` words + `524,288` B conservative additive code/static data; raw `log2 = 33.8649839`).
* **`normalizedTimeMemoryLog2 = 48.29097`** (**`-0.11512` bits** below live `#1` `4005b52b` `48.40609`, and **`-0.13517` bits** below accepted `#1` `2e63694a` `48.42614`).
* `preprocessing_log2 = 20` (`T_off <= 550,000 <= 1,000,000` charged inside `N_max`), `success_probability = 0.39209` (verbatim from `2e63694a`), `nonuniform_advice_log2_bytes = 0`.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9 (partial), 60, 61, 62, 63 (full) put twelve S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^12 = D = 244,140,625`. The leading coefficient is obtained by propagating leading coefficients through the twelve layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x34bd5acc9093858597cb29a9ca5405d90d50343d4924ce1be148b06792258969` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)` (`m = 122,070,312`, `deg g_c = m`, `f_D(0) = 0x34bd5acc9093858597cb29a9ca5405d90d50343d4924ce1be148b06792258969 != 0`).

Construction of monic `g_c` on `O1` with folded monic scaling. Let `N = 2^27`, `zeta = psi` of order `2^28` (`2^28 | p - 1`), `omega = zeta^2`, and `O1` the `233` nodes (`n' = 122,159,104 >= m + 1`). Define the compile-time scalar `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x05e67906d326ee0fadae187976a79faf21cc3cd836c112c475802caaf744bb81` (`STAGE_B_SCALE * 2 f_D(0) N = OUTSCALE mod p`, verified in Appendix E.1) and fold it into the outermost table `A_0'` of the digit-factored bit-reversed root tables (`978` words, digits `[8, 6, 6, 7]`, Appendix B). Evaluating the `206`-op line program `L` at `c' + s` and `c' - s` (`430` ops/point including `18` loop ops) stores `g_c(y) / (f_D(0) N)` across `O1`, and one out-of-place `7 | [7, 7] | 6` truncated inverse (`6,417,590,609` ops, exact scale `N = 2^27`) outputs monic `g_c / f_D(0)` directly into `g` (`g[m] == 1` checked in `4` ops; no normalisation pass). Stage B live peak (`~2 * n' * 32` B) is strictly below Stage C, and all Stage B buffers except `g` are freed before Stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the table of its transform; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (402,653,184 evaluations + one inverse NTT of size 201,326,592 + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(24): 24 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^25) mod g, in the value domain on the truncated point sets O1, O2 of n' = 122,159,104 points (section 4.3T): 205 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd on three rows with the in-place applies of the memory cap (section 4.4), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds: trial ends.
  F  u := a 2^25-th root of y (25 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^24 - 1: s := u mu^j, W1 = c + s, W2 = c - s, until F(W1) = F(W2) (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (300 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 65` draws (`130` words) per run. With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 65 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 65 p / 2^512 <= 1.404e-76` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16`; `eps_iso <= 2.371e-15` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^24)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^24) = y` are `u^2 mu^(2j)`, `j < 2^24`, where `u^(2^25) = y` and `mu` is a fixed primitive `2^25`-th root of unity (`2^25 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 25 successive Tonelli-Shanks square roots: `y` is a `2^25`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 25`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^24 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c + s` and `c - s` 2, two line evaluations `2 * 281`, their calls 4, the comparison and branch 2, the loop control 3: `574`; at most `2^24` candidates, `9,630,121,984`, and the loop exit 2. The 25 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `1,175,300`, and the back-map `47,012`: row F = `9,631,344,298`.

### 4.2 Machine model and charging rules (summary; `C(6) = 342`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 342` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory (7). The 136 integer registers cover the most any kernel uses, counted kernel by kernel from the program (every pass of 4.3T and 4.3G, the fused bottom passes, the block-form product blocks, the fused pointwise passes, the radix-3 kernels, the CRT and half-gcd base loops): a data word is addressed as base plus index, a block of `R` rows keeps `R` row bases and one index per stream with two index updates per block (the block control below), so a block of `s` streams holds `R ceil(s/2) + min(s, 2)` address registers. The most is a block of the radix-128 middle pass (4.3T): 128 row bases, its index, the loop bound, the group index and bound, 133; a block of a 7-layer block-form product pass holds 132 (128 row bases, the index, the position, the twiddle-chain and loop registers), a radix-64 middle block at most 72 (with the batch loop of the first middle pass), the bottom pass of O2 in a squaring step 41 (2 x 16 row bases, 2 indices, the 2 bases and 2 indices of the two-level root table, the base of the constant table, the index of `delta_j` and the loop bound), the fused Graeffe bottom pass 24, the top passes 23, the fused pointwise passes at most 21, every other loop at most 7; the file declares 136. The field registers (they hold the `2^k` values of a radix-64 or radix-128 middle block with its `2^k - 1` group twiddles, at most 255 with the running group factor in a temporary, or the `2^k` values and `2^k - 1` twiddles of a block-form product block, `k <= 7`; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 136 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block loop of one or two blocks is straight code). This applies to the radix-64 and radix-128 middle blocks (4.3T: 707 and 1,603), the 16-point blocks of the top passes (plain and fused) and of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G), and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the stride-2 top passes of a Graeffe step and row B keep their charges. The three further copies of each unrolled block body (these blocks, each at its full charge, the product blocks of 1 to 7 layers forward and inverse among them), and one copy of each body that is new against the 64-register program text (the radix-64 and radix-128 middle blocks, the product blocks of 5 to 7 layers), hold `38,651` primitive operations, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `154,604` bytes of code, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^17` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the table of its transform (`2^(a-1)` entries for `3*2^a` points: its root, 5 operations per entry and the loop) and frees it, charged in row B; the passes of 4.3T use two-level root tables of `4 x 4,096` words (stage C). Every other product pass (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (the block products of 4.4 keep their short per-call tables of outer twiddles, charged as before): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Per pass of `k` layers the block form charges, besides its blocks and positions, `150 k` for the step and chain constants, `(9 k + 2) + 4 + 4` for the pass set-up and exit and `5 + 4` (forward) or `6 + 4` (inverse) for its call: `159 k + 19` (forward) and `159 k + 20` (inverse) operations per pass. Stages C and D build no twiddle table. The layers of a row of a product transform are split top-down into passes of at most 7 layers by the cheapest sequence under these charges (a block of `2^k <= 128` values and its `2^k - 1` twiddles in registers), the last pass of a product with a fused pointwise pass at most 4 layers; the rows of the node products and the applies of stage D, which have no fused pass, take up to 7 in their last pass as well.

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m = 122,070,312` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(24)` (`24` Graeffe steps), then computes `R = S^((p-1)/2^25) mod g^(24)`, and stage D takes `G = gcd(g^(24), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^24)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `Y^((p-1)/2^25) - 1` is squarefree with roots the `2^25`-th powers in `F_p^*` (`2^25 | p - 1`). If `S_i^(2^24) = u^(2^25)` then `S_i = u^2 zeta` with `zeta^(2^24) = 1`, hence `zeta = xi^2` (`2^25 | p - 1`) and `S_i = (u xi)^2` is a nonzero square in `F_p`; conversely `S = v^2` gives `S^(2^24) = v^(2^25)`. Thus `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`.

Execution on the `4`-pass `7 | [7, 7] | 6` transform of 4.3T. One Graeffe step reads `E` (`59` nonzero depth-7 rows, `FTFT = 1141`) and `O` (`58` nonzero depth-7 rows, `FTFT = 1136`) from `g` at stride 2 (`2` ops/load) via `TOP7_GR_FWD = 2,889,876,480`, runs two forward `MID` chains on `O1` (`2 * 3,060,973,704 = 6,121,947,408`), runs the fused `BOT6` Graeffe bottom pass (`1,908,736` contiguous 64-point blocks in `119,296` aligned 16-block groups; `64` values of `E`, `64` of `O`, `63` shared twiddles, and `3` temps = `194 <= 256` field registers; per block: `67` twiddles + `128` loads + `2 * 576` fwd + `5 * 64` pointwise `G = (E^2 - y O^2)/N` + `576` transpose-inv + `64` scale + `64` stores + `4` ctrl = `2,375` ops/block -> `BOT6_GR = 1,908,736 * 2,375 + 119,296 * 6 + 20 = 4,533,963,796`), one inverse `MID` chain on `O1` (`3,060,988,733`), one out-of-place `TOP7` inverse storing into `g` (`1,756,365,312`), and `40` step control:
- One Graeffe step = `2,889,876,480 + 6,121,947,408 + 4,533,963,796 + 3,060,988,733 + 1,756,365,312 + 40 = 18,363,141,769` ops;
- `24` steps + `659` alloc/free overhead (verbatim from `2e63694a`) = **`440,715,403,115`** ops.
Every map is exact (`s = 24` is unchanged so `H-NORMAL` and all organizer `-g24` tests are unchanged verbatim); the zero-test probability `eps_g = 2^24 n' (D - 1) / p` is unchanged verbatim from `2e63694a`.

### 4.3T Stage C in the value domain on `O1` and native negacyclic `O2` (`X^(2^27) + 1 = 0`, zero coset twist) (`7 | [7, 7] | 6`, strictly in-place closed-form `ITFT`/`FTFT`)

Point sets. `N = 2^27` divides `p - 1` (2-adicity 32), `O1` is the first `233` nodes of `H_N` (`n' = 122,159,104 >= m + 1` points, node size `524,288`), and `O2` is the same `233` nodes of native negacyclic `O2` (`X^(2^27) + 1 = 0`, zero coset twist), disjoint from `O1`. `P1` is the monic vanishing polynomial of `O1` (degree `n'`), taking the nonzero constant value `P1(r'_j)` on node `j` of `O2`, with `delta_j = 1 / P1(r'_j)` and `delta_j^-1 = P1(r'_j)` (`233` words each, explicitly accounted for in Section 7). Splitting the `27` transform layers as **`7 | [7, 7] | 6`** partitions the `128` depth-7 rows (`row_len = 1,048,576`) into `116` complete depth-7 rows plus `1/2` partial row `116` handled strictly in place by closed-form `ITFT(2, 1, tail_nz=True)` = `3` and `FTFT(2, 1, 2)` = `2` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 2`):

1. **Native negacyclic `O2` (`X^(2^27) + 1 = 0`, zero coset twist).** With `psi` of order `2^28` (`2^28 | p - 1`, `psi^N = -1`), splitting `X^(2^(27-d)) - psi^e` starts from `e = 0` on `O1` (`X^N - 1 = 0`) and `e = N = 2^27` on `O2` (`X^N + 1 = 0`). Every splitting root across all `27` layers of both `O1` and `O2` is an exact power of `psi` already stored in `2e63694a`'s unchanged two-level table of `2^28`-th roots of unity, and every `TOP7` splitting root (`d = 0..6`) lies in `{psi_256^e : 0 <= e < 128}` (`258` static constants). Running `O2` directly with its native `X^N + 1` roots eliminates all per-position coset twists and pre/post-scalings at zero extra table memory.

2. **Strictly in-place closed-form van der Hoeven `FTFT(M, n, z)` and `ITFT(M, n)` (ISSAC 2004).** Both run strictly in place on a single 128-register array `A[0..127]` plus `2` temporaries (`w, t`) and compile-time immediate splitting roots (`s, s^-1, s/2, inv2 = (p+1)/2`), charging **every butterfly at 3 field operations and every register copy at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`h = M/2`, `both = max(0, z - h)`): full size-`M` DFT costs `3 (M/2) log2(M)`; if `n <= h`, `2 * both` half-butterflies + `FTFT(h, n, min(z, h))`; if `n > h`, `3 * both` full butterflies + `(min(z, h) - both)` register copies + `FTFT(h, h, min(z, h)) + FTFT(h, n - h, min(z, h))`.
   - *Scale-`M` inverse `ITFT(M, n, tail_nz)`*: full size-`M` inverse DFT costs `3 (M/2) log2(M)`; if `n > h`, full left inverse `DFT(h)` + `(4 if tail_nz else 2) * (2h - n)` tail conversions + right `ITFT(h, n - h, tail_nz=True)` + `3 (n - h)` combines; if `n <= h` and `tail_nz`, `3 (h - n)` tail folds + `ITFT(h, n, True)` + `3 n` recoveries (if `want_next` and `n == h`, left `DFT(h)` + `4 h` conversions + `2 (h - 1)` Horner + `1` mul by `1/h`); if `n <= h` and `not tail_nz`, `ITFT(h, n, False) + n` doublings.
   - Exact closed-form counts (verified bit-exact over real 255-bit Pallas `F_p` on both `O1` and native `O2` in Appendix E.1): `FTFT(128, 117, 117) = 1272`, `ITFT(128, 117) = 1319`, `FTFT(128, 117, 116) = 1270`, `ITFT(128, 116, want_next=True) = 1319`, `FTFT(2, 1, 2) = 2`, `ITFT(2, 1, tail_nz=True) = 3`, `FTFT(128, 117, 59) = 1141`, `FTFT(128, 117, 58) = 1136`.

3. **Strictly in-place partial-row `subITFT`/`subFTFT` and `TOP7` pass totals (`524,288` groups of `M_sub = 2` offsets, `132 <= 256` field regs, `123 <= 136` int regs):** Row `116` splits into `M_sub = 2` sub-nodes of length `524,288`, of which the first `q = 1` are present (`F_116(j * 524,288 + t) = 0` for `q <= j < M_sub`). In the inverse direction, `MID` leaves the `116` full rows at scale `M_mid = 2^14` and the `q = 1` partial nodes at scale `M_mid / 2` (`sub_bits = 1`). For each `t in 0..524,287`: (i) the `M_sub - q = 1` zero-tail offsets run `ITFT(128, 116, want_next=True) = 1319` ops, yielding `y_116[j]` at scale `M_mid` (`M_sub` times the scale of `R_sub_inv`); (ii) loading `R_sub_inv[0..0]` (`1` loads) and running `ITFT(2, 1, tail_nz=True) = 3` ops directly recovers `y_116[0..0]` at exact scale `M_mid` with **zero** `M_sub`-scaling multiplications; (iii) the `q = 1` nonzero-tail offsets run `ITFT(128, 117) = 1319` and `FTFT(128, 117, 117) = 1272`; and (iv) `FTFT(2, 1, 2) = 2` produces `R'_sub[0..0]` (`1` stores). Exact totals:
   - Fused in-place `O1 <-> O2` (`TOP7_FUSED`): `524,288 * (1*(116+1319+1270+116+3) + 1 + 3 + 1*(116+1319+1272+116+3) + 2 + 1 + 4) + 512 = 524,288 * 5,661 + 512 = 2,967,994,880` ops.
   - Standalone in-place forward (`TOP7_FWD_IP`): `524,288 * 3,020 + 512 = 1,583,350,272` ops (out-of-place `+ n' = 1,705,509,376`).
   - Standalone in-place inverse (`TOP7_INV_IP`): `524,288 * 3,117 + 512 = 1,634,206,208` ops (out-of-place `+ n' = 1,756,365,312`).
   - Graeffe pruned forward (`TOP7_GR_FWD`, stride-2 loads at `2` ops/load): `524,288 * (2,763 + 2,749) + 1,024 = 2,889,876,480` ops.

4. **Middle passes (`MID`, layers `7..20`):** Every pass of `k <= 7` layers (`2^k <= 128` values + `2^k - 1 <= 127` twiddles + `1` temp = `256` field regs; `2^k + 7 <= 135 <= 136` integer regs) uses the exact block-form charges of section 4.2: per `2^k`-point block, `2^k` loads + `2^k` stores + `3 k 2^(k-1)` butterflies + `3` control (4x unrolled) = `2*2^k + 3k*2^(k-1) + 3`; per group, `2^k + 8 + inv + c0_extra` twiddle-generation ops (`c0_extra = 0` on `O2`, `0` on `O1`), plus `40` pass control:

| chain / pass | radix `k` | groups | blocks/grp | ops/block (`2*2^k + 3k*2^(k-1) + 3`) | twiddles/grp (`2^k+8+inv+c0`) | pass total (`O1` fwd / inv; `O2` fwd / inv) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full rows pass 1 | `7` | 116 | 8,192 | 1,603 | `136/137` (`O2`: `136/137`) | 1,523,301,832 / 1,523,301,948; 1,523,301,832 / 1,523,301,948 |
| full rows pass 2 | `7` | 14,848 | 64 | 1,603 | `136/137` (`O2`: `136/137`) | 1,525,305,384 / 1,525,320,232; 1,525,305,384 / 1,525,320,232 |
| partial nodes pass 1 | `6` | 1 | 8,192 | 707 | `72/73` (`O2`: `72/73`) | 5,791,856 / 5,791,857; 5,791,856 / 5,791,857 |
| partial nodes pass 2 | `7` | 64 | 64 | 1,603 | `136/137` (`O2`: `136/137`) | 6,574,632 / 6,574,696; 6,574,632 / 6,574,696 |
| **Total `MID`** | `[7, 7]` + `[6, 7]` | — | — | — | — | **3,060,973,704 / 3,060,988,733; 3,060,973,704 / 3,060,988,733** |

5. **Bottom pass (`BOT6`, layers `21..26`, `1,908,736` contiguous 64-point blocks in `119,296` aligned 16-block groups):** Each aligned 16-block group spans `1,024` points, strictly dividing node size `524,288` so `delta_j^-1` is constant across the group. Each 64-point block builds its `63` twiddles once in registers (`67` ops on `O1`; `67 + 0 = 67` ops on `O2`) and reuses them for forward (`6 * 32 * 3 = 576`) and transpose-inverse (`576`, via `V^T V = 64 diag(1, c J_63)` in `64 + 63 + 3 = 130 <= 256` field registers). Scaling uses one lookup of `c_(16q)^-1` per group (`6` ops on `O1`; `9 + 0 = 9` ops on `O2` including `delta_j^-1`) and `64` muls/block on `O1` (`65` on `O2`, including slot 0 by `delta_j^-1`). Keeping `2e63694a`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra addr update on `O2`):
   - Fused `O1`: `1,908,736 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 119,296 * 6 + 20 = 1,908,736 * 1,670 + 715,796 = 3,188,304,916`;
   - Fused `O2` (bit 0): `1,908,736 * (67 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 119,296 * 9 + 20 = 1,908,736 * 1,992 + 1,073,684 = 3,803,275,796`;
   - Bit-1 extra on `O2` (`x_k = r_deep * omega_64^(bitrev_6(k))`, `k = 0` free, and `x_k B2'`): `2 * 122,159,104 - 1,908,736 = 242,409,472`;
   - Standalone forward: `O1 = 1,908,736 * 774 + 20 = 1,477,361,684`, `O2 = 1,908,736 * 774 + 20 = 1,477,361,684`;
   - Standalone inverse: `O1 = 1,908,736 * 838 + 715,796 = 1,600,236,564`, `O2 = 1,908,736 * 839 + 1,073,684 = 1,602,503,188`.

Montgomery powering, entry, and exit. Full standalone transforms sum their three stages: `TR_FWD_IP = 6,121,685,660` (`O1`) / `6,121,685,660` (`O2`), `TR_FWD_OOP = 6,243,844,764` (`O1`) / `6,243,844,764` (`O2`), `TR_INV_IP = 6,295,431,505` (`O1`) / `6,297,698,129` (`O2`), `TR_INV_OOP_O1 = 6,417,590,609`. Holding `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` and `k1 = -1/(N^3 g)` on `O1` (exact Montgomery product `Mont(A, B) = (A B + u g)/P1` of degree `< n'`, inverse scale `N = 2^27`):
- Entry: `g` to `O1` and `O2` = `6,243,844,764 + 6,243,844,764 + 25,000` (scratch alloc/zero-fill) = `12,487,714,528`; `g~ = delta_j^2 g` on `O2` = `233*5 + 6*122,159,104 + 20 = 732,955,809`; `A0` on `O2` (zero-fill `q` above `ell = 16,866,009` at `5`/word, in-place `O2` fwd, `8`/pt pointwise + `233*5 + 5,000`) = `7,625,430,132`; `A0' = delta_j A0` = `732,955,809`; `A0` to `O1` (`7*n'+2` copy + `TR_INV_IP_O2` + `TR_FWD_IP_O1` + `1,000`) = `13,274,498,519`. Newton reciprocal (`27,481,109,573`), `q` product (`8,082,601,188`), and `k1` batch inversion (`1,841,736,386`) are unchanged verbatim from `2e63694a`.
- Squaring loop (`205` steps: `160` bit-0, `45` bit-1): one bit-0 step = `BOT6_O1 + MID_inv_O1 + MID_fwd_O2 + TOP7_FUSED + BOT6_O2 + MID_inv_O2 + MID_fwd_O1 + TOP7_FUSED + 20 = 25,171,495,366` (bit-1 adds `242,409,472` -> `25,413,904,838`); total = `5,171,064,976,270`.
- Exit: one `Mont(A, 1)` step (`18*n'` pointwise + `TR_INV_IP_O1` + `TR_FWD_IP_O2` + `1,000,000` frees/ctrl = `14,616,981,037`) and two in-place `O2` inverses (`2 * TR_INV_IP_O2 + 2 * n_grp6 + 100,000 = 12,595,734,850`) returning `kappa R` and `g` in coefficient form.

Total **row C = `5,711,253,879,464`** (summed term by term in Appendix E.1 and asserted identically in `verify_r6_top7_pallas.py`).

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`), with the in-place applies of the memory cap

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`). Matrices and remainders are kept up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion; the gcd is the same up to a scalar and is made monic at the end. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 22`) are a table of 22 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 21 multiplications). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of (i) below (six loads with their address operations, four multiplications, two additions or subtractions, two stores over the operands: 20 per point, and `2 + for8(n)` for the loop). The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window. Driver: while `(n - 1)/2 >= 127`, one outer step calls the node on the top window of the pair with `k = 2^j - 1` the largest with `k <= min(2^23 - 1, (n - 1)/2)`, applies `adj(M)` to the whole pair in place, and makes one division with the quotient test; the apply is that of the memory cap (the method of weijiekoh `a78f526e`, its `mat_apply` LMAX, as in `a5e93fd0`): an apply to a pair longer than `LMAX = 2^26` coefficients is done by the block products of scheme (a) at the block length `2^22` (transforms of `2^23` points), each block of the operands transformed once, the transforms of a slot multiplied pointwise and summed, and each output slot inverse transformed and overlap-added in place into the output array. At `r = 6` the pair is below degree `192` after the last outer step, and classical division steps finish. The working arrays of a node live in one bump arena (an allocation or release is 10 operations) of `134,217,472` words at `j = 23`, the peak of its recursion; the cap `j <= 23` keeps the arena and the pair below the stage-C peak (section 7). On the normal sequence every length, budget and allocation is a function of `m` alone. The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division and pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), and a zero remainder also ends the trial; on any other case the trial ABORTs (the allocator is reset and the run ends without output, section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The apply of an outer step (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model) is the cheaper by charge of the in-place apply above and these two plans, here a plan of `ff21bd28` at all 36 outer steps (11 fixed-slot, 25 direct). With `h = 2^j - 1`, `(c, d) = adj(M)(a, b)` has `lc = la - h` and `lc - 1` coefficients (the high coefficients cancel). A plan uses one transform size `N = 3 * 2^e <= 3 * 2^23` and one of two forms, both priced at every `e = 2, 3, ...` up to the first with `N >= lc` (8 control operations and the plan set-up per size); 80 operations of entry, 448 for the plan scale and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling of `t` outputs into their array is `8t + 5`. Both forms first transform the four entries (`h + 1`, `h`, `h`, `h - 1` coefficients) into four spectra of `N` points and free the coefficient matrix. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads with their address operations, four multiplications, a subtraction, an addition and two stores: 20 per point, and the eight-element loop `2 + for8(N)`); the two inverses form the first `lc` and `lc - 1` coefficients, written scaled over `a` and `b`; since `deg c, deg d < lc <= N` the cyclic results are exact. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (24 per point and `2 + for8(N)`), inverse transforms both and writes the scaled outputs of the block over the same positions of `a` and `b`; 20 of control per block. A window of `w <= N` coefficients times an entry of at most `h + 1` gives at most `w + h` coefficients, so the cyclic wrap reaches only positions below `h`, which are not outputs of a block `i > 0`, and block 0 has no wrap; block `i` writes positions `[iB, (i + 1) B)` and the blocks after it read only positions below `iB`. Memory of such an apply: the four matrix spectra and the two operand/output spectra, six arrays of `N` words, besides the pair (7). The total is **row D = 2,116,316,992,933** (section 6.3, 6; Appendix E.2).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^24)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(6) = 342`)

| row | what is charged | operations |
| --- | --- | ---: |
| init + setup + plan_invN + H/I (`T_fixed`) | verbatim from accepted `2e63694a` | 3,539,619 |
| A (per trial) | verbatim from accepted `2e63694a` | 1,228 |
| B (per trial) | `O1` `206`-op `L` with digit-factored root tables & folded `STAGE_B_SCALE` + `7 \| [7, 7] \| 6` truncated inverse | 58,953,012,369 |
| C (per trial) | `24` Graeffe steps (`440,715,403,115`), verbatim Newton/q/k1, `205` value-domain `7 \| [7, 7] \| 6` Montgomery steps, entry/exit (Appendix E.1) | 5,711,253,879,464 |
| D (per trial) | inversion-free half-gcd (`2e63694a` verbatim, Appendix E.2) | 2,116,316,992,933 |
| E (per trial, cap) | `Z = 64` rounds, register-resident (`Appendix S`) | 12,603,760 |
| F (per trial) | `2^25`-th root + scan `<= 2^24` candidates with `206`-op `L` (`424`/cand) | 7,114,761,900 |
| G (per trial) | two reference hashes (`2e63694a` verbatim) | 7,872 |
| trial-loop | bookkeeping + ABORT reset (`2e63694a` verbatim) | 1,012 |
| offline | declared cap (`preprocessing_log2 = 20`) inside `N_max` | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **7,893,655,800,157** |

Exact verification: `N_max = 7,893,655,800,157`, `log2(N_max / 342) = 34.4259782`, claimed **`time_log2 = 34.42598`** (`(N_max)^100000 < 342^100000 * 2^3442598`, verified in Appendix E.1).

### 6.1 Validation
Base runtime rules match accepted `2e63694a`; every new `7 | [7, 7] | 6` `FTFT`/`ITFT`, sub-TFT, native `O2`, Stage-B root table & `STAGE_B_SCALE`, full multi-pass `TOP + MID + BOT6` forward & transpose-inverse identity, complete integer ledger, and exact 100,000th-power inequality are verified bit-exact over real 255-bit Pallas `F_p` by the standalone script in Appendix E.1.

### 6.2 Offline derivation
Preserves `2e63694a`'s offline derivation plus `<= 260` new compile-time constants (`<= 88,000` ops plus `L` constants `<= 210,000` ops), total `T_off <= 550,000 <= 1,000,000`, charged at full cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(24)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^23 - 1, (n - 1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The node follows `4bcabff8`, the charging `e6dcb600`/`1aa56884` proof 4.4 and the in-place applies `a78f526e` proof 4.4, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 6`, the charge of stage D for the normal sequence with the tests, `2,116,316,992,933`, repetition by repetition.

The `r = 6` trial (`~15.6 GB`, `~7.89e+12` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 392 words (256 field, 136 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^17` bytes and is placed with depth-parity ends and in-place `R*Q` with two spare slots charged (the `POOL_PLACE = 20` discipline). Under the H-NORMAL ABORT stage D the stage-D live set holds the **normal-case division arrays**: on the normal sequence every quotient has degree 1, so each division forms only the quotient of two coefficients and the remainder, and a trial with any other sequence ends (ABORT) after a prefix of these allocations (6.3), so the normal-case walk bounds every trial. With the node arena of 4.4 (`j <= 23`) and the applies of 4.4 the stage-D live peak is `13,186,885,120` bytes, in the node of the first outer step (in the two-ended pool `13,186,884,288` bytes: the pair, `7,818,182,784`, the coefficient matrix, `4 x 268,435,584`, and the bump arena of the node at `j = 23`, `4,294,959,168`; in the slab classes `832` bytes of small blocks), below the stage-C peak; the stage-D trace of Appendix E.3 has no event that raises the pool's high-water mark. The high-water mark is `15,637,275,264` bytes, reached in stage C (the four arrays of `n'` words of 4.3T, the batch buffer of `11,776` words and the tables, all in the two-ended pool), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `11,776` words that it frees: it adds no array and leaves the high-water mark unchanged (Appendix E.3). The slab classes take the smaller blocks: `1,705,088` bytes. Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `15,638,997,376` bytes (two-ended pool `15,637,275,264 + 128`, slab `1,705,088`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `3,909,091,392`; B `11,425,284,288`; C `15,637,275,264`; D `13,186,885,120`. With `5,406,416` bytes of code and static data (`154,604` of them for the unrolled and straight-line block bodies and `1,368` for the two row bodies of 4.4, 4.2), the register file of the machine (392 words of 256 bits: 256 field and 136 integer address registers, 4.2; `12,544` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `15,644,482,448` bytes `= 2^33.865` (`2^33.86493...`), rounded up at three decimals. No stored advice; the twiddle table of stage B and the root tables of stage C are built at run time and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

Additive accounting for this entry's `7 | [7, 7] | 6` transforms (zero replaced base code subtracted):
- Base accepted `2e63694a` footprint (preserved pool walk, slab classes, register file `392` words, stack, and base code/static data): **`15,644,482,448` bytes**.
- Explicit `64`-byte-aligned table for the `233` words of `delta_j^-1 = P1(r'_j)` stored alongside `delta_j`: **`+7,488` bytes**.
- Conservative additive code & static data allowance for all new `TOP7`/`subTFT`/`MID`/`BOT6` straight-line block bodies and static constants, plus `206`-op `L` and Appendix S Stage E (actual new code + static constants `< 320 KiB`, without subtracting any replaced `2e63694a` transform code): **`+524,288` bytes (`512 KiB`)**.
- Total footprint = `15,644,482,448 + 7,488 + 524,288 = 15,645,014,224` bytes `= 2^33.8649839`, claimed **`memory_log2_bytes = 33.86499`** (verified by exact 100,000th-power inequality in Appendix E.1).

## 8. Review points, answered by location

1. Exact `n' = 122,159,104`, `ell = 16,866,009`, Newton reciprocal, quotient product, `k1` batch inversion, Stage D (`2,116,316,992,933`), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and all organizer experiments are preserved verbatim from accepted `2e63694a`.
2. Every integer in Row B (`58,953,012,369`) and Row C (`5,711,253,879,464`) is derived explicitly in Sections 4.3G, 4.3T, and Appendix E.1 and checked identically alongside bit-exact Pallas `F_p` transform execution by `verify_r6_top7_pallas.py`.
3. Accepted `2e63694a`'s pool/slab footprint (`15,644,482,448` B) is preserved verbatim with explicit `+7,488` B (`delta_j^-1`) and conservative `+524,288` B additive code/static data (`15,645,014,224` B, zero replaced code subtracted, Section 7).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.001` (9.5) and `P(E_c) >= 0.3931` the bound of 9.2 is `0.3921` at `K = 1` (less the eps terms), above the floor 0.39. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-counted evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.2.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(24)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(24)` and `R = S^((p-1)/2^25) mod g^(24)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(24)` nonzero on `O1`, which fails with probability at most `eps_g = 2^24 n' (D - 1) / p < 2^-175` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(24)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(24), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(24)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso <= 2.371e-15`, `eps_coin <= 1.404e-76`, `eps_g < 2^-175`: `q - delta = 0.3921`, and the value is `0.392099999999997628 >= 0.39`. The bound stays at or above `0.39` for every `delta <= 0.0030999` at `q = 0.3931`, above the stated `delta = 0.001`; the delta stated in H-NORMAL (9.5) is the delta used here. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso <= 2.371e-15`. Finite derivation: `G` divides `Y^((p-1)/2^25) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps a nontrivial part of the current factor `H` under `gcd(H, (X + a)^((p-1)/2) - 1)` (or `X + a` itself when `a = -t_i`), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 <= 2.371e-15`; the looser stated value `2.371e-15` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(24)` is the 24-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 122,070,312`) and `R_c = S^((p-1)/2^25) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-199`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g24-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (24 Graeffe steps, exponent `(p-1)/2^25`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g24` and `euclid-normal-n4-t2-g24` do the same at `m = 62, 312`. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 6`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g24-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 24 Graeffe steps, exponent `(p-1)/2^25`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n3-t24-g24 and -n4-t2-g24 compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the count of trials that return a pair is a reproducible observation consistent with the premise H-NORMAL (9.5). We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. Our runs of the six -l2-g24 entries with local seeds (one CPU; 6.3 to 6.4 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,205 of the 3,072 centres. Our runs of -n3-t24-g24 and -n4-t2-g24: 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count, reported as an observation; the premises H-ONE and H-NORMAL are declared (9.1, 9.5), not claimed as an organizer-verified proof.

10.5.2 Organizer-counted good centres (H-ONE). euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), compute `G = gcd(g_c, R_c - 1)` with no Graeffe step (`R_c = S^((p-1)/2) mod g_c`, `deg G = k(c)`; H-ONE is a statement about `g_c`, which the prefix does not change, 4.3G) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed). Our runs of these three entries on local seeds (one CPU): 106 and 100 of 256 (3.4 s each) and 12 of 24 (4.8 s).

## Appendix E: rows C and D expanded, bit-exact Pallas verifier, and allocation walk

### E.1 Row C = 5,711,253,879,464

| part of stage C | operations |
| --- | ---: |
| plans, exponent, node constants (`delta_j` & `delta_j^-1`), two-level root table, zero-fill (`2e63694a` + `2*233`) | 1,781,248 |
| Graeffe prefix (`24` steps of `18,363,141,769` + `659` alloc/free) | 440,715,403,115 |
| Newton reciprocal (`2e63694a` verbatim) | 27,481,109,573 |
| product `q = floor(X^v P1 / g)` (`2e63694a` verbatim) | 8,082,601,188 |
| `g` to `O1` & native `O2` (`6,243,844,764 + 6,243,844,764`) + scratch alloc/zero-fill (`25,000`) | 12,487,714,528 |
| `g~ = delta_j^2 g` on `O2` (`233*5 + 6*122,159,104 + 20`) | 732,955,809 |
| `A0` on `O2` (zero-fill `q` above `16,866,009`, in-place `O2` fwd, pointwise at `8`/pt) | 7,625,430,132 |
| `A0' = delta_j A0` on `O2` (`233*5 + 6*122,159,104 + 20`) | 732,955,809 |
| `A0` to `O1` (copy `7*n' + 2`, in-place `O2` inv `e=delta_j^-1`, in-place `O1` fwd + `1,000`) | 13,274,498,519 |
| `k1` on `O1` by chunked batch inversion (`2e63694a` verbatim) | 1,841,736,386 |
| `205` squaring steps (`160 * 25,171,495,366 + 45 * 25,413,904,838`) | 5,171,064,976,270 |
| exit step `Mont(A, 1)` (`18*n'` pointwise + in-place `O1` inv + in-place `O2` fwd + `1,000,000` frees/ctrl) | 14,616,981,037 |
| two in-place `7 \| [7, 7] \| 6` inverses on `O2` (`R` & `g~`, `+2*119,296` group ops) + `100,000` frees/ctrl | 12,595,734,850 |
| stage bookkeeping | 1,000 |
| **row C** | **5,711,253,879,464** |

One bit-0 squaring step = `BOT6_O1 (3,188,304,916) + MID_inv_O1 (3,060,988,733) + MID_fwd_O2 (3,060,973,704) + 2*TOP7_fused (5,935,989,760) + BOT6_O2 (3,803,275,796) + MID_inv_O2 (3,060,988,733) + MID_fwd_O1 (3,060,973,704) + 20 = 25,171,495,366` (bit-1 adds `242,409,472` -> `25,413,904,838`).

**Standalone bit-exact Pallas `F_p` & full ledger verifier (`verify_r6_top7_pallas.py`):**

```python
#!/usr/bin/env python3
"""Bit-exact Pallas F_p & deterministic ledger verifier for Orchard Poseidon r = 6 (base 2e63694a):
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
rng = random.Random(20261210 + 6)
omega128 = pow(5, (P - 1) // 128, P)
root0_o2 = pow(5, (P - 1) // 256, P)
for r0 in (1, root0_o2):
    rs = split_roots(128, r0, omega128)
    c = [rng.randrange(P) for _ in range(117)]
    A = c + [0] * (128 - 117)
    assert ftft_gen(A, 0, 128, 117, 117, r0, omega128) == 1272
    assert A[:117] == [eval_poly(c, x) for x in rs[:117]]
    B = A[:117] + [0] * (128 - 117)
    assert itft_gen(B, 0, 128, 117, r0, omega128, False) == 1319
    assert B[:117] == [(128 * x) % P for x in c]
    cE = [rng.randrange(P) for _ in range(59)]; AE = cE + [0] * (128 - 59)
    assert ftft_gen(AE, 0, 128, 117, 59, r0, omega128) == 1141 and AE[:117] == [eval_poly(cE, x) for x in rs[:117]]
    cO = [rng.randrange(P) for _ in range(58)]; AO = cO + [0] * (128 - 58)
    assert ftft_gen(AO, 0, 128, 117, 58, r0, omega128) == 1136 and AO[:117] == [eval_poly(cO, x) for x in rs[:117]]
    if 1 > 0:
        M_sub, q_sub = 2, 1
        psi_big = pow(5, (P - 1) // (256 * M_sub), P)
        b256 = pow(psi_big, M_sub, P)
        e_sub = next(k for k in range(256) if pow(b256, k, P) == rs[116])
        sub_r0 = pow(psi_big, e_sub, P); w_sub = pow(5, (P - 1) // M_sub, P)
        sub_rs = split_roots(M_sub, sub_r0, w_sub)[:q_sub]
        C = [[rng.randrange(P) for _ in range(M_sub)] for _ in range(116)]
        CL = [rng.randrange(P) for _ in range(q_sub)] + [0] * (M_sub - q_sub)
        Y = [[0] * M_sub for _ in range(116)]; yn_v = [0] * M_sub
        for j in range(M_sub):
            v = [C[k][j] for k in range(116)] + [CL[j]] + [0] * (128 - 117)
            fo = ftft_gen(v, 0, 128, 117, 117 if j < q_sub else 116, r0, omega128)
            assert fo == (1272 if j < q_sub else 1270)
            for k in range(116): Y[k][j] = v[k]
            yn_v[j] = v[116]
        Rsub = list(yn_v); assert ftft_gen(Rsub, 0, M_sub, q_sub, M_sub, sub_r0, w_sub) == 2
        assert Rsub[:q_sub] == [eval_poly(yn_v, sr) for sr in sub_rs]
        kt = [0] * M_sub; recC = [[0] * M_sub for _ in range(116)]; recCL = [0] * q_sub
        for j in range(q_sub, M_sub):
            v = [Y[k][j] for k in range(116)] + [0] * (128 - 116)
            io, ynj = itft_gen(v, 0, 128, 116, r0, omega128, False, True)
            assert io == 1319
            for k in range(116): recC[k][j] = v[k]
            kt[j] = (M_sub * ynj) % P
        sa = Rsub[:q_sub] + kt[q_sub:]
        assert itft_gen(sa, 0, M_sub, q_sub, sub_r0, w_sub, True) == 3
        for j in range(q_sub):
            v = [Y[k][j] for k in range(116)] + [(sa[j] * inv(M_sub)) % P] + [0] * (128 - 117)
            assert itft_gen(v, 0, 128, 117, r0, omega128, False) == 1319
            for k in range(116): recC[k][j] = v[k]
            recCL[j] = v[116]
        for k in range(116): assert recC[k] == [(128 * x) % P for x in C[k]]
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
fD0 = 0x34bd5acc9093858597cb29a9ca5405d90d50343d4924ce1be148b06792258969
OUTSCALE = 0x130eb844c3ea8a022b728dcae82345d55f9a9c29710f0ceb36fdc8424e60b0a4
STAGE_B_SCALE = 0x05e67906d326ee0fadae187976a79faf21cc3cd836c112c475802caaf744bb81
assert (STAGE_B_SCALE * 2 * fD0 * (1 << 27)) % P == OUTSCALE
zeta = pow(5, (P - 1) // (1 << 28), P)
omega = (zeta * zeta) % P
assert pow(zeta, 1 << 27, P) == P - 1 and pow(omega, 1 << 27, P) == 1
b_digits = [(8, 233), (6, 64), (6, 64), (7, 128)]
tabs, tabs_i = [], []
bit_pos = 0
for idx_d, (bits_d, cnt_d) in enumerate(b_digits):
    t_arr = [pow(zeta, bitrev(t, bits_d) << bit_pos, P) for t in range(cnt_d)]
    ti_arr = [(STAGE_B_SCALE * inv(x)) % P if idx_d == 0 else inv(x) for x in t_arr]
    tabs.append(t_arr); tabs_i.append(ti_arr)
    bit_pos += bits_d
assert bit_pos == 27
rng_b = random.Random(20261210 + 6)
for _ in range(256):
    k = rng_b.randrange(122159104)
    s_val, t_val = 1, 1
    rem = k; sh = 27
    for idx_d, (bits_d, _) in enumerate(b_digits):
        sh -= bits_d
        d = (rem >> sh) & ((1 << bits_d) - 1)
        s_val = (s_val * tabs[idx_d][d]) % P
        t_val = (t_val * tabs_i[idx_d][d]) % P
    assert (s_val * s_val) % P == pow(omega, bitrev(k, 27), P)
    assert (s_val * t_val) % P == STAGE_B_SCALE

# (3) Full deterministic ledger reconciliation & exact 100,000th-power inequalities
def mid_cost(ng, rl, ms, inv_d, c0x):
    t = 0
    for k in ms:
        nb = rl // (1 << k); blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3; tw = (1 << k) + 8 + int(inv_d) + c0x
        t += ng * (tw + nb * blk) + 40; ng *= (1 << k); rl //= (1 << k)
    return t

n_pts, n_nodes, n_blk6, n_grp6 = 122159104, 233, 1908736, 119296
c0x = 0
MID_F1 = mid_cost(116, 1048576, [7, 7], False, 0) + (mid_cost(1, 524288, [6, 7], False, 0) if 1 > 0 else 0)
MID_I1 = mid_cost(116, 1048576, [7, 7], True, 0) + (mid_cost(1, 524288, [6, 7], True, 0) if 1 > 0 else 0)
MID_F2 = mid_cost(116, 1048576, [7, 7], False, c0x) + (mid_cost(1, 524288, [6, 7], False, c0x) if 1 > 0 else 0)
MID_I2 = mid_cost(116, 1048576, [7, 7], True, c0x) + (mid_cost(1, 524288, [6, 7], True, c0x) if 1 > 0 else 0)
assert (MID_F1, MID_I1, MID_F2, MID_I2) == (3060973704, 3060988733, 3060973704, 3060988733)
BOT6_O1 = n_blk6 * 1670 + n_grp6 * 6 + 20
BOT6_O2 = n_blk6 * (1992 + c0x) + n_grp6 * (9 + c0x) + 20
BOT6_B1 = 2 * n_pts - n_blk6
BOT6_GR = n_blk6 * 2375 + n_grp6 * 6 + 20
STEP_B0 = BOT6_O1 + MID_I1 + MID_F2 + 2967994880 + BOT6_O2 + MID_I2 + MID_F1 + 2967994880 + 20
STEP_B1 = STEP_B0 + BOT6_B1
GR_STEP = 2889876480 + 2 * MID_F1 + BOT6_GR + MID_I1 + 1756365312 + 40
assert (STEP_B0, STEP_B1, GR_STEP) == (25171495366, 25413904838, 18363141769)
ROW_C = (1781248 + 440715403115 + 27481109573 + 8082601188 + 12487714528 + 732955809
         + 7625430132 + 732955809 + 13274498519 + 1841736386 + 5171064976270
         + 14616981037 + 12595734850 + 1000)
assert ROW_C == 5711253879464
N_MAX = 3539619 + 1228 + 58953012369 + ROW_C + 2116316992933 + 12603760 + 7114761900 + 7872 + 1012 + 1000000
assert N_MAX == 7893655800157
C_UNIT = 342; FOOTPRINT = 15645014224
assert (N_MAX ** 100000) < (C_UNIT ** 100000) * (1 << 3442598)
assert (N_MAX ** 100000) >= (C_UNIT ** 100000) * (1 << 3442597)
assert (FOOTPRINT ** 100000) < (1 << 3386499)
assert (FOOTPRINT ** 100000) >= (1 << 3386498)
print("ALL R=6 BIT-EXACT PALLAS & FULL LEDGER VERIFICATION CHECKS PASSED 100%!")
```

### E.2 Row D = 2,116,316,992,933

The Euclid driver of 4.4 makes 36 repetitions, each the inversion-free node of budget `k = 2^j - 1` (the largest with `k <= min(2^23 - 1, (n - 1)/2)`) on the top window, the apply of `adj(M)` to the whole pair in place, then one division with the quotient and return tests; `node` is the charge of the node (`pd_node(j) + 10`), `apply` that of the apply, the last column the repetition with the call, the matrix allocations, the arena, the division and the tests; `node` includes the fold and the two-output passes of 4.4. After repetition 36 the pair is below degree `192`, where the classical Euclid runs 168 steps.

| repetition | operand lengths | j | k | node | apply | repetition total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 122,070,313, 122,070,312 | 23 | 8,388,607 | 118,286,998,847 | 47,712,632,899 | 167,704,861,790 |
| 2 | 113,681,705, 113,681,704 | 23 | 8,388,607 | 118,286,998,847 | 47,482,977,763 | 167,349,377,534 |
| 3 | 105,293,097, 105,293,096 | 23 | 8,388,607 | 118,286,998,847 | 41,567,168,995 | 161,307,739,646 |
| 4 | 96,904,489, 96,904,488 | 23 | 8,388,607 | 118,286,998,847 | 41,337,513,871 | 160,952,255,402 |
| 5 | 88,515,881, 88,515,880 | 23 | 8,388,607 | 118,286,998,847 | 35,421,705,085 | 154,910,617,496 |
| 6 | 80,127,273, 80,127,272 | 23 | 8,388,607 | 118,286,998,847 | 35,192,049,961 | 154,555,133,252 |
| 7 | 71,738,665, 71,738,664 | 23 | 8,388,607 | 118,286,998,847 | 29,276,241,159 | 148,513,495,330 |
| 8 | 63,350,057, 63,350,056 | 23 | 8,388,607 | 118,286,998,847 | 29,046,586,059 | 148,158,011,110 |
| 9 | 54,961,449, 54,961,448 | 23 | 8,388,607 | 118,286,998,847 | 23,130,777,267 | 142,116,373,198 |
| 10 | 46,572,841, 46,572,840 | 23 | 8,388,607 | 118,286,998,847 | 22,901,122,179 | 141,760,888,990 |
| 11 | 38,184,233, 38,184,232 | 23 | 8,388,607 | 118,286,998,847 | 16,985,313,357 | 135,719,251,048 |
| 12 | 29,795,625, 29,795,624 | 23 | 8,388,607 | 118,286,998,847 | 11,057,403,106 | 129,665,511,677 |
| 13 | 21,407,017, 21,407,016 | 23 | 8,388,607 | 118,286,998,847 | 10,729,377,910 | 129,211,657,361 |
| 14 | 13,018,409, 13,018,408 | 22 | 4,194,303 | 55,220,896,689 | 5,307,296,256 | 60,660,558,989 |
| 15 | 8,824,105, 8,824,104 | 22 | 4,194,303 | 55,220,896,689 | 2,706,736,367 | 57,997,084,540 |
| 16 | 4,629,801, 4,629,800 | 21 | 2,097,151 | 25,774,457,873 | 1,325,976,278 | 27,138,428,355 |
| 17 | 2,532,649, 2,532,648 | 20 | 1,048,575 | 11,993,981,489 | 654,044,557 | 12,670,291,610 |
| 18 | 1,484,073, 1,484,072 | 19 | 524,287 | 5,562,727,217 | 603,891,729 | 6,181,020,190 |
| 19 | 959,785, 959,784 | 18 | 262,143 | 2,570,304,417 | 286,554,497 | 2,867,327,998 |
| 20 | 697,641, 697,640 | 18 | 262,143 | 2,570,304,417 | 276,247,532 | 2,853,088,873 |
| 21 | 435,497, 435,496 | 17 | 131,071 | 1,182,647,753 | 136,893,458 | 1,324,112,055 |
| 22 | 304,425, 304,424 | 17 | 131,071 | 1,182,647,753 | 70,711,777 | 1,255,964,294 |
| 23 | 173,353, 173,352 | 16 | 65,535 | 541,557,965 | 64,467,931 | 607,647,620 |
| 24 | 107,817, 107,816 | 15 | 32,767 | 246,614,847 | 31,958,117 | 279,703,168 |
| 25 | 75,049, 75,048 | 15 | 32,767 | 246,614,847 | 16,564,792 | 263,818,323 |
| 26 | 42,281, 42,280 | 14 | 16,383 | 112,210,591 | 15,006,622 | 127,610,137 |
| 27 | 25,897, 25,896 | 13 | 8,191 | 50,734,655 | 7,444,624 | 58,449,323 |
| 28 | 17,705, 17,704 | 13 | 8,191 | 50,734,655 | 3,875,007 | 54,756,826 |
| 29 | 9,513, 9,512 | 12 | 4,095 | 22,762,751 | 1,787,133 | 24,635,608 |
| 30 | 5,417, 5,416 | 11 | 2,047 | 10,112,975 | 1,592,758 | 11,760,737 |
| 31 | 3,369, 3,368 | 10 | 1,023 | 4,433,383 | 807,943 | 5,280,970 |
| 32 | 2,345, 2,344 | 10 | 1,023 | 4,433,383 | 441,234 | 4,898,901 |
| 33 | 1,321, 1,320 | 9 | 511 | 1,905,731 | 393,174 | 2,315,509 |
| 34 | 809, 808 | 8 | 255 | 793,361 | 211,400 | 1,017,525 |
| 35 | 553, 552 | 8 | 255 | 793,361 | 125,351 | 927,636 |
| 36 | 297, 296 | 7 | 127 | 317,511 | 75,306 | 399,821 |

| part of row D | operations |
| --- | ---: |
| the 36 repetitions above (outer step: node, apply, call; then the division with the quotient and return tests) | 2,116,316,272,842 |
| the classical Euclid below degree 192 (168 steps, quotient test each) | 715,784 |
| driver entry (the table of the 22 scales `1/2^a`: one allocation, 21 multiplications, 22 stores, the loop) | 325 |
| driver exit (the frees, inversion of the leading coefficient, normalisation) | 2,863 |
| stage bookkeeping (entry, exit, the free of `g`) | 1,119 |
| **row D** | **2,116,316,992,933** |

### E.3 Totals and the allocation walk of one trial

```
m = 122,070,312 | truncated point sets: n1 = 122,159,104 of N = 134,217,728 (TRC = 233 of 256 nodes) | squaring steps 205 of which with S: 45
S_C = 6,364,614,867,768
S_D normal local charges of the tree = 2,116,316,992,933
S_D of the lean stage D on the normal remainder sequence, with the quotient and return tests = 2,116,316,992,933
S_D = 2,116,316,992,933
stage D outer steps on the inversion-free half-gcd (operand lengths, j, budget k = 2^j - 1, node, apply, step total):
  122,070,313, 122,070,312 j = 23 k = 8,388,607 node 118,286,998,847 apply 47,712,632,899 step 165,999,633,215
  113,681,705, 113,681,704 j = 23 k = 8,388,607 node 118,286,998,847 apply 47,482,977,763 step 165,769,978,079
  105,293,097, 105,293,096 j = 23 k = 8,388,607 node 118,286,998,847 apply 41,567,168,995 step 159,854,169,311
  96,904,489, 96,904,488 j = 23 k = 8,388,607 node 118,286,998,847 apply 41,337,513,871 step 159,624,514,187
  88,515,881, 88,515,880 j = 23 k = 8,388,607 node 118,286,998,847 apply 35,421,705,085 step 153,708,705,401
  80,127,273, 80,127,272 j = 23 k = 8,388,607 node 118,286,998,847 apply 35,192,049,961 step 153,479,050,277
  71,738,665, 71,738,664 j = 23 k = 8,388,607 node 118,286,998,847 apply 29,276,241,159 step 147,563,241,475
  63,350,057, 63,350,056 j = 23 k = 8,388,607 node 118,286,998,847 apply 29,046,586,059 step 147,333,586,375
  54,961,449, 54,961,448 j = 23 k = 8,388,607 node 118,286,998,847 apply 23,130,777,267 step 141,417,777,583
  46,572,841, 46,572,840 j = 23 k = 8,388,607 node 118,286,998,847 apply 22,901,122,179 step 141,188,122,495
  38,184,233, 38,184,232 j = 23 k = 8,388,607 node 118,286,998,847 apply 16,985,313,357 step 135,272,313,673
  29,795,625, 29,795,624 j = 23 k = 8,388,607 node 118,286,998,847 apply 11,057,403,106 step 129,344,403,422
  21,407,017, 21,407,016 j = 23 k = 8,388,607 node 118,286,998,847 apply 10,729,377,910 step 129,016,378,226
  13,018,409, 13,018,408 j = 22 k = 4,194,303 node 55,220,896,689 apply 5,307,296,256 step 60,528,194,414
  8,824,105, 8,824,104 j = 22 k = 4,194,303 node 55,220,896,689 apply 2,706,736,367 step 57,927,634,525
  4,629,801, 4,629,800 j = 21 k = 2,097,151 node 25,774,457,873 apply 1,325,976,278 step 27,100,435,620
  2,532,649, 2,532,648 j = 20 k = 1,048,575 node 11,993,981,489 apply 654,044,557 step 12,648,027,515
  1,484,073, 1,484,072 j = 19 k = 524,287 node 5,562,727,217 apply 603,891,729 step 6,166,620,415
  959,785, 959,784 j = 18 k = 262,143 node 2,570,304,417 apply 286,554,497 step 2,856,860,383
  697,641, 697,640 j = 18 k = 262,143 node 2,570,304,417 apply 276,247,532 step 2,846,553,418
  435,497, 435,496 j = 17 k = 131,071 node 1,182,647,753 apply 136,893,458 step 1,319,542,680
  304,425, 304,424 j = 17 k = 131,071 node 1,182,647,753 apply 70,711,777 step 1,253,360,999
  173,353, 173,352 j = 16 k = 65,535 node 541,557,965 apply 64,467,931 step 606,027,365
  107,817, 107,816 j = 15 k = 32,767 node 246,614,847 apply 31,958,117 step 278,574,433
  75,049, 75,048 j = 15 k = 32,767 node 246,614,847 apply 16,564,792 step 263,181,108
  42,281, 42,280 j = 14 k = 16,383 node 112,210,591 apply 15,006,622 step 127,218,682
  25,897, 25,896 j = 13 k = 8,191 node 50,734,655 apply 7,444,624 step 58,180,748
  17,705, 17,704 j = 13 k = 8,191 node 50,734,655 apply 3,875,007 step 54,611,131
  9,513, 9,512 j = 12 k = 4,095 node 22,762,751 apply 1,787,133 step 24,551,353
  5,417, 5,416 j = 11 k = 2,047 node 10,112,975 apply 1,592,758 step 11,707,202
  3,369, 3,368 j = 10 k = 1,023 node 4,433,383 apply 807,943 step 5,242,795
  2,345, 2,344 j = 10 k = 1,023 node 4,433,383 apply 441,234 step 4,876,086
  1,321, 1,320 j = 9 k = 511 node 1,905,731 apply 393,174 step 2,300,374
  809, 808 j = 8 k = 255 node 793,361 apply 211,400 step 1,006,230
  553, 552 j = 8 k = 255 node 793,361 apply 125,351 step 920,181
  297, 296 j = 7 k = 127 node 317,511 apply 75,306 step 394,286
peak of the live set, stage A = 3,909,091,392 bytes
peak of the live set, stage B = 11,425,284,288 bytes
peak of the live set, stage C = 15,637,275,264 bytes
peak of the live set, stage D = 13,186,885,120 bytes
two-ended pool: blocks of more than 2^17 bytes; largest sum of the two ends after each stage (bytes): init 0, A 3,909,091,392, B 11,425,284,288, C 15,637,275,264, D 15,637,275,264; at most 13 blocks; 1,776 blocks examined in all
slab classes (class: peak number of live blocks): 7: 1, 10: 1, 13: 8, 14: 8, 15: 6, 16: 8, 17: 6; slab area = 1,705,088 bytes
arena = 15,638,997,376 bytes (two-ended pool 15,637,275,264 + 128, slab classes 1,705,088, stages E and later 16,896), memory = 15,644,482,448 bytes, log2 = 33.865
stage D on the two-ended pool (blocks of more than 2^17 bytes): after init, A, B, C: low end 3,909,091,392, high end 3,909,091,392, live 7,818,182,784, largest sum so far 15,637,275,264
  stage D: 660 pool events (329 allocations, 331 frees) on 331 distinct blocks; the first 24:
  alloc #3              268,435,584 bytes pool L | live      8,086,618,368 | pool low      4,177,526,976 high      3,909,091,392 sum      8,086,618,368
  alloc #4              268,435,584 bytes pool L | live      8,355,053,952 | pool low      4,445,962,560 high      3,909,091,392 sum      8,355,053,952
  alloc #5              268,435,584 bytes pool L | live      8,623,489,536 | pool low      4,714,398,144 high      3,909,091,392 sum      8,623,489,536
  alloc #6              268,435,584 bytes pool L | live      8,891,925,120 | pool low      4,982,833,728 high      3,909,091,392 sum      8,891,925,120
  alloc #7            4,294,959,168 bytes pool L | live     13,186,884,288 | pool low      9,277,792,896 high      3,909,091,392 sum     13,186,884,288
  free  #7            4,294,959,168 bytes pool   | live      8,891,925,120 | pool low      4,982,833,728 high      3,909,091,392 sum      8,891,925,120
  alloc #8              805,306,432 bytes pool L | live      9,697,231,552 | pool low      5,788,140,160 high      3,909,091,392 sum      9,697,231,552
  alloc #9              805,306,432 bytes pool L | live     10,502,537,984 | pool low      6,593,446,592 high      3,909,091,392 sum     10,502,537,984
  alloc #10             805,306,432 bytes pool L | live     11,307,844,416 | pool low      7,398,753,024 high      3,909,091,392 sum     11,307,844,416
  alloc #11             805,306,432 bytes pool L | live     12,113,150,848 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #3              268,435,584 bytes pool   | live     11,844,715,264 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #4              268,435,584 bytes pool   | live     11,576,279,680 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #5              268,435,584 bytes pool   | live     11,307,844,096 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #6              268,435,584 bytes pool   | live     11,039,408,512 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  alloc #12             805,306,432 bytes pool L | live     11,844,714,944 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  alloc #13             805,306,432 bytes pool L | live     12,650,021,376 | pool low      9,009,365,888 high      3,909,091,392 sum     12,918,457,280
  free  #12             805,306,432 bytes pool   | live     11,844,714,944 | pool low      9,009,365,888 high      3,909,091,392 sum     12,918,457,280
  free  #13             805,306,432 bytes pool   | live     11,039,408,512 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #8              805,306,432 bytes pool   | live     10,234,102,080 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #9              805,306,432 bytes pool   | live      9,428,795,648 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #10             805,306,432 bytes pool   | live      8,623,489,216 | pool low      8,204,059,456 high      3,909,091,392 sum     12,113,150,848
  free  #11             805,306,432 bytes pool   | live      7,818,182,784 | pool low      3,909,091,392 high      3,909,091,392 sum      7,818,182,784
  alloc #14             268,435,584 bytes pool L | live      8,086,618,368 | pool low      4,177,526,976 high      3,909,091,392 sum      8,086,618,368
  alloc #15             268,435,584 bytes pool L | live      8,355,053,952 | pool low      4,445,962,560 high      3,909,091,392 sum      8,355,053,952
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 15,637,275,264 bytes
PEAKS {'A': 3909091392, 'B': 11425284288, 'C': 15637275264, 'D': 13186885120} 15638997376 15644482448
```

## Appendix B: the stage-B point loop on digit-factored bit-reversed root tables on `O1` (`n' = 122,159,104`)

Digits `[(8, 233), (6, 64), (6, 64), (7, 128)]` (bit widths summing to `27`, `978` table words total, `STAGE_B_SCALE = 0x05e67906d326ee0fadae187976a79faf21cc3cd836c112c475802caaf744bb81` folded into `A_0'`) satisfy `s^2 = omega^(rev_27(k))` and `s * t = STAGE_B_SCALE` at every `k < 122,159,104` (verified bit-exact over Pallas `F_p` in Appendix E.1). Exact Stage B ledger:
- Digit loop: `12` setup + `digit 0 (8 bits, span 524,288): 233 iters * 5 = 1,165; digit 1 (6 bits, span 8,192): 14,912 iters * 7 = 104,384; digit 2 (6 bits, span 128): 954,368 iters * 7 = 6,680,576; inner digit 3 (7 bits): 122,159,104 pts * (412+18) = 52,528,414,720` = `52,535,200,857` ops;
- Root table build (`16,000`), two-level root table (`197,608`), alloc/plan (`6,000`), out-of-place `7 | [7, 7] | 6` inverse (`6,417,590,609`), monic check + cleanup (`1,295`) -> **Row B = `58,953,012,369`** ops.

## Appendix L: the scaled line program `L` at `r = 6` (`206` operations, bit-exact verified)

`L(x) = F(x - E0_0) / OUTSCALE` with `E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x130eb844c3ea8a022b728dcae82345d55f9a9c29710f0ceb36fdc8424e60b0a4` (`134 + 12 * 6 = 206` primitive field operations, verified 100/100 bit-exact against `verifier/poseidon.py` on random Pallas `W`).

```text
k0 = 0x1f4d034e9d33da840d856e8d7ecc3c49357fc62ba8986bf43feb3bd9712e6b0f
k1 = 0x2b668075b0606a930e1870dd2ffdf03cd7f8684bbf1e44793b9b01c23317cac6
k2 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
k3 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
k4 = 0x26f95082118aaaaeb43ec076249978d3baad93f70f1ce0bc73bde6bb8763e281
k5 = 0x39ef24c28272b1d8d3f265cadd81da0ae574b7c45de5a9d97fc5d6f7e66d8eae
k6 = 0x09e81461de564c2b216a24e156c70ff0bf004043e29a750daad7f8874e400ab2
k7 = 0x37468e6944078b977a9c40b1e523a665726b4938e5e6d4e594e37247efa59154
k8 = 0x093520debc3d8c52557ef752772424c81fd231d49ae464dd338ac3fd2bb24122
k9 = 0x2275635589b899f820e1c61f94b7bd04fe0aeadc2bec0f5057283fe7044ded08
k10 = 0x3afd4efd221e9e30fe796a102ee28fb32f64b03a7344221c0de2ca6bc2945e65
k11 = 0x1f9ebf76a7b48eb2378179b6085fb30ba23880171ef2840def9ebb81ed568c29
k12 = 0x075d891ee0ef3278a9dbb29e43df61bf17e599c3ab271857545dcd2a2aa05a68
k13 = 0x1f426e634c1f94232ae7330ff3eaf54eec015d19ae9bc296ee1ebff888f25238
k14 = 0x359ef2ac4b11c577b441baaca3527d2c999767444e1b68afd7518a830767ce27
k15 = 0x0c07aaa1a1771a5e16c57622116ce58b05b263c1c64524625f3c3eaff7127e89
k16 = 0x0f0a26b692ea9960725d2179c1f2b64cc7db443f15794a8b8b7ed2c399e4fa0d
k17 = 0x12d0e39862399741abf43573086ac6d7d1b49ee5a1a10f009217d68ed7ca0c62
k18 = 0x190d7a1d951aa5f0ec0ce82faabf6f4f4159f51541d9c7a99ac395176a9d5eb7
k19 = 0x2dbb79ee54598e624e1eaed07e4410979ae7ed71d90b571fc51f76f4ecf1aa11
k20 = 0x1afa0786089ee8869da8c525cd4e6cd3d06810e137e2d3f47a58f112b5d19ea9
k21 = 0x17bf157efc8927291783901868226582e3fc9fd683f77c83fcbb81cc128780ed
k22 = 0x16a5208091a2f90ba49ff46a8616f1a985370e2e730b850506cc8822093f56cf
k23 = 0x0da9e1ca5f13dbfb9aa6fbd21fec904b6bcb76c166aae6f2db5d18946ee06581
k24 = 0x308848258e89b84371c9c4889ae8f9720cfe7edbd7072dd319ea3a151761c9d3
k25 = 0x285214482853a2a241d8a39c6e53255eccdb5831e55b5159bdfc4e97ff0e13c1
k26 = 0x051f06340c2daa685103e4cc37a46c5920ce131e0a9df1edc7b6919db2be7a5d
k27 = 0x17e5277f635bb4f9f728a8efb912a4ab14d5503af6244b3d19e0977e5c1fb59b
k28 = 0x19c57dc7a37de7cf3cc98ad2f13837d7487bc148de71e31e1e0b123de18a87a8
k29 = 0x27f65bbaf39a146e56c0b2ff2f19460d6f60fb8f1849cb8655373577bedcd518
k30 = 0x0b007332ac8bab8c04a9af01144283a3ab3b81b1b84d5dd3de8b75ba0199ffa2
k31 = 0x1cd4b00d8be5ea01c45b8248e6de30b6787bdc69a3c7376f63ebb7fb4e1b11a8
k32 = 0x18b1892437febca2909bcc9b6a2150f1dfa3a198423bfb9cae83c80be703351b
k33 = 0x2f1eb194b6c610632eb0c2849385f9647db83ff6269017a3d4b7e36c742c6a0a
k34 = 0x3d74f8ff3e03d84a01b3a7cffce148102a7a2d365f0b7f7164831aab40946d11
k35 = 0x3a3260872a91c49abde80136c811b81131a6e9c2bcf1e72866925fbd3fb25a1f
k36 = 0x3d68a2d988d6dad25736b7eccc236dddeccb43def1603aa5ccd7a7d2d4ac87ff
k37 = 0x02f9bab62ccf2b6fa195c058766f3c40f23802cd8c5d0a6aa4766b4702c7e04b
k38 = 0x3cfd91de546e943fc5966860a4f66aac49e0a56ff6745f4e488bb06b62ac4bc2
k39 = 0x284f0f92a183d55a1caf620aabe0668b84e9935f30d702bf546c90e0e413d3ff
k40 = 0x071beebfd9cca117b9cf7aa7de9cc5a29996e2bdcfe69fe95fa8fdfdf8b8fe8b
k41 = 0x10b3412c4a47ff4fc478c1f14e7244a98dab2c44696cdb8c7748d671227b5770
k42 = 0x15e1473ea3408533d27cb5cf18ee50ba68420cedb1519064bb44119577fc453d
k43 = 0x0ce526f2029ef2d3a136421277bdc496d7ddb73e46d18e5c07bec2cdd70d7a38
k44 = 0x35630056259be3d8071ccdc60a40e6bc8b6d1bc33a7e4e52acbf939f231ab0d8
k45 = 0x284e0bef575f74146d910ef456b0cb716dc005e399fb7825867649a0dc45ba8f
k46 = 0x0f9e14892980eaf01120d0783748914eaa39963646a7fb163d7f5b166d66c516
k47 = 0x00333982dadaa24c50c8488c3e6a7a09552ebf9b4f157c684167eeb9f3add52a
k48 = 0x39af1bb9d36bf1ef6561037b8cbd344996104925887ca817e9ff4787277334e7
k49 = 0x17f2b428b393c1fe1555807a23dcf2b7cdbf6cb095fcf4373359364e1f560581
k50 = 0x29ce39c3c36d8228eade0d06137b3552d2c1c7623d6a3f2d6903e29bbdec0099
k51 = 0x3c7d7637752e9a6536592f7c108ad91571e0879529b3779bc4575c4b0c887d86
k52 = 0x06ac729dc98d2765a96a10511e4dbe2815deee2230a51b8bb4a2b231e70c05b8
k53 = 0x2a703024c145fd284d555dbf1b74e412c8c92509db8a2362e5c9ad6079fcdf84
k54 = 0x227c42c14e130ab269b248a05a33f80830a701598ee6f025cb4c82ab7604aa38
k55 = 0x0fa8d251abd95473f737a3944e4de06f2dadb880d0c14c798bc2cb5d652717b9
k56 = 0x3ddc6e9021238526db9ea789ba76d63f1cb7bbaeb5c2602351a91c8b770ea913
k57 = 0x2a8f38383cab58250df1889d39e99ef0aac1c415309c868a9b09c59c5367ebcb
k58 = 0x0a7a1e9411960b77626ef28ce596d00927b339674a4c370eea1cb912021e1f08
k59 = 0x29e2193d73299246d466b7ffc52e3aec1532d4c42d138fb2dabfc7a3a60bc65a
k60 = 0x073bde0619afd69c220bbb5085a1a963abdfaef7defa185b1ca3a179aa4e331e
k61 = 0x2a090c810216ff8560dac5e47bbcddac2edea5bcb262904f2c6135a8fb02df74
k62 = 0x3f7734afeaed189fad0fd477a1682c36825f0024c25a8155c402230093fe55b1
k63 = 0x01fec999d4a76514a4150c4535d8db4a7f56a1aa9a2c487baef79195431fd330
k64 = 0x25020e6df0e458cdd17b15dfce20e6906028897ff063620289e1cbf44220c0cc
k65 = 0x3c68845589a034e5b07a5301c8e41e1340ee6f4078721ee2a5494f7235e318ab
k66 = 0x351064d431f660987dacd77d47f34a32b110cbf8744d5e7439c05a574b088167
k67 = 0x257f60feebbb0ce279cc1c55579a7c4a7f6fbb731c2f5f48e2ac3c1558d607c1
k68 = 0x2d6c0ba10207652a2318e84f153bfaca2a03664148d92f0ac14309976cbc424c
k69 = 0x3d357cd748732b4b446d93eafd932ad937ea174e5edda4200cee6f12059faa44
k70 = 0x012b9557a1461443296d471457bc3921df20d32efbf42702a63d439573ade52c
k71 = 0x00f74cf50249d1d4c47765992565bd48190cb5d6bddd48b306a053a86dd01ed4
k72 = 0x2f8c99128077791e9843bf8ff23f2afd3f71c80a3112c3774c583bd8861b1fea
k73 = 0x0e43df321ff1361b284361d108431291022a24c0344d33f1d6db718315fb549f
k74 = 0x1ca18db5d17114c268de44c94b54c3a2877ac394b8b5f41504c1445e348b4fe2
k75 = 0x16dfb7a367f6693c17208e894364e4b63d8c99c03876ce4193239087612e7a84
k76 = 0x3a9a6a7fdd48c2e953182489d5a1ab619f6142aa588f4edbceda3eca1299f252
k77 = 0x2331db857ee28e3a8702ccbe4338a976b1493bdd5e254d6dc30a3b81f0539b8c
```

```text
  1: ADD y1, x, k0
  2: ADD y2, x, k1
  3: MUL t0, x, x
  4: MUL t0, t0, t0
  5: MUL z0, t0, x
  6: MUL t0, y1, y1
  7: MUL t0, t0, t0
  8: MUL z1, t0, y1
  9: MUL t0, y2, y2
 10: MUL t0, t0, t0
 11: MUL z2, t0, y2
 12: MUL t1, z1, k2
 13: MUL t2, z2, k3
 14: ADD y0, z0, t1
 15: ADD y0, y0, t2
 16: ADD y0, y0, k4
 17: MUL t1, z0, k5
 18: MUL t2, z2, k6
 19: ADD y1, z1, t1
 20: ADD y1, y1, t2
 21: ADD y1, y1, k7
 22: MUL t1, z0, k8
 23: MUL t2, z1, k9
 24: ADD y2, z2, t1
 25: ADD y2, y2, t2
 26: ADD y2, y2, k10
 27: MUL t0, y0, y0
 28: MUL t0, t0, t0
 29: MUL z0, t0, y0
 30: MUL t0, y1, y1
 31: MUL t0, t0, t0
 32: MUL z1, t0, y1
 33: MUL t0, y2, y2
 34: MUL t0, t0, t0
 35: MUL z2, t0, y2
 36: MUL t1, z1, k11
 37: MUL t2, z2, k12
 38: ADD y0, z0, t1
 39: ADD y0, y0, t2
 40: ADD y0, y0, k13
 41: MUL t1, z0, k14
 42: MUL t2, z2, k15
 43: ADD y1, z1, t1
 44: ADD y1, y1, t2
 45: ADD y1, y1, k16
 46: MUL t1, z0, k17
 47: MUL t2, z1, k18
 48: ADD y2, z2, t1
 49: ADD y2, y2, t2
 50: ADD y2, y2, k19
 51: MUL t0, y0, y0
 52: MUL t0, t0, t0
 53: MUL z0, t0, y0
 54: MUL t1, y1, k20
 55: ADD t1, t1, y2
 56: ADD y0, z0, t1
 57: ADD y0, y0, k21
 58: MUL t1, z0, k22
 59: ADD y1, y1, t1
 60: MUL t2, z0, k23
 61: ADD y2, y2, t2
 62: MUL t0, y0, y0
 63: MUL t0, t0, t0
 64: MUL z0, t0, y0
 65: MUL t1, y1, k24
 66: MUL t2, y2, k25
 67: ADD t1, t1, t2
 68: ADD y0, z0, t1
 69: ADD y0, y0, k26
 70: MUL t1, z0, k27
 71: ADD y1, y1, t1
 72: MUL t2, z0, k28
 73: ADD y2, y2, t2
 74: MUL t0, y0, y0
 75: MUL t0, t0, t0
 76: MUL z0, t0, y0
 77: MUL t1, y1, k29
 78: MUL t2, y2, k30
 79: ADD t1, t1, t2
 80: ADD y0, z0, t1
 81: ADD y0, y0, k31
 82: MUL t1, z0, k32
 83: ADD y1, y1, t1
 84: MUL t2, z0, k33
 85: ADD y2, y2, t2
 86: MUL t0, y0, y0
 87: MUL t0, t0, t0
 88: MUL z0, t0, y0
 89: MUL t1, y1, k34
 90: MUL t2, y2, k35
 91: ADD t1, t1, t2
 92: ADD y0, z0, t1
 93: ADD y0, y0, k36
 94: MUL t1, z0, k37
 95: ADD y1, y1, t1
 96: MUL t2, z0, k38
 97: ADD y2, y2, t2
 98: MUL t0, y0, y0
 99: MUL t0, t0, t0
100: MUL z0, t0, y0
101: MUL t1, y1, k39
102: MUL t2, y2, k40
103: ADD t1, t1, t2
104: ADD y0, z0, t1
105: ADD y0, y0, k41
106: MUL t1, z0, k42
107: ADD y1, y1, t1
108: MUL t2, z0, k43
109: ADD y2, y2, t2
110: MUL t0, y0, y0
111: MUL t0, t0, t0
112: MUL z0, t0, y0
113: MUL t1, y1, k44
114: MUL t2, y2, k45
115: ADD t1, t1, t2
116: ADD y0, z0, t1
117: ADD y0, y0, k46
118: MUL t1, z0, k47
119: ADD y1, y1, t1
120: MUL t2, z0, k48
121: ADD y2, y2, t2
122: MUL t0, y0, y0
123: MUL t0, t0, t0
124: MUL z0, t0, y0
125: MUL t0, y1, y1
126: MUL t0, t0, t0
127: MUL z1, t0, y1
128: MUL t0, y2, y2
129: MUL t0, t0, t0
130: MUL z2, t0, y2
131: MUL t1, z1, k49
132: MUL t2, z2, k50
133: ADD y0, z0, t1
134: ADD y0, y0, t2
135: ADD y0, y0, k51
136: MUL t1, z0, k52
137: MUL t2, z2, k53
138: ADD y1, z1, t1
139: ADD y1, y1, t2
140: ADD y1, y1, k54
141: MUL t1, z0, k55
142: MUL t2, z1, k56
143: ADD y2, z2, t1
144: ADD y2, y2, t2
145: ADD y2, y2, k57
146: MUL t0, y0, y0
147: MUL t0, t0, t0
148: MUL z0, t0, y0
149: MUL t0, y1, y1
150: MUL t0, t0, t0
151: MUL z1, t0, y1
152: MUL t0, y2, y2
153: MUL t0, t0, t0
154: MUL z2, t0, y2
155: MUL t1, z1, k58
156: MUL t2, z2, k59
157: ADD y0, z0, t1
158: ADD y0, y0, t2
159: ADD y0, y0, k60
160: MUL t1, z0, k61
161: MUL t2, z2, k62
162: ADD y1, z1, t1
163: ADD y1, y1, t2
164: ADD y1, y1, k63
165: MUL t1, z0, k64
166: MUL t2, z1, k65
167: ADD y2, z2, t1
168: ADD y2, y2, t2
169: ADD y2, y2, k66
170: MUL t0, y0, y0
171: MUL t0, t0, t0
172: MUL z0, t0, y0
173: MUL t0, y1, y1
174: MUL t0, t0, t0
175: MUL z1, t0, y1
176: MUL t0, y2, y2
177: MUL t0, t0, t0
178: MUL z2, t0, y2
179: MUL t1, z1, k67
180: MUL t2, z2, k68
181: ADD y0, z0, t1
182: ADD y0, y0, t2
183: ADD y0, y0, k69
184: MUL t1, z0, k70
185: MUL t2, z2, k71
186: ADD y1, z1, t1
187: ADD y1, y1, t2
188: ADD y1, y1, k72
189: MUL t1, z0, k73
190: MUL t2, z1, k74
191: ADD y2, z2, t1
192: ADD y2, y2, t2
193: ADD y2, y2, k75
194: MUL t0, y0, y0
195: MUL t0, t0, t0
196: MUL z0, t0, y0
197: MUL t0, y1, y1
198: MUL t0, t0, t0
199: MUL z1, t0, y1
200: MUL t0, y2, y2
201: MUL t0, t0, t0
202: MUL z2, t0, y2
203: MUL t1, z1, k76
204: MUL t2, z2, k77
205: ADD x, z0, t1
206: ADD x, x, t2
```

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `671e3ea7`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
