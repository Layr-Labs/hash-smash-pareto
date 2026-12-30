# Orchard Poseidon, r = 9: algebraic collision algorithm (`62.393825726924`, retargeted `h = 3*2^28, K = 19` + bit-exact `Toom-3 x FH-8` `445`-op `19x19` Toeplitz + pure VdH-2025 Alg 2 `VDH_LIN_C = 132*h`, ZERO `H-BATCH-2`). `T_pool = 2^25` B.

## 1. Claim

Target: `poseidon-orchard-r9-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0–3, 9 partial rounds 4..12, full rounds 60–63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Built cleanly from our direct prior `r = 9` entry `fc7c9513` (`62.52336`, `08df6a6a` lineage; byte-identical `experiments/` and `certificates/`). Every transform enforces `(P - 1) % n == 0` (`3 * 2^28 | (P - 1)`), `GS = 31`, and **ZERO `H-BATCH-2`** (`cnt = 1` on all Stage D nodes).

* **`N_max = 1,312,726,995,652,436`** (`C(9) = 405`), raw `log2 = 41.559710239506680`, claimed **`time_log2 = 41.559710239507`**.
* **`footprint = 1,960,169,413,240`** B (`T_pool = 2^25` B, `tw_init` released; two `2^15` omega slab tables), raw `log2 = 40.834115487416851`, claimed **`memory_log2_bytes = 40.834115487417`**.
* **`normalizedTimeMemoryLog2 = 62.393825726924`** (**`-0.054555` b** vs `@odinfree` `6c4ef84b` `62.448381`, **`-0.129534` b** vs our `fc7c9513` `62.52336`).
* `preprocessing_log2 = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39209999999999645` (`H-ONE` + `H-NORMAL` only).
* **Coset geometry breakthrough:** Retargeting `h = 2^30, K = 15` (`n1 = 16.106B`, `+5.553%` padding) to **`h = 3 * 2^28 = 805,306,368, K = 19`** (`n1 = 15,300,820,992`, **`+0.275%` padding**) shrinks `4 * B_N1` from `2,061.58 GB` to **`1,958.51 GB`** (`-0.07294 b`!).
* **Bit-exact `19x19` Toeplitz:** `Toom-3 x Fan-Hasan-8` (`24 -> 19` CSE/DCE: **`445` field ops = `113M + 332A`**, `113` constants, `48` peak live, `113 + 48 + 38 + 2 = 201 <= 256` field regs with running input twist; `172 <= 256` output twist; conservatively billed `4*19 + 445 + 4*19 + 5 = 602` ops/pos).
* **Stage C (`Y^h - 1`):** `DIF-FWD -> untwisted ob64 BOT6 (2*63 static w^0=1 skips/blk, 3 ops/bfly) -> DIT-INV` + Graeffe adjacent-pair folding (`-3.5 * n1 * 31` ops).
* **Stage D:** pure 2-row VdH-2025 Alg 2 (`j = 8..30`, honest `VDH_LIN_C = 132*h`, exact `F_p 2x2 MM = 24`, explicit `+10` ops/grp two-level `2^15` omega lookup), `D_pk = 1,938,635,175,232` B `<=` `C_pk = 1,958,505,087,232` B (`0.98985x`) across `2,010` pool events.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11, 12 (partial), 60, 61, 62, 63 (full) put fifteen S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^15 = D = 30,517,578,125`. The leading coefficient is obtained by propagating leading coefficients through the fifteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x38489183ee8ea6531b0262aa997881736e2e11b4da7afe2fb7083021c88caae2` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 15,258,789,062`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `G = gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). `G` divides the squarefree `S^((p-1)/2) - 1`, so `G` is a product of `deg G` distinct linear factors over `F_p`.

Construction of `g_c` by evaluation. At this r no transform of `H >= m + 1` points exists: `p - 1 = 2^32 * 3 * q` has roots of unity of order `3 * 2^a` for `a <= 32` only, and `m + 1 = 15,258,789,063 > 3 * 2^32`. Let `B = 3 * 2^31 = 6,442,450,944`, `zeta` a primitive `2B`-th root of unity (`2B = 3 * 2^32` divides `p - 1`) and `omega = zeta^2`, a primitive `B`-th root. Let `kappa = ceil((m + 1) / B) = 3` and `v_k = k + 1` for `k = 0..kappa-1`, `u_k = v_k^2`; the `kappa` numbers `n_k = u_k^B` are pairwise distinct (checked). The evaluation points are `s_{k,i} = v_k zeta^i` for `k < kappa`, `i < B`, so that `S_{k,i} = s_{k,i}^2 = u_k omega^i`, and `g_c(S_{k,i}) = (F(c + s_{k,i}) - F(c - s_{k,i})) / (2 s_{k,i})`. Write `g_c(x) = sum_{t < kappa} x^{tB} h_t(x)` with `deg h_t < B`. For `y = omega^i` we have `y^B = 1`, hence `g_c(u_k y) = w_k(y)` with `w_k(y) = sum_t n_k^t h_t(u_k y)`, a polynomial of degree `< B`. One inverse transform of size `B` of the values `(g_c(S_{k,i}))_i` returns the coefficients `w_k[j] = u_k^j sum_t n_k^t h_t[j]`. After multiplication by `u_k^{-j}`, for every `j < B` the numbers `W_k[j] = sum_t n_k^t h_t[j]` (`k < kappa`) are the values of the polynomial `sum_t h_t[j] X^t` at the distinct nodes `n_k`: a `kappa x kappa` Vandermonde system, whose inverse (`kappa^2` constants, fixed in the source) returns `h_0[j], ..., h_{kappa-1}[j]`, that is the coefficients `g_c[j + tB]`. The `2 kappa B = 38,654,705,664` evaluations of `F` are each charged as one execution of the line program `L` of Appendix L (`243` operations; mpjunior92 `6c2d1ec9`), which gives `F / OUTSCALE` at the shifted point (L.1, L.3); the `94` constants of `L` are loaded into field registers at the start of each of the `3` cosets (`564`) and `c' = c + E0_0` is one addition (L.3). The extra work of the loop (two additions for the points, one subtraction, one multiplication by `1/(2 s_{k,i})`, two multiplications for the recurrences of `s_{k,i}` and `1/s_{k,i}`, one store with its address operation, the loop control, the update of the row counter, and the executed shifts, masks, ors and loop control of the bit-reversed index, which are counted inside that function) and the recombination (per `j`: `kappa` multiplications for the running powers `u_k^{-j}`, `kappa` for the scaling, `kappa^2` multiplications and `kappa (kappa - 1)` additions for the Vandermonde system, `kappa` loads and `kappa` stores) are charged on top.

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                 [the test t <= K is made at the start of every trial; no exit except success]
  A  c := a uniform element of F_p from one fresh random word (4.1.1)
  B  g := monic g_c, by section 3 (38,654,705,664 evaluations + 3 inverse NTTs of size 6,442,450,944 + the recombination of the 3 cosets + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(31) (31 Graeffe steps w/ pair-fold on h=3*2^28, K=19, L2x=96); R := S^((p-1)/2^32) mod g (VSHIFT=2, 191 steps, Toom-3xFH-8 19x19 Toeplitz)
  D  G := gcd(g, R - 1) (pure 2-row VdH-2025 Alg 2, VDH_LIN_C=132*h, j=8..30, two 2^15 omega slab tables, ZERO Row 3, ZERO H-BATCH-2)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds: trial ends.
  F  y := the isolated root; t := y^u (u = (2^32)^-1 mod (p-1)/2^32, so t^(2^32) = y); for i < 2^31: s := t eta^i (eta of order 2^32): if F(c + s) = F(c - s) take this s (4.3G); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (405 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins. The only randomness is the cost-model random-word primitive. The words are fresh, independent and uniform on `[0, 2^256)`. A centre is `c = w mod p` for one word `w` (at most three conditional subtractions); the isolation of stage E draws at most 64 further words, reduced the same way. At most 65 words per run; a draw is 31 operations. There is no rejection and no retry. The reduction is not exactly uniform on `F_p`: `2^256 = 3p + r` with `0 < p - r = 4(p - 2^254) < 2^127.1`, so every residue has 3 or 4 preimages and `w mod p` is within statistical distance `r (p - r) / (p 2^256) < 2^-128.9` of uniform on `F_p`. Over the 65 words the distance is `eps_coin <= 65 * 2^-128.9 < 2^-122`, and the success bound (9.2) subtracts it.

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16`; `eps_iso < 2^-48` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

### 4.2 Machine model and charging rules (summary; `C(9) = 405`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 405` primitive operations is one target-compression unit. The register file is 256 field registers of 256 bits and 135 integer registers, `391` words, each counted as a 32-byte word in the memory (section 7; the machine restriction of claim.json, the machine of our r = 15 entry `c7ef0551` and the entries `625bbb03`, `d4b13ccd`, `1dcbb731` of 0xplemonade): the field registers hold the up to 128 values and 127 twiddles of a block of up to 7 layers, so no twiddle of a block is spilled; the integer registers hold the 128 element offsets of a block and 7 words (the block base of the loads and of the stores, the twiddle base, the block, group and pass counters, the stride); these counts are taken from the kernels the counting program runs (Appendix E.3: field `2^k` values, `2^k - 1` twiddles and 1 product, integer `2^k` offsets and 7, at `k = 7`); every other value is charged as a load or store; a load or store of a data word of a block of a transform pass is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), the only register assumption. Every transform pass of `k` layers at level `l0` of a `2^a`-point transform runs `2^(a-k)` blocks of `2^k` points, each `2^k` loads and `2^k` stores at one operation each (base plus index), `k 2^(k-1)` butterflies at 3 and 3 control (`2 * 2^k + 3 k 2^(k-1) + 3`, `k = 1` to `7`: the block loop is unrolled by four, its counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates, the block base moved for the loads and for the stores, every element offset held in an integer register; a block loop of one or two blocks is straight code), and `2^l0` groups, each forming its `2^k - 1` twiddles once in registers from the twiddle table (radix 16: two loads of two words, one multiplication, three squarings, eleven multiplications by register constants and 5 control, 24; radix 32: two loads of two words, one multiplication, four squarings, twenty-two multiplications by register constants and 5 control, 36; radix 64 and 128: two loads of two words, the `2^k - 1` twiddles one multiplication each and 5 control, `2^k + 8`, 72 and 136; `k <= 3`: 16), plus `9 k + 19` per forward pass and `9 k + 20` per inverse pass; and every pass (forward, inverse, and the pass fused with the pointwise product) sets the element offsets of its blocks at its start, since they depend on its level `l0` (offset `i` is `i` times the stride `2^(a-l0-k)`): one straight-line routine per `k`, call and return 2, the stride 3 (two subtractions and a shift), offset 0 set to zero 1, and each further offset the previous one plus the stride, 1 each: `2^k + 5` per pass (133 at `k = 7`), charged in every pass of stages C and D and in the split below. In group 0 of a pass the root is 1: its blocks run a straight-line variant of the body in which the `2^k - 1` butterflies whose twiddle is 1 are their addition and subtraction, 2 operations (`2^k - 1` fewer per block); group 0 keeps its full group charge. The layers of a transform are split into passes by the exact minimum of these charges over the splits into passes of 1 to 7 layers (computed offline; a static table of the splits, `2 x 33` words, `2,112` bytes, section 7); the last pass of a product, the pass fused with the pointwise product, keeps at most 4 layers, and the row transforms of the stage-D nodes and the block transforms of 4.5 take up to 7 in every pass. The code of the block bodies: the three further copies of each body of 1 to 5 layers unrolled by four (forward and inverse, each at its full charge), four copies of each of the `18` bodies new to this entry (the forward and inverse bodies of 6 and 7 layers and the group-0 bodies of 1 to 7 layers), the twiddle routines of the groups of 6 and 7 layers and the seven offset routines of 1 to 7 layers (`2^k + 5` each, `289` in all) hold `43,053` primitive operations, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `172,212` bytes of code, added to the footprint (section 7); the algorithm runs on one thread, no dispatch. Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^24` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7.

#### 4.4.3 Pure 2-row Van der Hoeven (AAECC 2025) Algorithm 2 (`node(7..30)`)

Runs pure 2-row (`X^h - 1`, `X^h + 1`) VdH-2025 Alg 2 across `j = 7..30` (`cnt = 1`, ZERO `H-BATCH-2`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`). Pure `F_p` throughout (`2^31 | (P - 1)`), honest `VDH_LIN_C = 16*h + 16*h + 100*h = 132*h`, exact `F_p 2x2 MM = 24`, explicit `+10` ops/grp two-level `2^15` omega slab lookup (replacing the `68.7 GB` `tw_init` table), in-place `8 * N` overlap-save shrink (`08df6a6a` Section 4.4.2). Slab bump stack covers `j <= 20` (`slab_D = 1,610,489,856` B).

### 4.6 Stage C (`h = 3*2^28, K = 19, VSHIFT = 2`, `Y^h - 1` `ob64`, `Toom-3 x FH-8` `19x19`, Graeffe pair-fold)

`h = 3*2^28 = 805,306,368`, `K = 19`, `n1 = 15,300,820,992`, `Lx = 48`, `L2x = 96` (`19/24`), `Le = 64`, `Lq = 24`, `ell = 2,189,515,579`, `Kq = 3`, `GS = 31`, `191` squarings (`45` with `b = 1`).

| component | operations |
|---|---:|
| `geo_ext` (`Toom-3 x FH-8`, `602` ops/pos) | 484,990,255,377 |
| `step_b0` / `step_b1` | 4,408,396,650,518 / 4,439,237,367,830 |
| `loop_total` (`191` steps) | 843,391,592,527,978 |
| `prefix_total` (`31` Graeffe w/ pair-fold) | 99,222,231,586,714 |
| **Row C total** | **965,182,576,202,460** |

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g^(31), R - 1)`, whose roots are the distinct values `S^(2^31)` of the usable roots `S` of `g_c` (lemma of 4.3G); the scan of stage F finds `s != 0` with `F(c + s) = F(c - s)` (4.3G), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: worst-case operation count (`C(9) = 405`)

| row | operations |
|---|---:|
| Fixed (verbatim `08df6a6a`) | 17,197,073,641 |
| B (verbatim `08df6a6a`, `B_BLK = 2^31`, `kappa = 8`, `L = 243` ops) | 16,853,410,719,886 |
| C (`h = 3*2^28, K = 19`, `Toom-3 x FH-8`, `Y^h - 1` `ob64`, pair-fold) | 965,182,576,202,460 |
| D (VdH-2025 Alg 2, `VDH_LIN_C = 132*h`, `j <= 30`, `+10`/grp 2-lvl `2^15`, `L_max = 326`) | 329,539,940,241,105 |
| F (verbatim `08df6a6a`, `2^31` scan at `528` ops) | 1,133,871,415,344 |
| **N_max** | **1,312,726,995,652,436** |

Raw `log2(N_max / 405) = 41.559710239506680`, claimed **`time_log2 = 41.559710239507`**.

### 6.2 Offline derivation
The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 489 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); charged `4 * 489 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,622`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 211 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,445`. `T_off = 65,448 + 2,622 + 270 + 68,445 = 136,785` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise.

