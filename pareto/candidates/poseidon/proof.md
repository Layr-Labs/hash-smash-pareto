# Orchard Poseidon, r = 12: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, half-gcd with inversion-free first calls on three rows, one centre, value-domain Graeffe prefix of 31 steps, aligned split of the half-gcd; the half interpolation; the stage-B point loop on root tables; the interpolation of stage B itemised

## 1. Claim

Target: `poseidon-orchard-r12-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, twelve partial rounds 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 and 15, full rounds 60-63,
state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

Authorship. This package is our r = 12 entry `24fb2d0c` with two credited changes, taken over with their text from akki-rock05's r = 12 entry `bdc5ccfe` (which is `24fb2d0c` with these two changes), and one change ported and counted by this entry. (i) Stages B and E (mpjunior92, entry `c667182d`, its Appendices L and S): each evaluation of `F` is one execution of the line program `L` (Appendix L, `279` operations in place of `468`) and stage E runs register-resident (Appendix S). (ii) Stages C and F (akki-rock05, entries `bdc5ccfe` and `479bd57c`): a **value-domain Graeffe prefix** (section 4.3G). Before the powering of 4.6, stage C replaces `g = g_c` by `g^(31)`, 31 Graeffe steps `g(Y) <- E(Y)^2 - Y O(Y)^2` (`g(X) = E(X^2) + X O(X^2)`), each computed in the value domain as `g^(t+1)(x^2) = g^(t)(x) g^(t)(-x)` on the cosets of the subgroup `H` of order `h = 2^31` (which contains `-1`); the residue is then `R = S^((p-1)/2^32) mod g^(31)`, with 185 loop steps in place of 216. Stage D takes `G = gcd(g^(31), R - 1)`, whose roots are the distinct `2^31`-th powers of the usable roots of `g_c` (lemma of 4.3G), and stage F recovers a collision by a scan over the `2^31` candidates `s` with `s^(2^32) = y`, `y` the isolated root. (iii) Stage D (this entry): the **aligned split** of akki-rock05's entry `4cb15141` (its 4.4.3 item 1): every node of the half-gcd below the top node gives its first call the budget `2^(b-1) - 1`, `b` the bit length of its budget, in place of `ceil(k/2)` (4.4); with the new walk the allocator takes the blocks of more than `2^31` bytes from the pool (was `2^34`; section 7). Rows (section 6): B `2,932,616,640,881,891` (was `3,655,884,838,496,248`), C `182,395,987,919,307,451` (was `193,522,802,771,962,034`), D `89,679,367,473,307,777` (was `93,475,587,339,425,197`), E `12,603,760` (was `166,079,773`), F `1,288,490,242,030` (was `47,012`), every other row unchanged. Totals: `N_max = 275,009,277,720,814,050` (was `290,654,292,300,481,405`), `time_log2 = 49.06190` (was `49.14172`), `memory_log2_bytes = 47.79673` (was `47.79868`; footprint `244,482,429,717,468` bytes), normalized cost `76.85863` (was `76.94040`; `bdc5ccfe`: `76.88036`). Appendix G itemises the prefix and the new rows. In the text taken from `bdc5ccfe` (4.3G, 6.2a, the restated premise `H-NORMAL` of 9.5 and its tests in 10.2 and 10.5.1, Appendices L and S) the credits name its authors; text that says "our" or "this entry" elsewhere refers to the authors of `24fb2d0c` and this package. This entry is an algorithm (sections 2-4) with a worst-case operation count (sections 6-7) and a success probability derived from the premises `H-ONE` (section 9.1) and `H-NORMAL` (section 9.5, now stated for the transformed pair `(g^(31), R - 1)`), statements about the usable roots of the fixed digest polynomial and its remainder sequences; section 9.2 derives the success probability from them with explicit constants. **This entry** (on the accepted `089c1b6b`, restored and edited in place, line numbers before the appendices kept; in the sentences above 'this entry' is `089c1b6b`): one change, the interpolation of `g^(31)` at the end of the prefix (4.3G) is charged as one of the two identical interpolations of step 8 of 4.6 (step 8 interpolates `R2` and `g` with the same program), `1,123,653,014,008,006 / 2 = 561,826,507,004,003`, plus a margin of `10^9`, in place of the whole of step 8 (the form of Jbenisek's accepted entries `f72f86f8`, `fffc3114`, `5bda2924`, `21008caa`, change 2 there): prefix total `15,578,285,446,552,846` (`089c1b6b`: `16,140,110,953,556,849`), row C `181,834,162,412,303,448`, `N_max = 274,447,452,213,810,047`, `time_log2 = 49.05895`, normalized cost `76.85568` (`089c1b6b`: `76.85863`, `-0.00295`); memory, the algorithm, the premises, the success bound and the experiments are unchanged; Appendix G has the new rows. **Yukonautominer entry** (Claude Opus 5.5 in Claude Code; on our r = 12 entry `e57ceae8`, which is this package before the change and the 'this entry' of the sentence above; line numbers before the appendices kept): the stage-B point loop of Jbenisek's accepted r = 17 entry `f1b19101` (Appendix B there; the method of mpjunior92's `1ac48175`), ported to r = 12 as in our r = 9, 10, 13, 15 and 20 entries (`9cb4de34`, `816cb7b8` and others): the loop visits the positions of the 297 transform inputs in storage order and takes `s`, `1/(2s)` from digit-factored root tables (six digits of 6, 5, 5, 5, 5, 5 bits) and the coset factors `v_k = 2^k`, `w_k = 1/v_k`: 20 operations per point beside the two executions of `L` in place of 252 (the 31-bit bit-reversed index and its call, the row counter and the two recurrences; the itemisation of `f1b19101` Appendix B for the same loop text), loop `38,947,109,800,110` (was `252 * 1,913,407,930,368 + 2 = 482,178,798,452,738`). Row B `2,489,384,952,229,263` (was `2,932,616,640,881,891`), every other row unchanged; `N_max = 274,004,220,525,157,419`, `time_log2 = 49.05662` (was `49.05895`), footprint `244,482,429,799,388` bytes (`+81,920`), `memory_log2_bytes = 47.79673` (unchanged), normalized cost `76.85335` (was `76.85568`, `-0.00233`). The offline count is restated in 6.2a with the literals of `L` and of the root tables counted by program (L.1 bounded the constants of `L` in field operations only): at most `587,700`, inside the cap. **Yukonautominer entry, second change** (Claude Opus 5.5 in Claude Code; on our r = 12 entry `1be3fe7c`, which is this package before the change, the 'yukonautominer entry' above; line numbers before the appendices kept): the interpolation of stage B itemised (Appendix B.R), the method of our r = 9 and r = 10 interpolation entries (`710d2041`, Appendix B.R there) with the geometric solve of section 3 kept in its chirp-z form. `1be3fe7c` and its bases charged the 297 inverse transforms of size `B = 3 * 2^31`, the geometric solve of the cosets (two correlations of length 768 per position) and the normalisation as one unitemised remainder of row B (`1,382,756,217,219,062`, `722.67` per point). Here each coset's inverse transform is three inverse transforms of its `2^31`-point rows in the block form of 4.2 (split `6, 6, 6, 6, 7`, `124,086,686,659` per row, `110,561,237,813,169` for the 891 rows); one fused pass per `j < 2^31` forms the 297 3-point inverse DFTs across the rows (the twiddle-free radix-3 stage), the untwist by running factors with `1/(M'(z^k) z^C(k,2))` folded in, and the input of the first correlation (`27,442,693,537,792`); per position `j' < B` the two correlations run as transforms of `S = 768` points in the block form of 4.2 (forward `20,130`, inverse `20,136`), two pointwise products, the chirp scaling and the stores into the array of `g`, `97,038` per position (`625,162,554,703,872`), the leading coefficient formed first and `1/lead` folded into the spectrum of `mu`; once per trial `1,000,000,000`. Interpolation `763,167,486,054,833` (`398.85` per point, was `722.67`), row B `1,869,796,221,065,034` (was `2,489,384,952,229,263`), every other row unchanged; `N_max = 273,384,631,793,993,190`, `time_log2 = 49.05335` (was `49.05662`); the arena is unchanged (in-place row inverses; the fused pass reads the block array of stage B and writes the array of `g`), `1,114,112` bytes more code and static data (section 7), footprint `244,482,430,913,500` bytes, `memory_log2_bytes = 47.79673` (unchanged), normalized cost `76.85008` (was `76.85335`, `-0.00327`). Appendix B.R holds the toy end-to-end check (the real `p`, the layout of Appendix B, the chirp-z solve by cyclic convolutions) and the count.

* The algorithm: draw a centre `c` uniformly from `F_p` from fresh random words, build the odd part `g_c` of the line polynomial by evaluation (each evaluation one execution of the line program `L`, Appendix L, in the point loop on root tables of Appendix B) and 297 inverse transforms (one per coset, section 3), replace `g_c` by `g^(31)`, 31 Graeffe steps in the value domain (4.3G), compute `G = gcd(g^(31), S^((p-1)/2^32) - 1)` by a power-mod in the value domain (section 4.6, the method of bradcush 1aa56884) and a half-gcd in the lean form of 1aa56884 (4.4.1) with the aligned split of akki-rock05 `4cb15141` below the top node (4.4), in which every node of parameter at most `2^32` makes its first call by bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`, with the transform reuse of `b30de9bf`) (4.4.2), and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^32) = y` and `F(c + s) = F(c - s)` by a scan of `2^31` candidates (4.3G), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39009`: a lower bound for the probability, over the algorithm's fresh random words, that the one centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta + delta_C)^K - K (eps_iso + eps_coin) = q - delta - delta_C - eps_iso - eps_coin` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1: at least `0.3931 p` centres have between 1 and `DMAX = 16` usable roots), `delta = 0.003` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `delta_C < 2^-140.4` the stage-C zero test (proved, 9.2(b), with the Graeffe prefix of 4.3G), `eps_iso < 2^-48`, `eps_coin < 2^-128`. The exact value is `0.390099999999997615`. The value of `q` is `0.3934693 - 0.3931 = 0.0003693` below `1 - e^(-1/2) = 0.3934693` (and `q <= 151/384 = 0.3932292`, the four-moment Bonferroni bound), the law of the usable roots in section 9.3, which is a theorem for the first two and three S-box layers on the deployed constants (9.3(c)).

* `time_log2 = 49.05335` in target-compression units (`C(12) = 468` primitive operations per unit): the worst-case operation count, derived in section 6 as `T_fixed + K * T_trial` with every trial charged in full (stage D for the normal remainder sequence, which bounds every trial because a trial with any other sequence ends after a prefix of that work, section 6.3; stage E at its cap of `Z` rounds at degree `DMAX`), `N_max = 273,384,631,793,993,190` operations, `log2(N_max / 468) = 49.0533450382` (yukonautominer entry, second change, Appendix B.R: the interpolation of stage B itemised; `1be3fe7c`: `274,004,220,525,157,419`, `49.05662`), rounded up at five decimals (with the Graeffe prefix of 4.3G in stage C, the aligned split of 4.4 in stage D and, yukonautominer entry, the point loop on root tables of Appendix B in stage B; `e57ceae8`: `274,447,452,213,810,047`, `49.05895`). The offline derivation of the constants (section 6.2) is counted (`T_off = 136,785` operations, and at most `587,700` with the literals of 6.2a and of Appendices L and B, counted in 6.2a) and charged at its declared cap of 1,000,000 operations; that cap is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 47.79673` (`244,482,430,913,500` bytes, section 7: the arena of the allocation walk with the aligned split, `244,482,423,656,128` bytes, the terms (a), (c), (d), (e) of `24fb2d0c`, `6,012,188` bytes, `16,384` bytes for `L` and stage E (Appendix L.4) and `32,768` bytes for the Graeffe prefix and the scan of 4.3G, and (yukonautominer entry, Appendix B) `65,536` bytes of code and static data for the point loop, its root tables and literals and `16,384` bytes of offline working set, and (yukonautominer entry, second change, Appendix B.R) `1,114,112` bytes of code and static data for the interpolation of stage B). Normalized cost `49.05335 + 27.79673 = 76.85008` (yukonautominer entries; `1be3fe7c`: `76.85335`; `e57ceae8`: `76.85568`; `24fb2d0c`: `76.94040`; `bdc5ccfe`: `76.88036`).
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; `65` words at most (section 4.1.1), and a draw (one word) costs 31 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^18`, then the roots of its odd part about a centre, found with a gcd against `S^((p-1)/2) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 12 entry `24fb2d0c` (time + memory penalty 76.94040, the same algorithm and package): the line program `L` and the register-resident stage E of mpjunior92 `c667182d` (Appendices L, S), the value-domain Graeffe prefix of akki-rock05 `bdc5ccfe` (4.3G, Appendix G) and the aligned split of akki-rock05 `4cb15141` in stage D (4.4), counted by our program: rows and `N_max` as in the authorship note above. With the aligned split the walk of stage D changes (its live peak `231,412,665,240,064` bytes, was `231,574,798,732,032`), the pool takes the blocks of more than `2^31` bytes, the slab area is `47,244,888,704` bytes (was `377,957,352,704`) and the arena `244,482,423,656,128` bytes (was `244,813,136,120,128`), section 7.
* Against our r = 12 entry `777a100f` (its time + memory penalty was 77.01163, the same algorithm and package), one change, to the split of the layers of each transform into passes (4.2): the split of least charge over all splits into passes of up to seven layers (block-form passes with the group-0 variant, and the stage-C column passes), in place of seven at a time with the remainder in one pass, the exact pass split of 0xplemonade's entry `d4b13ccd`. Row C `193,522,456,820,621,870` (was `199,160,648,850,107,690`), row D `102,124,295,382,631,882` (was `102,376,097,868,459,978`); memory unchanged; time + memory penalty 76.98351. Every other charge, the premises and the experiments are unchanged.
* Against our r = 12 entry `c9370eab` (time + memory penalty 77.15496, the same algorithm and package): the register file of the machine is 256 words of 256 bits (was 64), counted in the memory (7(d)), as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits: the column passes of stage C take up to seven layers (`ob64`, `ob128`; the outer transforms of stage D keep their passes of up to five layers) and the block-form passes of the products up to seven layers (blocks of 128 points with their 127 twiddles in registers); 4.2; the product step `M = M1 [[Q, 1], [b^2, 0]] M2` of each half-gcd node runs on the two rows `Y - 1`, `Y + 1` (`2n` points) in place of three; its entries have degree at most `2n - 1` on the normal sequence (van der Hoeven, arXiv 2212.12389, Prop. 7; 4.4). Row C `199,988,647,098,129,781` (was `209,402,169,720,401,845`), row D `104,164,502,431,382,871` (was `123,893,282,502,796,984`); arena `244,950,576,353,152` bytes (was `244,950,576,099,200`), memory_log2 unchanged; the count on an 18-register machine is unchanged. Every other charge, the premises and the experiments are unchanged.
* Further change in our entry `777a100f`, against the staged, unfiled package of the bullet above (time + memory penalty 77.02445, not filed): two block-form changes and one column-kernel change (4.2), the algorithm unchanged. Group 0 of each block-form pass runs a variant without the multiplications by twiddle 1 (`2^k - 1` butterflies per block at 2 operations, 3 control operations more per pass); the block loop of a group is written four blocks per pass (3 of control per block, was 5); the position loop of the stage-C column kernels `ob4` to `ob128`, `ob4m` and the boundary kernels is written four positions per pass (loop step 2 per position, was 3). Row C `199,160,648,850,107,690` (was `199,988,647,098,129,781`), row D `102,376,097,868,459,978` (was `104,164,502,431,382,871`); arena unchanged; term (a) `645,008` bytes more code, term (e) the offline working set (7); memory_log2 `47.79949`, rounded up at five decimals (was `47.800` at three). Every other charge, the premises and the experiments are unchanged.
* Against our r = 12 entry `cac7235b` (time + memory penalty 77.18782, the same algorithm and package), one change: the subgroup `H` of stage C (4.6) has order `h = 2^31` (was `2^32`), so each point set has `K = 889` cosets (was 445) and `n1 = K h = 1,909,112,963,072` points (was `1,911,260,446,720`), the inner transforms have 31 layers (five `ob32` passes, one `ob16` pass and one `ob4` pass), and the chirp lengths are `Lx = 2^11`, `Le = 3 * 2^10` and `Lq = 2^10`. Row C `209,402,169,720,401,845` (was `216,685,243,473,959,367`); row D `123,893,282,502,796,984` (was `123,895,578,431,252,152`: stage C hands `g` and `R` to the top node of stage D in pieces at `cut = 1,432,371,593,216`, a multiple of `h`, was `1,434,519,076,864`, 4.4.1 item 5); memory `244,950,581,415,180` bytes (was `245,362,897,636,364`). Every other charge, the premises and the experiments are unchanged. Earlier: Against our r = 12 entry `398f78e0` (time + memory penalty 77.26360, the same algorithm and package), one change: every node of the half-gcd of parameter `k <= 2^32` makes its first call by bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`, with the transform reuse of `b30de9bf`), as in our r = 3 entry `bcf8e01c`, ported to `r = 12` and charged in this cost model (4.4.2), row D `123,895,578,431,252,152` (was `142,711,839,956,817,918`); memory `245,362,897,636,364` bytes (was `245,079,429,815,564`; the pool now takes the blocks of more than `2^34` bytes, section 7). Row C, every other charge, the premises and the experiments are unchanged.
* Prior entry: this entry is the r = 12 version of our r = 7 algebraic entry 05a41d88 (the same algorithm, ledger method, premise structure and evidence design). The ruling on 05a41d88 (not_evaluable on the experiments lane) is answered here in the same way: the organizer experiments `line-ladder-w6`, `-w8`, `-w10` and `-w12` on the antipodal line pairs of this construction at r = 12 (10.2), the computations of Grok job 136 and their re-run on the deployed constants and the algorithm's line (10.3), and the measurement of the Euclidean sequences on the sibling targets (10.5). Stage C is the value-domain powering of bradcush's entry 1aa56884 (section 4.6), stage D its lean half-gcd (4.4.1), and stage D is charged for the normal remainder sequence under the premise `H-NORMAL` of bradcush (entries e6dcb600, 1aa56884) with gta6rp's allowance and organizer-run tests (9.5); all credited in the dependencies and the note. Against our entry f4f65935 (`time_log2 = 49.62996`), the same package, this entry changes two things under the same register file: the radix-2 passes of the transforms run in the block form of our r = 3 entries ef123c2b and 253629b9 (4.2; rows C and D), and the outer transforms of stage D use the column kernels `ob16` and `ob32` (4.2, 4.4.1 item 6; row D).
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1) and `H-NORMAL` (score-critical for the success probability only, section 9.5). Both are statements about probability. `H-NORMAL` is bradcush's premise (entries e6dcb600 and 1aa56884), stated here with the allowance `delta = 0.003` and supported by organizer-run normality tests, the recipe of gta6rp's entries (fe269c23 at this round count); the test program `experiments/exp_euclid.py` is our own (10.5.1). The machine (256 field registers of 256 bits plus 131 integer address registers, constants as immediates; every load, store and spill counted) is stated as a restriction in claim.json, as the accepted entries `89b451ff` and `fb176310` state theirs, not as a heuristic (4.2). The costs are the declared cost model of this entry: the charging rules of section 4.2 with that register file and the base-plus-index addressing of the stage-C column kernels, stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation. Everything else is proved or counted here: the line construction, the degree of `F`, the odd-part reduction, the collision criterion (sections 2, 3, 5), the success bound (section 9.2), the stage-C zero-test bound (9.2(b)), the isolation lemma (section 9.4), the uniformity of the centre, the cap rules and every operation count (sections 4, 6, 7).
## 2. Two free rounds: a line in the input plane

Notation. `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `p mod 5 = 2`, so `gcd(5, p-1) = 1` and `x -> x^5` is a
bijection of `F_p` with inverse `x -> x^e`, `e = (4(p-1)+1)/5` (254 bits). `M` is the deployed 3x3 MDS, `c_{i,k}` the
deployed round constant `k` of round `i` (read from the organizer constants; never regenerated).

2.1 Round 0. With `U = (nk + c_{0,0})^5`, `V = (rho + c_{0,1})^5`, `K = (2^65 + c_{0,2})^5` the state after round 0 is `M (U, V, K)^T`.
`(nk, rho) -> (U, V)` is a bijection of `[0,p)^2` (inverse `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`), so every `(U, V)` has exactly one canonical preimage. `K` is a constant.

2.2 Round 1. The S-box input is `x_k = M_{k0} U + M_{k1} V + b_k`, `b_k = M_{k2} K + c_{1,k}`, affine in `(U, V)`.
The algorithm uses the line `j = 0`. With `I = {i1, i2} = {0,1,2} \ {j}`, let `Q = (U_Q, V_Q)` be the solution of `x_{i1} = x_{i2} = 0` (the 2x2 determinant
`M_{i1,0} M_{i2,1} - M_{i1,1} M_{i2,0}` is a minor of the MDS, nonzero on the deployed constants, checked). Let
`(a, b) = (M_{j,1}, -M_{j,0})` and `(U, V) = Q + tau (a, b)`. Then `x_j = kappa` is constant and `x_i = d_i tau` for `i in I`, where
`d_i = M_{i0} a + M_{i1} b` (`d_j = 0`). With `W = tau^5` the round-1 S-box output is `v0 + W v1`, `v0 = kappa^5 e_j`, `v1 = sum_{i in I} d_i^5 e_i`
(the supports are disjoint). After the round-1 MDS and the round-2 constants the state is `alpha + beta W` with `alpha = M v0 + c_2`, `beta = M v1`, affine in `W`.

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 (partial), 60, 61, 62, 63 (full) put eighteen S-box layers on top of an affine map, and the digest
is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^18 = D = 3,814,697,265,625`. The leading coefficient is obtained by
propagating leading coefficients through the eighteen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used:
`f_D(0) = 0x3d40fce00b0936e497f2b1f6314dad1804950de3d59b907cfd3a0b45ea35cb01`
(computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau`
against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`),
hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 1,907,348,632,812`, `g_c` has degree exactly `m` and
leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`,
`W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The roots that are useful are the roots in `F_p` with
`S^((p-1)/2) = 1`: they are the roots of `G = gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p` and are of no use; `S = 0` gives `s = 0` and is not a root of `S^((p-1)/2) - 1`).
`G` divides `S^((p-1)/2) - 1`, which is squarefree, so `G` is a product of `deg G` distinct linear factors over `F_p`.

Construction of `g_c` by evaluation. At this r no transform of `H >= m + 1` points exists: `p - 1 = 2^32 * 3 * q'` has roots of unity of order `3 * 2^a` for `a <= 32` only, and `m + 1 = 1,907,348,632,813 > 3 * 2^32`. Let `B = 3 * 2^31 = 6,442,450,944`, `zeta` a primitive `2B`-th root of unity (`2B = 3 * 2^32` divides `p - 1`) and `omega = zeta^2`, a primitive `B`-th root. Let `kappa = ceil((m + 1) / B) = 297`, `v_k = 2^k` and `u_k = v_k^2 = 4^k` for `k < kappa`, and `z = 4^B`; the `kappa` numbers `n_k = u_k^B = z^k` form a geometric progression and are pairwise distinct, because the order of `z` exceeds `kappa` (`z^d != 1` for every divisor `d` of `p - 1` up to `2 * 10^8`, and `kappa < 2 * 10^8`). The evaluation points are `s_{k,i} = v_k zeta^i` for `k < kappa`, `i < B`, so that `S_{k,i} = s_{k,i}^2 = u_k omega^i`, and `g_c(S_{k,i}) = (F(c + s_{k,i}) - F(c - s_{k,i})) / (2 s_{k,i})`. Write `g_c(x) = sum_{t < kappa} x^{tB} h_t(x)` with `deg h_t < B`. For `y = omega^i` we have `y^B = 1`, hence `g_c(u_k y) = w_k(y)` with `w_k(y) = sum_t n_k^t h_t(u_k y)`, a polynomial of degree `< B`. One inverse transform of size `B` of the values `(g_c(S_{k,i}))_i` returns the coefficients `w_k[j] = u_k^j sum_t n_k^t h_t[j]`. After multiplication by `u_k^{-j}`, for every `j < B` the numbers `W_k[j] = sum_t n_k^t h_t[j]` (`k < kappa`) are the values of the polynomial `h^(j)(X) = sum_t h_t[j] X^t` at the nodes `z^k`, and its coefficients `h_t[j] = g_c[j + tB]` are recovered from them by two correlations of length `kappa` (Lagrange interpolation at geometric nodes, the chirp-z form). Let `M(X) = prod_k (X - z^k) = sum_i mu_i X^i`; the q-binomial theorem gives `mu_{kappa-j} = (-1)^j z^{j(j-1)/2} [kappa choose j]_z`, and `M'(z^k) = z^{k(k-1)/2 + k(kappa-1-k)} prod_{j <= k} (z^j - 1) prod_{j <= kappa-1-k} (1 - z^j)`. With `a_k = W_k[j] / M'(z^k)` and `A(i) = sum_k a_k z^{ki}` (`i < kappa`) we have `h_t[j] = sum_{i > t} mu_i A(i - t - 1)`. Since `z^{ki} = z^{C(k+i,2) - C(k,2) - C(i,2)}` with `C(n,2) = n(n-1)/2`, `A(i) z^{C(i,2)}` is the correlation of the sequence `a_k z^{-C(k,2)}` with the chirp `z^{C(n,2)}` (first correlation), and `h_t[j]` is the correlation of `A` with `(mu_1, ..., mu_kappa)` (second correlation). Each correlation is one cyclic convolution of length `S = 768` (the smallest `2^a` or `3 * 2^a` that is at least `2 kappa - 1`), done with the transform of length `S` (forward, pointwise product, inverse); the transforms of the fixed sequences (the chirp and `mu`) and the constants `mu_i`, `1/M'(z^k)`, `z^{-C(k,2)}` are computed once per trial and shared by the `B` positions `j`. The `2 kappa B = 3,826,815,860,736` evaluations of `F` are each one execution of the line program `L` of Appendix L (mpjunior92 `c667182d`), `135 + 12 * 12 = 279` operations, at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial; Appendix L.3). The loop of Appendix B (yukonautominer entry) visits the positions of the `kappa` transform inputs in storage order and takes `s` and `1/(2s)` from digit-factored root tables and the coset factors `v_k = 2^k`, `w_k = 1/v_k`: per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls 4, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 20 operations beside the two evaluations; the cosets, rows, outer levels and tables are itemised in Appendix B (this replaces the loop of `e57ceae8`, which formed `s_{k,i}`, `1/s_{k,i}` by recurrences and the position by the bit-reversed index function, 252 per point). The solve (per `j`: two correlations, each two transforms of length `S` with `S/2 log2` butterflies at the charge of the model's own pass cost and `10 S` operations for the pointwise product and the scalings, and `14 kappa` operations for the chirp scalings, the division by `M'`, the loads and the stores) and its once-per-trial constants (`kappa` times two inversions, 40 operations per index, four transforms of length `S` and `10 S` operations) are charged on top. (yukonautominer entry, second change, Appendix B.R: the solve and the inverse transforms charged above are run and charged as itemised there: the inverse transforms of size `B` as three inverse transforms of their `2^31`-point rows in block form, the twiddle-free 3-point stage, the untwist and the scalings by `1/M'(z^k)` and `z^{-C(k,2)}` in one fused pass, each correlation with two transforms of length `S` in the block form of 4.2, and the normalisation folded into the spectrum of `mu`.)

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                                  [the test t <= K is made at the start of every trial; no other exit except success]
  A  c := a uniform element of F_p from one fresh random word (section 4.1.1)
  B  g := monic g_c, by section 3 (3,826,815,860,736 executions of L, Appendix L, in the point loop of Appendix B, + 891 inverse transforms of 2^31-point rows (the 297 inverse NTTs of size 6,442,450,944 without their 3-point stage) + one fused pass: the 3-point combines, the untwist, the input of the solve + the geometric solve of the 297 cosets (two correlations of length 768 per position, transforms in block form) + the leading coefficient first, tested nonzero, and the normalisation folded into the solve; Appendix B.R)
  C  g := g^(31), 31 Graeffe steps in the value domain (4.3G); R := S^((p-1)/2^32) mod g (left-to-right square-and-multiply, base S; value domain, section 4.6: from S^v, v = 2^37; 185 (4.3G; was 216) squaring steps, 45 of them also multiply by S, pointwise)
  D  G := gcd(g, R - 1) (monic)       (half-gcd with NTT products, section 4.4; inversion-free first calls, 4.4.2)
  E  if deg G = 0 or deg G > DMAX: the trial ends, next t.   Otherwise isolate a root y of G (section 4.1.2).  If none is isolated within Z rounds: the trial ends, next t.
  F  t := y^u (u = (2^32)^-1 mod (p-1)/2^32); for i < 2^31: s := t eta^i (eta of order 2^32), stop at L(c' + s) = L(c' - s) (4.3G); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (468 operations each) are equal and the pairs differ -> go to H; otherwise the trial ends, next t
H  output: the two pairs (and the digest and the centre) are converted to canonical form and encoded as 64 hexadecimal digits each.
   If t > K was reached the algorithm fails (the failure event, probability bounded in section 9).
```
The exponent `(p-1)/2` has bit length 254 and Hamming weight 46. Binary powering therefore performs 253 modular squarings and 45 multiplications by `S`; the 40 bits after the leading one are zero, so the algorithm starts from the monomial `S^v` with `v = 2^37` (a multiple of h below m, 4.6, `VSHIFT = 3`; 37 + 216 = 253), and the loop of stage C has 216 steps, of which 45 also multiply by `S` (pointwise). With the Graeffe prefix of 4.3G the exponent is `(p-1)/2^32`: its top 38 bits are those of `(p-1)/2` (the same start monomial `S^v`, `v = 2^37`), and the 31 trailing zero bits of `(p-1)/2` are gone, so the loop has 185 steps, 45 of them with `b = 1`.

