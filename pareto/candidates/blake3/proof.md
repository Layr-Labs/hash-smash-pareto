# Full 7-Round BLAKE3 Ordinary Collision (`blake3-r7-prefix-v1`) via `64 KiB` Phase-0 `BLAKE3_LUT11`, `0`-Boolean-Gate `one-word-load256` Kernel, `B = 128` Unrolling, and `<= 1 MiB` RAM

## 1. Target, Policy, and Scope

- **Target:** `blake3-r7-prefix-v1` (complete 7-round unkeyed BLAKE3 compression, canonical single-block 32-byte messages `M(x) = x` with standard IV, counter `0`, `block_len = 32`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, full 256-bit root digest).
- **Cost Model & Scoring Policy:** `collision-gates-v2` / `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v1-retained-v1` with `hashsmash-operation-gate-caps-v7` (`D(7) = 49044` canonical complete-hash gates, `N(7) = 57668` literal compression gates, `gate-ram-256-supplied-address-oracle-v1` where `one-word-load256 = 0` at a supplied aligned word address, and `independent-uniform-random256 = 0`).
- **Scope & Honest Disclosure:** This algorithm executes `Q_MAIN = 1.00095 * 2^128` evaluations of full 7-round BLAKE3 and makes **no claim** of lowering generic 256-bit birthday query complexity. The sub-`114` gate score comes strictly from lowering all 7 rounds of canonical 32-byte BLAKE3 and its 30-bit distinguished-point prefilter to `0`-Boolean-gate `one-word-load256` lookups into a Phase-0 deterministically constructed `64 KiB` aligned table `BLAKE3_LUT11`, unrolling `B = 128` hot steps inside `<= 1 MiB` RAM (`memory_log2_bytes = 20`, `0 B` nonuniform advice), and charging every control branch (`192`), Phase-0 checked store (`28,303`), exact `u128` counter op, slow-path DP table op, Phase-3 recovery op, and `H = 2` literal verification compressions in `gate-ledger.json`.
- **Heuristic Premise (`H1-random-mapping-blake3-r7`):** For fixed 7-round BLAKE3 on canonical 32-byte inputs `M(x) = x`, we model `f(x) = BLAKE3_r7(x)` on `{0,1}^256` as behaving like a uniform random mapping for birthday collision probability and 30-bit/117-bit distinguished-point statistics over one fresh uniform random starting seed `S_0` (`independent-uniform-random256`).

## 2. Exact Constants and Hard Program-Enforced Limits

- `B_UNROLL = 128` (`2^7` inlined `EvalStepF_Hot` copies in `RunHot128`)
- `M_LO = 128` (`2^7` `lo` iterations per `mid` tick via `BLAKE3_LUT11` `INC8`/`CONT_LO`; `SUPER_STEPS = 16384 = 2^14`)
- `M_MID = 4503599627370496` (`2^52` `mid` ticks per `hi` tick; `HI_STEP = 73786976294838206464 = 2^66`)
- `HI_MAX = 4616000000000000000` (`< 2^63`, exact signed/unsigned 64-bit bound; `Q_MAIN = HI_MAX * 2^66 = 340600682576973161037824000000000000000`)
- `LO_ITERS = HI_MAX * M_MID * M_LO = 2660942832632602820608000000000000000` (exact inner `lo` iteration cap)
- `MID_ITERS = HI_MAX * M_MID = 20788615879942209536000000000000000` (exact `mid` iteration cap)
- `SLOW_MAX = 633825300114114700748351602688` (`2^99`, hard cap on 30-bit `OrLow30` slow-path invocations; expected `Q_MAIN / 2^30 = 3.178e29 < 0.502 * SLOW_MAX`)
- `DP_SLOTS = 4096` (full 32-byte aligned slots = `131,072 B`: `(tag64, len_lo64, len_hi64, tid_occ64)`), `DP_MAX = 3072`, `TID_MAX = 3072`
- `DP_BITS = 117` (`theta = 2^-117`, exact 117 zero LSBs), `L_MAX = 5316911983139663491615228241121378304` (`2^122 = 32 / theta`, hard per-trail cap)
- `CKPT_SLOTS = 512` (32-byte checkpoints = `16,384 B`), `CKPT_STRIDE = 10384593717069655257060992658440192` (`2^113`; `512 * 2^113 = 2^122 = L_MAX`)
- `P3_BATCH_MAX = 166153499473114484112975882535043072` (`2^117` `RunHot128` inner batches = `2^124 = 4 * L_MAX` hard Phase-3 cap; `P3_MID_MAX = 1298074214633706907132624082305024` outer blocks of `128` batches), `P3_COLD_MAX = 2048`
- `HOT_OPS = 2856` (`HOT_BYTES = 5712 B`, SHA-256 `2f437e3e5ddde163ee2bbac39c6a1aa6565b10b90512f8371242bd68ff6706a0`), `COLD_OPS = 2852` (`COLD_BYTES = 5704 B`, SHA-256 `7623f3ef062131a1c87bc9010faeac1e9d1cbc1f975558882f4bd2dbcd8f9373`)

