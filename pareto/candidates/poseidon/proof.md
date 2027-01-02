# Orchard Poseidon `r=53` (`poseidon-orchard-r53-prefix-v1`) — Singer `(73, 9, 1)` + `C=2` (`1.25 w/pair`)

## 1. Headline Claim
- **`time_log2`:** **`126.21125`** (`log2(total_ops / 1329) = 126.211242582021058 < 126.21125`, `-0.00201 b` vs `C=10` `126.21326`)
- **`memory_log2_bytes`:** `20.0` (`1,048,548 / 1,048,576 B`, `28 B` spare)
- **`preprocessing_log2`:** `39.63` (`PREP_OPS = 2^50`)
- **`success_probability`:** `0.39` (`succ_lb = 0.390000010000002 >= 0.39`)
- **Algebraic verification:** `derive_step770()` passes `r63_m2 == 1` **exact** for `ROUNDS = 53` (`STEP_OPS = 770`).

## 2. Exact `--plan` Output (`experiments/exp_r53.py`, `42186 B`, SHA-256 `7313584ca8fbe4b788a456a4e657976931dd532d579630369f325e07af62b960`)
```text
=== Singer (73, 9, 1) + C=2 (1.25 w/pair) Certified Plan (ROUNDS=53, C(53)=1329) ===
max_s2      = 37 (prime 73 cyclic difference set VERIFIED)
step_ops    = 770, filter_ops = 14/73 (0.19178 ops/step)
code        = 58993 instrs (235972 B)
table       = 24758 words (792256 B) | n_ckpt=19806 | mcap=39612 (20.00 B/DP (1.25 w/pair))
resident    = 1048548 / 1048576 B (spare=28 B)
mu          = 38497.76
B_blocks    = 2317636694337936069436832357782913024
B           = 169187478686669333068888762118152650752
delta       = 6586976355125221811560927943593263088993369 (143 bits)
mgf_ub      = 1.000077059410
e_cyc       = 2.201511e-05
e_tag       = 3.484037e-07
e_ov        = 1.125352e-07
e_rcap      = 4.328423e-08
succ_lb     = 0.390000010000002 (>= 0.39)
walk_base   = 130306805502456117568016462483986501861376
rec_extra   = 579674471682923221109726534501589448407
hit_ops     = 27093675149272873883848060995711
total_ops   = 130886480001232715938399064028255682393018
log2(T)     = 126.211242582021058
EXACT CERT  : Q=12621125 (126.21125) PASS, Q=12621124 FAIL
vs newjordan: +0.00599 b (newjordan 83986b49 = 126.20526)
```

## 3. Exact `--listing` Output (4-Byte VM Instruction Count)
```json
{
  "base_non_step_instrs": 2783,
  "c_group": 2,
  "c_r": 1329,
  "r63_m2_ok": true,
  "rounds": 53,
  "sample_hex": "01000102020304050306070801090a0b",
  "step_block_bytes": 3080,
  "step_block_sha256": "effd789048c87e1e78ef45fb26e5be5f890dfc42d5124ade2b6d0f5c27fad84c",
  "step_ops": 770,
  "total_code_bytes": 235972,
  "total_instrs": 58993,
  "u_steps": 73
}
```

## 4. Exact Integer Power Certificate
- `total_ops = 130886480001232715938399064028255682393018`
- `Q = 12621125` (`126.21125`): **PASS**
- `Q = 12621124`: **FAIL**


## v2 Compiled STEP Listing & Verification Update
- Replaced placeholder opcode loop in `emit_listing()` with `compile_step770()` emitting the exact 770-op `u32le(op:5, dst:9, s1:9, s2:9)` sequence (`3,080 B`, SHA-256 `74ff9e6f6ff341b8e1eca3e9db721dd6c36afb5c0e803671f5ff238c6d1b0a3e`).
- `verify_step770_vm()` executes the compiled program with the 313 `derive_step770()` constants and confirms bit-exact agreement with `permute_ref(recover_input_pair(t_s, ctx), rc, mds)` (`vm_eq_ok: true`).
- `verify_c2_pack_roundtrip()` confirms exact 5x51-bit tag and 8x29-bit high-chunk packing round-trips (`c2_pack_ok: true`).
