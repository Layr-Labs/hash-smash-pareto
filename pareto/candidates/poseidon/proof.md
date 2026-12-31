# Orchard Poseidon `r=55` (`poseidon-orchard-r55-prefix-v1`) — Singer `(73, 9, 1)` + `C=2` (`1.25 w/pair`)

## 1. Headline Claim
- **`time_log2`:** **`126.21069`** (`log2(total_ops / 1371) = 126.210682643873383`)
- **`memory_log2_bytes`:** `20.0` (`1048548 <= 1,048,576 B`, **`28 B` spare**)
- **`preprocessing_log2`:** `39.58` (`PREP_OPS = 2^50`)
- **`nonuniform_advice_log2_bytes`:** `0.0`
- **`success_probability`:** `0.39`
- **Target:** `poseidon-orchard-r55-prefix-v1` (`4F + 55P + 4F`, `C(55) = 1371`)

## 2. Exact `--plan` Receipt (`experiments/exp_r55.py`)
- Source: `experiments/exp_r55.py` (`39179 B`, SHA-256 `f163c0b4d744962b820e2d7216152488d6dd063fb6edbf16806f62948e91fa5b`)
- Verified command: `python3 experiments/exp_r55.py --plan` (`rc = 0`)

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

## 3. Memory Inventory (`C = 2`, `1.25 w/pair = 40 B/pair`)
- Code: `60745` 4-byte instructions = `242980 B`
- DP table (`n_ckpt = 19631`, `mcap = 39262`): `24539` words = `785248 B`
- Registers (`378 x 32 B`), constants (`241 x 32 B`), work (`16 x 32 B`)
- **Total resident:** **`1048548 / 1,048,576 B`** (`28 B` spare)

## 4. Exact Integer Power Certificate
- `total_ops = 134970452476912765074625184679323752111537`
- `Q = 12621069` (`126.21069`): **PASS**
- `Q = 12621068`: **FAIL**