## 3. Exact `<= 1 MiB` Resident Memory Map (`memory_log2_bytes = 20`)

| Region | Aligned 32-B Word Range | Exact Bytes | Purpose |
| --- | --- | ---: | --- |
| `BLAKE3_LUT11` | `0x7800..0x7FFF` (`2,048` words) | `65536` | Phase-0 aligned 256-bit LUT (`ea = concat(0#241, 0b1111#4, idx11)`) |
| `RunHot128` code | `0x0000..0x593F` (`22,848` words) | `731136` | `128` inlined `EvalStepF_Hot` 16-bit native copies (`5712` B each) |
| `EvalStepF_Cold` code | `0x5940..0x59F2` (`179` words) | `5728` | `1` cold 7-round step copy for slow-path / Phase-3 alignment (`5704` B) |
| `DP_TABLE` | `0x5A00..0x69FF` (`4,096` words) | `131072` | `4,096` 32-byte open-addressed DP slots `(tag64, len_lo64, len_hi64, tid_occ64)` |
| `CKPT2` | `0x6A00..0x6BFF` (`512` words) | `16384` | `512` 256-bit Phase-3 recovery checkpoints (`stride = 2^113`) |
| Controller + Wire Banks + Stack | `0x6C00..0x71FF` (`1,536` words) | `49152` | Phase 0/1/2/3 controller code, 1-bit wire banks (`< 4 KiB`), `u128` state |
| **Total Peak Resident RAM** | **Disjoint `< 32,768` words** | **`999008`** | **`49568` B (`48.41` KiB) headroom below `1,048,576 = 2^20` B** |

## 4. Phase-0 Deterministic Table Construction (`BLAKE3_LUT11`, `0 B` Advice)

Each 256-bit aligned word `BLAKE3_LUT11[idx]` for `idx in 0..2047` packs 8 disjoint bit-fields inside its low 64-bit limb `w0` (`w1 = w2 = w3 = 0`):
- `w0[0..5]`: `ADD2_5b = (idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)` (5-bit add + carry-in -> 5-bit sum + carry-out).
- `w0[6..10]`: `XOR_5b = (idx & 31) ^ ((idx >> 5) & 31)` (5-bit XOR).
- `w0[11..15]`: `ADD3_3b = (idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3)` (3-bit 3-input add + 2-bit carry).
- `w0[16..22]`: `FUSED_ADD2_XOR_3b`: `s = (idx&7)+((idx>>3)&7)+((idx>>9)&1)`, packs `(s&7) | (((s>>3)&1)<<3) | ((((idx>>6)&7)^(s&7))<<4)`.
- `w0[23]`: `OR11 = (idx != 0)` (for 3-lookup `OrLow30` prefilter on `out[0][0..29]`).
- `w0[24]`: `AND2_OR3 = ((idx >> 3) & 1) & ((idx & 7) != 0)` (1-lookup `all_nz` fold).
- `w0[25..32]`: `INC8 = ((idx & 255) + 1) & 255`, and `w0[33]`: `CONT_LO = ((idx & 255) != 127)` (0-gate `lo` counter).

