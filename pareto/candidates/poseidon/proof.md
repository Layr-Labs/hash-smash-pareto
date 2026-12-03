# Orchard Poseidon, r = 7: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, value-domain powering on truncated point sets with radix-16/32/64 passes, a Graeffe prefix, inversion-free half-gcd on three rows, running twiddle factors, one centre; stage B on the truncated point set O1

## 1. Claim

Target: `poseidon-orchard-r7-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, seven partial rounds 4, 5, 6, 7, 8, 9 and 10, full rounds 60-63, state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

This entry is an algorithm (sections 2-4) with an operation count that bounds every run (sections 6-7) and a success probability derived from two score-critical premises: `H-ONE` (section 9.1), a statement about the fraction of centres at which the fixed digest polynomial has between 1 and 16 usable roots, and `H-NORMAL` (section 9.5), a statement about the normality of the remainder sequence that enters only the success probability. Section 9.2 derives the success probability from them.

* The algorithm: draw a centre `c` from two fresh random words, `c = (w1 2^256 + w2) mod p` (within statistical distance `p/2^512` of uniform on `F_p`, 4.1.1), build the odd part `g_c` of the line polynomial by evaluation and one inverse transform, replace `g_c` by its 27-fold Graeffe transform `g = g_c^(27)` (monic, degree `m`, its roots the `2^27`-th powers of those of `g_c`; section 4.3G), compute `R = S^((p-1)/2^28) mod g` in the value domain by Montgomery powering on two truncated point sets `O1`, `O2` of `n' = 1165 * 2^19 = 610,795,520` points (1165 of the 2048 depth-11 nodes of the subgroup of order `2^30` and of its coset; the method of bradcush `b30de9bf`/`a41aecdd`, there 15 of 16 nodes, section 4.3T; radix-16, radix-32 and radix-64 middle passes and a radix-64 bottom pass under the 256 field registers of the declared register file, nothing spilled, 4.2), every product transform of stages C and D with running twiddle factors in the block form of 4.2 (no twiddle table in either stage), take `G = gcd(g, R - 1)` by the inversion-free half-gcd on three rows of bradcush `4bcabff8` (outer step `k = 2^j - 1 <= 2^26 - 1`; in each node the operand windows are folded onto the three rows in one loop and the matrix-vector maps are two-output passes, section 4.4; each matrix applied to the whole pair in place, applies longer than `3 * 2^26` by the in-place block products of block length `3 * 2^23` of the memory cap of weijiekoh `a78f526e`, or, where cheaper by charge, by the direct whole-pair and fixed-slot apply plans of 0xplemonade's `ff21bd28` and the in-place direct apply of 0xplemonade's r = 7 entry `390451a3`; the node's matrix leaves its arena by the coefficient-matrix handoff of 0xplemonade's r = 10 entry `44b38621`, section 4.4), charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case, and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^28) = y` and `F(c + s) = F(c - s)` among at most `2^27` candidates (4.1.3), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39209`: a lower bound for the probability, over the algorithm's fresh random words, that the centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1), `delta = 0.001` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `eps_iso <= 2.371e-15`, `eps_coin <= 65 p / 2^512 <= 1.404e-76`, `eps_g <= 2^27 n' (D - 1) / p < 2^-167` (the centre makes `g` vanish at a point of `O1`, 4.3G) (sections 4.1.1, 4.3T, 9.2). The value the formula gives is `0.392099999999997628` (at or above the organizer floor 0.39); the claim is that value floored at five decimals.
* `time_log2 = 37.04962` in target-compression units (`C(7) = 363` primitive operations per unit): the operation count that bounds every run, derived in section 6 as `T_fixed + K * T_trial + T_off` with `K = 1`, stage C a Graeffe prefix of 27 steps (4.3G) and value-domain powering on truncated point sets (4.3T), stage D the inversion-free half-gcd on three rows charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (4.4, 6.3; the time bound holds for every sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work), stage E at its cap of `Z` rounds at degree `DMAX`, and the scan of stage F at its cap of `2^27` candidates (4.1.3). `N_max = 51,635,770,475,609` operations, `log2(N_max / 363) = 37.04961...`, rounded up at five decimals. The offline derivation of the constants (section 6.2) is counted, at most `605,729` operations, and charged at its declared cap of 1,000,000 operations; that cap is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 36.18734` (`78,248,236,500` bytes, section 7). Under the pareto convention `time_log2 + max(0, memory_log2_bytes - 20)` this gives `37.04962 + 16.18734 = 53.23696`; the time-only scalar is `37.04962`, and the memory is reviewed separately.
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; every random field element is drawn from two fresh words, at most `65` field elements (`130` words) per run (section 4.1.1), and a draw costs 63 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^13`, then the roots of its odd part about a centre, found, after a Graeffe prefix (Dandelin-Graeffe root squaring), with a gcd against `S^((p-1)/2^28) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 7 entry `3396e2d0` (time + memory penalty 53.24945, the same algorithm and package), three changes, all in rows B, E and F (credits in dependencies.json). (i) Line program (rows B, F): each line evaluation is one execution of the straight-line program `L` of Appendix L, `L(x) = F(x - E0_0) / OUTSCALE`, scaled lanes and sparse partial rounds, `135 + 12 r = 219` operations in place of `155 + 21 r = 302`: the form of mpjunior92's r = 7 entry `a5cf9f85` (its listing form read as text in its r = 10 entry `4c6dc4cf`, Appendix L), built by our own program from the organizer constants and checked against the reference rounds (L.2). (ii) Stage-B point loop (row B): the positions of the transform input are visited in storage order and `s`, `1/(2s)` come from digit-factored root tables, the method of mpjunior92's r = 3 entry `1ac48175` (read as text), here on the mixed-radix layout of our plan (Appendix B of `4c283864`): 18 operations per point beside the two evaluations in place of 231 (the 28-bit bit-reversed index and its call, 210, the row counter and the two recurrences). (iii) Stage E register-resident (row E): the procedure and closed-form charge of `4c6dc4cf` Appendix S, as in `a5cf9f85`, `R(16) = 196,915` per round (Appendix S). Row B `455,818,731,465` (was `760,889,235,868`), row E `12,603,760` (was `166,081,821`), row F `60,399,340,952` (was `82,679,483,798`); rows A, C, D, G, the arena and the allocation walk are unchanged; `32,768` bytes of code and static data are added (section 7): footprint `78,248,216,020` bytes (was `78,248,183,252`); time_log2 `37.05301` (was `37.06211`), time + memory penalty `53.24035` (was `53.24945`; `a5cf9f85`: 53.24513); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. **Yukonautominer entry: stage B on the truncated set `O1`** (Claude Opus 5.5 in Claude Code; on Jbenisek's accepted r = 7 entry `4c283864`, which is this package before the change and the 'this entry' and 'our' of the text above; line numbers before the appendices kept). The method of LucidSamuel's accepted r = 3 entry `3c3fc3b1` (stage B evaluated on the truncated point set of stage C and interpolated by its truncated inverse), ported to r = 7 (the same port as our r = 4, r = 5 and r = 6 entries, filed or queued). Stage B no longer evaluates the odd part on the `H = 3 * 2^28 = 805,306,368` points of a subgroup of order `H` and interpolates it by an inverse transform of size `H` with a `2^27`-entry twiddle table: it evaluates it on the `n' = 610,795,520` points of the truncated set `O1` of 4.3T (the first 1165 of the 2048 depth-11 nodes of the subgroup of order `2^30`; `n' >= m + 1`, so the values determine `g_c`, by the CRT of 4.3T), with the point loop on new digit root tables, in the storage order of 4.3T (Appendix B), and interpolates by one truncated inverse of 4.3T into the array of `g` (an inverse-only bottom pass, one inverse middle-pass set, the inverse top pass storing into `g`, the recovery of the dropped subtrees; the inverse the exit of stage C runs, Appendix E.1, without its scaling), then normalises to monic. Row B: `1,221,591,040` executions of `L` at `219`, `267,528,437,760` (was `1,610,612,736` executions, `352,724,189,184`); the point loop `11,100,953,486` (was `14,636,123,695`); the truncated inverse `50,523,345,488`, the monic normalisation `4,882,813,854`, the two-level root table of the bottom pass `120,000`, the pool requests `1,000`, the plan `5,000`, the stage bookkeeping `10,000` (in place of the twiddle table, the inverse transform of size `H` and the normalisation, `88,458,418,586`): row B `334,035,686,588` (was `455,818,731,465`), every other row unchanged. `N_max = 51,635,770,475,609` (was `51,757,553,520,486`), `time_log2 = 37.04962` (was `37.05301`); the stage-B live peak `39,145,373,952` bytes (was `49,610,227,904`), below the stage-C high-water mark, every stage-B block but `g` freed before stage C, so the arena is unchanged; footprint `78,248,236,500` bytes (`+20,480` in the term of code and static data for `L`, the tables and stage E: the root tables of Appendix B, `650` words in place of `550`, the working set of their inversion, and the inverse-only bottom block as a new block body), `memory_log2_bytes = 36.18734` (unchanged); time + memory penalty `53.23696` (was `53.24035`, `-0.00339`). The offline bound of 6.2 is restated for the new tables with the output literals of the new root tables counted (at most `605,729`, inside the cap). H-ONE, H-NORMAL, the success bound and the experiments are unchanged: `g_c` is the same polynomial, computed from other points.
* Against our r = 7 entry `68328ed9` (time + memory penalty 53.33397, the same algorithm and package), six changes, each counted by the program of Appendix E. (i) The Newton doubling products of stage C (`g f_l`, `l -> l2 = min(2 l, ell)`) are cyclic on `N >= l2` points in place of `N >= l2 + l - 1`: the wrapped terms land below `l`, which is not read; the transform array of these products is `3 * 2^26` words (was `3 * 2^27`) (4.3T); the Newton row of E.1 falls from `243,855,641,376` to `209,469,470,033`. (ii) The reciprocal of the Newton phase is allocated first at the high end, so that the frees of the reversed `g` and of the transform array lower the high end before the array of the quotient product (4.3T, 7). (iii) Layers 1-7 of stage C run in batches of `2,048` classes (was `65,536`): `4,096` batches, a batch buffer of `112,640` words and a tail and batch buffer of `1,685,504` words (was `3,604,480` and `5,177,344`); the per-batch charges are in rows C and E.1 (4.3T). (iv) The node arena and the matrix blocks of an outer step are requested at the high end of the pool beside `R`, the apply spectra at the low end beside `g` (4.4, 7); the largest sum of the two ends over the stage-D events is `77,745,619,456` bytes (was `79,893,103,552`). (v) The transforms of the stage-D applies split their layers into passes of at most 7, the last pass included, as 4.2 states for rows without a fused pass (`68328ed9` counted them with the 4-layer last pass of a fused product) (4.2, 4.4). (vi) In the node of 4.4 the four chunks of each of `a`, `b` are folded onto the three rows in one loop (22 operations per position) in place of a copy and three accumulating passes per row, and each matrix-vector map of the node is one two-output pass of 20 operations per point (the direct apply of 4.4 (i)) in place of two passes per output; the two loop bodies are counted as code, `1,368` bytes (4.2, 4.4, 7). Row C `39,613,855,587,716` (was `39,647,009,933,139`), row D `11,627,462,697,177` (was `13,424,624,788,955`); footprint `78,248,183,252` bytes, `2^36.18734` (was `80,152,039,100` bytes, `2^36.22203`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. 
* Against our r = 7 entry `cedad96e` (time + memory penalty 53.37057, the same algorithm and package), three changes. (i) Stage C on the 256 field registers of the declared file, re-split (4.3T, 4.3G): the 30 layers split 3 | 4, 5, 6, 6 | 6 in place of 3 | 4, 6, 6, 7 | 4 (the cheapest of the splits we counted); a radix-32 middle pass whose 32 values and 31 twiddles stay in registers, nothing spilled; the bottom pass runs 64-point blocks with their 63 twiddles in registers, the fused Graeffe bottom pass the 64-point blocks of `E` and `O` together; the new block bodies are counted as code, `86,988` operations of unrolled and straight-line code in all (was `58,604`; 4.2, 7). (ii) The apply of each outer step may also be the in-place direct apply of 0xplemonade's r = 7 entry `390451a3` (the direct whole-pair plan with `a` and `b` transformed in their own arrays when `lc <= N <= lb`, charged as the direct plan, only the four matrix spectra allocated; 4.4): 6 fixed-slot, 20 direct in place, 9 direct. (iii) The node returns its matrix inside its bump arena; the four entries are moved to the base of the arena, the arena is released and the matrix blocks are allocated over its base (the coefficient-matrix handoff of 0xplemonade's r = 10 entry `44b38621`, read as text; `4 (7 (2^j + 1) + 2) + 20` operations per outer step; 4.4), so the matrix and the arena never coexist and the stage-D live peak (`77,745,620,416`) falls below the stage-C peak (`80,140,182,848`), which now sets the high-water mark (7). Row C `39,647,009,933,139` (was `39,768,447,264,595`), row D `13,424,624,788,955` (was `13,407,534,969,915`); footprint `80,152,039,100` bytes, `2^36.22203` (was `82,052,845,756`, `2^36.25584`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. Our entry `cedad96e` against our r = 7 entry `56272e37` (time + memory penalty 53.46482, the same algorithm and package), two changes. (i) The union-machine charges of 0xplemonade's entries `289154d1` (r = 7) and `1dcbb731` (r = 6), built on our r = 15 entry `c7ef0551`, in our cost model: the register file is one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers (was 104: 64 field and 40 integer), `12,544` bytes counted in the footprint (4.2, 7); the product passes of rows C and D take up to seven layers, the layers of each row split by the cheapest sequence of passes, the last (fused) pass of a product at most four (4.2); at position 0 of every product pass the running root is 1, and each of its blocks runs a straight-line variant whose `2^k - 1` butterflies with twiddle 1 cost 2 in place of 3, with 3 control more per pass (4.2); the middle layers of the truncated transforms of stage C split 4, 6, 6, 7 in place of 4, 4, 5, 5, 5 (radix-64 and radix-128 blocks with their group twiddles in registers; the first, batched, pass keeps radix 16, so the batches are unchanged; 4.3T); the unrolled and straight-line block bodies are `86,988` operations of code (was `8,655`), one 4-byte instruction each (4.2, 7). (ii) The apply of each outer step on the inversion-free node is the cheaper by charge of the in-place apply of the memory cap and the direct whole-pair and fixed-slot apply plans of 0xplemonade's r = 10 entry `ff21bd28` (read as text, charged in our cost model; 4.4): here all 35 such steps take a plan of `ff21bd28` (6 fixed-slot, 29 direct). Row C `39,647,009,933,139` (was `41,390,390,226,269`), row D `13,424,624,788,955` (was `15,430,480,151,195`); footprint `80,152,039,100` bytes, `2^36.22203` (was `82,055,848,008`, `2^36.25589`); H-ONE, H-NORMAL, the success bound and the experiments are unchanged. Our entry `56272e37` against our r = 7 entry `0d5fd99e` (time + memory penalty 53.66591), three changes to its algorithm: (i) the product step `M = M1 [[Q, 1], [b^2, 0]] M2` of each half-gcd node runs on the two rows `Y - 1`, `Y + 1` (`2n` points) in place of three; its entries have degree at most `2n - 1` on the normal sequence (4.4); (ii) every product pass of stages C and D (the Newton and quotient products of 4.3T, the node products and the applies of 4.4) runs in the block form with running twiddle factors of our r = 8 entry `27fbfbe7` (4.2), as 0xplemonade's r = 7 entry `dde74bba` (53.60434) does for the node products; neither stage builds a twiddle table, so the stage-D table of `2^24` entries leaves the memory (7); (iii) the block loops of the transform passes of rows C and D are unrolled by four, a block charged 3 control in place of 5 (4.2), with `34,620` bytes of code (one 4-byte instruction per operation, 4.2) added to the footprint (7). The machine declares its integer address registers: one register file of 104 words, 64 field registers of 256 bits plus 40 integer registers (4.2), `3,328` bytes counted in the footprint (7), and the `576`-byte working set of the offline derivation (6.2) is counted in the footprint. Row C `41,390,390,226,269` (was `41,812,848,268,920`), row D `15,430,480,151,195` (was `23,169,854,954,737`); the footprint `82,055,848,008` bytes is claimed rounded up at five decimals, `2^36.25589` (was `2^36.266` at three). The premise `H-NORMAL` is declared at `delta = 0.001` in place of `0.003` (9.5), so the success bound is `0.39209` (was `0.39009`, 9.2), and the H-ONE organizer-counted tests are euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 in place of the one-centre tests (10.5.2). Our entry `0d5fd99e` against our r = 7 entry `706a2b7c` (time + memory penalty 53.69942), one change to its algorithm: a Graeffe prefix (4.3G). Stage C first applies 27 Graeffe steps `g(Y) <- E(Y)^2 - Y O(Y)^2` on `O1` (`127,253,062,382` operations each) and then raises `S` to `(p-1)/2^28` (199 squaring steps in place of 226); the gcd keeps exactly the `2^27`-th powers of the usable roots (`1 <= deg G <= k(c)`), and stage F finds the root of `g_c` above the isolated one by a scan of at most `2^27` candidates on the line map (4.1.3). Row C `41,812,848,268,920` (was `43,442,204,569,481`), row F `82,679,483,798` (was `47,012`); memory unchanged. `H-NORMAL` is stated for the pair of the transformed polynomial and its organizer-run tests compute that pair (9.5, 10.5.1); `H-ONE`, every other charge and the other experiments are unchanged.
* Prior entries: `706a2b7c` (53.69942) is our r = 7 entry `3901ce7c` (time + memory penalty 53.75572, the same algorithm and package) with three changes in stage D (4.2, 4.4, 7): (i) the stage-D twiddle table is that of its largest transform, the `3*2^25` points of the products of the `j = 26` node (`2^24` entries), in place of a table for `3*2^28` points; (ii) the block products of the memory cap run at the block length `3 * 2^23` (transforms of `3 * 2^24` points) in place of `3 * 2^22`; (iii) each `3*2^a`-point block transform is charged as the radix-3 layer and three rows of `2^a` points, as every `3*2^a`-point transform of this model, and the block size enters the plan_invN misses as one more size. Row D `23,169,854,954,737` (was `22,811,543,133,445`); memory `2^36.266` (was `2^36.330`), the allocator high-water mark of one trial, reached in stage D at the allocation of the `j = 26` node arena (section 7). Every other charge, the premises and the experiments are unchanged. `3901ce7c` (time + memory penalty 53.75572) is our r = 7 entry `2bacc5bb` (54.23018) with three changes: (i) the loads and stores of the data words of the transform-pass blocks of 4.3T are charged one operation each, base plus index (4.2; the wording of the accepted `89b451ff` and `070a02b2`); (ii) the outer steps of stage D run bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`; the transform reuse of `b30de9bf`), as in our r = 3 entry `bcf8e01c`, ported to `r = 7` and charged in this cost model (section 4.4), in place of the lean cofactor-free node of bradcush `e6dcb600`/`1aa56884`; (iii) layers 1-7 of the truncated transforms run class-batch by class-batch with the positions above `n'` of the batch in a `3,604,480`-word buffer and the `1,572,864` positions above `n'` below layer 7 in a tail buffer, in place of the scratch of `N - n' = 462,946,304` words (4.3T, 7). `2bacc5bb` improves our r = 7 entry `538ef0ed` (the one-centre algorithm of our r = 6 entry `c318f442` with bradcush's truncated-point-set stage C, entries `b30de9bf`, `a41aecdd`, the lean cofactor-free half-gcd with the memory cap of weijiekoh's entry `a78f526e`, and the memory schedule of 0xshikhar's entries `52120fad`, `716c3818`) by three changes: (i) the kernel charges of stage C (4.3T): the pruned top pass, the recovery with the path value in a register, the scaling fused into the adjacent pass, and the batch-inversion chunk in the scratch above `n'`; (ii) each line evaluation of stage B charged at the operations it executes, `155 + 21 r = 302`, in place of `C(7) = 363` (section 3), as in our r = 4 entry; (iii) the transforms of stage C run radix-16 and radix-32 passes on the 64-register machine stated as a restriction in claim.json (4.2, 4.3T), as in our r = 3 entry `ef123c2b`. The premises, the coins, stages A and E-G and the organizer-run tests are those of `538ef0ed` (`H-ONE` at `q = 0.3931`, `H-NORMAL` at `delta = 0.003` (here `0.001`) with the split of cryptogakusei's entry `4888e783`, the ABORT discipline of bradcush's `e6dcb600` and the test form of gta6rp's entry `bef31fdd`); the organizer-run tests of this entry differ from those: the H-NORMAL tests compute the Graeffe pair (euclid-normal-...-g27, 10.5.1), and the H-ONE tests are euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 in place of the one-centre tests (10.5.2). The memory is the allocator high-water mark of the one trial (section 7).
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1), a statement about the fraction of good centres, and `H-NORMAL` (score-critical for the success probability only, section 9.5), bradcush's premise on the normality of the remainder sequence stated with the allowance `delta = 0.001` and supported by organizer-run tests. Both are statements about probability. The machine (392 registers, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory; constants as immediates; every load, store and spill counted) is stated as a restriction in claim.json, as the accepted entries `89b451ff` and `fb176310` state theirs, not as a heuristic (4.2). The costs are the declared cost model of this entry: the charging rules of section 4.2 with that register file, the inversion-free half-gcd of stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (Appendix E). Everything else is proved or counted here.

## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`. `(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`. The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant `M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let `(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, `d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i` (the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10 (partial), 60, 61, 62, 63 (full) put thirteen S-box layers on top of an affine map, and the digest is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^13 = D = 1,220,703,125`. The leading coefficient is obtained by propagating leading coefficients through the thirteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used: `f_D(0) = 0x28cf6129b49568f76cbbcb977dae09a15d9b0b6c18a191886de5f7aae3a6297b` (computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau` against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`), hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 610,351,562`, `g_c` has degree exactly `m` and leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`, `W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The useful roots are the roots in `F_p` with `S^((p-1)/2) = 1`: they are the roots of `gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p`; `S = 0` is not a root of `S^((p-1)/2) - 1`). This gcd divides the squarefree `S^((p-1)/2) - 1`, so it is a product of `k(c)` distinct linear factors over `F_p` (9.1); stage D computes instead the gcd of 4.3G, whose roots are their `2^27`-th powers.

Construction of `g_c` by evaluation (yukonautominer entry; Appendix B). Let `O1` be the truncated point set of 4.3T: the first 1165 of the 2048 depth-11 nodes of the subgroup `H_N` of order `N = 2^30` (generated by `w = psi^2`, `psi` of order `2^31`, `2^31 | p - 1`), `n' = 1165 * 2^19 = 610,795,520 >= m + 1` points. For `x = s^2` in `O1`, `g_c(x) = (F(c + s) - F(c - s)) / (2 s)`. A polynomial of degree `< n'` is determined by its values on the 1165 nodes and is returned from them by one truncated inverse transform of 4.3T (the CRT for the moduli `Y - r_j`, `Y = X^(2^19)`, 4.3T); `deg g_c = m < n'`, so its values on `O1` give `g_c` exactly, and its coefficients at `m < i < n'` come out zero. Stage B writes the value at the point of position `k` (`k < n'`) of the storage order of 4.3T, runs one truncated inverse (an inverse-only bottom pass, one inverse middle-pass set, the inverse top pass storing the coefficients into the array of `g`, the recovery of the dropped subtrees; the inverse that the exit of stage C runs, Appendix E.1, without its scaling, which the normalisation to monic absorbs) and normalises to monic. (Entry `4c283864` evaluated at the `H = 805,306,368 = 3 * 2^28` points `omega^i` of a subgroup of order `H` and interpolated by one inverse transform of size `H`.) Each of the `2 n' = 1,221,591,040` evaluations is one execution of the line program `L` of Appendix L at `x = c' + s` or `c' - s` (`c' = c + E0_0`, one addition per trial): `L(x) = F(x - E0_0) / OUTSCALE`, `135 + 12 r = 219` operations at `r = 7`, so the stored values are `g_c(x) / OUTSCALE`, which the normalisation to monic absorbs; rounds 0 and 1 are not executed (section 2). `(F(c + s) - F(c - s)) / (2 s)` is even in `s`, so either square root `s` of `x` gives the value at `x`. The loop of Appendix B visits the `n'` positions in the storage order of 4.3T and takes `s` and `1/(2s)` from digit-factored root tables: per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls 2, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 18 operations beside the two evaluations; the outer levels and the tables are itemised in Appendix B. The two-level root table of the bottom pass of the truncated inverse (`16,384` words, as in stage C, 4.3T) is built by stage B (`16,384` entries at 6: one multiplication, one store with its address, 3 of control, and its two generators; charged `120,000`) and freed with the evaluation array and the tail and batch buffer before stage C.

## 4. The algorithm (one centre, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   constants (once; no twiddle table: stage B builds the root table of its truncated inverse; the product passes of stages C and D use running twiddle factors, 4.2)
setup:  the line (line_setup) (once)
for t = 1, ..., K (K = 1):            [the test t <= K is made at the start of the trial; no exit except success]
  A  c := (w1 * 2^256 + w2) mod p from two fresh random words w1, w2 (4.1.1)
  B  g := monic g_c, by section 3 (1,221,591,040 executions of L, Appendix L, at the 610,795,520 points of the truncated set O1 of 4.3T in the loop of Appendix B + one truncated inverse of 4.3T + the nonzero-leading-coefficient test + normalisation)
  C  g := g^(27): 27 Graeffe steps on O1 (section 4.3G); R := S^((p-1)/2^28) mod g, in the value domain on the truncated point sets O1, O2 of n' = 610,795,520 points (section 4.3T): 199 squaring steps, 45 of them also multiplying by S
  D  G := gcd(g, R - 1) (monic): the inversion-free half-gcd on three rows with the in-place applies of the memory cap (section 4.4), charged for the normal remainder sequence with the quotient and return tests; on any other case ABORT (6.3)
  E  if deg G = 0 or deg G > DMAX: trial ends. Otherwise isolate a root y of G (4.1.2); if none within Z = 64 rounds (Appendix S): trial ends.
  F  u := a 2^28-th root of y (28 Tonelli-Shanks square roots, 2-adicity 32); for j = 0, ..., 2^27 - 1: s := u mu^j, until L(c' + s) = L(c' - s); W1 = c + s, W2 = c - s (4.1.3); tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (300 operations each) are equal and the pairs differ -> output; otherwise the trial ends
```

4.1.1 Coins (ruling `04c0dd43`, finding F-EVAL-001). The only randomness is the cost-model random-word primitive. Every random field element of the algorithm (the centre `c` of stage A and each shift of stage E) is drawn from two fresh 256-bit words `w1, w2`: each is reduced mod `p` by three conditional subtractions (exact, `2^256 < 4p`), and `x = (w1 mod p) * (2^256 mod p) + (w2 mod p)` in `F_p`, i.e. `x = (w1 2^256 + w2) mod p` with `w1 2^256 + w2` uniform on `[0, 2^512)`. There is no rejection and no retry. A draw is 63 operations: per word 1 random-word operation, 1 load, 1 store, 3 control, the reduction 9 and its loop control 11 (26 per word, 52), two Montgomery conversions 2, the load of the constant `2^256 mod p` 1, one multiplication 1, one addition 1, entry 2, the two addresses 4. At most `1 + Z = 65` draws (`130` words) per run. With `2^512 = Q p + r`, each residue has `Q` or `Q + 1` preimages, so one draw is within statistical distance `r (p - r) / (p 2^512) <= p / 2^512 = 2^-258.0` of uniform on `F_p`; the 65 draws are independent, so the joint distribution of all the coins of a run is within `eps_coin = 65 p / 2^512 <= 1.404e-76` of the distribution with every draw exactly uniform (total variation is subadditive over independent components).

4.1.2 Stage E: isolating a root of `G`. With `1 <= deg G <= DMAX = 16`, a Cantor-Zassenhaus split with random shifts isolates one linear factor in at most `Z = 64` rounds at degree `<= 16` (the register-resident procedure and charge of Appendix S); `eps_iso <= 2.371e-15` bounds the probability that 64 rounds fail to isolate a root when `deg G >= 1` (section 9.4).

4.1.3 Stage F: the root of `g_c` above `y`. By 4.3G, `y = S^(2^27)` for a usable root `S` of `g_c`, and the solutions of `S'^(2^27) = y` are `u^2 mu^(2j)`, `j < 2^27`, where `u^(2^28) = y` and `mu` is a fixed primitive `2^28`-th root of unity (`2^28 | p - 1`; a constant of the offline derivation, 6.2). `u` comes from 28 successive Tonelli-Shanks square roots: `y` is a `2^28`-th power, and if `x` is a `2^k`-th power with `1 <= k <= 28`, both square roots of `x` are `2^(k-1)`-th powers (`-1` is a `2^(k-1)`-th power, `2^k | p - 1`). The scan takes `s = u mu^j` for `j = 0, 1, ..., 2^27 - 1` and stops at the first `j` with `F(c + s) = F(c - s)` (two line evaluations of section 3). For `S' = s^2` a root of `g_c` this holds, because `F(c + s) - F(c - s) = 2 s g_c(s^2)`, so the scan stops at the latest at the `j` of `S`; any stop has `s != 0` (`y != 0`) and `F(c + s) = F(c - s)`, a collision by 2.4. Charge per candidate: `s <- s mu` 1, `c' + s` and `c' - s` 2, two executions of `L` (Appendix L; `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`, `OUTSCALE != 0`) `2 * 219`, their calls 4, the comparison and branch 2, the loop control 3: `450`; at most `2^27` candidates, `60,397,977,600`, and the loop exit 2. The 28 square roots are charged `47,012` each (the whole row F of the algorithm without the prefix, a square root and the back-map), `1,316,336`, `W1 = c + s`, `W2 = c - s` at the stop 2, and the back-map `47,012`: row F = `60,399,340,952`.

### 4.2 Machine model and charging rules (summary; `C(7) = 363`)

Every field operation, load, store, control operation and random word is one primitive operation; `C(r) = 216 + 21 r = 363` primitive operations is one target-compression unit. The register file is the machine restriction of claim.json: one file of 392 words, 256 field registers of 256 bits plus 136 integer address registers, counted in the memory (7). The 136 integer registers bound every kernel: a block of a 7-layer product pass holds its 128 row bases and at most 7 more, the most of any kernel; a call of a middle pass of 4.3T holds at most its 64 row bases, the group index, the two indices and the two bases of the two-level root table, the position offset, the loop bound and the stack pointer. The field registers (they hold the 16 values and 15 twiddles of a radix-16 block or group, the 32 values and 31 twiddles of a radix-32 block, the 64 values and 63 twiddles of a radix-64 block or of a bottom-pass block, the 64-point blocks of `E` and `O` of a fused Graeffe bottom block with their 63 twiddles, or the `2^k <= 128` values and `2^k - 1` twiddles of a block-form product block of `k <= 7` layers; every other value is charged as a load or store; a load or store of a data word of a block of a transform pass of 4.3T is one operation, its address the base plus index of the load or store itself: one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`) and the 136 integer registers are the only register assumption; the algorithm runs on one thread, no dispatch. The block loops of the transform passes of rows C and D are unrolled by four: a block is charged 3 control in place of 5 (the loop counter, test and branch, 3 operations per four blocks, charged 1 per block, and the 2 address updates; a block that advances more array pointers is charged 1 more per pointer: the bottom block of a squaring step on `O2` 2 more (data, `A2`, `g`, output; 3 on a 1-bit, the point), the fused Graeffe bottom block 1 more (`E`, `O`, output); a block loop of one or two blocks is straight code). This applies to the radix-16, radix-32 and radix-64 middle blocks (4.3T: 131, 307 and 707), the 64-point blocks of the bottom passes of 4.3T, the fused bottom block of a Graeffe step (4.3G), and the blocks of the block-form product passes of stages C and D (below); the fused pointwise passes, the top passes and the point loop and normalisation of row B keep their charges (the truncated inverse of row B, yukonautominer entry, Appendix B, runs passes of 4.3T and is charged at their charges, Appendix E.1). The three further copies of each unrolled block body (the radix-16, radix-32 and radix-64 middle blocks, the five 64-point bottom-pass blocks (the inverse-only bottom block of stage B, yukonautominer entry, is counted in the section 7 term for `L`, the tables and stage E), the fused Graeffe bottom block, and the forward and inverse block-form product-pass blocks of 1 to 7 layers with their twiddle-one variants, each at its full charge), and one copy of each body that is new against the 64-register program text (the radix-64 middle block, the five 64-point bottom-pass blocks and the 64-point fused Graeffe bottom block, the product blocks of 5 to 7 layers and the twiddle-one variants), hold `86,988` primitive operations, one 4-byte instruction each (the instruction width of the machine declared by cryptogakusei `1533f8f0`, its H2): `347,952` bytes of code, added to the footprint (section 7). The two straight-line row bodies of the node (4.4: the fold row of `8 * 22 + 3 = 179` and the two-output row of `8 * 20 + 3 = 163` operations, eight positions each) are `342` instructions, `1,368` bytes, added to the footprint (section 7). Allocation: one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes. A block of more than `2^19` bytes is served by the two-ended pool (one region, two ends, first-fit in address order, the statements marked `# pool:H` using the high end and, with the depth-parity placement of section 7, the end `(j + bit8) mod 2` of a half-gcd node at depth `j`); every smaller block by its slab class (the least `j >= 7` with `2^j >= need`, a slot of `2^j` bytes). The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows (a pool request `97` operations besides the walk and `13` per block examined, a slab request at most `126`, a free `81` for a slab block and at most `105` for a pool block). The memory of both allocators is the arena of section 7. Twiddle tables: none is built in init; stage B builds the two-level root table of the bottom pass of its truncated inverse (`16,384` words, as stage C; yukonautominer entry, Appendix B; `4c283864` built the table of its transform, `2^(a-1)` entries for `3*2^a` points) and frees it, charged in row B; the passes of 4.3T use two-level root tables of `4 x 4,096` words (stage C). Every other product pass (the Newton and quotient products of stage C, 4.3T; the node products and the applies of stage D, 4.4) forms its twiddles as running factors, in the block form of our r = 8 entry `27fbfbe7` (the block products of 4.4 keep their short per-call tables of outer twiddles, charged as before): per pass and layer the step and chain constants (`150` operations: at most 64 squarings, the loop, 4 loads and stores); per position `j` (`2^(a-l0-k)` of them) the running root advanced by one multiplication, `k - 1` squarings and `2^k - 1 - k` multiplications by register constants give its `2^k - 1` twiddles, kept in registers, plus 5 control (`2^k + 4`); the `2^l0` blocks that share them each load `2^k` values and store `2^k` values at one operation each (base plus index), make `k 2^(k-1)` butterflies at 3, plus 3 control (the block loop unrolled by four) (`2 * 2^k + 3 k 2^(k-1) + 3`). Stages C and D build no twiddle table. The layers of a row of a product transform are split top-down into passes of at most 7 layers by the cheapest sequence under these charges (a block of `2^k <= 128` values and its `2^k - 1` twiddles in registers), the last pass of a product with a fused pointwise pass at most 4 layers; the rows of the node products and the applies of stage D, which have no fused pass, take up to 7 in their last pass as well. At position `j = 0` of a pass the running root is 1: each of its `2^l0` blocks runs a straight-line variant in which the `2^k - 1` butterflies with twiddle 1 are an addition and a subtraction, 2 operations in place of 3, with 3 control more per pass for the selection (as in our entry `c7ef0551`).

### 4.3G The Graeffe prefix

Definition. For `h` monic of even degree `m` write `h(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `h~(Y) = E(Y)^2 - Y O(Y)^2`, so `h~(X^2) = h(X) h(-X)` and `h~` is monic of degree `m` with roots the squares of the roots of `h` (with multiplicity). Stage C first replaces `g = g_c` by `g^(27)`, 27 Graeffe steps, then computes `R = S^e mod g^(27)`, `e = (p-1)/2^28` (2-adicity 32), and stage D takes `G = gcd(g^(27), R - 1)`.

Lemma. `G` is the product of `(Y - y)` over the distinct values `y = S^(2^27)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`, section 3). Proof: `g^(27)(Y) = prod_i (Y - S_i^(2^27))` over the roots `S_i` of `g_c` in an algebraic closure; `Y^e - 1` is squarefree and its roots are the `2^28`-th powers of `F_p^*`. If `S_i^(2^27) = u^(2^28)` with `u` in `F_p^*`, then `S_i = u^2 zeta` with `zeta^(2^27) = 1`, so `zeta` is in `F_p` and `zeta = xi^2` with `xi^(2^28) = 1` (`2^28 | p - 1`), and `S_i = (u xi)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^27) = v^(2^28)`. So `deg G` is the number of distinct `2^27`-th powers of the usable roots: `1 <= deg G <= k(c)` when `k(c) >= 1`, and `deg G = 0` when `k(c) = 0`; the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Execution (on the point set `O1` of 4.3T). One step: `E` (`m/2 + 1` coefficients) and `O` (`m/2`) are read from `g` at stride 2 by the top passes of two truncated forwards, which load only the input blocks below the length (3 or 2 of the 8 per offset, two offset ranges per batch; butterflies only on nonzero inputs; no zero-fill); the fused bottom pass (the 64-point blocks of `E` and `O` and their 63 twiddles held in registers together, 4.2) forms `G = (E^2 - y O^2)/N` at each point `y` of `O1` between the forward and the inverse bottom layers (`y` is the last-layer twiddle of its butterfly, in a register: two squarings, two multiplications, one subtraction, 5 per point); one truncated inverse stores the new coefficients into the array of `g` (those above `m` come out zero). `E` and `O` on `O1` use the arrays of `A` on `O2` and of `A` on `O1` before stage C fills them, with a batch buffer of `1,685,504` words of their own, used by one transform at a time and freed after the prefix; no array is added and the high-water mark of section 7 is unchanged. One step is `120,769,065,394` operations (Appendix E.1), 27 steps; stage C then runs 199 squaring steps in place of 226 (the exponent loses 27 low zero bits). A step saves one squaring step (`178,717,960,492`) for `120,769,065,394` and doubles the scan of 4.1.3 (`2^s * 450` with the program `L`); `s = 27` is kept: with the cheaper scan one more step may lower the total, but it changes the transformed pair of `H-NORMAL` and its organizer-run tests.

Every map is exact; no premise is added to the time or the memory. The zero test of `k1` (4.3T) now concerns `g^(27)`: `g^(27)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^27` values `x` with `x^(2^27) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g^(27) vanishes on O1) <= 2^27 n' (D - 1) / p = eps_g < 2^-167`.

