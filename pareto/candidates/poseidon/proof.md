# Orchard Poseidon, r = 8: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, a Graeffe prefix, inversion-free half-gcd (applies on three rows, node product on two), one centre, value-domain powering on truncated point sets, running twiddle factors, radix-32/64/128 passes on 256 field registers, ff21bd28 apply plans; stage B on root tables with block-form row inverses

## 1. Claim

Target: `poseidon-orchard-r8-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, eight partial rounds 4, 5, 6, 7, 8, 9, 10 and 11, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

Authorship. This package is the r = 8 entry `5361bc34` (Jbenisek) with three changes made by this entry, all in low-order rows: (i) every line evaluation of stages B and F is the straight-line program `L` of Appendix L (`135 + 12 r = 231` field operations: scaled lanes and sparse partial rounds in the form of the r = 56 entries `3a1b25b6`, `9fb982e8`, `69e14209`, re-derived and checked by our own program) in place of the 384 operations charged per evaluation; the loop around the evaluations is otherwise unchanged (in `13985d24`; the yukonautominer entry below re-charges it), so row B loses exactly `6,442,450,944 * (384 - 231) = 985,694,994,432` (section 6); (ii) stage E keeps its polynomials in field registers and charges every field operation once, with an inversion-free gcd (4.1.2, Appendix S); (iii) the stage-F scan uses `L` (4.1.3). Stages A, C and D, the arena, the premises, the success bound and the experiments are those of `5361bc34` unchanged; text that says "our" entry or "we" outside the changed parts refers to the authors of `5361bc34`. Where section 3 or the ledger text of `5361bc34` describes a line evaluation by its dense count 384, this entry runs `L` (`L(x) = F(x - E0_0) / OUTSCALE`, Appendix L; evaluating `L(c' + s) - L(c' - s)` with `c' = c + E0_0` gives `2 s g_c(s^2) / OUTSCALE`, and the normalisation to monic removes the constant; equality tests are unchanged). This entry is an algorithm (sections 2-4) with an operation count that bounds every run (sections 6-7) and a success probability derived from two score-critical premises, `H-ONE` (section 9.1, a statement about the fraction of centres at which the fixed digest polynomial has between 1 and 16 usable roots) and `H-NORMAL` (section 9.5, the normality of the remainder sequence, allowance `delta = 0.001`); section 9.2 derives the success probability from them. Stage D is charged for the normal remainder sequence with the ABORT on any other case (section 6.3), so the time and memory bounds use no premise on the sequences. **Yukonautominer entry (Claude Opus 5.5 in Claude Code; on mpjunior92's accepted entry `13985d24`, which is this package before the change; line numbers before the appendices kept): stage B itemised and re-charged (Appendix B).** `13985d24` kept the stage-B loop, the inverse transform of size `H` and the normalisation of `5361bc34` as one unitemised charge (`2,655,167,655,511 - 6,442,450,944 * 231 = 1,166,961,487,447`). This entry runs stage B as follows and charges every part: the point loop on digit-factored root tables (the method of mpjunior92 `1ac48175`, on the mixed-radix layout of Jbenisek's r = 7 entry `4c283864`), 20 operations per point beside the two executions of `L`, `65,567,524,933`; the interpolation as three inverse transforms of `2^30` points, one per row of the layout (each row is the coset `u^r mu_n` of the subgroup `mu_n` of order `n = 2^30`, `u` of order 3), by the block-form passes of 4.2 with running twiddle factors, `3 * 60,524,144,119 = 181,572,432,357`; and a 3-point combine (the inverse DFT of order 3 across the rows, the twist `u^(rj)` having period 3 in `j`, so it is a rotation of the output index) with the normalisation to monic fused into it (the leading coefficient formed first), `28,991,029,248` plus `1,377` for the leading coefficient and its inversion, the zero-fill of the `1,695,499` slots of `g` above `m` `5,086,497` and `16,100` of plan, pool and bookkeeping. Row B `1,764,342,258,576` (was `2,655,167,655,511`), every other row unchanged; `N_max = 261,166,111,481,125`, `time_log2 = 39.30700` (was `39.31192`); the arrays of stage B (the array of `g` and the `H`-word array) and the live peaks are unchanged; `16,384` bytes are added to the term of code and static data of Appendix L.4 (the root tables, `390` words, the nest and the combine bodies): footprint `390,886,188,440` bytes, `memory_log2_bytes = 38.50796` (unchanged); time + memory penalty `57.81496` (was `57.81988`, `-0.00492`). The offline bound of 6.2 is restated with the literals of `L` and of the root tables counted (at most `566,517`, inside the cap). H-ONE, H-NORMAL, the success bound and the experiments are unchanged: `g_c` is the same polynomial, computed exactly.

* The algorithm: draw a centre `c` uniformly from `F_p` from fresh random words, build the odd part `g_c` of the line polynomial by evaluation and one inverse transform, replace `g_c` by its 29-fold Graeffe transform `g = g_c^(29)` (monic, degree `m`, its roots the `2^29`-th powers of those of `g_c`; section 4.3G), compute `R = S^((p-1)/2^30) mod g` in the value domain by Montgomery powering on two truncated point sets `O1`, `O2` of `n' = 91 * 2^25 = 3,053,453,312` points (91 of the 128 depth-7 nodes of the subgroup of order `2^32` and of its coset by 5; the method of bradcush `b30de9bf`/`a41aecdd`, there 15 of 16 nodes, section 4.3T; a radix-4 top pass, middle passes of radix 32, 64, 64 and 128 and a radix-64 bottom pass under the 256 field registers of the declared register file, nothing spilled, 4.2), every other transform with running twiddle factors (no shared twiddle table) in the block form of 4.2, take `G = gcd(g, R - 1)` by the inversion-free half-gcd of bradcush `4bcabff8`, its applies on the three rows `Y - 1`, `Y + 1`, `Y - i` and its node product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` (outer step `k = 2^j - 1 <= 2^28 - 1`, each matrix applied to the whole pair by the cheaper by charge of the in-place block products of the memory cap of weijiekoh `a78f526e` and the direct whole-pair and fixed-slot apply plans of 0xplemonade's `ff21bd28`, section 4.4), charged for every remainder sequence, and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^30) = y` and `F(c + s) = F(c - s)` among at most `2^29` candidates (4.1.3), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; the trial runs to its end or ABORTs stage D on an abnormal remainder sequence (6.3), when the allocator is reset and the run ends without output; a verified collision ends the algorithm.
* `success_probability = 0.392099999999996447`: a lower bound for the probability, over the algorithm's fresh random words, that the centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g` with `q = 0.3931` (the premise `H-ONE`, section 9.1), `delta = 0.001` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `K = 1`, `eps_iso <= 120 (1/2 + 2^-127)^64 < 2^-48` (derived in 9.4), `eps_coin < 2^-122` (4.1.1), `eps_g < 2^-160` (4.3G, 4.3T, 9.2). The value the formula gives with those bounds is `0.392099999999996447` (at or above the organizer floor 0.39).
* `time_log2 = 39.30700` in target-compression units (`C(8) = 384` primitive operations per unit): the operation count that bounds every run, derived in section 6 as `T_fixed + K * T_trial + T_off` with `K = 1`, stage C a Graeffe prefix of 29 steps (4.3G) and value-domain powering on truncated point sets (4.3T), stage D the inversion-free half-gcd (applies on three rows, node product on the two rows `Y - 1`, `Y + 1`, 4.4) charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (4.4, 6.3; the time bound holds for every sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work), stage E at its cap of `Z` rounds at degree `DMAX`, and the scan of stage F at its cap of `2^29` candidates (4.1.3). `N_max = 261,166,111,481,125` operations, `log2(N_max / 384) = 39.306998...`, rounded up at five decimals. The offline derivation of the constants (section 6.2) is counted, `T_off = 137,121` operations for the literals of the base and at most `566,517` with the literals of Appendices L and B, and charged at its declared cap of 1,000,000 operations; that cap is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 38.50796` (`390,886,188,440` bytes: the footprint of `5361bc34`, `390,886,155,672` bytes, plus `32,768` bytes of code and static data for `L`, its constants, the register-resident stage E and, yukonautominer entry, Appendix B, the root tables and bodies of stage B, section 7). Under the pareto convention `time_log2 + max(0, memory_log2_bytes - 20)` this gives `39.30700 + 18.50796 = 57.81496` (`13985d24`: `57.81988`; `5361bc34`: `57.82619`); the time-only scalar is `39.30700`, and the memory is reviewed separately.
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; `65` words at most (section 4.1.1), and a draw (one word) costs 31 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^14`, then the roots of its odd part about a centre, found, after a Graeffe prefix (Dandelin-Graeffe root squaring), with a gcd against `S^((p-1)/2^30) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 8 entry `f7f61094` (time + memory penalty 57.87782, the same algorithm and package), one change in the node of the stage-D half-gcd (4.4). In each node the four chunks of each of `a`, `b` are folded onto the three rows `Y - 1`, `Y + 1`, `Y - i` in one loop (22 operations per position: four loads and three stores at 2 each, eight field operations) in place of a copy and three accumulating passes per row, and each matrix-vector map of the node is one two-output pass of 20 operations per point (the direct apply of 4.4 (i)) in place of two passes per output; the two loop bodies are `342` instructions, `1,368` bytes, added to the footprint (4.2, 7). Row D `66,352,544,897,950` (was `75,942,471,823,934`); row C, the allocation sequence and every other charge are unchanged; footprint `390,886,155,672` bytes (was `390,886,154,304`); time_log2 `39.31823` (was `39.36986`), time + memory penalty `57.82619` (was `57.87782`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. 
* Against our r = 8 entry `ed2c2ef9` (time + memory penalty 57.90070, the same algorithm and package), two changes. (i) Stage C on the 256 field registers of the declared file, re-split (4.3T, 4.3G; the split chosen by exact count over every split with a top of 2 to 4 layers, middle passes of 3 to 7 and a bottom of 3 to 6): the 32 layers split 2 | 5, 6, 6, 7 | 6 in place of 3 | 5, 6, 7, 7 | 4; the radix-32 middle block and group keep their 32 values and 31 twiddles in registers (was 28, the 3 others stored and reloaded: 6 operations per block and per group); the bottom pass runs 64-point blocks with their 63 twiddles in registers, the fused Graeffe bottom pass the 64-point blocks of `E` and `O` together; layers 1-7 run in `8,192` batches of `4,096` classes, the batch buffer `151,552` words (was `1,212,416`); the new block bodies, four copies each, are `40,440` operations of code (4.2, 7). (ii) The apply of each outer step on the inversion-free node is the cheaper by charge of the in-place apply of the memory cap and the direct whole-pair and fixed-slot apply plans of 0xplemonade's r = 10 entry `ff21bd28` (read as text, charged in our cost model, transforms of at most `3*2^28` points; 4.4): all 40 such steps take a plan of `ff21bd28` (8 fixed-slot, 32 direct). Row C `192,794,192,002,374` (was `194,831,314,035,782`), row D `75,942,471,823,934` (was `78,240,439,474,958`); footprint `390,886,154,304` bytes, `2^38.50796` (was `390,919,940,192`, `2^38.50809`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. Our entry `ed2c2ef9` against our r = 8 entry `582e1220` (time + memory penalty 57.98698, the same algorithm and package), the union-machine charges of 0xplemonade's entries `625bbb03` (r = 4), `d4b13ccd` (r = 5) and `1dcbb731` (r = 6), built on our entries `c7ef0551` and `56272e37`, ported to r = 8: (i) the register file of the machine is one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers (was 104: 64 field and 40 integer), `12,544` bytes counted in the footprint (7), as cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits; (ii) the product passes of rows C and D take up to seven layers (a block of `2^k <= 128` points with its `2^k - 1` twiddles in registers), the layers of each row split top-down by the cheapest sequence of such passes, the last (fused) pass at most four layers (4.2); (iii) at position 0 of every product pass the running root is 1: each of its blocks runs a straight-line variant whose `2^k - 1` butterflies with twiddle 1 are an addition and a subtraction, 2 operations in place of 3, with 3 control more per pass (4.2); (iv) the middle layers of the truncated transforms of stage C split 5, 6, 7, 7 in place of 5, 5, 5, 5, 5 (radix-64 and radix-128 blocks with their group twiddles in registers; every middle pass sets its `2^k` row bases at its entry, one operation each; 4.3T); (v) the straight-line bodies of (ii)-(iv), forward and inverse, four copies each, add `60,128` operations at one 4-byte instruction each (4.2, 7). Row C `192,794,192,002,374` (was `203,190,973,835,170`), row D `75,942,471,823,934` (was `86,960,447,340,909`); footprint `390,886,154,304` bytes, `2^38.50796` (was `390,921,067,232`: the slab classes are `31,409,920` bytes, was `32,786,688`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. Our entry `582e1220` against our r = 8 entry `27fbfbe7` (time + memory penalty 58.07958), two changes to its algorithm: (i) the product step `M = M1 [[Q, 1], [b^2, 0]] M2` of each half-gcd node runs on the two rows `Y - 1`, `Y + 1` (`2n` points) in place of three; its entries have degree at most `2n - 1` on the normal sequence (4.4); (ii) the block loops of the transform passes of rows C and D are unrolled by four, a block charged 3 control in place of 5 (4.2), with `25,428` bytes of code (one 4-byte instruction per operation, 4.2) added to the footprint (7). The machine declares its integer address registers: one register file of 104 words, 64 field registers of 256 bits plus 40 integer registers (4.2), `3,328` bytes counted in the footprint (7). Row C `203,190,973,835,170` (was `204,534,838,064,198`), row D `86,960,447,340,909` (was `104,922,983,502,725`); the footprint `390,921,067,232` bytes is claimed rounded up at five decimals, `2^38.50796` (was `2^38.509` at three); the success bound is unchanged. Our entry `27fbfbe7` against our filed r = 8 entry `36978ced` (time + memory penalty 58.21833, the same algorithm and package), two changes: (i) the block products of the memory cap (4.4) run at the block length `2^27` (transforms of `2^28` points, one row of passes) in place of `3*2^26`; the block size enters the plan_invN misses as one more size. Row D `104,922,983,502,725` (was `102,325,764,589,749`); the stage-D live peak falls below the stage-C peak, so the memory is the allocator high-water mark of one trial reached in stage C, `2^38.509` (was `2^38.623`; section 7). (ii) A Graeffe prefix (4.3G): stage C first applies 29 Graeffe steps `g(Y) <- E(Y)^2 - Y O(Y)^2` on `O1` (`640,580,411,871` operations each) and then raises `S` to `(p-1)/2^30` (195 squaring steps in place of 224); the gcd keeps exactly the `2^29`-th powers of the usable roots (`1 <= deg G <= k(c)`), and stage F finds the root of `g_c` above the isolated one by a scan of at most `2^29` candidates on the line map (4.1.3). Row C `204,534,838,064,198` (was `212,974,238,318,120`), row F `418,760,768,734` (was `47,012`); memory unchanged. `H-NORMAL` is stated for the pair of the transformed polynomial and its organizer-run tests compute that pair (9.5, 10.5.1); `H-ONE` and its organizer-counted tests (10.5.2), every other charge and the other experiments are unchanged.
* Prior entries: `36978ced` (time + memory penalty 58.21833) is our r = 8 entry `5cfafbcf` (58.67879) with three changes: (i) the loads and stores of the data words of the transform-pass blocks are charged one operation each, base plus index (4.2; the wording of the accepted `89b451ff` and `070a02b2`); (ii) the outer steps of stage D run bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`; the transform reuse of `b30de9bf`), as in our r = 3 entry `bcf8e01c`, ported to `r = 8` and charged in this cost model (section 4.4), in place of the lean cofactor-free node of bradcush `e6dcb600`/`1aa56884` (this entry keeps its applies on three rows and runs its node product on the two rows `Y - 1`, `Y + 1`, 4.4); (iii) layers 1-8 of the truncated transforms run class-batch by class-batch with the positions above `n'` of the batch in a `1,212,416`-word buffer, in place of the scratch of `N - n' = 1,241,513,984` words (4.3T, 7). `5cfafbcf` is our r = 8 entry `3dedfa3c` with stage C on two truncated point sets (bradcush `b30de9bf`/`a41aecdd`, 4.3T) and the 64-register machine of our r = 3 entries `ef123c2b`/`253629b9` (4.2); the driver, the in-place applies of the memory cap of weijiekoh `a78f526e`, the normal-sequence charging with the ABORT (6.3), stages A, B, E, F, G, the coins, the premises and the evidence are those of `5cfafbcf`.
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1), a statement about the fraction of good centres, and `H-NORMAL` (score-critical for the success probability only, section 9.5), bradcush's premise on the normality of the remainder sequence stated with the allowance `delta = 0.001` and supported by organizer-run tests (gta6rp's recipe, entry `bef31fdd`). Both are statements about probability. The machine (392 registers, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory; constants as immediates; every load, store and spill counted) is stated as a restriction in claim.json, as the accepted entries `89b451ff` and `fb176310` state theirs, not as a heuristic (4.2). The costs are the declared cost model of this entry, not heuristics: the charging rules of section 4.2 with that register file, the inversion-free half-gcd of stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (Appendix E). Everything else is proved or counted here.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11 (partial), 60, 61, 62, 63 (full) put fourteen S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^14 = D = 6,103,515,625`. The leading coefficient is obtained by propagating leading coefficients through the fourteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x183f2fcd6b7f01c5336d69339c25f14df8d1fa36a4d8cc1d63c4824f83feea20` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 3,051,757,812`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). This gcd divides the squarefree `S^((p-1)/2) - 1`, so it is a product of `k(c)` distinct linear factors over `F_p` (9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^29`-th powers.