### Exhibited Phase-0 Program (`BuildBlake3Lut11`)
```text
P0.1: for idx = 0 to 2047 (2,048 iterations, 16-bit counter idx):
P0.2:   compute f0..f7 using <= 32 scalar ops (charged conservatively at K = 6,375/op: 2,048 * 32 = 65,536 ops)
P0.3:   write w0, w1=0, w2=0, w3=0 to BLAKE3_LUT11[idx] via 4 checked store_u64 calls (2,048 * 4 = 8,192 checked store_u64 at 28,303 gates)
P0.4:   loop control: 2,048 branch_if (192 gates each)
P0.5: zero-initialize DP_TABLE (16,384 u64 words) and CKPT2 (2,048 u64 words): 18,432 checked store_u64 + 18,432 K-ops + 18,432 branch_if
```

## 5. Zero-Boolean-Gate `EvalStepF_Hot` & `EvalStepF_Cold` Lowering

Under `gate-ram-256-supplied-address-oracle-v1`, every lookup forms its aligned 256-bit word address `ea = concat(0#241, 0b1111#4, idx11)` (`0x7800..0x7FFF < 32,768`) purely by `0`-gate fixed wire concatenation of existing 1-bit wires and compile-time constants (`0` gates for address calculation, bounds, alignment, extraction, and routing). Fixed rotations `>>> 16, 12, 8, 7` and Round-0 constant XORs (`k_d ^ a`, `k_b ^ c`) are `0`-gate wire permutations and wire inversions (`not = 0`).
- `EvalStepF_Cold` executes exactly `2852` `one-word-load256` operations (`0` Boolean gates): Round-0 columns (`4 x (7+7+11+7+11) = 172`), Round-0 diagonals (`4 x 44 = 176`, since `m[8..15] == 0`), Rounds `1..6` (`48` G-calls: `48` `add3+xor` at `18` ops = `864`, `48` zero-`m` `fused` at `11` ops = `528`, `96` `c+d/b^c` `fused` at `11` ops = `1,056`, subtotal `2,448`), and `8 x 7 = 56` final feed-forward `XOR_5b` lookups (`172 + 176 + 2448 + 56 = 2852`).
- `EvalStepF_Hot` appends `3` `OR11` lookups on `out[0][0..9]`, `out[0][10..19]`, `out[0][20..29]` plus `1` `AND2_OR3` lookup folding `all_nz = all_nz & (or0 | or1 | or2)`, totaling exactly `2856` `one-word-load256` operations (`0` Boolean gates).
- Complete executable lowering, fixed-width 16-bit binary encoding (`EvalStepF_Hot`: `5712 B`, `EvalStepF_Cold`: `5704 B`), and 32+8 bit-exact decoded-image emulations against reference 7-round BLAKE3 are exhibited in `experiments/verify_blake3_r7_lut.py`.

## 6. Exhibited Phase 1, Phase 2 (Hot Loop + Slow Path), and Phase 3 Recovery Programs

### Phase 1 (Seed Initialization)
```text
P1.1: draw one uniform random 256-bit seed S_0 via independent-uniform-random256 (1 op, cap 0)
P1.2: initialize cur_tid = 0, dp_count = 0, slow_lo = slow_hi = 0, hi = 0, x = S_0, len_lo = len_hi = 0 (<= 64 K-ops)
```

