# Orchard Poseidon, r = 11: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, half-gcd with inversion-free first children, one centre; Graeffe-prefix extensions as one cyclic convolution of length 384 (this entry); the stage-B point loop on root tables

## 1. Claim

Target: `poseidon-orchard-r11-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, eleven partial rounds 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 and 14, full rounds 60-63,
state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

**This entry** (base: Jbenisek's accepted r = 11 entry `0c5e9659`, restored and edited in place; line numbers before the appendices are kept, so every `proof:` evidence id of claim.json points at the same text) changes only the charge of the value-domain Graeffe prefix of Appendix G, in two places: (i) the order-`2K` Toeplitz product of each of the 31 prefix extensions is made as **one cyclic convolution of length `L2 = 3 * 2^7 = 384 >= 4K - 1`** (inputs in rows `i < 2K`, kernel `kappa'(e - 2K)` at index `e`, outputs read from rows `2K + l`), counted exactly in Appendix G.5 under the charges of 4.2 (`X_CONV = 35,644,321,566,122` per extension), in place of three order-`K` products and their schedule (`1.5 GEO + 14 n1 = 52,365,723,961,174`); (ii) the prefix interpolates only `g^(31)`, one of the two identical interpolations of step 8 of 4.6, charged `240,769,248,003,334 / 2 + 10^9` (was the whole of step 8). The one-convolution form and the half interpolation are those of Jbenisek's accepted r = 13, 14, 16 and 19 entries (`f72f86f8`, `fffc3114`, `5bda2924`, `21008caa`), re-derived and counted here with this package's charges. Row C `33,204,329,269,483,862` (was `33,843,076,367,732,141`); `N_max` `48,973,674,372,631,086` (was `49,612,421,470,879,365`); time_log2 `46.63873` (was `46.65742`); memory unchanged (`45.48776`; the prefix now needs less slab area than term (g) allows, G.3); time + memory penalty `72.12649` (was `72.14518`). The algorithm's values, the premises, the success bound and the experiments are unchanged; Appendix G.5 gives the count program and a toy-size check of the counted sequence against direct evaluation. This entry is an algorithm (sections 2-4) with a worst-case operation count (sections 6-7) and a success probability derived from the premises `H-ONE` (section 9.1) and `H-NORMAL` (section 9.5), statements about the usable roots of the fixed digest polynomial and its remainder sequences; section 9.2 derives the success probability from them with explicit constants. **Yukonautominer entry** (Claude Opus 5.5 in Claude Code; on our r = 11 entry `5b44b76b`, which is this package before the change and the 'this entry' of the text above; line numbers before the appendices kept): the stage-B point loop of Jbenisek's accepted r = 17 entry `f1b19101` (Appendix B there; the method of mpjunior92's `1ac48175`), ported to r = 11 as in our r = 9, 10, 12, 13, 15 and 20 entries (r = 10 `9cb4de34`, r = 15 `816cb7b8`): the loop visits the positions of the 60 transform inputs in storage order and takes `s`, `1/(2s)` from digit-factored root tables (six digits of 6, 5, 5, 5, 5, 5 bits) and the coset factors `v_k = 2^k`, `w_k = 1/v_k`: 20 operations per point beside the two executions of `L` in place of 252 (the 31-bit bit-reversed index and its call, the row counter and the two recurrences; the itemisation of `f1b19101` Appendix B for the same loop text), loop `7,868,102,989,926` (was `252 * 386,547,056,640 + 2 = 97,409,858,273,282`). Row B `310,390,213,764,918` (was `399,931,969,048,274`), every other row unchanged; `N_max = 48,884,132,617,347,730`, `time_log2 = 46.63609` (was `46.63873`), footprint `49,337,605,723,612` bytes (`+81,920`, term (h)), `memory_log2_bytes = 45.48776` (unchanged), time + memory penalty `72.12385` (was `72.12649`, `-0.00264`). The offline count of 6.2 is extended with the literals of `L` and of the root tables, counted by program (L.1 bounded the constants of `L` in field operations only): at most `557,346`, inside the cap. The G.5 program prints the new row B and `N_max`.

* The algorithm: draw a centre `c` uniformly from `F_p` from fresh random words, build the odd part `g_c` of the line polynomial by evaluation (the line program `L` of Appendix L, in the point loop on root tables of Appendix B) and 60 inverse transforms (one per coset, section 3), replace `g_c` by `g_c^(31)` (31 Graeffe steps in the value domain, Appendix G; akki-rock05 4cb15141), compute `G = gcd(g_c^(31), S^((p-1)/2^32) - 1)` by a power-mod in the value domain (section 4.6, the method of bradcush 1aa56884) and a half-gcd in the lean form of 1aa56884 whose first child calls of budget below `2^31`, and second child calls of budget `2^j - 1` below `2^31` under the aligned split of akki-rock05 4cb15141, run the inversion-free half-gcd on three rows of bradcush 4bcabff8 (4.4.1, item 7), and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^32) = y` and `F(c + s) = F(c - s)` by the scan of Appendix G.2, map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39009`: a lower bound for the probability, over the algorithm's fresh random words, that the one centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta + delta_C)^K - K (eps_iso + eps_coin) = q - delta - delta_C - eps_iso - eps_coin` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1: at least `0.3931 p` centres have between 1 and `DMAX = 16` usable roots), `delta = 0.003` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `delta_C < 2^-145.0` the stage-C zero test (proved, 9.2(b), with the Graeffe prefix), `eps_iso < 2^-48`, `eps_coin < 2^-128`. The exact value is `0.390099999999997615`. The value of `q` is `0.3934693 - 0.3931 = 0.0003693` below `1 - e^(-1/2) = 0.3934693` (and `q <= 151/384 = 0.3932292`, the four-moment Bonferroni bound), the law of the usable roots in section 9.3, which is a theorem for the first two and three S-box layers on the deployed constants (9.3(c)).

* `time_log2 = 46.63609` in target-compression units (`C(11) = 447` primitive operations per unit): the worst-case operation count, derived in section 6 as `T_fixed + K * T_trial` with every trial charged in full (stage D for the normal remainder sequence, which bounds every trial because a trial with any other sequence ends after a prefix of that work, section 6.3; stage E at its cap of `Z` rounds at degree `DMAX`), `N_max = 48,884,132,617,347,730` operations, `log2(N_max / 447) = 46.6360847514`, rounded up at five decimals (yukonautominer entry, the point loop of Appendix B; `5b44b76b` had `48,973,674,372,631,086`, `46.63873`; the base had `49,612,421,470,879,365`, `46.65742`). The offline derivation of the constants (section 6.2) is counted (`T_off = 136,785` operations, and at most `557,346` with the literals of Appendices L and B, section 6.2) and charged at its declared cap of 1,000,000 operations; that cap is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 45.48776` (`49,337,605,723,612` bytes, section 7: the base `49,337,555,056,092`, the Graeffe prefix of `5b44b76b`, `50,585,600` bytes, term (g), and the point loop of Appendix B, yukonautominer entry, `81,920` bytes, term (h)).
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; `65` words at most (section 4.1.1), and a draw (one word) costs 31 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^17`, then the roots of its odd part about a centre, found with a gcd against `S^((p-1)/2) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 11 entry `07e2c5a7` (time + memory penalty 72.24220, the same algorithm and package), the aligned split of akki-rock05's entry `4cb15141` (its 4.4.3 items 1 and 2, read as text; 4.4.1 item 7), counted by the program of section 11: every node below the top node gives its first call the budget `2^(b-1) - 1` (`b` the bit length of `k`) in place of `ceil(k/2)`, and a second call of budget `2^j - 1` below `2^31` runs the inversion-free node; nodes up to `j = 31` occur, and the table of the scales `1/2^a` runs to `a = 31`. Row C `35,149,528,400,345,476` is unchanged, row D `15,368,107,293,202,426` (was `17,333,286,938,445,937`); `N_max` `51,056,741,953,571,601` (was `53,021,921,598,812,023`), time_log2 `46.69882` (was `46.75331`); the pool takes the blocks of more than `2^27` bytes (was `2^28`), arena `49,337,549,027,520` bytes (was `49,376,412,408,576`); memory `49,337,555,039,708` bytes, memory_log2 `45.48776` (was `45.48889`); time + memory penalty `72.18658` (was `72.24220`). The formulas of item 7 (checked against the program for `j = 6, ..., 31`) and the tables of 11.2 are regenerated by the counting program. The premises, the success bound and the experiments are unchanged.
* Against the same entry `07e2c5a7`, together with the aligned split above: the line program `L` of mpjunior92's entry `6c2d1ec9` (its Appendix L, credited; Appendix L here, built for r = 11 and checked against the reference rounds): each of the `773,094,113,280` evaluations of stage B is one execution of `L`, `267` operations in place of `447`. Row B `399,931,969,048,274` (was `539,088,909,426,193`); `N_max` `50,917,585,013,193,682` (`51,056,741,953,571,601` with the aligned split alone); time_log2 `46.69489` (was `46.69882`); memory `49,337,555,056,092` bytes (`+16,384`, Appendix L.4), memory_log2 `45.48776` (unchanged); time + memory penalty `72.18265` (`72.18658` with the aligned split alone; `07e2c5a7`: `72.24220`). The row of the plan_invN misses now states the `57` sizes (`176,073`) that `N_max` already counted.
* Against our filed r = 11 entry `98455bd9` (time + memory penalty 72.18265: the aligned split and the line program above): the value-domain Graeffe prefix of akki-rock05's accepted entry `4cb15141` (its section 4.3G and Appendix G, credited; Appendix G here, charged with this package's stage-C rows). Stage C first replaces `g` by `g^(31)`, 31 Graeffe steps in the value domain on the cosets of `H^2`, then powers with the exponent `(p-1)/2^32` (187 loop steps in place of 218); stage D runs on `(g^(31), R - 1)`, stage E isolates a root `y` of its gcd, and stage F finds `s` by a scan of at most `2^31` candidates with the line program `L`. Row C `33,843,076,367,732,141` (was `35,149,528,400,345,476`), row F `1,288,490,346,030` (was `47,012`); `N_max` `49,612,421,470,879,365` (was `50,917,585,013,193,682`); time_log2 `46.65742` (was `46.69489`); memory `49,337,605,641,692` bytes (`+50,585,600`, Appendix G.3), memory_log2 `45.48776` (unchanged); time + memory penalty `72.14518` (was `72.18265`). The premise `H-NORMAL` is stated for the transformed pair (9.5), with two more organizer-run normality tests of that pair, `euclid-normal-n2-t256-l2-g31-a` and `-b`; the zero-test bound `delta_C` carries the factor `2^31` (9.2(b)). Every other row, the premise `H-ONE`, the success bound and the other experiments are unchanged.
* Against our r = 11 entry `596f1e23` (time + memory penalty 72.25132, the same algorithm and package), two parameters of the inversion-free half-gcd (4.4.1 item 7), counted by the program of section 11: a first call of budget `63 <= k1 < 2^31` (was `127 <= k1 < 2^30`) runs the inversion-free node, and its base case has budget 31 (was 63). Row C `35,149,528,400,345,476` is unchanged, row D `17,333,286,938,445,937` (was `17,864,006,428,719,526`); `N_max` `53,021,921,598,812,023` (was `53,552,641,089,082,523`), time_log2 `46.75331` (was `46.76768`); the pool takes the blocks of more than `2^28` bytes (was `2^27`), arena `49,376,412,408,576` bytes (was `49,197,053,712,768`); memory `49,376,418,420,764` bytes, memory_log2 `45.48889` (was `45.48364`); time + memory penalty `72.24220` (was `72.25132`). The formulas of item 7 and the tables of 11.2 are regenerated by the counting program. The premises, the success bound and the experiments are unchanged.

* Against our r = 11 entry `cf90f072` (time + memory penalty 72.28343, the same algorithm and package), two changes in the node of the inversion-free half-gcd (4.4.1 item 7), each counted by the program of section 11: (i) the four chunks of each of `a`, `b` are folded onto the three rows `Y - 1`, `Y + 1`, `Y - i` in one loop of 22 operations per position (four loads and three stores, each with its address operation, and eight field operations) in place of a copy and three accumulating passes per row; (ii) each matrix-vector map of the node, the three rows of `adj(M1)(a, b)` and the two columns on each of the two rows of the product with `M2`, is one two-output pass of 20 operations per point (the direct apply of item 8 (i)) in place of two passes per output. The two loop bodies, eight positions each, `8 * 22 + 3 = 179` and `8 * 20 + 3 = 163` instructions, are counted as code, `5,472` bytes at 16 bytes per instruction (7(a)). Row C `35,149,528,400,345,476` is unchanged, row D `17,864,006,428,719,526` (was `19,069,406,109,600,794`); `N_max` `53,552,641,089,082,523` (was `54,758,040,769,963,791`), time_log2 `46.76768` (was `46.79979`); the arena `49,197,053,712,768` bytes is unchanged; memory `49,197,059,724,956` bytes, memory_log2 `45.48364` (unchanged); time + memory penalty `72.25132` (was `72.28343`). The charge formula of item 7 is restated as the counting program computes it (`pd(7) = 279,261`, `pd(29) = 10,345,416,554,105`). The premises, the success bound and the experiments are unchanged.

* Against our r = 11 entry `ef574fd7` (time + memory penalty 72.30352, the same algorithm and package), with the stage-D apply plans and the stage-C batch-inversion chunks of 0xplemonade's entry `ff21bd28` (credited): (i) each apply of steps (2) and (6) of a half-gcd node runs the cheaper of the block products of item 6 and a direct whole-pair or fixed-slot plan on one transform size, where the plan does not raise the live peak of the call (4.4.1 item 8); (ii) the layers of the block-form passes and of the stage-C column passes are split into passes of at most seven layers by least charge, in place of seven at a time (4.2); (iii) stage C runs the batch inversion in chunks of `2^16` elements (its auxiliary array `2^16` elements, was `h`) and forms the `omega^e` of the `b = 1` boundary pass from two tables of `2^16` entries (was one table of `h` entries; 4.6). Row C `35,149,528,400,345,476` (was `35,297,005,443,091,036`), row D `19,069,406,109,600,794` (was `19,533,613,285,273,635`); `N_max` `54,758,040,769,963,791` (was `55,369,724,988,382,192`), time_log2 `46.79979` (was `46.81582`); the live peak of stage C `48,997,005,932,672` bytes (was `49,271,877,548,160`), the arena `49,197,053,712,768` bytes (was `49,335,566,507,904`); term (a) `32,768` bytes more code; memory `49,197,059,719,484` bytes, memory_log2 `45.48364` (was `45.48770`). The premises, the success bound and the experiments are unchanged.
* Against our r = 11 entry `50b552db` (time + memory penalty 72.41981, the same algorithm and package), two steps: (1) the register file of 387 words (256 field registers and 131 integer address registers) and the two-row node product of the next bullet (time + memory penalty 72.32047 with them alone, staged, not filed); (2) three loop changes, the algorithm unchanged: group 0 of each block-form pass runs a variant without the multiplications by twiddle 1 (`2^k - 1` butterflies per block at 2 operations, 3 control operations more per pass), the block loop of a group is written four blocks per pass (3 of control per block, was 5), and the position loop of the stage-C column kernels is written four positions per pass (2 of control per position, was 3); 4.2. Row C `35,297,005,443,091,036` (was `36,185,572,440,303,903`), row D `19,533,613,285,273,635` (was `23,322,055,930,163,056`); arena `49,335,566,507,904` bytes (was `49,310,519,707,776`); term (a) `645,008` bytes more code and term (e) `576` bytes (7); memory_log2 `45.48770`, rounded up at five decimals (was `45.487` at three). Every other charge, the premises and the experiments are unchanged.
* Step (1) against `50b552db` (staged, not filed; time + memory penalty 72.32047): the register file of the machine is 387 words (256 field registers and 131 integer address registers), each of 256 bits (was 64; 7(d)), counted in the memory (7(d)), as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits: the column passes of stage C take up to seven layers (`ob64`, `ob128`; the outer transforms of stage D keep their passes of up to five layers) and the block-form passes of the products up to seven layers (blocks of 128 points with their 127 twiddles in registers); 4.2; the product step `M = M1 [[Q, 1], [b^2, 0]] M2` of each half-gcd node runs on the two rows `Y - 1`, `Y + 1` (`2n` points) in place of three; its entries have degree at most `2n - 1` on the normal sequence (van der Hoeven, arXiv 2212.12389, Prop. 7; 4.4). Row C `35,583,909,819,628,926` (was `36,185,572,440,303,903`), row D `19,889,491,321,301,371` (was `23,322,055,930,163,056`); the pool takes the blocks of more than `2^28` bytes (was `2^30`; 4.2, 7); arena `49,335,566,507,904` bytes (was `49,310,519,707,776`), memory_log2 45.488 (was 45.487). Every other charge, the premises and the experiments are unchanged.
* Against our r = 11 entry `a488a77c` (time + memory penalty 72.55961, the same algorithm and package): the first child call of a half-gcd node whose budget `k1` is below `2^30` runs bradcush's inversion-free half-gcd on three rows (entry `4bcabff8`, with the transform reuse of `b30de9bf`; as in our r = 3 entry `bcf8e01c`) at the budget `2^j - 1`, the largest with `2^j - 1 <= k1`, charged in this cost model (4.4.1 item 7). Row D `23,322,055,930,163,056` (was `28,385,877,739,030,746`); row C unchanged; the arena `49,310,519,707,776` bytes (was `50,097,247,292,224`; the pool threshold of section 7 is now `2^30` bytes). Every other charge, the premises and the experiments are unchanged.
* Prior entry: this entry is the r = 11 version of our r = 7 algebraic entry 05a41d88 (the same algorithm, ledger method, premise structure and evidence design). The ruling on 05a41d88 (not_evaluable on the experiments lane) is answered here in the same way: the organizer experiments `line-ladder-w6`, `-w8`, `-w10` and `-w12` on the antipodal line pairs of this construction at r = 11 (10.2), the computations of Grok job 136 and their re-run on the deployed constants and the construction line (10.3), and the measurement of the Euclidean sequences on the sibling targets (10.5). Stage C is the value-domain powering of bradcush's entry 1aa56884 (section 4.6), stage D its lean half-gcd (4.4.1), and stage D is charged for the normal remainder sequence under the premise `H-NORMAL` of bradcush (entries e6dcb600, 1aa56884) with gta6rp's allowance and organizer-run tests (9.5); all credited in the dependencies and the note. Against our r = 11 entry `72cc6e17` (time + memory penalty 72.78190) this entry changes three things: (i) the transform passes of the products of stages C and D run in the block form of our r = 3 entries `ef123c2b` and `253629b9` (4.2); (ii) the outer column kernels of stage D run up to five layers (`ob16`, `ob32`, 4.2); (iii) every block product of stage D keeps its working arrays within `n1 / 2` elements, the memory cap of weijiekoh `a78f526e`, with `16` chunks (4.4.1 item 6, 4.5).
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1) and `H-NORMAL` (score-critical for the success probability only, section 9.5). Both are statements about probability. `H-NORMAL` is bradcush's premise (entries e6dcb600 and 1aa56884), stated here with the allowance `delta = 0.003` and supported by organizer-run normality tests, the recipe of gta6rp's entries (b772cb8c at this round count); the test program `experiments/exp_euclid.py` is our own (10.5.1). The machine (256 field registers of 256 bits plus 131 integer address registers; every load, store and spill counted) is stated as a restriction in claim.json, as the accepted entries `89b451ff` and `fb176310` state theirs, not as a heuristic (4.2). The costs are the declared cost model of this entry: the charging rules of section 4.2 with that register file and the base-plus-index addressing of the stage-C column kernels, stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation. Everything else is proved or counted here: the line construction, the degree of `F`, the odd-part reduction, the collision criterion (sections 2, 3, 5), the success bound (section 9.2), the stage-C zero-test bound (9.2(b)), the isolation lemma (section 9.4), the uniformity of the centre, the cap rules and every operation count (sections 4, 6, 7).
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

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 (partial), 60, 61, 62, 63 (full) put seventeen S-box layers on top of an affine map, and the digest
is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^17 = D = 762,939,453,125`. The leading coefficient is obtained by
propagating leading coefficients through the seventeen layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used:
`f_D(0) = 0x08ed8092476cf7d4d7b8f8667edfd801d9fe1fa5177e266e56c5cfc461a03440`
(computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau`
against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`),
hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 381,469,726,562`, `g_c` has degree exactly `m` and
leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`,
`W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The roots that are useful are the roots in `F_p` with
`S^((p-1)/2) = 1`: they are the roots of `G = gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p` and are of no use; `S = 0` gives `s = 0` and is not a root of `S^((p-1)/2) - 1`).
`G` divides `S^((p-1)/2) - 1`, which is squarefree, so `G` is a product of `deg G` distinct linear factors over `F_p`.

Construction of `g_c` by evaluation. At this r no transform of `H >= m + 1` points exists: `p - 1 = 2^32 * 3 * q` has roots of unity of order `3 * 2^a` for `a <= 32` only, and `m + 1 = 381,469,726,563 > 3 * 2^32`. Let `B = 3 * 2^31 = 6,442,450,944`, `zeta` a primitive `2B`-th root of unity (`2B = 3 * 2^32` divides `p - 1`) and `omega = zeta^2`, a primitive `B`-th root. Let `kappa = ceil((m + 1) / B) = 60`, `v_k = 2^k` and `u_k = v_k^2 = 4^k` for `k < kappa`, and `z = 4^B`; the `kappa` numbers `n_k = u_k^B = z^k` form a geometric progression and are pairwise distinct, because the order of `z` exceeds `kappa` (`z^d != 1` for every divisor `d` of `p - 1` up to `2 * 10^8`, and `kappa < 2 * 10^8`). The evaluation points are `s_{k,i} = v_k zeta^i` for `k < kappa`, `i < B`, so that `S_{k,i} = s_{k,i}^2 = u_k omega^i`, and `g_c(S_{k,i}) = (F(c + s_{k,i}) - F(c - s_{k,i})) / (2 s_{k,i})`. Write `g_c(x) = sum_{t < kappa} x^{tB} h_t(x)` with `deg h_t < B`. For `y = omega^i` we have `y^B = 1`, hence `g_c(u_k y) = w_k(y)` with `w_k(y) = sum_t n_k^t h_t(u_k y)`, a polynomial of degree `< B`. One inverse transform of size `B` of the values `(g_c(S_{k,i}))_i` returns the coefficients `w_k[j] = u_k^j sum_t n_k^t h_t[j]`. After multiplication by `u_k^{-j}`, for every `j < B` the numbers `W_k[j] = sum_t n_k^t h_t[j]` (`k < kappa`) are the values of the polynomial `h^(j)(X) = sum_t h_t[j] X^t` at the nodes `z^k`, and its coefficients `h_t[j] = g_c[j + tB]` are recovered from them by two correlations of length `kappa` (Lagrange interpolation at geometric nodes, the chirp-z form). Let `M(X) = prod_k (X - z^k) = sum_i mu_i X^i`; the q-binomial theorem gives `mu_{kappa-j} = (-1)^j z^{j(j-1)/2} [kappa choose j]_z`, and `M'(z^k) = z^{k(k-1)/2 + k(kappa-1-k)} prod_{j <= k} (z^j - 1) prod_{j <= kappa-1-k} (1 - z^j)`. With `a_k = W_k[j] / M'(z^k)` and `A(i) = sum_k a_k z^{ki}` (`i < kappa`) we have `h_t[j] = sum_{i > t} mu_i A(i - t - 1)`. Since `z^{ki} = z^{C(k+i,2) - C(k,2) - C(i,2)}` with `C(n,2) = n(n-1)/2`, `A(i) z^{C(i,2)}` is the correlation of the sequence `a_k z^{-C(k,2)}` with the chirp `z^{C(n,2)}` (first correlation), and `h_t[j]` is the correlation of `A` with `(mu_1, ..., mu_kappa)` (second correlation). Each correlation is one cyclic convolution of length `S = 128` (the smallest `2^a` or `3 * 2^a` that is at least `2 kappa - 1`), done with the transform of length `S` (forward, pointwise product, inverse); the transforms of the fixed sequences (the chirp and `mu`) and the constants `mu_i`, `1/M'(z^k)`, `z^{-C(k,2)}` are computed once per trial and shared by the `B` positions `j`. The `2 kappa B = 773,094,113,280` evaluations of `F` are each one execution of the line program `L` of Appendix L (mpjunior92 `6c2d1ec9`), `135 + 12 * 11 = 267` operations, at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial; Appendix L.3). The loop of Appendix B (yukonautominer entry) visits the positions of the `kappa` transform inputs in storage order and takes `s` and `1/(2s)` from digit-factored root tables and the coset factors `v_k = 2^k`, `w_k = 1/v_k`: per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls 4, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 20 operations beside the two evaluations; the cosets, rows, outer levels and tables are itemised in Appendix B (this replaces the loop of `5b44b76b`, which formed `s_{k,i}`, `1/s_{k,i}` by recurrences and the position by the bit-reversed index function, 252 per point). The solve (per `j`: two correlations, each two transforms of length `S` with `S/2 log2` butterflies at the charge of the model's own pass cost and `10 S` operations for the pointwise product and the scalings, and `14 kappa` operations for the chirp scalings, the division by `M'`, the loads and the stores) and its once-per-trial constants (`kappa` times two inversions, 40 operations per index, four transforms of length `S` and `10 S` operations) are charged on top.

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                                  [the test t <= K is made at the start of every trial; no other exit except success]
  A  c := a uniform element of F_p from one fresh random word (section 4.1.1)
  B  g := monic g_c, by section 3 (773,094,113,280 executions of L, Appendix L, in the point loop of Appendix B, + 60 inverse NTTs of size 6,442,450,944 + the geometric solve of the 60 cosets (two correlations of length 128 per position) + the test that the leading coefficient is nonzero + normalisation by the leading coefficient)
  C  g := g^(31) (31 Graeffe steps in the value domain, Appendix G); R := S^((p-1)/2^32) mod g   (left-to-right square-and-multiply, base S; value domain, section 4.6: from S^v, v = 2^35; 187 squaring steps, 45 of them also multiply by S, pointwise)
  D  G := gcd(g, R - 1) (monic)       (half-gcd with NTT products, section 4.4)
  E  if deg G = 0 or deg G > DMAX: the trial ends, next t.   Otherwise isolate a root y of G (section 4.1.2).  If none is isolated within Z rounds: the trial ends, next t.
  F  s := the first s = a0 eta^i (a0 = y^u, i < 2^31) with F(c + s) = F(c - s) (the scan, Appendix G.2); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (447 operations each) are equal and the pairs differ -> go to H; otherwise the trial ends, next t
H  output: the two pairs (and the digest and the centre) are converted to canonical form and encoded as 64 hexadecimal digits each.
   If t > K was reached the algorithm fails (the failure event, probability bounded in section 9).