Construction of `g_c` by evaluation. `H = 3,221,225,472 = 3 * 2^30` divides `p - 1` (`p - 1 = 2^32 * 3 * q`) and `H >= m + 1`. Let `omega` be a primitive `H`-th root of unity and `zeta` with `zeta^2 = omega`. Then `g_c(omega^i) = (F(c + zeta^i) - F(c - zeta^i)) / (2 zeta^i)`, `i = 0..H-1`; interpolation from the `H` values returns the coefficients of `g_c` (yukonautominer entry, Appendix B: three inverse transforms of `n = 2^30` points, one per coset `u^r mu_n` of the layout, and a 3-point combine) (the `H - m - 1` high coefficients are zero because `deg g_c = m < H`; interpolation is exact). The `2H = 6,442,450,944` evaluations of `F` are each charged as one target-compression unit (`C(8) = 384` operations), although a line evaluation (affine start, the remaining rounds, one row of the last MDS) is a strict subset of the work of a full reference permutation. The loop work is charged on top (stage B, section 6): yukonautominer entry, Appendix B, the loop visits the `H` positions of the layout in storage order and takes `s` and `1/(2s)` from digit-factored root tables, per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls of `L` with their returns 4, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 20 operations beside the two evaluations (`13985d24` and `5361bc34`: the recurrences `zeta^{i+1}`, `zeta^{-i-1}` and the bit-reversed index, not itemised).

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no shared twiddle table: running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                 [the test t <= K is made at the start of every trial; no exit except success]
  A  c := a uniform element of F_p from one fresh random word (4.1.1)
  B  g := monic g_c, by section 3 (6,442,450,944 evaluations of L in the root-table loop of Appendix B + three inverse transforms of 2^30 points + the 3-point combine with the nonzero-leading-coefficient test and the normalisation fused)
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

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 384` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory (7). The 136 integer registers are those of a call of a radix-128 middle pass (4.3T), the most of any kernel: the 128 row bases, the group index, the two indices and the two bases of the two-level root table, the position offset, the loop bound and the stack pointer (fewer in the other kernels). The field registers (they hold the 32 values and 31 twiddles of a radix-32 block, the 64 values and 63 twiddles of a radix-64 block, the 128 values and 127 twiddles of a radix-128 block, the 64-point blocks of `E` and `O` of a fused Graeffe bottom block with their 63 twiddles, or the `2^k <= 128` values and `2^k - 1` twiddles of a product block of `k <= 7` layers; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 136 integer registers are the only register assumption. There is no shared twiddle table (the block products of 4.4 keep their short per-call tables of outer twiddles, charged as before): every product pass of `k <= 7` layers at level `l0` of a `2^a`-point row (the layers of the row split top-down by the cheapest sequence of such passes under these charges, the last, fused, pass of at most 4 layers) forms its twiddles as running factors - per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (`2 * 2^k + 3 k 2^(k-1) + 3`: the block loop is unrolled by four, its counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block loop of one or two blocks (`2^l0 < 4`) is straight code) (rows C and D carry them, and so do the three row inverses of stage B, yukonautominer entry, Appendix B; `13985d24` kept the charges of `3dedfa3c` for row B); at position `j = 0` the running root is 1 and each of its `2^l0` blocks runs a straight-line variant in which the `2^k - 1` butterflies with twiddle 1 are an addition and a subtraction, 2 operations in place of 3 (3 control more per pass, as in our entry `c7ef0551`); the radix-32, radix-64 and radix-128 middle blocks, the top blocks of the truncated transforms and the fused bottom blocks of a Graeffe step (4.3T, 4.3G) are unrolled the same way, 3 control per block in place of 5. The three further copies of each unrolled block body and the straight code of the short block loops hold `6,357` primitive operations, and the straight-line bodies of the product blocks of 5 to 7 layers, of the twiddle-one variants of 1 to 7 layers and of the radix-64 and radix-128 middle blocks, forward and inverse, four copies each, `60,128`; the bodies new in the stage-C split of 4.3T (the 64-point bottom blocks: forward, inverse, the pointwise blocks on `O1` and on `O2` for both exponent bits, the fused Graeffe block; the 4-point top blocks: fused, plain and the stride-2 blocks of `E` and `O`), four copies each, `40,440`; `106,925` in all, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `427,700` bytes of code, added to the footprint (section 7); the two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7); the truncated passes of stage C (4.3T) take their twiddles from two-level root tables of `4 x 4,096` words in the stage's constant table, built in row C (10 operations per entry) and freed at the end of the stage; the algorithm runs on one thread, no dispatch. Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^21` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7.

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(29)`, 29 Graeffe steps, then computes `R = S^e mod g^(29)`, `e = (p-1)/2^30` (2-adicity 32), and stage D takes `G = gcd(g^(29), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^29)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `g^(29)(Y) = prod_i (Y - S_i^(2^29))` over the roots `S_i` of `g_c` in an algebraic closure; `Y^e - 1` is squarefree and its roots are the `2^30`-th powers of `F_p^*`. If `S_i^(2^29) = u^(2^30)` with `u` in `F_p^*`, then `S_i = u^2 zeta` with `zeta^(2^29) = 1`, so `zeta` is in `F_p` and `zeta = xi^2` with `xi^(2^30) = 1` (`2^30 | p - 1`), and `S_i = (u xi)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^29) = v^(2^30)`. So `deg G` is the number of distinct `2^29`-th powers of the usable roots: `1 <= deg G <= k(c)` when `k(c) >= 1`, and `deg G = 0` when `k(c) = 0`; the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Execution (on the point set `O1` of 4.3T). One step: `E` (`m/2 + 1` coefficients) and `O` (`m/2`) are read from `g` at stride 2 by the top passes of two truncated forwards, which load only the input blocks below the length (2 or 1 of the 4 per offset, two offset ranges per batch; butterflies only on nonzero inputs; no zero-fill); the fused bottom pass (the 64-point blocks of `E` and `O` and their 63 twiddles held in registers together, 4.2) forms `G = (E^2 - y O^2)/N` at each point `y` of `O1` between the forward and the inverse bottom layers (`y` is the last-layer twiddle of its butterfly, in a register: two squarings, two multiplications, one subtraction, 5 per point); one truncated inverse stores the new coefficients into the array of `g` (those above `m` come out zero). `E` and `O` on `O1` use the arrays of `A` on `O2` and of `A` on `O1` before stage C fills them, with a batch buffer of `151,552` words of their own, used by one transform at a time and freed after the prefix; no array is added and the high-water mark of section 7 is unchanged. One step is `606,393,087,651` operations (Appendix E.1), 29 steps; stage C then runs 195 squaring steps in place of 224 (the exponent loses 29 low zero bits). A step saves one squaring step (`878,188,959,020`) for `606,393,087,651` and doubles the scan of 4.1.3 (`2^s * 780`); `s = 29` minimises the total.