### 4.3T Stage C in the value domain on truncated point sets (the method of bradcush `b30de9bf`/`a41aecdd`, 1165 of 2048 nodes)

Point sets. `N = 2^30` divides `p - 1` (2-adicity 32). Let `psi` have order `2^31`, `H_N = <psi^2>` and `Y = X^(2^19)`. `H_N` is the union of the 2048 depth-11 nodes `{x : x^(2^19) = r_j}`, `r_j` the 2048-th roots of unity in transform (bit-reversed) order; `O1` is the union of the first 1165 nodes, `n' = 1165 * 2^19 = 610,795,520 >= m + 1 = 610,351,563` points, and `O2` the same 1165 nodes of the coset `psi H_N` (`x^(2^19) = r'_j`, `r'_j^2048 = -1`), disjoint from `O1`. `P1 = prod_{j<1165} (Y - r_j)` has degree `n'`, vanishes on `O1` and is the nonzero constant `P1(r'_j)` on node `j` of `O2`; `delta_j = 1/P1(r'_j)` (1165 table constants).

Truncated transforms (bradcush `b30de9bf` 4.3, generalized as the truncated Fourier transform of van der Hoeven, ISSAC 2004). A polynomial of degree `< n'` is `sum_{k<2048} P_k Y^k` with `deg P_k < 2^19` and `P_k = 0` for `k >= 1165`; its values on the 1165 nodes determine it and are determined by it (the CRT for the 1165 coprime moduli `Y - r_j`, whose product `P1` has degree `n'`). The forward transform runs the top 3 layers on all `N/8` offsets (no truncation saving is charged), the middle layers only on the blocks above present nodes, and the bottom 6 layers on the `n'` points. The inverse runs the same layers in reverse, scales each 64-point block of its bottom pass by `diag(1, c^-1 J)` (`c = y^64` of the block, `V^T V = 64 diag(1, cJ)`; 63 multiplications and the load of `c^-1`, 65 operations per block), and recovers the residues of the dropped part `[1165, 2048)`, the maximal subtrees `{1165}`, `{1166..1167}`, `{1168..1183}`, `{1184..1215}`, `{1216..1279}`, `{1280..1535}`, `{1536..2047}` (depths 11, 10, 7, 6, 5, 3, 2), from the known zero chunks `P_k = 0` along their paths to the root, as bradcush recovers the one dropped leaf; with the value of the path held in a register this is charged 8 operations (3 multiplications, 3 additions, the load of the known value) per point of a dropped subtree per layer of its path and one store (2) per point. The positions above `n'` that a transform touches are held in two buffers (one transform runs at a time). Layers 1-7 (the top pass, the first middle pass and the recoveries of the dropped subtrees of depths 7, 6, 5, 3, 2) act on each class of the `128` positions with equal low 23 bits separately (`73` below `73 * 2^23`, `55` above: the depth-7 nodes 73-127), so they run class-batch by class-batch, `4,096` batches of `2,048` classes, the `55` positions above of each class of the batch held in a batch buffer of `112,640` words and discarded after the batch; the `3 * 2^19 = 1,572,864` positions in `[n', 73 * 2^23)` that the passes below layer 7 touch (the dropped depth-11 nodes 1165-1167, the subtrees of depths 11 and 10) are a tail buffer held whole. Charged once per batch: the 8 groups, the pass overhead and the batch loop of the first middle pass (`8 * 20 + 20 + 3`), the top-pass overhead with its 16 inner loops, one per range of `2,048` consecutive offsets (`60 + 20 + 16 * 5`), and the path constants of the five in-batch recoveries reloaded (`163`: 23 levels, 3 constants each loaded at 2, and 5 loops at 5); before the top of each truncated forward the zero-fill of lane 4 above `n'` (the `7` positions of each class of the batch, per batch, and the tail once; a store, 2, each and the loop). The passes are fused as in `b30de9bf` 4.5 under the 256 field registers of the declared register file (4.2), the 30 layers split 3 | 4, 5, 6, 6 | 6: a bottom pass (64-point blocks: forward layers, the pointwise map, inverse layers; one set of 63 twiddles for both directions, held in registers with the 64 values, 67 operations per block: two loads from the two-level table, one multiplication, five squarings, 57 multiplications by register constants; `V^T V = 64 diag(1, cJ)` with `c = y^64` of the block, so every inverse bottom pass scales each block by `diag(1, c^-1 J)`: 63 multiplications and the load of `c^-1`, 65 operations per block), a middle pass of radix 16 (per block 16 loads and 16 stores at one operation each, 32 butterflies and 3 control (the block loop unrolled by four, 4.2), 131; the 15 twiddles of a group in registers, formed from the running group root by one multiplication, 3 squarings and 11 multiplications by register constants, 20 per group with its control), a middle pass of radix 32 (per block 32 loads and 32 stores at one operation each, 80 butterflies at 3 and 3 control, 307; per group its 31 twiddles from the running group root by 1 multiplication, 4 squarings and 26 multiplications, held in registers with the 32 values, nothing spilled, 36 with its control), and two middle passes of radix 64 (per block 64 loads and 64 stores at one operation each, 192 butterflies at 3 and 3 control, 707; per group its 63 twiddles from the running group root by 1 multiplication, 5 squarings and 57 multiplications, held in registers with the 64 values, 68 with its control), and a pruned top pass that fuses the inverse top of one set with the forward top of the other: only the `b = 5` depth-3 subtrees that hold points of the 1165 nodes are formed or read (the butterflies of the 8-point top block counted on the needed and nonzero lanes, `_top_counts`), and the coset twiddle is applied on those `b` blocks.

