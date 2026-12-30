#!/usr/bin/env python3
"""Verify 248 B (adv=9) O=18 spine advice -> 144 distinct valid S17* targets and ab=13 cap."""
import json, sys

MASK32 = 0xffffffff
def rotr(x, n): return ((x >> n) | (x << (32 - n))) & MASK32
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(e, f, g): return g ^ (e & (f ^ g))
def maj(a, b, c): return b ^ ((a ^ b) & (b ^ c))

O18 = [
    0xf77ffbee, 0xf77ffbf2, 0xf77ffbfe, 0xf77ffc02, 0xf77ffc0e,
    0xf7800bf6, 0xf7800bfa, 0xf7800c06, 0xf7800c0a,
    0xf7fffbf0, 0xf7fffbf4, 0xf7fffc00, 0xf7fffc04,
    0xf8000bec, 0xf8000bf8, 0xf8000bfc, 0xf8000c08, 0xf8000c0c,
]
CORE_G17 = 0x3b283423
EL14, ER14 = 0x907c348b, 0x907c34a3
AL15, AR15, EL15, ER15 = 0x8febcbbe, 0xafffc9fe, 0xb079c1a7, 0x907dc1a7
AL16, AR16, EL16, ER16 = 0xc647ca46, 0xc045ca46, 0x542b7058, 0x542b5258
A17, EL17, ER17 = 0xcfa71a15, 0xfbcdc570, 0xfac58d71
DX17, DE17 = 0x01084801, 0xfef7c801
OT_STEP, DT_STEP, PAIR_STEP = 0x00000080, 0x08000400, 0x00200000

def chk(dl):
    wl = (CORE_G17 + dl) & MASK32
    wr = wl ^ 0x80000000
    if ((s1(wr) - s1(wl)) & MASK32) != 0x00203000: return False
    if ((s0(wr) - s0(wl)) & MASK32) != 0x11002000: return False
    el = (EL17 + dl) & MASK32
    er = (ER17 + dl) & MASK32
    al = (A17 + dl) & MASK32
    if (el ^ er) != DX17 or ((er - el) & MASK32) != DE17 or (al >> 31) != 1: return False
    dt1 = ((ER14 - EL14) + (S1(er) - S1(el)) + (ch(er, ER16, ER15) - ch(el, EL16, EL15))) & MASK32
    dt2 = (maj(al, AR16, AR15) - maj(al, AL16, AL15)) & MASK32
    return dt1 == 0x7fffffc0 and dt2 == 0x00000040

def main():
    req = json.loads(sys.stdin.read())
    all_d = []
    for base in O18:
        for k in range(4):
            ak = (base + (OT_STEP if (k & 1) else 0) + (DT_STEP if (k & 2) else 0)) & MASK32
            bk = (ak - PAIR_STEP) & MASK32
            assert chk(ak) and chk(bk)
            all_d.extend([ak, bk])
    assert len(all_d) == 144 and len(set(all_d)) == 144
    assert O18 == sorted(O18) and len(set(O18)) == 18
    neg_o18 = not chk((O18[0] + 1) & MASK32)
    neg_ot = not chk((O18[0] + OT_STEP + 1) & MASK32)
    neg_pair = not chk((O18[0] - PAIR_STEP - 1) & MASK32)
    assert neg_o18 and neg_ot and neg_pair
    appc_bytes = (1 << 13) * 8 * 4
    sum_ram = appc_bytes + 465538 + 1517 + 32768 + 248
    assert sum_ram == 762215 and sum_ram <= (1 << 20)
    obs = {"octets": 18, "pairs": 72, "valid_targets": 144, "unique_targets": 144, "neg_rejected": 3, "appc_bytes": appc_bytes, "peak_ram_b": sum_ram}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
