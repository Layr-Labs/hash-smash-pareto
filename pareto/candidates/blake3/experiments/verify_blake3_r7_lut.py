#!/usr/bin/env python3
"""Deterministic verification of the 7-round BLAKE3 64 KiB LUT11 0-Boolean-gate kernel,
fixed-width 16-bit native instruction images, 30-bit OrLow30 prefilter, mini checkpointed
binary-search Phase-3 collision recovery, and H1 witness statistics."""
from __future__ import annotations

import hashlib
import json
import struct
import sys

IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7 = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
IV = (IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
M32 = 0xFFFFFFFF

_SCHED = []
_mi = list(range(16))
for _ in range(7):
    _SCHED.append(tuple(_mi))
    _mi = [_mi[i] for i in PERM]
SCHED = tuple(_SCHED)
UNPACK8 = struct.Struct("<8I").unpack
PACK8 = struct.Struct("<8I").pack
UNPACK1 = struct.Struct("<I").unpack_from


def ror32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M32


def blake3_r7_ref(msg32: bytes) -> bytes:
    """Exact 7-round canonical 32-byte unkeyed BLAKE3."""
    m0, m1, m2, m3, m4, m5, m6, m7 = UNPACK8(msg32)
    m = (m0, m1, m2, m3, m4, m5, m6, m7, 0, 0, 0, 0, 0, 0, 0, 0)
    v0, v1, v2, v3, v4, v5, v6, v7 = IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7
    v8, v9, v10, v11, v12, v13, v14, v15 = IV0, IV1, IV2, IV3, 0, 0, 32, 11
    for s in SCHED:
        v0 = (v0 + v4 + m[s[0]]) & M32; x = v12 ^ v0; v12 = ((x >> 16) | (x << 16)) & M32
        v8 = (v8 + v12) & M32; x = v4 ^ v8; v4 = ((x >> 12) | (x << 20)) & M32
        v0 = (v0 + v4 + m[s[1]]) & M32; x = v12 ^ v0; v12 = ((x >> 8) | (x << 24)) & M32
        v8 = (v8 + v12) & M32; x = v4 ^ v8; v4 = ((x >> 7) | (x << 25)) & M32

        v1 = (v1 + v5 + m[s[2]]) & M32; x = v13 ^ v1; v13 = ((x >> 16) | (x << 16)) & M32
        v9 = (v9 + v13) & M32; x = v5 ^ v9; v5 = ((x >> 12) | (x << 20)) & M32
        v1 = (v1 + v5 + m[s[3]]) & M32; x = v13 ^ v1; v13 = ((x >> 8) | (x << 24)) & M32
        v9 = (v9 + v13) & M32; x = v5 ^ v9; v5 = ((x >> 7) | (x << 25)) & M32

        v2 = (v2 + v6 + m[s[4]]) & M32; x = v14 ^ v2; v14 = ((x >> 16) | (x << 16)) & M32
        v10 = (v10 + v14) & M32; x = v6 ^ v10; v6 = ((x >> 12) | (x << 20)) & M32
        v2 = (v2 + v6 + m[s[5]]) & M32; x = v14 ^ v2; v14 = ((x >> 8) | (x << 24)) & M32
        v10 = (v10 + v14) & M32; x = v6 ^ v10; v6 = ((x >> 7) | (x << 25)) & M32

        v3 = (v3 + v7 + m[s[6]]) & M32; x = v15 ^ v3; v15 = ((x >> 16) | (x << 16)) & M32
        v11 = (v11 + v15) & M32; x = v7 ^ v11; v7 = ((x >> 12) | (x << 20)) & M32
        v3 = (v3 + v7 + m[s[7]]) & M32; x = v15 ^ v3; v15 = ((x >> 8) | (x << 24)) & M32
        v11 = (v11 + v15) & M32; x = v7 ^ v11; v7 = ((x >> 7) | (x << 25)) & M32

        v0 = (v0 + v5 + m[s[8]]) & M32; x = v15 ^ v0; v15 = ((x >> 16) | (x << 16)) & M32
        v10 = (v10 + v15) & M32; x = v5 ^ v10; v5 = ((x >> 12) | (x << 20)) & M32
        v0 = (v0 + v5 + m[s[9]]) & M32; x = v15 ^ v0; v15 = ((x >> 8) | (x << 24)) & M32
        v10 = (v10 + v15) & M32; x = v5 ^ v10; v5 = ((x >> 7) | (x << 25)) & M32

        v1 = (v1 + v6 + m[s[10]]) & M32; x = v12 ^ v1; v12 = ((x >> 16) | (x << 16)) & M32
        v11 = (v11 + v12) & M32; x = v6 ^ v11; v6 = ((x >> 12) | (x << 20)) & M32
        v1 = (v1 + v6 + m[s[11]]) & M32; x = v12 ^ v1; v12 = ((x >> 8) | (x << 24)) & M32
        v11 = (v11 + v12) & M32; x = v6 ^ v11; v6 = ((x >> 7) | (x << 25)) & M32

        v2 = (v2 + v7 + m[s[12]]) & M32; x = v13 ^ v2; v13 = ((x >> 16) | (x << 16)) & M32
        v8 = (v8 + v13) & M32; x = v7 ^ v8; v7 = ((x >> 12) | (x << 20)) & M32
        v2 = (v2 + v7 + m[s[13]]) & M32; x = v13 ^ v2; v13 = ((x >> 8) | (x << 24)) & M32
        v8 = (v8 + v13) & M32; x = v7 ^ v8; v7 = ((x >> 7) | (x << 25)) & M32

        v3 = (v3 + v4 + m[s[14]]) & M32; x = v14 ^ v3; v14 = ((x >> 16) | (x << 16)) & M32
        v9 = (v9 + v14) & M32; x = v4 ^ v9; v4 = ((x >> 12) | (x << 20)) & M32
        v3 = (v3 + v4 + m[s[15]]) & M32; x = v14 ^ v3; v14 = ((x >> 8) | (x << 24)) & M32
        v9 = (v9 + v14) & M32; x = v4 ^ v9; v4 = ((x >> 7) | (x << 25)) & M32
    return PACK8(v0 ^ v8, v1 ^ v9, v2 ^ v10, v3 ^ v11, v4 ^ v12, v5 ^ v13, v6 ^ v14, v7 ^ v15)


def build_lut11() -> list[int]:
    lut = [0] * 2048
    for idx in range(2048):
        f0 = (idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)
        f1 = (idx & 31) ^ ((idx >> 5) & 31)
        f2 = (idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3)
        fa, fb, fd, fc = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7, (idx >> 9) & 1
        fs = fa + fb + fc
        f3 = (fs & 7) | (((fs >> 3) & 1) << 3) | ((fd ^ (fs & 7)) << 4)
        f4 = 1 if idx != 0 else 0
        f5 = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        f6 = ((idx & 0xFF) + 1) & 0xFF
        f7 = 1 if (idx & 0xFF) != 127 else 0
        lut[idx] = (
            f0 | (f1 << 6) | (f2 << 11) | (f3 << 16)
            | (f4 << 23) | (f5 << 24) | (f6 << 25) | (f7 << 33)
        )
    return lut


OP_ADD2 = 0
OP_XOR = 1
OP_ADD3 = 2
OP_FUSED = 3
OP_ADD2C = 4
OP_OR10 = 5
OP_FOLD = 6


def compile_blake3_r7_program(hot: bool) -> tuple[bytes, list[tuple]]:
    ops: list[tuple] = []
    words16: list[int] = []

    def emit(kind: int, a: int, b: int, aux: int, meta: tuple) -> None:
        words16.append(((kind & 7) << 13) | ((a & 15) << 9) | ((b & 15) << 5) | (aux & 31))
        ops.append((kind, a, b, aux, meta))

    midx = list(range(16))
    for r in range(7):
        glist = (
            (0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3),
            (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7),
            (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11),
            (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15),
        )
        for gi, (a, b, c, d, xi, yi) in enumerate(glist):
            mx_i, my_i = midx[xi], midx[yi]
            mx_zero, my_zero = (mx_i >= 8), (my_i >= 8)
            if r == 0 and gi < 4:
                k_ab = (IV[a] + IV[b]) & M32
                k_c = IV[c - 8]
                k_d = (0, 0, 32, 11)[d - 12]
                k_b = IV[b]
                for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                    emit(OP_ADD2C, a, mx_i, ch, ("r0_a", sh, wid, (k_ab >> sh) & ((1 << wid) - 1)))
                for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                    emit(OP_ADD2C, c, d, ch, ("r0_c", sh, wid, (k_c >> sh) & ((1 << wid) - 1), k_d, a, k_b, b))
                for ch in range(11):
                    sh = ch * 3
                    emit(OP_ADD3, a, b, ch, ("add3", sh, min(3, 32 - sh), my_i))
                for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                    emit(OP_XOR, d, a, ch, ("xor_rot", sh, wid, 8))
                for ch in range(11):
                    sh = ch * 3
                    emit(OP_FUSED, c, d, ch, ("fused", sh, min(3, 32 - sh), b, 7))
            else:
                if mx_zero:
                    for ch in range(11):
                        sh = ch * 3
                        emit(OP_FUSED, a, b, ch, ("fused", sh, min(3, 32 - sh), d, 16))
                else:
                    for ch in range(11):
                        sh = ch * 3
                        emit(OP_ADD3, a, b, ch, ("add3", sh, min(3, 32 - sh), mx_i))
                    for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                        emit(OP_XOR, d, a, ch, ("xor_rot", sh, wid, 16))
                for ch in range(11):
                    sh = ch * 3
                    emit(OP_FUSED, c, d, ch, ("fused", sh, min(3, 32 - sh), b, 12))
                if my_zero:
                    for ch in range(11):
                        sh = ch * 3
                        emit(OP_FUSED, a, b, ch, ("fused", sh, min(3, 32 - sh), d, 8))
                else:
                    for ch in range(11):
                        sh = ch * 3
                        emit(OP_ADD3, a, b, ch, ("add3", sh, min(3, 32 - sh), my_i))
                    for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                        emit(OP_XOR, d, a, ch, ("xor_rot", sh, wid, 8))
                for ch in range(11):
                    sh = ch * 3
                    emit(OP_FUSED, c, d, ch, ("fused", sh, min(3, 32 - sh), b, 7))
        midx = [midx[i] for i in PERM]

    for i in range(8):
        for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
            emit(OP_XOR, i, i + 8, ch, ("out_xor", sh, wid, 0))

    if hot:
        for ch in range(3):
            emit(OP_OR10, 0, 0, ch, ("or10", ch * 10, 10))
        emit(OP_FOLD, 0, 0, 0, ("fold",))

    return struct.pack(f"<{len(words16)}H", *words16), ops


def exec_program(lut: list[int], ops: list[tuple], msg32: bytes, all_nz_in: int = 1) -> tuple[bytes, int, int]:
    m = list(UNPACK8(msg32))
    v = [0] * 16
    out = [0] * 8
    carry = acc_s = acc_x = n_loads = 0
    or_bits = [0, 0, 0]
    all_nz = all_nz_in
    for kind, a, b, aux, meta in ops:
        if kind == OP_ADD2C:
            tag, sh, wid, kval = meta[0], meta[1], meta[2], meta[3]
            mask = (1 << wid) - 1
            if sh == 0:
                carry = acc_s = 0
                if tag == "r0_c":
                    v[b] = ror32(meta[4] ^ v[meta[5]], 16)
            xval = ((m[b] if tag == "r0_a" else v[b]) >> sh) & mask
            r = lut[(carry << 10) | (kval << 5) | xval] & 0x3F
            n_loads += 1
            acc_s |= (r & mask) << sh
            carry = (r >> 5) & 1
            if sh == 30:
                v[a] = acc_s
                if tag == "r0_c":
                    v[meta[7]] = ror32(meta[6] ^ v[a], 12)
        elif kind == OP_ADD3:
            _, sh, wid, mi = meta
            mask = (1 << wid) - 1
            if sh == 0:
                carry = acc_s = 0
            r = (lut[(carry << 9) | (((m[mi] >> sh) & mask) << 6) | (((v[b] >> sh) & mask) << 3) | ((v[a] >> sh) & mask)] >> 11) & 0x1F
            n_loads += 1
            acc_s |= (r & mask) << sh
            carry = (r >> 3) & 3
            if sh == 30:
                v[a] = acc_s
        elif kind == OP_XOR:
            tag, sh, wid, rot = meta
            mask = (1 << wid) - 1
            if sh == 0:
                acc_x = 0
            r = (lut[(((v[b] >> sh) & mask) << 5) | ((v[a] >> sh) & mask)] >> 6) & mask
            n_loads += 1
            acc_x |= r << sh
            if sh == 30:
                if tag == "out_xor":
                    out[a] = acc_x
                else:
                    v[a] = ror32(acc_x, rot)
        elif kind == OP_FUSED:
            _, sh, wid, d_reg, rot = meta
            mask = (1 << wid) - 1
            if sh == 0:
                carry = acc_s = acc_x = 0
            r = (lut[(carry << 9) | (((v[d_reg] >> sh) & mask) << 6) | (((v[b] >> sh) & mask) << 3) | ((v[a] >> sh) & mask)] >> 16) & 0x7F
            n_loads += 1
            acc_s |= (r & mask) << sh
            carry = (r >> 3) & 1
            acc_x |= ((r >> 4) & mask) << sh
            if sh == 30:
                v[a] = acc_s
                v[d_reg] = ror32(acc_x, rot)
        elif kind == OP_OR10:
            or_bits[aux] = (lut[(out[0] >> meta[1]) & 0x3FF] >> 23) & 1
            n_loads += 1
        elif kind == OP_FOLD:
            all_nz = (lut[(all_nz << 3) | (or_bits[2] << 2) | (or_bits[1] << 1) | or_bits[0]] >> 24) & 1
            n_loads += 1
    return PACK8(*out), all_nz, n_loads


def step_n(x: bytes, n: int) -> bytes:
    for _ in range(n):
        x = blake3_r7_ref(x)
    return x


def phase3_checkpoint_recover(s0_int: int, tid_a: int, len_a: int, tid_b: int, len_b: int, mask: int) -> tuple[bytes, bytes] | None:
    """Mini exact Phase-3 checkpointed binary-search recovery matching proof.md Section 6.4."""
    xa = (s0_int ^ tid_a).to_bytes(32, "little")
    xb = (s0_int ^ tid_b).to_bytes(32, "little")
    if len_a > len_b:
        xa = step_n(xa, len_a - len_b)
        L = len_b
    else:
        xb = step_n(xb, len_b - len_a)
        L = len_a
    if xa == xb or L == 0:
        return None
    # Build checkpoints every stride = max(1, L // 8) steps along both aligned trails
    stride = max(1, L // 8)
    ckpt_a = [xa]
    ckpt_b = [xb]
    ca, cb = xa, xb
    rem = L
    while rem > 0:
        st = min(stride, rem)
        ca = step_n(ca, st)
        cb = step_n(cb, st)
        ckpt_a.append(ca)
        ckpt_b.append(cb)
        rem -= st
    # Binary search for first checkpoint index hi where digests match on mask
    lo, hi = 0, len(ckpt_a) - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (UNPACK1(ckpt_a[mid], 0)[0] & mask) == (UNPACK1(ckpt_b[mid], 0)[0] & mask):
            hi = mid
        else:
            lo = mid
    # Fine linear scan inside the bracket [lo*stride, hi*stride]
    pa, pb = ckpt_a[lo], ckpt_b[lo]
    for _ in range(stride + 1):
        ya, yb = blake3_r7_ref(pa), blake3_r7_ref(pb)
        if pa != pb and (UNPACK1(ya, 0)[0] & mask) == (UNPACK1(yb, 0)[0] & mask):
            return pa, pb
        pa, pb = ya, yb
    return None


def run_mini_dp_collision(seed_bytes: bytes) -> tuple[bytes, bytes, int, int, int]:
    """Serial DP walk on canonical 32-byte BLAKE3-r7 (12-bit prefix mask ff0f00..00)."""
    mask = 0x0FFF
    dp_mask = 0x07
    s0_int = int.from_bytes(hashlib.sha256(b"b3r7-s0-" + seed_bytes).digest(), "little")
    table: dict[int, tuple[int, int]] = {}
    steps_tot = dp_hits = pref_hits = 0
    for tid in range(4096):
        x = (s0_int ^ tid).to_bytes(32, "little")
        for step in range(1, 513):
            y = blake3_r7_ref(x)
            steps_tot += 1
            y_lo = UNPACK1(y, 0)[0]
            if (y_lo & 0xFF) == 0:
                pref_hits += 1
            if (y_lo & dp_mask) == 0:
                dp_hits += 1
                key = y_lo & mask
                if key in table:
                    tid0, len0 = table[key]
                    rec = phase3_checkpoint_recover(s0_int, tid0, len0, tid, step, mask)
                    if rec is not None:
                        return rec[0], rec[1], steps_tot, dp_hits, pref_hits
                else:
                    table[key] = (tid, step)
                break
            x = y
    raise RuntimeError("mini DP walk failed")


def main() -> None:
    req = json.loads(sys.stdin.read())
    lut = build_lut11()
    hot_img, hot_ops = compile_blake3_r7_program(hot=True)
    cold_img, cold_ops = compile_blake3_r7_program(hot=False)

    # 1. Exhaustive 2,048-word LUT11 field & counter self-check
    for idx in range(2048):
        w = lut[idx]
        assert (w & 0x3F) == ((idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1))
        assert ((w >> 6) & 31) == ((idx & 31) ^ ((idx >> 5) & 31))
        assert ((w >> 11) & 31) == ((idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3))
        fa, fb, fd, fc = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7, (idx >> 9) & 1
        fs = fa + fb + fc
        assert ((w >> 16) & 0x7F) == ((fs & 7) | (((fs >> 3) & 1) << 3) | ((fd ^ (fs & 7)) << 4))
        assert ((w >> 23) & 1) == (1 if idx != 0 else 0)
        assert ((w >> 24) & 1) == (((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0))
        assert ((w >> 25) & 0xFF) == (((idx & 0xFF) + 1) & 0xFF)
        assert ((w >> 33) & 1) == (1 if (idx & 0xFF) != 127 else 0)

    # 2. Bit-exact decoded native binary emulation check (32 Hot + 8 Cold)
    hot_ok = 0
    for i in range(32):
        msg = hashlib.sha256(f"hot-{i}".encode()).digest()
        got, nz, nl = exec_program(lut, hot_ops, msg, all_nz_in=1)
        ref = blake3_r7_ref(msg)
        assert got == ref and nl == len(hot_ops)
        assert nz == (0 if (UNPACK1(ref, 0)[0] & 0x3FFFFFFF) == 0 else 1)
        _, nz0, _ = exec_program(lut, hot_ops, msg, all_nz_in=0)
        assert nz0 == 0
        hot_ok += 1
    cold_ok = 0
    for i in range(8):
        msg = hashlib.sha256(f"cold-{i}".encode()).digest()
        got, _, nl = exec_program(lut, cold_ops, msg)
        assert got == blake3_r7_ref(msg) and nl == len(cold_ops)
        cold_ok += 1

    # 3. Execute all organizer trials with exact Phase-3 checkpointed bisection + H1 stats
    out_trials = []
    tot_steps = tot_dp = tot_pref = 0
    for tr in req["trials"]:
        idx = tr["trial"]
        ma, mb, stp, dph, pfh = run_mini_dp_collision(bytes.fromhex(tr["seed"]))
        tot_steps += stp; tot_dp += dph; tot_pref += pfh
        out_trials.append({
            "trial": idx,
            "message_a_hex": ma.hex(),
            "message_b_hex": mb.hex(),
            "observations": {"steps": stp, "dp_hits": dph, "pref_hits": pfh},
        })
    # Attach aggregate summary & bit-exact check counters to trial 0 (<= 16 obs limit!)
    n_tr = max(1, len(out_trials))
    out_trials[0]["observations"] = {
        "lut_words": len(lut),
        "hot_ops": len(hot_ops),
        "hot_bytes": len(hot_img),
        "cold_ops": len(cold_ops),
        "cold_bytes": len(cold_img),
        "hot_bitexact": hot_ok,
        "cold_bitexact": cold_ok,
        "mean_steps": round(tot_steps / n_tr, 2),
        "tot_dp_hits": tot_dp,
        "tot_pref8_hits": tot_pref,
    }
    print(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
