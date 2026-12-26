#!/usr/bin/env python3
"""Self-contained stdlib fractions.Fraction verifier for Hit7_EL8SWAP O=18 tail cert."""

from decimal import Decimal, getcontext
from fractions import Fraction
import hashlib
import json
import math
import struct
import sys

getcontext().prec = 100

M = 0xFFFFFFFF
ADV_EXPECTED_LEN = 248
ADV_EXPECTED_SHA256 = "a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d"
ADV_CORE44 = (
    0x5388F6C6, 0x569D0BEA, 0x9835A0F0, 0x5E2DB960,
    0x8A4D80CB, 0x479A59F1, 0xB8105C51, 0x5B55A100,
    0xFE24C323, 0x992DDD74, 0xE0F43016, 0x538D83D9, 0x7D7CAACE, 0x3B283423,
    0xCFA71A15, 0xC647CA46, 0x8FEBCBBE, 0xFCCCEE0E, 0xFBCDC570, 0x542B7058, 0xB079C1A7, 0x907C348B,
    0xCFA71A15, 0xC045CA46, 0xAFFFC9FE, 0x7CCCEE4E, 0xFAC58D71, 0x542B5258, 0x907DC1A7, 0x907C34A3,
    0xEEFFE000, 0xEBFBC9A8, 0xFFDFD000, 0x06020000, 0x80000000,
    0xE0C4255C, 0x1485AA8D, 0xD95B41A8, 0xC58ED314, 0x7F106040, 0x4A106040,
    0x01186A41, 0x00082040, 0x00100040,
)
OCTS18 = (
    0xF77FFBEE, 0xF77FFBF2, 0xF77FFBFE, 0xF77FFC02, 0xF77FFC0E, 0xF7800BF6,
    0xF7800BFA, 0xF7800C06, 0xF7800C0A, 0xF7FFFBF0, 0xF7FFFBF4, 0xF7FFFC00,
    0xF7FFFC04, 0xF8000BEC, 0xF8000BF8, 0xF8000BFC, 0xF8000C08, 0xF8000C0C,
)
OFFS8 = (0x0, 0x80, 0x8000400, 0x8000480, 0xFFE00000, 0xFFE00080, 0x7E00400, 0x7E00480)
UNIQ64 = (
    (2769956426558325, 119), (5437535460364725, 120), (5452154809785975, 120), (10987740933560025, 121),
    (10997917118546025, 121), (21750463963919775, 122), (21791046353250975, 122), (21791361064585275, 122),
    (21791361526682775, 122), (21895939862730075, 122), (21913714950428475, 122), (21934026437494875, 122),
    (22159329287344275, 122), (43582721939282925, 123), (43582722876691125, 123), (43582722877453125, 123),
    (43582723814924775, 123), (43582725690551325, 123), (43591761613299825, 123), (43745861830755075, 123),
    (43750974894490875, 123), (43766233555698675, 123), (43908997970958825, 123), (43909936869798375, 123),
    (44073400078569825, 123), (44196158547397275, 123), (44236862091360375, 123), (44236862389377975, 123),
    (44236862391333225, 123), (44236862689350825, 123), (44236863287341275, 123), (44278236014185275, 123),
    (87001827035137125, 124), (87001829229701925, 124), (87001838009536725, 124), (88309797665839425, 124),
    (88637653252969275, 124), (88637653529521275, 124), (88637654644799475, 124), (173840063566349925, 125),
    (174167295975909375, 125), (174330889279407525, 125), (174494509548501225, 125), (175423727746022025, 125),
    (175472060421624975, 125), (175476138138301575, 125), (175523412047297025, 125), (175799923346045625, 125),
    (175801696166490375, 125), (175803356820085425, 125), (175804273161222975, 125), (176783524240521975, 125),
    (700007114729312325, 127), (707789798487777675, 127), (708363563778389775, 127), (1384821048846904275, 128),
    (1408643127457174425, 128), (2768407042649904075, 129), (2793793630818228675, 129), (2812117467098401875, 129),
    (5582433647868157275, 130), (5613518522372065575, 130), (5634679285281857925, 130), (5676498303499159425, 130),
)
IDX144 = (
    55, 35, 22, 23, 58, 35, 22, 23, 17, 30, 22, 23, 17, 30, 22, 23,
    14, 27, 46, 50, 13, 26, 43, 48, 16, 29, 21, 24, 8, 28, 19, 24,
    33, 37, 1, 0, 32, 36, 5, 12, 7, 26, 11, 3, 13, 26, 9, 56,
    41, 26, 10, 4, 15, 53, 20, 24, 17, 30, 22, 23, 17, 30, 22, 23,
    17, 30, 22, 23, 17, 30, 22, 23, 57, 51, 22, 23, 60, 51, 22, 23,
    18, 30, 22, 23, 17, 30, 22, 23, 17, 30, 22, 23, 17, 30, 22, 23,
    17, 30, 22, 23, 17, 30, 22, 23, 62, 35, 22, 23, 42, 51, 22, 23,
    17, 30, 44, 49, 17, 30, 44, 59, 2, 25, 47, 45, 17, 30, 47, 61,
    52, 30, 22, 23, 40, 54, 22, 23, 34, 38, 1, 0, 39, 63, 6, 31,
)
R26_DS0 = (
    0x40017CC1, 0xC0017CC1, 0x3FFE8341, 0xBFFE8341, 0x400184C1, 0xC00184C1, 0x400284C1, 0xC00284C1,
    0x40027CC1, 0xC0027CC1, 0x3FFD8341, 0xBFFD8341, 0x3FFE7B41, 0xBFFE7B41, 0x3FFD7B41, 0xBFFD7B41,
)
R26_DS1 = (
    0xBFFE833F, 0x3FFE833F, 0xC0017CBF, 0x40017CBF, 0xBFFE7B3F, 0x3FFE7B3F, 0xBFFD7B3F, 0x3FFD7B3F,
    0xBFFD833F, 0x3FFD833F, 0xC0027CBF, 0x40027CBF, 0xC00184BF, 0x400184BF, 0xC00284BF, 0x400284BF,
)
R26_NUM = (
    9830400, 9830400, 8388608, 8388608, 5652480, 5652480, 5652480, 5652480,
    5636096, 5636096, 4194304, 4194304, 4194304, 4194304, 4194304, 4194304,
)
TAU_REF = Decimal("-67.736238212044")
P_MAX_REF = Decimal("-67.700293052095")
DELTA0_REF = Fraction(43908997970958825, 1 << 123)
LN2 = Decimal(2).ln()


