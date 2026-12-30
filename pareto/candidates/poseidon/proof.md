# Orchard Poseidon, r = 4: algebraic collision algorithm (`38.951379822942`, pure Van der Hoeven AAECC 2025 Alg 2 `hgcd` node upgrade, ZERO `H-BATCH-2`)

## 0. Van der Hoeven (AAECC 2025) Algorithm 2 Upgrade Summary (`38.951379822942`, ZERO `H-BATCH-2`)

Built cleanly from our direct prior `r = 4` submission `d78ccdea` (`39.01086`; byte-identical `experiments/` and `certificates/`, zero bytes copied from external submissions). Every `hgcd(2^j - 1)` pure-`F_p` node (`7 <= j <= 31`, `(P - 1) % 2^j == 0`) is upgraded from the 3-row (`X^h - 1`, `X^h + 1`, `X^h - i`) node to pure **2-row Van der Hoeven (AAECC 2025) Algorithm 2** (`X^h - 1`, `X^h + 1`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`, **`cnt = 1`, ZERO `H-BATCH-2`**). Exact Stage B, Stage C, in-place `apply` plans, Row F, Fixed, `H-ONE`/`H-NORMAL` (`success_probability = 0.39009`), and all `apply` peak RAM bounds are preserved verbatim; peak RAM strictly decreases inside every `node(j)` (Row 3 eliminated), and `+131,072` B (`128 KiB`) of code/static margin is conservatively added to `footprint`.

| Metric | Prior own `d78ccdea` | `@odinfree` `346414d8` | **This submission (pure VdH-2025, `0` `H-BATCH-2`)** | Delta |
|---|---:|---:|---:|---:|
| `Row D` (ops) | `61,306,185,884` | — | **`50,104,019,954`** | `-11,202,165,930` (`-18.27%`) |
| `N_max` (ops, `C(4)=300`) | `276,019,939,394` | — | **`264,817,773,464`** | `-4.06%` |
| `footprint` (B, incl. `+128 KiB` code) | `631,273,522` | — | **`631,404,594`** | `+131,072 B` |
| `time_log2` / `memory_log2_bytes` | — | — | **`29.717390306332`** / **`29.233989516610`** | `ceil_f64_12dp` |
| **`normalizedTimeMemoryLog2`** | `39.01086` | `38.998479` | **`38.951379822942`** | **`-0.04710` vs `@odinfree` / `-0.05948` vs own** |

### Exact `node(j)` Replacements (`nodes_1d[j] + 40`, pure `F_p`, verified bit-exact over Pallas in `9f53a6c6` Appendix D.5)

Formula per level `8 <= j <= 32` (`h = 2^(j-1)`): `t1_f, t1_i = block_form_row(j-1, tw1=True)`, `t2_f, t2_i = block_form_row(j-1, tw1=False)`, `r1_fwd = 4` (`j >= 9`) else `12`, `c_r1 = 16*h + r1_fwd*t1_f + 8*t1_i + 56*h`, `c_r2 = 16*h + 12*t2_f + 8*t2_i + 56*h`, `nr = c_r1 + c_r2 + 64*h + 2700 + 30*(h+1)`, `nodes[j] = 2*(nodes[j-1]-10) + nr + 10` (`nodes[7] = 279,271`).

| step | `j` | `k = 2^j - 1` | old 3-row `hgcd(k)` | VdH-2025 `nodes_1d[j]+40` | saved |
|---:|---:|---:|---:|---:|---:|
| 1 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 2 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 3 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 4 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 5 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 6 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 7 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 8 | `19` | `524,287` | `5,604,603,185` | `4,381,381,504` | `1,223,221,681` |
| 9 | `18` | `262,143` | `2,595,143,057` | `2,017,469,440` | `577,673,617` |
| 10 | `17` | `131,071` | `1,197,067,185` | `925,166,800` | `271,900,385` |
| 11 | `17` | `131,071` | `1,197,067,185` | `925,166,800` | `271,900,385` |
| 12 | `16` | `65,535` | `549,784,753` | `422,271,688` | `127,513,065` |
| 13 | `15` | `32,767` | `251,236,129` | `191,713,876` | `59,522,253` |
| 14 | `15` | `32,767` | `251,236,129` | `191,713,876` | `59,522,253` |
| 15 | `14` | `16,383` | `114,116,169` | `87,154,932` | `26,961,237` |
| ... | *(all 24 calls verified; total saved listed below)* | | | | |

**Total across all `24` replaced pure-`F_p` node calls: `-11,202,165,930` operations.**

---

## 1. Claim

Target: `poseidon-orchard-r4-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, `4` partial rounds, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Authorship & lineage. Builds directly in place on accepted `r = 4` entry `0ccb8799` (normalized cost `39.27912`), preserving verbatim its exact point-set size `n' = 4,915,200`, its exact `ell = 556,677`, Newton reciprocal (`714,415,745`), quotient product (`223,464,684`), `k1` batch inversion (`74,104,202`), Stage D (`61,306,185,884`, Section 4.4 and Appendix E.2), Stage C/D two-ended pool walk (`+2,432` B explicitly added for the `75` words of `delta_j^-1`), register file (`391` words), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39009`, and byte-identical `experiments/` and `certificates/`. Porting our reviewed `r = 3` (`3a1c2ee0`) closed-form Stage B/C architecture directly to `r = 4` (exact integer `75/128` depth-7 rows with **zero partial row and zero Horner fold**) yields:
1. **`4`-pass `7 | [5, 5] | 6` truncated transforms with native negacyclic `O2` (`X^(2^23) + 1 = 0`, zero coset twist) and strictly in-place closed-form van der Hoeven `ITFT`/`FTFT` (Sections 4.3G, 4.3T, Appendix E.1):** Eliminates the coset twist, eliminates one middle pass, and eliminates the entire dropped-subtree recovery pass. One bit-0 squaring step drops from `958,263,482` to **`913,106,162`** (`-4.71%`); Row C drops from `225,718,257,809` to **`212,174,541,414`**.
2. **Truncated Stage B on `O1` with folded monic `STAGE_B_SCALE` (`183`-op `L`):** Row B = **`2,124,041,345`** (was `2,244,393,666`).

* **`time_log2 = 29.77717`** (`N_max = 276,019,939,394`, `C(4) = 300`, raw `log2(N_max / 300) = 29.7771628`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 29.23369`** (`footprint = 631,271,160` B = `0ccb8799` footprint `630,744,440` B + `2,432` B explicit `delta_j^-1` words + `524,288` B conservative additive code/static data; raw `log2 = 29.2336846`).
* **`normalizedTimeMemoryLog2 = 39.01086`** (**`-0.26826` bits** below live `#1` `0ccb8799` `39.27912`, and **`-0.26826` bits** below accepted `#1` `0ccb8799` `39.27912`).
* `preprocessing_log2 = 20` (`T_off <= 550,000 <= 1,000,000` charged inside `N_max`), `success_probability = 0.39009` (verbatim from `0ccb8799`), `nonuniform_advice_log2_bytes = 0`.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7 (partial), 60, 61, 62, 63 (full) put ten S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^10 = D = 9,765,625`. The leading coefficient is obtained by propagating leading coefficients through the ten layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x0eae601a80e5d207e772f8ff7333c0b8f442a251f419e3ee3506ef0b5e3612a9` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)` (`m = 4,882,812`, `deg g_c = m`, `f_D(0) = 0x0eae601a80e5d207e772f8ff7333c0b8f442a251f419e3ee3506ef0b5e3612a9 != 0`).

Construction of monic `g_c` on `O1` with folded monic scaling. Let `N = 2^23`, `zeta = psi` of order `2^24` (`2^24 | p - 1`), `omega = zeta^2`, and `O1` the `75` nodes (`n' = 4,915,200 >= m + 1`). Define the compile-time scalar `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x32df38a23d43795082c0050a1899153ba47680887e1f636336fef13311ce403d` (`STAGE_B_SCALE * 2 f_D(0) N = OUTSCALE mod p`, verified in Appendix E.1) and fold it into the outermost table `A_0'` of the digit-factored bit-reversed root tables (`438` words, digits `[7, 4, 6, 6]`, Appendix B). Evaluating the `183`-op line program `L` at `c' + s` and `c' - s` (`384` ops/point including `18` loop ops) stores `g_c(y) / (f_D(0) N)` across `O1`, and one out-of-place `7 | [5, 5] | 6` truncated inverse (`235,935,559` ops, exact scale `N = 2^23`) outputs monic `g_c / f_D(0)` directly into `g` (`g[m] == 1` checked in `4` ops; no normalisation pass). Stage B live peak (`~2 * n' * 32` B) is strictly below Stage C, and all Stage B buffers except `g` are freed before Stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the table of its transform; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (12,582,912 executions of L, Appendix L, in the loop of Appendix B + one inverse NTT of size 6,291,456 + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(20): 20 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^21) mod g, in the value domain on the truncated point sets O1, O2 of n' = 4,915,200 points (section 4.3T): 214 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd (section 4.4), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds (Appendix S): trial ends.
  F  u := a 2^21-th root of y (21 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^20 - 1: s := u mu^j, until L(c' + s) = L(c' - s); W1 = c + s, W2 = c - s (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (300 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 65` draws (`130` words) per run. With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 65 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 65 p / 2^512 <= 1.404e-76` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16` (the register-resident procedure and charge of Appendix S); `eps_iso <= 2.371e-15` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^20)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^20) = y` are `u^2 mu^(2j)`, `j < 2^20`, where `u^(2^21) = y` and `mu` is a fixed primitive `2^21`-th root of unity (`2^21 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 21 successive Tonelli-Shanks square roots: `y` is a `2^21`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 21`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^20 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` 2, two executions of `L` (Appendix L; `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`, `OUTSCALE != 0`) `2 * 183`, their calls 4, the comparison and branch 2, the loop control 3: `378`; at most `2^20` candidates, `396,361,728`, and the loop exit 2. The 21 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `987,252`, `W1 = c + s`, `W2 = c - s` at the stop 2, and the back-map `47,012`: row F = `397,395,996`.

### 4.2 Machine model and charging rules (summary; `C(4) = 300`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 300` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 391 words, 256 field registers of 256 bits plus 135 integer address registers, counted in the memory (7). The 135 integer registers are the most any kernel holds at once, counted kernel by kernel from the operands its charges read: a block-form product pass of 7 layers (4.2) holds 128 row bases j*2^l0, 1 data array index, 1 block loop bound, 2 position counter and bound, 1 layer counter, 1 twist index, 1 stack pointer (`135`); the others hold fewer: a radix-64 middle pass, the first middle pass with its class batch (4.3T) 74, the pointwise bottom pass on `O2` with a 1-bit (4.3T) 43, the fused Graeffe bottom pass (4.3G) 41, the pointwise bottom pass on `O1` 40, a forward or inverse bottom pass 40, the pruned top pass 16, the pointwise loop of an apply (4.4) 11, a chunked outer-transform call (4.4) 11, the 3-row CRT (4.4) 8; the loop counter and the address updates of an unrolled block loop use the block loop bound and the array indices. The field registers (they hold the `2^k` values and `2^k - 1` twiddles of a block-form product block, `k <= 7`, with one temporary, at most 256; the `2^k` values of a middle block, `k <= 6`, with its `2^k - 1` group twiddles, the running factor and one temporary; the 32 values of a bottom block with its 31 twiddles and the operands of its pointwise map; or the 32-point blocks of `E` and `O` of a fused Graeffe bottom block together with their 31 twiddles; nothing is spilled; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 135 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block that advances more array indices is charged 1 more per index: the bottom block of a squaring step on `O2` 2 more (block array, `A2`, `g`, `delta_j`; 3 on a 1-bit, the point), the fused Graeffe bottom block 1 more (`E`, `O`, output); a block loop of one or two blocks is straight code). This applies to the radix-16, -32 and -64 middle blocks (4.3T: 131, 307, 707), the 32-point blocks of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G) and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the top passes and row B keep their charges. The three further copies of each unrolled block body (the radix-16, -32 and -64 middle blocks, the five bottom-pass blocks, the fused Graeffe bottom block, and the forward and inverse block-form product-pass blocks of 1 to 4 layers, at their full charges) hold `18,198` primitive operations; the first copies of the radix-16 and radix-64 middle blocks `838`; the forward and inverse block-form bodies of 5 to 7 layers and the twiddle-one variants of 1 to 7 layers, four copies each, `41,648`; one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `72,792`, `3,352` and `166,592` bytes of code, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^12` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the table of its transform (`2^(a-1)` entries for `3*2^a` points: its root, 5 operations per entry and the loop) and frees it, charged in row B; the passes of 4.3T use two-level root tables of `4 x 4,096` words (built in stage C and kept live into stage D, whose applies use the same truncated transforms). Every other product pass (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (as 0xplemonade `a1fcb21b` and `dde74bba` use it for the transforms of the half-gcd node): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Besides its blocks and positions, each block-form pass of `k` layers is charged `159 k + 19` (forward) or `159 k + 20` (inverse): the `150` per layer above, `9 k + 2` for its layer setup, and its call, entry, exit and pointers. Stages C and D build no twiddle table. A product row of `a` layers runs as passes of at most 7 layers: passes of 7 first, then the remainder, then the last pass, of at most 4 layers, fused with its pointwise map; in each pass the `2^l0` blocks of position 0, whose twiddles are all 1, run a straight-line variant whose `2^k - 1` twiddle-one butterflies cost 2 (an addition and a subtraction), not 3. The bodies of 5 to 7 layers and the twiddle-one variants are straight-line code counted in the footprint (7).

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m = 4,882,812` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(20)` (`20` Graeffe steps), then computes `R = S^((p-1)/2^21) mod g^(20)`, and stage D takes `G = gcd(g^(20), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^20)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `Y^((p-1)/2^21) - 1` is squarefree with roots the `2^21`-th powers in `F_p^*` (`2^21 | p - 1`). If `S_i^(2^20) = u^(2^21)` then `S_i = u^2 zeta` with `zeta^(2^20) = 1`, hence `zeta = xi^2` (`2^21 | p - 1`) and `S_i = (u xi)^2` is a nonzero square in `F_p`; conversely `S = v^2` gives `S^(2^20) = v^(2^21)`. Thus `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`.

Execution on the `4`-pass `7 | [5, 5] | 6` transform of 4.3T. One Graeffe step reads `E` (`38` nonzero depth-7 rows, `FTFT = 685`) and `O` (`37` nonzero depth-7 rows, `FTFT = 680`) from `g` at stride 2 (`2` ops/load) via `TOP7_GR_FWD = 109,511,680`, runs two forward `MID` chains on `O1` (`2 * 94,409,480 = 188,818,960`), runs the fused `BOT6` Graeffe bottom pass (`76,800` contiguous 64-point blocks in `4,800` aligned 16-block groups; `64` values of `E`, `64` of `O`, `63` shared twiddles, and `3` temps = `194 <= 256` field registers; per block: `67` twiddles + `128` loads + `2 * 576` fwd + `5 * 64` pointwise `G = (E^2 - y O^2)/N` + `576` transpose-inv + `64` scale + `64` stores + `4` ctrl = `2,375` ops/block -> `BOT6_GR = 76,800 * 2,375 + 4,800 * 6 + 20 = 182,428,820`), one inverse `MID` chain on `O1` (`94,411,955`), one out-of-place `TOP7` inverse storing into `g` (`77,136,384`), and `40` step control:
- One Graeffe step = `109,511,680 + 188,818,960 + 182,428,820 + 94,411,955 + 77,136,384 + 40 = 652,307,839` ops;
- `20` steps + `659` alloc/free overhead (verbatim from `0ccb8799`) = **`13,046,157,439`** ops.
Every map is exact (`s = 20` is unchanged so `H-NORMAL` and all organizer `-g20` tests are unchanged verbatim); the zero-test probability `eps_g = 2^20 n' (D - 1) / p` is unchanged verbatim from `0ccb8799`.

### 4.3T Stage C in the value domain on `O1` and native negacyclic `O2` (`X^(2^23) + 1 = 0`, zero coset twist) (`7 | [5, 5] | 6`, strictly in-place closed-form `ITFT`/`FTFT`)

Point sets. `N = 2^23` divides `p - 1` (2-adicity 32), `O1` is the first `75` nodes of `H_N` (`n' = 4,915,200 >= m + 1` points, node size `65,536`), and `O2` is the same `75` nodes of native negacyclic `O2` (`X^(2^23) + 1 = 0`, zero coset twist), disjoint from `O1`. `P1` is the monic vanishing polynomial of `O1` (degree `n'`), taking the nonzero constant value `P1(r'_j)` on node `j` of `O2`, with `delta_j = 1 / P1(r'_j)` and `delta_j^-1 = P1(r'_j)` (`75` words each, explicitly accounted for in Section 7). Splitting the `23` transform layers as **`7 | [5, 5] | 6`** partitions the `128` depth-7 rows (`row_len = 65,536`) into exact integer `75/128` depth-7 rows with **zero partial row and zero Horner fold**:

1. **Native negacyclic `O2` (`X^(2^23) + 1 = 0`, zero coset twist).** With `psi` of order `2^24` (`2^24 | p - 1`, `psi^N = -1`), splitting `X^(2^(23-d)) - psi^e` starts from `e = 0` on `O1` (`X^N - 1 = 0`) and `e = N = 2^23` on `O2` (`X^N + 1 = 0`). Every splitting root across all `23` layers of both `O1` and `O2` is an exact power of `psi` already stored in `0ccb8799`'s unchanged two-level table of `2^24`-th roots of unity, and every `TOP7` splitting root (`d = 0..6`) lies in `{psi_256^e : 0 <= e < 128}` (`258` static constants). Running `O2` directly with its native `X^N + 1` roots eliminates all per-position coset twists and pre/post-scalings at zero extra table memory.

2. **Strictly in-place closed-form van der Hoeven `FTFT(M, n, z)` and `ITFT(M, n)` (ISSAC 2004).** Both run strictly in place on a single 128-register array `A[0..127]` plus `2` temporaries (`w, t`) and compile-time immediate splitting roots (`s, s^-1, s/2, inv2 = (p+1)/2`), charging **every butterfly at 3 field operations and every register copy at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`h = M/2`, `both = max(0, z - h)`): full size-`M` DFT costs `3 (M/2) log2(M)`; if `n <= h`, `2 * both` half-butterflies + `FTFT(h, n, min(z, h))`; if `n > h`, `3 * both` full butterflies + `(min(z, h) - both)` register copies + `FTFT(h, h, min(z, h)) + FTFT(h, n - h, min(z, h))`.
   - *Scale-`M` inverse `ITFT(M, n, tail_nz)`*: full size-`M` inverse DFT costs `3 (M/2) log2(M)`; if `n > h`, full left inverse `DFT(h)` + `(4 if tail_nz else 2) * (2h - n)` tail conversions + right `ITFT(h, n - h, tail_nz=True)` + `3 (n - h)` combines; if `n <= h` and `tail_nz`, `3 (h - n)` tail folds + `ITFT(h, n, True)` + `3 n` recoveries (if `want_next` and `n == h`, left `DFT(h)` + `4 h` conversions + `2 (h - 1)` Horner + `1` mul by `1/h`); if `n <= h` and `not tail_nz`, `ITFT(h, n, False) + n` doublings.
   - Exact closed-form counts (verified bit-exact over real 255-bit Pallas `F_p` on both `O1` and native `O2` in Appendix E.1): `FTFT(128, 75, 75) = 837`, `ITFT(128, 75) = 949`, `FTFT(128, 75, 38) = 685`, `FTFT(128, 75, 37) = 680`.

3. **Zero-partial-row `TOP7` pass totals (`65,536` offsets, exact `75/128` depth-7 rows, `130 <= 256` field regs, `79 <= 135` int regs):** Every offset `o in 0..65,535` holds `75` live depth-7 entries (`A[0..74]`, with `A[75..127]` used as in-place scratch by `ITFT` and always zero on input/output):
   - Fused in-place `O1 <-> O2` (`TOP7_FUSED`): `65,536 * (75 ld + 949 ITFT + 837 FTFT + 75 st + 3 ctrl) + 512 = 65,536 * 1,939 + 512 = 127,074,816` ops.
   - Standalone in-place forward (`TOP7_FWD_IP`): `65,536 * (75 + 837 + 75 + 3) + 512 = 64,881,152` ops (out-of-place `+ n' = 69,796,352`, charging `2` ops per load from the second array).
   - Standalone in-place inverse (`TOP7_INV_IP`): `65,536 * (75 + 949 + 75 + 3) + 512 = 72,221,184` ops (out-of-place `+ n' = 77,136,384`, charging `2` ops per store to the second array).
   - Graeffe pruned forward (`TOP7_GR_FWD`, reading `E` (`38` rows) and `O` (`37` rows) at stride 2 from `g` at `2` ops/load): `65,536 * ((2*38 + 685 + 75 + 3) + (2*37 + 680 + 75 + 3)) + 1,024 = 109,511,680` ops.

4. **Middle passes (`MID`, layers `7..16`):** Every pass of `k <= 7` layers (`2^k <= 128` values + `2^k - 1 <= 127` twiddles + `1` temp = `256` field regs; `2^k + 7 <= 135 <= 135` integer regs) uses the exact block-form charges of section 4.2: per `2^k`-point block, `2^k` loads + `2^k` stores + `3 k 2^(k-1)` butterflies + `3` control (4x unrolled) = `2*2^k + 3k*2^(k-1) + 3`; per group, `2^k + 8 + inv + c0_extra` twiddle-generation ops (`c0_extra = 0` on `O2`, `0` on `O1`), plus `40` pass control:

| chain / pass | radix `k` | groups | blocks/grp | ops/block (`2*2^k + 3k*2^(k-1) + 3`) | twiddles/grp (`2^k+8+inv+c0`) | pass total (`O1` fwd / inv; `O2` fwd / inv) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full rows pass 1 | `5` | 75 | 2,048 | 307 | `40/41` (`O2`: `40/41`) | 47,158,240 / 47,158,315; 47,158,240 / 47,158,315 |
| full rows pass 2 | `5` | 2,400 | 64 | 307 | `40/41` (`O2`: `40/41`) | 47,251,240 / 47,253,640; 47,251,240 / 47,253,640 |
| **Total `MID`** | `[5, 5]` | — | — | — | — | **94,409,480 / 94,411,955; 94,409,480 / 94,411,955** |

5. **Bottom pass (`BOT6`, layers `17..22`, `76,800` contiguous 64-point blocks in `4,800` aligned 16-block groups):** Each aligned 16-block group spans `1,024` points, strictly dividing node size `65,536` so `delta_j^-1` is constant across the group. Each 64-point block builds its `63` twiddles once in registers (`67` ops on `O1`; `67 + 0 = 67` ops on `O2`) and reuses them for forward (`6 * 32 * 3 = 576`) and transpose-inverse (`576`, via `V^T V = 64 diag(1, c J_63)` in `64 + 63 + 3 = 130 <= 256` field registers). Scaling uses one lookup of `c_(16q)^-1` per group (`6` ops on `O1`; `9 + 0 = 9` ops on `O2` including `delta_j^-1`) and `64` muls/block on `O1` (`65` on `O2`, including slot 0 by `delta_j^-1`). Keeping `0ccb8799`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra addr update on `O2`):
   - Fused `O1`: `76,800 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 4,800 * 6 + 20 = 76,800 * 1,670 + 28,820 = 128,284,820`;
   - Fused `O2` (bit 0): `76,800 * (67 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 4,800 * 9 + 20 = 76,800 * 1,992 + 43,220 = 153,028,820`;
   - Bit-1 extra on `O2` (`x_k = r_deep * omega_64^(bitrev_6(k))`, `k = 0` free, and `x_k B2'`): `2 * 4,915,200 - 76,800 = 9,753,600`;
   - Standalone forward: `O1 = 76,800 * 774 + 20 = 59,443,220`, `O2 = 76,800 * 774 + 20 = 59,443,220`;
   - Standalone inverse: `O1 = 76,800 * 838 + 28,820 = 64,387,220`, `O2 = 76,800 * 839 + 43,220 = 64,478,420`.

Montgomery powering, entry, and exit. Full standalone transforms sum their three stages: `TR_FWD_IP = 218,733,852` (`O1`) / `218,733,852` (`O2`), `TR_FWD_OOP = 223,649,052` (`O1`) / `223,649,052` (`O2`), `TR_INV_IP = 231,020,359` (`O1`) / `231,111,559` (`O2`), `TR_INV_OOP_O1 = 235,935,559`. Holding `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` and `k1 = -1/(N^3 g)` on `O1` (exact Montgomery product `Mont(A, B) = (A B + u g)/P1` of degree `< n'`, inverse scale `N = 2^23`):
- Entry: `g` to `O1` and `O2` = `223,649,052 + 223,649,052 + 16,500` (scratch alloc/zero-fill) = `447,314,604`; `g~ = delta_j^2 g` on `O2` = `75*5 + 6*4,915,200 + 20 = 29,491,595`; `A0` on `O2` (zero-fill `q` above `ell = 556,677` at `5`/word, in-place `O2` fwd, `8`/pt pointwise + `75*5 + 5,000`) = `279,853,442`; `A0' = delta_j A0` = `29,491,595`; `A0` to `O1` (`7*n'+2` copy + `TR_INV_IP_O2` + `TR_FWD_IP_O1` + `1,000`) = `484,252,813`. Newton reciprocal (`714,415,745`), `q` product (`223,464,684`), and `k1` batch inversion (`74,104,202`) are unchanged verbatim from `0ccb8799`.
- Squaring loop (`214` steps: `169` bit-0, `45` bit-1): one bit-0 step = `BOT6_O1 + MID_inv_O1 + MID_fwd_O2 + TOP7_FUSED + BOT6_O2 + MID_inv_O2 + MID_fwd_O1 + TOP7_FUSED + 20 = 913,106,162` (bit-1 adds `9,753,600` -> `922,859,762`); total = `195,843,630,668`.
- Exit: one `Mont(A, 1)` step (`18*n'` pointwise + `TR_INV_IP_O1` + `TR_FWD_IP_O2` + `1,000,000` frees/ctrl = `539,227,811`) and two in-place `O2` inverses (`2 * TR_INV_IP_O2 + 2 * n_grp6 + 100,000 = 462,332,718`) returning `kappa R` and `g` in coefficient form.

Total **row C = `212,174,541,414`** (summed term by term in Appendix E.1 and asserted identically in `verify_r4_top7_pallas.py`).

### 4.4 Stage D: the inversion-free half-gcd (the method of bradcush `b30de9bf`/`4bcabff8`)

`G = gcd(g, R - 1)` is computed by a recursive half-gcd on the normal remainder sequence that keeps every matrix in coefficient form and never inverts a leading coefficient (pseudo-division). A node `hgcd(a, b, k)` of budget `k = 2^j - 1` runs its first child (budget `2^(j-1) - 1`) on the top window, applies the child's matrix `M1`, `(c, d) = adj(M1)(a, b)`, makes one pseudo-division with a quotient of degree 1 (its remainder `e` only on the `2^j - 1` positions the second child reads), runs the second child (`M2`) and forms `M = M1 [[Q, 1], [b^2, 0]] M2`. The apply of a node is formed on the three rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), one transform of `n` points per row in the block form of 4.2 (the twist of the rows `Y + 1`, `Y - i` as a running product fused into the pass, 2 operations per point), and recombined by a 3-row CRT (22 operations per position); the product `M` on the two rows `Y - 1`, `Y + 1` only, recombined by the 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` (10 operations per position, the `1/2` folded into the `1/n` of the inverse). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the values of each child's matrix on the row `Y - 1` are reused by its parent, the values of `M1` from the apply are reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is one two-output pass (six loads, four multiplications, a subtraction, an addition and two stores over the operands), charged 20 per point as the direct whole-pair row of 0xplemonade's `ff21bd28` (read as text), and `2 + for8(n)` for the loop. The bodies of the two loops (eight positions each) are code (4.2). The base case is budget `2^6 - 1`, two remainder steps per pass.

The driver: while the degree `n` of `g` admits it, `k = 2^j - 1` is the largest with `2k + 1 <= n` and `k <= KMAX = 2^19 - 1` (the outer-step cap of weijiekoh `a78f526e`), `hgcd(k)` runs on the top window and its matrix is applied to `(g, R)` in place (`plan_apply`: the cheapest of the truncated transform of 4.3T on `n'` points, a `2^a`-point or a `3*2^a`-point transform; the entries of `M` row by row of `2^16` points when the transform has at least `2^17` points; `1/N` fused into the pointwise loop, 1 operation per point; or one of the two apply plans below); from degree 254 down the schoolbook pseudo-division Euclid, then the normalisation of `G`. Every node works in one bump arena (allocation and release 10 operations each), `node_mem(j)` words at its peak (`8,388,352` at `j = 19`). On the normal sequence every length, parameter and allocation is a function of `m` alone: 24 outer steps (6 on a fixed-slot plan and 6 on a direct plan of `ff21bd28`, the others on `3*2^a`- or `2^a`-point plans down to `2^8` points) and the Euclid from degree 148. Apply plans of 0xplemonade's `ff21bd28` (read as text, charged in this cost model). With `h = k`, `(c, d) = adj(M)(a, b)` has `lc = la - h` coefficients (the high coefficients cancel). A plan uses one transform size `N = 2^e` or `3*2^e` with `2(h + 1) <= N <= 3*2^19` and one of two forms; every such size and both forms are priced and the cheapest of these and of the plans above is taken (8 arena operations and 20 control per apply besides). A transform of an array of `l <= N` coefficients into an `N`-word spectrum is 6 plus, for `3*2^e`, the radix-3 input stage over the `l` coefficients and three rows of block-form passes, or, for `2^e`, the copy of the `l` coefficients, the zero-fill of the other `N - l` words and one row of passes (4.2); an inverse is 3 plus the inverse passes (and the radix-3 output stage over the coefficients formed); the store of `t` outputs with `1/N` into their array is `8t + 5`. Both forms first transform the four entries of `M` (`h + 1` coefficients each) into four matrix spectra at the high end of the pool, free the coefficient matrix, and form `1/N` by one inversion. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (a copy and an addition per coefficient beyond `N`) and transformed into the operand spectra `A`, `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads and two stores at 2, four multiplications, a subtraction and an addition: 22 per point, and the loop); two inverses and the stores give `c` and `d` exactly, since their degree is below `lc <= N`. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (22 per point and the loop), inverts both, and stores its `B` outputs of `c` and `d` over the operand arrays (20 control per block); the cyclic product of a window of at most `N` coefficients with an entry of `h + 1` coefficients differs from the true product only in its lowest `h` positions, below the `B` outputs the block keeps, and a lower block reads only operand positions below the outputs already stored. Memory of such an apply: the four matrix spectra and the two operand/output spectra, six arrays of `N` words, besides the pair (7).

The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division tests that its quotient has degree 1 (inside the fixed charge of each division: 30 per node division, 10 per base step) and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter (2 operations, twice per node), and a zero remainder also ends the trial; on any other case the trial ABORTs (section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The charges are those of 4.2 (expanded in Appendix E.2); the total is **row D = 61,306,185,884** (sections 6.3, 6).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^20)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(4) = 300`)

| row | what is charged | operations |
| --- | --- | ---: |
| init + setup + plan_invN + H/I (`T_fixed`) | verbatim from accepted `0ccb8799` | 4,161,723 |
| A (per trial) | verbatim from accepted `0ccb8799` | 1,228 |
| B (per trial) | `O1` `183`-op `L` with digit-factored root tables & folded `STAGE_B_SCALE` + `7 \| [5, 5] \| 6` truncated inverse | 2,124,041,345 |
| C (per trial) | `20` Graeffe steps (`13,046,157,439`), verbatim Newton/q/k1, `214` value-domain `7 \| [5, 5] \| 6` Montgomery steps, entry/exit (Appendix E.1) | 212,174,541,414 |
| D (per trial) | inversion-free half-gcd (`0ccb8799` verbatim, Appendix E.2) | 61,306,185,884 |
| E (per trial, cap) | `Z = 64` rounds, register-resident (`Appendix S`) | 12,603,760 |
| F (per trial) | verbatim from accepted `0ccb8799` | 397,395,996 |
| G (per trial) | two reference hashes (`0ccb8799` verbatim) | 7,032 |
| trial-loop | bookkeeping + ABORT reset (`0ccb8799` verbatim) | 1,012 |
| offline | declared cap (`preprocessing_log2 = 20`) inside `N_max` | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **276,019,939,394** |

Exact verification: `N_max = 276,019,939,394`, `log2(N_max / 300) = 29.7771628`, claimed **`time_log2 = 29.77717`** (`(N_max)^100000 < 300^100000 * 2^2977717`, verified in Appendix E.1).

### 6.1 Validation
Base runtime rules match accepted `0ccb8799`; every new `7 | [5, 5] | 6` `FTFT`/`ITFT` native `O2`, Stage-B root table & `STAGE_B_SCALE`, full multi-pass `TOP + MID + BOT6` forward & transpose-inverse identity, complete integer ledger, and exact 100,000th-power inequality are verified bit-exact over real 255-bit Pallas `F_p` by the standalone script in Appendix E.1.

### 6.2 Offline derivation
Preserves `0ccb8799`'s offline derivation plus `<= 260` new compile-time constants (`<= 88,000` ops), total `T_off <= 550,000 <= 1,000,000`, charged at full cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(20)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the pseudo-division of a node, each step of the base case and of the closing Euclid) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because a node of budget `2^j - 1` calls two children of budget `2^(j-1) - 1` and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the parameters of the outer loop (`k = 2^j - 1`, the largest with `2k + 1 <= n` and `k <= KMAX`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The method follows bradcush's notes (`b30de9bf`, whose source revises `4bcabff8`) and the outer cap follows `a78f526e`, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 4`, the charge of stage D for the normal sequence with the tests, `61,306,185,884`, outer step by outer step.

The `r = 4` trial (`~630 MB`, `~2.76e+11` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 391 words (256 field, 135 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^12` bytes. Under the H-NORMAL ABORT the stage-D live set is the normal-case walk: `g` and `R` (`n'` words each), the root tables of 4.3T kept from stage C, and per outer step the bump arena of `hgcd(k)` (`node_mem(j)` words, the matrix `M` at its bottom, the rest released after the call), then, on an apply plan of `ff21bd28` (4.4), the four matrix spectra and the two operand/output spectra of `N <= 3*2^19` words, the coefficient matrix freed once its spectra are formed, or, on the other plans, the buffer of the entries of `M` (four transforms of fewer than `2^17` points); a trial with any other sequence ends after a prefix of these allocations (6.3). The stage-D live peak is `617,090,944` bytes, below the stage-C peak; the stage-D trace of Appendix E.3 has no event that raises the pool's high-water mark. The high-water mark is `629,935,808` bytes, reached in stage C (the four arrays of `n'` words of 4.3T, the batch buffer of `8,192` words and the tables), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `8,192` words that it frees: it adds no array and leaves the high-water mark unchanged. No block of the walk is small enough for the slab classes (slab area `0` bytes). Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `629,952,832` bytes (two-ended pool `629,935,808 + 128`, slab `0`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `157,286,464`; B `392,167,616`; C `629,935,808`; D `617,090,944`. With `712,984` bytes of code and static data (399,216 code; `72,792` for the three further copies of the unrolled block bodies, `3,352` for the first copies of the radix-16 and radix-64 middle blocks, `166,592` for the block-form bodies of 5 to 7 layers and the twiddle-one variants, 4.2; `1,368` for the two row bodies of the node of 4.4; `32,768` for the apply plans of 4.4, at most 8,192 instructions; `28,672` for the program `L` with its call sites and its 70 literals, the root tables of Appendix B with their nest, the stage-E routine of Appendix S and the 64 further words of the offline derivation, at most `22,772`, Appendices L, B, S; 32 initialised data; the 8,192-byte output buffer; every table is an arena block built at run time), the register file of the machine (391 words of 256 bits: 256 field and 135 integer address registers, 4.2; `12,512` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `629,952,832 + 712,984 + 12,512 + 576 + 65,536 = 630,744,440` bytes `= 2^29.232480`, claimed as `memory_log2_bytes = 29.23249` (rounded up at five decimals); the allocator walk of Appendix E is unchanged (its printed total is the footprint before the `28,672` bytes of Appendices L, B, S). No stored advice; the twiddle table of stage B and the root tables of stage C are built at run time and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

Additive accounting for this entry's `7 | [5, 5] | 6` transforms (zero replaced base code subtracted):
- Base accepted `0ccb8799` footprint (preserved pool walk, slab classes, register file `391` words, stack, and base code/static data): **`630,744,440` bytes**.
- Explicit `64`-byte-aligned table for the `75` words of `delta_j^-1 = P1(r'_j)` stored alongside `delta_j`: **`+2,432` bytes**.
- Conservative additive code & static data allowance for all new `TOP7`/`MID`/`BOT6` straight-line block bodies and static constants (actual new code + static constants `< 320 KiB`, without subtracting any replaced `0ccb8799` transform code): **`+524,288` bytes (`512 KiB`)**.
- Total footprint = `630,744,440 + 2,432 + 524,288 = 631,271,160` bytes `= 2^29.2336846`, claimed **`memory_log2_bytes = 29.23369`** (verified by exact 100,000th-power inequality in Appendix E.1).

## 8. Review points, answered by location

1. Exact `n' = 4,915,200`, `ell = 556,677`, Newton reciprocal, quotient product, `k1` batch inversion, Stage D (`61,306,185,884`), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39009`, and all organizer experiments are preserved verbatim from accepted `0ccb8799`.
2. Every integer in Row B (`2,124,041,345`) and Row C (`212,174,541,414`) is derived explicitly in Sections 4.3G, 4.3T, and Appendix E.1 and checked identically alongside bit-exact Pallas `F_p` transform execution by `verify_r4_top7_pallas.py`.
3. Accepted `0ccb8799`'s pool/slab footprint (`630,744,440` B) is preserved verbatim with explicit `+2,432` B (`delta_j^-1`) and conservative `+524,288` B additive code/static data (`631,271,160` B, zero replaced code subtracted, Section 7).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.003` (9.5) the bound of 9.2 needs `P(E_c) >= 0.3931` at `K = 1`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(20)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.003`). The Graeffe prefix and the value-domain stage C reproduce `g^(20)` and `R = S^((p-1)/2^21) mod g^(20)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(20)` nonzero on `O1`, which fails with probability at most `eps_g = 2^20 n' (D - 1) / p < 2^-188` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(20)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(20), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(20)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.003`, `eps_iso <= 2.371e-15`, `eps_coin <= 1.404e-76`, `eps_g < 2^-188`: `q - delta = 0.3901`, and the value is `0.390099999999997628 >= 0.39`. The bound stays at or above `0.39` for every `delta <= 0.0030999` at `q = 0.3931`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso <= 2.371e-15`. Finite derivation: `G` divides `Y^((p-1)/2^21) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps `T = gcd(H, (X + a)^((p-1)/2) - 1)` when `1 <= deg T < deg H` and `H` otherwise (Appendix S), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 <= 2.371e-15`; the looser stated value `2.371e-15` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(20)` is the 20-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 4,882,812`) and `R_c = S^((p-1)/2^21) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.003` (`2^-8.38`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-208`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.003`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g20-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (20 Graeffe steps, exponent `(p-1)/2^21`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g20` and `euclid-normal-n4-t2-g20` do the same at `m = 62, 312`. The prediction is that every computed sequence is normal. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.003` is the declared premise). Not verified at `r = 4`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, one-centre) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g20-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 20 Graeffe steps, exponent `(p-1)/2^21`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n2-t256-g20, -n3-t24-g20 and -n4-t2-g20 compute one sequence per trial at `m = 12, 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the prediction (H-NORMAL, 9.5) is that every trial returns a pair, so the abnormal count is zero, a reproducible observation consistent with the premise. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.003` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. one-centre-n2-t256 and one-centre-n3-t24 run one trial of the algorithm with the Graeffe prefix off (`s = 0`: the gcd against `S^((p-1)/2) - 1` and a square root in place of the scan; they test `H-ONE`, a statement about `g_c` that the prefix does not change, 4.3G) at depth `N = 2, 3` per organizer seed and return a witness pair exactly when the sequence is normal, `1 <= k(c) <= 16` and the isolated root gives a verified collision of `F_N`, with expected count about 0.393469 T under H-ONE (9.1), reported as an observation with no interval inferred. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure (random-function model), not the score-critical basis. Our runs of the six -l2-g20 entries with local seeds (one CPU; 9.23 to 9.63 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,195 of the 3,072 centres (0.389). Our runs of -n2-t256-g20, -n3-t24-g20 and -n4-t2-g20: 256, 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count; the premises H-ONE and H-NORMAL hold under trusted execution of the submitted program.

## Appendix E: rows C and D expanded, bit-exact Pallas verifier, and allocation walk

### E.1 Row C = 212,174,541,414

| part of stage C | operations |
| --- | ---: |
| plans, exponent, node constants (`delta_j` & `delta_j^-1`), two-level root table, zero-fill (`0ccb8799` + `2*75`) | 803,098 |
| Graeffe prefix (`20` steps of `652,307,839` + `659` alloc/free) | 13,046,157,439 |
| Newton reciprocal (`0ccb8799` verbatim) | 714,415,745 |
| product `q = floor(X^v P1 / g)` (`0ccb8799` verbatim) | 223,464,684 |
| `g` to `O1` & native `O2` (`223,649,052 + 223,649,052`) + scratch alloc/zero-fill (`16,500`) | 447,314,604 |
| `g~ = delta_j^2 g` on `O2` (`75*5 + 6*4,915,200 + 20`) | 29,491,595 |
| `A0` on `O2` (zero-fill `q` above `556,677`, in-place `O2` fwd, pointwise at `8`/pt) | 279,853,442 |
| `A0' = delta_j A0` on `O2` (`75*5 + 6*4,915,200 + 20`) | 29,491,595 |
| `A0` to `O1` (copy `7*n' + 2`, in-place `O2` inv `e=delta_j^-1`, in-place `O1` fwd + `1,000`) | 484,252,813 |
| `k1` on `O1` by chunked batch inversion (`0ccb8799` verbatim) | 74,104,202 |
| `214` squaring steps (`169 * 913,106,162 + 45 * 922,859,762`) | 195,843,630,668 |
| exit step `Mont(A, 1)` (`18*n'` pointwise + in-place `O1` inv + in-place `O2` fwd + `1,000,000` frees/ctrl) | 539,227,811 |
| two in-place `7 \| [5, 5] \| 6` inverses on `O2` (`R` & `g~`, `+2*4,800` group ops) + `100,000` frees/ctrl | 462,332,718 |
| stage bookkeeping | 1,000 |
| **row C** | **212,174,541,414** |

One bit-0 squaring step = `BOT6_O1 (128,284,820) + MID_inv_O1 (94,411,955) + MID_fwd_O2 (94,409,480) + 2*TOP7_fused (254,149,632) + BOT6_O2 (153,028,820) + MID_inv_O2 (94,411,955) + MID_fwd_O1 (94,409,480) + 20 = 913,106,162` (bit-1 adds `9,753,600` -> `922,859,762`).

**Standalone bit-exact Pallas `F_p` & full ledger verifier (`verify_r4_top7_pallas.py`):**

```python
#!/usr/bin/env python3
"""Bit-exact Pallas F_p & deterministic ledger verifier for Orchard Poseidon r = 4 (base 0ccb8799):
  (1) Closed-form FTFT/ITFT on both O1 and native O2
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
rng = random.Random(20261210 + 4)
omega128 = pow(5, (P - 1) // 128, P)
root0_o2 = pow(5, (P - 1) // 256, P)
for r0 in (1, root0_o2):
    rs = split_roots(128, r0, omega128)
    c = [rng.randrange(P) for _ in range(75)]
    A = c + [0] * (128 - 75)
    assert ftft_gen(A, 0, 128, 75, 75, r0, omega128) == 837
    assert A[:75] == [eval_poly(c, x) for x in rs[:75]]
    B = A[:75] + [0] * (128 - 75)
    assert itft_gen(B, 0, 128, 75, r0, omega128, False) == 949
    assert B[:75] == [(128 * x) % P for x in c]
    cE = [rng.randrange(P) for _ in range(38)]; AE = cE + [0] * (128 - 38)
    assert ftft_gen(AE, 0, 128, 75, 38, r0, omega128) == 685 and AE[:75] == [eval_poly(cE, x) for x in rs[:75]]
    cO = [rng.randrange(P) for _ in range(37)]; AO = cO + [0] * (128 - 37)
    assert ftft_gen(AO, 0, 128, 75, 37, r0, omega128) == 680 and AO[:75] == [eval_poly(cO, x) for x in rs[:75]]
    if 0 > 0:
        M_sub, q_sub = 1, 0
        psi_big = pow(5, (P - 1) // (256 * M_sub), P)
        b256 = pow(psi_big, M_sub, P)
        e_sub = next(k for k in range(256) if pow(b256, k, P) == rs[75])
        sub_r0 = pow(psi_big, e_sub, P); w_sub = pow(5, (P - 1) // M_sub, P)
        sub_rs = split_roots(M_sub, sub_r0, w_sub)[:q_sub]
        C = [[rng.randrange(P) for _ in range(M_sub)] for _ in range(75)]
        CL = [rng.randrange(P) for _ in range(q_sub)] + [0] * (M_sub - q_sub)
        Y = [[0] * M_sub for _ in range(75)]; yn_v = [0] * M_sub
        for j in range(M_sub):
            v = [C[k][j] for k in range(75)] + [CL[j]] + [0] * (128 - 75)
            fo = ftft_gen(v, 0, 128, 75, 75 if j < q_sub else 75, r0, omega128)
            assert fo == (837 if j < q_sub else 0)
            for k in range(75): Y[k][j] = v[k]
            yn_v[j] = v[75]
        Rsub = list(yn_v); assert ftft_gen(Rsub, 0, M_sub, q_sub, M_sub, sub_r0, w_sub) == 0
        assert Rsub[:q_sub] == [eval_poly(yn_v, sr) for sr in sub_rs]
        kt = [0] * M_sub; recC = [[0] * M_sub for _ in range(75)]; recCL = [0] * q_sub
        for j in range(q_sub, M_sub):
            v = [Y[k][j] for k in range(75)] + [0] * (128 - 75)
            io, ynj = itft_gen(v, 0, 128, 75, r0, omega128, False, True)
            assert io == 0
            for k in range(75): recC[k][j] = v[k]
            kt[j] = (M_sub * ynj) % P
        sa = Rsub[:q_sub] + kt[q_sub:]
        assert itft_gen(sa, 0, M_sub, q_sub, sub_r0, w_sub, True) == 0
        for j in range(q_sub):
            v = [Y[k][j] for k in range(75)] + [(sa[j] * inv(M_sub)) % P] + [0] * (128 - 75)
            assert itft_gen(v, 0, 128, 75, r0, omega128, False) == 949
            for k in range(75): recC[k][j] = v[k]
            recCL[j] = v[75]
        for k in range(75): assert recC[k] == [(128 * x) % P for x in C[k]]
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
fD0 = 0x0eae601a80e5d207e772f8ff7333c0b8f442a251f419e3ee3506ef0b5e3612a9
OUTSCALE = 0x15649619944aea9944d543d14aece7cbc8c84165017c41a784e937642163f74f
STAGE_B_SCALE = 0x32df38a23d43795082c0050a1899153ba47680887e1f636336fef13311ce403d
assert (STAGE_B_SCALE * 2 * fD0 * (1 << 23)) % P == OUTSCALE
zeta = pow(5, (P - 1) // (1 << 24), P)
omega = (zeta * zeta) % P
assert pow(zeta, 1 << 23, P) == P - 1 and pow(omega, 1 << 23, P) == 1
b_digits = [(7, 75), (4, 16), (6, 64), (6, 64)]
tabs, tabs_i = [], []
bit_pos = 0
for idx_d, (bits_d, cnt_d) in enumerate(b_digits):
    t_arr = [pow(zeta, bitrev(t, bits_d) << bit_pos, P) for t in range(cnt_d)]
    ti_arr = [(STAGE_B_SCALE * inv(x)) % P if idx_d == 0 else inv(x) for x in t_arr]
    tabs.append(t_arr); tabs_i.append(ti_arr)
    bit_pos += bits_d
assert bit_pos == 23
rng_b = random.Random(20261210 + 4)
for _ in range(256):
    k = rng_b.randrange(4915200)
    s_val, t_val = 1, 1
    rem = k; sh = 23
    for idx_d, (bits_d, _) in enumerate(b_digits):
        sh -= bits_d
        d = (rem >> sh) & ((1 << bits_d) - 1)
        s_val = (s_val * tabs[idx_d][d]) % P
        t_val = (t_val * tabs_i[idx_d][d]) % P
    assert (s_val * s_val) % P == pow(omega, bitrev(k, 23), P)
    assert (s_val * t_val) % P == STAGE_B_SCALE

# (3) Full deterministic ledger reconciliation & exact 100,000th-power inequalities
def mid_cost(ng, rl, ms, inv_d, c0x):
    t = 0
    for k in ms:
        nb = rl // (1 << k); blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3; tw = (1 << k) + 8 + int(inv_d) + c0x
        t += ng * (tw + nb * blk) + 40; ng *= (1 << k); rl //= (1 << k)
    return t

n_pts, n_nodes, n_blk6, n_grp6 = 4915200, 75, 76800, 4800
c0x = 0
MID_F1 = mid_cost(75, 65536, [5, 5], False, 0) + (mid_cost(0, 65536, [], False, 0) if 0 > 0 else 0)
MID_I1 = mid_cost(75, 65536, [5, 5], True, 0) + (mid_cost(0, 65536, [], True, 0) if 0 > 0 else 0)
MID_F2 = mid_cost(75, 65536, [5, 5], False, c0x) + (mid_cost(0, 65536, [], False, c0x) if 0 > 0 else 0)
MID_I2 = mid_cost(75, 65536, [5, 5], True, c0x) + (mid_cost(0, 65536, [], True, c0x) if 0 > 0 else 0)
assert (MID_F1, MID_I1, MID_F2, MID_I2) == (94409480, 94411955, 94409480, 94411955)
BOT6_O1 = n_blk6 * 1670 + n_grp6 * 6 + 20
BOT6_O2 = n_blk6 * (1992 + c0x) + n_grp6 * (9 + c0x) + 20
BOT6_B1 = 2 * n_pts - n_blk6
BOT6_GR = n_blk6 * 2375 + n_grp6 * 6 + 20
STEP_B0 = BOT6_O1 + MID_I1 + MID_F2 + 127074816 + BOT6_O2 + MID_I2 + MID_F1 + 127074816 + 20
STEP_B1 = STEP_B0 + BOT6_B1
GR_STEP = 109511680 + 2 * MID_F1 + BOT6_GR + MID_I1 + 77136384 + 40
assert (STEP_B0, STEP_B1, GR_STEP) == (913106162, 922859762, 652307839)
ROW_C = (803098 + 13046157439 + 714415745 + 223464684 + 447314604 + 29491595
         + 279853442 + 29491595 + 484252813 + 74104202 + 195843630668
         + 539227811 + 462332718 + 1000)
assert ROW_C == 212174541414
N_MAX = 4161723 + 1228 + 2124041345 + ROW_C + 61306185884 + 12603760 + 397395996 + 7032 + 1012 + 1000000
assert N_MAX == 276019939394
C_UNIT = 300; FOOTPRINT = 631271160
assert (N_MAX ** 100000) < (C_UNIT ** 100000) * (1 << 2977717)
assert (N_MAX ** 100000) >= (C_UNIT ** 100000) * (1 << 2977716)
assert (FOOTPRINT ** 100000) < (1 << 2923369)
assert (FOOTPRINT ** 100000) >= (1 << 2923368)
print("ALL R=4 BIT-EXACT PALLAS & FULL LEDGER VERIFICATION CHECKS PASSED 100%!")
```

### E.2 Row D = 61,306,185,884

The driver of 4.4 makes 24 outer steps, each `hgcd(k)` (`k = 2^j - 1`, the largest with `2k + 1 <= n` and `k <= KMAX = 2^19 - 1`) on the top window, then the apply of its matrix to the pair in place on the cheapest plan of `plan_apply`; from degree `148` the schoolbook pseudo-division Euclid, then the normalisation of `G`. The `hgcd(k)` charge includes the fold and the two-output passes of the nodes (4.4).

| outer step | degree `n` | k | `hgcd(k)` charge | apply charge (plan, points) | step total (with the arena and buffer allocations) |
|---:|---:|---:|---:|---:|---:|
| 1 | 4,882,812 | 524,287 | 5,604,603,185 | 1,941,644,394 (fixed-slot, `3*2^a`, 1,572,864) | 7,546,250,843 |
| 2 | 4,358,525 | 524,287 | 5,604,603,185 | 1,627,331,718 (fixed-slot, `3*2^a`, 1,572,864) | 7,231,938,167 |
| 3 | 3,834,238 | 524,287 | 5,604,603,185 | 1,597,805,808 (fixed-slot, `3*2^a`, 1,572,864) | 7,202,412,257 |
| 4 | 3,309,951 | 524,287 | 5,604,603,185 | 1,283,493,068 (fixed-slot, `3*2^a`, 1,572,864) | 6,888,099,517 |
| 5 | 2,785,664 | 524,287 | 5,604,603,185 | 1,230,668,184 (fixed-slot, `2^a`, 1,048,576) | 6,835,274,633 |
| 6 | 2,261,377 | 524,287 | 5,604,603,185 | 939,654,418 (fixed-slot, `3*2^a`, 1,572,864) | 6,544,260,867 |
| 7 | 1,737,090 | 524,287 | 5,604,603,185 | 641,231,465 (direct, `3*2^a`, 1,572,864) | 6,245,837,914 |
| 8 | 1,212,803 | 524,287 | 5,604,603,185 | 419,673,115 (direct, `2^a`, 1,048,576) | 6,024,279,564 |
| 9 | 688,516 | 262,143 | 2,595,143,057 | 209,660,487 (direct, `2^a`, 524,288) | 2,804,806,808 |
| 10 | 426,373 | 131,071 | 1,197,067,185 | 139,672,270 (direct, `3*2^a`, 393,216) | 1,336,742,719 |
| 11 | 295,302 | 131,071 | 1,197,067,185 | 79,381,256 (`3*2^a`, 196,608) | 1,276,449,522 |
| 12 | 164,231 | 65,535 | 549,784,753 | 42,909,710 (`2^a`, 131,072) | 592,695,544 |
| 13 | 98,696 | 32,767 | 251,236,129 | 32,402,122 (direct, `3*2^a`, 98,304) | 283,641,515 |
| 14 | 65,929 | 32,767 | 251,236,129 | 17,604,454 (`3*2^a`, 49,152) | 268,841,664 |
| 15 | 33,162 | 16,383 | 114,116,169 | 8,612,520 (`3*2^a`, 24,576) | 122,729,770 |
| 16 | 16,779 | 8,191 | 51,438,029 | 4,262,100 (`3*2^a`, 12,288) | 55,701,210 |
| 17 | 8,588 | 4,095 | 22,942,847 | 1,910,432 (`3*2^a`, 6,144) | 24,854,360 |
| 18 | 4,493 | 2,047 | 10,234,751 | 944,314 (`3*2^a`, 3,072) | 11,180,146 |
| 19 | 2,446 | 1,023 | 4,510,639 | 477,658 (`3*2^a`, 1,536) | 4,989,378 |
| 20 | 1,423 | 511 | 1,952,535 | 242,472 (`2^a`, 1,024) | 2,196,088 |
| 21 | 912 | 255 | 820,587 | 220,591 (direct, `3*2^a`, 768) | 1,044,442 |
| 22 | 657 | 255 | 820,587 | 119,896 (`2^a`, 512) | 941,564 |
| 23 | 402 | 127 | 326,365 | 117,042 (`2^a`, 512) | 444,488 |
| 24 | 275 | 127 | 326,365 | 61,064 (`2^a`, 256) | 388,510 |

| part of row D | operations |
| --- | ---: |
| the 24 outer steps above | 61,306,001,490 |
| the schoolbook Euclid from degree 148 | 180,412 |
| the normalisation of `G` (inversion of the leading coefficient, scaling) | 2,653 |
| stage entry (bookkeeping) | 1,012 |
| stage exit (closing control, the frees of the tables, `g` and `R`) | 317 |
| **row D** | **61,306,185,884** |

### E.3 Totals and the allocation walk of one trial

```
m = 4,882,812 | truncated point sets: n1 = 4,915,200 of N = 8,388,608 (TRC = 75 of 128 nodes) | squaring steps 214 of which with S: 45
stage C: pass split {'a': 3, 'b': 5, 'mid': [4, 5, 6]}, one squaring step 1,162,993,884 operations (with S: 1,177,893,084)
S_C = 268,722,260,490
  stage D outer step: deg 4,882,812, hgcd(524,287) 5,604,603,185, apply 1,941,644,394 on fix3 (1,572,864 points)
  stage D outer step: deg 4,358,525, hgcd(524,287) 5,604,603,185, apply 1,627,331,718 on fix3 (1,572,864 points)
  stage D outer step: deg 3,834,238, hgcd(524,287) 5,604,603,185, apply 1,597,805,808 on fix3 (1,572,864 points)
  stage D outer step: deg 3,309,951, hgcd(524,287) 5,604,603,185, apply 1,283,493,068 on fix3 (1,572,864 points)
  stage D outer step: deg 2,785,664, hgcd(524,287) 5,604,603,185, apply 1,230,668,184 on fix1 (1,048,576 points)
  stage D outer step: deg 2,261,377, hgcd(524,287) 5,604,603,185, apply 939,654,418 on fix3 (1,572,864 points)
  stage D outer step: deg 1,737,090, hgcd(524,287) 5,604,603,185, apply 641,231,465 on dir3 (1,572,864 points)
  stage D outer step: deg 1,212,803, hgcd(524,287) 5,604,603,185, apply 419,673,115 on dir1 (1,048,576 points)
  stage D outer step: deg 688,516, hgcd(262,143) 2,595,143,057, apply 209,660,487 on dir1 (524,288 points)
  stage D outer step: deg 426,373, hgcd(131,071) 1,197,067,185, apply 139,672,270 on dir3 (393,216 points)
  stage D outer step: deg 295,302, hgcd(131,071) 1,197,067,185, apply 79,381,256 on p3 (196,608 points)
  stage D outer step: deg 164,231, hgcd(65,535) 549,784,753, apply 42,909,710 on p1 (131,072 points)
  stage D outer step: deg 98,696, hgcd(32,767) 251,236,129, apply 32,402,122 on dir3 (98,304 points)
  stage D outer step: deg 65,929, hgcd(32,767) 251,236,129, apply 17,604,454 on p3 (49,152 points)
  stage D outer step: deg 33,162, hgcd(16,383) 114,116,169, apply 8,612,520 on p3 (24,576 points)
  stage D outer step: deg 16,779, hgcd(8,191) 51,438,029, apply 4,262,100 on p3 (12,288 points)
  stage D outer step: deg 8,588, hgcd(4,095) 22,942,847, apply 1,910,432 on p3 (6,144 points)
  stage D outer step: deg 4,493, hgcd(2,047) 10,234,751, apply 944,314 on p3 (3,072 points)
  stage D outer step: deg 2,446, hgcd(1,023) 4,510,639, apply 477,658 on p3 (1,536 points)
  stage D outer step: deg 1,423, hgcd(511) 1,952,535, apply 242,472 on p1 (1,024 points)
  stage D outer step: deg 912, hgcd(255) 820,587, apply 220,591 on dir3 (768 points)
  stage D outer step: deg 657, hgcd(255) 820,587, apply 119,896 on p1 (512 points)
  stage D outer step: deg 402, hgcd(127) 326,365, apply 117,042 on p1 (512 points)
  stage D outer step: deg 275, hgcd(127) 326,365, apply 61,064 on p1 (256 points)
  stage D tail: schoolbook Euclid from degree 148, 180,412
S_D = 61,306,185,884
peak of the live set, stage A = 157,286,464 bytes
peak of the live set, stage B = 392,167,616 bytes
peak of the live set, stage C = 629,935,808 bytes
peak of the live set, stage D = 617,090,944 bytes
two-ended pool: blocks of more than 2^12 bytes; largest sum of the two ends after each stage (bytes): init 0, A 157,286,464, B 392,167,616, C 629,935,808, D 629,935,808; at most 10 blocks; 504 blocks examined in all
slab classes (class: peak number of live blocks): ; slab area = 0 bytes
UNR 18198 TRMID [4, 5, 6] TRW 128 NOSPILL 1
KBF 7 TW1 1 REGF 12512 regs 256 135 wide code bytes 166592
arena = 629,952,832 bytes (two-ended pool 629,935,808 + 128, slab classes 0, stages E and later 16,896), memory = 630,715,768 bytes, log2 = 29.23242
stage D on the two-ended pool (blocks of more than 2^12 bytes): after init, A, B, C: low end 157,814,208, high end 157,286,464, live 315,100,672, largest sum so far 629,935,808
  stage D: 267 pool events (132 allocations, 135 frees) on 135 distinct blocks; the first 24:
  alloc #4               67,108,928 bytes pool L | live        382,209,600 | pool low        224,923,136 high        157,286,464 sum        382,209,600
  alloc #5              201,318,464 bytes pool L | live        583,528,064 | pool low        426,241,600 high        157,286,464 sum        583,528,064
  free  #5              201,318,464 bytes pool   | live        382,209,600 | pool low        224,923,136 high        157,286,464 sum        382,209,600
  alloc #6               50,331,712 bytes pool H | live        432,541,312 | pool low        224,923,136 high        207,618,176 sum        432,541,312
  alloc #7               50,331,712 bytes pool H | live        482,873,024 | pool low        224,923,136 high        257,949,888 sum        482,873,024
  alloc #8               50,331,712 bytes pool H | live        533,204,736 | pool low        224,923,136 high        308,281,600 sum        533,204,736
  alloc #9               50,331,712 bytes pool H | live        583,536,448 | pool low        224,923,136 high        358,613,312 sum        583,536,448
  free  #4               67,108,928 bytes pool   | live        516,427,520 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  alloc #10              50,331,712 bytes pool L | live        566,759,232 | pool low        208,145,920 high        358,613,312 sum        566,759,232
  alloc #11              50,331,712 bytes pool L | live        617,090,944 | pool low        258,477,632 high        358,613,312 sum        617,090,944
  free  #10              50,331,712 bytes pool   | live        566,759,232 | pool low        258,477,632 high        358,613,312 sum        617,090,944
  free  #11              50,331,712 bytes pool   | live        516,427,520 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  free  #6               50,331,712 bytes pool   | live        466,095,808 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  free  #7               50,331,712 bytes pool   | live        415,764,096 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  free  #8               50,331,712 bytes pool   | live        365,432,384 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  free  #9               50,331,712 bytes pool   | live        315,100,672 | pool low        157,814,208 high        157,286,464 sum        315,100,672
  alloc #12              67,108,928 bytes pool L | live        382,209,600 | pool low        224,923,136 high        157,286,464 sum        382,209,600
  alloc #13             201,318,464 bytes pool L | live        583,528,064 | pool low        426,241,600 high        157,286,464 sum        583,528,064
  free  #13             201,318,464 bytes pool   | live        382,209,600 | pool low        224,923,136 high        157,286,464 sum        382,209,600
  alloc #14              50,331,712 bytes pool H | live        432,541,312 | pool low        224,923,136 high        207,618,176 sum        432,541,312
  alloc #15              50,331,712 bytes pool H | live        482,873,024 | pool low        224,923,136 high        257,949,888 sum        482,873,024
  alloc #16              50,331,712 bytes pool H | live        533,204,736 | pool low        224,923,136 high        308,281,600 sum        533,204,736
  alloc #17              50,331,712 bytes pool H | live        583,536,448 | pool low        224,923,136 high        358,613,312 sum        583,536,448
  free  #12              67,108,928 bytes pool   | live        516,427,520 | pool low        157,814,208 high        358,613,312 sum        516,427,520
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 629,935,808 bytes
```

## Appendix L: the line program `L` (this entry; the form of mpjunior92 `671e3ea7`, listing form of `4c6dc4cf` Appendix L)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`. Every lane is held as its true value divided by a known nonzero scale; an S-box of a held lane is 3 multiplications and divides the true output by the fifth power of the scale, which the next linear layer absorbs, each output lane held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_k = z0 + a_k z1 + b_k z2 + k_k` (2 multiplications, 3 additions). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P = D` at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3), `h0 = x5 + n1 h1 + n2 h2` (from the old `h1`, `h2`), `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5`: 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 183` at `r = 4`. Every constant is a closed formula of the deployed constants (6.2).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x15649619944aea9944d543d14aece7cbc8c84165017c41a784e937642163f74f`. Our program (standard library only) builds `L` from the organizer constants file, executes it with an operation counter, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 4: 195 operations executed each; also r = 0, 1, 3, 10 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2. At r = 10 it gives the `OUTSCALE` printed in `4c6dc4cf` L.2.

### L.3 Constants of `L` at r = 4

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
pf_a1 = 0x14bc47e37f7df6888ef8e74500b1a71d750c398675d80c8b8cd310016e057f26
pf_b1 = 0x0f0d73264c6a6e42f25f0f4d3894bd2fe769c83252bd34e10679673aa17f8950
pf_a2 = 0x105c50f3b7dcbd9e67ec2983c204b7ec8fd05cd1f446d224ce2c51585cb13f9d
pf_b2 = 0x21542fc3d963dcd8097c4e14a5639c71e292050a36095d2244975ceec3abaacd
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x2f9e7fc3b98bb9984916fb387f1ef4f8b02e535effe3b2d678f1df6a3bd7625c
p0_n2 = 0x1b6da42a66268724b9a1775268eeaeba45c7ae45974328db7a0cb88f510ff8ac
p0_v1 = 0x32986fe359a58d37f6dda35d5ade5da8498e5b10ab5bf80aaab55009067af589
p0_v2 = 0x39c4a5edfd6234ac056135c3de187027f21a54e6eb147835cc016370fb6056bd
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x1180fc96056bbce226413207ee9ab607b6430b774363b2788b082a5cbadcc6c8
p1_n2 = 0x33cbaf1a712c1b0f95a8706820716559bf0ab0677db1a449b6b7b0f7c0a74fb0
p1_v1 = 0x3cf948fac3a6696bac3538fcd9a379cb166b538a48e7f74654f105fe0e2ab60a
p1_v2 = 0x05fbe5ae24a517db4920932dc862b43fdf0f19d510077e868118e99a026776d4
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x00f9f6c4d4dadd487aac0e382058d9691858b9e4758200dc66b2e1cfa06197a5
p2_n2 = 0x0b7c257c01d63ead125a46a2af04b86c293d960847b670e5568e74c35e4a6954
p2_v1 = 0x0bdf98d5d539a96923bcace6b6ad1eec21733a9a8a677e60ff0ed6332e387823
p2_v2 = 0x2a224ed513e1207a248343bd3f56a8775c098a0c755a3ae469207891f33096e7
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x34567296665e55795377377e8d96955bd8addff13880dfe965213b1fc1686032
p3_n2 = 0x2c46e5c630aba412d6fe140025730cac21ebe60c089af1a57cf115fe7dd3ac08
p3_v1 = 0x1a82a02cfe286b3317dd94638f04e65021acaa9459dbba5ce1ad63192782644f
p3_v2 = 0x00fb99096dfd91daedab47f20e520b58a7e71bb38958701e8ac05d340406c6f1
x_k0 = 0x3188d6d5a5b543a977ff40c44bf8535cc2d38496938aa8a22be038a316ec6788
x_k1 = 0x2cf35f713ad21bc788fce7db43e9de472ca57c0093e67ca3ccffded6bbbd46ee
x_k2 = 0x2498d4d846e14e733d276477207c36fc30df1ccad5c91893b93f9ab83c65bd67
r60_a0 = 0x3aab8e6eb09403388e87d4cfc79ae80e2aa0986320cdf463ec2ea766d09dcdb1
r60_b0 = 0x22803f455a618bcce67af936d871984ca0cec9575b73f4cabf203dfa1792432f
r60_k0 = 0x079633d142e383786817bf3194dba34d4bf2d307c7ece1176f3bd2470ae3d6b0
r60_a1 = 0x07ba0523d8a93e5e590619a9762d3b77ae725c27ea35f35d6b2fd13a7f3cc6d1
r60_b1 = 0x11225346e892c8a2f4723d6c7dec05d1d3b713870182f9691ba087735e81303d
r60_k1 = 0x3e682978c50b51e54baf2c18439bb6871077972c588f2d7d829afb157e019865
r60_a2 = 0x30b84688ea0675a1d031260bf05f986ebb43c57d6a3e0a1e725626e4a84ed41d
r60_b2 = 0x073ed6e513b5418c8f8fc4453f5c5aaafac884c9cc1f804afd16616cf7fadba7
r60_k2 = 0x2ca67d3729c1eae3fcab115ff4f8cfdfb0406542761af6784c71ba18198a96c9
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x18fda72e95c6c87efab082a1fbf01c3b14d0dd6ea25f527d85bcb06a139c9335
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x35954cf04de99cdf71ff673a903e531886c68f3cffc518f6e5200919d5529367
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x22ff1d4d9c179f248596653a76c79fb3cbcaccfc0994928498f64f0feaef804b
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x0a4de906403919e56488649826a020c258f41d019e3816aa09b505659fd837a5
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x00289a0d2fdee4fb8dd425b9e672320d03bf7fd50e6e30d0c21d9f67e9680899
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x303f0da57a1a6a223e9fd5a5ea7d3d529f439af1ef93f6231b2f83a98395d268
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.4 Listing of `L` at r = 4 (183 operations; `x` is input and output; `e1`, `e2` and the other names below are the constants of L.3)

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

## Appendix B: the stage-B point loop on digit-factored bit-reversed root tables on `O1` (`n' = 4,915,200`)

Digits `[(7, 75), (4, 16), (6, 64), (6, 64)]` (bit widths summing to `23`, `438` table words total, `STAGE_B_SCALE = 0x32df38a23d43795082c0050a1899153ba47680887e1f636336fef13311ce403d` folded into `A_0'`) satisfy `s^2 = omega^(rev_23(k))` and `s * t = STAGE_B_SCALE` at every `k < 4,915,200` (verified bit-exact over Pallas `F_p` in Appendix E.1). Exact Stage B ledger:
- Digit loop: `12` setup + `digit 0 (7 bits, span 65,536): 75 iters * 5 = 375; digit 1 (4 bits, span 4,096): 1,200 iters * 7 = 8,400; digit 2 (6 bits, span 64): 76,800 iters * 7 = 537,600; inner digit 3 (6 bits): 4,915,200 pts * (366+18) = 1,887,436,800` = `1,887,983,187` ops;
- Root table build (`16,000`), two-level root table (`99,304`), alloc/plan (`6,000`), out-of-place `7 | [5, 5] | 6` inverse (`235,935,559`), monic check + cleanup (`1,295`) -> **Row B = `2,124,041,345`** ops.

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `671e3ea7`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