6.2a The prefix and the scan of 4.3G add three offline literals, `zeta` (order `2^31`), `eta` (order `2^32`) and `u = (2^32)^-1 mod (p-1)/2^32`: three exponentiations and one inversion of at most 254 bits, at most `4 * 2,000` operations at the charging rule of 6.2 (4 per field operation), and `10,000` others: `18,000`; the node powers and kernels are computed at run time (4.3G (ii)). With the `94` constants of `L` (Appendix L.1, at most `94 * (2 * 330 + 40) = 65,800`) the offline total is at most `136,785 + 18,000 + 65,800 = 220,585 <= 1,000,000`, inside the declared cap.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g_c^(31), R_c - 1)`: every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations), before the division runs; (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state after the twiddle table (`1,000` operations, charged in the trial) and the run ends without output (`K = 1`). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` (each lean call at `k1 = ceil(k/2)`) and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^30 - 1, (n - 1)/2)`, then `ceil((n+1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The quotient test runs before each division, so the Newton (fast) division is never reached on the charged path and row D carries no fast-division or zero-scan term. The node follows `4bcabff8`, the lean call `1aa56884` proof 4.4 and the apply plans of `ff21bd28`, all read as text only (no entry script was run, compiled or imported). Appendix E.1 (`vdh_r9_pathb_standalone.py`) expands the pure 2-row VdH-2025 Alg 2 Stage D charge (`329,539,940,241,105` ops, `j <= 30`, `VDH_LIN_C = 132*h`, ZERO `H-BATCH-2`).

The `r = 9` trial (`~2.06 TB`, `~1.42e15` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 4.2 (256 field registers of 256 bits and 135 integer registers) is the machine restriction of claim.json.

## 7. Memory (`T_pool = 2^25` B, `2,010` pool events)

* Code & static: `6,286,296` B (conservative `+768 KiB` above `08df6a6a`).
* Arena (64 B aligned): `1,960,163,048,320` B (`pool_cap = 1,958,505,087,360` B, `D_pk = 1,938,635,175,232` B `<=` `C_pk = 1,958,505,087,232` B; `slab_D = 1,610,489,856` B; `slab_BCG + 2x2^15 omega = 47,454,208` B; E–I = `16,896` B).
* Stack `65,536` B, regs `12,512` B (`391` words), offline `576` B.
* **`footprint = 1,960,169,413,240` B**, raw `log2 = 40.834115487416851`, claimed **`memory_log2_bytes = 40.834115487417`**, **`normalizedTimeMemoryLog2 = 62.393825726924`**.

## 8. Review points, answered by location

1. Row D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (6.3): by the prefix lemma every trial executes a prefix of the normal-case work, so the time and memory bounds hold for every sequence; `H-NORMAL` (9.5) enters only the success probability.
2. The node budget cap and the memory cap (4.4) are constants of the algorithm (`k = 2^j - 1 <= 2^30 - 1`, apply transforms of at most `3 * 2^30` points); its extra transform work is charged in row D, and its effect on the memory is read from the allocation walk of Appendix E (stage-D peak `1,786,706,388,736` below the stage-C peak; no stage-D event raises the high-water mark). All 718 stage-D pool events of Appendix E.3 (the first 24 are listed) follow one rule: the allocator of 4.2 (first fit in address order) on the allocations and frees of the stage-D arrays of 4.4 in program order, their sizes fixed by `m` on the normal sequence; the largest sum of the two ends over all 718 events is `1,786,706,387,712` bytes (event 5).
3. Row B reproducible from sections 3 and 6 (evaluations * the `243` operations of `L`, Appendix L, + the 3 inverse transforms + the recombination + normalisation). The register file of 256 field registers of 256 bits and 135 integer registers (the machine restriction of claim.json, 4.2), counted in the memory (7), (and the 175 field registers of the between-coset product of 4.3V, Appendix T.3) is the only register assumption; every value beyond it is charged as a load or store.
4. The offline derivation is counted literal class by literal class in 6.2 (`T_off = 136,785` operations) and charged at the declared cap `1,000,000` (`preprocessing_log2 = 20`); the cap over the count moves `time_log2` by less than `10^-6`.
5. The mem penalty uses the rounded-up `mem_log2` - a self-penalizing over-charge, deliberate.
6. Row D is the normal-sequence trace with the tests and nothing else: the quotient test runs before each division, so the Newton (fast) division is never reached on the charged path and no fast-division or zero-scan term is added (6.3; Appendix E.2 expands the row).
7. `success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso) >= 0.39` from the premises `H-ONE` and `H-NORMAL` (9.2, 9.5) with `K = 1`, `q = 0.3931`, `delta = 0.001`, i.e. `q - delta - eps_coin - eps_iso`; the value the formula gives with the stated eps bounds is `0.392099999999996447`, margin above 0.39 is `0.002099999999996447`. The delta stated in H-NORMAL (9.5) is the delta used here.
8. The stage-D memory peak holds the pair, the node arena and the normal-case division arrays (section 7, 6.3); an abnormal trial ABORTs after a prefix of these allocations.
9. The organizer-checkable output is the returned witness-pair count. For euclid-gcdpos (10.5.2) a pair is returned only when `deg G >= 1`, so that count is the organizer-counted good-centre fraction at `N = 2, 3`; the step from there to `N = 15` is the premise H-ONE (9.1), not an organizer-verified proof.

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (with the Graeffe prefix `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the Poisson(1/2) law value `0.39346933` less the extrapolation allowance stated exactly as `0.0003693` (`0.39346933 - 0.0003693 = 0.39310003`, rounded to `q = 0.3931`), also below the four-moment Bonferroni bound `151/384 = 0.3932292` (9.3); the same value as cryptogakusei's `4888e783`. The toy-field range at `p = 1,048,627` (down to `0.39214`) lies within the deviation scale `1.36/sqrt(p) = 0.00133` of the law; at the Pallas prime that scale is below `2^-126`, far inside the allowance `0.0003693`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The `K = 1` centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g_c^(31), R_c - 1)` is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`), `g_c^(31)` the Graeffe transform of 4.3G and `R_c = S^((p-1)/2^32) mod g_c^(31)`. The value-domain stage C reproduces `R = S^((p-1)/2^32) mod g^(31)` exactly (with the exact Graeffe prefix of 4.3G), in closed form from coset distinctness with no premise (4.3V), so it adds no allowance (`delta_C = 0`). If `E_c` and `N_c` hold and `g_c^(31)` has no zero on `O1` (probability at least `1 - eps_g`, 4.3G), stages C and D run to their end and return `G = gcd(g_c^(31), R_c - 1)` with `1 <= deg G <= DMAX` (lemma of 4.3G); a successful isolation then ends, by the scan of stage F, in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with the one centre

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`, `eps_g < 2^-150` (4.3G).

With `q = 0.3931`, `delta = 0.001`, `eps_iso < 2^-48`, `eps_coin < 2^-122` (4.1.1): `q - delta = 0.3921`, and the value the formula gives with the stated eps bounds is `0.392099999999996447 >= 0.39` (`eps_g < 2^-150` does not change these digits) (`0.3921` with `eps = 0`). The bound stays at or above `0.39` for every `delta <= 0.0030999` (`q - 0.39 - eps_coin - eps_iso`), above the stated `delta = 0.001`; the delta stated in H-NORMAL (9.5) is the delta used here.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso < 2^-48`. Finite derivation (ruling `d2f0cc3d`, F-ISOLATION-BOUND; the derivation accepted on our r = 4 entry after ruling `044e6b33`): `G` divides both `g^(31)` and `Y^e' - 1` (4.3G), so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps a nontrivial part of the current factor `H` under `gcd(H, (X + a)^((p-1)/2) - 1)` (or `X + a` itself when `a = -t_i`), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128.9` of uniform (4.1.1), so per round the bound is `1/2 + 1/(2p) + 2^-128.9 < 1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 < 2^-48 = 3.55e-15`; the looser stated value `2^-48` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`, with the allowance and the organizer-run tests of gta6rp's entry `bef31fdd`)
**Premise `H-NORMAL`** (this entry: for the Graeffe-transformed pair of 4.3G). For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)`, where `g_c` is the monic odd part of section 3 (degree `m = 15,258,789,062`), `g_c^(31)` its transform after 31 Graeffe steps (4.3G, monic of degree `m`) and `R_c = S^((p-1)/2^32) mod g_c^(31)`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-185`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(g_c^(31), R_c - 1)`. Measured support is organizer-run (10.5.1): the experiments `euclid-normal-n2-t256-l2-g31-a` to `-l2-g31-f`, `euclid-normal-n3-t24-g31` and `euclid-normal-n4-t2-g31` compute the complete Euclidean sequence of the transformed pair `(g_c^(31), R_c - 1)` for this construction on the truncations `F_2`, `F_3`, `F_4` (`m = 12, 62, 312`), the first six for 256 organizer-seeded trials of two centres each (3,072 sequences at `m = 12`), the others for 24 and 2 organizer-seeded centres, and return a witness pair exactly when the sequences are normal; the prediction is that every computed sequence is normal. The prediction is zero abnormal sequences among the 3,072 organizer-run sequences (a reproducible observation once run); the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 9`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set (this entry: the Graeffe forms, suffix -g31). euclid-normal-n2-t256-l2-g31-a to -l2-g31-f / -n3-t24-g31 / -n4-t2-g31 compute the complete Euclidean sequence of `(g_c^(31), R_c - 1)` (31 Graeffe steps on the odd part, `R_c = X^((p-1)/2^32) mod g_c^(31)`, 4.3G) for this construction at depth `N = 2, 3, 4` (`m = 12, 62, 312`); the first six run 256 organizer-seeded trials of two centres each (3,072 sequences at `m = 12`), the others 24 and 2 organizer-seeded centres, and return a witness pair exactly when the sequences are normal; the prediction (H-NORMAL, 9.5) is that every computed sequence is normal, so all 6 x 256, 24 and 2 trials return a pair and the abnormal count is zero in the 3,072 sequences, a reproducible observation consistent with the premise. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. The organizer-checkable output is the returned witness-pair count (here the number of trials whose sequences are all normal). Our runs of the entries without the prefix (the ids of `b7c37468`) on local seeds (one CPU; 6.6 to 7.1 s per -l2 entry on our workstation): 3,072 + 24 + 2 sequences at `m = 12, 62, 312`, every quotient of degree 1; the -g31 entries do less work (the exponent is shorter by 31 bits), and their counts are predictions until an organizer report exists.

10.5.2 Organizer-counted good centres (H-ONE; ruling `710de924`, lane_experiments H-ONE). euclid-gcdpos-n2-t256-g31-a, -g31-b and euclid-gcdpos-n3-t24-g31 take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), compute `G = gcd(g_c^(31), R_c - 1)` (`deg G >= 1` exactly when `k(c) >= 1`, lemma of 4.3G) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed). Our runs of the entries without the prefix (the ids of `b7c37468`) on local seeds (one CPU, our workstation): 106 and 100 of 256 and 12 of 24; with the prefix `deg G >= 1` exactly when `k(c) >= 1` (lemma of 4.3G), so the returned-pair count is the same good-centre count.

## Appendix E: exact two-ended pool walk, bit-exact `19x19` DAG verifier, and standalone ledger

```text
R=9 Path B: h=3*2^28 K=19 n1=15,300,820,992 j_cap=30 T_pool=2^25 max_slab_j=20
Toom-3xFH-8: 445 ops, 113 consts, 48 live, per_pos=602
VDH_LIN_C=132*h MM_FP=24 TWO_LVL_TW_OVH=10 (tw_init released, two 2^15 omega slab tables)
RowB=16,853,410,719,886 RowC=965,182,576,202,460 RowD=329,539,940,241,105 RowF=1,133,871,415,344 Fixed=17,197,073,641 N_max=1,312,726,995,652,436
D_pk=1,938,635,175,232 <= C_pk=1,958,505,087,232 pool_cap=1,958,505,087,360 events=2,010
slab_D=1,610,489,856 slab_BCG=47,454,208 arena=1,960,163,048,320 footprint=1,960,169,413,240
time_log2=41.559710239507 memory_log2_bytes=40.834115487417 NORMALIZED=62.393825726924
```

### E.1 `vdh_r9_pathb_standalone.py` (imports sibling `vdh_ledger_final.py` in E.2)

