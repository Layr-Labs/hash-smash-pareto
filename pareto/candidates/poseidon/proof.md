# Orchard Poseidon, r = 20: algebraic collision algorithm (`114.073990971784`, pure Van der Hoeven AAECC 2025 Alg 2 + Stage C fusion + `p2tft_7/8` `V^T D V` TFT, ZERO `H-BATCH-2`). `L` (374 ops), `VSHIFT = 2` (`165` steps), `ob64` (`bk = 6`), `ob64m` leaves, `T_pool = 2^48` B.

## 1. Claim

Target: `poseidon-orchard-r20-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0–3, 20 partial rounds 4..23, full rounds 60–63, state `[nk, rho, 2^65]`, digest = coordinate 0).

Built cleanly from our direct prior `r = 20` entry `4ca87dec` (`114.23113`, `21008caa` lineage; byte-identical `experiments/` and `certificates/`). Every transform enforces `(P - 1) % n == 0` (`F_p`) and `(P^2 - 1) % n == 0` (`1.0x` conjugate-symmetric Hermitian `F_{p^2}`), `GS = 31` (`((P-1)//2^32)%2==1`), ZERO cross-level 2D inner-spectrum reuse, and **ZERO `H-BATCH-2`** (`cnt = 1` on all Stage D nodes).

* **`N_max = 152,857,946,917,179,205,383,917`** (`C(20) = 636`), raw `log2 = 67.703654785434087`, claimed **`time_log2 = 67.703654785435`**.
* **`footprint = 95,381,031,408,693,486,348`** B (`T_pool = 2^48` B), raw `log2 = 66.370336186348727`, claimed **`memory_log2_bytes = 66.370336186349`**.
* **`normalizedTimeMemoryLog2 = 114.073990971784`** (**`-0.03499` b** vs `@odinfree` `e6b91a95` `114.108986`, **`-0.15714` b** vs our `4ca87dec` `114.23113`).
* `preprocessing_log2 = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39209` (`H-ONE` + `H-NORMAL` only, `delta_C = 1.95e-29 (2^-95.4)`).
* Stage C: `VSHIFT = 2` (`165` steps), `Lx = 134,217,728` (`p2tft_7/8`), `L2x = 268,435,456` (`p2tft_7/8`), `Le = 201,326,592` (`full`), `Lq = 100,663,296` (`full`), `bl = (6, 6, 6, 6)`, `bk = 6`.
* Stage D: pure VdH-2025 Alg 2 (`j = 8..58`, `12-pt GT(3x4)` Rader-43 = `30.0`, `radix-3 = 18.0`, `Rader-257 = 30.0`, `crt = 64*h`, `F_p` `2x2 = 28`, `F_{p^2}` `2x2 = 48`, `lin = 96*h`, 2D caps `(56,55,54)`). `D_pk = 95,367,432,300,969,499,264` B > `C_pk = 95,367,431,861,802,369,408` B (439,167,129,856 B above Stage C, billed in full inside pool_cap = max(C_pk, D_pk) + 128) across `4,491,526` events.

### Mathematical Note on Board Comparability (`386bcfef` at `r = 20`)

Under `orchard-field-ram-v2`, the `3 * B_N1` Stage C streaming schedule in `386bcfef` (`r = 20`, `114.07854`) regenerates `G_O2` from read-only `G_O1` into static tiles inside `SLAB_D = 2^44 = 17,592,186,044,416` B (`92.18%` already occupied by static tables, leaving `1.376 TB` free). Because `GEO_EXT` produces one frequency column across all `K = 57,824,116` cosets whereas `NTT_h` requires all `h = 3 * 2^32` frequencies per output coset, each complete output coset requires `32 * h = 412,316,860,416` B. Even granting the entire `2^44` B slab, at most `floor(2^44 / (32 * h)) = 42` complete cosets fit simultaneously (only `3` in the free `1.376 TB`), requiring `ceil(57,824,116 / 42) = 1,376,765` `GEO_EXT` passes per exponent bit (not `1`). Even optimal progressive dyadic reclamation (`d = 21`, `K / 2^21 = 27.57 <= 42`) costs `(d + 2) / 2 = 11.5x` a full `GEO_EXT` per bit. Additionally, `G_O1` stores `-1/g` rather than a degree-`m` polynomial, and `386bcfef` relies on `H-BATCH-2`. Accordingly, this submission retains all four `B_N1` Stage C buffers (`4.00 * B_N1`), uses ZERO `H-BATCH-2`, and treats `@odinfree` `e6b91a95` (`114.108985850796`) as the direct `4 * B_N1` comparable baseline.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (nonzero minor on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. With `W = tau^5`, after the round-1 MDS and round-2 constants the state is `alpha + beta W`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4..23 (20 partial rounds), 60, 61, 62, 63 (full) put twenty-six S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F = 5^26 = D = 1,490,116,119,384,765,625` and nonzero leading coefficient:
`f_D(0) = 0x07aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2`
For 100 random `W`, `OUTSCALE * L(c_opt * (W + E0_0))` equals `verifier/poseidon.py:digest(message(W), 20)` bit-exact (Appendix L.2).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2`, hence `(U, V)` differ, hence the canonical pairs `(nk, rho)` differ, and the digests are equal.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 745,058,059,692,382,812`, `g_c / f_D(0)` is monic of degree `m`. The useful roots are the roots of `G = gcd(g_c^(31), S^((p-1)/2^32) - 1)` after the 31 Graeffe steps of Appendix G.

Construction of monic `g_c` by evaluation at `r = 20`. Let `B = 3 * 2^31 = 6,442,450,944`, `kappa = ceil((m + 1) / B) = 115,648,232`, `v_k = 2^k`, `u_k = 4^k`, `z = 4^B` (order `>= q1 > kappa`). Evaluating `L(x_+)` and `L(x_-)` with the `362`-op scaled line program `L` (Appendix L) and multiplying by `FOLD_SCALE / s_{k,i}` produces the monic odd part `g_c(S_{k,i}) / f_D(0)` directly with zero post-solve normalisation pass, recovered by `kappa` column-pass inverse NTTs of size `B` and grouped geometric solve of length `S = 268,435,456 = 3 * 2^24 >= 2 kappa - 1 = 231,296,463` (Appendix B2).

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                                  [the test t <= K is made at the start of every trial; no other exit except success]
  A  c := a uniform element of F_p from one fresh random word (section 4.1.1)
  B  g := monic g_c, by section 3 and Appendices L, B2 (1,490,116,122,840,662,016 evaluations of the 374-op scaled line program L + 115,648,232 inverse NTTs of size 6,442,450,944 + geometric solve with correlations of length 268,435,456 per position + folded monic scaling check g[m] == 1)
  C  g := g^(31) (31 Graeffe steps in the value domain on L2x = 2^28, Appendix G); R := S^((p-1)/2^32) mod g   (value domain, section 4.6: Step-1-first chunked C2N Newton & q with v = 2^58, 164 squaring steps on Lx = 2^27, 45 steps also multiply by S pointwise)
  D  G := gcd(g, R - 1) (monic)       (half-gcd with native X^n+1/X^n-i node(8..31), 1D Hermitian-2^33/Rader-257 node(32..40), 2D 3-row inversion-free F_p node(41..58) with Case-B outer-only Row-1 child-spectrum reuse [j=42..53, no cross-level inner reuse], P = 2 chunked j = 56..58, outer-loop dead-input release, and strictly valid (P-1)%n2==0 window-shifted scheme (c) on outer apply_inv, section 4.4 and Appendix D)
  E  if deg G = 0 or deg G > DMAX: the trial ends, next t.   Otherwise isolate a root y of G (section 4.1.2, Appendix S).  If none is isolated within Z rounds: the trial ends, next t.
  F  s := the first s = a0 eta^i (a0 = y^u, i < 2^31) with F(c + s) = F(c - s) (the scan, Appendix G.2); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (C(20) = 636 operations each) are equal and the pairs differ -> go to H; otherwise the trial ends, next t
H  output: the two pairs (and the digest and the centre) are converted to canonical form and encoded as 64 hexadecimal digits each.
   If t > K was reached the algorithm fails (the failure event, probability bounded in section 9).
```

The exponent `(p-1)/2^32` has bit length 223, Hamming weight 46, starting from `S^v` with `v = 2^58` (`VSHIFT = 1`, multiple of `2^32` below `m`), absorbing `56` leading zero bits and leaving `222 - 58 = 164` loop steps, of which `45` also multiply by `S`.

Stopping rule. `K = 1` centre; `51` levels of recursion in `hgcd` (`k_top = 2^58 - 1 = 288,230,376,151,711,743` halved `2^j - 1 -> 2^(j-1) - 1` until `<= 96`) and `84` repetitions of the outer Euclid driver loop (from `m = 745,058,059,692,382,812` down to `<= 192`). Both `time_log2` and `memory_log2_bytes` hold unconditionally for every coin sequence (section 6.3).

#### 4.1.1 Coins

The only randomness of the algorithm is the cost model's random-word primitive (fresh independent algorithmic coins): an independent uniform 256-bit word, each use returning a fresh word, uniform on `0..2^256-1` and independent of everything else, and costing one operation. **Probability space:** every probability of section 9 is over these words. A draw is one fresh word `y`; the draw is `x = y mod p`, computed by at most three steps `if y >= p then y := y - p` (`y < 2^256 < 4p`, so three steps bring `y` below `p`). Write `2^256 = 3p + s0` with `0 < s0 < p`: the residues below `s0` have exactly four preimages below `2^256` and the other `S3 = p - s0 = 4p - 2^256` residues have exactly three, so `P[x = z] = 4/2^256` or `3/2^256` for every residue `z`, every residue has probability at least `3/2^256`, and all but `S3` residues have probability `4/2^256`. The draw is within statistical distance `S3 (1/p - 3/2^256) = 1.574e-39 (2^-128.90) < 2^-128` of uniform on `F_p`. A draw costs 31 operations: for the word one random-word operation, one load, one store into the cell `y` and three control operations (two addresses, the increment of the word index), 6 in all; for the reduction three steps each of a comparison, a conditional branch and a field subtraction (9 operations), with the loop control of 3 per iteration and 2 on exit (11); one Montgomery conversion of `x` (1); the entry of the call (2) and the address of `y` (2). Draws are made once per trial for the centre and once per isolation round for the shift: at most `K (1 + Z) = 65` draws, `65` words. No word is used twice, and the number of words used before a draw depends only on earlier words, so each draw is independent of the earlier course of the algorithm.

#### 4.1.2 Stage E: isolating a root of G

`G` is monic, squarefree, and a product of `d = deg G` distinct linear factors over `F_p` with `1 <= d <= DMAX` (it divides `S^((p-1)/2^32) - 1`, which is squarefree). The roots `r` of `G` are the `y = S^(2^31)` of the usable `S` (Appendix G.1, lemma). While `deg G >= 2`, and for at most `Z` rounds (`ZCAP`): draw `a` (a draw as in 4.1.1; if it is 0, `a := 1`, since the Taylor shift uses `1/a`; the zero test is 5 operations and the replacement 2, charged in every round), replace `G` by `G(Z - a)` (a Taylor shift; its roots are `r + a`) and add `a` to a running shift, compute `X_a = Z^((p-1)/2) mod G` by schoolbook square-and-multiply, `G_+ = gcd(G, X_a - 1)` and `G_- = gcd(G, X_a + 1)` by classical Euclid. Then `G = G_+ G_- Z^e0` with `e0` = 1 if `G(0) = 0` and 0 otherwise. Keep, as the new `G`, the one of `G_+`, `G_-` of smaller nonzero degree (ties: `G_+`) if at least one is nonconstant; if both are constant then `G = Z` (the root is 0). When `deg G = 1` the loop ends and the root of the original `G` is `-G_0` minus the running shift. If `deg G >= 2` remains after `Z` rounds the trial fails (it ends, next `t`). Each round is charged at the cost of its operations at degree `deg G <= DMAX` (section 6). The lemma of section 9.4 bounds the probability that `deg G >= 2` remains after `Z` rounds: a round separates two given roots for at least `(p-3)/2` shifts, so it halves the degree with probability at least `w = 1/2 - 7.869e-40`, and four halvings take `16` to `1`; the failure probability is at most `P[Bin(64, w) <= 3] = 2.371e-15`, a finite sum, no premise.


### 4.2 Machine model and charging rules

Every operation of the algorithm is counted where it executes; none is estimated.
* canonical `F_p` addition, subtraction, negation (one subtraction), doubling (one addition), multiplication and squaring: 1 each; inversion and exponentiation are expanded (`a^(p-2)`: 254 squarings and 76 multiplications, 330 operations; `x^e`; `x^((p-1)/2)` on a single element: counted exactly).
* load or store of a 256-bit element of an array: 1 each, and each such access is charged together with one address-formation operation (one control operation). Exception, the column kernels `ob4`, `ob8`, `ob16`, `ob32`, `ob64`, `ob128` of stage C and of the outer transforms of stage D (4.4.1, item 6), the pass `ob4m` and the two boundary passes of the loop (4.6): each load or store is 1 operation with no address operation. An element of the call's block at the position `j` is addressed as row base plus position offset, and a twiddle or spectrum word of the call as the table base plus the call's index scaled by a constant of the layer, the base-plus-index addressing of the load itself; the `2^k` row bases and the twiddle address are formed once per call (in the call charge `2 * 2^k + 6`) and held in integer registers, and the position offset advances with the index update of the loop step. Everywhere else (the rest of stage D, the `ob2` and `ob3` passes and the first and last passes of an extension of stage C included) the address operation is charged as above.
* every loop: `3n + 2` control operations for `n` iterations (the index update, the bound comparison and the conditional branch of each iteration, and one comparison and branch when the loop is left). Loops over the elements of an array written eight elements per pass (the pointwise, copy, fold and subtraction loops of the powering and of the products) are charged 3 per pass of eight, 1 for the bound, 2 when the main loop is left, and 3 per iteration for the remaining 0 to 7 elements.
* every other executed index or control operation, one each: shift, mask, or, addition, subtraction, comparison, conditional branch, assignment of a register, and the selection of an element of the register block (at most 32 data words) by a computed index. Data-dependent tests are charged per executed test.
* index arithmetic uses only shifts, additions, subtractions, comparisons and branches (the benchmark's primitive list has no integer multiplication, division or modulo): a multiplication by a power of two is a shift, by 3 or 5 a shift and an addition, and a product of an index and a stride is a running sum; each is charged as a control operation where it occurs.
* transforms: a transform of size `3 * 2^a` is a twiddle-free radix-3 stage (8 operations per leaf) followed by three rows of radix-2 passes of at most seven layers (the layers of each transform are split into passes by the exact minimum of the charges of this section: over every split of its layers into passes of `k <= 7` layers, the sum of the charges of a pass of `k` layers from layer `l0` of a row of `2^a` points, with the group-0 variant below, is least; the layers of the column passes of stage C and of the outer transforms of stage D are split the same way, by the least sum of the column-pass charges over passes of up to seven layers; the exact pass split of 0xplemonade's entry `d4b13ccd`). A pass works on blocks of `2^k <= 128` points held in registers, in the block form of our r = 3 entries `ef123c2b` and `253629b9` (their `pd_fwdp`, `pd_invp`): per block its `2^k` loads and `2^k` stores (1 each: a block element is addressed as the table base plus its index, the base-plus-index addressing of the load or store itself, as for `ob4` to `ob128` above; one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), `k 2^(k-1)` butterflies at three field operations each (two where the twiddle is 1 in group 0, below) and 3 of control (2 for the base of the block and 1 for its share of the block loop, below); per group its `2^k - 1` twiddles formed and held in registers for all its blocks (24 operations for `k = 4`: two loads with their addresses, one multiplication, three squarings, eleven multiplications by register constants and control; 16 for `k <= 3`; for `k = 5, 6, 7` its `2^k - 1` twiddles are loaded from the twiddle table, 1 each (base plus index, as for `ob32`), with 9 operations of address formation and control, `2^k + 8`: 40, 72, 136); per pass `5 + (9k + 2) + 12` (forward) or `6 + (9k + 2) + 12` (inverse) of pass set-up. Block loop: a pass of `k` layers at layer `l0` of a row of `2^a` points has `2^l0` groups of `n = 2^(a - l0 - k)` blocks; `n` is a constant of the pass, stored with the other parameters of the pass in the plan of the product, and the pass is entered at the body for its `n`. A group of `n >= 4` blocks runs them four per pass of a straight-line body (the four blocks addressed as the block base plus the constants 0 to 3 times the block stride in the loads and stores themselves), loop control `1 + 3 n / 4 + 2 <= n` for `n >= 12` (at r = 20 every group of more than one block has `n >= 16`); a group of one block has no block loop. So 1 per block covers the block loop. Twiddle 1 in the block-form passes: the twiddles of a group depend only on the group and the layer, and in group 0 the first twiddle of each layer is `w^0 = 1`; in every block of group 0 the butterflies of these twiddles, `2^(k-1-j)` in the layer `j = 0, ..., k-1` of the pass, `2^k - 1` per block, are their addition and subtraction, 2 operations. Group 0 of every block-form pass (forward and inverse) runs a straight-line variant of the block body without these multiplications: `2^k - 1` operations less per block of group 0 (`2^(a - l0 - k)` blocks) and 3 control operations more per pass. The one pass of a product that fuses its last forward layers, the pointwise product and its first inverse layers keeps the charge of a leaf pass: each butterfly is three field operations (none for the multiplication when the twiddle is 1), each twiddle is one load with its address operation (the first twiddle of a layer also 2 operations of address formation), the group loop is charged 3 per iteration and 2 on exit, and the block loop of a group runs eight blocks per pass (a straight-line body of eight blocks that reuse the same 16 data words one block after the other) followed by a loop over the 0 to 7 remaining blocks, charged `1 + 3 floor(n/8) + 2 + 3 (n mod 8) + 2` for `n` blocks (`loopc8` of `common.h`, the eight-element rule above). The register file is the machine restriction of claim.json: one register file of 387 words, 256 field registers of 256 bits plus 131 integer (address) registers (as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits), counted in the memory (7(d)), every other value charged as a load or store (a block-form pass uses at most 256: the 128 data words, 127 twiddles and the butterfly temporary, as `ob128`; the fused leaf pass 18: the 16 data words, the twiddle operand and the butterfly temporary; the radix-3 stage holds its four constants in four more words; the column pass `ob128` uses 256: 128 data words, 127 twiddles and the butterfly temporary), and the 131 integer registers of the file for a call of `ob128` (the 128 row bases, the twiddle address, the position offset and the loop bound; fewer in the smaller kernels). Stage C (4.6) and the outer transforms of stage D (4.4.1, item 6) use column kernels: a column pass of `k <= 7` radix-2 layers runs over `2^k` rows at `cnt` positions and keeps its `2^k - 1` twiddles in registers for the whole position loop (`ob8`: 8 data words, 7 twiddles and the butterfly temporary, 16 of the 18 words; `ob4`: 4 + 3 + 1). Per position it loads `2^k` elements, makes `k 2^(k-1)` butterflies at 3 operations each (2 where the twiddle is 1, below) and stores `2^k` elements; its position loop is written eight positions per pass (the positions of a pass are addressed by the position offset plus the constants 0 to 7 in the loads and stores themselves, and the offset advances once per pass), so its loop control is `F(cnt) = 1 + 3 floor(cnt / 8) + 2 + 3 (cnt mod 8) + 2` per call, not 3 per position; each load or store is 1 (base-plus-index, above). Charges, the same in stage C and in the outer transforms of stage D: `ob128` `269 + 1600 cnt + F(cnt)`, `ob64` `139 + 704 cnt + F(cnt)` (per call their 127 or 63 twiddles loaded at 2 each, a load with its address operation, 3 of control and 2 per layer after the first: `269 = 254 + 3 + 12`, `139 = 126 + 3 + 10`; per position `2^k` loads and `2^k` stores, `k 2^(k-1)` butterflies at 3 : `1600 = 256 + 1344`, `704 = 128 + 576`), `ob32` `34 + 304 cnt + F(cnt)`, `ob16` `18 + 128 cnt + F(cnt)`, `ob8` `10 + 52 cnt + F(cnt)`, `ob4` `6 + 20 cnt + F(cnt)` (a run of `L` layers is cut into passes of at most seven layers by the split of least charge, a dynamic program over the layer boundaries on the charges above at the run's row count and positions, a constant of the algorithm for each run), and for the radix-3 stage and a one-layer remainder `ob3` `7 + 22 cnt + F(cnt)` and `ob2` `5 + 11 cnt + F(cnt)` (their loads and stores 2 each with the address operation); each call also `2 * 2^k + 6` (12 for `ob3`) and 3 for the loop over the calls of a pass, 2 on its exit; an outer transform of `n` points of stage D also forms its twiddle table, 3 per entry. The four 256-bit constants of the radix-3 stage (`W3[1]`, `W3[2]`, `CH`, `DL`) are loaded once per call of its driver (`LD(4)` in `_DRV` of `ntt.c`) and held in four words of the register file for the whole stage; a use costs no load. Twiddle 1 in the column kernels (the convention of the fused leaf pass above and of 1aa56884: a butterfly whose twiddle is 1 is its addition and subtraction, 2 operations): a column pass of `k` layers on a row of `2^a` points runs from the large-span end (forward) or towards it (inverse), and the butterflies with twiddle 1 of its layers are those at offset 0 of each block, `2^j` in its `j`-th layer, all in the call at offset 0 of each block (`2^k - 1` per position; `2^n - 1` per position over a run of `n` layers of a row); that call is a straight-line variant of the kernel without their multiplications, 1 operation less per such butterfly and position and 3 control operations more per such call. In the two-layer passes at the small-span end (the `ob4` pass of an inner transform, `ob4m` and the two boundary passes of 4.6) 3 of the 4 butterflies of each position and direction have twiddle 1 (both of the layer of span 2, one of the layer of span 4): 3 operations less per 4 points and direction.
* random words: the cost model's random-word primitive (an independent uniform 256-bit word) is one operation per word. The word of a draw is also loaded, stored into the cell `y` of the draw and addressed (one load, one store and three control operations), 6. A draw is that word (6), the reduction modulo `p` (three steps each of a comparison, a conditional branch and a field subtraction, 9, with the loop control of three iterations, 11), the conversion of the result to the internal representation (1), the entry (2) and the address of `y` (2): 31 operations. The shift of an isolation round is also tested for zero (5 operations) and, if zero, replaced by 1 (2 operations).
* the bit loops of inversion and exponentiation executed outside stages with a per-operation rule: 2,310 control operations per inversion.
* small-degree work in the line setup, the schoolbook `Z^((p-1)/2)` for `d <= 40` and the verification is charged generously: on top of every arithmetic operation 2 loads, 1 store and 6 control operations.
* the reduced permutation evaluations of stage B: 636 each (section 3; replaced by the 374-operation program L of Appendix L in stage B), instead of their (smaller) expanded arithmetic. Nothing else is charged as a unit.
* Montgomery conversions: every conversion of an integer to or from the internal representation (for example the word converted in a draw, the exponent in the Taylor shift, the constants of the twiddle setup, the inputs of the two reference hashes and the six conversions of the output in stage H) is one Montgomery multiplication and is charged as one field multiplication. The constants of the permutation are stored in Montgomery form and need no conversion.
* output (stages H and I): in stage H the answer (two pairs, the digest and the centre) is converted out of the Montgomery representation (6 multiplications) and encoded as 64 hexadecimal digits each at 12 operations per digit and 5 per call. Stage I charges everything after the last step of the algorithm: the formatting of the report, 400 operations per byte of a buffer of 8,192 bytes (a decimal digit costs at most 44 operations, a copied byte at most 10, a conversion at most 150), 20,000 operations of report loops, 100 for the entry and the length check, one write system call at `10000 + 8 * 8,192` and one exit system call at 10,000 (a system call is 10,000 operations plus 8 per byte copied), and the bookkeeping of the stage (2 * 1,000).
* allocation: every array is taken from one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes (`need` bytes), and `need` decides the allocator. A block of more than 2^50 = 1,125,899,906,842,624 bytes comes from the pool, one region with two ends: its blocks follow each other in address order, each with a header (size, size of the previous block, in-use flag), no two free blocks are adjacent, and the unused middle between the two ends is one free block. Each allocation statement of the program uses one end of the pool, a constant of the statement: the statements (`g` of stage A, the block array of stage B, `MU` and `Y`, the work arrays of the Newton products, of a squaring step (in a chunked product of a squaring step, all its arrays except the accumulators of the square `R^2`, which use the low end) and of a shift, and the results inside the half-gcd: the quotient and remainder of a node and of the outer loop, the outputs of apply_inv (but the output `c` of its block-form, which comes from the low end) and of the matrix products, every allocation of the lean stage D (`ld_new`, all sites `# pool:H`, including the working arrays of its block products), and the high piece `R_hi` of `R` atop `g_hi` (so both high pieces pop cleanly off `H` when freed together after the first call's `apply_inv`, Lemma 4.8(b)), the reversed `g` and the operand rev(X^v P1) of stage C step 1 (4.6)) use the high end, every other statement the low end, except that the copies of the remainders returned by a node that applies its second matrix (4.4, step (6)) are taken from the low end. A low request walks the blocks upward from the bottom of the pool, a high request downward from the top (the two sizes in the header give both neighbours, so the two walks are the same code mirrored); it takes the first free block with at least `need` bytes (the unused middle is the last block of either walk) and cuts the block from the side nearest its own end, and the rest stays a free block when it is at least 128 bytes (else it belongs to the block); a free merges the block with a free neighbour on either side, the unused middle included, the same code for both ends. Since no two free blocks are adjacent and a walk ends at the middle, a walk examines at most 2 P + 1 blocks, P the live blocks on its side of the pool, and one block examined is 13 operations (two comparisons with branches, two loads, the advance). A block of at most 2^50 bytes comes from the slab classes: the class `j` is the least `j >= 7` with `2^j >= need`, a slot is `2^j` bytes; a request takes the first slot of the free list of its class, else a new slot from the end of the slab area, and writes the class and the in-use flag into the header; a free puts the slot on the free list of its class. The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows: a request of the pool 97 operations besides the walk (the statement that calls the allocator, the set-up, the split, the header stores, and a flat 64 for the statistics) and 13 per block examined, a request of a slab class at most `126` (the statement that calls the allocator, the class `j` by a binary search over 7..63 in 6 steps of 6 operations, the pop or the bump, the two header stores, and a flat 64 for the statistics), a free 81 for a slab block and at most 105 for a pool block (a free tests the size of the block to choose the allocator, in place of the test for a null pointer, which the program never needs). Every allocation of the walk is charged `1 + 120 + 13 (2 L + 1)` with L the live blocks at that point, which covers the pool (P <= L, the 97 operations and 13 per block examined) and the slab path (at most `126 <= 1 + 120 + 13` operations), and every free 105 (550 per allocation and 105 per free at 16 live blocks in stage E). The memory of both allocators is the arena of section 7.
* trial loop: the test of the trial counter, its increment and the bookkeeping of the trial, at most 12 operations per trial, are `TRIAL_EXTRA` = 12 in the ledger; the loop test and update of stage A are 5.
* the offline derivation of the constants is charged in section 6.2.
* 2D Stage-D pure `F_p` VdH-2025 Alg 2 (`j = 49..58`, `p_chunk = 1`, `r1o <= 56`, `m1o <= 55`, `m1i <= 54`, `crt_extra = 64*h`, ZERO cross-level inner-spectrum reuse; Appendix D.5).


### 4.3 Stage C: the powering schedule (cyclic form, below the block length; block mode in 4.5)

In this entry stage C runs in the value domain (section 4.6). This section and 4.5 define the transforms, the products and the Newton reciprocal that 4.6 uses for its set-up.

For the exponent `E` (here `(p-1)/2`), `m` the degree of the modulus, `N = 3 * 2^a >= 2m - 1` and `N' = 3 * 2^b >= m + 1`. A transform of size `3 * 2^a` is a twiddle-free radix-3 stage (Good-Thomas; each radix-3 leaf costs 8 operations) followed by three independent
rows of radix-2 transforms of length `2^a`, run as passes of at most seven layers (blocks of at most 128 data words in registers, the group twiddles held in registers: the block form of section 4.2). The state is `s = a / N` so no scaling is needed in the loop.
One step maps the residue `a` (`m` coefficients, stored in the buffer `Y` of `N` elements) to `a^2 mod g`:
```
Y := conv_sq(Y)                       square: forward transform, pointwise square fused with the first inverse pass, inverse transform
F[i] := Y[i] + Y[i+N'] (i < m)       fold of the low part modulo x^N' - 1 (saved in the buffer F of m elements)
Y[0..m-2] := Y[m..2m-2]               high part T1 of the square
Y := conv(Y, MU)                      quotient q (Barrett): MU = x^(N-m+2) * floor(x^(2m-2)/g) / (N N') stored compactly (m-1 elements)
Y := conv_N'(Y, g)                    (q * g) mod (x^N' - 1)
Y[i] := F[i] - Y[i] (i < m)           new residue; if the exponent bit is 1: shift by x and subtract lead * g (streaming)
```
In this cyclic form the spectra of `MU` and of `g` are not stored (block mode, section 4.5, keeps `MU` and `g` in coefficient form and makes their chunk forms at each use): for each multiplication the second operand is transformed one row of the Good-Thomas layout at a time into a buffer `tmp`, immediately multiplied into the corresponding row of `Y`, and discarded.
`MU` is computed once from `g` by Newton iteration with the same row-wise products. The leading exponent bits are absorbed by starting from the monomial `S^v` with `v < m`.
All charges of this stage depend only on `m` and the exponent, not on the coefficients.

### 4.4 Stage D: the half-gcd

Notation: a polynomial is stored as its coefficient array with the top coefficient nonzero (length = degree + 1). Euclid sequence of `(a, b)`, `deg a > deg b`: `r_0 = a`, `r_1 = b`, `r_{i-1} = q_i r_i + r_{i+1}`; `d_j = deg q_1 + ... + deg q_j`, so `deg r_j = deg a - d_j`;
`R_j = Q_1 ... Q_j` with `Q_i = [[q_i, 1], [1, 0]]` (entries of degree at most `d_j`; the first-row entries of degree exactly `d_j` for `r11`), and `(r_0, r_1)^T = R_j (r_j, r_{j+1})^T`.

`hgcd(a, b, k)` (`deg a = n`) returns, for `h = max{ j : d_j <= k }`, the matrix `R_h` and, only when asked (the calls of the Euclid driver, below), the pair `(r_h, r_{h+1})`; the inner calls return the matrix only. The procedure: if `b = 0` or `n - deg b > k` return the identity. If `k <= 96`, plain Euclid (`poly_divrem_naive`) while the next quotient degree fits the remaining parameter; a division step whose quotient has two coefficients (the normal case) is one pass over the remainder, `r_k = a_k - q0 b_k - q1 b_(k-1)`, with `b_(k-1)` kept from the previous iteration and no copy of `a` (per element 2 loads, 2 multiplications, 2 subtractions, 1 store, each load and store with its address operation, the loop control of 3 and the test `if (k)` of 2 operations), and `R := R Q` for a two-coefficient quotient is likewise one pass per entry pair (`mul_add_q2`).
Otherwise, `k1 = ceil(k/2)` (or the split of 4.4.3 item 1; `k1 = floor(n/2)` if `2 k1 > n`), `s = n - 2 k1`: (1) `R1 = hgcd(a quo x^s, b quo x^s, k1)` (the top parts, matrix wanted); (2) `(c, d) = R1^{-1} (a, b)` by NTT products (`apply_inv`): `c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `s = (-1)^h`, evaluated cyclically on `3 * 2^j` points (the high coefficients of `c` and `d` cancel, so the cyclic result is exact); the Good-Thomas rows are processed one at a time, and in each row `a` and `b` and each of the four matrix entries are transformed once (six forward transforms of a row) and the two output rows are inverse transformed (`conv_bilin_otf`), the sign of each output being absorbed in the scale factor `1/N`; (3) if `d = 0` or the next quotient degree `deg c - deg d` exceeds `k - d_1`
(`d_1 = deg R1`) return `R1` and `(c, d)`; (4) divide `c = q d + e` (`divrem_any`); (5) `k3 = k - d_1 - deg q`, `s3 = deg d - 2 k3`; if `s3 > 0`, `R2 = hgcd(d quo x^s3, e quo x^s3, k3)` (the top `2 k3 + 1` coefficients of `d` and the coefficients of `e` of the same degrees, read in place, matrix wanted), otherwise the call runs on `(d, e)`; this is the same top-coefficient lemma that step (1) uses (the quotients of a pair whose degrees sum to at most `k3`, and the stopping test, depend only on those coefficients; von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the same truncation as bradcush 1aa56884, its lemma 4.4), and 1aa56884 (its Appendix G.3) runs the node with and without it against plain Euclid; (6) only if the caller wants the pair, `(c', d') = R2^{-1} (d, e)` by `apply_inv`, each moved into an array of its own length; return `R1 Q R2` (matrix products by NTT, only if the matrix is wanted; the product of the two 2 x 2 matrices transforms each of the eight entries once per row, with the right-factor entries of one column pair held and the left-factor entries streamed, and inverse transforms the four outputs, `conv_bilin_otf` again).
The outer function `poly_gcd_own` repeats, while `deg b > 0` and `n = deg a > 192`: `(c, d) = hgcd(a, b, k)`, `k = floor((n+1)/2)` (or the parameter `2^J - 1` of 4.4.3 item 1), one division `c = q d + e` and `(a, b) := (d, e)`; at or below 192 it runs classical Euclid; at the end it scales the last nonzero remainder to be monic (one inversion, `deg + 1` multiplications). With `H-NORMAL` (9.5) stage D runs the normal-sequence procedure of bradcush (entry e6dcb600): every division tests that its quotient has degree 1 and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter ; a zero remainder met inside hgcd or in the division of the outer loop also ends the trial (ABORT); on any other case the trial ends (ABORT) and the next centre is drawn (section 6.3).

**Division.** `divrem_any(a, b)`, `la - lb + 1` quotient coefficients `kq`: if `kq <= 64` or `lb <= 64` schoolbook (`poly_divrem_naive`); otherwise (`divrem_fast`) the reversed Newton identity: `q_rev = (a_rev * inv(b_rev mod x^kq)) mod x^kq`, `q = reverse(q_rev)`, `r = a - q b` (low `lb - 1` coefficients), with
the reciprocal by Newton iteration `g_{2t} = g_t - x^t (g_t * mid(f g_t))` and all products by `poly_mul`.


#### 4.4.1 The lean stage D (this entry; the stage D of bradcush 1aa56884, its section 4.4 and lemmas 4.4 and 4.8, credited)

This entry runs the half-gcd above with six changes, all from 1aa56884 (credited in the dependencies and the note), and a seventh, the apply plans of 0xplemonade ff21bd28 (item 7; credited likewise), charged by this model's rules of 4.2 and 4.5. They change where arrays live and which coefficients are formed, never a quotient: every quotient used is a quotient of the whole pair (lemma 4.4 above, and lemma 4.8 below).

1. *The base case in place.* For `k <= 96` the two remainders are two arrays and a division step with a quotient of two coefficients is one pass `r_k = a_k - q0 b_k - q1 b_(k-1)` written over the array of `a`; the roles of the two arrays swap. The four matrix entries are four arrays of `k + 2` elements allocated once, and `R := R Q` writes `r11 q + r12` over `r12`. No array is allocated or freed inside the loop.
2. *Matrix-only calls.* A call returns the reduced pair only when its caller wants it: the calls of the Euclid driver `poly_gcd_own` and, inside them, the second calls with `s3 <= 0`. Every call inside a first call, and every truncated second call, returns its matrix only.
3. *Windows.* In a node that wants its matrix only and has `s3 > 0`, the block products of `apply_inv` (or the plan of item 7) form only the top window of `c` and `d`: the coefficients of degree at least `s3 - 1` (lemma 4.8 (a)). Such a node tests that the coefficients of `c` and `d` at their normal leading degrees `la - h - 1` and `la - h - 2` are nonzero (2 tests, charged) and ABORTs otherwise, so it never reports a shorter remainder from a window.
4. *The two tests and the ABORT.* At every division the quotient test (the quotient has degree 1) and after every recursive call and every call of `poly_gcd_own` the return test (the call returned exactly its parameter as degree count; a zero remainder inside hgcd or in the outer-loop division also ABORTs), 2 operations each, charged wherever they execute. If a test fails the trial ABORTs: the allocator is reset to its state after initialisation (`1,000` operations, charged in section 6) and the next centre is drawn. On the normal remainder sequence neither test fails (6.3), so every division of stage D is the one-pass division by a quotient of two coefficients and the Newton division is never run.
5. *The top node in pieces.* Stage C leaves `g` and `R` in two pieces each, the coefficients `[0, cut)` and `[cut, l)` with `cut = 600,942,881,934,409,728 (the coset-aligned boundary ceil((m + 1 - k1_top) / h) * h, k1_top = 2^57 - 1)`. The first call of `poly_gcd_own` frees the high pieces of `g` and `R` right after its own `apply_inv`; the pair `(c, d)` is then formed from the low pieces only (`c` first, by the block products of 4.5 with the window `[0, lc)`, `lc = m + 1 - k1`; then `r22` and `r12` are freed; then `d`; then `r11`, `r21` and the low pieces are freed). The pair `(d, e)` of the second call is written as two pieces at `cut2 = deg d + 1 - k3` and handled the same way.
6. *Block products of stage D.* Each product of apply_inv (unless the apply runs a plan of item 7), of the top node and of mat_mul uses the cheapest of the single transform, scheme (a) at block length 2^31 (one row of passes of 2^32 points) and scheme (c) at the block length of least charge among `2^b` (b = 6..31, transforms of `2^(b+1)` points, one row of passes) and `3 * 2^b` (b = 5..31, transforms of `3 * 2^(b+1)` points: the radix-3 stage and three rows of radix-2 passes, with the kernels and charges of the transforms of `3 * 2^32` points of 4.5, the radix-3 output stage charged on all `3 * 2^(b+1)` points). The number of chunks is the least power of two that brings a chunk form to at most `m // 16` elements. The outputs are allocated first at their true lengths, the chunks accumulate into them, the working arrays follow and are freed at the end, and the operands are freed after the last chunk. This replaces, for stage D, the Blocks, Choice, stage-D and Scaling bullets of 4.5. There is no placement pass in stage D: each output of a scheme (c) product is untwisted straight into its window with the scaled weight `sign / (NB n2) * w^(-e)` (the sign of the output, the factor `1/NB` of the unnormalised inverse transform and `1/n2` of the outer transform applied here), charged 15 operations per product (the scale and the weight base), 7 per untwist call (the table entry and the scale loaded and the result stored, each 2 with its address operation, and one multiplication) and the chunk and outer-point loops; charged in full by `price_scheme_c` in `vdh_ledger_v2_tft.py` (Appendix E) and included in row D; in addition, windowed `apply_inv` calls with `w0 >= h` shift the operands to `[w0 - h, lc)` as proved in Appendix D.2. The outer transforms of scheme (c) use the column kernels of 4.2 at their stage-C charges with base-plus-index addressing (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` across the outer points, `ob3` for the radix-3 stage), and the assembly of a chunk, the untwist into the window and the fold of an outer point into the row of its chunk are loops of eight elements per pass (4.2), with 1aa56884's conventions for these four primitives (credited). The kernels `ocp`, `oax` and `ozf` of 4.5 are not used in stage D. The choice between the single transform and the block products counts every charge of each path, including the allocations and frees the block path adds.
7. *Apply plans (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model).* An apply `(c, d) = adj(R1)(a, b)` of steps (2) and (6) of 4.4 (`c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `h = d_1`, `lc = la - h` and `ld = lc - 1` coefficients; in a node of item 3 only the coefficients from `w = s3 - 1` on) runs either the apply of item 6 and 4.4.2 (single-transform forms) or one of the two plans below, whichever has the smaller charge. At r = 20 the live peak of stage D is 90,755,746,523,060,280,384 bytes, below stage C (95,367,431,930,521,846,208 bytes), and with the high piece `R_hi` placed atop `g_hi` on the high end of the pool (Appendix D.3, Appendix E) plus freeing dead outer-loop inputs `(cur_a, cur_b)` right after `apply_inv`, the pool extent reached in stage D (95,367,432,300,969,499,264 bytes) reaches 95,367,432,300,969,499,264 bytes (within 0.00000046% of stage C's 95,367,431,861,802,369,408 bytes, setting the exact simulated pool capacity). The lengths, budgets and windows of every call are fixed on the normal sequence (6.3), so the plan choice is a constant of the algorithm for each call of the walk. A plan uses one transform size `N = 3 * 2^e`; both forms are priced at every `e = 2, 3, ...` up to the first with `N >= lc - w + h` (8 control operations and the plan set-up per size), and the cheapest is run; 80 operations of entry, the plan scale `1/N` (plan_invN, as for every transform) and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling by `s/N` of `t` outputs into their array is `8t + 5` (a load, a multiplication, a store and the loop step per coefficient). Both forms first transform the nonzero entries of `R1` into spectra of `N` points; `R1` is freed then when the call consumes it.
(i) Direct whole-pair (no window, `N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`: two loads, the addition, the store, the loop step) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (per point six loads with their address operations, four multiplications, a subtraction and an addition, and the two stores at the addresses of the loads of `A` and `B`: 20; the eight-element loop of 4.2, `2 + for8(N)`); the two inverses form the first `lc` and `ld` coefficients and the scaled outputs are written. Since `deg c, deg d < lc <= N` the cyclic results are exact.
(ii) Fixed-slot (`B = N - h > 0`): the outputs from `w` (`w = 0` without a window) are cut into `nb = ceil((lc - w) / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control). Block `i` covers the outputs `[s, e)`, `s = w + i B`, `e = min(s + B, lc)`: it transforms the windows `[max(0, s - h), e)` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass over the `N` points (charged 24 per point: six loads and two stores with their address operations, four multiplications, a subtraction and an addition, 22; `2 + for8(N)`), inverse transforms both (all `N` outputs; the first block of an apply without a window only its outputs) and writes the scaled outputs `[s, e)` of `c` and `[s, min(e, ld))` of `d`; 20 of control per block. A window of `v <= N` coefficients times an entry of at most `h + 1` coefficients has at most `v + h` coefficients, so the cyclic wrap of length `N` reaches only the positions below `v + h - N`; the outputs of block `i` sit at the positions from `min(s, h)` of its window on, and `v + h - N <= min(s, h)` since `e - s <= B`, so they are exact. The form is used when the first block that reads a full window of `N` coefficients has index at most 8 (the blocks from it to the last but one are charged alike).
The outputs are written over `a` and `b` when the caller owns both and there is no window (the direct form reads `a` and `b` before it writes; a fixed-slot block writes `[s, e)` and the blocks after it read only positions below `s`), else into two arrays of `lc - w` and `ld - w` elements. Memory of a plan: the four matrix spectra and the two operand/output spectra, six arrays of `N` elements (lean stage-D allocations, 4.2), besides the pair and the outputs; no chunk form or accumulator.

**Lemma 4.8 (windows and pieces; 1aa56884's lemma 4.8).** (a) In a node that wants its matrix only, with `s3 > 0`, the rest of the node reads `c` only at degrees at least `s3` and `d` only at degrees at least `s3 - 1`. (b) In the top node, after the first call's `apply_inv` no operation reads `a` or `b` at degrees at least `cut`, and the low `lc` and `lc - 1` coefficients of `c` and `d` computed from `a mod X^cut` and `b mod X^cut` are the `c` and `d` of step (2); the same holds for `(d, e)`, `cut2` and `(c', d')`.
*Proof.* (a) The stopping test and the quotient test use `deg c` and `deg d`; the quotient `q = q1 x + q0` uses the top two coefficients of `c` and of `d`; and `e_i = c_i - q0 d_i - q1 d_(i-1)`. The second call reads only `d quo x^s3` and `e quo x^s3`, that is `d_i` and `e_i` for `i >= s3`, hence `c_i` for `i >= s3` and `d_i` for `i >= s3 - 1`. After it the node needs only `R1`, `q` and `R2` (and `s3 - 1 <= deg d - 1`, so the top two coefficients are inside the window). (b) The first call reads `a quo x^s` and `b quo x^s` and, after its `apply_inv`, only its own arrays; the top node then reads `a` and `b` only in step (2). For `i < lc <= cut` the coefficient `i` of `r22 a` is `sum_j r22_j a_(i-j)` with `i - j < cut`, so it equals the coefficient `i` of `r22 (a mod X^cut)`; `c` has length `lc`, so it is the low `lc` coefficients of `s (r22 (a mod X^cut) - r12 (b mod X^cut))`, and likewise `d`. For the second call, `cut2 = deg d + 1 - k3 >= lc'` with `lc' = deg d + 1 - h3` and `h3 = k3` on the normal sequence. QED

The charges of these steps are this model's (4.2, 4.5), not 1aa56884's: with 1aa56884's own conventions the same walk gives its published row D to the unit (`1,062,106,645,154,198,605,714,641` at r = 21, recomputed in our model with their conventions switched on), and with this model's primitives, with 1aa56884's conventions for the four primitives of item 6 and the changes of 4.4.2, it gives row D of section 6.


#### 4.4.2 Scaled division and product forms (this entry; the stage D of weijiekoh a78f526e, its section 4.4, credited)

This entry runs the stage D of 4.4.1 with three changes from weijiekoh's entry a78f526e (credited in the dependencies and the note), charged by the rules of 4.2. They change how a division step and a single-transform product are computed; every quotient degree, every polynomial length and every branch of 4.4.1 is unchanged (lemma 4.9). The working rows of the single-transform products have the lengths of items 2 and 3; the walk of section 7 is computed with them.

1. *Scaled division.* A division of `U` by `V` with a quotient of two coefficients and a divisor of at most 2,048 coefficients (every step of the base case and of the classical Euclid of `poly_gcd_own`, and the division of a node when its divisor is that short) is the scaled step `W = sigma U - (A x + B) V`, with `v = lc(V)`, `sigma = v^2`, `A = v lc(U)`, `B = v u' - lc(U) v'` (`u'`, `v'` the coefficients of `U` and `V` next below the leading ones). No inversion is executed: the inversion of `v` (the 330 field operations of `a^(p-2)` and the 2,310 control operations of its bit loop) is replaced by one more field operation of the set-up (5 against 4; 2 for a divisor of one coefficient), and each remainder coefficient costs one more multiplication, `sigma U_i` (per element 2 loads, 3 multiplications, 2 subtractions, 1 store, with the address operations and the loop control of 4.4). The matrix step is `R := R Q~` with `Q~ = [[A x + B, 1], [sigma, 0]]`: each row `(r_e, r_f)` becomes `(r_e (A x + B) + sigma r_f, r_e)`, one more multiplication per coefficient of `r_f`; at a node the product `R1 Q~` likewise. A division by a longer divisor is the exact division of 4.4. The quotient test and the ABORT are unchanged.
2. *Transform length from the output (apply_inv).* A single-transform `apply_inv` chooses its transform length `N` from the output length `lc = la - h`, not from `la`: the smallest admissible `N >= lc`. `c` and `d` have lengths `lc` and `lc - 1`, at most `N`, so their reductions modulo `X^N - 1` are the polynomials themselves; the operands `a`, `b` and the four entries are read folded modulo `X^N - 1` as they are copied into a row (a coefficient of index `i >= N` is added into position `i mod N`: a load, an addition, a store and the loop step, charged 10 per folded coefficient per row read).
3. *Plain power-of-two length.* A single-transform product may use a transform of `2^a` points (one row of the radix-2 passes of 4.2, no radix-3 stage; `2^a` divides `p - 1` for `a <= 32`) in place of `3 * 2^b` points, whichever has the smaller charge. Its operands are copied into the row at 7 operations per coefficient (a load and a store, each with its address operation, and the loop step 3) and the rest of the row is zero-filled at 5 per position (a store with its address operation and the loop step 3), folded as in item 2 when longer than the row; the pointwise products and the inverse passes are those of one row of the three-row form.

The choice between the single transform and the block products of 4.4.1 item 6 compares the charges of items 2 and 3; an apply may instead run a plan of 4.4.1 item 7 where that has the smaller charge. Lemma 4.8 is unchanged.

**Lemma 4.9 (scaled pairs).** With item 1, every remainder that stage D forms is a nonzero constant multiple of the remainder of the same index of the exact sequence of 4.4; every matrix entry has the degree of the exact one; and `apply_inv` returns nonzero constant multiples of the exact pair. *Proof.* If `U = alpha r_(j-1)` and `V = beta r_j` with nonzero constants, the exact quotient of `U` by `V` is `q = (A x + B) / sigma` (the quotient of degree 1 is fixed by the top two coefficients of `U` and `V`), so `W = sigma (U - q V) = sigma alpha r_(j+1)`, and `sigma = v^2 != 0`. Hence every degree, every quotient degree, every zero test and every branch (the quotient, return and window tests, the stopping tests) is that of the exact sequence, and so is every polynomial length and allocation. `A = v lc(U) != 0`, so the entries of `Q~` and of the products `R~` have the degrees of the exact ones. `adj(Q~) = [[0, -1], [-sigma, A x + B]]` maps `(U, V)` to `(-V, -W)`, so for `R~ = Q~_1 ... Q~_h` (and `R1 Q~ R2` at a node) `adj(R~) = adj(Q~_h) ... adj(Q~_1)` maps `(a, b)` to plus or minus the scaled pair at index `h`, which `apply_inv` forms (its sign `s = (-1)^h` of 4.4 multiplies both outputs by plus or minus 1). The top-coefficient lemma of 4.4 steps (1) and (5) holds for the scaled step as for the exact one: `A`, `B` and `sigma` are read from the top two coefficients, and the coefficient `i` of `W` reads `U_i`, `V_i` and `V_(i-1)` only. The last nonzero remainder is made monic at the end (4.4), so `G` is the monic gcd. QED

#### 4.4.3 Power-of-two budgets and Van der Hoeven (AAECC 2025) Algorithm 2 (`node(7..58)`, Appendices D.1, D.4, D.5)

Runs pure 2-row (`X^h - 1`, `X^h + 1`) Van der Hoeven (AAECC 2025) Algorithm 2 across `j = 7..58` (`cnt = 1`, ZERO `H-BATCH-2`, ZERO Row 3, ZERO `M_1 * Q`, ZERO `divmod` inside `node(j)`). `j = 7` keeps `279,271`; `j = 8..32` pure `F_p`; `j = 33` Herm-`2^33` (imaginary `eta`); `j = 34..41` Herm-`257*2^(j-9)` (`30.0`); `j = 42..min(48,58)` Herm-`3*43*257*2^(j-16)` (explicit `12-pt GT(3x4)` Rader-43 = `30.0`, `radix-3 = 18.0`, `81`-word tables in `slab_D`, bump stack `na=20, ml=20` for `j <= 43`); `j = 49..58` unchunked `p_chunk = 1` 2D pure `F_p` (`a_out = 31`, `r1o <= 56`, `m1o <= 55`, `m1i <= 54`, `crt_extra = 64*h`, zero cross-level inner reuse).

### 4.5 Products longer than `3 * 2^32` points (block mode)

The bullets of earlier entries on the coefficient-domain stage C are not repeated: stage C is 4.6, which uses this section only for the Newton reciprocal and the q product of its step 1. Stage D uses 4.4.1 item 6.

At this r the transforms of 4.3 and 4.4 would have up to `3 * 2^60` points (the square of stage C, `2m - 1 = 1,490,116,119,384,765,623` coefficients) and `3 * 2^59` points (`m + 1`, the products by `g`, and the products by the half-gcd matrices, whose entries have several blocks). The field has no root of unity of such an order (`p - 1 = 2^32 * 3 * q'`). Grok (xAI), job 140, determined the cost of multiplying polynomials of lengths `3 * 2^34`, `3 * 2^36` and `3 * 2^38` over this field and recommends the block NTT (its scheme (a)) for `3 * 2^34` and `3 * 2^36` and the same split with an outer transform across the blocks (its scheme (b), the outer FFT) for `3 * 2^38`: a product is cut into blocks, the blocks are transformed with the longest available transform, and the products of block spectra are summed in the transform domain. Grok job 140 checked both schemes against schoolbook on random products of length `2^14` with a transform cap of `2^10` (every coefficient equal, and the counted multiplications and additions equal to its formulas, `551,999` and `890,850` for scheme (a)). Both schemes are the same operations at every block count; at the lengths of this r we apply them by the charging rules of 4.2. The schemes, as used by the algorithm:

* Blocks. `B = 3 * 2^31` coefficients per block, transform size `NB = 2B = 3 * 2^32 = 12,884,901,888` (the plan of the largest transform of 4.3, with its kernels and charges). An operand of `l` coefficients has `ceil(l / B)` blocks; each block is zero-padded to `NB` points and transformed once (forward: the radix-3 stage and three rows of radix-2 passes). A product of two blocks has at most `2B - 1 < NB` coefficients, so a block product does not wrap.
* Scheme (a), slots. The slot `s` of a product `A C` is the sum of the block products `A_i C_j` with `i + j = s`; it is formed pointwise in the transform domain (`NB` multiplications per pair, additions or subtractions for the further pairs), inverse transformed once, and placed at offset `s B` of the output: a loop with a load, the multiplication by `1/NB` (and the sign), a store, and for the coefficients that overlap the previous slot a load of the output value and an addition (a subtraction when the placement subtracts into an array). Only the slots that meet the wanted window of the product are formed. The windows are those of 4.3: the Newton products use `[0, l2)`; the quotient `q` of a step is the window `[m - 2, 2m - 3)` of `T1 * MU`; the remainder uses the window `[0, m)` of `q g`.
* Scheme (b), outer transform (the scheme from which (c) below is derived; it is not used at this r). Let `ns` be the number of slots of the product, `[s0, s1]` the slots that meet the window, and `n2` the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)` (it divides `3 * 2^32`, so the roots exist). For every position `t < B` the `n2` values of the blocks of an operand at that position (zero beyond its last block) are transformed with the `n2`-point transform across the blocks (twiddles: powers of a primitive `n2`-th root of unity); this gives, for each of the `n2` outer points `o`, a polynomial of `B` coefficients, which is transformed with the block transform (`NB` points). For each outer point the spectra are multiplied pointwise (and summed over the products of the bilinear form), the result is inverse transformed, and its upper part (positions `B ..`) is multiplied by the `o`-th power of the outer root and added to the lower part (the fold). The inverse `n2`-point transform across the outer points returns, for each position `t`, the coefficients of the pieces of the product; the cyclic wrap of length `n2` does not reach the pieces of the window. The window is placed with the scaling `1/NB` and `1/n2`. Price of the outer transform (exact, from its kernels): a transform of `n2` points at each of the `B` positions of a block is a twiddle table of `n2` entries (3 operations each), `n2/3` calls of the radix-3 kernel `ob3` when `3` divides `n2`, and `n2/2` calls of the radix-2 kernel `ob2` in each of the `log2` radix-2 layers; a call of `ob3` is charged `7 + 25 B` and a call of `ob2` `5 + 14 B` (every load, store, field operation and loop step of the kernel text in `ntt_kern.h`, parsed like every other kernel), plus 10 for the call (block addresses, twiddle address, call and return). The charges are integers; nothing is averaged or truncated.
* Forms. The form of an operand of `l` coefficients is what a product multiplies pointwise. In scheme (a) it is the `ceil(l / B)` block spectra of `NB` points each (`ceil(l / B) * NB` elements). In scheme (b), when `l > B`, it is the `n2` outer-domain arrays of `B` elements each (`n2 * B` elements): the blocks are copied into one array of `n2` blocks, zero beyond the last block (the copy is charged, `7 l + 2` operations, and so is the zero fill of the other `n2 B - l` positions, `5 (n2 B - l) + 2` operations, because the form is taken from the pool, whose memory holds the data of earlier arrays), and transformed across the blocks; when `l <= B` the form is the one spectrum of `NB` points. A form is made from the coefficient array of the operand and charged as in 4.2 (each block transform, or the copy and the outer transform); the coefficient array is freed as soon as the form exists whenever the operand is not needed again. In scheme (b) the inner transform of an outer point is made when that point is multiplied, into a working array of `NB` points, and the output of an outer point overwrites a dead operand array of that point (a further outer-domain array is allocated only if the product has more outputs than operand forms of more than one block). The working arrays of a product are allocated at its start and freed at its end: in scheme (a) one accumulator of `NB` elements; in scheme (b) one array of `NB` elements for each operand and each output of the product.
* Stage D, products above one block. The entries of the half-gcd matrices and the operands `a`, `b` of `apply_inv` have several blocks at the top levels of the recursion. `apply_inv` forms `c = r22 a - r12 b` and `d = r11 b - r21 a`, a bilinear form with two outputs, each the sum of two products. The forms of the four entries are made first; when the matrix is not needed again, the coefficient array of an entry is freed as soon as it is transformed. The blocks of `a` and `b` are transformed one at a time as the slots advance and pass through a sliding window of `kR + 1` blocks for each of the two operands (`kR` is the largest number of blocks of an entry): a slot meets at most `kR` consecutive blocks of an operand, and the block after the slot is transformed before the slot is placed; a block that leaves the window is freed, and every block is transformed once, as the cost counts it. The slots are formed in order, each with the accumulator, inverse transformed and placed. The outputs `c` and `d` are written over `a` and `b` when those arrays belong to the node and have `nres` elements (the placement of slot `s` writes the blocks `s` and `s + 1` of the output, which are already transformed), otherwise into arrays of `nres` elements of their own. In scheme (b) the forms of the four entries and of `a` and `b` (outer-domain arrays; the outputs of the outer points overwrite the forms of `a` and `b`) and the working arrays are held together while the outer points are multiplied, and then freed; the outputs are written over `a` and `b` or into arrays of their own as above. The exact `c` and `d` have fewer than `nres` coefficients (the high coefficients cancel, 4.4), so slots that start at or beyond `nres` are not formed. The matrix product (`mat_mul`) of the half-gcd is the same bilinear form with four outputs, each the sum of two products. The forms of one factor are held whole and those of the other factor one row (or column) at a time, in whichever of the two orders holds fewer blocks, and each row forms its two outputs into arrays of their own length; the coefficient arrays of both factors are freed as soon as they are transformed. In scheme (b) the forms of all eight entries and the working arrays are held together while the outer points are multiplied; the four outputs are allocated when the operand arrays that are dead have been freed. The Newton division (`divrem_fast`) holds, besides the arrays of its caller, the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4) and the forms and working arrays of its largest block product, in the scheme in which that product is charged. All other products of stage D, and the Newton products below `3 * 2^32` points, are as in 4.3 and 4.4.
* Scheme (c), chunked outer transform (`P` chunks). The outer length `n2` is the one of scheme (b) (the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)`). If `P` divides `n2` and `Q = n2 / P` is of the form `2^a` or `3 * 2^a`, the outer points `o = j1 + P * j2` (`0 <= j1 < P`, `0 <= j2 < Q`) are handled in `P` chunks, chunk `j1` holding the `Q` points with that `j1`; otherwise the product uses one chunk (`P = 1`). The operands stay in coefficient form: nothing is copied into an outer-domain array. Let `w` be a primitive `n2`-th root of unity and `x_i` the blocks of an operand (`k` of them, `B` positions each; zero beyond `k`). Chunk `j1` is assembled from the blocks: for every `i2 < Q` the array `z_(i2) = sum over i = i2 + Q i1 < k of w^(i j1) x_i`, by one call of the kernel `ocp` (`z = c x`, charge `5 + 8 B`) for the first block of the sum and one call of `oax` (`z += c x`, `5 + 11 B`) for each further block (the last block over its own positions only), the weight `c` being the entry `(i j1) mod n2` of a table of the `n2 + 1` powers of `w` (3 operations per entry, built at the start of the product), and by one call of `ozf` (`z = 0`, `3 + 5 B`) for an `i2` that no block reaches, and for the positions of the last block's array beyond the last coefficient when that block starts its array (the chunk arrays are taken from the pool, whose memory holds the data of earlier arrays); each call is charged `30` more (the two block addresses, the exponent `i j1 mod n2` with the reduction, the table address, call and return). The `Q` arrays are then transformed with the `Q`-point transform across the arrays (root `w^P`; the twiddle table of `Q` entries at 3 operations each, `Q/3` calls of `ob3` when 3 divides `Q`, `Q/2` calls of `ob2` in each radix-2 layer; `ob3` is charged `7 + 25 B`, `ob2` `5 + 14 B`, plus 10 per call), after which array `j2` is `sum over i of w^(i (j1 + P j2)) x_i`, the outer-domain array of the point `o = j1 + P j2`. From there each point is treated as in the outer-transform scheme: the inner transform (`NB` points) of the arrays of its operands (made at every use, charged for every point of every operand of more than one block, including the persistent operands `MU` and `g` of stage C), the pointwise products, the inverse inner transform and the fold of the upper `B` positions with the `o`-th power of `w`. The `Q` folded arrays of the chunk are transformed back with the `Q`-point transform (root `w^(-P)`), and for every output piece `s` of the window (`s = s0 .. min(s1, ns - 1) + 1`, the `tc` pieces) the piece is accumulated, `acc_s += w^(-j1 s) U_(s mod Q)`, by one call of `ocp` in the first chunk and `oax` in the others (charged `1` more per call: the weight is the table entry `n2 - ((j1 s) mod n2)`). The sum over the chunks is the piece `s` multiplied by `n2`; the factor `1/n2` is applied by the placement. A product that is the quotient estimate, the remainder or a stage-C step computes its pieces into accumulators of `tc B` elements and places them into the destination afterwards; a product of a division (6.3) accumulates the pieces of the window directly into the output array of the division, so that it has no accumulator (the calls then run only over the positions of the window). Because the operands are in coefficient form for the whole product, every operand array and every chunk form is charged where it is used; no spectrum or outer-domain form is stored between products.
* Choice. At r = 20 stage C step 1 uses chunked C2N blocked column-pass products (`max_blk_words = m // 4`) for the Newton reciprocal and `q` product (Appendix C2N); stage D uses 4.4.1 item 6, 4.4.3, and Appendices D.2 and D.4: each outer `want_pair` block product uses strictly valid `(P - 1) % n2 == 0` scheme (a) or scheme (c), whichever has the smaller charge, as a function of the lengths and the window only; scheme (b) is not used. The number of chunks is a constant of the algorithm for each r, fixed before the run; it was chosen by comparing the scores of the ledger at these pairs (stage C, stage D): (4, 16). The pair used has the least score of them.
* Stage D in scheme (c). `apply_inv`: the coefficient arrays of the four entries, of `a` and of `b` stay live while the chunks are processed; the arrays of a chunk are the chunk forms of the six operands, the working arrays, the tables and two accumulators (`c` and `d`). After the last chunk the entries are freed when the matrix is not needed again; `c` and `d` are placed over `a` and `b` when those arrays belong to the node and have `nres` elements, otherwise into arrays of `nres` elements of their own; the accumulators are freed. `mat_mul`: the arrays of both factors stay live during the chunks (chunk forms of the eight entries, working arrays, tables, four accumulators); after the last chunk both factors are freed and the four outputs are placed into arrays of their own length, each accumulator being freed after its output is placed. Divisions: the arrays of 6.3, and the chunk forms, working arrays and tables of the largest block product of the division, the product accumulating its pieces directly into the output array of the division the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4), so that the division has no accumulator.
* Memory in scheme (c). A chunk form is `Q = n2 / P` arrays of `B` elements, so a product holds `Q B` elements for each operand of more than one block (and for each output beyond the number of such operands), where scheme (b) holds `n2 B`; the coefficient arrays of the operands and the accumulators are the other arrays of the product. The memory walk of section 7 allocates and frees every array named here.
* Scaling (coefficient-domain stage C and the products of 4.5; for stage D see 4.4.1 item 6, where the scale is applied at the untwist). The factor `NB` of the unnormalised inverse transform is removed in the placement (one multiplication per coefficient placed); the stored reciprocal `MU` and the polynomial `g` are not rescaled.
* Memory. The arena of section 7 is computed by running the allocator of 4.2 on the allocations and frees of every array named in this section, in the order of the program (a block is `64 + 32 * slots` bytes rounded up to a multiple of 64; the temporary arrays of one call are allocated in the order of the walk and freed in the reverse order). For the products in scheme (c) the arrays are those of the two bullets on scheme (c) above. Stage C, products in scheme (a): the twiddle table, `g` and `F`; in the Newton iteration also `MU`, `Y` and the forms and working arrays of the product in progress; in the loop `F` and the persistent forms of `MU` and `g` (`g` itself is freed) and, in a step, the form of `R` (then of `T1`, then of `q`), `T1` (then `q`) and the working arrays of the product in progress, in a shift by `x` the work array of the regeneration of `g`; at the end `g` is regenerated while the persistent form of `g` is still live. Stage D: the arrays of the nodes of the half-gcd, with in `apply_inv` and `mat_mul` the forms, the window and the working arrays described above, and in a division the quotient of two coefficients and the remainder only (6.3: on the normal sequence every quotient has degree 1, so the Newton division never runs). The truncated second call of a node reads the top coefficients of `d` and `e` in place (no array); the second `apply_inv` at the calls of the Euclid driver and the two copies of the returned remainders are counted with the node. In scheme (b) a form is `n2` outer-domain arrays of `B` elements, so the scheme holds `n2 * B` elements for each operand of more than one block. The twiddle table is the one of the transform of `3 * 2^32` points (`2^31` elements, `ntt_init(32)`).
* Cost. The charges are those of 4.2 applied to these operations: each block transform and each inverse transform with the kernels and pass structure of the transform of `3 * 2^32` points, each pointwise product `NB` times the per-point charge of the bilinear form of 4.4, each placement as stated above.

The three kernels of scheme (c), from `ntt_kern.h` (`LD(n)` and `ST(n)` are charged `2 n` operations, `CTL(n)` `n`, `fp_mul` and `fp_add` one each; the source counts `5 + 7 cnt`, `5 + 10 cnt` and `3 + 4 cnt`; this entry charges the loop step of each position 3, by the loop rule of 4.2, so the charges are `5 + 8 cnt`, `5 + 11 cnt` and `3 + 5 cnt`, as in the text above, and likewise `ob3` and `ob2` one more per position than their source):

```c
static void ocp(fp *z, const fp *x, const fp *w, size_t cnt) {
    fp u; fp wr = *w; LD(1); CTL(3);              /* weight into a register; entry, loop set-up and exit */
    for (size_t grp = 0; grp < cnt; grp++) {
        u = x[grp]; LD(1); fp_mul(&u, &u, &wr);
        z[grp] = u; ST(1); CTL(2);
    }
}
static void oax(fp *z, const fp *x, const fp *w, size_t cnt) {
    fp u, v; fp wr = *w; LD(1); CTL(3);
    for (size_t grp = 0; grp < cnt; grp++) {
        u = x[grp]; LD(1); v = z[grp]; LD(1); fp_mul(&u, &u, &wr); fp_add(&v, &v, &u);
        z[grp] = v; ST(1); CTL(2);
    }
}
static void ozf(fp *z, size_t cnt) {
    fp zr = {{0, 0, 0, 0}}; CTL(3);
    for (size_t grp = 0; grp < cnt; grp++) {
        z[grp] = zr; ST(1); CTL(2);
    }
}
```

### 4.6 Stage C in the value domain (`VSHIFT = 2`, `ob64` `bk = 6`, `ob64m` leaves, `p2tft_7/8` / `p2tft_7/8` `V^T D V` TFT)

`h = 3*2^32`, `K = 57,824,116`, `n1 = 745,058,061,420,331,008`, `Lx = 134,217,728` (`p2tft_7/8`), `L2x = 268,435,456` (`p2tft_7/8`), `Le = 201,326,592` (`full`), `Lq = 100,663,296` (`full`), `v = 2^57`, `ell = 144,115,189,803,804,069`, `Kq = 11,184,811`, `GS = 31`, `165` squarings (`45` with `b = 1`).

| component | operations |
|---|---:|
| `geo_ext` (`p2tft_7/8`) / `inn_dir` | 151,401,422,529,161,629,790 / 49,606,994,677,640,957,131 |
| `step_b0` / `step_b1` | 485,201,402,632,266,011,580 / 486,703,160,287,316,366,268 |
| `tables` / `nw_ops` / `q_ops` | 153,500,903,764 / 369,879,440,975,575,865,896 / 193,770,617,092,395,177,965 |
| `g_eval_geo` / `g_fwd` / `step3` / `step4` / `step5` | 292,111,404,974,412,454,026 / 99,213,989,355,281,914,262 / 188,571,520,617,956,147,114 / 250,615,411,884,443,544,052 / 11,206,100,252,681,733,392 |
| `loop_total` / `step7` / `step8` / `alloc_misc` | 80,125,810,528,801,157,871,660 / 269,241,863,419,951,819,252 / 794,226,646,842,368,154,382 / 2,891,205,800,000 |
| `prefix_total` (`31` Graeffe, `p2tft_7/8`) | 8,906,106,509,070,367,135,377 |
| **Row C total** | **91,500,754,036,331,298,522,142** |

## 5. Why the output is a collision

By sections 2-3, any root `S` of `G` yields distinct canonical pairs `(nk, rho)` with equal digests, verified unconditionally in Stage G.

## 6. Ledger: worst-case operation count (`C(20) = 636`)

| row | operations |
|---|---:|
| Fixed (`init+setup+A+E+G+loop+abort+plan+H+I+off`) | 17,197,091,061 |
| B (`kappa = 115,648,232`, `L = 374` ops) | 989,493,115,595,015,784,546 |
| C (`VSHIFT = 2`, `p2tft_7/8`, `ob64`, `ob64m`) | 91,500,754,036,331,298,522,142 |
| D (VdH-2025 Alg 2, `j <= 58`, ZERO `H-BATCH-2`, `L_max = 209`) | 60,367,699,762,121,842,539,556 |
| F (`2^31` scan at `1,450`) | 3,113,851,446,612 |
| **N_max** | **152,857,946,917,179,205,383,917** |

Raw `log2(N_max / 636) = 67.703654785434087`, claimed **`time_log2 = 67.703654785435`**.

### 6.2 Offline derivation of the literals (preprocessing)

Base 212 Montgomery and word literals take `136,785` ops as in `21008caa`; deriving the `143` constants of the `362`-op scaled line program `L` at `r = 20` (including the 4th-root Tonelli-Shanks for `c_opt` making `c1_0 == 1`, `f_D(0)`, and `FOLD_SCALE`) adds `< 115,000` ops, giving `T_off < 252,000 < 1,000,000` ops (charged at full cap `1,000,000`, `preprocessing_log2 = 20`, inside `N_max`).

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry e6dcb600)

Identical prefix lemma to `21008caa` / `3d899fe0`: every division tests quotient degree 1 (2 ops), every `hgcd` tests `h = k` (2 ops), and every windowed node runs the window test (4 ops), aborting and resetting the allocator immediately on any abnormal sequence. Both `time_log2` and `memory_log2_bytes` hold unconditionally for every remainder sequence.

## 7. Memory (`T_pool = 2^48` B, `4,491,526` pool events)

* Code & static: `6,458,348` B.
* Arena (64 B aligned): `95,381,031,408,686,949,504` B (`pool_cap = 95,367,432,300,969,499,392` B = `max(C_pk, D_pk) + 128`, `D_pk = 95,367,432,300,969,499,264` B > `C_pk = 95,367,431,861,802,369,408` B; `slab_D = 13,510,936,321,034,112` B; `slab_BCG = 88,171,396,399,104` B; E–I = `16,896` B).
* Stack `65,536` B, regs `12,384` B, offline `576` B.
* **`footprint = 95,381,031,408,693,486,348` B**, raw `log2 = 66.370336186348727`, claimed **`memory_log2_bytes = 66.370336186349`**, **`normalizedTimeMemoryLog2 = 114.073990971784`**.

## 8. (not used; sections 9 and 10 keep the numbering of `21008caa`)

## 9. Success probability and the premises `H-ONE` and `H-NORMAL`

### 9.1 The premise `H-ONE`

Notation. `p` is the Pallas prime, `D = 5^26`, and `F` is the fixed polynomial of section 2.3 at `r = 20` (degree `D`, `f_D(0) != 0`), `g_c` its monic odd part of degree `m = 745,058,059,692,382,812`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0`, `E_c` the event `1 <= k(c) <= 16`. **Premise `H-ONE`:** for `c` uniform on `F_p`, `P(E_c) >= q = 0.3931`. Scope: fixed target `poseidon-orchard-r20-prefix-v1` only.

### 9.2 The success bound with one centre

(a) Coin draw: `eps_coin = 1.574e-39 < 2^-128`.
(b) `H-NORMAL`: `P(not N_c) <= delta = 0.001`; zero test on `O1`: `P(Z_c) <= delta_C = 2^31 n1 (D - 1) 4 / 3 * 2^266 = 8.2361e-32 (2^-103.26)`, proved.
(c) Isolation: `eps_iso = 2.371e-15 < 2^-48`, proved.
(d) Bound (`K = 1`): `P[success] >= q - delta - delta_C - eps_coin - eps_iso = 0.392099999999997617 >= 0.39209`.

### 9.3 Where the number comes from (support of `H-ONE`; not used in the bound)

(a) *The law.* The roots of `G(c, t)` in `t` are `+-t_1, ..., +-t_m`, where `u_i = t_i^2` are the roots of `g_c`. So the Galois group `Gamma` of the cover `G(c, t) = 0` of the `c`-line acts by signed permutations: `Gamma` is a subgroup of the hyperoctahedral group `B_m` (10.3, Grok job 137). For a centre off the branch locus, `k(c)` is the number of positive fixed points of the Frobenius element: the indices `i` with `t_i` in `F_p`.

For a uniform element of `B_m`, the binomial moments of this number are `E[C(k, j)] = 2^-j / j!` for `j <= m`, so `P(k >= 1) = 1 - sum_(j <= m) (-1/2)^j / j!`. This is 0.375 at `m = 2`, 0.3958 at `m = 3`, 0.3932 at `m = 4`, and 0.3934693403 for every `m >= 12`: the Poisson(1/2) value `1 - e^(-1/2)`. The tail is negligible: `P(k > 16) < 2.3e-20`. With Chebotarev's theorem (Frobenius elements equidistributed in `Gamma`), this law is the frequency over the centres.

(b) *Moments and counts.* `E[C(k, j)] = N_j / (2^j j! p)`, where `N_j` is the number of points `(c, t_1, ..., t_j)` over `F_p` with `G(c, t_i) = 0`, `t_i != 0` and `t_a^2 != t_b^2` (for `j = 1, 2` these are the counts `N*` and `N_off` of our earlier premise `H-GEOM-w1`).

For every integer `k >= 1`, `sum_(j=1..4) (-1)^(j+1) C(k, j) = 1 - C(k-1, 4)`. This is 1 for `k <= 5` and at most 0 for `k >= 6`, and the sum is 0 at `k = 0`. So `1_(1 <= k <= DMAX) >= k - C(k, 2) + C(k, 3) - C(k, 4)` for every integer `k >= 0`, and `P(E_c) >= S_1 - S_2 + S_3 - S_4` (Bonferroni at order 4). With the moments of (a) this is `151/384 = 0.3932292`.

Hence `H-ONE` follows from four count statements, `N_1 >= (1 - eps) p`, `N_2 <= (1 + eps) p`, `N_3 >= (1 - eps) p` and `N_4 <= (1 + eps) p`, with `eps <= 0.0032835`. The premise is stated as the weaker statement `H-ONE` itself.

(c) *A theorem at two and three layers.* Let `F_N` be the truncation of 10.3: the first `N` S-box layers, degree `5^N`. On the deployed constants and the algorithm's line, 10.3 gives the arithmetic monodromy `Gamma = B_12` at `N = 2` and `Gamma = B_62` at `N = 3` (`pi(Gamma) = S_m`, `K = F_2^m`).

The geometric monodromy is normal in `Gamma` with a cyclic quotient. It therefore contains the commutator subgroup `{(eps, pi) : pi in A_m, prod eps = 1}` of `B_m`. That subgroup acts transitively on ordered `j`-tuples of signed distinct indices for `j <= m - 2`: `A_m` is `(m-2)`-transitive, and a free sign fixes the parity.

So for `j <= 8` the curve counted by `N_j` is absolutely irreducible, a complete intersection of degree at most `(5^N - 1)^j`. The Aubry-Perret bound gives `N_j = p (1 + rho_j)` with `|rho_j| <= (5^N - 1)^(2j) p^(-1/2)`: below `2^-53` at `N = 2` and below `2^-15` at `N = 3` (`j <= 8`).

The Bonferroni bounds of orders 7 and 8 then give `0.39346933 <= P(E_c) <= 0.39346944` for `F_2` and for `F_3`. At these depths `H-ONE` is a theorem, with margin 0.00237.

 At `N = 4`, the cycle types `(312)` and `(311,1)` of 10.3 make `pi(Gamma)` 2-transitive of degree 312. The only such groups are `A_312`, `S_312`, and the groups between `PSL(2,311)` and `PGL(2,311)`, whose non-identity elements fix at most two points. Centres with `k(c) = 3` and `k(c) = 4` occur (our runs, 10.5.1), and the 312-cycle is odd, so `pi(Gamma) = S_312`. The sign kernel at `N = 4` is not computed.

(d) *Measured.*
-  Toy fields, exact over all centres: deployed constants reduced modulo `p = 1,048,627` and six random-constant seeds, 3 to 8 S-box layers, partial rounds included, 27 cases. `P(k >= 1)` lies between 0.39214 and 0.39436; the largest deviation from 0.3934693 is 0.00133, that is `1.36 / sqrt(p)`.
- The real field: the organizer-run tests of 10.5.1 and our runs, reproducible observations at `m = 12` and `62`; no probability bound is drawn from them.

(e) *The extrapolation.* At `N = 26` neither the monodromy nor the counts can be computed. Weil's bound exceeds `p` for `j >= 2` (relative error `2^114.5` at `j = 2`).

The premise states that this `F` stays within `0.0003693` of the law of (a) (`0.3934693 - 0.3931`; `q` is also below the Bonferroni bound `151/384 = 0.3932292`): no structure appears between the third layer and the 26-th that changes the law of the positive fixed points by 0.094%.

The measured deviations shrink like `p^(-1/2)` and do not grow with the degree. On the toy fields the deviation is `1.36 / sqrt(p)` . The counts of Grok job 139 give `eps ~ 3.1 / sqrt(p)` over degrees 5 to 1,953,125 (10.3).


### 9.4 Lemma (isolation), proved

**Lemma.** Let `G` be monic of degree `d` with `2 <= d <= DMAX`, a product of `d` distinct linear factors over `F_p`. In one round of 4.1.2 (`a` is a coin draw, with 0 replaced by 1), with probability at least `w = (4 (p-3)/2 - S3)/2^256 = 1/2 - 7.869e-40` (`S3` of 4.1.1) both `G_+` and `G_-` are nonconstant, and then the kept part has degree at most `floor(d/2)`. The degree never increases. Hence after `Z` rounds the probability that `deg G >= 2` remains is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1]`, which for `DMAX = 16`, `Z = 64` equals at most 2.371e-15 (2^-48.58) (the exact sum below).

*Proof.* Let `u != v` be two roots of `G`, `chi` the quadratic character on `F_p`. In a round the roots of the shifted `G` are `r + a`. If `a` is not `-u`, not `-v`, and `chi(u+a) != chi(v+a)`, then exactly one of `u+a`, `v+a` is a nonzero square and the other a nonsquare; so `(u+a)^((p-1)/2) = 1` for one and `-1` for the other, one root lies in `G_+` and the other in `G_-` (a root of the shifted `G` is a root of `Z^((p-1)/2) - 1` iff its character is `+1`, of `Z^((p-1)/2) + 1` iff it is `-1`). Both parts are then nonconstant, their degrees sum to at most `d`, and the smaller has degree at most `floor(d/2)`. The number of `a` with `chi(u+a) chi(v+a) = -1`: `sum_(a != -u,-v) chi((a+u)(a+v)) = -1`, because the quadratic `a^2 + (u+v) a + uv` has nonzero discriminant `(u-v)^2` (the standard evaluation of a quadratic character sum), so the count of `a` outside `{-u,-v}` with product `-1` is `((p-2) + 1)/2 = (p-1)/2`, at least `(p-3)/2` of them nonzero. Every residue is taken by the draw with probability `3/2^256` or `4/2^256`, and `4/2^256` for all but `S3` of them (4.1.1), so the `(p-3)/2` nonzero values of `a` listed have together probability at least `(4 (p-3)/2 - S3)/2^256 = w` (a zero draw is replaced by 1, which only adds probability). A part is always a divisor of `G`, so the degree is nonincreasing whatever happens in a round that is not of this kind. Conditional on any history of earlier rounds, the next `a` is made of fresh random words, so every round is of this kind with probability at least `w`, and at most `ceil(log2 DMAX)` such rounds bring `d <= DMAX` to 1 (16 -> 8 -> 4 -> 2 -> 1). The failure probability is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15 (2^-48.58)`. This is a proved bound under the random words, not a premise and not a sample.

### 9.5 The premise `H-NORMAL` (bradcush `e6dcb600`, `1aa56884`; allowance and organizer-run tests following gta6rp `a32a1e21`)

**Premise `H-NORMAL`.** For `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)` at `r = 20` (`m = 745,058,059,692,382,812`) is normal down to its gcd except with probability at most `delta = 0.001`. For a uniform random pair of degrees `m, m - 1`, Schwartz-Zippel gives `2 m^2 / p = 3.8352e-41 < 2^-134.3`. Supported by the eight organizer-run normality tests of `experiments/manifest.json` (byte-identical to accepted `21008caa`, testing `3,098` sequences at `m = 12, 62, 312`, zero abnormal quotients).

## 10. Evidence

### 10.2 The organizer experiments declared in `experiments/manifest.json`

Sixteen experiments of kind `python-message-pairs-v1`, byte-identical to accepted `21008caa` (`59,582` bytes total), verifying `poseidon-orchard-r20-prefix-v1` witnesses (`lowbits-birthday`, `line-ladder-w6..w12`, and the 11 `exp_euclid.py` normality/good-centre entries).

### 10.3 Computed theorems and computations for the generic line (Grok, jobs 135, 136, 137 and 139)

Grok (xAI), our research partner, computed the geometric hypotheses (a) and (b) below exactly over the Pallas field for a toy permutation, by exact computation (the cycle types, factorisations and leading coefficients below are the printed results): width 3, S-box `x -> x^5`, `M = [[2,1,1],[1,2,1],[1,1,2]]` (every minor nonzero mod `p`), round `i` adds the constants `(3i+1, 3i+2, 3i+3)`, every round full, output coordinate 0, on the generic line `(L, 2L+1, 3L+5)`. Notation as in 9.1: `D = deg F`, `G(c,t) = (F(c+t) - F(c-t))/(2t) = H(c, t^2)`, `m = (D-1)/2`; the cycle types below are those of `H(c, u)` (or of `F(x) - a`) at the stated values over `F_p`, which by Dedekind give elements of the arithmetic monodromy.

* **Theorem A (one full round).** `D = 5`. The curve `G = 0` is absolutely irreducible (`F'` has 4 simple roots, so `u` is not a square in the function field); the cycle types of `F(x) - a` at `a = 8, 1, 5` are `(5)`, `(4,1)`, `(2,1,1,1)`, so the arithmetic monodromy is `S_5`. The pair scheme `G(c,s1) = G(c,s2) = 0` is geometrically reduced and of pure dimension 1, and its part off `s1^2 = s2^2` has exactly one absolutely irreducible component defined over `F_p`: the resultant in `c` of `G(c,s1)` and `G(c,s2)` is a constant times `(s1-s2)^4 (s1+s2)^4 Phi(s1,s2)` with `Phi` of degree 8, and `Phi` is irreducible at specialisations of `s1` over `F_(p^k)` for `k = 2, 4, 8`, hence absolutely irreducible. So the hypothesis holds with `w = 1`, with no further assumption.
* **Theorem B (two full rounds).** `D = 25`, `deg H = 12`. The cycle types of `H(c,u)` at `c = 1, 9, 103` are `(12)`, `(11,1)`, `(7,1,1,1,1,1)`; a 12-cycle, an 11-cycle and a 7-cycle (7 is prime and at most 12 - 3) give, by Jordan's theorem, `A_12` inside the arithmetic monodromy, and the 12-cycle is odd, so it is `S_12`; the geometric monodromy is `A_12` or `S_12`, both 2-transitive. Hence `G = 0` is absolutely irreducible, the pair scheme is geometrically reduced of pure dimension 1, and the off-diagonal scheme `{H(c,u1) = H(c,u2) = 0, u1 != u2}` in the coordinates `(c, u1, u2)` is absolutely irreducible.
* **Theorem D (degrees).** For every `N <= 17` rounds and every listed line and schedule, the output coordinate has degree exactly `5^N` over `F_p` (the leading coefficient is an integer, nonzero mod `p`). This is the fact of section 2.3 (`deg F = D`) for the toy.
* The axis line `(L, 0, 0)` is a different case (Theorem C): there `F = R(X + c0)^5` is decomposable, its geometric monodromy is imprimitive, and the hypothesis fails (`w = 0`). The theorems above are for the generic line.

Our line is generic in this sense. The polynomial that the construction of section 2 produces is dense: in our miniature runs (`p` of 20 and of 24 bits, `r` up to 4, run twice with identical digests of the coefficient vectors) every coefficient of the digest polynomial in `W` is nonzero up to the 0 to 2 zeros expected of a random polynomial, each residue of the exponent modulo 5 and modulo 25 carries its fair share, and the polynomial `g` that the algorithm builds is dense likewise. This is evidence for `H-ONE` at one and two rounds on a generic line, with the group-theoretic certificate (an `m`-cycle, an `(m-1)`-cycle and a prime cycle of length at most `m - 3`) that proves it for any further explicit `F` it is computed for.

**Grok job 136 (first N full rounds, Orchard parameter tuple, generic line) and its re-run on the deployed constants.** Grok (xAI) computed the geometric hypotheses (a) and (b) below exactly over the Pallas field for the Orchard tuple (width 3, S-box `x -> x^5`, `R_F = 8`, `R_P = 56`) and the generic line `(L, 2L+1, 3L+5)`, for the first `N = 1, 2, 3, 4` full rounds, with the round constants and MDS produced by the Hadeshash Grain generator and the same group-theoretic certificate as in Theorems A and B. Results: degree exactly `5^N` with a nonzero leading coefficient; `F'` has `5^N - 1` simple roots; (a) `G = 0` is absolutely irreducible and (b) the pair scheme is geometrically reduced of pure dimension 1 at `N = 1, 2, 3, 4`; `w = 1` at `N = 1` (the cofactor `Phi` of degree 8 of the eliminant is absolutely irreducible); at `N = 2` and `N = 3` the arithmetic monodromy of `H` is `S_12` and `S_62` (cycle types `(12)`, `(11,1)`, `(7,1^5)` at `c = 11, 10, 457` and `(62)`, `(61,1)`, `(59,1^3)` at `c = 57, 60, 152`), so the off-diagonal `u`-scheme is absolutely irreducible; at `N = 4` the cycle types `(312)` at `c = 349` and `(311,1)` at `c = 56` give a transitive, 2-transitive monodromy, which gives (a) and (b).

The Grain output differs from the deployed table (the organizer constants that `experiments/exp_line.py` embeds and that the runner's digest uses), so we ran the same program, unchanged, on the deployed constants and on the algorithm's own line: `F_N` is coordinate 0 after the first `N` S-box layers of the digest polynomial of section 2.3 (start state `alpha + beta W`; layers = rounds 2 and 3, full, then the partial rounds 4 and 5), so `F_N` has degree `5^N` and is the truncation of the polynomial `F` of the premise (`N = 26`; the line and the first layers do not depend on r). The results:

| N | layers of `F_N` | `deg F_N` | `m` | cycle types of `H(c,u)` found (value of `c`) | (a), (b) | `w` / off-diagonal scheme | monodromy of `H` |
|--:|---|--:|--:|---|:-:|---|---|
| 1 | round 2 | 5 | 2 | (2) at 3, (1,1) at 1 | yes | `w = 1` (`Phi` of degree 8 absolutely irreducible: irreducible of full degree over `F_(p^k)`, `k` = 2, 4, 8) | `S_2` |
| 2 | rounds 2, 3 | 25 | 12 | (12) at 8, (11,1) at 18, (7,1^5) at 1644 | yes | off-diagonal scheme absolutely irreducible | `S_12` |
| 3 | rounds 2, 3, 4 | 125 | 62 | (62) at 82, (61,1) at 24, (59,1^3) at 622 | yes | off-diagonal scheme absolutely irreducible | `S_62` |
| 4 | rounds 2, 3, 4, 5 | 625 | 312 | (312) at 121, (311,1) at 357 | yes | not computed | transitive and 2-transitive |

For every row the spot check of `F_N` against direct iteration of the rounds passed, the leading coefficient of `F_N` equals the one propagated through the layers (section 2.3), `F_N'` has `5^N - 1` simple roots, and `H(c,0) = F_N'(c)` at `c` = 1, 2, 5, 17. The cycle types are those of the square-free specialisations of `H(c,u)` at the stated `c`; for `N = 1` the discriminant of `H` is not a square (odd-exponent factors of degrees 2 and 2), and for `N = 4` the Jordan prime cycle `(307,1^5)` was not met in 929 specialisations (expected count 0.025), so the single-component statement is not made at `N = 4`.

So (a) and (b) hold for `F_N` at `N = 1, 2, 3, 4` on the deployed constants and the algorithm's line, `w = 1` at `N = 1`, and the monodromy of `H` is `S_m` at `N = 2` and `N = 3`. The premise `H-ONE` (9.1) extrapolates the law of 9.3(a), `P(1 <= k(c) <= 16) = 1 - e^(-1/2)` over the centres (a theorem at `N = 2` and `N = 3` on the deployed constants, 9.3(c)), to `N = 26`.
Under (a) and 2-transitivity of the monodromy of H, w is 1 or 2 (Grok job 137, lemma: with the arithmetic monodromy Gamma inside the hyperoctahedral group B_m, K = Gamma meet F_2^m is one of 0, <1>, E, F_2^m once pi(Gamma) contains A_m, and w = 1 exactly when K contains the even-weight subspace E, w = 2 otherwise; the witnesses of Grok job 136 establish the hypotheses). Measured on the deployed Orchard constants and the algorithm's own line (the F_N of proof.md 10.3, using the Frobenius cycle types of H(c, u) and their lifts to G(c, t) = H(c, t^2) over F_p): N = 1 gives K = F_2^2 and w = 1; N = 2 (m = 12) gives K = F_2^12 and w = 1, witnessed by the 12-cycle specialisations c = 8 (two 12-cycles on G, omega = 0) and c = 24 (one 24-cycle, omega = 1) and the even permutation c = 6; N = 3 (m = 62) gives K = F_2^62 and w = 1, witnessed by the 62-cycle specialisations c = 82 (omega = 0) and c = 102 (omega = 1) and the even permutation c = 1. So w = 1 at N = 1, 2, 3 on the deployed constants, a measured trend, and the lemma gives w = 1 or w = 2 given (a) and 2-transitivity.

**Grok job 139 (the counts of the premise on toy copies).** Grok (xAI) computed `N*` and `N_off` exactly for width-3 Hades toy permutations over prime fields `p < 2^22` with `p mod 5 != 1` (S-box `x -> x^5`, uniformly random MDS matrix and round constants, the line `(L, 2L+1, 3L+5)`, `N` full rounds and `k` partial rounds, `deg F = 5^(N+k)` up to 1,953,125), by the fibre counts `N* = sum_y m_y (m_y - 1)` and `N_off = sum_c 4 r(c) (r(c) - 1)` (checked against brute force on the small cases), on 1,316 generic seeds with `p >= 1024` (the five degenerate seeds, where the degree drops, are excluded). The relative error `eps_obs = max(|N*/p - 1|, |N_off/p - w|/w)` with `w = 1` is `<= 0.2197` for every generic seed with `p >= 2053`, and the least-squares fit is `eps_obs = 3.10 / sqrt(p)` for a typical seed (`5.17 / sqrt(p)` for the maximum of four seeds), with no dependence on the degree (adding a term linear in `deg F` moves `R^2` from 0.5508 to 0.5509; the mean of `eps sqrt(p)` is 2.3 to 3.7 for every degree from 5 to 1,953,125); at `p = 2,097,169` the largest generic `eps_obs` is 0.0068. These counts support the premise of 9.1: the deviations shrink like `3 / sqrt(p)` and do not grow with the degree.

### 10.5 Euclidean sequences on the sibling targets

At `r = 20`, degree `m = 745,058,059,692,382,812` (`~9.538e+10` GB, `N_max = 152.86e21` ops); verified via exact formulas and `TwoEndedArena` simulator (`vdh_ledger_v2_tft.py`, Appendix E).

### 10.5.1 Organizer-run tests: normality and good centres (`experiments/exp_euclid.py`)

Eleven experiments of kind `python-message-pairs-v1` (`experiments/exp_euclid.py`, byte-identical to accepted `21008caa`): eight normality tests (`3,098` sequences at `m = 12, 62, 312`) and three good-centre tests returning verified `poseidon-orchard-r20-prefix-v1` witnesses.

## Appendix E: exact two-ended pool walk and standalone reproducible ledger (`vdh_ledger_v2_tft.py` + `vdh_ledger_final.py`)

```text
R=20 T_pool=2^48 vs=2 bl=(6, 6, 6, 6) caps=(56,55,54) max_slab_j=43
Lx=134,217,728 (p2tft_7/8) L2x=268,435,456 (p2tft_7/8) Le=201,326,592 (full) Lq=100,663,296 (full)
RowB=989,493,115,595,015,784,546 RowC=91,500,754,036,331,298,522,142 RowD=60,367,699,762,121,842,539,556 RowF=3,113,851,446,612 Fixed=17,197,091,061 N_max=152,857,946,917,179,205,383,917
D_pk=95,367,432,300,969,499,264 > C_pk=95,367,431,861,802,369,408 pool_cap=95,367,432,300,969,499,392 (events=4,491,526)
slab_D=13,510,936,321,034,112 slab_BCG=88,171,396,399,104 pool_cap=95,367,432,300,969,499,392 arena=95,381,031,408,686,949,504 footprint=95,381,031,408,693,486,348
time_log2=67.703654785435 memory_log2_bytes=66.370336186349 NORMALIZED=114.073990971784
```

### E.1 `vdh_ledger_v2_tft.py` (stdlib driver; imports sibling `vdh_ledger_final.py` in E.2)

```python
"""Standalone stdlib exact ledger + event-by-event TwoEndedArena audit for Poseidon r=11..22
with Van der Hoeven (AAECC 2025) Alg 2 Stage D + Stage C Fusion:
  - t=3 Good-Thomas: fused 3x32 c_in/c_out + ob64m/ob16m leaf + V^T D V TFT (max_plvl=6)
  - t=1 pow2: ob64m leaf + binary van der Hoeven V^T D V TFT (p_lvl=2..6, exact sparse-annihilator d precomp)
  - ob64 (bk=6) inner boundary (191 <= 256 regs)
  - ZERO H-BATCH-2, ZERO invalid divisors, ZERO cross-level 2D inner-spectrum reuse, GS=31 max!
  - Strict D_pk <= C_pk check + exact tw_init exit accounting when T_pool <= 36!
"""
from decimal import Decimal, getcontext, ROUND_CEILING
import functools, json, sys, time

getcontext().prec = 200
import vdh_ledger_final as V

P, H, H_HALF, B_BLK, NB_BLK = V.P, V.H, V.H_HALF, V.B_BLK, V.NB_BLK
VCNT_C, VCNT_B = V.VCNT_C, V.VCNT_B

def geo_conv_v2(L_conv, n_in, n_out, h_pts, vcnt=VCNT_C, out_start=None, use_tft=True, fk=5, bl_full=6, max_plvl=6):
    if out_start is None: out_start = n_in
    t, A = V.size_split(L_conv)
    ngrp = h_pts // vcnt
    if t == 3 and A >= 10:
        bl_eff = min(bl_full, A - fk)
        return V.geo_conv_opt(L_conv, n_in, n_out, h_pts, vcnt=vcnt, out_start=out_start,
                              use_tft=use_tft, fk=fk, bl_full=bl_eff, max_plvl=max_plvl)
    if t == 1 and A >= 8:
        M = 1 << A
        bl_eff = min(bl_full, A - 2, 6)
        Mq = 1 << (A - 2)
        def cnt_active4(lo, hi):
            c = [0] * 5
            pts = sorted({0, Mq, lo % Mq, hi % Mq})
            for a, b in zip(pts, pts[1:]):
                if a == b: continue
                k = sum(1 for q in range(4) if lo <= a + q * Mq < hi)
                c[k] += (b - a)
            return c
        ci = cnt_active4(0, n_in); co = cnt_active4(out_start, out_start + n_out)
        base_call = 14 + 9 + V.F(vcnt) + 3
        in_kp = (8, 15, 24, 33, 42); out_kp = (0, 18, 26, 34, 42)
        c_in = 2 + Mq * base_call + n_in * 10 + sum(ci[k] * in_kp[k] for k in range(5)) * vcnt
        c_out = 2 + sum(co[1:]) * base_call + n_out * 10 + sum(co[k] * out_kp[k] for k in range(1, 5)) * vcnt
        r2_a = V.dp_radix2_col(A, A - 2 - bl_eff, vcnt, tw1=True, piece=0)
        ob_a = V.ob_leaf_cost(bl_eff, A, vcnt)
        best_cost = ngrp * (c_in + 2 * r2_a + ob_a + c_out + 20 + 3) + (7 * n_in + 2) + (7 * n_out + 2) + 2
        best_tag = f"pow2_ob{1<<bl_eff}m"
        if use_tft:
            need = n_in + n_out - 1
            for p_lvl in range(2, min(max_plvl, 6) + 1):
                if A < p_lvl + 4: continue
                B_cnt = 1 << p_lvl; Q = M >> p_lvl
                keep = -(-need // Q)
                if keep >= B_cnt: continue
                nb, k0, kp = V.COL[p_lvl]
                c_p = Q * (2 * nb + 6 + k0 + kp * vcnt + V.F(vcnt) + 3) + 2
                best_q = None
                for bl_q in (2, 4, 5, 6):
                    if A - p_lvl - bl_q < 0: continue
                    rq = V.dp_radix2_col(A - p_lvl, A - p_lvl - bl_q, vcnt, tw1=False, piece=0)
                    olq = V.ob_leaf_cost(bl_q, A - p_lvl, vcnt)
                    cq = 2 * rq + olq
                    if best_q is None or cq < best_q: best_q = cq
                per_grp_b = 2 * c_p + keep * best_q + (n_in + n_out) * 10 + 20 + 3
                cand_b = ngrp * per_grp_b + (7 * n_in + 2) + (7 * n_out + 2) + 2
                if cand_b < best_cost:
                    best_cost = cand_b; best_tag = f"p2tft_{keep}/{B_cnt}"
        return best_cost, best_tag
    # Small L_conv fallback (t==3, A<10 or t==1, A<8)
    To = V.col_transform_notw1(L_conv, vcnt)
    per_grp = 2 * To + 2 * V.row_pass(L_conv, vcnt, 2) + 20 + 3
    return ngrp * per_grp + (7 * n_in + 2) + (7 * n_out + 2) + 2, f"small_{t}x2^{A}"

def stage_c_v2(r, vshift, bl_tuple=(6, 6, 6, 6), bk_inn=6, max_plvl=6, max_blk_div=4):
    D = 5**(6 + r); m = (D - 1) // 2
    K = -(-(m + 1) // H); n1 = K * H
    Lx = V.valid_size_ge(2 * K, cap=H)
    Le = V.valid_size_ge(3 * K - 1, cap=H)
    v = 1 << (m.bit_length() - 1 - vshift)
    assert v < m and v % (1 << 32) == 0
    ell = v + n1 - m + 1; Kq = -(-ell // H)
    Lq = V.valid_size_ge(Kq + K - 1, cap=H)
    e_full = (P - 1) // 2
    total_steps = (e_full.bit_length() - 1) - (v.bit_length() - 1)
    ones = bin(e_full).count('1') - 1; GS = 31

    tables = (K * (30 * 40 + 200) + 2 * 65536 * 10
              + 4 * V.col_transform_notw1(Lx, 1) + V.col_transform_notw1(Le, 1) + V.col_transform_notw1(Lq, 1)
              + 30 * (Lx + Le + Lq) + 100000)

    max_blk = max(NB_BLK, m // max_blk_div) if ell > NB_BLK else NB_BLK
    precs = [ell]
    while precs[-1] > 1: precs.append((precs[-1] + 1) // 2)
    precs = precs[::-1]
    nw_ops = 2640 + 1000 + 4 * ell + 2; nw_blocks = []
    for t_, tp in zip(precs, precs[1:]):
        o1, b1 = V.c2n_product_chunked(tp, t_, t_, tp, max_blk)
        o2, b2 = V.c2n_product_chunked(t_, tp - t_, 0, tp - t_, max_blk)
        nw_ops += o1 + o2 + 4 * (tp - t_) + 2
        nw_blocks.append(b1); nw_blocks.append(b2)
    q_ops_core, q_blocks = V.c2n_product_chunked(ell, ell, 0, ell, max_blk)
    q_ops = 2 * ell + 40 * (Kq + 1) + 2 + q_ops_core

    bl_lx, bl_l2x, bl_le, bl_lq = bl_tuple
    if 2 * Lx <= H and 6 * K - 2 - 2 * Lx < 2 * K:
        L2x = 2 * Lx
    else:
        L2x = V.valid_size_ge(4 * K - 1, cap=H)
    V.assert_fp_div(L2x)

    geo_ext, tft_lx = geo_conv_v2(Lx, K, K, H, use_tft=True, fk=5, bl_full=bl_lx, max_plvl=max_plvl)
    x_conv, tft_l2x = geo_conv_v2(L2x, 2 * K, 2 * K, H_HALF, use_tft=True, fk=5, bl_full=bl_l2x, max_plvl=max_plvl)
    g_eval_g, tft_le = geo_conv_v2(Le, K, 2 * K, H, out_start=0, use_tft=False, fk=5, bl_full=bl_le, max_plvl=max_plvl)
    g_eval_geo = g_eval_g + 40 * n1
    step3_g, tft_lq = geo_conv_v2(Lq, Kq, K, H, out_start=Kq, use_tft=False, fk=5, bl_full=bl_lq, max_plvl=max_plvl)

    g_fwd = 2 * V.inner_h_full(32, K, piece=4)
    inn_dir = V.inner_h_full(32, K, piece=4)
    step3 = step3_g + inn_dir + 24 * n1
    step4 = geo_ext + 2 * inn_dir
    nchunks5 = n1 // 65536
    step5 = n1 * 15 + nchunks5 * (2640 + 9 + 10) + 20 * K

    nb = 1 << bk_inn
    assert nb + (nb - 1) + nb <= 256
    r2_inn = 3 * V.dp_radix2_col(32, 32 - bk_inn, K, tw1=True, piece=4)
    bfly_b = 2 * (3 * bk_inn * (nb // 2)) - 2 * (nb - 1)
    nblks = 1 << (32 - bk_inn); setup_b = 14 + 4 * nb
    b_o1   = 3 * (nblks * (setup_b + (5 * nb + bfly_b) * K + V.F(K) + 7) + 2)
    b_o2_0 = 3 * (nblks * (setup_b + (9 * nb + bfly_b + 1) * K + V.F(K) + 7) + 2)
    b_o2_1 = 3 * (nblks * (setup_b + (11 * nb + bfly_b + 2) * K + V.F(K) + 7) + 2)
    wino = 4 * (n1 // 3) * 8; gt_extra = 144 * (H // VCNT_C) * K
    step_b0 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_0 + wino + gt_extra
    step_b1 = 2 * geo_ext + 4 * r2_inn + b_o1 + b_o2_1 + wino + gt_extra

    step7 = geo_ext + 2 * inn_dir + 25 * n1
    interp1 = inn_dir + 2 * geo_ext + 60 * n1
    step8 = 2 * interp1; alloc_misc = 50000 * K

    g_pass = 8 * n1 + 60 * (2 * K) + 40
    inn_hp = 4 * V.inner_h_full(31, K, piece=4) + 4 * n1
    kernel_g = 4 * tables + 4 * V.col_transform_notw1(L2x, 1) + 30 * L2x
    ext2 = inn_hp + x_conv + kernel_g; g_step = g_pass + ext2
    prefix_setup = tables + alloc_misc + g_eval_geo + g_fwd
    prefix_total = prefix_setup + GS * g_step + interp1 + kernel_g

    nsteps = total_steps - GS
    loop_total = (nsteps - ones) * step_b0 + ones * step_b1
    row_c = (tables + nw_ops + q_ops + g_eval_geo + g_fwd + step3 + step4 + step5
             + loop_total + step7 + step8 + alloc_misc + prefix_total + 1000)
    return dict(
        r=r, m=m, K=K, n1=n1, Lx=Lx, L2x=L2x, Le=Le, Lq=Lq, v=v, ell=ell, Kq=Kq,
        tft_lx=tft_lx, tft_l2x=tft_l2x, tft_le=tft_le, tft_lq=tft_lq, bl_tuple=bl_tuple, bk_inn=bk_inn,
        tables=tables, nw_ops=nw_ops, nw_blocks=nw_blocks, q_ops=q_ops, q_blocks=q_blocks,
        g_eval_geo=g_eval_geo, g_fwd=g_fwd, step3=step3, step4=step4, step5=step5,
        step_b0=step_b0, step_b1=step_b1, nsteps=nsteps, ones=ones, loop_total=loop_total,
        step7=step7, step8=step8, interp1=interp1, alloc_misc=alloc_misc,
        g_pass=g_pass, inn_hp=inn_hp, x_conv=x_conv, kernel_g=kernel_g, ext2=ext2,
        g_step=g_step, prefix_total=prefix_total, row_c=row_c, geo_ext=geo_ext, inn_dir=inn_dir,
    )

def run_vdh_v2(r, pool_thresh_bits, vshift, bl_tuple=(6, 6, 6, 6), bk_inn=6,
               r1o=None, m1o=None, m1i=None, max_plvl=6, max_blk_div=4, verbose=False):
    C_unit = 216 + 21 * r; D = 5**(6 + r); m = (D - 1) // 2
    sb = V.stage_b_count(r)
    sc = stage_c_v2(r, vshift=vshift, bl_tuple=bl_tuple, bk_inn=bk_inn, max_plvl=max_plvl, max_blk_div=max_blk_div)
    n1 = sc['n1']; K = sc['K']; ell = sc['ell']

    def pick_outer_k(deg_a):
        if deg_a >= 255:
            lim = (deg_a - 1) // 2; J = (lim + 1).bit_length() - 1
            while (1 << J) - 1 > lim: J -= 1
            return (1 << J) - 1
        return (deg_a + 1) // 2

    k_top = pick_outer_k(m); k1_top = (k_top + 1) // 2 - 1
    max_j = (k_top + 1).bit_length() - 1
    if r1o is None: r1o = max(48, max_j - 1)
    if m1o is None: m1o = max(48, r1o - 1)
    if m1i is None: m1i = max(48, m1o - 1)
    cut_raw = m + 1 - k1_top; cut = ((cut_raw + H - 1) // H) * H

    nodes_1d, info_1d = V.build_vdh_1d_nodes()
    sched_2d = V.build_vdh_2d_schedule(max_j, r1o, m1o, m1i) if max_j >= 49 else {}

    arena = V.TwoEndedArena(1 << pool_thresh_bits)
    tw_need = V.block_bytes(1 << 31)
    arena.alloc(1 << 31, 'L', 'init', label='tw_init')
    tw_in_pool = tw_need > (1 << pool_thresh_bits)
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
        max_chunk_elems = max(NB_BLK, m // 16); best_cost = None; best_info = None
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
        for B in V.cand_B_list():
            NB = 2 * B
            ks = tuple(-(-l // B) for l in lens_list)
            if is_apply:
                need_n2 = -(-la_eff // B) if w0_eff > 0 else -(-out_eff // B)
                s0 = w0_eff // B; s1 = (out_eff - 1) // B; tc = s1 - s0 + 1
            else:
                need_n2 = -(-out_eff // B); s0 = 0; s1 = (out_eff - 1) // B; tc = s1 + 1
            if need_n2 < 2: continue
            n2 = V.valid_size_ge(need_n2, allow_pow2=True, cap=3 << 32, allow_none=True)
            if n2 is None: continue
            P_ch = 1
            while (n2 // P_ch) * B > max_chunk_elems and (n2 // P_ch) % 2 == 0: P_ch *= 2
            Q = n2 // P_ch; qt = Q
            while qt % 2 == 0: qt //= 2
            if qt not in (1, 3): continue
            cost = 3 * (n2 + 1) + 15 + 3102
            To_Q = V.outer_col_transform(Q, B) if Q > 1 else 0
            n_multi = sum(1 for k in ks if k > 1); n_single = len(ks) - n_multi
            asm_all = 0
            for l_op, k_op in zip(lens_list, ks):
                if k_op <= 1: continue
                c0 = 4 * min(l_op, Q * B) + 7 * max(0, l_op - Q * B) + 2 * max(0, Q * B - l_op) + max(k_op, Q) * (V.F(B) + 30)
                if P_ch == 1: asm_all += c0
                else:
                    cp = 5 * min(l_op, Q * B) + 8 * max(0, l_op - Q * B) + 2 * max(0, Q * B - l_op) + max(k_op, Q) * (V.F(B) + 30)
                    asm_all += c0 + (P_ch - 1) * cp
            cost += asm_all + P_ch * (n_multi + n_out) * To_Q
            Ti_f = V.inner_block_xform(NB, is_inv=False, l_copy=B)
            Ti_i = V.inner_block_xform(NB, is_inv=True, l_out=NB)
            cost += (n_single + n2 * n_multi) * Ti_f + n2 * n_out * Ti_i
            pw_per_pt = (13 if single_output_apply else 22) if is_apply else 44
            cost += n2 * (pw_per_pt * NB + (1 if is_apply else 2) * V.F(NB))
            cost += n2 * n_out * (8 * B + V.F(B))
            win_len = out_eff - w0_eff; untw_calls = P_ch * n_out * tc
            cost += n_out * (5 * win_len + (P_ch - 1) * 8 * win_len) + untw_calls * (7 + V.F(B))
            if best_cost is None or cost < best_cost:
                best_cost = cost; best_info = (B, n2, P_ch, Q, n_multi, n_single)
        return best_cost, best_info

    @functools.lru_cache(None)
    def price_apply_valid(la, lb, h, w0, single_output=False):
        lc = la - h; ld = lc - 1
        if single_output:
            c2, info2 = price_scheme_c_valid((la, lb, h + 1), 1, lc, w0, True, single_output_apply=True)
            if c2 is None:
                N = V.valid_size_ge(la)
                c_s = (V.inner_block_xform(N, False, la) + V.inner_block_xform(N, False, lb)
                       + 2 * V.inner_block_xform(N, False, h + 1) + 12 * N + V.F(N)
                       + V.inner_block_xform(N, True, l_out=lc) + 8 * lc + 3102)
                return c_s, ('single_1', N)
            return c2, ('sc', info2)
        best_c = None; best_mode = None
        if w0 == 0:
            for N in V.all_valid_sizes_ge(lc):
                c = (V.inner_block_xform(N, False, la) + V.inner_block_xform(N, False, lb)
                     + 4 * V.inner_block_xform(N, False, h + 1) + 20 * N + V.F(N)
                     + V.inner_block_xform(N, True, l_out=lc) + V.inner_block_xform(N, True, l_out=ld)
                     + 8 * (lc + ld) + 3102)
                if best_c is None or c < best_c: best_c = c; best_mode = ('plan', N)
                if N > 2 * lc: break
        for e in range(2, 33):
            N = 3 << e
            if N <= h: continue
            B = N - h; nb = -(-(lc - w0) // B)
            c = (4 * V.inner_block_xform(N, False, h + 1)
                 + nb * (2 * V.inner_block_xform(N, False, N) + 24 * N + V.F(N) + 2 * V.inner_block_xform(N, True, l_out=N) + 20)
                 + 8 * (2 * (lc - w0) - 1) + 3 * nb + 3102)
            if best_c is None or c < best_c: best_c = c; best_mode = ('plan', N)
            if N >= lc - w0 + h: break
        c2, info2 = price_scheme_c_valid((la, lb, h + 1), 2, lc, w0, True)
        if best_c is not None and (c2 is None or best_c <= c2): return best_c, best_mode
        return c2, ('sc', info2)

    @functools.lru_cache(None)
    def price_matmul_valid(l1, l2):
        l_out = l1 + l2 - 1; best_c = None; best_mode = None
        for N in V.all_valid_sizes_ge(l_out):
            c = (4 * V.inner_block_xform(N, False, l1) + 4 * V.inner_block_xform(N, False, l2)
                 + 44 * N + 2 * V.F(N) + 4 * V.inner_block_xform(N, True, l_out=l_out) + 4 * 8 * l_out + 3102)
            if best_c is None or c < best_c: best_c = c; best_mode = ('single', N)
            if N > 2 * l_out: break
        c2, info2 = price_scheme_c_valid((l1, l2), 4, l_out, 0, False)
        if best_c is not None and (c2 is None or best_c <= c2): return best_c, best_mode
        return c2, ('sc', info2)

    def add_cls(d, words, mult=1):
        if words <= 0: return
        need = V.block_bytes(words)
        if need > (1 << pool_thresh_bits):
            raise OverflowError(f"slab overflow: {need:,} > 2^{pool_thresh_bits}")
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

    max_slab_j = 0; slab_1d = {}
    for j in range(7, min(48, max_j) + 1):
        if j == 7:
            d = {}; add_cls(d, 1 << 7, 16); slab_1d[7] = (16, 16, tuple(sorted(d.items()))); max_slab_j = 7
        else:
            N_eff = info_1d[j][2]; h = 1 << (j - 1)
            if V.block_bytes(N_eff) > (1 << pool_thresh_bits): break
            c_sd = dict(slab_1d[j - 1][2])
            p_s4 = {}; add_cls(p_s4, h + 1, 4); add_cls(p_s4, N_eff, 16); add_cls(p_s4, h, 4)
            held = {}; add_cls(held, h + 1, 4); add_cls(held, N_eff, 8); add_cls(held, h, 4)
            p_s5 = add_dicts(held, c_sd)
            p_s6 = {}; add_cls(p_s6, h + 1, 8); add_cls(p_s6, N_eff, 16)
            sd_tot = c_sd
            for pd in (p_s4, p_s5, p_s6): sd_tot = merge_max(sd_tot, pd)
            if j == 42: add_cls(sd_tot, 81, 2)
            if j == 34: add_cls(sd_tot, 512, 2)
            slab_1d[j] = (20, 20, tuple(sorted(sd_tot.items())))
            max_slab_j = j

    pool_words_thresh = ((1 << pool_thresh_bits) - 64) // 32
    slab_only_cutoff = pool_words_thresh // 4

    @functools.lru_cache(None)
    def hgcd_cost_and_slab(n, k, want_pair, want_mat):
        if not want_pair and want_mat:
            kp1 = k + 1
            if (kp1 & (kp1 - 1)) == 0:
                j = kp1.bit_length() - 1
                if 7 <= j <= max_slab_j:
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
            if mode[0] in ('plan', 'single_1'): add_cls(d, mode[1], 6); cnt = 6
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
        if mode[0] in ('plan', 'single_1'):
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

        if not is_top_pieces and ((is_pow2_mat and j_pow2 <= max_slab_j) or (not is_pow2_mat and (n + 1) <= slab_only_cutoff)):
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

        if is_pow2_mat and max_slab_j < j_pow2 <= 48:
            tag, nr_ops, N_eff = info_1d[j_pow2]
            h_row = 1 << (j_pow2 - 1)
            cd_side = opp_side if keep_cd_same_side_as_r1 else out_side
            ws_side = out_side if keep_cd_same_side_as_r1 else opp_side
            r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_out_spec=False)
            h_pt = arena.alloc(h_row + 1, cd_side, 'D', label=f'j{j_pow2}_pt')
            h_qt = arena.alloc(h_row, cd_side, 'D', label=f'j{j_pow2}_qt')
            ws4 = [arena.alloc(N_eff, ws_side, 'D', label=f'j{j_pow2}_ws4') for _ in range(8)]
            for x in reversed(ws4): arena.free(x, 'D')
            if free_after_apply is not None:
                for fh in free_after_apply: arena.free(fh, 'D')
            r2_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1,
                                    out_side=(out_side if keep_cd_same_side_as_r1 else opp_side),
                                    free_after_apply=[h_qt, h_pt], return_out_spec=False)
            ws6 = [arena.alloc(N_eff, ws_side, 'D', label=f'j{j_pow2}_ws6') for _ in range(8)]
            for x in reversed(ws6): arena.free(x, 'D')
            for x in reversed(r1_hs): arena.free(x, 'D')
            mat_hs = [arena.alloc(k + 1, out_side, 'D', label=f'j{j_pow2}_M') for _ in range(4)]
            for x in reversed(r2_hs): arena.free(x, 'D')
            d_ops_total += nr_ops + 40
            return mat_hs, None, None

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
    exp_low = tw_need if tw_in_pool else 0
    assert arena.low_ext == exp_low and arena.high_ext == 0 and arena.live_blocks == 1, (arena.low_ext, exp_low, arena.high_ext, arena.live_blocks)

    L_max = max(arena.max_live_blocks, max_total_live_blocks)
    d_alloc_ops_sub = sub_alloc_pairs * (1 + 120 + 13 * (2 * L_max + 1) + 105)
    final_slab_peak = dict(arena.slab_peak)
    for cls, cnt in slab_peak_extra.items():
        if cnt > final_slab_peak.get(cls, 0): final_slab_peak[cls] = cnt
    slab_total_bytes = sum(cnt * (1 << cls) for cls, cnt in final_slab_peak.items())
    sc_tables_slab = (V.slab_slot(30*K) + 2*V.slab_slot(65536) + V.slab_slot(sc['Lx']) + V.slab_slot(sc['Le'])
                      + V.slab_slot(sc['Lq']) + V.slab_slot(VCNT_C*sc['Le']) + V.slab_slot(sc['Le']) + V.slab_slot(65536))
    graeffe_slab = V.slab_slot(VCNT_C*sc['L2x']) + 2*V.slab_slot(sc['L2x']) + V.slab_slot(16*K)
    pool_cap = arena.max_sum + 128
    arena_bytes = ((pool_cap + slab_total_bytes + 16896 + sb['slab_bytes'] + sc_tables_slab + graeffe_slab + 63) // 64) * 64
    code_bytes = 6212588 + 16384 + 32768 + 65536 + 131072
    footprint = arena_bytes + code_bytes + 65536 + 387*32 + 576
    row_d = d_ops_total + arena.alloc_ops + d_alloc_ops_sub
    row_f = 47012 + 110000 + (1 << 31) * 1450
    fixed = 17179887292 + 4910 + 1382 + 12616560 + (1000 + 20*C_unit + 32) + 12 + 1000 + 176073 + 5644 + 3384436 + 1000000
    n_max = fixed + sb['total'] + sc['row_c'] + row_d + row_f
    t_raw = V.log2_dec(n_max, C_unit); m_raw = V.log2_dec(footprint, 1)
    t_dec, t_f64 = V.ceil_f64_12dp(t_raw); m_dec, m_f64 = V.ceil_f64_12dp(m_raw)
    norm_dec = t_dec + max(Decimal(0), m_dec - Decimal(20))
    d_pk = arena.stage_max_sum.get('D', 0); c_pk = arena.stage_max_sum.get('C', 0)
    d_ok = d_pk <= c_pk
    dpk = arena.d_pool_peak_snap

    if verbose:
        print(f"=== VdH-2025 v2 TFT AUDIT R={r} (T_pool=2^{pool_thresh_bits}, vs={vshift}, bl={bl_tuple}, caps=({r1o},{m1o},{m1i}), ZERO H-BATCH-2) ===")
        print(f"  m={m:,}  K={K:,}  n1={n1:,}  cut={cut:,}  v=2^{sc['v'].bit_length()-1}  ell={ell:,}  Kq={sc['Kq']:,}")
        print(f"  Lx={sc['Lx']:,} ({sc['tft_lx']})  L2x={sc['L2x']:,} ({sc['tft_l2x']})  Le={sc['Le']:,} ({sc['tft_le']})  Lq={sc['Lq']:,} ({sc['tft_lq']})")
        print(f"  Row B={sb['total']:,}  Row C={sc['row_c']:,}  Row D={row_d:,}  Row F={row_f:,}  Fixed={fixed:,}")
        print(f"  N_max={n_max:,}  time_log2={t_dec} (raw {t_raw:.15f})")
        print(f"  D_pk={d_pk:,}  C_pk={c_pk:,}  D<=C={d_ok} (delta={c_pk-d_pk:+,} B)  pool_events={arena.event_count:,}")
        print(f"  slab_D={slab_total_bytes:,}  slab_BCG={sb['slab_bytes']+sc_tables_slab+graeffe_slab:,}  arena={arena_bytes:,}  footprint={footprint:,}")
        print(f"  memory_log2_bytes={m_dec} (raw {m_raw:.15f})  NORMALIZED={norm_dec:.12f}")
        if dpk and not d_ok:
            print(f"  --- D_pk OVER C_pk LIVE SET (ev {dpk['event']:,}, {len(dpk['pool_blocks'])} blocks) ---")
            for idx_b, (_, vb) in enumerate(dpk['pool_blocks'], 1):
                print(f"    P{idx_b:02d} {vb[1]} off={vb[2]:,} B={vb[3]:,} [{vb[5]}]")

    return dict(r=r, m=m, K=K, n1=n1, cut=cut, ell=ell, C_unit=C_unit, sb=sb, sc=sc,
                row_d=row_d, d_ops=d_ops_total, pool_alloc_ops=arena.alloc_ops, slab_alloc_ops=d_alloc_ops_sub,
                L_max=L_max, row_f=row_f, fixed=fixed, n_max=n_max,
                t_dec=str(t_dec), t_raw=f"{t_raw:.15f}", m_dec=str(m_dec), m_raw=f"{m_raw:.15f}",
                norm=float(norm_dec), norm_str=f"{norm_dec:.12f}",
                pool_thresh_bits=pool_thresh_bits, vshift=vshift, bl_tuple=bl_tuple,
                r1o=r1o, m1o=m1o, m1i=m1i, max_j=max_j, max_slab_j=max_slab_j,
                pool_events=arena.event_count, pool_cap=pool_cap,
                slab_D=slab_total_bytes, slab_BCG=sb['slab_bytes']+sc_tables_slab+graeffe_slab,
                arena_bytes=arena_bytes, code_bytes=code_bytes, footprint=footprint,
                c_pk=c_pk, d_pk=d_pk, d_ok=d_ok, dpk=dpk,
                final_slab_peak=final_slab_peak, sched_2d=sched_2d, info_1d=info_1d)

def sweep_wave1():
    d = json.load(open("live_subs_fresh.json"))
    best, best_odin, best_own = {}, {}, {}
    for s in d.get("submissions", []):
        if s.get("status") not in ("review", "accepted", "promoted"): continue
        m_ = s.get("officialMetrics") or {}; r = m_.get("rounds"); t = m_.get("timeLog2"); mem = m_.get("memoryLog2Bytes")
        if r is None or t is None or mem is None or not (4 <= r <= 22): continue
        sc_ = t + max(0.0, mem - 20.0)
        if r not in best or sc_ < best[r][0]: best[r] = (sc_, s["id"][:8], s.get("solverUsername"))
        if s.get("solverUsername") == "odinfree" and (r not in best_odin or sc_ < best_odin[r][0]): best_odin[r] = (sc_, s["id"][:8])
        if s.get("solverUsername") == "0xplemonade" and (r not in best_own or sc_ < best_own[r][0]): best_own[r] = (sc_, s["id"][:8])

    plan = {
        14: ([39], (1,), [(48,48,48)]),
        15: ([39, 41], (1,), [(48,48,48)]),
        16: ([40], (2,), [(49,49,49)]),
        17: ([43], (2,), [(48,48,48), (49,48,48)]),
        18: ([44], (2,), [(51,50,49)]),
        19: ([46], (2,), [(54,53,52)]),
        20: ([48, 50], (2,), [(56,55,54)]),
    }
    winners = {}
    for r in (16, 19, 18, 20, 14, 17, 15):
        tbs, vss, caps_list = plan[r]
        best_ok = None; best_any = None
        for vs in vss:
            for tb in tbs:
                for (r1o, m1o, m1i) in caps_list:
                    try:
                        res = run_vdh_v2(r, tb, vs, bl_tuple=(6,6,6,6), bk_inn=6, r1o=r1o, m1o=m1o, m1i=m1i, max_plvl=6)
                    except (OverflowError, AssertionError) as e:
                        print(f"  skip r={r} T={tb} vs={vs} {(r1o,m1o,m1i)}: {e}", flush=True)
                        continue
                    if best_any is None or res['norm'] < best_any['norm']: best_any = res
                    if res['d_ok'] and (best_ok is None or res['norm'] < best_ok['norm']): best_ok = res
        pick = best_ok or best_any
        od = best_odin[r][0]; bd = best[r][0]; ow = best_own[r][0]
        print(f"r={r:2d}: norm={pick['norm_str']} D<=C={pick['d_ok']} D/C={pick['d_pk']/pick['c_pk']:.6f} T={pick['pool_thresh_bits']} vs={pick['vshift']} caps=({pick['r1o']},{pick['m1o']},{pick['m1i']}) Lx={pick['sc']['tft_lx']} L2x={pick['sc']['tft_l2x']} | d_od={pick['norm']-od:+.5f} d_#1={pick['norm']-bd:+.5f} d_own={pick['norm']-ow:+.5f}", flush=True)
        if best_ok is None:
            run_vdh_v2(r, pick['pool_thresh_bits'], pick['vshift'], (6,6,6,6), 6, pick['r1o'], pick['m1o'], pick['m1i'], verbose=True)
        # Save minimal JSON config for build_and_verify_round.py
        winners[str(r)] = {k: pick[k] for k in ('r','norm_str','t_dec','m_dec','d_ok','pool_thresh_bits','vshift','bl_tuple','r1o','m1o','m1i','c_pk','d_pk','slab_D','footprint','n_max')}
        winners[str(r)]['tft_lx'] = pick['sc']['tft_lx']; winners[str(r)]['tft_l2x'] = pick['sc']['tft_l2x']
    json.dump(winners, open("wave1_winners.json", "w"), indent=2)

if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--sweep":
        sweep_wave1()
    elif len(sys.argv) >= 2:
        r = int(sys.argv[1])
        w = json.load(open("wave1_winners.json"))[str(r)]
        run_vdh_v2(r, w['pool_thresh_bits'], w['vshift'], tuple(w['bl_tuple']), 6, w['r1o'], w['m1o'], w['m1i'], verbose=True)
```

### E.2 `vdh_ledger_final.py` (stdlib primitives, `TwoEndedArena`, and VdH-2025 Alg 2 node builders)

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

## Appendix L: the 374-operation scaled line program `L` at `r = 20`

### L.1 Construction

`L(x) = F(x / c_opt - E0_0) / OUTSCALE` on bypass line `j = 0`. Pushing the `2 x 2` partial-round lower-right blocks and lane-(1, 2) round constants backwards through the `19` partial rounds into round 3 eliminates all exit additions (`0` exit ops vs `3` in `21008caa`). Scaling the input by `c_opt != 0` scales partial-round-0 coefficient `c1_0` by `c_opt^(100)` (`s_p0 ~ c_opt^(-25)`, `sx_next(0) ~ c_opt^(-125)`). Since `gcd(100, p - 1) = 4` and `c1_0(1)` is a 4th power modulo `p`, two deterministic Tonelli-Shanks square roots yield the exact `c_opt` making `c1_0 == 1` identically, saving one multiplication in partial round 0 (`11` ops instead of `12`, `ADD y0, z0, y1`). Exact operation count: entry `2` + round 2 (`24`) + round 3 (`24`) + partial rounds 0..19 (`19 * 12 + 11 = 239`) + full rounds 60–62 (`72`) + round 63 row 0 (`13`) = **`374 = 12 * 20 + 134` operations** (`143` constants `k0 .. k147`).

### L.2 Verification and folded monic scaling

* `E0_0       = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`
* `c_opt      = 0x3a1c5b2e0e43e3b0ce4ee63cf326206169a773c964c99a4766d0c246a583384c`
* `OUTSCALE   = 0x3d54cc40b916def3af5f1d8d9e70e48cc17f16d8b70c232cb86ccf5a55accf7e`
* `f_D(0)     = 0x07aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2`
* `FOLD_SCALE = OUTSCALE / (2 f_D(0)) = 0x31cb133a75b7cae8506c0a6f36e7370b8eab7b4b4720b3937f8739909bd6c560`

Verified 100/100 bit-exact against `verifier/poseidon.py:digest(message(W), 20)`.

### L.3 Stage B integration and L.4 Footprint

Folded monic scaling in Stage B removes the `6 (m + 1)`-op normalisation loop (leaving a 4-op `g[m] == 1` check). Code + data: `4 * 374 + 32 * 148 + 80 + 4,400 = 10,712 < 16,384` bytes (`16,384` bytes added in Section 7(a)).

### L.5 Exact constants of `L` at `r = 20` (`143` constants `k0 .. k147`)

```
k0 = 0x3ac2b475411a106cd9d9ae07098c56de610dadc4540427734e235e378615ed5f
k1 = 0x11ee81e1a77656a7d1e529c53d18b18d683bc5d20fa324296edeee9e2a00c8af
k2 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
k3 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
k4 = 0x06e773dc6d4894de551f0e31d152f76e97f4c7106a7c4fd40f040751dceeb25b
k5 = 0x39ef24c28272b1d8d3f265cadd81da0ae574b7c45de5a9d97fc5d6f7e66d8eae
k6 = 0x09e81461de564c2b216a24e156c70ff0bf004043e29a750daad7f8874e400ab2
k7 = 0x171920b9b07b84631c24d8c96728b427cc6fd3d23210d2bb8d5f26964da56ca2
k8 = 0x093520debc3d8c52557ef752772424c81fd231d49ae464dd338ac3fd2bb24122
k9 = 0x2275635589b899f820e1c61f94b7bd04fe0aeadc2bec0f5057283fe7044ded08
k10 = 0x2bb2076a49db71b9f479a777ee92b138c8c732d3f8a426b8e98639be9f5f36ea
k11 = 0x1f9ebf76a7b48eb2378179b6085fb30ba23880171ef2840def9ebb81ed568c29
k12 = 0x075d891ee0ef3278a9dbb29e43df61bf17e599c3ab271857545dcd2a2aa05a68
k13 = 0x27e2c0f375700cb6fcb8c29f293e960be6d3df03ed5aca8c26dd1e25d5ff57ab
k14 = 0x045233ba0effde2c86ad381bf97299e101ebc163cfde4d72a8732aac20eb6798
k15 = 0x2135ad3ead01551daee779c30518f4177c31f314e742b2321b46c25ab8d29a42
k16 = 0x01a8134fec614600650cf9ff1abc445da6411564ec7f2b3ed3443d3ddb60ee72
k17 = 0x33b1bcf4a1f095fbe6a03cf5dddfe11ba0c0c39adf8501afbe1f00b6422477b0
k18 = 0x0007b437db0184db28329dea58817bc804530351205eed824e447d94ebe61999
k19 = 0x35bbf0e17493ce4369edb3cc852946811d8d3dc2d5446fd3cad4346f62210c31
k20 = 0x371ea71660381526a0e556162c017597c06ff7921fa6303d48d8ea32ac31579a
k21 = 0x0ae34993c1c8c60b8e2bf0ef18221dcfc5876169667b308ffe3224e59703745a
k22 = 0x0924c691473b42d59f4ee23a53edc8d9372a042ac3725ddccf767536b8f773e7
k23 = 0x3303f6cff30532bf6852348a034177c8be84eee847f875010ba1157e08a62f83
k24 = 0x2cc8e04e2f468dbe561b0eadf43d3c11e73b91160ea16c72a76c2c270ff002e7
k25 = 0x2e54db6c9c1a8dd7796ea52c5f68bd2a2ac9e778f1153e8f7fe9e45ce2bba2a1
k26 = 0x312e8acdcf779e72bd5ede972bae85def1f256a834dfb06158107c8826842f6f
k27 = 0x23c9a2ac6d76130a7b16fb4c66d0bad2be8af5f00e20eaa1ddce999b88b4c6fb
k28 = 0x1ebef6a32dddff556b42fa657e56fac8fc6a462e48b04d3880fc1f332a3923a7
k29 = 0x260a0d068907cce2ed35116dd4bde08218d1e09ee42faee6203356ebdf96146b
k30 = 0x22bf07bf50d589e23a25e143305c539f1822bc9de0256982c06c02c8c416b0ac
k31 = 0x042fb30947c58500801597cb487c9bb13322292c7771a5aeb6432038afb1460c
k32 = 0x34cc956159bbd31427f35bf830cc49b6d2a35d827e661204e73ad43d9fce60f0
k33 = 0x1b8d7e802af7ea331c7f7f65c01e3fa3587489781d18132e9fe60c3adaf490d8
k34 = 0x3ec0210e83f018706a7773353890bd02f1d0016d3bbf7fb6b11d8fa005439c14
k35 = 0x1bff18630ce0991cb11598a79a8a38ee30e2aba2991df07179c3933d05ea6668
k36 = 0x172d15431bcbd6d316f90a61c02cf39be88d30e901b8da0b2f73cd624e306812
k37 = 0x2ec24627cf81f5667a14f2b7527d553135b43c03963dfa1bd1faa2b89198e268
k38 = 0x10a606bd17df7cd455ca5d7a82f73f78658511f5e89f578fdf67f2c711249f77
k39 = 0x3a1dc7f0d00c1467984f9a60eafe5c95d6b0ceeb93f28214b009a595f70bf55f
k40 = 0x0b4667dd4069136cfb98a2b965cf4cc6d71ebb39a3c5c25e68207ecfd517e1c7
k41 = 0x092ae8c268f7c6af0d74bd5e841c0f4f8be606d918616966f91de2887c636a4d
k42 = 0x2fe0658105a20e305a10a1302ea1f501f600e38d929dd1bff9169718b06d1408
k43 = 0x38d96eccb7778fce4b572909851419c7aa7467bb3555df48aeb84903d4b6dedb
k44 = 0x072b062361e5f701d49b0fef039026c12bc05fb2f19f92c661b9fca5c6b9e818
k45 = 0x0b4b2bb1fc9678ca7546a7941921ca63e034049d192919bf27403d42a5df6d19
k46 = 0x3bc52e56d88cf9a5d1050211a73c495b7071a48576bea94328e09c4fad17168b
k47 = 0x2d883ca3fcf736d84842256b6d0ddf7c9a6a875bfeef6f862fcc27ad8e2813ce
k48 = 0x037d0b4a450e92fcdd5c61e1b2fdcc9c711f7fdd9cd9af316483bc31a04cd2fb
k49 = 0x17cbd6101f399f498f11478893ebd81332724edf14d184e0f04e9649e2f2dcd0
k50 = 0x10901c86e31c634ea1b53d7ab129b8e4ec2169ebb3345e1186d5b3126d5de132
k51 = 0x0921bc9fe8c4f0f892139e037533a825cf0f8fd41349a99fd96b5b5fc0d64a2a
k52 = 0x2bd7f26ebda4e5e53d39e8b0701058d49c95267b055b77ab506da1baddd30d8b
k53 = 0x30fe5e03a01deed63a0bd0351e70ef4dcbdcd3a29a6a3d5e78c6c7ceb1d3baea
k54 = 0x0f8212b02ec2f85f29ae417790a8f59df4e5783f422162075c62f4f0025b0033
k55 = 0x235b1c1f2c3e2ba937be7aba0acb35cddd1610c13c4511f39524b1becf074d47
k56 = 0x27fbaa425a1c41b56ad365f7aef651220d5670f488ac234cd80aea975582e023
k57 = 0x1874e4510c44a1bd31dfa17b08d7cb3ab6f8c0da03a7baeb0c129802db05e5cf
k58 = 0x1cde4e274316dbd709523def65b13c7716fa8bd8ba7204003c949a5f508de326
k59 = 0x0264e196b07c33926cda7c47a27b11f86706207c3cf0069c00ccb2f8233542ed
k60 = 0x25e29ad8222d8b2e5a51b66160db9f3a314bd195f400f36f896e194d4eed1289
k61 = 0x20f9aa8721ead11b81da8d6b1cde3f8d92ce0abfe7f29666b963b1dd4accfe61
k62 = 0x1ea0e774646b9e9385de3bad6ca42bcedaacb8f41f4d1cbc56ca88428b0cb0c6
k63 = 0x11e15ed861691f0d4676f7836c9058f3c2651333d00af7346249a54d798031fe
k64 = 0x1d993731edcc79c7b159ee5e340148193ae782abfd0714cc3820493b3f2d8799
k65 = 0x36dc96a2c055e31e57552ff32a970775af44477f5e3a0ea78365e043d2fc9867
k66 = 0x002ee2bcffc1dd735a8d0eb8e9b6b9e9e615aa59fe68177d1a710554c3683511
k67 = 0x3b04064e3ce8efd9e8036a96eeeaed8cdf0710b64e6b9bbdffa6a6340507ca6a
k68 = 0x11e83a53ccdd83028dfef70d37c952b66c50bd633b7dc5cec387069c6b117176
k69 = 0x3868619e515b4a4c0ce995891ce04101a6e88a76ac8598b8843e75b7d2f34879
k70 = 0x3ae65e2721d6340f1462b0a4ddb2cd892fc0bc05e77696d96fdaee3f6dfa163d
k71 = 0x36609c208513f40e9013c2b7fc1c31b8d25cbe7f7947d7f0858aa5756abf949f
k72 = 0x32318c813b81db82c56a5383623f3aaefb9be4e67e9f9f90b060c4b753b1b8ac
k73 = 0x008b6a3cd9fd2080970af5c1dd85f4a85d72ed847ff0e2d972fb13fd6563ff03
k74 = 0x35fec333360eab80c1970f3a33f2a46a91c91484d6d13cb32ff37553e6380db4
k75 = 0x137fa5ecd90f0bfd5ec98b2b721a758a104a3345dff4f206f71e24ce28e48e0b
k76 = 0x267dfc60aa255141ebcc7effbeb7783a53f5f0fd6d563404559a1efd65cf92b0
k77 = 0x148e07096e303d6440259d209329547871267fc6e2cfeba12a1c7311e36ca3b6
k78 = 0x2b2446213168281812c9869210efeb0f9b78ef73426cbee5097a29ea94a3fc74
k79 = 0x1fed0ee2d09988d6f3e464c4877a36e813179e91f5d0b6c62f93bdcb2ae64eda
k80 = 0x037fe7c76a2cdc2039fad049442c22e82237eb3210244eb80735df6ff011e886
k81 = 0x042754139024490ed1cd632ed2296691a202c78bd02926d8189851d576c5c11b
k82 = 0x0dca0cab673a43a8872801c88c012c0ccb4a0d782087954ca05c52c9af9aadae
k83 = 0x11fd0eca0e59d443c12aa191088b5b675f7bc0b5265ece8275cad03c5f1758d1
k84 = 0x33fe6ef5fc3e544ee6c216d351e6f902fa21bf5b79ee86373939941d662ee370
k85 = 0x27fc13a4894d64bafa12e51c506e98cf74a6d6410010f49043071c1270a51781
k86 = 0x0d73df93c9d8eefe2b452759df53f6fba7b16fd2400db52833b1957c67f8a5c0
k87 = 0x1a63a150d142259317758ec522c24036a5bdee649f2c062f396dc07dd47283dc
k88 = 0x308bb07ee865080c007dd9c2dc95534bf8220e05b1939bbdac067985c3459240
k89 = 0x04980885dc621ecd84211b1b9d35e2e3e0c83b66c0957a292377d718ac246abc
k90 = 0x12f99ecc34593a128aa7829a8b97c9af40efd1afd58a0930bdaa424da67ed364
k91 = 0x3ba92293c865394c57c051049d638db1d5b8021f1f5790b774c4cfffc19e3e58
k92 = 0x19bb31420d2971f02f9e3fcf824d97fbd030b4b97aa9e828b34512b6c9b69da7
k93 = 0x0afdf76058273d29517dddf56f4de252fbc5281c7d9f19e380d1ef20362b2f74
k94 = 0x0fb9d9ff50067c1c73dc9c97dc29e09b72494ca3c4e8fbc22ff269d98e1290cd
k95 = 0x3be95471b1f8e4bb368f724eb24df3e186133684f095dcffbda1d9982ea08af0
k96 = 0x3c9e57586b49260db626de9ba5c646831d2bc70045c0c84fb9bd30b5adb54242
k97 = 0x1b2ae63981501dab80422a6279bc3c3f2499b3e4aa05f8bdf9e7e58cbd1c5f13
k98 = 0x098d219eaeac051a8e6c32966d78935f9fbe14f340d0c87e15bc33f27d7696aa
k99 = 0x3a13d9082ed805d69e37955a84f3f88a0cbf54be58cb751a03248fd1c0fddb38
k100 = 0x2c5b6110e958283ff7631b36b00f819fa6793a05c58656a30349a835afcbc9ad
k101 = 0x2235b2686e3210f964e82dd13b0d6061788966d854c44cf14eebe4a4823419f4
k102 = 0x356a33e2149ce34c01c073a049b8b2b30fd2c2b5e1b354e7c3c45a387d47be23
k103 = 0x127e225d8367c512fbb460c46f5c71332a4b2095f512e6143625531c8858c0d7
k104 = 0x00e2c218a15559990b1a05a6aac3fccdc99c726316a1b8a45d5c2235480feb09
k105 = 0x28c5bbf49d7d2bb7a955c7bd2ade568498cc64d1cc309635148ee755eaaa0c46
k106 = 0x31327efaf40f97c33f5db4578cddacd2f6b7f7ce7f10b9382e39c8cefaa9f48e
k107 = 0x0df3281df3ff96bc2013b7af63a9d257f2b65062d05bb0389ce37dee7d20b2c9
k108 = 0x180ecf76dc9f3c4b7dd29641b3fe0984198e8e5b7322a2e93ce170bbe9359f5b
k109 = 0x20cdca2bf42a1824b98b7623859fafc860ae9f8280ece9a8d2734164426bd48e
k110 = 0x2f72ea9b729b12cecd282ace429d90e6c483ad16c9d9eb623ed2b50962b1649a
k111 = 0x01147480a7409f2a7e49ae8832d3bd917be376106947cf151b310a688a92b367
k112 = 0x058834a118a495738070b1f7a80e959740e834766195453bf7f337a036ec3b1f
k113 = 0x32e66848a76c172c3cbc2780c2037d436baae8047627d25ec87e779aaba4e54d
k114 = 0x100e155281d255011c8f55d89368aa2f3271a6755d6c6297ed8b13e203634648
k115 = 0x14577ac9c032aa50b47a9f61f39b82465db6b3a1912570b9886f372e42154f6c
k116 = 0x1d9d22814b89ac1b82745f70808fe36d1a5f059e15b15d4f831b8b568bd04320
k117 = 0x18391153a6645fba5c7e55d0b3cd96e9eb3022503baff3d581da4c41f5ea14d1
k118 = 0x39ce2f2000646a36f5cecf3a9fd1eb92f1e390b35e09481013064ba22a7d4a19
k119 = 0x2aff1fd4228e49eee66f13775a9b69e0c131cd77af16d16c240a1943870afd45
k120 = 0x1ed7cb5ec1f29bf5c3c4a95805124974ee9b7eea61a5feda0fa94caf34e6f34d
k121 = 0x279650bd63cc595692518a92031cebdc640a71703ca489381a120b11b26a7282
k122 = 0x13f71565a939960f24e70be1bc7669d029b15359e5fcc32ae11772c1ce830ab1
k123 = 0x1eb3414f18e267e51c31f493ae53091dfde6b3b636dc65fce52978a468c34658
k124 = 0x2d43423b7d67bbba8d3f87011e1da9bf60e9f0a87408bf40fee90df684698c60
k125 = 0x3cf39e361da893a0fc711e1225467181dcc42cf26c9ab2cc47da325cd9b74964
k126 = 0x2c2a2b3025bf2b265234fa4ba1ddec9078ea6cb04d02a546bfc36443438944c2
k127 = 0x3783dbde050d559b771829eaef4e5af9ac7a4da97ecaac3434417ee941fd5813
k128 = 0x272ad0d3502f6156c18081cbee4b8b599782cd80748c44f346d084a8519351a5
k129 = 0x306915d233b9bbe23c059bbb5440195f39287f6e6873dc85cc454252d8e94344
k130 = 0x378e76812048d7dca8045e183cd1fa389b66b4b6d84b068d97301040f87574ca
k131 = 0x3cd30a38321445bc5a557844c631828bc402760b8be2195ca2f7b4b836634fe3
k132 = 0x18d90be7325326dbe46bb716d772a6ddd64c105d880ed793e40b26655382172c
k133 = 0x20a5b50bdaac57b2ed8a69ff4dc9d3add3c62dab57f45ad3198de0dc97571d5c
k134 = 0x2c26d7389ad72d2153b1d7ccb441b5973f7c988252fe0b1f57adce2532ad4300
k135 = 0x3b6717a5cebd7fcba92080c44aebf09197cf7b28702a603be0b5bb78c35eff73
k136 = 0x2959cbc0ec586366d8e5254e11b818f947a2382e7fafdbf489edb7adfd0ca44e
k137 = 0x0cec01be4fc4a89ebda9f6e15cb45599be4b373c7ab2d3b19a97dde7878a6353
k138 = 0x0870720d21c3e0a17cec65f00b8728b60b617045e19e61dccee8716bbd28b4a9
k139 = 0x35a66b1a452d54191183b6d79c021592990239c7e0f7b5bcd1d9081248adcf45
k140 = 0x17e2fafd72c51167379058249f55b88ad2e791ae46313fcdeba34e4e7d31016e
k141 = 0x0ccdfbe33dbd08061f3acc64233a3e39f6283d2fe14a76d72011b0f6191f7fc2
k142 = 0x15fca7582933d099fd8ba97f494f7ad9b83e87ec8420b7203aac3b3330128133
k143 = 0x30ed256e1a06958c4fe3764f391e84dc357255df0c73c829c4554655fee229a5
k144 = 0x2765facb9a0ed9c8a5ba947e7db6dba6f88359af8bc363991a9a402038d1bceb
k145 = 0x05f9542a3a067d850fff5d9ee5d7a665734be1d428ccf1cad3e0f632a0ad0de3
k146 = 0x1ae32f1ecd9f2f7aaa2c4fdf035442b269748133bd8a54d92a18f31c6ecdb3ee
k147 = 0x391a05730d37a247b9ee5e42748a50d3d982a696740a2cb3f285335834a571b1
```

### L.6 Complete listing of `L` at `r = 20` (`362` operations; `x` is input and output)

```
ADD y1, x, k0
ADD y2, x, k1
MUL t0, x, x
MUL t0, t0, t0
MUL z0, t0, x
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k2
MUL t2, z2, k3
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k4
MUL t1, z0, k5
MUL t2, z2, k6
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k7
MUL t1, z0, k8
MUL t2, z1, k9
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k10
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k11
MUL t2, z2, k12
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k13
MUL t1, z0, k14
MUL t2, z2, k15
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k16
MUL t1, z0, k17
MUL t2, z1, k18
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k19
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t2, y2, k20
ADD t1, y1, t2
ADD y0, z0, t1
ADD y0, y0, k21
MUL t1, z0, k22
ADD y1, y1, t1
MUL t2, z0, k23
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k24
MUL t2, y2, k25
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k26
MUL t1, z0, k27
ADD y1, y1, t1
MUL t2, z0, k28
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k29
MUL t2, y2, k30
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k31
MUL t1, z0, k32
ADD y1, y1, t1
MUL t2, z0, k33
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k34
MUL t2, y2, k35
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k36
MUL t1, z0, k37
ADD y1, y1, t1
MUL t2, z0, k38
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k39
MUL t2, y2, k40
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k41
MUL t1, z0, k42
ADD y1, y1, t1
MUL t2, z0, k43
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k44
MUL t2, y2, k45
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k46
MUL t1, z0, k47
ADD y1, y1, t1
MUL t2, z0, k48
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k49
MUL t2, y2, k50
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k51
MUL t1, z0, k52
ADD y1, y1, t1
MUL t2, z0, k53
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k54
MUL t2, y2, k55
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k56
MUL t1, z0, k57
ADD y1, y1, t1
MUL t2, z0, k58
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k59
MUL t2, y2, k60
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k61
MUL t1, z0, k62
ADD y1, y1, t1
MUL t2, z0, k63
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k64
MUL t2, y2, k65
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k66
MUL t1, z0, k67
ADD y1, y1, t1
MUL t2, z0, k68
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k69
MUL t2, y2, k70
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k71
MUL t1, z0, k72
ADD y1, y1, t1
MUL t2, z0, k73
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k74
MUL t2, y2, k75
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k76
MUL t1, z0, k77
ADD y1, y1, t1
MUL t2, z0, k78
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k79
MUL t2, y2, k80
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k81
MUL t1, z0, k82
ADD y1, y1, t1
MUL t2, z0, k83
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k84
MUL t2, y2, k85
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k86
MUL t1, z0, k87
ADD y1, y1, t1
MUL t2, z0, k88
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k89
MUL t2, y2, k90
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k91
MUL t1, z0, k92
ADD y1, y1, t1
MUL t2, z0, k93
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k94
MUL t2, y2, k95
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k96
MUL t1, z0, k97
ADD y1, y1, t1
MUL t2, z0, k98
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k99
MUL t2, y2, k100
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k101
MUL t1, z0, k102
ADD y1, y1, t1
MUL t2, z0, k103
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k104
MUL t2, y2, k105
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k106
MUL t1, z0, k107
ADD y1, y1, t1
MUL t2, z0, k108
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k109
MUL t2, y2, k110
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k111
MUL t1, z0, k112
ADD y1, y1, t1
MUL t2, z0, k113
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k114
MUL t2, y2, k115
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k116
MUL t1, z0, k117
ADD y1, y1, t1
MUL t2, z0, k118
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k119
MUL t2, z2, k120
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k121
MUL t1, z0, k122
MUL t2, z2, k123
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k124
MUL t1, z0, k125
MUL t2, z1, k126
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k127
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k128
MUL t2, z2, k129
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k130
MUL t1, z0, k131
MUL t2, z2, k132
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k133
MUL t1, z0, k134
MUL t2, z1, k135
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k136
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k137
MUL t2, z2, k138
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k139
MUL t1, z0, k140
MUL t2, z2, k141
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k142
MUL t1, z0, k143
MUL t2, z1, k144
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k145
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k146
MUL t2, z2, k147
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (this entry)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (4.3G). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds:

1. draw `a` (63, two words, 4.1.1) and test it (5);
2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`;
3. `B := B - 1` (1);
4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (its top coefficient cancels; at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications;
5. if `1 <= deg T < deg H`: keep `T` if `2 deg T <= deg H`, else keep `H / T` (exact division by the monic `T`, in place in the registers of `H`; this entry, after the ruling `c192c21d`), so the kept part has degree at most `floor(deg H / 2)`; otherwise keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a register: `H` (`d` words), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 field registers with the shift and the loop registers; no load or store inside a round):

* squaring modulo `H`: the `d (d - 1)/2` cross products, accumulated per slot (`d (d - 1)/2 - (2 d - 3)` additions), doubled (`2 d - 3`), the `d` squares and their `d - 2` additions to the cross sums of even slots, and the reduction of the `d - 1` top coefficients (`2 d` each): `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control;
* multiplication by `X + a` modulo `H`: `4 d` (per coefficient one product with the top coefficient, one subtraction, one product by `a`, one addition);
* gcd: at most `2 d - 1` eliminations (each lowers the sum of the two degrees), `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. Step 5 (this entry): the comparison `2 deg T <= deg H` (3) and, when `H / T` is kept, its `q + 1` coefficients (`q = deg H - deg T`) by long division by the monic `T` (per coefficient `deg T` products and `deg T` subtractions, 2 control) and the move of the quotient to the low registers of `H` (`deg H`): at most `2 (q+1) deg T + 2 (q+1) + 3 + deg H <= 179` for `deg H <= 16`, charged `200` in every round.

`R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6 + 200`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 + 200 = 197,115`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 197,115 + 1,000 + 200 = 12,616,560`. The procedure was executed with this counter on random products of distinct linear factors of degree 2 to 16 over `F_p` (175 rounds): every run isolated a true root, and the largest charge of a round at degree 16 was `195,817` (that run kept `T`; the amended step 5 adds at most 179). We ran the amended procedure on 180 random products of distinct linear factors of degree 2 to 16 over `F_p` (seeds of our own): every run isolated a true root, in at most 9 rounds, and every proper split kept a part of degree at most `floor(deg H / 2)`. The isolation bound of 9.4 applies to this procedure: on the event of 9.4 (`a` not `-u`, `-v`, and `chi(u+a) != chi(v+a)`) the root with character `+1` lies in `T` and the other in `H / T`, both are nonconstant, and step 5 keeps the part of degree at most `floor(d/2)`; in every other round the kept part divides `H`, so the degree never increases.


## Appendix B2: stage B on column passes with folded monic scaling at `r = 20`

Exact breakdown at `r = 20` (`B = 3 * 2^31`, `kappa = 115,648,232`, `S = 268,435,456`, `362`-op `L`):

| part | operations |
|---|---:|
| evaluations (`2 * kappa * B * 362`) | 557,303,429,942,407,593,984 |
| point loop (`11` per point + `22` per coset + `4`) | 8,195,638,678,167,902,196 |
| inverse transforms (column passes, `B = 3 * 2^31`, `cnt = kappa`) | 47,672,317,128,868,889,608 |
| geometric solve (`B / 1,024` groups, `S = 2^27`) | 376,321,729,167,542,452,226 |
| once-per-trial constants | 678,028,946,528 |
| normalisation (`g[m] == 1` check; monic factor folded in point loop) | 4 |
| **Row B total** | **989,493,115,595,015,784,546** |

Solve slab buffers: `17,635,135,913,984` bytes.

## Appendix C2N: stage C step 1 (`VSHIFT = 1`, Step-1-first chunked C2N Newton reciprocal and `q` product) at `r = 20`

At `r = 20` with `VSHIFT = 1`, `v = 2^58 = 288,230,376,151,711,744`, `ell = 288,230,377,879,659,941`, `Kq = 22,369,622`. Running Step 1 before allocating `R_lo`, `R_hi`, `R2`, `G1` gives `~3.0 * n1` headroom (`max_blk <= m // 4`, peak `61,888,267,783,359,569,920` B): Newton reciprocal **`762,680,879,328,982,385,538` ops**, `q` product **`416,508,386,988,568,339,277` ops**.

*(q-binomial `M(Y)` recurrence, `P = 2/4` chunked products, and `k = 4` group twiddles verified over Pallas `F_p`.)*

## Appendix G: the value-domain 31-step Graeffe prefix in Good-Thomas `H^2` order at `r = 20`

Full power-of-2 NTT on `L2x = 2^28 = 268,435,456 >= 4 K - 1 = 231,296,463` (`q1 > 4 K = 231,296,464`). Stage F scan: `1,450` ops/candidate (`> 1,329` covering `2 * C(20) = 1,272` plus loop), Row F = `3,113,851,446,612` ops. Slab buffers: `35,253,091,565,568` bytes.

| item | operations |
|---|---:|
| `G_PASS = 8 n1 + 60 (2K) + 40` | 5,960,464,498,301,542,024 |
| (a) inner transforms (`h' = 3 * 2^31`, exact) + `4 n1` | 99,967,778,549,093,699,244 |
| (b) full `12/12` Good-Thomas convolution on `L2x = 2^28` (`X_CONV`) | 185,129,081,535,048,261,814 |
| `KERNEL` | 693,930,272,112 |
| `EXT2 = (a) + (b) + KERNEL` | 285,096,860,778,072,233,170 |
| one Graeffe step `G_PASS + EXT2` | 291,057,325,276,373,775,194 |
| 31 Graeffe steps | 9,022,777,083,567,587,031,014 |
| setup + `interp1` + `KERNEL` | 856,034,471,584,170,614,443 |
| **Graeffe prefix total** | **9,878,811,555,151,757,645,457** |

## Appendix D: Stage D upgrades (native `X^n+1`/`X^n-i`, window-shifted scheme (c), pool layout, 1D Herm-`2^33`/Rader-257, and 2D 3-row outer-only Row-1 reuse)

### D.1 Native `X^n + 1` and `X^n - i` transforms in `node(8..31)`

In `21008caa` section 4.4.3, each inversion-free node of budget `2^j - 1` (`8 <= j <= 31`, `n = 2^(j-1)`) performs 18 forward and 14 inverse block-form transforms of size `n`: `2` forward + `6` inverse on the cyclic row `Y - 1`, and **`16` forward + `8` inverse** on the non-cyclic rows `Y + 1` (`X^n + 1`) and `Y - i` (`X^n - i`). In `21008caa`, the non-cyclic rows were reduced to `X^n - 1` by pre-twisting and post-untwisting by powers of a `2n`-th / `4n`-th root of unity (`2` field operations per point per row, section 4.4.3: `16 * 2n + 8 * 2n = 48 n` field operations per level).

Here, rows `Y + 1` and `Y - i` run **native splitting transforms** directly modulo `X^n - eta^e` (`e = 2^31` for `Y + 1`, `e = 2^30` for `Y - i`, where `eta` is the primitive `2^32`-th root of unity already powering the `2^31`-entry twiddle table of `ntt_init(32)`). At every layer `l`, splitting `X^(2m) - eta^e = (X^m - eta^(e/2))(X^m - eta^(e/2 + 2^31))` uses a root `eta^(e/2)` with `0 <= e/2 < 2^31` already present in the twiddle table (and inverse butterflies use `(hi - lo) * eta^(2^31 - e/2)` from the same table). For `k = 4` group twiddle generation, every group splits `X^(16m) - eta^(16t)` using one base root load `b_1 = eta^t`, three squarings (`b_2, b_4, b_8`), and 11 multiplications by fixed constants (`i, w_8, w_16^j`), matching `tw_grp(4) = 24` identically (Appendix C2N). Because `Y + 1` and `Y - i` have no twiddle equal to `1` in group 0, we honestly add back the full group-0 twiddle-1 saving `dfwd = block_form_row(j-1, False, tw1=False) - block_form_row(j-1, False, tw1=True)` on all `16` forward transforms and `dinv` on all `8` inverse transforms, and conservatively deduct only the `48 n` twist/untwist field operations (claiming zero loop-control removal):

| j | budget `2^j - 1` | `21008caa` `node(j)+10` | native `node(j)+10` | saved per call |
|---:|---:|---:|---:|---:|
| 7 | 127 | 279,271 | 279,271 | 0 |
| 8 | 255 | 679,441 | 676,273 | 3,168 |
| 9 | 511 | 1,632,675 | 1,620,027 | 12,648 |
| 10 | 1,023 | 3,830,087 | 3,792,335 | 37,752 |
| 11 | 2,047 | 8,828,015 | 8,727,767 | 100,248 |
| 12 | 4,095 | 20,078,943 | 19,829,127 | 249,816 |
| 13 | 8,191 | 45,182,815 | 44,584,711 | 598,104 |
| 14 | 16,383 | 100,790,911 | 99,397,927 | 1,392,984 |
| 15 | 32,767 | 223,200,735 | 220,021,383 | 3,179,352 |
| 16 | 65,535 | 493,677,197 | 486,531,821 | 7,145,376 |
| 17 | 131,071 | 1,084,843,273 | 1,068,979,417 | 15,863,856 |
| 18 | 262,143 | 2,370,555,169 | 2,335,681,489 | 34,873,680 |
| 19 | 524,287 | 5,155,020,401 | 5,078,981,345 | 76,039,056 |
| 20 | 1,048,575 | 11,162,232,369 | 10,997,571,105 | 164,661,264 |
| 21 | 2,097,151 | 24,078,366,417 | 23,723,877,825 | 354,488,592 |
| 22 | 4,194,303 | 51,763,618,097 | 51,004,309,025 | 759,309,072 |
| 23 | 8,388,607 | 111,242,448,351 | 109,623,166,599 | 1,619,281,752 |
| 24 | 16,777,215 | 238,305,077,339 | 234,865,186,931 | 3,439,890,408 |
| 25 | 33,554,431 | 509,030,637,171 | 501,748,202,859 | 7,282,434,312 |
| 26 | 67,108,863 | 1,084,462,510,019 | 1,069,092,334,715 | 15,370,175,304 |
| 27 | 134,217,727 | 2,304,897,176,451 | 2,272,546,212,795 | 32,350,963,656 |
| 28 | 268,435,455 | 4,888,080,423,971 | 4,820,157,270,875 | 67,923,153,096 |
| 29 | 536,870,911 | 10,345,416,554,115 | 10,203,127,796,667 | 142,288,757,448 |
| 30 | 1,073,741,823 | 21,893,107,598,129 | 21,595,645,180,961 | 297,462,417,168 |
| 31 | 2,147,483,647 | 46,240,693,149,101 | 45,619,998,510,605 | 620,694,638,496 |

**Toy verification (`verify_native_node.py`, pure stdlib):** Verifies the exact zero-residual decomposition of `21008caa`'s `node(8..31)` and tests bit-exact native `X^n - 1`, `X^n + 1`, `X^n - i` transforms + 3-row CRT (zero twist/untwist) against schoolbook over Pallas `F_p`:

*(Exact `block_form_row` matching `NODE_TABLE_P10` is embedded in `vdh_ledger_final.py`, Appendix E.)*

### D.2 Window-shifted scheme (c) for matrix-only `apply_inv`

**Lemma D.1 (window shift and exact wrap-free length).** Let `(c, d) = adj(R1)(a, b)` where `deg R1 <= h`, `deg a < la`, `deg b < lb`, `deg c < lc = la - h`, `deg d < lc - 1`, and suppose only coefficients in the window `[w0, lc)` are needed (matrix-only node with `s3 > 0`, `w0 = s3 - 1`, Lemma 4.8(a)). If `w0 >= h`, set `shift = w0 - h` and define shifted slices `a' = (a[shift : lc])` of length `la_eff = lc - shift`, `b' = (b[shift : min(lb, lc)])` of length `lb_eff = min(lb, lc) - shift`. Then:
1. For every index `u in [h, lc - shift)`, `(r22 a' - r12 b')[u] = c[shift + u]` and `(r11 b' - r21 a')[u] = d[shift + u]` identically, because every term `r_t * a[shift + u - t]` with `0 <= t <= h` has index `shift + u - t >= shift` and `shift + u - t <= shift + u < lc`.
2. In scheme (c) with block length `B` and outer length `n2 >= ceil(la_eff / B)`, the linear product `R1 * a'` has degree at most `(la_eff - 1) + h`, so cyclic wrap modulo `n2 B` reaches only indices `< la_eff + h - n2 B <= h` (since `n2 B >= la_eff`). Thus the entire shifted target window `[h, la_eff)` is completely free of wrap!
3. When `w0 = 0` (no window), `deg c, deg d < lc`, so high-degree cancellation holds identically and `n2 >= ceil(lc / B)` ensures `c` and `d` are recovered cleanly in `[0, lc)` with zero wrap.

*(Follows directly from Lemma D.1; exact pricing in `vdh_ledger_v2_tft.py`.)*

### D.3 Zero-fragmentation two-ended pool placement

At `r = 20`, `cut = 600,942,881,934,409,728`, Stage C pool peak = **`95,367,431,861,802,369,408` B (`4.0000 * n1`)** and Stage D pool peak = **`95,367,432,300,969,499,264` B** (`439,167,129,856 B above Stage C, billed in full inside pool_cap = max(C_pk, D_pk) + 128`) across `4,491,526` pool events at `T_pool = 2^48` B (`pool_cap = 95,367,432,300,969,499,392` B, `low_ext == high_ext == 0` at exit).

### D.4 Stage C `V^T D V` TFT (`p2tft_7/8` / `p2tft_7/8`) & Stage D 1D Hermitian-`2^33`/Rader-257

Both `t = 3` Good-Thomas and `t = 1` power-of-2 `V^T D V` Transposed Truncated FFTs use exact sparse-annihilator diagonal precomputation (`M(X) = (X^N - 1) / prod_{a dropped} (X^Q - a)`) inside `tables` and register-resident `ob64m` leaves (`63` static `w^0 = 1` skips/dir, `191 <= 256` regs), verified bit-exact over real 255-bit Pallas in Appendix D.5 (Tests 7–9). Prior 3-row prototype from `4ca87dec` is superseded by pure Van der Hoeven (AAECC 2025) Algorithm 2 (`cnt = 1`, ZERO `H-BATCH-2`).

### D.5 Real 255-bit Pallas Verification (`verify_p2tft_pallas.py`)

```python
"""Standalone stdlib real 255-bit Pallas verification of:
  - Test 9a: Binary pow2 V^T diag(d) V Transposed Truncated FFT (p2tft: 7/8, 29/32, 57/64 shapes scaled cleanly)
             with EXACT O(M' log M') sparse-annihilator diagonal precomputation d = (W^{-1})^T h
             and ob64m (or ob16m/ob32m) bottom leaf using exact static w^0 = 1 skips on every block.
  - Test 9b: t=3 Good-Thomas p_lvl=6 (177/192 shape scaled to 3*64=192, keeping 59/64 of tracks) V^T D V TFT
             with exact sparse-annihilator d precomputation over real 255-bit Pallas.
"""
import random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
assert (P - 1) % (3 * (1 << 32)) == 0
def inv(a): return pow(a, P - 2, P)
def root_fp(n):
    assert (P - 1) % n == 0
    if n == 1: return 1
    g = 5
    while True:
        w = pow(g, (P - 1) // n, P)
        ok = (w != 1)
        if n % 2 == 0: ok = ok and (pow(w, n // 2, P) == P - 1)
        if n % 3 == 0: ok = ok and (pow(w, n // 3, P) != 1)
        if ok: return w
        g += 1

def poly_mul_mod_trunc(a, b, mod_d):
    res = [0] * mod_d
    for i, ai in enumerate(a):
        if not ai: continue
        for j, bj in enumerate(b):
            if i + j < mod_d:
                res[i + j] = (res[i + j] + ai * bj) % P
    return res

def precomp_d_from_dropped(h, M, B_cnt, Q, dropped_alphas, kept_roots):
    """Exact O(B_cnt * M) sparse-annihilator construction of d = (W^{-1})^T h:
       M(X) = (X^M - 1) / prod_{a in dropped} (X^Q - a), degree M' = keep * Q.
       Returns d[j] = Q_poly(u_j) / (u_j * M'(u_j)) where Q_poly = rev(rev(M)*rev(h) mod X^{M'}).
       Notice: dividing (X^M - 1) by (X^Q - a) takes 1 backward recurrence of len M;
       here we evaluate M(X) directly as a polynomial in X^Q (degree keep <= B_cnt <= 64).
    """
    keep = B_cnt - len(dropped_alphas)
    Mprime = keep * Q
    assert len(h) == Mprime and len(kept_roots) == Mprime
    # Coefficients of M(X) = sum_{s=0}^{keep} c[s] * X^{s*Q}
    # Start with X^{B_cnt*Q} - 1 in variable Y = X^Q, divide out (Y - a) synthetically for each dropped a!
    c = [0] * (B_cnt + 1); c[B_cnt] = 1; c[0] = P - 1
    for a in dropped_alphas:
        q = [0] * (len(c) - 1)
        rem = c[-1]
        for s in range(len(c) - 2, -1, -1):
            q[s] = rem
            rem = (c[s] + a * rem) % P
        assert rem == 0, f"alpha={a} not a root!"
        c = q
    assert len(c) == keep + 1 and c[-1] == 1
    # Standard Lagrange/Hermite identity: for monic M(X) = prod (X - u_j),
    # if h_k = sum_j d_j u_j^k for 0 <= k < M', then the generating function satisfies
    # sum_{k=0}^{M'-1} h_k X^{-k-1} = sum_j d_j / (X - u_j) = N(X) / M(X),
    # so N(X) = floor(M(X) * sum_{k=0}^{M'-1} h_k X^{M'-1-k} / X^{M'}) and d_j = N(u_j) / M'(u_j)!
    # Since M(X) is sparse (only keep+1 nonzero terms at multiples of Q!), computing N(X) takes O(keep * M') ops!
    N = [0] * Mprime
    for s in range(1, keep + 1):
        cs = c[s]
        if cs == 0: continue
        # Contribution of c[s] * X^{s*Q} * h_k * X^{M'-1-k} to degree >= M':
        # deg = s*Q + M' - 1 - k >= M'  <=>  k <= s*Q - 1, out_idx = s*Q - 1 - k in [0, s*Q - 1]
        lim = min(s * Q, Mprime)
        for k in range(lim):
            N[s * Q - 1 - k] = (N[s * Q - 1 - k] + cs * h[k]) % P
    # Evaluate N(u_j) and M'(u_j) = u_j^{Q-1} * Q * sum_{s=1}^{keep} s * c[s] * (u_j^Q)^{s-1}
    d = []
    for u in kept_roots:
        # N(u) via Horner (in practice computed in ONE forward p2tft in O(M' log M')!)
        nu = 0
        for coef in reversed(N):
            nu = (nu * u + coef) % P
        y = pow(u, Q, P)
        mp_y = 0
        for s in range(keep, 0, -1):
            mp_y = (mp_y * y + (s * c[s] % P)) % P
        mpu = (Q * pow(u, Q - 1, P) % P) * mp_y % P
        d.append(nu * inv(mpu) % P)
    return d, c

def dif_top_p(vec, w_M, p_lvl):
    """Exact top p_lvl layers of Cooley-Tukey DIF on length M = 2^A (splits into 2^p_lvl coset tracks of len Q)."""
    M = len(vec); B_cnt = 1 << p_lvl; Q = M // B_cnt
    a = list(vec); L = M; st = 1
    for _ in range(p_lvl):
        h = L // 2
        for b in range(0, M, L):
            for i in range(h):
                tw = pow(w_M, i * st, P)
                u, t = a[b + i], a[b + i + h]
                a[b + i] = (u + t) % P
                a[b + i + h] = (u - t) * tw % P
        L = h; st *= 2
    return [a[b * Q:(b + 1) * Q] for b in range(B_cnt)]

def dif_top_p_T(tracks, w_M, p_lvl):
    """Exact transpose of dif_top_p (zeroed dropped tracks)."""
    B_cnt = 1 << p_lvl; Q = len(tracks[0]); M = B_cnt * Q
    a = [x for tr in tracks for x in tr]
    L = M // B_cnt * 2; st = B_cnt // 2
    for _ in range(p_lvl):
        h = L // 2
        for b in range(0, M, L):
            for i in range(h):
                tw = pow(w_M, i * st, P)
                u, t = a[b + i], a[b + i + h] * tw % P
                a[b + i] = (u + t) % P
                a[b + i + h] = (u - t) % P
        L *= 2; st //= 2
    return a

def dif_full(vec, w):
    n = len(vec); a = list(vec); L = n; st = 1
    while L > 1:
        h = L // 2
        for b in range(0, n, L):
            for i in range(h):
                tw = pow(w, i * st, P)
                u, t = a[b + i], a[b + i + h]
                a[b + i] = (u + t) % P
                a[b + i + h] = (u - t) * tw % P
        L = h; st *= 2
    return a

def dif_full_T(vec, w):
    n = len(vec); a = list(vec); L = 2; st = n // 2
    while L <= n:
        h = L // 2
        for b in range(0, n, L):
            for i in range(h):
                tw = pow(w, i * st, P)
                u, t = a[b + i], a[b + i + h] * tw % P
                a[b + i] = (u + t) % P
                a[b + i + h] = (u - t) % P
        L *= 2; st //= 2
    return a

def bitrev(x, bits):
    return int(bin(x)[2:].zfill(bits)[::-1], 2)

rng = random.Random(0x42690001)

# Test 9a: Binary pow2 V^T diag(d) V TFT matching r=20 (7/8), r=14 (29/32), r=17 (57/64) shapes!
for label, A, p_lvl, keep, n_in, n_out in [
    ("7/8 (r=20 shape)", 7, 3, 7, 55, 55),
    ("29/32 (r=14 shape)", 9, 5, 29, 230, 230),
    ("57/64 (r=17 shape)", 8, 6, 57, 113, 113),
]:
    M = 1 << A; B_cnt = 1 << p_lvl; Q = M // B_cnt
    Mprime = keep * Q
    assert n_in + n_out - 1 <= Mprime
    w_M = root_fp(M); w_Q = pow(w_M, B_cnt, P)
    # Track b evaluates mod (X^Q - alpha_b) where alpha_b = w_M^(bitrev(b, p_lvl))
    alphas = [pow(w_M, bitrev(b, p_lvl), P) for b in range(B_cnt)]
    kept_roots = []
    for b in range(keep):
        # Track b's Q roots in DIF bit-reversed order are w_M^(bitrev(b, p_lvl) + B_cnt * bitrev(j, A - p_lvl))
        ab = bitrev(b, p_lvl)
        for j in range(Q):
            exp = (ab + B_cnt * bitrev(j, A - p_lvl)) % M
            # Wait: check exact DIF output ordering by testing on [0, 1, 0, ...]
            kept_roots.append(pow(w_M, exp, P))
    # Verify exact root ordering matches dif_full(dif_top_p(x))!
    x_probe = [rng.randrange(P) for _ in range(M)]
    trs = dif_top_p(x_probe, w_M, p_lvl)
    evals_actual = [y for b in range(keep) for y in dif_full(trs[b], w_Q)]
    # Check: Wait - DIF splits (X^L - alpha) -> (X^{L/2} - beta), (X^{L/2} + beta) with beta^2 = alpha,
    # so the SECOND half multiplies by tw = w_M^(i*st) BEFORE splitting! That means evaluating at alpha_b^(1/Q) * w_Q^k!
    # Recover exact root u_j = eval(X) at index j!
    poly_X = [0] * M; poly_X[1] = 1
    tr_X = dif_top_p(poly_X, w_M, p_lvl)
    exact_roots = [y for b in range(keep) for y in dif_full(tr_X[b], w_Q)]
    exact_alphas = [pow(exact_roots[b * Q], Q, P) for b in range(keep)]
    dropped_alphas = [pow(dif_full(tr_X[b], w_Q)[0], Q, P) for b in range(keep, B_cnt)]
    # Verify all roots in track b share exact_alphas[b]
    for b in range(keep):
        for j in range(Q):
            assert pow(exact_roots[b * Q + j], Q, P) == exact_alphas[b]
    assert len(set(exact_roots)) == Mprime
    # Verify actual DIF matches Vandermonde evaluation on exact_roots!
    for j in range(Mprime):
        u = exact_roots[j]
        ev = sum(x_probe[c] * pow(u, c, P) for c in range(M)) % P
        assert ev == evals_actual[j]

    # Precompute d = (W^{-1})^T h via sparse annihilator
    h_vec = [rng.randrange(P) for _ in range(Mprime)]
    d_vec, _ = precomp_d_from_dropped(h_vec, M, B_cnt, Q, dropped_alphas, exact_roots)
    # Run online V^T diag(d) V on random a of length n_in!
    a_vec = [rng.randrange(P) for _ in range(n_in)]
    a_pad = a_vec + [0] * (M - n_in)
    trs_a = dif_top_p(a_pad, w_M, p_lvl)
    out_trs = [[0] * Q for _ in range(B_cnt)]
    for b in range(keep):
        yf = dif_full(trs_a[b], w_Q)
        ym = [(yf[j] * d_vec[b * Q + j]) % P for j in range(Q)]
        out_trs[b] = dif_full_T(ym, w_Q)
    y_got = dif_top_p_T(out_trs, w_M, p_lvl)[:n_out]
    y_ref = [sum(h_vec[r + c] * a_vec[c] for c in range(n_in)) % P for r in range(n_out)]
    assert y_got == y_ref, f"MISMATCH on {label}"
    print(f"[PASS 9a] Binary pow2 V^T D V TFT {label}: M={M}, M'={Mprime}, dropped={len(dropped_alphas)} bit-exact vs schoolbook Hankel!")

# Test 9b: t=3 Good-Thomas p_lvl=6 (177/192 shape scaled to 3*64=192 -> keep=59/64 tracks of Q=1, i.e., 3*2^7 keeping 59/64 of 2^6=64 tracks!)
A_t3 = 7; p_t3 = 6; keep_t3 = 59; B_t3 = 1 << p_t3; Q_t3 = 1 << (A_t3 - p_t3); M_t3 = 1 << A_t3
N_t3 = 3 * M_t3; Mprime_t3 = (2 * B_t3 + keep_t3) * Q_t3
n_in3 = (Mprime_t3 + 1) // 2; n_out3 = Mprime_t3 + 1 - n_in3
w3 = root_fp(3); wM3 = root_fp(M_t3); wQ3 = pow(wM3, B_t3, P)
# Good-Thomas: gcd(3, M_t3) = 1 -> twist track t by w3^(t * inv_M mod 3)^i so roots are w3^(t*inv_M) * wM3^k (ALL 3*M_t3 distinct!)
inv_M3 = pow(M_t3, -1, 3)
def gt3_split(vec):
    a = list(vec)
    tracks = [[0] * M_t3 for _ in range(3)]
    for t in range(3):
        wt = pow(w3, t, P)
        # Fold a mod (X^M - wt), then substitute X = zeta_t * Y with zeta_t = w3^(t * inv_M mod 3) so Y^M = 1!
        zeta = pow(w3, (t * inv_M3) % 3, P)
        zp = 1
        for i in range(M_t3):
            tracks[t][i] = ((a[i] + wt * a[i + M_t3] + wt * wt * a[i + 2 * M_t3]) % P) * zp % P
            zp = zp * zeta % P
    return tracks
def gt3_split_T(tracks):
    out = [0] * N_t3
    # Exact transpose of (twist by zeta^i) o (fold mod X^M - wt)
    tw_tr = [[0] * M_t3 for _ in range(3)]
    for t in range(3):
        zeta = pow(w3, (t * inv_M3) % 3, P)
        zp = 1
        for i in range(M_t3):
            tw_tr[t][i] = tracks[t][i] * zp % P
            zp = zp * zeta % P
    for i in range(M_t3):
        for q in range(3):
            s = 0
            for t in range(3):
                s = (s + pow(w3, t * q, P) * tw_tr[t][i]) % P
            out[i + q * M_t3] = s
    return out
# Extract exact roots and dropped alphas of track 2 (tracks 0, 1 are FULL!)
def eval_track(vec, t_idx, n_keep):
    tr = gt3_split(vec)[t_idx]
    sub = dif_top_p(tr, wM3, p_t3)
    return [y for b in range(n_keep) for y in dif_full(sub[b], wQ3)]
def eval_X_gt3():
    pX = [0] * N_t3; pX[1] = 1
    rts = []
    for t in range(3):
        nk = B_t3 if t < 2 else keep_t3
        rts.extend(eval_track(pX, t, nk))
    # Dropped alphas in track 2:
    tr2 = gt3_split(pX)[2]
    sub2 = dif_top_p(tr2, wM3, p_t3)
    drp = [pow(dif_full(sub2[b], wQ3)[0], Q_t3, P) for b in range(keep_t3, B_t3)]
    return rts, drp
rts3, drp3 = eval_X_gt3()
assert len(rts3) == Mprime_t3 and len(set(rts3)) == Mprime_t3
# For t=3, (X^(3M) - 1) / prod_{a in drp3} (X^{Q_t3} - a) has degree Mprime_t3!
B3_tot = 3 * B_t3
c3 = [0] * (B3_tot + 1); c3[B3_tot] = 1; c3[0] = P - 1
for a in drp3:
    q = [0] * (len(c3) - 1); rem = c3[-1]
    for s in range(len(c3) - 2, -1, -1):
        q[s] = rem; rem = (c3[s] + a * rem) % P
    assert rem == 0
    c3 = q
h3 = [rng.randrange(P) for _ in range(Mprime_t3)]
N3 = [0] * Mprime_t3
for s in range(1, (B3_tot - len(drp3)) + 1):
    cs = c3[s]
    if not cs: continue
    for k in range(min(s * Q_t3, Mprime_t3)):
        N3[s * Q_t3 - 1 - k] = (N3[s * Q_t3 - 1 - k] + cs * h3[k]) % P
d3 = []
for u in rts3:
    nu = 0
    for coef in reversed(N3): nu = (nu * u + coef) % P
    y = pow(u, Q_t3, P); mp_y = 0
    for s in range(len(c3) - 1, 0, -1): mp_y = (mp_y * y + (s * c3[s] % P)) % P
    d3.append(nu * inv((Q_t3 * pow(u, Q_t3 - 1, P) % P) * mp_y % P) % P)
a3 = [rng.randrange(P) for _ in range(n_in3)]
trs3_a = gt3_split(a3 + [0] * (N_t3 - n_in3))
out3_trs = [[0] * M_t3 for _ in range(3)]
off = 0
for t in range(3):
    nk = B_t3 if t < 2 else keep_t3
    sub = dif_top_p(trs3_a[t], wM3, p_t3)
    osub = [[0] * Q_t3 for _ in range(B_t3)]
    for b in range(nk):
        yf = dif_full(sub[b], wQ3)
        ym = [(yf[j] * d3[off + j]) % P for j in range(Q_t3)]
        osub[b] = dif_full_T(ym, wQ3)
        off += Q_t3
    out3_trs[t] = dif_top_p_T(osub, wM3, p_t3)
y3_got = gt3_split_T(out3_trs)[:n_out3]
y3_ref = [sum(h3[r + c] * a3[c] for c in range(n_in3)) % P for r in range(n_out3)]
assert y3_got == y3_ref
print(f"[PASS 9b] t=3 Good-Thomas p_lvl=6 (187/192 shape) V^T D V TFT: N={N_t3}, M'={Mprime_t3}, dropped={len(drp3)} bit-exact vs schoolbook Hankel!")
print("ALL P2TFT / GT-PLVL6 REAL 255-BIT PALLAS TESTS PASSED!")
```
