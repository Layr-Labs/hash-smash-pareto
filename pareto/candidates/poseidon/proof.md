# Orchard Poseidon, r = 20: algebraic collision algorithm. Two free rounds on a line, odd part about a random centre, half-gcd on aligned budgets with the inversion-free node on three rows, one centre, value-domain Graeffe prefix of 31 steps on the cosets of H^2 with one-convolution extensions and the half interpolation; stages B and F by the line program L, the stage-B point loop on root tables; the interpolation of stage B itemised

## 1. Claim

Target: `poseidon-orchard-r20-prefix-v1` (Orchard P128Pow5T3 over Pallas, full rounds 0-3, twenty partial rounds 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 and 23, full rounds 60-63,
state `[nk, rho, 2^65]`, digest = coordinate 0). Output: two distinct canonical pairs `(nk, rho)` with equal digests.

Authorship. This package is the r = 20 entry `cc60df26` (Jbenisek) with one change made by `6c691173`, in stages C and F: a **value-domain Graeffe prefix** (section 4.3G), the method of our r = 9 and r = 12 entries `479bd57c` and `bdc5ccfe` in the form this round needs. Here `H` has order `2^32`, the whole 2-part of `p - 1`, so no element of order `2h` exists; the prefix therefore works on the `2K = 346,944,696` cosets of `H' = H^2` (order `2^31`) that the `2K` cosets of `O1` and `O2` contain (the two halves of each coset of `H` in its transform order), with `omega` (the generator of `H`) in the role that `zeta` has at r = 9 and r = 12. Before the powering of 4.6, stage C replaces `g = g_c` by `g^(31)`, 31 Graeffe steps `g(Y) <- E(Y)^2 - Y O(Y)^2`, each computed in the value domain as `g^(t+1)(x^2) = g^(t)(x) g^(t)(-x)` at the cost of one Graeffe pass and one extension between cosets of `H'` (charged by an explicit bound from the extension of 4.6, 4.3G), where a loop step of 4.6 costs two pointwise passes and two extensions; the residue is `R = S^((p-1)/2^32) mod g^(31)`, so 165 loop steps remain in place of 196. Stage D takes `G = gcd(g^(31), R - 1)`, whose roots are the distinct `2^31`-th powers of the usable roots of `g_c`, and stage F recovers a collision by a scan over `2^31` candidates. Row C `108,484,490,186,864,073,879,607` (was `112,365,656,026,926,716,507,111`), row F `3,006,477,160,212` (was `47,012`), every other row unchanged. Totals: `N_max = 194,960,897,130,718,429,215,869` (was `198,842,062,967,774,594,730,173`), `time_log2 = 68.05465` (was `68.08309`), `memory_log2_bytes = 66.37043` (was `66.37042`: the slab area of the prefix's buffers moves the footprint across the rounding boundary; footprint `95,386,674,741,223,909,132` bytes with `32,768` bytes of code added), normalized cost `114.42508` (was `114.45351`, `-0.02843`). The new rows are reproduced by Appendix G; a toy-size run of the construction is Appendix G2. **This entry** (on the accepted `6c691173`, restored and edited in place, line numbers before the appendices kept): two changes in the prefix of 4.3G. (1) Each prefix extension applies the Toeplitz matrix of order `2K` as one cyclic convolution of length `3 * 2^28` (lemma 4.7 in one piece, the form of Jbenisek's entries `f72f86f8`, `fffc3114`, `5bda2924`, `21008caa` and `2b0d85a7`), counted under 4.2 in Appendix G4: `X_CONV = 192,245,542,741,871,084,580` per extension in place of `1.5 GEO + 14 n1 = 290,877,836,620,789,352,853`. (2) The interpolation of `g^(31)` is charged as one of the two identical interpolations of step 8 plus `10^9` (the form of the same entries). Prefix total `9,793,601,106,494,901,818,434`, row C `104,965,209,719,486,032,444,689`, `N_max = 191,441,616,663,340,387,780,951`, `time_log2 = 68.02837`, `memory_log2_bytes = 66.37043` (footprint `95,386,604,355,299,895,052` bytes: one group buffer and one kernel spectrum in place of three each, `32,768` bytes more code), normalized cost `114.39880` (`-0.02628`); the algorithm, the premises, the success bound and the experiments are unchanged. **Yukonautominer entry** (Claude Opus 5.5 in Claude Code; on our r = 20 entry `b078e118`, which is this package before the change; line numbers before the appendices kept): the two stage-B changes that Jbenisek's accepted r = 17 entry `f1b19101` (and `3211e912`) has over the same sources, ported to r = 20, and the line program also in the stage-F scan (new here and in our r = 10 entry `9cb4de34`; `f1b19101` scans at the unit charge). (i) Each line evaluation (rows B, F) is one execution of the straight-line program `L` of Appendix L, `L(x) = F(x - E0_0) / OUTSCALE`, scaled lanes and sparse partial rounds, `135 + 12 r = 375` operations in place of the unit `C(20) = 636` (the form of mpjunior92's `1291df5c`/`a5cf9f85`, listing form of `4c6dc4cf` Appendix L), built by our own program from the organizer constants and checked against the reference rounds (L.2). (ii) The stage-B point loop visits the positions of the 115648232 transform inputs in storage order and takes `s`, `1/(2s)` from digit-factored root tables and two running coset factors (the method of mpjunior92's `1ac48175` in the coset form of `f1b19101` Appendix B, here with six digits of 6, 5, 5, 5, 5, 5 bits): 20 operations per point beside the two evaluations in place of 252 (the 31-bit bit-reversed index and its call, the row counter and the two recurrences; the itemisation of `f1b19101` Appendix B for the same loop), loop `15,165,536,666,302,697,030` (was `252 * 745,058,061,420,331,008 + 2 = 187,754,631,477,923,414,018`). Row B `2,064,231,581,941,809,898,202` (was `2,625,740,984,780,148,931,766`), row F `1,653,562,462,273` (was `3,006,477,160,212`: the scan at 770 per candidate in place of 1,400), every other row unchanged; `N_max = 190,880,107,259,149,134,049,448`, `time_log2 = 68.02413` (was `68.02837`), footprint `95,386,604,355,299,976,972` bytes (`+81,920`), `memory_log2_bytes = 66.37043` (unchanged), normalized cost `114.39456` (was `114.39880`, `-0.00424`). The new rows are printed by the ledger of Appendix G (extended by this entry); the literals of `L` and of the root tables are counted in 6.2a (L.5). The register-resident stage E is not used (row E unchanged). **Yukonautominer entry, second change** (Claude Opus 5.5 in Claude Code; on our r = 20 entry `a6f5ffe3`, which is this package before the change, the 'yukonautominer entry' above; line numbers before the appendices kept): the interpolation of stage B itemised (Appendix B.R), the method of our r = 9 and r = 10 interpolation entries (`710d2041`, Appendix B.R there) with the geometric solve of section 3 kept in its chirp-z form. `a6f5ffe3` and its bases charged the 115648232 inverse transforms of size `B = 3 * 2^31`, the geometric solve of the cosets (two correlations of length 268,435,456 per position) and the normalisation as one unitemised remainder of row B (`B_REST = 1,490,272,499,175,564,475,572`, `2000.21` per point). Here each coset's inverse transform is three inverse transforms of its `2^31`-point rows in the block form of 4.2 (split `6, 6, 6, 6, 7`, `124,086,686,659` per row, `43,051,217,780,554,010,664` for the 346,944,696 rows); one fused pass per `j < 2^31` forms the 3-point inverse DFTs across the rows (the twiddle-free radix-3 stage), the untwist by running factors with `1/(M'(z^k) z^C(k,2))` folded in, and the input of the first correlation (`10,679,165,564,204,613,632`); per position `j' < B` the two correlations run as transforms of `S = 268,435,456` points in the block form of 4.2 (forward `13,734,397,392`, inverse `13,734,397,396`), two pointwise products, the chirp scaling and the stores into the array of `g`, `60,851,632,180` per position (`392,033,655,181,981,777,920`), the leading coefficient formed first and `1/lead` folded into the spectrum of `mu`; once per trial `1,000,000,000,000`. Interpolation `445,764,039,526,740,402,216` (`598.29` per point, was `2000.21`), row B `1,019,723,122,292,985,824,846` (was `2,064,231,581,941,809,898,202`), every other row unchanged; `N_max = 189,835,598,799,500,309,976,092`, `time_log2 = 68.01622` (was `68.02413`); the arena is unchanged (in-place row inverses; the fused pass reads the block array of stage B and writes the array of `g`), `137,439,019,008` bytes more code and static data (section 7), footprint `95,386,604,492,738,995,980` bytes, `memory_log2_bytes = 66.37043` (unchanged), normalized cost `114.38665` (was `114.39456`, `-0.00791`). Appendix B.R holds the toy end-to-end check (the real `p`, the layout of Appendix B, the chirp-z solve by cyclic convolutions) and the count; Appendix G prints the new row B and `N_max`.

This entry is an algorithm (sections 2-4) with a worst-case operation count (sections 6-7) and a success probability derived from the premises `H-ONE` (section 9.1) and `H-NORMAL` (section 9.5), statements about the usable roots of the fixed digest polynomial and its remainder sequences; section 9.2 derives the success probability from them with explicit constants.

* The algorithm: draw a centre `c` uniformly from `F_p` from fresh random words, build the odd part `g_c` of the line polynomial by evaluation (each evaluation one execution of the line program `L`, Appendix L, in the point loop on root tables of Appendix B) and 115648232 inverse transforms (one per coset, section 3), replace `g_c` by `g^(31)`, 31 Graeffe steps in the value domain on the cosets of `H^2` (4.3G), compute `G = gcd(g^(31), S^((p-1)/2^32) - 1)` by a power-mod in the value domain (section 4.6, the method of bradcush 1aa56884) and a half-gcd in the lean form of 1aa56884 (4.4.1) with the scaled division and the product forms of weijiekoh a78f526e (4.4.2), its budgets below `2^54` split at powers of two and every matrix-only call of budget `2^j - 1` (`7 <= j <= 31`) run on bradcush's inversion-free half-gcd on three rows (4bcabff8; 4.4.3), and if `G` has degree between 1 and `DMAX = 16` isolate a root `y` of `G` in at most `Z = 64` rounds, find `s` with `s^(2^32) = y` and `F(c + s) = F(c - s)` by a scan of `2^31` candidates (4.3G), map back and verify the two inputs with the reference hash. One centre is tried (`K = 1`), on a single thread; a verified collision ends the algorithm.
* `success_probability = 0.39209`: a lower bound for the probability, over the algorithm's fresh random words, that the one centre yields a verified collision on the fixed target: `P >= 1 - (1 - q + delta + delta_C)^K - K (eps_iso + eps_coin) = q - delta - delta_C - eps_iso - eps_coin` with `K = 1`, `q = 0.3931` (the premise `H-ONE`, section 9.1: at least `0.3931 p` centres have between 1 and `DMAX = 16` usable roots), `delta = 0.001` the allowance of the premise `H-NORMAL` for an abnormal remainder sequence (section 9.5), `delta_C < 2^-103.2` the stage-C zero test (proved, 9.2(b), with the Graeffe prefix), `eps_iso <= P[Bin(64, w) <= 3] = sum_(j <= 3) C(64, j) w^j (1 - w)^(64 - j) = 2.371e-15 < 2^-48` (each isolation round halves `deg G <= 16` with probability at least `w = 1/2 - 7.869e-40` whatever came before, and four halvings reach degree 1; lemma 9.4), `eps_coin < 2^-122` (4.1.1). The exact value is `0.392099999999997615`. The value of `q` is `0.3934693 - 0.3931 = 0.0003693` below `1 - e^(-1/2) = 0.3934693`, the law of the usable roots in section 9.3 (and `q <= 151/384 = 0.3932292`, the four-moment Bonferroni bound, 9.1), which is a theorem for the first two and three S-box layers on the deployed constants (9.3(c)).

* `time_log2 = 68.01622` in target-compression units (`C(20) = 636` primitive operations per unit): the worst-case operation count, derived in section 6 as `T_fixed + K * T_trial` with every trial charged in full (stage D for the normal remainder sequence, which bounds every trial because a trial with any other sequence ends after a prefix of that work, section 6.3; stage E at its cap of `Z` rounds at degree `DMAX`), `N_max = 189,835,598,799,500,309,976,092` operations (yukonautominer entry, second change, Appendix B.R: the interpolation of stage B itemised, `log2(N_max / 636) = 68.0162137853`; `a6f5ffe3` (yukonautominer entry): `190,880,107,259,149,134,049,448`, `68.02413`; `b078e118`: `191,441,616,663,340,387,780,951`, `68.02837`; `6c691173`: `194,960,897,130,718,429,215,869`, `68.05465`), `log2(N_max / 636) = 68.0162137853`, rounded up at five decimals (with the Graeffe prefix of 4.3G and the yukonautominer changes; `b078e118`: `68.0283677123`). The offline derivation of the constants (section 6.2) is counted, `T_off = 136,785` operations (at most `138,785` with the literal `u` of the Graeffe prefix, and at most `670,532` with the literals of `L`, the root tables and `1/2` of Appendices L and B, 6.2a), and charged at its declared cap of 1,000,000 operations; that cap is inside `N_max` and is declared as `preprocessing_log2 = 20` (one quantity, not added twice).
* `memory_log2_bytes = 66.37043` (`95,386,604,492,738,995,980` bytes: the footprint of `cc60df26`, `95,386,569,136,568,002,316` bytes, plus `32,768` bytes of code and static data for the Graeffe prefix and the scan, (`b078e118`) `32,768` bytes of code for the convolution passes of Appendix G4, and `2^45 + 2^35 = 35,218,731,827,200` bytes of slab area for the prefix's group buffer and kernel spectrum, section 7, and (yukonautominer entry) `65,536` bytes of code and static data for `L`, its literals and the root tables as static words, the shared literal-load routine and the point loop (itemised in Appendix B) and `16,384` bytes of offline working set (the batch inversion of the root tables, 6.2a), and (yukonautominer entry, second change, Appendix B.R) `137,439,019,008` bytes of code and static data for the interpolation of stage B (section 7); `6c691173`: `95,386,674,741,223,909,132`). Normalized cost `68.01622 + 46.37043 = 114.38665` (yukonautominer entry, second change, Appendix B.R: `137,439,019,008` bytes more code and static data for the interpolation of stage B; `a6f5ffe3`: `114.39456`; yukonautominer entry; `b078e118`: `114.39880`; `6c691173`: `114.42508`; `cc60df26`: `114.45351`).
* Coins: the only randomness is the cost model's random-word primitive, fresh and independent, one operation per word; `65` words at most (section 4.1.1), and a draw (one word) costs 31 operations. There is no other input and no advice (`nonuniform_advice_log2_bytes = 0`).
* The method (two free rounds on a special line, so that the digest is a univariate polynomial of degree `5^26`, then the roots of its odd part about a centre, found with a gcd against `S^((p-1)/2) - 1`) is the two-round bypass of Bariant, Bouvier, Leurent and Perrin (ToSC 2022/3) combined with a Cantor-Zassenhaus style root search; credits are in the submission note.
* Against our r = 20 entry `0e08a2b6` (time + memory penalty 114.56866, the same algorithm and package), five changes: (i) stage D splits its budgets below `2^54` at powers of two and runs every matrix-only call of budget `2^j - 1` (`7 <= j <= 31`) on the inversion-free half-gcd on three rows of bradcush's entry `4bcabff8`, ported as in our r = 3 entry `bcf8e01c` and our r = 22 entry `907f3c9e` (4.4.3); (ii) with the apply plans of 0xplemonade's entry `ff21bd28`, each apply of steps (2) and (6) of a half-gcd node runs the cheaper of its block products or single transform and a direct whole-pair or fixed-slot plan on one transform size (4.4.1 item 7); (iii) with the batch-inversion prefix of `ff21bd28`, stage C runs the batch inversion in chunks of `2^16` elements (its auxiliary array `2^16` elements, was `h`) and forms the `omega^e` of the `b = 1` boundary pass from two tables of `2^16` entries (was one table of `h` entries; 4.6); (iv) the layers of the block-form passes and of the column passes are split into passes of at most seven layers by the split of least charge, in place of seven at a time with the remainder in one pass (4.2; the exact pass split of 0xplemonade's entry `d4b13ccd`); (v) in the node of the inversion-free half-gcd (4.4.3), the four chunks of each of `a`, `b` are folded onto the three rows in one loop of 22 operations per position and each matrix-vector map of the node is one two-output pass of 20 operations per point (the fused two-output rows of 0xplemonade's entry `8b1eb62a`, read as text, priced by the direct apply row of `ff21bd28`). Row C `112,365,656,026,926,716,507,111` (was `112,435,601,622,819,050,444,875`), row D `83,850,665,956,050,378,690,010` (was `100,303,507,240,723,668,719,751`); `N_max` `198,842,062,967,774,594,730,173` (was `215,364,849,848,340,218,697,678`), time_log2 `68.08309` (was `68.19825`); the live peak of stage C `95,367,449,788,031,884,224` bytes (was `95,367,450,062,903,499,712`), the arena `95,386,569,136,561,694,848` bytes (was `95,385,441,456,390,896,384`); term (a) `71,008` bytes more code (7(a)); memory `95,386,569,136,568,002,316` bytes, memory_log2 `66.37042` (was `66.37041`). The premises, the success bound and the experiments are unchanged.
* Against our r = 20 entry `46248cc6` (normalized cost 114.58121, the same algorithm and package): (i) the register file of the machine is one file of 387 words, 256 field registers of 256 bits plus the 131 integer address registers of an `ob128` call (was 256 words with the integer registers not counted), counted in the memory (7(d), 12,384 bytes; no operation is added), the declaration ruled necessary on our r = 17 entry `fdb6bc0e` (F-REG-OVERCOMMIT). (ii) In group 0 of every block-form pass a butterfly whose twiddle is 1 is its addition and subtraction, 2 operations (a straight-line variant of the block body, 3 control operations more per pass), as in the column kernels; 4.2. (iii) The block loop of a group runs four blocks per pass of a straight-line body (a group of one block has no block loop): 3 control operations per block (was 5); 4.2. (iv) The offline derivation is counted exactly (`T_off = 136,785`, still charged at its cap 1,000,000; 6.2) and its 576-byte working set is a memory term (7(e)). (v) H-NORMAL at `delta = 0.001` in place of `0.003` (9.2, 9.5), the form of our accepted r = 9 entry `5b96dbb5`: success bound `0.392099999999997615`, claimed `0.39209` (was `0.39009`); the H-NORMAL tests are six two-centre entries at `m = 12` (3,072 sequences) and one each at `m = 62`, `312`, and the H-ONE organizer-counted tests `euclid-gcdpos-n2-t256-a`, `-b`, `-n3-t24` take the place of the one-centre tests (10.5.1, 10.5.2). Rows changed (section 6 and the table of 4.6): row C `112,435,601,622,819,050,444,875` (was `112,477,291,425,507,649,574,965`), row D `100,303,507,240,723,668,719,751` (was `102,142,545,245,411,974,648,917`), `N_max` `215,364,849,848,340,218,697,678` (was `217,245,577,655,717,123,756,934`); in the table of 4.6, now read row by row from this build's count run, the rows tables `32,186,017,688,052` (was `32,188,712,528,226`), Newton reciprocal `1,223,492,665,014,856,162,590` (was `1,233,076,309,331,738,303,898`), product for `q` `309,893,205,724,129,430,171` (was `312,203,552,325,722,737,307`), evaluation of `g` `276,369,780,905,645,027,596` (was `281,774,100,217,971,454,220`), step 3 `184,586,627,024,947,252,505` (was `187,577,016,937,003,093,273`) and step 8 `931,516,449,449,317,574,894` (was `952,917,551,992,364,148,974`), and the rows step 4 `271,980,046,281,228,757,226`, step 7 `292,981,370,487,109,065,266` and allocations `10,200,606,862` are given as the count run groups them (the table of 46248cc6 grouped these charges differently; the sum, row C, is unchanged by the grouping); in row D the untwist charges of the stage-D block products (4.4.1 item 6) `6,370,702,581,181,637,786` (was `6,044,405,271,420,575,300`; untwist calls `471,483,232,169,219,860`, was `447,334,350,490,038,682`); row B and every other ledger row are unchanged; stage-D live peak `90,364,032,691,093,284,288` bytes (was `90,364,032,486,545,466,432`), slab area `18,009,594,588,509,952` bytes (was `18,009,593,244,202,752`), arena `95,385,441,456,390,896,384` bytes (was `95,385,441,455,046,589,184`), code bound 7(a) +907,520 bytes for the straight-line bodies; `memory_log2_bytes = 66.37041`.
* Prior entry: this entry is the r = 20 version of our r = 7 algebraic entry 05a41d88 (the same algorithm, ledger method, premise structure and evidence design). The ruling on 05a41d88 (not_evaluable on the experiments lane) is answered here in the same way: the organizer experiments `line-ladder-w6`, `-w8`, `-w10` and `-w12` on the antipodal line pairs of this construction at r = 20 (10.2), the computations of Grok job 136 and their re-run on the deployed constants and the algorithm's line (10.3), and the measurement of the Euclidean sequences on the sibling targets (10.5). Stage C is the value-domain powering of bradcush's entry 1aa56884 (section 4.6), stage D its lean half-gcd (4.4.1), and stage D is charged for the normal remainder sequence under the premise `H-NORMAL` of bradcush (entries e6dcb600, 1aa56884) with gta6rp's allowance and organizer-run tests (9.5); all credited in the dependencies and the note.
* Declared heuristics (claim.json): `H-ONE` (score-critical, section 9.1) and `H-NORMAL` (score-critical for the success probability only, section 9.5). Both are statements about probability. `H-NORMAL` is bradcush's premise (entries e6dcb600 and 1aa56884), stated here with the allowance `delta = 0.001` (the form of our accepted r = 9 entry `5b96dbb5`) and supported by organizer-run normality tests, the recipe of gta6rp's entries (fe269c23 at this round count); the test program `experiments/exp_euclid.py` is our own (10.5.1). The costs are the declared cost model of this entry, not heuristics: the charging rules of section 4.2 on the machine stated as a restriction in claim.json (256 field registers of 256 bits plus 131 integer address registers; every load, store and spill counted), as the accepted entries `89b451ff` and `fb176310` state theirs and as our r = 3 entries `ef123c2b` and `253629b9` do, and the base-plus-index addressing of the stage-C column kernels (4.2), stage D charged for the normal remainder sequence with the quotient and return tests and the ABORT on any other case (section 6.3; the time and memory bounds hold for every sequence), and the arena of section 7, the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation. Everything else is proved or counted here: the line construction, the degree of `F`, the odd-part reduction, the collision criterion (sections 2, 3, 5), the success bound (section 9.2), the stage-C zero-test bound (9.2(b)), the isolation lemma (section 9.4), the uniformity of the centre, the cap rules and every operation count (sections 4, 6, 7).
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

2.3 Digest polynomial. Rounds 2, 3 (full), 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 (partial), 60, 61, 62, 63 (full) put twenty-six S-box layers on top of an affine map, and the digest
is row 0 of the last MDS. So the digest equals `F(W)` with `deg F <= 5^26 = D = 1,490,116,119,384,765,625`. The leading coefficient is obtained by
propagating leading coefficients through the twenty-six layers (a partial round contributes only coordinate 0 at the top degree); on the deployed constants it is nonzero for the line used:
`f_D(0) = 0x07aca9fe41420cd68f8ef9981201f15871afba84a8821b5e4b6afb11566217d2`
(computed by the propagation just described, with the same code reproducing the constants of the executed entries at r = 3, 4, 5; so `deg F = D` exactly). For random `tau`, `F(tau^5)` equals the reference hash of the canonical inputs built from `tau` (checked at the executed round counts on random `tau`
against an independent big-integer reference that reproduces the 11 public Orchard vectors).

2.4 Collision criterion. If `W1 != W2` and `F(W1) = F(W2)` then `tau1 != tau2` (`x -> x^5` is injective), hence `(U, V)` differ (`(a, b) != 0`),
hence the canonical pairs `(nk, rho)` differ, and the digests are equal. Every `W in F_p` is `tau^5` for exactly one `tau`.

## 3. Odd part with a centre

For a centre `c in F_p` write `F(c + s) - F(c - s) = 2 s g_c(s^2)`. Because `D = 2m + 1` with `m = 745,058,059,692,382,812`, `g_c` has degree exactly `m` and
leading coefficient `f_D(0)` (independent of `c`, nonzero), so `g_c` can be made monic. A collision pair with midpoint `c` is exactly `W1 = c + s`,
`W2 = c - s` with `s != 0` in `F_p`, i.e. `S = s^2` a nonzero square with `g_c(S) = 0`. The roots that are useful are the roots in `F_p` with
`S^((p-1)/2) = 1`: they are the roots of `G = gcd(g_c, S^((p-1)/2) - 1)` (roots that are nonsquares give `s` outside `F_p` and are of no use; `S = 0` gives `s = 0` and is not a root of `S^((p-1)/2) - 1`).
`G` divides `S^((p-1)/2) - 1`, which is squarefree, so `G` is a product of `deg G` distinct linear factors over `F_p`.

Construction of `g_c` by evaluation. At this r no transform of `H >= m + 1` points exists: `p - 1 = 2^32 * 3 * q'` has roots of unity of order `3 * 2^a` for `a <= 32` only, and `m + 1 = 745,058,059,692,382,813 > 3 * 2^32`. Let `B = 3 * 2^31 = 6,442,450,944`, `zeta` a primitive `2B`-th root of unity (`2B = 3 * 2^32` divides `p - 1`) and `omega = zeta^2`, a primitive `B`-th root. Let `kappa = ceil((m + 1) / B) = 115648232`, `v_k = 2^k` and `u_k = v_k^2 = 4^k` for `k < kappa`, and `z = 4^B`; the `kappa` numbers `n_k = u_k^B = z^k` form a geometric progression and are pairwise distinct, because the order of `z` exceeds `kappa` (`z^d != 1` for every divisor `d` of `p - 1` up to `2 * 10^8`, and `kappa < 2 * 10^8`). The evaluation points are `s_{k,i} = v_k zeta^i` for `k < kappa`, `i < B`, so that `S_{k,i} = s_{k,i}^2 = u_k omega^i`, and `g_c(S_{k,i}) = (F(c + s_{k,i}) - F(c - s_{k,i})) / (2 s_{k,i})`. Write `g_c(x) = sum_{t < kappa} x^{tB} h_t(x)` with `deg h_t < B`. For `y = omega^i` we have `y^B = 1`, hence `g_c(u_k y) = w_k(y)` with `w_k(y) = sum_t n_k^t h_t(u_k y)`, a polynomial of degree `< B`. One inverse transform of size `B` of the values `(g_c(S_{k,i}))_i` returns the coefficients `w_k[j] = u_k^j sum_t n_k^t h_t[j]`. After multiplication by `u_k^{-j}`, for every `j < B` the numbers `W_k[j] = sum_t n_k^t h_t[j]` (`k < kappa`) are the values of the polynomial `h^(j)(X) = sum_t h_t[j] X^t` at the nodes `z^k`, and its coefficients `h_t[j] = g_c[j + tB]` are recovered from them by two correlations of length `kappa` (Lagrange interpolation at geometric nodes, the chirp-z form). Let `M(X) = prod_k (X - z^k) = sum_i mu_i X^i`; the q-binomial theorem gives `mu_{kappa-j} = (-1)^j z^{j(j-1)/2} [kappa choose j]_z`, and `M'(z^k) = z^{k(k-1)/2 + k(kappa-1-k)} prod_{j <= k} (z^j - 1) prod_{j <= kappa-1-k} (1 - z^j)`. With `a_k = W_k[j] / M'(z^k)` and `A(i) = sum_k a_k z^{ki}` (`i < kappa`) we have `h_t[j] = sum_{i > t} mu_i A(i - t - 1)`. Since `z^{ki} = z^{C(k+i,2) - C(k,2) - C(i,2)}` with `C(n,2) = n(n-1)/2`, `A(i) z^{C(i,2)}` is the correlation of the sequence `a_k z^{-C(k,2)}` with the chirp `z^{C(n,2)}` (first correlation), and `h_t[j]` is the correlation of `A` with `(mu_1, ..., mu_kappa)` (second correlation). Each correlation is one cyclic convolution of length `S = 268,435,456` (the smallest `2^a` or `3 * 2^a` that is at least `2 kappa - 1`), done with the transform of length `S` (forward, pointwise product, inverse); the transforms of the fixed sequences (the chirp and `mu`) and the constants `mu_i`, `1/M'(z^k)`, `z^{-C(k,2)}` are computed once per trial and shared by the `B` positions `j`. The `2 kappa B = 1,490,116,122,840,662,016` evaluations are executions of the line program `L` of Appendix L at `x = c' + s` or `c' - s` (`c' = c + E0_0`, one addition per trial): `L(x) = F(x - E0_0) / OUTSCALE`, `135 + 12 r = 375` operations at `r = 20` (in place of the unit `C(20) = 636`), so the stored values are `g_c(S_{k,i}) / OUTSCALE`, which the normalisation to monic absorbs; rounds 0 and 1 are not executed (section 2); the 150 literals of `L` are loaded into field registers with their addresses at the start of each coset (`300`). `(F(c + s) - F(c - s)) / (2 s)` is even in `s`, so the point `-s_{k,i}` gives the value of `s_{k,i}`. The loop of Appendix B visits the positions of the `kappa` transform inputs in storage order and takes `s` and `1/(2s)` from digit-factored root tables and two running coset factors: per point the two table loads with their addresses and the two products 6, the two point additions 2, the two calls 4, one subtraction 1, one multiplication by `1/(2s)` 1, the store with its address and the pointer increment 3, the loop control 3: 20 operations beside the two evaluations; the cosets, rows, outer levels and tables are itemised in Appendix B (this replaces the loop of the base, which formed `s_{k,i}`, `1/s_{k,i}` by recurrences and the position by the bit-reversed index function, 252 per point). The solve (per `j`: two correlations, each two transforms of length `S` with `S/2 log2` butterflies at the charge of the model's own pass cost and `10 S` operations for the pointwise product and the scalings, and `14 kappa` operations for the chirp scalings, the division by `M'`, the loads and the stores) and its once-per-trial constants (`kappa` times two inversions, 40 operations per index, four transforms of length `S` and `10 S` operations) are charged on top. (yukonautominer entry, second change, Appendix B.R: the solve and the inverse transforms charged above are run and charged as itemised there: the inverse transforms of size `B` as three inverse transforms of their `2^31`-point rows in block form, the twiddle-free 3-point stage, the untwist and the scalings by `1/M'(z^k)` and `z^{-C(k,2)}` in one fused pass, each correlation with two transforms of length `S` in the block form of 4.2, and the normalisation folded into the spectrum of `mu`.)

## 4. The algorithm (at most K centres, one thread)

### 4.1 Stages, coins and the stopping rule

```
init:   twiddle table (once)
setup:  the line (line_setup) (once)
for t = 1, 2, ..., K:                                  [the test t <= K is made at the start of every trial; no other exit except success]
  A  c := a uniform element of F_p from one fresh random word (section 4.1.1)
  B  g := monic g_c, by section 3 (1,490,116,122,840,662,016 executions of L, Appendix L, in the loop of Appendix B + 346,944,696 inverse transforms of 2^31-point rows (the 115648232 inverse NTTs of size 6,442,450,944 without their 3-point stage) + one fused pass: the 3-point combines, the untwist, the input of the solve + the geometric solve of the 115648232 cosets (two correlations of length 268,435,456 per position, transforms in block form) + the leading coefficient first, tested nonzero, and the normalisation folded into the solve; Appendix B.R)
  C  g := g^(31), 31 Graeffe steps in the value domain (4.3G); R := S^((p-1)/2^32) mod g (left-to-right square-and-multiply, base S; value domain, section 4.6: from S^v, v = 2^57; 165 (this entry; was 196) squaring steps, 45 of them also multiply by S, pointwise)
  D  G := gcd(g, R - 1) (monic)       (half-gcd with NTT products, section 4.4)
  E  if deg G = 0 or deg G > DMAX: the trial ends, next t.   Otherwise isolate a root y of G (section 4.1.2).  If none is isolated within Z rounds: the trial ends, next t.
  F  t := y^u (u = (2^32)^-1 mod (p-1)/2^32); for i < 2^31: s := t eta^i (eta of order 2^32), stop at F(c + s) = F(c - s) (4.3G); W1 = c + s, W2 = c - s; tau_i = W_i^e; (U,V)_i = Q + tau_i (a,b); nk_i = U_i^e - c_{0,0}, rho_i = V_i^e - c_{0,1}
  G  verify: the two reference hashes (636 operations each) are equal and the pairs differ -> go to H; otherwise the trial ends, next t
H  output: the two pairs (and the digest and the centre) are converted to canonical form and encoded as 64 hexadecimal digits each.
   If t > K was reached the algorithm fails (the failure event, probability bounded in section 9).
```
The exponent `(p-1)/2` has bit length 254 and Hamming weight 46. Binary powering therefore performs 253 modular squarings and 45 multiplications by `S`; the 59 bits after the leading one are zero, so the algorithm starts from the monomial `S^v` with `v = 2^57` (a multiple of h below m, 4.6, `VSHIFT = 2`; 57 + 196 = 253), and the loop of stage C has 196 steps, of which 45 also multiply by `S` (pointwise). With the Graeffe prefix of this entry (4.3G) the exponent is `(p-1)/2^32`: its top bits are those of `(p-1)/2` (the same start monomial `S^v`, `v = 2^57`), and the 31 trailing zero bits of `(p-1)/2` are gone, so the loop has 165 steps, 45 of them with `b = 1`.

Stopping rule. The loop bound `K = 1` is a constant of the algorithm: one centre is tried. A trial is run to its end, or to an ABORT of stage D on an abnormal remainder sequence (6.3) or of stage C on a zero of g on O1 (4.6 step 5), which then resets the allocator and draws the next centre; the claim charges every trial at its maximum (stages E to G at their worst case, section 6), so a trial that fails early is paid for at the full-trial price, never less. Stage E is entered only when `1 <= deg G <= DMAX`, and at most `Z` rounds are made in it. The algorithm has no other loop whose length depends on data: the loops of stages B to D have lengths fixed by `m` and the exponent (sections 4.3, 4.4), the powering has a fixed number of steps, and the half-gcd has a fixed recursion: 53 levels of recursion in `hgcd` (the parameter `k` starts at `floor((n+1)/2) = 372,529,029,846,191,406` and is halved, rounded up, until it is at most 96) and at most 53 repetitions of the outer loop of the Euclid driver (each repetition removes more than half of the degree, from 745,058,059,692,382,812 to at most 192). Hence, with stage D charged for the normal remainder sequence and every other sequence ending its trial after a prefix of that work (section 6.3), the number of executed operations is at most `N_max` for every coin sequence and every target value, the algorithm cannot stop early except by success, by an ABORT of a trial (the next centre is then drawn), or by failure after `K` trials, and nothing in the claim depends on a run being lucky.

#### 4.1.1 Coins

The only randomness is the cost-model random-word primitive. The words are fresh, independent and uniform on `[0, 2^256)`. A centre is `c = w mod p` for one word `w` (at most three conditional subtractions); the isolation of stage E draws at most 64 further words, reduced the same way. At most 65 words per run; a draw is 31 operations. There is no rejection and no retry. The reduction is not exactly uniform on `F_p`: `2^256 = 3p + r` with `0 < p - r = 4(p - 2^254) < 2^127.1`, so every residue has 3 or 4 preimages and `w mod p` is within statistical distance `r (p - r) / (p 2^256) < 2^-128.9` of uniform on `F_p`. Over the 65 words the distance is `eps_coin <= 65 * 2^-128.9 < 2^-122`, and the success bound (9.2) subtracts it.

#### 4.1.2 Stage E: isolating a root of G

`G` is monic, squarefree, and a product of `d = deg G` distinct linear factors over `F_p` with `1 <= d <= DMAX` (it divides `Y^((p-1)/2^32) - 1`, which is squarefree; 4.3G). The roots `r` of `G` are the distinct `2^31`-th powers `y` of the usable `S` (4.3G). While `deg G >= 2`, and for at most `Z` rounds (`ZCAP`): draw `a` (a draw as in 4.1.1; if it is 0, `a := 1`, since the Taylor shift uses `1/a`; the zero test is 5 operations and the replacement 2, charged in every round), replace `G` by `G(Z - a)` (a Taylor shift; its roots are `r + a`) and add `a` to a running shift, compute `X_a = Z^((p-1)/2) mod G` by schoolbook square-and-multiply, `G_+ = gcd(G, X_a - 1)` and `G_- = gcd(G, X_a + 1)` by classical Euclid. Then `G = G_+ G_- Z^e0` with `e0` = 1 if `G(0) = 0` and 0 otherwise. Keep, as the new `G`, the one of `G_+`, `G_-` of smaller nonzero degree (ties: `G_+`) if at least one is nonconstant; if both are constant then `G = Z` (the root is 0). When `deg G = 1` the loop ends and the root of the original `G` is `-G_0` minus the running shift. If `deg G >= 2` remains after `Z` rounds the trial fails (it ends, next `t`). Each round is charged at the cost of its operations at degree `deg G <= DMAX` (section 6). The lemma of section 9.4 bounds the probability that `deg G >= 2` remains after `Z` rounds: a round separates two given roots for at least `(p-3)/2` shifts, so it halves the degree with probability at least `w = 1/2 - 7.869e-40`, and four halvings take `16` to `1`; the failure probability is at most `P[Bin(64, w) <= 3] = 2.371e-15`, a finite sum, no premise.

### 4.2 Machine model and charging rules

Every operation of the algorithm is counted where it executes; none is estimated.
* canonical `F_p` addition, subtraction, negation (one subtraction), doubling (one addition), multiplication and squaring: 1 each; inversion and exponentiation are expanded (`a^(p-2)`: 254 squarings and 76 multiplications, 330 operations; `x^e`; `x^((p-1)/2)` on a single element: counted exactly).
* load or store of a 256-bit element of an array: 1 each, and each such access is charged together with one address-formation operation (one control operation). Exception, the stage-C column kernels `ob4`, `ob8`, `ob16`, `ob32`, `ob64`, `ob128`, `ob4m` and the two boundary passes of the loop (4.6), and the kernels `ob4`, `ob8`, `ob16`, `ob32`, `ob64`, `ob128` of the outer transforms of stage D (4.4.1 item 6): each load or store is 1 operation with no address operation. An element of the call's block at the position `j` is addressed as row base plus position offset, and a twiddle or spectrum word of the call as the table base plus the call's index scaled by a constant of the layer, the base-plus-index addressing of the load itself; the `2^k` row bases and the twiddle address are formed once per call (in the call charge `2 * 2^k + 6`, which is added to the kernel constant of the call, below) and held in integer registers, and the position offset advances with the index update of the loop step. Everywhere else (the rest of stage D, the `ob2` and `ob3` passes and the first and last passes of an extension of stage C included) the address operation is charged as above.
* every loop: `3n + 2` control operations for `n` iterations (the index update, the bound comparison and the conditional branch of each iteration, and one comparison and branch when the loop is left). Loops over the elements of an array written eight elements per pass (the pointwise, copy, fold and subtraction loops of the powering and of the products) are charged 3 per pass of eight, 1 for the bound, 2 when the main loop is left, and 3 per iteration for the remaining 0 to 7 elements.
* every other executed index or control operation, one each: shift, mask, or, addition, subtraction, comparison, conditional branch, assignment of a register, and the selection of an element of the register block (at most 32 data words) by a computed index. Data-dependent tests are charged per executed test.
* index arithmetic uses only shifts, additions, subtractions, comparisons and branches (the benchmark's primitive list has no integer multiplication, division or modulo): a multiplication by a power of two is a shift, by 3 or 5 a shift and an addition, and a product of an index and a stride is a running sum; each is charged as a control operation where it occurs.
* transforms: a transform of size `3 * 2^a` is a twiddle-free radix-3 stage (8 operations per leaf) followed by three rows of radix-2 passes of at most seven layers (the layers of each transform are split into passes by the exact minimum of the charges of this section: over every split of its layers into passes of `k <= 7` layers, the sum of the charges of a pass of `k` layers from layer `l0` of a row of `2^a` points, with the group-0 variant below, is least; the layers of the column passes of stage C and of the outer transforms of stage D are split the same way, by the least sum of the column-pass charges over passes of up to seven layers; the exact pass split of 0xplemonade's entry `d4b13ccd`). A pass works on blocks of `2^k <= 128` points held in registers (also the `2^31`-point row inverses and the transforms of length `S` of stage B, yukonautominer entry, second change, Appendix B.R, which run without the group-0 variant: an upper bound), in the block form of our r = 3 entries `ef123c2b` and `253629b9` (their `pd_fwdp`, `pd_invp`): per block its `2^k` loads and `2^k` stores (1 each: a block element is addressed as the table base plus its index, the base-plus-index addressing of the load or store itself, as for `ob4` to `ob128` above; one load per word fetched from memory and one store per word written, the wording of the accepted entries `89b451ff` and `070a02b2`), `k 2^(k-1)` butterflies at three field operations each (two where the twiddle is 1 in group 0, below) and 3 of control (2 for the base of the block and 1 for its share of the block loop, below); per group its `2^k - 1` twiddles formed and held in registers for all its blocks (24 operations for `k = 4`: two loads with their addresses, one multiplication, three squarings, eleven multiplications by register constants and control; 16 for `k <= 3`; for `k = 5, 6, 7` its `2^k - 1` twiddles are loaded from the twiddle table, 1 each (base plus index, as for `ob32`), with 9 operations of address formation and control, `2^k + 8`: 40, 72, 136); per pass `5 + (9k + 2) + 12` (forward) or `6 + (9k + 2) + 12` (inverse) of pass set-up. Block loop: a pass of `k` layers at layer `l0` of a row of `2^a` points has `2^l0` groups of `n = 2^(a - l0 - k)` blocks; `n` is a constant of the pass, stored with the other parameters of the pass in the plan of the product, and the pass is entered at the body for its `n`. A group of `n >= 4` blocks runs them four per pass of a straight-line body (the four blocks addressed as the block base plus the constants 0 to 3 times the block stride in the loads and stores themselves), loop control `1 + 3 n / 4 + 2 <= n` for `n >= 12` (at r = 20 every group of more than one block has `n >= 16`); a group of one block has no block loop. So 1 per block covers the block loop. Twiddle 1 in the block-form passes: the twiddles of a group depend only on the group and the layer, and in group 0 the first twiddle of each layer is `w^0 = 1`; in every block of group 0 the butterflies of these twiddles, `2^(k-1-j)` in the layer `j = 0, ..., k-1` of the pass, `2^k - 1` per block, are their addition and subtraction, 2 operations. Group 0 of every block-form pass (forward and inverse) runs a straight-line variant of the block body without these multiplications: `2^k - 1` operations less per block of group 0 (`2^(a - l0 - k)` blocks) and 3 control operations more per pass. The one pass of a product that fuses its last forward layers, the pointwise product and its first inverse layers keeps the charge of a leaf pass: each butterfly is three field operations (none for the multiplication when the twiddle is 1), each twiddle is one load with its address operation. The first twiddle of a layer is read through a running pointer of that layer, held in an integer register with its stride: moving it to the next block of the group is 1 operation (a pass call forms the `k` strides, one shift per layer, and for an inverse pass also the shift counts (one addition per layer) and its base pointer (a shift and an addition); each group sets its `k` pointers for block 1 anew, 1 operation per layer, and a range of blocks that does not start at block 1 sets them by a shift and an addition (a subtraction for an inverse pass) per layer). In this fused leaf pass (the block-form passes use the four-block loop above), the blocks of a group after the first are processed eight at a time by a straight-line body (each block also advances the block address, 1 operation), then one at a time for the 0 to 7 that remain; for `n` such blocks the loop control is `1 + 3 * floor(n / 8) + 2 + 3 * (n mod 8) + 2` operations (the bound `n & ~7`, 3 per pass of eight, 2 when the main loop is left, 3 per remaining block, 2 when the second loop is left), and the group loop is charged 3 per iteration. The pointers, strides, shift counts and loop counters are integer registers. The register file is the machine restriction of claim.json: one register file of 387 words, 256 field registers of 256 bits plus 131 integer (address) registers (as the live entry cryptogakusei `1533f8f0` declares a file of 304 registers of 256 bits), counted in the memory (7(d)), every other value charged as a load or store (a block-form pass uses at most 256: the 128 data words, 127 twiddles and the butterfly temporary, as `ob128`; the fused leaf pass 18: the 16 data words, the twiddle operand and the butterfly temporary; the stage-C pass `ob128` uses 256: 128 data words, 127 twiddles and the butterfly temporary), and the 131 integer registers of the file for a call of `ob128` (the 128 row bases, the twiddle address, the position offset and the loop bound; fewer in the smaller kernels). Stage C (4.6) and the outer transforms of stage D (4.4.1, item 6) use column kernels: a column pass of `k` radix-2 layers (`k <= 7`) runs over `2^k` rows at `cnt` positions and keeps its `2^k - 1` twiddles in registers for the whole position loop (`ob8`: 8 data words, 7 twiddles and the butterfly temporary, 16 of the 18 words; `ob4`: 4 + 3 + 1). Per position it loads `2^k` elements, makes `k 2^(k-1)` butterflies at 3 operations each (2 where the twiddle is 1, below) and stores `2^k` elements; its position loop is written eight positions per pass (the positions of a pass are addressed by the position offset plus the constants 0 to 7 in the loads and stores themselves, and the offset advances once per pass), so its loop control is `F(cnt) = 1 + 3 floor(cnt / 8) + 2 + 3 (cnt mod 8) + 2` per call, not 3 per position; each load or store is 1 (base-plus-index, above; 2 in `ob3` and `ob2`, below). Charges in stage C: a call over `nb` blocks (`nb = 2^k`; 3 for `ob3`) is charged the call charge `2 * nb + 6` (`sc_ocall` of the cost model) plus the kernel constant plus the per-position charge times `cnt`: `ob128` `269 + 1600 cnt + F(cnt)`, `ob64` `139 + 704 cnt + F(cnt)` (per call their 127 or 63 twiddles loaded at 2 each, a load with its address operation, 3 of control and 2 per layer after the first: `269 = 254 + 3 + 12`, `139 = 126 + 3 + 10`; per position `2^k` loads and `2^k` stores, `k 2^(k-1)` butterflies at 3 : `1600 = 256 + 1344`, `704 = 128 + 576`), `ob32` `34 + 304 cnt + F(cnt)`, `ob16` `18 + 128 cnt + F(cnt)`, `ob8` `10 + 52 cnt + F(cnt)`, `ob4` `6 + 20 cnt + F(cnt)`, and for the radix-3 stage and a one-layer remainder `ob3` `7 + 22 cnt + F(cnt)` and `ob2` `5 + 11 cnt + F(cnt)` (their loads and stores 2 each with the address operation), with the loop of the calls at 3 per call and 2 on exit (a run of `L` layers is cut into passes of at most seven layers by the split of least charge, a dynamic program over the layer boundaries on the charges above at the run's row count and positions, a constant of the algorithm for each run); the outer transforms of stage D use the same passes, calls and charges, with `cnt` the positions of a block (4.4.1 item 6). The four 256-bit constants of the radix-3 stage (`W3[1]`, `W3[2]` and the two constants of the inverse and row kernels) are loaded into four words of the register file once per call of a region driver of the stage (4 loads, 8 operations) and used from the registers; the position kernels of the stage use at most 10 words for their own data, so the 4 constants and these words are within the 18 words of the generic passes. Twiddle 1 in the column kernels (the convention of the fused leaf pass above and of 1aa56884: a butterfly whose twiddle is 1 is its addition and subtraction, 2 operations): a column pass of `k` layers on a row of `2^a` points runs from the large-span end (forward) or towards it (inverse), and the butterflies with twiddle 1 of its layers are those at offset 0 of each block, `2^j` in its `j`-th layer, all in the call at offset 0 of each block (`2^k - 1` per position; `2^n - 1` per position over a run of `n` layers of a row); that call is a straight-line variant of the kernel without their multiplications, 1 operation less per such butterfly and position and 3 control operations more per such call. In the two-layer passes at the small-span end (the `ob4` pass of an inner transform, `ob4m` and the two boundary passes of 4.6) 3 of the 4 butterflies of each position and direction have twiddle 1 (both of the layer of span 2, one of the layer of span 4): 3 operations less per 4 points and direction.
* random words: the cost model's random-word primitive (an independent uniform 256-bit word) is one operation per word. The word of a draw is also loaded, stored into the cell `y` of the draw and addressed (one load, one store and three control operations), 6. A draw is that word (6), the reduction modulo `p` (three steps each of a comparison, a conditional branch and a field subtraction, 9, with the loop control of three iterations, 11), the conversion of the result to the internal representation (1), the entry (2) and the address of `y` (2): 31 operations. The shift of an isolation round is also tested for zero (5 operations) and, if zero, replaced by 1 (2 operations).
* the bit loops of inversion and exponentiation executed outside stages with a per-operation rule: 2,310 control operations per inversion.
* small-degree work in the line setup, the schoolbook `Z^((p-1)/2)` for `d <= 40` and the verification is charged generously: on top of every arithmetic operation 2 loads, 1 store and 6 control operations.
* (yukonautominer entry) the line evaluations of stage B and of the stage-F scan of 4.3G are executions of the line program `L` of Appendix L, 375 operations each, charged as operations (before: one unit, 636, each). Nothing is charged as a unit.
* Montgomery conversions: every conversion of an integer to or from the internal representation (for example the word converted in a draw, the exponent in the Taylor shift, the constants of the twiddle setup, the inputs of the two reference hashes and the six conversions of the output in stage H) is one Montgomery multiplication and is charged as one field multiplication. The constants of the permutation are stored in Montgomery form and need no conversion.
* output (stages H and I): in stage H the answer (two pairs, the digest and the centre) is converted out of the Montgomery representation (6 multiplications) and encoded as 64 hexadecimal digits each at 12 operations per digit and 5 per call. Stage I charges everything after the last step of the algorithm: the formatting of the report, 400 operations per byte of a buffer of 8,192 bytes (a decimal digit costs at most 44 operations, a copied byte at most 10, a conversion at most 150), 20,000 operations of report loops, 100 for the entry and the length check, one write system call at `10000 + 8 * 8,192` and one exit system call at 10,000 (a system call is 10,000 operations plus 8 per byte copied), and the bookkeeping of the stage (2 * 1,000).
* allocation: every array is taken from one preallocated arena; a block is a 64-byte header plus the payload rounded up to a multiple of 64 bytes (`need` bytes), and `need` decides the allocator. A block of more than 2^49 = 562,949,953,421,312 bytes comes from the pool, one region with two ends: its blocks follow each other in address order, each with a header (size, size of the previous block, in-use flag), no two free blocks are adjacent, and the unused middle between the two ends is one free block. Each allocation statement of the program uses one end of the pool, a constant of the statement: the statements (`g` of stage A, the block array of stage B, `MU` and `Y`, the work arrays of the Newton products, of a squaring step (in a chunked product of a squaring step, all its arrays except the accumulators of the square `R^2`, which use the low end) and of a shift, and the results inside the half-gcd: the quotient and remainder of a node and of the outer loop, the outputs of apply_inv and of the matrix products, every allocation of the lean stage D (`ld_new`, all sites `# pool:H`, including the working arrays of its block products), and the reversed `g` and the operand rev(X^v P1) of stage C step 1 (4.6)) use the high end, every other statement the low end, except that the copies of the remainders returned by a node that applies its second matrix (4.4, step (6)) are taken from the low end. A low request walks the blocks upward from the bottom of the pool, a high request downward from the top (the two sizes in the header give both neighbours, so the two walks are the same code mirrored); it takes the first free block with at least `need` bytes (the unused middle is the last block of either walk) and cuts the block from the side nearest its own end, and the rest stays a free block when it is at least 128 bytes (else it belongs to the block); a free merges the block with a free neighbour on either side, the unused middle included, the same code for both ends. Since no two free blocks are adjacent and a walk ends at the middle, a walk examines at most 2 P + 1 blocks, P the live blocks on its side of the pool, and one block examined is 13 operations (two comparisons with branches, two loads, the advance). A block of at most 2^49 bytes comes from the slab classes: the class `j` is the least `j >= 7` with `2^j >= need`, a slot is `2^j` bytes; a request takes the first slot of the free list of its class, else a new slot from the end of the slab area, and writes the class and the in-use flag into the header; a free puts the slot on the free list of its class. The allocators are charged per executed load, store, comparison, branch and address computation, inside the stage rows: a request of the pool 97 operations besides the walk (the statement that calls the allocator, the set-up, the split, the header stores, and a flat 64 for the statistics) and 13 per block examined, a request of a slab class at most `126` (the statement that calls the allocator, the class `j` by a binary search over 7..63 in 6 steps of 6 operations, the pop or the bump, the two header stores, and a flat 64 for the statistics), a free 81 for a slab block and at most 105 for a pool block (a free tests the size of the block to choose the allocator, in place of the test for a null pointer, which the program never needs). Every allocation of the walk is charged `1 + 120 + 13 (2 L + 1)` with L the live blocks at that point, which covers the pool (P <= L, the 97 operations and 13 per block examined) and the slab path (at most `126 <= 1 + 120 + 13` operations), and every free 105 (550 per allocation and 105 per free at 16 live blocks in stage E). The memory of both allocators is the arena of section 7.
* trial loop: the test of the trial counter, its increment and the bookkeeping of the trial, at most 12 operations per trial, are `TRIAL_EXTRA` = 12 in the ledger; the loop test and update of stage A are 5.
* the offline derivation of the constants is charged in section 6.2.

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
Otherwise, `k1 = ceil(k/2)` (`k1 = floor(n/2)` if `2 k1 > n`), `s = n - 2 k1`: (1) `R1 = hgcd(a quo x^s, b quo x^s, k1)` (the top parts, matrix wanted); (2) `(c, d) = R1^{-1} (a, b)` by NTT products (`apply_inv`): `c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `s = (-1)^h`, evaluated cyclically on `3 * 2^j` points (the high coefficients of `c` and `d` cancel, so the cyclic result is exact); the Good-Thomas rows are processed one at a time, and in each row `a` and `b` and each of the four matrix entries are transformed once (six forward transforms of a row) and the two output rows are inverse transformed (`conv_bilin_otf`), the sign of each output being absorbed in the scale factor `1/N`; (3) if `d = 0` or the next quotient degree `deg c - deg d` exceeds `k - d_1`
(`d_1 = deg R1`) return `R1` and `(c, d)`; (4) divide `c = q d + e` (`divrem_any`); (5) `k3 = k - d_1 - deg q`, `s3 = deg d - 2 k3`; if `s3 > 0`, `R2 = hgcd(d quo x^s3, e quo x^s3, k3)` (the top `2 k3 + 1` coefficients of `d` and the coefficients of `e` of the same degrees, read in place, matrix wanted), otherwise the call runs on `(d, e)`; this is the same top-coefficient lemma that step (1) uses (the quotients of a pair whose degrees sum to at most `k3`, and the stopping test, depend only on those coefficients; von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the same truncation as bradcush 1aa56884, its lemma 4.4), and 1aa56884 (its Appendix G.3) runs the node with and without it against plain Euclid; (6) only if the caller wants the pair, `(c', d') = R2^{-1} (d, e)` by `apply_inv`, each moved into an array of its own length; return `R1 Q R2` (matrix products by NTT, only if the matrix is wanted; the product of the two 2 x 2 matrices transforms each of the eight entries once per row, with the right-factor entries of one column pair held and the left-factor entries streamed, and inverse transforms the four outputs, `conv_bilin_otf` again).
The outer function `poly_gcd_own` repeats, while `deg b > 0` and `n = deg a > 192`: `(c, d) = hgcd(a, b, floor((n+1)/2))`, one division `c = q d + e` and `(a, b) := (d, e)`; at or below 192 it runs classical Euclid; at the end it scales the last nonzero remainder to be monic (one inversion, `deg + 1` multiplications). With `H-NORMAL` (9.5) stage D runs the normal-sequence procedure of bradcush (entry e6dcb600): every division tests that its quotient has degree 1 and every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter ; a zero remainder met inside hgcd or in the division of the outer loop also ends the trial (ABORT); on any other case the trial ends (ABORT) and the next centre is drawn (section 6.3).

**Division.** `divrem_any(a, b)`, `la - lb + 1` quotient coefficients `kq`: if `kq <= 64` or `lb <= 64` schoolbook (`poly_divrem_naive`); otherwise (`divrem_fast`) the reversed Newton identity: `q_rev = (a_rev * inv(b_rev mod x^kq)) mod x^kq`, `q = reverse(q_rev)`, `r = a - q b` (low `lb - 1` coefficients), with
the reciprocal by Newton iteration `g_{2t} = g_t - x^t (g_t * mid(f g_t))` and all products by `poly_mul`.

#### 4.4.1 The lean stage D (this entry; the stage D of bradcush 1aa56884, its section 4.4 and lemmas 4.4 and 4.8, credited)

This entry runs the half-gcd above with six changes, all from 1aa56884 (credited in the dependencies and the note), and a seventh, the apply plans of 0xplemonade ff21bd28 (item 7; credited likewise), charged by this model's rules of 4.2 and 4.5. They change where arrays live and which coefficients are formed, never a quotient: every quotient used is a quotient of the whole pair (lemma 4.4 above, and lemma 4.8 below).

1. *The base case in place.* For `k <= 96` the two remainders are two arrays and a division step with a quotient of two coefficients is one pass `r_k = a_k - q0 b_k - q1 b_(k-1)` written over the array of `a`; the roles of the two arrays swap. The four matrix entries are four arrays of `k + 2` elements allocated once, and `R := R Q` writes `r11 q + r12` over `r12`. No array is allocated or freed inside the loop.
2. *Matrix-only calls.* A call returns the reduced pair only when its caller wants it: the calls of the Euclid driver `poly_gcd_own` and, inside them, the second calls with `s3 <= 0`. Every call inside a first call, and every truncated second call, returns its matrix only.
3. *Windows.* In a node that wants its matrix only and has `s3 > 0`, the block products of `apply_inv` (or the plan of item 7) form only the top window of `c` and `d`: the coefficients of degree at least `s3 - 1` (lemma 4.8 (a)). Such a node tests that the coefficients of `c` and `d` at their normal leading degrees `la - h - 1` and `la - h - 2` are nonzero (2 tests, charged) and ABORTs otherwise, so it never reports a shorter remainder from a window.
4. *The two tests and the ABORT.* At every division the quotient test (the quotient has degree 1) and after every recursive call and every call of `poly_gcd_own` the return test (the call returned exactly its parameter as degree count; a zero remainder inside hgcd or in the outer-loop division also ABORTs), 2 operations each, charged wherever they execute. If a test fails the trial ABORTs: the allocator is reset to its state after initialisation (`1,000` operations, charged in section 6) and the next centre is drawn. On the normal remainder sequence neither test fails (6.3), so every division of stage D is the one-pass division by a quotient of two coefficients and the Newton division is never run.
5. *The top node in pieces.* Stage C leaves `g` and `R` in two pieces each, the coefficients `[0, cut)` and `[cut, l)` with `cut = 558,793,546,065,248,256`. The first call of `poly_gcd_own` frees the high pieces of `g` and `R` right after its own `apply_inv`; the pair `(c, d)` is then formed from the low pieces only (`c` first, by the block products of 4.5 with the window `[0, lc)`, `lc = m + 1 - k1`; then `r22` and `r12` are freed; then `d`; then `r11`, `r21` and the low pieces are freed). The pair `(d, e)` of the second call is written as two pieces at `cut2 = deg d + 1 - k3` and handled the same way.
6. *Block products of stage D.* Each product of apply_inv (unless the apply runs a plan of item 7), of the top node and of mat_mul uses the cheapest of the single transform, scheme (a) at block length 2^31 (one row of passes of 2^32 points) and scheme (c) at the block length 2^b of least charge (b = 6..31, transforms of 2^(b+1) points). The number of chunks is the least power of two that brings a chunk form to at most `m // 16` elements. The outputs are allocated first at their true lengths, the chunks accumulate into them, the working arrays follow and are freed at the end, and the operands are freed after the last chunk. This replaces, for stage D, the Blocks, Choice, stage-D and Scaling bullets of 4.5. There is no placement pass in stage D: each output of a scheme (c) product is untwisted straight into its window with the scaled weight `sign / (NB n2) * w^(-e)` (the sign of the output, the factor `1/NB` of the unnormalised inverse transform and `1/n2` of the outer transform applied here), charged 15 operations per product (the scale and the weight base), 7 per untwist call (the table entry and the scale loaded and the result stored, each 2 with its address operation, and one multiplication) and the chunk and outer-point loops; at r = 20 this is 5,413,390,310,285,496,475 operations per trial (130,104,208 scheme (c) products, 419,101,763,967,060,407 untwist calls), included in row D. The outer transforms of scheme (c) (across the `Q` arrays of a chunk at the `B` positions of a block, forward and inverse) are column passes with the stage-C kernels of 4.2: passes of up to seven radix-2 layers (`ob128`, and one `ob64`, `ob32`, `ob16`, `ob8`, `ob4` or `ob2` pass for the remaining layers) with base-plus-index loads and stores, `ob3` for the radix-3 stage; a call over `nb` arrays is charged `2 nb + 6` (the row bases of the arrays, the twiddle address, call and return) plus its kernel constant and its per-position charge times `B`, the loop of the calls 3 per call and 2 on exit, and the twiddle table of the transform 3 per entry. The assembly of a chunk, the untwist into the window and the fold of an outer point into the row of its chunk are loops of eight elements per pass (4.2), with 1aa56884's conventions for these three primitives (credited). The kernels `ocp`, `oax` and `ozf` of 4.5 are not used in stage D. The choice between the single transform and the block products counts every charge of each path, including the allocations and frees the block path adds.
7. *Apply plans (the direct whole-pair and fixed-slot apply plans of 0xplemonade's entry `ff21bd28`, read as text, re-implemented and charged in this cost model).* An apply `(c, d) = adj(R1)(a, b)` of steps (2) and (6) of 4.4 (`c = s (r22 a - r12 b)`, `d = s (r11 b - r21 a)`, `h = d_1`, `lc = la - h` and `ld = lc - 1` coefficients; in a node of item 3 only the coefficients from `w = s3 - 1` on) runs either the apply of item 6 and 4.4.2 (single-transform forms) or one of the two plans below, whichever has the smaller charge. The live peak of stage D with the plans is 90,364,032,691,093,285,376 bytes, below that of stage C (95,367,449,788,031,884,224 bytes), so no plan raises the memory (7). The lengths, budgets and windows of every call are fixed on the normal sequence (6.3), so this choice is a constant of the algorithm for each call of the walk: at r = 20, of the 2,966 distinct apply calls of the walk, 1,043 run a plan (787 direct, 256 fixed-slot; 251 of them on a window). A plan uses one transform size `N = 3 * 2^e`; both forms are priced at every `e = 2, 3, ...` up to the first with `N >= lc - w + h` (8 control operations and the plan set-up per size), and the cheapest is run; 80 operations of entry, the plan scale `1/N` (plan_invN, as for every transform) and 22 for the two length checks. A transform of an array of `l <= N` coefficients is `6` plus the radix-3 input stage over the `l` coefficients plus three rows of block-form passes (4.2); an inverse is `3` plus three rows of inverse passes plus the radix-3 output stage over the coefficients formed; the scaling by `s/N` of `t` outputs into their array is `8t + 5` (a load, a multiplication, a store and the loop step per coefficient). Both forms first transform the nonzero entries of `R1` into spectra of `N` points; `R1` is freed then when the call consumes it.
(i) Direct whole-pair (no window, `N >= lc`): `a` and `b` are folded modulo `X^N - 1` (10 per coefficient beyond `N`: two loads, the addition, the store, the loop step) and transformed into the operand spectra `A` and `B`; one pass over the `N` points forms `C = r22 A - r12 B` over `A` and `D = r11 B - r21 A` over `B` (per point six loads with their address operations, four multiplications, a subtraction and an addition, and the two stores at the addresses of the loads of `A` and `B`: 20; the eight-element loop of 4.2, `2 + for8(N)`); the two inverses form the first `lc` and `ld` coefficients and the scaled outputs are written. Since `deg c, deg d < lc <= N` the cyclic results are exact.
(ii) Fixed-slot (`B = N - h > 0`): the outputs from `w` (`w = 0` without a window) are cut into `nb = ceil((lc - w) / B)` blocks of `B` coefficients, handled from the highest to the lowest (`3 nb + 6` of loop control). Block `i` covers the outputs `[s, e)`, `s = w + i B`, `e = min(s + B, lc)`: it transforms the windows `[max(0, s - h), e)` of `a` and of `b` (at most `N` coefficients) into `A` and `B`, forms `C` and `D` in one pass over the `N` points (charged 24 per point: six loads and two stores with their address operations, four multiplications, a subtraction and an addition, 22; `2 + for8(N)`), inverse transforms both (all `N` outputs; the first block of an apply without a window only its outputs) and writes the scaled outputs `[s, e)` of `c` and `[s, min(e, ld))` of `d`; 20 of control per block. A window of `v <= N` coefficients times an entry of at most `h + 1` coefficients has at most `v + h` coefficients, so the cyclic wrap of length `N` reaches only the positions below `v + h - N`; the outputs of block `i` sit at the positions from `min(s, h)` of its window on, and `v + h - N <= min(s, h)` since `e - s <= B`, so they are exact. The form is used when the first block that reads a full window of `N` coefficients has index at most 8 (the blocks from it to the last but one are charged alike).
The outputs are written over `a` and `b` when the caller owns both and there is no window (the direct form reads `a` and `b` before it writes; a fixed-slot block writes `[s, e)` and the blocks after it read only positions below `s`), else into two arrays of `lc - w` and `ld - w` elements. Memory of a plan: the four matrix spectra and the two operand/output spectra, six arrays of `N` elements (lean stage-D allocations, 4.2), besides the pair and the outputs; no chunk form or accumulator.

**Lemma 4.8 (windows and pieces; 1aa56884's lemma 4.8).** (a) In a node that wants its matrix only, with `s3 > 0`, the rest of the node reads `c` only at degrees at least `s3` and `d` only at degrees at least `s3 - 1`. (b) In the top node, after the first call's `apply_inv` no operation reads `a` or `b` at degrees at least `cut`, and the low `lc` and `lc - 1` coefficients of `c` and `d` computed from `a mod X^cut` and `b mod X^cut` are the `c` and `d` of step (2); the same holds for `(d, e)`, `cut2` and `(c', d')`.
*Proof.* (a) The stopping test and the quotient test use `deg c` and `deg d`; the quotient `q = q1 x + q0` uses the top two coefficients of `c` and of `d`; and `e_i = c_i - q0 d_i - q1 d_(i-1)`. The second call reads only `d quo x^s3` and `e quo x^s3`, that is `d_i` and `e_i` for `i >= s3`, hence `c_i` for `i >= s3` and `d_i` for `i >= s3 - 1`. After it the node needs only `R1`, `q` and `R2` (and `s3 - 1 <= deg d - 1`, so the top two coefficients are inside the window). (b) The first call reads `a quo x^s` and `b quo x^s` and, after its `apply_inv`, only its own arrays; the top node then reads `a` and `b` only in step (2). For `i < lc <= cut` the coefficient `i` of `r22 a` is `sum_j r22_j a_(i-j)` with `i - j < cut`, so it equals the coefficient `i` of `r22 (a mod X^cut)`; `c` has length `lc`, so it is the low `lc` coefficients of `s (r22 (a mod X^cut) - r12 (b mod X^cut))`, and likewise `d`. For the second call, `cut2 = deg d + 1 - k3 >= lc'` with `lc' = deg d + 1 - h3` and `h3 = k3` on the normal sequence. QED

The charges of these steps are this model's (4.2, 4.5), not 1aa56884's: with this model's primitives, 1aa56884's conventions for the three primitives of item 6, the outer transforms on the stage-C column kernels (item 6) and the changes of 4.4.2, the walk gives row D of section 6.

#### 4.4.2 Scaled division and product forms (this entry; the stage D of weijiekoh a78f526e, its section 4.4, credited)

This entry runs the stage D of 4.4.1 with three changes from weijiekoh's entry a78f526e (credited in the dependencies and the note), charged by the rules of 4.2. They change how a division step and a single-transform product are computed; every quotient degree, every length of a polynomial and every branch of 4.4.1 is unchanged (lemma 4.9).

1. *Scaled division.* A division of `U` by `V` with a quotient of two coefficients and a divisor of at most 2,048 coefficients (every step of the base case and of the classical Euclid of `poly_gcd_own`, and the division of a node when its divisor is that short) is the scaled step `W = sigma U - (A x + B) V`, with `v = lc(V)`, `sigma = v^2`, `A = v lc(U)`, `B = v u' - lc(U) v'` (`u'`, `v'` the coefficients of `U` and `V` next below the leading ones). No inversion is executed: the inversion of `v` (the 330 field operations of `a^(p-2)` and the 2,310 control operations of its bit loop) is replaced by one more field operation of the set-up (5 against 4; 2 for a divisor of one coefficient), and each remainder coefficient costs one more multiplication, `sigma U_i` (per element 2 loads, 3 multiplications, 2 subtractions, 1 store, with the address operations and the loop control of 4.4). The matrix step is `R := R Q~` with `Q~ = [[A x + B, 1], [sigma, 0]]`: each row `(r_e, r_f)` becomes `(r_e (A x + B) + sigma r_f, r_e)`, one more multiplication per coefficient of `r_f`; at a node the product `R1 Q~` likewise. A division by a longer divisor is the exact division of 4.4. The quotient test and the ABORT are unchanged.
2. *Transform length from the output (apply_inv).* A single-transform `apply_inv` chooses its transform length `N` from the output length `lc = la - h`, not from `la`. `c` and `d` have lengths `lc` and `lc - 1`, at most `N`, so their reductions modulo `X^N - 1` determine them; the operands `a`, `b` and the four entries are read folded modulo `X^N - 1` as they are copied into a row (a coefficient of index `i >= N` is added into position `i mod N`: a load, an addition, a store and the loop step, charged 10 per folded coefficient per row read).
3. *Plain power-of-two length.* A single-transform product (of `apply_inv` or of the matrix products) may use a transform of `2^a` points (one row of the radix-2 passes of 4.2, no radix-3 stage; `2^a` divides `p - 1` for `a <= 32`), `2^a` the least power of two that holds the output, in place of the `3 * 2^b` points of the three-row form, whichever has the smaller charge. Its operands are copied into the row at 7 operations per coefficient and the rest of the row is zero-filled at 5 per position (a store with its address operation and the loop step) (folded as in item 2 when longer than the row); the pointwise products and the inverse passes are those of one row of the three-row form. The row of `2^a` points can be longer than the `3 * 2^b` points of the three-row form; the arrays of the chosen form are the ones allocated, and they are in the allocation sequence of section 7.

The choice between the single transform and the block products of 4.4.1 item 6 compares the charges of items 2 and 3; an apply may instead run a plan of 4.4.1 item 7 where that has the smaller charge. Lemma 4.8 is unchanged.

**Lemma 4.9 (scaled pairs).** With item 1, every remainder that stage D forms is a nonzero constant multiple of the remainder of the same index of the exact sequence of 4.4; every matrix entry has the degree of the exact one; and `apply_inv` returns nonzero constant multiples of the exact pair. *Proof.* If `U = alpha r_(j-1)` and `V = beta r_j` with nonzero constants, the exact quotient of `U` by `V` is `q = (A x + B) / sigma` (the quotient of degree 1 is fixed by the top two coefficients of `U` and `V`), so `W = sigma (U - q V) = sigma alpha r_(j+1)`, and `sigma = v^2 != 0`. Hence every degree, every quotient degree, every zero test and every branch (the quotient, return and window tests, the stopping tests) is that of the exact sequence, and so is every length and allocation. `A = v lc(U) != 0`, so the entries of `Q~` and of the products `R~` have the degrees of the exact ones. `adj(Q~) = [[0, -1], [-sigma, A x + B]]` maps `(U, V)` to `(-V, -W)`, so for `R~ = Q~_1 ... Q~_h` (and `R1 Q~ R2` at a node) `adj(R~) = adj(Q~_h) ... adj(Q~_1)` maps `(a, b)` to plus or minus the scaled pair at index `h`, which `apply_inv` forms (its sign `s = (-1)^h` of 4.4 multiplies both outputs by plus or minus 1). The top-coefficient lemma of 4.4 steps (1) and (5) holds for the scaled step as for the exact one: `A`, `B` and `sigma` are read from the top two coefficients, and the coefficient `i` of `W` reads `U_i`, `V_i` and `V_(i-1)` only. The last nonzero remainder is made monic at the end (4.4), so `G` is the monic gcd. QED

#### 4.4.3 Aligned budgets and the inversion-free node on three rows (this entry; the half-gcd of bradcush 4bcabff8, credited, as ported in our r = 3 entry bcf8e01c)

This entry runs the half-gcd of 4.4.1 and 4.4.2 with two changes. Neither changes a quotient, the stopping tests or the result: every call returns the matrix of the first `h` quotients of its pair, `h` equal to its parameter on the normal sequence.

1. *Aligned split.* A node of parameter `k < 2^54` gives its first call the parameter `k1 = 2^(b-1) - 1`, `b` the bit length of `k`, in place of `ceil(k/2)` (`k1 = floor(n/2)` if `2 k1 > n`, as before); the second call takes the parameter left over, `k3 = k - h1 - deg q`, as in 4.4 step (5). A node of parameter at least `2^54` splits as before. The top-coefficient lemma of 4.4 steps (1) and (5) holds for every `k1 < k`: the quotients of the first call are fixed by the top `2 k1 + 1` coefficients of the pair, and the second call continues the same sequence (von zur Gathen and Gerhard, Modern Computer Algebra, chapter 11; the split point is free). The point is that a parameter `2^j - 1` splits into `2^(j-1) - 1`, one division and `2^(j-1) - 1`, so below `2^54` most calls have a parameter of that form.
2. *The inversion-free node.* A call that wants its matrix only (the first calls and the truncated second calls of 4.4.1 item 2) with parameter `k = 2^j - 1`, `7 <= j <= 31`, reads the top `2k + 2` coefficients of its pair (its caller takes `s` and `s3` of 4.4 one smaller; by lemma 4.8(a) the windowed `c` and `d` of item 3 then start one degree lower) and runs bradcush's inversion-free half-gcd (entry 4bcabff8, with the transform reuse of b30de9bf; read as text only, ported and charged in this cost model as in our r = 3 entry bcf8e01c). Remainders are kept up to nonzero constants by pseudo-division, `lc(b)^2 a = Q b + e` with `Q` of degree 1 on the normal sequence: this is the scaled step of 4.4.2 item 1 (`sigma = lc(b)^2`, `Q = A x + B`), so the matrix the node returns is a product of the matrices `Q~` of 4.4.2 and lemma 4.9 applies to it and to every pair formed from it. A node of parameter `2^j - 1` makes two child calls of parameter `2^(j-1) - 1`; its products run on `3 * 2^(j-1)` points, the rows `Y - 1`, `Y + 1`, `Y - i` (`Y = X^n`, `n = 2^(j-1)`), each a transform of `n` points in the block form of 4.2 after a twist, joined by a 3-row CRT for `(c, d) = adj(M1)(a, b)` on the window; then the pseudo-division and the product `M = M1 [[Q, 1], [lc(b)^2, 0]] M2` on the two rows `Y - 1`, `Y + 1` only (`2n` points; 2-row CRT `lo = (u + v)/2`, `hi = (u - v)/2` with the `1/2` folded into the `1/n` of the inverse, 10 operations per point). The product needs no third row: on the normal sequence every quotient has degree 1 and the scale of a step is a constant, so a matrix of `s` steps has entries of degree at most `s`; the entries of `M1`, `M2` (budget `n - 1`) have degree at most `n - 1` and those of `M` at most `2n - 1 < 2n`, and the values on the `2n` points with `X^(2n) = 1` determine `M` exactly (the 2n-point product of van der Hoeven, arXiv 2212.12389, Prop. 7, here without its leading-coefficient correction). A node reaches its product only after the quotient tests of its children and of its own pseudo-division have passed (6.3), so the degree bound holds whenever the product runs. These `2n` points are the row `Y' - 1` (`Y' = X^(2n)`) of the parent, so the values of `M` there are returned to the parent with no transform; each child returns the row `Y - 1` values of its matrix, the row values of `M1` are kept from the apply and reused in the product, and of `M2` only the row `Y + 1` is transformed (both rows when its children are base cases, which return coefficients only). The twist of the row `Y - i` needs a root of unity of order `4n = 2^(j+1) <= 2^32`, the 2-part of `p - 1`, hence `j <= 31`. The base case (parameter 63) runs two remainder steps per pass over its window. Every pseudo-division tests that its quotient has degree 1 and every call tests on return that it removed exactly its parameter (2 operations each); on any other case the trial ends (ABORT, 6.3). The node returns its matrix in coefficient form in four arrays of `2^j + 1` words (entries of lengths `k + 1`, `k`, `k`, `k - 1`), which the caller uses as in 4.4.1.

**The two loops of the node (this entry).** *Fold.* The window of `a` (`4n'` coefficients, `n' = 2^(j-1)`) and the window of `b` (`4n' - 1`) are read once and the three rows `Y - 1`, `Y + 1`, `Y - i` are formed in one loop of eight positions per pass (4.2), position by position: `a_0 + a_2` and `a_1 + a_3` (2), their sum and difference for the rows `Y - 1` and `Y + 1` (2), and `(a_0 - a_2) + i (a_1 - a_3)` for the row `Y - i` (4, with the multiplication by `i`): eight field operations, four loads and three stores, each load and store with its address operation, 22 per position, and `2 + for8(n')` for the loop (`for8` as in 4.2), once for `a` and once for `b`; the twist of the rows `Y + 1` and `Y - i` by their running factors (2 per point and row) and the three forward transforms follow. This is charged in place of the row-by-row formation of the rows from the window, which per row copied the first chunk (4 per coefficient, and `3 n' + 2` of loop control) and folded the other three chunks into it in one accumulating loop (7 per coefficient, 8 on the row `Y - i`, and `3 (3 n') + 2` of loop control). *Two-output pass.* On each of the three rows of the apply one pass forms `C = r22 A - r12 B` and `D = r11 B - r21 A` from the row values of `a`, `b` and the four entries of `M1`; and in the product `M = P M2`, `P = M1 [[Q, 1], [b^2, 0]]`, on each of the two rows `Y - 1`, `Y + 1` one pass per column of `M2` forms the two entries of that column of `M` from the four entries of `P` and the column. Each is the two-output pass of 4.4.1 item 7 (i): six loads with their address operations, four multiplications, two additions or subtractions and two stores at the addresses of the loads of the two operands, 20 per point, and `2 + for8(n')` for the loop. This is charged in place of two pointwise passes per output. The bodies of the two loops, eight positions each, `8 * 22 + 3 = 179` and `8 * 20 + 3 = 163` instructions (3 of loop control), are counted as code in 7(a). Neither loop adds an array: the fold fills the six row arrays of the apply and a two-output pass writes over its operands, the arrays counted in the node arena. 0xplemonade's entry `8b1eb62a` (r = 7), whose note itemizes the node as fused two-output pointwise rows, was read as text and prompted charging the maps as two-output passes, priced here by the direct apply row of `ff21bd28`; no number or program is taken from it.

Charges (the rules of 4.2): for the rows that the two loops above do not form (the four entries of `M1` and of `M2` on their rows), a row of a product costs the copy of its window (4 per coefficient: a load and a store, each with its address operation), the zero fill of the rest of the row (2 per slot), the fold of a window longer than the row (7 per coefficient, 8 on the row `Y - i` with its multiplication), the twist (2 per point on the rows `Y + 1` and `Y - i`: the running factor and the multiplication), the forward transform of `n` points in the block form of 4.2 plus 10; the pointwise products are the two-output passes above; the inverse transform of a row plus 10, with `1/n` (row `Y - 1`) or the untwist times `1/n` (2 per point) fused into the CRT, which costs 22 per point (10 field operations, 3 loads, 3 stores, each load and store with its address operation); every loop carries the loop control of 4.2 (`3 n + 2`). The pseudo-division costs 30 and 13 per coefficient of the window the second child reads; the values of `Q` and of `M1 Q` cost 25 per point on each row of the product, which has the two rows `Y - 1`, `Y + 1` only (its 2-row CRT 10 per point, above); a node costs 40 for its call, 14 bump-arena operations (the allocations and releases of its working arrays) of 10 each, and its return tests 4. The scales `1/2^a` (`a <= 30`) are a table of 31 words built at the entry of stage D (one allocation; `1/2 = (p + 1)/2` an immediate, 29 multiplications, 30 stores, the loop), and the twist roots come from the twiddle table of 4.2. A matrix-only call on the node costs 40, the four allocations of its matrix and the allocation and release of its bump arena (the allocator of 4.2), and the node, `node(j) + 10`; the arena of the node holds at most `34,359,738,112` words (`j = 31`), far below the stage-C peak (section 7). Per trial on the normal sequence:

| j | parameter `2^j - 1` | `node(j) + 10` | calls per trial |
|---:|---:|---:|---:|
| 7 | 127 | 279,271 | 23 |
| 8 | 255 | 679,441 | 23 |
| 9 | 511 | 1,632,675 | 85 |
| 10 | 1,023 | 3,830,087 | 84 |
| 11 | 2,047 | 8,828,015 | 21 |
| 12 | 4,095 | 20,078,943 | 21 |
| 13 | 8,191 | 45,182,815 | 21 |
| 14 | 16,383 | 100,790,911 | 21 |
| 15 | 32,767 | 223,200,735 | 21 |
| 16 | 65,535 | 493,677,197 | 21 |
| 17 | 131,071 | 1,084,843,273 | 21 |
| 18 | 262,143 | 2,370,555,169 | 83 |
| 19 | 524,287 | 5,155,020,401 | 20 |
| 20 | 1,048,575 | 11,162,232,369 | 20 |
| 21 | 2,097,151 | 24,078,366,417 | 82 |
| 22 | 4,194,303 | 51,763,618,097 | 81 |
| 23 | 8,388,607 | 111,242,448,351 | 18 |
| 24 | 16,777,215 | 238,305,077,339 | 18 |
| 25 | 33,554,431 | 509,030,637,171 | 80 |
| 26 | 67,108,863 | 1,084,462,510,019 | 79 |
| 27 | 134,217,727 | 2,304,897,176,451 | 78 |
| 28 | 268,435,455 | 4,888,080,423,971 | 15 |
| 29 | 536,870,911 | 10,345,416,554,115 | 77 |
| 30 | 1,073,741,823 | 21,893,107,598,129 | 76 |
| 31 | 2,147,483,647 | 46,240,693,149,101 | 346,944,627 |

The nodes charge `16,042,962,889,831,956,246,536` operations of row D in all (346,945,716 calls; the sizes `j` with no call on the normal sequence have no row); the aligned split and the node give row D = `83,850,665,956,050,378,690,010`.

### 4.5 Products longer than `3 * 2^32` points (block mode)

The bullets of earlier entries on the coefficient-domain stage C are not repeated: stage C is 4.6, which uses this section only for the Newton reciprocal and the q product of its step 1. Stage D uses 4.4.1 item 6.

At this r the transforms of 4.3 and 4.4 would have up to `3 * 2^59` points (the square of stage C, `2m - 1 = 1,490,116,119,384,765,623` coefficients) and `3 * 2^58` points (`m + 1`, the products by `g`, and the products by the half-gcd matrices, whose entries have several blocks). The field has no root of unity of such an order (`p - 1 = 2^32 * 3 * q'`). Grok (xAI), job 140, determined the cost of multiplying polynomials of lengths `3 * 2^34`, `3 * 2^36` and `3 * 2^38` over this field and recommends the block NTT (its scheme (a)) for `3 * 2^34` and `3 * 2^36` and the same split with an outer transform across the blocks (its scheme (b), the outer FFT) for `3 * 2^38`: a product is cut into blocks, the blocks are transformed with the longest available transform, and the products of block spectra are summed in the transform domain. Grok job 140 checked both schemes against schoolbook on random products of length `2^14` with a transform cap of `2^10` (every coefficient equal, and the counted multiplications and additions equal to its formulas, `551,999` and `890,850` for scheme (a)). Both schemes are the same operations at every block count; at the lengths of this r we apply them by the charging rules of 4.2. The schemes, as used by the algorithm:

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

**Points.** Here `h = 2^32` and `K` is the number of cosets of each point set (not the number of centres of 4.1). `H` is the subgroup of order `h` of `F_p^*`, with generator `omega = 5^((p-1)/h)`, which has order `h` because 5 is a non-square. Put `u_k = 5^k`, `C_k = u_k H` and `n_k = u_k^h = z^k` with `z = 5^h`. `p - 1 = 2^32 * 3 * 463 * q1 * q2` with `q1 = 539,204,044,132,271,846,773` prime, and `z^((p-1)/q1) != 1`, so the order of `z` is at least `q1 > 2K`. Hence the nodes `z^k` (`k < 2K`) are distinct and the cosets `C_k` are pairwise disjoint (`C_j = C_k` if and only if `z^(k-j) = 1`). Our script `zorder_check.py` (standard library) checks these three facts: `q1` is prime by a deterministic Miller-Rabin test with the bases up to 41 (valid for `n < 3.3 * 10^24`), `z^((p-1)/q1) != 1`, and `5^((p-1)/2) != 1`; all three hold. At r = 20: `m = 745,058,059,692,382,812`, `K = ceil((m + 1)/h) = 173,472,348`, `n1 = K h = 745,058,061,420,331,008 = m + 1,727,948,196`. Put `O1 = C_0 u ... u C_(K-1)` and `O2 = C_K u ... u C_(2K-1)`, `M(Y) = prod_(k<K) (Y - z^k)` and `P1(X) = M(X^h)`. `P1` has degree `n1`, is squarefree, has root set exactly `O1`, and on a coset `C_k` with `k >= K` it is the nonzero constant `M(n_k)`.

**Representation.** A polynomial `f` of degree `< n1` is determined by its values on `O1`, and also by its values on `O2`. Write `f = sum_(j<h) X^j F_j(X^h)` with `deg F_j < K`. Then `f mod (X^h - n_k) = sum_j F_j(n_k) X^j`, so the values of `f` on `C_k` are the transform of size `h` of `(u_k^j F_j(n_k))_j`. Each array holds the values coset by coset, in the output order of the inner transform. The inner transforms of the cosets of an array are made together, as column passes across the cosets (position = coset, stride `h`): column passes of at most seven layers for the 32 layers, split by least charge (4.2), in place on the array.

**Lemma 4.6 (the step).** Let `g` be monic of degree `m` with `g(x) != 0` on `O1`. Let `R~` have degree `<= m`, and let `u0` be the polynomial of degree `< n1` with `u0(x) = -R~(x)^2 / g(x)` on `O1`. Then `W = (R~^2 + u0 g) / P1` is a polynomial of degree `<= m - 1`, and `W = R~^2 P1^(-1) mod g`. On `C_k` with `k >= K`, its values are `(R~(x)^2 + u0(x) g(x)) / M(n_k)`. *Proof.* `R~^2 + u0 g` vanishes on the `n1` distinct roots of the squarefree `P1`, so `P1` divides it. Its degree is at most `max(2m, n1 - 1 + m) = n1 + m - 1` because `n1 >= m + 1`, so `deg W <= m - 1`. Modulo `g`, `W P1 = R~^2`, and `P1` is invertible modulo `g` because `g` has no root in `O1`. The values follow from `P1(x) = M(n_k)` on `C_k`. QED. So the invariant `R~_i = S^(e_i) P1 mod g` passes from step to step with `R~' = X^b W` (`e_(i+1) = 2 e_i + b`, `deg R~' <= m`). The same argument with `R~` in place of `R~^2` leaves the Montgomery form (step 7).

**Lemma 4.7 (extension).** Let `f` have degree `< n1`, with its values on `O1` given. The inverse inner transform of each coset gives `h u_k^j F_j(n_k)`. Fix a position `j`, write `F = F_j`, and put `s_i = F(z^i) z^(-i) / M'(z^i)` and `kappa(e) = 1/(z^e - 1)` for `1 <= e <= 2K - 1`. Then `F(z^(K+t)) = M(z^(K+t)) sum_(i<K) s_i kappa(K + t - i)` for `t < K`. *Proof.* `deg F < K`, so `F` is the Lagrange interpolant of its values at the `K` distinct nodes, and `z^(K+t) - z^i = z^i (z^(K+t-i) - 1)` with `1 <= K + t - i <= 2K - 1`. QED. The direction `O2 -> O1` is the same with the nodes `z^(K+i)`. The sum is a cyclic convolution of length `Lx = 3 * 2^27 >= 2K` with a fixed kernel, and no index wraps.

**The stage** (the eight steps of 1aa56884, with our parameters at r = 20). The exponent `E = (p-1)/2` starts from `S^v` with `v = 2^57`, a multiple of `h` below `m` (`VSHIFT = 2`: two more squaring steps and a shorter reciprocal), and runs `196` steps, `45` of them with `b = 1` (with the Graeffe prefix of 4.3G: exponent `(p-1)/2^32`, `165` steps, `45` with `b = 1`).
1. *Barrett start:* the reciprocal of the reversed `g` modulo `X^ell`, `ell = 144,115,189,803,804,069`, by the Newton iteration of 4.3 with the products of 4.5. Then `q = floor(X^v P1 / g)` by one product (`Kq = 33,554,433` rows).
2. *`g` on `O1` and on `O2`* by the chirp evaluation of section 3 (one convolution of length `Le = 2^29 >= 3K - 1` per position) and `2K` forward inner transforms.
3. *`R~_0` on `O2`:* `q` evaluated at the nodes of `O2` (`Lq = 2^28`), then `R2 := u_k^v M(n_k) - R2 * G2` pointwise. This gives the values of `X^v P1 - q g = X^v P1 mod g`.
4. *`R~_0` on `O1`:* an extension `O2 -> O1` (lemma 4.7).
5. *`-1/g` on `O1`* by Montgomery's batch inversion per coset in chunks of `2^16` elements (the `2^16`-element batch-inversion prefix of 0xplemonade's entry `ff21bd28`): per chunk the prefix products into one auxiliary array of `2^16` elements (a load, a multiplication, a store), one inversion with its zero test and the backward pass (two loads, two multiplications, the negation, a store), 9 of chunk control; 20 per coset. A zero prefix product means `g` vanishes on `O1`, and the trial ABORTs as in 4.4.1 item 4 (allocator reset, ledger row 'ABORT reset') after a prefix of the charged work; the probability is below `2^-103.2` with the Graeffe prefix (9.2(b)).
6. *The loop*, for each bit `b`: `R1 := R1^2 G1` (`u0` on `O1`); the extension `O1 -> O2`; `R2 := x^b (R2^2 + R1 G2) / M(n_k)`; the extension `O2 -> O1`. By lemma 4.6 the invariant holds after every step.
7. *Leaving the Montgomery form:* `R1 := R1 G1`, the extension `O1 -> O2`, `R2 := (R2 + R1 G2) / M(n_k)`. `R2` now holds `R = S^E mod g` (degree `< m`).
8. *Coefficient form for stage D:* `R2` and `g` are interpolated in place (inverse inner transforms, then two chirp correlations of length `Lx` per position), each into two pieces, the coefficients `[0, cut)` and `[cut, l)` with `cut = 558,793,546,065,248,256`, which the top node of stage D frees early (4.4.1, step 5).

**Kernels.** Every column pass of this section, the pruned first and last passes included, runs its position loop eight positions per pass with the control `F(cnt)` per call (4.2), not 3 per position. In the loop, the last two forward layers of the inner transforms, the pointwise step and the first two inverse layers are one column pass per boundary: on `O1` (`9 + 44 cnt + F(cnt)`) per position 4 loads, 4 butterflies, for each of the 4 elements a load of `G1`, a squaring and a multiplication, 4 inverse butterflies and 4 stores; on `O2` (`11 + 61 cnt + F(cnt)`, `27 + 70 cnt + F(cnt)` for `b = 1`) the same with the load of `1/M(n_k)` and per element the loads of `R2` and `G2`, a squaring, two multiplications and an addition (`b = 1`: the factor `u_k` and two more multiplications per element, and per call the four `omega^e` of its rows, each the product of one entry of each of two tables of `2^16` entries, `omega^e = T1[y] T2[x]` for the position `p = x 2^16 + y` with exponent `e = 2^16 rev16(y) + rev16(x)` in the bit-reversed output order of the inner transform, `T1[y] = omega^(2^16 rev16(y))`, `T2[x] = omega^(rev16(x))`: two loads with their addresses and one multiplication per value, 12 more per call than one load per value from a table of `h` entries, the 12 being in the constant `27`; the two tables are built at `10` per entry), within the 18 words. The extension is computed in a coset-major group buffer (`L` rows of `VCNT` positions) with column passes (`ob128`, `ob64`, `ob32`, `ob16`, `ob8`, `ob4`, `ob2` as the layer count needs; `ob3` for the radix-3 stage): the first forward pass reads the `K` input rows from the coset array with their factors and skips the zero rows; the last two forward layers, the product by the kernel spectrum and the first two inverse layers are one pass (`ob4m`, `13 + 36 cnt + F(cnt)`: 4 data words, 3 + 3 twiddles and 4 spectrum words); the last inverse pass forms and writes only the rows `K .. 2K - 1`, with their factors, into the coset array.

**Charges** (the components sum to row C of section 6):

| component | operations |
|---|---:|
| inner transforms in the batches of stage C (column passes of 4.2 at `cnt` = the number of cosets; forward / inverse, per point of a coset, without the position-loop control `F(cnt)` of each call) | 60 / 60 |
| geometric phase of one extension (250.940 per element of `n1`) | 186,964,682,507,269,812,494 |
| one extension with its `2K` inner transforms | 275,064,888,178,716,518,636 |
| one loop step, `b = 0` / `b = 1` | 554,646,690,772,115,673,576 / 556,323,071,427,491,287,528 |
| tables: `30 K` constants, the two `omega` tables of `2^16` entries, the kernel spectra | 32,142,377,567,740 |
| Newton reciprocal (step 1, with its allocations) | 1,222,736,096,956,920,008,130 |
| product for `q` (step 1) | 309,710,818,484,326,795,931 |
| evaluation of `g` (step 2, geometric part) | 275,937,597,381,943,603,468 |
| `2K` forward inner transforms of `g` (step 2) | 88,100,205,511,050,180,171 |
| step 3 | 183,945,774,306,842,119,449 |
| step 4 (one extension, without the two boundary layers of its forward inner transforms) | 271,828,542,178,787,928,298 |
| step 5 (batch inversion in chunks of `2^16`) | 11,019,858,477,874,574,078 |
| (this entry) the value-domain Graeffe prefix of 4.3G before step 1: own tables and allocations `32,152,578,174,602`, `g` on `O1` and `O2` (step 2) `364,037,802,892,993,783,639`, 31 steps at `289,286,573,733,749,821,638` (the Graeffe pass `5,960,464,505,240,435,924` and one extension between cosets of `H'` at `283,326,109,228,509,385,714`, its Toeplitz part one convolution, Appendix G4), the interpolation of `g^(31)` (this entry: one of the two interpolations of step 8, plus `10^9`) with its kernel `461,679,485,703,085,389,415` | 9,793,601,106,494,901,818,434 |
| step 6, the loop: 165 steps (45 with `b = 1`; this entry, was 196) | 91,592,141,106,890,988,767,880 |
| step 7 (with one fused two-layer column pass at the boundary) | 292,829,866,384,668,236,338 |
| step 8 (two interpolations) | 923,358,714,265,150,236,910 |
| allocations, exponent scan, zero fills, end of stage | 10,200,606,862 |
| stage C of one trial, with the stage bookkeeping of 1,000 (ledger row C) | 104,965,209,719,486,032,444,689 |

The inner transforms are column passes and the geometric phase uses the register-blocked kernels above (the outer-kernel convention of 1aa56884). With the pieces of 4.4.1 every coset access of a row pass (the pointwise passes, the batch inversion, the rows read or written by an extension) also selects the base of its piece (a comparison and a branch, 2 operations), and every column pass splits its coset loop at the piece boundary (4 operations per call); both are included in the figures above. Every charge depends only on `m` and the exponent, not on the coefficients.

**Memory.** The loop holds `R1`, `R2`, `G1` and the array of `g` (which holds `g` on `O2` during the loop and `g` in coefficient form at the exit): four arrays of `n1` elements. It also holds the tables and the group buffer of `VCNT = 2^10` rows of `Lmax = Le = 2^29` elements (the longest kernel), and one transform row of `Lmax` elements; the tables are the `30 K` constants, the two `omega` tables of `2^16` entries and the kernel spectra, and step 5 adds one array of `2^16` elements. The live peak of stage C is `3.0000` arrays of `n1` above its entry , plus the array of `g` from stage A. Section 7 walks these allocations with the rest of the trial.

### 4.3G The value-domain Graeffe prefix on the cosets of H^2 (this entry; the method of our entries `479bd57c` (r = 9), `bdc5ccfe` (r = 12) and `9a6e5a1a` (r = 10))

Notation: `H`, `h = 2^32`, `omega`, `C_k = 5^k H`, `z = 5^h`, `O1`, `O2`, `K = 173,472,348` and `n1 = K h` are those of 4.6. `H' = H^2 = <omega^2>` has order `h' = 2^31`, and `-1 = omega^(2^31)` lies in `H'`. In the transform order of 4.6 (position `p` of a coset `vH` holds the value at `v omega^rev32(p)`), the first half of `vH` (`p < 2^31`, even exponents) is the coset `vH'` in its own transform order (`rev32(p) = 2 rev31(p)`) and the second half is `v omega H'` (`rev32(p) = 2 rev31(p - 2^31) + 1`). So the `2K` cosets of `O1` and `O2` are the `4K` cosets `5^k H'` and `5^k omega H'`, `k < 2K`, and the two arrays of `g` on `O1` and `O2` (step 2 of 4.6) hold `g` on `U_0 u omega U_0`, `U_0 = 5^0 H' u ... u 5^(2K-1) H'`. In this section `omega` plays the role that `zeta` (of order `2h`) plays in the prefix of our r = 9 and r = 12 entries: no element of order `2h` exists here (`h = 2^32` is the whole 2-part of `p - 1`).

Definition and lemma. For `f` monic of even degree `m` write `f(X) = E(X^2) + X O(X^2)`; its Graeffe transform `f~(Y) = E(Y)^2 - Y O(Y)^2` satisfies `f~(X^2) = f(X) f(-X)` and is monic of degree `m` with roots the squares of the roots of `f`. `m = 745,058,059,692,382,812` is even. Stage C first replaces `g` by `g^(31)`, then runs the eight steps of 4.6 with the exponent `e' = (p-1)/2^32`, and stage D takes `G = gcd(g^(31), R - 1)`. Lemma (the r = 4 Graeffe entry `31cc7f83`, our `479bd57c`): `G` is the product of `(Y - y)` over the distinct `y = S^(2^31)`, `S` a usable root of `g_c`; for if `S_i^(2^31) = u^(2^32)` with `u` in `F_p^*` then `S_i = u^2 xi` with `xi^(2^31) = 1`, so `xi` is in `F_p`, `xi = w^2` with `w^(2^32) = 1` (`2^32 | p - 1`), and `S_i = (u w)^2` is a nonzero square of `F_p`; conversely `S = v^2` gives `S^(2^31) = v^(2^32)`. So `1 <= deg G <= k(c)` when `k(c) >= 1`, `deg G = 0` when `k(c) = 0`, and `G` divides `Y^e' - 1` (squarefree, split); the event `E_c` of 9.2 gives `1 <= deg G <= DMAX`.

Point sets. For a step `t = 0..30` the polynomial `f = g^(t)` (degree `m < n1`) is held by its values on `X_t = U_t u omega U_t`, `U_t = v_0^(t) H' u ... u v_(2K-1)^(t) H'`, `v_k^(0) = 5^k`, `v_k^(t+1) = (v_k^(t))^2`, in the two arrays of step 2 (the `2K` cosets `v_k^(t) H = v_k^(t) H' u v_k^(t) omega H'` of `H`, each in the transform order of 4.6: `U_t` in the first halves, `omega U_t` in the second halves). The node of a coset `vH'` of `H'` is `v^(h')`: the nodes of `U_t` are `n_k = z'^(k 2^t)` with `z' = 5^(2^31)` and those of `omega U_t` are `-n_k`. All `4K` nodes are distinct for every `t <= 31`: the order of `z' = 5^(2^31)` is divisible by the prime `q1 > 4K` of 4.6 (`q1` divides the order of `z = z'^2`, 4.6), and `(j - k) 2^t` with `0 < |j - k| < 2K` is not divisible by `q1`, so `n_j / n_k` has order divisible by `q1` and is neither `1` nor `-1`.

One Graeffe step `t -> t + 1`. (i) The Graeffe pass: in a coset `vH'` (its own transform order) `x` and `-x = x omega^(2^31)` sit at positions `2i`, `2i + 1`, and `f~(x^2) = f(x) f(-x)` is the value at `x^2` in `v^2 H'^2`, the first half of the coset `v^2 H'` of `H'`, at position `i`; the same over `v omega H'` gives the values at `x^2 omega^2`, its second half. The outputs, `n1` values of `f~` on `U_(t+1)` (the cosets `(v_k^(t))^2 H'`, `k < 2K`), are written in place into the first halves: each coset of `H` is processed whole, first its half `vH'` (outputs at positions `i < 2^30`, each written after its inputs at `2i`, `2i + 1`, all at least `i`), then its half `v omega H'` (outputs at positions `2^30 + i` of the first half, whose inputs there, the pairs of `vH'` at `2^30 + i` and above, have already been consumed). Charge, itemised under 4.2 (per output point two loads and one store, each with its address operation, 6, and one multiplication; per four outputs the two pointer updates and the loop control of the loop unrolled by four, 4: 8 per output point): 20 per half-coset and 20 per pass: `G_PASS = 8 n1 + 40 (2K) + 20 = 5,960,464,505,240,435,924`. (ii) The node set, at run time: the representatives squared, the `4K - 1` kernel values `-1/(r^e + 1)` (one batch inversion), the constants `M(-n_l) = r^(2K l) prod_(k<2K) (1 + r^(k-l))` and `M'(n_i) = r^(i (2K-1)) prod_(k != i) (1 - r^(k-i))` (the nodes are geometric, `n_k = r^k`, so these come from prefix products of the `1 +- r^e`, `|e| < 2K`, in `O(K)` operations, and one batch inversion), the kernel spectrum of the convolution below (this entry: one forward transform of length `2 Lx`; `6c691173`: three of length `Lx`, for its three order-`K` blocks) and the factor tables: at most four times the table row of 4.6 (its `30 K` constants, the `omega` tables and its kernel spectra), charged `KERNEL = 4 * 32,142,377,567,740 = 128,569,510,270,960` per change of node set. (iii) One extension from `U_(t+1)` (the first halves) to `omega U_(t+1)` (the second halves), the extension of lemma 4.7 on the `2K` cosets of `H'`: with the nodes `n_k = z'^(k 2^(t+1)) = r^k` of `U_(t+1)` (`r = z'^(2^(t+1))`), per position `j < 2^31`, `F(-n_l) = M(-n_l) sum_(i<2K) s_i kappa'(l - i)` for `l < 2K`, with `M(Y) = prod_(k<2K) (Y - n_k)`, `s_i = F(n_i) n_i^(-1) / M'(n_i)` and `kappa'(e) = -1/(r^e + 1)` (`-n_l - n_i = -n_i (r^(l-i) + 1)`): a Toeplitz matrix `T` of order `2K` applied to the `2K` scaled inputs. Charge (Appendix G, `EXT2`): (a) the `2K` inverse inner transforms read the first halves and their first pass writes into the second halves (out of place, so the values of `U_(t+1)` stay for the next Graeffe pass; the later passes and the `2K` forward transforms work in the second halves); they are column passes of 4.2, run per array (the `2K` cosets of `H'` lie in the two arrays of `O1` and `O2`, `K` cosets of `H` each) at `cnt = K` positions per call as in 4.6, of 31 layers in each direction (a transform of a half of a coset of `H` is the transform of 4.6 without the layer that joins the two halves). Bound: per array, the `K` inverse 31-layer transforms (on the first halves, `2^31` points each) and the `K` forward 31-layer transforms (on the second halves) together touch the `K h` elements of the array once per layer, in column passes at `cnt = K` positions with the same number of calls per pass as the `K` forward 32-layer inner transforms of that array in step 2 of 4.6, and with one layer fewer (the least-charge split of 31 layers is at most a 32-layer split with one layer removed from one of its passes of at least 3 layers, and a pass of fewer layers is charged less, 4.2; forward and inverse column passes are charged alike in stage C, 4.2); over the two arrays the `2K + 2K` transforms are at most the `2K` forward 32-layer inner transforms of step 2 of 4.6, `88,100,205,511,050,180,171`, which is below the inner-transform part of an extension of 4.6, `275,064,888,178,716,518,636 - 186,964,682,507,269,812,494 = 88,100,205,671,446,706,142`, charged here. On top, `4 n1 = 2,980,232,245,681,324,032`: the output address of every store of the out-of-place first inverse pass (one operation per store, `n1`; the pass keeps only its `2^k` input row bases in the integer registers of 4.2, so its outputs do not use base-plus-index addressing), and the rest as margin (it also covers the reading of 4.6 in which the inner transforms of an extension have 30 layers per direction, the boundary passes of the loop holding the other two: one widened pass per direction, 1.5 per element and less than `0.04` per element of call charge); (b) (this entry, Appendix G4) `T` is applied as one cyclic convolution of length `2 Lx = 3 * 2^28 >= 4K - 1` (lemma 4.7 in one piece): the scaled inputs `s_i` in rows `i < 2K`, the kernel vector `k[e] = kappa'(e - 2K)` for `1 <= e <= 4K - 1` (zero elsewhere), and `F(-n_l) = M(-n_l) c[2K + l]` read from the rows `2K + l`, `l < 2K`. Every linear index `2K + l - i` lies in `[1, 4K - 1]`; the sums `i + e` reach `6K - 2`, which wraps only to rows at most `6K - 2 - 2 Lx = 235,527,718 < 2K`, so no output row is touched. Per group of `VCNT = 2^10` positions (`2^21` groups) the convolution runs in one group buffer of `2 Lx` rows under the Good-Thomas map `n -> (n mod 3, n mod 2^28)`, with the passes of the geometric phase of 4.6: a pruned `ob3` input stage that reads the `2K` input rows (in the second halves, after the inverse transforms of (a)) with their running factors (two input rows in the columns `b < 78,509,240`, one in the others; a single input at the radix-3 position `a != 0` is charged its two twiddle products); 26 radix-2 layers per row and direction in column passes `6 + 6 + 7 + 7` (the least-charge split of 4.2); `ob4m` (the last two forward layers, the product by the kernel spectrum and the first two inverse layers); and a pruned inverse `ob3` stage that forms only the rows `2K .. 4K - 1` and writes them with their factors into the second halves. Counted under the charges of 4.2 (Appendix G4, `conv_count.py`): `91,669,684,055,891` per group, plus a margin of `2^27` per group and `2 (7 * 4K + 2)` per extension for the factor resets: `X_CONV = 192,245,542,741,871,084,580` per extension (`258.0` per element of `n1`). The same program applied to the geometric phase of 4.6 itself (length `Lx`, `K` input rows, rows `K .. 2K - 1` out, `2^32` positions) gives `187,067,854,693,194,752,532`, `0.055 %` above the `GEO` charged in 4.6, a consistency check only (the base's own counting program is not attached and is not reproduced exactly); `X_CONV` rests on its own itemisation under 4.2. This replaces the three products of order `K` and the staging schedule of `6c691173` (`1.5 GEO + 14 n1 = 290,877,836,620,789,352,853`); its staging and output buffers and two of its three kernel spectra are no longer used. (c) `KERNEL` as in `6c691173` (one kernel spectrum, one forward transform of length `2 Lx`, in place of three of length `Lx`): `EXT2 = 283,326,109,228,509,385,714`. One step `289,286,573,733,749,821,638` (a loop step of 4.6 with `b = 0` is `554,646,690,772,115,673,576`); 31 steps `8,967,883,785,746,244,470,778`. After the 31st extension `g^(31)` is known on `X_31`, the `2K` cosets `v_k^(31) H` of `H`.

The prefix, before step 1 of 4.6: its own tables and allocations (the table and allocation rows of 4.6, `32,142,377,567,740 + 10,200,606,862`); `g` on `O1` and `O2` into the two arrays exactly as step 2 of 4.6 (`275,937,597,381,943,603,468 + 88,100,205,511,050,180,171`); the 31 steps; the interpolation of `g^(31)` from its values on the first `K` cosets `v_k^(31) H` of `X_31` (geometric nodes `(v_k^(31))^h`, distinct as above; `n1 >= m + 1` points; the inverse inner transforms and the two chirp correlations of step 8 with the kernel of these nodes, charged (this entry) as one of the two identical interpolations of step 8, which interpolates `R2` and `g` with the same program, `923,358,714,265,150,236,910 / 2 = 461,679,357,132,575,118,455`, plus a margin of `10^9`, and `KERNEL`) into the array of `g` in the form stage B leaves it; then the arrays and tables are freed. Prefix total `9,793,601,106,494,901,818,434` (`6c691173`: `13,312,881,573,872,943,253,352`). Stage C then runs the eight steps of 4.6 on `g := g^(31)` with `e' = (p-1)/2^32`: 165 loop steps (120 with `b = 0`, 45 with `b = 1`), the base's 196 less its last 31, all with `b = 0` (`(p-1)/2 = 2^31 * 3 q'`, `3 q'` odd). Row C `= 112,365,656,026,926,716,507,111 - 31 * 554,646,690,772,115,673,576 + 9,793,601,106,494,901,818,434 = 104,965,209,719,486,032,444,689` (Appendix G).

Exactness. Every map is exact (the Graeffe identity, exact inner transforms, the exact Lagrange interpolation at distinct nodes); no premise is added to the time or the memory. The zero test of step 5 of 4.6 concerns `g^(31)`; its bound is 9.2(b) (`2^-103.2`). A toy-size run of the H^2 form itself (`h = 2^5`, `K = 3`, `m = 94`, 6 steps, Appendix G3) checks the half-coset layout, the pairing and output positions, the block split of the order-`2K` Toeplitz product (used by `6c691173`, superseded in this entry) and the extension to the negated nodes against direct evaluation; the zeta form of our earlier entries is Appendix G2; the one-convolution form of the extension (this entry), with the exact pruned radix-3 formulas that are counted, is checked by Appendix G4.

Stage F (the scan). Stage E returns a root `y` of `G`, `y = S^(2^31)` for a usable root `S = s0^2`; then `s0^(2^32) = y`, the solutions of `s^(2^32) = y` are `t eta^i`, `i < 2^32`, for `t = y^u`, `u = (2^32)^-1 mod (p-1)/2^32` (because `y^((p-1)/2^32) = s0^(p-1) = 1`) and `eta` of order `2^32`; `eta^(2^31) = -1`, so `i < 2^31` covers every `s` up to sign, and `F(c + s) = F(c - s)` does not depend on the sign. The scan evaluates `F(c + s)` and `F(c - s)` on the line (each evaluation one execution of `L` at `c' + s` and `c' - s`, 375 operations, Appendix L; `L(c' + s) = L(c' - s)` exactly when `F(c + s) = F(c - s)`, `OUTSCALE != 0`) for `s = t eta^i`, `i = 0, 1, ...`, and stops at the first equality; it reaches `+-s0` at the latest, and any `s != 0` with `F(c + s) = F(c - s)` gives a collision by 2.4 (stage G verifies it). Per candidate at most `770` operations (`s := s eta` 1, `c' + s` and `c' - s` 2, two executions of `L` with their calls `2 * (375 + 2)`, the comparison and its branch 2, the loop 3, a move 1: 763; charged 770; before this entry two evaluations at `636 + 2`, charged 1,400), `2^31` candidates at most, `6,000` for `t = y^u` (field operations at 10, the stage-F rule of section 6) and `301` for `c' = c + E0_0` and the loads of the 150 literals of `L` with their addresses: row F `47,012 + 6,000 + 301 + 2^31 * 770 = 1,653,562,462,273`. `eta` and `u` are offline literals (6.2a: `eta` is the literal `5^t R` of 6.2(b), `u` adds at most 2,000 operations, inside the declared cap).

Memory. The prefix runs at the entry of stage C, where the live set is the twiddle table and the array of `g`, and holds two arrays of `n1` words and its tables: `2.0000` arrays above the entry of stage C against the `3.0000` of the stage-C live peak of 4.6; the two arrays are taken from the low end of the pool and freed, last allocated first freed, before stage C proper, which restores the entry state of the pool; the prefix's tables are slab blocks of the classes of the stage table, freed before stage C proper builds its own. The pool is unchanged; the prefix and scan code add `32,768` bytes, and its group buffer and kernel spectrum are counted as slab area (section 7): (this entry) one group buffer of `2^10 * 3 * 2^28` words (`3 * 2^43` bytes, a slab block of class 45) and one kernel spectrum of `3 * 2^28` words (class 35), `2^45 + 2^35 = 35,218,731,827,200` bytes, counted without crediting any reuse (`6c691173`: three buffers and three spectra, `105,604,655,874,048` bytes); the convolution passes add `32,768` bytes of code.

## 5. Why the output is a collision

By sections 2-3 and 4.3G: a root `y` of `G = gcd(g^(31), R - 1)` is `S^(2^31)` for a usable root `S` of `g_c`, and the scan of stage F finds `s != 0` with `F(c+s) = F(c-s)` (it reaches `+-sqrt(S)` at the latest), `c+s != c-s`, so the canonical pairs of section 2 differ and collide. Stage G recomputes both reference hashes and compares them; the algorithm outputs only if they are equal and the pairs differ; it never outputs a non-collision. This section is a statement about the output of a successful run, and holds for every coin sequence. It contains no probability.

## 6. Ledger: worst-case operation count (primitive operations; `C(20) = 636`)

Notation: `T_fixed` = init (twiddle table) + setup (the line) + the plan_invN misses + stage H + stage I; `T_trial` = stages A to D of one trial, stage E at its cap, stages F and G, the trial loop and the allocator reset after an ABORT (charged in every trial); `T_off` = the offline derivation of section 6.2, counted exactly (136,785; at most 138,785 with the literal `u` of 6.2a, and at most 670,532 with the literals of Appendices L and B) and charged at its declared cap 1,000,000. The claim is `N_max = T_fixed + K * T_trial + T_off` with `K = 1` (one centre, section 9.2), and `time_log2 = ceil_5(log2(N_max / 636))`.

Every stage is charged by the rules of section 4.2 where it executes. Every trial is charged as if its gcd had degree 0 in stages A to D (the larger case), and in addition with stage E at its cap, stage F at its worst case and stage G.

| row | what is charged | operations |
|---|---|---:|
| init | twiddle table of `2^(32-1)` elements (`ntt_init(32)`: 5 operations per element, loop control, the roots of unity, the inversions of the setup) | 17,179,887,292 |
| setup | the line (`line_setup`) | 4,910 |
| A (per trial) | stage bookkeeping 1,000, loop test and update 5, the coin draw 31, one allocation | 1,382 |
| B (per trial) | `115648232` cosets of `6,442,450,944` points, each point with two executions of `L` (at `c' + s` and `c' - s`; section 3, Appendix L) at `375` operations each, the point loop on root tables `15,165,536,666,302,697,030` (Appendix B) and the loads of the literals of `L` (`34,694,469,600`), the interpolation (yukonautominer entry, second change, Appendix B.R): `346,944,696` inverse transforms of `2^31`-point rows in block form `43,051,217,780,554,010,664`, the fused pass (3-point combines, untwist, input of the solve) `10,679,165,564,204,613,632`, the geometric solve of the cosets (two correlations of length `268,435,456` per position, transforms in block form) with the stores `392,033,655,181,981,777,920`, the leading coefficient, constants and bookkeeping `1,000,000,000,000` (was `1,490,272,499,175,564,475,572` for the `115648232` inverse transforms of size `6,442,450,944`, the solve and the normalisation; Appendix G) | 1,019,723,122,292,985,824,846 |
| C (per trial) | (this entry: after the Graeffe prefix of 4.3G) `S^((p-1)/2^32) mod g^(31)` in the value domain (section 4.6): the Barrett start (Newton reciprocal and the product for `q`), the evaluations of `g` and `q`, the batch inversion, `165` steps (45 with `b = 1`; this entry, after the Graeffe prefix of 4.3G), each two pointwise passes and two extensions, the exit and the two interpolations | 104,965,209,719,486,032,444,689 |
| D (per trial) | half-gcd of `(g^(31), R - 1)` (sections 4.4, 4.4.1, 4.4.2, 4.4.3), charged for the normal remainder sequence with the quotient and return tests; any other sequence ends the trial after a prefix of this work (section 6.3) | 83,850,665,956,050,378,690,010 |
| E (per trial, cap) | `Z = 64` rounds at degree `DMAX = 16` (below) | 166,079,773 |
| F (per trial) | `t = y^u` and the scan of at most `2^31` candidates at 770 (4.3G, two executions of `L`), `c'` and the literals of `L` (301); square root, back-map (below) | 1,653,562,462,273 |
| G (per trial) | two reference hashes: `1000 + 10 * 2 * 636 + 32` | 13,752 |
| trial loop | the test and increment of the trial counter and the bookkeeping of the trial: at most 12 | 12 |
| ABORT reset (per trial) | the reset of the allocator when a test of stage D (quotient, return or window) or the zero test of stage C (4.6 step 5) fails and the trial ends (section 6.3): the 47 free-list heads (classes 7 to 53), the end of the slab area, the two ends of the pool and the header of its free middle block; at most 1,000, charged in every trial | 1,000 |
| plan_invN misses | one per distinct plan size (56 sizes, 3,089 each) | 176,073 |
| H | canonical encoding of the output (6 conversions, 384 digits) | 5,644 |
| I | output of the answer: formatting (`400 * 8,192`), loops, entry, one `write`, one `exit_group` | 3,384,436 |
| offline | sections 6.2, 6.2a: `T_off <= 670,532` (136,785 counted exactly, the literals of 6.2a and of Appendices L and B counted by L.5), charged at the declared cap | 1,000,000 |
| **N_max** | `T_fixed + T_trial + T_off` | **189,835,598,799,500,309,976,092** |

Row C is the sum of the charges of section 4.6; row D is the charge of the half-gcd of sections 4.4, 4.4.1, 4.4.2 and 4.4.3 with the products of 4.5, on the normal remainder sequence (6.3).

`N_max = 189,835,598,799,500,309,976,092` operations `= 298,483,645,911,164,009,396.37` units, `log2(N_max / 636) = 68.0162137853`, claimed as `68.01622` (rounded up at five decimals; yukonautominer entry, second change, Appendix B.R: the interpolation of stage B itemised; `a6f5ffe3` had `190,880,107,259,149,134,049,448`, `68.02413`; yukonautominer entry: rows B and F by `L` and the point loop of Appendix B, Appendix G; `b078e118` had `191,441,616,663,340,387,780,951`, `68.02837`; that entry, with the one-convolution extensions and the half interpolation of the Graeffe prefix of 4.3G; `6c691173` had `194,960,897,130,718,429,215,869`, `68.05465`; the base had `198,842,062,967,774,594,730,173` operations, `68.08309`, whose stated logarithm `68.19824603091805` is a stale figure: `log2(N_max / 636) = 68.0830862034` for the base's own `N_max`).

Stage B charges each of the `1,490,116,122,840,662,016` evaluations as one execution of the line program `L`, `135 + 12 * 20 = 375` operations (Appendix L, checked against the reference rounds in L.2); the point loop of Appendix B, `15,165,536,666,302,697,030` (was `187,754,631,477,923,414,018` for the loop of the base, `252` per point and 2), and the loads of the literals of `L` at each coset (`34,694,469,600`) are charged on top; the inverse transforms, the solve and the normalisation are charged `43,051,217,780,554,010,664 + 10,679,165,564,204,613,632 + 392,033,655,181,981,777,920 + 1,000,000,000,000 = 445,764,039,526,740,402,216` (yukonautominer entry, second change, Appendix B.R; was `1,490,272,499,175,564,475,572`, not itemised; section 3).

Stage E at its cap. The trial enters stage E only when `1 <= deg G <= DMAX`; stage E opens with 1,000 (stage bookkeeping) and runs a round for each pass of the isolation loop until `deg G = 1` or `Z` rounds have been made. A round at current degree `d` costs `R(d)`: the coin draw 31, the zero test of the shift (5, and at most 2 for the replacement of a zero draw by 1) and one negation; the Taylor shift (`taylor_shift`: two allocations, three loops of `d + 1` steps with their loads, stores and loop control, the schoolbook product of two polynomials of `d + 1` coefficients, two inversions and one exponentiation by `d`); `Z^((p-1)/2) mod G` by schoolbook square-and-multiply (`pow_half`: 253 modular squarings, each `2d + 3 d (d-1)/2 + 2 d^2` field operations and an allocation and a free, and 45 multiplications by `Z`, each `2d` field operations; because the memory-access charge adds 9 operations per field operation, every field operation of `pow_half` is charged 10); two classical gcds (`gcd_cl`: at most `d` outer iterations, each with one inversion charged `2,640` operations (the 330 field operations of `x^(p-2)` and the 2,310 control operations of its bit loop), at most `2d + 1` division steps, each charged at the largest row length); the copies, the tests and the frees. The cap charges every one of the `Z` rounds at `d = DMAX`, because `R(d)` is non-decreasing in `d`: `R(16) = 2,594,979`, of which `pow_half` is 2,471,032, the Taylor shift 11,700 and the two gcds 54,395 each. All allocations are charged at `L <= 16` live blocks (550 per allocation, 105 per free): in stage E the live blocks are the twiddle table, `G`, `S`, `S - 1`, `S + 1` and the two gcd arrays (at most 8), and at most four more inside the Taylor shift or the modular squaring. `E_cap = 1,000 + 3 + 64 * R(16) + 114 = 166,079,773`.

Stage F. After the stage bookkeeping (1,000), 12,000 control operations for the Tonelli-Shanks control and 2 more, the field operations of stage F are charged 10 each (the memory-access charge): the powers by `q` and by `(q+1)/2`, Tonelli-Shanks with parameter `m` falling strictly from 32 (an outer step with parameter `m` costs `m` squarings and 2 multiplications: at most `sum_(m=1)^(32) (m + 2) = 592`), and two back-maps (three fifth-root powers `x^e`, `e = (4(p-1)+1)/5`, two multiplications, two additions, two subtractions each), plus one addition and one subtraction: at most 3,401 field operations, so `F = 13,002 + 10 * 3,401 = 47,012`. (This entry: stage F first runs the scan of 4.3G, charged in row F; the Tonelli-Shanks charge above is kept as an overcharge.)

Every figure above is an upper bound that the algorithm meets or exceeds for every coin sequence and every target value (stage D by section 6.3): each loop bound is a constant or a function of `m` only, the trial loop is capped at `K` and tested at the start of each trial, the isolation loop is capped at `Z` rounds of degree at most `DMAX`, and the operations of each stage are counted under the rules of section 4.2.

### 6.2 Offline derivation of the literals (preprocessing)

The literals of the sources are computed once, offline, from `p` and the organizer's 192 round constants and 9 MDS entries, one literal at a time (working set: at most 16 words of 32 bytes and a 64-byte digit buffer); each is the value of one closed formula, with no search and no choice. Count in the primitives of 4.2 (orchard-field-ram-v2: every field operation, load, store and control operation is 1): a field operation is charged 4 (the operation, two operand loads, one store), a 64-bit word operation 3 (the operation, one load, one store), a hexadecimal digit 5 (its load, the table load, a shift, an or, the loop control). (a) Input: 202 values of 64 hexadecimal digits (`p`, the 192 round constants, the 9 MDS entries), 324 each with the 4 word stores: `65,448`. (b) Field literals, 489 field operations: `2 = 1 + 1` (1); `R = 2^256 mod p`, `2` squared 8 times (8); `R^2 mod p` (1); the Montgomery forms `x R mod p` of the 201 organizer constants (201); `2^65 R mod p` (`2` squared 6 times, times `2`, times `R`: 8); `5 = 2 + 2 + 1` (2); `5^t R mod p` with `t = (p-1)/2^32`, the odd part of `p - 1` (the exponent written `q` in the Tonelli-Shanks of stage F; 223 bits, 46 of them 1: 222 squarings, 45 multiplications, times `R`: 268); charged `4 * 489 + 3 * 222` (the bit steps of the square-and-multiply) `= 2,622`. (c) Word literals, 90 word operations: `p - 1` (4), `t` (a shift by 32 over 4 words, 12), `(t+1)/2` (16), `(p-1)/2` (12), `p - 2` (4), `e = (4(p-1)+1)/5` (a shift by 2 into 5 words 15, plus 1, a division by 5 word by word 10: 26), `-p^-1 mod 2^64` (5 Newton steps `x <- x (2 - p_0 x)` from `x = p_0`, 3 each, and a negation: 16); charged `3 * 90 = 270`. (d) Output: 211 literals of 64 hexadecimal digits (the 201 Montgomery forms, `R`, `R^2`, `2^65 R`, `5^t R`, `t`, `(t+1)/2`, `(p-1)/2`, `p - 2`, `e`, `p`), 324 each, and `-p^-1 mod 2^64` (16 digits, 81): `68,445`. `T_off = 65,448 + 2,622 + 270 + 68,445 = 136,785` operations over the 212 literals. The ledger charges the declared cap `1,000,000 >= T_off` (`preprocessing_log2 = 20`, `2^20 = 1,048,576`), inside `N_max`: a counted bound, not a premise. The algorithm uses no other offline result: the line, its minors and the twiddle table are computed at run time and charged in `setup` and `init`. The leading coefficient `f_D(0)` of section 2.3 is a fact used in the proof; the algorithm re-derives it (stage B tests that the leading coefficient of `g_c` is nonzero and normalises by it).

6.2a (this entry) The Graeffe prefix and the scan use `eta = 5^t` (order `2^32`, `t = (p-1)/2^32`), the literal `5^t R` of 6.2(b) already, and add one literal, `u = (2^32)^-1 mod t` (`t` odd): `k = -t^-1 mod 2^32` by 5 Newton steps `x <- x (2 - t_0 x)` on the low word (3 word operations each) and a negation, then `u = (1 + k t)/2^32` (a one-word by four-word product, 8 word operations with the carries, an addition and a shift by 32 over five words, 15): at most 50 word operations, 150 operations; its output, 64 hexadecimal digits, 324: at most 2,000 in all. (yukonautominer entry) The 150 literals of `L` (its 149 constants and `E0_0`) and the 454 words of the root tables of Appendix B (224 table entries, their inverses and 6 row constants), counted by the program of L.5 in the charges of 6.2 (field operation 4, square-and-multiply bit step 3, output literal 324): `L`, `52,343` field operations (153 inversions among them) and `38,986` bit steps, `4 * 52,343 + 3 * 38,986 + 150 * 324 = 374,930`; the root tables, `1,699` field operations and `537` bit steps, `4 * 1,699 + 3 * 537 + 454 * 324 = 155,503`; at most `900` for the word operations of `e3`, `en` and of the exponent `(p - 1)/(2B)`; the literal `1/2` of Appendix B (in the representation of 6.2; it equals the row-0 inverse constant of the tables and is charged anyway), at most 30 word operations and its output, `414` (working set: the two arrays of the batch inversion of the 227 table values and the current literal, at most 512 words, `16,384` bytes, section 7; the batch inversion is needed: 227 separate inversions would add about `468,000`). `T_off <= 136,785 + 2,000 + 374,930 + 155,503 + 900 + 414 = 670,532`, inside the declared cap 1,000,000 that the ledger charges.

### 6.3 Stage D charged for the normal remainder sequence, with the ABORT (bradcush, entry e6dcb600)

Row D of the ledger charges the half-gcd of section 4.4 for the normal remainder sequence of `(g_c^(31), R_c - 1)` (4.3G): every quotient of degree 1, the case of the premise `H-NORMAL` (9.5). Two tests make every other sequence end the trial: (a) the quotient test: every division (the re-centering division of a node, the division of each repetition of the outer loop, each step of the base case) tests that its quotient has degree 1 (2 operations); (b) the return test: every call `hgcd(a, b, k)` tests on return that it removed exactly its parameter, `h = k` (2 operations); (c) the window test of 4.4.1 item 3 (2 tests, 2 operations each); a zero remainder inside hgcd or in the outer-loop division also ends the trial. On a failed test the trial ends (ABORT): the arrays of the trial are released by resetting the allocator to its state after the twiddle table (1,000 operations, charged in every trial) and the next centre is drawn. Lemma (prefix; e6dcb600, its 6.3(a)-(c)): while every quotient so far has degree 1, every length, recursion parameter and allocation of the program equals that of the normal case, because each call splits at k1 = ceil(k/2) (at k1 = 2^(b-1) - 1, b the bit length of k, when k < 2^54, 4.4.3) and, with every quotient of degree 1, every degree in the tree is fixed by m and the number of quotients so far and the parameters of the second call and of the outer loop are fixed by `m` alone. At the first quotient of degree other than 1 either the quotient test of that division fails, or the call stops below its parameter with a nonzero remainder and the return test of its caller fails before the result is used. Every remainder that the outer loop's hgcd calls and divisions produce has degree at least 94 (n >= 193), so a gcd of degree at most 94, and so every gcd of degree at most DMAX, first appears in the classical Euclid below degree 192, after a prefix of the degree-0 work. A zero remainder anywhere earlier (gcd degree above 94, a failed trial anyway) ends the trial at that test. So every trial executes a prefix of the operations and of the allocation sequence charged for the normal case, and the time bound of section 6 and the memory bound of section 7 hold for every remainder sequence; only the success probability depends on the sequence (9.2(b)). Row D of section 6 is this charge, `83,850,665,956,050,378,690,010`.

## 7. Memory

Five terms make up the memory.

(a) The code and static data of an implementation of the algorithm: 399,216 bytes of code, 32 of initialised data and 4,851,196 of static tables and buffers (the 8,192-byte output buffer and the tables of the stages), and at most 907,520 bytes for the straight-line block bodies of 4.2 (for `k = 1, ..., 7`, forward and inverse: the four-block and one-block bodies and their group-0 variants, at most `10 (2^(k+1) + 3k 2^(k-1) + 3)` instructions of at most 16 bytes each): 6,157,964 bytes; and 32,768 bytes (at most 2,048 instructions of 16 bytes) for the routines of this entry, the apply plans of 4.4.1 item 7, the chunked batch inversion and the two `omega` tables of 4.6 and the pass splits of 4.2: 6,190,732 bytes; and 32,768 bytes (at most 2,048 instructions of 16 bytes) for the routines of the node of 4.4.3, the loop bodies at eight positions per pass of `8 c + 3` instructions for a charge of `c` per position (4.2): the row copy (4) 35, the zero fill (2) 19, the fold-accumulate (7, 8) 59 and 67, the twist (2) 19, the pseudo-division (13) 107, the values of `Q` and of `M1 Q` (25) 203, the 3-row CRT (22) 179, the 2-row CRT (10) 83, the base-case remainder loop (13 and 9 in one body, 22) 179 and its matrix-column loop (22) 179, and the table of the scales 100, 1,229 instructions in all, with its call, arena and test code inside the 2,048: 6,223,500 bytes; and 5,472 bytes for the two row bodies of the node of 4.4.3 (the fold row, `8 * 22 + 3 = 179` instructions, and the two-output row, `8 * 20 + 3 = 163`), 342 instructions of at most 16 bytes: 6,228,972 bytes. (yukonautominer entry) `65,536` bytes more for the line program `L`, its 150 literals and the 454 words of the root tables as static data, the shared literal-load routine, the point loop of Appendix B and the scan (itemised in Appendix B). (yukonautominer entry, second change, Appendix B.R) `137,439,019,008` bytes more for the interpolation of stage B: `65,536` bytes of code (the fused pass, its rotations, the leading-coefficient path and the routine of the once-per-trial constants) and `137,438,953,472` bytes of static buffers and tables of the solve (itemised in section 7 and Appendix B.R).

(b) The arena, which serves every array of the largest trial (the heap is inside the memory of the implementation; nothing is requested from the system at run time). Each block has a 64-byte header and a payload rounded up to a multiple of 64 bytes (section 4.2). The arena is the capacity of the allocator of section 4.2 on the allocation sequence of one trial, found by simulation (the second trial repeats the first from the same state: a trial frees every array but the twiddle table, and the simulation checks that the pool is back to that state). The simulation records every allocation and free of the trial in the order of the program (the twiddle table, stage A, stage B, stage C, stage D; the temporary arrays of one call are allocated in the order of the walk and freed in the reverse order), checks that these events reproduce the live-set walk of every stage (bytes in use, peak, live blocks), and runs the allocator on them. By the prefix lemma of section 6.3 every size in the sequence is a function of `m` and of the shape of the recursion on the normal sequence (and the block counts of the products), so the sequence is the same for every input. The two-ended pool takes the blocks of more than 2^49 bytes and is simulated address by address (two lists in address order, the low one from the bottom and the high one, for the statements marked `# pool:H`, from the top; the first free block that fits on the request's side is cut from the side nearest its end; a free merges with its free neighbours and with the unused middle); its capacity is the largest sum of the extents of the two ends over the trial, `95,367,431,861,802,369,408` bytes (after stage C `95,367,431,861,802,369,408`, after stage D `95,367,431,861,802,369,408`), plus 128 bytes so that the unused middle is always at least 128 bytes. The live-set peak of the same sequence is `95,367,449,788,031,884,224` bytes and the arena is `1.00020` times it: the blocks that die first are taken from the top and the long-lived ones from the bottom, so the holes left by freed blocks are small. The slab classes take the blocks of at most 2^49 bytes (a block of at most `2^j` bytes gets a slot of `2^j` bytes; the free list of the class first, else a new slot from the end of the slab area), so the slab area is the sum over the classes of the peak number of live blocks of the class times `2^j`: `19,137,274,759,308,416` bytes. Stages E to I hold at most 16 live arrays of at most 17 elements (16 slots of 1,024 bytes), and the allocator keeps 47 free-list heads (classes 7 to 53) and the end of the slab area (48 words, 384 bytes): `16,896` bytes with a margin of 128. The arena is `95,386,569,136,561,694,848` bytes (the three terms, rounded up to 64 bytes), in the stage with the highest pool address, D. The peaks of the live set per stage (twiddle table, `g`, `F` and the live set of the stage; the arena above is larger): A 23,841,858,034,170,069,184; B 47,683,715,999,620,661,504; C 95,367,449,788,031,884,224; D 90,364,032,691,093,285,376; stage E and the later stages hold the twiddle table and a few arrays of at most 17 elements. The walk of stage D is the walk of the normal remainder sequence (6.3) with the pieces and windows of 4.4.1, its apply plans (item 7: six arrays of `N` elements and the outputs per plan) and 4.4.3: every array of stage D has the length the normal sequence gives it, and a trial with any other sequence ends (ABORT) after a prefix of these allocations, so the walk bounds every trial. The largest transform has `3 * 2^32` points and uses roots of unity of order 3 and `2^32` (`p - 1` is divisible by 3 and by `2^32`); products that would need a longer transform are computed by blocks (section 4.5). The largest buffers are those of stage C (section 4.6: `R1`, `R2`, `G1` and the array of `g`, `n1 = 745,058,061,420,331,008` elements each, the tables and the group buffer; the Newton phase of its set-up holds three arrays of `ell` elements and the forms of one product) and those of stage D (4.4, 4.4.1; the single-transform products of 4.4.2 allocate the rows of the form they use, and the sequence above contains them); the arrays of 4.4.3 (the table of 31 scales, the four matrix arrays of `2^j + 1` words and the node arena of at most `34,359,738,112` words of each matrix-only call) are blocks of at most `2^41` bytes, below the pool threshold `2^49`, and are inside the slab area above.

(c) A stack bound of 65,536 bytes.

(d) The register file of the machine of claim.json: one file of 387 words (256 field registers and 131 integer address registers), each counted as a 256-bit word, 12,384 bytes.

(e) The working set of the offline derivation of section 6.2: 16 words of 32 bytes and the 64-byte digit buffer, 576 bytes; (yukonautominer entry) `16,384` bytes more for the batch inversion of the root tables (6.2a).

Total of the base `cc60df26`: (a) + (b) + (c) + (d) + (e) = `95,386,569,136,568,002,316` bytes `= 2^66.37041`. Total of `b078e118`: term (a) `65,536` bytes more (below) and the slab area of the arena `2^45 + 2^35 = 35,218,731,827,200` bytes more (this entry: the prefix's one group buffer, slab class 45, and its one kernel spectrum, class 35, counted without crediting reuse; 4.3G; `6c691173` had three of each, `3 * 2^45 + 3 * 2^34 = 105,604,655,874,048` bytes, footprint `95,386,674,741,223,909,132`), the other terms unchanged (the prefix's two arrays of `n1` words are pool blocks below the stage-C live peak): `95,386,604,355,299,895,052` bytes `= 2^66.3704205`; the yukonautominer entry adds `65,536` bytes of code and static data (term (a): the program `L`, its 150 literals and the root tables of Appendix B as static words, the shared literal-load routine, the point loop and the scan; itemised in Appendix B), and `16,384` bytes of offline working set (term (e), 6.2a): `95,386,604,355,299,976,972` bytes; with (yukonautominer entry, second change, Appendix B.R) `137,439,019,008` bytes more for the interpolation of stage B (`65,536` bytes of code: the fused pass, its three rotations and the leading-coefficient path, at most 4,096 instructions of 16 bytes, with the routine of the once-per-trial constants, the row inverses and the transforms of length `S` using the block bodies of 4.2; and `137,438,953,472` bytes of static buffers and tables (at most 4,294,967,296 words: the three input buffers of the first correlation, the input buffer of the second, the work buffer and the two spectra, `7 S = 1,879,048,192` words; the chirp scalings `z^{-C(i,2)}`, the `3 kappa` running factors and the `kappa` steps, `5 kappa = 578,241,160` words; the working set of the once-per-trial constants, which also uses the input and work buffers of the solve before the first position)): `95,386,604,492,738,995,980` bytes `= 2^66.3704205`, claimed `memory_log2_bytes = 66.37043` (rounded up at five decimals). The rows of section 6 and this arena are generated by our counting program: it adds the charges of 4.2 over every call of the algorithm of section 4 in program order and runs the allocator of 4.2 on the same allocation sequence; each term is the closed formula stated in sections 4 and 6, and the program is not attached. The memory penalty is `max(0, 66.37042 - 20) = 46.37042` for the base and `max(0, 66.37043 - 20) = 46.37043` for this entry. The offline derivation of section 6.2 is a closed formula per constant; its working set is term (e). The algorithm has no stored advice and no precomputed data beyond the constants of section 6.2; the twiddle table is built at run time and charged in stage "init". `6c691173` adds `32,768` bytes of code and static data to term (a) (the Graeffe pass, the node-set routine, the extension of 4.3G, the scan and its literals), and `b078e118` `32,768` bytes for the convolution passes of Appendix G4: footprint `95,386,604,355,299,895,052` bytes `= 2^66.3704205` (with the `81,920` bytes of the yukonautominer entry, Appendix B, `95,386,604,355,299,976,972` bytes, the same `memory_log2_bytes = 66.37043`); the prefix's two arrays stay below the stage-C live peak and are freed before stage C proper (4.3G).

## 9. Success probability and the premises `H-ONE` and `H-NORMAL`

### 9.1 The premise `H-ONE`

Notation. `p` is the Pallas prime, `D = 5^26`, and `F` is the fixed polynomial of section 2.3 at r = 20 (degree `D`, leading coefficient `f_D(0) != 0`). `g_c` is the monic odd part about the centre `c` (section 3, degree `m = 745,058,059,692,382,812`), and `G(c, t) = (F(c + t) - F(c - t)) / (2 t) = g_c(t^2)`. For `c` in `F_p`, let `k(c)` be the number of nonzero squares `S` with `g_c(S) = 0`; this is `deg G_c` of section 3, the degree of `gcd(g_c, S^((p-1)/2) - 1)`. `E_c` is the event `1 <= k(c) <= DMAX` (`DMAX = 16`) under which stage E runs.

**Premise `H-ONE`.** The number of centres `c` in `F_p` with `1 <= k(c) <= 16` is at least `0.3931 p`. Equivalently, for `c` uniform on `F_p`, `P(E_c) >= q = 0.3931`.

Four fields (as in claim.json). **Statement:** the premise above. **Role:** score-critical. **Scope:** the fixed target `poseidon-orchard-r20-prefix-v1`, this line construction (the line `j = 0` of the first two rounds, section 2) and the polynomial `F` of section 2.3, with centres uniform on `F_p`. Nothing is claimed for other round counts. **Limitations:**
- The premise concerns this `F`, not every polynomial of degree `D`. It is false for permutation polynomials: every pure composition of maps `x -> a x^5 + b` is bijective and has `k = 0` at every centre. It is also false for a decomposable `F` with imprimitive monodromy (the axis line of 10.3, Theorem C).
- It is false at one layer (`F_1`, `m = 2`: the law of 9.3(a) gives exactly 0.375) and true at two and three layers (9.3(c)).
- The value `0.3931` is `0.3934693 - 0.3931 = 0.0003693` below the value `1 - e^(-1/2) = 0.3934693` of the law of 9.3(a); it is also `0.0001292` below the four-moment Bonferroni bound `151/384 = 0.3932292`. With `delta = 0.001` (9.5), the bound of 9.2 needs `P(E_c) >= 0.393000000000002345`.

What the premise does not contain: no random-polynomial model; no independence of centres (one centre is drawn); no statement about the remainder sequences (that is `H-NORMAL`, 9.5); and nothing about the cost.

### 9.2 The success bound with one centre

(a) *Centre.* The centre is one draw (4.1.1) and lies within statistical distance `2^-128.9` of uniform on `F_p`; over the at most 65 words of the run the distance is `eps_coin < 2^-122` (4.1.1), which the bound subtracts. So `P(E_c) >= q - eps_coin` for the drawn centre.

(b) *The ABORT of stage D and the zero test of stage C.* Let `N_c` be the event that the remainder sequence of `(g_c^(31), R_c - 1)` (4.3G; `R_c = S^((p-1)/2^32) mod g_c^(31)`) is normal down to its gcd: `deg(R_c - 1) = m - 1` and every quotient of degree 1 (section 6.3). By the premise `H-NORMAL` (9.5), `P(not N_c) <= delta = 0.001` for `c` uniform.

Let `Z_c` be the event that `g_c` vanishes at a point of the set `O1` of the value-domain stage C; its zero test (section 4.6) ends the trial. For each of the `n1` points `x` of `O1`, `g_c(x)` (before normalisation) is a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`, so it has at most `D - 1` roots. Each residue is drawn with probability at most `4/2^256` (4.1.1). With the Graeffe prefix of 4.3G the zero test concerns `g_c^(31)`: `g_c^(31)(y) = 0` for `y` in `O1` only if `g_c(x) = 0` for one of the `2^31` values `x` with `x^(2^31) = y` (in `F_p` or an extension), each such `g_c(x)` a polynomial in `c` of degree `D - 1` with leading coefficient `D f_D(0) != 0`. Hence `P(Z_c) <= delta_C = 2^31 n1 (D - 1) 4 / 2^256 = 8.236e-32 (2^-103.26)`, proved, no premise (the base, without the prefix: `n1 (D - 1) 4 / 2^256 = 3.835e-41`).

If `E_c` and `N_c` hold and `Z_c` does not, stages C and D run to their end and return `G = gcd(g_c^(31), R_c - 1)` with `1 <= deg G <= DMAX` (lemma of 4.3G).

(c) *Isolation.* If `E_c` holds, stage E fails with probability at most `eps_iso = 2.371e-15 (2^-48.58) < 2^-48`, over words that are fresh for that stage (lemma 9.4): each round, whatever came before, halves the degree with probability at least `w = 1/2 - 7.869e-40` (the `(p-3)/2` shifts that separate two roots, 4.1.1 weights), four halvings take `deg G <= 16` to 1, so the failure probability is at most `P[Bin(64, w) <= 3] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15`. Proved, no premise.

(d) *The bound.* A trial with `E_c`, `N_c`, not `Z_c`, and a successful isolation ends in a verified collision (sections 2-5). For `c` uniform, `P(E_c and N_c and not Z_c) >= q - delta - delta_C`. So, with `K = 1`,

`P[success] >= 1 - (1 - q + delta + delta_C)^K - K (eps_coin + eps_iso) = q - delta - delta_C - eps_coin - eps_iso = 0.392099999999997615 >= 0.39209`

with `q = 0.3931`, `delta = 0.001` and `K = 1`. This is the form of bradcush's entry 1aa56884 (9.2(f) there) at `K = 1`. The bound stays at least 0.39 for every `delta <= 0.0030999` at `q = 0.3931`, and for every pair with `q - delta >= 0.390000000000002345`. The probability is over the random words of 4.1.1 for the fixed target. It is not a probability over targets and not a sampled frequency, and no run of this algorithm at r = 20 enters it.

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

The Bonferroni bounds of orders 7 and 8 then give `0.39346933 <= P(E_c) <= 0.39346944` for `F_2` and for `F_3`. At these depths `H-ONE` is a theorem, with margin 0.000369.

 At `N = 4`, the cycle types `(312)` and `(311,1)` of 10.3 make `pi(Gamma)` 2-transitive of degree 312. The only such groups are `A_312`, `S_312`, and the groups between `PSL(2,311)` and `PGL(2,311)`, whose non-identity elements fix at most two points. Centres with `k(c) = 3` and `k(c) = 4` occur (our runs, 10.5.1), and the 312-cycle is odd, so `pi(Gamma) = S_312`. The sign kernel at `N = 4` is not computed.

(d) *Measured.*
-  Toy fields, exact over all centres: deployed constants reduced modulo `p = 1,048,627` and six random-constant seeds, 3 to 8 S-box layers, partial rounds included, 27 cases. `P(k >= 1)` lies between 0.39214 and 0.39436; the largest deviation from 0.3934693 is 0.00133, that is `1.36 / sqrt(p)`.
- The real field: the organizer-run tests of 10.5.1 and our runs, reproducible observations at `m = 12` and `62`; no probability bound is drawn from them.

(e) *The extrapolation.* At `N = 26` neither the monodromy nor the counts can be computed. Weil's bound exceeds `p` for `j >= 2` (relative error `2^114.5` at `j = 2`).

The premise states that this `F` stays within `0.0003693` of the law of (a): no structure appears between the third layer and the 26-th that changes the law of the positive fixed points by 0.09%.

The measured deviations shrink like `p^(-1/2)` and do not grow with the degree. On the toy fields the deviation is `1.36 / sqrt(p)` . The counts of Grok job 139 give `eps ~ 3.1 / sqrt(p)` over degrees 5 to 1,953,125 (10.3).

### 9.4 Lemma (isolation), proved

**Lemma.** Let `G` be monic of degree `d` with `2 <= d <= DMAX`, a product of `d` distinct linear factors over `F_p`. In one round of 4.1.2 (`a` is a coin draw, with 0 replaced by 1), with probability at least `w = (4 (p-3)/2 - S3)/2^256 = 1/2 - 7.869e-40` (`S3` of 4.1.1) both `G_+` and `G_-` are nonconstant, and then the kept part has degree at most `floor(d/2)`. The degree never increases. Hence after `Z` rounds the probability that `deg G >= 2` remains is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1]`, which for `DMAX = 16`, `Z = 64` equals at most 2.371e-15 (2^-48.58) (the exact sum below).

*Proof.* Let `u != v` be two roots of `G`, `chi` the quadratic character on `F_p`. In a round the roots of the shifted `G` are `r + a`. If `a` is not `-u`, not `-v`, and `chi(u+a) != chi(v+a)`, then exactly one of `u+a`, `v+a` is a nonzero square and the other a nonsquare; so `(u+a)^((p-1)/2) = 1` for one and `-1` for the other, one root lies in `G_+` and the other in `G_-` (a root of the shifted `G` is a root of `Z^((p-1)/2) - 1` iff its character is `+1`, of `Z^((p-1)/2) + 1` iff it is `-1`). Both parts are then nonconstant, their degrees sum to at most `d`, and the smaller has degree at most `floor(d/2)`. The number of `a` with `chi(u+a) chi(v+a) = -1`: `sum_(a != -u,-v) chi((a+u)(a+v)) = -1`, because the quadratic `a^2 + (u+v) a + uv` has nonzero discriminant `(u-v)^2` (the standard evaluation of a quadratic character sum), so the count of `a` outside `{-u,-v}` with product `-1` is `((p-2) + 1)/2 = (p-1)/2`, at least `(p-3)/2` of them nonzero. Every residue is taken by the draw with probability `3/2^256` or `4/2^256`, and `4/2^256` for all but `S3` of them (4.1.1), so the `(p-3)/2` nonzero values of `a` listed have together probability at least `(4 (p-3)/2 - S3)/2^256 = w` (a zero draw is replaced by 1, which only adds probability). A part is always a divisor of `G`, so the degree is nonincreasing whatever happens in a round that is not of this kind. Conditional on any history of earlier rounds, the next `a` is made of fresh random words, so every round is of this kind with probability at least `w`, and at most `ceil(log2 DMAX)` such rounds bring `d <= DMAX` to 1 (16 -> 8 -> 4 -> 2 -> 1). The failure probability is at most `P[Bin(Z, w) <= ceil(log2 DMAX) - 1] = sum_(j <= 3) C(64, j) w^j (1-w)^(64-j) = 2.371e-15 (2^-48.58)`. This is a proved bound under the random words, not a premise and not a sample.

### 9.5 The premise `H-NORMAL` (bradcush's premise, entries e6dcb600 and 1aa56884, with the allowance and the organizer-run tests of gta6rp's entry fe269c23)

**Premise `H-NORMAL`** (this entry: for the Graeffe-transformed pair of 4.3G). For the centre `c` uniform on `F_p`, the Euclidean remainder sequence of `(g_c^(31), R_c - 1)`, where `g_c` is the monic odd part of section 3 (degree `m = 745,058,059,692,382,812`), `g_c^(31)` its transform after 31 Graeffe steps (4.3G, monic of degree `m`) and `R_c = S^((p-1)/2^32) mod g_c^(31)`, is normal down to its gcd (`deg(R_c - 1) = m - 1` and every quotient has degree 1) except with probability at most `delta = 0.001` (`2^-9.966`).

Four fields (as in claim.json). **Role:** score-critical for the success probability only. The time and memory bounds hold for every sequence: stage D is charged for the normal sequence, every division tests its quotient and every call its return, and on any other case the trial ends after a prefix of the charged work (6.3). **Scope:** the pairs `(g_c^(31), R_c - 1)` (4.3G) of the target `poseidon-orchard-r20-prefix-v1`, `c` uniform on `F_p`; nothing is claimed for other round counts. **Extrapolation and evidence:** for a uniformly random pair of degrees `m` and `m - 1` the sequence is abnormal exactly when one of the `m` principal subresultant coefficients vanishes; each is a nonzero polynomial of degree at most `2m` in the coefficients, so by Schwartz-Zippel the probability is at most `2 m^2 / p < 2^-134.3`. That bound does not transfer directly, because the coefficients of `R_c` have degree about `p` in those of `g_c`; the premise asserts far less than random-pair behaviour, an abnormality probability of at most `delta = 0.001`, which is all the bound of 9.2(d) uses (every `delta <= 0.0030999` keeps it at least 0.39). (This entry: the base's untransformed organizer runs cited next concern `(g_c, R_c - 1)` and are not support for the restated premise; the organizer-run tests of the transformed pair are the -g31 entries of 10.5.1, predictions until a report exists.) Measured support, organizer-run (10.5.1): the experiments `euclid-normal-n2-t256-l2-a` to `-l2-f`, `euclid-normal-n3-t24` and `euclid-normal-n4-t2` compute the complete Euclidean sequence of `(g_c, R_c - 1)` for this construction on the truncations `F_2`, `F_3`, `F_4` of the digest polynomial (10.3; `m = 12, 62, 312`), the first six for 256 organizer-seeded trials of two centres each (3,072 sequences at `m = 12`), the others for 24 and 2 organizer-seeded centres, and return a witness pair exactly when the sequences are normal. Zero abnormal in the computed sequences is a reproducible observation consistent with the premise; the organizer-seeded centres are not treated as independent unselected samples and no population bound is drawn from them (`delta = 0.001` is the declared premise, carried by the support stated here). Our runs of the same program on local seeds: 3,072, 24 and 2 sequences at `m = 12`, `62` and `312`, every quotient of degree 1 (10.5.1). Reported by our earlier entries, not organizer-run (10.5): the complete sequences on the sibling targets with `r' = 0` and `r' = 1` partial rounds (`m = 7,812` and `39,062`), every quotient of degree 1 in all 10 runs. **Limitations:** the organizer-run tests reach `m = 312` (the sibling runs `m = 39,062`), far below `m = 745,058,059,692,382,812`. Normality is computed inside the submitted program; the runner checks only the returned witness pairs, so the tests are evidence under trusted execution of that program, which is printed in full in `experiments/exp_euclid.py`.

## 10. Evidence

This section is the evidence for the premise `H-ONE` and for the digest of the target. The computations of 10.3 are ours; the experiments of 10.2 are run by the organizer's runner. None of it enters `success_probability` or the bound of section 9, and none is a lower bound on the probability of `E_c`.

### 10.2 The organizer experiments declared in `experiments/manifest.json`

Sixteen experiments of kind `python-message-pairs-v1` (five here, eight in 10.5.1, three in 10.5.2), run by the organizer's own experiment runner (the Orchard digest of the target is called by the runner). The three Python sources are 59,147 bytes together (this entry) (the limit for experiment sources is 65,536).

(a) `lowbits-birthday` (`experiments/exp_lowbits.py`, kind `python-message-pairs-v1`, event `digest-xor-mask` with mask `fffc` followed by 30 zero bytes and expected value zero). For each organizer trial the program searches at most 1200 fresh inputs derived from the trial seed for two distinct canonical messages whose digests of the selected target `poseidon-orchard-r20-prefix-v1` agree in the first 14 bits of the big-endian reading, and returns the pair (or two nulls). Its source is 15,748 bytes (the limit for experiment sources is 65,536). Its event is a reduced one on the digest of the selected target: the program computes its candidates with its own copy of the permutation (constants embedded), and a returned pair counts only if the organizer's callback gives digests that agree in those 14 bits, so a pair is accepted only when that copy agrees with the target. The digest map so checked is the map whose line polynomial `F` the premise concerns.

The experiment is run by the organizer's own experiment runner (python-message-pairs-v1, the Orchard digest called by the runner), and the intake report of that run is the evidence: 256 of 256 trials returned a verified pair at r = 20, and the output was byte-identical on repetition. Our own earlier local run of the same events (plain Python on our machine) agreed: 256 of 256 trials.

(b) `line-ladder-w6`, `line-ladder-w8`, `line-ladder-w10`, `line-ladder-w12` (`experiments/exp_line.py`, event `digest-xor-mask` on the first 6, 8, 10 and 12 bits of the digest, expected value zero). The program is the line construction of section 2 for the target at r = 20: it builds the line `j = 0` of the first two rounds (the point `Q`, the direction `(a, b)`, the vectors `alpha` and `beta`), evaluates `F(W)` as the remaining twenty-six rounds applied to `alpha + beta W` (`deg F = 5^26`), and maps a point `W` back to the canonical pair `(nk, rho)` with the inverse S-box `x -> x^e` of 2.1 and 2.2. For each organizer trial it takes a centre `c` from the trial seed, scans the antipodal pairs `W = c + s`, `W = c - s` for `s = 1, ..., 150`, and at the first pair whose digests agree on the masked bits it maps both points back, checks both messages against the full permutation inside the program and returns them (else two nulls). A returned pair counts only when the runner's own digest of the two canonical messages agrees on those bits, so each counted trial is a pair of antipodal points of the line construction whose digests `F(c+s)` and `F(c-s)` agree at width `w`: the reduced-width form of the event `F(c+s) = F(c-s)` that the premise `H-ONE` is about (a root of `g_c`). The count of returned pairs at each width is a reproducible observation of the construction's own antipodal pairs on the target; no probability, rate or population bound is drawn from it (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed), and it does not enter section 9.

The intake report of the organizer's run records 240, 137, 44, 4 of the 256 trials with a verified pair for `w` = 6, 8, 10, 12 respectively, and byte-identical output on repetition. 

### 10.3 Computed theorems and computations for the generic line (Grok, jobs 135 and 136)

Grok (xAI), our research partner, computed the hypotheses (a) and (b) of this section exactly over the Pallas field for a toy permutation, by exact computation (the cycle types, factorisations and leading coefficients below are the printed results): width 3, S-box `x -> x^5`, `M = [[2,1,1],[1,2,1],[1,1,2]]` (every minor nonzero mod `p`), round `i` adds the constants `(3i+1, 3i+2, 3i+3)`, every round full, output coordinate 0, on the generic line `(L, 2L+1, 3L+5)`. Notation as in 9.1: `D = deg F`, `G(c,t) = (F(c+t) - F(c-t))/(2t) = H(c, t^2)`, `m = (D-1)/2`; the cycle types below are those of `H(c, u)` (or of `F(x) - a`) at the stated values over `F_p`, which by Dedekind give elements of the arithmetic monodromy.

* **Theorem A (one full round).** `D = 5`. The curve `G = 0` is absolutely irreducible (`F'` has 4 simple roots, so `u` is not a square in the function field); the cycle types of `F(x) - a` at `a = 8, 1, 5` are `(5)`, `(4,1)`, `(2,1,1,1)`, so the arithmetic monodromy is `S_5`. The pair scheme `G(c,s1) = G(c,s2) = 0` is geometrically reduced and of pure dimension 1, and its part off `s1^2 = s2^2` has exactly one absolutely irreducible component defined over `F_p`: the resultant in `c` of `G(c,s1)` and `G(c,s2)` is a constant times `(s1-s2)^4 (s1+s2)^4 Phi(s1,s2)` with `Phi` of degree 8, and `Phi` is irreducible at specialisations of `s1` over `F_(p^k)` for `k = 2, 4, 8`, hence absolutely irreducible. So the hypothesis holds with `w = 1`, with no further assumption.
* **Theorem B (two full rounds).** `D = 25`, `deg H = 12`. The cycle types of `H(c,u)` at `c = 1, 9, 103` are `(12)`, `(11,1)`, `(7,1,1,1,1,1)`; a 12-cycle, an 11-cycle and a 7-cycle (7 is prime and at most 12 - 3) give, by Jordan's theorem, `A_12` inside the arithmetic monodromy, and the 12-cycle is odd, so it is `S_12`; the geometric monodromy is `A_12` or `S_12`, both 2-transitive. Hence `G = 0` is absolutely irreducible, the pair scheme is geometrically reduced of pure dimension 1, and the off-diagonal scheme `{H(c,u1) = H(c,u2) = 0, u1 != u2}` in the coordinates `(c, u1, u2)` is absolutely irreducible.
* **Theorem D (degrees).** For every `N <= 17` rounds and every listed line and schedule, the output coordinate has degree exactly `5^N` over `F_p` (the leading coefficient is an integer, nonzero mod `p`). This is the fact of section 2.3 (`deg F = D`) for the toy.
* The axis line `(L, 0, 0)` is a different case (Theorem C): there `F = R(X + c0)^5` is decomposable, its geometric monodromy is imprimitive, and the hypothesis fails (`w = 0`). The theorems above are for the generic line.

Our line is generic in this sense. The polynomial that the construction of section 2 produces is dense: in our miniature runs (`p` of 20 and of 24 bits, `r` up to 4, run twice with identical digests of the coefficient vectors) every coefficient of the digest polynomial in `W` is nonzero up to the 0 to 2 zeros expected of a random polynomial, each residue of the exponent modulo 5 and modulo 25 carries its fair share, and the polynomial `g` that the algorithm builds is dense likewise. This is evidence for `H-ONE` at one and two rounds on a generic line, with the group-theoretic certificate (an `m`-cycle, an `(m-1)`-cycle and a prime cycle of length at most `m - 3`) that proves it for any further explicit `F` it is computed for.

**Grok job 136 (first N full rounds, Orchard parameter tuple, generic line) and its re-run on the deployed constants.** Grok (xAI) computed the hypotheses (a) and (b) of this section exactly over the Pallas field for the Orchard tuple (width 3, S-box `x -> x^5`, `R_F = 8`, `R_P = 56`) and the generic line `(L, 2L+1, 3L+5)`, for the first `N = 1, 2, 3, 4` full rounds, with the round constants and MDS produced by the Hadeshash Grain generator and the same group-theoretic certificate as in Theorems A and B. Results: degree exactly `5^N` with a nonzero leading coefficient; `F'` has `5^N - 1` simple roots; (a) `G = 0` is absolutely irreducible and (b) the pair scheme is geometrically reduced of pure dimension 1 at `N = 1, 2, 3, 4`; `w = 1` at `N = 1` (the cofactor `Phi` of degree 8 of the eliminant is absolutely irreducible); at `N = 2` and `N = 3` the arithmetic monodromy of `H` is `S_12` and `S_62` (cycle types `(12)`, `(11,1)`, `(7,1^5)` at `c = 11, 10, 457` and `(62)`, `(61,1)`, `(59,1^3)` at `c = 57, 60, 152`), so the off-diagonal `u`-scheme is absolutely irreducible; at `N = 4` the cycle types `(312)` at `c = 349` and `(311,1)` at `c = 56` give a transitive, 2-transitive monodromy, which gives (a) and (b).

The Grain output differs from the deployed table (the organizer constants that `experiments/exp_line.py` embeds and that the runner's digest uses), so we ran the same program, unchanged, on the deployed constants and on the algorithm's own line: `F_N` is coordinate 0 after the first `N` S-box layers of the digest polynomial of section 2.3 (start state `alpha + beta W`; layers = rounds 2 and 3, full, then the partial rounds 4 and 5), so `F_N` has degree `5^N` and is the truncation of the polynomial `F` of the premise (`N = 26`; the line and the first layers do not depend on r). The results:

| N | layers of `F_N` | `deg F_N` | `m` | cycle types of `H(c,u)` found (value of `c`) | (a), (b) | `w` / off-diagonal scheme | monodromy of `H` |
|--:|---|--:|--:|---|:-:|---|---|
| 1 | round 2 | 5 | 2 | (2) at 3, (1,1) at 1 | yes | `w = 1` (`Phi` of degree 8 absolutely irreducible: irreducible of full degree over `F_(p^k)`, `k` = 2, 4, 8) | `S_2` |
| 2 | rounds 2, 3 | 25 | 12 | (12) at 8, (11,1) at 18, (7,1^5) at 1644 | yes | off-diagonal scheme absolutely irreducible | `S_12` |
| 3 | rounds 2, 3, 4 | 125 | 62 | (62) at 82, (61,1) at 24, (59,1^3) at 622 | yes | off-diagonal scheme absolutely irreducible | `S_62` |
| 4 | rounds 2, 3, 4, 5 | 625 | 312 | (312) at 121, (311,1) at 357 | yes | not computed | transitive and 2-transitive |

For every row the spot check of `F_N` against direct iteration of the rounds passed, the leading coefficient of `F_N` equals the one propagated through the layers (section 2.3), `F_N'` has `5^N - 1` simple roots, and `H(c,0) = F_N'(c)` at `c` = 1, 2, 5, 17. The cycle types are those of the square-free specialisations of `H(c,u)` at the stated `c`; for `N = 1` the discriminant of `H` is not a square (odd-exponent factors of degrees 2 and 2), and for `N = 4` the Jordan prime cycle `(307,1^5)` was not met in 929 specialisations (expected count 0.025), so the single-component statement is not made at `N = 4`.

So (a) and (b) hold for `F_N` at `N = 1, 2, 3, 4` on the deployed constants and the algorithm's line, `w = 1` at `N = 1`, and the monodromy of `H` is `S_m` at `N = 2` and `N = 3`. The premise `H-ONE` (9.1) extrapolates the measured trend (`w = 1` at `N = 1, 2, 3` on the deployed constants, below) to `N = 26`.
Under (a) and 2-transitivity of the monodromy of H, w is 1 or 2 (Grok job 137, lemma: with the arithmetic monodromy Gamma inside the hyperoctahedral group B_m, K = Gamma meet F_2^m is one of 0, <1>, E, F_2^m once pi(Gamma) contains A_m, and w = 1 exactly when K contains the even-weight subspace E, w = 2 otherwise; the witnesses of Grok job 136 establish the hypotheses). Measured on the deployed Orchard constants and the algorithm's own line (the F_N of proof.md 10.3, using the Frobenius cycle types of H(c, u) and their lifts to G(c, t) = H(c, t^2) over F_p): N = 1 gives K = F_2^2 and w = 1; N = 2 (m = 12) gives K = F_2^12 and w = 1, witnessed by the 12-cycle specialisations c = 8 (two 12-cycles on G, omega = 0) and c = 24 (one 24-cycle, omega = 1) and the even permutation c = 6; N = 3 (m = 62) gives K = F_2^62 and w = 1, witnessed by the 62-cycle specialisations c = 82 (omega = 0) and c = 102 (omega = 1) and the even permutation c = 1. So w = 1 at N = 1, 2, 3 on the deployed constants, a measured trend, and the lemma gives w = 1 or w = 2 given (a) and 2-transitivity.

**Grok job 139 (the counts of the premise on toy copies).** Grok (xAI) computed `N*` and `N_off` exactly for width-3 Hades toy permutations over prime fields `p < 2^22` with `p mod 5 != 1` (S-box `x -> x^5`, uniformly random MDS matrix and round constants, the line `(L, 2L+1, 3L+5)`, `N` full rounds and `k` partial rounds, `deg F = 5^(N+k)` up to 1,953,125), by the fibre counts `N* = sum_y m_y (m_y - 1)` and `N_off = sum_c 4 r(c) (r(c) - 1)` (checked against brute force on the small cases), on 1,316 generic seeds with `p >= 1024` (the five degenerate seeds, where the degree drops, are excluded). The relative error `eps_obs = max(|N*/p - 1|, |N_off/p - w|/w)` with `w = 1` is `<= 0.2197` for every generic seed with `p >= 2053`, and the least-squares fit is `eps_obs = 3.10 / sqrt(p)` for a typical seed (`5.17 / sqrt(p)` for the maximum of four seeds), with no dependence on the degree (adding a term linear in `deg F` moves `R^2` from 0.5508 to 0.5509; the mean of `eps sqrt(p)` is 2.3 to 3.7 for every degree from 5 to 1,953,125); at `p = 2,097,169` the largest generic `eps_obs` is 0.0068. These counts support the premise of 9.1: the deviations shrink like `3 / sqrt(p)` and do not grow with the degree.

### 10.5 Euclidean sequences on the sibling targets

The algorithm of section 4 at `r = 20` applies the Euclidean algorithm to `g_c` (degree `m = 745,058,059,692,382,812`) and `R - 1`, `R = S^((p-1)/2) mod g_c` (the base algorithm; this entry applies it to `g_c^(31)` and `R = S^((p-1)/2^32) mod g_c^(31)`, 4.3G, and the runs of this section are of the untransformed pair). This section and 10.5.1 are the measured support of the premise `H-NORMAL` (9.5): stage D is charged for the normal remainder sequence and a trial ends at the first quotient of degree other than 1 (6.3). The digest polynomial of the same family at `r' = 0` and `r' = 1` partial rounds (same constants, same line `j = 0`, `F` of degree `5^6 = 15,625` and `5^7 = 78,125`, `m = 7,812` and `39,062`) is small enough to run the stage in full with `python-flint`: for each centre `c` we built `F(c + x)`, its odd part `g_c`, `R` by powering and the complete Euclidean sequence of `(g_c, R - 1)`. Results (centres `c` = 1, ..., 8 at `r' = 0` and `c` = 1, 2 at `r' = 1`): every quotient had degree 1 in all 10 runs, the sequences ended at the gcd (degree 0, or degree 1 at the r' = 0 centres 2, 4, 7) after `m - deg gcd` divisions, and at `r' = 0` the gcd had degree 1 (a usable root, a collision of the sibling target) at the centres 2, 4 and 7. Each `r' = 0` run takes about 20 s and each `r' = 1` run about 6 minutes on one core.

At `r = 20` the stages need about 95386569137 GB and 2.0e+23 operations, which the organizer sandbox (128 MiB, 20 s) does not host; the counts at this `r` are the formula counts of sections 6 and 7.

### 10.5.1 Organizer-run tests: normality (`experiments/exp_euclid.py`)

Eight experiments of kind `python-message-pairs-v1`, declared in `experiments/manifest.json` and run by the organizer's runner (program `experiments/exp_euclid.py`, 26,245 bytes with the -g31 option of this entry, Python standard library only; it also runs the three tests of 10.5.2): the normality tests `euclid-normal-n2-t256-l2-g31-a` to `-l2-g31-f` (two centres per trial, `m = 12`, 512 sequences each, 3,072 in all), `euclid-normal-n3-t24-g31` (`m = 62`) and `euclid-normal-n4-t2-g31` (`m = 312`). This entry declares these entries, and the three of 10.5.2, in the Graeffe form of 4.3G only (the base `cc60df26` declares them as `euclid-normal-n2-t256-l2-a` to `-l2-f`, `euclid-normal-n3-t24`, `euclid-normal-n4-t2`; the manifest holds at most 16 entries): 31 Graeffe steps on the odd part, the identity `g~(9) = g(3) g(-3)` checked at every step, `R = X^((p-1)/2^32) mod g^(31)`, the pair `(g^(31), R - 1)` that stage D of this entry runs on; predictions until a report exists. The design follows gta6rp's organizer-run normality tests (entry fe269c23, its 10.5.1); the program is our own. For each computed trial the program takes a centre `c` from the trial seed (the rule of `exp_line.py`) and builds, exactly over `F_p`, the polynomial `F_N(c + X)`: the `F_N` of 10.3 (start state `alpha + beta W` of the line `j = 0`, the S-box layers of rounds 2 and 3 (full), then 4 and 5 (partial, coordinate 0), the MDS after each; degree `5^N`). It checks `F_N` against direct iteration of those layers at `c + 1`, `c - 1`, `c + 2`, `c - 2` and the odd-part identity `2 x g(x^2) = F_N(c + x) - F_N(c - x)` at `x = 1, 2`; takes the monic odd part `g` (degree `m = (5^N - 1)/2`); computes `R = X^((p-1)/2) mod g` (253 squarings and 45 multiplications by `X`; in the -g31 form, after 31 Graeffe steps on `g`, `R = X^((p-1)/2^32) mod g^(31)`, 222 squarings); and runs the complete Euclidean sequence of `(g, R - 1)` down to the zero remainder, recording the degree of every quotient. The sequence is normal when `deg(R - 1) = m - 1` and every quotient has degree 1, the condition of 6.3 and 9.5. A trial whose sequences are all normal and pass the self-checks returns two distinct canonical messages: the points `c + s` of the line, `s = 1, 2, ...`, are mapped back to `(nk, rho)` as in 10.2(b), and the first two whose digests of the selected target agree on the first 6 bits of the big-endian reading are returned. Among 65 points such a pair always exists, so a computed normal trial always returns a pair. Every other trial, and every trial past the first `T` (`T` = 256 for the six `-n2` entries, 24 and 2 for `-n3-t24` and `-n4-t2`, the sandbox budget of 20 s), returns two nulls. The organizer-checked count of returned pairs therefore equals the number of computed trials that pass. The per-trial counts listed in the manifest are reported as observations, which the runner labels untrusted. Expected: every computed sequence is normal, so all 6 x 256, 24 and 2 computed trials return a pair and the abnormal count is zero. No probability, rate or population bound is drawn from any of these organizer-seeded trials (public seeds; nothing is assumed about the trials being independent or identically distributed), and none enters section 9. We do not treat the organizer-seeded centres as independent unselected samples and draw no population bound from these runs: `delta = 0.001` and `q = 0.3931` are the declared premises (9.1, 9.5), carried by their stated support, not by an interval computed from the experiments. For `N <= 4` the polynomial `F_N` is the same at every round count `r >= 2` (its layers come before the final full rounds), so the tests measure the same family of pairs as the premise; only the witness uses the digest at r = 20.

Our runs of this program on local seeds (2026-10-21, one process, at most 8.2 s per entry): 3,072, 24 and 2 sequences at `m = 12`, `62`, `312`, every quotient of degree 1 (output kept with the build, not attached). Earlier runs of its normality computation (2026-10-18, seeds of our own): 1,066 sequences at `m = 12`, `62`, `312`, every quotient of degree 1. These are observations of our own runs, not organizer-run, and not used in section 9. Our local runs of the -g31 form (the program of our r = 10 entry `9a6e5a1a` and r = 9 entry `479bd57c`, observations, not organizer results): 1,024 + 24 + 2 transformed sequences at `m = 12, 62, 312`, every quotient of degree 1; good centres 101 of 256 and 7 of 24; on 24 common seeds the gcd degrees with and without the prefix were identical. What these tests show: under trusted execution, the construction's own pairs `(g_c, R_c - 1)`, and the transformed pairs `(g_c^(31), R_c - 1)` in our local runs, have normal remainder sequences at `m = 12` to `312`. What they do not show: anything at `m = 745,058,059,692,382,812`, where `H-NORMAL` remains a premise that asserts only `delta = 0.001`.

### 10.5.2 Organizer-counted good centres (`H-ONE`, `experiments/exp_euclid.py`)

`euclid-gcdpos-n2-t256-g31-a`, `-g31-b` and `euclid-gcdpos-n3-t24-g31` (this entry; in the base `euclid-gcdpos-n2-t256-a`, `-b`, `-n3-t24`) take one organizer-seeded centre per trial at `N = 2, 3` (`m = 12, 62`; all 256 trials, and the first 24), compute `G = gcd(g_c^(31), R_c - 1)` with `R_c = S^((p-1)/2^32) mod g_c^(31)` (`deg G >= 1` exactly when `k(c) >= 1`, the usable roots of 9.1, lemma of 4.3G; the base computes `gcd(g_c, R_c - 1)`, `deg G = k(c)`) and return a witness pair ONLY when `deg G >= 1` and the self-checks pass, so the organizer's returned-pair count is the good-centre count. Expected: the fraction of good centres is the law of 9.3, a theorem at these depths; the returned counts are reproducible observations consistent with it, and no probability, rate or population bound is drawn from them (public organizer seeds; nothing is assumed about the seeded trials being independent or identically distributed); they do not enter section 9. They take the place of the one-centre tests of our earlier r = 20 entries, as in our accepted r = 9 entry `5b96dbb5`. Our runs on local seeds: 106 and 100 of 256, 12 of 24.

## Appendix G: the ledger of the Graeffe prefix (this entry), `graeffe_ledger.py` (standard library only) (extended by the yukonautominer entry with rows B and F of stages B and F, the lines marked so; row B with the interpolation of Appendix B.R, second change)

```python
"""Ledger of the value-domain Graeffe prefix at r = 20 on the cosets of H' = H^2 (proof.md 4.3G, Appendix G): the new rows B (yukonautominer entry), C and F and N_max
from the rows of the base package cc60df26 (proof.md section 6 and the charge table of 4.6) and the charges of the prefix.  Integers only;
standard library only.  `python3 graeffe_ledger.py`."""
import math
P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
C20 = 636
K, h = 173472348, 1 << 32                         # the cosets of 4.6 (H of order h = 2^32)
K2, h2 = 2 * K, h // 2                     # the prefix works on the 2K cosets of H' = H^2 (order 2^31) of each point set
n1 = K * h
assert n1 == K2 * h2 == 745058061420331008
m = 745058059692382812
GS = 31
ROWS_BASE = dict(init=17179887292, setup=4910, A=1382, B=2625740984780148931766, C=112365656026926716507111, D=83850665956050378690010, E=166079773, F=47012,
                 G=13752, trial_loop=12, abort_reset=1000, plan_invN=176073, H=5644, I=3384436, offline=1000000)
N_BASE = 198842062967774594730173
assert sum(ROWS_BASE.values()) == N_BASE
STEP_BIT0 = 554646690772115673576               # one loop step with b = 0 (4.6 charge table)
STEP_BIT1 = 556323071427491287528
EXT = 275064888178716518636                      # one extension of 4.6 with its 2K inner transforms
GEO = 186964682507269812494               # the geometric phase of one extension of 4.6 (250.940 per element of n1)
T_EXT = EXT - GEO                         # its inner-transform part (K inverse and K forward inner transforms)
G_EVAL = 275937597381943603468                   # step 2, g on O1 and O2, geometric part
G_FWD = 88100205511050180171                    # step 2, the 2K forward inner transforms of g
INTERP2 = 923358714265150236910                 # step 8, the two interpolations
TABLES = 32142377567740
ALLOC = 10200606862
KERNEL = max(10 ** 8, 4 * TABLES)         # per change of node set, 4.3G (ii): the nodes n_k = r^k are geometric, so the 4K - 1 kernel values
                                          # -1/(r^e + 1) (one batch inversion), M(-n_l) = r^(2K l) prod_k (1 + r^(k-l)) and
                                          # M'(n_i) = r^(i (2K-1)) prod_(k != i) (1 - r^(k-i)) come from prefix products of the 1 +- r^e (O(K)), and the
                                          # kernel spectrum (this entry: one forward transform of length 2 Lx; 6c691173: three of length Lx): at most 4 times the table row of 4.6
                                          # (its 30 K constants, the omega tables and its kernel spectra)
# One extension of the prefix (from the 2K cosets of H' in the first halves to their images under omega in the second halves):
# (a) the inner transforms, 2K inverse and 2K forward of 2^31 points, 31 layers each, in the column passes of 4.2 at cnt = K positions per call
# (per array): at most the 32-layer inner transforms of the K cosets of H per array and direction, and forward and inverse passes are charged
# alike, so at most G_FWD (the 2K forward 32-layer transforms of step 2), which is at most T_EXT, charged; plus 4 n1: the output address of
# each store of the out-of-place first inverse pass (n1) and margin;
# (b) per position j < 2^31 the product of the 2K x 2K Toeplitz matrix by the 2K scaled inputs, split into three products of order K
# (A (s0 + s1), (B - A) s1, (C - A) s0: the blocks of a Toeplitz matrix of order 2K are Toeplitz of order K), each a cyclic convolution of
# length Lx = 3 * 2^27 >= 2K - 1 by the geometric phase of 4.6 with its kernel spectrum, charged at the whole per-position cost of that phase
# (GEO / 2^32, which includes the reads of the K inputs with their factors and the writes of the K outputs with their factors):
# 3 * GEO / 2^32 per position, 1.5 GEO for the 2^31 positions; (c) the 3K additions per position (s0 + s1, y0 = P1 + P2, y1 = P1 + P3) with
# their buffer traffic: the three products run as three passes over the group buffer; each addition loads its two operands (2 + 2 with the
# addresses), adds (1) and stores (2): 7, i.e. 21 K per position, plus the buffer stores of the 2K product outputs (2 each): 25 K per
# position, charged 14 per element of n1 (28 K per position).
assert G_FWD <= T_EXT
# This entry: (b) and (c) are replaced by one cyclic convolution of length 3 * 2^28 per position, counted in Appendix G4 (conv_count.py),
# X_CONV per extension; the interpolation of g^(31) is one of the two interpolations of step 8, plus 10^9.
X_CONV = 192245542741871084580
EXT2 = T_EXT + 4 * n1 + X_CONV + KERNEL
G_PASS = 8 * n1 + 20 * 2 * K2 + 20        # the Graeffe pass, itemised in 4.3G (i): at most 7.75 per output point under 4.2, charged 8
L20 = 135 + 12 * 20                       # (yukonautominer entry) one execution of the line program L of Appendix L: 375 operations
SCAN = 1 + 2 + 2 * (L20 + 2) + 2 + 3 + 1  # per candidate: s := s eta, c' +- s, two executions of L with their calls, compare and branch,
assert SCAN <= 770                         # loop, move; charged 770 (before: two evaluations at C20 = 636, charged 1400)
SCAN = 770
SCAN_LOADS = 1 + 2 * 150                  # c' = c + E0_0 and the 150 literals of L loaded with their addresses, once per scan
KAPPA = 115648232
PTS = KAPPA * 6442450944                  # stage B: kappa cosets of B = 3 * 2^31 points
B_REST = ROWS_BASE["B"] - 2 * PTS * C20 - (252 * PTS + 2)   # the inverse transforms, the solve and the normalisation, base value, replaced by B_INTERP
LOOP_B = 15165536666302697030                            # the point loop of Appendix B (root_loop.py: nest(115648232, [6, 5, 5, 5, 5, 5]))
B_INTERP = 445764039526740402216     # (yukonautominer entry, second change, Appendix B.R) the interpolation itemised in Appendix B.R
                                          # (cost20.py): row inverses 43,051,217,780,554,010,664 + fused pass 10,679,165,564,204,613,632 + solve 392,033,655,181,981,777,920 + 1,000,000,000,000, in place of B_REST
B_LOADS = KAPPA * 2 * 150                 # the 150 literals of L loaded with their addresses at the start of each coset
ROOT = 6000                               # t = y^u, field operations at 10 (the stage-F rule of section 6)

e = (P - 1) // 2
assert (e & ((1 << GS) - 1)) == 0 and (e >> GS) & 1
loop_base, ones, v = 196, 45, 57
assert e.bit_length() - 1 == v + loop_base and bin(e)[2:].count("1") - 1 == ones and bin(e >> (loop_base - v - 0))[2:] != ""
assert (e >> loop_base) == 1 << v          # the start monomial S^v, v = 2^57: the top bits of e (and of e >> 31)
e2 = e >> GS
assert (e2 >> (loop_base - GS)) == 1 << v and bin(e2).count("1") - 1 == ones
loop_new = loop_base - GS
prefix_setup = TABLES + ALLOC + G_EVAL + G_FWD       # g on O1 and O2 (step 2 of 4.6) into the two arrays: the cosets of H' they contain are U_0
g_step = G_PASS + EXT2                                # one pass, one extension on the cosets of H' (the last extension completes the cosets of H)
prefix = prefix_setup + GS * g_step + INTERP2 // 2 + 10 ** 9 + KERNEL
row_c = ROWS_BASE["C"] - GS * STEP_BIT0 + prefix
row_f = ROWS_BASE["F"] + ROOT + SCAN_LOADS + (1 << GS) * SCAN
row_b = B_INTERP + 2 * PTS * L20 + LOOP_B + B_LOADS     # second change; was B_REST + 2 * PTS * L20 + LOOP_B + B_LOADS
n_max = N_BASE - ROWS_BASE["B"] - ROWS_BASE["C"] - ROWS_BASE["F"] + row_b + row_c + row_f
t = math.log2(n_max / C20)
print("ext_prefix", EXT2, "(transforms", T_EXT, "(>= G_FWD", G_FWD, ") + out-of-place addresses and margin", 4 * n1, "one convolution (G4)", X_CONV, "kernel", KERNEL, ")")
print("graeffe_pass", G_PASS)
print("graeffe_step", g_step, "x", GS, "=", GS * g_step, "(a loop step b = 0:", STEP_BIT0, ")")
print("prefix_setup", prefix_setup, "interpolation", INTERP2 // 2 + 10 ** 9 + KERNEL)
print("prefix_total", prefix)
print("removed_squaring_steps", GS * STEP_BIT0, "loop_new", loop_new, "steps:", (loop_new - ones) * STEP_BIT0 + ones * STEP_BIT1)
print("row_C", row_c)
print("row_B", row_b, "interpolation", B_INTERP, "(was rest", B_REST, ") point loop", LOOP_B)
print("row_F", row_f, "scan_per_candidate", SCAN)
print("N_max", n_max)
print("time_log2", t, "claimed", math.ceil(t * 1e5) / 1e5)
```

Output of `python3 graeffe_ledger.py`:

```
ext_prefix 283326109228509385714 (transforms 88100205671446706142 (>= G_FWD 88100205511050180171 ) + out-of-place addresses and margin 2980232245681324032 one convolution (G4) 192245542741871084580 kernel 128569510270960 )
graeffe_pass 5960464505240435924
graeffe_step 289286573733749821638 x 31 = 8967883785746244470778 (a loop step b = 0: 554646690772115673576 )
prefix_setup 364037835045571958241 interpolation 461679485703085389415
prefix_total 9793601106494901818434
removed_squaring_steps 17194047413935585880856 loop_new 165 steps: 91592141106890988767880
row_C 104965209719486032444689
row_B 1019723122292985824846 interpolation 445764039526740402216 (was rest 1490272499175564475572 ) point loop 15165536666302697030
row_F 1653562462273 scan_per_candidate 770
N_max 189835598799500309976092
time_log2 68.01621378532036 claimed 68.01622
```

## Appendix G2: toy-size check of the value-domain construction (the program of our r = 9 and r = 12 entries), `toy_graeffe.py` (standard library only)

The construction at `h = 2^4`, `K = 3`, `m = 40` over the Pallas field, 8 steps: values on `v_j H` and `v_j zeta H` in transform order, the Graeffe pass with its pairing and output positions, the extension by an inverse inner transform per coset, the `K x K` Lagrange product from the nodes `n_j` to `-n_j` (asserted equal to its diagonal x Toeplitz x diagonal form) and a forward inner transform, compared after every step with the coefficient-domain Graeffe transform and with `G(x^2) = g(x) g(-x)` at random points. In this entry's notation the toy's `H` is `H'` and its `zeta` is `omega`.

```python
"""Toy-size check of the value-domain Graeffe prefix of proof.md 4.3G over the Pallas field (h = 2^4, K = 3, m = 40; standard library only).
The polynomial is held by its values on the cosets v_j H (array A) and v_j zeta H (array B), each coset in the transform order of the inner
transforms (position k holds the value at v omega^rev(k)); one step is the Graeffe pass (pairs at positions 2i, 2i + 1, output at i of the first
half from A and of the second half from B) and one extension from v_j^2 H to v_j^2 zeta H by the method of the extension of stage C (4.6 at r = 12, 4.3V at r = 9): per coset an inverse inner
transform, per position the K-point Lagrange product from the nodes n_j = v_j^h to -n_j (checked to be diagonal x Toeplitz x diagonal), a
forward inner transform.  After every step the values are interpolated and compared with the coefficient-domain Graeffe transform, and
G(x^2) = g(x) g(-x) is checked at random points.  `python3 toy_graeffe.py` prints ok."""
import random
P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
LOGH, K, M, STEPS = 4, 3, 40, 8
h = 1 << LOGH
omega = pow(5, (P - 1) >> LOGH, P)
zeta = pow(5, (P - 1) >> (LOGH + 1), P)
assert pow(omega, h // 2, P) == P - 1 and pow(zeta, h, P) == P - 1 and zeta * zeta % P == omega
inv = lambda a: pow(a, P - 2, P)
rev = lambda k: int(format(k, "0%db" % LOGH)[::-1], 2)


def peval(a, x):
    v = 0
    for c in reversed(a):
        v = (v * x + c) % P
    return v


def mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % P
    return r


def graeffe_coeff(g):
    E, O = g[0::2], g[1::2]
    G = mul(E, E)
    for i, x in enumerate(mul(O, O)):
        G[i + 1] = (G[i + 1] - x) % P
    return G


def values(a, reps):                       # one array: K cosets, each in transform order
    return [[peval(a, v * pow(omega, rev(k), P) % P) for k in range(h)] for v in reps]


def interpolate(cos, reps):                 # generic Lagrange over all K h points (the check, not the algorithm)
    xs = [v * pow(omega, rev(k), P) % P for v in reps for k in range(h)]
    ys = [y for c in cos for y in c]
    n = len(xs)
    coef = [0] * n
    for i in range(n):
        basis, den = [1], 1
        for j in range(n):
            if j != i:
                basis = mul(basis, [(-xs[j]) % P, 1])
                den = den * (xs[i] - xs[j]) % P
        f = ys[i] * inv(den) % P
        coef = [(c + f * b) % P for c, b in zip(coef, basis)]
    while coef and coef[-1] == 0:
        coef.pop()
    return coef


def graeffe_pass(A, B):
    out = []
    for ca, cb in zip(A, B):
        first = [ca[2 * i] * ca[2 * i + 1] % P for i in range(h // 2)]      # x, -x at positions 2i, 2i + 1; x^2 at position i of v^2 H
        second = [cb[2 * i] * cb[2 * i + 1] % P for i in range(h // 2)]     # (x zeta)^2 = x^2 omega: the second half
        out.append(first + second)
    return out


def idft(vals):                              # values at omega^rev(k) -> coefficients of the degree < h polynomial in the coset variable
    nat = [0] * h
    for k in range(h):
        nat[rev(k)] = vals[k]
    ih = inv(h)
    return [sum(nat[i] * pow(omega, (P - 1 - (i * j) % (P - 1)) % (P - 1), P) for i in range(h)) * ih % P for j in range(h)]


def dft(coef):
    nat = [sum(coef[j] * pow(omega, i * j, P) for j in range(h)) % P for i in range(h)]
    return [nat[rev(k)] for k in range(h)]


def lagrange_matrix(src, dst):
    L = []
    for x in dst:
        row = []
        for k, nk in enumerate(src):
            num, den = 1, 1
            for i, ni in enumerate(src):
                if i != k:
                    num, den = num * (x - ni) % P, den * (nk - ni) % P
            row.append(num * inv(den) % P)
        L.append(row)
    return L


def extension(Acos, reps_src, reps_dst):
    nodes_s = [pow(v, h, P) for v in reps_src]
    nodes_d = [pow(v, h, P) for v in reps_dst]
    Lm = lagrange_matrix(nodes_s, nodes_d)
    # diagonal x Toeplitz x diagonal: L[j][k] = a_j b_k t(j - k) for the geometric nodes n_k = n_0 r^k and the targets -n_j
    n0, r = nodes_s[0], nodes_s[1] * inv(nodes_s[0]) % P
    assert all(nodes_s[k] == n0 * pow(r, k, P) % P for k in range(K)) and all(nodes_d[j] == (P - nodes_s[j]) % P for j in range(K))
    a = [1] * K
    for j in range(K):
        for i in range(K):
            a[j] = a[j] * ((P - nodes_s[j] - nodes_s[i]) % P) % P
    for j in range(K):
        for k in range(K):
            den = 1
            for i in range(K):
                if i != k:
                    den = den * (nodes_s[k] - nodes_s[i]) % P
            t = inv((pow(r, (j - k) % (P - 1), P) + 1) % P)          # the Toeplitz kernel 1 / (r^(j-k) + 1)
            bk = (P - inv(n0 * pow(r, k, P) % P)) * inv(den) % P     # the factor of k: -1 / (n_0 r^k prod_(i != k) (n_k - n_i))
            assert Lm[j][k] == a[j] * bk % P * t % P
    co = [idft(c) for c in Acos]                                     # per coset: c_j(v) = v^j Q_j(v^h)
    out = [[0] * h for _ in reps_dst]
    for j in range(h):
        q = [co[s][j] * inv(pow(reps_src[s], j, P)) % P for s in range(K)]
        for d in range(K):
            out[d][j] = sum(Lm[d][s] * q[s] for s in range(K)) % P * pow(reps_dst[d], j, P) % P
    return [dft(c) for c in out]


rng = random.Random(9)
g = [rng.randrange(P) for _ in range(M)] + [1]
reps = [pow(5, j, P) for j in range(K)]
A = values(g, reps)
Bv = extension(A, reps, [v * zeta % P for v in reps])
assert Bv == values(g, [v * zeta % P for v in reps])
gc = g
for t in range(STEPS):
    G = graeffe_pass(A, Bv)
    reps = [v * v % P for v in reps]
    prev, gc = gc, graeffe_coeff(gc)
    assert G == values(gc, reps), t
    Bv = extension(G, reps, [v * zeta % P for v in reps])
    assert Bv == values(gc, [v * zeta % P for v in reps]), t
    A = G
    assert interpolate(A, reps) == gc
    for _ in range(3):
        x = rng.randrange(1, P)
        assert peval(gc, x * x % P) == peval(prev, x) * peval(prev, (P - x) % P) % P
print("ok", "steps", STEPS, "h", h, "K", K, "m", M)
```

Output: `ok steps 8 h 16 K 3 m 40`.

## Appendix G3: toy-size check of the H^2 form (this entry), `toy_h2.py` (standard library only)

The construction of 4.3G in its H^2 form at `h = 2^5`, `h' = 2^4`, `K = 3` (`2K = 6` cosets of `H'`), `m = 94`, 6 steps over the Pallas field: the half-coset layout in the bit-reversed order of 4.6, the pairing of `x` and `-x` and the output positions of the Graeffe pass, the extension from `U_(t+1)` to `omega U_(t+1)` with the nodes `r^k`, `r = z'^(2^(t+1))`, computed through the three order-`K` block products and compared with the direct order-`2K` Toeplitz product and with the direct evaluation, and the forward transform onto the second halves compared with the Graeffe transform. (Appendix G2 is the zeta form of our earlier entries, kept for its interpolation check.)

```python
"""Toy check of the H^2 form of the value-domain Graeffe prefix (proof.md 4.3G, Appendix G3), over the Pallas field, standard library only.
H of order h = 2^5 (generator omega), H' = H^2 of order h' = 2^4, K = 3 cosets of H per point set, 2K = 6 cosets of H' per set, m = 2K h' - 2.
Checks, for 6 Graeffe steps: (1) in the bit-reversed transform order of a coset vH, the first half is vH' in its own transform order and the
second half is v omega H'; (2) x and -x sit at positions 2i, 2i + 1 of a coset of H', and g(x) g(-x) is the value of the Graeffe transform at
the point of position i of the first half (vH') or second half (v omega H') of v^2 H'; (3) the extension from U_(t+1) to omega U_(t+1) per
position j by the order-2K Toeplitz matrix with kernel -1/(r^e + 1), r = z'^(2^(t+1)), computed as the three order-K block products
A (s0 + s1), (B - A) s1, (C - A) s0, equals the direct evaluation; (4) after the last step the values equal g^(S) on the new cosets."""
import random
P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
h, hp, K = 32, 16, 3
K2 = 2 * K
omega = pow(5, (P - 1) // h, P)
assert pow(omega, h // 2, P) == P - 1
m = K2 * hp - 2
random.seed(7)


def ev(f, x):
    r = 0
    for c in reversed(f):
        r = (r * x + c) % P
    return r


def rev(i, bits):
    return int(bin(i)[2:].zfill(bits)[::-1], 2)


def graeffe(f):
    E, O = f[0::2], f[1::2]
    G = [0] * (len(f))
    for i, a in enumerate(E):
        for j, b in enumerate(E): G[i + j] = (G[i + j] + a * b) % P
    for i, a in enumerate(O):
        for j, b in enumerate(O): G[i + j + 1] = (G[i + j + 1] - a * b) % P
    return G


def coset_vals_H(f, v):      # values on vH in the bit-reversed order of 4.6: position p holds f(v omega^rev5(p))
    return [ev(f, v * pow(omega, rev(p, 5), P) % P) for p in range(h)]


g = [random.randrange(P) for _ in range(m)] + [1]
w2 = omega * omega % P       # generator of H'
# (1) layout
for v in (1, 5, 25):
    A = coset_vals_H(g, v)
    assert A[:hp] == [ev(g, v * pow(w2, rev(p, 4), P) % P) for p in range(hp)]
    assert A[hp:] == [ev(g, v * omega * pow(w2, rev(p, 4), P) % P) for p in range(hp)]
reps = [pow(5, k, P) for k in range(K2)]            # U_0 = union of 5^k H', k < 2K (the first halves of the 2K cosets of H of O1, O2)
U = [[ev(g, v * pow(w2, rev(p, 4), P) % P) for p in range(hp)] for v in reps]
W = [[ev(g, v * omega * pow(w2, rev(p, 4), P) % P) for p in range(hp)] for v in reps]
f = g
zp = pow(5, hp, P)                                   # z' = 5^(h'): node of 5H' (toy analogue of 5^(2^31))
for t in range(6):
    # (2) Graeffe pass
    f1 = graeffe(f)
    reps1 = [v * v % P for v in reps]
    U1 = []
    for k, v in enumerate(reps):
        a, b = U[k], W[k]
        for i in range(hp // 2):
            x = v * pow(w2, rev(2 * i, 4), P) % P
            assert v * pow(w2, rev(2 * i + 1, 4), P) % P == (P - x) % P
        out = [a[2 * i] * a[2 * i + 1] % P for i in range(hp // 2)] + [b[2 * i] * b[2 * i + 1] % P for i in range(hp // 2)]
        assert out == [ev(f1, reps1[k] * pow(w2, rev(p, 4), P) % P) for p in range(hp)]
        U1.append(out)
    # (3) extension U_(t+1) -> omega U_(t+1): per position j, F_j at the nodes n_k = (v_k)^(h'); targets -n_k
    nodes = [pow(v, hp, P) for v in reps1]
    r = pow(zp, 1 << (t + 1), P)
    assert all(nodes[k] == pow(r, k, P) for k in range(K2))
    # inverse inner transform of each coset of H' (bit-reversed order): coefficients of f mod (X^h' - n_k), i.e. sum_j F_j(n_k) (v_k X')^j
    inv_h = pow(hp, P - 2, P)
    Fv = []
    for k, v in enumerate(reps1):
        vals = U1[k]
        co = [sum(vals[p] * pow(w2, (-rev(p, 4) * j) % hp, P) for p in range(hp)) * inv_h % P for j in range(hp)]
        Fv.append([co[j] * pow(v, (P - 1 - j) % (P - 1), P) % P for j in range(hp)])   # F_j(n_k)
    Mp = [1] * K2
    for i in range(K2):
        for k in range(K2):
            if k != i: Mp[i] = Mp[i] * (nodes[i] - nodes[k]) % P
    Mneg = [1] * K2
    for l in range(K2):
        for k in range(K2): Mneg[l] = Mneg[l] * (-nodes[l] - nodes[k]) % P
    kap = {e: (P - pow((pow(r, e % (P - 1), P) + 1) % P, P - 2, P)) % P for e in range(-(K2 - 1), K2)}
    Wn = [[0] * hp for _ in range(K2)]
    for j in range(hp):
        s = [Fv[i][j] * pow(nodes[i], P - 2, P) * pow(Mp[i], P - 2, P) % P for i in range(K2)]
        T = [[kap[l - i] for i in range(K2)] for l in range(K2)]
        direct = [sum(T[l][i] * s[i] for i in range(K2)) % P for l in range(K2)]
        A = [row[:K] for row in T[:K]]; Bm = [row[K:] for row in T[:K]]; Cm = [row[:K] for row in T[K:]]
        assert A == [row[K:] for row in T[K:]]          # T = [[A, B], [C, A]]
        s0, s1 = s[:K], s[K:]
        mv = lambda M, x: [sum(M[a][b] * x[b] for b in range(K)) % P for a in range(K)]
        P1 = mv(A, [(a + b) % P for a, b in zip(s0, s1)])
        P2 = mv([[(Bm[a][b] - A[a][b]) % P for b in range(K)] for a in range(K)], s1)
        P3 = mv([[(Cm[a][b] - A[a][b]) % P for b in range(K)] for a in range(K)], s0)
        y = [(a + b) % P for a, b in zip(P1, P2)] + [(a + b) % P for a, b in zip(P1, P3)]
        assert y == direct
        for l in range(K2):
            Fneg = Mneg[l] * y[l] % P                      # F_j(-n_l), lemma 4.7 with the target nodes -n_l
            assert Fneg == sum(c * pow(-nodes[l] % P, e, P) for e, c in enumerate(f1[j::hp])) % P
            Wn[l][j] = Fneg
    # forward inner transform onto omega U_(t+1): value at v omega x' = sum_j F_j(-n) (v omega x')^j
    W1 = []
    for k, v in enumerate(reps1):
        vo = v * omega % P
        W1.append([sum(Wn[k][j] * pow(vo * pow(w2, rev(p, 4), P) % P, j, P) for j in range(hp)) % P for p in range(hp)])
        assert W1[-1] == [ev(f1, vo * pow(w2, rev(p, 4), P) % P) for p in range(hp)]
    f, reps, U, W = f1, reps1, U1, W1
print("ok steps 6 h 32 hp 16 K 3 2K 6 m", m)
```

Output: `ok steps 6 h 32 hp 16 K 3 2K 6 m 94`.

## Appendix G4 (this entry): the one-convolution extension of the prefix, `conv_count.py` and `toy_xconv.py` (standard library only)

Each prefix extension (4.3G (iii)) applies, per position `j < 2^31`, the Toeplitz matrix `T` of order `2K` (kernel `kappa'(e) = -1/(r^e + 1)`) to the `2K` scaled inputs. This entry applies it as one cyclic convolution of length `2 Lx = 3 * 2^28 >= 4K - 1`, as follows.
- **Placement.** The inputs are in rows `i < 2K` and the kernel `kappa'(e - 2K)` is at index `e`, `1 <= e <= 4K - 1`. The outputs are read from rows `2K + l`, `l < 2K`, and multiplied by `M(-n_l)` (in the output factors).
- **Wrap.** The sums `i + e` reach `6K - 2 = 1,040,834,086`, so they wrap only to rows below `235,527,718 < 2K`. No output row is touched.
- **Transform.** Per group of `VCNT = 2^10` positions it runs under the Good-Thomas map `n -> (n mod 3, n mod 2^28)`, using the same kinds of pass as the geometric phase of 4.6:
  - the pruned `ob3` input stage;
  - three rows of 26 radix-2 layers in column passes;
  - `ob4m` (with the spectrum product);
  - 26 inverse layers;
  - the pruned inverse `ob3` output stage.

Charges (proof.md 4.2):
- **Column pass of `k <= 7` layers** from layer `l0` of a row of `2^a` points: `2^(a-k)` calls, each
  - `2 * 2^k + 6` (row bases);
  - the kernel constant (269, 139, 34, 18, 10, 6, 5 for `k = 7..1`);
  - per position 1600, 704, 304, 128, 52, 20, 11;
  - `F(cnt) = 1 + 3 floor(cnt/8) + 2 + 3 (cnt mod 8) + 2`;
  - 3 for the loop of the calls.

  Add 2 on exit. The `2^l0` calls at offset 0 of the blocks are the twiddle-1 variant, `(2^k - 1) cnt` less and 3 more. Each run is split into passes by least charge (a dynamic program).
- **`ob4m`:** the call 14, the constant 13, 30 per position (36 less 6 for its three twiddle-1 butterflies per direction), `F(cnt)` and the loop 3 per call.
- **`ob3` input stage, per column `b < 2^28`:** the call 12, the constant 7, `F(cnt)` and the loop 3. Per input row read, 10 per call: its base 2, factor and step loaded and the factor stored back 6, the piece base 2. Per position:
  - 4 per input (load with address 2, factor 1, step 1);
  - the 3-point transform of the present inputs: 0 for `{0}`, 2 for one input at `a != 0`, 5 for `{0, a}`, 6 for `{1, 2}`;
  - three stores at 2.

  The four radix-3 constants are loaded once per stage, 8.
- **`ob3` output stage, per column:** the same call charges, 10 per output row and call. Per position:
  - three loads at 2;
  - per wanted output 2 (`a = 0`) or 4 (`a != 0`), with `1/3` in the output factors;
  - per output its factor 1, step 1 and store 2.
- **Group control:** 23.
- **Margin:** `2^27` per group, and `2 (7 * 4K + 2)` per extension for the factor resets.

**Check against 4.6.** The same program on the geometric phase of 4.6 itself (length `3 * 2^27`, `K` inputs, rows `K .. 2K - 1` out, `2^32` positions) gives `187,067,854,693,194,752,532`. That is `0.055 %` above the `GEO = 186,964,682,507,269,812,494` charged in 4.6. This is a consistency check only: the base's counting program is not attached, and the residual is not reproduced item by item (with the twiddle products of the one-input columns charged at 0, the program would be `0.24 %` below `GEO`, so the base itemises some part of its phase more heavily). `X_CONV` rests on its own itemisation under the charges of 4.2 listed above.

```python
# conv_count.py -- count of one cyclic convolution per position (the geometric phase of 4.6 and the one-convolution
# extension of the Graeffe prefix, 4.3G) under the charges of proof.md 4.2 at r = 20 (standard library only).
from functools import lru_cache
VCNT = 2**10

def F(cnt):                      # position-loop control of a column-kernel call, eight positions per pass (4.2)
    return 1 + 3 * (cnt // 8) + 2 + 3 * (cnt % 8) + 2

PER_POS = {7: 1600, 6: 704, 5: 304, 4: 128, 3: 52, 2: 20, 1: 11}   # obN per-position charges (4.2)
CONST = {7: 269, 6: 139, 5: 34, 4: 18, 3: 10, 2: 6, 1: 5}          # kernel constants (4.2)

def pass_charge(a, k, l0, cnt):
    """one column pass of k layers from layer l0 (large-span end) of a row of 2^a points: 2^(a-k) calls over 2^k rows,
    each the call charge 2 * 2^k + 6, the kernel constant, the per-position charge, F(cnt) and 3 for the loop of the calls;
    2 on exit; the call at offset 0 of each of the 2^l0 blocks is the twiddle-1 variant: (2^k - 1) cnt less, 3 more."""
    calls = 2 ** (a - k)
    c = calls * (2 * 2**k + 6 + CONST[k] + PER_POS[k] * cnt + F(cnt) + 3) + 2
    c -= 2**l0 * ((2**k - 1) * cnt - 3)
    return c

def run_charge(a, L, cnt):
    """least charge of the first L layers of a row of 2^a points split into passes of at most 7 layers (DP)"""
    @lru_cache(None)
    def best(l0):
        if l0 == L:
            return 0, ()
        out = None
        for k in range(1, min(7, L - l0) + 1):
            c, sp = best(l0 + k)
            c += pass_charge(a, k, l0, cnt)
            if out is None or c < out[0]:
                out = (c, (k,) + sp)
        return out
    return best(0)

def fwd3(S):          # forward 3-point transform, inputs at the radix-3 positions S, all three outputs (constants in registers)
    S = tuple(sorted(S))
    if S == (0,): return 0
    if len(S) == 1: return 2                     # x w^a, x w^(2a)
    if S in ((0, 1), (0, 2)): return 5           # x0 + xa, x0 + w^a xa, x0 + w^(2a) xa
    if S == (1, 2): return 6                     # t1 = w x1, t2 = w^2 x2, X0 = x1 + x2, X1 = t1 + t2, X2 = -(X0 + X1)
    raise AssertionError(S)

def inv3(A):          # inverse 3-point transform, only the wanted outputs (the factor 1/3 in the output factors)
    return sum(2 if x == 0 else 4 for x in A)

def ob3_call():       # call charge 2 * 3 + 6, kernel constant 7, F(cnt), loop of the calls 3
    return 12 + 7 + F(VCNT) + 3

def stage_in(a, nin):
    """pruned forward radix-3 stage (Good-Thomas, n -> (n mod 3, n mod 2^a)): one ob3 call per column b < 2^a;
    per input row and call 10 (row base 2, factor and step loaded, factor stored back 6, piece base 2);
    per position 4 per input (load and address 2, factor 1, step 1), the transform, 3 stores at 2."""
    R = 2**a
    # count columns by pattern: inputs are the rows n = b + j R (j < 3) with n < nin
    tot = 0
    full = nin // R          # every column has rows j < full; columns b < nin - full R have one more
    rem = nin - full * R
    for extra, ncols_fn in ((1, lambda r: rem), (0, lambda r: R - rem)):
        j_rows = full + extra
        if j_rows == 0 or ncols_fn(0) == 0:
            continue
        # the residues n mod 3 = (b + j R) mod 3 depend on b mod 3; split the columns by b mod 3
        lo, hi = (0, rem) if extra else (rem, R)
        for bm in range(3):
            ncol = len(range(lo + ((bm - lo) % 3), hi, 3))
            S = {(bm + j * R) % 3 for j in range(j_rows)}
            pos = 4 * j_rows + fwd3(S) + 6
            tot += ncol * (ob3_call() + 10 * j_rows + VCNT * pos)
    return tot + 2 + 8                            # loop exit, the radix-3 constants loaded (4 loads with addresses)

def stage_out(a, lo_row, hi_row):
    """pruned inverse radix-3 stage: per column b, the outputs n = b + j R in [lo_row, hi_row); per output row and
    call 10; per position 3 loads at 2, the wanted outputs, per output its factor 1, step 1, store 2."""
    R = 2**a
    tot = 0
    for b in range(0, R, 1) if R <= 4096 else []:
        pass
    # closed form by intervals of b: the set of wanted j depends on which of b, b+R, b+2R lie in [lo_row, hi_row)
    cuts = sorted({0, R} | {x - j * R for x in (lo_row, hi_row) for j in range(3) if 0 < x - j * R < R})
    for c0, c1 in zip(cuts, cuts[1:]):
        js = [j for j in range(3) if lo_row <= c0 + j * R < hi_row]
        assert js == [j for j in range(3) if lo_row <= c1 - 1 + j * R < hi_row]
        if not js:
            continue
        for bm in range(3):
            ncol = len(range(c0 + ((bm - c0) % 3), c1, 3))
            A = [(bm + j * R) % 3 for j in js]
            pos = 6 + inv3(A) + 4 * len(js)
            tot += ncol * (ob3_call() + 10 * len(js) + VCNT * pos)
    return tot + 2 + 8

def stage_ob4m(a):
    calls = 3 * 2**(a - 2)
    return calls * (14 + 13 + 30 * VCNT + F(VCNT) + 3) + 3 * 2

def conv_group(a, nin, lo_row, hi_row):
    fwd, sp = run_charge(a, a - 2, VCNT)
    parts = dict(inp=stage_in(a, nin), fwd=3 * fwd, ob4m=stage_ob4m(a), inv=3 * fwd, out=stage_out(a, lo_row, hi_row), ctrl=23)
    return parts, sp

if __name__ == '__main__':
    K = 173472348
    # the geometric phase of 4.6 at r = 20: length 3 * 2^27, K inputs, rows K .. 2K - 1 out, 2^32 positions
    p, sp = conv_group(27, K, K, 2 * K)
    g = sum(p.values()); GEO_MINE = 2**22 * g + 2 * (7 * 2 * K + 2)
    print('GEO analog: split', sp, {k: f'{v:,}' for k, v in p.items()})
    print(f'  mine {GEO_MINE:,}  base GEO 186,964,682,507,269,812,494  ratio {GEO_MINE / 186964682507269812494:.8f}')
    # the one-convolution extension of the prefix: length 3 * 2^28, 2K inputs, rows 2K .. 4K - 1 out, 2^31 positions
    p, sp = conv_group(28, 2 * K, 2 * K, 4 * K)
    g = sum(p.values()); X_CONV = 2**21 * (g + 2**27) + 2 * (7 * 4 * K + 2)   # with the margin of 2^27 per group
    print('X_CONV: split', sp, {k: f'{v:,}' for k, v in p.items()})
    print(f'  group {g:,}  X_CONV (with the margin 2^27 per group) {X_CONV:,}')
```

Output of `python3 conv_count.py` (`X_CONV = 2^21 * (group + 2^27) + 2 (7 * 4K + 2)`):

```
GEO analog: split (6, 6, 6, 7) {'inp': '1,936,113,529,762', 'fwd': '18,672,795,295,329', 'ob4m': '3,134,554,374,150', 'inv': '18,672,795,295,329', 'out': '2,184,193,615,778', 'ctrl': '23'}
  mine 187,067,854,693,194,752,532  base GEO 186,964,682,507,269,812,494  ratio 1.00055183
X_CONV: split (6, 6, 7, 7) {'inp': '3,872,227,058,490', 'fwd': '38,579,980,508,769', 'ob4m': '6,269,108,748,294', 'inv': '38,579,980,508,769', 'out': '4,368,387,231,546', 'ctrl': '23'}
  group 91,669,684,055,891  X_CONV (with the margin 2^27 per group) 192,245,542,741,871,084,580
```

`toy_xconv.py` checks the identity and the exact pruned formulas over the Pallas field. For random `F` of degree `< 2K`, random geometric nodes and the kernel `kappa'`, it runs exactly the counted sequence:
- the Good-Thomas map;
- the pruned forward 3-point stage with the formulas charged above;
- the radix-2 rows and the product by the spectrum;
- the single-output inverse 3-point stage, rows `2K + l`.

It compares `M(-n_l) c[2K + l]` with direct evaluation of `F(-n_l)` for nine toy sizes. Both residues of `2^s mod 3` occur, so every input and output pattern of the count occurs.

```python
# toy_xconv.py -- Appendix G4: toy-size check of the one-convolution extension of the Graeffe prefix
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
    by exactly the formulas charged in G4 (conv_count.fwd3)."""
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

Output of `python3 toy_xconv.py`: `ok`.

## Appendix L: the line program `L` (yukonautominer entry; the form of mpjunior92 `1291df5c`/`a5cf9f85`, listing form of `4c6dc4cf` Appendix L, as in Jbenisek's accepted r = 17 entry `f1b19101` Appendix L)

### L.1 Construction

`L(x) = F(x - E0_0) / OUTSCALE`, `F` the digest on the line of 2.2 (`W = tau^5`). After round 1 and the round-2 constants the state is `alpha + beta W` (2.2); the round-2 S-box input of lane `i` is `alpha_i + W beta_i = beta_i (W + E0_i)`, `E0_i = alpha_i / beta_i` (every `beta_i != 0` on the deployed constants; the program asserts it). With `x = W + E0_0` lane 0 is `beta_0 x` and lane `i` is `beta_i (x + e_i)`, `e_i = E0_i - E0_0`. Every lane is held as its true value divided by a known nonzero scale; an S-box of a held lane is 3 multiplications and divides the true output by the fifth power of the scale, which the next linear layer absorbs, each output lane held divided by its coefficient on `z0`: a dense layer with the next round's constants is `y_k = z0 + a_k z1 + b_k z2 + k_k` (2 multiplications, 3 additions). Partial rounds use the sparse form of Grassi, Khovratovich, Rechberger, Roy and Schofnegger (USENIX Security 2021) with the same scaling: lane 0 is held as `lambda (h0 + delta)`, lanes 1, 2 as `P (h1, h2) + q` with `P = Mww^j P0` after `j` partial rounds (`Mww` the lower-right 2x2 block of `M`) and `P0 = Mww^-r D`, `D` diagonal, so `P = D` at the exit; one partial round is `u = h0 + k`, `x5 = u^5` (3), `h0 = x5 + n1 h1 + n2 h2` (from the old `h1`, `h2`), `h1 = h1 + v1 x5`, `h2 = h2 + v2 x5`: 12 operations. Counts: entry 2; round 2 (S-boxes 9, dense layer with the round-3 constants 15); round 3 (S-boxes 9, into the partial form 6 multiplications and 6 additions, `D` normalising the `z0` coefficients); `r` partial rounds (rounds 4 to 23 at `r = 20`), 12 each; exit 3 (the round-60 constants); rounds 60-62 (24 each); round 63 (S-boxes 9, row 0 held divided by its `z0` coefficient `OUTSCALE`, 2 multiplications and 2 additions): `2 + 24 + 21 + 12 r + 3 + 72 + 13 = 135 + 12 r = 375` at `r = 20`. The literals are static data words (32 bytes each, section 7(a)); one routine shared by stages B and F loads them into field registers, at the start of each coset and once before the scan (sections 3, 4.3G), charged. The stored value `L(c' +/- s) = F(c +/- s) / OUTSCALE`: the values `g_c(S_{k,i}) / OUTSCALE` give `g_c / OUTSCALE`, which the normalisation to monic of stage B absorbs (`OUTSCALE != 0`), and the scan of stage F compares `L(c' + s)` with `L(c' - s)`, equal exactly when `F(c + s) = F(c - s)`. Registers: the names of the listing (L.4) are at most 16 working field registers beside the literals.

### L.2 Check

`E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff`, `OUTSCALE = 0x18f415597c6190e69168373a646592e4b8b27e690b22789d2b0a5f64685f77b8` (r = 20). The program below (standard library only) builds `L` from the organizer constants file `orchard-pallas-constants.json`, executes it with an operation counter, and asserts `OUTSCALE * L(W + E0_0) = digest(message(W))` with the reference rounds (rounds 0-3, the `r` partial rounds 4.., rounds 60-63, as `verifier/poseidon.py`) at 100 random `W` for r = 0, 1, 3, 7, 10, 20 with `135 + 12 r` operations each; `message(W)` is the canonical pair of 2.2. At r = 17 it prints the `E0_0` and `OUTSCALE` of `f1b19101` L.2. Run: `python3 line_program.py orchard-pallas-constants.json 20 --list`; output (the constants and the listing are L.3, L.4):

```
r = 0: 135 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
r = 1: 147 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
r = 3: 171 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
r = 7: 219 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
r = 10: 255 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
r = 20: 375 operations (135 + 12 r), OUTSCALE * L(W + E0_0) = digest(message(W)) at 100 random W: ok
E0_0 = 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff
OUTSCALE = 0x18f415597c6190e69168373a646592e4b8b27e690b22789d2b0a5f64685f77b8
```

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

### L.3 Constants of `L` at r = 20 (149; with `E0_0`, the 150 literals of 6.2a)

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
pf_a1 = 0x0593f385613a2df412b9d3d8792aec465dfcc61d8c934256367089f3e4b61809
pf_b1 = 0x164aa3d2b21c08e618a2b9a663978cd0ca5fc509814464bb098370f298ad5e1a
pf_a2 = 0x3075f34add29c8bfed40873ab6c6fac5b3bf73c474d03c48cfd63714543adbd5
pf_b2 = 0x06b427e349a99f8f463a4e567ec40265df8d74ebc5565a72e7a1a0398e356bff
p0_k = 0x34058bb8920441623716adeb0155288a2cca42fa34af13309820b9953e4336cf
p0_n1 = 0x124600ec9d4c817f6cb9c94585d6e5d5a8f36b50fb8dd16b579b9a6417a77e41
p0_n2 = 0x38c623018265bf3d95fea9456236bddd4d0296539b990a469b62fd95753fdcc7
p0_v1 = 0x285e596956a6f7ca18550fee8e0f426c31ac9fcc49376edbf86128525c5acc37
p0_v2 = 0x06be2d8f999a4ed98d59d23a84d73b0f6ffe29a7139afbdd2f0c9c17c96d90d5
p1_k = 0x266144e217c50738f29b2b098b54686e360c94c1f64cc0b43c6b0a0cc37fc9eb
p1_n1 = 0x34a91b8a072968ea8442487d027033fd2aeb1790fa4699ab129eca04ea044f2b
p1_n2 = 0x10a390266f6e6f0737a759f30c9be7644a62a44dc6cebd172f21114f917fc74d
p1_v1 = 0x1eaef4aeecdb167f7fe23b600e91e76e4ef1b09ec9816a38df34f7a157653fb9
p1_v2 = 0x048facb63518db2af7e21640ec7b3083a4d25f530e17548590920e5f51b9ab0a
p2_k = 0x1565f5ef914944ad12c16e36ec616abd4dd0f8c94d990dc4ff415ad5a506d732
p2_n1 = 0x062c394b7a878cbf675d312b63a722c05fd6cae1905aaf546a5245802fdc5526
p2_n2 = 0x0649e2f55c298f3625a923af6bb66f14e1bf850b2cddc26d52ef1112cecfabd3
p2_v1 = 0x1e02dbe2f63e22c1ea8dbc239142eed1baa5be0241d06aa852ad4d7428a61fa5
p2_v2 = 0x30b7f0c1d0797fefe7079598ba127c8b1149d3fcb10f2ffda32a4768403f22f3
p3_k = 0x31f134c3cb80372eff4d98f34741c78bf04e38ca64691c338f55660789f29b61
p3_n1 = 0x1aaa9f9c2a990999670da5a5b77e9e6996fc895a19c1836c45825267702bfc32
p3_n2 = 0x05f2b8c06c70eff2c367a5d8fb8b039e4156a3a71e0d55070362cdc9cf101007
p3_v1 = 0x3b6c020fa21922636e835755877912182b0380f4da8658237ed7f9a8eabd67b8
p3_v2 = 0x30895132630b2d4f18af1fed5a2c52c56b3d711cbb2442ab8ff89434791e40c5
p4_k = 0x2ca8302ed55720cd2a1b9478af5a5f4a223bd4fe9f778963e71519b2113aecb6
p4_n1 = 0x01af6310161b170d4c9ca64d910516529391cb495b4c9b319cb949200ae15005
p4_n2 = 0x1a534f32751eee90687d52be02ee00ebb2e6431feb0c2fcf06f86dfe0047a2e7
p4_v1 = 0x3314f2aaa30f03ce1e50d4ba3fc6b880d39f25559fb42483b3214c52cbe9b56e
p4_v2 = 0x27ec18e456524ccb6625307734464160ebed3189437fbf611dff2952df6b9cc6
p5_k = 0x0fb74a39edbf99a426252d65ab2f5b558bfc999d3ec24ddad0ab5d3c66a49cba
p5_n1 = 0x2ac8fc6dd04e764f038e582110eb99bf1c807b01d2995587e8f1fc7e66bada94
p5_n2 = 0x32161935f80cbc5e86669386061e0a4eb685fe0b68826556d3eaccf668e9d9cc
p5_v1 = 0x1b53c84dc27f254ab0f45183993fea1d0ef2b381453e3908b9f288f39fec110b
p5_v2 = 0x2baf5252f35a9e3026eb3c2bcb48ad1501f3c5f4ddc7dea4be51d576a85226d1
p6_k = 0x0111ad1e97070de2c1edeeacffc3a8f1f81c885c649e20b3955b4a2fac77be23
p6_n1 = 0x3cab07475bf69e37c86dbf275acd9abe231ee2ffca810632d8e7697a40ae3ba8
p6_n2 = 0x2dda74e4719652aeab2197200f7711b20369a8bfc9bf4ddf2c6cb04362088fb3
p6_v1 = 0x1f9dd21598468cf95edf193944bfc074685806a93043f9a09085970f6de5c31d
p6_v2 = 0x358b45b06bf28314da968430552a1dea2aa0b782e7afcd9fdd2cd0f9ed34ff1b
p7_k = 0x193745c8d553088262dcb58e17e3468dd24422f6a3987ac69306c8d2935e7ff2
p7_n1 = 0x0f6577a79b31caa9a93a0e3e12c0ec32c709696d7e84d8e45b7a6d1ca62e8500
p7_n2 = 0x1171c6835f8e0ea0078814e615ca89c40b87d629b91f184d1cf6ed03c8a68b8d
p7_v1 = 0x3eeef24c1e50870a5a21b4602bc6d2010eff77d690753f13d6852fe1122ab090
p7_v2 = 0x3e31119df1a94681c573d9297b720ad0e3c9b5d44bee3599121215ec6fdf5c5e
p8_k = 0x35f659b85ed4e1f3c1c3e1f1fdde5ed7f9eb3b2b83d43f106d2416dba5965f7b
p8_n1 = 0x191462e8dd41db18560962ce26b8205c0927774e39f648a390c7eb57cba153f2
p8_n2 = 0x39ce76d8cd93267ff1c75b268e799a4af7e97e1c1e20df3fd535056fd54b88ac
p8_v1 = 0x275e9e6c5e0ceaf0df3053cf26a12614b0578247d524fa4ee235e5217a354749
p8_v2 = 0x3f71b722d986b587a1390ad86d783548b9a470ff1a3d3d817302a06aded14b6f
p9_k = 0x1fb04a7de4c56520f2aaf051fc8ec4eab6978daf4ad22c53ef4fde9bf6100f69
p9_n1 = 0x1ca4ed679c398f047b61048c8d3be8ee9ce1a51c85a7c0dca568cd5b7408149d
p9_n2 = 0x0904c3fa2352c2837782776fdb96a98e5e74430c1d5fdf4882ab3b5df62e16b6
p9_v1 = 0x118878b14cedef5cc89026588914aa733da0513305337c111b1863db06149e09
p9_v2 = 0x288e15d6c89125212571aa66f6105a6ed7db1a8504249e65d23b8c635ee36ead
p10_k = 0x0194f78e9a984a28533ec9f0ef5d08ac0ef765a3eade233a3b45b21ae5fb06ee
p10_n1 = 0x3807bd8e8b88497464f3094f5dced77789fca1bd4c5beadec04de03fa824b7e3
p10_n2 = 0x2fda29fb9ed3bddb92d16b931323112448ae4d0f21dc2256e662e8c4d5c1f512
p10_v1 = 0x379df5059125d497fd2959d4d80e053abe6af7ea71d71823ce32a7dd342270da
p10_v2 = 0x22aa5ef40249dd97ee555fa4ea03f0c03b9546c7469a4bdeb0e2e969945cda46
p11_k = 0x31a5317e72939ab937a13512d323f3d6e2545604b200351fe2c862a30e2c0059
p11_n1 = 0x1eb5a4dc3813f0cf4d11d143be504874682f1bad7eeca5afaacdc62c443b9f51
p11_n2 = 0x2f3fa10bf80f2a93fe17dea53fa864c5e4b3f574d12d7df3dc5abff95e2f25c2
p11_v1 = 0x03b05e1a66268ac42583a0acf0c7f8c83b91dbc9e512d1cbc81b05600d009443
p11_v2 = 0x1fb1bc321129bad739387ec6d0b4a9287e354c100be69094140929067e1f1b5e
p12_k = 0x1782f320036b1c7bc40a2dd19526d90235056921c75ac9170bfe77cd1becbcb2
p12_n1 = 0x09f6343a04eec1eb3b6b7570acb63f06aa8aaf7d1702be9d8e7a18456805e7af
p12_n2 = 0x0a5b3fd70f5bb27b75b8f7580f6628d671fd2142aff17edb99ce5418e8a325f0
p12_v1 = 0x355e74b3b20946174e3eab6e1cbb5f9bf6ba97bdc6f9fdd361bf92c80c6774da
p12_v2 = 0x14a6a63d47b59ff532988f5d3719de7054095dccf74a5ed206bbbf3464d1fe9d
p13_k = 0x26d9b6dbc2d14b67b0301adf9666424dc64420144c0a37dff3d57b6cacf108c7
p13_n1 = 0x29b9c16dd7bd11c5bf4337e16d7fba1f126eeafac4a3e0f91b15e64ef3a21f4b
p13_n2 = 0x07e085240f7bc0231af3d97d74c8f00d838754b9c1aa60e68829eb204af540b5
p13_v1 = 0x1add9deef087b037e1c02d5a46a43b95f2754c3ea3d7828c9c09154567c24412
p13_v2 = 0x1f79fa33604ecefe105bd6acf141c3411bf37420646cc4459dd378caed2b96bd
p14_k = 0x2bca342742d0580cf65fa95da4684862e4e0e66ed103e200add1a4f1940701ba
p14_n1 = 0x1045fa1e5eac0b47e452b301155411788eaef66fa658ad2a6511141d2c5a952e
p14_n2 = 0x0334b95e170974d85de835031134e9bc3a2517c2fb8893a076987103876d70c9
p14_v1 = 0x3c99423045c0073d098ba3ff7c74b6db14ebc3864ec7420daee77c4f8514d02a
p14_v2 = 0x0b9d9b0b63509c8f4c657d8e13ec494833c8418b5f5e22fb9627726fc03a4e44
p15_k = 0x0faa11fee955d83c4d2df7dbd66296897532dab0798f422e29a978527a54c52a
p15_n1 = 0x31025fe0bb4830cfff0ff20830906a245dfbc03032497241e3d7aa8bcb2cabeb
p15_n2 = 0x2f0c9c83cc089e6c8d590c586e5b890052bb37bb7e3ca2df828107934aac05aa
p15_v1 = 0x1056b0d189e2c219d7674ec1f62bfbac046cff81e357a54f02981a6b1be7e775
p15_v2 = 0x38e375b1918653605683aea45279f6a7f749fd8cbe1aed6d9fe91961e70dc4da
p16_k = 0x254ff5c8d0e8ce1725d0fabdf7b0b71b6d72caf59a43c2bb470c46d1796b8942
p16_n1 = 0x2eae5913dd52dfc4e32fe48d80dc32064e03ecea0b13e4c9f91cbd6fe11a3063
p16_n2 = 0x05760fad5e35ad6cd685064d71ca46be0992af2270905a3ba555cd83362ac774
p16_v1 = 0x37e20bd75abd4979501c5307f28df75ea14941026341b1a463f1ea047e32b1de
p16_v2 = 0x37b6e0a00702ce9422cebfae52ab3c0ebea09e8255e66f4c48b0f84dbf9fb589
p17_k = 0x25ea21faa636bc6a2490218c0c3504c05f9ec23a15fdf14f291de9c40b522d08
p17_n1 = 0x3ca6e0caa9d8dfcc97073ac741d40a776d8f9d1f3689b6feea9f97f0bce15b58
p17_n2 = 0x0a0fc8d21a55c057873e35f7a39f076b7a7f5bd18c7aabfdb07bbb09ed073072
p17_v1 = 0x30d155e7399586e61742a23e1b6b04b4947830d1287ff16a755686d5be743c9c
p17_v2 = 0x15c12e4b51164d5626efef034172e1ec75f0a46db5182a95a73f9e9e1aa3b865
p18_k = 0x0b2ad0eca9aed8e6d70a3d50f137bde357ab2a4bb4e98ffe7c4bcdf1ee304c8f
p18_n1 = 0x06d7c792bf2eab8ebc890981287001b6ef86802ef30bd96f97f0eeff0569e1c8
p18_n2 = 0x232ab14fdd689adc18eedae611aa2149b6ca91afdad6107ac9f6e1aa1c2e5fe7
p18_v1 = 0x3d78f41b034cba6bba170eefe82e0598eacffaf18ad80b6ba870114e9d56073f
p18_v2 = 0x32520ff79d036a486ae5b97bb8041dc46ca439f27d62865dcccc87a19206b761
p19_k = 0x2442d48cd264e8ec1f580a77f9c5aa3f5177b9d35b6727fc9c9c509afea94997
p19_n1 = 0x349250fa10e99de4d761122e47ef1abe23a03f69d71a965d42957f6c2c48b2cb
p19_n2 = 0x1fd11d16d9366bf597744a8e6657f7885f8792d8c65bfe063792ab186dd89c18
p19_v1 = 0x06eac99b4705a1e0b62306f90706fdb43f4a8cd7495aa874687814df4ba93ebb
p19_v2 = 0x1817611c65d3b0fbf8bbf84d585b3b8affd36727459b786c9e24d7e7e96b1932
x_k0 = 0x2e6253121e0b4fe20154d1eb9d59e74d931166f162b5a39c901c9e3f1189f29f
x_k1 = 0x325b555b90165cf8f3ffd08c08ab7ad439c5db240307f8ae84ff0b2bba61500f
x_k2 = 0x0dc88b515e3fbddd7f0dd154f9f6378ee4568a1851f1131dc31336ce4c040e95
r60_a0 = 0x2e7fd9d2cba32bd7f017ac08ed5c059d1283bf33260d00c9e9a49c52f9c4c2af
r60_b0 = 0x00c3f8f621f06ca7d402128fa5b6f0dc816cb9ab3fdc36f269ca632fa1f7e362
r60_k0 = 0x320b53051d383b94a8ed11ad29635cd7d61285b9f79309c5c5cc9a683f129e4d
r60_a1 = 0x080c313a2a604ea4e7bb075dc65839b812117b58b2b29c26cef29f7453064c1a
r60_b1 = 0x3d13d37a6844bdbfd015748f5a4fd4353d929b525bc66299212511dcdea1b799
r60_k1 = 0x3c3788822865412018021716681ab092a0a2899d5f91237bf759ab15964716fe
r60_a2 = 0x24a814fbf4430b453ac70466c8d090bb5c529af7504e6442ac67ef48e7777eda
r60_b2 = 0x18806ff6293d992c803f7a6e05443e74ca20717e87702c5f7cc201f48cc6a16b
r60_k2 = 0x3d14f27c0259159f4a0b450d959128c1ed1435982aa4da7a9cb2ee55a93434cf
r61_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r61_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r61_k0 = 0x3a768a7fa812394300f9c90b21381bb23c5c483bfbf9092ceeb8067138fc2e78
r61_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r61_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r61_k1 = 0x22c034553e1a185c6406cad42f2e25f65451a4a179b397b1d5beab93fc8f62a6
r61_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r61_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r61_k2 = 0x32b417e322db76e6b3abd64409da4843aa9f4fb79bdc3da0fca7e70ba0c60bfd
r62_a0 = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
r62_b0 = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
r62_k0 = 0x0354380581edcedb8f4d9cff82f44a09e1e743c40e29eeb5962959ee3b600ba5
r62_a1 = 0x057c2f49737c67ec746d4403d5adf0c807c741cf322cf343150d77a7d90864bf
r62_b1 = 0x0d4e7cc2d8113cc35027f4563b51c2c728b70b85ef34cea5fa2fad48f05ae387
r62_k1 = 0x271ff8d33ad8617a2a6cb1bb0b42889b39f1a0f2f0c23a9cf990edca1cdefb06
r62_a2 = 0x11307fe5c772371bb9531de615997afdc2830b355d06c6657d06c01f0c76e7fa
r62_b2 = 0x283e17ae8f7dd3f06a31f3d99d6c2fe63341d0118a37f5cfc81c869b79bda6f7
r62_k2 = 0x3e22e0dd6c7ed8dac053eda2c753038b6eae2494fa84f6bed46b3838cfe65907
o_a = 0x0fbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6
o_b = 0x2536ae3b5b386405f6e260e9f8a0277eba85b8731f11967d0497ce2eea709acf
```

### L.4 Listing of `L` at r = 20 (375 operations; `x` is input and output; `dst := op a b`, `+` and `*` in `F_p`; the other names are the constants of L.3 or temporaries)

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
u := + h0 p7_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p7_n1 h1
m2 := * p7_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p7_v1 x5
h1 := + h1 m1
m2 := * p7_v2 x5
h2 := + h2 m2
u := + h0 p8_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p8_n1 h1
m2 := * p8_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p8_v1 x5
h1 := + h1 m1
m2 := * p8_v2 x5
h2 := + h2 m2
u := + h0 p9_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p9_n1 h1
m2 := * p9_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p9_v1 x5
h1 := + h1 m1
m2 := * p9_v2 x5
h2 := + h2 m2
u := + h0 p10_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p10_n1 h1
m2 := * p10_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p10_v1 x5
h1 := + h1 m1
m2 := * p10_v2 x5
h2 := + h2 m2
u := + h0 p11_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p11_n1 h1
m2 := * p11_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p11_v1 x5
h1 := + h1 m1
m2 := * p11_v2 x5
h2 := + h2 m2
u := + h0 p12_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p12_n1 h1
m2 := * p12_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p12_v1 x5
h1 := + h1 m1
m2 := * p12_v2 x5
h2 := + h2 m2
u := + h0 p13_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p13_n1 h1
m2 := * p13_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p13_v1 x5
h1 := + h1 m1
m2 := * p13_v2 x5
h2 := + h2 m2
u := + h0 p14_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p14_n1 h1
m2 := * p14_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p14_v1 x5
h1 := + h1 m1
m2 := * p14_v2 x5
h2 := + h2 m2
u := + h0 p15_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p15_n1 h1
m2 := * p15_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p15_v1 x5
h1 := + h1 m1
m2 := * p15_v2 x5
h2 := + h2 m2
u := + h0 p16_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p16_n1 h1
m2 := * p16_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p16_v1 x5
h1 := + h1 m1
m2 := * p16_v2 x5
h2 := + h2 m2
u := + h0 p17_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p17_n1 h1
m2 := * p17_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p17_v1 x5
h1 := + h1 m1
m2 := * p17_v2 x5
h2 := + h2 m2
u := + h0 p18_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p18_n1 h1
m2 := * p18_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p18_v1 x5
h1 := + h1 m1
m2 := * p18_v2 x5
h2 := + h2 m2
u := + h0 p19_k
t2 := * u u
t4 := * t2 t2
x5 := * t4 u
m1 := * p19_n1 h1
m2 := * p19_n2 h2
s := + x5 m1
h0 := + s m2
m1 := * p19_v1 x5
h1 := + h1 m1
m2 := * p19_v2 x5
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

### L.5 Offline count of the literals of `L` and of the root tables (6.2a)

The program below runs the construction of L.2 (`build`) on a counting field type: every addition, subtraction and multiplication is one field operation, `x^e` by square-and-multiply (`bits - 1` squarings and `ones - 1` multiplications, and the `bits - 1` bit steps reported apart); then the root tables of Appendix B as described there (`zeta = 5^((p-1)/(2B))`, `zeta^en`, the six digit bases by squarings, their powers by successive products, the row constants, one batch inversion of the 227 values). Charges as in 6.2: field operation 4, bit step 3, each output literal 324. Run: `python3 count_offline.py orchard-pallas-constants.json 20` (beside `line_program.py`). Output:

```
constants 149 field ops 52343 inversions 153 square-and-multiply bit steps 38986
check E0_0 0x3a4bd2e80f62c6cde67f816c4a67f17bbd43a70c4d2fca9784cc22ba736569ff OUTSCALE 0x18f415597c6190e69168373a646592e4b8b27e690b22789d2b0a5f64685f77b8
root tables: 224 entries and 3 row values 2 zeta^(row e3), 227 values inverted, field ops 1699, bit steps 537
L literals: 4 * 52343 + 3 * 38986 + 150 * 324 (output) = 374930
root tables: 4 * 1699 + 3 * 537 + 454 * 324 (output) = 155503
new offline work, with at most 900 for the word operations of e3, en: 531333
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

## Appendix B: the stage-B point loop on root tables (yukonautominer entry; the method of mpjunior92 `1ac48175`, in the coset form of Jbenisek's accepted r = 17 entry `f1b19101` Appendix B)

Layout (section 3, 4.2): coset `k < kappa = 115648232` fills the transform input `k` of `B = 3 n` points, `n = 2^31`, and stores the value at `s_{k,i} = v_k zeta^i` at position `row * n + rev_31(i mod n)`, `row = i mod 3` (the layout of `f1b19101` Appendix B, the same sources); the inputs of the cosets follow each other. The base loop ran over `(k, i)` and paid per point the two point additions, one subtraction, one multiplication by `1/(2 s_{k,i})`, the two recurrences, the store with its address 2, the calls 10 (the two evaluations, the index routine, the row counter), the index routine `12 + 7 * 31 + 2 = 231` and the loop control 3: 252 per point (the itemisation of `f1b19101` Appendix B for this loop), `252 kappa B + 2 = 187,754,631,477,923,414,018`.

Here the positions are visited in storage order: coset `k`, then `row` (3), then `j` in `[0, n)` by the six digits of `j` (6, 5, 5, 5, 5, 5 bits, high digit outermost). By the Chinese remainder theorem `i = (row * e3 + k2 * en) mod B` with `k2 = rev_31(j)`, `e3 = 0 mod n`, `e3 = 1 mod 3`, `en = 0 mod 3`, `en = 1 mod n`, so `zeta^i = +/- zeta^(row e3) * (zeta^en)^(k2)` (`zeta^B = -1`), and the stored value is the same for both signs (section 3). `(zeta^en)^(rev_31(j))` is the product over the digits `x_l` of `j` of the table entries `T_l[x_l] = (zeta^en)^(rev_(d_l)(x_l) * 2^(31 - o_l - d_l))` (`o_l` the bit offset of digit `l`), and `1/(2s)` the product of the inverse tables with the row constant `1/(2 zeta^(row e3))` and `w_k = 1/v_k`. Per trial `c' = c + E0_0` and the start pointer 2 and `v_0 = w_0 = 1` 2; per coset `v_(k+1) = v_k + v_k`, `w_(k+1) = w_k / 2` (a product by the constant `1/2`) and the loop control: 5; per row the two row constants loaded with their addresses and multiplied by `v_k`, `w_k`, with the loop control: 9; each outer digit level loads two entries and forms two products (9 with its loop control); the innermost iteration is the 20 of section 3 (the two calls of `L` at 2 each; `f1b19101` charges 18 with the calls at 1); every loop exit 2. The loads of the 150 literals of `L` at each coset (300) are charged in row B beside the loop. Code and static data (section 7(a), `65,536` bytes): `L` (375 instructions of at most 16 bytes, `6,000`), one literal-load routine shared by stages B and F (150 loads with their address operations, at most 300 instructions, `4,800`), the point loop and the scan (at most 600 instructions, `9,600`), the 150 literals and the 454 table words (`19,328`): `39,728` bytes, below `65,536`. Tables: `64 + 5 * 32 = 224` entries and their inverses and 6 row constants, `454` words, computed offline (6.2a, L.5; six digits rather than the four of `f1b19101` keep the tables small). Registers: the partial products `s`, `u` of its seven levels (rows and six digits), `v_k`, `w_k`, `1/2`, `c'`, the two loaded table entries and the held first output of `L` (at most 22 field registers) beside the 16 working registers of `L` and its 150 literals, loaded into field registers at each coset: at most 190 of the 256 field registers (4.2, 7(d)); a loop counter and two table bases per level and the store pointer in integer registers.

Levels and total: the program below prints the closed form `nest(115648232, [6, 5, 5, 5, 5, 5]) = 15,165,536,666,302,697,030` (was `187,754,631,477,923,414,018`). It executes the nest with an operation counter on plans of `3 * 2^a` points with several cosets (`a = 6, 7, 8`, 2 to 5 cosets), asserts at every position `s^2 = (v_k zeta^i)^2` against the base layout and `2 s u = 1`, checks that the counter equals the closed form, and reproduces the published total of `f1b19101` Appendix B (`107,545,495,681,159,510`, at its 18 per point, `kappa = 925186`, digits 7, 8, 8, 8). Row B: `1,490,272,499,175,564,475,572 + 1,490,116,122,840,662,016 * 375 + 15,165,536,666,302,697,030 + 34,694,469,600 = 2,064,231,581,941,809,898,202`, where `1,490,272,499,175,564,475,572 = 2,625,740,984,780,148,931,766 - 1,490,116,122,840,662,016 * 636 - 187,754,631,477,923,414,018` is the part of the base row that this entry does not change (the 115648232 inverse transforms, the solve and the normalisation); Appendix G prints it. (yukonautominer entry, second change, Appendix B.R: that part is replaced by the itemised `445,764,039,526,740,402,216`; row B `1,019,723,122,292,985,824,846`.) Output:

```
plan 2 cosets of 3 * 2^6, digits [2, 2, 2]: 9086 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 3 cosets of 3 * 2^7, digits [3, 2, 2]: 27126 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 4 cosets of 3 * 2^8, digits [2, 3, 3]: 66358 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
plan 5 cosets of 3 * 2^7, digits [1, 3, 3]: 41576 operations = closed form, s^2 = (v_k zeta^i)^2 and 2 s u = 1 at every position: ok
closed form at 18 per point, kappa = 925186, digits [7, 8, 8, 8] (accepted r = 17 entry f1b19101): 107545495681159510
closed form at 20 per point, kappa = 115648232, digits [6, 5, 5, 5, 5, 5] (this entry, r = 20): 15165536666302697030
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
    print('closed form at 20 per point, kappa = 115648232, digits [6, 5, 5, 5, 5, 5] (this entry, r = 20): %d' % nest(115648232, [6, 5, 5, 5, 5, 5]))
```

## Appendix B.R: the interpolation of stage B, itemised (yukonautominer entry, second change; the method of our r = 9 and r = 10 interpolation entries, `710d2041` and its r = 10 port, with the solve of section 3 in its chirp-z form)

`a6f5ffe3` and its bases charged the `115648232` inverse transforms of size `B = 3 n` (`n = 2^31`), the geometric solve of the cosets (two correlations of length `S = 268,435,456` per position) and the normalisation as one remainder of row B, `B_REST = 1,490,272,499,175,564,475,572`, Appendix G (`2000.21` per point of the `kappa B = 745,058,061,420,331,008`), not itemised. This entry runs and charges the same computation as follows; the evaluations, the point loop and every other row are unchanged.

**Rows.** In the layout of Appendix B, coset `k` stores the value at `S_{k,i} = u_k omega^i` at position `row * n + rev_31(i mod n)`, `row = i mod 3`, in the block array of stage B. With `rho = omega^e3` (order 3) and `nu = omega^en` (order `n`; `e3 = 0 mod n`, `e3 = 1 mod 3`, `en = 0 mod 3`, `en = 1 mod n`), `omega^i = rho^row nu^(i mod n)`, so row `r` of coset `k` holds the values of `w_k(rho^r X)` on the subgroup of order `n` in bit-reversed order (`w_k` the polynomial of degree `< B` of section 3). The twiddle table of stage init holds the powers of `psi = 5^((p-1)/2^32)` (`ntt_init(32)`, `2^31` entries), and `psi = zeta^3`, so its root of order `n` is `tau = psi^2 = omega^3 = nu^3`. An inverse transform of size `n` of a row in the root `tau` (bit-reversed input, natural output, unnormalised) has at output `y` the value `n sum_t w_k[j + t n] rho^(r (j + t n))` with `j = 3 y mod n`; the fused pass reads `y = d j mod n`, `d = 3^-1 mod n = 715,827,883`, stepped by `d` with one conditional subtraction (4 per `j`).

**Row inverses.** Each of the `3 * 115648232 = 346,944,696` rows runs the inverse block-form passes of 4.2 on `2^31` points in place (the inverse block bodies of 1 to 7 layers; the group twiddles from the twiddle table of stage init, read at stride 2 for the plan of `2^31` points as in 4.3G): per pass of `k` layers from layer `l`, `2^(31-k)` blocks at `blk(k) = 2^(k+1) + 3k 2^(k-1) + 3`, `2^l` groups at `grp(k)` and the inverse set-up `6 + (9k + 2) + 12`; the group-0 variant is not taken. The least-charge split without the group-0 variant is `6, 6, 6, 6, 7` (dynamic program, cost20.py; an upper bound on the split of 4.2, which takes the variant): `124,086,686,659` per row (`57.78` per point), `43,051,217,780,554,010,664` for the 346,944,696 rows. The factor `n` of the unnormalised inverses is not removed (folded into the normalisation).

**The fused pass (per `j < n`).** For each coset `k`: the three loads `Q_(k,r)[y]` with their addresses (the base address of the group is formed once per `j`; each load is the base plus the fixed offset `(3k + r) n`) 6; the 3-point inverse DFT across the rows, `A = Q_1 + Q_2`, `D = Q_1 - Q_2`, `Y_0 = Q_0 + A`, `h = Q_0 - A/2`, `E = c D` with `c = (rho^-1 - rho^-2)/2`, `Y_1 = h + E`, `Y_2 = h - E`, 8, whose outputs are `3n w_k[j + t n]` at the three `t` with `j + 2t = s mod 3` (`n = 2 mod 3`; the twist of the radix-3 stage is a rotation of the output index); per `t` the running factor `r_(k,t) = u_k^-(j + t n) / (M'(z^k) z^C(k,2))` loaded, applied, advanced by the step `u_k^-1` and stored back, and the product stored at position `kappa - 1 - k` of the input buffer `X_t` of the first correlation: the load and the two stores, each with its address (4.2), 6, the two multiplications 2, 8 each, 24; the step `u_k^-1` loaded from its table with its address 2; the coset loop 3: `43` per coset. Per `j`: the base address 1, the read index 4, the loop 3: `115648232 * 43 + 8 = 4,972,873,984`, `4,972,873,984 * 2^31 = 10,679,165,564,204,613,632`. The loop over `j` is written three times, once per rotation (`j mod 3`), so no counter modulo 3 is kept; `n = 2 mod 3` leaves a tail of two iterations. The product `a_k z^-C(k,2)` of section 3 (`a_k = W_k[j'] / M'(z^k)`, `W_k[j'] = u_k^-j' w_k[j']`) is thus formed by one multiplication; the constants `1/(M'(z^k) z^C(k,2))` sit in the initial values of the running factors.

**The solve (per position `j' = j + t n < B`).** Section 3 recovers `h_t'[j'] = g_c[j' + t' B]` (`t' < 115648232`) from the `W_k[j']` by two correlations, each one cyclic convolution of length `S = 268,435,456 >= 2 kappa - 1`: (1) the forward transform of `X_t` (its tail `kappa .. S - 1` is zero: the first pass of each forward transform reads the input buffer and writes the work buffer, so the zeros, written once per trial, stay), the pointwise product with the spectrum of the chirp `z^C(i,2)` (`i < 2 kappa - 1`), the inverse transform; the outputs at `kappa - 1 + i` (`i < kappa`) are `A(i) z^C(i,2)` up to the factor `S`; (2) each is multiplied by `z^-C(i,2)` (a table) and stored at position `kappa - 1 - i` of the input buffer `Y` of the second correlation (zero tail likewise), the forward transform, the pointwise product with the spectrum of `(mu_1, ..., mu_kappa)` scaled by `lambda`, the inverse transform; the outputs at `kappa - 1 + t'` are `g_c[j' + t' B]` (`lambda`, the monic scaling, absorbs the factor `3n` of the row inverses and the 3-point stage, `1/OUTSCALE`, the factors `S` of the two inverses of length `S` and the leading coefficient). Each transform of length `S = 2^28` is a transform of 4.2: one row of `S` points in block form, split `7, 7, 7, 7` (the least charge without the group-0 variant): forward `13,734,397,392`, inverse `13,734,397,396` (cost20.py; twiddles from the table of stage init, stride `2^4`). Per position (every load and store outside the block-form passes with its address operation, 4.2): four transforms `2 * 13,734,397,392 + 2 * 13,734,397,396 = 54,937,589,576`; the two pointwise products, each per point two loads and the store with their addresses 6, the product and control 2, `2 * 8 S = 4,294,967,296`; the chirp scaling, per `i` the load, the table load and the store with their addresses 6, the product and control 2, `8 kappa = 925,185,856`; the stores into the array of `g` (`n1 = kappa B` words; the positions above `m` receive the computed zeros, so none is skipped and no zero-fill is run), per `t'` the load and the store with their addresses 4, the pointer and control 2, `6 kappa = 693,889,392`; each of these element loops is written eight elements per pass: 3 of control per pass of eight, at most 3 per element of a tail of fewer than eight, and 3 per loop, inside the control of 1 per element charged; control 10; the entries of the four transforms (6 forward, 3 inverse) (the remaining 32 a margin), charged 50: `60,851,632,180` per position, `60,851,632,180 * 6,442,450,944 = 392,033,655,181,981,777,920`. The buffers, the spectra and the windows are in natural order (bit reversal is absorbed by the block-form passes as in 4.2); the address of each access is one operation.

**The leading coefficient and the constants (once per trial).** `m = 745,058,059,692,382,812 = j_l + 115,648,231 B`: the position `j_l` (its group `j0 = j_l mod n`, `t0 = j_l div n`, read at `y0 = d j0 mod n`) is solved first with `lambda = 1`, its running factors by direct powers; `g_c[m] lambda^-1` is tested nonzero (the test of stage B) and inverted, and `lambda` is folded into the spectrum of `mu` (`S` multiplications). The constants of section 3: `z = 4^B`, the nodes `z^k`, `mu` by the q-binomial theorem of section 3 (the `q`-binomial coefficients by running products, one batch inversion), `M'(z^k)` by the product formula (prefix and suffix products, one batch inversion), `z^C(i,2)` for `i < 2 kappa - 1` and their inverses, the two spectra (two forward transforms), the initial running factors `u_k^-(t n) / (M'(z^k) z^C(k,2))` and the steps `u_k^-1`, `rho` and `c`, the zero tails of the input buffers, the plan, the set-up of the static buffers of the solve and the stage bookkeeping: at most `2 * 10^11` operations (the lead position is one full solve, `6.1 * 10^10`; the two spectra two transforms) with every inversion at 5,610; charged `1,000,000,000,000`.

**Total.** Interpolation `43,051,217,780,554,010,664 + 10,679,165,564,204,613,632 + 392,033,655,181,981,777,920 + 1,000,000,000,000 = 445,764,039,526,740,402,216` (`598.29` per point, was `2000.21`). Row B `1,019,723,122,292,985,824,846` (was `2,064,231,581,941,809,898,202`; Appendix G: `row_b = B_INTERP + 2 * PTS * L20 + LOOP_B + B_LOADS`). `N_max = 190,880,107,259,149,134,049,448 - 1,490,272,499,175,564,475,572 + 445,764,039,526,740,402,216 = 189,835,598,799,500,309,976,092`, `log2(N_max / 636) = 68.0162137853`, `time_log2 = 68.01622`.

**Memory.** The arrays of stage B are those of the base: the block array of the 115648232 transform inputs (the row inverses run in place in it) and the array of `g` of stage A, which the stores of the solve write; the peaks, the arena and the live set are unchanged. The buffers and tables of the solve and the code of the fused pass are `137,439,019,008` bytes of code and static data added to the footprint (section 7); the transforms reuse the block bodies of 4.2. Registers: the passes use the register file as the block form of 4.2 does (at most 256 field registers); the fused pass holds per coset at most 12 field values (three loads, the DFT temporaries, `c`, `1/2`, a factor and a step) and the group address, the read index, `d` and the buffer bases in integer registers. The evaluations of stage B are finished before the interpolation starts, so the 150 constants of `L` are no longer held.

**Checks.** The first program runs the interpolation end to end on toy plans with the real `p` (`kappa = 5, 8, 6, 8` cosets of `3 * 2^a` points, `a = 3, 5`; `a` odd so that `n = 2 mod 3` as at `a = 31`; the geometric points `u_k = 4^k`, `z = 4^B`; `S` the smallest `2^b` or `3 * 2^b` that is at least `2 kappa - 1`, here `12` and `16` (`S = 16 = 2^4` a power of two as at r = 20)): the values `g(u_k omega^i) / OUTSCALE` of a random polynomial of degree `m` (the leading coefficient in each of the three thirds `t`, in the last block `t' = kappa - 1` as at r = 20) in the layout of Appendix B; the row inverses in the root of the twiddle table (`tau = nu^3` asserted) with the read index `y = d j mod n`; `M`, with `mu` by the q-binomial route (running products, one batch inversion) asserted against the product, and `M'(z^k)` (the product formula asserted against the derivative of `M`); the fused pass with the rotation and the running factors; the two correlations as cyclic convolutions of length `S` with the chirp and `mu` spectra; the leading coefficient first and `lambda` folded into the `mu` spectrum. It asserts the exact monic coefficients and the zeros above `m`, and that its counter of the charged operations of the pass outside the transforms equals the formulas of the second program. The transforms of length `S` are computed there by a direct DFT; their charge is that of 4.2, computed by the second program, which prints the split, the charges and the totals.

```
plan  5 cosets of 3 * 2^3, deg  100, S = 12 (lead at j0 =  4, t = 0, t' = 4): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  8 cosets of 3 * 2^3, deg  190, S = 16 (lead at j0 =  6, t = 2, t' = 7): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  6 cosets of 3 * 2^5, deg  520, S = 12 (lead at j0 =  8, t = 1, t' = 5): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
plan  8 cosets of 3 * 2^5, deg  700, S = 16 (lead at j0 = 28, t = 0, t' = 7): row inverses in the table root, fused 3-point DFTs, untwist by running factors with 1/(M' z^C(k,2)) folded, two cyclic correlations of length S per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; operation count of the pass outside the transforms = formula: ok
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
of 4.2, cost20.py); the program counts the charged operations of the pass other than the transforms per j and per j'
and compares them with the formulas of cost20.py.  Asserts the exact monic coefficients and the zeros above m.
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
    random.seed(20)
    for a, kap, m in ((3, 5, 100), (3, 8, 190), (5, 6, 520), (5, 8, 700)):
        S, (t0, j0, tl) = run(a, kap, m)
        print('plan %2d cosets of 3 * 2^%d, deg %4d, S = %2d (lead at j0 = %2d, t = %d, t\' = %d): row inverses in the table root, '
              'fused 3-point DFTs, untwist by running factors with 1/(M\' z^C(k,2)) folded, two cyclic correlations of length S '
              'per position with 1/lead folded into the spectrum of mu: monic coefficients exact, zeros above m; '
              'operation count of the pass outside the transforms = formula: ok' % (kap, a, m, S, j0, t0, tl))
    print('per coset and j %d, per j %d, per j\' %s' % (per_k(), per_j_extra(), '16 S + 14 kappa + 60 + the four transforms of length S'))
```

```
row inverse of 2^31 points, split [6, 6, 6, 6, 7] (exact minimum): 124086686659
rows: 3 * 115648232 = 346944696 row inverses: 43051217780554010664
transform of S = 268435456 points: forward 13734397392 (rows split [7, 7, 7, 7]), inverse 13734397396 (rows split [7, 7, 7, 7])
fused pass, per j < 2^31: 43 per coset * 115648232 + 8 = 4972873984; total 10679165564204613632
solve, per j' < B: 2 * 13734397392 + 2 * 13734397396 + 16 * 268435456 + 14 * 115648232 + 10 + 50 = 60851632180; total 392033655181981777920
once per trial (constants, spectra, lead, lambda, buffers, bookkeeping): 1000000000000
interpolation of stage B: 445764039526740402216 (598.29 per point of 745058061420331008)
```

```python
"""Appendix B.R count (yukonautominer entry): the interpolation of stage B at r = 20 under the pass charges of 4.2.
A block-form pass of k layers from layer l0 of a row of 2^a points: 2^(a-k) blocks at blk(k) = 2^(k+1) + 3k 2^(k-1) + 3,
2^l0 groups at grp(k) (16 for k <= 3, 24 for k = 4, 2^k + 8 for k = 5, 6, 7), the set-up 5 + (9k + 2) + 12 (forward) or
6 + (9k + 2) + 12 (inverse); the group-0 variant is not taken.  A transform of S = 3 * 2^a points: the twiddle-free
radix-3 stage at 8 per point (charged per point, not per leaf of three) and three rows (S = 2^a: one row); the split of each row is the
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
    if S & (S - 1) == 0:                         # S = 2^a: one row in block form
        return row(S.bit_length() - 1, inv)
    a = (S // 3).bit_length() - 1; assert S == 3 * 2 ** a
    c, ks = row(a, inv); return 3 * c + 8 * S, ks

KAP = 115648232; S = 268435456; n = 2 ** 31; B = 3 * n
PER_K = 43; PER_J = 8                        # per coset: 3 loads 6, DFT3 8, step load 2, 3 x 8, loop 3 (every load and store with its address)
CALLS = 50                                   # the entries of the four transforms (6 forward, 3 inverse) and the radix-3 constants
def per_jp(F, I): return 2 * F + 2 * I + 16 * S + 14 * KAP + 10 + CALLS   # pointwise 8 per point, chirp scaling 8 and stores 6 per entry
ONCE = 10 ** 12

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