def rotr32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M


def s0(x: int) -> int:
    return rotr32(x, 7) ^ rotr32(x, 18) ^ (x >> 3)


def s1(x: int) -> int:
    return rotr32(x, 17) ^ rotr32(x, 19) ^ (x >> 10)


def S0(x: int) -> int:
    return rotr32(x, 2) ^ rotr32(x, 13) ^ rotr32(x, 22)


def S1(x: int) -> int:
    return rotr32(x, 6) ^ rotr32(x, 11) ^ rotr32(x, 25)


def ch32(x: int, y: int, z: int) -> int:
    return (x & y) ^ ((~x & M) & z)


def maj32(x: int, y: int, z: int) -> int:
    return (x & y) ^ (x & z) ^ (y & z)


def frac_log2(fr: Fraction) -> Decimal:
    return (Decimal(fr.numerator) / Decimal(fr.denominator)).ln() / LN2


def main() -> int:
    req = json.load(sys.stdin)

    # 1. Verify exact 248-byte advice_o18_v3.bin payload & SHA-256
    words62 = ADV_CORE44 + OCTS18
    blob = struct.pack("<62I", *words62)
    adv_sha = hashlib.sha256(blob).hexdigest()
    if len(blob) != ADV_EXPECTED_LEN or adv_sha != ADV_EXPECTED_SHA256:
        raise AssertionError((len(blob), adv_sha))

    # 2. Verify core algebraic identities from advice payload
    a4, a5, a6, a7 = words62[0:4]
    e8, e9, e10, e11 = words62[4:8]
    w14, w15 = words62[10], words62[11]
    cw11, e7b, ce6, ckp, r2m, r2v = words62[35:41]
    if s1(w14) != 0x9E319168 or s1(w15) != 0x718360D7:
        raise AssertionError("s1(W14/W15) mismatch")
    if ((e11 - a7 - S1(e10) - ch32(e10, e9, e8) - 0x550C7DC3) & M) != cw11:
        raise AssertionError("CW11 mismatch")
    if ((a7 - S0(a6) - maj32(a6, a5, a4)) & M) != e7b:
        raise AssertionError("E7B mismatch")
    if ((a6 - S0(a5)) & M) != ce6:
        raise AssertionError("CE6 mismatch")
    if ((e10 - a6 - S1(e9) - 0x243185BE) & M) != ckp:
        raise AssertionError("CKP mismatch")
    if r2m != (e9 ^ 0x388A39B1) or (r2v & ~r2m) != 0:
        raise AssertionError("R2M/R2V mask mismatch")

    # 3. Verify all 144 O=18 exact Fraction targets (18 octets x 8 offsets)
    if len(OCTS18) != 18 or len(set(OCTS18)) != 18 or len(OFFS8) != 8 or len(IDX144) != 144:
        raise AssertionError("O=18 shape mismatch")
    seen_dk = set()
    fracs = []
    for oi, octv in enumerate(OCTS18):
        for offi, off in enumerate(OFFS8):
            dk = (octv + off) & M
            if dk in seen_dk:
                raise AssertionError(f"duplicate dk {dk:#x}")
            seen_dk.add(dk)
            num, p2 = UNIQ64[IDX144[oi * 8 + offi]]
            fracs.append((Fraction(num, 1 << p2), oi, dk))

    # Exact Fraction ordering (zero floating-point error)
    min_fr, min_oi, min_dk = min(fracs, key=lambda x: x[0])
    max_fr, max_oi, max_dk = max(fracs, key=lambda x: x[0])
    tau_log2 = frac_log2(min_fr)
    pmax_log2 = frac_log2(max_fr)
    if min_dk != 0xF7FFFBF0 or max_dk != 0xF7E00C8C:
        raise AssertionError((hex(min_dk), hex(max_dk)))
    if abs(tau_log2 - TAU_REF) >= Decimal("1e-12") or abs(pmax_log2 - P_MAX_REF) >= Decimal("1e-12"):
        raise AssertionError((str(tau_log2), str(pmax_log2)))
    if DELTA0_REF != Fraction(UNIQ64[22][0], 1 << UNIQ64[22][1]):
        raise AssertionError("delta=0 exact rational mismatch")

    # 4. Exact R26 16-class check
    for ds0, ds1 in zip(R26_DS0, R26_DS1):
        if ((ds0 + ds1) & M) != 0:
            raise AssertionError("R26 ds0+ds1 != 0")
    r26_sum = sum(R26_NUM)
    if r26_sum != 95485952:
        raise AssertionError(r26_sum)

    # 5. Exact rational ov_exact < 2^-70 bound check (B=40,000, B_max=41,769)
    thr_70 = Fraction(1, 1 << 70)
    ov_40k = Fraction(math.comb(40000, 2), 1 << 32) * max_fr
    ov_41769 = Fraction(math.comb(41769, 2), 1 << 32) * max_fr
    ov_41770 = Fraction(math.comb(41770, 2), 1 << 32) * max_fr
    if not (ov_40k < thr_70 and ov_41769 < thr_70 and ov_41770 >= thr_70):
        raise AssertionError("exact O=18 ov_exact B_max=41,769 boundary failed")

    obs0 = {
        "advice_bytes": len(blob),
        "advice_sha256_ok": True,
        "o18_octets": len(OCTS18),
        "o18_targets": len(fracs),
        "o18_unique_rationals": len(UNIQ64),
        "tau_o18_log2": float(tau_log2),
        "p_max_o18_log2": float(pmax_log2),
        "min_dk_f7fffbf0": min_dk == 0xF7FFFBF0,
        "max_dk_f7e00c8c": max_dk == 0xF7E00C8C,
        "r26_sum_num": r26_sum,
        "ov_40k_log2": float(frac_log2(ov_40k)),
        "ov_41769_log2": float(frac_log2(ov_41769)),
        "ov_40k_lt_2m70": ov_40k < thr_70,
        "ov_41769_lt_2m70": ov_41769 < thr_70,
        "ov_41770_ge_2m70": ov_41770 >= thr_70,
        "delta0_num_match": True,
    }
    rows = []
    for t in req["trials"]:
        row = {"trial": t["trial"], "message_a_hex": None, "message_b_hex": None}
        if t["trial"] == 0:
            row["observations"] = obs0
        rows.append(row)
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True, separators=(",", ":"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
