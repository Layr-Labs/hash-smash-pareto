#!/usr/bin/env python3
"""Organizer-run pair emitter for poseidon-orchard-r11-prefix-v1.

Samples canonical nonzero t uniformly from [1, P - 1] via SHA-256 rejection
sampling (full 255-bit domain, no bitmasking) and maps (t, -t) through the
2-round BBLP bypass line L^(0) into canonical 64-byte (nk || rho) pairs.
Asserts the round-1 capacity invariant directly against pinned Orchard
P128Pow5T3 round-0/round-1 constants (external verifier imports are omitted
because the organizer sandbox executes this script standalone).

NOTE: Does NOT evaluate Poseidon, does NOT factor Q_0, and does NOT test
H1-random-polynomial-qr-root or H2-normal-degree-sequence at degree
m = 381,469,726,562.
"""
import hashlib
import json
import sys

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV5 = 0x333333333333333333333333333333334e9ee0c9a10a60e2e0f0f3f0cccccccd

# Pinned Orchard P128Pow5T3 constants (verified against verifier/poseidon.py)
C0_0 = 0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303
C0_1 = 0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b
C0_2 = 0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8
C1 = (
    0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2,
    0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3,
    0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8,
)
MDS_ROW2 = (
    0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4,
    0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664,
    0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1,
)
K = 0x366c064e11b723c27198f3231eef4007d313b2c9cf936bf376889f3c40ba5534
Y2 = 0x9b2d7e67acf680114704863d53135870423bf02a5b6414ddd79da0955bb7210
CAP_SBOX = pow((1 << 65) + C0_2, 5, P)
MI0 = (
    0x2cc057f3fa14687acc59ffd00de864434543705f35e98ab5c6de463cd1404e6b,
    0x32e7c439f2f967e55fd72b55df208385fadbf8ae7ae24796171840417cab7576,
    0x2eae5df8c3115969f461778abf6c91fa1403db6f50302040942645bd7d4464e0,
)
MI1 = (
    0x7bf368481067199db18b4aefe68d26d13f074fde9a18b29a1ca1516a4a1a6a0,
    0x2aec6906c63f3cf1018a918b9dac5dadbb1d65040c85c1bfe82425bc1b23a059,
    0x952e0243aec2af01215944a64a246b276b2a7139db71b36e0541adf238e0781,
)


def line_pair(t: int) -> bytes:
    if not (0 < t < P):
        raise ValueError("t must be a nonzero canonical Pallas field element")
    t15 = pow(t, INV5, P)
    d0 = (t15 - C1[0]) % P
    d1 = ((K * t15) % P - C1[1]) % P
    d2 = (Y2 - C1[2]) % P
    u0 = (MI0[0] * d0 + MI0[1] * d1 + MI0[2] * d2) % P
    u1 = (MI1[0] * d0 + MI1[1] * d1 + MI1[2] * d2) % P
    # Assert round-1 capacity invariant: MDS_ROW2 dot (u0, u1, (2^65 + C0_2)^5) + C1[2] == Y2
    if (MDS_ROW2[0] * u0 + MDS_ROW2[1] * u1 + MDS_ROW2[2] * CAP_SBOX + C1[2]) % P != Y2:
        raise ValueError("round-1 capacity invariant violated")
    nk = (pow(u0, INV5, P) - C0_0) % P
    rho = (pow(u1, INV5, P) - C0_1) % P
    if not (0 <= nk < P and 0 <= rho < P):
        raise ValueError("noncanonical output coordinate")
    return nk.to_bytes(32, "little") + rho.to_bytes(32, "little")


def sample_nonzero_field(seed_hex: str) -> int:
    ctr = 0
    while True:
        h = hashlib.sha256(f"{seed_hex}:{ctr}".encode("ascii")).digest()
        val = int.from_bytes(h, "little") & ((1 << 255) - 1)
        if 0 < val < P:
            return val
        ctr += 1


def main() -> None:
    req = json.load(sys.stdin)
    out_trials = []
    for item in req["trials"]:
        t = sample_nonzero_field(item["seed"])
        msg_a = line_pair(t)
        msg_b = line_pair(P - t)
        if msg_a == msg_b:
            out_trials.append({
                "trial": item["trial"],
                "message_a_hex": None,
                "message_b_hex": None,
                "observations": {"line_param_bits": t.bit_length(), "distinct": False},
            })
        else:
            out_trials.append({
                "trial": item["trial"],
                "message_a_hex": msg_a.hex(),
                "message_b_hex": msg_b.hex(),
                "observations": {"line_param_bits": t.bit_length(), "distinct": True},
            })
    json.dump({"schema_version": 1, "trials": out_trials}, sys.stdout)


if __name__ == "__main__":
    main()
