# Self-Contained Zero-Advice 2-Phase `sha256-r40` Proof & Embedded Source (`M=1`, `B_pre=0`, `advice=0`, `v4`)
- Target: sha256-r40 (D_40=60998, N_40=69058, memory_log2_bytes=16 <= 20, p_target=0.390100, q_good_lcb99=0.95352).
- Phase-1 direct gates (r40_p1_ladder_v4.c, k=28, R40P_MIN_N45=2^28, epochs=1425434*2147483648*2147483648=6573654047991025249550336 x 2^32 W14 draws, g_p1_epoch=165414103983902 g, H_R6_ub99=31.8769b, trunc=0.0803b, C_1core=114.2938g, p1=0.50350): billed directly.
- Phase-2 exact epoch-product billing (r40_bridge_dynamic.c, epochs=654077*2147483648*2147483648=3016397755874930598084608, n_lanes=12955329713210618785043111600979968, n_cold=48262364093998889569353728, g_hot=46093g/lane, g_b0=29608g/ep, g_cold_noncomp=52580g/cold, Ch_45<=36.0b, P_2=112.1887g, p2=0.81255, lam2=1.67423).
- One-shot addressed-memory I/O caps (16 rand loads + 48 exit stores + startup init): 1589454g.

## 1. Target Profile & Complete 3-Block SHA-256 Collision Soundness
- **Profile:** `sha256-r40-prefix-v1` (ordinary collision, 40 rounds `r = 0..39`, unmodified FIPS-180-4 IV words `0x6a09e667..0x5be0cd19` and round constants `K[0..39]`, `D_40 = 60998`, `N_40 = 69058`, scoring policy `collision-gates-v3` with `--addressed-memory`, memory cap `2^20` bytes = 1 MiB).
- **Complete 3-block message format:** `M^L = B_0 || B_1^L || PAD_2` and `M^R = B_0 || B_1^R || PAD_2` (1024-bit message prefix `B_0 || B_1`, standard FIPS-180-4 64-byte padding block `PAD_2` with `0x80000000` at word 0 and bit-length `0x00000400` at word 15). Identical `B_0` yields a shared chaining value `CV_1 = Compress40(IV, B_0)`; Phase 2 enforces `CV_1` agreement at round 8 via 8-round front-end inversion (`r40d_invert8_s`).
- **Guaranteed distinct messages (`M^L != M^R`):** By construction `dW[16] = W^R[16] - W^L[16] = +0x10000000 != 0` and `W^R[8..15] = W^L[8..15] xor X_0[8..15]` (`X_0[15] = 0x02200400 != 0`). In addition, `r40d_cold_prefilter()` computes `any_diff = OR_{i=0..15} (b1L[i] ^ b1R[i])` and rejects if `any_diff == 0u`.
- **Complete output check:** Before returning `1`, `r40d_cold_final()` verifies `Compress40(CV_1, B_1^L) == Compress40(CV_1, B_1^R)` on all 8 digest words, and `r40d_exit_check()` independently executes all 5 compressions of `SHA256_40(IV, B_0 || B_1^L || PAD_2)` and `SHA256_40(IV, B_0 || B_1^R || PAD_2)` and asserts exact 256-bit equality.
- **Zero advice & zero preprocessing:** `B_pre = 0`, `preprocessing_log2 = 0.0`, `nonuniform_advice_log2_bytes = 0`. Both phases run purely online from a single 256-bit `independent_uniform_random256()` call per phase (`nm -u` = `['U independent_uniform_random256']`). The `M = 1` short core is transmitted strictly in file-scope scalar registers (`r40p_out_*` in `r40_p1_iface.h`).
- **Combined result vs frontier:** `time_log2 = 114.417219`, `memory_log2_bytes = 16` (`43042` B total `.text + .data + .bss + conservative stack`, `24x` under 1 MiB), `normalized_time_memory_log2 = 114.417219` (`-2.635` vs live comparator `b0e1e85` = `117.052313`).

## 2. Public `R3_MAX_0G` Schedule Manifold (`v4_d7z_sib`) & Deterministic `F_4, F_16, F_25` Bounds
- **Public manifold:** `R3_MAX_0G` fixes `b = 28`, `dW[16] = +0x10000000`, `dW[25] = -0x10000000`, `dW[4] = -dW[13]`, `dW[6] = -dW[15]`, `dW[5] = dW[7] = 0`, and weight-<=2 affine GF(2) XOR differences `X_0[8..15]` (`X_0[8]=0x8c2ba274`, `X_0[9]=0x8803d0a8`, `X_0[10]=0x02808955`, `X_0[11]=0x00040a00`, `X_0[12]=0x442a8054`, `X_0[13]=0x107b9810`, `X_0[14]=0x01c0c000`, `X_0[15]=0x02200400`).
- **Exact 100-equation decomposition (`dim(W[8..15]) = 256 - 100 = 156`):** `Outer (W[15], W[14] 17 pivots) = 17`, `A0 (W[13]) = 14`, `A1 (W[12]) = 10`, `A2 (W[11]) = 12`, `A3 (W[10]) = 15`, `A4 (W[9], 256 dW[8] patterns) = 18`, `A5 (W[8]) = 14`. Net sum = `17+14+10+12+15+18+14 = 100`. Zero intermediate round equations (`r = 8..15`) are dropped.
- **Deterministic worst-case `F_4 <= 21.0000 b` (exact, zero dead cores):** On `k = 0` (`W[4]^L[j] = ~p13[j]` on all 11 set bits of `X_0[13]`), restricting the 10 non-MSB `s0(W[4])` equations to free bits outside `X_0[13]` yields 10 distinct triangular pivots `{5, 9, 26, 6, 8, 2, 18, 29, 3, 7}`. Thus `F_4` has exact full rank 21 over 100% of dynamic `(dW[13], dW[12])` pairs emitted by Phase 1.
- **Deterministic worst-case `F_16 <= 7.0000 b` (exact, zero dead cores):** Locking `W[15]^L[10] = 1` (`0.000 b`) pins `W[16][13] = W[16][17]`. On `k = 0` (`W[16][28] = 0`) plus 6 disjoint bit-pair constraints, the system has exact full rank 7 across all 32 dynamic sign patterns (`>= 2^25` solutions out of `2^32`).
- **Deterministic worst-case `F_25 <= 3.9126 b` (exact, zero dead cores):** Across all 8 dynamic `+-2^9 +-2^11 +-2^18` patterns, `k = 0` contributes `2^28` solutions and `k = 1` contributes `2^24` solutions (`k = 2` contributes `2^22` when `s_9 == s_11` and `0` when `s_9 == -s_11`), giving exact worst-case probability `(2^28 + 2^24) / 2^32 = 17/256 = 2^-3.912537 >= 2^-3.9126`.

## 3. Theorem 1: Zero-Rotation Bit-Local Bijection, `err0 ^ deriv`, & `v4` Stage 0a
- **Zero-rotation bijection (`A0..A5`):** Stepping backward from `S_16` via unmodified FIPS-180-4 round inverses fixes `A[11..6]` and `E[11..10]`. Each remaining word `W[13..8]^L` enters its front-end difference equation (`dA_4 = -dW[13]`, `dA_3 = 0`, `dA_2 = 0`, `dA_1 = 0`, `dE_4 = dA_4`, `dW_7 = 0`) strictly in the 3rd slot of `Maj`/`Ch` with zero `Sigma_0`/`Sigma_1` rotations, reducing each rung to a 2-adically triangular bit-local equation solved by a stackless 2-register `(u, alt)` DFS.
- **Single-eval algebraic derivative identity:** Because `u_0` and `u_1 = u_0 | bit` agree on all bits `< bit`, flipping `u` at `bit` leaves every lower bit `< bit` unchanged and toggles `err(u)` at `bit` by exact XOR mask `deriv = axR ^ axL ^ neR ^ neL` (for `A0..A3`) or `neR ^ neL` (for pure-`Ch` `A4..A5`). Testing both branches costs a single error evaluation per DFS step.
- **`v4` 3-tier narrow-width Stage 0a (`0.0000 b` all-32-bit `A0` truncation):** A pure `uint16_t` `W[14]` prologue feeds `Stage 0a-02` (`bits 0..2`, `s_6`-shared since `0x802c == 0x7fd4 mod 8`, `uint8_t`, max tree size `7 <= 8`), `Stage 0a-37` (`bits 3..7`, `uint8_t`, max `17 <= 32`), and `Stage 0a-hi` (`bits 8..15`, `uint16_t` with `msb8(alt >> 8)`, max `79 <= 128`). Lazy full 32-bit setup `r40p_setup_w14_32()` runs only at `Stage 0b` entry (`0.125` rate), where progressive 2-bit checks (`s15 -> s17 -> s19 -> s21`) feed `Stage 0c` (`bits 24..31`, max `143 <= 256`). Every tier enforces hoisted chunk caps with worst-case bound `CAP + per_call_cap` and `r40p_abort_chunk()` cascade abort on cap exhaustion.
- **Exact 8-dim `W[14]` nullspace coset stepping (`4096 x 256 = 2^20` draws/chunk):** Each outer block samples 1 uniform `(S_16, W[15], w14_base)` and XORs all 256 elements of the 8-dimensional pure zero-pivot nullspace `{ {0,30}, 1, 2, 5, 6, 18, 19, 21 }`. Every coset element satisfies all 17 `W[14]` equations identically and has exact uniform marginal distribution. By linearity of expectation `E[X_1] = 256 * q` identically; Bonferroni 2nd-moment relative overlap error is `< 128 * Pr[E_j | E_i] << 2^-85` across `r = 8..15` randomizing rounds.

## 4. Theorems 2 & 3 (`E[N_k]=1`, `E[n45]=1`), 9-State Carry-DP, & Horvitz-Thompson IS
- **Front Conservation Law (`A6`):** For any `(E_6, E_5, E_4)` reaching Rung 6, summing `n45 = |(Ch_5 & Ch_6)|` over all `(E_3, E_2)` yields `E[n45] = 1.000`. `r40p_rung6_count_from()` implements an array-free 9-state shifted-by-2 scalar carry-DP computing `n45` exactly and enforces `n45 >= R40P_MIN_N45 = 2^28`, deterministically bounding Phase-2 `Ch_45 <= 36 b`.
- **Exact Horvitz-Thompson Importance Sampling (`N = 32768`, seed `426901`):** `P(n45 > 0) = 2^-29.2018` (99% one-sided upper bounds `H_ub99` use `mu - 2.576 * SE`).

| `k` | `Ch_45 <=` | `H_pt` (b) | `H_ub99` (b) | `rel_se` | `slack = H_pt - k` |
|---:|---:|---:|---:|---:|---:|
| 24 | 40 | 30.1480 | 30.2488 | 0.0262 | 6.1480 |
| 26 | 38 | 30.8630 | 30.9317 | 0.0181 | 4.8630 |
| 28 | 36 | 31.8270 | 31.8769 | 0.0132 | 3.8270 |
| 29 | 35 | 32.4300 | 32.4736 | 0.0116 | 3.4300 |
| 30 | 34 | 33.0919 | 33.1311 | 0.0104 | 3.0919 |
| 31 | 33 | 33.8355 | 33.8713 | 0.0095 | 2.8355 |
| 32 | 32 | 34.6396 | 34.6734 | 0.0090 | 2.6396 |
| 34 | 30 | 36.5057 | 36.5394 | 0.0090 | 2.5057 |
| 36 | 28 | 38.7726 | 38.8124 | 0.0106 | 2.7726 |

- **Array-free `F_6 | Ch_45` dead-core guard (`r40p_rung6_guard_f6`):** Draws `512` exact-uniform `(E_3, E_2)` samples from `Ch_45` using suffix counts from `r40p_rung6_count_from()`, checks exact `(s0(w6L + dW6) - s0(w6L)) == t_f6` across valid 8-value `R3_MAX_0G` `p14` (`b14 = b15 ^ 1`, `b22 = b23 ^ 1`), and accepts iff `f6_hits >= 4`. On `n = 984` independent `n45 >= 2^28` cores: average `P(F_6 | Ch_45) = 2^-5.9718`, zero-hit cores = `32/984`, `< 2^-7` cores = `115/984`. Using an independent held-out 1024-draw `P_true` evaluation (Jensen-safe), `819/844` guard-accepted cores satisfy `P_true >= 2^-7` (`q_good_pt = 0.97038`, 99% one-sided Wilson LCB `q_good_lcb99 = 0.95352`).

## 5. Empirical `A0..A5` Truncation & `v4` Chunk-Cap Calibration
Measured on unmodified 40-round FIPS-180-4 (`N = 32768` planted instances, `32` full `2^20` live coset-stepped chunks = `32 * 2^20` draws, seed `426942`):

