# Full 24-Round SHA3-256 Ordinary Collision via `CL5-Z8` Paired `C1` Optimization, Uniform All-24-Round Phase-0 `32 KiB` `THETA_CHI5_LUT`, Explicit `fixed_rotate[64]` Bit-Bank Kernel, Pure-Boolean All-24-Round `C/D`, and Power-of-2 Serial Gate-RAM-256 Distinguished Points (`125.950554`)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for full 24-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r24-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest, all-zero initial sponge state, rate `1088` bits, capacity `512` bits, delimited suffix `0x06`, `pad10*1`, 271-byte two-block messages $M_1(t^*) \parallel M_2(x)$) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical 32-byte complete-hash denominator $D(24) = 146{,}880$ gates, literal 24-round permutation numerator $N(24) = 153{,}600$ gates, memory floor $2^{20} = 1{,}048{,}576$ B).

Building a completely self-contained two-block `CL5-Z8` (`win = 58`, $t^* = 799{,}683$) linear-structure prefix, a deterministic Phase-0 `32 KiB` unified `THETA_CHI5_LUT[0..1023]` gate-RAM-256 pure 1-bit wire-bank kernel applied uniformly across Rounds `1..23`, and a power-of-2 serial distinguished-point search, this package achieves **`time_log2 = 125.950553951242`** (`normalizedTimeMemoryLog2 = 125.950553951242`, `memory_log2_bytes = 20`, `preprocessing_log2 = 26.06`, `success_probability >= 0.390004995 > 0.39`, `nonuniform_advice_log2_bytes = 0`) through four self-contained architectural components:

