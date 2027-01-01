# Orchard Poseidon (`r = 53`) Ordinary Collision: `time_log2 = 126.20552` (`memory_log2_bytes = 20.0`, `normalizedTimeMemoryLog2 = 126.20552`)

## 1. Target and Attack Overview

This package targets `poseidon-orchard-r53-prefix-v1` (the 61-round reduced-round prefix of the deployed 64-round `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge over Pallas: full rounds `0..3`, partial rounds `4..56`, and final full rounds `60..63`, canonical 64-byte `(nk, rho)` inputs in `[0, p)^2`, fixed capacity `2^65`, complete canonical lane-0 output) evaluated under `orchard-field-ram-v2` (`C(53) = 216 + 21 * 53 = 1329`) and `hashsmash-orchard-tm-v1` (`1,048,576`-byte resident memory floor).

We analyze a single-trail distinguished-point (DP) rho collision search over the two-round Bariant-Bouvier-Leurent-Perrin bypass line reduced with Grassi et al. sparse partial rounds and one optimal line-scaling factor `c_opt` eliminating one multiplication (`770 = 456 FMUL + 314 FADD` strictly register-register field operations per step, **zero fused ROM-operand ALU opcodes**), scheduled using a **zero-`MOV` shifted prime Singer `(31, 6, 1)` cyclic difference set** `S' = {1, 2, 4, 9, 13, 19} mod 31` with **two 3-way AND filters** (`{1, 2, 4}` and `{9, 13, 19}`), paired with a **deterministic regular-interval checkpoint array** `REG[0..13311]` (`G = 12712299120646976382050567139938137` steps per checkpoint, `K = 13312` exact full-word states) and a **4-per-word packed DP tag table** `TAG[0..14973]` (`MCAP = 59896` entries of `(50-bit tag, 14-bit k)` = `8` bytes/DP, zero cross-word splitting, zero division, zero `IDX_HI` array).

Relative to the live `126.20563` baseline (`42488ea6-c0a4-4ede-87d4-f3e569089fc1`) and the preceding `v6` layout (`n_tagw = 14977`, `MCAP = 59908`, `1048512` B without explicit output retention), this `v7` revision (i) **explicitly bills `OUT_BUF = 128` bytes** (`4` 256-bit retained collision output words produced by the two `OUT` instructions in `s34_verify`) inside the `1,048,576`-byte resident memory budget and asserts `out_b == 128`, `total_b <= 1,048,576`, and `spare_b >= 0` in both `plan_and_cert` and `run_selftest` (resolving the `F-MEM-OUTPUT` omission for the two `OUT` instructions), (ii) **reduces `n_tagw` by `3` words** (`14977 -> 14974`, `MCAP = 59908 -> 59896`), leaving **`32` bytes** unallocated slack **after** `OUT_BUF`, `SP`, and `PC`/`flag`, (iii) retains full composite-opcode primitive expansion via `OP_WEIGHT` (`CALL = 6`, `RET = 5`, `JNZ = 2`, `SHL_R = 2`, `SHR_R = 2`, `OUT = 2`; all other `23` opcodes = `1`), inlined `emit_step(26, 26)` inside `s32_inner`, the coupled `(r_L, r_mu, E_1)` pure-integer `Q256` lattice-count upper bound (`M_E = 256`, `M_R = 32`, `M_U = 32`, `e_bud_A = 0.000200470779`), two-pass streaming assembly (`tracemalloc` heap peak **`504256` bytes `< 1,048,576` B**), exact ROM tally (`183 RC + 9 MDS + 32 literals = 224`), `PREP_OPS = 2^50` structural identity assertions, and exact two-sided `==` Phase-3 marginal primitive checks, and (iv) re-runs the full exact planner, `Q256` certification, self-test, and replay-bound experiments. Net result: **`time_log2 = 126.20552`** (`exact = 126.205511417387543`, **`-0.00011` bits** vs live `126.20563`, **`1048544 <= 1,048,576` B** incl. `OUT_BUF = 128` B).

**`v8` audit-closure update (same algorithm, same `time_log2 = 126.20552` as `v7`):** (i) Section 3.0 explicitly distinguishes the **native `orchard-field-ram-v2` program** (matching `C(53) = 1329` with `0` fetch/decode ops and `code_b = 124128` B billed inside `1,048,576` B) from the Python verification simulator (`dec_ins[pc]` in `run_vm()`), and includes an exact alternative-model sensitivity table (`+ceil(23880/8) = +2985` loads per `walk_31` -> `126.37543` b); (ii) Section 5.1 / `cert_prep_ops()` gives an explicit finite primitive-op derivation for preprocessing (`29897373204776` = `2^44.77` <= `PREP_OPS = 2^50`, `37.66x` headroom, asserted); (iii) Section 5.2 / `cert_offline_mem()` gives an explicit finite offline byte budget (`859567` <= `1,048,576` B incl. `104015` B script, separating host CPython RSS, keeping `tracemalloc` secondary); (iv) Section 4.1 gives the complete finite derivation of Term A's coupled `(r_L, r_mu, E_1)` lattice-count bound, Hoeffding/Chernoff `MCAP` tail, and Doob supermartingale `H3_CAP` bound.

**Execution disclosure:** This is a classical ordinary-collision bound at `~2^126.20552` target compressions; no full `r = 53` collision has been executed or found, and `certificates/manifest.json` is intentionally empty. The `baseline_improved = "poseidon-orchard-r53-nominal-v2"` field refers to the nominal `127`-bit security reference.

## 2. Two-Round Bypass Line and `770`-Op Register-Resident Step Map

Round 0 maps `(nk, rho, 2^65)` through `x -> (x + RC[0])^5` and `MDS`. Solving the affine system on lanes 1 and 2 of Round 1 gives a line `(U0 + du*tau, V0 + dv*tau)` on which Round-1 lane 0 is constant and lanes 1 and 2 are linear in `tau`. Writing `W = tau^5`, the state after Round 1 is `stc + W * stw0`. Because `gcd(5, p - 1) = 1`, `W -> (nk, rho)` is an exact bijection on `F_p`.

Pushing diagonal scaling factors across Rounds 2, 3, the `53` sparse Grassi partial rounds, and full Rounds `60..63` fixes one entry per MDS row to `1`. Scaling `W = c_opt * (Wp - shift)` sets constant `o2 = 1` (eliminating one `FMUL`), giving an exact `770`-operation straight-line step map (`456 FMUL + 314 FADD`, `309` distinct nonzero non-unit constants, SHA-256 `e5e6c95e8f72f9bdac1cb180c1e1cb203fe37fd86790c6517788e791efbe4783`). All `309` step constants are derived **online in Phase 0a** from public organizer `RC`/`MDS` and prime-field literals (initial `MEM` is strictly all-zero; zero precomputed step constants or derived scalars reside in `ROM` or initial `MEM`) and loaded into architectural registers `R[32..340]` for Phases 1-3 (zero ROM reads inside `stsub`/`walk_31`/`s32_step`). Multiplied by `OUT`, the step map equals `verifier/poseidon.py:digest(msg, 53)` bit-for-bit on all `Wp in F_p`. In `Phase 3.4`, `w_to_msg` recovers canonical `(nk, rho)` via three binary exponentiations by `INV5` and verifies full `61`-round digest equality using pinned `RC` and dense `MDS` (`orchard-pallas-constants.json` SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).

## 3. Native `orchard-field-ram-v2` Program (32-Bit Fixed Encoding) and Exact Primitive Expansion

The native `orchard-field-ram-v2` program uses `31032` fixed 32-bit instructions (`124128` bytes, zero inline 256-bit immediates) across `29` opcodes: Format R `[op:5 | rd:9 | rs1:9 | rs2:9]` (`16` register-register ops addressing `R[0..511]`) and Format I `[op:5 | rd:9 | imm:18]` (`13` branch/immediate/load ops addressing PCs and ROM indices up to `262,143`). There are **zero** fused ROM-operand ALU or compare opcodes (`FMUL_C`, `FADD_C`, `CMPLT_C` do not exist). **Every composite opcode is explicitly expanded into `orchard-field-ram-v2` primitive operations via `OP_WEIGHT` (zero composite opcodes charged as `1`):**

### 3.0 Native `orchard-field-ram-v2` Execution Model vs. Verification Simulator

This submission specifies a **native `orchard-field-ram-v2` fixed program** (hardwired/stored instruction control, zero self-modifying code, zero runtime bytecode interpretation over data RAM). The authoritative resource contract (`orchard-cost-v2.json`) states verbatim:

> "Classical probabilistic Pallas field RAM with 256-bit words. One selected-round Orchard permutation is one target-compression unit. One field addition, subtraction or multiplication, or one primitive 256-bit word operation, costs 1/C. Inversion and exponentiation are NOT primitive: charge their constituent operations. C = 216 + 21*r for r partial rounds, using three multiplications per x^5 and the dense 3x3 MDS."

Its `primitive_operations` list comprises field add/sub, field mul, 256-bit load/store, 256-bit modular add/sub, bitwise AND/OR/XOR/NOT, shift/rotation, comparison, conditional branch, and uniform random 256-bit word, while `memory_includes` lists `"code"`, `"nonuniform advice"`, `"precomputed data"`, `"messages"`, `"working state"`, `"tables"`, and `"retained randomness"`. In `ORCHARD_ACCOUNTING.md`, the fixed reference denominator `C(r) = 216 + 21*r` is instantiated verbatim as: "At r = 1, C = 237 (156 multiplications plus 81 additions); at r = 2, C = 258 (168 multiplications plus 90 additions)." Thus **`C(r)` charges `0` instruction-fetch, decode, or PC-increment operations** for the reference permutation (`C(53) = 1329`).

Accordingly, PC advance and native instruction dispatch are part of the RAM machine model, **not** data-RAM `256-bit load/store` operations. Fixed 32-bit instruction encoding (`[op:5 | rd:9 | rs1:9 | rs2:9]` or `[op:5 | rd:9 | imm:18]`, zero inline 256-bit immediates, zero fused ROM-operand ALU opcodes) establishes a finite, auditable program representation whose full byte size **`code_b = 4 * 31032 = 124128` bytes** IS explicitly billed inside `memory_includes["code"]` within `1,048,576` B. In Appendix B (`rho_r53.py`) and `experiments/exp_r53_vm.py`, the array lookup `dec_ins[pc]` inside `run_vm()` is **solely a Python verification-simulator artifact** used to check bit-for-bit functional parity, confirm zero fused ROM-operand ALU opcodes, and accumulate native `OP_WEIGHT` primitive counts -- NOT an in-model bytecode interpreter fetching instructions from data RAM.

**Alternative-Model Sensitivity Table (stricter von-Neumann bytecode-interpreter model, distinct from `orchard-field-ram-v2` / `C(r)`):**

| Execution Model | Extra Charged Ops / `walk_31` Block | Total Charged Ops | `time_log2` | Delta vs. Claimed |
| --- | --- | ---: | ---: | ---: |
| `native_orchard_field_ram_v2_claimed` | 0 (matches C(r) denominator) | `130367559543237138143020376678199610315787` | `126.20552` | `+0.000000` b |
| `alt_walk31_8way_fetch_only` | +2985 loads (ceil(23880/8)) | `146662397794648327193007589325104984252427` | `126.37543` | `+0.169914` b |
| `alt_walk31_8way_fetch_plus_2decode` | +2985 loads + 47760 shift/mask | `407379809817227351992802991675590967238667` | `127.84931` | `+1.643790` b |
| `alt_walk31_unpacked_1fetch_per_instr` | +23880 loads (1 per 32-bit instr) | `260726265554526650542918077853442601808907` | `127.20547` | `+0.999951` b |

Notes on sensitivity: `walk_31` contains `23880` fixed 32-bit instructions (`23881` native primitives). Packing eight 32-bit instructions per 256-bit word requires `ceil(23880 / 8) = 2985` extra 256-bit loads per `walk_31` block under a von-Neumann data-RAM interpreter (`126.37543` b, `+0.169914` b). Adding 8-way fetches for `h3w` (`+35740176330768153834333465154449` ops), `dp` (`+5157371288` ops), and Phase 3 (`+40801713065106551570239051556523943022` ops) yields the upper bound **`126.37583` b**. Adding `+2` shift/mask decode ops per instruction yields `127.84931` b (`+1.643790` b); unpacked 1-load-per-instruction yields `127.20547` b (`+0.999951` b). If the same bytecode-fetch overhead were applied symmetrically to the reference permutation `C(53)` in the denominator, the normalized ratio shift would largely cancel. All rows after the first are strictly sensitivity diagnostics under an alternative machine model distinct from `C(53)`.

| VM Opcode(s) | Weight | Primitive Decomposition (`orchard-field-ram-v2`) |
| --- | ---: | --- |
| `FADD`, `FSUB`, `FMUL` | `1` | Canonical Pallas field add/sub/mul (`1` each) |
| `ADD`, `SUB`, `ADDI`, `SUBI` | `1` | 256-bit modular add/sub (`ADDI`/`SUBI` carry 18-bit inline immediate) |
| `AND`, `OR`, `XOR` | `1` | Bitwise logic (`1` each) |
| `SHL`, `SHR` | `1` | Shift by inline immediate count (`1` each) |
| `CMPLT`, `CMPEQ` | `1` | 256-bit comparison setting 1-bit `flag` (`1` each) |
| `JT`, `JF`, `JMP` | `1` | Conditional/unconditional branch (`1` each) |
| `LD_C`, `LD_MEM`, `ST_MEM`, `MOV` | `1` | 256-bit load/store (`MOV rd, rs1` is register copy `ADD rd, rs1, ZERO`) |
| `RAND` | `1` | Independent uniform random 256-bit word |
| `HALT` | `1` | Control halt (conservative; zero arithmetic or memory) |
| `JNZ` | **`2`** | compare `rd != 0` (`1`) + conditional branch (`1`) |
| `SHL_R`, `SHR_R` | **`2`** | Bitwise mask `R[rs2] & 255` (`1`) + shift (`1`) |
| `OUT` | **`2`** | Two 256-bit word output stores (`2`); retains `4` 256-bit words (`OUT_BUF = 128` B) |
| `CALL` | **`6`** | `CMPLT SP, 4` (`1`) + `JF halt` (`1`) + load `pc+1` (`1`) + `ST_MEM SP, ret` (`1`) + `ADDI SP, 1` (`1`) + `JMP im` (`1`) |
| `RET` | **`5`** | `CMPLT 0, SP` (`1`) + `JF halt` (`1`) + `SUBI SP, 1` (`1`) + `LD_MEM tmp, SP` (`1`) + indirect `JMP tmp` (`1`) |

- **Architectural register file (`363` words = `11616` B):** `R[0..31]` working registers, `R[32..340]` the `309` step constants, and `R[341..362]` the `22` scalar registers (`16` hot-loop parameters plus `6` online-derived `w_to_msg` scalars `SHIFT`, `C_OPT`, `DU`, `U0`, `DV`, `V0`).
- **Phase 0 (all-zero boot RAM + online `derive()` + explicit zeroing + canonical `RAND`):** `MEM[0..K+n_tagw+3]` boots strictly **all-zero**. Phase 0a computes the bypass line, Grassi sparse matrices `sp[k]`, `c_opt`, all `309` step constants into `MEM[0..308]`, and `(SHIFT, C_OPT, DU, U0, DV, V0)` in **`1683177` exact weighted primitive ops** (`entry -> p0_load_cs`, billed in `fixed_ops` with `+50,000` margin). Phase 0b loads `R[32..340]`; Phase 0c loads the `16` hot-loop scalars from `ROM` and zeroes all `MEM[0..K+n_tagw+3]`; Phase 0d draws canonical `R0 < p` using `RAND` with a `256`-draw rejection loop (`Pr[all 256 rejected] <= (3/4)^256 < 2^-106`).
- **Phase 1+2 (outer checkpoint loop + zero-`MOV` inner `walk_31` loop):** Outer loop `k = 0..13311` stores `REG[k] = x_{k*G}` (`G = 410074165182160528453244101288327 * 31 = 12712299120646976382050567139938137`). Inner loop executes `g_b = 410074165182160528453244101288327` unrolled `31`-step blocks (`SUBI R13, 1` [`1`] + `JNZ R13, walk_31` [`2`]). Using shifted Singer `(31, 6, 1)` `S' = {1, 2, 4, 9, 13, 19} mod 31`, steps `0, 1, 3` and `8, 12, 18` write straight into `R8, R9, R10` for two register-only 3-way AND filters (`h3w_0`, `h3w_1`), zero `MOV`s. Exact block cost: `31 * 770 + 8 + 2 = 23880` instructions = `31 * 770 + 8 + 3` = **`23881` primitive ops**.
- **3-way AND hit handlers (`h3w_0`, `h3w_1`):** Exact `22` instructions each, containing `3` `CALL dp_hit` (`+15` expanded primitives) = **`37` primitive ops each**, capped globally at `H3_CAP = 11913392110256051278111155051482` = `2 * mu_h3 + 10000` with `100%` slack (`p_3^{+,cond} <= (7/8)^108 + 3*(3*B + p - 2^254)/p = 5.455942e-07`).
- **DP table (`dp_hit`, `dp_scan_w`, `dp_insert`):** Explicit entry counter `R14` and `(word_ptr, bit_shift)` in `(R15, R16)` with zero division and zero `IDX_HI` array. Each 256-bit word of `TAG[0..14973]` packs `4` 64-bit entries `(tag [50b] << 14) | k [14b]`. Weighted costs: `46` primitive ops per scanned word (including `JNZ=2`, `SHR_R=2`), `28` fixed primitive ops per hit (including `SHL_R=2`, `RET=5`).
- **Phase 3 (unified `R_REM = B` budget, inlined `s32_step`):** Initializes `R_REM = B - (blk + 1) * 31 <= B - t_2 - 1` and guards/decrements `R_REM` before every step evaluation in Steps 3.1-3.3 (`<= B` total evaluations strictly enforced by the fixed program): Step 3.1 (`<= G` calls to `stsub`, `21` non-step primitives/iter incl. `CALL=6, RET=5, JNZ=2`), Step 3.2 (downward scan `k = k_u..0` capped at `R32_CAP = 30`, **`s32_inner` inlines `emit_step(26, 26)` directly with zero `CALL`/`RET`/`MOV`**, `7` non-step primitives/iter, `14` primitives/probe incl. `JNZ=2`), Step 3.3 (`<= G` lockstep iters, `2` `stsub` calls each, `36` non-step primitives/iter incl. `2*(CALL=6+RET=5)+JNZ=2`), Step 3.4 (`w_to_msg` x2 + `ref_digest` x2 + `OUT` x2 [`4` prims, storing `4` 256-bit words into resident `OUT_BUF = 128` B] + `HALT:0` [`1`]).

## 4. Complete Pure-Integer `Q256` Probability Proof

Every inequality below is certified in exact pure-integer `Q256` (`Q = 2^256`) outward-rounded arithmetic in Appendix B (`plan_and_cert`), with `M_E = 256`, `M_R = 32`, and `M_U = 32` in Term A. Let `f: F_p -> F_p` be a uniformly random function (premise `H-WALK-UNIF`), and let `T = mu + L` be the first repeat time (`x_0, ..., x_{T-1}` distinct, `x_T = x_mu`). Conditional on `(mu, L)`, the `T` values `(x_0, ..., x_{T-1})` are distinct uniform draws from `F_p`, so DP indicators `1[x_i < DELTA]` are hypergeometric without replacement (negatively associated) with marginal `theta = DELTA / p`.

1. **Cycle coverage (`E_cyc <= 0.000003817162`, `E_rcap <= 0.000000002062`):** Because `S'` is a `(31, 6, 1)` cyclic difference set and `31` is prime, every `L` with `31 \nmid L` has a unique ordered pair `(s_1, s_2) in S' x S'` with `s_2 - s_1 == L (mod 31)` and `gcd(L, 31) = 1`. Across `min(q, 31)` laps, every cycle vertex hits `(s_1, s_2)` on consecutive laps at pairwise distinct positions: if `31 * L >= E_cap`, `Pr[E_1 > E_cap] <= (1 - theta)^(floor(E_cap/31))`; if `31 * L < E_cap`, `Pr[all L vertices non-DP] <= (1 - theta)^L`, and summing `Pr[L = l, T <= B] <= B / p` gives `<= B / DELTA`. For `31 | L` (`L = 31*m`), all `k = 6` offsets repeat on lap 1: if `6 * L >= E_cap`, lap 1 inspects at least `6 * floor(L / 31) >= floor(E_cap / 31) - 6` distinct cycle vertices, yielding `Pr[E_1 > E_cap] <= (1 - theta)^(floor(E_cap/31) - 6) = e_rcap`; if `6 * L < E_cap`, summing `Pr[L = 31*m, T <= B] * (1 - theta)^(6*m) <= B / (p * (1 - (1 - theta)^6))` gives `e_c2`. Thus `e_cyc = e_c1 + e_c2` covers all short cycles including `L = 1..30`.
2. **Table overflow (`E_ov <= 0.000000106879`):** Every DP inserted into `TAG` is a **distinct** vertex: the first time a vertex in `S'` is observed to be `< DELTA` it is inserted into `TAG`, and any subsequent revisit to that same vertex at a step in `S'` triggers a tag match and immediately halts Phase 2 before any insertion. Therefore, even after `T`, total insertions up to `min(B, t_2)` sample DP indicators from at most `min(T, n_S) <= n_S = B_blocks * 6` distinct vertices without replacement from `F_p`. By Hoeffding's (1963) theorem on sampling without replacement, `Pr[D > MCAP] <= Pr[Binomial(n_S, theta) > MCAP] <= e_ov`.
3. **Tag collision (`E_tag <= 0.000001593158`):** Conditioned on `E_ov^c` (`<= MCAP` distinct stored DPs, so the `(MCAP+1)`-th DP event is excluded), each stored DP is uniform in `[0, DELTA)` and any distinct pair collides in the low `50` bits with probability at most `ceil(DELTA / 2^50) / DELTA`. Union bound over `C(MCAP, 2)` pairs gives `e_tag`.
4. **Budget overflow (`surv_B <= 0.609792686576`, `e_bud_A <= 0.000200470779`, `e_bud_B <= 0.000001194349`):** Write `t_2 = T + E_1` (`E_1 >= 0`).
   - **(A) Coupled `(r_L, r_mu, E_1)` lattice-count upper bound for `L > E_cap` (`q = 1`, `L_rec = L`, `t_1 = mu + E_1`, `mu >= 1`):** Put `r_L = L mod G in [0, G)`, `r_mu = (mu - 1) mod G in [0, G)`, and `E_1 = q_e * G + r_e` (`0 <= r_e < G`). Because `t_1 = (k_stop + q_e) * G + (r_mu + r_e + 1)` where `k_stop = floor((mu - 1)/G)` is the exact stopping checkpoint of `s32_outer` (for `k > k_stop`, `k*G >= mu` gives `x_{k*G} == x_{k*G+L}`; at `k = k_stop`, `k*G < mu` gives `x_{k*G} != x_{k*G+L}`), all three Phase-3 step counts are deterministic functions of `(r_L, r_mu, E_1)`: `S_31 = t_1 mod G = (r_mu + r_e + 1) mod G`, probe count `n_p = k_u - k_stop + 1 = q_e + 1 + 1[r_mu + r_e + 1 >= G]` (`S_32 = n_p * r_L`), and lockstep count `2 * S_33 = 2 * (r_mu + 1)` (since `s33_loop` exits on `t = mu - 1`, taking `(mu - 1) - k_stop*G + 1 = r_mu + 1` iterations of `2` `stsub` calls each). Together with the `<= 31` block-tail steps (`R_REM >= B - t_2 - 31`), total required budget excess is `X = E_1 + S_31 + n_p * r_L + 2 * (r_mu + 1) + 31`. Partition `E_1 in [0, E_cap)` into `M_E = 256` block slices `[m_0 * 31, m_nxt * 31)` (split at multiples of `G` so `q_e` is constant within each regular slice), `r_L` into `M_R = 32` intervals `[r_lo, r_hi)`, and `r_mu` into `M_U = 32` intervals `[u_lo, u_hi)`. On each slice:
     - For `31 \nmid L` (`L > E_cap`), the candidate lap-1 steps `i_0 < i_1 < ...` occur at exact stride `31` and map to distinct cycle vertices from `[mu, T)` drawn without replacement from `F_p`, so `Pr[first m non-DP, m-th DP | T, L] = prod_{r=0}^{m-1} (p - DELTA - r)/(p - r) * DELTA/(p - m) <= (1 - theta)^m * DELTA/(p - e_steps_v)`. Summing `m in [m_0, m_nxt)` yields `p_s_n <= (p/(p - e_steps_v)) * ((1 - theta)^{m_0} - (1 - theta)^{m_nxt})`.
     - For `31 | L` (`L > E_cap`), every block of `31` consecutive steps tests `6` distinct cycle vertices, yielding `p_s_d <= (p/(p - 6*e_steps_v)) * ((1 - theta)^{6*m_0} - (1 - theta)^{6*m_nxt})`. Using `p_s_d <= p_s_n + max(0, p_s_d - p_s_n)`, we charge `p_s_n` across the full triangle (`eb_n = 0.000196066458`) and add only the non-negative excess `max(0, p_s_d - p_s_n)` across pairs with `31 | l` (`<= B * ceil(X_max / 31)` pairs; `eb_d = 0.000004404322`).
     - Lattice-count upper bound `_exact_pair_count(B, G, r_lo, r_hi, u_lo, u_hi, X)` computes an exact integer count of the relaxed set `#{(mu >= 1, l >= 0) : B - X < mu + l <= B, l mod G in [r_lo, r_hi), (mu-1) mod G in [u_lo, u_hi)}` via `s = floor(l/G) + floor((mu-1)/G)` with multiplicity `s + 1` and inclusion-exclusion triangle count `_rect_band_count` (admitting the harmless degenerate `(s_l = 0, r_L = 0)` branch, hence strictly `>=` the true `l >= 1` count with zero undercounts), multiplying by the monotone upper bound `surv(B - x_sl_max) / p >= surv(t - 1) / p`. Summing over all slices gives `e_bud_A = 0.000200470779`.
   - **(B) Short cycles `L <= E_cap` (`q >= 1`):** `Pr[a < T <= b, L <= E_cap] <= (b - a) * E_cap / p` and deterministic `X <= 2*E_1 + 5*G + 31` give `e_bud_B = 0.000001194349`.
   - **(C) Survival past `B`:** `surv_B = exp(-B(B+1)/(2p)) <= 0.609792686576`.
5. **3-way AND cap & miscellaneous (`E_misc <= 0.000000000001`):** Split `H3_CAP = 2 * mu_h3 + 10000` cleanly into pre-`T` and post-`T` hits. For any triple `i` drawn before `T` (conditional on all prior triples revealing `<= 3*B` distinct elements of `F_p`), the total variation distance of `(u, v, w)` from 3 i.i.d. uniform draws on `[0, 2^254)` is at most `3*(3*B + p - 2^254)/p`, so `Pr[hit_i | F_{i-1}] <= (7/8)^108 + 3*(3*B + p - 2^254)/p = p_3^{+,cond}` regardless of within-block dependence between `{1,2,4}` and `{9,13,19}`. By martingale domination, pre-`T` hits are dominated by `Binomial(2*B_blocks, p_3^{+,cond})`, exceeding `1.5 * mu_h3` with probability `<= exp(-256)`. For post-`T` hits in `[T, min(B, T + E_cap)]` (including `L = 1, x_mu in [DELTA, 2^146)` and the boundary block straddling `T`), first exclude `L <= 10^9` via `e_short_h3 <= 10^9 * B / p < 2^-97`. For `L > 10^9`, there are at most `q_lap_max = floor(E_cap / 10^9) + 2` laps, and `L > 10^9 > 19` guarantees no intra-triple wrap-around within any lap; within each single lap all cycle vertices are distinct, so the same martingale bound plus a `t = 1` Chernoff (`exp(mu_r*(e - 41) - 500) <= exp(-500)`) bounds per-lap hits by `40*mu_r + 500`. Summing over all laps stays below `0.5 * mu_h3` (asserted in code), with union-bound failure `<= q_lap_max * exp(-256)`. Adding `RAND` 256-draw rejection `(3/4)^256` and `mu == 0` (`B/p`) yields `e_misc`.

**Certified `Q256` probability sum:** `P_succ >= 0.390000129039326 > 0.39` (claimed `success_probability = 0.39`, margin `+0.00000013`).


### 4.1 Complete Finite Derivation of Term A, Chernoff/Hoeffding Caps, and Martingale `H3_CAP` Tail

Every inequality below corresponds line-for-line to `plan_and_cert()` in Appendix B (`rho_r53.py`), with outward integer rounding (`ceil` for upper bounds, `floor` for lower bounds) in fixed-point `Q = 2^256` arithmetic.

1. **Term A conditional waiting-time law (`L > E_cap`, `e_steps_v = ceil(20*P/DELTA)`):** Conditional on `(mu, L)` with `mu >= 1`, `L >= 1`, and `T = mu + L <= B`, the first `T` values `(x_0, ..., x_{T-1})` are distinct uniform draws from `F_p` (under `H-WALK-UNIF`). Because `(mu, L)` depends only on the equality pattern while DP membership `x < DELTA` depends only on values, the `L` distinct cycle values remain uniform without replacement given `(mu, L)`. Let `S(m) = prod_{i=0}^{m-1} (1 - DELTA/(P - i))`. Since `1 - DELTA/(P-i) <= 1 - DELTA/P = 1 - theta` and for `m < e_steps_v`, `DELTA/(P-m) <= theta * P/(P - e_steps_v)`, telescoping over `m in [m_0, m_nxt)` yields:
   - **Non-multiple case (`31` does not divide `L`):** By the Singer `(31, 6, 1)` difference-set property (`lambda = 1`), for each `d = L mod 31 != 0` there is a unique ordered pair `(s_1, s_2) in S' x S'` with `s_2 - s_1 = d (mod 31)`, giving **1** valid `(t_1, t_1 + L)` test per `31`-step block. Hence `Pr[m_1 in [m_0, m_nxt) | mu, L] <= ((1 - theta)^{m_0} - (1 - theta)^{m_nxt}) * P/(P - e_steps_v) <= p_s_n / Q` (with `p_ub0 = _pow_ub_q(one_m_th, m_0)` and `p_lb1 = _pow_lb_q(one_m_th_lb, m_nxt)`).
   - **Multiple case (`31 | L`):** Every `s in S'` satisfies `(s + L) mod 31 = s`, giving `K_DS = 6` tests per block. Replacing `m_0, m_nxt, e_steps_v` with `K_DS*m_0, K_DS*m_nxt, K_DS*e_steps_v` yields `p_s_d / Q`.
   - **Exact split inequality:** `p_{non} N_{non} + p_{div} N_{div} <= p_s_n (N_{non} + N_{div}) + max(0, p_s_d - p_s_n) N_{div}`. Here `N_{non} + N_{div}` sums over all `(mu, L)` in the slice region, and `N_{div}` counts `(T, L)` with `T in (B - x_sl_max, B]` (`x_sl_max` values) and `L in [1, T-1]` divisible by `31` (`<= floor((B-1)/31)` values), so `N_{div} <= x_sl_max * floor((B-1)/31) <= B * ceil(x_sl_max / 31)`.

2. **Exact coupled Phase-3 slack `X(mu, L, E_1)` and lattice count:** Write `u = mu - 1 = q_mu*G + r_mu` (`r_mu in [0, G)`), `L = q_L*G + r_L` (`r_L in [0, G)`), and `E_1 = q_e*G + r_e` (`r_e in [0, G)`). For `t_1 = mu + e_1` (`e_1 <= E_1`), block `t_2 = t_1 + L` leaves `R_REM = B - (floor(t_2/31) + 1)*31 >= B - T - E_1 - V_DS`. Phase 3 consumes: Step 3.1 `S_31 = t_1 mod G = (r_mu + r_e + 1) mod G`, Step 3.2 `n_p = floor(t_1/G) - q_mu + 1 = q_e + 1 + 1[r_mu + r_e + 1 >= G]` probes of `r_L` steps each (`S_32 = n_p * r_L`), and Step 3.3 `r_mu + 1` lockstep iterations (`2*S_33 = 2*(r_mu + 1)`). Thus `X <= E_1 + S_31 + n_p*r_L + 2*(r_mu + 1) + V_DS`. On each `(M_E=256, M_R=32, M_U=32)` cell `[e_lo, e_hi] x [u_lo, u_hi) x [r_lo, r_hi)` (split at multiples of `G` so `q_e` is constant whenever `q_e == q_e_hi`):
   - If `max_s = (u_hi - 1) + re_hi + 1 < G`: no wrap (`n_p = q_e + 1`, `S_31 <= max_s`, `2*(r_mu + 1) <= 2*u_hi`).
   - If `min_s = u_lo + re_lo + 1 >= G`: wrap always occurs (`n_p = q_e + 2`, `S_31 <= max_s - G`, `2*(r_mu + 1) <= 2*u_hi`).
   - If `min_s < G <= max_s`: partition into no-wrap (`r_mu <= u_c1 = min(u_hi - 1, G - 2 - re_lo)`, bound `x1 = e_hi + min(u_c1 + re_hi + 1, G - 1) + 2*(u_c1 + 1) + V_DS`) and wrap (`x2 = e_hi + (max_s - G) + 2*u_hi + V_DS`), taking `base_x = max(x1, x2)` and `n_p = q_e + 2`.
   - For `s = q_u + q_L >= 0`, exactly `s + 1` nonnegative pairs `(q_u, q_L)` sum to `s`, and `u + L in [B - X, B - 1]` restricts `r_mu + r_L` to `[B - X - s*G, B - 1 - s*G]`, counted exactly by `_rect_band_count` inclusion-exclusion of triangular sums `_f(n) = n(n+1)/2`. Each realized `(mu, L)` has probability `<= (1/P) * exp(-T(T-1)/(2P))`; because `T >= B - x_sl_max + 1` implies `T - 1 >= B - x_sl_max >= B - min(X_gmax, (k+1)*sb_step)`, the lookup `sb_sl = sb_tab[min(128, x_sl_max // sb_step)]` upper-bounds `exp(-T(T-1)/(2P))` monotonically.

3. **Hoeffding/Chernoff `MCAP` overflow (`e_ov`, `alpha_tgt = 16.0`):** At most `n_S = B_blocks * 6` distinct vertices are tested for `x < DELTA` without replacement (marginal `theta = DELTA/P`). By Hoeffding (1963), the MGF of the hypergeometric sum satisfies `E[exp(t*Y)] <= (1 + (e^t - 1)*theta)^{n_S} <= exp(n_S * (e^t - 1) * theta)` for all `t > 0`. Choosing `t = t_num / 2^64` near `min(8.0, ln((MCAP+1)/(n_S*theta)))`, Markov's inequality yields `Pr[Y >= MCAP + 1] <= exp(-(t*(MCAP+1) - n_S*(e^t - 1)*theta))`, computed strictly outward via `_exp_pos_ub` and `_exp_neg_ub`.

4. **Martingale total-variation bound for `H3_CAP` (`e_h3_pre`, `e_h3_post`):** Each 3-way AND filter tests `(a & b & c) < 2^{146}`, requiring all `b_top = 254 - 146 = 108` top bits to vanish (probability `(7/8)^{108}` for three independent uniform 254-bit words). Conditioning on any prior history `F_{i-1}` containing `<= B` seen elements in `F_p` (and `P - 2^254` field elements `>= 2^254`), sequential coupling bounds the total-variation shift of a 3-tuple by `<= sum_{j=0}^2 (B + j + P - 2^254)/P <= 3*(3*B + P - 2^254)/P`, giving `Pr[I_i = 1 | F_{i-1}] <= p_3^+ = (7/8)^{108} + 3*(3*B + P - 2^254)/P = p3_num/p3_den`. For any `t > 0`, `M_k = exp(t*sum_{i=1}^k I_i - k*(e^t - 1)*p_3^+)` is a positive supermartingale (`1 + (e^t - 1)*p <= exp((e^t - 1)*p)`), so:
   - **Pre-`T` hits (`<= 2*B_blocks` triples):** Dominated by `Bin(2*B_blocks, p_3^+)`, bounded at `floor(1.5*mu_h3) + 1` by `_binomial_chernoff_ub` (`e_h3_pre`).
   - **Post-`T` hits (`[T, min(B, T + E_cap)]`, `L > 10^9`):** Phase 1+2 stops at `t_2 <= T + E_cap` (Phase 3 never invokes `h3w_0`/`h3w_1`). For `L <= 10^9`, `e_short_h3 = ceil(10^9 * B / P)` covers the entire event. For `L > 10^9`, at most `q_lap_max = floor(E_cap / 10^9) + 2` laps occur, with distinct vertices inside each lap. Applying `t = 1` supermartingale Chernoff per lap with cap `40*mu_r + 500` gives failure `<= exp((e - 1 - 40)*mu_r - 500) <= exp(-500) < exp(-256)` (`e - 1 < 1.72 < 40`). Union-bounding across `q_lap_max` laps gives `e_h3_post = q_lap_max * exp(-256)` while asserting `post_cap <= mu_h3 // 2`, so `1.5*mu_h3 + 0.5*mu_h3 = 2*mu_h3 < H3_CAP = 2*mu_h3 + 10000`.

5. **Cycle coverage, `R_cap`, and tag collisions:** `e_c1 = ceil(B/DELTA)` sums `Pr[cycle length = L, T <= B] * Pr[no DP on cycle] <= (B/P) * (1 - theta)^L` over `L >= 1`. `e_c2 = ceil(B / (P*(1 - q_k)))` (`q_k >= (1 - theta)^6`) bounds missed `K_DS = 6` Singer positions across laps. `e_rcap = _pow_ub_q(one_m_th, max(1, e_steps_v - K_DS))` bounds `E_1 >= E_cap`. `e_tag = ceil(C(MCAP, 2) * ceil(DELTA / 2^{50}) / DELTA)` union-bounds low-`50`-bit tag collisions since at most `ceil(DELTA / 2^{50})` values in `[0, DELTA)` share a residue.

## 5. Exact Worst-Case Cost and Memory Ledger (`orchard-field-ram-v2`, Composite-Expanded)

| Component | Formula | Exact Primitive Ops |
| --- | --- | ---: |
| Shifted Singer-31 walk base | `B_blocks * 23881` (`31*770+8+3`) | `130364164918576417320852470760719341702144` |
| Capped 3-way AND hit handlers | `37 * (H3_CAP + 1)` (`22i`, `3*CALL=18`) | `440795508079473897290112736904871` |
| Deterministic linear DP scan/insert | `(MCAP + 1) * (46 * n_tagw + 28)` | `41258970304` |
| Phase-3 non-step loop/probe excess | `21*G + 7*R32_CAP*G + 14*R32_CAP + 36*G` | `3394183865212742694007501426363482999` |
| Phase-0 online `derive()` (`1683177+50000`) + load/zero/RAND, outer loop, shifts, `2*w_to_msg`, `2*ref_digest`, `2*OUT` | explicit primitive upper bound | `2412845` |
| Offline derivation & planning (`PREP_OPS`) | `2^50` (`preprocessing_log2 = 39.63`, asserted) | `1125899906842624` |
| **Total worst-case primitive ops** | exact integer sum | **`130367559543237138143020376678199610315787`** |

- **Effective primitive ops per walk step:** `770.37489841` (vs `C(53) = 1329`).
- **Normalized time bound:** `log2(total_ops / 1329) = 126.205511417387543 <= 126.20552` (low-memory 512-bit outward-rounded interval certification in `< 2 KiB`: `[126.20551, 126.20552]`).
- **Preprocessing (`PREP_OPS = 2^50`, structurally asserted):** `total_ops - (walk_ops + h3_ops + dp_ops + rec_ex_ops + fixed_ops) == PREP_OPS == 1,125,899,906,842,624` is asserted both in `plan_and_cert` and in `run_selftest`. Derived explicit finite bound (Section 5.1): `29897373204776` (`2^44.77`, `37.66x` below `2^50`, asserted in `cert_prep_ops` and `run_selftest`).

| Memory Region | Words / Instrs | Bytes |
| --- | ---: | ---: |
| Code (`32`-bit fixed instrs, zero fused ROM ALU, inlined `s32_step`) | `31032` instrs | `124128` |
| Architectural registers `R[0..362]` | `363` words | `11616` |
| ROM constants (`183` `RC` + `9` `MDS` + `32` prime-field/loop/plan literals; zero derived) | `224` words | `7168` |
| Call stack (4) + scratch RAM (4) + `SP` (1) + `PC`/`flag` (64 B) | `9` words + `64 B` | `352` |
| Retained collision output buffer `OUT_BUF` (two `OUT` instructions, `4` 256-bit words) | `4` words | `128` |
| Regular checkpoints `REG[0..13311]` | `13312` words | `425984` |
| Packed 4/word DP tags `TAG[0..14973]` | `14974` words (`59896` DPs) | `479168` |
| **Total resident memory** | spare `32` B | **`1048544 <= 1,048,576`** |

Preprocessing and offline working memory (strictly inside `2^20 = 1,048,576` B = `memory_log2_bytes = 20.0`): `measure_vm_stats` uses a two-pass streaming assembler (`AsmCount` + `AsmStream` encoding 4 bytes/instr directly into a `124128`-byte `bytearray` with immediate per-instruction decode round-trip check, decoding on the fly via `_BufView`, zero instruction-tuple list). Explicit finite offline working state + script budget (`cert_offline_mem`, Section 5.2) is **`859567` bytes `< 1,048,576` B** (separating abstract program state from host CPython interpreter/test-harness RSS). Secondary corroborating Python `tracemalloc` heap peak (covering `_load_rc_mds + derive + measure_vm_stats + plan_and_cert`; excludes interpreter RSS) is **`504256` bytes** (`< 1,048,576` B, asserted at build time on CPython 3.15.2 / darwin-arm64; interpreter- and platform-dependent). Therefore `max(preprocessing_peak_bytes, online_resident_bytes) <= 1,048,576` B (`2^20` B), so `memory_log2_bytes = 20.0` covers both preprocessing working memory and online attack state (`nonuniform_advice_log2_bytes = 0`). On-disk verifier size (`v8`, incl. `cert_prep_ops`/`cert_offline_mem`/`alt_model_sensitivity`): `104015` bytes (`rho_r53.py`).


### 5.1 Explicit Finite `PREP_OPS` Derivation (`cert_prep_ops`)

To avoid relying on an unproved assertion, `cert_prep_ops(S, plan, stats)` in Appendix B (`rho_r53.py`) derives a conservative finite primitive-op upper bound over 256-bit RAM words (assuming **no** native 256x256 integer multiply): `M_WORD(L) = 3200 * L^2`, `D_WORD(L) = 8192 * L^2`, `A_WORD(L) = 4 * L`, `F_POW = 2560` (254-bit square-and-multiply), `EXT_GCD` (Lame `< 390 < 512` steps), `L_MAX = 6` (`1536` bits, asserted `>=` all intermediates, max observed `955` bits), and deterministic `pow(5, (P-1)//2, P) == P - 1` (verified QNR for Pallas).

| Preprocessing Component | Explicit Finite Upper Bound (Prim Ops) | Measured Scope / Cap |
| --- | ---: | --- |
| (a) `_load_rc_mds()` (JSON scan, hex parse, mod-`P` checks) | `1874080` | `RC` + `MDS` + range checks |
| (b) `derive()` (bypass, `53` sparse rounds, all `cands` `_nroot`, `cs_sha`) | `12652966388` | `g <= 4096`, `n_cands = 244` |
| (c) `measure_vm_stats()` (2-pass asm + `_sw` + `64x p0_derive_ops`) | `113697856` | `code_len = 31032`, `p0 = 1683177` |
| (d) `plan_and_cert()` coarse (`<= 40` calls at `128x16x16`) | `3454476805760` | measured `12` calls |
| (d) `plan_and_cert()` fine (`<= 20` calls at `256x32x32`) | `11481283720000` | measured `8` calls, `<= 284` slices |
| (d) `plan_and_cert()` total (incl. `alpha`, `isqrt`, `log2` certs) | `14935914088384` | `s_iters <= 64` |
| (e) Final 2-pass streaming assembly (`AsmCount` + `AsmStream`) | `3975680` | `2 * 31032 * 64 + 224 * 16` |
| Raw sum `(a)+(b)+(c)+(d)+(e)` | `14948686602388` | before safety multiplier |
| **(f) Derived bound (`2x` safety margin)** | **`29897373204776`** | **`2^44.77` raw / `2^34.39` norm** |
| **Conservative cap billed in `total_ops` (`PREP_OPS = 2^50`)** | **`1125899906842624`** | **`37.66x` headroom (asserted)** |

`PREP_OPS = 2^50` remains included inside `total_ops` so `time_log2 = 126.20552` is strictly conservative relative to the derived bound `29897373204776` (`37.66x` margin).

### 5.2 Explicit Finite Offline Memory Budget (`cert_offline_mem`)

`cert_offline_mem(S, plan)` in Appendix B (`rho_r53.py`) bounds every offline algorithmic data structure across Phases 1-4 using `32` B per abstract `orchard-field-ram-v2` 256-bit word plus generous descriptor/dict overhead (`32..96` B/entry), and **explicitly adds the on-disk script size** of `rho_r53.py` (`104015` B). The host CPython interpreter and test-harness runtime RSS are explicitly outside the abstract `orchard-field-ram-v2` program state; `tracemalloc` (`504256` B, CPython 3.15.2 / darwin-arm64) is retained strictly as a secondary corroborating measurement.

| Offline Phase / Item | Byte Bound | Notes |
| --- | ---: | --- |
| Phase 1: `_load_rc_mds()` | `42280` | `2x` JSON strings + parsed `RC`/`MDS` |
| Phase 2: `derive()` peak | `414216` | `sp`/`sps`/`cands`/`cs`/`cm` + `2x step_00` + `cs_sha` |
| Phase 3: `measure_vm_stats()` peak | `755552` | `S=47232`, `lbl=65536`, `rom=14336`, `HC/HR=37568`, `code=125152`, `R=23232`, `M=426112`, `scr=16384` |
| Phase 4: `plan_and_cert()` peak | `116928` | `S` + `sb_tab` + `rs`/`us` + `128x6`-limb `Q256` scalars + `plan` |
| Peak algorithm working state `max(P1..P4)` | `755552` | Phase 3 allocates `13316` words (Phase 0a touches `824`) |
| Standalone generator/assembler script (`rho_r53.py`) | `104015` | on-disk file size (asserted `<= 131,072` B) |
| **Total derived offline budget (`<= 1,048,576` B)** | **`859567`** | **`+189009` B headroom (asserted)** |
| Secondary corroborating `tracemalloc` heap peak | `504256` | Python heap only; excludes interpreter RSS |

## 6. Declared Heuristic and Replay-Bound Experiments

#### Heuristic `H-WALK-UNIF`
The deterministic step map `Wp -> eval(Wp)` induced by `poseidon-orchard-r53-prefix-v1` along the injective two-round bypass line behaves as a uniform random function `f: F_p -> F_p` for birthday rho tail/cycle statistics `(mu, L)`, distinctness survival, DP indicators `1[f(x) < DELTA]` sampled without replacement, low-`50`-bit tag uniformity among DPs, and the `2x3`-way AND filter hit rate `p_3^+ <= 5.455942e-07`. This heuristic is score-critical and unproved for the fixed deterministic permutation at scale `~2^126.20552`. Sensitivity: doubling `p_3^+` shifts `time_log2` by under `+0.000001` bits; a `1%` collision-rate deficit reduces `P_succ` below `0.39` and would require expanding `B` by `~+0.0072` bits.

Two replay-bound `python-message-pairs-v1` experiments are declared in `experiments/manifest.json` (served by one pure-stdlib program `experiments/exp_r53_vm.py`, `62372` B `.py`, `64387` B incl. manifest):
- `trail-w10-exact-walk` (mask `ff0300...`): unmodified `770-op` register-resident step walk over 256 deterministic seeds at 10-bit digest agreement (`256` distinct pairs on local verification seeds).
- `machine-w8-listing-check` (mask `ff0000...`): assembles via streaming `AsmCount`+`AsmStream` and round-trip decodes the full `31032`-instruction native `orchard-field-ram-v2` program (32-bit fixed encoding, zero fused ROM ALU, verified by a Python reference simulator), verifies exact counts (`23880` instrs / `23881` prims; `22` instrs / `37` prims), and runs all 256 w=8 trials end-to-end with expanded `OP_W` (`CALL=6, RET=5, JNZ=2, SHL_R=2, SHR_R=2, OUT=2`): trials `0..7` **100% unhooked** (trial `0` from all-zero `MEM` -> online `derive()` -> load -> zero -> `RAND`), trials `8..255` accelerated only on verified-identical `ev`/`pow_inv5`/`ref_digest` (`15` distinct pairs on local verification seeds; `512/512` combined pairs checked against `verifier/poseidon.py:digest(..., 53)`).

Note on evidence scope: these small-width (`w=8`, `w=10`) replay-bound experiments test algebraic parity, instruction decoding, Phase-0 online derivation, Phase-3 recovery logic, and `OUT` emission at toy widths. They do **not** empirically verify asymptotic randomness of the full-width `r = 53` permutation at scale `~2^126.20552`; `H-WALK-UNIF` remains an explicitly declared, unproved score-critical heuristic.

## Appendix A. Exact Planner Output (`--plan`)

```json
{
  "B": "169226125894052549597857149766856479744",
  "B_blocks": "5458907286904920954769585476350209024",
  "C_ref": 1329,
  "DELTA": "51721804521454686835652050369175986517791014",
  "E_cap": "347005948416573639407099297209937958",
  "G": "12712299120646976382050567139938137",
  "H3_CAP": "11913392110256051278111155051482",
  "K": 13312,
  "MASK_AND": "89202980794122492566142873090593446023921664",
  "MCAP": 59896,
  "M_E": 256,
  "M_R": 32,
  "M_U": 32,
  "R32_CAP": 30,
  "alt_model_sensitivity": {
    "all_blocks_8way_time_log2_upper": "126.37583",
    "dp_extra_8way_ops": "5157371288",
    "fetch_8way_per_walk31": 2985,
    "h3_extra_8way_ops": "35740176330768153834333465154449",
    "p3_extra_8way_ops": "40801713065106551570239051556523943022",
    "rows": [
      {
        "delta_bits": "+0.000000",
        "extra_ops": "0",
        "extra_per_walk31": "0 (matches C(r) denominator)",
        "model": "native_orchard_field_ram_v2_claimed",
        "time_log2": "126.20552",
        "time_log2_exact": "126.205511417387543",
        "total_ops": "130367559543237138143020376678199610315787"
      },
      {
        "delta_bits": "+0.169914",
        "extra_ops": "16294838251411189049987212646905373936640",
        "extra_per_walk31": "+2985 loads (ceil(23880/8))",
        "model": "alt_walk31_8way_fetch_only",
        "time_log2": "126.37543",
        "time_log2_exact": "126.375425532520007",
        "total_ops": "146662397794648327193007589325104984252427"
      },
      {
        "delta_bits": "+1.643790",
        "extra_ops": "277012250273990213849782614997391356922880",
        "extra_per_walk31": "+2985 loads + 47760 shift/mask",
        "model": "alt_walk31_8way_fetch_plus_2decode",
        "time_log2": "127.84931",
        "time_log2_exact": "127.849300981658959",
        "total_ops": "407379809817227351992802991675590967238667"
      },
      {
        "delta_bits": "+0.999951",
        "extra_ops": "130358706011289512399897701175242991493120",
        "extra_per_walk31": "+23880 loads (1 per 32-bit instr)",
        "model": "alt_walk31_unpacked_1fetch_per_instr",
        "time_log2": "127.20547",
        "time_log2_exact": "127.205462428346311",
        "total_ops": "260726265554526650542918077853442601808907"
      }
    ],
    "w31_len": 23880,
    "w31_prim": 23881
  },
  "b_units_1e9": 994621775,
  "ckpt_b": 425984,
  "code_b": 124128,
  "code_len": 31032,
  "const_b": 7168,
  "cs_sha256": "e5e6c95e8f72f9bdac1cb180c1e1cb203fe37fd86790c6517788e791efbe4783",
  "dp_ops": 41258970304,
  "e_bud_A": "0.000200470779",
  "e_bud_A_div_ex": "0.000004404322",
  "e_bud_A_ndiv": "0.000196066458",
  "e_bud_B": "0.000001194349",
  "e_cyc": "0.000003817162",
  "e_misc": "0.000000000001",
  "e_ov": "0.000000106879",
  "e_rcap": "0.000000002062",
  "e_tag": "0.000001593158",
  "eff_ops_per_step": 770.3748984057958,
  "fixed_ops": 2412845,
  "g_b": "410074165182160528453244101288327",
  "h3_ops": "440795508079473897290112736904871",
  "k_bits": 14,
  "mask_bits": 146,
  "n_consts": 309,
  "n_fadd": 314,
  "n_fmul": 456,
  "n_regs": 363,
  "n_tagw": 14974,
  "offline_mem_cert": {
    "algorithm_working_state_b": 755552,
    "cap_bytes": 1048576,
    "headroom_b": 189009,
    "offline_mem_derived_b": 859567,
    "p0_allocated_words": 13316,
    "p0_touched_words": 824,
    "p3_breakdown": {
      "code_buf_b": 125152,
      "hc_hr_b": 37568,
      "lbl_cap_b": 65536,
      "rom_b": 14336,
      "s_retained_b": 47232,
      "scratch_b": 16384,
      "vm_M_raw32_b": 426112,
      "vm_R_b": 23232
    },
    "phases": {
      "p1_load_rc_mds_b": 42280,
      "p2_derive_b": 414216,
      "p3_measure_vm_stats_b": 755552,
      "p4_plan_and_cert_b": 116928
    },
    "scope_note": "Abstract orchard-field-ram-v2 working state (32 B/256-bit word + generous struct/dict caps) plus on-disk rho script bytes; excludes host CPython interpreter/test-harness runtime RSS.",
    "script_bytes": 104015
  },
  "offline_plan_peak_bytes": 504256,
  "out_b": 128,
  "p3_plus_dec": "5.455942e-07",
  "p_succ_lb_dec": "0.390000129039326",
  "p_succ_lb_q": "45158929744286501227135352437992464813998883987558169570725848214546667946639",
  "prep_log2": "39.63",
  "prep_ops": 1125899906842624,
  "prep_ops_cert": {
    "L_max": 6,
    "components": {
      "a_load_rc_mds": 1874080,
      "b_derive": 12652966388,
      "c_measure_vm_stats": 113697856,
      "d_coarse_eval": 3454476805760,
      "d_fine_eval": 11481283720000,
      "d_plan_and_cert": 14935914088384,
      "e_final_streaming_asm": 3975680,
      "raw_sum": 14948686602388
    },
    "d_word_256": 8192,
    "eval_counts_measured": {
      "max_int_bits": 955,
      "max_s_iters": 64,
      "max_slices": 284,
      "n_eval_coarse": 12,
      "n_eval_fine": 8
    },
    "f_pow_bound": 2560,
    "headroom_factor": 37.66,
    "m_word_256": 3200,
    "n_eval_coarse_cap": 40,
    "n_eval_fine_cap": 20,
    "prep_ops_cap": 1125899906842624,
    "prep_ops_derived": 29897373204776,
    "prep_ops_derived_log2_norm": "34.39",
    "prep_ops_derived_log2_raw": "44.77",
    "safety_factor": 2
  },
  "ram_b": 352,
  "rec_ex_ops": "3394183865212742694007501426363482999",
  "reg_b": 11616,
  "rom_len": 224,
  "rounds": 53,
  "spare_b": 32,
  "step_ops": 770,
  "surv_B": "0.609792686576",
  "tag_b": 479168,
  "tag_bits": 50,
  "target_one": "o2",
  "time_log2": "126.20552",
  "time_log2_exact": "126.205511417387543",
  "time_log2_int": 12620552,
  "time_log2_lb": "126.20551",
  "total_b": 1048544,
  "total_ops": "130367559543237138143020376678199610315787",
  "vm_stats": {
    "code_len": 31032,
    "dp_insert_fixed": 28,
    "dp_scan_per_word": 46,
    "h3w_len": 22,
    "h3w_prim": 37,
    "n_regs": 363,
    "p0_derive_ops": 1683177,
    "rom_len": 224,
    "s31_per_iter": 21,
    "s32_per_iter": 7,
    "s32_probe_ov": 14,
    "s33_per_iter": 36,
    "w31_len": 23880,
    "w31_prim": 23881
  },
  "walk_ops": "130364164918576417320852470760719341702144"
}
```

## Appendix B. Verbatim Pure-Stdlib Verifier, VM, and `Q256` Certifier (`rho_r53.py`)

```python
#!/usr/bin/env python3
"""Self-contained clean-room Orchard Poseidon r=53 v8 verifier/VM/Q256 certifier."""
import decimal,hashlib,json,math,os,random,sys,tracemalloc
ROUNDS=53
PREP_OPS=1125899906842624
MEM_CAP_BYTES=1048576
OUT_BUF_B=128  # 4 x 256-bit retained collision output words (two OUT instructions)
K_DEFAULT=13312
RC_JSON='[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]'
MDS_JSON='[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]'
P=0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV5=pow(5,-1,P-1)
M256=(1<<256)-1
S31=(1,2,4,9,13,19)
S31_G0=(1,2,4)
S31_G1=(9,13,19)
V_DS=31
K_DS=6
CBASE=32
def _inv(x): return pow(x%P,P-2,P)
def _fr(x): return pow(x%P,INV5,P)
def _mv(M,v): return [sum(M[i][j]*v[j] for j in range(3))%P for i in range(3)]
def _mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3))%P for j in range(3)] for i in range(3)]
def _i2(B):
 iv=_inv((B[0][0]*B[1][1]-B[0][1]*B[1][0])%P)
 return [[B[1][1]*iv%P,(-B[0][1])*iv%P],[(-B[1][0])*iv%P,B[0][0]*iv%P]]
def _nroot(a,n):
 if a==0: return None
 g=math.gcd(n,P-1)
 if pow(a,(P-1)//g,P)!=1: return None
 x,q,gen=a,(P-1)>>32,5
 while pow(gen,(P-1)//2,P)==1: gen+=1
 zb=pow(gen,q,P)
 while n%2==0:
  c,m,t_,r=zb,32,pow(x,q,P),pow(x,(q+1)//2,P)
  while t_!=1:
   tp,i=t_,0
   while tp!=1: tp=(tp*tp)%P; i+=1
   b=pow(c,1<<(m-i-1),P); m,c,t_,r=i,(b*b)%P,(t_*b*b)%P,(r*b)%P
  x=r; n//=2
 e3=pow(3,-1,(P-1)//3)
 while n%3==0: x=pow(x,e3,P); n//=3
 return x if n==1 else None
def _mm_m(a,b): return (a[0]*b[0]%P,(a[1]+b[1])%(P-1))
def _inv_m(a): return (_inv(a[0]),(-a[1])%(P-1))
def _p5_m(a): return (pow(a[0],5,P),(5*a[1])%(P-1))
def _load_rc_mds():
 rc=[[int(x,16) for x in r] for r in json.loads(RC_JSON)]
 mds=[[int(x,16) for x in r] for r in json.loads(MDS_JSON)]
 return rc,mds
RC,MDS=_load_rc_mds()
def ref_digest(nk,rho):
 st=[nk,rho,1<<65]
 for i in range(len(RC)):
  st=[(st[j]+RC[i][j])%P for j in range(3)]
  for col in (range(3) if i<4 or i>=4+ROUNDS else range(1)): st[col]=pow(st[col],5,P)
  st=_mv(MDS,st)
 return st[0]
def derive():
 cc=(0,0,2)
 c0,c1=RC[0],RC[1]
 C0=pow((1<<65)+c0[2],5,P)
 A0=[MDS[j][0] for j in range(3)]; B0=[MDS[j][1] for j in range(3)]
 K0=[(MDS[j][2]*C0+c1[j])%P for j in range(3)]
 id_=_inv((A0[1]*B0[2]-A0[2]*B0[1])%P)
 U0=((-K0[1])*B0[2]-(-K0[2])*B0[1])*id_%P
 V0=(A0[1]*(-K0[2])-A0[2]*(-K0[1]))*id_%P
 du,dv=B0[0]%P,(-A0[0])%P
 cv=(A0[0]*U0+B0[0]*V0+K0[0])%P
 d1=(A0[1]*du+B0[1]*dv)%P; d2=(A0[2]*du+B0[2]*dv)%P
 stc=_mv(MDS,[pow(cv,5,P),0,0]); stw0=_mv(MDS,[0,pow(d1,5,P),pow(d2,5,P)])
 rp0,cy=[],[0,0,0]
 for i in range(4,4+ROUNDS):
  rc=[(RC[i][j]+cy[j])%P for j in range(3)]; rp0.append(rc[0]); cy=_mv(MDS,[0,rc[1],rc[2]])
 r60=[(RC[4+ROUNDS][j]+cy[j])%P for j in range(3)]
 Mc,sp=[list(r) for r in MDS],[None]*ROUNDS
 for k in range(ROUNDS-1,-1,-1):
  B=[[Mc[1][1],Mc[1][2]],[Mc[2][1],Mc[2][2]]]; Bi=_i2(B)
  sp[k]=(Mc[0][0],(Mc[0][1]*Bi[0][0]+Mc[0][2]*Bi[1][0])%P,(Mc[0][1]*Bi[0][1]+Mc[0][2]*Bi[1][1])%P,Mc[1][0],Mc[2][0])
  Mc=_mm([[1,0,0],[0,B[0][0],B[0][1]],[0,B[1][0],B[1][1]]],MDS)
 Me=Mc
 stw_m=[(x,1) for x in stw0]
 def pull_m(M,rn,Mn):
  d=[M[i][cc[i]] for i in range(3)]
  return ([[_mm_m(M[i][j],_inv_m(d[i])) for j in range(3)] for i in range(3)],
          [_mm_m((rn[i],0),_inv_m(d[i])) for i in range(3)],
          [[_mm_m(Mn[r][j],_p5_m(d[j])) for j in range(3)] for r in range(3)],d)
 rc_f=RC[4+ROUNDS:]
 M2s=[[_mm_m((MDS[i][j],0),_p5_m(stw_m[j])) for j in range(3)] for i in range(3)]
 M2p,_,Mes,_=pull_m(M2s,RC[3],[[(Me[i][j],0) for j in range(3)] for i in range(3)])
 Mep,_,_,d3=pull_m(Mes,[0,0,0],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 sl=[d3[0]]
 for k in range(ROUNDS): sl.append(_mm_m((sp[k][0],0),_p5_m(sl[-1])))
 s1,s2=d3[1],d3[2]; sps_m=[]
 for k in range(ROUNDS):
  _,w0,w1,v0,v1=sp[k]; sk,sn=sl[k],sl[k+1]; sk5=_p5_m(sk)
  sps_m.append((_mm_m((rp0[k],0),_inv_m(sk)),_mm_m(_mm_m((w0,0),s1),_inv_m(sn)),
                _mm_m(_mm_m((w1,0),s2),_inv_m(sn)),_mm_m(_mm_m((v0,0),sk5),_inv_m(s1)),
                _mm_m(_mm_m((v1,0),sk5),_inv_m(s2))))
 se=[sl[ROUNDS],s1,s2]
 M60s=[[_mm_m((MDS[i][j],0),_p5_m(se[j])) for j in range(3)] for i in range(3)]
 M60p,_,M61s,_=pull_m(M60s,rc_f[1],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 M61p,_,M62s,_=pull_m(M61s,rc_f[2],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 M62p,_,M63s,_=pull_m(M62s,rc_f[3],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 OUT_m=M63s[0][0]; o1_m=_mm_m(M63s[0][1],_inv_m(OUT_m)); o2_m=_mm_m(M63s[0][2],_inv_m(OUT_m))
 cands=[("o2",o2_m),("o1",o1_m)]
 for nm,Mt in [("M2",M2p),("Me",Mep),("M60",M60p),("M61",M61p),("M62",M62p)]:
  for i in range(3):
   for j in range(3):
    if j!=cc[i]: cands.append((f"{nm}_{i}{j}",Mt[i][j]))
 for k,(_,w0,w1,v0,v1) in enumerate(sps_m):
  cands.extend([(f"sp{k}_w0",w0),(f"sp{k}_w1",w1),(f"sp{k}_v0",v0),(f"sp{k}_v1",v1)])
 c_opt=None; target_one=None
 for nm,(val,exp) in cands:
  if exp==0 or val==0: continue
  rhs=_inv(val); g=math.gcd(exp,P-1)
  if g<=4096:
   rt=_nroot(pow(rhs,pow(exp//g,-1,(P-1)//g),P),g)
   if rt is not None and pow(rt,exp,P)==rhs:
    c_opt=rt; target_one=nm; break
 assert c_opt is not None
 stw=[x*c_opt%P for x in stw0]
 r2c=[(stc[j]+RC[2][j])*_inv(stw[j])%P for j in range(3)]
 shift=r2c[0]; r2o1,r2o2=(r2c[1]-shift)%P,(r2c[2]-shift)%P
 def pull(M,rn,Mn):
  d=[M[i][cc[i]] for i in range(3)]
  return ([[M[i][j]*_inv(d[i])%P for j in range(3)] for i in range(3)],
          [rn[i]*_inv(d[i])%P for i in range(3)],
          [[Mn[r][j]*pow(d[j],5,P)%P for j in range(3)] for r in range(3)],d)
 M2s=[[MDS[i][j]*pow(stw[j],5,P)%P for j in range(3)] for i in range(3)]
 M2p,rc3p,Mes,_=pull(M2s,RC[3],Me)
 Mep,_,_,d3=pull(Mes,[0,0,0],MDS)
 sl_=[d3[0]]
 for k in range(ROUNDS): sl_.append(sp[k][0]*pow(sl_[-1],5,P)%P)
 s1_,s2_=d3[1],d3[2]; sps=[]
 for k in range(ROUNDS):
  _,w0,w1,v0,v1=sp[k]; sk,sn=sl_[k],sl_[k+1]; sk5=pow(sk,5,P)
  sps.append((rp0[k]*_inv(sk)%P,w0*s1_*_inv(sn)%P,w1*s2_*_inv(sn)%P,v0*sk5*_inv(s1_)%P,v1*sk5*_inv(s2_)%P))
 se_=[sl_[ROUNDS],s1_,s2_]
 r60s=[r60[j]*_inv(se_[j])%P for j in range(3)]
 M60s=[[MDS[i][j]*pow(se_[j],5,P)%P for j in range(3)] for i in range(3)]
 M60p,r61p,M61s,_=pull(M60s,rc_f[1],MDS)
 M61p,r62p,M62s,_=pull(M61s,rc_f[2],MDS)
 M62p,r63p,M63s,_=pull(M62s,rc_f[3],MDS)
 OUT=M63s[0][0]; o1=M63s[0][1]*_inv(OUT)%P; o2=M63s[0][2]*_inv(OUT)%P
 cs,cm=[],{}
 def ac(v):
  v%=P
  if v==1: return -1
  if v not in cm: cm[v]=CBASE+len(cs); cs.append(v)
  return cm[v]
 # Strictly register-register step ops (FMUL / FADD only; constants live in R[CBASE..CBASE+nc-1]!).
 def make_step_ops(in_reg,out_reg):
  ops=[]
  def ma(acc,x,v):
   cr=ac(v)
   if cr<0: ops.append(("FADD",acc,acc,x))
   else: ops.append(("FMUL",7,x,cr)); ops.append(("FADD",acc,acc,7))
  def sbox(d,s):
   ops.append(("FMUL",7,s,s)); ops.append(("FMUL",7,7,7)); ops.append(("FMUL",d,7,s))
  sbox(3,in_reg)
  ops.append(("FADD",6,in_reg,ac(r2o1))); sbox(4,6)
  ops.append(("FADD",6,in_reg,ac(r2o2))); sbox(5,6)
  def mm3(Mt):
   c01,c11,c20=ac(Mt[0][1]),ac(Mt[1][1]),ac(Mt[2][0])
   if c01<0: ops.append(("FADD",0,3,4))
   else: ops.append(("FMUL",7,4,c01)); ops.append(("FADD",0,3,7))
   ma(0,5,Mt[0][2])
   if c11<0: ops.append(("FADD",1,3,4))
   else: ops.append(("FMUL",7,4,c11)); ops.append(("FADD",1,3,7))
   ma(1,5,Mt[1][2])
   if c20<0: ops.append(("FADD",2,5,3))
   else: ops.append(("FMUL",7,3,c20)); ops.append(("FADD",2,5,7))
   ma(2,4,Mt[2][1])
  mm3(M2p)
  ops.append(("FADD",6,0,ac(rc3p[0]))); sbox(3,6)
  ops.append(("FADD",6,1,ac(rc3p[1]))); sbox(4,6)
  ops.append(("FADD",6,2,ac(rc3p[2]))); sbox(5,6)
  mm3(Mep)
  for c0_,w0,w1,v0,v1 in sps:
   ops.append(("FADD",6,0,ac(c0_))); sbox(3,6)
   cw0=ac(w0)
   if cw0<0: ops.append(("FADD",0,3,1))
   else: ops.append(("FMUL",7,1,cw0)); ops.append(("FADD",0,3,7))
   ma(0,2,w1); ma(1,3,v0); ma(2,3,v1)
  for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)):
   ops.append(("FADD",6,0,ac(rk[0]))); sbox(3,6)
   ops.append(("FADD",6,1,ac(rk[1]))); sbox(4,6)
   ops.append(("FADD",6,2,ac(rk[2]))); sbox(5,6)
   mm3(Mk)
  ops.append(("FADD",6,0,ac(r63p[0]))); sbox(3,6)
  ops.append(("FADD",6,1,ac(r63p[1]))); sbox(4,6)
  ops.append(("FADD",6,2,ac(r63p[2]))); sbox(5,6)
  co1=ac(o1)
  if co1<0: ops.append(("FADD",out_reg,3,4))
  else: ops.append(("FMUL",7,4,co1)); ops.append(("FADD",out_reg,3,7))
  ma(out_reg,5,o2)
  return ops
 step_00=make_step_ops(0,0)
 assert len(step_00)==134+12*ROUNDS,f"got {len(step_00)}"
 assert all(x[0] in ("FMUL","FADD") for x in step_00)
 assert all(x[1] in (0,1,2,3,4,5,6,7,26) for x in make_step_ops(26,26))
 ft=tuple((rk[0],rk[1],rk[2],Mk[0][1],Mk[0][2],Mk[1][1],Mk[1][2],Mk[2][0],Mk[2][1]) for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)))
 spt=tuple(sps)
 def ev(Wp):
  _p=P;_pw=pow
  t0=_pw(Wp,5,_p); t1=_pw((Wp+r2o1)%_p,5,_p); t2=_pw((Wp+r2o2)%_p,5,_p)
  y0=(t0+M2p[0][1]*t1+M2p[0][2]*t2)%_p; y1=(t0+M2p[1][1]*t1+M2p[1][2]*t2)%_p; y2=(t2+M2p[2][0]*t0+M2p[2][1]*t1)%_p
  t0=_pw((y0+rc3p[0])%_p,5,_p); t1=_pw((y1+rc3p[1])%_p,5,_p); t2=_pw((y2+rc3p[2])%_p,5,_p)
  y0=(t0+Mep[0][1]*t1+Mep[0][2]*t2)%_p; y1=(t0+Mep[1][1]*t1+Mep[1][2]*t2)%_p; y2=(t2+Mep[2][0]*t0+Mep[2][1]*t1)%_p
  for c0_,w0,w1,v0,v1 in spt:
   t_=_pw((y0+c0_)%_p,5,_p); y0=(t_+w0*y1+w1*y2)%_p; y1=(y1+v0*t_)%_p; y2=(y2+v1*t_)%_p
  for rk0,rk1,rk2,m01,m02,m11,m12,m20,m21 in ft:
   t0=_pw((y0+rk0)%_p,5,_p); t1=_pw((y1+rk1)%_p,5,_p); t2=_pw((y2+rk2)%_p,5,_p)
   y0=(t0+m01*t1+m02*t2)%_p; y1=(t0+m11*t1+m12*t2)%_p; y2=(t2+m20*t0+m21*t1)%_p
  t0=_pw((y0+r63p[0])%_p,5,_p); t1=_pw((y1+r63p[1])%_p,5,_p); t2=_pw((y2+r63p[2])%_p,5,_p)
  return (t0+o1*t1+o2*t2)%_p
 def w2m(Wp):
  tau=_fr((c_opt*(Wp-shift))%P)
  return (_fr(U0+du*tau)-c0[0])%P,(_fr(V0+dv*tau)-c0[1])%P
 cs_sha=hashlib.sha256(json.dumps([hex(x) for x in cs],separators=(",",":")).encode()).hexdigest()
 return dict(ev=ev,w2m=w2m,cs=cs,cs_sha=cs_sha,OUT=OUT,c_opt=c_opt,shift=shift,
             U0=U0,V0=V0,du=du,dv=dv,c00=c0[0],c01=c0[1],target_one=target_one,
             step_ops=len(step_00),step_fn=make_step_ops,
             n_fmul=sum(1 for x in step_00 if x[0]=="FMUL"),
             n_fadd=sum(1 for x in step_00 if x[0]=="FADD"))

OPS=[
 "HALT","JNZ","JT","JF","JMP","CALL","RET","LD_C","ADDI","SUBI","SHL","SHR","RAND",
 "MOV","ADD","SUB","AND","OR","XOR","SHL_R","SHR_R","FADD","FMUL","FSUB",
 "CMPLT","CMPEQ","LD_MEM","ST_MEM","OUT"
]
OP2I={o:i for i,o in enumerate(OPS)}
# Primitive operation weights under orchard-field-ram-v2 (composite opcodes fully expanded):
# CALL=6: SP<4 cmp + branch + load ret_pc + ST_MEM + SP+=1 + JMP
# RET=5:  SP>0 cmp + branch + SP-=1 + LD_MEM + indirect JMP
# JNZ=2:  compare rd!=0 + conditional branch
# SHL_R=2, SHR_R=2: mask (rs2 & 255) + shift; OUT=2: two 256-bit word outputs.
OP_WEIGHT={
 "HALT":1,"JNZ":2,"JT":1,"JF":1,"JMP":1,"CALL":6,"RET":5,
 "LD_C":1,"ADDI":1,"SUBI":1,"SHL":1,"SHR":1,"RAND":1,
 "MOV":1,"ADD":1,"SUB":1,"AND":1,"OR":1,"XOR":1,"SHL_R":2,"SHR_R":2,
 "FADD":1,"FMUL":1,"FSUB":1,"CMPLT":1,"CMPEQ":1,"LD_MEM":1,"ST_MEM":1,"OUT":2,
}
assert set(OP_WEIGHT)==set(OPS)
OP_W=tuple(OP_WEIGHT[o] for o in OPS)
FMT_I={"HALT","JNZ","JT","JF","JMP","CALL","RET","LD_C","ADDI","SUBI","SHL","SHR","RAND"}
assert len(OPS)==29 and len(OPS)<=32
def enc(op,rd,rs1,rs2,im):
 oi=OP2I[op]
 if op in FMT_I:
  assert 0<=rd<512 and 0<=im<262144,(op,rd,im)
  return (oi<<27)|(rd<<18)|im
 assert 0<=rd<512 and 0<=rs1<512 and 0<=rs2<512,(op,rd,rs1,rs2)
 return (oi<<27)|(rd<<18)|(rs1<<9)|rs2
def dec(w):
 oi=(w>>27)&31; op=OPS[oi]; rd=(w>>18)&511
 if op in FMT_I: return (op,rd,0,0,w&262143)
 return (op,rd,(w>>9)&511,w&511,0)
class Asm:
 def __init__(self): self.ins=[]; self.lbl={}
 def __len__(self): return len(self.ins)
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=len(self.ins)
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.ins.append((op,rd,rs1,rs2,im))
 def asm(self):
  ws=[]
  for op,rd,rs1,rs2,im in self.ins:
   if isinstance(im,str): im=self.lbl[im]
   ws.append(enc(op,rd,rs1,rs2,im))
  return ws
class AsmCount:
 def __init__(self): self.pc=0; self.lbl={}
 def __len__(self): return self.pc
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=self.pc
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.pc+=1
class AsmStream:
 def __init__(self,lbl,n_ins):
  self.lbl=lbl; self.buf=bytearray(4*n_ins); self.pc=0
 def __len__(self): return self.pc
 def mark(self,n): assert self.lbl[n]==self.pc
 def e(self,op,rd=0,rs1=0,rs2=0,im=0):
  assert op in OPS and (not op.endswith("_C") or op=="LD_C"),f"bad op {op}"
  if isinstance(im,str): im=self.lbl[im]
  w=enc(op,rd,rs1,rs2,im)
  assert dec(w)==(op,rd,0,0,im) if op in FMT_I else dec(w)==(op,rd,rs1,rs2,0)
  off=self.pc*4; self.buf[off:off+4]=w.to_bytes(4,"little"); self.pc+=1
class _BufView:
 def __init__(self,buf): self.buf=buf; self.n=len(buf)>>2
 def __len__(self): return self.n
 def __getitem__(self,pc):
  off=pc<<2
  return dec(int.from_bytes(self.buf[off:off+4],"little"))
def _p0_mem_need(nc,rounds):
 return nc+144+7*rounds
def _emit_p0_derive(a,HC,HR,rc_base,mds_base,nc,rounds,target_one,wmode):
 # Phase 0a: derives ALL nc step constants into MEM[0..nc-1] and (SHIFT,C_OPT,DU,U0,DV,V0)
 # strictly online from public organizer RC/MDS + prime-field literals in ROM.
 # Initial MEM is strictly ALL ZERO; scratch lives in MEM[nc..nc+140+6*rounds] and is wiped
 # by p0_zero before Phase 1. Call-stack depth never exceeds 2 (< 4).
 Z=HR["ZERO"]; ON=HR["ONE"]
 b=nc
 S_A0=b+0; S_B0=b+3; S_K0=b+6; S_STC=b+9; S_STW0=b+12; S_STW=b+15
 S_R60=b+18; S_CY=b+21; S_MC=b+24; S_ME=b+33; S_M1=b+42; S_M2=b+51
 S_V1=b+60; S_V2=b+63; S_V3=b+66; S_D=b+69
 S_COPT=b+72; S_PASS=b+73; S_CSPTR=b+74; S_U0=b+75; S_V0=b+76
 S_DU=b+77; S_DV=b+78; S_SHIFT=b+79; S_S1=b+80; S_S2=b+81
 S_IS1=b+82; S_IS2=b+83; S_OUT=b+84; S_TVAL=b+85
 S_R2O1=b+86; S_R2O2=b+87; S_M3=b+88; S_O1=b+97; S_O2=b+98
 S_ZERO3=b+99; S_MDS=b+102; S_RC3=b+111; S_RCF=b+114  # 9 words for rc_f[1..3]
 S_EXPT=b+123; S_GG=b+124; S_MG=b+125
 S_INV=b+126  # 6 words
 S_NR=b+132   # 8 words
 S_RP0=b+140  # rounds words
 S_SP=S_RP0+rounds      # 5*rounds words
 S_SL=S_SP+5*rounds     # rounds+1 words
 assert S_SL+rounds+1<=_p0_mem_need(nc,rounds)
 def ldi(rd,imm):
  a.e("MOV",rd,Z,0,0)
  if imm: a.e("ADDI",rd,0,0,imm)
 def ml(rd,addr):
  ldi(28,addr); a.e("LD_MEM",rd,28,0,0)
 def ms(addr,rs):
  ldi(28,addr); a.e("ST_MEM",0,28,rs,0)
 def mli(rd,br,off):
  a.e("MOV",28,br,0,0)
  if off: a.e("ADDI",28,0,0,off)
  a.e("LD_MEM",rd,28,0,0)
 def msi(br,off,rs):
  a.e("MOV",28,br,0,0)
  if off: a.e("ADDI",28,0,0,off)
  a.e("ST_MEM",0,28,rs,0)
 def p5(rd,rs):
  a.e("FMUL",27,rs,rs,0); a.e("FMUL",27,27,27,0); a.e("FMUL",rd,27,rs,0)
 def inv_r0(rs):
  if rs!=0: a.e("MOV",0,rs,0,0)
  a.e("LD_C",1,0,0,HC["P_M2"]); a.e("CALL",0,0,0,"p0_fpow")
 def mv_mds(src_a,dst_a):
  ldi(21,src_a); ldi(22,dst_a); a.e("CALL",0,0,0,"p0_mvr")
 def pull_call(m_a,rn_a,mn_a,mp_a,rnp_a,mnp_a,d_a):
  ldi(20,m_a); ldi(21,rn_a); ldi(22,mn_a); ldi(23,mp_a); ldi(24,rnp_a); ldi(25,mnp_a); ldi(26,d_a)
  a.e("CALL",0,0,0,"p0_pull")
 def emit_cs_r0():
  a.e("CALL",0,0,0,"p0_emit_cs")
 def emit_cs_mat(m_a):
  ldi(20,m_a); a.e("CALL",0,0,0,"p0_emit_mat")
 def emit_cs_vec(v_a):
  ldi(20,v_a); a.e("CALL",0,0,0,"p0_emit_vec3")
 def mul_m1(rd,ra,rb):
  a.e("MOV",0,ra,0,0); a.e("MOV",1,rb,0,0); a.e("LD_C",2,0,0,HC["P_M1"])
  a.e("CALL",0,0,0,"p0_mulmod"); a.e("MOV",rd,0,0,0)
 def sub_m1(rd,ra,rb):
  lk=f"p0sm_{len(a)}"
  a.e("CMPLT",0,ra,rb,0); a.e("JF",0,0,0,lk)
  a.e("LD_C",27,0,0,HC["P_M1"]); a.e("ADD",27,ra,27,0); a.e("SUB",rd,27,rb,0)
  a.e("JMP",0,0,0,lk+"_d")
  a.mark(lk); a.e("SUB",rd,ra,rb,0)
  a.mark(lk+"_d")
 def save_tval_if(kind,addr):
  if target_one==kind:
   ml(0,addr); ms(S_TVAL,0)
 # Jump past helper subroutines to p0_main
 a.e("JMP",0,0,0,"p0_main")
 # --- p0_fpow (leaf): R0=base, R1=exp -> R0=base^exp mod P; clobbers R0..R4 ---
 a.mark("p0_fpow")
 a.e("MOV",2,0,0,0); a.e("MOV",3,ON,0,0)
 a.mark("p0fp_l")
 a.e("CMPEQ",0,1,Z,0); a.e("JT",0,0,0,"p0fp_d")
 a.e("AND",4,1,ON,0); a.e("CMPEQ",0,4,Z,0); a.e("JT",0,0,0,"p0fp_s")
 a.e("FMUL",3,3,2,0)
 a.mark("p0fp_s")
 a.e("FMUL",2,2,2,0); a.e("SHR",1,0,0,1); a.e("JMP",0,0,0,"p0fp_l")
 a.mark("p0fp_d"); a.e("MOV",0,3,0,0); a.e("RET",0,0,0,0)
 # --- p0_mulmod (leaf): R0=a, R1=b, R2=m (a<m, m<2^255) -> R0=(a*b)%m; clobbers R0..R4 ---
 a.mark("p0_mulmod")
 a.e("MOV",3,Z,0,0)
 a.mark("p0mm_l")
 a.e("CMPEQ",0,1,Z,0); a.e("JT",0,0,0,"p0mm_d")
 a.e("AND",4,1,ON,0); a.e("CMPEQ",0,4,Z,0); a.e("JT",0,0,0,"p0mm_s")
 a.e("ADD",3,3,0,0); a.e("CMPLT",0,3,2,0); a.e("JT",0,0,0,"p0mm_s"); a.e("SUB",3,3,2,0)
 a.mark("p0mm_s")
 a.e("ADD",0,0,0,0); a.e("CMPLT",0,0,2,0); a.e("JT",0,0,0,"p0mm_sh"); a.e("SUB",0,0,2,0)
 a.mark("p0mm_sh")
 a.e("SHR",1,0,0,1); a.e("JMP",0,0,0,"p0mm_l")
 a.mark("p0mm_d"); a.e("MOV",0,3,0,0); a.e("RET",0,0,0,0)
 # --- p0_divmod (leaf): R0=u, R1=v (u<2^255, v>0) -> R0=q, R1=rem; clobbers R0..R6 ---
 a.mark("p0_divmod")
 a.e("MOV",2,0,0,0); a.e("MOV",0,Z,0,0); a.e("MOV",3,Z,0,0); a.e("LD_C",4,0,0,HC["BITS_255"])
 a.mark("p0dm_l")
 a.e("SUBI",4,0,0,1); a.e("SHL",3,0,0,1)
 a.e("SHR_R",5,2,4,0); a.e("AND",5,5,ON,0); a.e("OR",3,3,5,0)
 a.e("CMPLT",0,3,1,0); a.e("JT",0,0,0,"p0dm_n")
 a.e("SUB",3,3,1,0); a.e("SHL_R",6,ON,4,0); a.e("OR",0,0,6,0)
 a.mark("p0dm_n")
 a.e("JNZ",4,0,0,"p0dm_l")
 a.e("MOV",1,3,0,0); a.e("RET",0,0,0,0)
 # --- p0_gcd (depth 1): R0=a, R1=b -> R0=gcd(a,b); uses R7,R8 ---
 a.mark("p0_gcd")
 a.e("MOV",7,0,0,0); a.e("MOV",8,1,0,0)
 a.mark("p0gc_l")
 a.e("CMPEQ",0,8,Z,0); a.e("JT",0,0,0,"p0gc_d")
 a.e("MOV",0,7,0,0); a.e("MOV",1,8,0,0); a.e("CALL",0,0,0,"p0_divmod")
 a.e("MOV",7,8,0,0); a.e("MOV",8,1,0,0); a.e("JMP",0,0,0,"p0gc_l")
 a.mark("p0gc_d"); a.e("MOV",0,7,0,0); a.e("RET",0,0,0,0)
 # --- p0_invmod (depth 1): R0=a, R1=m -> R0=a^-1 mod m ---
 a.mark("p0_invmod")
 ms(S_INV+0,1); ms(S_INV+1,0); ms(S_INV+2,Z); ms(S_INV+3,ON); ms(S_INV+4,1)
 a.mark("p0iv_l")
 ml(1,S_INV+1); a.e("CMPEQ",0,1,Z,0); a.e("JT",0,0,0,"p0iv_d")
 ml(0,S_INV+0); a.e("CALL",0,0,0,"p0_divmod")
 ms(S_INV+5,0); ml(7,S_INV+1); ms(S_INV+0,7); ms(S_INV+1,1)
 ml(0,S_INV+5); ml(1,S_INV+3); ml(2,S_INV+4); a.e("CALL",0,0,0,"p0_mulmod")
 ml(7,S_INV+2); a.e("CMPLT",0,7,0,0); a.e("JF",0,0,0,"p0iv_s")
 ml(2,S_INV+4); a.e("ADD",7,7,2,0)
 a.mark("p0iv_s")
 a.e("SUB",7,7,0,0); ml(8,S_INV+3); ms(S_INV+2,8); ms(S_INV+3,7)
 a.e("JMP",0,0,0,"p0iv_l")
 a.mark("p0iv_d"); ml(0,S_INV+2); a.e("RET",0,0,0,0)
 # --- p0_nroot (depth 1): R0=a, R1=n (n=2^a*3^b) -> R0=rt mod P ---
 a.mark("p0_nroot")
 ms(S_NR+0,0); ms(S_NR+1,1)
 a.e("LD_C",9,0,0,HC["TWO"])
 a.mark("p0nr_g")
 a.e("MOV",0,9,0,0); a.e("LD_C",1,0,0,HC["P_HALF"]); a.e("CALL",0,0,0,"p0_fpow")
 a.e("CMPEQ",0,0,ON,0); a.e("JF",0,0,0,"p0nr_gf")
 a.e("ADDI",9,0,0,1); a.e("JMP",0,0,0,"p0nr_g")
 a.mark("p0nr_gf")
 a.e("MOV",0,9,0,0); a.e("LD_C",1,0,0,HC["Q_P"]); a.e("CALL",0,0,0,"p0_fpow")
 ms(S_NR+2,0)
 a.mark("p0nr_2")
 ml(9,S_NR+1); a.e("AND",10,9,ON,0); a.e("CMPEQ",0,10,Z,0); a.e("JF",0,0,0,"p0nr_3")
 ml(0,S_NR+2); ms(S_NR+3,0); ldi(0,32); ms(S_NR+4,0)
 ml(0,S_NR+0); a.e("LD_C",1,0,0,HC["Q_P"]); a.e("CALL",0,0,0,"p0_fpow"); ms(S_NR+5,0)
 ml(0,S_NR+0); a.e("LD_C",1,0,0,HC["QP1_H"]); a.e("CALL",0,0,0,"p0_fpow"); ms(S_NR+6,0)
 a.mark("p0nr_ts")
 ml(9,S_NR+5); a.e("CMPEQ",0,9,ON,0); a.e("JT",0,0,0,"p0nr_td")
 a.e("MOV",10,Z,0,0)
 a.mark("p0nr_fi")
 a.e("CMPEQ",0,9,ON,0); a.e("JT",0,0,0,"p0nr_if")
 a.e("FMUL",9,9,9,0); a.e("ADDI",10,0,0,1); a.e("JMP",0,0,0,"p0nr_fi")
 a.mark("p0nr_if")
 ml(11,S_NR+4); a.e("SUB",11,11,10,0); a.e("SUBI",11,0,0,1)
 a.e("SHL_R",1,ON,11,0); ml(0,S_NR+3); ms(S_NR+4,10)
 a.e("CALL",0,0,0,"p0_fpow")
 a.e("FMUL",12,0,0,0); ms(S_NR+3,12)
 ml(13,S_NR+5); a.e("FMUL",13,13,12,0); ms(S_NR+5,13)
 ml(14,S_NR+6); a.e("FMUL",14,14,0,0); ms(S_NR+6,14)
 a.e("JMP",0,0,0,"p0nr_ts")
 a.mark("p0nr_td")
 ml(0,S_NR+6); ms(S_NR+0,0)
 ml(9,S_NR+1); a.e("SHR",9,0,0,1); ms(S_NR+1,9)
 a.e("JMP",0,0,0,"p0nr_2")
 a.mark("p0nr_3")
 ml(9,S_NR+1); a.e("CMPEQ",0,9,ON,0); a.e("JT",0,0,0,"p0nr_dn")
 ml(0,S_NR+0); a.e("LD_C",1,0,0,HC["E3"]); a.e("CALL",0,0,0,"p0_fpow"); ms(S_NR+0,0)
 ml(0,S_NR+1); a.e("LD_C",1,0,0,HC["THREE"]); a.e("CALL",0,0,0,"p0_divmod"); ms(S_NR+1,0)
 a.e("JMP",0,0,0,"p0nr_3")
 a.mark("p0nr_dn"); ml(0,S_NR+0); a.e("RET",0,0,0,0)
 # --- p0_emit_cs / mat / vec3 (exact ac(v) dedup: skip if R0==1 or already in MEM[0..CSPTR-1]) ---
 a.mark("p0_emit_cs")
 a.e("CMPEQ",0,0,ON,0); a.e("JT",0,0,0,"p0ec_sk")
 ml(27,S_CSPTR); a.e("MOV",26,Z,0,0)
 a.mark("p0ec_l")
 a.e("CMPEQ",0,26,27,0); a.e("JT",0,0,0,"p0ec_wr")
 a.e("LD_MEM",25,26,0,0); a.e("CMPEQ",0,25,0,0); a.e("JT",0,0,0,"p0ec_sk")
 a.e("ADDI",26,0,0,1); a.e("JMP",0,0,0,"p0ec_l")
 a.mark("p0ec_wr")
 a.e("ST_MEM",0,27,0,0); a.e("ADDI",27,0,0,1); ms(S_CSPTR,27)
 a.mark("p0ec_sk"); a.e("RET",0,0,0,0)
 a.mark("p0_emit_mat")
 a.e("MOV",19,20,0,0)
 for r_,c_ in ((0,1),(1,1),(2,0),(0,2),(1,2),(2,1)):
  mli(0,19,3*r_+c_); a.e("CALL",0,0,0,"p0_emit_cs")
 a.e("RET",0,0,0,0)
 a.mark("p0_emit_vec3")
 a.e("MOV",19,20,0,0)
 for i_ in range(3):
  mli(0,19,i_); a.e("CALL",0,0,0,"p0_emit_cs")
 a.e("RET",0,0,0,0)
 # --- p0_mvr (leaf): MEM[R22..R22+2] = S_MDS * MEM[R21..R21+2] ---
 a.mark("p0_mvr")
 for i_ in range(3):
  ml(10,S_MDS+i_*3+0); mli(11,21,0); a.e("FMUL",12,10,11,0)
  ml(10,S_MDS+i_*3+1); mli(11,21,1); a.e("FMUL",11,10,11,0); a.e("FADD",12,12,11,0)
  ml(10,S_MDS+i_*3+2); mli(11,21,2); a.e("FMUL",11,10,11,0); a.e("FADD",12,12,11,0)
  msi(22,i_,12)
 a.e("RET",0,0,0,0)
 # --- p0_pull (depth 1): M=R20, rn=R21, Mn=R22 -> Mp=R23, rnp=R24, Mnp=R25, d=R26 ---
 a.mark("p0_pull")
 mli(10,20,0); msi(26,0,10); mli(10,20,3); msi(26,1,10); mli(10,20,8); msi(26,2,10)
 for i_ in range(3):
  mli(0,26,i_); a.e("LD_C",1,0,0,HC["P_M2"]); a.e("CALL",0,0,0,"p0_fpow"); a.e("MOV",10,0,0,0)
  for j_ in range(3):
   mli(11,20,3*i_+j_); a.e("FMUL",11,11,10,0); msi(23,3*i_+j_,11)
  mli(11,21,i_); a.e("FMUL",11,11,10,0); msi(24,i_,11)
 for j_ in range(3):
  mli(10,26,j_); p5(10,10)
  for r_ in range(3):
   mli(11,22,3*r_+j_); a.e("FMUL",11,11,10,0); msi(25,3*r_+j_,11)
 a.e("RET",0,0,0,0)
 # --- p0_rp_step (depth 1): R10..R12=RC[4+i], R15=i -> stores rp0[i], updates S_CY ---
 a.mark("p0_rp_step")
 ml(11+0,S_CY+0); a.e("FADD",10,10,11,0)
 ldi(28,S_RP0); a.e("ADD",28,28,15,0); a.e("ST_MEM",0,28,10,0)
 ml(11,S_CY+1); a.e("FADD",13,13,11,0); ms(S_V1+1,13)
 ml(11,S_CY+2); a.e("FADD",14,14,11,0); ms(S_V1+2,14)
 ms(S_V1+0,Z); mv_mds(S_V1,S_CY)
 a.e("RET",0,0,0,0)
 # --- p0_mm_mds (leaf): S_M1 = R20(3x3) * S_MDS -> copies to R20(3x3) ---
 a.mark("p0_mm_mds")
 for i_ in range(3):
  for j_ in range(3):
   mli(10,20,3*i_+0); ml(11,S_MDS+0+j_); a.e("FMUL",12,10,11,0)
   mli(10,20,3*i_+1); ml(11,S_MDS+3+j_); a.e("FMUL",11,10,11,0); a.e("FADD",12,12,11,0)
   mli(10,20,3*i_+2); ml(11,S_MDS+6+j_); a.e("FMUL",11,10,11,0); a.e("FADD",12,12,11,0)
   ms(S_M1+3*i_+j_,12)
 for k_ in range(9): ml(10,S_M1+k_); msi(20,k_,10)
 a.e("RET",0,0,0,0)
 # --- p0_mk_ms (leaf): S_M1[i][j] = S_MDS[i][j] * S_V1[j]^5 ---
 a.mark("p0_mk_ms")
 for j_ in range(3):
  ml(10,S_V1+j_); p5(10,10)
  for i_ in range(3):
   ml(11,S_MDS+3*i_+j_); a.e("FMUL",11,11,10,0); ms(S_M1+3*i_+j_,11)
 a.e("RET",0,0,0,0)
 # ===================== p0_main =====================
 a.mark("p0_main")
 # Copy public MDS, RC[3], RC[4+rounds+1..4+rounds+3] into scratch (once; wiped by p0_zero)
 for i_ in range(9):
  a.e("LD_C",10,0,0,mds_base+i_); ms(S_MDS+i_,10); ms(S_MC+i_,10)
 for i_ in range(3):
  a.e("LD_C",10,0,0,rc_base+9+i_); ms(S_RC3+i_,10)
 for t_ in range(3):
  for i_ in range(3):
   a.e("LD_C",10,0,0,rc_base+(4+rounds+1+t_)*3+i_); ms(S_RCF+t_*3+i_,10)
 # Step A: bypass line
 a.e("LD_C",10,0,0,HC["CAP_IV"]); a.e("LD_C",11,0,0,rc_base+2); a.e("FADD",10,10,11,0); p5(10,10)
 for j_ in range(3):
  ml(11,S_MDS+3*j_+0); ms(S_A0+j_,11)
  ml(11,S_MDS+3*j_+1); ms(S_B0+j_,11)
  ml(11,S_MDS+3*j_+2); a.e("FMUL",11,11,10,0)
  a.e("LD_C",12,0,0,rc_base+3+j_); a.e("FADD",11,11,12,0); ms(S_K0+j_,11)
 ml(10,S_A0+1); ml(11,S_B0+2); a.e("FMUL",10,10,11,0)
 ml(11,S_A0+2); ml(12,S_B0+1); a.e("FMUL",11,11,12,0)
 a.e("FSUB",0,10,11,0); inv_r0(0); a.e("MOV",15,0,0,0)
 ml(10,S_K0+2); ml(11,S_B0+1); a.e("FMUL",10,10,11,0)
 ml(11,S_K0+1); ml(12,S_B0+2); a.e("FMUL",11,11,12,0)
 a.e("FSUB",10,10,11,0); a.e("FMUL",10,10,15,0); ms(S_U0,10)
 ml(11,S_A0+2); ml(12,S_K0+1); a.e("FMUL",11,11,12,0)
 ml(12,S_A0+1); ml(13,S_K0+2); a.e("FMUL",12,12,13,0)
 a.e("FSUB",11,11,12,0); a.e("FMUL",11,11,15,0); ms(S_V0,11)
 ml(12,S_B0+0); ms(S_DU,12)
 ml(13,S_A0+0); a.e("FSUB",13,Z,13,0); ms(S_DV,13)
 ml(14,S_A0+0); a.e("FMUL",14,14,10,0); ml(15,S_B0+0); a.e("FMUL",15,15,11,0)
 a.e("FADD",14,14,15,0); ml(15,S_K0+0); a.e("FADD",14,14,15,0); p5(14,14)
 ms(S_V1+0,14); ms(S_V1+1,Z); ms(S_V1+2,Z); mv_mds(S_V1,S_STC)
 ml(12,S_DU); ml(13,S_DV)
 ml(10,S_A0+1); a.e("FMUL",10,10,12,0); ml(11,S_B0+1); a.e("FMUL",11,11,13,0); a.e("FADD",10,10,11,0); p5(10,10)
 ml(11,S_A0+2); a.e("FMUL",11,11,12,0); ml(12,S_B0+2); a.e("FMUL",12,12,13,0); a.e("FADD",11,11,12,0); p5(11,11)
 ms(S_V1+0,Z); ms(S_V1+1,10); ms(S_V1+2,11); mv_mds(S_V1,S_STW0)
 # Step B: rp0[0..rounds-1], r60[0..2] (4 instrs/round via p0_rp_step!)
 for i_ in range(rounds):
  rb=rc_base+(4+i_)*3
  a.e("LD_C",10,0,0,rb+0); a.e("LD_C",13,0,0,rb+1); a.e("LD_C",14,0,0,rb+2)
  ldi(15,i_); a.e("CALL",0,0,0,"p0_rp_step")
 rb60=rc_base+(4+rounds)*3
 for j_ in range(3):
  a.e("LD_C",10,0,0,rb60+j_); ml(11,S_CY+j_); a.e("FADD",10,10,11,0); ms(S_R60+j_,10)
 # Step C: backward loop k = rounds-1 .. 0 computing sp[k] and Me (in S_MC -> S_ME)
 ldi(18,rounds)
 a.mark("p0_sp_bk")
 a.e("SUBI",18,0,0,1)
 # B = [[Mc[1][1], Mc[1][2]], [Mc[2][1], Mc[2][2]]]
 ml(10,S_MC+4); ml(11,S_MC+8); a.e("FMUL",10,10,11,0)
 ml(11,S_MC+5); ml(12,S_MC+7); a.e("FMUL",11,11,12,0)
 a.e("FSUB",0,10,11,0); inv_r0(0); a.e("MOV",15,0,0,0)
 ml(10,S_MC+8); a.e("FMUL",10,10,15,0)    # Bi00
 ml(11,S_MC+5); a.e("FSUB",11,Z,11,0); a.e("FMUL",11,11,15,0)  # Bi01
 ml(12,S_MC+7); a.e("FSUB",12,Z,12,0); a.e("FMUL",12,12,15,0)  # Bi10
 ml(13,S_MC+4); a.e("FMUL",13,13,15,0)    # Bi11
 # ptr = S_SP + 5*k
 a.e("MOV",16,18,0,0); a.e("SHL",16,0,0,2); a.e("ADD",16,16,18,0); ldi(27,S_SP); a.e("ADD",16,16,27,0)
 ml(14,S_MC+0); msi(16,0,14)
 ml(14,S_MC+1); a.e("FMUL",14,14,10,0); ml(15,S_MC+2); a.e("FMUL",15,15,12,0); a.e("FADD",14,14,15,0); msi(16,1,14)
 ml(14,S_MC+1); a.e("FMUL",14,14,11,0); ml(15,S_MC+2); a.e("FMUL",15,15,13,0); a.e("FADD",14,14,15,0); msi(16,2,14)
 ml(14,S_MC+3); msi(16,3,14); ml(14,S_MC+6); msi(16,4,14)
 # Mc = [[1,0,0],[0,B00,B01],[0,B10,B11]] * MDS -> save row 0 = MDS[0]
 ms(S_MC+0,ON); ms(S_MC+1,Z); ms(S_MC+2,Z); ms(S_MC+3,Z); ms(S_MC+6,Z)
 ldi(20,S_MC); a.e("CALL",0,0,0,"p0_mm_mds")
 a.e("JNZ",18,0,0,"p0_sp_bk")
 for k_ in range(9): ml(10,S_MC+k_); ms(S_ME+k_,10)
 # ===================== p0_pass (pass 0: c_opt=1, pass 1: solved c_opt) =====================
 ms(S_COPT,ON); ms(S_PASS,Z)
 a.mark("p0_pass")
 ms(S_CSPTR,Z)
 ml(10,S_COPT)
 for j_ in range(3):
  ml(11,S_STW0+j_); a.e("FMUL",11,11,10,0); ms(S_STW+j_,11)
 # r2c[j] = (stc[j] + RC[2][j]) * inv(stw[j])
 for j_ in range(3):
  ml(0,S_STW+j_); inv_r0(0)
  ml(10,S_STC+j_); a.e("LD_C",11,0,0,rc_base+6+j_); a.e("FADD",10,10,11,0); a.e("FMUL",10,10,0,0)
  if j_==0: ms(S_SHIFT,10)
  elif j_==1: ml(11,S_SHIFT); a.e("FSUB",10,10,11,0); ms(S_R2O1,10)
  else: ml(11,S_SHIFT); a.e("FSUB",10,10,11,0); ms(S_R2O2,10)
 # M2s = MDS * stw^5 -> pull(M2s, RC3, Me) -> M2p(S_M2), rc3p(S_V2), Mes(S_M3)
 for j_ in range(3): ml(10,S_STW+j_); ms(S_V1+j_,10)
 a.e("CALL",0,0,0,"p0_mk_ms")
 pull_call(S_M1,S_RC3,S_ME,S_M2,S_V2,S_M3,S_D)
 # Emit r2o1, r2o2, M2p, rc3p on pass 1
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk1")
 ml(0,S_R2O1); emit_cs_r0(); ml(0,S_R2O2); emit_cs_r0()
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk1")
 # save_tval for M2_*
 if target_one.startswith("M2_"):
  save_tval_if(target_one,S_M2+3*int(target_one[3])+int(target_one[4]))
 # pull(Mes, 0, MDS) -> Mep(S_M2), _, _, d3(S_D)
 pull_call(S_M3,S_ZERO3,S_MDS,S_M2,S_V2,S_M1,S_D)
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk2")
 emit_cs_mat(S_M2)
 a.mark("p0_sk2")
 if target_one.startswith("Me_"):
  save_tval_if(target_one,S_M2+3*int(target_one[3])+int(target_one[4]))
 # sl[0..rounds], s1, s2, inv_s1, inv_s2
 ml(10,S_D+0); ms(S_SL+0,10)
 ml(10,S_D+1); ms(S_S1,10); inv_r0(10); ms(S_IS1,0)
 ml(10,S_D+2); ms(S_S2,10); inv_r0(10); ms(S_IS2,0)
 ldi(18,0)
 a.mark("p0_sl_l")
 # sl[k+1] = sp[k][0] * sl[k]^5
 a.e("MOV",16,18,0,0); a.e("SHL",16,0,0,2); a.e("ADD",16,16,18,0); ldi(27,S_SP); a.e("ADD",16,16,27,0)
 mli(10,16,0)
 ldi(17,S_SL); a.e("ADD",17,17,18,0); mli(11,17,0); p5(11,11)
 a.e("FMUL",10,10,11,0); msi(17,1,10)
 a.e("ADDI",18,0,0,1); ldi(27,rounds); a.e("CMPLT",0,18,27,0); a.e("JT",0,0,0,"p0_sl_l")
 # sps loop k = 0..rounds-1 (emits cs on pass 1, saves tval if target_one == sp{k}_*)
 ldi(18,0)
 a.mark("p0_sps_l")
 a.e("MOV",16,18,0,0); a.e("SHL",16,0,0,2); a.e("ADD",16,16,18,0); ldi(27,S_SP); a.e("ADD",16,16,27,0)
 ldi(17,S_SL); a.e("ADD",17,17,18,0)
 mli(0,17,0); inv_r0(0); a.e("MOV",15,0,0,0)       # inv(sk)
 mli(14,17,0); p5(14,14)                           # sk5
 mli(0,17,1); inv_r0(0); a.e("MOV",13,0,0,0)       # inv(sn)
 # c0_ = rp0[k] * inv(sk)
 ldi(27,S_RP0); a.e("ADD",27,27,18,0); mli(10,27,0); a.e("FMUL",10,10,15,0); ms(S_V3+0,10)
 # w0 = sp[k][1]*s1*inv(sn), w1 = sp[k][2]*s2*inv(sn)
 mli(10,16,1); ml(11,S_S1); a.e("FMUL",10,10,11,0); a.e("FMUL",10,10,13,0); ms(S_V3+1,10)
 mli(10,16,2); ml(11,S_S2); a.e("FMUL",10,10,11,0); a.e("FMUL",10,10,13,0); ms(S_V3+2,10)
 # v0 = sp[k][3]*sk5*inv_s1, v1 = sp[k][4]*sk5*inv_s2
 mli(10,16,3); a.e("FMUL",10,10,14,0); ml(11,S_IS1); a.e("FMUL",10,10,11,0); ms(S_V2+0,10)
 mli(10,16,4); a.e("FMUL",10,10,14,0); ml(11,S_IS2); a.e("FMUL",10,10,11,0); ms(S_V2+1,10)
 if target_one.startswith("sp"):
  tk_s,tk_n=target_one[2:].split("_"); tk=int(tk_s)
  taddr={"w0":S_V3+1,"w1":S_V3+2,"v0":S_V2+0,"v1":S_V2+1}[tk_n]
  ldi(27,tk); a.e("CMPEQ",0,18,27,0); a.e("JF",0,0,0,"p0_sp_nt")
  ml(0,taddr); ms(S_TVAL,0)
  a.mark("p0_sp_nt")
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sp_se")
 ml(0,S_V3+0); emit_cs_r0(); ml(0,S_V3+1); emit_cs_r0(); ml(0,S_V3+2); emit_cs_r0()
 ml(0,S_V2+0); emit_cs_r0(); ml(0,S_V2+1); emit_cs_r0()
 a.mark("p0_sp_se")
 a.e("ADDI",18,0,0,1); ldi(27,rounds); a.e("CMPLT",0,18,27,0); a.e("JT",0,0,0,"p0_sps_l")
 # se = [sl[rounds], s1, s2]; r60s[j] = r60[j] * inv(se[j])
 ml(10,S_SL+rounds); ms(S_V1+0,10)
 ml(10,S_S1); ms(S_V1+1,10); ml(10,S_S2); ms(S_V1+2,10)
 for j_ in range(3):
  ml(0,S_V1+j_); inv_r0(0); ml(10,S_R60+j_); a.e("FMUL",10,10,0,0); ms(S_V2+j_,10)
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk3")
 emit_cs_vec(S_V2)
 a.mark("p0_sk3")
 # M60s -> M60p, r61p, M61s -> M61p, r62p, M62s -> M62p, r63p, M63s
 a.e("CALL",0,0,0,"p0_mk_ms")
 pull_call(S_M1,S_RCF+0,S_MDS,S_M2,S_V2,S_M3,S_D)
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk4")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk4")
 if target_one.startswith("M60_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 pull_call(S_M3,S_RCF+3,S_MDS,S_M2,S_V2,S_M1,S_D)
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk5")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk5")
 if target_one.startswith("M61_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 pull_call(S_M1,S_RCF+6,S_MDS,S_M2,S_V2,S_M3,S_D)
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JT",0,0,0,"p0_sk6")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk6")
 if target_one.startswith("M62_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 # OUT = M63s[0][0], o1 = M63s[0][1]*inv(OUT), o2 = M63s[0][2]*inv(OUT)
 ml(10,S_M3+0); ms(S_OUT,10); inv_r0(10); a.e("MOV",15,0,0,0)
 ml(10,S_M3+1); a.e("FMUL",10,10,15,0); ms(S_O1,10)
 ml(10,S_M3+2); a.e("FMUL",10,10,15,0); ms(S_O2,10)
 if target_one=="o1": save_tval_if("o1",S_O1)
 if target_one=="o2": save_tval_if("o2",S_O2)
 # If pass 1: emit o1, o2, copy derived scalars into HR regs, and exit Phase 0a!
 ml(10,S_PASS); a.e("CMPEQ",0,10,Z,0); a.e("JF",0,0,0,"p0_der_done")
 # ---- Pass 0 end: compute exp(target_one, rounds) mod (P-1), g=gcd(exp,P-1), c_opt ----
 # p5_k helper inline: R10 = 5^k mod (P-1)
 def comp_sl(rd,k_val):
  a.e("LD_C",0,0,0,HC["FIVE"]); ldi(1,k_val); a.e("LD_C",2,0,0,HC["P_M1"])
  # inline powmod(5, k_val, P-1) using mulmod in R12=base, R13=exp, R14=res
  a.e("MOV",12,0,0,0); a.e("MOV",13,1,0,0); a.e("MOV",14,ON,0,0)
  lbl_p=f"p0pm_{len(a)}"
  a.mark(lbl_p)
  a.e("CMPEQ",0,13,Z,0); a.e("JT",0,0,0,lbl_p+"_d")
  a.e("AND",15,13,ON,0); a.e("CMPEQ",0,15,Z,0); a.e("JT",0,0,0,lbl_p+"_s")
  mul_m1(14,14,12)
  a.mark(lbl_p+"_s")
  mul_m1(12,12,12); a.e("SHR",13,0,0,1); a.e("JMP",0,0,0,lbl_p)
  a.mark(lbl_p+"_d")
  ldi(15,25); mul_m1(rd,14,15)
 if target_one in ("o1","o2"):
  comp_sl(16,rounds); ldi(17,25); sub_m1(16,17,16); ldi(17,625); mul_m1(16,16,17)
 elif target_one.startswith(("M60_","M61_","M62_")):
  mult={"M60":5,"M61":25,"M62":125}[target_one[:3]]
  j_=int(target_one[5]); comp_sl(16,rounds)
  if j_==0: a.e("MOV",16,Z,0,0)
  else: ldi(17,25); sub_m1(16,17,16); ldi(17,mult); mul_m1(16,16,17)
 elif target_one.startswith("sp"):
  tk_s,tk_n=target_one[2:].split("_"); tk=int(tk_s)
  if tk_n in ("w0","w1"): comp_sl(16,tk+1); ldi(17,25); sub_m1(16,17,16)
  else: comp_sl(16,tk); ldi(17,5); mul_m1(16,16,17); ldi(17,25); sub_m1(16,16,17)
 else:
  raise ValueError(f"unsupported target_one {target_one}")
 ms(S_EXPT,16)
 a.e("MOV",0,16,0,0); a.e("LD_C",1,0,0,HC["P_M1"]); a.e("CALL",0,0,0,"p0_gcd"); ms(S_GG,0)
 ml(0,S_EXPT); ml(1,S_GG); a.e("CALL",0,0,0,"p0_divmod"); ms(S_EXPT,0)
 a.e("LD_C",0,0,0,HC["P_M1"]); ml(1,S_GG); a.e("CALL",0,0,0,"p0_divmod"); ms(S_MG,0)
 ml(0,S_EXPT); ml(1,S_MG); a.e("CALL",0,0,0,"p0_invmod"); a.e("MOV",15,0,0,0)
 ml(0,S_TVAL); inv_r0(0); a.e("MOV",1,15,0,0); a.e("CALL",0,0,0,"p0_fpow")
 ml(1,S_GG); a.e("CALL",0,0,0,"p0_nroot"); ms(S_COPT,0)
 ms(S_PASS,ON); a.e("JMP",0,0,0,"p0_pass")
 a.mark("p0_der_done")
 ml(0,S_O1); emit_cs_r0(); ml(0,S_O2); emit_cs_r0()
 ml(HR["SHIFT"],S_SHIFT); ml(HR["C_OPT"],S_COPT)
 ml(HR["DU"],S_DU); ml(HR["U0"],S_U0); ml(HR["DV"],S_DV); ml(HR["V0"],S_V0)
 if wmode: ml(HR["OUT_SCALE"],S_OUT)
def build_vm(S,params,a=None):
 # Architectural register file (zero fused ROM operands anywhere in the ISA!):
 #   R0..R31: working regs
 #   R32..R[32+nc-1]: all nc step constants (derived online in Phase 0a from public RC/MDS!)
 #   R[32+nc..]: hot-loop scalar regs + online-derived w_to_msg scalars (SHIFT,C_OPT,DU,U0,DV,V0)
 nc=len(S["cs"])
 sb=CBASE+nc
 HOT=[
  ("ZERO",0),("ONE",1),("P",P),("MASK_AND",params["MASK_AND"]),("DELTA",params["DELTA"]),
  ("H3_CAP",params["H3_CAP"]),("K_REG",params["K"]),("MCAP",params["MCAP"]),
  ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<params["tag_bits"])-1),
  ("MASK_K",(1<<params["k_bits"])-1),("K_BITS",params["k_bits"]),
  ("M1_SHIFT",192),("G_BLKS",params["g_b"]),("G_STEPS",params["G"]),("B_STEPS",params["B"]),
 ]
 DER_REGS=["SHIFT","C_OPT","DU","U0","DV","V0"]
 wmode=params.get("WMODE",0)
 if wmode: DER_REGS.append("OUT_SCALE")
 HR={nm:sb+i for i,(nm,_) in enumerate(HOT)}
 for j,nm in enumerate(DER_REGS): HR[nm]=sb+len(HOT)+j
 n_regs=sb+len(HOT)+len(DER_REGS)
 assert n_regs<=512,f"n_regs={n_regs}>512"
 # ROM contains ONLY public organizer RC/MDS + pure prime-field/loop literals.
 # ZERO derived step constants, ZERO C_OPT/SHIFT/U0/V0/DU/DV/OUT_SCALE!
 rom=[]
 rc_base=len(rom)
 for row in RC:
  for x in row: rom.append(x)
 mds_base=len(rom)
 for row in MDS:
  for x in row: rom.append(x)
 Q_P=(P-1)>>32
 names=[
  ("CAP_IV",1<<65),("INV5",INV5),("P_M1",P-1),("P_M2",P-2),("P_HALF",(P-1)//2),
  ("Q_P",Q_P),("QP1_H",(Q_P+1)//2),("E3",pow(3,-1,(P-1)//3)),
  ("TWO",2),("THREE",3),("FIVE",5),("BITS_255",255),
  ("MEM_TOT",params["K"]+params["n_tagw"]+4),("R32_CAP",params["R32_CAP"]),
  ("WMASK",params.get("WMASK",M256)),("RAND_CAP",256),
 ]+[x for x in HOT]
 HC={}
 for nm,val in names: HC[nm]=len(rom); rom.append(val&M256)
 if a is None: a=Asm()
 def emit_step(in_r,out_r):
  for op,rd,rs1,rs2 in S["step_fn"](in_r,out_r):
   a.e(op,rd,rs1,rs2,0)
  if wmode:
   a.e("FMUL",out_r,out_r,HR["OUT_SCALE"],0)
   a.e("LD_C",7,0,0,HC["WMASK"]); a.e("AND",out_r,out_r,7,0)
 # --- PHASE 0a: online derive() from public RC/MDS on ALL-ZERO boot MEM ---
 a.mark("entry")
 a.e("LD_C",HR["ZERO"],0,0,HC["ZERO"])
 a.e("LD_C",HR["ONE"],0,0,HC["ONE"])
 a.e("LD_C",HR["P"],0,0,HC["P"])
 _emit_p0_derive(a,HC,HR,rc_base,mds_base,nc,ROUNDS,S["target_one"],wmode)
 # --- PHASE 0b: load online-derived step constants MEM[0..nc-1] -> R[32..32+nc-1] ---
 a.mark("p0_load_cs")
 a.e("MOV",29,HR["ZERO"],0,0)
 for ci in range(nc):
  a.e("LD_MEM",CBASE+ci,29,0,0)
  a.e("ADDI",29,0,0,1)
 # --- PHASE 0c: preload hot-loop scalar regs from ROM + zero ALL of MEM[0..MEM_TOT-1] ---
 for nm,_ in HOT:
  a.e("LD_C",HR[nm],0,0,HC[nm])
 a.e("MOV",29,HR["ZERO"],0,0)
 a.e("LD_C",30,0,0,HC["MEM_TOT"])
 a.mark("p0_zero")
 a.e("ST_MEM",0,29,HR["ZERO"],0)
 a.e("ADDI",29,0,0,1)
 a.e("CMPLT",0,29,30,0)
 a.e("JT",0,0,0,"p0_zero")
 # --- PHASE 0d: sample canonical x0 in [0, P) via RAND + 256-draw rejection loop ---
 a.e("LD_C",29,0,0,HC["RAND_CAP"])
 a.mark("p0_rand")
 a.e("RAND",0,0,0,0)
 a.e("CMPLT",0,0,HR["P"],0)
 a.e("JT",0,0,0,"p0_init")
 a.e("SUBI",29,0,0,1)
 a.e("JNZ",29,0,0,"p0_rand")
 a.e("HALT",5,0,0,0)
 a.mark("p0_init")
 a.e("MOV",12,HR["ZERO"],0,0)
 a.e("MOV",14,HR["ZERO"],0,0)
 a.e("MOV",15,HR["K_REG"],0,0)
 a.e("MOV",16,HR["ZERO"],0,0)
 a.e("MOV",17,HR["ZERO"],0,0)
 # --- PHASE 1+2: outer checkpoint loop + zero-MOV shifted Singer-31 inner loop ---
 a.mark("outer_loop")
 a.e("ST_MEM",0,12,0,0)
 a.e("MOV",13,HR["G_BLKS"],0,0)
 a.mark("walk_31")
 def io_regs(s):
  if s==0: return 0,8
  if s==1: return 8,9
  if s==2: return 9,0
  if s==3: return 0,10
  if s==4: return 10,0
  if s==8: return 0,8
  if s==9: return 8,0
  if s==12: return 0,9
  if s==13: return 9,0
  if s==18: return 0,10
  if s==19: return 10,0
  return 0,0
 for s in range(31):
  ir,or_=io_regs(s)
  emit_step(ir,or_)
  if s==3:
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT",0,11,HR["MASK_AND"],0); a.e("JT",0,0,0,"h3w_0")
   a.mark("ret_g0")
  elif s==18:
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT",0,11,HR["MASK_AND"],0); a.e("JT",0,0,0,"h3w_1")
   a.mark("ret_g1")
 a.e("SUBI",13,0,0,1)
 a.e("JNZ",13,0,0,"walk_31")
 a.mark("walk_31_end")
 a.e("ADDI",12,0,0,1)
 a.e("CMPLT",0,12,HR["K_REG"],0)
 a.e("JT",0,0,0,"outer_loop")
 a.e("HALT",3,0,0,0)
 # --- 3-way AND hit handlers (register-only compare, exact 22 ops each) ---
 def emit_h3(name,offs,ret_lbl):
  a.mark(name)
  a.e("ADDI",17,0,0,1)
  a.e("CMPLT",0,17,HR["H3_CAP"],0)
  a.e("JF",0,0,0,"halt_h3cap")
  for idx,(s,rg) in enumerate(zip(offs,(8,9,10))):
   a.e("CMPLT",0,rg,HR["DELTA"],0)
   nxt=f"{name}_n{idx}"
   a.e("JF",0,0,0,nxt)
   a.e("MOV",20,rg,0,0)
   a.e("MOV",19,HR["ZERO"],0,0)
   a.e("ADDI",19,0,0,s)
   a.e("CALL",0,0,0,"dp_hit")
   a.mark(nxt)
  a.e("JMP",0,0,0,ret_lbl)
 emit_h3("h3w_0",S31_G0,"ret_g0")
 emit_h3("h3w_1",S31_G1,"ret_g1")
 a.mark("halt_h3cap"); a.e("HALT",7,0,0,0)
 # --- DP hit handler: linear scan TAG[K..K+n_tagw-1]; insert if absent ---
 a.mark("dp_hit")
 a.e("MOV",25,20,0,0)
 a.e("AND",20,20,HR["MASK_TAG"],0)
 a.e("CMPEQ",0,14,HR["ZERO"],0)
 a.e("JT",0,0,0,"dp_insert")
 a.e("MOV",21,HR["K_REG"],0,0)
 a.e("MOV",31,14,0,0)
 a.mark("dp_scan_w")
 a.e("LD_MEM",22,21,0,0)
 for lane in range(4):
  a.e("MOV",30,22,0,0)
  if lane>0: a.e("SHR",30,0,0,lane*64)
  a.e("AND",30,30,HR["MASK_ENTRY"],0)
  a.e("SHR_R",29,30,HR["K_BITS"],0)
  a.e("CMPEQ",0,29,20,0)
  a.e("JT",0,0,0,"dp_match")
  a.e("SUBI",31,0,0,1)
  a.e("JNZ",31,0,0,f"dp_sc_n{lane}")
  a.e("JMP",0,0,0,"dp_insert")
  a.mark(f"dp_sc_n{lane}")
 a.e("ADDI",21,0,0,1)
 a.e("JMP",0,0,0,"dp_scan_w")
 a.mark("dp_insert")
 a.e("CMPLT",0,14,HR["MCAP"],0)
 a.e("JF",0,0,0,"halt_ov")
 a.e("SHL_R",30,20,HR["K_BITS"],0)
 a.e("OR",30,30,12,0)
 a.e("SHL_R",30,30,16,0)
 a.e("LD_MEM",22,15,0,0)
 a.e("OR",22,22,30,0)
 a.e("ST_MEM",0,15,22,0)
 a.e("ADDI",14,0,0,1)
 a.e("ADDI",16,0,0,64)
 a.e("CMPLT",0,HR["M1_SHIFT"],16,0)
 a.e("JF",0,0,0,"dp_ins_ret")
 a.e("MOV",16,HR["ZERO"],0,0)
 a.e("ADDI",15,0,0,1)
 a.mark("dp_ins_ret")
 a.e("RET",0,0,0,0)
 a.mark("halt_ov"); a.e("HALT",1,0,0,0)
 # --- DP match: extract k_u, compute t2, t1, R_REM = B - (blk+1)*31, Steps 3.1..3.4 ---
 a.mark("dp_match")
 a.e("AND",23,30,HR["MASK_K"],0)
 a.e("MOV",22,HR["ZERO"],0,0)
 a.e("MOV",30,12,0,0)
 a.e("MOV",31,HR["G_BLKS"],0,0)
 a.e("MOV",29,HR["K_BITS"],0,0)
 a.mark("mul_t2")
 a.e("AND",24,30,HR["ONE"],0)
 a.e("CMPEQ",0,24,HR["ZERO"],0)
 a.e("JT",0,0,0,"mul_t2_sk")
 a.e("ADD",22,22,31,0)
 a.mark("mul_t2_sk")
 a.e("SHR",30,0,0,1)
 a.e("SHL",31,0,0,1)
 a.e("SUBI",29,0,0,1)
 a.e("JNZ",29,0,0,"mul_t2")
 a.e("SUB",30,HR["G_BLKS"],13,0)
 a.e("ADD",22,22,30,0)
 a.e("MOV",30,22,0,0)
 a.e("SHL",30,0,0,5)
 a.e("SUB",22,30,22,0)
 a.e("MOV",30,22,0,0)
 a.e("ADDI",30,0,0,31)
 a.e("SUB",18,HR["B_STEPS"],30,0)
 a.e("ADD",22,22,19,0)
 a.e("MOV",21,HR["ZERO"],0,0)
 a.e("MOV",30,23,0,0)
 a.e("MOV",31,HR["G_STEPS"],0,0)
 a.e("MOV",29,HR["K_BITS"],0,0)
 a.mark("mul_t1")
 a.e("AND",24,30,HR["ONE"],0)
 a.e("CMPEQ",0,24,HR["ZERO"],0)
 a.e("JT",0,0,0,"mul_t1_sk")
 a.e("ADD",21,21,31,0)
 a.mark("mul_t1_sk")
 a.e("SHR",30,0,0,1)
 a.e("SHL",31,0,0,1)
 a.e("SUBI",29,0,0,1)
 a.e("JNZ",29,0,0,"mul_t1")
 # --- STEP 3.1 ---
 a.e("LD_MEM",0,23,0,0)
 a.e("MOV",29,HR["G_STEPS"],0,0)
 a.mark("s31_loop")
 a.e("CMPEQ",0,0,25,0)
 a.e("JT",0,0,0,"s31_found")
 a.e("SUBI",29,0,0,1)
 a.e("JNZ",29,0,0,"s31_adv")
 a.e("HALT",2,0,0,0)
 a.mark("s31_adv")
 a.e("CMPLT",0,HR["ZERO"],18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,0,0,1)
 a.e("CALL",0,0,0,"stsub")
 a.e("ADDI",21,0,0,1)
 a.e("JMP",0,0,0,"s31_loop")
 a.mark("halt_budget"); a.e("HALT",3,0,0,0)
 # --- STEP 3.2 ---
 a.mark("s31_found")
 a.e("SUB",24,22,21,0)
 a.e("MOV",21,HR["ZERO"],0,0)
 a.e("MOV",30,HR["G_STEPS"],0,0)
 a.mark("div_lrec")
 a.e("CMPLT",0,24,30,0)
 a.e("JT",0,0,0,"div_done")
 a.e("SUB",24,24,30,0)
 a.e("ADDI",21,0,0,1)
 a.e("JMP",0,0,0,"div_lrec")
 a.mark("div_done")
 a.e("LD_C",22,0,0,HC["R32_CAP"])
 a.mark("s32_outer")
 a.e("LD_MEM",25,23,0,0)
 a.e("ADD",30,23,21,0)
 a.e("LD_MEM",26,30,0,0)
 a.e("MOV",29,24,0,0)
 a.mark("s32_inner")
 a.e("CMPEQ",0,29,HR["ZERO"],0)
 a.e("JT",0,0,0,"s32_cmp")
 a.e("CMPLT",0,HR["ZERO"],18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,0,0,1)
 a.mark("s32_step")
 emit_step(26,26)
 a.mark("s32_step_end")
 a.e("SUBI",29,0,0,1)
 a.e("JMP",0,0,0,"s32_inner")
 a.mark("s32_cmp")
 a.e("CMPEQ",0,25,26,0)
 a.e("JF",0,0,0,"s33_entry")
 a.e("CMPEQ",0,23,HR["ZERO"],0)
 a.e("JT",0,0,0,"halt_mu0")
 a.e("SUBI",23,0,0,1)
 a.e("SUBI",22,0,0,1)
 a.e("JNZ",22,0,0,"s32_outer")
 a.e("HALT",8,0,0,0)
 a.mark("halt_mu0"); a.e("HALT",4,0,0,0)
 # --- STEP 3.3 ---
 a.mark("s33_entry")
 a.e("MOV",29,HR["G_STEPS"],0,0)
 a.mark("s33_loop")
 a.e("CMPLT",0,HR["ONE"],18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,0,0,2)
 a.e("MOV",27,25,0,0)
 a.e("MOV",28,26,0,0)
 a.e("MOV",0,25,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",25,0,0,0)
 a.e("MOV",0,26,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",26,0,0,0)
 a.e("CMPEQ",0,25,26,0)
 a.e("JT",0,0,0,"s34_verify")
 a.e("SUBI",29,0,0,1)
 a.e("JNZ",29,0,0,"s33_loop")
 a.e("HALT",6,0,0,0)
 # --- STEP 3.4 ---
 a.mark("s34_verify")
 a.e("CMPEQ",0,27,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.e("MOV",20,27,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",25,21,0,0); a.e("MOV",26,22,0,0)
 a.e("MOV",20,28,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",27,21,0,0); a.e("MOV",28,22,0,0)
 a.e("CMPEQ",0,25,27,0)
 a.e("JF",0,0,0,"s34_dig")
 a.e("CMPEQ",0,26,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.mark("s34_dig")
 a.e("CMPLT",0,25,HR["P"],0); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT",0,26,HR["P"],0); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT",0,27,HR["P"],0); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT",0,28,HR["P"],0); a.e("JF",0,0,0,"halt_verify")
 a.e("MOV",0,25,0,0); a.e("MOV",1,26,0,0); a.e("CALL",0,0,0,"ref_digest"); a.e("MOV",29,0,0,0)
 a.e("MOV",0,27,0,0); a.e("MOV",1,28,0,0); a.e("CALL",0,0,0,"ref_digest")
 a.e("CMPEQ",0,29,0,0)
 a.e("JF",0,0,0,"halt_verify")
 a.e("OUT",0,25,26,0)
 a.e("OUT",0,27,28,0)
 a.e("HALT",0,0,0,0)
 a.mark("halt_verify"); a.e("HALT",6,0,0,0)
 # --- Subroutine: stsub ---
 a.mark("stsub"); emit_step(0,0); a.e("RET",0,0,0,0)
 # --- Subroutine: pow_inv5 ---
 a.mark("pow_inv5")
 a.e("MOV",1,0,0,0); a.e("MOV",0,HR["ONE"],0,0)
 a.e("LD_C",2,0,0,HC["INV5"])
 a.mark("pi5_loop")
 a.e("CMPEQ",0,2,HR["ZERO"],0); a.e("JT",0,0,0,"pi5_done")
 a.e("AND",5,2,HR["ONE"],0); a.e("CMPEQ",0,5,HR["ZERO"],0); a.e("JT",0,0,0,"pi5_sq")
 a.e("FMUL",0,0,1,0)
 a.mark("pi5_sq")
 a.e("FMUL",1,1,1,0); a.e("SHR",2,0,0,1); a.e("JMP",0,0,0,"pi5_loop")
 a.mark("pi5_done"); a.e("RET",0,0,0,0)
 # --- Subroutine: w_to_msg (reads online-derived HR regs + public RC[0][0..1] from ROM!) ---
 a.mark("w_to_msg")
 a.e("FSUB",0,20,HR["SHIFT"],0)
 a.e("FMUL",0,0,HR["C_OPT"],0)
 a.e("CALL",0,0,0,"pow_inv5"); a.e("MOV",6,0,0,0)
 a.e("FMUL",0,6,HR["DU"],0); a.e("FADD",0,0,HR["U0"],0)
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,rc_base+0); a.e("FSUB",21,0,1,0)
 a.e("FMUL",0,6,HR["DV"],0); a.e("FADD",0,0,HR["V0"],0)
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,rc_base+1); a.e("FSUB",22,0,1,0)
 a.e("RET",0,0,0,0)
 # --- Subroutine: ref_digest (strictly LD_C + reg-reg FADD/FMUL; zero fused ROM ALU!) ---
 a.mark("ref_digest")
 a.e("LD_C",2,0,0,HC["CAP_IV"])
 for ri in range(len(RC)):
  rb=rc_base+ri*3
  a.e("LD_C",7,0,0,rb);   a.e("FADD",0,0,7,0)
  a.e("LD_C",7,0,0,rb+1); a.e("FADD",1,1,7,0)
  a.e("LD_C",7,0,0,rb+2); a.e("FADD",2,2,7,0)
  full=(ri<4 or ri>=4+ROUNDS)
  for col in (range(3) if full else range(1)):
   a.e("FMUL",6,col,col,0); a.e("FMUL",6,6,6,0); a.e("FMUL",col,6,col,0)
  for i in range(3):
   mb=mds_base+i*3
   a.e("LD_C",7,0,0,mb);   a.e("FMUL",3+i,0,7,0)
   a.e("LD_C",7,0,0,mb+1); a.e("FMUL",7,1,7,0); a.e("FADD",3+i,3+i,7,0)
   a.e("LD_C",7,0,0,mb+2); a.e("FMUL",7,2,7,0); a.e("FADD",3+i,3+i,7,0)
  a.e("MOV",0,3,0,0); a.e("MOV",1,4,0,0); a.e("MOV",2,5,0,0)
 a.e("LD_C",7,0,0,HC["WMASK"]); a.e("AND",0,0,7,0); a.e("RET",0,0,0,0)
 return a,rom,HC,HR,n_regs
def run_vm(dec_ins,rom,R,M,pc,max_ops=5000000,rand_fn=None,init_stack=None,stop_pcs=None):
 flag=False; stk=list(init_stack) if init_stack else []; ops=0; outs=[]; n=len(dec_ins)
 if rand_fn is None:
  def rand_fn(): return 0
 while ops<max_ops:
  if stop_pcs and pc in stop_pcs: return ("STOP",R,M,outs,ops,pc)
  if not 0<=pc<n: raise RuntimeError(f"bad pc {pc}")
  op,rd,rs1,rs2,im=dec_ins[pc]; ops+=OP_WEIGHT[op]
  if op=="HALT": return (f"HALT:{rd}",R,M,outs,ops,pc)
  elif op=="JNZ":
   if R[rd]!=0: pc=im; continue
  elif op=="JT":
   if flag: pc=im; continue
  elif op=="JF":
   if not flag: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL":
   assert len(stk)<4; stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_C": R[rd]=rom[im]
  elif op=="ADDI": R[rd]=(R[rd]+im)&M256
  elif op=="SUBI": R[rd]=(R[rd]-im)&M256
  elif op=="SHL": R[rd]=(R[rd]<<im)&M256
  elif op=="SHR": R[rd]=R[rd]>>im
  elif op=="RAND": R[rd]=rand_fn()&M256
  elif op=="MOV": R[rd]=R[rs1]
  elif op=="ADD": R[rd]=(R[rs1]+R[rs2])&M256
  elif op=="SUB": R[rd]=(R[rs1]-R[rs2])&M256
  elif op=="AND": R[rd]=R[rs1]&R[rs2]
  elif op=="OR": R[rd]=R[rs1]|R[rs2]
  elif op=="XOR": R[rd]=R[rs1]^R[rs2]
  elif op=="SHL_R": R[rd]=(R[rs1]<<(R[rs2]&255))&M256
  elif op=="SHR_R": R[rd]=R[rs1]>>(R[rs2]&255)
  elif op=="FADD": R[rd]=(R[rs1]+R[rs2])%P
  elif op=="FMUL": R[rd]=(R[rs1]*R[rs2])%P
  elif op=="FSUB": R[rd]=(R[rs1]-R[rs2])%P
  elif op=="CMPLT": flag=(R[rs1]<R[rs2])
  elif op=="CMPEQ": flag=(R[rs1]==R[rs2])
  elif op=="LD_MEM": R[rd]=M[R[rs1]]
  elif op=="ST_MEM": M[R[rs1]]=R[rs2]
  elif op=="OUT": outs.append((R[rs1],R[rs2]))
  else: raise RuntimeError(op)
  pc+=1
 return ("TIMEOUT",R,M,outs,ops,pc)

Q=1<<256
def _exp_pos_lb(num,den):
 m=0
 while num*2>den*(1<<m): m+=1
 xq=(num<<256)//(den*(1<<m))
 s=Q; t=Q
 for k in range(1,42):
  t=(t*xq)//(Q*k)
  s+=t
  if t==0: break
 for _ in range(m): s=(s*s)>>256
 return s
def _exp_pos_ub(num,den):
 if num==0: return Q
 m=0
 while num*2>den*(1<<m): m+=1
 denm=den*(1<<m)
 xq=(num*Q+denm-1)//denm
 s=Q; t=Q; last=0
 for k in range(1,50):
  t=(t*xq+Q*k-1)//(Q*k)
  s+=t; last=t
  if t<=2: break
 s+=2*last+64
 for _ in range(m): s=(s*s+Q-1)>>256
 return s
def _exp_neg_ub(num,den):
 lb=_exp_pos_lb(num,den)
 return (Q*Q+lb-1)//lb
def _surv_ub(m):
 return _exp_neg_ub(m*(m+1),2*P)
def _surv_lb_for_diff(m):
 num=m*(m+1)*(3*P)+m*(m+1)*(2*m+1); den=6*P*P
 ub=_exp_pos_ub(num,den)
 return (Q*Q)//ub
def _pow_ub_q(base_ub_q,exp):
 res=Q; b=base_ub_q
 while exp>0:
  if exp&1: res=(res*b+Q-1)>>256
  b=(b*b+Q-1)>>256; exp>>=1
 return res
def _pow_lb_q(base_lb_q,exp):
 res=Q; b=base_lb_q
 while exp>0:
  if exp&1: res=(res*b)>>256
  b=(b*b)>>256; exp>>=1
 return res
def _rect_band_count(w_a,w_b,lo,hi):
 def _tri(w1,w2,c):
  if c<=0: return 0
  if c>=w1+w2-1: return w1*w2
  def _f(n): return 0 if n<=0 else n*(n+1)//2
  return _f(c)-_f(c-w1)-_f(c-w2)+_f(c-w1-w2)
 return _tri(w_a,w_b,hi)-_tri(w_a,w_b,lo)
def _exact_pair_count(B,G,r_lo,r_hi,u_lo,u_hi,X):
 w_a=r_hi-r_lo; w_b=u_hi-u_lo
 c_min=r_lo+u_lo; c_max=(r_hi-1)+(u_hi-1)
 s_lo=max(0,(B-X-c_max)//G); s_hi=(B-1-c_min)//G
 tot=0
 for s in range(s_lo,s_hi+1):
  cnt=_rect_band_count(w_a,w_b,(B-X)-s*G-c_min,B-s*G-c_min)
  if cnt: tot+=(s+1)*cnt
 return tot
def _binomial_chernoff_ub(n_trials,p_num,p_den,mcap):
 M=mcap+1
 mu_num=n_trials*p_num; mu_den=p_den
 if mu_num>=M*mu_den: return Q
 ratio=(M*mu_den)/mu_num
 ln_approx=math.log(ratio)
 t_den=1<<64
 t_num=max(1,int(round(min(ln_approx,8.0)*t_den)))
 et_ub=_exp_pos_ub(t_num,t_den)
 pos_num=n_trials*(et_ub-Q)*p_num; pos_den=Q*p_den
 neg_num=t_num*M; neg_den=t_den
 if pos_num*neg_den>=neg_num*pos_den: return Q
 diff_num=neg_num*pos_den-pos_num*neg_den
 diff_den=pos_den*neg_den
 if diff_num>=256*diff_den: return _exp_neg_ub(256,1)
 return _exp_neg_ub(diff_num,diff_den)
def _lowmem_log2_cert(num,den,digits=5):
 # Exact low-memory (< 2 KiB) interval certification of log2(num/den) without pow(..., 10^5).
 # Uses 512-bit outward-rounded binary exponentiation in normalized [W, 2W) mantissas.
 scale=10**digits; W=1<<512
 e=num.bit_length()-den.bit_length()
 if e>=0:
  x_lb=(num*W)//(den<<e); x_ub=(num*W+(den<<e)-1)//(den<<e)
 else:
  x_lb=((num<<(-e))*W)//den; x_ub=((num<<(-e))*W+den-1)//den
 while x_lb>=2*W: x_lb>>=1; x_ub=(x_ub+1)>>1; e+=1
 while x_lb<W: x_lb<<=1; x_ub<<=1; e-=1
 def _mpow(m,exp,up):
  rm=W; rs=0; bm=m; bs=0; n=exp
  while n>0:
   if n&1:
    rm=(rm*bm+(W-1 if up else 0))>>512; rs+=bs
    if rm>=2*W: rm=(rm+(1 if up else 0))>>1; rs+=1
   n>>=1
   if n>0:
    bm=(bm*bm+(W-1 if up else 0))>>512; bs*=2
    if bm>=2*W: bm=(bm+(1 if up else 0))>>1; bs+=1
  return rm,rs
 _,sh_lb=_mpow(x_lb,scale,False)
 ub_m,sh_ub=_mpow(x_ub,scale,True)
 # (num/den)^scale <= (ub_m/W) * 2^(e*scale + sh_ub) < 2^(e*scale + sh_ub + 1)
 k_hi=e*scale+sh_ub+(0 if ub_m<=W else 1)
 k_lo=e*scale+sh_lb
 assert k_lo<k_hi or ub_m<=W
 return k_hi,f"{k_hi//scale}.{k_hi%scale:0{digits}d}",k_lo,f"{k_lo//scale}.{k_lo%scale:0{digits}d}"
def _exact_log2_str(num,den,digits=15):
 with decimal.localcontext() as ctx:
  ctx.prec=100
  v=(decimal.Decimal(num)/decimal.Decimal(den)).ln()/decimal.Decimal(2).ln()
  return f"{v:.{digits}f}"
def _cert_dec_ub(num,den,digits=15):
 s=10**digits; v=(num*s+den-1)//den
 return f"{v//s}.{v%s:0{digits}d}"
def _cert_dec_lb(num,den,digits=15):
 s=10**digits; v=(num*s)//den
 return f"{v//s}.{v%s:0{digits}d}"
def plan_and_cert(S,vm_stats,K=K_DEFAULT,me_final=256,mr_final=32,mu_final=32):
 step_ops=S["step_ops"]
 code_len=vm_stats["code_len"]
 rom_len=vm_stats["rom_len"]
 n_regs=vm_stats["n_regs"]
 code_b=code_len*4
 reg_b=n_regs*32
 const_b=rom_len*32
 ram_b=4*32+4*32+32+64  # 4 stack + 4 scratch + 1 SP word + 64 B explicit PC & flag reservation
 out_b=OUT_BUF_B  # 4 x 256-bit retained collision output words (two OUT instructions)
 ckpt_b=K*32
 avail=MEM_CAP_BYTES-(code_b+reg_b+const_b+ram_b+out_b+ckpt_b)
 assert avail>0,f"RAM overflow avail={avail}"
 n_tagw=(avail-32)//32  # reduce n_tagw by 3 words vs v6; enforce spare_b in [32, 63] B after OUT_BUF
 MCAP=n_tagw*4
 k_bits=(K-1).bit_length()
 tag_bits=64-k_bits
 total_b=code_b+reg_b+const_b+ram_b+out_b+ckpt_b+n_tagw*32
 spare_b=MEM_CAP_BYTES-total_b
 assert out_b==128 and total_b<=MEM_CAP_BYTES and spare_b>=0,f"out_b={out_b} total_b={total_b} spare_b={spare_b}<0"
 def find_alpha_mcap(mc,tgt=16.0):
  lo,hi=1.0,float(mc)
  for _ in range(80):
   mid=0.5*(lo+hi)
   if mc*math.log(mc/mid)-(mc-mid)>=tgt: lo=mid
   else: hi=mid
  return lo
 alpha_f=find_alpha_mcap(MCAP,16.0)
 p_sqrt=math.isqrt(P)
 _ec={'n_eval_coarse':0,'n_eval_fine':0,'max_slices':0,'max_s_iters':0,'max_int_bits':0}
 def eval_budget(b_units_1e9,M_E=128,M_R=16,M_U=16,alpha_frac=0.99999):
  if M_E==128: _ec['n_eval_coarse']+=1
  else: _ec['n_eval_fine']+=1
  g_b=(b_units_1e9*p_sqrt)//(10**9*K*V_DS)
  assert g_b>=1
  G=g_b*V_DS
  B=K*G
  B_blocks=K*g_b
  n_S=B_blocks*K_DS
  alpha_t=int(alpha_f*alpha_frac)
  DELTA=(alpha_t*P)//n_S
  assert 1<=DELTA<(1<<146)
  mask_bits=DELTA.bit_length()
  MASK_AND=1<<mask_bits
  assert DELTA<MASK_AND
  e_ov=_binomial_chernoff_ub(n_S,DELTA,P,MCAP)
  bkt_max=(DELTA+(1<<tag_bits)-1)>>tag_bits
  pairs=(MCAP*(MCAP-1))//2
  e_tag=(pairs*bkt_max*Q+DELTA-1)//DELTA
  e_steps_v=(20*P+DELTA-1)//DELTA
  E_cap=e_steps_v*V_DS
  R32_CAP=(E_cap+G-1)//G+2
  one_m_th=((P-DELTA)*Q+P-1)//P
  one_m_th_lb=((P-DELTA)*Q)//P
  e_rcap=_pow_ub_q(one_m_th,max(1,e_steps_v-K_DS))
  e_c1=(B*Q+DELTA-1)//DELTA
  q_k_ub=_pow_ub_q(one_m_th,K_DS)
  denom_k=Q-q_k_ub
  e_c2=(B*Q*Q+P*denom_k-1)//(P*denom_k)
  e_cyc=e_c1+e_c2
  b_top=254-mask_bits
  # Total-variation martingale bound per 3-word triple (handles without-replacement & within-block dependence):
  # Each draw removes at most 3*B elements from F_p and p-2^254 elements lie >= 2^254.
  p3_num=(7**b_top)*P+3*(3*B+P-(1<<254))*(8**b_top)
  p3_den=(8**b_top)*P
  mu_h3=(2*B_blocks*p3_num+p3_den-1)//p3_den
  # H3_CAP = 2 * mu_h3 (100% slack): pre-T <= 1.5*mu_h3 (Chernoff < exp(-256));
  # post-T [T, min(B, T+E_cap)] for L > 10^9 uses per-lap t=1 Chernoff (40*mu_r + 500 -> <= 0.12*mu_h3 < 0.5*mu_h3).
  H3_CAP=2*mu_h3+10000
  e_h3_pre=_binomial_chernoff_ub(2*B_blocks,p3_num,p3_den,mu_h3+(mu_h3//2))
  q_lap_max=(E_cap//(10**9))+2
  post_triples=2*((E_cap//V_DS)+2)+2*q_lap_max
  post_cap=40*((post_triples*p3_num+p3_den-1)//p3_den)+500*q_lap_max
  assert post_cap<=(mu_h3//2),f"post_cap={post_cap} > mu_h3/2={mu_h3//2}"
  # Union bound over q_lap_max laps * exp(-500) <= q_lap_max * exp(-256) (conservative cap)
  e_h3_post=q_lap_max*_exp_neg_ub(256,1)
  e_h3=e_h3_pre+e_h3_post
  e_short_h3=((10**9)*B*Q+P-1)//P
  e_rand=((3**256)*Q+(4**256)-1)//(4**256)
  e_mu0=(B*Q+P-1)//P
  e_misc=e_h3+e_short_h3+e_rand+e_mu0
  # Term A (L > E_cap, q = 1): exact coupled (r_L, r_mu, E_1) pure-integer Q256 bound!
  # With r_mu = (mu-1) mod G, r_L = L mod G, E_1 = q_e*G + r_e:
  #   S_31 = (r_mu + r_e + 1) mod G, n_p = q_e + 1 + 1[r_mu + r_e + 1 >= G],
  #   S_32 = n_p * r_L, 2*S_33 = 2*(r_mu + 1), block tail <= V_DS.
  # Slices [m0*V_DS, m_nxt*V_DS) split at multiples of G; ndiv sums full triangle (incl. 31|L),
  # and div adds only max(0, p_s_d - p_s_n) over 31|L (exact: p_s_d - p_s_n <= max(0, p_s_d - p_s_n)).
  surv_B=_surv_ub(B)
  X_gmax=E_cap+(E_cap//G+6)*G+V_DS
  assert X_gmax<B
  sb_step=max(1,X_gmax//128)
  sb_tab=[_surv_ub(B-min(X_gmax,(k+1)*sb_step)) for k in range(129)]
  def get_sb(x): return sb_tab[min(128,x//sb_step)]
  step_m=max(1,e_steps_v//M_E)
  g_r=(G+M_R-1)//M_R; g_u=(G+M_U-1)//M_U
  rs=[(a*g_r,min(G,(a+1)*g_r)) for a in range(M_R)]
  us=[(b*g_u,min(G,(b+1)*g_u)) for b in range(M_U)]
  eb_n=0; eb_d=0; _slc=0
  m0=0
  while m0<e_steps_v:
   m1=min(e_steps_v,m0+step_m)
   while m0<m1:
    e_lo=m0*V_DS; qe=e_lo//G
    m_lim=((qe+1)*G+V_DS-1)//V_DS
    m_nxt=min(m1,m_lim)
    if m_nxt<=m0: m_nxt=m0+1
    e_hi=m_nxt*V_DS-1; qe_hi=e_hi//G
    p_ub0=_pow_ub_q(one_m_th,m0); p_lb1=_pow_lb_q(one_m_th_lb,m_nxt)
    p_s_n=((p_ub0-p_lb1)*P+(P-e_steps_v)-1)//(P-e_steps_v)
    p_ub0d=_pow_ub_q(one_m_th,K_DS*m0); p_lb1d=_pow_lb_q(one_m_th_lb,K_DS*m_nxt)
    p_s_d=((p_ub0d-p_lb1d)*P+(P-K_DS*e_steps_v)-1)//(P-K_DS*e_steps_v)
    p_d_ex=max(0,p_s_d-p_s_n)
    x_sl_max=e_hi+G+(qe_hi+2)*G+2*G+V_DS
    assert x_sl_max<=X_gmax
    sb_sl=get_sb(x_sl_max)
    if qe!=qe_hi:
     cnt=_exact_pair_count(B,G,0,G,0,G,x_sl_max)
     eb_n+=(p_s_n*((cnt*sb_sl+P-1)//P)+Q-1)>>256
    else:
     re_lo=e_lo-qe*G; re_hi=e_hi-qe*G
     sl_sum=0
     for u_lo,u_hi in us:
      min_s=u_lo+re_lo+1; max_s=(u_hi-1)+re_hi+1
      if max_s<G:
       base_x=e_hi+max_s+2*u_hi+V_DS; np_=qe+1
      elif min_s>=G:
       base_x=e_hi+(max_s-G)+2*u_hi+V_DS; np_=qe+2
      else:
       u_c1=min(u_hi-1,G-2-re_lo)
       x1=e_hi+min(u_c1+re_hi+1,G-1)+2*(u_c1+1)+V_DS
       x2=e_hi+(max_s-G)+2*u_hi+V_DS
       base_x=max(x1,x2); np_=qe+2
      for r_lo,r_hi in rs:
       sl_sum+=_exact_pair_count(B,G,r_lo,r_hi,u_lo,u_hi,base_x+np_*(r_hi-1))
     eb_n+=(p_s_n*((sl_sum*sb_sl+P-1)//P)+Q-1)>>256
    if p_d_ex>0:
     eb_d+=(p_d_ex*((B*((x_sl_max+V_DS-1)//V_DS)*sb_sl+P-1)//P)+Q-1)>>256
    _slc+=1; m0=m_nxt
  if M_E>128:
   if _slc>_ec['max_slices']: _ec['max_slices']=_slc
   _sc=(X_gmax+2*G)//G+2
   if _sc>_ec['max_s_iters']: _ec['max_s_iters']=_sc
   _mb=max(B.bit_length(),DELTA.bit_length(),p3_num.bit_length(),p3_den.bit_length(),mu_h3.bit_length(),q_lap_max.bit_length(),126+269+p3_num.bit_length()+2)
   if _mb>_ec['max_int_bits']: _ec['max_int_bits']=_mb
  e_bud_A=eb_n+eb_d
  # Term B (L <= E_cap, q >= 1): deterministic X <= 2*E_1 + 5*G + 31.
  h_e=(E_cap+M_E-1)//M_E
  X0_b=2*h_e+5*G+V_DS
  e_bud_B=(X0_b*E_cap*Q+P-1)//P
  prev_Xb=X0_b
  for j in range(1,M_E):
   e_lo=j*h_e; e_hi=min(E_cap,(j+1)*h_e)
   cur_Xb=2*e_hi+5*G+V_DS
   p_tail=_pow_ub_q(one_m_th,e_lo//V_DS)
   e_bud_B+=(p_tail*((cur_Xb-prev_Xb)*E_cap*Q+P-1)//P+Q-1)>>256
   prev_Xb=cur_Xb
  e_fail_tot=surv_B+e_bud_A+e_bud_B+e_ov+e_tag+e_cyc+e_rcap+e_misc
  p_succ_lb=Q-e_fail_tot
  walk_ops=B_blocks*vm_stats["w31_prim"]
  h3_ops=vm_stats["h3w_prim"]*(H3_CAP+1)
  dp_ops=(MCAP+1)*(vm_stats["dp_scan_per_word"]*n_tagw+vm_stats["dp_insert_fixed"])
  r_s31=G; r_s32=R32_CAP*G; r_s33=G
  rec_ex_ops=(vm_stats["s31_per_iter"]*r_s31+vm_stats["s32_per_iter"]*r_s32+
              vm_stats["s32_probe_ov"]*R32_CAP+vm_stats["s33_per_iter"]*r_s33)
  # Exact fixed_ops: Phase-0 step preload (4*nc + 32) + zeroing + RAND(256*8) + outer loop + mul/div + w_to_msg (2*6600) + 2*ref_digest (2*5000) + margin
  fixed_ops=(vm_stats["p0_derive_ops"]+50000+4*len(S["cs"])+64+8*(K+n_tagw+4)+256*10+16*K+6000+8*K+2*6800+2*5200+100000)
  total_ops=walk_ops+h3_ops+dp_ops+rec_ex_ops+fixed_ops+PREP_OPS
  assert total_ops-(walk_ops+h3_ops+dp_ops+rec_ex_ops+fixed_ops)==PREP_OPS==(1<<50)
  C_ref=216+21*ROUNDS
  time_int,time_str,time_lo_int,time_lo_str=_lowmem_log2_cert(total_ops,C_ref,5)
  _,prep_str,_,_=_lowmem_log2_cert(PREP_OPS,C_ref,2)
  return dict(
   rounds=ROUNDS,C_ref=C_ref,step_ops=step_ops,K=K,g_b=g_b,G=G,B_blocks=B_blocks,B=B,
   n_tagw=n_tagw,MCAP=MCAP,k_bits=k_bits,tag_bits=tag_bits,DELTA=DELTA,mask_bits=mask_bits,
   MASK_AND=MASK_AND,H3_CAP=H3_CAP,R32_CAP=R32_CAP,E_cap=E_cap,
   M_E=M_E,M_R=M_R,M_U=M_U,n_regs=n_regs,
   code_len=code_len,code_b=code_b,rom_len=rom_len,const_b=const_b,reg_b=reg_b,ram_b=ram_b,
   out_b=out_b,ckpt_b=ckpt_b,tag_b=n_tagw*32,total_b=total_b,spare_b=spare_b,
   p_succ_lb_q=p_succ_lb,p_succ_lb_dec=_cert_dec_lb(p_succ_lb,Q,15),
   surv_B=_cert_dec_ub(surv_B,Q,12),e_bud_A=_cert_dec_ub(e_bud_A,Q,12),
   e_bud_A_ndiv=_cert_dec_ub(eb_n,Q,12),e_bud_A_div_ex=_cert_dec_ub(eb_d,Q,12),
   e_bud_B=_cert_dec_ub(e_bud_B,Q,12),e_ov=_cert_dec_ub(e_ov,Q,12),
   e_tag=_cert_dec_ub(e_tag,Q,12),e_cyc=_cert_dec_ub(e_cyc,Q,12),
   e_rcap=_cert_dec_ub(e_rcap,Q,12),e_misc=_cert_dec_ub(e_misc,Q,12),
   p3_plus_dec=f"{p3_num/p3_den:.6e}",
   walk_ops=walk_ops,h3_ops=h3_ops,dp_ops=dp_ops,rec_ex_ops=rec_ex_ops,
   fixed_ops=fixed_ops,prep_ops=PREP_OPS,total_ops=total_ops,
   eff_ops_per_step=total_ops/B,time_log2_int=time_int,time_log2=time_str,
   time_log2_lb=time_lo_str,time_log2_exact=_exact_log2_str(total_ops,C_ref,15),
   prep_log2=prep_str,b_units_1e9=b_units_1e9,
  )
 target_q=(39000001*Q+100000000-1)//100000000
 c2_f=-2.0*math.log(0.61)
 est_b=int(math.sqrt(c2_f)*(1.0+1.5*(K_DS/alpha_f)+2.0/K+1.5e-5)*1e9)
 lo=est_b-300000; hi=est_b+300000
 while eval_budget(hi,128,16,16)["p_succ_lb_q"]<target_q: hi+=100000
 while hi-lo>500:
  mid=(lo+hi)//2
  if eval_budget(mid,128,16,16)["p_succ_lb_q"]>=target_q: hi=mid
  else: lo=mid+1
 # Polish bisection at final resolution (M_E=256, M_R=32, M_U=32) for tight P_succ margin + fast runtime!
 phi=hi; plo=hi-60000
 while eval_budget(plo,me_final,mr_final,mu_final)["p_succ_lb_q"]>=target_q:
  phi=plo; plo-=40000
 while phi-plo>1000:
  mid=(plo+phi)//2
  if eval_budget(mid,me_final,mr_final,mu_final)["p_succ_lb_q"]>=target_q: phi=mid
  else: plo=mid+1
 best=eval_budget(phi,me_final,mr_final,mu_final)
 assert best["p_succ_lb_q"]>=target_q
 assert best["p_succ_lb_q"]>=(39*Q+99)//100
 _LAST_EVAL_COUNTS.clear(); _LAST_EVAL_COUNTS.update(_ec)
 return best
def measure_vm_stats(S,K=K_DEFAULT):
 dummy=dict(K=K,G=100,g_b=100,B=K*100*V_DS,MCAP=16,n_tagw=4,DELTA=1<<144,MASK_AND=1<<145,
            H3_CAP=10,R32_CAP=10,tag_bits=50,k_bits=14)
 a1=AsmCount()
 _,_,_,_,_=build_vm(S,dummy,a1)
 a2=AsmStream(a1.lbl,a1.pc)
 _,rom,HC,HR,n_regs=build_vm(S,dummy,a2)
 assert a2.pc==a1.pc
 lbl=a1.lbl; n_ins=a1.pc; bv=_BufView(a2.buf)
 def _sw(lo,hi): return sum(OP_WEIGHT[bv[pc][0]] for pc in range(lo,hi))
 dp_scan_per_word=_sw(lbl["dp_scan_w"],lbl["dp_insert"])
 dp_insert_fixed=_sw(lbl["dp_insert"],lbl["dp_match"])+_sw(lbl["dp_hit"],lbl["dp_scan_w"])
 # Exact executed primitive weights per Phase-3 iteration (excluding unreachable HALT exits):
 # s31_loop: non-HALT instructions + RET(5) for stsub
 s31_per_iter=sum(OP_WEIGHT[bv[pc][0]] for pc in range(lbl["s31_loop"],lbl["s31_found"]) if bv[pc][0]!="HALT")+OP_WEIGHT["RET"]
 # s32_inner: inlined step(26,26), zero CALL/RET/MOV
 s32_per_iter=_sw(lbl["s32_inner"],lbl["s32_step"])+_sw(lbl["s32_step_end"],lbl["s32_cmp"])
 assert _sw(lbl["s32_step"],lbl["s32_step_end"])==S["step_ops"]
 # s32_probe_ov: s32_outer..s32_inner + exit(CMPEQ,JT) + s32_cmp loop-back (non-HALT)
 s32_probe_ov=(_sw(lbl["s32_outer"],lbl["s32_inner"])+_sw(lbl["s32_inner"],lbl["s32_inner"]+2)+
               sum(OP_WEIGHT[bv[pc][0]] for pc in range(lbl["s32_cmp"],lbl["s33_entry"]) if bv[pc][0]!="HALT"))
 # s33_loop: non-HALT instructions + 2*RET(5) for 2 stsub calls
 s33_per_iter=sum(OP_WEIGHT[bv[pc][0]] for pc in range(lbl["s33_loop"],lbl["s34_verify"]) if bv[pc][0]!="HALT")+2*OP_WEIGHT["RET"]
 # Measure exact online Phase-0a derive primitive op count starting from ALL-ZERO MEM (streaming decode)!
 n_m0=max(K+4,_p0_mem_need(len(S["cs"]),ROUNDS)+16)
 st0,_,_,_,p0_der_ops,_=run_vm(bv,rom,[0]*n_regs,[0]*n_m0,lbl["entry"],max_ops=100000000,stop_pcs={lbl["p0_load_cs"]})
 assert st0=="STOP",f"p0_derive failed: {st0}"
 w31_len=lbl["walk_31_end"]-lbl["walk_31"]
 w31_prim=_sw(lbl["walk_31"],lbl["walk_31_end"])
 assert w31_len==31*S["step_ops"]+10 and w31_prim==31*S["step_ops"]+11,(w31_len,w31_prim)
 h3w0_len=lbl["h3w_1"]-lbl["h3w_0"]
 h3w1_len=lbl["halt_h3cap"]-lbl["h3w_1"]
 h3w0_prim=_sw(lbl["h3w_0"],lbl["h3w_1"])
 h3w1_prim=_sw(lbl["h3w_1"],lbl["halt_h3cap"])
 assert h3w0_len==22 and h3w1_len==22 and h3w0_prim==37 and h3w1_prim==37,(h3w0_len,h3w1_len,h3w0_prim,h3w1_prim)
 return dict(code_len=n_ins,rom_len=len(rom),n_regs=n_regs,dp_scan_per_word=dp_scan_per_word,
             dp_insert_fixed=dp_insert_fixed,s31_per_iter=s31_per_iter,
             s32_per_iter=s32_per_iter,s32_probe_ov=s32_probe_ov,s33_per_iter=s33_per_iter,
             w31_len=w31_len,w31_prim=w31_prim,h3w_len=h3w0_len,h3w_prim=h3w0_prim,
             p0_derive_ops=p0_der_ops)


_LAST_EVAL_COUNTS = {}

def alt_model_sensitivity(plan, stats):
 """Alternative-model sensitivity under a stricter von-Neumann bytecode-interpreter model.

 Under orchard-field-ram-v2 (matching reference denominator C(r) = 216 + 21*r),
 native instruction dispatch and PC increment are part of the RAM machine model,
 NOT data-RAM 256-bit load/store operations; fixed program code_b = 4 * code_len
 IS billed inside memory_includes["code"] within 1,048,576 B.
 This helper reports sensitivity if a stricter interpreter billed instruction
 fetches from data RAM and explicit decode ops.
 """
 C_ref = int(plan["C_ref"])
 total_ops = int(plan["total_ops"])
 B_blocks = int(plan["B_blocks"])
 H3_CAP = int(plan["H3_CAP"])
 MCAP = int(plan["MCAP"])
 n_tagw = int(plan["n_tagw"])
 G = int(plan["G"])
 R32_CAP = int(plan["R32_CAP"])
 w31_len = int(stats["w31_len"])
 w31_prim = int(stats["w31_prim"])
 fetch_8way = (w31_len + 7) // 8
 def _row(label, extra_ops, extra_per_blk_note):
  tot = total_ops + extra_ops
  _, hi_s, _, _ = _lowmem_log2_cert(tot, C_ref, 5)
  ex = _exact_log2_str(tot, C_ref, 15)
  with decimal.localcontext() as ctx:
   ctx.prec = 80
   delta = (decimal.Decimal(tot) / decimal.Decimal(total_ops)).ln() / decimal.Decimal(2).ln()
   delta_s = f"{delta:+.6f}"
  return {
   "model": label,
   "extra_per_walk31": extra_per_blk_note,
   "extra_ops": str(extra_ops),
   "total_ops": str(tot),
   "time_log2": hi_s,
   "time_log2_exact": ex,
   "delta_bits": delta_s,
  }
 # Non-walk Phase 1-3 instruction counts for completeness (conservative upper bounds).
 h3_fetch = ((int(stats["h3w_len"]) + 7) // 8) * (H3_CAP + 1)
 dp_fetch = (MCAP + 1) * (((int(stats["dp_scan_per_word"]) * n_tagw + int(stats["dp_insert_fixed"])) + 7) // 8)
 st_ops = int(plan["step_ops"])
 p3_instr_ub = G * ((st_ops + int(stats["s31_per_iter"])) + R32_CAP * (st_ops + int(stats["s32_per_iter"])) + (2 * st_ops + int(stats["s33_per_iter"]))) + R32_CAP * int(stats["s32_probe_ov"])
 p3_fetch = (p3_instr_ub + 7) // 8
 rows = [
  _row("native_orchard_field_ram_v2_claimed", 0, "0 (matches C(r) denominator)"),
  _row("alt_walk31_8way_fetch_only", B_blocks * fetch_8way, f"+{fetch_8way} loads (ceil({w31_len}/8))"),
  _row("alt_walk31_8way_fetch_plus_2decode", B_blocks * (fetch_8way + 2 * w31_len), f"+{fetch_8way} loads + {2*w31_len} shift/mask"),
  _row("alt_walk31_unpacked_1fetch_per_instr", B_blocks * w31_len, f"+{w31_len} loads (1 per 32-bit instr)"),
 ]
 extra_nonwalk_8way = h3_fetch + dp_fetch + p3_fetch
 tot_all = total_ops + B_blocks * fetch_8way + extra_nonwalk_8way
 _, hi_all, _, _ = _lowmem_log2_cert(tot_all, C_ref, 5)
 return {
  "w31_len": w31_len,
  "w31_prim": w31_prim,
  "fetch_8way_per_walk31": fetch_8way,
  "h3_extra_8way_ops": str(h3_fetch),
  "dp_extra_8way_ops": str(dp_fetch),
  "p3_extra_8way_ops": str(p3_fetch),
  "all_blocks_8way_time_log2_upper": hi_all,
  "rows": rows,
 }

def cert_prep_ops(S, plan, stats, eval_counts=None):
 """Explicit finite primitive-op upper bound for ALL offline preprocessing steps.

 Uses software multiprecision bounds over 256-bit RAM words (NO native 256x256 integer mul
 assumed):
   - L-limb add/sub/cmp/shift-by-1: <= 4 * L word ops
   - 256x256->512 shift-and-add mul: <= 3200 * L^2 (M_WORD(L))
   - (2L)-limb by L-limb restoring bit-by-bit div: <= 8192 * L^2 (D_WORD(L))
   - Field inversion/pow mod 254-bit P: <= 254 sq + 254 mul + loop <= 2560 prims (F_POW)
 Every loop bound and integer limb bound is checked with an explicit assert.
 """
 assert ROUNDS <= 64
 assert P.bit_length() == 255
 assert pow(5, (P - 1) // 2, P) == P - 1, "gen=5 must be quadratic non-residue mod P"
 nc = len(S["cs"])
 code_len = int(stats["code_len"])
 rom_len = int(stats["rom_len"])
 M_E = int(plan["M_E"])
 M_R = int(plan["M_R"])
 M_U = int(plan["M_U"])
 R32_CAP = int(plan["R32_CAP"])
 B = int(plan["B"])
 DELTA = int(plan["DELTA"])
 G = int(plan["G"])
 E_cap = int(plan["E_cap"])
 e_steps_v = (E_cap + V_DS - 1) // V_DS
 assert code_len <= 262144
 assert B.bit_length() <= 129
 assert DELTA.bit_length() <= 146
 assert G.bit_length() <= 116
 assert E_cap.bit_length() <= 120
 assert e_steps_v.bit_length() <= 115
 def M_WORD(L): return 3200 * L * L
 def D_WORD(L): return 8192 * L * L
 def A_WORD(L): return 4 * L
 F_POW = 2560          # 254 sq + 254 mul + 254*6 loop/bit/mask + reduction slack
 GCD_STEP = D_WORD(1) + A_WORD(1)
 EXT_GCD = 512 * (D_WORD(1) + M_WORD(1) + A_WORD(1))  # Lame bound < 390 steps < 512
 # (a) _load_rc_mds(): JSON scan + hex parse + range checks for RC and MDS
 n_hex = 3 * (4 + ROUNDS + 4) + 9
 raw_json_chars = len(RC_JSON) + len(MDS_JSON)
 ops_a = raw_json_chars * 8 + n_hex * (64 * 16 + D_WORD(1)) + 1024
 # (b) derive(): bypass line, rp0/r60, ROUNDS sparse partial steps, symbolic monomial pull_m,
 #     cands search (up to 32 + 4*ROUNDS candidates, worst-case _nroot on ALL), final pull,
 #     make_step_ops(0,0) + make_step_ops(26,26), and cs_sha (SHA-256).
 n_cands = 32 + 4 * ROUNDS
 nroot_max = (
  512 * GCD_STEP + F_POW + 1 * F_POW + F_POW  # gcd + Euler criterion (gen=5 QNR) + zb
  + 12 * (2 * F_POW + 32 * (32 * 4 + 32 * F_POW + 16))  # at most 12 halvings (g <= 4096)
  + EXT_GCD + 7 * F_POW + 16 * D_WORD(1)      # e3 + at most 7 div-by-3 (3^8 > 4096)
 )
 ops_b_bypass = 64 * (F_POW + 4) + 128 * A_WORD(1)
 ops_b_rp = ROUNDS * (18 * F_POW + 36) + 64
 ops_b_sparse = ROUNDS * (F_POW + 96 * (A_WORD(1) + 4) + 48 * 4)
 ops_b_sym = (16 * ROUNDS + 120) * (F_POW + 16 * A_WORD(1) + 32)
 ops_b_cands = n_cands * (F_POW + 512 * GCD_STEP + EXT_GCD + 2 * F_POW + nroot_max + 2 * D_WORD(1) + 64)
 ops_b_final = (16 * ROUNDS + 120) * (F_POW + 16)
 ops_b_emit = 2 * int(S["step_ops"]) * 48 + nc * 64
 cs_sha_bytes = nc * 72 + 16
 cs_sha_blocks = (cs_sha_bytes + 64) // 55
 ops_b_sha = cs_sha_blocks * 4096
 ops_b = ops_b_bypass + ops_b_rp + ops_b_sparse + ops_b_sym + ops_b_cands + ops_b_final + ops_b_emit + ops_b_sha
 # (c) measure_vm_stats(): two-pass AsmCount + AsmStream (enc+dec+4B store), _sw scans,
 #     and Phase-0a VM run (exact weighted ops p0_derive_ops * 64 simulator dispatch factor).
 p0_der_ops = int(stats["p0_derive_ops"])
 ops_c = 2 * code_len * 64 + 2 * code_len * 32 + p0_der_ops * 64 + 16384
 # (d) plan_and_cert(): find_alpha_mcap (80 float64 iters), isqrt(P), coarse + fine eval_budget,
 #     _lowmem_log2_cert (2 calls, 512-bit mantissa L<=5), _exact_log2_str (prec=100, L<=2).
 L_MAX = 6  # >= 1536 bits; covers max observed intermediate <= 1026 bits (verified below).
 max_p3_bits = 3 * max(0, 254 - int(plan["mask_bits"])) + 255 + 2
 assert max_p3_bits <= 600
 max_chernoff_bits = 126 + 269 + max_p3_bits + 2  # n_trials * (et_ub-Q) * p3_num
 assert max_chernoff_bits <= 1050 < L_MAX * 256
 assert 514 + 514 <= L_MAX * 256  # _lowmem_log2_cert rm * bm
 n_eval_coarse_cap = 40  # <= 16 ramp + 13 bisection + 1
 n_eval_fine_cap = 20    # <= 10 ramp + 7 bisection + 1
 if eval_counts is not None:
  assert eval_counts["n_eval_coarse"] <= n_eval_coarse_cap, eval_counts
  assert eval_counts["n_eval_fine"] <= n_eval_fine_cap, eval_counts
  assert eval_counts["max_int_bits"] <= L_MAX * 256, eval_counts
 def _eval_budget_ops(me, mr, mu, check_slices=False):
  exp_lb_ops = 42 * (M_WORD(3) + D_WORD(3) + A_WORD(3)) + 10 * M_WORD(3)
  exp_ub_ops = 50 * (M_WORD(3) + D_WORD(3) + A_WORD(3)) + 12 * M_WORD(3)
  exp_neg_ops = exp_lb_ops + D_WORD(3)
  pow_q_ops = 120 * 2 * (M_WORD(3) + A_WORD(3))
  chernoff_ops = 64 * 4 * (M_WORD(L_MAX) + D_WORD(L_MAX)) + exp_ub_ops + exp_neg_ops
  scalar_ops = 2 * chernoff_ops + 8 * pow_q_ops + 130 * (exp_neg_ops + 4 * M_WORD(2)) + 64 * D_WORD(L_MAX)
  # Term A slice count: at most me + (E_cap // G + 2) + 2 splits at multiples of G.
  slices_cap = me + R32_CAP + 4
  # In _exact_pair_count: s_hi - s_lo + 1 <= X_gmax // G + 2 <= 2 * R32_CAP + 8.
  s_iters_cap = 2 * R32_CAP + 8
  if check_slices and eval_counts is not None:
   assert eval_counts["max_slices"] <= slices_cap, (eval_counts["max_slices"], slices_cap)
   assert eval_counts["max_s_iters"] <= s_iters_cap, (eval_counts["max_s_iters"], s_iters_cap)
  # Per s-iter: _rect_band_count calls _tri twice, each calling _f four times:
  # _f(n) = n*(n+1)//2 where n <= 2*G < 2^117 (L=1 limb), right shift by 1.
  rect_ops = 8 * (M_WORD(1) + 2 * A_WORD(1)) + 32 * A_WORD(1)
  pair_call_ops = s_iters_cap * rect_ops + 16 * (D_WORD(1) + A_WORD(1))
  slice_overhead = 4 * pow_q_ops + 16 * (M_WORD(L_MAX) + D_WORD(L_MAX)) + mr * mu * 16
  term_a_ops = slices_cap * (slice_overhead + mr * mu * pair_call_ops)
  term_b_ops = me * (pow_q_ops + 16 * (M_WORD(L_MAX) + D_WORD(L_MAX)))
  return scalar_ops + term_a_ops + term_b_ops
 ops_d_misc = 80 * 4096 + 24 * (D_WORD(1) + A_WORD(1))
 ops_d_coarse = n_eval_coarse_cap * _eval_budget_ops(128, 16, 16, check_slices=False)
 ops_d_fine = n_eval_fine_cap * _eval_budget_ops(M_E, M_R, M_U, check_slices=True)
 ops_d_log2 = 2 * (18 * 2 * (M_WORD(5) + A_WORD(5)) + 8 * D_WORD(5)) + 5000 * M_WORD(3)
 ops_d = ops_d_misc + ops_d_coarse + ops_d_fine + ops_d_log2
 # (e) Final two-pass streaming assembly (AsmCount + AsmStream) with final params
 ops_e = 2 * code_len * 64 + rom_len * 16
 raw_sum = ops_a + ops_b + ops_c + ops_d + ops_e
 safety_factor = 2
 prep_ops_derived = safety_factor * raw_sum
 assert prep_ops_derived <= PREP_OPS == (1 << 50), f"prep_ops_derived={prep_ops_derived} > 2^50"
 _, der_log2, _, _ = _lowmem_log2_cert(prep_ops_derived, 1, 2)
 _, der_norm_log2, _, _ = _lowmem_log2_cert(prep_ops_derived, int(plan["C_ref"]), 2)
 headroom_x = PREP_OPS / prep_ops_derived
 return {
  "prep_ops_cap": PREP_OPS,
  "prep_ops_derived": prep_ops_derived,
  "prep_ops_derived_log2_raw": der_log2,
  "prep_ops_derived_log2_norm": der_norm_log2,
  "headroom_factor": round(headroom_x, 2),
  "safety_factor": safety_factor,
  "L_max": L_MAX,
  "m_word_256": M_WORD(1),
  "d_word_256": D_WORD(1),
  "f_pow_bound": F_POW,
  "n_eval_coarse_cap": n_eval_coarse_cap,
  "n_eval_fine_cap": n_eval_fine_cap,
  "eval_counts_measured": dict(eval_counts) if eval_counts is not None else None,
  "components": {
   "a_load_rc_mds": ops_a,
   "b_derive": ops_b,
   "c_measure_vm_stats": ops_c,
   "d_plan_and_cert": ops_d,
   "d_coarse_eval": ops_d_coarse,
   "d_fine_eval": ops_d_fine,
   "e_final_streaming_asm": ops_e,
   "raw_sum": raw_sum,
  },
 }

def cert_offline_mem(S, plan):
 """Explicit finite offline preprocessing memory budget in bytes (<= 1,048,576 B).

 Accounts for every offline algorithmic data structure across Phases 1-4 using
 32 B per abstract 256-bit orchard-field-ram-v2 word plus generous descriptor/metadata
 allowances, AND transparently includes the on-disk script size of rho_r<R>.py.
 Host CPython interpreter/test-harness runtime RSS is explicitly outside the abstract
 orchard-field-ram-v2 program state; tracemalloc is retained strictly as a secondary
 corroborating measurement.
 """
 WORD_B = 32
 HDR_B = 32
 nc = len(S["cs"])
 code_len = int(plan["code_len"])
 rom_len = int(plan["rom_len"])
 n_regs = int(plan["n_regs"])
 K = int(plan["K"])
 M_R = int(plan["M_R"])
 M_U = int(plan["M_U"])
 script_bytes = os.path.getsize(__file__) if ("__file__" in globals() and os.path.isfile(__file__)) else 131072
 assert script_bytes <= 131072, f"script_bytes={script_bytes} > 131072"
 rc_json_b = len(RC_JSON) + len(MDS_JSON)
 rc_mds_b = (len(RC) * 3 + 9) * (WORD_B + HDR_B)
 # Phase 1: _load_rc_mds()
 p1_b = rc_json_b * 2 + rc_mds_b + 4096
 # Phase 2: derive() peak (includes 2 simultaneous step_00 lists + sp/sps/cands/cs/cm + sha buf)
 p2_sp_b = (22 * ROUNDS + 48) * (WORD_B + HDR_B)
 p2_cands_b = (32 + 4 * ROUNDS) * (2 * WORD_B + 96)
 p2_cs_cm_b = nc * (WORD_B + HDR_B + 96)
 p2_step_lists_b = 2 * int(S["step_ops"]) * 128
 p2_sha_scratch_b = nc * 72 + 16384
 p2_b = rc_mds_b + p2_sp_b + p2_cands_b + p2_cs_cm_b + p2_step_lists_b + p2_sha_scratch_b
 # Phase 3: measure_vm_stats() peak (S retained + AsmCount.lbl + AsmStream.buf + _BufView + rom + R + M)
 s_retained_b = (nc + 5 * ROUNDS + 36) * (WORD_B + HDR_B) + 8192
 p3_lbl_b = 256 * 256  # <= 256 labels (actual <= 116)
 p3_rom_b = rom_len * (WORD_B + HDR_B)
 p3_hc_hr_b = (rom_len + n_regs) * 64
 p3_code_buf_b = code_len * 4 + 1024  # AsmStream.buf + _BufView
 p3_vm_R_b = n_regs * (WORD_B + HDR_B)
 p3_n_m0 = max(K + 4, _p0_mem_need(nc, ROUNDS) + 16)
 p3_vm_M_b = p3_n_m0 * WORD_B  # raw 256-bit RAM words (Phase 0a only touches _p0_mem_need words)
 p3_scratch_b = 16384
 p3_b = s_retained_b + p3_lbl_b + p3_rom_b + p3_hc_hr_b + p3_code_buf_b + p3_vm_R_b + p3_vm_M_b + p3_scratch_b
 # Phase 4: plan_and_cert() peak
 p4_sb_tab_b = 129 * (WORD_B + HDR_B)
 p4_rs_us_b = (M_R + M_U) * 64
 p4_q256_scalars_b = 128 * 6 * WORD_B
 p4_plan_dict_b = 32768
 p4_b = s_retained_b + p4_sb_tab_b + p4_rs_us_b + p4_q256_scalars_b + p4_plan_dict_b
 algo_peak_b = max(p1_b, p2_b, p3_b, p4_b)
 total_b = algo_peak_b + script_bytes
 assert total_b <= MEM_CAP_BYTES, f"offline_mem_derived_b={total_b} > {MEM_CAP_BYTES}"
 return {
  "cap_bytes": MEM_CAP_BYTES,
  "algorithm_working_state_b": algo_peak_b,
  "script_bytes": script_bytes,
  "offline_mem_derived_b": total_b,
  "headroom_b": MEM_CAP_BYTES - total_b,
  "p0_touched_words": _p0_mem_need(nc, ROUNDS),
  "p0_allocated_words": p3_n_m0,
  "phases": {
   "p1_load_rc_mds_b": p1_b,
   "p2_derive_b": p2_b,
   "p3_measure_vm_stats_b": p3_b,
   "p4_plan_and_cert_b": p4_b,
  },
  "p3_breakdown": {
   "s_retained_b": s_retained_b,
   "lbl_cap_b": p3_lbl_b,
   "rom_b": p3_rom_b,
   "hc_hr_b": p3_hc_hr_b,
   "code_buf_b": p3_code_buf_b,
   "vm_R_b": p3_vm_R_b,
   "vm_M_raw32_b": p3_vm_M_b,
   "scratch_b": p3_scratch_b,
  },
  "scope_note": "Abstract orchard-field-ram-v2 working state (32 B/256-bit word + generous struct/dict caps) plus on-disk rho script bytes; excludes host CPython interpreter/test-harness runtime RSS.",
 }

def run_selftest(S,plan,stats_cur):
 params=dict(K=plan["K"],G=plan["G"],g_b=plan["g_b"],B=plan["B"],
  MCAP=plan["MCAP"],n_tagw=plan["n_tagw"],DELTA=plan["DELTA"],MASK_AND=plan["MASK_AND"],
  H3_CAP=plan["H3_CAP"],R32_CAP=plan["R32_CAP"],tag_bits=plan["tag_bits"],k_bits=plan["k_bits"])
 ws_a,rom,HC,HR,n_regs=build_vm(S,params)
 ws=ws_a.asm(); d=[dec(w) for w in ws]; lbl=ws_a.lbl
 assert len(ws)==plan["code_len"] and len(rom)==plan["rom_len"] and n_regs==plan["n_regs"]
 assert int(plan["total_ops"])-(int(plan["walk_ops"])+int(plan["h3_ops"])+int(plan["dp_ops"])+int(plan["rec_ex_ops"])+int(plan["fixed_ops"]))==PREP_OPS==(1<<50)
 assert len(rom)==3*len(RC)+9+32,f"rom_len={len(rom)}"
 assert plan["out_b"]==OUT_BUF_B==128 and plan["spare_b"]>=0
 _pc=cert_prep_ops(S,plan,stats_cur,_LAST_EVAL_COUNTS if _LAST_EVAL_COUNTS else None)
 _om=cert_offline_mem(S,plan)
 _am=alt_model_sensitivity(plan,stats_cur)
 assert _pc["prep_ops_derived"]<=PREP_OPS==(1<<50)
 assert _om["offline_mem_derived_b"]<=MEM_CAP_BYTES
 assert _am["fetch_8way_per_walk31"]==(stats_cur["w31_len"]+7)//8
 assert _am["rows"][0]["time_log2"]==plan["time_log2"]
 assert len(ws)*4+len(rom)*32+n_regs*32+352+OUT_BUF_B+(plan["K"]+plan["n_tagw"])*32==plan["total_b"]<=MEM_CAP_BYTES
 # Confirm ZERO fused ROM-operand ALU opcodes anywhere in disassembled VM!
 for pc,(orig,dw) in enumerate(zip(ws_a.ins,d)):
  op,rd,rs1,rs2,im=orig
  assert op in ("LD_C","HALT","JNZ","JT","JF","JMP","CALL","RET","ADDI","SUBI","SHL","SHR","RAND") or op in ("MOV","ADD","SUB","AND","OR","XOR","SHL_R","SHR_R","FADD","FMUL","FSUB","CMPLT","CMPEQ","LD_MEM","ST_MEM","OUT")
  assert dw==(op,rd,rs1,rs2,lbl[im] if isinstance(im,str) else im)
 # Helper: build register state mirroring post-Phase-0 online derivation
 # Confirm ROM holds ZERO derived step constants and ZERO derived algebraic scalars!
 # (du == MDS[0][1] is literally a public organizer MDS entry; check non-MDS/non-RC tail separately!)
 rom_set=set(rom); rom_tail=set(rom[len(RC)*3+9:])
 assert all(c not in rom_set for c in S["cs"]),"step constant leaked into ROM"
 for dv_ in (S["c_opt"],S["shift"],S["U0"],S["V0"],S["dv"],S["OUT"]):
  assert dv_ not in rom_set,"derived scalar leaked into ROM"
 assert S["du"] not in rom_tail,"du leaked into ROM parameter tail"
 def make_boot_R(p_dict):
  R=[0]*n_regs
  for i,v in enumerate(S["cs"]): R[CBASE+i]=v
  for nm,val in [("ZERO",0),("ONE",1),("P",P),("MASK_AND",p_dict["MASK_AND"]),("DELTA",p_dict["DELTA"]),
                 ("H3_CAP",p_dict["H3_CAP"]),("K_REG",p_dict["K"]),("MCAP",p_dict["MCAP"]),
                 ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<p_dict["tag_bits"])-1),
                 ("MASK_K",(1<<p_dict["k_bits"])-1),("K_BITS",p_dict["k_bits"]),
                 ("M1_SHIFT",192),("G_BLKS",p_dict["g_b"]),("G_STEPS",p_dict["G"]),("B_STEPS",p_dict["B"]),
                 ("SHIFT",S["shift"]),("C_OPT",S["c_opt"]),("DU",S["du"]),("U0",S["U0"]),
                 ("DV",S["dv"]),("V0",S["V0"])]:
   R[HR[nm]]=val
  return R
 # 6 full-width stsub parity checks against full ref_digest
 rng=random.Random(1337+ROUNDS)
 for _ in range(6):
  Wp=rng.randrange(P); nk,rho=S["w2m"](Wp)
  assert (S["ev"](Wp)*S["OUT"])%P==ref_digest(nk,rho)
  R=make_boot_R(params); R[0]=Wp
  st,R,_,_,ops,_=run_vm(d,rom,R,[0]*4,lbl["stsub"],init_stack=[lbl["halt_verify"]],stop_pcs={lbl["halt_verify"]})
  assert st=="STOP" and ops==S["step_ops"]+OP_WEIGHT["RET"] and (R[0]*S["OUT"])%P==ref_digest(nk,rho)
 # walk_31 block exact op count check (no-hit path)
 pn=dict(params,MASK_AND=0); Rw=make_boot_R(pn); Rw[0]=rng.randrange(P); Rw[13]=1
 st,Rw,_,_,wops,_=run_vm(d,rom,Rw,[0]*4,lbl["walk_31"],stop_pcs={lbl["walk_31_end"]})
 assert st=="STOP" and wops==31*S["step_ops"]+11==stats_cur["w31_prim"]
 # w_to_msg & ref_digest VM parity + measure exact w_to_msg/ref_digest op counts!
 wt_p=dict(K=16,G=31,g_b=1,B=496,MCAP=32,n_tagw=8,DELTA=1<<10,MASK_AND=1<<11,
           H3_CAP=256,R32_CAP=32,tag_bits=58,k_bits=6,WMASK=(1<<10)-1,WMODE=1)
 wt_a,wt_rom,wt_HC,wt_HR,wt_nr=build_vm(S,wt_p)
 wt_d=[dec(w) for w in wt_a.asm()]
 max_w2m=0; max_ref=0
 for _ in range(8):
  Wp=rng.randrange(P); nk,rho=S["w2m"](Wp)
  Rm=make_boot_R(wt_p); Rm[20]=Wp
  st,Rm,_,_,ow,_=run_vm(wt_d,wt_rom,Rm,[0]*4,wt_a.lbl["w_to_msg"],init_stack=[wt_a.lbl["halt_verify"]],stop_pcs={wt_a.lbl["halt_verify"]})
  assert st=="STOP" and (Rm[21],Rm[22])==(nk,rho); max_w2m=max(max_w2m,ow)
  Rd=make_boot_R(wt_p); Rd[0]=nk; Rd[1]=rho
  st,Rd,_,_,or_,_=run_vm(wt_d,wt_rom,Rd,[0]*4,wt_a.lbl["ref_digest"],init_stack=[wt_a.lbl["halt_verify"]],stop_pcs={wt_a.lbl["halt_verify"]})
  assert st=="STOP" and Rd[0]==(ref_digest(nk,rho)&((1<<10)-1)); max_ref=max(max_ref,or_)
 assert 2*max_w2m<=2*6800 and 2*max_ref<=2*5200,(max_w2m,max_ref)
 # Full Phase-0 online derive -> preload -> zero -> RAND -> walk_31 from STRICTLY ALL-ZERO MEM!
 sp_r=[rng.randrange(P) for _ in range(4)]; ri=[0]
 def rf(): v=sp_r[ri[0]%len(sp_r)]; ri[0]+=1; return v
 n_tw_p0=max(320,_p0_mem_need(len(S["cs"]),ROUNDS))
 p0_p=dict(K=16,G=31,g_b=1,B=496,MCAP=n_tw_p0*4,n_tagw=n_tw_p0,DELTA=1<<10,MASK_AND=1<<11,
           H3_CAP=512,R32_CAP=32,tag_bits=58,k_bits=6,WMASK=(1<<10)-1,WMODE=1)
 p0_a,p0_rom,p0_HC,p0_HR,p0_nr=build_vm(S,p0_p); p0_d=[dec(w) for w in p0_a.asm()]
 M_z0=[0]*(p0_p["K"]+p0_p["n_tagw"]+4)
 st_z,R_z,M_z,_,ops_z,_=run_vm(p0_d,p0_rom,[0]*p0_nr,M_z0,p0_a.lbl["entry"],max_ops=100000000,rand_fn=rf,stop_pcs={p0_a.lbl["p0_rand"]})
 assert st_z=="STOP"
 assert all(R_z[CBASE+i]==v for i,v in enumerate(S["cs"])),"online-derived step const mismatch"
 assert (R_z[p0_HR["SHIFT"]],R_z[p0_HR["C_OPT"]],R_z[p0_HR["DU"]],R_z[p0_HR["U0"]],R_z[p0_HR["DV"]],R_z[p0_HR["V0"]],R_z[p0_HR["OUT_SCALE"]])==(S["shift"],S["c_opt"],S["du"],S["U0"],S["dv"],S["V0"],S["OUT"])
 assert all(x==0 for x in M_z),"scratch RAM not wiped by p0_zero"
 st,R_t,M_t,outs,ops_t,_=run_vm(p0_d,p0_rom,R_z,M_z,p0_a.lbl["p0_rand"],max_ops=2000000,rand_fn=rf)
 assert M_t[0]==sp_r[0] and all(x==0 for x in M_t[p0_p["K"]+p0_p["n_tagw"]:])
 assert st in ("HALT:0","HALT:1","HALT:2","HALT:3","HALT:4","HALT:7","HALT:8"),f"unexpected {st}"
 # Marginal Phase-3 op-count checks (real stsub, zero hooks; assert charged >= measured!)
 x0_m=rng.randrange(P); xs_m=[x0_m]
 for _ in range(6): xs_m.append(S["ev"](xs_m[-1]))
 m_s31=[]
 for nn in (1,2,5):
  Rm_=make_boot_R(params); Rm_[0]=x0_m; Rm_[18]=nn+2; Rm_[25]=xs_m[nn]; Rm_[29]=nn+2
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*4,lbl["s31_loop"],max_ops=100000,stop_pcs={lbl["s31_found"]})
  assert st_=="STOP"; m_s31.append(op_)
 d_s31=(m_s31[2]-m_s31[1])//3
 assert m_s31[1]-m_s31[0]==d_s31 and d_s31==S["step_ops"]+stats_cur["s31_per_iter"],(d_s31,S["step_ops"]+stats_cur["s31_per_iter"])
 m_s32=[]
 for nn in (1,2,5):
  Rm_=make_boot_R(params); Rm_[18]=nn+2; Rm_[26]=x0_m; Rm_[29]=nn
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*4,lbl["s32_inner"],max_ops=100000,stop_pcs={lbl["s32_cmp"]})
  assert st_=="STOP"; m_s32.append(op_)
 d_s32=(m_s32[2]-m_s32[1])//3
 assert m_s32[1]-m_s32[0]==d_s32 and d_s32==S["step_ops"]+stats_cur["s32_per_iter"],(d_s32,S["step_ops"]+stats_cur["s32_per_iter"])
 m_s33=[]
 for nn in (1,2,5):
  Rm_=make_boot_R(params); Rm_[18]=2*nn+4; Rm_[25]=x0_m; Rm_[26]=(x0_m+1)%P; Rm_[29]=nn
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*4,lbl["s33_loop"],max_ops=100000)
  assert st_=="HALT:6"; m_s33.append(op_)
 d_s33=(m_s33[2]-m_s33[1])//3
 assert m_s33[1]-m_s33[0]==d_s33 and d_s33==2*S["step_ops"]+stats_cur["s33_per_iter"],(d_s33,2*S["step_ops"]+stats_cur["s33_per_iter"])
 m_p=[]
 for nn in (1,2,3):
  Rm_=make_boot_R(params); Rm_[21]=0; Rm_[22]=nn+2; Rm_[23]=nn-1; Rm_[24]=0
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*(nn+2),lbl["s32_outer"],max_ops=100000)
  assert st_=="HALT:4"; m_p.append(op_)
 d_p=m_p[2]-m_p[1]
 assert m_p[1]-m_p[0]==d_p and d_p==stats_cur["s32_probe_ov"],(d_p,stats_cur["s32_probe_ov"])
 # Synthetic rho recovery (6 cases + mu==0 + false-tag) through real VM bytecode
 def _sim_rec(tp,M_,R_,fmap,stop_lbl=None):
  pc=tp["a"].lbl["dp_hit"]; stk=[tp["a"].lbl["halt_verify"]]; fl=False; oc=0
  stp=tp["a"].lbl["stsub"]; s32p=tp["a"].lbl["s32_step"]; s32e=tp["a"].lbl["s32_step_end"]; td=tp["d"]; trom=tp["rom"]; verp=tp["a"].lbl[stop_lbl] if stop_lbl else -1
  while oc<200000:
   if pc==stp: R_[0]=fmap[R_[0]]; pc=stk.pop(); continue
   if pc==s32p: R_[26]=fmap[R_[26]]; pc=s32e; continue
   if pc==verp: return "STOP",R_
   op,rd,rs1,rs2,im=td[pc]; oc+=1
   if op=="HALT": return f"HALT:{rd}",R_
   elif op=="JNZ":
    if R_[rd]!=0: pc=im; continue
   elif op=="JT":
    if fl: pc=im; continue
   elif op=="JF":
    if not fl: pc=im; continue
   elif op=="JMP": pc=im; continue
   elif op=="CALL": stk.append(pc+1); pc=im; continue
   elif op=="RET": pc=stk.pop(); continue
   elif op=="LD_C": R_[rd]=trom[im]
   elif op=="ADDI": R_[rd]=(R_[rd]+im)&M256
   elif op=="SUBI": R_[rd]=(R_[rd]-im)&M256
   elif op=="SHL": R_[rd]=(R_[rd]<<im)&M256
   elif op=="SHR": R_[rd]=R_[rd]>>im
   elif op=="MOV": R_[rd]=R_[rs1]
   elif op=="ADD": R_[rd]=(R_[rs1]+R_[rs2])&M256
   elif op=="SUB": R_[rd]=(R_[rs1]-R_[rs2])&M256
   elif op=="AND": R_[rd]=R_[rs1]&R_[rs2]
   elif op=="OR": R_[rd]=R_[rs1]|R_[rs2]
   elif op=="SHL_R": R_[rd]=(R_[rs1]<<(R_[rs2]&255))&M256
   elif op=="SHR_R": R_[rd]=R_[rs1]>>(R_[rs2]&255)
   elif op=="CMPLT": fl=(R_[rs1]<R_[rs2])
   elif op=="CMPEQ": fl=(R_[rs1]==R_[rs2])
   elif op=="LD_MEM": R_[rd]=M_[R_[rs1]]
   elif op=="ST_MEM": M_[R_[rs1]]=R_[rs2]
   else: raise RuntimeError(op)
   pc+=1
  return "TIMEOUT",R_
 rec_ok=0
 G_=31; K_=32; B_=K_*G_
 tp_d=dict(K=K_,G=G_,g_b=1,B=B_,MCAP=8,n_tagw=2,DELTA=1<<10,MASK_AND=1<<11,H3_CAP=256,R32_CAP=32,tag_bits=58,k_bits=6)
 ta,trom,thc,thr,tnr=build_vm(S,tp_d); tpack=dict(a=ta,d=[dec(w) for w in ta.asm()],rom=trom)
 def _boot_t():
  R=[0]*tnr
  for i,v in enumerate(S["cs"]): R[CBASE+i]=v
  for nm,val in [("ZERO",0),("ONE",1),("P",P),("MASK_AND",tp_d["MASK_AND"]),("DELTA",tp_d["DELTA"]),
                 ("H3_CAP",tp_d["H3_CAP"]),("K_REG",K_),("MCAP",8),("MASK_ENTRY",(1<<64)-1),
                 ("MASK_TAG",(1<<58)-1),("MASK_K",63),("K_BITS",6),("M1_SHIFT",192),
                 ("G_BLKS",1),("G_STEPS",G_),("B_STEPS",B_),
                 ("SHIFT",S["shift"]),("C_OPT",S["c_opt"]),("DU",S["du"]),("U0",S["U0"]),
                 ("DV",S["dv"]),("V0",S["V0"])]: R[thr[nm]]=val
  return R
 for (mu,L) in ((1,5),(17,31),(35,12),(63,40),(100,19),(31,7)):
  t1=mu+(L%7 if L>7 else 0); t2=t1+L
  r2=random.Random(1000+mu*97+L); seq=[r2.randrange(1,1<<30) for _ in range(mu+L)]
  fmap={seq[i]:seq[i+1] for i in range(mu+L-1)}; fmap[seq[mu+L-1]]=seq[mu]
  xat=lambda t,s=seq,m=mu,l=L: s[t] if t<m+l else s[m+((t-m)%l)]
  M_=[0]*(K_+6)
  for kk in range(K_): M_[kk]=xat(kk*G_)
  M_[K_]=((xat(t1)&((1<<58)-1))<<6)|(t1//G_)
  R_=_boot_t(); R_[12]=t2//G_; R_[13]=1; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=t2%31; R_[20]=xat(t2)
  res,R_=_sim_rec(tpack,M_,R_,fmap,"s34_verify")
  assert res=="STOP" and R_[27]!=R_[28] and fmap[R_[27]]==fmap[R_[28]]==seq[mu]
  rec_ok+=1
 r2=random.Random(999); seq=[r2.randrange(1,1<<30) for _ in range(12)]
 fmap={seq[i]:seq[i+1] for i in range(11)}; fmap[seq[11]]=seq[0]
 M_=[0]*(K_+6)
 for kk in range(K_): M_[kk]=seq[(kk*G_)%12]
 M_[K_]=((seq[5]&((1<<58)-1))<<6)|0
 R_=_boot_t(); R_[12]=0; R_[13]=1; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=17; R_[20]=seq[5]
 res,_=_sim_rec(tpack,M_,R_,fmap); assert res=="HALT:4"
 M_=[0]*(K_+6)
 for kk in range(K_): M_[kk]=seq[(kk*G_)%12]
 M_[K_]=((999999&((1<<58)-1))<<6)|0
 R_=_boot_t(); R_[12]=1; R_[13]=1; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=1; R_[20]=999999
 res,_=_sim_rec(tpack,M_,R_,fmap); assert res=="HALT:2"
 return dict(round_trip_words=len(ws),step_parity=6,walk31_ops=wops,w2m_ref_parity=8,
             max_w2m_ops=max_w2m,max_ref_ops=max_ref,recovery_cases=rec_ok,
             mu0_abort_ok=True,false_tag_abort_ok=True,zero_boot_mem=True,p0_derive_ops=ops_z,p0_preload_zero_exit=st,
             marg_s31=d_s31,marg_s32=d_s32,marg_s33=d_s33,marg_s32_probe=d_p,
             fused_rom_alu_ops=0,composite_op_expanded=True,w31_prim=stats_cur["w31_prim"],h3w_prim=stats_cur["h3w_prim"],
             prep_ops_derived=_pc["prep_ops_derived"],offline_mem_derived_b=_om["offline_mem_derived_b"],
             alt_walk31_8way_time_log2=_am["rows"][1]["time_log2"])
def main():
 tracemalloc.start()
 _rc_t,_mds_t=_load_rc_mds(); assert len(_rc_t)==len(RC) and len(_mds_t)==3
 S=derive(); stats=measure_vm_stats(S,K_DEFAULT); plan=plan_and_cert(S,stats,K_DEFAULT)
 _,off_peak=tracemalloc.get_traced_memory(); tracemalloc.stop()
 assert off_peak<=MEM_CAP_BYTES,f"offline peak {off_peak} > 1 MiB"
 prep_cert=cert_prep_ops(S,plan,stats,_LAST_EVAL_COUNTS)
 off_mem_cert=cert_offline_mem(S,plan)
 alt_sens=alt_model_sensitivity(plan,stats)
 if "--plan" in sys.argv:
  out={k:str(v) if isinstance(v,int) and v>10**18 else v for k,v in plan.items()}
  out.update(vm_stats=stats,cs_sha256=S["cs_sha"],target_one=S["target_one"],
             n_fmul=S["n_fmul"],n_fadd=S["n_fadd"],n_consts=len(S["cs"]),
             offline_plan_peak_bytes=off_peak,
             prep_ops_cert=prep_cert,offline_mem_cert=off_mem_cert,
             alt_model_sensitivity=alt_sens)
  print(json.dumps(out,indent=2,sort_keys=True))
 if "--selftest" in sys.argv:
  sr=run_selftest(S,plan,stats)
  print("SELFTEST_OK",json.dumps(sr,sort_keys=True))
 if "--listing" in sys.argv:
  for i,ins in enumerate(S["step_fn"](0,0)):
   print(f"{i:4d} {ins[0]:5s} R{ins[1]} R{ins[2]} R{ins[3]}")
if __name__=="__main__": main()
```