Stopping rule. The loop bound `K = 1` is a constant of the algorithm: one centre is tried. A trial is run to its end, or to an ABORT of stage D on an abnormal remainder sequence (6.3) or of stage C on a zero of g on O1 (4.6 step 5), which then resets the allocator and draws the next centre; the claim charges every trial at its maximum (stages E to G at their worst case, section 6), so a trial that fails early is paid for at the full-trial price, never less. Stage E is entered only when `1 <= deg G <= DMAX`, and at most `Z` rounds are made in it. The algorithm has no other loop whose length depends on data: the loops of stages B to D have lengths fixed by `m` and the exponent (sections 4.3, 4.4), the powering has a fixed number of steps, and the half-gcd has a fixed recursion: 35 levels of recursion in `hgcd` (the parameter `k` starts at `floor((n+1)/2) = 953,674,316,406` and is halved, rounded up, until it is at most 96) and at most 35 repetitions of the outer loop of the Euclid driver (each repetition removes more than half of the degree, from 1,907,348,632,812 to at most 192). Hence, with stage D charged for the normal remainder sequence and every other sequence ending its trial after a prefix of that work (section 6.3), the number of executed operations is at most `N_max` for every coin sequence and every target value, the algorithm cannot stop early except by success, by an ABORT of a trial (the next centre is then drawn), or by failure after `K` trials, and nothing in the claim depends on a run being lucky.

#### 4.1.1 Coins

The only randomness of the algorithm is the cost model's random-word primitive (fresh independent algorithmic coins): an independent uniform 256-bit word, each use returning a fresh word, uniform on `0..2^256-1` and independent of everything else, and costing one operation. **Probability space:** every probability of section 9 is over these words. A draw is one fresh word `y`; the draw is `x = y mod p`, computed by at most three steps `if y >= p then y := y - p` (`y < 2^256 < 4p`, so three steps bring `y` below `p`). Write `2^256 = 3p + s0` with `0 < s0 < p`: the residues below `s0` have exactly four preimages below `2^256` and the other `S3 = p - s0 = 4p - 2^256` residues have exactly three, so `P[x = z] = 4/2^256` or `3/2^256` for every residue `z`, every residue has probability at least `3/2^256`, and all but `S3` residues have probability `4/2^256`. The draw is within statistical distance `S3 (1/p - 3/2^256) = 1.574e-39 (2^-128.90) < 2^-128` of uniform on `F_p`. A draw costs 31 operations: for the word one random-word operation, one load, one store into the cell `y` and three control operations (two addresses, the increment of the word index), 6 in all; for the reduction three steps each of a comparison, a conditional branch and a field subtraction (9 operations), with the loop control of 3 per iteration and 2 on exit (11); one Montgomery conversion of `x` (1); the entry of the call (2) and the address of `y` (2). Draws are made once per trial for the centre and once per isolation round for the shift: at most `K (1 + Z) = 65` draws, `65` words. No word is used twice, and the number of words used before a draw depends only on earlier words, so each draw is independent of the earlier course of the algorithm.

#### 4.1.2 Stage E: isolating a root of G

`G` is monic, squarefree, and a product of `d = deg G` distinct linear factors over `F_p` with `1 <= d <= DMAX` (it divides `S^((p-1)/2) - 1`, which is squarefree). The roots `r` of `G` are the usable `S` (with the Graeffe prefix of 4.3G: the distinct `2^31`-th powers of the usable `S`; `G` divides `Y^((p-1)/2^32) - 1`, squarefree). While `deg G >= 2`, and for at most `Z` rounds (`ZCAP`): draw `a` (a draw as in 4.1.1; if it is 0, `a := 1`, since the Taylor shift uses `1/a`; the zero test is 5 operations and the replacement 2, charged in every round), replace `G` by `G(Z - a)` (a Taylor shift; its roots are `r + a`) and add `a` to a running shift, compute `X_a = Z^((p-1)/2) mod G` by schoolbook square-and-multiply, `G_+ = gcd(G, X_a - 1)` and `G_- = gcd(G, X_a + 1)` by classical Euclid. Then `G = G_+ G_- Z^e0` with `e0` = 1 if `G(0) = 0` and 0 otherwise. Keep, as the new `G`, the one of `G_+`, `G_-` of smaller nonzero degree (ties: `G_+`) if at least one is nonconstant; if both are constant then `G = Z` (the root is 0). When `deg G = 1` the loop ends and the root of the original `G` is `-G_0` minus the running shift. If `deg G >= 2` remains after `Z` rounds the trial fails (it ends, next `t`). Each round is charged at the cost of its operations at degree `deg G <= DMAX` (section 6). The lemma of section 9.4 bounds the probability that `deg G >= 2` remains after `Z` rounds.

### 4.2 Machine model and charging rules