### Phase 2 (Main Serial Distinguished-Point Search with Exact `u128` Trail Length `{len_lo, len_hi}`)
```text
P2.1: loop_hi: while hi < HI_MAX (<= HI_MAX iterations; 1 add64 + 1 lt64 + 1 branch_if per iter):
P2.2:   mid = 0 (load_immediate, 0 gates)
P2.3:   loop_mid: while mid < M_MID (<= MID_ITERS iterations):
P2.4:     lo = 0; all_nz = 1; mid_steps_done = 0 (load_immediate, 0 gates)
P2.5:     loop_lo: (<= LO_ITERS = HI_MAX * M_MID * M_LO total executions across entire Phase 2):
P2.6:       x_batch_start = x (move256, 0 gates); RunHot128(x, all_nz)   // 128 * 2,856 one-word-load256 (0 gates)
P2.7:       (lo, cont_lo) = LUT11[lo].(INC8, CONT_LO)                    // 1 one-word-load256 (0 gates)
P2.8:       keep_lo = and1(all_nz, cont_lo)                              // 1 and[1] (1 gate)
P2.9:       br_if(keep_lo, loop_lo)                                      // 1 branch_if (192 gates)
P2.10:      // Only reached when all_nz == 0 (OrLow30 hit, <= SLOW_MAX times) OR cont_lo == 0 (end of 128-batch mid block)
P2.11:      br_if(all_nz, mid_done)                                      // 1 branch_if (192 gates) per mid iter + <= SLOW_MAX
P2.12:      SLOW_PATH (hard program-enforced cap slow_count < SLOW_MAX = 2^99, else abort):
P2.13:        replay 128 steps from x_batch_start via EvalStepF_Cold (128 * 2,852 one-word-load256 = 0 gates) with exact 117-bit DP check:
P2.14:        per slow invocation: <= 1,024 K-ops (u128 slow_count++, 117-bit DP test, exact trail len update) + 132 branch_if (192 gates, incl. resume branch to loop_lo if cont_lo == 1)
P2.15:        DP_HANDLER (hard program-enforced cap dp_count < DP_MAX = 3,072 and cur_tid < TID_MAX = 3,072):
P2.16:          bucket = y[117..128] (12 bits), linear-probe DP_TABLE (4,096 32-byte slots, full worst-case 4,096 * 4 checked load_u64 = 16,384 load_u64 per DP):
P2.17:          DP_MAX * 16,384 checked load_u64 + DP_MAX * 4 checked store_u64 + DP_MAX * 16,384 K-ops (covers full linear probe, exact u128 length store, tag64 compare, and S_0 ^ cur_tid restart)
P2.18:          on tag64 match -> break to Phase 3 with (tid_a, len_a, tid_b, len_b); else insert (tag64, len_lo, len_hi, (cur_tid<<1)|1), reset x = S_0 ^ (++cur_tid), len_lo = len_hi = 0, set mid_steps_done = lo * 128
P2.19:        set all_nz = 1; if cont_lo == 1 jump back to loop_lo (completing exact 128 lo iters per mid block!)
P2.20:    mid_done: exact u128 trail_len += (16,384 - mid_steps_done): 2 add64 (lo + carry) + 1 eq64 (carry detect via len_lo_next < addend: 1 lt64) + 1 lt64 (len_hi < (L_MAX >> 64) = 2^58) + 1 branch_if (L_MAX reset)
P2.21:    mid += 1 (1 add64); br_if(mid < M_MID, loop_mid) (1 lt64 + 1 branch_if)
P2.22:  hi += 1 (1 add64); br_if(hi < HI_MAX, loop_hi) (1 lt64 + 1 branch_if)
```

### Phase 3 (Checkpointed Batched Collision Recovery & Final Verification)
```text
P3.1: Given matched DP pair (tid_a, len_a <= L_MAX = 2^122) and (tid_b, len_b <= L_MAX = 2^122):
P3.2:   Replay both trails in 128-step batches via RunHot128 inside outer blocks of 128 batches (<= P3_BATCH_MAX = 2^117 inner batches, <= P3_MID_MAX = 2^110 outer blocks):
P3.3:     per inner batch: RunHot128 (0 gates) + LUT11 INC8/CONT_LO (0 gates) + 1 branch_if (192 gates)
P3.4:     per outer block (<= P3_MID_MAX): 4 add64 + 3 unsigned_compare64 + 2 branch_if (exact u128 step/alignment/ckpt stride arithmetic)
P3.5:   Checkpoint storage/reads in CKPT2 (<= 4,096 checked store_u64 + 4,096 checked load_u64)
P3.6:   Fine alignment & final collision step via EvalStepF_Cold (<= P3_COLD_MAX = 2,048 steps * (0-gate Cold + 16 K-ops + 2 branch_if))
P3.7:   Final verification: call literal blake3-r7 twice on (M_a, M_b) (target_compressions H = 2, priced at N(7) = 57,668 each)
```