```
The exponent `(p-1)/2` has bit length 254 and Hamming weight 46. Binary powering therefore performs 253 modular squarings and 45 multiplications by `S`; the 40 bits after the leading one are zero, so the algorithm starts from the monomial `S^v` with `v = 2^35` (a multiple of h below m, 4.6, `VSHIFT = 3`; 35 + 218 = 253), and the loop of stage C has 218 steps, of which 45 also multiply by `S` (pointwise). With the Graeffe prefix (Appendix G) the exponent is `(p-1)/2^32`: bit length 223, Hamming weight 46 (the 31 bits removed are zero), the same start `S^v`, and the loop has `222 - 35 = 187` steps, of which 45 also multiply by `S`.

Stopping rule. The loop bound `K = 1` is a constant of the algorithm: one centre is tried. A trial is run to its end, or to an ABORT of stage D on an abnormal remainder sequence (6.3) or of stage C on a zero of g on O1 (4.6 step 5), which then resets the allocator and draws the next centre; the claim charges every trial at its maximum (stages E to G at their worst case, section 6), so a trial that fails early is paid for at the full-trial price, never less. Stage E is entered only when `1 <= deg G <= DMAX`, and at most `Z` rounds are made in it. The algorithm has no other loop whose length depends on data: the loops of stages B to D have lengths fixed by `m` and the exponent (sections 4.3, 4.4), the powering has a fixed number of steps, and the half-gcd has a fixed recursion: 32 levels of recursion in `hgcd` (the parameter `k` starts at `floor((n+1)/2) = 190,734,863,281` and is halved, rounded up, until it is at most 96) and at most 32 repetitions of the outer loop of the Euclid driver (each repetition removes more than half of the degree, from 381,469,726,562 to at most 192). Hence, with stage D charged for the normal remainder sequence and every other sequence ending its trial after a prefix of that work (section 6.3), the number of executed operations is at most `N_max` for every coin sequence and every target value, the algorithm cannot stop early except by success, by an ABORT of a trial (the next centre is then drawn), or by failure after `K` trials, and nothing in the claim depends on a run being lucky.

#### 4.1.1 Coins

The only randomness of the algorithm is the cost model's random-word primitive (fresh independent algorithmic coins): an independent uniform 256-bit word, each use returning a fresh word, uniform on `0..2^256-1` and independent of everything else, and costing one operation. **Probability space:** every probability of section 9 is over these words. A draw is one fresh word `y`; the draw is `x = y mod p`, computed by at most three steps `if y >= p then y := y - p` (`y < 2^256 < 4p`, so three steps bring `y` below `p`). Write `2^256 = 3p + s0` with `0 < s0 < p`: the residues below `s0` have exactly four preimages below `2^256` and the other `S3 = p - s0 = 4p - 2^256` residues have exactly three, so `P[x = z] = 4/2^256` or `3/2^256` for every residue `z`, every residue has probability at least `3/2^256`, and all but `S3` residues have probability `4/2^256`. The draw is within statistical distance `S3 (1/p - 3/2^256) = 1.574e-39 (2^-128.90) < 2^-128` of uniform on `F_p`. A draw costs 31 operations: for the word one random-word operation, one load, one store into the cell `y` and three control operations (two addresses, the increment of the word index), 6 in all; for the reduction three steps each of a comparison, a conditional branch and a field subtraction (9 operations), with the loop control of 3 per iteration and 2 on exit (11); one Montgomery conversion of `x` (1); the entry of the call (2) and the address of `y` (2). Draws are made once per trial for the centre and once per isolation round for the shift: at most `K (1 + Z) = 65` draws, `65` words. No word is used twice, and the number of words used before a draw depends only on earlier words, so each draw is independent of the earlier course of the algorithm.

#### 4.1.2 Stage E: isolating a root of G

`G` is monic, squarefree, and a product of `d = deg G` distinct linear factors over `F_p` with `1 <= d <= DMAX` (it divides `S^((p-1)/2^32) - 1`, which is squarefree). The roots `r` of `G` are the `y = S^(2^31)` of the usable `S` (Appendix G.1, lemma). While `deg G >= 2`, and for at most `Z` rounds (`ZCAP`): draw `a` (a draw as in 4.1.1; if it is 0, `a := 1`, since the Taylor shift uses `1/a`; the zero test is 5 operations and the replacement 2, charged in every round), replace `G` by `G(Z - a)` (a Taylor shift; its roots are `r + a`) and add `a` to a running shift, compute `X_a = Z^((p-1)/2) mod G` by schoolbook square-and-multiply, `G_+ = gcd(G, X_a - 1)` and `G_- = gcd(G, X_a + 1)` by classical Euclid. Then `G = G_+ G_- Z^e0` with `e0` = 1 if `G(0) = 0` and 0 otherwise. Keep, as the new `G`, the one of `G_+`, `G_-` of smaller nonzero degree (ties: `G_+`) if at least one is nonconstant; if both are constant then `G = Z` (the root is 0). When `deg G = 1` the loop ends and the root of the original `G` is `-G_0` minus the running shift. If `deg G >= 2` remains after `Z` rounds the trial fails (it ends, next `t`). Each round is charged at the cost of its operations at degree `deg G <= DMAX` (section 6). The lemma of section 9.4 bounds the probability that `deg G >= 2` remains after `Z` rounds.

### 4.2 Machine model and charging rules

Every operation of the algorithm is counted where it executes; none is estimated.
* canonical `F_p` addition, subtraction, negation (one subtraction), doubling (one addition), multiplication and squaring: 1 each; inversion and exponentiation are expanded (`a^(p-2)`: 254 squarings and 76 multiplications, 330 operations; `x^e`; `x^((p-1)/2)` on a single element: counted exactly).
* load or store of a 256-bit element of an array: 1 each, and each such access is charged together with one address-formation operation (one control operation). Exception, the column kernels `ob4`, `ob8`, `ob16`, `ob32`, `ob64`, `ob128`, `ob4m` and the two boundary passes of stage C (4.6): an element of the call's block at the position `j` is addressed as row base plus position offset, the base-plus-index addressing of the load or store itself; the `2^k` row bases are formed once per call (2 operations each, in the call charge) and held in integer registers, and the position offset advances with the index update of the loop step, so each data load or store of these kernels is 1 operation. Their twiddle loads keep the address operation. Everywhere else, stage D included, the address operation is charged as above.
* every loop: `3n + 2` control operations for `n` iterations (the index update, the bound comparison and the conditional branch of each iteration, and one comparison and branch when the loop is left). Loops over the elements of an array written eight elements per pass (the pointwise, copy, fold and subtraction loops of the powering and of the products) are charged 3 per pass of eight, 1 for the bound, 2 when the main loop is left, and 3 per iteration for the remaining 0 to 7 elements.
* every other executed index or control operation, one each: shift, mask, or, addition, subtraction, comparison, conditional branch, assignment of a register, and the selection of an element of the register block (16 data words) by a computed index. Data-dependent tests are charged per executed test.
* index arithmetic uses only shifts, additions, subtractions, comparisons and branches (the benchmark's primitive list has no integer multiplication, division or modulo): a multiplication by a power of two is a shift, by 3 or 5 a shift and an addition, and a product of an index and a stride is a running sum; each is charged as a control operation where it occurs.
* transforms: a transform of size `3 * 2^a` is a twiddle-free radix-3 stage (8 operations per leaf) followed by three rows of radix-2 passes of at most seven layers (the `L` layers of a run of block-form passes on a row of `2^a` points are cut into passes of at most seven layers by the split of least charge: of all sequences `k_1, ..., k_r` with `k_i <= 7` and sum `L`, pass `i` starting at layer `l = k_1 + ... + k_(i-1)`, the one with the least sum over its passes of `2 (2^(a-k) blk(k) + 2^l grp(k) + 9k + 2 - (2^k - 1) 2^(a-k-l) + 3) + 35`, the forward and inverse charges of a pass of this bullet with its group-0 variant, `blk(k) = 2^(k+1) + 3k 2^(k-1) + 3` per block and `grp(k)` per group; a dynamic program over the layer boundaries, a constant of the algorithm for each `(a, L)`, the inverse run using the same split in reverse). A pass of `k` layers works on blocks of `2^k <= 128` points in the block form of our r = 3 entries `ef123c2b` and `253629b9` (credited): per block its `2^k` loads and `2^k` stores (1 each: a block element is addressed as the table base plus its index, the base-plus-index addressing of the load or store itself, as for `ob4` to `ob128` above; one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), `k 2^(k-1)` butterflies of three field operations each (two in group 0 where the twiddle is 1, below) and 3 of control (the block loop of a group is written four blocks per pass: per block 2 operations that form its addresses and per pass of four blocks 3 of loop control, `2 + 3/4 <= 3`; a group of one or two blocks runs them in line, with no loop); per group its `2^k - 1` twiddles are formed once and held in registers for every block of the group (`k = 4`: two loads of the group root with their address operations, one multiplication, three squarings and eleven multiplications by register constants, and 5 of control, 24; `k <= 3`: 16, which covers the two loads, at most six products and 5 of control; `k = 5, 6, 7`: its `2^k - 1` twiddles loaded from the twiddle table, 1 each (base plus index), with 9 operations of address formation and control, `2^k + 8`: 40, 72, 136); per pass `9k + 19` (forward) or `9k + 20` (inverse) for its set-up and loop exits. Group 0 of a pass (its `2^(a-k-l0)` blocks for a pass of `k` layers from layer `l0` of a row of `2^a` points) runs a variant of the block body without the multiplications by its twiddle 1: in the pass layer with `2^j` distinct group twiddles (`j = 0..k-1`) the twiddle of group 0 is 1 on `2^(k-1-j)` of the `2^(k-1)` butterflies of a block, `2^k - 1` per block, each its addition and subtraction, 2 operations (the convention of 1aa56884); the variant adds 3 control operations per pass. The register file is the machine restriction of claim.json: one register file of 387 words, 256 field registers of 256 bits plus 131 integer (address) registers (as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits), counted in the memory (7(d)) (the passes above use at most 256: up to 128 data words, the 127 twiddles of the group and the butterfly temporary, and for `k = 4` the 16 data words, the 15 twiddles, the 11 constants of the twiddle formation and the temporary; the column passes `ob128` of stage C use 256: 128 data words, 127 twiddles and the butterfly temporary, and `ob32` of stage D 64; every other value is charged as a load or store), and the 131 integer registers of the file for a call (at most 128 row bases, the twiddle address, the position offset and the loop bound). Stage C (4.6) and the outer transforms of stage D (4.4.1, item 6) use column kernels: a column pass of `k` radix-2 layers (`k <= 7` in stage C, `k <= 5` in stage D) runs over `2^k` rows at `cnt` positions and keeps its `2^k - 1` twiddles in registers for the whole position loop (`ob128`: 128 data words, 127 twiddles and the butterfly temporary, the 256 words; `ob64`: 64 + 63 + 1; `ob32`: 32 + 31 + 1; `ob16`: 16 + 15 + 1; `ob8`: 8 + 7 + 1, 16 words; `ob4`: 4 + 3 + 1). Per position it loads `2^k` elements, makes `k 2^(k-1)` butterflies at 3 operations each (also where the twiddle is 1) and stores `2^k` elements, plus the loop step, 3 in stage D and 2 in stage C: the position loop of every stage-C column pass (the kernels below, `ob4m` and the two boundary passes of 4.6) is written four positions per pass, per position 1 for the advance of the position offset and per pass of four positions 3 of loop control (index update, bound comparison, branch), `1 + 3/4 <= 2`; the 0 to 3 remaining positions run in line; each load or store is 2 with its address operation in stage D and 1 in stage C (base-plus-index, above). Charges: stage C `ob128` `269 + 1602 cnt`, `ob64` `139 + 706 cnt` (per call their 127 or 63 twiddles loaded at 2 each with the address operation, 3 of control and 2 per layer after the first: `269 = 254 + 3 + 12`, `139 = 126 + 3 + 10`; per position `1602 = 256 + 1344 + 2`, `706 = 128 + 576 + 2`), `ob32` `73 + 306 cnt`, `ob16` `39 + 130 cnt`, `ob8` `21 + 54 cnt`, `ob4` `11 + 22 cnt` (a run of `L` layers is cut into passes of at most seven layers by the split of least charge, a dynamic program over the layer boundaries on the charges above at the run's row count and positions, a constant of the algorithm for each run); stage D, with the block addresses of the call, `ob32` `74 + 371 cnt`, `ob16` `42 + 163 cnt`, `ob8` `26 + 71 cnt`, `ob4` `18 + 31 cnt`, `ob2` `14 + 14 cnt`, `ob3` `16 + 23 cnt` (the register-blocked outer kernels of bradcush 1aa56884, credited, extended to five layers; a run of `L` layers is one pass of `L mod 5` layers and `floor(L/5)` `ob32` passes). The 256-bit constants of the radix-3 stage are loaded at every use.
* random words: the cost model's random-word primitive (an independent uniform 256-bit word) is one operation per word. The word of a draw is also loaded, stored into the cell `y` of the draw and addressed (one load, one store and three control operations), 6. A draw is that word (6), the reduction modulo `p` (three steps each of a comparison, a conditional branch and a field subtraction, 9, with the loop control of three iterations, 11), the conversion of the result to the internal representation (1), the entry (2) and the address of `y` (2): 31 operations. The shift of an isolation round is also tested for zero (5 operations) and, if zero, replaced by 1 (2 operations).
* the bit loops of inversion and exponentiation executed outside stages with a per-operation rule: 2,310 control operations per inversion.
* small-degree work in the line setup, the schoolbook `Z^((p-1)/2)` for `d <= 40` and the verification is charged generously: on top of every arithmetic operation 2 loads, 1 store and 6 control operations.
* the line evaluations of stage B: each one execution of the program `L` of Appendix L, `267` operations on registers (Appendix L.3). The two reference hashes of stage G are charged as in row G. Nothing is charged as a unit.
* Montgomery conversions: every conversion of an integer to or from the internal representation (for example the word converted in a draw, the exponent in the Taylor shift, the constants of the twiddle setup, the inputs of the two reference hashes and the six conversions of the output in stage H) is one Montgomery multiplication and is charged as one field multiplication. The constants of the permutation are stored in Montgomery form and need no conversion.
* output (stages H and I): in stage H the answer (two pairs, the digest and the centre) is converted out of the Montgomery representation (6 multiplications) and encoded as 64 hexadecimal digits each at 12 operations per digit and 5 per call. Stage I charges everything after the last step of the algorithm: the formatting of the report, 400 operations per byte of a buffer of 8,192 bytes (a decimal digit costs at most 44 operations, a copied byte at most 10, a conversion at most 150), 20,000 operations of report loops, 100 for the entry and the length check, one write system call at `10000 + 8 * 8,192` and one exit system call at 10,000 (a system call is 10,000 operations plus 8 per byte copied), and the bookkeeping of the stage (2 * 1,000).
* allocation: every array is taken from one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes (`need` bytes), and `need` decides the allocator. A block of more than 2^28 = 268,435,456 bytes comes from the pool, one region with two ends: its blocks follow each other in address order, each with a header (size, size of the previous block, in-use flag), no two free blocks are adjacent, and the unused middle between the two ends is one free block. Each allocation statement of the program uses one end of the pool, a constant of the statement: the statements (`g` of stage A, the block array of stage B, `MU` and `Y`, the work arrays of the Newton products, of a squaring step (in a chunked product of a squaring step, all its arrays except the accumulators of the square `R^2`, which use the low end) and of a shift, and the results inside the half-gcd: the quotient and remainder of a node and of the outer loop, the outputs of apply_inv, of the matrix products and of mul_add_q2, every allocation of the lean stage D (`ld_new`, all sites `# pool:H`, including the working arrays of its block products), and the reversed `g` and the operand rev(X^v P1) of stage C step 1 (4.6)) use the high end, every other statement the low end, except that the copies of the remainders returned by a node that applies its second matrix (4.4, step (6)) are taken from the low end. A low request walks the blocks upward from the bottom of the pool, a high request downward from the top (the two sizes in the header give both neighbours, so the two walks are the same code mirrored); it takes the first free block with at least `need` bytes (the unused middle is the last block of either walk) and cuts the block from the side nearest its own end, and the rest stays a free block when it is at least 128 bytes (else it belongs to the block); a free merges the block with a free neighbour on either side, the unused middle included, the same code for both ends. Since no two free blocks are adjacent and a walk ends at the middle, a walk examines at most 2 P + 1 blocks, P the live blocks on its side of the pool, and one block examined is 13 operations (two comparisons with branches, two loads, the advance). A block of at most 2^28 bytes comes from the slab classes: the class `j` is the least `j >= 7` with `2^j >= need`, a slot is `2^j` bytes; a request takes the first slot of the free list of its class, else a new slot from the end of the slab area, and writes the class and the in-use flag into the header; a free puts the slot on the free list of its class. The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows: a request of the pool 97 operations besides the walk (the statement that calls the allocator, the set-up, the split, the header stores, and a flat 64 for the statistics) and 13 per block examined, a request of a slab class at most `126` (the statement that calls the allocator, the class `j` by a binary search over 7..63 in 6 steps of 6 operations, the pop or the bump, the two header stores, and a flat 64 for the statistics), a free 81 for a slab block and at most 105 for a pool block (a free tests the size of the block to choose the allocator, in place of the test for a null pointer, which the program never needs). Every allocation of the walk is charged `1 + 120 + 13 (2 L + 1)` with L the live blocks at that point, which covers the pool (P <= L, the 97 operations and 13 per block examined) and the slab path (at most `126 <= 1 + 120 + 13` operations), and every free 105 (550 per allocation and 105 per free at 16 live blocks in stage E). The memory of both allocators is the arena of section 7.
* trial loop: the test of the trial counter, its increment and the bookkeeping of the trial, at most 12 operations per trial, are `TRIAL_EXTRA` = 12 in the ledger; the loop test and update of stage A are 5.
* the offline derivation of the constants is charged in section 6.2.

### 4.3 Stage C: the powering schedule (cyclic form, below the block length; block mode in 4.5)

In this entry stage C runs in the value domain (section 4.6). This section and 4.5 define the transforms, the products and the Newton reciprocal that 4.6 uses for its set-up.

