#!/usr/bin/env python3
"""
r41_exp.py — Self-contained Docker-isolated Python experiment program for SHA-256 R41
3-block fixed-Block-1 M_1 || M_2(x) || PAD3 message family.
Serves `bssha-n16` and `proj-k0-w256` on stdin JSON for the HashSmash experiment runner,
returning genuine 128-byte distinct message pairs whose complete 3-block 41-step SHA-256
digests agree in the low 16 bits.
"""
import hashlib
import json
import sys

NR = 41
M32 = 0xFFFFFFFF
K64 = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
)
M1_WORDS = [0] * 14 + [0x8771C48C, 0x00002560]
M1_BYTES = b"".join(w.to_bytes(4, "big") for w in M1_WORDS)
IV2 = (0x0CEA8313, 0x6C8BD5B2, 0x60639A43, 0xC4F8E767, 0x5F7C920C, 0xEE6ABF96, 0xD4C59404, 0xBDF969E0)
PW = (0xBDB54642, 0x620909C2, 0xA969A32E, 0x24782C9B, 0xC5B334FE, 0xF2245E5C, 0x554F003A, 0x35F60E18)
OFFSET = set([10, 11, 15])
CPOS = tuple((-K64[8 + k]) & M32 if (8 + k) in OFFSET else 0 for k in range(8))


def _exp_pad3():
    W = [0x80000000] + [0] * 14 + [1024]
    for i in range(16, NR):
        x, y = W[i - 15], W[i - 2]
        s0 = ((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)
        s1 = ((y >> 17) | (y << 15)) ^ ((y >> 19) | (y << 13)) ^ (y >> 10)
        W.append((W[i - 16] + s0 + W[i - 7] + s1) & M32)
    return tuple((K64[i] + W[i]) & M32 for i in range(NR))


KW3 = _exp_pad3()
# Round-8 working state after PW[0..7] is fixed: (0,0,0,0,0,0,-K_9,K_9-K_8)
ST8 = (0, 0, 0, 0, 0, 0, (-K64[9]) & M32, (K64[9] - K64[8]) & M32)
PW_LIST = list(PW)
K_NR = K64[:NR]


def digest_rN_from_x(x: int) -> int:
    W = PW_LIST + [(((x >> (32 * (7 - k))) & M32) + CPOS[k]) & M32 for k in range(8)]
    for i in range(16, NR):
        u, v = W[i - 15], W[i - 2]
        s0 = ((u >> 7) | (u << 25)) ^ ((u >> 18) | (u << 14)) ^ (u >> 3)
        s1 = ((v >> 17) | (v << 15)) ^ ((v >> 19) | (v << 13)) ^ (v >> 10)
        W.append((W[i - 16] + s0 + W[i - 7] + s1) & M32)
    a, b, c, d, e, f, g, h = ST8
    for i in range(8, NR):
        S1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        t1 = (h + S1 + ((e & f) ^ (~e & g)) + K_NR[i] + W[i]) & M32
        S0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t2 = (S0 + ((a & b) ^ (a & c) ^ (b & c))) & M32
        a, b, c, d, e, f, g, h = (t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g
    cv2 = (
        (IV2[0] + a) & M32, (IV2[1] + b) & M32, (IV2[2] + c) & M32, (IV2[3] + d) & M32,
        (IV2[4] + e) & M32, (IV2[5] + f) & M32, (IV2[6] + g) & M32, (IV2[7] + h) & M32,
    )
    a, b, c, d, e, f, g, h = cv2
    for kw in KW3:
        S1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        t1 = (h + S1 + ((e & f) ^ (~e & g)) + kw) & M32
        S0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t2 = (S0 + ((a & b) ^ (a & c) ^ (b & c))) & M32
        a, b, c, d, e, f, g, h = (t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g
    return (cv2[7] + h) & 0xFFFF


def message_v9(x: int) -> bytes:
    m2 = PW_LIST + [(((x >> (32 * (7 - k))) & M32) + CPOS[k]) & M32 for k in range(8)]
    return M1_BYTES + b"".join(w.to_bytes(4, "big") for w in m2)


def derive(seed: str, tag: str, bits: int = 256) -> int:
    v = int.from_bytes(hashlib.sha256(f"{seed}:{tag}".encode()).digest(), "big")
    return v & ((1 << bits) - 1)


def run_n16_trial(seed: str):
    # Width-16 birthday collision check on g16(x) = low 16 bits of 3-block R41 digest of M(x), x < 2^16
    seen = {}
    x0 = derive(seed, "t", 16)
    x = x0
    for step in range(384):
        y = digest_rN_from_x(x)
        if y in seen and seen[y] != x:
            return message_v9(seen[y]), message_v9(x), {"target_ok": 1, "steps": step + 1}
        seen[y] = x
        x = (y + 1 + step) & 0xFFFF if y == x else y
    return None, None, {"target_ok": 0, "steps": 384}


def run_proj_trial(seed: str, tr: int):
    src = tr % 3
    if src == 0:
        xs = [derive(seed, f"u{i}", 256) for i in range(256)]
    elif src == 1:
        r = derive(seed, "r", 256)
        xs = [(r + i) & ((1 << 256) - 1) for i in range(256)]
    else:
        r = derive(seed, "c0", 256)
        xs = [(r ^ (i * 0x9E3779B97F4A7C15)) & ((1 << 256) - 1) for i in range(256)]
    first = {}
    pair = None
    dups = 0
    for xv in xs:
        low16 = digest_rN_from_x(xv)
        if low16 in first:
            dups += 1
            if pair is None and first[low16] != xv:
                pair = (first[low16], xv)
        else:
            first[low16] = xv
    obs = {"source": src, "dup_w0": dups}
    if pair is None:
        return None, None, obs
    return message_v9(pair[0]), message_v9(pair[1]), obs


def serve(req: dict) -> dict:
    eid = req["experiment_id"]
    out = []
    for t in req["trials"]:
        if eid == "bssha-n16":
            a, b, obs = run_n16_trial(t["seed"])
        elif eid == "proj-k0-w256":
            a, b, obs = run_proj_trial(t["seed"], t["trial"])
        else:
            raise ValueError(f"unknown experiment: {eid}")
        out.append({
            "trial": t["trial"],
            "message_a_hex": a.hex() if a else None,
            "message_b_hex": b.hex() if b else None,
            "observations": obs,
        })
    return {"schema_version": 1, "trials": out}


if __name__ == "__main__":
    json.dump(serve(json.load(sys.stdin)), sys.stdout)