Montgomery powering (`b30de9bf` 4.5). For residues of degree `< n'`, `Mont(A, B) = (A B + u g)/P1` with `u = -A B / g mod P1` (`deg u < n'`); the division by `P1` is exact, `Mont(A, B) = A B / P1 mod g`, and `deg Mont(A, A) <= n' - 2`, so `X Mont(A, A)` has degree `< n'`. A residue `A` (representing `S^e P1`) is held by its values on `O1` and on `O2`, each up to a tracked scalar. One step: `U = A^2 k1` on `O1` (`k1 = -1/(N^3 g)` there; `u` is determined by its values on `O1`); `U` to `O2` (truncated inverse on `O1`, truncated forward on `O2`); `B2 = (A2^2 + U g) delta_j` on node `j` of `O2`, which is `Mont(A, A)` up to the tracked scalar because `P1 = 1/delta_j` there, times the point `x` when the exponent bit is 1; `B2` to `O1` (truncated inverse on `O2`, truncated forward on `O1`). No `1/N` is executed inside the steps (the scalars are tracked, 2 operations per step). Per point and step: on `O1` `sqr, LD k1, mul` (4); on `O2` `LD A2, sqr, LD g, mul, add`, the multiplication by `delta_j`, `ST` (10) and per block the load of `delta_j` (2) and 2 address updates beyond the block control (4.2); 3 more per point for a 1-bit (the load of the point and a multiplication) and 1 more address update per block.

