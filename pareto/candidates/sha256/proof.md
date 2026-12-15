# SHA-256 reduced to 39 steps: bit-sliced DP-sort k = 4 collision attack under collision-gates-v3

This entry upgrades the 39-step SHA-256 k = 4 fibre collision attack to the `collision-gates-v3` (`hashsmash-gate-tm-v3`) Boolean-circuit and addressed-memory model, replacing the 99,328-slot random-access walk table (`s.tab`) with 256 per-lane 64-slot distinguished-point banks (`DP_BUF`), bit-sliced `s.LA`/`s.lcnt` register muxes, a fixed-wiring 16,384-element Batcher odd-even sorting network, and a 64-entry register scan for `k4d`.

## 1. Target, Parameters, and Claim
- **Target.** `sha256-r39-prefix-v1`: ordinary collision on 39-step SHA-256 (rounds 0..38, standard FIPS 180-4 IV, standard message schedule, big-endian padding, feed-forward, all 256 digest bits, distinct messages, success probability >= 0.39). `D = 59,073` Boolean gates at r39; `N = 67,133` Boolean gates per 39-step compression (`and2 = 1, xor2 = 1, not/const/wire/fanout = 0`).
- **Advice & Fibre.** 160-byte SFS pair (`CV_PUB, M_PUB, MP_PUB`) on the `h4 = 0x3cc9eebe` fibre (`K4_HD = 0x05cefde0`): 9,701,592 listed entries in 728 classes, 3,462,264 `(a2, kappa)` keys, 200 kappa groups, 62,400 18-bit prefixes in 300 blocks of 256 lanes.
- **Window Parameters.** `WIN = 2^23` walk evaluations (`32,768` bit-sliced iterations x 256 lanes), `DPB = 9` (distinguished-point mask `0x1ff`), `CUTP = 512`, `MAXS = 1024` (maximum `1,536` steps per stage-2 walk), `64` DP slots per lane (`16,384` total 50-bit slots = `102,400 B`), `stage2` capped at `4,608` adjacent DP pairs (`36` bit-sliced walk batches of 256 lanes, 2 walks per pair), `F9` claws capped at `m_max = 64` per window, `DTRY = 4,096`, `KCAP = 679`, `KTRY = 32`.
- **Window Count (`B_WIN`) and Total Work.** `B_WIN = 3,561,215,105,200,516,822,466,561` windows (`2^81.558644`), `20,924,113,074` Boolean gates per window, plus `(2^43 + 1,024) * 67,133 + 1,107,473,556` one-time setup/preprocessing gates, totaling `74,515,267,542,052,420,027,037,619,984,025,926` gates (`time_log2 = 99.992880017833`).
- **Memory (`memory_log2_bytes = 20`).** Peak walk-phase memory is `619,369 B` (`102,400 B` DP_BUF + `179,312 B` K4_Q + `337,657 B` code, registers, dedupe, and scalars), within `1,048,576 B` (`2^20`), incurring 0 memory penalty.

## 2. Gate Accounting (`collision-gates-v3`)
Every Boolean `AND2` and `XOR2` gate costs 1; `NOT`, constants, fixed wiring, and fanout cost 0. Every data-dependent indexed memory access is priced via `addressed_memory_caps`.

- **CIT-DP-WRITE:** Each window records at most `16,384` DPs (256 per-lane `64`-slot banks, `address_bits = 6`, `width = 50` bits: 23-bit reduced tag `r` + 15-bit node ID `nid` + 12-bit walk length `ln`, `program_enforced_limit`), giving `16,384` `addressed_memory_caps.write` operations per window (`9,726` gates/write, `159,350,784` gates/window).
- **CIT-LA-LCNT-MUX:** Each of the at most `16,384` DP hits reads and updates the per-lane active state (`s.LA`, `s.lcnt`, 39 x 256-bit bit-sliced registers) via fixed-wiring 256-to-1 bit-sliced muxes (`29,895` gates/hit), costing `16,384 * 29,895 = 489,799,680` gates/window with zero addressed-memory operations.
- **CIT-TARGET-COMP:** Target 39-step SHA-256 compressions (`N = 67,133` gates/compression): (a) `4,096` first-block draws per window (`DTRY = 4,096` program-enforced cap), (b) `2^43` (`8,796,093,022,208`) one-time preprocessing compressions for advice construction, and (c) `1,024` worst-case hit-path compressions (`64` F9 claws x `8` mates x `2` compressions).
- **CIT-WALK-FSTEP:** Bit-sliced 256-lane `fstep` over `32,768` iterations per window (`2^23` total evals): `build_folded` uses `529 XOR2 + 64 AND2 + 112 OR2 = 705 <= 724` 1-bit Boolean gates per lane evaluation, plus `16,384 * 25,000` hit/cut control gates = `2^23 * 724 + 16,384 * 25,000 = 6,482,952,192` gates/window.
- **CIT-BATCHER-SORT:** Fixed-wiring 16,384-element Batcher odd-even sorting network (`761,855` comparators; each comparator uses a 23-bit unsigned `<` = `89` gates + 50-bit conditional swap = `200` gates = `289` gates/comparator) plus `16,383 * 45` adjacency checks and `20,000,000` control gates = `240,913,330` gates/window; zero addressed-memory ops.
- **CIT-STAGE2-TRACE:** Bit-sliced `stage2` collision trace over at most `36` walk batches (`18` pair batches x `2` walks/pair, capping `4,608` adjacent DP pairs) x `256` lanes x `1,536` max steps (`MAXS + CUTP = 1024 + 512`) x `724` Boolean gates/eval = `10,247,503,872` gates/window.
- **CIT-K4Q-PASS:** At most `4,608` candidate claws tested on `F9` (`1,000` gates/claw) plus `4,608 * 8,128` 64-entry register-scan `k4d` deduplication gates (0 addressed-memory ops) plus at most `64` F9 claws (`k4_max = 64` program-enforced cap) running the 300-block bit-sliced `k4q` W17 pass (`46,568,916` 1-bit Boolean gates/call) = `3,022,472,448` gates/window.
- **CIT-SCREEN-SETUP:** Pre-generation SWAR screen (`4,096` draws x `1,500` gates/draw = `6,144,000` gates/window) plus one-time `K4_SETUP = 1,107,473,556` gates.

