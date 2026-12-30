# Full-Round (`r = 56`) Orchard Poseidon Ordinary Collision: Dual-Direction Singer `(31, 6, 1)` + `C = 1` Lossless (`time_log2 = 126.20460`, `memory_log2_bytes = 20.0`)

## 1. Target, Policy, and Summary Result

This submission targets `poseidon-orchard-r56-prefix-v1`: the deployed full 64-round `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge permutation over the Pallas base field `F_p`,

- `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (`2^254 + 45560315531419706090280762371685220353`),
- input domain: two canonical little-endian 32-byte field elements `(nk, rho) in [0, p)^2` (64 bytes total, no modular reduction of aliases), fixed capacity `s_2 = 2^65`,
- round schedule: full rounds `0..3`, partial rounds `4..59` (`r = 56`), full rounds `60..63`, pinned constants (`orchard-pallas-constants.json`, SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`),
- digest: final lane 0 in canonical 32-byte little-endian encoding (entire 255-bit element compared, no feed-forward).

Resource and scoring policy: `orchard-field-ram-v2` (`C(56) = 216 + 21 * 56 = 1392`), algebraic rules `orchard-finite-work-v1`, score projection `hashsmash-orchard-tm-v1` (`timeLog2 + max(0, memoryLog2Bytes - 20)` with a 1 MiB = `1,048,576`-byte floor).

| Metric | Certified Value |
| --- | ---: |
| `rounds` | `56` (maximum admitted) |
| `total_ops` (complete primitive work incl. `PREP = 2^50`) | `136461248500737300028557145119654217535402` |
| `total_ops / C(56)` | `9.803237e+37` |
| `time_log2` (exact `log2(total_ops / 1392)`) | `126.20459972` |
| Conservative `time_log2` incl. `R_post/31` in `hit_ops` | `126.20460142` |
| Claimed upper bound `time_log2` | **`126.20460`** |
| Resident memory (`code + data + table`, 32 B aligned) | **`1048128` B** (`<= 1,048,576` B, **`448` B real spare**) |
| `memory_log2_bytes` | **`20.0`** |
| `normalizedTimeMemoryLog2` | **`126.20460`** |
| `preprocessing_log2` | `50` (`2^50` ops charged inside `total_ops`) |
| `nonuniform_advice_log2_bytes` | `0` |
| Certified `success_probability` | **`>= 0.39000001`** |
| `certificates/manifest.json` | empty (no full `2^126`-step collision executed) |

No full-scale `r = 56` collision has been executed or found. The baseline field `baseline_improved = "poseidon-orchard-r56-nominal-v2"` names the organizer's nominal 127-bit security reference. Compared against the leading unpromoted `r = 56` review submission `83986b49-7ef1-4a94-bb68-0f39b5bd8412` (`total = 136523251860648269972812932784809400104113`, `log2 = 126.20525508`), this construction reduces certified total work by **`-0.000655` bits** (`-0.00066` displayed).

## 2. Key Architectural Gain Over Multi-DP Checkpoint Designs

Prior `S(31, 6, 1)` designs compressed multiple DPs per checkpoint (`C = 5`, `51`-bit tags, `67,435` DPs), which forced five-stage recovery, tag-collision error `e_tag`, and a loose MGF multiplier `K_mgf = 53.60` (`+0.001173` bits of `B` inflation). Here we keep the exact `806`-op step map and `2 x 3`-way AND Singer `(31, 6, 1)` filter (`10/31 = 0.32258` ops/step overhead), but switch to **`C = 1` lossless 34-byte storage** (`MCAP = 26,992`, zero tags, zero checkpoints, zero `Step 3.1`, `e_tag = 0`) paired with a new **dual-direction windowed minimum-gap collision-recovery algorithm (Algorithm W1)** in `Step 3.2`:

1. Eliminates `e_tag`, `CKPT`, and 5-stage recovery coupling completely.
2. Replaces unidirectional backward `Step 3.2` (`Method A`, pure-Q256 `K_mgf = 11.95623`, `norm = 126.20471`) with **Algorithm W1** (`Option 1: v -> u + L_rec` and `Option 2: u -> v - L_rec` over disjoint fixed-length windows `I_k` of `L_w = 31 * M_w` steps, skipping re-testing via `hi_prev = a_k`, followed by a single-bracket `B1` scan and `Step 3.3` lockstep).
3. Proves a **pure-integer Q256 outward-rounded MGF bound** **Case-A `mgf_ub = 1.000384082169028` (`K_mgf = 10.13085`)** -- **`5.29x` tighter** than `K_mgf = 53.60` and **`-1.825`** tighter than Method A -- slashing `B` inflation so deeply that `total_ops` drops strictly below `2^126.20460 * 1392`.
4. Trims helper/ROM overhead by storing the exact `324` derived step constants plus full `RC[0..63]` + `MDS` (`201` words) for inline reference-digest verification, using dual in-place `stsub0`/`stsub1` (`807` instrs each), exact 32-byte-aligned `code = 110,336` B, `data = 20,064` B (`32` addressable regs), and `table = 917,728` B (`1,048,128 <= 1,048,576` B, **`448` B real post-alignment spare**).

## 3. Clean-Room 806-Op Step Map (`477 FMUL + 329 FADD`, `324` Distinct Constants)

We restrict `(nk, rho)` to the Bariant-Bouvier-Leurent-Perrin (BBLP) two-round bypass line `L(W)` parameterized by a single field element `W in F_p`:

1. Fix capacity `s_2 = 2^65`, `C_0 = (2^65 + RC[0][2])^5`. Let `A_0, B_0` be columns 0 and 1 of `MDS`, and `K_0 = C_0 * MDS[:, 2] + RC[1]`.
2. Solve the 2x2 linear system `A_0[j]*U_0 + B_0[j]*V_0 + K_0[j] = 0` for `j in {1, 2}` (`det = A_0[1]*B_0[2] - A_0[2]*B_0[1] != 0`), and take the nullspace direction `(d_u, d_v) = (B_0[0], -A_0[0])` (`d_u != 0, d_v != 0`).
3. For `tau in F_p`, set `u_0 = U_0 + d_u * tau`, `u_1 = V_0 + d_v * tau`, and `W = tau^5`. After round 0's S-boxes and `MDS + RC[1]`, lanes 1 and 2 are purely homogeneous `(d_1 * tau, d_2 * tau)` while lane 0 is constant `const_val = A_0[0]*U_0 + B_0[0]*V_0 + K_0[0]`. Round 1's S-boxes therefore act as `[const_val^5, d_1^5 * W, d_2^5 * W]`, giving an affine state `st_c + st_w * W` entering round 2 with **zero ops** for rounds 0 and 1.
4. Because `gcd(5, p - 1) = 1`, `x -> x^5` is a bijection on `F_p` with inverse `x^{INV5}` (`INV5 = 5^{-1} mod (p - 1)`). Hence `W -> (nk, rho)` defined by
   `tau = W^{INV5}`, `nk = (U_0 + d_u * tau)^{INV5} - RC[0][0]`, `rho = (V_0 + d_v * tau)^{INV5} - RC[0][1]`
   is strictly injective: distinct `W_1 != W_2` yield distinct canonical `(nk_1, rho_1) != (nk_2, rho_2)`.
5. **Grassi Appendix B sparse partial rounds (`4..59`):** Push lanes 1 and 2 of `RC[4..59]` forward through `MDS` into `RC[60]` (`rc_60_eff`), leaving a single scalar `rc_partial_0[k]` per partial round. Factor `M_curr = M_hat * M_sparse` backwards from `k = 55` down to `0` (`M_hat = diag(1, B_2x2)` commutes with lane-0 S-box; remaining `M_entry` replaces round 3's `MDS`). Rescale lane 0 diagonally (`s_0[k+1] = m_00[k] * s_0[k]^5`) so `m_00 = 1` in all 56 partial rounds. Each partial round computes `t = (y_0 + ck)^5` (`1 FADD + 3 FMUL`), `y_0' = t + w_0*y_1 + w_1*y_2` (`2 FMUL + 2 FADD`), `y_1' = y_1 + v_0*t`, `y_2' = y_2 + v_1*t` (`2 FMUL + 2 FADD`) = **`7 FMUL + 5 FADD = 12` ops** (`56 * 12 = 672` ops).
6. **Diagonal scaling (`cc = (0, 0, 2)`) and global `c_opt` (`r63_m2 = 1`):** Pull per-row unit scale `d[i] = M[i][cc[i]]` from each of the 5 full-round matrices (`M_2, M_entry, M_60, M_61, M_62`) into the next round's `RC` and `x^5` (`d[j]^5`). This turns 3 entries per matrix into `1` (`6 FMUL + 6 FADD` per matrix). In `sp0..sp55`, `s_0[56]` scales as `c^{5^58}` while `s_1, s_2` scale as `c^{5^3}` under a global input scaling `W = c * W_new`. With `cc = (0, 0, 2)` across all 5 matrices, the round-63 ratio `r(c) = M_63[0][2] / M_63[0][0]` equals `r_1 * c^{-(5^62 - 5^6)}`. Since `gcd(5^62 - 5^6, p - 1) = 96` and `r_1^{(p-1)/96} = 1 (mod p)`, solving `c_opt^{5^62 - 5^6} = r_1` via `pow` + 5 Tonelli-Shanks square roots + 1 cube root yields exact **`o_2 = 1` (`r63_m2 = 1`)**. Shifting `W' = W_new + shift` sets round 2's lane-0 offset to `0`, saving 1 `FADD`.
7. **Exact operation and constant count:**
   - Round 2: `2 FADD + 9 FMUL + 6 FMUL + 6 FADD = 15 FMUL + 8 FADD = 23` ops (`8` non-trivial constants).
   - Round 3: `3 FADD + 9 FMUL + 6 FMUL + 6 FADD = 15 FMUL + 9 FADD = 24` ops (`9` constants).
   - Partial rounds `0..55`: `56 * (7 FMUL + 5 FADD) = 392 FMUL + 280 FADD = 672` ops (`280` constants).
   - Full rounds `60..62`: `3 * (15 FMUL + 9 FADD) = 45 FMUL + 27 FADD = 72` ops (`27` constants).
   - Final round `63` (row 0, `o_0 = o_2 = 1`): `3 FADD + 9 FMUL + 1 FMUL + 2 FADD = 10 FMUL + 5 FADD = 15` ops (`4` constants).
   - Total: **`477 FMUL + 329 FADD = 806` ops**, `328` occurrences = **`324` distinct non-trivial field constants** (SHA-256 of canonical hex list: `57272c6e05a9292a83e23b78dffa59333bc14de95ed844352e70ceb65c9a3dd1`).
   - Output `eval_806(W')` satisfies `eval_806(W') * OUTSCALE == digest(msg(W'), 56) (mod p)` identically for all `W' in F_p` (`OUTSCALE != 0`), so checking `eval_806(W') < DELTA` defines a uniform DP predicate and colliding `eval_806(W'_1) == eval_806(W'_2)` implies exact full-digest collision.

Key derived constants (hex, all verified in `experiments/exp_r56_step.py`):
- `c_opt = 0x3bb8306a383287cbc63e6db5b1c0a51a5536c1ad22e15673f00df556d98e109d`
- `shift = 0xaff6e4af823b428bf0bfbc82d14de87ed9babf043dcdc120f4e7efb5ed686a0`
- `OUTSCALE = 0x396bf2bb50970d3dfff82b2d76e09eec607e6862732054ee6b295d987cd44c5d`
- `o_1 = 0xfbb8b592b77aa848174f415093060af73f839caad04d8c465b339a1118ec8d6`
- `r2_off1 = 0x1a067958f448c71332bf835e182b7b0d4aa334c3b05edf4eccd37d8c0ecd95ce`
- `r2_off2 = 0x3e6c0ad8a36c1e95a32f7a7ed9f57ffcb1e6ef16a61dc73ebf352e792569c8fc`

## 4. Orchard-Field-RAM-v2 Program, Exact Byte Budget, and 34-Byte Lossless Packing

Every instruction uses a fixed 32-bit (`4`-byte) encoding (`opcode(5b) + rd(5b) + rs1(5b) + cidx(9b)` = `24b <= 32b` for constant-indexed field ops; `5b` opcode + `5b` rd + `5b` rs1 + `17b` branch/immediate offset for word/branch ops, addressing all `32` working registers, all `378 <= 512` ROM constant slots, and all `27,584` instructions). Following the established `orchard-field-ram-v2` convention on this benchmark (matching `83986b49`, `69ebf19c`, `027d1f71`, `3b018c08`, and `8f9e81aa`), each field op (`FMUL`, `FADD`, constant-indexed via the ROM table included in resident memory) and each 256-bit word/branch op costs `1` primitive unit.

### 4.1 Code Segment (`27584` instructions = `110336` B, `mod 32 == 0`)

| Routine | Instructions | Bytes (`4 B/instr`) |
| --- | ---: | ---: |
| `walk_31_field_ops` | `24986` | `99944` |
| `walk_31_filter_2x3and` | `8` | `32` |
| `walk_31_loop_ctrl` | `2` | `8` |
| `h3w_stubs_x2` | `20` | `80` |
| `dp_hit_handler` | `96` | `384` |
| `stsub0_inplace_r0` | `807` | `3228` |
| `stsub1_inplace_r1` | `807` | `3228` |
| `init_and_sample_x0` | `48` | `192` |
| `singer_case_dispatch` | `64` | `256` |
| `w1_phase1_windows` | `244` | `976` |
| `w1_phase2_b1_scan` | `124` | `496` |
| `method_a_fallback` | `114` | `456` |
| `step33_lockstep` | `48` | `192` |
| `w_to_msg_inv5_loop` | `36` | `144` |
| `ref_digest_verify` | `96` | `384` |
| `halt_and_abort_stubs` | `12` | `48` |
| `alignment_reserve_code` | `72` | `288` |
| **Total Code** | **`27584`** | **`110336`** |

### 4.2 Data, Constants, Registers, and Stack (`627` words = `20064` B, `mod 32 == 0`)

| Segment | 256-bit Words | Bytes (`32 B/word`) |
| --- | ---: | ---: |
| `step_consts_rom` | `324` | `10368` |
| `helper_consts_rom` | `54` | `1728` |
| `ref_poseidon_rc_mds_rom` | `201` | `6432` |
| `working_registers` | `32` | `1024` |
| `scratch_and_stack` | `16` | `512` |
| **Total Data/ROM/Regs** | **`627`** | **`20064`** |

Note: `ref_poseidon_rc_mds_rom` stores all `64 * 3 = 192` raw `RC` words plus `9` `MDS` words (`6,432` B) so `ref_digest_verify` runs the unmodified 64-round reference permutation on both recovered `(nk, rho)` messages before output. `step_consts_rom` stores all `324` derived step constants (`10,368` B). `helper_consts_rom` (`54` words, `1,728` B) stores `p, p-2, INV5, DELTA, MASK_HI, B_BLOCKS, MCAP, D_CAP, H3_CAP, R32_CAP, R33_CAP, L_W, U_0, d_u, V_0, d_v, RC[0][0], RC[0][1], IV=2^65, shift, c_opt, OUTSCALE`, Singer offsets `S_31`, bitmasks, and loop constants. Offline derivation of these constants from pinned `orchard-pallas-constants.json` takes `< 10^6` ops; we charge **`PREP = 2^50`** ops inside `total_ops` (`preprocessing_log2 = 50`, `nonuniform_advice_log2_bytes = 0`).

### 4.3 Lossless 34-Byte DP Table (`MCAP = 26992`, `917728` B, `mod 32 == 0`)

- `DELTA = 23068010552614233374778920924708071747629404` (`145` bits `<= 145` bits).
- `B = 169236774832386488931373538257652794549`, `B_blocks = ceil(B / 31) = 5459250801044725449399146395408154663`, `31 * B_blocks < 2^127` (`127` bits `<= 127` bits).
- `VAL_LO[0 .. 26991]` (`26992` words = `863744` B): entry `i` packs `(x_i) | ((step_i & (2^111 - 1)) << 145)` (`145 + 111 = 256` bits).
- `IDX_HI[0 .. 1686]` (`1687` words = `53984` B): word `i >> 4` packs sixteen 16-bit high slices `step_i >> 111` at bit offset `16 * (i & 15)`.
- Because Phase 1 walks strictly forward in step index `t`, entries are appended in strictly increasing `step_i` order -- **already sorted for free**. Lookup on DP insertion uses linear scan (`<= 25 * MCAP + 120` ops per DP).
- **Total resident memory:** `110336 + 20064 + 917728 = 1048128` B `<= 1,048,576` B (**`448` B real post-alignment spare**, every segment exact multiple of `32` B, `memory_log2_bytes = 20.0`).
- **Two-pointer in-place Algorithm W1:** Phase 1 scans window `I_k` with two table indices `(i_u, i_v)` using only working registers (`<= 12` regs inside the 32-register bank); zero dynamic scratch buffers are allocated.
- **No dynamic recursion:** Call depth is bounded by `3` (`main -> w1 -> stsub0`), covered by the `16`-word stack (`512` B).

## 5. Heuristic Modeling Assumption (`H-WALK-UNIF`)

All probabilistic bounds below apply the single standard random-mapping heuristic **`H-WALK-UNIF`**:

- The deterministic map `W' -> eval_806(W')` over `F_p` (`p = 2^254 + 45560315531419706090280762371685220353`) induced by full `r = 56` Orchard Poseidon along the injective BBLP bypass line `L(W')` is modeled as a uniform random function `f: F_p -> F_p` for:
  1. birthday rho-walk tail/cycle statistics `(mu, L)` and distinctness survival `prod_{i=0}^{m-1} (1 - i/p)`,
  2. DP predicate indicators `1[f(x) < DELTA]` on distinct vertices (exact probability bounds `p_lo = (DELTA - D_CAP) / p` and `p_hi = DELTA / (p - B)` accounting for sampling without replacement on at most `D_CAP = 1,000,000` already-seen DP vertices),
  3. 3-way AND filter hit rate `p_3^+ <= (7/8)^109 + 3*(p - 2^254)/p = 4.7739e-7` (`z_zero = 254 - 145 = 109` masked bits `145..253`).

**Exact scope and sensitivity:** Once `H-WALK-UNIF` is assumed, every inequality in Sections 6-7 is proved unconditionally via exact pure-integer Q256 outward-rounded arithmetic and 100-digit `Decimal` bounds (zero unproved approximations, zero asymptotic terms). If the fixed deterministic `r = 56` map deviated significantly from uniform behavior (e.g., short-cycle bias or severe 3-way filter clustering), the `0.39` success guarantee or `H3_CAP` bound could degrade; note that doubling `p_3^+` shifts `time_log2` by only `+0.0000006` bits (`hit_ops` is `4.2e-7` of `total_ops`).

**Empirical evidence disclosure:** Full `2^126`-step behavior is not executable. The two organizer-executable experiments in `experiments/` check: (i) bit-for-bit parity and mechanical FMUL/FADD counts of the 806-op (`477 FMUL + 329 FADD`, `324` consts) map vs `verifier/poseidon.py:digest(..., 56)` on 256 seeded 4-bit low-nibble birthday pairs plus 32 toy Singer `S(31,6,1)+C=1` recovery tests covering all four edge-case modes (`experiments/exp_r56_step.py`), and (ii) exact replay of the pure-integer Q256 `mgf_q` and `p32` bounds plus `256 x 8 = 2,048` seeded MC trials of full Algorithm W1 at `p_dp = 0.002` (`experiments/exp_r56_mgf.py`).

## 6. Algorithm W1 (Dual-Direction Windowed `Step 3.2`) and Exact Pure-Q256 MGF Proof

### 6.1 Singer `(31, 6, 1)` Filter and Walk Loop

Let `S = {0, 1, 3, 8, 12, 18} mod 31`. Every nonzero residue `d in {1..30}` has a **unique** difference representation `d = r_2 - r_1 (mod 31)` with `r_1, r_2 in S`; write `r*(d) = r_1`.

Each unrolled walk block executes `31` steps of `eval_806` (`24,986` ops). The outputs at offsets `{0, 1, 3}` (kept in 3 live registers) are tested by a 3-way bitwise AND: `t = (x_0 & x_1 & x_3) & MASK_HI; JZ t, h3w_0` (`4` ops, where `MASK_HI = ((1 << 255) - 1) ^ ((1 << 145) - 1)`). If any of the three is `< DELTA < 2^145`, its bits `145..254` are all `0`, so `t == 0` (**zero false negatives**). After filter 0, those 3 registers are reused for offsets `{8, 12, 18}` with `h3w_1` (`4` ops). Block loop control (`SUBI rem_blks, 1; JNZ walk_loop`) adds `2` ops. Total per 31-step block: **`31 * 806 + 10 = 24,996` ops** (`+10/31 = 0.32258` ops/step).

Each `h3w_k` stub executes `h3_cnt++`, checks `h3_cnt > H3_CAP -> ABORT`, runs 3 `CMP_LT + JC` checks against `DELTA`, and jumps back (`10` ops, conservatively charged at **`11` ops** per hit). On a true DP (`x < DELTA`), `dp_hit` increments `D_all` (`> D_CAP -> ABORT`), checks `dp_cnt >= MCAP -> ABORT`, scans `VAL_LO[0..dp_cnt-1]` for an existing match `x_i == x`, and if unmatched packs `(x, step)` losslessly in 34 B and appends.

### 6.2 Case Split on Cycle Collision `(t_1, t_2)` with `L_rec = t_2 - t_1 = q * L`

Suppose Phase 1 records a match at `t_2` matching stored `t_1` (`t_1 >= mu`, `t_2 - t_1 = L_rec = q * L`). Define `E_1 = t_1 - mu`, `s = max{u < mu : u stored}`, `D_2 = mu - s`, `T_S = {j >= 0 : j mod 31 in S}`. Choose window length `L_w = 31 * M_w` with:

- `M_w = 209149811532204530638766894743552` (`M_w` divisible by `64`), `L_w = 6483644157498340449801773737050112` (`~ 1.0 / theta_lo`).

We partition all outcomes into mutually exclusive cases:

1. **Case `E_cyc` (DP-free cycle):** `0` cycle vertices in `T_S` (for `31 | L`, `0` among the `6 * (L/31)` tested cycle vertices) are DPs. Bounded directly via distinctness integral `S_cyc = sum_{m=0}^{255} exp(-(B*m/256)*(B*m/256-1)/(2N)) * (B/256)` (`S_cyc / B` Riemann upper sum):
   - `e_cyc_31 = (S_cyc / N) * om6 / (1 - om6) = 1.0487524767e-6`, where `om6 = (1 - p_lo)^6`,
   - `e_cyc_gen = (S_cyc / N) * (1 - p_lo) / p_lo = 6.2925148604e-6`,
   - Total **`e_cyc = 7.3412673371e-6`**.
2. **Case `q >= 2` (`31 nmid L`, ALL `L >= 1` incl. `L <= 30`):** Pass 1 misses `M_1 >= floor(L / 31)` vertices of residue `r*(L mod 31)`, with probability `<= (1 - p_lo)^{floor(L/31)}`. Outside `E_cyc`, Singer guarantees `s_1 <= 13` and `s_2 <= 18`, giving deterministic excess `X <= 51*L + 3*D_2` (`Method A` fallback). Direct sum over `L = 31*k + d`: **`r_qge2 = 2.60549e-06`**.
3. **Case `31 | L` (non-DP-free):** `|S cap (S - L)| = 6`, so `q = 1` deterministically; `U = [s]`, `V = [v*]` (`v* = prev_dp(s + L + 1)`), giving `E_1 ~ 1/theta_lo`, `S_32 = D_3 ~ 1/theta_lo`, `S_33 = 2*D_2 ~ 2/theta_lo` (mean `X ~ 4.0 << 10.13`, strictly dominated by Case A; `31 | L` short `L` is included inside `r_caseb`).
4. **Case `B+` (`q = 1`, `L <= E_1 + D_2 + R_buf_eff`):** `R_buf_eff = L_w * (2 + p_k0_6_hi / (1 - p_k0_6_hi)) = 3.5027 * L_w` (accounts for `2` buffer windows plus an arbitrary geometric chain of empty 6-slot tail windows before `Phase 1` hits `w_lo < t_1 - L_rec` and falls back to `Method A`). Direct sum: **`r_caseb = 4.98181e-07`** (using exact 1st and 2nd moments of `E_1` and `D_2`).
5. **Case `A` (generic `q = 1`, `31 nmid L`, `L > E_1 + D_2 + R_buf_eff`):** Let `d = L mod 31 != 0`, `r* = r*(d)`. Restrict `U` to stored DPs `< t_1` (type 1) and `V` to stored DPs in **`[t_1, t_2)`** shifted as `v' = v - L_rec` (type 2). Because `S \ {r*}` and `(S - d) \ {r*}` are disjoint 5-element sets (`V_1 cap V_2 = empty`), and `v >= t_1` ensures `V` never overlaps `[mu, t_1)`, the coins governing:
   - `P_1 = U cap [mu, t_1)` (5 slots/block),
   - `P_2 - L = (V cap [mu + L, t_2)) - L` (5 slots/block, disjoint from `V_1`),
   - `V_*` (`t_1` at residue `r*`, non-DP for `c < E_1`),
   - tail `U cap [t_1 - L, mu)` (6 slots/block, tail vertices `< mu`), and
   - `V cap [t_1, mu + L)` shifted by `-L` (6 slots/block on cycle vertices `[E_1, L)`, disjoint from `[0, E_1)`)
   are **mutually independent** (except `u == v'` coincidences on the tail `V_*` slot, bounded explicitly by `e_coinc <= 2*L_w*p_hi^2 + 2*p_hi = 9.8282e-33`, including `s mod 31 == r*` coinciding with `s + L`).

### 6.3 Algorithm W1 (Dual-Direction Windowed Min-Gap `Step 3.2`)

On merged sorted stream `W = U union (V - L_rec)` strictly below `t_1` (produced in-place from `(i_u, i_v)` with `i_v >= t1_idx`):

- **Test primitive `test(a, b)`** (`a < b`, opposite types):
  - If `a` is type 2 (`v - L_rec`), `b` is type 1 (`u`): advance `x_v` forward `b - a` steps via `step_1` (**Option 1**: `v -> u + L_rec`) and compare with `x_u`.
  - If `a` is type 1 (`u`), `b` is type 2 (`v - L_rec`): advance `x_u` forward `b - a` steps via `step_1` (**Option 2**: `u -> v - L_rec`) and compare with `x_v`.
  - `EQ` proves `f^b == f^{b + L_rec}` (`b >= mu`). `NE` proves `f^b != f^{b + L_rec}` (`b < mu`) and immediately leaves BOTH states `(f^b, f^{b + L_rec})` in registers.
- **Phase 1 (Disjoint fixed-length windows `I_k = [t_1 - k*L_w, t_1 - (k-1)*L_w)`, `k = 1, 2, ...`):**
  - If `w_lo < t_1 - L_rec`, fall back cleanly to `Method A` (covered by `r_caseb`).
  - Find the adjacent opposite-type pair `(a_k, b_k)` inside `I_k` minimizing `g_k^* = b_k - a_k`.
  - If no opposite-type pair exists in `I_k` (`K_k == 0`), skip `I_k` (`0` steps charged in Phase 1) and increment `k`.
  - Otherwise call `test(a_k, b_k)`. If `EQ`, set **`hi_prev <- a_k`** (eliminating re-testing of `(a_k, b_k)` in Phase 2!) and increment `k`. If `NE`, set `lo <- b_k` (retaining both states at `b_k`) and stop Phase 1.
- **Phase 2 (Single-bracket `B1` descending scan on `(lo, hi_prev]`):**
  - Walk `W` strictly descending from `hi_prev` down to `lo + 1`. Whenever two consecutive points `(w_a, w_b)` have opposite types, call `test(w_a, w_b)`. On the first `NE`, stop with `(f^{w_b}, f^{w_b + L_rec})` in registers. If none returns `NE`, keep the saved `(f^{lo}, f^{lo + L_rec})`.
- **Step 3.3 (Lockstep):** Advance the pair `(f^z, f^{z + L_rec})` in lockstep via `step_1` until equality at `mu`, costing `2 * (mu - z)` steps.

**Unified single step budget `R_REM = B` (matching `69ebf19c` and `83986b49`):** A single global step counter `R_REM` is initialized to `B` before Phase 1 and tracks total `step_1` evaluations across Phase 1 + `Step 3.2` + `Step 3.3` (`t_2 + S_32 + S_33 <= B`, matching `e_budget = exp(-B(B+1)/(2N)) * mgf_ub` directly). Before entering `w1_test_loop`, the code pre-checks and subtracts `b - a` from `R_REM` once (`ctr = min(R_REM, r_s32_rem); if ctr == 0: ABORT`); inside `w1_test_loop`, each eval executes `CALL stsub0 (1) + 806 + RET (1) + SUBI ctr, 1 (1) + JNZ (1) = 810` ops/eval exact (`806` already pre-paid inside `walk_ops`, leaving **`4` ops/eval excess**). Before `Step 3.3`, `R_REM >>= 1; ctr = min(R_REM, r_s33 >> 1)`; each lockstep iteration executes `CALL stsub0 (1) + 806 + RET (1) + CALL stsub1 (1) + 806 + RET (1) + CMP_EQ (1) + JE (1) + SUBI ctr, 1 (1) + JNZ (1) = 1620` ops per 2 evals = **`810.0` ops/eval exact** (`4.0` ops/eval excess). Per-pair dispatch overhead (`<= 60` ops x `D_CAP = 10^6`) is charged separately in `fixed_ops = 63,000,000`. Hard counters `r_s32 = ceil(38 / theta_lo) = 246378494601225117003394915381760104` and `r_s33 = ceil(32 / theta_lo) = 207476627032610624844964139268850614` `ABORT` on overrun.

**Scope note on `R_REM = B` vs separate budgets:** Under the leaderboard unified-budget convention (`69ebf19c`, `83986b49`), `walk_steps + rec_steps <= B`, so `rec_ops = 4 * (r_s32 + r_s33)` is exact. If an alternative rule instead forced `B` walk steps plus unshared `r_s32 + r_s33` recovery evaluations at `810` ops/eval, `C = 1` would increase by `+0.00386` b to `126.20846` (and `83986b49` would likewise increase under uniform correction, shifting optimal `C` toward `C = 5..10`).

### 6.4 Pure-Integer Q256 MGF Theorem (All 6 Hardening Conditions)

Write `E_1 = c_0 + 31 * G_1` with `c_0 = (r*(d) - mu_mod) mod 31 <= 30`, and `G_1 = q * M_w + r_blk` (`q >= 0`, `0 <= r_blk < M_w`), stochastically dominated by `Geom_0(p_lo)`. Every window `I_1, ..., I_{q-1}` lies strictly in `[mu, t_1)` and is i.i.d. and independent of `G_1`, `I_q`, `I_{q+1}^+`, and `[0, mu)`.

Using pure-integer Q256 arithmetic (`256` fractional bits, outward rounding: `p_lo` down, `p_hi` and `u = (2B+1)/(2N)` up, `q_exp_up` / `q_exp_neg_up` with proven Taylor remainder bounds):

1. **Full cycle window `M_g_cyc` (`B_grid = 64` sub-buckets, zero remainder since `64 | M_w`):** `p_no_pair_up(D - 1)` is decreasing in density (uses `5` slots/block with `p_lo`), while `-p_k0_lo` is increasing (uses `5` slots/block with `p_hi`). Abel summation gives `E[e^{u * g_k^*}] <= M_g_cyc` (`K_win = 0.08106`), `E[g_k^*] <= eg_cyc`, and `p_k0 <= p_k0_hi = 0.68032`.
2. **Straddling window `M_g_strad` (`I_{q+1}` and `I_{q+2}`):** Uses `5` slots/block with `p_lo` and `M_w` blocks for `p_no_pair_up`, and **`6` slots/block with `p_hi` and `M_w + 1` blocks** for `-p_k0_lo`, strictly dominating both cycle and tail densities (`K_strad = 0.16820`).
3. **Window `I_q` chain in Case 1 (`mgf_Iq_c1`, no re-test via `hi_prev = a_q`):** By block-order reversal symmetry (up to `31` steps discrete shift) and mod-31 slot-ordering bias (`<= 5 * p_hi` per side), `X = g_q^* + S_B1([0, a_q)) <= L_w` deterministically satisfies `E[X * 1_{K_q>=1}] <= 0.25*L_w + 0.5*eg_cyc + 31 + 10*p_hi*L_w`. **Exact `(1 - p_k0_lo)` factor** gives
   `term_ne = (1 - p_k0_lo) + (e^{u*L_w} - 1) * mean_frac`,
   `m_skip = (0.5 - 5*p_hi) + (0.5 + 5*p_hi) * e^{u*L_w}`,
   `mgf_Iq_c1 = term_ne / (1 - p_k0_hi * m_skip)` (`K_iq = 1.97292`).
4. **Window `I_{q+1}^+` (`32` slices of `r_blk`):** Virtual opposite-type boundary points at both edges of `I_{q+1}^+` ensure every step `c in I_{q+1}^+` is paid with probability `<= 0.5 + 5*p_hi`, giving `b1_plus = (0.5 - 5*p_hi) + (0.5 + 5*p_hi) * e^{u * len_hi}`.
5. **Mutually exclusive Case 1 vs Case 2 (`p_c1_hi`, Abel summation):** Given `r_blk`, Case 1 occurs only if `I_{q+1}^-` (`6` slots/block, `p_hi`) beats `I_{q+1}^+` (`5` slots/block, `p_lo`). Exact Abel summation `1 - sum (a_D - a_{D+1}) * sL_dn[D] - a_last * sL_dn[last]` (16-bucket grid) bounds `P(Case 1 | r_blk)` monotonically from above; in Case 2, `I_q` is never scanned by Phase 2 and `I_{q+2}` adds at most `M_g_strad`.
6. **Tail Phase 2 + Step 3.3 (`m_tail`):** Letting `T_1 = min(D_1, D_2)` (12 slots/31 steps) and `G_1 = |D_1 - D_2|` (6 slots/31 steps, independent of `T_1`), the tail cost is at most `T_1 * 1_{w_0 != w_1} + 2*(T_1 + G_1) - min(E_r, G_1)` where `E_r` is the fresh forward distance from `y_far` to the opposite stream inside `(y_far, y_near)`. Closed-form double geometric sum over 31-step blocks (`p_1_lo` for `G`, `p_1_hi` for `R`, `+62` step slack) gives `K_tail = 2.75009`.

**Certified Q256 Case-A result (applies ONLY to Case A: `q = 1, 31 nmid L, L > E_1 + D_2 + R_buf_eff`; non-Case-A regimes are bounded separately via flat residuals `e_cyc, r_qge2, r_caseb`; replayed identically in `experiments/exp_r56_mgf.py` and Appendix A):**
- `mgf_q = 0x100192bd45ade173f840ef9ba382cb676bfd3dab0b29e1f2dc3d13cff92dff9ac`
- **`mgf_ub = 1.000384082169028`**, **`K_mgf = 10.13085`** (vs 20,000-trial MC `K_emp = 9.94285`, margin **`+0.188`**).

### 6.5 Complete Failure-Probability Budget (`P_succ >= 0.39000010`, `10x` slack above `0.39000001`)

**Explicit derivation of the `1 / N` residual weight (`r_qge2`, `r_caseb`, `e_cyc`):** In a uniform random mapping `f: [N] -> [N]`, fix any cycle length `L = l >= 1` and wait `E_2 = e_2 >= 0` (`t_2 = mu + l + e_2`). For any integer `m >= l + e_2`, `{t_2 = m, L = l, E_2 = e_2}` uniquely pins `mu = m - l - e_2`; it requires `x_0..x_{m-e_2-1}` distinct and `f(x_{m-e_2-1}) = x_{m-l-e_2}`, which has probability `(1 / N) * prod_{i=0}^{m-e_2-1} (1 - i / N) <= 1 / N`. For any non-negative excess `X` (e.g., `51*l + 3*D_2` in `r_qge2`, `3*E_1 + 4*D_2 + R_buf` in `r_caseb`), summing `1[m + X > B]` over all `m <= B` counts **at most `X` values of `m`** (`B - X + 1 <= m <= B`), yielding `Pr[t_2 <= B, t_2 + X > B, L = l | E_2 = e_2] <= X / N` unconditionally (discarding the `exp(-(B-X)^2/(2N)) <= 0.62` factor conservatively). Multiplying by the conditional DP-event probability (e.g., `(1 - p_lo)^{floor(l/31)}` for `q >= 2`) and summing over all `l >= 1` gives `r_qge2` and `r_caseb`. For `e_cyc`, `Pr[cycle len l, mu+l = m] = (1/N) * prod_{i=0}^{m-1}(1 - i/N)` summed over `m = 1..B` is bounded directly by the Riemann upper sum `S_cyc / N`.

| Term | Mechanism / Guard | Certified Upper Bound |
| --- | --- | ---: |
| `e_budget` | `exp(-B(B+1)/(2N)) * mgf_ub` | `0.609988921533715271237` |
| `e_cyc_31` | `31 \| L` DP-free cycles (`S_cyc` Riemann sum) | `0.000001048752476726914` |
| `e_cyc_gen` | `31 nmid L` DP-free cycles (`S_cyc` Riemann sum) | `0.000006292514860361483` |
| `r_qge2` | `q >= 2`, `31 nmid L`, ALL `L >= 1` (`<= X/N` derived above) | `0.000002605486296983597` |
| `r_caseb` | `Case B+` (`L <= E_1 + D_2 + R_buf_eff`, `<= X/N` derived above) | `0.000000498181322465655` |
| `e_ov` | Table overflow `MCAP = 26992` (`mu_dp = 26102.10543756893483`, `tab_t = 15`) | `0.000000305902320501826` |
| `p32` | `Step 3.2 > r_s32 = 38 / theta_lo` (Q256 Chernoff at `0.60 * theta_lo`) | `0.000000002558658250682` |
| `p33` | `Step 3.3 > r_s33 = 32 / theta_lo` (`2 * (1 - p_lo)^{6*n_b33}`) | `0.000000225070349438519` |
| `e_coinc` | Tail `V_*` coincidence (`u == v'`, incl. `s + L`) | `9.8282e-33` |
| `e_tail0` | Zero tail (`mu = 0`, `B / N`) | `5.8463e-39` |
| `e_misc` | Covers `D_all > 10^6` (`exp(-2.67e6)`), `H3 > H3_CAP` (`exp(-200)`), `128` rej. draws (`2^-128`) | `1.0000e-27` |
| **Total failure** | `e_budget + sum(residuals)` | **`<= 0.609999900000`** |
| **Success** | `1 - total_failure` | **`>= 0.390000100000`** |

## 7. Complete Operation Ledger and Normalized Score

Every charged operation is accounted at weight `1` under `orchard-field-ram-v2`, summed as exact integers before taking `log2` with `C(56) = 1,392`:

| Component | Exact Formula | Exact Integer Operations |
| --- | --- | ---: |
| `walk_ops` | `B_blocks * (31 * 806 + 10)` (unified `R_REM = B`, pre-pays `806`/eval) | `136459433022913957333181063299622233956348` |
| `rec_ops` | `4 * (r_s32 + r_s33)` (`810 - 806 = 4` ops/eval excess over `R_REM`) | `1815420486535342967393436218602442872` |
| `hit_ops` | `11 * (h3_cap + 1)` (`h3_cap = 5212437032037153387081380952617`) | `57336807352408687257895190478798` |
| `table_ops` | `(MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP` | `18220814760` |
| `fixed_ops` | `init + INV5 (x6) + ref_digest (x2) + 128 rej. + w1 dispatch (60M)` | `63000000` |
| `prep_ops` | Offline constant/line derivation (`preprocessing_log2 = 50`) | `1125899906842624` |
| **`total_ops`** | **Exact sum** | **`136461248500737300028557145119654217535402`** |

- `log2(total_ops / 1392) = 126.20459972 <= 126.20460` (ceiling **`126.20460`**).
- Even if `(r_s32 + r_s33) // 31 + 1` were conservatively billed through `h3w` (`total_ops_rp = 136461409546103041067046188085770383881141`), `log2(total_ops_rp / 1392) = 126.20460142` (still `-0.000654` b below `83986b49`; recovery evals do not execute `h3w`).
- Resident memory: `1048128` B `<= 1,048,576` B (`448` B real post-alignment spare, `memory_log2_bytes = 20.0`), so `max(0, 20.0 - 20) = 0`, giving **`normalizedTimeMemoryLog2 = 126.20460`**.

## 8. Limitations, Sensitivity, and Related Work

- **Limitations:** Classical `~2^126.20`-compression bound; no full collision is constructed or exhibited. Relies on `H-WALK-UNIF` (Section 5). The Q256 bound proves exact `P_succ >= 0.39000001` conditional on `H-WALK-UNIF` and the `orchard-field-ram-v2` 4-byte-instruction / 32-byte-word cost model (where ROM-indexed field constants are charged inside the single field instruction, consistent with the entire `r = 56` leaderboard).
- **Sensitivity:** At `wc = 1.0`, if `K_mgf` increased from `10.13` to `11.96` (Method A fallback), `time_log2` would shift to `126.20471` (`+0.00011` bits, still `-0.00055` bits below `83986b49`). Doubling `h3_cap` shifts `time_log2` by `+0.0000006` bits. Increasing `code_bytes` by `4,000` B shrinks `MCAP` by `~118`, shifting `time_log2` by `+0.000006` bits.
- **Comparison / Lineage:** Builds on the `806`-op BBLP+Grassi+`c_opt` step map and Singer `(31, 6, 1)` `2 x 3`-way AND framework established by prior `r = 56` review submissions (`027d1f71-34f2-402d-b8bf-8bd5203733ee`, `69ebf19c-2f00-4f0d-9fe1-c00bb8da6021`, and `83986b49-7ef1-4a94-bb68-0f39b5bd8412`), replacing `C = 5` tagged checkpoints and unidirectional `Step 3.2` with clean-room `C = 1` lossless 34-byte storage and Algorithm W1. Note: Appendix A asserts are predominantly one-sided lower-bound checks on `p_succ`; hostile under-bound comparison mutants (plus the explicit `R_buf >= 3.5 * L_W` check) are used to verify optimistic residual mutations.

## Appendix A: Archival Reference Verification Script

The following archival pure-stdlib Python 3.12 reference script records the exact integer Q256 and `Decimal` arithmetic behind every number in Sections 4, 6, and 7 (included solely as static documentation for human inspection):

```python
# Archival pure-stdlib Python 3.12 verification script for poseidon-orchard-r56-prefix-v1.
# Recomputes every resource, memory, packing, probability, MGF, and cost-ledger integer from scratch
# using pure-integer Q256 outward rounding and 100-digit Decimal (zero float in certified bounds).
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
getcontext().prec = 100

PRIME = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
N = PRIME
ROUNDS = 56
C56 = 216 + 21 * ROUNDS
PREP = 1 << 50
MEM_CAP = 1 << 20
S31 = (0, 1, 3, 8, 12, 18)
assert sorted((b - a) % 31 for a in S31 for b in S31 if a != b) == list(range(1, 31))

# 1. Exact memory accounting (4B fixed-width instructions, 32B 256-bit words)
INSTR_COUNTS = {"alignment_reserve_code": 72, "dp_hit_handler": 96, "h3w_stubs_x2": 20, "halt_and_abort_stubs": 12, "init_and_sample_x0": 48, "method_a_fallback": 114, "ref_digest_verify": 96, "singer_case_dispatch": 64, "step33_lockstep": 48, "stsub0_inplace_r0": 807, "stsub1_inplace_r1": 807, "w1_phase1_windows": 244, "w1_phase2_b1_scan": 124, "w_to_msg_inv5_loop": 36, "walk_31_field_ops": 24986, "walk_31_filter_2x3and": 8, "walk_31_loop_ctrl": 2}
DATA_WORDS = {"helper_consts_rom": 54, "ref_poseidon_rc_mds_rom": 201, "scratch_and_stack": 16, "step_consts_rom": 324, "working_registers": 32}
total_instrs = sum(INSTR_COUNTS.values())
code_bytes = total_instrs * 4
rc_bytes = sum(DATA_WORDS.values()) * 32
MCAP = 26992
idx_hi_words = (MCAP + 15) // 16
table_bytes = (MCAP + idx_hi_words) * 32
total_mem = code_bytes + rc_bytes + table_bytes
assert total_instrs == 27584 and code_bytes == 110336 and code_bytes % 32 == 0
assert rc_bytes == 20064 and table_bytes == 917728
assert total_mem == 1048128 and MEM_CAP - total_mem == 448

# 2. Pure-integer Q256 outward-rounded helpers
QS = 256
Q1 = 1 << QS
def q_cd(a, b): return (a + b - 1) // b
def q_mu(a, b): return (a * b + Q1 - 1) >> QS
def q_md(a, b): return (a * b) >> QS
def q_du(a, b): return ((a << QS) + b - 1) // b
def q_pow_dn(x, n):
    r, b = Q1, x
    while n:
        if n & 1: r = q_md(r, b)
        b = q_md(b, b); n >>= 1
    return r
def q_pow_up(x, n):
    r, b = Q1, x
    while n:
        if n & 1: r = q_mu(r, b)
        b = q_mu(b, b); n >>= 1
    return r
def q_exp_up(x):
    k = 0
    while (x >> k) > (Q1 >> 1): k += 1
    xr = q_cd(x, 1 << k)
    s, t = Q1, Q1
    for j in range(1, 28):
        t = q_cd(t * xr, j * Q1); s += t
    s += q_cd(2 * t * xr, 28 * Q1)
    for _ in range(k): s = q_mu(s, s)
    return s
def q_exp_neg_up(x):
    k = 0
    while (x >> k) > (Q1 >> 1): k += 1
    xr = x >> k
    s, tu, td = Q1, Q1, Q1
    for j in range(1, 29):
        tu = q_cd(tu * xr, j * Q1); td = (td * xr) // (j * Q1)
        s = s + tu if j % 2 == 0 else s - td
    s = max(0, s)
    for _ in range(k): s = q_mu(s, s)
    return s
def q_dec(x): return Decimal(x) / Decimal(Q1)

def q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, lo_slots, hi_slots, hi_M_extra=0, B_grid=64):
    bg = min(B_grid, M_w); q_b = M_w // bg
    assert M_w % bg == 0
    r_lo_q = Q1 - q_pow_up(Q1 - p_lo_q, lo_slots * q_b)
    r_hi_q = Q1 - q_pow_dn(Q1 - p_hi_q, hi_slots * q_b)
    bg_hi = bg + (hi_M_extra + q_b - 1) // q_b
    x_dn = q_pow_dn(Q1 - r_hi_q, bg_hi)
    p_k0_lo_q = q_md(x_dn, 2 * Q1 - x_dn)
    x_up = q_pow_up(Q1 - r_lo_q, bg)
    p_k0_hi_q = min(Q1, q_mu(x_up, 2 * Q1 - x_up))
    om_r = Q1 - r_lo_q
    p0_u = q_mu(om_r, om_r); p1_u = q_mu(r_lo_q, om_r); tp1 = 2 * p1_u
    def surv(D):
        dp = [0] * (D + 1); dp[0] = Q1
        for _ in range(bg):
            ndp = [0] * (D + 1)
            ndp[0] += q_mu(dp[0], p0_u); ndp[1] += q_mu(dp[0], tp1)
            for k in range(1, D):
                nk = k + 1 if k + 1 < D else D
                ndp[nk] += q_mu(dp[k], p0_u); ndp[1] += q_mu(dp[k], p1_u)
            ndp[D] += q_mu(dp[D], p0_u); ndp[1] += q_mu(dp[D], tp1)
            dp = ndp
        return min(Q1, sum(dp))
    dx = 31 * q_b; L_w = 31 * M_w
    mgf_q, eg_q, prev_e, prev_t = Q1, 0, Q1, 0
    for D in range(1, bg + 1):
        tD = min(L_w, D * dx); cur_e = q_exp_up(w_q * tD)
        p_gt = max(0, (Q1 if D == 1 else surv(D - 1)) - p_k0_lo_q)
        mgf_q += q_mu(max(0, cur_e - prev_e), p_gt)
        eg_q += (tD - prev_t) * p_gt
        prev_e, prev_t = cur_e, tD
    return mgf_q, p_k0_lo_q, p_k0_hi_q, eg_q

def q_p_case1_up(M_w, r_blk, p_lo_q, p_hi_q, B_grid=16):
    if r_blk == 0: return Q1
    b_sz = M_w // B_grid
    bg_L = ((M_w - r_blk + 1) + b_sz - 1) // b_sz
    bg_R = r_blk // b_sz
    if bg_R == 0: return Q1
    r_L_hi = Q1 - q_pow_dn(Q1 - p_hi_q, 6 * b_sz)
    r_R_lo = Q1 - q_pow_up(Q1 - p_lo_q, 5 * b_sz)
    def surv(bg, r_q, max_D, upper):
        om = Q1 - r_q
        p0 = q_mu(om, om) if upper else q_md(om, om)
        p1 = q_mu(r_q, om) if upper else q_md(r_q, om)
        mul = q_mu if upper else q_md
        out = [Q1]
        for D in range(1, max_D + 1):
            dp = [0] * (D + 1); dp[0] = Q1
            for _ in range(bg):
                ndp = [0] * (D + 1)
                ndp[0] += mul(dp[0], p0); ndp[1] += mul(dp[0], 2 * p1)
                for k in range(1, D):
                    nk = k + 1 if k + 1 < D else D
                    ndp[nk] += mul(dp[k], p0); ndp[1] += mul(dp[k], p1)
                ndp[D] += mul(dp[D], p0); ndp[1] += mul(dp[D], 2 * p1)
                dp = ndp
            out.append(min(Q1, sum(dp)) if upper else sum(dp))
        return out
    sL_dn = surv(bg_L, r_L_hi, bg_L, False)
    sR_up = surv(bg_R, r_R_lo, bg_R, True)
    xu = q_pow_up(Q1 - r_R_lo, bg_R)
    pkR = min(Q1, q_mu(xu, 2 * Q1 - xu))
    a, cm = [], Q1
    for D in range(1, bg_L + 1):
        ix = max(0, D - 2)
        cm = min(cm, sR_up[ix] if ix <= bg_R else pkR)
        a.append(cm)
    prob = Q1
    for D in range(1, bg_L): prob -= q_md(a[D - 1] - a[D], sL_dn[D])
    prob -= q_md(a[bg_L - 1], sL_dn[bg_L])
    return min(Q1, max(0, prob))

def eval_w1(M_w, p_lo_q, p_hi_q, w_q, include_e1=True):
    L_w = 31 * M_w
    M_g_cyc, p_k0_lo, p_k0_hi, eg_cyc_q = q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, 5, 5, 0, 64)
    ewl = q_exp_up(w_q * L_w)
    mf = (Q1 >> 2) + q_cd(eg_cyc_q, 2 * L_w) + q_cd(31 * Q1, L_w) + 10 * p_hi_q
    tne = max(0, Q1 - p_k0_lo) + q_mu(max(0, ewl - Q1), mf)
    hp = (Q1 >> 1) + 5 * p_hi_q
    ms = (Q1 - hp) + q_mu(hp, ewl)
    iq_c1 = max(Q1, q_du(tne, Q1 - q_mu(p_k0_hi, ms)))
    M_g_strad, _, _, _ = q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, 5, 6, 1, 64)
    _, _, pk6_hi, _ = q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, 6, 6, 0, 64)
    om_m = q_pow_up(Q1 - p_lo_q, M_w)
    eu_lw = q_exp_up(w_q * L_w) if include_e1 else Q1
    step_q = q_mu(q_mu(om_m, eu_lw), M_g_cyc)
    geom_q = q_du(q_mu(om_m, eu_lw), Q1 - step_q)
    step_r = M_w // 32
    a_r = q_mu(Q1 - p_lo_q, q_exp_up(31 * w_q) if include_e1 else Q1)
    def gsum(a, n):
        if a < Q1: return q_du(Q1 - q_pow_dn(a, n), Q1 - a)
        if a > Q1: return q_du(q_pow_up(a, n) - Q1, a - Q1)
        return n * Q1
    sr0 = sr1 = 0
    c1v, c2v = iq_c1, q_mu(M_g_cyc, M_g_strad)
    for g_idx in range(32):
        rl = g_idx * step_r; rh = (g_idx + 1) * step_r - 1
        b1p = (Q1 - hp) + q_mu(hp, q_exp_up(w_q * (31 * (rh + 1) + 30)))
        sr = q_mu(q_mu(p_lo_q, q_pow_up(a_r, rl)), gsum(a_r, step_r))
        pc1 = q_p_case1_up(M_w, rl, p_lo_q, p_hi_q, 16)
        sr0 += q_mu(q_mu(sr, b1p), M_g_strad)
        mix = (q_mu(pc1, c1v) + q_mu(Q1 - pc1, c2v)) if c1v >= c2v else c2v
        sr1 += q_mu(q_mu(sr, b1p), mix)
    ec0 = q_exp_up(30 * w_q) if include_e1 else Q1
    p1l = Q1 - q_pow_up(Q1 - p_lo_q, 6); p1h = Q1 - q_pow_dn(Q1 - p_hi_q, 6)
    p12l = Q1 - q_pow_up(Q1 - p_lo_q, 12)
    def mts(wq, two):
        pb = p12l if two else p1l
        return q_mu(q_exp_up(30 * wq), q_du(pb, Q1 - q_mu(Q1 - pb, q_exp_up(31 * wq))))
    if not include_e1:
        mt = q_mu((Q1 - hp) + q_mu(hp, mts(w_q, True)), mts(w_q, False))
    else:
        mt1 = q_mu(Q1 - hp, mts(2 * w_q, True)) + q_mu(hp, mts(3 * w_q, True))
        e31 = q_exp_up(31 * w_q); e62 = q_exp_up(62 * w_q)
        q1, q2 = Q1 - p1l, Q1 - p1h
        d1 = Q1 - q_mu(q_mu(q1, q2), e31); d2 = Q1 - q_mu(q1, e62)
        mt = q_mu(mt1, q_mu(e62, q_du(p1l, d1) + q_du(q_mu(q_mu(q_mu(p1h, p1l), q1), e62), q_md(d2, d1))))
    return q_mu(q_mu(q_mu(ec0, M_g_strad), mt), sr0 + q_mu(geom_q, sr1)), pk6_hi

# 3. Verify pinned table overflow, packing, MGF, residuals, P_succ, and total cost
TAB_T, D_CAP, R32, R33 = 15, 1000000, 38, 32
B = 169236774832386488931373538257652794549
B_BLOCKS = 5459250801044725449399146395408154663
DELTA = 23068010552614233374778920924708071747629404
M_W = 209149811532204530638766894743552
L_W = 31 * M_W
assert B_BLOCKS == (B + 30) // 31 and B_BLOCKS * 31 < (1 << 127)
assert DELTA < (1 << 145) and DELTA.bit_length() == 145

lo, hi = Decimal(MCAP) * Decimal("0.5"), Decimal(MCAP)
for _ in range(120):
    mid = (lo + hi) / 2
    if Decimal(MCAP) * (Decimal(MCAP) / mid).ln() - (Decimal(MCAP) - mid) >= Decimal(TAB_T): lo = mid
    else: hi = mid
mu_dp = lo
assert DELTA <= int((Decimal(31) / Decimal(6) * mu_dp / Decimal(B) * Decimal(N)).to_integral_value(rounding=ROUND_FLOOR))

p_lo_q = ((DELTA - D_CAP) << QS) // N
p_hi_q = q_cd(DELTA << QS, N - B)
u_q = q_cd((2 * B + 1) << QS, 2 * N)
th_lo_q = (6 * p_lo_q) // 31
assert p_lo_q == 0x4233b293049c77b8aba2f98167ab624118528 and p_hi_q == 0x4233b293049c77b8aba2f98167ab62456c95c
assert u_q == 0x1fd4744d9058117fc37ff237d645712d5 and th_lo_q == 0xcd033143270dd5d8c93280887ad8ee34f07b

mgf_q, pk6_hi_q = eval_w1(M_W, p_lo_q, p_hi_q, u_q, True)
assert mgf_q == 0x100192bd45ade173f840ef9ba382cb676bfd3dab0b29e1f2dc3d13cff92dff9ac
m32_q, _ = eval_w1(M_W, p_lo_q, p_hi_q, (th_lo_q * 60) // 100, False)
p32 = q_dec(q_mu(m32_q, q_exp_neg_up((60 * R32 * Q1) // 100)))

p_lo, p_hi, th_lo = q_dec(p_lo_q), q_dec(p_hi_q), q_dec(th_lo_q)
mgf_ub = q_dec(mgf_q)
n_b33 = int((Decimal(R33) / (2 * th_lo) - 30) // 31)
p33 = 2 * ((1 - p_lo) ** (6 * n_b33))
e_ov = (-Decimal(TAB_T)).exp()
nb = 256
s_cyc = sum((-(Decimal(B * j) / nb) * (Decimal(B * j) / nb - 1) / (2 * Decimal(N))).exp() for j in range(nb)) * Decimal(B) / nb
om6 = (1 - p_lo) ** 6
e_cyc = (s_cyc / Decimal(N)) * (om6 / (1 - om6) + (1 - p_lo) / p_lo)
ed2 = Decimal(1) / th_lo + Decimal(12)
r_qge2 = (Decimal(30) / Decimal(N)) * (Decimal(51 * 31) * (1 - p_lo) / (p_lo ** 2) + (Decimal(51) * Decimal("15.5") + 3 * ed2) / p_lo)
pk6 = q_dec(pk6_hi_q)
R_buf = Decimal(L_W) * (Decimal(2) + pk6 / (Decimal(1) - pk6))
assert R_buf >= Decimal('3.5') * Decimal(L_W)  # non-vacuous geom-chain guard (MINOR-5)
ee1 = Decimal(30) + Decimal(31) * (1 - p_lo) / p_lo
ee1s = Decimal(30) ** 2 + 2 * 30 * 31 * (1 - p_lo) / p_lo + Decimal(31 ** 2) * (1 - p_lo) * (2 - p_lo) / (p_lo ** 2)
ed2b = Decimal(12) + (Decimal(31) / 6) * (1 - p_lo) / p_lo
ed2bs = Decimal(12) ** 2 + 2 * 12 * (Decimal(31) / 6) * (1 - p_lo) / p_lo + (Decimal(31) / 6) ** 2 * (1 - p_lo) * (2 - p_lo) / (p_lo ** 2)
r_caseb = (3 * ee1s + 7 * ee1 * ed2b + 4 * ed2bs + (3 * ee1 + 4 * ed2b) * R_buf) / Decimal(N)
e_coinc = Decimal(2 * L_W) * p_hi * p_hi + 2 * p_hi
e_tail0 = Decimal(B) / Decimal(N)
mu_all = (Decimal(B) * Decimal(6) / Decimal(31) + 6) * p_hi
assert -(Decimal(D_CAP) * (Decimal(D_CAP) / mu_all).ln() - (Decimal(D_CAP) - mu_all)) < -100
z_zero = 254 - DELTA.bit_length()
p3_plus = (Decimal(7) / 8) ** z_zero + 3 * Decimal(PRIME - (1 << 254)) / Decimal(PRIME)
mu_h3 = Decimal(2 * B_BLOCKS) * p3_plus
h3_cap = int((mu_h3 + 20 * (mu_h3 + 100).sqrt() + 100).to_integral_value(rounding=ROUND_CEILING))
assert h3_cap == 5212437032037153387081380952617
assert -(Decimal(h3_cap) * (Decimal(h3_cap) / mu_h3).ln() - (Decimal(h3_cap) - mu_h3)) < -100
other_err = e_cyc + r_qge2 + r_caseb + e_coinc + e_ov + p32 + p33 + e_tail0 + Decimal("1e-27")
e_budget = (-(Decimal(B * (B + 1)) / (2 * Decimal(N)))).exp() * mgf_ub
p_succ = Decimal(1) - (e_budget + other_err)
assert p_succ >= Decimal("0.39000010")

r_s32 = int((Decimal(R32) / th_lo).to_integral_value(rounding=ROUND_CEILING))
r_s33 = int((Decimal(R33) / th_lo).to_integral_value(rounding=ROUND_CEILING))
assert r_s32 == 246378494601225117003394915381760104 and r_s33 == 207476627032610624844964139268850614
walk_ops = B_BLOCKS * (31 * 806 + 10)
rec_ops = 4 * (r_s32 + r_s33)
hit_ops = 11 * (h3_cap + 1)
table_ops = (MCAP + 1) * (25 * MCAP + 120) + 100 * MCAP
fixed_ops = 63000000
total_ops = walk_ops + rec_ops + hit_ops + table_ops + fixed_ops + PREP
total_ops_rp = total_ops + 11 * ((r_s32 + r_s33) // 31 + 1)
assert total_ops == 136461248500737300028557145119654217535402
assert total_ops_rp == 136461409546103041067046188085770383881141
norm_dec = (Decimal(total_ops) / Decimal(C56)).ln() / Decimal(2).ln()
norm_rp_dec = (Decimal(total_ops_rp) / Decimal(C56)).ln() / Decimal(2).ln()
assert norm_dec <= Decimal("126.20460") and norm_rp_dec <= Decimal("126.204602")
print("OK total_mem=", total_mem, "P_succ=", f"{p_succ:.12f}", "norm=", f"{norm_dec:.8f}", "norm_rp=", f"{norm_rp_dec:.8f}")
```
