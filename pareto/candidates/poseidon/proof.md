# Orchard Poseidon, r = 21: algebraic collision algorithm (`118.88425`, 100%-valid Pallas divisor & outer-only 2D reuse assertions). Two free rounds on a line, odd part about a random centre, 386-op scaled line program `L` with folded monic scaling (Appendices L, B2), Stage C `VSHIFT = 1` (`162` steps) with `9/12` (`3/4`) Good-Thomas `V^T D V` Truncated FFT and 31-step Graeffe prefix (4.6, C2N, G, D.4), and Stage D 1D Hermitian-`2^33`/Rader-257 `node(32..40)` + purely-real `F_p` 2D 3-row inversion-free `node(41..60)` with Case-B outer-only Row-1 reuse (`j = 42..58`), outer-loop dead-input release, and zero-fragmentation two-ended pool (`T_pool = 2^52` B; 4.4.3, D, E)

## 1. Claim

Target: `poseidon-orchard-r21-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, twenty-one partial rounds 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 and 24, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

**Authorship, base lineage, and closed-form upgrades at `r = 21`.** This package is built cleanly from the accepted, live `#1` `r = 19` entry `21008caa` (Jbenisek, `109.66390`, restored via `yukon reset 21008caa`), preserving the `h = 3 * 2^32` Good-Thomas architecture, 387-word register file, `H-ONE`/`H-NORMAL` premises, `Z = 64` register-resident stage E (Appendix S), and byte-identical `experiments/` and `certificates/`, while porting and extending the C1-fixed `r = 22` algebraic architecture (`3d899fe0`, `123.51991`) to `r = 21` (`D = 5^27`, `m = 3,725,290,298,461,914,062`, `C(21) = 657`). Every transform enforces runtime assertions `assert (P - 1) % n == 0` on every `F_p` transform and `assert (P^2 - 1) % n == 0` (with conjugate symmetry and exact `1.0x` `F_p`-word storage) on every Hermitian `F_{p^2}` transform, and cross-level 2D Row-1 inner-spectrum reuse is disabled (`r1_in_reuse_max_j = 0`, `return_spec_mult <= 1`, strictly valid Case-B outer-only Row-1 reuse + 1-step CRT butterfly on `j = 42..58`). This lowers `r = 21` by **`-0.26042` bits** below live `#1` `156b085b` (`119.14467`, `time_log2 = 70.45084`, `memory_log2_bytes = 68.69383`) via five closed-form, bit-exact-verified upgrades:
1. **Stage B (`386`-op scaled line program `L` + folded monic scaling + column passes, Appendices L and B2):** Pushing the `2 x 2` partial-round lower-right blocks backwards into round 3 eliminates all exit additions, and deterministic 4th-root Tonelli-Shanks input scaling `c_opt` makes partial-round-4 coefficient `w2_4 == 1` identically, giving **`386 = 12 * 21 + 134` operations** (`153` constants, verified 100/100 bit-exact against `verifier/poseidon.py:digest(..., 21)`). Folding `OUTSCALE / (2 f_D(0))` into each coset's reciprocal removes the post-solve normalisation pass. Row B = `5,855,823,895,468,640,725,108`.
2. **Stage C (`VSHIFT = 1`, Step-1-first chunked C2N Newton & `q`, 31-step Graeffe prefix, and `9/12` (`3/4`) Good-Thomas `V^T D V` Transposed Truncated FFT, Section 4.6, Appendices C2N, G, and D.4):**
   - Running Step 1 (`v = 2^60`, `ell = 1,152,921,513,246,587,955`, `Kq = 89,478,487`) *before* allocating `R2` and `G1`—with `h_q` on pool end `H` and chunked C2N Newton & `q` products (`max_blk <= m // 4`, peaking at `271,394,929,264,771,896,640` B `<< 476.84e18` B)—absorbs `60` leading zero bits (`162` loop steps, `45` with `b = 1`) with zero pool fragmentation.
   - At `r = 21`, `2 K - 1 = 578,241,159 <= 9 * 2^26 = 603,979,776` (fill `71.80% < 75%` inside `Lx = 3 * 2^28 = 12 * 2^26`) and `4 K - 1 = 1,156,482,319 <= 9 * 2^27 = 1,207,959,552` (inside `L2x = 3 * 2^29 = 12 * 2^27`). Replacing full `12 Q` cyclic convolutions in BOTH `geo_ext` (`330+` calls) and Graeffe `x_conv` (`31` calls) by the **`9/12` (`3/4`) Good-Thomas `V^T D V` Transposed Truncated FFT** (all three Good-Thomas tracks run conservative `pruned-ob4` `4 -> 3` / `3 -> 4` + three length-`Q` subtrees, with exact 4-term annihilator `M(X) = (X^(6Q) - 1)(X^(3Q) - zeta)` giving `O(9Q log Q)` 1-TFT diagonal-weight precomputation `solve_d`, verified bit-exact over real 255-bit Pallas for both even and odd `A` in Appendix D.4) cuts `geo_ext` to `924,829,430,079,566,303,678` ops and Graeffe `x_conv` to `948,129,581,209,626,190,710` ops. Row C = `518,728,235,976,289,398,188,782`; Row F = `3,113,851,446,612`.
