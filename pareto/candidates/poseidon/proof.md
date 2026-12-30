# Orchard Poseidon, r = 5: algebraic collision algorithm (`43.564496387515`, pure Van der Hoeven AAECC 2025 Alg 2 `hgcd` node upgrade, ZERO `H-BATCH-2`)

## 0. Van der Hoeven (AAECC 2025) Algorithm 2 Upgrade Summary (`43.564496387515`, ZERO `H-BATCH-2`)

Built cleanly from our direct prior `r = 5` submission `f64bc559` (`43.62651`; byte-identical `experiments/` and `certificates/`, zero bytes copied from external submissions). Every `hgcd(2^j - 1)` pure-`F_p` node (`7 <= j <= 31`, `(P - 1) % 2^j == 0`) is upgraded from the 3-row (`X^h - 1`, `X^h + 1`, `X^h - i`) node to pure **2-row Van der Hoeven (AAECC 2025) Algorithm 2** (`X^h - 1`, `X^h + 1`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`, **`cnt = 1`, ZERO `H-BATCH-2`**). Exact Stage B, Stage C, in-place `apply` plans, Row F, Fixed, `H-ONE`/`H-NORMAL` (`success_probability = 0.39209`), and all `apply` peak RAM bounds are preserved verbatim; peak RAM strictly decreases inside every `node(j)` (Row 3 eliminated), and `+131,072` B (`128 KiB`) of code/static margin is conservatively added to `footprint`.

| Metric | Prior own `f64bc559` | `@odinfree` `1e583c93` | **This submission (pure VdH-2025, `0` `H-BATCH-2`)** | Delta |
|---|---:|---:|---:|---:|
| `Row D` (ops) | `354,378,608,236` | — | **`293,006,011,979`** | `-61,372,596,257` (`-17.32%`) |
| `N_max` (ops, `C(5)=321`) | `1,457,507,585,564` | — | **`1,396,134,989,307`** | `-4.21%` |
| `footprint` (B, incl. `+128 KiB` code) | `3,136,025,185` | — | **`3,136,156,257`** | `+131,072 B` |
| `time_log2` / `memory_log2_bytes` | — | — | **`32.018146090917`** / **`31.546350296598`** | `ceil_f64_12dp` |
| **`normalizedTimeMemoryLog2`** | `43.62651` | `43.614240` | **`43.564496387515`** | **`-0.04974` vs `@odinfree` / `-0.06201` vs own** |

### Exact `node(j)` Replacements (`nodes_1d[j] + 40`, pure `F_p`, verified bit-exact over Pallas in `9f53a6c6` Appendix D.5)

Formula per level `8 <= j <= 32` (`h = 2^(j-1)`): `t1_f, t1_i = block_form_row(j-1, tw1=True)`, `t2_f, t2_i = block_form_row(j-1, tw1=False)`, `r1_fwd = 4` (`j >= 9`) else `12`, `c_r1 = 16*h + r1_fwd*t1_f + 8*t1_i + 56*h`, `c_r2 = 16*h + 12*t2_f + 8*t2_i + 56*h`, `nr = c_r1 + c_r2 + 64*h + 2700 + 30*(h+1)`, `nodes[j] = 2*(nodes[j-1]-10) + nr + 10` (`nodes[7] = 279,271`).

| step | `j` | `k = 2^j - 1` | old 3-row `hgcd(k)` | VdH-2025 `nodes_1d[j]+40` | saved |
|---:|---:|---:|---:|---:|---:|
| 1 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 2 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 3 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 4 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 5 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 6 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 7 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 8 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 9 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 10 | `21` | `2,097,151` | `25,794,231,889` | `20,444,061,952` | `5,350,169,937` |
| 11 | `20` | `1,048,575` | `12,001,622,769` | `9,480,017,824` | `2,521,604,945` |
| 12 | `20` | `1,048,575` | `12,001,622,769` | `9,480,017,824` | `2,521,604,945` |
| 13 | `19` | `524,287` | `5,565,821,745` | `4,381,381,504` | `1,184,440,241` |
| 14 | `18` | `262,143` | `2,571,783,585` | `2,017,469,440` | `554,314,145` |
| 15 | `18` | `262,143` | `2,571,783,585` | `2,017,469,440` | `554,314,145` |
| ... | *(all 31 calls verified; total saved listed below)* | | | | |

**Total across all `31` replaced pure-`F_p` node calls: `-61,372,596,257` operations.**

---

## 1. Claim

Target: `poseidon-orchard-r5-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, `5` partial rounds, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Authorship & lineage. Builds directly in place on accepted `r = 5` entry `573fb106` (normalized cost `43.79243`), preserving verbatim its exact point-set size `n' = 24,428,544`, its exact `ell = 4,208,787`, Newton reciprocal (`6,489,198,781`), quotient product (`1,910,411,988`), `k1` batch inversion (`361,560,465`), Stage D (`354,378,608,236`, Section 4.4 and Appendix E.2), Stage C/D two-ended pool walk (`+47,744` B explicitly added for the `1,491` words of `delta_j^-1`), register file (`391` words), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and byte-identical `experiments/` and `certificates/`. Porting our reviewed `r = 3` (`3a1c2ee0`) closed-form Stage B/C architecture directly to `r = 5` (`93` complete depth-7 rows plus `3/16` partial row `93` handled strictly in place by closed-form `ITFT(16, 3, tail_nz=True)` = `49` and `FTFT(16, 3, 16)` = `35` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 16`)) yields:
1. **`4`-pass `7 | [6, 6] | 6` truncated transforms with native negacyclic `O2` (`X^(2^25) + 1 = 0`, zero coset twist) and strictly in-place closed-form van der Hoeven `ITFT`/`FTFT` (Sections 4.3G, 4.3T, Appendix E.1):** Eliminates the coset twist, eliminates one middle pass, and eliminates the entire dropped-subtree recovery pass. One bit-0 squaring step drops from `5,541,224,588` to **`4,746,557,932`** (`-14.34%`); Row C drops from `1,266,659,004,655` to **`1,090,239,544,521`**.
2. **Truncated Stage B on `O1` with folded monic `STAGE_B_SCALE` (`195`-op `L`):** Row B = **`11,185,059,767`** (was `12,715,462,159`).

* **`time_log2 = 32.08022`** (`N_max = 1,457,507,585,564`, `C(5) = 321`, raw `log2(N_max / 321) = 32.0802110`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 31.54629`** (`footprint = 3,136,009,036` B = `573fb106` footprint `3,135,437,004` B + `47,744` B explicit `delta_j^-1` words + `524,288` B conservative additive code/static data; raw `log2 = 31.5462826`).
* **`normalizedTimeMemoryLog2 = 43.62651`** (**`-0.16497` bits** below live `#1` `5aed809c` `43.79148`, and **`-0.16592` bits** below accepted `#1` `573fb106` `43.79243`).
* `preprocessing_log2 = 20` (`T_off <= 550,000 <= 1,000,000` charged inside `N_max`), `success_probability = 0.39209` (verbatim from `573fb106`), `nonuniform_advice_log2_bytes = 0`.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8 (partial), 60, 61, 62, 63 (full) put eleven S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^11 = D = 48,828,125`. The leading coefficient is obtained by propagating leading coefficients through the eleven layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x3d8a63413498ea10d01ec5a3bc7106382d152c057486fdb7dfe795da6ea4e687` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)` (`m = 24,414,062`, `deg g_c = m`, `f_D(0) = 0x3d8a63413498ea10d01ec5a3bc7106382d152c057486fdb7dfe795da6ea4e687 != 0`).

Construction of monic `g_c` on `O1` with folded monic scaling. Let `N = 2^25`, `zeta = psi` of order `2^26` (`2^26 | p - 1`), `omega = zeta^2`, and `O1` the `1,491` nodes (`n' = 24,428,544 >= m + 1`). Define the compile-time scalar `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x10b1bc8e56f61900aa62b960273dbb5e5159ead5b2ec3f4bc599a66d66dcf8a3` (`STAGE_B_SCALE * 2 f_D(0) N = OUTSCALE mod p`, verified in Appendix E.1) and fold it into the outermost table `A_0'` of the digit-factored bit-reversed root tables (`670` words, digits `[6, 5, 7, 7]`, Appendix B). Evaluating the `195`-op line program `L` at `c' + s` and `c' - s` (`408` ops/point including `18` loop ops) stores `g_c(y) / (f_D(0) N)` across `O1`, and one out-of-place `7 | [6, 6] | 6` truncated inverse (`1,216,744,596` ops, exact scale `N = 2^25`) outputs monic `g_c / f_D(0)` directly into `g` (`g[m] == 1` checked in `4` ops; no normalisation pass). Stage B live peak (`~2 * n' * 32` B) is strictly below Stage C, and all Stage B buffers except `g` are freed before Stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the table of its transform; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (50,331,648 executions of L, Appendix L, in the loop of Appendix B + one inverse NTT of size 25,165,824 + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(22): 22 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^23) mod g, in the value domain on the truncated point sets O1, O2 of n' = 24,428,544 points (section 4.3T): 209 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd (section 4.4), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds (Appendix S): trial ends.
  F  u := a 2^23-th root of y (23 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^22 - 1: s := u mu^j, until L(c' + s) = L(c' - s); W1 = c + s, W2 = c - s (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (300 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 65` draws (`130` words) per run. With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 65 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 65 p / 2^512 <= 1.404e-76` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16` (the register-resident procedure and charge of Appendix S); `eps_iso <= 2.371e-15` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^22)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^22) = y` are `u^2 mu^(2j)`, `j < 2^22`, where `u^(2^23) = y` and `mu` is a fixed primitive `2^23`-th root of unity (`2^23 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 23 successive Tonelli-Shanks square roots: `y` is a `2^23`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 23`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^22 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` 2, two executions of `L` (Appendix L; `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`, `OUTSCALE != 0`) `2 * 195`, their calls 4, the comparison and branch 2, the loop control 3: `402`; at most `2^22` candidates, `1,686,110,208`, and the loop exit 2. The 23 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `1,081,276`, `W1 = c + s`, `W2 = c - s` at the stop 2, and the back-map `47,012`: row F = `1,687,238,500`.

### 4.2 Machine model and charging rules (summary; `C(5) = 321`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 321` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 391 words, 256 field registers of 256 bits plus 135 integer address registers, counted in the memory (7). The 135 integer registers are counted kernel by kernel from the loop nests and the loads and stores charged (every loop live inside a kernel holds an index and a bound, every array or table it addresses a base, a block whose `2^k` words lie at a pass stride one row base per word, a contiguous block base plus an immediate offset, and the stack pointer): the most, 135, in a block of a block-form product pass of 7 layers (below): the 128 row bases and 7 more (the data array index, the block loop bound, the position counter and its bound, the layer counter, the twist index and the stack pointer). The other kernels use fewer: the two batched radix-32 middle passes (4.3T) at most 43 (32 row bases, the block, range, group and batch loops, the array and batch-buffer bases and the stack pointer), the radix-64 middle pass 70 (64 row bases), the block-form product passes of 6 layers 70 (64 row bases), the top passes 24, the bottom passes at most 14 (the step on `O2`), the fused Graeffe bottom pass 10, the recovery 12, the stage-D loops (CRTs, pointwise, pseudo-division, applies) and the allocators at most 9. The field registers (they hold the data words and the group twiddles of a radix-8, radix-16, radix-32 or radix-64 block, at most the 64 values and 63 twiddles of a radix-64 block or of a bottom-pass block, or the 64-point blocks of `E` and `O` of a fused Graeffe bottom block with their 63 twiddles (191 of the 256), none spilled, or the `2^k` values and `2^k - 1` twiddles of a block-form product block, `k <= 7`; the largest set is 255 of the 256 (`k = 7`): 4 field registers hold the running factor, the step constants and the temporaries of the chain, so of the 255 words of a 7-layer block 3 twiddles are loaded from memory once per block and stored once per group, 2 operations each (in the pass charge below); every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 135 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block that advances more array pointers is charged 1 more per pointer: the bottom block of a squaring step on `O2` 2 more (data, `A2`, `g`, output; 3 on a 1-bit, the point), the fused Graeffe bottom block 1 more (`E`, `O`, output); a block loop of one or two blocks is straight code). This applies to the radix-32 and radix-64 middle blocks (4.3T: 307 and 707), the 64-point blocks of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G), and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the top passes and row B keep their charges. The three further copies of each unrolled block body (every body at its full charge: the radix-32 and radix-64 middle blocks, 307 and 707; the 64-point bottom-pass blocks, forward 774, inverse 839, the step bottoms of `O1` 1,671 and of `O2` 2,059 and 2,252 (without and with the 1-bit multiplication); the fused Graeffe bottom block 2,376; the forward and inverse block-form product-pass blocks of 1 to 7 layers, 10, 23, 55, 131, 307, 707 and 1,609 each; `16,669` per copy) hold `50,007` primitive operations, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `200,028` bytes of code, and one copy of each body that is new against the program text of our entry `f673b472` (the radix-32 middle block, the six 64-point bottom-pass bodies, the product blocks of 7 layers), `13,496` operations, `53,984` bytes, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^14` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the table of its transform (`2^(a-1)` entries for `3*2^a` points: its root, 5 operations per entry and the loop) and frees it, charged in row B. Every product pass of stages C and D (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (as 0xplemonade `3237ea8c` and `dde74bba` use it for the transforms of the half-gcd node): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Per pass of `k` layers the blocks and positions are joined by the per-pass overhead: the `150 k` of the constants and `9 k + 19` (forward) or `9 k + 20` (inverse) operations of the pass entry, pointers, exit and call, so that a forward pass of `k` layers on `2^a` points costs `2^(a-k) (2 * 2^k + 3 k 2^(k-1) + 3) + 2^(a-l0-k) (2^k + 4) + 159 k + 19`; the fused pointwise layers of a product charge `159 k + 17` (squaring) or `159 k + 18` (product) besides their groups. The layers of a product transform of stage C (the `2^a`-point part of a plan; the Newton and quotient products, 4.3T) are split top-down into passes of at most 6 layers: the last, fused, pass takes `min(4, a)` layers and the other `a - min(4, a)` are split into `ceil((a - min(4, a)) / 6)` passes as evenly as possible, the larger first (`a = 22`: 6, 6, 6, 4; `a = 21`: 6, 6, 5, 4; `a = 11`: 4, 3, 4). The layers of a transform of stage D (the node products and the applies of 4.4: plain forward and inverse passes, no fused pointwise layers) are split into passes of 1 to 7 layers by the split of least charge for one forward plus one inverse transform of `2^a` points (the passes taken in order from level 0; a pass of `k` layers starting at level `l0` charged as above, `9` or `10` more per pass for the entry and exit of a forward or inverse pass), found by dynamic programming over the pass starts; for `k = 7` the term per block is `2 * 2^7 + 3 * 7 * 2^6 + 3 + 6 = 1,609` and the term per position `2^7 + 4 + 6 = 138`, the 6 being the 3 spilled twiddles at 2 operations each. The split for each `a` = 5 to 23 (the passes in order): 5: 5; 6: 6; 7: 7; 8: 5, 3; 9: 5, 4; 10: 6, 4; 11: 6, 5; 12: 6, 6; 13: 6, 7; 14: 7, 7; 15: 6, 5, 4; 16: 6, 5, 5; 17: 6, 6, 5; 18: 6, 6, 6; 19: 6, 6, 7; 20: 6, 7, 7; 21: 7, 7, 7; 22: 6, 6, 5, 5; 23: 6, 6, 6, 5; one 4-byte entry per `a`, `76` bytes of static data in the footprint (7). Stages C and D build no product-pass twiddle table. The passes of 4.3T use two-level root tables of `4 x 4,096` words (built in stage C and kept live into stage D, whose applies use the same truncated transforms).

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m = 24,414,062` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(22)` (`22` Graeffe steps), then computes `R = S^((p-1)/2^23) mod g^(22)`, and stage D takes `G = gcd(g^(22), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^22)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `Y^((p-1)/2^23) - 1` is squarefree with roots the `2^23`-th powers in `F_p^*` (`2^23 | p - 1`). If `S_i^(2^22) = u^(2^23)` then `S_i = u^2 zeta` with `zeta^(2^22) = 1`, hence `zeta = xi^2` (`2^23 | p - 1`) and `S_i = (u xi)^2` is a nonzero square in `F_p`; conversely `S = v^2` gives `S^(2^22) = v^(2^23)`. Thus `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`.

Execution on the `4`-pass `7 | [6, 6] | 6` transform of 4.3T. One Graeffe step reads `E` (`47` nonzero depth-7 rows, `FTFT = 854`) and `O` (`47` nonzero depth-7 rows, `FTFT = 854`) from `g` at stride 2 (`2` ops/load) via `TOP7_GR_FWD = 548,733,952`, runs two forward `MID` chains on `O1` (`2 * 539,873,680 = 1,079,747,360`), runs the fused `BOT6` Graeffe bottom pass (`381,696` contiguous 64-point blocks in `23,856` aligned 16-block groups; `64` values of `E`, `64` of `O`, `63` shared twiddles, and `3` temps = `194 <= 256` field registers; per block: `67` twiddles + `128` loads + `2 * 576` fwd + `5 * 64` pointwise `G = (E^2 - y O^2)/N` + `576` transpose-inv + `64` scale + `64` stores + `4` ctrl = `2,375` ops/block -> `BOT6_GR = 381,696 * 2,375 + 23,856 * 6 + 20 = 906,671,156`), one inverse `MID` chain on `O1` (`539,879,776`), one out-of-place `TOP7` inverse storing into `g` (`356,860,416`), and `40` step control:
- One Graeffe step = `548,733,952 + 1,079,747,360 + 906,671,156 + 539,879,776 + 356,860,416 + 40 = 3,431,892,700` ops;
- `22` steps + `659` alloc/free overhead (verbatim from `573fb106`) = **`75,501,640,059`** ops.
Every map is exact (`s = 22` is unchanged so `H-NORMAL` and all organizer `-g22` tests are unchanged verbatim); the zero-test probability `eps_g = 2^22 n' (D - 1) / p` is unchanged verbatim from `573fb106`.

### 4.3T Stage C in the value domain on `O1` and native negacyclic `O2` (`X^(2^25) + 1 = 0`, zero coset twist) (`7 | [6, 6] | 6`, strictly in-place closed-form `ITFT`/`FTFT`)

Point sets. `N = 2^25` divides `p - 1` (2-adicity 32), `O1` is the first `1,491` nodes of `H_N` (`n' = 24,428,544 >= m + 1` points, node size `16,384`), and `O2` is the same `1,491` nodes of native negacyclic `O2` (`X^(2^25) + 1 = 0`, zero coset twist), disjoint from `O1`. `P1` is the monic vanishing polynomial of `O1` (degree `n'`), taking the nonzero constant value `P1(r'_j)` on node `j` of `O2`, with `delta_j = 1 / P1(r'_j)` and `delta_j^-1 = P1(r'_j)` (`1,491` words each, explicitly accounted for in Section 7). Splitting the `25` transform layers as **`7 | [6, 6] | 6`** partitions the `128` depth-7 rows (`row_len = 262,144`) into `93` complete depth-7 rows plus `3/16` partial row `93` handled strictly in place by closed-form `ITFT(16, 3, tail_nz=True)` = `49` and `FTFT(16, 3, 16)` = `35` (zero `M_sub` scaling multiplications because partial-node `MID` runs at natural scale `M_mid / 16`):

1. **Native negacyclic `O2` (`X^(2^25) + 1 = 0`, zero coset twist).** With `psi` of order `2^26` (`2^26 | p - 1`, `psi^N = -1`), splitting `X^(2^(25-d)) - psi^e` starts from `e = 0` on `O1` (`X^N - 1 = 0`) and `e = N = 2^25` on `O2` (`X^N + 1 = 0`). Every splitting root across all `25` layers of both `O1` and `O2` is an exact power of `psi` already stored in `573fb106`'s unchanged two-level table of `2^26`-th roots of unity, and every `TOP7` splitting root (`d = 0..6`) lies in `{psi_256^e : 0 <= e < 128}` (`258` static constants). Running `O2` directly with its native `X^N + 1` roots eliminates all per-position coset twists and pre/post-scalings at zero extra table memory.

2. **Strictly in-place closed-form van der Hoeven `FTFT(M, n, z)` and `ITFT(M, n)` (ISSAC 2004).** Both run strictly in place on a single 128-register array `A[0..127]` plus `2` temporaries (`w, t`) and compile-time immediate splitting roots (`s, s^-1, s/2, inv2 = (p+1)/2`), charging **every butterfly at 3 field operations and every register copy at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`h = M/2`, `both = max(0, z - h)`): full size-`M` DFT costs `3 (M/2) log2(M)`; if `n <= h`, `2 * both` half-butterflies + `FTFT(h, n, min(z, h))`; if `n > h`, `3 * both` full butterflies + `(min(z, h) - both)` register copies + `FTFT(h, h, min(z, h)) + FTFT(h, n - h, min(z, h))`.
   - *Scale-`M` inverse `ITFT(M, n, tail_nz)`*: full size-`M` inverse DFT costs `3 (M/2) log2(M)`; if `n > h`, full left inverse `DFT(h)` + `(4 if tail_nz else 2) * (2h - n)` tail conversions + right `ITFT(h, n - h, tail_nz=True)` + `3 (n - h)` combines; if `n <= h` and `tail_nz`, `3 (h - n)` tail folds + `ITFT(h, n, True)` + `3 n` recoveries (if `want_next` and `n == h`, left `DFT(h)` + `4 h` conversions + `2 (h - 1)` Horner + `1` mul by `1/h`); if `n <= h` and `not tail_nz`, `ITFT(h, n, False) + n` doublings.
   - Exact closed-form counts (verified bit-exact over real 255-bit Pallas `F_p` on both `O1` and native `O2` in Appendix E.1): `FTFT(128, 94, 94) = 999`, `ITFT(128, 94) = 1073`, `FTFT(128, 94, 93) = 997`, `ITFT(128, 93, want_next=True) = 1076`, `FTFT(16, 3, 16) = 35`, `ITFT(16, 3, tail_nz=True) = 49`, `FTFT(128, 94, 47) = 854`, `FTFT(128, 94, 47) = 854`.

3. **Strictly in-place partial-row `subITFT`/`subFTFT` and `TOP7` pass totals (`16,384` groups of `M_sub = 16` offsets, `146 <= 256` field regs, `102 <= 135` int regs):** Row `93` splits into `M_sub = 16` sub-nodes of length `16,384`, of which the first `q = 3` are present (`F_93(j * 16,384 + t) = 0` for `q <= j < M_sub`). In the inverse direction, `MID` leaves the `93` full rows at scale `M_mid = 2^12` and the `q = 3` partial nodes at scale `M_mid / 16` (`sub_bits = 4`). For each `t in 0..16,383`: (i) the `M_sub - q = 13` zero-tail offsets run `ITFT(128, 93, want_next=True) = 1076` ops, yielding `y_93[j]` at scale `M_mid` (`M_sub` times the scale of `R_sub_inv`); (ii) loading `R_sub_inv[0..2]` (`3` loads) and running `ITFT(16, 3, tail_nz=True) = 49` ops directly recovers `y_93[0..2]` at exact scale `M_mid` with **zero** `M_sub`-scaling multiplications; (iii) the `q = 3` nonzero-tail offsets run `ITFT(128, 94) = 1073` and `FTFT(128, 94, 94) = 999`; and (iv) `FTFT(16, 3, 16) = 35` produces `R'_sub[0..2]` (`3` stores). Exact totals:
   - Fused in-place `O1 <-> O2` (`TOP7_FUSED`): `16,384 * (13*(93+1076+997+93+3) + 3 + 49 + 3*(93+1073+999+93+3) + 35 + 3 + 4) + 512 = 16,384 * 36,283 + 512 = 594,461,184` ops.
   - Standalone in-place forward (`TOP7_FWD_IP`): `16,384 * 19,027 + 512 = 311,738,880` ops (out-of-place `+ n' = 336,167,424`).
   - Standalone in-place inverse (`TOP7_INV_IP`): `16,384 * 20,290 + 512 = 332,431,872` ops (out-of-place `+ n' = 356,860,416`).
   - Graeffe pruned forward (`TOP7_GR_FWD`, stride-2 loads at `2` ops/load): `16,384 * (16,746 + 16,746) + 1,024 = 548,733,952` ops.

4. **Middle passes (`MID`, layers `7..18`):** Every pass of `k <= 7` layers (`2^k <= 128` values + `2^k - 1 <= 127` twiddles + `1` temp = `256` field regs; `2^k + 7 <= 135 <= 135` integer regs) uses the exact block-form charges of section 4.2: per `2^k`-point block, `2^k` loads + `2^k` stores + `3 k 2^(k-1)` butterflies + `3` control (4x unrolled) = `2*2^k + 3k*2^(k-1) + 3`; per group, `2^k + 8 + inv + c0_extra` twiddle-generation ops (`c0_extra = 0` on `O2`, `0` on `O1`), plus `40` pass control:

| chain / pass | radix `k` | groups | blocks/grp | ops/block (`2*2^k + 3k*2^(k-1) + 3`) | twiddles/grp (`2^k+8+inv+c0`) | pass total (`O1` fwd / inv; `O2` fwd / inv) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| full rows pass 1 | `6` | 93 | 4,096 | 707 | `72/73` (`O2`: `72/73`) | 269,322,832 / 269,322,925; 269,322,832 / 269,322,925 |
| full rows pass 2 | `6` | 5,952 | 64 | 707 | `72/73` (`O2`: `72/73`) | 269,744,680 / 269,750,632; 269,744,680 / 269,750,632 |
| partial nodes pass 1 | `4` | 3 | 1,024 | 131 | `24/25` (`O2`: `24/25`) | 402,544 / 402,547; 402,544 / 402,547 |
| partial nodes pass 2 | `4` | 48 | 64 | 131 | `24/25` (`O2`: `24/25`) | 403,624 / 403,672; 403,624 / 403,672 |
| **Total `MID`** | `[6, 6]` + `[4, 4]` | — | — | — | — | **539,873,680 / 539,879,776; 539,873,680 / 539,879,776** |

5. **Bottom pass (`BOT6`, layers `19..24`, `381,696` contiguous 64-point blocks in `23,856` aligned 16-block groups):** Each aligned 16-block group spans `1,024` points, strictly dividing node size `16,384` so `delta_j^-1` is constant across the group. Each 64-point block builds its `63` twiddles once in registers (`67` ops on `O1`; `67 + 0 = 67` ops on `O2`) and reuses them for forward (`6 * 32 * 3 = 576`) and transpose-inverse (`576`, via `V^T V = 64 diag(1, c J_63)` in `64 + 63 + 3 = 130 <= 256` field registers). Scaling uses one lookup of `c_(16q)^-1` per group (`6` ops on `O1`; `9 + 0 = 9` ops on `O2` including `delta_j^-1`) and `64` muls/block on `O1` (`65` on `O2`, including slot 0 by `delta_j^-1`). Keeping `573fb106`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra addr update on `O2`):
   - Fused `O1`: `381,696 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 23,856 * 6 + 20 = 381,696 * 1,670 + 143,156 = 637,575,476`;
   - Fused `O2` (bit 0): `381,696 * (67 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 23,856 * 9 + 20 = 381,696 * 1,992 + 214,724 = 760,553,156`;
   - Bit-1 extra on `O2` (`x_k = r_deep * omega_64^(bitrev_6(k))`, `k = 0` free, and `x_k B2'`): `2 * 24,428,544 - 381,696 = 48,475,392`;
   - Standalone forward: `O1 = 381,696 * 774 + 20 = 295,432,724`, `O2 = 381,696 * 774 + 20 = 295,432,724`;
   - Standalone inverse: `O1 = 381,696 * 838 + 143,156 = 320,004,404`, `O2 = 381,696 * 839 + 214,724 = 320,457,668`.

Montgomery powering, entry, and exit. Full standalone transforms sum their three stages: `TR_FWD_IP = 1,147,045,284` (`O1`) / `1,147,045,284` (`O2`), `TR_FWD_OOP = 1,171,473,828` (`O1`) / `1,171,473,828` (`O2`), `TR_INV_IP = 1,192,316,052` (`O1`) / `1,192,769,316` (`O2`), `TR_INV_OOP_O1 = 1,216,744,596`. Holding `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` and `k1 = -1/(N^3 g)` on `O1` (exact Montgomery product `Mont(A, B) = (A B + u g)/P1` of degree `< n'`, inverse scale `N = 2^25`):
- Entry: `g` to `O1` and `O2` = `1,171,473,828 + 1,171,473,828 + 140,000` (scratch alloc/zero-fill) = `2,343,087,656`; `g~ = delta_j^2 g` on `O2` = `1,491*5 + 6*24,428,544 + 20 = 146,578,739`; `A0` on `O2` (zero-fill `q` above `ell = 4,208,787` at `5`/word, in-place `O2` fwd, `8`/pt pointwise + `1,491*5 + 5,000`) = `1,443,584,876`; `A0' = delta_j A0` = `146,578,739`; `A0` to `O1` (`7*n'+2` copy + `TR_INV_IP_O2` + `TR_FWD_IP_O1` + `1,000`) = `2,510,815,410`. Newton reciprocal (`6,489,198,781`), `q` product (`1,910,411,988`), and `k1` batch inversion (`361,560,465`) are unchanged verbatim from `573fb106`.
- Squaring loop (`209` steps: `164` bit-0, `45` bit-1): one bit-0 step = `BOT6_O1 + MID_inv_O1 + MID_fwd_O2 + TOP7_FUSED + BOT6_O2 + MID_inv_O2 + MID_fwd_O1 + TOP7_FUSED + 20 = 4,746,557,932` (bit-1 adds `48,475,392` -> `4,795,033,324`); total = `994,212,000,428`.
- Exit: one `Mont(A, 1)` step (`18*n'` pointwise + `TR_INV_IP_O1` + `TR_FWD_IP_O2` + `1,000,000` frees/ctrl = `2,780,075,128`) and two in-place `O2` inverses (`2 * TR_INV_IP_O2 + 2 * n_grp6 + 100,000 = 2,385,686,344`) returning `kappa R` and `g` in coefficient form.

Total **row C = `1,090,239,544,521`** (summed term by term in Appendix E.1 and asserted identically in `verify_r5_top7_pallas.py`).

### 4.4 Stage D: the inversion-free half-gcd (the method of bradcush `b30de9bf`/`4bcabff8`)

`G = gcd(g, R - 1)` is computed by a recursive half-gcd on the normal remainder sequence that keeps every matrix in coefficient form and never inverts a leading coefficient (pseudo-division). A node `hgcd(a, b, k)` of budget `k = 2^j - 1` runs its first child (budget `2^(j-1) - 1`) on the top window, applies the child's matrix `M1`, `(c, d) = adj(M1)(a, b)`, makes one pseudo-division with a quotient of degree 1 (its remainder `e` only on the `2^j - 1` positions the second child reads), runs the second child (`M2`) and forms `M = M1 [[Q, 1], [b^2, 0]] M2`. The apply of a node is formed on the three rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), one transform of `n` points per row in the block form of 4.2 (the twist of the rows `Y + 1`, `Y - i` as a running product fused into the pass, 2 operations per point), and recombined by a 3-row CRT (22 operations per position); the product `M` on the two rows `Y - 1`, `Y + 1` only, recombined by the 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` (10 operations per position, the `1/2` folded into the `1/n` of the inverse). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the values of each child's matrix on the row `Y - 1` are reused by its parent, the values of `M1` from the apply are reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is one two-output pass (six loads, four multiplications, a subtraction, an addition and two stores over the operands), charged 20 per point as the direct whole-pair row of 0xplemonade's `ff21bd28` (read as text), and `2 + for8(n)` for the loop. The bodies of the two loops (eight positions each) are code (4.2). The base case is budget `2^6 - 1`, two remainder steps per pass.

The driver: while the degree `n` of `g` admits it, `k = 2^j - 1` is the largest with `2k + 1 <= n` and `k <= KMAX = 2^21 - 1` (the outer-step cap of weijiekoh `a78f526e`), `hgcd(k)` runs on the top window and its matrix is applied to `(g, R)` in place (`plan_apply`: the cheapest by charge of the plans (a), (b), (c), (d) below); from degree 254 down the schoolbook pseudo-division Euclid, then the normalisation of `G`. Every node works in one bump arena (allocation and release 10 operations each), `node_mem(j)` words at its peak (`33,554,176` at `j = 21`). On the normal sequence every length, parameter and allocation is a function of `m` alone: 31 outer steps (7 fixed-slot applies on `6,291,456` points, 14 in-place whole-pair applies on `8,388,608` down to `384` points, 10 in-place applies of plan (a) on `196,608` down to `256` points) and the Euclid from degree 141. The apply plans: (a) in place (the plans of our earlier entries): `g` and `R` folded or zero-extended in place to a `2^a`- or `3*2^a`-point transform in the block form of 4.2, the four entries of `M` transformed into a buffer of `4N` words, two pointwise loops per output, two inverses, `1/N` fused into the pointwise loop (the truncated transform of 4.3T on `n'` points, with the entries of `M` row by row of `2^16` points, is still offered and no longer chosen). (b) direct whole-pair and (c) fixed-slot, the apply plans of 0xplemonade's r = 10 entry `ff21bd28` (read as text, charged here), on a plan of `N = 2^a` or `3*2^a <= 3*2^21` points: the four entries of `M` (`k + 1` coefficients each) are transformed once into four matrix spectra of `N` words and the coefficient matrix is freed; `1/N` is formed by one inversion (`powcost(p - 2) + 2,310`); one fused pointwise pass forms both outputs from the two operand spectra (22 operations per point: 6 loads, 4 multiplications, 2 additions or subtractions, 2 stores, and the loop control), then two inverse transforms and the store of the outputs over `g` and `R` scaled by `1/N` (load, multiplication, store, loop: 8 per coefficient). (b) when `N >= lc = n - k + 1`: `g` and `R` are folded modulo `X^N - 1` into the two operand spectra (a copy, and 7 per folded coefficient); on the normal sequence `adj(M)(g, R)` has `lc` coefficients (its top cancels), so its cyclic product of length `N >= lc` is exact. (c) otherwise: the `lc` outputs in blocks of `B = N - k` from the top down; block `[s, e)` transforms the windows `g[s - k, e)` and `R[s - k, e)` (at most `N` coefficients; output `i` reads the operand coefficients `i - k .. i` only), the cyclic wrap reaches only the first `k` positions of the window, which are not outputs of the block, and the outputs are stored over `g[s, e)`, `R[s, e)`, which no lower block reads (20 control per block). (d) in place whole-pair (the in-place family of 0xplemonade's `390451a3` and `dc8bb986`, read as text, charged here), when `lc <= N <= lb` (`lb = la - 1` the length of the shorter array, so both arrays hold at least `N` words) on a plan of `N = 2^a` or `3*2^a <= 3*2^22` points: the four entries of `M` are transformed into four matrix spectra of `N` words as in (b); the coefficients of `g` and of `R` above `N` (charged as `la - N` each) are added onto their first `N` words in place (7 per folded coefficient and the loop) and the first `N` words of `g` and of `R` are transformed in place (the radix-3 stage and three rows of block-form passes for `3*2^a`, no copy and no zero fill); one fused pointwise pass forms both outputs over the two operand spectra (22 per point); two inverse transforms leave `c` over `g` and `d` over `R`, the `lc` outputs scaled by `1/N` (8 per coefficient); only the four matrix spectra are allocated (the coefficient matrix freed once they are formed). The transforms are those of 4.2: the radix-3 stage and the block-form passes for `3*2^a` points, a copy, a zero fill and the block-form passes for `2^a` points, in the passes of 1 to 7 layers of the split of 4.2.

The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division tests that its quotient has degree 1 (inside the fixed charge of each division: 30 per node division, 10 per base step) and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter (2 operations, twice per node), and a zero remainder also ends the trial; on any other case the trial ABORTs (section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The charges are those of 4.2 (expanded in Appendix E.2); the total is **row D = 354,378,608,236** (sections 6.3, 6).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^22)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(5) = 321`)

| row | what is charged | operations |
| --- | --- | ---: |
| init + setup + plan_invN + H/I (`T_fixed`) | verbatim from accepted `573fb106` | 3,521,088 |
| A (per trial) | verbatim from accepted `573fb106` | 1,228 |
| B (per trial) | `O1` `195`-op `L` with digit-factored root tables & folded `STAGE_B_SCALE` + `7 \| [6, 6] \| 6` truncated inverse | 11,185,059,767 |
| C (per trial) | `22` Graeffe steps (`75,501,640,059`), verbatim Newton/q/k1, `209` value-domain `7 \| [6, 6] \| 6` Montgomery steps, entry/exit (Appendix E.1) | 1,090,239,544,521 |
| D (per trial) | inversion-free half-gcd (`573fb106` verbatim, Appendix E.2) | 354,378,608,236 |
| E (per trial, cap) | `Z = 64` rounds, register-resident (`Appendix S`) | 12,603,760 |
| F (per trial) | verbatim from accepted `573fb106` | 1,687,238,500 |
| G (per trial) | two reference hashes (`573fb106` verbatim) | 7,452 |
| trial-loop | bookkeeping + ABORT reset (`573fb106` verbatim) | 1,012 |
| offline | declared cap (`preprocessing_log2 = 20`) inside `N_max` | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **1,457,507,585,564** |

Exact verification: `N_max = 1,457,507,585,564`, `log2(N_max / 321) = 32.0802110`, claimed **`time_log2 = 32.08022`** (`(N_max)^100000 < 321^100000 * 2^3208022`, verified in Appendix E.1).

### 6.1 Validation
Base runtime rules match accepted `573fb106`; every new `7 | [6, 6] | 6` `FTFT`/`ITFT`, sub-TFT, native `O2`, Stage-B root table & `STAGE_B_SCALE`, full multi-pass `TOP + MID + BOT6` forward & transpose-inverse identity, complete integer ledger, and exact 100,000th-power inequality are verified bit-exact over real 255-bit Pallas `F_p` by the standalone script in Appendix E.1.

### 6.2 Offline derivation
Preserves `573fb106`'s offline derivation plus `<= 260` new compile-time constants (`<= 88,000` ops), total `T_off <= 550,000 <= 1,000,000`, charged at full cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(22)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the pseudo-division of a node, each step of the base case and of the closing Euclid) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because a node of budget `2^j - 1` calls two children of budget `2^(j-1) - 1` and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the parameters of the outer loop (`k = 2^j - 1`, the largest with `2k + 1 <= n` and `k <= KMAX`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The method follows bradcush's notes (`b30de9bf`, whose source revises `4bcabff8`) and the outer cap follows `a78f526e`, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 5`, the charge of stage D for the normal sequence with the tests, `354,378,608,236`, outer step by outer step.

The `r = 5` trial (`~3.14 GB`, `~1.46e+12` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 391 words (256 field, 135 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^14` bytes. Under the H-NORMAL ABORT the stage-D live set is the normal-case walk: `g` and `R` (`n'` words each), the root tables of 4.3T kept from stage C, and per outer step the bump arena of `hgcd(k)` (`node_mem(j)` words, the matrix `M` at its bottom, the rest released after the call), then, for an apply of plan (b) or (c) of 4.4, four matrix spectra of `N` words at the high end of the pool (the coefficient matrix freed once they are formed) and two operand/output spectra of `N` words at the low end (`N <= 3*2^21`: at most `6 x 201,326,656` bytes with headers), for plan (d) the four matrix spectra alone (`N <= 3*2^22`), or for plan (a) the buffer of the four transforms of the entries of `M`; a trial with any other sequence ends after a prefix of these allocations (6.3). The stage-D live peak is `2,906,177,600` bytes, below the stage-C peak; the stage-D trace of Appendix E.3 has no event that raises the pool's high-water mark. The high-water mark is `3,129,708,480` bytes, reached in stage C (the four arrays of `n'` words of 4.3T, the batch buffer of `71,296` words and the tables of `1,521 + 16,384` words; each block with its 64-byte header: `4 x 781,713,472 + 2,281,536 + 573,056`), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `71,296` words that it frees: it adds no array and leaves the high-water mark unchanged. The only blocks of the walk that are not served by the pool are the four matrix spectra of the in-place apply of the 30th outer step (`N = 384` points, `12,352` bytes each with the header), which take slab class 14 (a slot of `2^14` bytes; slab area `65,536` bytes). Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `3,129,791,040` bytes (two-ended pool `3,129,708,480 + 128`, slab `65,536`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `781,713,472`; B `1,721,237,696`; C `3,129,708,480`; D `2,906,177,600`. With `5,567,340` bytes of code and static data (`200,028` of them for the three further copies of the unrolled block bodies and `53,984` for the first copies of the bodies new against the text of `f673b472`, 4.2; `1,368` for the two row bodies of the node of 4.4; `32,768` for the apply routines of 4.4; `76` for the table of the stage-D splits, 4.2; `28,672` for the program `L` with its call sites and its 75 literals, the root tables of Appendix B with their nest, the stage-E routine of Appendix S and the 64 further words of the offline derivation, at most `24,516`, Appendices L, B, S), the register file of the machine (391 words of 256 bits: 256 field and 135 integer address registers, 4.2; `12,512` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `3,135,437,004` bytes `= 2^31.546019`, claimed as `memory_log2_bytes = 31.54602` (rounded up at five decimals); the allocator walk of Appendix E is unchanged (its printed total is the footprint before the `28,672` bytes of Appendices L, B, S). No stored advice; the twiddle table of stage B and the root tables of stage C are built at run time and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

Additive accounting for this entry's `7 | [6, 6] | 6` transforms (zero replaced base code subtracted):
- Base accepted `573fb106` footprint (preserved pool walk, slab classes, register file `391` words, stack, and base code/static data): **`3,135,437,004` bytes**.
- Explicit `64`-byte-aligned table for the `1,491` words of `delta_j^-1 = P1(r'_j)` stored alongside `delta_j`: **`+47,744` bytes**.
- Conservative additive code & static data allowance for all new `TOP7`/`subTFT`/`MID`/`BOT6` straight-line block bodies and static constants (actual new code + static constants `< 320 KiB`, without subtracting any replaced `573fb106` transform code): **`+524,288` bytes (`512 KiB`)**.
- Total footprint = `3,135,437,004 + 47,744 + 524,288 = 3,136,009,036` bytes `= 2^31.5462826`, claimed **`memory_log2_bytes = 31.54629`** (verified by exact 100,000th-power inequality in Appendix E.1).

## 8. Review points, answered by location

1. Exact `n' = 24,428,544`, `ell = 4,208,787`, Newton reciprocal, quotient product, `k1` batch inversion, Stage D (`354,378,608,236`), premises `H-ONE`/`H-NORMAL`, `success_probability = 0.39209`, and all organizer experiments are preserved verbatim from accepted `573fb106`.
2. Every integer in Row B (`11,185,059,767`) and Row C (`1,090,239,544,521`) is derived explicitly in Sections 4.3G, 4.3T, and Appendix E.1 and checked identically alongside bit-exact Pallas `F_p` transform execution by `verify_r5_top7_pallas.py`.
3. Accepted `573fb106`'s pool/slab footprint (`3,135,437,004` B) is preserved verbatim with explicit `+47,744` B (`delta_j^-1`) and conservative `+524,288` B additive code/static data (`3,136,009,036` B, zero replaced code subtracted, Section 7).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: here `q = 0.3931` with a separate `H-NORMAL` allowance `delta = 0.001` (9.5), as in our accepted r = 9 entry `5b96dbb5`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1, 10.5.2.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(22)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(22)` and `R = S^((p-1)/2^23) mod g^(22)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(22)` nonzero on `O1`, which fails with probability at most `eps_g = 2^22 n' (D - 1) / p < 2^-181` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(22)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(22), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(22)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso <= 2.371e-15`, `eps_coin <= 1.404e-76`, `eps_g < 2^-181`: `q - delta = 0.3921`, and the value is `0.392099999999997628 >= 0.39`. The bound stays at or above `0.39` for every `delta <= 0.0030999` at `q = 0.3931`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso <= 2.371e-15`. Finite derivation: `G` divides `Y^((p-1)/2^23) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps `T = gcd(H, (X + a)^((p-1)/2) - 1)` when `1 <= deg T < deg H` and `H` otherwise (Appendix S), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 <= 2.371e-15`; the looser stated value `2.371e-15` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(22)` is the 22-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 24,414,062`) and `R_c = S^((p-1)/2^23) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-203`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g22-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (22 Graeffe steps, exponent `(p-1)/2^23`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g22` and `euclid-normal-n4-t2-g22` do the same at `m = 62, 312`. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 5`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g22-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 22 Graeffe steps, exponent `(p-1)/2^23`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n3-t24-g22 and -n4-t2-g22 compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the count of trials that return a pair is a reproducible observation consistent with the premise H-NORMAL (9.5). We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. Our runs of the six -l2-g22 entries with local seeds (one CPU; 6.2 to 6.5 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,183 of the 3,072 centres (0.385). Our runs of -n3-t24-g22 and -n4-t2-g22: 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count (here the number of trials whose sequences are all normal).

10.5.2 Organizer-counted good centres (H-ONE). euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), compute `G = gcd(g_c, R_c - 1)` with `R_c = S^((p-1)/2) mod g_c` (no Graeffe prefix; `deg G = k(c)`, the statement of H-ONE, which the prefix does not change, 4.3G) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed). Our runs of these three entries on local seeds (one CPU): 106 and 100 of 256 (3.3 s each) and 12 of 24 (4.8 s).

## Appendix E: rows C and D expanded, bit-exact Pallas verifier, and allocation walk

### E.1 Row C = 1,090,239,544,521

| part of stage C | operations |
| --- | ---: |
| plans, exponent, node constants (`delta_j` & `delta_j^-1`), two-level root table, zero-fill (`573fb106` + `2*1,491`) | 8,324,908 |
| Graeffe prefix (`22` steps of `3,431,892,700` + `659` alloc/free) | 75,501,640,059 |
| Newton reciprocal (`573fb106` verbatim) | 6,489,198,781 |
| product `q = floor(X^v P1 / g)` (`573fb106` verbatim) | 1,910,411,988 |
| `g` to `O1` & native `O2` (`1,171,473,828 + 1,171,473,828`) + scratch alloc/zero-fill (`140,000`) | 2,343,087,656 |
| `g~ = delta_j^2 g` on `O2` (`1,491*5 + 6*24,428,544 + 20`) | 146,578,739 |
| `A0` on `O2` (zero-fill `q` above `4,208,787`, in-place `O2` fwd, pointwise at `8`/pt) | 1,443,584,876 |
| `A0' = delta_j A0` on `O2` (`1,491*5 + 6*24,428,544 + 20`) | 146,578,739 |
| `A0` to `O1` (copy `7*n' + 2`, in-place `O2` inv `e=delta_j^-1`, in-place `O1` fwd + `1,000`) | 2,510,815,410 |
| `k1` on `O1` by chunked batch inversion (`573fb106` verbatim) | 361,560,465 |
| `209` squaring steps (`164 * 4,746,557,932 + 45 * 4,795,033,324`) | 994,212,000,428 |
| exit step `Mont(A, 1)` (`18*n'` pointwise + in-place `O1` inv + in-place `O2` fwd + `1,000,000` frees/ctrl) | 2,780,075,128 |
| two in-place `7 \| [6, 6] \| 6` inverses on `O2` (`R` & `g~`, `+2*23,856` group ops) + `100,000` frees/ctrl | 2,385,686,344 |
| stage bookkeeping | 1,000 |
| **row C** | **1,090,239,544,521** |

One bit-0 squaring step = `BOT6_O1 (637,575,476) + MID_inv_O1 (539,879,776) + MID_fwd_O2 (539,873,680) + 2*TOP7_fused (1,188,922,368) + BOT6_O2 (760,553,156) + MID_inv_O2 (539,879,776) + MID_fwd_O1 (539,873,680) + 20 = 4,746,557,932` (bit-1 adds `48,475,392` -> `4,795,033,324`).

**Standalone bit-exact Pallas `F_p` & full ledger verifier (`verify_r5_top7_pallas.py`):**

```python
#!/usr/bin/env python3
"""Bit-exact Pallas F_p & deterministic ledger verifier for Orchard Poseidon r = 5 (base 573fb106):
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
rng = random.Random(20261210 + 5)
omega128 = pow(5, (P - 1) // 128, P)
root0_o2 = pow(5, (P - 1) // 256, P)
for r0 in (1, root0_o2):
    rs = split_roots(128, r0, omega128)
    c = [rng.randrange(P) for _ in range(94)]
    A = c + [0] * (128 - 94)
    assert ftft_gen(A, 0, 128, 94, 94, r0, omega128) == 999
    assert A[:94] == [eval_poly(c, x) for x in rs[:94]]
    B = A[:94] + [0] * (128 - 94)
    assert itft_gen(B, 0, 128, 94, r0, omega128, False) == 1073
    assert B[:94] == [(128 * x) % P for x in c]
    cE = [rng.randrange(P) for _ in range(47)]; AE = cE + [0] * (128 - 47)
    assert ftft_gen(AE, 0, 128, 94, 47, r0, omega128) == 854 and AE[:94] == [eval_poly(cE, x) for x in rs[:94]]
    cO = [rng.randrange(P) for _ in range(47)]; AO = cO + [0] * (128 - 47)
    assert ftft_gen(AO, 0, 128, 94, 47, r0, omega128) == 854 and AO[:94] == [eval_poly(cO, x) for x in rs[:94]]
    if 3 > 0:
        M_sub, q_sub = 16, 3
        psi_big = pow(5, (P - 1) // (256 * M_sub), P)
        b256 = pow(psi_big, M_sub, P)
        e_sub = next(k for k in range(256) if pow(b256, k, P) == rs[93])
        sub_r0 = pow(psi_big, e_sub, P); w_sub = pow(5, (P - 1) // M_sub, P)
        sub_rs = split_roots(M_sub, sub_r0, w_sub)[:q_sub]
        C = [[rng.randrange(P) for _ in range(M_sub)] for _ in range(93)]
        CL = [rng.randrange(P) for _ in range(q_sub)] + [0] * (M_sub - q_sub)
        Y = [[0] * M_sub for _ in range(93)]; yn_v = [0] * M_sub
        for j in range(M_sub):
            v = [C[k][j] for k in range(93)] + [CL[j]] + [0] * (128 - 94)
            fo = ftft_gen(v, 0, 128, 94, 94 if j < q_sub else 93, r0, omega128)
            assert fo == (999 if j < q_sub else 997)
            for k in range(93): Y[k][j] = v[k]
            yn_v[j] = v[93]
        Rsub = list(yn_v); assert ftft_gen(Rsub, 0, M_sub, q_sub, M_sub, sub_r0, w_sub) == 35
        assert Rsub[:q_sub] == [eval_poly(yn_v, sr) for sr in sub_rs]
        kt = [0] * M_sub; recC = [[0] * M_sub for _ in range(93)]; recCL = [0] * q_sub
        for j in range(q_sub, M_sub):
            v = [Y[k][j] for k in range(93)] + [0] * (128 - 93)
            io, ynj = itft_gen(v, 0, 128, 93, r0, omega128, False, True)
            assert io == 1076
            for k in range(93): recC[k][j] = v[k]
            kt[j] = (M_sub * ynj) % P
        sa = Rsub[:q_sub] + kt[q_sub:]
        assert itft_gen(sa, 0, M_sub, q_sub, sub_r0, w_sub, True) == 49
        for j in range(q_sub):
            v = [Y[k][j] for k in range(93)] + [(sa[j] * inv(M_sub)) % P] + [0] * (128 - 94)
            assert itft_gen(v, 0, 128, 94, r0, omega128, False) == 1073
            for k in range(93): recC[k][j] = v[k]
            recCL[j] = v[93]
        for k in range(93): assert recC[k] == [(128 * x) % P for x in C[k]]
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
fD0 = 0x3d8a63413498ea10d01ec5a3bc7106382d152c057486fdb7dfe795da6ea4e687
OUTSCALE = 0x3b04da4c4762d1474ebac1974ca95db33bd1a107565d5024796a5e231ec9bd09
STAGE_B_SCALE = 0x10b1bc8e56f61900aa62b960273dbb5e5159ead5b2ec3f4bc599a66d66dcf8a3
assert (STAGE_B_SCALE * 2 * fD0 * (1 << 25)) % P == OUTSCALE
zeta = pow(5, (P - 1) // (1 << 26), P)
omega = (zeta * zeta) % P
assert pow(zeta, 1 << 25, P) == P - 1 and pow(omega, 1 << 25, P) == 1
b_digits = [(6, 47), (5, 32), (7, 128), (7, 128)]
tabs, tabs_i = [], []
bit_pos = 0
for idx_d, (bits_d, cnt_d) in enumerate(b_digits):
    t_arr = [pow(zeta, bitrev(t, bits_d) << bit_pos, P) for t in range(cnt_d)]
    ti_arr = [(STAGE_B_SCALE * inv(x)) % P if idx_d == 0 else inv(x) for x in t_arr]
    tabs.append(t_arr); tabs_i.append(ti_arr)
    bit_pos += bits_d
assert bit_pos == 25
rng_b = random.Random(20261210 + 5)
for _ in range(256):
    k = rng_b.randrange(24428544)
    s_val, t_val = 1, 1
    rem = k; sh = 25
    for idx_d, (bits_d, _) in enumerate(b_digits):
        sh -= bits_d
        d = (rem >> sh) & ((1 << bits_d) - 1)
        s_val = (s_val * tabs[idx_d][d]) % P
        t_val = (t_val * tabs_i[idx_d][d]) % P
    assert (s_val * s_val) % P == pow(omega, bitrev(k, 25), P)
    assert (s_val * t_val) % P == STAGE_B_SCALE

# (3) Full deterministic ledger reconciliation & exact 100,000th-power inequalities
def mid_cost(ng, rl, ms, inv_d, c0x):
    t = 0
    for k in ms:
        nb = rl // (1 << k); blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3; tw = (1 << k) + 8 + int(inv_d) + c0x
        t += ng * (tw + nb * blk) + 40; ng *= (1 << k); rl //= (1 << k)
    return t

n_pts, n_nodes, n_blk6, n_grp6 = 24428544, 1491, 381696, 23856
c0x = 0
MID_F1 = mid_cost(93, 262144, [6, 6], False, 0) + (mid_cost(3, 16384, [4, 4], False, 0) if 3 > 0 else 0)
MID_I1 = mid_cost(93, 262144, [6, 6], True, 0) + (mid_cost(3, 16384, [4, 4], True, 0) if 3 > 0 else 0)
MID_F2 = mid_cost(93, 262144, [6, 6], False, c0x) + (mid_cost(3, 16384, [4, 4], False, c0x) if 3 > 0 else 0)
MID_I2 = mid_cost(93, 262144, [6, 6], True, c0x) + (mid_cost(3, 16384, [4, 4], True, c0x) if 3 > 0 else 0)
assert (MID_F1, MID_I1, MID_F2, MID_I2) == (539873680, 539879776, 539873680, 539879776)
BOT6_O1 = n_blk6 * 1670 + n_grp6 * 6 + 20
BOT6_O2 = n_blk6 * (1992 + c0x) + n_grp6 * (9 + c0x) + 20
BOT6_B1 = 2 * n_pts - n_blk6
BOT6_GR = n_blk6 * 2375 + n_grp6 * 6 + 20
STEP_B0 = BOT6_O1 + MID_I1 + MID_F2 + 594461184 + BOT6_O2 + MID_I2 + MID_F1 + 594461184 + 20
STEP_B1 = STEP_B0 + BOT6_B1
GR_STEP = 548733952 + 2 * MID_F1 + BOT6_GR + MID_I1 + 356860416 + 40
assert (STEP_B0, STEP_B1, GR_STEP) == (4746557932, 4795033324, 3431892700)
ROW_C = (8324908 + 75501640059 + 6489198781 + 1910411988 + 2343087656 + 146578739
         + 1443584876 + 146578739 + 2510815410 + 361560465 + 994212000428
         + 2780075128 + 2385686344 + 1000)
assert ROW_C == 1090239544521
N_MAX = 3521088 + 1228 + 11185059767 + ROW_C + 354378608236 + 12603760 + 1687238500 + 7452 + 1012 + 1000000
assert N_MAX == 1457507585564
C_UNIT = 321; FOOTPRINT = 3136009036
assert (N_MAX ** 100000) < (C_UNIT ** 100000) * (1 << 3208022)
assert (N_MAX ** 100000) >= (C_UNIT ** 100000) * (1 << 3208021)
assert (FOOTPRINT ** 100000) < (1 << 3154629)
assert (FOOTPRINT ** 100000) >= (1 << 3154628)
print("ALL R=5 BIT-EXACT PALLAS & FULL LEDGER VERIFICATION CHECKS PASSED 100%!")
```

### E.2 Row D = 354,378,608,236

The driver of 4.4 makes 31 outer steps, each `hgcd(k)` (`k = 2^j - 1`, the largest with `2k + 1 <= n` and `k <= KMAX = 2^21 - 1`) on the top window, then the apply of its matrix to the pair in place on the cheapest plan of `plan_apply`; from degree `141` the schoolbook pseudo-division Euclid, then the normalisation of `G`. The `hgcd(k)` charge includes the fold and the two-output passes of the nodes (4.4).

| outer step | degree `n` | k | `hgcd(k)` charge | apply charge (plan, points) | step total (with the arena and buffer allocations) |
|---:|---:|---:|---:|---:|---:|
| 1 | 24,414,062 | 2,097,151 | 25,794,231,889 | 9,277,889,453 (fixed-slot `3*2^a`, 6,291,456) | 35,072,124,606 |
| 2 | 22,316,911 | 2,097,151 | 25,794,231,889 | 7,989,211,267 (fixed-slot `3*2^a`, 6,291,456) | 33,783,446,420 |
| 3 | 20,219,760 | 2,097,151 | 25,794,231,889 | 7,889,471,201 (fixed-slot `3*2^a`, 6,291,456) | 33,683,706,354 |
| 4 | 18,122,609 | 2,097,151 | 25,794,231,889 | 6,600,792,895 (fixed-slot `3*2^a`, 6,291,456) | 32,395,028,048 |
| 5 | 16,025,458 | 2,097,151 | 25,794,231,889 | 6,501,052,893 (fixed-slot `3*2^a`, 6,291,456) | 32,295,288,046 |
| 6 | 13,928,307 | 2,097,151 | 25,794,231,889 | 5,212,374,531 (fixed-slot `3*2^a`, 6,291,456) | 31,006,609,684 |
| 7 | 11,831,156 | 2,097,151 | 25,794,231,889 | 5,112,634,637 (fixed-slot `3*2^a`, 6,291,456) | 30,906,869,790 |
| 8 | 9,734,005 | 2,097,151 | 25,794,231,889 | 3,461,665,147 (in place whole-pair `2^a`, 8,388,608) | 29,255,899,380 |
| 9 | 7,636,854 | 2,097,151 | 25,794,231,889 | 2,530,501,640 (in place whole-pair `3*2^a`, 6,291,456) | 28,324,735,873 |
| 10 | 5,539,703 | 2,097,151 | 25,794,231,889 | 1,697,918,155 (in place whole-pair `2^a`, 4,194,304) | 27,492,152,388 |
| 11 | 3,442,552 | 1,048,575 | 12,001,622,769 | 1,211,738,594 (in place whole-pair `3*2^a`, 3,145,728) | 13,213,363,707 |
| 12 | 2,393,977 | 1,048,575 | 12,001,622,769 | 775,663,281 (in place whole-pair `2^a`, 2,097,152) | 12,777,288,394 |
| 13 | 1,345,402 | 524,287 | 5,565,821,745 | 380,348,893 (in place whole-pair `2^a`, 1,048,576) | 5,946,172,982 |
| 14 | 821,115 | 262,143 | 2,571,783,585 | 282,240,068 (in place whole-pair `3*2^a`, 786,432) | 2,854,025,997 |
| 15 | 558,972 | 262,143 | 2,571,783,585 | 179,703,085 (in place whole-pair `2^a`, 524,288) | 2,751,489,014 |
| 16 | 296,829 | 131,071 | 1,183,354,569 | 80,943,496 (`3*2^a`, 196,608) | 1,264,299,146 |
| 17 | 165,758 | 65,535 | 541,911,373 | 42,759,253 (in place whole-pair `2^a`, 131,072) | 584,672,970 |
| 18 | 100,223 | 32,767 | 246,791,551 | 31,848,874 (in place whole-pair `3*2^a`, 98,304) | 278,642,769 |
| 19 | 67,456 | 32,767 | 246,791,551 | 17,089,000 (`3*2^a`, 49,152) | 263,881,632 |
| 20 | 34,689 | 16,383 | 112,261,983 | 8,292,150 (`3*2^a`, 24,576) | 120,555,214 |
| 21 | 18,306 | 8,191 | 50,748,991 | 4,042,974 (`3*2^a`, 12,288) | 54,793,046 |
| 22 | 10,115 | 4,095 | 22,768,895 | 1,994,672 (`3*2^a`, 6,144) | 24,764,648 |
| 23 | 6,020 | 2,047 | 10,116,047 | 1,065,524 (`2^a`, 4,096) | 11,182,652 |
| 24 | 3,973 | 1,023 | 4,434,919 | 836,549 (in place whole-pair `3*2^a`, 3,072) | 5,273,812 |
| 25 | 2,950 | 1,023 | 4,434,919 | 514,404 (`2^a`, 2,048) | 4,950,404 |
| 26 | 1,927 | 511 | 1,906,499 | 417,777 (in place whole-pair `3*2^a`, 1,536) | 2,326,620 |
| 27 | 1,416 | 511 | 1,906,499 | 250,516 (`2^a`, 1,024) | 2,158,096 |
| 28 | 905 | 255 | 793,745 | 215,321 (in place whole-pair `3*2^a`, 768) | 1,011,410 |
| 29 | 650 | 255 | 793,745 | 123,844 (`2^a`, 512) | 918,670 |
| 30 | 395 | 127 | 317,511 | 107,216 (in place whole-pair `3*2^a`, 384) | 427,071 |
| 31 | 268 | 127 | 317,511 | 62,836 (`2^a`, 256) | 381,428 |

| part of row D | operations |
| --- | ---: |
| the 31 outer steps above | 354,378,440,271 |
| the schoolbook Euclid from degree 141 | 163,983 |
| the normalisation of `G` (inversion of the leading coefficient, scaling) | 2,653 |
| stage entry (bookkeeping) | 1,012 |
| stage exit (closing control, the frees of the root tables, `g` and `R`) | 317 |
| **row D** | **354,378,608,236** |

### E.3 Totals and the allocation walk of one trial

```
m = 24,414,062 | truncated point sets: n1 = 24,428,544 of N = 33,554,432 (TRC = 1491 of 2048 nodes) | squaring steps 209 of which with S: 45
stage C pass split {'a': 3, 'b': 6, 'mid': [5, 5, 6]} (256 field registers of the declared register file)
S_C = 1,266,659,004,655
  stage D outer step: deg 24,414,062, hgcd(2,097,151) 25,794,231,889, apply 9,277,889,453 on fix3 (6,291,456 points)
  stage D outer step: deg 22,316,911, hgcd(2,097,151) 25,794,231,889, apply 7,989,211,267 on fix3 (6,291,456 points)
  stage D outer step: deg 20,219,760, hgcd(2,097,151) 25,794,231,889, apply 7,889,471,201 on fix3 (6,291,456 points)
  stage D outer step: deg 18,122,609, hgcd(2,097,151) 25,794,231,889, apply 6,600,792,895 on fix3 (6,291,456 points)
  stage D outer step: deg 16,025,458, hgcd(2,097,151) 25,794,231,889, apply 6,501,052,893 on fix3 (6,291,456 points)
  stage D outer step: deg 13,928,307, hgcd(2,097,151) 25,794,231,889, apply 5,212,374,531 on fix3 (6,291,456 points)
  stage D outer step: deg 11,831,156, hgcd(2,097,151) 25,794,231,889, apply 5,112,634,637 on fix3 (6,291,456 points)
  stage D outer step: deg 9,734,005, hgcd(2,097,151) 25,794,231,889, apply 3,461,665,147 on inp1 (8,388,608 points)
  stage D outer step: deg 7,636,854, hgcd(2,097,151) 25,794,231,889, apply 2,530,501,640 on inp3 (6,291,456 points)
  stage D outer step: deg 5,539,703, hgcd(2,097,151) 25,794,231,889, apply 1,697,918,155 on inp1 (4,194,304 points)
  stage D outer step: deg 3,442,552, hgcd(1,048,575) 12,001,622,769, apply 1,211,738,594 on inp3 (3,145,728 points)
  stage D outer step: deg 2,393,977, hgcd(1,048,575) 12,001,622,769, apply 775,663,281 on inp1 (2,097,152 points)
  stage D outer step: deg 1,345,402, hgcd(524,287) 5,565,821,745, apply 380,348,893 on inp1 (1,048,576 points)
  stage D outer step: deg 821,115, hgcd(262,143) 2,571,783,585, apply 282,240,068 on inp3 (786,432 points)
  stage D outer step: deg 558,972, hgcd(262,143) 2,571,783,585, apply 179,703,085 on inp1 (524,288 points)
  stage D outer step: deg 296,829, hgcd(131,071) 1,183,354,569, apply 80,943,496 on p3 (196,608 points)
  stage D outer step: deg 165,758, hgcd(65,535) 541,911,373, apply 42,759,253 on inp1 (131,072 points)
  stage D outer step: deg 100,223, hgcd(32,767) 246,791,551, apply 31,848,874 on inp3 (98,304 points)
  stage D outer step: deg 67,456, hgcd(32,767) 246,791,551, apply 17,089,000 on p3 (49,152 points)
  stage D outer step: deg 34,689, hgcd(16,383) 112,261,983, apply 8,292,150 on p3 (24,576 points)
  stage D outer step: deg 18,306, hgcd(8,191) 50,748,991, apply 4,042,974 on p3 (12,288 points)
  stage D outer step: deg 10,115, hgcd(4,095) 22,768,895, apply 1,994,672 on p3 (6,144 points)
  stage D outer step: deg 6,020, hgcd(2,047) 10,116,047, apply 1,065,524 on p1 (4,096 points)
  stage D outer step: deg 3,973, hgcd(1,023) 4,434,919, apply 836,549 on inp3 (3,072 points)
  stage D outer step: deg 2,950, hgcd(1,023) 4,434,919, apply 514,404 on p1 (2,048 points)
  stage D outer step: deg 1,927, hgcd(511) 1,906,499, apply 417,777 on inp3 (1,536 points)
  stage D outer step: deg 1,416, hgcd(511) 1,906,499, apply 250,516 on p1 (1,024 points)
  stage D outer step: deg 905, hgcd(255) 793,745, apply 215,321 on inp3 (768 points)
  stage D outer step: deg 650, hgcd(255) 793,745, apply 123,844 on p1 (512 points)
  stage D outer step: deg 395, hgcd(127) 317,511, apply 107,216 on inp3 (384 points)
  stage D outer step: deg 268, hgcd(127) 317,511, apply 62,836 on p1 (256 points)
  stage D tail: schoolbook Euclid from degree 141, 163,983
S_D = 354,378,608,236
peak of the live set, stage A = 781,713,472 bytes
peak of the live set, stage B = 1,721,237,696 bytes
peak of the live set, stage C = 3,129,708,480 bytes
peak of the live set, stage D = 2,906,177,600 bytes
two-ended pool: blocks of more than 2^14 bytes; largest sum of the two ends after each stage (bytes): init 0, A 781,713,472, B 1,721,237,696, C 3,129,708,480, D 3,129,708,480; at most 10 blocks; 622 blocks examined in all
slab classes (class: peak number of live blocks): 14: 4; slab area = 65,536 bytes
arena = 3,129,791,040 bytes (two-ended pool 3,129,708,480 + 128, slab classes 65,536, stages E and later 16,896), memory = 3,135,408,332 bytes, log2 = 31.54601
stage D on the two-ended pool (blocks of more than 2^14 bytes): after init, A, B, C: low end 782,286,528, high end 781,713,472, live 1,564,000,000, largest sum so far 3,129,708,480
  stage D: 335 pool events (166 allocations, 169 frees) on 169 distinct blocks; the first 24:
  alloc #4              268,435,520 bytes pool L | live      1,832,435,520 | pool low      1,050,722,048 high        781,713,472 sum      1,832,435,520
  alloc #5              805,298,240 bytes pool L | live      2,637,733,760 | pool low      1,856,020,288 high        781,713,472 sum      2,637,733,760
  free  #5              805,298,240 bytes pool   | live      1,832,435,520 | pool low      1,050,722,048 high        781,713,472 sum      1,832,435,520
  alloc #6              201,326,656 bytes pool H | live      2,033,762,176 | pool low      1,050,722,048 high        983,040,128 sum      2,033,762,176
  alloc #7              201,326,656 bytes pool H | live      2,235,088,832 | pool low      1,050,722,048 high      1,184,366,784 sum      2,235,088,832
  alloc #8              201,326,656 bytes pool H | live      2,436,415,488 | pool low      1,050,722,048 high      1,385,693,440 sum      2,436,415,488
  alloc #9              201,326,656 bytes pool H | live      2,637,742,144 | pool low      1,050,722,048 high      1,587,020,096 sum      2,637,742,144
  free  #4              268,435,520 bytes pool   | live      2,369,306,624 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  alloc #10             201,326,656 bytes pool L | live      2,570,633,280 | pool low        983,613,184 high      1,587,020,096 sum      2,570,633,280
  alloc #11             201,326,656 bytes pool L | live      2,771,959,936 | pool low      1,184,939,840 high      1,587,020,096 sum      2,771,959,936
  free  #10             201,326,656 bytes pool   | live      2,570,633,280 | pool low      1,184,939,840 high      1,587,020,096 sum      2,771,959,936
  free  #11             201,326,656 bytes pool   | live      2,369,306,624 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  free  #6              201,326,656 bytes pool   | live      2,167,979,968 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  free  #7              201,326,656 bytes pool   | live      1,966,653,312 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  free  #8              201,326,656 bytes pool   | live      1,765,326,656 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  free  #9              201,326,656 bytes pool   | live      1,564,000,000 | pool low        782,286,528 high        781,713,472 sum      1,564,000,000
  alloc #12             268,435,520 bytes pool L | live      1,832,435,520 | pool low      1,050,722,048 high        781,713,472 sum      1,832,435,520
  alloc #13             805,298,240 bytes pool L | live      2,637,733,760 | pool low      1,856,020,288 high        781,713,472 sum      2,637,733,760
  free  #13             805,298,240 bytes pool   | live      1,832,435,520 | pool low      1,050,722,048 high        781,713,472 sum      1,832,435,520
  alloc #14             201,326,656 bytes pool H | live      2,033,762,176 | pool low      1,050,722,048 high        983,040,128 sum      2,033,762,176
  alloc #15             201,326,656 bytes pool H | live      2,235,088,832 | pool low      1,050,722,048 high      1,184,366,784 sum      2,235,088,832
  alloc #16             201,326,656 bytes pool H | live      2,436,415,488 | pool low      1,050,722,048 high      1,385,693,440 sum      2,436,415,488
  alloc #17             201,326,656 bytes pool H | live      2,637,742,144 | pool low      1,050,722,048 high      1,587,020,096 sum      2,637,742,144
  free  #12             268,435,520 bytes pool   | live      2,369,306,624 | pool low        782,286,528 high      1,587,020,096 sum      2,369,306,624
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 3,129,708,480 bytes
```

## Appendix L: the line program `L` (this entry; the form of mpjunior92 `5ae6d1c7`, listing form of `4c6dc4cf` Appendix L)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`. Every lane is held as its true value divided by a known nonzero scale; an S-box of a held lane is 3 multiplications and divides the true output by the fifth power of the scale, which the next linear layer absorbs, each output lane held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_k = z0 + a_k z1 + b_k z2 + k_k` (2 multiplications, 3 additions). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P = D` at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3), `h0 = x5 + n1 h1 + n2 h2` (from the old `h1`, `h2`), `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5`: 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 195` at `r = 5`. Every constant is a closed formula of the deployed constants (6.2).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x3b04da4c4762d1474ebac1974ca95db33bd1a107565d5024796a5e231ec9bd09`. Our program (standard library only) builds `L` from the organizer constants file, executes it with an operation counter, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 5: 195 operations executed each; also r = 0, 1, 3, 10 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2. At r = 10 it gives the `OUTSCALE` printed in `4c6dc4cf` L.2.

### L.3 Constants of `L` at r = 5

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
pf_a1 = 0x056843b97dddae3d7a2b7700b183fcc8ee3c980877b43443208df496048ae660
pf_b1 = 0x2fd9d2701b436291393cabc36cdfa1fbcd3d2b232c7f72620e7cecb6300d6e95
pf_a2 = 0x16acf09f2b76a5e57f323de5c67e245a9135244acc705555319139a76b92e96b
pf_b2 = 0x0cf09b10a4a47376a1da95893a406263dfa04ac849b9173722a4160b7ac92c5a
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x0150debac3f0266464a3c1b65c8d22ab4af610a2c8fecb700a65196280bd9701
p0_n2 = 0x09bb45335bc21a589e14b0d48b80810788b95805c4db17264f6c4daa0c29c406
p0_v1 = 0x20c5a9f8591309427b53865ba78f7afd6ef13ea771b6626357334dafcd7de723
p0_v2 = 0x23861cdec5c0797a4de12420c57418ffe8acc112842b714b88b240a29c6bb20b
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x1d7f3490c813f945184daecf3fc6cd5b4eff3f426c7925458acb147f6ffa3841
p1_n2 = 0x27cd771fae83deaca39bf3a0cf454e06264e7c9c549c317cb6f4c6d50b89de37
p1_v1 = 0x270717abafe0f8adfea5b5ea79071b3537427281383cc8d1d10a1ad0c73a7381
p1_v2 = 0x0becd39750a32a5bc9531cb46537637807b5bfd5458dbc002d9f1c10de99b292
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x0ef9564641f8bc032ed26fec5d7204312a0098bbbfca77a3a20ca38f770376b1
p2_n2 = 0x3d7cc5fa94b85ff25e33e4ee71eb8da439dc502d06baf339b461e3f087a88a49
p2_v1 = 0x0a6a9ca9e4d631f412ccc2ef72920cf7c357d41bdc5eb074ae677b2bd272eda2
p2_v2 = 0x05fb782ad558098a2176f3af013f352b6f7b9de1314de8016466257700f0e7c6
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x2c70049cb970e97efbb0980abc4725622d6aa5f04477e546dff03e6013076354
p3_n2 = 0x342d53bfdd99100d2ec4b373f6c27ca5cd2f200cfca3ec48022212be2c34a8e6
p3_v1 = 0x2e8364aa898745ef5ee93c31fc6cae534fc6dbbecaf9db219d46e483b35b8470
p3_v2 = 0x0634fcc189679fedfe140f8d02b546560df4c66406a33f1ac24be0bdf35aa781
p4_k = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
p4_n1 = 0x3abde54c29589b2167c2e32a5d2b052a331b2252de37e91f44ac6ba51f7d2c1e
p4_n2 = 0x2144ccf661e16a7c4d5715e136c8121435a38512716ddafcf8327c65ebabc6cf
p4_v1 = 0x322de1c36fdcc5f5df026d9cd3462ec4cc0fb86304aff492586cc5c668ca29f8
p4_v2 = 0x34c5885af3476c9a4c2f9d891bbb34a41714ee0c1852b1091b3cd98201613b5f
x_k0 = 0x1cc681ff1b551c10a7a4f50c7e8e8d930471b6efc158b8e62d62b5c2ae9e9e11
x_k1 = 0x103ff3b557ddef5abc4d2a6470c25adf357f4abed7ab239bc7de9187addf5e65
x_k2 = 0x388dc064035f4ccbbedc72973bb9acf262e8238a6bc769096f0e8a48cde8be9b
r60_a0 = 0x27db26d6319d1053d0fb8187b6d011dc7759196721f9e51cdea070f77e713152
r60_b0 = 0x3dd1a9c4cf21fe25a88665dc2e95716b0cd27e0f5131da4223c45f4cd183afe3
r60_k0 = 0x161e73e3041493ca141481e15d2f104782df6625923371ff5d82ffd44f9310ed
r60_a1 = 0x1f0e3ddfda5886b6f8572da2a6bc003dedd86653fec12a613e75889176a1c658
r60_b1 = 0x1f9f3b9673cd66bd4dca71417e4ee3de4c2057e63ab51475b7c7740c7d4049e2
r60_k1 = 0x187259505547bd059cf70bc33b91d605d83cc429e9170fbec70e12fe76294797
r60_a2 = 0x0cdb31c73de164a6d3177d83af774897ac7cfd23ff43f9845b3e25fa124777c5
r60_b2 = 0x0316e65f6867e76caaba441b60918c0786668fbece8ba6a47f922aa11cb1047d
r60_k2 = 0x2df1813844cdf6044f98845215e2ddd8807287bcdf2c5b726b12c2a58d80d0c6
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x070d1fc5c9e163d62bb8e3ae11b7f6ca07bf63c64a74a8380dd9ddc4f8abfeb8
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x340a2e595e66931c2d612a064f6771b71af4e99644bdf09ad4eb4e18e49ff10d
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x1040344a883cb42d55b8b07af3f4f6c2e27b960a88365ad339630790844a097c
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x3cf43ef257d769dd4c3dd9a8951aa32ccd65b5cf9513da0ec823de4e6bdc9d49
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x2b9a13d4cf08daa595df0ee48e182de3638fb83ab15cb8d97b96ba77ceb77927
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x145f0fbf0afc64867daa5e3e922bc73ac8aa614c3dfc6c797a0c9a31569a893f
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.4 Listing of `L` at r = 5 (195 operations; `x` is input and output; `e1`, `e2` and the other names below are the constants of L.3)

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

## Appendix B: the stage-B point loop on digit-factored bit-reversed root tables on `O1` (`n' = 24,428,544`)

Digits `[(6, 47), (5, 32), (7, 128), (7, 128)]` (bit widths summing to `25`, `670` table words total, `STAGE_B_SCALE = 0x10b1bc8e56f61900aa62b960273dbb5e5159ead5b2ec3f4bc599a66d66dcf8a3` folded into `A_0'`) satisfy `s^2 = omega^(rev_25(k))` and `s * t = STAGE_B_SCALE` at every `k < 24,428,544` (verified bit-exact over Pallas `F_p` in Appendix E.1). Exact Stage B ledger:
- Digit loop: `12` setup + `digit 0 (6 bits, span 524,288): 47 iters * 5 = 235; digit 1 (5 bits, span 16,384): 1,491 iters * 7 = 10,437; digit 2 (7 bits, span 128): 190,848 iters * 7 = 1,335,936; inner digit 3 (7 bits): 24,428,544 pts * (390+18) = 9,966,845,952` = `9,968,192,572` ops;
- Root table build (`16,000`), two-level root table (`99,304`), alloc/plan (`6,000`), out-of-place `7 | [6, 6] | 6` inverse (`1,216,744,596`), monic check + cleanup (`1,295`) -> **Row B = `11,185,059,767`** ops.

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `5ae6d1c7`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
