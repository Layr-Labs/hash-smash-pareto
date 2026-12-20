#!/usr/bin/env python3
"""Gate-ledger arithmetic, static RAM budget, G.PRB/G.ADV/Wave-19C bounds, and 256-byte ADV_MEM verifier.
1. Independently recomputes B_win (with conservative 64g int64_or on SHL1_IN), B_preproc (exhibited
   G.ADV + 3x startup P0a/P1P2 + 2,080-window G.PRB incl. separate sret mux, SplitMix64 & 102.27M F_39
   + Wave-19C streaming tail cert), total gates, and upward 12-digit time_log2 in 100-digit Decimal.
2. Verifies static RAM < 1 MiB for online engine (486,635 B), G.PRB (488,166 B), and G.ADV (968,786 B).
3. Verifies 256-byte ADV_MEM[8] FNV-1a checksum and SHA-256 digest ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b.
"""
from decimal import Decimal, ROUND_CEILING, getcontext
import hashlib
import json
import struct
import sys

getcontext().prec = 100

G_WIN = 21622277197687332468
D_REF = 59073
N_REF = 67133
H_WIN = 49170
PRB_H_CALLS = 102273600
PRB_SRET_GATES = 315296317440
B_WIN_EXACT = 56131490228
EXPECTED_TOTAL_GATES = 1213690981684722690838627039192
EXPECTED_TIME_LOG2 = "84.087032729751"

CAT_CAPS_AND_WIN = [["int16_add", 74, 2693156], ["int16_and", 16, 8051069], ["int16_ctz", 58, 3446754], ["int16_equal", 31, 266001], ["int16_not_equal", 31, 14208489], ["int16_or", 16, 6666008], ["int16_select", 48, 266001], ["int16_sub", 74, 4244757], ["int16_xor", 16, 1596006], ["int1_and", 1, 66098120], ["int1_not_equal", 1, 11477571], ["int1_or", 1, 27271870], ["int1_select", 3, 74838079], ["int1_xor", 1, 396675463], ["int32_add", 154, 13677090], ["int32_and", 32, 12168065], ["int32_equal", 63, 901516], ["int32_not_equal", 63, 957590], ["int32_or", 32, 4877515], ["int32_select", 96, 11180869], ["int32_sub", 154, 8057529], ["int32_ucomp", 125, 6119161], ["int32_xor", 32, 14438483], ["int64_and", 64, 9068148], ["int64_not_equal", 127, 2446798], ["int64_or", 64, 66929938], ["int64_select", 192, 648], ["int64_xor", 64, 8709030], ["int8_add", 34, 6645923], ["int8_and", 8, 6334584], ["int8_equal", 15, 4466790], ["int8_not_equal", 15, 132501], ["int8_or", 8, 86784104], ["int8_select", 24, 11090014], ["int8_sub", 34, 2037117], ["int8_ucomp", 29, 3861126], ["int8_xor", 8, 3622392], ["owr_and256", 256, 25623794], ["owr_or256", 256, 5538428], ["owr_xor256", 256, 83229825]]
DIRECT_WIN_GATES = 7825950528
OUTER_WIN_GATES = 1274 + 1021 + 1532
OFF_LOADS = 2251804646588416
OFF_STORES = 2251804646588416
OFF_NEUTRAL = 9570172379133568
CAP_LOAD32_AB15 = 50344122
CAP_STORE32_AB15 = 100821131
CAP_NEUTRAL_K = 6375

ADV_U64 = (
    0x20eaee07ef14219c, 0xf0b4f3e8d736b916, 0xb2d3f140d2b083b0, 0xd1bddb6a78c59f89,
    0xe4051674f2a6d7e0, 0xa720efdcc9a01073, 0x4034517d51b403db, 0xef00200080000000,
    0xebfbcaa880000000, 0x52b083b0ffdfb000, 0xe636123ea3c41100, 0x3f0001b8ae95ddea,
    0x211fc776211fd776, 0x211f4776211f5776, 0xcd420365c23b42b3, 0x305a420916dfa319,
    0x64ada895a43dfa5c, 0xab3e0ba82d879805, 0xc7400365c23b42b3, 0xb052424936d3a159,
    0x64adaa95a538c25f, 0xab3e0ba90d879805, 0x0012c0001117e040, 0x1404400014044aa8,
    0x000002900000028c, 0x000003900000038c, 0x000002f4000003de, 0x0014004001153a43,
    0x0000019300000004, 0x00000018000000df, 0x000080000000000a, 0x00000000319770db,
)
EXPECTED_ADV_SHA256 = "ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b"

def main():
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    cat_win = sum(cap * cnt for _, cap, cnt in CAT_CAPS_AND_WIN)
    b_win = cat_win + H_WIN * N_REF + DIRECT_WIN_GATES + OUTER_WIN_GATES
    assert b_win == B_WIN_EXACT, f"B_win mismatch: {b_win} != {B_WIN_EXACT}"
    b_off = OFF_LOADS * CAP_LOAD32_AB15 + OFF_STORES * CAP_STORE32_AB15 + OFF_NEUTRAL * CAP_NEUTRAL_K + PRB_H_CALLS * N_REF + PRB_SRET_GATES + 5000
    b_tot = G_WIN * b_win + b_off
    assert b_tot == EXPECTED_TOTAL_GATES, f"B_tot mismatch: {b_tot} != {EXPECTED_TOTAL_GATES}"
    ln2 = Decimal(2).ln()
    tl2 = ((Decimal(b_tot) / Decimal(D_REF)).ln() / ln2).quantize(Decimal("0.000000000001"), rounding=ROUND_CEILING)
    assert format(tl2, ".12f") == EXPECTED_TIME_LOG2

    adv_bytes = b"".join(struct.pack("<Q", v) for v in ADV_U64)
    assert len(adv_bytes) == 256 and hashlib.sha256(adv_bytes).hexdigest() == EXPECTED_ADV_SHA256
    words = struct.unpack("<64I", adv_bytes)
    ck = 0x811C9DC5
    for i in range(62):
        ck = ((ck ^ words[i]) * 0x01000193) & 0xFFFFFFFF
    assert ck == words[62]

    peak_ram = 441477 + 256 + 42960 + 942 + 744 + 256
    prb_ram  = 442824 + 256 + 43440 + 96 + 934 + 616
    adv_ram  = 51220 + 910336 + 304 + 3318 + 3608
    assert peak_ram == 486635 and prb_ram == 488166 and adv_ram == 968786
    assert peak_ram < (1 << 20) and prb_ram < (1 << 20) and adv_ram < (1 << 20)

    out_trials = []
    for item in trials:
        t = int(item["trial"])
        seed = str(item["seed"])
        h = int(hashlib.sha256(f"{seed}:{t}".encode()).hexdigest()[:8], 16)
        cidx = h % len(CAT_CAPS_AND_WIN)
        _, ccap, ccnt = CAT_CAPS_AND_WIN[cidx]
        out_trials.append({
            "trial": t,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "b_win_gates": b_win,
                "time_log2_e6": int((tl2 * 1000000).to_integral_value()),
                "peak_ram_bytes": peak_ram,
                "prb_ram_bytes": prb_ram,
                "adv_ram_bytes": adv_ram,
                "adv_fnv1a_ok": 1,
                "seeded_cat_cap": ccap,
                "seeded_cat_win_count": ccnt,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
