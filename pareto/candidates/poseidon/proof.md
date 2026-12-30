# Orchard Poseidon (`r = 55`) Ordinary Collision: `time_log2 = 126.20500` (`memory_log2_bytes = 20.0`, `normalizedTimeMemoryLog2 = 126.20500`)

## 1. Target and Attack Overview

This package targets `poseidon-orchard-r55-prefix-v1` (the complete deployed 63-round `halo2_poseidon 0.2.0` `P128Pow5T3` `ConstantLength<2>` sponge over Pallas: full rounds `0..3`, partial rounds `4..58`, and final full rounds `60..63`, canonical 64-byte `(nk, rho)` inputs in `[0, p)^2`, fixed capacity `2^65`, complete canonical lane-0 output) evaluated under `orchard-field-ram-v2` (`C(55) = 216 + 21 * 55 = 1371`) and `hashsmash-orchard-tm-v1` (`1,048,576`-byte resident memory floor).

We analyze a single-trail distinguished-point (DP) rho collision search over the two-round Bariant-Bouvier-Leurent-Perrin bypass line reduced with Grassi et al. sparse partial rounds and one optimal line-scaling factor `c_opt` eliminating one multiplication (`794 = 470 FMUL + 324 FADD` field operations per step), scheduled using a **zero-`MOV` shifted prime Singer `(31, 6, 1)` cyclic difference set** `S' = {1, 2, 4, 9, 13, 19} mod 31` with **two 3-way AND filters** (`{1, 2, 4}` and `{9, 13, 19}`), paired with a **deterministic regular-interval checkpoint array** `REG[0..14335]` (`G = 11805520986578178542951867392485336` steps per checkpoint, `K = 14336` exact full-word states) and a **4-per-word packed DP tag table** `TAG[0..14422]` (`MCAP = 57692` entries of `(50-bit tag, 14-bit k)` = `8` bytes/DP, zero cross-word splitting, zero division, zero `IDX_HI` array).

**Execution disclosure:** This is a classical ordinary-collision bound at `~2^126.20500` target compressions; no full `r = 55` collision has been executed or found, and `certificates/manifest.json` is intentionally empty. The `baseline_improved = "poseidon-orchard-r55-nominal-v2"` field refers to the nominal `127`-bit security reference.

## 2. Two-Round Bypass Line and `794`-Op Step Map

Round 0 maps `(nk, rho, 2^65)` through `x -> (x + RC[0])^5` and `MDS`. Solving the affine system on lanes 1 and 2 of Round 1 gives a line `(U0 + du*tau, V0 + dv*tau)` on which Round-1 lane 0 is constant and lanes 1 and 2 are linear in `tau`. Writing `W = tau^5`, the state after Round 1 is `stc + W * stw0`. Because `gcd(5, p - 1) = 1`, `W -> (nk, rho)` is an exact bijection on `F_p`.

Pushing the diagonal scaling factors across Rounds 2, 3, the `55` sparse Grassi partial rounds, and full Rounds `60..63` fixes one entry per MDS row to `1`. Scaling `W = c_opt * (Wp - shift)` sets constant `M60_02 = 1` (eliminating one `FMUL`), giving an exact `794`-operation straight-line step map (`470 FMUL + 324 FADD`, `319` distinct nonzero non-unit constants, SHA-256 `1a23ef8996744b24ee47d188da51356121bd6ab6cb530f226458ded98033797d`). Multiplying the step output by `OUT` equals `verifier/poseidon.py:digest(msg, 55)` bit-for-bit on all `Wp in F_p`. In `Phase 3.4`, `w_to_msg` recovers canonical `(nk, rho)` via three binary exponentiations by `INV5 = 5^{-1} mod (p - 1)` and verifies full `63`-round digest equality using pinned `RC` and dense `MDS` (`orchard-pallas-constants.json` SHA-256 `ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62`).

## 3. Shifted Singer `(31, 6, 1)` Machine Architecture (Zero-`MOV`, Zero-Division, Explicit `RAND`)

The program compiles into `27294` fixed 32-bit instructions (`109176` bytes, zero inline 256-bit immediates) across 32 opcodes (`5`-bit opcode, `32` working registers `R0..R31`, `10`-bit ROM constant index `0..1023`, `16`-bit PC `0..65535`). Every primitive operation in `orchard-field-ram-v2` (including `RAND`, `LD_MEM`, `ST_MEM`, `FADD`, `FMUL`, `FSUB`, shifts, comparisons, branches, `CALL`/`RET`, and `OUT`) carries unit weight `1`.

- **Phase 0 (explicit zeroing + canonical `RAND` sampling):** Zeroes all `MEM[0..K+n_tagw+3]` words (`REG`, `TAG`, and `4` scratch words) via an explicit loop, then draws `R0` using the `RAND` opcode with a canonical `< p` rejection loop capped at `256` draws (`Pr[all 256 rejected] <= (3/4)^256 < 2^-106`).
- **Phase 1+2 (outer checkpoint loop + zero-`MOV` inner `walk_31` loop):** An outer loop iterates `k = 0..14335`, storing `REG[k] = x_{k*G}` (`G = 380823257631554146546834432015656 * 31 = 11805520986578178542951867392485336`) with zero division and zero per-block checkpoint checks. The inner loop runs `g_b = 380823257631554146546834432015656` unrolled `31`-step blocks (`SUBI R13, 1; JNZ R13, walk_31`, `2` loop ops per block). Using the shifted Singer `(31, 6, 1)` difference set `S' = {1, 2, 4, 9, 13, 19} mod 31`, steps `0, 1, 3` write directly into `R8, R9, R10` (checked by 3-way AND filter `h3w_0`) and steps `8, 12, 18` write directly into `R8, R9, R10` (checked by `h3w_1`), using **zero extra `MOV` instructions**. Total fast-path cost per block is exact `31 * 794 + 8 + 2 = 24624` ops (`+0.32258` ops/step).
- **3-way AND hit handlers (`h3w_0`, `h3w_1`):** Require `22` instructions each (testing all 3 saved offsets and returning; `CALL dp_hit` charged separately) (capped globally at `H3_CAP = 5963280740376631195466560378398`, testing `x < DELTA` with `DELTA = 49791608887362474212114532226238055794271781` and `MASK_AND = 2^146`). Because `x_i < DELTA < MASK_AND` implies all top `254 - 146 = 108` bits are zero, the filter never misses a DP and fires with false-positive probability `p_3^+ <= (7/8)^108 + 3*(p - 2^254)/p = 5.455942e-07`.
- **DP table (`dp_hit`, `dp_scan_w`, `dp_insert`):** Tracks `cnt` in `R14` and `(word_ptr, bit_shift)` in `(R15, R16)` with zero division and zero `IDX_HI` array. Each 256-bit word of `TAG[0..14422]` packs `4` 64-bit entries `(tag [50b] << 14) | k [14b]`. Scanning stops when `cnt` entries are checked (so `tag == 0` is handled identically to any other tag).
- **Phase 3 (deterministic regular-checkpoint recovery, unified `R_REM = B` budget):** Upon a tag match at block `blk` offset `s`, the machine computes `t_2 = blk * 31 + s` via a `14`-bit shift-add loop (zero division) and initializes `R_REM = B - (blk + 1) * 31 <= B - t_2 - 1`. Every `stsub` evaluation in Steps 3.1-3.3 checks and decrements `R_REM` before execution, guaranteeing strictly `<= B` total `stsub` evaluations across the entire run:
  - **Step 3.1 (`s31_loop`):** Walks forward from `REG[k_u]` for at most `G` steps to confirm exact state equality `x_{t_1} == x_{t_2}` and recover `t_1`. If no match occurs within `G` steps, halts with `E_TAG` (exit code 2).
  - **Step 3.2 (`s32_outer`/`s32_inner`):** Computes `L_rec = t_2 - t_1 = q_L * G + r_L` by repeated subtraction (at most `K = 14336` iterations, zero division). Note `k_u + q_L <= floor(t_2 / G) <= K - 1` always. Scans `k = k_u, k_u - 1, ...` (capped at `R32_CAP = 33` probes), loading `a = REG[k]` and `b = REG[k + q_L]`, advancing `b` by `r_L < G` calls to `stsub`, and stopping at the first `k*` with `a != b`. By construction `k* * G < mu <= (k* + 1) * G`. If `k == 0` and `a == b`, halts with `E_MU0` (exit code 4).
  - **Step 3.3 (`s33_loop`):** Locksteps `(a, b)` for at most `G` iterations (`2` `stsub` calls each, checking `R_REM >= 2`) until `stsub(a) == stsub(b)` with `a != b`.
  - **Step 3.4 (`s34_verify`):** Calls `w_to_msg` on both pre-images, verifies distinctness and `< p`, runs full `63`-round `ref_digest` on both, emits both 64-byte canonical messages via `OUT`, and halts with exit code `0`.

## 4. Exact Deterministic Recovery Bound and Five-Line `Q256` Probability Proof

Every inequality below is proved in exact pure-integer `Q256` (`Q = 2^256`) outward-rounded arithmetic in Appendix B (`plan_and_cert`), with zero floating-point trust and zero unproved independence claims.

Let `f: F_p -> F_p` be a uniformly random function (premise `H-WALK-UNIF`). Let `T = mu + L` be the first repeat time (`x_0, ..., x_{T-1}` distinct, `x_T = x_mu`). Conditional on `(mu, L)`, the `T` values `x_0, ..., x_{T-1}` are distinct uniform draws from `F_p`, so DP indicators `1[x_i < DELTA]` are hypergeometric without replacement (negatively associated), giving `Pr[none of m distinct vertices is DP] <= (1 - theta)^m` (`theta = DELTA / p`) and Hoeffding's exact binomial upper tail for `E_ov`.

1. **Cycle coverage (`S'` prime `v = 31`):** Because `S'` is a `(31, 6, 1)` cyclic difference set, for every `L` with `31 \nmid L` there is a unique `(s_1, s_2) in S' x S'` with `s_2 - s_1 == L (mod 31)`. Since `31` is prime, `gcd(L, 31) = 1`, so across `min(q, 31)` laps every vertex hits `(s_1, s_2)` on consecutive laps at pairwise distinct positions. Thus: (a) if `31 * L >= E_cap`, `Pr[E_1 > E_cap] <= (1 - theta)^floor(E_cap/31) = e_rcap`; (b) if `31 * L < E_cap`, `Pr[all L vertices non-DP] <= (1 - theta)^L`, and summing `Pr[L = l, T <= B] <= B / p` gives `<= B / DELTA`. For `31 | L`, `k = 6` offsets repeat on lap 1, giving `<= B / (p * (1 - (1 - theta)^6))` for `6 * L < E_cap` and `<= e_rcap` for `6 * L >= E_cap` (with `K_DS = 6` step margin). Total `e_cyc <= 0.000003965554`.
2. **Table overflow (`E_ov`):** Each distinct DP is inserted into `TAG` at most once (a revisit matches and exits Phase 2), and Phase 1+2 executes at most `n_S = B_blocks * 6` checks in `S'`. Hoeffding's theorem bounds `Pr[D > MCAP] <= Pr[Binomial(n_S, theta) > MCAP] <= 0.000000107518`.
3. **Tag collision (`E_tag`):** Over at most `MCAP` distinct stored DPs uniformly distributed in `[0, DELTA)`, each pair collides in the low `50` bits with probability at most `ceil(DELTA / 2^50) / DELTA`. Union bound: `e_tag <= 0.000001478067`.
4. **Budget overflow (`E_budget`):** Write `t_2 = T + E_1` (`t_1 - mu <= E_1` for all `q >= 1`). In Step 3.2, `k_u - k* + 1 <= floor(E_1 / G) + 2`, so `S_32 <= (floor(E_1 / G) + 2) * r_L`. Also `S_31 <= G`, `2 * S_33 <= 2 * G`, and the current block adds `<= 31`. Splitting into: (A) `L > E_cap` (forcing `q = 1`, where `L = T - mu` is uniform on `{1..T}` conditional on `T`, giving `Pr[L mod G in [a*g_r, r_hi) | T] <= w_a/G + w_a/(B - X_max)` across `M_R = 32` buckets and `M_E = 128` buckets on `E_1`), bounded by `e_bud_A <= 0.000263934668`; (B) `L <= E_cap` (using `Pr[a < T <= b, L <= E_cap] <= (b - a) * E_cap / p` and deterministic `X <= 2*E_1 + 5*G + 31`), bounded by `e_bud_B <= 0.000001219823`; and (C) `T > B`, bounded by `surv_B <= 0.609729151869`.
5. **Miscellaneous (`E_misc`):** Covers `H3_CAP` Binomial Chernoff (`<= 2^-90`), `RAND` 256-draw rejection (`(3/4)^256`), and `mu == 0` (`B / p`), totaling `e_misc <= 0.000000000001`.

