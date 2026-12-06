# Orchard Poseidon, r = 3: algebraic collision algorithm (424fd2e1 with a 3-pass 7 | [7] | 6 truncated transform, native negacyclic O2, strictly in-place closed-form van der Hoeven ITFT/FTFT, and Stage-B folded monic scaling). Two free rounds on a line, odd part about a random centre, a Graeffe prefix, value-domain powering on truncated point sets, inversion-free half-gcd on three rows, running twiddle factors, one centre

## 1. Claim

Target: `poseidon-orchard-r3-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, three partial rounds 4, 5 and 6, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

Authorship. This package builds directly in place on the accepted `r = 3` entry `424fd2e1` (LucidSamuel, normalized cost `34.34453`, which stacked the truncated stage B of `3c3fc3b1` and the `Z = 16` isolation cap of 5kyguy's `841f1d07` onto mpjunior92's `1ac48175` and Jbenisek's `c6e5d126`) and keeps its exact 391-word register file (`256` field registers and `135` integer address registers), its exact `171`-operation line program `L` (Appendix L.5-L.6), its exact stage D (`10,416,313,186`, section 4.4 and Appendix E.2-E.3), its exact stage E (`Z = 16`, `3,151,840`, Appendix S), its exact stage F (`47,423,790`), its exact stage-C/D arena (`125,386,496` bytes), its exact premises `H-ONE` (`q = 0.3931`) and `H-NORMAL` (`delta = 0.001`), its exact success bound `0.39026`, its empty certificate manifest and its exact organizer-run experiments unchanged. Two concrete, closed-form changes are made in stages B and C: (a) **3-pass `7 | [7] | 6` truncated transform with native negacyclic `O2` and strictly in-place closed-form van der Hoeven ITFT/FTFT (4.3T, 4.3G, Appendix E.1):** replacing the 4-pass `4 | 5, 6 | 5` split (`30,528` radix-32 bottom blocks, two middle passes of radix 32 and 64, a depth-4 top pass with `30` ops/offset coset twist, a row-14 tail-solve pass and 5-layer subtree recovery) with a 3-pass `top 7 | mid 7 | bot 6` split (`15,264` radix-64 bottom blocks in `954` aligned 16-block groups, one single radix-128 middle pass on rows `0..118` plus radix-32 on node `476`, and a depth-7 quartet top pass processing offsets `(t + 6144, t + 4096, t + 2048, t)` with strictly in-place closed-form `ITFT`/`FTFT` and an in-register 3-step Horner fold for node `476`) eliminates one full `n'`-word middle pass from every forward and inverse transform of stages B and C (four sweeps per squaring step, three per Graeffe step), eliminates the coset twist by running `O2` natively on `X^N + 1 = 0`, and eliminates the row-14 tail solve and subtree recovery. Every butterfly is charged at its full 3 primitive operations and every register copy at 1 operation, with complete hand-verifiable closed-form counts in section 4.3T and Appendix E.1. Row C drops from `39,693,958,128` to **`35,750,228,858`** (`-3,943,729,270` ops). (b) **Stage B folded monic scaling with the `7 | [7] | 6` truncated inverse (section 3, 6, Appendix L.3):** because `OUTSCALE`, `f_D(0)` (section 2.3) and `N = 2^20` are fixed nonzero compile-time constants independent of `c`, folding `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N)` into the outermost inverse root table `A4'` (in place of `1/2`, zero extra loop operations) causes the `7 | [7] | 6` truncated inverse on `O1` to output `g_c / f_D(0)` directly in monic form (`g[m] = 1`), eliminating the `7,813,850`-operation normalization pass while leaving the `171`-operation program `L` unchanged. Row B drops from `402,246,473` to **`390,758,255`** (`-11,488,218` ops). All new straight-line code bodies (`TOP7`, `MID7`/`MID5`, `BOT6`) and the `258` new compile-time constants (`553,340` exact bytes, conservatively charged as `557,056` bytes = `544 KiB`) are added on top of `424fd2e1`'s `735,452` bytes of code and static data without subtracting any base code (section 7). Text outside the modified parts of stages B, C, 6, 7 and L.3 that says "our" entry or "we" refers to the authors of `424fd2e1`, `1ac48175` or `c6e5d126` as the context states.

* The algorithm: draw a centre `c` from two fresh random words, `c = (w1 2^256 + w2) mod p` (within statistical distance `p/2^512` of uniform on `F_p`, 4.1.1), build the monic odd part `g_c` of the line polynomial by evaluation of `L` on the `n' = 976,896` points of `O1` with `STAGE_B_SCALE` folded into `A4'` and one `7 | [7] | 6` truncated inverse (section 3), replace `g_c` by its 17-fold Graeffe transform `g = g_c^(17)` (monic, degree `m`, its roots the `2^17`-th powers of those of `g_c`; section 4.3G), compute `R = S^((p-1)/2^18) mod g` in the value domain by Montgomery powering on `O1` and native-negacyclic `O2` (`n' = 477 * 2^11 = 976,896` points, 3-pass `7 | [7] | 6` transforms under the declared 256 field + 135 integer register file, section 4.3T; product transforms of stages C and D in the block form of 4.2 with running twiddle factors), take `G = gcd(g, R - 1)` by the inversion-free half-gcd on three rows of `424fd2e1` (section 4.4, unchanged), charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case, and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 16` rounds (the trial ends without output if none is isolated within them), find `s` with `s^(2^18) = y` and `F(c + s) = F(c - s)` among at most `2^17` candidates (4.1.3), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39026`: unchanged from accepted `424fd2e1`: a lower bound for the probability, over the algorithm's fresh random words, that the centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1), `delta = 0.001` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688` (the 16-round cap, 9.4), `eps_coin <= 17 p / 2^512 < 3.671e-77` (at most `1 + Z = 17` draws), `eps_g <= 2^17 n' (D - 1) / p < 2^-196` (the centre makes `g` vanish at a point of `O1`, 4.3G) (sections 4.1.1, 4.3T, 9.2). The formula gives `0.3921 - 0.001831054688 - eps_coin - eps_g > 0.390268945311999 >= 0.39`, claimed floored at five decimals as `0.39026`.
* `time_log2 = 27.31588` in target-compression units (`C(3) = 279` primitive operations per unit): the operation count that bounds every run, derived in section 6 as `T_fixed + K * T_trial + T_off` with `K = 1`: `T_fixed = 3,490,202`, `T_trial = 46,607,884,781`, `T_off = 1,000,000` (cap over `<= 425,185` offline ops, 6.2, `preprocessing_log2 = 20`), `N_max = 46,612,374,983` operations (`424fd2e1`: `50,567,592,471`, reduction `-3,955,217,488` ops), `log2(N_max / 279) = 27.3158726597...`, rounded up at five decimals to `27.31588`.
* `memory_log2_bytes = 26.91750` (`126,757,628` bytes, section 7, raw `log2 = 26.9174973272...`, rounded up at five decimals: `424fd2e1`'s unchanged `125,386,496`-byte arena, `735,452 + 557,056 = 1,292,508` bytes of code and static data, `12,512`-byte register file, `576`-byte offline working set and `65,536`-byte stack). The normalized cost is `27.31588 + max(0, 26.91750 - 20) = 27.31588 + 6.91750 = 34.23338` (accepted `424fd2e1`: `34.34453`, improvement `-0.11115` bits; prior `7df03b8c`: `34.40934`, improvement `-0.17596` bits).
* Coins: unchanged from `424fd2e1`: at most `17` field elements (`34` fresh independent 256-bit words) per run (section 4.1.1), 63 operations per draw. No other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* Prior lineage (verbatim summary from accepted `424fd2e1`): the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus root search; the Graeffe prefix (`6c151a2e`), value-domain truncated powering (`b30de9bf`, `a41aecdd`, `bcf8e01c`, `0c925670`), running-twiddle block-form products (`56272e37`, `27fbfbe7`, `166e035c`), 391-word register file with 7-layer passes (`c7ef0551`, `7df03b8c`, `c6e5d126`), inversion-free half-gcd on three rows (`4bcabff8`, `e6dcb600`, `ff21bd28`, `e4867cde`, `c6e5d126`), `171`-op line program and register-resident stage E (`1ac48175`), truncated stage B (`3c3fc3b1`), and `Z = 16` isolation cap (`841f1d07`, stacked in `424fd2e1`).
* Declared heuristics (`claim.json`): `H-ONE` (score-critical, section 9.1) and `H-NORMAL` (score-critical for the success probability only, section 9.5), unchanged verbatim from accepted `424fd2e1`. The machine (391 registers: 256 field registers of 256 bits plus 135 integer address registers, counted in the memory; constants as immediates; 4-byte instructions; every load, store and spill counted) is stated as a restriction in `claim.json`, unchanged from accepted `424fd2e1`. Everything else is proved or counted by closed-form arithmetic here.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6 (partial), 60, 61, 62, 63 (full) put nine S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^9 = D = 1,953,125`. The leading coefficient is obtained by propagating leading coefficients through the nine layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x11f9cfdeecb8c5965318cbdc58480d2e6db510f12862658af639ce81578c3e23` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 976,562`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). This gcd divides the squarefree `S^((p-1)/2) - 1`, so it is a product of `k(c)` distinct linear factors over `F_p` (9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^17`-th powers.

Construction of monic `g_c` by evaluation on the truncated set `O1` with folded monic scaling (this entry). Let `N = 2^20` (`N` divides `p - 1 = 2^32 * 3 * q`), `omega` a primitive `N`-th root of unity and `zeta` with `zeta^2 = omega` (`zeta` of order `2^21`, the `psi` of 4.3T). `O1` is the union of the first 477 of the 512 depth-9 nodes of the subgroup `H_N = <omega>` (4.3T), `n' = 477 * 2^11 = 976,896 >= m + 1 = 976,563` points, so a polynomial of degree `< n'` is uniquely determined by its values on `O1`. The `2 n' = 1,953,792` evaluations of `F` are each one execution of the unchanged `171`-operation straight-line program `L` of Appendix L: `L(x) = F(x - E0_0) / OUTSCALE` (`107` multiplications, `64` additions; `64` constants as immediates; `18` working field registers, Appendix L.1-L.6). Because `OUTSCALE`, `f_D(0)` (section 2.3), and `N = 2^20` are fixed nonzero compile-time constants independent of `c`, define the single compile-time scalar `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x0cdff49fe8c46249f285b92c7744343f5e3614f9549a63fbce794ef190a12a85` (`STAGE_B_SCALE * 2 f_D(0) N = OUTSCALE mod p`, computed once offline in 6.2) and fold `STAGE_B_SCALE` into the outermost inverse root table `A4'` in place of `1/2` (Appendix L.3, adding zero operations to the table build or loop). With `c' = c + E0_0` (one addition per trial), at each point `s = zeta^(rev20(k))` (`y = s^2 = omega^(rev20(k))`, `k = 0 .. n' - 1`, stored consecutively across the 477 nodes of `O1` in transform order exactly as in `424fd2e1`), the loop forms `t = STAGE_B_SCALE / s` and stores `v = (L(c' + s) - L(c' - s)) * t = (F(c + s) - F(c - s)) / (2 s f_D(0) N) = g_c(y) / (f_D(0) N)`. Applying one out-of-place `7 | [7] | 6` truncated inverse on `O1` (section 4.3T: `BOT6` scale `64`, `MID7` scale `128` matching `4 * MID5`, `TOP7` scale `128`, total scale `64 * 128 * 128 = 2^20 = N`, storing the output into `g`) multiplies the interpolated polynomial by `N` and therefore writes `g_c / f_D(0)` directly into `g` — already monic (`g[m] = 1`, and the `n' - m - 1 = 333` coefficients above `m` come out zero because `deg g_c = m < n'`). A `4`-operation check verifies `g[m] == 1`; the `7,813,850`-operation normalization pass of `424fd2e1` is eliminated completely. Loop work per point (Appendix L.3): `360` operations (`351,903,096` total); stage B builds the `3,072`-word two-level root table (`19,000` ops) and frees it together with the evaluation array (`n'` words) before stage C (no `6,144`-word scratch buffer is needed in stage B; section 7).

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the two-level root table of the 4.3T passes for its truncated inverse and frees it; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (1,953,792 evaluations of the program L of Appendix L on the n' = 976,896 points of O1 with STAGE_B_SCALE folded into A4' + one 7 | [7] | 6 truncated inverse of 4.3T + the g[m] == 1 check)
  C  g := g^(17): 17 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^18) mod g, in the value domain on O1 and native-negacyclic O2 of n' = 976,896 points by 3-pass 7 | [7] | 6 truncated transforms (section 4.3T): 219 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd on three rows (section 4.4, unchanged from 424fd2e1), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2, register-resident, Appendix S); if none within Z = 16 rounds: trial ends.
  F  u := a 2^18-th root of y (18 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^17 - 1: s := u mu^j, W1 = c + s, W2 = c - s, until F(W1) = F(W2), each side by the program L (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (279 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 17` draws (`34` words) per run (`Z = 16`, 4.1.2). With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 17 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 17 p / 2^512 < 3.671e-77` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 16` rounds at degree `<= 16` (the cap of `841f1d0`, in place of the `64` of `1ac48175`; if no root is isolated within 16 rounds the trial ends without output); `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688` bounds the probability that 16 rounds fail to isolate a root when `deg G >= 1` (section 9.4). This entry runs the rounds register-resident (Appendix S): a round draws `a`, computes `B = (X + a)^((p-1)/2) mod H` by left-to-right square-and-multiply on the 253 bits below the top bit of `(p-1)/2` (253 squarings, 45 multiplications by `X + a`), forms `T = gcd(H, B - 1)` by inversion-free elimination with one inversion at the end, and keeps `T` when `1 <= deg T < deg H`, else keeps `H`; the current factor `H`, `B`, the square and the gcd rows (at most 100 field registers of the 256) never leave the register file, so every field operation is charged once and no load or store is charged inside a round beyond the draw's own (inside its 63). Charge of a round at degree `d <= 16`: at most `R(16) = 196,915` (Appendix S), against `2,595,011` in `c6e5d126`, whose stage E charged every field operation 10 (a memory-access convention) and ran a Taylor shift and two classical gcds per round.

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^17)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^17) = y` are `u^2 mu^(2j)`, `j < 2^17`, where `u^(2^18) = y` and `mu` is a fixed primitive `2^18`-th root of unity (`2^18 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 18 successive Tonelli-Shanks square roots: `y` is a `2^18`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 18`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^17 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two executions of the program `L` of Appendix L at `c' + s` and `c' - s`, `c' = c + E0_0`, compared: `L` is `F` up to the fixed nonzero factor `1/OUTSCALE`, so equality is the same test). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` (into the input register of `L`) 2, two executions of `L` `2 * 171`, their calls 4, the move of the first result out of the register `x` 1, the comparison and branch 2, the loop control 3: `355` (`c6e5d126`: `448` with the dense evaluation of 218); at most `2^17` candidates, `46,530,560`, and the loop exit 2. The 18 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `846,216`, and the back-map `47,012`: row F = `47,423,790`.

### 4.2 Machine model and charging rules (summary; `C(3) = 279`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 279` primitive operations is one target-compression unit. The register file is the exact machine restriction of accepted `424fd2e1` (declared in `claim.json`): one file of 391 words, `256` field registers of 256 bits plus `135` integer (address) registers, counted in the memory (`12,512` bytes, section 7), with compile-time constants as immediates and 4-byte fixed-width instructions (cryptogakusei `1533f8f0`). Peak register usage of every kernel fits strictly within `256` field and `135` integer registers: (i) a Stage-D 7-layer block-form product pass (below) and the Stage-C `MID7` radix-128 middle pass (4.3T) each hold `128` values, `127` twiddles and `1` temporary (`256` field registers) and `128` row bases plus `7` loop/counter/table/stack registers (`135` integer registers); (ii) the Stage-C `TOP7` quartet pass (4.3T) operates strictly in place on `128` field registers `A[0..127]` plus `2` temporaries (`w, t`), `2` Horner accumulators (`acc_in, acc_out`) and `1` register for `y_119` (`133 <= 256` field registers; top-7 splitting roots are compile-time immediate constants charged in static data, section 7; even if active layer constants were loaded into registers, at most `64` layer constants plus `6` path constants are live at once, `133 + 70 = 203 <= 256`) and holds `119` fixed row base registers `ptr_0..ptr_118`, `1` node-476 base register `ptr_476`, `4` offset index registers (`t, t+2048, t+4096, t+6144`), `1` loop bound and `1` stack pointer (`126 <= 135` integer registers for in-place `TOP7`; out-of-place `TOP7` adds `1` base register and `1` scratch address register = `128 <= 135` integer registers and charges `2` operations for every load or store on that second array); (iii) the Stage-C `BOT6` 64-point bottom pass (4.3T) holds `64` values, `63` twiddles and `3` temporaries (`130 <= 256` field registers; `64 + 64 + 63 + 3 = 194 <= 256` for the fused Graeffe `E, O` bottom pass) and at most `75 <= 135` integer registers; (iv) the Stage-B loop holds `28` field and `6` integer registers (Appendix L.3), Stage E at most `100` field registers (Appendix S), and the Stage-D non-transform loops at most `11` integer registers (4.4). Memory-access charging is identical to accepted `424fd2e1`: loads and stores of data words in transform-pass blocks of 4.3T (`TOP7` in-place rows, `MID7`/`MID5`, `BOT6`) and Stage-D block-form passes cost `1` operation each (base plus index, matching accepted `89b451ff`, `070a02b2`, `424fd2e1`), with every address update counted explicitly; every other load or store (including out-of-place `TOP7` second-array transfers, stride-2 Graeffe loads from `g`, pointwise `k1`/`A2'`/`g~` accesses, two-level root table lookups, and Stage-D folds/CRTs/copies) is charged `2` operations (access plus address add). Block loops of `MID7`, `MID5`, `BOT6`, and Stage-D block-form passes are unrolled by four: a block is charged `3` control (`1` share of the 4-block loop counter/test/branch plus `2` base updates; `+1` per extra array index advanced: `BOT6` on `O2` updates `A-O1`, `A2'`, `g~` -> `4` control; fused Graeffe `BOT6` updates `E`, `O`, output -> `4` control). Each `TOP7` quartet processes four offsets `(t+6144, t+4096, t+2048, t)` straight-line and is conservatively charged `3` control per offset (`12` per quartet, covering the four index increments `t, o1, o2, o3` plus loop test and branch). Code size: `424fd2e1` already includes `735,452` bytes of base code and static data (`399,216` base text, `86,340` 4x-unrolled base loops, `24,560` first copies, `166,592` 5-to-7-layer block-form bodies and position-0 variants, `1,368` two Stage-D row bodies, `32,768` apply plans, `32` initialised data, `8,192` output buffer, and `16,384` for `L`, its 64 constants, stage-B root tables and stage E); without subtracting any replaced `4 | 5, 6 | 5` code, this entry adds every new `7 | [7] | 6` straight-line body (`78,567` `TOP7` + `15,280` `MID7`/`MID5` + `42,424` `BOT6` = `136,271` instructions at 4 B/insn = `545,084` bytes) and `258` static 32-byte field constants (`8,256` bytes), totaling `553,340` exact bytes, conservatively rounded up to `557,056` bytes (`544 KiB`, section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^10` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the two-level table of the `2^21`-th roots of unity of the 4.3T passes (`3,072` words: `zeta^(1024 a)`, `a < 2^11`, and `zeta^b`, `b < 2^10`, from the root `zeta` of Appendix L.3, `zeta^1024` by 10 squarings; per entry one multiplication, one store with its address (2) and 3 of control, 6: `3,072 * 6 + 10 = 18,442`) in an arena block for its truncated inverse and frees it with the evaluation array at the end of the stage (no `6,144`-word scratch is needed in stage B under the `7 | [7] | 6` transform), charged in row B (`19,000`, section 6); stage C builds its own copy as before. Every product pass of stages C and D (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (as 0xplemonade `dde74bba` uses it for the transforms of the half-gcd node): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`); at position 0 (running root 1) the `2^l0` blocks run a straight-line variant whose `2^k - 1` twiddle-one butterflies take 2 operations (an addition and a subtraction), not 3, so a pass is charged `2^l0 (2^k - 1)` less. Pass widths: a transform of `2^a` points runs a last pass of `min(4, a)` layers (the fused pointwise pass where there is one) and above it passes of at most `k = 7` layers, the passes of 7 first, then the remainder, then the last (`a = 15`: 7, 4, 4; `a = 17`: 7, 6, 4; `a = 20`: 7, 7, 2, 4); the pass constant `c0 = 4` is the same for every `k`. Besides its blocks and positions, each block-form pass of `k` layers is charged `159 k + 19` (forward) or `159 k + 20` (inverse): the `150` per layer above, `9 k + 2` for its layer setup, and its call, entry, exit and pointers. Stages C and D build no twiddle table; the passes of 4.3T use one two-level table of the `2^21`-th roots of unity `psi^e` (`2^11 + 2^10 = 3,072` words, `psi^(1024 a)` and `psi^b`: a root is two loads and one multiplication, an inverse root also the negated exponent, 1 operation), built in stage C and kept for the applies of stage D on `O1`, which frees it.

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(17)`, 17 Graeffe steps, then computes `R = S^e mod g^(17)`, `e = (p-1)/2^18` (2-adicity 32), and stage D takes `G = gcd(g^(17), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^17)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `g^(17)(Y) = prod_i (Y - S_i^(2^17))` over the roots `S_i` of `g_c` in an algebraic closure; `Y^e - 1` is squarefree and its roots are the `2^18`-th powers of `F_p^*`. If `S_i^(2^17) = u^(2^18)` with `u` in `F_p^*`, then `S_i = u^2 zeta` with `zeta^(2^17) = 1`, so `zeta` is in `F_p` and `zeta = xi^2` with `xi^(2^18) = 1` (`2^18 | p - 1`), and `S_i = (u xi)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^17) = v^(2^18)`. So `deg G` is the number of distinct `2^17`-th powers of the usable roots: `1 <= deg G <= k(c)` when `k(c) >= 1`, and `deg G = 0` when `k(c) = 0`; the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Execution on the 3-pass `7 | [7] | 6` transform of 4.3T. One step: `E` (`m/2 + 1 = 488,282 = 59 * 8,192 + 4,954` coefficients: `60` nonzero chunks on the first `4,954` offsets and `59` on the remaining `3,238`) and `O` (`m/2 = 488,281 = 59 * 8,192 + 4,953` coefficients: `60` nonzero chunks on the first `4,953` offsets and `59` on the remaining `3,239`) are read from `g` at stride 2 (conservatively charged `2` operations per stride-2 load; `128 <= 135` integer registers) by two pruned `TOP7` forward passes (`FTFT(128, 120, 60) = 1,152` and `FTFT(128, 120, 59) = 1,147` operations including register moves, 4.3T, with the 3-step Horner fold of row `119` onto node `476` in registers), writing into the arrays of `A` on `O2` and `A` on `O1` before stage C fills them; two `MID7` forward passes (`12,244,360` each); the fused `BOT6` Graeffe bottom pass (`15,264` blocks of 64 points, `64` values of `E`, `64` of `O`, `63` shared twiddles and `3` temporaries = `194 <= 256` field registers: forward 6 layers on `E` and `O`, pointwise `G = (E^2 - y O^2)/N` at `5` operations per point using the layer-19 twiddle `s_j = +-y` already in a register, inverse transpose 6 layers and `diag(1, c^-1 J)` scaling, `+1` extra base update per block: `2,375` ops/block, `36,257,744` total); one `MID7` inverse pass (`12,244,480`); and one out-of-place `TOP7` inverse pass (`13,777,408`, storing into `g` at `2` operations per store; coefficients above `m` come out zero). No scratch buffer is required by the Graeffe transforms (we keep `424fd2e1`'s `15,256`-operation allocation/overhead term conservatively in row C). One Graeffe step costs **`109,596,141`** operations (`424fd2e1`: `116,019,127`, expanded in Appendix E.1), `17` steps total `1,863,134,397` (`1,863,149,653` with the `15,256` overhead). `s = 17` is kept unchanged so the transformed pair of the premise `H-NORMAL` and its organizer-run `-g17` tests are unchanged.

Every map is exact; no premise is added to the time or the memory. The zero test of `k1` (4.3T) now concerns `g^(17)`: `g^(17)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^17` values `x` with `x^(2^17) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g^(17) vanishes on O1) <= 2^17 n' (D - 1) / p = eps_g < 2^-196`.

### 4.3T Stage C in the value domain on `O1` and native-negacyclic `O2` (`7 | [7] | 6`, closed-form ITFT/FTFT)

Point sets. `N = 2^20` divides `p - 1` (2-adicity 32). Let `psi` have order `2^21` (`psi^N = -1`), `H_N = <psi^2>` and `Y = X^(2^11)`. `H_N` is the union of the `512` depth-9 nodes `{x : x^(2^11) = r_j}` in bit-reversed transform order; `O1` is the union of the first `477` nodes (`n' = 477 * 2^11 = 976,896 >= m + 1 = 976,563` points), and `O2` is the same `477` nodes of the coset `psi H_N` (roots of `X^N + 1 = 0`, `{x : x^(2^11) = r'_j}` with `r'_j^512 = -1`), disjoint from `O1`. `P1 = prod_{j<477} (Y - r_j)` has degree `n'`, vanishes on `O1`, and takes the nonzero constant value `P1(r'_j)` on node `j` of `O2`; `delta_j = 1 / P1(r'_j)` (`477` table constants).

Three-pass `7 | [7] | 6` truncated transforms with native negacyclic `O2` and strictly in-place closed-form van der Hoeven ITFT/FTFT. Because `477 = 119 * 4 + 1`, splitting the 20 layers as **top 7 | middle 7 (5 on node 476) | bottom 6** partitions the `128` depth-7 rows `y_j(X) = P(X) mod (X^8192 - r_{7,j})` (`0 <= j < 128`) into `119` complete rows `0..118` (covering depth-9 nodes `0..475`, `8,192` entries each), one partial row `119` containing the single present depth-9 node `476` (`2,048` entries) and three absent nodes `{477, 478, 479}`, and `8` completely absent rows `120..127`. For any polynomial `P` of degree `< n' = 119 * 8,192 + 2,048`, its coefficient chunks `F_k(o) = coeff(P, k * 8,192 + o)` (`0 <= o < 8,192`) satisfy `F_120(o) = ... = F_127(o) = 0` for all `o`, and `F_119(o) = 0` for all `2,048 <= o < 8,192`.

1. **Native negacyclic `O2` (zero coset twist).** At every layer `d = 0..19`, splitting `X^(2^(20-d)) - psi^e` into `(X^(2^(19-d)) - psi^(e/2))(X^(2^(19-d)) + psi^(e/2))` starts from `e = 0` on `O1` (`X^N - 1 = 0`) and `e = N = 2^20` on `O2` (`X^N + 1 = 0`). Every splitting root across all 20 layers of both `O1` and `O2` is an exact power of `psi` already represented in the single `3,072`-word two-level table of `2^21`-th roots of unity (4.2), and every top-7 splitting root (`d = 0..6`) lies in `{psi_256^e : 0 <= e < 128}` (`psi_256 = psi^(2^13)` of order `256`, `psi_256^128 = -1`, with inverse `psi_256^(-e) = -psi_256^(128-e)` requiring no extra constants since `(u - v) * (-s) = (v - u) * s`). Running `O2` directly with its native `X^N + 1` roots eliminates the `30` ops/offset coset twist of `424fd2e1` (and every standalone `O2` pre/post-twist).

2. **Strictly in-place closed-form `FTFT(128, 120, z)` and `ITFT(128, n)` (van der Hoeven, ISSAC 2004).** Both operate strictly in place on a single 128-register array `A[0..127]` using `2` temporary field registers (`w, t`) and compile-time immediate splitting roots (`s`, `s^-1`, `s/2`, `inv2 = (p+1)/2`), with **every butterfly charged at the full 3 field operations and every register copy charged at 1 operation** (no twiddle-1 shortcuts):
   - *Forward `FTFT(M, n, z)`* (`z` nonzero input coeffs, `n` needed outputs, `h = M/2`, `both = max(0, z - h)`): if `n <= h`, perform `both` half-butterflies `A[i] += s * A[i+h]` (`2 * both` ops) and recurse on `(h, n, min(z, h))`; if `n > h`, perform `both` full butterflies `(A[i] + s A[i+h], A[i] - s A[i+h])` (`3 * both` ops) and `min(z, h) - both` register copies `A[i+h] = A[i]` (`1` op each), then recurse on `(h, h, min(z, h))` and `(h, n - h, min(z, h))`. A full size-`h` DFT costs `3 (h/2) log2(h)`. Evaluating this closed-form recursion gives:
     * `FTFT(128, 120, 120) = (56*3 + 8) + 576 + 96 + 240 + 48 + 96 + 16 + 36 = 1,284` (`1,276` field + `8` moves);
     * `FTFT(128, 120, 119) = 1,284 - 2 = 1,282` (`1,273` field + `9` moves; layer 0 has `both = 55, mov = 9`);
     * `FTFT(128, 120, 60) = 60 + (88 + 480) + (88 + 240 + 196) = 1,152` and `FTFT(128, 120, 59) = 1,147` (for Graeffe `E, O`).
   - *Scale-`M` inverse `ITFT(M, n)`* (takes `y[0..n-1]` at scale `1` and known tail `c_M[n..M-1]` at scale `M` in `A[n..M-1]`, returns `c_M[0..n-1] = M c[0..n-1]` in `A[0..n-1]`, and when `n = 119` also returns `y_119` at scale `1`): (a) if `n = M`, run full inverse DFT of size `M` (`3 (M/2) log2(M)` ops); (b) if `n > h`, run full inverse DFT of size `h` on `A[0..h-1]` giving `L_h[0..h-1]`, then for each `i in [n-h .. h-1]` convert `(L_h[i], c_M[i+h])` into `(c_M[i], R_h[i])` in place (`1` add + `1` move = `2` ops when `c_M[i+h] = 0`: `A[i+h] = A[i]; A[i] = 2 A[i]`; or `4` ops when nonzero: `w = (s/2) A[i+h]; t = A[i] - w; A[i+h] = t - w; A[i] = 2 t`), recurse right on `A[h..M-1]` with `(h, n - h)`, and combine `i in [0..n-h-1]` via `(L_h[i] + R_h[i], (L_h[i] - R_h[i]) s^-1)` (`3 (n - h)` ops); (c) if `n <= h` (known tail nonzero), fold `A[i] = (1/2) A[i] + (s/2) A[i+h]` for `i in [n..h-1]` (`3 (h - n)` ops), recurse left on `A[0..h-1]` with `(h, n)` giving `L_h[0..n-1]`, and recover `c_M[i] = 2 (L_h[i] - (s/2) A[i+h])` for `i in [0..n-1]` (`3 n` ops); at the leaf `(M = 2, n = 1)` of `n = 119`, `y_119 = R_1[0] = (L_1[0] - w) - w` is recovered by **one extra subtraction** (`+1` op). Evaluating this closed-form recursion level by level gives (table in Appendix E.1):
     * `ITFT(128, 120) = (576 + 16 + 168) + (240 + 32 + 72) + (96 + 32 + 24) + (36 + 24) = 760 + 344 + 152 + 60 = 1,316` (`1,308` field + `8` moves);
     * `ITFT(128, 119) + y_119 = (576 + 18 + 165) + (240 + 36 + 69) + (96 + 36 + 21) + (3 + 21) + (12 + 4 + 9) + (3 + 4 + 3) + (0 + 3 + 1) = 759 + 345 + 153 + 24 + 25 + 10 + 4 = 1,320` (`1,311` field + `9` moves).

3. **Stride-2,048 in-register 3-step Horner fold for node `476` (eliminating the tail-solve pass and subtree recovery).** Write row `119` as `y_119(X) = y_119^(0)(X) + y_119^(1)(X) X^2048 + y_119^(2)(X) X^4096 + y_119^(3)(X) X^6144` (`deg y_119^(q) < 2,048`). Because node `476` has modulus `X^2048 - r_476`, its coefficient vector `R_476[t]` (`0 <= t < 2,048`) satisfies the exact identity `R_476[t] = y_119(t) + r_476 (y_119(t+2048) + r_476 (y_119(t+4096) + r_476 y_119(t+6144)))`. In the inverse direction, `BOT6` (`64`) and `MID7` (`128`) leave rows `0..118` at scale `64 * 128 = 8,192`, while `BOT6` (`64`) and 5-layer `MID5` (`32`) leave node `476` at scale `64 * 32 = 2,048`, so `4 * R_476_inv[t]` matches the exact scale `8,192` of rows `0..118`. Therefore, for each `t = 0 .. 2,047`, a fused `TOP7` quartet (`O1 -> O2` or `O2 -> O1`, strictly in place on the single working array, `133` field and `126` integer registers) runs the four offsets `(o3 = t+6144, o2 = t+4096, o1 = t+2048, o0 = t)` in reverse order:
   - At `o3, o2, o1` (where `F_119 = 0`): load `119` rows (`119`), run `ITFT(128, 119)` (`1,320`, recovering both `128 F_0..128 F_118` and `y_119`), run `FTFT(128, 120, 119)` on the destination coset (`1,282`), store `119` rows (`119`), `3` control (`2,843` per offset); update `acc_in = y_119 + r_476_src * acc_in` and `acc_out = y'_119 + r_476_dst * acc_out` across the three offsets (`2 + 4 + 4 = 10` ops total).
   - At `o0 = t`: load `119` rows and `R_476_inv[t]` (`120`), recover `y_119(t) = 4 * R_476_inv[t] - r_476_src * acc_in` (`3` ops: multiply by `4`, multiply by `r_476_src`, subtract), run `ITFT(128, 120)` (`1,316`) and `FTFT(128, 120, 120)` (`1,284`), finish `R'_476[t] = y'_119(t) + r_476_dst * acc_out` (`2` ops), store `119` rows and `R'_476[t]` (`120`), `3` control (`2,848`).
   - Total per fused quartet: `3 * 2,843 + 10 + 2,848 = 11,387` ops; full fused `TOP7` pass: `2,048 * 11,387 + 512 = 23,321,088` ops. Standalone in-place `TOP7` inverse is `2,048 * (3 * 1,561 + 5 + 1,562) + 512 = 12,800,512` ops (`+ n' = 13,777,408` out-of-place, charging `2` ops per store on the second array); standalone in-place `TOP7` forward is `2,048 * (3 * 1,523 + 5 + 1,529) + 512 = 12,499,456` ops (`+ n' = 13,476,352` out-of-place).

4. **Middle pass (`MID7`, one single pass on layers 7..13).** Rows `0..118` each have length `8,192 = 64` blocks of `128` points (stride `64`); all `64` blocks of a row share one set of `127` twiddles built in registers from one base root lookup in the two-level table (`2` loads + `1` mul + `6` squarings + `120` constant muls + `5` ctrl + `2` = `136` fwd, `137` inv with negated exponent, matching `424fd2e1`'s `2^k + 8` rule at `k = 7`); each 128-point block takes `128` loads + `128` stores + `7 * 64 * 3` (`1,344`) butterflies + `3` control (4x unrolled) = `1,603` ops (`256` field, `135` integer registers). Node `476` runs layers `9..13` (`1` group of `31` twiddles at `40` fwd / `41` inv and `64` radix-32 blocks at `307` ops each). With `40` pass control: `MID7_fwd = 119 * (136 + 64 * 1,603) + (40 + 64 * 307) + 40 = 12,244,360` ops, and `MID7_inv = 119 * (137 + 64 * 1,603) + (41 + 64 * 307) + 40 = 12,244,480` ops (replacing `424fd2e1`'s two middle passes totaling `20,260,232` / `20,260,760`).

5. **Bottom pass (`BOT6`, layers 14..19, `15,264` contiguous 64-point blocks in `954` aligned 16-block groups).** Every 64-point block builds its `63` twiddles once in registers (`2` loads + `1` mul + `5` squarings + `57` constant muls + `2` = `67` ops, matching `424fd2e1`'s `35` at `k = 5`) and reuses them for forward (`6 * 32 * 3 = 576` ops) and inverse transpose (`576` ops), since `V^T V = 64 diag(1, c J)` with `c = y^64` of the block (`64` values + `63` twiddles + `3` temps = `130 <= 256` field registers). Each aligned group of `16` blocks spans `1,024` points — strictly half of one depth-9 node (`2,048` points), so `delta_j^-1` is constant across the group — and satisfies `c_{16q+r}^-1 = c_{16q}^-1 omega_16^(-bitrev4(r))`, so `c_{16q}^-1` is looked up once per group (`6` ops on `O1`, `9` ops on `O2` including `delta_j^-1 * c_{16q}^-1`) and scaled per block (`64` muls on `O1`, `65` on `O2`). Conservatively keeping `424fd2e1`'s exact pointwise charges (`4`/pt = `256`/blk on `O1`; `9`/pt = `576`/blk and `+1` extra address update on `O2`):
   - `BOT6` fused `O1`: `15,264 * (67 + 64 + 576 + 256 + 576 + 64 + 64 + 3) + 954 * 6 + 20 = 15,264 * 1,670 + 5,744 = 25,496,624`;
   - `BOT6` fused `O2` (bit 0): `15,264 * (67 + 64 + 576 + 576 + 576 + 65 + 64 + 4) + 954 * 9 + 20 = 15,264 * 1,992 + 8,606 = 30,414,494`;
   - Bit-1 extra work on `O2`: `x_k = t_base * omega_64^(bitrev6(k))` (`t_base` is already the layer-19 first twiddle in a register; no mul for `k = 0`) and `x_k B2'`: `2 * 976,896 - 15,264 = 1,938,528` ops;
   - Standalone `BOT6` forward: `15,264 * 774 + 20 = 11,814,356`; standalone `BOT6` inverse `O1`: `15,264 * 838 + 5,744 = 12,796,976`; standalone `BOT6` inverse `O2`: `15,264 * 839 + 8,606 = 12,815,102`.

Montgomery powering (`b30de9bf` 4.5). For residues of degree `< n'`, `Mont(A, B) = (A B + u g)/P1` with `u = -A B / g mod P1` (`deg u < n'`); the division by `P1` is exact, `Mont(A, B) = A B / P1 mod g`, and `deg Mont(A, A) <= n' - 2`, so `X Mont(A, A)` has degree `< n'`. A residue `A` (representing `S^e P1`) is held by its values on `O1` and on `O2`, each up to a tracked scalar. One step: `U = A^2 k1` on `O1` (`k1 = -1/(N^3 g)` there; `u` is determined by its values on `O1`); `U` to `O2` (truncated inverse on `O1`, truncated forward on `O2`); `B2 = (A2^2 + U g) delta_j` on node `j` of `O2`, which is `Mont(A, A)` up to the tracked scalar because `P1 = 1/delta_j` there, times the point `x` when the exponent bit is 1; `B2` to `O1` (truncated inverse on `O2`, truncated forward on `O1`). No `1/N` is executed inside the steps (the scalars are tracked, 2 operations per step). On `O2` the algorithm holds `A2' = delta_j A2` and `g~ = delta_j^2 g`: then `B2' = A2'^2 + U g~ = delta_j^2 (A2^2 + U g) = delta_j B2`, which is the next `A2'` (times `x` on a 1-bit), so no node factor is applied per point; the inverse bottom pass on `O2` scales each block by `diag(e, e c^-1 J)` with `e = delta_j^-1` (every aligned group of 16 blocks spans `1,024` points, strictly half of one depth-9 node of `2,048` points, so `delta_j^-1` is constant across the group: one more multiplication per block, `65` vs `64`, and per group the load of `delta_j^-1` and its product with `c_{16q}^-1`, `3`). Per point and step: on `O1` `sqr, LD k1, mul` (4); on `O2` `LD A2', sqr, LD g~, mul, add, ST` (9), and per block one address update beyond the block control (4.2); 2 more for a 1-bit: `x = y zeta^e` from the base `y` of the block and a register constant (no multiplication for `zeta^0`) and the product `x B2'`.

Entry and exit. `g` (coefficients after the Graeffe prefix of 4.3G, its slots above `m` zero) goes to `O1` and native-negacyclic `O2` (one out-of-place `7 | [7] | 6` truncated forward each, no coset scaling required), then `g~ = delta_j^2 g` on `O2` (per node the load of `delta_j` and a squaring, per point a load, a multiplication and a store). The start residue is `A0 = X^v P1 mod g`, `v = 2^17 = 131,072` (VSHIFT = 2): `q = floor(X^v P1 / g)` has `ell = v + n' - m + 1 = 131,407` coefficients and is formed from the Newton reciprocal of the reversed `g` and one product (transforms of up to `3*2^17` points with running twiddle factors in the block form of 4.2); on node `j` of `O2`, `x^v P1(x) = r'_j^64 P1(r'_j)` is a constant, so `A0 = x^v P1 - q g` there is one truncated forward of `q` and one pointwise pass (8 per point); then `A0' = delta_j A0` (per node a load, per point 5) and `A0` goes to `O1` (explicit copy `A2'` to `A-O1` at `7` ops/word, then in-place `7 | [7] | 6` inverse on `O2` with `e = delta_j^-1` and in-place forward on `O1`). `k1` is formed by chunked batch inversion on `O1` (chunks of `6,144` points, 159 chunks: prefix products, held in the scratch buffer of the stage, one inversion, two multiplications per point); each chunk product is tested for zero before its inversion (2 per chunk), and a zero ends the trial: for fixed `x != 0`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g vanishes on O1) <= eps_g < 2^-196` for the transformed `g` (4.3G, 9.2). The exit is one step with multiplier 1 (`Mont(A, 1)`, forming `delta_j B2 = delta_j A2' + U g~` on `O2`, 11 per point with the load of `delta_j`) and two in-place `7 | [7] | 6` truncated inverses on `O2` (`e = delta_j^-1` for `R`, `e = delta_j^-2 / N` for `g~`: two extra operations per group), which return `kappa R` (`kappa` the tracked scalar) and `g` in coefficient form; the gcd is scale-invariant, so stage D receives `kappa R - kappa`. There are `219` squaring steps (the exponent `(p-1)/2^18`, 4.3G), `45` of them also multiplying by `S`.

Exactness and memory. Every map above is exact (Montgomery products of polynomials of degree `< n'`, held bijectively by their values on 477 nodes, inverse transform scale `64 * 128 * 128 = 2^20 = N` matching `k1 = -1/(N^3 g)`); no premise is added to stage C. The live set of stage C is identical to accepted `424fd2e1`: four arrays of `n'` words (`g~` on `O2`, `A2'` on `O2`, `A` on `O1`, `k1` on `O1`), the tables (`984 + 3,072` words: 30 constants, the 477 `delta_j` and 477 `delta_j^-1`, and the two-level root table), and the `6,144`-word scratch buffer used for the prefix products of `k1`'s chunked batch inversion (`159` chunks of `6,144` points). The step-by-step count is expanded in Appendix E.1 and totals **row C = `35,750,228,858`** (section 6).

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`)

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, read as text only; ported and charged in this cost model). Matrices and remainders are kept up to scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; with `n = 2^(j-1)` and `Y = X^n` its products run on the rows `Y - 1`, `Y + 1`, `Y - i`, each a power-of-two transform of `n` points in the block form of 4.2 after a twist: `(c, d) = adj(M1)(a, b)` on the top window on all three rows (`3n` points, 3-row CRT), the pseudo-division, and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is one two-output pass (six loads, four multiplications, a subtraction, an addition and two stores over the operands), charged 20 per point as the direct whole-pair row of 0xplemonade's `ff21bd28` (read as text), and `2 + for8(n)` for the loop. The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window (the second reads the first remainder from registers). The driver calls `hgcd(a, b, k)` on the top window with `k = 2^j - 1 <= 2^16 - 1` the largest with `2k + 1 <= deg a`, applies the returned matrix to the whole pair by the cheapest of three transforms and the two apply plans below (the truncated set `O1` of 4.3T with its root table, `2^a` or `3 * 2^a` points; the matrix entries row-wise in rows of `2^16` when the transform has at least `2^17` points), and repeats; below degree `2 * 63 + 1` classical division steps finish and `G` is normalised. Apply plans of 0xplemonade's `ff21bd28` (read as text, charged in this cost model). With `h = k`, `(c, d) = adj(M)(a, b)` has `lc = la - h` coefficients (the high coefficients cancel). A plan uses one transform size `N = 2^e` or `3 * 2^e` with `2(h + 1) <= N <= 3 * 2^16` and one of two forms; every such size and both forms are priced and the cheapest of these and of the three transforms above is taken (8 arena operations and 20 control per apply besides). A transform of an array of `l <= N` coefficients into an `N`-word spectrum is 6 plus, for `3 * 2^e`, the radix-3 input stage over the `l` coefficients and three rows of block-form passes, or, for `2^e`, the copy of the `l` coefficients, the zero-fill of the other `N - l` words and one row of passes (4.2); an inverse is 3 plus the inverse passes (and the radix-3 output stage over the coefficients formed); the store of `t` outputs with `1/N` into their array is `8t + 5`. Both forms first transform the four entries of `M` (`h + 1` coefficients each) into four matrix spectra and form `1/N` by one inversion. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (a copy and an addition per coefficient beyond `N`) and transformed into the operand spectra `A`, `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads and two stores at 2, four multiplications, a subtraction and an addition: 22 per point, and the loop); two inverses and the stores give `c` and `d` exactly, since their degree is below `lc <= N`. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (22 per point and the loop), inverts both, and stores its `B` outputs of `c` and `d` over the operand arrays (20 control per block); the cyclic product of a window of at most `N` coefficients with an entry of `h + 1` coefficients differs from the true product only in its lowest `h` positions, below the `B` outputs the block keeps, and a lower block reads only operand positions below the outputs already stored. Every working array of the half-gcd lives in one bump arena (an allocation or release is 10 operations) of `1,441,792` words, the peak of the recursion and of the applies (an outer step of budget `2^16 - 1` on an apply plan: the matrix, `4 * 2^16` words, and the four matrix spectra and two operand/output spectra of `3 * 2^16` words).

Charges (Appendix E.2): field operation 1, load or store 2, loop control `3 n + 2`, the passes of section 4.2 for the row transforms, the truncated transforms of 4.3T for an apply on `O1`; the twist of a row and the `1/n` of an inverse are running products fused into the adjacent loop (2 operations per point, 1 for `1/n` alone). Appendix E.3 lists the outer steps with their budgets, charges and apply plans: 28 outer steps (13 at `k = 65,535`) and the classical tail from degree 206. On the normal sequence every length, budget and allocation is a function of `m` alone.

The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division tests that its quotient has degree 1 and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter (2 operations each), and a zero remainder met inside `hgcd` or in the classical tail also ends the trial; on any other case the trial ABORTs (section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The total is **row D = 10,416,313,186** (section 6.3, 6).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^17)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(3) = 279`)

| row | what is charged | operations |
| --- | --- | ---: |
| init | constants and bookkeeping (once; no twiddle table, 4.2) | 17,987 |
| setup | the line (`line_setup`, once) | 4,910 |
| A (per trial) | stage bookkeeping, loop test and update, the coin draw (63, two words), one allocation | 1,228 |
| B (per trial) | `1,953,792` evaluations of `F` by the `171`-op program `L` of Appendix L on `O1` with `STAGE_B_SCALE` folded into `A4'` (`360`/pt, `351,903,096`), root tables, two-level root table, plan, one out-of-place `7 \| [7] \| 6` truncated inverse (`38,818,864`, outputting monic `g_c` directly) and `g[m] == 1` check | 390,758,255 |
| C (per trial) | 17 Graeffe steps (`7 \| [7] \| 6`, 4.3G), Newton/quotient (`424fd2e1`), entry + `k1` batch inversion, 219 value-domain `7 \| [7] \| 6` Montgomery squaring steps on `O1` and native-negacyclic `O2`, exit (4.3T; expanded in Appendix E.1) | 35,750,228,858 |
| D (per trial) | inversion-free half-gcd of `(g, R - 1)` on three rows (`424fd2e1` unchanged, sections 4.4, 6.3, Appendix E.2-E.3) | 10,416,313,186 |
| E (per trial, cap) | `Z = 16` rounds at degree `DMAX = 16` (`424fd2e1` unchanged, `16 * 196,915 + 1,200`, Appendix S) | 3,151,840 |
| F (per trial) | the `2^18`-th root of `y` (18 square roots at 47,012), scan of `<= 2^17` candidates at 355 with `L` and back-map (`424fd2e1` unchanged, 4.1.3) | 47,423,790 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 279 + 32` | 6,612 |
| trial-loop (per trial) | trial-loop bookkeeping (12) and the allocator reset after an ABORT (1,000), charged in every trial | 1,012 |
| plan_invN misses | one per distinct plan size | 77,225 |
| output rows | the fixed output rows (stages H and I) | 3,390,080 |
| offline | section 6.2 (declared cap over `<= 425,185` counted ops) | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **46,612,374,983** |

`T_off = 1,000,000` (the declared cap; counted total `<= 425,185`, section 6.2); `T_trial = A + B + C + D + E + F + G + trial-loop = 46,607,884,781`; `T_fixed = init + setup + plan_invN misses + output rows = 3,490,202`; `K = 1`, so `N_max = 3,490,202 + 46,607,884,781 + 1,000,000 = 46,612,374,983`. `log2(N_max / 279) = 27.3158726597...`, rounded up at five decimals to **`27.31588`** (`2^27.31588 * 279 >= N_max`; `2^27.31587 * 279 < N_max`). Against accepted `424fd2e1` (`50,567,592,471`): row B `-11,488,218` (`390,758,255` vs `402,246,473`) and row C `-3,943,729,270` (`35,750,228,858` vs `39,693,958,128`); every other row (`init`, `setup`, `A`, `D`, `E`, `F`, `G`, `trial-loop`, `plan_invN misses`, `output rows`, `offline`) is identical to accepted `424fd2e1`.

Row B part by part: the evaluation loop over positions `0 .. n' - 1` of `O1` with the `171`-op program `L` and `STAGE_B_SCALE` folded into `A4'` (Appendix L.3, identical loop ops to `424fd2e1`): `976,896 * 360 + 30,528 * 7 + 954 * 7 + 30 * 5 + 2 + 10 = 351,903,096`; the eight 32-entry root tables and constants of `L`, `10,000`; the two-level table of `2^21`-th roots (`3,072` entries at `6` plus `10` squarings = `18,442`), charged `19,000`; the pool requests and frees of the evaluation array (`n'` words) and table block (no `6,144`-word scratch needed in stage B), charged `1,000`; the plan of the `7 | [7] | 6` truncated inverse, charged `5,000`; the out-of-place `7 | [7] | 6` truncated inverse on `O1` (storing directly into `g` at `2` ops/store, `128 <= 135` integer registers: `BOT6` inverse `12,796,976` + `MID7` inverse `12,244,480` + out-of-place `TOP7` inverse `13,777,408` = `38,818,864`, outputting monic `g_c` directly); the monic leading-coefficient check `g[m] == 1`, `4`; and the `1,291` kept from `424fd2e1`. Sum: `351,903,096 + 10,000 + 19,000 + 1,000 + 5,000 + 38,818,864 + 4 + 1,291 = 390,758,255`.

### 6.1 Validation
The kernel charges and allocator rules remain those of accepted `424fd2e1` (compared with instrumented runs at `r = 3, 4, 5` for the base runtime); the `7 | [7] | 6` stage-B/C transforms (4.3T, 4.3G) and stage D (4.4) have no full-scale executed counterpart because the `r = 3` trial (`~127 MB`, `~4.66e10` ops) exceeds the organizer sandbox (`128 MiB`, `20 s`), and every modified count is a closed-form integer sum derived directly in sections 4.3G, 4.3T, 6 and Appendix E.1.

### 6.2 Offline derivation
The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer, `576` bytes, counted in the memory, 7); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 504 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); `mu R mod p`, `mu = (5^t)^(2^14)` of order `2^18` (4.1.3; 14 squarings, times `R`: 15); charged `4 * 504 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,682`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 212 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `mu R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,769`. `T_off = 65,448 + 2,682 + 270 + 68,769 = 137,169` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise. This entry adds the 64 constants of the line program and `E0_0`, `OUTSCALE` (Appendix L.1): at most `200,584` more, `T_off <= 337,753 <= 1,000,000`, so the charged cap is unchanged. This entry further adds the `258` compile-time constants (`127` powers `psi_256^e` from `psi_256 = (5^t)^(2^24)`, `127` half-roots `psi_256^e / 2`, `inv2`, `r_476`, `r'_476`, and `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N)`): at most `960` field operations at `4` ops each (`3,840`) plus `258` 64-hex-digit literal outputs at `324` ops each (`83,592`) = `87,432` ops. Total `T_off <= 337,753 + 87,432 = 425,185 <= 1,000,000`, so the charged cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max` is unchanged.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(17)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the pseudo-division of a node, each step of the base case and of the classical tail) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the classical tail also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node calls its children with budget `2^(j-1) - 1` and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k` the largest `2^j - 1 <= 2^16 - 1` with `2k + 1 <= n`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls produce has degree above the classical tail, so every gcd of degree at most `DMAX = 16` first appears in the classical tail (from degree 206); a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The charging follows `e6dcb600` and the half-gcd follows `4bcabff8`, both read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 3`, the charge of stage D for the normal sequence with the tests, `10,416,313,186`, part by part.

The `r = 3` trial (`~126 MB`, `~5.1e10` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 391 words (256 field, 135 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena and the two-ended pool allocation walk from stage C onward are **unchanged from accepted `424fd2e1`** (Appendix E.3). In stage B, because the `7 | [7] | 6` truncated inverse needs no `6,144`-word scratch buffer, stage B holds only `g` (`31,260,736` bytes), the `n'`-word evaluation array (`31,260,736` bytes) and the `3,072`-word two-level root table (`98,368` bytes): live peak `62,619,840` bytes (`424fd2e1`: `62,816,512`), below stage C; every stage-B block except `g` is freed before stage C, so the pool enters stage C in the exact same state as `424fd2e1`. In stage C, keeping the `6,144`-word scratch buffer for `k1`'s chunked batch inversion preserves `424fd2e1`'s exact high-water mark of `125,369,472` bytes (four `n'`-word arrays `g~`, `A2'`, `A`, `k1`, the `6,144`-word scratch and the `984 + 3,072`-word table block) and exact arena of `125,386,496` bytes (`125,369,472 + 128` middle gap + `0` slab area + `16,896` for stages E and later). Stage D's live peak (`108,788,736` bytes, including the unchanged `1,441,792`-word bump arena) remains below stage C. Peaks of the live set per stage (bytes): A `31,260,736`; B `62,619,840`; C `125,369,472`; D `108,788,736`.

Code and static data: accepted `424fd2e1` charged `735,452` bytes (`719,068` of `c6e5d126` plus `16,384` of `1ac48175` for `L`, its 64 constants, the stage-B root tables and stage E). Without subtracting any replaced `4 | 5, 6 | 5` code from `735,452`, this entry conservatively adds every new `7 | [7] | 6` straight-line kernel and static constant at `4` bytes per instruction and `32` bytes per field constant (section 4.2):
* `TOP7` straight-line quartet bodies: fused `O1 -> O2` and `O2 -> O1` (`2 * 11,387 = 22,774`), standalone in-place inverse `O1`/`O2` (`2 * 6,250 = 12,500`) and out-of-place inverse `O1` (`6,727`), standalone in-place forward `O1`/`O2` (`2 * 6,103 = 12,206`) and out-of-place forward `O1`/`O2` (`2 * 6,580 = 13,160`), and pruned Graeffe forward `E`/`O` (`2 * 5,600 = 11,200`, covering both `(59,60,60,60)` and `(59,59,60,60)` quartets): `78,567` instructions = `314,268` bytes;
* `MID7` and `MID5` 4x-unrolled forward and inverse block bodies (`(1,603 + 307) * 4 * 2 = 15,280` instructions): `61,120` bytes;
* `BOT6` 4x-unrolled block bodies (`7` variants: `1,670 + 1,992 + 2,118 + 774 + 838 + 839 + 2,375 = 10,606`, times `4` = `42,424` instructions): `169,696` bytes;
* `258` static field constants (`127` powers `psi_256^e`, `127` half-roots `psi_256^e / 2`, `inv2`, `r_476`, `r'_476`, `STAGE_B_SCALE`): `258 * 32 = 8,256` bytes.

The exact added code and static data is `314,268 + 61,120 + 169,696 + 8,256 = 553,340` bytes, rounded up conservatively to `557,056` bytes (`544 KiB`), giving total code and static data `735,452 + 557,056 = 1,292,508` bytes. With the unchanged `391`-word register file (`12,512` bytes), `576`-byte offline working set and `65,536`-byte stack, the total footprint is `125,386,496 + 1,292,508 + 12,512 + 576 + 65,536 = 126,757,628` bytes `= 2^26.9174973272...`, claimed rounded up at five decimals as **`memory_log2_bytes = 26.91750`**. No stored advice (`nonuniform_advice_log2_bytes = 0`).

## 8. Review points, answered by location

1. Row D (`10,416,313,186`) is unchanged verbatim from accepted `424fd2e1`, charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (6.3): by the prefix lemma every trial executes a prefix of the normal-case work, so the time and memory bounds hold for every sequence; `H-NORMAL` (9.5) enters only the success probability.
2. Stage D (4.4) is listed outer step by outer step in Appendix E.3 (none of its 28 applies uses `O1`, so stage D is completely independent of the `7 | [7] | 6` stage-C upgrade); its bump arena (`1,441,792` words) and live peak (`108,788,736` bytes) are unchanged and below stage C (`125,369,472` bytes).
3. Row B (`390,758,255`) and row C (`35,750,228,858`) are completely reproducible by hand from closed-form arithmetic in sections 3, 4.3G, 4.3T, 6 and Appendix E.1 (every `ITFT`/`FTFT` butterfly is charged 3 ops, every register move 1 op, every out-of-place second-array transfer 2 ops, and every `BOT6` pointwise charge matches `424fd2e1`). The 391-word register file (`256` field, `135` integer) is unchanged from accepted `424fd2e1`; every kernel fits strictly within it (4.2).
4. The offline derivation is bounded by `T_off <= 425,185` operations (6.2) and charged at the unchanged declared cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.
5. The memory penalty uses the rounded-up `memory_log2_bytes = 26.91750`, and all `557,056` added bytes of `7 | [7] | 6` code and constants are added on top of `424fd2e1`'s `735,452` bytes without subtracting replaced code (section 7).
6. `success_probability = 0.39026` is unchanged verbatim from accepted `424fd2e1` (`q = 0.3931`, `delta = 0.001`, `Z = 16`, `eps_iso < 0.001831054688`, `9.1-9.5`).
7. The organizer-checkable experiments (`experiments/manifest.json`) and empty certificate manifest are byte-identical to accepted `424fd2e1` (10.5.1).
8. The Graeffe prefix (4.3G) and the `7 | [7] | 6` native-negacyclic transforms (4.3T) are exact algebraic identities and add no heuristic premise to time, memory or success probability.

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.001` (9.5) and `K = 1` the bound of 9.2 at `q = 0.3931` is `0.3921`, `0.0021` above the floor. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(17)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(17)` and `R = S^((p-1)/2^18) mod g^(17)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(17)` nonzero on `O1`, which fails with probability at most `eps_g = 2^17 n' (D - 1) / p < 2^-196` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(17)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(17), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(17)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso < 0.001831054688` (9.4), `eps_coin < 3.671e-77`, `eps_g < 2^-196`: `q - delta = 0.3921`, `0.3921 - 0.001831054688 = 0.390268945312`, and the value is above `0.390268945311999 >= 0.39` (`eps_coin + eps_g < 1e-59`); claimed floored at five decimals, `0.39026` (`1ac48175`, `3c3fc3b1`: `0.39209` at `Z = 64`). The bound stays at or above `0.39` for every `delta <= 0.0012689` at `q = 0.3931` (the margin `0.0031` less `eps_iso`); this sensitivity is tighter than the `0.0030999` of the 64-round cap. Symmetrically it stays at or above `0.39` for every `q >= 0.3928311` at `delta = 0.001`, so `H-ONE` may fall at most `0.0002689` below its stated value (`0.0031` at the 64-round cap). `Z = 16` is the smallest cap this worst-degree bound certifies: at 15 rounds the principal term `120 / 2^15 = 0.003662109375` exceeds the margin `0.3921 - 0.39 = 0.0021`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 16` rounds except with probability `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688`. Finite derivation: `G` divides `Y^((p-1)/2^18) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` forms `T = gcd(H, (X + a)^((p-1)/2) - 1)` and keeps `T` when `1 <= deg T < deg H`, else keeps `H` (Appendix S); `T` is the product of the `X - t` over the roots `t` of `H` with `chi(t + a) = 1`. If `chi(t_i + a)` and `chi(t_j + a)` are nonzero and different, exactly one of `t_i, t_j` divides `T`, so `T` is a proper factor, it is kept, and the pair is separated; so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is drawn from two fresh random words as in 4.1.1, within statistical distance `p / 2^512 = 2^-258.0` of uniform (4.1.1; far below the `2^-128` this bound allows), never rejected or redrawn (4.1.1, Appendix S step 1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 16 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 16 rounds. By the union bound over the pairs (no independence between pairs is assumed; the per-round bound holds conditionally on any surviving history) `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688`: the principal term is `120 / 2^16 = 0.0018310546875` exactly and the correction `120 ((1 + 2^-126)^16 - 1) / 2^16 < 4e-40`. (`1ac48175` at `Z = 64`: `120 (1/2 + 2^-127)^64 < 6.6e-18`, stated there as `2.371e-15`.)

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(17)` is the 17-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 976,562`) and `R_c = S^((p-1)/2^18) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-213`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g17-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (17 Graeffe steps, exponent `(p-1)/2^18`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g17` and `euclid-normal-n4-t2-g17` do the same at `m = 62, 312`. The prediction is that every computed sequence is normal. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 3`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`. The success bound assumes nothing about the organizer-seeded trials (no independence or identical distribution of the trials is used).

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g17-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 17 Graeffe steps, exponent `(p-1)/2^18`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n3-t24-g17 and -n4-t2-g17 compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the prediction (H-NORMAL, 9.5) is that every trial returns a pair, so the abnormal count is zero, a reproducible observation consistent with the premise. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 (H-ONE, 9.1) take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), without the Graeffe prefix (H-ONE is a statement about `g_c`, which the prefix does not change, 4.3G), compute `G = gcd(g_c, R_c - 1)` with `R_c = S^((p-1)/2) mod g_c` (`deg G = k(c)`) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed). Our runs of these three entries on local seeds (one CPU): 106 and 100 of 256 (3.8 s, 3.7 s) and 12 of 24 (5.7 s). line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure (random-function model), not the score-critical basis. Our runs of the six -l2-g17 entries with local seeds (one CPU; 6.7 to 7.4 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,189 of the 3,072 centres. Our runs of -n3-t24-g17 and -n4-t2-g17: 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count; the step from these depths to `N = 9` is the premises H-ONE and H-NORMAL, not an organizer-verified proof. The success bound assumes nothing about the organizer-seeded trials (no independence or identical distribution of the trials is used).

## Appendix E: rows C and D expanded, and the allocation walk of one trial

Rows C and D and the arena of section 7 are exact counts of the algorithm of sections 4.2-4.4 at `r = 3`. E.1 expands row C (`35,750,228,858`) and gives the complete closed-form `ITFT`/`FTFT` level tables; E.2 (`10,416,313,186`) and E.3 (the 28 outer steps of stage D and the two-ended pool allocation walk of `c6e5d126`/`424fd2e1`) are preserved verbatim from accepted `424fd2e1`.

### E.1 Row C = 35,750,228,858

Row C is the sum of the steps of section 4.3T in the order the stage runs them:

| part of stage C | operations |
| --- | ---: |
| plans of the passes, exponent, tables (`30` constants, `477` `delta_j` and `477` `delta_j^-1`, `3,072`-word root table, built), zero-fill of `g` above `m` (`424fd2e1` exact) | 5,287,450 |
| allocation of `A` on `O1`; Graeffe prefix (4.3G): `17` steps of `109,596,141` (`1,863,134,397`) plus `15,256` alloc/overhead (`424fd2e1` exact) | 1,863,149,653 |
| Newton reciprocal of reversed `g` to `ell` coefficients (`424fd2e1` exact) | 162,214,151 |
| product `q = floor(X^v P1 / g)` and its copy (`424fd2e1` exact) | 47,946,726 |
| `g` to `O1` and `O2`: two out-of-place `7 \| [7] \| 6` forwards (`2 * 37,535,068`, native `O2`) + `15,256` for `6,144`-word `k1` scratch alloc and zero-fill | 75,085,392 |
| `g~ = delta_j^2 g` on `O2` (`424fd2e1` exact) | 5,258,450 |
| start residue `A0` on `O2`: zero-fill `q` above `ell` (`5 * 845,489 = 4,227,445`), in-place `7 \| [7] \| 6` forward (`36,558,172`), pointwise at `8`/pt (`7,815,168`), `477 * 5` node loads + `5,000` ctrl | 48,608,170 |
| `A0' = delta_j A0` on `O2` (`424fd2e1` exact) | 5,257,973 |
| `A0` to `O1`: copy `A2'` to `A-O1` (`7 * 976,896 + 2 = 6,838,274`), in-place `7 \| [7] \| 6` inverse on `O2` (`37,860,094`, `e = delta_j^-1`), in-place `7 \| [7] \| 6` forward on `O1` (`36,558,172`) + `1,000` ctrl | 81,257,540 |
| `k1` on `O1` by chunked batch inversion (`159` chunks of `6,144` in scratch, zero tests; `424fd2e1` exact) | 14,834,543 |
| the `219` squaring steps (`174` bit-0 at `151,530,994` + `45` bit-1 at `153,469,522`; below) | 33,272,521,446 |
| exit step `Mont(A, 1)`: pointwise passes at `7` and `11` (`18 * 976,896 = 17,584,128`), in-place `7 \| [7] \| 6` inverse `O1` (`37,841,968`) + forward `O2` (`36,558,172`) + `1,000,000` frees/ctrl | 92,984,268 |
| two in-place `7 \| [7] \| 6` inverses on `O2` (`2 * 37,860,094`, `R` with `e = delta_j^-1`, `g` with `e = delta_j^-2 / N`: `+1,908` group ops), free scratch and closing ctrl (`100,000`) | 75,822,096 |
| stage bookkeeping (`424fd2e1` exact) | 1,000 |
| **row C** | **35,750,228,858** |

One bit-0 squaring step (`151,530,994` ops; `174 * 151,530,994 + 45 * 153,469,522 = 33,272,521,446`):

| part of one squaring step (bit 0, `7 \| [7] \| 6`) | operations |
| --- | ---: |
| `BOT6` fused pass on `O1` (`15,264` blocks at `1,670` + `954 * 6` group + `20`) | 25,496,624 |
| two `MID7` inverse passes (`119 * (137 + 64 * 1,603) + 41 + 64 * 307 + 40 = 12,244,480` each) | 24,488,960 |
| two `MID7` forward passes (`119 * (136 + 64 * 1,603) + 40 + 64 * 307 + 40 = 12,244,360` each) | 24,488,720 |
| two fused `TOP7` passes (`O1 -> O2` and `O2 -> O1`, `2,048` quartets at `11,387` + `512` = `23,321,088` each) | 46,642,176 |
| `BOT6` fused pass on `O2` (`15,264` blocks at `1,992` incl. `+1` addr update + `954 * 9` group + `20`) | 30,414,494 |
| step control | 20 |
| **one step, bit 0** | **151,530,994** |

A step with bit 1 adds `2 * 976,896 - 15,264 = 1,938,528` operations (`x_k = t_base * omega_64^(bitrev6(k))` for `k = 1..63` and `x_k B2'` for all `k = 0..63`): `151,530,994 + 1,938,528 = 153,469,522`.

One Graeffe step (`109,596,141` ops; `17 * 109,596,141 + 15,256 = 1,863,149,653`):

| part of one Graeffe step (`7 \| [7] \| 6`) | operations |
| --- | ---: |
| pruned out-of-place `TOP7` forward `E` (`4,954 * (120 + 1,152) + 3,238 * (118 + 1,147) + 8,192 * 122 + 2,048 * 8 + 512`) | 11,413,878 |
| pruned out-of-place `TOP7` forward `O` (`4,953 * (120 + 1,152) + 3,239 * (118 + 1,147) + 8,192 * 122 + 2,048 * 8 + 512`) | 11,413,871 |
| three `MID7` passes (`2 * 12,244,360` forward + `12,244,480` inverse) | 36,733,200 |
| `BOT6` fused Graeffe bottom pass (`15,264` blocks at `2,375` incl. `+1` addr update + `954 * 6` group + `20`) | 36,257,744 |
| out-of-place `TOP7` inverse storing into `g` (`12,800,512 + 976,896`) | 13,777,408 |
| step control | 40 |
| **one Graeffe step** | **109,596,141** |

Closed-form level-by-level expansion of strictly in-place `ITFT(128, 120)` (`1,316` ops) and `ITFT(128, 119) + y_119` (`1,320` ops) of section 4.3T:

| level `(M, n)` | full left DFT `3(h/2) log2(h)` | tail convert (incl. moves) | combine / pre-post (`n <= h`) | level subtotal |
| --- | ---: | ---: | ---: | ---: |
| `ITFT(128, 120)`: `(128, 120)` zero-tail | 576 | `8 * (1 + 1) = 16` | `56 * 3 = 168` | 760 |
| `(64, 56)` known-tail | 240 | `8 * 4 = 32` | `24 * 3 = 72` | 344 |
| `(32, 24)` known-tail | 96 | `8 * 4 = 32` | `8 * 3 = 24` | 152 |
| `(16, 8)` (`n = h = 8`, recurse `full(8) = 36`) | 36 | 0 | `0 + 8 * 3 = 24` | 60 |
| **total `ITFT(128, 120)`** | | | | **1,316** |
| `ITFT(128, 119)`: `(128, 119)` zero-tail | 576 | `9 * (1 + 1) = 18` | `55 * 3 = 165` | 759 |
| `(64, 55)` known-tail | 240 | `9 * 4 = 36` | `23 * 3 = 69` | 345 |
| `(32, 23)` known-tail | 96 | `9 * 4 = 36` | `7 * 3 = 21` | 153 |
| `(16, 7)` (`n < h = 8`) | 0 | 0 | `1 * 3 + 7 * 3 = 24` | 24 |
| `(8, 7)` known-tail | 12 | `1 * 4 = 4` | `3 * 3 = 9` | 25 |
| `(4, 3)` known-tail | 3 | `1 * 4 = 4` | `1 * 3 = 3` | 10 |
| `(2, 1)` (`n = h = 1`, `+1` sub for `y_119`) | 0 | 0 | `0 + 1 * 3 + 1 = 4` | 4 |
| **total `ITFT(128, 119) + y_119`** | | | | **1,320** |

### E.2 Row D = 10,416,313,186

The Euclid driver of 4.4 makes 28 outer steps, each one `hgcd` call of budget `k` on the top window and the apply of its matrix to the whole pair; E.3 lists each step; the `hgcd` charge of a call includes the fold and the two-output passes of its nodes (4.4). Row D is:

| part of row D | operations |
| --- | ---: |
| the half-gcd calls of the 28 outer steps (E.3, `hgcd` column, each with its call) | 8,028,359,706 |
| the applies of their matrices to the whole pair (E.3, `apply` column) | 2,387,602,483 |
| the classical tail from degree 206 with the quotient tests, the inversion of the leading coefficient and the normalisation of `G` | 349,351 |
| stage frame: entry, the bump arena of `1,441,792` words, the frees of the arena, the tables and the arrays of stage C | 1,646 |
| **row D** | **10,416,313,186** |

### E.3 Totals and the allocation walk of one trial

```
m = 976,562 | truncated point sets: n1 = 976,896 of N = 1,048,576 (TRC = 477 of 512 nodes) | squaring steps 219 of which with S: 45
stage C: one squaring step 168,893,024 operations (with S: 170,816,288), pass split {'a': 4, 'b': 5, 'mid': [5, 6]}
S_C = 39,693,958,128
stage D outer steps (degree n, budget k, hgcd ops, apply ops, apply plan):
  n = 976562 k = 65535 hgcd 549,784,753 apply 284,166,769 ('fix3', 16, 196608)
  n = 911027 k = 65535 hgcd 549,784,753 apply 281,502,661 ('fix3', 16, 196608)
  n = 845492 k = 65535 hgcd 549,784,753 apply 247,394,213 ('fix3', 16, 196608)
  n = 779957 k = 65535 hgcd 549,784,753 apply 244,730,165 ('fix3', 16, 196608)
  n = 714422 k = 65535 hgcd 549,784,753 apply 210,621,609 ('fix3', 16, 196608)
  n = 648887 k = 65535 hgcd 549,784,753 apply 207,957,649 ('fix3', 16, 196608)
  n = 583352 k = 65535 hgcd 549,784,753 apply 173,849,029 ('fix3', 16, 196608)
  n = 517817 k = 65535 hgcd 549,784,753 apply 171,185,133 ('fix3', 16, 196608)
  n = 452282 k = 65535 hgcd 549,784,753 apply 137,076,393 ('fix3', 16, 196608)
  n = 386747 k = 65535 hgcd 549,784,753 apply 131,931,562 ('fix1', 17, 131072)
  n = 321212 k = 65535 hgcd 549,784,753 apply 87,211,774 ('p1', 18, 262144)
  n = 255677 k = 65535 hgcd 549,784,753 apply 69,284,138 ('dir3', 16, 196608)
  n = 190142 k = 65535 hgcd 549,784,753 apply 43,427,930 ('p1', 17, 131072)
  n = 124607 k = 32767 hgcd 251,236,129 apply 33,438,838 ('dir3', 15, 98304)
  n = 91840 k = 32767 hgcd 251,236,129 apply 20,487,142 ('p1', 16, 65536)
  n = 59073 k = 16383 hgcd 114,116,169 apply 16,104,140 ('dir3', 14, 49152)
  n = 42690 k = 16383 hgcd 114,116,169 apply 9,819,926 ('p1', 15, 32768)
  n = 26307 k = 8191 hgcd 51,438,029 apply 7,729,584 ('dir3', 13, 24576)
  n = 18116 k = 8191 hgcd 51,438,029 apply 4,294,300 ('p3', 12, 12288)
  n = 9925 k = 4095 hgcd 22,942,847 apply 1,942,586 ('p3', 11, 6144)
  n = 5830 k = 2047 hgcd 10,234,751 apply 1,147,006 ('p1', 12, 4096)
  n = 3783 k = 1023 hgcd 4,510,639 apply 847,487 ('dir3', 10, 3072)
  n = 2760 k = 1023 hgcd 4,510,639 apply 494,740 ('p1', 11, 2048)
  n = 1737 k = 511 hgcd 1,952,535 apply 419,435 ('dir3', 9, 1536)
  n = 1226 k = 511 hgcd 1,952,535 apply 238,532 ('p1', 10, 1024)
  n = 715 k = 255 hgcd 820,587 apply 121,056 ('p1', 9, 512)
  n = 460 k = 127 hgcd 326,365 apply 116,462 ('p1', 9, 512)
  n = 333 k = 127 hgcd 326,365 apply 62,224 ('p1', 8, 256)
stage D: classical tail from degree 206; half-gcd operations 10,416,311,540; bump arena 1,441,792 words
S_D = 10,416,313,186
peak of the live set, stage A = 31,260,736 bytes
peak of the live set, stage B = 81,592,512 bytes
peak of the live set, stage C = 125,369,472 bytes
peak of the live set, stage D = 108,788,736 bytes
two-ended pool: blocks of more than 2^10 bytes; largest sum of the two ends after each stage (bytes): init 0, A 31,260,736, B 81,592,512, C 125,369,472, D 125,369,472; at most 9 blocks; 39 blocks examined in all
slab classes (class: peak number of live blocks): ; slab area = 0 bytes
KBF 7 TW1 1 REGF 12512 regs 256 135 wide code bytes 166592
arena = 125,386,496 bytes (two-ended pool 125,369,472 + 128, slab classes 0, stages E and later 16,896), memory = 126,184,188 bytes, log2 = 26.91096
```

The output above is that of `c6e5d126` (preserved verbatim for Stage D and the two-ended pool walk). `1ac48175` left the arena and the walk unchanged and added `16,384` bytes of code and static data (`126,200,572` bytes), and `3c3fc3b1`/`424fd2e1` lowered Stage B's peak to `62,816,512` bytes while preserving the walk from Stage C on. This entry further removes the `6,144`-word scratch from Stage B (Stage B live peak `62,619,840` bytes, freed except `g` before Stage C), keeps the `6,144`-word scratch in Stage C for `k1`'s batch inversion (preserving the Stage-C high-water mark `125,369,472` bytes, the Stage-D peak `108,788,736` bytes, and the arena `125,386,496` bytes identically), and adds `557,056` bytes (`544 KiB` >= `553,340` exact bytes) of `7 | [7] | 6` code and static constants on top of `424fd2e1`'s `735,452` bytes (section 7): total footprint `126,757,628` bytes, `log2 = 26.9174973272...`, claimed `26.91750`. Rows B and C (`390,758,255` and `35,750,228,858`) and `N_max` (`46,612,374,983`) are those of section 6 and Appendix E.1; rows D, E (`Z = 16`) and F are unchanged from `424fd2e1`.

## Appendix L: the line program `L` (this entry)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`: the program starts with `y1 = x + e1`, `y2 = x + e2` (2 additions) and holds lane `i` as `y_i` with the scale `B_i`. Every lane is held as its true value divided by a known nonzero scale: an S-box of a held lane is the true S-box output divided by the fifth power of the scale (3 multiplications), and the fifth powers are folded into the next linear layer, each output lane being held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_i = z0 + a_i z1 + b_i z2 + k_i` (2 multiplications, 3 additions per lane). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling, as in the r = 56 entries `3a1b25b6`, `9fb982e8` and `69e14209`: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P` is diagonal at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3 multiplications), `h0 = x5 + n1 h1 + n2 h2`, `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5` (`h0` from the old `h1`, `h2`): 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 171`. Every constant is a closed formula of the deployed constants, derived once, offline, by the rules of 6.2: at most `64 * (2 * 330 + 40) = 44,800` field operations (at most two inversions and 40 products per literal), charged 4 each (`179,200`), and the output of 66 literals (with `E0_0`, `OUTSCALE`) at 324 each (`21,384`): `200,584`, so the offline total is at most `137,169 + 200,584 = 337,753`, inside the declared cap `1,000,000` of 6.2.

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x008849bc678a8b58033adbecedb2aaa16af6496d6d8b66315471382503443b8a`. Our program (standard library only) builds `L` from the organizer constants file, executes it, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 200 random `W` (r = 3; also r = 0, 1, 9 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2 (`tau = W^e`, `(U, V) = Q + tau (a, b)`, `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`). An independent construction of the same form for r = 56 (the 807-operation step of `69e14209`) gives the same `OUTSCALE` at r = 3 when its round count is set to 3.

### L.3 Stage B loop and its tables

Position `k = k4 2^15 + k3 2^10 + k2 2^5 + k1` (four 5-bit digits) holds the value at `y = omega^(rev20(k))`, `s = zeta^(rev20(k))` (`zeta` of order `2^21`, `zeta^2 = omega`), `rev20(k) = rev5(k1) 2^15 + rev5(k2) 2^10 + rev5(k3) 2^5 + rev5(k4)`, so `s = A1[k1] A2[k2] A3[k3] A4[k4]` with `A1[t] = zeta^(2^15 rev5(t))`, `A2[t] = zeta^(2^10 rev5(t))`, `A3[t] = zeta^(2^5 rev5(t))`, `A4[t] = zeta^(rev5(t))`, and `STAGE_B_SCALE / s = A1'[k1] A2'[k2] A3'[k3] A4'[k4]` with `Aj'[t] = 1/Aj[t]` for `j = 1, 2, 3` and `A4'[t] = STAGE_B_SCALE / A4[t]`, where the compile-time constant `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N) = 0x0cdff49fe8c46249f285b92c7744343f5e3614f9549a63fbce794ef190a12a85` replaces `1/2` in `A4'` (zero extra operations). The eight tables (256 words) are built once per run in a fixed static area: `zeta = 5^((p-1)/2^21)` (at most 1,346 operations), `zeta^-1` (1,346), the powers `zeta^(2^j)` and their inverses (42), each table by doubling over the five bits (starting `A4'[0] = STAGE_B_SCALE` in place of `1/2`: 5 per entry, 1,280 in all), and the program constants into their immediates: charged `10,000` with the load of `c' = c + E0_0`. Loops (`k4` outermost, `k1` innermost, over `k < n' = 976,896`: `k4 < 29` complete, then `k4 = 29` with `k3 < 26`; `n' = 29 * 2^15 + 26 * 2^10`):

```
for k4:  m4 = A4[k4]; m4' = A4'[k4]                       (2 loads, 3 control)                     30 times:          5
 for k3: m3 = m4 A3[k3]; m3' = m4' A3'[k3]                 (2 loads, 2 multiplications, 3 control)  954 times:         7
  for k2: m2 = m3 A2[k2]; m2' = m3' A2'[k2]                (2 loads, 2 multiplications, 3 control)  30,528 times:      7
   for k1: s = m2 A1[k1]; t = m2' A1'[k1]                  (2 loads, 2 multiplications)             976,896 times:     360
           x = c' + s; call L; r1 = x                      (1 addition, call 2, L 171, 1 move)
           x = c' - s; call L                              (1 subtraction, call 2, L 171)
           v = (r1 - x) t; store v at position k; k += 1   (1 subtraction, 1 multiplication, 1 store, 1 index update)
           loop control                                    (3)
exit (and 10 for the bound of the last k4 iteration)                                                 2 + 10
```

Per innermost point `4 + 1 + 2 + 171 + 1 + 1 + 2 + 171 + 1 + 1 + 1 + 1 + 3 = 360`; the loop is `976,896 * 360 + 30,528 * 7 + 954 * 7 + 30 * 5 + 2 + 10 = 351,903,096` operations (unchanged from `424fd2e1`). The values `v = (L(c' + s) - L(c' - s)) * STAGE_B_SCALE / s = g_c(y) / (f_D(0) N)` are interpolated by the out-of-place `7 | [7] | 6` truncated inverse of 4.3T, returning `g_c / f_D(0)` directly in monic form (`g[m] = 1`, checked in `4` ops; section 3, 6). Registers: `28` field registers and `6` integer registers (unchanged).

### L.4 Code and static data added to the footprint

`L` once, as a subroutine shared by stages B and F: `171` instructions, `684` bytes, and its `64` constants, `2,048` bytes; the eight root tables, `8,192` bytes; the stage-B loop bodies (`160` bytes) and stage-F scan body (`80` bytes); stage E of Appendix S (`4,400` bytes): `16,384` bytes already inside `424fd2e1`'s `735,452` bytes. The `32`-byte constant `STAGE_B_SCALE` and the `257` top-7 constants (`8,256` bytes) plus the `7 | [7] | 6` code bodies are included in the `557,056` bytes added in section 7.

### L.5 Constants of `L` at r = 3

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
k13 = 0x0d3b8a827917fcedebf0d034bf1557dfefb690b5523cb6ab02ec48b528557c01
k14 = 0x3c51ef0bf66e23d3d883a88c0e0f4eb1d89b78ef0fc4a05ade70ea7ec97bcc63
k15 = 0x2a409ab0300c6ee67b12fc9104ccf1c566b75f5f0f860d249de65a3b9db2a87b
k16 = 0x3d4970a7e2c26786353bda89becc598b7042beef6bdcf07d7273bc06ac2762b1
k17 = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
k18 = 0x3cd8dc7d461075170dcead8e173c5c9d577c29e728791efca0567a1592066dcf
k19 = 0x0e334770d9a1cba5f4e9c4fcd0d147159e79d7bd6eadbcb552a81de3fae0ed39
k20 = 0x049c270cbedc284494fc4e969377218f4f2e2ed7d3c406b44cea0e0c15843b68
k21 = 0x2d1dab66e79d7bead58d8c4d2f109c05a9fb3064ed4b61e0e4e76b807cf9005c
k22 = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
k23 = 0x0657ab4543abcbf1d5f5aab1029046cc72ad6a27b791384b6a6fe27358419854
k24 = 0x3ef5006b32ec0bffe5f3f7bf0c7bd49502a051b709841e76d74ff8e123427e24
k25 = 0x3ed26539265c0e605e2d0650be5306224e46ba83d7b1016e0076dcadaf6f4c19
k26 = 0x022719e05d1494103cfd7422aba69a4dbe6165523a20092f3dd21b28c10cb519
k27 = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
k28 = 0x156214d27401407378d606df25b968bd41d967d52df3a6a903bf380400ad1d6c
k29 = 0x3714076e62afdb8214304dfba9a42918220381139891c43452af4f7bfdfee38e
k30 = 0x02b4b159801d76a2a36953aabd921ca80f48bd6af49dadee9e304a1b572dab81
k31 = 0x28574841141cbf4c4758fd5bba57d7295c67e10b0c063cf9e3c4841d9fce3809
k32 = 0x1ed57725ab23590895239b675115bb0d9271807fce557c21c1ce117c9e96ffc3
k33 = 0x20e7e686d1e4b9dfe8a38386e50a5f06737d0401a9e495e7b1be271f3c0343a5
k34 = 0x31cfeee55be79bbd06549097bdcea9c952e9016c446c9ae188f490fc9b9d7900
k35 = 0x06592ea4bd4f4210765882c48eb7f4c39354f02ffd346b6acdd09c3703727dcc
k36 = 0x2752b5397b4004eaf6c506dc7628d6c575dcb4891f711bcf7ce8f4d5f3cbaab8
k37 = 0x3387f84097496c3f8a22283650e7d70bbe879cd005c9525ef68d3688145018fc
k38 = 0x137b6ec98d09c5869a31ba5e4fd3874de96ba02db5f640e09f11e1cdaadcac09
k39 = 0x3abe7b019b99d2fb4ffe5bf2905ca150a803618c13a1a36447466d86fad47023
k40 = 0x08bdffe323e2e32f56a5e34e22c6eb00a95383a03a20a5d7baef58d4162bb3f6
k41 = 0x3e4ad51517f33d367e9aa928ec409936cfa140ece605c57f0c6f0a63067089c8
k42 = 0x0fef0d4a472316cd2f6db1afc16c31b994c52389f8ba23dc0d2587587bc6640b
k43 = 0x047ee1de5c33ae8bce3850bacf15e98e1f108449542e8069d9c100659d9a4224
k44 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k45 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k46 = 0x3421c5de1563c975760bad6279fb8f1169db5b47b9082fbb9a2c04f3aaa35aac
k47 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k48 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k49 = 0x1a4e835896b907401ad4a6b47a50b33e28de519afea4efba78a09268a17e4731
k50 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k51 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k52 = 0x27d60ff68478312cf044bc46e72157d484b4a321d26aa4fa40142958f1312b7c
k53 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k54 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k55 = 0x002ba68ad57360a5970c1d3dc72e9feb020d6b2489a822ee741e7f619332efe8
k56 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k57 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k58 = 0x1fb8b3ab07c64b98794431c62ac87406f18174e1bf69a767e2df4342236a4a77
k59 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k60 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k61 = 0x3dec0c88875b02c1cde5628d31d20897abb117626314a0a8a6cb386c4aec49b2
k62 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k63 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Listing of `L` at r = 3 (171 operations; `x` is input and output; `e1 = k0`, `e2 = k1`)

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
ADD y0, h0, k32
ADD y1, h1, k33
ADD y2, h2, k34
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k35
MUL t2, z2, k36
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k37
MUL t1, z1, k38
MUL t2, z2, k39
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k40
MUL t1, z1, k41
MUL t2, z2, k42
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k43
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k44
MUL t2, z2, k45
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k46
MUL t1, z1, k47
MUL t2, z2, k48
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k49
MUL t1, z1, k50
MUL t2, z2, k51
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k52
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k53
MUL t2, z2, k54
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k55
MUL t1, z1, k56
MUL t2, z2, k57
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k58
MUL t1, z1, k59
MUL t2, z2, k60
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k61
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k62
MUL t2, z2, k63
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (this entry)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (4.3G). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 16` rounds (the cap of `841f1d0`; `1ac48175`: 64); if `deg H > 1` after the 16th round the trial ends without output:

1. draw `a` (63, two words, 4.1.1) and test it (5): in this entry the test is the canonical-range check `a < p` (a comparison with `p` and a branch on the drawn register, charged 5), which every draw of 4.1.1 passes because its reduction is exact; nothing is rejected or redrawn and the round proceeds with the drawn `a` whatever the outcome, so every round is a round of the lemma of 9.4;
2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`;
3. `B := B - 1` (1);
4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (its top coefficient cancels; at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications;
5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a register: `H` (`d` words), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 field registers with the shift and the loop registers; no load or store inside a round beyond the draw's own, which are inside its 63):

* squaring modulo `H`: the `d (d - 1)/2` cross products, accumulated per slot (`d (d - 1)/2 - (2 d - 3)` additions), doubled (`2 d - 3`), the `d` squares and their `d - 2` additions to the cross sums of even slots, and the reduction of the `d - 1` top coefficients (`2 d` each): `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control;
* multiplication by `X + a` modulo `H`: `4 d` (per coefficient one product with the top coefficient, one subtraction, one product by `a`, one addition);
* gcd: at most `2 d - 1` eliminations (each lowers the sum of the two degrees), `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`.

`R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 16 rounds at `d = 16`: `16 * 196,915 + 1,000 + 200 = 3,151,840` (`1ac48175`, 64 rounds: `12,603,760`). The cap is a loop-bound immediate: changing it from 64 to 16 adds no instruction and no live storage (L.4, section 7). The procedure was executed with this counter on random products of distinct linear factors of degree 2 to 16 over `F_p` (175 rounds): every run isolated a true root, and the largest charge of a round at degree 16 was `195,817 <= R(16)`. The isolation bound of 9.4 applies to this procedure (the rule of step 5 separates a pair whenever its two characters are nonzero and different).