Entry and exit. `g` (coefficients after the Graeffe prefix of 4.3G, its slots above `m` zero) goes to `O1` and `O2` (a truncated forward each; every scaling of this section, `1/N` and the coset twist, is a running product fused into the adjacent pass, 2 operations per point). The start residue is `A0 = X^v P1 mod g`, `v = 2^27 = 134,217,728` (VSHIFT = 2): `q = floor(X^v P1 / g)` has `ell = v + n' - m + 1 = 134,661,687` coefficients and is formed from the Newton reciprocal of the reversed `g` and one product (transforms of up to `3*2^27` points with running twiddle factors in the block form of 4.2). A Newton doubling `l -> l2 = min(2 l, ell)` forms `g f_l = 1 + x^l w` modulo `x^l2` (`g` the reversed modulus to `l2` coefficients, `f_l` the reciprocal to `l` coefficients), and the new coefficients of the reciprocal are the `l2 - l` low coefficients of `-f_l w`; only the coefficients `l, ..., l2 - 1` of `g f_l` are read. The product `g f_l` has degree at most `l2 + l - 2`, so it is formed cyclically on the least `N = 3 * 2^a >= l2` points: a term of degree `d >= N` is added at `d - N <= l - 2`, below the coefficients that are read, which are therefore exact; the product `w f_l` (degree at most `l2 - 2`) runs on `N >= l2 - 1` points and is exact. The transform array of these products is `3 * 2^26` words (`ell = 134,661,687 <= 3 * 2^26`); the product of the quotient (`2 ell - 1` coefficients) runs on `3 * 2^27` points. On node `j` of `O2`, `x^v P1(x) = r'_j^256 P1(r'_j)` is a constant, so `A0 = x^v P1 - q g` there is one truncated forward of `q` and one pointwise pass (8 per point); then `A0` goes to `O1`. `k1` is formed by chunked batch inversion on `O1` (chunks of `2^16` points: prefix products, one inversion, two multiplications per point; the `2^16` prefixes are kept in the tail and batch buffer, which no transform uses at that time); each chunk product is tested for zero before its inversion (2 per chunk), and a zero ends the trial: for fixed `x != 0`, `g_c(x)` is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so over the centre `P(g vanishes on O1) <= eps_g < 2^-167` for the transformed `g` (4.3G, 9.2). The exit is one step with multiplier 1 (`Mont(A, 1)`) and two truncated inverses with their scaling, which return `kappa R` (`kappa` the tracked scalar) and `g` in coefficient form; the gcd is scale-invariant, so stage D receives `kappa R - kappa`. There are `199` squaring steps (the exponent `(p-1)/2^28`, 4.3G), `45` of them also multiplying by `S`.

Exactness and memory. Every map above is exact (Montgomery products of polynomials of degree `< n'`, held bijectively by their values on 1165 nodes); no premise is added to stage C. The live set of the stage is four arrays of `n'` words (`g` on `O2`, `A` on `O2`, `A` on `O1`, `k1` on `O1`), the tail and batch buffer of `1,685,504` words, the tables (`1,195 + 16,384` words: 30 constants, the 1165 `delta_j`, the two-level root tables) and, while `q` is formed, the Newton arrays: the reciprocal and the reversed `g` of `ell` words each and the transform array of `3 * 2^26` words, the reciprocal allocated first at the high end of the pool so that the frees of the other two lower the high end before the array of the quotient product (`3 * 2^27` words) is allocated. The live set in this phase is the three arrays of `n'` words and the tables, `58,636,932,736` bytes, with the reciprocal (`4,309,174,080` bytes) and the two others `73,697,731,904` bytes at the doubling steps and `75,831,008,768` bytes at the quotient product; the high-water mark of section 7 is reached after the Newton arrays are freed (Appendix E.3.1). The step-by-step count is expanded in Appendix E.1 and totals **row C = 39,613,855,587,716** (section 6).

### 4.4 Stage D: the inversion-free half-gcd on three rows (bradcush `4bcabff8`), with the in-place applies of the memory cap

`G = gcd(g, R - 1)` is computed by bradcush's inversion-free half-gcd (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`). Matrices and remainders are kept up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside the recursion; the gcd is the same up to a scalar and is made monic at the end. A node of budget `k = 2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and `b^2` is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 27`) are a table of 27 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 26 multiplications). Two loops of the node are single passes. Fold: the window `a` of `4n` coefficients (`b` has `4n - 1`) is reduced modulo `X^n - 1`, `X^n + 1` and `X^n - i` in one loop over the positions `t < n`: it loads `a_0 = a[t]`, `a_1 = a[t + n]`, `a_2 = a[t + 2n]`, `a_3 = a[t + 3n]`, forms `s = a_0 + a_2`, `s' = a_1 + a_3`, `u = a_0 - a_2`, `u' = a_1 - a_3` and stores `s + s'` (row `Y - 1`), `s - s'` (row `Y + 1`) and `u + i u'` (row `Y - i`, `i^2 = -1`, one multiplication), which are `a mod (X^n - c)` for `c = 1, -1, i` because `X^(jn) = c^j` there. It is charged 22 per position (four loads and three stores, each with its address update, 2 operations, and eight field operations) and `2 + for8(n)` for the eight-element loop; the twist of the rows `Y + 1` and `Y - i` by their running factors is charged as before, 2 per point and row. Pointwise maps: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of (i) below (six loads with their address operations, four multiplications, two additions or subtractions, two stores over the operands: 20 per point, and `2 + for8(n)` for the loop). The bodies of the two loops (eight positions each) are code (4.2). The base case (budget 63) runs two remainder steps per pass over its window. Driver: while `(n - 1)/2 >= 127`, one outer step calls the node on the top window of the pair with `k = 2^j - 1` the largest with `k <= min(2^26 - 1, (n - 1)/2)`, applies `adj(M)` to the whole pair in place, and makes one division with the quotient test; the apply is that of the memory cap (the method of weijiekoh `a78f526e`, its `mat_apply` LMAX, as in `2bacc5bb`): an apply to a pair longer than `LMAX = 3 * 2^26` coefficients is done by the block products of scheme (a) at the block length `3 * 2^23` (transforms of `3 * 2^24` points: the radix-3 layer and three rows of `2^24` points, charged as every `3*2^a`-point transform of this model), each block of the operands transformed once, the transforms of a slot multiplied pointwise and summed, and each output slot inverse transformed and overlap-added in place into the output array. The last outer step (degree below `255`) is the lean cofactor-free half-gcd of bradcush `e6dcb600`/`1aa56884` as in `2bacc5bb`, and below degree `192` classical division steps finish. The working arrays of a node live in one bump arena (an allocation or release is 10 operations) of `1,073,741,568` words at `j = 26`, the peak of its recursion; the node returns its matrix inside the arena, and the outer step hands it off (the coefficient-matrix handoff of 0xplemonade's r = 10 entry `44b38621`, read as text): the four entries of `2^j + 1` words are moved to the base of the arena (a move toward lower addresses, a load and a store and the loop per word, `4 (7 (2^j + 1) + 2)`, and 2 arena operations of 10), the arena is released and the four matrix blocks are allocated over its base (first fit in address order, 4.2; the arena and the matrix blocks at the high end of the pool beside `R`, the spectra of the apply at the low end beside `g`), so the matrix and the arena never coexist as separate blocks; the cap `j <= 26` bounds the arena, which with the pair stays below the stage-C peak (section 7). On the normal sequence every length, budget and allocation is a function of `m` alone. The row is charged for the normal remainder sequence (every quotient of degree 1), the case of the premise `H-NORMAL` (9.5): every division and pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), and a zero remainder also ends the trial; on any other case the trial ABORTs (the allocator is reset and the run ends without output, section 6.3). By the prefix lemma of 6.3 every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, so the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The apply of an outer step on the inversion-free node (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model) is the cheaper by charge of the in-place apply above and three plans (the two of `ff21bd28` and the in-place direct apply of 0xplemonade's r = 7 entry `390451a3`, read as text), here a plan at all 35 such steps (6 fixed-slot, 20 direct in place, 9 direct). With `h = 2^j - 1`, `(c, d) = adj(M)(a, b)` has `lc = la - h` and `lc - 1` coefficients (the high coefficients cancel). A plan uses one transform size `N = 3 * 2^e <= 3 * 2^26` and one of three forms, all priced at every `e = 2, 3, ...` up to the first with `N >= lc` (8 control operations and the plan set-up per size); 80 operations of entry, 448 for the plan scale and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2; the layers of a row split by the cheapest sequence of passes of at most 7 layers, the last pass included, since an apply has no fused pass); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling of `t` outputs into their array is `8t + 5`. All forms first transform the four entries (`h + 1`, `h`, `h`, `h - 1` coefficients) into four spectra of `N` points and free the coefficient matrix. (i) Direct whole-pair (`N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (six loads with their address operations, four multiplications, a subtraction, an addition and two stores: 20 per point, and the eight-element loop `2 + for8(N)`); the two inverses form the first `lc` and `lc - 1` coefficients, written scaled over `a` and `b`; since `deg c, deg d < lc <= N` the cyclic results are exact. (ii) Fixed-slot (`B = N - h > 0`): the outputs are cut into `nb = ceil(lc / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control); block `i` transforms the windows `[max(0, iB - h), min((i + 1) B, lc))` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass (24 per point and `2 + for8(N)`), inverse transforms both and writes the scaled outputs of the block over the same positions of `a` and `b`; 20 of control per block. A window of `w <= N` coefficients times an entry of at most `h + 1` gives at most `w + h` coefficients, so the cyclic wrap reaches only positions below `h`, which are not outputs of a block `i > 0`, and block 0 has no wrap; block `i` writes positions `[iB, (i + 1) B)` and the blocks after it read only positions below `iB`. (iii) Direct in place (`lc <= N <= lb`, so both arrays hold at least `N` words): as (i), but `a` and `b` are folded and transformed in their own arrays, `C` and `D` are formed over those spectra and the two inverses leave `c` over `a` and `d` over `b`; charged exactly as (i); only the four matrix spectra are allocated. Memory of such an apply: the four matrix spectra and, in (i) and (ii), the two operand/output spectra, at most six arrays of `N` words, besides the pair; at most `77,745,619,456` bytes with the pair in the pool (the fixed-slot apply of the first outer step), below the stage-C peak (7). The total is **row D = 11,627,462,697,177** (section 6.3, 6; Appendix E.2).

## 5. Why the output is a collision

By 2.4 any `W1 != W2` with `F(W1) = F(W2)` maps back to two distinct canonical pairs with equal digests. Stage D returns `G = gcd(g, R - 1)`, whose roots are the values `y = S^(2^27)` of the usable roots `S` of `g_c` (4.3G); stage F stops only at an `s != 0` with `F(c + s) = F(c - s)` (4.1.3), so `W1 = c + s != c - s = W2`. Stage G verifies both inputs with the reference hash before the algorithm outputs, so a returned pair is a verified collision.

## 6. Ledger: operation count (primitive operations; `C(7) = 363`)

| row | what is charged | operations |
| --- | --- | --- |
| init | constants and bookkeeping (once; no twiddle table, 4.2) | 17,978 |
| setup | the line (`line_setup`, once) | 4,910 |
| A (per trial) | stage bookkeeping, loop test and update, the coin draw (63, two words), one allocation | 1,228 |
| B (per trial) | `1,221,591,040` executions of `L` at `219` operations each at the points of `O1` (section 3, Appendix L), the point loop on root tables `11,100,953,486` (Appendix B), the truncated inverse of 4.3T `50,523,345,488`, the normalisation `4,882,813,854`, the root table, pool requests, plan and bookkeeping `136,000` (yukonautominer entry, Appendix B) | 334,035,686,588 |
| C (per trial) | the Graeffe prefix, 27 steps (section 4.3G), then `S^((p-1)/2^28) mod g` in the value domain on the truncated point sets `O1`, `O2` (1165 of 2048 nodes, `n' = 610,795,520`), VSHIFT = 2, 199 squaring steps, radix-16/32/64 passes (section 4.3T); expanded in Appendix E | 39,613,855,587,716 |
| D (per trial) | inversion-free half-gcd of `(g, R - 1)` (node products on two rows, 4.4) on three rows with the in-place applies of the memory cap, charged for the normal remainder sequence with the quotient and return tests (sections 4.4, 6.3), product passes in block form (4.2); expanded in Appendix E | 11,627,462,697,177 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16`, register-resident, each at most `R(16) = 196,915` with its draw (Appendix S), the stage bookkeeping 1,000 and the load of `G` into registers 200 | 12,603,760 |
| F (per trial) | the `2^28`-th root of `y` (28 square roots at 47,012), the scan of at most `2^27` candidates at 450 and its exit, `W1`, `W2` 2, the back-map 47,012 (4.1.3) | 60,399,340,952 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 363 + 32` | 8,292 |
| trial-loop (per trial) | trial-loop bookkeeping (12) and the allocator reset after an ABORT (1,000), charged in every trial | 1,012 |
| plan_invN misses | one per distinct plan size (and the block size `3 * 2^24` of 4.4) | 135,916 |
| output rows | the fixed output rows (stages H and I) | 3,390,080 |
| offline | section 6.2 | 1,000,000 |
| **N_max** | `T_fixed + 1 * T_trial + T_off` | **51,635,770,475,609** |

`T_off = 1,000,000` (the declared cap; the count is at most `605,729`, 6.2); `T_trial = A + B + C + D + E + F + G + trial-loop = 51,635,765,926,725`; `T_fixed = init + setup + plan_invN misses + output rows = 3,548,884`; `K = 1`, so `N_max = 3,548,884 + 51,635,765,926,725 + 1,000,000 = 51,635,770,475,609`. `log2(N_max / 363) = 37.04961...`, rounded up at five decimals to `37.04962` (yukonautominer entry, stage B on `O1`; `4c283864`: `T_trial = 51,757,548,971,602`, `N_max = 51,757,553,520,486`, `37.05301`). Rows C and D are expanded part by part in Appendix E (E.1, E.2) from the dimensions of 4.3T and the half-gcd levels with the kernel charges of 4.2; the parts add up exactly to `39,613,855,587,716` and `11,627,462,697,177`.

### 6.1 Validation
The kernel charges and the allocator rules are those compared with the instrumented totals of our executed runs at `r = 3, 4, 5` (the arena rule within 64 bytes of the measured heap peaks there); the truncated-set stage C (4.3T) has no executed counterpart, and its count is the formula of Appendix E. Rows C and D are the finite recurrences of Appendix E (E.1, E.2), summed term by term; no coefficient is fitted or extrapolated.

