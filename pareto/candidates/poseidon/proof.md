# Orchard Poseidon, r = 4: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, a Graeffe prefix, value-domain powering on truncated point sets, inversion-free half-gcd, running twiddle factors, one centre; stage B on the truncated point set O1

## 1. Claim

Target: `poseidon-orchard-r4-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, four partial rounds 4, 5, 6 and 7, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

This entry is an algorithm (sections 2-4) with an operation count that bounds every run (sections 6-7) and a success probability derived from two score-critical premises: `H-ONE` (section 9.1), a statement about the fraction of centres at which the fixed digest polynomial has between 1 and 16 usable roots, and `H-NORMAL` (section 9.5), a statement about the normality of the remainder sequence that enters only the success probability. Section 9.2 derives the success probability from them.

* The algorithm: draw a centre `c` from two fresh random words, `c = (w1 2^256 + w2) mod p` (within statistical distance `p/2^512` of uniform on `F_p`, 4.1.1), build the odd part `g_c` of the line polynomial by evaluation and one inverse transform, replace `g_c` by its 20-fold Graeffe transform `g = g_c^(20)` (monic, degree `m`, its roots the `2^20`-th powers of those of `g_c`; section 4.3G), compute `R = S^((p-1)/2^21) mod g` in the value domain by Montgomery powering on two truncated point sets `O1`, `O2` of `n' = 75 * 2^16 = 4,915,200` points (75 of the 128 depth-7 nodes of the subgroup of order `2^23` and of its coset; the method of bradcush `b30de9bf`/`a41aecdd`, there 15 of 16 nodes, section 4.3T; radix-16, -32 and -64 passes under the 256 field registers of the declared register file; every product transform of stages C and D with running twiddle factors in the block form of 4.2, no twiddle table in either stage), take `G = gcd(g, R - 1)` by the inversion-free half-gcd of bradcush `b30de9bf`/`4bcabff8` (matrices in coefficient form, node products on three rows, outer step `k <= 2^19 - 1` as in weijiekoh `a78f526e`, the matrix of each outer step applied by the cheapest of the plans of section 4.4, among them the direct whole-pair and fixed-slot plans of 0xplemonade's `ff21bd28`), charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case, and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^21) = y` and `F(c + s) = F(c - s)` among at most `2^20` candidates (4.1.3), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39009`: a lower bound for the probability, over the algorithm's fresh random words, that the centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1), `delta = 0.003` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `eps_iso <= 2.371e-15`, `eps_coin <= 65 p / 2^512 <= 1.404e-76`, `eps_g <= 2^20 n' (D - 1) / p < 2^-188` (the centre makes `g` vanish at a point of `O1`, 4.3G) (sections 4.1.1, 4.3T, 9.2). The value the formula gives is `0.390099999999997628` (at or above the organizer floor 0.39); the claim is that value floored at five decimals.
* `time_log2 = 30.04663` in target-compression units (`C(4) = 300` primitive operations per unit): the operation count that bounds every run, derived in section 6 as `T_fixed + K * T_trial + T_off` with `K = 1`, stage C a Graeffe prefix of 20 steps (4.3G) and value-domain powering on truncated point sets (4.3T), stage D the inversion-free half-gcd charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (4.4, 6.3; the time bound holds for every sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work), stage E at its cap of `Z` rounds at degree `DMAX`, and the scan of stage F at its cap of `2^20` candidates (4.1.3). `N_max = 332,703,130,698` operations, `log2(N_max / 300) = 30.04662...`, rounded up at five decimals. The offline derivation of the constants (section 6.2) is bounded by 1,000,000 operations; that bound is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 29.23249` (`630,744,440` bytes, section 7, rounded up at five decimals). The normalized cost is `30.04663 + max(0, 29.23249 - 20) = 30.04663 + 9.23249 = 39.27912`.
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; every random field element is drawn from two fresh words, at most `65` field elements (`130` words) per run (section 4.1.1), and a draw costs 63 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^10`, then the roots of its odd part about a centre, found, after a Graeffe prefix (Dandelin-Graeffe root squaring), with a gcd against `S^((p-1)/2^21) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 4 entry `d8f77bbd` (normalized cost 39.29092, the same algorithm and package), three changes, all in rows B, E and F (credits in dependencies.json). (i) Line program (rows B, F): each line evaluation is one execution of the straight-line program `L` of Appendix L, `L(x) = F(x - E0_0) / OUTSCALE`, scaled lanes and sparse partial rounds, `135 + 12 r = 183` operations in place of `155 + 21 r = 239`: the form of mpjunior92's r = 4 entry `671e3ea7` (its listing form read as text in its r = 10 entry `4c6dc4cf`, Appendix L), built by our own program from the organizer constants and checked against the reference rounds (L.2). (ii) Stage-B point loop (row B): the positions of the transform input are visited in storage order and `s`, `1/(2s)` come from digit-factored root tables, the method of mpjunior92's r = 3 entry `1ac48175` (read as text), here on the mixed-radix layout of our plan (Appendix B): 18 operations per point beside the two evaluations in place of 182 (the 21-bit bit-reversed index and its call, 161, the row counter and the two recurrences). (iii) Stage E register-resident (row E): the procedure and closed-form charge of `4c6dc4cf` Appendix S, as in `671e3ea7`, `R(16) = 196,915` per round (Appendix S). Row B `3,001,524,829` (was `4,736,868,152`), row E `12,603,760` (was `166,081,821`), row F `397,395,996` (was `514,836,506`); rows A, C, D, G, the arena and the allocation walk are unchanged; `28,672` bytes of code and static data are added (section 7): footprint `630,744,440` bytes (was `630,715,768`); time_log2 `30.04984` (was `30.05850`), normalized cost `39.28233` (was `39.29092`; `671e3ea7`: 39.28676); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. **Yukonautominer entry: stage B on the truncated set `O1`** (Claude Opus 5.5 in Claude Code; on Jbenisek's accepted r = 4 entry `0ccb8799`, which is this package before the change and the 'this entry' and 'our' of the text above; line numbers before the appendices kept). The method of LucidSamuel's accepted r = 3 entry `3c3fc3b1` (stage B evaluated on the truncated point set of stage C and interpolated by its truncated inverse), ported to r = 4 (the same port as our r = 6 and r = 7 entries). Stage B no longer evaluates the odd part on the `H = 3 * 2^21 = 6,291,456` points of a subgroup of order `H` and interpolates it by an inverse transform of size `H` with a `2^20`-entry twiddle table: it evaluates it on the `n' = 4,915,200` points of the truncated set `O1` of 4.3T (the first 75 of the 128 depth-7 nodes of the subgroup of order `2^23`; `n' >= m + 1`, so the values determine `g_c`, by the CRT of 4.3T), with the point loop on root tables on new digit tables in the storage order of 4.3T (Appendix B), and interpolates by one truncated inverse of 4.3T into the array of `g` (an inverse-only bottom pass, one inverse middle-pass set, the inverse top pass storing into `g`, the recovery of the dropped subtrees; the inverse the exit of stage C runs, Appendix E.1, without its scaling), then normalises to monic. Row B: `9,830,400` executions of `L` at `183`, `1,798,963,200` (was `12,582,912` executions, `2,302,672,896`); the point loop `89,345,784` (was `114,344,743`); the truncated inverse `332,657,724`, the monic normalisation `39,063,854`, the two-level root table of the bottom pass `120,000`, the pool requests `1,000`, the plan `5,000`, the stage bookkeeping `10,000` (in place of the twiddle table, the inverse transform of size `H` and the normalisation, `584,507,190`): row B `2,260,166,562` (was `3,001,524,829`), every other row unchanged. `N_max = 332,703,130,698` (was `333,444,488,965`), `time_log2 = 30.04663` (was `30.04984`); the stage-B live peak `315,359,488` bytes (was `392,167,616`), below the stage-C high-water mark, every stage-B block but `g` freed before stage C, so the arena is unchanged; the term of code and static data for `L`, the tables and stage E stays `28,672` bytes (its content at most `27,364` in place of `22,772`: the root tables of Appendix B, `298` words in place of `406`, the working set of their inversion, `128` words in place of `64`, and the inverse-only bottom block as a new block body, `6,000` bytes), so the footprint `630,744,440` bytes and `memory_log2_bytes = 29.23249` are unchanged; time + memory penalty `39.27912` (was `39.28233`, `-0.00321`). The offline bound of 6.2 is restated for the new tables with the output literals of the new root tables counted (at most `449,709`, inside the cap). H-ONE, H-NORMAL, the success bound and the experiments are unchanged: `g_c` is the same polynomial, computed from other points.
* Against our r = 4 entry `10ba62d7` (normalized cost 39.32900, the same algorithm and package), one change in the node of the stage-D half-gcd (4.4). In each node the four chunks of each of `a`, `b` are folded onto the three rows `Y - 1`, `Y + 1`, `Y - i` in one loop (22 operations per position: four loads and three stores at 2 each, eight field operations) in place of a copy and three accumulating passes per row, and each matrix-vector map of the node is one two-output pass of 20 operations per point in place of two passes per output; the two loop bodies are `342` instructions, `1,368` bytes, added to the footprint (4.2, 7). Row D `61,306,185,884` (was `70,278,822,100`); row C, the allocation sequence and every other charge are unchanged; footprint `630,715,768` bytes (was `630,714,400`); time_log2 `30.05850` (was `30.09658`), normalized cost `39.29092` (was `39.32900`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. 
* Against our r = 4 entry `99dba713` (normalized cost 39.42571), three changes. (i) The union-machine charges of 0xplemonade's r = 4 entries `625bbb03` and `70945b34`, built on our r = 15 entry `c7ef0551`, in our cost model: the register file is one file of 391 words, 256 field registers of 256 bits plus 135 integer address registers (was 107: 64 field and 43 integer), `12,512` bytes counted in the footprint (4.2, 7); the block-form product passes of rows C and D take up to seven layers (the last, fused pass at most four), and the blocks of position 0 of each pass, whose twiddles are 1, run a straight-line variant whose `2^k - 1` twiddle-one butterflies cost 2 (4.2); the new straight-line bodies are code in the footprint (7). (ii) Stage C on that register file (4.3T, 4.3G; the wide stage-C passes of `70945b34`): the middle layers split 4, 5, 6 in place of 5, 5, 5, every group twiddle in registers; layers 1-7 run in `512` batches of `128` classes in the same `8,192`-word buffer; the bottom passes keep all 31 twiddles in registers and the fused Graeffe bottom pass keeps the blocks of `E` and `O` together, so nothing is spilled. (iii) The apply of each outer step of stage D is the cheapest by charge of the plans of 4.4 and the direct whole-pair and fixed-slot apply plans of 0xplemonade's r = 10 entry `ff21bd28` (read as text, charged in our cost model, transforms of at most `3*2^19` points): 6 outer steps take a fixed-slot plan and 6 a direct plan. Row C `268,722,260,490` (was `274,081,739,799`), row D `70,278,822,100` (was `88,929,817,908`); footprint `630,714,400` bytes, `2^29.23242` (was `630,494,824`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. Our entry `99dba713` against our r = 4 entry `2234624d` (normalized cost 39.48266), two changes to its algorithm: (i) every product pass of stages C and D (the Newton and quotient products of 4.3T, the node products and the applies of 4.4) runs in the block form with running twiddle factors of our r = 8 entry `27fbfbe7` (4.2), as 0xplemonade's r = 4 entry `a1fcb21b` (39.44655) does for the node products; neither stage builds a twiddle table, so the stage-C table of the products and the stage-D table of `2^18` entries leave the work and the stage-D live set (7); (ii) the block loops of the transform passes of rows C and D are unrolled by four, a block charged 3 control in place of 5 (4.2), with `65,016` bytes of code (one 4-byte instruction per operation, 4.2) added to the footprint (7). The machine declares its integer address registers: one register file of 107 words, 64 field registers of 256 bits plus 43 integer registers (4.2), `3,424` bytes counted in the footprint (7), and the `576`-byte working set of the offline derivation (6.2, counted exactly there) is counted in the footprint. Row C `274,081,739,799` (was `275,431,908,706`), row D `88,929,817,908` (was `102,390,863,052`); the footprint `630,494,824` bytes is claimed rounded up at five decimals, `2^29.23191` (was `2^29.232` at three); the success bound is unchanged. Our entry `2234624d` against our r = 4 entry `31cc7f83` (normalized cost 39.55386), one change to its algorithm: the product step `M = M1 [[Q, 1], [b^2, 0]] M2` of each half-gcd node runs on the two rows `Y - 1`, `Y + 1` (`2n` points) in place of three; its entries have degree at most `2n - 1` on the normal sequence (4.4). Row D `102,390,863,052` (was `118,720,088,796`); the static data is the 8,192-byte output buffer alone, every table being an arena block built at run time (section 7, as our r = 3 entries), memory `2^29.232` (was `2^29.243`); every other row and the success bound are unchanged. Our entry `31cc7f83` against our r = 4 entry `f7606e8e` (normalized cost 39.57994), one change to its algorithm: a Graeffe prefix (4.3G). Stage C first applies 20 Graeffe steps `g(Y) <- E(Y)^2 - Y O(Y)^2` on `O1` (`798,981,538` operations each) and then raises `S` to `(p-1)/2^21` (214 squaring steps in place of 234); the gcd keeps exactly the `2^20`-th powers of the usable roots (`1 <= deg G <= k(c)`), and stage F finds the root of `g_c` above the isolated one by a scan of at most `2^20` candidates on the line map (4.1.3). Row C `275,431,908,706` (was `283,237,098,325`), row F `514,836,506` (was `47,012`); memory unchanged. `H-NORMAL` is stated for the pair of the transformed polynomial and its organizer-run tests compute that pair (9.5, 10.5.1); `H-ONE`, every other charge and the other experiments are unchanged.
* Prior entries: `f7606e8e` (39.57994) improved our r = 4 entry `efec05d4` (39.94928) by charging the loads and stores of the pass-block data words one operation each and running layers 1-8 of the truncated transforms class-batch by class-batch in a `8,192`-word buffer; `efec05d4` improved our r = 4 entry `9df83a02` (normalized cost 40.14380) by one change: the transforms of stage C run on the 64-word register file stated as the machine restriction of claim.json, the form of our r = 3 entry `ef123c2b` and of the accepted entries `89b451ff` and `fb176310`, with radix-32 passes (the 23 layers split top 3 | middle 5, 5, 5 | bottom 5, 4.3T); every other charge, the memory and the premises are those of `9df83a02`. `9df83a02` improved our r = 4 entry `7fe745fd` (the one-centre algorithm of our r = 6 entry `c318f442` with bradcush's truncated-point-set stage C, entries `b30de9bf`, `a41aecdd`, and the memory schedule of 0xshikhar's entry `52120fad`) by three changes: (i) stage D is the inversion-free half-gcd of bradcush (`b30de9bf`, whose source revises `4bcabff8`; read as text only), charged in this cost model (4.4); (ii) the kernel charges of stage C (4.3T): the bottom twiddles from the two-level table with register constants, running supergroup twiddles in the radix-8 middle passes, the pruned top pass, the recovery with the path value in a register, the scaling fused into the adjacent pass, and the batch-inversion chunk in the scratch above `n'`; (iii) each line evaluation of stage B charged at the operations it executes, `155 + 21 r = 239`, in place of `C(4) = 300` (section 3). The premises, the coins, stages A and E-G and the organizer-run tests are those of `7fe745fd` (`H-ONE` at `q = 0.3931`, `H-NORMAL` at `delta = 0.003` with the split of cryptogakusei's entry `4888e783`, the ABORT discipline of bradcush's `e6dcb600` and the test form of gta6rp's entry `bef31fdd`). The memory is the allocator high-water mark of the one trial (section 7).
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1), a statement about the fraction of good centres, and `H-NORMAL` (score-critical for the success probability only, section 9.5), bradcush's premise on the normality of the remainder sequence stated with the allowance `delta = 0.003` and supported by organizer-run tests. Both are statements about probability. The machine (391 registers, 256 field registers of 256 bits plus 135 integer address registers, counted in the memory; constants as immediates; every load, store and spill counted) is stated as a restriction in claim.json, as the accepted entries `89b451ff` and `fb176310` state theirs, not as a heuristic (4.2). The costs are the declared cost model of this entry, not heuristics: the charging rules of section 4.2 with that register file, the inversion-free half-gcd of stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (Appendix E). Everything else is proved or counted here.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7 (partial), 60, 61, 62, 63 (full) put ten S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^10 = D = 9,765,625`. The leading coefficient is obtained by propagating leading coefficients through the ten layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x0eae601a80e5d207e772f8ff7333c0b8f442a251f419e3ee3506ef0b5e3612a9` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 4,882,812`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). This gcd divides the squarefree `S^((p-1)/2) - 1`, so it is a product of `k(c)` distinct linear factors over `F_p` (9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^20`-th powers.

Construction of `g_c` by evaluation (yukonautominer entry; Appendix B). Let `O1` be the truncated point set of 4.3T: the first 75 of the 128 depth-7 nodes of the subgroup `H_N` of order `N = 2^23` (generated by `w = psi^2`, `psi` of order `2^24`, `2^24 | p - 1`), `n' = 75 * 2^16 = 4,915,200 >= m + 1` points. For `x = s^2` in `O1`, `g_c(x) = (F(c + s) - F(c - s)) / (2 s)`. A polynomial of degree `< n'` is determined by its values on the 75 nodes and is returned from them by one truncated inverse transform of 4.3T (the CRT for the moduli `Y - r_j`, `Y = X^(2^16)`, 4.3T); `deg g_c = m < n'`, so its values on `O1` give `g_c` exactly, and its coefficients at `m < i < n'` come out zero. Stage B writes the value at the point of position `k` (`k < n'`) of the storage order of 4.3T, runs one truncated inverse (an inverse-only bottom pass, one inverse middle-pass set, the inverse top pass storing the coefficients into the array of `g`, the recovery of the dropped subtrees; the inverse that the exit of stage C runs, Appendix E.1, without its scaling, which the normalisation to monic absorbs) and normalises to monic. (Entry `0ccb8799` evaluated at the `H = 6,291,456 = 3 * 2^21` points `omega^i` of a subgroup of order `H` and interpolated by one inverse transform of size `H`.) Each of the `2 n' = 9,830,400` evaluations is one execution of the line program `L` of Appendix L at `x = c' + s` or `c' - s` (`c' = c + E0_0`, one addition per trial): `L(x) = F(x - E0_0) / OUTSCALE`, `135 + 12 r = 183` operations at `r = 4`, so the stored values are `g_c(x) / OUTSCALE`, which the normalisation to monic absorbs; rounds 0 and 1 are not executed (section 2). `(F(c + s) - F(c - s)) / (2 s)` is even in `s`, so either square root `s` of `x` gives the value at `x`. The loop of Appendix B visits the `n'` positions in the storage order of 4.3T and takes `s` and `1/(2s)` from digit-factored root tables: per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls 2, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 18 operations beside the two evaluations; the outer levels and the tables are itemised in Appendix B. The two-level root table of the bottom pass of the truncated inverse (`16,384` words, as in stage C, 4.3T) is built by stage B (`16,384` entries at 6: one multiplication, one store with its address, 3 of control, and its two generators; charged `120,000`) and freed with the evaluation array and the batch buffer before stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the root table of its truncated inverse; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (9,830,400 executions of L, Appendix L, at the 4,915,200 points of the truncated set O1 of 4.3T in the loop of Appendix B + one truncated inverse of 4.3T + the nonzero-leading-coefficient test + normalisation)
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

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 300` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 391 words, 256 field registers of 256 bits plus 135 integer address registers, counted in the memory (7). The 135 integer registers are the most any kernel holds at once, counted kernel by kernel from the operands its charges read: a block-form product pass of 7 layers (4.2) holds 128 row bases j*2^l0, 1 data array index, 1 block loop bound, 2 position counter and bound, 1 layer counter, 1 twist index, 1 stack pointer (`135`); the others hold fewer: a radix-64 middle pass, the first middle pass with its class batch (4.3T) 74, the pointwise bottom pass on `O2` with a 1-bit (4.3T) 43, the fused Graeffe bottom pass (4.3G) 41, the pointwise bottom pass on `O1` 40, a forward or inverse bottom pass 40, the pruned top pass 16, the pointwise loop of an apply (4.4) 11, a chunked outer-transform call (4.4) 11, the 3-row CRT (4.4) 8; the loop counter and the address updates of an unrolled block loop use the block loop bound and the array indices. The field registers (they hold the `2^k` values and `2^k - 1` twiddles of a block-form product block, `k <= 7`, with one temporary, at most 256; the `2^k` values of a middle block, `k <= 6`, with its `2^k - 1` group twiddles, the running factor and one temporary; the 32 values of a bottom block with its 31 twiddles and the operands of its pointwise map; or the 32-point blocks of `E` and `O` of a fused Graeffe bottom block together with their 31 twiddles; nothing is spilled; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 135 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block that advances more array indices is charged 1 more per index: the bottom block of a squaring step on `O2` 2 more (block array, `A2`, `g`, `delta_j`; 3 on a 1-bit, the point), the fused Graeffe bottom block 1 more (`E`, `O`, output); a block loop of one or two blocks is straight code). This applies to the radix-16, -32 and -64 middle blocks (4.3T: 131, 307, 707), the 32-point blocks of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G) and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the top passes and the point loop and normalisation of row B keep their charges (the truncated inverse of row B, yukonautominer entry, Appendix B, runs passes of 4.3T and is charged at their charges, Appendix E.1). The three further copies of each unrolled block body (the radix-16, -32 and -64 middle blocks, the five bottom-pass blocks, the fused Graeffe bottom block, and the forward and inverse block-form product-pass blocks of 1 to 4 layers, at their full charges) hold `18,198` primitive operations; the first copies of the radix-16 and radix-64 middle blocks `838`; the forward and inverse block-form bodies of 5 to 7 layers and the twiddle-one variants of 1 to 7 layers, four copies each, `41,648`; one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `72,792`, `3,352` and `166,592` bytes of code, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^12` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the two-level root table of the bottom pass of its truncated inverse (`16,384` words, as stage C; yukonautominer entry, Appendix B; `0ccb8799` built the table of its transform, `2^(a-1)` entries for `3*2^a` points) and frees it, charged in row B; the passes of 4.3T use two-level root tables of `4 x 4,096` words (built in stage C and kept live into stage D, whose applies use the same truncated transforms). Every other product pass (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (as 0xplemonade `a1fcb21b` and `dde74bba` use it for the transforms of the half-gcd node): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Besides its blocks and positions, each block-form pass of `k` layers is charged `159 k + 19` (forward) or `159 k + 20` (inverse): the `150` per layer above, `9 k + 2` for its layer setup, and its call, entry, exit and pointers. Stages C and D build no twiddle table. A product row of `a` layers runs as passes of at most 7 layers: passes of 7 first, then the remainder, then the last pass, of at most 4 layers, fused with its pointwise map; in each pass the `2^l0` blocks of position 0, whose twiddles are all 1, run a straight-line variant whose `2^k - 1` twiddle-one butterflies cost 2 (an addition and a subtraction), not 3. The bodies of 5 to 7 layers and the twiddle-one variants are straight-line code counted in the footprint (7).

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(20)`, 20 Graeffe steps, then computes `R = S^e mod g^(20)`, `e = (p-1)/2^21` (2-adicity 32), and stage D takes `G = gcd(g^(20), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^20)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `g^(20)(Y) = prod_i (Y - S_i^(2^20))` over the roots `S_i` of `g_c` in an algebraic closure; `Y^e - 1` is squarefree and its roots are the `2^21`-th powers of `F_p^*`. If `S_i^(2^20) = u^(2^21)` with `u` in `F_p^*`, then `S_i = u^2 zeta` with `zeta^(2^20) = 1`, so `zeta` is in `F_p` and `zeta = xi^2` with `xi^(2^21) = 1` (`2^21 | p - 1`), and `S_i = (u xi)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^20) = v^(2^21)`. So `deg G` is the number of distinct `2^20`-th powers of the usable roots: `1 <= deg G <= k(c)` when `k(c) >= 1`, and `deg G = 0` when `k(c) = 0`; the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Execution (on the point set `O1` of 4.3T). One step: `E` (`m/2 + 1` coefficients) and `O` (`m/2`) are read from `g` at stride 2 by the top passes of two truncated forwards, which load only the input blocks below the length (3 or 2 of the 8 per offset, two offset ranges per batch; no zero-fill); the fused bottom pass forms `G = (E^2 - y O^2)/N` at each point `y` of `O1` between the forward and the inverse bottom layers (`y` is the last-layer twiddle of its butterfly, in a register: two squarings, two multiplications, one subtraction, 5 per point); its 32-point blocks of `E` and `O` and their 31 twiddles are held in the field registers together (4.2), so no block is stored and reloaded and no twiddle is spilled; one truncated inverse stores the new coefficients into the array of `g` (those above `m` come out zero). `E` and `O` on `O1` use the arrays of `A` on `O2` and of `A` on `O1` before stage C fills them, with a batch buffer of `8,192` words of their own; no array is added and the high-water mark of section 7 is unchanged. One step is `771,785,122` operations (Appendix E.1), 20 steps; stage C then runs 214 squaring steps in place of 234 (the exponent loses 20 low zero bits). A step saves one squaring step (`1,162,993,884`) for `771,785,122` and doubles the scan of 4.1.3 (`2^s * 378` with the program `L`); `s = 20` is kept: with the cheaper scan one more step may lower the total, but it changes the transformed pair of `H-NORMAL` and its organizer-run tests.

Every map is exact; no premise is added to the time or the memory. The zero test of `k1` (4.3T) now concerns `g^(20)`: `g^(20)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^20` values `x` with `x^(2^20) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g^(20) vanishes on O1) <= 2^20 n' (D - 1) / p = eps_g < 2^-188`.

### 4.3T Stage C in the value domain on truncated point sets (the method of bradcush `b30de9bf`/`a41aecdd`, 75 of 128 nodes)

Point sets. `N = 2^23` divides `p - 1` (2-adicity 32). Let `psi` have order `2^24`, `H_N = <psi^2>` and `Y = X^(2^16)`. `H_N` is the union of the 128 depth-7 nodes `{x : x^(2^16) = r_j}`, `r_j` the 128-th roots of unity in transform (bit-reversed) order; `O1` is the union of the first 75 nodes, `n' = 75 * 2^16 = 4,915,200 >= m + 1 = 4,882,813` points, and `O2` the same 75 nodes of the coset `psi H_N` (`x^(2^16) = r'_j`, `r'_j^128 = -1`), disjoint from `O1`. `P1 = prod_{j<75} (Y - r_j)` has degree `n'`, vanishes on `O1` and is the nonzero constant `P1(r'_j)` on node `j` of `O2`; `delta_j = 1/P1(r'_j)` (75 table constants).

Truncated transforms (bradcush `b30de9bf` 4.3, generalized as the truncated Fourier transform of van der Hoeven, ISSAC 2004). A polynomial of degree `< n'` is `sum_{k<128} P_k Y^k` with `deg P_k < 2^16` and `P_k = 0` for `k >= 75`; its values on the 75 nodes determine it and are determined by it (the CRT for the 75 coprime moduli `Y - r_j`, whose product `P1` has degree `n'`). The forward transform runs the top 3 layers on all `N/8` offsets (no truncation saving is charged), the middle layers only on the blocks above present nodes, and the bottom 5 layers on the `n'` points. The inverse runs the same layers in reverse and recovers the residues of the dropped part `[75, 128)`, the maximal subtrees `{75}`, `{76..79}`, `{80..95}`, `{96..127}` (depths 7, 5, 3, 2), from the known zero chunks `P_k = 0` along their paths to the root, as bradcush recovers the one dropped leaf; with the value of the path held in a register this is charged 8 operations (3 multiplications, 3 additions, the load of the known value) per point of a dropped subtree per layer of its path and one store (2) per point. Layers 1-7 (the top pass, the first middle pass and the recoveries) act on each class of the `128` positions with equal low 16 bits separately (`75` in `O1`, `53` above `n'`: the dropped nodes `[75, 128)`), so they run class-batch by class-batch, `512` batches of `128` classes, the `53` positions above `n'` of each class of the batch held in the batch buffer (`6,784` words) and discarded after the batch; the passes below layer 7 touch only the `n'` positions. Charged once per batch: the 8 groups, the pass overhead and the batch loop of the first middle pass (`8 * 20 + 20 + 3`), the top-pass overhead with its 16 inner loops, one per node-in-lane (`60 + 20 + 16 * 5`), the path constants of each recovery (`128`), and before the top of each truncated forward the zero-fill of the `640` coefficient positions of lane 4 above `n'` (a store, 2, each and the loop). The passes are fused as in `b30de9bf` 4.5 under the 256 field registers of the declared register file (4.2), the 23 layers split 3 | 4, 5, 6 | 5 (the cheapest under these charges of the ten splits of the 15 middle layers into three passes of 4 to 7 layers, `TR_CFG`): a bottom pass (32-point blocks: forward layers, the pointwise map, inverse layers; one set of 31 twiddles for both directions, 35 operations per block: two loads from the two-level table, one multiplication, four squarings, 26 multiplications; all 31 stay in registers while the pointwise map runs between the two directions; `V^T V = 32 diag(1, cJ)` with `c = y^32` of the block, so every inverse bottom pass scales each block by `diag(1, c^-1 J)`: 31 multiplications and the load of `c^-1`, 33 operations per block), three middle passes of radix 16, 32 and 64 (per block `2^k` loads and `2^k` stores, one operation each with the base-plus-index address, `k 2^(k-1)` butterflies at 3 and 3 control (the block loop unrolled by four, 4.2): 131, 307 and 707; per group a running supergroup factor, 1 multiplication, and the other `2^k - 2` twiddles from it by `k - 1` squarings and `2^k - 1 - k` multiplications, all held in registers, with 5 control: 20, 36 and 68 per group), and a pruned top pass that fuses the inverse top of one set with the forward top of the other: only the `b = 5` depth-3 subtrees that hold points of the 75 nodes are formed or read (the butterflies of the 8-point top block counted on the needed and nonzero lanes, `_top_counts`), and the coset twiddle is applied on those `b` blocks.

Montgomery powering (`b30de9bf` 4.5). For residues of degree `< n'`, `Mont(A, B) = (A B + u g)/P1` with `u = -A B / g mod P1` (`deg u < n'`); the division by `P1` is exact, `Mont(A, B) = A B / P1 mod g`, and `deg Mont(A, A) <= n' - 2`, so `X Mont(A, A)` has degree `< n'`. A residue `A` (representing `S^e P1`) is held by its values on `O1` and on `O2`, each up to a tracked scalar. One step: `U = A^2 k1` on `O1` (`k1 = -1/(N^3 g)` there; `u` is determined by its values on `O1`); `U` to `O2` (truncated inverse on `O1`, truncated forward on `O2`); `B2 = (A2^2 + U g) delta_j` on node `j` of `O2`, which is `Mont(A, A)` up to the tracked scalar because `P1 = 1/delta_j` there, times the point `x` when the exponent bit is 1; `B2` to `O1` (truncated inverse on `O2`, truncated forward on `O1`). No `1/N` is executed inside the steps (the scalars are tracked, 2 operations per step). Per point and step: on `O1` `sqr, LD k1, mul` (4); on `O2` `LD A2, sqr, LD g, mul, add`, the multiplication by `delta_j`, `ST` (10) and per block the load of `delta_j` (2) and 2 address updates beyond the block control (4.2); 3 more per point for a 1-bit (the load of the point and a multiplication) and 1 more address update per block.

Entry and exit. `g` (coefficients after the Graeffe prefix of 4.3G, its slots above `m` zero) goes to `O1` and `O2` (a truncated forward each; every scaling of this section, `1/N` and the coset twist, is a running product fused into the adjacent pass, 2 operations per point). The start residue is `A0 = X^v P1 mod g`, `v = 2^19 = 524,288` (VSHIFT = 3): `q = floor(X^v P1 / g)` has `ell = v + n' - m + 1 = 556,677` coefficients and is formed from the Newton reciprocal of the reversed `g` and one product (transforms of up to `3*2^19` points with running twiddle factors in the block form of 4.2); on node `j` of `O2`, `x^v P1(x) = r'_j^8 P1(r'_j)` is a constant, so `A0 = x^v P1 - q g` there is one truncated forward of `q` and one pointwise pass (8 per point); then `A0` goes to `O1`. `k1` is formed by chunked batch inversion on `O1` (chunks of `2^13` points: prefix products, one inversion, two multiplications per point; the `2^13` prefixes are kept in the batch buffer, which no transform uses at that time); each chunk product is tested for zero before its inversion (2 per chunk), and a zero ends the trial: for fixed `x != 0`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g vanishes on O1) <= eps_g < 2^-188` for the transformed `g` (4.3G, 9.2). The exit is one step with multiplier 1 (`Mont(A, 1)`) and two truncated inverses with their scaling, which return `kappa R` (`kappa` the tracked scalar) and `g` in coefficient form; the gcd is scale-invariant, so stage D receives `kappa R - kappa`. There are `214` squaring steps (the exponent `(p-1)/2^21`, 4.3G), `45` of them also multiplying by `S`.

Exactness and memory. Every map above is exact (Montgomery products of polynomials of degree `< n'`, held bijectively by their values on 75 nodes); no premise is added to stage C. The live set of the stage is four arrays of `n'` words (`g` on `O2`, `A` on `O2`, `A` on `O1`, `k1` on `O1`), the tables (`105 + 16,384` words: 30 constants, the 75 `delta_j`, the two-level root tables), one batch buffer of `8,192` words (the `53 * 128 = 6,784` positions above `n'` of one batch of classes, or the `2^13` prefixes of one batch-inversion chunk; one transform runs at a time, so the schedule needs no other storage) and, while `q` is formed, the Newton arrays. The step-by-step count is expanded in Appendix E.1 and totals **row C = 268,722,260,490** (section 6).

### 4.4 Stage D: the inversion-free half-gcd (the method of bradcush `b30de9bf`/`4bcabff8`)

`G = gcd(g, R - 1)` is computed by a recursive half-gcd on the normal remainder sequence that keeps every matrix in coefficient form and never inverts a leading coefficient (pseudo-division). A node `hgcd(a, b, k)` of budget `k = 2^j - 1` runs its first child (budget `2^(j-1) - 1`) on the top window, applies the child's matrix `M1`, `(c, d) = adj(M1)(a, b)`, makes one pseudo-division with a quotient of degree 1 (its remainder `e` only on the `2^j - 1` positions the second child reads), runs the second child (`M2`) and forms `M = M1 [[Q, 1], [b^2, 0]] M2`. The apply of a node is formed on the three rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), one transform of `n` points per row in the block form of 4.2 (the twist of the rows `Y + 1`, `Y - i` as a running product fused into the pass, 2 operations per point), and recombined by a 3-row CRT (22 operations per position); the product `M` on the two rows `Y - 1`, `Y + 1` only, recombined by the 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` (10 operations per position, the `1/2` folded into the `1/n` of the inverse). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the values of each child's matrix on the row `Y - 1` are reused by its parent, the values of `M1` from the apply are reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is one two-output pass (six loads, four multiplications, a subtraction, an addition and two stores over the operands), charged 20 per point as the direct whole-pair row of 0xplemonade's `ff21bd28` (read as text), and `2 + for8(n)` for the loop. The bodies of the two loops (eight positions each) are code (4.2). The base case is budget `2^6 - 1`, two remainder steps per pass.

The driver: while the degree `n` of `g` admits it, `k = 2^j - 1` is the largest with `2k + 1 <= n` and `k <= KMAX = 2^19 - 1` (the outer-step cap of weijiekoh `a78f526e`), `hgcd(k)` runs on the top window and its matrix is applied to `(g, R)` in place (`plan_apply`: the cheapest of the truncated transform of 4.3T on `n'` points, a `2^a`-point or a `3*2^a`-point transform; the entries of `M` row by row of `2^16` points when the transform has at least `2^17` points; `1/N` fused into the pointwise loop, 1 operation per point; or one of the two apply plans below); from degree 254 down the schoolbook pseudo-division Euclid, then the normalisation of `G`. Every node works in one bump arena (allocation and release 10 operations each), `node_mem(j)` words at its peak (`8,388,352` at `j = 19`). On the normal sequence every length, parameter and allocation is a function of `m` alone: 24 outer steps (6 on a fixed-slot plan and 6 on a direct plan of `ff21bd28`, the others on `3*2^a`- or `2^a`-point plans down to `2^8` points) and the Euclid from degree 148. Apply plans of 0xplemonade's `ff21bd28` (read as text, charged in this cost model). With `h = k`, `(c, d) = adj(M)(a, b)` has `lc = la - h` coefficients (the high coefficients cancel). A plan uses one transform size `N = 2^e` or `3*2^e` with `2(h + 1) <= N <= 3*2^19` and one of two forms; every such size and both forms are priced and the cheapest of these and of the plans above is taken (8 arena operations and 20 control per apply besides). A transform of an array of `l <= N` coefficients into an `N`-word spectrum is 6 plus, for `3*2^e`, the radix-3 input stage over the `l` coefficients and three rows of block-form passes, or, for `2^e`, the copy of the `l` coefficients, the zero-fill of the other `N - l` words and one row of passes (4.2); an inverse is 3 plus the inverse passes (and the radix-3 output stage over the coefficients formed); the store of `t` outputs with `1/N` into their array is `8t + 5`. Both forms first transform the four entries of `M` (`h + 1` coefficients each) into four matrix spectra at the high end of the pool, free the coefficient matrix, and form `1/N` by one inversion. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (a copy and an addition per coefficient beyond `N`) and transformed into the operand spectra `A`, `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads and two stores at 2, four multiplications, a subtraction and an addition: 22 per point, and the loop); two inverses and the stores give `c` and `d` exactly, since their degree is below `lc <= N`. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (22 per point and the loop), inverts both, and stores its `B` outputs of `c` and `d` over the operand arrays (20 control per block); the cyclic product of a window of at most `N` coefficients with an entry of `h + 1` coefficients differs from the true product only in its lowest `h` positions, below the `B` outputs the block keeps, and a lower block reads only operand positions below the outputs already stored. Memory of such an apply: the four matrix spectra and the two operand/output spectra, six arrays of `N` words, besides the pair (7).

The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division tests that its quotient has degree 1 (inside the fixed charge of each division: 30 per node division, 10 per base step) and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter (2 operations, twice per node), and a zero remainder also ends the trial; on any other case the trial ABORTs (section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The charges are those of 4.2 (expanded in Appendix E.2); the total is **row D = 61,306,185,884** (sections 6.3, 6).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^20)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(4) = 300`)

| row | what is charged | operations |
| --- | --- | --- |
| init | constants and bookkeeping (once; no twiddle table, 4.2) | 17,985 |
| setup | the line (`line_setup`, once) | 4,910 |
| A (per trial) | stage bookkeeping, loop test and update, the coin draw (63, two words), one allocation | 1,228 |
| B (per trial) | `9,830,400` executions of `L` at `183` operations each at the points of `O1` (section 3, Appendix L), the point loop on root tables `89,345,784` (Appendix B), the truncated inverse of 4.3T `332,657,724`, the normalisation `39,063,854`, the root table, pool requests, plan and bookkeeping `136,000` (yukonautominer entry, Appendix B) | 2,260,166,562 |
| C (per trial) | the Graeffe prefix, 20 steps (section 4.3G), then `S^((p-1)/2^21) mod g` in the value domain on the truncated point sets `O1`, `O2` (75 of 128 nodes, `n' = 4,915,200`), VSHIFT = 3, 214 squaring steps (section 4.3T); expanded in Appendix E | 268,722,260,490 |
| D (per trial) | inversion-free half-gcd of `(g, R - 1)` (node products on two rows, 4.4), charged for the normal remainder sequence with the quotient and return tests (sections 4.4, 6.3), product passes in block form (4.2); expanded in Appendix E | 61,306,185,884 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16`, register-resident, each at most `R(16) = 196,915` with its draw (Appendix S), the stage bookkeeping 1,000 and the load of `G` into registers 200 | 12,603,760 |
| F (per trial) | the `2^21`-th root of `y` (21 square roots at 47,012), the scan of at most `2^20` candidates at 378 and its exit, `W1`, `W2` 2, the back-map 47,012 (4.1.3) | 397,395,996 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 300 + 32` | 7,032 |
| trial-loop (per trial) | trial-loop bookkeeping (12) and the allocator reset after an ABORT (1,000), charged in every trial | 1,012 |
| plan_invN misses | one per distinct plan size | 95,759 |
| output rows | the fixed output rows (stages H and I) | 3,390,080 |
| offline | section 6.2 | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **332,703,130,698** |

`T_off = 1,000,000` (the declared cap; the count is at most `449,709`, 6.2); `T_trial = A + B + C + D + E + F + G + trial-loop = 332,698,621,964`; `T_fixed = init + setup + plan_invN misses + output rows = 3,508,734`; `K = 1`, so `N_max = 3,508,734 + 332,698,621,964 + 1,000,000 = 332,703,130,698`. `log2(N_max / 300) = 30.04662...`, rounded up at five decimals to `30.04663` (yukonautominer entry, stage B on `O1`; `0ccb8799`: `T_trial = 333,439,980,231`, `N_max = 333,444,488,965`, `30.04984`). Rows C and D are expanded part by part in Appendix E (E.1, E.2) from the dimensions of 4.3T and the half-gcd levels of 4.4 with the kernel charges of 4.2; the parts add up exactly to `268,722,260,490` and `61,306,185,884`.

### 6.1 Validation
The kernel charges and the allocator rules are those compared with the instrumented totals of our executed runs at `r = 3, 4, 5` (the arena rule within 64 bytes of the measured heap peaks there); the truncated-set stage C (4.3T) has no executed counterpart, and its count is the formula of Appendix E.

### 6.2 Offline derivation
The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer, `576` bytes, counted in the memory, 7; the literals of Appendix L use at most 64 further words, and the inversion of the root tables of Appendix B at most 128 words, section 7); each is the value of one closed formula, with no search and no choice. The 70 literals of Appendix L (its 69 constants and `E0_0`) take at most two inversions (330 field operations each) and 40 products each, `70 * 700` field operations at 4: at most `196,000`; the 298 words of the root tables of Appendix B (yukonautominer entry: `psi`, the bases of the five digits by squarings, the 149 table entries by successive products, the 5 entries of the top digit doubled, one batch inversion per table, five inversions in all, for the inverse tables) at most `2,800` field operations at 4 and at most `6 * 254` bit steps at 3 of the square-and-multiply, at most `15,772`, charged `20,000`, and their output, `298 * 324 = 96,552`; with the `137,157` counted below the offline work is at most `196,000 + 20,000 + 96,552 + 137,157 = 449,709`, inside the declared cap (`0ccb8799`: 406 table words, at most `353,157` without their output). Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 501 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); `mu R mod p`, `mu = (5^t)^(2^11)` of order `2^21` (4.1.3; 11 squarings, times `R`: 12); charged `4 * 501 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,670`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 212 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `mu R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,769`. `T_off = 65,448 + 2,670 + 270 + 68,769 = 137,157` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(20)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the pseudo-division of a node, each step of the base case and of the closing Euclid) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because a node of budget `2^j - 1` calls two children of budget `2^(j-1) - 1` and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the parameters of the outer loop (`k = 2^j - 1`, the largest with `2k + 1 <= n` and `k <= KMAX`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The method follows bradcush's notes (`b30de9bf`, whose source revises `4bcabff8`) and the outer cap follows `a78f526e`, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 4`, the charge of stage D for the normal sequence with the tests, `61,306,185,884`, outer step by outer step.

The `r = 4` trial (`~630 MB`, `~3.4e11` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 391 words (256 field, 135 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^12` bytes. Under the H-NORMAL ABORT the stage-D live set is the normal-case walk: `g` and `R` (`n'` words each), the root tables of 4.3T kept from stage C, and per outer step the bump arena of `hgcd(k)` (`node_mem(j)` words, the matrix `M` at its bottom, the rest released after the call), then, on an apply plan of `ff21bd28` (4.4), the four matrix spectra and the two operand/output spectra of `N <= 3*2^19` words, the coefficient matrix freed once its spectra are formed, or, on the other plans, the buffer of the entries of `M` (four transforms of fewer than `2^17` points); a trial with any other sequence ends after a prefix of these allocations (6.3). The stage-D live peak is `617,090,944` bytes, below the stage-C peak; the stage-D trace of Appendix E.3 has no event that raises the pool's high-water mark. The high-water mark is `629,935,808` bytes, reached in stage C (the four arrays of `n'` words of 4.3T, the batch buffer of `8,192` words and the tables), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `8,192` words that it frees: it adds no array and leaves the high-water mark unchanged. No block of the walk is small enough for the slab classes (slab area `0` bytes). Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `629,952,832` bytes (two-ended pool `629,935,808 + 128`, slab `0`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `157,286,464`; B `315,359,488` (yukonautominer entry; `392,167,616` in `0ccb8799`); C `629,935,808`; D `617,090,944`. With `712,984` bytes of code and static data (399,216 code; `72,792` for the three further copies of the unrolled block bodies, `3,352` for the first copies of the radix-16 and radix-64 middle blocks, `166,592` for the block-form bodies of 5 to 7 layers and the twiddle-one variants, 4.2; `1,368` for the two row bodies of the node of 4.4; `32,768` for the apply plans of 4.4, at most 8,192 instructions; `28,672` for the program `L` with its call sites and its 70 literals, the root tables of Appendix B with their nest, the stage-E routine of Appendix S, the further words of the offline derivation and (yukonautominer entry, Appendix B) the inverse-only bottom block of stage B: the tables `298` words, `9,536` bytes, in place of `406`, the further offline words enlarged from 64 to `128` words, `4,096` bytes, for the inversion of the tables, which runs after the literals of Appendix L in the same area, the block at most four unrolled copies of `375` instructions of 4 bytes, `6,000` bytes, so at most `22,772 - 12,992 - 2,048 + 9,536 + 4,096 + 6,000 = 27,364`, Appendices L, B, S; `0ccb8799`: at most `22,772`; 32 initialised data; the 8,192-byte output buffer; every table is an arena block built at run time), the register file of the machine (391 words of 256 bits: 256 field and 135 integer address registers, 4.2; `12,512` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `629,952,832 + 712,984 + 12,512 + 576 + 65,536 = 630,744,440` bytes `= 2^29.232480`, claimed as `memory_log2_bytes = 29.23249` (rounded up at five decimals); the allocator walk of Appendix E is unchanged from stage C on (its printed total is the footprint before the `28,672` bytes of Appendices L, B, S). No stored advice; the two-level root tables of stages B and C are built at run time (the digit tables of Appendix B are static data, derived offline, 6.2) and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

## 8. Review points, answered by location

1. Row D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (6.3): by the prefix lemma every trial executes a prefix of the normal-case work, so the time and memory bounds hold for every sequence; `H-NORMAL` (9.5) enters only the success probability.
2. The outer-step cap (4.4) is a constant of the algorithm (`KMAX = 2^19 - 1`); the stage-D allocations (the bump arena of each `hgcd`, the buffers of the apply) are walked by Appendix E (stage-D peak `617,090,944` below the stage-C peak; no stage-D event raises the high-water mark).
3. Row B reproducible from sections 3 and 6 and Appendices L, B (yukonautominer entry: `2 n'` evaluations * 183, the operations of `L`, + the point loop `89,345,784` + the truncated inverse `332,657,724` (Appendix B, from the pass charges of Appendix E.1) + the normalisation `39,063,854` + `136,000`).
4. The offline derivation is counted literal class by literal class in 6.2 (`T_off = 137,157` operations for the literals of the base, at most `449,709` with those of Appendices L and B) and charged at the declared cap `1,000,000` (`preprocessing_log2 = 20`); the cap over the count moves `time_log2` by less than `4e-6`.
5. The mem penalty uses the rounded-up `mem_log2`, a self-penalizing over-charge.
6. `success = q - delta - eps_coin - eps_iso - eps_g >= 0.39` from the premises `H-ONE` and `H-NORMAL` (9.2, 9.5) with `K = 1`, `q = 0.3931`, `delta = 0.003`; the value is `0.390099999999997628`. The `H-ONE` allowance below the law value is stated exactly (`0.3934693 - 0.3931 = 0.0003693`; `q <= 151/384 = 0.3932292`, the four-moment Bonferroni bound, 9.1), and `delta = 0.003` is the declared premise; the 3,072 organizer-seeded sequences are reproducible observations consistent with it (10.5.1).
7. The organizer-checkable output is the returned witness-pair count; the premises hold under trusted execution of the submitted program, disclosed, not claimed as an organizer-verified proof.
8. The Graeffe prefix (4.3G) is exact and adds nothing to the premises of the time or the memory; the success bound uses `H-NORMAL` stated for the pair of the transformed polynomial (9.5), whose organizer-run tests compute that pair (10.5.1).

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

## Appendix E: rows C and D expanded, and the allocation walk of one trial

Rows C and D and the arena of section 7 are exact counts of the algorithm of sections 4.2-4.4 at `r = 4`. E.1 and E.2 expand each row into its parts, each part a count from the dimensions of 4.3G, 4.3T and the half-gcd levels with the charges of 4.2; each table adds up exactly to its row. E.3 is the allocator of 4.2 run on every allocation and free of the trial in program order: the totals, the live-set peaks per stage, the two-ended-pool high-water mark, the slab classes, and the stage-D allocation/free trace against the high-water mark. (yukonautominer entry: the stage-B lines of the E.3 output, `392,167,616`, are those of `0ccb8799`; the stage-B peak of this entry is `315,359,488`, Appendix B.4.)

### E.1 Row C = 268,722,260,490

Row C is the sum of the steps of section 4.3T in the order the stage runs them:

| part of stage C | operations |
| --- | ---: |
| plans of the passes, the exponent, the node constants and the two-level root tables (built), the zero-fill of `g` above `m`, the first allocations | 802,948 |
| the allocation of `A` on `O1`; the Graeffe prefix (4.3G): `20` steps (below) and the allocation and free of its batch buffer | 15,435,703,099 |
| the Newton reciprocal of the reversed `g` to `ell` coefficients (doubling steps, products with running twiddle factors) | 714,415,745 |
| the product `q = floor(X^v P1 / g)` (one product of `2 ell - 1` points) and its copy | 223,464,684 |
| `g` to `O1` and `O2` (two scaling passes, two truncated forwards; the batch buffer allocated) | 491,458,262 |
| the start residue `A0` on `O2` (zero-fill, scaling, truncated forward of `q`, pointwise pass at 8) | 297,245,157 |
| `A0` to `O1` (one extension: truncated inverse, scaling, truncated forward) | 578,386,552 |
| `k1` on `O1` by chunked batch inversion (chunks of `2^13`, zero tests) | 74,104,202 |
| the squaring steps (step 6; below) | 249,551,155,176 |
| the exit step `Mont(A, 1)` (pointwise passes and one extension), the frees | 670,546,915 |
| two truncated inverses with scaling (`kappa R` and `g` in coefficient form), the frees, the closing control | 684,976,750 |
| stage bookkeeping (entry, exit) | 1,000 |
| **row C** | **268,722,260,490** |

The squaring steps: `169` steps with exponent bit 0 and `45` with bit 1, `169 * 1,162,993,884 + 45 * 1,177,893,084 = 249,551,155,176`. One step (`tr_step`, 4.3T) is:

| part of one step (bit 0) | operations |
| --- | ---: |
| bottom pass on `O1` (`U = A^2 k1`, 4 per point) | 114,124,820 |
| four middle-pass sets (inverse and forward, both sides), 144,755,752 each | 579,023,008 |
| two fused top passes (inverse top, coset twiddle, forward top), 82,919,424 each | 165,838,848 |
| bottom pass on `O2` (`B2 = (A2^2 + U g) delta_j`, 10 per point for bit 0) | 143,616,020 |
| loads of `delta_j` (2 per block of 32 points) | 307,200 |
| address updates of the `O2` bottom blocks beyond the 2 of the block control (2 per block: 4 array indices, 4.2) | 307,200 |
| two recoveries of the dropped subtrees, 79,888,384 each | 159,776,768 |
| step control | 20 |
| **one step, bit 0** | **1,162,993,884** |

A step with bit 1 adds 3 per point of `O2` in its bottom pass and 1 address update (the point index) per block: `1,177,893,084 - 1,162,993,884 = 14,899,200 = 3 * 4,915,200 + 153,600`.

The Graeffe prefix (4.3G): `20` steps of `771,785,122` each, `15,435,702,440`; with the allocation of `A` on `O1` and the allocation and free of the batch buffer of the prefix, `15,435,703,099`. One Graeffe step (`gt2_step`) is:

| part of one Graeffe step | operations |
| --- | ---: |
| two pruned forward top passes, `E` and `O` read from `g` at stride 2 (`tr_top_half`) | 46,243,054 |
| three middle-pass sets (forward `E`, forward `O`, inverse), 144,755,752 each | 434,267,256 |
| fused bottom pass (32-point blocks: forward bottom layers of `E` and of `O`, both in registers, `G = (E^2 - y O^2)/N` at 5 per point, inverse bottom layers) | 160,972,820 |
| inverse top pass (stores into `g`) | 50,413,568 |
| recovery of the dropped subtrees | 79,888,384 |
| step control | 40 |
| **one Graeffe step** | **771,785,122** |

Pass charges (4.3T, `TR_CFG`: top `3` | middle 4, 5, 6 | bottom `5` of the 23 layers, `n' = 4,915,200`): bottom block of `2^5` points with its twiddles, middle blocks and groups of radix 16/32/64, top blocks of `2^3` points over all `N / 2^3` offsets; the positions above `n'` that layers 1-7 touch are those of the batch buffer, one batch of classes at a time (4.3T). Middle-pass sets `tr_middle = 144,755,752`; top pass, fused, `82,919,424`; one recovery `79,888,384`.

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

## Appendix B: stage B on the truncated set `O1` (yukonautominer entry; the method of LucidSamuel's accepted r = 3 entry `3c3fc3b1`, on the truncated sets of 4.3T; the point loop on root tables of mpjunior92 `1ac48175`, as in `0ccb8799`)

**B.1 Points and layout.** `O1` is the truncated set of 4.3T: `N = 2^23`, `w = psi^2` (`psi = 5^((p-1)/2^24)` of order `2^24`), the subgroup `H_N = <w>`, its 128 depth-7 nodes `{x : x^(2^16) = r_j}` with `r_j` the 128-th roots of unity in transform (bit-reversed) order, and `O1` the first 75 nodes, `n' = 75 * 2^16 = 4,915,200` positions. In the storage order of the truncated transforms of 4.3T (the output order of the radix-2 layers of the forward transform, which the inverse reads), position `k < n'` holds the value at `w^(sigma(k))` with `sigma(k) = rev_23(k)`; the node of position `k` is `j = k >> 16`, because the low 7 bits of `rev_23(k)` are `rev_7(k >> 16)` and `(w^(rev_23(k)))^(2^16) = w^(2^16 rev_7(j)) = r_j`. So the positions `[0, n')` are the 75 nodes of `O1`, node by node, exactly the positions that the passes of 4.3T below layer 7 touch (the dropped nodes `[75, 128)` live only in the batch buffer). (Any exponent map that is additive over the digits of `k`, a bit permutation that keeps each digit within its own bits or its negative, as another arrangement of the passes may give, takes the same digit nest below with other table entries and the same count.) Stage B writes `g_c(x) / OUTSCALE` for `x = w^(sigma(k))` at position `k` of an array `V` of `n'` words; `s = psi^(sigma(k))` is a square root of `x`, and the value is the same for `-s` (section 3).

**B.2 The point loop.** The positions are visited in storage order by the five digits of `k` (3, 4, 5, 5, 6 bits, high digit outermost). The node index `j` (7 bits) is the first two digits; the loop stops at node 75: the top digit takes 5 values (`75 = 4 * 16 + 11`) and the second digit 16 values, 11 in the last top iteration (the bound of the second loop is selected once per top iteration, a comparison and a selection: at most `100` in all). `s = psi^(sigma(k))` is the product over the digits `x_l` of `k` of the table entries `T_l[x_l] = psi^(rev_(d_l)(x_l) * 2^(23 - o_l - d_l))` (`o_l` the bit offset of digit `l`), and `u = 1/(2s)` the product of the inverse tables, the `1/2` folded into the inverse table of the top digit (`Ti_0[x] = 1/(2 T_0[x])`), so there is no row level. Each level holds its partial products `s`, `u` in registers: an outer iteration loads two entries and forms two products (9 with its loop control; the top level loads its two entries without a product and is charged 9 as well), the innermost iteration is the 18 of section 3, every loop exit 2; per trial `c' = c + E0_0` and the start pointer 2. Levels: 3-bit digit: 5 iterations, `5 * 9 + 2 = 47`; 4-bit digit: 75 iterations, `75 * 9 + 2 * 5 = 685`; 5-bit digit: 2,400 iterations, `2,400 * 9 + 2 * 75 = 21,750`; 5-bit digit: 76,800 iterations, `76,800 * 9 + 2 * 2,400 = 696,000`; 6-bit digit (innermost): 4,915,200 iterations, `4,915,200 * 18 + 2 * 76,800 = 88,627,200`; with the 2 per trial `89,345,684`, and with the bound selection `89,345,784` operations (was `114,344,743` for the `6,291,456` positions of `0ccb8799`). Tables: `5 + 16 + 32 + 32 + 64 = 149` entries and their inverses, `298` words, built offline (6.2; static data, section 7).

**B.3 The truncated inverse.** `V` holds the values of `g_c / OUTSCALE` on `O1` in the storage order of 4.3T; one truncated inverse of 4.3T returns the coefficients of `g_c` up to a nonzero scalar, which the normalisation to monic removes (with `1/OUTSCALE`; no scaling pass is run). It is the inverse that the exit of stage C runs twice (for `kappa R` and for `g`), without the scaling of 2 per point that the exit fuses into it, and the inverse half of a Graeffe step of 4.3G with an unfused bottom pass. Charges, all from the pass charges of Appendix E.1:
* inverse bottom pass on `O1`: `375` per 32-point block (the loads, the 5 inverse layers of 16 butterflies at 3, the block scaling `diag(1, c^-1 J)`, the stores, the 31 twiddles from the two-level table with the block control and pointer updates). This is the bottom block of a squaring step on `O1` without its 5 forward layers (`240`) and its pointwise map at 4 per point (`128`): E.1 charges that pass `114,124,820 = 153,600 * 743 + 20` and `743 = 375 + 240 + 128`. Here `153,600 * 375 + 20 = 57,600,020`.
* one inverse middle-pass set: `144,755,752` (E.1, `tr_middle`).
* the inverse top pass, storing the coefficients into the array of `g` (positions above `n'` of each class batch in the batch buffer): `50,413,568` (E.1, the inverse top pass of a Graeffe step).
* the recovery of the dropped subtrees `{75}`, `{76..79}`, `{80..95}`, `{96..127}` from the known zero chunks `P_k = 0`, `k >= 75` (valid: `deg g_c = m < n'`): `79,888,384` (E.1).
* total `57,600,020 + 144,755,752 + 50,413,568 + 79,888,384 = 332,657,724`. Check against E.1: the exit's two truncated inverses with their scaling, the frees and the closing control are `684,976,750 = 2 * (332,657,724 + 2 * 4,915,200) + 502`.

The coefficients at `m < i < n'` come out zero (`deg g_c = m`). Normalisation to monic: the test that the leading coefficient is nonzero `4`, its inversion `1,346` (the inversion charge of Appendix S), and the `m + 1 = 4,882,813` coefficients at 8 (load, multiplication, store with its address, 3 of control) `39,062,504`: `39,063,854`. The two-level root table of the inverse bottom pass (`16,384` words, the table stage C builds for its bottom passes; stage C still builds its own copy, its row unchanged) is built by stage B at 6 per entry (one multiplication, one store with its address, 3 of control) with its two generators: charged `120,000`. The pool requests and frees of `V`, the batch buffer (`8,192` words, as in stage C) and the table: `1,000`; the plan of the inverse, with the constants of its middle, top and recovery passes formed from the root tables of B.2 by squarings and products (the step and chain constants of each pass are charged inside the pass, 4.2): `5,000`; the stage bookkeeping and the start of the stage: `10,000`. These four replace the twiddle table, the inverse transform of size `H` and the normalisation of the base row (`584,507,190`). The inverse-only bottom block is a new block body (four unrolled copies, at most `6,000` bytes, section 7).

Row B `= 9,830,400 * 183 + 89,345,784 + 332,657,724 + 39,063,854 + 120,000 + 1,000 + 5,000 + 10,000 = 1,798,963,200 + 461,203,362 = 2,260,166,562` (was `3,001,524,829`).

**B.4 Memory.** Stage B holds the array of `g` (from stage A, `n'` words), `V` (`n'` words), the batch buffer and the root table: `157,286,464 + 157,286,464 + 262,208 + 524,352 = 315,359,488` bytes with their headers (was `392,167,616`: the array of `g`, the `H`-word array and the `2^20`-entry twiddle table). `V`, the buffer and the table are freed before stage C in the reverse order of their requests, so the two-ended pool returns to its state after stage A; the walk of Appendix E.3 from stage C on, the high-water mark `629,935,808` and the arena are unchanged (the E.3 program output is that of `0ccb8799`; its stage-B lines predate this entry). The root tables of B.2 (`298` words in place of `406`), the working set of their inversion (`128` words in place of 64, reused after the literals of Appendix L) and the new block body (`6,000` bytes) fit in the term of section 7 for `L`, the tables and stage E, `28,672` bytes, as before (its content at most `27,364` bytes, was `22,772`, plus the growth of the point-loop nest, a few hundred bytes, below `28,672`): footprint `630,744,440` bytes, `memory_log2_bytes = 29.23249`, unchanged.

**B.5 Check.** The program below runs the loop of B.2 on toy plans with an operation counter (subgroup of order `2^a`, `T` of `2^t` nodes, the node index split over the first two digits), asserts at every position that the node of the position is in `O1` and its point `x = w^(rev_a(k))` satisfies `x^(2^(a-t)) = r_j`, `s^2 = x` and `2 s u = 1`, checks that the counter equals the closed form (the same per-level constants, so this checks the iteration counts of each level and the points, not the constants; the `100` of the bound selection is added by hand), and prints the closed form for r = 4 (without the `100` of the bound selection). Output:

```
plan 2^7, 5 of 8 nodes (node index over the first 2 digits), digits [2, 1, 2, 2]: 80 positions, 1752 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^9, 13 of 16 nodes (node index over the first 2 digits), digits [2, 2, 3, 2]: 416 positions, 8823 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^12, 29 of 32 nodes (node index over the first 2 digits), digits [3, 2, 2, 3, 2]: 3712 positions, 78711 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^11, 37 of 64 nodes (node index over the first 2 digits), digits [3, 3, 2, 3]: 1184 positions, 23406 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
iterations per level, r = 4 (N = 2^23, 75 of 128 nodes, n' = 4,915,200), digits [3, 4, 5, 5, 6]: [5, 75, 2400, 76800, 4915200]
closed form at 18 per point: 89345684
```

```python
"""Appendix B check: the stage-B point loop on the truncated set O1 (positions [0, n') of the point sets of 4.3T).
Plan: the subgroup H_N of order N = 2^a (w = psi^2, psi of order 2^(a+1)), node index = the top t bits of the position,
O1 = the first T nodes (n' = T * 2^(a - t) positions).  Position k (k < n') holds the value at w^(sigma(k)), sigma a
bit permutation of the a-bit index (here the bit reversal of the radix-2 layers of 4.3T; any bit permutation that maps
each digit to its own bits gives the same nest with other tables).  The loop visits the positions in storage order by
the digits of k (top digit = the node, T of its 2^t values), forms s = psi^(sigma(k)) (s^2 = w^(sigma(k))) and
u = 1/(2s) as products of one entry per digit level (the 1/2 folded into the inverse table of the top digit), asserts
s^2 = w^(sigma(k)) and 2 s u = 1 at every position, counts the charged operations (digit iteration 9, innermost
iteration INNER (the innermost charge of section 3), every loop exit 2, per trial 2) and compares the count with the closed
form nest(T, digits).  The node index (the top t bits) may be split over the first NT digits; then the first digit takes
ceil(T / 2^(t - d_0)) values and the next ones are cut at the node T.
Standard library only."""
p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001

def rev(x, bits):
    return int(format(x, '0%db' % bits)[::-1], 2) if bits else 0

INNER = 18
NT = 2          # number of digits that make up the node index

def counts(T, digits):
    """iterations per level: positions k of O1 visited by the nest (the node index split over the first NT digits)"""
    t = sum(digits[:NT]); its = []
    for l in range(len(digits)):
        hi = sum(digits[:l + 1])                    # bits of k fixed after level l
        if hi <= t:                                 # node-index levels: prefixes x of the node index with x * 2^(t-hi) < T
            its.append(-(-T // 2 ** (t - hi)))
        else:
            its.append(T * 2 ** (hi - t))
    return its

def nest(T, digits, inner=None):
    """closed form: level l iterations at 9 (INNER innermost), 2 per parent iteration for its exit (2 at the top), 2 per trial."""
    inner = INNER if inner is None else inner
    its = counts(T, digits); tot = 2
    for l, n in enumerate(its):
        tot += n * (inner if l == len(its) - 1 else 9) + 2 * (its[l - 1] if l else 1)
    return tot

def run(T, digits):
    a = sum(digits); N = 2 ** a
    psi = pow(5, (p - 1) // (2 * N), p)            # order 2N (5 generates F_p^*)
    assert pow(psi, N, p) == p - 1
    w = psi * psi % p
    offs, o = [], a
    for d in digits:                               # bit offsets, high digit first
        o -= d; offs.append(o)
    # T_l[x] = psi^(sigma(x * 2^o_l)) = psi^(rev_d(x) * 2^(a - o_l - d)) for sigma = rev_a
    Tb = [[pow(psi, rev(x, d) * 2 ** (a - offs[l] - d), p) for x in range(2 ** d)] for l, d in enumerate(digits)]
    Ti = [[pow(t, p - 2, p) for t in row] for row in Tb]
    Ti[0] = [pow(2 * t, p - 2, p) for t in Tb[0]]  # the 1/2 folded into the top inverse table
    cnt = [2]; seen = 0
    def level(l, s, u, k):
        nonlocal seen
        t = sum(digits[:NT]); hi = sum(digits[:l + 1])
        if hi <= t:                                # node-index digit: stop at the node T
            rng = [x for x in range(2 ** digits[l]) if ((k >> (a - hi + digits[l])) * 2 ** digits[l] + x) * 2 ** (t - hi) < T]
        else:
            rng = range(2 ** digits[l])
        for x in rng:
            s1 = Tb[l][x] if l == 0 else s * Tb[l][x] % p
            u1 = Ti[l][x] if l == 0 else u * Ti[l][x] % p
            k1 = k + x * 2 ** offs[l]
            if l == len(digits) - 1:
                cnt[0] += INNER
                e = rev(k1, a)
                assert k1 >> (a - sum(digits[:NT])) < T                                      # the node of position k1 is in O1
                tb = sum(digits[:NT]); assert pow(w, 2 ** (a - tb) * e, p) == pow(w, 2 ** (a - tb) * rev(k1 >> (a - tb), tb), p)   # x^(2^(a-t)) = r_j, j = k1 >> (a-t)
                assert s1 * s1 % p == pow(w, e, p) and 2 * s1 * u1 % p == 1
                seen += 1
            else:
                cnt[0] += 9
                level(l + 1, s1, u1, k1)
        cnt[0] += 2
    level(0, 1, 1, 0)
    assert seen == T * 2 ** (a - sum(digits[:NT])) and cnt[0] == nest(T, digits)
    return cnt[0], seen

if __name__ == '__main__':
    for T, digits in ((5, [2, 1, 2, 2]), (13, [2, 2, 3, 2]), (29, [3, 2, 2, 3, 2]), (37, [3, 3, 2, 3])):
        c, s = run(T, digits)
        print('plan 2^%d, %d of %d nodes (node index over the first %d digits), digits %s: %d positions, %d operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok'
              % (sum(digits), T, 2 ** sum(digits[:NT]), NT, digits, s, c))
    print('iterations per level, r = 4 (N = 2^23, 75 of 128 nodes, n\' = 4,915,200), digits [3, 4, 5, 5, 6]:', counts(75, [3, 4, 5, 5, 6]))
    print('closed form at %d per point: %d' % (INNER, nest(75, [3, 4, 5, 5, 6])))
```

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `671e3ea7`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