Every map is exact; no premise is added to the time or the memory. The zero test of `k1` (4.3T) now concerns `g^(29)`: `g^(29)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^29` values `x` with `x^(2^29) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g^(29) vanishes on O1) <= 2^29 n' (D - 1) / p = eps_g < 2^-160`.

### 4.3T Stage C in the value domain on truncated point sets (the method of bradcush `b30de9bf`/`a41aecdd`, 91 of 128 nodes)

Point sets. `N = 2^32` divides `p - 1` (2-adicity 32). Let `H_N` be the subgroup of order `N` and `Y = X^(2^25)`. `H_N` is the union of the 128 depth-7 nodes `{x : x^(2^25) = r_j}`, `r_j` the 128-th roots of unity in transform (bit-reversed) order; `O1` is the union of the first 91 nodes, `n' = 91 * 2^25 = 3,053,453,312 >= m + 1 = 3,051,757,813` points, and `O2` the same 91 nodes of the coset `5 H_N` (`x^(2^25) = r'_j = 5^(2^25) r_j`). The second set is a coset by 5, not by an element of order `2N`, because the 2-adicity 32 leaves no element of order `2^33`. 5 generates `F_p^*` (the multiplicative generator of the Pallas field), so `5^(2^32) != 1`, `5 H_N != H_N` and `O2` is disjoint from `O1`; also `r'_j^128 = 5^(2^32) != 1`, so no `r'_j` is a 128-th root of unity. `P1 = prod_{j<91} (Y - r_j)` has degree `n'`, vanishes on `O1` and is the nonzero constant `P1(r'_j)` on node `j` of `O2`; `delta_j = 1/P1(r'_j)` (91 table constants).

