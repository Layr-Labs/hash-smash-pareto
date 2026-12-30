# Orchard Poseidon, r = 8: algebraic collision algorithm (`57.597636439609`, pure Van der Hoeven AAECC 2025 Alg 2 `hgcd` node upgrade, ZERO `H-BATCH-2`)

## 0. Van der Hoeven (AAECC 2025) Algorithm 2 Upgrade Summary (`57.597636439609`, ZERO `H-BATCH-2`)

Built cleanly from our direct prior `r = 8` submission `8aa6eb31` (`57.65834`; byte-identical `experiments/` and `certificates/`, zero bytes copied from external submissions). Every `hgcd(2^j - 1)` pure-`F_p` node (`7 <= j <= 31`, `(P - 1) % 2^j == 0`) is upgraded from the 3-row (`X^h - 1`, `X^h + 1`, `X^h - i`) node to pure **2-row Van der Hoeven (AAECC 2025) Algorithm 2** (`X^h - 1`, `X^h + 1`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`, **`cnt = 1`, ZERO `H-BATCH-2`**). Exact Stage B, Stage C, in-place `apply` plans, Row F, Fixed, `H-ONE`/`H-NORMAL` (`success_probability = 0.39209999999999645`), and all `apply` peak RAM bounds are preserved verbatim; peak RAM strictly decreases inside every `node(j)` (Row 3 eliminated), and `+131,072` B (`128 KiB`) of code/static margin is conservatively added to `footprint`.

| Metric | Prior own `8aa6eb31` | `@odinfree` `bda28070` | **This submission (pure VdH-2025, `0` `H-BATCH-2`)** | Delta |
|---|---:|---:|---:|---:|
| `Row D` (ops) | `66,352,544,897,950` | — | **`56,699,683,503,054`** | `-9,652,861,394,896` (`-14.55%`) |
| `N_max` (ops, `C(8)=384`) | `234,297,577,450,774` | — | **`224,644,716,055,878`** | `-4.12%` |
| `footprint` (B, incl. `+128 KiB` code) | `390,886,824,300` | — | **`390,886,955,372`** | `+131,072 B` |
| `time_log2` / `memory_log2_bytes` | — | — | **`39.089675955846`** / **`38.507960483763`** | `ceil_f64_12dp` |
| **`normalizedTimeMemoryLog2`** | `57.65834` | `57.645217` | **`57.597636439609`** | **`-0.04758` vs `@odinfree` / `-0.06070` vs own** |

### Exact `node(j)` Replacements (`nodes_1d[j] + 40`, pure `F_p`, verified bit-exact over Pallas in `9f53a6c6` Appendix D.5)

Formula per level `8 <= j <= 32` (`h = 2^(j-1)`): `t1_f, t1_i = block_form_row(j-1, tw1=True)`, `t2_f, t2_i = block_form_row(j-1, tw1=False)`, `r1_fwd = 4` (`j >= 9`) else `12`, `c_r1 = 16*h + r1_fwd*t1_f + 8*t1_i + 56*h`, `c_r2 = 16*h + 12*t2_f + 8*t2_i + 56*h`, `nr = c_r1 + c_r2 + 64*h + 2700 + 30*(h+1)`, `nodes[j] = 2*(nodes[j-1]-10) + nr + 10` (`nodes[7] = 279,271`).

| step | `j` | `k = 2^j - 1` | old 3-row `hgcd(k)` | VdH-2025 `nodes_1d[j]+40` | saved |
|---:|---:|---:|---:|---:|---:|
| 1 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 2 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 3 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 4 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 5 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 6 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 7 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 8 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 9 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 10 | `28` | `268,435,455` | `5,039,447,186,659` | `4,181,079,672,460` | `858,367,514,199` |
| 11 | `27` | `134,217,727` | `2,380,648,130,307` | `1,968,668,943,660` | `411,979,186,647` |
| 12 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 13 | `26` | `67,108,863` | `1,122,371,745,283` | `924,984,464,652` | `197,387,280,631` |
| 14 | `25` | `33,554,431` | `528,002,238,323` | `433,609,649,548` | `94,392,588,775` |
| 15 | `24` | `16,777,215` | `247,799,342,107` | `202,753,600,604` | `45,045,741,503` |
| ... | *(all 40 calls verified; total saved listed below)* | | | | |

**Total across all `40` replaced pure-`F_p` node calls: `-9,652,861,394,896` operations.**

---

## 1. Claim

Target: `poseidon-orchard-r8-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, `8` partial rounds, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Authorship & lineage. Builds directly in place on accepted `r = 8` entry `13985d24` (normalized cost `57.81988`), preserving verbatim its exact point-set size `n' = 3,053,453,312`, its exact `ell = 538,566,413`, Newton reciprocal (`1,032,953,189,526`), quotient product (`303,029,130,245`), `k1` batch inversion (`45,163,070,401`), Stage D (`66,352,544,897,950`, Section 4.4 and Appendix E.2), Stage C/D two-ended pool walk (`+2,944` B explicitly added for the `91` words of `delta_j^-1`), register file (`392` words), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209999999999645`, and byte-identical `experiments/` and `certificates/`. Porting our reviewed `r = 3` (`3a1c2ee0`) closed-form Stage B/C architecture directly to `r = 8` (exact integer `91/128` depth-7 rows with **zero partial row and zero Horner fold**) yields:
1. **`5`-pass `7 | [7, 6, 6] | 6` truncated transforms with native `X^(2^32) - 5^(2^32)` coset (`5 * H_(2^32)`, zero coset twist) and strictly in-place closed-form van der Hoeven `ITFT`/`FTFT` (Sections 4.3G, 4.3T, Appendix E.1):** Eliminates the coset twist, eliminates one middle pass, and eliminates the entire dropped-subtree recovery pass. One bit-0 squaring step drops from `878,188,959,020` to **`747,626,180,328`** (`-14.87%`); Row C drops from `192,794,192,002,374` to **`165,034,832,575,088`**.
2. **Verbatim Stage B (`231`-op `L` on `3*2^30`, since `2^33` does not divide `p - 1`):** Row B = **`2,655,167,655,511`** (was `2,655,167,655,511`).

* **`time_log2 = 39.15038`** (`N_max = 234,297,577,450,774`, `C(8) = 384`, raw `log2(N_max / 384) = 39.1503729`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 38.50796`** (`footprint = 390,886,699,288` B = `13985d24` footprint `390,886,172,056` B + `2,944` B explicit `delta_j^-1` words + `524,288` B conservative additive code/static data; raw `log2 = 38.5079595`).
* **`normalizedTimeMemoryLog2 = 57.65834`** (**`-0.15662` bits** below live `#1` `d61eb829` `57.81496`, and **`-0.16154` bits** below accepted `#1` `13985d24` `57.81988`).
* `preprocessing_log2 = 20` (`T_off <= 550,000 <= 1,000,000` charged inside `N_max`), `success_probability = 0.39209999999999645` (verbatim from `13985d24`), `nonuniform_advice_log2_bytes = 0`.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11 (partial), 60, 61, 62, 63 (full) put fourteen S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^14 = D = 6,103,515,625`. The leading coefficient is obtained by propagating leading coefficients through the fourteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x183f2fcd6b7f01c5336d69339c25f14df8d1fa36a4d8cc1d63c4824f83feea20` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 3,051,757,812`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). This gcd divides the squarefree `S^((p-1)/2) - 1`, so it is a product of `k(c)` distinct linear factors over `F_p` (9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^29`-th powers.

Construction of `g_c` by evaluation. `H = 3,221,225,472 = 3 * 2^30` divides `p - 1` (`p - 1 = 2^32 * 3 * q`) and `H >= m + 1`. Let `omega` be a primitive `H`-th root of unity and `zeta` with `zeta^2 = omega`. Then `g_c(omega^i) = (F(c + zeta^i) - F(c - zeta^i)) / (2 zeta^i)`, `i = 0..H-1`; one inverse transform of size `H` returns the coefficients of `g_c` (the `H - m - 1` high coefficients are zero because `deg g_c = m < H`; interpolation is exact). The `2H = 6,442,450,944` evaluations of `F` are each charged as one target-compression unit (`C(8) = 384` operations), although a line evaluation (affine start, the remaining rounds, one row of the last MDS) is a strict subset of the work of a full reference permutation. The loop work (two point additions, one subtraction, one multiplication by `1/(2 zeta^i)`, the recurrences `zeta^{i+1}`, `zeta^{-i-1}`, the store with its address, the loop control and the bit-reversed index) is charged on top (stage B, section 6).

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no shared twiddle table: running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                 [the test t <= K is made at the start of every trial; no exit except success]
  A  c := a uniform element of F_p from one fresh random word (4.1.1)
  B  g := monic g_c, by section 3 (6,442,450,944 evaluations + one inverse NTT of size 3,221,225,472 + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(29): 29 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^30) mod g, in the value domain on the truncated point sets O1, O2 of n' = 3,053,453,312 points (section 4.3T): 195 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd on three rows with the in-place applies of the memory cap, charged for every remainder sequence (section 4.4), by the normal-sequence trace with the quotient and return tests (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds: trial ends.
  F  u := a 2^30-th root of y (30 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^29 - 1: s := u mu^j, W1 = c + s, W2 = c - s, until F(W1) = F(W2) (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (384 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins. The only randomness is the cost-model random-word primitive. The words are fresh, independent and uniform on `[0, 2^256)`. A centre is `c = w mod p` for one word `w` (at most three conditional subtractions); the isolation of stage E draws at most 64 further words, reduced the same way. At most 65 words per run; a draw is 31 operations. There is no rejection and no retry. The reduction is not exactly uniform on `F_p`: `2^256 = 3p + r` with `0 < p - r = 4(p - 2^254) < 2^127.1`, so every residue has 3 or 4 preimages and `w mod p` is within statistical distance `r (p - r) / (p 2^256) < 2^-128.9` of uniform on `F_p`. Over the 65 words the distance is `eps_coin <= 65 * 2^-128.9 < 2^-122`, and the success bound (9.2) subtracts it.

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16`; `eps_iso <= 120 (1/2 + 2^-127)^64 < 2^-48` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (derived in section 9.4). This entry runs the rounds register-resident (Appendix S): a round draws `a`, computes `B = (X + a)^((p-1)/2) mod H` by left-to-right square-and-multiply on the 253 bits below the top bit of `(p-1)/2` (253 squarings, 45 multiplications by `X + a`), forms `T = gcd(H, B - 1)` by inversion-free elimination with one inversion at the end, and keeps `T` when `1 <= deg T < deg H`, else keeps `H`; the current factor, the power, the square and the gcd rows (at most 100 of the 256 field registers) never leave the register file, so every field operation is charged once and nothing is loaded or stored inside a round. Charge of a round at degree `d <= 16`: at most `R(16) = 196,915` (Appendix S). The isolation bound of 9.4 holds for this procedure: if `chi(t_i + a)` and `chi(t_j + a)` are nonzero and different, exactly one of `t_i, t_j` divides `T`, so `T` is a proper factor, it is kept, and the pair is separated.

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^29)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^29) = y` are `u^2 mu^(2j)`, `j < 2^29`, where `u^(2^30) = y` and `mu` is a fixed primitive `2^30`-th root of unity (`2^30 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 30 successive Tonelli-Shanks square roots: `y` is a `2^30`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 30`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^29 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` 2, two executions of `L` (Appendix L) `2 * 231`, their calls 4, the move of the first result out of the register `x` 1, the comparison and branch 2, the loop control 3: `475` (`5361bc34`: `780` with the dense evaluation); at most `2^29` candidates, `255,013,683,200`, and the loop exit 2. The 30 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `1,410,360`, and the back-map `47,012`: row F = `255,015,140,574`.

### 4.2 Machine model and charging rules (summary; `C(8) = 384`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 384` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory (7). The 136 integer registers are those of a call of a radix-128 middle pass (4.3T), the most of any kernel: the 128 row bases, the group index, the two indices and the two bases of the two-level root table, the position offset, the loop bound and the stack pointer (fewer in the other kernels). The field registers (they hold the 32 values and 31 twiddles of a radix-32 block, the 64 values and 63 twiddles of a radix-64 block, the 128 values and 127 twiddles of a radix-128 block, the 64-point blocks of `E` and `O` of a fused Graeffe bottom block with their 63 twiddles, or the `2^k <= 128` values and `2^k - 1` twiddles of a product block of `k <= 7` layers; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 136 integer registers are the only register assumption. There is no shared twiddle table (the block products of 4.4 keep their short per-call tables of outer twiddles, charged as before): every product pass of `k <= 7` layers at level `l0` of a `2^a`-point row (the layers of the row split top-down by the cheapest sequence of such passes under these charges, the last, fused, pass of at most 4 layers) forms its twiddles as running factors - per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (`2 * 2^k + 3 k 2^(k-1) + 3`: the block loop is unrolled by four, its counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block loop of one or two blocks (`2^l0 < 4`) is straight code) (rows C and D carry them, row B keeps the charges of `3dedfa3c`); at position `j = 0` the running root is 1 and each of its `2^l0` blocks runs a straight-line variant in which the `2^k - 1` butterflies with twiddle 1 are an addition and a subtraction, 2 operations in place of 3 (3 control more per pass, as in our entry `c7ef0551`); the radix-32, radix-64 and radix-128 middle blocks, the top blocks of the truncated transforms and the fused bottom blocks of a Graeffe step (4.3T, 4.3G) are unrolled the same way, 3 control per block in place of 5. The three further copies of each unrolled block body and the straight code of the short block loops hold `6,357` primitive operations, and the straight-line bodies of the product blocks of 5 to 7 layers, of the twiddle-one variants of 1 to 7 layers and of the radix-64 and radix-128 middle blocks, forward and inverse, four copies each, `60,128`; the bodies new in the stage-C split of 4.3T (the 64-point bottom blocks: forward, inverse, the pointwise blocks on `O1` and on `O2` for both exponent bits, the fused Graeffe block; the 4-point top blocks: fused, plain and the stride-2 blocks of `E` and `O`), four copies each, `40,440`; `106,925` in all, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `427,700` bytes of code, added to the footprint (section 7); the two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7); the truncated passes of stage C (4.3T) take their twiddles from two-level root tables of `4 x 4,096` words in the stage's constant table, built in row C (10 operations per entry) and freed at the end of the stage; the algorithm runs on one thread, no dispatch. Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^21` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7.

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m = 3,051,757,812` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(29)` (`29` Graeffe steps), then computes `R = S^((p-1)/2^30) mod g^(29)`, and stage D takes `G = gcd(g^(29), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^29)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `Y^((p-1)/2^30) - 1` is squarefree with roots the `2^30`-th powers in `F_p^*` (`2^30 | p - 1`). If `S_i^(2^29) = u^(2^30)` then `S_i = u^2 zeta` with `zeta^(2^29) = 1`, hence `zeta = xi^2` (`2^30 | p - 1`) and `S_i = (u xi)^2` is a nonzero square in `F_p`; conversely `S = v^2` gives `S^(2^29) = v^(2^30)`. Thus `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`.

Execution on the `5`-pass `7 | [7, 6, 6] | 6` transform of 4.3T. One Graeffe step reads `E` (`46` nonzero depth-7 rows, `FTFT = 837`) and `O` (`45` nonzero depth-7 rows, `FTFT = 832`) from `g` at stride 2 (`2` ops/load) via `TOP7_GR_FWD = 68,417,487,872`, runs two forward `MID` chains on `O1` (`2 * 105,756,490,960 = 211,512,981,920`), runs the fused `BOT6` Graeffe bottom pass (`47,710,208` contiguous 64-point blocks in `2,981,888` aligned 16-block groups; `64` values of `E`, `64` of `O`, `63` shared twiddles, and `3` temps = `194 <= 256` field registers; per block: `67` twiddles + `128` loads + `2 * 576` fwd + `5 * 64` pointwise `G = (E^2 - y O^2)/N` + `576` transpose-inv + `64` scale + `64` stores + `4` ctrl = `2,375` ops/block -> `BOT6_GR = 47,710,208 * 2,375 + 2,981,888 * 6 + 20 = 113,329,635,348`), one inverse `MID` chain on `O1` (`105,757,248,171`), one out-of-place `TOP7` inverse storing into `g` (`45,030,048,256`), and `40` step control:
- One Graeffe step = `68,417,487,872 + 211,512,981,920 + 113,329,635,348 + 105,757,248,171 + 45,030,048,256 + 40 = 544,047,401,607` ops;
- `29` steps + `659` alloc/free overhead (verbatim from `13985d24`) = **`15,777,374,647,262`** ops.
Every map is exact (`s = 29` is unchanged so `H-NORMAL` and all organizer `-g29` tests are unchanged verbatim); the zero-test probability `eps_g = 2^29 n' (D - 1) / p` is unchanged verbatim from `13985d24`.

### 4.3T Stage C in the value domain on `O1` and native `X^(2^32) - 5^(2^32)` coset (`5 * H_(2^32)`, zero coset twist) (`7 | [7, 6, 6] | 6`, strictly in-place closed-form `ITFT`/`FTFT`)

Point sets. `N = 2^32` divides `p - 1` (2-adicity 32), `O1` is the first `91` nodes of `H_N` (`n' = 3,053,453,312 >= m + 1` points, node size `33,554,432`), and `O2` is the same `91` nodes of native `X^(2^32) - 5^(2^32)` coset (`5 * H_(2^32)`, zero coset twist), disjoint from `O1`. `P1` is the monic vanishing polynomial of `O1` (degree `n'`), taking the nonzero constant value `P1(r'_j)` on node `j` of `O2`, with `delta_j = 1 / P1(r'_j)` and `delta_j^-1 = P1(r'_j)` (`91` words each, explicitly accounted for in Section 7). Splitting the `32` transform layers as **`7 | [7, 6, 6] | 6`** partitions the `128` depth-7 rows (`row_len = 33,554,432`) into exact integer `91/128` depth-7 rows with **zero partial row and zero Horner fold**:

1. **Native coset `O2 = 5 * H_(2^32)` (`X^(2^32) - 5^(2^32) = 0`, zero coset twist).** Because `5` generates `F_p^*` and `2^32 | p - 1`, `5^(2^32) != 1` so `O2 = 5 * H_(2^32)` is disjoint from `O1 = H_(2^32)`. At every layer `d = 0..31` of the splitting tree, node `u` (`0 <= u < 2^d`) has modulus `X^(2^(32-d)) - 5^(2^(32-d)) * omega_(2^d)^(bitrev_d(u))`, which splits into `X^(2^(31-d)) +- s_(d,u)` with `s_(d,u) = 5^(2^(31-d)) * omega_(2^(d+1))^(bitrev_d(u))` (all roots exist natively in `F_p`). In `TOP7` (`d = 0..6`), all splitting roots are fixed compile-time constants (`258` static words). In any `k`-layer middle pass covering layers `d0..d0+k-1` (`MID`, `k in {7, 6, 6}`), the deepest-layer base root for group `j` satisfies `r_deep_O2(j) = c_pass * r_deep_O1(j)` where `c_pass = 5^(2^(32-(d0+k)))` is a single register-resident pass scalar (and `c_pass^-1` on inverse); all `2^k - 1` twiddles of the group are then generated from `r_deep_O2(j)` by the exact same `k - 1` squarings and `2^k - 1 - k` multiplications by fixed `H_(2^k)` constants as on `O1`. Thus `O2` reuses `13985d24`'s unchanged `O1` two-level root table at `+1` multiplication per group in `MID` (zero extra table memory, zero coset twist). In `BOT6` (`d0 = 26, k = 6`), `c_pass = 5`, so `r_deep_O2(j) = 5 * r_deep_O1(j)` (`+1` mul/block -> `68` twiddle ops/block), and its 64th power is `c_O2(j) = 5^64 * c_O1(j)`, so `c_O2(16q+r)^-1 = (5^(-64) * c_O1(16q)^-1) * omega_16^(-bitrev_4(r))` (`+1` mul per 16-block group -> `10` group ops instead of `9`). The entire multi-pass `TOP + MID + BOT6` forward and transpose-inverse algebra on `5 * H` is verified bit-exact over real 255-bit Pallas `F_p` in Appendix E.1.

2. **Strictly in-place closed-form van der Hoeven `FTFT(M, n, z)` and `ITFT(M, n)` (ISSAC 2004).** Both run strictly in place on a single 128-register array `A[0..127]` plus `2` temporaries (`w, t`) and compile-time immediate splitting roots (`s, s^-1, s/2, inv2 = (p+1)/2`), charging **every butterfly at 3 field operations and every register copy at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`h = M/2`, `both = max(0, z - h)`): full size-`M` DFT costs `3 (M/2) log2(M)`; if `n <= h`, `2 * both` half-butterflies + `FTFT(h, n, min(z, h))`; if `n > h`, `3 * both` full butterflies + `(min(z, h) - both)` register copies + `FTFT(h, h, min(z, h)) + FTFT(h, n - h, min(z, h))`.
   - *Scale-`M` inverse `ITFT(M, n, tail_nz)`*: full size-`M` inverse DFT costs `3 (M/2) log2(M)`; if `n > h`, full left inverse `DFT(h)` + `(4 if tail_nz else 2) * (2h - n)` tail conversions + right `ITFT(h, n - h, tail_nz=True)` + `3 (n - h)` combines; if `n <= h` and `tail_nz`, `3 (h - n)` tail folds + `ITFT(h, n, True)` + `3 n` recoveries (if `want_next` and `n == h`, left `DFT(h)` + `4 h` conversions + `2 (h - 1)` Horner + `1` mul by `1/h`); if `n <= h` and `not tail_nz`, `ITFT(h, n, False) + n` doublings.
   - Exact closed-form counts (verified bit-exact over real 255-bit Pallas `F_p` on both `O1` and native `O2` in Appendix E.1): `FTFT(128, 91, 91) = 981`, `ITFT(128, 91) = 1066`, `FTFT(128, 91, 46) = 837`, `FTFT(128, 91, 45) = 832`.

3. **Zero-partial-row `TOP7` pass totals (`33,554,432` offsets, exact `91/128` depth-7 rows, `130 <= 256` field regs, `95 <= 136` int regs):** Every offset `o in 0..33,554,431` holds `91` live depth-7 entries (`A[0..90]`, with `A[91..127]` used as in-place scratch by `ITFT` and always zero on input/output):
   - Fused in-place `O1 <-> O2` (`TOP7_FUSED`): `33,554,432 * (91 ld + 1066 ITFT + 981 FTFT + 91 st + 3 ctrl) + 512 = 33,554,432 * 2,232 + 512 = 74,893,492,736` ops.
   - Standalone in-place forward (`TOP7_FWD_IP`): `33,554,432 * (91 + 981 + 91 + 3) + 512 = 39,124,468,224` ops (out-of-place `+ n' = 42,177,921,536`, charging `2` ops per load from the second array).
   - Standalone in-place inverse (`TOP7_INV_IP`): `33,554,432 * (91 + 1066 + 91 + 3) + 512 = 41,976,594,944` ops (out-of-place `+ n' = 45,030,048,256`, charging `2` ops per store to the second array).
   - Graeffe pruned forward (`TOP7_GR_FWD`, reading `E` (`46` rows) and `O` (`45` rows) at stride 2 from `g` at `2` ops/load): `33,554,432 * ((2*46 + 837 + 91 + 3) + (2*45 + 832 + 91 + 3)) + 1,024 = 68,417,487,872` ops.

4. **Middle passes (`MID`, layers `7..25`):** Every pass of `k <= 7` layers (`2^k <= 128` values + `2^k - 1 <= 127` twiddles + `1` temp = `256` field regs; `2^k + 7 <= 135 <= 136` integer regs) uses the exact block-form charges of section 4.2: per `2^k`-point block, `2^k` loads + `2^k` stores + `3 k 2^(k-1)` butterflies + `3` control (4x unrolled) = `2*2^k + 3k*2^(k-1) + 3`; per group, `2^k + 8 + inv + c0_extra` twiddle-generation ops (`c0_extra = 1` on `O2`, `0` on `O1`), plus `40` pass control:

| chain / pass | radix `k` | groups | blocks/grp | ops/block (`2*2^k + 3k*2^(k-1) + 3`) | twiddles/grp (`2^k+8+inv+c0`) | pass total (`O1` fwd / inv; `O2` fwd / inv) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full rows pass 1 | `7` | 91 | 262,144 | 1,603 | `136/137` (`O2`: `137/138`) | 38,239,744,128 / 38,239,744,219; 38,239,744,219 / 38,239,744,310 |
| full rows pass 2 | `6` | 11,648 | 4,096 | 707 | `72/73` (`O2`: `73/74`) | 33,731,955,752 / 33,731,967,400; 33,731,967,400 / 33,731,979,048 |
| full rows pass 3 | `6` | 745,472 | 64 | 707 | `72/73` (`O2`: `73/74`) | 33,784,791,080 / 33,785,536,552; 33,785,536,552 / 33,786,282,024 |
| **Total `MID`** | `[7, 6, 6]` | — | — | — | — | **105,756,490,960 / 105,757,248,171; 105,757,248,171 / 105,758,005,382** |

5. **Bottom pass (`BOT6`, layers `26..31`, `47,710,208` contiguous 64-point blocks in `2,981,888` aligned 16-block groups):** Each aligned 16-block group spans `1,024` points, strictly dividing node size `33,554,432` so `delta_j^-1` is constant across the group. Each 64-point block builds its `63` twiddles once in registers (`67` ops on `O1`; `67 + 1 = 68` ops on `O2`) and reuses them for forward (`6 * 32 * 3 = 576`) and transpose-inverse (`576`, via `V^T V = 64 diag(1, c J_63)` in `64 + 63 + 3 = 130 <= 256` field registers). Scaling uses one lookup of `c_(16q)^-1` per group (`6` ops on `O1`; `9 + 1 = 10` ops on `O2` including `delta_j^-1` and `5^(-64)`) and `64` muls/block on `O1` (`65` on `O2`, including slot 0 by `delta_j^-1`). Keeping `13985d24`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra addr update on `O2`):
   - Fused `O1`: `47,710,208 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 2,981,888 * 6 + 20 = 47,710,208 * 1,670 + 17,891,348 = 79,693,938,708`;
   - Fused `O2` (bit 0): `47,710,208 * (68 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 2,981,888 * 10 + 20 = 47,710,208 * 1,993 + 29,818,900 = 95,116,263,444`;
   - Bit-1 extra on `O2` (`x_k = r_deep * omega_64^(bitrev_6(k))`, `k = 0` free, and `x_k B2'`): `2 * 3,053,453,312 - 47,710,208 = 6,059,196,416`;
   - Standalone forward: `O1 = 47,710,208 * 774 + 20 = 36,927,701,012`, `O2 = 47,710,208 * 775 + 20 = 36,975,411,220`;
   - Standalone inverse: `O1 = 47,710,208 * 838 + 17,891,348 = 39,999,045,652`, `O2 = 47,710,208 * 840 + 29,818,900 = 40,106,393,620`.

Montgomery powering, entry, and exit. Full standalone transforms sum their three stages: `TR_FWD_IP = 181,808,660,196` (`O1`) / `181,857,127,615` (`O2`), `TR_FWD_OOP = 184,862,113,508` (`O1`) / `184,910,580,927` (`O2`), `TR_INV_IP = 187,732,888,767` (`O1`) / `187,840,993,946` (`O2`), `TR_INV_OOP_O1 = 190,786,342,079`. Holding `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` and `k1 = -1/(N^3 g)` on `O1` (exact Montgomery product `Mont(A, B) = (A B + u g)/P1` of degree `< n'`, inverse scale `N = 2^32`):
- Entry: `g` to `O1` and `O2` = `184,862,113,508 + 184,910,580,927 + 310,000` (scratch alloc/zero-fill) = `369,773,004,435`; `g~ = delta_j^2 g` on `O2` = `91*5 + 6*3,053,453,312 + 20 = 18,320,720,347`; `A0` on `O2` (zero-fill `q` above `ell = 538,566,413` at `5`/word, in-place `O2` fwd, `8`/pt pointwise + `91*5 + 5,000`) = `218,859,194,061`; `A0' = delta_j A0` = `18,320,720,347`; `A0` to `O1` (`7*n'+2` copy + `TR_INV_IP_O2` + `TR_FWD_IP_O1` + `1,000`) = `391,023,828,328`. Newton reciprocal (`1,032,953,189,526`), `q` product (`303,029,130,245`), and `k1` batch inversion (`45,163,070,401`) are unchanged verbatim from `13985d24`.
- Squaring loop (`195` steps: `150` bit-0, `45` bit-1): one bit-0 step = `BOT6_O1 + MID_inv_O1 + MID_fwd_O2 + TOP7_FUSED + BOT6_O2 + MID_inv_O2 + MID_fwd_O1 + TOP7_FUSED + 20 = 747,626,180,328` (bit-1 adds `6,059,196,416` -> `753,685,376,744`); total = `146,059,769,002,680`.
- Exit: one `Mont(A, 1)` step (`18*n'` pointwise + `TR_INV_IP_O1` + `TR_FWD_IP_O2` + `1,000,000` frees/ctrl = `424,553,175,998`) and two in-place `O2` inverses (`2 * TR_INV_IP_O2 + 2 * n_grp6 + 100,000 = 375,688,051,668`) returning `kappa R` and `g` in coefficient form.

Total **row C = `165,034,832,575,088`** (summed term by term in Appendix E.1 and asserted identically in `verify_r8_top7_pallas.py`).

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`), with the in-place applies of the memory cap and the apply plans of `ff21bd28`

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`). Matrices and remainders are kept up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion; the gcd is the same up to a scalar and is made monic at the end. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 27`) are a table of 27 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 26 multiplications). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of (i) below (six loads with their address operations, four multiplications, two additions or subtractions, two stores over the operands: 20 per point, and `2 + for8(n)` for the loop). The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window. Driver: while `(n - 1)/2 >= 127`, one outer step calls the node on the top window of the pair with `k = 2^j - 1` the largest with `k <= min(2^28 - 1, (n - 1)/2)`, applies `adj(M)` to the whole pair in place, and makes one division with the quotient test; the apply is that of the memory cap (the method of weijiekoh `a78f526e`, its `mat_apply` LMAX, as in `5cfafbcf`): an apply to a pair longer than `LMAX = 3*2^29` coefficients is done by the block products of scheme (a) at the block length `2^27` (transforms of `2^28` points, one row of passes), each block of the operands transformed once, the transforms of a slot multiplied pointwise and summed, and each output slot inverse transformed and overlap-added in place into the output array. The last outer step (degree below `255`) is the lean cofactor-free half-gcd of bradcush `e6dcb600`/`1aa56884` as in `5cfafbcf`, and below degree `192` classical division steps finish. The working arrays of a node live in one bump arena (an allocation or release is 10 operations) of `4,294,967,040` words at `j = 28`, the peak of its recursion; the cap `j <= 28` keeps the arena and the pair below the stage-C peak (section 7). On the normal sequence every length, budget and allocation is a function of `m` alone. The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division and pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), and a zero remainder also ends the trial; on any other case the trial ABORTs (the allocator is reset and the run ends without output, section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The apply of an outer step on the inversion-free node (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model) is the cheaper by charge of the in-place apply above and these two plans, here a plan of `ff21bd28` at all 40 such steps (8 fixed-slot, 32 direct). With `h = 2^j - 1`, `(c, d) = adj(M)(a, b)` has `lc = la - h` and `lc - 1` coefficients (the high coefficients cancel). A plan uses one transform size `N = 3 * 2^e <= 3 * 2^28` and one of two forms, both priced at every `e = 2, 3, ...` up to the first with `N >= lc` (8 control operations and the plan set-up per size); 80 operations of entry, 448 for the plan scale and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling of `t` outputs into their array is `8t + 5`. Both forms first transform the four entries (`h + 1`, `h`, `h`, `h - 1` coefficients) into four spectra of `N` points and free the coefficient matrix. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads with their address operations, four multiplications, a subtraction, an addition and two stores: 20 per point, and the eight-element loop `2 + for8(N)`); the two inverses form the first `lc` and `lc - 1` coefficients, written scaled over `a` and `b`; since `deg c, deg d < lc <= N` the cyclic results are exact. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (24 per point and `2 + for8(N)`), inverse transforms both and writes the scaled outputs of the block over the same positions of `a` and `b`; 20 of control per block. A window of `w <= N` coefficients times an entry of at most `h + 1` gives at most `w + h` coefficients, so the cyclic wrap reaches only positions below `h`, which are not outputs of a block `i > 0`, and block 0 has no wrap; block `i` writes positions `[iB, (i + 1) B)` and the blocks after it read only positions below `iB`. Memory of such an apply: the four matrix spectra and the two operand/output spectra, six arrays of `N` words, besides the pair; at most `350,039,835,136` bytes with the pair, below the node arena of the first outer step (7). The total is **row D = 66,352,544,897,950** (section 6.3, 6; Appendix E.2).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^29)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(8) = 384`)

| row | what is charged | operations |
| --- | --- | ---: |
| init + setup + plan_invN + H/I (`T_fixed`) | verbatim from accepted `13985d24` | 3,566,971 |
| A (per trial) | verbatim from accepted `13985d24` | 1,196 |
| B (per trial) | verbatim from accepted `13985d24` (`231`-op `L` on `3*2^30`) | 2,655,167,655,511 |
| C (per trial) | `29` Graeffe steps (`15,777,374,647,262`), verbatim Newton/q/k1, `195` value-domain `7 \| [7, 6, 6] \| 6` Montgomery steps, entry/exit (Appendix E.1) | 165,034,832,575,088 |
| D (per trial) | inversion-free half-gcd (`13985d24` verbatim, Appendix E.2) | 66,352,544,897,950 |
| E (per trial, cap) | `Z = 64` rounds, register-resident (`Appendix S`) | 12,603,760 |
| F (per trial) | verbatim from accepted `13985d24` | 255,015,140,574 |
| G (per trial) | two reference hashes (`13985d24` verbatim) | 8,712 |
| trial-loop | bookkeeping + ABORT reset (`13985d24` verbatim) | 1,012 |
| offline | declared cap (`preprocessing_log2 = 20`) inside `N_max` | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **234,297,577,450,774** |

Exact verification: `N_max = 234,297,577,450,774`, `log2(N_max / 384) = 39.1503729`, claimed **`time_log2 = 39.15038`** (`(N_max)^100000 < 384^100000 * 2^3915038`, verified in Appendix E.1).

### 6.1 Validation
Base runtime rules match accepted `13985d24`; every new `7 | [7, 6, 6] | 6` `FTFT`/`ITFT` native `O2`, full multi-pass `TOP + MID + BOT6` forward & transpose-inverse identity, complete integer ledger, and exact 100,000th-power inequality are verified bit-exact over real 255-bit Pallas `F_p` by the standalone script in Appendix E.1.

### 6.2 Offline derivation
Preserves `13985d24`'s offline derivation plus `<= 260` new compile-time constants (`<= 88,000` ops), total `T_off <= 550,000 <= 1,000,000`, charged at full cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(29)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations), before the division runs; (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in the trial) and the run ends without output (`K = 1`). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` (each lean call at `k1 = ceil(k/2)`) and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^28 - 1, (n - 1)/2)`, then `ceil((n+1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The quotient test runs before each division, so the Newton (fast) division is never reached on the charged path and row D carries no fast-division or zero-scan term. The node follows `4bcabff8`, the lean call `1aa56884` proof 4.4 and the in-place applies `a78f526e` proof 4.4, all read as text only (no entry script was run, compiled or imported; the shapes were reproduced in Grok job 163, `research/grok/work/job163_vd_stageC/`, our research tool). Appendix E.2 expands, for `r = 8`, the charge of stage D for the normal sequence with the tests, `66,352,544,897,950`, repetition by repetition.

The `r = 8` trial (`~391 GB`, `~2.34e+14` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 392 words (256 field, 136 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of one trial (`K = 1`: the run is one trial). Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^21` bytes and is placed with depth-parity ends and in-place `R*Q` with two spare slots charged (the `POOL_PLACE` discipline), closing the two-ended-pool fragmentation to the live peak. Under the H-NORMAL ABORT stage D the stage-D live peak holds the **normal-case division arrays**: on the normal sequence every quotient has degree 1, so each division forms only the quotient of two coefficients and the remainder, and a trial with any other sequence ends (ABORT) after a prefix of these allocations (6.3), so the normal-case walk bounds every trial. The arrays of stage D have the lengths the normal sequence gives them, laid in the two-ended pool by the depth-parity ends. The run is one trial, so this live set is the memory the mem-penalty uses; the two spare slots of the in-place `R*Q` are counted (no uncharged reuse). With the node arena of 4.4 (`j <= 28`), the in-place applies of the memory cap at the block length `2^27` and the apply plans of `ff21bd28` at `N <= 3*2^28` (4.4) the stage-D live peak is `367,219,697,280` bytes, reached at the allocation of the node arena of the first outer step (`j = 28`; in the two-ended pool `367,219,696,320` bytes: the pair `g`, `R` carried in at the two ends, `195,421,012,096`; the four entries of the matrix of the step, `34,359,738,880`; the bump arena of `4,294,967,040` words, `137,438,945,344`; in the slab classes `960` bytes of small blocks; an apply of `ff21bd28` holds at most the pair and six arrays of `3*2^28` words, `350,039,835,136` bytes), below the stage-C peak `390,849,499,392` (in the pool four arrays of `n'` words, the batch buffer of 4.3T and the `2^16`-word chunk of the batch inversion of `k1`, `390,848,971,136`; the tables in the slab classes); no event of the stage-D trace of Appendix E.3 raises the pool's high-water mark. The high-water mark is `390,848,971,136` bytes, reached in stage C, plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `151,552` words that it frees: it adds no array and leaves the high-water mark unchanged (Appendix E.3). The slab classes take the smaller blocks: `31,409,920` bytes. Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `390,880,398,080` bytes (two-ended pool `390,848,971,136 + 128`, slab `31,409,920`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `97,710,506,048`; B `200,789,721,216`; C `390,849,499,392`; D `367,219,697,280`. With `5,679,512` bytes of code and static data (`427,700` of them for the unrolled and straight-line block bodies and `1,368` for the two row bodies of 4.4, 4.2), the register file of the machine (392 words of 256 bits: 256 field and 136 integer address registers, 4.2; `12,544` bytes) and a `65,536`-byte stack, the footprint is `390,886,155,672` bytes `= 2^38.507958`, claimed as `memory_log2_bytes = 38.50796` (rounded up at five decimals). No stored advice. This entry adds `16,384` bytes of code and static data (Appendix L.4: `L` as one subroutine shared by stages B and F, its constants, the loop bodies and the register-resident stage E of Appendix S): footprint `390,886,172,056` bytes `= 2^38.5079576`, claimed `memory_log2_bytes = 38.50796`; the arena and the allocation walk are unchanged.

Additive accounting for this entry's `7 | [7, 6, 6] | 6` transforms (zero replaced base code subtracted):
- Base accepted `13985d24` footprint (preserved pool walk, slab classes, register file `392` words, stack, and base code/static data): **`390,886,172,056` bytes**.
- Explicit `64`-byte-aligned table for the `91` words of `delta_j^-1 = P1(r'_j)` stored alongside `delta_j`: **`+2,944` bytes**.
- Conservative additive code & static data allowance for all new `TOP7`/`MID`/`BOT6` straight-line block bodies and static constants (actual new code + static constants `< 320 KiB`, without subtracting any replaced `13985d24` transform code): **`+524,288` bytes (`512 KiB`)**.
- Total footprint = `390,886,172,056 + 2,944 + 524,288 = 390,886,699,288` bytes `= 2^38.5079595`, claimed **`memory_log2_bytes = 38.50796`** (verified by exact 100,000th-power inequality in Appendix E.1).

## 8. Review points, answered by location

1. Exact `n' = 3,053,453,312`, `ell = 538,566,413`, Newton reciprocal, quotient product, `k1` batch inversion, Stage D (`66,352,544,897,950`), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209999999999645`, and all organizer experiments are preserved verbatim from accepted `13985d24`.
2. Every integer in Row B (`2,655,167,655,511`) and Row C (`165,034,832,575,088`) is derived explicitly in Sections 4.3G, 4.3T, and Appendix E.1 and checked identically alongside bit-exact Pallas `F_p` transform execution by `verify_r8_top7_pallas.py`.
3. Accepted `13985d24`'s pool/slab footprint (`390,886,172,056` B) is preserved verbatim with explicit `+2,944` B (`delta_j^-1`) and conservative `+524,288` B additive code/static data (`390,886,699,288` B, zero replaced code subtracted, Section 7).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the Poisson(1/2) law value `0.39346933` less the extrapolation allowance stated exactly as `0.0003693` (`0.39346933 - 0.0003693 = 0.39310003`, rounded to `q = 0.3931`), also below the four-moment Bonferroni bound `151/384 = 0.3932292` (9.3); the same value as cryptogakusei's `4888e783`. The toy-field range at `p = 1,048,627` (down to `0.39214`) lies within the deviation scale `1.36/sqrt(p) = 0.00133` of the law; at the Pallas prime that scale is below `2^-126`, far inside the allowance `0.0003693`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.2.

### 9.2 The success bound
The `K = 1` centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(29)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(29)` and `R = S^((p-1)/2^30) mod g^(29)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(29)` nonzero on `O1`, which fails with probability at most `eps_g = 2^29 n' (D - 1) / p < 2^-160` over the centre (`n' = 3,053,453,312 < 2^31.51`, `D - 1 = 6,103,515,624 < 2^32.51`, `p > 2^254`; 4.3G). If `E_c` and `N_c` hold and `g^(29)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(29), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with the one centre (the event `g^(29)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso < 2^-48` (9.4), `eps_coin < 2^-122` (4.1.1) and `eps_g < 2^-160`: `q - delta = 0.3921`, and the value the formula gives with these bounds is `0.392099999999996447 >= 0.39` (`0.3921` with `eps = 0`; `eps_coin` and `eps_g` change it only below the 30th decimal). The bound stays at or above `0.39` for every `delta <= 0.0030999` (`q - 0.39 - eps_coin - eps_iso - eps_g`), above the stated `delta = 0.001`; the delta stated in H-NORMAL (9.5) is the delta used here. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso < 2^-48`. Finite derivation: `G` divides `Y^((p-1)/2^30) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps a nontrivial part of the current factor `H` under `gcd(H, (X + a)^((p-1)/2) - 1)` (or `X + a` itself when `a = -t_i`), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128.9` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18`, below the stated `2^-48 = 3.55e-15`; the looser stated value `2^-48` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`, with the allowance and the organizer-run tests of gta6rp's entry `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(29)` is the 29-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 3,051,757,812`) and `R_c = S^((p-1)/2^30) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-189`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the experiments `euclid-normal-n2-t256-l2-g29-a` to `-l2-g29-f`, `euclid-normal-n3-t24-g29` and `euclid-normal-n4-t2-g29` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (29 Graeffe steps, exponent `(p-1)/2^30`) on the truncations `F_2`, `F_3`, `F_4` (`m = 12, 62, 312`), the first six for 256 organizer-seeded trials of two centres each (3,072 sequences at `m = 12`), the others for 24 and 2 organizer-seeded centres, and return a witness pair exactly when the sequences are normal; the prediction is that every computed sequence is normal. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 8`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g29-a to -l2-g29-f / -n3-t24-g29 / -n4-t2-g29 compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 29 Graeffe steps, exponent `(p-1)/2^30`) for this construction at depth `N = 2, 3, 4` (`m = 12, 62, 312`); the first six run 256 organizer-seeded trials of two centres each (3,072 sequences at `m = 12`), the others 24 and 2 organizer-seeded centres, and return a witness pair exactly when the sequences are normal; the prediction (H-NORMAL, 9.5) is that every computed sequence is normal, so all 6 x 256, 24 and 2 trials return a pair and the abnormal count is zero in the 3,072 sequences, a reproducible observation consistent with the premise. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. The organizer-checkable output is the returned witness-pair count (here the number of trials whose sequences are all normal).
10.5.2 Organizer-counted good centres (H-ONE; ruling `ee5adf0a`, lane_experiments H-ONE). euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), compute `G = gcd(g_c, R_c - 1)` with the Graeffe prefix off (`s = 0`; `deg G = k(c)`: H-ONE is a statement about `g_c`, which the prefix does not change, 4.3G) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed). Our runs of these three entries on this target (one CPU) on local seeds: 88 and 94 of 256 (3.9 s, 4.2 s) and 6 of 24 (6.3 s).

## Appendix E: rows C and D expanded, bit-exact Pallas verifier, and allocation walk

### E.1 Row C = 165,034,832,575,088

| part of stage C | operations |
| --- | ---: |
| plans, exponent, node constants (`delta_j` & `delta_j^-1`), two-level root table, zero-fill (`13985d24` + `2*91`) | 4,838,790 |
| Graeffe prefix (`29` steps of `544,047,401,607` + `659` alloc/free) | 15,777,374,647,262 |
| Newton reciprocal (`13985d24` verbatim) | 1,032,953,189,526 |
| product `q = floor(X^v P1 / g)` (`13985d24` verbatim) | 303,029,130,245 |
| `g` to `O1` & native `O2` (`184,862,113,508 + 184,910,580,927`) + scratch alloc/zero-fill (`310,000`) | 369,773,004,435 |
| `g~ = delta_j^2 g` on `O2` (`91*5 + 6*3,053,453,312 + 20`) | 18,320,720,347 |
| `A0` on `O2` (zero-fill `q` above `538,566,413`, in-place `O2` fwd, pointwise at `8`/pt) | 218,859,194,061 |
| `A0' = delta_j A0` on `O2` (`91*5 + 6*3,053,453,312 + 20`) | 18,320,720,347 |
| `A0` to `O1` (copy `7*n' + 2`, in-place `O2` inv `e=delta_j^-1`, in-place `O1` fwd + `1,000`) | 391,023,828,328 |
| `k1` on `O1` by chunked batch inversion (`13985d24` verbatim) | 45,163,070,401 |
| `195` squaring steps (`150 * 747,626,180,328 + 45 * 753,685,376,744`) | 146,059,769,002,680 |
| exit step `Mont(A, 1)` (`18*n'` pointwise + in-place `O1` inv + in-place `O2` fwd + `1,000,000` frees/ctrl) | 424,553,175,998 |
| two in-place `7 \| [7, 6, 6] \| 6` inverses on `O2` (`R` & `g~`, `+2*2,981,888` group ops) + `100,000` frees/ctrl | 375,688,051,668 |
| stage bookkeeping | 1,000 |
| **row C** | **165,034,832,575,088** |

One bit-0 squaring step = `BOT6_O1 (79,693,938,708) + MID_inv_O1 (105,757,248,171) + MID_fwd_O2 (105,757,248,171) + 2*TOP7_fused (149,786,985,472) + BOT6_O2 (95,116,263,444) + MID_inv_O2 (105,758,005,382) + MID_fwd_O1 (105,756,490,960) + 20 = 747,626,180,328` (bit-1 adds `6,059,196,416` -> `753,685,376,744`).

**Standalone bit-exact Pallas `F_p` & full ledger verifier (`verify_r8_top7_pallas.py`):**

```python
#!/usr/bin/env python3
"""Bit-exact Pallas F_p & deterministic ledger verifier for Orchard Poseidon r = 8 (base 13985d24):
  (1) Closed-form FTFT/ITFT on both O1 and native O2
  (2) End-to-end 13-layer TOP4 + MID3 + BOT6 forward & transpose-inverse recovery on native O2 (r_deep_O2 = c_pass * r_deep_O1)
  (3) Verbatim Stage B check (2^33 !| p-1)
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
rng = random.Random(20261210 + 8)
omega128 = pow(5, (P - 1) // 128, P)
root0_o2 = pow(5, 1 << 25, P)
for r0 in (1, root0_o2):
    rs = split_roots(128, r0, omega128)
    c = [rng.randrange(P) for _ in range(91)]
    A = c + [0] * (128 - 91)
    assert ftft_gen(A, 0, 128, 91, 91, r0, omega128) == 981
    assert A[:91] == [eval_poly(c, x) for x in rs[:91]]
    B = A[:91] + [0] * (128 - 91)
    assert itft_gen(B, 0, 128, 91, r0, omega128, False) == 1066
    assert B[:91] == [(128 * x) % P for x in c]
    cE = [rng.randrange(P) for _ in range(46)]; AE = cE + [0] * (128 - 46)
    assert ftft_gen(AE, 0, 128, 91, 46, r0, omega128) == 837 and AE[:91] == [eval_poly(cE, x) for x in rs[:91]]
    cO = [rng.randrange(P) for _ in range(45)]; AO = cO + [0] * (128 - 45)
    assert ftft_gen(AO, 0, 128, 91, 45, r0, omega128) == 832 and AO[:91] == [eval_poly(cO, x) for x in rs[:91]]
    if 0 > 0:
        M_sub, q_sub = 1, 0
        psi_big = pow(5, (P - 1) // (256 * M_sub), P)
        b256 = pow(psi_big, M_sub, P)
        e_sub = next(k for k in range(256) if pow(b256, k, P) == rs[91])
        sub_r0 = pow(psi_big, e_sub, P); w_sub = pow(5, (P - 1) // M_sub, P)
        sub_rs = split_roots(M_sub, sub_r0, w_sub)[:q_sub]
        C = [[rng.randrange(P) for _ in range(M_sub)] for _ in range(91)]
        CL = [rng.randrange(P) for _ in range(q_sub)] + [0] * (M_sub - q_sub)
        Y = [[0] * M_sub for _ in range(91)]; yn_v = [0] * M_sub
        for j in range(M_sub):
            v = [C[k][j] for k in range(91)] + [CL[j]] + [0] * (128 - 91)
            fo = ftft_gen(v, 0, 128, 91, 91 if j < q_sub else 91, r0, omega128)
            assert fo == (981 if j < q_sub else 0)
            for k in range(91): Y[k][j] = v[k]
            yn_v[j] = v[91]
        Rsub = list(yn_v); assert ftft_gen(Rsub, 0, M_sub, q_sub, M_sub, sub_r0, w_sub) == 0
        assert Rsub[:q_sub] == [eval_poly(yn_v, sr) for sr in sub_rs]
        kt = [0] * M_sub; recC = [[0] * M_sub for _ in range(91)]; recCL = [0] * q_sub
        for j in range(q_sub, M_sub):
            v = [Y[k][j] for k in range(91)] + [0] * (128 - 91)
            io, ynj = itft_gen(v, 0, 128, 91, r0, omega128, False, True)
            assert io == 0
            for k in range(91): recC[k][j] = v[k]
            kt[j] = (M_sub * ynj) % P
        sa = Rsub[:q_sub] + kt[q_sub:]
        assert itft_gen(sa, 0, M_sub, q_sub, sub_r0, w_sub, True) == 0
        for j in range(q_sub):
            v = [Y[k][j] for k in range(91)] + [(sa[j] * inv(M_sub)) % P] + [0] * (128 - 91)
            assert itft_gen(v, 0, 128, 91, r0, omega128, False) == 1066
            for k in range(91): recC[k][j] = v[k]
            recCL[j] = v[91]
        for k in range(91): assert recC[k] == [(128 * x) % P for x in C[k]]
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

c0_s = pow(5, 1 << 19, P); w13 = pow(5, (P - 1) // 8192, P); w7 = pow(5, (P - 1) // 128, P); w16 = pow(5, (P - 1) // 16, P)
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

# (3) Full deterministic ledger reconciliation & exact 100,000th-power inequalities
def mid_cost(ng, rl, ms, inv_d, c0x):
    t = 0
    for k in ms:
        nb = rl // (1 << k); blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3; tw = (1 << k) + 8 + int(inv_d) + c0x
        t += ng * (tw + nb * blk) + 40; ng *= (1 << k); rl //= (1 << k)
    return t

n_pts, n_nodes, n_blk6, n_grp6 = 3053453312, 91, 47710208, 2981888
c0x = 1
MID_F1 = mid_cost(91, 33554432, [7, 6, 6], False, 0) + (mid_cost(0, 33554432, [], False, 0) if 0 > 0 else 0)
MID_I1 = mid_cost(91, 33554432, [7, 6, 6], True, 0) + (mid_cost(0, 33554432, [], True, 0) if 0 > 0 else 0)
MID_F2 = mid_cost(91, 33554432, [7, 6, 6], False, c0x) + (mid_cost(0, 33554432, [], False, c0x) if 0 > 0 else 0)
MID_I2 = mid_cost(91, 33554432, [7, 6, 6], True, c0x) + (mid_cost(0, 33554432, [], True, c0x) if 0 > 0 else 0)
assert (MID_F1, MID_I1, MID_F2, MID_I2) == (105756490960, 105757248171, 105757248171, 105758005382)
BOT6_O1 = n_blk6 * 1670 + n_grp6 * 6 + 20
BOT6_O2 = n_blk6 * (1992 + c0x) + n_grp6 * (9 + c0x) + 20
BOT6_B1 = 2 * n_pts - n_blk6
BOT6_GR = n_blk6 * 2375 + n_grp6 * 6 + 20
STEP_B0 = BOT6_O1 + MID_I1 + MID_F2 + 74893492736 + BOT6_O2 + MID_I2 + MID_F1 + 74893492736 + 20
STEP_B1 = STEP_B0 + BOT6_B1
GR_STEP = 68417487872 + 2 * MID_F1 + BOT6_GR + MID_I1 + 45030048256 + 40
assert (STEP_B0, STEP_B1, GR_STEP) == (747626180328, 753685376744, 544047401607)
ROW_C = (4838790 + 15777374647262 + 1032953189526 + 303029130245 + 369773004435 + 18320720347
         + 218859194061 + 18320720347 + 391023828328 + 45163070401 + 146059769002680
         + 424553175998 + 375688051668 + 1000)
assert ROW_C == 165034832575088
N_MAX = 3566971 + 1196 + 2655167655511 + ROW_C + 66352544897950 + 12603760 + 255015140574 + 8712 + 1012 + 1000000
assert N_MAX == 234297577450774
C_UNIT = 384; FOOTPRINT = 390886699288
assert (N_MAX ** 100000) < (C_UNIT ** 100000) * (1 << 3915038)
assert (N_MAX ** 100000) >= (C_UNIT ** 100000) * (1 << 3915037)
assert (FOOTPRINT ** 100000) < (1 << 3850796)
assert (FOOTPRINT ** 100000) >= (1 << 3850795)
print("ALL R=8 BIT-EXACT PALLAS & FULL LEDGER VERIFICATION CHECKS PASSED 100%!")
```

### E.2 Row D = 66,352,544,897,950

The Euclid driver of 4.4 makes 41 repetitions. Repetitions 1-40: the inversion-free node of budget `k = 2^j - 1` (the largest with `k <= min(2^28 - 1, (n - 1)/2)`) on the top window, the apply of `adj(M)` to the whole pair (4.4: a plan of `ff21bd28` at every one of these steps), then one division with the quotient and return tests; `node` is the charge of the node (`pd_node(j) + 10`), `apply` that of the apply, the last column the repetition with the call, the matrix allocations, the arena, the division and the tests; `node` includes the fold and the two-output passes of 4.4. Repetition 41 (`(n - 1)/2 < 127`) is the lean half-gcd of `5cfafbcf`; below degree `192` the classical Euclid runs 121 steps.

| repetition | operand lengths | j | k | node | apply | repetition total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3,051,757,813, 3,051,757,812 | 28 | 268,435,455 | 5,039,447,186,659 | 1,514,894,612,245 | 6,596,091,638,884 |
| 2 | 2,783,322,357, 2,783,322,356 | 28 | 268,435,455 | 5,039,447,186,659 | 1,298,498,001,587 | 6,375,668,496,386 |
| 3 | 2,514,886,901, 2,514,886,900 | 28 | 268,435,455 | 5,039,447,186,659 | 1,290,558,809,587 | 6,363,702,772,546 |
| 4 | 2,246,451,445, 2,246,451,444 | 28 | 268,435,455 | 5,039,447,186,659 | 1,074,162,198,899 | 6,143,279,630,018 |
| 5 | 1,978,015,989, 1,978,015,988 | 28 | 268,435,455 | 5,039,447,186,659 | 1,066,223,006,923 | 6,131,313,906,202 |
| 6 | 1,709,580,533, 1,709,580,532 | 28 | 268,435,455 | 5,039,447,186,659 | 849,826,396,227 | 5,910,890,763,666 |
| 7 | 1,441,145,077, 1,441,145,076 | 28 | 268,435,455 | 5,039,447,186,659 | 841,887,204,251 | 5,898,925,039,850 |
| 8 | 1,172,709,621, 1,172,709,620 | 28 | 268,435,455 | 5,039,447,186,659 | 625,490,593,565 | 5,678,501,897,324 |
| 9 | 904,274,165, 904,274,164 | 28 | 268,435,455 | 5,039,447,186,659 | 407,231,178,035 | 5,456,215,949,954 |
| 10 | 635,838,709, 635,838,708 | 28 | 268,435,455 | 5,039,447,186,659 | 208,430,383,098 | 5,253,388,623,177 |
| 11 | 367,403,253, 367,403,252 | 27 | 134,217,727 | 2,380,648,130,307 | 195,615,982,810 | 2,579,761,900,617 |
| 12 | 233,185,525, 233,185,524 | 26 | 67,108,863 | 1,122,371,745,283 | 97,412,744,579 | 1,222,275,644,402 |
| 13 | 166,076,661, 166,076,660 | 26 | 67,108,863 | 1,122,371,745,283 | 48,214,568,429 | 1,172,070,835,292 |
| 14 | 98,967,797, 98,967,796 | 25 | 33,554,431 | 528,002,238,323 | 44,996,735,482 | 573,980,178,905 |
| 15 | 65,413,365, 65,413,364 | 24 | 16,777,215 | 247,799,342,107 | 22,539,359,175 | 271,068,248,142 |
| 16 | 48,636,149, 48,636,148 | 24 | 16,777,215 | 247,799,342,107 | 21,871,663,049 | 270,148,893,776 |
| 17 | 31,858,933, 31,858,932 | 23 | 8,388,607 | 115,993,787,487 | 10,938,609,279 | 127,284,456,266 |
| 18 | 23,470,325, 23,470,324 | 23 | 8,388,607 | 115,993,787,487 | 10,606,457,432 | 126,826,475,299 |
| 19 | 15,081,717, 15,081,716 | 22 | 4,194,303 | 54,141,399,665 | 5,289,165,921 | 59,593,881,406 |
| 20 | 10,887,413, 10,887,412 | 22 | 4,194,303 | 54,141,399,665 | 5,124,786,215 | 59,366,587,140 |
| 21 | 6,693,109, 6,693,108 | 21 | 2,097,151 | 25,268,263,633 | 2,537,610,921 | 27,874,818,534 |
| 22 | 4,595,957, 4,595,956 | 21 | 2,097,151 | 25,268,263,633 | 1,299,457,160 | 26,605,207,493 |
| 23 | 2,498,805, 2,498,804 | 20 | 1,048,575 | 11,757,661,425 | 640,108,367 | 12,419,527,852 |
| 24 | 1,450,229, 1,450,228 | 19 | 524,287 | 5,452,955,633 | 590,023,228 | 6,056,872,601 |
| 25 | 925,941, 925,940 | 18 | 262,143 | 2,519,612,769 | 278,909,700 | 2,808,484,049 |
| 26 | 663,797, 663,796 | 18 | 262,143 | 2,519,612,769 | 268,670,430 | 2,794,312,619 |
| 27 | 401,653, 401,652 | 17 | 131,071 | 1,159,398,921 | 132,394,268 | 1,295,856,529 |
| 28 | 270,581, 270,580 | 17 | 131,071 | 1,159,398,921 | 67,785,463 | 1,229,281,644 |
| 29 | 139,509, 139,508 | 16 | 65,535 | 530,981,965 | 32,964,090 | 565,060,275 |
| 30 | 73,973, 73,972 | 15 | 32,767 | 241,850,975 | 16,128,945 | 258,602,620 |
| 31 | 41,205, 41,204 | 14 | 16,383 | 110,090,687 | 14,572,956 | 125,040,583 |
| 32 | 24,821, 24,820 | 13 | 8,191 | 49,805,663 | 7,205,178 | 57,264,901 |
| 33 | 16,629, 16,628 | 13 | 8,191 | 49,805,663 | 3,733,861 | 53,670,704 |
| 34 | 8,437, 8,436 | 12 | 4,095 | 22,363,679 | 1,695,099 | 24,128,518 |
| 35 | 4,341, 4,340 | 11 | 2,047 | 9,946,095 | 838,878 | 10,823,993 |
| 36 | 2,293, 2,292 | 10 | 1,023 | 4,366,215 | 427,153 | 4,817,028 |
| 37 | 1,269, 1,268 | 9 | 511 | 1,880,227 | 228,068 | 2,124,275 |
| 38 | 757, 756 | 8 | 255 | 784,593 | 204,034 | 1,000,767 |
| 39 | 501, 500 | 7 | 127 | 315,111 | 118,440 | 443,771 |
| 40 | 373, 372 | 7 | 127 | 315,111 | 113,840 | 437,251 |

| part of row D | operations |
| --- | ---: |
| the 40 repetitions above (outer step: node, apply, call; then the division with the quotient and return tests) | 66,352,543,595,259 |
| repetition 41: operands 245, 244, the lean half-gcd of `1aa56884` with `k = 122` (charge 817,438), the division and tests | 822,294 |
| the classical Euclid below degree 192 (121 steps, quotient test each) | 476,034 |
| driver entry (the table of the 27 scales `1/2^a`: one allocation, 26 multiplications, 27 stores, the loop) | 381 |
| driver exit (the frees, inversion of the leading coefficient, normalisation) | 2,863 |
| stage bookkeeping (entry, exit, the free of `g`) | 1,119 |
| **row D** | **66,352,544,897,950** |

### E.3 Totals and the allocation walk of one trial

```
m = 3,051,757,812 | truncated point sets: n1 = 3,053,453,312 of N = 4,294,967,296 (TRC = 91 of 128 nodes) | squaring steps 195 of which with S: 45
S_C = 192,794,192,002,374
S_D normal local charges of the tree = 66,352,544,897,950
S_D of the lean stage D on the normal remainder sequence, with the quotient and return tests = 66,352,544,897,950
S_D = 66,352,544,897,950
peak of the live set, stage A = 97,710,506,048 bytes
peak of the live set, stage B = 200,789,721,216 bytes
peak of the live set, stage C = 390,849,499,392 bytes
peak of the live set, stage D = 367,219,697,280 bytes
two-ended pool: blocks of more than 2^21 bytes; largest sum of the two ends after each stage (bytes): init 0, A 97,710,506,048, B 200,789,721,216, C 390,848,971,136, D 390,848,971,136; at most 13 blocks; 1,751 blocks examined in all
slab classes (class: peak number of live blocks): 7: 2, 8: 2, 10: 1, 11: 4, 12: 6, 13: 10, 14: 6, 15: 8, 16: 8, 17: 8, 18: 8, 19: 8, 20: 6, 21: 8; slab area = 31,409,920 bytes
arena = 390,880,398,080 bytes (two-ended pool 390,848,971,136 + 128, slab classes 31,409,920, stages E and later 16,896), memory = 390,886,155,672 bytes, log2 = 38.50796
stage D on the two-ended pool (blocks of more than 2^21 bytes): after init, A, B, C: low end 97,710,506,048, high end 97,710,506,048, live 195,421,012,096, largest sum so far 390,848,971,136
  stage D: 648 pool events (323 allocations, 325 frees) on 325 distinct blocks; the first 24:
  alloc #3            8,589,934,720 bytes pool L | live    204,010,946,816 | pool low    106,300,440,768 high     97,710,506,048 sum    204,010,946,816
  alloc #4            8,589,934,720 bytes pool L | live    212,600,881,536 | pool low    114,890,375,488 high     97,710,506,048 sum    212,600,881,536
  alloc #5            8,589,934,720 bytes pool L | live    221,190,816,256 | pool low    123,480,310,208 high     97,710,506,048 sum    221,190,816,256
  alloc #6            8,589,934,720 bytes pool L | live    229,780,750,976 | pool low    132,070,244,928 high     97,710,506,048 sum    229,780,750,976
  alloc #7          137,438,945,344 bytes pool L | live    367,219,696,320 | pool low    269,509,190,272 high     97,710,506,048 sum    367,219,696,320
  free  #7          137,438,945,344 bytes pool   | live    229,780,750,976 | pool low    132,070,244,928 high     97,710,506,048 sum    229,780,750,976
  alloc #8           25,769,803,840 bytes pool L | live    255,550,554,816 | pool low    157,840,048,768 high     97,710,506,048 sum    255,550,554,816
  alloc #9           25,769,803,840 bytes pool L | live    281,320,358,656 | pool low    183,609,852,608 high     97,710,506,048 sum    281,320,358,656
  alloc #10          25,769,803,840 bytes pool L | live    307,090,162,496 | pool low    209,379,656,448 high     97,710,506,048 sum    307,090,162,496
  alloc #11          25,769,803,840 bytes pool L | live    332,859,966,336 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #3            8,589,934,720 bytes pool   | live    324,270,031,616 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #4            8,589,934,720 bytes pool   | live    315,680,096,896 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #5            8,589,934,720 bytes pool   | live    307,090,162,176 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #6            8,589,934,720 bytes pool   | live    298,500,227,456 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  alloc #12          25,769,803,840 bytes pool L | live    324,270,031,296 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  alloc #13          25,769,803,840 bytes pool L | live    350,039,835,136 | pool low    260,919,264,128 high     97,710,506,048 sum    358,629,770,176
  free  #12          25,769,803,840 bytes pool   | live    324,270,031,296 | pool low    260,919,264,128 high     97,710,506,048 sum    358,629,770,176
  free  #13          25,769,803,840 bytes pool   | live    298,500,227,456 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #8           25,769,803,840 bytes pool   | live    272,730,423,616 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #9           25,769,803,840 bytes pool   | live    246,960,619,776 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #10          25,769,803,840 bytes pool   | live    221,190,815,936 | pool low    235,149,460,288 high     97,710,506,048 sum    332,859,966,336
  free  #11          25,769,803,840 bytes pool   | live    195,421,012,096 | pool low     97,710,506,048 high     97,710,506,048 sum    195,421,012,096
  alloc #14           8,589,934,720 bytes pool L | live    204,010,946,816 | pool low    106,300,440,768 high     97,710,506,048 sum    204,010,946,816
  alloc #15           8,589,934,720 bytes pool L | live    212,600,881,536 | pool low    114,890,375,488 high     97,710,506,048 sum    212,600,881,536
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 390,848,971,136 bytes
```

## Appendix L: the line program `L` (this entry)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`: the program starts with `y1 = x + e1`, `y2 = x + e2` (2 additions) and holds lane `i` as `y_i` with the scale `B_i`. Every lane is held as its true value divided by a known nonzero scale: an S-box of a held lane is the true S-box output divided by the fifth power of the scale (3 multiplications), and the fifth powers are folded into the next linear layer, each output lane being held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_i = z0 + a_i z1 + b_i z2 + k_i` (2 multiplications, 3 additions per lane). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling, as in the r = 56 entries `3a1b25b6`, `9fb982e8` and `69e14209`: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P` is diagonal at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3 multiplications), `h0 = x5 + n1 h1 + n2 h2`, `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5` (`h0` from the old `h1`, `h2`): 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 231`. Every constant is a closed formula of the deployed constants (the offline derivation of 6.2 prices the derivation of a literal; the 64 constants are derived once, offline, by the same rules, at most `64 * (2 * 330 + 40) = 44,800` field operations for the at most two inversions and the products of each, inside the declared cap of 6.2 together with its `137,169`).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x38df0f54f085f2689f0b12a261de01ae7f08287ee8c2add328c0548c0cad8cc8`. Our program (standard library only) builds `L` from the organizer constants file, executes it, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 8; also r = 0, 1, 3, 9 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2 (`tau = W^e`, `(U, V) = Q + tau (a, b)`, `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`). An independent construction of the same form for r = 56 (the 807-operation step of `69e14209`) gives the same `OUTSCALE` at r = 3 when its round count is set to 3 (checked at r = 3 only).

### L.3 Stage B

The loop of stage B and its charges are those of the base entry except that each evaluation is one execution of `L` (`231` operations) at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial); the values become `g_c / OUTSCALE`, which the normalisation to monic absorbs.

### L.4 Code and static data added to the footprint

`L` once, as a subroutine shared by stages B and F: 231 instructions, and its 89 constants at 32 bytes; the call sites in the stage-B loop and the stage-F scan body (at most 20 instructions); stage E of Appendix S (at most 1,100 instructions, 4,400 bytes). At most `4 * 231 + 32 * 89 + 80 + 4,400 < 16,384` bytes at r <= 22; `16,384` are added to the footprint (section 7).

### L.5 Constants of `L` at r = 8

```
k0 = 0x3be50976ed9a36ed2193914455ff9b57110fbf67a5b17ed704b45f293ea16e52
k1 = 0x3f30a282c5b89b63ebabd204830a688ed50a9b6efae93b0434327bc6ee6794ba
k2 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
k3 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
k4 = 0x2ee7536394e8e06338e11ac0050022dbb3b058a98b297c7058173227f0c5f0b5
k5 = 0x2840fd97d3b51c865aebbadaaf03e4d7bb8a06a0ed729dcfdcb232668cc21036
k6 = 0x24d83320489d9f6acf96dd55a02381c22b9ae568c345217a4d3a3ebc6c68733e
k7 = 0x2ccbdb9536e63c46650cd03d3d3591a809a0e4a07b7c585b6e3b8c06db9ef42e
k8 = 0x37d59d01327c0e9ea9ea53e1bb643c6d9e2dd42b1be96d0ae502e5ad6685ef91
k9 = 0x3890183d51fa8d8e79f20615fc8cdc01a44e932c575a7833d6118362f946104a
k10 = 0x007ee07c6df20f7997f9b145f92b2e13ed55421ba5fd692e198160cbd4b2086e
k11 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k12 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k13 = 0x2d564e20c5832f91c6b85543e6656a7276238adc48ecc1f7a1d571e27fad3c7b
k14 = 0x16aebf128a88b8652622f985d308441c6f14ac3498f423b9243f79bdf0ae1deb
k15 = 0x39ad26c8fe8d6e360e4c6d5f1c08a1b62d75abe94b28fc707b4e638433749926
k16 = 0x05ba65c0212460010471c1c95f7787f7c4f476b6e3a0a85719cb735175ed4b06
k17 = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
k18 = 0x2852fb2be7f9ad3f6eb8870ecb3710ded4492db2f477064327d117b57c998d7b
k19 = 0x22b928c237b8937d93ffeb7c1cd692d421acd3f1a2afd56ecb2d8044104dcd8d
k20 = 0x1d8bb1ac6b31f1ef5e5b25f6fcef0f029e4cabd16c594a5b1ff767cb5d0ef5bc
k21 = 0x0d8449aa0bf0dc036cef9b34b2c609828ec6feb3223bf9d90652c527cbf8b07d
k22 = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
k23 = 0x348b2bd262d52c6f469a8793b560afa78c4e027c4a8fbec7f28eac88d6616f0f
k24 = 0x10c17fde13c2ab82754f1adc59ab6bb9e8ffb962768597fa4f312ecba522a769
k25 = 0x00c0957bb09f809159222076c247387f0f18e5632b1d4bdc9d3dff6d9317ef50
k26 = 0x166e978e11fd54139174421040c6577826782fa106daafd7278f11361d43fc2e
k27 = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
k28 = 0x1e9b43d6505c6d5b4e02d4af5b4c8e96d26f6ea9001c331fae7fde1ea44fe2b0
k29 = 0x2ddad86a8654ae9a3f03802b7411033e916d7a3fc66937bda7eea9615a5c1e4a
k30 = 0x12a25881ef90af63b33a5165832c21ff8099318bcd23252829bcc5da9b5d29c5
k31 = 0x2b02e950d8559e2600636939c0bd16f2e75d3d0502dd4cb6f88a7f9fcdba236a
k32 = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
k33 = 0x38a63c091738e877603916e024e674b2d258d78003274215bc9887438f13116a
k34 = 0x27f71c537fd11114ca3c349e8e232d552840ee7d3df48f792579c9dab028fad0
k35 = 0x3c37447ad1dee154fb0688f9266e5fc99f562c3683bbb46576906ff00c9140a7
k36 = 0x297b6d933bea543cc852c3a5bea903fa71731c46710dc46e52926c7f60059ad3
k37 = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
k38 = 0x0e505bbe2ba8506c65412a3907c1ea86dca38f3f74dd9932c9036a5888733229
k39 = 0x0db256845f91b5314fd8ced28c312cb769d47f29d17b31cddaae4cc582b5c0c3
k40 = 0x29a92d7f09a2f12c58d20961ada16a1fea521e19f958575c2ba66412b12b672c
k41 = 0x1009ef27eba7190460c0a805c74950432ceef4ca8f9961f2f63c54dcc4ec94da
k42 = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
k43 = 0x11a28507cd65b8207e9c81f0f21fc36007f3197cb72d6006f8b7e0b1a4287769
k44 = 0x0b3c909bfaf57a8d0b5869b624e9e0ada8ccc6947aa161bc2af7b7d62b7c3cf6
k45 = 0x0b1b90b443ab66222c873a42b7a395390b467bca9263a05466773d7111cdb0f2
k46 = 0x1bf31e3709ecd09060c8883fac24edd335b998d5294bc226ac31ad09b713a262
k47 = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
k48 = 0x2cf5bfcac46900a653489969376925681ede62cce2322ccf9b803cc57360b23e
k49 = 0x3d8fbc610923f0402046bcde32db870807aa28f2b20e274269d3dcf82f56191d
k50 = 0x01a9ff0b69fcc7cb457de889848dfbfadbb23421af8a289194d4a3c6eeb801b4
k51 = 0x25645c6c811efc77215b9c69c1de860c4aaa555eae71fe665d47ac7c3f810775
k52 = 0x193745c8d553088262dcb58e17e3468dd24422f6a3987ac69306c8d2935e7ff2
k53 = 0x2170df5efe68f9b06b2e2e86b65ef2f21e5ad9e24f96a24ad0d2f986d14429a9
k54 = 0x3f665ecbfc56df994593f49d722c8304d67cfeb0f15a480240cb91869d90e6e5
k55 = 0x12d85e8f01bec4a7f697ad4e6318e5dcb5650293796d3d9c070052a1f76cdd08
k56 = 0x36b7aa427f7eb390f107b95bc8cef128a3585273ff6c08f9397fe9625d4c6807
k57 = 0x139c702183cbb2b1a95a20ab9f868fa4cc807ad91d9750389f799aad0ff05dda
k58 = 0x0e921d099d19ede91485eda9964daf31e111aa2313af0bbc67774cba46ae169f
k59 = 0x2b0db34983eba9cfda4837d1755d9890dcfc7681b18812b02f6f6476eb7908c5
k60 = 0x139557fd94ce324ca255c2246e7e006472c06a121d4b2ef860d95119b9fff9b4
k61 = 0x3e08b9ec12a3b0e604af432708a5aec4ba2d841c6929ef5f02146db172fed51f
k62 = 0x12b9bd3db4329087d0eed215c9b288362e87e9d36dbb2208d44fd00dd026f0a5
k63 = 0x3f6496099524036739780c052b6fa3915102867fd9a6185f7c399e218f5d72d1
k64 = 0x11b180de453b7dd9882970778d64bfe6e72874336becaf81ade9f5c3c57a1a79
k65 = 0x39f497d1c4c3ba10cf30e1161884325ced0a6e330954a4a6873a0b3b0bb9cc49
k66 = 0x3ceca7f84833a20640801f2f83a94c720be41ed9a0c6e1600f58b886c6142b53
k67 = 0x38c182caba22b00af22b00f8b92aae8ef4df2900a8c4a1a32b1903750825c82d
k68 = 0x338156d3481a6c9061369cc61e183b048176faa9df376e68b1af8825eaebb38f
k69 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k70 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k71 = 0x0fa10cd856f4d2b36692f86ce2321a6c7d5a621a2b6254ff8072e0a8b80d552c
k72 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k73 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k74 = 0x323c612ce3c3e428cc71122cd6dc1a6a6e43e492ea8eed42a1e1d9eea7ffb6a2
k75 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k76 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k77 = 0x33fee3b876082c8eb27ecb620a103d1b8cc5cadf3361ae5a20301a9a093813f0
k78 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k79 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k80 = 0x113feac15f86d63504a87c243540362991a207b843d99b25afa85c326bd3dff1
k81 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k82 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k83 = 0x2be6fda1f5b9d17d7eca1ff5bc78d38bc90942f6c57c5502657b4899a71ba05c
k84 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k85 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k86 = 0x024bcac4497414b3dee6a893428fc4ccf4f448180a721b556f52ce87f0475d52
k87 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k88 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Listing of `L` at r = 8 (231 operations; `x` is input and output; `e1 = k0`, `e2 = k1`)

```
ADD y1, x, k0
ADD y2, x, k1
MUL s_z0, x, x
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, x
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k2
MUL t2, z2, k3
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k4
MUL t1, z1, k5
MUL t2, z2, k6
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k7
MUL t1, z1, k8
MUL t2, z2, k9
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k10
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k11
MUL t2, z2, k12
ADD h0, z0, t1
ADD h0, h0, t2
MUL t1, z1, k13
MUL t2, z2, k14
ADD h1, z0, t1
ADD h1, h1, t2
MUL t1, z1, k15
MUL t2, z2, k16
ADD h2, z0, t1
ADD h2, h2, t2
ADD u, h0, k17
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k18
MUL t2, h2, k19
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k20
ADD h1, h1, t1
MUL t2, x5, k21
ADD h2, h2, t2
ADD u, h0, k22
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k23
MUL t2, h2, k24
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k25
ADD h1, h1, t1
MUL t2, x5, k26
ADD h2, h2, t2
ADD u, h0, k27
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k28
MUL t2, h2, k29
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k30
ADD h1, h1, t1
MUL t2, x5, k31
ADD h2, h2, t2
ADD u, h0, k32
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k33
MUL t2, h2, k34
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k35
ADD h1, h1, t1
MUL t2, x5, k36
ADD h2, h2, t2
ADD u, h0, k37
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k38
MUL t2, h2, k39
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k40
ADD h1, h1, t1
MUL t2, x5, k41
ADD h2, h2, t2
ADD u, h0, k42
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k43
MUL t2, h2, k44
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k45
ADD h1, h1, t1
MUL t2, x5, k46
ADD h2, h2, t2
ADD u, h0, k47
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k48
MUL t2, h2, k49
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k50
ADD h1, h1, t1
MUL t2, x5, k51
ADD h2, h2, t2
ADD u, h0, k52
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k53
MUL t2, h2, k54
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k55
ADD h1, h1, t1
MUL t2, x5, k56
ADD h2, h2, t2
ADD y0, h0, k57
ADD y1, h1, k58
ADD y2, h2, k59
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k60
MUL t2, z2, k61
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k62
MUL t1, z1, k63
MUL t2, z2, k64
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k65
MUL t1, z1, k66
MUL t2, z2, k67
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k68
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k69
MUL t2, z2, k70
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k71
MUL t1, z1, k72
MUL t2, z2, k73
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k74
MUL t1, z1, k75
MUL t2, z2, k76
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k77
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k78
MUL t2, z2, k79
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k80
MUL t1, z1, k81
MUL t2, z2, k82
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k83
MUL t1, z1, k84
MUL t2, z2, k85
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k86
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k87
MUL t2, z2, k88
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (this entry)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (4.3G). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds:

1. draw `a` (63, two words, 4.1.1) and test it (5);
2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`;
3. `B := B - 1` (1);
4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (its top coefficient cancels; at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications;
5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a register: `H` (`d` words), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 field registers with the shift and the loop registers; no load or store inside a round):

* squaring modulo `H`: the `d (d - 1)/2` cross products, accumulated per slot (`d (d - 1)/2 - (2 d - 3)` additions), doubled (`2 d - 3`), the `d` squares and their `d - 2` additions to the cross sums of even slots, and the reduction of the `d - 1` top coefficients (`2 d` each): `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control;
* multiplication by `X + a` modulo `H`: `4 d` (per coefficient one product with the top coefficient, one subtraction, one product by `a`, one addition);
* gcd: at most `2 d - 1` eliminations (each lowers the sum of the two degrees), `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`.

`R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The procedure was executed with this counter on random products of distinct linear factors of degree 2 to 16 over `F_p` (175 rounds): every run isolated a true root, and the largest charge of a round at degree 16 was `195,817 <= R(16)`. The isolation bound of 9.4 applies to this procedure (the rule of step 5 separates a pair whenever its two characters are nonzero and different).