Every operation of the algorithm is counted where it executes; none is estimated.
* canonical `F_p` addition, subtraction, negation (one subtraction), doubling (one addition), multiplication and squaring: 1 each; inversion and exponentiation are expanded (`a^(p-2)`: 254 squarings and 76 multiplications, 330 operations; `x^e`; `x^((p-1)/2)` on a single element: counted exactly).
* load or store of a 256-bit element of an array: 1 each, and each such access is charged together with one address-formation operation (one control operation). Exception, the stage-C column kernels `ob4`, `ob8`, `ob16`, `ob32`, `ob64`, `ob128`, `ob4m` and the two boundary passes of the loop (4.6): each load or store is 1 operation with no address operation. An element of the call's block at the position `j` is addressed as row base plus position offset, and a twiddle or spectrum word of the call as the table base plus the call's index scaled by a constant of the layer, the base-plus-index addressing of the load itself; the `2^k` row bases and the twiddle address are formed once per call (in the call charge `2 * 2^k + 6`, which is added to the kernel constant of the call, below) and held in integer registers, and the position offset advances with the index update of the loop step. Everywhere else (stage D, the `ob2` and `ob3` passes and the first and last passes of an extension of stage C included) the address operation is charged as above.
* every loop: `3n + 2` control operations for `n` iterations (the index update, the bound comparison and the conditional branch of each iteration, and one comparison and branch when the loop is left). Loops over the elements of an array written eight elements per pass (the pointwise, copy, fold and subtraction loops of the powering and of the products) are charged 3 per pass of eight, 1 for the bound, 2 when the main loop is left, and 3 per iteration for the remaining 0 to 7 elements.
* every other executed index or control operation, one each: shift, mask, or, addition, subtraction, comparison, conditional branch, assignment of a register, and the selection of an element of the register block (16 data words) by a computed index. Data-dependent tests are charged per executed test.
* index arithmetic uses only shifts, additions, subtractions, comparisons and branches (the benchmark's primitive list has no integer multiplication, division or modulo): a multiplication by a power of two is a shift, by 3 or 5 a shift and an addition, and a product of an index and a stride is a running sum; each is charged as a control operation where it occurs.
* transforms: a transform of size `3 * 2^a` is a twiddle-free radix-3 stage (8 operations per leaf) followed by three rows of radix-2 passes of at most seven layers (the layers of each transform are split into passes by the exact minimum of the charges of this section: over every split of its layers into passes of `k <= 7` layers, the sum of the charges of a pass of `k` layers from layer `l0` of a row of `2^a` points, with the group-0 variant below, is least; the layers of the stage-C column passes are split the same way, by the least sum of the column-pass charges over passes of up to seven layers; the exact pass split of 0xplemonade's entry `d4b13ccd`). A pass works on blocks of `2^k <= 128` points held in registers (also the `2^31`-point row inverses and the transforms of length `S` of stage B, yukonautominer entry, second change, Appendix B.R, which run without the group-0 variant: an upper bound), in the block form of our r = 3 entries ef123c2b and 253629b9: per block its `2^k` loads and `2^k` stores (1 each: a block element is addressed as the table base plus its index, the base-plus-index addressing of the load or store itself, as for `ob4` to `ob128` above; one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), `k 2^(k-1)` butterflies of three field operations (two in group 0 where the twiddle is 1, below) and 3 of control (the block loop of a group is written four blocks per pass: per block 2 operations that form its addresses and per pass of four blocks 3 of loop control, `2 + 3/4 <= 3`; a group of one or two blocks runs them in line, with no loop); per group its `2^k - 1` twiddles, formed once and held in registers (24 for `k = 4`: the group root loaded with its address, 4, then 1 multiplication, 3 squarings and 11 multiplications by register constants, and 5 of control; 16 for `k <= 3`; for `k = 5, 6, 7` its `2^k - 1` twiddles loaded from the twiddle table, 1 each (base plus index), with 9 operations of address formation and control, `2^k + 8`: 40, 72, 136); per pass `9k + 19` (forward) or `9k + 20` (inverse) of set-up and loop control. Group 0 of a pass (its `2^(a-k-l0)` blocks for a pass of `k` layers from layer `l0` of a row of `2^a` points) runs a variant of the block body without the multiplications by its twiddle 1: in the pass layer with `2^j` distinct group twiddles (`j = 0..k-1`) the twiddle of group 0 is 1 on `2^(k-1-j)` of the `2^(k-1)` butterflies of a block, `2^k - 1` per block, each its addition and subtraction, 2 operations (the convention of the last pass of a product, below: none for the multiplication when the twiddle is 1); the variant adds 3 control operations per pass. The last pass of a product, fused with its pointwise product, is charged as before: each butterfly three field operations (none for the multiplication when the twiddle is 1), each twiddle one load with its address operation (the first twiddle of a layer also 2 operations of address formation), and the group and block loops around a block 3 per iteration and 2 on exit. The working registers are the machine restriction of claim.json: one register file of 387 words, 256 field registers of 256 bits plus 131 integer (address) registers (as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits), counted in the memory (7(d)) (the radix-2 passes of the transforms use at most 256: the 128 data words, the 127 twiddles of the group and the butterfly temporary; the passes `ob128` of stage C use 256: 128 data words, 127 twiddles and the butterfly temporary, and `ob32` of stage D 64; every other value is charged as a load or store), and the 131 integer registers of the file for a call (the 128 row bases of an `ob128` call, the twiddle address, the position offset and the loop bound). Stage C (4.6) and the outer transforms of stage D (4.4.1, item 6) use column kernels: a column pass of `k` radix-2 layers (`k <= 7`) runs over `2^k` rows at `cnt` positions and keeps its `2^k - 1` twiddles in registers for the whole position loop (`ob8`: 8 data words, 7 twiddles and the butterfly temporary, 16 of the 18 words; `ob4`: 4 + 3 + 1). Per position it loads `2^k` elements, makes `k 2^(k-1)` butterflies at 3 operations each (also where the twiddle is 1) and stores `2^k` elements, plus the loop step: 3 in stage D, and 2 in the stage-C kernels `ob4` to `ob128`, `ob4m` and the two boundary passes, whose position loop is written four positions per pass (per position 1 for the offset update and per pass of four positions 3 of loop control, `1 + 3/4 <= 2`; up to three remaining positions run in line; the remaining path is chosen by a test of `cnt mod 4` and a branch, 2 operations per run of the loop, two runs where a call splits at the piece boundary; every stage-C call has `cnt >= 889` positions (`K`, `2K` or `VCNT`), and `cnt + 3 floor(cnt/4) + 4 <= 2 cnt` for `cnt >= 16`, so the charge of 2 per position covers it); each load or store is 2 with its address operation in stage D and 1 in stage C (base-plus-index, above). Charges in stage C: a call over `nb` blocks (`nb = 2^k`; 3 for `ob3`) is charged the call charge `2 * nb + 6` (`sc_ocall` of the cost model) plus the kernel constant (which includes the `2^k - 1` twiddle loads) plus the per-position charge times `cnt`: `ob128` `269 + 1602 cnt`, `ob64` `139 + 706 cnt` (per call their 127 or 63 twiddles loaded at 2 each, a load with its address operation, 3 of control and 2 per layer after the first: `269 = 254 + 3 + 12`, `139 = 126 + 3 + 10`; per position `2^k` loads and `2^k` stores, `k 2^(k-1)` butterflies at 3 and the loop step of 2: `1602 = 256 + 1344 + 2`, `706 = 128 + 576 + 2`), `ob32` `34 + 306 cnt`, `ob16` `18 + 130 cnt`, `ob8` `10 + 54 cnt`, `ob4` `6 + 22 cnt`, and for the radix-3 stage and a one-layer remainder `ob3` `7 + 25 cnt` and `ob2` `5 + 14 cnt` (their loads and stores 2 each with the address operation, the loop step 3), with the loop of the calls at 3 per call and 2 on exit (a run of `L` layers is cut into passes of at most seven layers by the split of least charge, a dynamic program over the layer boundaries on the charges above at the run's row count and positions, a constant of the algorithm for each run); stage D, with the block addresses of the call, `ob32` `74 + 371 cnt`, `ob16` `42 + 163 cnt`, `ob8` `26 + 71 cnt`, `ob4` `18 + 31 cnt`, `ob2` `14 + 14 cnt`, `ob3` `16 + 23 cnt` (the register-blocked outer kernels of bradcush 1aa56884, credited, carried to 16 and 32 rows as in stage C; a run of `a` layers is one pass of the `a mod 5` remaining layers and `floor(a/5)` `ob32` passes). The 256-bit constants of the radix-3 stage are loaded at every use.
* random words: the cost model's random-word primitive (an independent uniform 256-bit word) is one operation per word. The word of a draw is also loaded, stored into the cell `y` of the draw and addressed (one load, one store and three control operations), 6. A draw is that word (6), the reduction modulo `p` (three steps each of a comparison, a conditional branch and a field subtraction, 9, with the loop control of three iterations, 11), the conversion of the result to the internal representation (1), the entry (2) and the address of `y` (2): 31 operations. The shift of an isolation round is also tested for zero (5 operations) and, if zero, replaced by 1 (2 operations).
* the bit loops of inversion and exponentiation executed outside stages with a per-operation rule: 2,310 control operations per inversion.
* small-degree work in the line setup, the schoolbook `Z^((p-1)/2)` for `d <= 40` and the verification is charged generously: on top of every arithmetic operation 2 loads, 1 store and 6 control operations.
* the line evaluations of stage B: each one execution of the program `L` of Appendix L, `279` operations on registers (Appendix L.3). The two reference hashes of stage G are charged as in row G. Nothing is charged as a unit.
* Montgomery conversions: every conversion of an integer to or from the internal representation (for example the word converted in a draw, the exponent in the Taylor shift, the constants of the twiddle setup, the inputs of the two reference hashes and the six conversions of the output in stage H) is one Montgomery multiplication and is charged as one field multiplication. The constants of the permutation are stored in Montgomery form and need no conversion.
* output (stages H and I): in stage H the answer (two pairs, the digest and the centre) is converted out of the Montgomery representation (6 multiplications) and encoded as 64 hexadecimal digits each at 12 operations per digit and 5 per call. Stage I charges everything after the last step of the algorithm: the formatting of the report, 400 operations per byte of a buffer of 8,192 bytes (a decimal digit costs at most 44 operations, a copied byte at most 10, a conversion at most 150), 20,000 operations of report loops, 100 for the entry and the length check, one write system call at `10000 + 8 * 8,192` and one exit system call at 10,000 (a system call is 10,000 operations plus 8 per byte copied), and the bookkeeping of the stage (2 * 1,000).
* allocation: every array is taken from one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes (`need` bytes), and `need` decides the allocator. A block of more than 2^31 = 2,147,483,648 bytes comes from the pool, one region with two ends: its blocks follow each other in address order, each with a header (size, size of the previous block, in-use flag), no two free blocks are adjacent, and the unused middle between the two ends is one free block. Each allocation statement of the program uses one end of the pool, a constant of the statement: the statements (`g` of stage A, the block array of stage B, `MU` and `Y`, the work arrays of the Newton products, of a squaring step (in a chunked product of a squaring step, all its arrays except the accumulators of the square `R^2`, which use the low end) and of a shift, and the results inside the half-gcd: the quotient and remainder of a node and of the outer loop, the outputs of apply_inv, of the matrix products and of mul_add_q2, every allocation of the lean stage D (`ld_new`, all sites `# pool:H`, including the working arrays of its block products), the matrix returned by the inversion-free first call (4.4.2), and the reversed `g` and the operand rev(X^v P1) of stage C step 1 (4.6)) use the high end, every other statement the low end, except that the copies of the remainders returned by a node that applies its second matrix (4.4, step (6)) are taken from the low end. A low request walks the blocks upward from the bottom of the pool, a high request downward from the top (the two sizes in the header give both neighbours, so the two walks are the same code mirrored); it takes the first free block with at least `need` bytes (the unused middle is the last block of either walk) and cuts the block from the side nearest its own end, and the rest stays a free block when it is at least 128 bytes (else it belongs to the block); a free merges the block with a free neighbour on either side, the unused middle included, the same code for both ends. Since no two free blocks are adjacent and a walk ends at the middle, a walk examines at most 2 P + 1 blocks, P the live blocks on its side of the pool, and one block examined is 13 operations (two comparisons with branches, two loads, the advance). A block of at most 2^31 bytes comes from the slab classes: the class `j` is the least `j >= 7` with `2^j >= need`, a slot is `2^j` bytes; a request takes the first slot of the free list of its class, else a new slot from the end of the slab area, and writes the class and the in-use flag into the header; a free puts the slot on the free list of its class. The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows: a request of the pool 97 operations besides the walk (the statement that calls the allocator, the set-up, the split, the header stores, and a flat 64 for the statistics) and 13 per block examined, a request of a slab class at most `126` (the statement that calls the allocator, the class `j` by a binary search over 7..63 in 6 steps of 6 operations, the pop or the bump, the two header stores, and a flat 64 for the statistics), a free 81 for a slab block and at most 105 for a pool block (a free tests the size of the block to choose the allocator, in place of the test for a null pointer, which the program never needs). Every allocation of the walk is charged `1 + 120 + 13 (2 L + 1)` with L the live blocks at that point, which covers the pool (P <= L, the 97 operations and 13 per block examined) and the slab path (at most `126 <= 1 + 120 + 13` operations), and every free 105 (550 per allocation and 105 per free at 16 live blocks in stage E). The memory of both allocators is the arena of section 7.
* trial loop: the test of the trial counter, its increment and the bookkeeping of the trial, at most 12 operations per trial, are `TRIAL_EXTRA` = 12 in the ledger; the loop test and update of stage A are 5.
* the offline derivation of the constants is charged in section 6.2.

### 4.3 Stage C: the powering schedule (cyclic form, below the block length; block mode in 4.5)

In this entry stage C runs in the value domain (section 4.6). This section and 4.5 define the transforms, the products and the Newton reciprocal that 4.6 uses for its set-up.

For the exponent `E` (here `(p-1)/2`), `m` the degree of the modulus, `N = 3 * 2^a >= 2m - 1` and `N' = 3 * 2^b >= m + 1`. A transform of size `3 * 2^a` is a twiddle-free radix-3 stage (Good-Thomas; each radix-3 leaf costs 8 operations) followed by three independent
rows of radix-2 transforms of length `2^a`, run as passes of at most seven layers (blocks of at most 128 data words in registers; with the two working words these passes use 18 words of the register file, see section 4.2). The state is `s = a / N` so no scaling is needed in the loop.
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
Otherwise, `k1 = 2^(b-1) - 1`, `b` the bit length of `k` (the aligned split of akki-rock05 `4cb15141`, its 4.4.3 item 1, read as text and charged in this cost model; `k1 = ceil(k/2)` in the top node of 4.4.1 item 5; the top-coefficient lemma holds for every `k1 < k`: the quotients of the first call are fixed by the top `2 k1 + 1` coefficients of the pair and the second call continues the same sequence, so no quotient, test or result changes) (`k1 = floor(n/2)` if `2 k1 > n`), `s = n - 2 k1`: (1) `R1 = hgcd(a quo x^s, b quo x^s, k1)` (the top parts, matrix wanted); (2) `(c, d) = R1^{-1} (a, b)` by NTT products (`apply_inv`): `c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `s = (-1)^h`, evaluated cyclically on `3 * 2^j` or `2^j` points, at least the output length `la - h` (the high coefficients of `c` and `d` cancel, so the cyclic result is exact; 4.4.1 item 7); the Good-Thomas rows are processed one at a time, and in each row `a` and `b` and each of the four matrix entries are transformed once (six forward transforms of a row) and the two output rows are inverse transformed (`conv_bilin_otf`), the sign of each output being absorbed in the scale factor `1/N`; (3) if `d = 0` or the next quotient degree `deg c - deg d` exceeds `k - d_1`
(`d_1 = deg R1`) return `R1` and `(c, d)`; (4) divide `c = q d + e` (`divrem_any`); (5) `k3 = k - d_1 - deg q`, `s3 = deg d - 2 k3`; if `s3 > 0`, `R2 = hgcd(d quo x^s3, e quo x^s3, k3)` (the top `2 k3 + 1` coefficients of `d` and the coefficients of `e` of the same degrees, read in place, matrix wanted), otherwise the call runs on `(d, e)`; this is the same top-coefficient lemma that step (1) uses (the quotients of a pair whose degrees sum to at most `k3`, and the stopping test, depend only on those coefficients; von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the same truncation as bradcush 1aa56884, its lemma 4.4), and 1aa56884 (its Appendix G.3) runs the node with and without it against plain Euclid; (6) only if the caller wants the pair, `(c', d') = R2^{-1} (d, e)` by `apply_inv`, each moved into an array of its own length; return `R1 Q R2` (matrix products by NTT, only if the matrix is wanted; the product of the two 2 x 2 matrices transforms each of the eight entries once per row, with the right-factor entries of one column pair held and the left-factor entries streamed, and inverse transforms the four outputs, `conv_bilin_otf` again).
The outer function `poly_gcd_own` repeats, while `deg b > 0` and `n = deg a > 192`: `(c, d) = hgcd(a, b, floor((n+1)/2))`, one division `c = q d + e` and `(a, b) := (d, e)`; at or below 192 it runs classical Euclid; at the end it scales the last nonzero remainder to be monic (one inversion, `deg + 1` multiplications). With `H-NORMAL` (9.5) stage D runs the normal-sequence procedure of bradcush (entry e6dcb600): every division tests that its quotient has degree 1 and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter ; a zero remainder met inside hgcd or in the division of the outer loop also ends the trial (ABORT); on any other case the trial ends (ABORT) and the next centre is drawn (section 6.3).

**Division.** `divrem_any(a, b)`, `la - lb + 1` quotient coefficients `kq`: if `kq <= 64` or `lb <= 64` schoolbook (`poly_divrem_naive`); otherwise (`divrem_fast`) the reversed Newton identity: `q_rev = (a_rev * inv(b_rev mod x^kq)) mod x^kq`, `q = reverse(q_rev)`, `r = a - q b` (low `lb - 1` coefficients), with
the reciprocal by Newton iteration `g_{2t} = g_t - x^t (g_t * mid(f g_t))` and all products by `poly_mul`.

#### 4.4.1 The lean stage D (this entry; the stage D of bradcush 1aa56884, its section 4.4 and lemmas 4.4 and 4.8, credited)

This entry runs the half-gcd above with six changes from 1aa56884 (credited in the dependencies and the note) and, in item 7, the product forms and the scaled division of weijiekoh a78f526e (credited likewise) and, in item 8, the apply plans of 0xplemonade ff21bd28 (credited likewise), charged by this model's rules of 4.2 and 4.5. They change where arrays live and which coefficients are formed, never a quotient: every quotient used is a quotient of the whole pair (lemma 4.4 above, and lemma 4.8 below).

1. *The base case in place.* For `k <= 96` the two remainders are two arrays and a division step with a quotient of two coefficients is one pass `r_k = a_k - q0 b_k - q1 b_(k-1)` written over the array of `a`; the roles of the two arrays swap. The four matrix entries are four arrays of `k + 2` elements allocated once, and `R := R Q` writes `r11 q + r12` over `r12`. No array is allocated or freed inside the loop.
2. *Matrix-only calls.* A call returns the reduced pair only when its caller wants it: the calls of the Euclid driver `poly_gcd_own` and, inside them, the second calls with `s3 <= 0`. Every call inside a first call, and every truncated second call, returns its matrix only.
3. *Windows.* In a node that wants its matrix only and has `s3 > 0`, the block products of `apply_inv` (or the plan of item 8) form only the top window of `c` and `d`: the coefficients of degree at least `s3 - 1` (lemma 4.8 (a)). Such a node tests that the coefficients of `c` and `d` at their normal leading degrees `la - h - 1` and `la - h - 2` are nonzero (2 tests, charged) and ABORTs otherwise, so it never reports a shorter remainder from a window.
4. *The two tests and the ABORT.* At every division the quotient test (the quotient has degree 1) and after every recursive call and every call of `poly_gcd_own` the return test (the call returned exactly its parameter as degree count; a zero remainder inside hgcd or in the outer-loop division also ABORTs), 2 operations each, charged wherever they execute. If a test fails the trial ABORTs: the allocator is reset to its state after initialisation (`1,000` operations, charged in section 6) and the next centre is drawn. On the normal remainder sequence neither test fails (6.3), so every division of stage D is the one-pass division by a quotient of two coefficients and the Newton division is never run.
5. *The top node in pieces.* Stage C leaves `g` and `R` in two pieces each, the coefficients `[0, cut)` and `[cut, l)` with `cut = 1,432,371,593,216`. The first call of `poly_gcd_own` frees the high pieces of `g` and `R` right after its own `apply_inv`; the pair `(c, d)` is then formed from the low pieces only (`c` first, by the block products of 4.5 with the window `[0, lc)`, `lc = m + 1 - k1`; then `r22` and `r12` are freed; then `d`; then `r11`, `r21` and the low pieces are freed). The pair `(d, e)` of the second call is written as two pieces at `cut2 = deg d + 1 - k3` and handled the same way.
6. *Block products of stage D.* Each product of apply_inv (unless the apply runs a plan of item 8), of the top node and of mat_mul uses the cheapest of the single transform, scheme (a) at block length 2^31 (one row of passes of 2^32 points) and scheme (c) at the block length 2^b of least charge (b = 6..31, transforms of 2^(b+1) points). The number of chunks is the least power of two that brings a chunk form to at most `m // 16` elements. The outputs are allocated first at their true lengths, the chunks accumulate into them, the working arrays follow and are freed at the end, and the operands are freed after the last chunk. This replaces, for stage D, the Blocks, Choice, stage-D and Scaling bullets of 4.5. There is no placement pass in stage D: each output of a scheme (c) product is untwisted straight into its window with the scaled weight `sign / (NB n2) * w^(-e)` (the sign of the output, the factor `1/NB` of the unnormalised inverse transform and `1/n2` of the outer transform applied here), charged 15 operations per product (the scale and the weight base), 7 per untwist call (the table entry and the scale loaded and the result stored, each 2 with its address operation, and one multiplication) and the chunk and outer-point loops; at r = 12 this is 15,466,866,226,367 operations per trial (211 scheme (c) products, 1,596,292,343,712 untwist calls), included in row D. The outer transforms of scheme (c) use the column kernels of 4.2 (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` across the outer points, `ob3` for the radix-3 stage), and the assembly of a chunk, the untwist into the window and the fold of an outer point into the row of its chunk are loops of eight elements per pass (4.2): the assembly 4 per element written (5 after the first chunk, where the twist is applied), 7 (8) per element added, 2 per element zeroed and 10 per row; the untwist 5 per element in the first chunk and 8 in the others, 13 per piece; the row fold 8 per element and 4 per row (the conventions of 1aa56884 for these four primitives, credited). The kernels `ocp`, `oax` and `ozf` of 4.5 are not used in stage D. The choice between the single transform and the block products counts every charge of each path, including the allocations and frees the block path adds.
7. *Single-transform forms and the scaled division (weijiekoh a78f526e, its section 4.4, credited; re-implemented and charged by 4.2).* (a) *Output length.* The single-transform form of `apply_inv` takes its length from the output: the least `N` (of the form `3 * 2^j` or `2^j`, (b)) with `N >= lc = la - h`, the true length of `c`. An operand longer than `N` (`a` or `b`) is folded modulo `X^N - 1` as it is read into a row (a load, an addition, a store and the loop step, 10 operations per folded coefficient and row). Since `c = s (r22 a - r12 b)` has degree below `lc <= N`, `c mod (X^N - 1) = c`, and the cyclic product of the folded operands is `c mod (X^N - 1)`; likewise `d`. (b) *Plain transforms.* A single-transform product of stage D (`apply_inv`, `mat_mul`) uses the transform of `2^j` points (`j <= 32`) in place of the one of `3 * 2^j` points when its charge is lower: one row of the radix-2 passes of 4.2, without the radix-3 stage; an operand is copied into the row (7 per coefficient) and the rest of the row is zero-filled (5 per element: a store with its address operation and the loop step); the pointwise products, the inverse passes and the scaled store of the outputs are charged as for `3 * 2^j` points. The choice depends only on the lengths, so on the normal sequence it is a function of `m`. (c) *Scaled division.* A division of `U` by `V` with a quotient of degree 1 and a divisor of at most `2,048` coefficients forms `lambda U - (A x + B) V` with `v = lc(V)`, `lambda = v^2`, `A = v lc(U)` and `B = v U_(n-1) - lc(U) V_(d-1)`: no field inversion, and the remainder is `lambda` times the remainder of the exact division. It is charged at most 2 more operations in the set-up, one multiplication per remainder coefficient (`lambda u_k`), and, in the update `R := R [[A x + B, 1], [lambda, 0]]` of the base case and of the re-centring division of a node, one multiplication per coefficient of the entry multiplied by `lambda`; the inversion is not charged. Every remainder and every matrix of the walk is then a nonzero constant multiple of the one of the exact division, so every degree, every test of item 4 and every length and allocation are unchanged, `apply_inv` (which applies the adjugate with the sign `s`) gives `(c, d)` up to a nonzero constant, and the gcd is made monic at the end (4.4). A division with a longer divisor is the exact division.
8. *Apply plans (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model).* An apply `(c, d) = adj(R1)(a, b)` of steps (2) and (6) of 4.4 (`c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `h = d_1`, `lc = la - h` and `ld = lc - 1` coefficients; in a node of item 3 only the coefficients from `w = s3 - 1` on) runs either the apply of items 6 and 7 (a)-(b) or one of the two plans below, whichever has the smaller charge. A plan is not used where the live peak of its call would be above that of the apply of items 6 and 7 (a)-(b). The lengths, budgets and windows of every call are fixed on the normal sequence (6.3), so this choice is a constant of the algorithm for each call of the walk: at r = 12, of the 1,193 distinct apply calls of the walk, 56 run a plan (1 direct, 55 fixed-slot; 53 of them on a window). A plan uses one transform size `N = 3 * 2^e`; both forms are priced at every `e = 2, 3, ...` up to the first with `N >= lc - w + h` (8 control operations and the plan set-up per size), and the cheapest is run; 80 operations of entry, the plan scale `1/N` (plan_invN, as for every transform) and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling by `s/N` of `t` outputs into their array is `8t + 5` (a load, a multiplication, a store and the loop step per coefficient). Both forms first transform the nonzero entries of `R1` into spectra of `N` points; `R1` is freed then when the call consumes it.
(i) Direct whole-pair (no window, `N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`: two loads, the addition, the store, the loop step) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (per point six loads with their address operations, four multiplications, a subtraction and an addition, and the two stores at the addresses of the loads of `A` and `B`: 20; the eight-element loop of 4.2, `2 + for8(N)`); the two inverses form the first `lc` and `ld` coefficients and the scaled outputs are written. Since `deg c, deg d < lc <= N` the cyclic results are exact.
(ii) Fixed-slot (`B = N - h > 0`): the outputs from `w` (`w = 0` without a window) are cut into `nb = ceil((lc - w) / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control). Block `i` covers the outputs `[s, e)`, `s = w + i B`, `e = min(s + B, lc)`: it transforms the windows `[max(0, s - h), e)` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass over the `N` points (charged 24 per point: six loads and two stores with their address operations, four multiplications, a subtraction and an addition, 22; `2 + for8(N)`), inverse transforms both (all `N` outputs; the first block of an apply without a window only its outputs) and writes the scaled outputs `[s, e)` of `c` and `[s, min(e, ld))` of `d`; 20 of control per block. A window of `v <= N` coefficients times an entry of at most `h + 1` coefficients has at most `v + h` coefficients, so the cyclic wrap of length `N` reaches only the positions below `v + h - N`; the outputs of block `i` sit at the positions from `min(s, h)` of its window on, and `v + h - N <= min(s, h)` since `e - s <= B`, so they are exact. The form is used when the first block that reads a full window of `N` coefficients has index at most 8 (the blocks from it to the last but one are charged alike).
The outputs are written over `a` and `b` when the caller owns both and there is no window (the direct form reads `a` and `b` before it writes; a fixed-slot block writes `[s, e)` and the blocks after it read only positions below `s`), else into two arrays of `lc - w` and `ld - w` elements. Memory of a plan: the four matrix spectra and the two operand/output spectra, six arrays of `N` elements (lean stage-D allocations, 4.2), besides the pair and the outputs; no chunk form or accumulator.

**Lemma 4.8 (windows and pieces; 1aa56884's lemma 4.8).** (a) In a node that wants its matrix only, with `s3 > 0`, the rest of the node reads `c` only at degrees at least `s3` and `d` only at degrees at least `s3 - 1`. (b) In the top node, after the first call's `apply_inv` no operation reads `a` or `b` at degrees at least `cut`, and the low `lc` and `lc - 1` coefficients of `c` and `d` computed from `a mod X^cut` and `b mod X^cut` are the `c` and `d` of step (2); the same holds for `(d, e)`, `cut2` and `(c', d')`.
*Proof.* (a) The stopping test and the quotient test use `deg c` and `deg d`; the quotient `q = q1 x + q0` uses the top two coefficients of `c` and of `d`; and `e_i = c_i - q0 d_i - q1 d_(i-1)`. The second call reads only `d quo x^s3` and `e quo x^s3`, that is `d_i` and `e_i` for `i >= s3`, hence `c_i` for `i >= s3` and `d_i` for `i >= s3 - 1`. After it the node needs only `R1`, `q` and `R2` (and `s3 - 1 <= deg d - 1`, so the top two coefficients are inside the window). (b) The first call reads `a quo x^s` and `b quo x^s` and, after its `apply_inv`, only its own arrays; the top node then reads `a` and `b` only in step (2). For `i < lc <= cut` the coefficient `i` of `r22 a` is `sum_j r22_j a_(i-j)` with `i - j < cut`, so it equals the coefficient `i` of `r22 (a mod X^cut)`; `c` has length `lc`, so it is the low `lc` coefficients of `s (r22 (a mod X^cut) - r12 (b mod X^cut))`, and likewise `d`. For the second call, `cut2 = deg d + 1 - k3 >= lc'` with `lc' = deg d + 1 - h3` and `h3 = k3` on the normal sequence. QED

The charges of these steps are this model's (4.2, 4.5), not 1aa56884's: with 1aa56884's own conventions the same walk gives its published row D to the unit (`1,062,106,645,154,198,605,714,641` at r = 21, recomputed in our model with their conventions switched on), and with this model's primitives, with 1aa56884's conventions for the four primitives of item 6, it gives row D of section 6.

### 4.5 Products longer than `3 * 2^32` points (block mode)

The bullets of earlier entries on the coefficient-domain stage C are not repeated: stage C is 4.6, which uses this section only for the Newton reciprocal and the q product of its step 1. Stage D uses 4.4.1 item 6.

At this r the transforms of 4.3 and 4.4 would have up to `3 * 2^41` points (the square of stage C, `2m - 1 = 3,814,697,265,623` coefficients) and `3 * 2^40` points (`m + 1`, the products by `g`, and the products by the half-gcd matrices, whose entries have several blocks). The field has no root of unity of such an order (`p - 1 = 2^32 * 3 * q'`). Grok (xAI), job 140, determined the cost of multiplying polynomials of lengths `3 * 2^34`, `3 * 2^36` and `3 * 2^38` over this field and recommends the block NTT (its scheme (a)) for `3 * 2^34` and `3 * 2^36` and the same split with an outer transform across the blocks (its scheme (b), the outer FFT) for `3 * 2^38`: a product is cut into blocks, the blocks are transformed with the longest available transform, and the products of block spectra are summed in the transform domain. Grok job 140 checked both schemes against schoolbook on random products of length `2^14` with a transform cap of `2^10` (every coefficient equal, and the counted multiplications and additions equal to its formulas, `551,999` and `890,850` for scheme (a)). Both schemes are the same operations at every block count; at the lengths of this r we apply them by the charging rules of 4.2. The schemes, as used by the algorithm:

* Blocks. `B = 3 * 2^31` coefficients per block, transform size `NB = 2B = 3 * 2^32 = 12,884,901,888` (the plan of the largest transform of 4.3, with its kernels and charges). An operand of `l` coefficients has `ceil(l / B)` blocks; each block is zero-padded to `NB` points and transformed once (forward: the radix-3 stage and three rows of radix-2 passes). A product of two blocks has at most `2B - 1 < NB` coefficients, so a block product does not wrap.
* Scheme (a), slots. The slot `s` of a product `A C` is the sum of the block products `A_i C_j` with `i + j = s`; it is formed pointwise in the transform domain (`NB` multiplications per pair, additions or subtractions for the further pairs), inverse transformed once, and placed at offset `s B` of the output: a loop with a load, the multiplication by `1/NB` (and the sign), a store, and for the coefficients that overlap the previous slot a load of the output value and an addition (a subtraction when the placement subtracts into an array). Only the slots that meet the wanted window of the product are formed. The windows are those of 4.3: the Newton products use `[0, l2)`; the quotient `q` of a step is the window `[m - 2, 2m - 3)` of `T1 * MU`; the remainder uses the window `[0, m)` of `q g`.
* Scheme (b), outer transform (the scheme from which (c) below is derived; it is not used at this r). Let `ns` be the number of slots of the product, `[s0, s1]` the slots that meet the window, and `n2` the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)` (it divides `3 * 2^32`, so the roots exist). For every position `t < B` the `n2` values of the blocks of an operand at that position (zero beyond its last block) are transformed with the `n2`-point transform across the blocks (twiddles: powers of a primitive `n2`-th root of unity); this gives, for each of the `n2` outer points `o`, a polynomial of `B` coefficients, which is transformed with the block transform (`NB` points). For each outer point the spectra are multiplied pointwise (and summed over the products of the bilinear form), the result is inverse transformed, and its upper part (positions `B ..`) is multiplied by the `o`-th power of the outer root and added to the lower part (the fold). The inverse `n2`-point transform across the outer points returns, for each position `t`, the coefficients of the pieces of the product; the cyclic wrap of length `n2` does not reach the pieces of the window. The window is placed with the scaling `1/NB` and `1/n2`. Price of the outer transform (exact, from its kernels): a transform of `n2` points at each of the `B` positions of a block is a twiddle table of `n2` entries (3 operations each), `n2/3` calls of the radix-3 kernel `ob3` when `3` divides `n2`, and `n2/2` calls of the radix-2 kernel `ob2` in each of the `log2` radix-2 layers; a call of `ob3` is charged `7 + 25 B` and a call of `ob2` `5 + 14 B` (every load, store, field operation and loop step of the kernel text in `ntt_kern.h`, parsed like every other kernel), plus 10 for the call (block addresses, twiddle address, call and return). The charges are integers; nothing is averaged or truncated.
* Forms. The form of an operand of `l` coefficients is what a product multiplies pointwise. In scheme (a) it is the `ceil(l / B)` block spectra of `NB` points each (`ceil(l / B) * NB` elements). In scheme (b), when `l > B`, it is the `n2` outer-domain arrays of `B` elements each (`n2 * B` elements): the blocks are copied into one array of `n2` blocks, zero beyond the last block (the copy is charged, `7 l + 2` operations, and so is the zero fill of the other `n2 B - l` positions, `5 (n2 B - l) + 2` operations, because the form is taken from the pool, whose memory holds the data of earlier arrays), and transformed across the blocks; when `l <= B` the form is the one spectrum of `NB` points. A form is made from the coefficient array of the operand and charged as in 4.2 (each block transform, or the copy and the outer transform); the coefficient array is freed as soon as the form exists whenever the operand is not needed again. In scheme (b) the inner transform of an outer point is made when that point is multiplied, into a working array of `NB` points, and the output of an outer point overwrites a dead operand array of that point (a further outer-domain array is allocated only if the product has more outputs than operand forms of more than one block). The working arrays of a product are allocated at its start and freed at its end: in scheme (a) one accumulator of `NB` elements; in scheme (b) one array of `NB` elements for each operand and each output of the product.
* Stage D, products above one block. The entries of the half-gcd matrices and the operands `a`, `b` of `apply_inv` have several blocks at the top levels of the recursion. `apply_inv` forms `c = r22 a - r12 b` and `d = r11 b - r21 a`, a bilinear form with two outputs, each the sum of two products. The forms of the four entries are made first; when the matrix is not needed again, the coefficient array of an entry is freed as soon as it is transformed. The blocks of `a` and `b` are transformed one at a time as the slots advance and pass through a sliding window of `kR + 1` blocks for each of the two operands (`kR` is the largest number of blocks of an entry): a slot meets at most `kR` consecutive blocks of an operand, and the block after the slot is transformed before the slot is placed; a block that leaves the window is freed, and every block is transformed once, as the cost counts it. The slots are formed in order, each with the accumulator, inverse transformed and placed. The outputs `c` and `d` are written over `a` and `b` when those arrays belong to the node and have `nres` elements (the placement of slot `s` writes the blocks `s` and `s + 1` of the output, which are already transformed), otherwise into arrays of `nres` elements of their own. In scheme (b) the forms of the four entries and of `a` and `b` (outer-domain arrays; the outputs of the outer points overwrite the forms of `a` and `b`) and the working arrays are held together while the outer points are multiplied, and then freed; the outputs are written over `a` and `b` or into arrays of their own as above. The exact `c` and `d` have fewer than `nres` coefficients (the high coefficients cancel, 4.4), so slots that start at or beyond `nres` are not formed. The matrix product (`mat_mul`) of the half-gcd is the same bilinear form with four outputs, each the sum of two products. The forms of one factor are held whole and those of the other factor one row (or column) at a time, in whichever of the two orders holds fewer blocks, and each row forms its two outputs into arrays of their own length; the coefficient arrays of both factors are freed as soon as they are transformed. In scheme (b) the forms of all eight entries and the working arrays are held together while the outer points are multiplied; the four outputs are allocated when the operand arrays that are dead have been freed. The Newton division (`divrem_fast`) holds, besides the arrays of its caller, the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4) and the forms and working arrays of its largest block product, in the scheme in which that product is charged. All other products of stage D, and the Newton products below `3 * 2^32` points, are as in 4.3 and 4.4.
* Scheme (c), chunked outer transform (`P` chunks). The outer length `n2` is the one of scheme (b) (the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)`). If `P` divides `n2` and `Q = n2 / P` is of the form `2^a` or `3 * 2^a`, the outer points `o = j1 + P * j2` (`0 <= j1 < P`, `0 <= j2 < Q`) are handled in `P` chunks, chunk `j1` holding the `Q` points with that `j1`; otherwise the product uses one chunk (`P = 1`). The operands stay in coefficient form: nothing is copied into an outer-domain array. Let `w` be a primitive `n2`-th root of unity and `x_i` the blocks of an operand (`k` of them, `B` positions each; zero beyond `k`). Chunk `j1` is assembled from the blocks: for every `i2 < Q` the array `z_(i2) = sum over i = i2 + Q i1 < k of w^(i j1) x_i`, by one call of the kernel `ocp` (`z = c x`, charge `5 + 8 B`) for the first block of the sum and one call of `oax` (`z += c x`, `5 + 11 B`) for each further block (the last block over its own positions only), the weight `c` being the entry `(i j1) mod n2` of a table of the `n2 + 1` powers of `w` (3 operations per entry, built at the start of the product), and by one call of `ozf` (`z = 0`, `3 + 5 B`) for an `i2` that no block reaches, and for the positions of the last block's array beyond the last coefficient when that block starts its array (the chunk arrays are taken from the pool, whose memory holds the data of earlier arrays); each call is charged `30` more (the two block addresses, the exponent `i j1 mod n2` with the reduction, the table address, call and return). The `Q` arrays are then transformed with the `Q`-point transform across the arrays (root `w^P`; the twiddle table of `Q` entries at 3 operations each, `Q/3` calls of `ob3` when 3 divides `Q`, `Q/2` calls of `ob2` in each radix-2 layer; `ob3` is charged `7 + 25 B`, `ob2` `5 + 14 B`, plus 10 per call), after which array `j2` is `sum over i of w^(i (j1 + P j2)) x_i`, the outer-domain array of the point `o = j1 + P j2`. From there each point is treated as in the outer-transform scheme: the inner transform (`NB` points) of the arrays of its operands (made at every use, charged for every point of every operand of more than one block, including the persistent operands `MU` and `g` of stage C), the pointwise products, the inverse inner transform and the fold of the upper `B` positions with the `o`-th power of `w`. The `Q` folded arrays of the chunk are transformed back with the `Q`-point transform (root `w^(-P)`), and for every output piece `s` of the window (`s = s0 .. min(s1, ns - 1) + 1`, the `tc` pieces) the piece is accumulated, `acc_s += w^(-j1 s) U_(s mod Q)`, by one call of `ocp` in the first chunk and `oax` in the others (charged `1` more per call: the weight is the table entry `n2 - ((j1 s) mod n2)`). The sum over the chunks is the piece `s` multiplied by `n2`; the factor `1/n2` is applied by the placement. A product that is the quotient estimate, the remainder or a stage-C step computes its pieces into accumulators of `tc B` elements and places them into the destination afterwards; a product of a division (6.3) accumulates the pieces of the window directly into the output array of the division, so that it has no accumulator (the calls then run only over the positions of the window). Because the operands are in coefficient form for the whole product, every operand array and every chunk form is charged where it is used; no spectrum or outer-domain form is stored between products.
* Choice. At this r stage C uses `P = 4` chunks (stage D: 4.4.1, item 6): each block product uses scheme (a) or scheme (c), whichever has the smaller charge, as a function of the lengths and the window only; scheme (b) is not used. The number of chunks is a constant of the algorithm for each r, fixed before the run; it was chosen by comparing the scores of the ledger at these pairs (stage C, stage D): (4, 16). The pair used has the least score of them.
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

### 4.6 Stage C in the value domain (this entry; the method of bradcush 1aa56884, its proof section 4.6)

In this entry stage C is not the coefficient-domain squaring of 4.3 and 4.5: it is the value-domain powering of bradcush's entry 1aa56884 (proof section 4.6 there, credited in the submission note), re-implemented and charged in this entry's cost model. The residue is held by its values on two sets of `n1` points. One modular squaring is a Montgomery reduction whose only non-pointwise work is two changes of point set (extensions). No product of polynomials, no `MU` and no quotient is formed in the loop. Sections 4.3 and 4.5 still define the transforms, the kernels and the Newton reciprocal that the set-up below uses.

**Points.** Here `h = 2^31` and `K` is the number of cosets of each point set (not the number of centres of 4.1). `H` is the subgroup of order `h` of `F_p^*`, with generator `omega = 5^((p-1)/h)`, which has order `h` because 5 is a non-square. Put `u_k = 5^k`, `C_k = u_k H` and `n_k = u_k^h = z^k` with `z = 5^h`. `p - 1 = 2^32 * 3 * 463 * q1 * q2` with `q1 = 539,204,044,132,271,846,773` prime, and `z^((p-1)/q1) != 1`, so the order of `z` is at least `q1 > 2K`. Hence the nodes `z^k` (`k < 2K`) are distinct and the cosets `C_k` are pairwise disjoint (`C_j = C_k` if and only if `z^(k-j) = 1`). These three facts are checked by direct computation (Python standard library): `q1` is prime by a deterministic Miller-Rabin test with the bases up to 41 (valid for `n < 3.3 * 10^24`), `z^((p-1)/q1) != 1`, and `5^((p-1)/2) != 1`; all three hold. At r = 12: `m = 1,907,348,632,812`, `K = ceil((m + 1)/h) = 889`, `n1 = K h = 1,909,112,963,072 = m + 1,764,330,260`. Put `O1 = C_0 u ... u C_(K-1)` and `O2 = C_K u ... u C_(2K-1)`, `M(Y) = prod_(k<K) (Y - z^k)` and `P1(X) = M(X^h)`. `P1` has degree `n1`, is squarefree, has root set exactly `O1`, and on a coset `C_k` with `k >= K` it is the nonzero constant `M(n_k)`.

**Representation.** A polynomial `f` of degree `< n1` is determined by its values on `O1`, and also by its values on `O2`. Write `f = sum_(j<h) X^j F_j(X^h)` with `deg F_j < K`. Then `f mod (X^h - n_k) = sum_j F_j(n_k) X^j`, so the values of `f` on `C_k` are the transform of size `h` of `(u_k^j F_j(n_k))_j`. Each array holds the values coset by coset, in the output order of the inner transform. The inner transforms of the cosets of an array are made together, as column passes across the cosets (position = coset, stride `h`): the 31 layers in column passes of at most seven layers, split by least charge (4.2), in place on the array.

**Lemma 4.6 (the step).** Let `g` be monic of degree `m` with `g(x) != 0` on `O1`. Let `R~` have degree `<= m`, and let `u0` be the polynomial of degree `< n1` with `u0(x) = -R~(x)^2 / g(x)` on `O1`. Then `W = (R~^2 + u0 g) / P1` is a polynomial of degree `<= m - 1`, and `W = R~^2 P1^(-1) mod g`. On `C_k` with `k >= K`, its values are `(R~(x)^2 + u0(x) g(x)) / M(n_k)`. *Proof.* `R~^2 + u0 g` vanishes on the `n1` distinct roots of the squarefree `P1`, so `P1` divides it. Its degree is at most `max(2m, n1 - 1 + m) = n1 + m - 1` because `n1 >= m + 1`, so `deg W <= m - 1`. Modulo `g`, `W P1 = R~^2`, and `P1` is invertible modulo `g` because `g` has no root in `O1`. The values follow from `P1(x) = M(n_k)` on `C_k`. QED. So the invariant `R~_i = S^(e_i) P1 mod g` passes from step to step with `R~' = X^b W` (`e_(i+1) = 2 e_i + b`, `deg R~' <= m`). The same argument with `R~` in place of `R~^2` leaves the Montgomery form (step 7).

**Lemma 4.7 (extension).** Let `f` have degree `< n1`, with its values on `O1` given. The inverse inner transform of each coset gives `h u_k^j F_j(n_k)`. Fix a position `j`, write `F = F_j`, and put `s_i = F(z^i) z^(-i) / M'(z^i)` and `kappa(e) = 1/(z^e - 1)` for `1 <= e <= 2K - 1`. Then `F(z^(K+t)) = M(z^(K+t)) sum_(i<K) s_i kappa(K + t - i)` for `t < K`. *Proof.* `deg F < K`, so `F` is the Lagrange interpolant of its values at the `K` distinct nodes, and `z^(K+t) - z^i = z^i (z^(K+t-i) - 1)` with `1 <= K + t - i <= 2K - 1`. QED. The direction `O2 -> O1` is the same with the nodes `z^(K+i)`. The sum is a cyclic convolution of length `Lx = 2^11 >= 2K` with a fixed kernel, and no index wraps.

**The stage** (the eight steps of 1aa56884, with our parameters at r = 12). The exponent `E = (p-1)/2` starts from `S^v` with `v = 2^37`, a multiple of `h` below `m` (`VSHIFT = 3`: three more squaring steps and a shorter reciprocal), and runs `216` steps, `45` of them with `b = 1` (with the Graeffe prefix of 4.3G: exponent `(p-1)/2^32`, `185` steps, `45` with `b = 1`).
1. *Barrett start:* the reciprocal of the reversed `g` modulo `X^ell`, `ell = 139,203,283,733`, by the Newton iteration of 4.3 with the products of 4.5. Then `q = floor(X^v P1 / g)` by one product (`Kq = 65` rows).
2. *`g` on `O1` and on `O2`* by the chirp evaluation of section 3 (one convolution of length `Le = 3 * 2^10 >= 3K - 1` per position) and `2K` forward inner transforms.
3. *`R~_0` on `O2`:* `q` evaluated at the nodes of `O2` (`Lq = 2^10`), then `R2 := u_k^v M(n_k) - R2 * G2` pointwise. This gives the values of `X^v P1 - q g = X^v P1 mod g`.
4. *`R~_0` on `O1`:* an extension `O2 -> O1` (lemma 4.7).
5. *`-1/g` on `O1`* by Montgomery's batch inversion per coset in chunks of `2^16` elements (the `2^16`-element batch-inversion prefix of 0xplemonade's entry `ff21bd28`): per chunk the prefix products into one auxiliary array of `2^16` elements (a load, a multiplication, a store), one inversion with its zero test and the backward pass (two loads, two multiplications, the negation, a store), 9 of chunk control; 20 per coset. A zero prefix product means `g` vanishes on `O1`, and the trial ABORTs as in 4.4.1 item 4 (allocator reset, ledger row 'ABORT reset') after a prefix of the charged work; the probability is below `2^-140.4` with the Graeffe prefix (9.2(b)).
6. *The loop*, for each bit `b`: `R1 := R1^2 G1` (`u0` on `O1`); the extension `O1 -> O2`; `R2 := x^b (R2^2 + R1 G2) / M(n_k)`; the extension `O2 -> O1`. By lemma 4.6 the invariant holds after every step.
7. *Leaving the Montgomery form:* `R1 := R1 G1`, the extension `O1 -> O2`, `R2 := (R2 + R1 G2) / M(n_k)`. `R2` now holds `R = S^E mod g` (degree `< m`).
8. *Coefficient form for stage D:* `R2` and `g` are interpolated in place (inverse inner transforms, then two chirp correlations of length `Lx` per position), each into two pieces, the coefficients `[0, cut)` and `[cut, l)` with `cut = 1,432,371,593,216`, which the top node of stage D frees early (4.4.1, step 5).

**Kernels.** In the loop, the last two forward layers of the inner transforms, the pointwise step and the first two inverse layers are one column pass per boundary: on `O1` (`9 + 46 cnt`) per position 4 loads, 4 butterflies, for each of the 4 elements a load of `G1`, a squaring and a multiplication, 4 inverse butterflies, 4 stores and the loop step of 2; on `O2` (`11 + 63 cnt`, `27 + 72 cnt` for `b = 1`) the same with the load of `1/M(n_k)` and per element the loads of `R2` and `G2`, a squaring, two multiplications and an addition (`b = 1`: the factor `u_k` and two more multiplications per element, and per call the four `omega^e` of its rows, each the product of one entry of each of two tables of `2^16` entries, `omega^e = T1[y] T2[x]` for the position `p = x 2^16 + y` (`x < 2^15`) with exponent `e = rev31(p) = 2^15 rev16(y) + rev15(x)` in the bit-reversed output order of the inner transform (position `p` holds the value at `v omega^rev31(p)`), `T1[y] = omega^(2^15 rev16(y))`, `T2[x] = omega^(rev15(x))` (akki-rock05's `bdc5ccfe` corrects the formula, which the text carried over from `h = 2^32`; the charges are unchanged): two loads with their addresses and one multiplication per value, 12 more per call than one load per value from a table of `h` entries, the 12 being in the constant `27`; the two tables are built at `10` per entry), within the 18 words. The extension is computed in a coset-major group buffer (`L` rows of `VCNT` positions) with column passes (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` as the layer count needs; `ob3` for the radix-3 stage): the first forward pass reads the `K` input rows from the coset array with their factors and skips the zero rows; the last two forward layers, the product by the kernel spectrum and the first two inverse layers are one pass (`ob4m`, `13 + 38 cnt`: 4 data words, 3 + 3 twiddles and 4 spectrum words); the last inverse pass forms and writes only the rows `K .. 2K - 1`, with their factors, into the coset array.

**Charges** (the components sum to row C of section 6):

| component | operations |
|---|---:|
| inner transform of a single coset transformed alone, without its call (column passes of 4.2; forward / inverse); the rows below transform the cosets in batches, at a lower charge per coset | 182,066,348,048 / 182,066,348,048 |
| geometric phase of one extension (109.307 per element of `n1`) | 208,679,754,281,124 |
| one extension with its `2K` inner transforms | 434,790,052,409,540 |
| one loop step, `b = 0` / `b = 1` | 879,578,251,813,272 / 883,882,345,914,776 |
| tables: `30 K` constants, the two `omega` tables of `2^16` entries, the kernel spectra | 165,425,793 |
| Newton reciprocal (step 1, with its allocations) | 319,355,628,628,197 |
| product for `q` (step 1) | 91,990,109,494,124 |
| evaluation of `g` (step 2, geometric part) | 403,656,908,222,626 |
| `2K` forward inner transforms of `g` (step 2) | 226,050,772,566,032 |
| step 3 | 241,891,541,019,581 |
| step 4 (one extension; its last two forward layers are in the first boundary pass of the loop) | 424,275,435,598,018 |
| step 5 (batch inversion in chunks of `2^16`) | 28,236,933,158,611 |
| (akki-rock05 `bdc5ccfe`) the value-domain Graeffe prefix of 4.3G before step 1: own tables and allocations `5,265,710,069`, `g` on `O1` and `O2` `629,707,680,788,658`, one extension `O1 -> zeta O1` with its node set `434,790,152,409,540`, 31 steps at `450,063,056,149,696`, the interpolation of `g^(31)` with its kernel `561,827,607,004,003` | 15,578,285,446,552,846 |
| step 6, the loop: 185 steps (45 with `b = 1`; 4.3G, was 216) | 162,915,660,820,023,000 |
| step 7 (with the last two forward layers of the last extension of the loop, one column pass) | 481,100,537,321,338 |
| step 8 (two interpolations) | 1,123,653,014,008,006 |
| allocations, exponent scan, zero fills, end of stage | 5,100,284,276 |
| stage C of one trial, with the stage bookkeeping of 1,000 (ledger row C) | 181,834,162,412,303,448 |

The inner transforms are column passes and the geometric phase uses the register-blocked kernels above (the outer-kernel convention of 1aa56884). With the pieces of 4.4.1 every coset access of a row pass (the pointwise passes, the batch inversion, the rows read or written by an extension) also selects the base of its piece (a comparison and a branch, 2 operations), and every column pass splits its coset loop at the piece boundary (4 operations per call); both are included in the figures above. Every charge depends only on `m` and the exponent, not on the coefficients.

**Memory.** The loop holds `R1`, `R2`, `G1` and the array of `g` (which holds `g` on `O2` during the loop and `g` in coefficient form at the exit): four arrays of `n1` elements. It also holds the tables and the group buffer of `VCNT = 2^10` rows of `Lmax = Le = 3 * 2^10` elements (the longest kernel), and one transform row of `Lmax` elements; the tables are the `30 K` constants, the two `omega` tables of `2^16` entries and the kernel spectra, and step 5 adds one array of `2^16` elements. The live peak of stage C is `3.0000` arrays of `n1` above its entry , plus the array of `g` from stage A. Section 7 walks these allocations with the rest of the trial.

#### 4.4.2 The inversion-free first call (bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`, with the transform reuse of `b30de9bf`); this entry)

A node of parameter `k <= 2^32` on a pair of degree `n` takes `k1 = 2^j - 1` with `j` the largest such that `2^j - 1 <= min(k - 1, floor(n/2), 2^31 - 1)`, if `j >= 7` (otherwise its first call is that of 4.4), and makes its first call (step (1) of 4.4) by the inversion-free half-gcd on three rows of bradcush (entry `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`) on the top window `a quo x^s`, `b quo x^s`, `s = n - 2 k1`, read in place. The rest of the node (the `apply_inv` of step (2), the tests, the division, the second call of parameter `k3 = k - k1 - 1`, which follows the same rule, and the matrix product) is that of 4.4 and 4.4.1, unchanged. The choice of `j` is 4 operations per node (a comparison with the table of `2^j - 1` and a branch). The inversion-free node keeps matrices and remainders up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `Q` of degree 1 on the normal sequence), so no field inversion runs inside it. A node of budget `2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^(n')`, `n' = 2^(j-1)`), each a power-of-two transform of `n'` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and the scale of a step is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The base case (budget 63) runs two remainder steps per pass over its window. The row `Y - i` needs a root of unity of order `2^(j+1)`, so `j <= 31` (the 2-adic order of `p - 1` is 32); the twist roots come from the squaring chain of the running twiddle factors of the row transform (4.2), and the scales `1/2^a` (`a <= 30`) are a table of 31 words built at the entry of stage D (`1/2 = (p + 1)/2` an immediate, 29 multiplications). The node returns its matrix `M` in coefficient form, four arrays of `2^j + 1` words (high end of the pool, 4.2), with `adj(M)(a quo x^s, b quo x^s)` equal to nonzero scalar multiples of the remainders `(r_h, r_(h+1))`, `h = k1`, of the exact division. The top-coefficient lemma of 4.4 holds for every `k1` with `2 k1 <= n`, so `adj(M)(a, b)` computed by `apply_inv` gives nonzero scalar multiples of the `c` and `d` of step (2); the node takes its quotient from these `c` and `d`, so, as in 4.4.1 item 7(c), every degree, every test of 4.4.1 item 4, every length and every allocation are those of the exact division, and the gcd is made monic at the end. The working arrays of the inversion-free node live in one bump arena (an allocation or release is 10 operations; low end of the pool) of at most `34,359,738,112` words (`1,099,511,619,648` bytes) at `j = 31`, the peak of its recursion. On the normal sequence `j` is a function of `k` and `n`, so the recursion shape, every length and every allocation are functions of `m` alone (6.3). In one trial the first call is inversion-free in 11,256 nodes (456 at j = 7, 458 at j = 8, 455 at j = 9, 457 at j = 10, 456 at j = 11, 455 at j = 12, 452 at j = 13, 452 at j = 14, 454 at j = 15, 453 at j = 16, 450 at j = 17, 452 at j = 18, 449 at j = 19, 451 at j = 20, 450 at j = 21, 447 at j = 22, 449 at j = 23, 448 at j = 24, 445 at j = 25, 447 at j = 26, 444 at j = 27, 444 at j = 28, 444 at j = 29, 444 at j = 30, 444 at j = 31), whose inversion-free calls are `38,949,725,531,564,188` operations of row D. The total is **row D = 89,679,367,473,307,777** (was `93,475,587,339,425,197` with the split `k1 = ceil(k/2)` in every node; `142,711,839,956,817,918` with the first calls of 4.4).