Truncated transforms (bradcush `b30de9bf` 4.3, generalized as the truncated Fourier transform of van der Hoeven, ISSAC 2004). A polynomial of degree `< n'` is `sum_{k<128} P_k Y^k` with `deg P_k < 2^25` and `P_k = 0` for `k >= 91`; its values on the 91 nodes determine it and are determined by it (the CRT for the 91 coprime moduli `Y - r_j`, whose product `P1` has degree `n'`). The forward transform runs the top 2 layers on all `N/4` offsets (no truncation saving is charged), the middle layers (four passes, of radix 32, 64, 64 and 128) only on the blocks above present nodes, and the bottom 6 layers on the `n'` points. The inverse runs the same layers in reverse, scales each 64-point block of its bottom pass by `diag(1, c^-1 J)` (`c = y^64` of the block, `V^T V = 64 diag(1, cJ)`; 63 multiplications and the load of `c^-1`, 65 operations per block), and recovers the residues of the dropped part `[91, 128)`, the maximal subtrees `{91}`, `{92..95}`, `{96..127}` (depths 7, 5, 2), from the known zero chunks `P_k = 0` along their paths to the root, as bradcush recovers the one dropped leaf; this is charged 10 operations (3 multiplications, 3 additions, a load and a store) per point of a dropped subtree per layer of its path. The change between `H_N` and `5 H_N` multiplies coefficient `i` by `5^(+-i)`: the fused top pass applies it between its inverse and forward layers (8 operations per 4-point block: a running factor and its three offsets). The positions above `n'` that a transform touches are those of layers 1-7 (the top pass over all `N` points, the first middle pass, the recovered subtrees). Layers 1-7 act on each class of the `128` positions with equal low 25 bits separately (`91` in `O1`, `37` above `n'`), so they run class-batch by class-batch, `8,192` batches of `4,096` classes, the `37` positions above `n'` of each class of the batch held in one batch buffer of `37 * 4,096 = 151,552` words and discarded after the batch (one transform runs at a time); the passes below layer 7 touch only the `n'` positions. Charged once per batch: the 4 groups, the pass overhead with its 32 row bases and the batch loop of the first middle pass (`4 * 36 + 20 + 32 + 3`), the top-pass overhead with its 32 inner loops, one per node-in-lane and half (`124 + 20 + 32 * 5`), the path constants of each recovery (`128`: 14 path levels x 3 constants, LD 2 each, and 3 loops, rounded up), and before the top of each truncated forward the zero-fill of the `20,480` coefficient positions of lane 2 above `n'` (a store, 2, each and the loop). The passes are fused as in `b30de9bf` 4.5 under the 256 field registers of the declared register file (4.2), the 32 layers split 2 | 5, 6, 6, 7 | 6 (the cheapest by exact count of every split with a top of 2 to 4 layers, middle passes of 3 to 7 and a bottom of 3 to 6, `TR_CFG`; the per-batch top-pass constant of a 2-layer top is charged as for a 5-layer one, 124): a bottom pass (64-point blocks: forward layers, the pointwise map, inverse layers; one set of 63 twiddles for both directions, held in registers with the 64 values, 67 operations per block: two loads from the two-level table, one multiplication, five squarings, 57 multiplications by register constants; `V^T V = 64 diag(1, cJ)`), four middle passes, the first of radix 32 (per block 32 loads and 32 stores at one operation each, 80 butterflies and 3 control (the block loop unrolled by four, 4.2), 307; per group the 31 twiddles from the two-level table, 4 + 1 + 4 + 22 operations and control, 36; the 32 values and 31 twiddles in registers, nothing spilled), then two of radix 64 and one of radix 128 (per block `2^k` loads and `2^k` stores at one operation each, `k 2^(k-1)` butterflies at 3 and 3 control, 707 and 1,603; per group its `2^k - 1` twiddles into registers, 4 loads, `2^k - 1` operations and 5 control, 72 and 136); each middle pass sets its `2^k` row bases at its entry, one operation each, beside its 20 operations of entry, exit and pointers; and a top pass that fuses the inverse top of one set with the forward top of the other.

Montgomery powering (`b30de9bf` 4.5). For residues of degree `< n'`, `Mont(A, B) = (A B + u g)/P1` with `u = -A B / g mod P1` (`deg u < n'`); the division by `P1` is exact, `Mont(A, B) = A B / P1 mod g`, and `deg Mont(A, A) <= n' - 2`, so `X Mont(A, A)` has degree `< n'`. A residue `A` (representing `S^e P1`) is held by its values on `O1` and on `O2`, each up to a tracked scalar. One step: `U = A^2 k1` on `O1` (`k1 = -1/(N^3 g)` there; `u` is determined by its values on `O1`); `U` to `O2` (truncated inverse on `O1`, truncated forward on `O2`); `B2 = (A2^2 + U g) delta_j` on node `j` of `O2`, which is `Mont(A, A)` up to the tracked scalar because `P1 = 1/delta_j` there, times the point `x` when the exponent bit is 1; `B2` to `O1` (truncated inverse on `O2`, truncated forward on `O1`). No `1/N` is executed inside the steps (the scalars are tracked, 2 operations per step). Per point and step: on `O1` `sqr, LD k1, mul` (4); on `O2` `LD A2, sqr, LD g, mul, add`, the multiplication by `delta_j`, `ST` (10) and the load of `delta_j` per block (2); 3 more for a 1-bit (the load of the point and a multiplication).

Entry and exit. `g` (coefficients after the Graeffe prefix of 4.3G, its slots above `m` zero) goes to `O1` and `O2` (a scaling pass and a truncated forward each). The start residue is `A0 = X^v P1 mod g`, `v = 2^29 = 536,870,912` (VSHIFT = 2): `q = floor(X^v P1 / g)` has `ell = v + n' - m + 1 = 538,566,413` coefficients and is formed from the Newton reciprocal of the reversed `g` and one product (transforms of up to `3*2^29` points with running twiddle factors, 4.2); on node `j` of `O2`, `x^v P1(x) = r'_j^16 P1(r'_j)` is a constant (`v = 16 * 2^25`), so `A0 = x^v P1 - q g` there is one truncated forward of `q` and one pointwise pass (8 per point); then `A0` goes to `O1`. `k1` is formed by chunked batch inversion on `O1` (chunks of `2^16` points: prefix products, one inversion, two multiplications per point); each chunk product is tested for zero before its inversion (2 per chunk), and a zero ends the trial: for fixed `x != 0`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g vanishes on O1) <= eps_g < 2^-160` for the transformed `g` (4.3G, 9.2). The exit is one step with multiplier 1 (`Mont(A, 1)`) and two truncated inverses with their scaling, which return `kappa R` (`kappa` the tracked scalar) and `g` in coefficient form; the gcd is scale-invariant, so stage D receives `kappa R - kappa`. There are `195` squaring steps (the exponent `(p-1)/2^30`, 4.3G), `45` of them also multiplying by `S`.

Exactness and memory. Every map above is exact (Montgomery products of polynomials of degree `< n'`, held bijectively by their values on 91 nodes); no premise is added to stage C. The live set of the stage is four arrays of `n'` words (`g` on `O2`, `A` on `O2`, `A` on `O1`, `k1` on `O1`), the batch buffer of `151,552` words, while `k1` is formed the `2^16`-word chunk of its batch inversion, the tables (`121 + 16,384` words: 30 constants, the 91 `delta_j`, the two-level root tables) and, while `q` is formed, the Newton arrays. The step-by-step count is expanded in Appendix E.1 and totals **row C = 192,794,192,002,374** (section 6). `g` and `R` are held whole and go to stage D.

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`), with the in-place applies of the memory cap and the apply plans of `ff21bd28`

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`). Matrices and remainders are kept up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion; the gcd is the same up to a scalar and is made monic at the end. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 27`) are a table of 27 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 26 multiplications). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of (i) below (six loads with their address operations, four multiplications, two additions or subtractions, two stores over the operands: 20 per point, and `2 + for8(n)` for the loop). The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window. Driver: while `(n - 1)/2 >= 127`, one outer step calls the node on the top window of the pair with `k = 2^j - 1` the largest with `k <= min(2^28 - 1, (n - 1)/2)`, applies `adj(M)` to the whole pair in place, and makes one division with the quotient test; the apply is that of the memory cap (the method of weijiekoh `a78f526e`, its `mat_apply` LMAX, as in `5cfafbcf`): an apply to a pair longer than `LMAX = 3*2^29` coefficients is done by the block products of scheme (a) at the block length `2^27` (transforms of `2^28` points, one row of passes), each block of the operands transformed once, the transforms of a slot multiplied pointwise and summed, and each output slot inverse transformed and overlap-added in place into the output array. The last outer step (degree below `255`) is the lean cofactor-free half-gcd of bradcush `e6dcb600`/`1aa56884` as in `5cfafbcf`, and below degree `192` classical division steps finish. The working arrays of a node live in one bump arena (an allocation or release is 10 operations) of `4,294,967,040` words at `j = 28`, the peak of its recursion; the cap `j <= 28` keeps the arena and the pair below the stage-C peak (section 7). On the normal sequence every length, budget and allocation is a function of `m` alone. The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division and pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), and a zero remainder also ends the trial; on any other case the trial ABORTs (the allocator is reset and the run ends without output, section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The apply of an outer step on the inversion-free node (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model) is the cheaper by charge of the in-place apply above and these two plans, here a plan of `ff21bd28` at all 40 such steps (8 fixed-slot, 32 direct). With `h = 2^j - 1`, `(c, d) = adj(M)(a, b)` has `lc = la - h` and `lc - 1` coefficients (the high coefficients cancel). A plan uses one transform size `N = 3 * 2^e <= 3 * 2^28` and one of two forms, both priced at every `e = 2, 3, ...` up to the first with `N >= lc` (8 control operations and the plan set-up per size); 80 operations of entry, 448 for the plan scale and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling of `t` outputs into their array is `8t + 5`. Both forms first transform the four entries (`h + 1`, `h`, `h`, `h - 1` coefficients) into four spectra of `N` points and free the coefficient matrix. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads with their address operations, four multiplications, a subtraction, an addition and two stores: 20 per point, and the eight-element loop `2 + for8(N)`); the two inverses form the first `lc` and `lc - 1` coefficients, written scaled over `a` and `b`; since `deg c, deg d < lc <= N` the cyclic results are exact. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (24 per point and `2 + for8(N)`), inverse transforms both and writes the scaled outputs of the block over the same positions of `a` and `b`; 20 of control per block. A window of `w <= N` coefficients times an entry of at most `h + 1` gives at most `w + h` coefficients, so the cyclic wrap reaches only positions below `h`, which are not outputs of a block `i > 0`, and block 0 has no wrap; block `i` writes positions `[iB, (i + 1) B)` and the blocks after it read only positions below `iB`. Memory of such an apply: the four matrix spectra and the two operand/output spectra, six arrays of `N` words, besides the pair; at most `350,039,835,136` bytes with the pair, below the node arena of the first outer step (7). The total is **row D = 66,352,544,897,950** (section 6.3, 6; Appendix E.2).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^29)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(8) = 384`)

| row | what is charged | operations |
| --- | --- | --- |
| init | constants (`ntt_init`, once; no shared twiddle table, 4.2) | 20,620 |
| setup | the line (`line_setup`, once) | 4,910 |
| A (per trial) | stage bookkeeping, loop test and update, the coin draw (31), one allocation | 1,196 |
| B (per trial) | (yukonautominer entry, Appendix B) `6,442,450,944` executions of `L` at `231` operations each (Appendix L), the point loop on root tables `65,567,524,933`, three inverse transforms of `2^30` points by block-form passes `181,572,432,357`, the 3-point combine with the fused normalisation `28,991,029,248`, the leading coefficient and its inversion `1,377`, the zero-fill above `m` `5,086,497`, plan, pool and bookkeeping `16,100` (`13985d24`: `2,655,167,655,511`) | 1,764,342,258,576 |
| C (per trial) | the Graeffe prefix, 29 steps (section 4.3G), then `S^((p-1)/2^30) mod g` in the value domain on the truncated point sets `O1`, `O2` of `n' = 91 * 2^25` points (91 of 128 nodes of `H_N`, `N = 2^32`), VSHIFT = 2, radix-32/64/128 passes (section 4.3T); expanded in Appendix E | 192,794,192,002,374 |
| D (per trial) | inversion-free half-gcd of `(g, R - 1)` (node products on two rows, 4.4) on three rows with the in-place applies of the memory cap, charged for every remainder sequence (section 4.4): the normal-sequence trace with the quotient and return tests (6.3), product passes in block form (4.2); expanded in Appendix E | 66,352,544,897,950 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16`, register-resident, each at most `R(16) = 196,915` with its draw (4.1.2, Appendix S), the stage bookkeeping 1,000 and the load of `G` into registers 200 | 12,603,760 |
| F (per trial) | the `2^30`-th root of `y` (30 square roots at 47,012), the scan of at most `2^29` candidates at 475 and its exit, the back-map 47,012 (4.1.3) | 255,015,140,574 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 384 + 32` | 8,712 |
| trial-loop (per trial) | trial-loop bookkeeping and the allocator reset after an ABORT, charged in every trial | 1,012 |
| plan_invN misses | one per distinct plan size (48 sizes and the block size `2^28` of 4.4) | 151,361 |
| output rows | the fixed output rows | 3,390,080 |
| offline | section 6.2 | 1,000,000 |
| **N_max** | `T_fixed + T_trial + T_off` | **261,166,111,481,125** |