### 6.2 Offline derivation
The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer; the literals of Appendix L use at most 64 further words, and the inversion of the root tables of Appendix B at most 256 words, section 7); each is the value of one closed formula, with no search and no choice. The 85 literals of Appendix L (its 84 constants and `E0_0`) take at most two inversions (330 field operations each) and 40 products each, `85 * 700` field operations at 4: at most `238,000`; the 650 words of the root tables of Appendix B (yukonautominer entry: `psi`, the bases of the five digits by squarings, the 325 table entries by successive products, the 37 entries of the top digit doubled, one batch inversion per table, five inversions in all, for the inverse tables) at most `5,000` field operations at 4: `20,000`, and their output, `650 * 324 = 210,600`; with the `137,129` counted below the offline work is at most `238,000 + 20,000 + 210,600 + 137,129 = 605,729`, inside the declared cap (`4c283864`: 550 table words, at most `395,129` without their output). Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 494 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); `mu R mod p`, `mu = (5^t)^(2^4)` of order `2^28` (4 squarings, times `R`: 5); charged `4 * 494 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,642`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 212 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `mu R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,769`. `T_off = 65,448 + 2,642 + 270 + 68,769 = 137,129` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry `e6dcb600`)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g, R - 1)`, `g = g_c^(27)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centring division of a node, the division of each repetition of the outer loop, each step of the base case) tests, before it does any work beyond reading the two leading coefficients, that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); a zero remainder inside `hgcd` or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state at the start of the trial (`1,000` operations, charged in every trial). Lemma (prefix; `e6dcb600`, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each node of budget `2^j - 1` splits into two calls of budget `2^(j-1) - 1` (each lean call at `k1 = ceil(k/2)`) and, with every quotient of degree 1, every degree in the tree is fixed by `m` and the number of quotients so far, and the budgets of the outer loop (`k = 2^j - 1 <= min(2^26 - 1, (n - 1)/2)`, then `ceil((n+1)/2)`, section 4.4) are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's `hgcd` calls and divisions produce has degree at least the base-case bound, so every gcd of degree at most `DMAX = 16` first appears in the classical Euclid below the base-case degree, after a prefix of the degree-0 work; a zero remainder earlier ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2). The node follows `4bcabff8`, the lean call `1aa56884` proof 4.4 and the in-place applies `a78f526e` proof 4.4, all read as text only (no entry script was run, compiled or imported). Appendix E.2 expands, for `r = 7`, the charge of stage D for the normal sequence with the tests, `11,627,462,697,177`, repetition by repetition.

The `r = 7` trial (`~78.2 GB`, `~5.2e13` operations) exceeds the organizer sandbox (128 MiB, 20 s), so the costs are the exact formula counts of sections 6 and 7; zero-fill clearing is charged (ruling `3476cad8`) and the register file of 392 words (256 field, 136 integer address registers) is the machine restriction of claim.json.

## 7. Memory: the arena of one trial

The arena is the capacity of the allocator of 4.2 on the allocation/free sequence of the trial. Appendix E.3 runs the allocator on every allocation and free of the trial in the order of the program and reports the two-ended-pool high-water mark (the largest sum of the extents of the two ends over the trial), the slab area and the peaks of the live set per stage. The two-ended pool takes the blocks of more than `2^19` bytes and is placed with depth-parity ends and in-place `R*Q` with two spare slots charged (the `POOL_PLACE = 20` discipline). Under the H-NORMAL ABORT stage D the stage-D live set holds the **normal-case division arrays**: on the normal sequence every quotient has degree 1, so each division forms only the quotient of two coefficients and the remainder, and a trial with any other sequence ends (ABORT) after a prefix of these allocations (6.3), so the normal-case walk bounds every trial. With the node arena of 4.4 (`j <= 26`, its matrix handed off before the apply) and the applies of 4.4 the stage-D live peak is `77,745,620,416` bytes, at the fixed-slot apply of the first outer step (in the two-ended pool `77,745,619,456` bytes: the pair `g`, `R` carried in at the two ends, `39,090,913,408`; the four matrix spectra and the two operand/output spectra of `3 * 2^26` words, `38,654,706,048`; in the slab classes `960` bytes of small blocks); the node arena of an outer step lies beside the pair alone (`73,450,643,648` bytes at `j = 26`, the matrix inside it); the largest sum of the two ends over the stage-D events is `77,745,619,456` bytes (event 16 of Appendix E.3, the same apply: the arena and the matrix blocks lie at the high end beside `R` and the spectra at the low end, so no gap lies under the spectra), below the stage-C peak `78,236,325,632` (4.3T: the tail and batch buffer in place of a scratch of `N - n'` words); no stage-D event raises the pool's high-water mark. The Newton phase of stage C peaks at `75,831,008,768` bytes (the quotient product, 4.3T). The high-water mark is `78,236,325,632` bytes, reached in stage C when the fourth array of `n'` words and the tail and batch buffer are allocated after the Newton arrays are freed (four arrays `78,181,826,816`, tables `562,624`, buffer `53,936,192`; Appendix E.3.1), plus 128 bytes so the unused middle is always at least 128 bytes. The Graeffe prefix (4.3G) holds `E` and `O` on `O1` in the arrays of `A` on `O2` and on `O1` before stage C fills them, with a batch buffer of `1,685,504` words that it frees: it adds no array and leaves the high-water mark unchanged (Appendix E.3). The slab classes take the smaller blocks: `6,162,176` bytes. Stages E and later hold at most 16 small arrays and the free-list heads: `16,896` bytes. The arena is `78,242,504,832` bytes (two-ended pool `78,236,325,632 + 128`, slab `6,162,176`, stages E and later `16,896`). Peaks of the live set per stage (bytes): A `19,545,456,704`; B `39,145,373,952` (yukonautominer entry; `49,610,227,904` in `4c283864`); C `78,236,325,632`; D `77,745,620,416`. With `5,653,012` bytes of code and static data (`347,952` of them for the unrolled and straight-line block bodies and `1,368` for the two row bodies of 4.4, 4.2; `53,248` for the program `L` with its call sites and its 85 literals, the root tables of Appendix B with their nest, the stage-E routine of Appendix S, the 64 further words of the offline derivation and (yukonautominer entry, Appendix B) the inverse-only bottom block of stage B: the tables `650` words, `20,800` bytes, in place of `550`, the inversion of the tables at most `256` words, `8,192` bytes, in place of the 64 words, the block at most four unrolled copies of `839` instructions of 4 bytes, `13,424` bytes, so at most `28,004 - 17,600 - 2,048 + 20,800 + 8,192 + 13,424 = 50,772`, Appendices L, B, S; `4c283864`: `32,768`), the register file of the machine (392 words of 256 bits: 256 field and 136 integer address registers, 4.2; `12,544` bytes), the working set of the offline derivation (6.2: 16 words of 32 bytes and the 64-byte digit buffer, `576` bytes) and a `65,536`-byte stack, the footprint is `78,248,236,500` bytes (`4c283864`: `78,248,216,020`) `= 2^36.187339`, claimed as `memory_log2_bytes = 36.18734` (rounded up at five decimals); the allocator walk of Appendix E is unchanged from stage C on (its printed total is the footprint before the `53,248` bytes of Appendices L, B, S; `32,768` in `4c283864`). No stored advice; the two-level root tables of stages B and C are built at run time (the digit tables of Appendix B are static data, derived offline, 6.2) and charged in their rows, and the product passes of stages C and D form their twiddles as running factors (4.2).

## 8. Review points, answered by location

1. Row D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (6.3): by the prefix lemma every trial executes a prefix of the normal-case work, so the time and memory bounds hold for every sequence; `H-NORMAL` (9.5) enters only the success probability.
2. The node budget cap and the memory cap (4.4) are constants of the algorithm (`k = 2^j - 1 <= 2^26 - 1`, `LMAX = 3 * 2^26`, block length `3 * 2^23`, the apply plans of `ff21bd28` at `N <= 3 * 2^26`); their transform work is charged in row D, and its effect on the memory is read from the allocation walk of Appendix E (the high-water mark `78,236,325,632` is set in stage C; the stage-D live peak `77,745,620,416`, at the fixed-slot apply of the first outer step, is below it, the node arena handing off its matrix, 4.4). All 488 stage-D pool events of Appendix E.3 (the first 24 are listed) follow one rule: the allocator of 4.2 (first fit in address order) on the allocations and frees of the stage-D arrays of 4.4 in program order, their sizes fixed by `m` on the normal sequence; the largest sum of the two ends over all 488 events is `77,745,619,456` bytes (event 16), below the stage-C high-water mark.
3. Row B reproducible from sections 3 and 6 and Appendices L, B (yukonautominer entry: `2 n'` evaluations * 219, the operations of `L`, + the point loop `11,100,953,486` + the truncated inverse `50,523,345,488` (Appendix B, from the pass charges of Appendix E.1) + the normalisation `4,882,813,854` + `136,000`). The register file of 256 field and 136 integer address registers (the machine restriction of claim.json, 4.2, counted in the memory, 7) is the only register assumption; every value beyond it is charged as a load or store.
4. The offline derivation is counted literal class by literal class in 6.2 (`T_off = 137,129` operations for the literals of the base, at most `605,729` with those of Appendices L and B) and charged at the declared cap `1,000,000` (`preprocessing_log2 = 20`); the cap over the count moves `time_log2` by less than `10^-6`.
5. The mem penalty uses the rounded-up `mem_log2`, a self-penalizing over-charge.
6. `success = q - delta - eps_coin - eps_iso - eps_g >= 0.39` from the premises `H-ONE` and `H-NORMAL` (9.2, 9.5) with `K = 1`, `q = 0.3931`, `delta = 0.001`; the value is `0.392099999999997628`. The `H-ONE` allowance below the law value is stated exactly (`0.3934693 - 0.3931 = 0.0003693`; `q <= 151/384 = 0.3932292`, the four-moment Bonferroni bound, 9.1), and `delta = 0.001` is the declared premise; the 3,072 organizer-seeded sequences are reproducible observations consistent with it (10.5.1).
7. The organizer-checkable output is the returned witness-pair count, reported as an observation; the premises H-ONE and H-NORMAL are declared (4.3G, 9.5), not claimed as an organizer-verified proof.
8. The Graeffe prefix (4.3G) is exact and adds nothing to the premises of the time or the memory; the success bound uses `H-NORMAL` stated for the pair of the transformed polynomial (9.5), whose organizer-run tests compute that pair (10.5.1).

## 9. The premise and the success bound

### 9.1 H-ONE
The number of centres `c` with `1 <= k(c) <= 16` is at least `q p = 0.3931 p`, `k(c)` the number of nonzero squares `S` with `g_c(S) = 0` (stage D returns `G` with `1 <= deg G <= k(c)` when `k(c) >= 1`, 4.3G). The premise states `q = 0.3931`, the law value `1 - e^(-1/2) = 0.3934693` (9.3) less the extrapolation allowance stated exactly as `0.0003693`; it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. The split of the allowance between `H-ONE` and `H-NORMAL` follows cryptogakusei's entry `4888e783`: with `delta = 0.001` (9.5) and `P(E_c) >= 0.3931` the bound of 9.2 is `0.392099999999997628` at `K = 1`. The extrapolation, the monodromy theorem at N = 2, 3 and the toy-field and organizer-run evidence are in the claim.json heuristic `H-ONE` and sections 10.3, 10.5.1.

### 9.2 The success bound
The centre is a fresh draw. For a centre `c` let `E_c` be the event `1 <= k(c) <= DMAX` (H-ONE, `P(E_c) >= q = 0.3931`) and `N_c` the event that the remainder sequence of `(g, R_c - 1)` (`g = g_c^(27)`, 4.3G) is normal down to its gcd (H-NORMAL, 9.5, `P(not N_c) <= delta = 0.001`). The Graeffe prefix and the value-domain stage C reproduce `g^(27)` and `R = S^((p-1)/2^28) mod g^(27)` exactly (4.3G, 4.3T) and add no premise; stage C needs `g^(27)` nonzero on `O1`, which fails with probability at most `eps_g = 2^27 n' (D - 1) / p < 2^-167` over the centre (4.3G). If `E_c` and `N_c` hold and `g^(27)` has no zero on `O1`, stages C and D run to their end and return `G = gcd(g^(27), R_c - 1)` with `1 <= deg G <= DMAX` (4.3G); a successful isolation and the scan of 4.1.3 then end in a verified collision. For `c` uniform `P(E_c and N_c) >= q - delta`, so with one centre (the event `g^(27)` zero on `O1` subtracted as `eps_g`)

`success = 1 - (1 - q + delta)^K - K (eps_coin + eps_iso + eps_g) = q - delta - eps_coin - eps_iso - eps_g`, `K = 1`.

Transfer to the written sampler (F-EVAL-001): `q - delta - eps_iso - eps_g` bounds the success probability of the run whose draws are exactly uniform on `F_p` (the premises and the isolation lemma are stated for uniform draws). The success of a run is an event of the vector of its draws, and the actual draws of 4.1.1 are within total variation `eps_coin` of the uniform vector, so the actual success probability is at least the ideal one minus `eps_coin`.

With `q = 0.3931`, `delta = 0.001`, `eps_iso <= 2.371e-15`, `eps_coin <= 1.404e-76`, `eps_g < 2^-167`: `q - delta = 0.3921`, and the value is `0.392099999999997628 >= 0.39`. The bound stays at or above `0.39` for every `delta <= 0.0030999` at `q = 0.3931`. The probability is over the random words of 4.1.1 for the fixed target, not over targets and not a sampled frequency.

### 9.3 Monodromy (support for H-ONE)
The roots of `G(c,t) = g_c(t^2)` come in pairs `+-t_i`, so the monodromy lies in the hyperoctahedral group `B_m` and `k(c)` counts positive Frobenius fixed points; for `B_m` this is Poisson(1/2) in the limit, `P(k >= 1) = 1 - e^(-1/2) = 0.3934693`, and Bonferroni at order 4 gives `P >= 151/384 = 0.3932292`. A theorem at two and three layers (Aubry-Perret, monodromy `B_12`, `B_62`); false for permutation polynomials, for decomposable `F` with imprimitive monodromy, and at one layer.

### 9.4 Isolation lemma
With `1 <= deg G <= 16`, a random-shift split isolates a linear factor within `Z = 64` rounds except with probability `eps_iso <= 2.371e-15`. Finite derivation: `G` divides `Y^((p-1)/2^28) - 1` (4.3G), a divisor of `Y^(p-1) - 1`, so it is squarefree and splits into `d = deg G <= 16` distinct linear factors `X - t_i` over `F_p`. A round with shift `a` keeps `T = gcd(H, (X + a)^((p-1)/2) - 1)` when `1 <= deg T < deg H` and `H` otherwise (Appendix S), so two roots `t_i != t_j` stay together only if `chi(t_i + a) = chi(t_j + a)` or `a` is in `{-t_i, -t_j}`. Since `sum_a chi((a + t_i)(a + t_j)) = -1` for `t_i != t_j`, exactly `(p - 3)/2` shifts give equal nonzero characters, so for `a` uniform on `F_p` the pair stays together with probability at most `((p - 3)/2 + 2)/p = 1/2 + 1/(2p)`; each shift is a fresh random word reduced mod `p`, within statistical distance `2^-128` of uniform (4.1.1), so per round the bound is `1/2 + 2^-127`, independently across rounds. The parts are nested, so the factor kept after 64 rounds holds two roots only if one of the at most `C(16,2) = 120` pairs was never separated in 64 rounds. By the union bound `eps_iso <= 120 (1/2 + 2^-127)^64 < 6.6e-18 <= 2.371e-15`; the looser stated value `2.371e-15` is kept, so every other number is unchanged.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries `e6dcb600` and `1aa56884`; allowance split of cryptogakusei's `4888e783`; organizer-run tests in the form of gta6rp's `bef31fdd`)
**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(h_c, R_c - 1)`, where `h_c = g_c^(27)` is the 27-fold Graeffe transform (4.3G) of the monic odd part `g_c` of section 3 (monic, degree `m = 610,351,562`) and `R_c = S^((p-1)/2^28) mod h_c`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`). Stage D is charged for the normal sequence; every division tests its quotient degree and every call of the half-gcd its return, and on any other case the trial ends (ABORT, sections 4.4, 6.3). The premise enters only the success probability (9.2): the time and memory bounds hold for every remainder sequence, because an abnormal trial ends at its first failed test after executing a prefix of the charged work (6.3). For a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes, each a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-194`; the premise extrapolates a much weaker form of this random-pair behaviour (`delta = 0.001`) to the structured pair `(h_c, R_c - 1)`. Measured support is organizer-run (10.5.1): the six experiments `euclid-normal-n2-t256-l2-g27-a` to `-f` compute the complete Euclidean sequence of `(h_c, R_c - 1)` for this construction (27 Graeffe steps, exponent `(p-1)/2^28`) on the truncation `F_2` (`m = 12`) for 256 organizer-seeded trials of two centres each (3,072 sequences in all) and return a witness pair exactly when both sequences of a trial are normal; `euclid-normal-n3-t24-g27` and `euclid-normal-n4-t2-g27` do the same at `m = 62, 312`. Zero abnormal in the 3,072 sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise). Not verified at `r = 7`, which would need the computation itself; the organizer-run tests are at `m = 12` to `312`, far below `m`.

## 10. Experiments

Program `experiments/exp_euclid.py` (euclid-normal, euclid-gcdpos) and `experiments/exp_line.py` / `experiments/exp_lowbits.py` (line-ladder and lowbits-birthday), with `experiments/manifest.json`.

10.3 The truncations. `F_N(c + X)` is coordinate 0 after the first `N` S-box layers on the line `j = 0`; `F_2`, `F_3`, `F_4` have odd parts of degree `m = 12, 62, 312`. The arithmetic monodromy at `N = 2, 3` is `B_12`, `B_62` (Grok jobs 136, 137, re-run on the deployed constants).

10.5.1 Organizer-run set. euclid-normal-n2-t256-l2-g27-a to -f compute the complete Euclidean sequence of `(h_c, R_c - 1)` (the pair of 9.5: 27 Graeffe steps, exponent `(p-1)/2^28`) for this construction at depth `N = 2` (`m = 12`), each for 256 organizer-seeded trials of two centres (512 sequences per entry, 3,072 in all; the final letter only changes the organizer seeds); euclid-normal-n3-t24-g27 and -n4-t2-g27 compute one sequence per trial at `m = 62, 312`. A trial returns a witness pair exactly when its sequences are normal; the count of trials that return a pair is a reproducible observation consistent with the premise H-NORMAL (9.5). We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` is the declared premise (9.5), carried by its stated support, not by an interval computed from the experiments. 10.5.2 H-ONE, organizer-counted. euclid-gcdpos-n2-t256-a, -b and euclid-gcdpos-n3-t24 compute `G = gcd(g_c, R_c - 1)` with the Graeffe prefix off (`R_c = S^((p-1)/2) mod g_c`; `H-ONE` is a statement about `g_c` that the prefix does not change, 4.3G) for one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`; 256 and the first 24 trials) and return a witness pair ONLY when `deg G >= 1` and the self-checks pass, so the organizer's returned-pair count is the good-centre count (9.1); it is a reproducible observation consistent with the law of 9.3, with no interval inferred. Our runs on local seeds: 106 and 100 of 256, 12 of 24. line-ladder-w6/-w8/-w10/-w12 and lowbits-birthday corroborate the antipodal structure, not the score-critical basis. Our runs of the six -l2-g27 entries with local seeds (one CPU; 6.1 to 6.4 s each on our workstation): 3,072 sequences, all normal, 256 pairs per entry; the gcd had positive degree for 1,232 of the 3,072 centres. Our runs of -n3-t24-g27 and -n4-t2-g27: 24 and 2 sequences, all normal. The organizer-checkable output is the returned witness-pair count.

## Appendix E: rows C and D expanded, and the allocation walk of one trial

Rows C and D and the arena of section 7 are exact counts of the algorithm of sections 4.2-4.4 at `r = 7`. E.1 and E.2 expand each row into its parts, each part a count from the dimensions of 4.3G, 4.3T and the half-gcd levels with the charges of 4.2; each table adds up exactly to its row. E.3 is the allocator of 4.2 run on every allocation and free of the trial in program order: the totals, the live-set peaks per stage, the two-ended-pool high-water mark, the slab classes, and the stage-D allocation/free trace against the high-water mark.

### E.1 Row C = 39,613,855,587,716

Row C is the sum of the steps of section 4.3T in the order the stage runs them:

| part of stage C | operations |
| --- | ---: |
| plans of the passes, the exponent, the node constants and the two-level root tables (built), the zero-fill of `g` above `m`, the first allocations | 7,601,287 |
| the allocation of `A` on `O1`; the Graeffe prefix (4.3G): `27` steps (below) and the allocation and free of its batch buffer | 3,260,764,766,297 |
| the Newton reciprocal of the reversed `g` to `ell` coefficients (doubling steps, products with running twiddle factors, the product `g f_l` of each cyclic, 4.3T) | 209,469,470,033 |
| the product `q = floor(X^v P1 / g)` (one product of `2 ell - 1` points) and its copy | 72,247,478,031 |
| `g` to `O1` and `O2` (two scaling passes, two truncated forwards; the tail and batch buffer allocated) | 76,934,358,792 |
| the start residue `A0` on `O2` (zero-fill, scaling, truncated forward of `q`, pointwise pass at 8) | 44,713,409,458 |
| `A0` to `O1` (one extension: truncated inverse, scaling, truncated forward) | 88,990,524,581 |
| `k1` on `O1` by chunked batch inversion (chunks of `2^16`, zero tests) | 9,034,164,922 |
| the squaring steps (step 6; below) | 35,647,760,998,708 |
| the exit step `Mont(A, 1)` (pointwise passes and one extension), the frees | 100,442,940,944 |
| two truncated inverses with scaling (`kappa R` and `g` in coefficient form), the frees, the closing control | 103,489,873,663 |
| stage bookkeeping (entry, exit) | 1,000 |
| **row C** | **39,613,855,587,716** |

The squaring steps: `154` steps with exponent bit 0 and `45` with bit 1, `154 * 178,717,960,492 + 45 * 180,559,890,732 = 35,647,760,998,708`. One step (`tr_step`, 4.3T) is:

| part of one step (bit 0) | operations |
| --- | ---: |
| bottom pass on `O1` (`U = A^2 k1`, 4 per point) | 15,947,489,300 |
| four middle-pass sets (inverse and forward, both sides), 24,883,069,500 each | 99,532,278,000 |
| two fused top passes (inverse top, coset twiddle, forward top), 10,603,855,872 each | 21,207,711,744 |
| bottom pass on `O2` (`B2 = (A2^2 + U g) delta_j`, 10 per point for bit 0) | 19,612,262,420 |
| loads of `delta_j` (2 per block of 64 points) | 19,087,360 |
| address updates of the `O2` bottom blocks beyond the 2 of the block control (2 per block: 4 array pointers, 4.2) | 19,087,360 |
| two recoveries of the dropped subtrees, 11,190,022,144 each | 22,380,044,288 |
| step control | 20 |
| **one step, bit 0** | **178,717,960,492** |

A step with bit 1 adds 3 per point of `O2` in its bottom pass and 1 address update (the point pointer) per block: `180,559,890,732 - 178,717,960,492 = 1,841,930,240 = 3 * 610,795,520 + 9,543,680`.

The Graeffe prefix (4.3G): `27` steps of `120,769,065,394` each, `3,260,764,765,638`; with the allocation of `A` on `O1` and the allocation and free of the batch buffer of the prefix, `3,260,764,766,297`. One Graeffe step (`gt2_step`) is:

| part of one Graeffe step | operations |
| --- | ---: |
| two forward top passes, `E` and `O` read from `g` at stride 2 (`tr_top_half`) | 5,810,944,706 |
| three middle-pass sets (forward `E`, forward `O`, inverse), 24,883,069,500 each | 74,649,208,500 |
| fused bottom pass (forward bottom layers of `E` and `O`, `G = (E^2 - y O^2)/N` at 5 per point, inverse bottom layers) | 22,675,783,700 |
| inverse top pass (stores into `g`) | 6,443,106,304 |
| recovery of the dropped subtrees | 11,190,022,144 |
| step control | 40 |
| **one Graeffe step** | **120,769,065,394** |

Pass charges (4.3T, `TR_CFG`: top `3` | middle 4, 5, 6, 6 | bottom `6` of the 30 layers, `n' = 610,795,520`): bottom block of `2^6` points with its twiddles, middle blocks and groups of radix 16/32/64, top blocks of `2^3` points over all `N / 2^3` offsets; the positions above `n'` that layers 1-7 touch are those of the batch buffer, one batch of classes at a time, and below layer 7 those of the tail buffer (4.3T). Middle-pass sets `tr_middle = 24,883,069,500`; top pass, fused, `10,603,855,872`; one recovery `11,190,022,144`.

### E.2 Row D = 11,627,462,697,177

The Euclid driver of 4.4 makes 36 repetitions. Repetitions 1-35: the inversion-free node of budget `k = 2^j - 1` (the largest with `k <= min(2^26 - 1, (n - 1)/2)`) on the top window, the apply of `adj(M)` to the whole pair (4.4: a plan at every one of these steps), then one division with the quotient and return tests; `node` is the charge of the node (`pd_node(j) + 10`), `apply` that of the apply, the last column the repetition with the call, the arena, the matrix handoff and allocations, the division and the tests; `node` includes the fold and the two-output passes of 4.4. Repetition 36 (`(n - 1)/2 < 127`) is the lean half-gcd of `2bacc5bb`; below degree `192` the classical Euclid runs 100 steps.

| repetition | operand lengths | j | k | node | apply | repetition total |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 610,351,563, 610,351,562 | 26 | 67,108,863 | 1,122,371,745,283 | 296,608,956,758 | 1,429,008,395,139 |
| 2 | 543,242,699, 543,242,698 | 26 | 67,108,863 | 1,122,371,745,283 | 246,964,606,952 | 1,378,357,412,373 |
| 3 | 476,133,835, 476,133,834 | 26 | 67,108,863 | 1,122,371,745,283 | 244,759,366,972 | 1,375,145,539,433 |
| 4 | 409,024,971, 409,024,970 | 26 | 67,108,863 | 1,122,371,745,283 | 195,115,017,192 | 1,324,494,556,693 |
| 5 | 341,916,107, 341,916,106 | 26 | 67,108,863 | 1,122,371,745,283 | 192,909,777,224 | 1,321,282,683,765 |
| 6 | 274,807,243, 274,807,242 | 26 | 67,108,863 | 1,122,371,745,283 | 143,265,427,414 | 1,270,631,700,995 |
| 7 | 207,698,379, 207,698,378 | 26 | 67,108,863 | 1,122,371,745,283 | 92,604,270,299 | 1,218,963,910,920 |
| 8 | 140,589,515, 140,589,514 | 26 | 67,108,863 | 1,122,371,745,283 | 47,119,835,560 | 1,172,472,843,221 |
| 9 | 73,480,651, 73,480,650 | 25 | 33,554,431 | 528,002,238,323 | 23,102,298,289 | 552,642,958,414 |
| 10 | 39,926,219, 39,926,218 | 24 | 16,777,215 | 247,799,342,107 | 11,386,082,118 | 260,002,425,739 |
| 11 | 23,149,003, 23,149,002 | 23 | 8,388,607 | 115,993,787,487 | 10,584,811,690 | 127,034,890,547 |
| 12 | 14,760,395, 14,760,394 | 22 | 4,194,303 | 54,141,399,665 | 5,271,656,728 | 59,688,992,691 |
| 13 | 10,566,091, 10,566,090 | 22 | 4,194,303 | 54,141,399,665 | 5,107,920,502 | 59,462,341,905 |
| 14 | 6,371,787, 6,371,786 | 21 | 2,097,151 | 25,268,263,633 | 2,407,529,947 | 27,798,637,782 |
| 15 | 4,274,635, 4,274,634 | 21 | 2,097,151 | 25,268,263,633 | 1,226,974,696 | 26,586,625,251 |
| 16 | 2,177,483, 2,177,482 | 20 | 1,048,575 | 11,757,661,425 | 596,558,009 | 12,400,517,588 |
| 17 | 1,128,907, 1,128,906 | 19 | 524,287 | 5,452,955,633 | 290,781,118 | 5,767,490,521 |
| 18 | 604,619, 604,618 | 18 | 262,143 | 2,519,612,769 | 142,463,603 | 2,674,557,950 |
| 19 | 342,475, 342,474 | 17 | 131,071 | 1,159,398,921 | 129,984,159 | 1,296,228,562 |
| 20 | 211,403, 211,402 | 16 | 65,535 | 530,981,965 | 64,321,477 | 599,330,876 |
| 21 | 145,867, 145,866 | 16 | 65,535 | 530,981,965 | 33,217,352 | 567,243,711 |
| 22 | 80,331, 80,330 | 15 | 32,767 | 241,850,975 | 15,430,442 | 258,916,787 |
| 23 | 47,563, 47,562 | 14 | 16,383 | 110,090,687 | 13,862,524 | 124,884,069 |
| 24 | 31,179, 31,178 | 13 | 8,191 | 49,805,663 | 6,961,650 | 57,345,915 |
| 25 | 22,987, 22,986 | 13 | 8,191 | 49,805,663 | 6,638,878 | 56,900,263 |
| 26 | 14,795, 14,794 | 12 | 4,095 | 22,363,679 | 3,331,524 | 25,974,797 |
| 27 | 10,699, 10,698 | 12 | 4,095 | 22,363,679 | 3,172,570 | 25,754,403 |
| 28 | 6,603, 6,602 | 11 | 2,047 | 9,946,095 | 1,586,460 | 11,662,645 |
| 29 | 4,555, 4,554 | 11 | 2,047 | 9,946,095 | 846,493 | 10,891,958 |
| 30 | 2,507, 2,506 | 10 | 1,023 | 4,366,215 | 434,662 | 4,856,215 |
| 31 | 1,483, 1,482 | 9 | 511 | 1,880,227 | 387,082 | 2,300,631 |
| 32 | 971, 970 | 8 | 255 | 784,593 | 211,080 | 1,017,987 |
| 33 | 715, 714 | 8 | 255 | 784,593 | 202,390 | 1,005,457 |
| 34 | 459, 458 | 7 | 127 | 315,111 | 106,483 | 434,564 |
| 35 | 331, 330 | 7 | 127 | 315,111 | 102,883 | 429,044 |

| part of row D | operations |
| --- | ---: |
| the 35 repetitions above (outer step: node, apply, call; then the division with the quotient and return tests) | 11,627,461,658,811 |
| repetition 36: operands 203, 202, the lean half-gcd of `1aa56884` with `k = 101` (charge 669,798), the division and tests | 658,959 |
| the classical Euclid below degree 192 (100 steps, quotient test each) | 375,070 |
| driver entry (the table of the 27 scales `1/2^a`: one allocation, 26 multiplications, 27 stores, the loop) | 355 |
| driver exit (the frees, inversion of the leading coefficient, normalisation) | 2,863 |
| stage bookkeeping (entry, exit, the free of `g`) | 1,119 |
| **row D** | **11,627,462,697,177** |

### E.3 Totals and the allocation walk of one trial

```
m = 610,351,562 | truncated point sets: n1 = 610,795,520 of N = 1,073,741,824 (TRC = 1165 of 2048 nodes) | squaring steps 199 of which with S: 45
S_C = 39,613,855,587,716
S_D normal local charges of the tree = 11,627,462,697,177
S_D of the lean stage D on the normal remainder sequence, with the quotient and return tests = 11,627,462,697,177
S_D = 11,627,462,697,177
stage D outer steps on the inversion-free half-gcd (operand lengths, j, budget k = 2^j - 1, node, apply, step total):
  610,351,563, 610,351,562 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 296,608,956,758 step 1,420,859,751,654
  543,242,699, 543,242,698 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 246,964,606,952 step 1,371,215,401,848
  476,133,835, 476,133,834 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 244,759,366,972 step 1,369,010,161,868
  409,024,971, 409,024,970 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 195,115,017,192 step 1,319,365,812,088
  341,916,107, 341,916,106 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 192,909,777,224 step 1,317,160,572,120
  274,807,243, 274,807,242 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 143,265,427,414 step 1,267,516,222,310
  207,698,379, 207,698,378 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 92,604,270,299 step 1,216,855,065,195
  140,589,515, 140,589,514 j = 26 k = 67,108,863 node 1,122,371,745,283 apply 47,119,835,560 step 1,171,370,630,456
  73,480,651, 73,480,650 j = 25 k = 33,554,431 node 528,002,238,323 apply 23,102,298,289 step 552,044,062,129
  39,926,219, 39,926,218 j = 24 k = 16,777,215 node 247,799,342,107 apply 11,386,082,118 step 259,655,187,694
  23,149,003, 23,149,002 j = 23 k = 8,388,607 node 115,993,787,487 apply 10,584,811,690 step 126,813,481,622
  14,760,395, 14,760,394 j = 22 k = 4,194,303 node 54,141,399,665 apply 5,271,656,728 step 59,530,498,326
  10,566,091, 10,566,090 j = 22 k = 4,194,303 node 54,141,399,665 apply 5,107,920,502 step 59,366,762,100
  6,371,787, 6,371,786 j = 21 k = 2,097,151 node 25,268,263,633 apply 2,407,529,947 step 27,734,515,257
  4,274,635, 4,274,634 j = 21 k = 2,097,151 node 25,268,263,633 apply 1,226,974,696 step 26,553,960,006
  2,177,483, 2,177,482 j = 20 k = 1,048,575 node 11,757,661,425 apply 596,558,009 step 12,383,580,983
  1,128,907, 1,128,906 j = 19 k = 524,287 node 5,452,955,633 apply 290,781,118 step 5,758,418,236
  604,619, 604,618 j = 18 k = 262,143 node 2,519,612,769 apply 142,463,603 step 2,669,417,825
  342,475, 342,474 j = 17 k = 131,071 node 1,159,398,921 apply 129,984,159 step 1,293,054,517
  211,403, 211,402 j = 16 k = 65,535 node 530,981,965 apply 64,321,477 step 597,139,871
  145,867, 145,866 j = 16 k = 65,535 node 530,981,965 apply 33,217,352 step 566,035,746
  80,331, 80,330 j = 15 k = 32,767 node 241,850,975 apply 15,430,442 step 258,200,342
  47,563, 47,562 j = 14 k = 16,383 node 110,090,687 apply 13,862,524 step 124,413,384
  31,179, 31,178 j = 13 k = 8,191 node 49,805,663 apply 6,961,650 step 56,998,110
  22,987, 22,986 j = 13 k = 8,191 node 49,805,663 apply 6,638,878 step 56,675,338
  14,795, 14,794 j = 12 k = 4,095 node 22,363,679 apply 3,331,524 step 25,811,312
  10,699, 10,698 j = 12 k = 4,095 node 22,363,679 apply 3,172,570 step 25,652,358
  6,603, 6,602 j = 11 k = 2,047 node 9,946,095 apply 1,586,460 step 11,591,320
  4,555, 4,554 j = 11 k = 2,047 node 9,946,095 apply 846,493 step 10,851,353
  2,507, 2,506 j = 10 k = 1,023 node 4,366,215 apply 434,662 step 4,830,970
  1,483, 1,482 j = 9 k = 511 node 1,880,227 apply 387,082 step 2,283,066
  971, 970 j = 8 k = 255 node 784,593 apply 211,080 step 1,004,262
  715, 714 j = 8 k = 255 node 784,593 apply 202,390 step 995,572
  459, 458 j = 7 k = 127 node 315,111 apply 106,483 step 426,599
  331, 330 j = 7 k = 127 node 315,111 apply 102,883 step 422,999