```python
#!/usr/bin/env python3
"""Standalone stdlib exact ledger + TwoEndedArena walk + bit-exact 19x19 Toeplitz DAG verifier
for Orchard Poseidon r = 9 (poseidon-orchard-r9-prefix-v1), Path B:
  - Coset subgroup h = 3 * 2^28 = 805,306,368, K = 19, n1 = 15,300,820,992 (+0.275% padding!)
  - Bit-exact Toom-3 x Fan-Hasan-8 (24 -> 19 CSE/DCE) 19x19 Toeplitz DAG (445 ops = 113M+332A,
    113 constants, 48 peak live, 201 <= 256 field regs with running input twist; 172 <= 256 output)
  - Pure Y^h - 1 DIF-FWD / untwisted ob64 BOT6 / DIT-INV (2*63 static w^0=1 skips/block, 3 ops/bfly)
  - Verified Graeffe zeta*U_t adjacent-pair folding (-3.5 * n1 * 31 ops)
  - Pure 2-row VdH-2025 Alg 2 Stage D (j_cap = 31, HONEST VDH_LIN_C = 132*h, exact F_p 2x2 MM = 24,
    two 2^15 omega slab tables replacing 68.7 GB tw_init, +10 ops/grp explicitly charged!)
  - Preserves verbatim B_BLK = 2^31 Stage B (16,853,410,719,886), Row F (1,133,871,415,344),
    Fixed, H-ONE/H-NORMAL (0.39210), ZERO H-BATCH-2, strict D_pk <= C_pk TwoEndedArena walk!
"""
from decimal import Decimal, getcontext
import functools, math, random, sys

getcontext().prec = 200
import vdh_ledger_final as V

P = V.P
C9 = 216 + 21 * 9  # 405
M_R9 = (5 ** 15 - 1) // 2  # 15,258,789,062
H_SUB = 3 << 28            # 805,306,368
H_HALF = 3 << 27           # 402,653,184
K_COS = 19
N1 = K_COS * H_SUB         # 15,300,820,992
VCNT = 3072                # 3 * 1024
assert (P - 1) % H_SUB == 0
assert H_SUB % VCNT == 0 and H_HALF % VCNT == 0 and H_SUB % 65536 == 0
assert N1 >= M_R9 + 1

VDH_MM_FP = 24
VDH_LIN_REST = 100  # 16 + 16 + 100 = 132*h
TWO_LVL_TW_OVH = 10 # +10 ops per group for two 2^15 omega slab tables (zero 68.7 GB tw_init!)

# ---------- 1. Bit-exact 19x19 Toom-3 x Fan-Hasan-8 (24 -> 19 CSE/DCE) DAG ----------
class _Dag:
    def __init__(self): self.ops = []; self.cnt = 0
    def new(self): self.cnt += 1; return f"v{self.cnt}"
    def add(self, a, b):
        if a == "ZERO": return b
        if b == "ZERO": return a
        d = self.new(); self.ops.append((d, "add", a, b)); return d
    def sub(self, a, b):
        if b == "ZERO": return a
        if a == "ZERO":
            d = self.new(); self.ops.append((d, "sub", "ZERO", b)); return d
        if a == b: return "ZERO"
        d = self.new(); self.ops.append((d, "sub", a, b)); return d
    def mul_const(self, c_val, x, cs):
        c_val %= P
        if c_val == 0 or x == "ZERO": return "ZERO"
        kn = f"k{len(cs)}"; cs.append(c_val)
        d = self.new(); self.ops.append((d, "mul", kn, x)); return d
    def dce_cse(self, wanted):
        canon = {}; remap = {}; new_ops = []
        for d, op, a, b in self.ops:
            a = remap.get(a, a); b = remap.get(b, b)
            key = (op, tuple(sorted((a, b)))) if op in ("add", "mul") else (op, a, b)
            if key in canon: remap[d] = canon[key]
            else: canon[key] = d; new_ops.append((d, op, a, b))
        outs = [remap.get(o, o) for o in wanted]
        need = set(outs); kept = []
        for d, op, a, b in reversed(new_ops):
            if d in need: kept.append((d, op, a, b)); need.add(a); need.add(b)
        kept.reverse()
        return kept, outs

def _build_fh(dg, td, xs, cs):
    n = len(xs)
    if n == 1: return [dg.mul_const(td[0], xs[0], cs)]
    m = n // 2; x0, x1 = xs[:m], xs[m:]
    s = [dg.add(a, b) for a, b in zip(x0, x1)]
    A = {d: td[d] for d in range(-(m - 1), m)}
    BmA = {d: (td[d - m] - td[d]) % P for d in range(-(m - 1), m)}
    CmA = {d: (td[d + m] - td[d]) % P for d in range(-(m - 1), m)}
    p1 = _build_fh(dg, A, s, cs); p2 = _build_fh(dg, BmA, x1, cs); p3 = _build_fh(dg, CmA, x0, cs)
    return [dg.add(a, b) for a, b in zip(p1, p2)] + [dg.add(a, b) for a, b in zip(p1, p3)]

def _build_toom3_outer(dg, td, xs, inner_fn, cs):
    m = len(xs) // 3; x0, x1, x2 = xs[:m], xs[m:2 * m], xs[2 * m:]
    inv_ = lambda z: pow(z % P, P - 2, P)
    Vm = [[1,0,0,0,0],[1,1,1,1,1],[1,P-1,1,P-1,1],[1,2,4,8,16],[0,0,0,0,1]]
    aug = [row[:] + [1 if r == c else 0 for c in range(5)] for r, row in enumerate(Vm)]
    for col in range(5):
        piv = next(r for r in range(col, 5) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        iv = inv_(aug[col][col]); aug[col] = [(x * iv) % P for x in aug[col]]
        for r in range(5):
            if r != col and aug[r][col] != 0:
                f = aug[r][col]; aug[r] = [(aug[r][k] - f * aug[col][k]) % P for k in range(10)]
    Vinv = [row[5:] for row in aug]; sr = range(-(m - 1), m)
    Tb = [{d: td[d + (j - 2) * m] for d in sr} for j in range(5)]
    Kb = [{d: sum(Vinv[j][i] * Tb[j][d] for j in range(5)) % P for d in sr} for i in range(5)]
    t_ev = [dg.add(a, b) for a, b in zip(x2, x0)]
    q1 = [dg.add(a, b) for a, b in zip(t_ev, x1)]; q2 = [dg.sub(a, b) for a, b in zip(t_ev, x1)]
    w2 = [dg.add(dg.add(a, a), b) for a, b in zip(x0, x1)]
    q3 = [dg.add(dg.add(a, a), b) for a, b in zip(w2, x2)]
    u = [inner_fn(dg, Kb[i], q, cs) for i, q in enumerate((x2, q1, q2, q3, x0))]
    s12 = [dg.add(a, b) for a, b in zip(u[1], u[2])]; d12 = [dg.sub(a, b) for a, b in zip(u[1], u[2])]
    u3_2 = [dg.add(a, a) for a in u[3]]; u3_4 = [dg.add(a, a) for a in u3_2]
    y0 = [dg.add(dg.add(a, b), c) for a, b, c in zip(u[0], u[3], s12)]
    y1 = [dg.add(a, b) for a, b in zip(d12, u3_2)]
    y2 = [dg.add(dg.add(a, b), c) for a, b, c in zip(u[4], u3_4, s12)]
    return y0 + y1 + y2

def verify_19x19_toep():
    rng = random.Random(2026123019)
    t19 = {d: (rng.randrange(1, P) if abs(d) <= 18 else 0) for d in range(-23, 24)}
    x19 = [rng.randrange(P) for _ in range(19)]
    ref = [sum(t19[r - c] * x19[c] for c in range(19)) % P for r in range(19)]
    dg = _Dag(); cs = []; xs = [f"x{i}" for i in range(19)] + ["ZERO"] * 5
    yp = _build_toom3_outer(dg, t19, xs, _build_fh, cs)
    ops, outs = dg.dce_cse(yp[:19])
    st = {f"x{i}": x19[i] for i in range(19)}; st["ZERO"] = 0
    for i, c in enumerate(cs): st[f"k{i}"] = c
    for d, op, a, b in ops:
        va, vb = st[a], st[b]
        st[d] = (va + vb) % P if op == "add" else ((va - vb) % P if op == "sub" else (va * vb) % P)
    assert [st[o] for o in outs] == ref
    used_k = len({a for _, op, a, _ in ops if op == "mul" and a.startswith("k")} | {b for _, op, _, b in ops if op == "mul" and b.startswith("k")})
    last = {}
    for i, (d, op, a, b) in enumerate(ops): last[a] = i; last[b] = i
    for o in outs: last[o] = len(ops)
    live = {x for x in xs if x != "ZERO"}; pk = len(live)
    for i, (d, op, a, b) in enumerate(ops):
        live.add(d); pk = max(pk, len(live))
        for v in (a, b):
            if v in live and last.get(v) == i and not v.startswith("k"): live.discard(v)
    assert used_k + pk + 2 * 19 + 2 <= 256  # consts + live + running input twist (u, step) + 2 tmp <= 256!
    return len(ops), used_k, pk

# ---------- 2. Small Good-Thomas geo_conv for Le=64, Lq=24, L2x=96 ----------
def geo_conv_small(L_conv, n_in, n_out, h_pts, vcnt=VCNT, out_start=None, use_tft=True, fk=5, bl_full=6, max_plvl=6):
    if out_start is None: out_start = n_in
    t, A = V.size_split(L_conv); ngrp = h_pts // vcnt
    if t == 3 and A >= 5:
        M = 1 << A; fk_eff = min(fk, A - 1); bl_eff = min(bl_full, A - fk_eff)
        def cnt3(lo, hi):
            c = [0] * 4; pts = sorted({0, M, lo % M, hi % M})
            for a, b in zip(pts, pts[1:]):
                if a == b: continue
                k = sum(1 for q in range(3) if lo <= a + q * M < hi); c[k] += (b - a)
            return c
        ci = cnt3(0, n_in); co = cnt3(out_start, out_start + n_out)
        base_call = 12 + 7 + V.F(vcnt) + 3
        c_in = 2 + M * base_call + n_in * 10 + sum(ci[k] * (6, 10, 19, 28)[k] for k in range(4)) * vcnt
        c_out = 2 + sum(co[1:]) * base_call + n_out * 10 + sum(co[k] * (0, 14, 22, 30)[k] for k in range(1, 4)) * vcnt
        if A >= 10 and fk_eff == 5 and bl_eff >= 2:
            bfly = (M >> 5) * (60 + 3 * 5 * 16 * vcnt)
            full_row = 2 * bfly + 2 * V.dp_radix2_col(A, A - 5 - bl_eff, vcnt, tw1=True) + V.ob_leaf_cost(bl_eff, A, vcnt)
        else:
            full_row = 2 * V.dp_radix2_col(A, A, vcnt, tw1=True) + V.row_pass(M, vcnt, 1)
        need = n_in + n_out - 1; rem_r2 = max(0, need - 2 * M); best_r2 = full_row; tft_tag = "full"
        if use_tft and rem_r2 > 0:
            for p_lvl in range(2, min(max_plvl, 6) + 1):
                if A < p_lvl + 2: continue
                B_cnt = 1 << p_lvl; Q = M >> p_lvl; keep = -(-rem_r2 // Q)
                if keep >= B_cnt: continue
                nb, k0, kp = V.COL[p_lvl]
                c_p = Q * (2 * nb + 6 + k0 + kp * vcnt + V.F(vcnt) + 3) + 2
                rem_a = A - p_lvl
                bq_cands = [2 * V.dp_radix2_col(rem_a, rem_a - bq, vcnt, tw1=False) + V.ob_leaf_cost(bq, rem_a, vcnt)
                            for bq in (2, 4, 5, 6) if rem_a >= bq]
                if not bq_cands: bq_cands = [2 * V.dp_radix2_col(rem_a, rem_a, vcnt, tw1=False) + V.row_pass(1 << rem_a, vcnt, 1)]
                cand = 2 * c_p + keep * min(bq_cands)
                if cand < best_r2: best_r2 = cand; tft_tag = f"{2 * B_cnt + keep}/{3 * B_cnt}"
        return ngrp * (c_in + 2 * full_row + best_r2 + c_out + 20 + 3) + 7 * (n_in + n_out) + 6, tft_tag
    To = V.col_transform_notw1(L_conv, vcnt)
    return ngrp * (2 * To + 2 * V.row_pass(L_conv, vcnt, 2) + 20 + 3) + 7 * (n_in + n_out) + 6 + 2 * (n_in + n_out) * h_pts, f"small_{t}x2^{A}"

# ---------- 3. Block-form cost with explicit +10 ops/grp two-level 2^15 omega lookup ----------
@functools.lru_cache(None)
def block_form_2lvl(a, is_inv=False, tw1=True):
    assert a <= 32
    best = [0] + [None] * a
    for L in range(1, a + 1):
        for k in range(1, min(7, L) + 1):
            ngrp = 1 << (L - k); nblk = 1 << (a - L)
            per_blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3
            c = ngrp * (V.tw_grp(k) + TWO_LVL_TW_OVH + nblk * per_blk)
            if tw1: c -= nblk * ((1 << k) - 1) - 3
            c += 9 * k + (20 if is_inv else 19)
            cand = best[L - k] + c
            if best[L] is None or cand < best[L]: best[L] = cand
    return best[a]

@functools.lru_cache(None)
def inner_xform_2lvl(NB, is_inv=False, l_copy=None, l_out=None):
    t, a = V.size_split(NB)
    if t == 1:
        c = block_form_2lvl(a, is_inv, True)
        if not is_inv and l_copy is not None:
            l = min(l_copy, NB); c += (7 * l + 2) + (5 * (NB - l) + 2 if NB > l else 0) + 10 * max(0, l_copy - NB)
        return c
    M = NB // 3
    if not is_inv:
        l = NB if l_copy is None else min(l_copy, NB)
        r3 = 8 * M + 2 * l + 2 * NB + (3 * M + 2) + 10 * max(0, (l_copy or NB) - NB) + 8
        return 6 + r3 + 3 * block_form_2lvl(a, False, True)
    l = NB if l_out is None else min(l_out, NB)
    return 3 + 3 * block_form_2lvl(a, True, True) + (8 * M + 2 * NB + 2 * l + (3 * M + 2) + 8)

def build_vdh_1d_r9_exact132():
    nodes = {7: V.NODE_BASE_P10[7]}
    for j in range(8, 32):
        h = 1 << (j - 1); V.assert_fp_div(2 * h)
        t1f = block_form_2lvl(j - 1, False, True); t1i = block_form_2lvl(j - 1, True, True)
        t2f = block_form_2lvl(j - 1, False, False); t2i = block_form_2lvl(j - 1, True, False)
        r1f = 4 if j >= 9 else 12
        nr = (16 * h + r1f * t1f + 8 * t1i + 2 * VDH_MM_FP * h
              + 16 * h + 12 * t2f + 8 * t2i + 2 * VDH_MM_FP * h
              + VDH_LIN_REST * h + 2700 + 30 * (h + 1))
        nodes[j] = 2 * (nodes[j - 1] - 10) + nr + 10
    return nodes

def run_r9_pathb(vshift=2, j_cap=30, pool_thresh_bits=25, verbose=True):
    assert j_cap in (30, 31)
    nops19, nk19, pk19 = verify_19x19_toep()
    Lx = V.valid_size_ge(2 * K_COS, cap=H_SUB)              # 48
    L2x = V.valid_size_ge(4 * K_COS - 1, cap=H_SUB)         # 96
    Le = V.valid_size_ge(3 * K_COS - 1, cap=H_SUB)          # 64
    v = 1 << (M_R9.bit_length() - 1 - vshift)               # 2^31
    assert v < M_R9 and v % (1 << 28) == 0
    ell = v + N1 - M_R9 + 1; Kq = -(-ell // H_SUB)          # 3
    Lq = V.valid_size_ge(Kq + K_COS - 1, cap=H_SUB)         # 24
    e_full = (P - 1) // 2; total_steps = (e_full.bit_length() - 1) - (v.bit_length() - 1)
    ones = bin(e_full).count("1") - 1; GS = v.bit_length() - 1; nsteps = total_steps - GS

    # Exact Stage C
    tables = (K_COS * (30 * 40 + 200) + 2 * 65536 * 10
              + 4 * V.col_transform_notw1(Lx, 1) + V.col_transform_notw1(Le, 1) + V.col_transform_notw1(Lq, 1)
              + 30 * (Lx + Le + Lq) + 100000)
    precs = [ell]
    while precs[-1] > 1: precs.append((precs[-1] + 1) // 2)
    precs = precs[::-1]
    nw_ops = 2640 + 1000 + 4 * ell + 2; nw_blocks = []
    for t_, tp in zip(precs, precs[1:]):
        o1, b1 = V.c2n_product_chunked(tp, t_, t_, tp, V.NB_BLK)
        o2, b2 = V.c2n_product_chunked(t_, tp - t_, 0, tp - t_, V.NB_BLK)
        nw_ops += o1 + o2 + 4 * (tp - t_) + 2; nw_blocks.extend([b1, b2])
    q_core, q_blocks = V.c2n_product_chunked(ell, ell, 0, ell, V.NB_BLK)
    q_ops = 2 * ell + 40 * (Kq + 1) + 2 + q_core

    # Conservative 4*K input + 4*K output twist (exact is 3*K in + 3*K out) + 445 DAG + 5 ctrl = 602 ops/pos
    per_pos19 = 4 * K_COS + nops19 + 4 * K_COS + 5
    geo_ext = 2 * (7 * K_COS + 2) + 1 + (H_SUB // 1024) * (23 + 2 * nk19 + 1024 * per_pos19) + 2
    x_conv, tft_l2x = geo_conv_small(L2x, 2 * K_COS, 2 * K_COS, H_HALF, vcnt=VCNT, use_tft=True, fk=5, bl_full=6, max_plvl=6)
    g_eval_g, _ = geo_conv_small(Le, K_COS, 2 * K_COS, H_SUB, vcnt=VCNT, out_start=0, use_tft=False, fk=5, bl_full=6, max_plvl=6)
    g_eval_geo = g_eval_g + 40 * N1
    step3_g, _ = geo_conv_small(Lq, Kq, K_COS, H_SUB, vcnt=VCNT, out_start=Kq, use_tft=False, fk=5, bl_full=6, max_plvl=6)

    inn_dir = V.inner_h_full(28, K_COS, piece=4, with_ob3=True)
    g_fwd = 2 * inn_dir; step3 = step3_g + inn_dir + 24 * N1; step4 = geo_ext + 2 * inn_dir
    step5 = N1 * 15 + (N1 // 65536) * (2640 + 19) + 20 * K_COS
    bk_inn = 6; nb = 64
    r2_inn = 3 * V.dp_radix2_col(28, 28 - bk_inn, K_COS, tw1=True, piece=4)
    bfly_b = 2 * (3 * bk_inn * (nb // 2)) - 2 * (nb - 1)
    nblks = 1 << (28 - bk_inn); setup_b = 14 + 4 * nb
    b_o1 = 3 * (nblks * (setup_b + (5 * nb + bfly_b) * K_COS + V.F(K_COS) + 7) + 2)
    b_o2_0 = 3 * (nblks * (setup_b + (9 * nb + bfly_b + 1) * K_COS + V.F(K_COS) + 7) + 2)
    b_o2_1 = 3 * (nblks * (setup_b + (11 * nb + bfly_b + 2) * K_COS + V.F(K_COS) + 7) + 2)
    wino = 4 * (N1 // 3) * 8; gt_extra = 144 * (H_SUB // VCNT) * K_COS
    step_b0 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_0 + wino + gt_extra
    step_b1 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_1 + wino + gt_extra
    step7 = geo_ext + 2 * inn_dir + 25 * N1; interp1 = inn_dir + 2 * geo_ext + 60 * N1
    step8 = 2 * interp1; alloc_misc = 50000 * K_COS
    g_fold_sav = int(3.5 * N1)
    g_pass = 8 * N1 + 60 * (2 * K_COS) + 40 - g_fold_sav
    inn_hp = 4 * V.inner_h_full(27, K_COS, piece=4, with_ob3=True) + 4 * N1
    kernel_g = 4 * tables + 4 * V.col_transform_notw1(L2x, 1) + 30 * L2x
    ext2 = inn_hp + x_conv + kernel_g; g_step = g_pass + ext2
    prefix_total = (tables + alloc_misc + g_eval_geo + g_fwd) + GS * g_step + interp1 + kernel_g
    loop_total = (nsteps - ones) * step_b0 + ones * step_b1
    row_c = (tables + nw_ops + q_ops + g_eval_geo + g_fwd + step3 + step4 + step5
             + loop_total + step7 + step8 + alloc_misc + prefix_total + 1000)

    # Exact Stage B / Row F / Fixed (verbatim from accepted r=9 08df6a6a / poseidon-r9-20261210, B_BLK = 2^31)
    row_b = 16853410719886; b_blk_val = 1 << 31; sb_kappa = -(-(M_R9 + 1) // b_blk_val)
    row_f = 47012 + 2000 + 188 + (1 << 31) * 528
    fixed = 17179887292 + 4910 + 1382 + 12603760 + 9132 + 1012 + 176073 + 3390080 + 1000000

    # Exact TwoEndedArena walk (T_pool = 2^27, tw_init released — two 2^15 omega tables in slab!)
    pool_thresh = 1 << pool_thresh_bits
    arena = V.TwoEndedArena(pool_thresh)
    k_top = (1 << j_cap) - 1; k1_top = (k_top + 1) // 2 - 1
    cut = (((M_R9 + 1 - k1_top) + H_SUB - 1) // H_SUB) * H_SUB
    h_g_lo = arena.alloc(cut, 'H', 'A', True); h_g_hi = arena.alloc(N1 - cut, 'H', 'A', True)
    h_val = arena.alloc(sb_kappa * b_blk_val, 'H', 'B', True); arena.free(h_val, 'B', True)
    h_gp1 = arena.alloc(N1, 'L', 'C_G', True); h_gp2 = arena.alloc(N1, 'L', 'C_G', True)
    arena.free(h_gp2, 'C_G', True); arena.free(h_gp1, 'C_G', True)
    h_e1 = arena.alloc(ell, 'L', 'C_1', True); h_e2 = arena.alloc(ell, 'L', 'C_1', True); h_e3 = arena.alloc(ell, 'L', 'C_1', True)
    for blks in nw_blocks:
        hs = [arena.alloc(w, 'H', 'C_1', True) for w in blks]
        for x in reversed(hs): arena.free(x, 'C_1', True)
    arena.free(h_e3, 'C_1', True)
    h_q = arena.alloc(ell, 'H', 'C_1', True)
    hs_q = [arena.alloc(w, 'L', 'C_1', True) for w in q_blocks]
    for x in reversed(hs_q): arena.free(x, 'C_1', True)
    arena.free(h_e2, 'C_1', True); arena.free(h_e1, 'C_1', True)
    h_R_lo = arena.alloc(cut, 'L', 'C', True); h_R2 = arena.alloc(N1, 'L', 'C', True)
    arena.free(h_q, 'C', True)
    h_R_hi = arena.alloc(N1 - cut, 'H', 'C', True); h_G1 = arena.alloc(N1, 'L', 'C', True)
    arena.free(h_G1, 'C', True); arena.free(h_R2, 'C', True)
    c_pk = arena.stage_max_sum['C']

    # Exact Stage D slab_1d (up to max_slab_j where block_bytes(h) <= 2^pool_thresh_bits)
    def add_cls(d, words, mult=1):
        if words <= 0: return
        need = V.block_bytes(words)
        assert need <= pool_thresh
        cls = max(7, (need - 1).bit_length()); d[cls] = d.get(cls, 0) + mult
    def merge_max(d1, d2):
        out = dict(d1)
        for k_, v_ in d2.items():
            if v_ > out.get(k_, 0): out[k_] = v_
        return out
    def add_dicts(d1, d2):
        out = dict(d1)
        for k_, v_ in d2.items(): out[k_] = out.get(k_, 0) + v_
        return out

    slab_1d = {}; max_slab_j = 0
    for j in range(7, j_cap + 1):
        if j == 7:
            d = {}; add_cls(d, 128, 16); slab_1d[7] = tuple(sorted(d.items())); max_slab_j = 7
        else:
            h = 1 << (j - 1)
            if V.block_bytes(h) > pool_thresh: break
            c_sd = dict(slab_1d[j - 1])
            p_s4 = {}; add_cls(p_s4, h + 1, 4); add_cls(p_s4, h, 20)
            held = {}; add_cls(held, h + 1, 4); add_cls(held, h, 12)
            p_s5 = add_dicts(held, c_sd)
            p_s6 = {}; add_cls(p_s6, h + 1, 8); add_cls(p_s6, h, 16)
            sd_tot = c_sd
            for pd in (p_s4, p_s5, p_s6): sd_tot = merge_max(sd_tot, pd)
            slab_1d[j] = tuple(sorted(sd_tot.items())); max_slab_j = j

    nodes_1d = build_vdh_1d_r9_exact132()
    slab_d_peak = {cls: cnt for cls, cnt in slab_1d[max_slab_j]}

    # Exact recursive Stage D arena walk with in-place 2*N staging overlap-save apply (08df6a6a Sec 4.4.2!)
    arena.free(h_R_hi, 'D'); arena.free(h_R_lo, 'D'); arena.free(h_g_hi, 'D'); arena.free(h_g_lo, 'D')
    n = M_R9 + 1; h_a = arena.alloc(n, 'L', 'D'); h_b = arena.alloc(n - 1, 'L', 'D')
    tot_node = 0; tot_app = 0; tot_div = 0; sub_pairs = 0
    while (n - 1) // 2 >= 127:
        klim = min((1 << j_cap) - 1, (n - 1) // 2)
        j = (klim + 1).bit_length() - 1; k = (1 << j) - 1; h_nd = 1 << (j - 1)
        mat_hs = [arena.alloc(k + 1, 'H', 'D') for _ in range(4)]
        # Walk recursive node levels j_cur down to max_slab_j+1 in pool (exact VdH-2025 1D peak <= 20*h_nd on H!)
        if V.block_bytes(h_nd) > pool_thresh:
            # Conservative bound: recursive call allocates at most 16*h_nd above r1 (4*h_nd) = 20*h_nd total, plus slab_1d[max_slab_j]
            ws_nd = [arena.alloc(h_nd, 'H', 'D') for _ in range(20)]
            for x in reversed(ws_nd): arena.free(x, 'D')
        tot_node += nodes_1d[j] + 40; sub_pairs += 40 * j
        lc = n - k; ld = lc - 1; cur_live = arena.low_ext + arena.high_ext
        best_ca = None; best_N = None
        for N in V.all_valid_sizes_ge(k + 1):
            if N - k < (k + 1) // 4: continue  # skip degenerate tiny-stride B_st = 1 overlap-save!
            # In-place shrink: 4*M_hat (4*N) + 2*IO (2*N) + 2*shift_save (2*N) = 8*N (all on H!)
            if cur_live + 8 * V.block_bytes(N) > c_pk: continue
            if N >= lc:
                ca = (inner_xform_2lvl(N, False, n) + inner_xform_2lvl(N, False, n - 1)
                      + 4 * inner_xform_2lvl(N, False, k + 1) + 20 * N + V.F(N)
                      + inner_xform_2lvl(N, True, l_out=lc) + inner_xform_2lvl(N, True, l_out=ld)
                      + 8 * (lc + ld) + 3102)
            else:
                B_st = N - k; nb_ = -(-lc // B_st)
                ca = (4 * inner_xform_2lvl(N, False, k + 1)
                      + nb_ * (2 * inner_xform_2lvl(N, False, N) + 24 * N + V.F(N) + 2 * inner_xform_2lvl(N, True, l_out=N) + 20)
                      + 8 * (lc + ld) + 3 * nb_ + 3102)
            if best_ca is None or ca < best_ca: best_ca = ca; best_N = N
            if N > 2 * lc: break
        assert best_ca is not None, f"No 8*N apply fits c_pk={c_pk} at n={n}, j={j}"
        ws_app = [arena.alloc(best_N, 'H', 'D') for _ in range(8)]
        for x in reversed(ws_app): arena.free(x, 'D')
        for x in reversed(mat_hs): arena.free(x, 'D')
        arena.free(h_b, 'D'); arena.free(h_a, 'D')
        h_a = arena.alloc(lc, 'L', 'D'); h_b = arena.alloc(ld, 'L', 'D')
        tot_app += best_ca + 2 * (lc + ld); tot_div += 15 * lc + 2700 + 200000
        n = n - k - 1
    arena.free(h_b, 'D'); arena.free(h_a, 'D')
    assert arena.low_ext == 0 and arena.high_ext == 0 and arena.live_blocks == 0

    L_max = arena.max_live_blocks + 300
    d_alloc = arena.alloc_ops + sub_pairs * (1 + 120 + 13 * (2 * L_max + 1) + 105)
    row_d = tot_node + tot_app + tot_div + 2_000_000 + d_alloc
    c_pk = arena.stage_max_sum['C']; d_pk = arena.stage_max_sum['D']
    assert d_pk <= c_pk
    pool_cap = arena.max_sum + 128

    final_slab_d = dict(arena.slab_peak)
    for cls, cnt in slab_d_peak.items():
        if cnt > final_slab_d.get(cls, 0): final_slab_d[cls] = cnt
    slab_D = sum(cnt * (1 << cls) for cls, cnt in final_slab_d.items())
    # Exact Stage B + C + Graeffe slabs (plus two 2^15 omega tables = 2 MiB!)
    sb_slab = V.slab_slot(1024 * 16) + 2 * V.slab_slot(16) + 2 * V.slab_slot(sb_kappa) + 3 * V.slab_slot(1024)
    sc_slab = (V.slab_slot(30 * K_COS) + 4 * V.slab_slot(65536) + V.slab_slot(Lx) + V.slab_slot(Le)
               + V.slab_slot(Lq) + V.slab_slot(VCNT * Le) + V.slab_slot(Le)
               + V.slab_slot(VCNT * L2x) + 2 * V.slab_slot(L2x) + V.slab_slot(16 * K_COS)
               + V.slab_slot(2 * 32768))
    arena_bytes = ((pool_cap + slab_D + sb_slab + sc_slab + 16896 + 63) // 64) * 64
    code_bytes = 5_499_864 + 524_288 + 262_144  # conservative +768 KiB over 08df6a6a code/static!
    footprint = arena_bytes + code_bytes + 65536 + 391 * 32 + 576
    n_max = fixed + row_b + row_c + row_d + row_f
    t_raw = V.log2_dec(n_max, C9); m_raw = V.log2_dec(footprint, 1)
    t_dec, _ = V.ceil_f64_12dp(t_raw); m_dec, _ = V.ceil_f64_12dp(m_raw)
    norm_dec = t_dec + max(Decimal(0), m_dec - Decimal(20))
    if verbose:
        print(f"R=9 Path B: h=3*2^28 K=19 n1={N1:,} j_cap={j_cap} T_pool=2^{pool_thresh_bits} max_slab_j={max_slab_j}")
        print(f"  19x19 Toom-3xFH-8: {nops19} ops ({nk19} consts, {pk19} live, {nk19+pk19+38+2}<=256 regs), per_pos={per_pos19}")
        print(f"  RowB={row_b:,} RowC={row_c:,} RowD={row_d:,} RowF={row_f:,} Fixed={fixed:,} N_max={n_max:,}")
        print(f"  D_pk={d_pk:,} <= C_pk={c_pk:,} (ratio={d_pk/c_pk:.5f}) events={arena.event_count:,}")
        print(f"  slab_D={slab_D:,} slab_BCG={sb_slab+sc_slab:,} arena={arena_bytes:,} footprint={footprint:,}")
        print(f"  time_log2={t_dec} (raw {t_raw:.15f}) memory_log2_bytes={m_dec} (raw {m_raw:.15f}) NORMALIZED={norm_dec:.12f}")
    return dict(nops19=nops19, nk19=nk19, pk19=pk19, per_pos19=per_pos19, Lx=Lx, L2x=L2x, Le=Le, Lq=Lq,
                tft_l2x=tft_l2x, ell=ell, Kq=Kq, nsteps=nsteps, ones=ones, cut=cut, j_cap=j_cap,
                pool_thresh_bits=pool_thresh_bits, max_slab_j=max_slab_j, L_max=L_max,
                row_b=row_b, row_c=row_c, row_d=row_d, row_f=row_f, fixed=fixed, n_max=n_max,
                d_pk=d_pk, c_pk=c_pk, pool_cap=pool_cap, pool_events=arena.event_count,
                slab_D=slab_D, slab_BCG=sb_slab+sc_slab, arena_bytes=arena_bytes, code_bytes=code_bytes,
                footprint=footprint, t_dec=str(t_dec), t_raw=f"{t_raw:.15f}", m_dec=str(m_dec), m_raw=f"{m_raw:.15f}",
                norm_str=f"{norm_dec:.12f}", norm=float(norm_dec),
                geo_ext=geo_ext, step_b0=step_b0, step_b1=step_b1, loop_total=loop_total, prefix_total=prefix_total)

if __name__ == "__main__":
    run_r9_pathb(vshift=2, j_cap=30, pool_thresh_bits=25, verbose=True)
```