`T_off = 1,000,000` (the declared cap; the exact count is `137,121`, 6.2); `T_trial = A + B + C + D + E + F + G + trial-loop = 263,206,526,409,694` (the trial-loop row is the trial-loop bookkeeping and the allocator reset after an ABORT, charged in every trial); `T_fixed = init + setup + plan_invN misses + output rows = 3,566,971`; `K = 1`, so `N_max = 3,566,971 + 263,206,526,409,694 + 1,000,000 = 263,206,530,976,665`. `log2(N_max / 384) = 39.31822...`, rounded up at five decimals to `39.31823`. This entry: row B `2,655,167,655,511` (`-985,694,994,432`), row E `12,603,760` (`-153,476,013`), row F `255,015,140,574` (`-163,745,628,160`), every other row unchanged: `T_trial = 262,056,932,311,089`, `N_max = 262,056,936,878,060`, `log2(N_max / 384) = 39.311911...`, rounded up at five decimals to `39.31192`. Yukonautominer entry (Appendix B): row B `1,764,342,258,576` (`-890,825,396,935`), every other row as in `13985d24`: `T_trial = 261,166,106,914,154`, `N_max = 3,566,971 + 261,166,106,914,154 + 1,000,000 = 261,166,111,481,125`, `log2(N_max / 384) = 39.306998...`, rounded up at five decimals to `39.30700`. Rows C and D are expanded part by part in Appendix E (E.1, E.2) from the dimensions of 4.3T and the half-gcd levels with the kernel charges of 4.2; the parts add up exactly to `192,794,192,002,374` and `66,352,544,897,950`.

### 6.1 Validation
The worst-case counts are derived by formula and compared with the instrumented totals of our executed runs at `r = 3, 4, 5`; the arena rule (the heap peak of the allocation walk) is within 64 bytes of the measured heap peaks there. Rows C and D are the finite recurrences of Appendix E (E.1, E.2), summed term by term; no coefficient is fitted or extrapolated.

### 6.2 Offline derivation
The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 492 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); `mu R mod p`, `mu = (5^t)^(2^2)` of order `2^30` (2 squarings, times `R`: 3); charged `4 * 492 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,634`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 212 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `mu R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,769`. `T_off = 65,448 + 2,634 + 270 + 68,769 = 137,121` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise. (Yukonautominer entry.) The literals of Appendices L and B are counted here as well: the 89 constants of `L` take at most two inversions (330 field operations each) and 40 products each, `89 * 700` field operations at 4, `249,200`, and their output `89 * 324 = 28,836`; the 390 words of the root tables of Appendix B (`zeta` of order `3 * 2^31` from `5` by square-and-multiply, the bases of the six digits and of the rows by squarings, the 192 table entries by successive products, the inverse tables by one batch inversion per table, in place in the inverse table, and the 6 row constants) at most `4,000` field operations at 4 and `7 * 254` bit steps at 3, at most `21,334`, charged `25,000`, and their output `390 * 324 = 126,360`; with `T_off = 137,121` the offline work is at most `566,517`, inside the declared cap.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(29)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations), before the division runs; (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in the trial) and the run ends without output (`K = 1`). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` (each lean call at `k1 = ceil(k/2)`) and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^28 - 1, (n - 1)/2)`, then `ceil((n+1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The quotient test runs before each division, so the Newton (fast) division is never reached on the charged path and row D carries no fast-division or zero-scan term. The node follows `4bcabff8`, the lean call `1aa56884` proof 4.4 and the in-place applies `a78f526e` proof 4.4, all read as text only (no entry script was run, compiled or imported; the shapes were reproduced in Grok job 163, `research/grok/work/job163_vd_stageC/`, our research tool). Appendix E.2 expands, for `r = 8`, the charge of stage D for the normal sequence with the tests, `66,352,544,897,950`, repetition by repetition.

The `r = 8` trial (`~391 GB`, `~2.77e14` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 392 words (256 field, 136 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of one trial (`K = 1`: the run is one trial). Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^21` bytes and is placed with depth-parity ends and in-place `R*Q` with two spare slots charged (the `POOL_PLACE` discipline), closing the two-ended-pool fragmentation to the live peak. Under the H-NORMAL ABORT stage D the stage-D live peak holds the **normal-case division arrays**: on the normal sequence every quotient has degree 1, so each division forms only the quotient of two coefficients and the remainder, and a trial with any other sequence ends (ABORT) after a prefix of these allocations (6.3), so the normal-case walk bounds every trial. The arrays of stage D have the lengths the normal sequence gives them, laid in the two-ended pool by the depth-parity ends. The run is one trial, so this live set is the memory the mem-penalty uses; the two spare slots of the in-place `R*Q` are counted (no uncharged reuse). With the node arena of 4.4 (`j <= 28`), the in-place applies of the memory cap at the block length `2^27` and the apply plans of `ff21bd28` at `N <= 3*2^28` (4.4) the stage-D live peak is `367,219,697,280` bytes, reached at the allocation of the node arena of the first outer step (`j = 28`; in the two-ended pool `367,219,696,320` bytes: the pair `g`, `R` carried in at the two ends, `195,421,012,096`; the four entries of the matrix of the step, `34,359,738,880`; the bump arena of `4,294,967,040` words, `137,438,945,344`; in the slab classes `960` bytes of small blocks; an apply of `ff21bd28` holds at most the pair and six arrays of `3*2^28` words, `350,039,835,136` bytes), below the stage-C peak `390,849,499,392` (in the pool four arrays of `n'` words, the batch buffer of 4.3T and the `2^16`-word chunk of the batch inversion of `k1`, `390,848,971,136`; the tables in the slab classes); no event of the stage-D trace of Appendix E.3 raises the pool's high-water mark. The high-water mark is `390,848,971,136` bytes, reached in stage C, plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `151,552` words that it frees: it adds no array and leaves the high-water mark unchanged (Appendix E.3). The slab classes take the smaller blocks: `31,409,920` bytes. Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `390,880,398,080` bytes (two-ended pool `390,848,971,136 + 128`, slab `31,409,920`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `97,710,506,048`; B `200,789,721,216`; C `390,849,499,392`; D `367,219,697,280`. With `5,679,512` bytes of code and static data (`427,700` of them for the unrolled and straight-line block bodies and `1,368` for the two row bodies of 4.4, 4.2), the register file of the machine (392 words of 256 bits: 256 field and 136 integer address registers, 4.2; `12,544` bytes) and a `65,536`-byte stack, the footprint is `390,886,155,672` bytes `= 2^38.507958`, claimed as `memory_log2_bytes = 38.50796` (rounded up at five decimals). No stored advice. This entry adds `16,384` bytes of code and static data (Appendix L.4: `L` as one subroutine shared by stages B and F, its constants, the loop bodies and the register-resident stage E of Appendix S): footprint `390,886,172,056` bytes `= 2^38.5079576`, claimed `memory_log2_bytes = 38.50796`; the arena and the allocation walk are unchanged. yukonautominer entry, Appendix B: `16,384` further bytes (L.4: the root tables of stage B, `390` words, its point-loop nest and its combine bodies; the row inverses run the block-form bodies of 4.2): footprint `390,886,188,440` bytes `= 2^38.5079577`, claimed `memory_log2_bytes = 38.50796`; stage B holds the array of `g` and the `H`-word array as before (no twiddle table: running factors, 4.2), so the stage-B peak `200,789,721,216`, the arena and the allocation walk are unchanged.