peak of the live set, stage A = 19,545,456,704 bytes
peak of the live set, stage B = 49,610,227,904 bytes
peak of the live set, stage C = 78,236,325,632 bytes
peak of the live set, stage D = 77,745,620,416 bytes
two-ended pool: blocks of more than 2^19 bytes; largest sum of the two ends after each stage (bytes): init 0, A 19,545,456,704, B 49,610,227,904, C 78,236,325,632, D 78,236,325,632; at most 12 blocks; 908 blocks examined in all
slab classes (class: peak number of live blocks): 7: 2, 8: 2, 10: 1, 11: 4, 12: 2, 13: 10, 14: 6, 15: 6, 16: 8, 17: 8, 18: 4, 19: 6; slab area = 6,162,176 bytes
arena = 78,242,504,832 bytes (two-ended pool 78,236,325,632 + 128, slab classes 6,162,176, stages E and later 16,896), memory = 78,248,183,252 bytes, log2 = 36.18734
stage D on the two-ended pool (blocks of more than 2^19 bytes): after init, A, B, C: low end 19,545,456,704, high end 19,545,456,704, live 39,090,913,408, largest sum so far 78,236,325,632
  stage D: 488 pool events (243 allocations, 245 frees) on 245 distinct blocks; the first 24:
  alloc #3           34,359,730,240 bytes pool H | live     73,450,643,648 | pool low     19,545,456,704 high     53,905,186,944 sum     73,450,643,648
  free  #3           34,359,730,240 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #4            2,147,483,776 bytes pool H | live     41,238,397,184 | pool low     19,545,456,704 high     21,692,940,480 sum     41,238,397,184
  alloc #5            2,147,483,776 bytes pool H | live     43,385,880,960 | pool low     19,545,456,704 high     23,840,424,256 sum     43,385,880,960
  alloc #6            2,147,483,776 bytes pool H | live     45,533,364,736 | pool low     19,545,456,704 high     25,987,908,032 sum     45,533,364,736
  alloc #7            2,147,483,776 bytes pool H | live     47,680,848,512 | pool low     19,545,456,704 high     28,135,391,808 sum     47,680,848,512
  alloc #8            6,442,451,008 bytes pool L | live     54,123,299,520 | pool low     25,987,907,712 high     28,135,391,808 sum     54,123,299,520
  alloc #9            6,442,451,008 bytes pool L | live     60,565,750,528 | pool low     32,430,358,720 high     28,135,391,808 sum     60,565,750,528
  alloc #10           6,442,451,008 bytes pool L | live     67,008,201,536 | pool low     38,872,809,728 high     28,135,391,808 sum     67,008,201,536
  alloc #11           6,442,451,008 bytes pool L | live     73,450,652,544 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #4            2,147,483,776 bytes pool   | live     71,303,168,768 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #5            2,147,483,776 bytes pool   | live     69,155,684,992 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #6            2,147,483,776 bytes pool   | live     67,008,201,216 | pool low     45,315,260,736 high     28,135,391,808 sum     73,450,652,544
  free  #7            2,147,483,776 bytes pool   | live     64,860,717,440 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  alloc #12           6,442,451,008 bytes pool L | live     71,303,168,448 | pool low     51,757,711,744 high     19,545,456,704 sum     71,303,168,448
  alloc #13           6,442,451,008 bytes pool L | live     77,745,619,456 | pool low     58,200,162,752 high     19,545,456,704 sum     77,745,619,456
  free  #12           6,442,451,008 bytes pool   | live     71,303,168,448 | pool low     58,200,162,752 high     19,545,456,704 sum     77,745,619,456
  free  #13           6,442,451,008 bytes pool   | live     64,860,717,440 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #8            6,442,451,008 bytes pool   | live     58,418,266,432 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #9            6,442,451,008 bytes pool   | live     51,975,815,424 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #10           6,442,451,008 bytes pool   | live     45,533,364,416 | pool low     45,315,260,736 high     19,545,456,704 sum     64,860,717,440
  free  #11           6,442,451,008 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #14          34,359,730,240 bytes pool H | live     73,450,643,648 | pool low     19,545,456,704 high     53,905,186,944 sum     73,450,643,648
  free  #14          34,359,730,240 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  the 0 events that raise the high-water mark (the last 0 shown; event number first):
  after stage D: low end 0, high end 0; high-water mark of the pool over the trial 78,236,325,632 bytes