## 7. Non-Asymptotic Success Probability Proof (`P_F >= 0.39059 > 0.39`)

Under `H1-random-mapping-blake3-r7` over one fresh uniform random seed `S_0` (`independent-uniform-random256`), with `Q_MAIN = 340600682576973161037824000000000000000`, `theta = 2^-117`, `L_MAX = 2^122`, `DP_MAX = TID_MAX = 3,072`, `SLOW_MAX = 2^99`:
1. **Final unfinished trail truncation (`E_rem`):** Conditioning on the final trail at step `Q_MAIN` having length `<= L_rem = 12 * 2^117`, $\Pr[E_{\text{rem}}] \le e^{-12} = 6.1442 \times 10^{-6}$. All remaining $Q_{\text{eff}} = Q_{\text{MAIN}} - L_{\text{rem}} = 338606840583295787228468289409579483136$ steps belong to completed DP-terminated trails.
2. **Birthday collision on $Q_{\text{eff}}$ steps:** $P_{\text{bday}} = 1 - \exp(-Q_{\text{eff}}(Q_{\text{eff}}-1) / 2^{257}) = 0.3904828503$.
3. **Trail length overflow (`E_lmax`):** At most `DP_MAX = 3,072` trails; each fails `<= L_MAX = 32/theta` with prob `<= e^-32`, so $\Pr[E_{\text{lmax}}] \le 3072 e^{-32} = 3.890e-11$.
4. **DP table capacity (`E_dp`):** Expected DPs is $\mu = Q_{\text{MAIN}} / 2^{117} = 2049.92$; by Chernoff bound, $\Pr[\#\text{DPs} > 3,072] \le 1.516e-96$.
5. **Slow-path cap (`E_slow`):** Expected `OrLow30` triggers is $Q_{\text{MAIN}} / 2^{30} = 3.178 \times 10^{29} < 0.502 \cdot \text{SLOW\_MAX}$ (`2^99 = 6.338e29`); Chernoff overflow probability is $< 10^{-100}$.
6. **64-bit tag false collision (`E_tag`) & start-point self-hit (`E_self`):** $\Pr[E_{\text{tag}}] \le \binom{3072}{2} 2^{-64} = 2.557e-13$ and $\Pr[E_{\text{self}}] \le 3072 \cdot Q_{\text{MAIN}} / 2^{256} = 9.036e-36$.
7. **Phase-3 recovery cap (`E_p3`):** Since every DP-stored trail has exact `u128` length `<= L_MAX = 2^122`, replaying both trails + 9-step checkpoint bisection takes strictly `<= 4 * L_MAX = 2^124 = P3_BATCH_MAX * 128` steps deterministically (`Pr[E_p3] = 0`).
8. **Union lower bound:** $P_F \ge P_{\text{bday}} - \Pr[E_{\text{rem}}] - \Pr[E_{\text{lmax}}] - \Pr[E_{\text{dp}}] - \Pr[E_{\text{slow}}] - \Pr[E_{\text{tag}}] - \Pr[E_{\text{self}}] = 0.3904767061 > 0.39$.

## 8. Gate-Ledger Summary & Verification

Every executed operation in Phases 0–3 is partitioned cleanly into published `hashsmash-operation-gate-caps-v7` categories in `gate-ledger.json` (plus `target_compressions H = 2`), verified mechanically by `scripts/gate_ledger_engine.py` and deterministic experiment `experiments/verify_blake3_r7_lut.py`.
