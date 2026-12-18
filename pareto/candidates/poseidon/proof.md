# Orchard Poseidon `P128Pow5T3` Collision (`r = 23` and `r = 56`)

**Policy:** `orchard-field-ram-v2` / `hashsmash-orchard-tm-v1` (equal weight `1` per Pallas field add/sub/mul and 256-bit word op; `C(r) = 216 + 21*r`; 1 MiB free memory floor; minimum success probability `0.39`).

## 1. Core Construction: 4-Op Elimination of Rounds 0 & 1 (`132 + 12*r` ops)

For `ConstantLength<2>`, the input state is `(nk, rho, 2^65)`. Because Pallas satisfies `gcd(5, p - 1) = 1`, the S-box `x^5` is a bijection on `F_p`.

1. **Round 0 & Round 1 collapse (4 ops total, down from 57 dense ops):**

   * Parameterize post-Round-0 S-box outputs `(u, v) = ((nk + rc0[0])^5, (rho + rc0[1])^5)` with fixed `C0 = (2^65 + rc0[2])^5`.

   * After Round 0's MDS and `rc[1]`, `s1 = (s1_0, s1_1, s1_2)` sweeps a 2D affine plane.

   * Since the submatrix `MDS[1..2, 0..1]` is invertible over Pallas, solve `s1_1 = 0, s1_2 = 0` for the unique `(u0, v0)` and set `alpha = s1_0(u0, v0)`.

   * Restrict the Pollard `rho` walk to the 1D line `s1_0(u, v) = alpha` through `(u0, v0)`. Along this line, `s1 = (alpha, a*t, b*t)` has **zero constant terms** on lanes 1 and 2.

   * Applying Round 1's S-box yields `(alpha^5, a^5*t^5, b^5*t^5)`, which is affine in a single variable `T = t^5` (bijective on Pallas).

   * After Round 1's MDS, backward scale `d_after_r1`, and `rc[2]`, apply the affine shift `T' = w0*T + c0` so that `s2[0] = T'` directly (**0 ops**):

     * `s2[0] = T'`

     * `s2[1] = w1*T' + c1` (`1 mul + 1 add = 2 ops`)

     * `s2[2] = w2*T' + c2` (`1 mul + 1 add = 2 ops`)

2. **Backward fifth-root column scaling (Rounds 63 -> 2):**

   * At Round 63 (output coordinate 0 only), pick `d_in[j] = MDS[0][j]^(1/5)` so `M63_hat[0] = [1, 1, 1]` (**0 muls** for row 0, `11 ops` total).

   * Repeat backward for full rounds `62, 61, 60, 3, 2`, setting row 0 of every full-round MDS matrix to `[1, 1, 1]` (**`24 ops`** for R2, R60, R61, R62; **`21 ops`** for R3 since `sp_rc0[0]` is charged in partial round 0).

3. **Forward-pushed partial-round constants + sparse MDS (Rounds `0..r-1`):**

   * Push lanes 1 and 2 of each partial-round constant forward through `MDS` into `rc[60]`, leaving only `rc0[j]` on lane 0.

   * Factor the partial-round MDS chain into `M_sp = [[m00, v1, v2], [w1, 1, 0], [w2, 0, 1]]` and pull `d_in[0]` backward so `M_sp_hat[0][0] = 1`.

   * Each partial round costs `1 add + 3 muls (x^5) + (2 muls + 2 adds) + (2 muls + 2 adds) = 12 ops`.

Verified bit-for-bit against `verifier/poseidon.py:permute()` on the real Pallas constants (`halo2_poseidon 0.2.0`) for `r = 23, 34, 35, 54, 55, 56` (`5/5` random inputs each), plus `20/20` archived verification vectors each for `r = 23` and `r = 56` in `certificates/step_map_verification.json`.

## 2. Exact Finite Op & Memory Budget (`orchard-field-ram-v2`)

| Term | `r = 23` (`C = 699`) | `r = 56` (`C = 1392`) | 
| ----- | ----- | ----- | 
| Hash step map (`132 + 12*r`) | `408` ops | `804` ops | 
| Distinguished-point check (`AND` + branch) | `2` ops | `2` ops | 
| Total ops per step | **`410`** ops | **`806`** ops | 
| DP parameter `theta = 2^-d` | `2^-114` | `2^-114` | 
| Expected DPs stored (`p = 0.39005`) | `8146.1` | `8146.1` | 
| DP table (`8,192 x 64 B`) | `524,288` B | `524,288` B | 
| Constants (`32 B` each) | `5,600` B | `10,880` B | 
| Code & working state (conservative) | `32,768` B | `32,768` B | 
| **Total memory** (`<= 1,048,576 B`) | **`562,656` B** (`log2 = 19.10189`) | **`567,936` B** (`log2 = 19.11537`) | 
| Memory penalty above 1 MiB | **`0.00000`** | **`0.00000`** | 
| Raw `time_log2` (incl. tail & `1e-4` margin) | `126.22254` | `126.20390` | 
| **Ceiling `time_log2` / normalized score** | **`126.22254`** | **`126.20390`** | 
| Current leader | `126.23295` (`Jbenisek`) | `126.20598` (`0xplemonade`) | 
| **Improvement** | **`-0.01041` bits** | **`-0.00208` bits** | 

## 3. Success Probability (`>= 0.39`) & Non-Leading Terms

* Under the standard random-mapping heuristic on Pallas (`p = 0x4000...0001 ≈ 2^254`), the collision probability after `k` steps is `1 - exp(-k(k - 1)/(2p))`. Choosing `k = sqrt(2 ln(1 / (1 - 0.39005)) * p) ≈ 2^126.993` achieves `p >= 0.39005 > 0.39`.

* **DP tail waste:** Expected post-collision trail length is at most `2 / theta = 2^115` steps (`< 0.025%` of `k`), accounted explicitly via `tail_factor = 1.000244`.

* **Offline preprocessing & advice:** Computing `M_sp`, fifth roots, and `u0, v0, w1, w2, c1, c2` once costs `< 3.2e5` primitive ops (`preprocessing_log2 <= 8.45916` at r23, `7.80825` at r56).

* **Collision recovery:** Two fifth-root exponentiations in Pallas recover canonical `(nk, rho)` from `T'` (verified `< P` and matching `verifier/poseidon.py:permute()`).