**The two loops of the node (this entry).** *Fold.* The window of `a` (`4n'` coefficients, `n' = 2^(j-1)`) and the window of `b` (`4n' - 1`) are read once and the three rows `Y - 1`, `Y + 1`, `Y - i` are formed in one loop of eight positions per pass (4.2), position by position: `a_0 + a_2` and `a_1 + a_3` (2), their sum and difference for the rows `Y - 1` and `Y + 1` (2), and `(a_0 - a_2) + i (a_1 - a_3)` for the row `Y - i` (4, with the multiplication by `i`): eight field operations, four loads and three stores, each load and store with its address operation, 22 per position, and `2 + for8(n')` for the loop (`for8` as in 4.2), once for `a` and once for `b`; the twist of the rows `Y + 1` and `Y - i` by their running factors (2 per point and row) and the three forward transforms follow. This is charged in place of the row-by-row formation of the rows from the window, which per row copied the first chunk (4 per coefficient, and `3 n' + 2` of loop control) and folded the other three chunks into it in one accumulating loop (7 per coefficient, 8 on the row `Y - i`, and `3 (3 n') + 2` of loop control). *Two-output pass.* On each of the three rows of the apply one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`; and in the product `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, on each of the two rows `Y - 1`, `Y + 1` one pass per column of `M2` forms the two entries of that column of `M` from the four entries of `P` and the column. Each is the two-output pass of 4.4.1 item 8 (i): six loads with their address operations, four multiplications, two additions or subtractions and two stores at the addresses of the loads of the two operands, 20 per point, and `2 + for8(n')` for the loop. This is charged in place of two pointwise passes per output. The bodies of the two loops, eight positions each, `8 * 22 + 3 = 179` and `8 * 20 + 3 = 163` instructions (3 of loop control), are counted as code in 7(a). Neither loop adds an array: the fold fills the six row arrays of the apply and a two-output pass writes over its operands, the arrays counted in the node arena. 0xplemonade's entry `8b1eb62a` (r = 7), whose note itemizes the node as fused two-output pointwise rows, was read as text and prompted charging the maps as two-output passes, priced here by the direct apply row of `ff21bd28`; no number or program is taken from it.

### 4.3G The value-domain Graeffe prefix (akki-rock05, entries `bdc5ccfe` and `479bd57c`; taken over with credit)

Notation: in this section `H`, `h = 2^31`, `omega`, `C_k = 5^k H` and `z = 5^h` are those of 4.6, and `zeta` has order `2h = 2^32` (it exists: `2^32 | p - 1`), so `zeta^2 = omega` and `zeta^h = -1`.

Definition. For `f` monic of even degree `m` write `f(X) = E(X^2) + X O(X^2)`; its Graeffe transform is `f~(Y) = E(Y)^2 - Y O(Y)^2`, so `f~(X^2) = f(X) f(-X)`, and `f~` is monic of degree `m` with roots the squares of the roots of `f` (with multiplicity). `m = 1,907,348,632,812` is even and `g = g_c` is monic. Stage C first replaces `g` by `g^(31)` (31 steps), then computes `R = S^e' mod g^(31)` with `e' = (p-1)/2^32` by the eight steps of 4.6, and stage D takes `G = gcd(g^(31), R - 1)`.

Lemma (the roots of `G`; as in the r = 4 Graeffe entry `31cc7f83` and akki-rock05's r = 9 entry `479bd57c`). `G` is the product of `(Y - y)` over the distinct values `y = S^(2^31)`, `S` a usable root of `g_c` (a nonzero square in `F_p` with `g_c(S) = 0`). Proof: `g^(31)(Y) = prod_i (Y - S_i^(2^31))` over the roots `S_i` of `g_c` in an algebraic closure; `Y^e' - 1` is squarefree and its roots are the `2^32`-th powers of `F_p^*`. If `S_i^(2^31) = u^(2^32)` with `u` in `F_p^*`, then `S_i = u^2 xi` with `xi^(2^31) = 1`, so `xi` is in `F_p` and, `2^32 | p - 1`, `xi = w^2` with `w^(2^32) = 1`, and `S_i = (u w)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^31) = v^(2^32)`. So `1 <= deg G <= k(c)` when `k(c) >= 1` and `deg G = 0` when `k(c) = 0`; the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`, and `G` divides `Y^e' - 1`, so it is squarefree and split.

Point sets. Every coset `vH` is closed under negation (`-1 = omega^(h/2)` is in `H`), and `vH u v zeta H = v <zeta>`. For a step `t = 0..30` the polynomial `f = g^(t)` (degree `m < n1`) is held by its values on `X_t = U_t u zeta U_t`, `U_t = v_0^(t) H u ... u v_(K-1)^(t) H` (`K = 889`), in two arrays `A` (on `U_t`) and `B` (on `zeta U_t`) of `n1` words with the layout and the transform order of 4.6; `v_k^(0) = 5^k` (the cosets of `O1`) and `v_k^(t+1) = (v_k^(t))^2`. The node of `vH` is `v^h`: the nodes of `U_t` are `n_k = z^(k 2^t)` and those of `zeta U_t` are `-n_k`. All `2K` nodes are distinct for every `t <= 31`: `n_j / n_k = z^((j - k) 2^t)` with `0 < |j - k| < K` is neither `1` nor `-1`, because the order of `z` is divisible by the prime `q1 > 2K` of 4.6 and `(j - k) 2^t` is not divisible by `q1`, so `z^((j-k) 2^t)` has order divisible by `q1`, hence differs from `1` and `-1`. So the extension of the prefix (from `U_t` to `zeta U_t`) is the extension of lemma 4.7 with the source nodes `n_k` and the target nodes `-n_k`: per position `F(-n_t) = M_t(-n_t) sum_(i<K) s_i kappa'(t - i)` with `s_i = F(n_i) n_i^(-1) / M_t'(n_i)`, `M_t(Y) = prod_(k<K) (Y - n_k)`, and the kernel `kappa'(e) = -1/(r^e + 1)` (`r = z^(2^t)`, `-n_t - n_i = -n_i (r^(t-i) + 1)`, `-(K-1) <= e <= K-1`), a cyclic convolution of length `Lx = 2^11 >= 2K` with a fixed kernel in which no index wraps; it runs on the kernels of 4.6 with this kernel and these factors, and costs exactly the extension of 4.6, `434,790,052,409,540` operations (charge table of 4.6). The inner inverse transforms read `A` and write `B` (the first pass of each reads `A`, the later passes work in `B`, the same loads and stores), so `A` keeps its values.

One Graeffe step `t -> t + 1`. (i) The Graeffe pass: for `x` in a coset `vH` of `U_t` (array `A`) the pair `x`, `-x = x omega^(h/2)` lies at the transform positions `2i`, `2i + 1` of the bit-reversed output order (the top exponent bit is the lowest position bit), and `f~(x^2) = f(x) f(-x)` is the value at `x^2` in `v^2 H` at position `i` of its first half (the even exponents of `v^2 H` fill the first half in transform order); the same pass over `v zeta H` (array `B`) gives the values at `(x zeta)^2 = x^2 omega`, the second half. Charge (Appendix G, `G_PASS`): per output point two loads (adjacent words), one multiplication, one store, the two pointer updates and the loop control (1 per point, the loop unrolled by four): 8 per output point, `n1` points; 20 per coset half (`2K` halves) and 20 for the pass: `G_PASS = 8 n1 + 40 K + 20 = 15,272,903,740,156`. The outputs are written in place over `A` (an output position is at most its input position; the first half of each coset of `A` takes the outputs of `A`, then the second half those of `B`). (ii) The node set, computed at run time: the `K` representatives squared; the `2K - 1` kernel values `-1/(r^e + 1)` (one batch inversion); the constants `M_t(-n_t)` and `1/M_t'(n_i)` (`2 K^2` multiplications and subtractions each, one batch inversion); the kernel spectrum of length `Lx` (one forward transform): at most `22,417,185` operations (the K^2 loops at 7 per iteration under 4.2) (`KERNEL_ITEMS`), charged `KERNEL = 100,000,000`. (iii) One extension from `U_(t+1)` (array `A`) to `zeta U_(t+1)` (array `B`), `434,790,052,409,540`. One step `450,063,056,149,696`; 31 steps `13,951,954,740,640,576`.

The prefix, before step 1 of 4.6: its own stage-entry tables and allocations (charged as the table row and the allocation row of the charge table of 4.6, `165,425,793 + 5,100,284,276`); `g` on `O1` and `O2` into `A` and `B` exactly as step 2 of 4.6 (`403,656,908,222,626 + 226,050,772,566,032`); the values on `O2` are overwritten by one extension from `O1` to `zeta O1` (`434,790,052,409,540` and `KERNEL`); the 31 steps; the interpolation of `g^(31)` from its values on `U_31` (`n1 >= m + 1` points determine a polynomial of degree `m`; the inverse inner transforms and the two chirp correlations of step 8 with the kernel of these nodes, charged (this entry) as one of the two identical interpolations of step 8, which interpolates `R2` and `g` with the same program, `1,123,653,014,008,006 / 2 = 561,826,507,004,003`, plus a margin of `10^9`, and `KERNEL`) into the array of `g` in the form stage B leaves it (its coefficients above `m` come out zero); then `B`, `A` and the tables are freed. Prefix total `15,578,285,446,552,846`. Stage C then runs the eight steps of 4.6 on `g := g^(31)` with the exponent `e' = (p-1)/2^32`: 185 loop steps (140 with `b = 0`, 45 with `b = 1`), the base's 216 less its last 31, all with `b = 0` (`(p-1)/2 = 2^31 * 3 q'`, `3 q'` odd). Row C `= 193,522,802,771,962,034 - 31 * 879,578,251,813,272 + 15,578,285,446,552,846 = 181,834,162,412,303,448` (Appendix G).

Exactness. Every map is exact (the Graeffe identity, exact inner transforms, the exact Lagrange interpolation at distinct nodes of lemma 4.7); no premise is added to the time or the memory. The zero test of step 5 of 4.6 now concerns `g^(31)`; its probability bound is 9.2(b) (`2^-140.4`). A toy-size run of exactly this construction (`h = 2^4`, `K = 3`, `m = 40`, 8 steps, Appendix G2) checks the pairing, the output positions, the extension to the negated nodes in its diagonal-Toeplitz-diagonal form and the interpolation against the coefficient-domain Graeffe transform.

Stage F (the scan). Stage E returns a root `y` of `G`, `y = S^(2^31)` for a usable root `S = s0^2`; then `s0^(2^32) = y`, and the solutions of `s^(2^32) = y` are `t eta^i`, `i < 2^32`, for one solution `t` and `eta` of order `2^32`; `t = y^u` with `u = (2^32)^-1 mod (p-1)/2^32` is one, because `y^((p-1)/2^32) = s0^(p-1) = 1`. `eta^(2^31) = -1`, so `i < 2^31` covers every `s` up to sign, and `F(c + s) = F(c - s)` does not depend on the sign. The scan evaluates `L(c' + s)` and `L(c' - s)` (`c' = c + E0_0`, Appendix L) for `s = t eta^i`, `i = 0, 1, ...`, and stops at the first equality; it reaches `s0` or `-s0` at the latest, and any `s != 0` with `L(c' + s) = L(c' - s)` gives a collision by 2.4 (stage G verifies it). Per candidate at most `600` operations (`s := s eta` 1, `c' + s` and `c' - s` 2, two calls of `L` at `279 + 2`, the comparison and its branch 2, the loop 3, a move 1; charged 600), `2^31` candidates at most, and `6,000` for `t = y^u` (field operations at 10, the stage-F rule of section 6): row F `47,012 + 6,000 + 218 + 2^31 * 600 = 1,288,490,242,030` (`218`: the load of the constants of `L` before the scan, L.3). `zeta`, `eta` and `u` are offline literals (6.2: three exponentiations, inside the declared cap).

Memory. The prefix runs at the entry of stage C, where the live set is the twiddle table and the arrays left by stage B (the array of `g`), and holds two more arrays of `n1` words (`A`, `B`) and its tables: `2.0000` arrays above the entry of stage C against the `3.0000` of the stage-C live peak of 4.6, so it stays below that peak; `A` and `B` are taken from the low end of the pool above the twiddle table and freed, last allocated first freed, before stage C proper, which restores the entry state of the pool; the prefix's tables are slab blocks of the classes of the stage table, freed before stage C proper builds its own, so no slab-class peak rises. The arena is unchanged; the prefix and scan code add `32,768` bytes (section 7).

## 5. Why the output is a collision

By sections 2-3 and 4.3G: a root `y` of `G = gcd(g^(31), R - 1)` is `S^(2^31)` for a usable root `S` of `g_c` (lemma of 4.3G), and the scan of stage F finds `s != 0` with `F(c+s) = F(c-s)` (it reaches `+-sqrt(S)` at the latest), `c+s != c-s`, so the canonical pairs of section 2 differ and collide. Stage G recomputes both reference hashes and compares them; the algorithm outputs only if they are equal and the pairs differ; it never outputs a non-collision. This section is a statement about the output of a successful run, and holds for every coin sequence. It contains no probability.

## 6. Ledger: worst-case operation count (primitive operations; `C(12) = 468`)

Notation: `T_fixed` = init (twiddle table) + setup (the line) + the plan_invN misses + stage H + stage I; `T_trial` = stages A to D of one trial, stage E at its cap, stages F and G, the trial loop and the allocator reset after an ABORT (charged in every trial); `T_off` = the offline bound of section 6.2. The claim is `N_max = T_fixed + K * T_trial + T_off` with `K = 1` (one centre, section 9.2), and `time_log2 = ceil_5(log2(N_max / 468))`.

Every stage is charged by the rules of section 4.2 where it executes. Every trial is charged as if its gcd had degree 0 in stages A to D (the larger case), and in addition with stage E at its cap, stage F at its worst case and stage G.

| row | what is charged | operations |
|---|---|---:|
| init | twiddle table of `2^(32-1)` elements (`ntt_init(32)`: 5 operations per element, loop control, the roots of unity, the inversions of the setup) | 17,179,887,292 |
| setup | the line (`line_setup`) | 4,910 |
| A (per trial) | stage bookkeeping 1,000, loop test and update 5, the coin draw 31, one allocation | 1,382 |
| B (per trial) | (Appendix L, mpjunior92 `c667182d`: each evaluation by the program `L`, `279` operations, in place of `468`) `297` cosets of `6,442,450,944` points, each point with two evaluations of `F` (at `c' + s` and `c' - s`), each one execution of `L` at `279` operations, the load of the `109` constants of `L` at the start of each coset (`64,746`) and `c' = c + E0_0` (1), the point loop on root tables `38,947,109,800,110` (yukonautominer entry, Appendix B; was `482,178,798,452,738`), the interpolation (yukonautominer entry, second change, Appendix B.R): `891` inverse transforms of `2^31`-point rows in block form `110,561,237,813,169`, the fused pass (3-point combines, untwist, input of the solve) `27,442,693,537,792`, the geometric solve of the cosets (two correlations of length `768` per position, transforms in block form) with the stores `625,162,554,703,872`, the leading coefficient, constants and bookkeeping `1,000,000,000` (was `1,382,756,217,219,062` for the `297` inverse transforms of size `6,442,450,944`, the solve and the normalisation) | 1,869,796,221,065,034 |
| C (per trial) | (4.3G, akki-rock05 `bdc5ccfe`: the value-domain Graeffe prefix, 31 steps, and 185 loop steps in place of 216) `S^((p-1)/2^32) mod g^(31)` in the value domain (section 4.6): the Barrett start (Newton reciprocal and the product for `q`), the evaluations of `g` and `q`, the batch inversion, `185` steps (45 with `b = 1`), each two pointwise passes and two extensions, the exit and the two interpolations | 181,834,162,412,303,448 |
| D (per trial) | half-gcd of `(g^(31), R - 1)` (sections 4.4, 4.4.1, 4.4.2), charged for the normal remainder sequence with the quotient and return tests; any other sequence ends the trial after a prefix of this work (section 6.3); the aligned split of 4.4 | 89,679,367,473,307,777 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16`, register-resident, each at most `R(16) = 196,915` with its draw (Appendix S), the stage bookkeeping 1,000 and the load of `G` into registers 200 | 12,603,760 |
| F (per trial) | (4.3G) `t = y^u`, the load of the `109` constants of `L` once before the scan (`2 * 109 = 218`, L.3) and the scan of at most `2^31` candidates at 600 (4.3G); square root, back-map (below) | 1,288,490,242,030 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 468 + 32` | 10,392 |
| trial loop | the test and increment of the trial counter and the bookkeeping of the trial: at most 12 | 12 |
| ABORT reset (per trial) | the reset of the allocator when a test of stage D (quotient, return or window) or the zero test of stage C (4.6 step 5) fails and the trial ends (section 6.3): the 47 free-list heads (classes 7 to 53), the end of the slab area, the two ends of the pool and the header of its free middle block; at most 1,000, charged in every trial | 1,000 |
| plan_invN misses | one per distinct plan size (57 sizes) | 176,073 |
| H | canonical encoding of the output (6 conversions, 384 digits) | 5,644 |
| I | output of the answer: formatting (`400 * 8,192`), loops, entry, one `write`, one `exit_group` | 3,384,436 |
| offline | section 6.2 | 1,000,000 |
| **N_max** | `T_fixed + T_trial + T_off` | **273,384,631,793,993,190** |

Row C is the sum of the charges of section 4.6; row D is the charge of the half-gcd of sections 4.4, 4.4.1 and 4.4.2 with the products of 4.5, on the normal remainder sequence (6.3).

`N_max = 273,384,631,793,993,190` operations `= 584,155,196,141,011.09` units, `log2(N_max / 468) = 49.0533450382`, claimed as `49.05335` (rounded up at five decimals; yukonautominer entry, second change, Appendix B.R; `1be3fe7c` had `274,004,220,525,157,419` and `49.05662`); `T_trial = 273,384,614,609,534,835` (yukonautominer entry, second change, Appendix B.R; was `274,004,203,340,699,064`) (yukonautominer entry, the point loop of Appendix B in row B; `e57ceae8`: `N_max = 274,447,452,213,810,047`, `T_trial = 274,447,435,029,351,692`, `49.05895`). Appendix G itemises the prefix and the rows B, C, E and F from the rows of `24fb2d0c`, and the rows of the table above sum to `N_max`; row D is the count of our program with the aligned split (4.4).

Stage B charges each of the `3,826,815,860,736` evaluations of `F` as one execution of the line program `L`, `135 + 12 * 12 = 279` operations (Appendix L, checked against the reference rounds in L.2); the point loop of Appendix B (yukonautominer entry), `38,947,109,800,110` (was `482,178,798,452,738` for the loop of `e57ceae8`, `252` per point and 2), is charged on top, and the rest of row B was unchanged (section 3): `2,932,616,640,881,891 - 482,178,798,452,738 + 38,947,109,800,110 = 2,489,384,952,229,263`. (yukonautominer entry, second change, Appendix B.R) That rest, `2,489,384,952,229,263 - 3,826,815,860,736 * 279 - 64,746 - 1 - 38,947,109,800,110 = 1,382,756,217,219,062`, is replaced by the itemised interpolation `763,167,486,054,833`: row B `1,869,796,221,065,034`.

Stage E at its cap. The trial enters stage E only when `1 <= deg G <= DMAX`; stage E opens with 1,000 (stage bookkeeping) and runs a round for each pass of the isolation loop until `deg G = 1` or `Z` rounds have been made. A round at current degree `d` costs `R(d)`: the coin draw 31, the zero test of the shift (5, and at most 2 for the replacement of a zero draw by 1) and one negation; the Taylor shift (`taylor_shift`: two allocations, three loops of `d + 1` steps with their loads, stores and loop control, the schoolbook product of two polynomials of `d + 1` coefficients, two inversions and one exponentiation by `d`); `Z^((p-1)/2) mod G` by schoolbook square-and-multiply (`pow_half`: 253 modular squarings, each `2d + 3 d (d-1)/2 + 2 d^2` field operations and an allocation and a free, and 45 multiplications by `Z`, each `2d` field operations; because the memory-access charge adds 9 operations per field operation, every field operation of `pow_half` is charged 10); two classical gcds (`gcd_cl`: at most `d` outer iterations, each with one inversion charged `2,640` operations (the 330 field operations of `x^(p-2)` and the 2,310 control operations of its bit loop), at most `2d + 1` division steps, each charged at the largest row length); the copies, the tests and the frees. The cap charges every one of the `Z` rounds at `d = DMAX`, because `R(d)` is non-decreasing in `d`: `R(16) = 2,594,979`, of which `pow_half` is 2,471,032, the Taylor shift 11,700 and the two gcds 54,395 each. All allocations are charged at `L <= 16` live blocks (550 per allocation, 105 per free): in stage E the live blocks are the twiddle table, `G`, `S`, `S - 1`, `S + 1` and the two gcd arrays (at most 8), and at most four more inside the Taylor shift or the modular squaring. `E_cap = 1,000 + 3 + 64 * R(16) + 114 = 166,079,773`. Appendix S (mpjunior92 `c667182d`) replaces this stage E by the register-resident procedure (no Taylor shift, inversion-free gcd, every field operation charged once): `R(16) = 196,915`, row E `12,603,760`.

Stage F. After the stage bookkeeping (1,000), 12,000 control operations for the Tonelli-Shanks control and 2 more, the field operations of stage F are charged 10 each (the memory-access charge): the powers by `q` and by `(q+1)/2`, Tonelli-Shanks with parameter `m` falling strictly from 32 (an outer step with parameter `m` costs `m` squarings and 2 multiplications: at most `sum_(m=1)^(32) (m + 2) = 592`), and two back-maps (three fifth-root powers `x^e`, `e = (4(p-1)+1)/5`, two multiplications, two additions, two subtractions each), plus one addition and one subtraction: at most 3,401 field operations, so `F = 13,002 + 10 * 3,401 = 47,012`.

Every figure above is an upper bound that the algorithm meets or exceeds for every coin sequence and every target value (stage D by section 6.3): each loop bound is a constant or a function of `m` only, the trial loop is capped at `K` and tested at the start of each trial, the isolation loop is capped at `Z` rounds of degree at most `DMAX`, and the operations of each stage are counted under the rules of section 4.2.

### 6.2 Offline derivation of the literals (preprocessing)