### E.2 `vdh_ledger_final.py` (stdlib primitives, `TwoEndedArena`, and Pallas assertions)

```python
"""Standalone stdlib exact ledger + event-by-event TwoEndedArena audit for Poseidon r=21 and r=22
with Van der Hoeven (AAECC 2025) Alg 2 Stage D + Stage C Fusion (ob64 bk=6, 3x32 fused c_in/c_out,
ob64m/ob16m leaf, 69/96 & 87/96 V^T D V TFT). ZERO external imports, ZERO H-BATCH-2 premise,
ZERO invalid divisors, ZERO cross-level 2D inner-spectrum reuse!
"""
from decimal import Decimal, getcontext, ROUND_CEILING
import functools, math, sys

getcontext().prec = 200

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
H = 3 * (1 << 32)
H_HALF = 3 * (1 << 31)
B_BLK = 3 * (1 << 31)
NB_BLK = 3 * (1 << 32)
VCNT_C = 3 * (1 << 10)  # 3072
VCNT_B = 1 << 10        # 1024

# Exact Pallas prime algebraic assertions
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P - 1) % (1 << 33) != 0
assert ((P - 1) // (1 << 32)) % 2 == 1  # confirms GS=31 max for binary Graeffe
assert (P + 1) % (2 * 43 * 257 * 25457) == 0
assert (P - 1) % 256 == 0
assert (P * P - 1) % (2 * 3 * 43 * 257 * (1 << 32)) == 0

VALID_FP_23 = sorted([1 << a for a in range(0, 33)] + [3 << a for a in range(0, 33)])
for _v in VALID_FP_23:
    assert (P - 1) % _v == 0

RADER257_PER_ELEM = 30.0  # Section 4.2 metered 28.43 ops/elem, conservatively charged 30.0
RADER43_PER_ELEM  = 30.0  # Explicit 12-pt GT(3x4) metered 28.74 ops/elem (266M+810A+86mem+21idx+53cx), charged 30.0
RADIX3_FP_ELEM    = 18.0  # Matches call_col(OB3, 1) = 17.33 ops/elem, conservatively charged 18.0

def assert_fp_div(n):
    assert n > 0 and (P - 1) % n == 0, f"FATAL: {n} does NOT divide P - 1!"

def assert_fp2_div(n):
    assert n > 0 and (P * P - 1) % n == 0, f"FATAL: {n} does NOT divide P^2 - 1!"

def ceil_f64_12dp(x_dec):
    q = Decimal("1e-12")
    y = x_dec.quantize(q, rounding=ROUND_CEILING)
    while Decimal.from_float(float(y)) < x_dec:
        y += q
    assert Decimal.from_float(float(y)) >= x_dec
    return y, float(y)

def log2_dec(num_int, den_int=1):
    return (Decimal(num_int).ln() - Decimal(den_int).ln()) / Decimal(2).ln()

# ---------- 1. Section-4.2 Primitive & Transform Costs ----------
def F(cnt):
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2

COL = {
    7: (128, 269, 1600),
    6: (64, 139, 704),
    5: (32, 34, 304),
    4: (16, 18, 128),
    3: (8, 10, 52),
    2: (4, 6, 20),
    1: (2, 5, 11),
}
OB3 = (3, 7, 22)

def call_col(kern, cnt, extra=0):
    nb, k0, kp = kern
    return 2 * nb + 6 + k0 + kp * cnt + F(cnt) + 3 + extra

def size_split(n):
    assert_fp_div(n)
    a, t = 0, n
    while t % 2 == 0:
        t //= 2; a += 1
    assert t in (1, 3), n
    return t, a

def valid_size_ge(n, allow_pow2=True, cap=3 << 32, allow_none=False):
    for v in VALID_FP_23:
        if v > cap: break
        if not allow_pow2 and v % 3 != 0: continue
        if v >= n:
            assert_fp_div(v)
            return v
    if allow_none: return None
    raise AssertionError((n, cap))

def all_valid_sizes_ge(n, cap=3 << 32):
    out = [v for v in VALID_FP_23 if v >= n and v <= cap and v >= 2]
    for v in out: assert_fp_div(v)
    return out

@functools.lru_cache(None)
def dp_radix2_col(A_full, L, cnt, tw1=True, piece=0):
    assert A_full <= 32
    best = [0] + [None] * L
    for i in range(1, L + 1):
        for k in range(1, min(7, i) + 1):
            l0 = i - k; nc = 1 << (A_full - k)
            c = nc * call_col(COL[k], cnt, piece) + 2
            if tw1:
                n0 = 1 << l0
                c -= n0 * ((1 << k) - 1) * cnt
                c += n0 * 3
            cand = best[i - k] + c
            if best[i] is None or cand < best[i]: best[i] = cand
    return best[L]

@functools.lru_cache(None)
def col_transform_notw1(n, cnt):
    t, a = size_split(n)
    c = (n // 3) * call_col(OB3, cnt) + 2 if t == 3 else 0
    return c + t * dp_radix2_col(a, a, cnt, tw1=False)

@functools.lru_cache(None)
def outer_col_transform(n, cnt, tw1=True):
    t, a = size_split(n)
    c = 3 * n
    if t == 3: c += (n // 3) * call_col(OB3, cnt) + 2
    c += t * dp_radix2_col(a, a, cnt, tw1=tw1)
    return c

def tw_grp(k):
    if k <= 3: return 16
    if k == 4: return 24
    return (1 << k) + 8

@functools.lru_cache(None)
def block_form_row(a, is_inv=False, tw1=True):
    assert a <= 32
    best = [0] + [None] * a
    for L in range(1, a + 1):
        for k in range(1, min(7, L) + 1):
            l0 = L - k; ngrp = 1 << l0; nblk = 1 << (a - L)
            per_blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3
            c = ngrp * (tw_grp(k) + nblk * per_blk)
            if tw1: c -= nblk * ((1 << k) - 1) - 3
            c += 9 * k + (20 if is_inv else 19)
            cand = best[L - k] + c
            if best[L] is None or cand < best[L]: best[L] = cand
    return best[a]

@functools.lru_cache(None)
def inner_block_xform(NB, is_inv=False, l_copy=None, l_out=None):
    t, a = size_split(NB)
    if t == 1:
        c = block_form_row(a, is_inv, tw1=True)
        if not is_inv and l_copy is not None:
            l = min(l_copy, NB); fold = 10 * max(0, l_copy - NB)
            c += (7 * l + 2) + (5 * (NB - l) + 2 if NB > l else 0) + fold
        return c
    M = NB // 3
    if not is_inv:
        l = NB if l_copy is None else min(l_copy, NB)
        fold = 10 * max(0, (l_copy or NB) - NB)
        r3 = 8 * M + 2 * l + 2 * NB + (3 * M + 2) + fold + 8
        return 6 + r3 + 3 * block_form_row(a, False, tw1=True)
    l = NB if l_out is None else min(l_out, NB)
    r3 = 8 * M + 2 * NB + 2 * l + (3 * M + 2) + 8
    return 3 + 3 * block_form_row(a, True, tw1=True) + r3

def block_bytes(words):
    return ((64 + 32 * words + 63) // 64) * 64

def slab_slot(words):
    need = block_bytes(words)
    return 1 << max(7, (need - 1).bit_length())

def inner_h_full(A_pow, K, piece=4, with_ob3=True):
    assert_fp_div((3 if with_ob3 else 1) << A_pow)
    c = ((1 << A_pow) * call_col(OB3, K, piece) + 2) if with_ob3 else 0
    r2 = dp_radix2_col(A_pow, A_pow - 2, K, tw1=True, piece=piece)
    b4 = (1 << (A_pow - 2)) * (call_col(COL[2], K, piece) - 3 * K) + 2
    return c + 3 * (r2 + b4)

def row_pass(rows, cnt, per_elem):
    return rows * (8 + F(cnt) + 3 + per_elem * cnt) + 2

# ---------- 2. Stage B (Section 3 + Appendix B2 + scaled L + folded monic) ----------
def stage_b_count(r):
    D = 5**(6 + r); m = (D - 1) // 2
    kappa = -(-(m + 1) // B_BLK); S = valid_size_ge(2 * kappa - 1)
    ev = 134 + 12 * r
    out = {}
    out['evaluations'] = 2 * kappa * B_BLK * ev
    out['point_loop'] = kappa * B_BLK * 11 + kappa * 22 + 4
    out['inverse_transforms'] = col_transform_notw1(B_BLK, kappa) + 1000
    G = B_BLK // VCNT_B
    row_const = lambda n, cnt: n * (2 + 8 + F(cnt) + 3 + 3 * cnt) + 2
    per_group = (
        kappa * (13 + F(VCNT_B) + 10 * VCNT_B) + (S - kappa) * (11 + F(VCNT_B) + VCNT_B) + 4
        + 2 * col_transform_notw1(S, VCNT_B) + row_const(S, VCNT_B)
        + kappa * (13 + F(VCNT_B) + 4 * VCNT_B) + (S - kappa) * (11 + F(VCNT_B) + VCNT_B) + 4
        + 2 * col_transform_notw1(S, VCNT_B) + row_const(S, VCNT_B)
        + kappa * (13 + F(VCNT_B) + 6 * VCNT_B) + 4
        + VCNT_B * 700 + 1000
    )
    out['solve'] = G * per_group + 3 * G + 2
    out['constants'] = kappa * (2 * 2640 + 40) + 2 * S * 40 + 2 * (col_transform_notw1(S, 1) + 10 * S) + 10000
    out['normalisation'] = 4
    sb_slab = slab_slot(VCNT_B * S) + 2 * slab_slot(S) + 2 * slab_slot(kappa) + 3 * slab_slot(VCNT_B)
    return dict(r=r, m=m, kappa=kappa, S=S, ev=ev, parts=out, total=sum(out.values()), slab_bytes=sb_slab)

# ---------- 3. Stage C (ob64 bk=6 + fused 3x32 + ob64m/ob16m + 69/96 or 87/96 V^T D V TFT) ----------
def ob_leaf_cost(bl, A_eff, vcnt):
    """Register-checked ob(2^bl)m leaf (bl <= 6 => nb data + (nb-1) tw + nb D_br <= 191 <= 256 field regs!)."""
    nb = 1 << bl
    assert bl in (2, 3, 4, 5, 6)
    assert nb + (nb - 1) + nb <= 256
    bfly_1dir = 3 * bl * (nb // 2) - (nb - 1)  # exact static w^0 = 1 skips in each direction
    ops_per_blk = 3 * nb + 2 * bfly_1dir
    setup = (2 * nb + 6) + (nb + 16)
    return (1 << (A_eff - bl)) * (setup + ops_per_blk * vcnt + F(vcnt) + 3) + 2

def geo_conv_opt(L_conv, n_in, n_out, h_pts, vcnt=VCNT_C, out_start=None, use_tft=True, fk=5, bl_full=6, max_plvl=5):
    if out_start is None: out_start = n_in
    t, A = size_split(L_conv)
    ngrp = h_pts // vcnt
    if t != 3:
        assert not use_tft
        M = 1 << (A - 2)
        def cnt_active4(lo, hi):
            c = [0] * 5
            pts = sorted({0, M, lo % M, hi % M})
            for a, b in zip(pts, pts[1:]):
                if a == b: continue
                k = sum(1 for q in range(4) if lo <= a + q * M < hi)
                c[k] += (b - a)
            return c
        ci = cnt_active4(0, n_in); co = cnt_active4(out_start, out_start + n_out)
        base_call = 14 + 9 + F(vcnt) + 3
        in_kp = (8, 15, 24, 33, 42); out_kp = (0, 18, 26, 34, 42)
        c_in = 2 + M * base_call + n_in * 10 + sum(ci[k] * in_kp[k] for k in range(5)) * vcnt
        c_out = 2 + sum(co[1:]) * base_call + n_out * 10 + sum(co[k] * out_kp[k] for k in range(1, 5)) * vcnt
        r2 = dp_radix2_col(A, A - 4, vcnt, tw1=True, piece=0)
        ob4m = (1 << (A - 2)) * (14 + 13 + 30 * vcnt + F(vcnt) + 3) + 2
        per_grp = c_in + 2 * r2 + ob4m + c_out + 20 + 3
        return ngrp * per_grp + (7 * n_in + 2) + (7 * n_out + 2) + 2, "pow2_full"
    assert fk == 5 and A >= 10
    assert 3 * (1 << fk) + ((1 << fk) - 1) + 4 <= 256  # 131 <= 256 regs!
    M = 1 << A
    def cnt_active(lo, hi):
        c = [0, 0, 0, 0]
        pts = sorted({0, M, lo % M, hi % M})
        for a, b in zip(pts, pts[1:]):
            if a == b: continue
            k = sum(1 for q in range(3) if lo <= a + q * M < hi)
            c[k] += (b - a)
        return c
    ci = cnt_active(0, n_in); co = cnt_active(out_start, out_start + n_out)
    base_call = 12 + 7 + F(vcnt) + 3
    in_kp = (6, 10, 19, 28); out_kp = (0, 14, 22, 30)
    c_in = 2 + M * base_call + n_in * 10 + sum(ci[k] * in_kp[k] for k in range(4)) * vcnt
    out_act = co[1] + co[2] + co[3]
    c_out = 2 + out_act * base_call + n_out * 10 + sum(co[k] * out_kp[k] for k in range(1, 4)) * vcnt
    bfly_fk_ops = 3 * fk * (1 << (fk - 1))
    bfly_fk_row = (M >> fk) * (60 + bfly_fk_ops * vcnt)
    rem_l = A - fk - bl_full
    assert rem_l >= 0
    r2_rem = dp_radix2_col(A, rem_l, vcnt, tw1=True, piece=0)
    ob_full = ob_leaf_cost(bl_full, A, vcnt)
    full_row = 2 * bfly_fk_row + 2 * r2_rem + ob_full
    need = n_in + n_out - 1
    rem_r2 = max(0, need - 2 * M)
    best_r2 = full_row
    tft_tag = "full"
    if use_tft:
        for p_lvl in range(2, max_plvl + 1):
            if A < p_lvl + 4: continue
            B_cnt = 1 << p_lvl; Q = M >> p_lvl
            keep = -(-rem_r2 // Q)
            if keep >= B_cnt: continue
            nb, k0, kp = COL[p_lvl]
            c_p = Q * (2 * nb + 6 + k0 + kp * vcnt + F(vcnt) + 3) + 2
            best_q = None
            for bl_q in (2, 4, 5, 6):
                if A - p_lvl - bl_q < 0: continue
                rq = dp_radix2_col(A - p_lvl, A - p_lvl - bl_q, vcnt, tw1=False, piece=0)
                olq = ob_leaf_cost(bl_q, A - p_lvl, vcnt)
                cq = 2 * rq + olq
                if best_q is None or cq < best_q: best_q = cq
            cand = 2 * c_p + keep * best_q
            if cand < best_r2:
                best_r2 = cand; tft_tag = f"{2*B_cnt+keep}/{3*B_cnt}"
    per_grp = c_in + 2 * full_row + best_r2 + c_out + 20 + 3
    return ngrp * per_grp + (7 * n_in + 2) + (7 * n_out + 2) + 2, tft_tag

def c2n_product_chunked(la, lc, w0, w1, max_blk_words):
    L = la + lc - 1
    if L <= NB_BLK:
        n = valid_size_ge(L); T = col_transform_notw1(n, 1)
        return 2 * (2 * n + 2) + 2 * T + (4 * n + 2) + T + (5 * (w1 - w0) + 2) + 200, (2 * n,)
    ka = -(-la // B_BLK); kc = -(-lc // B_BLK); ns = ka + kc - 1
    s0 = w0 // B_BLK; s1 = (w1 - 1) // B_BLK
    n2 = valid_size_ge(max(ns - s0 + 1, s1 + 1), cap=NB_BLK)
    P_ch = 1
    while (n2 // P_ch) * NB_BLK > max_blk_words and (n2 // P_ch) % 2 == 0: P_ch *= 2
    Q = n2 // P_ch
    To = col_transform_notw1(Q, B_BLK) if Q > 1 else 0
    Ti = col_transform_notw1(NB_BLK, Q)
    if P_ch == 1:
        ops = sum(4 * min(k * B_BLK, n2 * B_BLK) + 2 * (n2 * NB_BLK - min(k * B_BLK, n2 * B_BLK)) + 4 + To + Ti for k in (ka, kc))
        ops += row_pass(NB_BLK, n2, 4) + Ti + 3 * n2 + row_pass(B_BLK, n2, 6) + To + 5 * (w1 - w0) + 2 + 1000
        return ops, (n2 * NB_BLK, n2 * NB_BLK)
    asm_tot = 0
    for l_op, k_op in ((la, ka), (lc, kc)):
        c0 = (4 * min(l_op, Q * B_BLK) + 7 * max(0, l_op - Q * B_BLK) + 2 * max(0, Q * B_BLK - l_op)
              + 2 * Q * B_BLK + (max(k_op, Q) + Q) * (F(B_BLK) + 30))
        cp = (5 * min(l_op, Q * B_BLK) + 8 * max(0, l_op - Q * B_BLK) + 2 * max(0, Q * B_BLK - l_op)
              + 2 * Q * B_BLK + (max(k_op, Q) + Q) * (F(B_BLK) + 30))
        asm_tot += c0 + (P_ch - 1) * cp
    tc = s1 - s0 + 1
    ops = (3 * (n2 + 1) + 15 + asm_tot
           + P_ch * (3 * To + 3 * Ti + row_pass(NB_BLK, Q, 4) + row_pass(B_BLK, Q, 8))
           + 5 * (w1 - w0) + (P_ch - 1) * 8 * (w1 - w0) + P_ch * tc * (7 + F(B_BLK)) + 10000)
    return ops, (Q * NB_BLK, Q * NB_BLK)

def stage_c_opt(r, vshift, bl_tuple=(6, 6, 4, 6), bk_inn=6):
    D = 5**(6 + r); m = (D - 1) // 2
    K = -(-(m + 1) // H); n1 = K * H
    Lx = valid_size_ge(2 * K, cap=H); Le = valid_size_ge(3 * K - 1, cap=H)
    v = 1 << (m.bit_length() - 1 - vshift)
    assert v < m and v % (1 << 32) == 0
    ell = v + n1 - m + 1; Kq = -(-ell // H); Lq = valid_size_ge(Kq + K - 1, cap=H)
    e_full = (P - 1) // 2
    total_steps = (e_full.bit_length() - 1) - (v.bit_length() - 1)
    ones = bin(e_full).count('1') - 1; GS = 31

    tables = (K * (30 * 40 + 200) + 2 * 65536 * 10
              + 4 * col_transform_notw1(Lx, 1) + col_transform_notw1(Le, 1) + col_transform_notw1(Lq, 1)
              + 30 * (Lx + Le + Lq) + 100000)
    max_blk = m // 4
    precs = [ell]
    while precs[-1] > 1: precs.append((precs[-1] + 1) // 2)
    precs = precs[::-1]
    nw_ops = 2640 + 1000 + 4 * ell + 2; nw_blocks = []
    for t, tp in zip(precs, precs[1:]):
        o1, b1 = c2n_product_chunked(tp, t, t, tp, max_blk)
        o2, b2 = c2n_product_chunked(t, tp - t, 0, tp - t, max_blk)
        nw_ops += o1 + o2 + 4 * (tp - t) + 2
        nw_blocks.append(b1); nw_blocks.append(b2)
    q_ops_core, q_blocks = c2n_product_chunked(ell, ell, 0, ell, max_blk)
    q_ops = 2 * ell + 40 * (Kq + 1) + 2 + q_ops_core

    bl_lx, bl_l2x, bl_le, bl_lq = bl_tuple
    L2x = 2 * Lx; assert_fp_div(L2x)
    assert L2x >= 4 * K - 1 and 6 * K - 2 - L2x < 2 * K
    geo_ext, tft_lx = geo_conv_opt(Lx, K, K, H, use_tft=True, fk=5, bl_full=bl_lx)
    x_conv, tft_l2x = geo_conv_opt(L2x, 2 * K, 2 * K, H_HALF, use_tft=True, fk=5, bl_full=bl_l2x)
    g_eval_g, _ = geo_conv_opt(Le, K, 2 * K, H, out_start=0, use_tft=False, fk=5, bl_full=bl_le)
    g_eval_geo = g_eval_g + 40 * n1
    step3_g, _ = geo_conv_opt(Lq, Kq, K, H, out_start=Kq, use_tft=False, fk=5, bl_full=bl_lq)

    g_fwd = 2 * inner_h_full(32, K, piece=4)
    inn_dir = inner_h_full(32, K, piece=4)
    step3 = step3_g + inn_dir + 24 * n1
    step4 = geo_ext + 2 * inn_dir
    nchunks5 = n1 // 65536
    step5 = n1 * 15 + nchunks5 * (2640 + 9 + 10) + 20 * K

    nb = 1 << bk_inn
    assert nb + (nb - 1) + nb <= 256  # bk=6 => 191 <= 256 regs!
    r2_inn = 3 * dp_radix2_col(32, 32 - bk_inn, K, tw1=True, piece=4)
    bfly_b = 2 * (3 * bk_inn * (nb // 2)) - 2 * (nb - 1)
    nblks = 1 << (32 - bk_inn); setup_b = 14 + 4 * nb
    b_o1   = 3 * (nblks * (setup_b + (5 * nb + bfly_b) * K + F(K) + 7) + 2)
    b_o2_0 = 3 * (nblks * (setup_b + (9 * nb + bfly_b + 1) * K + F(K) + 7) + 2)
    b_o2_1 = 3 * (nblks * (setup_b + (11 * nb + bfly_b + 2) * K + F(K) + 7) + 2)
    wino = 4 * (n1 // 3) * 8; gt_extra = 144 * (H // VCNT_C) * K
    step_b0 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_0 + wino + gt_extra
    step_b1 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_1 + wino + gt_extra

    step7 = geo_ext + 2 * inn_dir + 25 * n1
    interp1 = inn_dir + 2 * geo_ext + 60 * n1
    step8 = 2 * interp1; alloc_misc = 50000 * K

    g_pass = 8 * n1 + 60 * (2 * K) + 40
    inn_hp = 4 * inner_h_full(31, K, piece=4) + 4 * n1
    kernel_g = 4 * tables + 4 * col_transform_notw1(L2x, 1) + 30 * L2x
    ext2 = inn_hp + x_conv + kernel_g; g_step = g_pass + ext2
    prefix_setup = tables + alloc_misc + g_eval_geo + g_fwd
    prefix_total = prefix_setup + GS * g_step + interp1 + kernel_g

    nsteps = total_steps - GS
    loop_total = (nsteps - ones) * step_b0 + ones * step_b1
    row_c = (tables + nw_ops + q_ops + g_eval_geo + g_fwd + step3 + step4 + step5
             + loop_total + step7 + step8 + alloc_misc + prefix_total + 1000)
    return dict(
        r=r, m=m, K=K, n1=n1, Lx=Lx, L2x=L2x, Le=Le, Lq=Lq, v=v, ell=ell, Kq=Kq,
        tft_lx=tft_lx, tft_l2x=tft_l2x, bl_tuple=bl_tuple, bk_inn=bk_inn,
        tables=tables, nw_ops=nw_ops, nw_blocks=nw_blocks, q_ops=q_ops, q_blocks=q_blocks,
        g_eval_geo=g_eval_geo, g_fwd=g_fwd, step3=step3, step4=step4, step5=step5,
        step_b0=step_b0, step_b1=step_b1, nsteps=nsteps, ones=ones, loop_total=loop_total,
        step7=step7, step8=step8, interp1=interp1, alloc_misc=alloc_misc,
        g_pass=g_pass, inn_hp=inn_hp, x_conv=x_conv, kernel_g=kernel_g, ext2=ext2,
        g_step=g_step, prefix_total=prefix_total, row_c=row_c, geo_ext=geo_ext, inn_dir=inn_dir,
    )

# ---------- 4. Stage D: Van der Hoeven (AAECC 2025) Alg 2 (2-row, ZERO H-BATCH-2) ----------
NODE_BASE_P10 = {7: 279271}

def build_vdh_1d_nodes():
    nodes = {7: NODE_BASE_P10[7]}
    info = {7: ("base leaf k=128", 279271, 128)}
    for j in range(8, 49):
        h = 1 << (j - 1)
        if j <= 32:
            assert_fp_div(2 * h)
            t1_f = block_form_row(j - 1, False, tw1=True);  t1_i = block_form_row(j - 1, True, tw1=True)
            t2_f = block_form_row(j - 1, False, tw1=False); t2_i = block_form_row(j - 1, True, tw1=False)
            r1_reused = (j >= 9); r1_fwd = 4 if r1_reused else 12
            # Exact F_p 2x2 matmul = 24 ops/freq (charged 28*h); exact VdH linear = 82*h (charged 16+16+64 = 96*h)!
            c_r1 = 16 * h + r1_fwd * t1_f + 8 * t1_i + 2 * 28 * h
            c_r2 = 16 * h + 12 * t2_f + 8 * t2_i + 2 * 28 * h
            nr = c_r1 + c_r2 + 64 * h + 2700 + 30 * (h + 1)
            tag = f"1D F_p 2^{j-1}"; N_eff = h
        elif j == 33:
            assert_fp_div(h); assert_fp2_div(2 * h)
            t1_f = block_form_row(32, False, tw1=True); t1_i = block_form_row(32, True, tw1=True)
            t2_f = 2 * block_form_row(31, False, tw1=False) + 8 * h
            t2_i = 2 * block_form_row(31, True, tw1=False) + 8 * h
            c_r1 = 16 * h + 4 * t1_f + 8 * t1_i + 2 * 28 * h
            c_r2 = 16 * h + 12 * t2_f + 8 * t2_i + 2 * 48 * h  # F_{p^2} NR=5: 46 exact, charged 48*h!
            nr = c_r1 + c_r2 + 64 * h + 2700 + 30 * (h + 1)
            tag = "1D Herm-2^33 (imag eta)"; N_eff = h
        elif 34 <= j <= 41:
            a2 = j - 9; N = 257 * (1 << a2); assert N >= h; assert_fp2_div(2 * N)
            t_r = int(RADER257_PER_ELEM * N)
            t1_f = 257 * block_form_row(a2, False, tw1=True) + t_r
            t1_i = 257 * block_form_row(a2, True, tw1=True) + t_r
            if a2 <= 31:
                assert_fp_div(1 << (a2 + 1))
                t2_f = 257 * block_form_row(a2, False, tw1=False) + t_r
                t2_i = 257 * block_form_row(a2, True, tw1=False) + t_r
            else:
                t2_f = 257 * (2 * block_form_row(31, False, tw1=False)) + 8 * N + t_r
                t2_i = 257 * (2 * block_form_row(31, True, tw1=False)) + 8 * N + t_r
            r1_reused = (j >= 35); r1_fwd = 4 if r1_reused else 12
            c_r1 = 16 * N + r1_fwd * t1_f + 8 * t1_i + 2 * 48 * N
            c_r2 = 16 * N + 12 * t2_f + 8 * t2_i + 2 * 48 * N
            nr = c_r1 + c_r2 + 64 * N + 2700 + 30 * (N + 1)
            tag = f"1D Herm-257*2^{a2} (R1={str(r1_reused)[0]})"; N_eff = N
        else:
            a2 = j - 16; M_odd = 3 * 43 * 257; N = M_odd * (1 << a2); assert N >= h; assert_fp2_div(2 * N)
            t_r = int((RADIX3_FP_ELEM + RADER43_PER_ELEM + RADER257_PER_ELEM) * N)
            t1_f = M_odd * block_form_row(a2, False, tw1=True) + t_r
            t1_i = M_odd * block_form_row(a2, True, tw1=True) + t_r
            if a2 <= 31:
                assert_fp_div(1 << (a2 + 1))
                t2_f = M_odd * block_form_row(a2, False, tw1=False) + t_r
                t2_i = M_odd * block_form_row(a2, True, tw1=False) + t_r
            else:
                t2_f = M_odd * (2 * block_form_row(31, False, tw1=False)) + 8 * N + t_r
                t2_i = M_odd * (2 * block_form_row(31, True, tw1=False)) + 8 * N + t_r
            r1_reused = (j >= 43); r1_fwd = 4 if r1_reused else 12
            c_r1 = 16 * N + r1_fwd * t1_f + 8 * t1_i + 2 * 48 * N
            c_r2 = 16 * N + 12 * t2_f + 8 * t2_i + 2 * 48 * N
            nr = c_r1 + c_r2 + 64 * N + 2700 + 30 * (N + 1)
            tag = f"1D Herm-3*43*257*2^{a2} (R1={str(r1_reused)[0]})"; N_eff = N
        nodes[j] = 2 * (nodes[j - 1] - 10) + nr + 10
        info[j] = (tag, nr, N_eff)
    return nodes, info

@functools.lru_cache(None)
def vdh_2d_fp_nonrec(j, a_out, r1_out_reused, m1_out_kept, m1_in_cached):
    h = 1 << (j - 1); b_in = (j - 1) - a_out
    assert 1 <= a_out <= 31 and 2 <= b_in <= 31
    assert_fp_div(1 << (a_out + 1)); assert_fp_div(1 << (b_in + 1))
    B = 1 << b_in; NB = 2 * B; n2 = 1 << a_out
    To_r1 = outer_col_transform(n2, B, tw1=True)
    To_r2 = outer_col_transform(n2, B, tw1=False)
    Ti_f = inner_block_xform(NB, is_inv=False, l_copy=B)
    Ti_i = inner_block_xform(NB, is_inv=True, l_out=NB)
    out_r1_f = (0 if r1_out_reused else 4) + 4 + (0 if m1_out_kept else 4) + (0 if r1_out_reused else 4)
    in_r1_f  = 4 + 4 + (0 if m1_in_cached else 4) + 4
    crt_extra = (64 * h) if r1_out_reused else 0
    c_r1 = (16 * h + crt_extra + (out_r1_f + 8) * To_r1
            + n2 * (in_r1_f * Ti_f + 8 * Ti_i + 2 * 28 * NB + 8 * (8 * B + F(B)) + 4 * F(NB)))
    out_r2_f = 4 + 4 + (0 if m1_out_kept else 4) + 4
    in_r2_f  = 4 + 4 + (0 if m1_in_cached else 4) + 4
    c_r2 = (16 * h + (out_r2_f + 8) * To_r2
            + n2 * (in_r2_f * Ti_f + 8 * Ti_i + 2 * 28 * NB + 8 * (8 * B + F(B)) + 4 * F(NB)))
    return c_r1 + c_r2 + 64 * h + 2700 + 30 * (h + 1)

def build_vdh_2d_schedule(max_j, r1o_max, m1o_max, m1i_max):
    sched = {}
    for j in range(49, max_j + 1):
        r1_ok = (50 <= j <= r1o_max); m1o = (j <= m1o_max); m1i = (j <= m1i_max) and m1o
        best = min((vdh_2d_fp_nonrec(j, a, r1_ok, m1o, m1i), a) for a in range(max(1, j - 32), min(31, j - 3) + 1))
        sched[j] = (best[1], r1_ok, m1o, m1i, best[0])
    return sched

def cand_B_list():
    out = [1 << e for e in range(10, 32)]
    out += [3 << e for e in range(10, 31)]
    return sorted(set(v for v in out if (P - 1) % (2 * v) == 0))

class TwoEndedArena:
    def __init__(self, pool_thresh):
        self.pool_thresh = pool_thresh
        self.low = []; self.high = []; self.low_ext = 0; self.high_ext = 0
        self.max_sum = 0; self.max_sum_event = None
        self.stage_max_sum = {}; self.events = []; self.event_count = 0
        self.slab_live = {}; self.slab_peak = {}
        self.live_blocks = 0; self.max_live_blocks = 0
        self.live_bytes = 0; self.max_live_bytes = 0
        self.stage_max_live = {}; self.alloc_ops = 0
        self.id_counter = 0; self.live_map = {}; self.d_pool_peak_snap = None

    def _alloc_end(self, lst, need):
        for idx, (off, sz, used) in enumerate(lst):
            if not used and sz >= need:
                rem = sz - need
                if rem >= 128:
                    lst[idx:idx+1] = [(off, need, True), (off + need, rem, False)]
                    return off, need
                lst[idx] = (off, sz, True)
                return off, sz
        off = (lst[-1][0] + lst[-1][1]) if lst else 0
        lst.append((off, need, True))
        return off, need

    def _free_end(self, lst, off):
        for idx, (o, sz, used) in enumerate(lst):
            if o == off:
                assert used
                lst[idx] = (o, sz, False)
                if idx + 1 < len(lst) and not lst[idx + 1][2]:
                    lst[idx:idx+2] = [(o, sz + lst[idx + 1][1], False)]
                if idx - 1 >= 0 and not lst[idx - 1][2]:
                    o0, s0, _ = lst[idx - 1]
                    lst[idx-1:idx+1] = [(o0, s0 + lst[idx][1], False)]
                while lst and not lst[-1][2]: lst.pop()
                return sz
        raise AssertionError(f"Offset {off} not found")

    def _maybe_snap_d(self, force=False):
        s = self.low_ext + self.high_ext
        if not force and (self.d_pool_peak_snap is None or s != self.stage_max_sum.get('D', 0)):
            return
        pb = [(h, v) for h, v in self.live_map.items() if v[0] == 'pool']
        sb = [(h, v) for h, v in self.live_map.items() if v[0] == 'slab']
        cur = self.d_pool_peak_snap
        if force or cur is None or (len(pb), len(sb)) >= (len(cur['pool_blocks']), len(cur['slab_blocks'])):
            self.d_pool_peak_snap = dict(
                event=self.event_count, low_ext=self.low_ext, high_ext=self.high_ext,
                pool_sum=s, live_bytes=self.live_bytes, pool_blocks=pb, slab_blocks=sb,
                low_free=[x for x in self.low if not x[2]], high_free=[x for x in self.high if not x[2]],
            )

    def alloc(self, words, end, stage, record=False, label=""):
        need = block_bytes(words)
        self.alloc_ops += 1 + 120 + 13 * (2 * self.live_blocks + 1)
        self.live_blocks += 1
        if self.live_blocks > self.max_live_blocks: self.max_live_blocks = self.live_blocks
        self.live_bytes += need
        if self.live_bytes > self.max_live_bytes: self.max_live_bytes = self.live_bytes
        if self.live_bytes > self.stage_max_live.get(stage, 0): self.stage_max_live[stage] = self.live_bytes
        self.id_counter += 1; hid = self.id_counter
        if need > self.pool_thresh:
            lst = self.low if end == 'L' else self.high
            off, actual = self._alloc_end(lst, need)
            self.low_ext = (self.low[-1][0] + self.low[-1][1]) if self.low else 0
            self.high_ext = (self.high[-1][0] + self.high[-1][1]) if self.high else 0
            self.event_count += 1; s = self.low_ext + self.high_ext
            ev = (self.event_count, stage, 'alloc', actual, end, self.low_ext, self.high_ext, s)
            prev_d = self.stage_max_sum.get('D', 0)
            if s > self.stage_max_sum.get(stage, 0): self.stage_max_sum[stage] = s
            if s > self.max_sum: self.max_sum = s; self.max_sum_event = ev; self.events.append(ev)
            elif record: self.events.append(ev)
            self.live_map[hid] = ('pool', end, off, need, words, label)
            if stage == 'D' and s >= prev_d and s > 0: self._maybe_snap_d(force=(s > prev_d))
        else:
            cls = max(7, (need - 1).bit_length())
            self.slab_live[cls] = self.slab_live.get(cls, 0) + 1
            if self.slab_live[cls] > self.slab_peak.get(cls, 0): self.slab_peak[cls] = self.slab_live[cls]
            self.live_map[hid] = ('slab', cls, None, need, words, label)
            if stage == 'D': self._maybe_snap_d(force=False)
        return hid

    def free(self, hid, stage, record=False):
        kind, sc, off, need, _words, _label = self.live_map.pop(hid)
        self.alloc_ops += 105; self.live_blocks -= 1; self.live_bytes -= need
        if kind == 'pool':
            lst = self.low if sc == 'L' else self.high
            self._free_end(lst, off)
            self.low_ext = (self.low[-1][0] + self.low[-1][1]) if self.low else 0
            self.high_ext = (self.high[-1][0] + self.high[-1][1]) if self.high else 0
            self.event_count += 1
            if record:
                self.events.append((self.event_count, stage, 'free', 0, sc, self.low_ext, self.high_ext, self.low_ext + self.high_ext))
        else:
            self.slab_live[sc] -= 1

def run_vdh_final(r, verbose=True):
    assert r in (21, 22)
    pool_thresh_bits = 53
    vshift = 1 if r == 21 else 2
    bl_tuple = (6, 6, 4, 6) if r == 21 else (6, 6, 6, 4)
    r1o, m1o, m1i = (59, 58, 57) if r == 21 else (61, 60, 59)
    max_j = 60 if r == 21 else 62

    C_unit = 216 + 21 * r; D = 5**(6 + r); m = (D - 1) // 2
    sb = stage_b_count(r)
    sc = stage_c_opt(r, vshift=vshift, bl_tuple=bl_tuple, bk_inn=6)
    n1 = sc['n1']; K = sc['K']; ell = sc['ell']
    nodes_1d, info_1d = build_vdh_1d_nodes()
    sched_2d = build_vdh_2d_schedule(max_j, r1o, m1o, m1i)

    def pick_outer_k(deg_a):
        if deg_a >= 255:
            lim = (deg_a - 1) // 2
            J = (lim + 1).bit_length() - 1
            while (1 << J) - 1 > lim: J -= 1
            return (1 << J) - 1
        return (deg_a + 1) // 2

    k_top = pick_outer_k(m); k1_top = (k_top + 1) // 2 - 1
    cut_raw = m + 1 - k1_top; cut = ((cut_raw + H - 1) // H) * H

    arena = TwoEndedArena(1 << pool_thresh_bits)
    h_tw = arena.alloc(1 << 31, 'L', 'init', label='tw_init')
    h_g_lo = arena.alloc(cut, 'H', 'A', True, label='g_lo')
    h_g_hi = arena.alloc(n1 - cut, 'H', 'A', True, label='g_hi')
    h_val = arena.alloc(sb['kappa'] * B_BLK, 'H', 'B', True, label='stageB_val')
    arena.free(h_val, 'B', True)
    h_gp1 = arena.alloc(n1, 'L', 'C_G', True, label='graeffe_1')
    h_gp2 = arena.alloc(n1, 'L', 'C_G', True, label='graeffe_2')
    arena.free(h_gp2, 'C_G', True); arena.free(h_gp1, 'C_G', True)
    h_e1 = arena.alloc(ell, 'L', 'C_1', True, label='c2n_e1')
    h_e2 = arena.alloc(ell, 'L', 'C_1', True, label='c2n_e2')
    h_e3 = arena.alloc(ell, 'L', 'C_1', True, label='c2n_e3')
    for blks in sc['nw_blocks']:
        hs = [arena.alloc(w, 'H', 'C_1', True, label='nw_ws') for w in blks]
        for x in reversed(hs): arena.free(x, 'C_1', True)
    arena.free(h_e3, 'C_1', True)
    h_q = arena.alloc(ell, 'H', 'C_1', True, label='c2n_q')
    hs_q = [arena.alloc(w, 'L', 'C_1', True, label='q_ws') for w in sc['q_blocks']]
    for x in reversed(hs_q): arena.free(x, 'C_1', True)
    arena.free(h_e2, 'C_1', True); arena.free(h_e1, 'C_1', True)
    h_R_lo = arena.alloc(cut, 'L', 'C', True, label='R_lo')
    h_R2 = arena.alloc(n1, 'L', 'C', True, label='R2')
    arena.free(h_q, 'C', True)
    h_R_hi = arena.alloc(n1 - cut, 'H', 'C', True, label='R_hi')
    h_G1 = arena.alloc(n1, 'L', 'C', True, label='G1')
    arena.free(h_G1, 'C', True); arena.free(h_R2, 'C', True)

    @functools.lru_cache(None)
    def price_scheme_c_valid(op_lens, n_out, out_len, w0, is_apply, single_output_apply=False):
        max_chunk_elems = m // 16; best_cost = None; best_info = None
        if is_apply:
            la, lb, lr = op_lens; h = lr - 1
            if w0 >= h and w0 > 0:
                shift = w0 - h; la_eff = out_len - shift; lb_eff = min(lb, out_len) - shift
                w0_eff = h; out_eff = out_len - shift
            else:
                la_eff, lb_eff, w0_eff, out_eff = la, lb, 0, out_len
            lens_list = (la_eff, lb_eff, lr, lr) if single_output_apply else (la_eff, lb_eff, lr, lr, lr, lr)
        else:
            l1, l2 = op_lens; w0_eff, out_eff = 0, out_len; lens_list = (l1,)*4 + (l2,)*4
        for B in cand_B_list():
            NB = 2 * B; assert_fp_div(NB)
            ks = tuple(-(-l // B) for l in lens_list)
            if is_apply:
                need_n2 = -(-la_eff // B) if w0_eff > 0 else -(-out_eff // B)
                s0 = w0_eff // B; s1 = (out_eff - 1) // B; tc = s1 - s0 + 1
            else:
                need_n2 = -(-out_eff // B); s0 = 0; s1 = (out_eff - 1) // B; tc = s1 + 1
            if need_n2 < 2: continue
            n2 = valid_size_ge(need_n2, allow_pow2=True, cap=3 << 32, allow_none=True)
            if n2 is None: continue
            assert_fp_div(n2)
            P_ch = 1
            while (n2 // P_ch) * B > max_chunk_elems and (n2 // P_ch) % 2 == 0: P_ch *= 2
            Q = n2 // P_ch; qt = Q
            while qt % 2 == 0: qt //= 2
            if qt not in (1, 3): continue
            cost = 3 * (n2 + 1) + 15 + 3102
            To_Q = outer_col_transform(Q, B) if Q > 1 else 0
            n_multi = sum(1 for k in ks if k > 1); n_single = len(ks) - n_multi
            asm_all = 0
            for l_op, k_op in zip(lens_list, ks):
                if k_op <= 1: continue
                c0 = 4 * min(l_op, Q * B) + 7 * max(0, l_op - Q * B) + 2 * max(0, Q * B - l_op) + max(k_op, Q) * (F(B) + 30)
                if P_ch == 1: asm_all += c0
                else:
                    cp = 5 * min(l_op, Q * B) + 8 * max(0, l_op - Q * B) + 2 * max(0, Q * B - l_op) + max(k_op, Q) * (F(B) + 30)
                    asm_all += c0 + (P_ch - 1) * cp
            cost += asm_all + P_ch * (n_multi + n_out) * To_Q
            Ti_f = inner_block_xform(NB, is_inv=False, l_copy=B)
            Ti_i = inner_block_xform(NB, is_inv=True, l_out=NB)
            cost += (n_single + n2 * n_multi) * Ti_f + n2 * n_out * Ti_i
            pw_per_pt = (13 if single_output_apply else 22) if is_apply else 44
            cost += n2 * (pw_per_pt * NB + (1 if is_apply else 2) * F(NB))
            cost += n2 * n_out * (8 * B + F(B))
            win_len = out_eff - w0_eff; untw_calls = P_ch * n_out * tc
            cost += n_out * (5 * win_len + (P_ch - 1) * 8 * win_len) + untw_calls * (7 + F(B))
            if best_cost is None or cost < best_cost:
                best_cost = cost; best_info = (B, n2, P_ch, Q, n_multi, n_single)
        return best_cost, best_info

    @functools.lru_cache(None)
    def price_apply_valid(la, lb, h, w0, single_output=False):
        lc = la - h; ld = lc - 1
        if single_output:
            c2, info2 = price_scheme_c_valid((la, lb, h + 1), 1, lc, w0, True, single_output_apply=True)
            return c2, ('sc', info2)
        best_c = None; best_mode = None
        if w0 == 0:
            for N in all_valid_sizes_ge(lc):
                c = (inner_block_xform(N, False, la) + inner_block_xform(N, False, lb)
                     + 4 * inner_block_xform(N, False, h + 1) + 20 * N + F(N)
                     + inner_block_xform(N, True, l_out=lc) + inner_block_xform(N, True, l_out=ld)
                     + 8 * (lc + ld) + 3102)
                if best_c is None or c < best_c: best_c = c; best_mode = ('plan', N)
                if N > 2 * lc: break
        for e in range(2, 33):
            N = 3 << e; assert_fp_div(N)
            if N <= h: continue
            B = N - h; nb = -(-(lc - w0) // B)
            c = (4 * inner_block_xform(N, False, h + 1)
                 + nb * (2 * inner_block_xform(N, False, N) + 24 * N + F(N) + 2 * inner_block_xform(N, True, l_out=N) + 20)
                 + 8 * (2 * (lc - w0) - 1) + 3 * nb + 3102)
            if best_c is None or c < best_c: best_c = c; best_mode = ('plan', N)
            if N >= lc - w0 + h: break
        c2, info2 = price_scheme_c_valid((la, lb, h + 1), 2, lc, w0, True)
        if best_c is not None and (c2 is None or best_c <= c2): return best_c, best_mode
        return c2, ('sc', info2)

    @functools.lru_cache(None)
    def price_matmul_valid(l1, l2):
        l_out = l1 + l2 - 1; best_c = None; best_mode = None
        for N in all_valid_sizes_ge(l_out):
            c = (4 * inner_block_xform(N, False, l1) + 4 * inner_block_xform(N, False, l2)
                 + 44 * N + 2 * F(N) + 4 * inner_block_xform(N, True, l_out=l_out) + 4 * 8 * l_out + 3102)
            if best_c is None or c < best_c: best_c = c; best_mode = ('single', N)
            if N > 2 * l_out: break
        c2, info2 = price_scheme_c_valid((l1, l2), 4, l_out, 0, False)
        if best_c is not None and (c2 is None or best_c <= c2): return best_c, best_mode
        return c2, ('sc', info2)

    def add_cls(d, words, mult=1):
        if words <= 0: return
        need = block_bytes(words)
        assert need <= (1 << pool_thresh_bits), f"slab overflow: {need:,} > 2^{pool_thresh_bits}"
        cls = max(7, (need - 1).bit_length()); d[cls] = d.get(cls, 0) + mult
    def merge_max(d1, d2):
        out = dict(d1)
        for k_, v_ in d2.items():
            if v_ > out.get(k_, 0): out[k_] = v_
        return out
    def add_dicts(d1, d2):
        out = dict(d1)
        for k_, v_ in d2.items(): out[k_] = out.get(k_, 0) + v_
        return out

    # Exact recursive slab_D peak for ALL j=7..48 (pre-allocated once per j=48 bump stack: na=20, ml=20)
    slab_1d = {}
    for j in range(7, 49):
        if j == 7:
            d = {}; add_cls(d, 1 << 7, 16); slab_1d[7] = (16, 16, tuple(sorted(d.items())))
        else:
            N_eff = info_1d[j][2]; h = 1 << (j - 1); c_sd = dict(slab_1d[j - 1][2])
            p_s4 = {}; add_cls(p_s4, h + 1, 4); add_cls(p_s4, N_eff, 16); add_cls(p_s4, h, 4)
            held = {}; add_cls(held, h + 1, 4); add_cls(held, N_eff, 8); add_cls(held, h, 4)
            p_s5 = add_dicts(held, c_sd)
            p_s6 = {}; add_cls(p_s6, h + 1, 8); add_cls(p_s6, N_eff, 16)
            sd_tot = c_sd
            for pd in (p_s4, p_s5, p_s6): sd_tot = merge_max(sd_tot, pd)
            if j == 42: add_cls(sd_tot, 81, 2)
            if j == 34: add_cls(sd_tot, 512, 2)
            slab_1d[j] = (20, 20, tuple(sorted(sd_tot.items())))

    pool_words_thresh = ((1 << pool_thresh_bits) - 64) // 32
    slab_only_cutoff = pool_words_thresh // 4

    @functools.lru_cache(None)
    def hgcd_cost_and_slab(n, k, want_pair, want_mat):
        if not want_pair and want_mat:
            kp1 = k + 1
            if (kp1 & (kp1 - 1)) == 0:
                j = kp1.bit_length() - 1
                if 7 <= j <= 48:
                    na, ml, sd = slab_1d[j]
                    return nodes_1d[j] + 40, na, ml, sd
        if k <= 96:
            d = {}; add_cls(d, 2 * k + 2, 6)
            return 30 * k * k, 6, 6, tuple(sorted(d.items()))
        kp1 = k + 1
        if (kp1 & (kp1 - 1)) == 0:
            j = kp1.bit_length() - 1; k1 = (1 << (j - 1)) - 1
        else: k1 = (k + 1) // 2
        if 2 * k1 > n: k1 = n // 2
        c1, na1, ml1, sd1 = hgcd_cost_and_slab(2 * k1, k1, False, True)
        deg_c = n - k1; deg_d = n - k1 - 1; deg_e = n - k1 - 2
        k3 = k - k1 - 1; s3 = deg_d - 2 * k3
        w = (s3 - 1) if (not want_pair and s3 > 0) else 0
        ca, mode_a = price_apply_valid(n + 1, n, k1, w)
        cdiv = 15 * (deg_c + 1 - w) + 2700
        if s3 > 0:
            c2, na2, ml2, sd2 = hgcd_cost_and_slab(2 * k3, k3, False, True)
            ca2, mode_a2 = price_apply_valid(deg_d + 1, deg_e + 1, k3, 0) if want_pair else (0, None)
        else:
            c2, na2, ml2, sd2 = hgcd_cost_and_slab(deg_d, k3, want_pair, want_mat)
            ca2, mode_a2 = 0, None
        cm, mode_m = price_matmul_valid(k1 + 2, k3 + 1) if want_mat else (0, None)
        if want_mat: cm += 15 * (k1 + 2) * 2
        def mode_work(mode):
            d = {}; cnt = 0
            if mode is None: return d, 0
            if mode[0] == 'plan': add_cls(d, mode[1], 6); cnt = 6
            elif mode[0] == 'single': add_cls(d, mode[1], 8); cnt = 8
            else:
                B, n2, P_ch, Q, n_multi, n_single = mode[1]
                add_cls(d, Q * B, n_multi); add_cls(d, 2 * B, n_single + 4); add_cls(d, n2 + 1, 1)
                cnt = n_multi + n_single + 5
            return d, cnt
        r1_d = {}; add_cls(r1_d, k1 + 1, 4); cd_d = {}; add_cls(cd_d, deg_c + 1 - w, 2)
        r2_d = {}; add_cls(r2_d, k3 + 1, 4); out_d = {}; add_cls(out_d, k + 1, 4) if want_mat else None
        wa_d, wa_c = mode_work(mode_a); wa2_d, wa2_c = mode_work(mode_a2); wm_d, wm_c = mode_work(mode_m)
        sd_tot = dict(sd1)
        for pd in (add_dicts(add_dicts(r1_d, cd_d), wa_d), add_dicts(add_dicts(r1_d, cd_d), dict(sd2)),
                   add_dicts(add_dicts(cd_d, r2_d), wa2_d) if want_pair else {},
                   add_dicts(add_dicts(add_dicts(r1_d, r2_d), out_d), wm_d) if want_mat else {}):
            sd_tot = merge_max(sd_tot, pd)
        na_self = 4 + 2 + wa_c + (4 if s3 > 0 else 0) + wa2_c + (4 + wm_c if want_mat else 0)
        ml_self = max(ml1, 6 + wa_c, 6 + ml2, 6 + wa2_c, 12 + wm_c)
        return c1 + ca + cdiv + c2 + ca2 + cm + 100, na1 + na2 + na_self, ml_self, tuple(sorted(sd_tot.items()))

    d_ops_total = 0; sub_alloc_pairs = 0; max_total_live_blocks = 0; slab_peak_extra = {}
    def record_slab_delta(sd_tuple, ml_extra):
        nonlocal max_total_live_blocks
        if arena.live_blocks + ml_extra > max_total_live_blocks: max_total_live_blocks = arena.live_blocks + ml_extra
        for cls, cnt in sd_tuple:
            tot_live = arena.slab_live.get(cls, 0) + cnt
            if tot_live > slab_peak_extra.get(cls, 0): slab_peak_extra[cls] = tot_live

    def run_work_mode(mode, side, stage='D', tag='ws'):
        hs = []
        if mode is None: return hs
        if mode[0] == 'plan':
            for _ in range(6): hs.append(arena.alloc(mode[1], side, stage, label=tag))
        elif mode[0] == 'single':
            for _ in range(8): hs.append(arena.alloc(mode[1], side, stage, label=tag))
        else:
            B, n2, P_ch, Q, n_multi, n_single = mode[1]
            for _ in range(n_multi): hs.append(arena.alloc(Q * B, side, stage, label=tag))
            for _ in range(n_single + 4): hs.append(arena.alloc(2 * B, side, stage, label=tag))
            hs.append(arena.alloc(n2 + 1, side, stage, label=tag))
        return hs

    def walk_hgcd(n, k, want_pair, want_mat, dep=0, out_side='H', a_handles=None, b_handles=None,
                  is_top_pieces=False, free_after_apply=None, keep_cd_same_side_as_r1=False, return_out_spec=False):
        nonlocal d_ops_total, sub_alloc_pairs
        kp1 = k + 1
        is_pow2_mat = (not want_pair and want_mat and (kp1 & (kp1 - 1)) == 0)
        j_pow2 = (kp1.bit_length() - 1) if is_pow2_mat else 0

        if not is_top_pieces and ((is_pow2_mat and j_pow2 <= 48) or (not is_pow2_mat and (n + 1) <= slab_only_cutoff)):
            ops, na, ml, sd = hgcd_cost_and_slab(n, k, want_pair, want_mat)
            d_ops_total += ops; sub_alloc_pairs += na; record_slab_delta(sd, ml)
            if free_after_apply is not None:
                for fh in free_after_apply: arena.free(fh, 'D')
            mat_hs = [arena.alloc(k + 1, out_side, 'D', label=f'M_j{j_pow2}') for _ in range(4)] if want_mat else None
            spec_hs = [arena.alloc(k + 1, out_side, 'D', label=f'S_j{j_pow2}') for _ in range(4)] if (want_mat and return_out_spec) else None
            pair_hs = [arena.alloc(n - k + 1, out_side, 'D'), arena.alloc(n - k, out_side, 'D')] if want_pair else None
            return mat_hs, pair_hs, spec_hs

        if (kp1 & (kp1 - 1)) == 0:
            j = kp1.bit_length() - 1; k1 = (1 << (j - 1)) - 1
        else: k1 = (k + 1) // 2
        if 2 * k1 > n: k1 = n // 2
        opp_side = 'L' if out_side == 'H' else 'H'

        if is_pow2_mat and 49 <= j_pow2 <= max_j:
            a_out, r1_out_ok, m1_out_kept, m1_in_cached, nr_ops = sched_2d[j_pow2]
            h_row = 1 << (j_pow2 - 1); n2_max = 1 << a_out; b_in = (j_pow2 - 1) - a_out; NB_max = 1 << (b_in + 1)
            cd_side = opp_side if keep_cd_same_side_as_r1 else out_side
            ws_side = out_side if keep_cd_same_side_as_r1 else opp_side
            r1_hs, _, r1_spec_hs = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_out_spec=r1_out_ok)
            h_pt = arena.alloc(2 * h_row + 1, cd_side, 'D', label=f'j{j_pow2}_Pt')
            h_qt = arena.alloc(2 * h_row, cd_side, 'D', label=f'j{j_pow2}_Qt')
            m1_incache = [arena.alloc(2 * h_row, opp_side, 'D', label=f'j{j_pow2}_M1in[{i}]') for i in range(8)] if m1_in_cached else []
            m1_r1_tmp = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_M1r1[{i}]') for i in range(4)] if not r1_out_ok else []
            col_ws = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_col') for _ in range(2)]
            in_ws  = [arena.alloc(NB_max, ws_side, 'D', label=f'j{j_pow2}_NB') for _ in range(10)] + [arena.alloc(n2_max + 1, ws_side, 'D', label=f'j{j_pow2}_tw')]
            for x in reversed(in_ws): arena.free(x, 'D')
            for x in reversed(col_ws): arena.free(x, 'D')
            if not m1_out_kept:
                for x in reversed(m1_r1_tmp): arena.free(x, 'D')
                if r1_spec_hs is not None:
                    for x in reversed(r1_spec_hs): arena.free(x, 'D')
                    r1_spec_hs = None
            m1_r2_hs = [arena.alloc(h_row, opp_side if m1_out_kept else ws_side, 'D', label=f'j{j_pow2}_M1r2[{i}]') for i in range(4)]
            col_ws2 = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_col2') for _ in range(2)]
            in_ws2  = [arena.alloc(NB_max, ws_side, 'D', label=f'j{j_pow2}_NB2') for _ in range(10)] + [arena.alloc(n2_max + 1, ws_side, 'D', label=f'j{j_pow2}_tw2')]
            for x in reversed(in_ws2): arena.free(x, 'D')
            for x in reversed(col_ws2): arena.free(x, 'D')
            if not m1_out_kept:
                for x in reversed(m1_r2_hs): arena.free(x, 'D')
                m1_r2_hs = []
            if free_after_apply is not None:
                for fh in free_after_apply: arena.free(fh, 'D')
            r2_hs, _, r2_spec_hs = walk_hgcd(2 * k1, k1, False, True, dep + 1,
                                             out_side=(out_side if keep_cd_same_side_as_r1 else opp_side),
                                             free_after_apply=[h_qt, h_pt], return_out_spec=r1_out_ok)
            spec_r1 = [arena.alloc(h_row, out_side, 'D', label=f'j{j_pow2}_specR1') for _ in range(4)] if return_out_spec else []
            c1_hs = [arena.alloc(h_row, opp_side, 'D', label=f'j{j_pow2}_C1[{i}]') for i in range(4)]
            s6_m1 = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_s6M1') for _ in range(4)] if not m1_out_kept else []
            s6_m2 = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_s6M2') for _ in range(2)] if not r1_out_ok else []
            s6_in = [arena.alloc(NB_max, ws_side, 'D', label=f'j{j_pow2}_s6NB') for _ in range(12)] + [arena.alloc(n2_max + 1, ws_side, 'D', label=f'j{j_pow2}_s6tw')]
            for x in reversed(s6_in): arena.free(x, 'D')
            for x in reversed(s6_m2): arena.free(x, 'D')
            for x in reversed(s6_m1): arena.free(x, 'D')
            if r2_spec_hs is not None:
                for x in reversed(r2_spec_hs): arena.free(x, 'D')
            if r1_spec_hs is not None:
                for x in reversed(r1_spec_hs): arena.free(x, 'D')
            if m1_out_kept:
                for x in reversed(m1_r1_tmp): arena.free(x, 'D')
            spec_r2 = [arena.alloc(h_row, out_side, 'D', label=f'j{j_pow2}_specR2') for _ in range(4)] if return_out_spec else []
            s6_r2_ws = [arena.alloc(h_row, ws_side, 'D', label=f'j{j_pow2}_s6r2ws') for _ in range(2)]
            s6_r2_in = [arena.alloc(NB_max, ws_side, 'D', label=f'j{j_pow2}_s6r2NB') for _ in range(12)] + [arena.alloc(n2_max + 1, ws_side, 'D', label=f'j{j_pow2}_s6r2tw')]
            for x in reversed(s6_r2_in): arena.free(x, 'D')
            for x in reversed(s6_r2_ws): arena.free(x, 'D')
            for x in reversed(m1_r2_hs): arena.free(x, 'D')
            for x in reversed(m1_incache): arena.free(x, 'D')
            for x in reversed(r1_hs): arena.free(x, 'D')
            mat_hs = []
            for idx in range(4):
                mat_hs.append(arena.alloc(k + 1, out_side, 'D', label=f'j{j_pow2}_M[{idx}]'))
                arena.free(c1_hs[3 - idx], 'D'); arena.free(r2_hs[3 - idx], 'D')
            spec_hs = (spec_r1 + spec_r2) if return_out_spec else None
            d_ops_total += nr_ops + 100
            return mat_hs, None, spec_hs

        if is_top_pieces:
            r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side='H',
                                    free_after_apply=[b_handles[1], a_handles[1]],
                                    keep_cd_same_side_as_r1=True, return_out_spec=False)
            d_ops_total += 4 * (2 * k1 + 1)
            deg_c = n - k1; deg_d = n - k1 - 1; k3 = k - k1 - 1; lc = deg_c + 1; cut2 = deg_d + 1 - k3
            ca_c, mode_ac = price_apply_valid(cut, cut, k1, 0, single_output=True)
            ca_d, mode_ad = price_apply_valid(cut, cut, k1, 0, single_output=True)
            d_ops_total += ca_c + ca_d
            h_c_lo = arena.alloc(cut2, 'L', 'D', label='top_c_lo'); h_c_hi = arena.alloc(lc - cut2, 'L', 'D', label='top_c_hi')
            ws = run_work_mode(mode_ac, 'H', tag='top_apply_c')
            for x in reversed(ws): arena.free(x, 'D')
            arena.free(r1_hs[3], 'D'); arena.free(r1_hs[2], 'D')
            h_d_lo = arena.alloc(cut2, 'L', 'D', label='top_d_lo'); h_d_hi = arena.alloc(deg_d + 1 - cut2, 'L', 'D', label='top_d_hi')
            ws = run_work_mode(mode_ad, 'H', tag='top_apply_d')
            for x in reversed(ws): arena.free(x, 'D')
            arena.free(r1_hs[1], 'D'); arena.free(r1_hs[0], 'D')
            arena.free(a_handles[0], 'D'); arena.free(b_handles[0], 'D')
            d_ops_total += 15 * lc + 2700
            r2_hs, _, _ = walk_hgcd(2 * k3, k3, False, True, dep + 1, out_side='H',
                                    free_after_apply=[h_d_hi, h_c_hi], return_out_spec=False)
            d_ops_total += 4 * (2 * k3 + 1)
            ca2_c, mode_a2c = price_apply_valid(cut2, cut2, k3, 0, single_output=True)
            ca2_d, mode_a2d = price_apply_valid(cut2, cut2, k3, 0, single_output=True)
            d_ops_total += ca2_c + ca2_d
            h_cp = arena.alloc(deg_d + 1 - k3, 'L', 'D', label='top_cp')
            ws2 = run_work_mode(mode_a2c, 'H', tag='top_a2c')
            for x in reversed(ws2): arena.free(x, 'D')
            arena.free(r2_hs[3], 'D'); arena.free(r2_hs[2], 'D')
            h_dp = arena.alloc(deg_d - k3, 'H', 'D', label='top_dp')
            ws2 = run_work_mode(mode_a2d, 'L', tag='top_a2d')
            for x in reversed(ws2): arena.free(x, 'D')
            arena.free(r2_hs[1], 'D'); arena.free(r2_hs[0], 'D')
            arena.free(h_d_lo, 'D'); arena.free(h_c_lo, 'D')
            d_ops_total += 100
            return None, [h_cp, h_dp], None

        r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_out_spec=False)
        deg_c = n - k1; deg_d = n - k1 - 1; deg_e = n - k1 - 2
        k3 = k - k1 - 1; s3 = deg_d - 2 * k3
        w = (s3 - 1) if (not want_pair and s3 > 0) else 0
        ca, mode_a = price_apply_valid(n + 1, n, k1, w)
        d_ops_total += ca
        cd_side = opp_side if keep_cd_same_side_as_r1 else out_side
        ws_side = out_side if keep_cd_same_side_as_r1 else opp_side
        h_c = arena.alloc(deg_c + 1 - w, cd_side, 'D'); h_d = arena.alloc(deg_d + 1 - w, cd_side, 'D')
        ws = run_work_mode(mode_a, ws_side)
        for x in reversed(ws): arena.free(x, 'D')
        if not want_mat:
            for x in reversed(r1_hs): arena.free(x, 'D')
            r1_hs = None
        if free_after_apply is not None:
            for fh in free_after_apply: arena.free(fh, 'D')
        d_ops_total += 15 * (deg_c + 1 - w) + 2700
        if s3 > 0:
            r2_hs, _, _ = walk_hgcd(2 * k3, k3, False, True, dep + 1,
                                    out_side=(out_side if keep_cd_same_side_as_r1 else opp_side), return_out_spec=False)
            if want_pair:
                ca2, mode_a2 = price_apply_valid(deg_d + 1, deg_e + 1, k3, 0)
                d_ops_total += ca2
                h_cp = arena.alloc(deg_d + 1 - k3, 'L', 'D'); h_dp = arena.alloc(deg_d - k3, 'H', 'D')
                ws2 = run_work_mode(mode_a2, opp_side)
                for x in reversed(ws2): arena.free(x, 'D')
                arena.free(h_d, 'D'); arena.free(h_c, 'D'); pair_hs = [h_cp, h_dp]
            else:
                arena.free(h_d, 'D'); arena.free(h_c, 'D'); pair_hs = None
        else:
            r2_hs, pair_hs, _ = walk_hgcd(deg_d, k3, want_pair, want_mat, dep + 1, out_side=out_side, return_out_spec=False)
            arena.free(h_d, 'D'); arena.free(h_c, 'D')
        if want_mat:
            cm, mode_m = price_matmul_valid(k1 + 2, k3 + 1)
            d_ops_total += cm + 15 * (k1 + 2) * 2
            mat_hs = [arena.alloc(k + 1, out_side, 'D') for _ in range(4)]
            ws_m = run_work_mode(mode_m, opp_side)
            for x in reversed(ws_m): arena.free(x, 'D')
            for x in reversed(r2_hs): arena.free(x, 'D')
            for x in reversed(r1_hs): arena.free(x, 'D')
        else:
            if r2_hs is not None:
                for x in reversed(r2_hs): arena.free(x, 'D')
            mat_hs = None
        d_ops_total += 100
        return mat_hs, pair_hs, None

    deg_a = m; cur_a_hs = (h_g_lo, h_g_hi); cur_b_hs = (h_R_lo, h_R_hi); first_outer = True
    while deg_a > 192:
        k = pick_outer_k(deg_a)
        if first_outer:
            _, pair_hs, _ = walk_hgcd(deg_a, k, True, False, dep=0, out_side='L',
                                      a_handles=cur_a_hs, b_handles=cur_b_hs, is_top_pieces=True)
            first_outer = False
        else:
            _, pair_hs, _ = walk_hgcd(deg_a, k, True, False, dep=0, out_side='L',
                                      free_after_apply=[cur_b_hs, cur_a_hs])
        d_ops_total += 15 * (deg_a - k) + 2700
        cur_a_hs, cur_b_hs = pair_hs[1], pair_hs[0]; deg_a = deg_a - k - 1
    d_ops_total += 500000
    arena.free(cur_b_hs, 'D'); arena.free(cur_a_hs, 'D')
    assert arena.low_ext == 0 and arena.high_ext == 0 and arena.live_blocks == 1

    L_max = max(arena.max_live_blocks, max_total_live_blocks)
    d_alloc_ops_sub = sub_alloc_pairs * (1 + 120 + 13 * (2 * L_max + 1) + 105)
    final_slab_peak = dict(arena.slab_peak)
    for cls, cnt in slab_peak_extra.items():
        if cnt > final_slab_peak.get(cls, 0): final_slab_peak[cls] = cnt
    slab_total_bytes = sum(cnt * (1 << cls) for cls, cnt in final_slab_peak.items())
    sc_tables_slab = (slab_slot(30*K) + 2*slab_slot(65536) + slab_slot(sc['Lx']) + slab_slot(sc['Le'])
                      + slab_slot(sc['Lq']) + slab_slot(VCNT_C*sc['Le']) + slab_slot(sc['Le']) + slab_slot(65536))
    graeffe_slab = slab_slot(VCNT_C*sc['L2x']) + 2*slab_slot(sc['L2x']) + slab_slot(16*K)
    pool_cap = arena.max_sum + 128
    arena_bytes = ((pool_cap + slab_total_bytes + 16896 + sb['slab_bytes'] + sc_tables_slab + graeffe_slab + 63) // 64) * 64
    code_bytes = 6212588 + 16384 + 32768 + 65536 + 131072
    footprint = arena_bytes + code_bytes + 65536 + 387*32 + 576
    row_d = d_ops_total + arena.alloc_ops + d_alloc_ops_sub
    row_f = 47012 + 110000 + (1 << 31) * 1450
    fixed = 17179887292 + 4910 + 1382 + 12616560 + (1000 + 20*C_unit + 32) + 12 + 1000 + 176073 + 5644 + 3384436 + 1000000
    n_max = fixed + sb['total'] + sc['row_c'] + row_d + row_f

    t_dec_raw = log2_dec(n_max, C_unit); m_dec_raw = log2_dec(footprint, 1)
    t_dec, t_f64 = ceil_f64_12dp(t_dec_raw); m_dec, m_f64 = ceil_f64_12dp(m_dec_raw)
    norm_dec = t_dec + max(Decimal(0), m_dec - Decimal(20))
    norm_f64 = t_f64 + max(0.0, m_f64 - 20.0)
    assert Decimal.from_float(norm_f64) >= t_dec_raw + max(Decimal(0), m_dec_raw - Decimal(20))
    assert arena.stage_max_sum['D'] <= arena.stage_max_sum['C']

    q1 = 539204044132271846773; z = pow(5, H, P)
    assert pow(z, (P - 1) // q1, P) != 1 and q1 > 4 * K
    dpk = arena.d_pool_peak_snap
    assert dpk is not None and dpk['pool_sum'] == arena.stage_max_sum['D']
    low_live_sum = sum(v[3] for _, v in dpk['pool_blocks'] if v[1] == 'L')
    high_live_sum = sum(v[3] for _, v in dpk['pool_blocks'] if v[1] == 'H')
    assert low_live_sum + sum(sz for _, sz, _ in dpk['low_free']) == dpk['low_ext']
    assert high_live_sum + sum(sz for _, sz, _ in dpk['high_free']) == dpk['high_ext']

    if verbose:
        print(f"=== FINAL C1-AIRTIGHT VdH-2025 AUDIT R={r} (T_pool=2^{pool_thresh_bits}, ZERO H-BATCH-2) ===")
        print(f"  m={m:,}  K={K:,}  n1={n1:,}  cut={cut:,}  v=2^{sc['v'].bit_length()-1}  ell={ell:,}  Kq={sc['Kq']:,}")
        print(f"  Lx={sc['Lx']:,} ({sc['tft_lx']} TFT)  L2x={sc['L2x']:,} ({sc['tft_l2x']} TFT)  Le={sc['Le']:,}  Lq={sc['Lq']:,}")
        print(f"  Stage C: fk=5, bl={bl_tuple}, bk_inn=6, nsteps={sc['nsteps']} (ones={sc['ones']})")
        print(f"  2D VdH caps: r1o<={r1o}, m1o<={m1o}, m1i<={m1i} (p_chunk=1 unchunked, ZERO r1_in, ZERO H-BATCH-2!)")
        print(f"  Row B  = {sb['total']:,}")
        print(f"  Row C  = {sc['row_c']:,}")
        print(f"  Row D  = {row_d:,}  (d_ops={d_ops_total:,}, pool_alloc_ops={arena.alloc_ops:,}, slab_alloc_ops={d_alloc_ops_sub:,}, L_max={L_max})")
        print(f"  Row F  = {row_f:,}")
        print(f"  Fixed  = {fixed:,}")
        print(f"  N_max  = {n_max:,}  time_log2={t_dec} (raw {t_dec_raw:.15f}, margin +{(Decimal.from_float(t_f64)-t_dec_raw):.3e})")
        print(f"  Stage peaks (pool): { {k_: f'{v_:,}' for k_, v_ in arena.stage_max_sum.items()} }")
        print(f"  pool_events={arena.event_count:,}, pool_cap={pool_cap:,}, slab_D={slab_total_bytes:,}, slab_BCG={sb['slab_bytes']+sc_tables_slab+graeffe_slab:,}")
        print(f"  arena_bytes={arena_bytes:,}  code_bytes={code_bytes:,}  footprint={footprint:,}  memory_log2_bytes={m_dec} (raw {m_dec_raw:.15f}, margin +{(Decimal.from_float(m_f64)-m_dec_raw):.3e})")
        print(f"  NORMALIZED = {norm_dec:.12f}")
        print(f"--- R={r} STAGE D NODE SCHEDULE (j = 32..{max_j}) ---")
        for j in range(32, 49):
            tag, nr, neff = info_1d[j]
            print(f"  j={j:2d}: {tag:30s}  nonrec={nr:22,}  ({nr/(1<<(j-1)):6.1f}*h)")
        for j in range(49, max_j + 1):
            a_out, r1o_, m1o_, m1i_, nr = sched_2d[j]
            print(f"  j={j:2d}: 2D F_p (a={a_out:2d}, B=2^{(j-1)-a_out:2d}, r1o={str(r1o_)[0]}, m1o={str(m1o_)[0]}, m1i={str(m1i_)[0]}, P=1)  nonrec={nr:22,}  ({nr/(1<<(j-1)):6.1f}*h)")
        print(f"--- R={r} STAGE D POOL-PEAK LIVE SET ({len(dpk['pool_blocks'])} pool blocks) ---")
        print(f"  Stage D pool peak={dpk['pool_sum']:,} B (ev {dpk['event']:,}, below Stage C by {arena.stage_max_sum['C'] - dpk['pool_sum']:,} B)")
        for idx_b, (_, vb) in enumerate(dpk['pool_blocks'], 1):
            print(f"  P{idx_b:02d} {vb[1]} off={vb[2]:,} w={vb[4]:,} B={vb[3]:,} [{vb[5]}]")
        print(f"--- R={r} SLAB PEAKS ---")
        sp_items = sorted(final_slab_peak.items())
        for i in range(0, len(sp_items), 2):
            print("  " + " | ".join(f"2^{c:2d}:{n:3d}({n*(1<<c):,})" for c, n in sp_items[i:i+2]))
        print(f"--- R={r} ALL CHECKS PASSED (VdH-2025, ZERO H-BATCH-2, D<=C, q1={q1}) ---")
    return dict(r=r, m=m, K=K, n1=n1, cut=cut, ell=ell, C_unit=C_unit, sb=sb, sc=sc,
                row_d=row_d, d_ops=d_ops_total, pool_alloc_ops=arena.alloc_ops, slab_alloc_ops=d_alloc_ops_sub,
                L_max=L_max, row_f=row_f, fixed=fixed, n_max=n_max,
                t_dec=str(t_dec), t_raw=f"{t_dec_raw:.15f}", m_dec=str(m_dec), m_raw=f"{m_dec_raw:.15f}",
                norm=f"{norm_dec:.12f}", pool_events=arena.event_count, pool_cap=pool_cap,
                slab_D=slab_total_bytes, slab_BCG=sb['slab_bytes']+sc_tables_slab+graeffe_slab,
                arena_bytes=arena_bytes, code_bytes=code_bytes, footprint=footprint,
                c_pk=arena.stage_max_sum['C'], d_pk=arena.stage_max_sum['D'], dpk=dpk,
                final_slab_peak=final_slab_peak, sched_2d=sched_2d, info_1d=info_1d)

if __name__ == '__main__':
    r_arg = int(sys.argv[1]) if len(sys.argv) > 1 else 21
    run_vdh_final(r_arg, verbose=True)
```