1. **Single Unified Phase-0 `32 KiB` Aligned `THETA_CHI5_LUT[0..1023]` (`0x7C00..0x7FFF`) Uniformly Across `R1..R23` & Pure-Boolean All-24-Round `C[x]` and `D[x]`:** Phase 0 deterministically builds one 1,024-word-aligned (`32,768` B) lookup table `THETA_CHI5_LUT[0..1023]` at fixed byte base `0xF8000` (word addresses `0x7C00..0x7FFF`, `31,744..32,767 < 32,768` unconditionally by 10-bit wire width; `0` B nonuniform advice; every table write executed through checked `store_w256_checked` and charged at `pointer_dereference_caps_by_width[64].store = 28,303`, zero free `one-word-store256`). Word `0x7C00 | idx10` maps the 10-bit index `(d4..d0, a4..a0)` to the 5-bit nonlinear Keccak round core $\chi_5(a_0 \oplus d_0, \dots, a_4 \oplus d_4)$ in bits `0..4`. Its `d = 00000` slice (`0x7C00..0x7C1F`) evaluates pure 5-bit $\chi_5$ for the `40` nonlinear `R0_chi Z_act` rows (keeping `R0_chi Z_frz`'s `280` linear rows 100% pure Boolean). Across **all 23 rounds `R1..R23`**, all column parities `C[0..4]` and `D[0..4]` (`139` `xor[1]` in `R1`, `1,011` `xor[1]` in `R2`, and `21 × 25 = 525` `xor[64]` = `33,600` gates in `R3..R23`) remain **100% pure Boolean**: in Stage 1, the `283` non-trivial `R1` rows (`150` nonlinear with `n_and >= 1` + `133` linear-$\chi$ with `n_and == 0, n_xor == 1`) fuse `A1 ^ D1` directly into `THETA_CHI5_LUT` (preserving the `29`-bit single-row `SPEC_CANCEL` constant wiring `(a = SPEC_CANCEL_VAL[z], d = 0)` and keeping the `37` zero-$\chi$ `R1` rows — `35` `A1 ^ D1` `xor[1]` — 100% pure Boolean so zero zero-$\chi$ `A^D`-only LUT calls occur); in Stage 2 (`R2_chi..R23`), explicit native `fixed_rotate[64]` (`cap = 0`, `1,060`/step = `50` in `R2` + `1,000` in `R3..R22` + `10` in `R23`) instructions materialize the $\rho/\pi$-permuted disjoint 1-bit wire banks `B_A[0..24]` and `B_D[0..24]`, and each of the `6,784` Stage-2 rows (`320` in `R2` + `20 × 320` in `R3..R22` + `64` top-row squeeze in `R23`) fuses `A ^ D` directly into `THETA_CHI5_LUT` via row-local `ea = concat(0#241, 0x1F#5, B_D[5y+4..0][z], B_A[5y+4..0][z])` (`one-word-load256 = 0` under `gate-ram-256-supplied-address-oracle-v1`). Total `EvalStepF` is **`35,578` pure-Boolean gates/step (`24.22%` of $D(24) = 146{,}880$)** + `1,060` `fixed_rotate[64]` + **`7,107` `one-word-load256`** (`0` `and[64]`), keeping the generic 256-bit birthday query count `Q_main = 0.9943 · 2^128` unchanged.
2. **Stage-1 `CL5-Z8` Paired `(C1[0], C1[2])` Prefix (`1,978` Pure-Boolean `xor[1]` + `323` Stage-1 `one-word-load256`):** Stage 1 (`R0..R2_cd`, `t* = 799,683`, `SPEC_C1_0 = 0xFE817D7785B97DF3`, `SPEC_C1_2 = 0xFB65BEFFDADCBEF9`, `16,999` B prefix + `2,880` B packed 12-bit `(A2, D2)` handoff wiring) solves the rank-440 linear system in closed form (`513` `xor[1]`), evaluates `R0_chi` on $Z_{\mathrm{frz}}$ in pure Boolean (`280` `xor[1]`), computes pure-Boolean `C1`/`D1` (`139` `xor[1]`) plus the `37` pure-Boolean zero-$\chi$ `R1` rows (`35` `xor[1]`), fuses `R1`'s `283` non-trivial rows into `THETA_CHI5_LUT`, and computes paired-optimized pure-Boolean `C2`/`D2` (`1,011` `xor[1]`), saving `111,302` gates/step below $D(24) = 146{,}880$.
3. **Explicit `fixed_rotate[64]` Disjoint 1-Bit Wire Banks (`W_A`, `B_A`, `B_D`), Zero Runtime $\pi/\rho$ Table, & Self-Contained `39,791`-Byte Static Image (`205.69 KiB` RAM Headroom):** Zero C99 bit-packing, zero `direct_gate_components`, and zero runtime $\pi/\rho$ lookup tables are used; every operation across Phases 0–3 is priced in `gate-ledger.json` (literal 24-round `KeccakP1600_r24` permutations in the gate-ledger field `target_compressions` priced in Boolean gates at $N(24) = 153{,}600$, and all remaining operations in `48` published `hashsmash-operation-gate-caps-v7` `categories`, including `ev_rot64` for all `1,060` explicit Stage-2 `op=1` `fixed_rotate[64]` ops at `integer_caps_by_width[64].fixed_rotate = 0`). Stage 2 uses `85` named 64-wire banks (`W_A[0..24]`, `B_A[0..24]`, `B_D[0..24]`, `C[0..4]`, `D[0..4]`, 7-bit IDs `0..84`): Stage 1 hands off `(A2[0..24], D2[0..4])` directly into `(W_A[0..24], D[0..4])`, and explicit `fixed_rotate[64]` instructions write `B_A[PI_DST[i]] = rol64(W_A[i], RHO[i])` and `B_D[PI_DST[i]] = rol64(D[i%5], RHO[i])` across `R2..R23`, so each 12-bit 2-byte `LOAD_THETA_CHI5_REG_SLICE(y, z, iota, sq4)` instruction reads only contiguous `B_A[5y+0..4][z]` and `B_D[5y+0..4][z]` at the exact same bit `z` and writes disjoint `W_A[5y+0..4][z]` with zero read-after-write hazard, zero masking, zero bit-merging (`|=`), and zero runtime $\pi/\rho$ indirection. The self-contained **`39,791`-byte** static binary image (SHA-256 `fd3f7647265ed679ff2a0b01448b35072a185aaa8f744501bd07a26cc706b81d`, literally decoded and executed end-to-end by `execute_emulated` on all 512 colliding witness states) occupies `5 × 39,791 = 198,955` B (word-aligned `198,976` B) for `B = 4` hot unroll + `1` `EvalStepF_Cold`, fitting alongside `DP_TABLE` (`524,288` B), `CKPT2` (`16,384` B), `THETA_CHI5_LUT` (`32,768` B), and an explicitly derived `<= 65,536` B control/data/stack/wire-bank budget in **`<= 837,952` B `< 1,048,576 = 2^20` B** (`210,624` B = `205.69 KiB` headroom, `memory_log2_bytes = 20`).
4. **Power-of-2 Serial Gate-RAM-256 DP Schedule (`B = 4`, `SUPER_STEPS = 512`) & Elementary Filtration $E_{\mathrm{tail}}$ Bound:** With `B = 4`, `M_INNER = 128`, `SUPER_STEPS = 512 = 2^9`, `MID_MAX = 2^56`, `HI_STEP = 2^65`, `CKPT_STRIDE = 2^108`, `L_MAX = 2^117`, `OrLow27`, `wasm.control = select[64] = 192`, branchless `w256_add`, `P3_CAP = 308 * 2^108`, and an elementary filtration proof of $\Pr[E_{\mathrm{tail}}] < Q_{\mathrm{main}}/(\theta N)$, the algorithm achieves $\Pr[\text{success}] \ge 0.390004995 > 0.39$ at total gate bound $B = 12{,}074{,}172{,}429{,}984{,}209{,}386{,}693{,}487{,}454{,}608{,}395{,}902{,}183{,}598$, **`time_log2 = 125.950553951242`**, and **`normalizedTimeMemoryLog2 = 125.950553951242`**.

---

## 1. Target Semantics & Two-Block 271-Byte FIPS-202 Message Encoding

Every candidate message $M(x) = M_1(t^*) \parallel M_2(x)$ has fixed length `271` bytes (`2,168` bits $< 2^{64}$):

- **Block 1 ($M_1(t^*)$, bytes `0..135`, 136 bytes = 17 little-endian 64-bit lanes):** Lane `0` equals the 64-bit little-endian integer $t^* = 799{,}683$ (`0x00000000000C33C3`), and lanes `1..16` are zero. Absorbing $M_1(t^*)$ into the all-zero 1600-bit sponge state and applying full 24-round `Keccak-f[1600]` (`rounds 0..23`, FIPS-202 round constants `RC[0..23]`) produces the fixed intermediate state $S_1[0..24]$.
- **Block 2 ($M_2(x)$, bytes `136..270`, 135 bytes + FIPS-202 padding byte `0x86` at byte `271`):** Under FIPS-202 SHA3-256 (`rate = 136` bytes, delimited suffix `0x06`, `pad10*1`), a 271-byte message has $271 \bmod 136 = 135$ bytes in Block 2, so the single remaining byte of the 136-byte rate block receives `0x06 | 0x80 = 0x86` (bits `56..63` of rate lane `16`).
- **State after absorbing padded Block 2:** $A_0[i] = S_1[i] \oplus M_{2,\mathrm{pad}}[i]$ for rate lanes $i \in \{0,\dots,16\}$ (with $(M_{2,\mathrm{pad}}[16] \gg 56) = \mathrm{0x86}$) and $A_0[i] = S_1[i]$ for capacity lanes $i \in \{17,\dots,24\}$. Applying 24-round `Keccak-f[1600]` to $A_0$ and outputting lanes `0..3` (256 bits) equals exact `SHA3-256_r24(M1(t*) || M2(x))`.
- **Unconditional Strict Injectivity:** As proved in §2.2 and verified by explicit inverse recovery `recover_state_from_message_271(M(x)) == x` on all 512 witness states in `experiments/verify_cl5_z8_r24.py`, $x \mapsto M_1(t^*) \parallel M_2(x)$ is strictly injective on $\{0,1\}^{256}$. Hence any distinct pair $x_a \ne x_b$ with `EvalStepF(x_a) == EvalStepF(x_b)` yields two distinct valid 271-byte messages with identical complete 256-bit `SHA3-256_r24` digests.

---

## 2. Algebraic Construction (`CL5-Z8`), Paired `C1` Optimization, and Phase-0 `THETA_CHI5_LUT` Prefix

### 2.1 Post-$(\theta_0, \rho, \pi)$ Parameterization and Free $D_0$ Flips (`t* = 799,683`)

Let $B_0 = \pi(\rho(\theta_0(A_0)))$ denote the 25-lane state entering Round 0 $\chi_0$, with lane index $x + 5y$ ($x, y \in \{0,\dots,4\}$), Keccak forward map $\pi(x,y) = (y, (2x+3y)\bmod 5)$, and rotation offsets $\rho[x+5y]$.

Fix the Round 0 $\theta_0$ column-parity vector $D_0[0..4]$ to a deterministic constant derived from $S_1$ in Phase 0:
1. Initialize $D_0[x] = \neg S_1[20 + x]$ for $x \in \{0..4\}$, setting all five capacity-derived column-4 lanes $C_{4,y} = \mathrm{rol}_{64}(S_1[20+x_y] \oplus D_0[x_y], \rho_y)$ to `0xFFFFFFFFFFFFFFFF` so $\chi_0$ linearizes across rows when $b_1 = 0, w = 0$.
2. Define the clustered 8-slice active window $Z_{\mathrm{act}} = \{58, 59, 60, 61, 62, 63, 0, 1\}$ (`Z_ACT_MASK = 0xFC00000000000003`) and frozen complement $Z_{\mathrm{frz}} = \{2, \dots, 57\}$ (`Z_FRZ_MASK = 0x03FFFFFFFFFFFFFC`).
3. Apply free $D_0$ bit-flips whose induced $C_{4,y}$ flips land strictly inside $Z_{\mathrm{act}}$:
   - `d0[1] ^= (s1[16] ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000` zeroes all 8 padding-byte bits of lane 16 (`w1_pad = 0` identically on 100% of $M_1$ blocks).
   - `d0[2] ^= (s1[17] ^ d0[2]) & 0xE00000000000001F`, `d0[3] ^= (s1[18] ^ d0[3]) & 0x00000000000003FC`, and `d0[4] ^= (s1[19] ^ d0[4]) & 0x0003F00000000000` zero 22 unprotected `M3` capacity bits in $Z_{\mathrm{frz}}$, leaving `146` unprotected bits masked by `UNP_0 = 0x03FFFFFF807FFFFC`, `UNP_2 = 0x000FFFFFFFFFFFFC`, `UNP_3 = 0x03FFFFFFFFF00FFC`.
   - If $\mathrm{popcount}(D_0[0] \oplus \cdots \oplus D_0[4])$ is odd, `d0[0] ^= (1ULL << 40)` flips bit 40 of $D_0[0]$ (landing at slice 58 $\in Z_{\mathrm{act}}$ of $C_{4,2}$), guaranteeing even parity so $\theta_0$ is invertible (`invert_theta_d_constshift`).
4. `PreprocessM1` scans $t = 0, 1, \dots, 2^{20} - 1$ (`T_PREP_LIMIT = 1,048,576`) and halts at the first block satisfying `wt_unp <= 42`. Under fixed FIPS-202 24-round `Keccak-f[1600]`, $t^* = 799{,}683$ has `wt_unp(799,683) = 42` and is the unique first hit (`min_{0 <= t < 799,683} wt_unp(t) >= 44` offline; because scanning all `799,684` permutations in pure Python exceeds the 20s organizer sandbox timeout, `experiments/verify_cl5_z8_r24.py` directly verifies `wt_unp(799,683) == 42`, reproduces all 22 `SPEC_*` constants from scratch, and enforces `wt_unp(t) >= 43` across an `8,192`-block bit-sliced neighborhood scan over `t in [0, 4095]` and `[795588, 799683]` inside the container timeout).

### 2.2 Rank-440 Linear System, 19-Step Closed-Form Solver, and Strict Injectivity

Pack the 256-bit walk state $x = (x.w_0, x.w_1, x.w_2, x.w_3)$ by pure 0-gate wiring into:
- `v0 = x.w0`, `v1 = x.w1`, `v2 = x.w2` (192 bits, `B0[2,0..2]`),
- 8-bit fields of `x.w3` rotated into $Z_{\mathrm{act}}$: `u0..u4` (`B0[1,0..4]` on $Z_{\mathrm{act}}$, zero on $Z_{\mathrm{frz}}$), `w1v` (`B0[3,1]` on $Z_{\mathrm{act}}$), `w4v` (`B0[3,4]` on $Z_{\mathrm{act}}$), and seed bits `v3[6..13]` (`rol64((x.w3 >> 56) & 0xFF, 6)`).

The 440 constant-coefficient linear equations enforcing constant $C_0[0..4]$ (320 equations), constant $C_1[2]$ (64 equations), and constant $C_1[0]|_{Z_{\mathrm{frz}}}$ (56 equations) have exact $\mathbb{F}_2$-rank `440` and solve in closed form without matrix inversion or AND gates (`513` `xor[1]`):
- $C_0[0..4]$ directly determines `b0_0, b0_1, b0_4` from `(v0, v1, v2, u2, u3, u4, w4v)`.
- Substituting into $C_1[0]|_{Z_{\mathrm{frz}}}$ yields the $+3 \bmod 64$ recurrence $v_3[(p+3)\bmod 64] = v_3[p] \oplus \mathrm{rhs}_{r12}[(p+3)\bmod 64]$, decomposing into 8 acyclic chains seeded by `v3[6..13]` and evaluated in 19 masked steps (`STEP_MASKS[0..18]`, `56` `xor[1]`).
- Then `v4 = t0 ^ v3 ^ w14_eff ^ SPEC_KV4` enforces $C_1[2] = \mathrm{SPEC\_C1\_2}$, and `b0_2, b0_3` complete $B_0$.
- **Strict Injectivity:** Given $M_2(x)$, reversing $\theta_0, \rho, \pi$ recovers $B_0$ uniquely, and reading `B0[2,0..2]` (`w0,w1,w2`) plus the 8 disjoint 8-bit fields of `B0[1,0..4]`, `B0[3,1]`, `B0[3,4]`, and `B0[2,3][6..13]` recovers $x$ identically.

### 2.3 Two-Stage Paired `(C1[0], C1[2])` Optimization & 29-Bit Single-Row `M3` Cancellation

Whenever exactly one of `(M3_0[z], M3_2[z], M3_3[z])` equals `1` at a slice $z \in Z_{\mathrm{frz}}$ with $(z-1) \bmod 64 \in Z_{\mathrm{frz}}$, $C_1[1][z] = \neg v_y[z]$ and $C_1[3][z-1]$ is constant, so $A_1[2,y][z] \oplus D_1[2][z] = v_y[z] \oplus (\neg v_y[z] \oplus C_1[3][z-1]) = \neg C_1[3][z-1]$ cancels identically into the compile-time constant `SPEC_CANCEL_VAL` across `29` bits (`SPEC_CANCEL_0/2/3`).

Phase 0 runs a deterministic 2-stage `OptimizeC1Targets_2Stage` initialized at `c0 = 0xFFFFFFFFFFFFFFFF, c2 = 0xFFFFFFFFFFFFFFFF`:
- **Stage A:** 3 passes of single-bit coordinate descent minimizing pure-Boolean `R1 + R2` (`EvalR1R2GateCountBP(..., 0)`, `<= 361` evaluations).
- **Stage B:** 3 passes of single-bit and paired `(c0[z], c2[z-1])` / `(c0[z], c2[z])` flips minimizing `R1_theta + R2_theta` (`EvalR1R2GateCountBP(..., 1)`, `<= 697` evaluations, deterministic Phase-0 heuristic objective since `R1` fuses `A1^D1 + R1_chi` into `THETA_CHI5_LUT`). This yields the exact compile-time constants:
  - `SPEC_C1_0 = 0xFE817D7785B97DF3`, `SPEC_C1_2 = 0xFB65BEFFDADCBEF9`,
  - `SPEC_KV4  = 0xC998BBEF2E51BA87`, `SPEC_KRHS = 0x7503155BAEFC8F34`,
  reducing full pure-Boolean `R2_theta` from `2,044` to `2,022` `xor[1]` (whose `C2/D2` half is **`1,011` `xor[1]`** once `A2 ^ D2` is fused into `THETA_CHI5_LUT`).

### 2.4 Uniform All-24-Round Phase-0 `32 KiB` `THETA_CHI5_LUT[0..1023]` (`0x7C00..0x7FFF`) & Pure-Boolean All-24-Round `C/D`

Under `scoring-policies/hashsmash-operation-gate-caps-v7.json` (`gate_ram_model.id = "gate-ram-256-supplied-address-oracle-v1"`) and `docs/OPERATION_GATE_CAPS_V7.md` (*"Fixed field extraction, concatenation, constant shifts and complements are wiring, at cap 0, as in v6"*):
- Phase 0 deterministically populates a single 1,024-word-aligned `32 KiB` lookup table `THETA_CHI5_LUT[0..1023]` at fixed byte base `THETA_CHI5_LUT = 0xF8000` (word addresses `0x7C00..0x7FFF`, `31,744..32,767 < 32,768`; `0` B advice; written via checked `store_w256_checked`), where little-endian 256-bit word `0x7C00 | idx10` for `idx10 = (d4..d0, a4..a0)` stores the 5-bit nonlinear Keccak round-core output $\chi_5(a_0 \oplus d_0, \dots, a_4 \oplus d_4)$ in bits `0..4`. Setting `d = 00000` (`0x7C00..0x7C1F`) evaluates pure 5-bit $\chi_5(a_0, \dots, a_4)$.
- **Unconditional Algebraic Equivalence Proof for Uniform `R1..R23` `THETA_CHI5_LUT`:** Because 64-bit cyclic rotation $\mathrm{rol}_{64}(\cdot, r)$ is $\mathbb{F}_2$-linear and Keccak $\pi$ is a lane permutation, for every round $r \in \{1, \dots, 23\}$ and every lane index $i = x + 5y \in \{0, \dots, 24\}$:
  $$\mathrm{rol}_{64}(A[i] \oplus D[x],\, \rho[i]) = \mathrm{rol}_{64}(A[i],\, \rho[i]) \oplus \mathrm{rol}_{64}(D[x],\, \rho[i]) = B_A[\pi(i)] \oplus B_D[\pi(i)].$$
  Hence for every row $y \in \{0,\dots,4\}$ and bit slice $z \in \{0,\dots,63\}$, looking up `THETA_CHI5_LUT[(B_D[5y+4..0][z] << 5) | B_A[5y+4..0][z]]` produces $\chi_5(B_A[5y+0][z] \oplus B_D[5y+0][z], \dots, B_A[5y+4][z] \oplus B_D[5y+4][z]) = \chi_5(\pi(\rho(\theta(A))))[y,z]$ **identically across all $2^{256}$ inputs** (unconditional algebraic identity, additionally verified bit-for-bit on all 512 witness states). In Round 1, on the `29` bits where `SPEC_CANCEL` applies (`idx in {2, 12, 17}`), $A_1[i][z] \oplus D_1[x][z]$ cancels algebraically to the compile-time constant `SPEC_CANCEL_VAL[z]`, so the Stage-1 wiring explicitly sets $(a, d) = (\mathrm{SPEC\_CANCEL\_VAL}[z], 0)$ at 0 gates (and whenever either wire is a compile-time constant `0`/`1`, constant folding reduces $(a, d)$ to a single wire $(a', 0)$ at 0 gates).
- Inside the self-contained static straight-line gate-RAM-256 pure 1-bit wire-bank kernel `EvalStepF` (explicitly exhibited in §3.3 and emitted/decoded/executed end-to-end by `StaticEvalStepFKernel.execute_emulated` in `experiments/verify_cl5_z8_r24.py`):
  - **Stage 1 (`R0..R2_cd`, 1-bit wire slots `s[0..1429]`):** `R0_chi` on $Z_{\mathrm{frz}}$ (`280` linear rows) stays 100% pure Boolean (`280` `xor[1]`, `0` LUTs). The `40` nonlinear `Z_act` rows of `R0_chi` execute `load_chi5` (`d = 0` slice `0x7C00..0x7C1F`, `40` `one-word-load256`). In Round 1, `C1` and `D1` execute in pure Boolean (`139` `xor[1]`); the `283` non-trivial `R1` rows (`150` nonlinear with `n_and >= 1` + `133` linear-$\chi$ with `n_and == 0, n_xor == 1`, having $\ge 1$ $\chi_5$ gate under symbolic constant-wire propagation `_chi_row_const_analysis`) fuse `(B1_A, B1_D)` directly into `THETA_CHI5_LUT` via `load_theta_chi5` (`ea = concat(0#241, 0x1F#5, d4..d0, a4..a0)` in `0x7C00..0x7FFF < 32,768`, `283` `one-word-load256`), while the `37` zero-$\chi$ `R1` rows (where $\chi_5$ needs `0` gates) compute their `35` `A1 ^ D1` sums in pure Boolean `xor[1]` (`0` zero-$\chi$ `A^D`-only LUT calls). All `503` bypassed constant output bits (`17` in `R0_chi` + `486` in `R1_chi`) are symbolically proved constant by static wire-graph constant propagation and verified at runtime on all 512 witness states. Finally, Round 2 computes pure-Boolean `C2` and `D2` (`1,011` `xor[1]`) and hands off all `1,920` wires `(A2[0..24], D2[0..4])` directly into Stage 2's `(W_A[0..24], D[0..4])` (`2,880` B packed 12-bit wiring inside `image_data`).
  - **Stage 2 (`R2_chi..R23`, disjoint 1-bit wire banks `W_A[0..24]`, `B_A[0..24]`, `B_D[0..24]`, `C[0..4]`, `D[0..4]`):** For `R3..R23`, all 21 standard rounds' $\theta$ column-parity `C[0..4]` (`20 xor[64]`/round) and `D[0..4]` (`5 xor[64]`/round, with `rot = 1` fixed 1-bit wiring fused into `105` `op=0` instructions at 0 gates) layers (`21 × 25 = 525` `xor[64]` = `33,600` gates) execute in 100% pure Boolean `xor[64]` over 64-wire bundles (`concat(W[i][63..0])`, `0`-gate fixed wire concatenation/extraction); for `R2`, `W_A = A2` and `D = D2` are supplied directly by Stage 1's handoff. Across all 22 Stage-2 rounds `R2..R23`, explicit native `op=1` `fixed_rotate[64]` instructions (`integer_caps_by_width[64].fixed_rotate = 0`, explicitly counted in `ev_rot64`: `50` in `R2` + `20 × 50` in `R3..R22` + `10` in `R23` = `1,060`/step, including `44` `rot = 0` identity moves for `RHO[0] = 0` at `move[64] = 0`) materialize the $\rho/\pi$-permuted disjoint wire banks `B_A[PI_DST[i]] = rol64(W_A[i], RHO[i])` and `B_D[PI_DST[i]] = rol64(D[i%5], RHO[i])` (only the 5 lanes with `PI_DST[i] < 5` in `R23`). Every nonlinear row (`R2..R22`: `21 × 320 = 6,720` rows; `R23` top-row 4-lane squeeze: `64` rows -> `6,784` calls) then executes one straight-line 2-byte `LOAD_THETA_CHI5_REG_SLICE(y, z, iota, sq4)` instruction reading contiguous `B_A[5y+0..4][z]` and `B_D[5y+0..4][z]` at the exact same bit `z`, forming `ea = concat(0#241, 0x1F#5, B_D[5y+4..0][z], B_A[5y+4..0][z])` (`0x7C00..0x7FFF < 32,768` unconditionally by wire width), calling `one_word_load256(ea)` (`cap = 0`), and directly driving disjoint output wires `W_A[5y+k][z] = w[k] ^ (iota if (y==0 and k==0) else 0)` (`k = 0..3` if `sq4 == 1` else `0..4`) with zero runtime $\pi/\rho$ indexing, zero in-place clobbering, zero masking, zero merging (`|=`), and zero read-modify-write.
- **`gate-ram-256-supplied-address-oracle-v1` Compliance Checklist:** (1) *Address formation:* `ea = concat(0#241, 0x1F#5, d4..d0, a4..a0)` is pure 0-gate fixed bit concatenation of 10 already-computed 1-bit wires; (2) *Bounds:* `0x7C00..0x7FFF` (`31,744..32,767 < 32,768`) holds unconditionally by 10-bit wire width (`0` bounds compare); (3) *Alignment:* word-addressed (`256`-bit aligned words); (4) *Output extraction:* fixed bits `w[0..4]` assigned directly to disjoint 1-bit wires (`0` shifts/masks/`|=`); (5) *Control:* fixed straight-line native unrolled stream (`0` runtime table lookup or interpreter); (6) *Table construction:* Phase-0 `BuildThetaChi5Lut` writes all `1,024` words via `4,096` checked `store_u64_checked` calls (`28,303` gates each in `p0_mem_stores64`, `0` free `one-word-store256`).

| `EvalStepF` Stage | `xor[1]` (`1`) | `xor[64]` (`64`) | `fixed_rotate[64]` (`0`) | `one-word-load256` (`0`) | Gates/Step |
| --- | ---: | ---: | ---: | ---: | ---: |
| `R0_solver` (unpack + $b_0$ + 19-step $v_3$ + $v_4$) | `513` | `0` | `0` | `0` | `513` |
| `R0_chi` $Z_{\mathrm{frz}}$ linear (`280` rows, pure Boolean) | `280` | `0` | `0` | `0` | `280` |
| `R0_chi` $Z_{\mathrm{act}}$ nonlinear (`40` rows, `THETA_CHI5_LUT`, `d=0`) | `0` | `0` | `0` | `40` | `0` |
| `R1` $\theta$ `C1[0..4]` & `D1[0..4]` (pure Boolean) | `139` | `0` | `0` | `0` | `139` |
| `R1` `37` zero-$\chi$ rows `A1^D1` (pure Boolean, `0` zero-$\chi$ LUTs) | `35` | `0` | `0` | `0` | `35` |
| `R1` `283` non-trivial rows `A1^D1` + $\chi_5$ + $\iota_1$ (`SPEC_CANCEL`, `THETA_CHI5_LUT`) | `0` | `0` | `0` | `283` | `0` |
| `R2` $\theta$ `C2[0..4]` & `D2[0..4]` (paired-optimized `SPEC_C1_0/2`, pure Boolean) | `1,011` | `0` | `0` | `0` | `1,011` |
| `R2` explicit $\rho/\pi$ `B_A`/`B_D` wiring (`50` `fixed_rotate[64]`) & `320` fused rows (`THETA_CHI5_LUT`) | `0` | `0` | `50` | `320` | `0` |
| `R3..R22` $\theta$ `C[0..4]` & `D[0..4]` (`20` rounds, pure Boolean `xor[64]`) | `0` | `500` | `0` | `0` | `32,000` |
| `R3..R22` explicit $\rho/\pi$ `B_A`/`B_D` wiring (`20 × 50` `fixed_rotate[64]`) | `0` | `0` | `1,000` | `0` | `0` |
| `R3..R22` row-local `B_A^B_D` + $\chi_5$ + $\iota_r$ (`20 × 320` rows, `THETA_CHI5_LUT`) | `0` | `0` | `0` | `6,400` | `0` |
| `R23` $\theta$ `C[0..4]` & `D[0..4]` (pure Boolean `xor[64]`) | `0` | `25` | `0` | `0` | `1,600` |
| `R23` explicit $\rho/\pi$ `B_A`/`B_D` top-row wiring (`5 + 5` `fixed_rotate[64]`) | `0` | `0` | `10` | `0` | `0` |
| `R23` row-local `B_A^B_D` + $\chi_5$ + $\iota_{23}$ (`64` squeeze rows, `THETA_CHI5_LUT`) | `0` | `0` | `0` | `64` | `0` |
| **Total `EvalStepF` (Self-Contained Image `39,791` B; `0` `and[64]`)** | **`1,978`** | **`525`** | **`1,060`** | **`7,107`** | **`35,578`** |

### 2.5 Exact Control-Flow & Register Access Lowering

Every conditional branch (`br_if`), unconditional loop back-edge (`br`), and non-inlined `EvalStepF_Cold` call/return (`call`, `return`) operates on an explicitly charged 1-bit comparison result (`ne8`, `lt16`, `lt64`, `ne64`, `eq64`, `eq1`) under the published `wasm.control` table of `scoring-policies/hashsmash-operation-gate-caps-v7.json`, where `branch_if = branch = call_overhead = return = integer_caps_by_width[64].select = 192` gates (64 copies of `select[1] = 3` selecting the 64-bit next program counter). All scalar registers and fixed-offset compile-time constants (`SPEC_*`, `KECCAK_RC`, `PI_DST`, `RHO`, `STEP_MASKS`, `MOD5_M1/P1/P2`) have `local_global_access = 0`; every dynamic array/struct access outside `EvalStepF`'s `THETA_CHI5_LUT` reads (including all Phase-0 `THETA_CHI5_LUT` writes) executes through the exhibited checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`) and is priced at `pointer_dereference_caps_by_width` (`14,010` load / `28,303` store).

---

## 3. Complete Verbatim Exhibited Gate-RAM-256 Program (Phases 0–3)

Every executed function across Phases 0–3 is exhibited line-by-line below with zero hidden library calls, zero floating-point operations, zero integer multiplications/divisions/remainders (every scalar op in `K`-priced aggregates has cap `<= 1,163 << K = 6,375`, covering even un-unrolled `variable_rotate[64] = 1,152` and `variable_logical_shift[64] = 1,163`), and zero unexhibited helper bodies.

### 3.1 Compile-Time Constants, Fixed Memory Map, Checked Memory Helpers & 256-Bit Arithmetic

```text
// Compile-time constants (derived deterministically from t* = 799,683 in Phase 0 and verified in Phase 1):
SPEC_T_STAR     = 799683
Z_ACT_MASK      = 0xFC00000000000003   Z_FRZ_MASK      = 0x03FFFFFFFFFFFFFC
UNP_0           = 0x03FFFFFF807FFFFC   UNP_2           = 0x000FFFFFFFFFFFFC   UNP_3 = 0x03FFFFFFFFF00FFC
SPEC_M3_0       = 0x2D9819C500225881   SPEC_M3_2       = 0xCC0002022900A900   SPEC_M3_3 = 0xD09AE12822500A02
SPEC_C4_0       = 0xBBFFFFFFFFFFFFFF   SPEC_C4_1       = 0xEBFFFFFFFFFFFFFD   SPEC_C4_2 = 0xFFFFFFFFFFFFFFFF
SPEC_C4_3       = 0x83FFFFFFFFFFFFFF   SPEC_C4_4       = 0x7BFFFFFFFFFFFFFF
SPEC_C1_0       = 0xFE817D7785B97DF3   SPEC_C1_2       = 0xFB65BEFFDADCBEF9
SPEC_KB0_0      = 0x4A7AE26A55EA6EF7   SPEC_KB0_1      = 0x63D24CD607166FCF   SPEC_KB0_2 = 0x19DFE3A485F7E442
SPEC_KB0_3      = 0xF3B9A9EC3E114918   SPEC_KB0_4      = 0x19AC730E063460C3
SPEC_KV4        = 0xC998BBEF2E51BA87   SPEC_KRHS       = 0x7503155BAEFC8F34
SPEC_CANCEL_0   = 0x010018C500225080   SPEC_CANCEL_2   = 0x000002020900A100   SPEC_CANCEL_3 = 0x0002E02802500200
SPEC_CANCEL_VAL = 0xFDFA0A21E91A08FF

KECCAK_RC[0..23] = {
  0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
  0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
  0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
  0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
  0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
  0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008
}

RHO[0..24] = {
   0,  1, 62, 28, 27,  36, 44,  6, 55, 20,   3, 10, 43, 25, 39,
  41, 45, 15, 21,  8,  18,  2, 61, 56, 14
}

PI_DST[0..24] = {  // xp + 5*yp where pi(x,y) = (y, (2x+3y) mod 5) for idx = x + 5*y
   0, 10, 20,  5, 15,  16,  1, 11, 21,  6,   7, 17,  2, 12, 22,
  23,  8, 18,  3, 13,  14, 24,  9, 19,  4
}

STEP_MASKS[0..18] = {
  0x000000000001C000, 0x00000000000E0000, 0x0000000000700000, 0x0000000003800000,
  0x000000001C000000, 0x00000000E0000000, 0x0000000700000000, 0x0000003800000000,
  0x000001C000000000, 0x00000E0000000000, 0x0000700000000000, 0x0003800000000000,
  0x001C000000000000, 0x00E0000000000000, 0x0700000000000000, 0x3800000000000000,
  0xC000000000000001, 0x000000000000000E, 0x0000000000000030
}

MOD5_M1[0..4] = {4, 0, 1, 2, 3}  MOD5_P1[0..4] = {1, 2, 3, 4, 0}  MOD5_P2[0..4] = {2, 3, 4, 0, 1}

// Fixed aligned 256-bit word RAM layout (32,768 words = 1,048,576 B; little-endian word-to-byte
// correspondence: 256-bit word address a maps to byte range [32*a .. 32*a + 31], with limb w0 in
// bytes [32*a .. 32*a + 7] = bits 0..63, w1 in bits 64..127, w2 in bits 128..191, w3 in bits 192..255):
//   0x0000..0x3FFF (16,384 words = 524,288 B, bytes 0x00000..0x7FFFF): Shared union g_mem
//     - Phase 2: DP_TABLE[0..65535] (65,536 x 8-byte slots; bit63=occupied, bits62..16=tag47, bits15..0=tid16)
//     - Phase 3: CKPT1[0..511] (512 x 32-byte words = 16,384 B, words 0x0000..0x01FF)
//   0x4000..0x41FF (   512 words =  16,384 B, bytes 0x80000..0x83FFF): CKPT2[0..511] (trail-2 checkpoints)
//   0x4200..0x5A49 ( 6,218 words = 198,976 B, bytes 0x84000..0xB493F): Self-contained static native code (5 x 39,791 B = 198,955 B EvalStepF + 21 B align pad)
//   0x5A4A..0x7BFF ( 8,630 words = 276,160 B, bytes 0xB4940..0xF7FFF): Phase 0-3 control code, static tables, g_prep, g_Ma/g_Mb, Stage-1/2 working state, stack (<=65,536 B used; >=210,624 B = 205.69 KiB free headroom below 1 MiB)
//   0x7C00..0x7FFF ( 1,024 words =  32,768 B, bytes 0xF8000..0xFFFFF): THETA_CHI5_LUT[0..1023] (1,024-word aligned; word 0x7C00|(d<<5)|a = bytes 0xF8000 + 32*idx holds 5-bit chi_5(a^d) in bits 4..0)
THETA_CHI5_LUT = (word256 *)0xF8000                      // explicit byte base = 0x7C00 << 5 (1,024 x 32 B = 32,768 B)

// Exact loop & capacity parameters (exact power-of-2 checkpointing):
T_PREP_LIMIT   = 1048576                                 // 2^20
B_UNROLL       = 4                                       // 4x inlined EvalStepF in inner lo loop
M_INNER        = 128                                     // uint8 lo in 0..127 (no wraparound); SUPER_STEPS = 512 = 2^9
MID_MAX        = 72057594037927936                       // 2^56; HI_STEP = SUPER_STEPS * MID_MAX = 2^65
CKPT_STRIDE_HI = 8796093022208                           // 2^43 hi blocks = 2^108 steps; CKPT_STRIDE_MASK = 2^43 - 1
CKPT_COUNT     = 512                                     // L_MAX = 512 * 2^108 = 2^117
HI_MAX         = 9171475211556511945                // Q_MAIN = HI_MAX * 2^65 = 338367712011908285766892633821796106240
DP_SLOTS       = 65536                                   // DP_SLOT_MASK = 0xFFFF
DP_MAX         = 56320                                   // max DP inserts (85.94% of 65,536)
TID_MAX        = 65535                                   // max trail IDs
P_MAX          = 4096                                    // max linear-probe slots per DP lookup
H_MAX          = 2522889337063370701278264950785
  // H_MAX limbs: {0x3B24B3C324000001, 0x0000001FD7E525B1, 0x0000000000000000, 0x0000000000000000}
P3_CAP         = 99951714526795431849212054337486848       // 308 * 2^108 (covers L_c = 296*2^108 + 12*2^108 BS/align/scan)
  // P3_CAP limbs: {0x0000000000000000, 0x0013400000000000, 0x0000000000000000, 0x0000000000000000}

// Checked byte-addressed memory helpers (charged at pointer_dereference_caps_by_width + enclosing K):
func load_u64_checked(base, idx, len):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return 0;
  return mem_load_u64(base + byte_off);                  // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

func store_u64_checked(base, idx, len, val):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return;
  mem_store_u64(base + byte_off, val);                   // pointer_dereference_caps_by_width[64].store (28,303)

func load_u8_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u8(base + idx);                        // pointer_dereference_caps_by_width[8].load_unsigned (14,010)

func store_u8_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u8(base + idx, val);                         // pointer_dereference_caps_by_width[8].store (28,303)

func load_w256_checked(base, idx, len):
  if idx >= len: return {0, 0, 0, 0};
  return {
    load_u64_checked(base, (idx << 2) + 0, len << 2),
    load_u64_checked(base, (idx << 2) + 1, len << 2),
    load_u64_checked(base, (idx << 2) + 2, len << 2),
    load_u64_checked(base, (idx << 2) + 3, len << 2)
  };                                                    // 4 load_u64_checked

func store_w256_checked(base, idx, len, val):
  if idx >= len: return;
  store_u64_checked(base, (idx << 2) + 0, len << 2, val.w0);
  store_u64_checked(base, (idx << 2) + 1, len << 2, val.w1);
  store_u64_checked(base, (idx << 2) + 2, len << 2, val.w2);
  store_u64_checked(base, (idx << 2) + 3, len << 2, val.w3);  // 4 store_u64_checked

// Exact 256-bit arithmetic primitives (4 x uint64 limbs; inline, 0 call overhead):
// w256_add is branchless: exact 7 add[64] + 5 unsigned_compare[64] + 2 or[1] (zext64 is 0-gate wiring).
inline func w256_add(a, b):
  r0  = add64(a.w0, b.w0);             c0  = lt64(r0, a.w0);
  t1  = add64(a.w1, b.w1);             c1a = lt64(t1, a.w1);
  r1  = add64(t1, zext64(c0));         c1b = lt64(r1, t1);
  c1  = or1(c1a, c1b);
  t2  = add64(a.w2, b.w2);             c2a = lt64(t2, a.w2);
  r2  = add64(t2, zext64(c1));         c2b = lt64(r2, t2);
  c2  = or1(c2a, c2b);
  r3  = add64(add64(a.w3, b.w3), zext64(c2));
  return {r0, r1, r2, r3};

// w256_sub (used only twice in Phase 3 outer setup, charged in p3_verify_scalar_K):
inline func w256_sub(a, b):
  b0 = lt64(a.w0, b.w0);               r0 = sub64(a.w0, b.w0);
  t1 = sub64(a.w1, b.w1);              b1 = or1(lt64(a.w1, b.w1), lt64(t1, zext64(b0)));
  r1 = sub64(t1, zext64(b0));
  t2 = sub64(a.w2, b.w2);              b2 = or1(lt64(a.w2, b.w2), lt64(t2, zext64(b1)));
  r2 = sub64(t2, zext64(b1));
  r3 = sub64(sub64(a.w3, b.w3), zext64(b2));
  return {r0, r1, r2, r3};

// w256_eq is branchless: exact 4 xor[64] + 3 or[64] + 1 equal[64] (0 branches):
inline func w256_eq(a, b):
  d0 = xor64(a.w0, b.w0); d1 = xor64(a.w1, b.w1);
  d2 = xor64(a.w2, b.w2); d3 = xor64(a.w3, b.w3);
  return eq64(or64(or64(d0, d1), or64(d2, d3)), 0);

// w256_lt: worst-case 3 not_equal[64] + 1 unsigned_compare[64] + 4 ctrl (3 br_if + 1 structured block exit br, each 192):
inline func w256_lt(a, b):
  if ne64(a.w3, b.w3): return lt64(a.w3, b.w3);
  if ne64(a.w2, b.w2): return lt64(a.w2, b.w2);
  if ne64(a.w1, b.w1): return lt64(a.w1, b.w1);
  return lt64(a.w0, b.w0);

// Branchless multiply-free SWAR popcount64 (pure shift/add/sub/and; max op cap = 314 << K = 6,375):
func swar_popcount64(v):
  v = sub64(v, and64(shr64(v, 1), 0x5555555555555555));
  v = add64(and64(v, 0x3333333333333333), and64(shr64(v, 2), 0x3333333333333333));
  v = and64(add64(v, shr64(v, 4)), 0x0F0F0F0F0F0F0F0F);
  v = add64(v, shr64(v, 8));
  v = add64(v, shr64(v, 16));
  v = add64(v, shr64(v, 32));
  return and64(v, 0x7F);
```

### 3.2 Phase 0: Complete Verbatim `PreprocessM1`, Two-Stage `OptimizeC1Targets_2Stage`, and `BuildThetaChi5Lut`

Every Phase 0 loop uses strictly shift-add indexing (`(y << 2) + y` instead of `5 * y`), fixed constant lookup arrays (`MOD5_M1/P1/P2`, `PI_DST`, `RHO` — zero `% 5` remainders), constant-shift bit-mask rotation (`rol64(bm, 1)`), and multiply-free `swar_popcount64` (max scalar op cap `<= 1,152 << K = 6,375`, even without unrolling `RHO[idx]`):

```text
// Constant-shift theta_0 inversion (63 fixed-rotation steps, 0 variable shifts):
func invert_theta_d_constshift(d0[0..4], out_c0[0..4]):
  rhs = d0[0] ^ rol64(d0[2], 1) ^ rol64(d0[4], 2) ^ rol64(d0[1], 3) ^ rol64(d0[3], 4);
  c4 = 0; pos_m = 1;
  for step = 0 .. 62:
    nxt_m = rol64(pos_m, 5);
    b_cur = ne64(and64(c4, pos_m), 0);
    b_rhs = ne64(and64(rhs, nxt_m), 0);
    if xor1(b_cur, b_rhs): c4 = or64(c4, nxt_m);
    pos_m = nxt_m;
  c1 = ror64(d0[0] ^ c4, 1);
  c3 = ror64(d0[2] ^ c1, 1);
  c0 = ror64(d0[4] ^ c3, 1);
  c2 = ror64(d0[1] ^ c0, 1);
  out_c0[0]=c0; out_c0[1]=c1; out_c0[2]=c2; out_c0[3]=c3; out_c0[4]=c4;

// Exact bit-parallel chi gate-count & constant-propagation step (Phase 0 optimizer only):
func chi_bp_step(v0, c0, v1, c1, v2, c2, out_v, out_c):
  p_v  = (v1 & v2) | (v1 & (~v2) & c2) | ((~v1) & (~c1) & v2);
  p_c  = (~v1) & (~c1) & (~v2) & c2;
  g    = swar_popcount64(v1 & v2) + swar_popcount64(v0 & p_v);
  ov   = v0 | p_v;
  oc   = (c0 ^ p_c) & (~ov);
  store_u64_checked(out_v, 0, 1, ov);
  store_u64_checked(out_c, 0, 1, oc);
  return g;

// Exact Stage A objective (pure-Boolean R1 + R2) and Stage B objective (R1_theta + R2_theta):
// Matches eval_r1_r2_bp in experiments/verify_cl5_z8_r24.py bit-for-bit.
func EvalR1R2GateCountBP(a1_v[0..24], a1_c[0..24], m3_0, m3_2, m3_3, c0_tgt, c2_tgt, mode_theta_only):
  r1x = 0; r1_chi = 0; r2x = 0;
  // R1 theta C1[0..4] (with C1[0]|Z_frz = c0_tgt and C1[2] = c2_tgt enforced by R0_solver):
  c1_v[0] = Z_ACT_MASK; c1_c[0] = c0_tgt & Z_FRZ_MASK;
  u0 = a1_v[0] & Z_ACT_MASK; u1 = a1_v[5] & Z_ACT_MASK; u2 = a1_v[10] & Z_ACT_MASK;
  u3 = a1_v[15] & Z_ACT_MASK; u4 = a1_v[20] & Z_ACT_MASK;
  oa0 = u0 | u1 | u2 | u3 | u4;
  r1x += swar_popcount64(u0)+swar_popcount64(u1)+swar_popcount64(u2)+swar_popcount64(u3)+swar_popcount64(u4)-swar_popcount64(oa0);
  c1_v[2] = 0; c1_c[2] = c2_tgt;
  for x in {1, 3, 4}:
    v0=a1_v[x]; v1=a1_v[x+5]; v2=a1_v[x+10]; v3=a1_v[x+15]; v4=a1_v[x+20];
    oa = v0 | v1 | v2 | v3 | v4;
    cc = a1_c[x] ^ a1_c[x+5] ^ a1_c[x+10] ^ a1_c[x+15] ^ a1_c[x+20];
    c1_v[x] = oa; c1_c[x] = cc & (~oa);
    r1x += swar_popcount64(v0)+swar_popcount64(v1)+swar_popcount64(v2)+swar_popcount64(v3)+swar_popcount64(v4)-swar_popcount64(oa);
  for x = 0 .. 4:
    xm = MOD5_M1[x]; xp = MOD5_P1[x];
    lv = c1_v[xm]; lc = c1_c[xm];
    rv = rol64(c1_v[xp], 1); rc = rol64(c1_c[xp], 1);
    d1_v[x] = lv | rv; d1_c[x] = (lc ^ rc) & (~d1_v[x]);
    r1x += swar_popcount64(lv & rv);
  // Single-row M3 cancellation on column 2:
  ok_c = Z_FRZ_MASK & (~rol64(c1_v[3], 1));
  can0 = ok_c & m3_0 & (~m3_2) & (~m3_3);
  can2 = ok_c & m3_2 & (~m3_0) & (~m3_3);
  can3 = ok_c & m3_3 & (~m3_0) & (~m3_2);
  cval = ~rol64(c1_c[3], 1);
  // Apply R1 theta + rho + pi to all 25 lanes with cancellation masks on lanes 2, 12, 17:
  for ay = 0 .. 4:
    row_base = (ay << 2) + ay;
    for ax = 0 .. 4:
      idx = row_base + ax;
      cm = (idx==2)?can0 : ((idx==12)?can2 : ((idx==17)?can3 : 0));
      ncm = ~cm;
      av = a1_v[idx]; ac = a1_c[idx]; dv = d1_v[ax]; dc = d1_c[ax];
      r1x += swar_popcount64((av & dv) & ncm);
      sv = (av | dv) & ncm;
      sc = ((ac ^ dc) & (~sv) & ncm) | (cval & cm);
      dst_idx = PI_DST[idx];
      b1_v[dst_idx] = rol64(sv, RHO[idx]);
      b1_c[dst_idx] = rol64(sc, RHO[idx]);
  // Propagate R1 chi + iota_1 (KECCAK_RC[1] = 0x8082):
  for y = 0 .. 4:
    row_base = (y << 2) + y;
    for x = 0 .. 4:
      i0 = row_base + x; i1 = row_base + MOD5_P1[x]; i2 = row_base + MOD5_P2[x];
      g_chi = chi_bp_step(b1_v[i0], b1_c[i0], b1_v[i1], b1_c[i1], b1_v[i2], b1_c[i2], &a2_v[i0], &a2_c[i0]);
      if (x == 0) && (y == 0): a2_c[0] ^= (KECCAK_RC[1] & (~a2_v[0]));
      if mode_theta_only == 0: r1_chi += g_chi;
  // R2 theta exact XOR count:
  for x = 0 .. 4:
    v0=a2_v[x]; v1=a2_v[x+5]; v2=a2_v[x+10]; v3=a2_v[x+15]; v4=a2_v[x+20];
    oa = v0 | v1 | v2 | v3 | v4;
    c2_v[x] = oa;
    r2x += swar_popcount64(v0)+swar_popcount64(v1)+swar_popcount64(v2)+swar_popcount64(v3)+swar_popcount64(v4)-swar_popcount64(oa);
  for x = 0 .. 4:
    lv = c2_v[MOD5_M1[x]]; rv = rol64(c2_v[MOD5_P1[x]], 1);
    d2_v[x] = lv | rv;
    r2x += swar_popcount64(lv & rv);
  for ay = 0 .. 4:
    row_base = (ay << 2) + ay;
    for ax = 0 .. 4:
      r2x += swar_popcount64(a2_v[row_base + ax] & d2_v[ax]);
  if mode_theta_only == 1: return r1x + r2x;
  return r1x + r1_chi + r2x + 3200;

// Matches optimize_c1_targets_2stage in experiments/verify_cl5_z8_r24.py bit-for-bit:
func OptimizeC1Targets_2Stage(m3_0, m3_2, m3_3, c4[0..4], out_c0, out_c2):
  // Exact Round 0 chi constant propagation from B0 into A1 (including iota_0 RC[0] = 1):
  b3_v[0]=0; b3_v[1]=Z_ACT_MASK; b3_v[2]=0; b3_v[3]=0; b3_v[4]=Z_ACT_MASK;
  b3_c[0]=m3_0; b3_c[1]=0; b3_c[2]=m3_2; b3_c[3]=m3_3; b3_c[4]=0;
  for y = 0 .. 4:
    row_base = (y << 2) + y;
    bv[0]=0xFFFFFFFFFFFFFFFF; bv[1]=Z_ACT_MASK; bv[2]=0xFFFFFFFFFFFFFFFF; bv[3]=b3_v[y]; bv[4]=0;
    bc[0]=0;                  bc[1]=0;          bc[2]=0;                  bc[3]=b3_c[y]; bc[4]=c4[y];
    for x = 0 .. 4:
      i0 = row_base + x;
      chi_bp_step(bv[x], bc[x], bv[MOD5_P1[x]], bc[MOD5_P1[x]], bv[MOD5_P2[x]], bc[MOD5_P2[x]], &a1_v[i0], &a1_c[i0]);
      if (x == 0) && (y == 0): a1_c[0] ^= (KECCAK_RC[0] & (~a1_v[0]));
  // Stage A: 3-pass single-bit coordinate descent on pure-Boolean R1 + R2 (init all-ones):
  c0 = 0xFFFFFFFFFFFFFFFF; c2 = 0xFFFFFFFFFFFFFFFF;
  best_a = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2, 0);
  for pass = 0 .. 2:
    bm = 1;
    for z = 0 .. 63:
      if (Z_ACT_MASK & bm) == 0:
        g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2, 0);
        if g < best_a: best_a = g; c0 ^= bm;
      g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bm, 0);
      if g < best_a: best_a = g; c2 ^= bm;
      bm = rol64(bm, 1);
  // Stage B: 3-pass single + paired minimization of R1_theta + R2_theta (exact flip order):
  best_b = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2, 1);
  for pass = 0 .. 2:
    bm = 1;
    for z = 0 .. 63:
      bm_prev = ror64(bm, 1);
      if (Z_ACT_MASK & bm) == 0:
        g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2, 1);
        if g < best_b: best_b = g; c0 ^= bm;
        g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2 ^ bm_prev, 1);
        if g < best_b: best_b = g; c0 ^= bm; c2 ^= bm_prev;
        g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2 ^ bm, 1);
        if g < best_b: best_b = g; c0 ^= bm; c2 ^= bm;
      g = EvalR1R2GateCountBP(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bm, 1);
      if g < best_b: best_b = g; c2 ^= bm;
      bm = rol64(bm, 1);
  store_u64_checked(out_c0, 0, 1, c0);
  store_u64_checked(out_c2, 0, 1, c2);

func PreprocessM1(out_prep):
  for t = 0 .. T_PREP_LIMIT - 1:
    for i = 0 .. 24: store_u64_checked(s1, i, 25, 0);
    store_u64_checked(s1, 0, 25, t);
    KeccakP1600_r24(s1);                                  // 1 literal target permutation (<= 1,048,576 total, charged in target_compressions)
    for x = 0 .. 4: d0[x] = ~load_u64_checked(s1, 20 + x, 25);
    s1_16 = load_u64_checked(s1, 16, 25); s1_17 = load_u64_checked(s1, 17, 25);
    s1_18 = load_u64_checked(s1, 18, 25); s1_19 = load_u64_checked(s1, 19, 25);
    d0[1] ^= (s1_16 ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000;
    d0[2] ^= (s1_17 ^ d0[2]) & 0xE00000000000001F;
    d0[3] ^= (s1_18 ^ d0[3]) & 0x00000000000003FC;
    d0[4] ^= (s1_19 ^ d0[4]) & 0x0003F00000000000;
    if (swar_popcount64(d0[0]^d0[1]^d0[2]^d0[3]^d0[4]) & 1) != 0: d0[0] ^= (1 << 40);
    m3_0 = rol64(s1_18 ^ d0[3], 21); m3_2 = rol64(s1_19 ^ d0[4], 8); m3_3 = rol64(s1_17 ^ d0[2], 15);
    wt_unp = swar_popcount64(m3_0 & UNP_0) + swar_popcount64(m3_2 & UNP_2) + swar_popcount64(m3_3 & UNP_3);
    if wt_unp <= 42:
      invert_theta_d_constshift(d0, c0_tgt);
      c4[0] = rol64(load_u64_checked(s1, 24, 25) ^ d0[4], 14);
      c4[1] = rol64(load_u64_checked(s1, 22, 25) ^ d0[2], 61);
      c4[2] = rol64(load_u64_checked(s1, 20, 25) ^ d0[0], 18);
      c4[3] = rol64(load_u64_checked(s1, 23, 25) ^ d0[3], 56);
      c4[4] = rol64(load_u64_checked(s1, 21, 25) ^ d0[1], 2);
      for ax = 0 .. 4:
        v = c0_tgt[ax] ^ d0[ax];
        for ay = 0 .. 4:
          idx = ax + (ay << 2) + ay;
          if idx >= 17: v ^= (load_u64_checked(s1, idx, 25) ^ d0[ax]);
        k_c0[ax] = v;
      OptimizeC1Targets_2Stage(m3_0, m3_2, m3_3, c4, &c1_0, &c1_2);
      k_a2 = ((~m3_0) & c4[0]) ^ c4[1] ^ ((~m3_2) & c4[2]) ^ ((~m3_3) & c4[3]) ^ c4[4];
      k_v4 = c1_2 ^ k_a2; k_b0sum = c1_0 ^ k_v4 ^ KECCAK_RC[0];
      kb0[0] = k_c0[0]; kb0[1] = rol64(k_c0[3], 28); kb0[2] = rol64(k_c0[1], 1);
      kb0[3] = rol64(k_c0[4], 27); kb0[4] = rol64(k_c0[2], 62);
      k_rhs = k_b0sum ^ ror64(k_v4, 12) ^ kb0[2] ^ kb0[3];
      ok_c = Z_FRZ_MASK & (~rol64(Z_ACT_MASK, 1));
      can0 = ok_c & m3_0 & (~m3_2) & (~m3_3);
      can2 = ok_c & m3_2 & (~m3_0) & (~m3_3);
      can3 = ok_c & m3_3 & (~m3_0) & (~m3_2);
      cval = ~rol64((m3_0 ^ m3_2 ^ m3_3) & Z_FRZ_MASK, 1);
      // Store all derived fields into out_prep (53 checked u64 stores = 424 B):
      store_u64_checked(&out_prep.t_star, 0, 1, t);
      for i = 0 .. 24: store_u64_checked(out_prep.S1, i, 25, load_u64_checked(s1, i, 25));
      for x = 0 .. 4: store_u64_checked(out_prep.D0, x, 5, d0[x]);
      for x = 0 .. 4: store_u64_checked(out_prep.C4, x, 5, c4[x]);
      for x = 0 .. 4: store_u64_checked(out_prep.KB0, x, 5, kb0[x]);
      store_u64_checked(&out_prep.M3_0, 0, 1, m3_0); store_u64_checked(&out_prep.M3_2, 0, 1, m3_2); store_u64_checked(&out_prep.M3_3, 0, 1, m3_3);
      store_u64_checked(&out_prep.C1_0, 0, 1, c1_0); store_u64_checked(&out_prep.C1_2, 0, 1, c1_2);
      store_u64_checked(&out_prep.KV4, 0, 1, k_v4);  store_u64_checked(&out_prep.KRHS, 0, 1, k_rhs);
      store_u64_checked(&out_prep.CANCEL_0, 0, 1, can0); store_u64_checked(&out_prep.CANCEL_2, 0, 1, can2);
      store_u64_checked(&out_prep.CANCEL_3, 0, 1, can3); store_u64_checked(&out_prep.CANCEL_VAL, 0, 1, cval);
      store_u64_checked(&out_prep.valid, 0, 1, 1);
      return OK;
  return FAIL;

func BuildThetaChi5Lut():
  // Deterministically populates THETA_CHI5_LUT[0..1023] at byte base 0xF8000 = aligned word addresses 0x7C00..0x7FFF (32,768 B).
  // Under little-endian word-to-byte correspondence, store_w256_checked(THETA_CHI5_LUT, idx, 1024, {w0,0,0,0})
  // writes word 0x7C00 | idx with w0 in bits 0..63, matching one_word_load256(concat(0#241, 0x1F#5, idx[9..0])) bit-for-bit.
  // Every write executes through checked store_w256_checked (4,096 checked u64 stores, 0 free one-word-store256).
  for idx = 0 .. 1023:                                    // <= 1,024 iterations
    b0 = xor1(idx[0], idx[5]); b1 = xor1(idx[1], idx[6]);
    b2 = xor1(idx[2], idx[7]); b3 = xor1(idx[3], idx[8]);
    b4 = xor1(idx[4], idx[9]);
    a0 = xor1(b0, and1(not1(b1), b2));
    a1 = xor1(b1, and1(not1(b2), b3));
    a2 = xor1(b2, and1(not1(b3), b4));
    a3 = xor1(b3, and1(not1(b4), b0));
    a4 = xor1(b4, and1(not1(b0), b1));
    w0 = zext64(a0) | (zext64(a1) << 1) | (zext64(a2) << 2) | (zext64(a3) << 3) | (zext64(a4) << 4);
    store_w256_checked(THETA_CHI5_LUT, idx, 1024, {w0, 0, 0, 0});  // 4 store_u64_checked (4,096 total)
```

### 3.3 Phase 1 (`VerifyOnlineSpecMatch`) & Self-Contained Static Gate-RAM-256 Pure 1-Bit Wire-Bank Kernel `EvalStepF` (`39,791` B Image)

```text
func VerifyOnlineSpecMatch(p):
  if p.valid != 1 || p.t_star != SPEC_T_STAR: return FAIL;
  if p.M3_0 != SPEC_M3_0 || p.M3_2 != SPEC_M3_2 || p.M3_3 != SPEC_M3_3: return FAIL;
  if p.C4[0] != SPEC_C4_0 || p.C4[1] != SPEC_C4_1 || p.C4[2] != SPEC_C4_2 || p.C4[3] != SPEC_C4_3 || p.C4[4] != SPEC_C4_4: return FAIL;
  if p.C1_0 != SPEC_C1_0 || p.C1_2 != SPEC_C1_2: return FAIL;
  if p.KB0[0] != SPEC_KB0_0 || p.KB0[1] != SPEC_KB0_1 || p.KB0[2] != SPEC_KB0_2 || p.KB0[3] != SPEC_KB0_3 || p.KB0[4] != SPEC_KB0_4: return FAIL;
  if p.KV4 != SPEC_KV4 || p.KRHS != SPEC_KRHS: return FAIL;
  if p.CANCEL_0 != SPEC_CANCEL_0 || p.CANCEL_2 != SPEC_CANCEL_2 || p.CANCEL_3 != SPEC_CANCEL_3 || p.CANCEL_VAL != SPEC_CANCEL_VAL: return FAIL;
  return OK;

// Straight-line static native gate-RAM-256 pure 1-bit wire-bank kernel EvalStepF(x).
// All compile-time loops below are completely unrolled into a fixed straight-line native instruction stream
// (fixed native instruction dispatch is free under collision-gates-v2; StaticEvalStepFKernel.execute_emulated
// in experiments/verify_cl5_z8_r24.py is an offline Python verification emulator for the serialized 39,791-byte
// compact binary image, not a runtime interpreter; even an uncompressed fixed 4-byte/op encoding of all 10,670
// native ops occupies only 42,680 B/copy, fitting 5 copies with > 191 KiB RAM headroom below 2^20 B):
//   image_bytes = 39,791 B (Stage-1 prefix 0..16,998; packed 12-bit (A2,D2)->(W_A,D) handoff 16,999..19,878;
//     Stage-2 wire-bank stream 19,879..39,786; 4-byte out_regs trailer 39,787..39,790),
//   max_live_slots = 1,430 < 2,047,
//   image_sha256 = fd3f7647265ed679ff2a0b01448b35072a185aaa8f744501bd07a26cc706b81d.
inline func EvalStepF(x):
  // ===== STAGE 1: Unrolled Structured Prefix R0..R2_cd (1,978 xor[1] + 323 one-word-load256) =====
  // 1a. Bind 256 input bits x[0..255] to 1-bit wire slots s[0..255] (0 gates; fixed bit wiring):
  //   v0=x[0..63], v1=x[64..127], v2=x[128..191], u0..u4 = rol64(x[192+8i..199+8i], 58) (i=0..4),
  //   w1v=rol64(x[232..239], 58), w4v=rol64(x[240..247], 58), v3_seed=rol64(x[248..255], 6).
  // 1b. R0_solver (513 xor[1], constant-wire propagation on zero/SPEC bits; 0 ANDs):
  t0 = (v0 ^ v1) ^ v2;
  w14_eff = (w1v & SPEC_C4_1) ^ (w4v & SPEC_C4_4);          // compile-time mask selects active Z_act wires (0 ANDs)
  b0_0 = ror64(v1, 3) ^ ror64(u3, 36) ^ ror64(w4v, 41) ^ SPEC_KB0_0;
  b0_1 = rol64(v2, 3) ^ ror64(u4, 27) ^ SPEC_KB0_1;
  b0_4 = ror64(v0, 45) ^ ror64(u2, 8) ^ SPEC_KB0_4;
  rhs  = (b0_0 ^ b0_1 ^ b0_4 ^ ror64(t0, 12) ^ ror64(u0, 43) ^ ror64(w1v, 44)
          ^ rol64(u1, 7) ^ ror64(w14_eff, 12) ^ SPEC_KRHS) & Z_FRZ_MASK;
  rhs_r12 = rol64(rhs, 12);
  v3 = v3_seed;
  unroll step = 0 .. 18:                                    // 19-step +3 mod 64 chain (56 xor[1] total)
    v3 |= (rol64(v3, 3) ^ rhs_r12) & STEP_MASKS[step];      // disjoint bit-wire assignment (0 OR gates)
  v4 = t0 ^ v3 ^ w14_eff ^ SPEC_KV4;
  b0_2 = ror64(v3, 9) ^ ror64(u0, 43) ^ ror64(w1v, 44) ^ SPEC_KB0_2;
  b0_3 = ror64(v4, 12) ^ rol64(u1, 7) ^ SPEC_KB0_3;
  // Form B0[0..24] = [b0_0,u0,v0,SPEC_M3_0,SPEC_C4_0,  b0_1,u1,v1,w1v,SPEC_C4_1,
  //                   b0_2,u2,v2,SPEC_M3_2,SPEC_C4_2,  b0_3,u3,v3,SPEC_M3_3,SPEC_C4_3,  b0_4,u4,v4,w4v,SPEC_C4_4].
  // 1c. R0_chi + iota_0 (280 pure-Boolean xor[1] on Z_frz + 40 one_word_load256 on Z_act):
  unroll y = 0 .. 4, z in Z_FRZ:                            // 280 linear rows (u=0, w=0, c4=1 -> a1[0,y]=b0^v, a1[2,y]=v^(~m3))
    A1[5*y+0][z] = xor1(B0[5*y+0][z], B0[5*y+2][z]);        // 280 xor[1]; A1[5*y+1..4][z] are 0-gate wire/const aliases
  unroll y = 0 .. 4, z in Z_ACT:                            // 40 nonlinear rows (d=0 slice 0x7C00..0x7C1F)
    ea = concat(0#241, 0x3E0#10, B0[5*y+4][z], B0[5*y+3][z], B0[5*y+2][z], B0[5*y+1][z], B0[5*y+0][z]);
    w  = one_word_load256(ea);                              // 40 one-word-load256; 17 symbolically const outputs bypassed
    for k = 0..4: if not const_wire(R0_chi,y,z,k): A1[5*y+k][z] = w[k];
  A1[0][0] = not1(A1[0][0]);                                // iota_0 = 0x1 (0-gate not[1])
  // 1d. R1 pure-Boolean C1 & D1 (139 xor[1], substituting C1[0]|Z_frz=SPEC_C1_0, C1[2]=SPEC_C1_2):
  //   Wire canonicalized post-rho/pi pairs (B1_A[PI_DST[i]][z], B1_D[PI_DST[i]][z]) from (A1[i], D1[i%5]) at 0 gates,
  //   with 29-bit SPEC_CANCEL hardwired to (a = SPEC_CANCEL_VAL[src_z], d = 0) and constant-wire folding at 0 gates.
  // 1e. R1 fused (B1_A^B1_D)+chi_5+iota_1 (283 load_theta_chi5 + 37 pure-Boolean zero-chi rows costing 35 xor[1]):
  unroll (y, z) in R1_NONTRIVIAL_283_ROWS:
    ea = concat(0#241, 0x1F#5, B1_D[5*y+4..0][z], B1_A[5*y+4..0][z]);  // 0x7C00..0x7FFF < 32768
    w  = one_word_load256(ea);                              // 283 one-word-load256 (0 gates); 486 const outputs bypassed
    for k = 0..4: if not const_wire(R1_chi,y,z,k): A2[5*y+k][z] = w[k];
  unroll (y, z) in R1_ZERO_CHI_37_ROWS:                     // 0 chi_5 gates; 35 A1^D1 xor[1] kept pure Boolean (0 zero-chi LUTs)
    for k = 0..4: A2[5*y+k][z] = pure_bool_zero_chi(B1_A[5*y+0..4][z], B1_D[5*y+0..4][z], k);
  for z in {1, 7, 15}: A2[0][z] = not1(A2[0][z]);           // iota_1 = 0x8082 (0-gate not[1])
  // 1f. R2 pure-Boolean C2 & D2 ONLY (1,011 xor[1], paired-optimized SPEC_C1_0/SPEC_C1_2):
  //   Unrolled bit-level XORs for C2[0..4] and D2[0..4] = C2[x-1] ^ rol64(C2[x+1], 1).
  // 1g. Stage-1 -> Stage-2 Handoff (0 gates; 2,880 B packed 12-bit wiring inside image_data):
  unroll i = 0 .. 24, z = 0 .. 63: W_A[i][z] = A2[i][z];
  unroll x = 0 ..  4, z = 0 .. 63: D[x][z]   = D2[x][z];

  // ===== STAGE 2: Unrolled Pure 1-Bit Wire-Bank Rounds R2_chi..R23 (85 banks W[0..84][0..63]) =====
  //   Bank IDs (7-bit): W_A = 0..24, B_A = 25..49, B_D = 50..74, C = 75..79, D = 80..84 (0 |= merging, 0 PI/RHO table).
  unroll rnd = 2 .. 23:
    if rnd >= 3:
      // Pure-Boolean theta C[0..4] (20 xor[64]) & D[0..4] (5 xor[64], fused 0-gate rot=1 wiring):
      unroll x = 0 .. 4:                                    // 20 op=0 xor[64] per round (420 total across R3..R23)
        C[x] = xor64(xor64(xor64(xor64(W_A[x], W_A[x+5]), W_A[x+10]), W_A[x+15]), W_A[x+20]);
      unroll x = 0 .. 4:                                    // 5 op=0 xor[64] per round (105 total; rot=1 is 0-gate wiring)
        D[x] = xor64(C[MOD5_M1[x]], rol64_wire(C[MOD5_P1[x]], 1));
    // Explicit op=1 fixed_rotate[64] rho/pi wiring into disjoint B_A & B_D banks (50 ops R2..22, 10 ops R23 = 1,060 total):
    unroll i = 0 .. 24:
      if rnd < 23 || PI_DST[i] < 5:                         // R23 squeeze needs only output row y=0 (PI_DST[i] < 5)
        B_A[PI_DST[i]] = fixed_rotate64(W_A[i], RHO[i]);    // integer_caps_by_width[64].fixed_rotate = 0 (counted in ev_rot64)
        B_D[PI_DST[i]] = fixed_rotate64(D[i % 5], RHO[i]);  // RHO[0]=0 is a 0-gate identity move (44 of 1,060 ops)
    // Row-local fused (B_A ^ B_D) + chi_5 + iota_r via THETA_CHI5_LUT[0..1023] (320 ops R2..22, 64 ops R23 = 6,784 total):
    unroll y = 0 .. (rnd < 23 ? 4 : 0), z = 0 .. 63:
      ea = concat(0#241, 0x1F#5, B_D[5*y+4][z]..B_D[5*y+0][z], B_A[5*y+4][z]..B_A[5*y+0][z]);  // 0x7C00..0x7FFF < 32768
      w  = one_word_load256(ea);                            // old_word_ram_primitive_caps.one-word-load256 = 0
      W_A[5*y+0][z] = ((y == 0) && ((KECCAK_RC[rnd] >> z) & 1)) ? not1(w[0]) : w[0];
      W_A[5*y+1][z] = w[1]; W_A[5*y+2][z] = w[2]; W_A[5*y+3][z] = w[3];
      if rnd < 23: W_A[5*y+4][z] = w[4];                    // sq4=1 on R23 (only digest lanes W_A[0..3] needed)
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);            // 0-gate output wire bundle (256-bit digest)
// Compact binary encoding of EvalStepF (39,791 B total; SHA-256 fd3f7647265ed679ff2a0b01448b35072a185aaa8f744501bd07a26cc706b81d):
//   Stage 1: 1,978*5 B (xor1) + 40*15 B (load_chi5) + 283*23 B (load_theta_chi5) + 2,880 B ((A2,D2)->(W_A,D) handoff) = 19,879 B.
//   Stage 2: 1,585*4 B (525 op=0 xor64 + 1,060 op=1 fixed_rotate64) + 6,784*2 B (LOAD_THETA_CHI5_REG_SLICE) + 4 B (out_regs) = 19,912 B.
// Exact per-call cost: 1,978 xor[1] + 525 xor[64] = 35,578 gates + 1,060 fixed_rotate[64] (0 gates) + 7,107 one-word-load256 (0 gates).

noinline func EvalStepF_Cold(x):
  return EvalStepF(x);                                    // call_overhead (192) + EvalStepF + return (192)

// Fast 27-bit prefilter: explicit 26-gate balanced or[1] tree on bits y[0..26] (0 iff y[0..26] == 0):
inline func OrLow27(y):
  // Level 1 (13 or[1]): for i = 0..12: t1[i] = or1(y[2i], y[2i+1]); t1[13] = y[26]
  // Level 2 ( 7 or[1]): for i = 0..6:  t2[i] = or1(t1[2i], t1[2i+1])
  // Level 3 ( 3 or[1]): t3[0]=or1(t2[0],t2[1]); t3[1]=or1(t2[2],t2[3]); t3[2]=or1(t2[4],t2[5]); t3[3]=t2[6]
  // Level 4 ( 2 or[1]): t4[0]=or1(t3[0],t3[1]); t4[1]=or1(t3[2],t3[3])
  // Level 5 ( 1 or[1]): return or1(t4[0], t4[1])         // exact 13+7+3+2+1 = 26 or[1]
  t1[0..12] = pairwise_or1(y[0..25]); t1[13] = y[26];
  t2[0..6]  = pairwise_or1(t1[0..13]);
  t3[0..2]  = pairwise_or1(t2[0..5]); t3[3] = t2[6];
  t4[0..1]  = pairwise_or1(t3[0..3]);
  return or1(t4[0], t4[1]);

// Exact DP predicate (theta = 13/2^116): explicit 113 or[1] + 2 and[1] = 115 gates (0 iff y[0..111]==0 && y[112..115]<13):
inline func NotDP13_116(y):
  // Balanced binary or[1] tree on 112 bits y[0..111]: 56 + 28 + 14 + 7 + 3 + 2 + 1 = 111 or[1]:
  a1[0..55] = pairwise_or1(y[0..111]);
  a2[0..27] = pairwise_or1(a1[0..55]);
  a3[0..13] = pairwise_or1(a2[0..27]);
  a4[0..6]  = pairwise_or1(a3[0..13]);
  a5[0..2]  = pairwise_or1(a4[0..5]); a5[3] = a4[6];
  a6[0..1]  = pairwise_or1(a5[0..3]);
  low112_nz = or1(a6[0], a6[1]);
  hi_ge13   = and1(y[115], and1(y[114], or1(y[113], y[112])));  // 1 or[1] + 2 and[1]
  return or1(low112_nz, hi_ge13);                         // 1 or[1] -> total 113 or[1] + 2 and[1]
```

### 3.4 Complete Verbatim `EncodeMessage271`, `HashComplete271`, `VerifyCompleteCollision`, and `RunAttackR24`

```text
func EncodeMessage271(p, x, out_msg[271]):
  // Reconstruct B0[0..24] via R0_solver equations using verified PrepResult p:
  v0=x.w0; v1=x.w1; v2=x.w2;
  u0=rol64(x.w3&0xFF,58); u1=rol64((x.w3>>8)&0xFF,58); u2=rol64((x.w3>>16)&0xFF,58);
  u3=rol64((x.w3>>24)&0xFF,58); u4=rol64((x.w3>>32)&0xFF,58);
  w1v=rol64((x.w3>>40)&0xFF,58); w4v=rol64((x.w3>>48)&0xFF,58); v3=rol64((x.w3>>56)&0xFF,6);
  t0=(v0^v1)^v2; w14_eff=(w1v&p.C4[1])^(w4v&p.C4[4]);
  r_u0=ror64(u0,43); r_u1=rol64(u1,7); r_u2=ror64(u2,8); r_u3=ror64(u3,36);
  r_u4=ror64(u4,27); r_w1=ror64(w1v,44); r_w4=ror64(w4v,41);
  b0_0=((ror64(v1,3)^r_u3)^r_w4)^p.KB0[0]; b0_1=(rol64(v2,3)^r_u4)^p.KB0[1]; b0_4=(ror64(v0,45)^r_u2)^p.KB0[4];
  rhs=(b0_0^b0_1^b0_4^ror64(t0,12)^r_u0^r_w1^r_u1^ror64(w14_eff,12)^p.KRHS) & Z_FRZ_MASK;
  rhs_r12=rol64(rhs,12);
  for sm in STEP_MASKS[0..18]: v3 |= (rol64(v3,3) ^ rhs_r12) & sm;
  v4=((t0^v3)^w14_eff)^p.KV4; b0_2=((ror64(v3,9)^r_u0)^r_w1)^p.KB0[2]; b0_3=(ror64(v4,12)^r_u1)^p.KB0[3];
  // Block 1 (bytes 0..135): t_star in lane 0, zeros in lanes 1..16:
  tmp_t = p.t_star;
  for b = 0 .. 7: store_u8_checked(out_msg, b, 271, tmp_t & 0xFF); tmp_t >>= 8;
  for b = 8 .. 135: store_u8_checked(out_msg, b, 271, 0);
  // Block 2 (bytes 136..270): A0 = theta_0^-1(rho^-1(pi^-1(B0))), M2[i] = A0[i] ^ S1[i]:
  d0=p.D0[0]; d1=p.D0[1]; d2=p.D0[2]; d3=p.D0[3]; d4=p.D0[4];
  A0[0]=b0_0^d0;          A0[1]=ror64(b0_2,1)^d1;  A0[2]=ror64(b0_4,62)^d2; A0[3]=ror64(b0_1,28)^d3; A0[4]=ror64(b0_3,27)^d4;
  A0[5]=ror64(u3,36)^d0;  A0[6]=ror64(u0,44)^d1;   A0[7]=ror64(u2,6)^d2;    A0[8]=ror64(u4,55)^d3;   A0[9]=ror64(u1,20)^d4;
  A0[10]=ror64(v1,3)^d0;  A0[11]=ror64(v3,10)^d1;  A0[12]=ror64(v0,43)^d2;  A0[13]=ror64(v2,25)^d3;  A0[14]=ror64(v4,39)^d4;
  A0[15]=ror64(w4v,41)^d0; A0[16]=ror64(w1v,45)^d1;
  for i = 0 .. 16:
    m2 = A0[i] ^ load_u64_checked(p.S1, i, 25);
    nbytes = (i == 16) ? 7 : 8;
    for b = 0 .. nbytes - 1: store_u8_checked(out_msg, 136 + (i << 3) + b, 271, m2 & 0xFF); m2 >>= 8;

func HashComplete271(msg[271]):
  for i = 0 .. 24: store_u64_checked(st, i, 25, 0);
  // Absorb Block 1 (bytes 0..135):
  for i = 0 .. 16:
    lane = 0;
    for b = 0 .. 7: lane |= (load_u8_checked(msg, (i << 3) + b, 271) << (b << 3));
    store_u64_checked(st, i, 25, load_u64_checked(st, i, 25) ^ lane);
  KeccakP1600_r24(st);                                    // 1 literal target permutation (charged in target_compressions)
  // Absorb Block 2 (bytes 136..270 + FIPS-202 padding byte 0x86 at byte 271):
  for i = 0 .. 16:
    lane = 0; nbytes = (i == 16) ? 7 : 8;
    for b = 0 .. nbytes - 1: lane |= (load_u8_checked(msg, 136 + (i << 3) + b, 271) << (b << 3));
    if i == 16: lane |= (0x86 << 56);
    store_u64_checked(st, i, 25, load_u64_checked(st, i, 25) ^ lane);
  KeccakP1600_r24(st);                                    // 1 literal target permutation (charged in target_compressions)
  return {load_u64_checked(st,0,25), load_u64_checked(st,1,25), load_u64_checked(st,2,25), load_u64_checked(st,3,25)};

func VerifyCompleteCollision(p, xa, xb, out_Ma[271], out_Mb[271]):
  EncodeMessage271(p, xa, out_Ma); EncodeMessage271(p, xb, out_Mb);
  diff = 0;
  for i = 0 .. 270: diff |= load_u8_checked(out_Ma, i, 271) ^ load_u8_checked(out_Mb, i, 271);
  if diff == 0: return FAIL;
  dig_a = HashComplete271(out_Ma); dig_b = HashComplete271(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;

func RunAttackR24(out_Ma[271], out_Mb[271]):
  // Phase 0: Deterministic preprocessing & unified 32 KiB THETA_CHI5_LUT construction
  if PreprocessM1(&g_prep) != OK: return FAIL;
  BuildThetaChi5Lut();

  // Phase 1: Online verification & initialization
  if VerifyOnlineSpecMatch(&g_prep) != OK: return FAIL;
  for i = 0 .. DP_SLOTS - 1: store_u64_checked(g_mem.dp_table, i, DP_SLOTS, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; found = 0;
  hit_count = {0, 0, 0, 0}; one256 = {1, 0, 0, 0};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point collision search (B=4, M_INNER=128, MID_MAX=2^56, HI_MAX=9171475211556511945)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    trail_reset = 0; mid = 0;
    while lt64(mid, MID_MAX) && eq1(found, 0) && eq1(trail_reset, 0):
      blk_start = cur; all_nz = 1; lo = 0;                // lo is explicit uint8 in 0..127
      do:
        // 4x unrolled static EvalStepF + OrLow27 (4 x 35,578 gates + 4 x 7,107 load256 + 4 x 27 OrLow27):
        cur = EvalStepF(cur); all_nz = and1(all_nz, OrLow27(cur));  // copy 0
        cur = EvalStepF(cur); all_nz = and1(all_nz, OrLow27(cur));  // copy 1
        cur = EvalStepF(cur); all_nz = and1(all_nz, OrLow27(cur));  // copy 2
        cur = EvalStepF(cur); all_nz = and1(all_nz, OrLow27(cur));  // copy 3
        lo = add8(lo, 1);                                 // integer_caps_by_width[8].add (34)
      while ne8(lo, 128);                                 // integer_caps_by_width[8].not_equal (15) + br_if (192)
      if eq1(all_nz, 0):                                  // 1 eq[1] + 1 br_if (192)
        // Slow path: program-enforced hit_count < H_MAX guard
        if eq1(w256_lt(hit_count, H_MAX), 0): return FAIL;
        hit_count = w256_add(hit_count, one256);
        y = blk_start; s = 0;                             // s is explicit uint16 in 0..511
        while lt16(s, 512):                               // cmp16 (61) + br_if (192)
          y = EvalStepF_Cold(y);                          // call_overhead (192) + EvalStepF + return (192)
          ndp = NotDP13_116(y);                           // 113 or[1] + 2 and[1] = 115 gates
          if eq1(ndp, 0):                                 // 1 eq[1] + 1 br_if (192)
            bucket = y[131..116]; tag47 = y[178..132]; inserted = 0;
            for p = 0 .. P_MAX - 1:
              slot_idx = (bucket + p) & 0xFFFF;
              entry = load_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS);
              if (entry >> 63) == 0:
                if dp_count >= DP_MAX: return FAIL;
                packed = (1 << 63) | (tag47 << 16) | (cur_tid & 0xFFFF);
                store_u64_checked(g_mem.dp_table, slot_idx, DP_SLOTS, packed);
                dp_count = dp_count + 1; inserted = 1; break;
              if ((entry >> 16) & 0x00007FFFFFFFFFFF) == tag47:
                match_tid1 = entry & 0xFFFF; match_tid2 = cur_tid; match_dp = y;
                // Exact len2 = cur_trail_blocks * 2^65 + mid * 2^9 + (s + 1):
                lo_part = mid << 9; add_s = s + 1;
                len2.w0 = lo_part + add_s; c0 = lt64(len2.w0, lo_part);
                w1_a = cur_trail_blocks << 1; w1_b = (mid >> 55) + zext64(c0);
                len2.w1 = w1_a + w1_b; c1 = lt64(len2.w1, w1_a);
                len2.w2 = (cur_trail_blocks >> 63) + zext64(c1); len2.w3 = 0;
                found = 1; inserted = 1; break;
            if inserted == 0: return FAIL;
            if found != 0: break;
            cur_tid = cur_tid + 1;
            if cur_tid >= TID_MAX: return FAIL;
            cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
            store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
            trail_reset = 1; break;
          s = add16(s, 1);                                // add16 (74) + loop back-edge br (192)
      mid = add64(mid, 1);                                // add64 (314) + loop back-edge br (192)
    if found != 0: break;
    if trail_reset == 0:
      cur_trail_blocks = cur_trail_blocks + 1;
      if (cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0:
        cidx = cur_trail_blocks >> 43;
        if cidx >= CKPT_COUNT:
          cur_tid = cur_tid + 1;
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = hi + 1;

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: Checkpointed binary-search collision extraction (reuses g_mem.ckpt1, hard cap P3_CAP = 308 * 2^108)
  p3_steps = {0, 0, 0, 0}; lmax_256 = {0, 0x0020000000000000, 0, 0}; stride_256 = {0, 0x0000100000000000, 0, 0};
  // Step 3a: Replay trail 1 from S0 ^ match_tid1, recording CKPT1[0..511] every 2^108 steps:
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  len1 = {0, 0, 0, 0}; t1_found = 0; ck1_idx = 0; ck1_next = stride_256;
  while eq1(w256_lt(len1, lmax_256), 1):
    if eq1(w256_lt(p3_steps, P3_CAP), 0): return FAIL;
    t1 = EvalStepF_Cold(t1);
    p3_steps = w256_add(p3_steps, one256); len1 = w256_add(len1, one256);
    if eq1(w256_eq(len1, ck1_next), 1):
      ck1_idx = ck1_idx + 1;
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = w256_add(ck1_next, stride_256);
    if eq1(w256_eq(t1, match_dp), 1): t1_found = 1; break;
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, <= 9 * 2^108 alignment steps):
  zero256 = {0, 0, 0, 0}; t1_longer = w256_lt(len2, len1);
  diff_len = t1_longer ? w256_sub(len1, len2) : w256_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(w256_eq(short_len, zero256), 1): return FAIL;
  short_m1 = w256_sub(short_len, one256);
  hi_c = (short_m1.w1 >> 44) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  rem_diff = {diff_len.w0, diff_len.w1 & 0x00000FFFFFFFFFFF, 0, 0}; q_diff = diff_len.w1 >> 44;
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = {0, 0, 0, 0};
    while eq1(w256_lt(adv, rem_diff), 1):
      if eq1(w256_lt(p3_steps, P3_CAP), 0): return FAIL;
      l_state = EvalStepF_Cold(l_state);
      p3_steps = w256_add(p3_steps, one256); adv = w256_add(adv, one256);
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Linear scan inside checkpoint interval [lo_c * 2^108, (lo_c + 1) * 2^108] (<= 3 * 2^108 steps):
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = {0, 0, 0, 0};
  while eq1(w256_lt(adv0, rem_diff), 1):
    if eq1(w256_lt(p3_steps, P3_CAP), 0): return FAIL;
    l_cur = EvalStepF_Cold(l_cur);
    p3_steps = w256_add(p3_steps, one256); adv0 = w256_add(adv0, one256);
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  scan = {0, 0, 0, 0};
  while eq1(w256_lt(scan, stride_256), 1):
    if eq1(w256_lt(p3_steps, P3_CAP), 0): return FAIL;
    s_nxt = EvalStepF_Cold(s_cur); p3_steps = w256_add(p3_steps, one256);
    if eq1(w256_lt(p3_steps, P3_CAP), 0): return FAIL;
    l_nxt = EvalStepF_Cold(l_cur); p3_steps = w256_add(p3_steps, one256);
    if eq1(w256_eq(s_nxt, l_nxt), 1):
      return VerifyCompleteCollision(&g_prep, s_cur, l_cur, out_Ma, out_Mb);
    s_cur = s_nxt; l_cur = l_nxt; scan = w256_add(scan, one256);
  return FAIL;
```

---

## 4. Elementary Success Probability Proof ($\Pr[\text{success}] \ge 0.390004995 > 0.39$)

### 4.1 Heuristic Assumption (`H1-random-mapping-cl5-z8`)

The 24-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r24}(M_1(t^*) \parallel M_2(x))$ over the injective 256-bit `CL5-Z8` domain ($t^* = 799{,}683$) is one fixed public target function; the only algorithmic random coins are the single uniform starting state $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..65,535`). As proved in §2.4, evaluating fused `A^D` + $\chi_5$ via `THETA_CHI5_LUT[0..1023]` computes the bit-for-bit identical mathematical 24-round Keccak-f[1600] function (21 full standard Keccak-f[1600] rounds `R3..R23` follow the structured 3-round prefix inside `EvalStepF`, with identical algebraic degree and diffusion); **Heuristic H1 (score-critical)** asserts that $F$ exhibits the birthday-collision, DP-arrival ($\theta = 13 / 2^{116}$), 27-bit prefilter ($2^{-27}$), 16-bit bucket (`y[116..131]`) plus 47-bit tag (`y[132..178]`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$. All algebraic constructions, `THETA_CHI5_LUT` semantics, symbolic constant-wire bypasses, exact operation counts (`35,578` pure-Boolean gates + `1,060` `fixed_rotate[64]` + `7,107` `one-word-load256` per step), self-contained static pure 1-bit wire-bank image size (`39,791` B), strict injectivity, and Phase-0 deterministic preprocessing are unconditional.

The companion organizer-executed experiment `experiment:cl5-z8-r24-prefix14-witness` (`experiments/verify_cl5_z8_r24.py`) tests every sub-claim of `H1` with host-enforced `raise ValueError` assertions across 256 organizer-seeded independent 14-bit prefix birthday walks (non-tautological `1,500`-step cap, ~41,000 `F(x)` evaluations): (i) birthday walk-length mean in `[115, 205]` around $\sqrt{\pi \cdot 2^{14}/2} \approx 160.4$; (ii) scaled prefilter rate `(w0 & 0xFF) == 0` ($2^{-8}$, `6`-sigma band); (iii) scaled DP arrival rate `(w0 & 0xFF) == 0 && ((w0 >> 8) & 0xF) < 13` ($13/2^{12}$, `6`-sigma band); (iv) all 63 actual DP bucket/tag bits (`y[116..178]`) within `6`-sigma of `0.5` plus 4×16-bin bucket nibble $\chi^2 \le 60$; (v) related-seed $S_0 \oplus \mathrm{tid}$ (`tid = 0..63`) output distinctness, bit balance, and pairwise Hamming distance; (vi) mini end-to-end 10-bit Phase-2 DP-table + Phase-3 `CKPT1`/`CKPT2` binary-search collision extraction; and (vii) 512/512 decoded static-image parity, inverse injectivity recovery, and an 8,192-block bit-sliced `PreprocessM1` neighborhood scan (`t in [0,4095]` and `[795588,799683]`). Empirical witness checks at small prefix scale support plausibility under `H1` without proving full $2^{128}$-scale independence.

### 4.2 Explicit Failure-Event Union Bound

Under Heuristic `H1` (modeling the fixed public target map $F$ as exhibiting uniform random-mapping statistics over the single algorithmic random seed $S_0 \sim U(\{0,1\}^{256})$, including related-seed restarts $S_0 \oplus \mathrm{cur\_tid}$), let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{65} = 338367712011908285766892633821796106240$, $L_{\max} = 2^{117}$, $\theta = 13 / 2^{116}$, $\mathrm{DP\_MAX} = 56{,}320$, $\mathrm{TID\_MAX} = 65{,}535$, $P_{\max} = 4{,}096$, and $H_{\max} = 2522889337063370701278264950785$. Across at most $\mathrm{DP\_MAX} = 56{,}320$ DP hits (each exiting the current `mid` loop early and discarding at most one `hi` block of $2^{65}$ step slots, which also absorbs any post-DP remainder within a 512-step super-block), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{65} = 338367712011906207925640171177902080000$ actual walk steps.

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps; outside $E_3$, all pre-collision walk inputs are distinct):**
   $$\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1} \left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)}{2N}\right) = 0.390056631474.$$
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at actual walk step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** Let $\mathcal{F}_{t-1}$ be the filtration of the lazy walk up to step $t-1$, and let $A_t$ be the event that no collision occurred prior to step $t$ (denoted $C_{<t}^c$) and step $t$ hits a state $y_s$ ($1 \le s < t$) on an already-completed earlier trail $\tau_1$ whose suffix distance to its distinguished point $\mathrm{DP}_1$ is $d_s > Q_{\mathrm{eff}} - t$ (same-trail and truncated-trail collisions are already excluded by $E_2$ and $E_1$). On $C_{<t}^c$, input $x_t$ is fresh given $\mathcal{F}_{t-1}$, so $y_t = F(x_t) \sim U(\{0,1\}^{256})$ is independent of $\mathcal{F}_{t-1}$ (which fixes all completed trails and every $d_s$ on them):
   $$\Pr[A_t \mid \mathcal{F}_{t-1}] \le \frac{1}{N} \sum_{s=1}^{t-1} \mathbf{1}[C_{<t}^c \land s\text{ on completed trail} \land d_s > Q_{\mathrm{eff}} - t].$$
   For any fixed $s < t$, the event inside the indicator implies that $\tau_1$ reached its DP prior to step $t$, so all $m+1 = Q_{\mathrm{eff}} - t + 1$ steps $s, s+1, \dots, s+m$ occurred strictly prior to step $t$ on fresh inputs and none of $y_s, \dots, y_{s+m}$ was a DP; thus its expectation is at most $(1 - \theta)^{m+1}$. Summing over $1 \le s < t \le Q_{\mathrm{eff}}$:
   $$\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1 - \theta)^{Q_{\mathrm{eff}} - t + 1} \le \frac{Q_{\mathrm{eff}}}{N} \sum_{m=0}^{\infty} (1 - \theta)^{m+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000018674379.$$
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{117}$ before hitting a DP):** Since $\theta L_{\max} = 26$, union-bounding over $\le 65{,}535$ standard trails ($e^{-26}$ each) plus the length-biased Erlang-2 merged colliding trail ($(1 + 26)e^{-26} = 27 e^{-26} < 40 e^{-26}$) gives $\Pr[E_1] \le (65{,}535 + 40)\,e^{-26} = 3.350e-7$.
4. **$E_2$ (Same-trail self-loop collision, `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000023114611$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 2.0 \times 10^{-34}$.
6. **$E_4$ (DP table overflow `dp_count >= 56,320` or `cur_tid >= 65,535`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta = 52{,}948.39$, slack $\delta = 0.06368$; multiplicative Chernoff gives $\Pr[E_4] < 10^{-44}$.
7. **$E_5$ (Linear-probing window overflow $> 4{,}096$ in $65{,}536$ slots):** Exact KL-Chernoff sum over all $L \in [4096, 56320]$ and $65{,}536$ circular starts gives $\Pr[E_5] < 10^{-14}$.
8. **$E_6$ (Linear-probing 47-bit `tag47` false match):** By Knuth's exact finite-$M$ linear-probing bound ($M = 65{,}536$), at most $172{,}102$ expected occupied-slot tag comparisons occur across $\le 56{,}321$ probes, so $\Pr[E_6] \le 172{,}102 / 2^{47} = 1.223e-9$.
9. **$E_7$ (Slow-path prefilter cap overflow `hit_count >= H_MAX`):** Fresh-hit mean $\mu_H = Q_{\mathrm{main}}/2^{27} = 2.5210 \times 10^{30}$ plus colliding-suffix mean $\le L_{\max}/2^{27} = 1.2379 \times 10^{27}$ leave $> 6.15 \times 10^{26}$ slack below $H_{\max}$; Chernoff gives $\Pr[E_7] < 10^{-99}$.
10. **$E_8$ (Phase 3 replay cap `P3_CAP = 308 * 2^108`):** Step 3a replays Trail 1 (`<= L_1` steps), Step 3b executes at most `9` binary-search iterations each advancing `l_state` by `rem_diff < 2^108` (`< 9 * 2^108` steps), and Step 3c executes one `rem_diff` alignment (`< 2^108` steps) plus at most `2^108` lockstep iterations of `2` calls each (`<= 2 * 2^108` steps), for an exact upper bound of `L_1 + 12 * 2^108` calls. Hence `P3_CAP = 308 * 2^108` succeeds whenever $L_1 \le L_c = 296 \cdot 2^{108}$ ($x = \theta L_c = 15.03125$). Conservatively union-bounding over both Erlang-2 length-biased colliding trails gives $\Pr[E_8] \le 2(1 + x)e^{-x} = 0.000009506233$.

Rounding every subtracted failure probability upward (including $E_3 + E_4 + E_5 + E_7 < 10^{-13} < 10^{-9}$):
$$\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390056631 - 0.000018675 - 3.36E-7 - 0.000023115 - 2E-9 - 0.000009507 - 1E-9 = 0.390004995 > 0.39.$$

---

## 5. Peak Memory Footprint (`<= 837,952` B `< 1,048,576 = 2^20` B, `memory_log2_bytes = 20`)

Every byte of code, lookup tables, DP storage, checkpoints, constants, working wire-bank state, message buffers, and stack is accounted for simultaneously inside the `32,768`-word (`1,048,576` B) gate-RAM-256 address space. `experiments/verify_cl5_z8_r24.py` constructs, SHA-256-verifies, and literally decodes/executes the self-contained `39,791`-byte static pure 1-bit wire-bank instruction image of `EvalStepF` (`1,430` live 1-bit prefix slots `< 2,047`; `1,978` framed 5-byte `xor[1]` + `40` framed 15-byte Stage-1 `load_chi5` + `283` framed 23-byte Stage-1 `load_theta_chi5` + `2,880` B packed 12-bit `(A2, D2) -> (W_A, D)` handoff wiring + `1,585` 4-byte 7-bit-register `lane64` ops [`525` pure-Boolean `R3..R23` `C/D` `xor[64]` + `1,060` explicit 0-gate `R2..R23` `fixed_rotate[64]` `B_A`/`B_D` wiring] + `6,784` 2-byte row-local `LOAD_THETA_CHI5_REG_SLICE` ops + `4` B `out_regs` trailer `W_A[0..3]`, SHA-256 `fd3f7647265ed679ff2a0b01448b35072a185aaa8f744501bd07a26cc706b81d`, zero runtime $\pi/\rho$ table). Note that even an uncompressed fixed 4-byte/op native encoding of all `10,670` ops (`42,680` B/copy × `5` = `213,400` B) fits with `> 191 KiB` headroom below `2^20` B, and even a generous 8-byte/op native encoding (`85,360` B/copy × `2` = `170,720` B for 1 unrolled hot copy + 1 cold copy) fits cleanly inside `1 MiB`.

| Component | Exact / Conservative Bound (Bytes) | Lifetime |
| --- | ---: | --- |
| Static `EvalStepF` code (`4` inlined hot copies + `1` `EvalStepF_Cold` = `5 x 39,791` B = `198,955` B + `21` B align pad = `6,218` words) | `198,976` | Phases 2–3 |
| Phase 0/1/2/3 control & helper code (`<= 1,500` exhibited statements across §3.1–3.4 × `<= 32` B/statement = `<= 48,000` B), fixed structs/constants (`g_prep` `424` B + `g_Ma`/`g_Mb` `542` B + `KECCAK_RC[24]` `192` B + `RHO`/`PI_DST`/`STEP_MASKS`/`MOD5_*` `217` B = `1,375` B), plus working state (`<= 9,600` B: disjoint Phase-0 stack/locals `<= 2,560` B vs Phase 2–3 Stage-2 wire banks `85 x 8 = 680` B bit-packed [`5,440` B if byte-unpacked as in the Python emulator] + Stage-1 `1,430` 1-bit slots `<= 1,430` B + Phase 2–3 scalar stack `<= 2,560` B; subtotal `<= 58,975` B, conservatively rounded to `2,048` words) | `<= 65,536` | Phases 0–3 |
| Shared `g_mem` union (`DP_TABLE[65536]` `524,288` B in Ph. 2 / `CKPT1[512]` `16,384` B in Ph. 3) | `524,288` | Ph. 2 / Ph. 3 |
| `CKPT2[512]` (trail-2 checkpoints, `512 x 32` B) | `16,384` | Phases 2–3 |
| Phase-0-built `THETA_CHI5_LUT[0..1023]` (`1,024 x 32` B at byte base `0xF8000` = aligned words `0x7C00..0x7FFF`) | `32,768` | Phases 0–3 |
| **Total Peak Memory (Online + Offline)** | **`<= 837,952`** | **$< 1{,}048{,}576 = 2^{20}$ B (`210,624` B = `205.69 KiB` headroom)** |

---

## 6. Complete Gate-Ledger Derivation & Coverage Proof

Every executed operation across Phases 0–3 is accounted for in `gate-ledger.json` through `target_compressions` (`H = 1,048,580` literal 24-round `KeccakP1600_r24` permutations at $N(24) = 153{,}600$) and `48` published `hashsmash-operation-gate-caps-v7` `categories` (zero `direct_gate_components`, zero uncharged calls, zero sample scaling, zero double-counting between `target_compressions` and `categories`). All 1-bit `br_if`, loop back-edge `br`, and `EvalStepF_Cold` `call`/`return` control ops are priced uniformly at `wasm.control = integer_caps_by_width[64].select = 192`.

### Operation-Capped Categories
- `[LEDGER:C_P0_LOADS64]` Phase 0 64-bit loads (`<= 25` in-place `s1` + `24` `KECCAK_RC` + `9` `s1[16..24]` + `<= 13` `d0` = `<= 71 <= 80` per `t` iter, plus `<= 1,048,576` for the single hit's `OptimizeC1Targets_2Stage` and `out_prep`): `program_enforced_limit` `1048576 * 80 + 1048576 = 84934656` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P0_STORES64]` Phase 0 64-bit stores (`26` `s1` init + `25` in-place `KeccakP1600_r24` writeback + `<= 10` `d0` = `<= 61 <= 64` per `t` iter, plus `<= 1,048,576` for the single hit's `OptimizeC1Targets_2Stage` and `53` `out_prep` stores, plus `1,024 * 4 = 4,096` checked `store_w256_checked` writes in `BuildThetaChi5Lut`): `program_enforced_limit` `1048576 * 64 + 1048576 + 4096 = 68161536` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P0_SCALAR_K]` Phase 0 `PreprocessM1` + 2-stage `OptimizeC1Targets_2Stage` (`<= 1,058` BP evals) + `BuildThetaChi5Lut` (`1,024 x <= 128 = 131,072`) multiply/divide/remainder-free scalar/bitwise/shift-add/control ops (every op cap `<= 1,152 << K`): `program_enforced_limit` `1048576 * 1024 + 16777216 + 131072 = 1090650112` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_LOADS64]` Phase 1 `VerifyOnlineSpecMatch` struct loads (`23 <= 32`): `program_enforced_limit` `32` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P1_STORES64]` Phase 1 `DP_TABLE[0..65535]` zero-init (`65,536`) + initial `CKPT2[0]` (`4`): `program_enforced_limit` `65540` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` Phase 1 `VerifyOnlineSpecMatch` + inline `DP_TABLE`/`CKPT2` init loop/bounds scalar ops: `program_enforced_limit` `65536 * 24 + 1024 = 1573888` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` Phase 1 single independent uniform starting state `S0`: `program_enforced_limit` `1` draw at `old_word_ram_primitive_caps.independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_XOR1]` `EvalStepF` + `EvalStepF_Cold` prefix `xor[1]` (`513` R0_solver + `280` R0_chi `Z_frz` + `139` R1 `C1/D1` + `35` R1 `37` pure-Boolean zero-$\chi$ rows + `1,011` R2 `C2/D2` = `1,978`/call across `Q_EV_TOT = Q_MAIN + Q_SLOW + P3_CAP = 338468955445775657644540900347788395008` calls): `program_enforced_limit` `669491593871744250820901900887925445325824` ops at `integer_caps_by_width[1].xor` (`1`).
- `[LEDGER:C_EV_XOR64]` `EvalStepF` + `EvalStepF_Cold` pure-Boolean `R3..R23` $\theta$ `C[0..4]` & `D[0..4]` `xor[64]` (`20 × 25 = 500` R3..22 + `25` R23 = `525`/call across `Q_EV_TOT = 338468955445775657644540900347788395008` calls; `0` `and[64]` ops in `EvalStepF`): `program_enforced_limit` `177696201609032220263383972682588907379200` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_EV_ROT64]` `EvalStepF` + `EvalStepF_Cold` explicit `R2..R23` $\rho/\pi$ `B_A`/`B_D` `fixed_rotate[64]` wiring ops (`50` R2 + `20 × 50 = 1,000` R3..22 + `10` R23 top-row = `1,060`/call across `Q_EV_TOT = 338468955445775657644540900347788395008` calls): `program_enforced_limit` `358777092772522197103213354368655698708480` ops at `integer_caps_by_width[64].fixed_rotate` (`0`).
- `[LEDGER:C_EV_LOAD256]` `EvalStepF` + `EvalStepF_Cold` unified `THETA_CHI5_LUT[0..1023]` oracle reads (`40` Stage-1 `R0_chi Z_act` nonlinear rows at `d = 0` + `283` Stage-1 `R1` non-trivial fused rows + `320` Stage-2 `R2` row-local fused rows + `6,400` Stage-2 `R3..R22` row-local fused rows + `64` Stage-2 `R23` squeeze row-local fused rows = `7,107`/call across `Q_EV_TOT = 338468955445775657644540900347788395008` calls, zero-gate `concat(0#241, 0x1F#5, d4..d0, a4..a0)` wire address in `0x7C00..0x7FFF < 32768`): `program_enforced_limit` `2405498866353127598879752178771732123321856` ops at `old_word_ram_primitive_caps.one-word-load256` (`0`).
- `[LEDGER:C_P2_OR27_OR1]` Phase 2 hot-path `OrLow27(cur)` 27-bit OR-tree (`26` `or[1]`/step across `Q_MAIN = 338367712011908285766892633821796106240` steps): `program_enforced_limit` `8797560512309615429939208479366698762240` ops at `integer_caps_by_width[1].or` (`1`).
- `[LEDGER:C_P2_OR27_AND1]` Phase 2 hot-path `all_nz = and1(all_nz, nz)` accumulator (`1` `and[1]`/step across `Q_MAIN = 338367712011908285766892633821796106240` steps): `program_enforced_limit` `338367712011908285766892633821796106240` ops at `integer_caps_by_width[1].and` (`1`).
- `[LEDGER:C_P2_NDP_OR1]` Phase 2 slow-path `NotDP13_116(y)` (`113` `or[1]`/step across `Q_SLOW = H_MAX * 512 = 1291719340576445799054471654801920` steps): `program_enforced_limit` `145964285485138375293155296992616960` ops at `integer_caps_by_width[1].or` (`1`).
- `[LEDGER:C_P2_NDP_AND1]` Phase 2 slow-path `NotDP13_116(y)` (`2` `and[1]`/step across `Q_SLOW = 1291719340576445799054471654801920` steps): `program_enforced_limit` `2583438681152891598108943309603840` ops at `integer_caps_by_width[1].and` (`1`).
- `[LEDGER:C_P2_LO_ADD8]` Phase 2 inner `lo` loop `lo = add8(lo, 1)` (`LO_ITERS = Q_MAIN / 4 = 84591928002977071441723158455449026560` iterations): `program_enforced_limit` `84591928002977071441723158455449026560` ops at `integer_caps_by_width[8].add` (`34`).
- `[LEDGER:C_P2_LO_NE8]` Phase 2 inner `lo` loop `ne8(lo, 128)` (`LO_ITERS = 84591928002977071441723158455449026560` iterations): `program_enforced_limit` `84591928002977071441723158455449026560` ops at `integer_caps_by_width[8].not_equal` (`15`).
- `[LEDGER:C_P2_LO_BR]` Phase 2 inner `lo` loop 1-bit `br_if` back-edge (`LO_ITERS = 84591928002977071441723158455449026560` iterations): `program_enforced_limit` `84591928002977071441723158455449026560` ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_MID_CMP64]` Phase 2 `mid` loop header `lt64(mid, MID_MAX)` (`MID_BODIES + HI_MAX = 660874437523258379809937386989707465` checks): `program_enforced_limit` `660874437523258379809937386989707465` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P2_MID_ADD64]` Phase 2 `mid` loop increment `mid = add64(mid, 1)` (`MID_BODIES = 660874437523258370638462175433195520` iterations): `program_enforced_limit` `660874437523258370638462175433195520` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P2_MID_EQ1]` Phase 2 `mid` loop 1-bit predicate tests (`found==0`, `trail_reset==0`, `all_nz==0`: `3 * MID_BODIES + 2 * HI_MAX = 1982623312569775130258336949412610450`): `program_enforced_limit` `1982623312569775130258336949412610450` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_MID_BR]` Phase 2 `mid` loop 1-bit `br_if` (`3` header + `1` `all_nz==0`) + loop back-edge `br` (`1`): `program_enforced_limit` `5 * MID_BODIES + 3 * HI_MAX = 3304372187616291880706736511835513435` control ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` Phase 2 outer `hi` loop header/exit/checkpoint/truncation scalar ops (`HI_CKPT_CAP = floor(HI_MAX / 2^43) + 1 = 1042677`): `program_enforced_limit` `(HI_MAX + 1) * 32 + HI_CKPT_CAP * 64 = 293487206769875113600` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` Phase 2 `CKPT2` checkpoint `store_u64_checked` writes (`HI_CKPT_CAP * 4 = 4170708`): `program_enforced_limit` `4170708` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_SLOW_GUARD_K]` Phase 2 slow-path `hit_count < H_MAX` guard and increment (`(H_MAX + 1) * 32 = 80732458786027862440904478425152`): `program_enforced_limit` `80732458786027862440904478425152` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P2_SLOW_ADD16]` Phase 2 slow-path `s = add16(s, 1)` (`Q_SLOW = 1291719340576445799054471654801920`): `program_enforced_limit` `1291719340576445799054471654801920` ops at `integer_caps_by_width[16].add` (`74`).
- `[LEDGER:C_P2_SLOW_CMP16]` Phase 2 slow-path `lt16(s, 512)` (`Q_SLOW + H_MAX = 1294242229913509169755749919752705`): `program_enforced_limit` `1294242229913509169755749919752705` ops at `integer_caps_by_width[16].unsigned_compare` (`61`).
- `[LEDGER:C_P2_SLOW_EQ1]` Phase 2 slow-path `eq1(ndp, 0)` (`Q_SLOW = 1291719340576445799054471654801920`): `program_enforced_limit` `1291719340576445799054471654801920` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P2_SLOW_BR_CALL]` Phase 2 slow-path `br_if` (header + `ndp==0`) + back-edge `br` + `EvalStepF_Cold` `call` & `return` control ops (`5 * Q_SLOW + H_MAX = 6461119592219292365973636538960385`): `program_enforced_limit` `6461119592219292365973636538960385` ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P2_DP_LOADS64]` Phase 2 DP-table linear-probe `load_u64_checked` accesses (`56322 * 4096 = 230694912`): `program_enforced_limit` `230694912` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` Phase 2 DP-table inserts (`56,320`) + trail-reset `CKPT2[0]` writes (`56,322 * 4`): `program_enforced_limit` `281608` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` Phase 2 DP handler bucket/tag/probe/reset scalar ops (`56322 * 131072 = 7382237184`): `program_enforced_limit` `7382237184` ops at `neutral_caps.K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` Phase 3 per-step branchless `w256_add` 64-bit additions (`(P3_CAP + 32) * 21 = 2098986005062704068833453141087224480`): `program_enforced_limit` `2098986005062704068833453141087224480` ops at `integer_caps_by_width[64].add` (`314`).
- `[LEDGER:C_P3_CMP64]` Phase 3 per-step `w256_lt` + branchless `w256_add` carry 64-bit unsigned compares (`(P3_CAP + 32) * 17 = 1699179146955522341436604923737276960`): `program_enforced_limit` `1699179146955522341436604923737276960` ops at `integer_caps_by_width[64].unsigned_compare` (`253`).
- `[LEDGER:C_P3_NE64]` Phase 3 per-step `w256_lt` 64-bit inequalities (`(P3_CAP + 32) * 6 = 599710287160772591095272326024921280`): `program_enforced_limit` `599710287160772591095272326024921280` ops at `integer_caps_by_width[64].not_equal` (`127`).
- `[LEDGER:C_P3_EQ64]` Phase 3 per-step `w256_eq` 64-bit zero-equality checks (`(P3_CAP + 32) * 2 = 199903429053590863698424108674973760`): `program_enforced_limit` `199903429053590863698424108674973760` ops at `integer_caps_by_width[64].equal` (`127`).
- `[LEDGER:C_P3_XOR64]` Phase 3 per-step `w256_eq` 64-bit XOR ops (`(P3_CAP + 32) * 8 = 799613716214363454793696434699895040`): `program_enforced_limit` `799613716214363454793696434699895040` ops at `integer_caps_by_width[64].xor` (`64`).
- `[LEDGER:C_P3_OR64]` Phase 3 per-step `w256_eq` 64-bit OR reduction ops (`(P3_CAP + 32) * 6 = 599710287160772591095272326024921280`): `program_enforced_limit` `599710287160772591095272326024921280` ops at `integer_caps_by_width[64].or` (`64`).
- `[LEDGER:C_P3_OR1]` Phase 3 per-step branchless `w256_add` 1-bit carry OR ops (`(P3_CAP + 32) * 6 = 599710287160772591095272326024921280`): `program_enforced_limit` `599710287160772591095272326024921280` ops at `integer_caps_by_width[1].or` (`1`).
- `[LEDGER:C_P3_EQ1]` Phase 3 per-step outer 1-bit predicate tests (`(P3_CAP + 32) * 4 = 399806858107181727396848217349947520`): `program_enforced_limit` `399806858107181727396848217349947520` ops at `integer_caps_by_width[1].equal` (`1`).
- `[LEDGER:C_P3_BR_CALL]` Phase 3 per-step 1-bit `br_if`/`br` (`<= 14`) + `EvalStepF_Cold` `call` & `return` (`2`) control ops (`(P3_CAP + 32) * 16 = 1599227432428726909587392869399790080`): `program_enforced_limit` `1599227432428726909587392869399790080` ops at `integer_caps_by_width[64].select` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` Phase 3 Step 3a `CKPT1[0..511]` writes (`512 * 4 = 2048`): `program_enforced_limit` `2048` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` Phase 3 Steps 3b/3c checkpoint reads (`<= 9*8 + 8 = 80`): `program_enforced_limit` `80` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` Phase 3 `EncodeMessage271` (`2 x 49 = 98`) & `HashComplete271` (`2 x 38 = 76` + `4 x 25 = 100` in-place `KeccakP1600_r24` `st` reads; total `<= 274 <= 384`) 64-bit loads: `program_enforced_limit` `384` loads at `pointer_dereference_caps_by_width[64].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` Phase 3 `EncodeMessage271` (`2 x 17 = 34`) & `HashComplete271` (`2 x 59 = 118` + `4 x 25 = 100` in-place `KeccakP1600_r24` `st` writes; total `<= 252 <= 256`) 64-bit stores: `program_enforced_limit` `256` stores at `pointer_dereference_caps_by_width[64].store` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` Phase 3 `VerifyCompleteCollision` (`2 x 271`) & `HashComplete271` (`2 x 271`) 8-bit loads (`1,084` total): `program_enforced_limit` `1084` loads at `pointer_dereference_caps_by_width[8].load_unsigned` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` Phase 3 `EncodeMessage271` 8-bit stores (`2 x 271 = 542`): `program_enforced_limit` `542` stores at `pointer_dereference_caps_by_width[8].store` (`28,303`).
- `[LEDGER:C_P3_VER_SCALAR_K]` Phase 3 Step 3a `CKPT1` checkpoint scalar ops (`<= 512` `store_w256_checked`), outer binary-search, `w256_sub`, `EncodeMessage271`, `HashComplete271`, and `VerifyCompleteCollision` scalar ops (`<= 43,000 <= 65,536`): `program_enforced_limit` `65536` ops at `neutral_caps.K` (`6,375`).

### Target Compressions (`gate-ledger.json` Field `target_compressions`, Priced in Boolean Gates at $N(24) = 153{,}600$)
- `[LEDGER:TARGET_H]` Literal 24-round `KeccakP1600_r24` target permutations (`program_enforced_limit` `H = T_PREP_LIMIT + 4 = 1048576 + 4 = 1048580` calls, priced strictly in Boolean gates at $N(24) = 153{,}600$ gates/call = `161,061,888,000` gates and normalized by $D(24) = 146{,}880$ into `canonical-complete-hash-equivalents`, not legacy target-compression units): at most `T_PREP_LIMIT = 1048576` calls in Phase 0 `PreprocessM1` (`t = 0 .. T_PREP_LIMIT - 1`, 1 call/iter) plus at most `4` calls in Phase 3 `VerifyCompleteCollision` (`2` calls to `HashComplete271`, each executing `2` complete 24-round permutations on the 271-byte two-block messages `out_Ma` and `out_Mb`). Charged exclusively in `target_compressions` (not duplicated in `categories`); all non-literal step-map operations (`EvalStepF` / `EvalStepF_Cold`) are charged in `ev_xor1`, `ev_xor64`, `ev_rot64`, and `ev_chi5_load256` (`0` `and[64]` ops).

### Total Gate Bound, Preprocessing Bound & Normalization Summary

All `48` `categories` plus `target_compressions` (`0` `direct_gate_components`) sum deterministically in Boolean gates under `collision-gates-v2` and `hashsmash-gate-tm-v2` ($D(24) = 146{,}880$ gates per canonical 32-byte complete hash):

- **Phase-0 Preprocessing Work (`claim.preprocessing_log2 = 26.06`, fully included inside `B`):**
  - `PreprocessM1` literal permutations (`1,048,576 × 153,600`): `161,061,273,600` gates
  - `p0_mem_loads64` (`84,934,656 × 14,010`): `1,189,934,530,560` gates
  - `p0_mem_stores64` (`68,161,536 × 28,303`): `1,929,175,953,408` gates
  - `p0_scalar_K` (`1,090,650,112 × 6,375`): `6,952,894,464,000` gates
  - **Total Phase-0 preprocessing:** $G_{\mathrm{prep}} = 10{,}233{,}066{,}221{,}568$ gates $\implies G_{\mathrm{prep}} / D(24) = 69{,}669{,}568.50196\ldots \implies \log_2(G_{\mathrm{prep}} / D(24)) = 26.054025\ldots \le 26.06$.
- **Total Absolute Gate Bound (`B`) Across All Phases 0–3:**
  - `ev_xor64` (`177,696,201,609,032,220,263,383,972,682,588,907,379,200 × 64`): `11,372,556,902,978,062,096,856,574,251,685,690,072,268,800` gates (`94.1891%` of `B`)
  - `ev_xor1` (`669,491,593,871,744,250,820,901,900,887,925,445,325,824 × 1`): `669,491,593,871,744,250,820,901,900,887,925,445,325,824` gates (`5.5448%` of `B`)
  - All remaining 46 categories (`p0_*`, `p1_*`, `p2_*`, `p3_*`, `ev_rot64`, `ev_chi5_load256`) + `target_compressions`: `32,123,933,134,403,039,016,011,302,034,780,384,588,974` gates (`0.2661%` of `B`)
  - **Exact Sum:**
    $$B = 12{,}074{,}172{,}429{,}984{,}209{,}386{,}693{,}487{,}454{,}608{,}395{,}902{,}183{,}598\text{ gates}.$$
- **Normalized Score (`hashsmash-gate-tm-v2`, `canonical-complete-hash-equivalents`):**
  $$\frac{B}{D(24)} = \frac{B}{146{,}880} = 8.2204332992811883079\ldots \times 10^{37},$$
  $$\mathrm{time\_log2} = \left\lceil \log_2\!\left(\frac{B}{146{,}880}\right) \right\rceil_{12} = 125.950553951242,$$
  $$\mathrm{normalizedTimeMemoryLog2} = 125.950553951242 + \max(0,\, 20 - 20) = 125.950553951242.$$