The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer; the batch inversion of the root tables of 6.2a, yukonautominer entry, is counted in section 7); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 489 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); charged `4 * 489 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,622`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 211 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,445`. `T_off = 65,448 + 2,622 + 270 + 68,445 = 136,785` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise. The algorithm uses no other offline result: the line, its minors and the twiddle table are computed at run time and charged in `setup` and `init`. The leading coefficient `f_D(0)` of section 2.3 is a fact used in the proof; the algorithm re-derives it (stage B tests that the leading coefficient of `g_c` is nonzero and normalises by it).

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry e6dcb600)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g_c^(31), R_c - 1)`: every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centering division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); (c) the window test of 4.4.1 item 3 (2 tests, 2 operations each); a zero remainder inside hgcd or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state after the twiddle table (1,000 operations, charged in every trial) and the next centre is drawn. Lemma (prefix; e6dcb600, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each call splits at a k1 fixed by k (k1 = 2^(b-1) - 1, b the bit length of k, and k1 = ceil(k/2) in the top node, 4.4), or at k1 = 2^j - 1 by the rule of 4.4.2 (a function of k and the degree), and, with every quotient of degree 1, every degree in the tree is fixed by m and the number of quotients so far and the parameters of the second call and of the outer loop are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's hgcd calls and divisions produce has degree at least 94 (n >= 193), so a gcd of degree at most 94, and so every gcd of degree at most DMAX, first appears in the classical Euclid below degree 192, after a prefix of the degree-0 work. A zero remainder anywhere earlier (gcd degree above 94, a failed trial anyway) ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2(b)). Row D of section 6 is this charge, `89,679,367,473,307,777`.

6.2a (4.3G, akki-rock05 `bdc5ccfe`) The Graeffe prefix and the scan add three offline literals, `zeta` (order `2^32`), `eta` (order `2^32`, the same element may serve) and `u = (2^32)^-1 mod (p-1)/2^32`: three exponentiations and one inversion of at most 254 bits, at most `4 * 2,000` operations at the rule of 6.2, and `10,000` others, `18,000` in all; the offline total stays below the declared cap 1,000,000. (yukonautominer entry) The 110 literals of `L` (its 109 constants and `E0_0`) and the 454 words of the root tables of Appendix B (224 table entries, their inverses and 6 row constants), counted by the program of Appendix B (`count_offline.py`) in the charges of 6.2 (field operation 4, square-and-multiply bit step 3, output literal 324): `L`, `38,519` field operations (113 inversions among them) and `28,794` bit steps, `4 * 38,519 + 3 * 28,794 + 110 * 324 = 276,098` (L.1 bounded the constants of `L` in field operations only, without these charges and the output); the root tables, `1,699` field operations and `537` bit steps, `4 * 1,699 + 3 * 537 + 454 * 324 = 155,503`; at most `900` for the word operations of `e3`, `en` and the exponent `(p - 1)/(2B)`; the literal `1/2 = (p + 1)/2` of Appendix B, at most 30 word operations and its output, `414`. The whole offline work is at most `136,785 + 18,000 + 276,098 + 155,503 + 900 + 414 = 587,700 <= 1,000,000`, inside the declared cap that the ledger charges (working set: the two arrays of the batch inversion of the 227 table values and the current literal, at most 512 words, `16,384` bytes, section 7).

## 7. Memory

Five terms make up the memory.

(a) The code and static data of an implementation of the algorithm: 1,044,224 bytes of code (399,216, plus 645,008 for the bodies written four times per loop, 4.2, at most 16 bytes per instruction: the block-form passes, per direction and `k = 1..7` three more copies of the block body and the group-0 variant, `2 * 4 * 16 * 2,836` with a body of at most `2^(k+1) + 3 k 2^(k-1) + 3` instructions; the stage-C column kernels, three more copies of the per-position body of `ob4` to `ob128` (forward and inverse), `ob4m` and the three boundary kernels, `3 * 16 * 5,875`), 32 of initialised data and 4,851,196 of static tables and buffers (the 8,192-byte output buffer and the tables of the stages): 5,895,452 bytes; and 32,768 bytes (at most 2,048 instructions of 16 bytes) for the routines of this entry, the apply plans of 4.4.1 item 8, the chunked batch inversion and the two `omega` tables of 4.6: 5,928,220 bytes; and 5,472 bytes for the two row bodies of the node of 4.4.2 (the fold row, `8 * 22 + 3 = 179` instructions, and the two-output row, `8 * 20 + 3 = 163`), 342 instructions of at most 16 bytes: 5,933,692 bytes.

(b) The arena, which serves every array of the largest trial (the heap is inside the memory of the implementation; nothing is requested from the system at run time). Each block has a 64-byte header and a payload rounded up to a multiple of 64 bytes (section 4.2). The arena is the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (a trial frees every array but the twiddle table, and the simulation checks that the pool is back to that state at the end of the trial). The simulation records every allocation and free of the trial in the order of the program (the twiddle table, stage A, stage B, stage C, stage D; the temporary arrays of one call are allocated in the order of the walk and freed in the reverse order), checks that these events reproduce the live-set walk of every stage (bytes in use, peak, live blocks), and runs the allocator on them. By the prefix lemma of section 6.3 every size in the sequence is a function of `m` and of the shape of the recursion on the normal sequence (and the block counts of the products), so the sequence is the same for every input. The two-ended pool takes the blocks of more than 2^31 bytes and is simulated address by address (two lists in address order, the low one from the bottom and the high one, for the statements marked `# pool:H`, from the top; the first free block that fits on the request's side is cut from the side nearest its end; a free merges with its free neighbours and with the unused middle); its capacity is the largest sum of the extents of the two ends over the trial, `244,435,178,750,400` bytes (after stage C `244,435,178,750,400`, after stage D `244,435,178,750,400`), plus 128 bytes so that the unused middle is always at least 128 bytes. The live-set peak of the same sequence is `244,435,287,083,136` bytes (pool and slab blocks together). The arena is the pool's capacity (`244,435,178,750,400 + 128` bytes, the largest extent of the two ends, which is below the live-set peak), the slab area and `16,896` bytes (below), and exceeds the live-set peak by `47,136,572,992` bytes (`1.00019` times it). The slab classes take the blocks of at most 2^31 bytes (a block of at most `2^j` bytes gets a slot of `2^j` bytes; the free list of the class first, else a new slot from the end of the slab area), so the slab area is the sum over the classes of the peak number of live blocks of the class times `2^j`: `47,244,888,704` bytes. Stages E to I hold at most 16 live arrays of at most 17 elements (16 slots of 1,024 bytes), and the allocator keeps 47 free-list heads (classes 7 to 53) and the end of the slab area (48 words, 384 bytes): `16,896` bytes with a margin of 128. The arena is `244,482,423,656,128` bytes (the three terms, rounded up to 64 bytes), in the stage with the highest pool address, C. The peaks of the live set per stage (twiddle table, `g`, `F` and the live set of the stage; the arena above is larger): A 61,160,334,295,232; B 122,389,388,067,072; C 244,435,287,083,136; D 231,412,665,240,064; stage E and the later stages hold the twiddle table and a few arrays of at most 17 elements. The walk of stage D is the walk of the normal remainder sequence (6.3) with the pieces and windows of 4.4.1 and the apply plans of its item 8 (six arrays of `N` elements and the outputs per plan): every array of stage D has the length the normal sequence gives it, and a trial with any other sequence ends (ABORT) after a prefix of these allocations, so the walk bounds every trial. The largest transform has `3 * 2^32` points and uses roots of unity of order 3 and `2^32` (`p - 1` is divisible by 3 and by `2^32`); products that would need a longer transform are computed by blocks (section 4.5). The largest buffers are those of stage C, where the high-water mark is reached (the twiddle table of `2^(32-1)` elements, live in every stage, and section 4.6: `R1`, `R2`, `G1` and the array of `g`, `n1 = 1,909,112,963,072` elements each, the tables and the group buffer; the Newton phase of its set-up holds three arrays of `ell` elements and the forms of one product) and those of stage D (4.4, 4.4.1; the arena of the inversion-free node, `34,359,738,112` words at `j = 31`, 4.4.2).

(c) A stack bound of 65,536 bytes.

(d) The register file of the machine of claim.json: one file of 387 words (256 field registers and 131 integer address registers), each counted as a 256-bit word, 12,384 bytes.

(e) The working set of the offline derivation of section 6.2: 16 words of 32 bytes and the 64-byte digit buffer, 576 bytes.

Total: (a) + (b) + (c) + (d) + (e) = `244,482,429,668,316` bytes `= 2^47.79672` (the arena of the walk with the aligned split of 4.4). The rows of section 6 and this arena are generated by our counting program: it adds the charges of 4.2 over every call of the algorithm of section 4 in program order and runs the allocator of 4.2 on the same allocation sequence; each term is the closed formula stated in sections 4 and 6, and the program is not attached. The memory penalty is `max(0, 47.79673 - 20) = 27.79673`. The offline derivation of section 6.2 handles one literal at a time; its working set is term (e). The algorithm has no stored advice and no precomputed data beyond the constants of section 6.2; the twiddle table is built at run time and charged in stage "init". Appendix L.4 adds `16,384` bytes of code and static data (`L` as one subroutine, its constants, the call site and the register-resident stage E of Appendix S): `244,482,429,684,700` bytes. 4.3G adds `32,768` bytes of code and static data (the Graeffe pass, the node-set routine, the scan and three literals): `244,482,429,717,468` bytes; with (yukonautominer entry, Appendix B) `65,536` bytes more of code and static data (the point loop of at most 400 instructions of 16 bytes, its 454 table words and the literal `1/2`, `14,560` bytes) and `16,384` bytes more of offline working set (the batch inversion of the root tables, 6.2a), footprint `244,482,429,799,388` bytes; with (yukonautominer entry, second change, Appendix B.R) `1,114,112` bytes more of code and static data for the interpolation of stage B (`65,536` bytes of code: the fused pass, its three rotations and the leading-coefficient path, at most 4,096 instructions of 16 bytes, with the routine of the once-per-trial constants, the row inverses and the transforms of length `S` using the block bodies of (a) and the radix-3 body of 4.2; and `1,048,576` bytes of static buffers and tables, at most 32,768 words: the three input buffers of the first correlation, the input buffer of the second, the work buffer and the two spectra, `7 S = 5,376` words, the chirp scalings `z^{-C(i,2)}`, the `3 kappa` running factors and the `kappa` steps, `5 kappa = 1,485` words, and the working set of the once-per-trial constants, which also uses the input and work buffers of the solve before the first position), footprint `244,482,430,913,500` bytes `= 2^47.7967241`, claimed as `memory_log2_bytes = 47.79673` (rounded up at five decimals); the prefix's two arrays stay below the stage-C live peak and are freed before stage C proper (4.3G), so the arena and the allocation walk from the entry of stage C proper on are those above.

## 9. Success probability and the premises `H-ONE` and `H-NORMAL`

### 9.1 The premise `H-ONE`

Notation. `p` is the Pallas prime, `D = 5^18`, and `F` is the fixed polynomial of section 2.3 at r = 12 (degree `D`, leading coefficient `f_D(0) != 0`). `g_c` is the monic odd part about the centre `c` (section 3, degree `m = 1,907,348,632,812`), and `G(c, t) = (F(c + t) - F(c - t)) / (2 t) = g_c(t^2)`. For `c` in `F_p`, let `k(c)` be the number of nonzero squares `S` with `g_c(S) = 0`; this is `deg G_c` of section 3, the degree of `gcd(g_c, S^((p-1)/2) - 1)` (with the Graeffe prefix of 4.3G, `1 <= deg G <= k(c)` when `k(c) >= 1`). `E_c` is the event `1 <= k(c) <= DMAX` (`DMAX = 16`) under which stage E runs.

**Premise `H-ONE`.** The number of centres `c` in `F_p` with `1 <= k(c) <= 16` is at least `0.3931 p`. Equivalently, for `c` uniform on `F_p`, `P(E_c) >= q = 0.3931`.

Four fields (as in claim.json). **Statement:** the premise above. **Role:** score-critical. **Scope:** the fixed target `poseidon-orchard-r12-prefix-v1`, this line construction (the line `j = 0` of the first two rounds, section 2) and the polynomial `F` of section 2.3, with centres uniform on `F_p`. Nothing is claimed for other round counts. **Limitations:**
- The premise concerns this `F`, not every polynomial of degree `D`. It is false for permutation polynomials: every pure composition of maps `x -> a x^5 + b` is bijective and has `k = 0` at every centre. It is also false for a decomposable `F` with imprimitive monodromy (the axis line of 10.3, Theorem C).
- It is false at one layer (`F_1`, `m = 2`: the law of 9.3(a) gives exactly 0.375) and true at two and three layers (9.3(c)).
- The value `0.3931` is `0.3934693 - 0.3931 = 0.0003693` below the value `1 - e^(-1/2) = 0.3934693` of the law of 9.3(a), and below the four-moment Bonferroni bound `151/384 = 0.3932292` (9.3(b)). With `delta = 0.003` (9.5), the bound of 9.2 needs `P(E_c) >= 0.393000000000002345`.

What the premise does not contain: no random-polynomial model; no independence of centres (one centre is drawn); no statement about the remainder sequences (that is `H-NORMAL`, 9.5); and nothing about the cost.

### 9.2 The success bound with one centre

(a) *Centre.* The centre is one draw (4.1.1) and lies within statistical distance `eps_coin < 2^-128` of uniform on `F_p`; the exact value is 1.574e-39 (2^-128.90). So `P(E_c) >= q - eps_coin` for the drawn centre.

(b) *The ABORT of stage D and the zero test of stage C.* Let `N_c` be the event that the remainder sequence of `(g_c^(31), R_c - 1)` (4.3G; `R_c = S^((p-1)/2^32) mod g_c^(31)`) is normal down to its gcd: `deg(R_c - 1) = m - 1` and every quotient of degree 1 (section 6.3). By the premise `H-NORMAL` (9.5), `P(not N_c) <= delta = 0.003` for `c` uniform.

Let `Z_c` be the event that `g_c^(31)` vanishes at a point of the set `O1` of the value-domain stage C; its zero test (section 4.6) ends the trial. `g_c^(31)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^31` values `x` with `x^(2^31) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` (before normalisation) is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so it has at most `D - 1` roots. Each residue is drawn with probability at most `4/2^256` (4.1.1). Hence `P(Z_c) <= delta_C = 2^31 n1 (D - 1) 4 / 2^256 = 5.403e-43 (2^-140.4)`, proved, no premise.

If `E_c` and `N_c` hold and `Z_c` does not, stages C and D run to their end and return `G = gcd(g_c^(31), R_c - 1)` with `1 <= deg G <= DMAX` (lemma of 4.3G).

(c) *Isolation.* If `E_c` holds, stage E fails with probability at most `eps_iso = 2.371e-15 (2^-48.58) < 2^-48`, over words that are fresh for that stage (lemma 9.4).

(d) *The bound.* A trial with `E_c`, `N_c`, not `Z_c`, and a successful isolation ends in a verified collision (sections 2-5). For `c` uniform, `P(E_c and N_c and not Z_c) >= q - delta - delta_C`. So, with `K = 1`,

`P[success] >= 1 - (1 - q + delta + delta_C)^K - K (eps_coin + eps_iso) = q - delta - delta_C - eps_coin - eps_iso = 0.390099999999997615 >= 0.39009`

with `q = 0.3931`, `delta = 0.003` and `K = 1`. This is the form of bradcush's entry 1aa56884 (9.2(f) there) at `K = 1`. The bound stays at least 0.39 for every `delta <= 0.0030999` at `q = 0.3931`, and for every pair with `q - delta >= 0.390000000000002345`. The probability is over the random words of 4.1.1 for the fixed target. It is not a probability over targets and not a sampled frequency, and no run of this algorithm at r = 12 enters it.

(e) *Why one centre needs `H-ONE`.* Two moments of `k` cannot give 0.39 with one centre. The law of 9.3(a) has the exact values `E[k] = 1/2` and `E[k(k-1)] = 1/4`, and the sharp lower bound on `P(k >= 1)` over all laws with these moments is `3/8 = 0.375`: the law `P(0) = 5/8`, `P(1) = 1/4`, `P(2) = 1/8` attains it. With three moments the bound is still 0.375. This is why entries built on two moments (our earlier premise `H-GEOM-w1`, and gta6rp's linear two-moment bound) use two centres. One centre needs a statement about the event itself, or four moments (9.3(b)).

### 9.3 Where the number comes from (support of `H-ONE`; not used in the bound)

(a) *The law.* The roots of `G(c, t)` in `t` are `+-t_1, ..., +-t_m`, where `u_i = t_i^2` are the roots of `g_c`. So the Galois group `Gamma` of the cover `G(c, t) = 0` of the `c`-line acts by signed permutations: `Gamma` is a subgroup of the hyperoctahedral group `B_m` (10.3, Grok job 137). For a centre off the branch locus, `k(c)` is the number of positive fixed points of the Frobenius element: the indices `i` with `t_i` in `F_p`.

For a uniform element of `B_m`, the binomial moments of this number are `E[C(k, j)] = 2^-j / j!` for `j <= m`, so `P(k >= 1) = 1 - sum_(j <= m) (-1/2)^j / j!`. This is 0.375 at `m = 2`, 0.3958 at `m = 3`, 0.3932 at `m = 4`, and 0.3934693403 for every `m >= 12`: the Poisson(1/2) value `1 - e^(-1/2)`. The tail is negligible: `P(k > 16) < 2.3e-20`. With Chebotarev's theorem (Frobenius elements equidistributed in `Gamma`), this law is the frequency over the centres.

(b) *Moments and counts.* `E[C(k, j)] = N_j / (2^j j! p)`, where `N_j` is the number of points `(c, t_1, ..., t_j)` over `F_p` with `G(c, t_i) = 0`, `t_i != 0` and `t_a^2 != t_b^2` (for `j = 1, 2` these are the counts `N*` and `N_off` of our earlier premise `H-GEOM-w1`).

For every integer `k >= 1`, `sum_(j=1..4) (-1)^(j+1) C(k, j) = 1 - C(k-1, 4)`. This is 1 for `k <= 5` and at most 0 for `k >= 6`, and the sum is 0 at `k = 0`. So `1_(1 <= k <= DMAX) >= k - C(k, 2) + C(k, 3) - C(k, 4)` for every integer `k >= 0`, and `P(E_c) >= S_1 - S_2 + S_3 - S_4` (Bonferroni at order 4). With the moments of (a) this is `151/384 = 0.3932292`.

Hence `H-ONE` follows from four count statements, `N_1 >= (1 - eps) p`, `N_2 <= (1 + eps) p`, `N_3 >= (1 - eps) p` and `N_4 <= (1 + eps) p`, with `eps <= 0.0032835`. The premise is stated as the weaker statement `H-ONE` itself.

(c) *A theorem at two and three layers.* Let `F_N` be the truncation of 10.3: the first `N` S-box layers, degree `5^N`. On the deployed constants and the algorithm's line, 10.3 gives the arithmetic monodromy `Gamma = B_12` at `N = 2` and `Gamma = B_62` at `N = 3` (`pi(Gamma) = S_m`, `K = F_2^m`).

The geometric monodromy is normal in `Gamma` with a cyclic quotient. It therefore contains the commutator subgroup `{(eps, pi) : pi in A_m, prod eps = 1}` of `B_m`. That subgroup acts transitively on ordered `j`-tuples of signed distinct indices for `j <= m - 2`: `A_m` is `(m-2)`-transitive, and a free sign fixes the parity.

So for `j <= 8` the curve counted by `N_j` is absolutely irreducible, a complete intersection of degree at most `(5^N - 1)^j`. The Aubry-Perret bound gives `N_j = p (1 + rho_j)` with `|rho_j| <= (5^N - 1)^(2j) p^(-1/2)`: below `2^-53` at `N = 2` and below `2^-15` at `N = 3` (`j <= 8`).

The Bonferroni bounds of orders 7 and 8 then give `0.39346933 <= P(E_c) <= 0.39346944` for `F_2` and for `F_3`. At these depths `H-ONE` is a theorem, with margin 0.00036933.

 At `N = 4`, the cycle types `(312)` and `(311,1)` of 10.3 make `pi(Gamma)` 2-transitive of degree 312. The only such groups are `A_312`, `S_312`, and the groups between `PSL(2,311)` and `PGL(2,311)`, whose non-identity elements fix at most two points. Centres with `k(c) = 3` and `k(c) = 4` occur (our runs, 10.5.1), and the 312-cycle is odd, so `pi(Gamma) = S_312`. The sign kernel at `N = 4` is not computed.

(d) *Measured.*
-  Toy fields, exact over all centres: deployed constants reduced modulo `p = 1,048,627` and six random-constant seeds, 3 to 8 S-box layers, partial rounds included, 27 cases. `P(k >= 1)` lies between 0.39214 and 0.39436; the largest deviation from 0.3934693 is 0.00133, that is `1.36 / sqrt(p)`.
- The real field: the organizer-run tests of 10.5.1 and our runs, reproducible observations at `m = 12` and `62`; no probability bound is drawn from them.

(e) *The extrapolation.* At `N = 18` neither the monodromy nor the counts can be computed. Weil's bound exceeds `p` for `j >= 2` (relative error `2^40.2` at `j = 2`).

The premise states that this `F` stays within `0.0003693` of the law of (a) (`q = 0.3931 <= 151/384 = 0.3932292`): no structure appears between the third layer and the 18-th that changes the law of the positive fixed points by 0.1%.

The measured deviations shrink like `p^(-1/2)` and do not grow with the degree. On the toy fields the deviation is `1.36 / sqrt(p)` . The counts of Grok job 139 give `eps ~ 3.1 / sqrt(p)` over degrees 5 to 1,953,125 (10.3).

### 9.4 Lemma (isolation), proved

**Lemma.** Let `G` be monic of degree `d` with `2 <= d <= DMAX`, a product of `d` distinct linear factors over `F_p`. In one round of 4.1.2 (`a` is a coin draw, with 0 replaced by 1), with probability at least `w = (4 (p-3)/2 - S3)/2^256 = 1/2 - 7.869e-40` (`S3` of 4.1.1) both `G_+` and `G_-` are nonconstant, and then the kept part has degree at most `floor(d/2)`. The degree never increases. Hence after `Z` rounds the probability that `deg G >= 2` remains is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1]`, which for `DMAX = 16`, `Z = 64` equals at most 2.371e-15 (2^-48.58) (the exact sum below).

*Proof.* Let `u != v` be two roots of `G`, `chi` the quadratic character on `F_p`. In a round the roots of the shifted `G` are `r + a`. If `a` is not `-u`, not `-v`, and `chi(u+a) != chi(v+a)`, then exactly one of `u+a`, `v+a` is a nonzero square and the other a nonsquare; so `(u+a)^((p-1)/2) = 1` for one and `-1` for the other, one root lies in `G_+` and the other in `G_-` (a root of the shifted `G` is a root of `Z^((p-1)/2) - 1` iff its character is `+1`, of `Z^((p-1)/2) + 1` iff it is `-1`). Both parts are then nonconstant, their degrees sum to at most `d`, and the smaller has degree at most `floor(d/2)`. The number of `a` with `chi(u+a) chi(v+a) = -1`: `sum_(a != -u,-v) chi((a+u)(a+v)) = -1`, because the quadratic `a^2 + (u+v) a + uv` has nonzero discriminant `(u-v)^2` (the standard evaluation of a quadratic character sum), so the count of `a` outside `{-u,-v}` with product `-1` is `((p-2) + 1)/2 = (p-1)/2`, at least `(p-3)/2` of them nonzero. Every residue is taken by the draw with probability `3/2^256` or `4/2^256`, and `4/2^256` for all but `S3` of them (4.1.1), so the `(p-3)/2` nonzero values of `a` listed have together probability at least `(4 (p-3)/2 - S3)/2^256 = w` (a zero draw is replaced by 1, which only adds probability). A part is always a divisor of `G`, so the degree is nonincreasing whatever happens in a round that is not of this kind. Conditional on any history of earlier rounds, the next `a` is made of fresh random words, so every round is of this kind with probability at least `w`, and at most `ceil(log2 DMAX)` such rounds bring `d <= DMAX` to 1 (16 -> 8 -> 4 -> 2 -> 1). The failure probability is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15 (2^-48.58)`. This is a proved bound under the random words, not a premise and not a sample.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries e6dcb600 and 1aa56884, with the allowance and the organizer-run tests of gta6rp's entry fe269c23)

**Premise `H-NORMAL`** (akki-rock05 `bdc5ccfe`: for the Graeffe-transformed pair of 4.3G). For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)`, where `g_c` is the monic odd part of section 3 (degree `m = 1,907,348,632,812`), `g_c^(31)` its transform after 31 Graeffe steps (4.3G, monic of degree `m`) and `R_c = S^((p-1)/2^32) mod g_c^(31)`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.003` (`2^-8.38`).

Four fields (as in claim.json). **Role:** score-critical for the success probability only. The time and memory bounds hold for every sequence: stage D is charged for the normal sequence, every division tests its quotient and every call its return, and on any other case the trial ends after a prefix of the charged work (6.3). **Scope:** the pairs `(g_c^(31), R_c - 1)` (4.3G) of the target `poseidon-orchard-r12-prefix-v1`, `c` uniform on `F_p`; nothing is claimed for other round counts. **Extrapolation and evidence:** for a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes; each is a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-171.4`. (For the transformed pair of 4.3G the cited m = 312 runs and the sibling-target runs are of the untransformed pair and are not support for the restated premise; its support is the -g31 tests at m = 12, 62 (organizer-run, predictions until a report exists) and akki-rock05's local runs of the -g31 programs (`bdc5ccfe`): 96 transformed sequences at m = 12 with this program, and with the same construction in their r = 9 program (the truncations F_2, F_3, F_4 are the same polynomials at every r) 1,024 + 24 + 2 transformed sequences at m = 12, 62, 312, every quotient of degree 1.) That bound does not transfer directly, because the coefficients of `R_c` have degree about `p` in those of `g_c^(31)`; the premise asserts far less than random-pair behaviour, an abnormality probability of at most `delta = 0.003`, which is all the bound of 9.2(d) uses (every `delta <= 0.0030999` keeps it at least 0.39). Organizer-run tests (10.5.1; predictions until a report exists): the experiments `euclid-normal-n2-t256-l2-g31-a` and `-g31-b` compute the complete sequence of the transformed pair `(g_c^(31), R_c - 1)` (4.3G) for this construction on the truncation `F_2` of the digest polynomial (10.3; `m = 12`) at 512 organizer-seeded centres each, and return a witness pair exactly when both sequences of a trial are normal; the one-centre tests also compute it at `m = 12` and `62`; every computed sequence is expected to be normal, and the counts are reproducible observations, not an estimate of `delta`. Our runs of an earlier version of the program (its normality computation, before the one-centre tests were added): 1,066 sequences at `m = 12`, `62` and `312`, every quotient of degree 1 (10.5.1). Reported by our earlier entries, not organizer-run (10.5): the complete sequences on the sibling targets with `r' = 0` and `r' = 1` partial rounds (`m = 7,812` and `39,062`), every quotient of degree 1 in all 10 runs. **Limitations:** the organizer-run tests reach `m = 62` (our own runs `m = 312`, the sibling runs `m = 39,062`), far below `m = 1,907,348,632,812`. Normality is computed inside the submitted program; the runner checks only the returned witness pairs, so the tests are evidence under trusted execution of that program, which is printed in full in `experiments/exp_euclid.py`.

## 10. Evidence

This section is the evidence for the premise `H-ONE` and for the digest of the target. The computations of 10.3 are ours; the experiments of 10.2 are run by the organizer's runner. None of it enters `success_probability` or the bound of section 9, and none is a lower bound on the probability of `E_c`.

### 10.2 The organizer experiments declared in `experiments/manifest.json`

Nine experiments of kind `python-message-pairs-v1` (five here, four in 10.5.1), run by the organizer's own experiment runner (the Orchard digest of the target is called by the runner). The three Python sources are 64,250 bytes together (with the -g31 option of akki-rock05 `bdc5ccfe`) (the limit for experiment sources is 65,536).

(a) `lowbits-birthday` (`experiments/exp_lowbits.py`, kind `python-message-pairs-v1`, event `digest-xor-mask` with mask `fffc` followed by 30 zero bytes and expected value zero). For each organizer trial the program searches at most 1200 fresh inputs derived from the trial seed for two distinct canonical messages whose digests of the selected target `poseidon-orchard-r12-prefix-v1` agree in the first 14 bits of the big-endian reading, and returns the pair (or two nulls). Its source is 15,748 bytes (the limit for experiment sources is 65,536). Its event is a reduced one on the digest of the selected target: the program computes its candidates with its own copy of the permutation (constants embedded), and a returned pair counts only if the organizer's callback gives digests that agree in those 14 bits, so a pair is accepted only when that copy agrees with the target. The digest map so checked is the map whose line polynomial `F` the premise concerns.

The experiment is run by the organizer's own experiment runner (python-message-pairs-v1, the Orchard digest called by the runner), and the intake report of that run is the evidence: 256 of 256 trials returned a verified pair at r = 12, and the output was byte-identical on repetition. Our own earlier local run of the same events (plain Python on our machine) agreed: 256 of 256 trials.

(b) `line-ladder-w6`, `line-ladder-w8`, `line-ladder-w10`, `line-ladder-w12` (`experiments/exp_line.py`, event `digest-xor-mask` on the first 6, 8, 10 and 12 bits of the digest, expected value zero). The program is the line construction of section 2 for the target at r = 12: it builds the line `j = 0` of the first two rounds (the point `Q`, the direction `(a, b)`, the vectors `alpha` and `beta`), evaluates `F(W)` as the remaining eighteen rounds applied to `alpha + beta W` (`deg F = 5^18`), and maps a point `W` back to the canonical pair `(nk, rho)` with the inverse S-box `x -> x^e` of 2.1 and 2.2. For each organizer trial it takes a centre `c` from the trial seed, scans the antipodal pairs `W = c + s`, `W = c - s` for `s = 1, ..., 150`, and at the first pair whose digests agree on the masked bits it maps both points back, checks both messages against the full permutation inside the program and returns them (else two nulls). A returned pair counts only when the runner's own digest of the two canonical messages agrees on those bits, so each counted trial is a pair of antipodal points of the line construction whose digests `F(c+s)` and `F(c-s)` agree at width `w`: the reduced-width form of the event `F(c+s) = F(c-s)` that the premise `H-ONE` is about (a root of `g_c`). The count of returned pairs at each width is a reproducible observation of the construction's own antipodal pairs on the target; no probability, rate or population bound is drawn from it (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed), and it does not enter section 9.

The intake report of the organizer's run records 219, 120, 33, 11 of the 256 trials with a verified pair for `w` = 6, 8, 10, 12 respectively, and byte-identical output on repetition. 

### 10.3 Computed theorems and computations for the generic line (Grok, jobs 135 and 136)

Grok (xAI), our research partner, computed the hypotheses (a) and (b) of this section exactly over the Pallas field for a toy permutation, by exact computation (the cycle types, factorisations and leading coefficients below are the printed results): width 3, S-box `x -> x^5`, `M = [[2,1,1],[1,2,1],[1,1,2]]` (every minor nonzero mod `p`), round `i` adds the constants `(3i+1, 3i+2, 3i+3)`, every round full, output coordinate 0, on the generic line `(L, 2L+1, 3L+5)`. Notation as in 9.1: `D = deg F`, `G(c,t) = (F(c+t) - F(c-t))/(2t) = H(c, t^2)`, `m = (D-1)/2`; the cycle types below are those of `H(c, u)` (or of `F(x) - a`) at the stated values over `F_p`, which by Dedekind give elements of the arithmetic monodromy.

* **Theorem A (one full round).** `D = 5`. The curve `G = 0` is absolutely irreducible (`F'` has 4 simple roots, so `u` is not a square in the function field); the cycle types of `F(x) - a` at `a = 8, 1, 5` are `(5)`, `(4,1)`, `(2,1,1,1)`, so the arithmetic monodromy is `S_5`. The pair scheme `G(c,s1) = G(c,s2) = 0` is geometrically reduced and of pure dimension 1, and its part off `s1^2 = s2^2` has exactly one absolutely irreducible component defined over `F_p`: the resultant in `c` of `G(c,s1)` and `G(c,s2)` is a constant times `(s1-s2)^4 (s1+s2)^4 Phi(s1,s2)` with `Phi` of degree 8, and `Phi` is irreducible at specialisations of `s1` over `F_(p^k)` for `k = 2, 4, 8`, hence absolutely irreducible. So the hypothesis holds with `w = 1`, with no further assumption.
* **Theorem B (two full rounds).** `D = 25`, `deg H = 12`. The cycle types of `H(c,u)` at `c = 1, 9, 103` are `(12)`, `(11,1)`, `(7,1,1,1,1,1)`; a 12-cycle, an 11-cycle and a 7-cycle (7 is prime and at most 12 - 3) give, by Jordan's theorem, `A_12` inside the arithmetic monodromy, and the 12-cycle is odd, so it is `S_12`; the geometric monodromy is `A_12` or `S_12`, both 2-transitive. Hence `G = 0` is absolutely irreducible, the pair scheme is geometrically reduced of pure dimension 1, and the off-diagonal scheme `{H(c,u1) = H(c,u2) = 0, u1 != u2}` in the coordinates `(c, u1, u2)` is absolutely irreducible.
* **Theorem D (degrees).** For every `N <= 17` rounds and every listed line and schedule, the output coordinate has degree exactly `5^N` over `F_p` (the leading coefficient is an integer, nonzero mod `p`). This is the fact of section 2.3 (`deg F = D`) for the toy.
* The axis line `(L, 0, 0)` is a different case (Theorem C): there `F = R(X + c0)^5` is decomposable, its geometric monodromy is imprimitive, and the hypothesis fails (`w = 0`). The theorems above are for the generic line.

Our line is generic in this sense. The polynomial that the construction of section 2 produces is dense: in our miniature runs (`p` of 20 and of 24 bits, `r` up to 4, run twice with identical digests of the coefficient vectors) every coefficient of the digest polynomial in `W` is nonzero up to the 0 to 2 zeros expected of a random polynomial, each residue of the exponent modulo 5 and modulo 25 carries its fair share, and the polynomial `g` that the algorithm builds is dense likewise. This is evidence for `H-ONE` at one and two rounds on a generic line, with the group-theoretic certificate (an `m`-cycle, an `(m-1)`-cycle and a prime cycle of length at most `m - 3`) that proves it for any further explicit `F` it is computed for.

**Grok job 136 (first N full rounds, Orchard parameter tuple, generic line) and its re-run on the deployed constants.** Grok (xAI) computed the hypotheses (a) and (b) of this section exactly over the Pallas field for the Orchard tuple (width 3, S-box `x -> x^5`, `R_F = 8`, `R_P = 56`) and the generic line `(L, 2L+1, 3L+5)`, for the first `N = 1, 2, 3, 4` full rounds, with the round constants and MDS produced by the Hadeshash Grain generator and the same group-theoretic certificate as in Theorems A and B. Results: degree exactly `5^N` with a nonzero leading coefficient; `F'` has `5^N - 1` simple roots; (a) `G = 0` is absolutely irreducible and (b) the pair scheme is geometrically reduced of pure dimension 1 at `N = 1, 2, 3, 4`; `w = 1` at `N = 1` (the cofactor `Phi` of degree 8 of the eliminant is absolutely irreducible); at `N = 2` and `N = 3` the arithmetic monodromy of `H` is `S_12` and `S_62` (cycle types `(12)`, `(11,1)`, `(7,1^5)` at `c = 11, 10, 457` and `(62)`, `(61,1)`, `(59,1^3)` at `c = 57, 60, 152`), so the off-diagonal `u`-scheme is absolutely irreducible; at `N = 4` the cycle types `(312)` at `c = 349` and `(311,1)` at `c = 56` give a transitive, 2-transitive monodromy, which gives (a) and (b).

The Grain output differs from the deployed table (the organizer constants that `experiments/exp_line.py` embeds and that the runner's digest uses), so we ran the same program, unchanged, on the deployed constants and on the algorithm's own line: `F_N` is coordinate 0 after the first `N` S-box layers of the digest polynomial of section 2.3 (start state `alpha + beta W`; layers = rounds 2 and 3, full, then the partial rounds 4 and 5), so `F_N` has degree `5^N` and is the truncation of the polynomial `F` of the premise (`N = 18`; the line and the first layers do not depend on r). The results:

| N | layers of `F_N` | `deg F_N` | `m` | cycle types of `H(c,u)` found (value of `c`) | (a), (b) | `w` / off-diagonal scheme | monodromy of `H` |
|--:|---|--:|--:|---|:-:|---|---|
| 1 | round 2 | 5 | 2 | (2) at 3, (1,1) at 1 | yes | `w = 1` (`Phi` of degree 8 absolutely irreducible: irreducible of full degree over `F_(p^k)`, `k` = 2, 4, 8) | `S_2` |
| 2 | rounds 2, 3 | 25 | 12 | (12) at 8, (11,1) at 18, (7,1^5) at 1644 | yes | off-diagonal scheme absolutely irreducible | `S_12` |
| 3 | rounds 2, 3, 4 | 125 | 62 | (62) at 82, (61,1) at 24, (59,1^3) at 622 | yes | off-diagonal scheme absolutely irreducible | `S_62` |
| 4 | rounds 2, 3, 4, 5 | 625 | 312 | (312) at 121, (311,1) at 357 | yes | not computed | transitive and 2-transitive |

For every row the spot check of `F_N` against direct iteration of the rounds passed, the leading coefficient of `F_N` equals the one propagated through the layers (section 2.3), `F_N'` has `5^N - 1` simple roots, and `H(c,0) = F_N'(c)` at `c` = 1, 2, 5, 17. The cycle types are those of the square-free specialisations of `H(c,u)` at the stated `c`; for `N = 1` the discriminant of `H` is not a square (odd-exponent factors of degrees 2 and 2), and for `N = 4` the Jordan prime cycle `(307,1^5)` was not met in 929 specialisations (expected count 0.025), so the single-component statement is not made at `N = 4`.

So (a) and (b) hold for `F_N` at `N = 1, 2, 3, 4` on the deployed constants and the algorithm's line, `w = 1` at `N = 1`, and the monodromy of `H` is `S_m` at `N = 2` and `N = 3`. The premise `H-ONE` (9.1) extrapolates the measured trend (`w = 1` at `N = 1, 2, 3` on the deployed constants, below) to `N = 18`.
Under (a) and 2-transitivity of the monodromy of H, w is 1 or 2 (Grok job 137, lemma: with the arithmetic monodromy Gamma inside the hyperoctahedral group B_m, K = Gamma meet F_2^m is one of 0, <1>, E, F_2^m once pi(Gamma) contains A_m, and w = 1 exactly when K contains the even-weight subspace E, w = 2 otherwise; the witnesses of Grok job 136 establish the hypotheses). Measured on the deployed Orchard constants and the algorithm's own line (the F_N of proof.md 10.3, using the Frobenius cycle types of H(c, u) and their lifts to G(c, t) = H(c, t^2) over F_p): N = 1 gives K = F_2^2 and w = 1; N = 2 (m = 12) gives K = F_2^12 and w = 1, witnessed by the 12-cycle specialisations c = 8 (two 12-cycles on G, omega = 0) and c = 24 (one 24-cycle, omega = 1) and the even permutation c = 6; N = 3 (m = 62) gives K = F_2^62 and w = 1, witnessed by the 62-cycle specialisations c = 82 (omega = 0) and c = 102 (omega = 1) and the even permutation c = 1. So w = 1 at N = 1, 2, 3 on the deployed constants, a measured trend, and the lemma gives w = 1 or w = 2 given (a) and 2-transitivity.

**Grok job 139 (the counts of the premise on toy copies).** Grok (xAI) computed `N*` and `N_off` exactly for width-3 Hades toy permutations over prime fields `p < 2^22` with `p mod 5 != 1` (S-box `x -> x^5`, uniformly random MDS matrix and round constants, the line `(L, 2L+1, 3L+5)`, `N` full rounds and `k` partial rounds, `deg F = 5^(N+k)` up to 1,953,125), by the fibre counts `N* = sum_y m_y (m_y - 1)` and `N_off = sum_c 4 r(c) (r(c) - 1)` (checked against brute force on the small cases), on 1,316 generic seeds with `p >= 1024` (the five degenerate seeds, where the degree drops, are excluded). The relative error `eps_obs = max(|N*/p - 1|, |N_off/p - w|/w)` with `w = 1` is `<= 0.2197` for every generic seed with `p >= 2053`, and the least-squares fit is `eps_obs = 3.10 / sqrt(p)` for a typical seed (`5.17 / sqrt(p)` for the maximum of four seeds), with no dependence on the degree (adding a term linear in `deg F` moves `R^2` from 0.5508 to 0.5509; the mean of `eps sqrt(p)` is 2.3 to 3.7 for every degree from 5 to 1,953,125); at `p = 2,097,169` the largest generic `eps_obs` is 0.0068. These counts support the premise of 9.1: the deviations shrink like `3 / sqrt(p)` and do not grow with the degree.

### 10.5 Euclidean sequences on the sibling targets

The algorithm of section 4 at `r = 12` applies the Euclidean algorithm to `g_c` (degree `m = 1,907,348,632,812`) and `R - 1`, `R = S^((p-1)/2) mod g_c`. This section and 10.5.1 are the measured support of the premise `H-NORMAL` (9.5): stage D is charged for the normal remainder sequence and a trial ends at the first quotient of degree other than 1 (6.3). The digest polynomial of the same family at `r' = 0` and `r' = 1` partial rounds (same constants, same line `j = 0`, `F` of degree `5^6 = 15,625` and `5^7 = 78,125`, `m = 7,812` and `39,062`) is small enough to run the stage in full with `python-flint`: for each centre `c` we built `F(c + x)`, its odd part `g_c`, `R` by powering and the complete Euclidean sequence of `(g_c, R - 1)`. Results (centres `c` = 1, ..., 8 at `r' = 0` and `c` = 1, 2 at `r' = 1`): every quotient had degree 1 in all 10 runs, the sequences ended at the gcd (degree 0, or degree 1 at the r' = 0 centres 2, 4, 7) after `m - deg gcd` divisions, and at `r' = 0` the gcd had degree 1 (a usable root, a collision of the sibling target) at the centres 2, 4 and 7. Each `r' = 0` run takes about 20 s and each `r' = 1` run about 6 minutes on one core.

At `r = 12` the stages need about 244813 GB and 2.9e17 operations, which the organizer sandbox (128 MiB, 20 s) does not host; the counts at this `r` are the formula counts of sections 6 and 7.

### 10.5.1 Organizer-run tests: normality and one centre (`experiments/exp_euclid.py`)

Four experiments of kind `python-message-pairs-v1`, declared in `experiments/manifest.json` and run by the organizer's runner (program `experiments/exp_euclid.py`, 31,348 bytes (with the -g31 option of akki-rock05 `bdc5ccfe`), Python standard library only): the normality tests `euclid-normal-n2-t256-l2-g31-a` and `-g31-b` (two centres per trial, `m = 12`, 512 sequences each) and the one-centre tests `one-centre-n2-t256-g31` and `one-centre-n3-t24-g31` (`bdc5ccfe`: all in the Graeffe form of 4.3G, suffix -g31: 31 Graeffe steps on the odd part, with the identity `g~(9) = g(3) g(-3)` checked at every step, `R = X^((p-1)/2^32) mod g^(31)`, the pair `(g^(31), R - 1)`; in the one-centre form the isolated root `y` is mapped to the usable root `S0` with `S0^(2^31) = y`, a point of the scan set of 4.3G) (one trial of the algorithm at depth `N = 2` and `3`, `m = 12` and `62`). The design follows gta6rp's organizer-run normality tests (entry fe269c23, its 10.5.1); the program is our own. For each computed trial the program takes a centre `c` from the trial seed (the rule of `exp_line.py`) and builds, exactly over `F_p`, the polynomial `F_N(c + X)`: the `F_N` of 10.3 (start state `alpha + beta W` of the line `j = 0`, the S-box layers of rounds 2 and 3 (full), then 4 and 5 (partial, coordinate 0), the MDS after each; degree `5^N`). It checks `F_N` against direct iteration of those layers at `c + 1`, `c - 1`, `c + 2`, `c - 2` and the odd-part identity `2 x g(x^2) = F_N(c + x) - F_N(c - x)` at `x = 1, 2`; takes the monic odd part `g` (degree `m = (5^N - 1)/2`); computes `R = X^((p-1)/2) mod g` (253 squarings and 45 multiplications by `X`; in the -g31 form, after 31 Graeffe steps on `g`, `R = X^((p-1)/2^32) mod g^(31)`, 222 squarings); and runs the complete Euclidean sequence of `(g, R - 1)` down to the zero remainder, recording the degree of every quotient. The sequence is normal when `deg(R - 1) = m - 1` and every quotient has degree 1, the condition of 6.3 and 9.5. A normality trial whose two sequences are normal, or a one-centre trial whose sequence is normal with `1 <= k(c) <= 16` and whose isolated root passes the check `F_N(c + s) = F_N(c - s)`, returns two distinct canonical messages: the points `c + s` of the line, `s = 1, 2, ...`, are mapped back to `(nk, rho)` as in 10.2(b), and the first two whose digests of the selected target agree on the first 6 bits of the big-endian reading are returned. Among 65 points such a pair always exists, so a computed normal trial always returns a pair. Every other trial, and every trial past the first `T` (`T` = 256, 256, 256, 24, the sandbox budget of 20 s), returns two nulls. The organizer-checked count of returned pairs therefore equals the number of computed trials that pass. The per-trial counts listed in the manifest are reported as observations, which the runner labels untrusted. Expected: 256 of 256 for each normality test (every computed sequence normal). For the one-centre tests the law of 9.3, a theorem at `N = 2` and `3` (9.3(c)), gives the fraction of centres that pass; the returned counts are reproducible observations consistent with it. No probability, rate or population bound is drawn from any of these organizer-seeded trials (public seeds; nothing is assumed about the trials being independent or identically distributed), and none enters section 9. For `N <= 4` the polynomial `F_N` is the same at every round count `r >= 2` (its layers come before the final full rounds), so the tests measure the same family of pairs as the premise; only the witness uses the digest at r = 12.

Our runs of an earlier version of the program (its normality computation, before the one-centre tests were added; 2026-10-18, seeds of our own): in the runner's image `python:3.12.12-slim-bookworm` with one CPU and 128 MiB, 256, 24 and 2 sequences at `m = 12`, `62`, `312` in 4.6, 5.5 and 5.4 s of program time, byte-identical on repetition; with further seeds (Python 3.14), 512 more at `m = 12`, 256 at `m = 62` and 16 at `m = 312`. In all 1,066 sequences (768, 280 and 18) every quotient had degree 1, and the gcd had positive degree in 301, 117 and 7 of them (fractions 0.392, 0.418 and 0.389; observations of our own runs, not organizer-run, and not used in section 9). akki-rock05's local runs of the -g31 programs (`bdc5ccfe`; observations, not organizer results, which are predictions until a report exists): `euclid-normal-n2-t48-l2-g31-a` 48 of 48 trials (96 transformed sequences, every quotient of degree 1); `one-centre-n2-t48-g31` 19 of 48, the same 19 trials as `one-centre-n2-t48` without the prefix (identical gcd degrees on the 48 seeds). What these tests show: under trusted execution, the construction's own pairs have normal remainder sequences at `m = 12` to `312`. What they do not show: anything at `m = 1,907,348,632,812`, where `H-NORMAL` remains a premise that asserts only `delta = 0.003`.

## Appendix L: the line program `L` (mpjunior92, entry `c667182d`; taken over with credit)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`: the program starts with `y1 = x + e1`, `y2 = x + e2` (2 additions) and holds lane `i` as `y_i` with the scale `B_i`. Every lane is held as its true value divided by a known nonzero scale: an S-box of a held lane is the true S-box output divided by the fifth power of the scale (3 multiplications), and the fifth powers are folded into the next linear layer, each output lane being held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_i = z0 + a_i z1 + b_i z2 + k_i` (2 multiplications, 3 additions per lane). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling, as in the r = 56 entries `3a1b25b6`, `9fb982e8` and `69e14209`: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P` is diagonal at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3 multiplications), `h0 = x5 + n1 h1 + n2 h2`, `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5` (`h0` from the old `h1`, `h2`): 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 279`. Every constant is a closed formula of the deployed constants (the offline derivation of 6.2 prices the derivation of a literal; the constants (109 at r = 12, L.5) are derived once, offline, by the same rules, at most `64 * (2 * 330 + 40) = 44,800` field operations for the at most two inversions and the products of each, inside the declared cap of 6.2 together with its `137,169`; the yukonautominer entry restates the count of the 109 constants of L.5 and `E0_0` exactly, with the charges of 6.2 and the output literals, in 6.2a: at most `587,700` offline operations in all).

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x3992d55980b2c3dc3f9ec09eff655ffe7d6a8bc3870864721e1e4f0d13671ae8`. mpjunior92's program (standard library only) builds `L` from the organizer constants file, executes it, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at 100 random `W` (r = 12; also r = 0, 1, 3, 9 with `135 + 12 r` operations); `message(W)` is the canonical pair of 2.2 (`tau = W^e`, `(U, V) = Q + tau (a, b)`, `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`). An independent construction of the same form for r = 56 (the 807-operation step of `69e14209`) gives the same `OUTSCALE` at r = 3 when its round count is set to 3 (checked at r = 3 only). Our own builder of `L` (the form above, from the organizer constants) gives `279` operations at r = 12 and the same `E0_0` and `OUTSCALE`, and the listing of L.6 executed with the constants of L.5 matches the reference rounds at 50 random `W`.

### L.3 Stage B

The loop of stage B and its charges are those of section 3 (the point loop of Appendix B, yukonautominer entry) except that each evaluation is one execution of `L` (`279` operations) at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial). The `109` constants of L.5 are loaded into `109` of the 256 field registers at the start of each of the `297` cosets (a load and an address operation each, `297 * 2 * 109 = 64,746` per trial); `L` works in 16 further field registers. Stages C and D use the field registers, so the scan of stage F loads the `109` constants once more before it starts (`2 * 109 = 218`, row F); the values become `g_c / OUTSCALE`, which the normalisation to monic absorbs.

### L.4 Code and static data added to the footprint

`L` once, as a subroutine used by stage B: 279 instructions, and its 109 constants at 32 bytes; the call site in the stage-B loop (at most 20 instructions); stage E of Appendix S (at most 1,100 instructions, 4,400 bytes). At most `4 * 279 + 32 * 109 + 80 + 4,400 < 16,384` bytes at r <= 22; `16,384` are added to the footprint (section 7).

### L.5 Constants of `L` at r = 12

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
k13 = 0x3ac7bc4e1734280b7337d92e6dc02aab7fd878560217dcaaba3885f9ffe6d5d5
k14 = 0x3dd2538bff254366fac787399e98bb6e13be887b498a8c65f985d82370ddb6ba
k15 = 0x0e690e29fd368b7b61473ecf89ef3feb2c82eae5a81158a6c2267952cfe8442a
k16 = 0x2ee632cafd7b8b4e71f3f18f68a235e8737b3cc4aaa7a28ec8da3c285073d3af
k17 = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
k18 = 0x3136b77e737503864c9e4e78083f36cd19dde74bc5715d6cea9a46160695925d
k19 = 0x19d56c6fac3d3d36b61a2412dfce6ce5dc181a58d1b57e45086451e38651c8ab
k20 = 0x1c297e55b85e5410befccbbc53930ed6e5d5828a579a88570e0298cf53458df7
k21 = 0x0209dc5a7898787671ed17dbbc34bddc2a33afbd89c88ad4dbeb744804bdf826
k22 = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
k23 = 0x0eaed21ccb401bd763b1e47bd5adb8eafb900c7eb5ca44c83a812d13488a5f93
k24 = 0x369dd993ab57bc1a5837bdf4395e627679bdaf600b4b11fa073eae4132f9b6e5
k25 = 0x121b6f2364e08a8b8a1a8b214639fc8f6eb788eec39b796acaef94c77282aaa2
k26 = 0x3af332f2999b54f3f58320b8e6a329849e7f8189b57741967b18141bdf0d5cac
k27 = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
k28 = 0x28e07c707caae0730abda0831ed62754e943fb203835428e2feb286e6a9eb1e1
k29 = 0x23959fd05a063b828248b457b0876a807a98edc88e50284f26835f11940d4f19
k30 = 0x0ca464dc983e38aaab50b35346da9c7b55b43226903d790bc152535f11a24250
k31 = 0x341586028c9a66f97dedd562cee8a6a8b261691fbb152a82cfc6467e46570b0e
k32 = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
k33 = 0x189e778b5fbd92711c7e0dcd174e6c20041154a80198f9819da06f7ab8348b74
k34 = 0x07fee0d1374c671b0df73db19bbb35e7d441d8593635def1ab44b0b6870780c5
k35 = 0x209fe22d65b95b052e36b0cbc5135e0150870e15af9fb15a75bde659134d57f0
k36 = 0x14c2993b35e3e65caeff5476314039c4b4851b182beb98542f324e0f2c1ef784
k37 = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
k38 = 0x043b69a42fa7c120881ed6b3c2ab435e845f750a962b59c961c96a8bd12cb508
k39 = 0x17c7489e5b92447d2cfb2257d147d3dfc218995eb02d713741e84c9239fc3de4
k40 = 0x2cc346bf20398373c4c142ae62b0dbfcf48084db54a16d49657fc6b203008be0
k41 = 0x1589d32c1e65999eb2e338c0f49c683955237b059a062a9defe8c7cabbc90c0f
k42 = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
k43 = 0x154452eb15f0a4c1ae3f18d16c12e338a407d8d567bf8b91598ae8959083ec8a
k44 = 0x079ac2b8b26a8debdbb5d2d5aaf6c0d50cb8073bca0f3631ca24aff23f20c7d5
k45 = 0x0a5255851140692f991ba5a0cc0dd57993863c72578f11f1fff9553339654489
k46 = 0x3914efbb0687ba1b4b5ebd1fdafb66446feb3e31a0949194eca3ce4b784f489f
k47 = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
k48 = 0x0aa27012d40cf0519d2f44a82981f8396533dd5acfdf851b79cfc0bdd8909c09
k49 = 0x1fe30c18f9800094d660119f40c2b4369f0e1568bb13d5daf2572812ca262f51
k50 = 0x2e33383f5919b3634c8172375bac83d37e736a3810fecd3e7c5881e2c3858928
k51 = 0x0a39d783d87b1fa5f8df3b5ca8f015d0ebc2283a228d9f9bfbc65445c0d828bb
k52 = 0x193745c8d553088262dcb58e17e3468dd24422f6a3987ac69306c8d2935e7ff2
k53 = 0x3f464686e25e2ca8be49b8143b3890a537837f1dfadc167a58c41cbe46357ddf
k54 = 0x2190f7a41861aca0f2786b0fed52e551bd5459754614d3d2b8da6e4f289f92af
k55 = 0x2feb6902a614c96006e9d33082d7ee9d5d51ee3a7570e6846a6083baf50f6ff8
k56 = 0x299c4b2eeb1ab98e31e85654444f6ebaf093052a56b96be19cfb5a5589b11399
k57 = 0x35f659b85ed4e1f3c1c3e1f1fdde5ed7f9eb3b2b83d43f106d2416dba5965f7b
k58 = 0x29b08fd4ba022834f963f4be9dc037798f7b41fdf6a30af8380ab20ba42119ba
k59 = 0x293249ecf0d2d9634e6cc9361771832d7195b36c61741ceb2df23ebbfccbc2e4
k60 = 0x0fbf9e542507e4b3a2bbb849657fbda50081cd5cba53b5ea9cf4c44b1bc66604
k61 = 0x0b2a6644fb925881edc91ad4babbce5ffc5a5571c6f0f4e233ded7367dc2c507
k62 = 0x1fb04a7de4c56520f2aaf051fc8ec4eab6978daf4ad22c53ef4fde9bf6100f69
k63 = 0x331f4e81092d49564d7b90dedf9bf1b33c04eea00ee2614e896db4e15871a8d2
k64 = 0x328a62e0b65f0831a567eb1d8936a0c9e19792849d7237f237d384c511c48282
k65 = 0x26dd740f1f937832d42efb5f4882e71501309890d4ef3074486ff79372a6f720
k66 = 0x2d379e815895ef653eec344d4e7075de40bdcc77cc4134906e4c44d60235d55f
k67 = 0x0194f78e9a984a28533ec9f0ef5d08ac0ef765a3eade233a3b45b21ae5fb06ee
k68 = 0x016685005124e60d3468efae562f59eeae14a3e0df3073d6fd8151ccc5481dcf
k69 = 0x267b6289d9372142c35b85341ac28ead024fb1ef85baa0431002464ab89e8f25
k70 = 0x31e7d768a00b5c6912ad8549000f91eae4a3ec352a57c1e851ddadadc6c62421
k71 = 0x0b62260d70a96287f80f52c3a0bc10b9d31341b99314b7e1a388b1041c1bb9e5
k72 = 0x31a5317e72939ab937a13512d323f3d6e2545604b200351fe2c862a30e2c0059
k73 = 0x226dccba9f5b42aabe0259da36f3bd670624f3b357dad48f0e4a740eea29d2f9
k74 = 0x2b87792d90c7d8b88d27560ec704efd346be1d6ef83f4f1478de1216b840f21a
k75 = 0x3b6f48dd3afed6f6c6412c9a649090094f83d0131f14dcc108e82c42172c8467
k76 = 0x0c6bfa59724d1a6e446c58623c062371a72f4d7738293d4f970e9f00be9ddb11
k77 = 0x39fc34f1d8566de8736b9216a2263331971849db1776bd9dacb76feb802c2a8a
k78 = 0x33d6963588fea42f974c97c840318fd0b36d49ed4969fa3792c96c3f25e1186b
k79 = 0x3a2933cba41466f11f32761ae001c1df0740b8584876528dc03e43821e9459f9
k80 = 0x20f6c65188a57444cb8827c8d8c2515bc4c2d10d7cda3f8585337d8f4b1dbfb4
k81 = 0x2ab641ccb46fd4b86e4d3c14afc6fa0469cb4fd81ac48b67ad9920279b7431dd
k82 = 0x2c8201624110c10e806ce449f7fbae6cd92f01c3cf7bcc0ae0fd3070d745fde7
k83 = 0x29d2f3e007ca3cd97c6bab49ce1b325ad0190c81a80c6999c0697954a805dc5e
k84 = 0x2780ac7d0c46ff4d5b9ee94a57ec7bab2b7fd3c73e5ab8902123fe0f2aaa56d3
k85 = 0x2078d3dbab05a3d709eef591690e97d1f445a11d465ea445603c11ea2b0bfea7
k86 = 0x33658e28227b5ecc792335af9f78e7d8968c21254ed2bd3c27463730459e8ddb
k87 = 0x0377b846b2bd059f9c654f70366c60caaf677a88f80b80fe236aa0a5af9c8c03
k88 = 0x1c4824a185bd906e3dab9a59f9ebd32d8879c31e28f6319b8fdf441c187e7e47
k89 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k90 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k91 = 0x3d103eebf1a06ad478d2e1de9de763bab7f3af7ddc4b0ba2b47b051f62d5df5f
k92 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k93 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k94 = 0x353effb94dba4dc25fa32117eaa069a495d66327d14fa65c9a944ee7614dbd25
k95 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k96 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k97 = 0x05ed57d85155c12fa74fd0611a4c020042bc21f13c9f3fc800fb5920aec653e4
k98 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k99 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
k100 = 0x30fb9424d0620e0e117f2d3aa400118e5c4184f425ad21b6c4c2790a01aef9ff
k101 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
k102 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
k103 = 0x103bfe0ebc05cff25991618a6258b54789c9490313e06f24877fbc43a269461f
k104 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
k105 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
k106 = 0x164138cd585e55c7c50c07a45a8d65636057c18cb233089f5f272aa74b907357
k107 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
k108 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Listing of `L` at r = 12 (279 operations; `x` is input and output; `e1 = k0`, `e2 = k1`)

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
ADD u, h0, k62
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k63
MUL t2, h2, k64
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k65
ADD h1, h1, t1
MUL t2, x5, k66
ADD h2, h2, t2
ADD u, h0, k67
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k68
MUL t2, h2, k69
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k70
ADD h1, h1, t1
MUL t2, x5, k71
ADD h2, h2, t2
ADD u, h0, k72
MUL s_x5, u, u
MUL s_x5, s_x5, s_x5
MUL x5, s_x5, u
MUL t1, h1, k73
MUL t2, h2, k74
ADD h0, x5, t1
ADD h0, h0, t2
MUL t1, x5, k75
ADD h1, h1, t1
MUL t2, x5, k76
ADD h2, h2, t2
ADD y0, h0, k77
ADD y1, h1, k78
ADD y2, h2, k79
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k80
MUL t2, z2, k81
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k82
MUL t1, z1, k83
MUL t2, z2, k84
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k85
MUL t1, z1, k86
MUL t2, z2, k87
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k88
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k89
MUL t2, z2, k90
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k91
MUL t1, z1, k92
MUL t2, z2, k93
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k94
MUL t1, z1, k95
MUL t2, z2, k96
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k97
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k98
MUL t2, z2, k99
ADD y0, z0, t1
ADD y0, y0, t2
ADD y0, y0, k100
MUL t1, z1, k101
MUL t2, z2, k102
ADD y1, z0, t1
ADD y1, y1, t2
ADD y1, y1, k103
MUL t1, z1, k104
MUL t2, z2, k105
ADD y2, z0, t1
ADD y2, y2, t2
ADD y2, y2, k106
MUL s_z0, y0, y0
MUL s_z0, s_z0, s_z0
MUL z0, s_z0, y0
MUL s_z1, y1, y1
MUL s_z1, s_z1, s_z1
MUL z1, s_z1, y1
MUL s_z2, y2, y2
MUL s_z2, s_z2, s_z2
MUL z2, s_z2, y2
MUL t1, z1, k107
MUL t2, z2, k108
ADD x, z0, t1
ADD x, x, t2
```

## Appendix S: stage E, register-resident (mpjunior92, entry `c667182d`; taken over with credit)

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

## Appendix G: the ledger of the Graeffe prefix and of the new rows (the charges of akki-rock05 `bdc5ccfe`, its Appendix G, recomputed from the rows of `24fb2d0c`)

From the charge table of 4.6 (`K = 889`, `h = 2^31`, `n1 = K h = 1,909,112,963,072`) and the charges of 4.3G; `KERNEL = 100,000,000` per node set (itemised in 4.3G: at most `22,417,185` operations).

| item | operations |
|---|---:|
| prefix set-up: tables `165,425,793`, allocations `5,100,284,276`, `g` on `O1` and `O2` `403,656,908,222,626` and `226,050,772,566,032`, one extension `434,790,052,409,540`, `KERNEL` | 1,064,503,098,908,267 |
| Graeffe pass, `8 n1 + 20 * 2K + 20` | 15,272,903,740,156 |
| one Graeffe step: the pass, one extension, `KERNEL` | 450,063,056,149,696 |
| 31 steps | 13,951,954,740,640,576 |
| interpolation of `g^(31)` (this entry: half of step 8 of 4.6, plus `10^9`) and `KERNEL` | 561,827,607,004,003 |
| prefix total | 15,578,285,446,552,846 |
| the 31 loop steps with `b = 0` that the prefix removes, `31 * 879,578,251,813,272` | 27,266,925,806,211,432 |
| the loop of stage C: 140 steps with `b = 0`, 45 with `b = 1` | 162,915,660,820,023,000 |
| **row C** = `193,522,802,771,962,034` - removed + prefix | **181,834,162,412,303,448** |
| **row F** = `47,012` + `t = y^u` (`6,000`) + `218` (the loads of L.3 before the scan) + `2^31 * 600` (the scan) | **1,288,490,242,030** |
| **row B** = `3,655,884,838,496,248` - `3,826,815,860,736 * (468 - 279)` + `64,746` (the loads of L.3) + `1` (`c' = c + E0_0`) (Appendix L) - `482,178,798,452,738` + `38,947,109,800,110` (the point loop of Appendix B, yukonautominer entry) - `1,382,756,217,219,062` + `763,167,486,054,833` (the interpolation of Appendix B.R, yukonautominer entry, second change, Appendix B.R) | **1,869,796,221,065,034** |
| **row E** = `64 * 196,915 + 1,200` (Appendix S) | **12,603,760** |
| **row D** (4.4 with the aligned split; our program) | **89,679,367,473,307,777** |
| **N_max** (the rows of section 6) | **273,384,631,793,993,190** |

The scan charges `600` per candidate (`s := s eta`, `c' + s` and `c' - s`, two calls of `L`, the compare and branch, the loop and the move: `2 (279 + 2) + 10 + 28 = 600`).

## Appendix G2: toy-size check

akki-rock05's entry `bdc5ccfe` (its Appendix G2, the program of their r = 9 entry `479bd57c`) runs the construction of 4.3G at `h = 2^4`, `K = 3`, `m = 40` over the Pallas field, 8 steps, and checks the pairing, the output positions, the extension to the negated nodes and the interpolation against the coefficient-domain Graeffe transform; we re-ran it unchanged (result `ok`). The construction does not depend on the round count.

## Appendix B: the stage-B point loop on root tables (yukonautominer entry; the method of mpjunior92 `1ac48175`, in the coset form of Jbenisek's accepted r = 17 entry `f1b19101` Appendix B, as in our r = 9, 10, 13, 15 and 20 entries)

Layout (section 3, 4.2): coset `k < kappa = 297` fills the transform input `k` of `B = 3 n` points, `n = 2^31`, and stores the value at `s_{k,i} = v_k zeta^i` (`v_k = 2^k`) at position `row * n + rev_31(i mod n)`, `row = i mod 3` (the layout of `f1b19101` Appendix B, the same sources; the loop text of section 3 is the same); the inputs of the cosets follow each other. The loop of `e57ceae8` ran over `(k, i)` and paid per point the two point additions, one subtraction, one multiplication by `1/(2 s_{k,i})`, the two recurrences, the store with its address 2, the calls 10 (the two evaluations, the index routine, the row counter), the index routine `12 + 7 * 31 + 2 = 231` and the loop control 3: 252 per point (the itemisation of `f1b19101` Appendix B for this loop), `252 kappa B + 2 = 482,178,798,452,738`.

Here the positions are visited in storage order: coset `k`, then `row` (3), then `j` in `[0, n)` by the six digits of `j` (6, 5, 5, 5, 5, 5 bits, high digit outermost). By the Chinese remainder theorem `i = (row * e3 + k2 * en) mod B` with `k2 = rev_31(j)`, `e3 = 0 mod n`, `e3 = 1 mod 3`, `en = 0 mod 3`, `en = 1 mod n`, so `zeta^i = +/- zeta^(row e3) * (zeta^en)^(k2)` (`zeta^B = -1`), and the stored value is the same for both signs (section 3: `(F(c + s) - F(c - s)) / (2 s)` is even in `s`). `(zeta^en)^(rev_31(j))` is the product over the digits `x_l` of `j` of the table entries `T_l[x_l] = (zeta^en)^(rev_(d_l)(x_l) * 2^(31 - o_l - d_l))` (`o_l` the bit offset of digit `l`), and `1/(2s)` the product of the inverse tables with the row constant `1/(2 zeta^(row e3))` and `w_k = 1/v_k`. Per trial `c' = c + E0_0` and the start pointer 2 and `v_0 = w_0 = 1` 2; per coset `v_(k+1) = v_k + v_k`, `w_(k+1) = w_k / 2` (a product by the literal `1/2`, held in a field register) and the loop control: 5; per row the two row constants loaded with their addresses and multiplied by `v_k`, `w_k`, with the loop control: 9; each outer digit level loads two entries and forms two products (9 with its loop control); the innermost iteration is the 20 of section 3 (the two calls of `L` at 2 each; `f1b19101` charges 18 with the calls at 1); every loop exit 2. The loads of the 109 constants of `L` at each coset are charged in row B as before (L.3, `64,746`). Tables: `64 + 5 * 32 = 224` entries and their inverses and 6 row constants, `454` words, computed offline (6.2a). Registers: the partial products `s`, `u` of its seven levels (rows and six digits), `v_k`, `w_k`, `c'`, the literal `1/2`, the two loaded table entries and the held first output of `L` (at most 23 field registers) beside the 16 working registers of `L` and its 109 constants: at most 148 of the 256 field registers (4.2, 7(d)); a loop counter and two table bases per level and the store pointer in the 131 integer registers. Code and static data (section 7, `65,536` bytes): the point loop (at most 400 instructions of at most 16 bytes, `6,400`), the 454 table words and the literal `1/2` (`14,560`), with the literals of `L` loaded as in L.3: well below `65,536`.

Levels and total: the program below prints the closed form `nest(297, [6, 5, 5, 5, 5, 5]) = 38,947,109,800,110` (was `482,178,798,452,738`). It executes the nest with an operation counter on plans of `3 * 2^a` points with several cosets (`a = 6, 7, 8`, 2 to 5 cosets, `v_k = 2^k`), asserts at every position `s^2 = (v_k zeta^i)^2` against the base layout and `2 s u = 1`, checks that the counter equals the closed form, and reproduces the published total of `f1b19101` Appendix B (`107,545,495,681,159,510`, at its 18 per point, `kappa = 925186`, digits 7, 8, 8, 8). Row B: `2,932,616,640,881,891 - 482,178,798,452,738 + 38,947,109,800,110 = 2,489,384,952,229,263` (with the itemised interpolation of Appendix B.R, yukonautominer entry, second change, `1,869,796,221,065,034`) (section 6, Appendix G). Output of `python3 root_loop.py`:

```
plan 2 cosets of 3 * 2^6, digits [2, 2, 2]: 9086 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 3 cosets of 3 * 2^7, digits [3, 2, 2]: 27126 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 4 cosets of 3 * 2^8, digits [2, 3, 3]: 66358 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 5 cosets of 3 * 2^7, digits [1, 3, 3]: 41576 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
closed form at 18 per point, kappa = 925186, digits [7, 8, 8, 8] (accepted r = 17 entry f1b19101): 107545495681159510
closed form at 20 per point, kappa = 297, digits [6, 5, 5, 5, 5, 5] (this entry, r = 12): 38947109800110
```

```python
"""Appendix B check: the stage-B point loop on digit-factored root tables with running coset factors. Coset k < kappa
fills transform input k of B = 3 * 2^a points (n = 2^a) and stores the value at s_{k,i} = v_k zeta^i (v_k = 2^k, zeta a
primitive 2B-th root of unity) at position row * n + rev_a(i mod n), row = i mod 3. The loop visits the positions in
storage order (coset, row, then the digits of j, high digit outermost), forms s = +-v_k zeta^i and u = 1/(2s) from the
running coset factors v_k, w_k = 1/v_k, the row constants and the digit tables, asserts s^2 = (v_k zeta^i)^2 and
2 s u = 1 at every position, counts the charged operations (per trial 4: c' = c + E0_0, the start pointer, v_0 = w_0 = 1;
coset iteration 5; row iteration 9; digit iteration 9; innermost iteration INNER; every loop exit 2) and compares the
count with the closed form nest(kappa, digits). Standard library only."""
p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001

def rev(x, bits):
    return int(format(x, '0%db' % bits)[::-1], 2) if bits else 0

def nest(kappa, digits, inner=20):
    tot, it = 4 + kappa * 5 + 2, kappa                  # per trial; cosets and the coset-loop exit
    tot += 3 * it * 9 + 2 * it; it *= 3                 # rows
    for l, d in enumerate(digits):
        m = it * 2 ** d
        tot += m * (inner if l == len(digits) - 1 else 9) + 2 * it
        it = m
    return tot

def run(kappa, digits, inner=20):
    a = sum(digits); n = 2 ** a; B = 3 * n
    zeta = pow(5, (p - 1) // (2 * B), p)                # primitive 2B-th root (5 generates F_p^*)
    assert pow(zeta, B, p) == p - 1
    e3 = next(x for x in range(0, 3 * n, n) if x % 3 == 1)        # e3 = 0 mod n, 1 mod 3
    en = next(x for x in range(0, 3 * n, 3) if x % n == 1)        # en = 0 mod 3, 1 mod n
    ze = pow(zeta, en, p)
    offs, o = [], a
    for d in digits:
        o -= d; offs.append(o)
    T = [[pow(ze, rev(x, d) * 2 ** (a - offs[l] - d), p) for x in range(2 ** d)] for l, d in enumerate(digits)]
    Ti = [[pow(t, p - 2, p) for t in row] for row in T]
    rowc = [(pow(zeta, r * e3, p), pow(2 * pow(zeta, r * e3, p), p - 2, p)) for r in range(3)]
    half = pow(2, p - 2, p)
    cnt = [4]; seen = 0
    def level(l, s, u, j, k, row):
        nonlocal seen
        for x in range(2 ** digits[l]):
            s1, u1, j1 = s * T[l][x] % p, u * Ti[l][x] % p, j + x * 2 ** offs[l]
            if l == len(digits) - 1:
                cnt[0] += inner
                i = next(i for i in range(row, B, 3) if rev(i % n, a) == j1)   # the base layout
                assert s1 * s1 % p == pow(2 ** k * pow(zeta, i, p), 2, p) and 2 * s1 * u1 % p == 1
                seen += 1
            else:
                cnt[0] += 9
                level(l + 1, s1, u1, j1, k, row)
        cnt[0] += 2
    v, w = 1, 1
    for k in range(kappa):
        cnt[0] += 5
        for row in range(3):
            cnt[0] += 9
            level(0, rowc[row][0] * v % p, rowc[row][1] * w % p, 0, k, row)
        cnt[0] += 2
        v, w = v + v, w * half % p
    cnt[0] += 2
    assert seen == kappa * B and cnt[0] == nest(kappa, digits, inner)
    return cnt[0]

if __name__ == '__main__':
    for kappa, digits in ((2, [2, 2, 2]), (3, [3, 2, 2]), (4, [2, 3, 3]), (5, [1, 3, 3])):
        print('plan %d cosets of 3 * 2^%d, digits %s: %d operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok'
              % (kappa, sum(digits), digits, run(kappa, digits)))
    print('closed form at 18 per point, kappa = 925186, digits [7, 8, 8, 8] (accepted r = 17 entry f1b19101): %d' % nest(925186, [7, 8, 8, 8], 18))
    print('closed form at 20 per point, kappa = 297, digits [6, 5, 5, 5, 5, 5] (this entry, r = 12): %d' % nest(297, [6, 5, 5, 5, 5, 5]))
```

Offline count of 6.2a: the program below (`count_offline.py`, beside `line_program.py`, our builder of `L` from the organizer constants file, which checks it against the reference rounds) runs the construction of the literals of `L` on a counting field type (every addition, subtraction and multiplication one field operation; `x^e` by square-and-multiply, the bit steps reported apart), then the root tables (`zeta = 5^((p-1)/(2B))`, `zeta^en`, the six digit bases by squarings, their powers by successive products, the row constants, one batch inversion of the 227 values). At r = 12 it prints the `E0_0` and `OUTSCALE` of L.2. Output of `python3 count_offline.py orchard-pallas-constants.json 12`:

```
constants 109 field ops 38519 inversions 113 square-and-multiply bit steps 28794
check E0_0 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff OUTSCALE 0x3992d55980b2c3dc3f9ec09eff655ffe7d6a8bc3870864721e1e4f0d13671ae8
root tables: 224 entries and 3 row values 2 zeta^(row e3), 227 values inverted, field ops 1699, bit steps 537
L literals: 4 * 38519 + 3 * 28794 + 110 * 324 (output) = 276098
root tables: 4 * 1699 + 3 * 537 + 454 * 324 (output) = 155503
new offline work, with at most 900 for the word operations of e3, en: 432501
```

```python
"""Counts the field operations the construction of the literals of L performs: build() of line_program.py run on a
counting field type (every +, -, * one field operation; x^e by square-and-multiply, (bits-1) squarings + (ones-1)
multiplications, counted as such, with the bit steps reported separately)."""
import sys, line_program as LP
p = LP.p
cnt = {'ops': 0, 'inv': 0, 'bits': 0}
class Fp:
    __slots__ = ('v',)
    def __init__(s, v): s.v = int(v) % p
    def _o(s, o): return o.v if isinstance(o, Fp) else o
    def __add__(s, o): cnt['ops'] += 1; return Fp(s.v + s._o(o))
    __radd__ = __add__
    def __sub__(s, o): cnt['ops'] += 1; return Fp(s.v - s._o(o))
    def __rsub__(s, o): cnt['ops'] += 1; return Fp(s._o(o) - s.v)
    def __mul__(s, o): cnt['ops'] += 1; return Fp(s.v * s._o(o))
    __rmul__ = __mul__
    def __neg__(s): cnt['ops'] += 1; return Fp(-s.v)
    def __mod__(s, m): return s
    def __bool__(s): return s.v != 0
    def __eq__(s, o): return s.v == s._o(o) % p
    def __hash__(s): return hash(s.v)
    def __int__(s): return s.v
    def __index__(s): return s.v
    def __pow__(s, e, m=None):
        e = int(e); b = e.bit_length()
        if e == p - 2: cnt['inv'] += 1
        cnt['ops'] += (b - 1) + (bin(e).count('1') - 1); cnt['bits'] += b - 1
        return Fp(pow(s.v, e, p))
rc, M = LP.load(sys.argv[1]); r = int(sys.argv[2])
rcF = [[Fp(x) for x in row] for row in rc]; MF = [[Fp(x) for x in row] for row in M]
LP.inv = lambda a: (lambda a: (a ** (p - 2)))(a if isinstance(a, Fp) else Fp(a))
prog, C, E00, OUT, _ = LP.build(r, rcF, MF)
print('constants', len(C), 'field ops', cnt['ops'], 'inversions', cnt['inv'], 'square-and-multiply bit steps', cnt['bits'])
print('check E0_0', hex(int(E00)), 'OUTSCALE', hex(int(OUT)))

# root tables of Appendix B (H = 3 * 2^31 per coset, digits 6, 5, 5, 5, 5, 5): zeta = 5^((p-1)/(2H)); ze = zeta^en; per digit level
# the base g_l = ze^(2^(31 - o_l - d_l)) by squarings and its 2^d_l powers by successive products (stored in
# bit-reversed order: a permutation of the stores); the row constants zeta^(row e3) and 2 zeta^(row e3); all 227
# values (224 entries and 3 row values) to invert by one batch inversion (3 (n - 1) products and one inversion).
f0 = dict(cnt)
a, digits = 31, [6, 5, 5, 5, 5, 5]; n = 2 ** a; H = 3 * n
zeta = Fp(5) ** ((p - 1) // (2 * H))
e3 = next(x for x in range(0, 3 * n, n) if x % 3 == 1); en = next(x for x in range(0, 3 * n, 3) if x % n == 1)
ze = zeta ** en
vals = []; o = a
for d in digits:
    o -= d; g = ze
    for _ in range(a - o - d): g = g * g
    t = [Fp(1)]
    for _ in range(2 ** d - 1): t.append(t[-1] * g)
    vals += t
rows = [Fp(1), zeta ** e3]; rows.append(rows[1] * rows[1])
twos = [x + x for x in rows]; vals += twos
pre = [vals[0]]
for v in vals[1:]: pre.append(pre[-1] * v)
iv = pre[-1] ** (p - 2)
for i in range(len(vals) - 1, 0, -1): _ = iv * pre[i - 1]; iv = iv * vals[i]
ops, bits = cnt['ops'] - f0['ops'], cnt['bits'] - f0['bits']
print('root tables: %d entries and 3 row values 2 zeta^(row e3), %d values inverted, field ops %d, bit steps %d' % (len(vals) - 3, len(vals), ops, bits))
FL = cnt['ops'] - ops; BL = cnt['bits'] - bits
NL = len(C) + 1; NT = 2 * (len(vals) - 3) + 6
lit = 4 * FL + 3 * BL + NL * 324
tab = 4 * ops + 3 * bits + NT * 324
print('L literals: 4 * %d + 3 * %d + %d * 324 (output) = %d' % (FL, BL, NL, lit))
print('root tables: 4 * %d + 3 * %d + %d * 324 (output) = %d' % (ops, bits, NT, tab))
print('new offline work, with at most 900 for the word operations of e3, en: %d' % (lit + tab + 900))
```

`line_program.py` (imported by `count_offline.py`; `python3 line_program.py orchard-pallas-constants.json 12` asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` at 100 random `W` for r = 0, 1, 3, 7, 10, 12 with `135 + 12 r` operations):

```python
"""Appendix L builder: the line program L(x) = F(x - E0_0) / OUTSCALE at r partial rounds (scaled lanes, sparse partial
rounds), built from the organizer constants file, executed with an operation counter and checked against the reference
rounds (the permutation of the organizer verifier, restated below) on random points of the line of section 2.
Standard library only.  Usage: python3 line_program.py <orchard-pallas-constants.json> [r]"""
import json, random, sys

p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
def inv(a): a %= p; assert a; return pow(a, p - 2, p)
E5 = pow(5, -1, p - 1)                      # x -> x^E5 inverts x -> x^5

def load(path):
    d = json.load(open(path))
    rc = [[int(x, 16) for x in row] for row in d['round_constants']]
    M = [[int(x, 16) for x in row] for row in d['mds']]
    return rc, M

def permute(state, r, rc, M):               # the reference rounds (verifier/poseidon.py)
    s = list(state)
    for idx in (*range(4), *range(4, 4 + r), *range(60, 64)):
        s = [(x + c) % p for x, c in zip(s, rc[idx])]
        for col in (range(3) if idx < 4 or idx >= 60 else range(1)):
            s[col] = pow(s[col], 5, p)
        s = [sum(m * x for m, x in zip(row, s)) % p for row in M]
    return s

def line(rc, M):
    """section 2: the line j = 0; returns alpha, beta (round-2 S-box input alpha + W beta) and message(W)."""
    K = pow((1 << 65) + rc[0][2], 5, p)
    b = [(M[k][2] * K + rc[1][k]) % p for k in range(3)]
    det = (M[1][0] * M[2][1] - M[1][1] * M[2][0]) % p
    QU = ((-b[1]) * M[2][1] - M[1][1] * (-b[2])) * inv(det) % p
    QV = (M[1][0] * (-b[2]) - (-b[1]) * M[2][0]) * inv(det) % p
    a_, b_ = M[0][1], (-M[0][0]) % p
    kappa = (M[0][0] * QU + M[0][1] * QV + b[0]) % p
    d = [(M[i][0] * a_ + M[i][1] * b_) % p for i in range(3)]
    assert d[0] == 0
    v0 = [pow(kappa, 5, p), 0, 0]
    v1 = [0, pow(d[1], 5, p), pow(d[2], 5, p)]
    alpha = [(sum(M[k][i] * v0[i] for i in range(3)) + rc[2][k]) % p for k in range(3)]
    beta = [sum(M[k][i] * v1[i] for i in range(3)) % p for k in range(3)]
    def message(W):
        tau = pow(W, E5, p)
        U, V = (QU + tau * a_) % p, (QV + tau * b_) % p
        return ((pow(U, E5, p) - rc[0][0]) % p, (pow(V, E5, p) - rc[0][1]) % p, 1 << 65)
    return alpha, beta, message

def mat2_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)] for i in range(2)]
def mat2_inv(A):
    dt = inv(A[0][0] * A[1][1] - A[0][1] * A[1][0])
    return [[A[1][1] * dt % p, -A[0][1] * dt % p], [-A[1][0] * dt % p, A[0][0] * dt % p]]

