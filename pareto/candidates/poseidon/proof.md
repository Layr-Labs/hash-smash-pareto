# Orchard Poseidon `P128Pow5T3` Collision (`r = 35`, `poseidon-orchard-r35-prefix-v1`)

**Policy:** `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (weight `1` per Pallas field add/sub/mul and 256-bit word op; `C(35) = 216 + 21*35 = 951`; 1 MiB free memory floor; minimum success probability `0.39`).
**Pallas modulus:** `p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001` (`bit_length = 255`, `log2(p) = 254.0000000`, `gcd(5, p - 1) = 1`).

## 1. Exact Step Map Construction (`135 + 12*35 = 555` field ops)

For `ConstantLength<2>`, the input state is `(nk, rho, 2^65)`. Because `gcd(5, p - 1) = 1`, `x -> x^5` is a bijection on `F_p`, with inverse `x -> x^e` where `e = 5^-1 mod (p - 1)`.

1. **Rounds 0 & 1 + `rc[2]` collapse (4 ops, down from 57 dense ops):**
   - Let `u = (nk + rc0[0])^5`, `v = (rho + rc0[1])^5`, and fixed `C0 = (2^65 + rc0[2])^5`.
   - After Round 0's MDS and `rc[1]`, `s1[k] = MDS[k][0]*u + MDS[k][1]*v + MDS[k][2]*C0 + rc1[k]` sweeps a 2D affine plane.
   - Because `MDS[1..2, 0..1]` is invertible mod `p`, there is a unique `(u0, v0)` satisfying `s1[1] = 0` and `s1[2] = 0`; set `alpha = s1[0](u0, v0)`.
   - Restrict the Pollard `rho` walk to the 1D affine line `s1[0] = alpha` through `(u0, v0)`. Along this line, `(u, v) = (u0 + t, v0 + dv*t)` with `dv = -MDS[0][0]/MDS[0][1]`, giving `s1 = (alpha, a*t, b*t)` with zero constant terms on lanes 1 and 2.
   - Applying Round 1's S-box yields `(alpha^5, a^5*t^5, b^5*t^5)`, which is affine in the single bijective variable `T = t^5`.
   - After Round 1's MDS, backward scale `d_after_r1`, and `rc[2]`, define `T' = w_raw[0]*T + c_raw[0]` (`w_raw[0] != 0`). Shifting into `T'` yields:
     - `s2[0] = T'` (`0` ops — register alias)
     - `s2[1] = w1*T' + c1` (`1 mul + 1 add = 2 ops`)
     - `s2[2] = w2*T' + c2` (`1 mul + 1 add = 2 ops`)
   - Because `T' <-> T <-> t <-> (u, v) <-> (nk, rho)` is a bijection from `F_p` onto a subset of size `p` of canonical Orchard inputs, any collision `H(T'_1) = H(T'_2)` with `T'_1 != T'_2` maps bijectively to two distinct canonical `(nk_1, rho_1) != (nk_2, rho_2)` in `[0, p)^2`.
2. **Round 2 (`24` ops) and Round 3 (`21` ops):**
   - Backward fifth-root column scaling sets row 0 of `M2_hat` and `M3_hat` to `[1, 1, 1]`.
   - R2: `9 muls (x^5) + 3 adds (row 0 + rc3[0]) + 6 muls + 6 adds (rows 1,2 + rc3[1,2]) = 24 ops`.
   - R3: `9 muls (x^5) + 2 adds (row 0) + 6 muls + 4 adds (rows 1,2) = 21 ops` (`sp_rc0[0]` is charged in partial round 0; partial-round constants on lanes 1 and 2 are pushed forward into `rc[60]`).
3. **Partial rounds `0..34` (`35 x 12 = 420` ops):**
   - Lanes 1 and 2 of each partial-round constant are pushed forward through `MDS` into `rc[60]`, leaving only `rc0[j]` on lane 0.
   - The MDS chain is factored right-to-left into `M_sp * M_pre` with `M_pre = block_diag(1, M2)` (commutes with `S_0` and leaves `[rc0[j], 0, 0]` unchanged), and `M_pre` for `j = 0` merges into `M3`. Backward fifth-root scaling on lane 0 sets `M_sp_hat[0][0] = 1`.
   - Each partial round: `1 add (rc0) + 3 muls (x^5) + (2 muls + 2 adds) (row 0) + (2 muls + 2 adds) (rows 1,2) = 12 ops`.