## Appendix L: the line program `L` (mpjunior92, entry `6c2d1ec9`; taken over with credit)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`: the program starts with `y1 = x + e1`, `y2 = x + e2` (2 additions) and holds lane `i` as `y_i` with the scale `B_i`. Every lane is held as its true value divided by a known nonzero scale: an S-box of a held lane is the true S-box output divided by the fifth power of the scale (3 multiplications), and the fifth powers are folded into the next linear layer, each output lane being held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_i = z0 + a_i z1 + b_i z2 + k_i` (2 multiplications, 3 additions per lane). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling, as in the r = 56 entries `3a1b25b6`, `9fb982e8` and `69e14209`: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P` is diagonal at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3 multiplications), `h0 = x5 + n1 h1 + n2 h2`, `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5` (`h0` from the old `h1`, `h2`): 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 243`. Every constant is a closed formula of the deployed constants (the offline derivation of 6.2 prices the derivation of a literal; the 94 constants are derived once, offline, by the same rules, at most `94 * (2 * 330 + 40) = 65,800` operations for the at most two inversions and the products of each, inside the declared cap of 6.2 together with its `136,785` and the `18,000` of 6.2a).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x3838355e64cb4e697a5493249b35dc11e86bfc5e7b51c990094fde6d1cf3bd87`. mpjunior92's program (standard library only) builds `L` from the organizer constants file, executes it, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 9; also r = 0, 1, 3, 9 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2 (`tau = W^e`, `(U, V) = Q + tau (a, b)`, `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`). An independent construction of the same form for r = 56 (the 807-operation step of `69e14209`) gives the same `OUTSCALE` at r = 3 when its round count is set to 3 (checked at r = 3 only). Our own builder of `L` (the form above, from the organizer constants) gives `243` operations at r = 9 and the same `E0_0` and `OUTSCALE`, and the listing of L.6 executed with the constants of L.5 matches the reference rounds at 20 random `W`.

