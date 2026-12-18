# Orchard Poseidon `P128Pow5T3` Collision (`r = 35`, `poseidon-orchard-r35-prefix-v1`)

**Policy:** `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (weight `1` per Pallas field add/sub/mul and 256-bit word op; `C(35) = 216 + 21*35 = 951`; 1 MiB free memory floor; minimum success probability `0.39`).

## 1. Exact Step Map Construction (`135 + 12*35 = 555` field ops)

For `ConstantLength<2>`, the input state is `(nk, rho, 2^65)`. Because Pallas satisfies `gcd(5, p - 1) = 1`, `x -> x^5` is a bijection on `F_p`.

1. **Rounds 0 & 1 + `rc[2]` collapse (4 ops total, down from 57 dense ops):**
   - Parameterize post-Round-0 S-box outputs `(u, v) = ((nk + rc0[0])^5, (rho + rc0[1])^5)` with fixed `C0 = (2^65 + rc0[2])^5`.
   - After Round 0's MDS and `rc[1]`, `s1` sweeps a 2D affine plane. Because `MDS[1..2, 0..1]` is invertible over Pallas, solve `s1_1 = 0, s1_2 = 0` for the unique `(u0, v0)` and set `alpha = s1_0(u0, v0)`.
   - Restrict the Pollard `rho` walk to the 1D line `s1_0(u, v) = alpha` through `(u0, v0)`. Along this line, `s1 = (alpha, a*t, b*t)` has zero constant terms on lanes 1 and 2.
   - Round 1's S-box yields `(alpha^5, a^5*t^5, b^5*t^5)`, affine in `T = t^5` (bijective on Pallas).
   - After Round 1's MDS, backward scale `d_after_r1`, and `rc[2]`, shift `T' = w0*T + c0` so `s2 = (T', w1*T' + c1, w2*T' + c2)`: **2 muls + 2 adds = 4 ops**.
2. **Round 2 (24 ops) and Round 3 (21 ops):**
   - Backward fifth-root column scaling sets row 0 of `M2_hat` and `M3_hat` to `[1, 1, 1]`.
   - R2: `9 muls (x^5) + 3 adds (row 0 + rc3[0]) + 6 muls + 6 adds (rows 1,2 + rc3[1,2]) = 24 ops`.
   - R3: `9 muls (x^5) + 2 adds (row 0) + 6 muls + 4 adds (rows 1,2) = 21 ops` (`sp_rc0[0]` is charged in partial round 0; partial-round lane 1,2 constants are pushed forward into `rc[60]`).
3. **Partial rounds `0..34` (35 x 12 = 420 ops):**
   - Forward-push lanes 1, 2 of each partial-round constant through `MDS` into `rc[60]`, leaving only `rc0[j]` on lane 0.
   - Factor the MDS chain into sparse matrices `M_sp = [[m00, v1, v2], [w1, 1, 0], [w2, 0, 1]]` and pull `d_in[0]` backward so `M_sp_hat[0][0] = 1`.
   - Each partial round: `1 add (rc0) + 3 muls (x^5) + (2 muls + 2 adds) (row 0) + (2 muls + 2 adds) (rows 1,2) = 12 ops`.
4. **Final full rounds 60, 61, 62 (3 x 24 = 72 ops) and Round 63 (14 ops):**
   - Backward fifth-root scaling sets row 0 of `M60_hat..M63_hat` to `[1, 1, 1]`.
   - R60, R61, R62: `3 adds (rc) + 9 muls (x^5) + 2 adds (row 0) + 6 muls + 4 adds (rows 1,2) = 24 ops` each.
   - R63 (output coordinate 0 only): `3 adds (rc[63]) + 9 muls (x^5) + 2 adds (row 0) = 14 ops`.
5. **Sum:** `4 + 24 + 21 + 420 + 72 + 14 = 555` field ops. Verified bit-for-bit against `verifier/poseidon.py:permute()` on the pinned `halo2_poseidon 0.2.0` Pallas constants (`20/20` random inputs).

## 2. Exact Complete Budget (`orchard-field-ram-v2`)

| Term | Value |
| :--- | ---: |
| Hash step map (`135 + 12*35`) | `555` ops |
| Distinguished-point check (`AND` mask + branch) | `2` ops |
| Total ops per step | **`557`** ops |
| DP parameter `theta = 2^-115` | `2^-115` |
| Expected DPs stored (`p = 0.39005`) | `4072.9` |
| DP table (`8,192 x 64 B`, `+64.5σ` headroom vs overflow) | `524,288` B |
| Constants (`235 x 32 B`) | `7,520` B |
| Code & working state (conservative) | `32,768` B |
| **Total memory** (`<= 1,048,576 B`) | **`564,576` B** (`log2 = 19.10681`) |
| Memory penalty above 1 MiB | **`0.00000`** |
| Normalization `C(35)` | `951` |
| DP tail waste multiplier (`1 + 2 * 2^(115 - 127)`) | `1.000488` |
| Raw `time_log2` (incl. tail & `1e-5` margin) | `126.22079` |
| **Ceiling `time_log2` / normalized score** | **`126.22079`** |
| Previous frontier (`Jbenisek`, `r = 35`) | `126.23165` |
| **Improvement** | **`-0.01086` bits** |

## 3. Success Probability (`>= 0.39`) & Recovery

- Under the standard random-mapping heuristic on Pallas (`p = 0x4000...0001 ≈ 2^254`), `k = sqrt(2 ln(1/(1 - 0.39005)) * p) ≈ 2^126.992` distinct evaluations yield collision probability `1 - exp(-k(k-1)/(2p)) >= 0.39005 > 0.39`.
- Expected DPs stored is `4072.9`, leaving `+64.5` standard deviations below the `8,192`-slot table cap (`overflow probability < 10^-500`).
- Offline preprocessing (`M_sp`, fifth roots, `u0, v0, w1, w2, c1, c2`) costs `< 2.7e5` primitive ops (`preprocessing_log2 <= 8.1493`).
- Collision recovery takes two fifth-root exponentiations in Pallas to recover canonical `(nk, rho) < P` from `T'`, verified against `verifier/poseidon.py:permute()`.