4. **Final full rounds 60, 61, 62 (`3 x 24 = 72` ops) and Round 63 (`14` ops):**
   - Backward fifth-root scaling sets row 0 of `M60_hat..M63_hat` to `[1, 1, 1]`.
   - R60..R62: `3 adds (rc) + 9 muls (x^5) + 2 adds (row 0) + 6 muls + 4 adds (rows 1,2) = 24 ops` each.
   - R63 (output coordinate 0 only): `3 adds (rc[63]) + 9 muls (x^5) + 2 adds (row 0) = 14 ops`.
5. **Inner-loop sum:** `4 + 24 + 21 + 420 + 72 + 14 = 555` field ops. Note: the output `out0` lies natively in `[0, p)`, so `T' = out0` requires zero modular reduction.

### Self-contained verification vector (`r = 35`, pinned `halo2_poseidon 0.2.0` constants)
- `T'` = `0x17268c6e42537ac1062f366e42e68ea04a09a6e64710caf0a40e929934cd81f0`
- Recovered `nk` = `0x2e7014493ede5f3c8ae5bf3418ccb9d0994f9f094320bbdf1d9c00cff40e5d6b` (`< p`)
- Recovered `rho` = `0xda6cb16cfd6bae6e5751f292912134649fae431f3fa8231210492399dea097c` (`< p`)
- `fast_step(T')` = `permute_ref((nk, rho, 2^65), 35)[0]` = `0x124f8731c697ff87c21e53babbb3df00f47ced147ace523dfd9fadbf7d12d63e` (and `20/20` random trials matched bit-for-bit).

## 2. Complete Finite Cost Budget (`orchard-field-ram-v2`)

| Component | Count |
| :--- | ---: |
| Hash step map (`135 + 12*35`) | `555` ops |
| Distinguished-point check (`AND` mask + branch-if-zero) | `2` ops |
| Step counter & cycle-abort (`inc` + `cmp MAX_STEPS` + branch) | `3` ops |
| **Total charged ops per step** | **`560`** ops |
| DP rate `theta = 2^-115`, `MAX_STEPS = 20 * 2^115` | `2^-115` |
| Distinct evaluations `k` (`p_target = 0.3902`) | `2^126.992202` |
| DP tail overshoot + abort waste multiplier | `1.0004919` |
| Expected DPs stored (`k * theta`) | `4073.9` |
| DP table (`8,192 x 64 B`, `+64.5σ` headroom vs overflow) | `524,288` B |
| Precomputed register/advice constants (`235 x 32 B`) | `7,520` B |
| Code, loop counters & working state (conservative) | `32,768` B |
| **Total memory** (`<= 1,048,576 B`) | **`564,576` B** (`log2 <= 19.10681`) |
| Memory penalty above 1 MiB | **`0.00000`** |
| Normalization `C(35)` | `951` |
| Raw `time_log2 = log2(k * 560 * tail_factor / 951)` | `126.2288934` |
| **Ceiling `time_log2` / normalized score** | **`126.22890`** |
| Previous frontier (`Jbenisek`, `r = 35`) | `126.23165` |
| **Improvement** | **`-0.00275` bits** |

## 3. Probability (`>= 0.39`), Non-Leading Terms & Limitations

- **Collision probability (heuristic):** Modeling the bijectively parameterized map `T' -> H(T')` on `F_p` as a random self-map gives collision probability `1 - exp(-k(k - 1) / (2p))`. At `k = sqrt(2 ln(1/(1 - 0.3902)) * p) ≈ 2^126.992202`, this exceeds `0.3902 > 0.39`.
- **Self-loops, DP abort & table overflow:** With `MAX_STEPS = 20 * 2^115`, the probability a trail fails to hit a DP within `MAX_STEPS` is `exp(-20) ≈ 2.06e-9`. The expected fraction of wasted steps from self-cycles of length `< 2^115` is bounded by `2^230 / p ≈ 2^-24`. Expected DP count is `4,074` vs. an `8,192`-slot table (`+64.5` standard deviations; overflow probability `< 10^-500`).
- **Offline preprocessing & recovery:** Computing `M_sp`, 54 fifth roots (`<= 380` muls each), and affine constants costs `< 100,000` primitive ops (`preprocessing_log2 <= 6.71634`). Final recovery of `(nk, rho)` uses 4 fifth roots + 2 reference hash checks (`< 2,000` ops, negligible vs. `k`).
- **DP table lookup/insert:** At most `8,192` DP entries; even linear/hash-table probing costs `< 2e6` ops total (negligible vs. `2^127` steps).
- **Limitations:** The random-mapping birthday heuristic is standard but unproven for the restricted 1D slice `s1[1] = s1[2] = 0`. Score sensitivity: `+1` op/step adds `~0.00258` bits at `r = 35`.