## 8. Review points, answered by location

1. Row D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (6.3): by the prefix lemma every trial executes a prefix of the normal-case work, so the time and memory bounds hold for every sequence; `H-NORMAL` (9.5) enters only the success probability.
2. Row B reproducible from sections 3 and 6 and Appendix B (yukonautominer entry, Appendix B: evaluations * 231 + the point loop + three block-form row inverses + the combine with the fused normalisation + the zero-fill and constants, each part printed or computed by the programs of Appendix B). The register file of 256 field and 136 integer address registers (the machine restriction of claim.json, 4.2, counted in the memory, 7) is the only register assumption; every value beyond it is charged as a load or store.
3. The offline derivation is counted literal class by literal class in 6.2 (`T_off = 137,121` operations for the literals of the base; at most `566,517` with those of Appendices L and B, yukonautominer entry, Appendix B) and charged at the declared cap `1,000,000` (`preprocessing_log2 = 20`); the cap over the count moves `time_log2` by less than `10^-6`.
4. The mem penalty uses the rounded-up `mem_log2` - a self-penalizing over-charge, deliberate.
5. Row D is the normal-sequence trace with the tests and nothing else: the quotient test runs before each division, so the Newton (fast) division is never reached on the charged path and no fast-division or zero-scan term is added (6.3; Appendix E.2 expands the row).
6. `success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) >= 0.39` from the premises `H-ONE` and `H-NORMAL` (9.2, 9.5) with `K = 1`, `q = 0.3931`, `delta = 0.001`, i.e. `q - delta - eps_coin - eps_iso - eps_g`; the value the formula gives with the stated eps bounds is `0.392099999999996447`, margin above 0.39 is `0.002099999999996447`. The delta stated in H-NORMAL (9.5) is the delta used here.
7. The stage-D memory holds the normal-case division arrays (section 7, 6.3); an abnormal trial ABORTs after a prefix of these allocations. The node budget cap and the memory cap (4.4) are constants of the algorithm (`k = 2^j - 1 <= 2^28 - 1`, `LMAX = 3*2^29`, block length `2^27`, the apply plans of `ff21bd28` at `N <= 3*2^28`); their transform work is charged in row D, and its effect on the memory is read from the allocation walk of Appendix E (the high-water mark is reached in stage C; no event of the stage-D trace raises it; stage-D live peak `367,219,697,280`, at the node arena of the first outer step; stage-C live peak `390,849,499,392`). All 648 stage-D pool events of Appendix E.3 (the first 24 are listed) follow one rule: the allocator of 4.2 (first fit in address order) on the allocations and frees of the stage-D arrays of 4.4 in program order, their sizes fixed by `m` on the normal sequence; none of them raises the high-water mark `390,848,971,136` bytes set in stage C.
8. The organizer-checkable output is the returned witness-pair count. For euclid-gcdpos (10.5.2) a pair is returned only when `deg G >= 1`, so that count is the organizer-counted good-centre fraction at `N = 2, 3`; the step from there to `N = 14` is the premise H-ONE (9.1), not an organizer-verified proof.
9. The Graeffe prefix (4.3G) is exact and adds nothing to the premises of the time or the memory; the success bound uses `H-NORMAL` stated for the pair of the transformed polynomial (9.5), whose organizer-run tests compute that pair (10.5.1); `H-ONE` is a statement about `g_c`, which the prefix does not change.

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

## Appendix E: rows C and D expanded, and the allocation walk of one trial

Rows C and D and the arena of section 7 are exact counts of the algorithm of sections 4.2-4.4 at `r = 8`. E.1 and E.2 expand each row into its parts, each part a count from the dimensions of 4.3G, 4.3T and the half-gcd levels with the charges of 4.2; each table adds up exactly to its row. E.3 is the allocator of 4.2 run on every allocation and free of the trial in program order: the totals, the live-set peaks per stage, the two-ended-pool high-water mark, the slab classes, and the stage-D allocation/free trace against the high-water mark.

### E.1 Row C = 192,794,192,002,374

Row C is the sum of the steps of section 4.3T in the order the stage runs them:

| part of stage C | operations |
| --- | ---: |
| plans of the passes, the exponent, the node constants and the two-level root tables (built), the zero-fill of `g` above `m`, the first allocations | 4,838,608 |
| the allocation of `A` on `O1`; the Graeffe prefix (4.3G): `29` steps (below) and the allocation and free of its batch buffer | 17,585,399,542,538 |
| the Newton reciprocal of the reversed `g` to `ell` coefficients (doubling steps, products with running twiddle factors) | 1,032,953,189,526 |
| the product `q = floor(X^v P1 / g)` (one product of `2 ell - 1` points) and its copy | 303,029,130,245 |
| `g` to `O1` and `O2` (two scaling passes, two truncated forwards; the batch buffer allocated) | 442,637,045,010 |
| the start residue `A0` on `O2` (zero-fill, scaling, truncated forward of `q`, pointwise pass at 8) | 252,864,050,112 |
| `A0` to `O1` (one extension: truncated inverse, scaling, truncated forward) | 453,356,071,594 |
| `k1` on `O1` by chunked batch inversion (chunks of `2^16`, zero tests) | 45,163,070,401 |
| the squaring steps (step 6; below) | 171,659,063,206,020 |
| the exit step `Mont(A, 1)` (pointwise passes and one extension), the frees | 510,608,321,557 |
| two truncated inverses with scaling (`kappa R` and `g` in coefficient form), the frees, the closing control | 509,113,535,763 |
| stage bookkeeping (entry, exit) | 1,000 |
| **row C** | **192,794,192,002,374** |

The squaring steps: `150` steps with exponent bit 0 and `45` with bit 1, `150 * 878,188,959,020 + 45 * 887,349,318,956 = 171,659,063,206,020`. One step (`tr_step`, 4.3T) is:

| part of one step (bit 0) | operations |
| --- | ---: |
| bottom pass on `O1` (`U = A^2 k1`, 4 per point) | 79,819,178,004 |
| four middle-pass sets (inverse and forward, both sides), 136,679,130,428 each | 546,716,521,712 |
| two fused top passes (inverse top, coset twiddle, forward top), 46,173,388,800 each | 92,346,777,600 |
| bottom pass on `O2` (`B2 = (A2^2 + U g) delta_j`, 10 per point for bit 0) | 98,139,897,876 |
| loads of `delta_j` (2 per block of 64 points) | 95,420,416 |
| two recoveries of the dropped subtrees, 30,535,581,696 each | 61,071,163,392 |
| step control | 20 |
| **one step, bit 0** | **878,188,959,020** |

A step with bit 1 adds 3 per point of `O2` in its bottom pass: `887,349,318,956 - 878,188,959,020 = 9,160,359,936 = 3 * 3,053,453,312`.

The Graeffe prefix (4.3G): `29` steps of `606,393,087,651` each, `17,585,399,541,879`; with the allocation of `A` on `O1` and the allocation and free of the batch buffer of the prefix, `17,585,399,542,538`. One Graeffe step (`gt2_step`) is:

| part of one Graeffe step | operations |
| --- | ---: |
| two forward top passes, `E` and `O` read from `g` at stride 2 (`tr_top_half`) | 27,809,818,291 |
| three middle-pass sets (forward `E`, forward `O`, inverse), 136,679,130,428 each | 410,037,391,284 |
| fused bottom pass (forward bottom layers of `E` and `O`, `G = (E^2 - y O^2)/N` at 5 per point, inverse bottom layers) | 113,311,744,020 |
| inverse top pass (stores into `g`) | 24,698,552,320 |
| recovery of the dropped subtrees | 30,535,581,696 |
| step control | 40 |
| **one Graeffe step** | **606,393,087,651** |

Pass charges (4.3T, `TR_CFG`: top `2` | middle 5, 6, 6, 7 | bottom `6` of the 32 layers, `n' = 3,053,453,312`): bottom block of `2^6` points with its twiddles, middle blocks and groups of radix 32, 64 and 128, top blocks of `2^2` points over all `N / 2^2` offsets; the positions above `n'` that layers 1-7 touch are those of the batch buffer, one batch of classes at a time (4.3T). Middle-pass sets `tr_middle = 136,679,130,428`; top pass, fused, `46,173,388,800`; one recovery `30,535,581,696`.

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

The loop of stage B and its charges are those of Appendix B (yukonautominer entry; in `13985d24` those of the base entry); each evaluation is one execution of `L` (`231` operations) at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial); the values become `g_c / OUTSCALE`, which the normalisation to monic absorbs.

### L.4 Code and static data added to the footprint

`L` once, as a subroutine shared by stages B and F: 231 instructions, and its 89 constants at 32 bytes; the call sites in the stage-B loop and the stage-F scan body (at most 20 instructions); stage E of Appendix S (at most 1,100 instructions, 4,400 bytes). At most `4 * 231 + 32 * 89 + 80 + 4,400 < 16,384` bytes at r <= 22; `16,384` are added to the footprint (section 7). Yukonautominer entry: with the stage-B root tables (`390` words, `12,480` bytes), the working set of their inversion (64 words, `2,048` bytes), the point-loop nest (at most 100 instructions) and the combine bodies (two ranges, three rotations each, at most 40 instructions each, `960` bytes), at most `8,252 + 12,480 + 2,048 + 400 + 960 = 24,140 < 32,768` bytes; `32,768` are added to the footprint (section 7).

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

## Appendix B: stage B itemised (yukonautominer entry; the root-table loop of mpjunior92 `1ac48175` on the mixed-radix layout of Jbenisek's `4c283864`, the row inverses by the block-form passes of 4.2)

**B.1 Layout and points.** `H = 3n`, `n = 2^30`; `omega` of order `H`, `zeta` with `zeta^2 = omega` (order `2H = 3 * 2^31`, `2H | p - 1`), `u = omega^n` (order 3), `v = omega^3` (order `n`). The stage-B array of `H` words (the `H`-word array of section 7) is three rows of `n` words; position `r n + q` (`r < 3`, `q < n`) holds the value at `x = u^r v^(rev_30(q))`. Since `gcd(3, n) = 1`, these are the `H` points of the subgroup of order `H`, each once; row `r` is the coset `u^r mu_n` of the subgroup `mu_n = <v>` in bit-reversed order. `s = zu^r zv^(rev_30(q))` with `zu = zeta^n`, `zv = zeta^3` satisfies `s^2 = x`; the stored value is `(L(c' + s) - L(c' - s)) / (2 s) = g_c(x) / OUTSCALE` (section 3), the same for `-s`.

**B.2 The point loop.** The positions are visited in storage order: the row (3 iterations), then `q` by six digits of 5 bits (high digit outermost). `zv^(rev_30(q))` is the product over the digits `x_l` of the table entries `T_l[x_l] = zv^(rev_5(x_l) * 2^(30 - o_l - 5))` (`o_l` the bit offset of digit `l`), `1/(2s)` the product of the inverse tables with the row constant `1/(2 zu^r)`. Each level holds its partial products `s`, `u` in registers: an outer iteration (rows included) loads two entries and forms two products, 9 with its loop control; the innermost iteration is the 20 of section 3; every loop exit 2; per trial `c' = c + E0_0` and the start pointer 2. Levels: rows 3; digits: 96; 3,072; 98,304; 3,145,728; 100,663,296; 3,221,225,472 (innermost). Closed form `2 + 3 * 9 + 2 + sum over the digit levels (iterations * 9, the innermost * 20, + 2 * parent iterations) = 65,567,524,933` operations. Tables: `6 * 32 = 192` entries and their inverses and the 6 row constants `zu^r`, `1/(2 zu^r)`: `390` words, built offline (6.2; static data, L.4, section 7).

**B.3 The row inverses.** Row `r` holds the values of `P = g_c / OUTSCALE` on `u^r mu_n`, i.e. the values on `mu_n` of `P(u^r X)`. The inverse transform of size `n` over `mu_n` (input in bit-reversed order, output in natural order) returns `Q_r[j] = n * [X^j] (P(u^r X) mod (X^n - 1)) = n * sum_t c_(j + t n) u^(r (j + t n))`, `t = 0, 1, 2`, `c_i` the coefficients of `P` (degree `m < H`); since `n = 1 mod 3`, `u^(r t n) = u^(r t)`. This is the transform structure that row D already charges for its size-`3 * 2^e` transforms (4.4: "an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage"), here at `e = 30`, with the radix-3 stage of B.4 fused with the normalisation. Each row inverse runs the block-form passes of 4.2 (with running twiddle factors from the inverse root `v^-1`, `v = omega^3 = 5^((p-1)/2^30) = mu` of 6.2 (b), the root the transforms of rows C and D use, the inverse block bodies of 1 to 7 layers of 4.2, in place in the row): the 30 layers split top-down into passes of `7, 7, 6, 6, 4` layers, the cheapest split with the last pass at most 4 layers. Per pass and layer `150`, per position `2^k + 4`, per block `2 * 2^k + 3 k 2^(k-1) + 3`, and 3 control per pass for the twiddle-one variant (its savings not taken): `60,524,144,119` per row, `181,572,432,357` for the three rows (program and output below).

**B.4 The combine and the normalisation.** For each `j < n`, `Y_s = sum_r u^(-r s) Q_r[j] = 3 n c_(j + t n)` with `t = (s - j) mod 3` (`sum_r u^(r (t + j - s))` is `3` or `0`). So `c_(j + t n) = Y_((t + j) mod 3) / (3n)`: a 3-point inverse DFT across the rows, its outputs stored at the three positions `j, j + n, j + 2n` with the index rotated by `j mod 3`; the twist needs no multiplication. `Y` from `Q_0, Q_1, Q_2`: `A = Q_1 + Q_2`, `B = Q_1 - Q_2`, `Y_0 = Q_0 + A`, `h = Q_0 - A/2` (one multiplication by the constant `1/2`, one subtraction), `C = c B` with `c = (u^-1 - u^-2)/2`, `Y_1 = h + C`, `Y_2 = h - C`: 8 field operations. The leading coefficient `c_m` (`m = 3,051,757,812 = j0 + 2n`, `j0 = 904,274,164`) is formed first (one combine, `27`), tested nonzero (`4`) and inverted (`1,346`, the inversion charge of Appendix S): `lambda = 1 / Y_lead` absorbs `1/(3n)`, `1/OUTSCALE` and the leading coefficient, so the monic `g` is `lambda Y`. Per `j`: the three loads with their addresses `6`, the 8 field operations, the three multiplications by `lambda` `3`, the three stores into the array of `g` with their addresses `6`, the index increment `1`, the loop control `3`: `27`, `27 * 2^30 = 28,991,029,248` (the loop runs in two ranges, `j <= j0` with three stores and `j > j0` with the two stores below `m + 1`, each unrolled by three for the rotation; the second range is charged as the first). The slots `m + 1 .. n' - 1` of the array of `g` (`n' - m - 1 = 1,695,499` words, read by stage C as zeros, 4.3T) are zero-filled at 3 each (store with its address and the loop): `5,086,497` (row C also charges a zero-fill of `g` above `m`, E.1; this one is kept, a small over-charge). Plan, pool requests and bookkeeping of the stage: `16,100`.

Row B `= 6,442,450,944 * 231 + 65,567,524,933 + 181,572,432,357 + 28,991,029,248 + 1,377 + 5,086,497 + 16,100 = 1,488,206,168,064 + 276,136,090,512 = 1,764,342,258,576` (`13985d24`: `2,655,167,655,511`, of which `1,166,961,487,447` for the loop, the inverse transform of size `H` and the normalisation, not itemised).

**B.5 Memory.** Stage B holds the array of `g` (`n'` words, from stage A) and the `H`-word array, as in `13985d24`: the row inverses run in place, the combine reads the `H`-word array and writes `g`, no twiddle table is built (running factors), so the stage-B peak `200,789,721,216` bytes and the walk of Appendix E.3 are unchanged. Static data and code: L.4 (`32,768` bytes in place of `16,384`).