For the exponent `E` (here `(p-1)/2`), `m` the degree of the modulus, `N = 3 * 2^a >= 2m - 1` and `N' = 3 * 2^b >= m + 1`. A transform of size `3 * 2^a` is a twiddle-free radix-3 stage (Good-Thomas; each radix-3 leaf costs 8 operations) followed by three independent
rows of radix-2 transforms of length `2^a`, run as passes of at most seven layers (blocks of at most 128 data words in registers, in the block form of section 4.2). The state is `s = a / N` so no scaling is needed in the loop.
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
Otherwise, `k1 = 2^(b-1) - 1`, `b` the bit length of `k` (the aligned split of 4.4.1 item 7; `k1 = ceil(k/2)` in the top node of 4.4.1 item 5) (`k1 = floor(n/2)` if `2 k1 > n`), `s = n - 2 k1`: (1) `R1 = hgcd(a quo x^s, b quo x^s, k1)` (the top parts, matrix wanted); (2) `(c, d) = R1^{-1} (a, b)` by NTT products (`apply_inv`): `c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `s = (-1)^h`, evaluated cyclically on `3 * 2^j` points (the high coefficients of `c` and `d` cancel, so the cyclic result is exact); the Good-Thomas rows are processed one at a time, and in each row `a` and `b` and each of the four matrix entries are transformed once (six forward transforms of a row) and the two output rows are inverse transformed (`conv_bilin_otf`), the sign of each output being absorbed in the scale factor `1/N`; (3) if `d = 0` or the next quotient degree `deg c - deg d` exceeds `k - d_1`
(`d_1 = deg R1`) return `R1` and `(c, d)`; (4) divide `c = q d + e` (`divrem_any`); (5) `k3 = k - d_1 - deg q`, `s3 = deg d - 2 k3`; if `s3 > 0`, `R2 = hgcd(d quo x^s3, e quo x^s3, k3)` (the top `2 k3 + 1` coefficients of `d` and the coefficients of `e` of the same degrees, read in place, matrix wanted), otherwise the call runs on `(d, e)`; this is the same top-coefficient lemma that step (1) uses (the quotients of a pair whose degrees sum to at most `k3`, and the stopping test, depend only on those coefficients; von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the same truncation as bradcush 1aa56884, its lemma 4.4), and 1aa56884 (its Appendix G.3) runs the node with and without it against plain Euclid; (6) only if the caller wants the pair, `(c', d') = R2^{-1} (d, e)` by `apply_inv`, each moved into an array of its own length; return `R1 Q R2` (matrix products by NTT, only if the matrix is wanted; the product of the two 2 x 2 matrices transforms each of the eight entries once per row, with the right-factor entries of one column pair held and the left-factor entries streamed, and inverse transforms the four outputs, `conv_bilin_otf` again).
The outer function `poly_gcd_own` repeats, while `deg b > 0` and `n = deg a > 192`: `(c, d) = hgcd(a, b, floor((n+1)/2))`, one division `c = q d + e` and `(a, b) := (d, e)`; at or below 192 it runs classical Euclid; at the end it scales the last nonzero remainder to be monic (one inversion, `deg + 1` multiplications). With `H-NORMAL` (9.5) stage D runs the normal-sequence procedure of bradcush (entry e6dcb600): every division tests that its quotient has degree 1 and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter ; a zero remainder met inside hgcd or in the division of the outer loop also ends the trial (ABORT); on any other case the trial ends (ABORT) and the next centre is drawn (section 6.3).

**Division.** `divrem_any(a, b)`, `la - lb + 1` quotient coefficients `kq`: if `kq <= 64` or `lb <= 64` schoolbook (`poly_divrem_naive`); otherwise (`divrem_fast`) the reversed Newton identity: `q_rev = (a_rev * inv(b_rev mod x^kq)) mod x^kq`, `q = reverse(q_rev)`, `r = a - q b` (low `lb - 1` coefficients), with
the reciprocal by Newton iteration `g_{2t} = g_t - x^t (g_t * mid(f g_t))` and all products by `poly_mul`.

#### 4.4.1 The lean stage D (this entry; the stage D of bradcush 1aa56884, its section 4.4 and lemmas 4.4 and 4.8, credited)

This entry runs the half-gcd above with six changes from 1aa56884 a seventh from bradcush 4bcabff8 (item 7) and an eighth from 0xplemonade ff21bd28 (item 8; all credited in the dependencies and the note), charged by this model's rules of 4.2 and 4.5. They change where arrays live and which coefficients are formed, never a quotient: every quotient used is a quotient of the whole pair (lemma 4.4 above, and lemma 4.8 below).

1. *The base case in place.* For `k <= 96` the two remainders are two arrays and a division step with a quotient of two coefficients is one pass `r_k = a_k - q0 b_k - q1 b_(k-1)` written over the array of `a`; the roles of the two arrays swap. The four matrix entries are four arrays of `k + 2` elements allocated once, and `R := R Q` writes `r11 q + r12` over `r12`. No array is allocated or freed inside the loop.
2. *Matrix-only calls.* A call returns the reduced pair only when its caller wants it: the calls of the Euclid driver `poly_gcd_own` and, inside them, the second calls with `s3 <= 0`. Every call inside a first call, and every truncated second call, returns its matrix only.
3. *Windows.* In a node that wants its matrix only and has `s3 > 0`, the block products of `apply_inv` (or the plan of item 8) form only the top window of `c` and `d`: the coefficients of degree at least `s3 - 1` (lemma 4.8 (a)). Such a node tests that the coefficients of `c` and `d` at their normal leading degrees `la - h - 1` and `la - h - 2` are nonzero (2 tests, charged) and ABORTs otherwise, so it never reports a shorter remainder from a window.
4. *The two tests and the ABORT.* At every division the quotient test (the quotient has degree 1) and after every recursive call and every call of `poly_gcd_own` the return test (the call returned exactly its parameter as degree count; a zero remainder inside hgcd or in the outer-loop division also ABORTs), 2 operations each, charged wherever they execute. If a test fails the trial ABORTs: the allocator is reset to its state after initialisation (`1,000` operations, charged in section 6) and the next centre is drawn. On the normal remainder sequence neither test fails (6.3), so every division of stage D is the one-pass division by a quotient of two coefficients and the Newton division is never run.
5. *The top node in pieces.* Stage C leaves `g` and `R` in two pieces each, the coefficients `[0, cut)` and `[cut, l)` with `cut = 287,762,808,832`. The first call of `poly_gcd_own` frees the high pieces of `g` and `R` right after its own `apply_inv`; the pair `(c, d)` is then formed from the low pieces only (`c` first, by the block products of 4.5 with the window `[0, lc)`, `lc = m + 1 - k1`; then `r22` and `r12` are freed; then `d`; then `r11`, `r21` and the low pieces are freed). The pair `(d, e)` of the second call is written as two pieces at `cut2 = deg d + 1 - k3` and handled the same way.
6. *Block products of stage D.* Each product of apply_inv (unless the apply runs a plan of item 8), of the top node and of mat_mul uses the cheapest of the single transform, scheme (a) at block length 2^31 (one row of passes of 2^32 points) and scheme (c) at the block length 2^b of least charge (b = 6..31, transforms of 2^(b+1) points), with the memory cap of weijiekoh a78f526e (credited): the working arrays of one block product are at most `n1 / 2 = 191,126,044,672` elements, so of the two block schemes the cheaper one whose working arrays fit is used, and if neither fits the one with the smaller working set; the cap is a constant of the algorithm. The number of chunks is the least power of two that brings a chunk form to at most `m // 16` elements. The outputs are allocated first at their true lengths, the chunks accumulate into them, the working arrays follow and are freed at the end, and the operands are freed after the last chunk. This replaces, for stage D, the Blocks, Choice, stage-D and Scaling bullets of 4.5. There is no placement pass in stage D: each output of a scheme (c) product is untwisted straight into its window with the scaled weight `sign / (NB n2) * w^(-e)` (the sign of the output, the factor `1/NB` of the unnormalised inverse transform and `1/n2` of the outer transform applied here), charged 15 operations per product (the scale and the weight base), 7 per untwist call (load the table entry, load the scale, multiply, store) and the chunk and outer-point loops; at r = 11 this is 1,641,427,901,685 operations per trial (64 scheme (c) products, 190,439,920,492 untwist calls), included in row D. The outer transforms of scheme (c) use the column kernels of 4.2 (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` across the outer points, `ob3` for the radix-3 stage), and the assembly of a chunk, the untwist into the window and the fold of an outer point into the row of its chunk are loops of eight elements per pass (4.2): the assembly 4 per element written (5 after the first chunk, where the twist is applied), 7 (8) per element added, 2 per element zeroed and 10 per row; the untwist 5 per element in the first chunk and 8 in the others, 13 per piece; the row fold 8 per element and 4 per row (the conventions of 1aa56884 for these four primitives, credited). The kernels `ocp`, `oax` and `ozf` of 4.5 are not used in stage D. The choice between the single transform and the block products counts every charge of each path, including the allocations and frees the block path adds.
7. *Inversion-free first children (bradcush `4bcabff8`, with the transform reuse of `b30de9bf`; read as text only, ported and charged in this cost model as in our r = 3 entry `bcf8e01c`).* In a node of budget `k` whose first call (step (1) of 4.4) has budget `k1` with `63 <= k1 < 2^31`, the first call is the inversion-free half-gcd on three rows of budget `h1 = 2^j - 1`, the largest with `2^j - 1 <= k1` (`6 <= j <= 31` at r = 11), on the top `2 h1 + 1` coefficients of `a` and the coefficients of `b` of the same degrees (the top-coefficient lemma of 4.4); the node then runs steps (2) to (6) with `d_1 = h1`, so step (5) gives the second call the budget `k3 = k - h1 - 1` and the node still removes exactly `k` (its return test is unchanged). *Aligned split (akki-rock05 `4cb15141`, its 4.4.3 items 1 and 2, read as text and charged in this cost model).* Every node of budget `k < 2^54` except the top node of item 5 (at r = 11 every budget is below `2^38`; the top node has `k = 190,734,863,281`) gives its first call the budget `k1 = 2^(b-1) - 1`, `b` the bit length of `k`, in place of `ceil(k/2)` (`k1 = floor(n/2)` if `2 k1 > n`, as before). The top-coefficient lemma of 4.4 holds for every `k1 < k`: the quotients of the first call are fixed by the top `2 k1 + 1` coefficients of the pair, and the second call continues the same sequence (von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the split point is free), so no quotient, test or result changes. A budget `2^j - 1` then splits into `2^(j-1) - 1`, one division and `2^(j-1) - 1`. A second call (step (5)) of budget `k3 = 2^j - 1` with `63 <= k3 < 2^31` is the same inversion-free node of budget `k3`, on the top `2 k3 + 1` coefficients of `d` and the coefficients of `e` of the same degrees; it removes exactly `k3`, so the node still removes exactly `k`; every other second call runs the half-gcd of 4.4. The inversion-free node keeps matrices and remainders up to nonzero scalars with pseudo-division (`b^2 a = Q b + e`, `b^2` the square of the leading coefficient, `Q` of degree 1 on the normal sequence), so no field inversion runs inside it: its matrix `M` satisfies `M (r_h1, r_(h1+1))^T = lambda (a, b)^T` for one nonzero scalar `lambda`, so `adj(M) (a, b)` in step (2) is `(c, d)` times one nonzero scalar; every later quotient and every degree is that of the normal sequence, each later pair is the true pair times one nonzero scalar, and the gcd is made monic at the end. A node of budget `2^j - 1` makes two child calls of budget `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1) <= 2^30`), each a power-of-two transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the top window; then the pseudo-division and the product `M = M1 [[Q, 1], [b^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and the scale of a step is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; the row `Y - 1` values of each child's matrix are returned by the child, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist roots of order `2n` and `4n` (`4n <= 2^32`, which divides `p - 1`) come from the squaring chain of the running twiddle factors of the row transform (4.2); the scales `1/2^a` (`a <= 31`) are a table of 31 words (an array of 32 elements, taken from the allocator of 4.2) built at the entry of stage D and freed at its end (`1/2 = (p + 1)/2` an immediate, 30 multiplications, 31 stores and their loop). The base case (budget 31) runs two remainder steps per pass over its window. Every pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its budget (2 operations each), with the ABORT of item 4. The node returns its matrix in coefficient form, four arrays of `2^j + 1` elements that the parent uses as `R1` in steps (2) and (6); its working arrays live in one bump arena (an allocation or release is 10 operations) of `pdmem(j)` words, allocated by the allocator of 4.2 before the call and freed after it. The node's two loops. Fold: the four chunks of each of `a` (`4n` coefficients) and `b` (`4n - 1`) are read once and the three rows are formed in one loop, position by position: `a_0 + a_2` and `a_1 + a_3` (2), their sum and difference for the rows `Y - 1` and `Y + 1` (2), and `(a_0 - a_2) + i (a_1 - a_3)` for the row `Y - i` (4, with the multiplication by `i`): eight field operations, four loads and three stores each with its address operation, 22 per position, and `2 + for8(n)` for the loop of eight positions per pass (4.2); the twist of the rows `Y + 1` and `Y - i` by their running factors is 2 per point and row, and the three forward transforms follow. Two-output pass: on each of the three rows one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`, and on each of the two rows of the product two passes form the two columns of `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, from the four entries of `P` and the column of `M2`; each is the two-output pass of the direct apply of item 8 (i): six loads with their address operations, four multiplications, two additions or subtractions, two stores at the addresses of the loads of the two operands, 20 per point, and `2 + for8(n)` for the loop. The bodies of the two loops, eight positions each (`8 * 22 + 3 = 179` and `8 * 20 + 3 = 163` instructions, 3 of loop control), are counted as code in 7(a). The loops add no array: the fold fills the six row arrays of the apply and a two-output pass writes over its operands, the arrays counted in `pdmem(j)`. 0xplemonade's entry `8b1eb62a` (r = 7), whose note itemizes the node as fused two-output pointwise rows, was read as text and prompted charging the maps as two-output passes, priced here by the direct apply of `ff21bd28`; no number or program is taken from it. Charges, with `lc(l) = 3 l + 2` (loop control), `cp(l) = 4 l + lc(l)`, `fold(n) = 22 n + 2 + for8(n)` (the fold loop), `two(n) = 20 n + 2 + for8(n)` (a two-output pass), `crt(n) = 22 n + lc(n)`, `crt2(n) = 10 n + lc(n)`, `for8(n)` the control of a loop of eight positions per pass (4.2), `F(a)` and `I(a)` the forward and inverse block-form passes of a power-of-two transform of `2^a` points (4.2) plus 10, `a = j - 1`, `n = 2^a`, `row(r) = cp(n) + 2 n [r > 0] + F(a)` and `inv(r) = I(a) + (1 + [r > 0]) n` (`r = 0, 1, 2` the rows `Y - 1`, `Y + 1`, `Y - i`), `S` the rows 1, 2 (all three rows when `j = 6`) and `S'` the rows of `S` below 2: `pd(j) = 184 + 2 pd(j - 1) + 2 fold(n) + 2 sum_r (2 n [r > 0] + F(a)) + 4 sum_(r in S) row(r) + 3 two(n) + 2 sum_r inv(r) + 2 crt(n) + 30 + 13 (2^j - 1) + lc(2^j - 1) + 2 (25 n + lc(n)) + 4 sum_(r in S') row(r) + 4 two(n) + 4 sum_(r = 0, 1) inv(r) + 4 crt2(n)` (the terms in order: the call, the arena buffers, the return tests and the two children; the fold of `a` and `b`, the twists and forward transforms of their three rows; the row transforms of the four entries of `M1` on the rows of `S` (row 0 comes from the child); the three two-output passes; the inverse transforms of `c` and `d` on three rows and the 3-row CRT; the pseudo-division; the entries of `P` on the two rows `Y - 1`, `Y + 1`; the row transforms of the four entries of `M2` on the rows of `S'`; the four two-output passes; the inverse transforms of the four entries of `M` on the two rows and the 2-row CRT); `pd(5)` is the base case, `90` plus, for each pair of steps `s = 0, 2, ..., 28` with `L = 2 (30 - s) + 1`, `76 + 13 L + 9 (L - 2) + lc(L) + 2 (13 (s + 2) + 9 (s + 3) + lc(s + 3)) + 8`, and for the last step `s = 30`, `25 + 13 L + lc(L) + 2 (13 (s + 2) + lc(s + 2)) + 4`: `pd(5) = 26,980`, `pd(6) = 88,297`, `pd(30) = 21,526,508,651,303`, `pd(31) = 45,507,495,255,459`. Memory: `pdmem(5) = 256` and `pdmem(j) = max(pdmem(j - 1) + 16 n, 28 n)`. A call costs 40, the four matrix allocations, `pd(j) + 10` and the allocation and free of its arena; section 11.2 lists the calls by `j`.
8. *Apply plans (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model).* An apply `(c, d) = adj(R1)(a, b)` of steps (2) and (6) of 4.4 (`c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `h = d_1`, `lc = la - h` and `ld = lc - 1` coefficients; in a node of item 3 only the coefficients from `w = s3 - 1` on) runs either the block products of item 6 or one of the two plans below, whichever has the smaller charge, except that a plan is not used where the live peak of its call would be above that of the apply of item 6. The lengths, budgets and windows of every call are fixed on the normal sequence (6.3), so this choice is a constant of the algorithm for each call of the walk: at r = 11, of the 349 distinct apply calls of the walk, 290 run a plan (33 direct, 257 fixed-slot; 256 of them on a window). A plan uses one transform size `N = 3 * 2^e`; both forms are priced at every `e = 2, 3, ...` up to the first with `N >= lc - w + h` (8 control operations and the plan set-up per size), and the cheapest is run; 80 operations of entry, the plan scale `1/N` (plan_invN, as for every transform) and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling by `s/N` of `t` outputs into their array is `8t + 5` (a load, a multiplication, a store and the loop step per coefficient). Both forms first transform the nonzero entries of `R1` into spectra of `N` points; `R1` is freed then when the call consumes it.
(i) Direct whole-pair (no window, `N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`: two loads, the addition, the store, the loop step) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (per point six loads with their address operations, four multiplications, a subtraction and an addition, and the two stores at the addresses of the loads of `A` and `B`: 20; the eight-element loop of 4.2, `2 + for8(N)`); the two inverses form the first `lc` and `ld` coefficients and the scaled outputs are written. Since `deg c, deg d < lc <= N` the cyclic results are exact.
(ii) Fixed-slot (`B = N - h > 0`): the outputs from `w` (`w = 0` without a window) are cut into `nb = ceil((lc - w) / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control). Block `i` covers the outputs `[s, e)`, `s = w + i B`, `e = min(s + B, lc)`: it transforms the windows `[max(0, s - h), e)` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass over the `N` points (charged 24 per point: six loads and two stores with their address operations, four multiplications, a subtraction and an addition, 22; `2 + for8(N)`), inverse transforms both (all `N` outputs; the first block of an apply without a window only its outputs) and writes the scaled outputs `[s, e)` of `c` and `[s, min(e, ld))` of `d`; 20 of control per block. A window of `v <= N` coefficients times an entry of at most `h + 1` coefficients has at most `v + h` coefficients, so the cyclic wrap of length `N` reaches only the positions below `v + h - N`; the outputs of block `i` sit at the positions from `min(s, h)` of its window on, and `v + h - N <= min(s, h)` since `e - s <= B`, so they are exact. The form is used when the first block that reads a full window of `N` coefficients has index at most 8 (the blocks from it to the last but one are charged alike).
The outputs are written over `a` and `b` when the caller owns both and there is no window (the direct form reads `a` and `b` before it writes; a fixed-slot block writes `[s, e)` and the blocks after it read only positions below `s`), else into two arrays of `lc - w` and `ld - w` elements. Memory of a plan: the four matrix spectra and the two operand/output spectra, six arrays of `N` elements (lean stage-D allocations, 4.2), besides the pair and the outputs; no chunk form or accumulator.

**Lemma 4.8 (windows and pieces; 1aa56884's lemma 4.8).** (a) In a node that wants its matrix only, with `s3 > 0`, the rest of the node reads `c` only at degrees at least `s3` and `d` only at degrees at least `s3 - 1`. (b) In the top node, after the first call's `apply_inv` no operation reads `a` or `b` at degrees at least `cut`, and the low `lc` and `lc - 1` coefficients of `c` and `d` computed from `a mod X^cut` and `b mod X^cut` are the `c` and `d` of step (2); the same holds for `(d, e)`, `cut2` and `(c', d')`.
*Proof.* (a) The stopping test and the quotient test use `deg c` and `deg d`; the quotient `q = q1 x + q0` uses the top two coefficients of `c` and of `d`; and `e_i = c_i - q0 d_i - q1 d_(i-1)`. The second call reads only `d quo x^s3` and `e quo x^s3`, that is `d_i` and `e_i` for `i >= s3`, hence `c_i` for `i >= s3` and `d_i` for `i >= s3 - 1`. After it the node needs only `R1`, `q` and `R2` (and `s3 - 1 <= deg d - 1`, so the top two coefficients are inside the window). (b) The first call reads `a quo x^s` and `b quo x^s` and, after its `apply_inv`, only its own arrays; the top node then reads `a` and `b` only in step (2). For `i < lc <= cut` the coefficient `i` of `r22 a` is `sum_j r22_j a_(i-j)` with `i - j < cut`, so it equals the coefficient `i` of `r22 (a mod X^cut)`; `c` has length `lc`, so it is the low `lc` coefficients of `s (r22 (a mod X^cut) - r12 (b mod X^cut))`, and likewise `d`. For the second call, `cut2 = deg d + 1 - k3 >= lc'` with `lc' = deg d + 1 - h3` and `h3 = k3` on the normal sequence. QED

The charges of these steps are this model's (4.2, 4.5), not 1aa56884's: with 1aa56884's own conventions the same walk gives its published row D to the unit (`1,062,106,645,154,198,605,714,641` at r = 21, recomputed in our model with their conventions switched on), and with this model's primitives, with 1aa56884's conventions for the four primitives of item 6, it gives row D of section 6.

### 4.5 Products longer than `3 * 2^32` points (block mode)

The bullets of earlier entries on the coefficient-domain stage C are not repeated: stage C is 4.6, which uses this section only for the Newton reciprocal and the q product of its step 1. Stage D uses 4.4.1 item 6.

At this r the transforms of 4.3 and 4.4 would have up to `3 * 2^38` points (the square of stage C, `2m - 1 = 762,939,453,123` coefficients) and `3 * 2^37` points (`m + 1`, the products by `g`, and the products by the half-gcd matrices, whose entries have several blocks). The field has no root of unity of such an order (`p - 1 = 2^32 * 3 * q`). Grok (xAI), job 140, determined the cost of multiplying polynomials of lengths `3 * 2^34`, `3 * 2^36` and `3 * 2^38` over this field and recommends the block NTT (its scheme (a)) for `3 * 2^34` and `3 * 2^36` and the same split with an outer transform across the blocks (its scheme (b), the outer FFT) for `3 * 2^38`: a product is cut into blocks, the blocks are transformed with the longest available transform, and the products of block spectra are summed in the transform domain. Grok job 140 checked both schemes against schoolbook on random products of length `2^14` with a transform cap of `2^10` (every coefficient equal, and the counted multiplications and additions equal to its formulas, `551,999` and `890,850` for scheme (a)). Both schemes are the same operations at every block count; at the lengths of this r we apply them by the charging rules of 4.2. The schemes, as used by the algorithm:

* Blocks. `B = 3 * 2^31` coefficients per block, transform size `NB = 2B = 3 * 2^32 = 12,884,901,888` (the plan of the largest transform of 4.3, with its kernels and charges). An operand of `l` coefficients has `ceil(l / B)` blocks; each block is zero-padded to `NB` points and transformed once (forward: the radix-3 stage and three rows of radix-2 passes). A product of two blocks has at most `2B - 1 < NB` coefficients, so a block product does not wrap.
* Scheme (a), slots. The slot `s` of a product `A C` is the sum of the block products `A_i C_j` with `i + j = s`; it is formed pointwise in the transform domain (`NB` multiplications per pair, additions or subtractions for the further pairs), inverse transformed once, and placed at offset `s B` of the output: a loop with a load, the multiplication by `1/NB` (and the sign), a store, and for the coefficients that overlap the previous slot a load of the output value and an addition (a subtraction when the placement subtracts into an array). Only the slots that meet the wanted window of the product are formed. The windows are those of 4.3: the Newton products use `[0, l2)`; the quotient `q` of a step is the window `[m - 2, 2m - 3)` of `T1 * MU`; the remainder uses the window `[0, m)` of `q g`.
* Scheme (b), outer transform (the scheme from which (c) below is derived; it is not used at this r). Let `ns` be the number of slots of the product, `[s0, s1]` the slots that meet the window, and `n2` the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)` (it divides `3 * 2^32`, so the roots exist). For every position `t < B` the `n2` values of the blocks of an operand at that position (zero beyond its last block) are transformed with the `n2`-point transform across the blocks (twiddles: powers of a primitive `n2`-th root of unity); this gives, for each of the `n2` outer points `o`, a polynomial of `B` coefficients, which is transformed with the block transform (`NB` points). For each outer point the spectra are multiplied pointwise (and summed over the products of the bilinear form), the result is inverse transformed, and its upper part (positions `B ..`) is multiplied by the `o`-th power of the outer root and added to the lower part (the fold). The inverse `n2`-point transform across the outer points returns, for each position `t`, the coefficients of the pieces of the product; the cyclic wrap of length `n2` does not reach the pieces of the window. The window is placed with the scaling `1/NB` and `1/n2`. Price of the outer transform (exact, from its kernels): a transform of `n2` points at each of the `B` positions of a block is a twiddle table of `n2` entries (3 operations each), `n2/3` calls of the radix-3 kernel `ob3` when `3` divides `n2`, and `n2/2` calls of the radix-2 kernel `ob2` in each of the `log2` radix-2 layers; a call of `ob3` is charged `7 + 24 B` and a call of `ob2` `5 + 13 B` (every load, store, field operation and loop step of the kernel text in `ntt_kern.h`, parsed like every other kernel), plus 10 for the call (block addresses, twiddle address, call and return). The charges are integers; nothing is averaged or truncated.
* Forms. The form of an operand of `l` coefficients is what a product multiplies pointwise. In scheme (a) it is the `ceil(l / B)` block spectra of `NB` points each (`ceil(l / B) * NB` elements). In scheme (b), when `l > B`, it is the `n2` outer-domain arrays of `B` elements each (`n2 * B` elements): the blocks are copied into one array of `n2` blocks, zero beyond the last block (the copy is charged, `7 l + 2` operations, and so is the zero fill of the other `n2 B - l` positions, `5 (n2 B - l) + 2` operations, because the form is taken from the pool, whose memory holds the data of earlier arrays), and transformed across the blocks; when `l <= B` the form is the one spectrum of `NB` points. A form is made from the coefficient array of the operand and charged as in 4.2 (each block transform, or the copy and the outer transform); the coefficient array is freed as soon as the form exists whenever the operand is not needed again. In scheme (b) the inner transform of an outer point is made when that point is multiplied, into a working array of `NB` points, and the output of an outer point overwrites a dead operand array of that point (a further outer-domain array is allocated only if the product has more outputs than operand forms of more than one block). The working arrays of a product are allocated at its start and freed at its end: in scheme (a) one accumulator of `NB` elements; in scheme (b) one array of `NB` elements for each operand and each output of the product.
* Stage D, products above one block. The entries of the half-gcd matrices and the operands `a`, `b` of `apply_inv` have several blocks at the top levels of the recursion. `apply_inv` forms `c = r22 a - r12 b` and `d = r11 b - r21 a`, a bilinear form with two outputs, each the sum of two products. The forms of the four entries are made first; when the matrix is not needed again, the coefficient array of an entry is freed as soon as it is transformed. The blocks of `a` and `b` are transformed one at a time as the slots advance and pass through a sliding window of `kR + 1` blocks for each of the two operands (`kR` is the largest number of blocks of an entry): a slot meets at most `kR` consecutive blocks of an operand, and the block after the slot is transformed before the slot is placed; a block that leaves the window is freed, and every block is transformed once, as the cost counts it. The slots are formed in order, each with the accumulator, inverse transformed and placed. The outputs `c` and `d` are written over `a` and `b` when those arrays belong to the node and have `nres` elements (the placement of slot `s` writes the blocks `s` and `s + 1` of the output, which are already transformed), otherwise into arrays of `nres` elements of their own. In scheme (b) the forms of the four entries and of `a` and `b` (outer-domain arrays; the outputs of the outer points overwrite the forms of `a` and `b`) and the working arrays are held together while the outer points are multiplied, and then freed; the outputs are written over `a` and `b` or into arrays of their own as above. The exact `c` and `d` have fewer than `nres` coefficients (the high coefficients cancel, 4.4), so slots that start at or beyond `nres` are not formed. The matrix product (`mat_mul`) of the half-gcd is the same bilinear form with four outputs, each the sum of two products. The forms of one factor are held whole and those of the other factor one row (or column) at a time, in whichever of the two orders holds fewer blocks, and each row forms its two outputs into arrays of their own length; the coefficient arrays of both factors are freed as soon as they are transformed. In scheme (b) the forms of all eight entries and the working arrays are held together while the outer points are multiplied; the four outputs are allocated when the operand arrays that are dead have been freed. The Newton division (`divrem_fast`) holds, besides the arrays of its caller, the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4) and the forms and working arrays of its largest block product, in the scheme in which that product is charged. All other products of stage D, and the Newton products below `3 * 2^32` points, are as in 4.3 and 4.4.
* Scheme (c), chunked outer transform (`P` chunks). The outer length `n2` is the one of scheme (b) (the smallest `2^a` or `3 * 2^a` that is at least `max(s1 + 2, ns + 1 - s0)`). If `P` divides `n2` and `Q = n2 / P` is of the form `2^a` or `3 * 2^a`, the outer points `o = j1 + P * j2` (`0 <= j1 < P`, `0 <= j2 < Q`) are handled in `P` chunks, chunk `j1` holding the `Q` points with that `j1`; otherwise the product uses one chunk (`P = 1`). The operands stay in coefficient form: nothing is copied into an outer-domain array. Let `w` be a primitive `n2`-th root of unity and `x_i` the blocks of an operand (`k` of them, `B` positions each; zero beyond `k`). Chunk `j1` is assembled from the blocks: for every `i2 < Q` the array `z_(i2) = sum over i = i2 + Q i1 < k of w^(i j1) x_i`, by one call of the kernel `ocp` (`z = c x`, charge `5 + 7 B`) for the first block of the sum and one call of `oax` (`z += c x`, `5 + 10 B`) for each further block (the last block over its own positions only), the weight `c` being the entry `(i j1) mod n2` of a table of the `n2 + 1` powers of `w` (3 operations per entry, built at the start of the product), and by one call of `ozf` (`z = 0`, `3 + 4 B`) for an `i2` that no block reaches, and for the positions of the last block's array beyond the last coefficient when that block starts its array (the chunk arrays are taken from the pool, whose memory holds the data of earlier arrays); each call is charged `30` more (the two block addresses, the exponent `i j1 mod n2` with the reduction, the table address, call and return). The `Q` arrays are then transformed with the `Q`-point transform across the arrays (root `w^P`; the twiddle table of `Q` entries at 3 operations each, `Q/3` calls of `ob3` when 3 divides `Q`, `Q/2` calls of `ob2` in each radix-2 layer; `ob3` is charged `7 + 24 B`, `ob2` `5 + 13 B`, plus 10 per call), after which array `j2` is `sum over i of w^(i (j1 + P j2)) x_i`, the outer-domain array of the point `o = j1 + P j2`. From there each point is treated as in the outer-transform scheme: the inner transform (`NB` points) of the arrays of its operands (made at every use, charged for every point of every operand of more than one block, including the persistent operands `MU` and `g` of stage C), the pointwise products, the inverse inner transform and the fold of the upper `B` positions with the `o`-th power of `w`. The `Q` folded arrays of the chunk are transformed back with the `Q`-point transform (root `w^(-P)`), and for every output piece `s` of the window (`s = s0 .. min(s1, ns - 1) + 1`, the `tc` pieces) the piece is accumulated, `acc_s += w^(-j1 s) U_(s mod Q)`, by one call of `ocp` in the first chunk and `oax` in the others (charged `1` more per call: the weight is the table entry `n2 - ((j1 s) mod n2)`). The sum over the chunks is the piece `s` multiplied by `n2`; the factor `1/n2` is applied by the placement. A product that is the quotient estimate, the remainder or a stage-C step computes its pieces into accumulators of `tc B` elements and places them into the destination afterwards; a product of a division (6.3) accumulates the pieces of the window directly into the output array of the division, so that it has no accumulator (the calls then run only over the positions of the window). Because the operands are in coefficient form for the whole product, every operand array and every chunk form is charged where it is used; no spectrum or outer-domain form is stored between products.
* Choice. At this r stage C uses `P = 4` chunks (stage D: 4.4.1, item 6): each block product uses scheme (a) or scheme (c), whichever has the smaller charge, as a function of the lengths and the window only; scheme (b) is not used. The number of chunks is a constant of the algorithm for each r, fixed before the run; it was chosen by comparing the scores of the ledger at these pairs (stage C, stage D): (4, 2), (4, 4), (4, 8), (4, 16), (4, 64) and (4, 256). The pair used, (4, 16), has the least score of them.
* Stage D in scheme (c). `apply_inv`: the coefficient arrays of the four entries, of `a` and of `b` stay live while the chunks are processed; the arrays of a chunk are the chunk forms of the six operands, the working arrays, the tables and two accumulators (`c` and `d`). After the last chunk the entries are freed when the matrix is not needed again; `c` and `d` are placed over `a` and `b` when those arrays belong to the node and have `nres` elements, otherwise into arrays of `nres` elements of their own; the accumulators are freed. `mat_mul`: the arrays of both factors stay live during the chunks (chunk forms of the eight entries, working arrays, tables, four accumulators); after the last chunk both factors are freed and the four outputs are placed into arrays of their own length, each accumulator being freed after its output is placed. Divisions: the arrays of 6.3, and the chunk forms, working arrays and tables of the largest block product of the division, the product accumulating its pieces directly into the output array of the division the arrays of the normal sequence (the Newton division is not run on it, 4.4.1 item 4), so that the division has no accumulator.
* Memory in scheme (c). A chunk form is `Q = n2 / P` arrays of `B` elements, so a product holds `Q B` elements for each operand of more than one block (and for each output beyond the number of such operands), where scheme (b) holds `n2 B`; the coefficient arrays of the operands and the accumulators are the other arrays of the product. The memory walk of section 7 allocates and frees every array named here.
* Scaling (coefficient-domain stage C and the products of 4.5; for stage D see 4.4.1 item 6, where the scale is applied at the untwist). The factor `NB` of the unnormalised inverse transform is removed in the placement (one multiplication per coefficient placed); the stored reciprocal `MU` and the polynomial `g` are not rescaled.
* Memory. The arena of section 7 is computed by running the allocator of 4.2 on the allocations and frees of every array named in this section, in the order of the program (a block is `64 + 32 * slots` bytes rounded up to a multiple of 64; the temporary arrays of one call are allocated in the order of the walk and freed in the reverse order). For the products in scheme (c) the arrays are those of the two bullets on scheme (c) above. Stage C, products in scheme (a): the twiddle table, `g` and `F`; in the Newton iteration also `MU`, `Y` and the forms and working arrays of the product in progress; in the loop `F` and the persistent forms of `MU` and `g` (`g` itself is freed) and, in a step, the form of `R` (then of `T1`, then of `q`), `T1` (then `q`) and the working arrays of the product in progress, in a shift by `x` the work array of the regeneration of `g`; at the end `g` is regenerated while the persistent form of `g` is still live. Stage D: the arrays of the nodes of the half-gcd, with in `apply_inv` and `mat_mul` the forms, the window and the working arrays described above, and in a division the quotient of two coefficients and the remainder only (6.3: on the normal sequence every quotient has degree 1, so the Newton division never runs). The truncated second call of a node reads the top coefficients of `d` and `e` in place (no array); the second `apply_inv` at the calls of the Euclid driver and the two copies of the returned remainders are counted with the node. In scheme (b) a form is `n2` outer-domain arrays of `B` elements, so the scheme holds `n2 * B` elements for each operand of more than one block. The twiddle table is the one of the transform of `3 * 2^32` points (`2^31` elements, `ntt_init(32)`).
* Cost. The charges are those of 4.2 applied to these operations: each block transform and each inverse transform with the kernels and pass structure of the transform of `3 * 2^32` points, each pointwise product `NB` times the per-point charge of the bilinear form of 4.4, each placement as stated above.

The three kernels of scheme (c), from `ntt_kern.h` (`LD(n)` and `ST(n)` are charged `2 n` operations, `CTL(n)` `n`, `fp_mul` and `fp_add` one each; these are the charges `5 + 7 cnt`, `5 + 10 cnt` and `3 + 4 cnt` of the text above):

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

**Points.** Here `h = 2^32` and `K` is the number of cosets of each point set (not the number of centres of 4.1). `H` is the subgroup of order `h` of `F_p^*`, with generator `omega = 5^((p-1)/h)`, which has order `h` because 5 is a non-square. Put `u_k = 5^k`, `C_k = u_k H` and `n_k = u_k^h = z^k` with `z = 5^h`. `p - 1 = 2^32 * 3 * 463 * q1 * q2` with `q1 = 539,204,044,132,271,846,773` prime, and `z^((p-1)/q1) != 1`, so the order of `z` is at least `q1 > 2K`. Hence the nodes `z^k` (`k < 2K`) are distinct and the cosets `C_k` are pairwise disjoint (`C_j = C_k` if and only if `z^(k-j) = 1`). Our script `zorder_check.py` (standard library) checks these three facts: `q1` is prime by a deterministic Miller-Rabin test with the bases up to 41 (valid for `n < 3.3 * 10^24`), `z^((p-1)/q1) != 1`, and `5^((p-1)/2) != 1`; all three hold. At r = 11: `m = 381,469,726,562`, `K = ceil((m + 1)/h) = 89`, `n1 = K h = 382,252,089,344 = m + 782,362,782`. Put `O1 = C_0 u ... u C_(K-1)` and `O2 = C_K u ... u C_(2K-1)`, `M(Y) = prod_(k<K) (Y - z^k)` and `P1(X) = M(X^h)`. `P1` has degree `n1`, is squarefree, has root set exactly `O1`, and on a coset `C_k` with `k >= K` it is the nonzero constant `M(n_k)`.

**Representation.** A polynomial `f` of degree `< n1` is determined by its values on `O1`, and also by its values on `O2`. Write `f = sum_(j<h) X^j F_j(X^h)` with `deg F_j < K`. Then `f mod (X^h - n_k) = sum_j F_j(n_k) X^j`, so the values of `f` on `C_k` are the transform of size `h` of `(u_k^j F_j(n_k))_j`. Each array holds the values coset by coset, in the output order of the inner transform. The inner transforms of the cosets of an array are made together, as column passes across the cosets (position = coset, stride `h`): the 32 layers in column passes of at most seven layers, split by least charge (4.2), in place on the array.

**Lemma 4.6 (the step).** Let `g` be monic of degree `m` with `g(x) != 0` on `O1`. Let `R~` have degree `<= m`, and let `u0` be the polynomial of degree `< n1` with `u0(x) = -R~(x)^2 / g(x)` on `O1`. Then `W = (R~^2 + u0 g) / P1` is a polynomial of degree `<= m - 1`, and `W = R~^2 P1^(-1) mod g`. On `C_k` with `k >= K`, its values are `(R~(x)^2 + u0(x) g(x)) / M(n_k)`. *Proof.* `R~^2 + u0 g` vanishes on the `n1` distinct roots of the squarefree `P1`, so `P1` divides it. Its degree is at most `max(2m, n1 - 1 + m) = n1 + m - 1` because `n1 >= m + 1`, so `deg W <= m - 1`. Modulo `g`, `W P1 = R~^2`, and `P1` is invertible modulo `g` because `g` has no root in `O1`. The values follow from `P1(x) = M(n_k)` on `C_k`. QED. So the invariant `R~_i = S^(e_i) P1 mod g` passes from step to step with `R~' = X^b W` (`e_(i+1) = 2 e_i + b`, `deg R~' <= m`). The same argument with `R~` in place of `R~^2` leaves the Montgomery form (step 7).

**Lemma 4.7 (extension).** Let `f` have degree `< n1`, with its values on `O1` given. The inverse inner transform of each coset gives `h u_k^j F_j(n_k)`. Fix a position `j`, write `F = F_j`, and put `s_i = F(z^i) z^(-i) / M'(z^i)` and `kappa(e) = 1/(z^e - 1)` for `1 <= e <= 2K - 1`. Then `F(z^(K+t)) = M(z^(K+t)) sum_(i<K) s_i kappa(K + t - i)` for `t < K`. *Proof.* `deg F < K`, so `F` is the Lagrange interpolant of its values at the `K` distinct nodes, and `z^(K+t) - z^i = z^i (z^(K+t-i) - 1)` with `1 <= K + t - i <= 2K - 1`. QED. The direction `O2 -> O1` is the same with the nodes `z^(K+i)`. The sum is a cyclic convolution of length `Lx = 3 * 2^6 >= 2K` with a fixed kernel, and no index wraps.

**The stage** (the eight steps of 1aa56884, with our parameters at r = 11). The exponent `E = (p-1)/2` starts from `S^v` with `v = 2^35`, a multiple of `h` below `m` (`VSHIFT = 3`: three more squaring steps and a shorter reciprocal), and runs `218` steps, `45` of them with `b = 1`. With the Graeffe prefix of Appendix G, run first, `g` is `g^(31)` and `E = (p-1)/2^32`: the same start and `187` steps, `45` of them with `b = 1`.
1. *Barrett start:* the reciprocal of the reversed `g` modulo `X^ell`, `ell = 35,142,101,151`, by the Newton iteration of 4.3 with the products of 4.5. Then `q = floor(X^v P1 / g)` by one product (`Kq = 9` rows).
2. *`g` on `O1` and on `O2`* by the chirp evaluation of section 3 (one convolution of length `Le = 3 * 2^7 >= 3K - 1` per position) and `2K` forward inner transforms.
3. *`R~_0` on `O2`:* `q` evaluated at the nodes of `O2` (`Lq = 2^7`), then `R2 := u_k^v M(n_k) - R2 * G2` pointwise. This gives the values of `X^v P1 - q g = X^v P1 mod g`.
4. *`R~_0` on `O1`:* an extension `O2 -> O1` (lemma 4.7).
5. *`-1/g` on `O1`* by Montgomery's batch inversion per coset in chunks of `2^16` elements (the `2^16`-element batch-inversion prefix of 0xplemonade's entry `ff21bd28`): per chunk the prefix products into one auxiliary array of `2^16` elements (a load, a multiplication, a store), one inversion with its zero test and the backward pass (two loads, two multiplications, the negation, a store), 9 of chunk control; 20 per coset. A zero prefix product means `g` vanishes on `O1`, and the trial ABORTs as in 4.4.1 item 4 (allocator reset, ledger row 'ABORT reset') after a prefix of the charged work; the probability is below `2^-145.0` (9.2(b), with the Graeffe prefix of Appendix G).
6. *The loop*, for each bit `b`: `R1 := R1^2 G1` (`u0` on `O1`); the extension `O1 -> O2`; `R2 := x^b (R2^2 + R1 G2) / M(n_k)`; the extension `O2 -> O1`. By lemma 4.6 the invariant holds after every step.
7. *Leaving the Montgomery form:* `R1 := R1 G1`, the extension `O1 -> O2`, `R2 := (R2 + R1 G2) / M(n_k)`. `R2` now holds `R = S^E mod g` (degree `< m`).
8. *Coefficient form for stage D:* `R2` and `g` are interpolated in place (inverse inner transforms, then two chirp correlations of length `Lx` per position), each into two pieces, the coefficients `[0, cut)` and `[cut, l)` with `cut = 287,762,808,832`, which the top node of stage D frees early (4.4.1, step 5).