def build(r, rc, M):
    alpha, beta, message = line(rc, M)
    assert all(beta)
    C = {}; prog = []
    def const(name, v): C[name] = v % p; return name
    def op(dst, o, a, b): prog.append((dst, o, a, b))
    E0 = [alpha[i] * inv(beta[i]) % p for i in range(3)]
    # entry (2): y_i = x + e_i, held lanes of scale beta_i
    op('y1', '+', 'x', const('e1', E0[1] - E0[0])); op('y2', '+', 'x', const('e2', E0[2] - E0[0]))
    lanes, sig = ['x', 'y1', 'y2'], list(beta)
    def sbox3(lanes):   # 9
        out = []
        for i, y in enumerate(lanes):
            z = 'z%d' % i
            op('t2', '*', y, y); op('t4', '*', 't2', 't2'); op(z, '*', 't4', y); out.append(z)
        return out
    def dense(tag, sig, kconst):     # 15: y_k = z0 + a_k z1 + b_k z2 + k_k, scale tau_k = M_k0 sig_0^5
        s5 = [pow(s, 5, p) for s in sig]; outs = ['x', 'y1', 'y2']; new = []
        for k in range(3):
            tk = M[k][0] * s5[0] % p
            op('m1', '*', const('%s_a%d' % (tag, k), M[k][1] * s5[1] * inv(tk)), 'z1')
            op('m2', '*', const('%s_b%d' % (tag, k), M[k][2] * s5[2] * inv(tk)), 'z2')
            op('s', '+', 'z0', 'm1'); op('s', '+', 's', 'm2')
            op(outs[k], '+', 's', const('%s_k%d' % (tag, k), kconst[k] * inv(tk)))
            new.append(tk)
        return outs, new
    # round 2 (S-boxes, dense layer with the round-3 constants), round 3 (S-boxes)
    sbox3(lanes); lanes, sig = dense('r2', sig, rc[3])
    sbox3(lanes)
    s5 = [pow(s, 5, p) for s in sig]
    # into the partial form (12): h0 with s0 = lam (h0 + delta), (s1, s2) = P h + q, P_0 = Mww^-r D
    Mww = [[M[1][1], M[1][2]], [M[2][1], M[2][2]]]
    G = [[1, 0], [0, 1]]
    for _ in range(r): G = mat2_mul(Mww, G)           # Mww^r
    lam = M[0][0] * s5[0] % p
    op('m1', '*', const('pf_a0', M[0][1] * s5[1] * inv(lam)), 'z1'); op('m2', '*', const('pf_b0', M[0][2] * s5[2] * inv(lam)), 'z2')
    op('s', '+', 'z0', 'm1'); op('h0', '+', 's', 'm2')
    T = [[M[k][i] * s5[i] % p for i in range(3)] for k in (1, 2)]          # T12 = T z (rows: lanes 1, 2)
    GT = [[sum(G[a][k] * T[k][i] for k in range(2)) % p for i in range(3)] for a in range(2)]
    D = [GT[0][0], GT[1][0]]; assert all(D)
    for a in range(2):
        op('m1', '*', const('pf_a%d' % (a + 1), GT[a][1] * inv(D[a])), 'z1'); op('m2', '*', const('pf_b%d' % (a + 1), GT[a][2] * inv(D[a])), 'z2')
        op('s', '+', 'z0', 'm1'); op('h%d' % (a + 1), '+', 's', 'm2')
    P = mat2_mul(mat2_inv(G), [[D[0], 0], [0, D[1]]])
    q = [0, 0]; delta = 0
    w, v = (M[0][1], M[0][2]), (M[1][0], M[2][0])
    for j in range(r):                                  # partial round 4 + j (12)
        c = rc[4 + j]
        op('u', '+', 'h0', const('p%d_k' % j, delta + c[0] * inv(lam)))
        op('t2', '*', 'u', 'u'); op('t4', '*', 't2', 't2'); op('x5', '*', 't4', 'u')
        lam1 = M[0][0] * pow(lam, 5, p) % p
        qc = [(q[0] + c[1]) % p, (q[1] + c[2]) % p]
        n = [(w[0] * P[0][a] + w[1] * P[1][a]) * inv(lam1) % p for a in range(2)]
        delta = (w[0] * qc[0] + w[1] * qc[1]) * inv(lam1) % p
        P1 = mat2_mul(Mww, P)
        Pi = mat2_inv(P1); l5 = pow(lam, 5, p)
        vv = [(Pi[a][0] * v[0] + Pi[a][1] * v[1]) * l5 % p for a in range(2)]
        op('m1', '*', const('p%d_n1' % j, n[0]), 'h1'); op('m2', '*', const('p%d_n2' % j, n[1]), 'h2')
        op('s', '+', 'x5', 'm1'); op('h0', '+', 's', 'm2')
        op('m1', '*', const('p%d_v1' % j, vv[0]), 'x5'); op('h1', '+', 'h1', 'm1')
        op('m2', '*', const('p%d_v2' % j, vv[1]), 'x5'); op('h2', '+', 'h2', 'm2')
        q = [(Mww[0][0] * qc[0] + Mww[0][1] * qc[1]) % p, (Mww[1][0] * qc[0] + Mww[1][1] * qc[1]) % p]
        P, lam = P1, lam1
    assert P[0][1] == 0 and P[1][0] == 0               # P_r = D: the exit lanes are scaled lanes
    # exit (3): the round-60 constants
    c = rc[60]
    op('x', '+', 'h0', const('x_k0', delta + c[0] * inv(lam)))
    op('y1', '+', 'h1', const('x_k1', (q[0] + c[1]) * inv(P[0][0])))
    op('y2', '+', 'h2', const('x_k2', (q[1] + c[2]) * inv(P[1][1])))
    lanes, sig = ['x', 'y1', 'y2'], [lam, P[0][0], P[1][1]]
    for rnd in (60, 61, 62):                            # 24 each
        sbox3(lanes); lanes, sig = dense('r%d' % rnd, sig, rc[rnd + 1])
    sbox3(lanes)                                        # round 63: S-boxes and row 0 (13)
    s5 = [pow(s, 5, p) for s in sig]
    OUT = M[0][0] * s5[0] % p
    op('m1', '*', const('o_a', M[0][1] * s5[1] * inv(OUT)), 'z1'); op('m2', '*', const('o_b', M[0][2] * s5[2] * inv(OUT)), 'z2')
    op('s', '+', 'z0', 'm1'); op('x', '+', 's', 'm2')
    return prog, C, E0[0], OUT, message

