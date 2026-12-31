# Orchard Poseidon `r=55` (`poseidon-orchard-r55-prefix-v1`) — Singer `(73, 9, 1)` + `C=2` (`1.25 w/pair`)

## 1. Headline Claim
- **Target profile:** `poseidon-orchard-r55-prefix-v1` (`halo2_poseidon 0.2.0` `P128Pow5T3`, `ConstantLength<2>` over Pallas $p$, `4F + 55P + 4F` schedule, $C(55) = 216 + 21\cdot 55 = 1371$, fixed capacity $2^{65}$, full 255-bit lane-0 digest).
- **`time_log2`:** **`126.21069`** ($\log_2(\text{total\_ops} / 1371) = 126.210682643873383 < 126.21069$).
- **`memory_log2_bytes`:** `20.0` (**`1,048,548 / 1,048,576 B`**, **`28 B` spare**).
- **`preprocessing_log2`:** `39.58` ($\text{PREP\_OPS} = 2^{50}$, $\log_2(2^{50}/1371) \approx 39.58$).
- **`nonuniform_advice_log2_bytes`:** `0.0`.
- **`success_probability`:** `0.39` (certified lower bound `0.390000010000004 >= 0.39`).

## 2. Exact Register Machine & Step Map (`794` ops/step)
- All arithmetic operates in $\mathbb{F}_p$ with $p = \text{0x40000000000000000000000000000000224698FC094CF91B992D30ED00000001}$.
- Instruction format: fixed 4-byte opcodes executed in straight-line unrolled blocks of `U = 73` steps.
- Global input scaling $c_{\text{opt}}$ (`r63_m2 == 1`) eliminates redundant MDS multiplications across all 55 partial rounds, reducing the exact step map `STEP` to $12 \cdot 55 + 134 = 794$ field operations per step.
- Non-step runtime (loop, handler, setup, dual in-place recovery `stsub0`/`stsub1`, pre-checked `R_REM`): `2,783` instructions (`11,132 B`).
- Unrolled code total: `2,783 + 73 * 794 = 60,745` instructions = **`242,980 B`**.

## 3. Singer `(73, 9, 1)` Cyclic Difference-Set Filter
- Prime-order cyclic difference set `S73 = {0, 16, 17, 28, 36, 42, 46, 49, 51}` over $\mathbb{Z}_{73}$ ($k=9$, $\lambda=1$).
- Verified exhaustively in `verify_singer73()` that every nonzero residue mod `73` occurs exactly once as $(a-b)\bmod 73$, giving worst-case stride-2 gap `max_s2 = 37`.
- Distinguished-point filter uses three 3-way AND checks over the 9 residues, costing `14 / 73 = 0.19178` ops/step with **zero false negatives**.

## 4. `C = 2` (`1.25 w/pair`) Packed Checkpoint Table & Complete RAM Inventory
Per pair of distinguished points (`C_GROUP = 2`), the resident table stores:
- `1.000` word `CKPT_LO` (256-bit checkpoint state word),
- `0.125` word `CKPT_HI` (8 packed hi-bit/flag fields per 256-bit word),
- `0.125` word `TAG` (8 packed 32-bit tags per 256-bit word).
- Total per pair: **`1.25` 32-byte words = `40 B/pair` = `20.00 B/DP`**.

| Region | Sizing | Bytes |
| :--- | :--- | ---: |
| Code (`60,745` × `4 B`) | `2,783 + 73 * 794` | `242,980` |
| Registers (`378` × `32 B`) | working state | `12,096` |
| Constants (`241` × `32 B`) | 201 Orchard + 40 literals | `7,712` |
| Scratch (`16` × `32 B`) | recovery/filter workspace | `512` |
| DP Table (`n_ckpt = 19,631`, `mcap = 39,262`) | `24,539` × `32 B` (`19,631 + 2,454 + 2,454`) | `785,248` |
| **Total Resident** | **`<= 1,048,576 B` (`28 B` spare)** | **`1,048,548`** |

## 5. Exact `WordMeter` Q256 Probability & Work Bounds
All exponentials, logarithms, and Poisson/birthday tail bounds are computed in exact 256-bit fixed-point arithmetic (`Q256 = 2^256`) using alternating-series bounds in `experiments/exp_r55.py`:
- `mu = 38,152.74` (Poisson overflow tail `e_ov = 1.125352e-07`)
- `B_blocks = 2,317,639,069,540,372,434,624,897,558,777,954,304`
- `B = 169,187,652,076,447,187,727,617,521,790,790,664,192`
- `delta = 6,527,937,471,277,247,720,197,894,626,110,986,646,713,611` (`143` bits)
- `mgf_ub = 1.000077756454`, `e_cyc = 2.221423e-05`, `e_tag = 3.422741e-07`, `e_rcap = 4.328423e-08`
- `succ_lb = 0.390000010000004 >= 0.39`
- `walk_base = 134,367,442,695,672,632,269,813,060,867,710,678,728,704`
- `rec_extra = 603,009,754,150,875,757,052,205,408,812,790,140,130`
- `hit_ops   = 27,089,257,047,759,917,276,881,098,311,399`
- **`total_ops = 134,970,452,476,912,765,074,625,184,679,323,752,111,537`**

## 6. Exact Integer Power Certificate
- `total_ops^100000 <= 1371^100000 * 2^12621069`: **PASS** (`126.21069`)
- `total_ops^100000 <= 1371^100000 * 2^12621068`: **FAIL**

## 7. Verbatim `--plan` Output (`experiments/exp_r55.py`, `40824 B`, SHA-256 `7ad8fc1e6b6adcdae422ae477f56d8bad4c6f85710bf07862c9ab340521e15f5`)
```text
=== Singer (73, 9, 1) + C=2 (1.25 w/pair) Certified Plan (ROUNDS=55, C(55)=1371) ===
max_s2      = 37 (prime 73 cyclic difference set VERIFIED)
step_ops    = 794, filter_ops = 14/73 (0.19178 ops/step)
code        = 60745 instrs (242980 B)
table       = 24539 words (785248 B) | n_ckpt=19631 | mcap=39262 (20.00 B/DP (1.25 w/pair))
resident    = 1048548 / 1048576 B (spare=28 B)
mu          = 38152.74
B_blocks    = 2317639069540372434624897558777954304
B           = 169187652076447187727617521790790664192
delta       = 6527937471277247720197894626110986646713611 (143 bits)
mgf_ub      = 1.000077756454
e_cyc       = 2.221423e-05
e_tag       = 3.422741e-07
e_ov        = 1.125352e-07
e_rcap      = 4.328423e-08
succ_lb     = 0.390000010000004 (>= 0.39)
walk_base   = 134367442695672632269813060867710678728704
rec_extra   = 603009754150875757052205408812790140130
hit_ops     = 27089257047759917276881098311399
total_ops   = 134970452476912765074625184679323752111537
log2(T)     = 126.210682643873383
EXACT CERT  : Q=12621069 (126.21069) PASS, Q=12621068 FAIL
vs newjordan: +0.00543 b (newjordan 83986b49 = 126.20526)
```

## 8. Execution & Restriction Disclosure
Classical ordinary-collision search requiring $\approx 2^{126.21}$ target compressions; no full `r = 55` collision has been executed or found. `certificates/manifest.json` is empty. `experiments/exp_r55.py` implements both the deterministic certified planner (`--plan`/`--selftest`/`--listing`) and the `python-message-pairs-v1` strict-JSON harness verifying genuine 55-partial-round Orchard Poseidon pairs matching the requested `digest-xor-mask`.