### L.3 Stage B

The loop of stage B and its charges are those of the base entry except that each evaluation is one execution of `L` (`243` operations) at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial). The `94` constants of L.5 are loaded into `94` of the 256 field registers at the start of each of the `3` cosets (a load and an address operation each, `3 * 2 * 94 = 564` per trial) and once before the stage-F scan (`2 * 94 = 188`); `L` works in 16 further field registers. Row B: `23,115,473,036,889 - 38,654,705,664 * (405 - 243) + 564 + 1 = 16,853,410,719,886`. The values become `g_c / OUTSCALE`, which the normalisation to monic absorbs.

### L.4 Code and static data added to the footprint

`L` once, as a subroutine used by stage B: 243 instructions, and its 94 constants at 32 bytes; the call sites in the stage-B loop and the stage-F scan (at most 20 instructions each). At most `4 * 243 + 32 * 94 + 160 < 16,384` bytes; `16,384` are added to the footprint (section 7).

### L.5 Constants of `L` at r = 9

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
k13 = 0x31eaf9b0f34db88bef902406cf601d902053b1dbee01c7c7b60b0bad844dc479
k14 = 0x073c4380a52bbed4423d14aa005f66a6a53cc0caf7d958330141dd63262b1957
k15 = 0x0c967791252e5273f8207ff653f4b41d6f849d41773773a7f93863aa2110b3f8
k16 = 0x1b2dec37767ac9549af361cf5ce332b35ea63f6ba8f061c1f8f51a1dc1723dfd
k17 = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
k18 = 0x3bfb404354d678627329adb6c253414080a1f04573a9df82450da022317078ed
k19 = 0x0f10e3aacadbc85a8f8ec4d425ba62727554115f237cfc2fadf0f7d75b76e21b
k20 = 0x1216c539196a66ba5e567893b7f29d0a5643fe66cdeadcfe15eaffef536b3595
k21 = 0x3953d3ab9e0af2bebe865156bce9ff511b63a22d5d4085d65fc7f991d9e7cb7f
k22 = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
k23 = 0x15b6509c935a381e29da9a47f1dff131846a07b950a213ea73dabe1137b5c982
k24 = 0x2f965b13e33d9fd3920f08281d2c2a2ff0e3b425707342d7cde51d4343ce4cf6
k25 = 0x37e431e7c96c9ece255f7e97478433e7cd9682f7c356b50eec424a5b9a04f15c
k26 = 0x1a292104fbad6449d2e210940fd804424338b330b5909cf9b3c5777ce299c9c1
k27 = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
k28 = 0x3ace5d431382d2b0a1d86416ef9697493d342b2cef69456aa520725d0fde2634
k29 = 0x11a7befdc32e4944eb2df0c3dfc6fa8c26a8bdbbd71c2572b14e1522eecddac6
k30 = 0x2f2e45e077d1a87e514efe7d95b04605cf3840aca882cf287f0e0d3e7a79c39c
k31 = 0x3c116ba13d2be37c42ba75fe7c828b929e316b02b2048b67a6c6e42423373866
k32 = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
k33 = 0x248d68106c567e73814d9ba55b1ae012b41055354901c901448b7540886a5891
k34 = 0x3c0ff04c2ab37b18a927afd957eec1f5468970c7f81a088d9d86dbddb6d1b3a9
k35 = 0x18a9421f5f8ff4baabd31539b811d54e4763f1600051a54e529039a04564d203
k36 = 0x2067f7bcba11f4ac122980673067b172155c3bd88691470166b65f9d24f8203b
k37 = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
k38 = 0x2db5e115d4fabe75996a89ba1ed7ed53b84fa92c2757a37b100939149f81e7dd
k39 = 0x2e4cd12cb63f47281baf6f51751b29eab06efe39284e20a12cd5aef66ba70b10
k40 = 0x166216d0a8a5f9d0bdc251d37614902181dd6680a26f3e563724e5cbe733678f
k41 = 0x1ab57c8f6693c7c2c59baf470c812c474ed61afee149e7a0089ac109a839ac14
k42 = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
k43 = 0x1a060b962e9215e9fd98083061ff6f358b57440844ed9012a4eaad557328abea
k44 = 0x02d90a0d99c91cc38c5ce376b50a34d825689c08ece131b07ec4eb325c7c0875
k45 = 0x10add1f3de21cea2d5ea8db6b69cb58e65c41a805d68ed2347695ebdba9d0c4a
k46 = 0x0692e071e67cab68e01cb32f8b05a3a1bebdb23d9281996b85ea2c7032bd2641
k47 = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
k48 = 0x133acd789c0fd92fb78e911b2ae96a5b3a0131cd13a9e52704f18d0c25e8d3f1
k49 = 0x174aaeb3317d17b6bc00c52c3f5b4214ca40c0f6774975cf67355bc47ccdf769
k50 = 0x3a1c165dc0f20aa23cb43ac2f2e4e9e3bff666256ebed032f1f1793afd3846bb
k51 = 0x2aa97d37e867276f71c5bf7452219d9d3a68baba5f71b4068a23edb9355fd81f
k52 = 0x193745c8d553088262dcb58e17e3468dd24422f6a3987ac69306c8d2935e7ff2
k53 = 0x29f4808bc622e511871ffca8c26b093d745c8332f36a2e104e19a105410b6d49
k54 = 0x36e2bd9f349cf43829a2267b66206cb9807b55604d86bc3cc384ea082dc9a345
k55 = 0x11473dd5fabf22cb5150e84712f8899fa22eef7067178db7658da10d6a940aab
k56 = 0x31b952e9e05023ed07afc3bfa9345cc10672550092b7927cde653118abf7d3cc
k57 = 0x35f659b85ed4e1f3c1c3e1f1fdde5ed7f9eb3b2b83d43f106d2416dba5965f7b
k58 = 0x274da7f0c11398d566672a930cab1383cf5da8c1e54917ad542305182ceab090
k59 = 0x2b9531d0e9c168c2e1699361a886a72331b34ca872ce103611d9ebaf74022c0e
k60 = 0x3e395788294c1e85ce676669b31850aa7c2312613c9a4933c17e849d1f94f310
k61 = 0x381f05557b4901897192da17753499cbaf1ff2fab031452f1e1d801714b63989
k62 = 0x1dc8d51b4337b9d5ba46e7fb05eb99a4926c19a3c626e0cc00fb6deeb7fb9354
k63 = 0x001968c1dfa8e0067d996e4b0b3a3da410e43d86466235503af81d9f509cf9ae
k64 = 0x07898b34b8e658151ba5420019822e0822272c85bfd3d4896db1a01327c76d93
k65 = 0x0093c427c34a420a26026a00fb5ea922d44bbc4410c18c3fdcab41ddb7739c76
k66 = 0x31da01c534ef96adccaf3fdb6f710d0cd93a0562ed8702067e7edc94da2a9e22
k67 = 0x15c71934b78a807c5cf0438726969b7da2e8c87bd554e2befbcf0641c6ae8fad
k68 = 0x2b1b80a231195c8cb042f0ce3ec6d2f9d8b8bf6b91680377b5530a67e7ae03da
k69 = 0x24dea455fa112cf04de0bb3286e2a39c3ae4e21e853ef09c456477380bd8cf3d
k70 = 0x363751af26ff12279226e44e702bd5eef3ff9059ffd83a96aa04c6dd04dabe4d
k71 = 0x0d135d2b7785fbb685be1a1f5ebc7d9e09e50171ce1bdbf161afeddcf99e8b65
k72 = 0x0abf9d4eae9494f14007dda3938c5e6bd679dc1d84447ac4fdb37d8d4e4e782e
k73 = 0x1c954804eb16bb9c7bb96519eab4b7c5de041a5c03f7cddf9721465be51c3748
k74 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k75 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k76 = 0x13f64ba043ab46a73b9fd1c36cb0dc6bb194124c4da39a0f37e8a9365ed77e9e
k77 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k78 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k79 = 0x09f062e2a4a85e58b189e5f635284249d706f884469ca57aa9e64cb108f40b8f
k80 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k81 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k82 = 0x3d3ca3808cfd6f0307c9540a7c811c453eaf58f4d142fd3d6dbce97bf7a107f3
k83 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k84 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k85 = 0x0cc9d56e92159ccb8d31282f01ecdd1127b36ffbf84ac848a51f90ab061dbf99
k86 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k87 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k88 = 0x2f03c74e56cecaf483c955c11bdc4b86d72aaa60cd3375341b387ebe160a374a
k89 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k90 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k91 = 0x15b875cce95e7f3fcda0fb3f9e13705846e82c7caf7aa0d5c47da045ec42dd78
k92 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k93 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Listing of `L` at r = 9 (243 operations; `x` is input and output; `e1 = k0`, `e2 = k1`)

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
ADD u, h0, k57
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k58
MUL t2, h2, k59
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k60
ADD h1, h1, t1
MUL t2, x5, k61
ADD h2, h2, t2
ADD y0, h0, k62
ADD y1, h1, k63
ADD y2, h2, k64
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k65
MUL t2, z2, k66
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k67
MUL t1, z1, k68
MUL t2, z2, k69
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k70
MUL t1, z1, k71
MUL t2, z2, k72
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k73
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k74
MUL t2, z2, k75
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k76
MUL t1, z1, k77
MUL t2, z2, k78
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k79
MUL t1, z1, k80
MUL t2, z2, k81
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k82
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k83
MUL t2, z2, k84
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k85
MUL t1, z1, k86
MUL t2, z2, k87
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k88
MUL t1, z1, k89
MUL t2, z2, k90
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k91
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k92
MUL t2, z2, k93
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `671e3ea7`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