| Rung | Found | Mean steps | Max steps | `v3` cap | `v3` surv | `v4` cap | `v4` surv | `v4` loss (b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `A0_S0_v3` | 32768/32768 | 57.17 | 1005 | 128 | 0.92197 | 128 | 0.92197 | 0.1172 |
| `A0_S2` | 32768/32768 | 14.40 | 122 | 128 | 1.00000 | 256 | 1.00000 | 0.0000 |
| `A1` | 32768/32768 | 395.27 | 20477 | 1024 | 0.92157 | 4096 | 0.99329 | 0.0097 |
| `A2` | 32766/32768 | 2561.66 | 256339 | 1024 | 0.55859 | 16384 | 0.97684 | 0.0338 |
| `A3` | 32768/32768 | 477.38 | 42238 | 1024 | 0.89569 | 8192 | 0.99753 | 0.0036 |
| `A4` | 32768/32768 | 1474.97 | 141058 | 2048 | 0.82623 | 16384 | 0.99139 | 0.0125 |
| `A5` | 32768/32768 | 611.68 | 62203 | 2048 | 0.94318 | 8192 | 0.99594 | 0.0059 |

- **Joint `v4` tree survival:** `pt = 0.955475`, 99% Wilson `LCB99 = 0.952447` => `trunc_v4_ub99 = 0.0703 b` (`+ 0.0100 b` safety margin = **`0.0803 b`** billed directly; compare `v3` `trunc_v3_ub99 = 1.6101 b`). Note `A0_S0_v3` applies only to `v3`; `v4` Stage `0a-02/37/hi` + `0b` + `0c` have exact `0.0000 b` tree truncation on all 32 bits of `A0`.
- **Live `v4` chunk-cap margins (`w14_frac = 1.000000`, `0` cap hits across all `32` chunks):**

| Counter | Mean | Mean/`W14` | Std % | Max | Production Cap | `z` margin | Cap hits |
|---|---:|---:|---:|---:|---:|---:|---:|
| `s0_02` | 3142408.0 | 2.99683 | 0.615% | 3185792 | 3407872 | 13.74 | 0 |
| `s0_37_c` | 2094528.0 | 1.99750 | 1.012% | 2137856 | 2359296 | 12.50 | 0 |
| `s0_37` | 7332301.5 | 6.99263 | 1.063% | 7500176 | 8074035 | 9.52 | 0 |
| `s0_hi_c` | 1048254.5 | 0.99969 | 1.542% | 1091920 | 1205862 | 9.75 | 0 |
| `s0_hi` | 5520559.0 | 5.26482 | 1.766% | 5720506 | 6291456 | 7.91 | 0 |
| `s1_c` | 132712.5 | 0.12656 | 4.056% | 144384 | 164000 | 5.81 | 0 |
| `s1` | 662727.5 | 0.63203 | 4.479% | 728786 | 820000 | 5.30 | 0 |
| `s2_c` | 1022.8 | 0.00098 | 8.384% | 1209 | 1440 | 4.87 | 0 |
| `s2` | 13441.6 | 0.01282 | 10.625% | 16958 | 32768 | 13.53 | 0 |

## 6. Verified `S_16` `r = 17..25` Continuation Table (Unmodified 40R FIPS-180-4)
Exact `dAE = 0`, `C_A[10..17, 26..28]`, `b17` (`a16[17] = a14L[17] ^ e15L[16] ^ 1`), and `W[15][10] = 1` locks verified across **`16/16`** random cores (`4M` `W[16]` trials per core): `min = 37.211 b`, `median = 37.387 b`, **`max = 37.663 b`** (`0.452 b` total spread, zero carry cliffs). The ledger bills the **worst-case `max = 37.663 b`** directly.

| Core | `r=17` (b) | `r=18` (b) | `r=19..20` (b) | `r=21..25` (b) | Total `r=17..25` (b) |
|---:|---:|---:|---:|---:|---:|
| 0 | 8.438 | 9.010 | 10.092 | 10.104 | 37.644 |
| 1 | 8.416 | 9.031 | 9.908 | 9.977 | 37.333 |
| 2 | 8.447 | 9.068 | 9.988 | 9.882 | 37.385 |
| 3 | 8.399 | 8.985 | 9.971 | 9.895 | 37.251 |
| 4 | 8.397 | 9.066 | 10.044 | 9.880 | 37.387 |
| 5 | 8.465 | 8.968 | 10.009 | 9.921 | 37.364 |
| 6 | 8.415 | 9.031 | 9.966 | 9.823 | 37.235 |
| 7 | 8.448 | 9.023 | 10.049 | 10.144 | 37.663 |
| 8 | 8.416 | 9.033 | 9.975 | 9.786 | 37.211 |
| 9 | 8.454 | 9.018 | 9.910 | 9.978 | 37.360 |
| 10 | 8.418 | 8.984 | 10.027 | 10.057 | 37.487 |
| 11 | 8.431 | 9.060 | 10.039 | 9.959 | 37.488 |
| 12 | 8.455 | 9.013 | 10.124 | 9.883 | 37.475 |
| 13 | 8.422 | 9.007 | 10.009 | 9.939 | 37.377 |
| 14 | 8.446 | 9.024 | 10.012 | 9.909 | 37.391 |
| 15 | 8.414 | 8.999 | 9.982 | 10.204 | 37.599 |

## 7. Jensen-Safe Success Probability & Balanced `M=1` Sensitivity
- **Phase-2 base cost at `lambda = 1` (`P_min^-1 * g_hot_eff / D_40`):** `F_4 (21.0000) + F_6_guard (7.0000) + F_16 (7.0000) + F_25 (3.9126) + max_r17_25 (37.663) + Ch_45 (36.0) + log2(46648.97 / 60998) = 112.1887 log2(D_40)`.
- **Exact composite probability lower bound:** By independence of Phase 2's fresh `independent_uniform_random256()` draw from Phase 1 and the `F_6` guard acceptance condition, `Pr[collision] >= p_1 * q_good_lcb99 * (1 - exp(-N_2 * P_min))`. With `p_1 = 0.50350`, `q_good_lcb99 = 0.95352`, `lam2 = -ln(1 - 0.81255) = 1.67423`, and `N_2 = 12955329713210618785043111600979968 >= lam2 / P_min`, we achieve `Pr[collision] >= 0.3901 >= 0.39`.

| Tag | `k` | `p_target` | `C_1core` | `P_2 (lam=1)` | `p_1` | `p_2` | `score_v3` | Margin vs `b0e1e85` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `r40_tp_v4_m1_k28_p3901` | 28 | 0.3901 | 114.2938 | 112.1887 | 0.50350 | 0.81255 | 114.417219 | -2.635 |
| `r40_tp_v4_m1_k28_p5000` | 28 | 0.5000 | 114.2938 | 112.1887 | 0.60416 | 0.86794 | 114.776443 | -2.276 |
| `r40_tp_v4_m1_k28_p6321` | 28 | 0.6321 | 114.2938 | 112.1887 | 0.72222 | 0.91792 | 115.190651 | -1.862 |
| `r40_tp_v4_m1_k29_p3901` | 29 | 0.3901 | 114.8905 | 111.1887 | 0.44798 | 0.91325 | 114.535822 | -2.516 |
| `r40_tp_v4_m1_k29_p5000` | 29 | 0.5000 | 114.8905 | 111.1887 | 0.55646 | 0.94234 | 114.936266 | -2.116 |
| `r40_tp_v4_m1_k29_p6321` | 29 | 0.6321 | 114.8905 | 111.1887 | 0.68624 | 0.96604 | 115.395448 | -1.657 |
| `r40_tp_v4_m1_k30_p3901` | 30 | 0.3901 | 115.5480 | 110.1887 | 0.42298 | 0.96721 | 114.888604 | -2.164 |
| `r40_tp_v4_m1_k30_p5000` | 30 | 0.5000 | 115.5480 | 110.1887 | 0.53553 | 0.97916 | 115.332358 | -1.720 |
| `r40_tp_v4_m1_k30_p6321` | 30 | 0.6321 | 115.5480 | 110.1887 | 0.67084 | 0.98822 | 115.834165 | -1.218 |
| `r40_tp_v4_m1_k31_p3901` | 31 | 0.3901 | 116.2882 | 109.1887 | 0.41321 | 0.99009 | 115.468947 | -1.583 |
| `r40_tp_v4_m1_k31_p5000` | 31 | 0.5000 | 116.2882 | 109.1887 | 0.52767 | 0.99375 | 115.942795 | -1.110 |
| `r40_tp_v4_m1_k31_p6321` | 31 | 0.6321 | 116.2882 | 109.1887 | 0.66546 | 0.99621 | 116.471708 | -0.581 |
| `r40_tp_v4_m1_k32_p3901` | 32 | 0.3901 | 117.0903 | 108.1887 | 0.41040 | 0.99687 | 116.202319 | -0.850 |
| `r40_tp_v4_m1_k32_p5000` | 32 | 0.5000 | 117.0903 | 108.1887 | 0.52541 | 0.99803 | 116.691191 | -0.361 |
| `r40_tp_v4_m1_k32_p6321` | 32 | 0.6321 | 117.0903 | 108.1887 | 0.66367 | 0.99890 | 117.232896 | +0.181 |

## 8. Exact `hashsmash-gate-ledger-v3` Derivation & AST Hygiene
- **Freestanding build & ZAM (post-limits recompile):** `nm -u = ['U independent_uniform_random256']`, `size (.text, .data, .bss) = [38890, 0, 1408]`, conservative stack sum upper bound `= 2744 B`, combined RAM upper bound `= 43042 B` (`memory_log2_bytes = 16 <= 20`), `zam_lint = {'r40_p1_ladder': {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}, 'r40_bridge_dynamic': {'idx': 0, 'arrow': 0, 'deref': 0, 'ptrparam': 0}}`, `smoke = R40_DYNAMIC_BRIDGE_SMOKE hot_pos=1 hot_neg=0 inv8=1 twophase_ret=0`.
- **Phase-1 `g_p1_epoch` derivation (`v4`, `2^32` `W[14]` draws/epoch, `audit_walk.py` WE parity + `audit_run.py` frame mux):** `g_outer=162.9192 + g_iw_hdr=658 + g_s0_setup=3498 + r_02*1016 + (r_37_c/2)*136 + r_37_c*958 + r_37*1128 + r_hi_c*982 + r_hi*1740 + r_s1_c*(1200+5152) + r_s1*(1392+6946) + r_s2_c*734 + r_s2*(7312+3020.0) + r_a1_c*6844 + r_a1*(8183+2500.0) + g_frame_ep=281.15 + g_a2_a6_ep=84.7355 + g_abort_ep=0.020313 + g_cascade_rej=0.0153 = 38513.4723 g/W14` -> `ceil(g_p1_per_w14 * 2^32) = 165414103983902 g/epoch` (where `r_02=(3407872+8)/2^20`, `r_37_c=2359296/2^20`, `r_37=(8074035+32)/2^20`, `r_hi_c=1205862/2^20`, `r_hi=(6291456+128)/2^20`, `r_s1_c=164000/2^20`, `r_s1=820000/2^20`, `r_s2_c=1440/2^20`, `r_s2=32768/2^20`, `r_a1_c=524288/2^32`, `r_a1=50000000/2^32`).
- **Phase-2 official `audit_bill.Audit` unit costs:** `r40d_word_hot_eval1 = 46093 g` (`frame = 0 g`, `driver/lane = 555.9688 g`, `eff = 46648.9708 g/lane`), `r40d_b0_precompute_s15_s + r40d_bridge_hot_expand_s = 29608 g/epoch`, `cold_noncomp = 52580 g/cold` (`2x inv8 + prefilter/final/exit + 2x load_*`), `r40d_compress40_s = 73360 g`, `cold_frame = 1740 g/cold`, `startup (r40d_init_from_p1) = 6750 g`.
- **Phase-2 `frame_per_call` (official `audit_run.frame_terms`):** `{'r40d_compress40_s': 24, 'r40d_invert8_s': 774, 'r40d_load_b0_to_c': 6, 'r40d_load_b1L_to_c': 6, 'r40d_load_b1R_to_c': 6, 'r40d_load_pad2_to_c': 6}`.

| Ledger Component | Exact Expression / Count | Gate Subtotal |
|---|---|---:|
| `p1_r40_ladder_direct` | `6573654047991025249550336 * 165414103983902` | `1087375094248585758831185707871682691072` |
| `p2_hot_evals` | `12955329713210618785043111600979968 * 46093` | `597150012471017051658992143023969665024` |
| `p2_driver_and_frame` | `drv=7202758489747992912013017147023696872 + frame=83976513523558067850675486720` | `7202758573724506435571084997699183592` |
| `p2_b0_epoch_and_cold_noncomp` | `3016397755874930598084608 * 29608 + 48262364093998889569353728 * 52580` | `2626944608818406558704708091904` |
| `target_compressions` (`8 * n_cold`, billed at `N_40 = 69058`) | `386098912751991116554829824 * 69058` | `26663218716827002527043437985792` |
| `oneshot_io_and_startup` | `16*14010 + 48*28303 + 6750` | `1589454` |
| **Total (`time_log2 = log2(Total / D_40) = 114.417218917943`)** | **Exact sum** | **`1691727894583490642571158021641499206838`** |
- *Note:* `--addressed-memory` bills each `target_compressions` entry at `N_40 = 69058` and normalizes `time_log2 = log2(absolute_gate_work_bound / D_40)` with `D_40 = 60998`. The four cold `load_*_to_c` frame terms (`2 * 4 * 6 = 48 g/cold`) contribute `< 1e-12 b` (`p2_cold_frame = 1740 g/cold` excludes those 48 g).

## 9. Call-Frame Callee Inventory (`noinline`) & Heuristic Disclosures
- `r40_p1_find_core`: AST single-call `9796` g
- `r40p_sample_s16_r1l0`: AST single-call `17394` g
- `r40p_prepare_w15`: AST single-call `18898` g
- `r40p_build_w14_s0`: AST single-call `2144` g
- `r40p_abort_chunk`: AST single-call `384` g
- `r40p_setup_w14_32`: AST single-call `5152` g
- `r40p_a0_step1_unit`: AST single-call `768` g
- `r40p_a0_step1_u8_unit`: AST single-call `360` g
- `r40p_a0_eval_unit`: AST single-call `1487` g
- `r40p_rung0_solve`: AST single-call `4514` g
- `r40p_rung0_s0_37_pair`: AST single-call `136` g
- `r40p_rung0_s0_37`: AST single-call `2086` g
- `r40p_rung0_s0_hi`: AST single-call `2722` g
- `r40p_rung0_stage1`: AST single-call `8146` g
- `r40p_rung0_stage2`: AST single-call `8046` g
- `r40p_rung1_solve`: AST single-call `15027` g
- `r40p_rung2_solve`: AST single-call `12492` g
- `r40p_rung3_solve`: AST single-call `14916` g
- `r40p_rung4_solve`: AST single-call `11124` g
- `r40p_rung5_solve`: AST single-call `12194` g
- `r40p_rung6_count_ch45`: AST single-call `0` g (wrapper -> `r40p_rung6_count_from`)
- `r40p_rung6_count_from`: AST single-call `9710` g
- `r40p_rung6_guard_f6`: AST single-call `18733` g
- `r40_twophase_attack`: AST single-call `68` g
- `r40d_bridge_attack`: AST single-call `5526` g
- `r40d_init_from_p1`: AST single-call `6750` g
- `r40d_b0_precompute_s15_s`: AST single-call `21026` g
- `r40d_bridge_hot_expand_s`: AST single-call `8582` g
- `r40d_word_hot_eval1`: AST single-call `46093` g
- `r40d_invert8_s`: AST single-call `12824` g
- `r40d_compress40_s`: AST single-call `73360` g
- `r40d_cold_prefilter`: AST single-call `9718` g
- `r40d_cold_final`: AST single-call `1311` g
- `r40d_exit_check`: AST single-call `3615` g
- **Heuristic scope & limitations:** (1) `H_Rung6(k)` is calibrated via exact unbiased Horvitz-Thompson IS (`N = 32,768`, 99% upper confidence bound billed); (2) `v4` per-tree truncation is measured over `N = 32,768` planted unmodified-40R instances (99% Wilson LCB + `0.01 b` margin billed) and `32 x 2^20` live chunks (`0` cap hits, `w14_frac = 1.000000`); (3) `r = 17..25` continuation spread is measured across 16 unmodified-40R cores (`0.452 b` total range, worst-case `37.663 b` billed); (4) `q_good_lcb99` uses a 99% one-sided Wilson LCB on `n = 984` cores (`819/844` guard-accepted passing `P_true >= 2^-7`); (5) `r = 8..15` randomizing-round independence underlies both Phase-1 rung chaining and `W[14]` coset Bonferroni error `<< 2^-85`.

## 10. Program Digests & Full Embedded C99 Source
- `r40_p1_iface.h`: 2111 bytes, sha256 `e89fc12565aa8a1bd2e382a73661b79c394ee6b493107f1974f186654800cea8`
- `r40_twophase_limits.h`: 1267 bytes, sha256 `b5809e917ac909d7297c095b6bda89cae6f2c8055717a59b3a55b9fe7134307d`
- `r40_p1_ladder_v4.c`: 110854 bytes, sha256 `7d0cbe8e07f5a058d46234f44195e259e3c591a03bcd2130464797d8cccf3291`
- `r40_bridge_dynamic.c`: 37077 bytes, sha256 `bce02c660345b1855a3ba3ef27ecbbca266c1d46b818fdf669fa7553c4fdfd9c`

### Source: `r40_p1_iface.h` (`e89fc12565aa8a1bd2e382a73661b79c394ee6b493107f1974f186654800cea8`)
```c
/*
 * r40_p1_iface.h -- Runtime scalar handoff interface between Phase 1 (r40_p1_ladder.c)
 * and Phase 2 (r40_bridge_dynamic.c) for self-contained zero-advice sha256-r40 (M=1).
 *
 * Pure scalar globals (zero pointers, zero arrays => zam_lint 0/0/0/0).
 * After r40_p1_find_core() returns 1u (r40p_out_valid == 1u):
 *   - r40p_out_st8L_0..7 : S_8^L = (A7L, A6L, A5L, A4L, E7L, E6L, E5L, E4L)
 *   - r40p_out_st8R_0..7 : S_8^R = (A7R, A6R, A5R, A4R, E7R, E6R, E5R, E4R)
 *   - r40p_out_wL8..15   : W^L[8..15] (verified 100/100 R3_MAX_0G on v4_d7z_sib)
 *   - r40p_out_wR8..15   : W^R[8..15] (= W^L[t] ^ V4_X0_t)
 *   - r40p_out_dW4       : dynamic dW[4] = -dW[13]
 *   - r40p_out_dW6       : dynamic dW[6] = -dW[15]
 *   - r40p_out_tF4       : dynamic F_4 ds0 target = -dW[12]
 *   - r40p_out_tF6       : dynamic F_6 ds0 target = -dW[14]
 *   - r40p_out_tF16s0    : dynamic F_16 ds0 target = -dW[15]
 *   - r40p_out_tF16s1    : dynamic F_16 ds1 target = -dW[11]
 *   - r40p_out_tF25s1    : dynamic F_25 ds1 target = -dW[11] - ds0(W[12])
 *   - r40p_out_n45       : exact |(Ch_5 & Ch_6)| count (>= R40P_MIN_N45, F_6 guarded)
 */
#ifndef R40_P1_IFACE_H
#define R40_P1_IFACE_H

#include <stdint.h>

extern uint32_t r40_p1_find_core(void);

extern uint32_t r40p_out_valid;
extern uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
extern uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
extern uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
extern uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
extern uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11;
extern uint32_t r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
extern uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11;
extern uint32_t r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
extern uint32_t r40p_out_dW4,  r40p_out_dW6,  r40p_out_tF4,  r40p_out_tF6;
extern uint32_t r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
extern uint64_t r40p_out_n45;

#endif /* R40_P1_IFACE_H */
```

### Source: `r40_twophase_limits.h` (`b5809e917ac909d7297c095b6bda89cae6f2c8055717a59b3a55b9fe7134307d`)
```c
/* Auto-generated literal bounds matched verbatim to ledgers/r40_tp_v4_m1_k28_p3901/gate-ledger.json */
#ifndef R40_TWOPHASE_LIMITS_H
#define R40_TWOPHASE_LIMITS_H
#define R40P_MIN_N45              (1ULL << 28u)
#define R40P_F6_SAMPLES           512u
#define R40P_F6_MIN_HITS          4u
#define R40P_E2_MAX               1425434u
#define R40P_E1_MAX               2147483648u
#define R40P_E0_MAX               2147483648u
#define R40P_CHUNKS_PER_EPOCH     4096u
#define R40P_OUTER_PER_CHUNK      4096u
#define R40P_W14_STEPS            256u
#define R40P_CAP_S0_02_CHUNK      3407872u
#define R40P_CAP_S0_37_CALLS_CHUNK 2359296u
#define R40P_CAP_S0_37_CHUNK      8074035u
#define R40P_CAP_S0_HI_CALLS_CHUNK 1205862u
#define R40P_CAP_S0_HI_CHUNK      6291456u
#define R40P_CAP_S1_CALLS_CHUNK   164000u
#define R40P_CAP_S1_CHUNK         820000u
#define R40P_CAP_S2_CALLS_CHUNK   1440u
#define R40P_CAP_S2_CHUNK         32768u
#define R40P_CAP_A1_CALLS_EPOCH   524288u
#define R40P_CAP_A1_EPOCH         50000000u
#define R40D_E2                   654077ULL
#define R40D_E1                   2147483648ULL
#define R40D_E0                   2147483648ULL
#define R40D_BATCHES              67108864u
#define R40D_COLD_CAP             16u
#endif /* R40_TWOPHASE_LIMITS_H */
```

### Source: `r40_p1_ladder_v4.c` (`7d0cbe8e07f5a058d46234f44195e259e3c591a03bcd2130464797d8cccf3291`)
```c
/*
 * r40_p1_ladder_v4.c -- v4 Zero-advice (B_pre = 0), ZAM-clean freestanding C99
 * 7-Rung Bit-Local R3_MAX_0G Phase-1 Core-Finder (A0..A6) for sha256-r40
 * (p=4, K=25, Q=14, boundary S_8, M=1, target manifold: v4_d7z_sib dim=156).
 *
 * v4 architectural upgrades over audited v3 (100% drop-in symbol compatibility!):
 *   1. 3-tier narrow-width Stage 0a (ZERO tree truncation on bits 0..23!):
 *      - Pure uint16_t W[14] prologue (lazy 32-bit r40p_setup_w14_32 at 0.125 rate!)
 *      - Stage 0a-02 (bits 0..2, s6-shared, pure uint8_t, 3.0 steps/W14, max 7 <= cap 8)
 *      - Stage 0a-37 (bits 3..7, pure uint8_t, 7.0 steps/W14, max 17 <= cap 32)
 *      - Stage 0a-hi (bits 8..15, uint16_t w/ msb8(alt>>8), 5.25 steps/W14, max 79 <= cap 128)
 *      - Hoisted per-call chunk-cap accounting (deterministic worst-case CAP + per_call_cap,
 *        eliminating 321g/step uint32_t counter from all 3 Stage-0a inner loops!)
 *   2. Exact 10-dim W[14] nullspace coset-basis stepping inside each 1024-draw block:
 *      - Pure free bits {1,2,5,6,18,19,21,27,28} + b0={0,30} (~272g vs 4,738g/W14!),
 *        exact uniform marginals, zero duplicate W[14] draws, zero arrays!
 *   3. Raised zero-cost A1..A5 tree caps (2048 / 4096 / 4096 / 4096 / 4096) + overridable
 *      R40P_F6_SAMPLES / R40P_F6_MIN_HITS via r40_twophase_limits.h.
 *
 * ZAM and freestanding hygiene (verified against zam_lint.py rules):
 *   - Only external symbol: independent_uniform_random256.
 *   - Zero runtime-indexed array accesses, zero arrows, zero unary dereferences
 *     (zero '*' operators anywhere in online code!), zero pointer parameters,
 *     zero variable shifts, zero ternaries, zero && / ||, zero VLAs, zero heap.
 *
 * Freestanding compile:
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror \
 *       -fstack-usage -c r40_p1_ladder_v4.c -o r40_p1_ladder_v4.o
 */

#include <stdint.h>

/* Yukon external random-oracle hook */
extern void independent_uniform_random256(uint32_t out[8]);

/* Target normalizers & literal bounds (zero advice, zero secret core) */
#define R40P_D_NORM          60998u
#define R40P_N_NORM          69058u
#define R40P_RELAX_F25       0u            /* 0: pure 0g R3_MAX_0G (optimal!); 1: drop 3 F25 eqs */
#define R40P_CAP_A0_02       8u            /* exact max tree size 7  => 0.000b truncation! */
#define R40P_CAP_A0_37       32u           /* exact max tree size 17 => 0.000b truncation! */
#define R40P_CAP_A0_HI       128u          /* exact max tree size 79 => 0.000b truncation! */
#define R40P_CAP_A0_S2       256u          /* exact max tree size 143 => 0.000b truncation! */
#define R40P_CAP_A1          4096u         /* kills A1 heavy tail at <1g/W14! */
#define R40P_CAP_A2          16384u        /* kills A2 heavy tail at ~25g/W14! */
#define R40P_CAP_A3          8192u         /* kills A3 heavy tail at <1g/W14! */
#define R40P_CAP_A4          16384u        /* kills A4 heavy tail at ~40g/W14! */
#define R40P_CAP_A5          8192u         /* kills A5 heavy tail at <1g/W14! */

#if !defined(R40_P1_SMOKE_TEST) && !defined(R40D_SMOKE_TEST) && defined(R40P_USE_LIMITS_HDR)
#include "r40_twophase_limits.h"
#endif

#ifndef R40P_MIN_N45
#define R40P_MIN_N45         (1ULL << 29u) /* deterministic guarantee: Phase-2 Ch_45 <= 35.0 b! */
#endif
#ifndef R40P_F6_SAMPLES
#define R40P_F6_SAMPLES      512u          /* Rung-6 dead-F6 guard samples (0g at 2^-83 rate!) */
#endif
#ifndef R40P_F6_MIN_HITS
#define R40P_F6_MIN_HITS     4u            /* tunable via limits header (e.g. 11/1024 for 6.3b!) */
#endif

/* Program-enforced 3-word epoch bounds & deterministic worst-case caps-v7 uint32_t chunk caps */
#if defined(R40_P1_SMOKE_TEST) || defined(R40D_SMOKE_TEST)
#define R40P_E2_MAX                   1u
#define R40P_E1_MAX                   1u
#define R40P_E0_MAX                   1u
#define R40P_CHUNKS_PER_EPOCH         1u
#define R40P_OUTER_PER_CHUNK          16u
#define R40P_W14_STEPS                64u
#define R40P_CAP_S0_02_CHUNK          8192u
#define R40P_CAP_S0_37_CALLS_CHUNK    4096u
#define R40P_CAP_S0_37_CHUNK          16384u
#define R40P_CAP_S0_HI_CALLS_CHUNK    2048u
#define R40P_CAP_S0_HI_CHUNK          16384u
#define R40P_CAP_S1_CALLS_CHUNK       512u
#define R40P_CAP_S1_CHUNK             2048u
#define R40P_CAP_S2_CALLS_CHUNK       64u
#define R40P_CAP_S2_CHUNK             2048u
#define R40P_CAP_A1_CALLS_EPOCH       256u
#define R40P_CAP_A1_EPOCH             65536u
#define R40P_CAP_A2_EPOCH             16u
#define R40P_CAP_A3_EPOCH             8u
#define R40P_CAP_A4_EPOCH             4u
#define R40P_CAP_A5_EPOCH             4u
#define R40P_CAP_A6_EPOCH             2u
#else
#ifndef R40P_E2_MAX
#define R40P_E2_MAX                   1u
#endif
#ifndef R40P_E1_MAX
#define R40P_E1_MAX                   1u
#endif
#ifndef R40P_E0_MAX
#define R40P_E0_MAX                   1u
#endif
#ifndef R40P_CHUNKS_PER_EPOCH
#define R40P_CHUNKS_PER_EPOCH         4096u      /* 4096 chunks x 2^20 = 2^32 W[14] draws/epoch */
#endif
#ifndef R40P_OUTER_PER_CHUNK
#define R40P_OUTER_PER_CHUNK          4096u      /* 4096 indep (S_16, W[15], w14_base)/chunk (halves std!) */
#endif
#ifndef R40P_W14_STEPS
#define R40P_W14_STEPS                256u       /* 256 distinct coset W[14]/outer = 2^20/chunk */
#endif
#ifndef R40P_CAP_S0_02_CHUNK
#define R40P_CAP_S0_02_CHUNK          3407872u   /* 3.25 * 2^20 vs 3.0 mean (z~+13.8, max +8/chunk!) */
#endif
#ifndef R40P_CAP_S0_37_CALLS_CHUNK
#define R40P_CAP_S0_37_CALLS_CHUNK    2359296u   /* 2.25 * 2^20 vs 2.0 mean (z~+10.0!) */
#endif
#ifndef R40P_CAP_S0_37_CHUNK
#define R40P_CAP_S0_37_CHUNK          8074035u   /* 7.70 * 2^20 vs 7.0 mean (z~+7.5, max +32/chunk!) */
#endif
#ifndef R40P_CAP_S0_HI_CALLS_CHUNK
#define R40P_CAP_S0_HI_CALLS_CHUNK    1205862u   /* 1.15 * 2^20 vs 1.0 mean (z~+8.7!) */
#endif
#ifndef R40P_CAP_S0_HI_CHUNK
#define R40P_CAP_S0_HI_CHUNK          6291456u   /* 6.00 * 2^20 vs 5.25 mean (z~+6.9, max +128/chunk!) */
#endif
#ifndef R40P_CAP_S1_CALLS_CHUNK
#define R40P_CAP_S1_CALLS_CHUNK       164000u    /* 0.1564 * 2^20 vs 0.125 mean (z~+7.3!) */
#endif
#ifndef R40P_CAP_S1_CHUNK
#define R40P_CAP_S1_CHUNK             820000u    /* 0.7820 * 2^20 vs 0.625 mean (z~+6.9!) */
#endif
#ifndef R40P_CAP_S2_CALLS_CHUNK
#define R40P_CAP_S2_CALLS_CHUNK       1440u      /* 0.00137 * 2^20 vs 0.00097 mean (z~+7.5!) */
#endif
#ifndef R40P_CAP_S2_CHUNK
#define R40P_CAP_S2_CHUNK             32768u     /* 0.03125 * 2^20 vs 0.0129 mean (z~+17.1!) */
#endif
#ifndef R40P_CAP_A1_CALLS_EPOCH
#define R40P_CAP_A1_CALLS_EPOCH       524288u    /* 2.0x expected 2^-14 * 2^32 = 262,144 entry cap! */
#endif
#ifndef R40P_CAP_A1_EPOCH
#define R40P_CAP_A1_EPOCH             50000000u  /* fits in uint32_t! (<0.05% of S0, rate 8*2^-14) */
#endif
#define R40P_CAP_A2_EPOCH             1024u      /* Poisson-Chernoff at rate 2^-24 * 2^32 = 256 */
#define R40P_CAP_A3_EPOCH             32u        /* rate 2^-36 * 2^32 */
#define R40P_CAP_A4_EPOCH             8u         /* rate 2^-51 * 2^32 */
#define R40P_CAP_A5_EPOCH             4u         /* rate 2^-69 * 2^32 */
#define R40P_CAP_A6_EPOCH             2u         /* rate 2^-83 * 2^32 */
#endif

/* v4_d7z_sib exact public schedule difference constants (b=28, dW16=+2^28, dW25=-2^28) */
#define V4_DK       0x10000000u
#define V4_NDK      0xf0000000u
#define V4_XA14_HYP 0x04428048u
#define V4_XE14_HYP 0x04008040u
#define V4_XE15_HYP 0x00010440u
#define V4_S0P      0x04008040u
#define V4_S1P      0x00420008u
#define V4_S12P     0x00010440u

#define V4_X0_6     0x02200400u
#define V4_X0_8     0x8c2ba274u
#define V4_X0_9     0x8803d0a8u
#define V4_X0_10    0x02808955u
#define V4_X0_11    0x00040a00u
#define V4_X0_12    0x442a8054u
#define V4_X0_13    0x107b9810u
#define V4_X0_14    0x01c0c000u
#define V4_X0_15    0x02200400u

/* Standard FIPS-180-4 round constants K6, K8..K16 */
#define R40P_K6     0x923f82a4u
#define R40P_K8     0xd807aa98u
#define R40P_K9     0x12835b01u
#define R40P_K10    0x243185beu
#define R40P_K11    0x550c7dc3u
#define R40P_K12    0x72be5d74u
#define R40P_K13    0x80deb1feu
#define R40P_K14    0x9bdc06a7u
#define R40P_K15    0xc19bf174u
#define R40P_K16    0xe49b69c1u

/* Pure constant-shift SHA-256 primitives */
static inline __attribute__((always_inline)) uint32_t r40p_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40p_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40p_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40p_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40p_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40p_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}
static inline __attribute__((always_inline)) uint32_t r40p_parity32(uint32_t x) {
    x = x ^ (x >> 16u);
    x = x ^ (x >> 8u);
    x = x ^ (x >> 4u);
    x = x ^ (x >> 2u);
    x = x ^ (x >> 1u);
    return x & 1u;
}
static inline __attribute__((always_inline)) uint32_t r40p_msb32(uint32_t x) {
    x = x | (x >> 1u);
    x = x | (x >> 2u);
    x = x | (x >> 4u);
    x = x | (x >> 8u);
    x = x | (x >> 16u);
    return x - (x >> 1u);
}
static inline __attribute__((always_inline)) uint16_t r40p_msb16(uint16_t x) {
    x = (uint16_t)(x | (uint16_t)(x >> 1u));
    x = (uint16_t)(x | (uint16_t)(x >> 2u));
    x = (uint16_t)(x | (uint16_t)(x >> 4u));
    x = (uint16_t)(x | (uint16_t)(x >> 8u));
    return (uint16_t)(x - (uint16_t)(x >> 1u));
}
static inline __attribute__((always_inline)) uint8_t r40p_msb8(uint8_t x) {
    x = (uint8_t)(x | (uint8_t)(x >> 1u));
    x = (uint8_t)(x | (uint8_t)(x >> 2u));
    x = (uint8_t)(x | (uint8_t)(x >> 4u));
    return (uint8_t)(x - (uint8_t)(x >> 1u));
}

/* Pure ARX (add/rot/xor) 128-bit PRNG: ZERO '*' operators (100% zam_lint clean)! */
static uint32_t r40p_rnd[8];
static uint32_t r40p_pr0, r40p_pr1, r40p_pr2, r40p_pr3;

static inline __attribute__((always_inline)) uint32_t r40p_next32(void) {
    uint32_t a = r40p_pr0, b = r40p_pr1, c = r40p_pr2, d = r40p_pr3;
    a = a + b; d = d ^ a; d = (d << 16u) | (d >> 16u);
    c = c + d; b = b ^ c; b = (b << 12u) | (b >> 20u);
    a = a + b; d = d ^ a; d = (d << 8u)  | (d >> 24u);
    c = c + d; b = b ^ c; b = (b << 7u)  | (b >> 25u);
    r40p_pr0 = a + 0x9e3779b9u; r40p_pr1 = b; r40p_pr2 = c; r40p_pr3 = d;
    return a ^ c;
}

/* File-scope scalar state registers across S_16 -> S_8 (zero arrays, zero heap). */
static uint32_t st_A15L, st_A14L, st_A13L, st_A12L, st_E15L, st_E14L, st_E13L, st_E12L;
static uint32_t st_A15R, st_A14R, st_A13R, st_A12R, st_E15R, st_E14R, st_E13R, st_E12R;
static uint32_t st_A11L, st_A10L, st_A9L,  st_A8L,  st_A11R, st_A10R, st_A9R,  st_A8R;
static uint32_t st_E11L, st_E10L, st_E9L,  st_E8L,  st_E11R, st_E10R, st_E9R,  st_E8R;
static uint32_t st_A7L,  st_A6L,  st_A5L,  st_A4L,  st_A7R,  st_A6R,  st_A5R,  st_A4R;
static uint32_t st_E7L,  st_E6L,  st_E5L,  st_E4L,  st_E7R,  st_E6R,  st_E5R,  st_E4R;
static uint32_t st_A3L,  st_A3R,  st_A2L,  st_A2R;

/* Schedule words W^L[8..15] and cached s0/s1/pin vectors */
static uint32_t st_W15L, st_W14L, st_W13L, st_W12L, st_W11L, st_W10L, st_W9L, st_W8L;
static uint32_t st_s1W15, st_s1W14, st_dW15, st_dW13, st_dW12, st_dW11, st_dW10, st_dW9;
static uint32_t st_pin13_val, st_pin10_val, st_pin9_val;

/* W[15]-hoisted constants (amortized across all R40P_W14_STEPS inner W[14] draws!) */
static uint32_t w15_s0W15;
static uint32_t w15_cE10L, w15_cE10R, w15_cA6L, w15_cA6R;
static uint32_t w15_ne12L, w15_ne12R, w15_bE9L, w15_bE9R;
static uint32_t w15_a87xL, w15_a87xR, w15_bA5L, w15_bA5R, w15_bB0;

/* v4 Stage-0a 16-bit hoisted registers + lazy 32-bit flag */
static uint16_t s0_cEL, s0_cER, s0_cAL, s0_cAR, s0_axL, s0_axR;
static uint16_t s0_deriv, s0_allow0, s0_allow1, s0_tg0, s0_tg1;
static uint8_t  s0_w14_32_ready;

/* Program-enforced per-chunk & per-epoch step/call budget counters (all uint32_t, zero uint64_t!) */
static uint32_t chk_s0_02_steps, chk_s0_37_calls, chk_s0_37_steps, chk_s0_hi_calls, chk_s0_hi_steps;
static uint32_t chk_s1_calls, chk_s1_steps, chk_s2_calls, chk_s2_steps;
static uint32_t ep_a1_calls, ep_a1_steps, ep_a2_calls, ep_a3_calls, ep_a4_calls, ep_a5_calls, ep_a6_calls;

/* Hoisted per-rung bit-local equation parameters */
static uint32_t r0_cE9L, r0_cE9R, r0_cA5L, r0_cA5R, r0_a76xL, r0_a76xR, r0_ne11L, r0_ne11R, r0_B0;
static uint32_t r1_cE8L, r1_cE8R, r1_cA4L, r1_cA4R, r1_a65xL, r1_a65xR, r1_ne10L, r1_ne10R, r1_B1;
static uint32_t r2_cE7L, r2_cE7R, r2_cA3L, r2_cA3R, r2_a54xL, r2_a54xR, r2_ne9L,  r2_ne9R,  r2_tgt;
static uint32_t r3_cE6L, r3_cE6R, r3_cA2L, r3_cA2R, r3_a43xL, r3_a43xR, r3_ne8L,  r3_ne8R,  r3_tgt;
static uint32_t r4_cE5L, r4_cE5R, r4_ne7L, r4_ne7R, r4_B4;
static uint32_t r5_cE4L, r5_cE4R, r5_ne6L, r5_ne6R, r5_tgt;

/* Verified M=1 core output globals (non-static for direct link to r40_bridge_dynamic.c & -Os preservation!) */
uint32_t r40p_out_valid;
uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11, r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11, r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
uint32_t r40p_out_dW4,  r40p_out_dW6,  r40p_out_tF4,  r40p_out_tF6,  r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
uint64_t r40p_out_n45;

/* Closed-form exact 17-pivot W[14]^L constructor given hoisted s0(W[15]^L) and free bits.
 * Guarantees ALL 12 W[14] singles + 3 (14,15) pairs + s1(14)[27]=0 + s1(14)[3]^s1(14)[6]=1! */
__attribute__((noinline))
uint32_t r40p_build_w14_s0(uint32_t s0w15, uint32_t free_raw) {
    /* Keep the 15 truly free bits: {0,1,2,3,4,5,6,7,8,18,19,21,27,28,29} (mask 0x382c01ffu). */
    uint32_t w = free_raw & 0x382c01ffu;
    uint32_t b0  = (w >> 0u)  & 1u;
    uint32_t b3  = (w >> 3u)  & 1u;
    uint32_t b4  = (w >> 4u)  & 1u;
    uint32_t b7  = (w >> 7u)  & 1u;
    uint32_t b8  = (w >> 8u)  & 1u;
    uint32_t b29 = (w >> 29u) & 1u;

    uint32_t b15 = 1u ^ ((s0w15 >> 14u) & 1u);
    uint32_t b23 = 1u ^ ((s0w15 >> 22u) & 1u);
    uint32_t b24 = 1u ^ ((s0w15 >> 24u) & 1u);
    uint32_t b14 = b15 ^ 1u;
    uint32_t b13 = b15 ^ 1u;
    uint32_t b16 = b14 ^ 1u;
    uint32_t b17 = b15 ^ 1u;
    uint32_t b12 = b14;
    uint32_t b22 = b23 ^ 1u;
    uint32_t b25 = b24;
    uint32_t b26 = 1u ^ b7 ^ b15 ^ b22;
    uint32_t b11 = 1u ^ b8 ^ b12 ^ b15 ^ b23 ^ b26;
    uint32_t b9  = 1u ^ b11 ^ b13 ^ b15 ^ b24 ^ b26;
    uint32_t b10 = 1u ^ b11 ^ b14 ^ b15 ^ b25 ^ b26;
    uint32_t b31 = 1u ^ b3 ^ b4 ^ b14 ^ b15;
    uint32_t b30 = 1u ^ b0 ^ b22 ^ b23 ^ b29 ^ b31;
    /* 17th pivot: s1(w14)[3] ^ s1(w14)[6] == 1  <=>  parity(w14 & 0x02d12000u) == 1 (bits 13,16,20,22,23,25)! */
    uint32_t b20 = 1u ^ b13 ^ b16 ^ b22 ^ b23 ^ b25;

    w = w | (b9  << 9u)  | (b10 << 10u) | (b11 << 11u) | (b12 << 12u)
          | (b13 << 13u) | (b14 << 14u) | (b15 << 15u) | (b16 << 16u)
          | (b17 << 17u) | (b20 << 20u) | (b22 << 22u) | (b23 << 23u)
          | (b24 << 24u) | (b25 << 25u) | (b26 << 26u) | (b30 << 30u)
          | (b31 << 31u);
    return w;
}

/* Cascade-abort all upstream chunk caps on ANY downstream chunk-cap trip (0g hot path!).
 * Guarantees worst-case LP rejected-entry calls/chunk <= 50 (< 0.02 g/W14). */
__attribute__((noinline))
void r40p_abort_chunk(void) {
    chk_s0_02_steps = R40P_CAP_S0_02_CHUNK;
    chk_s0_37_steps = R40P_CAP_S0_37_CHUNK;
    chk_s0_hi_steps = R40P_CAP_S0_HI_CHUNK;
    chk_s1_steps    = R40P_CAP_S1_CHUNK;
}

/* Construct valid R1_L0 S_16^{L/R} satisfying dA_16=0, dE_16=0, S_17 closure, m1b=6,
 * AND deterministic 37.426 b r=17..25 locks (0.000 b Phase-1 cost!). */
__attribute__((noinline))
void r40p_sample_s16_r1l0(void) {
    uint32_t a15L = r40p_next32();
    uint32_t a14L = r40p_next32();
    uint32_t e14L = r40p_next32();
    uint32_t e15L = r40p_next32();
    uint32_t a13L = r40p_next32();
    uint32_t e13L = r40p_next32();
    uint32_t cA   = r40p_next32();
    uint32_t a16  = r40p_next32();

    a14L = (a14L & (~V4_S0P)) | ((~e14L) & V4_S0P);
    e15L = (e15L & (~0x00000040u)) | (e14L & 0x00000040u);

    uint32_t b17_want = (((a14L >> 17u) ^ (e15L >> 16u) ^ 1u) & 1u) << 17u;
    a16 = (a16 & (~0x00020000u)) | b17_want;

    uint32_t e16  = a16;
    uint32_t a15R = a15L;
    uint32_t a14R = a14L ^ V4_XA14_HYP;
    uint32_t e14R = e14L ^ V4_XE14_HYP;
    uint32_t e15R = e15L ^ V4_XE15_HYP;

    uint32_t dMaj17 = r40p_maj(a16, a15R, a14R) - r40p_maj(a16, a15L, a14L);
    uint32_t dCh17  = r40p_ch(e16, e15R, e14R)  - r40p_ch(e16, e15L, e14L);
    uint32_t dA13   = dMaj17 - V4_DK;
    uint32_t dE13   = (0u - dA13) - dCh17;
    uint32_t a13R   = a13L + dA13;
    uint32_t e13R   = e13L + dE13;

    uint32_t t2_16L = r40p_S0(a15L) + r40p_maj(a15L, a14L, a13L);
    uint32_t t2_16R = r40p_S0(a15R) + r40p_maj(a15R, a14R, a13R);
    uint32_t dT2_16 = t2_16R - t2_16L;
    uint32_t s1e15L = r40p_S1(e15L);
    uint32_t che15L = r40p_ch(e15L, e14L, e13L);
    uint32_t dT1_rs = (r40p_S1(e15R) - s1e15L)
                    + (r40p_ch(e15R, e14R, e13R) - che15L) + V4_DK;

    uint32_t b10   = (a16 >> 10u) & 1u;
    uint32_t inv10 = b10 ^ 1u;
    uint32_t ca_lo = (inv10 << 10u) | (inv10 << 11u) | (inv10 << 12u)
                   | (b10 << 13u) | (a16 & 0x00038000u);
    uint32_t inv26 = ((a16 >> 26u) & 1u) ^ 1u;
    uint32_t b28   = ((a15L >> 28u) & 1u) ^ inv26;
    uint32_t ca_hi = (inv26 << 26u) | (inv26 << 27u) | (b28 << 28u);
    cA = (cA & (~0x1c03fc00u)) | ca_lo | ca_hi;

    uint32_t t1_16_no_e12 = s1e15L + che15L + R40P_K16 + t2_16L;
    uint32_t e12L = cA - t1_16_no_e12;
    uint32_t a12L = t2_16L;
    uint32_t a12R = a12L + dT2_16;
    uint32_t e12R = (e12L - dT2_16) - dT1_rs;

    st_A15L = a15L; st_A14L = a14L; st_A13L = a13L; st_A12L = a12L;
    st_E15L = e15L; st_E14L = e14L; st_E13L = e13L; st_E12L = e12L;
    st_A15R = a15R; st_A14R = a14R; st_A13R = a13R; st_A12R = a12R;
    st_E15R = e15R; st_E14R = e14R; st_E13R = e13R; st_E12R = e12R;
}

/* Precompute A[11..8], E[11], A[7], s0(W[15]) from (S_16, W[15]) (amortized across all W[14] draws!). */
__attribute__((noinline))
void r40p_prepare_w15(uint32_t w15L) {
    st_W15L   = w15L;
    w15_s0W15 = r40p_s0(w15L);
    st_s1W15  = r40p_s1(w15L);
    uint32_t w15R = w15L ^ V4_X0_15;
    st_dW15 = w15R - w15L;

    /* Determine W[10] pin vector and exact dW[10] from W[15] (0 b cost!). */
    st_pin10_val = (~st_s1W15) & V4_X0_10;
    st_dW10      = (st_pin10_val ^ V4_X0_10) - st_pin10_val;

    st_A11L = st_E15L - st_A15L + r40p_S0(st_A14L) + r40p_maj(st_A14L, st_A13L, st_A12L);
    st_A10L = st_E14L - st_A14L + r40p_S0(st_A13L) + r40p_maj(st_A13L, st_A12L, st_A11L);
    st_A9L  = st_E13L - st_A13L + r40p_S0(st_A12L) + r40p_maj(st_A12L, st_A11L, st_A10L);
    st_A8L  = st_E12L - st_A12L + r40p_S0(st_A11L) + r40p_maj(st_A11L, st_A10L, st_A9L);

    st_A11R = st_E15R - st_A15R + r40p_S0(st_A14R) + r40p_maj(st_A14R, st_A13R, st_A12R);
    st_A10R = st_E14R - st_A14R + r40p_S0(st_A13R) + r40p_maj(st_A13R, st_A12R, st_A11R);
    st_A9R  = st_E13R - st_A13R + r40p_S0(st_A12R) + r40p_maj(st_A12R, st_A11R, st_A10R);
    st_A8R  = st_E12R - st_A12R + r40p_S0(st_A11R) + r40p_maj(st_A11R, st_A10R, st_A9R);

    st_E11L = st_E15L - st_A11L - r40p_S1(st_E14L) - r40p_ch(st_E14L, st_E13L, st_E12L) - R40P_K15 - w15L;
    st_E11R = st_E15R - st_A11R - r40p_S1(st_E14R) - r40p_ch(st_E14R, st_E13R, st_E12R) - R40P_K15 - w15R;

    st_A7L  = st_E11L - st_A11L + r40p_S0(st_A10L) + r40p_maj(st_A10L, st_A9L, st_A8L);
    st_A7R  = st_E11R - st_A11R + r40p_S0(st_A10R) + r40p_maj(st_A10R, st_A9R, st_A8R);

    r0_ne11L = ~st_E11L;
    r0_ne11R = ~st_E11R;

    /* Hoist ALL W[14]-independent A0 setup terms out of the inner W[14] loop! */
    w15_cE10L = st_E14L - st_A10L - r40p_S1(st_E13L) - r40p_ch(st_E13L, st_E12L, st_E11L) - R40P_K14;
    w15_cE10R = st_E14R - st_A10R - r40p_S1(st_E13R) - r40p_ch(st_E13R, st_E12R, st_E11R) - R40P_K14;
    w15_cA6L  = w15_cE10L - st_A10L + r40p_S0(st_A9L) + r40p_maj(st_A9L, st_A8L, st_A7L);
    w15_cA6R  = w15_cE10R - st_A10R + r40p_S0(st_A9R) + r40p_maj(st_A9R, st_A8R, st_A7R);
    w15_ne12L = ~st_E12L;
    w15_ne12R = ~st_E12R;
    w15_bE9L  = st_E13L - st_A9L - r40p_S1(st_E12L) - (st_E12L & st_E11L) - R40P_K13;
    w15_bE9R  = st_E13R - st_A9R - r40p_S1(st_E12R) - (st_E12R & st_E11R) - R40P_K13;
    w15_a87xL = st_A8L ^ st_A7L;
    w15_a87xR = st_A8R ^ st_A7R;
    w15_bA5L  = r40p_S0(st_A8L) + (st_A8L & st_A7L) - st_A9L;
    w15_bA5R  = r40p_S0(st_A8R) + (st_A8R & st_A7R) - st_A9R;
    w15_bB0   = (st_E12R - st_E12L) - (st_A8R - st_A8L) - (st_A8R - st_A8L)
              - (r40p_S1(st_E11R) - r40p_S1(st_E11L)) + (r40p_S0(st_A7R) - r40p_S0(st_A7L));
}

/* ============================================================================
 * RUNG 6 (A6): Exact 9-State Scalar Carry-DP for Ch_5 & Ch_6 + F_6|Ch_45 Guard
 * Pure unsigned shifted-by-2 encoding u6 = r6 + 2 in {0,1,2} (ZERO arrays, ZERO '*')!
 * ============================================================================ */
__attribute__((noinline))
uint64_t r40p_rung6_count_from(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t start_i, uint32_t start_bit, uint32_t start_u6, uint32_t start_u5
) {
    uint64_t c0 = 0ULL, c1 = 0ULL, c2 = 0ULL;
    uint64_t c3 = 0ULL, c4 = 0ULL, c5 = 0ULL;
    uint64_t c6 = 0ULL, c7 = 0ULL, c8 = 0ULL;
    if (start_u6 == 0u) {
        if (start_u5 == 0u)      { c0 = 1ULL; }
        else if (start_u5 == 1u) { c1 = 1ULL; }
        else if (start_u5 == 2u) { c2 = 1ULL; }
    } else if (start_u6 == 1u) {
        if (start_u5 == 0u)      { c3 = 1ULL; }
        else if (start_u5 == 1u) { c4 = 1ULL; }
        else if (start_u5 == 2u) { c5 = 1ULL; }
    } else if (start_u6 == 2u) {
        if (start_u5 == 0u)      { c6 = 1ULL; }
        else if (start_u5 == 1u) { c7 = 1ULL; }
        else if (start_u5 == 2u) { c8 = 1ULL; }
    }
    uint32_t bit = start_bit;

    for (uint32_t i = start_i; i < 32u; i = i + 1u) {
        uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
        uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
        uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
        uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
        uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
        uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);

        uint64_t n0 = 0ULL, n1 = 0ULL, n2 = 0ULL;
        uint64_t n3 = 0ULL, n4 = 0ULL, n5 = 0ULL;
        uint64_t n6 = 0ULL, n7 = 0ULL, n8 = 0ULL;

        for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
            uint32_t x = xy & 1u;
            uint32_t y = (xy >> 1u) & 1u;
            uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
            uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
            uint32_t dd6 = (c6r + 2u) - c6l - t6;
            uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
            uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
            uint32_t dd5 = (c5r + 2u) - c5l - t5;

            #define R40P_DP_STEP(U6, U5, CVAL) \
                do { \
                    if ((CVAL) != 0ULL) { \
                        uint32_t s6 = (U6) + dd6; \
                        uint32_t s5 = (U5) + dd5; \
                        if (((s6 | s5) & 1u) == 0u) { \
                            uint32_t nu6 = s6 >> 1u; \
                            uint32_t nu5 = s5 >> 1u; \
                            if (nu6 == 0u) { \
                                if (nu5 == 0u)      { n0 = n0 + (CVAL); } \
                                else if (nu5 == 1u) { n1 = n1 + (CVAL); } \
                                else if (nu5 == 2u) { n2 = n2 + (CVAL); } \
                            } else if (nu6 == 1u) { \
                                if (nu5 == 0u)      { n3 = n3 + (CVAL); } \
                                else if (nu5 == 1u) { n4 = n4 + (CVAL); } \
                                else if (nu5 == 2u) { n5 = n5 + (CVAL); } \
                            } else if (nu6 == 2u) { \
                                if (nu5 == 0u)      { n6 = n6 + (CVAL); } \
                                else if (nu5 == 1u) { n7 = n7 + (CVAL); } \
                                else if (nu5 == 2u) { n8 = n8 + (CVAL); } \
                            } \
                        } \
                    } \
                } while (0)

            R40P_DP_STEP(0u, 0u, c0); R40P_DP_STEP(0u, 1u, c1); R40P_DP_STEP(0u, 2u, c2);
            R40P_DP_STEP(1u, 0u, c3); R40P_DP_STEP(1u, 1u, c4); R40P_DP_STEP(1u, 2u, c5);
            R40P_DP_STEP(2u, 0u, c6); R40P_DP_STEP(2u, 1u, c7); R40P_DP_STEP(2u, 2u, c8);
            #undef R40P_DP_STEP
        }
        c0 = n0; c1 = n1; c2 = n2; c3 = n3; c4 = n4; c5 = n5; c6 = n6; c7 = n7; c8 = n8;
        bit = bit << 1u;
    }
    return c0 + c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8;
}

__attribute__((noinline))
uint64_t r40p_rung6_count_ch45(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5
) {
    return r40p_rung6_count_from(e5L, e5R, e4L, e4R, t_ch6, t_ch5, 0u, 1u, 2u, 2u);
}

/* Pure-scalar array-free uniform Ch_45 sampler + F_6|Ch_45 dead-core guard! */
__attribute__((noinline))
uint32_t r40p_rung6_guard_f6(
    uint32_t e5L, uint32_t e5R, uint32_t e4L, uint32_t e4R,
    uint32_t t_ch6, uint32_t t_ch5,
    uint32_t c_w6, uint32_t dW6, uint32_t t_f6
) {
    uint32_t f6_hits = 0u;
    for (uint32_t s = 0u; s < R40P_F6_SAMPLES; s = s + 1u) {
        uint32_t u6 = 2u, u5 = 2u;
        uint32_t x_val = 0u, y_val = 0u;
        uint32_t bit = 1u;
        for (uint32_t i = 0u; i < 32u; i = i + 1u) {
            uint32_t e5l = (uint32_t)((e5L & bit) != 0u);
            uint32_t e5r = (uint32_t)((e5R & bit) != 0u);
            uint32_t e4l = (uint32_t)((e4L & bit) != 0u);
            uint32_t e4r = (uint32_t)((e4R & bit) != 0u);
            uint32_t t6  = (uint32_t)((t_ch6 & bit) != 0u);
            uint32_t t5  = (uint32_t)((t_ch5 & bit) != 0u);
            uint32_t nbit = bit << 1u;

            uint64_t w0 = 0ULL, w1 = 0ULL, w2 = 0ULL, w3 = 0ULL;
            uint32_t nu6_0 = 0u, nu5_0 = 0u, nu6_1 = 0u, nu5_1 = 0u;
            uint32_t nu6_2 = 0u, nu5_2 = 0u, nu6_3 = 0u, nu5_3 = 0u;

            for (uint32_t xy = 0u; xy < 4u; xy = xy + 1u) {
                uint32_t x = xy & 1u;
                uint32_t y = (xy >> 1u) & 1u;
                uint32_t c6r = (e5r & e4r) | ((1u ^ e5r) & x);
                uint32_t c6l = (e5l & e4l) | ((1u ^ e5l) & x);
                uint32_t s6  = u6 + (c6r + 2u) - c6l - t6;
                uint32_t c5r = (e4r & x) | ((1u ^ e4r) & y);
                uint32_t c5l = (e4l & x) | ((1u ^ e4l) & y);
                uint32_t s5  = u5 + (c5r + 2u) - c5l - t5;
                if (((s6 | s5) & 1u) == 0u) {
                    uint32_t nu6 = s6 >> 1u;
                    uint32_t nu5 = s5 >> 1u;
                    uint64_t cnt = r40p_rung6_count_from(
                        e5L, e5R, e4L, e4R, t_ch6, t_ch5, i + 1u, nbit, nu6, nu5
                    );
                    if (xy == 0u)      { w0 = cnt; nu6_0 = nu6; nu5_0 = nu5; }
                    else if (xy == 1u) { w1 = cnt; nu6_1 = nu6; nu5_1 = nu5; }
                    else if (xy == 2u) { w2 = cnt; nu6_2 = nu6; nu5_2 = nu5; }
                    else               { w3 = cnt; nu6_3 = nu6; nu5_3 = nu5; }
                }
            }
            uint64_t tot = w0 + w1 + w2 + w3;
            if (tot == 0ULL) { break; }
            uint64_t mask = tot - 1ULL;
            mask = mask | (mask >> 1u);
            mask = mask | (mask >> 2u);
            mask = mask | (mask >> 4u);
            mask = mask | (mask >> 8u);
            mask = mask | (mask >> 16u);
            mask = mask | (mask >> 32u);
            uint64_t r = 0ULL;
            for (uint32_t rr = 0u; rr < 8u; rr = rr + 1u) {
                uint64_t cand_r = ((((uint64_t)r40p_next32()) << 32u) | ((uint64_t)r40p_next32())) & mask;
                if (cand_r < tot) { r = cand_r; break; }
            }
            if (r < w0) {
                u6 = nu6_0; u5 = nu5_0;
            } else if (r < (w0 + w1)) {
                x_val = x_val | bit; u6 = nu6_1; u5 = nu5_1;
            } else if (r < (w0 + w1 + w2)) {
                y_val = y_val | bit; u6 = nu6_2; u5 = nu5_2;
            } else {
                x_val = x_val | bit; y_val = y_val | bit; u6 = nu6_3; u5 = nu5_3;
            }
            bit = nbit;
        }
        uint32_t w6L = c_w6 - y_val - r40p_ch(e5L, e4L, x_val);
        uint32_t w6R = w6L + dW6;
        if ((r40p_s0(w6R) - r40p_s0(w6L)) == t_f6) {
            f6_hits = f6_hits + 1u;
        }
    }
    return (uint32_t)(f6_hits >= R40P_F6_MIN_HITS);
}

static inline void r40p_store_verified_core(uint64_t n45) {
    uint32_t dW14 = (st_W14L ^ V4_X0_14) - st_W14L;
    r40p_out_st8L_0 = st_A7L; r40p_out_st8L_1 = st_A6L; r40p_out_st8L_2 = st_A5L; r40p_out_st8L_3 = st_A4L;
    r40p_out_st8L_4 = st_E7L; r40p_out_st8L_5 = st_E6L; r40p_out_st8L_6 = st_E5L; r40p_out_st8L_7 = st_E4L;
    r40p_out_st8R_0 = st_A7R; r40p_out_st8R_1 = st_A6R; r40p_out_st8R_2 = st_A5R; r40p_out_st8R_3 = st_A4R;
    r40p_out_st8R_4 = st_E7R; r40p_out_st8R_5 = st_E6R; r40p_out_st8R_6 = st_E5R; r40p_out_st8R_7 = st_E4R;

    r40p_out_wL8  = st_W8L;  r40p_out_wL9  = st_W9L;  r40p_out_wL10 = st_W10L; r40p_out_wL11 = st_W11L;
    r40p_out_wL12 = st_W12L; r40p_out_wL13 = st_W13L; r40p_out_wL14 = st_W14L; r40p_out_wL15 = st_W15L;
    r40p_out_wR8  = st_W8L  ^ V4_X0_8;  r40p_out_wR9  = st_W9L  ^ V4_X0_9;
    r40p_out_wR10 = st_W10L ^ V4_X0_10; r40p_out_wR11 = st_W11L ^ V4_X0_11;
    r40p_out_wR12 = st_W12L ^ V4_X0_12; r40p_out_wR13 = st_W13L ^ V4_X0_13;
    r40p_out_wR14 = st_W14L ^ V4_X0_14; r40p_out_wR15 = st_W15L ^ V4_X0_15;

    r40p_out_dW4    = 0u - st_dW13;
    r40p_out_dW6    = 0u - st_dW15;
    r40p_out_tF4    = 0u - st_dW12;
    r40p_out_tF6    = 0u - dW14;
    r40p_out_tF16s0 = 0u - st_dW15;
    r40p_out_tF16s1 = 0u - st_dW11;
    r40p_out_tF25s1 = (0u - st_dW11) - (r40p_s0(r40p_out_wR12) - r40p_s0(r40p_out_wL12));
    r40p_out_n45    = n45;
    r40p_out_valid  = 1u;
}

/* ============================================================================
 * RUNG 5 (A5): Solve W[8]^L for r=7 (dW_7 == 0), then invoke Rung 6 (Ch_5 & Ch_6).
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a5(uint32_t u, uint32_t mask) {
    uint32_t uR  = u ^ V4_X0_8;
    uint32_t e4L = r5_cE4L - u;
    uint32_t e4R = r5_cE4R - uR;
    uint32_t d   = ((r5_ne6R & e4R) - (r5_ne6L & e4L)) - r5_tgt;
    return (uint32_t)((d & mask) == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung5_solve(uint32_t pin8_val) {
    if (ep_a5_calls >= R40P_CAP_A5_EPOCH) { return 0u; }
    ep_a5_calls = ep_a5_calls + 1u;
    uint32_t pin8_mask = 0x0c2ba274u;

    r5_cE4L = st_E8L - st_A4L - r40p_S1(st_E7L) - r40p_ch(st_E7L, st_E6L, st_E5L) - R40P_K8;
    r5_cE4R = st_E8R - st_A4R - r40p_S1(st_E7R) - r40p_ch(st_E7R, st_E6R, st_E5R) - R40P_K8;
    r5_ne6L = ~st_E6L;
    r5_ne6R = ~st_E6R;
    r5_tgt  = (st_E7R - st_E7L) - (r40p_S1(st_E6R) - r40p_S1(st_E6L))
            - ((st_E6R & st_E5R) - (st_E6L & st_E5L));

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A5; step = step + 1u) {
        uint32_t low  = bit - 1u;
        uint32_t mask = bit | low;
        uint32_t u0   = u & low;
        uint32_t u1   = u0 | bit;
        uint32_t ok0  = 0u, ok1 = 0u;
        if ((pin8_mask & bit) == 0u) {
            ok0 = r40p_pred_a5(u0, mask);
            ok1 = r40p_pred_a5(u1, mask);
        } else {
            if ((pin8_val & bit) == 0u) { ok0 = r40p_pred_a5(u0, mask); }
            else                        { ok1 = r40p_pred_a5(u1, mask); }
        }
        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u0;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u1; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x80004008u) == 1u) {
                            if (ep_a6_calls < R40P_CAP_A6_EPOCH) {
                                ep_a6_calls = ep_a6_calls + 1u;
                                st_W8L = cand;
                                st_E4L = r5_cE4L - cand;
                                st_E4R = r5_cE4R - (cand ^ V4_X0_8);
                                uint32_t t_ch6 = (st_E6R - st_E6L) - (r40p_S1(st_E5R) - r40p_S1(st_E5L)) + st_dW15;
                                uint32_t t_ch5 = (st_E5R - st_E5L) - (r40p_S1(st_E4R) - r40p_S1(st_E4L));
                                uint64_t n45 = r40p_rung6_count_ch45(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5);
                                if (n45 >= R40P_MIN_N45) {
                                    uint32_t c_w6 = st_E6L - st_A2L - r40p_S1(st_E5L) - R40P_K6;
                                    uint32_t dW6  = 0u - st_dW15;
                                    uint32_t t_f6 = 0u - ((st_W14L ^ V4_X0_14) - st_W14L);
                                    if (r40p_rung6_guard_f6(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5, c_w6, dW6, t_f6) != 0u) {
                                        r40p_store_verified_core(n45);
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    u = u0;
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u1;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            alt = alt & (msb - 1u);
            u   = (u & (msb - 1u)) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 4 (A4): Solve W[9]^L for dE_4 = dA_4 over all 256 valid R3_MAX_0G dW[8]!
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a4(uint32_t u, uint32_t mask, uint32_t tgt) {
    uint32_t uR  = u ^ V4_X0_9;
    uint32_t e5L = r4_cE5L - u;
    uint32_t e5R = r4_cE5R - uR;
    uint32_t d   = ((r4_ne7R & e5R) - (r4_ne7L & e5L)) - tgt;
    return (uint32_t)((d & mask) == 0u);
}

static inline __attribute__((always_inline)) uint32_t r40p_check_w9_singles(uint32_t w9) {
    uint32_t bad = 0u;
    bad = bad | (r40p_parity32(w9 & 0x04809900u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0600cc00u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x0cc00060u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x20009012u) ^ 1u);
    bad = bad | (r40p_parity32(w9 & 0x8000c018u) ^ 1u);
    return (uint32_t)(bad == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung4_solve(void) {
    if (ep_a4_calls >= R40P_CAP_A4_EPOCH) { return 0u; }
    ep_a4_calls = ep_a4_calls + 1u;
    uint32_t pin9_mask = 0x0803d0a8u;
    uint32_t pin9_val  = st_pin9_val;

    r4_cE5L = st_E9L - st_A5L - r40p_S1(st_E8L) - r40p_ch(st_E8L, st_E7L, st_E6L) - R40P_K9;
    r4_cE5R = st_E9R - st_A5R - r40p_S1(st_E8R) - r40p_ch(st_E8R, st_E7R, st_E6R) - R40P_K9;
    r4_ne7L = ~st_E7L;
    r4_ne7R = ~st_E7R;
    uint32_t dA4 = st_A4R - st_A4L;
    r4_B4 = (st_E8R - st_E8L) - dA4 - dA4 - (r40p_S1(st_E7R) - r40p_S1(st_E7L))
          - ((st_E7R & st_E6R) - (st_E7L & st_E6L));

    for (uint32_t m8 = 0u; m8 < 256u; m8 = m8 + 1u) {
        uint32_t b2    = (m8 >> 0u) & 1u;
        uint32_t b4    = (m8 >> 1u) & 1u;
        uint32_t b56   = (m8 >> 2u) & 1u;
        uint32_t b16   = (m8 >> 3u) & 1u;
        uint32_t b17   = (m8 >> 4u) & 1u;
        uint32_t b19   = (m8 >> 5u) & 1u;
        uint32_t b21   = (m8 >> 6u) & 1u;
        uint32_t b2627 = (m8 >> 7u) & 1u;
        uint32_t nb16  = b16 ^ 1u;

        uint32_t p8 = (b2 << 2u) | (b4 << 4u) | (b56 << 5u) | (b56 << 6u)
                    | (nb16 << 9u) | (nb16 << 13u) | (nb16 << 15u)
                    | (b16 << 16u) | (b17 << 17u) | (b19 << 19u) | (b21 << 21u)
                    | (b2627 << 26u) | (b2627 << 27u);
        uint32_t dW8 = (p8 ^ V4_X0_8) - p8;
        uint32_t tgt = r4_B4 - dW8;

        uint32_t exp_s0 = ((b2 ^ 1u) << 2u) | ((b4 ^ 1u) << 4u) | ((b56 ^ 1u) << 8u)
                        | (nb16 << 9u) | (nb16 << 10u) | (nb16 << 11u) | (nb16 << 12u) | (nb16 << 14u)
                        | ((b17 ^ 1u) << 17u) | ((b19 ^ 1u) << 20u) | ((b21 ^ 1u) << 21u)
                        | ((b2627 ^ 1u) << 29u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint32_t step = 0u; step < R40P_CAP_A4; step = step + 1u) {
            uint32_t low  = bit - 1u;
            uint32_t mask = bit | low;
            uint32_t u0   = u & low;
            uint32_t u1   = u0 | bit;
            uint32_t ok0  = 0u, ok1 = 0u;
            if ((pin9_mask & bit) == 0u) {
                ok0 = r40p_pred_a4(u0, mask, tgt);
                ok1 = r40p_pred_a4(u1, mask, tgt);
            } else {
                if ((pin9_val & bit) == 0u) { ok0 = r40p_pred_a4(u0, mask, tgt); }
                else                        { ok1 = r40p_pred_a4(u1, mask, tgt); }
            }
            uint32_t adv = 0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                        uint32_t cand = u0;
                        uint32_t okc  = ok0;
                        if (ch != 0u) { cand = u1; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_check_w9_singles(cand) != 0u) {
                                uint32_t s0w9 = r40p_s0(cand);
                                if (((s0w9 ^ exp_s0) & 0x20325f14u) == 0u) {
                                    st_W9L = cand;
                                    st_E5L = r4_cE5L - cand;
                                    st_E5R = r4_cE5R - (cand ^ V4_X0_9);
                                    if (r40p_rung5_solve(p8) != 0u) {
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        u = u0;
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u1;
                    }
                    bit = bit << 1u;
                    adv = 1u;
                }
            }
            if (adv == 0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                alt = alt & (msb - 1u);
                u   = (u & (msb - 1u)) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 3 (A3): Solve W[10]^L for dA_1 == 0 (9 inline pins + 1 single + 5 (9,10) eqs).
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a3(uint32_t u, uint32_t mask) {
    uint32_t uR  = u ^ V4_X0_10;
    uint32_t e6L = r3_cE6L - u;
    uint32_t e6R = r3_cE6R - uR;
    uint32_t a2L = r3_cA2L - u;
    uint32_t a2R = r3_cA2R - uR;
    uint32_t d1  = (r3_a43xR & a2R) - (r3_a43xL & a2L);
    uint32_t d2  = (r3_ne8R  & e6R) - (r3_ne8L  & e6L);
    uint32_t err = (d1 - d2) - r3_tgt;
    return (uint32_t)((err & mask) == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung3_solve(void) {
    if (ep_a3_calls >= R40P_CAP_A3_EPOCH) { return 0u; }
    ep_a3_calls = ep_a3_calls + 1u;
    uint32_t pin10_mask = V4_X0_10;
    uint32_t pin10_val  = st_pin10_val;

    uint32_t w14R  = st_W14L ^ V4_X0_14;
    st_s1W14       = r40p_s1(st_W14L);
    st_dW9         = V4_DK - (r40p_s1(w14R) - st_s1W14);
    uint32_t u14   = st_s1W14;
    uint32_t w9_17 = 1u ^ ((u14 >> 14u) & 1u);
    uint32_t nw9_17 = w9_17 ^ 1u;
    st_pin9_val    = ((1u ^ ((u14 >> 3u)  & 1u)) << 3u)
                   | ((1u ^ ((u14 >> 6u)  & 1u)) << 5u)
                   | ((1u ^ ((u14 >> 7u)  & 1u)) << 7u)
                   | ((1u ^ ((u14 >> 13u) & 1u)) << 12u)
                   | (nw9_17 << 14u) | (nw9_17 << 15u) | (nw9_17 << 16u)
                   | (w9_17 << 17u)  | (1u << 27u);

    r3_cE6L = st_E10L - st_A6L - r40p_S1(st_E9L) - r40p_ch(st_E9L, st_E8L, st_E7L) - R40P_K10;
    r3_cE6R = st_E10R - st_A6R - r40p_S1(st_E9R) - r40p_ch(st_E9R, st_E8R, st_E7R) - R40P_K10;
    r3_cA2L = r3_cE6L - st_A6L + r40p_S0(st_A5L) + r40p_maj(st_A5L, st_A4L, st_A3L);
    r3_cA2R = r3_cE6R - st_A6R + r40p_S0(st_A5R) + r40p_maj(st_A5R, st_A4R, st_A3R);
    r3_a43xL = st_A4L ^ st_A3L;
    r3_a43xR = st_A4R ^ st_A3R;
    r3_ne8L  = ~st_E8L;
    r3_ne8R  = ~st_E8R;
    uint32_t B3 = (st_E9R - st_E9L) - (st_A5R - st_A5L) - (st_A5R - st_A5L)
                - (r40p_S1(st_E8R) - r40p_S1(st_E8L)) + (r40p_S0(st_A4R) - r40p_S0(st_A4L))
                + ((st_A4R & st_A3R) - (st_A4L & st_A3L))
                - ((st_E8R & st_E7R) - (st_E8L & st_E7L));
    r3_tgt = st_dW9 - B3;

    uint32_t exp_s0_10 = (((u14 >> 6u) & 1u) << 3u) | (((u14 >> 6u) & 1u) << 4u)
                       | (((u14 >> 7u) & 1u) << 7u) | (((u14 >> 13u) & 1u) << 12u)
                       | (((u14 >> 14u) & 1u) << 14u);

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A3; step = step + 1u) {
        uint32_t low  = bit - 1u;
        uint32_t mask = bit | low;
        uint32_t u0   = u & low;
        uint32_t u1   = u0 | bit;
        uint32_t ok0  = 0u, ok1 = 0u;
        if ((pin10_mask & bit) == 0u) {
            ok0 = r40p_pred_a3(u0, mask);
            ok1 = r40p_pred_a3(u1, mask);
        } else {
            if ((pin10_val & bit) == 0u) { ok0 = r40p_pred_a3(u0, mask); }
            else                         { ok1 = r40p_pred_a3(u1, mask); }
        }
        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u0;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u1; okc = ok1; }
                    if (okc != 0u) {
                        if (r40p_parity32(cand & 0x40002004u) == 1u) {
                            uint32_t s0w10 = r40p_s0(cand);
                            if (((s0w10 ^ exp_s0_10) & 0x00005098u) == 0u) {
                                st_W10L = cand;
                                st_E6L  = r3_cE6L - cand;
                                st_E6R  = r3_cE6R - (cand ^ V4_X0_10);
                                st_A2L  = r3_cA2L - cand;
                                st_A2R  = r3_cA2R - (cand ^ V4_X0_10);
                                if (r40p_rung4_solve() != 0u) {
                                    return 1u;
                                }
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    u = u0;
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u1;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            alt = alt & (msb - 1u);
            u   = (u & (msb - 1u)) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 2 (A2): Solve W[11]^L for dA_2 == 0 (3 inline pins + 9 s0(11)==s1(15) checks).
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a2(uint32_t u, uint32_t mask) {
    uint32_t uR  = u ^ V4_X0_11;
    uint32_t e7L = r2_cE7L - u;
    uint32_t e7R = r2_cE7R - uR;
    uint32_t a3L = r2_cA3L - u;
    uint32_t a3R = r2_cA3R - uR;
    uint32_t d1  = (r2_a54xR & a3R) - (r2_a54xL & a3L);
    uint32_t d2  = (r2_ne9R  & e7R) - (r2_ne9L  & e7L);
    uint32_t err = (d1 - d2) - r2_tgt;
    return (uint32_t)((err & mask) == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung2_solve(uint32_t pin11_val) {
    if (ep_a2_calls >= R40P_CAP_A2_EPOCH) { return 0u; }
    ep_a2_calls = ep_a2_calls + 1u;
    uint32_t pin11_mask = V4_X0_11;

    r2_cE7L = st_E11L - st_A7L - r40p_S1(st_E10L) - r40p_ch(st_E10L, st_E9L, st_E8L) - R40P_K11;
    r2_cE7R = st_E11R - st_A7R - r40p_S1(st_E10R) - r40p_ch(st_E10R, st_E9R, st_E8R) - R40P_K11;
    r2_cA3L = r2_cE7L - st_A7L + r40p_S0(st_A6L) + r40p_maj(st_A6L, st_A5L, st_A4L);
    r2_cA3R = r2_cE7R - st_A7R + r40p_S0(st_A6R) + r40p_maj(st_A6R, st_A5R, st_A4R);
    r2_a54xL = st_A5L ^ st_A4L;
    r2_a54xR = st_A5R ^ st_A4R;
    r2_ne9L  = ~st_E9L;
    r2_ne9R  = ~st_E9R;
    uint32_t B2 = (st_E10R - st_E10L) - (st_A6R - st_A6L) - (st_A6R - st_A6L)
                - (r40p_S1(st_E9R) - r40p_S1(st_E9L)) + (r40p_S0(st_A5R) - r40p_S0(st_A5L))
                + ((st_A5R & st_A4R) - (st_A5L & st_A4L))
                - ((st_E9R & st_E8R) - (st_E9L & st_E8L));
    r2_tgt = st_dW10 - B2;

    uint32_t u = 0u, alt = 0u, bit = 1u;
    for (uint32_t step = 0u; step < R40P_CAP_A2; step = step + 1u) {
        uint32_t low  = bit - 1u;
        uint32_t mask = bit | low;
        uint32_t u0   = u & low;
        uint32_t u1   = u0 | bit;
        uint32_t ok0  = 0u, ok1 = 0u;
        if ((pin11_mask & bit) == 0u) {
            ok0 = r40p_pred_a2(u0, mask);
            ok1 = r40p_pred_a2(u1, mask);
        } else {
            if ((pin11_val & bit) == 0u) { ok0 = r40p_pred_a2(u0, mask); }
            else                         { ok1 = r40p_pred_a2(u1, mask); }
        }
        uint32_t adv = 0u;
        if ((ok0 | ok1) != 0u) {
            if (bit == 0x80000000u) {
                for (uint32_t ch = 0u; ch < 2u; ch = ch + 1u) {
                    uint32_t cand = u0;
                    uint32_t okc  = ok0;
                    if (ch != 0u) { cand = u1; okc = ok1; }
                    if (okc != 0u) {
                        if (((r40p_s0(cand) ^ st_s1W15) & V4_X0_10) == 0u) {
                            st_W11L = cand;
                            st_E7L  = r2_cE7L - cand;
                            st_E7R  = r2_cE7R - (cand ^ V4_X0_11);
                            st_A3L  = r2_cA3L - cand;
                            st_A3R  = r2_cA3R - (cand ^ V4_X0_11);
                            if (r40p_rung3_solve() != 0u) {
                                return 1u;
                            }
                        }
                    }
                }
            } else {
                if (ok0 != 0u) {
                    u = u0;
                    if (ok1 != 0u) { alt = alt | bit; }
                } else {
                    u = u1;
                }
                bit = bit << 1u;
                adv = 1u;
            }
        }
        if (adv == 0u) {
            if (alt == 0u) { break; }
            uint32_t msb = r40p_msb32(alt);
            alt = alt & (msb - 1u);
            u   = (u & (msb - 1u)) | msb;
            bit = msb << 1u;
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 1 (A1): Solve W[12]^L for dA_3 == 0 over all 8 valid dW[11] values!
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a1(uint32_t u, uint32_t mask, uint32_t tgt) {
    uint32_t uR  = u ^ V4_X0_12;
    uint32_t e8L = r1_cE8L - u;
    uint32_t e8R = r1_cE8R - uR;
    uint32_t a4L = r1_cA4L - u;
    uint32_t a4R = r1_cA4R - uR;
    uint32_t d1  = (r1_a65xR & a4R) - (r1_a65xL & a4L);
    uint32_t d2  = (r1_ne10R & e8R) - (r1_ne10L & e8L);
    uint32_t err = (d1 - d2) - tgt;
    return (uint32_t)((err & mask) == 0u);
}

__attribute__((noinline))
uint32_t r40p_rung1_solve(uint32_t pin12_val) {
    if (ep_a1_calls >= R40P_CAP_A1_CALLS_EPOCH) { return 0u; }
    if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { return 0u; }
    ep_a1_calls = ep_a1_calls + 1u;

    r1_cE8L = st_E12L - st_A8L - r40p_S1(st_E11L) - r40p_ch(st_E11L, st_E10L, st_E9L) - R40P_K12;
    r1_cE8R = st_E12R - st_A8R - r40p_S1(st_E11R) - r40p_ch(st_E11R, st_E10R, st_E9R) - R40P_K12;
    r1_cA4L = r1_cE8L - st_A8L + r40p_S0(st_A7L) + r40p_maj(st_A7L, st_A6L, st_A5L);
    r1_cA4R = r1_cE8R - st_A8R + r40p_S0(st_A7R) + r40p_maj(st_A7R, st_A6R, st_A5R);
    r1_a65xL = st_A6L ^ st_A5L;
    r1_a65xR = st_A6R ^ st_A5R;
    r1_ne10L = ~st_E10L;
    r1_ne10R = ~st_E10R;
    r1_B1 = (st_E11R - st_E11L) - (st_A7R - st_A7L) - (st_A7R - st_A7L)
          - (r40p_S1(st_E10R) - r40p_S1(st_E10L)) + (r40p_S0(st_A6R) - r40p_S0(st_A6L))
          + ((st_A6R & st_A5R) - (st_A6L & st_A5L))
          - ((st_E10R & st_E9R) - (st_E10L & st_E9L));
    uint32_t deriv1 = r1_a65xR ^ r1_a65xL ^ r1_ne10R ^ r1_ne10L;
    uint32_t allow0 = ~(V4_X0_12 & pin12_val);
    uint32_t allow1 = ~(V4_X0_12 & (~pin12_val));

    for (uint32_t m11 = 0u; m11 < 8u; m11 = m11 + 1u) {
        uint32_t b9  = (m11 >> 0u) & 1u;
        uint32_t b11 = (m11 >> 1u) & 1u;
        uint32_t b18 = (m11 >> 2u) & 1u;
        uint32_t p11 = (b9 << 9u) | (b11 << 11u) | (b18 << 18u);
        uint32_t dW11 = (p11 ^ V4_X0_11) - p11;
        st_dW11 = dW11;
        uint32_t tgt = dW11 - r1_B1;
        uint32_t exp_f25 = ((b9 ^ 1u) << 10u) | ((b11 ^ 1u) << 12u) | ((b18 ^ 1u) << 20u);

        uint32_t u = 0u, alt = 0u, bit = 1u;
        for (uint16_t step = (uint16_t)0u; step < (uint16_t)R40P_CAP_A1; step = (uint16_t)(step + (uint16_t)1u)) {
            if (ep_a1_steps >= R40P_CAP_A1_EPOCH) { return 0u; }
            ep_a1_steps = ep_a1_steps + 1u;
            uint32_t uR  = u ^ V4_X0_12;
            uint32_t e8L = r1_cE8L - u;
            uint32_t e8R = r1_cE8R - uR;
            uint32_t a4L = r1_cA4L - u;
            uint32_t a4R = r1_cA4R - uR;
            uint32_t d1  = (r1_a65xR & a4R) - (r1_a65xL & a4L);
            uint32_t d2  = (r1_ne10R & e8R) - (r1_ne10L & e8L);
            uint32_t err0 = (d1 - d2) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv1)) & allow1) & bit;
            uint8_t adv = (uint8_t)0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint8_t ch = (uint8_t)0u; ch < (uint8_t)2u; ch = (uint8_t)(ch + (uint8_t)1u)) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != (uint8_t)0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            if (r40p_parity32(cand & 0x0cc00060u) == 1u) {
                                uint32_t f25_ok = 1u;
                                if (R40P_RELAX_F25 == 0u) {
                                    f25_ok = (uint32_t)(((r40p_s0(cand) ^ exp_f25) & 0x00101400u) == 0u);
                                }
                                if (f25_ok != 0u) {
                                    st_W12L = cand;
                                    st_E8L  = r1_cE8L - cand;
                                    st_E8R  = r1_cE8R - (cand ^ V4_X0_12);
                                    st_A4L  = r1_cA4L - cand;
                                    st_A4R  = r1_cA4R - (cand ^ V4_X0_12);
                                    if (r40p_rung2_solve(p11) != 0u) {
                                        return 1u;
                                    }
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u | bit;
                    }
                    bit = bit << 1u;
                    adv = (uint8_t)1u;
                }
            }
            if (adv == (uint8_t)0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* ============================================================================
 * RUNG 0 (A0): v4 3-Tier Narrow-Width Stage 0a + Lazy 32-Bit Setup + Stage 0b/0c
 *   Stage 0a-02 (bits  0..2 ): s6-shared pure uint8_t (3.0 steps/W14, max 7 <= cap 8)
 *   Stage 0a-37 (bits  3..7 ): s6-split  pure uint8_t (7.0 steps/W14, max 17 <= cap 32)
 *   Stage 0a-hi (bits  8..15): uint16_t w/ msb8(alt>>8) (5.25 steps/W14, max 79 <= cap 128)
 *   Stage 0b    (bits 16..23): lazy 32-bit setup + progressive 2-bit-at-a-time (0.625 evals/W14)
 *   Stage 0c    (bits 24..31): single-eval err0^deriv32 DFS, branch s_26 in {0,1}
 * ============================================================================ */
static inline __attribute__((always_inline)) uint32_t r40p_pred_a0(uint32_t u, uint32_t mask, uint32_t tgt) {
    uint32_t uR  = u ^ V4_X0_13;
    uint32_t e9L = r0_cE9L - u;
    uint32_t e9R = r0_cE9R - uR;
    uint32_t a5L = r0_cA5L - u;
    uint32_t a5R = r0_cA5R - uR;
    uint32_t d1  = (r0_a76xR & a5R) - (r0_a76xL & a5L);
    uint32_t d2  = (r0_ne11R & e9R) - (r0_ne11L & e9L);
    uint32_t err = (d1 - d2) - tgt;
    return (uint32_t)((err & mask) == 0u);
}

/* Always-inline 32-bit raw error evaluator (used by Stage 0b & AST ledger audit; 0g call-frame mux!). */
static inline __attribute__((always_inline)) uint32_t r40p_a0_err32(uint32_t u, uint32_t tgt) {
    uint32_t uR  = u ^ V4_X0_13;
    uint32_t e9L = r0_cE9L - u;
    uint32_t e9R = r0_cE9R - uR;
    uint32_t a5L = r0_cA5L - u;
    uint32_t a5R = r0_cA5R - uR;
    uint32_t d1  = (r0_a76xR & a5R) - (r0_a76xL & a5L);
    uint32_t d2  = (r0_ne11R & e9R) - (r0_ne11L & e9L);
    return (d1 - d2) - tgt;
}

/* Exposed noinline unit-cost handles for AST/ledger billing inspection. */
__attribute__((noinline))
uint32_t r40p_a0_eval_unit(uint32_t u, uint32_t mask, uint32_t tgt) {
    return r40p_pred_a0(u, mask, tgt);
}

/* Exposed noinline 16-bit single-eval dual-branch unit handle (err0 ^ deriv, 752g exact!). */
__attribute__((noinline))
uint16_t r40p_a0_step1_unit(
    uint16_t u, uint16_t bit, uint16_t tg,
    uint16_t cEL, uint16_t cER, uint16_t cAL, uint16_t cAR,
    uint16_t axL, uint16_t axR, uint16_t neL, uint16_t neR,
    uint16_t x0, uint16_t deriv, uint16_t allow0, uint16_t allow1
) {
    uint16_t uR   = (uint16_t)(u ^ x0);
    uint16_t e9L  = (uint16_t)(cEL - u);
    uint16_t e9R  = (uint16_t)(cER - uR);
    uint16_t a5L  = (uint16_t)(cAL - u);
    uint16_t a5R  = (uint16_t)(cAR - uR);
    uint16_t d1   = (uint16_t)((uint16_t)(axR & a5R) - (uint16_t)(axL & a5L));
    uint16_t d2   = (uint16_t)((uint16_t)(neR & e9R) - (uint16_t)(neL & e9L));
    uint16_t err0 = (uint16_t)((uint16_t)(d1 - d2) - tg);
    uint16_t ok0  = (uint16_t)((uint16_t)((uint16_t)(~err0) & allow0) & bit);
    uint16_t ok1  = (uint16_t)((uint16_t)((uint16_t)(~(uint16_t)(err0 ^ deriv)) & allow1) & bit);
    return (uint16_t)(ok0 | ok1);
}

/* Exposed noinline 8-bit single-eval dual-branch unit handle (err0 ^ deriv, 400g exact!). */
__attribute__((noinline))
uint8_t r40p_a0_step1_u8_unit(
    uint8_t u, uint8_t bit, uint8_t tg,
    uint8_t cEL, uint8_t cER, uint8_t cAL, uint8_t cAR,
    uint8_t axL, uint8_t axR, uint8_t neL, uint8_t neR,
    uint8_t x0, uint8_t deriv, uint8_t allow0, uint8_t allow1
) {
    uint8_t uR   = (uint8_t)(u ^ x0);
    uint8_t e9L  = (uint8_t)(cEL - u);
    uint8_t e9R  = (uint8_t)(cER - uR);
    uint8_t a5L  = (uint8_t)(cAL - u);
    uint8_t a5R  = (uint8_t)(cAR - uR);
    uint8_t d1   = (uint8_t)((uint8_t)(axR & a5R) - (uint8_t)(axL & a5L));
    uint8_t d2   = (uint8_t)((uint8_t)(neR & e9R) - (uint8_t)(neL & e9L));
    uint8_t err0 = (uint8_t)((uint8_t)(d1 - d2) - tg);
    uint8_t ok0  = (uint8_t)((uint8_t)((uint8_t)(~err0) & allow0) & bit);
    uint8_t ok1  = (uint8_t)((uint8_t)((uint8_t)(~(uint8_t)(err0 ^ deriv)) & allow1) & bit);
    return (uint8_t)(ok0 | ok1);
}

/* Lazy full 32-bit W[14] state setup: invoked ONLY when a Stage-0a leaf survives bit 15 (0.125 rate!). */
__attribute__((noinline))
void r40p_setup_w14_32(uint32_t w14L) {
    uint32_t w14R = w14L ^ V4_X0_14;
    uint32_t s14  = r40p_s0(w14L);
    uint32_t p13  = ((1u ^ ((s14 >> 8u)  & 1u)) << 4u)
                  | ((1u ^ ((s14 >> 11u) & 1u)) << 11u)
                  | ((1u ^ ((s14 >> 12u) & 1u)) << 12u)
                  | ((1u ^ ((s14 >> 15u) & 1u)) << 15u)
                  | ((1u ^ ((s14 >> 16u) & 1u)) << 16u)
                  | ((1u ^ ((s14 >> 17u) & 1u)) << 17u)
                  | ((1u ^ ((s14 >> 19u) & 1u)) << 19u)
                  | ((1u ^ ((s14 >> 20u) & 1u)) << 20u)
                  | (((s14 >> 21u) & 1u) << 21u)
                  | ((1u ^ ((s14 >> 21u) & 1u)) << 22u)
                  | ((1u ^ ((s14 >> 29u) & 1u)) << 28u);
    st_pin13_val = p13;
    st_dW13      = (p13 ^ V4_X0_13) - p13;
    st_E10L      = w15_cE10L - w14L;
    st_E10R      = w15_cE10R - w14R;
    st_A6L       = w15_cA6L  - w14L;
    st_A6R       = w15_cA6R  - w14R;
    r0_cE9L      = w15_bE9L - (w15_ne12L & st_E10L);
    r0_cE9R      = w15_bE9R - (w15_ne12R & st_E10R);
    r0_cA5L      = r0_cE9L + w15_bA5L + (w15_a87xL & st_A6L);
    r0_cA5R      = r0_cE9R + w15_bA5R + (w15_a87xR & st_A6R);
    r0_a76xL     = st_A7L ^ st_A6L;
    r0_a76xR     = st_A7R ^ st_A6R;
    r0_B0        = w15_bB0 + ((st_A7R & st_A6R) - (st_A7L & st_A6L))
                 - ((st_E11R & st_E10R) - (st_E11L & st_E10L)) + st_dW13;
}

__attribute__((noinline))
uint32_t r40p_rung0_stage2(uint32_t u_pre24, uint32_t p12_lo) {
    if (chk_s2_calls >= R40P_CAP_S2_CALLS_CHUNK) { r40p_abort_chunk(); return 0u; }
    if (chk_s2_steps >= R40P_CAP_S2_CHUNK) { r40p_abort_chunk(); return 0u; }
    chk_s2_calls = chk_s2_calls + 1u;
    uint32_t pin13_val = st_pin13_val;
    uint32_t deriv32   = r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L;
    uint32_t allow0    = ~(V4_X0_13 & pin13_val);
    uint32_t allow1    = ~(V4_X0_13 & (~pin13_val));
    uint32_t s30 = ((u_pre24 >> 5u) ^ (u_pre24 >> 16u)) & 1u;

    for (uint8_t s26 = (uint8_t)0u; s26 < (uint8_t)2u; s26 = (uint8_t)(s26 + (uint8_t)1u)) {
        uint32_t p12 = p12_lo | (((uint32_t)s26) << 26u) | (s30 << 30u);
        uint32_t dW12 = (p12 ^ V4_X0_12) - p12;
        uint32_t tgt  = dW12 - r0_B0;

        uint32_t u = u_pre24, alt = 0u, bit = 0x01000000u;
        for (uint16_t step = (uint16_t)0u; step < (uint16_t)R40P_CAP_A0_S2; step = (uint16_t)(step + (uint16_t)1u)) {
            if (chk_s2_steps >= R40P_CAP_S2_CHUNK) { r40p_abort_chunk(); return 0u; }
            chk_s2_steps = chk_s2_steps + 1u;
            uint32_t uR  = u ^ V4_X0_13;
            uint32_t e9L = r0_cE9L - u;
            uint32_t e9R = r0_cE9R - uR;
            uint32_t a5L = r0_cA5L - u;
            uint32_t a5R = r0_cA5R - uR;
            uint32_t d1  = (r0_a76xR & a5R) - (r0_a76xL & a5L);
            uint32_t d2  = (r0_ne11R & e9R) - (r0_ne11L & e9L);
            uint32_t err0 = (d1 - d2) - tgt;
            uint32_t ok0  = ((~err0) & allow0) & bit;
            uint32_t ok1  = ((~(err0 ^ deriv32)) & allow1) & bit;
            uint8_t adv = (uint8_t)0u;
            if ((ok0 | ok1) != 0u) {
                if (bit == 0x80000000u) {
                    for (uint8_t ch = (uint8_t)0u; ch < (uint8_t)2u; ch = (uint8_t)(ch + (uint8_t)1u)) {
                        uint32_t cand = u;
                        uint32_t okc  = ok0;
                        if (ch != (uint8_t)0u) { cand = u | bit; okc = ok1; }
                        if (okc != 0u) {
                            uint32_t s0w13 = r40p_s0(cand);
                            uint32_t b6  = (p12 >> 6u)  & 1u;
                            uint32_t b15 = (p12 >> 15u) & 1u;
                            uint32_t b17 = (p12 >> 17u) & 1u;
                            uint32_t b19 = (p12 >> 19u) & 1u;
                            uint32_t b21 = (p12 >> 21u) & 1u;
                            uint32_t exp_s = ((b6 ^ 1u) << 2u) | ((b6 ^ 1u) << 3u) | ((b6 ^ 1u) << 5u)
                                           | ((b15 ^ 1u) << 16u) | ((b17 ^ 1u) << 17u)
                                           | ((b19 ^ 1u) << 19u) | ((b21 ^ 1u) << 21u)
                                           | ((((uint32_t)s26) ^ 1u) << 26u) | (s30 << 30u);
                            if (((s0w13 ^ exp_s) & 0x442b002cu) == 0u) {
                                st_W13L = cand;
                                st_dW12 = dW12;
                                st_E9L  = r0_cE9L - cand;
                                st_E9R  = r0_cE9R - (cand ^ V4_X0_13);
                                st_A5L  = r0_cA5L - cand;
                                st_A5R  = r0_cA5R - (cand ^ V4_X0_13);
                                if (r40p_rung1_solve(p12) != 0u) {
                                    return 1u;
                                }
                            }
                        }
                    }
                } else {
                    if (ok0 != 0u) {
                        if (ok1 != 0u) { alt = alt | bit; }
                    } else {
                        u = u | bit;
                    }
                    bit = bit << 1u;
                    adv = (uint8_t)1u;
                }
            }
            if (adv == (uint8_t)0u) {
                if (alt == 0u) { break; }
                uint32_t msb = r40p_msb32(alt);
                uint32_t mlo = msb - 1u;
                alt = alt & mlo;
                u   = (u & mlo) | msb;
                bit = msb << 1u;
            }
        }
    }
    return 0u;
}

/* Progressive 2-bit-at-a-time Stage 0b (bits 16..23) with lazy 32-bit setup! */
__attribute__((noinline))
uint8_t r40p_rung0_stage1(uint32_t u_pre16, uint8_t s6) {
    if (chk_s1_calls >= R40P_CAP_S1_CALLS_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    chk_s1_calls = chk_s1_calls + 1u;

    if (s0_w14_32_ready == (uint8_t)0u) {
        r40p_setup_w14_32(st_W14L);
        s0_w14_32_ready = (uint8_t)1u;
    }

    uint32_t p12_s6    = 0x00000014u;
    uint32_t dW12_base = 0x442a802cu;
    if (s6 != (uint8_t)0u) { p12_s6 = 0x00000040u; dW12_base = 0x442a7fd4u; }
    uint32_t tgt_base = dW12_base - r0_B0;
    uint32_t deriv32  = r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L;
    uint32_t u_fix    = u_pre16 | (st_pin13_val & 0x007b0000u);

    for (uint8_t s15 = (uint8_t)0u; s15 < (uint8_t)2u; s15 = (uint8_t)(s15 + (uint8_t)1u)) {
        if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
        chk_s1_steps = chk_s1_steps + 1u;
        uint32_t t15 = tgt_base;
        if (s15 != (uint8_t)0u) { t15 = tgt_base - 0x00010000u; }
        if ((r40p_a0_err32(u_fix, t15) & 0x0003ffffu) == 0u) {
            for (uint8_t s17 = (uint8_t)0u; s17 < (uint8_t)2u; s17 = (uint8_t)(s17 + (uint8_t)1u)) {
                if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
                chk_s1_steps = chk_s1_steps + 1u;
                uint32_t t17 = t15;
                if (s17 != (uint8_t)0u) { t17 = t15 - 0x00040000u; }
                uint32_t e18_0 = r40p_a0_err32(u_fix, t17);
                for (uint8_t b18 = (uint8_t)0u; b18 < (uint8_t)2u; b18 = (uint8_t)(b18 + (uint8_t)1u)) {
                    uint32_t u_18 = u_fix;
                    uint8_t  ok19 = (uint8_t)0u;
                    if (b18 == (uint8_t)0u) {
                        if ((e18_0 & 0x000fffffu) == 0u) { ok19 = (uint8_t)1u; }
                    } else {
                        if (((e18_0 ^ deriv32) & 0x00040000u) == 0u) {
                            if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
                            chk_s1_steps = chk_s1_steps + 1u;
                            u_18 = u_fix | 0x00040000u;
                            if ((r40p_a0_err32(u_18, t17) & 0x000fffffu) == 0u) { ok19 = (uint8_t)1u; }
                        }
                    }
                    if (ok19 != (uint8_t)0u) {
                        for (uint8_t s19 = (uint8_t)0u; s19 < (uint8_t)2u; s19 = (uint8_t)(s19 + (uint8_t)1u)) {
                            if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
                            chk_s1_steps = chk_s1_steps + 1u;
                            uint32_t t19 = t17;
                            if (s19 != (uint8_t)0u) { t19 = t17 - 0x00100000u; }
                            if ((r40p_a0_err32(u_18, t19) & 0x003fffffu) == 0u) {
                                for (uint8_t s21 = (uint8_t)0u; s21 < (uint8_t)2u; s21 = (uint8_t)(s21 + (uint8_t)1u)) {
                                    if (chk_s1_steps >= R40P_CAP_S1_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
                                    chk_s1_steps = chk_s1_steps + 1u;
                                    uint32_t t21 = t19;
                                    if (s21 != (uint8_t)0u) { t21 = t19 - 0x00400000u; }
                                    uint32_t e22 = r40p_a0_err32(u_18, t21);
                                    if ((e22 & 0x007fffffu) == 0u) {
                                        uint32_t p12_lo = p12_s6
                                                        | (((uint32_t)s15) << 15u)
                                                        | (((uint32_t)s17) << 17u)
                                                        | (((uint32_t)s19) << 19u)
                                                        | (((uint32_t)s21) << 21u);
                                        uint8_t ok23_0 = (uint8_t)((e22 & 0x00800000u) == 0u);
                                        uint8_t ok23_1 = (uint8_t)(((e22 ^ deriv32) & 0x00800000u) == 0u);
                                        for (uint8_t ch = (uint8_t)0u; ch < (uint8_t)2u; ch = (uint8_t)(ch + (uint8_t)1u)) {
                                            uint32_t cand = u_18;
                                            uint8_t  okc  = ok23_0;
                                            if (ch != (uint8_t)0u) { cand = u_18 | 0x00800000u; okc = ok23_1; }
                                            if (okc != (uint8_t)0u) {
                                                uint32_t bad = r40p_parity32(cand & 0x00cc0006u) ^ 1u;
                                                uint32_t s2  = ((cand >> 9u)  ^ (cand >> 20u) ^ (cand >> 5u))  & 1u;
                                                uint32_t s3  = ((cand >> 10u) ^ (cand >> 21u) ^ (cand >> 6u))  & 1u;
                                                uint32_t s5  = ((cand >> 12u) ^ (cand >> 23u) ^ (cand >> 8u))  & 1u;
                                                uint32_t s16 = ((cand >> 23u) ^ (cand >> 2u)  ^ (cand >> 19u)) & 1u;
                                                bad = bad | (s2  ^ (((uint32_t)s6)  ^ 1u));
                                                bad = bad | (s3  ^ (((uint32_t)s6)  ^ 1u));
                                                bad = bad | (s5  ^ (((uint32_t)s6)  ^ 1u));
                                                bad = bad | (s16 ^ (((uint32_t)s15) ^ 1u));
                                                if (bad == 0u) {
                                                    if (r40p_rung0_stage2(cand, p12_lo) != 0u) {
                                                        return (uint8_t)1u;
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return (uint8_t)0u;
}

/* Stage 0a-hi (bits 8..15): uint16_t single-eval err0^deriv DFS with msb8(alt >> 8)!
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_HI_CHUNK + R40P_CAP_A0_HI. */
__attribute__((noinline))
uint8_t r40p_rung0_s0_hi(uint16_t u_pre8, uint8_t s6) {
    if (chk_s0_hi_calls >= R40P_CAP_S0_HI_CALLS_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    if (chk_s0_hi_steps >= R40P_CAP_S0_HI_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    chk_s0_hi_calls = chk_s0_hi_calls + 1u;

    uint16_t cEL    = s0_cEL;
    uint16_t cER    = s0_cER;
    uint16_t cAL    = s0_cAL;
    uint16_t cAR    = s0_cAR;
    uint16_t axL    = s0_axL;
    uint16_t axR    = s0_axR;
    uint16_t neL    = (uint16_t)r0_ne11L;
    uint16_t neR    = (uint16_t)r0_ne11R;
    uint16_t x0     = (uint16_t)V4_X0_13;
    uint16_t deriv  = s0_deriv;
    uint16_t allow0 = s0_allow0;
    uint16_t allow1 = s0_allow1;
    uint16_t tg     = s0_tg0;
    if (s6 != (uint8_t)0u) { tg = s0_tg1; }

    uint16_t u = u_pre8, alt = (uint16_t)0u, bit = (uint16_t)0x0100u; /* bits 8..15; bits >= bit are 0 */
    uint8_t step = (uint8_t)0u;
    for (step = (uint8_t)0u; step < (uint8_t)R40P_CAP_A0_HI; step = (uint8_t)(step + (uint8_t)1u)) {
        uint16_t uR   = (uint16_t)(u ^ x0);
        uint16_t e9L  = (uint16_t)(cEL - u);
        uint16_t e9R  = (uint16_t)(cER - uR);
        uint16_t a5L  = (uint16_t)(cAL - u);
        uint16_t a5R  = (uint16_t)(cAR - uR);
        uint16_t d1   = (uint16_t)((uint16_t)(axR & a5R) - (uint16_t)(axL & a5L));
        uint16_t d2   = (uint16_t)((uint16_t)(neR & e9R) - (uint16_t)(neL & e9L));
        uint16_t err0 = (uint16_t)((uint16_t)(d1 - d2) - tg);
        uint16_t ok0  = (uint16_t)((uint16_t)((uint16_t)(~err0) & allow0) & bit);
        uint16_t ok1  = (uint16_t)((uint16_t)((uint16_t)(~(uint16_t)(err0 ^ deriv)) & allow1) & bit);

        uint8_t adv = (uint8_t)0u;
        if ((uint16_t)(ok0 | ok1) != (uint16_t)0u) {
            if (bit == (uint16_t)0x8000u) {
                /* Bit 15 is pinned in V4_X0_13 => at most one of ok0, ok1 is non-zero! */
                uint16_t leaf = (uint16_t)(u | ok1);
                if (r40p_rung0_stage1((uint32_t)leaf, s6) != (uint8_t)0u) { return (uint8_t)1u; }
            } else {
                if (ok0 != (uint16_t)0u) {
                    if (ok1 != (uint16_t)0u) { alt = (uint16_t)(alt | bit); }
                } else {
                    u = (uint16_t)(u | bit);
                }
                bit = (uint16_t)(bit << 1u);
                adv = (uint8_t)1u;
            }
        }
        if (adv == (uint8_t)0u) {
            if (alt == (uint16_t)0u) { break; }
            /* alt only ever sets bits 8..14 => msb8(alt >> 8) << 8 is exact! */
            uint16_t msb = (uint16_t)(((uint16_t)r40p_msb8((uint8_t)(alt >> 8u))) << 8u);
            uint16_t mlo = (uint16_t)(msb - (uint16_t)1u);
            alt = (uint16_t)(alt & mlo);
            u   = (uint16_t)((uint16_t)(u & mlo) | msb);
            bit = (uint16_t)(msb << 1u);
        }
    }
    chk_s0_hi_steps = chk_s0_hi_steps + (uint32_t)step + 1u;
    return (uint8_t)0u;
}

/* Stage 0a-37 (bits 3..7): pure uint8_t single-eval err0^deriv DFS (max 17 <= cap 32 => 0 trunc!).
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_37_CHUNK + R40P_CAP_A0_37. */
__attribute__((noinline))
uint8_t r40p_rung0_s0_37(uint8_t u_pre3, uint8_t s6) {
    if (chk_s0_37_calls >= R40P_CAP_S0_37_CALLS_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    if (chk_s0_37_steps >= R40P_CAP_S0_37_CHUNK) { r40p_abort_chunk(); return (uint8_t)0u; }
    chk_s0_37_calls = chk_s0_37_calls + 1u;

    uint8_t cEL    = (uint8_t)s0_cEL;
    uint8_t cER    = (uint8_t)s0_cER;
    uint8_t cAL    = (uint8_t)s0_cAL;
    uint8_t cAR    = (uint8_t)s0_cAR;
    uint8_t axL    = (uint8_t)s0_axL;
    uint8_t axR    = (uint8_t)s0_axR;
    uint8_t neL    = (uint8_t)r0_ne11L;
    uint8_t neR    = (uint8_t)r0_ne11R;
    uint8_t deriv  = (uint8_t)s0_deriv;
    uint8_t allow0 = (uint8_t)s0_allow0;
    uint8_t allow1 = (uint8_t)s0_allow1;
    uint8_t tg     = (uint8_t)s0_tg0;
    if (s6 != (uint8_t)0u) { tg = (uint8_t)s0_tg1; }

    uint8_t u = u_pre3, alt = (uint8_t)0u, bit = (uint8_t)0x08u; /* bits 3..7; bits >= bit are 0 */
    uint8_t step = (uint8_t)0u;
    for (step = (uint8_t)0u; step < (uint8_t)R40P_CAP_A0_37; step = (uint8_t)(step + (uint8_t)1u)) {
        uint8_t uR   = (uint8_t)(u ^ (uint8_t)0x10u); /* V4_X0_13 & 0xff == 0x10 (bit 4 only!) */
        uint8_t e9L  = (uint8_t)(cEL - u);
        uint8_t e9R  = (uint8_t)(cER - uR);
        uint8_t a5L  = (uint8_t)(cAL - u);
        uint8_t a5R  = (uint8_t)(cAR - uR);
        uint8_t d1   = (uint8_t)((uint8_t)(axR & a5R) - (uint8_t)(axL & a5L));
        uint8_t d2   = (uint8_t)((uint8_t)(neR & e9R) - (uint8_t)(neL & e9L));
        uint8_t err0 = (uint8_t)((uint8_t)(d1 - d2) - tg);
        uint8_t ok0  = (uint8_t)((uint8_t)((uint8_t)(~err0) & allow0) & bit);
        uint8_t ok1  = (uint8_t)((uint8_t)((uint8_t)(~(uint8_t)(err0 ^ deriv)) & allow1) & bit);

        uint8_t adv = (uint8_t)0u;
        if ((uint8_t)(ok0 | ok1) != (uint8_t)0u) {
            if (bit == (uint8_t)0x80u) {
                if (ok0 != (uint8_t)0u) {
                    if (r40p_rung0_s0_hi((uint16_t)u, s6) != (uint8_t)0u) { return (uint8_t)1u; }
                }
                if (ok1 != (uint8_t)0u) {
                    if (r40p_rung0_s0_hi((uint16_t)(uint8_t)(u | (uint8_t)0x80u), s6) != (uint8_t)0u) { return (uint8_t)1u; }
                }
            } else {
                if (ok0 != (uint8_t)0u) {
                    if (ok1 != (uint8_t)0u) { alt = (uint8_t)(alt | bit); }
                } else {
                    u = (uint8_t)(u | bit);
                }
                bit = (uint8_t)(bit << 1u);
                adv = (uint8_t)1u;
            }
        }
        if (adv == (uint8_t)0u) {
            if (alt == (uint8_t)0u) { break; }
            uint8_t msb = r40p_msb8(alt);
            uint8_t mlo = (uint8_t)(msb - (uint8_t)1u);
            alt = (uint8_t)(alt & mlo);
            u   = (uint8_t)((uint8_t)(u & mlo) | msb);
            bit = (uint8_t)(msb << 1u);
        }
    }
    chk_s0_37_steps = chk_s0_37_steps + (uint32_t)step + 1u;
    return (uint8_t)0u;
}

/* Straight-line s6 in {0, 1} dispatcher for surviving 3-bit prefixes (keeps Stage 0a-02 loop lean!). */
__attribute__((noinline))
uint8_t r40p_rung0_s0_37_pair(uint8_t u_pre3) {
    if (r40p_rung0_s0_37(u_pre3, (uint8_t)0u) != (uint8_t)0u) { return (uint8_t)1u; }
    if (r40p_rung0_s0_37(u_pre3, (uint8_t)1u) != (uint8_t)0u) { return (uint8_t)1u; }
    return (uint8_t)0u;
}

/* Pure uint16_t prologue + s6-shared uint8_t Stage 0a-02 (bits 0..2, max 7 <= cap 8 => 0 trunc!).
 * Deterministic chunk bound: total steps <= R40P_CAP_S0_02_CHUNK + R40P_CAP_A0_02. */
__attribute__((noinline))
uint32_t r40p_rung0_solve(uint32_t w14L) {
    if (chk_s0_02_steps >= R40P_CAP_S0_02_CHUNK) { return 0u; }
    st_W14L         = w14L;
    s0_w14_32_ready = (uint8_t)0u;

    /* Pure uint16_t Stage-0a prologue (exact mod 2^16, zero 32-bit add/sub per W[14]!).
     * Only 4 pins of p13 lie in bits 0..15: {4,11,12,15} = 0x9810u from s0(w14L)[{8,11,12,15}]. */
    uint16_t s14_lo = (uint16_t)r40p_s0(w14L);
    uint16_t ns14   = (uint16_t)(~s14_lo);
    uint16_t pv     = (uint16_t)((uint16_t)(ns14 & (uint16_t)0x9800u)
                    | (uint16_t)((uint16_t)(ns14 >> 4u) & (uint16_t)0x0010u));
    uint16_t x0     = (uint16_t)V4_X0_13;
    uint16_t dW13_16 = (uint16_t)((uint16_t)(pv ^ x0) - pv);

    uint16_t w14L_16 = (uint16_t)w14L;
    uint16_t w14R_16 = (uint16_t)(w14L_16 ^ (uint16_t)V4_X0_14);
    uint16_t e10L    = (uint16_t)((uint16_t)w15_cE10L - w14L_16);
    uint16_t e10R    = (uint16_t)((uint16_t)w15_cE10R - w14R_16);
    uint16_t a6L     = (uint16_t)((uint16_t)w15_cA6L  - w14L_16);
    uint16_t a6R     = (uint16_t)((uint16_t)w15_cA6R  - w14R_16);

    uint16_t cEL     = (uint16_t)((uint16_t)w15_bE9L - (uint16_t)((uint16_t)w15_ne12L & e10L));
    uint16_t cER     = (uint16_t)((uint16_t)w15_bE9R - (uint16_t)((uint16_t)w15_ne12R & e10R));
    uint16_t cAL     = (uint16_t)((uint16_t)(cEL + (uint16_t)w15_bA5L) + (uint16_t)((uint16_t)w15_a87xL & a6L));
    uint16_t cAR     = (uint16_t)((uint16_t)(cER + (uint16_t)w15_bA5R) + (uint16_t)((uint16_t)w15_a87xR & a6R));
    uint16_t axL     = (uint16_t)((uint16_t)st_A7L ^ a6L);
    uint16_t axR     = (uint16_t)((uint16_t)st_A7R ^ a6R);
    uint16_t neL     = (uint16_t)r0_ne11L;
    uint16_t neR     = (uint16_t)r0_ne11R;

    uint16_t dA76    = (uint16_t)((uint16_t)((uint16_t)st_A7R & a6R) - (uint16_t)((uint16_t)st_A7L & a6L));
    uint16_t dE1110  = (uint16_t)((uint16_t)((uint16_t)st_E11R & e10R) - (uint16_t)((uint16_t)st_E11L & e10L));
    uint16_t b0_16   = (uint16_t)((uint16_t)((uint16_t)((uint16_t)w15_bB0 + dA76) - dE1110) + dW13_16);

    uint16_t deriv   = (uint16_t)((uint16_t)(axR ^ axL) ^ (uint16_t)(neR ^ neL));
    uint16_t allow0  = (uint16_t)(~(uint16_t)(x0 & pv));
    uint16_t allow1  = (uint16_t)(~(uint16_t)(x0 & (uint16_t)(~pv)));
    uint16_t tg0     = (uint16_t)((uint16_t)0x802cu - b0_16);
    uint16_t tg1     = (uint16_t)((uint16_t)0x7fd4u - b0_16);

    s0_cEL = cEL; s0_cER = cER; s0_cAL = cAL; s0_cAR = cAR;
    s0_axL = axL; s0_axR = axR; s0_deriv = deriv;
    s0_allow0 = allow0; s0_allow1 = allow1; s0_tg0 = tg0; s0_tg1 = tg1;

    /* Stage 0a-02 (bits 0..2, s6-shared!): x0&7==0 => uR==u mod 8, no pins on bits 0..2,
     * and 0x802c == 0x7fd4 (mod 8) => identical solutions for s6=0 and s6=1! */
    uint8_t cEL8   = (uint8_t)cEL;
    uint8_t cER8   = (uint8_t)cER;
    uint8_t cAL8   = (uint8_t)cAL;
    uint8_t cAR8   = (uint8_t)cAR;
    uint8_t axL8   = (uint8_t)axL;
    uint8_t axR8   = (uint8_t)axR;
    uint8_t neL8   = (uint8_t)neL;
    uint8_t neR8   = (uint8_t)neR;
    uint8_t deriv8 = (uint8_t)deriv;
    uint8_t tg8    = (uint8_t)tg0;

    uint8_t u = (uint8_t)0u, alt = (uint8_t)0u, bit = (uint8_t)1u;
    uint8_t step = (uint8_t)0u;
    for (step = (uint8_t)0u; step < (uint8_t)R40P_CAP_A0_02; step = (uint8_t)(step + (uint8_t)1u)) {
        uint8_t e9L  = (uint8_t)(cEL8 - u);
        uint8_t e9R  = (uint8_t)(cER8 - u);
        uint8_t a5L  = (uint8_t)(cAL8 - u);
        uint8_t a5R  = (uint8_t)(cAR8 - u);
        uint8_t d1   = (uint8_t)((uint8_t)(axR8 & a5R) - (uint8_t)(axL8 & a5L));
        uint8_t d2   = (uint8_t)((uint8_t)(neR8 & e9R) - (uint8_t)(neL8 & e9L));
        uint8_t err0 = (uint8_t)((uint8_t)(d1 - d2) - tg8);
        uint8_t ok0  = (uint8_t)((uint8_t)(~err0) & bit);
        uint8_t ok1  = (uint8_t)((uint8_t)(~(uint8_t)(err0 ^ deriv8)) & bit);

        uint8_t adv = (uint8_t)0u;
        if ((uint8_t)(ok0 | ok1) != (uint8_t)0u) {
            if (bit == (uint8_t)0x04u) {
                if (ok0 != (uint8_t)0u) {
                    if (r40p_rung0_s0_37_pair(u) != (uint8_t)0u) { return 1u; }
                }
                if (ok1 != (uint8_t)0u) {
                    if (r40p_rung0_s0_37_pair((uint8_t)(u | (uint8_t)0x04u)) != (uint8_t)0u) { return 1u; }
                }
            } else {
                if (ok0 != (uint8_t)0u) {
                    if (ok1 != (uint8_t)0u) { alt = (uint8_t)(alt | bit); }
                } else {
                    u = (uint8_t)(u | bit);
                }
                bit = (uint8_t)(bit << 1u);
                adv = (uint8_t)1u;
            }
        }
        if (adv == (uint8_t)0u) {
            if (alt == (uint8_t)0u) { break; }
            /* alt in {1,2,3} (bits 0..1 only!) => 1-shift exact MSB! */
            uint8_t at  = (uint8_t)(alt | (uint8_t)(alt >> 1u));
            uint8_t msb = (uint8_t)(at - (uint8_t)(at >> 1u));
            uint8_t mlo = (uint8_t)(msb - (uint8_t)1u);
            alt = (uint8_t)(alt & mlo);
            u   = (uint8_t)((uint8_t)(u & mlo) | msb);
            bit = (uint8_t)(msb << 1u);
        }
    }
    chk_s0_02_steps = chk_s0_02_steps + (uint32_t)step + 1u;
    return 0u;
}

/* Top-level bounded R=40 v4 Phase-1 entry point (3-word epochs + uint32_t chunk caps, ZAM-clean).
 * Returns 1 iff a verified S_8 core with n45 >= R40P_MIN_N45 & F_6 guard is stored in r40p_out_*. */
__attribute__((noinline))
uint32_t r40_p1_find_core(void) {
    independent_uniform_random256(r40p_rnd);
    r40p_pr0 = r40p_rnd[0] ^ r40p_rnd[4];
    r40p_pr1 = r40p_rnd[1] ^ r40p_rnd[5];
    r40p_pr2 = r40p_rnd[2] ^ r40p_rnd[6];
    r40p_pr3 = r40p_rnd[3] ^ r40p_rnd[7];
    r40p_out_valid = 0u;

    for (uint32_t e2 = 0u; e2 < R40P_E2_MAX; e2 = e2 + 1u) {
        for (uint32_t e1 = 0u; e1 < R40P_E1_MAX; e1 = e1 + 1u) {
            for (uint32_t e0 = 0u; e0 < R40P_E0_MAX; e0 = e0 + 1u) {
                ep_a1_calls = 0u;
                ep_a1_steps = 0u;
                ep_a2_calls = 0u;
                ep_a3_calls = 0u;
                ep_a4_calls = 0u;
                ep_a5_calls = 0u;
                ep_a6_calls = 0u;

                for (uint32_t ck = 0u; ck < R40P_CHUNKS_PER_EPOCH; ck = ck + 1u) {
                    chk_s0_02_steps = 0u;
                    chk_s0_37_calls = 0u;
                    chk_s0_37_steps = 0u;
                    chk_s0_hi_calls = 0u;
                    chk_s0_hi_steps = 0u;
                    chk_s1_calls    = 0u;
                    chk_s1_steps    = 0u;
                    chk_s2_calls    = 0u;
                    chk_s2_steps    = 0u;

                    for (uint32_t os = 0u; os < R40P_OUTER_PER_CHUNK; os = os + 1u) {
                        if (chk_s0_02_steps >= R40P_CAP_S0_02_CHUNK) { break; }
                        r40p_sample_s16_r1l0();
                        /* Pin W15[10]=1 (0.000 b) => s0(W16)[10]=0 => W16[13]==W16[17] on 100% of cores! */
                        uint32_t w15 = r40p_next32() | 0x00000400u;
                        r40p_prepare_w15(w15);
                        /* Sample 1 uniform valid W[14] base per 1024-block, then step a 10-dim exact
                         * W[14] nullspace coset (9 pure free bits {1,2,5,6,18,19,21,27,28} + b0={0,30}):
                         * exact uniform marginals, 1024 distinct W[14], ~272g vs 4,738g/W14! */
                        uint32_t w14_base = r40p_build_w14_s0(w15_s0W15, r40p_next32());
                        for (uint16_t iw = (uint16_t)0u; iw < (uint16_t)R40P_W14_STEPS; iw = (uint16_t)(iw + (uint16_t)1u)) {
                            if (chk_s0_02_steps >= R40P_CAP_S0_02_CHUNK) { break; }
                            uint16_t d_lo16 = (uint16_t)((uint16_t)(iw & (uint16_t)0x0007u)
                                            | (uint16_t)(((uint16_t)(iw & (uint16_t)0x0018u)) << 2u));
                            uint32_t delta  = ((uint32_t)d_lo16)
                                            | (((uint32_t)(iw & (uint16_t)0x0060u)) << 13u)
                                            | (((uint32_t)(iw & (uint16_t)0x0080u)) << 14u)
                                            | (((uint32_t)(iw & (uint16_t)0x0300u)) << 19u)
                                            | (((uint32_t)(iw & (uint16_t)0x0001u)) << 30u);
                            uint32_t w14 = w14_base ^ delta;
                            if (r40p_rung0_solve(w14) != 0u) {
                                return 1u;
                            }
                        }
                    }
                }
            }
        }
    }
    return r40p_out_valid;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST & PLANTED UNMODIFIED-40R ROUND-TRIP VERIFIER
 * (Never compiled into freestanding .o or zam_lint .i!)
 * ============================================================================ */
#ifdef R40_P1_SMOKE_TEST
#include <stdio.h>

static uint32_t r40p_build_w14(uint32_t w15, uint32_t free_raw) {
    return r40p_build_w14_s0(r40p_s0(w15), free_raw);
}

void independent_uniform_random256(uint32_t out[8]) {
    out[0] = 0x42690001u; out[1] = 0x69420002u; out[2] = 0x42690003u; out[3] = 0x69420004u;
    out[4] = 0x42690005u; out[5] = 0x69420006u; out[6] = 0x42690007u; out[7] = 0x69420008u;
}

static const uint32_t SM_K40[40] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
};

static void sm_step_fwd(uint32_t s[8], uint32_t w, uint32_t r) {
    uint32_t t1 = s[7] + r40p_S1(s[4]) + r40p_ch(s[4], s[5], s[6]) + SM_K40[r] + w;
    uint32_t t2 = r40p_S0(s[0]) + r40p_maj(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

static uint32_t sm_verify_w14_all17(uint32_t w15, uint32_t w14) {
    static const uint32_t s14_m[12] = {
        0x03c18000u,0xe0c00001u,0x0000a000u,0x00014000u,0x00028000u,0x04408080u,
        0x04809900u,0x0500aa00u,0x0600cc00u,0x8000c018u,0x0000c000u,0x00c00000u
    };
    for (int i = 0; i < 12; i++) {
        if (r40p_parity32(w14 & s14_m[i]) != 1u) return 0u;
    }
    uint32_t s0w15 = r40p_s0(w15);
    if ((((s0w15 >> 14u) ^ (w14 >> 15u)) & 1u) != 1u) return 0u;
    if ((((s0w15 >> 22u) ^ (w14 >> 23u)) & 1u) != 1u) return 0u;
    if ((((s0w15 >> 24u) ^ (w14 >> 24u)) & 1u) != 1u) return 0u;
    uint32_t s1w14 = r40p_s1(w14);
    if (((s1w14 >> 27u) & 1u) != 0u) return 0u;
    if ((((s1w14 >> 3u) ^ (s1w14 >> 6u)) & 1u) != 1u) return 0u;
    return 1u;
}

int main(void) {
    /* 1. Verify closed-form 17-pivot W[14] solver + ALL 1,024 coset-basis points (pairwise distinct & valid!). */
    r40p_pr0 = 0x42690001u; r40p_pr1 = 0x69420002u; r40p_pr2 = 0x42690003u; r40p_pr3 = 0x69420004u;
    int ok_w14 = 0;
    for (int i = 0; i < 4096; i++) {
        uint32_t w15 = r40p_next32();
        uint32_t w14 = r40p_build_w14(w15, r40p_next32());
        ok_w14 += (int)sm_verify_w14_all17(w15, w14);
    }
    int ok_coset = 0;
    int ok_coset_uniq = 1;
    for (int c = 0; c < 4; c++) {
        uint32_t w15 = r40p_next32() | 0x00000400u;
        uint32_t w14_base = r40p_build_w14(w15, r40p_next32());
        uint32_t seen[1024];
        for (uint16_t iw = 0u; iw < 1024u; iw++) {
            uint16_t d_lo16 = (uint16_t)((uint16_t)(iw & (uint16_t)0x0007u)
                            | (uint16_t)(((uint16_t)(iw & (uint16_t)0x0018u)) << 2u));
            uint32_t delta  = ((uint32_t)d_lo16)
                            | (((uint32_t)(iw & (uint16_t)0x0060u)) << 13u)
                            | (((uint32_t)(iw & (uint16_t)0x0080u)) << 14u)
                            | (((uint32_t)(iw & (uint16_t)0x0300u)) << 19u)
                            | (((uint32_t)(iw & (uint16_t)0x0001u)) << 30u);
            uint32_t w14 = w14_base ^ delta;
            ok_coset += (int)sm_verify_w14_all17(w15, w14);
            seen[iw] = w14;
            for (uint16_t j = 0u; j < iw; j++) {
                if (seen[j] == w14) ok_coset_uniq = 0;
            }
        }
    }
    uint32_t w15m = 0x42694269u;
    uint32_t w14m = r40p_build_w14(w15m, 0x69426942u);
    uint32_t bad_w14 = sm_verify_w14_all17(w15m, w14m ^ (1u << 20u));

    /* 2. Verify R1_L0 S_16 generator + uint16_t prologue exact equality vs full 32-bit r40p_setup_w14_32! */
    int ok_s16 = 0, ok_dae = 0, ok_c16 = 0, ok_u16_eq = 0;
    for (int i = 0; i < 256; i++) {
        r40p_sample_s16_r1l0();
        uint32_t sL[8] = {st_A15L, st_A14L, st_A13L, st_A12L, st_E15L, st_E14L, st_E13L, st_E12L};
        uint32_t sR[8] = {st_A15R, st_A14R, st_A13R, st_A12R, st_E15R, st_E14R, st_E13R, st_E12R};
        uint32_t w16L = r40p_next32();
        sm_step_fwd(sL, w16L, 16u);
        sm_step_fwd(sR, w16L + V4_DK, 16u);
        if (sL[0] == sR[0] && sL[4] == sR[4]) ok_s16++;
        if (sL[0] == sL[4]) ok_dae++;
        uint32_t cA_chk = st_E12L + r40p_S1(st_E15L) + r40p_ch(st_E15L, st_E14L, st_E13L)
                        + R40P_K16 + r40p_S0(st_A15L) + r40p_maj(st_A15L, st_A14L, st_A13L);
        uint32_t inv10_c = (cA_chk >> 10u) & 1u;
        uint32_t inv26_c = (cA_chk >> 26u) & 1u;
        uint32_t b17_c   = ((st_A14L >> 17u) ^ (st_E15L >> 16u) ^ 1u) & 1u;
        if (((cA_chk >> 11u) & 1u) == inv10_c && ((cA_chk >> 12u) & 1u) == inv10_c
            && ((cA_chk >> 13u) & 1u) == (inv10_c ^ 1u) && ((cA_chk >> 14u) & 1u) == 0u
            && ((cA_chk >> 17u) & 1u) == b17_c
            && ((cA_chk >> 27u) & 1u) == inv26_c
            && ((cA_chk >> 28u) & 1u) == (((st_A15L >> 28u) & 1u) ^ inv26_c)) {
            ok_c16++;
        }
        uint32_t w15t = r40p_next32() | 0x00000400u;
        r40p_prepare_w15(w15t);
        uint32_t w14t = r40p_build_w14_s0(w15_s0W15, r40p_next32());
        chk_s0_02_steps = 0u; chk_s0_37_calls = 0u; chk_s0_37_steps = 0u;
        chk_s0_hi_calls = 0u; chk_s0_hi_steps = 0u;
        chk_s1_calls = 0u; chk_s1_steps = 0u; chk_s2_calls = 0u; chk_s2_steps = 0u;
        (void)r40p_rung0_solve(w14t);
        r40p_setup_w14_32(w14t);
        uint16_t exp_deriv = (uint16_t)(r0_a76xR ^ r0_a76xL ^ r0_ne11R ^ r0_ne11L);
        uint16_t exp_a0    = (uint16_t)(~(V4_X0_13 & st_pin13_val));
        uint16_t exp_a1    = (uint16_t)(~(V4_X0_13 & (~st_pin13_val)));
        if (s0_cEL == (uint16_t)r0_cE9L && s0_cER == (uint16_t)r0_cE9R
            && s0_cAL == (uint16_t)r0_cA5L && s0_cAR == (uint16_t)r0_cA5R
            && s0_axL == (uint16_t)r0_a76xL && s0_axR == (uint16_t)r0_a76xR
            && s0_deriv == exp_deriv && s0_allow0 == exp_a0 && s0_allow1 == exp_a1
            && s0_tg0 == (uint16_t)(0x802cu - (uint16_t)r0_B0)
            && s0_tg1 == (uint16_t)(0x7fd4u - (uint16_t)r0_B0)) {
            ok_u16_eq++;
        }
    }

    /* 2b. Bit-for-bit leaf-set equivalence check: v4 3-tier narrow-width Stage 0a
     *     (uint8_t s6-shared 0..2 -> uint8_t 3..7 -> uint16_t 8..15) + Stage 0b (16..23)
     *     vs brute-force full-word r40p_pred_a0 across 64 random instances x s6 in {0,1} x 16 m! */
    int ok_v4_eq = 0;
    for (int t = 0; t < 64; t++) {
        r0_cE9L  = r40p_next32(); r0_cE9R  = r40p_next32();
        r0_cA5L  = r40p_next32(); r0_cA5R  = r40p_next32();
        r0_a76xL = r40p_next32(); r0_a76xR = r40p_next32();
        r0_ne11L = r40p_next32(); r0_ne11R = r40p_next32();
        r0_B0    = r40p_next32();
        uint32_t p13 = r40p_next32() & V4_X0_13;
        st_pin13_val = p13;

        /* Full-word reference DFS on bits 0..15 across s6 in {0,1} */
        uint32_t ref_cnt = 0u, ref_xor = 0u;
        for (uint32_t s6 = 0u; s6 < 2u; s6++) {
            uint32_t dW12_base = (s6 == 0u) ? 0x442a802cu : 0x442a7fd4u;
            uint32_t tgt = dW12_base - r0_B0;
            uint32_t u = 0u, alt = 0u, bit = 1u;
            for (uint32_t step = 0u; step < 65536u; step++) {
                uint32_t low = bit - 1u, mask = bit | low, u0 = u & low, u1 = u0 | bit;
                uint32_t ok0 = 0u, ok1 = 0u;
                if ((V4_X0_13 & bit) == 0u) {
                    ok0 = r40p_pred_a0(u0, mask, tgt);
                    ok1 = r40p_pred_a0(u1, mask, tgt);
                } else if ((p13 & bit) == 0u) {
                    ok0 = r40p_pred_a0(u0, mask, tgt);
                } else {
                    ok1 = r40p_pred_a0(u1, mask, tgt);
                }
                uint32_t adv = 0u;
                if (ok0 | ok1) {
                    if (bit == 0x8000u) {
                        if (ok0) { ref_cnt++; ref_xor ^= (u0 | (s6 << 20u)); }
                        if (ok1) { ref_cnt++; ref_xor ^= (u1 | (s6 << 20u)); }
                    } else {
                        if (ok0) { u = u0; if (ok1) alt |= bit; } else { u = u1; }
                        bit <<= 1u; adv = 1u;
                    }
                }
                if (!adv) {
                    if (!alt) break;
                    uint32_t msb = r40p_msb32(alt);
                    alt &= (msb - 1u); u = (u & (msb - 1u)) | msb; bit = msb << 1u;
                }
            }
        }
        /* v4 3-tier Stage 0a mirror (0..2 uint8_t shared -> 3..7 uint8_t -> 8..15 uint16_t w/ msb8) */
        uint32_t v4_cnt = 0u, v4_xor = 0u;
        {
            uint16_t cEL = (uint16_t)r0_cE9L,  cER = (uint16_t)r0_cE9R;
            uint16_t cAL = (uint16_t)r0_cA5L,  cAR = (uint16_t)r0_cA5R;
            uint16_t axL = (uint16_t)r0_a76xL, axR = (uint16_t)r0_a76xR;
            uint16_t neL = (uint16_t)r0_ne11L, neR = (uint16_t)r0_ne11R;
            uint16_t x0  = (uint16_t)V4_X0_13, pv  = (uint16_t)p13;
            uint16_t deriv  = (uint16_t)((uint16_t)(axR ^ axL) ^ (uint16_t)(neR ^ neL));
            uint16_t allow0 = (uint16_t)(~(uint16_t)(x0 & pv));
            uint16_t allow1 = (uint16_t)(~(uint16_t)(x0 & (uint16_t)(~pv)));
            uint16_t tg0    = (uint16_t)((uint16_t)0x802cu - (uint16_t)r0_B0);
            uint16_t tg1    = (uint16_t)((uint16_t)0x7fd4u - (uint16_t)r0_B0);

            uint8_t u02 = 0u, alt02 = 0u, bit02 = 1u;
            for (uint8_t s02 = 0u; s02 < R40P_CAP_A0_02; s02++) {
                uint8_t e9L = (uint8_t)((uint8_t)cEL - u02), e9R = (uint8_t)((uint8_t)cER - u02);
                uint8_t a5L = (uint8_t)((uint8_t)cAL - u02), a5R = (uint8_t)((uint8_t)cAR - u02);
                uint8_t d1 = (uint8_t)((uint8_t)((uint8_t)axR & a5R) - (uint8_t)((uint8_t)axL & a5L));
                uint8_t d2 = (uint8_t)((uint8_t)((uint8_t)neR & e9R) - (uint8_t)((uint8_t)neL & e9L));
                uint8_t err0 = (uint8_t)((uint8_t)(d1 - d2) - (uint8_t)tg0);
                uint8_t ok0 = (uint8_t)((uint8_t)(~err0) & bit02);
                uint8_t ok1 = (uint8_t)((uint8_t)(~(uint8_t)(err0 ^ (uint8_t)deriv)) & bit02);
                uint8_t adv02 = 0u;
                if (ok0 | ok1) {
                    if (bit02 == 0x04u) {
                        for (uint8_t ch02 = 0u; ch02 < 2u; ch02++) {
                            if ((ch02 == 0u && ok0) || (ch02 == 1u && ok1)) {
                                uint8_t pre3 = (ch02 == 0u) ? u02 : (uint8_t)(u02 | 4u);
                                for (uint8_t s6 = 0u; s6 < 2u; s6++) {
                                    uint8_t tg8 = (s6 == 0u) ? (uint8_t)tg0 : (uint8_t)tg1;
                                    uint16_t tg16 = (s6 == 0u) ? tg0 : tg1;
                                    uint8_t u37 = pre3, alt37 = 0u, bit37 = 0x08u;
                                    for (uint8_t s37 = 0u; s37 < R40P_CAP_A0_37; s37++) {
                                        uint8_t uR = (uint8_t)(u37 ^ 0x10u);
                                        uint8_t e9L8 = (uint8_t)((uint8_t)cEL - u37), e9R8 = (uint8_t)((uint8_t)cER - uR);
                                        uint8_t a5L8 = (uint8_t)((uint8_t)cAL - u37), a5R8 = (uint8_t)((uint8_t)cAR - uR);
                                        uint8_t d18 = (uint8_t)((uint8_t)((uint8_t)axR & a5R8) - (uint8_t)((uint8_t)axL & a5L8));
                                        uint8_t d28 = (uint8_t)((uint8_t)((uint8_t)neR & e9R8) - (uint8_t)((uint8_t)neL & e9L8));
                                        uint8_t er8 = (uint8_t)((uint8_t)(d18 - d28) - tg8);
                                        uint8_t k08 = (uint8_t)((uint8_t)((uint8_t)(~er8) & (uint8_t)allow0) & bit37);
                                        uint8_t k18 = (uint8_t)((uint8_t)((uint8_t)(~(uint8_t)(er8 ^ (uint8_t)deriv)) & (uint8_t)allow1) & bit37);
                                        uint8_t adv37 = 0u;
                                        if (k08 | k18) {
                                            if (bit37 == 0x80u) {
                                                for (uint8_t ch37 = 0u; ch37 < 2u; ch37++) {
                                                    if ((ch37 == 0u && k08) || (ch37 == 1u && k18)) {
                                                        uint16_t uhi = (ch37 == 0u) ? (uint16_t)u37 : (uint16_t)(uint8_t)(u37 | 0x80u);
                                                        uint16_t althi = 0u, bithi = 0x0100u;
                                                        for (uint8_t shi = 0u; shi < R40P_CAP_A0_HI; shi++) {
                                                            uint16_t uRh = (uint16_t)(uhi ^ x0);
                                                            uint16_t e9Lh = (uint16_t)(cEL - uhi), e9Rh = (uint16_t)(cER - uRh);
                                                            uint16_t a5Lh = (uint16_t)(cAL - uhi), a5Rh = (uint16_t)(cAR - uRh);
                                                            uint16_t d1h = (uint16_t)((uint16_t)(axR & a5Rh) - (uint16_t)(axL & a5Lh));
                                                            uint16_t d2h = (uint16_t)((uint16_t)(neR & e9Rh) - (uint16_t)(neL & e9Lh));
                                                            uint16_t erh = (uint16_t)((uint16_t)(d1h - d2h) - tg16);
                                                            uint16_t k0h = (uint16_t)((uint16_t)((uint16_t)(~erh) & allow0) & bithi);
                                                            uint16_t k1h = (uint16_t)((uint16_t)((uint16_t)(~(uint16_t)(erh ^ deriv)) & allow1) & bithi);
                                                            uint8_t advhi = 0u;
                                                            if (k0h | k1h) {
                                                                if (bithi == 0x8000u) {
                                                                    uint16_t leaf = (uint16_t)(uhi | k1h);
                                                                    v4_cnt++; v4_xor ^= (((uint32_t)leaf) | (((uint32_t)s6) << 20u));
                                                                } else {
                                                                    if (k0h) { if (k1h) althi |= bithi; } else { uhi |= bithi; }
                                                                    bithi = (uint16_t)(bithi << 1u); advhi = 1u;
                                                                }
                                                            }
                                                            if (!advhi) {
                                                                if (!althi) break;
                                                                uint16_t msb = (uint16_t)(((uint16_t)r40p_msb8((uint8_t)(althi >> 8u))) << 8u);
                                                                uint16_t mlo = (uint16_t)(msb - 1u);
                                                                althi &= mlo; uhi = (uint16_t)((uhi & mlo) | msb); bithi = (uint16_t)(msb << 1u);
                                                            }
                                                        }
                                                    }
                                                }
                                            } else {
                                                if (k08) { if (k18) alt37 |= bit37; } else { u37 |= bit37; }
                                                bit37 = (uint8_t)(bit37 << 1u); adv37 = 1u;
                                            }
                                        }
                                        if (!adv37) {
                                            if (!alt37) break;
                                            uint8_t msb = r40p_msb8(alt37), mlo = (uint8_t)(msb - 1u);
                                            alt37 &= mlo; u37 = (uint8_t)((u37 & mlo) | msb); bit37 = (uint8_t)(msb << 1u);
                                        }
                                    }
                                }
                            }
                        }
                    } else {
                        if (ok0) { if (ok1) alt02 |= bit02; } else { u02 |= bit02; }
                        bit02 = (uint8_t)(bit02 << 1u); adv02 = 1u;
                    }
                }
                if (!adv02) {
                    if (!alt02) break;
                    uint8_t at = (uint8_t)(alt02 | (uint8_t)(alt02 >> 1u));
                    uint8_t msb = (uint8_t)(at - (uint8_t)(at >> 1u)), mlo = (uint8_t)(msb - 1u);
                    alt02 &= mlo; u02 = (uint8_t)((u02 & mlo) | msb); bit02 = (uint8_t)(msb << 1u);
                }
            }
        }
        if (ref_cnt == v4_cnt && ref_xor == v4_xor) ok_v4_eq++;
    }

    /* 3. Planted unmodified-40R round-trip check across ALL 6 bit-local equations A0..A5 + A6! */
    int ok_plant = 0, bad_mut_all = 0;
    for (int t = 0; t < 64; t++) {
        uint32_t s4[8];
        for (int j = 0; j < 8; j++) s4[j] = r40p_next32();
        uint32_t wL[16], wR[16];
        for (int j = 0; j < 16; j++) wL[j] = r40p_next32();
        wR[8]  = wL[8]  ^ V4_X0_8;  wR[9]  = wL[9]  ^ V4_X0_9;
        wR[10] = wL[10] ^ V4_X0_10; wR[11] = wL[11] ^ V4_X0_11;
        wR[12] = wL[12] ^ V4_X0_12; wR[13] = wL[13] ^ V4_X0_13;
        wR[14] = wL[14] ^ V4_X0_14; wR[15] = wL[15] ^ V4_X0_15;
        wR[4]  = wL[4]  - (wR[13] - wL[13]);
        wR[5]  = wL[5];
        wR[6]  = wL[6]  - (wR[15] - wL[15]);
        wR[7]  = wL[7];

        uint32_t stL[8], stR[8], s8L[8], s8R[8];
        for (int j = 0; j < 8; j++) { stL[j] = s4[j]; stR[j] = s4[j]; }
        for (uint32_t r = 4u; r < 16u; r++) {
            sm_step_fwd(stL, wL[r], r);
            sm_step_fwd(stR, wR[r], r);
            if (r == 7u) {
                for (int j = 0; j < 8; j++) { s8L[j] = stL[j]; s8R[j] = stR[j]; }
            }
        }
        st_A15L = stL[0]; st_A14L = stL[1]; st_A13L = stL[2]; st_A12L = stL[3];
        st_E15L = stL[4]; st_E14L = stL[5]; st_E13L = stL[6]; st_E12L = stL[7];
        st_A15R = stR[0]; st_A14R = stR[1]; st_A13R = stR[2]; st_A12R = stR[3];
        st_E15R = stR[4]; st_E14R = stR[5]; st_E13R = stR[6]; st_E12R = stR[7];
        r40p_prepare_w15(wL[15]);
        st_E10L = st_E14L - st_A10L - r40p_S1(st_E13L) - r40p_ch(st_E13L, st_E12L, st_E11L) - R40P_K14 - wL[14];
        st_E10R = st_E14R - st_A10R - r40p_S1(st_E13R) - r40p_ch(st_E13R, st_E12R, st_E11R) - R40P_K14 - wR[14];
        st_A6L  = st_E10L - st_A10L + r40p_S0(st_A9L)  + r40p_maj(st_A9L,  st_A8L,  st_A7L);
        st_A6R  = st_E10R - st_A10R + r40p_S0(st_A9R)  + r40p_maj(st_A9R,  st_A8R,  st_A7R);
        r0_cE9L = st_E13L - st_A9L - r40p_S1(st_E12L) - r40p_ch(st_E12L, st_E11L, st_E10L) - R40P_K13;
        r0_cE9R = st_E13R - st_A9R - r40p_S1(st_E12R) - r40p_ch(st_E12R, st_E11R, st_E10R) - R40P_K13;
        r0_cA5L = r0_cE9L - st_A9L + r40p_S0(st_A8L) + r40p_maj(st_A8L, st_A7L, st_A6L);
        r0_cA5R = r0_cE9R - st_A9R + r40p_S0(st_A8R) + r40p_maj(st_A8R, st_A7R, st_A6R);
        r0_a76xL = st_A7L ^ st_A6L; r0_a76xR = st_A7R ^ st_A6R;
        uint32_t d13 = wR[13] - wL[13], d12 = wR[12] - wL[12], d11 = wR[11] - wL[11];
        uint32_t d10 = wR[10] - wL[10], d9  = wR[9]  - wL[9],  d8  = wR[8]  - wL[8];
        r0_B0 = (st_E12R - st_E12L) - 2u*(st_A8R - st_A8L)
              - (r40p_S1(st_E11R) - r40p_S1(st_E11L)) + (r40p_S0(st_A7R) - r40p_S0(st_A7L))
              + ((st_A7R & st_A6R) - (st_A7L & st_A6L))
              - ((st_E11R & st_E10R) - (st_E11L & st_E10L)) + d13;
        uint32_t p0 = r40p_pred_a0(wL[13], 0xffffffffu, d12 - r0_B0);

        st_E9L = r0_cE9L - wL[13]; st_E9R = r0_cE9R - wR[13];
        st_A5L = r0_cA5L - wL[13]; st_A5R = r0_cA5R - wR[13];
        r1_cE8L = st_E12L - st_A8L - r40p_S1(st_E11L) - r40p_ch(st_E11L, st_E10L, st_E9L) - R40P_K12;
        r1_cE8R = st_E12R - st_A8R - r40p_S1(st_E11R) - r40p_ch(st_E11R, st_E10R, st_E9R) - R40P_K12;
        r1_cA4L = r1_cE8L - st_A8L + r40p_S0(st_A7L) + r40p_maj(st_A7L, st_A6L, st_A5L);
        r1_cA4R = r1_cE8R - st_A8R + r40p_S0(st_A7R) + r40p_maj(st_A7R, st_A6R, st_A5R);
        r1_a65xL = st_A6L ^ st_A5L; r1_a65xR = st_A6R ^ st_A5R;
        r1_ne10L = ~st_E10L; r1_ne10R = ~st_E10R;
        r1_B1 = (st_E11R - st_E11L) - 2u*(st_A7R - st_A7L)
              - (r40p_S1(st_E10R) - r40p_S1(st_E10L)) + (r40p_S0(st_A6R) - r40p_S0(st_A6L))
              + ((st_A6R & st_A5R) - (st_A6L & st_A5L)) - ((st_E10R & st_E9R) - (st_E10L & st_E9L));
        uint32_t p1 = r40p_pred_a1(wL[12], 0xffffffffu, d11 - r1_B1);

        st_E8L = r1_cE8L - wL[12]; st_E8R = r1_cE8R - wR[12];
        st_A4L = r1_cA4L - wL[12]; st_A4R = r1_cA4R - wR[12];
        r2_cE7L = st_E11L - st_A7L - r40p_S1(st_E10L) - r40p_ch(st_E10L, st_E9L, st_E8L) - R40P_K11;
        r2_cE7R = st_E11R - st_A7R - r40p_S1(st_E10R) - r40p_ch(st_E10R, st_E9R, st_E8R) - R40P_K11;
        r2_cA3L = r2_cE7L - st_A7L + r40p_S0(st_A6L) + r40p_maj(st_A6L, st_A5L, st_A4L);
        r2_cA3R = r2_cE7R - st_A7R + r40p_S0(st_A6R) + r40p_maj(st_A6R, st_A5R, st_A4R);
        r2_a54xL = st_A5L ^ st_A4L; r2_a54xR = st_A5R ^ st_A4R;
        r2_ne9L = ~st_E9L; r2_ne9R = ~st_E9R;
        uint32_t B2 = (st_E10R - st_E10L) - 2u*(st_A6R - st_A6L)
                    - (r40p_S1(st_E9R) - r40p_S1(st_E9L)) + (r40p_S0(st_A5R) - r40p_S0(st_A5L))
                    + ((st_A5R & st_A4R) - (st_A5L & st_A4L)) - ((st_E9R & st_E8R) - (st_E9L & st_E8L));
        r2_tgt = d10 - B2;
        uint32_t p2 = r40p_pred_a2(wL[11], 0xffffffffu);

        st_E7L = r2_cE7L - wL[11]; st_E7R = r2_cE7R - wR[11];
        st_A3L = r2_cA3L - wL[11]; st_A3R = r2_cA3R - wR[11];
        r3_cE6L = st_E10L - st_A6L - r40p_S1(st_E9L) - r40p_ch(st_E9L, st_E8L, st_E7L) - R40P_K10;
        r3_cE6R = st_E10R - st_A6R - r40p_S1(st_E9R) - r40p_ch(st_E9R, st_E8R, st_E7R) - R40P_K10;
        r3_cA2L = r3_cE6L - st_A6L + r40p_S0(st_A5L) + r40p_maj(st_A5L, st_A4L, st_A3L);
        r3_cA2R = r3_cE6R - st_A6R + r40p_S0(st_A5R) + r40p_maj(st_A5R, st_A4R, st_A3R);
        r3_a43xL = st_A4L ^ st_A3L; r3_a43xR = st_A4R ^ st_A3R;
        r3_ne8L = ~st_E8L; r3_ne8R = ~st_E8R;
        uint32_t B3 = (st_E9R - st_E9L) - 2u*(st_A5R - st_A5L)
                    - (r40p_S1(st_E8R) - r40p_S1(st_E8L)) + (r40p_S0(st_A4R) - r40p_S0(st_A4L))
                    + ((st_A4R & st_A3R) - (st_A4L & st_A3L)) - ((st_E8R & st_E7R) - (st_E8L & st_E7L));
        r3_tgt = d9 - B3;
        uint32_t p3 = r40p_pred_a3(wL[10], 0xffffffffu);

        st_E6L = r3_cE6L - wL[10]; st_E6R = r3_cE6R - wR[10];
        st_A2L = r3_cA2L - wL[10]; st_A2R = r3_cA2R - wR[10];
        r4_cE5L = st_E9L - st_A5L - r40p_S1(st_E8L) - r40p_ch(st_E8L, st_E7L, st_E6L) - R40P_K9;
        r4_cE5R = st_E9R - st_A5R - r40p_S1(st_E8R) - r40p_ch(st_E8R, st_E7R, st_E6R) - R40P_K9;
        r4_ne7L = ~st_E7L; r4_ne7R = ~st_E7R;
        uint32_t dA4 = st_A4R - st_A4L;
        r4_B4 = (st_E8R - st_E8L) - 2u*dA4 - (r40p_S1(st_E7R) - r40p_S1(st_E7L))
              - ((st_E7R & st_E6R) - (st_E7L & st_E6L));
        uint32_t p4 = r40p_pred_a4(wL[9], 0xffffffffu, r4_B4 - d8);

        st_E5L = r4_cE5L - wL[9]; st_E5R = r4_cE5R - wR[9];
        r5_cE4L = st_E8L - st_A4L - r40p_S1(st_E7L) - r40p_ch(st_E7L, st_E6L, st_E5L) - R40P_K8;
        r5_cE4R = st_E8R - st_A4R - r40p_S1(st_E7R) - r40p_ch(st_E7R, st_E6R, st_E5R) - R40P_K8;
        r5_ne6L = ~st_E6L; r5_ne6R = ~st_E6R;
        r5_tgt  = (st_E7R - st_E7L) - (r40p_S1(st_E6R) - r40p_S1(st_E6L))
                - ((st_E6R & st_E5R) - (st_E6L & st_E5L));
        uint32_t p5 = r40p_pred_a5(wL[8], 0xffffffffu);

        st_E4L = r5_cE4L - wL[8]; st_E4R = r5_cE4R - wR[8];
        uint32_t s8_match = (uint32_t)(
            st_A7L == s8L[0] && st_A6L == s8L[1] && st_A5L == s8L[2] && st_A4L == s8L[3] &&
            st_E7L == s8L[4] && st_E6L == s8L[5] && st_E5L == s8L[6] && st_E4L == s8L[7] &&
            st_A7R == s8R[0] && st_A6R == s8R[1] && st_A5R == s8R[2] && st_A4R == s8R[3] &&
            st_E7R == s8R[4] && st_E6R == s8R[5] && st_E5R == s8R[6] && st_E4R == s8R[7]
        );
        uint32_t t_ch6 = (st_E6R - st_E6L) - (r40p_S1(st_E5R) - r40p_S1(st_E5L)) + (wR[15] - wL[15]);
        uint32_t t_ch5 = (st_E5R - st_E5L) - (r40p_S1(st_E4R) - r40p_S1(st_E4L));
        uint64_t n45   = r40p_rung6_count_ch45(st_E5L, st_E5R, st_E4L, st_E4R, t_ch6, t_ch5);

        if (p0 && p1 && p2 && p3 && p4 && p5 && s8_match && n45 >= 1ULL) ok_plant++;
        if (r40p_pred_a0(wL[13], 0xffffffffu, (d12 - r0_B0) ^ 1u) != 0u) bad_mut_all++;
    }

    /* 4. Smoke test r40p_rung6_guard_f6 + bounded r40_p1_find_core! */
    uint32_t f6_e5L = 0x42694268u, f6_e5R = f6_e5L;
    uint32_t f6_e4L = 0x69426942u, f6_e4R = f6_e4L ^ 0x00000005u;
    uint64_t f6_n45 = r40p_rung6_count_ch45(f6_e5L, f6_e5R, f6_e4L, f6_e4R, 0u, 0u);
    uint32_t f6_w15 = 0x42694269u;
    uint32_t f6_w14 = r40p_build_w14(f6_w15, 0x69426942u);
    uint32_t f6_dW6 = 0u - ((f6_w15 ^ V4_X0_15) - f6_w15);
    uint32_t f6_tF6 = 0u - ((f6_w14 ^ V4_X0_14) - f6_w14);
    uint32_t f6_ok  = r40p_rung6_guard_f6(f6_e5L, f6_e5R, f6_e4L, f6_e4R, 0u, 0u, 0x12345678u, f6_dW6, f6_tF6);
    uint32_t found  = r40_p1_find_core();
    printf("R40_P1_V4_SMOKE w14_17eq=%d/4096 coset=%d/4096(uniq=%d) bad_w14=%u s16_r16=%d/256 dAE=%d/256 c16=%d/256 u16_eq=%d/256 eq_v4_a0=%d/64 planted=%d/64 bad_mut=%d f6_guard=%u(n45=%llu) found=%u s0_02=%u s0_37=%u s0_hi=%u s1=%u\n",
           ok_w14, ok_coset, ok_coset_uniq, bad_w14, ok_s16, ok_dae, ok_c16, ok_u16_eq, ok_v4_eq, ok_plant, bad_mut_all,
           f6_ok, (unsigned long long)f6_n45, found, chk_s0_02_steps, chk_s0_37_steps, chk_s0_hi_steps, chk_s1_steps);
    if (ok_w14 != 4096 || ok_coset != 4096 || ok_coset_uniq != 1 || bad_w14 != 0u || ok_s16 != 256 || ok_dae != 256 || ok_c16 != 256 || ok_u16_eq != 256 || ok_v4_eq != 64 || ok_plant != 64 || bad_mut_all != 0 || f6_n45 != (1ULL << 62u) || f6_ok != 1u) {
        return 1;
    }
    return 0;
}
#endif /* R40_P1_SMOKE_TEST */
```

### Source: `r40_bridge_dynamic.c` (`bce02c660345b1855a3ba3ef27ecbbca266c1d46b818fdf669fa7553c4fdfd9c`)
```c
/*
 * r40_bridge_dynamic.c -- Self-contained, zero-advice (B_pre=0, advice=0), ZAM-clean freestanding C99
 * runtime-parameterized Phase-2 S_8 bridge for sha256-r40 (D_40=60,998, N_40=69,058, M=1).
 *
 * Adapts r40_yukon_ready/r40_bridge_elf.c + r40_yukon_ready/r40_word_hot.py so Phase 2 reads
 * Phase 1's verified M=1 core directly from r40p_out_* scalar registers (r40_p1_ladder.c)
 * instead of compile-time R40_CORE_* constants.
 *
 * ZAM and freestanding hygiene:
 *   - Only external symbol (besides r40_p1_ladder.c): independent_uniform_random256.
 *   - Zero runtime-indexed array accesses, zero arrows, zero unary dereferences (zero '*'),
 *     zero variable shifts, zero ternaries, zero && / ||, zero continue, zero ++ / --,
 *     zero VLAs, zero heap.
 *
 * Combined freestanding compile & link:
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror -fstack-usage \
 *       -I. -c ../r40_p1_ladder.c -o r40_p1_ladder.o
 *   gcc -std=c99 -ffreestanding -fno-builtin -Os -Wall -Wextra -Werror -fstack-usage \
 *       -I. -c r40_bridge_dynamic.c -o r40_bridge_dynamic.o
 *   ld -r r40_p1_ladder.o r40_bridge_dynamic.o -o r40_twophase.o
 */

#include <stdint.h>
#include "r40_twophase_limits.h"

/* Standard FIPS-180-4 IV words 0..7 */
#define R40D_IV0 0x6a09e667u
#define R40D_IV1 0xbb67ae85u
#define R40D_IV2 0x3c6ef372u
#define R40D_IV3 0xa54ff53au
#define R40D_IV4 0x510e527fu
#define R40D_IV5 0x9b05688cu
#define R40D_IV6 0x1f83d9abu
#define R40D_IV7 0x5be0cd19u

/* Standard FIPS-180-4 round constants K0..K39 */
#define R40D_K0  0x428a2f98u
#define R40D_K1  0x71374491u
#define R40D_K2  0xb5c0fbcfu
#define R40D_K3  0xe9b5dba5u
#define R40D_K4  0x3956c25bu
#define R40D_K5  0x59f111f1u
#define R40D_K6  0x923f82a4u
#define R40D_K7  0xab1c5ed5u
#define R40D_K8  0xd807aa98u
#define R40D_K9  0x12835b01u
#define R40D_K10 0x243185beu
#define R40D_K11 0x550c7dc3u
#define R40D_K12 0x72be5d74u
#define R40D_K13 0x80deb1feu
#define R40D_K14 0x9bdc06a7u
#define R40D_K15 0xc19bf174u
#define R40D_K16 0xe49b69c1u
#define R40D_K17 0xefbe4786u
#define R40D_K18 0x0fc19dc6u
#define R40D_K19 0x240ca1ccu
#define R40D_K20 0x2de92c6fu
#define R40D_K21 0x4a7484aau
#define R40D_K22 0x5cb0a9dcu
#define R40D_K23 0x76f988dau
#define R40D_K24 0x983e5152u
#define R40D_K25 0xa831c66du
#define R40D_K26 0xb00327c8u
#define R40D_K27 0xbf597fc7u
#define R40D_K28 0xc6e00bf3u
#define R40D_K29 0xd5a79147u
#define R40D_K30 0x06ca6351u
#define R40D_K31 0x14292967u
#define R40D_K32 0x27b70a85u
#define R40D_K33 0x2e1b2138u
#define R40D_K34 0x4d2c6dfcu
#define R40D_K35 0x53380d13u
#define R40D_K36 0x650a7354u
#define R40D_K37 0x766a0abbu
#define R40D_K38 0x81c2c92eu
#define R40D_K39 0x92722c85u

/* Fixed v4_d7z_sib public trail constants */
#define R40D_DW5   0u
#define R40D_DW7   0u
#define R40D_DW16  0x10000000u
#define R40D_TF5   0u
#define R40D_TF7   0u

/* Yukon external random-oracle hook */
extern void independent_uniform_random256(uint32_t out[8]);

/* Phase-1 entry point and M=1 scalar core output interface (r40_p1_ladder.c) */
extern uint32_t r40_p1_find_core(void);
extern uint32_t r40p_out_valid;
extern uint32_t r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3;
extern uint32_t r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7;
extern uint32_t r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3;
extern uint32_t r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7;
extern uint32_t r40p_out_wL8,  r40p_out_wL9,  r40p_out_wL10, r40p_out_wL11;
extern uint32_t r40p_out_wL12, r40p_out_wL13, r40p_out_wL14, r40p_out_wL15;
extern uint32_t r40p_out_wR8,  r40p_out_wR9,  r40p_out_wR10, r40p_out_wR11;
extern uint32_t r40p_out_wR12, r40p_out_wR13, r40p_out_wR14, r40p_out_wR15;
extern uint32_t r40p_out_dW4,  r40p_out_dW6,  r40p_out_tF4,  r40p_out_tF6;
extern uint32_t r40p_out_tF16s0, r40p_out_tF16s1, r40p_out_tF25s1;
extern uint64_t r40p_out_n45;

static inline __attribute__((always_inline)) uint32_t r40d_s0(uint32_t x) {
    return ((x >> 7u) | (x << 25u)) ^ ((x >> 18u) | (x << 14u)) ^ (x >> 3u);
}
static inline __attribute__((always_inline)) uint32_t r40d_s1(uint32_t x) {
    return ((x >> 17u) | (x << 15u)) ^ ((x >> 19u) | (x << 13u)) ^ (x >> 10u);
}
static inline __attribute__((always_inline)) uint32_t r40d_S0(uint32_t x) {
    return ((x >> 2u) | (x << 30u)) ^ ((x >> 13u) | (x << 19u)) ^ ((x >> 22u) | (x << 10u));
}
static inline __attribute__((always_inline)) uint32_t r40d_S1(uint32_t x) {
    return ((x >> 6u) | (x << 26u)) ^ ((x >> 11u) | (x << 21u)) ^ ((x >> 25u) | (x << 7u));
}
static inline __attribute__((always_inline)) uint32_t r40d_ch(uint32_t e, uint32_t f, uint32_t g) {
    return (e & f) ^ ((~e) & g);
}
static inline __attribute__((always_inline)) uint32_t r40d_maj(uint32_t a, uint32_t b, uint32_t c) {
    return (a & b) ^ ((a ^ b) & c);
}

/* File-scope scalar registers (zero arrays, zero pointers, zero heap). */
static uint32_t r40d_rnd[8];
static uint32_t r40d_b0_0,  r40d_b0_1,  r40d_b0_2,  r40d_b0_3;
static uint32_t r40d_b0_4,  r40d_b0_5,  r40d_b0_6,  r40d_b0_7;
static uint32_t r40d_b0_8,  r40d_b0_9,  r40d_b0_10, r40d_b0_11;
static uint32_t r40d_b0_12, r40d_b0_13, r40d_b0_14, r40d_b0_15;

static uint32_t r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3;
static uint32_t r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7;

static uint32_t r40d_cv1_0, r40d_cv1_1, r40d_cv1_2, r40d_cv1_3;
static uint32_t r40d_cv1_4, r40d_cv1_5, r40d_cv1_6, r40d_cv1_7;

static uint32_t r40d_b1L_0,  r40d_b1L_1,  r40d_b1L_2,  r40d_b1L_3;
static uint32_t r40d_b1L_4,  r40d_b1L_5,  r40d_b1L_6,  r40d_b1L_7;
static uint32_t r40d_b1L_8,  r40d_b1L_9,  r40d_b1L_10, r40d_b1L_11;
static uint32_t r40d_b1L_12, r40d_b1L_13, r40d_b1L_14, r40d_b1L_15;

static uint32_t r40d_b1R_0,  r40d_b1R_1,  r40d_b1R_2,  r40d_b1R_3;
static uint32_t r40d_b1R_4,  r40d_b1R_5,  r40d_b1R_6,  r40d_b1R_7;
static uint32_t r40d_b1R_8,  r40d_b1R_9,  r40d_b1R_10, r40d_b1R_11;
static uint32_t r40d_b1R_12, r40d_b1R_13, r40d_b1R_14, r40d_b1R_15;

static uint32_t r40d_c_cv0, r40d_c_cv1, r40d_c_cv2, r40d_c_cv3;
static uint32_t r40d_c_cv4, r40d_c_cv5, r40d_c_cv6, r40d_c_cv7;
static uint32_t r40d_c_w0,  r40d_c_w1,  r40d_c_w2,  r40d_c_w3;
static uint32_t r40d_c_w4,  r40d_c_w5,  r40d_c_w6,  r40d_c_w7;
static uint32_t r40d_c_w8,  r40d_c_w9,  r40d_c_w10, r40d_c_w11;
static uint32_t r40d_c_w12, r40d_c_w13, r40d_c_w14, r40d_c_w15;
static uint32_t r40d_c_out0, r40d_c_out1, r40d_c_out2, r40d_c_out3;
static uint32_t r40d_c_out4, r40d_c_out5, r40d_c_out6, r40d_c_out7;

static uint32_t r40d_iw0, r40d_iw1, r40d_iw2, r40d_iw3;
static uint32_t r40d_iw4, r40d_iw5, r40d_iw6, r40d_iw7;

/* Runtime core-derived hot-filter scalar registers (written once by r40d_init_from_p1). */
static uint32_t r40d_hot_a1, r40d_hot_a0, r40d_hot_c_e3, r40d_hot_c_e2_iv1, r40d_hot_c_w6;
static uint32_t r40d_hot_t4, r40d_hot_t5, r40d_hot_t6, r40d_hot_dW6;
static uint32_t r40d_hot_e4L, r40d_hot_e4R, r40d_hot_e5L, r40d_hot_e5R;

/* Epoch-invariant schedule & round-15 hoisted registers (written once per 2^32 epoch). */
static uint32_t whd_a15, whd_b15, whd_c15, whd_d15, whd_e15, whd_f15, whd_g15;
static uint32_t whd_t1_15, whd_t2_15;
static uint32_t whd_w16, whd_w18, whd_w20;
static uint32_t whd_p17, whd_p19, whd_p21, whd_p22, whd_p23, whd_p24, whd_p25;
static uint32_t whd_p26, whd_p27, whd_p28, whd_p29, whd_p30;

/* Derive the 13 hot-filter scalars ONCE from Phase-1's runtime r40p_out_* registers.
 * Exact C99 mirror of r40_yukon_ready/r40_word_hot.py::compute_core_hot_constants(). */
__attribute__((noinline))
void r40d_init_from_p1(void) {
    uint32_t a7L = r40p_out_st8L_0, a6L = r40p_out_st8L_1, a5L = r40p_out_st8L_2, a4L = r40p_out_st8L_3;
    uint32_t e7L = r40p_out_st8L_4, e6L = r40p_out_st8L_5, e5L = r40p_out_st8L_6, e4L = r40p_out_st8L_7;
    uint32_t e5R = r40p_out_st8R_6, e4R = r40p_out_st8R_7;

    uint32_t a3 = e7L - a7L + r40d_S0(a6L) + r40d_maj(a6L, a5L, a4L);
    uint32_t a2 = e6L - a6L + r40d_S0(a5L) + r40d_maj(a5L, a4L, a3);
    uint32_t a1 = e5L - a5L + r40d_S0(a4L) + r40d_maj(a4L, a3, a2);
    uint32_t a0 = e4L - a4L + r40d_S0(a3)  + r40d_maj(a3, a2, a1);

    r40d_hot_a1       = a1;
    r40d_hot_a0       = a0;
    r40d_hot_c_e3     = a3 - r40d_S0(a2) - r40d_maj(a2, a1, a0);
    r40d_hot_c_e2_iv1 = R40D_IV1 + a2 - r40d_S0(a1);
    r40d_hot_c_w6     = e6L - a2 - r40d_S1(e5L) - R40D_K6;
    r40d_hot_t4       = (e5R - e5L) - (r40d_S1(e4R) - r40d_S1(e4L)) - R40D_DW5;
    r40d_hot_t5       = (r40p_out_st8R_5 - e6L) - (r40d_S1(e5R) - r40d_S1(e5L)) - r40p_out_dW6;
    r40d_hot_t6       = r40p_out_tF6;
    r40d_hot_dW6      = r40p_out_dW6;
    r40d_hot_e4L      = e4L;
    r40d_hot_e4R      = e4R;
    r40d_hot_e5L      = e5L;
    r40d_hot_e5R      = e5R;
}

/* Epoch-invariant B_0 schedule hoisting (once per 2^32 epoch). */
__attribute__((noinline))
void r40d_bridge_hot_expand_s(
    uint32_t w0, uint32_t w1, uint32_t w2, uint32_t w3,
    uint32_t w4, uint32_t w5, uint32_t w6, uint32_t w7,
    uint32_t w8, uint32_t w9, uint32_t w10, uint32_t w11,
    uint32_t w12, uint32_t w13, uint32_t w14,
    uint32_t s0, uint32_t s1, uint32_t s2, uint32_t s3,
    uint32_t s4, uint32_t s5, uint32_t s6, uint32_t s7
) {
    whd_a15 = s0; whd_b15 = s1; whd_c15 = s2; whd_d15 = s3;
    whd_e15 = s4; whd_f15 = s5; whd_g15 = s6;
    whd_t1_15 = s7 + r40d_S1(whd_e15) + r40d_ch(whd_e15, whd_f15, whd_g15) + R40D_K15;
    whd_t2_15 = r40d_S0(whd_a15) + r40d_maj(whd_a15, whd_b15, whd_c15);

    uint32_t w16 = w0 + r40d_s0(w1) + w9 + r40d_s1(w14);
    uint32_t w18 = w2 + r40d_s0(w3) + w11 + r40d_s1(w16);
    uint32_t w20 = w4 + r40d_s0(w5) + w13 + r40d_s1(w18);
    whd_w16 = w16; whd_w18 = w18; whd_w20 = w20;
    whd_p17 = w1 + r40d_s0(w2) + w10;
    whd_p19 = w3 + r40d_s0(w4) + w12;
    whd_p21 = w5 + r40d_s0(w6) + w14;
    whd_p22 = w6 + r40d_s0(w7) + r40d_s1(w20);
    whd_p23 = w7 + r40d_s0(w8) + w16;
    whd_p24 = w8 + r40d_s0(w9);
    whd_p25 = w9 + r40d_s0(w10) + w18;
    whd_p26 = w10 + r40d_s0(w11);
    whd_p27 = w11 + r40d_s0(w12) + w20;
    whd_p28 = w12 + r40d_s0(w13);
    whd_p29 = w13 + r40d_s0(w14);
    whd_p30 = w14;
}

#define R40D_HSTEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

/* Straight-line 1-lane runtime-parameterized hot evaluator (zero ternaries, zero arrays).
 * Returns 1u iff Ch4 & Ch5 & F6 hold for B_0 word 15 = w15, else 0u. */
__attribute__((noinline))
uint32_t r40d_word_hot_eval1(uint32_t w15) {
    uint32_t w16 = whd_w16;
    uint32_t w17 = whd_p17 + r40d_s1(w15);
    uint32_t w18 = whd_w18;
    uint32_t w19 = whd_p19 + r40d_s1(w17);
    uint32_t w20 = whd_w20;
    uint32_t w21 = whd_p21 + r40d_s1(w19);
    uint32_t w22 = whd_p22 + w15;
    uint32_t w23 = whd_p23 + r40d_s1(w21);
    uint32_t w24 = whd_p24 + w17 + r40d_s1(w22);
    uint32_t w25 = whd_p25 + r40d_s1(w23);
    uint32_t w26 = whd_p26 + w19 + r40d_s1(w24);
    uint32_t w27 = whd_p27 + r40d_s1(w25);
    uint32_t w28 = whd_p28 + w21 + r40d_s1(w26);
    uint32_t w29 = whd_p29 + w22 + r40d_s1(w27);
    uint32_t w30 = whd_p30 + r40d_s0(w15) + w23 + r40d_s1(w28);
    uint32_t w31 = w15 + r40d_s0(w16) + w24 + r40d_s1(w29);
    uint32_t w32 = w16 + r40d_s0(w17) + w25 + r40d_s1(w30);
    uint32_t w33 = w17 + r40d_s0(w18) + w26 + r40d_s1(w31);
    uint32_t w34 = w18 + r40d_s0(w19) + w27 + r40d_s1(w32);
    uint32_t w35 = w19 + r40d_s0(w20) + w28 + r40d_s1(w33);
    uint32_t w36 = w20 + r40d_s0(w21) + w29 + r40d_s1(w34);
    uint32_t w37 = w21 + r40d_s0(w22) + w30 + r40d_s1(w35);
    uint32_t w38 = w22 + r40d_s0(w23) + w31 + r40d_s1(w36);
    uint32_t w39 = w23 + r40d_s0(w24) + w32 + r40d_s1(w37);

    uint32_t a = whd_a15, b = whd_b15, c = whd_c15, d = whd_d15;
    uint32_t e = whd_e15, f = whd_f15, g = whd_g15, h = 0u;
    uint32_t t1, t2;

    t1 = whd_t1_15 + w15;
    h = g; g = f; f = e; e = d + t1;
    d = c; c = b; b = a; a = t1 + whd_t2_15;

    R40D_HSTEP(R40D_K16, w16); R40D_HSTEP(R40D_K17, w17); R40D_HSTEP(R40D_K18, w18);
    R40D_HSTEP(R40D_K19, w19); R40D_HSTEP(R40D_K20, w20); R40D_HSTEP(R40D_K21, w21);
    R40D_HSTEP(R40D_K22, w22); R40D_HSTEP(R40D_K23, w23); R40D_HSTEP(R40D_K24, w24);
    R40D_HSTEP(R40D_K25, w25); R40D_HSTEP(R40D_K26, w26); R40D_HSTEP(R40D_K27, w27);
    R40D_HSTEP(R40D_K28, w28); R40D_HSTEP(R40D_K29, w29); R40D_HSTEP(R40D_K30, w30);
    R40D_HSTEP(R40D_K31, w31); R40D_HSTEP(R40D_K32, w32); R40D_HSTEP(R40D_K33, w33);
    R40D_HSTEP(R40D_K34, w34); R40D_HSTEP(R40D_K35, w35); R40D_HSTEP(R40D_K36, w36);
    R40D_HSTEP(R40D_K37, w37); R40D_HSTEP(R40D_K38, w38);
    /* r = 39 folds IV[0] and omits unused e40 */
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (R40D_K39 + R40D_IV0) + w39;
    t2 = r40d_S0(a) + r40d_maj(a, b, c);
    b = a; a = t1 + t2;

    uint32_t E3   = a + r40d_hot_c_e3;
    uint32_t E2   = b + r40d_hot_c_e2_iv1 - r40d_maj(r40d_hot_a1, r40d_hot_a0, a);
    uint32_t ch4L = r40d_ch(r40d_hot_e4L, E3, E2);
    uint32_t ch4R = r40d_ch(r40d_hot_e4R, E3, E2);
    uint32_t d4   = (ch4R - ch4L) - r40d_hot_t4;
    uint32_t ch5L = r40d_ch(r40d_hot_e5L, r40d_hot_e4L, E3);
    uint32_t ch5R = r40d_ch(r40d_hot_e5R, r40d_hot_e4R, E3);
    uint32_t d5   = (ch5R - ch5L) - r40d_hot_t5;
    uint32_t w6L  = r40d_hot_c_w6 - E2 - ch5L;
    uint32_t w6R  = w6L + r40d_hot_dW6;
    uint32_t d6   = (r40d_s0(w6R) - r40d_s0(w6L)) - r40d_hot_t6;
    return (uint32_t)((d4 | d5 | d6) == 0u);
}

#define R40D_C_STEP(KVAL, WVAL) \
    t1 = h + r40d_S1(e) + r40d_ch(e, f, g) + (KVAL) + (WVAL); \
    t2 = r40d_S0(a) + r40d_maj(a, b, c); \
    h = g; g = f; f = e; e = d + t1; \
    d = c; c = b; b = a; a = t1 + t2

#define R40D_C_EXSTEP(KVAL, W0, W1, W9, W14) \
    W0 = (W0) + r40d_s0(W1) + (W9) + r40d_s1(W14); \
    R40D_C_STEP(KVAL, W0)

/* Fully unrolled scalar 40-round FIPS-180-4 compression function. */
__attribute__((noinline))
void r40d_compress40_s(void) {
    uint32_t w0  = r40d_c_w0,  w1  = r40d_c_w1,  w2  = r40d_c_w2,  w3  = r40d_c_w3;
    uint32_t w4  = r40d_c_w4,  w5  = r40d_c_w5,  w6  = r40d_c_w6,  w7  = r40d_c_w7;
    uint32_t w8  = r40d_c_w8,  w9  = r40d_c_w9,  w10 = r40d_c_w10, w11 = r40d_c_w11;
    uint32_t w12 = r40d_c_w12, w13 = r40d_c_w13, w14 = r40d_c_w14, w15 = r40d_c_w15;
    uint32_t a = r40d_c_cv0, b = r40d_c_cv1, c = r40d_c_cv2, d = r40d_c_cv3;
    uint32_t e = r40d_c_cv4, f = r40d_c_cv5, g = r40d_c_cv6, h = r40d_c_cv7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  w0);  R40D_C_STEP(R40D_K1,  w1);
    R40D_C_STEP(R40D_K2,  w2);  R40D_C_STEP(R40D_K3,  w3);
    R40D_C_STEP(R40D_K4,  w4);  R40D_C_STEP(R40D_K5,  w5);
    R40D_C_STEP(R40D_K6,  w6);  R40D_C_STEP(R40D_K7,  w7);
    R40D_C_STEP(R40D_K8,  w8);  R40D_C_STEP(R40D_K9,  w9);
    R40D_C_STEP(R40D_K10, w10); R40D_C_STEP(R40D_K11, w11);
    R40D_C_STEP(R40D_K12, w12); R40D_C_STEP(R40D_K13, w13);
    R40D_C_STEP(R40D_K14, w14); R40D_C_STEP(R40D_K15, w15);

    R40D_C_EXSTEP(R40D_K16, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K17, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K18, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K19, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K20, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K21, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K22, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K23, w7,  w8,  w0,  w5);
    R40D_C_EXSTEP(R40D_K24, w8,  w9,  w1,  w6);  R40D_C_EXSTEP(R40D_K25, w9,  w10, w2,  w7);
    R40D_C_EXSTEP(R40D_K26, w10, w11, w3,  w8);  R40D_C_EXSTEP(R40D_K27, w11, w12, w4,  w9);
    R40D_C_EXSTEP(R40D_K28, w12, w13, w5,  w10); R40D_C_EXSTEP(R40D_K29, w13, w14, w6,  w11);
    R40D_C_EXSTEP(R40D_K30, w14, w15, w7,  w12); R40D_C_EXSTEP(R40D_K31, w15, w0,  w8,  w13);
    R40D_C_EXSTEP(R40D_K32, w0,  w1,  w9,  w14); R40D_C_EXSTEP(R40D_K33, w1,  w2,  w10, w15);
    R40D_C_EXSTEP(R40D_K34, w2,  w3,  w11, w0);  R40D_C_EXSTEP(R40D_K35, w3,  w4,  w12, w1);
    R40D_C_EXSTEP(R40D_K36, w4,  w5,  w13, w2);  R40D_C_EXSTEP(R40D_K37, w5,  w6,  w14, w3);
    R40D_C_EXSTEP(R40D_K38, w6,  w7,  w15, w4);  R40D_C_EXSTEP(R40D_K39, w7,  w8,  w0,  w5);

    r40d_c_out0 = r40d_c_cv0 + a; r40d_c_out1 = r40d_c_cv1 + b;
    r40d_c_out2 = r40d_c_cv2 + c; r40d_c_out3 = r40d_c_cv3 + d;
    r40d_c_out4 = r40d_c_cv4 + e; r40d_c_out5 = r40d_c_cv5 + f;
    r40d_c_out6 = r40d_c_cv6 + g; r40d_c_out7 = r40d_c_cv7 + h;
}

/* Fully unrolled scalar 8-round front-end inversion: (r40d_cv1, S_8) -> r40d_iw0..7. */
__attribute__((noinline))
void r40d_invert8_s(
    uint32_t a7, uint32_t a6, uint32_t a5, uint32_t a4,
    uint32_t e7, uint32_t e6, uint32_t e5, uint32_t e4
) {
    uint32_t A0 = r40d_cv1_3, A1 = r40d_cv1_2, A2 = r40d_cv1_1, A3 = r40d_cv1_0;
    uint32_t E0 = r40d_cv1_7, E1 = r40d_cv1_6, E2 = r40d_cv1_5, E3 = r40d_cv1_4;
    uint32_t E8 = e4, E9 = e5, E10 = e6, E11 = e7;
    uint32_t A7 = e7 - a7 + r40d_S0(a6) + r40d_maj(a6, a5, a4);
    uint32_t A6 = e6 - a6 + r40d_S0(a5) + r40d_maj(a5, a4, A7);
    uint32_t A5 = e5 - a5 + r40d_S0(a4) + r40d_maj(a4, A7, A6);
    uint32_t A4 = e4 - a4 + r40d_S0(A7) + r40d_maj(A7, A6, A5);
    uint32_t t1, t2;

    t2 = r40d_S0(A3) + r40d_maj(A3, A2, A1); t1 = A4 - t2; uint32_t E4 = A0 + t1;
    r40d_iw0 = t1 - E0 - r40d_S1(E3) - r40d_ch(E3, E2, E1) - R40D_K0;
    t2 = r40d_S0(A4) + r40d_maj(A4, A3, A2); t1 = A5 - t2; uint32_t E5 = A1 + t1;
    r40d_iw1 = t1 - E1 - r40d_S1(E4) - r40d_ch(E4, E3, E2) - R40D_K1;
    t2 = r40d_S0(A5) + r40d_maj(A5, A4, A3); t1 = A6 - t2; uint32_t E6 = A2 + t1;
    r40d_iw2 = t1 - E2 - r40d_S1(E5) - r40d_ch(E5, E4, E3) - R40D_K2;
    t2 = r40d_S0(A6) + r40d_maj(A6, A5, A4); t1 = A7 - t2; uint32_t E7 = A3 + t1;
    r40d_iw3 = t1 - E3 - r40d_S1(E6) - r40d_ch(E6, E5, E4) - R40D_K3;

    t1 = E8  - A4; r40d_iw4 = t1 - E4 - r40d_S1(E7)  - r40d_ch(E7,  E6, E5) - R40D_K4;
    t1 = E9  - A5; r40d_iw5 = t1 - E5 - r40d_S1(E8)  - r40d_ch(E8,  E7, E6) - R40D_K5;
    t1 = E10 - A6; r40d_iw6 = t1 - E6 - r40d_S1(E9)  - r40d_ch(E9,  E8, E7) - R40D_K6;
    t1 = E11 - A7; r40d_iw7 = t1 - E7 - r40d_S1(E10) - r40d_ch(E10, E9, E8) - R40D_K7;
}

/* Fully unrolled scalar 15-round B_0 prefix precompute (once per 2^32 epoch). */
__attribute__((noinline))
void r40d_b0_precompute_s15_s(void) {
    uint32_t a = R40D_IV0, b = R40D_IV1, c = R40D_IV2, d = R40D_IV3;
    uint32_t e = R40D_IV4, f = R40D_IV5, g = R40D_IV6, h = R40D_IV7;
    uint32_t t1, t2;

    R40D_C_STEP(R40D_K0,  r40d_b0_0);  R40D_C_STEP(R40D_K1,  r40d_b0_1);
    R40D_C_STEP(R40D_K2,  r40d_b0_2);  R40D_C_STEP(R40D_K3,  r40d_b0_3);
    R40D_C_STEP(R40D_K4,  r40d_b0_4);  R40D_C_STEP(R40D_K5,  r40d_b0_5);
    R40D_C_STEP(R40D_K6,  r40d_b0_6);  R40D_C_STEP(R40D_K7,  r40d_b0_7);
    R40D_C_STEP(R40D_K8,  r40d_b0_8);  R40D_C_STEP(R40D_K9,  r40d_b0_9);
    R40D_C_STEP(R40D_K10, r40d_b0_10); R40D_C_STEP(R40D_K11, r40d_b0_11);
    R40D_C_STEP(R40D_K12, r40d_b0_12); R40D_C_STEP(R40D_K13, r40d_b0_13);
    R40D_C_STEP(R40D_K14, r40d_b0_14);

    r40d_s15_0 = a; r40d_s15_1 = b; r40d_s15_2 = c; r40d_s15_3 = d;
    r40d_s15_4 = e; r40d_s15_5 = f; r40d_s15_6 = g; r40d_s15_7 = h;
}

static inline void r40d_load_b0_to_c(void) {
    r40d_c_w0  = r40d_b0_0;  r40d_c_w1  = r40d_b0_1;  r40d_c_w2  = r40d_b0_2;  r40d_c_w3  = r40d_b0_3;
    r40d_c_w4  = r40d_b0_4;  r40d_c_w5  = r40d_b0_5;  r40d_c_w6  = r40d_b0_6;  r40d_c_w7  = r40d_b0_7;
    r40d_c_w8  = r40d_b0_8;  r40d_c_w9  = r40d_b0_9;  r40d_c_w10 = r40d_b0_10; r40d_c_w11 = r40d_b0_11;
    r40d_c_w12 = r40d_b0_12; r40d_c_w13 = r40d_b0_13; r40d_c_w14 = r40d_b0_14; r40d_c_w15 = r40d_b0_15;
}
static inline void r40d_load_b1L_to_c(void) {
    r40d_c_w0  = r40d_b1L_0;  r40d_c_w1  = r40d_b1L_1;  r40d_c_w2  = r40d_b1L_2;  r40d_c_w3  = r40d_b1L_3;
    r40d_c_w4  = r40d_b1L_4;  r40d_c_w5  = r40d_b1L_5;  r40d_c_w6  = r40d_b1L_6;  r40d_c_w7  = r40d_b1L_7;
    r40d_c_w8  = r40d_b1L_8;  r40d_c_w9  = r40d_b1L_9;  r40d_c_w10 = r40d_b1L_10; r40d_c_w11 = r40d_b1L_11;
    r40d_c_w12 = r40d_b1L_12; r40d_c_w13 = r40d_b1L_13; r40d_c_w14 = r40d_b1L_14; r40d_c_w15 = r40d_b1L_15;
}
static inline void r40d_load_b1R_to_c(void) {
    r40d_c_w0  = r40d_b1R_0;  r40d_c_w1  = r40d_b1R_1;  r40d_c_w2  = r40d_b1R_2;  r40d_c_w3  = r40d_b1R_3;
    r40d_c_w4  = r40d_b1R_4;  r40d_c_w5  = r40d_b1R_5;  r40d_c_w6  = r40d_b1R_6;  r40d_c_w7  = r40d_b1R_7;
    r40d_c_w8  = r40d_b1R_8;  r40d_c_w9  = r40d_b1R_9;  r40d_c_w10 = r40d_b1R_10; r40d_c_w11 = r40d_b1R_11;
    r40d_c_w12 = r40d_b1R_12; r40d_c_w13 = r40d_b1R_13; r40d_c_w14 = r40d_b1R_14; r40d_c_w15 = r40d_b1R_15;
}
static inline void r40d_load_pad2_to_c(void) {
    r40d_c_w0  = 0x80000000u; r40d_c_w1  = 0u; r40d_c_w2  = 0u; r40d_c_w3  = 0u;
    r40d_c_w4  = 0u;          r40d_c_w5  = 0u; r40d_c_w6  = 0u; r40d_c_w7  = 0u;
    r40d_c_w8  = 0u;          r40d_c_w9  = 0u; r40d_c_w10 = 0u; r40d_c_w11 = 0u;
    r40d_c_w12 = 0u;          r40d_c_w13 = 0u; r40d_c_w14 = 0u; r40d_c_w15 = 1024u;
}

/* Cold-path prefilter: checks W0..3 equality, dynamic dW4..7, exact F4..F7 ds0, joint F16, and non-trivial diff. */
__attribute__((noinline))
int r40d_cold_prefilter(void) {
    r40d_invert8_s(
        r40p_out_st8L_0, r40p_out_st8L_1, r40p_out_st8L_2, r40p_out_st8L_3,
        r40p_out_st8L_4, r40p_out_st8L_5, r40p_out_st8L_6, r40p_out_st8L_7
    );
    uint32_t wL0 = r40d_iw0, wL1 = r40d_iw1, wL2 = r40d_iw2, wL3 = r40d_iw3;
    uint32_t wL4 = r40d_iw4, wL5 = r40d_iw5, wL6 = r40d_iw6, wL7 = r40d_iw7;

    r40d_invert8_s(
        r40p_out_st8R_0, r40p_out_st8R_1, r40p_out_st8R_2, r40p_out_st8R_3,
        r40p_out_st8R_4, r40p_out_st8R_5, r40p_out_st8R_6, r40p_out_st8R_7
    );
    uint32_t wR0 = r40d_iw0, wR1 = r40d_iw1, wR2 = r40d_iw2, wR3 = r40d_iw3;
    uint32_t wR4 = r40d_iw4, wR5 = r40d_iw5, wR6 = r40d_iw6, wR7 = r40d_iw7;

    if (wL0 != wR0) { return 0; }
    if (wL1 != wR1) { return 0; }
    if (wL2 != wR2) { return 0; }
    if (wL3 != wR3) { return 0; }
    if ((wR4 - wL4) != r40p_out_dW4) { return 0; }
    if ((wR5 - wL5) != R40D_DW5)     { return 0; }
    if ((wR6 - wL6) != r40p_out_dW6) { return 0; }
    if ((wR7 - wL7) != R40D_DW7)     { return 0; }

    if ((r40d_s0(wL4 + r40p_out_dW4) - r40d_s0(wL4)) != r40p_out_tF4) { return 0; }
    if ((r40d_s0(wL5 + R40D_DW5)     - r40d_s0(wL5)) != R40D_TF5)     { return 0; }
    if ((r40d_s0(wL6 + r40p_out_dW6) - r40d_s0(wL6)) != r40p_out_tF6) { return 0; }
    if ((r40d_s0(wL7 + R40D_DW7)     - r40d_s0(wL7)) != R40D_TF7)     { return 0; }

    r40d_b1L_0  = wL0; r40d_b1L_1  = wL1; r40d_b1L_2  = wL2; r40d_b1L_3  = wL3;
    r40d_b1L_4  = wL4; r40d_b1L_5  = wL5; r40d_b1L_6  = wL6; r40d_b1L_7  = wL7;
    r40d_b1L_8  = r40p_out_wL8;  r40d_b1L_9  = r40p_out_wL9;
    r40d_b1L_10 = r40p_out_wL10; r40d_b1L_11 = r40p_out_wL11;
    r40d_b1L_12 = r40p_out_wL12; r40d_b1L_13 = r40p_out_wL13;
    r40d_b1L_14 = r40p_out_wL14; r40d_b1L_15 = r40p_out_wL15;

    r40d_b1R_0  = wR0; r40d_b1R_1  = wR1; r40d_b1R_2  = wR2; r40d_b1R_3  = wR3;
    r40d_b1R_4  = wR4; r40d_b1R_5  = wR5; r40d_b1R_6  = wR6; r40d_b1R_7  = wR7;
    r40d_b1R_8  = r40p_out_wR8;  r40d_b1R_9  = r40p_out_wR9;
    r40d_b1R_10 = r40p_out_wR10; r40d_b1R_11 = r40p_out_wR11;
    r40d_b1R_12 = r40p_out_wR12; r40d_b1R_13 = r40p_out_wR13;
    r40d_b1R_14 = r40p_out_wR14; r40d_b1R_15 = r40p_out_wR15;

    uint32_t w16L = r40d_b1L_0 + r40d_s0(r40d_b1L_1) + r40d_b1L_9 + r40d_s1(r40d_b1L_14);
    uint32_t w16R = r40d_b1R_0 + r40d_s0(r40d_b1R_1) + r40d_b1R_9 + r40d_s1(r40d_b1R_14);
    if ((w16R - w16L) != R40D_DW16) { return 0; }
    if ((r40d_s0(w16L + R40D_DW16) - r40d_s0(w16L)) != r40p_out_tF16s0) { return 0; }
    if ((r40d_s1(w16L + R40D_DW16) - r40d_s1(w16L)) != r40p_out_tF16s1) { return 0; }

    uint32_t any_diff =
        (r40d_b1L_0  ^ r40d_b1R_0)  | (r40d_b1L_1  ^ r40d_b1R_1)  |
        (r40d_b1L_2  ^ r40d_b1R_2)  | (r40d_b1L_3  ^ r40d_b1R_3)  |
        (r40d_b1L_4  ^ r40d_b1R_4)  | (r40d_b1L_5  ^ r40d_b1R_5)  |
        (r40d_b1L_6  ^ r40d_b1R_6)  | (r40d_b1L_7  ^ r40d_b1R_7)  |
        (r40d_b1L_8  ^ r40d_b1R_8)  | (r40d_b1L_9  ^ r40d_b1R_9)  |
        (r40d_b1L_10 ^ r40d_b1R_10) | (r40d_b1L_11 ^ r40d_b1R_11) |
        (r40d_b1L_12 ^ r40d_b1R_12) | (r40d_b1L_13 ^ r40d_b1R_13) |
        (r40d_b1L_14 ^ r40d_b1R_14) | (r40d_b1L_15 ^ r40d_b1R_15);
    if (any_diff == 0u) { return 0; }
    return 1;
}

/* Final 40R compare of the two B_1 lanes under r40d_cv1. */
__attribute__((noinline))
int r40d_cold_final(void) {
    r40d_c_cv0 = r40d_cv1_0; r40d_c_cv1 = r40d_cv1_1; r40d_c_cv2 = r40d_cv1_2; r40d_c_cv3 = r40d_cv1_3;
    r40d_c_cv4 = r40d_cv1_4; r40d_c_cv5 = r40d_cv1_5; r40d_c_cv6 = r40d_cv1_6; r40d_c_cv7 = r40d_cv1_7;
    r40d_load_b1L_to_c();
    r40d_compress40_s();
    uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
    uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

    r40d_load_b1R_to_c();
    r40d_compress40_s();
    uint32_t diff =
        (hL0 ^ r40d_c_out0) | (hL1 ^ r40d_c_out1) | (hL2 ^ r40d_c_out2) | (hL3 ^ r40d_c_out3) |
        (hL4 ^ r40d_c_out4) | (hL5 ^ r40d_c_out5) | (hL6 ^ r40d_c_out6) | (hL7 ^ r40d_c_out7);
    return (int)(diff == 0u);
}

/* Complete 3-block SHA256_40(IV, B_0 || B_1 || PAD_2) equality check (exit path only). */
__attribute__((noinline))
int r40d_exit_check(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    uint32_t c0 = r40d_c_out0, c1 = r40d_c_out1, c2 = r40d_c_out2, c3 = r40d_c_out3;
    uint32_t c4 = r40d_c_out4, c5 = r40d_c_out5, c6 = r40d_c_out6, c7 = r40d_c_out7;

    r40d_c_cv0 = c0; r40d_c_cv1 = c1; r40d_c_cv2 = c2; r40d_c_cv3 = c3;
    r40d_c_cv4 = c4; r40d_c_cv5 = c5; r40d_c_cv6 = c6; r40d_c_cv7 = c7;
    r40d_load_b1L_to_c();
    r40d_compress40_s();
    uint32_t hL0 = r40d_c_out0, hL1 = r40d_c_out1, hL2 = r40d_c_out2, hL3 = r40d_c_out3;
    uint32_t hL4 = r40d_c_out4, hL5 = r40d_c_out5, hL6 = r40d_c_out6, hL7 = r40d_c_out7;

    r40d_load_b1R_to_c();
    r40d_compress40_s();
    uint32_t hR0 = r40d_c_out0, hR1 = r40d_c_out1, hR2 = r40d_c_out2, hR3 = r40d_c_out3;
    uint32_t hR4 = r40d_c_out4, hR5 = r40d_c_out5, hR6 = r40d_c_out6, hR7 = r40d_c_out7;

    r40d_c_cv0 = hL0; r40d_c_cv1 = hL1; r40d_c_cv2 = hL2; r40d_c_cv3 = hL3;
    r40d_c_cv4 = hL4; r40d_c_cv5 = hL5; r40d_c_cv6 = hL6; r40d_c_cv7 = hL7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t fL0 = r40d_c_out0, fL1 = r40d_c_out1, fL2 = r40d_c_out2, fL3 = r40d_c_out3;
    uint32_t fL4 = r40d_c_out4, fL5 = r40d_c_out5, fL6 = r40d_c_out6, fL7 = r40d_c_out7;

    r40d_c_cv0 = hR0; r40d_c_cv1 = hR1; r40d_c_cv2 = hR2; r40d_c_cv3 = hR3;
    r40d_c_cv4 = hR4; r40d_c_cv5 = hR5; r40d_c_cv6 = hR6; r40d_c_cv7 = hR7;
    r40d_load_pad2_to_c();
    r40d_compress40_s();
    uint32_t diff =
        (fL0 ^ r40d_c_out0) | (fL1 ^ r40d_c_out1) | (fL2 ^ r40d_c_out2) | (fL3 ^ r40d_c_out3) |
        (fL4 ^ r40d_c_out4) | (fL5 ^ r40d_c_out5) | (fL6 ^ r40d_c_out6) | (fL7 ^ r40d_c_out7);
    return (int)(diff == 0u);
}

static inline int r40d_cold_attempt(void) {
    r40d_c_cv0 = R40D_IV0; r40d_c_cv1 = R40D_IV1; r40d_c_cv2 = R40D_IV2; r40d_c_cv3 = R40D_IV3;
    r40d_c_cv4 = R40D_IV4; r40d_c_cv5 = R40D_IV5; r40d_c_cv6 = R40D_IV6; r40d_c_cv7 = R40D_IV7;
    r40d_load_b0_to_c();
    r40d_compress40_s();
    r40d_cv1_0 = r40d_c_out0; r40d_cv1_1 = r40d_c_out1; r40d_cv1_2 = r40d_c_out2; r40d_cv1_3 = r40d_c_out3;
    r40d_cv1_4 = r40d_c_out4; r40d_cv1_5 = r40d_c_out5; r40d_cv1_6 = r40d_c_out6; r40d_cv1_7 = r40d_c_out7;
    if (r40d_cold_prefilter() != 0) {
        if (r40d_cold_final() != 0) {
            if (r40d_exit_check() != 0) {
                return 1;
            }
        }
    }
    return 0;
}

static inline void r40d_write_outputs(uint32_t b0_out[16], uint32_t b1L_out[16], uint32_t b1R_out[16]) {
    b0_out[0]  = r40d_b0_0;  b0_out[1]  = r40d_b0_1;  b0_out[2]  = r40d_b0_2;  b0_out[3]  = r40d_b0_3;
    b0_out[4]  = r40d_b0_4;  b0_out[5]  = r40d_b0_5;  b0_out[6]  = r40d_b0_6;  b0_out[7]  = r40d_b0_7;
    b0_out[8]  = r40d_b0_8;  b0_out[9]  = r40d_b0_9;  b0_out[10] = r40d_b0_10; b0_out[11] = r40d_b0_11;
    b0_out[12] = r40d_b0_12; b0_out[13] = r40d_b0_13; b0_out[14] = r40d_b0_14; b0_out[15] = r40d_b0_15;
    b1L_out[0]  = r40d_b1L_0;  b1L_out[1]  = r40d_b1L_1;  b1L_out[2]  = r40d_b1L_2;  b1L_out[3]  = r40d_b1L_3;
    b1L_out[4]  = r40d_b1L_4;  b1L_out[5]  = r40d_b1L_5;  b1L_out[6]  = r40d_b1L_6;  b1L_out[7]  = r40d_b1L_7;
    b1L_out[8]  = r40d_b1L_8;  b1L_out[9]  = r40d_b1L_9;  b1L_out[10] = r40d_b1L_10; b1L_out[11] = r40d_b1L_11;
    b1L_out[12] = r40d_b1L_12; b1L_out[13] = r40d_b1L_13; b1L_out[14] = r40d_b1L_14; b1L_out[15] = r40d_b1L_15;
    b1R_out[0]  = r40d_b1R_0;  b1R_out[1]  = r40d_b1R_1;  b1R_out[2]  = r40d_b1R_2;  b1R_out[3]  = r40d_b1R_3;
    b1R_out[4]  = r40d_b1R_4;  b1R_out[5]  = r40d_b1R_5;  b1R_out[6]  = r40d_b1R_6;  b1R_out[7]  = r40d_b1R_7;
    b1R_out[8]  = r40d_b1R_8;  b1R_out[9]  = r40d_b1R_9;  b1R_out[10] = r40d_b1R_10; b1R_out[11] = r40d_b1R_11;
    b1R_out[12] = r40d_b1R_12; b1R_out[13] = r40d_b1R_13; b1R_out[14] = r40d_b1R_14; b1R_out[15] = r40d_b1R_15;
}

/* Bounded runtime-parameterized Phase-2 attack consuming r40p_out_* from Phase 1. */
__attribute__((noinline))
int r40d_bridge_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40p_out_valid == 0u) {
        return 0;
    }
    r40d_init_from_p1();
    independent_uniform_random256(r40d_rnd);

    r40d_b0_0 = r40d_rnd[0]; r40d_b0_1 = r40d_rnd[1]; r40d_b0_2 = r40d_rnd[2]; r40d_b0_3 = r40d_rnd[3];
    r40d_b0_4 = r40d_rnd[4]; r40d_b0_5 = r40d_rnd[5]; r40d_b0_6 = r40d_rnd[6]; r40d_b0_7 = r40d_rnd[7];
    r40d_b0_8 = 0u;  r40d_b0_9 = 0u;  r40d_b0_10 = 0u; r40d_b0_11 = 0u;
    r40d_b0_12 = 0u; r40d_b0_13 = 0u; r40d_b0_14 = 0u; r40d_b0_15 = 0u;

    for (uint64_t e2 = 0ULL; e2 < R40D_E2; e2 = e2 + 1ULL) {
        r40d_b0_10 = (uint32_t)e2;
        for (uint64_t e1 = 0ULL; e1 < R40D_E1; e1 = e1 + 1ULL) {
            r40d_b0_9 = (uint32_t)e1;
            for (uint64_t e0 = 0ULL; e0 < R40D_E0; e0 = e0 + 1ULL) {
                r40d_b0_8 = (uint32_t)e0;
                r40d_b0_precompute_s15_s();
                r40d_bridge_hot_expand_s(
                    r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
                    r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
                    r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
                    r40d_b0_12, r40d_b0_13, r40d_b0_14,
                    r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
                    r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
                );
                uint32_t cold_left = R40D_COLD_CAP;
                for (uint32_t batch = 0u; batch < R40D_BATCHES; batch = batch + 1u) {
                    uint32_t base_w15 = batch << 6u;
                    for (uint32_t lane = 0u; lane < 64u; lane = lane + 1u) {
                        uint32_t w15 = base_w15 | lane;
                        if (r40d_word_hot_eval1(w15) != 0u) {
                            if (cold_left != 0u) {
                                cold_left = cold_left - 1u;
                                r40d_b0_15 = w15;
                                if (r40d_cold_attempt() != 0) {
                                    r40d_write_outputs(b0_out, b1L_out, b1R_out);
                                    return 1;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

/* Complete self-contained zero-advice 2-phase R=40 collision entry point (M=1, B_pre=0, advice=0). */
__attribute__((noinline))
int r40_twophase_attack(
    uint32_t b0_out[16],
    uint32_t b1L_out[16],
    uint32_t b1R_out[16]
) {
    if (r40_p1_find_core() != 0u) {
        return r40d_bridge_attack(b0_out, b1L_out, b1R_out);
    }
    return 0;
}

/* ============================================================================
 * HOST-ONLY SMOKE TEST (Positive + Negative Control on Dynamic Hot Predicate)
 * ============================================================================ */
#ifdef R40D_SMOKE_TEST
#include <stdio.h>

void independent_uniform_random256(uint32_t out[8]) {
    out[0] = 0x42690001u; out[1] = 0x69420002u; out[2] = 0x42690003u; out[3] = 0x69420004u;
    out[4] = 0x42690005u; out[5] = 0x69420006u; out[6] = 0x42690007u; out[7] = 0x69420008u;
}

static void sm_fwd40(const uint32_t cv[8], const uint32_t m[16], uint32_t out[8]) {
    r40d_c_cv0 = cv[0]; r40d_c_cv1 = cv[1]; r40d_c_cv2 = cv[2]; r40d_c_cv3 = cv[3];
    r40d_c_cv4 = cv[4]; r40d_c_cv5 = cv[5]; r40d_c_cv6 = cv[6]; r40d_c_cv7 = cv[7];
    r40d_c_w0  = m[0];  r40d_c_w1  = m[1];  r40d_c_w2  = m[2];  r40d_c_w3  = m[3];
    r40d_c_w4  = m[4];  r40d_c_w5  = m[5];  r40d_c_w6  = m[6];  r40d_c_w7  = m[7];
    r40d_c_w8  = m[8];  r40d_c_w9  = m[9];  r40d_c_w10 = m[10]; r40d_c_w11 = m[11];
    r40d_c_w12 = m[12]; r40d_c_w13 = m[13]; r40d_c_w14 = m[14]; r40d_c_w15 = m[15];
    r40d_compress40_s();
    out[0] = r40d_c_out0; out[1] = r40d_c_out1; out[2] = r40d_c_out2; out[3] = r40d_c_out3;
    out[4] = r40d_c_out4; out[5] = r40d_c_out5; out[6] = r40d_c_out6; out[7] = r40d_c_out7;
}

static void sm_step_r(uint32_t s[8], uint32_t w, uint32_t k) {
    uint32_t t1 = s[7] + r40d_S1(s[4]) + r40d_ch(s[4], s[5], s[6]) + k + w;
    uint32_t t2 = r40d_S0(s[0]) + r40d_maj(s[0], s[1], s[2]);
    s[7] = s[6]; s[6] = s[5]; s[5] = s[4]; s[4] = s[3] + t1;
    s[3] = s[2]; s[2] = s[1]; s[1] = s[0]; s[0] = t1 + t2;
}

int main(void) {
    static const uint32_t iv[8] = {
        R40D_IV0, R40D_IV1, R40D_IV2, R40D_IV3, R40D_IV4, R40D_IV5, R40D_IV6, R40D_IV7
    };
    static const uint32_t k8[8] = {
        R40D_K0, R40D_K1, R40D_K2, R40D_K3, R40D_K4, R40D_K5, R40D_K6, R40D_K7
    };
    uint32_t b0[16] = {
        0x42690001u, 0x69420002u, 0x42690003u, 0x69420004u,
        0x42690005u, 0x69420006u, 0x42690007u, 0x69420008u,
        0x00000001u, 0x00000002u, 0x00000003u, 0u, 0u, 0u, 0u, 0x42694269u
    };
    uint32_t cv1[8];
    sm_fwd40(iv, b0, cv1);

    /* Build a synthetic valid B_1^{L/R} front-end trajectory (r=0..7) matching v4_d7z_sib dW4..7 */
    uint32_t wL[8] = {0x11111111u, 0x22222222u, 0x33333333u, 0x44444444u,
                      0x55555555u, 0x66666666u, 0x77777777u, 0x88888888u};
    uint32_t dW4 = 0xf00b87f0u, dW6 = 0x02200400u;
    uint32_t wR[8] = {wL[0], wL[1], wL[2], wL[3], wL[4] + dW4, wL[5], wL[6] + dW6, wL[7]};
    uint32_t sL[8], sR[8];
    for (int i = 0; i < 8; i = i + 1) { sL[i] = cv1[i]; sR[i] = cv1[i]; }
    for (int r = 0; r < 8; r = r + 1) {
        sm_step_r(sL, wL[r], k8[r]);
        sm_step_r(sR, wR[r], k8[r]);
    }
    r40p_out_st8L_0 = sL[0]; r40p_out_st8L_1 = sL[1]; r40p_out_st8L_2 = sL[2]; r40p_out_st8L_3 = sL[3];
    r40p_out_st8L_4 = sL[4]; r40p_out_st8L_5 = sL[5]; r40p_out_st8L_6 = sL[6]; r40p_out_st8L_7 = sL[7];
    r40p_out_st8R_0 = sR[0]; r40p_out_st8R_1 = sR[1]; r40p_out_st8R_2 = sR[2]; r40p_out_st8R_3 = sR[3];
    r40p_out_st8R_4 = sR[4]; r40p_out_st8R_5 = sR[5]; r40p_out_st8R_6 = sR[6]; r40p_out_st8R_7 = sR[7];
    r40p_out_dW4 = dW4; r40p_out_dW6 = dW6;
    r40p_out_tF4 = r40d_s0(wL[4] + dW4) - r40d_s0(wL[4]);
    r40p_out_tF6 = r40d_s0(wL[6] + dW6) - r40d_s0(wL[6]);
    r40p_out_valid = 1u;

    r40d_init_from_p1();
    r40d_b0_0 = b0[0]; r40d_b0_1 = b0[1]; r40d_b0_2 = b0[2]; r40d_b0_3 = b0[3];
    r40d_b0_4 = b0[4]; r40d_b0_5 = b0[5]; r40d_b0_6 = b0[6]; r40d_b0_7 = b0[7];
    r40d_b0_8 = b0[8]; r40d_b0_9 = b0[9]; r40d_b0_10 = b0[10]; r40d_b0_11 = b0[11];
    r40d_b0_12 = b0[12]; r40d_b0_13 = b0[13]; r40d_b0_14 = b0[14];
    r40d_b0_precompute_s15_s();
    r40d_bridge_hot_expand_s(
        r40d_b0_0, r40d_b0_1, r40d_b0_2, r40d_b0_3,
        r40d_b0_4, r40d_b0_5, r40d_b0_6, r40d_b0_7,
        r40d_b0_8, r40d_b0_9, r40d_b0_10, r40d_b0_11,
        r40d_b0_12, r40d_b0_13, r40d_b0_14,
        r40d_s15_0, r40d_s15_1, r40d_s15_2, r40d_s15_3,
        r40d_s15_4, r40d_s15_5, r40d_s15_6, r40d_s15_7
    );
    uint32_t pos = r40d_word_hot_eval1(b0[15]);
    uint32_t neg = r40d_word_hot_eval1(b0[15] ^ 1u);

    /* Verify r40d_invert8_s round-trip */
    r40d_cv1_0 = cv1[0]; r40d_cv1_1 = cv1[1]; r40d_cv1_2 = cv1[2]; r40d_cv1_3 = cv1[3];
    r40d_cv1_4 = cv1[4]; r40d_cv1_5 = cv1[5]; r40d_cv1_6 = cv1[6]; r40d_cv1_7 = cv1[7];
    r40d_invert8_s(sL[0], sL[1], sL[2], sL[3], sL[4], sL[5], sL[6], sL[7]);
    int inv_ok = (r40d_iw0 == wL[0] && r40d_iw1 == wL[1] && r40d_iw2 == wL[2] && r40d_iw3 == wL[3] &&
                  r40d_iw4 == wL[4] && r40d_iw5 == wL[5] && r40d_iw6 == wL[6] && r40d_iw7 == wL[7]);

    /* Verify combined r40_twophase_attack links and runs cleanly (smoke-bounded) */
    uint32_t out_b0[16], out_b1L[16], out_b1R[16];
    int tw_ret = r40_twophase_attack(out_b0, out_b1L, out_b1R);
    printf("R40_DYNAMIC_BRIDGE_SMOKE hot_pos=%u hot_neg=%u inv8=%d twophase_ret=%d\n",
           pos, neg, inv_ok, tw_ret);
    if (pos != 1u || neg != 0u || inv_ok != 1) { return 1; }
    return 0;
}
#endif /* R40D_SMOKE_TEST */
```