**Kernels.** In the loop, the last two forward layers of the inner transforms, the pointwise step and the first two inverse layers are one column pass per boundary: on `O1` (`21 + 46 cnt`) per position 4 loads, 4 butterflies, for each of the 4 elements a load of `G1`, a squaring and a multiplication, 4 inverse butterflies and 4 stores; on `O2` (`23 + 63 cnt`, `43 + 72 cnt` for `b = 1`) the same with the load of `1/M(n_k)` and per element the loads of `R2` and `G2`, a squaring, two multiplications and an addition (`b = 1`: the factor `u_k` and two more multiplications per element, and per call the four `omega^e` of its rows, each the product of one entry of each of two tables of `2^16` entries, `omega^e = T1[y] T2[x]` for the position `p = x 2^16 + y` with exponent `e = 2^16 rev16(y) + rev16(x)` in the bit-reversed output order of the inner transform, `T1[y] = omega^(2^16 rev16(y))`, `T2[x] = omega^(rev16(x))`: two loads with their addresses and one multiplication per value, 12 more per call than one load per value from a table of `h` entries; the two tables are built at `10` per entry), within the register file of 4.2. The extension is computed in a coset-major group buffer (`L` rows of `VCNT` positions) with column passes (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` as the layer count needs; `ob3` for the radix-3 stage): the first forward pass reads the `K` input rows from the coset array with their factors and skips the zero rows; the last two forward layers, the product by the kernel spectrum and the first two inverse layers are one pass (`ob4m`, `29 + 38 cnt`: 4 data words, 3 + 3 twiddles and 4 spectrum words); the last inverse pass forms and writes only the rows `K .. 2K - 1`, with their factors, into the coset array.

**Charges** (the components sum to row C of section 6):

| component | operations |
|---|---:|
| inner transforms, per coset (column passes of 4.2; forward / inverse) | 388,828,758,032 / 388,828,758,032 |
| geometric phase of one extension (81.995 per element of `n1`) | 31,342,796,473,572 |
| one extension with its `2K` inner transforms | 77,971,377,358,084 |
| one loop step, `b = 0` / `b = 1` | 157,904,481,028,632 / 158,786,023,066,136 |
| tables: `30 K` constants, the two `omega` tables of `2^16` entries, the kernel spectra | 17,741,010 |
| Newton reciprocal (step 1, with its allocations) | 71,564,696,310,658 |
| product for `q` (step 1) | 18,441,865,082,419 |
| evaluation of `g` (step 2, geometric part) | 90,282,716,562,658 |
| `2K` forward inner transforms of `g` (step 2) | 46,500,268,736,528 |
| step 3 | 50,349,410,880,221 |
| step 4 (one extension) | 77,971,377,358,084 |
| step 5 (batch inversion in chunks of `2^16`) | 5,653,739,145,395 |
| step 6, the loop: 218 steps (45 with `b = 1`) | 34,462,846,255,929,456 |
| step 7 | 85,138,604,037,560 |
| step 8 (two interpolations) | 240,769,248,003,334 |
| allocations, exponent scan, zero fills, end of stage | 10,200,557,153 |
| stage C of one trial without the Graeffe prefix, with the stage bookkeeping of 1,000 (ledger row C is this less 31 loop steps with `b = 0`, plus the prefix of Appendix G) | 35,149,528,400,345,476 |

The inner transforms are column passes and the geometric phase uses the register-blocked kernels above (the outer-kernel convention of 1aa56884). With the pieces of 4.4.1 every coset access of a row pass (the pointwise passes, the batch inversion, the rows read or written by an extension) also selects the base of its piece (a comparison and a branch, 2 operations), and every column pass splits its coset loop at the piece boundary (4 operations per call); both are included in the figures above. Every charge depends only on `m` and the exponent, not on the coefficients.

**Memory.** The loop holds `R1`, `R2`, `G1` and the array of `g` (which holds `g` on `O2` during the loop and `g` in coefficient form at the exit): four arrays of `n1` elements. It also holds the tables (the `30 K` constants, the two `omega` tables of `2^16` entries, the kernel spectra), the group buffer of `VCNT = 2^10` rows of `Lmax = Le = 3 * 2^7` elements (the longest kernel) and one transform row of `Lmax` elements; step 5 adds one array of `2^16` elements. The live peak of stage C is `3.0000` arrays of `n1` above its entry , plus the array of `g` from stage A. Section 7 walks these allocations with the rest of the trial.

## 5. Why the output is a collision

By sections 2-3: a root `S` of `G` is a nonzero square root of `g_c`, `s = sqrt(S) != 0`, `F(c+s) = F(c-s)`, `c+s != c-s`, so the canonical pairs of section 2 differ and collide. Stage G recomputes both reference hashes and compares them; the algorithm outputs only if they are equal and the pairs differ; it never outputs a non-collision. This section is a statement about the output of a successful run, and holds for every coin sequence. It contains no probability.

## 6. Ledger: worst-case operation count (primitive operations; `C(11) = 447`)

Notation: `T_fixed` = init (twiddle table) + setup (the line) + the plan_invN misses + stage H + stage I; `T_trial` = stages A to D of one trial, stage E at its cap, stages F and G, the trial loop and the allocator reset after an ABORT (charged in every trial); `T_off` = the offline derivation of section 6.2, counted (136,785, and at most `557,346` with the literals of Appendices L and B) and charged at its declared cap 1,000,000. The claim is `N_max = T_fixed + K * T_trial + T_off` with `K = 1` (one centre, section 9.2), and `time_log2 = ceil_5(log2(N_max / 447))`.

Every stage is charged by the rules of section 4.2 where it executes. Every trial is charged as if its gcd had degree 0 in stages A to D (the larger case), and in addition with stage E at its cap, stage F at its worst case and stage G.

| row | what is charged | operations |
|---|---|---:|
| init | twiddle table of `2^(32-1)` elements (`ntt_init(32)`: 5 operations per element, loop control, the roots of unity, the inversions of the setup) | 17,179,887,292 |
| setup | the line (`line_setup`) | 4,910 |
| A (per trial) | stage bookkeeping 1,000, loop test and update 5, the coin draw 31, one allocation | 1,382 |
| B (per trial) | `60` cosets of `6,442,450,944` points, each point with two evaluations of `F` (at `c' + s` and `c' - s`), each one execution of the line program `L` (Appendix L, mpjunior92 `6c2d1ec9`) at `267` operations, the load of the `104` constants of `L` at the start of each coset (`12,480`) and `c' = c + E0_0` (1), the point loop on root tables `7,868,102,989,926` (yukonautominer entry, Appendix B; was `97,409,858,273,282`), `60` inverse transforms of size `6,442,450,944`, the geometric solve of the cosets (two correlations of length `128` per position), the normalisation | 310,390,213,764,918 |
| C (per trial) | the Graeffe prefix (Appendix G: 31 steps; prefix total `2,949,839,781,025,978`, this entry), then `S^((p-1)/2^32) mod g^(31)` in the value domain (section 4.6): the Barrett start (Newton reciprocal and the product for `q`), the evaluations of `g` and `q`, the batch inversion, `187` steps (45 with `b = 1`), each two pointwise passes and two extensions, the exit and the two interpolations | 33,204,329,269,483,862 |
| D (per trial) | half-gcd of `(g^(31), R - 1)` (sections 4.4, 4.4.1), charged for the normal remainder sequence with the quotient and return tests; any other sequence ends the trial after a prefix of this work (section 6.3) | 15,368,107,293,202,426 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16` (below) | 166,079,773 |
| F (per trial) | square root, back-map (below), `a0 = y^u`, the reload of the constants of `L` and the scan of at most `2^31` candidates (Appendix G.2) | 1,288,490,346,030 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 447 + 32` | 9,972 |
| trial loop | the test and increment of the trial counter and the bookkeeping of the trial: at most 12 | 12 |
| ABORT reset (per trial) | the reset of the allocator when a test of stage D (quotient, return or window) or the zero test of stage C (4.6 step 5) fails and the trial ends (section 6.3): the 47 free-list heads (classes 7 to 53), the end of the slab area, the two ends of the pool and the header of its free middle block; at most 1,000, charged in every trial | 1,000 |
| plan_invN misses | one per distinct plan size (57 sizes) | 176,073 |
| H | canonical encoding of the output (6 conversions, 384 digits) | 5,644 |
| I | output of the answer: formatting (`400 * 8,192`), loops, entry, one `write`, one `exit_group` | 3,384,436 |
| offline | section 6.2: `T_off = 136,785`, and at most `557,346` with the literals of Appendices L and B (yukonautominer entry), counted and charged at the declared cap | 1,000,000 |
| **N_max** | `T_fixed + T_trial + T_off` | **48,884,132,617,347,730** |

Row C is the sum of the charges of section 4.6 (added up in 11.1) with 31 loop steps fewer and the Graeffe prefix (Appendix G.4); row D is the charge of the half-gcd of sections 4.4 and 4.4.1 with the products of 4.5, on the normal remainder sequence (6.3).

`N_max = 48,884,132,617,347,730` operations `= 109,360,475,654,021.77` units, `log2(N_max / 447) = 46.6360847514`, claimed as `46.63609` (rounded up at five decimals; yukonautominer entry, with the point loop of Appendix B; `5b44b76b` had `48,973,674,372,631,086` operations, `46.63873`, with the one-convolution prefix extensions of Appendix G.5; the base had `49,612,421,470,879,365` operations, `46.65742`).

Stage B charges each of the `773,094,113,280` evaluations of `F` as one execution of the line program `L`, `135 + 12 * 11 = 267` operations (Appendix L, checked against the reference rounds in L.2); the point loop of Appendix B (yukonautominer entry), `7,868,102,989,926` (was `97,409,858,273,282` for the loop of `5b44b76b`, `252` per point and 2), is charged on top, and the rest of row B is unchanged (section 3): `399,931,969,048,274 - 97,409,858,273,282 + 7,868,102,989,926 = 310,390,213,764,918`.

Stage E at its cap. The trial enters stage E only when `1 <= deg G <= DMAX`; stage E opens with 1,000 (stage bookkeeping) and runs a round for each pass of the isolation loop until `deg G = 1` or `Z` rounds have been made. A round at current degree `d` costs `R(d)`: the coin draw 31, the zero test of the shift (5, and at most 2 for the replacement of a zero draw by 1) and one negation; the Taylor shift (`taylor_shift`: two allocations, three loops of `d + 1` steps with their loads, stores and loop control, the schoolbook product of two polynomials of `d + 1` coefficients, two inversions and one exponentiation by `d`); `Z^((p-1)/2) mod G` by schoolbook square-and-multiply (`pow_half`: 253 modular squarings, each `2d + 3 d (d-1)/2 + 2 d^2` field operations and an allocation and a free, and 45 multiplications by `Z`, each `2d` field operations; because the memory-access charge adds 9 operations per field operation, every field operation of `pow_half` is charged 10); two classical gcds (`gcd_cl`: at most `d` outer iterations, each with one inversion charged `2,640` operations (the 330 field operations of `x^(p-2)` and the 2,310 control operations of its bit loop), at most `2d + 1` division steps, each charged at the largest row length); the copies, the tests and the frees. The cap charges every one of the `Z` rounds at `d = DMAX`, because `R(d)` is non-decreasing in `d`: `R(16) = 2,594,979`, of which `pow_half` is 2,471,032, the Taylor shift 11,700 and the two gcds 54,395 each. All allocations are charged at `L <= 16` live blocks (550 per allocation, 105 per free): in stage E the live blocks are the twiddle table, `G`, `S`, `S - 1`, `S + 1` and the two gcd arrays (at most 8), and at most four more inside the Taylor shift or the modular squaring. `E_cap = 1,000 + 3 + 64 * R(16) + 114 = 166,079,773`.

Stage F. After the stage bookkeeping (1,000), 12,000 control operations for the Tonelli-Shanks control and 2 more, the field operations of stage F are charged 10 each (the memory-access charge): the powers by `q` and by `(q+1)/2`, Tonelli-Shanks with parameter `m` falling strictly from 32 (an outer step with parameter `m` costs `m` squarings and 2 multiplications: at most `sum_(m=1)^(32) (m + 2) = 592`), and two back-maps (three fifth-root powers `x^e`, `e = (4(p-1)+1)/5`, two multiplications, two additions, two subtractions each), plus one addition and one subtraction: at most 3,401 field operations, so `F = 13,002 + 10 * 3,401 = 47,012`. This entry adds `a0 = y^u` (`110,000`), the reload of the `104` constants of `L` and `c' = c + E0_0` (`218`) and the scan (at most `2^31` candidates at `600`; Appendix G.2): row F `47,012 + 110,000 + 218 + 2^31 * 600 = 1,288,490,346,030`; the square root and the back-maps above stay charged.

Every figure above is an upper bound that the algorithm meets or exceeds for every coin sequence and every target value (stage D by section 6.3): each loop bound is a constant or a function of `m` only, the trial loop is capped at `K` and tested at the start of each trial, the isolation loop is capped at `Z` rounds of degree at most `DMAX`, and the operations of each stage are counted under the rules of section 4.2.

### 6.2 Offline derivation of the literals (preprocessing)

The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer; the batch inversion of the root tables below, yukonautominer entry, is term 7(h)); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 489 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd exponent of the Tonelli-Shanks of stage F (223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); charged `4 * 489 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,622`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 211 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,445`. `T_off = 65,448 + 2,622 + 270 + 68,445 = 136,785` operations. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise. The algorithm uses no other offline result: the line, its minors and the twiddle table are computed at run time and charged in `setup` and `init`. The leading coefficient `f_D(0)` of section 2.3 is a fact used in the proof; the algorithm re-derives it (stage B tests that the leading coefficient of `g_c` is nonzero and normalises by it). (yukonautominer entry) The 105 literals of `L` (its 104 constants and `E0_0`) and the 454 words of the root tables of Appendix B (224 table entries, their inverses and 6 row constants), counted by the program of Appendix B (`count_offline.py`) in the charges above (field operation 4, square-and-multiply bit step 3, output literal 324): `L`, `36,791` field operations (108 inversions among them) and `27,520` bit steps, `4 * 36,791 + 3 * 27,520 + 105 * 324 = 263,744` (L.1 bounded the constants of `L` in field operations only, without these charges and the output); the root tables, `1,699` field operations and `537` bit steps, `4 * 1,699 + 3 * 537 + 454 * 324 = 155,503`; at most `900` for the word operations of `e3`, `en` and the exponent `(p - 1)/(2B)`; the literal `1/2 = (p + 1)/2` of Appendix B, at most 30 word operations and its output, `414`. The whole offline work is at most `136,785 + 263,744 + 155,503 + 900 + 414 = 557,346 <= 1,000,000`, inside the declared cap that the ledger charges (working set: the two arrays of the batch inversion of the 227 table values and the current literal, at most 512 words, `16,384` bytes, term 7(h)).

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry e6dcb600)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g_c^(31), R_c - 1)` (Appendix G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centering division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); (c) the window test of 4.4.1 item 3 (2 tests, 2 operations each); a zero remainder inside hgcd or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state after the twiddle table (1,000 operations, charged in every trial) and the next centre is drawn. Lemma (prefix; e6dcb600, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each call splits at a k1 fixed by k (k1 = 2^(b-1) - 1, b the bit length of k, and k1 = ceil(k/2) in the top node; a first call with 63 <= k1 < 2^31, and a second call of budget 2^j - 1 with 63 <= 2^j - 1 < 2^31, runs the inversion-free node of budget 2^j - 1, j fixed by the budget, 4.4.1 item 7) and, with every quotient of degree 1, every degree in the tree is fixed by m and the number of quotients so far and the parameters of the second call and of the outer loop are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's hgcd calls and divisions produce has degree at least 94 (n >= 193), so a gcd of degree at most 94, and so every gcd of degree at most DMAX, first appears in the classical Euclid below degree 192, after a prefix of the degree-0 work. A zero remainder anywhere earlier (gcd degree above 94, a failed trial anyway) ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2(g)). Row D of section 6 is this charge, `15,368,107,293,202,426`.

## 7. Memory

Eight terms make up the memory.

(a) The code and static data of an implementation of the algorithm: 1,044,224 bytes of code (399,216, plus 645,008 for the loops of 4.2 written four per pass, at most 16 bytes per instruction: per direction and `k = 1..7` four more block bodies of at most `2^(k+1) + 3 k 2^(k-1) + 3` instructions, the three further copies and the group-0 variant, `2 * 4 * 16 * 2,836 = 363,008`; three further copies of the position body of each stage-C column kernel, `ob4` to `ob128` forward and inverse, `ob4m` and the boundary passes, at most its per-position charge in instructions, `3 * 16 * 5,875 = 282,000`), 32 of initialised data and 4,851,196 of static tables and buffers (the 8,192-byte output buffer and the tables of the stages): 5,895,452 bytes; and 32,768 bytes (at most 2,048 instructions of 16 bytes) for the routines of this entry, the two apply plans of 4.4.1 item 8, the chunked batch inversion and the two `omega` tables of 4.6: 5,928,220 bytes; and 5,472 bytes for the two row bodies of the node of 4.4.1 item 7, the fold row (`8 * 22 + 3 = 179` instructions) and the two-output row (`8 * 20 + 3 = 163`), 342 instructions of at most 16 bytes: 5,933,692 bytes.

(b) The arena, which serves every array of the largest trial (the heap is inside the memory of the implementation; nothing is requested from the system at run time). Each block has a 64-byte header and a payload rounded up to a multiple of 64 bytes (section 4.2). The arena is the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (the second trial repeats the first from the same state: a trial frees every array but the twiddle table, and the simulation checks that the pool is back to that state). The simulation records every allocation and free of the trial in the order of the program (the twiddle table, stage A, stage B, stage C, stage D; the temporary arrays of one call are allocated in the order of the walk and freed in the reverse order), checks that these events reproduce the live-set walk of every stage (bytes in use, peak, live blocks), and runs the allocator on them. By the prefix lemma of section 6.3 every size in the sequence is a function of `m` and of the shape of the recursion on the normal sequence (and the block counts of the products), so the sequence is the same for every input. The two-ended pool takes the blocks of more than 2^28 bytes and is simulated address by address (two lists in address order, the low one from the bottom and the high one, for the statements marked `# pool:H`, from the top; the first free block that fits on the request's side is cut from the side nearest its end; a free merges with its free neighbours and with the unused middle); its capacity is the largest sum of the extents of the two ends over the trial, `49,331,131,721,536` bytes (after stage C `48,996,986,913,216`, after stage D `49,331,131,721,536`: it is reached in stage D), plus 128 bytes so that the unused middle is always at least 128 bytes. The live-set peak of the same sequence is `48,997,005,932,672` bytes (stage C) and the arena is `1.00695` times it (the blocks that die first are taken from the top and the long-lived ones from the bottom), `340,543,094,848` bytes more: the `334,125,788,864` bytes by which the pool high-water mark `49,331,131,721,536` (stage D) lies above the live-set peak (stage C), plus the slab area `6,417,288,960` (the sum of the per-class peaks, reached at different points of the trial), plus `128 + 16,896`. The slab classes take the blocks of at most 2^28 bytes (a block of at most `2^j` bytes gets a slot of `2^j` bytes; the free list of the class first, else a new slot from the end of the slab area), so the slab area is the sum over the classes of the peak number of live blocks of the class times `2^j`: `6,417,288,960` bytes. Stages E to I hold at most 16 live arrays of at most 17 elements (16 slots of 1,024 bytes), and the allocator keeps 47 free-list heads (classes 7 to 53) and the end of the slab area (48 words, 384 bytes): `16,896` bytes with a margin of 128. The arena is `49,337,549,027,520` bytes (the three terms, rounded up to 64 bytes); the highest pool address is reached in stage D. The peaks of the live set per stage (twiddle table, `g`, `F` and the live set of the stage; the arena above is larger): A 12,300,786,335,936; B 24,670,292,148,480; C 48,997,005,932,672; D 46,797,963,661,056; stage E and the later stages hold the twiddle table and a few arrays of at most 17 elements. The walk of stage D is the walk of the normal remainder sequence (6.3) with the pieces, windows, memory cap, inversion-free first children, aligned second children and apply plans of 4.4.1 (four matrix arrays and one node arena per inversion-free call, the largest the arena of a node of `j = 31`, `pdmem(31) = 34,359,738,240` elements, a block of `1,099,511,623,744` bytes from the pool, six arrays of `N` elements and the outputs per apply plan, and the table of the scales `1/2^a`, 32 elements, live from the entry of stage D to its end): every array of stage D has the length the normal sequence gives it, and a trial with any other sequence ends (ABORT) after a prefix of these allocations, so the walk bounds every trial. The largest transform has `3 * 2^32` points and uses roots of unity of order 3 and `2^32` (`p - 1` is divisible by 3 and by `2^32`); products that would need a longer transform are computed by blocks (section 4.5). The largest buffers are those of stage C (section 4.6: `R1`, `R2`, `G1` and the array of `g`, `n1 = 382,252,089,344` elements each, the tables and the group buffer; the Newton phase of its set-up holds three arrays of `ell` elements and the forms of one product) and those of stage D (4.4, 4.4.1).

(c) A stack bound of 65,536 bytes.

(d) The register file of the machine of claim.json: one file of 387 words (256 field registers and 131 integer address registers), each counted as a 256-bit word, 12,384 bytes.

(e) The working set of the offline derivation of section 6.2: 16 words of 32 bytes and the 64-byte digit buffer, 576 bytes.

(f) The code and static data of the line program `L` (Appendix L.4): 16,384 bytes. (g) The Graeffe prefix of stage C (Appendix G.3): its code, its group buffers, kernel spectra, node-set arrays and factor table, counted as new slab slots without crediting any reuse, `50,585,600` bytes; its two arrays of `n1` words are pool blocks inside the capacity of (b) (Appendix G.3). (h) (yukonautominer entry, Appendix B) `65,536` bytes of code and static data for the point loop of stage B (at most 400 instructions of 16 bytes), its 454 table words and the literal `1/2` (`14,560` bytes), with the literals of `L` loaded as in L.3, and `16,384` bytes of offline working set (the batch inversion of the root tables, 6.2): `81,920` bytes.

Total: (a) + (b) + (c) + (d) + (e) + (f) + (g) = `49,337,605,641,692` bytes, and with (h) (yukonautominer entry) `49,337,605,723,612` bytes `= 2^45.48775`, claimed as `memory_log2_bytes = 45.48776` (rounded up at five decimals). The rows of section 6 and this arena are generated by our counting program (section 11 prints its trace of rows C and D): it adds the charges of 4.2 over every call of the algorithm of section 4 in program order and runs the allocator of 4.2 on the same allocation sequence; each term is the closed formula stated in sections 4 and 6, and the program is not attached. The memory penalty is `max(0, 45.48776 - 20) = 25.48776`. The offline derivation of section 6.2 handles one literal at a time; its working set is term (e) (the batch inversion of the root tables, yukonautominer entry, is in term (h)). The algorithm has no stored advice and no precomputed data beyond the constants of section 6.2; the twiddle table is built at run time and charged in stage "init".

## 9. Success probability and the premises `H-ONE` and `H-NORMAL`

### 9.1 The premise `H-ONE`

Notation. `p` is the Pallas prime, `D = 5^17`, and `F` is the fixed polynomial of section 2.3 at r = 11 (degree `D`, leading coefficient `f_D(0) != 0`). `g_c` is the monic odd part about the centre `c` (section 3, degree `m = 381,469,726,562`), and `G(c, t) = (F(c + t) - F(c - t)) / (2 t) = g_c(t^2)`. For `c` in `F_p`, let `k(c)` be the number of nonzero squares `S` with `g_c(S) = 0`; this is `deg G_c` of section 3, the degree of `gcd(g_c, S^((p-1)/2) - 1)`. `E_c` is the event `1 <= k(c) <= DMAX` (`DMAX = 16`) under which stage E runs.

**Premise `H-ONE`.** The number of centres `c` in `F_p` with `1 <= k(c) <= 16` is at least `0.3931 p`. Equivalently, for `c` uniform on `F_p`, `P(E_c) >= q = 0.3931`.

Four fields (as in claim.json). **Statement:** the premise above. **Role:** score-critical. **Scope:** the fixed target `poseidon-orchard-r11-prefix-v1`, this line construction (the line `j = 0` of the first two rounds, section 2) and the polynomial `F` of section 2.3, with centres uniform on `F_p`. Nothing is claimed for other round counts. **Limitations:**
- The premise concerns this `F`, not every polynomial of degree `D`. It is false for permutation polynomials: every pure composition of maps `x -> a x^5 + b` is bijective and has `k = 0` at every centre. It is also false for a decomposable `F` with imprimitive monodromy (the axis line of 10.3, Theorem C).
- It is false at one layer (`F_1`, `m = 2`: the law of 9.3(a) gives exactly 0.375) and true at two and three layers (9.3(c)).
- The value `0.3931` is `0.3934693 - 0.3931 = 0.0003693` below the value `1 - e^(-1/2) = 0.3934693` of the law of 9.3(a), and below the four-moment Bonferroni bound `151/384 = 0.3932292` (9.3(b)). With `delta = 0.003` (9.5), the bound of 9.2 needs `P(E_c) >= 0.393000000000002345`.

What the premise does not contain: no random-polynomial model; no independence of centres (one centre is drawn); no statement about the remainder sequences (that is `H-NORMAL`, 9.5); and nothing about the cost.

### 9.2 The success bound with one centre

(a) *Centre.* The centre is one draw (4.1.1) and lies within statistical distance `eps_coin < 2^-128` of uniform on `F_p`; the exact value is 1.574e-39 (2^-128.90). So `P(E_c) >= q - eps_coin` for the drawn centre.

(b) *The ABORT of stage D and the zero test of stage C.* Let `N_c` be the event that the remainder sequence of `(g_c^(31), R_c - 1)` (Appendix G; `R_c = S^((p-1)/2^32) mod g_c^(31)`) is normal down to its gcd: `deg(R_c - 1) = m - 1` and every quotient of degree 1 (section 6.3). By the premise `H-NORMAL` (9.5), `P(not N_c) <= delta = 0.003` for `c` uniform.

Let `Z_c` be the event that `g_c^(31)` vanishes at a point of the set `O1` of the value-domain stage C; its zero test (section 4.6) ends the trial. `g_c^(31)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^31` values `x` with `x^(2^31) = y` (in `F_p` or an extension); for each such `x`, `g_c(x)` (before normalisation) is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so it has at most `D - 1` roots. Each residue is drawn with probability at most `4/2^256` (4.1.1). Hence `P(Z_c) <= delta_C = 2^31 n1 (D - 1) 4 / 2^256 = 2.163e-44 (2^-145.05)`, proved, no premise.

If `E_c` and `N_c` hold and `Z_c` does not, stages C and D run to their end and return `G = gcd(g_c^(31), R_c - 1)` with `1 <= deg G <= DMAX` (lemma of Appendix G.1); the scan of stage F reaches `+-s0` at the latest (Appendix G.2).

(c) *Isolation.* If `E_c` holds, stage E fails with probability at most `eps_iso = 2.371e-15 (2^-48.58) < 2^-48`, over words that are fresh for that stage (lemma 9.4).

(d) *The bound.* A trial with `E_c`, `N_c`, not `Z_c`, and a successful isolation ends in a verified collision (sections 2-5). For `c` uniform, `P(E_c and N_c and not Z_c) >= q - delta - delta_C`. So, with `K = 1`,

`P[success] >= 1 - (1 - q + delta + delta_C)^K - K (eps_coin + eps_iso) = q - delta - delta_C - eps_coin - eps_iso = 0.390099999999997615 >= 0.39009`

with `q = 0.3931`, `delta = 0.003` and `K = 1`. This is the form of bradcush's entry 1aa56884 (9.2(f) there) at `K = 1`. The bound stays at least 0.39 for every `delta <= 0.0030999` at `q = 0.3931`, and for every pair with `q - delta >= 0.390000000000002345`. The probability is over the random words of 4.1.1 for the fixed target. It is not a probability over targets and not a sampled frequency, and no run of this algorithm at r = 11 enters it.

(e) *Why one centre needs `H-ONE`.* Two moments of `k` cannot give 0.39 with one centre. The law of 9.3(a) has the exact values `E[k] = 1/2` and `E[k(k-1)] = 1/4`, and the sharp lower bound on `P(k >= 1)` over all laws with these moments is `3/8 = 0.375`: the law `P(0) = 5/8`, `P(1) = 1/4`, `P(2) = 1/8` attains it. With three moments the bound is still 0.375. This is why entries built on two moments (our earlier premise `H-GEOM-w1`, and gta6rp's linear two-moment bound) use two centres. One centre needs a statement about the event itself, or four moments (9.3(b)).

### 9.3 Where the number comes from (support of `H-ONE`; not used in the bound)

(a) *The law.* The roots of `G(c, t)` in `t` are `+-t_1, ..., +-t_m`, where `u_i = t_i^2` are the roots of `g_c`. So the Galois group `Gamma` of the cover `G(c, t) = 0` of the `c`-line acts by signed permutations: `Gamma` is a subgroup of the hyperoctahedral group `B_m` (10.3, Grok job 137). For a centre off the branch locus, `k(c)` is the number of positive fixed points of the Frobenius element: the indices `i` with `t_i` in `F_p`.

For a uniform element of `B_m`, the binomial moments of this number are `E[C(k, j)] = 2^-j / j!` for `j <= m`, so `P(k >= 1) = 1 - sum_(j <= m) (-1/2)^j / j!`. This is 0.375 at `m = 2`, 0.3958 at `m = 3`, 0.3932 at `m = 4`, and 0.3934693403 for every `m >= 12`: the Poisson(1/2) value `1 - e^(-1/2)`. The tail is negligible: `P(k > 16) < 2.3e-20`. With Chebotarev's theorem (Frobenius elements equidistributed in `Gamma`), this law is the frequency over the centres.

(b) *Moments and counts.* `E[C(k, j)] = N_j / (2^j j! p)`, where `N_j` is the number of points `(c, t_1, ..., t_j)` over `F_p` with `G(c, t_i) = 0`, `t_i != 0` and `t_a^2 != t_b^2` (for `j = 1, 2` these are the counts `N*` and `N_off` of our earlier premise `H-GEOM-w1`).

For every integer `k >= 1`, `sum_(j=1..4) (-1)^(j+1) C(k, j) = 1 - C(k-1, 4)`. This is 1 for `k <= 5` and at most 0 for `k >= 6`, and the sum is 0 at `k = 0`. So `1_(1 <= k <= DMAX) >= k - C(k, 2) + C(k, 3) - C(k, 4)` for every integer `k >= 0`, and `P(E_c) >= S_1 - S_2 + S_3 - S_4` (Bonferroni at order 4). With the moments of (a) this is `151/384 = 0.3932292`.

Hence `H-ONE` follows from four count statements, `N_1 >= (1 - eps) p`, `N_2 <= (1 + eps) p`, `N_3 >= (1 - eps) p` and `N_4 <= (1 + eps) p`, with `eps <= 0.0032835`. The premise is stated as the weaker statement `H-ONE` itself.

(c) *A theorem at two and three layers.* Let `F_N` be the truncation of 10.3: the first `N` S-box layers, degree `5^N`. On the deployed constants and the construction line, 10.3 gives the arithmetic monodromy `Gamma = B_12` at `N = 2` and `Gamma = B_62` at `N = 3` (`pi(Gamma) = S_m`, `K = F_2^m`).

The geometric monodromy is normal in `Gamma` with a cyclic quotient. It therefore contains the commutator subgroup `{(eps, pi) : pi in A_m, prod eps = 1}` of `B_m`. That subgroup acts transitively on ordered `j`-tuples of signed distinct indices for `j <= m - 2`: `A_m` is `(m-2)`-transitive, and a free sign fixes the parity.

So for `j <= 8` the curve counted by `N_j` is absolutely irreducible, a complete intersection of degree at most `(5^N - 1)^j`. The Aubry-Perret bound gives `N_j = p (1 + rho_j)` with `|rho_j| <= (5^N - 1)^(2j) p^(-1/2)`: below `2^-53` at `N = 2` and below `2^-15` at `N = 3` (`j <= 8`).

The Bonferroni bounds of orders 7 and 8 then give `0.39346933 <= P(E_c) <= 0.39346944` for `F_2` and for `F_3`. At these depths `H-ONE` is a theorem, with margin 0.00237.

 At `N = 4`, the cycle types `(312)` and `(311,1)` of 10.3 make `pi(Gamma)` 2-transitive of degree 312. The only such groups are `A_312`, `S_312`, and the groups between `PSL(2,311)` and `PGL(2,311)`, whose non-identity elements fix at most two points. Centres with `k(c) = 3` and `k(c) = 4` occur (our runs, 10.5.1), and the 312-cycle is odd, so `pi(Gamma) = S_312`. The sign kernel at `N = 4` is not computed.

(d) *Measured.*
-  Toy fields, exact over all centres: deployed constants reduced modulo `p = 1,048,627` and six random-constant seeds, 3 to 8 S-box layers, partial rounds included, 27 cases. `P(k >= 1)` lies between 0.39214 and 0.39436; the largest deviation from 0.3934693 is 0.00133, that is `1.36 / sqrt(p)`.
- The real field: the organizer-run tests of 10.5.1 and our runs, reproducible observations at `m = 12` and `62`; no probability bound is drawn from them.

(e) *The extrapolation.* At `N = 17` neither the monodromy nor the counts can be computed. Weil's bound exceeds `p` for `j >= 2` (relative error `2^30.9` at `j = 2`).

The premise states that this `F` stays within `0.0003693` of the law of (a) (`q = 0.3931 <= 151/384 = 0.3932292`): no structure appears between the third layer and the 17-th that changes the law of the positive fixed points by 0.1%.

The measured deviations shrink like `p^(-1/2)` and do not grow with the degree. On the toy fields the deviation is `1.36 / sqrt(p)` . The counts of Grok job 139 give `eps ~ 3.1 / sqrt(p)` over degrees 5 to 1,953,125 (10.3).

### 9.4 Lemma (isolation), proved

**Lemma.** Let `G` be monic of degree `d` with `2 <= d <= DMAX`, a product of `d` distinct linear factors over `F_p`. In one round of 4.1.2 (`a` is a coin draw, with 0 replaced by 1), with probability at least `w = (4 (p-3)/2 - S3)/2^256 = 1/2 - 7.869e-40` (`S3` of 4.1.1) both `G_+` and `G_-` are nonconstant, and then the kept part has degree at most `floor(d/2)`. The degree never increases. Hence after `Z` rounds the probability that `deg G >= 2` remains is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1]`, which for `DMAX = 16`, `Z = 64` equals at most 2.371e-15 (2^-48.58) (the exact sum below).

*Proof.* Let `u != v` be two roots of `G`, `chi` the quadratic character on `F_p`. In a round the roots of the shifted `G` are `r + a`. If `a` is not `-u`, not `-v`, and `chi(u+a) != chi(v+a)`, then exactly one of `u+a`, `v+a` is a nonzero square and the other a nonsquare; so `(u+a)^((p-1)/2) = 1` for one and `-1` for the other, one root lies in `G_+` and the other in `G_-` (a root of the shifted `G` is a root of `Z^((p-1)/2) - 1` iff its character is `+1`, of `Z^((p-1)/2) + 1` iff it is `-1`). Both parts are then nonconstant, their degrees sum to at most `d`, and the smaller has degree at most `floor(d/2)`. The number of `a` with `chi(u+a) chi(v+a) = -1`: `sum_(a != -u,-v) chi((a+u)(a+v)) = -1`, because the quadratic `a^2 + (u+v) a + uv` has nonzero discriminant `(u-v)^2` (the standard evaluation of a quadratic character sum), so the count of `a` outside `{-u,-v}` with product `-1` is `((p-2) + 1)/2 = (p-1)/2`, at least `(p-3)/2` of them nonzero. Every residue is taken by the draw with probability `3/2^256` or `4/2^256`, and `4/2^256` for all but `S3` of them (4.1.1), so the `(p-3)/2` nonzero values of `a` listed have together probability at least `(4 (p-3)/2 - S3)/2^256 = w` (a zero draw is replaced by 1, which only adds probability). A part is always a divisor of `G`, so the degree is nonincreasing whatever happens in a round that is not of this kind. Conditional on any history of earlier rounds, the next `a` is made of fresh random words, so every round is of this kind with probability at least `w`, and at most `ceil(log2 DMAX)` such rounds bring `d <= DMAX` to 1 (16 -> 8 -> 4 -> 2 -> 1). The failure probability is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15 (2^-48.58)`. This is a proved bound under the random words, not a premise and not a sample.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries e6dcb600 and 1aa56884, with the allowance and the organizer-run tests of gta6rp's entry b772cb8c)

**Premise `H-NORMAL`.** For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)`, where `g_c` is the monic odd part of section 3 (degree `m = 381,469,726,562`), `g_c^(31)` its transform after the 31 Graeffe steps of Appendix G (monic, degree `m`) and `R_c = S^((p-1)/2^32) mod g_c^(31)`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.003` (`2^-8.38`).

Four fields (as in claim.json). **Role:** score-critical for the success probability only. The time and memory bounds hold for every sequence: stage D is charged for the normal sequence, every division tests its quotient and every call its return, and on any other case the trial ends after a prefix of the charged work (6.3). **Scope:** the pairs `(g_c^(31), R_c - 1)` of the target `poseidon-orchard-r11-prefix-v1`, `c` uniform on `F_p`; nothing is claimed for other round counts. **Extrapolation and evidence:** for a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes; each is a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-176.1`. That bound does not transfer directly, because the coefficients of `R_c` have degree about `p` in those of `g_c`; the premise asserts far less than random-pair behaviour, an abnormality probability of at most `delta = 0.003`, which is all the bound of 9.2(d) uses (every `delta <= 0.0030999` keeps it at least 0.39). Measured support, organizer-run (10.5.1): the experiments `euclid-normal-n2-t256-l2-g31-a` and `-b` compute the complete sequence of the pair of this entry, `(g_c^(31), R_c - 1)`, on the truncation `F_2` (`m = 12`) at 512 organizer-seeded centres each (1,024 sequences); the experiments `euclid-normal-n2-t256-l2-a` and `-b` compute the complete sequence of `(g_c, R_c - 1)` for this construction on the truncation `F_2` of the digest polynomial (10.3; `m = 12`) at 512 organizer-seeded centres each, and return a witness pair exactly when both sequences of a trial are normal; the one-centre tests also compute it at `m = 12` and `62`; every computed sequence is expected to be normal, and the counts are reproducible observations, not an estimate of `delta`. Our runs of an earlier version of the program (its normality computation, before the one-centre tests were added): 1,066 sequences at `m = 12`, `62` and `312`, every quotient of degree 1 (10.5.1). Reported by our earlier entries, not organizer-run (10.5): the complete sequences on the sibling targets with `r' = 0` and `r' = 1` partial rounds (`m = 7,812` and `39,062`), every quotient of degree 1 in all 10 runs. **Limitations:** the tests reach `m = 312` (the sibling runs `m = 39,062`), far below `m = 381,469,726,562`. Normality is computed inside the submitted program; the runner checks only the returned witness pairs, so the tests are evidence under trusted execution of that program, which is printed in full in `experiments/exp_euclid.py`.

## 10. Evidence

This section is the evidence for the premise `H-ONE` and for the digest of the target. The computations of 10.3 are ours; the experiments of 10.2 are run by the organizer's runner. None of it enters `success_probability` or the bound of section 9, and none is a lower bound on the probability of `E_c`.

### 10.2 The organizer experiments declared in `experiments/manifest.json`

Eleven experiments of kind `python-message-pairs-v1` (five here, six in 10.5.1), run by the organizer's own experiment runner (the Orchard digest of the target is called by the runner). The three Python sources are 61,912 bytes together (the limit for experiment sources is 65,536).

(a) `lowbits-birthday` (`experiments/exp_lowbits.py`, kind `python-message-pairs-v1`, event `digest-xor-mask` with mask `fffc` followed by 30 zero bytes and expected value zero). For each organizer trial the program searches at most 1200 fresh inputs derived from the trial seed for two distinct canonical messages whose digests of the selected target `poseidon-orchard-r11-prefix-v1` agree in the first 14 bits of the big-endian reading, and returns the pair (or two nulls). Its source is 15,748 bytes (the limit for experiment sources is 65,536). Its event is a reduced one on the digest of the selected target: the program computes its candidates with its own copy of the permutation (constants embedded), and a returned pair counts only if the organizer's callback gives digests that agree in those 14 bits, so a pair is accepted only when that copy agrees with the target. The digest map so checked is the map whose line polynomial `F` the premise concerns.

The experiment is run by the organizer's own experiment runner (python-message-pairs-v1, the Orchard digest called by the runner), and the intake report of that run is the evidence: 256 of 256 trials returned a verified pair at r = 11, and the output was byte-identical on repetition. Our own earlier local run of the same events (plain Python on our machine) agreed: 256 of 256 trials.

(b) `line-ladder-w6`, `line-ladder-w8`, `line-ladder-w10`, `line-ladder-w12` (`experiments/exp_line.py`, event `digest-xor-mask` on the first 6, 8, 10 and 12 bits of the digest, expected value zero). The program is the line construction of section 2 for the target at r = 11: it builds the line `j = 0` of the first two rounds (the point `Q`, the direction `(a, b)`, the vectors `alpha` and `beta`), evaluates `F(W)` as the remaining seventeen rounds applied to `alpha + beta W` (`deg F = 5^17`), and maps a point `W` back to the canonical pair `(nk, rho)` with the inverse S-box `x -> x^e` of 2.1 and 2.2. For each organizer trial it takes a centre `c` from the trial seed, scans the antipodal pairs `W = c + s`, `W = c - s` for `s = 1, ..., 150`, and at the first pair whose digests agree on the masked bits it maps both points back, checks both messages against the full permutation inside the program and returns them (else two nulls). A returned pair counts only when the runner's own digest of the two canonical messages agrees on those bits, so each counted trial is a pair of antipodal points of the line construction whose digests `F(c+s)` and `F(c-s)` agree at width `w`: the reduced-width form of the event `F(c+s) = F(c-s)` that the premise `H-ONE` is about (a root of `g_c`). The count of returned pairs at each width is a reproducible observation of the construction's own antipodal pairs on the target; no probability, rate or population bound is drawn from it (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed), and it does not enter section 9.

The intake report of the organizer's run records 234, 119, 33, 5 of the 256 trials with a verified pair for `w` = 6, 8, 10, 12 respectively, and byte-identical output on repetition. 

### 10.3 Computed theorems and computations for the generic line (Grok, jobs 135 and 136)

Grok (xAI), our research partner, computed the hypothesis of `H-GEOM-w` exactly over the Pallas field for a toy permutation, by exact computation (the cycle types, factorisations and leading coefficients below are the printed results): width 3, S-box `x -> x^5`, `M = [[2,1,1],[1,2,1],[1,1,2]]` (every minor nonzero mod `p`), round `i` adds the constants `(3i+1, 3i+2, 3i+3)`, every round full, output coordinate 0, on the generic line `(L, 2L+1, 3L+5)`. Notation as in 9.1: `D = deg F`, `G(c,t) = (F(c+t) - F(c-t))/(2t) = H(c, t^2)`, `m = (D-1)/2`; the cycle types below are those of `H(c, u)` (or of `F(x) - a`) at the stated values over `F_p`, which by Dedekind give elements of the arithmetic monodromy.

* **Theorem A (one full round).** `D = 5`. The curve `G = 0` is absolutely irreducible (`F'` has 4 simple roots, so `u` is not a square in the function field); the cycle types of `F(x) - a` at `a = 8, 1, 5` are `(5)`, `(4,1)`, `(2,1,1,1)`, so the arithmetic monodromy is `S_5`. The pair scheme `G(c,s1) = G(c,s2) = 0` is geometrically reduced and of pure dimension 1, and its part off `s1^2 = s2^2` has exactly one absolutely irreducible component defined over `F_p`: the resultant in `c` of `G(c,s1)` and `G(c,s2)` is a constant times `(s1-s2)^4 (s1+s2)^4 Phi(s1,s2)` with `Phi` of degree 8, and `Phi` is irreducible at specialisations of `s1` over `F_(p^k)` for `k = 2, 4, 8`, hence absolutely irreducible. So the hypothesis holds with `w = 1`, with no further assumption.
* **Theorem B (two full rounds).** `D = 25`, `deg H = 12`. The cycle types of `H(c,u)` at `c = 1, 9, 103` are `(12)`, `(11,1)`, `(7,1,1,1,1,1)`; a 12-cycle, an 11-cycle and a 7-cycle (7 is prime and at most 12 - 3) give, by Jordan's theorem, `A_12` inside the arithmetic monodromy, and the 12-cycle is odd, so it is `S_12`; the geometric monodromy is `A_12` or `S_12`, both 2-transitive. Hence `G = 0` is absolutely irreducible, the pair scheme is geometrically reduced of pure dimension 1, and the off-diagonal scheme `{H(c,u1) = H(c,u2) = 0, u1 != u2}` in the coordinates `(c, u1, u2)` is absolutely irreducible.
* **Theorem D (degrees).** For every `N <= 17` rounds and every listed line and schedule, the output coordinate has degree exactly `5^N` over `F_p` (the leading coefficient is an integer, nonzero mod `p`). This is the fact of section 2.3 (`deg F = D`) for the toy.
* The axis line `(L, 0, 0)` is a different case (Theorem C): there `F = R(X + c0)^5` is decomposable, its geometric monodromy is imprimitive, and the hypothesis fails (`w = 0`). The theorems above are for the generic line.

Our line is generic in this sense. The polynomial that the construction of section 2 produces is dense: in our miniature runs (`p` of 20 and of 24 bits, `r` up to 4, run twice with identical digests of the coefficient vectors) every coefficient of the digest polynomial in `W` is nonzero up to the 0 to 2 zeros expected of a random polynomial, each residue of the exponent modulo 5 and modulo 25 carries its fair share, and the polynomial `g` that the algorithm builds is dense likewise. This is evidence for `H-ONE` at one and two rounds on a generic line, with the group-theoretic certificate (an `m`-cycle, an `(m-1)`-cycle and a prime cycle of length at most `m - 3`) that proves it for any further explicit `F` it is computed for.

**Grok job 136 (first N full rounds, Orchard parameter tuple, generic line) and its re-run on the deployed constants.** Grok (xAI) computed the hypothesis of `H-GEOM-w` exactly over the Pallas field for the Orchard tuple (width 3, S-box `x -> x^5`, `R_F = 8`, `R_P = 56`) and the generic line `(L, 2L+1, 3L+5)`, for the first `N = 1, 2, 3, 4` full rounds, with the round constants and MDS produced by the Hadeshash Grain generator and the same group-theoretic certificate as in Theorems A and B. Results: degree exactly `5^N` with a nonzero leading coefficient; `F'` has `5^N - 1` simple roots; (a) `G = 0` is absolutely irreducible and (b) the pair scheme is geometrically reduced of pure dimension 1 at `N = 1, 2, 3, 4`; `w = 1` at `N = 1` (the cofactor `Phi` of degree 8 of the eliminant is absolutely irreducible); at `N = 2` and `N = 3` the arithmetic monodromy of `H` is `S_12` and `S_62` (cycle types `(12)`, `(11,1)`, `(7,1^5)` at `c = 11, 10, 457` and `(62)`, `(61,1)`, `(59,1^3)` at `c = 57, 60, 152`), so the off-diagonal `u`-scheme is absolutely irreducible; at `N = 4` the cycle types `(312)` at `c = 349` and `(311,1)` at `c = 56` give a transitive, 2-transitive monodromy, which gives (a) and (b).

The Grain output differs from the deployed table (the organizer constants that `experiments/exp_line.py` embeds and that the runner's digest uses), so we ran the same program, unchanged, on the deployed constants and on the construction's own line: `F_N` is coordinate 0 after the first `N` S-box layers of the digest polynomial of section 2.3 (start state `alpha + beta W`; layers = rounds 2 and 3, full, then the partial rounds 4 and 5), so `F_N` has degree `5^N` and is the truncation of the polynomial `F` of the premise (`N = 17`; the line and the first layers do not depend on r). The results:

| N | layers of `F_N` | `deg F_N` | `m` | cycle types of `H(c,u)` found (value of `c`) | (a), (b) | `w` / off-diagonal scheme | monodromy of `H` |
|--:|---|--:|--:|---|:-:|---|---|
| 1 | round 2 | 5 | 2 | (2) at 3, (1,1) at 1 | yes | `w = 1` (`Phi` of degree 8 absolutely irreducible: irreducible of full degree over `F_(p^k)`, `k` = 2, 4, 8) | `S_2` |
| 2 | rounds 2, 3 | 25 | 12 | (12) at 8, (11,1) at 18, (7,1^5) at 1644 | yes | off-diagonal scheme absolutely irreducible | `S_12` |
| 3 | rounds 2, 3, 4 | 125 | 62 | (62) at 82, (61,1) at 24, (59,1^3) at 622 | yes | off-diagonal scheme absolutely irreducible | `S_62` |
| 4 | rounds 2, 3, 4, 5 | 625 | 312 | (312) at 121, (311,1) at 357 | yes | not computed | transitive and 2-transitive |

For every row the spot check of `F_N` against direct iteration of the rounds passed, the leading coefficient of `F_N` equals the one propagated through the layers (section 2.3), `F_N'` has `5^N - 1` simple roots, and `H(c,0) = F_N'(c)` at `c` = 1, 2, 5, 17. The cycle types are those of the square-free specialisations of `H(c,u)` at the stated `c`; for `N = 1` the discriminant of `H` is not a square (odd-exponent factors of degrees 2 and 2), and for `N = 4` the Jordan prime cycle `(307,1^5)` was not met in 929 specialisations (expected count 0.025), so the single-component statement is not made at `N = 4`.

So (a) and (b) hold for `F_N` at `N = 1, 2, 3, 4` on the deployed constants and the construction line, `w = 1` at `N = 1`, and the monodromy of `H` is `S_m` at `N = 2` and `N = 3`. The premise `H-ONE` (9.1) extrapolates the measured trend (`w = 1` at `N = 1, 2, 3` on the deployed constants, below) to `N = 17`.
Under (a) and 2-transitivity of the monodromy of H, w is 1 or 2 (Grok job 137, lemma: with the arithmetic monodromy Gamma inside the hyperoctahedral group B_m, K = Gamma meet F_2^m is one of 0, <1>, E, F_2^m once pi(Gamma) contains A_m, and w = 1 exactly when K contains the even-weight subspace E, w = 2 otherwise; the witnesses of Grok job 136 establish the hypotheses). Measured on the deployed Orchard constants and the construction's own line (the F_N of proof.md 10.3, using the Frobenius cycle types of H(c, u) and their lifts to G(c, t) = H(c, t^2) over F_p): N = 1 gives K = F_2^2 and w = 1; N = 2 (m = 12) gives K = F_2^12 and w = 1, witnessed by the 12-cycle specialisations c = 8 (two 12-cycles on G, omega = 0) and c = 24 (one 24-cycle, omega = 1) and the even permutation c = 6; N = 3 (m = 62) gives K = F_2^62 and w = 1, witnessed by the 62-cycle specialisations c = 82 (omega = 0) and c = 102 (omega = 1) and the even permutation c = 1. So w = 1 at N = 1, 2, 3 on the deployed constants, a measured trend, and the lemma gives w = 1 or w = 2 given (a) and 2-transitivity.

**Grok job 139 (the counts of the premise on toy copies).** Grok (xAI) computed `N*` and `N_off` exactly for width-3 Hades toy permutations over prime fields `p < 2^22` with `p mod 5 != 1` (S-box `x -> x^5`, uniformly random MDS matrix and round constants, the line `(L, 2L+1, 3L+5)`, `N` full rounds and `k` partial rounds, `deg F = 5^(N+k)` up to 1,953,125), by the fibre counts `N* = sum_y m_y (m_y - 1)` and `N_off = sum_c 4 r(c) (r(c) - 1)` (checked against brute force on the small cases), on 1,316 generic seeds with `p >= 1024` (the five degenerate seeds, where the degree drops, are excluded). The relative error `eps_obs = max(|N*/p - 1|, |N_off/p - w|/w)` with `w = 1` is `<= 0.2197` for every generic seed with `p >= 2053`, and the least-squares fit is `eps_obs = 3.10 / sqrt(p)` for a typical seed (`5.17 / sqrt(p)` for the maximum of four seeds), with no dependence on the degree (adding a term linear in `deg F` moves `R^2` from 0.5508 to 0.5509; the mean of `eps sqrt(p)` is 2.3 to 3.7 for every degree from 5 to 1,953,125); at `p = 2,097,169` the largest generic `eps_obs` is 0.0068. These counts support the premise of 9.1: the deviations shrink like `3 / sqrt(p)` and do not grow with the degree.

### 10.5 Euclidean sequences on the sibling targets

The algorithm of section 4 at `r = 11` applies the Euclidean algorithm to `g_c^(31)` (Appendix G; degree `m = 381,469,726,562`) and `R - 1`, `R = S^((p-1)/2^32) mod g_c^(31)`. This section and 10.5.1 are the measured support of the premise `H-NORMAL` (9.5): stage D is charged for the normal remainder sequence and a trial ends at the first quotient of degree other than 1 (6.3). The digest polynomial of the same family at `r' = 0` and `r' = 1` partial rounds (same constants, same line `j = 0`, `F` of degree `5^6 = 15,625` and `5^7 = 78,125`, `m = 7,812` and `39,062`) is small enough to run the stage in full with `python-flint`: for each centre `c` we built `F(c + x)`, its odd part `g_c`, `R` by powering and the complete Euclidean sequence of `(g_c, R - 1)`. Results (centres `c` = 1, ..., 8 at `r' = 0` and `c` = 1, 2 at `r' = 1`): every quotient had degree 1 in all 10 runs, the sequences ended at the gcd (degree 0, or degree 1 at the r' = 0 centres 2, 4, 7) after `m - deg gcd` divisions, and at `r' = 0` the gcd had degree 1 (a usable root, a collision of the sibling target) at the centres 2, 4 and 7. Each `r' = 0` run takes about 20 s and each `r' = 1` run about 6 minutes on one core.

At `r = 11` the stages need about 49337 GB and 5.0e+16 operations, which the organizer sandbox (128 MiB, 20 s) does not host; the counts at this `r` are the formula counts of sections 6 and 7.

### 10.5.1 Organizer-run tests: normality and one centre (`experiments/exp_euclid.py`)

Six experiments of kind `python-message-pairs-v1`, declared in `experiments/manifest.json` and run by the organizer's runner (program `experiments/exp_euclid.py`, 29,010 bytes, Python standard library only, with the `-g<S>` option of akki-rock05 `4cb15141`): the normality tests `euclid-normal-n2-t256-l2-a` and `-b` (two centres per trial, `m = 12`, 512 sequences each), the normality tests `euclid-normal-n2-t256-l2-g31-a` and `-b` of the pair `(g_c^(31), R_c - 1)` of this entry (Appendix G; two centres per trial, `m = 12`, 512 sequences each) and the one-centre tests `one-centre-n2-t256` and `one-centre-n3-t24` (one trial of the algorithm at depth `N = 2` and `3`, `m = 12` and `62`). The design follows gta6rp's organizer-run normality tests (entry b772cb8c, its 10.5.1); the program is our own. For each computed trial the program takes a centre `c` from the trial seed (the rule of `exp_line.py`) and builds, exactly over `F_p`, the polynomial `F_N(c + X)`: the `F_N` of 10.3 (start state `alpha + beta W` of the line `j = 0`, the S-box layers of rounds 2 and 3 (full), then 4 and 5 (partial, coordinate 0), the MDS after each; degree `5^N`). It checks `F_N` against direct iteration of those layers at `c + 1`, `c - 1`, `c + 2`, `c - 2` and the odd-part identity `2 x g(x^2) = F_N(c + x) - F_N(c - x)` at `x = 1, 2`; takes the monic odd part `g` (degree `m = (5^N - 1)/2`); computes `R = X^((p-1)/2) mod g` (253 squarings and 45 multiplications by `X`); and runs the complete Euclidean sequence of `(g, R - 1)` down to the zero remainder, recording the degree of every quotient. The sequence is normal when `deg(R - 1) = m - 1` and every quotient has degree 1, the condition of 6.3 and 9.5. A normality trial whose two sequences are normal, or a one-centre trial whose sequence is normal with `1 <= k(c) <= 16` and whose isolated root passes the check `F_N(c + s) = F_N(c - s)`, returns two distinct canonical messages: the points `c + s` of the line, `s = 1, 2, ...`, are mapped back to `(nk, rho)` as in 10.2(b), and the first two whose digests of the selected target agree on the first 6 bits of the big-endian reading are returned. Among 65 points such a pair always exists, so a computed normal trial always returns a pair. Every other trial, and every trial past the first `T` (`T` = 256, 256, 256, 24, the sandbox budget of 20 s), returns two nulls. The organizer-checked count of returned pairs therefore equals the number of computed trials that pass. The per-trial counts listed in the manifest are reported as observations, which the runner labels untrusted. Expected: every computed sequence is normal in the normality tests; for the one-centre tests the law of 9.3, a theorem at `N = 2` and `3`, gives the fraction of centres that pass. These are consistency checks, not estimates: the centres come from the organizer's public seeds by a fixed rule, the trials are not claimed to be independent draws, and no probability bound or interval is drawn from any count; the success probability of 9.2 rests on the declared premises `H-ONE` and `H-NORMAL` alone. For `N <= 4` the polynomial `F_N` is the same at every round count `r >= 2` (its layers come before the final full rounds), so the tests measure the same family of pairs as the premise; only the witness uses the digest of the selected target, r = 11.

Our runs of an earlier version of the program (its normality computation, before the one-centre tests were added; 2026-10-18, seeds of our own): in the runner's image `python:3.12.12-slim-bookworm` with one CPU and 128 MiB, 256, 24 and 2 sequences at `m = 12`, `62`, `312` in 4.6, 5.5 and 5.4 s of program time, byte-identical on repetition; with further seeds (Python 3.14), 512 more at `m = 12`, 256 at `m = 62` and 16 at `m = 312`. In all 1,066 sequences (768, 280 and 18) every quotient had degree 1, and the gcd had positive degree in 301, 117 and 7 of them (fractions 0.392, 0.418 and 0.389; observations of our own runs, not organizer-run, and not used in section 9). Our runs of the `-g31` form (2026-10-29, seeds of our own): 256 trials of two centres for each of the two tests (1,024 sequences at `m = 12`), all normal, 256 of 256 trials returning a pair in each. What these tests show: under trusted execution, the construction's own pairs `(g_c, R_c - 1)` have normal remainder sequences at `m = 12` to `312`. What they do not show: anything at `m = 381,469,726,562`, where `H-NORMAL` remains a premise that asserts only `delta = 0.003`.

## 11. The generated trace of rows C and D (instrumented run of the counting program of section 6; no new charge)

Every row below is a partial sum of the program's own charges; each table adds up exactly to its ledger row, and each row follows from the dimensions and the charging rules of section 4.2.

### 11.1 Row C of 4.6 = 35,149,528,400,345,476 (row C of section 6 adds the Graeffe prefix, Appendix G.4)

The components of 4.6 add up to row C: 17,741,010 + 71,564,696,310,658 + 18,441,865,082,419 + 90,282,716,562,658 + 46,500,268,736,528 + 50,349,410,880,221 + 77,971,377,358,084 + 5,653,739,145,395 + 34,462,846,255,929,456 + 85,138,604,037,560 + 240,769,248,003,334 + 10,200,557,153 + 1,000 = 35,149,528,400,345,476. The loop is `173` steps with `b = 0` and `45` with `b = 1`: `173 * 157,904,481,028,632 + 45 * 158,786,023,066,136 = 34,462,846,255,929,456`. Row C of section 6 is this sum less 31 loop steps with `b = 0` plus the Graeffe prefix: `35,149,528,400,345,476 - 31 * 157,904,481,028,632 + 2,949,839,781,025,978 = 33,204,329,269,483,862` (Appendix G.4; this entry, was `+ 3,588,586,879,274,257 = 33,843,076,367,732,141`). One loop step is the two fused boundary passes and the two pointwise passes of 4.6 step 6 and two extensions; an extension is `K` inverse inner transforms of one point set, the geometric phase and `K` forward inner transforms of the other, and every inner transform is the column passes of 4.2 at `cnt = K` positions per call.

### 11.2 Row D = 15,368,107,293,202,426

The Euclid driver of 4.4.1 makes 31 repetitions, each one half-gcd call on the current pair with `k = floor((n+1)/2)` (the first is the top node on the pieces of `g` and `R`, 4.4.1 step 5), then one division with its tests.

| repetition | operand lengths | k | half-gcd charge (whole subtree) |
|---:|---:|---:|---:|
| 1 (top node) | 381,469,726,563, 381,469,726,562 | 190,734,863,281 | 9,017,378,469,659,895 |
| 2 | 190,734,863,281, 190,734,863,280 | 95,367,431,640 | 3,497,460,754,194,336 |
| 3 | 95,367,431,640, 95,367,431,639 | 47,683,715,820 | 1,553,532,840,492,111 |
| 4 | 47,683,715,819, 47,683,715,818 | 23,841,857,909 | 696,320,113,367,340 |
| 5 | 23,841,857,909, 23,841,857,908 | 11,920,928,954 | 318,013,924,944,106 |
| 6 | 11,920,928,954, 11,920,928,953 | 5,960,464,477 | 148,434,322,064,667 |
| 7 | 5,960,464,476, 5,960,464,475 | 2,980,232,238 | 69,092,942,495,491 |
| 8 | 2,980,232,237, 2,980,232,236 | 1,490,116,118 | 32,767,932,201,053 |
| 9 | 1,490,116,118, 1,490,116,117 | 745,058,059 | 15,510,750,608,701 |
| 10 | 745,058,058, 745,058,057 | 372,529,029 | 7,329,835,987,336 |
| 11 | 372,529,028, 372,529,027 | 186,264,514 | 3,464,085,887,253 |
| 12 | 186,264,513, 186,264,512 | 93,132,256 | 1,633,829,584,897 |
| 13 | 93,132,256, 93,132,255 | 46,566,128 | 768,629,845,464 |
| 14 | 46,566,127, 46,566,126 | 23,283,063 | 360,904,683,481 |
| 15 | 23,283,063, 23,283,062 | 11,641,531 | 168,835,555,159 |
| 16 | 11,641,531, 11,641,530 | 5,820,765 | 78,772,017,201 |
| 17 | 5,820,765, 5,820,764 | 2,910,382 | 36,642,375,865 |
| 18 | 2,910,382, 2,910,381 | 1,455,191 | 17,043,872,595 |
| 19 | 1,455,190, 1,455,189 | 727,595 | 7,900,386,471 |
| 20 | 727,594, 727,593 | 363,797 | 3,645,931,889 |
| 21 | 363,796, 363,795 | 181,898 | 1,676,586,355 |
| 22 | 181,897, 181,896 | 90,948 | 766,028,198 |
| 23 | 90,948, 90,947 | 45,474 | 342,989,182 |
| 24 | 45,473, 45,472 | 22,736 | 157,442,306 |
| 25 | 22,736, 22,735 | 11,368 | 71,067,209 |
| 26 | 11,367, 11,366 | 5,683 | 31,314,851 |
| 27 | 5,683, 5,682 | 2,841 | 13,883,612 |
| 28 | 2,841, 2,840 | 1,420 | 6,137,159 |
| 29 | 1,420, 1,419 | 710 | 2,900,722 |
| 30 | 709, 708 | 354 | 1,233,880 |
| 31 | 354, 353 | 177 | 634,922 |
| | | **sum** | **15,362,385,246,373,707** |

The recursion tree of all calls, by level of `k` (bit length of `k`). A node charge excludes its children, which are charged on their own rows; level 38 is the top node with its two half-calls on the pieces (4.4.1 step 5), levels 3 to 7 hold the base calls (`hgcd_base`, `k <= 96`) and the smallest nodes, and a row `pd j` is the inversion-free calls of budget `2^j - 1`, first calls and aligned second calls (4.4.1 item 7), each charged whole (its call, matrix arrays, arena and `pd(j) + 10`). The fourth column counts the block products of the level that choose between scheme (a) and scheme (c) (4.4.1 item 6); the other products of a node use one transform, and an apply that runs a plan of item 8 has no block products.

| bits of k | calls | k from .. to | block products by scheme | node charges |
|---:|---:|---:|---:|---:|
| 38 | 1 | 190,734,863,281 .. 190,734,863,281 | c 8 | 2,647,557,560,590,667 |
| 37 | 1 | 95,367,431,640 .. 95,367,431,640 | c 2 | 312,550,299,850,423 |
| 36 | 4 | 47,683,715,820 .. 68,719,476,735 | c 8 | 862,555,078,567,807 |
| 35 | 11 | 23,841,857,909 .. 34,359,738,367 | c 22 | 1,121,440,062,068,251 |
| 34 | 23 | 9,468,085,719 .. 17,179,869,183 | a 27, c 19 | 877,194,209,340,254 |
| 33 | 44 | 4,734,042,860 .. 8,589,934,591 | a 85, c 3 | 749,594,626,408,898 |
| 32 | 88 | 2,367,021,429 .. 4,294,967,295 | a 86, c 90 | 704,091,797,230,230 |
| 31 | 3 | 1,183,510,714 .. 1,665,497,181 | c 6 | 9,311,257,247,547 |
| 30 | 6 | 591,755,357 .. 878,151,129 | c 12 | 10,933,971,693,344 |
| 29 | 7 | 295,877,678 .. 439,075,564 | c 14 | 5,450,129,022,222 |
| 28 | 5 | 147,938,838 .. 219,537,781 | c 10 | 1,854,282,794,198 |
| 27 | 8 | 72,844,759 .. 109,768,890 | c 16 | 1,273,425,144,903 |
| 26 | 6 | 36,422,380 .. 54,884,445 | c 12 | 501,884,426,722 |
| 25 | 6 | 18,211,189 .. 27,442,222 | c 12 | 244,870,272,807 |
| 24 | 6 | 9,105,594 .. 13,721,110 | c 12 | 119,413,344,790 |
| 23 | 9 | 4,552,797 .. 6,860,555 | c 18 | 81,474,186,465 |
| 22 | 7 | 2,276,398 .. 3,430,277 | c 14 | 32,852,630,714 |
| 21 | 10 | 1,138,198 .. 1,715,138 | c 20 | 20,906,087,227 |
| 20 | 8 | 569,099 .. 857,568 | c 16 | 8,267,443,917 |
| 19 | 11 | 284,549 .. 493,017 | c 22 | 6,234,997,313 |
| 18 | 12 | 142,274 .. 246,508 | c 24 | 3,377,255,436 |
| 17 | 13 | 71,136 .. 123,253 | c 26 | 1,802,183,264 |
| 16 | 14 | 34,263 .. 61,626 | c 28 | 805,910,834 |
| 15 | 12 | 17,132 .. 30,813 | c 24 | 358,611,295 |
| 14 | 12 | 8,565 .. 15,406 | c 24 | 164,733,865 |
| 13 | 12 | 4,282 .. 7,702 | c 24 | 79,034,202 |
| 12 | 12 | 2,141 .. 3,851 | c 24 | 38,407,764 |
| 11 | 15 | 1,070 .. 1,925 | c 30 | 23,037,753 |
| 10 | 13 | 534 .. 962 | c 26 | 10,601,295 |
| 9 | 16 | 267 .. 480 | c 32 | 7,250,103 |
| 8 | 17 | 133 .. 240 | c 34 | 4,299,896 |
| 7 | 17 | 66 .. 119 | c 12 | 7,083,550 |
| 6 | 14 | 34 .. 59 | - | 3,354,795 |
| 5 | 3 | 21 .. 25 | - | 282,524 |
| 4 | 3 | 10 .. 12 | - | 133,869 |
| 3 | 1 | 5 .. 5 | - | 29,231 |
| pd 31 | 173 | 2,147,483,647 .. 2,147,483,647 | - | 7,872,796,679,472,072 |
| pd 30 | 3 | 1,073,741,823 .. 1,073,741,823 | - | 64,579,525,958,724 |
| pd 29 | 6 | 536,870,911 .. 536,870,911 | - | 60,972,702,493,812 |
| pd 28 | 7 | 268,435,455 .. 268,435,455 | - | 33,575,014,822,034 |
| pd 27 | 5 | 134,217,727 .. 134,217,727 | - | 11,295,361,548,470 |
| pd 26 | 8 | 67,108,863 .. 67,108,863 | - | 8,492,400,619,504 |
| pd 25 | 6 | 33,554,431 .. 33,554,431 | - | 2,985,446,530,068 |
| pd 24 | 6 | 16,777,215 .. 16,777,215 | - | 1,395,461,822,340 |
| pd 23 | 6 | 8,388,607 .. 8,388,607 | - | 650,270,374,044 |
| pd 22 | 9 | 4,194,303 .. 4,194,303 | - | 452,984,333,004 |
| pd 21 | 7 | 2,097,151 .. 2,097,151 | - | 163,536,481,108 |
| pd 20 | 10 | 1,048,575 .. 1,048,575 | - | 108,042,271,800 |
| pd 19 | 8 | 524,287 .. 524,287 | - | 39,808,148,832 |
| pd 18 | 11 | 262,143 .. 262,143 | - | 25,091,605,748 |
| pd 17 | 12 | 131,071 .. 131,071 | - | 12,481,128,240 |
| pd 16 | 13 | 65,535 .. 65,535 | - | 6,126,943,784 |
| pd 15 | 14 | 32,767 .. 32,767 | - | 2,968,204,652 |
| pd 14 | 12 | 16,383 .. 16,383 | - | 1,142,383,800 |
| pd 13 | 12 | 8,191 .. 8,191 | - | 508,649,784 |
| pd 12 | 12 | 4,095 .. 4,095 | - | 224,184,888 |
| pd 11 | 12 | 2,047 .. 2,047 | - | 97,564,536 |
| pd 10 | 15 | 1,023 .. 1,023 | - | 52,230,990 |
| pd 9 | 13 | 511 .. 511 | - | 18,973,006 |
| pd 8 | 16 | 255 .. 255 | - | 9,498,112 |
| pd 7 | 17 | 127 .. 127 | - | 4,031,788 |
| pd 6 | 6 | 63 .. 63 | - | 540,192 |
| | | | **sum** | **15,362,385,246,373,707** |

| row D component | operations |
|---|---:|
| half-gcd calls (both tables above) | 15,362,385,246,373,707 |
| driver: the division and the tests after each repetition, the classical Euclid below length 193, the final inversion and scaling, the table of the scales `1/2^a` (4.4.1 item 7) | 5,722,046,827,600 |
| stage bookkeeping 1,000, entry 1 + 11, exit 2, one free 105 | 1,119 |
| **total row D** | **15,368,107,293,202,426** |

The three rows add up to row D. The first two are the half-gcd driver on the normal sequence, `15,362,385,246,373,707 + 5,722,046,827,600 = 15,368,107,293,201,307`.

## Appendix L: the line program `L` (the form of mpjunior92, entry `6c2d1ec9`, its Appendix L; credited)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). The state after round 1 is `A + W B` (2.2: `alpha = A + c_2`, `beta = B`); the round-2 S-box input of lane `i` is `A_i + c_{2,i} + W B_i = B_i (W + E0_i)`, `E0_i = (A_i + c_{2,i}) / B_i` (every `B_i != 0` on the deployed constants). With `x = W + E0_0` lane 0 is `B_0 x` and lane `i` is `B_i (x + e_i)`, `e_i = E0_i - E0_0`: the program starts with `y1 = x + e1`, `y2 = x + e2` (2 additions) and holds lane `i` as `y_i` with the scale `B_i`. Every lane is held as its true value divided by a known nonzero scale: an S-box of a held lane is the true S-box output divided by the fifth power of the scale (3 multiplications), and the fifth powers are folded into the next linear layer, each output lane being held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_i = z0 + a_i z1 + b_i z2 + k_i` (2 multiplications, 3 additions per lane). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling, as in the r = 56 entries `3a1b25b6`, `9fb982e8` and `69e14209`: lane 0 is held as `lambda h0 + gamma`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P` is diagonal at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3 multiplications), `h0 = x5 + n1 h1 + n2 h2`, `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5` (`h0` from the old `h1`, `h2`): 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds, 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 267` at r = 11. Every constant is a closed formula of the deployed constants (the offline derivation of 6.2 prices the derivation of a literal; the 104 constants of L.5 are derived once, offline, by the same rules, at most `104 * (2 * 330 + 40) = 72,800` field operations for the at most two inversions and the products of each, inside the declared cap of 6.2 together with its `136,785`: `209,585 < 1,000,000`; the yukonautominer entry restates this count exactly, with the charges of 6.2 and the output literals, in 6.2: at most `557,346` offline operations in all).

### L.2 Check

At r = 11: `E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x3500821283b01553f2b2d5f2ddc0717c46aa2c81aa81715a9a5e184738501ecf`. The listing of L.6, executed with the constants of L.5, satisfies `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds of `verifier/poseidon.py` at r = 11 at 20 random `W` (20 of 20); `message(W)` is the canonical pair of 2.2 (`tau = W^e`, `(U, V) = Q + tau (a, b)`, `nk = U^e - c_{0,0}`, `rho = V^e - c_{0,1}`). Our builder of L.5 and L.6 (standard library only, from the organizer constants file) gives at r = 9 the `OUTSCALE` of `6c2d1ec9` (`135 + 12 * 9 = 243` operations there).

### L.3 Stage B

The loop of stage B and its charges are those of section 3 except that each evaluation is one execution of `L` (`267` operations) at `c' + s` and `c' - s` (`c' = c + E0_0`, one addition per trial). The `104` constants of L.5 are loaded into `104` of the 256 field registers at the start of each of the `60` cosets (a load and an address operation each, `60 * 2 * 104 = 12,480` per trial); `L` works in 16 further field registers. The values become `g_c / OUTSCALE`, which the normalisation to monic absorbs. Row B: `539,088,909,426,193 - 773,094,113,280 * (447 - 267) + 12,480 + 1 = 399,931,969,048,274`; with the point loop of Appendix B (yukonautominer entry) `399,931,969,048,274 - 97,409,858,273,282 + 7,868,102,989,926 = 310,390,213,764,918`.

### L.4 Code and static data added to the footprint

`L` once, as a subroutine used by stage B: 267 instructions and its 104 constants at 32 bytes, and the call site in the stage-B loop (at most 20 instructions): at most `16 * 267 + 32 * 104 + 16 * 20 = 7,920 < 16,384` bytes (16 bytes per instruction, as in 7(a)); `16,384` bytes are added to the footprint (7(f)).

### L.5 Constants of `L` at r = 11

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
pf_a1 = 0x037577ed6a71de1d465f3d8518d1f119dbad96de108d2d3aa9db569b1677422b
pf_b1 = 0x04ecd93aa23fb93808a40dc2d0ab51a9a809a374b05b073b22a6ee26c88a6b9d
pf_a2 = 0x256ef9b18752bf2e3e9584319b91434e24b2d6508ad8dcde6ab0b6902844d862
pf_b2 = 0x128cb19aca6c9752ae8c44dc3f9a8964f64be33078f7cb83618ef83f373414cf
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x0c5f65c3275ea5ed8f78edbf941f762c3894075080f688e2c08cee29041401f1
p0_n2 = 0x3eacbe2af8539acf733f84cb53ee2d86bd61fa54163052cf3271a9d088d35917
p0_v1 = 0x0d223e0a4d999b551e9f95b31a37434f9c1a30d7b77cc268c925d08b48310d3e
p0_v2 = 0x3e025511fd0332233f39d250251a27ff2d644f4d3e7c03e18dd7125169a20267
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x2137db4f1c4f0c04dd48a49207010e14c0ac1a174788b504d7b949116e088773
p1_n2 = 0x2414d0615a48cbecdea0fdde080b0d4cb4a1a1c7798ca1bd6a0692430d7b8f05
p1_v1 = 0x0508e1d4c0aa0b756a016c8f09f2e5001dda255cf546036ac8eb8579cfa46683
p1_v2 = 0x06551bc0a743033bdf94965064257e3c2620017ab8b95b71d615eedfa428196a
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x1cc1a10775549340e9bee5fe4e7474fc45667bf5e2d1a65c4b4a3401f932f08f
p2_n2 = 0x2fb47b39615c88b4a3476edc80e91cd91e766cf2e3b3c4810b24537e0579106b
p2_v1 = 0x10efc0e18e1d5fe4afcad589ba9bd133a6091f27eea59b257f0d6ceabd546fb1
p2_v2 = 0x2c7a206d9da3ccf5e206b88091c57fa7ac43c7ebb4fa394f5e893c2954239ef9
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x0b00b124b3e00bff6f2336783193f7f81d17f6fd11cde54772f45e446ca9001e
p3_n2 = 0x159ca737e329ed8cbb5215068175aa0fbb3b36042600f32bd5f0c1ecd2930c1b
p3_v1 = 0x16c09caa95461d4228fa6c3b5ad1ae418378d9a053586e9cfacfd50dc6885c6a
p3_v2 = 0x1f0a92b5f369e072256ba85a5933cf6bc3fb130bc4ec65b537b44ce887ef59c1
p4_k = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
p4_n1 = 0x057c98f61db8aa373410a6d8c35f7748b14bd3a77f219ca7459a0f0db52fb049
p4_n2 = 0x1686194c6d815b6681095232d0939ff5952c3ac1c7372e595e17a81055f942a3
p4_v1 = 0x2be99fa065da6a3e1e6c69dfc33bd540722a3a38af18521721404cba6b4b2a97
p4_v2 = 0x3a1dd65e1f2acefddd91036765ea2a7b5a1523060785e155d7cda96ca50e2321
p5_k = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
p5_n1 = 0x3e9379fd9b60435a8b42f77d65d142865ac1b53f04dc56ad8cc2d675d29b9364
p5_n2 = 0x1e4b9ba62cfaef52feb1f429b13861877844c3ce363f64313019f2fefd0920fc
p5_v1 = 0x03b4daad59cf3aa4ddddcd506acce6e8b4a4a3130823e0eb900b8e7090e2955e
p5_v2 = 0x09d9a9f9d1caf083be4fc5a78220ba9e88621f0bf075edf91d15f4402704ebb0
p6_k = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
p6_n1 = 0x1ac5923be14bbda7f2d7709acda5eb19259ec99fd1b21389a3ae38510521dc1b
p6_n2 = 0x0fbfe9efec41333e80b7e5ac9c9ec156dea32923b941476cc878b07f9d94ef3f
p6_v1 = 0x0c8c2782e4b0e708ee66c021e742d20294aaddbf48e63da77ee559191e4ad99d
p6_v2 = 0x0191ebaf124fd3722977f38f983228f468e77d861d6c1830b609f291a4693dd5
p7_k = 0x193745c8d553088262dcb58e17e3468dd24422f6a3987ac69306c8d2935e7ff2
p7_n1 = 0x0759999e06062db68d17ca99a62fd0337608db43a2b86e73d0779aea0b1f66ed
p7_n2 = 0x197da48cf4b9ab9323aa588a825ba5c35c88645394eb82bda7f9bf3663b5a9a0
p7_v1 = 0x0b0f44f575fedb69c57ac7974826680318fe1f561acc580d966dff550d4b992c
p7_v2 = 0x028bcbc163ce48c3397facc793cec9ca79047ff0fb538572681afc267246d3d5
p8_k = 0x35f659b85ed4e1f3c1c3e1f1fdde5ed7f9eb3b2b83d43f106d2416dba5965f7b
p8_n1 = 0x350416d000a04056c225977222aa711d36d883a1194fbac81e422eacb88e17ef
p8_n2 = 0x1ddec2f1aa34c14185ab268292874989ca3871c93ec76d1b47bac21ae85ec4af
p8_v1 = 0x2e38c357b86720bd3accf8cc589bc202e1c14672a2796f1b9e6fb279a35db017
p8_v2 = 0x23c654e1f066a07d6381d34fb48b996bce64146bad402e80a697d2f53d150999
p9_k = 0x1fb04a7de4c56520f2aaf051fc8ec4eab6978daf4ad22c53ef4fde9bf6100f69
p9_n1 = 0x317b5756f7e7e0b2425e09d275ac4d3038a2e55586029ed09cbcc08c96e6d538
p9_n2 = 0x342e5a0ac7a470d5b0857229f326454ce4f99bcf2651fa7024847919d34f561c
p9_v1 = 0x0ce6338dd7e2ff366aec39541e471242241589d44928bf2cc11b7b2a9b66b2c4
p9_v2 = 0x095447395db26b147498dc4bf90d3d4bfa3e40b506c4f130cac3fa0ded968875
p10_k = 0x0194f78e9a984a28533ec9f0ef5d08ac0ef765a3eade233a3b45b21ae5fb06ee
p10_n1 = 0x27afb4fa82aed44a0097017f2af3fd172add2038f5309d5af05b596e537e5ada
p10_n2 = 0x0032328fa7ad3305f72d736345fdeb84858735976fba76bf1d283ea92a68521a
p10_v1 = 0x0061fecba603f333b40a86ac22fcd20b2799fe2635a5be8f3d981c49281afe1e
p10_v2 = 0x05ee567557cfe3f75896e8bc473002173608381fa4a3244c0c3d1ef485cae46c
x_k0 = 0x29b857c576cd718cb2e68af57934ee9a999d07feb6e42715dfc611e7ac31b8f9
x_k1 = 0x250eee9caa53e705d73fe2a716dfb64c79b40344e9bb66f8d45098660e2fa3e3
x_k2 = 0x1c59028d0ddaece3e69264958fe8eed4d375ddc683fc149a540cef21ba4443a8
r60_a0 = 0x2f10fd0373c4b1071bdffc58de8f0d91f9ebaa1bf2314331ff0b478368b6c0eb
r60_b0 = 0x1c760b6914403a2ae6deaae0012e19a8f0507c31b1eeee629aac8f385303652b
r60_k0 = 0x34b954051fdaebc2329b58c270c3fb5558fd9a211232ad376f697ec8b41fc996
r60_a1 = 0x2c6f5d2063a964f3e26ffef0bcb7d9c8ad94b3825d0a04e5d3168d9d6d13e936
r60_b1 = 0x0482b80a1d043488e2a0aa2517fa371432b5308940917515639cd66f1bfd45df
r60_k1 = 0x06cb49aa9eb390615952f65f1fbcdddd775088189b5eb6a984eedb892f01d646
r60_a2 = 0x3d41bd621b89bf8ebd93b9026e775627a56d63662509ad7c4e885fef00345cbe
r60_b2 = 0x02bfe1e190cfe79ab6ee493b3e2200fd908f76bce9eaa27bd64313965c0fb19a
r60_k2 = 0x1a68be8f0f4197799e2a5e3190f775b97a0788b56b3d017621908342ed3f719a
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x228136ca6ce277fa6819b4507eeb87a3da3684978153e40a2e5d4d33d4908bc2
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x059313d6ae493f2f8895c71fab26f10eda7e95978b4c617d72d6d43d2e9e8593
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x3a61fd476148b99ff710cfddf9464c31dc858fea609dceba96dbb115cdb32d96
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x1a50dcbe3e16f27430ca8681795959aa8f0dc7710b85d81115f07278501cf5c8
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x21d7272a9b2e9af66895c1e9ee9d554b759fdfed61a65fbfc3c3af70f3213ed5
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x3df3ac7780a51bd9962ed7e0898582346d2cd41d4a63e7d8456f335bc39e1fcf
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.6 Listing of `L` at r = 11 (267 operations; `x` is input and output)

```
ADD y1, x, e1
ADD y2, x, e2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, r2_a0, z1
MUL m2, r2_b0, z2
ADD s, z0, m1
ADD s, s, m2
ADD x, s, r2_k0
MUL m1, r2_a1, z1
MUL m2, r2_b1, z2
ADD s, z0, m1
ADD s, s, m2
ADD y1, s, r2_k1
MUL m1, r2_a2, z1
MUL m2, r2_b2, z2
ADD s, z0, m1
ADD s, s, m2
ADD y2, s, r2_k2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, pf_a0, z1
MUL m2, pf_b0, z2
ADD s, z0, m1
ADD h0, s, m2
MUL m1, pf_a1, z1
MUL m2, pf_b1, z2
ADD s, z0, m1
ADD h1, s, m2
MUL m1, pf_a2, z1
MUL m2, pf_b2, z2
ADD s, z0, m1
ADD h2, s, m2
ADD u, h0, p0_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p0_n1, h1
MUL m2, p0_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p0_v1, x5
ADD h1, h1, m1
MUL m2, p0_v2, x5
ADD h2, h2, m2
ADD u, h0, p1_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p1_n1, h1
MUL m2, p1_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p1_v1, x5
ADD h1, h1, m1
MUL m2, p1_v2, x5
ADD h2, h2, m2
ADD u, h0, p2_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p2_n1, h1
MUL m2, p2_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p2_v1, x5
ADD h1, h1, m1
MUL m2, p2_v2, x5
ADD h2, h2, m2
ADD u, h0, p3_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p3_n1, h1
MUL m2, p3_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p3_v1, x5
ADD h1, h1, m1
MUL m2, p3_v2, x5
ADD h2, h2, m2
ADD u, h0, p4_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p4_n1, h1
MUL m2, p4_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p4_v1, x5
ADD h1, h1, m1
MUL m2, p4_v2, x5
ADD h2, h2, m2
ADD u, h0, p5_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p5_n1, h1
MUL m2, p5_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p5_v1, x5
ADD h1, h1, m1
MUL m2, p5_v2, x5
ADD h2, h2, m2
ADD u, h0, p6_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p6_n1, h1
MUL m2, p6_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p6_v1, x5
ADD h1, h1, m1
MUL m2, p6_v2, x5
ADD h2, h2, m2
ADD u, h0, p7_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p7_n1, h1
MUL m2, p7_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p7_v1, x5
ADD h1, h1, m1
MUL m2, p7_v2, x5
ADD h2, h2, m2
ADD u, h0, p8_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p8_n1, h1
MUL m2, p8_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p8_v1, x5
ADD h1, h1, m1
MUL m2, p8_v2, x5
ADD h2, h2, m2
ADD u, h0, p9_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p9_n1, h1
MUL m2, p9_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p9_v1, x5
ADD h1, h1, m1
MUL m2, p9_v2, x5
ADD h2, h2, m2
ADD u, h0, p10_k
MUL t2, u, u
MUL t4, t2, t2
MUL x5, t4, u
MUL m1, p10_n1, h1
MUL m2, p10_n2, h2
ADD s, x5, m1
ADD h0, s, m2
MUL m1, p10_v1, x5
ADD h1, h1, m1
MUL m2, p10_v2, x5
ADD h2, h2, m2
ADD x, h0, x_k0
ADD y1, h1, x_k1
ADD y2, h2, x_k2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, r60_a0, z1
MUL m2, r60_b0, z2
ADD s, z0, m1
ADD s, s, m2
ADD x, s, r60_k0
MUL m1, r60_a1, z1
MUL m2, r60_b1, z2
ADD s, z0, m1
ADD s, s, m2
ADD y1, s, r60_k1
MUL m1, r60_a2, z1
MUL m2, r60_b2, z2
ADD s, z0, m1
ADD s, s, m2
ADD y2, s, r60_k2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, r61_a0, z1
MUL m2, r61_b0, z2
ADD s, z0, m1
ADD s, s, m2
ADD x, s, r61_k0
MUL m1, r61_a1, z1
MUL m2, r61_b1, z2
ADD s, z0, m1
ADD s, s, m2
ADD y1, s, r61_k1
MUL m1, r61_a2, z1
MUL m2, r61_b2, z2
ADD s, z0, m1
ADD s, s, m2
ADD y2, s, r61_k2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, r62_a0, z1
MUL m2, r62_b0, z2
ADD s, z0, m1
ADD s, s, m2
ADD x, s, r62_k0
MUL m1, r62_a1, z1
MUL m2, r62_b1, z2
ADD s, z0, m1
ADD s, s, m2
ADD y1, s, r62_k1
MUL m1, r62_a2, z1
MUL m2, r62_b2, z2
ADD s, z0, m1
ADD s, s, m2
ADD y2, s, r62_k2
MUL t2, x, x
MUL t4, t2, t2
MUL z0, t4, x
MUL t2, y1, y1
MUL t4, t2, t2
MUL z1, t4, y1
MUL t2, y2, y2
MUL t4, t2, t2
MUL z2, t4, y2
MUL m1, o_a, z1
MUL m2, o_b, z2
ADD s, z0, m1
ADD x, s, m2
```

## Appendix G: the value-domain Graeffe prefix of stage C (akki-rock05, entry `4cb15141`, its section 4.3G and Appendix G; taken over with credit and charged with the stage-C rows of this package)

### G.1 Method

Notation: `H`, `h = 2^32`, `omega`, `z = 5^h`, `O1`, `O2`, `K = 89` and `n1 = K h = 382,252,089,344` are those of 4.6. `H' = H^2 = <omega^2>` has order `h' = 2^31`, and `-1 = omega^(2^31)` lies in `H'`. In the transform order of 4.6 the first half of a coset `vH` (even exponents) is the coset `vH'` in its own transform order and the second half is `v omega H'`. So the `2K` cosets of `O1` and `O2` are the `4K` cosets `5^k H'` and `5^k omega H'`, `k < 2K`, and the two arrays of `g` on `O1` and `O2` (step 2 of 4.6) hold `g` on `U_0 u omega U_0`, `U_0 = 5^0 H' u ... u 5^(2K-1) H'`.

Definition and lemma. For `f` monic of even degree `m` write `f(X) = E(X^2) + X O(X^2)`; its Graeffe transform `f~(Y) = E(Y)^2 - Y O(Y)^2` satisfies `f~(X^2) = f(X) f(-X)` and is monic of degree `m` with roots the squares of the roots of `f`. `m = 381,469,726,562` is even. Stage C first replaces `g` by `g^(31)`, then runs the steps of 4.6 with the exponent `e' = (p-1)/2^32`, and stage D takes `G = gcd(g^(31), R - 1)`. Lemma (the r = 4 Graeffe entry `31cc7f83`, akki-rock05 `479bd57c`, `4cb15141`): `G` is the product of `(Y - y)` over the distinct `y = S^(2^31)`, `S` a usable root of `g_c`; for if `S_i^(2^31) = u^(2^32)` with `u` in `F_p^*` then `S_i = u^2 xi` with `xi^(2^31) = 1`, so `xi` is in `F_p`, `xi = w^2` with `w^(2^32) = 1` (`2^32 | p - 1`), and `S_i = (u w)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^31) = v^(2^32)`. So `1 <= deg G <= k(c)` when `k(c) >= 1`, `deg G = 0` when `k(c) = 0`, and `G` divides `Y^e' - 1` (squarefree, split); the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Point sets. For a step `t = 0..30` the polynomial `f = g^(t)` (degree `m < n1`) is held by its values on `X_t = U_t u omega U_t`, `U_t = v_0^(t) H' u ... u v_(2K-1)^(t) H'`, `v_k^(0) = 5^k`, `v_k^(t+1) = (v_k^(t))^2`, in the two arrays of step 2 (`U_t` in the first halves of the `2K` cosets of `H`, `omega U_t` in the second halves). The node of a coset `vH'` is `v^(h')`: the nodes of `U_t` are `n_k = z'^(k 2^t)`, `z' = 5^(2^31)`, and those of `omega U_t` are `-n_k`. All `4K` nodes are distinct for every `t <= 31`: the order of `z = z'^2` is divisible by the prime `q1 = 539,204,044,132,271,846,773 > 4K` of 4.6 (`z^((p-1)/q1) != 1`), so the order of `z'` is too, and `(j - k) 2^t` with `0 < |j - k| < 2K` is not divisible by `q1`, so `n_j / n_k` is neither `1` nor `-1`.

One Graeffe step `t -> t + 1`. (i) The Graeffe pass: in a coset `vH'` (its own transform order) `x` and `-x` sit at positions `2i`, `2i + 1`, and `f~(x^2) = f(x) f(-x)` is the value at `x^2` in `v^2 H'^2`, the first half of the coset `v^2 H'` of `H'`, at position `i`; the same over `v omega H'` gives the values at `x^2 omega^2`, its second half. The `n1` outputs, `f~` on `U_(t+1)`, are written in place into the first halves (each coset of `H` whole: first its half `vH'`, outputs at `i < 2^30`, each written after its inputs at `2i`, `2i + 1 >= i`; then its half `v omega H'`, outputs at `2^30 + i`, whose inputs there are already consumed). Charge under 4.2: per output two loads and one store, each with its address operation, and one multiplication, 7, and per four outputs the two pointer updates and the loop control of the loop unrolled by four, 4: 8 per output; 20 per half-coset (with the selection of the piece of 4.6) and 20 per pass: `G_PASS = 8 n1 + 40 (2K) + 20 = 3,058,016,721,892`. (ii) The node set, at run time: the representatives squared, the `4K - 1` kernel values `-1/(r^e + 1)` (one batch inversion), the constants `M(-n_l) = r^(2K l) prod_(k<2K) (1 + r^(k-l))` and `M'(n_i) = r^(i (2K-1)) prod_(k != i) (1 - r^(k-i))` (the nodes are geometric, `n_k = r^k`, so these come from prefix products of the `1 +- r^e`, `|e| < 2K`, in `O(K)` operations, and one batch inversion), the kernel spectrum of the convolution below (this entry: one forward transform of length 384 of the `4K - 1` kernel values; the base formed the spectra of three order-`K` blocks) and the factor tables: at most four times the table row of 4.6 (`4 * 17,741,010 = 70,964,040`), charged `KERNEL = 100,000,000` per change of node set. (iii) One extension from `U_(t+1)` (first halves) to `omega U_(t+1)` (second halves), the extension of lemma 4.7 on the `2K` cosets of `H'`: with `r = z'^(2^(t+1))`, per position `j < 2^31`, `F(-n_l) = M(-n_l) sum_(i<2K) s_i kappa'(l - i)` for `l < 2K`, here `M(Y) = prod_(k<2K) (Y - n_k)`, `s_i = F(n_i) n_i^(-1) / M'(n_i)`, `kappa'(e) = -1/(r^e + 1)`: a Toeplitz matrix `T` of order `2K` applied to the `2K` scaled inputs. Charge `EXT2`: (a) the `2K` inverse inner transforms read the first halves and their first pass writes into the second halves (out of place, so `U_(t+1)` stays for the next Graeffe pass); with the `2K` forward transforms they are column passes of 4.2 run per array at `cnt = K` positions per call, 31 layers in each direction. Per array the `K` inverse and `K` forward 31-layer transforms (`2^31` points each) touch the `K h` elements once per layer, in column passes with the same calls per pass as the `K` forward 32-layer inner transforms of that array in step 2 of 4.6 and one layer fewer (a least-charge split of 31 layers is at most a 32-layer split with one layer removed from one of its passes of at least 3 layers; a pass of fewer layers is charged less; forward and inverse are charged alike in 4.6, `388,828,758,032` per coset each); over the two arrays they are at most the `2K` forward inner transforms of step 2, `46,500,268,736,528`, which is below the inner-transform part of an extension of 4.6, `77,971,377,358,084 - 31,342,796,473,572 = 46,628,580,884,512`, charged here. On top, `4 n1 = 1,529,008,357,376`: the output address of every store of the out-of-place first inverse pass (`n1`) and margin (it covers the piece selection of 4.6 as well); (b) (this entry) `T` is applied as **one cyclic convolution of length `L2 = 3 * 2^7 = 384 >= 4K - 1 = 355`**: the scaled inputs `s_i` in rows `i < 2K`, the kernel vector `k[e] = kappa'(e - 2K)` for `1 <= e <= 4K - 1` (zero elsewhere), and `F(-n_l) = M(-n_l) c[2K + l]` read from the rows `2K + l`, `l < 2K`, of the convolution `c`; the linear indices `2K + l - i` lie in `[1, 4K - 1]`, so no index wraps. The convolution is made per group of `VCNT = 2^10` positions in one group buffer of `384` rows (Good-Thomas map `n -> (n mod 3, n mod 128)`): a pruned radix-3 input stage that reads the `2K` input coefficient rows with their running factors from the second halves (where the out-of-place inverse transforms of (a) leave them), three `ob128` column calls (the seven radix-2 layers of each Good-Thomas row), the product by the kernel spectrum, three inverse `ob128` calls and a pruned inverse radix-3 stage that forms only the rows `2K .. 4K - 1` and writes them with their factors into the same rows of the second halves (after the group's inputs have been read into the buffer), where the forward transforms of (a) take them. Every part is counted in Appendix G.5 under the charges of 4.2: the `ob128` calls at the charge of 4.2 plus the call charge `2 * 128 + 6` of their row bases; the other passes (the radix-3 stages and the spectrum product) with every load and store at 2 (with its address operation), every radix-3 constant loaded at each use, and their position loops written eight positions per pass (4.2). `X_CONV = 35,644,321,566,122` per extension (`93.25` per element of `n1`), in place of the three order-`K` products and the schedule of the base `0c5e9659`, `1.5 GEO + 14 n1 = 52,365,723,961,174` (`137.0` per element). The kernel spectrum of length `384` replaces the three spectra of length `Lx` inside the node-set charge `KERNEL`, which is unchanged; the identity is the Lagrange formula above, and Appendix G.5 checks the counted sequence (pruned radix-3 stages with the formulas that are charged, radix-2 rows, spectrum product, rows `2K + l`) against direct evaluation at toy size; and `KERNEL`: `EXT2 = 83,802,010,808,010` (the base `0c5e9659`: `100,523,413,203,062`). One step `G_PASS + EXT2 = 86,860,027,529,902` (a loop step of 4.6 with `b = 0` is `157,904,481,028,632`); 31 steps `2,692,660,853,426,962`. After the 31st extension `g^(31)` is known on `X_31`.

The prefix, before step 1 of 4.6: its own tables and allocations (the table and allocation rows of 4.6, `17,741,010 + 10,200,557,153`); `g` on `O1` and `O2` into the two arrays exactly as step 2 of 4.6 (`90,282,716,562,658 + 46,500,268,736,528`); the 31 steps; the interpolation of `g^(31)` from its values on the first `K` cosets of `X_31` (geometric nodes `(v_k^(31))^h`, distinct as above; `n1 >= m + 1` points; charged (this entry) as one of the two identical interpolations of step 8 of 4.6, which interpolates `R2` and `g` with the same program, `240,769,248,003,334 / 2 = 120,384,624,001,667`, plus a margin of `10^9` for any per-call set-up, `120,385,624,001,667`, and `KERNEL`) into the array of `g` in the form stage B leaves it; then its arrays and tables are freed. Prefix total `2,949,839,781,025,978` (the base: `3,588,586,879,274,257`). Stage C then runs 4.6 on `g := g^(31)` with `e' = (p-1)/2^32`: the same start `S^v`, `v = 2^35`, and `187` loop steps (45 with `b = 1`), the 218 of 4.6 less its last 31, all with `b = 0` (`(p-1)/2 = 2^31 t`, `t = (p-1)/2^32` odd).

Exactness. Every map is exact (the Graeffe identity, exact inner transforms, the exact Lagrange interpolation at distinct nodes); no premise is added to the time or the memory. The zero test of step 5 of 4.6 concerns `g^(31)`; its bound is 9.2(b) (`delta_C = 2^31 n1 (D - 1) 4 / 2^256 = 2.163e-44`, `2^-145.05`). The `H^2` form is the method of the accepted entry `4cb15141`, whose Appendix G3 checks it at toy size against direct evaluation.

### G.2 Stage F: the scan

Stage E returns a root `y` of `G`, `y = S0^(2^31)` for a usable root `S0 = s0^2`; then `s0^(2^32) = y`. With `t = (p-1)/2^32` (odd; the literal of 6.2(c)) and `u = 2^(-32) mod t`, `a0 = y^u` satisfies `a0^(2^32) = y^(1 + k t) = y`, because `y^t = s0^(2^32 t) = s0^(p-1) = 1`. The solutions of `s^(2^32) = y` are `a0 eta^i`, `i < 2^32`, where `eta = 5^t` (the literal `5^t R` of 6.2(b)) has order `2^32` (`5^((p-1)/2) != 1`, 4.6); `eta^(2^31) = -1`, so `i < 2^31` covers every solution up to sign, and `F(c + s) = F(c - s)` does not depend on the sign. The scan evaluates `F(c + s)` and `F(c - s)` for `s = a0 eta^i`, `i = 0, 1, ...`, and stops at the first equality; it reaches `+-s0` at the latest, and any `s != 0` with `F(c + s) = F(c - s)` gives a collision by 2.4 (stage G verifies it). `a0 = y^u` is computed as 32 successive powers by the literal `(t+1)/2` of 6.2(c) (`(t+1)/2 = 2^(-1) mod t`, so `((t+1)/2)^32 = u mod t`): each power has 222 bits, 46 of them 1 (one squaring per bit after the first, one multiplication per 1 after the first), field operations at 10 (the stage-F rule of section 6) and 3 per bit step, with its loop 3: `3,329` per power, `106,528` for the 32, charged with the loads of the literals `110,000`. The two values are computed by the line program `L` of Appendix L: `L(x) = F(x - E0_0) / OUTSCALE`, so with `c' = c + E0_0` (one addition, 10) `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`; before the scan the `104` constants of `L` are loaded into the field registers again (a load and an address operation each, `208`), and `L` runs in the field registers as in L.3. Per candidate, at the stage-F rule: `s := s eta` (10), `c' + s` and `c' - s` (20), two executions of `L` at `267` operations plus 2 each (the call and the return; 538), the comparison of the two values and its branch (10), the loop (3), a move (10): `591`, charged `600`; at most `2^31` candidates. Row F `47,012 + 110,000 + 218 + 2^31 * 600 = 1,288,490,346,030`; the square root and the back-maps of section 6 stay charged, and the back-maps take `W1 = c + s`, `W2 = c - s`.

### G.3 Memory

The prefix runs at the entry of stage C. Its two arrays of `n1` words are pool blocks (more than `2^28` bytes, 7(b)), each in the two pieces of the array of `g` (`9,208,409,882,688` and `3,023,656,976,448` bytes with their headers, `12,232,066,859,136` in all), taken at the start of the prefix and freed, last allocated first, before step 1 of 4.6. Our counting program (section 11) gives the pool at the entry of stage C: the twiddle table at the bottom, the two pieces of the array of `g` at the top and no free block, the two ends summing to `12,300,786,335,936` bytes. The allocator of 4.2 merges a freed block with its free neighbours and with the unused middle, so the frees restore that state exactly (we ran the allocator of 7(b) on that state with the two arrays taken and freed: the state is restored), and the rest of the allocation sequence of 7(b) is unchanged. While the two arrays are live the two ends sum to `12,300,786,335,936 + 2 * 12,232,066,859,136 = 36,764,920,054,208` bytes, below the pool extent of stage C (`48,996,986,913,216`, with its arrays `R1`, `R2` and `G1` on the same entry state) and the capacity of 7(b) (`49,331,131,721,536`, stage D): the pool and the arena are unchanged. New and counted on top, without crediting any reuse of slab slots (term (g) of section 7): the code of the Graeffe pass, the node set, the extension (three-product in the base, one convolution in this entry) and the scan, `32,768` bytes; the three group buffers (staging, convolution, outputs), each of the size of the group buffer of 4.6, `2^10 * 3 * 2^7` words, `12,582,912` bytes (a slab slot of `2^24` bytes); the three kernel spectra of length `Lx = 3 * 2^6` (a slot of `2^13` bytes each); the four node-set arrays (the representatives, the kernel values, the constants `M(-n_l)` and `1/M'(n_i)`; at most `4K` words each, a slot of `2^14` bytes each) and a factor table of at most `30 K` words (a slot of `2^17` bytes): `32,768 + 3 * 2^24 + 3 * 2^13 + 4 * 2^14 + 2^17 = 50,585,600` bytes. Footprint `49,337,555,056,092 + 50,585,600 = 49,337,605,641,692` bytes `= 2^45.4877529`, claimed as `memory_log2_bytes = 45.48776` (unchanged; with term 7(h) of the yukonautominer entry `49,337,605,723,612` bytes, the same claim). (This entry.) The one-convolution extension of G.1 (iii)(b) needs one group buffer of `384 * 2^10` words (`12,582,912` bytes, a slab slot of `2^24`) and one kernel spectrum of `384` words (a slot of `2^14`) in place of the three group buffers and three spectra listed above: with the code, the node-set arrays and the factor table its slab area is `32,768 + 2^24 + 2^14 + 4 * 2^14 + 2^17 = 17,022,976` bytes, below the `50,585,600` of term (g), which is kept as the charged figure; the footprint and `memory_log2_bytes` are unchanged.

### G.4 Ledger

| item | operations |
|---|---:|
| `G_PASS = 8 n1 + 40 (2K) + 20` | 3,058,016,721,892 |
| (a) inner transforms, bound `T_EXT`, + `4 n1` | 46,628,580,884,512 + 1,529,008,357,376 |
| (b) one cyclic convolution of length 384, `X_CONV` (G.5; this entry, was `1.5 GEO` + `14 n1` = 47,014,194,710,358 + 5,351,529,250,816) | 35,644,321,566,122 |
| `KERNEL` (node set) | 100,000,000 |
| `EXT2` | 83,802,010,808,010 |
| one step `G_PASS + EXT2` | 86,860,027,529,902 |
| 31 steps | 2,692,660,853,426,962 |
| tables, allocations, `g` on `O1` and `O2`, interpolation of `g^(31)` (half of step 8, plus `10^9`) and its `KERNEL` | 17,741,010 + 10,200,557,153 + 90,282,716,562,658 + 46,500,268,736,528 + 120,385,624,001,667 + 100,000,000 |
| prefix total | 2,949,839,781,025,978 |
| row C: `35,149,528,400,345,476 - 31 * 157,904,481,028,632 + 2,949,839,781,025,978` | 33,204,329,269,483,862 |
| row F: `47,012 + 110,000 + 218 + 2^31 * 600` | 1,288,490,346,030 |
| `N_max = 50,917,585,013,193,682 - 35,149,528,400,345,476 - 47,012 + 33,204,329,269,483,862 + 1,288,490,346,030 - 97,409,858,273,282 + 7,868,102,989,926` (the last two terms: row B with the point loop of Appendix B, yukonautominer entry; without them `48,973,674,372,631,086`) | 48,884,132,617,347,730 |
| `time_log2 = ceil_5(log2(N_max / 447))`, `log2 = 46.6360847514` | 46.63609 |


### G.5 The one-convolution extension of the prefix: exact count and toy check (this entry)

**Algorithm, per group of `VCNT = 2^10` positions** (`2^21` groups over the `h' = 2^31` positions of a coset of `H'`; one group buffer of `L2 = 384` rows of `VCNT` words; row `a * 128 + b` holds the convolution index `n` with `n = a mod 3` and `n = b mod 128`, the Good-Thomas map `384 = 3 * 128`, so there are no twiddles between the two factors). Notation: `w` is the cube root of unity of the 3-point transforms `X[k] = sum_a x[a] w^(a k)`.

1. *Inputs and forward radix-3.* For each `b < 128`, one call over the `VCNT` positions reads the input rows `n in {b, b + 128}` with `n < 2K = 178`: two rows for `b < 50`, one for `b >= 50`. Rows `n >= 2K` are zero and are not read. The rows come from the second halves, where the out-of-place inverse transforms of (iii)(a) leave the coefficients. Each value is multiplied by the running factor of its row, and the factor is advanced: the factor of row `i` at position `j` is `c_i rho_i^j`, the constant and step of lemma 4.7 for the node `n_i`. The call then makes the 3-point transform of the column, with only the inputs at the positions `S = {n mod 3}` present, by these formulas:
   - `S = {0}`: the value itself, 0 operations.
   - `S = {a}`, `a != 0`: `x w^a` and `x w^(2a)`, 2 multiplications.
   - `S = {0, a}`: `x0 + xa`, `x0 + w^a xa` and `x0 + w^(2a) xa`, 5 operations.
   - `S = {1, 2}`: `t1 = w x1`, `t2 = w^2 x2`, `X0 = x1 + x2`, `X1 = t1 + t2` and `X2 = -(X0 + X1)` (because `1 + w + w^2 = 0`), 6 operations.

   Every constant `w^e` is loaded at each use with its address (2). The three outputs are stored in the group buffer. Per position, each load and store is 2 (with its address operation), each input row costs 2 field operations (factor product and factor update), and the transform and its constants are as above. Per call:
   - the row bases (2 each);
   - per input row, its factor and step loaded and stored back with their addresses (8) and the piece selection of 4.6 (2);
   - 15 for the call and set-up;
   - the position loop written eight positions per pass (4.2): `3 * 128 + 1 + 2 = 387`.
2. *Forward radix-2.* For each Good-Thomas row `a < 3`, one `ob128` column call makes the seven layers of the 128-point transform, with its 127 twiddles in registers. It is charged `269 + 1602 cnt` (4.2), plus the call charge of its 128 row bases, `2 * 128 + 6`.
3. *Product by the kernel spectrum.* One call per row, 384 calls. Per call: its row base (2), the spectrum word with its address (2) and set-up (6); the kernel `kappa'` does not depend on the position, so its spectrum is one word per row. The position loop is written eight per pass (387). Per position: a load (2), a multiplication and a store (2).
4. *Inverse radix-2.* As in 2, three `ob128` calls.
5. *Inverse radix-3 and outputs.* For each `b < 128`, one call forms only the wanted rows `n in [2K, 4K)`. These are `n = b + 256` for `b < 100` and `n = b + 128` for `b >= 50`, so `b < 50` and `b >= 100` have one wanted row, `50 <= b < 100` have two, and `n = b` is never wanted. The output at the position `a = n mod 3` is `Y0 + Y1 + Y2` when `a = 0` (2 operations) and `Y0 + w^(-a) Y1 + w^(-2a) Y2` otherwise (4 operations and two constants loaded at their use, 4). Per position:
   - 3 loads (2 each);
   - the wanted outputs;
   - per output, the product by its running factor and the factor update (2) and the store (2). The factor carries `M(-n_l)`, `1/384` and the factor of the forward inner transform that follows.

   Per call: the row bases, per output row its factor and step (10, as in 1), 15, and the loop of eight per pass (387). The outputs go to the same rows of the second halves as the inputs; every input of the group is read into the buffer before any output of the group is written.
6. Per group, 20 of set-up and 3 of loop. Per extension:
   - the running factors of the `2K` input and `2K` output rows reset from their base table, `2 (7 * 2K + 2)`;
   - the loop exit (2);
   - a margin of 1,000.

The `2K` inverse and `2K` forward inner transforms of (iii)(a), the Graeffe pass and `KERNEL` are unchanged. Only the `ob128` calls use the base-plus-index exception of 4.2 for their data loads and stores.

**Count** (`xconv_count.py`, below; its output; the yukonautominer entry adds the stage-B point loop of Appendix B, which changes row B and `N_max`):

```text
I   inputs with factors, forward radix-3                   2,366,552
II  forward radix-2 (3 x ob128)                            4,922,937
III product by the kernel spectrum                         2,118,528
IV  inverse radix-2 (3 x ob128)                            4,922,937
V   inverse radix-3, outputs with factors                  2,665,560
group control                                                     23
group total                                               16,996,537
per position 16598.181;  per element of n1 93.248;  GEO per element 81.995
X_CONV (one extension)                            35,644,321,566,122
base (b) + (c)                                    52,365,723,961,174
EXT2 83,802,010,808,010   one step 86,860,027,529,902
interpolation of g^(31) 120,385,624,001,667
prefix total 2,949,839,781,025,978
row C 33,204,329,269,483,862
stage-B point loop 7,868,102,989,926 (was 97,409,858,273,282)
row B 310,390,213,764,918
N_max 48,884,132,617,347,730
log2(N_max / 447) = 46.6360847514  claimed 46.63609
normalized = 72.12385
```

Every number is a closed integer count of the items above; nothing is estimated. The new row C and `N_max` replace the base's (b) + (c) by `X_CONV`, and the whole of step 8 by half of it plus `10^9`. The yukonautominer entry also replaces the stage-B loop of row B by the point loop of Appendix B (`- 97,409,858,273,282 + 7,868,102,989,926`, printed by the program). Everything else is the base's ledger.

**Toy check** (`toy_xconv.py`, below). It draws a random `F` of degree `< 2K`, random geometric nodes `n_k = r^k` and the kernel `kappa'(e) = -1/(r^e + 1)`. It then runs the counted sequence 1-5 with `L2 = 3 * 2^s >= 4K - 1`:
- the Good-Thomas map;
- the forward 3-point stage on only the present inputs, by the four formulas of 1;
- the radix-2 rows;
- the spectrum product;
- the inverse radix-2 rows;
- the inverse 3-point stage forming only the rows `2K .. 4K - 1`, by the formulas of 5.

The result `F(-n_l)`, for every `l < 2K`, is compared with direct evaluation over the Pallas field for `(K, s) = (1, 1), (2, 2), (3, 2), (5, 3), (6, 3), (11, 4), (12, 4), (22, 5), (23, 5)`. From `(K, s) = (6, 3)` on, every input pattern `S` of 1 occurs, as it does at `(89, 7)`. It prints `ok`.

```python
# xconv_count.py -- Appendix G.5: exact count of the one-convolution extension X_CONV of the
# Graeffe prefix at r = 11 and of the ledger that uses it (standard library only).
from decimal import Decimal, getcontext
getcontext().prec = 60

K = 89                      # cosets of H per point set (4.6)
h = 2**32
n1 = K * h                  # 382,252,089,344
hp = 2**31                  # positions of a coset of H' = H^2
VCNT = 2**10                # positions per group
GROUPS = hp // VCNT         # 2^21
L2 = 3 * 2**7               # convolution length 384 >= 4K - 1 = 355
NIN = 2 * K                 # input rows  i < 2K          (178)
OUT_LO, OUT_HI = 2 * K, 4 * K  # output rows 2K + l, l < 2K (178 .. 355)
assert L2 >= 4 * K - 1 and OUT_HI <= L2

# ---- per-group charges (rules of 4.2 and of G.5) ----
# Outside the named kernels of 4.2 (here: stages I, III and V) every load and store is 2 (with its address
# operation), the position loop is charged by the eight-per-pass rule of 4.2 (LOOP8 per call), and every
# radix-3 constant is loaded at each use (2).
LS = 2          # a load or store with its address operation
LOOP = 0        # the position loops of I, III and V are written eight positions per pass (4.2): charged per call, LOOP8
LOOP8 = 3 * (VCNT // 8) + 1 + 2     # 3 per pass of eight, 1 for the bound, 2 when the loop is left (VCNT is a multiple of 8)
CONST = 2       # a radix-3 constant loaded at its use, with its address

def row_base(nrows):
    return 2 * nrows                    # 2 operations per row base formed once per call

def fwd3_cost(S):
    """field operations and constant loads of the forward 3-point transform X[k] = sum_a x[a] w^(a k)
    over the inputs at the positions S (the others zero), all three outputs formed."""
    S = tuple(sorted(S))
    if S == (0,):
        return 0, 0                     # X[k] = x
    if len(S) == 1:
        return 2, 2                     # x w^a, x w^(2a)
    if S in ((0, 1), (0, 2)):
        return 5, 2                     # x0 + x_a; x0 + w^a x_a; x0 + w^(2a) x_a
    if S == (1, 2):
        return 6, 2                     # t1 = w x1, t2 = w^2 x2, X0 = x1 + x2, X1 = t1 + t2, X2 = -(X0 + X1)
    raise AssertionError(S)

def inv3_cost(A):
    """field operations and constant loads to form y[a] = sum_k Y[k] w^(-a k) for the wanted a in A
    (the factor 1/3 is in the output factors)."""
    f = c = 0
    for a in A:
        if a == 0:
            f += 2
        else:
            f += 4; c += 2
    return f, c

# Stage I: inputs with factors + forward radix-3 (Good-Thomas), one call per b < 128.
def stage_I():
    tot = 0
    for b in range(128):
        rows_in = [n for n in (b, b + 128, b + 256) if n < NIN]
        nin = len(rows_in)
        f, c = fwd3_cost({n % 3 for n in rows_in})
        call = row_base(nin + 3) + 10 * nin + 15 + LOOP8        # bases; factor+step load/store back (8) + piece (2) per input row; call and loop set-up/exit
        # loads with factors (product and factor update), the transform, its c constants loaded at each use, 3 stores, loop
        pos = nin * LS + 2 * nin + f + c * CONST + 3 * LS + LOOP
        tot += call + VCNT * pos
    return tot

# Stage II / IV: radix-2, 7 layers on each Good-Thomas row of 128 points: one ob128 column call each
OB128_CALL = 269 + (2 * 128 + 6)        # kernel constant of 4.2 plus the call charge 2 * 2^k + 6 (row bases)
OB128_POS = 1602
def stage_ob128():
    return 3 * (OB128_CALL + VCNT * OB128_POS)

# Stage III: product by the kernel spectrum, one call per row (the spectrum word is a constant of the row)
def stage_III():
    call = 2 + LS + 6 + LOOP8           # row base, spectrum load with address, call/loop set-up
    pos = LS + 1 + LS + LOOP            # load, multiplication, store, loop
    return L2 * (call + VCNT * pos)

# Stage V: inverse radix-3 (only the needed outputs) + outputs with their factors
def stage_V():
    tot = 0
    for b in range(128):
        outs = [n for n in (b, b + 128, b + 256) if OUT_LO <= n < OUT_HI]
        nout = len(outs)
        assert nout in (1, 2)
        f, c = inv3_cost([n % 3 for n in outs])
        call = row_base(3 + nout) + 10 * nout + 15 + LOOP8
        pos = 3 * LS + f + c * CONST + nout * (2 + LS) + LOOP   # 3 loads, transform, constants, per output factor product + update + store, loop
        tot += call + VCNT * pos
    return tot

GROUP_CTRL = 20 + 3
parts = {
    'I   inputs with factors, forward radix-3': stage_I(),
    'II  forward radix-2 (3 x ob128)': stage_ob128(),
    'III product by the kernel spectrum': stage_III(),
    'IV  inverse radix-2 (3 x ob128)': stage_ob128(),
    'V   inverse radix-3, outputs with factors': stage_V(),
    'group control': GROUP_CTRL,
}
group = sum(parts.values())
PER_EXT = 2 * (7 * NIN + 2) + 2 + 1000      # running-factor resets of the 2K input and 2K output rows, loop exit, margin
X_CONV = GROUPS * group + PER_EXT

# ---- base quantities (proof.md 4.6, G.4) ----
GEO = 31342796473572
B_PLUS_C_BASE = 47014194710358 + 5351529250816
T_EXT_PLUS = 46628580884512 + 1529008357376     # (a), unchanged
KERNEL = 100000000
G_PASS = 3058016721892
STEP8 = 240769248003334
INT1 = STEP8 // 2 + 10**9                         # one of the two interpolations of step 8, plus margin
EXT2 = T_EXT_PLUS + X_CONV + KERNEL
STEP = G_PASS + EXT2
PREFIX = 17741010 + 10200557153 + 90282716562658 + 46500268736528 + INT1 + KERNEL + 31 * STEP
ROWC_46 = 35149528400345476
LOOP0 = 157904481028632
ROWC = ROWC_46 - 31 * LOOP0 + PREFIX
NMAX_BASE = 49612421470879365
ROWC_BASE = 33843076367732141
NMAX = NMAX_BASE - ROWC_BASE + ROWC
# yukonautominer entry: the stage-B point loop on root tables (proof.md Appendix B, the closed form of root_loop.py):
# row B loses the loop of the base (252 per point and 2) and gains nest(60, [6, 5, 5, 5, 5, 5]) at 20 per point
def nest(kappa, digits, inner=20):
    tot, it = 4 + kappa * 5 + 2, kappa
    tot += 3 * it * 9 + 2 * it; it *= 3
    for l, d in enumerate(digits):
        m = it * 2 ** d
        tot += m * (inner if l == len(digits) - 1 else 9) + 2 * it
        it = m
    return tot
B_LOOP_BASE = 252 * 60 * 6442450944 + 2
B_LOOP = nest(60, [6, 5, 5, 5, 5, 5])
ROWB_BASE = 399931969048274
ROWB = ROWB_BASE - B_LOOP_BASE + B_LOOP
NMAX = NMAX - B_LOOP_BASE + B_LOOP
C11 = 447

def ceil5(x):
    q = (x * 100000).to_integral_value(rounding='ROUND_CEILING')
    return q / 100000

if __name__ == '__main__':
    for k, v in parts.items():
        print(f'{k:45s} {v:>22,}')
    print(f'{"group total":45s} {group:>22,}')
    print(f'per position {Decimal(group) / VCNT:.3f};  per element of n1 {Decimal(X_CONV) / n1:.3f};  GEO per element {Decimal(GEO) / n1:.3f}')
    print(f'X_CONV (one extension)                        {X_CONV:>22,}')
    print(f'base (b) + (c)                                {B_PLUS_C_BASE:>22,}')
    print(f'EXT2 {EXT2:,}   one step {STEP:,}')
    print(f'interpolation of g^(31) {INT1:,}')
    print(f'prefix total {PREFIX:,}')
    print(f'row C {ROWC:,}')
    print(f'stage-B point loop {B_LOOP:,} (was {B_LOOP_BASE:,})')
    print(f'row B {ROWB:,}')
    print(f'N_max {NMAX:,}')
    t = (Decimal(NMAX) / C11).ln() / Decimal(2).ln()
    print(f'log2(N_max / 447) = {t:.10f}  claimed {ceil5(t)}')
    print(f'normalized = {ceil5(t) + Decimal("45.48776") - 20}')
```

```python
# toy_xconv.py -- Appendix G.5: toy-size check of the one-convolution extension of the Graeffe prefix
# (standard library only). For random F of degree < 2K, geometric nodes n_k = r^k (k < 2K) and the
# kernel kappa'(e) = -1/(r^e + 1), it computes F(-n_l), l < 2K, as M(-n_l) * c[2K + l], where c is the
# cyclic convolution of length L2 = 3 * 2^s >= 4K - 1 of the inputs s_i (rows i < 2K) with the kernel
# vector k[e] = kappa'(e - 2K) (1 <= e <= 4K - 1, zero elsewhere), made by the Good-Thomas map
# n -> (n mod 3, n mod 2^s): a 3-point transform per column b (with the pruned inputs of the count:
# only rows n < 2K are read) and a 2^s-point radix-2 transform per row, the product by the spectrum,
# the inverse transforms, and only the rows 2K .. 4K - 1 formed. Checked against direct evaluation.
import random

p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001

def inv(a):
    return pow(a, p - 2, p)

def root(order):
    # 5 generates a subgroup containing every root of order 3 * 2^a, a <= 32
    assert (p - 1) % order == 0
    w = pow(5, (p - 1) // order, p)
    return w

def dft(vec, w):
    n = len(vec)
    return [sum(vec[j] * pow(w, j * k, p) for j in range(n)) % p for k in range(n)]

def fwd3_pruned(col, S, w):
    """the forward 3-point transform X[k] = sum_a x[a] w^(a k) with the inputs at the positions S only,
    by exactly the formulas charged in G.5 (xconv_count.fwd3_cost)."""
    S = tuple(sorted(S))
    if S == (0,):
        x = col[0]; return [x, x, x]
    if len(S) == 1:
        a = S[0]; x = col[a]; return [x, x * pow(w, a, p) % p, x * pow(w, 2 * a, p) % p]
    if S in ((0, 1), (0, 2)):
        a = S[1]; x0, xa = col[0], col[a]
        return [(x0 + xa) % p, (x0 + pow(w, a, p) * xa) % p, (x0 + pow(w, 2 * a, p) * xa) % p]
    if S == (1, 2):
        t1, t2 = w * col[1] % p, w * w % p * col[2] % p
        X0 = (col[1] + col[2]) % p; X1 = (t1 + t2) % p
        return [X0, X1, (-(X0 + X1)) % p]
    raise AssertionError(S)

def inv3_one(Y, a, w):
    # y[a] = sum_k Y[k] w^(-a k) (the factor 1/3 goes into the output factor)
    if a == 0:
        return (Y[0] + Y[1] + Y[2]) % p
    wi = inv(w)
    return (Y[0] + pow(wi, a, p) * Y[1] + pow(wi, 2 * a, p) * Y[2]) % p

def gt_conv(x, kern, s, nin, outs):
    """cyclic convolution of length 3 * 2^s by the counted sequence: pruned forward radix-3 on the input
    rows n < nin, radix-2 rows, spectrum product, inverse radix-2 rows, inverse radix-3 forming only the
    rows in outs. The kernel spectrum is computed once (full transforms)."""
    L2 = 3 * 2 ** s
    R = 2 ** s
    w3, wR = root(3), root(R)
    def fwd_full(v):
        A = [[0] * R for _ in range(3)]
        for n in range(L2):
            A[n % 3][n % R] = v[n]
        for b in range(R):
            col = dft([A[a][b] for a in range(3)], w3)
            for a in range(3):
                A[a][b] = col[a]
        return [dft(A[a], wR) for a in range(3)]
    Kf = fwd_full(kern)
    # stage I: pruned forward radix-3 per column b
    A = [[0] * R for _ in range(3)]
    for b in range(R):
        rows = [n for n in range(b, L2, R) if n < nin]
        col = [0, 0, 0]
        for n in rows:
            col[n % 3] = x[n]
        X = fwd3_pruned(col, {n % 3 for n in rows}, w3) if rows else [0, 0, 0]
        for a in range(3):
            A[a][b] = X[a]
    # stages II-IV
    A = [dft(A[a], wR) for a in range(3)]
    A = [[A[a][b] * Kf[a][b] % p for b in range(R)] for a in range(3)]
    A = [dft(A[a], inv(wR)) for a in range(3)]
    # stage V: only the wanted rows
    out = {}
    for b in range(R):
        Y = [A[a][b] for a in range(3)]
        for n in range(b, L2, R):
            if n in outs:
                out[n] = inv3_one(Y, n % 3, w3) * inv(L2) % p
    return out

def check(K, s, seed):
    rnd = random.Random(seed)
    L2 = 3 * 2 ** s
    assert L2 >= 4 * K - 1
    F = [rnd.randrange(p) for _ in range(2 * K)]
    ev = lambda x: sum(c * pow(x, i, p) for i, c in enumerate(F)) % p
    r = rnd.randrange(2, p)
    nodes = [pow(r, k, p) for k in range(2 * K)]
    assert len(set(nodes) | set((-n) % p for n in nodes)) == 4 * K
    def M(y):
        out = 1
        for n in nodes:
            out = out * (y - n) % p
        return out
    def Mp(i):
        out = 1
        for k, n in enumerate(nodes):
            if k != i:
                out = out * (nodes[i] - n) % p
        return out
    sv = [ev(nodes[i]) * inv(nodes[i]) % p * inv(Mp(i)) % p for i in range(2 * K)]
    kap = lambda e: (-inv((pow(r, e, p) if e >= 0 else inv(pow(r, -e, p))) + 1)) % p
    x = sv + [0] * (L2 - 2 * K)
    kern = [0] * L2
    for e in range(1, 4 * K):
        kern[e] = kap(e - 2 * K)
    c = gt_conv(x, kern, s, 2 * K, set(range(2 * K, 4 * K)))
    for l in range(2 * K):
        assert M((-nodes[l]) % p) * c[2 * K + l] % p == ev((-nodes[l]) % p), (K, s, l)
    return True

if __name__ == '__main__':
    for K, s, seed in [(1, 1, 1), (2, 2, 2), (3, 2, 3), (5, 3, 4), (6, 3, 5), (11, 4, 6), (12, 4, 7), (22, 5, 8), (23, 5, 9)]:
        check(K, s, seed)
    print('ok')
```

## Appendix B: the stage-B point loop on root tables (yukonautominer entry; the method of mpjunior92 `1ac48175`, in the coset form of Jbenisek's accepted r = 17 entry `f1b19101` Appendix B, as in our r = 9, 10, 12, 13, 15 and 20 entries)

Layout (section 3, 4.2): coset `k < kappa = 60` fills the transform input `k` of `B = 3 n` points, `n = 2^31`, and stores the value at `s_{k,i} = v_k zeta^i` (`v_k = 2^k`) at position `row * n + rev_31(i mod n)`, `row = i mod 3` (the layout of `f1b19101` Appendix B, the same sources; the loop text of section 3 is the same); the inputs of the cosets follow each other. The loop of `5b44b76b` ran over `(k, i)` and paid per point the two point additions, one subtraction, one multiplication by `1/(2 s_{k,i})`, the two recurrences, the store with its address 2, the calls 10 (the two evaluations, the index routine, the row counter), the index routine `12 + 7 * 31 + 2 = 231` and the loop control 3: 252 per point (the itemisation of `f1b19101` Appendix B for this loop), `252 kappa B + 2 = 97,409,858,273,282`.

Here the positions are visited in storage order: coset `k`, then `row` (3), then `j` in `[0, n)` by the six digits of `j` (6, 5, 5, 5, 5, 5 bits, high digit outermost). By the Chinese remainder theorem `i = (row * e3 + k2 * en) mod B` with `k2 = rev_31(j)`, `e3 = 0 mod n`, `e3 = 1 mod 3`, `en = 0 mod 3`, `en = 1 mod n`, so `zeta^i = +/- zeta^(row e3) * (zeta^en)^(k2)` (`zeta^B = -1`), and the stored value is the same for both signs (section 3: `(F(c + s) - F(c - s)) / (2 s)` is even in `s`). `(zeta^en)^(rev_31(j))` is the product over the digits `x_l` of `j` of the table entries `T_l[x_l] = (zeta^en)^(rev_(d_l)(x_l) * 2^(31 - o_l - d_l))` (`o_l` the bit offset of digit `l`), and `1/(2s)` the product of the inverse tables with the row constant `1/(2 zeta^(row e3))` and `w_k = 1/v_k`. Per trial `c' = c + E0_0` and the start pointer 2 and `v_0 = w_0 = 1` 2; per coset `v_(k+1) = v_k + v_k`, `w_(k+1) = w_k / 2` (a product by the literal `1/2`, held in a field register) and the loop control: 5; per row the two row constants loaded with their addresses and multiplied by `v_k`, `w_k`, with the loop control: 9; each outer digit level loads two entries and forms two products (9 with its loop control); the innermost iteration is the 20 of section 3 (the two calls of `L` at 2 each; `f1b19101` charges 18 with the calls at 1); every loop exit 2. The loads of the 104 constants of `L` at each coset are charged in row B as before (L.3, `12,480`). Tables: `64 + 5 * 32 = 224` entries and their inverses and 6 row constants, `454` words, computed offline (6.2). Registers: the partial products `s`, `u` of its seven levels (rows and six digits), `v_k`, `w_k`, `c'`, the literal `1/2`, the two loaded table entries and the held first output of `L` (at most 23 field registers) beside the 16 working registers of `L` and its 104 constants: at most 143 of the 256 field registers (4.2, 7(d)); a loop counter and two table bases per level and the store pointer in the 131 integer registers. Code and static data (7(h), `65,536` bytes): the point loop (at most 400 instructions of at most 16 bytes, `6,400`), the 454 table words and the literal `1/2` (`14,560`), with the literals of `L` loaded as in L.3: well below `65,536`.

Levels and total: the program below prints the closed form `nest(60, [6, 5, 5, 5, 5, 5]) = 7,868,102,989,926` (was `97,409,858,273,282`). It executes the nest with an operation counter on plans of `3 * 2^a` points with several cosets (`a = 6, 7, 8`, 2 to 5 cosets, `v_k = 2^k`), asserts at every position `s^2 = (v_k zeta^i)^2` against the base layout and `2 s u = 1`, checks that the counter equals the closed form, and reproduces the published total of `f1b19101` Appendix B (`107,545,495,681,159,510`, at its 18 per point, `kappa = 925186`, digits 7, 8, 8, 8). Row B: `399,931,969,048,274 - 97,409,858,273,282 + 7,868,102,989,926 = 310,390,213,764,918` (section 6, L.3; the program of G.5 prints it). Output of `python3 root_loop.py`:

```
plan 2 cosets of 3 * 2^6, digits [2, 2, 2]: 9086 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 3 cosets of 3 * 2^7, digits [3, 2, 2]: 27126 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 4 cosets of 3 * 2^8, digits [2, 3, 3]: 66358 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 5 cosets of 3 * 2^7, digits [1, 3, 3]: 41576 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
closed form at 18 per point, kappa = 925186, digits [7, 8, 8, 8] (accepted r = 17 entry f1b19101): 107545495681159510
closed form at 20 per point, kappa = 60, digits [6, 5, 5, 5, 5, 5] (this entry, r = 11): 7868102989926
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
    print('closed form at 20 per point, kappa = 60, digits [6, 5, 5, 5, 5, 5] (this entry, r = 11): %d' % nest(60, [6, 5, 5, 5, 5, 5]))
```

Offline count of 6.2: the program below (`count_offline.py`, beside `line_program.py`, our builder of `L` from the organizer constants file, which checks it against the reference rounds) runs the construction of the literals of `L` on a counting field type (every addition, subtraction and multiplication one field operation; `x^e` by square-and-multiply, the bit steps reported apart), then the root tables (`zeta = 5^((p-1)/(2B))`, `zeta^en`, the six digit bases by squarings, their powers by successive products, the row constants, one batch inversion of the 227 values). At r = 11 it prints the `E0_0` and `OUTSCALE` of L.2. Output of `python3 count_offline.py orchard-pallas-constants.json 11`:

```
constants 104 field ops 36791 inversions 108 square-and-multiply bit steps 27520
check E0_0 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff OUTSCALE 0x3500821283b01553f2b2d5f2ddc0717c46aa2c81aa81715a9a5e184738501ecf
root tables: 224 entries and 3 row values 2 zeta^(row e3), 227 values inverted, field ops 1699, bit steps 537
L literals: 4 * 36791 + 3 * 27520 + 105 * 324 (output) = 263744
root tables: 4 * 1699 + 3 * 537 + 454 * 324 (output) = 155503
new offline work, with at most 900 for the word operations of e3, en: 420147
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

`line_program.py` (imported by `count_offline.py`; `python3 line_program.py orchard-pallas-constants.json 11` asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` at 100 random `W` for r = 0, 1, 3, 7, 10, 11 with `135 + 12 r` operations):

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