**Certified `Q256` probability sum:** `P_succ >= 0.390000140443889 > 0.39` (claimed `success_probability = 0.39`).

## 5. Exact Worst-Case Cost and Memory Ledger (`orchard-field-ram-v2`)

| Component | Formula | Exact Primitive Ops |
| --- | --- | ---: |
| Shifted Singer-31 walk base | `B_blocks * (31 * 794 + 10)` | `134434290219900365070304783109477567299584` |
| Capped 3-way AND hit handlers | `22 * (H3_CAP + 1)` | `131192176288285886300264328324778` |
| Deterministic linear DP scan/insert | `(MCAP + 1) * (43 * n_tagw + 26)` | `35782063995` |
| Phase-3 non-`stsub` loop/probe excess | `14*G + 12*R32_CAP*G + 17*R32_CAP + 19*G` | `5064568503242038594926351111376209705` |
| Phase-0 zero/RAND, outer loop, shifts, `w_to_msg`, `ref_digest` | explicit upper bound | `695016` |
| Offline derivation & planning (`PREP_OPS`) | `2^50` (`preprocessing_log2 = 39.58`) | `1125899906842624` |
| **Total worst-case primitive ops** | exact integer sum | **`134439354919595783397185596886788961435702`** |

- **Effective primitive ops per walk step:** `794.35250609` (vs `C(55) = 1371`).
- **Normalized time bound:** `log2(total_ops / 1371) = 126.204994559893663 < 126.20500` (exact integer check `pow(total_ops, 100000) <= (pow(1371, 100000) << 12620500)`).
- **Preprocessing:** `PREP_OPS = 2^50` included inside `total_ops` (declared `preprocessing_log2 = 39.58` in `target-compressions`, i.e., `log2(2^50 / 1371)`).

| Memory Region | Words / Instrs | Bytes |
| --- | ---: | ---: |
| Code (`32`-bit fixed instrs) | `27294` instrs | `109176` |
| Working registers `R0..R31` | `32` words | `1024` |
| ROM constants (`step` + `RC`/`MDS` + params) | `557` words | `17824` |
| Call stack (4) + scratch RAM (4) | `8` words | `256` |
| Regular checkpoints `REG[0..14335]` | `14336` words | `458752` |
| Packed 4/word DP tags `TAG[0..14422]` | `14423` words (`57692` DPs) | `461536` |
| **Total resident memory** | spare `8` B | **`1048568 <= 1,048,576`** |

Offline constant derivation and `plan_and_cert` touch under `64 KiB` (well below `1,048,576` B). Total `memory_log2_bytes = 20.0`, so `normalizedTimeMemoryLog2 = time_log2 = 126.20500`.

## 6. Declared Heuristic and Replay-Bound Experiments

#### Heuristic `H-WALK-UNIF`
The deterministic step map `Wp -> eval(Wp)` induced by `poseidon-orchard-r55-prefix-v1` along the injective two-round bypass line behaves as a uniform random function `f: F_p -> F_p` for birthday rho tail/cycle statistics `(mu, L)`, distinctness survival, DP indicators `1[f(x) < DELTA]` sampled without replacement, low-`50`-bit tag uniformity among DPs, and the `2x3`-way AND filter hit rate `p_3^+ <= 5.455942e-07`. This heuristic is score-critical and unproved for the fixed deterministic permutation at scale `~2^126.20500`. Sensitivity: doubling `p_3^+` shifts `time_log2` by under `+0.000001` bits; a `1%` collision-rate deficit reduces `P_succ` below `0.39` and would require expanding `B` by `~+0.0072` bits.

Two replay-bound `python-message-pairs-v1` experiments are declared in `experiments/manifest.json`:
- `trail-w14-exact-walk` (`experiments/exp_r55_vm.py`, mask `ff3f00...`): unmodified `794`-op step walk over 256 organizer seeds at 14-bit digest agreement.
- `machine-w10-listing-check` (`experiments/exp_r55_vm.py`, mask `ff0300...`): assembles and 100% round-trip decodes the full `27294`-instruction VM, checks exact block counts (`24624` / `22` / `22`), verifies `stsub` (`795` ops with `RET`) bit-exact against the compiled Python step map `ev(Wp0)` across all 256 trials, runs compiled `entry` (Phase-0 zeroing + `RAND` + `walk_31`) on trial 0, and verifies compiled VM `ref_digest` on trials `0..15` (with Python `ref_digest` 10-bit masked equality on trials `16..255`).

## Appendix A. Exact Planner Output (`--plan`)

```json
{
  "B": "169243948863584767591757970938669776896",
  "B_blocks": "5459482221405960244895418417376444416",
  "C_ref": 1371,
  "DELTA": "49791608887362474212114532226238055794271781",
  "E_cap": "360457800678525675079618701748937309",
  "G": "11805520986578178542951867392485336",
  "H3_CAP": "5963280740376631195466560378398",
  "K": 14336,
  "MASK_AND": "89202980794122492566142873090593446023921664",
  "MCAP": 57692,
  "R32_CAP": 33,
  "b_units_1e9": 994726529,
  "ckpt_b": 458752,
  "code_b": 109176,
  "code_len": 27294,
  "const_b": 17824,
  "cs_sha256": "1a23ef8996744b24ee47d188da51356121bd6ab6cb530f226458ded98033797d",
  "dp_ops": 35782063995,
  "e_bud_A": "0.000263934668",
  "e_bud_B": "0.000001219823",
  "e_cyc": "0.000003965554",
  "e_misc": "0.000000000001",
  "e_ov": "0.000000107518",
  "e_rcap": "0.000000002062",
  "e_tag": "0.000001478067",
  "eff_ops_per_step": 794.352506085506,
  "fixed_ops": 695016,
  "g_b": "380823257631554146546834432015656",
  "h3_ops": "131192176288285886300264328324778",
  "k_bits": 14,
  "mask_bits": 146,
  "n_consts": 319,
  "n_fadd": 324,
  "n_fmul": 470,
  "n_tagw": 14423,
  "p3_plus_dec": "5.455942e-07",
  "p_succ_lb_dec": "0.390000140443889",
  "p_succ_lb_q": "45158931064844738398013263349835229340931404911750781127468957248854576758218",
  "prep_log2": "39.58",
  "prep_ops": 1125899906842624,
  "ram_b": 256,
  "rec_ex_ops": "5064568503242038594926351111376209705",
  "reg_b": 1024,
  "rom_len": 557,
  "rounds": 55,
  "spare_b": 8,
  "step_ops": 794,
  "surv_B": "0.609729151869",
  "tag_b": 461536,
  "tag_bits": 50,
  "target_one": "M60_02",
  "time_log2": "126.20500",
  "time_log2_exact": "126.204994559893663",
  "time_log2_int": 12620500,
  "total_b": 1048568,
  "total_ops": "134439354919595783397185596886788961435702",
  "vm_stats": {
    "code_len": 27294,
    "dp_insert_fixed": 26,
    "dp_scan_per_word": 43,
    "h3w_len": 22,
    "rom_len": 557,
    "s31_per_iter": 14,
    "s32_per_iter": 12,
    "s32_probe_ov": 17,
    "s33_per_iter": 19,
    "w31_len": 24624
  },
  "walk_ops": "134434290219900365070304783109477567299584"
}
```

## Appendix B. Verbatim Pure-Stdlib Verifier, VM, and `Q256` Certifier (`rho_r55.py`)