def run(prog, C, x):
    env = dict(C); env['x'] = x
    for dst, o, a, b in prog:
        env[dst] = env[a] * env[b] % p if o == '*' else (env[a] + env[b]) % p
    return env['x'], len(prog)

def main():
    path = sys.argv[1]; rs = [int(sys.argv[2])] if len(sys.argv) > 2 else [6]
    rc, M = load(path)
    for r in sorted(set(rs + [0, 1, 3, 7, 10])):
        prog, C, E00, OUT, message = build(r, rc, M)
        rnd = random.Random(1000 + r)
        for _ in range(100):
            W = rnd.randrange(p)
            y, nops = run(prog, C, (W + E00) % p)
            assert OUT * y % p == permute(message(W), r, rc, M)[0], r
        assert nops == 135 + 12 * r
        print('r = %d: %d operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok' % (r, nops))
    r = rs[0]
    prog, C, E00, OUT, _ = build(r, rc, M)
    print('E0_0 = 0x%064x' % E00); print('OUTSCALE = 0x%064x' % OUT)
    if '--list' in sys.argv:
        print('constants:'); [print('%s = 0x%064x' % kv) for kv in C.items()]
        print('listing:'); [print('%s := %s %s %s' % (d, o, a, b)) for d, o, a, b in prog]