PEAKS {'A': 19545456704, 'B': 49610227904, 'C': 78236325632, 'D': 77745620416} 78242504832 78248183252
```

### E.3.1 The allocation trace of stage C

The same allocator on the 19 pool events of stage C (the blocks of more than `2^19` bytes). `#1` is the array of `g` carried in from stage A at the high end; `#2`, `#4`, `#10` are arrays of `n'` words, `#3` the tables, `#5` the buffer of the Graeffe prefix (freed), `#6` the Newton reciprocal (allocated first), `#7` the reversed `g`, `#8` the transform array of the doubling products (`3 * 2^26` words), `#9` the array of the quotient product (`3 * 2^27` words), `#11` the tail and batch buffer.

```
stage C on the two-ended pool (blocks of more than 2^19 bytes): after init, A, B: low end 0, high end 19,545,456,704, live 19,545,456,704, largest sum so far 49,610,227,904
  stage C: 19 pool events (10 allocations, 9 frees) on 11 distinct blocks; all 19:
  alloc #2           19,545,456,704 bytes pool L | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  alloc #3                  562,624 bytes pool L | live     39,091,476,032 | pool low     19,546,019,328 high     19,545,456,704 sum     39,091,476,032
  alloc #4           19,545,456,704 bytes pool L | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #5               53,936,192 bytes pool L | live     58,690,868,928 | pool low     39,145,412,224 high     19,545,456,704 sum     58,690,868,928
  free  #5               53,936,192 bytes pool   | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #6            4,309,174,080 bytes pool H | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  alloc #7            4,309,174,080 bytes pool H | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  alloc #8            6,442,451,008 bytes pool H | live     73,697,731,904 | pool low     39,091,476,032 high     34,606,255,872 sum     73,697,731,904
  free  #8            6,442,451,008 bytes pool   | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  free  #7            4,309,174,080 bytes pool   | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  alloc #9           12,884,901,952 bytes pool H | live     75,831,008,768 | pool low     39,091,476,032 high     36,739,532,736 sum     75,831,008,768
  free  #9           12,884,901,952 bytes pool   | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  free  #6            4,309,174,080 bytes pool   | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  alloc #10          19,545,456,704 bytes pool L | live     78,182,389,440 | pool low     58,636,932,736 high     19,545,456,704 sum     78,182,389,440
  alloc #11              53,936,192 bytes pool L | live     78,236,325,632 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #4           19,545,456,704 bytes pool   | live     58,690,868,928 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #10          19,545,456,704 bytes pool   | live     39,145,412,224 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  free  #11              53,936,192 bytes pool   | live     39,091,476,032 | pool low     19,546,019,328 high     19,545,456,704 sum     39,091,476,032
  free  #3                  562,624 bytes pool   | live     39,090,913,408 | pool low     19,545,456,704 high     19,545,456,704 sum     39,090,913,408
  the 8 events that raise the high-water mark (the last 8 shown; event number first):
  [3]   alloc #4           19,545,456,704 bytes pool L | live     58,636,932,736 | pool low     39,091,476,032 high     19,545,456,704 sum     58,636,932,736
  [4]   alloc #5               53,936,192 bytes pool L | live     58,690,868,928 | pool low     39,145,412,224 high     19,545,456,704 sum     58,690,868,928
  [6]   alloc #6            4,309,174,080 bytes pool H | live     62,946,106,816 | pool low     39,091,476,032 high     23,854,630,784 sum     62,946,106,816
  [7]   alloc #7            4,309,174,080 bytes pool H | live     67,255,280,896 | pool low     39,091,476,032 high     28,163,804,864 sum     67,255,280,896
  [8]   alloc #8            6,442,451,008 bytes pool H | live     73,697,731,904 | pool low     39,091,476,032 high     34,606,255,872 sum     73,697,731,904
  [11]   alloc #9           12,884,901,952 bytes pool H | live     75,831,008,768 | pool low     39,091,476,032 high     36,739,532,736 sum     75,831,008,768
  [14]   alloc #10          19,545,456,704 bytes pool L | live     78,182,389,440 | pool low     58,636,932,736 high     19,545,456,704 sum     78,182,389,440
  [15]   alloc #11              53,936,192 bytes pool L | live     78,236,325,632 | pool low     58,690,868,928 high     19,545,456,704 sum     78,236,325,632
  the pool at the high-water mark (event 15): 78,236,325,632 bytes = low end 58,690,868,928 + high end 19,545,456,704
    low end, 5 blocks from its own end of the pool (bytes, block; free = unallocated):
          19,545,456,704 #2
                 562,624 #3
          19,545,456,704 #4
          19,545,456,704 #10
              53,936,192 #11
    high end, 1 blocks from its own end of the pool (bytes, block; free = unallocated):
          19,545,456,704 #1 carried in (g)
  after stage C: low end 19,545,456,704, high end 19,545,456,704; high-water mark of the pool over the trial 78,236,325,632 bytes
```

## Appendix L: the line program `L` (this entry; the form of mpjunior92 `a5cf9f85`, listing form of `4c6dc4cf` Appendix L)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`. Every lane is held as its true value divided by a known nonzero scale; an S-box of a held lane is 3 multiplications and divides the true output by the fifth power of the scale, which the next linear layer absorbs, each output lane held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_k = z0 + a_k z1 + b_k z2 + k_k` (2 multiplications, 3 additions). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P = D` at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3), `h0 = x5 + n1 h1 + n2 h2` (from the old `h1`, `h2`), `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5`: 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 219` at `r = 7`. Every constant is a closed formula of the deployed constants (6.2).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x1fecbbba401dc7edfd4b72201eaca3cd33c6def815de4cfcb2f55ef6edd97bf3`. Our program (standard library only) builds `L` from the organizer constants file, executes it with an operation counter, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 7: 195 operations executed each; also r = 0, 1, 3, 10 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2. At r = 10 it gives the `OUTSCALE` printed in `4c6dc4cf` L.2.

### L.3 Constants of `L` at r = 7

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
pf_a1 = 0x221100121572a8263b65bba01d0e91ad18ac96da5b81840991d951d9da018140
pf_b1 = 0x1458a80b29270e6714f9e92fa70b995bd8ec1cb2f79b0f954293ec87bfbcff87
pf_a2 = 0x287ea1b1564e611b49173c693f27aac366a375a476c7c8696cea5904782a2fbd
pf_b2 = 0x2e0f01f74fd7a79d8cbfc7311c78410741d93e542361e72796cf25408f9c2e63
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x0cd2c77285ecc53579886b87e41e55e618d190452bee78baf5347e3e5c78b44b
p0_n2 = 0x3e395c7b99c57b878930070303ef4dccdd24715f6b3862f6fdca19bb306ea6bd
p0_v1 = 0x3f8462bb470adf64f87afa4f9726f23194d816b7faac964eef0606ffda4cb990
p0_v2 = 0x257796d169d7bc7ad92d7693217696630319ec6cb1fe0d85e76dd14aa439635d
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x27e8f27046df429d25a2415d72d3d54225a82e5561d16b6db301105373badc14
p1_n2 = 0x1d63b9402fb89554964761129c38461f4fa58d895f43eb548ebecb0107c93a64
p1_v1 = 0x1840c7133a74ca105369e7de4b1d8350e6b936bff00ded6c66d684efca637d91
p1_v2 = 0x039d756c97368045562494a868f9a3d0f03c804119ceac7121eda25b774a4dfa
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x2d8f0b1f7f73ee7b226cf51727b5fa4875c32ee69be913bc0e1a179955b9ab80
p2_n2 = 0x1ee71121573d2d7a6a995fc3a7a7978cee19ba022a9c572148546fe6a8f2557a
p2_v1 = 0x04ba0b937b99a2931377f6d06fbc16b64177c37f232bf5f5a2553e2428a72a9a
p2_v2 = 0x2b0d755b6e4af9e8ebef238d3f600f72439bf184556eaf08e4b429efc51219a0
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x0d201a32cba83c546df6eaa43f225baa07c83f7594721a7ebd6f21dbc032e1a0
p3_n2 = 0x137d3e29cb61bd37bc7e60da73e7465dd08aed8ba35cbdf48b75fe557f092a99
p3_v1 = 0x11d444246430269dbba3aafcf5a63ba3eebb3c4d70e52c626a0df319dede5752
p3_v2 = 0x3abb705c206447ae40c73d275ca37a29fbad9cce161d74fbb0122940a0a8b6c8
p4_k = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
p4_n1 = 0x14e431375752848f71e798b1b7af60ee261ae1653af051e4fe536b5de22d7eb0
p4_n2 = 0x071e810b33e7810e43326059dc43b650205d2d040b68791ba55e4bc028fb743c
p4_v1 = 0x26233194407bef11393deb350811d39f1387dfbfe2068d4834cb210175f5a0ac
p4_v2 = 0x3aec311f72ff28e54003b3f23aa6bd4ffe11144fcf3c487c59ec8e2ea0222c54
p5_k = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
p5_n1 = 0x2acd945c487325319081bec60151fbd65c4fa007b40fec98f7fa4d2a6f9ed558
p5_n2 = 0x321181477fe80d7bf9732ce115b7a83776b6d905870bce45c4e27c4a6005df08
p5_v1 = 0x06f8301fa60578480f3179d8eeebbbd87b0d3e03b32054a80173495a089d400a
p5_v2 = 0x3d11e2601322259c1cceb76ef69ec60a9c7764ff76aa49b77d1665e27fd184f4
p6_k = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
p6_n1 = 0x3743c81141129a193b9151d70ef9dcd8b4b43a52387525419dcd97049a0a1fd7
p6_n2 = 0x3341b41a8c7a56cd37fe04705b4acf9771d4516d5bcb2ed0678682b908acab84
p6_v1 = 0x0ee8e589b3e12a5064a611ee4cea5583f55256d9526e870be3c1c8c364d443f5
p6_v2 = 0x12b391aef097ee6787743de3e3fd4002535eda1f5727547e19dcf492c2c3c510
x_k0 = 0x1b9fe5a4b7815a79ebc71495d3bc8a5d8f1e18b45df56e56cb8607d5eb239007
x_k1 = 0x256c96a39b9ba3ca782938aafe8e5827de0e7614952f33fa246bbe95d4f5d448
x_k2 = 0x39f553deff9c6c1ff0f47c6c3882c3961b415249e048e46aaa108bf555870b46
r60_a0 = 0x2fab9673b2b8ca7642ae3b2b4ec336bbf2009fee9d7b010d13712b8eeee5282d
r60_b0 = 0x1c76d2b5a1e94ab8e55685bdac22a89052057419379b8b0907563a640f7ce377
r60_k0 = 0x33c89ce5671792b6a6138d5ff5060832cebfc6b2f39c543e1cd379f93e8a6641
r60_a1 = 0x3ce1a17e4465606441ce9e3e4d8c15d2aeeba4c1159d269d7db5762b66c2e5a0
r60_b1 = 0x07798ecbed2fe86f4e30c6a3f0dbc7acd29c3c52d7231ab62f04bea6f02d4eac
r60_k1 = 0x021032c6348034b1b71851e527b6dfbb5651013fd7f9d765acabaa4f21ebe986
r60_a2 = 0x0a91c47a215ebc90dcbe42c32c2f548d154ec78f13cd01fc28c8ef491a2fadb3
r60_b2 = 0x3f2859e69896f2db9e23afacf047feedf12d9010b4d70a68d0cbbbee412ae0ec
r60_k2 = 0x27b2d686aca1ecdb54d760871c922e4cfe9daaeee33bf3dd0f07afe640d1aefd
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x0c7af27a93ab6da86b75d194a180925ae89bca697a82328645aaa74e07a65387
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x3c22a07e6b9d62a159c99fc1604089fb15804410bf77c729afea0d32926936d4
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x26a1442725e6b587a2eaa03de56fea139febbe4be3678955ab134ae6f40bc713
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x33b8a9f2875c683b1dd358f206c73d954971dfae6a69df16f55d00ac61537ae3
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x0c87da0d62debc6ed85a5e3967d392adcf81089ce71fe365871b6cbe434cb188
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x161ccab6b125913fcf859c4a09de3d7a71c0efa91b7d651faf15ea4ce9da8ffc
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.4 Listing of `L` at r = 7 (219 operations; `x` is input and output; `e1`, `e2` and the other names below are the constants of L.3)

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
u := + h0 p5_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p5_n1 h1
m2 := * p5_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p5_v1 x5
h1 := + h1 m1
m2 := * p5_v2 x5
h2 := + h2 m2
u := + h0 p6_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p6_n1 h1
m2 := * p6_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p6_v1 x5
h1 := + h1 m1
m2 := * p6_v2 x5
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