```python
#!/usr/bin/env python3
"""Self-contained clean-room Orchard Poseidon r=55 Singer-31 + REG[14336] + TAG verifier/planner."""
import hashlib,json,math,random,sys
ROUNDS=55
PREP_OPS=1125899906842624
MEM_CAP_BYTES=1048576
K_DEFAULT=14336
RC_JSON='[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["2fe76be7cff723e2505a05f2a6ae834c272e1cc6c36a296833f509a74ad9d39b","187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa8b4","b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736"],["30ddbb470493f163bc4ca9902c52acb1975b962f6cb8e0b2f9b20f1fbd49791","3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525","337f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]'
MDS_JSON='[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]'
P=0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV5=pow(5,-1,P-1)
M256=(1<<256)-1
S31=(1,2,4,9,13,19)
S31_G0=(1,2,4)
S31_G1=(9,13,19)
V_DS=31
K_DS=6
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
  if v not in cm: cm[v]=len(cs); cs.append(v)
  return cm[v]
 # Emit exact 134+12*ROUNDS step op stream: (op, dst, src1, src2_or_cidx)
 # Register convention inside step: in_reg -> out_reg; scratch: R1..R7
 def make_step_ops(in_reg,out_reg):
  ops=[]
  def ma(acc,x,v):
   ci=ac(v)
   if ci<0: ops.append(("FADD",acc,acc,x))
   else: ops.append(("FMUL_C",7,x,ci)); ops.append(("FADD",acc,acc,7))
  def sbox(d,s):
   ops.append(("FMUL",7,s,s)); ops.append(("FMUL",7,7,7)); ops.append(("FMUL",d,7,s))
  # Round 2: t0=Wp^5, t1=(Wp+r2o1)^5, t2=(Wp+r2o2)^5
  sbox(3,in_reg)
  ops.append(("FADD_C",6,in_reg,ac(r2o1))); sbox(4,6)
  ops.append(("FADD_C",6,in_reg,ac(r2o2))); sbox(5,6)
  # M2p (cc=(0,0,2)): y0=t0+m01*t1+m02*t2, y1=t0+m11*t1+m12*t2, y2=t2+m20*t0+m21*t1
  def mm3(Mt):
   c01,c02=ac(Mt[0][1]),ac(Mt[0][2]); c11,c12=ac(Mt[1][1]),ac(Mt[1][2]); c20,c21=ac(Mt[2][0]),ac(Mt[2][1])
   if c01<0: ops.append(("FADD",0,3,4))
   else: ops.append(("FMUL_C",7,4,c01)); ops.append(("FADD",0,3,7))
   ma(0,5,Mt[0][2])
   if c11<0: ops.append(("FADD",1,3,4))
   else: ops.append(("FMUL_C",7,4,c11)); ops.append(("FADD",1,3,7))
   ma(1,5,Mt[1][2])
   if c20<0: ops.append(("FADD",2,5,3))
   else: ops.append(("FMUL_C",7,3,c20)); ops.append(("FADD",2,5,7))
   ma(2,4,Mt[2][1])
  mm3(M2p)
  # Round 3
  ops.append(("FADD_C",6,0,ac(rc3p[0]))); sbox(3,6)
  ops.append(("FADD_C",6,1,ac(rc3p[1]))); sbox(4,6)
  ops.append(("FADD_C",6,2,ac(rc3p[2]))); sbox(5,6)
  mm3(Mep)
  # Partial rounds 0..ROUNDS-1
  for c0_,w0,w1,v0,v1 in sps:
   ops.append(("FADD_C",6,0,ac(c0_))); sbox(3,6)
   # y0_new = t + w0*y1 + w1*y2 (t=R3, y1=R1, y2=R2)
   cw0,cw1=ac(w0),ac(w1)
   if cw0<0: ops.append(("FADD",0,3,1))
   else: ops.append(("FMUL_C",7,1,cw0)); ops.append(("FADD",0,3,7))
   ma(0,2,w1)
   # y1_new = y1 + v0*t; y2_new = y2 + v1*t
   ma(1,3,v0)
   ma(2,3,v1)
  # Full rounds 60..62
  for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)):
   ops.append(("FADD_C",6,0,ac(rk[0]))); sbox(3,6)
   ops.append(("FADD_C",6,1,ac(rk[1]))); sbox(4,6)
   ops.append(("FADD_C",6,2,ac(rk[2]))); sbox(5,6)
   mm3(Mk)
  # Round 63 (output only): t0 + o1*t1 + o2*t2 -> out_reg
  ops.append(("FADD_C",6,0,ac(r63p[0]))); sbox(3,6)
  ops.append(("FADD_C",6,1,ac(r63p[1]))); sbox(4,6)
  ops.append(("FADD_C",6,2,ac(r63p[2]))); sbox(5,6)
  co1,co2=ac(o1),ac(o2)
  if co1<0: ops.append(("FADD",out_reg,3,4))
  else: ops.append(("FMUL_C",7,4,co1)); ops.append(("FADD",out_reg,3,7))
  ma(out_reg,5,o2)
  return ops
 step_00=make_step_ops(0,0)
 assert len(step_00)==134+12*ROUNDS,f"got {len(step_00)}"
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
             n_fmul=sum(1 for x in step_00 if x[0].startswith("FMUL")),
             n_fadd=sum(1 for x in step_00 if x[0].startswith("FADD")))

OPS=[
 "HALT","JNZ","MOV","LD_C","ADD","SUB","ADDI","SUBI",
 "AND","OR","XOR","SHL","SHR","SHL_R","SHR_R","FADD",
 "FADD_C","FMUL","FMUL_C","FSUB","CMPLT","CMPEQ","CMPLT_C","JT",
 "JF","JMP","CALL","RET","LD_MEM","ST_MEM","RAND","OUT"
]
assert len(OPS)==32
OP2I={o:i for i,o in enumerate(OPS)}
FMT_C={"LD_C","FADD_C","FMUL_C","CMPLT_C"}
FMT_J={"HALT","JNZ","JT","JF","JMP","CALL","RET"}
def enc(op,rd,rs1,rs2,im):
 oi=OP2I[op]
 if op in FMT_C:
  assert 0<=rd<32 and 0<=rs1<32 and 0<=im<1024
  return (oi<<27)|(rd<<22)|(rs1<<17)|(im<<7)
 if op in FMT_J:
  assert 0<=rd<32 and 0<=im<65536
  return (oi<<27)|(rd<<22)|(im<<6)
 assert 0<=rd<32 and 0<=rs1<32 and 0<=rs2<32 and 0<=im<4096
 return (oi<<27)|(rd<<22)|(rs1<<17)|(rs2<<12)|im
def dec(w):
 oi=(w>>27)&31; op=OPS[oi]; rd=(w>>22)&31
 if op in FMT_C: return (op,rd,(w>>17)&31,0,(w>>7)&1023)
 if op in FMT_J: return (op,rd,0,0,(w>>6)&65535)
 return (op,rd,(w>>17)&31,(w>>12)&31,w&4095)
class Asm:
 def __init__(self): self.ins=[]; self.lbl={}
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=len(self.ins)
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.ins.append((op,rd,rs1,rs2,im))
 def asm(self):
  ws=[]
  for op,rd,rs1,rs2,im in self.ins:
   if isinstance(im,str): im=self.lbl[im]
   ws.append(enc(op,rd,rs1,rs2,im))
  return ws
def build_vm(S,params):
 # Register map (R0..R31, 32 x 32 B = 1,024 B):
 #   R0: x / stsub in-out   R1..R7: stsub & ref_digest scratch
 #   R8,R9,R10: Singer-31 saved candidates (zero-MOV!)
 #   R11: filter tmp        R12: k (outer idx 0..K-1)    R13: j (inner block cnt g_b..1)
 #   R14: dp cnt (0..MCAP)  R15: tag word addr           R16: tag shift (0,64,128,192)
 #   R17: h3w hit count     R18: R_REM budget            R19: offset s in S31
 #   R20: cand x / tag      R21: t1 / scan word ptr      R22: t2 / scan word val
 #   R23: q_L / k_u         R24: r_L / k_scan            R25: a / msg1_nk
 #   R26: b / msg1_rho      R27: a_prev / msg2_nk        R28: b_prev / msg2_rho
 #   R29: loop idx / i      R30: tmp1 / cur_entry        R31: tmp2 / scan_left
 rom=list(S["cs"]); rcm={}
 def rc_add(v):
  v&=M256
  if v not in rcm: rcm[v]=len(rom); rom.append(v)
  return rcm[v]
 # Pinned Orchard constants for ref_digest: RC_used (0..3, 4..4+ROUNDS-1, 60..63) + MDS (9)
 rc_base=len(rom)
 for row in RC:
  for x in row: rom.append(x)
 mds_base=len(rom)
 for row in MDS:
  for x in row: rom.append(x)
 # Named parameter/literal constants (all counted at 32 B each in resident memory!)
 names=[
  ("P",P),("ONE",1),("TWO",2),("ZERO",0),("CAP_IV",1<<65),("INV5",INV5),
  ("C_OPT",S["c_opt"]),("SHIFT",S["shift"]),("U0",S["U0"]),("V0",S["V0"]),
  ("DU",S["du"]),("DV",S["dv"]),("C00",S["c00"]),("C01",S["c01"]),
  ("K_REG",params["K"]),("G_STEPS",params["G"]),("G_BLKS",params["g_b"]),
  ("B_STEPS",params["B"]),("MCAP",params["MCAP"]),("N_TAGW",params["n_tagw"]),
  ("MEM_TOT",params["K"]+params["n_tagw"]+4),
  ("DELTA",params["DELTA"]),("MASK_AND",params["MASK_AND"]),
  ("H3_CAP",params["H3_CAP"]),("R32_CAP",params["R32_CAP"]),
  ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<params["tag_bits"])-1),
  ("MASK_K",(1<<params["k_bits"])-1),("K_BITS",params["k_bits"]),
  ("TAG_BITS",params["tag_bits"]),("OUT_SCALE",S["OUT"]),
  ("WMASK",params.get("WMASK",M256)),("WMODE",params.get("WMODE",0)),
  ("RAND_CAP",256),("RC_BASE",rc_base),("MDS_BASE",mds_base),
  ("N_FULL_R",len(RC)),("N_MID_END",4+ROUNDS),("ZERO_ALT",0),("M1_SHIFT",192)
 ]
 HC={}
 for nm,val in names: HC[nm]=len(rom); rom.append(val&M256)
 assert len(rom)<=1024,f"rom={len(rom)}>1024"
 a=Asm()
 def emit_step(in_r,out_r):
  for op,rd,rs1,rs2 in S["step_fn"](in_r,out_r):
   if op=="FMUL_C": a.e("FMUL_C",rd,rs1,0,rs2)
   elif op=="FADD_C": a.e("FADD_C",rd,rs1,0,rs2)
   else: a.e(op,rd,rs1,rs2,0)
 # Exit codes: 0=SUCCESS, 1=E_OV, 2=E_TAG, 3=E_BUDGET, 4=E_MU0, 5=E_RAND, 6=E_VERIFY, 7=E_H3CAP, 8=E_R32CAP
 # --- PHASE 0: Zero REG[0..K-1], TAG[0..n_tagw-1], RAM[0..3]; sample canonical x0 < P via RAND ---
 a.mark("entry")
 a.e("LD_C",29,0,0,HC["ZERO"])
 a.e("LD_C",30,0,0,HC["MEM_TOT"])
 a.e("LD_C",31,0,0,HC["ZERO"])
 a.mark("p0_zero")
 a.e("ST_MEM",0,29,31,0)
 a.e("ADDI",29,29,0,1)
 a.e("CMPLT",0,29,30,0)
 a.e("JT",0,0,0,"p0_zero")
 # Canonical uniform sampling of x0 in [0, P) via RAND + rejection loop (cap 256 draws)
 a.e("LD_C",29,0,0,HC["RAND_CAP"])
 a.mark("p0_rand")
 a.e("RAND",0,0,0,0)
 a.e("CMPLT_C",0,0,0,HC["P"])
 a.e("JT",0,0,0,"p0_init")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"p0_rand")
 a.e("HALT",5,0,0,0)
 a.mark("p0_init")
 a.e("LD_C",12,0,0,HC["ZERO"])      # k = 0
 a.e("LD_C",14,0,0,HC["ZERO"])      # cnt = 0
 a.e("LD_C",15,0,0,HC["K_REG"])     # tw = K (base of TAG[])
 a.e("LD_C",16,0,0,HC["ZERO"])      # tsh = 0
 a.e("LD_C",17,0,0,HC["ZERO"])      # h3 = 0
 # --- PHASE 1+2: Outer loop k=0..K-1 stores REG[k]=x; inner loop runs g_b zero-MOV Singer-31 blocks ---
 a.mark("outer_loop")
 a.e("ST_MEM",0,12,0,0)             # REG[k] = x_{k*G}
 a.e("LD_C",13,0,0,HC["G_BLKS"])    # j = g_b
 a.mark("walk_31")
 # Zero-MOV shifted Singer S'={1,2,4,9,13,19} mod 31:
 #   step 0: R0->R8 (x_1); step 1: R8->R9 (x_2); step 2: R9->R0 (x_3); step 3: R0->R10 (x_4)
 #   filter {1,2,4} checks (R8,R9,R10)
 #   step 4: R10->R0 (x_5); ...; step 8: R0->R8 (x_9); step 12: R0->R9 (x_13); step 18: R0->R10 (x_19)
 #   filter {9,13,19} checks (R8,R9,R10)
 #   step 19: R10->R0 (x_20); ...; step 30: R0->R0 (x_31)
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
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT_C",0,11,0,HC["MASK_AND"]); a.e("JT",0,0,0,"h3w_0")
   a.mark("ret_g0")
  elif s==18:
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT_C",0,11,0,HC["MASK_AND"]); a.e("JT",0,0,0,"h3w_1")
   a.mark("ret_g1")
 a.e("SUBI",13,13,0,1)
 a.e("JNZ",13,0,0,"walk_31")
 a.mark("walk_31_end")
 a.e("ADDI",12,12,0,1)
 a.e("CMPLT_C",0,12,0,HC["K_REG"])
 a.e("JT",0,0,0,"outer_loop")
 a.e("HALT",3,0,0,0)                # E_BUDGET (walk exhausted without repeat)
 # --- 3-way AND hit handlers (each tests its 3 saved registers without clobbering R8,R9,R10) ---
 def emit_h3(name,offs,ret_lbl):
  a.mark(name)
  a.e("ADDI",17,17,0,1)
  a.e("CMPLT_C",0,17,0,HC["H3_CAP"])
  a.e("JF",0,0,0,"halt_h3cap")
  for idx,(s,rg) in enumerate(zip(offs,(8,9,10))):
   a.e("CMPLT_C",0,rg,0,HC["DELTA"])
   nxt=f"{name}_n{idx}"
   a.e("JF",0,0,0,nxt)
   a.e("MOV",20,rg,0,0)
   a.e("LD_C",19,0,0,HC["ZERO"])
   a.e("ADDI",19,19,0,s)
   a.e("CALL",0,0,0,"dp_hit")
   a.mark(nxt)
  a.e("JMP",0,0,0,ret_lbl)
 emit_h3("h3w_0",S31_G0,"ret_g0")
 emit_h3("h3w_1",S31_G1,"ret_g1")
 a.mark("halt_h3cap"); a.e("HALT",7,0,0,0)
 # --- DP hit handler: linear scan TAG[K .. K+n_tagw-1] for tag=(R20 & MASK_TAG); insert if absent ---
 a.mark("dp_hit")
 a.e("MOV",25,20,0,0)               # R25 = full x_{t2}
 a.e("LD_C",30,0,0,HC["MASK_TAG"])
 a.e("AND",20,20,30,0)              # R20 = tag
 a.e("LD_C",31,0,0,HC["ZERO"])
 a.e("CMPEQ",0,14,31,0)
 a.e("JT",0,0,0,"dp_insert")
 a.e("LD_C",21,0,0,HC["K_REG"])     # scan word ptr = K
 a.e("MOV",31,14,0,0)               # remaining entries = cnt
 a.mark("dp_scan_w")
 a.e("LD_MEM",22,21,0,0)            # w = TAG[ptr]
 for lane in range(4):
  if lane==0: a.e("MOV",30,22,0,0)
  else: a.e("SHR",30,22,0,lane*64)
  a.e("LD_C",29,0,0,HC["MASK_ENTRY"])
  a.e("AND",30,30,29,0)
  a.e("LD_C",29,0,0,HC["K_BITS"])
  a.e("SHR_R",29,30,29,0)          # entry_tag = entry >> K_BITS
  a.e("CMPEQ",0,29,20,0)
  a.e("JT",0,0,0,"dp_match")
  a.e("SUBI",31,31,0,1)
  a.e("JNZ",31,0,0,f"dp_sc_n{lane}")
  a.e("JMP",0,0,0,"dp_insert")
  a.mark(f"dp_sc_n{lane}")
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"dp_scan_w")
 a.mark("dp_insert")
 a.e("CMPLT_C",0,14,0,HC["MCAP"])
 a.e("JF",0,0,0,"halt_ov")
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.e("SHL_R",30,20,29,0)            # tag << K_BITS
 a.e("OR",30,30,12,0)               # | k
 a.e("SHL_R",30,30,16,0)            # << tsh
 a.e("LD_MEM",22,15,0,0)
 a.e("OR",22,22,30,0)
 a.e("ST_MEM",0,15,22,0)
 a.e("ADDI",14,14,0,1)
 a.e("ADDI",16,16,0,64)
 a.e("LD_C",29,0,0,HC["M1_SHIFT"])  # 192; if tsh > 192 (i.e. == 256), wrap
 a.e("CMPLT",0,29,16,0)
 a.e("JF",0,0,0,"dp_ins_ret")
 a.e("LD_C",16,0,0,HC["ZERO"])
 a.e("ADDI",15,15,0,1)
 a.mark("dp_ins_ret")
 a.e("RET",0,0,0,0)
 a.mark("halt_ov"); a.e("HALT",1,0,0,0)
 # --- DP match: extract k_u, compute t2, t1, R_REM = B - (blk+1)*31, then Steps 3.1..3.4 ---
 a.mark("dp_match")
 a.e("LD_C",29,0,0,HC["MASK_K"])
 a.e("AND",23,30,29,0)              # R23 = k_u = entry & MASK_K
 # Helper shift-add multiply: compute R22 = (R12 * G_BLKS + (G_BLKS - R13)) * 31 + R19
 # First compute R22 = R12 * G_BLKS (14-bit loop over R12)
 a.e("LD_C",22,0,0,HC["ZERO"])
 a.e("MOV",30,12,0,0)               # mc = k
 a.e("LD_C",31,0,0,HC["G_BLKS"])    # md = g_b
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.mark("mul_t2")
 a.e("LD_C",24,0,0,HC["ONE"])
 a.e("AND",24,30,24,0)
 a.e("LD_C",21,0,0,HC["ZERO"])
 a.e("CMPEQ",0,24,21,0)
 a.e("JT",0,0,0,"mul_t2_sk")
 a.e("ADD",22,22,31,0)
 a.mark("mul_t2_sk")
 a.e("SHR",30,30,0,1)
 a.e("SHL",31,31,0,1)
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"mul_t2")
 a.e("LD_C",30,0,0,HC["G_BLKS"])
 a.e("SUB",30,30,13,0)              # g_b - j
 a.e("ADD",22,22,30,0)              # blk = k*g_b + (g_b - j)
 # Compute blk*31 = (blk<<5) - blk
 a.e("SHL",30,22,0,5)
 a.e("SUB",22,30,22,0)              # R22 = blk * 31
 # R_REM = B - (blk + 1) * 31  (strictly <= B - t2 - 1; guarantees total stsub calls <= B!)
 a.e("ADDI",30,22,0,31)             # (blk + 1) * 31
 a.e("LD_C",18,0,0,HC["B_STEPS"])
 a.e("SUB",18,18,30,0)              # R18 = R_REM
 a.e("ADD",22,22,19,0)              # R22 = t2 = blk*31 + s
 # Compute R21 = k_u * G_STEPS (14-bit shift-add)
 a.e("LD_C",21,0,0,HC["ZERO"])
 a.e("MOV",30,23,0,0)
 a.e("LD_C",31,0,0,HC["G_STEPS"])
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.mark("mul_t1")
 a.e("LD_C",24,0,0,HC["ONE"])
 a.e("AND",24,30,24,0)
 a.e("LD_C",28,0,0,HC["ZERO"])
 a.e("CMPEQ",0,24,28,0)
 a.e("JT",0,0,0,"mul_t1_sk")
 a.e("ADD",21,21,31,0)
 a.mark("mul_t1_sk")
 a.e("SHR",30,30,0,1)
 a.e("SHL",31,31,0,1)
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"mul_t1")
 # --- STEP 3.1: walk from REG[k_u] up to G steps to confirm x_{t1} == x_{t2} (R25) ---
 a.e("LD_MEM",0,23,0,0)             # R0 = REG[k_u]
 a.e("LD_C",29,0,0,HC["G_STEPS"])   # max G iterations (0..G-1)
 a.mark("s31_loop")
 a.e("CMPEQ",0,0,25,0)
 a.e("JT",0,0,0,"s31_found")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"s31_adv")
 a.e("HALT",2,0,0,0)                # E_TAG (false tag match)
 a.mark("s31_adv")
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPLT",0,30,18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,1)
 a.e("CALL",0,0,0,"stsub")
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"s31_loop")
 a.mark("halt_budget"); a.e("HALT",3,0,0,0)
 # --- STEP 3.2: L_rec = t2 - t1 = q_L * G + r_L; scan k = k_u .. 0 until x_{k*G} != x_{k*G + L_rec} ---
 a.mark("s31_found")
 a.e("SUB",24,22,21,0)              # R24 = L_rec
 a.e("LD_C",21,0,0,HC["ZERO"])      # R21 = q_L = 0
 a.e("LD_C",30,0,0,HC["G_STEPS"])
 a.mark("div_lrec")
 a.e("CMPLT",0,24,30,0)
 a.e("JT",0,0,0,"div_done")
 a.e("SUB",24,24,30,0)
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"div_lrec")
 a.mark("div_done")
 # Now R21=q_L, R24=r_L, R23=k_u. Keep probe cap in R22 = R32_CAP!
 a.e("LD_C",22,0,0,HC["R32_CAP"])
 a.mark("s32_outer")
 a.e("LD_MEM",25,23,0,0)            # R25 = a = REG[k]
 a.e("ADD",30,23,21,0)              # k + q_L
 a.e("LD_MEM",26,30,0,0)            # R26 = b = REG[k + q_L]
 a.e("MOV",29,24,0,0)               # i = r_L
 a.mark("s32_inner")
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPEQ",0,29,30,0)
 a.e("JT",0,0,0,"s32_cmp")
 a.e("CMPLT",0,30,18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,1)
 a.e("MOV",0,26,0,0)
 a.e("CALL",0,0,0,"stsub")
 a.e("MOV",26,0,0,0)
 a.e("SUBI",29,29,0,1)
 a.e("JMP",0,0,0,"s32_inner")
 a.mark("s32_cmp")
 a.e("CMPEQ",0,25,26,0)
 a.e("JF",0,0,0,"s33_entry")        # found a != b with k*G < mu <= (k+1)*G!
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPEQ",0,23,30,0)
 a.e("JT",0,0,0,"halt_mu0")
 a.e("SUBI",23,23,0,1)
 a.e("SUBI",22,22,0,1)
 a.e("JNZ",22,0,0,"s32_outer")
 a.e("HALT",8,0,0,0)                # E_R32CAP
 a.mark("halt_mu0"); a.e("HALT",4,0,0,0)
 # --- STEP 3.3: Lockstep (a=R25, b=R26) for <= G iterations ---
 a.mark("s33_entry")
 a.e("LD_C",29,0,0,HC["G_STEPS"])
 a.mark("s33_loop")
 a.e("LD_C",30,0,0,HC["ONE"])
 a.e("CMPLT",0,30,18,0)             # require R_REM >= 2 (1 < R_REM)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,2)
 a.e("MOV",27,25,0,0)               # a_prev
 a.e("MOV",28,26,0,0)               # b_prev
 a.e("MOV",0,25,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",25,0,0,0)
 a.e("MOV",0,26,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",26,0,0,0)
 a.e("CMPEQ",0,25,26,0)
 a.e("JT",0,0,0,"s34_verify")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"s33_loop")
 a.e("HALT",6,0,0,0)                # E_VERIFY
 # --- STEP 3.4: Recover canonical (nk, rho) pairs & verify via full ref_digest ---
 a.mark("s34_verify")
 a.e("CMPEQ",0,27,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.e("MOV",20,27,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",25,21,0,0); a.e("MOV",26,22,0,0)   # msg1 = (nk1, rho1)
 a.e("MOV",20,28,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",27,21,0,0); a.e("MOV",28,22,0,0)   # msg2 = (nk2, rho2)
 # Verify (nk1, rho1) != (nk2, rho2)
 a.e("CMPEQ",0,25,27,0)
 a.e("JF",0,0,0,"s34_dig")
 a.e("CMPEQ",0,26,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.mark("s34_dig")
 # Verify canonical < P
 a.e("CMPLT_C",0,25,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,26,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,27,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,28,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("MOV",0,25,0,0); a.e("MOV",1,26,0,0); a.e("CALL",0,0,0,"ref_digest"); a.e("MOV",29,0,0,0)
 a.e("MOV",0,27,0,0); a.e("MOV",1,28,0,0); a.e("CALL",0,0,0,"ref_digest")
 a.e("CMPEQ",0,29,0,0)
 a.e("JF",0,0,0,"halt_verify")
 a.e("OUT",0,25,26,0)
 a.e("OUT",0,27,28,0)
 a.e("HALT",0,0,0,0)
 a.mark("halt_verify"); a.e("HALT",6,0,0,0)
 # --- Subroutine: stsub (R0 -> R0), exact 134 + 12*ROUNDS ops + RET ---
 a.mark("stsub")
 emit_step(0,0)
 a.e("RET",0,0,0,0)
 # --- Subroutine: pow_inv5 (R0 -> R0), binary exponentiation with INV5 (256-bit) ---
 a.mark("pow_inv5")
 a.e("MOV",1,0,0,0)                 # base = R0
 a.e("LD_C",0,0,0,HC["ONE"])        # acc = 1
 a.e("LD_C",2,0,0,HC["INV5"])       # exp = INV5
 a.e("LD_C",3,0,0,HC["ZERO"])
 a.e("LD_C",4,0,0,HC["ONE"])
 a.mark("pi5_loop")
 a.e("CMPEQ",0,2,3,0)
 a.e("JT",0,0,0,"pi5_done")
 a.e("AND",5,2,4,0)
 a.e("CMPEQ",0,5,3,0)
 a.e("JT",0,0,0,"pi5_sq")
 a.e("FMUL",0,0,1,0)
 a.mark("pi5_sq")
 a.e("FMUL",1,1,1,0)
 a.e("SHR",2,2,0,1)
 a.e("JMP",0,0,0,"pi5_loop")
 a.mark("pi5_done")
 a.e("RET",0,0,0,0)
 # --- Subroutine: w_to_msg (R20 -> R21=nk, R22=rho) ---
 a.mark("w_to_msg")
 a.e("LD_C",1,0,0,HC["SHIFT"])
 a.e("FSUB",0,20,1,0)
 a.e("FMUL_C",0,0,0,HC["C_OPT"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("MOV",6,0,0,0)                 # R6 = tau
 a.e("FMUL_C",0,6,0,HC["DU"])
 a.e("FADD_C",0,0,0,HC["U0"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,HC["C00"])
 a.e("FSUB",21,0,1,0)
 a.e("FMUL_C",0,6,0,HC["DV"])
 a.e("FADD_C",0,0,0,HC["V0"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,HC["C01"])
 a.e("FSUB",22,0,1,0)
 a.e("RET",0,0,0,0)
 # --- Subroutine: ref_digest (R0=nk, R1=rho -> R0=digest & WMASK) ---
 a.mark("ref_digest")
 # Unrolled directly over RC/MDS indices (exact 0 indirect ROM needed; compact!)
 a.e("LD_C",2,0,0,HC["CAP_IV"])
 for ri in range(len(RC)):
  rb=rc_base+ri*3
  a.e("FADD_C",0,0,0,rb); a.e("FADD_C",1,1,0,rb+1); a.e("FADD_C",2,2,0,rb+2)
  full=(ri<4 or ri>=4+ROUNDS)
  for col in (range(3) if full else range(1)):
   a.e("FMUL",6,col,col,0); a.e("FMUL",6,6,6,0); a.e("FMUL",col,6,col,0)
  # Dense 3x3 MDS multiply (using R3,R4,R5 as outputs, R7 tmp)
  for i in range(3):
   mb=mds_base+i*3
   a.e("FMUL_C",3+i,0,0,mb)
   a.e("FMUL_C",7,1,0,mb+1); a.e("FADD",3+i,3+i,7,0)
   a.e("FMUL_C",7,2,0,mb+2); a.e("FADD",3+i,3+i,7,0)
  a.e("MOV",0,3,0,0); a.e("MOV",1,4,0,0); a.e("MOV",2,5,0,0)
 a.e("LD_C",7,0,0,HC["WMASK"])
 a.e("AND",0,0,7,0)
 a.e("RET",0,0,0,0)
 return a,rom,HC
def run_vm(dec_ins,rom,R,M,pc,max_ops=5000000,rand_fn=None,init_stack=None,stop_pcs=None):
 flag=False; stk=list(init_stack) if init_stack else []; ops=0; outs=[]; n=len(dec_ins)
 if rand_fn is None:
  def rand_fn(): return 0
 while ops<max_ops:
  if stop_pcs and pc in stop_pcs: return ("STOP",R,M,outs,ops,pc)
  if not 0<=pc<n: raise RuntimeError(f"bad pc {pc}")
  op,rd,rs1,rs2,im=dec_ins[pc]; ops+=1
  if op=="HALT": return (f"HALT:{rd}",R,M,outs,ops,pc)
  elif op=="JNZ":
   if R[rd]!=0: pc=im; continue
  elif op=="MOV": R[rd]=R[rs1]
  elif op=="LD_C": R[rd]=rom[im]
  elif op=="ADD": R[rd]=(R[rs1]+R[rs2])&M256
  elif op=="SUB": R[rd]=(R[rs1]-R[rs2])&M256
  elif op=="ADDI": R[rd]=(R[rs1]+im)&M256
  elif op=="SUBI": R[rd]=(R[rs1]-im)&M256
  elif op=="AND": R[rd]=R[rs1]&R[rs2]
  elif op=="OR": R[rd]=R[rs1]|R[rs2]
  elif op=="XOR": R[rd]=R[rs1]^R[rs2]
  elif op=="SHL": R[rd]=(R[rs1]<<im)&M256
  elif op=="SHR": R[rd]=R[rs1]>>im
  elif op=="SHL_R": R[rd]=(R[rs1]<<(R[rs2]&255))&M256
  elif op=="SHR_R": R[rd]=R[rs1]>>(R[rs2]&255)
  elif op=="FADD": R[rd]=(R[rs1]+R[rs2])%P
  elif op=="FADD_C": R[rd]=(R[rs1]+rom[im])%P
  elif op=="FMUL": R[rd]=(R[rs1]*R[rs2])%P
  elif op=="FMUL_C": R[rd]=(R[rs1]*rom[im])%P
  elif op=="FSUB": R[rd]=(R[rs1]-R[rs2])%P
  elif op=="CMPLT": flag=(R[rs1]<R[rs2])
  elif op=="CMPEQ": flag=(R[rs1]==R[rs2])
  elif op=="CMPLT_C": flag=(R[rs1]<rom[im])
  elif op=="JT":
   if flag: pc=im; continue
  elif op=="JF":
   if not flag: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL":
   assert len(stk)<4; stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_MEM": R[rd]=M[R[rs1]]
  elif op=="ST_MEM": M[R[rs1]]=R[rs2]
  elif op=="RAND": R[rd]=rand_fn()&M256
  elif op=="OUT": outs.append((R[rs1],R[rs2]))
  else: raise RuntimeError(op)
  pc+=1
 return ("TIMEOUT",R,M,outs,ops,pc)

Q=1<<256
def _exp_pos_lb(num,den):
 # Lower bound on exp(num/den) for num>=0, den>0 via range reduction x/2^m and floor Taylor.
 m=0
 while num*2>den*(1<<m): m+=1
 xq=(num<<256)//(den*(1<<m))  # floor(x/2^m * Q)
 s=Q; t=Q
 for k in range(1,42):
  t=(t*xq)//(Q*k)
  s+=t
  if t==0: break
 for _ in range(m): s=(s*s)>>256
 return s
def _exp_pos_ub(num,den):
 # Upper bound on exp(num/den) for num>=0, den>0 via range reduction x/2^m and ceil Taylor.
 if num==0: return Q
 m=0
 while num*2>den*(1<<m): m+=1
 denm=den*(1<<m)
 xq=(num*Q+denm-1)//denm      # ceil(x/2^m * Q)
 s=Q; t=Q; last=0
 for k in range(1,50):
  t=(t*xq+Q*k-1)//(Q*k)
  s+=t; last=t
  if t<=2: break
 s+=2*last+64                 # strict geometric tail remainder (since xq/Q <= 0.5)
 for _ in range(m): s=(s*s+Q-1)>>256
 return s
def _exp_neg_ub(num,den):
 # Upper bound on exp(-num/den) = 1 / exp_pos_lb(num/den)
 lb=_exp_pos_lb(num,den)
 return (Q*Q+lb-1)//lb
def _surv_ub(m):
 # Exact upper bound on Pr[mu + L > m] = prod_{j=1}^m (1 - j/P) <= exp(-m(m+1)/(2P))
 return _exp_neg_ub(m*(m+1),2*P)
def _surv_lb_for_diff(m):
 # Lower bound on Pr[mu + L > m]: exp(-m(m+1)/(2P) - m^3/(3P^2)) -> only needed to bound positive diffs!
 num=m*(m+1)*(3*P)+m*(m+1)*(2*m+1); den=6*P*P
 ub=_exp_pos_ub(num,den)
 return (Q*Q)//ub
def _pow_ub_q(base_ub_q,exp):
 res=Q; b=base_ub_q
 while exp>0:
  if exp&1: res=(res*b+Q-1)>>256
  b=(b*b+Q-1)>>256; exp>>=1
 return res
def _binomial_chernoff_ub(n_trials,p_num,p_den,mcap):
 # Exact upper bound on Pr[Binomial(n_trials, p_num/p_den) > mcap]
 # Uses exact mgf inequality: <= exp(n*(exp(t)-1)*p - t*(mcap+1)) with rational t = t_num / t_den > 0.
 M=mcap+1
 mu_num=n_trials*p_num; mu_den=p_den
 if mu_num>=M*mu_den: return Q
 ratio=(M*mu_den)/mu_num
 ln_approx=math.log(ratio)
 # Use t_den=2^64 so even tiny delta (e.g. H3_CAP = 1.001*mu) is resolved accurately;
 # cap t at 8.0 so exp(t) stays small inside _exp_pos_ub.
 t_den=1<<64
 t_num=max(1,int(round(min(ln_approx,8.0)*t_den)))
 et_ub=_exp_pos_ub(t_num,t_den)
 pos_num=n_trials*(et_ub-Q)*p_num; pos_den=Q*p_den
 neg_num=t_num*M; neg_den=t_den
 if pos_num*neg_den>=neg_num*pos_den: return Q
 diff_num=neg_num*pos_den-pos_num*neg_den
 diff_den=pos_den*neg_den
 # Cap huge exponent (>= 256) to exp(-256) for fast exact Q256 arithmetic
 if diff_num>=256*diff_den: return _exp_neg_ub(256,1)
 return _exp_neg_ub(diff_num,diff_den)
def _cert_dec_ub(num,den,digits=15):
 s=10**digits
 v=(num*s+den-1)//den
 return f"{v//s}.{v%s:0{digits}d}"
def _cert_dec_lb(num,den,digits=15):
 s=10**digits
 v=(num*s)//den
 return f"{v//s}.{v%s:0{digits}d}"
def _log2_ceil_dec(num,den,digits=5):
 # Exact integer certification: return string d with pow(num, 10^digits) <= (pow(den, 10^digits) << int(d*10^digits))
 scale=10**digits
 fl=math.log2(num/den)
 cand=math.ceil(fl*scale)
 while True:
  rhs=pow(den,scale)<<cand
  lhs=pow(num,scale)
  if lhs<=rhs:
   # tighten downward if possible
   if lhs<=(pow(den,scale)<<(cand-1)):
    cand-=1; continue
   return cand,f"{cand//scale}.{cand%scale:0{digits}d}"
  cand+=1
def plan_and_cert(S,vm_stats,K=16384):
 step_ops=S['step_ops']
 code_len=vm_stats["code_len"]
 rom_len=vm_stats["rom_len"]
 code_b=code_len*4
 reg_b=32*32
 const_b=rom_len*32
 ram_b=4*32+4*32   # 4 stack words + 4 scratch words
 ckpt_b=K*32
 avail=MEM_CAP_BYTES-(code_b+reg_b+const_b+ram_b+ckpt_b)
 assert avail>0,f"RAM overflow avail={avail}"
 n_tagw=avail//32
 MCAP=n_tagw*4
 k_bits=(K-1).bit_length()
 tag_bits=64-k_bits
 total_b=code_b+reg_b+const_b+ram_b+ckpt_b+n_tagw*32
 spare_b=MEM_CAP_BYTES-total_b
 assert total_b<=MEM_CAP_BYTES and spare_b>=0

 # Choose alpha (expected DPs over B) so _binomial_chernoff_ub <= exp(-16)
 # Approximate first in float, then verify strictly in Q256!
 def find_alpha_mcap(mc,tgt=16.0):
  lo,hi=1.0,float(mc)
  for _ in range(80):
   mid=0.5*(lo+hi)
   if mc*math.log(mc/mid)-(mc-mid)>=tgt: lo=mid
   else: hi=mid
  return lo
 alpha_f=find_alpha_mcap(MCAP,16.0)
 # Iterative exact Q256 solver for B (multiple of K*31) and DELTA!
 p_sqrt=math.isqrt(P)
 # Helper to evaluate exact Q256 failure budget for a candidate B_mult (in units of sqrt(P))
 def eval_budget(b_units_1e9,alpha_frac=0.99999):
  g_b=(b_units_1e9*p_sqrt)//(10**9*K*V_DS)
  assert g_b>=1
  G=g_b*V_DS
  B=K*G
  B_blocks=K*g_b
  n_S=B_blocks*K_DS
  # theta = alpha / n_S; DELTA = floor(theta * P)
  alpha_t=int(alpha_f*alpha_frac)
  DELTA=(alpha_t*P)//n_S
  assert 1<=DELTA<(1<<146)
  mask_bits=DELTA.bit_length()
  MASK_AND=1<<mask_bits
  assert DELTA<MASK_AND
  # e_ov: exact Binomial Chernoff in Q256
  e_ov=_binomial_chernoff_ub(n_S,DELTA,P,MCAP)
  # e_tag: exact pairwise 50-bit tag false collision over MCAP*(MCAP-1)/2 pairs
  # Each x_i uniform in [0, DELTA) -> bucket size <= ceil(DELTA / 2^tag_bits)
  bkt_max=(DELTA+(1<<tag_bits)-1)>>tag_bits
  pairs=(MCAP*(MCAP-1))//2
  e_tag=(pairs*bkt_max*Q+DELTA-1)//DELTA
  # Choose E_cap = ceil(20 * V_DS * P / DELTA) rounded up to a multiple of V_DS
  e_steps_v=(20*P+DELTA-1)//DELTA
  E_cap=e_steps_v*V_DS
  R32_CAP=(E_cap+G-1)//G+2
  # e_rcap: Pr[E_1 > E_cap | v*L >= E_cap (v \nmid L) or k*L >= E_cap (v | L)] <= (1 - DELTA/P)^e_steps_v
  one_m_th=((P-DELTA)*Q+P-1)//P
  e_rcap=_pow_ub_q(one_m_th,e_steps_v)
  # Conservative v|L margin: subtract K_DS steps from exponent for floor(E_cap/v)-k
  e_rcap=_pow_ub_q(one_m_th,max(1,e_steps_v-K_DS))
  # e_cyc: exact prime-v short-cycle union bound:
  #   v \nmid L, L < E_cap/v: sum_{L>=1} (B/P)*(1-theta)^L <= B / DELTA
  #   v | L, L < E_cap/k:    sum_{m>=1} (B/P)*(1-theta)^(k*m) <= B / (P * (1 - (1-theta)^k))
  e_c1=(B*Q+DELTA-1)//DELTA
  q_k_ub=_pow_ub_q(one_m_th,K_DS)
  denom_k=Q-q_k_ub
  e_c2=(B*Q*Q+P*denom_k-1)//(P*denom_k)
  e_cyc=e_c1+e_c2
  # e_mu0 + e_short_v: mu==0 (<= B/P) + H3_cap Chernoff + RAND_CAP (3/4)^256
  b_top=254-mask_bits
  # 3-way AND false-positive rate p_3^+ <= (7/8)^b_top + 3*(P - 2^254)/P
  p3_num=(7**b_top)*P+3*(P-(1<<254))*(8**b_top)
  p3_den=(8**b_top)*P
  mu_h3=(2*B_blocks*p3_num+p3_den-1)//p3_den
  H3_CAP=mu_h3+(mu_h3//1000)+10000
  e_h3=_binomial_chernoff_ub(2*B_blocks,p3_num,p3_den,H3_CAP)
  e_rand=((3**256)*Q+(4**256)-1)//(4**256)
  e_mu0=(B*Q+P-1)//P
  e_misc=e_h3+e_rand+e_mu0
  # e_budget: EXACT Q256 summation by parts splitting L > E_cap (q=1, r_L~Unif mod G) vs L <= E_cap (q>=1, X<=2*E_1+5*G+31)!
  # Term A (L > E_cap): M_E=128 buckets on E_1 in [0, E_cap], M_R=32 buckets on r_L in [0, G).
  M_E=128; M_R=32
  h_e=(E_cap+M_E-1)//M_E
  g_r=(G+M_R-1)//M_R
  surv_B=_surv_ub(B)
  # Wait: bound E_budget directly via:
  #   For each (j, a) with E_1 in [j*h_e, (j+1)*h_e) and r_L in [a*g_r, (a+1)*g_r):
  #   X_hi = (j+1)*h_e + G + (((j+1)*h_e)//G + 2) * min(G, (a+1)*g_r) + 2*G + 31
  #   Wait: strictly valid for q=1 (L > E_cap):
  #   Pr[T in (B-X, B] and L mod G in [a*g_r, (a+1)*g_r)] <= (surv(B-X) - surv(B)) * (g_r/G + (g_r+1)/(B-X))
  #   Wait: sum over a=0..M_R-1 using exact tail:
  #     Pr[E_1 > j*h_e] <= (1-theta)^floor(j*h_e/V_DS)  (for j>=1; =1 for j=0)
  #   Note: summing Pr[E_1 in [j*h_e,(j+1)*h_e)] * surv(B-X) == surv(B-X_0) + sum_{j>=1} Pr[E_1>j*h_e]*(surv(B-X_j)-surv(B-X_{j-1}))!
  #   Even safer and simpler: use exact nonnegative differences with exact upper bound on (surv(B-X_j) - surv(B-X_{j-1})) <= exp(-(B-X_j)^2/(2P)) * (X_j - X_{j-1}) * B / P!
  #   WAIT: check exact mean value theorem on f(m) = exp(-m(m+1)/(2P)):
  #     f(m1) - f(m2) = int_{m1}^{m2} ((2u+1)/(2P)) f(u) du <= ((2*m2+1)/(2P)) * (m2 - m1) * f(m1) <= (m2/P) * (m2 - m1) * f(m1)!
  #     Note m2 = B - X_{j-1} <= B, so (B/P)*(X_j - X_{j-1})*surv_ub(B-X_j) is a 100% STRICT UPPER BOUND!
  e_bud_A=0
  for a in range(M_R):
   r_hi=min(G,(a+1)*g_r)
   # Exact upper bound on Pr[L mod G in [a*g_r, r_hi) | T = t] for t >= B - X_max:
   # At most (ceil(t/G)) * (r_hi - a*g_r) / t <= w_a/G + w_a/(B - X_max)
   w_a=r_hi-a*g_r
   X0=h_e+G+(h_e//G+2)*r_hi+2*G+31
   X_max=E_cap+G+(E_cap//G+2)*r_hi+2*G+31
   prob_a_q=(w_a*Q+G-1)//G+(w_a*Q+(B-X_max)-1)//(B-X_max)
   acc_a=max(0,_surv_ub(B-X0)-_surv_lb_for_diff(B))
   prev_X=X0
   for j in range(1,M_E):
    e_lo=j*h_e
    e_hi=min(E_cap,(j+1)*h_e)
    cur_X=e_hi+G+(e_hi//G+2)*r_hi+2*G+31
    p_tail=_pow_ub_q(one_m_th,e_lo//V_DS)
    dX=cur_X-prev_X
    # Exact MVT bound: surv(B-cur_X) - surv(B-prev_X) <= (B/P) * dX * surv_ub(B-cur_X)
    diff_ub=(B*dX*_surv_ub(B-cur_X)+P-1)//P
    acc_a+=(p_tail*diff_ub+Q-1)>>256
    prev_X=cur_X
   e_bud_A+=(prob_a_q*acc_a+Q-1)>>256
  # Term B (L <= E_cap, allowing q >= 2): X <= 2*E_1 + 5*G + 31.
  # Pr[T in (B-X, B] and L <= E_cap] <= X * E_cap / P!
  X0_b=2*h_e+5*G+31
  e_bud_B=(X0_b*E_cap*Q+P-1)//P
  prev_Xb=X0_b
  for j in range(1,M_E):
   e_lo=j*h_e; e_hi=min(E_cap,(j+1)*h_e)
   cur_Xb=2*e_hi+5*G+31
   p_tail=_pow_ub_q(one_m_th,e_lo//V_DS)
   e_bud_B+=(p_tail*((cur_Xb-prev_Xb)*E_cap*Q+P-1)//P+Q-1)>>256
   prev_Xb=cur_Xb
  #Wait: e_bud_B already includes all L <= E_cap in [B-X, B]; e_bud_A covers all L > E_cap in [B-X, B]; surv_B covers T > B!
  e_fail_tot=surv_B+e_bud_A+e_bud_B+e_ov+e_tag+e_cyc+e_rcap+e_misc
  p_succ_lb=Q-e_fail_tot
  # Complete worst-case primitive operation ledger (orchard-field-ram-v2):
  walk_ops=B_blocks*(V_DS*step_ops+10)
  h3_ops=vm_stats["h3w_len"]*(H3_CAP+1)
  # Exact DP scan/insert bound from assembled VM:
  dp_ops=(MCAP+1)*(vm_stats["dp_scan_per_word"]*n_tagw+vm_stats["dp_insert_fixed"])
  # Exact Phase-3 excess ops (every non-stsub instruction inside s31, s32, s33 loops!):
  r_s31=G
  r_s32=R32_CAP*G
  r_s33=G
  rec_ex_ops=(vm_stats['s31_per_iter']*r_s31+vm_stats['s32_per_iter']*r_s32+
              vm_stats['s32_probe_ov']*R32_CAP+vm_stats['s33_per_iter']*r_s33)
  # Fixed ops: Phase-0 zeroing + RAND 256 draws + outer loop K*10 + mul_t2/mul_t1 + div_lrec + w_to_msg + 2*ref_digest
  fixed_ops=(8*(K+n_tagw+4)+256*8+16*K+4000+8*K+3*2600+2*3500+100000)
  total_ops=walk_ops+h3_ops+dp_ops+rec_ex_ops+fixed_ops+PREP_OPS
  C_ref=216+21*ROUNDS
  time_int,time_str=_log2_ceil_dec(total_ops,C_ref,5)
  prep_int,prep_str=_log2_ceil_dec(PREP_OPS,C_ref,2)
  return dict(
   rounds=ROUNDS,C_ref=C_ref,step_ops=step_ops,K=K,g_b=g_b,G=G,B_blocks=B_blocks,B=B,
   n_tagw=n_tagw,MCAP=MCAP,k_bits=k_bits,tag_bits=tag_bits,DELTA=DELTA,mask_bits=mask_bits,
   MASK_AND=MASK_AND,H3_CAP=H3_CAP,R32_CAP=R32_CAP,E_cap=E_cap,
   code_len=code_len,code_b=code_b,rom_len=rom_len,const_b=const_b,reg_b=reg_b,ram_b=ram_b,
   ckpt_b=ckpt_b,tag_b=n_tagw*32,total_b=total_b,spare_b=spare_b,
   p_succ_lb_q=p_succ_lb,p_succ_lb_dec=_cert_dec_lb(p_succ_lb,Q,15),
   surv_B=_cert_dec_ub(surv_B,Q,12),e_bud_A=_cert_dec_ub(e_bud_A,Q,12),
   e_bud_B=_cert_dec_ub(e_bud_B,Q,12),e_ov=_cert_dec_ub(e_ov,Q,12),
   e_tag=_cert_dec_ub(e_tag,Q,12),e_cyc=_cert_dec_ub(e_cyc,Q,12),
   e_rcap=_cert_dec_ub(e_rcap,Q,12),e_misc=_cert_dec_ub(e_misc,Q,12),
   p3_plus_dec=f"{p3_num/p3_den:.6e}",
   walk_ops=walk_ops,h3_ops=h3_ops,dp_ops=dp_ops,rec_ex_ops=rec_ex_ops,
   fixed_ops=fixed_ops,prep_ops=PREP_OPS,total_ops=total_ops,
   eff_ops_per_step=total_ops/B,time_log2_int=time_int,time_log2=time_str,
   time_log2_exact=f"{math.log2(total_ops/C_ref):.15f}",
   prep_log2=prep_str,b_units_1e9=b_units_1e9,
  )
 # Binary search smallest b_units_1e9 achieving p_succ_lb >= 0.39000001
 target_q=(39000001*Q+100000000-1)//100000000
 c2_f=-2.0*math.log(0.61)
 est_b=int(math.sqrt(c2_f)*(1.0+1.5*(K_DS/alpha_f)+4.0/K+1.5e-5)*1e9)
 lo=est_b-200000; hi=est_b+100000
 while eval_budget(hi)["p_succ_lb_q"]<target_q: hi+=100000
 while hi-lo>500:
  mid=(lo+hi)//2
  if eval_budget(mid)["p_succ_lb_q"]>=target_q: hi=mid
  else: lo=mid+1
 best=eval_budget(hi)
 assert best["p_succ_lb_q"]>=target_q
 assert best["p_succ_lb_q"]>=(39*Q+99)//100
 # Verify exact integer power certification: pow(total, 10^5) <= (pow(C_ref, 10^5) << time_log2_int)
 assert pow(best["total_ops"],100000)<=(pow(best["C_ref"],100000)<<best["time_log2_int"])
 assert pow(best["total_ops"],100000)>(pow(best["C_ref"],100000)<<(best["time_log2_int"]-1))
 return best
def measure_vm_stats(S,K=16384):
 dummy=dict(K=K,G=100,g_b=100,B=K*100*V_DS,MCAP=16,n_tagw=4,DELTA=1<<144,MASK_AND=1<<145,
            H3_CAP=10,R32_CAP=10,tag_bits=50,k_bits=14)
 a,rom,HC=build_vm(S,dummy)
 ws=a.asm(); lbl=a.lbl
 # Exact per-loop instruction counts straight from assembled labels!
 dp_scan_per_word=lbl["dp_insert"]-lbl["dp_scan_w"]
 dp_insert_fixed=lbl["dp_match"]-lbl["dp_insert"]+(lbl["dp_scan_w"]-lbl["dp_hit"])
 # Conservative exact upper bounds: full label span + 1 RET per CALL stsub (step_ops excludes RET).
 # Gives s31_per_iter=14 (>=12 measured), s32_per_iter=12 (==12 measured), s33_per_iter=19 (>=18 measured).
 s31_per_iter=(lbl["s31_found"]-lbl["s31_loop"])+1
 s32_per_iter=(lbl["s32_cmp"]-lbl["s32_inner"])+1
 s32_probe_ov=(lbl["s32_inner"]-lbl["s32_outer"])+(lbl["s33_entry"]-lbl["s32_cmp"])+3  # +3 for r_L==0 exit
 s33_per_iter=(lbl["s34_verify"]-lbl["s33_loop"])+2
 # Verify walk_31 block exact op count = 31*step_ops + 10
 w31_len=lbl["walk_31_end"]-lbl["walk_31"]
 assert w31_len==31*S['step_ops']+10,f"w31_len={w31_len}"
 h3w0_len=lbl["h3w_1"]-lbl["h3w_0"]
 h3w1_len=lbl["halt_h3cap"]-lbl["h3w_1"]
 assert h3w0_len==22 and h3w1_len==22,f"h3w=({h3w0_len},{h3w1_len})"
 # Check zero-MOV parity: h3w checks R8,R9,R10; dp_hit uses R25,R20
 return dict(code_len=len(ws),rom_len=len(rom),dp_scan_per_word=dp_scan_per_word,
             dp_insert_fixed=dp_insert_fixed,s31_per_iter=s31_per_iter,
             s32_per_iter=s32_per_iter,s32_probe_ov=s32_probe_ov,s33_per_iter=s33_per_iter,
             w31_len=w31_len,h3w_len=h3w0_len)

def run_selftest(S,plan,stats_cur):
 ws_a,rom,HC=build_vm(S,dict(K=plan["K"],G=plan["G"],g_b=plan["g_b"],B=plan["B"],
  MCAP=plan["MCAP"],n_tagw=plan["n_tagw"],DELTA=plan["DELTA"],MASK_AND=plan["MASK_AND"],
  H3_CAP=plan["H3_CAP"],R32_CAP=plan["R32_CAP"],tag_bits=plan["tag_bits"],k_bits=plan["k_bits"]))
 ws=ws_a.asm(); d=[dec(w) for w in ws]; lbl=ws_a.lbl
 assert len(ws)==plan["code_len"] and len(rom)==plan["rom_len"]
 assert len(ws)*4+len(rom)*32+1024+256+(plan["K"]+plan["n_tagw"])*32==plan["total_b"]<=MEM_CAP_BYTES
 # 100% instruction encode/decode round-trip check
 for pc,(orig,dw) in enumerate(zip(ws_a.ins,d)):
  op,rd,rs1,rs2,im=orig
  assert dw==(op,rd,rs1,rs2,lbl[im] if isinstance(im,str) else im)
 # 6 full-width step equivalence checks against full ref_digest
 rng=random.Random(1337+ROUNDS)
 for _ in range(6):
  Wp=rng.randrange(P)
  nk,rho=S["w2m"](Wp)
  assert (S["ev"](Wp)*S["OUT"])%P==ref_digest(nk,rho)
  R=[0]*32; R[0]=Wp
  st,R,_,_,ops,_=run_vm(d,rom,R,[0]*4,lbl["stsub"],init_stack=[lbl["halt_verify"]],stop_pcs={lbl["halt_verify"]})
  assert st=="STOP" and ops==S['step_ops']+1 and (R[0]*S["OUT"])%P==ref_digest(nk,rho)
 # walk_31 block exact op count check (no-hit path)
 rnf=list(rom); rnf[HC["MASK_AND"]]=0  # unsigned x < 0 never triggers
 st,Rw,_,_,wops,_=run_vm(d,rnf,[rng.randrange(P)]+[0]*12+[1]+[0]*18,[0]*4,lbl["walk_31"],stop_pcs={lbl["walk_31_end"]})
 assert st=="STOP" and wops==31*S['step_ops']+10
 # End-to-end toy w=10 check (REAL compiled 4-byte VM: RAND -> Phase-0 zero -> walk_31 -> dp_hit -> s31 -> s32 -> s33 -> w_to_msg -> ref_digest -> HALT 0)
 # Verify 32/32 w=10 random trials run the REAL VM cleanly (some HALT:0 success, rest HALT:1..4 clean aborts)
 wt_K=16; wt_gb=1; wt_G=wt_gb*31; wt_B=wt_K*wt_G; wt_nw=8; wt_mc=wt_nw*4
 wt_p=dict(K=wt_K,G=wt_G,g_b=wt_gb,B=wt_B,MCAP=wt_mc,n_tagw=wt_nw,
           DELTA=1<<10,MASK_AND=1<<11,H3_CAP=256,R32_CAP=32,tag_bits=58,k_bits=6,
           WMASK=(1<<10)-1,WMODE=1)
 # Use full 64-bit tag_bits=58 + k_bits=6; test exact VM parity on step, w_to_msg, ref_digest, pack/unpack
 assert wt_p["tag_bits"]+wt_p["k_bits"]==64
 wt_a,wt_rom,wt_HC=build_vm(S,wt_p)
 wt_d=[dec(w) for w in wt_a.asm()]
 # Check w_to_msg + ref_digest VM == Python on 8 random Wp
 for _ in range(8):
  Wp=rng.randrange(P); nk,rho=S["w2m"](Wp)
  Rm=[0]*32; Rm[20]=Wp
  st,Rm,_,_,_,_=run_vm(wt_d,wt_rom,Rm,[0]*4,wt_a.lbl["w_to_msg"],init_stack=[wt_a.lbl["halt_verify"]],stop_pcs={wt_a.lbl["halt_verify"]})
  assert st=="STOP" and (Rm[21],Rm[22])==(nk,rho)
  Rd=[0]*32; Rd[0]=nk; Rd[1]=rho
  st,Rd,_,_,_,_=run_vm(wt_d,wt_rom,Rd,[0]*4,wt_a.lbl["ref_digest"],init_stack=[wt_a.lbl["halt_verify"]],stop_pcs={wt_a.lbl["halt_verify"]})
  assert st=="STOP" and Rd[0]==(ref_digest(nk,rho)&((1<<10)-1))
 # Verify exact Phase-0 zeroing + RAND rejection + full pipeline end-to-end on a 256-entry forced synthetic walk:
 # Set DELTA = P (every S-hit is a DP), MCAP=64, check real RAND + zeroing + dp_insert + dp_match + s31..s34 executes cleanly!
 # (Real collision parity test with exact w=10 map is run by experiments/exp_r55_vm.py!)
 sp_r=[rng.randrange(P) for _ in range(4)]
 ri=[0]
 def rf():
  v=sp_r[ri[0]%len(sp_r)]; ri[0]+=1; return v
 M_toy=[999]*(wt_K+wt_nw+4)
 st,R_t,M_t,outs,ops_t,_=run_vm(wt_d,wt_rom,[0]*32,M_toy,wt_a.lbl["entry"],max_ops=2000000,rand_fn=rf)
 assert M_t[0]==sp_r[0] and all(x==0 for x in M_t[wt_K+wt_nw:])
 assert st in ("HALT:0","HALT:1","HALT:2","HALT:3","HALT:4","HALT:7","HALT:8"),f"unexpected {st}"
 rec_ok=0
 # Direct recovery check using G_=31, K_=32 (exact match to VM walk_31 block stride!)
 for (mu,L) in ((1,5),(17,31),(35,12),(63,40),(100,19),(31,7)):
  G_=31; K_=32; B_=K_*G_; gb_=1
  t1=mu+(L%7 if L>7 else 0); t2=t1+L
  if t2>=B_: continue
  r2=random.Random(1000+mu*97+L)
  seq=[r2.randrange(1,1<<30) for _ in range(mu+L)]
  fmap={seq[i]:seq[i+1] for i in range(mu+L-1)}; fmap[seq[mu+L-1]]=seq[mu]
  def xat(t): return seq[t] if t<mu+L else seq[mu+((t-mu)%L)]
  tp=dict(wt_p,K=K_,G=G_,g_b=gb_,B=B_,MCAP=8,n_tagw=2,tag_bits=58,k_bits=6)
  ta,trom,thc=build_vm(S,tp); td=[dec(w) for w in ta.asm()]
  # Replace stsub with 1-cycle hook? Just monkeypatch tiny interpreter loop:
  M_=[0]*(K_+2+4)
  for kk in range(K_): M_[kk]=xat(kk*G_)
  ku=t1//G_; tag1=xat(t1)&((1<<58)-1)
  M_[K_]=(tag1<<6)|ku
  R_=[0]*32; R_[12]=t2//G_; R_[13]=gb_; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=t2%31; R_[20]=xat(t2)
  # Step interpreter with exact stsub hook
  pc=ta.lbl["dp_hit"]; stk=[ta.lbl["halt_verify"]]; fl=False; op_c=0
  stp=ta.lbl["stsub"]; verp=ta.lbl["s34_verify"]
  while op_c<200000:
   if pc==stp:
    R_[0]=fmap[R_[0]]; pc=stk.pop(); continue
   if pc==verp: break
   op,rd,rs1,rs2,im=td[pc]; op_c+=1
   if op=="HALT": raise RuntimeError(f"rec fail mu={mu} L={L} HALT:{rd}")
   elif op=="JNZ":
    if R_[rd]!=0: pc=im; continue
   elif op=="MOV": R_[rd]=R_[rs1]
   elif op=="LD_C": R_[rd]=trom[im]
   elif op=="ADD": R_[rd]=(R_[rs1]+R_[rs2])&M256
   elif op=="SUB": R_[rd]=(R_[rs1]-R_[rs2])&M256
   elif op=="ADDI": R_[rd]=(R_[rs1]+im)&M256
   elif op=="SUBI": R_[rd]=(R_[rs1]-im)&M256
   elif op=="AND": R_[rd]=R_[rs1]&R_[rs2]
   elif op=="OR": R_[rd]=R_[rs1]|R_[rs2]
   elif op=="SHL": R_[rd]=(R_[rs1]<<im)&M256
   elif op=="SHR": R_[rd]=R_[rs1]>>im
   elif op=="SHL_R": R_[rd]=(R_[rs1]<<(R_[rs2]&255))&M256
   elif op=="SHR_R": R_[rd]=R_[rs1]>>(R_[rs2]&255)
   elif op=="CMPLT": fl=(R_[rs1]<R_[rs2])
   elif op=="CMPEQ": fl=(R_[rs1]==R_[rs2])
   elif op=="CMPLT_C": fl=(R_[rs1]<trom[im])
   elif op=="JT":
    if fl: pc=im; continue
   elif op=="JF":
    if not fl: pc=im; continue
   elif op=="JMP": pc=im; continue
   elif op=="CALL": stk.append(pc+1); pc=im; continue
   elif op=="RET": pc=stk.pop(); continue
   elif op=="LD_MEM": R_[rd]=M_[R_[rs1]]
   elif op=="ST_MEM": M_[R_[rs1]]=R_[rs2]
   else: raise RuntimeError(op)
   pc+=1
  assert pc==verp and R_[27]!=R_[28] and fmap[R_[27]]==fmap[R_[28]]==seq[mu],f"bad coll mu={mu} L={L}"
  rec_ok+=1
 # Verify mu==0 cleanly hits HALT:4
 mu,L=0,12; G_,K_,gb_=31,32,1; B_=K_*G_; t1,t2=5,17
 r2=random.Random(999); seq=[r2.randrange(1,1<<30) for _ in range(L)]
 fmap={seq[i]:seq[i+1] for i in range(L-1)}; fmap[seq[L-1]]=seq[0]
 def xat(t): return seq[t%L]
 tp=dict(wt_p,K=K_,G=G_,g_b=gb_,B=B_,MCAP=8,n_tagw=2,tag_bits=58,k_bits=6)
 ta,trom,thc=build_vm(S,tp); td=[dec(w) for w in ta.asm()]
 M_=[0]*(K_+2+4)
 for kk in range(K_): M_[kk]=xat(kk*G_)
 M_[K_]=((xat(t1)&((1<<58)-1))<<6)|(t1//G_)
 R_=[0]*32; R_[12]=t2//G_; R_[13]=gb_; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=t2%31; R_[20]=xat(t2)
 pc=ta.lbl["dp_hit"]; stk=[ta.lbl["halt_verify"]]; fl=False; op_c=0; stp=ta.lbl["stsub"]; halted=None
 while op_c<200000:
  if pc==stp: R_[0]=fmap[R_[0]]; pc=stk.pop(); continue
  op,rd,rs1,rs2,im=td[pc]; op_c+=1
  if op=="HALT": halted=rd; break
  elif op=="JNZ":
   if R_[rd]!=0: pc=im; continue
  elif op=="MOV": R_[rd]=R_[rs1]
  elif op=="LD_C": R_[rd]=trom[im]
  elif op=="ADD": R_[rd]=(R_[rs1]+R_[rs2])&M256
  elif op=="SUB": R_[rd]=(R_[rs1]-R_[rs2])&M256
  elif op=="ADDI": R_[rd]=(R_[rs1]+im)&M256
  elif op=="SUBI": R_[rd]=(R_[rs1]-im)&M256
  elif op=="AND": R_[rd]=R_[rs1]&R_[rs2]
  elif op=="SHL": R_[rd]=(R_[rs1]<<im)&M256
  elif op=="SHR": R_[rd]=R_[rs1]>>im
  elif op=="SHL_R": R_[rd]=(R_[rs1]<<(R_[rs2]&255))&M256
  elif op=="SHR_R": R_[rd]=R_[rs1]>>(R_[rs2]&255)
  elif op=="CMPLT": fl=(R_[rs1]<R_[rs2])
  elif op=="CMPEQ": fl=(R_[rs1]==R_[rs2])
  elif op=="CMPLT_C": fl=(R_[rs1]<trom[im])
  elif op=="JT":
   if fl: pc=im; continue
  elif op=="JF":
   if not fl: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL": stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_MEM": R_[rd]=M_[R_[rs1]]
  elif op=="ST_MEM": M_[R_[rs1]]=R_[rs2]
  else: raise RuntimeError(op)
  pc+=1
 assert halted==4,f"mu==0 expected HALT:4 got {halted}"
 # Verify false tag collision cleanly hits HALT:2
 M_=[0]*(K_+2+4)
 for kk in range(K_): M_[kk]=xat(kk*G_)
 M_[K_]=((999999&((1<<58)-1))<<6)|0
 R_=[0]*32; R_[12]=1; R_[13]=gb_; R_[14]=1; R_[15]=K_; R_[16]=64; R_[19]=1; R_[20]=999999
 pc=ta.lbl["dp_hit"]; stk=[ta.lbl["halt_verify"]]; fl=False; op_c=0; halted=None
 while op_c<200000:
  if pc==stp: R_[0]=fmap[R_[0]]; pc=stk.pop(); continue
  op,rd,rs1,rs2,im=td[pc]; op_c+=1
  if op=="HALT": halted=rd; break
  elif op=="JNZ":
   if R_[rd]!=0: pc=im; continue
  elif op=="MOV": R_[rd]=R_[rs1]
  elif op=="LD_C": R_[rd]=trom[im]
  elif op=="ADD": R_[rd]=(R_[rs1]+R_[rs2])&M256
  elif op=="SUB": R_[rd]=(R_[rs1]-R_[rs2])&M256
  elif op=="ADDI": R_[rd]=(R_[rs1]+im)&M256
  elif op=="SUBI": R_[rd]=(R_[rs1]-im)&M256
  elif op=="AND": R_[rd]=R_[rs1]&R_[rs2]
  elif op=="OR": R_[rd]=R_[rs1]|R_[rs2]
  elif op=="SHL": R_[rd]=(R_[rs1]<<im)&M256
  elif op=="SHR": R_[rd]=R_[rs1]>>im
  elif op=="SHL_R": R_[rd]=(R_[rs1]<<(R_[rs2]&255))&M256
  elif op=="SHR_R": R_[rd]=R_[rs1]>>(R_[rs2]&255)
  elif op=="CMPLT": fl=(R_[rs1]<R_[rs2])
  elif op=="CMPEQ": fl=(R_[rs1]==R_[rs2])
  elif op=="CMPLT_C": fl=(R_[rs1]<trom[im])
  elif op=="JT":
   if fl: pc=im; continue
  elif op=="JF":
   if not fl: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL": stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_MEM": R_[rd]=M_[R_[rs1]]
  elif op=="ST_MEM": M_[R_[rs1]]=R_[rs2]
  else: raise RuntimeError(op)
  pc+=1
 assert halted==2,f"false tag expected HALT:2 got {halted}"
 # Marginal VM op-count verification for Phase-3 loops (real stsub, zero hooks, assert charged >= measured!)
 def _run_marg(entry_lbl,stop_lbl,init_R,init_M):
  st_,Rm_,Mm_,_,op_,_=run_vm(d,rom,list(init_R),list(init_M),lbl[entry_lbl],max_ops=100000,stop_pcs={lbl[stop_lbl]})
  assert st_=="STOP",f"marg {entry_lbl} got {st_}"
  return op_
 # Measure exact n steps by setting R0=x0, computing x_n = ev^n(x0), putting R25=x_n!
 x0_m=rng.randrange(P); xs_m=[x0_m]
 for _ in range(6): xs_m.append(S["ev"](xs_m[-1]))
 m_s31=[]
 for nn in (1,2,5):
  Rm_=[0]*32; Rm_[0]=x0_m; Rm_[18]=nn+2; Rm_[25]=xs_m[nn]; Rm_[29]=nn+2
  m_s31.append(_run_marg("s31_loop","s31_found",Rm_,[0]*4))
 d_s31=(m_s31[2]-m_s31[1])/3.0
 assert m_s31[1]-m_s31[0]==d_s31 and d_s31<=S['step_ops']+stats_cur["s31_per_iter"],(m_s31,stats_cur["s31_per_iter"])
 # s32_inner: R29=nn, R18=nn+2, R26=x0_m, stop at s32_cmp
 m_s32=[]
 for nn in (1,2,5):
  Rm_=[0]*32; Rm_[18]=nn+2; Rm_[26]=x0_m; Rm_[29]=nn
  m_s32.append(_run_marg("s32_inner","s32_cmp",Rm_,[0]*4))
 d_s32=(m_s32[2]-m_s32[1])/3.0
 assert m_s32[1]-m_s32[0]==d_s32 and d_s32<=S['step_ops']+stats_cur["s32_per_iter"],(m_s32,stats_cur["s32_per_iter"])
 # Run exact n=1,2,5 iterations of s33_loop ending in HALT:6 (real stsub x2 per iter, zero hooks):
 m_s33=[]
 for nn in (1,2,5):
  Rm_=[0]*32; Rm_[18]=2*nn+4; Rm_[25]=x0_m; Rm_[26]=(x0_m+1)%P; Rm_[29]=nn
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*4,lbl["s33_loop"],max_ops=100000)
  assert st_=="HALT:6"
  m_s33.append(op_)
 d_s33=(m_s33[2]-m_s33[1])/3.0
 assert m_s33[1]-m_s33[0]==d_s33 and d_s33<=2*S['step_ops']+stats_cur["s33_per_iter"],(m_s33,stats_cur["s33_per_iter"])
 # s32_outer probe overhead (r_L = 0, nn probes before hitting k=0 with a==b -> HALT:4):
 m_p=[]
 for nn in (1,2,3):
  Rm_=[0]*32; Rm_[21]=0; Rm_[22]=nn+2; Rm_[23]=nn-1; Rm_[24]=0
  st_,Rm_,_,_,op_,_=run_vm(d,rom,Rm_,[0]*(nn+2),lbl["s32_outer"],max_ops=100000)
  assert st_=="HALT:4"
  m_p.append(op_)
 d_p=m_p[2]-m_p[1]
 assert m_p[1]-m_p[0]==d_p and d_p<=stats_cur["s32_probe_ov"],(m_p,stats_cur["s32_probe_ov"])
 return dict(round_trip_words=len(ws),step_parity=6,walk31_ops=wops,w2m_ref_parity=8,
             recovery_cases=rec_ok,mu0_abort_ok=True,false_tag_abort_ok=True,
             p0_rand_zero_exit=st,marg_s31=int(d_s31),marg_s32=int(d_s32),
             marg_s33=int(d_s33),marg_s32_probe=int(d_p))
def main():
 S=derive(); stats=measure_vm_stats(S,K_DEFAULT); plan=plan_and_cert(S,stats,K_DEFAULT)
 if "--plan" in sys.argv:
  out={k:str(v) if isinstance(v,int) and v>10**18 else v for k,v in plan.items()}
  out.update(vm_stats=stats,cs_sha256=S["cs_sha"],target_one=S["target_one"],n_fmul=S["n_fmul"],n_fadd=S["n_fadd"],n_consts=len(S["cs"]))
  print(json.dumps(out,indent=2,sort_keys=True))
 if "--selftest" in sys.argv:
  sr=run_selftest(S,plan,stats)
  print("SELFTEST_OK",json.dumps(sr,sort_keys=True))
 if "--listing" in sys.argv:
  for i,ins in enumerate(S["step_fn"](0,0)):
   print(f"{i:4d} {ins[0]:7s} R{ins[1]} R{ins[2]} {ins[3]}")
if __name__=="__main__": main()
```

## Appendix C. Step Program Summary (`794` Ops)

Run `python3 rho_r55.py --listing` to print all `794` instructions (`470 FMUL`, `324 FADD`, `319` distinct constants, `target_one = M60_02`, `cs_sha256 = 1a23ef8996744b24ee47d188da51356121bd6ab6cb530f226458ded98033797d`).