if __name__ == '__main__':
    main()
```

## Appendix B.R: the interpolation of stage B, itemised (yukonautominer entry, second change; the method of our r = 9 and r = 10 interpolation entries, `710d2041` and its r = 10 port, with the solve of section 3 in its chirp-z form)

`1be3fe7c` and its bases charged the `297` inverse transforms of size `B = 3 n` (`n = 2^31`), the geometric solve of the cosets (two correlations of length `S = 768` per position) and the normalisation as one remainder of row B, `2,489,384,952,229,263 - 3,826,815,860,736 * 279 - 64,746 - 1 - 38,947,109,800,110 = 1,382,756,217,219,062` (`722.67` per point of the `kappa B = 1,913,407,930,368`), not itemised. This entry runs and charges the same computation as follows; the evaluations, the point loop and every other row are unchanged.

**Rows.** In the layout of Appendix B, coset `k` stores the value at `S_{k,i} = u_k omega^i` at position `row * n + rev_31(i mod n)`, `row = i mod 3`, in the block array of stage B. With `rho = omega^e3` (order 3) and `nu = omega^en` (order `n`; `e3 = 0 mod n`, `e3 = 1 mod 3`, `en = 0 mod 3`, `en = 1 mod n`), `omega^i = rho^row nu^(i mod n)`, so row `r` of coset `k` holds the values of `w_k(rho^r X)` on the subgroup of order `n` in bit-reversed order (`w_k` the polynomial of degree `< B` of section 3). The twiddle table of stage init holds the powers of `psi = 5^((p-1)/2^32)` (`ntt_init(32)`, `2^31` entries), and `psi = zeta^3`, so its root of order `n` is `tau = psi^2 = omega^3 = nu^3`. An inverse transform of size `n` of a row in the root `tau` (bit-reversed input, natural output, unnormalised) has at output `y` the value `n sum_t w_k[j + t n] rho^(r (j + t n))` with `j = 3 y mod n`; the fused pass reads `y = d j mod n`, `d = 3^-1 mod n = 715,827,883`, stepped by `d` with one conditional subtraction (4 per `j`).

**Row inverses.** Each of the `3 * 297 = 891` rows runs the inverse block-form passes of 4.2 on `2^31` points in place (the inverse block bodies of 1 to 7 layers; the group twiddles from the twiddle table of stage init, read at stride 2 for the plan of `2^31` points as in 4.3G): per pass of `k` layers from layer `l`, `2^(31-k)` blocks at `blk(k) = 2^(k+1) + 3k 2^(k-1) + 3`, `2^l` groups at `grp(k)` and the inverse set-up `6 + (9k + 2) + 12`; the group-0 variant is not taken. The least-charge split without the group-0 variant is `6, 6, 6, 6, 7` (dynamic program, cost12.py; an upper bound on the split of 4.2, which takes the variant): `124,086,686,659` per row (`57.78` per point), `110,561,237,813,169` for the 891 rows. The factor `n` of the unnormalised inverses is not removed (folded into the normalisation).

**The fused pass (per `j < n`).** For each coset `k`: the three loads `Q_(k,r)[y]` with their addresses (the base address of the group is formed once per `j`; each load is the base plus the fixed offset `(3k + r) n`) 6; the 3-point inverse DFT across the rows, `A = Q_1 + Q_2`, `D = Q_1 - Q_2`, `Y_0 = Q_0 + A`, `h = Q_0 - A/2`, `E = c D` with `c = (rho^-1 - rho^-2)/2`, `Y_1 = h + E`, `Y_2 = h - E`, 8, whose outputs are `3n w_k[j + t n]` at the three `t` with `j + 2t = s mod 3` (`n = 2 mod 3`; the twist of the radix-3 stage is a rotation of the output index); per `t` the running factor `r_(k,t) = u_k^-(j + t n) / (M'(z^k) z^C(k,2))` loaded, applied, advanced by the step `u_k^-1` and stored back, and the product stored at position `kappa - 1 - k` of the input buffer `X_t` of the first correlation: the load and the two stores, each with its address (4.2), 6, the two multiplications 2, 8 each, 24; the step `u_k^-1` loaded from its table with its address 2; the coset loop 3: `43` per coset. Per `j`: the base address 1, the read index 4, the loop 3: `297 * 43 + 8 = 12,779`, `12,779 * 2^31 = 27,442,693,537,792`. The loop over `j` is written three times, once per rotation (`j mod 3`), so no counter modulo 3 is kept; `n = 2 mod 3` leaves a tail of two iterations. The product `a_k z^-C(k,2)` of section 3 (`a_k = W_k[j'] / M'(z^k)`, `W_k[j'] = u_k^-j' w_k[j']`) is thus formed by one multiplication; the constants `1/(M'(z^k) z^C(k,2))` sit in the initial values of the running factors.

**The solve (per position `j' = j + t n < B`).** Section 3 recovers `h_t'[j'] = g_c[j' + t' B]` (`t' < 297`) from the `W_k[j']` by two correlations, each one cyclic convolution of length `S = 768 >= 2 kappa - 1`: (1) the forward transform of `X_t` (its tail `kappa .. S - 1` is zero: the first pass of each forward transform reads the input buffer and writes the work buffer, so the zeros, written once per trial, stay), the pointwise product with the spectrum of the chirp `z^C(i,2)` (`i < 2 kappa - 1`), the inverse transform; the outputs at `kappa - 1 + i` (`i < kappa`) are `A(i) z^C(i,2)` up to the factor `S`; (2) each is multiplied by `z^-C(i,2)` (a table) and stored at position `kappa - 1 - i` of the input buffer `Y` of the second correlation (zero tail likewise), the forward transform, the pointwise product with the spectrum of `(mu_1, ..., mu_kappa)` scaled by `lambda`, the inverse transform; the outputs at `kappa - 1 + t'` are `g_c[j' + t' B]` (`lambda`, the monic scaling, absorbs the factor `3n` of the row inverses and the 3-point stage, `1/OUTSCALE`, the factors `S` of the two inverses of length `S` and the leading coefficient). Each transform of length `S = 3 * 2^8` is a transform of 4.2: the twiddle-free radix-3 stage at 8 per point (charged per point) and three rows of `2^8` points in block form, rows split `3, 5` (the least charge without the group-0 variant): forward `20,130`, inverse `20,136` (cost12.py; twiddles from the table of stage init, stride `2^24`). Per position (every load and store outside the block-form passes with its address operation, 4.2): four transforms `2 * 20,130 + 2 * 20,136 = 80,532`; the two pointwise products, each per point two loads and the store with their addresses 6, the product and control 2, `2 * 8 S = 12,288`; the chirp scaling, per `i` the load, the table load and the store with their addresses 6, the product and control 2, `8 kappa = 2,376`; the stores into the array of `g` (`n1 = kappa B` words; the positions above `m` receive the computed zeros, so none is skipped and no zero-fill is run), per `t'` the load and the store with their addresses 4, the pointer and control 2, `6 kappa = 1,782`; each of these element loops is written eight elements per pass: 3 of control per pass of eight, at most 3 per element of a tail of fewer than eight, and 3 per loop, inside the control of 1 per element charged; control 10; the entries of the four transforms (6 forward, 3 inverse) and the loads of the radix-3 constants (8 per transform), charged 50: `97,038` per position, `97,038 * 6,442,450,944 = 625,162,554,703,872`. The buffers `X_t` and `Y`, the two spectra and the output windows are held in the index map of the transforms of length `S` (position `i` at row `i mod 3`, column `i mod 2^8`, the map under which the radix-3 stage of 4.2 is twiddle-free); the loops over `k`, `i` and `t'` are written three times, once per row, and split at the column wrap, so the address of each access is one operation, and the zero tails are the positions `i >= kappa` of that map.

**The leading coefficient and the constants (once per trial).** `m = 1,907,348,632,812 = j_l + 296 B`: the position `j_l` (its group `j0 = j_l mod n`, `t0 = j_l div n`, read at `y0 = d j0 mod n`) is solved first with `lambda = 1`, its running factors by direct powers; `g_c[m] lambda^-1` is tested nonzero (the test of stage B) and inverted, and `lambda` is folded into the spectrum of `mu` (`S` multiplications). The constants of section 3: `z = 4^B`, the nodes `z^k`, `mu` by the q-binomial theorem of section 3 (the `q`-binomial coefficients by running products, one batch inversion), `M'(z^k)` by the product formula (prefix and suffix products, one batch inversion), `z^C(i,2)` for `i < 2 kappa - 1` and their inverses, the two spectra (two forward transforms), the initial running factors `u_k^-(t n) / (M'(z^k) z^C(k,2))` and the steps `u_k^-1`, `rho` and `c`, the zero tails of the input buffers, the plan, the set-up of the static buffers of the solve and the stage bookkeeping: at most `3 * 10^7` operations with every inversion at 5,610; charged `1,000,000,000`.

**Total.** Interpolation `110,561,237,813,169 + 27,442,693,537,792 + 625,162,554,703,872 + 1,000,000,000 = 763,167,486,054,833` (`398.85` per point, was `722.67`). Row B `3,826,815,860,736 * 279 + 64,746 + 1 + 38,947,109,800,110 + 763,167,486,054,833 = 1,869,796,221,065,034` (was `2,489,384,952,229,263`). `N_max = 274,004,220,525,157,419 - 1,382,756,217,219,062 + 763,167,486,054,833 = 273,384,631,793,993,190`, `log2(N_max / 468) = 49.0533450382`, `time_log2 = 49.05335`.

**Memory.** The arrays of stage B are those of the base: the block array of the 297 transform inputs (the row inverses run in place in it) and the array of `g` of stage A, which the stores of the solve write; the peaks, the arena and the live set are unchanged. The buffers and tables of the solve and the code of the fused pass are `1,114,112` bytes of code and static data added to the footprint (section 7); the transforms reuse the block bodies of 4.2. Registers: the passes use the register file as the block form of 4.2 does (at most 256 field registers); the fused pass holds per coset at most 12 field values (three loads, the DFT temporaries, `c`, `1/2`, a factor and a step) and the group address, the read index, `d` and the buffer bases in integer registers. The evaluations of stage B are finished before the interpolation starts, so the 109 constants of `L` are no longer held.

**Checks.** The first program runs the interpolation end to end on toy plans with the real `p` (`kappa = 5, 7, 6, 9` cosets of `3 * 2^a` points, `a = 3, 5`; `a` odd so that `n = 2 mod 3` as at `a = 31`; the geometric points `u_k = 4^k`, `z = 4^B`; `S` the smallest `2^b` or `3 * 2^b` that is at least `2 kappa - 1`, here `12`, `16` and `24`): the values `g(u_k omega^i) / OUTSCALE` of a random polynomial of degree `m` (the leading coefficient in each of the three thirds `t`, in the last block `t' = kappa - 1` as at r = 12) in the layout of Appendix B; the row inverses in the root of the twiddle table (`tau = nu^3` asserted) with the read index `y = d j mod n`; `M`, with `mu` by the q-binomial route (running products, one batch inversion) asserted against the product, and `M'(z^k)` (the product formula asserted against the derivative of `M`); the fused pass with the rotation and the running factors; the two correlations as cyclic convolutions of length `S` with the chirp and `mu` spectra; the leading coefficient first and `lambda` folded into the `mu` spectrum. It asserts the exact monic coefficients and the zeros above `m`, and that its counter of the charged operations of the pass outside the transforms equals the formulas of the second program. The transforms of length `S` are computed there by a direct DFT; their charge is that of 4.2, computed by the second program, which prints the split, the charges and the totals.

```
plan  5 cosets of 3 * 2^3, deg  100, S = 12 (lead at j0 =  4, t = 0, t' = 4): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  7 cosets of 3 * 2^3, deg  160, S = 16 (lead at j0 =  0, t = 2, t' = 6): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  6 cosets of 3 * 2^5, deg  520, S = 12 (lead at j0 =  8, t = 1, t' = 5): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  9 cosets of 3 * 2^5, deg  850, S = 24 (lead at j0 = 18, t = 2, t' = 8): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
per coset and j 43, per j 8, per j' 16 S + 14 kappa + 60 + the four transforms of length S
```

```python
"""Appendix B.R check (yukonautominer entry): the interpolation of stage B on toy plans, end to end, with the geometric
solve of section 3 in its chirp-z form (two cyclic convolutions of length S per position).
kappa cosets of B = 3 n points, n = 2^a with a odd (n = 2 mod 3, as n = 2^31), the real p.  zeta = 5^((p-1)/(2B)),
omega = zeta^2, v_k = 2^k, u_k = 4^k, z = 4^B (section 3).  Coset k holds g(u_k omega^i) / OUTSCALE at position
row * n + rev_a(i mod n), row = i mod 3 (the layout of Appendix B).  Per coset and row an inverse radix-2 transform of
size n (bit-reversed input, natural output, unnormalised) in the root of the twiddle table: tau = psi^2,
psi = 5^((p-1)/(2n)), so tau = nu^3 (nu = omega^en the row root of the layout) and the output at y is the coefficient
at j = 3 y mod n; the fused pass reads y = d j mod n, d = 3^-1 mod n.  Per j < n: per coset the three loads, the
3-point inverse DFT across the rows (w_k[j + t n] = Y_((j + 2t) mod 3) / (3n)), and per t the untwist by the running
factor r_(k,t) = u_k^-(j + t n) / (M'(z^k) z^C(k,2)) (initial value u_k^-(t n) / (M'(z^k) z^C(k,2)), step u_k^-1),
stored at X_t[kappa - 1 - k].  Per j' = j + t n: the first correlation (X_t times the spectrum of the chirp
c_i = z^C(i,2), i < 2 kappa - 1, cyclic length S), the outputs at kappa - 1 + i (i < kappa) scaled by z^-C(i,2) into
Y[kappa - 1 - i], the second correlation (Y times the spectrum of (mu_1, ..., mu_kappa) scaled by lambda), and the
outputs at kappa - 1 + t' are g_c[j' + t' B] (t' < kappa), stored into the array of n1 = kappa B elements.  The two
input buffers keep their zero tails (the first pass of each forward transform reads the input buffer and writes the
work buffer).  The leading coefficient is formed first (the position j_l = m mod B, with lambda = 1), tested nonzero,
and lambda = 1/lead folded into the spectrum of mu, which absorbs 1/(3n), 1/OUTSCALE and the factors S of the
unnormalised inverse transforms.  The transforms of length S are computed here by a direct DFT (the charge is that
of 4.2, cost12.py); the program counts the charged operations of the pass other than the transforms per j and per j'
and compares them with the formulas of cost12.py.  Asserts the exact monic coefficients and the zeros above m.
Standard library only."""
import random
p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
def rev(x, b): return int(format(x, '0%db' % b)[::-1], 2) if b else 0
def inv(x): return pow(x, p - 2, p)

def size_S(kap):                                       # the smallest 2^b or 3 * 2^b that is at least 2 kappa - 1
    return min(c for b in range(64) for c in (2 ** b, 3 * 2 ** b) if c >= 2 * kap - 1)

def per_k(): return 6 + 8 + 2 + 3 * 8 + 3                # 3 loads with addresses, DFT3, the step load with its address, 3 x (factor load 2, apply, step, factor store 2, store 2), loop
def per_j_extra(): return 8                              # base address, read index step with wrap 4, loop 3
def per_jp_extra(S, kap): return 2 * 8 * S + 8 * kap + 6 * kap + 10 + 50   # 2 pointwise products, chirp scaling, stores of g, control, transform entries (every load and store with its address)

def dft(x, w):                                           # direct transform: X_i = sum_k x_k w^(ik)
    S = len(x); return [sum(x[k] * pow(w, i * k, p) for k in range(S)) % p for i in range(S)]

def run(a, kap, m):
    n = 2 ** a; B = 3 * n; n1 = kap * B; S = size_S(kap)
    assert n % 3 == 2 and (kap - 1) * B < m + 1 <= n1 and (p - 1) % S == 0
    zeta = pow(5, (p - 1) // (2 * B), p); omega = zeta * zeta % p
    coef = [random.randrange(p) for _ in range(m)] + [random.randrange(1, p)]
    OUTSCALE = random.randrange(1, p); osi = inv(OUTSCALE)
    def G(x):
        y = 0
        for c in reversed(coef): y = (y * x + c) % p
        return y
    u = [pow(4, k, p) for k in range(kap)]
    X0 = []
    for k in range(kap):                                 # stage B output: values / OUTSCALE in the layout of Appendix B
        Xk = [0] * B; w = u[k]
        for i in range(B):
            Xk[(i % 3) * n + rev(i % n, a)] = G(w) * osi % p; w = w * omega % p
        X0.append(Xk)
    e3 = next(e for e in range(0, B, n) if e % 3 == 1); en = next(e for e in range(0, B, 3) if e % n == 1)
    nu = pow(omega, en, p)
    psi = pow(5, (p - 1) // (2 * n), p); tau = psi * psi % p
    assert tau == pow(nu, 3, p)
    d = pow(3, -1, n); taui = inv(tau)
    Q = []                                               # row inverses in the root tau (unnormalised)
    for k in range(kap):
        Qk = []
        for r in range(3):
            A = X0[k][r * n:(r + 1) * n]; h = 1
            while h < n:
                wl = pow(taui, n // (2 * h), p)
                for st in range(0, n, 2 * h):
                    t = 1
                    for q in range(h):
                        x0, x1 = A[st + q], A[st + q + h] * t % p
                        A[st + q], A[st + q + h] = (x0 + x1) % p, (x0 - x1) % p; t = t * wl % p
                h *= 2
            Qk.append(A)
        Q.append(Qk)
    # once-per-trial constants (section 3)
    rho = pow(zeta, 2 * e3, p); assert rho != 1 and pow(rho, 3, p) == 1
    half = inv(2); ri = rho * rho % p; cc = (ri - ri * ri) * half % p
    z = pow(4, B, p); nodes = [pow(z, k, p) for k in range(kap)]; assert len(set(nodes)) == kap
    C2 = lambda x: x * (x - 1) // 2
    mu = [1]                                             # M(X) = prod (X - z^k) = sum mu_i X^i
    for nk in nodes:
        mu = [((mu[i - 1] if i else 0) - nk * (mu[i] if i < len(mu) else 0)) % p for i in range(len(mu) + 1)]
    # mu by the q-binomial theorem (the route of Appendix B.R): mu_i = (-1)^(kap-i) z^C(kap-i,2) [kap, kap-i]_z, the q-binomials by
    # running products of (1 - z^(kap-l+1)) and (1 - z^l), the denominators inverted by one batch inversion (prefix products)
    num = [1]; den = [1]
    for l in range(1, kap + 1):
        num.append(num[-1] * (1 - pow(z, kap - l + 1, p)) % p); den.append(den[-1] * (1 - pow(z, l, p)) % p)
    pre = [1]
    for x in den: pre.append(pre[-1] * x % p)
    acc = inv(pre[-1]); dinv = [0] * len(den)
    for i in range(len(den) - 1, -1, -1): dinv[i] = acc * pre[i] % p; acc = acc * den[i] % p
    assert all(dinv[i] * den[i] % p == 1 for i in range(len(den)))
    muq = [(-1) ** (kap - i) * pow(z, C2(kap - i), p) * num[kap - i] * dinv[kap - i] % p for i in range(kap + 1)]
    assert muq == mu
    Md = []
    for k in range(kap):                                 # M'(z^k) by the product formula of section 3
        v = pow(z, C2(k) + k * (kap - 1 - k), p)
        for jj in range(1, k + 1): v = v * (pow(z, jj, p) - 1) % p
        for jj in range(1, kap - k): v = v * (1 - pow(z, jj, p)) % p
        Md.append(v)
    for k in range(kap):                                 # check against the derivative of M
        assert Md[k] == sum(i * mu[i] * pow(nodes[k], i - 1, p) for i in range(1, kap + 1)) % p
    wS = pow(5, (p - 1) // S, p); wSi = inv(wS)
    chirp = [pow(z, C2(i), p) for i in range(2 * kap - 1)] + [0] * (S - 2 * kap + 1)
    Chat = dft(chirp, wS)
    muv = [mu[i + 1] for i in range(kap)] + [0] * (S - kap)   # (mu_1, ..., mu_kappa)
    Muhat = dft(muv, wS)
    sc = [inv(pow(z, C2(i), p)) for i in range(kap)]     # z^-C(i,2)
    step = [inv(uk) for uk in u]
    psik = [inv(Md[k] * pow(z, C2(k), p) % p) for k in range(kap)]
    def dft3(q0, q1, q2):                                # Y_s = sum_r rho^(-r s) q_r, 8 field operations
        A_ = (q1 + q2) % p; D_ = (q1 - q2) % p; h_ = (q0 - A_ * half) % p; E_ = cc * D_ % p
        return [(q0 + A_) % p, (h_ + E_) % p, (h_ - E_) % p]
    Y = [0] * S                                          # the input buffer of the second correlation, zeroed once
    def solve(Xt, Mh):                                   # the two correlations at one position j'
        assert all(x == 0 for x in Xt[kap:]) and all(x == 0 for x in Y[kap:])   # the zero tails persist
        F1 = dft(Xt, wS); F1 = [x * c % p for x, c in zip(F1, Chat)]; O1 = dft(F1, wSi)
        for i in range(kap): Y[kap - 1 - i] = O1[kap - 1 + i] * sc[i] % p
        F2 = dft(Y, wS); F2 = [x * c % p for x, c in zip(F2, Mh)]; O2 = dft(F2, wSi)
        return [O2[kap - 1 + tt] for tt in range(kap)]
    # the leading coefficient first: position j_l = m mod B, group j0 = j_l mod n, t0 = j_l div n; direct powers
    jl, tl = m % B, m // B; j0, t0 = jl % n, jl // n; y0 = d * j0 % n
    assert tl == kap - 1
    Xl = [0] * S
    for k in range(kap):
        Yk = dft3(Q[k][0][y0], Q[k][1][y0], Q[k][2][y0])[(j0 + 2 * t0) % 3]
        Xl[kap - 1 - k] = Yk * pow(step[k], jl, p) * psik[k] % p
    lead = solve(Xl, Muhat)[tl]
    assert lead != 0                                     # the test of stage B
    lam = inv(lead); Mh = [x * lam % p for x in Muhat]   # lambda folded into the spectrum of mu (S multiplications)
    # the fused pass
    fac = [[pow(step[k], t * n, p) * psik[k] % p for t in range(3)] for k in range(kap)]
    g = [None] * n1; y = 0; ops = 0; nsolve = 0
    X = [[0] * S for _ in range(3)]                      # the input buffers, zeroed once: their tails kappa .. S - 1 are never written
    for j in range(n):
        ops += 1                                         # base address of the group
        for k in range(kap):
            q = [Q[k][r][y] for r in range(3)]; ops += 3 * 2
            Ys = dft3(*q); ops += 8
            st = step[k]; ops += 2                       # the step u_k^-1 loaded from its table, with its address
            for t in range(3):
                s = (j + 2 * t) % 3
                X[t][kap - 1 - k] = Ys[s] * fac[k][t] % p          # factor load 2, apply 1, store 2 (each access with its address)
                fac[k][t] = fac[k][t] * st % p                     # step 1, factor store 2
                ops += 8
            ops += 3                                     # loop control per coset
        for t in range(3):
            jp = j + t * n
            h = solve(X[t], Mh); nsolve += 1
            ops += 2 * 8 * S                             # the two pointwise products (two loads and the store, each with its address, product, control)
            ops += 8 * kap                               # chirp scaling: load, constant load, store, each with its address, product, control
            for tt in range(kap): g[jp + tt * B] = h[tt]
            ops += 6 * kap                               # load and store, each with its address, pointer, control
            ops += 10                                    # per j' control
            ops += 50                                    # the entries of the four transforms and the radix-3 constants
        y += d; ops += 1
        ops += 2
        if y >= n: y -= n
        ops += 1                                         # wrap test and conditional subtraction, charged on every j
        ops += 3                                         # loop control
    assert ops == n * (kap * per_k() + per_j_extra()) + 3 * n * per_jp_extra(S, kap)
    assert nsolve == B
    li = inv(coef[m])
    assert g[:m + 1] == [c * li % p for c in coef] and all(x == 0 for x in g[m + 1:])
    return S, (t0, j0, tl)

if __name__ == '__main__':
    random.seed(13)
    for a, kap, m in ((3, 5, 100), (3, 7, 160), (5, 6, 520), (5, 9, 850)):
        S, (t0, j0, tl) = run(a, kap, m)
        print('plan %2d cosets of 3 * 2^%d, deg %4d, S = %2d (lead at j0 = %2d, t = %d, t\' = %d): row inverses in the table root, '
              'fused 3-point DFTs, untwist by running factors with 1/(M\' z^C(k,2)) folded, two cyclic correlations of length S '
              'per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; '
              'operation count of the pass outside the transforms = formula: ok' % (kap, a, m, S, j0, t0, tl))
    print('per coset and j %d, per j %d, per j\' %s' % (per_k(), per_j_extra(), '16 S + 14 kappa + 60 + the four transforms of length S'))
```

```
row inverse of 2^31 points, split [6, 6, 6, 6, 7] (exact minimum): 124086686659
rows: 3 * 297 = 891 row inverses: 110561237813169
transform of S = 768 points: forward 20130 (rows split [3, 5]), inverse 20136 (rows split [3, 5])
fused pass, per j < 2^31: 43 per coset * 297 + 8 = 12779; total 27442693537792
solve, per j' < B: 2 * 20130 + 2 * 20136 + 16 * 768 + 14 * 297 + 10 + 50 = 97038; total 625162554703872
once per trial (constants, spectra, lead, lambda, buffers, bookkeeping): 1000000000
interpolation of stage B: 763167486054833 (398.85 per point of 1913407930368)
```

```python
"""Appendix B.R count (yukonautominer entry): the interpolation of stage B at r = 12 under the pass charges of 4.2.
A block-form pass of k layers from layer l0 of a row of 2^a points: 2^(a-k) blocks at blk(k) = 2^(k+1) + 3k 2^(k-1) + 3,
2^l0 groups at grp(k) (16 for k <= 3, 24 for k = 4, 2^k + 8 for k = 5, 6, 7), the set-up 5 + (9k + 2) + 12 (forward) or
6 + (9k + 2) + 12 (inverse); the group-0 variant is not taken.  A transform of S = 3 * 2^a points: the twiddle-free
radix-3 stage at 8 per point (charged per point, not per leaf of three) and three rows; the split of each row is the
exact minimum, without the group-0 variant, over all splits into passes of at most 7 layers (a dynamic program).  Standard library only."""
def grp(k): return 16 if k <= 3 else 24 if k == 4 else 2 ** k + 8
def blk(k): return 2 ** (k + 1) + 3 * k * 2 ** (k - 1) + 3
def passc(a, k, l, inv): return 2 ** (a - k) * blk(k) + 2 ** l * grp(k) + 9 * k + 19 + (1 if inv else 0)
def row(a, inv):
    """exact minimum over all splits of a layers into passes of 1 to 7 layers (dynamic program over the layer boundaries)"""
    best = {0: (0, ())}
    for l in range(1, a + 1):
        best[l] = min((best[l - k][0] + passc(a, k, l - k, inv), best[l - k][1] + (k,)) for k in range(1, min(7, l) + 1))
    return best[a]
def transform(S, inv):
    a = (S // 3).bit_length() - 1; assert S == 3 * 2 ** a
    c, ks = row(a, inv); return 3 * c + 8 * S, ks

KAP = 297; S = 768; n = 2 ** 31; B = 3 * n
PER_K = 43; PER_J = 8                        # per coset: 3 loads 6, DFT3 8, step load 2, 3 x 8, loop 3 (every load and store with its address)
CALLS = 50                                   # the entries of the four transforms (6 forward, 3 inverse) and the radix-3 constants
def per_jp(F, I): return 2 * F + 2 * I + 16 * S + 14 * KAP + 10 + CALLS   # pointwise 8 per point, chirp scaling 8 and stores 6 per entry
ONCE = 10 ** 9

if __name__ == '__main__':
    R, rks = row(31, True)
    F, fks = transform(S, False); I, iks = transform(S, True)
    print('row inverse of 2^31 points, split %s (exact minimum): %d' % (list(rks), R))
    print('rows: 3 * %d = %d row inverses: %d' % (KAP, 3 * KAP, 3 * KAP * R))
    print('transform of S = %d points: forward %d (rows split %s), inverse %d (rows split %s)' % (S, F, list(fks), I, list(iks)))
    pj = n * (KAP * PER_K + PER_J); pjp = per_jp(F, I)
    print('fused pass, per j < 2^31: %d per coset * %d + %d = %d; total %d' % (PER_K, KAP, PER_J, KAP * PER_K + PER_J, pj))
    print('solve, per j\' < B: 2 * %d + 2 * %d + 16 * %d + 14 * %d + 10 + %d = %d; total %d' % (F, I, S, KAP, CALLS, pjp, B * pjp))
    tot = 3 * KAP * R + pj + B * pjp + ONCE
    print('once per trial (constants, spectra, lead, lambda, buffers, bookkeeping): %d' % ONCE)
    print('interpolation of stage B: %d (%.2f per point of %d)' % (tot, tot / (KAP * B), KAP * B))
```
