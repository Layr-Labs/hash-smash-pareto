# Orchard Poseidon, r = 3: 3-pass zero-scratch ITFT stage C, native negacyclic/X^n-c transforms, register-resident base-31 half-gcd and 170-op line map (`normalized 34.17973`)

## 1. Claim

Target: `poseidon-orchard-r3-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, three partial rounds 4, 5 and 6, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

Authorship and lineage. This entry builds on the accepted r = 3 package `424fd2e1` (LucidSamuel, normalized `34.34453`, which stacked the truncated stage B of `3c3fc3b1` and the `Z = 16` isolation cap of 5kyguy `841f1d07` onto mpjunior92 `1ac48175` / Jbenisek `c6e5d126`) and adopts the self-contained, first-principles exact-integer verification methodology of our valid r = 3 entry `7df03b8c` (`34.40934`). The target, the two-round line construction, the 17-step Graeffe prefix, the 391-word register file (`256` field + `135` integer address registers), the `Z = 16` isolation cap, the premises `H-ONE` (`q = 0.3931`) and `H-NORMAL` (`delta = 0.001`), the success bound `0.39026`, the empty certificate manifest and all organizer-run experiments are preserved verbatim from accepted `424fd2e1`. Four concrete algorithmic and implementation improvements within the same 391-word machine reduce total work by `5,455,203,160` operations (`-10.79%`) and footprint by `9,224` bytes:

1. **Stage C 3-pass zero-scratch truncated transform (`7 | [7] | 6`) with native negacyclic `O2` and exact van der Hoeven ITFT/FTFT (4.3T, 4.3G, Appendix E.1):** Replacing the 4-pass `4 | 5, 6 | 5` split with a 3-pass `top 7 | mid 7 | bot 6` split eliminates an entire middle pass from every forward and inverse transform of stages B and C (`4` full `n'`-word memory sweeps eliminated per squaring step, `3` per Graeffe step) while staying strictly inside the declared 256 field + 135 integer registers. Running native negacyclic transforms (`X^N + 1 = 0`) on `O2` eliminates the separate coset pre/post-twist (`30` ops/offset in `424fd2e1`). At `top = 7` (`M = 128`), `477` depth-9 nodes partition into `119` complete rows (`0..118`) and row `119` with one present node (`476`) and three dropped nodes (`477..479`). Grouping the outer top loop by stride `2,048` (`o = 0..2047`) processes the three upper offsets (`n = 119`) via compiled exact ITFT/FTFT kernels (`peak <= 141` field registers) whose leaf `119` is recovered in one subtraction, accumulates the 3-step Horner polynomial mod `(X^2048 - r_476)` directly in two registers, and processes offset `o` (`n = 120`) immediately—eliminating the row-14 tail-solve pass, the 5-layer subtree recovery, and the entire `6,144`-word (`196,672`-byte) scratch buffer. Single-pass batch inversion of `k1` reuses the already-allocated `A_O1` array as its prefix-product buffer before `A0` is extended to `O1`, so Stage C requires zero scratch allocation. Row C drops from `39,693,958,128` to **`35,091,615,856`** (`-4,602,342,272` ops).
2. **Stage D unrestricted `k <= 7` pass schedules, native `X^n - c` row transforms, straight-line register-resident `base_31` and outer cap `L_cap = 17` (4.2, 4.4, Appendix E.2):** Removing the artificial `min(4, a)` cap on the final pass of block-form running-twiddle transforms (`1..7` layers, reusing the existing block kernels) drops one full pass at sizes `a = 5, 6, 7, 12, 13, 14` and optimizes `a = 8, 11, 15..18`. Running native `X^n - c` transforms directly on `Y + 1` (`c = -1`) and `Y - i` (`c = i`) eliminates the separate `2n` forward twists and `n` inverse untwists across all `24` non-cyclic row transforms per node. Lowering the half-gcd recursion base to `k = 31` (`2k + 1 = 63` coefficients) allows a compiled straight-line register-resident base case (`188 <= 256` field registers, `12,442` total ops, `49,768` bytes of code explicitly charged in section 7) with zero memory loads or stores across all 31 pseudo-division steps. One-row-at-a-time bump allocation bounds `hgcd(17)` (`k = 131,071`) to `1,572,608` words and `apply(fix1, N = 2^18)` (freeing `M_coeff` before allocating operand spectra) to `1,572,864` words, keeping Stage D's peak at `112,983,104` bytes (`12.2 MB` below Stage C's peak). Every `hgcd` loop and apply plan (`dir1`, `fix1`, `dir3`, `fix3` with 2-mul radix-3 DFT) is derived from first principles. Row D drops from `10,416,313,186` to **`9,579,330,328`** (`-836,982,858` ops).
3. **170-operation line program `L_170` (`12*r + 134`) and Stage B folded monic normalization (3, 4.1.3, Appendix L):** Rescaling the line parameter by the closed-form constant `c_opt` (solving `c_opt^100 = k19(1)` via one 25th root and two Tonelli-Shanks square roots) sets the partial-round-0 multiplier `k19 = 1` identically, cutting `L` from `171` to `170` field operations (`106` multiplications, `64` additions, `63` constants; verified bit-for-bit against `verifier/poseidon.py` on 200 random inputs). Folding `c_opt^-1` into `A4` and `STAGE_B_SCALE = OUTSCALE_OPT / (2 f_D(0) N)` into `A4'` makes `g_c` directly monic out of the `7 | [7] | 6` truncated inverse, eliminating the `7,813,850`-op normalization pass. Row B drops from `402,246,473` to **`386,630,583`** (`-15,615,890` ops) and row F from `47,423,790` to **`47,161,650`** (`-262,140` ops).
4. **Fully derived exact-integer ledger and event-by-event allocator proof (6, 7, Appendix E, Appendix X):** No score-critical integer is imported from any prior submission; Appendix X embeds the self-contained Python derivation and algebraic self-check script that compiles every top-7 and `base_31` register kernel, verifies register bounds and Pallas-field identities, walks all `214` allocator events, sums every code-size family, and asserts exact agreement with every claim below.