## Appendix B: stage B on the truncated set `O1` (yukonautominer entry; the method of LucidSamuel's accepted r = 3 entry `3c3fc3b1`, on the truncated sets of 4.3T; the point loop on root tables of mpjunior92 `1ac48175`, as in `4c283864`)

**B.1 Points and layout.** `O1` is the truncated set of 4.3T: `N = 2^30`, `w = psi^2` (`psi = 5^((p-1)/2^31)` of order `2^31`), the subgroup `H_N = <w>`, its 2048 depth-11 nodes `{x : x^(2^19) = r_j}` with `r_j` the 2048-th roots of unity in transform (bit-reversed) order, and `O1` the first 1165 nodes, `n' = 1165 * 2^19 = 610,795,520` positions. In the storage order of the truncated transforms of 4.3T (the output order of the radix-2 layers of the forward transform, which the inverse reads), position `k < n'` holds the value at `w^(sigma(k))` with `sigma(k) = rev_30(k)`; the node of position `k` is `j = k >> 19`, because the low 11 bits of `rev_30(k)` are `rev_11(k >> 19)` and `(w^(rev_30(k)))^(2^19) = w^(2^19 rev_11(j)) = r_j`. So the positions `[0, n')` are the 1165 nodes of `O1`, node by node, exactly the positions that the passes of 4.3T below layer 7 touch apart from the tail buffer (the dropped nodes live only in the tail and batch buffers). (Any exponent map that is additive over the digits of `k`, a bit permutation that keeps each digit within its own bits or its negative, as another arrangement of the passes may give, takes the same digit nest below with other table entries and the same count.) Stage B writes `g_c(x) / OUTSCALE` for `x = w^(sigma(k))` at position `k` of an array `V` of `n'` words; `s = psi^(sigma(k))` is a square root of `x`, and the value is the same for `-s` (section 3).

**B.2 The point loop.** The positions are visited in storage order by the five digits of `k` (6, 5, 7, 6, 6 bits, high digit outermost). The node index `j` (11 bits) is the first two digits; the loop stops at node 1165: the top digit takes 37 values (`1165 = 36 * 32 + 13`) and the second digit 32 values, 13 in the last top iteration (the bound of the second loop is selected once per top iteration, a comparison and a selection: at most `100` in all). `s = psi^(sigma(k))` is the product over the digits `x_l` of `k` of the table entries `T_l[x_l] = psi^(rev_(d_l)(x_l) * 2^(30 - o_l - d_l))` (`o_l` the bit offset of digit `l`), and `u = 1/(2s)` the product of the inverse tables, the `1/2` folded into the inverse table of the top digit (`Ti_0[x] = 1/(2 T_0[x])`), so there is no row level. Each level holds its partial products `s`, `u` in registers: an outer iteration loads two entries and forms two products (9 with its loop control; the top level loads its two entries without a product and is charged 9 as well), the innermost iteration is the 18 of section 3, every loop exit 2; per trial `c' = c + E0_0` and the start pointer 2. Levels: 6-bit digit: 37 iterations, `37 * 9 + 2 = 335`; 5-bit digit: 1,165 iterations, `1,165 * 9 + 2 * 37 = 10,559`; 7-bit digit: 149,120 iterations, `149,120 * 9 + 2 * 1,165 = 1,344,410`; 6-bit digit: 9,543,680 iterations, `9,543,680 * 9 + 2 * 149,120 = 86,191,360`; 6-bit digit (innermost): 610,795,520 iterations, `610,795,520 * 18 + 2 * 9,543,680 = 11,013,406,720`; with the 2 per trial `11,100,953,386`, and with the bound selection `11,100,953,486` operations (was `14,636,123,695` for the `805,306,368` positions of `4c283864`). Tables: `37 + 32 + 128 + 64 + 64 = 325` entries and their inverses, `650` words, built offline (6.2; static data, section 7).

**B.3 The truncated inverse.** `V` holds the values of `g_c / OUTSCALE` on `O1` in the storage order of 4.3T; one truncated inverse of 4.3T returns the coefficients of `g_c` up to a nonzero scalar, which the normalisation to monic removes (with `1/OUTSCALE`; no scaling pass is run). It is the inverse that the exit of stage C runs twice (for `kappa R` and for `g`), without the scaling of 2 per point that the exit fuses into it, and the inverse half of a Graeffe step of 4.3G with an unfused bottom pass. Charges, all from the pass charges of Appendix E.1:
* inverse bottom pass on `O1`: `839` per 64-point block (64 loads, the 6 inverse layers of 32 butterflies at 3, `576`, the block scaling `diag(1, c^-1 J)`, `65`, 64 stores, and the 63 twiddles from the two-level table with the block control and pointer updates, `70`). This is the bottom block of a squaring step on `O1` without its 6 forward layers (`576`) and its pointwise map at 4 per point (`256`): E.1 charges that pass `15,947,489,300 = 9,543,680 * 1,671 + 20` and `1,671 = 839 + 576 + 256`. Here `9,543,680 * 839 + 20 = 8,007,147,540`.
* one inverse middle-pass set: `24,883,069,500` (E.1, `tr_middle`).
* the inverse top pass, storing the coefficients into the array of `g` (positions above `n'` in the tail and batch buffers): `6,443,106,304` (E.1, the inverse top pass of a Graeffe step).
* the recovery of the dropped subtrees `{1165}`, `{1166..1167}`, `{1168..1183}`, `{1184..1215}`, `{1216..1279}`, `{1280..1535}`, `{1536..2047}` from the known zero chunks `P_k = 0`, `k >= 1165` (valid: `deg g_c = m < n'`): `11,190,022,144` (E.1).
* total `8,007,147,540 + 24,883,069,500 + 6,443,106,304 + 11,190,022,144 = 50,523,345,488`. Check against E.1: the exit's two truncated inverses with their scaling, the frees and the closing control are `103,489,873,663 = 2 * (50,523,345,488 + 2 * 610,795,520) + 607`.

The coefficients at `m < i < n'` come out zero (`deg g_c = m`). Normalisation to monic: the test that the leading coefficient is nonzero `4`, its inversion `1,346` (the inversion charge of Appendix S), and the `m + 1 = 610,351,563` coefficients at 8 (load, multiplication, store with its address, 3 of control) `4,882,812,504`: `4,882,813,854`. The two-level root table of the inverse bottom pass (`16,384` words, the table stage C builds for its bottom passes; stage C still builds its own copy, its row unchanged) is built by stage B at 6 per entry (one multiplication, one store with its address, 3 of control) with its two generators: charged `120,000`. The pool requests and frees of `V`, the tail and batch buffer (`1,685,504` words) and the table: `1,000`; the plan of the inverse, with the constants of its middle, top and recovery passes formed from the root tables of B.2 by squarings and products (the step and chain constants of each pass are charged inside the pass, 4.2): `5,000`; the stage bookkeeping and the start of the stage: `10,000`. These four replace the twiddle table, the inverse transform of size `H` and the normalisation of the base row (`88,458,418,586`). The inverse-only bottom block is a new block body (four unrolled copies, at most `13,424` bytes, section 7).

Row B `= 1,221,591,040 * 219 + 11,100,953,486 + 50,523,345,488 + 4,882,813,854 + 120,000 + 1,000 + 5,000 + 10,000 = 267,528,437,760 + 66,507,248,828 = 334,035,686,588` (was `455,818,731,465`).

**B.4 Memory.** Stage B holds the array of `g` (from stage A, `n'` words), `V` (`n'` words), the tail and batch buffer and the root table: `19,545,456,704 + 19,545,456,704 + 53,936,192 + 524,352 = 39,145,373,952` bytes with their headers (was `49,610,227,904`: the array of `g`, the `H`-word array and the `2^27`-entry twiddle table). `V`, the buffer and the table are freed before stage C in the reverse order of their requests, so the two-ended pool returns to its state after stage A; the walk of Appendix E.3 from stage C on, the high-water mark and the arena are unchanged (the E.3 program output is that of `4c283864`; its stage-B lines, in E.3 and E.3.1, predate this entry). The root tables of B.2 (`650` words in place of `550`), the working set of their inversion (`256` words, also used for the 64 words of Appendix L) and the new block body are in the term of section 7 for `L`, the tables and stage E, `53,248` bytes (was `32,768`): footprint `78,248,236,500` bytes `= 2^36.187339`, claimed `36.18734` as before.

**B.5 Check.** The program below runs the loop of B.2 on toy plans with an operation counter (subgroup of order `2^a`, `T` of `2^t` nodes, the node index split over the first two digits), asserts at every position that the node of the position is in `O1` and its point `x = w^(rev_a(k))` satisfies `x^(2^(a-t)) = r_j`, `s^2 = x` and `2 s u = 1`, checks that the counter equals the closed form, and prints the closed form for r = 7 (without the `100` of the bound selection). Output:

```
plan 2^7, 5 of 8 nodes (node index over the first 2 digits), digits [2, 1, 2, 2]: 80 positions, 1752 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^9, 13 of 16 nodes (node index over the first 2 digits), digits [2, 2, 3, 2]: 416 positions, 8823 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^12, 29 of 32 nodes (node index over the first 2 digits), digits [3, 2, 2, 3, 2]: 3712 positions, 78711 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
plan 2^11, 37 of 64 nodes (node index over the first 2 digits), digits [3, 3, 2, 3]: 1184 positions, 23406 operations = closed form, s^2 = w^(rev(k)) and 2 s u = 1 at every position: ok
iterations per level, r = 7 (N = 2^30, 1165 of 2048 nodes, n' = 610,795,520), digits [6, 5, 7, 6, 6]: [37, 1165, 149120, 9543680, 610795520]
closed form at 18 per point: 11100953386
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
    print('iterations per level, r = 7 (N = 2^30, 1165 of 2048 nodes, n\' = 610,795,520), digits [6, 5, 7, 6, 6]:', counts(1165, [6, 5, 7, 6, 6]))
    print('closed form at %d per point: %d' % (INNER, nest(1165, [6, 5, 7, 6, 6])))
```

## Appendix S: stage E, register-resident (the procedure and charge of `4c6dc4cf` Appendix S, as in `a5cf9f85`)

Input `G` monic, `1 <= d = deg G <= 16`, a product of distinct linear factors over `F_p` (9.4). If `d = 1` the root is `-G_0`. Otherwise `H := G` (loaded into field registers) and at most `Z = 64` rounds: 1. draw `a` (63, two words, 4.1.1) and test it (5); 2. `B := (X + a)^((p-1)/2) mod H`: start `B = X + a` (3), then for each of the 253 bits below the top bit of `(p-1)/2` one squaring modulo `H` and, on the 45 one-bits, one multiplication by `X + a` modulo `H`; 3. `B := B - 1` (1); 4. `T := gcd(H, B)` monic, by inversion-free elimination: while the second row is nonzero, order the rows by degree and replace the higher row `A` by `lc(B) A - lc(A) X^(deg A - deg B) B` (at most `3 d` field operations, 6 control, 3 for the ordering), strip zero top coefficients (2 each); then one inversion of the leading coefficient by square-and-multiply on the 254 bits below the top bit of `p - 2` (76 one-bits: 254 squarings and 76 multiplications, 4 control per bit) and `d` multiplications; 5. keep `T` if `1 <= deg T < deg H`, else keep `H` (6); stop with the root `-H_0` when `deg H = 1`.

Charges at degree `d` (field operations 1 each; every operand is a field register: `H` (`d`), `B` (`d`), the square (`2d - 1`) and the two gcd rows (`2d + 1`), at most 100 of the 256 field registers of 4.2 with the shift and the loop registers; no load or store inside a round): squaring modulo `H`, `S(d) = d (d+1)/2 + d (d-1)/2 - (2d - 3) + (2d - 3) + (d - 2) + 2 d (d - 1)`, `S(16) = 750`, plus 4 of bit control; multiplication by `X + a` modulo `H`, `4 d`; gcd, at most `2 d - 1` eliminations, `(2 d - 1)(3 d + 9) + 2 (2 d + 1)` with the strips, the inversion `254 * 5 + 76 = 1,346` and `d`: `3,195` at `d = 16`. `R(d) = 68 + 3 + 253 (S(d) + 4) + 45 * 4 d + 1 + gcd(d) + 6`, non-decreasing in `d`; `R(16) = 68 + 3 + 190,762 + 2,880 + 1 + 3,195 + 6 = 196,915`. Row E charges every one of the 64 rounds at `d = 16`: `64 * 196,915 + 1,000 + 200 = 12,603,760`. The isolation bound of 9.4 holds for this procedure: a pair with distinct nonzero characters always lands on opposite sides of the kept factor.