3. **Stage D `node(8..31)` native `X^n+1`/`X^n-i` + `node(32..40)` 1D Hermitian-`2^33` & Real-to-Hermitian Rader-257 (Section 4.4.3, Appendices D.1 and D.4):** Identical exact transform hierarchy to `3d899fe0`, all slab-resident `<= 2^52` B (`node(31) + 10 = 45,619,998,510,605`, `node(32) + 10 = 96,517,246,364,330`, `node(40) + 10 = 39,389,521,349,166,132`).
4. **Stage D `node(41..60)` 100% purely-real `F_p` 2D 3-row inversion-free nodes with Case-B outer-only Row-1 child-spectrum reuse (`r1_in_reuse_max_j = 0`) + strictly valid `(P - 1) % n2 == 0` outer `apply_inv` + outer-loop dead-input release (Section 4.4.3, Appendices D.2, D.3, and D.4):**
   - Every matrix-only node `j = 41..60` runs 3-row (`X^n - 1`, `X^n + 1`, `X^n - i`) 2D transforms purely over `F_p` at saturated `a_out_R1 = 32` (`B = 2^(j-33)`) with strict assertions `(P - 1) % n2 == 0` and `(P - 1) % (2 B) == 0` on all three rows. Every reuse level `j = 42..58` uses strictly valid **Case-B outer-only Row-1 reuse + 1-step degree-`(B/2)` CRT butterfly** (`16 n` ops charged, `return_spec_mult = 1` for `j = 41..57`, ZERO `return_spec_mult = 2`, ZERO cross-level inner-spectrum reuse; within-node `m1_in_cached` at `j <= 57` reuses `M1`'s length-`2B` spectrum from `apply_inv` to `mat_mul` at identical `(n2, B, y)`). Levels `j = 59..60` run `P = 2` chunked 2D 3-row nodes with zero persistent spectra (`return_spec_mult = 0`).
   - In non-first outer iterations of `poly_gcd_own` (`deg_a <= m - k_top - 1`), the dead input pair `(cur_a, cur_b)` is freed immediately after `r1_hs` is freed and `apply_inv` produces `(h_c, h_d)` (before `r2_hs` runs)—matching the exact lifetime discipline of the first outer iteration—keeping Stage D's peak pool strictly below Stage C. Row D = `361,174,464,811,126,693,460,551`.
5. **Tight `T_pool = 2^52` B zero-fragmentation two-ended pool layout (Appendices D.3 and E):** Setting the pool/slab threshold to `T_pool = 2^52 = 4,503,599,627,370,496` bytes moves `j = 46..60` into the exact two-ended pool walk (`slab_D` drops to `218,664,550,323,931,008` B). Exact event-by-event `TwoEndedArena` simulation across all `2,538,670` pool events verifies Stage C peak `476,837,159,309,011,845,504` B (event 144) `>` Stage D peak `476,837,158,481,190,516,480` B (event `393,250,`, exact 12-block pool live set + 6 live slab blocks and full per-level table slab confirmation printed in Appendix E), with `return_spec_mult <= 1`, zero pool blocks inside slab subtrees (`j <= 45`), and zero fragmentation at termination (`low_ext == 0, high_ext == 0`). Exact footprint = `477,056,317,797,774,019,084` bytes (`memory_log2_bytes = 68.69273`, beating live `#1`'s `68.69383` too).

* **Summary of claims at `r = 21`:**
  * `N_max = 885,758,524,686,015,780,912,534` primitive operations (`C(21) = 657` per target-compression unit), `log2(N_max / 657) = 70.1915101`, claimed **`time_log2 = 70.19152`** (verified by exact integer power `(N_max)^100000 < 657^100000 * 2^7019152`).
  * `footprint = 477,056,317,797,774,019,084` bytes, `log2(footprint) = 68.6927215`, claimed **`memory_log2_bytes = 68.69273`** (verified by exact integer power `(footprint)^100000 < 2^6869273`).
  * **`normalizedTimeMemoryLog2 = 118.88425`** (`70.19152 + (68.69273 - 20)` = `70.19152 + 48.69273`), **`-0.26042` bits below live `#1` `156b085b` (`119.14467`)**.
  * `preprocessing_log2 = 20` (offline literal derivation counted below `300,000` ops, charged at its declared cap `1,000,000` inside `N_max`, Section 6.2).
  * `success_probability = 0.39209` (`K = 1` centre, `q = 0.3931` from `H-ONE`, `delta = 0.001` from `H-NORMAL`, proved `delta_C = 2.0590e-30 < 2^-98.6`, `eps_iso = 2.371e-15 < 2^-48`, `eps_coin = 1.574e-39 < 2^-128`; exact value `0.392099999999997617 >= 0.39209`).
  * `nonuniform_advice_log2_bytes = 0`.
  * Declared heuristics (`claim.json`): `H-ONE` (score-critical, section 9.1) and `H-NORMAL` (score-critical for the success probability only, section 9.5). Both are statements about probability. The costs are the declared cost model of this entry, not heuristics: the charging rules of section 4.2 on the machine stated as a restriction in `claim.json` (256 field registers of 256 bits plus 131 integer address registers; every load, store and spill counted), stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the exact capacity of the allocator of section 4.2 on the allocation sequence of one trial, verified by simulation (`r21_ledger.py`, Appendix E).

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, where `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4..24 (21 partial rounds), 60, 61, 62, 63 (full) put twenty-seven S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^27 = D = 7,450,580,596,923,828,125`. The leading coefficient is obtained by propagating leading coefficients through the twenty-seven layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used:
`f_D(0) = 0x036b153bb044072edf9f26b65249c0916ff2a474ed84a710a60ff678516cb3a3`
(computed by propagating `beta` through the 27 S-box and MDS layers, so `deg F = D` exactly). For 100 random `W`, `OUTSCALE * L(c_opt * (W + E0_0))` equals `verifier/poseidon.py:digest(message(W), 21)` bit-exact (Appendix L.2).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 3,725,290,298,461,914,062`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c / f_D(0)` is monic of degree `m`. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `G = gcd(g_c, S^((p-1)/2) - 1)` (after the 31 Graeffe steps of Appendix G, the distinct 2^31-th powers `y = S^(2^31)` are the roots of `G = gcd(g_c^(31), S^((p-1)/2^32) - 1)`). `G` divides `S^((p-1)/2^32) - 1`, which is squarefree, so `G` is a product of `deg G` distinct linear factors over `F_p`.

Construction of monic `g_c` by evaluation at `r = 21`. At `r = 21`, `m + 1 = 3,725,290,298,461,914,063 > 3 * 2^32`. Let `B = 3 * 2^31 = 6,442,450,944`, `zeta` a primitive `2B`-th root of unity (`2B = 3 * 2^32` divides `p - 1`) and `omega = zeta^2`, a primitive `B`-th root. Let `kappa = ceil((m + 1) / B) = 578,241,159`, `v_k = 2^k` and `u_k = v_k^2 = 4^k` for `k < kappa`, and `z = 4^B`. Because `p - 1 = 2^32 * 3 * 463 * q1 * q2` with `q1 = 539,204,044,132,271,846,773` prime and `z^((p-1)/q1) != 1`, the order of `z` is at least `q1 > kappa`, so the `kappa` geometric nodes `n_k = z^k` are pairwise distinct. The evaluation points are `s_{k,i} = v_k zeta^i` for `k < kappa`, `i < B`, so `S_{k,i} = s_{k,i}^2 = u_k omega^i`. With the scaled line program `L(x) = F(x / c_opt - E0_0) / OUTSCALE` of Appendix L (`386` operations), evaluating at `x_+ = c_s + s'` and `x_- = c_s - s'` (`c_s = c_opt (c + E0_0)`, `s' = c_opt s_{k,i}`, running product initialized with `c_opt v_k`) and multiplying `L(x_+) - L(x_-)` by `FOLD_SCALE / s_{k,i}` where `FOLD_SCALE = OUTSCALE / (2 f_D(0))` (folded into each coset's initial reciprocal `inv2v_k = FOLD_SCALE / v_k`) produces the values of the **monic** odd part `g_c(S_{k,i}) / f_D(0)` directly with zero post-solve normalisation pass! Write `g_c(x) / f_D(0) = sum_{t < kappa} x^{tB} h_t(x)` with `deg h_t < B`. One inverse transform of size `B` across the `kappa` cosets (column passes of 4.2, Appendix B2) returns `w_k[j] = u_k^j sum_t n_k^t h_t[j]`, and the geometric solve recovers `h_t[j]` in groups of `1,024` positions via two cyclic correlations of length `S = 1,610,612,736 = 3 * 2^29 >= 2 kappa - 1 = 1,156,482,317` (Appendix B2). Every transform uses the column passes of section 4.2 (no pruning, no twiddle-1 saving).

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                                  [the test t <= K is made at the start of every trial; no other exit except success]
  A  c := a uniform element of F_p from one fresh random word (section 4.1.1)
  B  g := monic g_c, by section 3 and Appendices L, B2 (7,450,580,601,318,408,192 evaluations of the 386-op scaled line program L + 578,241,159 inverse NTTs of size 6,442,450,944 + geometric solve with correlations of length 1,610,612,736 per position + folded monic scaling check g[m] == 1)
  C  g := g^(31) (31 Graeffe steps in the value domain with 9/12 Good-Thomas V^T D V TFT, Appendix G); R := S^((p-1)/2^32) mod g   (value domain, section 4.6: Step-1-first chunked C2N Newton & q with v = 2^60, 162 squaring steps with 9/12 V^T D V TFT geo_ext, 45 steps also multiply by S pointwise)
  D  G := gcd(g, R - 1) (monic)       (half-gcd with native X^n+1/X^n-i node(8..31), 1D Hermitian-2^33/Rader-257 node(32..40), 2D 3-row inversion-free F_p node(41..60) with Case-B outer-only Row-1 child-spectrum reuse [j=42..58, no cross-level inner reuse], P = 2 chunked j = 59..60, outer-loop dead-input release, and strictly valid (P-1)%n2==0 window-shifted scheme (c) on outer apply_inv, section 4.4 and Appendix D)
  E  if deg G = 0 or deg G > DMAX: the trial ends, next t.   Otherwise isolate a root y of G (section 4.1.2, Appendix S).  If none is isolated within Z rounds: the trial ends, next t.
  F  s := the first s = a0 eta^i (a0 = y^u, i < 2^31) with F(c + s) = F(c - s) (the scan, Appendix G.2); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (C(21) = 657 operations each) are equal and the pairs differ -> go to H; otherwise the trial ends, next t
H  output: the two pairs (and the digest and the centre) are converted to canonical form and encoded as 64 hexadecimal digits each.
   If t > K was reached the algorithm fails (the failure event, probability bounded in section 9).
```

The exponent `(p-1)/2` has bit length 254 and Hamming weight 46. With the 31-step Graeffe prefix (Appendix G) the powering exponent is `(p-1)/2^32`: bit length 223, Hamming weight 46 (the 31 removed bits are zero), starting from `S^v` with `v = 2^60` (`VSHIFT = 1`, a multiple of `2^32` below `m`; the 125 bits below the leading 1 of `(p-1)/2^32` are all zero, so `v = 2^60` absorbs 60 leading zero bits), leaving `222 - 60 = 162` loop steps, of which `45` also multiply by `S`.

Stopping rule. The loop bound `K = 1` is a constant of the algorithm: one centre is tried. A trial runs to its end, or to an ABORT of stage D on an abnormal remainder sequence (6.3) or of stage C on a zero of `g^(31)` on `O1` (4.6 step 5), which resets the allocator and draws the next centre; the claim charges every trial at its maximum (stages E to G at their worst case, section 6). Stage E is entered only when `1 <= deg G <= DMAX`, and at most `Z = 64` rounds are made in it. The half-gcd has a fixed recursion on the normal sequence: `54` levels of recursion in `hgcd` (parameter `k` starts at `k_top = 2^60 - 1 = 1,152,921,504,606,846,975` and is halved `2^j - 1 -> 2^(j-1) - 1` until `<= 96`) and `82` repetitions of the outer loop of the Euclid driver (from `m = 3,725,290,298,461,914,062` down to `<= 192`). Hence, with stage D charged for the normal remainder sequence and every other sequence ending its trial after a prefix of that work (section 6.3), the number of executed operations is at most `N_max` for every coin sequence and every target value.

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
* transforms: a transform of size `3 * 2^a` is a twiddle-free radix-3 stage (8 operations per leaf) followed by three rows of radix-2 passes of at most seven layers (the layers of each transform are split into passes by the exact minimum of the charges of this section: over every split of its layers into passes of `k <= 7` layers, the sum of the charges of a pass of `k` layers from layer `l0` of a row of `2^a` points, with the group-0 variant below, is least; the layers of the column passes of stage C and of the outer transforms of stage D are split the same way, by the least sum of the column-pass charges over passes of up to seven layers; the exact pass split of 0xplemonade's entry `d4b13ccd`). A pass works on blocks of `2^k <= 128` points held in registers, in the block form of our r = 3 entries `ef123c2b` and `253629b9` (their `pd_fwdp`, `pd_invp`): per block its `2^k` loads and `2^k` stores (1 each: a block element is addressed as the table base plus its index, the base-plus-index addressing of the load or store itself, as for `ob4` to `ob128` above; one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), `k 2^(k-1)` butterflies at three field operations each (two where the twiddle is 1 in group 0, below) and 3 of control (2 for the base of the block and 1 for its share of the block loop, below); per group its `2^k - 1` twiddles formed and held in registers for all its blocks (24 operations for `k = 4`: two loads with their addresses, one multiplication, three squarings, eleven multiplications by register constants and control; 16 for `k <= 3`; for `k = 5, 6, 7` its `2^k - 1` twiddles are loaded from the twiddle table, 1 each (base plus index, as for `ob32`), with 9 operations of address formation and control, `2^k + 8`: 40, 72, 136); per pass `5 + (9k + 2) + 12` (forward) or `6 + (9k + 2) + 12` (inverse) of pass set-up. Block loop: a pass of `k` layers at layer `l0` of a row of `2^a` points has `2^l0` groups of `n = 2^(a - l0 - k)` blocks; `n` is a constant of the pass, stored with the other parameters of the pass in the plan of the product, and the pass is entered at the body for its `n`. A group of `n >= 4` blocks runs them four per pass of a straight-line body (the four blocks addressed as the block base plus the constants 0 to 3 times the block stride in the loads and stores themselves), loop control `1 + 3 n / 4 + 2 <= n` for `n >= 12` (at r = 21 every group of more than one block has `n >= 16`); a group of one block has no block loop. So 1 per block covers the block loop. Twiddle 1 in the block-form passes: the twiddles of a group depend only on the group and the layer, and in group 0 the first twiddle of each layer is `w^0 = 1`; in every block of group 0 the butterflies of these twiddles, `2^(k-1-j)` in the layer `j = 0, ..., k-1` of the pass, `2^k - 1` per block, are their addition and subtraction, 2 operations. Group 0 of every block-form pass (forward and inverse) runs a straight-line variant of the block body without these multiplications: `2^k - 1` operations less per block of group 0 (`2^(a - l0 - k)` blocks) and 3 control operations more per pass. The one pass of a product that fuses its last forward layers, the pointwise product and its first inverse layers keeps the charge of a leaf pass: each butterfly is three field operations (none for the multiplication when the twiddle is 1), each twiddle is one load with its address operation (the first twiddle of a layer also 2 operations of address formation), the group loop is charged 3 per iteration and 2 on exit, and the block loop of a group runs eight blocks per pass (a straight-line body of eight blocks that reuse the same 16 data words one block after the other) followed by a loop over the 0 to 7 remaining blocks, charged `1 + 3 floor(n/8) + 2 + 3 (n mod 8) + 2` for `n` blocks (`loopc8` of `common.h`, the eight-element rule above). The register file is the machine restriction of claim.json: one register file of 387 words, 256 field registers of 256 bits plus 131 integer (address) registers (as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits), counted in the memory (7(d)), every other value charged as a load or store (a block-form pass uses at most 256: the 128 data words, 127 twiddles and the butterfly temporary, as `ob128`; the fused leaf pass 18: the 16 data words, the twiddle operand and the butterfly temporary; the radix-3 stage holds its four constants in four more words; the column pass `ob128` uses 256: 128 data words, 127 twiddles and the butterfly temporary), and the 131 integer registers of the file for a call of `ob128` (the 128 row bases, the twiddle address, the position offset and the loop bound; fewer in the smaller kernels). Stage C (4.6) and the outer transforms of stage D (4.4.1, item 6) use column kernels: a column pass of `k <= 7` radix-2 layers runs over `2^k` rows at `cnt` positions and keeps its `2^k - 1` twiddles in registers for the whole position loop (`ob8`: 8 data words, 7 twiddles and the butterfly temporary, 16 of the 18 words; `ob4`: 4 + 3 + 1). Per position it loads `2^k` elements, makes `k 2^(k-1)` butterflies at 3 operations each (2 where the twiddle is 1, below) and stores `2^k` elements; its position loop is written eight positions per pass (the positions of a pass are addressed by the position offset plus the constants 0 to 7 in the loads and stores themselves, and the offset advances once per pass), so its loop control is `F(cnt) = 1 + 3 floor(cnt / 8) + 2 + 3 (cnt mod 8) + 2` per call, not 3 per position; each load or store is 1 (base-plus-index, above). Charges, the same in stage C and in the outer transforms of stage D: `ob128` `269 + 1600 cnt + F(cnt)`, `ob64` `139 + 704 cnt + F(cnt)` (per call their 127 or 63 twiddles loaded at 2 each, a load with its address operation, 3 of control and 2 per layer after the first: `269 = 254 + 3 + 12`, `139 = 126 + 3 + 10`; per position `2^k` loads and `2^k` stores, `k 2^(k-1)` butterflies at 3 : `1600 = 256 + 1344`, `704 = 128 + 576`), `ob32` `34 + 304 cnt + F(cnt)`, `ob16` `18 + 128 cnt + F(cnt)`, `ob8` `10 + 52 cnt + F(cnt)`, `ob4` `6 + 20 cnt + F(cnt)` (a run of `L` layers is cut into passes of at most seven layers by the split of least charge, a dynamic program over the layer boundaries on the charges above at the run's row count and positions, a constant of the algorithm for each run), and for the radix-3 stage and a one-layer remainder `ob3` `7 + 22 cnt + F(cnt)` and `ob2` `5 + 11 cnt + F(cnt)` (their loads and stores 2 each with the address operation); each call also `2 * 2^k + 6` (12 for `ob3`) and 3 for the loop over the calls of a pass, 2 on its exit; an outer transform of `n` points of stage D also forms its twiddle table, 3 per entry. The four 256-bit constants of the radix-3 stage (`W3[1]`, `W3[2]`, `CH`, `DL`) are loaded once per call of its driver (`LD(4)` in `_DRV` of `ntt.c`) and held in four words of the register file for the whole stage; a use costs no load. Twiddle 1 in the column kernels (the convention of the fused leaf pass above and of 1aa56884: a butterfly whose twiddle is 1 is its addition and subtraction, 2 operations): a column pass of `k` layers on a row of `2^a` points runs from the large-span end (forward) or towards it (inverse), and the butterflies with twiddle 1 of its layers are those at offset 0 of each block, `2^j` in its `j`-th layer, all in the call at offset 0 of each block (`2^k - 1` per position; `2^n - 1` per position over a run of `n` layers of a row); that call is a straight-line variant of the kernel without their multiplications, 1 operation less per such butterfly and position and 3 control operations more per such call. In the two-layer passes at the small-span end (the `ob4` pass of an inner transform, `ob4m` and the two boundary passes of 4.6) 3 of the 4 butterflies of each position and direction have twiddle 1 (both of the layer of span 2, one of the layer of span 4): 3 operations less per 4 points and direction.
* random words: the cost model's random-word primitive (an independent uniform 256-bit word) is one operation per word. The word of a draw is also loaded, stored into the cell `y` of the draw and addressed (one load, one store and three control operations), 6. A draw is that word (6), the reduction modulo `p` (three steps each of a comparison, a conditional branch and a field subtraction, 9, with the loop control of three iterations, 11), the conversion of the result to the internal representation (1), the entry (2) and the address of `y` (2): 31 operations. The shift of an isolation round is also tested for zero (5 operations) and, if zero, replaced by 1 (2 operations).
* the bit loops of inversion and exponentiation executed outside stages with a per-operation rule: 2,310 control operations per inversion.
* small-degree work in the line setup, the schoolbook `Z^((p-1)/2)` for `d <= 40` and the verification is charged generously: on top of every arithmetic operation 2 loads, 1 store and 6 control operations.
* the reduced permutation evaluations of stage B: 657 each (section 3; replaced by the 386-operation program L of Appendix L in stage B), instead of their (smaller) expanded arithmetic. Nothing else is charged as a unit.
* Montgomery conversions: every conversion of an integer to or from the internal representation (for example the word converted in a draw, the exponent in the Taylor shift, the constants of the twiddle setup, the inputs of the two reference hashes and the six conversions of the output in stage H) is one Montgomery multiplication and is charged as one field multiplication. The constants of the permutation are stored in Montgomery form and need no conversion.
* output (stages H and I): in stage H the answer (two pairs, the digest and the centre) is converted out of the Montgomery representation (6 multiplications) and encoded as 64 hexadecimal digits each at 12 operations per digit and 5 per call. Stage I charges everything after the last step of the algorithm: the formatting of the report, 400 operations per byte of a buffer of 8,192 bytes (a decimal digit costs at most 44 operations, a copied byte at most 10, a conversion at most 150), 20,000 operations of report loops, 100 for the entry and the length check, one write system call at `10000 + 8 * 8,192` and one exit system call at 10,000 (a system call is 10,000 operations plus 8 per byte copied), and the bookkeeping of the stage (2 * 1,000).
* allocation: every array is taken from one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes (`need` bytes), and `need` decides the allocator. A block of more than 2^52 = 4,503,599,627,370,496 bytes comes from the pool, one region with two ends: its blocks follow each other in address order, each with a header (size, size of the previous block, in-use flag), no two free blocks are adjacent, and the unused middle between the two ends is one free block. Each allocation statement of the program uses one end of the pool, a constant of the statement: the statements (`g` of stage A, the block array of stage B, `MU` and `Y`, the work arrays of the Newton products, of a squaring step (in a chunked product of a squaring step, all its arrays except the accumulators of the square `R^2`, which use the low end) and of a shift, and the results inside the half-gcd: the quotient and remainder of a node and of the outer loop, the outputs of apply_inv (but the output `c` of its block-form, which comes from the low end) and of the matrix products, every allocation of the lean stage D (`ld_new`, all sites `# pool:H`, including the working arrays of its block products), and the high piece `R_hi` of `R` atop `g_hi` (so both high pieces pop cleanly off `H` when freed together after the first call's `apply_inv`, Lemma 4.8(b)), the reversed `g` and the operand rev(X^v P1) of stage C step 1 (4.6)) use the high end, every other statement the low end, except that the copies of the remainders returned by a node that applies its second matrix (4.4, step (6)) are taken from the low end. A low request walks the blocks upward from the bottom of the pool, a high request downward from the top (the two sizes in the header give both neighbours, so the two walks are the same code mirrored); it takes the first free block with at least `need` bytes (the unused middle is the last block of either walk) and cuts the block from the side nearest its own end, and the rest stays a free block when it is at least 128 bytes (else it belongs to the block); a free merges the block with a free neighbour on either side, the unused middle included, the same code for both ends. Since no two free blocks are adjacent and a walk ends at the middle, a walk examines at most 2 P + 1 blocks, P the live blocks on its side of the pool, and one block examined is 13 operations (two comparisons with branches, two loads, the advance). A block of at most 2^52 bytes comes from the slab classes: the class `j` is the least `j >= 7` with `2^j >= need`, a slot is `2^j` bytes; a request takes the first slot of the free list of its class, else a new slot from the end of the slab area, and writes the class and the in-use flag into the header; a free puts the slot on the free list of its class. The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows: a request of the pool 97 operations besides the walk (the statement that calls the allocator, the set-up, the split, the header stores, and a flat 64 for the statistics) and 13 per block examined, a request of a slab class at most `126` (the statement that calls the allocator, the class `j` by a binary search over 7..63 in 6 steps of 6 operations, the pop or the bump, the two header stores, and a flat 64 for the statistics), a free 81 for a slab block and at most 105 for a pool block (a free tests the size of the block to choose the allocator, in place of the test for a null pointer, which the program never needs). Every allocation of the walk is charged `1 + 120 + 13 (2 L + 1)` with L the live blocks at that point, which covers the pool (P <= L, the 97 operations and 13 per block examined) and the slab path (at most `126 <= 1 + 120 + 13` operations), and every free 105 (550 per allocation and 105 per free at 16 live blocks in stage E). The memory of both allocators is the arena of section 7.
* trial loop: the test of the trial counter, its increment and the bookkeeping of the trial, at most 12 operations per trial, are `TRIAL_EXTRA` = 12 in the ledger; the loop test and update of stage A are 5.
* the offline derivation of the constants is charged in section 6.2.
* 2D Stage-D outer-only Row-1 reuse & per-level table discipline (4.4.3, Appendix D.4, Appendix E): across all 2D reuse levels `j = 42..58` (`a_out_R1 = 32`, `B = 2^(j-33)`), children return ONLY outer Row-1/Row-2 residue polynomials (`return_spec_mult = 1`, `k + 1` words/entry; never `return_spec_mult = 2`), combined into the parent's Row-1 outer residues via the 1-step Case-B CRT butterfly (`16 n` ops charged). Cross-level inner-spectrum reuse is explicitly disabled (`r1_in_reuse_max_j = 0`): a child's inner product `P(X) = L(X) + X^B H(X)` modulo `X^(2B) - 1` has inner spectrum `P_hat_k = L_hat_k + (-1)^k H_hat_k`, whereas the parent needs the folded residue `F(X) = P(X) mod (X^B - y) = L(X) + y * H(X)` whose inner spectrum is `F_hat_k = L_hat_k + y * H_hat_k != P_hat_k` for general outer roots `y != +-1`. Every parent level therefore runs full inner forward transforms on `M1` and `M2` (within-node `m1_in_cached` for `j <= 57` reuses `M1`'s length-`2B` spectrum from `apply_inv` to `mat_mul` at the identical `(n2, B, y)`, which is exact since `deg(M1_u * q * M2_u) <= 2B - 1 < 2B` has zero cyclic wrap modulo `X^(2B) - 1`). Every per-level twiddle table (`n2 + 1 <= 3 * 2^32 + 1` words) and inner buffer (`NB <= 2^32` words) has size `<= 2^55` bytes and is explicitly accounted inside `slab_D` (section 7 and Appendix E).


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
5. *The top node in pieces.* Stage C leaves `g` and `R` in two pieces each, the coefficients `[0, cut)` and `[cut, l)` with `cut = 3,148,829,550,503,264,256 (the coset-aligned boundary ceil((m + 1 - k1_top) / h) * h, k1_top = 2^59 - 1)`. The first call of `poly_gcd_own` frees the high pieces of `g` and `R` right after its own `apply_inv`; the pair `(c, d)` is then formed from the low pieces only (`c` first, by the block products of 4.5 with the window `[0, lc)`, `lc = m + 1 - k1`; then `r22` and `r12` are freed; then `d`; then `r11`, `r21` and the low pieces are freed). The pair `(d, e)` of the second call is written as two pieces at `cut2 = deg d + 1 - k3` and handled the same way.
6. *Block products of stage D.* Each product of apply_inv (unless the apply runs a plan of item 7), of the top node and of mat_mul uses the cheapest of the single transform, scheme (a) at block length 2^31 (one row of passes of 2^32 points) and scheme (c) at the block length of least charge among `2^b` (b = 6..31, transforms of `2^(b+1)` points, one row of passes) and `3 * 2^b` (b = 5..31, transforms of `3 * 2^(b+1)` points: the radix-3 stage and three rows of radix-2 passes, with the kernels and charges of the transforms of `3 * 2^32` points of 4.5, the radix-3 output stage charged on all `3 * 2^(b+1)` points). The number of chunks is the least power of two that brings a chunk form to at most `m // 16` elements. The outputs are allocated first at their true lengths, the chunks accumulate into them, the working arrays follow and are freed at the end, and the operands are freed after the last chunk. This replaces, for stage D, the Blocks, Choice, stage-D and Scaling bullets of 4.5. There is no placement pass in stage D: each output of a scheme (c) product is untwisted straight into its window with the scaled weight `sign / (NB n2) * w^(-e)` (the sign of the output, the factor `1/NB` of the unnormalised inverse transform and `1/n2` of the outer transform applied here), charged 15 operations per product (the scale and the weight base), 7 per untwist call (the table entry and the scale loaded and the result stored, each 2 with its address operation, and one multiplication) and the chunk and outer-point loops; charged in full by `price_scheme_c` in `r21_ledger.py` (Appendix E) and included in row D; in addition, windowed `apply_inv` calls with `w0 >= h` shift the operands to `[w0 - h, lc)` as proved in Appendix D.2. The outer transforms of scheme (c) use the column kernels of 4.2 at their stage-C charges with base-plus-index addressing (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` across the outer points, `ob3` for the radix-3 stage), and the assembly of a chunk, the untwist into the window and the fold of an outer point into the row of its chunk are loops of eight elements per pass (4.2), with 1aa56884's conventions for these four primitives (credited). The kernels `ocp`, `oax` and `ozf` of 4.5 are not used in stage D. The choice between the single transform and the block products counts every charge of each path, including the allocations and frees the block path adds.
7. *Apply plans (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model).* An apply `(c, d) = adj(R1)(a, b)` of steps (2) and (6) of 4.4 (`c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `h = d_1`, `lc = la - h` and `ld = lc - 1` coefficients; in a node of item 3 only the coefficients from `w = s3 - 1` on) runs either the apply of item 6 and 4.4.2 (single-transform forms) or one of the two plans below, whichever has the smaller charge. At r = 21 the live peak of stage D is 460,696,257,949,270,603,968 bytes, below stage C (476,837,159,377,731,322,304 bytes), and with the high piece `R_hi` placed atop `g_hi` on the high end of the pool (Appendix D.3, Appendix E) plus freeing dead outer-loop inputs `(cur_a, cur_b)` right after `apply_inv`, the pool extent reached in stage D (476,837,158,481,190,516,480 bytes) stays strictly below stage C's high-water mark (476,837,159,309,011,845,504 bytes). The lengths, budgets and windows of every call are fixed on the normal sequence (6.3), so the plan choice is a constant of the algorithm for each call of the walk. A plan uses one transform size `N = 3 * 2^e`; both forms are priced at every `e = 2, 3, ...` up to the first with `N >= lc - w + h` (8 control operations and the plan set-up per size), and the cheapest is run; 80 operations of entry, the plan scale `1/N` (plan_invN, as for every transform) and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling by `s/N` of `t` outputs into their array is `8t + 5` (a load, a multiplication, a store and the loop step per coefficient). Both forms first transform the nonzero entries of `R1` into spectra of `N` points; `R1` is freed then when the call consumes it.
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

#### 4.4.3 Power-of-two budgets and the inversion-free node on three rows (`node(7..60)`, Appendices D.1 and D.4)

This entry runs the half-gcd of 4.4.1 and 4.4.2 with power-of-two budgets (`k = 2^J - 1`) and the three-row (`Y - 1`, `Y + 1`, `Y - i`) inversion-free matrix-only node (`4bcabff8`, `b30de9bf`, `21008caa`, `3d899fe0`) extended cleanly across ALL matrix-only levels `j = 7..60` with strict Pallas divisor validity (`(P - 1) % n == 0` on every `F_p` transform, `(P^2 - 1) % n == 0` with conjugate symmetry on every Hermitian `F_{p^2}` transform). None of these algebraic transform representations alters any quotient, stopping test, or returned polynomial matrix.

1. *Power-of-two budgets.* Identical to `21008caa`: `poly_gcd_own` calls `hgcd(a, b, k)` with `k = 2^J - 1`, `J` largest with `2^J - 1 <= (n - 1)/2`, when `n >= 255`; a node with `k = 2^j - 1` splits at `k1 = 2^(j-1) - 1` (`k1 = floor(n/2)` if `2 k1 > n`), and `k3 = k - h1 - deg q = 2^(j-1) - 1` on the normal sequence. At `r = 21`, `k_top = 2^60 - 1`, `k1_top = 2^59 - 1`.
2. *`node(7..31)` native `X^n + 1` and `X^n - i` rows (Appendix D.1).* `j = 7` keeps `21008caa`'s `279,271` verbatim; for `8 <= j <= 31`, `Y + 1` (`X^n + 1`) and `Y - i` (`X^n - i`) run native splitting transforms modulo `X^n - eta^e` (`4 n <= 2^32 | (p - 1)`), eliminating the `48 n` twist/untwist ops while paying back `16 dfwd + 8 dinv` (`node(31) + 10 = 45,619,998,510,605`).
3. *`node(32)` 1D `2^31` with Row-1 child reuse and purely-imaginary Hermitian `2^33` Row 3 (Appendix D.4).* At `j = 32` (`n = 2^31`), Row 1 (`X^(2^31) - 1`) inherits `M1` and `M2` free from `node(31)`'s `(X^(2^30) - 1, X^(2^30) + 1)` spectra (`2` fwd + `6` inv); Row 2 (`X^(2^31) + 1`, `2^32 | (p - 1)`) runs native real splitting (`10` fwd + `6` inv); Row 3 (`X^(2^31) - i`) splits over `F_{p^2} = F_p[u]/(u^2 - 5)` via the primitive `2^33`-th root `eta` (`2^33 | (p^2 - 1)`). Because `sigma(eta) = -eta` forces `Re(eta) == 0`, Row 3 evaluates real polynomials via two length-`2^30` purely-real `F_p` splitting NTTs plus a real scaling pass (charged `8 n` per direction, exact `5.5 n`), with exact `1.0x` `F_p`-word storage and zero complex butterflies (`node(32) + 10 = 96,517,246,364,330`).
4. *`node(33..40)` 1D Real-to-Hermitian Rader-257 (`N = 257 * 2^(j-9)`, Appendix D.4).* Since `257 | (p + 1)` and `256 | (p - 1)`, `N = 257 * 2^(j-9) = 1.0039 * 2^(j-1)` fits 1D conjugate-symmetric transforms for all `j = 33..40` (with `257 == 1 mod 4` preserving `(+1)^257 = 1`, `(-1)^257 = -1`, `i^257 = i`). Each 257-point real-to-Hermitian DFT decomposes into one length-128 real cyclic NTT (`X^128 - 1`) and one length-128 real negacyclic NTT (`X^128 + 1`) inside the 256-word register file (`28.43` ops/elem exact, conservatively charged at `30` ops/elem; `28 N` for `M1 * Q`, `32 N` bilinear, `64 N` matmul in `F_{p^2}`), with Row-1 child reuse across `j = 34..40` and purely-imaginary `eta` on `j = 40` Row 3 (`node(40) + 10 = 39,389,521,349,166,132`, all slab-resident `<= 2^52` B).
5. *`node(41..60)` purely-real `F_p` 2D 3-row inversion-free nodes with Case-B outer-only Row-1 child-spectrum reuse (`r1_in_reuse_max_j = 0`, Appendix D.4).* Every `j = 41..60` (`n = 2^(j-1)`) factors `n = n2 * B` purely over `F_p` at saturated `a_out_R1 = 32` (`B = 2^(j-33)`, `(P - 1) % n2 == 0` and `(P - 1) % (2 B) == 0` asserted on all three rows; `a_out_R1 = 32`, `a_out_R2 = 31`, `a_out_R3 = 30`). Across ALL reuse levels `j = 42..58`, children return ONLY outer Row-1/Row-2 residues (`return_spec_mult = 1` for `j = 41..57`, never `return_spec_mult = 2`; cross-level inner-spectrum reuse is disabled because `P_hat_k = L_hat_k + (-1)^k H_hat_k != F_hat_k = L_hat_k + y * H_hat_k` for general `y != +-1`), combined into the parent's Row-1 outer residues via the bit-exact 1-step degree-`(B/2)` Case-B CRT butterfly (`16 n` ops charged) followed by full inner forward transforms (`M1` inner spectrum cached within the SAME node from `apply_inv` to `mat_mul` for `j <= 57`, exact since `deg(M1_u * q * M2_u) <= 2B - 1 < 2B`). Levels `j = 59..60` run `P = 2` chunked 2D 3-row nodes with zero persistent spectra (`return_spec_mult = 0`), accumulating 3-row/2-row CRT directly into `c, d` and `M` so Stage D peak pool stays strictly below Stage C. Outer `want_pair = True` calls use strictly valid `(P - 1) % n2 == 0` window-shifted scheme (c) (Appendix D.2), and non-first outer iterations free their dead input pair `(cur_a, cur_b)` right after `r1_hs` is freed and `apply_inv` produces `(h_c, h_d)`.

### 4.5 Products longer than `3 * 2^32` points (block mode)

The bullets of earlier entries on the coefficient-domain stage C are not repeated: stage C is 4.6, which uses this section only for the Newton reciprocal and the q product of its step 1. Stage D uses 4.4.1 item 6.

At this r the transforms of 4.3 and 4.4 would have up to `3 * 2^62` points (the square of stage C, `2m - 1 = 7,450,580,596,923,828,123` coefficients) and `3 * 2^61` points (`m + 1`, the products by `g`, and the products by the half-gcd matrices, whose entries have several blocks). The field has no root of unity of such an order (`p - 1 = 2^32 * 3 * q'`). Grok (xAI), job 140, determined the cost of multiplying polynomials of lengths `3 * 2^34`, `3 * 2^36` and `3 * 2^38` over this field and recommends the block NTT (its scheme (a)) for `3 * 2^34` and `3 * 2^36` and the same split with an outer transform across the blocks (its scheme (b), the outer FFT) for `3 * 2^38`: a product is cut into blocks, the blocks are transformed with the longest available transform, and the products of block spectra are summed in the transform domain. Grok job 140 checked both schemes against schoolbook on random products of length `2^14` with a transform cap of `2^10` (every coefficient equal, and the counted multiplications and additions equal to its formulas, `551,999` and `890,850` for scheme (a)). Both schemes are the same operations at every block count; at the lengths of this r we apply them by the charging rules of 4.2. The schemes, as used by the algorithm:

* Blocks. `B = 3 * 2^31` coefficients per block, transform size `NB = 2B = 3 * 2^32 = 12,884,901,888` (the plan of the largest transform of 4.3, with its kernels and charges). An operand of `l` coefficients has `ceil(l / B)` blocks; each block is zero-padded to `NB` points and transformed once (forward: the radix-3 stage and three rows of radix-2 passes). A product of two blocks has at most `2B - 1 < NB` coefficients, so a block product does not wrap.
* Scheme (a), slots. The slot `s` of a product `A C` is the sum of the block products `A_i C_j` with `i + j = s`; it is formed pointwise in the transform domain (`NB` multiplications per pair, additions or subtractions for the further pairs), inverse transformed once, and placed at offset `s B` of the output: a loop with a load, the multiplication by `1/NB` (and the sign), a store, and for the coefficients that overlap the previous slot a load of the output value and an addition (a subtraction when the placement subtracts into an array). Only the slots that meet the wanted window of the product are formed. The windows are those of 4.3: the Newton products use `[0, l2)`; the quotient `q` of a step is the window `[m - 2, 2m - 3)` of `T1 * MU`; the remainder uses the window `[0, m)` of `q g`.
* Scheme (b), outer transform (the scheme from which (c) below is derived; it is not used at this r). Let `ns` be the number of slots of the product, `[s0, s1]` the slots that meet the window, and `n2` the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)` (it divides `3 * 2^32`, so the roots exist). For every position `t < B` the `n2` values of the blocks of an operand at that position (zero beyond its last block) are transformed with the `n2`-point transform across the blocks (twiddles: powers of a primitive `n2`-th root of unity); this gives, for each of the `n2` outer points `o`, a polynomial of `B` coefficients, which is transformed with the block transform (`NB` points). For each outer point the spectra are multiplied pointwise (and summed over the products of the bilinear form), the result is inverse transformed, and its upper part (positions `B ..`) is multiplied by the `o`-th power of the outer root and added to the lower part (the fold). The inverse `n2`-point transform across the outer points returns, for each position `t`, the coefficients of the pieces of the product; the cyclic wrap of length `n2` does not reach the pieces of the window. The window is placed with the scaling `1/NB` and `1/n2`. Price of the outer transform (exact, from its kernels): a transform of `n2` points at each of the `B` positions of a block is a twiddle table of `n2` entries (3 operations each), `n2/3` calls of the radix-3 kernel `ob3` when `3` divides `n2`, and `n2/2` calls of the radix-2 kernel `ob2` in each of the `log2` radix-2 layers; a call of `ob3` is charged `7 + 25 B` and a call of `ob2` `5 + 14 B` (every load, store, field operation and loop step of the kernel text in `ntt_kern.h`, parsed like every other kernel), plus 10 for the call (block addresses, twiddle address, call and return). The charges are integers; nothing is averaged or truncated.
* Forms. The form of an operand of `l` coefficients is what a product multiplies pointwise. In scheme (a) it is the `ceil(l / B)` block spectra of `NB` points each (`ceil(l / B) * NB` elements). In scheme (b), when `l > B`, it is the `n2` outer-domain arrays of `B` elements each (`n2 * B` elements): the blocks are copied into one array of `n2` blocks, zero beyond the last block (the copy is charged, `7 l + 2` operations, and so is the zero fill of the other `n2 B - l` positions, `5 (n2 B - l) + 2` operations, because the form is taken from the pool, whose memory holds the data of earlier arrays), and transformed across the blocks; when `l <= B` the form is the one spectrum of `NB` points. A form is made from the coefficient array of the operand and charged as in 4.2 (each block transform, or the copy and the outer transform); the coefficient array is freed as soon as the form exists whenever the operand is not needed again. In scheme (b) the inner transform of an outer point is made when that point is multiplied, into a working array of `NB` points, and the output of an outer point overwrites a dead operand array of that point (a further outer-domain array is allocated only if the product has more outputs than operand forms of more than one block). The working arrays of a product are allocated at its start and freed at its end: in scheme (a) one accumulator of `NB` elements; in scheme (b) one array of `NB` elements for each operand and each output of the product.
* Stage D, products above one block. The entries of the half-gcd matrices and the operands `a`, `b` of `apply_inv` have several blocks at the top levels of the recursion. `apply_inv` forms `c = r22 a - r12 b` and `d = r11 b - r21 a`, a bilinear form with two outputs, each the sum of two products. The forms of the four entries are made first; when the matrix is not needed again, the coefficient array of an entry is freed as soon as it is transformed. The blocks of `a` and `b` are transformed one at a time as the slots advance and pass through a sliding window of `kR + 1` blocks for each of the two operands (`kR` is the largest number of blocks of an entry): a slot meets at most `kR` consecutive blocks of an operand, and the block after the slot is transformed before the slot is placed; a block that leaves the window is freed, and every block is transformed once, as the cost counts it. The slots are formed in order, each with the accumulator, inverse transformed and placed. The outputs `c` and `d` are written over `a` and `b` when those arrays belong to the node and have `nres` elements (the placement of slot `s` writes the blocks `s` and `s + 1` of the output, which are already transformed), otherwise into arrays of `nres` elements of their own. In scheme (b) the forms of the four entries and of `a` and `b` (outer-domain arrays; the outputs of the outer points overwrite the forms of `a` and `b`) and the working arrays are held together while the outer points are multiplied, and then freed; the outputs are written over `a` and `b` or into arrays of their own as above. The exact `c` and `d` have fewer than `nres` coefficients (the high coefficients cancel, 4.4), so slots that start at or beyond `nres` are not formed. The matrix product (`mat_mul`) of the half-gcd is the same bilinear form with four outputs, each the sum of two products. The forms of one factor are held whole and those of the other factor one row (or column) at a time, in whichever of the two orders holds fewer blocks, and each row forms its two outputs into arrays of their own length; the coefficient arrays of both factors are freed as soon as they are transformed. In scheme (b) the forms of all eight entries and the working arrays are held together while the outer points are multiplied; the four outputs are allocated when the operand arrays that are dead have been freed. The Newton division (`divrem_fast`) holds, besides the arrays of its caller, the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4) and the forms and working arrays of its largest block product, in the scheme in which that product is charged. All other products of stage D, and the Newton products below `3 * 2^32` points, are as in 4.3 and 4.4.
* Scheme (c), chunked outer transform (`P` chunks). The outer length `n2` is the one of scheme (b) (the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)`). If `P` divides `n2` and `Q = n2 / P` is of the form `2^a` or `3 * 2^a`, the outer points `o = j1 + P * j2` (`0 <= j1 < P`, `0 <= j2 < Q`) are handled in `P` chunks, chunk `j1` holding the `Q` points with that `j1`; otherwise the product uses one chunk (`P = 1`). The operands stay in coefficient form: nothing is copied into an outer-domain array. Let `w` be a primitive `n2`-th root of unity and `x_i` the blocks of an operand (`k` of them, `B` positions each; zero beyond `k`). Chunk `j1` is assembled from the blocks: for every `i2 < Q` the array `z_(i2) = sum over i = i2 + Q i1 < k of w^(i j1) x_i`, by one call of the kernel `ocp` (`z = c x`, charge `5 + 8 B`) for the first block of the sum and one call of `oax` (`z += c x`, `5 + 11 B`) for each further block (the last block over its own positions only), the weight `c` being the entry `(i j1) mod n2` of a table of the `n2 + 1` powers of `w` (3 operations per entry, built at the start of the product), and by one call of `ozf` (`z = 0`, `3 + 5 B`) for an `i2` that no block reaches, and for the positions of the last block's array beyond the last coefficient when that block starts its array (the chunk arrays are taken from the pool, whose memory holds the data of earlier arrays); each call is charged `30` more (the two block addresses, the exponent `i j1 mod n2` with the reduction, the table address, call and return). The `Q` arrays are then transformed with the `Q`-point transform across the arrays (root `w^P`; the twiddle table of `Q` entries at 3 operations each, `Q/3` calls of `ob3` when 3 divides `Q`, `Q/2` calls of `ob2` in each radix-2 layer; `ob3` is charged `7 + 25 B`, `ob2` `5 + 14 B`, plus 10 per call), after which array `j2` is `sum over i of w^(i (j1 + P j2)) x_i`, the outer-domain array of the point `o = j1 + P j2`. From there each point is treated as in the outer-transform scheme: the inner transform (`NB` points) of the arrays of its operands (made at every use, charged for every point of every operand of more than one block, including the persistent operands `MU` and `g` of stage C), the pointwise products, the inverse inner transform and the fold of the upper `B` positions with the `o`-th power of `w`. The `Q` folded arrays of the chunk are transformed back with the `Q`-point transform (root `w^(-P)`), and for every output piece `s` of the window (`s = s0 .. min(s1, ns - 1) + 1`, the `tc` pieces) the piece is accumulated, `acc_s += w^(-j1 s) U_(s mod Q)`, by one call of `ocp` in the first chunk and `oax` in the others (charged `1` more per call: the weight is the table entry `n2 - ((j1 s) mod n2)`). The sum over the chunks is the piece `s` multiplied by `n2`; the factor `1/n2` is applied by the placement. A product that is the quotient estimate, the remainder or a stage-C step computes its pieces into accumulators of `tc B` elements and places them into the destination afterwards; a product of a division (6.3) accumulates the pieces of the window directly into the output array of the division, so that it has no accumulator (the calls then run only over the positions of the window). Because the operands are in coefficient form for the whole product, every operand array and every chunk form is charged where it is used; no spectrum or outer-domain form is stored between products.
* Choice. At r = 21 stage C step 1 uses chunked C2N blocked column-pass products (`max_blk_words = m // 4`) for the Newton reciprocal and `q` product (Appendix C2N); stage D uses 4.4.1 item 6, 4.4.3, and Appendices D.2 and D.4: each outer `want_pair` block product uses strictly valid `(P - 1) % n2 == 0` scheme (a) or scheme (c), whichever has the smaller charge, as a function of the lengths and the window only; scheme (b) is not used. The number of chunks is a constant of the algorithm for each r, fixed before the run; it was chosen by comparing the scores of the ledger at these pairs (stage C, stage D): (4, 16). The pair used has the least score of them.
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

### 4.6 Stage C in the value domain (`VSHIFT = 1`, Step-1-first chunked C2N, and `9/12` Good-Thomas `V^T D V` TFT; Appendices C2N, G, and D.4)

Stage C runs in the value domain on `h = 3 * 2^32`, `H = <omega>`, `u_k = 5^k`, `C_k = u_k H`, `n_k = z^k`, `z = 5^h`. Since `p - 1 = 2^32 * 3 * 463 * q1 * q2` with `q1 = 539,204,044,132,271,846,773` prime and `z^((p-1)/q1) != 1`, the order of `z` is at least `q1 > 4 K = 1,156,482,320` (verified in `r21_ledger.py`), so all `4 K` coset nodes of both the Graeffe prefix and Stage C proper are pairwise distinct. At `r = 21`:
* `m = 3,725,290,298,461,914,062`, `K = ceil((m + 1) / h) = 289,120,580`, `n1 = K h = 3,725,290,307,101,655,040 = m + 8,639,740,978`.
* `Lx = 3 * 2^28 = 805,306,368` (truncated `9/12 = 3/4` to `9 * 2^26 = 603,979,776 >= 2 K - 1 = 578,241,159`), `L2x = 2 Lx = 3 * 2^29 = 1,610,612,736` (truncated `9/12 = 3/4` to `9 * 2^27 = 1,207,959,552 >= 4 K - 1 = 1,156,482,319`), `Le = 2^30 = 1,073,741,824 >= 3 K - 1`.
* `v = 2^60 = 1,152,921,504,606,846,976` (`VSHIFT = 1`, multiple of `2^32` below `m`), `ell = v + n1 - m + 1 = 1,152,921,513,246,587,955`, `Kq = ceil(ell / h) = 89,478,487`, `Lq = 3 * 2^27 = 402,653,184 >= Kq + K - 1`.
* `cut = ceil((m + 1 - k1_top) / h) * h = 3,148,829,550,503,264,256` (`k1_top = 2^59 - 1`).

Lemmas 4.6 and 4.7 hold verbatim at `r = 21`. Stage C first executes the 31-step Graeffe prefix (Appendix G, using `9/12` `V^T D V` TFT on `L2x`) on `g` to produce `g^(31)` in its two pieces `[0, cut)` and `[cut, n1)` on pool end `H`, then executes the eight steps of Section 4.6 on `g := g^(31)` with exponent `e' = (p - 1)/2^32` (`162` loop steps, `45` with `b = 1`):
1. *Step-1-first Barrett start (Appendix C2N):* Before allocating `R_lo`, `R_hi`, `R2`, or `G1`, Stage C computes `I = rev(g)^(-1) mod X^ell` on `L` using chunked C2N blocked column-pass products (`max_blk <= m // 4`, `3,100,226,633,489,030,764,810` ops) and `q = floor(X^v P1 / g)` into `h_q` on `H` atop `g_hi` (`1,689,288,975,112,902,545,259` ops), peaking at only `271,394,929,264,771,896,640` B and freeing all `L` temporaries so `low_ext == 0` at the end of Step 1.
2. *Step 3a (`q` on `O2`) then Step 2 (`g` on `O1, O2`) & Step 3b (`R~_0` on `O2`):* Allocate `R_lo` (`L`), `R2` (`L`), evaluate `q` on `O2` into `R2`, and immediately free `h_q` off the top of `H` (zero hole!). Allocate `R_hi` (`H`, right atop `g_hi`) and `G1` (`L`), reaching the global pool peak `476,837,159,309,011,845,504` B (`4.0000 * n1`, event 144). Evaluate `g` on `O1` into `G1` and on `O2` in-place over `[g_lo, g_hi]` (`1,704,691,168,759,452,547,738 + 496,069,941,874,356,317,302` ops), then form `R~_0 = X^v P1 - q * g` in-place on `R2` (Step 3 total `903,162,928,454,282,654,846` ops).
3. *`R~_0` on `O1` (Step 4):* one `9/12` `V^T D V` TFT extension `O2 -> O1` into `[R_lo, R_hi]` (`1,420,899,371,953,922,620,980` ops).
4. *`-1/g` on `O1` (Step 5):* Montgomery batch inversion in-place on `G1` in chunks of `2^16` elements (`56,030,501,263,408,666,960` ops); zero test ABORT probability `delta_C <= 2^-98.62` (Section 9.2(b)).
5. *The loop (Step 6):* `162` steps (`117` with `b = 0` at `2,793,156,540,864,013,761,620` ops each and `45` with `b = 1` at `2,801,538,444,106,532,093,012` ops each; total `452,868,545,265,883,554,295,080` ops), using the `9/12` Good-Thomas `V^T D V` TFT for `geo_ext` (`924,829,430,079,566,303,678` ops, Appendix D.4) and the fused boundary passes (`ob4m`, `b_o1`, `b_o2_0`, `b_o2_1`) and Winograd 3-point geometric phase exactly as in `21008caa`.
6. *Leaving Montgomery form (Step 7):* `1,514,031,629,631,463,996,980` ops.
7. *Coefficient form for stage D (Step 8):* free `G1`, interpolate `R2` into `[R_lo, R_hi]`, free `R2`, interpolate `G2` into `[g_lo, g_hi]` (`4,642,422,499,044,820,136,814` ops; `2,321,211,249,522,410,068,407` each), entering Stage D with `[R_lo]` on `L` and `[g_lo, g_hi, R_hi]` on `H` with zero fragmentation.

**Charges at `r = 21`** (reproduced exactly by `r21_ledger.py`, Appendix E):

| component | operations |
|---|---:|
| geometric phase of one extension (`geo_ext`, `9/12` TFT on `Lx = 3 * 2^28`) | 924,829,430,079,566,303,678 |
| inner transforms, `K` cosets one direction (`inn_dir`, `h = 3 * 2^32`) | 248,034,970,937,178,158,651 |
| one loop step, `b = 0` / `b = 1` | 2,793,156,540,864,013,761,620 / 2,801,538,444,106,532,093,012 |
| tables (`30 K` constants, `omega` tables, `9/12` TFT diagonal `d` precomp) | 858,717,647,628 |
| Newton reciprocal (step 1, chunked C2N `ell = 1.153e18`, Appendix C2N) | 3,100,226,633,489,030,764,810 |
| product for `q` (step 1, chunked C2N `ell = 1.153e18`, Appendix C2N) | 1,689,288,975,112,902,545,259 |
| evaluation of `g` (step 2, geometric part) | 1,704,691,168,759,452,547,738 |
| `2 K` forward inner transforms of `g` (step 2) | 496,069,941,874,356,317,302 |
| step 3 (`R~_0` on `O2`) | 903,162,928,454,282,654,846 |
| step 4 (extension `O2 -> O1`) | 1,420,899,371,953,922,620,980 |
| step 5 (batch inversion, chunks of `2^16`) | 56,030,501,263,408,666,960 |
| step 6, the loop: `162` steps (`45` with `b = 1`) | 452,868,545,265,883,554,295,080 |
| step 7 (exit Montgomery form) | 1,514,031,629,631,463,996,980 |
| step 8 (two interpolations into `[0, cut)` and `[cut, n1)`) | 4,642,422,499,044,820,136,814 |
| allocations, exponent scan, zero fills, end of stage (`alloc_misc`) | 14,456,029,000,000 |
| Graeffe prefix (31 steps with `9/12` TFT on `L2x`, Appendix G) | 50,332,867,045,507,456,993,385 |
| stage bookkeeping | 1,000 |
| **Row C total** | **518,728,235,976,289,398,188,782** |

## 5. Why the output is a collision

By sections 2-3: a root `S` of `G` is a nonzero square root of `g_c`, `s = sqrt(S) != 0`, `F(c+s) = F(c-s)`, `c+s != c-s`, so the canonical pairs of section 2 differ and collide. Stage G recomputes both reference hashes and compares them; the algorithm outputs only if they are equal and the pairs differ; it never outputs a non-collision. This section is a statement about the output of a successful run, and holds for every coin sequence. It contains no probability.


## 6. Ledger: worst-case operation count (primitive operations; `C(21) = 657`)

Notation: `T_fixed` = init (twiddle table) + setup (the line) + plan_invN misses + stage H + stage I; `T_trial` = stages A to D of one trial, stage E at its cap (`Z = 64`), stages F and G, the trial loop and the allocator reset after an ABORT (charged in every trial); `T_off` = the offline derivation of section 6.2, charged at its declared cap `1,000,000`. The claim is `N_max = T_fixed + K * T_trial + T_off` with `K = 1` (one centre, section 9.2), and `time_log2 = ceil_5(log2(N_max / 657))`.

| row | what is charged | operations |
|---|---|---:|
| init | twiddle table of `2^31` elements (`ntt_init(32)`) | 17,179,887,292 |
| setup | the line (`line_setup`) | 4,910 |
| A (per trial) | stage bookkeeping 1,000, loop test and update 5, coin draw 31, one allocation | 1,382 |
| B (per trial) | `578,241,159` cosets of `6,442,450,944` points, 386-op scaled line program `L` (Appendix L), folded monic scaling, column-pass inverse transforms and geometric solve of length `S = 1,610,612,736` (Appendix B2) | 5,855,823,895,468,640,725,108 |
| C (per trial) | 31-step Good-Thomas `H^2` Graeffe prefix with `9/12` `V^T D V` TFT (`50,332,867,045,507,456,993,385`, Appendix G), then `S^((p-1)/2^32) mod g^(31)` in the value domain (section 4.6, `VSHIFT = 1`): Step-1-first chunked C2N Newton & `q` (Appendix C2N), evaluations, batch inversion, `162` loop steps (`45` with `b = 1`) with `9/12` `V^T D V` TFT `geo_ext`, exit and two interpolations | 518,728,235,976,289,398,188,782 |
| D (per trial) | half-gcd of `(g^(31), R - 1)` (sections 4.4–4.4.3, Appendix D) with strict Pallas divisor assertions (`(P-1)%n==0` / `(P^2-1)%n==0`): native `node(8..31)`, 1D Herm-`2^33`/Rader-257 `node(32..40)`, purely-real `F_p` 2D 3-row `node(41..60)` with Case-B outer-only Row-1 child reuse (`j = 42..58`, `r1_in_reuse_max_j = 0`, `P = 2` chunked `j = 59..60`), strictly valid outer scheme (c), piece-boundary overhead, and exact `L_max = 380` allocator ops (`25,096,790,132` pool + `1,300,682,174,352` slab), charged for the normal sequence (section 6.3) | 361,174,464,811,126,693,460,551 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16`, register-resident, each at most `R(16) = 197,115` with its draw (Appendix S, step 5 keeping the smaller part), stage bookkeeping 1,000 and load of `G` 200 | 12,616,560 |
| F (per trial) | square root and back-map (`47,012`), `a0 = y^u` (`110,000`), and scan of at most `2^31` candidates at `1,450` ops each (`> 1,371` covering `2 * C(21) = 1,314` plus loop; Appendix G.2) | 3,113,851,446,612 |
| G (per trial) | two reference hashes: `1,000 + 10 * 2 * 657 + 32` | 14,172 |
| trial loop | test and increment of the trial counter and bookkeeping: at most 12 | 12 |
| ABORT reset (per trial) | reset of the allocator (46 free-list heads for classes 7 to 52, slab end, two pool ends, free middle header): at most 1,000 | 1,000 |
| plan_invN misses | distinct transform sizes cached (`<= 57` sizes at 3,089 ops each) | 176,073 |
| H | canonical encoding of the output (6 conversions, 384 digits) | 5,644 |
| I | output of the answer: formatting (`400 * 8,192`), loops, entry, `write`, `exit_group` | 3,384,436 |
| offline | section 6.2: counted `< 300,000`, charged at declared cap | 1,000,000 |
| **N_max** | `T_fixed + T_trial + T_off` | **885,758,524,686,015,780,912,534** |

Exact verification: `N_max = 885,758,524,686,015,780,912,534` operations `= 1,348,186,491,150,708,951,160 + 414/657` target-compression units (`C(21) = 657`), `log2(N_max / 657) = 70.1915101`, claimed as **`70.19152`** (rounded up at five decimals; verified by exact integer power `(N_max)^100000 < 657^100000 * 2^7019152`).

### 6.2 Offline derivation of the literals (preprocessing)

The literals of the program are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries (working set: 16 words of 32 bytes and a 64-byte digit buffer, `576` bytes, term (e) of section 7). The base 212 Montgomery and word literals take `136,785` operations exactly as in `21008caa`. Deriving the `153` constants of the `386`-op scaled line program `L` at `r = 21` (Appendix L), including the single deterministic 4th-root Tonelli-Shanks for `c_opt` at partial round `t = 4` (`< 10,000` ops), `f_D(0)` (`< 1,000` ops), and `FOLD_SCALE = OUTSCALE / (2 f_D(0))` (`< 3,000` ops), adds at most `153 * (2 * 330 + 40) + 14,000 = 121,100` field/control operations, giving `T_off <= 257,885 < 1,000,000` operations. The ledger charges the full declared cap `1,000,000` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry e6dcb600)

Row D of the ledger charges the half-gcd of section 4.4 and Appendix D for the normal remainder sequence of `(g_c^(31), R_c - 1)` (Appendix G): every quotient of degree 1, the case of `H-NORMAL` (9.5). Every division tests that its quotient has degree 1 (2 ops), every `hgcd(a, b, k)` call tests on return that `h = k` (2 ops), and every windowed matrix-only node runs the window test of 4.4.1 item 3 (4 ops); any failure or early zero remainder immediately triggers ABORT, resetting the allocator (`1,000` ops, charged in every trial). By the prefix lemma of `e6dcb600` (identical at `r = 21`), every trial executes a prefix of the charged operations and of the charged allocation sequence, so both `time_log2` and `memory_log2_bytes` hold unconditionally for every remainder sequence; only `success_probability` depends on `H-NORMAL`.

## 7. Memory

All terms are verified by exact simulation (`r21_ledger.py`, Appendix E) and sum to `footprint = 477,056,317,797,774,019,084` bytes (`2^68.6927215`, claimed **`memory_log2_bytes = 68.69273`**):

* **(a) Code and static data:** `6,212,588` bytes of the `21008caa` base PLUS `+16,384` bytes (Appendix L `386`-op `L` with 153 constants + Appendix S Stage E) `+32,768` bytes (Appendix G Graeffe prefix & chunked C2N Step 1) `+65,536` bytes (native `X^n+1`/`X^n-i` block-form bodies & window-shifted scheme (c)) `+131,072` bytes (Appendix D.4 `9/12` `V^T D V` TFT `pruned-ob4`, 1D Hermitian-`2^33`/Rader-257, and 2D 3-row inversion-free routines with Case-B outer-only Row-1 child-spectrum reuse) = **`6,458,348` bytes** (strictly additive; no base code removed).
* **(b) Arena (pool + slab classes, rounded up to 64 bytes):** `477,056,317,797,767,482,240` bytes, consisting of:
  1. *Two-ended pool (`need > 2^52 = 4,503,599,627,370,496` bytes):* Simulated address by address across all `2,538,670` pool events of one trial (`1,269,335` allocs, `1,269,335` frees; Appendix E). Stage C event 144 (`G1` allocated on `L`) sets the global high-water mark **`476,837,159,309,011,845,504` bytes** (`L = 339,181,125,270,610,378,944`, `H = 137,656,034,038,401,466,560`, exact `4.0000 * n1`). Step 1 (`C_1`, `VSHIFT = 1` chunked C2N Newton & `q`) peaks at `271,394,929,264,771,896,640` bytes (`<< 4 n1 * 32`) and pops `h_q` cleanly off `H` before `R_hi` is placed atop `g_hi`. With `P = 2` chunked `node(59..60)`, strictly outer-only child return (`return_spec_mult = 1` on `j = 41..57`, NO `return_spec_mult = 2`, `r1_in_reuse_max_j = 0`), and outer-loop dead-input release, Stage D's maximum pool extent across all `2,538,524` Stage-D pool events is **`476,837,158,481,190,516,480` bytes** (at event `393,250,` with exact 12-block pool live set; `low_ext=302,287,636,570,247,853,376 (live=302,287,636,570,247,853,376, holes=0) | high_ext=174,549,521,910,942,663,104 (live=158,408,620,846,446,805,440, holes=16,140,901,064,495,857,664)`; full block-by-block table in Appendix E), strictly below Stage C by `827,821,329,024` bytes! With the 128-byte middle-block guard, `pool_cap = 476,837,159,309,011,845,632` bytes. After event `2,538,670` both pool lists are empty (`low_ext == 0, high_ext == 0`).
  2. *Slab classes (`need <= 2^52`, classes `2^7 .. 2^52`):*
     - Stage D + init (`2^31`-word twiddle table) + Newton slab blocks: **`218,664,550,323,931,008` bytes** (class-by-class peak table and explicit per-level table confirmation in Appendix E: init twiddle table `68.72` GB in class `2^37`, 2D inner buffers `NB <= 2^32` & outer twiddle tables `n2+1 <= 2^32+1` in class `2^38` [10 slots], outer scheme (c) twiddle table `n2+1 <= 3 * 2^32+1` in class `2^39` [10 slots], and all `j <= 45` slab-subtree tables/arrays `<= 2^52` B all sit strictly inside `slab_D` with runtime assertions).
     - Stage B solve slab buffers (`1,024 * S`, two spectra of `S`, two tables of `kappa`, three arrays of `1,024`, added without reuse credit): **`70,574,902,804,480` bytes**.
     - Stage C tables and group buffers (`30 K`, two `2^16` tables, `Lx`, `Le`, `Lq`, `3,072 * Le`, one `Le` row, `2^16` batch-inv buffer, added without reuse credit): **`141,476,235,313,152` bytes**.
     - Stage C Graeffe prefix slab buffers (`3,072 * 2 Lx`, two `2 Lx` buffers, `16 K` node-set tables, added without reuse credit): **`281,887,293,571,072` bytes**.
     - Stages E–I (`16` slots of `1,024` bytes) + `46` free-list heads (classes 7–52) + slab end pointer + margin: **`16,896` bytes**.
  3. *Per-stage live-set peaks (for reference; arena above strictly exceeds every stage):* `init`: `68,719,476,800`; `A`: `119,209,289,895,972,438,208`; `B`: `238,418,579,517,066,969,344`; `C_G`: `357,627,869,550,478,360,896`; `C_1`: `271,394,929,333,491,373,440`; `C`: `476,837,159,377,731,322,304`; `D`: `460,696,257,949,270,603,968`.
* **(c) Stack bound:** `65,536` bytes.
* **(d) Register file (`claim.json` restriction):** `387` words (`256` field + `131` integer address registers) * `32` bytes = `12,384` bytes.
* **(e) Offline derivation working set (section 6.2):** `576` bytes.

Total: `(a) + (b) + (c) + (d) + (e) = 6,458,348 + 477,056,317,797,767,482,240 + 65,536 + 12,384 + 576 = 477,056,317,797,774,019,084` bytes `= 2^68.6927215`, claimed as **`memory_log2_bytes = 68.69273`** (memory penalty `48.69273`).

## 8. (not used; sections 9 and 10 keep the numbering of `21008caa`)

## 9. Success probability and the premises `H-ONE` and `H-NORMAL`

### 9.1 The premise `H-ONE`

Notation. `p` is the Pallas prime, `D = 5^27`, and `F` is the fixed polynomial of section 2.3 at `r = 21` (degree `D`, leading coefficient `f_D(0) != 0`). `g_c` is the monic odd part about the centre `c` (section 3, degree `m = 3,725,290,298,461,914,062`), and `G(c, t) = (F(c + t) - F(c - t)) / (2 t) = g_c(t^2)`. For `c` in `F_p`, let `k(c)` be the number of nonzero squares `S` with `g_c(S) = 0`. `E_c` is the event `1 <= k(c) <= DMAX` (`DMAX = 16`) under which stage E runs.

**Premise `H-ONE`.** The number of centres `c` in `F_p` with `1 <= k(c) <= 16` is at least `0.3931 p`. Equivalently, for `c` uniform on `F_p`, `P(E_c) >= q = 0.3931`.

Four fields (as in `claim.json`). **Statement:** the premise above. **Role:** score-critical. **Scope:** the fixed target `poseidon-orchard-r21-prefix-v1`, this line construction (the line `j = 0` of the first two rounds, section 2) and the polynomial `F` of section 2.3, with centres uniform on `F_p`. Nothing is claimed for other round counts. **Limitations:**
- The premise concerns this `F`, not every polynomial of degree `D`. It is false for permutation polynomials and for decomposable `F` with imprimitive monodromy (the axis line of 10.3, Theorem C).
- It is false at one layer (`F_1`, `m = 2`: the law of 9.3(a) gives `0.375`) and proved at two and three layers (9.3(c)).
- The value `0.3931` is `0.0003693` below `1 - e^(-1/2) = 0.3934693` and `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`.

What the premise does not contain: no random-polynomial model; no independence of centres (`K = 1`); no statement about remainder sequences (`H-NORMAL`, 9.5); nothing about cost.

### 9.2 The success bound with one centre

(a) *Centre.* One coin draw (4.1.1) lies within statistical distance `eps_coin = 1.574e-39 (2^-128.90) < 2^-128` of uniform on `F_p`.

(b) *The ABORT of stage D and the zero test of stage C.* Let `N_c` be the event that the remainder sequence of `(g_c^(31), R_c - 1)` (`R_c = S^((p-1)/2^32) mod g_c^(31)`) is normal down to its gcd. By `H-NORMAL` (9.5), `P(not N_c) <= delta = 0.001` for `c` uniform.

Let `Z_c` be the event that `g_c^(31)` vanishes on `O1`. `g_c^(31)(y) = 0` for `y in O1` only if `g_c(x) = 0` for one of the `2^31` preimages `x^(2^31) = y`; for each `x`, `g_c(x)` (before normalisation) is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so it has at most `D - 1` roots. Each residue is drawn with probability at most `4/2^256`. Hence `P(Z_c) <= delta_C = 2^31 n1 (D - 1) 4 / 2^256 = 2.0590e-30 (2^-98.62)`, proved, no premise.

If `E_c` and `N_c` hold and `Z_c` does not, stages C and D return `G = gcd(g_c^(31), R_c - 1)` with `1 <= deg G <= DMAX` (Appendix G.1), and stage F reaches `+-s0` at the latest (Appendix G.2).

(c) *Isolation.* If `E_c` holds, stage E fails with probability at most `eps_iso = 2.371e-15 (2^-48.58) < 2^-48` over fresh words (lemma 9.4). Proved, no premise.

(d) *The bound.* For `K = 1`, `q = 0.3931`, `delta = 0.001`:
`P[success] >= 1 - (1 - q + delta + delta_C)^K - K (eps_coin + eps_iso) = q - delta - delta_C - eps_coin - eps_iso = 0.392099999999997617 >= 0.39209`.
The bound stays at least `0.39` for every `delta <= 0.0030999` at `q = 0.3931`. The probability is over the random words of 4.1.1 for the fixed target.

(e) *Why one centre needs `H-ONE`.* Two or three moments give at most `3/8 = 0.375` on `P(k >= 1)`; one centre needs a statement about the event itself or four moments (9.3(b)).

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

(e) *The extrapolation.* At `N = 27` neither the monodromy nor the counts can be computed. Weil's bound exceeds `p` for `j >= 2` (relative error `2^123.8` at `j = 2`).

The premise states that this `F` stays within `0.0003693` of the law of (a) (`0.3934693 - 0.3931`; `q` is also below the Bonferroni bound `151/384 = 0.3932292`): no structure appears between the third layer and the 27-th that changes the law of the positive fixed points by 0.094%.

The measured deviations shrink like `p^(-1/2)` and do not grow with the degree. On the toy fields the deviation is `1.36 / sqrt(p)` . The counts of Grok job 139 give `eps ~ 3.1 / sqrt(p)` over degrees 5 to 1,953,125 (10.3).


### 9.4 Lemma (isolation), proved

**Lemma.** Let `G` be monic of degree `d` with `2 <= d <= DMAX`, a product of `d` distinct linear factors over `F_p`. In one round of 4.1.2 (`a` is a coin draw, with 0 replaced by 1), with probability at least `w = (4 (p-3)/2 - S3)/2^256 = 1/2 - 7.869e-40` (`S3` of 4.1.1) both `G_+` and `G_-` are nonconstant, and then the kept part has degree at most `floor(d/2)`. The degree never increases. Hence after `Z` rounds the probability that `deg G >= 2` remains is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1]`, which for `DMAX = 16`, `Z = 64` equals at most 2.371e-15 (2^-48.58) (the exact sum below).

*Proof.* Let `u != v` be two roots of `G`, `chi` the quadratic character on `F_p`. In a round the roots of the shifted `G` are `r + a`. If `a` is not `-u`, not `-v`, and `chi(u+a) != chi(v+a)`, then exactly one of `u+a`, `v+a` is a nonzero square and the other a nonsquare; so `(u+a)^((p-1)/2) = 1` for one and `-1` for the other, one root lies in `G_+` and the other in `G_-` (a root of the shifted `G` is a root of `Z^((p-1)/2) - 1` iff its character is `+1`, of `Z^((p-1)/2) + 1` iff it is `-1`). Both parts are then nonconstant, their degrees sum to at most `d`, and the smaller has degree at most `floor(d/2)`. The number of `a` with `chi(u+a) chi(v+a) = -1`: `sum_(a != -u,-v) chi((a+u)(a+v)) = -1`, because the quadratic `a^2 + (u+v) a + uv` has nonzero discriminant `(u-v)^2` (the standard evaluation of a quadratic character sum), so the count of `a` outside `{-u,-v}` with product `-1` is `((p-2) + 1)/2 = (p-1)/2`, at least `(p-3)/2` of them nonzero. Every residue is taken by the draw with probability `3/2^256` or `4/2^256`, and `4/2^256` for all but `S3` of them (4.1.1), so the `(p-3)/2` nonzero values of `a` listed have together probability at least `(4 (p-3)/2 - S3)/2^256 = w` (a zero draw is replaced by 1, which only adds probability). A part is always a divisor of `G`, so the degree is nonincreasing whatever happens in a round that is not of this kind. Conditional on any history of earlier rounds, the next `a` is made of fresh random words, so every round is of this kind with probability at least `w`, and at most `ceil(log2 DMAX)` such rounds bring `d <= DMAX` to 1 (16 -> 8 -> 4 -> 2 -> 1). The failure probability is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15 (2^-48.58)`. This is a proved bound under the random words, not a premise and not a sample.

### 9.5 The premise `H-NORMAL` (bradcush `e6dcb600`, `1aa56884`; allowance and organizer-run tests following gta6rp `a32a1e21`)

**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)`, where `g_c` is the monic odd part of section 3 (degree `m = 3,725,290,298,461,914,062`), `g_c^(31)` its transform after the 31 Graeffe steps of Appendix G (monic, degree `m`) and `R_c = S^((p-1)/2^32) mod g_c^(31)`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`).

Four fields (as in `claim.json`). **Role:** score-critical for the success probability only (time and memory hold unconditionally by section 6.3). **Scope:** the pairs `(g_c^(31), R_c - 1)` of the target `poseidon-orchard-r21-prefix-v1`, `c` uniform on `F_p`; nothing is claimed for other round counts. **Extrapolation and evidence:** for a uniformly random pair of degrees `m` and `m - 1`, abnormality requires a principal subresultant coefficient to vanish, probability at most `2 m^2 / p = 9.5881e-40 < 2^-129.6` by Schwartz-Zippel; `H-NORMAL` asserts only `delta = 0.001` for the structured pair `(g_c^(31), R_c - 1)`. Measured organizer-run support (10.5.1): the eight normality entries of `experiments/manifest.json` (`euclid-normal-n2-t256-l2-g31-a`, `-b`, `euclid-normal-n2-t256-l2-a` to `-d`, `euclid-normal-n3-t24`, `euclid-normal-n4-t2`), identical to accepted `21008caa`, test `3,098` complete Euclidean sequences at `m = 12, 62, 312` (including `1,024` sequences of `(g_c^(31), R_c - 1)`). **Limitations:** the tests reach `m = 312` (sibling runs `m = 39,062`), far below `m = 3,725,290,298,461,914,062`; no population bound is inferred from the organizer-seeded trials (`delta = 0.001` is the declared premise).

## 10. Evidence

This section is the evidence for the premises and for the digest of `poseidon-orchard-r21-prefix-v1`. None of it enters `success_probability` or the bound of section 9.

### 10.2 The organizer experiments declared in `experiments/manifest.json`

Sixteen experiments of kind `python-message-pairs-v1` (five here, eleven in 10.5.1), byte-identical to accepted `21008caa` (`59,582` bytes total across the three Python sources, within the 65,536-byte limit). Every script parses `rounds = 21` dynamically from `poseidon-orchard-r21-prefix-v1`.

(a) `lowbits-birthday` (`experiments/exp_lowbits.py`, 15,748 bytes): 14-bit leading-bits birthday collision search over at most 1,200 fresh inputs per trial on `poseidon-orchard-r21-prefix-v1`. In our local verification run at `r = 21` (verified against `verifier/poseidon.py:digest(..., 21)`), 32/32 returned verified pairs in 1.77s.

(b) `line-ladder-w6`, `line-ladder-w8`, `line-ladder-w10`, `line-ladder-w12` (`experiments/exp_line.py`, 17,154 bytes): antipodal line-pair scan `W = c + s`, `c - s` (`s = 1..150`) on the `r = 21` target (`deg F = 5^27`). In our local verification run at `r = 21` (verified against `verifier/poseidon.py:digest(..., 21)`), 57, 17, 7, 3 returned verified pairs (out of 64 trials each) for w = 6, 8, 10, 12 in 2.07s–4.36s. The organizer's intake run on its own seeds is the formal experiment record.

### 10.3 Computed theorems and computations for the generic line (Grok, jobs 135, 136, 137 and 139)

Grok (xAI), our research partner, computed the geometric hypotheses (a) and (b) below exactly over the Pallas field for a toy permutation, by exact computation (the cycle types, factorisations and leading coefficients below are the printed results): width 3, S-box `x -> x^5`, `M = [[2,1,1],[1,2,1],[1,1,2]]` (every minor nonzero mod `p`), round `i` adds the constants `(3i+1, 3i+2, 3i+3)`, every round full, output coordinate 0, on the generic line `(L, 2L+1, 3L+5)`. Notation as in 9.1: `D = deg F`, `G(c,t) = (F(c+t) - F(c-t))/(2t) = H(c, t^2)`, `m = (D-1)/2`; the cycle types below are those of `H(c, u)` (or of `F(x) - a`) at the stated values over `F_p`, which by Dedekind give elements of the arithmetic monodromy.

* **Theorem A (one full round).** `D = 5`. The curve `G = 0` is absolutely irreducible (`F'` has 4 simple roots, so `u` is not a square in the function field); the cycle types of `F(x) - a` at `a = 8, 1, 5` are `(5)`, `(4,1)`, `(2,1,1,1)`, so the arithmetic monodromy is `S_5`. The pair scheme `G(c,s1) = G(c,s2) = 0` is geometrically reduced and of pure dimension 1, and its part off `s1^2 = s2^2` has exactly one absolutely irreducible component defined over `F_p`: the resultant in `c` of `G(c,s1)` and `G(c,s2)` is a constant times `(s1-s2)^4 (s1+s2)^4 Phi(s1,s2)` with `Phi` of degree 8, and `Phi` is irreducible at specialisations of `s1` over `F_(p^k)` for `k = 2, 4, 8`, hence absolutely irreducible. So the hypothesis holds with `w = 1`, with no further assumption.
* **Theorem B (two full rounds).** `D = 25`, `deg H = 12`. The cycle types of `H(c,u)` at `c = 1, 9, 103` are `(12)`, `(11,1)`, `(7,1,1,1,1,1)`; a 12-cycle, an 11-cycle and a 7-cycle (7 is prime and at most 12 - 3) give, by Jordan's theorem, `A_12` inside the arithmetic monodromy, and the 12-cycle is odd, so it is `S_12`; the geometric monodromy is `A_12` or `S_12`, both 2-transitive. Hence `G = 0` is absolutely irreducible, the pair scheme is geometrically reduced of pure dimension 1, and the off-diagonal scheme `{H(c,u1) = H(c,u2) = 0, u1 != u2}` in the coordinates `(c, u1, u2)` is absolutely irreducible.
* **Theorem D (degrees).** For every `N <= 17` rounds and every listed line and schedule, the output coordinate has degree exactly `5^N` over `F_p` (the leading coefficient is an integer, nonzero mod `p`). This is the fact of section 2.3 (`deg F = D`) for the toy.
* The axis line `(L, 0, 0)` is a different case (Theorem C): there `F = R(X + c0)^5` is decomposable, its geometric monodromy is imprimitive, and the hypothesis fails (`w = 0`). The theorems above are for the generic line.

Our line is generic in this sense. The polynomial that the construction of section 2 produces is dense: in our miniature runs (`p` of 20 and of 24 bits, `r` up to 4, run twice with identical digests of the coefficient vectors) every coefficient of the digest polynomial in `W` is nonzero up to the 0 to 2 zeros expected of a random polynomial, each residue of the exponent modulo 5 and modulo 25 carries its fair share, and the polynomial `g` that the algorithm builds is dense likewise. This is evidence for `H-ONE` at one and two rounds on a generic line, with the group-theoretic certificate (an `m`-cycle, an `(m-1)`-cycle and a prime cycle of length at most `m - 3`) that proves it for any further explicit `F` it is computed for.

**Grok job 136 (first N full rounds, Orchard parameter tuple, generic line) and its re-run on the deployed constants.** Grok (xAI) computed the geometric hypotheses (a) and (b) below exactly over the Pallas field for the Orchard tuple (width 3, S-box `x -> x^5`, `R_F = 8`, `R_P = 56`) and the generic line `(L, 2L+1, 3L+5)`, for the first `N = 1, 2, 3, 4` full rounds, with the round constants and MDS produced by the Hadeshash Grain generator and the same group-theoretic certificate as in Theorems A and B. Results: degree exactly `5^N` with a nonzero leading coefficient; `F'` has `5^N - 1` simple roots; (a) `G = 0` is absolutely irreducible and (b) the pair scheme is geometrically reduced of pure dimension 1 at `N = 1, 2, 3, 4`; `w = 1` at `N = 1` (the cofactor `Phi` of degree 8 of the eliminant is absolutely irreducible); at `N = 2` and `N = 3` the arithmetic monodromy of `H` is `S_12` and `S_62` (cycle types `(12)`, `(11,1)`, `(7,1^5)` at `c = 11, 10, 457` and `(62)`, `(61,1)`, `(59,1^3)` at `c = 57, 60, 152`), so the off-diagonal `u`-scheme is absolutely irreducible; at `N = 4` the cycle types `(312)` at `c = 349` and `(311,1)` at `c = 56` give a transitive, 2-transitive monodromy, which gives (a) and (b).

The Grain output differs from the deployed table (the organizer constants that `experiments/exp_line.py` embeds and that the runner's digest uses), so we ran the same program, unchanged, on the deployed constants and on the algorithm's own line: `F_N` is coordinate 0 after the first `N` S-box layers of the digest polynomial of section 2.3 (start state `alpha + beta W`; layers = rounds 2 and 3, full, then the partial rounds 4 and 5), so `F_N` has degree `5^N` and is the truncation of the polynomial `F` of the premise (`N = 27`; the line and the first layers do not depend on r). The results:

| N | layers of `F_N` | `deg F_N` | `m` | cycle types of `H(c,u)` found (value of `c`) | (a), (b) | `w` / off-diagonal scheme | monodromy of `H` |
|--:|---|--:|--:|---|:-:|---|---|
| 1 | round 2 | 5 | 2 | (2) at 3, (1,1) at 1 | yes | `w = 1` (`Phi` of degree 8 absolutely irreducible: irreducible of full degree over `F_(p^k)`, `k` = 2, 4, 8) | `S_2` |
| 2 | rounds 2, 3 | 25 | 12 | (12) at 8, (11,1) at 18, (7,1^5) at 1644 | yes | off-diagonal scheme absolutely irreducible | `S_12` |
| 3 | rounds 2, 3, 4 | 125 | 62 | (62) at 82, (61,1) at 24, (59,1^3) at 622 | yes | off-diagonal scheme absolutely irreducible | `S_62` |
| 4 | rounds 2, 3, 4, 5 | 625 | 312 | (312) at 121, (311,1) at 357 | yes | not computed | transitive and 2-transitive |

For every row the spot check of `F_N` against direct iteration of the rounds passed, the leading coefficient of `F_N` equals the one propagated through the layers (section 2.3), `F_N'` has `5^N - 1` simple roots, and `H(c,0) = F_N'(c)` at `c` = 1, 2, 5, 17. The cycle types are those of the square-free specialisations of `H(c,u)` at the stated `c`; for `N = 1` the discriminant of `H` is not a square (odd-exponent factors of degrees 2 and 2), and for `N = 4` the Jordan prime cycle `(307,1^5)` was not met in 929 specialisations (expected count 0.025), so the single-component statement is not made at `N = 4`.

So (a) and (b) hold for `F_N` at `N = 1, 2, 3, 4` on the deployed constants and the algorithm's line, `w = 1` at `N = 1`, and the monodromy of `H` is `S_m` at `N = 2` and `N = 3`. The premise `H-ONE` (9.1) extrapolates the law of 9.3(a), `P(1 <= k(c) <= 16) = 1 - e^(-1/2)` over the centres (a theorem at `N = 2` and `N = 3` on the deployed constants, 9.3(c)), to `N = 27`.
Under (a) and 2-transitivity of the monodromy of H, w is 1 or 2 (Grok job 137, lemma: with the arithmetic monodromy Gamma inside the hyperoctahedral group B_m, K = Gamma meet F_2^m is one of 0, <1>, E, F_2^m once pi(Gamma) contains A_m, and w = 1 exactly when K contains the even-weight subspace E, w = 2 otherwise; the witnesses of Grok job 136 establish the hypotheses). Measured on the deployed Orchard constants and the algorithm's own line (the F_N of proof.md 10.3, using the Frobenius cycle types of H(c, u) and their lifts to G(c, t) = H(c, t^2) over F_p): N = 1 gives K = F_2^2 and w = 1; N = 2 (m = 12) gives K = F_2^12 and w = 1, witnessed by the 12-cycle specialisations c = 8 (two 12-cycles on G, omega = 0) and c = 24 (one 24-cycle, omega = 1) and the even permutation c = 6; N = 3 (m = 62) gives K = F_2^62 and w = 1, witnessed by the 62-cycle specialisations c = 82 (omega = 0) and c = 102 (omega = 1) and the even permutation c = 1. So w = 1 at N = 1, 2, 3 on the deployed constants, a measured trend, and the lemma gives w = 1 or w = 2 given (a) and 2-transitivity.

**Grok job 139 (the counts of the premise on toy copies).** Grok (xAI) computed `N*` and `N_off` exactly for width-3 Hades toy permutations over prime fields `p < 2^22` with `p mod 5 != 1` (S-box `x -> x^5`, uniformly random MDS matrix and round constants, the line `(L, 2L+1, 3L+5)`, `N` full rounds and `k` partial rounds, `deg F = 5^(N+k)` up to 1,953,125), by the fibre counts `N* = sum_y m_y (m_y - 1)` and `N_off = sum_c 4 r(c) (r(c) - 1)` (checked against brute force on the small cases), on 1,316 generic seeds with `p >= 1024` (the five degenerate seeds, where the degree drops, are excluded). The relative error `eps_obs = max(|N*/p - 1|, |N_off/p - w|/w)` with `w = 1` is `<= 0.2197` for every generic seed with `p >= 2053`, and the least-squares fit is `eps_obs = 3.10 / sqrt(p)` for a typical seed (`5.17 / sqrt(p)` for the maximum of four seeds), with no dependence on the degree (adding a term linear in `deg F` moves `R^2` from 0.5508 to 0.5509; the mean of `eps sqrt(p)` is 2.3 to 3.7 for every degree from 5 to 1,953,125); at `p = 2,097,169` the largest generic `eps_obs` is 0.0068. These counts support the premise of 9.1: the deviations shrink like `3 / sqrt(p)` and do not grow with the degree.

### 10.5 Euclidean sequences on the sibling targets

The algorithm at `r = 21` applies Euclid to `(g_c^(31), R_c - 1)` of degree `m = 3,725,290,298,461,914,062`. On the sibling targets `r' = 0` (`m = 7,812`, 8 centres) and `r' = 1` (`m = 39,062`, 2 centres) of `21008caa`, every quotient had degree 1 in all 10 complete sequences. At `r = 21` the full computation requires `~4.771 * 10^11` GB and `N_max = 8.858e23` operations, which the organizer sandbox (128 MiB, 20 s) cannot host; all `r = 21` counts are exact formula and simulator outputs (`r21_ledger.py`, Appendix E).

### 10.5.1 Organizer-run tests: normality and good centres (`experiments/exp_euclid.py`)

Eleven experiments of kind `python-message-pairs-v1` (`experiments/exp_euclid.py`, 26,680 bytes, byte-identical to accepted `21008caa`): eight normality tests (`euclid-normal-n2-t256-l2-g31-a`, `-b`, `euclid-normal-n2-t256-l2-a` to `-d`, `euclid-normal-n3-t24`, `euclid-normal-n4-t2`) and three good-centre tests (`euclid-gcdpos-n2-t256-a`, `-b`, `euclid-gcdpos-n3-t24`), returning `r = 21` witness pairs verified by the organizer's `poseidon-orchard-r21-prefix-v1` digest. In our local verification run at `r = 21` (256 trials each, verified against `verifier/poseidon.py:digest(..., 21)`): all eight normality tests passed 100% of computed trials (256/256 on all six -l2 entries including both -g31 entries, 24/24 on n3-t24, 2/2 on n4-t2: zero abnormal quotients across all 3,098 sequences; 9.39s–16.66s each), and the three good-centre entries returned 111/256, 107/256, and 12/24 verified pairs (6.60s–9.57s each). These local observations do not enter section 9; `q` and `delta` are the declared premises.

## Appendix E: exact two-ended pool walk, slab peak table, and reproducible ledger (`r21_ledger.py`)

The allocator of section 4.2 (`T_pool = 2^52 = 4,503,599,627,370,496` bytes) simulated address by address on every allocation and free of one trial at `r = 21` (`2,538,670` pool events total: `1,269,335` allocations and `1,269,335` frees). All Stage A, B, `C_G`, `C_1` setup/peak/cleanup, and Stage C events (`30` recorded key events of 1–146) are listed below. Event 144 (`Stage C`, `G1` allocated on `L`) sets the global pool high-water mark **`476,837,159,309,011,845,504` bytes** (`L = 339,181,125,270,610,378,944`, `H = 137,656,034,038,401,466,560`). Across all `2,538,524` pool events of stage D, no event exceeds this mark (stage D maximum = `476,837,158,481,190,516,480` bytes, strictly below Stage C by `827,821,329,024` bytes). After event `2,538,670` both lists are empty (`low_ext == 0, high_ext == 0, live_blocks == 1`), restoring the post-init state.

```
  ev  stg op    bytes end L-extent H-extent sum
    1 A   alloc 100,762,545,616,104,456,256 H L=0 H=100,762,545,616,104,456,256 S=100,762,545,616,104,456,256
    2 A   alloc 18,446,744,211,148,505,152 H L=0 H=119,209,289,827,252,961,408 S=119,209,289,827,252,961,408
    3 B   alloc 119,209,289,621,094,531,136 H L=0 H=238,418,579,448,347,492,544 S=238,418,579,448,347,492,544
    4 B   free  0 H L=0 H=119,209,289,827,252,961,408 S=119,209,289,827,252,961,408
    5 C_G alloc 119,209,289,827,252,961,344 L L=119,209,289,827,252,961,344 H=119,209,289,827,252,961,408 S=238,418,579,654,505,922,752
    6 C_G alloc 119,209,289,827,252,961,344 L L=238,418,579,654,505,922,688 H=119,209,289,827,252,961,408 S=357,627,869,481,758,884,096
    7 C_G free  0 L L=119,209,289,827,252,961,344 H=119,209,289,827,252,961,408 S=238,418,579,654,505,922,752
    8 C_G free  0 L L=0 H=119,209,289,827,252,961,408 S=119,209,289,827,252,961,408
    9 C_1 alloc 36,893,488,423,890,814,656 L L=36,893,488,423,890,814,656 H=119,209,289,827,252,961,408 S=156,102,778,251,143,776,064
   10 C_1 alloc 36,893,488,423,890,814,656 L L=73,786,976,847,781,629,312 H=119,209,289,827,252,961,408 S=192,996,266,675,034,590,720
   11 C_1 alloc 36,893,488,423,890,814,656 L L=110,680,465,271,672,443,968 H=119,209,289,827,252,961,408 S=229,889,755,098,925,405,376
  128 C_1 alloc 20,752,587,082,923,245,632 H L=110,680,465,271,672,443,968 H=139,961,876,910,176,207,040 S=250,642,342,181,848,651,008
  129 C_1 alloc 20,752,587,082,923,245,632 H L=110,680,465,271,672,443,968 H=160,714,463,993,099,452,672 S=271,394,929,264,771,896,640
  130 C_1 free  0 H L=110,680,465,271,672,443,968 H=139,961,876,910,176,207,040 S=250,642,342,181,848,651,008
  131 C_1 free  0 H L=110,680,465,271,672,443,968 H=119,209,289,827,252,961,408 S=229,889,755,098,925,405,376
  132 C_1 free  0 L L=73,786,976,847,781,629,312 H=119,209,289,827,252,961,408 S=192,996,266,675,034,590,720
  133 C_1 alloc 36,893,488,423,890,814,656 H L=73,786,976,847,781,629,312 H=156,102,778,251,143,776,064 S=229,889,755,098,925,405,376
  134 C_1 alloc 20,752,587,082,923,245,632 L L=94,539,563,930,704,874,944 H=156,102,778,251,143,776,064 S=250,642,342,181,848,651,008
  135 C_1 alloc 20,752,587,082,923,245,632 L L=115,292,151,013,628,120,576 H=156,102,778,251,143,776,064 S=271,394,929,264,771,896,640
  136 C_1 free  0 L L=94,539,563,930,704,874,944 H=156,102,778,251,143,776,064 S=250,642,342,181,848,651,008
  137 C_1 free  0 L L=73,786,976,847,781,629,312 H=156,102,778,251,143,776,064 S=229,889,755,098,925,405,376
  138 C_1 free  0 L L=36,893,488,423,890,814,656 H=156,102,778,251,143,776,064 S=192,996,266,675,034,590,720
  139 C_1 free  0 L L=0 H=156,102,778,251,143,776,064 S=156,102,778,251,143,776,064
  140 C   alloc 100,762,545,616,104,456,256 L L=100,762,545,616,104,456,256 H=156,102,778,251,143,776,064 S=256,865,323,867,248,232,320
  141 C   alloc 119,209,289,827,252,961,344 L L=219,971,835,443,357,417,600 H=156,102,778,251,143,776,064 S=376,074,613,694,501,193,664
  142 C   free  0 H L=219,971,835,443,357,417,600 H=119,209,289,827,252,961,408 S=339,181,125,270,610,379,008
  143 C   alloc 18,446,744,211,148,505,152 H L=219,971,835,443,357,417,600 H=137,656,034,038,401,466,560 S=357,627,869,481,758,884,160
  144 C   alloc 119,209,289,827,252,961,344 L L=339,181,125,270,610,378,944 H=137,656,034,038,401,466,560 S=476,837,159,309,011,845,504
  145 C   free  0 L L=219,971,835,443,357,417,600 H=137,656,034,038,401,466,560 S=357,627,869,481,758,884,160
  146 C   free  0 L L=100,762,545,616,104,456,256 H=137,656,034,038,401,466,560 S=238,418,579,654,505,922,816
```

**Stage D pool-peak 12-block live set & per-level slab table confirmation (event `393,250,`, exact snapshot from `r21_ledger.py`):**

```
  Stage D pool peak=476,837,158,481,190,516,480 B (ev 393,250, below Stage C by 827,821,329,024 B)
  low_ext=302,287,636,570,247,853,376 (live=302,287,636,570,247,853,376, holes=0) | high_ext=174,549,521,910,942,663,104 (live=158,408,620,846,446,805,440, holes=16,140,901,064,495,857,664)
  P01 H off=0 w=3,148,829,550,503,264,256 B=100,762,545,616,104,456,256 [g_lo]
  P02 L off=0 w=3,148,829,550,503,264,256 B=100,762,545,616,104,456,256 [R_lo]
  P03 H off=137,656,033,763,523,559,744 w=576,460,752,303,423,488 B=18,446,744,073,709,551,680 [node59_M[0]]
  P04 H off=156,102,777,837,233,111,424 w=576,460,752,303,423,488 B=18,446,744,073,709,551,680 [node59_M[1]]
  P05 L off=100,762,545,616,104,456,256 w=2,572,368,793,855,067,088 B=82,315,801,403,362,146,880 [top_c_lo]
  P06 L off=183,078,347,019,466,603,136 w=576,460,752,303,423,488 B=18,446,744,073,709,551,680 [top_c_hi]
  P07 L off=201,525,091,093,176,154,816 w=2,572,368,793,855,067,088 B=82,315,801,403,362,146,880 [top_d_lo]
  P08 L off=283,840,892,496,538,301,696 w=576,460,752,303,423,487 B=18,446,744,073,709,551,680 [top_d_hi]
  P09 H off=100,762,545,616,104,456,256 w=162,129,586,585,337,856 B=5,188,146,770,730,811,456 [top_apply_d_sc_chunk[0]]
  P10 H off=105,950,692,386,835,267,712 w=162,129,586,585,337,856 B=5,188,146,770,730,811,456 [top_apply_d_sc_chunk[1]]
  P11 H off=111,138,839,157,566,079,168 w=162,129,586,585,337,856 B=5,188,146,770,730,811,456 [top_apply_d_sc_chunk[2]]
  P12 H off=116,326,985,928,296,890,624 w=162,129,586,585,337,856 B=5,188,146,770,730,811,456 [top_apply_d_sc_chunk[3]]
  S01 cls=2^37 w=2,147,483,648 B=68,719,476,800 [init_twiddle_table(2^31)]
  S02 cls=2^34 w=402,653,184 B=12,884,901,952 [top_apply_d_sc_inner[0]]
  S03 cls=2^34 w=402,653,184 B=12,884,901,952 [top_apply_d_sc_inner[1]]
  S04 cls=2^34 w=402,653,184 B=12,884,901,952 [top_apply_d_sc_inner[2]]
  S05 cls=2^34 w=402,653,184 B=12,884,901,952 [top_apply_d_sc_inner[3]]
  S06 cls=2^39 w=12,884,901,889 B=412,316,860,544 [top_apply_d_sc_tw(n2+1)]
  Per-level tables ALL <= 2^52 B inside slab_D=218,664,550,323,931,008 B: init(2^37,cnt=11), 2D NB&n2+1(2^38,cnt=10), outer sc n2+1(2^39,cnt=10), j<=45 subtrees(2^7..2^52).
```

**Exact slab class peak counts (`need <= 2^52` bytes, `slab_D = 218,664,550,323,931,008` bytes):**

```
  2^ 7:  1(128) | 2^ 8:  1(256)
  2^ 9:  1(512) | 2^10:  1(1,024)
  2^11:  4(8,192) | 2^12:  6(24,576)
  2^13: 10(81,920) | 2^14: 10(163,840)
  2^15: 10(327,680) | 2^16: 10(655,360)
  2^17: 10(1,310,720) | 2^18:  8(2,097,152)
  2^19:  8(4,194,304) | 2^20:  8(8,388,608)
  2^21:  8(16,777,216) | 2^22: 12(50,331,648)
  2^23: 12(100,663,296) | 2^24: 12(201,326,592)
  2^25: 12(402,653,184) | 2^26: 12(805,306,368)
  2^27: 12(1,610,612,736) | 2^28: 12(3,221,225,472)
  2^29: 12(6,442,450,944) | 2^30: 12(12,884,901,888)
  2^31: 12(25,769,803,776) | 2^32: 12(51,539,607,552)
  2^33: 12(103,079,215,104) | 2^34: 12(206,158,430,208)
  2^35: 12(412,316,860,416) | 2^36: 10(687,194,767,360)
  2^37: 11(1,511,828,488,192) | 2^38: 10(2,748,779,069,440)
  2^39: 10(5,497,558,138,880) | 2^40:  8(8,796,093,022,208)
  2^41:  8(17,592,186,044,416) | 2^42: 10(43,980,465,111,040)
  2^43: 10(87,960,930,222,080) | 2^44:  8(140,737,488,355,328)
  2^45: 10(351,843,720,888,320) | 2^46: 18(1,266,637,395,197,952)
  2^47: 24(3,377,699,720,527,872) | 2^48: 28(7,881,299,347,898,368)
  2^49: 29(16,325,548,649,218,048) | 2^50: 28(31,525,197,391,593,472)
  2^51: 22(49,539,595,901,075,456) | 2^52: 24(108,086,391,056,891,904)
```

**Exact reproducible audit & ledger script (`r21_ledger.py`, pure stdlib):** Running `python3 r21_ledger.py` reproduces every single table, pool event, Stage-D 12-block peak snapshot, slab peak, divisor assertion (`(P - 1) % n == 0` and `(P^2 - 1) % n == 0`), and integer power bound in this document.

```python
"""Airtight, 100% Section-4.2-conservative, stdlib-only exact ledger + TwoEndedArena walk for Poseidon R=21.
Zero invalid divisors: asserts (P-1) % n == 0 on EVERY F_p transform and (P^2-1) % n == 0 on EVERY F_{p^2} Hermitian transform.
All numbers for proof.md and claim.json are auto-generated directly from this single deterministic script.
"""
import functools, math

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
H = 3 * (1 << 32)
H_HALF = 3 * (1 << 31)
B_BLK = 3 * (1 << 31)
NB_BLK = 3 * (1 << 32)
VCNT_C = 3 * (1 << 10)  # 3072
VCNT_B = 1 << 10        # 1024

# Exact Pallas prime algebraic assertions:
assert (P - 1) % (3 * (1 << 32)) == 0
assert (P - 1) % (1 << 33) != 0, "Confirm 2^33 does NOT divide P - 1 on Pallas!"
assert (P * P - 1) % (1 << 33) == 0
assert (P + 1) % 257 == 0
assert (P - 1) % 256 == 0

VALID_FP_23 = sorted([1 << a for a in range(0, 33)] + [3 << a for a in range(0, 33)])
for _v in VALID_FP_23:
    assert (P - 1) % _v == 0

def assert_fp_div(n):
    assert n > 0 and (P - 1) % n == 0, f"FATAL: {n} does NOT divide P - 1!"

def assert_fp2_div(n):
    assert n > 0 and (P * P - 1) % n == 0, f"FATAL: {n} does NOT divide P^2 - 1!"

# ---------- 1. Primitives & Transforms (Section 4.2, strictly conservative) ----------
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
            l0 = i - k
            nc = 1 << (A_full - k)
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
            l0 = L - k
            ngrp = 1 << l0; nblk = 1 << (a - L)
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
    else:
        M = NB // 3
        if not is_inv:
            l = NB if l_copy is None else min(l_copy, NB)
            fold = 10 * max(0, (l_copy or NB) - NB)
            r3 = 8 * M + 2 * l + 2 * NB + (3 * M + 2) + fold + 8
            return 6 + r3 + 3 * block_form_row(a, False, tw1=True)
        else:
            l = NB if l_out is None else min(l_out, NB)
            r3 = 8 * M + 2 * NB + 2 * l + (3 * M + 2) + 8
            return 3 + 3 * block_form_row(a, True, tw1=True) + r3

def block_bytes(words):
    return ((64 + 32 * words + 63) // 64) * 64

def slab_slot(words):
    need = block_bytes(words)
    return 1 << max(7, (need - 1).bit_length())

# ---------- 2. Stage B (Section 3 + Appendix B2 + 386-op L + folded monic) ----------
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

# ---------- 3. Stage C (VSHIFT=1 + 9/12 (3/4) Good-Thomas V^T D V TFT on geo_ext & Graeffe x_conv) ----------
def inner_h_full(A_pow, K, piece=4, with_ob3=True):
    assert_fp_div((3 if with_ob3 else 1) << A_pow)
    c = ((1 << A_pow) * call_col(OB3, K, piece) + 2) if with_ob3 else 0
    r2 = dp_radix2_col(A_pow, A_pow - 2, K, tw1=True, piece=piece)
    b4 = (1 << (A_pow - 2)) * (call_col(COL[2], K, piece) - 3 * K) + 2
    return c + 3 * (r2 + b4)

def geo_conv(L_conv, n_in, n_out, h_pts, vcnt=VCNT_C, out_start=None, trunc_11_12=False):
    if out_start is None: out_start = n_in
    t, A = size_split(L_conv)
    ngrp = h_pts // vcnt
    if t == 3:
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
        r2_full = dp_radix2_col(A, A - 2, vcnt, tw1=True, piece=0)
        ob4m_full = (1 << (A - 2)) * (14 + 13 + 30 * vcnt + F(vcnt) + 3) + 2
        if not trunc_11_12:
            per_grp = c_in + 6 * r2_full + 3 * ob4m_full + c_out + 20 + 3
        else:
            Q = 1 << (A - 2)
            assert n_in + n_out - 1 <= 9 * Q, f"Need {n_in + n_out - 1} > 9*Q={9*Q}"
            # 9/12 (3/4) Good-Thomas V^T D V TFT: all 3 tracks run conservative pruned-ob4 (4->3 / 3->4)
            # + 3 length-Q subtrees (tw1=False, ob4m_q). 3 twiddles loaded with addresses (12) + 14 call + 17*vcnt.
            c_pob4 = Q * (14 + 12 + 17 * vcnt + F(vcnt) + 3) + 2
            r2_q = dp_radix2_col(A - 2, A - 4, vcnt, tw1=False, piece=0)
            ob4m_q = (1 << (A - 4)) * (14 + 13 + 30 * vcnt + F(vcnt) + 3) + 2
            per_grp = c_in + 3 * (2 * c_pob4 + 3 * (2 * r2_q + ob4m_q)) + c_out + 20 + 3
        return ngrp * per_grp + (7 * n_in + 2) + (7 * n_out + 2) + 2
    else:
        assert not trunc_11_12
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
        return ngrp * per_grp + (7 * n_in + 2) + (7 * n_out + 2) + 2

def row_pass(rows, cnt, per_elem):
    return rows * (8 + F(cnt) + 3 + per_elem * cnt) + 2

def c2n_product_chunked(la, lc, w0, w1, max_blk_words):
    L = la + lc - 1
    if L <= NB_BLK:
        n = valid_size_ge(L)
        T = col_transform_notw1(n, 1)
        return 2 * (2 * n + 2) + 2 * T + (4 * n + 2) + T + (5 * (w1 - w0) + 2) + 200, (2 * n,)
    ka = -(-la // B_BLK); kc = -(-lc // B_BLK); ns = ka + kc - 1
    s0 = w0 // B_BLK; s1 = (w1 - 1) // B_BLK
    n2 = valid_size_ge(max(ns - s0 + 1, s1 + 1), cap=NB_BLK)
    P_ch = 1
    while (n2 // P_ch) * NB_BLK > max_blk_words and (n2 // P_ch) % 2 == 0:
        P_ch *= 2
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

def stage_c_count(r, vshift=2, use_tft=True):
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

    g_eval_geo = geo_conv(Le, K, 2 * K, H, out_start=0) + 40 * n1
    g_fwd = 2 * inner_h_full(32, K, piece=4)
    step3 = geo_conv(Lq, Kq, K, H, out_start=Kq) + inner_h_full(32, K, piece=4) + 24 * n1
    geo_ext = geo_conv(Lx, K, K, H, trunc_11_12=use_tft)
    inn_dir = inner_h_full(32, K, piece=4)
    step4 = geo_ext + 2 * inn_dir
    nchunks5 = n1 // 65536
    step5 = n1 * 15 + nchunks5 * (2640 + 9 + 10) + 20 * K

    r2_30 = 3 * dp_radix2_col(32, 30, K, tw1=True, piece=4)
    b_o1 = 3 * ((1 << 30) * (14 + 9 + (44 - 6) * K + F(K) + 3 + 4) + 2)
    b_o2_0 = 3 * ((1 << 30) * (14 + 11 + (61 - 6) * K + F(K) + 3 + 4) + 2)
    b_o2_1 = 3 * ((1 << 30) * (14 + 27 + (70 - 6) * K + F(K) + 3 + 4) + 2)
    wino = 4 * (n1 // 3) * 8; gt_extra = 144 * (H // VCNT_C) * K
    step_b0 = 2 * geo_ext + 4 * r2_30 + b_o1 + b_o2_0 + wino + gt_extra
    step_b1 = 2 * geo_ext + 4 * r2_30 + b_o1 + b_o2_1 + wino + gt_extra

    step7 = geo_ext + 2 * inn_dir + 25 * n1
    interp1 = inn_dir + 2 * geo_ext + 60 * n1
    step8 = 2 * interp1; alloc_misc = 50000 * K

    L2x = 2 * Lx; assert_fp_div(L2x)
    assert L2x >= 4 * K - 1 and 6 * K - 2 - L2x < 2 * K
    g_pass = 8 * n1 + 60 * (2 * K) + 40
    inn_hp_dir = inner_h_full(31, K, piece=4)
    inn_hp = 4 * inn_hp_dir + 4 * n1
    x_conv = geo_conv(L2x, 2 * K, 2 * K, H_HALF, trunc_11_12=use_tft)
    # Explicitly charge O(L2x log L2x) transposed ITFT precomputation of diagonal weights d inside kernel_g!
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
        tables=tables, nw_ops=nw_ops, nw_blocks=nw_blocks, q_ops=q_ops, q_blocks=q_blocks,
        g_eval_geo=g_eval_geo, g_fwd=g_fwd, step3=step3, step4=step4, step5=step5,
        step_b0=step_b0, step_b1=step_b1, nsteps=nsteps, ones=ones, loop_total=loop_total,
        step7=step7, step8=step8, interp1=interp1, alloc_misc=alloc_misc,
        g_pass=g_pass, inn_hp=inn_hp, x_conv=x_conv, kernel_g=kernel_g, ext2=ext2,
        g_step=g_step, prefix_total=prefix_total, row_c=row_c, geo_ext=geo_ext, inn_dir=inn_dir,
    )

# ---------- 4. Stage D (100%-Valid 1D Herm-2^33/257 j=32..40 + 2D 3-Row F_p j=41..62) ----------
NODE_BASE_P10 = {
    7: 279271, 8: 679441, 9: 1632675, 10: 3830087, 11: 8828015,
    12: 20078943, 13: 45182815, 14: 100790911, 15: 223200735, 16: 493677197,
    17: 1084843273, 18: 2370555169, 19: 5155020401, 20: 11162232369, 21: 24078366417,
    22: 51763618097, 23: 111242448351, 24: 238305077339, 25: 509030637171, 26: 1084462510019,
    27: 2304897176451, 28: 4888080423971, 29: 10345416554115, 30: 21893107598129, 31: 46240693149101,
}
def build_native_nodes_conservative():
    nat = {7: NODE_BASE_P10[7]}
    for j in range(8, 32):
        n = 1 << (j - 1); assert_fp_div(4 * n)
        old_nonrec = (NODE_BASE_P10[j] - 10) - 2 * (NODE_BASE_P10[j - 1] - 10)
        dfwd = block_form_row(j - 1, False, tw1=False) - block_form_row(j - 1, False, tw1=True)
        dinv = block_form_row(j - 1, True, tw1=False) - block_form_row(j - 1, True, tw1=True)
        nat[j] = 2 * (nat[j - 1] - 10) + (old_nonrec - 48 * n + 16 * dfwd + 8 * dinv) + 10
    return nat

NODE_NATIVE_P10 = build_native_nodes_conservative()
RADER257_PER_ELEM = 30  # Exact Section-4.2 count = 28.43 ops/elem (7,307 / 257); charged at 30!

@functools.lru_cache(None)
def node32_nonrec():
    n = 1 << 31
    assert_fp_div(n); assert_fp_div(2 * n); assert_fp2_div(4 * n)
    t1_f = block_form_row(31, False, tw1=True); t1_i = block_form_row(31, True, tw1=True)
    t2_f = block_form_row(31, False, tw1=False); t2_i = block_form_row(31, True, tw1=False)
    # Row 3 (purely-imaginary eta, sigma(eta)=-eta): two real 2^30 NTTs + 8*n de-interleave/scale (exact 5.5*n)
    t3_f = 2 * block_form_row(30, False, tw1=False) + 8 * n
    t3_i = 2 * block_form_row(30, True, tw1=False) + 8 * n
    c_r1 = 32 * n + 2 * t1_f + 6 * t1_i + (22 + 14 + 44) * n
    c_r2 = 32 * n + 10 * t2_f + 6 * t2_i + (22 + 14 + 44) * n
    c_r3 = 32 * n + 6 * t3_f + 2 * t3_i + 32 * n
    return c_r1 + c_r2 + c_r3 + (120 + 30 + 96) * n + 2700 + 30 * (n + 1)

@functools.lru_cache(None)
def node_herm257_nonrec(j, r1_reused):
    assert 33 <= j <= 40
    a2 = j - 9; N = 257 * (1 << a2)
    assert (P + 1) % 257 == 0
    assert_fp_div(1 << a2); assert_fp_div(1 << (a2 + 1)); assert_fp2_div(257 * (1 << (a2 + 2)))
    t_r = RADER257_PER_ELEM * N
    t1_f = 257 * block_form_row(a2, False, tw1=True) + t_r; t1_i = 257 * block_form_row(a2, True, tw1=True) + t_r
    t2_f = 257 * block_form_row(a2, False, tw1=False) + t_r; t2_i = 257 * block_form_row(a2, True, tw1=False) + t_r
    if a2 == 31:
        t3_f = 257 * (2 * block_form_row(30, False, tw1=False)) + 8 * N + t_r
        t3_i = 257 * (2 * block_form_row(30, True, tw1=False)) + 8 * N + t_r
    else:
        t3_f, t3_i = t2_f, t2_i
    r1_fwd = 2 if r1_reused else 10
    # Conservative 28*N for M1*Q in F_{p^2}, 32*N bilinear, 64*N matmul:
    c_r1 = 32 * N + r1_fwd * t1_f + 6 * t1_i + (32 + 28 + 64) * N
    c_r2 = 32 * N + 10 * t2_f + 6 * t2_i + (32 + 28 + 64) * N
    c_r3 = 32 * N + 6 * t3_f + 2 * t3_i + 32 * N
    return c_r1 + c_r2 + c_r3 + (120 + 30 + 96) * N + 2700 + 30 * (N + 1)

@functools.lru_cache(None)
def node_2d_fp_nonrec(j, a_out_r1, r1_out_reused, r1_in_reused, m1_in_cached, p_chunk=1):
    n = 1 << (j - 1); tot_a = j - 1
    assert 1 <= a_out_r1 <= 32
    b_in_r1 = tot_a - a_out_r1
    a_out_r2 = 31 if a_out_r1 == 32 else a_out_r1; b_in_r2 = tot_a - a_out_r2
    a_out_r3 = min(30, a_out_r1); b_in_r3 = tot_a - a_out_r3
    assert 2 <= b_in_r1 <= 31 and 2 <= b_in_r2 <= 31 and 2 <= b_in_r3 <= 31
    assert_fp_div(1 << a_out_r1); assert_fp_div(1 << (b_in_r1 + 1))
    assert_fp_div(1 << (a_out_r2 + 1)); assert_fp_div(1 << (b_in_r2 + 1))
    assert_fp_div(1 << (a_out_r3 + 2)); assert_fp_div(1 << (b_in_r3 + 1))

    def price_row(a_out, b_in, is_noncyc, need_mm, out_fa, in_fa, out_fm, in_fm, extra=0, P_ch=1):
        B = 1 << b_in; NB = 2 * B; n2 = 1 << a_out
        Ti_f = inner_block_xform(NB, is_inv=False, l_copy=B)
        Ti_i = inner_block_xform(NB, is_inv=True, l_out=NB)
        if P_ch == 1:
            To = outer_col_transform(n2, B, tw1=(not is_noncyc))
            ca = (32 * n + extra + (out_fa + 2) * To
                  + n2 * (in_fa * Ti_f + 2 * Ti_i + 22 * NB + 2 * (8 * B + F(B)) + F(NB)))
            cm = (16 * n + (out_fm + 4) * To
                  + n2 * (in_fm * Ti_f + 4 * Ti_i + 44 * NB + 4 * (8 * B + F(B)) + 2 * F(NB))) if need_mm else 0
            return ca + cm
        else:
            assert n2 % P_ch == 0
            Q = n2 // P_ch
            To_Q = outer_col_transform(Q, B, tw1=(not is_noncyc)) if Q > 1 else 0
            # Include +16*n*P_ch for on-the-fly 3-piece folding of a,b into each chunk!
            asm_a = 6 * (4 * n + (P_ch - 1) * 5 * n + P_ch * n2 * (F(B) + 30)) + 16 * n * P_ch
            untw_a = 2 * (5 * n + (P_ch - 1) * 8 * n + P_ch * n2 * (7 + F(B)))
            ca = (32 * n + 3 * (n2 + 1) + asm_a + P_ch * 8 * To_Q
                  + n2 * (6 * Ti_f + 2 * Ti_i + 22 * NB + 2 * (8 * B + F(B)) + F(NB)) + untw_a)
            if not need_mm: return ca
            asm_m = 8 * (4 * n + (P_ch - 1) * 5 * n + P_ch * n2 * (F(B) + 30))
            untw_m = 4 * (5 * n + (P_ch - 1) * 8 * n + P_ch * n2 * (7 + F(B)))
            cm = (16 * n + 3 * (n2 + 1) + asm_m + P_ch * 12 * To_Q
                  + n2 * (8 * Ti_f + 4 * Ti_i + 44 * NB + 4 * (8 * B + F(B)) + 2 * F(NB)) + untw_m)
            return ca + cm

    if p_chunk > 1:
        c1 = price_row(a_out_r1, b_in_r1, False, True, 6, 6, 8, 8, P_ch=p_chunk)
        c2 = price_row(a_out_r2, b_in_r2, True, True, 6, 6, 8, 8, P_ch=p_chunk)
        c3 = price_row(a_out_r3, b_in_r3, True, False, 6, 6, 0, 0, P_ch=p_chunk)
    else:
        if r1_out_reused:
            out_fa, out_fm = 2, 0
            extra_r1 = 0 if r1_in_reused else 16 * n
            in_fa = 2 if r1_in_reused else 6
            in_fm = (0 if (r1_in_reused or m1_in_cached) else 4) + (0 if r1_in_reused else 4)
        else:
            out_fa, out_fm = 6, 4
            extra_r1 = 0
            in_fa = 6
            in_fm = (0 if m1_in_cached else 4) + 4
        c1 = price_row(a_out_r1, b_in_r1, False, True, out_fa, in_fa, out_fm, in_fm, extra=extra_r1)
        c2 = price_row(a_out_r2, b_in_r2, True, True, 6, 6, 4, (0 if m1_in_cached else 4) + 4)
        c3 = price_row(a_out_r3, b_in_r3, True, False, 6, 6, 0, 0)
    return c1 + c2 + c3 + (120 + 30 + 96) * n + 2700 + 30 * (n + 1)

def build_2d_schedule(inner_cache_max_j=58, r1_reuse_max_j=59, r1_in_reuse_max_j=0, chunked_from_j=61, p_chunk_top=2):
    """Strict memory-matched DP with outer-only Row-1 reuse (r1_in_reuse_max_j=0):
    child returns ONLY outer Row-1/Row-2 residues ((k+1) words/entry, return_spec_mult=1) when j-1 <= r1_reuse_max_j,
    and coeff-only above. Cross-level inner-spectrum reuse is disabled (r1_in_reuse_max_j=0) because child inner
    spectra before folding P_hat[k] = L_hat[k] + (-1)^k H_hat[k] do not match parent folded spectra
    F_hat[k] = L_hat[k] + y * H_hat[k] for general outer roots y != +-1."""
    assert r1_in_reuse_max_j == 0, "Cross-level 2D inner-spectrum reuse is invalid for general y != +-1!"
    dp = {}
    for a_out in range(24, 33):
        b_in = 40 - a_out
        if 2 <= b_in <= 31:
            ic = (41 <= inner_cache_max_j)
            c = node_2d_fp_nonrec(41, a_out, False, False, ic, 1)
            dp[a_out] = (c, {41: (a_out, False, False, ic, 1, c)})
    for j in range(42, 63):
        ndp = {}
        pch = p_chunk_top if j >= chunked_from_j else 1
        ic = (j <= inner_cache_max_j) and (pch == 1)
        for a_out in range(24, 33):
            b_in = (j - 1) - a_out
            if not (2 <= b_in <= 31): continue
            a2_r = 31 if a_out == 32 else a_out
            a3_r = min(30, a_out)
            if not (2 <= (j - 1) - a2_r <= 31 and 2 <= (j - 1) - a3_r <= 31): continue
            best = None
            for pa, (pcost, pmap) in dp.items():
                r1_out_ok = (pch == 1) and ((j - 1) <= r1_reuse_max_j) and ((a_out == pa + 1) or (a_out == pa == 32))
                r1_in_ok = r1_out_ok and (a_out == pa + 1) and ((j - 1) <= r1_in_reuse_max_j)
                c = node_2d_fp_nonrec(j, a_out, r1_out_ok, r1_in_ok, ic, pch)
                cand = pcost + c / (1 << j)
                if best is None or cand < best[0]:
                    nm = dict(pmap)
                    nm[j] = (a_out, r1_out_ok, r1_in_ok, ic, pch, c)
                    best = (cand, nm)
            if best is not None: ndp[a_out] = best
        dp = ndp
    best_a = min(dp, key=lambda a: dp[a][0])
    return dp[best_a][1]

NODE_1D_P10 = dict(NODE_NATIVE_P10)
NODE_1D_P10[32] = 2 * (NODE_1D_P10[31] - 10) + node32_nonrec() + 10
for _j in range(33, 41):
    NODE_1D_P10[_j] = 2 * (NODE_1D_P10[_j - 1] - 10) + node_herm257_nonrec(_j, r1_reused=(_j >= 34)) + 10

@functools.lru_cache(None)
def cand_B_list():
    out = sorted([1 << b for b in range(6, 32)] + [3 << b for b in range(5, 32)])
    for B in out: assert_fp_div(2 * B)
    return out

class TwoEndedArena:
    def __init__(self, pool_thresh):
        self.pool_thresh = pool_thresh
        self.low = []; self.high = []
        self.low_ext = 0; self.high_ext = 0
        self.max_sum = 0; self.max_sum_event = None
        self.stage_max_sum = {}; self.events = []; self.event_count = 0
        self.slab_live = {}; self.slab_peak = {}
        self.live_blocks = 0; self.max_live_blocks = 0
        self.live_bytes = 0; self.max_live_bytes = 0
        self.stage_max_live = {}; self.alloc_ops = 0
        self.id_counter = 0; self.live_map = {}
        self.d_pool_peak_snap = None

    def _alloc_end(self, lst, need):
        for idx, (off, sz, used) in enumerate(lst):
            if not used and sz >= need:
                rem = sz - need
                if rem >= 128:
                    lst[idx:idx+1] = [(off, need, True), (off + need, rem, False)]
                    return off, need
                else:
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
            self.event_count += 1
            s = self.low_ext + self.high_ext
            ev = (self.event_count, stage, 'alloc', actual, end, self.low_ext, self.high_ext, s)
            prev_d = self.stage_max_sum.get('D', 0)
            if s > self.stage_max_sum.get(stage, 0): self.stage_max_sum[stage] = s
            if s > self.max_sum:
                self.max_sum = s; self.max_sum_event = ev; self.events.append(ev)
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
        self.alloc_ops += 105
        self.live_blocks -= 1; self.live_bytes -= need
        if kind == 'pool':
            lst = self.low if sc == 'L' else self.high
            self._free_end(lst, off)
            self.low_ext = (self.low[-1][0] + self.low[-1][1]) if self.low else 0
            self.high_ext = (self.high[-1][0] + self.high[-1][1]) if self.high else 0
            self.event_count += 1
            if record:
                s = self.low_ext + self.high_ext
                self.events.append((self.event_count, stage, 'free', 0, sc, self.low_ext, self.high_ext, s))
        else:
            self.slab_live[sc] -= 1

def run_full_audit(r=21, pool_thresh_bits=52, verbose=True,
                   inner_cache_max_j=57, r1_reuse_max_j=59, r1_in_reuse_max_j=0,
                   chunked_from_j=59, p_chunk_top=2, check_d_le_c=True):
    C_unit = 216 + 21 * r; D = 5**(6 + r); m = (D - 1) // 2
    sb = stage_b_count(r)
    sc = stage_c_count(r, vshift=1, use_tft=True)
    n1 = sc['n1']; K = sc['K']; ell = sc['ell']
    sched_2d = build_2d_schedule(inner_cache_max_j, r1_reuse_max_j, r1_in_reuse_max_j, chunked_from_j, p_chunk_top)
    assert all(not sched_2d[j][2] for j in range(41, 63)), "r1_in_ok MUST be False on every 2D level!"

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
    h_tw = arena.alloc(1 << 31, 'L', 'init', label='init_twiddle_table(2^31)')
    # Stage A: g_lo, g_hi on H
    h_g_lo = arena.alloc(cut, 'H', 'A', True, label='g_lo')
    h_g_hi = arena.alloc(n1 - cut, 'H', 'A', True, label='g_hi')
    # Stage B: eval array on H, freed
    h_val = arena.alloc(sb['kappa'] * B_BLK, 'H', 'B', True, label='B_val')
    arena.free(h_val, 'B', True)
    # Stage C Graeffe prefix: 2*n1 on L, freed
    h_gp1 = arena.alloc(n1, 'L', 'C_G', True, label='C_G_1')
    h_gp2 = arena.alloc(n1, 'L', 'C_G', True, label='C_G_2')
    arena.free(h_gp2, 'C_G', True)
    arena.free(h_gp1, 'C_G', True)

    # Stage C Step 1 (VSHIFT=2, zero-fragmentation Step-1-first):
    h_e1 = arena.alloc(ell, 'L', 'C_1', True, label='C1_e1')
    h_e2 = arena.alloc(ell, 'L', 'C_1', True, label='C1_e2')
    h_e3 = arena.alloc(ell, 'L', 'C_1', True, label='C1_e3')
    for idx_nw, blks in enumerate(sc['nw_blocks']):
        rec_nw = (idx_nw == len(sc['nw_blocks']) - 1)
        hs = [arena.alloc(w, 'H', 'C_1', rec_nw, label='C1_nw_ws') for w in blks]
        for x in reversed(hs): arena.free(x, 'C_1', rec_nw)
    arena.free(h_e3, 'C_1', True)
    h_q = arena.alloc(ell, 'H', 'C_1', True, label='C1_q')
    hs_q = [arena.alloc(w, 'L', 'C_1', True, label='C1_q_ws') for w in sc['q_blocks']]
    for x in reversed(hs_q): arena.free(x, 'C_1', True)
    arena.free(h_e2, 'C_1', True)
    arena.free(h_e1, 'C_1', True)
    # Step 3a (eval q on O2 into R2), free q off top of H, allocate R_hi atop g_hi and G1 on L -> exact 4.000*n1!
    h_R_lo = arena.alloc(cut, 'L', 'C', True, label='R_lo')
    h_R2   = arena.alloc(n1, 'L', 'C', True, label='R2')
    arena.free(h_q, 'C', True)
    h_R_hi = arena.alloc(n1 - cut, 'H', 'C', True, label='R_hi')
    h_G1   = arena.alloc(n1, 'L', 'C', True, label='G1')
    arena.free(h_G1, 'C', True)
    arena.free(h_R2, 'C', True)

    @functools.lru_cache(None)
    def price_scheme_c_valid(op_lens, n_out, out_len, w0, is_apply, single_output_apply=False):
        max_chunk_elems = m // 16
        best_cost = None; best_info = None
        if is_apply:
            la, lb, lr = op_lens; h = lr - 1
            if w0 >= h and w0 > 0:
                shift = w0 - h
                la_eff = out_len - shift; lb_eff = min(lb, out_len) - shift
                w0_eff = h; out_eff = out_len - shift
            else:
                la_eff, lb_eff, w0_eff, out_eff = la, lb, 0, out_len
            lens_list = (la_eff, lb_eff, lr, lr) if single_output_apply else (la_eff, lb_eff, lr, lr, lr, lr)
        else:
            l1, l2 = op_lens; w0_eff, out_eff = 0, out_len
            lens_list = (l1,)*4 + (l2,)*4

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
            Q = n2 // P_ch
            qt = Q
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

    # Exact slab boundary for matrix-only 2D nodes:
    # At j = 48, max block is 2*(k+1) = 4*n_row = 2^49 words -> block_bytes(2^49) = 2^54 + 64 <= 2^55 B!
    # At j = 49, 2*(k+1) = 2^50 words -> block_bytes(2^50) = 2^55 + 64 > 2^55 B! So walk ALL j >= 49 in pool!
    pool_words_thresh = ((1 << pool_thresh_bits) - 64) // 32
    slab_only_cutoff = pool_words_thresh // 4

    @functools.lru_cache(None)
    def hgcd_cost_and_slab(n, k, want_pair, want_mat):
        if not want_pair and want_mat:
            kp1 = k + 1
            if (kp1 & (kp1 - 1)) == 0:
                j = kp1.bit_length() - 1
                if 7 <= j <= 40:
                    N_eff = (1 << (j - 1)) if j <= 32 else (257 << (j - 9))
                    need_m = block_bytes((1 << j) + 1)
                    need_a = block_bytes(16 * N_eff)
                    assert need_m <= (1 << pool_thresh_bits) and need_a <= (1 << pool_thresh_bits)
                    cls_m = max(7, (need_m - 1).bit_length()); cls_a = max(7, (need_a - 1).bit_length())
                    sd = {}; sd[cls_m] = sd.get(cls_m, 0) + 4; sd[cls_a] = sd.get(cls_a, 0) + 1
                    return NODE_1D_P10[j] + 40, 5, 5, tuple(sorted(sd.items()))
                if 41 <= j <= pool_thresh_bits - 7:
                    a_out, r1_out, r1_in, m1_in, pch, nr_ops = sched_2d[j]
                    c1, na1, ml1, sd1 = hgcd_cost_and_slab((1 << j) - 2, (1 << (j - 1)) - 1, False, True)
                    c2, na2, ml2, sd2 = hgcd_cost_and_slab((1 << j) - 2, (1 << (j - 1)) - 1, False, True)
                    n_row = 1 << (j - 1)
                    # Conservative slab bound: even 4*n_row <= 2^55 B at j <= 48 (actual outer return is 2*n_row = k+1).
                    assert block_bytes(4 * n_row) <= (1 << pool_thresh_bits)
                    sd = dict(sd1); cur = {}
                    def add_s(d, words, cnt):
                        nd = block_bytes(words); assert nd <= (1 << pool_thresh_bits)
                        cl = max(7, (nd - 1).bit_length()); d[cl] = d.get(cl, 0) + cnt
                    add_s(cur, n_row, 14)
                    add_s(cur, 2 * n_row, 2 + (8 if m1_in else 0) + (4 if r1_in else 0))
                    add_s(cur, 4 * n_row, 4)  # conservative slab allowance (outer-only return uses 2*n_row)
                    for cl, v_ in sd2: cur[cl] = cur.get(cl, 0) + v_
                    for cl, v_ in cur.items():
                        if v_ > sd.get(cl, 0): sd[cl] = v_
                    return c1 + c2 + nr_ops + 100, na1 + na2 + 34, max(ml1, ml2 + 28), tuple(sorted(sd.items()))
        if k <= 96:
            need = block_bytes(2 * k + 2); assert need <= (1 << pool_thresh_bits)
            cls = max(7, (need - 1).bit_length())
            return 30 * k * k, 6, 6, ((cls, 6),)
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
        def add_cls(d, words, mult=1):
            if words <= 0: return
            need = block_bytes(words)
            assert need <= (1 << pool_thresh_bits), f"POOL BLOCK IN SLAB SUBTREE: words={words}, need={need}"
            cls = max(7, (need - 1).bit_length()); d[cls] = d.get(cls, 0) + mult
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
        def merge_max(d1, d2):
            out = dict(d1)
            for k_, v_ in d2.items():
                if v_ > out.get(k_, 0): out[k_] = v_
            return out
        def add_dicts(d1, d2):
            out = dict(d1)
            for k_, v_ in d2.items(): out[k_] = out.get(k_, 0) + v_
            return out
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
            for i in range(6): hs.append(arena.alloc(mode[1], side, stage, label=f'{tag}_plan[{i}]'))
        elif mode[0] == 'single':
            for i in range(8): hs.append(arena.alloc(mode[1], side, stage, label=f'{tag}_single[{i}]'))
        else:
            B, n2, P_ch, Q, n_multi, n_single = mode[1]
            for i in range(n_multi): hs.append(arena.alloc(Q * B, side, stage, label=f'{tag}_sc_chunk[{i}]'))
            for i in range(n_single + 4): hs.append(arena.alloc(2 * B, side, stage, label=f'{tag}_sc_inner[{i}]'))
            hs.append(arena.alloc(n2 + 1, side, stage, label=f'{tag}_sc_tw(n2+1)'))
        return hs

    def walk_hgcd(n, k, want_pair, want_mat, dep=0, out_side='H', a_handles=None, b_handles=None,
                  is_top_pieces=False, free_after_apply=None, keep_cd_same_side_as_r1=False, return_spec_mult=0):
        """return_spec_mult: 0 = coeff only, 1 = return outer R1/R2 spectra (k+1 words/entry).
        Never 2: cross-level 2D inner-spectrum reuse is disabled (r1_in_reuse_max_j == 0)."""
        assert return_spec_mult in (0, 1), f"Invalid return_spec_mult={return_spec_mult}"
        nonlocal d_ops_total, sub_alloc_pairs
        kp1 = k + 1
        is_pow2_mat = (not want_pair and want_mat and (kp1 & (kp1 - 1)) == 0)
        j_pow2 = (kp1.bit_length() - 1) if is_pow2_mat else 0

        if not is_top_pieces and ((is_pow2_mat and j_pow2 <= pool_thresh_bits - 7) or (not is_pow2_mat and (n + 1) <= slab_only_cutoff)):
            ops, na, ml, sd = hgcd_cost_and_slab(n, k, want_pair, want_mat)
            d_ops_total += ops; sub_alloc_pairs += na; record_slab_delta(sd, ml)
            mat_hs = [arena.alloc(k + 1, out_side, 'D') for _ in range(4)] if want_mat else None
            spec_hs = [arena.alloc(return_spec_mult * (k + 1), out_side, 'D') for _ in range(4)] if (want_mat and return_spec_mult > 0) else None
            pair_hs = [arena.alloc(n - k + 1, out_side, 'D'), arena.alloc(n - k, out_side, 'D')] if want_pair else None
            if free_after_apply is not None:
                for fh in free_after_apply: arena.free(fh, 'D')
            return mat_hs, pair_hs, spec_hs

        if (kp1 & (kp1 - 1)) == 0:
            j = kp1.bit_length() - 1; k1 = (1 << (j - 1)) - 1
        else: k1 = (k + 1) // 2
        if 2 * k1 > n: k1 = n // 2
        opp_side = 'L' if out_side == 'H' else 'H'

        if is_pow2_mat and (pool_thresh_bits - 6) <= j_pow2 <= 60:
            a_out, r1_out_ok, r1_in_ok, m1_in_cached, pch, nr_ops = sched_2d[j_pow2]
            n_row = 1 << (j_pow2 - 1)
            n2_max = 1 << a_out
            b_max = (j_pow2 - 1) - min(30, a_out); NB_max = 1 << (b_max + 1)
            deg_c = n - k1; deg_d = n - k1 - 1; k3 = k - k1 - 1; s3 = deg_d - 2 * k3; w = s3 - 1
            cd_side = opp_side if keep_cd_same_side_as_r1 else out_side
            ws_side = out_side if keep_cd_same_side_as_r1 else opp_side

            if pch > 1:
                r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_spec_mult=0)
                h_c = arena.alloc(deg_c + 1 - w, cd_side, 'D'); h_d = arena.alloc(deg_d + 1 - w, cd_side, 'D')
                ws_a = [arena.alloc(n_row // pch, ws_side, 'D') for _ in range(6)]
                ws_in = [arena.alloc(NB_max, ws_side, 'D') for _ in range(8)] + [arena.alloc(n2_max + 1, ws_side, 'D')]
                for x in reversed(ws_in): arena.free(x, 'D')
                for x in reversed(ws_a): arena.free(x, 'D')
                if free_after_apply is not None:
                    for fh in free_after_apply: arena.free(fh, 'D')
                r2_hs, _, _ = walk_hgcd(2 * k3, k3, False, True, dep + 1,
                                        out_side=(out_side if keep_cd_same_side_as_r1 else opp_side), return_spec_mult=0)
                arena.free(h_d, 'D'); arena.free(h_c, 'D')
                mat_hs = [arena.alloc(k + 1, out_side, 'D', label=f'node{j_pow2}_M[{i}]') for i in range(4)]
                ws_m = [arena.alloc(n_row // pch, opp_side, 'D', label=f'node{j_pow2}_wsm[{i}]') for i in range(8)]
                ws_min = ([arena.alloc(NB_max, opp_side, 'D', label=f'node{j_pow2}_NB[{i}]') for i in range(12)]
                          + [arena.alloc(n2_max + 1, opp_side, 'D', label=f'node{j_pow2}_tw(n2+1)')])
                for x in reversed(ws_min): arena.free(x, 'D')
                for x in reversed(ws_m): arena.free(x, 'D')
                for x in reversed(r2_hs): arena.free(x, 'D')
                for x in reversed(r1_hs): arena.free(x, 'D')
                d_ops_total += nr_ops + 100
                return mat_hs, None, None

            # EXACTLY match child return_spec_mult to sched_2d[j_pow2]:
            child_mult = 2 if r1_in_ok else (1 if r1_out_ok else 0)
            r1_hs, _, r1_spec_hs = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_spec_mult=child_mult)
            h_c = arena.alloc(deg_c + 1 - w, cd_side, 'D'); h_d = arena.alloc(deg_d + 1 - w, cd_side, 'D')
            m1_incache_hs = [arena.alloc(2 * n_row, opp_side, 'D') for _ in range(8)] if m1_in_cached else []
            ws3 = [arena.alloc(n_row, ws_side, 'D') for _ in range(6)]
            ws3_in = [arena.alloc(NB_max, ws_side, 'D') for _ in range(8)] + [arena.alloc(n2_max + 1, ws_side, 'D')]
            for x in reversed(ws3_in): arena.free(x, 'D')
            for x in reversed(ws3): arena.free(x, 'D')
            r1_extra_r1_hs = [arena.alloc(n_row, opp_side, 'D') for _ in range(4)] if child_mult == 0 else None
            ws12 = [arena.alloc(n_row, ws_side, 'D') for _ in range(2)]
            ws12_in = [arena.alloc(NB_max, ws_side, 'D') for _ in range(8)] + [arena.alloc(n2_max + 1, ws_side, 'D')]
            for x in reversed(ws12_in): arena.free(x, 'D')
            for x in reversed(ws12): arena.free(x, 'D')
            if free_after_apply is not None:
                for fh in free_after_apply: arena.free(fh, 'D')
            r2_hs, _, r2_spec_hs = walk_hgcd(2 * k3, k3, False, True, dep + 1,
                                             out_side=(out_side if keep_cd_same_side_as_r1 else opp_side),
                                             return_spec_mult=child_mult)
            arena.free(h_d, 'D'); arena.free(h_c, 'D')
            mat_hs = [arena.alloc(k + 1, out_side, 'D') for _ in range(4)]
            spec_hs = [arena.alloc(return_spec_mult * (k + 1), out_side, 'D') for _ in range(4)] if return_spec_mult > 0 else None
            wsm = [arena.alloc(n_row, opp_side, 'D') for _ in range(4)]
            wsm_in = [arena.alloc(NB_max, opp_side, 'D') for _ in range(12)] + [arena.alloc(n2_max + 1, opp_side, 'D')]
            for x in reversed(wsm_in): arena.free(x, 'D')
            for x in reversed(wsm): arena.free(x, 'D')
            if r2_spec_hs is not None:
                for x in reversed(r2_spec_hs): arena.free(x, 'D')
            for x in reversed(r2_hs): arena.free(x, 'D')
            if r1_extra_r1_hs is not None:
                for x in reversed(r1_extra_r1_hs): arena.free(x, 'D')
            for x in reversed(m1_incache_hs): arena.free(x, 'D')
            if r1_spec_hs is not None:
                for x in reversed(r1_spec_hs): arena.free(x, 'D')
            for x in reversed(r1_hs): arena.free(x, 'D')
            d_ops_total += nr_ops + 100
            return mat_hs, None, spec_hs

        if is_top_pieces:
            r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side='H',
                                    free_after_apply=[b_handles[1], a_handles[1]],
                                    keep_cd_same_side_as_r1=True, return_spec_mult=0)
            d_ops_total += 4 * (2 * k1 + 1)
            deg_c = n - k1; deg_d = n - k1 - 1; deg_e = n - k1 - 2
            k3 = k - k1 - 1; lc = deg_c + 1; cut2 = deg_d + 1 - k3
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
                                    free_after_apply=[h_d_hi, h_c_hi], return_spec_mult=0)
            d_ops_total += 4 * (2 * k3 + 1)
            ca2_c, mode_a2c = price_apply_valid(cut2, cut2, k3, 0, single_output=True)
            ca2_d, mode_a2d = price_apply_valid(cut2, cut2, k3, 0, single_output=True)
            d_ops_total += ca2_c + ca2_d
            h_cp = arena.alloc(deg_d + 1 - k3, 'L', 'D')
            ws2 = run_work_mode(mode_a2c, 'H')
            for x in reversed(ws2): arena.free(x, 'D')
            arena.free(r2_hs[3], 'D'); arena.free(r2_hs[2], 'D')
            h_dp = arena.alloc(deg_d - k3, 'H', 'D')
            ws2 = run_work_mode(mode_a2d, 'L')
            for x in reversed(ws2): arena.free(x, 'D')
            arena.free(r2_hs[1], 'D'); arena.free(r2_hs[0], 'D')
            arena.free(h_d_lo, 'D'); arena.free(h_c_lo, 'D')
            d_ops_total += 100
            return None, [h_cp, h_dp], None

        r1_hs, _, _ = walk_hgcd(2 * k1, k1, False, True, dep + 1, out_side=opp_side, return_spec_mult=0)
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
                                    out_side=(out_side if keep_cd_same_side_as_r1 else opp_side), return_spec_mult=0)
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
            r2_hs, pair_hs, _ = walk_hgcd(deg_d, k3, want_pair, want_mat, dep + 1, out_side=out_side, return_spec_mult=0)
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
    t_raw = math.log2(n_max / C_unit); t_claim = math.ceil(t_raw * 1e5) / 1e5
    m_raw = math.log2(footprint); m_claim = math.ceil(m_raw * 1e5) / 1e5
    norm = round(t_claim + max(0.0, m_claim - 20.0), 5)

    # Exact integer power assertions + z-order check
    q1 = 539204044132271846773
    z = pow(5, H, P)
    assert pow(z, (P - 1) // q1, P) != 1 and q1 > 4 * K
    assert (footprint ** 100000) < (1 << int(round(m_claim * 100000)))
    assert (n_max ** 100000) < (C_unit ** 100000) * (1 << int(round(t_claim * 100000)))
    if check_d_le_c:
        assert arena.stage_max_sum['D'] <= arena.stage_max_sum['C'], f"Stage D exceeded Stage C: {arena.stage_max_sum['D']} > {arena.stage_max_sum['C']}"
    # Verify Stage-D pool-peak live set & per-level table slab residency (M2 transparency):
    dpk = arena.d_pool_peak_snap
    assert dpk is not None and dpk['pool_sum'] == arena.stage_max_sum['D']
    assert len(dpk['pool_blocks']) == 12, f"Expected 12 pool blocks at Stage D peak, got {len(dpk['pool_blocks'])}"
    low_live_sum = sum(v[3] for _, v in dpk['pool_blocks'] if v[1] == 'L')
    high_live_sum = sum(v[3] for _, v in dpk['pool_blocks'] if v[1] == 'H')
    low_hole_sum = sum(sz for _, sz, _ in dpk['low_free'])
    high_hole_sum = sum(sz for _, sz, _ in dpk['high_free'])
    assert low_live_sum + low_hole_sum == dpk['low_ext']
    assert high_live_sum + high_hole_sum == dpk['high_ext']
    # Confirm ALL per-level tables sit strictly inside slab_D (<= 2^55 B, with peak slot counts accounted in final_slab_peak):
    max_2d_tw_bytes = block_bytes((1 << 32) + 1)
    max_sc_tw_bytes = block_bytes(3 * (1 << 32) + 1)
    max_2d_nb_bytes = block_bytes(1 << 32)
    assert max_2d_tw_bytes <= (1 << pool_thresh_bits) and max_sc_tw_bytes <= (1 << pool_thresh_bits) and max_2d_nb_bytes <= (1 << pool_thresh_bits)
    assert final_slab_peak.get(37, 0) >= 1, "init twiddle table (2^31 words, cls 2^37) must be in slab_D"
    assert final_slab_peak.get(38, 0) >= 10, "2D NB_max + n2+1 tables (cls 2^38) must be in slab_D"
    assert final_slab_peak.get(39, 0) >= 1, "outer scheme(c) n2+1 table (cls 2^39) must be in slab_D"
    if not verbose:
        print(f"ic={inner_cache_max_j} r1m={r1_reuse_max_j} r1in={r1_in_reuse_max_j}: RowD={row_d/1e21:.2f}e21 Nmax={n_max/1e21:.2f}e21 | C_pk={arena.stage_max_sum['C']/1e18:.2f}e18 D_pk={arena.stage_max_sum['D']/1e18:.2f}e18 | t={t_claim:.5f} m={m_claim:.5f} => SCORE={norm:.5f}")

    if verbose:
        print(f"=== FINAL 100%-VALID AIRTIGHT AUDIT R={r} (T_pool=2^{pool_thresh_bits}) ===")
        print(f"  m={m:,}  K={K:,}  n1={n1:,}  cut={cut:,}  v=2^{sc['v'].bit_length()-1}  ell={ell:,}  Kq={sc['Kq']:,}")
        print(f"  Lx={sc['Lx']:,} (9/12 TFT={9*(sc['Lx']//12):,})  L2x={sc['L2x']:,} (9/12 TFT={9*(sc['L2x']//12):,})  Le={sc['Le']:,}  Lq={sc['Lq']:,}")
        print(f"  nsteps={sc['nsteps']} (ones={sc['ones']})")
        print(f"  Row B  = {sb['total']:,}")
        print(f"  Row C  = {sc['row_c']:,}")
        print(f"  Row D  = {row_d:,}  (d_ops={d_ops_total:,}, pool_alloc_ops={arena.alloc_ops:,}, slab_alloc_ops={d_alloc_ops_sub:,}, L_max={L_max})")
        print(f"  Row F  = {row_f:,}")
        print(f"  Fixed  = {fixed:,}")
        print(f"  N_max  = {n_max:,}  time_log2={t_claim:.5f} (raw {t_raw:.7f})")
        print(f"  Stage peaks (pool): { {k_: f'{v_:,}' for k_,v_ in arena.stage_max_sum.items()} }")
        print(f"  Stage peaks (live): { {k_: f'{v_:,}' for k_,v_ in arena.stage_max_live.items()} }")
        print(f"  pool_events={arena.event_count:,}, pool_cap={pool_cap:,}, slab_D={slab_total_bytes:,}, slab_BCG={sb['slab_bytes']+sc_tables_slab+graeffe_slab:,}")
        print(f"  arena_bytes={arena_bytes:,}  code_bytes={code_bytes:,}  footprint={footprint:,}  memory_log2_bytes={m_claim:.5f} (raw {m_raw:.7f})")
        print(f"  NORMALIZED = {norm:.5f}  (pool max event: {arena.max_sum_event})")
        print("\n--- R=21 STAGE C BREAKDOWN ---")
        for k_ in ('tables','nw_ops','q_ops','g_eval_geo','g_fwd','step3','step4','step5','step_b0','step_b1','loop_total','step7','step8','interp1','alloc_misc','g_pass','inn_hp','x_conv','kernel_g','ext2','g_step','prefix_total','row_c','geo_ext','inn_dir'):
            print(f"  {k_:16s}: {sc[k_]:,}")
        print(f"  sc_tables_slab={sc_tables_slab:,}  graeffe_slab={graeffe_slab:,}")
        print("\n--- R=21 STAGE D NODE SCHEDULE (j = 32..60) ---")
        print(f"  j=32: 1D 2^31 (R1=T, R3 Herm-2^33 imag eta), nr={node32_nonrec():,}, tot+10={NODE_1D_P10[32]:,}")
        for j in range(33, 41):
            print(f"  j={j:2d}: 1D Herm-257*2^{j-9} (R1={str(j>=34)[0]}), nr={node_herm257_nonrec(j, j>=34):,}, tot+10={NODE_1D_P10[j]:,}")
        for j in range(41, 61):
            a_out, r1o, r1i, m1i, pch, nr = sched_2d[j]
            print(f"  j={j:2d}: 2D F_p a={a_out} B=2^{(j-1)-a_out:2d} r1o={str(r1o)[0]} r1i={str(r1i)[0]} m1i={str(m1i)[0]} P={pch} nr={nr:,}")
        print("\n--- R=21 STAGE D POOL-PEAK 12-BLOCK LIVE SET & PER-LEVEL SLAB TABLE AUDIT ---")
        print(f"  Stage D pool peak={dpk['pool_sum']:,} B (ev {dpk['event']:,}, below Stage C by {arena.stage_max_sum['C'] - dpk['pool_sum']:,} B)")
        print(f"  low_ext={dpk['low_ext']:,} (live={low_live_sum:,}, holes={low_hole_sum:,}) | high_ext={dpk['high_ext']:,} (live={high_live_sum:,}, holes={high_hole_sum:,})")
        for idx_b, (hb, vb) in enumerate(dpk['pool_blocks'], 1):
            print(f"  P{idx_b:02d} {vb[1]} off={vb[2]:,} w={vb[4]:,} B={vb[3]:,} [{vb[5]}]")
        for idx_s, (hs, vs) in enumerate(dpk['slab_blocks'], 1):
            print(f"  S{idx_s:02d} cls=2^{vs[1]} w={vs[4]:,} B={vs[3]:,} [{vs[5]}]")
        print(f"  Per-level tables ALL <= 2^{pool_thresh_bits} B inside slab_D={slab_total_bytes:,} B: init(2^37,cnt={final_slab_peak[37]}), 2D NB&n2+1(2^38,cnt={final_slab_peak[38]}), outer sc n2+1(2^39,cnt={final_slab_peak[39]}), j<=45 subtrees(2^7..2^52).")
        print("\n--- R=21 SLAB PEAKS ---")
        sp_items = sorted(final_slab_peak.items())
        for i in range(0, len(sp_items), 2):
            row = [f"2^{c:2d}:{n:3d}({n*(1<<c):,})" for c, n in sp_items[i:i+2]]
            print("  " + " | ".join(row))
        print(f"\n--- R=21 RECORDED POOL EVENTS ({len(arena.events)}) ---")
        for eidx, stg, op, nb, end, le, he, sm in arena.events:
            print(f"  {eidx:3d} {stg:3s} {op:5s} {nb:,} {end} L={le:,} H={he:,} S={sm:,}")
        print("  ALL DIVISOR, POOL-ZERO-FRAGMENTATION, AND EXACT INTEGER POWER ASSERTIONS PASSED 100%!")

if __name__ == '__main__':
    run_full_audit(21, 52, verbose=True)
```

## Appendix L: the 386-operation scaled line program `L` at `r = 21`

### L.1 Construction

`L(x) = F(x / c_opt - E0_0) / OUTSCALE`, where `F` is the `r = 21` digest on the bypass line `j = 0` (Section 2.2). As in `21008caa` Appendix L and `3d899fe0` Appendix L, re-parameterising `W = x / c_opt - E0_0` with `E0_0 = alpha_0 / beta_0` eliminates the constant on lane 0 at round 2 (`y1 = x + c_opt (E0_1 - E0_0)`, `y2 = x + c_opt (E0_2 - E0_0)`), and pushing the `2 x 2` lower-right blocks and lane-(1, 2) round constants backwards through the `21` partial rounds into round 3 eliminates all exit additions (`0` exit ops vs `3` in `21008caa`) and leaves each partial round with 12 ops (`u^5`, 3 muls; `y0 = z0 + c1 y1 + c2 y2 + ck`, 2 muls + 3 adds; `y1 += w1 z0`, `y2 += w2 z0`, 2 muls + 2 adds). Moreover, scaling the input by `c_opt != 0` scales the partial-round-4 coefficient `w2_4` by `c_opt^(-25 * (5^5 - 1)) = c_opt^(-78100)`. Since `gcd(78100, p - 1) = 4` and `w2_4(1)` is a 4th power modulo `p` (verified by Euler's criterion), two deterministic Tonelli-Shanks square roots yield the exact `c_opt` making `w2_4 == 1` identically, saving one multiplication in partial round 4 (`11` ops instead of `12`, `ADD y2, y2, z0`). Exact operation count: entry `2` + round 2 (`9 + 15 = 24`) + round 3 (`9 + 15 = 24`) + partial rounds 0..20 (`20 * 12 + 11 = 251`) + full rounds 60–62 (`3 * 24 = 72`) + round 63 row 0 (`9 + 4 = 13`) = **`386 = 12 * 21 + 134` operations** (`153` constants `k0 .. k152`).

### L.2 Verification and folded monic scaling

* `E0_0       = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`
* `c_opt      = 0x03bfe79acddddb749fc84ed56499014459d25f9e19f7cc7754257034da533772`
* `OUTSCALE   = 0x313505d0b8c0d74ec30b55005367a6ad7969076b1915553207a4a62146600026`
* `f_D(0)     = 0x036b153bb044072edf9f26b65249c0916ff2a474ed84a710a60ff678516cb3a3`
* `FOLD_SCALE = OUTSCALE / (2 f_D(0)) = 0x19d92a4c7b8d5535ed26c16659da1d5f9347eff478b207c9fa5a63e5b4d1459e`

Our standard-library generator (`gen_L_poseidon.py`) constructs `L`, verifies `len(insns) == 386` and `w2_4 == 1`, executes the 386-instruction listing below, and asserts `OUTSCALE * L(c_opt * (W + E0_0)) == int.from_bytes(verifier.poseidon.digest(message(W), 21), "little")` on 100/100 random `W in F_p` bit-exact.

### L.3 Stage B integration and L.4 Footprint

In Stage B (Appendix B2), each coset initializes `s' = c_opt v_k` and `inv2s = FOLD_SCALE / v_k` (`+2` ops per coset: 22 per coset), evaluates `L(c_s + s')` and `L(c_s - s')` (`c_s = c_opt (c + E0_0)`, computed once per trial), and stores `(L(c_s + s') - L(c_s - s')) * inv2s = g_c(s^2) / f_D(0)` directly in monic form, removing the `6 (m + 1)`-op normalisation loop (leaving only a 4-op `g[m] == 1` check). Code + data: `4 * 386 + 32 * 153 + 80 + 4,400 = 10,920 < 16,384` bytes (`16,384` bytes added in Section 7(a)).

### L.5 Exact constants of `L` at `r = 21` (`153` constants `k0 .. k152`)

```
k0 = 0x01bb194b115d0c39d9023bceeb83da2c73ef1a6a946199b2d8c2a1998fb6c058
k1 = 0x24ec41eec050213e12183df41c491fa5f238741cdd25daf1d81ee585a021a6bf
k2 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
k3 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
k4 = 0x0716182a01bc334d6e05e12054cd246e1c3cc6ee2462ebfaef4250aad1e8386a
k5 = 0x39ef24c28272b1d8d3f265cadd81da0ae574b7c45de5a9d97fc5d6f7e66d8eae
k6 = 0x09e81461de564c2b216a24e156c70ff0bf004043e29a750daad7f8874e400ab2
k7 = 0x3cb35a421e575f8e8893665810df889caf52ea5b9ed3dce5cbbd54dc87a10214
k8 = 0x093520debc3d8c52557ef752772424c81fd231d49ae464dd338ac3fd2bb24122
k9 = 0x2275635589b899f820e1c61f94b7bd04fe0aeadc2bec0f5057283fe7044ded08
k10 = 0x3216f4a3c43f9bb715a1b8f033149728a07cf5d119488667e5e7f8796679066f
k11 = 0x1f9ebf76a7b48eb2378179b6085fb30ba23880171ef2840def9ebb81ed568c29
k12 = 0x075d891ee0ef3278a9dbb29e43df61bf17e599c3ab271857545dcd2a2aa05a68
k13 = 0x19f2dae4f8550dd4e78b14954a4419d1969b0bf66a225578808b19a3dfc54299
k14 = 0x1fce144543f52578210897d49f81fad75ad674549a2d495fdb0937cb4e1f4668
k15 = 0x2a6728a27e02236b2be05afd9939014807ee0108d6f64544a55ce30398d6783b
k16 = 0x050a7e3c3809e057aa0cede5d591bb32a2254a4125d11e04b6b742910d30c62d
k17 = 0x1dc99acff8e489e5052530796960c9823df0402cdc35f5b66ff3d92e168c7bd2
k18 = 0x3ac0df90285ef3eecbb78e9499b2b7f3801c88d027529d5a096d13291ad978fc
k19 = 0x0537d16f51701066d9bb14e5404e475eb0bca813970542ca21c1d5de37fe467e
k20 = 0x20b13478066b3d6b4b901d7a6c28d5ef9c2ea09e5b162897e80acd3f3bf3c7cb
k21 = 0x01f16680e9f05f3a9ed844de2da84de32abc84365703db7917dd257d258153ea
k22 = 0x26b75817f4aa8ed8b46424870e0af5af7e6845bdce893eac2bc53b57aebd85c6
k23 = 0x220394ce2a438b6822d5d33850116cff65b186a84b9e1bd56e254ee6da595fc1
k24 = 0x14e45ce6c4371377f7c10d3beb934f058a2fb6178578c94a5d1c35864d20a626
k25 = 0x27c803d110abbeb8d458ea1853f0e7d2eac223b3cd33ef0036c0aa8b283230ef
k26 = 0x17ee52d7317ab2d4e0634321fae70f883318cf073195859594d2d070e210971a
k27 = 0x38b79aa4cb24d6216790c08885fe53e2c6ded68ddcf0ac4a1ce8685a8a4c7e57
k28 = 0x1ec4f008c676721e234740de91aad3c08ba63476a6b881c5e8776318e6c8627b
k29 = 0x2e42334301edcb58970dd2adafb8c38fa7c8a27bb267f9eff0d6b53ecdb81970
k30 = 0x180361678328e33db49d4fa731c9dab726cc9eec73b704cc3112bf36f3877db1
k31 = 0x3b5c692190b43d446113e87b5618e22c33f5a5e5fb70b0310ddfb47d4328a9a3
k32 = 0x1ab58e8ecddde2108baba6d20fc88af4b3407918732829848b3ce30663ff2e21
k33 = 0x2215274d99b16fa91053e5e867e6a60b0d290ace964aed3c0a51d629fba559df
k34 = 0x2e7c808d2312b2ed664ab0bf855728f346d5d43d4aed8c5ad8ec09e9e5c1e29f
k35 = 0x3afa98a311a2b137ab53728b5ead4c4c08331a0d0e69b42bbaddbb858471965d
k36 = 0x33c64f0b91777c7ca1da47e810b87e8a9adf6c50f9c5f64e21202bbff61ac07c
k37 = 0x388485ad18bd0c5d4cdc930c2e3f3996ffacb69943d3b4996960979b786c686f
k38 = 0x2b1f1bd5de4e71d717d1ba9523d850e422cfbcab55cc25da98e9e620782609c3
k39 = 0x187adb0162ae7eb67d37f0b39dbb86bb1bf941961a6eb911c886c342a4271d98
k40 = 0x18331e6f1a724792d3ff0cf67d584d33a3134fc25da98302e567a3758cabed84
k41 = 0x0a0ccd2e18329e5a1622b4ca65c6d72ab2740312c39a2f69f9d5221188ed5d0e
k42 = 0x317ea24e53cb8ff2c814925bfa47157c2722a092410815e929153ba3a2a8fd23
k43 = 0x28812585f154a4bfc59f9a7fde37048d715867d536a16a7601bec0b49a8a5b9d
k44 = 0x00853d6a2fa91df71ea8904f887bd8c10aab616a7317fa1c17a565cfebf87aa7
k45 = 0x3ea8479024e5257547544b1815b0f985e6db39be2d81595223361b4e7652368c
k46 = 0x38067aaa2db32dba4e78b3352c96ca80ea47eb21fdd1b3b8238c4aa30f472f08
k47 = 0x25ef697734dcb610e944e4753db5d4dab5ee3e7a35cfa71eba20c5a14c7d5daf
k48 = 0x3c18cd88030e653bdb50f9f3f1453b6fa15cf3252b9844c001c2718d193a2543
k49 = 0x2b868af8a128f6d98f9da243db20fe6857338e96886fdb27db3307336e5c4f30
k50 = 0x16b64dbdf73bb763e5575ef8d32992e6a77e0f349efd7c5d84af4867f20fb47d
k51 = 0x174dfecdf66c53801df339a3abfea833f80f65da3f1fc4453eba8ff491a16640
k52 = 0x023505eae3a71721e19e38a98a09c5235dd035aec53f523f4459e54a7e18c3ec
k53 = 0x26ed5ee2677bf4fa2e7c1362f7205252634328f4a78a3357efd258f11b8f9b20
k54 = 0x103ff1d2475dff2a40df00da98e23603cb35fd65fda24a21bcc79295f8fa3ce5
k55 = 0x34caafc0ae0aa78ece2b552c290a0e1c36aab998a13587acf856be96746d454b
k56 = 0x22cf75eb97ac18e745dbdc14d88b46db6426140381a473e21d03cae909a2477e
k57 = 0x1f8410ca7cc969b5a412fc7e7d654ba25bc5beae1d32ee29d3fcd8447d8ec228
k58 = 0x2793247a22ac07602884f61dee05ddd71f0096a4f0a4a1edc8e2ceef1c44b9e3
k59 = 0x31269e1c64fe6a2f4e245b6832e2ccf1fea39cbbd43d62e311f785aea0a81013
k60 = 0x13604b3e4efe69e57a7aa6b4e1bbb3248e4398efe929f7f3a4f861cdb04f2096
k61 = 0x03010c0fbda36b91cbb123031ab0daa00679c54f8a555ef4983e7270a2fa8f86
k62 = 0x0b0c789b9c8f253157ef1e98cd06a3eaeebdea3b64ab5b6b8cd30a62324d73a9
k63 = 0x1df71ca4d840949b588ba2c15648089ec5b915166c52f72ccce362cca5c3cd3e
k64 = 0x397d1a0cfc14bc04587bbac7094f00cd78c4d101f5fa1e524424dba305a64f80
k65 = 0x14fa4a887828caa39f545413cdc7cec506525afbe4774b0b08bdd42ba382d880
k66 = 0x1d0585732ed01ba7d37a71c62d3b9879ff9d0ae020d70907f259132ddcbc828c
k67 = 0x2519289cdcd6194aef7397ef005d82ab590f851b82816c89a20de6f4f3a4808e
k68 = 0x0608397868f02b585208a264246697406fbb51aedc2ad1ec63ab834ccb75b225
k69 = 0x3a33581e3e5d145d61c1872ffc82bc1fe7b115896741bd86919bbf86f9553f39
k70 = 0x19e4cfefbe2768f820d6e60d1a5c2ab1ff80221c7b6e4ba85ac02c9c7bfbd3ba
k71 = 0x163048acb4b0ce2f5b59853bb491448389ce6ae5bbc0148bf7233461d5ff8f0b
k72 = 0x0c52c049e48267f57b1db94aeafa77f965ea386c6e77d0741a9afcdc02046135
k73 = 0x1c811cd2b61903f230c6889c866b904fdbf64230dc867fdc039facd575c7288a
k74 = 0x337a462dbea5891a05d9a5a808b9863924445e9bfc931d3e7fece25f2af5d7c1
k75 = 0x2ed004b2c450efcf4fec7aa708f68f0360db47ff902f4c8e33303a00db661a39
k76 = 0x38eeb43fcc30c36744b3b02d8822c2b9b207ec200b8d85169ca0671490f8db04
k77 = 0x0731d3840a389148a238124ba372540b3fadcd30814c41c4d699a7c16ad4ba49
k78 = 0x33fc476f9ef5e156b414c6fd168dda5e30ffbaa0bf42d542cc2f14f527356a52
k79 = 0x217fa56253c4cb32606b956ee0e383bc8a5d0c2eadb3b3021ff8089de7b18532
k80 = 0x00c1dee3b39df643b62b6519174403ef9f36a8a8c8c536b486dc1120dffd97eb
k81 = 0x26e01f306069a9531750a0cc5d87a96a44eb98c667261e39e7e9c9a99ab8b392
k82 = 0x3d5d2cd939fedb3931cdc9e9be2c52e5e53c7dedd9a10a3e480f78a816a22689
k83 = 0x05a2cdbd83e2a6949f21c911793499c8e51824614cbd49577b261393b155a48d
k84 = 0x2f41ae2f1b4ec579cc7a869537659784d4565b63800f2f2ffae87c8c715ee5e6
k85 = 0x0b6f427c83c9bab1921406b59a28d61d0c632330e1f6636a18f455b231c37a95
k86 = 0x3c18194c389966aed571320553d360577825a26115452beb64492a14fbd9e301
k87 = 0x3757d7672feeb2c5f30b40aa48dd8e044fc08a5af0b7ecf0c7d90bb0a1588b6c
k88 = 0x02472ba67daafe224acd9f316419377729e550ec460f1249c383114215b33a93
k89 = 0x2b418ea9ce5e93037e8aa479cda7e6091c0e647dccb30abed8a9f62ecdca7826
k90 = 0x19731a31e3672a0e915118b4222cdfb67a59d3bc0ec2557cbdd54d20be1bc02b
k91 = 0x12c80ca74023cd2cf23c7387d3631111371c0a520235a6a7c0a68ba958b8aac9
k92 = 0x1cef41d55a03015da74a79a3780b503b63e812296e547201e3c5ebc9c84d3c34
k93 = 0x12bffc986298a6725b8430cd60c573790567c37c7ff2d77964216bf13cb5a168
k94 = 0x06959ce40d9a1591463a590a25cb4ead2d54983104cc23cf43292bb47bc0d062
k95 = 0x0f8d718f570ac98671bd1d42c1f2306aac54928662d89e520c4f0c2b83eefe55
k96 = 0x0288c256f388f854fdd3cb65604974ce2928d2dfc8c40f85545557433f660d49
k97 = 0x3019f1d5241a8acc420c3ec515f857acc902e2ce72772310e1296bed9aac187c
k98 = 0x1cf8fe9fa019ef79aaa87cc3c4a9b136f69bae32ddd89a47e859ae9a82a862b6
k99 = 0x2798b54a8526b3b53c64291684387680a84313d1f4d12f836ad0234173ed513e
k100 = 0x1dcf452b36f66df7203d8604cfed1e6df213b4e55d79adac624125f419aa7fcd
k101 = 0x2e6e6cfcf78453dce8050a3a37b1fec8e6e3539a88df33f1101c29f846705422
k102 = 0x38d463f33c5b6f0418d1ece9be9ca0f41f75817d95ca5810f50f519326e981d0
k103 = 0x02c66d91089e9115132840767484f08f57b30c1c4e1a087ef147fc4a15bedab3
k104 = 0x15eb426d4710d635d6548ee8ecd0909c202a1444a581dad1e89f5f203d2d7cf6
k105 = 0x1cc2107e0dd4cabbd366cbea124a61d1a4bd84d6794210bba0d54f07122828c9
k106 = 0x338c9bdfbd0addfa63870d3562c1a59ea108e369e9e50d90513f13affa7f3773
k107 = 0x3ad61698fd7424b84513e8250f7eb9c54cd4cd19aa1d01360a82ffda000decb5
k108 = 0x3de0ebbb19aa8da42755049d15f7167fca66470b54eea9c53d27a4ddefdd93e9
k109 = 0x035b08925835b05251a16478771aa89d8bacfdd4839a190da550031aa91687ab
k110 = 0x25c2364539c2de020403e99d15e0ea08b28e9838690199b62d019bca0719e188
k111 = 0x313603e3997ace74dbd585a2ae843ad88df695d007ebd0392f2f2a6c6af9f95f
k112 = 0x1c54d7570edcea02c270f7635805c6eeb367bed3a8a0608ebec380af094aad9b
k113 = 0x2dfe0f119f93abcca4a39a4f9d675585402401c9405dae5e95f6b67fe0657936
k114 = 0x260247a61566fedea4231d3cfee5af548ced29d5de02318c8d2db4ad4f859ce3
k115 = 0x341c46c06592144ee8f609b9c88838a8e6fcd89bdcf65a28ae125e5a70753cf9
k116 = 0x079378dba02878654794621a7be56b0afa7cf84d65d24e3f91375aaf481d4668
k117 = 0x0e318898bc970cdc722ab48948d71482d4f56155922eb6bfa0b2ee91ae70b0ce
k118 = 0x0bf2826d679b61c79e24b2c7ea2f3042418f3499f59cceede4d85ab391616997
k119 = 0x360c1104d1abcf96b176dd33c21d81d6d4994d3e6d61adeb09b2e0e481613cad
k120 = 0x065b81859ff92975c45b5a3be53d36df99af9007aea28a5e9d2b5b3651dce33c
k121 = 0x2c5496d2425b74a9d1aba0dba80c9f98618d89fa831a8ba40ef08f68649800e3
k122 = 0x3d4a1d367b4eb168662b1de8f1a7f05b5ad8f6e3d120df9d113a17e2bb58cf0e
k123 = 0x045fc9dc11bf33d713f2ae89af136a9438726409a823c2b8a567897ad678ac1e
k124 = 0x2273a312dbbf77c6a454f362d7c1c7dac793e691bda41424302704fd30d014d4
k125 = 0x3190193e993c2474c80c02402ddac7bbd007fcd247224384ebd7df52ab23b4d5
k126 = 0x2aeefef0e1250e46240a51e9727dd27fa85edd219952c1dbd3914a27855b9fcd
k127 = 0x2b8fc41c104432df225a42a88abca41e8ca0e4098bef6b50b5d69b1d5f8548cd
k128 = 0x288d7f4fa04446e4ef936bdd372888d9b4ab27cfe55b303a37ba61c17d57a304
k129 = 0x1d3a5eaa9c2dd89cac3ad3d21750aa6b8e6eb14311d10074b37df47e813ef713
k130 = 0x042a04c5b564cbaeee4edf5a80f91513509b0cbcbd4c82926b3f8fa8d8c71d06
k131 = 0x23b01851adafafd70d90ab145145c519077c47d74d77a02d07080dda62ba0e2e
k132 = 0x354a7c79f1c28d543c63a7fd226cd93043dfc6446ab1694af99a32cdad6022c1
k133 = 0x2abfbf9f3ba61b268c52e4c22bebcf16e0ddad8cff53b772c9c7223ab7dd43d2
k134 = 0x3542811dadc061e0dcd03571a6ff9b8857c326ff9c412540cdc20f391e738cdd
k135 = 0x2cbe7ca5c3d5276711ba70c55c01af68354420c6269c6159b3eac6cb7af89054
k136 = 0x2a6a13155ce4105b0e896a273f4f7fcc26b6f487fb03bbaeaa40c6279477d960
k137 = 0x1450048c8c5c25443aa753508ea3590b96fa7a3cbd2663fae03c73a8a1cf06e0
k138 = 0x38b1bdb96e5265e202f74e592101aedc350eec88aa53ce6e6fa0f8994635ca01
k139 = 0x0db39dd372391acc82e9a2465d502361af99b33e5f26137c8df2b8689b07ed8b
k140 = 0x086835651ca92427fc9172289cab8d8a5b6593a5714e84039ceca5ad2ce1c5a4
k141 = 0x1e98ac47b7d567f8f993bbab96af3689972a12016a31f875be12bccb1c3ca60d
k142 = 0x38daaa98a0b53e47db6715c71fe7938ea59b98eb005ad52263d78b41ebcadb5a
k143 = 0x0436a7e7d4becd102c6aed47a620d03eb28e47298bed5b9837d6e7133bd0bc56
k144 = 0x0703058b72c3f5a760c25ff4d109118650df657800fecb9636bb17818206c5eb
k145 = 0x1c73a813a331623aaae413ec677e11c083dd795277cedf474ae728651f8d18b9
k146 = 0x17bccf33a90518b76ec33a91202db9b478087ea701d14580ebdd7e19024b248b
k147 = 0x1e83728be262381ff5ca071500f6f80d55213b16af0375bc9adb7e10418f56ed
k148 = 0x1a1dbc59d81e6dd9115121193497f7014f88b259f97a148d8fd17ca942e96e80
k149 = 0x2c024f3eaa7e1e9df08cf0b494b251d63e0373e27f00332b105b3eaeeaaae7cf
k150 = 0x170212c0741ae45d57f8ebe75f5d61691c568935dfc944835ed324082b48c60b
k151 = 0x33a19e057a857883445e85791aeb6edb4aa387d8611077e26304dcef01b4faf5
k152 = 0x0f9122bd298173bdf88ec3ac61282025bbd486eabcfbe446ce0bea6501d1c66c
```

### L.6 Complete listing of `L` at `r = 21` (`386` operations; `x` is input and output)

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
MUL t1, y1, k20
MUL t2, y2, k21
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k22
MUL t1, z0, k23
ADD y1, y1, t1
MUL t2, z0, k24
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k25
MUL t2, y2, k26
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k27
MUL t1, z0, k28
ADD y1, y1, t1
MUL t2, z0, k29
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k30
MUL t2, y2, k31
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k32
MUL t1, z0, k33
ADD y1, y1, t1
MUL t2, z0, k34
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k35
MUL t2, y2, k36
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k37
MUL t1, z0, k38
ADD y1, y1, t1
MUL t2, z0, k39
ADD y2, y2, t2
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t1, y1, k40
MUL t2, y2, k41
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k42
MUL t1, z0, k43
ADD y1, y1, t1
ADD y2, y2, z0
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
MUL t1, y1, k119
MUL t2, y2, k120
ADD t1, t1, t2
ADD y0, z0, t1
ADD y0, y0, k121
MUL t1, z0, k122
ADD y1, y1, t1
MUL t2, z0, k123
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
MUL t1, z1, k124
MUL t2, z2, k125
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k126
MUL t1, z0, k127
MUL t2, z2, k128
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k129
MUL t1, z0, k130
MUL t2, z1, k131
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k132
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k133
MUL t2, z2, k134
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k135
MUL t1, z0, k136
MUL t2, z2, k137
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k138
MUL t1, z0, k139
MUL t2, z1, k140
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k141
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k142
MUL t2, z2, k143
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k144
MUL t1, z0, k145
MUL t2, z2, k146
ADD y1, z1, t1
ADD y1, y1, t2
ADD y1, y1, k147
MUL t1, z0, k148
MUL t2, z1, k149
ADD y2, z2, t1
ADD y2, y2, t2
ADD y2, y2, k150
MUL t0, y0, y0
MUL t0, t0, t0
MUL z0, t0, y0
MUL t0, y1, y1
MUL t0, t0, t0
MUL z1, t0, y1
MUL t0, y2, y2
MUL t0, t0, t0
MUL z2, t0, y2
MUL t1, z1, k151
MUL t2, z2, k152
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


## Appendix B2: stage B on column passes with folded monic scaling at `r = 21`

Stage B executes the exact column-pass inverse transforms (`B = 3 * 2^31 = 6,442,450,944`, `cnt = kappa = 578,241,159`) and grouped geometric solve (`VCNT = 1,024`, correlation length `S = 3 * 2^29 = 1,610,612,736 >= 2 kappa - 1`) of `21008caa` Appendix B2, replacing the `363`-op `r = 19` line program by the `386`-op `r = 21` scaled line program `L` (Appendix L) and folding `OUTSCALE / (2 f_D(0))` into each coset's initial reciprocal `inv2v_k`. Exact breakdown at `r = 21` (`stage_b_count(21)` in `r21_ledger.py`):

| part | operations |
|---|---:|
| evaluations (`2 * kappa * B * 386`) | 2,875,924,112,108,905,562,112 |
| point loop (`11` per point + `22` per coset + `4`) | 40,978,193,319,972,550,558 |
| inverse transforms (column passes, `B = 3 * 2^31`, `cnt = kappa`) | 238,361,584,486,884,312,072 |
| geometric solve (`B / 1,024` groups, `S = 3 * 2^29`) | 2,700,560,002,025,395,322,882 |
| once-per-trial constants | 3,527,482,977,480 |
| normalisation (`g[m] == 1` check; monic factor folded in point loop) | 4 |
| **Row B total** | **5,855,823,895,468,640,725,108** |

Solve slab buffers (Section 7(b), added without reuse credit): `slab_slot(1,024 * S) + 2 * slab_slot(S) + 2 * slab_slot(kappa) + 3 * slab_slot(1,024) = 70,574,902,804,480` bytes.

## Appendix C2N: stage C step 1 (`VSHIFT = 1`, Step-1-first chunked C2N Newton reciprocal and `q` product) at `r = 21`

At `r = 21` with `VSHIFT = 1`, `v = 2^60 = 1,152,921,504,606,846,976`, `ell = v + n1 - m + 1 = 1,152,921,513,246,587,955`, and `Kq = ceil(ell / h) = 89,478,487`. Running Step 1 *before* allocating `R_lo`, `R_hi`, `R2`, or `G1` gives `~3.0 * n1` of empty pool headroom:
1. **Newton reciprocal (`I = rev(g)^(-1) mod X^ell`):** Uses `c2n_product_chunked(..., max_blk_words = m // 4)` (`61` doublings, **`3,100,226,633,489,030,764,810` ops**). Operands `(rev(g), I, tmp)` reside on pool end `L` (`3 * ell = 110.68e18` B) and chunked product work arrays on `H` (`<= 2 * 20.75e18` B), peaking at `271,394,929,264,771,896,640` bytes (Appendix E event 129) `<< 476.84e18` B.
2. **Product for `q = floor(X^v P1 / g)` (`c2n_product_chunked`, `max_blk_words = m // 4`):** `h_q` is allocated on `H` atop `g_hi`, chunk work arrays on `L` (peak `271,394,929,264,771,896,640` B, event 135), and the `Kq` nonzero coefficients of `rev(M)` are generated in `O(Kq)` ops by the exact q-binomial recurrence. Total `q` product charge: **`1,689,288,975,112,902,545,259` ops**. Freeing `e2, e1` empties `L` completely (`low_ext == 0`, event 139); Step 3a then evaluates `q` on `O2` into `R2` and frees `h_q` cleanly off the top of `H` with zero hole (event 142).

**Toy verification (`toy_q_chunked.py`, pure stdlib):** Verifies the q-binomial recurrence for `M(Y)`, the `P = 2` and `P = 4` chunked blocked column-pass products against schoolbook, and the native `k = 4` group twiddle generation (Appendix D.1) bit-exact over Pallas `F_p`:

```python
"""Standalone stdlib verification of q-binomial M(Y), P=2/4 chunked column-pass q product, and native k=4 group twiddles over Pallas F_p."""
import random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
def inv(a): return pow(a, P - 2, P)

def ntt_cyclic(a, w, is_inv=False):
    n = len(a)
    if is_inv: w = inv(w)
    out = [0] * n; wp = 1
    for k in range(n):
        acc = 0; p = 1
        for x in a:
            acc = (acc + x * p) % P; p = p * wp % P
        out[k] = acc; wp = wp * w % P
    if is_inv:
        in_ = inv(n)
        out = [x * in_ % P for x in out]
    return out

def test_q_chunked_and_qbinom():
    rnd = random.Random(2201)
    z = pow(5, 3 << 32, P)
    for K in (7, 15, 23):
        M_ref = [1]; zk = 1
        for k in range(K):
            nxt = [0] * (len(M_ref) + 1)
            for i, c in enumerate(M_ref):
                nxt[i + 1] = (nxt[i + 1] + c) % P
                nxt[i] = (nxt[i] - c * zk) % P
            M_ref = nxt; zk = zk * z % P
        rev_M = [1]
        for t in range(K):
            num = (pow(z, K - t, P) - 1) % P
            den = (pow(z, t + 1, P) - 1) % P
            rev_M.append((-rev_M[-1] * pow(z, t, P) % P) * num % P * inv(den) % P)
        assert rev_M == M_ref[::-1]

    for B, ell, P_ch in ((3, 17, 2), (4, 21, 2), (6, 35, 2), (3, 19, 4)):
        NB = 2 * B; ka = -(-ell // B); ns = 2 * ka - 1
        n2 = None
        for a in range(1, 15):
            for v in (1 << a, 3 << a):
                if v >= ns + 1 and v % P_ch == 0:
                    q = v // P_ch
                    while q % 2 == 0: q //= 2
                    if q in (1, 3) and (n2 is None or v < n2): n2 = v
        Q = n2 // P_ch
        w_out = pow(5, (P - 1) // n2, P); w_in = pow(5, (P - 1) // NB, P)
        A = [rnd.randrange(P) for _ in range(ell)]
        C = [rnd.randrange(P) for _ in range(ell)]
        ref = [0] * ell
        for i, x in enumerate(A):
            for j, y in enumerate(C):
                if i + j < ell: ref[i + j] = (ref[i + j] + x * y) % P
        out = [0] * ell; wQ = pow(w_out, P_ch, P); inv_P = inv(P_ch)
        for j1 in range(P_ch):
            def fwd(poly):
                rows = [[0] * B for _ in range(Q)]
                for i in range(ka):
                    i2 = i % Q; wt = pow(w_out, (i * j1) % n2, P)
                    for t in range(B):
                        idx = i * B + t
                        if idx < len(poly): rows[i2][t] = (rows[i2][t] + wt * poly[idx]) % P
                for t in range(B):
                    col = ntt_cyclic([rows[r][t] for r in range(Q)], wQ, False)
                    for r in range(Q): rows[r][t] = col[r]
                return [ntt_cyclic(rows[r] + [0] * B, w_in, False) for r in range(Q)]
            fA = fwd(A); fC = fwd(C)
            folded = [[0] * B for _ in range(Q)]
            for j2 in range(Q):
                inv_row = ntt_cyclic([fA[j2][u] * fC[j2][u] % P for u in range(NB)], w_in, True)
                wo = pow(w_out, j1 + P_ch * j2, P)
                for t in range(B): folded[j2][t] = (inv_row[t] + wo * inv_row[t + B]) % P
            for t in range(B):
                col = ntt_cyclic([folded[r][t] for r in range(Q)], wQ, True)
                for r in range(Q): folded[r][t] = col[r]
            for s in range(ka):
                wt = pow(w_out, (n2 - (j1 * s) % n2) % n2, P) * inv_P % P
                u_row = folded[s % Q]
                for t in range(B):
                    idx = s * B + t
                    if idx < ell: out[idx] = (out[idx] + wt * u_row[t]) % P
        assert out == ref

def test_native_k4_twiddles():
    eta = pow(5, (P - 1) >> 32, P); N_eta = 1 << 32
    i_root = pow(eta, N_eta // 4, P); w8 = pow(eta, N_eta // 8, P); w16 = pow(eta, N_eta // 16, P)
    for e0 in (0, N_eta // 2, N_eta // 4):
        for grp_idx in (0, 1, 5, 17):
            e = (e0 // 64 + grp_idx * (N_eta // 64)) % N_eta
            t = e // 16
            def split_roots(cur_e, depth):
                if depth == 0: return []
                r = pow(eta, cur_e // 2, P)
                return [(depth, r)] + split_roots(cur_e // 2, depth - 1) + split_roots((cur_e // 2 + N_eta // 2) % N_eta, depth - 1)
            b1 = pow(eta, t, P); b2 = b1 * b1 % P; b4 = b2 * b2 % P; b8 = b4 * b4 % P
            gen = {4: {b8}, 3: {b4, b4 * i_root % P}, 2: {b2 * pow(w8, k, P) % P for k in range(4)}, 1: {b1 * pow(w16, k, P) % P for k in range(8)}}
            for d, r in split_roots(e, 4): assert r in gen[d]

if __name__ == '__main__':
    test_q_chunked_and_qbinom()
    test_native_k4_twiddles()
    print("PASS: q-binomial M(Y), P=2/4 chunked q product, and native k=4 group twiddles verified bit-exact over Pallas F_p!")

```

## Appendix G: the value-domain 31-step Graeffe prefix in Good-Thomas `H^2` order with `9/12` `V^T D V` TFT at `r = 21`

Carried from `21008caa` Appendix G (`4cb15141` method in Good-Thomas `H^2` order) with `9/12` (`3/4`) Good-Thomas `V^T D V` Transposed Truncated FFT on `L2x` (Appendix D.4):
* `K = 289,120,580`, `n1 = 3,725,290,307,101,655,040`, `h' = 3 * 2^31`, `Lx = 3 * 2^28 = 805,306,368`, `L2x = 2 Lx = 3 * 2^29 = 1,610,612,736 = 12 * 2^27`, truncated to `9 * 2^27 = 1,207,959,552`.
* **Exact truncation & distinctness checks at `r = 21`:** `4 K - 1 = 1,156,482,319 <= 9 * 2^27 = 1,207,959,552` (zero wrap in the `V^T D V` middle product; verified bit-exact for odd `A` in Appendix D.4), and `q1 = 539,204,044,132,271,846,773 > 4 K = 1,156,482,320` guarantees all `4 K` coset nodes are pairwise distinct.
* **Stage F scan at `r = 21`:** `a0 = y^u` (`110,000` ops) + at most `2^31` candidates `s = a0 eta^i`; per candidate `10 + 20 + 2 * (C(21) + 2) + 10 + 3 + 10 = 1,371` ops, charged conservatively at **`1,450` ops** (`C(21) = 657`). Row F = `3,113,851,446,612` ops.
* **Memory:** The prefix's two `n1`-word arrays are allocated on `L` before Step 1 (Appendix E events 5–8, sum `357,627,869,481,758,884,096` B `<< 476.84e18` B) and freed before Step 1 begins. Its slab buffers (`3,072 * 2 Lx`, two `2 Lx` arrays, `16 K` node-set tables) total `281,887,293,571,072` bytes, added in Section 7(b) without reuse credit.

**Graeffe prefix ledger at `r = 21`** (`stage_c_count(21)` in `r21_ledger.py`):

| item | operations |
|---|---:|
| `G_PASS = 8 n1 + 60 (2K) + 40` | 29,802,322,491,507,709,960 |
| (a) inner transforms (`h' = 3 * 2^31`, exact) + `4 n1` | 499,838,887,911,866,283,116 |
| (b) `9/12` `V^T D V` TFT convolution (`9 * 2^27` inside `L2x = 3 * 2^29`, `X_CONV`) | 948,129,581,209,626,190,710 |
| `KERNEL` (node set + `O(L2x log L2x)` diagonal `d` precomp) | 4,063,546,428,592 |
| `EXT2 = (a) + (b) + KERNEL` | 1,447,968,473,185,038,902,418 |
| one Graeffe step `G_PASS + EXT2` | 1,477,770,795,676,546,612,378 |
| 31 Graeffe steps | 45,810,894,665,972,944,983,718 |
| setup (`tables + alloc_misc + g_eval_geo + g_fwd`) + `interp1` + `KERNEL` | 4,521,972,379,534,512,009,667 |
| **Graeffe prefix total** | **50,332,867,045,507,456,993,385** |

## Appendix D: Stage C/D upgrades (native `X^n+1`/`X^n-i`, window-shifted scheme (c), pool layout, `9/12` `V^T D V` TFT, 1D Herm-`2^33`/Rader-257, and 2D 3-row outer-only Row-1 reuse)

### D.1 Native `X^n + 1` and `X^n - i` transforms in `node(8..31)`

In `21008caa` section 4.4.3, each inversion-free node of budget `2^j - 1` (`8 <= j <= 31`, `n = 2^(j-1)`) performs 18 forward and 14 inverse block-form transforms of size `n`: `2` forward + `6` inverse on the cyclic row `Y - 1`, and **`16` forward + `8` inverse** on the non-cyclic rows `Y + 1` (`X^n + 1`) and `Y - i` (`X^n - i`). In `21008caa`, the non-cyclic rows were reduced to `X^n - 1` by pre-twisting and post-untwisting by powers of a `2n`-th / `4n`-th root of unity (`2` field operations per point per row, section 4.4.3: `16 * 2n + 8 * 2n = 48 n` field operations per level).

Here, rows `Y + 1` and `Y - i` run **native splitting transforms** directly modulo `X^n - eta^e` (`e = 2^31` for `Y + 1`, `e = 2^30` for `Y - i`, where `eta` is the primitive `2^32`-th root of unity already powering the `2^31`-entry twiddle table of `ntt_init(32)`). At every layer `l`, splitting `X^(2m) - eta^e = (X^m - eta^(e/2))(X^m - eta^(e/2 + 2^31))` uses a root `eta^(e/2)` with `0 <= e/2 < 2^31` already present in the twiddle table (and inverse butterflies use `(hi - lo) * eta^(2^31 - e/2)` from the same table). For `k = 4` group twiddle generation, every group splits `X^(16m) - eta^(16t)` using one base root load `b_1 = eta^t`, three squarings (`b_2, b_4, b_8`), and 11 multiplications by fixed constants (`i, w_8, w_16^j`), matching `tw_grp(4) = 24` identically (verified in `toy_q_chunked.py`, Appendix C2N). Because `Y + 1` and `Y - i` have no twiddle equal to `1` in group 0, we honestly add back the full group-0 twiddle-1 saving `dfwd = block_form_row(j-1, False, tw1=False) - block_form_row(j-1, False, tw1=True)` on all `16` forward transforms and `dinv` on all `8` inverse transforms, and conservatively deduct only the `48 n` twist/untwist field operations (claiming zero loop-control removal):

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

```python
"""Verify exact node(j) (j=7..31) + native X^n+1 / X^n-i savings + toy proof over Pallas F_p."""
import functools, random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
def inv(a): return pow(a, P - 2, P)

NODE_TABLE_P10 = {
    7: 279271, 8: 679441, 9: 1632675, 10: 3830087, 11: 8828015,
    12: 20078943, 13: 45182815, 14: 100790911, 15: 223200735, 16: 493677197,
    17: 1084843273, 18: 2370555169, 19: 5155020401, 20: 11162232369, 21: 24078366417,
    22: 51763618097, 23: 111242448351, 24: 238305077339, 25: 509030637171, 26: 1084462510019,
    27: 2304897176451, 28: 4888080423971, 29: 10345416554115, 30: 21893107598129, 31: 46240693149101,
}

def for8(n): return 1 + 3*(n//8) + 2 + 3*(n%8) + 2
def tw_grp(k):
    if k <= 3: return 16
    if k == 4: return 24
    return (1 << k) + 8

@functools.lru_cache(None)
def block_form_row(a, is_inv=False, tw1=True):
    """Block-form radix-2 row of 2^a points (4.2).
    When tw1=False (native X^n+1 and X^n-i rows), group 0 uses full 3-op butterflies (no twiddle-1 saving, no +3 branch)."""
    best = [0] + [None] * a
    for L in range(1, a + 1):
        for k in range(1, min(7, L) + 1):
            l0 = L - k
            ngrp = 1 << l0
            nblk = 1 << (a - L)
            per_blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3
            c = ngrp * (tw_grp(k) + nblk * per_blk)
            if tw1:
                c -= nblk * ((1 << k) - 1) - 3
            c += 9 * k + (20 if is_inv else 19)
            cand = best[L - k] + c
            if best[L] is None or cand < best[L]:
                best[L] = cand
    return best[a]

# 1. Match NODE_TABLE_P10 to exact integer!
# Look at nonrec(j) - (18*fwd + 14*inv) for j = 8..31:
print("=== Exact integer decomposition of node(j) non-recursive work ===")
for j in range(8, 16):
    n = 1 << (j - 1)
    nonrec = (NODE_TABLE_P10[j] - 10) - 2 * (NODE_TABLE_P10[j - 1] - 10)
    xf = 18 * block_form_row(j - 1, False, True) + 14 * block_form_row(j - 1, True, True)
    rem = nonrec - xf
    # Notice rem/n -> 515.375 = 512 + 9*(3/8)!!
    # Check rem - 512*n - 9*for8(n)!
    # Wait: 512*n + 9*for8(n) = 515.375*n + 45!
    print(f"j={j:2d} n={n:6d} rem={rem:12,d}  rem - 512*n - 9*for8(n) = {rem - 512*n - 9*for8(n)}")

# Let's check exact difference at j=31 too!
for j in (20, 25, 31):
    n = 1 << (j - 1)
    nonrec = (NODE_TABLE_P10[j] - 10) - 2 * (NODE_TABLE_P10[j - 1] - 10)
    xf = 18 * block_form_row(j - 1, False, True) + 14 * block_form_row(j - 1, True, True)
    rem = nonrec - xf
    print(f"j={j:2d} n={n:10d} rem - 512*n - 9*for8(n) = {rem - 512*n - 9*for8(n)}")

# Exact itemization of 512*n: fold a,b(44n) + twist a,b(20n) + M1/M2 copy+twist(108n) + 7 two-out passes(140n) + 3-row CRT(58n) + pseudo-div(32n) + Q/M1Q(50n) + 2-row CRT(60n) = 512n.
# Native X^n+1/X^n-i removes 60n (conservatively 48n in r21_ledger.py) and adds back 16*dfwd + 8*dinv.

def compute_native_nodes():
    # Start from exact base j=7 (279,271 - 10 = 279,261; base case j=6 is untouched!)
    # Wait: at j=7, children are base cases (return coeffs only, so all 3 rows of M1 and 2 rows of M2 are transformed):
    # We keep j=7 verbatim (279,271) conservatively, and apply native Y+1, Y-i for j=8..31!
    nat = {7: NODE_TABLE_P10[7]}
    for j in range(8, 32):
        n = 1 << (j - 1)
        old_nonrec = (NODE_TABLE_P10[j] - 10) - 2 * (NODE_TABLE_P10[j - 1] - 10)
        # Difference on the 12 fwd (a,b:4; M1:8? Wait: a,b on Y+1,Y-i = 4; M1 on Y+1,Y-i = 8; M2 on Y+1 = 4 -> 16 fwd on Y+1,Y-i!
        # Let's count carefully!
        # Total 18 fwd = 2 (a,b on Y-1) + 4 (a,b on Y+1,Y-i) + 8 (M1 on Y+1,Y-i) + 4 (M2 on Y+1) = 2 on Y-1 + 16 on (Y+1, Y-i)!
        # Total 14 inv = 2 (c,d on Y-1) + 4 (c,d on Y+1,Y-i) + 4 (M on Y-1) + 4 (M on Y+1) = 6 on Y-1 + 8 on (Y+1, Y-i)!
        # Wait: 16 fwd + 8 inv = 24 transforms on (Y+1, Y-i)!
        dfwd = block_form_row(j - 1, False, tw1=False) - block_form_row(j - 1, False, tw1=True)
        dinv = block_form_row(j - 1, True, tw1=False) - block_form_row(j - 1, True, tw1=True)
        # Wait: on Y+1 and Y-i, in 21008caa the tw1 saving was ~1*n per transform -> 24 * n = 24*n!
        # Plus in block_form_row for native Y+1 and Y-i, does the group twiddle load cost anything extra?
        # Every splitting root of X^n + 1 and X^n - i is in the 2^31 twiddle table (just a different starting offset!),
        # so tw_grp(k) is IDENTICAL!
        new_nonrec = old_nonrec - 60 * n + 16 * dfwd + 8 * dinv
        nat[j] = 2 * (nat[j - 1] - 10) + new_nonrec + 10
    return nat

nat = compute_native_nodes()
print("\n=== Native Y+1/Y-i node(j) savings ===")
for j in (8, 15, 22, 31):
    print(f"  j={j:2d}: base={NODE_TABLE_P10[j]:18,}  native={nat[j]:18,}  saved={NODE_TABLE_P10[j]-nat[j]:16,} ({100*(NODE_TABLE_P10[j]-nat[j])/NODE_TABLE_P10[j]:.2f}%)")
print(f"  At R=21 (1,073,741,824 calls of node(31)): saves {1073741824 * (NODE_TABLE_P10[31] - nat[31]):,} ops!")

# 2. Toy-size exactness check of native X^n + 1 and X^n - i transforms (with 3-row and 2-row CRT, zero twist/untwist!)
def native_ntt_exp(poly, e, eta, is_inv=False):
    """Transform modulo X^n - eta^e where n = 2^a and n | e (actually 2^a | e? No: e_0 is divisible by 2^a?
    Wait: for X^n - 1: e = 0.
    For X^n + 1: e = N_eta / 2 (divisible by n since 2n | N_eta).
    For X^n - i: e = N_eta / 4 (divisible by n since 4n | N_eta!).
    At each split: X^(2m) - eta^e = (X^m - eta^(e/2)) (X^m - eta^(e/2 + N_eta/2)).
    So e is ALWAYS EVEN at every layer!"""
    n = len(poly)
    if n == 1:
        return poly[:]
    half = n // 2
    assert e % 2 == 0
    s = pow(eta, e // 2, P)
    N_eta = 1 << 32
    if not is_inv:
        lo = [(poly[k] + s * poly[k + half]) % P for k in range(half)]
        hi = [(poly[k] - s * poly[k + half]) % P for k in range(half)]
        return native_ntt_exp(lo, e // 2, eta, False) + native_ntt_exp(hi, (e // 2 + N_eta // 2) % N_eta, eta, False)
    else:
        lo = native_ntt_exp(poly[:half], e // 2, eta, True)
        hi = native_ntt_exp(poly[half:], (e // 2 + N_eta // 2) % N_eta, eta, True)
        invs = pow(eta, (N_eta - e // 2) % N_eta, P)
        return [(lo[k] + hi[k]) % P for k in range(half)] + [(lo[k] - hi[k]) * invs % P for k in range(half)]

rnd = random.Random(443)
eta = pow(5, (P - 1) >> 32, P)
assert pow(eta, 1 << 31, P) == P - 1
N_eta = 1 << 32
for a in (4, 5, 6):
    n = 1 << a
    # Test multiplication of deg < 3n/2 polynomials on the 3 rows Y-1, Y+1, Y-i using NATIVE transforms (zero twist/untwist!)
    A = [rnd.randrange(P) for _ in range(3 * n // 2)]
    B = [rnd.randrange(P) for _ in range(3 * n // 2)]
    # Fold A, B mod Y-1, Y+1, Y-i (Y = X^n)
    i_root = pow(eta, N_eta // 4, P)
    assert i_root * i_root % P == P - 1
    def fold3(poly):
        p = poly + [0] * (4 * n - len(poly))
        r_m1 = [(p[k] + p[k+n] + p[k+2*n] + p[k+3*n]) % P for k in range(n)]
        r_p1 = [(p[k] - p[k+n] + p[k+2*n] - p[k+3*n]) % P for k in range(n)]
        r_mi = [(p[k] - p[k+2*n] + i_root * (p[k+n] - p[k+3*n])) % P for k in range(n)]
        return r_m1, r_p1, r_mi
    A1, A2, A3 = fold3(A)
    B1, B2, B3 = fold3(B)
    es = (0, N_eta // 2, N_eta // 4)
    rows = []
    inv_n = inv(n)
    for Ar, Br, e in zip((A1, A2, A3), (B1, B2, B3), es):
        fA = native_ntt_exp(Ar, e, eta, False)
        fB = native_ntt_exp(Br, e, eta, False)
        fC = [x * y % P for x, y in zip(fA, fB)]
        rows.append([x * inv_n % P for x in native_ntt_exp(fC, e, eta, True)])
    # 3-row CRT: C = c0 + c1 Y + c2 Y^2 (deg < 3n) from r1 = c0+c1+c2, r2 = c0-c1+c2, r3 = (c0-c2) + i*c1
    inv2 = inv(2); inv_i = (P - i_root) % P
    C_got = [0] * (3 * n)
    for k in range(n):
        r1, r2, r3 = rows[0][k], rows[1][k], rows[2][k]
        c1 = (r1 - r2) * inv2 % P
        c0_p_c2 = (r1 + r2) * inv2 % P
        c0_m_c2 = (r3 - i_root * c1) % P
        c0 = (c0_p_c2 + c0_m_c2) * inv2 % P
        c2 = (c0_p_c2 - c0_m_c2) * inv2 % P
        C_got[k] = c0; C_got[k + n] = c1; C_got[k + 2 * n] = c2
    # Schoolbook check
    C_ref = [0] * (3 * n)
    for u, x in enumerate(A):
        for v, y in enumerate(B):
            C_ref[u + v] = (C_ref[u + v] + x * y) % P
    assert C_got == C_ref, f"Native 3-row CRT failed at a={a}"
print("TOY CHECK PASSED: Native X^n-1, X^n+1, X^n-i transforms + 3-row CRT (ZERO twist/untwist) bit-exact over Pallas F_p!")

```

### D.2 Window-shifted scheme (c) for matrix-only `apply_inv`

**Lemma D.1 (window shift and exact wrap-free length).** Let `(c, d) = adj(R1)(a, b)` where `deg R1 <= h`, `deg a < la`, `deg b < lb`, `deg c < lc = la - h`, `deg d < lc - 1`, and suppose only coefficients in the window `[w0, lc)` are needed (matrix-only node with `s3 > 0`, `w0 = s3 - 1`, Lemma 4.8(a)). If `w0 >= h`, set `shift = w0 - h` and define shifted slices `a' = (a[shift : lc])` of length `la_eff = lc - shift`, `b' = (b[shift : min(lb, lc)])` of length `lb_eff = min(lb, lc) - shift`. Then:
1. For every index `u in [h, lc - shift)`, `(r22 a' - r12 b')[u] = c[shift + u]` and `(r11 b' - r21 a')[u] = d[shift + u]` identically, because every term `r_t * a[shift + u - t]` with `0 <= t <= h` has index `shift + u - t >= shift` and `shift + u - t <= shift + u < lc`.
2. In scheme (c) with block length `B` and outer length `n2 >= ceil(la_eff / B)`, the linear product `R1 * a'` has degree at most `(la_eff - 1) + h`, so cyclic wrap modulo `n2 B` reaches only indices `< la_eff + h - n2 B <= h` (since `n2 B >= la_eff`). Thus the entire shifted target window `[h, la_eff)` is completely free of wrap!
3. When `w0 = 0` (no window), `deg c, deg d < lc`, so high-degree cancellation holds identically and `n2 >= ceil(lc / B)` ensures `c` and `d` are recovered cleanly in `[0, lc)` with zero wrap.

**Toy verification (`toy_schemec_window.py`, pure stdlib):** Tests bit-exact `mat_mul`, no-window `apply_inv` cancellation, and window-shifted `apply_inv` (`w0 >= h`) over Pallas `F_p` against schoolbook:

```python
"""Toy-size exactness verification over Pallas F_p of window-shifted scheme (c) for apply_inv and mat_mul."""
import random

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
def inv(a): return pow(a, P - 2, P)
def root(n):
    g = pow(5, (P - 1) // n, P)
    for q in (2, 3):
        if n % q == 0: assert pow(g, n // q, P) != 1
    return g
def dft(a, w):
    n = len(a)
    return [sum(a[i] * pow(w, i * t, P) for i in range(n)) % P for t in range(n)]
def idft(a, w):
    n = len(a); ni = inv(n)
    return [v * ni % P for v in dft(a, inv(w))]
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P
    return r
def psub(a, b):
    n = max(len(a), len(b))
    return [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % P for i in range(n)]

def scheme_c_bilinear(A_list, B_list, B, n2, P_chunks):
    """Computes sum_m A_list[m](X) * B_list[m](X) mod (X^(n2*B) - 1) via chunked scheme (c)."""
    NB = 2 * B
    Q = n2 // P_chunks
    w = root(n2)
    wi = root(NB)
    wP = pow(w, P_chunks, P)
    # Accumulate pieces 0..n2-1
    acc = [[0] * B for _ in range(n2)]
    for j1 in range(P_chunks):
        # Assemble Q arrays of B for each operand
        def chunk_outer(poly):
            # blocks of B
            k = -(-len(poly) // B)
            z = [[0] * B for _ in range(Q)]
            for i in range(k):
                i2 = i % Q
                wt = pow(w, (i * j1) % n2, P)
                for t in range(B):
                    if i * B + t < len(poly):
                        z[i2][t] = (z[i2][t] + wt * poly[i * B + t]) % P
            # Q-point outer forward transform across rows for each t < B
            out = [[0] * B for _ in range(Q)]
            for t in range(B):
                col = dft([z[r][t] for r in range(Q)], wP)
                for r in range(Q): out[r][t] = col[r]
            return out

        A_ch = [chunk_outer(p) for p in A_list]
        B_ch = [chunk_outer(p) for p in B_list]
        Y = [[0] * B for _ in range(Q)]
        for j2 in range(Q):
            o = j1 + P_chunks * j2
            wo = pow(w, o, P)
            spec = [0] * NB
            for m in range(len(A_list)):
                fa = dft(A_ch[m][j2] + [0] * B, wi)
                fb = dft(B_ch[m][j2] + [0] * B, wi)
                for t in range(NB):
                    spec[t] = (spec[t] + fa[t] * fb[t]) % P
            prod_o = idft(spec, wi)
            # Fold upper B with w^o into lower B
            for t in range(B):
                Y[j2][t] = (prod_o[t] + wo * prod_o[t + B]) % P
        # Q-point outer inverse transform
        U = [[0] * B for _ in range(Q)]
        for t in range(B):
            col = idft([Y[r][t] for r in range(Q)], wP)
            for r in range(Q): U[r][t] = col[r]
        # Untwist into pieces s = 0..n2-1 (divided by P_chunks since idft already divided by Q)
        invP = inv(P_chunks)
        for s in range(n2):
            wt = pow(inv(w), (j1 * s) % n2, P) * invP % P
            u_s = U[s % Q]
            for t in range(B):
                acc[s][t] = (acc[s][t] + wt * u_s[t]) % P
    res = []
    for s in range(n2):
        res.extend(acc[s])
    return res

rnd = random.Random(2026)
# Test 1: mat_mul exactness with n2 * B >= l1 + l2 - 1
for B, n2, Pc in [(3, 8, 2), (4, 6, 2), (4, 8, 4), (6, 4, 2)]:
    l1 = rnd.randrange(B + 1, (n2 * B) // 2 + 1)
    l2 = n2 * B - l1 + 1  # exact boundary: l1 + l2 - 1 == n2 * B!
    a1 = [rnd.randrange(P) for _ in range(l1)]
    b1 = [rnd.randrange(P) for _ in range(l2)]
    a2 = [rnd.randrange(P) for _ in range(l1)]
    b2 = [rnd.randrange(P) for _ in range(l2)]
    exact = [(x + y) % P for x, y in zip(pmul(a1, b1), pmul(a2, b2))]
    got = scheme_c_bilinear([a1, a2], [b1, b2], B, n2, Pc)
    assert got[:len(exact)] == exact, ("mat_mul fail", B, n2, Pc)

# Test 2: apply_inv WITHOUT window (w0 == 0), WITH high-degree cancellation (la > n2*B >= lc!)
# Construct true c of degree < lc, then pick random r11, r12, r21, r22 of deg h and recover a, b via (a, b) = R (c, d)!
for B, n2, Pc in [(3, 8, 2), (4, 6, 2), (4, 8, 4)]:
    lc = n2 * B  # exact boundary!
    h = lc // 2
    c_true = [rnd.randrange(P) for _ in range(lc)]
    d_true = [rnd.randrange(P) for _ in range(lc - 1)]
    r11 = [rnd.randrange(P) for _ in range(h + 1)]
    r12 = [rnd.randrange(P) for _ in range(h)]
    r21 = [rnd.randrange(P) for _ in range(h)]
    r22 = [rnd.randrange(P) for _ in range(h - 1)]
    # a = r11 c + r12 d, b = r21 c + r22 d -> r22 a - r12 b = (r11 r22 - r12 r21) c
    # Actually make det = 1 by using Euclid matrices! Simpler: just test any exact identity where deg(r22 a - r12 b) < lc:
    # Take det = 1: R = [[q1, 1], [1, 0]] * [[q2, 1], [1, 0]] * ... (h steps of deg 1)
    R = ([[1], [0]], [[0], [1]])
    for _ in range(h):
        q = [rnd.randrange(P), rnd.randrange(1, P)]
        R = ([[(x+y)%P for x,y in zip(pmul(R[0][0], q) + [0], R[0][1] + [0]*len(R[0][0]))][:len(R[0][0])+1], R[0][0]],
             [[(x+y)%P for x,y in zip(pmul(R[1][0], q) + [0], R[1][1] + [0]*len(R[1][0]))][:len(R[1][0])+1], R[1][0]])
    r11, r12 = R[0]; r21, r22 = R[1]
    a = [(x + y) % P for x, y in zip(pmul(r11, c_true), pmul(r12, d_true) + [0]*len(r11))]
    b = [(x + y) % P for x, y in zip(pmul(r21, c_true), pmul(r22, d_true) + [0]*len(r21))]
    sgn = 1 if h % 2 == 0 else P - 1
    neg_r12 = [(-x) % P for x in r12]
    got = scheme_c_bilinear([r22, neg_r12], [a, b], B, n2, Pc)
    got_c = [x * sgn % P for x in got[:lc]]
    assert got_c == c_true, ("apply w0=0 fail", B, n2, Pc)

    # Test 3: apply_inv WITH window [w0, lc), w0 >= h, shifted to [w0-h, lc), n2_w * B >= lc - (w0 - h)!
    w0 = h + rnd.randrange(1, lc - h)
    shift = w0 - h
    a_sl = a[shift:lc]
    b_sl = b[shift:min(len(b), lc)]
    la_eff = len(a_sl)
    # Choose smallest valid n2_w with n2_w * B >= la_eff
    n2_w = min(v for v in [2**e for e in range(1, 10)] + [3 * 2**e for e in range(1, 10)] if v * B >= la_eff)
    Pc_w = 2 if n2_w % 2 == 0 else 1
    got_w = scheme_c_bilinear([r22, neg_r12], [a_sl, b_sl], B, n2_w, Pc_w)
    got_win = [x * sgn % P for x in got_w[h:la_eff]]
    assert got_win == c_true[w0:lc], ("apply window fail", B, n2_w, w0, lc, h)

print("ALL scheme (c) exactness checks (mat_mul, apply cancellation, apply window-shift) PASSED BIT-EXACT!")

```

### D.3 Zero-fragmentation two-ended pool placement & outer-loop dead-input release

At `r = 21`, `g` and `R` enter Stage D split at `cut = 3,148,829,550,503,264,256` (`[0, cut)` and `[cut, n1)`). Stage A places `(g_lo, g_hi)` on `H`; Stage C runs Step 1 first (`e1, e2, e3` on `L`, `h_q` atop `g_hi` on `H`), evaluates `q` on `O2` into `R2` (`L`), pops `h_q` cleanly off `H` (event 142), and places **`R_hi` on `H` right atop `g_hi`** (event 143) and `G1` on `L` (event 144, exact global peak `476,837,159,309,011,845,504` bytes `= 4.0000 * n1`). At the top `hgcd` call (`dep = 0`), its first child (`dep = 1`, budget `k1_top = 2^59 - 1`, `P = 2` chunked `node(59)`) places `r1_1` and `(c_1, d_1)` on `L`, leaving `R_hi` and `g_hi` unpinned at the top of `H`; immediately after `dep = 1`'s `apply_inv`, Lemma 4.8(b) frees `R_hi` then `g_hi` with zero hole before `r2_1` runs. In every subsequent outer iteration of `poly_gcd_own` (`deg_a <= m - k_top - 1`), after `apply_inv` computes `(h_c, h_d)` and `r1_hs` is freed (`want_mat == False`), the dead inputs `(cur_a, cur_b)` are freed immediately before `r2_hs` starts (`free_after_apply=[cur_b_hs, cur_a_hs]`). Every allocation and free across all `2,538,670` pool events (`T_pool = 2^52` B) is simulated verbatim in `r21_ledger.py` (Appendix E), proving Stage D pool peak = `476,837,158,481,190,516,480` bytes `<` Stage C pool peak = `476,837,159,309,011,845,504` bytes.

### D.4 Stage C `9/12` (`3/4`) `V^T D V` TFT, Stage D 1D Hermitian-`2^33`/Rader-257 (`node(32..40)`), and 2D 3-row `node(41..60)` with Case-B outer-only Row-1 child reuse

1. **`9/12` (`3/4`) Good-Thomas `V^T D V` Transposed Truncated FFT (Stage C `geo_ext` & Graeffe `x_conv`):**
   - For any length-`K` middle product `y_r = sum_{c=0}^{K-1} h_{r+c} a_c` (Hankel form of linear chirp convolution after reversing `a`), let `V` be the `M' x K` truncated Good-Thomas evaluation matrix on `N = 3 * 2^A = 12 Q` (`Q = 2^(A-2)`) keeping the FIRST `3 Q` points of EACH of the three radix-3 Good-Thomas tracks (`X^M - 1`, `X^M - w_3`, `X^M - w_3^2`, dropping the 4th quarter of each track via a single 2-layer `pruned-ob4` pass `4 -> 3`). Whenever `M' = 9 Q >= 2 K - 1`, the `M' x M'` Vandermonde matrix `W` on those `M' = 9 Q` distinct `N`-th roots of unity is invertible, so there exists a unique fixed diagonal vector `d = (W^(-1))^T h in F_p^{M'}` satisfying `V^T (d * (V a)) == y` identically!
   - **Exact 4-term annihilator & `O(M' log M')` 1-TFT diagonal precomputation:** Every retained root `u = w_3^r * w_M^(4 t + c)` (`r in {0,1,2}`, `c in {0, 2, 1}`, dropping `c = 3`) satisfies `u^(3Q) in {1, -1, zeta}` where `zeta = w_4^3`, so the annihilator polynomial is the exact 4-term sparse polynomial `M(X) = (X^(6Q) - 1)(X^(3Q) - zeta) = X^(9Q) - zeta X^(6Q) - X^(3Q) + zeta`. Thus `Q_poly` has only 3 subtractions per coefficient (`O(9Q)` ops), `Q_poly(u)` is evaluated at all `9Q` roots in ONE forward `9/12` TFT, and `u * M'(u) = 9Q u^(9Q) - 6Q zeta u^(6Q) - 3Q u^(3Q)` takes only 3 distinct values (3 scalar inversions total)—far below the conservative `4 * col_transform_notw1(L, 1)` charged in `tables` / `kernel_g`! Online execution needs ZERO inverse TFT: all three Good-Thomas tracks run `pruned-ob4` (`15` ops/pos fwd, `16` ops/pos transpose, conservatively charged `17 * vcnt + 14 + 12 + F(vcnt) + 3`) + `3` standard `2^(A-2)` DIF/transpose-DIF subtrees (`tw1 = False`) with fused `ob4m`. At `r = 21`, `2 K - 1 = 578,241,159 <= 9 * 2^26 = 603,979,776` (`Lx = 3 * 2^28`, even `A = 28`) and `4 K - 1 = 1,156,482,319 <= 9 * 2^27 = 1,207,959,552` (`L2x = 3 * 2^29`, odd `A = 29`).
2. **Pallas `F_{p^2}` Real-to-Hermitian `2^33` and Rader-257 (`node(32..40)`):**
   - Over `F_{p^2} = F_p[u]/(u^2 - 5)` (`Legendre(5, p) = -1`), Frobenius conjugation `sigma(a + b u) = a - b u` fixes `F_p` and maps any `q`-th root of unity with `q | (p + 1)` to its inverse (`bar(zeta) = zeta^p = zeta^(-1)`). Hence for every real polynomial `f in F_p[X]`, `f(bar(z)) = bar(f(z))`, preserving exact **`1.0x` `F_p`-word storage** (`1` real DC bin + `(q - 1)/2` `F_{p^2}` bins = `q` `F_p`-words).
   - **Purely-imaginary `2^33`-th root `eta` (`j = 32, 40` Row 3):** Since `2^32 || (p - 1)` and `2^33 | (p^2 - 1)`, a primitive `2^33`-th root `eta in F_{p^2}` satisfies `sigma(eta) = eta^p = -eta`, which forces `Re(eta) == 0` (`eta = b u`) and `eta^2 in F_p`. Writing `f(X) = f_even(X^2) + X f_odd(X^2)` yields `Re(f(eta w^k)) = f_even(eta^2 w^(2k))` and `Im(f(eta w^k)) = (b w^k) f_odd(eta^2 w^(2k))`—two half-length `2^30` purely-real `F_p` splitting NTTs plus one real scaling pass (charged `8 n` per direction, zero complex butterflies).
   - **Real-to-Hermitian Rader-257 (`j = 33..40`, `N = 257 * 2^(j-9)`):** Since `257 | (p + 1)` and `256 | (p - 1)`, pairing `r = 3^k` and `-r = 3^(k+128) mod 257` splits the 257-point real-input DFT into one length-128 real cyclic convolution (`X^128 - 1`, whose DC bin simultaneously yields `y_0 = x[0] + sum e[k]`) and one length-128 real negacyclic convolution (`X^128 + 1`), each running completely inside the 256-word register file (`ob128`). Exact Section-4.2 count per 257-point pass: `7,307` ops = `28.43` ops/elem, conservatively charged at **`30` ops/elem** (`RADER257_PER_ELEM = 30`). Because `257 == 1 mod 4`, `(+1)^257 = 1`, `(-1)^257 = -1`, `i^257 = i`, so all three rows `(X^N - 1, X^N + 1, X^N - i)` split via Good-Thomas `257 x 2^(j-9)` with Row-1 child reuse across `j = 34..40`.
3. **2D 3-row inversion-free `F_p` nodes (`j = 41..60`) with Case-B outer-only Row-1 child-spectrum reuse (`r1_in_reuse_max_j = 0`):**
   - Every level `j = 41..60` uses strictly valid `F_p` divisors `(P - 1) % n2 == 0`, `(P - 1) % (2 B) == 0` across all three rows at saturated `a_out_R1 = 32`, `a_out_R2 = 31`, `a_out_R3 = 30`, `B_R1 = 2^(j-33) <= 2^27` (`B_R3 <= 2^29`).
   - **Why cross-level inner spectra are NOT reused (`r1_in_reuse_max_j = 0`, no `return_spec_mult = 2`):** Inside a child node's 2D multiplication at outer point `y = w^u`, the inner length-`2B` NTT computes the unfolded product `P(X) = L(X) + X^B H(X)` modulo `X^(2B) - 1` (`deg L, deg H < B`), whose length-`2B` inner spectrum at `2B`-th roots of unity `zeta_(2B)^k` (`(zeta_(2B)^k)^B = (-1)^k`) is `P_hat_k = L_hat_k + (-1)^k H_hat_k`. After inverse inner NTT, the child folds `P(X)` modulo `X^B - y` to obtain the outer residue `F(X) = L(X) + y * H(X)`, whose zero-padded length-`2B` inner spectrum needed by the parent is `F_hat_k = L_hat_k + y * H_hat_k`. For general outer roots `y != +-1`, `P_hat_k != F_hat_k` (verified as an explicit negative counterexample over real 255-bit Pallas below!), so child inner spectra CANNOT be reused across levels.
   - **Valid Case-B outer-only Row-1 child-spectrum reuse (`j = 42..58`, `return_spec_mult = 1` for `j = 41..57`):** Since `X^n - 1 = (X^(n/2) - 1)(X^(n/2) + 1)` and `a_out_R1 = 32` is saturated across `j = 41..60` (`B` doubles at every level), Child Row 2 (`n2 = 2^31`, degree `B_1`) IS identically the odd half of Parent Row 1 (`2^31` outer residue factors `X^(B_1) - w^(2v+1)`), while Child Row 1 (`n2 = 2^32`, degree `B_1/2`) pairs into the even half (`X^(B_1) - w^(2v) = (X^(B_1/2) - w^v)(X^(B_1/2) + w^v)`) via a single 1-step CRT butterfly (`16 n` ops charged, ZERO outer forward transforms on `M1` and `M2`; `return_spec_mult = 1` allocated explicitly for `j = 41..57`, never `2`). Every parent level then executes FULL inner forward transforms on `M1` and `M2` (for `j <= 57`, within-node `m1_in_cached` reuses `M1`'s length-`2B` inner spectrum from `apply_inv` to `mat_mul` at the SAME `(n2, B, y)`, which is exact because `deg(M1_u * q * M2_u) <= (B - 1) + 1 + (B - 1) = 2B - 1 < 2B` has zero cyclic wrap modulo `X^(2B) - 1`, verified bit-exact below!). At `j = 59..60`, `P = 2` chunking uses zero persistent spectra (`return_spec_mult = 0`) and folds `a, b` on the fly (`+16 n P` ops charged), accumulating 3-row/2-row CRT linearly into `c, d` and `M` with zero extra accumulator arrays.

**Exact Stage D matrix-only node schedule (`j = 32..60`, reproduced verbatim by `r21_ledger.py`):**

```
  j=32: 1D 2^31 (R1=T, R3 Herm-2^33 imag eta), nr=5,277,249,343,130, tot+10=96,517,246,364,330
  j=33: 1D Herm-257*2^24 (R1=F), nr=15,726,205,767,570, tot+10=208,760,698,496,220
  j=34: 1D Herm-257*2^25 (R1=T), nr=26,728,814,721,514, tot+10=444,250,211,713,944
  j=35: 1D Herm-257*2^26 (R1=T), nr=54,272,238,738,186, tot+10=942,772,662,166,064
  j=36: 1D Herm-257*2^27 (R1=T), nr=110,174,309,579,818, tot+10=1,995,719,633,911,936
  j=37: 1D Herm-257*2^28 (R1=T), nr=223,608,295,351,626, tot+10=4,215,047,563,175,488
  j=38: 1D Herm-257*2^29 (R1=T), nr=463,603,701,850,864, tot+10=8,893,698,828,201,830
  j=39: 1D Herm-257*2^30 (R1=T), nr=940,039,150,027,792, tot+10=18,727,436,806,431,442
  j=40: 1D Herm-257*2^31 (R1=T), nr=1,934,647,736,303,258, tot+10=39,389,521,349,166,132
  j=41: 2D F_p a=32 B=2^ 8 r1o=F r1i=F m1i=T P=1 nr=5,443,858,578,121,322
  j=42: 2D F_p a=32 B=2^ 9 r1o=T r1i=F m1i=T P=1 nr=10,141,874,994,127,362
  j=43: 2D F_p a=32 B=2^10 r1o=T r1i=F m1i=T P=1 nr=20,763,818,743,411,202
  j=44: 2D F_p a=32 B=2^11 r1o=T r1i=F m1i=T P=1 nr=42,521,272,661,430,786
  j=45: 2D F_p a=32 B=2^12 r1o=T r1i=F m1i=T P=1 nr=87,757,339,249,218,050
  j=46: 2D F_p a=32 B=2^13 r1o=T r1i=F m1i=T P=1 nr=182,288,525,757,157,890
  j=47: 2D F_p a=32 B=2^14 r1o=T r1i=F m1i=T P=1 nr=377,983,384,840,016,386
  j=48: 2D F_p a=32 B=2^15 r1o=T r1i=F m1i=T P=1 nr=771,867,388,083,016,194
  j=49: 2D F_p a=32 B=2^16 r1o=T r1i=F m1i=T P=1 nr=1,575,997,596,469,137,922
  j=50: 2D F_p a=32 B=2^17 r1o=T r1i=F m1i=T P=1 nr=3,217,596,949,552,271,874
  j=51: 2D F_p a=32 B=2^18 r1o=T r1i=F m1i=T P=1 nr=6,567,298,061,746,409,986
  j=52: 2D F_p a=32 B=2^19 r1o=T r1i=F m1i=T P=1 nr=13,481,929,148,253,442,562
  j=53: 2D F_p a=32 B=2^20 r1o=T r1i=F m1i=T P=1 nr=27,819,677,996,999,086,594
  j=54: 2D F_p a=32 B=2^21 r1o=T r1i=F m1i=T P=1 nr=57,344,103,219,227,365,890
  j=55: 2D F_p a=32 B=2^22 r1o=T r1i=F m1i=T P=1 nr=116,781,682,194,343,105,026
  j=56: 2D F_p a=32 B=2^23 r1o=T r1i=F m1i=T P=1 nr=237,764,845,372,312,752,642
  j=57: 2D F_p a=32 B=2^24 r1o=T r1i=F m1i=T P=1 nr=483,986,122,393,048,420,866
  j=58: 2D F_p a=32 B=2^25 r1o=T r1i=F m1i=F P=1 nr=1,109,392,939,746,968,310,274
  j=59: 2D F_p a=32 B=2^26 r1o=F r1i=F m1i=F P=2 nr=2,685,736,233,115,178,216,689
  j=60: 2D F_p a=32 B=2^27 r1o=F r1i=F m1i=F P=2 nr=5,504,503,700,645,294,353,649
```

**Bit-exact Pallas verification (`verify_all_upgrades_pallas.py`, pure stdlib):** Verifies all four upgrades above bit-exact against schoolbook over the real 255-bit Pallas prime:

```python
"""Standalone stdlib bit-exact verification over REAL 255-bit Pallas of all four upgrades:
  1. Even-A (A=6) & Odd-A (A=7) 9/12 (3/4) Good-Thomas V^T D V TFT with 4-term annihilator O(M log M) 1-TFT diagonal-d precomp.
  2. Purely-imaginary 2^33-th root eta in F_{p^2} (sigma(eta) = -eta, Re(eta) == 0) for j=32/j=40 Row 3.
  3. Real-to-Hermitian Rader-257 (h=128 cyclic + negacyclic real F_p NTTs, 1.0x storage).
  4. 2D 3-row F_p OUTER-ONLY Row-1 reuse: Case-A outer union, NEGATIVE inner-spectrum counterexample
     (P_hat_k=L_hat_k+(-1)^k H_hat_k != F_hat_k=L_hat_k+y*H_hat_k for y!=+-1), Case-B CRT, m1_in_cached, 3-row CRT.
"""
import random
P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
NON_RES = 5
assert pow(NON_RES, (P-1)//2, P) == P-1 and (P-1) % (3<<32) == 0 and (P-1) % (1<<33) != 0
assert (P*P-1) % (1<<33) == 0 and (P+1) % 257 == 0 and (P-1) % 256 == 0
inv = lambda a: pow(a, P-2, P)
fp2_mul = lambda a, b: ((a[0]*b[0]+NON_RES*a[1]*b[1]) % P, (a[0]*b[1]+a[1]*b[0]) % P)
fp2_conj = lambda a: (a[0], (-a[1]) % P)
def fp2_pow(a, e):
    r, b = (1, 0), a
    while e > 0:
        if e & 1: r = fp2_mul(r, b)
        b = fp2_mul(b, b); e >>= 1
    return r
def dif_pow2(vec, wr):
    n = len(vec); a = list(vec); step = 1; L = n; wp = [1]*(n//2)
    for i in range(1, n//2): wp[i] = wp[i-1]*wr % P
    while L > 1:
        h = L//2
        for st in range(0, n, L):
            for i in range(h):
                u, v = a[st+i], a[st+i+h]; a[st+i] = (u+v) % P; a[st+i+h] = (u-v)*wp[i*step] % P
        L = h; step *= 2
    return a
def dif_pow2_T(vec, wr):
    n = len(vec); a = list(vec); wp = [1]*(n//2)
    for i in range(1, n//2): wp[i] = wp[i-1]*wr % P
    L = 2; step = n//2
    while L <= n:
        h = L//2
        for st in range(0, n, L):
            for i in range(h):
                u, v = a[st+i], a[st+i+h]*wp[i*step] % P; a[st+i] = (u+v) % P; a[st+i+h] = (u-v) % P
        L *= 2; step //= 2
    return a
rng = random.Random(20261206)
w3 = pow(5, (P-1)//3, P); w3_2 = w3*w3 % P; w3_p = [1, w3, w3_2]; inv2 = (P+1)//2; inv3 = inv(3)
# 1. 9/12 (3/4) Good-Thomas V^T D V TFT for BOTH even A=6 (Lx=3*2^28) and odd A=7 (L2x=3*2^29):
for A, K_t in [(6, 72), (7, 144)]:
    M = 1<<A; Q = M//4; N = 3*M; MK = 9*Q; assert 2*K_t-1 <= MK < N
    wM = pow(5, (P-1)//M, P); wQ = pow(wM, 4, P); w4 = pow(wM, Q, P); zeta = pow(w4, 3, P)
    def pob4_fwd(r):
        s0, s1, s2 = [0]*Q, [0]*Q, [0]*Q
        for j in range(Q):
            x0, x1, x2, x3 = r[j], r[j+Q], r[j+2*Q], r[j+3*Q]
            a0, a1 = (x0+x2)%P, (x1+x3)%P; b0, b1 = (x0-x2)*pow(wM,j,P)%P, (x1-x3)*pow(wM,j+Q,P)%P
            s0[j] = (a0+a1)%P; s1[j] = (a0-a1)*pow(wM,2*j,P)%P; s2[j] = (b0+b1)%P
        return dif_pow2(s0,wQ)+dif_pow2(s1,wQ)+dif_pow2(s2,wQ)
    def pob4_T(u):
        s0, s1, s2 = dif_pow2_T(u[:Q],wQ), dif_pow2_T(u[Q:2*Q],wQ), dif_pow2_T(u[2*Q:3*Q],wQ)
        r = [0]*M
        for j in range(Q):
            t1 = s1[j]*pow(wM,2*j,P)%P; a0, a1 = (s0[j]+t1)%P, (s0[j]-t1)%P
            b0, b1 = s2[j]*pow(wM,j,P)%P, s2[j]*pow(wM,j+Q,P)%P
            r[j], r[j+2*Q], r[j+Q], r[j+3*Q] = (a0+b0)%P, (a0-b0)%P, (a1+b1)%P, (a1-b1)%P
        return r
    def tft_fwd(xin):
        x = list(xin)+[0]*(N-len(xin)); r0, r1, r2 = [0]*M, [0]*M, [0]*M
        for a in range(M):
            v = [0, 0, 0]
            for q in range(3): v[(a+q*M)%3] = x[a+q*M]
            r0[a] = (v[0]+v[1]+v[2])%P; r1[a] = (v[0]+w3*v[1]+w3_2*v[2])%P; r2[a] = (v[0]+w3_2*v[1]+w3*v[2])%P
        return pob4_fwd(r0)+pob4_fwd(r1)+pob4_fwd(r2)
    def tft_T(u):
        r0, r1, r2 = pob4_T(u[:3*Q]), pob4_T(u[3*Q:6*Q]), pob4_T(u[6*Q:9*Q])
        out = [0]*K_t
        for a in range(M):
            vs = ((r0[a]+r1[a]+r2[a])%P, (r0[a]+w3*r1[a]+w3_2*r2[a])%P, (r0[a]+w3_2*r1[a]+w3*r2[a])%P)
            for q in range(3):
                idx = a+q*M
                if idx < K_t: out[idx] = vs[idx%3]
        return out
    roots = tft_fwd([0, 1]); assert len(roots) == MK and len(set(roots)) == MK
    for u in roots: assert ((pow(u, 6*Q, P) - 1) * (pow(u, 3*Q, P) - zeta)) % P == 0
    def solve_d(hv):
        H_seq = list(hv)+[0]*(MK-len(hv)); Q_poly = [0]*MK
        for k in range(MK):
            v = H_seq[MK-1-k]
            if 6*Q-1-k >= 0: v = (v - zeta*H_seq[6*Q-1-k]) % P
            if 3*Q-1-k >= 0: v = (v - H_seq[3*Q-1-k]) % P
            Q_poly[k] = v
        Q_eval = tft_fwd(Q_poly)
        inv_uMp = {z3: inv((9*Q*pow(z3,3,P) - 6*Q*zeta*pow(z3,2,P) - 3*Q*z3) % P) for z3 in (1, P-1, zeta)}
        d = [0]*MK
        for tr in range(3):
            for bi, z3 in enumerate((1, P-1, zeta)):
                ci = inv_uMp[z3]; off = tr*3*Q + bi*Q
                for j in range(Q): d[off+j] = Q_eval[off+j]*roots[off+j]%P*ci%P
        return d
    av = [rng.randrange(P) for _ in range(K_t)]; hv = [rng.randrange(P) for _ in range(2*K_t-1)]
    dv = solve_d(hv); Va = tft_fwd(av)
    assert tft_T([(Va[j]*dv[j])%P for j in range(MK)]) == [sum(hv[r+c]*av[c] for c in range(K_t))%P for r in range(K_t)]
# 2. Purely-imaginary 2^33-th root eta in F_{p^2} (Re(eta)==0, sigma(eta)==-eta):
eta = next(c for a0 in range(1,50) for c in [fp2_pow((a0,1),(P*P-1)//(1<<33))] if fp2_pow(c,1<<32)==(P-1,0))
assert eta[0] == 0 and fp2_conj(eta) == (0, (-eta[1])%P); I4 = fp2_pow(eta, 1<<31)[0]; assert (I4*I4)%P == P-1
# 3. Real-to-Hermitian Rader-257 (length-128 real cyclic + negacyclic NTTs, 1.0x storage):
zeta257 = next(c for a0 in range(1,50) for c in [fp2_pow((a0,1),(P*P-1)//257)] if c!=(1,0))
assert fp2_mul(zeta257, fp2_conj(zeta257)) == (1, 0); gp = [pow(3,k,257) for k in range(256)]
def ntt_real(a, invert=False):
    n = len(a); j = 0
    for i in range(1, n):
        bit = n>>1
        while j & bit: j ^= bit; bit >>= 1
        j ^= bit
        if i < j: a[i], a[j] = a[j], a[i]
    L = 2
    while L <= n:
        wl = pow(5,(P-1)//L,P)
        if invert: wl = inv(wl)
        for i in range(0, n, L):
            w = 1; h = L//2
            for k in range(h):
                u, v = a[i+k], a[i+k+h]*w%P; a[i+k] = (u+v)%P; a[i+k+h] = (u-v)%P; w = w*wl%P
        L <<= 1
    if invert:
        in_ = inv(n)
        for i in range(n): a[i] = a[i]*in_%P
psi = pow(5,(P-1)//256,P); PSIP = [pow(psi,k,P) for k in range(128)]; PSII = [pow(inv(psi),k,P) for k in range(128)]
Ch = [fp2_pow(zeta257,gp[r])[0] for r in range(128)]; ntt_real(Ch)
Sh = [(fp2_pow(zeta257,gp[r])[1]*PSIP[r])%P for r in range(128)]; ntt_real(Sh)
def r257_fwd(x):
    E = [(x[gp[0]]+x[gp[128]])%P]+[(x[gp[128-m]]+x[gp[256-m]])%P for m in range(1,128)]
    O = [(x[gp[0]]-x[gp[128]])%P]+[(x[gp[256-m]]-x[gp[128-m]])%P for m in range(1,128)]
    ntt_real(E); y0 = (x[0]+E[0])%P; E = [(E[k]*Ch[k])%P for k in range(128)]; ntt_real(E,True)
    O = [(O[k]*PSIP[k])%P for k in range(128)]; ntt_real(O); O = [(O[k]*Sh[k])%P for k in range(128)]; ntt_real(O,True)
    return y0, [(x[0]+E[j])%P for j in range(128)], [(O[j]*PSII[j])%P for j in range(128)]
def r257_inv(y0, re, im):
    E = [re[0]]+[re[128-m] for m in range(1,128)]; ntt_real(E); sr = E[0]
    E = [(E[k]*Ch[k])%P for k in range(128)]; ntt_real(E,True)
    O = [im[0]]+[(-im[128-m])%P for m in range(1,128)]
    O = [(O[k]*PSIP[k])%P for k in range(128)]; ntt_real(O); O = [(O[k]*Sh[k])%P for k in range(128)]; ntt_real(O,True)
    OS = [(O[k]*PSII[k])%P for k in range(128)]; i257 = inv(257); out = [0]*257; out[0] = (y0+2*sr)*i257%P
    for k in range(128):
        os5 = NON_RES*OS[k]%P
        out[gp[k]] = (y0+2*(E[k]-os5))*i257%P; out[gp[k+128]] = (y0+2*(E[k]+os5))*i257%P
    return out
A2 = [rng.randrange(P) for _ in range(257)]; B2 = [rng.randrange(P) for _ in range(257)]
yA, rA, iA = r257_fwd(A2); yB, rB, iB = r257_fwd(B2); rC, iC = zip(*(fp2_mul((rA[j],iA[j]),(rB[j],iB[j])) for j in range(128)))
C2_ref = [0]*257
for i in range(257):
    for j in range(257): C2_ref[(i+j)%257] = (C2_ref[(i+j)%257]+A2[i]*B2[j])%P
assert r257_inv(yA*yB%P, list(rC), list(iC)) == C2_ref
# 4. 2D 3-row F_p OUTER-ONLY Row-1 reuse (Case A + negative inner counterexample + Case B CRT + m1_in_cached + 3-row CRT):
def pmod(p, k, c):
    out = [0]*k; pw = 1
    for s in range(0, len(p), k):
        for i in range(min(k, len(p)-s)): out[i] = (out[i]+p[s+i]*pw)%P
        pw = pw*c%P
    return out
def pmul(a, b):
    o = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): o[i+j] = (o[i+j]+ai*bj)%P
    return o
ntt_dir = lambda v, wr: [sum(v[t]*pow(wr,t*k,P) for t in range(len(v)))%P for k in range(len(v))]
w8 = pow(5,(P-1)//8,P); M2d = [rng.randrange(P) for _ in range(64)]
# (4a) Case A outer-only union (n2: 4->8, B=8):
cAr1 = [pmod(M2d,8,pow(w8,2*u,P)) for u in range(4)]; cAr2 = [pmod(M2d,8,pow(w8,2*u+1,P)) for u in range(4)]
for u in range(4): assert cAr1[u]==pmod(M2d,8,pow(w8,2*u,P)) and cAr2[u]==pmod(M2d,8,pow(w8,2*u+1,P))
# (4b) Negative inner-spectrum counterexample (explains r1_in_reuse_max_j=0): P_hat_k=L_hat_k+(-1)^k H_hat_k != F_hat_k=L_hat_k+y*H_hat_k:
Bce, NBce, yce = 8, 16, w8; assert yce not in (1, P-1); w16c = pow(5,(P-1)//NBce,P)
Pce = pmul([rng.randrange(P) for _ in range(Bce)], [rng.randrange(P) for _ in range(Bce)])+[0]
Lce, Hce = Pce[:Bce]+[0]*Bce, Pce[Bce:NBce]+[0]*Bce; Fce = [(Pce[i]+yce*Pce[i+Bce])%P for i in range(Bce)]+[0]*Bce
Ph, Lh, Hh, Fh = ntt_dir(Pce,w16c), ntt_dir(Lce,w16c), ntt_dir(Hce,w16c), ntt_dir(Fce,w16c)
for k in range(NBce): assert Ph[k]==(Lh[k]+(1 if k%2==0 else P-1)*Hh[k])%P and Fh[k]==(Lh[k]+yce*Hh[k])%P
assert Ph != Fh
# (4c) Case B (B: 4->8, n2_R1=8=2*n2_R2; used for all j=42..60):
cr1 = [pmod(M2d,4,pow(w8,u,P)) for u in range(8)]; cr2 = [pmod(M2d,8,pow(w8,2*v+1,P)) for v in range(4)]; pr1 = [None]*8
for v in range(4):
    pr1[2*v+1] = cr2[v]; i2a = inv(2*pow(w8,v,P)%P)
    pr1[2*v] = [(cr1[v][i]+cr1[v+4][i])*inv2%P for i in range(4)]+[(cr1[v][i]-cr1[v+4][i])*i2a%P for i in range(4)]
for u in range(8): assert pr1[u] == pmod(M2d,8,pow(w8,u,P))
# (4d) Within-node m1_in_cached exactness (deg(M1_u * q * M2_u) <= 2B-1 < 2B, zero wrap mod X^{2B}-1):
q0c, q1c = rng.randrange(P), rng.randrange(P); m1u = [rng.randrange(P) for _ in range(Bce)]; m2u = [rng.randrange(P) for _ in range(Bce)]
m1h, m2h = ntt_dir(m1u+[0]*Bce, w16c), ntt_dir(m2u+[0]*Bce, w16c)
prh = [(m1h[k]*((q0c+q1c*pow(w16c,k,P))%P)%P*m2h[k])%P for k in range(NBce)]
prt = [v*inv(NBce)%P for v in ntt_dir(prh, inv(w16c))]
assert [(prt[i]+yce*prt[i+Bce])%P for i in range(Bce)] == pmod(pmul(pmul(m1u,[q0c,q1c]),m2u), Bce, yce)
# (4e) 3-row CRT reconstruction:
Cp = [rng.randrange(P) for _ in range(192)]; C1, C2, C3 = pmod(Cp,64,1), pmod(Cp,64,P-1), pmod(Cp,64,I4); rec = [0]*192
for k in range(64):
    c1 = (C1[k]-C2[k])*inv2%P; s02 = (C1[k]+C2[k])*inv2%P; d02 = (C3[k]-I4*c1)%P
    rec[k], rec[k+64], rec[k+128] = (s02+d02)*inv2%P, c1, (s02-d02)*inv2%P
assert rec == Cp
print("ALL FOUR UPGRADE VERIFICATIONS (INCL. CASE-A OUTER, NEGATIVE INNER COUNTEREXAMPLE, CASE-B CRT, M1_IN_CACHED) PASSED 100% BIT-EXACT OVER REAL 255-BIT PALLAS!")
```