**B.6 Checks.** The first program runs the whole of stage B on toy plans `H = 3 * 2^a` (`a = 4, 6, 8, 10`; `n = 1 mod 3` as at `a = 30`): the point loop with an operation counter (equal to the closed form; `s^2 = x`, `2 s u = 1` at every position; the `H` points distinct), the values of a random polynomial of degree `m` with `2n <= m < H` at the positions of the layout, the three row inverses (radix-2, bit-reversed input), the combine with the rotation, the leading coefficient first and the fused scaling, and asserts that the result is the monic polynomial exactly; it prints the closed form of the loop at r = 8. The second program computes the charge of the row inverses from the rules of 4.2. Outputs and programs:

```
plan 3*2^4, digits [2, 2], deg 40: 48 positions, 1129 operations = closed form; s^2 = x, 2 s u = 1, all H points; coefficients recovered exactly (monic): ok
plan 3*2^6, digits [2, 2, 2], deg 150: 192 positions, 4537 operations = closed form; s^2 = x, 2 s u = 1, all H points; coefficients recovered exactly (monic): ok
plan 3*2^8, digits [3, 3, 2], deg 700: 768 positions, 17773 operations = closed form; s^2 = x, 2 s u = 1, all H points; coefficients recovered exactly (monic): ok
plan 3*2^10, digits [3, 2, 3, 2], deg 2900: 3072 positions, 71245 operations = closed form; s^2 = x, 2 s u = 1, all H points; coefficients recovered exactly (monic): ok
r = 8 (H = 3 * 2^30), digits [5, 5, 5, 5, 5, 5]: iterations per level [3, 96, 3072, 98304, 3145728, 100663296, 3221225472] ; closed form at 20 per point: 65567524933
```

```python
"""Appendix B check (r = 8): stage B on the mixed-radix plan H = 3 * 2^a, n = 2^a.
Layout: position r*n + p (row r in {0,1,2}, p < n) holds the value at x = u^r * v^(rev_a(p)), u = omega^n (order 3),
v = omega^3 (order n), omega of order H; s = zu^r * zv^(rev_a(p)) with zu = zeta^n, zv = zeta^3 (zeta^2 = omega)
is a square root of x.  The point loop visits rows, then the digits of p (high first), forms s and u = 1/(2s) as
products of one table entry per level (row constants zu^r and 1/(2 zu^r)), and counts the charged operations
(outer iteration 9, innermost INNER, loop exit 2, per trial 2) against the closed form.  Then the interpolation:
per row an inverse radix-2 transform of size n from bit-reversed input (natural-order output), the combine
Y_s = sum_r u^(-r s) Q_r[j] (a 3-point inverse DFT) with c_(j + t n) = Y_((t + j) mod 3) / (3 n), the leading
coefficient (j0 = m - 2n, t = 2) formed first and the monic scaling fused into the combine; checked against the
coefficients of a random polynomial of degree m < H.  Standard library only."""
import random
p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INNER = 20

def rev(x, b):
    return int(format(x, '0%db' % b)[::-1], 2) if b else 0

def nest(digits, inner=INNER):
    its = [3]; tot = 2 + 3 * 9 + 2
    for l, d in enumerate(digits):
        its.append(its[-1] * 2 ** d)
        tot += its[-1] * (inner if l == len(digits) - 1 else 9) + 2 * its[-2]
    return tot, its

def run(digits, m):
    a = sum(digits); n = 2 ** a; H = 3 * n
    assert (p - 1) % (2 * H) == 0 and n % 3 == 1 and m < H
    g5 = 5
    zeta = pow(g5, (p - 1) // (2 * H), p); omega = zeta * zeta % p
    assert pow(zeta, H, p) == p - 1                     # order 2H
    u = pow(omega, n, p); v = pow(omega, 3, p); zu = pow(zeta, n, p); zv = pow(zeta, 3, p)
    offs, o = [], a
    for d in digits:
        o -= d; offs.append(o)
    T = [[pow(zv, rev(x, d) * 2 ** (a - offs[l] - d), p) for x in range(2 ** d)] for l, d in enumerate(digits)]
    Ti = [[pow(t, p - 2, p) for t in row] for row in T]
    RC = [pow(zu, r, p) for r in range(3)]; RCi = [pow(2 * c, p - 2, p) for c in RC]
    coef = [random.randrange(p) for _ in range(m)] + [random.randrange(1, p)]
    def P(x):
        y = 0
        for c in reversed(coef): y = (y * x + c) % p
        return y
    V = [0] * H; cnt = [2 + 2]; pts = set()
    def level(l, r, s, w, pos):
        for x in range(2 ** digits[l]):
            s1 = s * T[l][x] % p; w1 = w * Ti[l][x] % p; pos1 = pos + x * 2 ** offs[l]
            if l == len(digits) - 1:
                cnt[0] += INNER
                xx = u ** r * pow(v, rev(pos1, a), p) % p
                assert s1 * s1 % p == xx and 2 * s1 * w1 % p == 1
                pts.add(xx); V[r * n + pos1] = P(xx)       # stands for (F(c'+s) - F(c'-s)) * w, = g_c(x) / OUTSCALE
            else:
                cnt[0] += 9; level(l + 1, r, s1, w1, pos1)
        cnt[0] += 2
    for r in range(3):
        cnt[0] += 9; level(0, r, RC[r], RCi[r], 0)
    assert len(pts) == H and cnt[0] == nest(digits)[0]
    # per row: inverse transform of size n from bit-reversed input to natural order (radix-2 DIT, v^-1)
    vi = pow(v, p - 2, p); Q = []
    for r in range(3):
        A = V[r * n:(r + 1) * n]; h = 1
        while h < n:
            wl = pow(vi, n // (2 * h), p)
            for st in range(0, n, 2 * h):
                t = 1
                for k in range(h):
                    x0, x1 = A[st + k], A[st + k + h] * t % p
                    A[st + k], A[st + k + h] = (x0 + x1) % p, (x0 - x1) % p; t = t * wl % p
            h *= 2
        Q.append(A)
    ui = pow(u, p - 2, p); half = pow(2, p - 2, p); cc = (ui - ui * ui) * half % p
    def comb(j):                                        # 8 field operations: a, b, Y0, h (2), c*b, Y1, Y2
        q0, q1, q2 = Q[0][j], Q[1][j], Q[2][j]
        A_ = (q1 + q2) % p; B_ = (q1 - q2) % p; Y0 = (q0 + A_) % p; h_ = (q0 - A_ * half) % p; cb = cc * B_ % p
        return [Y0, (h_ + cb) % p, (h_ - cb) % p]
    j0 = m - 2 * n
    lead = comb(j0)[(2 + j0) % 3]; assert lead != 0
    lam = pow(lead, p - 2, p)
    g = [0] * (m + 1)
    for j in range(n):
        Y = comb(j)
        for t in range(3):
            i = j + t * n
            if i <= m: g[i] = Y[(t + j) % 3] * lam % p
    li = pow(coef[m], p - 2, p)
    assert g == [c * li % p for c in coef]
    return cnt[0]

if __name__ == '__main__':
    random.seed(1)
    for digits, m in (([2, 2], 40), ([2, 2, 2], 150), ([3, 3, 2], 700), ([3, 2, 3, 2], 2900)):
        c = run(digits, m)
        print('plan 3*2^%d, digits %s, deg %d: %d positions, %d operations = closed form; s^2 = x, 2 s u = 1, all H points; coefficients recovered exactly (monic): ok'
              % (sum(digits), digits, m, 3 * 2 ** sum(digits), c))
    tot, its = nest([5, 5, 5, 5, 5, 5])
    print('r = 8 (H = 3 * 2^30), digits [5, 5, 5, 5, 5, 5]: iterations per level', its, '; closed form at %d per point: %d' % (INNER, tot))
```

```
cheapest split of 30 layers (last pass <= 4 layers): [7, 7, 6, 6, 4]
pass charges: [14554235933, 13455590429, 11861562247, 11861493703, 8791261807]
one row: 60524144119; three rows: 181572432357
```

```python
"""Appendix B check (r = 8): the charge of one inverse transform of a 2^30-point row by the block-form passes of 4.2
(passes of k <= 7 layers, the last of at most 4 layers, the layers split top-down by the cheapest such sequence):
per pass and layer 150; per position j (2^(a - l0 - k) of them) 2^k + 4; per block (2^(a - k) of them)
2 * 2^k + 3 k 2^(k-1) + 3; 3 control per pass for the twiddle-one variant at j = 0 (its savings are not taken).
Prints the cheapest split, its pass charges and the stage-B total of three rows.  Standard library only."""
import itertools
def bf(a, ks):
    tot = 0; l0 = 0; parts = []
    for k in ks:
        c = 150 * k + 2 ** (a - l0 - k) * (2 ** k + 4) + 2 ** (a - k) * (2 * 2 ** k + 3 * k * 2 ** (k - 1) + 3) + 3
        parts.append(c); tot += c; l0 += k
    return tot, parts
best = None
for P in range(5, 9):
    for ks in itertools.product(range(1, 8), repeat=P):
        if sum(ks) == 30 and ks[-1] <= 4:
            c = bf(30, ks)[0]
            if best is None or c < best[0]: best = (c, ks)
c, ks = best
print('cheapest split of 30 layers (last pass <= 4 layers):', list(ks))
print('pass charges:', bf(30, ks)[1])
print('one row: %d; three rows: %d' % (c, 3 * c))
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