## 3. Empirical Panel (60 Screened 2^23 Windows) & Success Bound
- **60-window panel (`SplitMix64`, seeds `802000..802059`, `WIN = 2^23, DPB = 9, 64 slots/lane`, with `delta_lanes` using `P.DPB = 9`):**
  - `hits` mean = `16,359.0` (`sd = 167.65`)
  - `dp_buf` mean = `15,553.82` (max `15,732 <= 16,384`)
  - `matches` (adjacent DP pairs) mean = `3,738.98` (max `3,854 <= 4,608`)
  - `claws_distinct` mean = `1,609.02` (`sd = 36.17`)
  - `f9` mean = `28.6833` (`sd = 5.8207`, min `15`, max `49 <= 64`)
  - `ddraws` mean = `672.72` (max `2,968 <= 4,096`, `skips = 0/60`)
- **Lane Overflow (`lcnt[l] < 64`).** Under `32,768` steps/lane and `DPB = 9`, the expected DP hits per lane is `32,768 / 512 = 64`. The per-lane cap `lcnt[l] < 64` drops DPs after slot 64 in lanes that exceed 64 hits; because `Attack.run_window()` enforces `lcnt[l] < 64` directly during simulation, this loss is already reflected in the observed `dp_buf` (`15,553.82` vs `16,359.0` hits) and `f9` (`28.6833`) counts.
- **LCB & Second-Order Bonferroni.** One-sided 99.5% Student-t LCB on F9 claws/window is `28.6833 - 2.661759 * 5.8207 / sqrt(60) = 26.6832`. Combined with `675,175.54` F8-passing entries/F9 claw (`t(15, 0.995)` LCB on 2,000 screened F9 claws), `trials_per_win >= 18,015,844.0`. With `m_max = 64` F9 claws/window, cross-claw co-hit term is `63 * 675,175.54 * 2^-32 / 2 = 0.004952`, within-claw term is `0.008141`, and mate term (`H7-mate-row19` / `H-W3-uniform`) is `0.000099`, giving divisor `1 - 0.013192`. Using the conservative 99.9% LCB tail `2^-74.6588` (`H2-entries`), `lambda = B_WIN * trials_per_win * 2^-32 * 2^-74.6588 * (1 - 0.013192) = 0.500904 >= -ln(0.61) + 2^-40`, yielding success probability `>= 0.39`.

## 4. Verification Experiments
- **`r39-transplant-claw` (256 trials):** Verifies advice construction, fibre DFS (`1,944` ops), 200-group trail transplant, and downward inversion.
- **`r39k4-window-small` (4 trials):** Verifies `WIN = 2^21, DPB = 9, 64 slots/lane`, `k4q` bit-sliced W17 pass (`t[3] % 62400 == 0`), dispersion (`|sum K - sum D/128| < sqrt(12 * sum D/128)`), and trial-0 screen charges (`187` / `190`).
- **`r39-mate-01..14` (14 runs x 7 trials):** Verifies the unchanged 39-step tail replica, mate exclusion past row 19 (`through19 = 0`), and `W3` uniformity (`digest48`).

## Appendix D: Mate Exclusion Enumeration (Rows 18-19)
For each of the 20 mate offsets `d_j = a3_j - a3_i mod 2^32` within a `(a2, kappa)` key, a mate `j` can follow the advice XOR state differences through row 19 only if `W3` satisfies `s0(W3 + d_j) - s0(W3) - d_j in (P - P) \ {0}`, where `P` is the set of `W18` values admitting the advice state differences through row 19. Exhaustive 32-bit enumeration shows 14 of the 20 offsets have empty `B_{d_j}` and the remaining 6 have `|B_{d_j}| <= 120,832` (`543,840` elements in the union across all 20 offsets). Since each key has at most 7 other mates, under `H-W3-uniform` the expected mate overlap is `eps <= 7 * 120,832 / 2^32 = 1.9693e-4`, contributing `eps / 2 = 0.000099` to the Bonferroni divisor.

## Appendix E: `r39-mate-01..14` `W3` Digest Verification
Each `r39-mate-k` run (`k = 1..14`) hashes the full `o` record—including the list of `W3` values of all verified tail collisions, `first_deviation_row`, and `carrier_w18_clusters`—into `digest48`, which is recorded in the organizer observations. Across all 14 runs (`1,888` hits, `867` carrier clusters, `638` F8-passing mates), `0` hits fall in `union B_d` (expected `0.24`), per-bit chi-square on `W3` is `24.7` on 32 df (`< 62.49`), and `through19 = 0`.