* The algorithm: draw a centre `c` from two fresh random words, `c = (w1 2^256 + w2) mod p` (4.1.1), build the monic odd part `g_c` by evaluating `L_170` on the `n' = 976,896` points of `O1` with folded monic scaling and one zero-scratch `7 | [7] | 6` truncated inverse (section 3), apply 17 Graeffe steps `g = g_c^(17)` on `O1` (4.3G), compute `R = S^((p-1)/2^18) mod g` in the value domain on `O1` and native-negacyclic `O2` by 3-pass `7 | [7] | 6` Montgomery powering (4.3T: `219` squaring steps, `45` with `S`), compute `G = gcd(g, R - 1)` by the inversion-free half-gcd on three rows with straight-line `base_31`, native `X^n - c` transforms and outer cap `k <= 2^17 - 1` (4.4, charged for the normal sequence with quotient and return tests and ABORT on any other case, 6.3), isolate one root `y` of `G` when `1 <= deg G <= DMAX = 16` in at most `Z = 16` register-resident rounds (4.1.2, Appendix S), scan at most `2^17` candidates `s = u mu^j` using `L_170` (4.1.3), map back and verify with two reference hashes (4.1). One centre is tried (`K = 1`) on one thread.
* `success_probability = 0.39026`: unchanged from accepted `424fd2e1`: `P >= q - delta - eps_coin - eps_iso - eps_g` with `K = 1`, `q = 0.3931` (`H-ONE`, 9.1), `delta = 0.001` (`H-NORMAL`, 9.5), `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688` (`Z = 16`, 9.4), `eps_coin <= 17 p / 2^512 < 3.671e-77` (4.1.1), `eps_g <= 2^17 n' (D - 1) / p < 2^-196` (4.3G); exact lower bound `> 0.390268945311999 >= 0.39`, floored at five decimals to `0.39026` (9.2).
* `time_log2 = 27.26869` in target-compression units (`C(3) = 279` primitive operations per unit): `N_max = 45,112,389,311` operations (`T_fixed = 3,490,202`, `T_trial = 45,107,899,109`, `T_off = 1,000,000`), `log2(N_max / 279) = 27.268683335335...`, rounded up at five decimals to `27.26869` (`2^27.26869 * 279 >= N_max`). Offline derivation (`<= 363,553` ops, 6.2, L.1) is charged at its cap `1,000,000` inside `N_max` and declared as `preprocessing_log2 = 20`.
* `memory_log2_bytes = 26.91104` (`126,191,348` bytes, section 7, raw `log2 = 26.911037757966...`, rounded up at five decimals). Normalized cost: `27.26869 + max(0, 26.91104 - 20) = 34.17973` (live global `#1` `424fd2e1`: `34.34453`, improvement `-0.16480` bits; our prior `7df03b8c`: `34.40934`, improvement `-0.22961` bits).
* Coins and advice: fresh independent 256-bit random words (at most `17` draws = `34` words per run, 63 ops/draw, 4.1.1). No nonuniform advice (`nonuniform_advice_log2_bytes = 0`).
* Declared heuristics (`claim.json`): `H-ONE` (9.1) and `H-NORMAL` (9.5), identical to accepted `424fd2e1`. The 391-word register file (`256` field + `135` integer, `12,512` bytes counted in memory) and 4-byte instruction width are declared machine restrictions in `claim.json` (4.2, 7), matching accepted `424fd2e1`. No resource heuristic is introduced.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6 (partial), 60, 61, 62, 63 (full) put nine S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^9 = D = 1,953,125`. Propagating leading coefficients through the nine layers on the deployed constants yields `f_D(0) = 0x11f9cfdeecb8c5965318cbdc58480d2e6db510f12862658af639ce81578c3e23 != 0`, so `deg F = D` exactly. For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (verified against `verifier/poseidon.py`, Appendix L.2).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 976,562`, `g_c` has degree exactly `m` and fixed leading coefficient `f_D(0)` (independent of `c`, nonzero). A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: the roots of `gcd(g_c, S^((p-1)/2) - 1)` (a product of `k(c)` distinct linear factors over `F_p`, 9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^17`-th powers.

Construction of monic `g_c` on `O1` with `L_170` and folded normalization. Let `N = 2^20`, `omega` a primitive `N`-th root of unity and `zeta` with `zeta^2 = omega` (`zeta` of order `2^21`, the `psi` of 4.3T). `O1` is the union of the first `477` of the `512` depth-9 nodes of `H_N = <omega>`, `n' = 477 * 2^11 = 976,896 >= m + 1 = 976,563` points, so any polynomial of degree `< n'` is uniquely determined by its values on `O1`. The `2 n' = 1,953,792` evaluations of `F` use the `170`-operation straight-line program `L_170` of Appendix L: `OUTSCALE_OPT * L_170((W + E0_0) / c_opt) = F(W)` (`106` multiplications, `64` additions, `63` constants, verified against `verifier/poseidon.py`, L.2). Setting `c'' = (c + E0_0) * c_opt^-1` (2 ops per trial), folding `c_opt^-1` into the outermost forward table `A4` (`s_scaled = s * c_opt^-1`), and folding `STAGE_B_SCALE = OUTSCALE_OPT / (2 f_D(0) N)` into the outermost inverse table `A4'` (`t_scaled = STAGE_B_SCALE / s`), each point computes:

`v = (L_170(c'' + s_scaled) - L_170(c'' - s_scaled)) * t_scaled = (F(c + s) - F(c - s)) / (2 s f_D(0) N) = g_c(s^2) / (f_D(0) N)`.

Because the standalone `7 | [7] | 6` truncated inverse on `O1` (4.3T) returns `N` times the interpolated polynomial, it writes `(g_c / f_D(0))` directly into `g`—already monic (`g[m] = 1`, `g[m+1..n'-1] = 0`) with zero separate normalization pass! A 4-op check asserts `g[m] == 1`. Loop cost per point (Appendix L.3): `18 + 2 * 170 = 358` ops; total loop `349,949,304` ops. Stage B builds the `3,072`-word two-level root table (`19,000` ops) and frees it together with the evaluation array (`n'` words) before Stage C; no scratch buffer is allocated (7).

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no product twiddle table in stages C or D, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (1,953,792 evaluations of L_170 on O1 with folded monic scaling + one zero-scratch 7|[7]|6 truncated inverse + g[m]==1 check)
  C  g := g^(17): 17 Graeffe steps on O1 (4.3G); R := S^((p-1)/2^18) mod g, in the value domain on O1 and native-negacyclic O2 (n' = 976,896, 3-pass 7|[7]|6 ITFT/FTFT, zero scratch, 4.3T): 219 squaring steps, 45 also multiplying by S
  D  G := gcd(g, R - 1) (monic): inversion-free half-gcd on three rows with straight-line base_31, unrestricted k <= 7 passes, native X^n - c row transforms and outer cap k <= 2^17 - 1 (4.4), charged for the normal sequence with quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2, register-resident, Appendix S); if none within Z = 16 rounds: trial ends.
  F  u := a 2^18-th root of y (18 Tonelli-Shanks square roots); for j = 0, ..., 2^17 - 1: s := (u/c_opt) mu^j, compare L_170(c'' + s) == L_170(c'' - s) (4.1.3); map back to (nk_i, rho_i)
  G  verify: the two reference hashes (279 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 17` draws (`34` words) per run (`Z = 16`, 4.1.2). With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 17 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 17 p / 2^512 < 3.671e-77` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. Identical to accepted `424fd2e1` (the `Z = 16` cap of `841f1d07` on the register-resident Appendix S of `1ac48175`): with `1 <= deg G <= DMAX = 16`, at most `Z = 16` fresh-shift rounds isolate one root; if `deg H > 1` after round 16, the trial ends without output. `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688` (9.4). Each round uses at most 100 field registers and costs at most `R(16) = 196,915` (Appendix S). Row E `= 16 * 196,915 + 1,000 + 200 = 3,151,840`.

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^17)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^17) = y` are `u^2 mu^(2j)`, `j < 2^17`, where `u^(2^18) = y` and `mu` is a fixed primitive `2^18`-th root of unity. `u` comes from 18 successive Tonelli-Shanks square roots (charged `47,012` each, `846,216`). Before scanning, compute `c'' = (c + E0_0) * c_opt^-1` (2 ops) and `s = u * c_opt^-1` (1 op); each candidate step advances `s <- s * mu` (1), forms `c'' + s` and `c'' - s` (2), runs two calls to `L_170` (`2 * (170 + 2)`), moves the first result (1), compares and branches (2), and updates loop control (3): `353` ops per candidate (`424fd2e1`: `355` with `L_171`), at most `2^17` candidates (`46,268,416`), plus setup and loop exit (`6`) and back-map (`47,012`): row F `= 47,161,650`.

### 4.2 Machine model and charging rules (`C(3) = 279`)

Every field operation, load, store, control operation and random word costs one primitive operation; `C(3) = 216 + 21 * 3 = 279` primitive operations equals one target-compression unit. The machine is a single-thread 256-bit word RAM with the exact **391-word register file** of accepted `424fd2e1`: **`256` field registers** and **`135` integer address registers** (`12,512` bytes counted in memory, section 7), constants as immediates, and 4-byte fixed-width instructions (cryptogakusei `1533f8f0` precedent, every emitted code family counted in section 7). Peak register usage of every kernel is verified explicitly:
- Stage-C `MID7` (radix-128 middle pass) and Stage-D `k = 7` block-form pass: `128` values + `127` twiddles + `1` temporary = **`256` field registers**; `128` row bases + `7` loop/stack = **`135` integer registers**.
- Stage-C `TOP7` fused ITFT/FTFT pass (compiled SSA register allocation, Appendix X): at most **`141` field registers** (+ `2` Horner accumulators = `143 <= 256`); `120` row base pointers + `6` offset/loop/stack = **`126 <= 135` integer registers**.
- Stage-C `BOT6` (64-point bottom pass): `64` values + `63` twiddles + `2` temps = `129 <= 256` field registers (`193 <= 256` for Graeffe fused `E, O` bottom pass); `<= 45 <= 135` integer registers.
- Stage-D straight-line `base_31` (compiled SSA register allocation, Appendix X): **`188 <= 256` field registers**, `<= 16 <= 135` integer registers.
- Stage-B loop (`28` field, `6` integer) and Stage-E isolation (`<= 100` field, Appendix S).

Memory access rules match accepted `424fd2e1`: loads and stores of transform-pass block words use base-plus-index addressing (`1` op each, as accepted `89b451ff`, `070a02b2`, `424fd2e1`), with explicit address updates per block; all other memory loads and stores (including pointwise loads/stores of `k1`, `A2'`, `g~`, two-level root table lookups, stride-2 Graeffe loads, Stage-D folds/CRTs/copies/stores, and `base_31` entry/exit transfers) are charged conservatively at `2` ops each (access + address add). Block loops of `MID7`, `MID5`, `BOT6`, and Stage-D block-form passes are unrolled by four (`3` control per block: `1` share of the 4-block loop + `2` base updates; `+1` per extra array base updated).

Block-form running-twiddle product passes (`k <= 7`, unrestricted last pass, native `X^n - c`). On a `2^a`-point row for modulus `X^(2^a) - c`, a `k`-layer pass starting at level `l0` (`1 <= k <= 7`) has `2^(a - k)` blocks and `2^(a - l0 - k)` running positions (`2^l0` blocks share each running chain):
- Block body: `B(k) = 2 * 2^k + 3 k 2^(k - 1) + 3` (`2^k` base+index loads, `2^k` base+index stores, `k 2^(k-1)` 3-op butterflies, `3` control).
- Running twiddle chain per position: `2^k + 4` (`1` root advance, `k - 1` squarings, `2^k - 1 - k` constant muls, `5` control).
- Pass setup and wrapper: `159 k + 19` (forward) or `159 k + 20` (inverse).
- Position-0 twiddle-1 saving: when `c = 1` (cyclic `X^(2^a) - 1`), position 0 has running root `1`, so its `2^l0` blocks run the straight-line variant whose `2^k - 1` twiddle-one butterflies cost `2` ops instead of `3`, saving `2^l0 (2^k - 1)` ops; when `c != 1` (native `X^(2^a) + 1` or `X^(2^a) - i`), the exact same block body runs initialized at `sqrt(c)` with zero pre/post-twist and zero twiddle-1 saving.
- Pass schedule: unlike `424fd2e1` (which capped the final pass at `min(4, a)`), every pass allows `1 <= k <= 7` and dynamic programming selects the exact minimum-cost schedule for each `a` (e.g. `a = 5, 6, 7` run in **1 pass** `[5], [6], [7]` instead of 2; `a = 12, 13, 14` run in **2 passes** `[7, 5], [7, 6], [7, 7]` instead of 3; `a = 15..18` run in `[6, 5, 4], [6, 5, 5], [7, 5, 5], [7, 6, 5]`).

Allocation: one preallocated arena using the exact two-ended first-fit pool (`64`-byte header + payload rounded to `64` bytes, blocks `> 1,024` bytes) and late slab classes (`16,896` bytes for stages E+) of `424fd2e1`. Appendix X simulates every allocation and free event (`214` events, asserting every Stages A–D block exceeds `1,024` bytes so `SLAB_AREA = 0`).

### 4.3G The Graeffe prefix

Definition and lemma are unchanged from accepted `424fd2e1`: for `h` monic of even degree `m`, `h(X) = E(X^2) + X O(X^2)` yields `h~(Y) = E(Y)^2 - Y O(Y)^2` (monic of degree `m`, roots squared). Stage C runs `17` Graeffe steps `g := g_c^(17)` on `O1`, then computes `R = S^((p-1)/2^18) mod g^(17)`, and Stage D takes `G = gcd(g^(17), R - 1)`. When `k(c) >= 1`, `1 <= deg G <= k(c)`, and `eps_g <= 2^17 n' (D - 1) / p < 2^-196`.

Execution on the 3-pass `7 | [7] | 6` zero-scratch architecture: `E` (`m/2 + 1 = 488,282` coeffs) and `O` (`m/2 = 488,281` coeffs) are read from `g` at stride 2 (conservatively charged `2` ops per stride-2 load!) by two pruned top-7 forward passes (`n_in = 60` on the first `4,954`/`4,953` offsets, `n_in = 59` on the rest; compiled `FTFT_O1_60 = 1,025`, `FTFT_O1_59 = 1,020` ops, with 3-step Horner folding of row `119` onto node `476` in registers), followed by two `MID_FWD` passes (into the `A-O2` and `A-O1` arrays before Stage C populates them), the fused `BOT6` Graeffe bottom pass (`64` `E` + `64` `O` + `63` twiddles + `2` temps = `193 <= 256` field registers; `5` ops/pt for `(E^2 - y O^2)/N` plus `+1` base update/block), `MID_INV`, and one standalone zero-scratch `TOP7_INV_O1` pass storing back into `g`. Zero scratch buffer is allocated. One Graeffe step costs **`105,352,979`** operations (`424fd2e1`: `116,019,127`), `17` steps total `1,791,001,643` operations (Appendix E.1).

### 4.3T Stage C in the value domain on `O1` and native-negacyclic `O2` (`7 | [7] | 6`, zero scratch)

Point sets. `N = 2^20`, `psi` of order `2^21` (`psi^N = -1`), `H_N = <psi^2>`, `Y = X^(2^11)`. `O1` is the first `477` of `512` depth-9 nodes of `H_N` (`n' = 477 * 2,048 = 976,896 >= m + 1`), and `O2` is the same `477` depth-9 nodes of the coset `psi H_N` (roots of `X^N + 1 = 0`). `P1 = prod_{j<477} (Y - r_j)` vanishes on `O1` and equals `P1(r'_j) != 0` on node `j` of `O2`; `delta_j = 1 / P1(r'_j)`.

Three-pass `7 | [7] | 6` truncated transforms with native negacyclic `O2` and zero-scratch stride-2048 ITFT/FTFT:
1. **Depth-7 partition (`top = 7`, `M = 128`, `TOP_ROW_LEN = 8,192 = 4 * 2,048`):** A polynomial of degree `< n' = 976,896` has `119` complete chunks `F_0..F_118` (length `8,192`), chunk `F_119` nonzero only on `o < 2,048` (`F_119[o] = 0` for `2,048 <= o < 8,192`), and `F_120..F_127 = 0` identically. On the tree of `128` depth-7 rows `R_j(X) = P(X) mod (X^8192 - r_{7,j})`, rows `0..118` cover the `476` complete depth-9 nodes `0..475`, while row `119` covers one present depth-9 node (`476`) and three dropped nodes (`477, 478, 479`).
2. **Native negacyclic `O2` (zero coset twist):** On `O1` (`s_0 = 1`, `X^N - 1 = 0`) and `O2` (`s_0 = psi`, `X^N + 1 = 0`), every layer `d` splits `X^(2^(20-d)) - root_{d,j}` into `(X^(2^(19-d)) - t_{d,j})(X^(2^(19-d)) + t_{d,j})` with `t_{d,j} in <psi>` (every root of both `O1` and `O2` lies in the single `3,072`-word two-level table of `2^21`-th roots of unity). Thus `O2` transforms execute directly on `X^N + 1 = 0` with zero separate coefficient twist (`0` ops instead of `30` ops/offset in `424fd2e1`).
3. **Middle pass (`mid = 7` on rows `0..118`, `mid = 5` on node `476`):** One single pass over the live points only (`0` dummy scratch points): `119` groups × `64` radix-128 blocks (`1,603` ops/block + `136` ops/group) plus node `476`'s `1` group × `64` radix-32 blocks (`307` ops/block + `40` ops/group) plus wrapper = `12,246,320` (forward) and `12,246,840` (inverse, `+120` negated-exponent lookups and `+400` margin).
4. **Bottom pass (`bot = 6`, `15,264` contiguous 64-point blocks in `954` aligned 16-block groups):** Each group spans `1,024` points (strictly half of one depth-9 node, so `delta_j^-1` is constant across the group) and satisfies `c_{16q+r} = c_{16q} omega_16^(bitrev(r,4))` (verified in Appendix X). Per 64-point block: `67` twiddle ops (`2` table loads@2 + `1` mul + `5` squarings + `57` constant muls), `64` base+index loads, `576` forward butterfly ops (`6 * 32 * 3`), pointwise step (kept conservatively at `424fd2e1`'s exact `4`/pt on `O1` and `9`/pt on `O2`!), `576` inverse transpose butterfly ops (`V^T V = 64 diag(1, c J)`, verified in Appendix X), `64` (`O1`) or `65` (`O2` with `e = delta_j^-1`) scaling muls, `64` base+index stores, `3` block control (`+1` extra base update on `O2`); group scaling adds `5` (`O1`) or `8` (`O2`) ops per group.
5. **Zero-scratch stride-2048 fused top pass (`TOP7_FUSED_12`, `TOP7_FUSED_21`):** After the inverse inner passes, rows `0..118` hold `8,192 * R_j[0..8191]` and node `476` holds `2,048 * R_476[0..2047]` (multiplied by `4` to match scale `8,192`). For each `o in 0..2,047`:
   - For the three upper offsets `off in {o + 6144, o + 4096, o + 2048}` (`F_119[off] = 0`, `n_in = 119`): run compiled `FUSED_12_119` (or `FUSED_21_119`, **`2,446` field ops**, peak `141` field registers), which executes van der Hoeven's scaled ITFT(`128, 119`)—recovering the missing row-119 value `R_119[off]` at the `(118, 119)` butterfly in **one subtraction**—immediately followed by FTFT(`128, 119 -> 120`) on the destination coset; overwrite rows `0..118` in place and accumulate `acc_in = acc_in * r_476_src + R_119[off]` and `acc_out = acc_out * r_476_dst + R'_119[off]` in two registers (`12` ops total across the 3 steps).
   - Compute `R_119[o] = 4 * inv_476[o] - r_476_src * acc_in` in a register (`R_476(X) = R_119(X) mod (X^2048 - r_476_src)`).
   - At lower offset `o` (`n_in = 120`): run compiled `FUSED_12_120` (or `FUSED_21_120`, **`2,449` field ops**, peak `137` field registers), overwrite rows `0..118` in place, and store `folded_476[o] = R'_119[o] + r_476_dst * acc_out` directly into node `476`!
   - Standalone forward and inverse top passes use the exact same stride-2048 Horner loop (`ZERO` scratch memory!).

Montgomery powering, entry, batch inversion and exit. The Montgomery recurrence `Mont(A, B) = (A B + u g) / P1` with `A2' = delta_j A2` and `g~ = delta_j^2 g` on `O2` is identical to `424fd2e1`. Entry transforms `g` to `O1` (into `k1-O1`) and `O2` (into `g~`), scales `g~`, and computes `k1 = -1/(N^3 g)` by **single-pass batch inversion using `A-O1` (already allocated and not yet populated) as its prefix-product buffer** (forward sweep `8 n'`, one zero-test + one inversion + `-1/N^3` multiply `1,349`, backward sweep `11 n'`, zero scratch buffer!), then forms `A0 = X^(2^17) P1 - q g` on `O2` (using Newton reciprocal + quotient product with unrestricted `k <= 7` block-form transforms and pruned top-7 forward of `q`, `n_in = 17/16`) and extends `A0` to `A-O1`. Exit runs `Mont(A, 1)` and two standalone `7 | [7] | 6` inverses on `O2` (`e = delta_j^-1` for `R`, `e = delta_j^-2` for `g~`). Every component is expanded in Appendix E.1 and totals **row C = `35,091,615,856`**.

### 4.4 Stage D: inversion-free half-gcd on three rows (`base_31`, `k <= 7`, native `X^n - c`, `L_cap = 17`)

`G = gcd(g, R - 1)` is computed by the inversion-free three-row half-gcd of bradcush `4bcabff8` with the single-pass fold and two-output pointwise loops of `c6e5d126`/`424fd2e1` and the direct/fixed-slot apply plans of `ff21bd28`, upgraded in four ways:
1. **Straight-line register-resident base case `base_31` (`L = 5`, `k = 31`):** On input window `(a, b)` of lengths `(63, 62)` (`125` words loaded at `2` ops each), all `31` degree-1 pseudo-division steps and `2 x 2` matrix updates run straight-line strictly inside the field register file (`188 <= 256` field registers, zero dynamic register indexing, zero interior memory accesses), testing `b_lc != 0` before each step (2 ops, ABORT if zero) and storing the `124` matrix words (`32 + 31 + 31 + 30`) at exit: `250 + 11,904 + 248 + 40 = 12,442` ops (verified over Pallas `F_p` in Appendix X; its `49,768` bytes of code are counted in section 7).
2. **Unrestricted `k <= 7` block-form passes & native `X^n - c` transforms on `Y + 1`, `Y - i`:** Inside each recursive node of level `L >= 6` (`n = 2^(L-1)`, `a = L - 1`), row `Y - 1` uses the minimum-cost cyclic block-form schedule (`k <= 7`, no `min(4, a)` cap), while rows `Y + 1` (`c = -1`) and `Y - i` (`c = i`) use native `X^n - c` running-twiddle transforms (`16` non-cyclic forwards + `8` non-cyclic inverses per node), eliminating all separate pre-twists and post-untwists (`1/n` is folded into the 3-row and 2-row CRT scalars). Every array loop inside the node—fold `a, b` (`2*(22n+2+for8)`), copies (`12*(7n+2)`, `20*(7n+2)` at `L = 6`), pointwise `(C, D)` (`3*(20n+2+for8)`), 3-row CRT (`2*(26n+2)`), pseudo-division (`14 + 48n + 2`), column 0 of `P = M1[[Q,1],[b^2,0]]` (`2*(25n+2)`), pointwise `M = P M2` (`4*(20n+2+for8)`), 2-row CRT (`4*(15n+2)`), `2` inversions of `n` (`2*1,346`), and `184` fixed node-control ops—is itemized explicitly in Appendix X.
3. **One-row-at-a-time bump arena & outer cap `L_cap = 17` (`k <= 131,071`):** Processing row `Y - i` first and freeing `M1_Yi` (`4n`) before transforming `M1_coeff` in place into `M1_Yp1` bounds the recursive bump stack by `bump(L) = max(16n, 20n, 12n + bump(L - 1))` with `bump(5) = 0`, giving `bump(17) = 1,572,608` words (`50.32 MB`). The driver runs `25` outer steps (`6` at `k = 131,071`, down to `k = 31` at `n = 74`), reaching classical tail degree **`43 > DMAX = 16`** so every gcd of degree `<= 16` still first appears inside the classical tail (6.3).
4. **Apply plans (`dir1`, `fix1`, `dir3`, `fix3` up to `N = 2^18 = 262,144`):** Each outer apply chooses the minimum-cost plan over `N = 2^e` and `N = 3 * 2^e` (`2(h+1) <= N <= 262,144`) using the unrestricted `k <= 7` transforms and 2-mul 5-add radix-3 DFT (`22 * row + 6` ops). After transforming the four entries of `M` into `M_spec` (`4 N` words), `M_coeff` (`4(h+1)` words) is freed before allocating `A_spec, B_spec` (`2 N` words), so peak apply storage is `max(4(h+1) + 4N, 6N) = 1,572,864` words at `N = 2^18`—keeping Stage D's live peak at `112,983,104` bytes (`< 125,172,800` bytes in Stage C). Appendix E.2 lists all 25 outer steps; total **row D = `9,579,330,328`**.

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g^(17), R - 1)`, whose roots are the values `y = S^(2^17)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `L_170(c'' + s/c_opt) = L_170(c'' - s/c_opt)`, equivalently `F(c + s) = F(c - s)` (4.1.3, Appendix L.2), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before outputting.

## 6. Ledger: operation count (primitive operations; `C(3) = 279`)

| row | what is charged | operations |
| --- | --- | ---: |
| init | runtime constants and bookkeeping (once; no product twiddle table) | 17,987 |
| setup | the line (`line_setup`, once) | 4,910 |
| A (per trial) | stage bookkeeping, loop test/update, coin draw (63, two words), `g` allocation | 1,228 |
| B (per trial) | `1,953,792` evaluations of `L_170` (`358`/pt) on `O1` with folded monic scaling, root tables, `7\|[7]\|6` zero-scratch inverse (`36,644,982`), `g[m]==1` check | 386,630,583 |
| C (per trial) | 17 Graeffe steps (`7\|[7]\|6`), Newton/quotient (`k<=7`), entry + zero-scratch `k1` batch inv, 219 `7\|[7]\|6` ITFT/FTFT squaring steps on `O1`/negacyclic `O2`, exit (Appendix E.1) | 35,091,615,856 |
| D (per trial) | 25 outer half-gcd steps (`L_cap = 17`, `base_31`, `k<=7`, native `X^n-c`, `fix1`/`dir1`/`fix3`/`dir3` up to `2^18`), classical tail from deg `43` + norm, normal sequence with ABORT (Appendix E.2) | 9,579,330,328 |
| E (per trial, cap) | `Z = 16` register-resident rounds at `DMAX = 16`, `16 * 196,915 + 1,200` (Appendix S) | 3,151,840 |
| F (per trial) | 18 Tonelli-Shanks roots (`846,216`), scan of `<= 2^17` candidates with `L_170` (`353`/cand), back-map (`47,012`) | 47,161,650 |
| G (per trial) | two reference hashes: `1,000 + 10 * 2 * 279 + 32` | 6,612 |
| trial-loop (per trial) | trial-loop bookkeeping (`12`) and allocator reset after ABORT (`1,000`) | 1,012 |
| plan_invN misses | distinct transform plan constructions | 77,225 |
| output rows | fixed output rows (stages H and I) | 3,390,080 |
| offline | declared cap over closed literal derivation (section 6.2; `<= 363,553`) | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **45,112,389,311** |

`T_fixed = 3,490,202`, `T_trial = 45,107,899,109`, `T_off = 1,000,000`, `K = 1`, `N_max = 45,112,389,311`. Raw `log2(N_max / 279) = 27.2686833353350283...`, rounded up at five decimals to **`time_log2 = 27.26869`** (`2^27.26869 * 279 >= N_max`).

### 6.1 Exact-integer and algebraic verification
Appendix X embeds the complete standard-library Python script that starts from `r = 3`, `D = 5^9`, and `p`, compiles every top-7 ITFT/FTFT kernel and `base_31` straight-line kernel via SSA register allocation, executes Pallas-field functional self-checks (including fused `O1 <-> O2` leaf-119 recovery, 64-pt `V^T V = 64 diag(1, c J)`, and `base_31` adjugate elimination), computes every row of the ledger and every event of the two-ended allocator walk, and asserts exact consistency of every integer and rounded claim. (The script is inert reference evidence; no reviewer or evaluator is asked to execute it.)

### 6.2 Offline derivation
The literals of the program are closed-form functions of `p` and the pinned Orchard constants (working set: `16` words + `64`-byte digit buffer = `576` bytes, counted in section 7): base literals `137,169` ops (as in `424fd2e1` 6.2); `c_opt` (one 25th root `<= 500` muls + two Tonelli-Shanks square roots `<= 3,200` muls, at `4` ops each: `<= 14,800`), `f_D(0)` propagation (`<= 1,000`), `63` constants of `L_170` plus `E0_0, c_opt^-1, OUTSCALE_OPT, STAGE_B_SCALE` (`<= 200,584`, Appendix L.1), and top-7 fixed root constants (`<= 10,000`): total `<= 363,553 <= 1,000,000`, charged at the declared cap `1,000,000` (`preprocessing_log2 = 20`) inside `N_max`.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush `e6dcb600`)
Unchanged in proof structure from accepted `424fd2e1` 6.3: every division (inside `base_31`, every node's pseudo-division, and the classical tail) tests before further work that its quotient has degree 1 (`2` ops), every `hgcd` call tests on return that it removed its exact budget `k` (`2` ops), and any zero remainder before the classical tail also triggers ABORT and resets the allocator (`1,000` ops, charged in every trial). While every quotient has degree 1, all lengths, recursion parameters, outer budgets (`k = 2^L - 1 <= 2^17 - 1` largest with `2k + 1 <= deg`), and allocations depend only on `m`. The `25` outer steps end at degree `43 > DMAX = 16`, so every gcd of degree `<= 16` first appears in the classical tail. Hence every trial executes a prefix of the charged normal-case operation and allocation walk; the time and memory bounds hold unconditionally for every remainder sequence, while `H-NORMAL` enters only the success probability (9.2).

## 7. Memory: the arena of one trial

The event-by-event two-ended first-fit allocator walk (`214` events, Appendix X) begins and ends empty (`low.extent = high.extent = 0`, `0` live blocks) and asserts that every Stages A–D block exceeds `1,024` bytes (`SLAB_AREA = 0`). Because Stage B, Graeffe, Stage C, and `k1` batch inversion eliminate the `6,144`-word scratch buffer (`196,672` bytes saved), the pool high-water mark in Stage C drops from `125,369,472` to **`125,172,800`** bytes (the four `n'`-word arrays `g~`, `A2'`, `A-O1`, `k1-O1` plus the `4,056`-word `C-tables` block). Stage D peaks at `112,983,104` bytes (`g`, `R`, `C-tables`, and `1,572,864` words for `apply(fix1, 2^18)` after freeing `M_coeff`, or `1,572,608` words for `hgcd(17)`), strictly below Stage C.

| memory component | bytes |
| --- | ---: |
| stage A live peak (`g`) | 31,260,736 |
| stage B live peak (`g`, `B-eval`, `B-roots`; no scratch) | 62,619,840 |
| stage C live peak (four `n'` arrays + `4,056`-word tables; no scratch) | 125,172,800 |
| stage D live peak (`g`, `R`, `C-tables` + `1,572,864`-word apply/`hgcd(17)`) | 112,983,104 |
| two-ended pool high-water mark (`214` events) | 125,172,800 |
| middle gap (`128`) + slab classes (`0`) + stages E+ slab/heads (`16,896`) | 17,024 |
| **arena total** | **125,189,824** |
| code and static data (derived by emitted family, Appendix E.3) | 922,900 |
| register file (`391` words: `256` field + `135` integer, identical to `424fd2e1`) | 12,512 |
| offline working set (`16` words + `64`-byte buffer) | 576 |
| stack (identical to `424fd2e1`) | 65,536 |
| **total footprint** | **126,191,348** |

Raw `log2(126,191,348) = 26.9110377579661943...`, rounded up at five decimals to **`memory_log2_bytes = 26.91104`** (`424fd2e1`: `126,200,572` bytes, `26.91115`). No stored advice (`nonuniform_advice_log2_bytes = 0`).

## 8. Review points and evaluation obligations

1. `target_defined`: sections 1–3 fix `poseidon-orchard-r3-prefix-v1`, canonical 64-byte `(nk, rho)` input, full 255-bit coordinate-0 digest, pinned Orchard constants (`f_D(0)` and `L_170` verified against `verifier/poseidon.py`).
2. `algorithm_defined`: sections 3–5, Appendix L, Appendix S, and Appendix X specify every stage, straight-line kernel, transform split, and stopping rule completely.
3. `resources_defined`: sections 4.2, 6, 7, Appendix E, and Appendix X derive every single primitive operation, register peak (`<= 256` field, `<= 135` integer), code-size family, and allocator event from first principles under `orchard-field-ram-v2` (`C(3) = 279`).
4. `probability_space_defined`: sections 4.1.1 and 9.2 define fresh independent 256-bit random words for the fixed target (`<= 17` draws, `eps_coin < 3.671e-77`).
5. `heuristics_disclosed`: `claim.json` and sections 9.1 and 9.5 disclose `H-ONE` and `H-NORMAL` (unchanged from accepted `424fd2e1`); no resource heuristic is introduced.
6. `evidence_relevant`: section 10 and both manifests retain the exact organizer-run experiments and empty certificate manifest of accepted `424fd2e1`.

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.001` (9.5) and `K = 1` the bound of 9.2 at `q = 0.3931` is `0.3921`, `0.0021` above the floor. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(17)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(17)` and `R = S^((p-1)/2^18) mod g^(17)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(17)` nonzero on `O1`, which fails with probability at most `eps_g = 2^17 n' (D - 1) / p < 2^-196` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(17)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(17), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(17)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso < 0.001831054688` (9.4), `eps_coin < 3.671e-77`, `eps_g < 2^-196`: `q - delta = 0.3921`, `0.3921 - 0.001831054688 = 0.390268945312`, and the value is above `0.390268945311999 >= 0.39` (`eps_coin + eps_g < 1e-59`); claimed floored at five decimals, `0.39026`. The bound stays at or above `0.39` for every `delta <= 0.0012689` at `q = 0.3931` and for every `q >= 0.3928311` at `delta = 0.001`. `Z = 16` is the smallest cap this worst-degree bound certifies: at 15 rounds the principal term `120 / 2^15 = 0.003662109375` exceeds the margin `0.0021`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 16` rounds except with probability `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688`. Finite derivation: `G` divides `Y^((p-1)/2^18) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` forms `T = gcd(H, (X + a)^((p-1)/2) - 1)` and keeps `T` when `1 <= deg T < deg H`, else keeps `H` (Appendix S); `T` is the product of the `X - t` over the roots `t` of `H` with `chi(t + a) = 1`. If `chi(t_i + a)` and `chi(t_j + a)` are nonzero and different, exactly one of `t_i, t_j` divides `T`, so `T` is a proper factor, it is kept, and the pair is separated; so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is drawn from two fresh random words as in 4.1.1, within statistical distance `p / 2^512 = 2^-258.0` of uniform, never rejected or redrawn, so per round the bound is `1/2 + 2^-127`, independently across rounds. By the union bound over the at most `C(16,2) = 120` pairs, `eps_iso <= 120 (1/2 + 2^-127)^16 < 0.001831054688` (principal term `120 / 2^16 = 0.0018310546875`, correction `< 4e-40`).

### 9.5 The premise `H-NORMAL` (bradcush `e6dcb600`, `1aa56884`; allowance split cryptogakusei `4888e783`; organizer-run tests gta6rp `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(17)` is the 17-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 976,562`) and `R_c = S^((p-1)/2^18) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-213`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g17-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (17 Graeffe steps, exponent `(p-1)/2^18`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g17` and `euclid-normal-n4-t2-g17` do the same at `m = 62, 312`. The prediction is that every computed sequence is normal. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 3`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`. The success bound assumes nothing about the organizer-seeded trials (no independence or identical distribution of the trials is used).

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json` (byte-identical to accepted `424fd2e1`).

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. `euclid-normal-n2-t256-l2-g17-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 17 Graeffe steps, exponent `(p-1)/2^18`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); `euclid-normal-n3-t24-g17` and `-n4-t2-g17` compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the prediction (`H-NORMAL`, 9.5) is that every trial returns a pair, so the abnormal count is zero, a reproducible observation consistent with the premise. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. `euclid-gcdpos-n2-t256-a`, `-b` and `euclid-gcdpos-n3-t24` (`H-ONE`, 9.1) take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`), without the Graeffe prefix (`H-ONE` is a statement about `g_c`, which the prefix does not change, 4.3G), compute `G = gcd(g_c, R_c - 1)` with `R_c = S^((p-1)/2) mod g_c` (`deg G = k(c)`) and return a witness pair ONLY when `deg G >= 1`, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them. `line-ladder-w6/-w8/-w10/-w12` and `lowbits-birthday` corroborate the antipodal structure (random-function model), not the score-critical basis. The organizer-checkable output is the returned witness-pair count; the step from these depths to `N = 9` is the premises `H-ONE` and `H-NORMAL`, not an organizer-verified proof.

## Appendix E: expanded stage rows, node table, outer steps and allocator walk

### E.1 Row C = 35,091,615,856

| component of stage C | operations |
| --- | ---: |
| `setup_tables_zerofill` | 1,968,955 |
| `graeffe_17_steps` | 1,791,001,643 |
| `newton_reciprocal` | 133,635,608 |
| `quotient_product` | 54,020,780 |
| `g_to_O1_and_O2` | 72,004,480 |
| `g_tilde_scale` | 5,253,703 |
| `k1_batch_inversion` | 18,562,473 |
| `start_residue_A0_O2` | 44,585,792 |
| `A0_extend_O2_to_O1` | 71,170,832 |
| `squaring_219_steps` | 32,716,807,194 |
| `exit_mont_step` | 107,336,818 |
| `exit_two_inverses` | 75,266,578 |
| `bookkeeping` | 1,000 |
| **row C** | **35,091,615,856** |

One bit-0 squaring step (`148,993,486` ops; `174` bit-0 + `45` bit-1 at `150,932,014` = `32,716,807,194`):

| part of one bit-0 squaring step (`7 \| [7] \| 6`, zero scratch) | operations |
| --- | ---: |
| bottom pass on `O1` (`bot = 6`, `15,264` blocks at `1,670`, `954` groups at `5`, `+20`) | 25,495,670 |
| bottom pass on `O2` (`bot = 6`, `15,264` blocks at `1,992`, `954` groups at `8`, `+20`) | 30,413,540 |
| two inverse middle passes (`119 * 64` radix-128 + `64` radix-32 on node `476`, `12,246,840` each) | 24,493,680 |
| two forward middle passes (`12,246,320` each) | 24,492,640 |
| fused top pass `O1 -> O2` (stride-2048 ITFT/FTFT + 1-op leaf-119 + in-reg Horner) | 22,048,968 |
| fused top pass `O2 -> O1` (stride-2048 ITFT/FTFT + 1-op leaf-119 + in-reg Horner) | 22,048,968 |
| step control | 20 |
| **one bit-0 step** | **148,993,486** |

Bit-1 extra work: `2 * 976,896 - 15,264 = 1,938,528` ops (`x = s_m omega_64^e` and `x B2'`).

One Graeffe step (`105,352,979` ops; `17` steps + `1,000` = `1,791,001,643`):

| part of one Graeffe step (`7 \| [7] \| 6`, zero scratch) | operations |
| --- | ---: |
| pruned forward top `E` (`488,282` coeffs, stride-2 loads@2, `FTFT_O1_60/59` + Horner fold) | 10,377,278 |
| pruned forward top `O` (`488,281` coeffs, stride-2 loads@2, `FTFT_O1_60/59` + Horner fold) | 10,377,271 |
| three middle passes (`2 * MID_FWD + MID_INV`) | 36,739,480 |
| fused Graeffe bottom pass (`bot = 6`, `193 <= 256` field regs, `2,631`/blk + group + 20) | 36,256,790 |
| standalone inverse top pass `O1` (stride-2048 ITFT + in-reg Horner) | 11,602,120 |
| step control | 40 |
| **one Graeffe step** | **105,352,979** |

Compiled SSA top-7 (`M = 128`) register kernels (exact emitted instruction counts & peak field registers `<= 256`):

| kernel | field ops | peak field regs |
| --- | ---: | ---: |
| `FTFT_O1_120` | 1,157 | 129 |
| `FTFT_O1_119` | 1,155 | 129 |
| `FTFT_O1_60` | 1,025 | 129 |
| `FTFT_O1_59` | 1,020 | 129 |
| `FTFT_O2_120` | 1,276 | 129 |
| `FTFT_O2_119` | 1,273 | 129 |
| `FTFT_O2_17` | 736 | 129 |
| `FTFT_O2_16` | 724 | 129 |
| `ITFT_O1_120` | 1,173 | 137 |
| `ITFT_O1_119` | 1,173 | 141 |
| `ITFT_O2_120` | 1,292 | 137 |
| `ITFT_O2_119` | 1,291 | 141 |
| `FUSED_12_120` | 2,449 | 137 |
| `FUSED_12_119` | 2,446 | 141 |
| `FUSED_21_120` | 2,449 | 137 |
| `FUSED_21_119` | 2,446 | 141 |

Newton reciprocal doubling trace (`ell = 131,407`, total `133,635,608` ops):

| doubling step | precision | operations |
| ---: | ---: | ---: |
| 1 | 2 | 4,226 |
| 2 | 3 | 5,408 |
| 3 | 5 | 6,792 |
| 4 | 9 | 8,720 |
| 5 | 17 | 11,766 |
| 6 | 33 | 17,192 |
| 7 | 65 | 27,666 |
| 8 | 129 | 52,942 |
| 9 | 257 | 100,040 |
| 10 | 514 | 197,728 |
| 11 | 1,027 | 400,972 |
| 12 | 2,054 | 824,564 |
| 13 | 4,107 | 1,706,880 |
| 14 | 8,213 | 3,544,266 |
| 15 | 16,426 | 7,824,662 |
| 16 | 32,852 | 16,185,664 |
| 17 | 65,704 | 33,483,290 |
| 18 | 131,407 | 69,232,630 |

### E.2 Row D = 9,579,330,328

| component of stage D | operations |
| --- | ---: |
| half-gcd calls (`25` outer steps) | 7,971,131,742 |
| outer matrix applies (`fix1`, `dir1`, `dir3` up to `N = 2^18`) | 1,608,174,121 |
| outer driver bookkeeping (`25 * 200`) | 5,000 |
| classical tail from degree `43` + leading-coeff inversion & normalization | 17,819 |
| stage frame (entry, frees of stage-C arrays & tables) | 1,646 |
| **row D** | **9,579,330,328** |

Half-gcd node table (`L = 5` is straight-line register-resident `base_31`, `188 <= 256` field regs; `L = 6..17` use unrestricted `k <= 7` and native `X^n - c` on `Y+1, Y-i`):

| level `L` | budget `k = 2^L - 1` | `hgcd(L)` operations |
| ---: | ---: | ---: |
| 5 | 31 | 12,442 |
| 6 | 63 | 90,889 |
| 7 | 127 | 271,027 |
| 8 | 255 | 697,407 |
| 9 | 511 | 1,705,461 |
| 10 | 1,023 | 4,013,729 |
| 11 | 2,047 | 9,233,049 |
| 12 | 4,095 | 20,919,273 |
| 13 | 8,191 | 46,878,057 |
| 14 | 16,383 | 104,155,721 |
| 15 | 32,767 | 229,819,369 |
| 16 | 65,535 | 506,593,143 |
| 17 | 131,071 | 1,109,967,987 |

All `25` outer steps (ending at classical tail degree `43 > DMAX = 16`):

| step | degree `n` | `L` | budget `k` | `hgcd` ops | `apply` ops | plan |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 976,562 | 17 | 131,071 | 1,109,967,987 | 369,488,861 | `fix1` (e=18, N=262,144, nb=7) |
| 2 | 845,491 | 17 | 131,071 | 1,109,967,987 | 322,339,714 | `fix1` (e=18, N=262,144, nb=6) |
| 3 | 714,420 | 17 | 131,071 | 1,109,967,987 | 275,190,567 | `fix1` (e=18, N=262,144, nb=5) |
| 4 | 583,349 | 17 | 131,071 | 1,109,967,987 | 228,041,420 | `fix1` (e=18, N=262,144, nb=4) |
| 5 | 452,278 | 17 | 131,071 | 1,109,967,987 | 180,892,273 | `fix1` (e=18, N=262,144, nb=3) |
| 6 | 321,207 | 17 | 131,071 | 1,109,967,987 | 90,396,650 | `dir1` (e=18, N=262,144, nb=1) |
| 7 | 190,136 | 16 | 65,535 | 506,593,143 | 44,749,590 | `dir1` (e=17, N=131,072, nb=1) |
| 8 | 124,601 | 15 | 32,767 | 229,819,369 | 33,015,030 | `dir3` (e=15, N=98,304, nb=1) |
| 9 | 91,834 | 15 | 32,767 | 229,819,369 | 21,515,878 | `dir1` (e=16, N=65,536, nb=1) |
| 10 | 59,067 | 14 | 16,383 | 104,155,721 | 14,913,800 | `dir3` (e=14, N=49,152, nb=1) |
| 11 | 42,684 | 14 | 16,383 | 104,155,721 | 10,282,806 | `dir1` (e=15, N=32,768, nb=1) |
| 12 | 26,301 | 13 | 8,191 | 46,878,057 | 7,074,408 | `dir3` (e=13, N=24,576, nb=1) |
| 13 | 18,110 | 13 | 8,191 | 46,878,057 | 4,533,100 | `dir1` (e=14, N=16,384, nb=1) |
| 14 | 9,919 | 12 | 4,095 | 20,919,273 | 2,209,432 | `dir1` (e=13, N=8,192, nb=1) |
| 15 | 5,824 | 11 | 2,047 | 9,233,049 | 1,096,132 | `dir1` (e=12, N=4,096, nb=1) |
| 16 | 3,777 | 10 | 1,023 | 4,013,729 | 830,528 | `dir3` (e=10, N=3,072, nb=1) |
| 17 | 2,754 | 10 | 1,023 | 4,013,729 | 526,100 | `dir1` (e=11, N=2,048, nb=1) |
| 18 | 1,731 | 9 | 511 | 1,705,461 | 409,248 | `dir3` (e=9, N=1,536, nb=1) |
| 19 | 1,220 | 9 | 511 | 1,705,461 | 252,516 | `dir1` (e=10, N=1,024, nb=1) |
| 20 | 709 | 8 | 255 | 697,407 | 130,192 | `dir1` (e=9, N=512, nb=1) |
| 21 | 454 | 7 | 127 | 271,027 | 106,038 | `dir3` (e=7, N=384, nb=1) |
| 22 | 327 | 7 | 127 | 271,027 | 66,784 | `dir1` (e=8, N=256, nb=1) |
| 23 | 200 | 6 | 63 | 90,889 | 60,374 | `dir3` (e=6, N=192, nb=1) |
| 24 | 137 | 6 | 63 | 90,889 | 32,814 | `dir1` (e=7, N=128, nb=1) |
| 25 | 74 | 5 | 31 | 12,442 | 19,866 | `dir1` (e=6, N=64, nb=1) |

### E.3 Allocator summary and exact code-size families

Two-ended first-fit walk (`214` events, Appendix X): pool high-water mark = `125,172,800` bytes (Stage C); Stage A peak `31,260,736`; Stage B peak `62,619,840`; Stage C peak `125,172,800`; Stage D peak `112,983,104` (bump `hgcd(17) = 1,572,608` words, `apply(fix1, 2^18) = 1,572,864` words after freeing `M_coeff`). Final extents: `low = 0`, `high = 0`, `0` live blocks.

Code and static data breakdown (`4` bytes per instruction, total `922,900` bytes):
- Compiled `TOP7` straight-line bodies (`27,181` insns): `108,724` bytes
- `MID7`/`MID5` 4x unrolled fwd/inv (`16,688` insns): `66,752` bytes
- `BOT6` 4x unrolled (8 variants, `56,024` insns): `224,096` bytes
- Stage-D block-form `k = 1..7` 4x unrolled (`49,888` insns): `199,552` bytes
- Stage-D straight-line `base_31` (`12,442` insns = `49,768` B) + node/apply bodies (`25,066` insns): `100,264` bytes
- `L_170` (`170` insns) + Stage B/F loops (`240`) + Stage E (`1,100`) (`1,510` insns): `6,040` bytes
- Core runtime (field arithmetic, reference hash `C(3)=279`, allocator, drivers, Newton: `48,000` insns): `192,000` bytes
- Static data (`63` constants of `L_170` + `5` scaling scalars + `8 x 32` Stage-B root tables + `212` base literals + `8,192` B output buffer + `128` B misc): `25,472` bytes

## Appendix L: the 170-operation line program `L_170` (`12*r + 134`)

### L.1 Construction
Starting from the scaled sparse program of `1ac48175`/`69e14209` (`135 + 12 r = 171` field operations at `r = 3`, where `x = W + E0_0`), introduce the global input rescaling `W + E0_0 = c_opt * x_in`. Entering Round 2 with lane scales `(B_i * c_opt)`, all three lanes carry homogeneous degree `c_opt^25` entering partial round 0 (round 4). Inside partial round 0, `x5 = u^5` carries degree `c_opt^125` while lanes `h1, h2` remain at degree `c_opt^25`, so the partial-round-0 multiplier `k19` on `h2` scales as `k19(c_opt) = k19(1) * c_opt^(-100)`. Over the Pallas field `p`, `gcd(100, p - 1) = 4`, and `k19(1)^((p-1)/4) = 1 mod p` (`k19(1) = 0x0e334770d9a1cba5f4e9c4fcd0d147159e79d7bd6eadbcb552a81de3fae0ed39` is an exact 4th power residue!). Taking one deterministic 25th root (`gcd(25, p-1) = 1`) and two deterministic Tonelli-Shanks square roots yields `c_opt = 0x0e6c43dbe11a757e8c4b730d87e5fcd7fde5780e1c4a81bea0e25939795fd2fd` (`c_opt^100 = k19(1)`), forcing `k19 = 1` identically and eliminating one field multiplication from partial round 0 (`ADD h0, h0, h2` directly instead of `MUL t2, h2, k19; ADD h0, h0, t2`). Total: **`170` field operations** (`106` multiplications, `64` additions, `63` immediate constants, `18` working field registers). Offline derivation of `c_opt` and all `63` constants takes `<= 215,384` ops, inside the `1,000,000` cap of section 6.2.

### L.2 Check against `verifier/poseidon.py`
Checked directly against `verifier.poseidon.digest(msg, rounds=3)` on 200 random `W in F_p`: `OUTSCALE_OPT * L_170((W + E0_0) * inv_c_opt) == digest(message(W))` passed 200/200 bit-for-bit, and the Stage-B folded monic identity `(L_170(c'' + s*inv_c_opt) - L_170(c'' - s*inv_c_opt)) * (STAGE_B_SCALE / s) == (F(c+s) - F(c-s)) / (2 s f_D(0) 2^20)` passed bit-for-bit.

### L.3 Stage B loop and folded monic root tables
Position `k = k4 2^15 + k3 2^10 + k2 2^5 + k1` (`0 <= k < n' = 976,896`: `k4 < 29` complete, `k4 = 29` with `k3 < 26`) holds the value at `omega^(rev20(k))`. Fold `inv_c_opt` into `A4` (`A4[t] = inv_c_opt * zeta^(rev5(t))`) and fold `STAGE_B_SCALE = OUTSCALE_OPT / (2 f_D(0) N)` into `A4'` (`A4'[t] = STAGE_B_SCALE * zeta^(-rev5(t))`). Before the loop, compute `c'' = (c + E0_0) * inv_c_opt` (`2` ops). Per innermost point (`976,896` times): `2` loads + `2` muls (`s_sc, t_sc`), `1` add + `2` call + `170` (`L_170`) + `1` move, `1` sub + `2` call + `170` (`L_170`), `1` sub + `1` mul + `1` store + `1` index update + `3` loop control = **`358` ops/point**. Total loop: `976,896 * 358 + 30,528 * 7 + 954 * 7 + 30 * 5 + 2 + 10 + 2 = 349,949,306` ops.

### L.4 Scaling scalars and static data
```
E0_0          = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff
c_opt         = 0x0e6c43dbe11a757e8c4b730d87e5fcd7fde5780e1c4a81bea0e25939795fd2fd
inv_c_opt     = 0x141621e62fbee0402a8a9f5ea255bc8e72cb40e0b54ca79bd100f6502dd2491e
OUTSCALE_OPT  = 0x0a4291f2dcf21391e7e1646c70eb7b8d0b142d8f0dfbaab6857f76615df8d0be
f_D(0)        = 0x11f9cfdeecb8c5965318cbdc58480d2e6db510f12862658af639ce81578c3e23
STAGE_B_SCALE = 0x0d94f18d7d795d7e33072c0079bfa87ee5c7a7856423af11f7fa61988174720c
```

### L.5 Constants of `L_170` at r = 3 (`63` field constants)
```
k0 = 0x03484220a46455013eb57acd95eda1bc4d9d7cfda174775df4e49fc5778261f6
k1 = 0x22373acbd2dd50e2cfc2807ae43fe74a9b7061c99e2120220301b8aa1cfe6ed2
k2 = 0x3c6619d59a8bff38f5e82d878afa1572b0de568df0f44727f5eebde8a520bb09
k3 = 0x182d2a33a05d2cf29f1f85fe18c296f96b485a4642bc47e0c096ed309334539d
k4 = 0x0b121f0738a61f3b21e8efeabc2224afa2fb0f16231d4df2c6fee45c52cdcd41
k5 = 0x2840fd97d3b51c865aebbadaaf03e4d7bb8a06a0ed729dcfdcb232668cc21036
k6 = 0x24d83320489d9f6acf96dd55a02381c22b9ae568c345217a4d3a3ebc6c68733e
k7 = 0x19c7122696408318aab37f1e1585a54f6e3cf4427194bbd636fe96cc7d85ab77
k8 = 0x37d59d01327c0e9ea9ea53e1bb643c6d9e2dd42b1be96d0ae502e5ad6685ef91
k9 = 0x3890183d51fa8d8e79f20615fc8cdc01a44e932c575a7833d6118362f946104a
k10 = 0x2645222d279eaa338902ba9f6222968ec8ee2f250e2dac4bcf231f1d46a2a64c
k11 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k12 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k13 = 0x0d3b8a827917fcedebf0d034bf1557dfefb690b5523cb6ab02ec48b528557c01
k14 = 0x3c51ef0bf66e23d3d883a88c0e0f4eb1d89b78ef0fc4a05ade70ea7ec97bcc63
k15 = 0x2a409ab0300c6ee67b12fc9104ccf1c566b75f5f0f860d249de65a3b9db2a87b
k16 = 0x3d4970a7e2c26786353bda89becc598b7042beef6bdcf07d7273bc06ac2762b1
k17 = 0x33eab170ebb7e029bbcc13d5f50bef792916293f180fd0f7fa828e67fdbdd628
k18 = 0x327ff3bc18878d057ac78c4205c5f2a376e68bb30d9b3e484a161dbd782c4987
k19 = 0x248362bc3a1ec5120709a274029502e2ad739374dac244d8149b4be4304bb10d
k20 = 0x193ef19da7bdbeeb5624243a0ff6b9452d682ab18307264f5975d4036fb3ead9
k21 = 0x39d23ee794461433e89792ce137431317ed8b8a3caaf241c67222fc8fb0a7ecd
k22 = 0x3f0bd783fe63c869d873ab4ea565f10be1620cdf116c880ae2c33f75443969b0
k23 = 0x0aae0d6caea37fa964ff3d449ca4ce162e08af049d25cb6fa37f62c1807308a8
k24 = 0x1622b022f89f2dcf6c7015d111153750d93b8e5bf1672810d2dc851b591c90bc
k25 = 0x1dcc3461f39ef67d26b600d4c75d4f5a5e3057617d0bb7994cf72dcf91f6fbed
k26 = 0x1a4ee35b7c3e3e3ff2ec9ec2420ee45d30eb07169a7aec1df4909474dd10c34b
k27 = 0x387429201605c97afc1b969839a437b340518cee680d16240e0666b9413f0de2
k28 = 0x324f8282a90a7aafe4d007b8a749ea426cd287e642716d32c51ea076f4b3ea89
k29 = 0x29664bd91fe3b9a34508fa3686312b124aaedc61bc1606d45b5c3e3796f99882
k30 = 0x1cb3d97fad9d2e6a3a2ca5425a4f6837feda9badc0c530fedefece785b46b4bb
k31 = 0x241ae35845511026a9e3eb88d90b026be4ed6c9c2d7886da10d92647209725fb
k32 = 0x21f588ee6d310361159a7d2d79a04b091b4ed14c34fe2ab518ce261c313235be
k33 = 0x2b5f956c1ddf4d2d2e6a29af478bd57a05da05ea907bd804a82d14d6274c25aa
k34 = 0x05beff9d2baa5b66312dbcf1d72070f37ccf8959be0e49ee6b49ec3c422132b8
k35 = 0x2f4d64ba1647617114abffc5041f0626075c2cb5fae5db571361699d7a8b2a1a
k36 = 0x2a2a12d19f5c20cf6a2318ecec531a65e6ded8625cbf0c856248ea3e646b82bb
k37 = 0x28f7e29dd821a5e6bd77832f2a4b746d8a7a556f5f8e880f2a99761e5f9ca576
k38 = 0x0dba178eea1b5c199296bc820deebe0569de9cce0005c8d224c655f850273e89
k39 = 0x33285298dbee254cfc496c87402048d9e4256a65660fb60f7b43796258adaa68
k40 = 0x0e4df4dfdd0a7e2d79f0afe529f4009d72a60f304bf2913b58cf405e5f73ba72
k41 = 0x09d501475c91e4d3b53f643b13e1d15f45b94b92b6819f25fae7893b53051254
k42 = 0x385d53341b6549149364169814ca7f6ef69684361b185214824790dbfadff390
k43 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k44 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k45 = 0x0d2887583f08a329684148475e08c9a313009474f7fb27ab66309deff978ab48
k46 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k47 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k48 = 0x18441f25e42b960eed62715dcbb32b5d5ee6b960b13c80fd6f498c5abca716eb
k49 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k50 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k51 = 0x2ca65592b4b5453203463cbe3bc623aec4629645436d275bd7d6cdd13f8ca0d6
k52 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k53 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k54 = 0x3f162207ddcdaf74750266ab3875b04e1a68941c24fed7e3aa2191b494fb21de
k55 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k56 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k57 = 0x10dcf9696662e1a658054ad8d02816c3df70ce6e221a85c496d2d32456fb0acb
k58 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k59 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k60 = 0x1fcba53dcb83f86930e354a6aa32005bbd5a542c96c058efd081ad8625107015
k61 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k62 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Complete straight-line listing of `L_170` at r = 3 (`170` operations; `x` is input and output)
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
ADD h0, x5, t1
ADD h0, h0, h2
MUL t1, x5, k19
ADD h1, h1, t1
MUL t2, x5, k20
ADD h2, h2, t2
ADD u, h0, k21
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k22
MUL t2, h2, k23
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k24
ADD h1, h1, t1
MUL t2, x5, k25
ADD h2, h2, t2
ADD u, h0, k26
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k27
MUL t2, h2, k28
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k29
ADD h1, h1, t1
MUL t2, x5, k30
ADD h2, h2, t2
ADD y0, h0, k31
ADD y1, h1, k32
ADD y2, h2, k33
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k34
MUL t2, z2, k35
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k36
MUL t1, z1, k37
MUL t2, z2, k38
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k39
MUL t1, z1, k40
MUL t2, z2, k41
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k42
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k43
MUL t2, z2, k44
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k45
MUL t1, z1, k46
MUL t2, z2, k47
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k48
MUL t1, z1, k49
MUL t2, z2, k50
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k51
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k52
MUL t2, z2, k53
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k54
MUL t1, z1, k55
MUL t2, z2, k56
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k57
MUL t1, z1, k58
MUL t2, z2, k59
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k60
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k61
MUL t2, z2, k62
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (`Z = 16`, identical to accepted `424fd2e1`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (4.3G). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 16` rounds (the cap of `841f1d07`); if `deg H > 1` after the 16th round the trial ends without output:

1. draw `a` (63, two words, 4.1.1) and test it (5): canonical-range check `a < p`, which every draw of 4.1.1 passes; nothing is rejected or redrawn, so every round is a round of 9.4;
2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`;
3. `B := B - 1` (1);
4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field ops, 6 control, 3 ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient (`254 * 5 + 76 = 1,346`) and `d` multiplications;
5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with `-H_0` when `deg H = 1`.

Charges at degree `d <= 16` (at most 100 field registers): `S(d) = d(d+1)/2 + d(d-1)/2 + (d-2) + 2d(d-1)` (`S(16) = 750`), `gcd(16) = 3,195`, `R(16) = 68 + 3 + 253*(750+4) + 45*64 + 1 + 3,195 + 6 = 196,915`. Row E `= 16 * 196,915 + 1,000 + 200 = 3,151,840`.

## Appendix X: exact-integer ledger and algebraic verification source (inert reference evidence)

The standard-library Python source below reproduces every dimension, compiled SSA register kernel (`TOP7` and `base_31`), Pallas-field functional self-check, stage ledger, event-by-event two-ended allocator walk, code-family size, logarithm, and rounded claim reported in this proof.

```python
"""
Self-contained exact-integer ledger and algebraic verifier for
Orchard Poseidon r = 3 (poseidon-orchard-r3-prefix-v1) under orchard-field-ram-v2.

Standard library only. Derives every resource integer from D = 5^9, Pallas p,
and the compiled straight-line / block-form machine kernels (391-word register file:
256 field registers + 135 integer address registers; 4 bytes per primitive instruction).
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, getcontext
import random

getcontext().prec = 80

# ---------------------------------------------------------------------------
# 1. Exact target & finite geometry (derived from r = 3 and Pallas p)
# ---------------------------------------------------------------------------
ROUNDS = 3
COMPRESSION = 216 + 21 * ROUNDS  # C(3) = 279
PALLAS_P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV2 = (PALLAS_P + 1) // 2
GEN = 5
assert (PALLAS_P - 1) % (1 << 32) == 0
assert pow(GEN, (PALLAS_P - 1) // 2, PALLAS_P) == PALLAS_P - 1

DEGREE = 5 ** (ROUNDS + 6)                             # D = 5^9 = 1,953,125
ODD_DEGREE = (DEGREE - 1) // 2                         # m = 976,562
FULL_LOG = 20
FULL_POINTS = 1 << FULL_LOG                            # N = 2^20 = 1,048,576
NODE_LOG = 11
NODE_WORDS = 1 << NODE_LOG                             # 2,048
TRUNCATED_NODES = (ODD_DEGREE + 1 + NODE_WORDS - 1) // NODE_WORDS  # 477 of 512
TRUNCATED_POINTS = TRUNCATED_NODES * NODE_WORDS        # n' = 976,896

# Stage-C 3-pass truncated split: top 7 | mid 7 | bot 6 (7 + 7 + 6 = 20)
TOP_LOG = 7
MID_LOG = 7
BOT_LOG = 6
assert TOP_LOG + MID_LOG + BOT_LOG == FULL_LOG
TOP_ROWS = 1 << TOP_LOG                                # 128
TOP_ROW_LEN = 1 << (FULL_LOG - TOP_LOG)                # 8,192 = 4 * 2,048
COMPLETE_TOP_ROWS = TRUNCATED_NODES // 4               # 119 complete depth-7 rows (476 nodes)
PARTIAL_NODES = TRUNCATED_NODES % 4                    # 1 present node (node 476) in row 119
assert COMPLETE_TOP_ROWS == 119 and PARTIAL_NODES == 1

BOT_SIZE = 1 << BOT_LOG                                # 64
BOT_BLOCKS = TRUNCATED_POINTS // BOT_SIZE              # 15,264
BOT_GROUPS = BOT_BLOCKS // 16                          # 954 groups of 16 blocks (= 1,024 pts, 2 per depth-9 node)
assert BOT_BLOCKS * BOT_SIZE == TRUNCATED_POINTS
assert BOT_GROUPS * 16 == BOT_BLOCKS

GRAEFFE_DEPTH = 17
VSHIFT_LOG = 17
VSHIFT = 1 << VSHIFT_LOG                               # v = 2^17 = 131,072
ELL = VSHIFT + TRUNCATED_POINTS - ODD_DEGREE + 1       # 131,407

# Exponent (p - 1) / 2^18 with start residue A0 = X^(2^17) P1 mod g
EXP_POWER = (PALLAS_P - 1) >> (GRAEFFE_DEPTH + 1)
assert EXP_POWER.bit_length() == 237 and (EXP_POWER >> 219) == (1 << 17)
EXP_REM = EXP_POWER - (1 << 236)
SQUARING_STEPS = 219
MULTIPLY_STEPS = bin(EXP_REM).count("1")
ZERO_BIT_STEPS = SQUARING_STEPS - MULTIPLY_STEPS
assert (SQUARING_STEPS, ZERO_BIT_STEPS, MULTIPLY_STEPS) == (219, 174, 45)

LINE_EVAL_OPS = 134 + 12 * ROUNDS                      # 170 field ops (L_170 with k19 = 1)
assert LINE_EVAL_OPS == 170
Z_ISO_CAP = 16
DMAX = 16
HGCD_BASE_LEVEL = 5                                    # register-resident base case k = 2^5 - 1 = 31
HGCD_CAP = 17                                          # outer cap k = 2^17 - 1 = 131,071
WORD_BYTES = 32
HEADER_BYTES = 64
ALIGN_BYTES = 64


def block_bytes(words: int) -> int:
    payload = words * WORD_BYTES
    rounded = ((payload + ALIGN_BYTES - 1) // ALIGN_BYTES) * ALIGN_BYTES
    return HEADER_BYTES + rounded


def ceil_decimal(value: Decimal, places: int) -> Decimal:
    scale = Decimal(10) ** places
    scaled = int(value * scale)
    if Decimal(scaled) / scale < value:
        scaled += 1
    return Decimal(scaled) / scale


def for8(count: int) -> int:
    return 1 + 3 * (count // 8) + 2 + 3 * (count % 8) + 2


def bitrev(x: int, bits: int) -> int:
    r = 0
    for _ in range(bits):
        r = (r << 1) | (x & 1)
        x >>= 1
    return r


def _inv(x: int) -> int:
    return pow(x % PALLAS_P, PALLAS_P - 2, PALLAS_P)


# ---------------------------------------------------------------------------
# 2. Exact SSA compilers for top-7 ITFT/FTFT (M=128) & base_case(k=31)
# ---------------------------------------------------------------------------
def _sqrt_tree(k: int, s0: int, omega_m: int) -> dict[tuple[int, int], int]:
    t: dict[tuple[int, int], int] = {}
    for d in range(k):
        w_d1 = pow(omega_m, 1 << (k - d - 1), PALLAS_P)
        s_pow = pow(s0, 1 << (k - d - 1), PALLAS_P)
        for j in range(1 << d):
            t[(d, j)] = (s_pow * pow(w_d1, bitrev(j, d), PALLAS_P)) % PALLAS_P
    return t


class _SSA:
    def __init__(self, n_inputs: int) -> None:
        self.insns: list[tuple[str, int, int, int]] = []
        self.next_id = n_inputs

    def _new(self) -> int:
        v = self.next_id
        self.next_id += 1
        return v

    def add(self, a: int, b: int) -> int:
        v = self._new()
        self.insns.append(("ADD", v, a, b))
        return v

    def sub(self, a: int, b: int) -> int:
        v = self._new()
        self.insns.append(("SUB", v, a, b))
        return v

    def mul(self, a: int, b: int) -> int:
        v = self._new()
        self.insns.append(("MUL", v, a, b))
        return v

    def neg(self, a: int) -> int:
        v = self._new()
        self.insns.append(("NEG", v, a, 0))
        return v

    def mulc(self, a: int, c: int) -> int:
        c %= PALLAS_P
        if c == 1:
            return a
        if c == PALLAS_P - 1:
            return self.neg(a)
        v = self._new()
        self.insns.append(("MUL_C", v, a, c))
        return v

    def test_nz(self, a: int) -> None:
        self.insns.append(("TEST_NZ", -1, a, -1))
        self.insns.append(("BR_ABORT", -1, a, -1))

    def allocate(self, n_inputs: int, outputs: list[int]) -> tuple[int, list[tuple[str, int, int, int]], list[int]]:
        last_use: dict[int, int] = {}
        for idx, (op, _dst, a, b) in enumerate(self.insns):
            if a >= 0:
                last_use[a] = idx
            if op in ("ADD", "SUB", "MUL") and b >= 0:
                last_use[b] = idx
        out_set = set(outputs)
        for o in out_set:
            last_use[o] = len(self.insns)
        v2r = {i: i for i in range(n_inputs)}
        free = [i for i in range(n_inputs) if i not in last_use]
        nxt = n_inputs
        peak = nxt
        reg_insns: list[tuple[str, int, int, int]] = []
        for idx, (op, dst, a, b) in enumerate(self.insns):
            if op in ("TEST_NZ", "BR_ABORT"):
                reg_insns.append((op, -1, v2r[a], -1))
                continue
            ra = v2r[a]
            rb = v2r[b] if op in ("ADD", "SUB", "MUL") else b
            if last_use.get(a) == idx and a not in out_set:
                free.append(ra)
            if op in ("ADD", "SUB", "MUL") and b != a and last_use.get(b) == idx and b not in out_set:
                free.append(rb)
            if free:
                rd = free.pop()
            else:
                rd = nxt
                nxt += 1
                peak = max(peak, nxt)
            v2r[dst] = rd
            reg_insns.append((op, rd, ra, rb))
        return peak, reg_insns, [v2r[o] for o in outputs]

    @staticmethod
    def run(reg_insns: list[tuple[str, int, int, int]], init_vals: list[int],
            peak: int, out_regs: list[int]) -> list[int]:
        regs = list(init_vals) + [0] * (peak - len(init_vals))
        for op, rd, ra, rb in reg_insns:
            if op == "ADD":
                regs[rd] = (regs[ra] + regs[rb]) % PALLAS_P
            elif op == "SUB":
                regs[rd] = (regs[ra] - regs[rb]) % PALLAS_P
            elif op == "MUL":
                regs[rd] = (regs[ra] * regs[rb]) % PALLAS_P
            elif op == "NEG":
                regs[rd] = (-regs[ra]) % PALLAS_P
            elif op == "MUL_C":
                regs[rd] = (regs[ra] * rb) % PALLAS_P
            elif op == "TEST_NZ":
                assert regs[ra] != 0
            elif op == "BR_ABORT":
                pass
        return [regs[r] for r in out_regs]


def _emit_ftft(ssa: _SSA, in_slots: list[int | None], n_out: int, k: int,
               t_tree: dict[tuple[int, int], int]) -> list[int]:
    def rec(slots: list[int | None], cur_out: int, d: int, j: int) -> list[int]:
        L = 1 << (k - d)
        if cur_out == 0:
            return []
        if L == 1:
            assert slots[0] is not None
            return [slots[0]]
        half = L >> 1
        w = t_tree[(d, j)]
        if cur_out <= half:
            left: list[int | None] = [None] * half
            for i in range(half):
                ra, rb = slots[i], slots[i + half]
                if rb is None:
                    left[i] = ra
                elif ra is None:
                    left[i] = ssa.mulc(rb, w)
                else:
                    left[i] = ssa.add(ra, ssa.mulc(rb, w))
            return rec(left, cur_out, d + 1, 2 * j)
        left = [None] * half
        right: list[int | None] = [None] * half
        for i in range(half):
            ra, rb = slots[i], slots[i + half]
            if rb is None:
                left[i] = ra
                right[i] = ra
            elif ra is None:
                wb = ssa.mulc(rb, w)
                left[i] = wb
                right[i] = ssa.neg(wb)
            else:
                wb = ssa.mulc(rb, w)
                left[i] = ssa.add(ra, wb)
                right[i] = ssa.sub(ra, wb)
        return (rec(left, half, d + 1, 2 * j)
                + rec(right, cur_out - half, d + 1, 2 * j + 1))

    return rec(in_slots, n_out, 0, 0)


def _emit_itft(ssa: _SSA, val_slots: list[int], n_val: int, k: int,
               t_tree: dict[tuple[int, int], int],
               capture_leaf: int | None = None) -> tuple[list[int], dict[int, int]]:
    M = 1 << k
    captured: dict[int, int] = {}

    def rec(vals: list[int], kt: list[int | None], cur_n: int,
            d: int, j: int) -> list[int | None]:
        L = 1 << (k - d)
        if L == 1:
            return [vals[0]] if cur_n == 1 else [kt[0]]
        half = L >> 1
        w = t_tree[(d, j)]
        winv = _inv(w)
        if cur_n <= half:
            kt_l: list[int | None] = [None] * half
            for i in range(cur_n, half):
                ci, cih = kt[i], kt[i + half]
                if ci is None and cih is None:
                    kt_l[i] = None
                elif cih is None:
                    kt_l[i] = ssa.mulc(ci, INV2)
                elif ci is None:
                    kt_l[i] = ssa.mulc(cih, (w * INV2) % PALLAS_P)
                else:
                    kt_l[i] = ssa.mulc(ssa.add(ci, ssa.mulc(cih, w)), INV2)
            CL = rec(vals, kt_l, cur_n, d + 1, 2 * j)
            C = list(kt)
            for i in range(cur_n):
                assert CL[i] is not None
                two_cl = ssa.add(CL[i], CL[i])
                cih = kt[i + half]
                if cih is None:
                    C[i] = two_cl
                    if capture_leaf is not None and L == 2 and i == 0 and (2 * j + 1) == capture_leaf:
                        captured[capture_leaf] = CL[0]
                else:
                    wb = ssa.mulc(cih, w)
                    C[i] = ssa.sub(two_cl, wb)
                    if capture_leaf is not None and L == 2 and i == 0 and (2 * j + 1) == capture_leaf:
                        captured[capture_leaf] = ssa.sub(CL[0], wb)
            return C
        CL = rec(vals[:half], [None] * half, half, d + 1, 2 * j)
        n_r = cur_n - half
        kt_r: list[int | None] = [None] * half
        for i in range(n_r, half):
            assert CL[i] is not None
            cih = kt[i + half]
            kt_r[i] = CL[i] if cih is None else ssa.sub(CL[i], ssa.mulc(cih, w))
        CR = rec(vals[half:cur_n], kt_r, n_r, d + 1, 2 * j + 1)
        C = [None] * L
        for i in range(n_r):
            assert CL[i] is not None and CR[i] is not None
            C[i] = ssa.add(CL[i], CR[i])
            C[i + half] = ssa.mulc(ssa.sub(CL[i], CR[i]), winv)
        for i in range(n_r, half):
            assert CL[i] is not None
            cih = kt[i + half]
            C[i + half] = cih
            if cih is None:
                C[i] = ssa.add(CL[i], CL[i])
            else:
                assert CR[i] is not None
                C[i] = ssa.add(CL[i], CR[i])
        return C

    res = rec(val_slots, [None] * M, n_val, 0, 0)
    return [x for x in res[:n_val] if x is not None], captured


PSI21 = pow(GEN, (PALLAS_P - 1) >> 21, PALLAS_P)
OMEGA_128 = pow(PSI21, 1 << (21 - 7), PALLAS_P)
S0_O1 = 1
S0_O2 = pow(PSI21, 1 << (21 - 8), PALLAS_P)
T_O1 = _sqrt_tree(7, S0_O1, OMEGA_128)
T_O2 = _sqrt_tree(7, S0_O2, OMEGA_128)


def _compile_top(kind: str, n_in: int, on_o2: bool, cap_leaf: int | None = None) -> tuple[int, int, list[tuple[str, int, int, int]], list[int]]:
    ssa = _SSA(n_in)
    if kind == "ftft":
        outs = _emit_ftft(ssa, list(range(n_in)) + [None] * (128 - n_in), 120, 7, T_O2 if on_o2 else T_O1)
    elif kind == "itft":
        c_out, cap = _emit_itft(ssa, list(range(n_in)), n_in, 7, T_O2 if on_o2 else T_O1, capture_leaf=cap_leaf)
        outs = c_out + ([cap[cap_leaf]] if cap_leaf is not None else [])
    elif kind == "fused":
        src_t, dst_t = (T_O2, T_O1) if on_o2 else (T_O1, T_O2)
        c_out, cap = _emit_itft(ssa, list(range(n_in)), n_in, 7, src_t, capture_leaf=cap_leaf)
        v_dst = _emit_ftft(ssa, c_out + [None] * (128 - n_in), 120, 7, dst_t)
        outs = v_dst + ([cap[cap_leaf]] if cap_leaf is not None else [])
    else:
        raise ValueError(kind)
    pk, insns, oregs = ssa.allocate(n_in, outs)
    assert pk <= 256
    return len(insns), pk, insns, oregs


TOP_COMPILED = {
    "FTFT_O1_120":  _compile_top("ftft", 120, False),
    "FTFT_O1_119":  _compile_top("ftft", 119, False),
    "FTFT_O1_60":   _compile_top("ftft", 60, False),
    "FTFT_O1_59":   _compile_top("ftft", 59, False),
    "FTFT_O2_120":  _compile_top("ftft", 120, True),
    "FTFT_O2_119":  _compile_top("ftft", 119, True),
    "FTFT_O2_17":   _compile_top("ftft", 17, True),
    "FTFT_O2_16":   _compile_top("ftft", 16, True),
    "ITFT_O1_120":  _compile_top("itft", 120, False, None),
    "ITFT_O1_119":  _compile_top("itft", 119, False, 119),
    "ITFT_O2_120":  _compile_top("itft", 120, True, None),
    "ITFT_O2_119":  _compile_top("itft", 119, True, 119),
    "FUSED_12_120": _compile_top("fused", 120, False, None),
    "FUSED_12_119": _compile_top("fused", 119, False, 119),
    "FUSED_21_120": _compile_top("fused", 120, True, None),
    "FUSED_21_119": _compile_top("fused", 119, True, 119),
}
assert TOP_COMPILED["FUSED_12_120"][0] == TOP_COMPILED["FUSED_21_120"][0] == 2449
assert TOP_COMPILED["FUSED_12_119"][0] == TOP_COMPILED["FUSED_21_119"][0] == 2446


def _compile_base31() -> tuple[int, int, list[tuple[str, int, int, int]], list[int]]:
    ssa = _SSA(125)
    a = list(range(0, 63))
    b = list(range(63, 125))
    m00: list[int | None] = [-2]
    m01: list[int | None] = []
    m10: list[int | None] = []
    m11: list[int | None] = [-2]

    def poly_lin_add(p: list[int | None], q1: int, q0: int,
                     r: list[int | None], b2: int) -> list[int | None]:
        L = max((len(p) + 1 if p else 0), len(r))
        out: list[int | None] = []
        for j in range(L):
            terms: list[int] = []
            if j < len(p) and p[j] is not None:
                terms.append(q0 if p[j] == -2 else ssa.mul(p[j], q0))
            if j > 0 and j - 1 < len(p) and p[j - 1] is not None:
                terms.append(q1 if p[j - 1] == -2 else ssa.mul(p[j - 1], q1))
            if j < len(r) and r[j] is not None:
                terms.append(b2 if r[j] == -2 else ssa.mul(r[j], b2))
            if not terms:
                out.append(None)
            else:
                acc = terms[0]
                for t in terms[1:]:
                    acc = ssa.add(acc, t)
                out.append(acc)
        return out

    for _s in range(31):
        da, db = len(a) - 1, len(b) - 1
        ssa.test_nz(b[db])
        b2 = ssa.mul(b[db], b[db])
        q1 = ssa.mul(a[da], b[db])
        q0 = ssa.sub(ssa.mul(b[db], a[db]), ssa.mul(a[da], b[db - 1]))
        r = []
        for j in range(db):
            val = ssa.sub(ssa.mul(b2, a[j]), ssa.mul(q0, b[j]))
            if j > 0:
                val = ssa.sub(val, ssa.mul(q1, b[j - 1]))
            r.append(val)
        m00_n = poly_lin_add(m00, q1, q0, m01, b2)
        m10_n = poly_lin_add(m10, q1, q0, m11, b2)
        m01, m11 = m00, m10
        m00, m10 = m00_n, m10_n
        a, b = b, r

    outs_m = [x for x in (m00 + m01 + m10 + m11) if x is not None]
    assert len(outs_m) == 124
    pk, insns, oregs = ssa.allocate(125, outs_m)
    assert pk <= 256
    return len(insns), pk, insns, oregs


BASE31_BODY_OPS, BASE31_PEAK_REGS, BASE31_INSNS, BASE31_OREGS = _compile_base31()
# 125 loads@2 (250) + body + 124 stores@2 (248) + 40 entry/exit
BASE31_OPS = 250 + BASE31_BODY_OPS + 248 + 40
assert BASE31_PEAK_REGS == 188 and BASE31_OPS == 12_442

# ---------------------------------------------------------------------------
# 3. Stage C exact 3-pass (7 | [7] | 6) & block-form transforms
# ---------------------------------------------------------------------------
def bf_pass(a: int, l0: int, k: int, inv: bool = False, cyclic: bool = True) -> int:
    n_blocks = 1 << (a - k)
    n_pos = 1 << (a - l0 - k)
    blk = 2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3
    pos = (1 << k) + 4
    overhead = 159 * k + (20 if inv else 19)
    tw1_save = (1 << l0) * ((1 << k) - 1) if cyclic else 0
    return n_blocks * blk + n_pos * pos + overhead - tw1_save


def bf_transform(a: int, inv: bool = False, cyclic: bool = True, max_k: int = 7) -> tuple[int, tuple[int, ...]]:
    if a == 0:
        return (0, ())
    dp: list[tuple[int, tuple[int, ...]]] = [(0, ())] + [(10**30, ())] * a
    for l0 in range(a):
        c0, p0 = dp[l0]
        for k in range(1, min(max_k, a - l0) + 1):
            c = c0 + bf_pass(a, l0, k, inv=inv, cyclic=cyclic)
            if c < dp[l0 + k][0]:
                dp[l0 + k] = (c, p0 + (k,))
    return dp[a]


def stage_c_mid_pass(inv: bool = False) -> int:
    blk7 = 2 * 128 + 3 * 7 * 64 + 3  # 1,603
    blk5 = 2 * 32 + 3 * 5 * 16 + 3   # 307
    main_rows = (COMPLETE_TOP_ROWS * 64) * blk7 + COMPLETE_TOP_ROWS * 136
    node_476 = 64 * blk5 + 40
    wrapper = 2_000 + (120 + 400 if inv else 0)
    return main_rows + node_476 + wrapper


MID_FWD = stage_c_mid_pass(inv=False)
MID_INV = stage_c_mid_pass(inv=True)

TW_BOT6 = 4 + 1 + 5 + 57  # 67
BOT6_LAYERS = 6 * 32 * 3  # 576
BOT6_PLAIN_FWD = BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 + 3) + 20
BOT6_PLAIN_INV_O1 = BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 + 64 + 3) + BOT_GROUPS * 5 + 20
BOT6_PLAIN_INV_O2_E1 = BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 65 + 64 + 3) + BOT_GROUPS * 8 + 20
BOT6_PLAIN_INV_O2_E2 = BOT6_PLAIN_INV_O2_E1 + BOT_GROUPS

BOT6_SQ_O1 = BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 * 4 + BOT6_LAYERS + 64 + 64 + 3) + BOT_GROUPS * 5 + 20
BOT6_SQ_O2 = (BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 * 9 + BOT6_LAYERS + 65 + 64 + 3)
              + BOT_GROUPS * 8 + 20 + BOT_BLOCKS)
BOT6_EXIT_O1 = BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 * 7 + BOT6_LAYERS + 64 + 64 + 3) + BOT_GROUPS * 5 + 20
BOT6_EXIT_O2 = (BOT_BLOCKS * (TW_BOT6 + 64 + BOT6_LAYERS + 64 * 11 + BOT6_LAYERS + 65 + 64 + 3)
                + BOT_GROUPS * 8 + 20 + BOT_BLOCKS)
BOT6_GRAEFFE = (BOT_BLOCKS * (TW_BOT6 + 128 + 2 * BOT6_LAYERS + 64 * 5 + BOT6_LAYERS + 64 + 64 + 4)
                + BOT_GROUPS * 5 + 20)


def top7_fused(o1_to_o2: bool) -> int:
    k119 = TOP_COMPILED["FUSED_12_119" if o1_to_o2 else "FUSED_21_119"][0]
    k120 = TOP_COMPILED["FUSED_12_120" if o1_to_o2 else "FUSED_21_120"][0]
    per_o = 3 * (119 + 119 + k119) + (120 + 120 + k120) + 12 + 1 + 12
    return NODE_WORDS * per_o + 200


def top7_standalone_inv(on_o2: bool) -> int:
    k119 = TOP_COMPILED["ITFT_O2_119" if on_o2 else "ITFT_O1_119"][0]
    k120 = TOP_COMPILED["ITFT_O2_120" if on_o2 else "ITFT_O1_120"][0]
    per_o = 3 * (119 + 119 + k119) + (120 + 120 + k120) + 6 + 1 + 12
    return NODE_WORDS * per_o + 200


def top7_standalone_fwd(on_o2: bool) -> int:
    k119 = TOP_COMPILED["FTFT_O2_119" if on_o2 else "FTFT_O1_119"][0]
    k120 = TOP_COMPILED["FTFT_O2_120" if on_o2 else "FTFT_O1_120"][0]
    per_o = 3 * (119 + 119 + k119) + (120 + 120 + k120) + 6 + 12
    return NODE_WORDS * per_o + 200


def top7_graeffe_half_fwd(length: int) -> int:
    rem = length - 59 * TOP_ROW_LEN
    k60, k59 = TOP_COMPILED["FTFT_O1_60"][0], TOP_COMPILED["FTFT_O1_59"][0]
    return (rem * (2 * 60 + k60 + 119 + 3)
            + (TOP_ROW_LEN - rem) * (2 * 59 + k59 + 119 + 3)
            + NODE_WORDS * (6 + 1 + 3) + 200)


def top7_q_fwd_o2(length: int) -> int:
    rem = length - 16 * TOP_ROW_LEN
    k17, k16 = TOP_COMPILED["FTFT_O2_17"][0], TOP_COMPILED["FTFT_O2_16"][0]
    return (rem * (17 + k17 + 119 + 3)
            + (TOP_ROW_LEN - rem) * (16 + k16 + 119 + 3)
            + NODE_WORDS * (6 + 1 + 3) + 200)


TOP7_FUSED_12 = top7_fused(True)
TOP7_FUSED_21 = top7_fused(False)
TOP7_INV_O1 = top7_standalone_inv(False)
TOP7_INV_O2 = top7_standalone_inv(True)
TOP7_FWD_O1 = top7_standalone_fwd(False)
TOP7_FWD_O2 = top7_standalone_fwd(True)

FULL_FWD_O1 = TOP7_FWD_O1 + MID_FWD + BOT6_PLAIN_FWD
FULL_FWD_O2 = TOP7_FWD_O2 + MID_FWD + BOT6_PLAIN_FWD
FULL_INV_O1 = BOT6_PLAIN_INV_O1 + MID_INV + TOP7_INV_O1
FULL_INV_O2_E1 = BOT6_PLAIN_INV_O2_E1 + MID_INV + TOP7_INV_O2
FULL_INV_O2_E2 = BOT6_PLAIN_INV_O2_E2 + MID_INV + TOP7_INV_O2

GRAEFFE_STEP = (top7_graeffe_half_fwd(ODD_DEGREE // 2 + 1)
                + top7_graeffe_half_fwd(ODD_DEGREE // 2)
                + 2 * MID_FWD + MID_INV + BOT6_GRAEFFE + TOP7_INV_O1 + 40)

STEP0_OPS = BOT6_SQ_O1 + BOT6_SQ_O2 + 2 * MID_INV + 2 * MID_FWD + TOP7_FUSED_12 + TOP7_FUSED_21 + 20
STEP1_EXTRA = 2 * TRUNCATED_POINTS - BOT_BLOCKS
STEP1_OPS = STEP0_OPS + STEP1_EXTRA


def product_plan_cost(len_a: int, len_b: int, out_len: int) -> tuple[int, int]:
    best = (10**30, 0)
    for mult in (1, 3):
        e = 1
        while mult * (1 << e) < out_len:
            e += 1
        pts = mult * (1 << e)
        row = 1 << e
        tf = bf_transform(e, inv=False, cyclic=True)[0]
        ti = bf_transform(e, inv=True, cyclic=True)[0]
        if mult == 1:
            fwd_a = 6 + 7 * len_a + 5 * (pts - len_a) + tf
            fwd_b = 6 + 7 * len_b + 5 * (pts - len_b) + tf
            inv_c = 3 + ti + 8 * out_len + 5
        else:
            r3 = 22 * row + 6
            fwd_a = 6 + r3 + 3 * tf
            fwd_b = 6 + r3 + 3 * tf
            inv_c = 3 + 3 * ti + r3 + 8 * out_len + 5
        pw = 12 * pts + for8(pts)
        tot = fwd_a + fwd_b + pw + inv_c + 1346 + 40
        if tot < best[0]:
            best = (tot, pts)
    return best


def newton_reciprocal_ops(target_len: int) -> tuple[int, list[tuple[int, int]]]:
    steps_p = []
    cur = target_len
    while cur > 1:
        steps_p.append(cur)
        cur = (cur + 1) // 2
    steps_p.reverse()
    total = 200
    trace = []
    prev = 1
    for p_len in steps_p:
        c1, _ = product_plan_cost(p_len, prev, p_len + prev - 1)
        c2, _ = product_plan_cost(prev, p_len, p_len + prev - 1)
        sc = c1 + c2 + 10 * p_len + 80
        trace.append((p_len, sc))
        total += sc
        prev = p_len
    return total, trace


NEWTON_OPS, NEWTON_TRACE = newton_reciprocal_ops(ELL)
QUOT_PROD_OPS, QUOT_POINTS = product_plan_cost(ELL, ELL, 2 * ELL - 1)
QUOT_TOTAL_OPS = QUOT_PROD_OPS + 7 * ELL + 40

STAGE_C_SETUP = (
    954 * 12                # 477 depth-9 roots on O1 and 477 on O2
    + 477 * 477 * 8         # P1(r'_j) = prod_{i<477}(r'_j - r_i) at 8 ops/pair
    + 477 * 20 + 1346       # batch inversion for delta_j & table stores
    + 477 * 12              # r'_j^64 * P1(r'_j) for A0
    + 19_000                # 3,072-word two-level 2^21 root table
    + 333 * 5               # zero-fill g[m+1 .. n'-1]
    + 100_000               # pass plans, exponent bits, constants & pool requests
)
STAGE_C_G_TO_SETS = FULL_FWD_O1 + FULL_FWD_O2 + 1_000
STAGE_C_GTILDE = TRUNCATED_NODES * 6 + TRUNCATED_POINTS * 5 + for8(TRUNCATED_POINTS) + 20
STAGE_C_K1_BATCHINV = 8 * TRUNCATED_POINTS + 1349 + 11 * TRUNCATED_POINTS + 100
STAGE_C_A0_O2 = (
    (top7_q_fwd_o2(ELL) + MID_FWD + BOT6_PLAIN_FWD)
    + (TRUNCATED_NODES * 6 + TRUNCATED_POINTS * 8 + for8(TRUNCATED_POINTS))
    + (TRUNCATED_NODES * 5 + TRUNCATED_POINTS * 5 + for8(TRUNCATED_POINTS))
    + 1_000
)
STAGE_C_A0_TO_O1 = BOT6_PLAIN_INV_O2_E1 + MID_INV + TOP7_FUSED_21 + MID_FWD + BOT6_PLAIN_FWD + 200
STAGE_C_SQUARING = ZERO_BIT_STEPS * STEP0_OPS + MULTIPLY_STEPS * STEP1_OPS
STAGE_C_EXIT_STEP = BOT6_EXIT_O1 + MID_INV + TOP7_FUSED_12 + MID_FWD + BOT6_EXIT_O2 + 1_000
STAGE_C_EXIT_INVS = FULL_INV_O2_E1 + FULL_INV_O2_E2 + 2_000

STAGE_C_COMPONENTS = {
    "setup_tables_zerofill": STAGE_C_SETUP,
    "graeffe_17_steps": GRAEFFE_DEPTH * GRAEFFE_STEP + 1_000,
    "newton_reciprocal": NEWTON_OPS,
    "quotient_product": QUOT_TOTAL_OPS,
    "g_to_O1_and_O2": STAGE_C_G_TO_SETS,
    "g_tilde_scale": STAGE_C_GTILDE,
    "k1_batch_inversion": STAGE_C_K1_BATCHINV,
    "start_residue_A0_O2": STAGE_C_A0_O2,
    "A0_extend_O2_to_O1": STAGE_C_A0_TO_O1,
    "squaring_219_steps": STAGE_C_SQUARING,
    "exit_mont_step": STAGE_C_EXIT_STEP,
    "exit_two_inverses": STAGE_C_EXIT_INVS,
    "bookkeeping": 1_000,
}
STAGE_C = sum(STAGE_C_COMPONENTS.values())

# ---------------------------------------------------------------------------
# 4. Stage D: half-gcd (base_31 reg-resident, k <= 7, native X^n - c, L_cap = 17)
# ---------------------------------------------------------------------------
NODE_FIXED_OPS = 20 + 16 + 24 + 8 + 20 + 18 + 48 + 18 + 12  # 184

HGCD_CACHE: dict[int, int] = {HGCD_BASE_LEVEL: BASE31_OPS}
for _lvl in range(HGCD_BASE_LEVEL + 1, HGCD_CAP + 1):
    _a = _lvl - 1
    _n = 1 << _a
    _tf_c = bf_transform(_a, inv=False, cyclic=True)[0]
    _ti_c = bf_transform(_a, inv=True, cyclic=True)[0]
    _tf_n = bf_transform(_a, inv=False, cyclic=False)[0]
    _ti_n = bf_transform(_a, inv=True, cyclic=False)[0]
    _cyc_f = 10 if _lvl == HGCD_BASE_LEVEL + 1 else 2
    _tr = _cyc_f * _tf_c + 16 * _tf_n + 6 * _ti_c + 8 * _ti_n
    _fold = 2 * (22 * _n + 2 + for8(_n))
    _copy = (20 if _lvl == HGCD_BASE_LEVEL + 1 else 12) * (7 * _n + 2)
    _pw_cd = 3 * (20 * _n + 2 + for8(_n))
    _crt3 = 2 * (26 * _n + 2)
    _pdiv = 14 + 3 * _n * 16 + 2
    _form_p = 2 * (25 * _n + 2)
    _pw_m = 4 * (20 * _n + 2 + for8(_n))
    _crt2 = 4 * (15 * _n + 2)
    _inv_n = 2 * 1346
    HGCD_CACHE[_lvl] = (2 * HGCD_CACHE[_lvl - 1] + _tr + _fold + _copy + _pw_cd
                        + _crt3 + _pdiv + _form_p + _pw_m + _crt2 + _inv_n + NODE_FIXED_OPS)


@dataclass(frozen=True)
class ApplyPlan:
    kind: str
    log_row: int
    points: int
    blocks: int
    total: int


def best_apply_plan(la: int, h: int, max_n: int = 262_144) -> ApplyPlan:
    lc = la - h
    cands: list[ApplyPlan] = []
    for e in range(6, 19):
        n1 = 1 << e
        if 2 * (h + 1) <= n1 <= max_n:
            tf = bf_transform(e, inv=False, cyclic=True)[0]
            ti = bf_transform(e, inv=True, cyclic=True)[0]
            m_tr = 4 * (6 + 7 * (h + 1) + 5 * (n1 - h - 1) + tf)
            if n1 >= lc:
                fold_a = 7 * min(la, n1) + (10 * (la - n1) if la > n1 else 5 * (n1 - la))
                ab_tr = 2 * (6 + fold_a + tf)
                tot = m_tr + ab_tr + (25 * n1 + 2) + 2 * (3 + ti) + 2 * (8 * lc + 5) + 1346 + 28
                cands.append(ApplyPlan("dir1", e, n1, 1, tot))
            B = n1 - h
            if B > 0:
                nb = (lc + B - 1) // B
                tot_win = sum(min((i + 1) * B, la) - max(0, i * B - h) for i in range(nb))
                ab_tr = 2 * (nb * (6 + tf) + 7 * tot_win + 5 * (nb * n1 - tot_win))
                tot = (m_tr + ab_tr + nb * (25 * n1 + 2) + nb * 2 * (3 + ti)
                       + 2 * (8 * lc + 5 * nb) + 1346 + 28 + (3 * nb + 6) + 20 * nb)
                cands.append(ApplyPlan("fix1", e, n1, nb, tot))
        row = 1 << e
        n3 = 3 * row
        if 2 * (h + 1) <= n3 <= max_n:
            tf = bf_transform(e, inv=False, cyclic=True)[0]
            ti = bf_transform(e, inv=True, cyclic=True)[0]
            r3 = 22 * row + 6
            m_tr = 4 * (6 + r3 + 3 * tf)
            if n3 >= lc:
                ab_tr = 2 * (6 + r3 + 10 * max(0, la - n3) + 3 * tf)
                tot = m_tr + ab_tr + (25 * n3 + 2) + 2 * (3 + 3 * ti + r3) + 2 * (8 * lc + 5) + 1346 + 28
                cands.append(ApplyPlan("dir3", e, n3, 1, tot))
            B = n3 - h
            if B > 0:
                nb = (lc + B - 1) // B
                ab_tr = nb * 2 * (6 + r3 + 3 * tf)
                tot = (m_tr + ab_tr + nb * (25 * n3 + 2) + nb * 2 * (3 + 3 * ti + r3)
                       + 2 * (8 * lc + 5 * nb) + 1346 + 28 + (3 * nb + 6) + 20 * nb)
                cands.append(ApplyPlan("fix3", e, n3, nb, tot))
    assert cands
    return min(cands, key=lambda c: (c.total, c.points))


@dataclass(frozen=True)
class OuterStep:
    degree: int
    level: int
    budget: int
    hgcd_ops: int
    apply: ApplyPlan
    driver_ops: int

    @property
    def total(self) -> int:
        return self.hgcd_ops + self.apply.total + self.driver_ops


def build_outer_steps() -> tuple[tuple[OuterStep, ...], int]:
    deg = ODD_DEGREE
    steps: list[OuterStep] = []
    min_k = (1 << HGCD_BASE_LEVEL) - 1  # 31
    while deg >= 2 * min_k + 1:
        chosen = None
        for lvl in range(HGCD_CAP, HGCD_BASE_LEVEL - 1, -1):
            k = (1 << lvl) - 1
            if 2 * k + 1 <= deg:
                chosen = (lvl, k)
                break
        if chosen is None:
            break
        lvl, k = chosen
        plan = best_apply_plan(deg + 1, k)
        steps.append(OuterStep(deg, lvl, k, HGCD_CACHE[lvl], plan, 200))
        deg -= k
    return tuple(steps), deg


OUTER_STEPS, TAIL_DEGREE = build_outer_steps()
assert TAIL_DEGREE > DMAX  # every gcd of degree <= 16 still first appears in classical tail!
CLASSICAL_TAIL_OPS = sum(16 * d + 27 for d in range(1, TAIL_DEGREE + 1)) + 1346 + 17 * 8 + 40
STAGE_D_FRAME = 1_646

STAGE_D_COMPONENTS = {
    "hgcd_calls": sum(s.hgcd_ops for s in OUTER_STEPS),
    "outer_applies": sum(s.apply.total for s in OUTER_STEPS),
    "outer_driver": sum(s.driver_ops for s in OUTER_STEPS),
    "classical_tail_and_norm": CLASSICAL_TAIL_OPS,
    "stage_frame": STAGE_D_FRAME,
}
STAGE_D = sum(STAGE_D_COMPONENTS.values())

# ---------------------------------------------------------------------------
# 5. Stages init, setup, A, B, E, F, G, trial_loop, plan_misses, output, offline
# ---------------------------------------------------------------------------
STAGE_B_LOOP = TRUNCATED_POINTS * (18 + 2 * LINE_EVAL_OPS) + 30_528 * 7 + 954 * 7 + 30 * 5 + 2 + 10 + 2
STAGE_B_TABLES = 10_000 + 19_000
STAGE_B_ALLOC_PLAN = 1_000 + 5_000
STAGE_B_INV = FULL_INV_O1
STAGE_B_CHECK = 4 + 1_291
STAGE_B = STAGE_B_LOOP + STAGE_B_TABLES + STAGE_B_ALLOC_PLAN + STAGE_B_INV + STAGE_B_CHECK


def stage_e_round(d: int = 16) -> int:
    s_d = d * (d + 1) // 2 + d * (d - 1) // 2 + (d - 2) + 2 * d * (d - 1)
    gcd_d = (2 * d - 1) * (3 * d + 9) + 2 * (2 * d + 1) + (254 * 5 + 76) + d
    return 68 + 3 + 253 * (s_d + 4) + 45 * 4 * d + 1 + gcd_d + 6


STAGE_E = Z_ISO_CAP * stage_e_round(16) + 1_000 + 200
STAGE_F = 18 * 47_012 + (1 << GRAEFFE_DEPTH) * (13 + 2 * LINE_EVAL_OPS) + 6 + 47_012
STAGE_INIT = 17_987
STAGE_SETUP = 4_910
STAGE_A = 1_228
STAGE_G = 1_000 + 10 * 2 * COMPRESSION + 32
TRIAL_LOOP = 1_012
PLAN_MISSES = 77_225
OUTPUT_ROWS = 3_390_080
OFFLINE_CAP = 1_000_000

LEDGER = {
    "init": STAGE_INIT,
    "setup": STAGE_SETUP,
    "A": STAGE_A,
    "B": STAGE_B,
    "C": STAGE_C,
    "D": STAGE_D,
    "E": STAGE_E,
    "F": STAGE_F,
    "G": STAGE_G,
    "trial_loop": TRIAL_LOOP,
    "plan_misses": PLAN_MISSES,
    "output_rows": OUTPUT_ROWS,
    "offline": OFFLINE_CAP,
}
N_MAX = sum(LEDGER.values())

# ---------------------------------------------------------------------------
# 6. Event-by-event two-ended first-fit allocator walk & exact footprint
# ---------------------------------------------------------------------------
@dataclass
class _Seg:
    start: int
    size: int
    live: bool
    name: str | None = None


class _PoolSide:
    def __init__(self) -> None:
        self.segs: list[_Seg] = []
        self.extent = 0

    def alloc(self, name: str, size: int) -> None:
        for i, seg in enumerate(self.segs):
            if not seg.live and seg.size >= size:
                rep = [_Seg(seg.start, size, True, name)]
                if seg.size > size:
                    rep.append(_Seg(seg.start + size, seg.size - size, False))
                self.segs[i : i + 1] = rep
                return
        self.segs.append(_Seg(self.extent, size, True, name))
        self.extent += size

    def free(self, name: str) -> None:
        hits = [s for s in self.segs if s.live and s.name == name]
        assert len(hits) == 1, (name, hits)
        hits[0].live = False
        hits[0].name = None
        merged: list[_Seg] = []
        for s in self.segs:
            if merged and not merged[-1].live and not s.live:
                merged[-1].size += s.size
            else:
                merged.append(s)
        while merged and not merged[-1].live:
            self.extent = merged[-1].start
            merged.pop()
        self.segs = merged


class ArenaWalk:
    def __init__(self) -> None:
        self.low = _PoolSide()
        self.high = _PoolSide()
        self.sizes: dict[str, tuple[str, int]] = {}
        self.peak = 0
        self.stage_peaks: dict[str, int] = {}
        self.event_count = 0

    def _rec(self, stage: str) -> None:
        self.event_count += 1
        live = sum(s.size for p in (self.low, self.high) for s in p.segs if s.live)
        ext = self.low.extent + self.high.extent
        self.peak = max(self.peak, ext)
        self.stage_peaks[stage] = max(self.stage_peaks.get(stage, 0), live)

    def alloc(self, stage: str, name: str, words: int, side: str = "L") -> None:
        assert name not in self.sizes
        sz = block_bytes(words)
        assert sz > 1_024, (stage, name, sz)
        (self.low if side == "L" else self.high).alloc(name, sz)
        self.sizes[name] = (side, sz)
        self._rec(stage)

    def free(self, stage: str, name: str) -> None:
        side, _ = self.sizes.pop(name)
        (self.low if side == "L" else self.high).free(name)
        self._rec(stage)


def hgcd_bump_peak(L_top: int) -> int:
    peak = 0
    def rec(L: int, cur: int) -> None:
        nonlocal peak
        peak = max(peak, cur)
        if L == HGCD_BASE_LEVEL:  # register-resident base_31 uses 0 bump words (124 output words returned in caller's M1/M2 slot)
            return
        n = 1 << (L - 1)
        rec(L - 1, cur)
        peak = max(peak, cur + 16 * n)
        rec(L - 1, cur + 12 * n)
        peak = max(peak, cur + 20 * n)
    rec(L_top, 0)
    return peak


def run_arena_walk() -> ArenaWalk:
    w = ArenaWalk()
    w.alloc("A", "g", TRUNCATED_POINTS, "L")
    w.alloc("B", "B-eval", TRUNCATED_POINTS, "H")
    w.alloc("B", "B-roots", 3_072, "H")
    w.free("B", "B-roots")
    w.free("B", "B-eval")
    w.alloc("C", "C-tables", 30 + 2 * TRUNCATED_NODES + 3_072, "L")
    w.alloc("C", "A-O2", TRUNCATED_POINTS, "L")
    w.alloc("C", "A-O1", TRUNCATED_POINTS, "H")
    w.alloc("C", "newton-ws", 4 * ELL + QUOT_POINTS, "H")
    w.free("C", "newton-ws")
    w.alloc("C", "k1-O1", TRUNCATED_POINTS, "L")
    w.free("C", "k1-O1")
    w.free("C", "A-O2")
    for idx, step in enumerate(OUTER_STEPS, 1):
        bump = hgcd_bump_peak(step.level)
        if bump > 0:
            w.alloc("D", f"D{idx}-hgcd", bump, "H")
            w.free("D", f"D{idx}-hgcd")
        m_words = 4 * (step.budget + 1)
        w.alloc("D", f"D{idx}-M", m_words, "H")
        w.alloc("D", f"D{idx}-Mspec", 4 * step.apply.points, "L")
        w.free("D", f"D{idx}-M")
        w.alloc("D", f"D{idx}-ABspec", 2 * step.apply.points, "H")
        w.free("D", f"D{idx}-ABspec")
        w.free("D", f"D{idx}-Mspec")
    w.free("D", "A-O1")
    w.free("D", "C-tables")
    w.free("D", "g")
    assert not w.sizes and w.low.extent == 0 and w.high.extent == 0
    return w


WALK = run_arena_walk()
POOL_GAP = 128
SLAB_AREA = 0
LATE_SLAB = 16_896
ARENA_BYTES = WALK.peak + POOL_GAP + SLAB_AREA + LATE_SLAB

# Exact code & static data (4 bytes per primitive instruction, explicitly counting EVERY emitted family!)
# 1. Stage-C top-7 straight-line bodies (4 fused bodies inlined + 8 standalone/pruned bodies + loads/stores/Horner glue):
TOP7_CODE_OPS = sum(v[0] for v in TOP_COMPILED.values()) + len(TOP_COMPILED) * 256
# 2. Stage-C MID7/MID5 (4 unrolled copies each, fwd + inv):
MID_CODE_OPS = 4 * 2 * (1_603 + 136 + 307 + 40)
# 3. Stage-C BOT6 (4 unrolled copies each of all 8 bottom variants):
BOT6_CODE_OPS = 4 * (1_670 + 1_992 + 2_119 + 2_631 + 774 + 838 + 1_862 + 2_120)
# 4. Stage-D block-form product bodies k = 1..7 (fwd + inv, general + pos-0 twiddle-1, 4 unrolled copies each):
BF_CODE_OPS = 4 * 2 * 2 * sum(2 * (1 << k) + 3 * k * (1 << (k - 1)) + 3 + (1 << k) + 4 for k in range(1, 8))
# 5. Stage-D straight-line register-resident base_31 (exact compiled length!) + node & apply bodies:
STAGE_D_CODE_OPS = BASE31_OPS + 8 * 22 + 8 * 20 + 4_096 + 8_192
# 6. Line program L_170 (170 ops) + Stage B/F loops (240 ops) + Stage E register-resident (1,100 ops):
STAGE_BEF_CODE_OPS = LINE_EVAL_OPS + 240 + 1_100
# 7. Core runtime (field arithmetic, reference Poseidon C(3)=279, allocator, drivers, Newton):
CORE_RUNTIME_CODE_OPS = 48_000
# Static data: 63 constants of L_170 + E0_0/c_opt/inv_c_opt/OUTSCALE_OPT + 8x32 root tables + 212 base literals + 8,192 B output buf + 128 B misc:
STATIC_DATA_BYTES = 63 * 32 + 160 + 256 * 32 + 212 * 32 + 8_192 + 128

CODE_AND_STATIC_BYTES = 4 * (
    TOP7_CODE_OPS + MID_CODE_OPS + BOT6_CODE_OPS + BF_CODE_OPS
    + STAGE_D_CODE_OPS + STAGE_BEF_CODE_OPS + CORE_RUNTIME_CODE_OPS
) + STATIC_DATA_BYTES
REGISTER_FILE_BYTES = (256 + 135) * WORD_BYTES  # 12,512 bytes
OFFLINE_WORKING_BYTES = 16 * WORD_BYTES + 64    # 576 bytes
STACK_BYTES = 65_536

FOOTPRINT_BYTES = ARENA_BYTES + CODE_AND_STATIC_BYTES + REGISTER_FILE_BYTES + OFFLINE_WORKING_BYTES + STACK_BYTES

RAW_TIME = (Decimal(N_MAX).ln() - Decimal(COMPRESSION).ln()) / Decimal(2).ln()
TIME_CLAIM = ceil_decimal(RAW_TIME, 5)
RAW_MEMORY = Decimal(FOOTPRINT_BYTES).ln() / Decimal(2).ln()
MEMORY_CLAIM = ceil_decimal(RAW_MEMORY, 5)
SCORE = TIME_CLAIM + max(Decimal(0), MEMORY_CLAIM - Decimal(20))


def run_algebraic_self_checks() -> None:
    rng = random.Random(20261206)
    # 1. Verify fused top-7 O1->O2 and O2->O1 register programs (n=120 and n=119 with leaf 119) over Pallas F_p!
    def eval_128(coeffs: list[int], s0: int) -> list[int]:
        return [sum(coeffs[e] * pow((s0 * pow(OMEGA_128, bitrev(j, 7), PALLAS_P)) % PALLAS_P, e, PALLAS_P)
                    for e in range(len(coeffs))) % PALLAS_P for j in range(120)]

    for key, n_in, src_s0, dst_s0, has_leaf in [
        ("FUSED_12_120", 120, S0_O1, S0_O2, False),
        ("FUSED_12_119", 119, S0_O1, S0_O2, True),
        ("FUSED_21_120", 120, S0_O2, S0_O1, False),
        ("FUSED_21_119", 119, S0_O2, S0_O1, True),
    ]:
        _ops, pk, insns, oregs = TOP_COMPILED[key]
        poly = [rng.randrange(PALLAS_P) for _ in range(n_in)]
        v_src = eval_128(poly, src_s0)
        v_dst_ref = [(128 * x) % PALLAS_P for x in eval_128(poly, dst_s0)]
        got = _SSA.run(insns, v_src[:n_in], pk, oregs)
        assert got[:120] == v_dst_ref
        if has_leaf:
            assert got[120] == v_src[119]

    # 2. Verify 64-point bottom block V^T V = 64 diag(1, c J) on O1 and O2!
    omega_64 = pow(PSI21, 1 << (21 - 6), PALLAS_P)
    for s_blk in (pow(PSI21, 274, PALLAS_P), pow(PSI21, 275, PALLAS_P)):
        c_inv = _inv(pow(s_blk, 64, PALLAS_P))
        pts = [(s_blk * pow(omega_64, bitrev(j, 6), PALLAS_P)) % PALLAS_P for j in range(64)]
        c = [rng.randrange(PALLAS_P) for _ in range(64)]
        v = [sum(c[r] * pow(pts[j], r, PALLAS_P) for r in range(64)) % PALLAS_P for j in range(64)]
        vt = [sum(v[j] * pow(pts[j], r, PALLAS_P) for j in range(64)) % PALLAS_P for r in range(64)]
        rec = [vt[0]] + [(c_inv * vt[64 - r]) % PALLAS_P for r in range(1, 64)]
        assert rec == [(64 * x) % PALLAS_P for x in c]

    # 3. Verify straight-line register-resident base_case(k=31) over Pallas F_p!
    a0 = [rng.randrange(PALLAS_P) for _ in range(62)] + [1]
    b0 = [rng.randrange(PALLAS_P) for _ in range(61)] + [rng.randrange(1, PALLAS_P)]
    out_m = _SSA.run(BASE31_INSNS, a0 + b0, BASE31_PEAK_REGS, BASE31_OREGS)
    m00, m01, m10, m11 = out_m[0:32], out_m[32:63], out_m[63:94], out_m[94:124]
    # Check adj(M) * [a0, b0]^T has degree <= 31 (top 31 coefficients vanish on both rows!)
    def pmul(u: list[int], v: list[int]) -> list[int]:
        res = [0] * (len(u) + len(v) - 1)
        for i, ui in enumerate(u):
            for j, vj in enumerate(v):
                res[i + j] = (res[i + j] + ui * vj) % PALLAS_P
        return res
    r0 = [(x - y) % PALLAS_P for x, y in zip(pmul(m11, a0), pmul(m01, b0))]
    r1 = [(x - y) % PALLAS_P for x, y in zip(pmul(m00, b0), pmul(m10, a0))]
    assert all(x == 0 for x in r0[32:]) and r0[31] != 0
    assert all(x == 0 for x in r1[31:]) and r1[30] != 0

    # 4. Core ledger & rounding assertions
    assert sum(LEDGER.values()) == N_MAX
    assert FOOTPRINT_BYTES == ARENA_BYTES + CODE_AND_STATIC_BYTES + REGISTER_FILE_BYTES + OFFLINE_WORKING_BYTES + STACK_BYTES
    assert TIME_CLAIM >= RAW_TIME and MEMORY_CLAIM >= RAW_MEMORY
    assert Decimal(2) ** TIME_CLAIM * COMPRESSION >= N_MAX
    assert Decimal(2) ** MEMORY_CLAIM >= FOOTPRINT_BYTES


def main() -> None:
    run_algebraic_self_checks()
    print("ALL ALGEBRAIC & LEDGER ASSERTIONS PASSED!")
    print("N_MAX =", f"{N_MAX:,d}")
    print("LEDGER:", {k: f"{v:,d}" for k, v in LEDGER.items()})
    print("STAGE_C_COMPONENTS:", {k: f"{v:,d}" for k, v in STAGE_C_COMPONENTS.items()})
    print("STAGE_D_COMPONENTS:", {k: f"{v:,d}" for k, v in STAGE_D_COMPONENTS.items()})
    print(f"OUTER_STEPS ({len(OUTER_STEPS)}, tail={TAIL_DEGREE}):")
    for s in OUTER_STEPS:
        print(f"  n={s.degree:6d} L={s.level:2d} k={s.budget:6d} hgcd={s.hgcd_ops:13,d} apply={s.apply.total:11,d} ({s.apply.kind}, e={s.apply.log_row}, N={s.apply.points}, nb={s.apply.blocks})")
    print(f"STAGE_PEAKS: {WALK.stage_peaks} | events={WALK.event_count} | pool_peak={WALK.peak:,d}")
    print(f"ARENA={ARENA_BYTES:,d} CODE_STATIC={CODE_AND_STATIC_BYTES:,d} REG={REGISTER_FILE_BYTES:,d} OFF={OFFLINE_WORKING_BYTES:,d} STACK={STACK_BYTES:,d}")
    print(f"FOOTPRINT={FOOTPRINT_BYTES:,d}")
    print(f"RAW_TIME={RAW_TIME}")
    print(f"TIME_CLAIM={TIME_CLAIM} | RAW_MEMORY={RAW_MEMORY}")
    print(f"MEMORY_CLAIM={MEMORY_CLAIM} | NORMALIZED_SCORE={SCORE}")


if __name__ == "__main__":
    main()
```
