#!/usr/bin/env python3
"""Deterministic verification of the 64-round SHA-256 64 KiB LUT11 0-Boolean-gate kernel,
fixed-width 16-bit native binary instruction images, 30-bit OrLow30 prefilter, mini checkpointed
binary-search Phase-3 collision recovery, and H1 witness statistics."""
from __future__ import annotations

import hashlib
import json
import struct
import sys

H0 = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
K64 = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
M32 = 0xFFFFFFFF
UNPACK8 = struct.Struct(">8I").unpack
PACK8 = struct.Struct(">8I").pack
UNPACK1_LE = struct.Struct("<I").unpack_from


def ror32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M32


def build_lut11() -> list[int]:
    """Build 2,048-word (64 KiB) SHA256_LUT11 deterministically from scratch (Phase 0)."""
    lut = [0] * 2048
    for idx in range(2048):
        # w0[0..5]   (6b): ADD2_5b = (idx&31) + ((idx>>5)&31) + ((idx>>10)&1)
        f0 = (idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)
        # w0[6..10]  (5b): ADD3_3b = (idx&7) + ((idx>>3)&7) + ((idx>>6)&7) + ((idx>>9)&3)
        f1 = (idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3)
        # w0[11..13] (3b): XOR3_3b = (idx&7) ^ ((idx>>3)&7) ^ ((idx>>6)&7)
        a, b, c = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7
        f2 = a ^ b ^ c
        # w0[14..16] (3b): CH_3b   = (a & b) ^ ((~a & 7) & c)
        f3 = (a & b) ^ ((~a & 7) & c)
        # w0[17..19] (3b): MAJ_3b  = (a & b) ^ (a & c) ^ (b & c)
        f4 = (a & b) ^ (a & c) ^ (b & c)
        # w0[20]     (1b): OR11    = 1 if idx != 0 else 0
        f5 = 1 if idx != 0 else 0
        # w0[21]     (1b): AND2_OR3 = ((idx>>3)&1) & (1 if (idx&7)!=0 else 0)
        f6 = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        # w0[22..29] (8b): INC8    = ((idx & 255) + 1) & 255
        f7 = ((idx & 255) + 1) & 255
        # w0[30]     (1b): CONT_LO = 1 if (idx & 255) != 127 else 0
        f8 = 1 if (idx & 255) != 127 else 0
        lut[idx] = (
            f0 | (f1 << 6) | (f2 << 11) | (f3 << 14) | (f4 << 17)
            | (f5 << 20) | (f6 << 21) | (f7 << 22) | (f8 << 30)
        )
    return lut


# Fixed-width 16-bit native instruction opcodes (each = 1 one-word-load256, 0 Boolean gates):
OP_ADD2 = 0
OP_ADD3 = 1
OP_XOR3 = 2
OP_CH   = 3
OP_MAJ  = 4
OP_OR10 = 5
OP_FOLD = 6


def compile_sha256_r64_program(hot: bool) -> tuple[bytes, list[tuple]]:
    """Emit straight-line 16-bit native instruction image for canonical 32-byte 64-round SHA-256."""
    ops: list[tuple] = []
    words16: list[int] = []

    def emit(kind: int, dst: int, aux: int, meta: tuple) -> None:
        words16.append(((kind & 7) << 13) | ((dst & 31) << 8) | (aux & 255))
        ops.append((kind, dst, aux, meta))

    def emit_add2(dst_name: str, x_spec, y_spec) -> None:
        for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
            emit(OP_ADD2, ch, wid, (dst_name, x_spec, y_spec, sh, wid))

    def emit_add3(dst_name: str, x_spec, y_spec, z_spec) -> None:
        for ch in range(11):
            sh = ch * 3
            wid = min(3, 32 - sh)
            emit(OP_ADD3, ch, wid, (dst_name, x_spec, y_spec, z_spec, sh, wid))

    def emit_xor3(dst_name: str, x_spec, y_spec, z_spec) -> None:
        for ch in range(11):
            sh = ch * 3
            wid = min(3, 32 - sh)
            emit(OP_XOR3, ch, wid, (dst_name, x_spec, y_spec, z_spec, sh, wid))

    def emit_ch(dst_name: str, e_spec, f_spec, g_spec) -> None:
        for ch in range(11):
            sh = ch * 3
            wid = min(3, 32 - sh)
            emit(OP_CH, ch, wid, (dst_name, e_spec, f_spec, g_spec, sh, wid))

    def emit_maj(dst_name: str, a_spec, b_spec, c_spec) -> None:
        for ch in range(11):
            sh = ch * 3
            wid = min(3, 32 - sh)
            emit(OP_MAJ, ch, wid, (dst_name, a_spec, b_spec, c_spec, sh, wid))

    # 1. Message expansion W[16..63] for padded 32-byte block:
    #    W[0..7]=x, W[8]=0x80000000, W[9..14]=0, W[15]=256 (compile-time constants!)
    for t in range(16, 64):
        # s1(W[t-2]) = ror(17) ^ ror(19) ^ shr(10)
        emit_xor3("s1", ("W_ror", t - 2, 17), ("W_ror", t - 2, 19), ("W_shr", t - 2, 10))
        # s0(W[t-15]) = ror(7) ^ ror(18) ^ shr(3)
        emit_xor3("s0", ("W_ror", t - 15, 7), ("W_ror", t - 15, 18), ("W_shr", t - 15, 3))
        # W[t] = (s1 + W[t-7] + s0) + W[t-16]
        emit_add3("wt_tmp", ("reg", "s1"), ("W", t - 7), ("reg", "s0"))
        emit_add2(f"W_{t}", ("reg", "wt_tmp"), ("W", t - 16))

    # 2. 64 compression rounds (t = 0..63):
    for t in range(64):
        emit_xor3("S1", ("S_ror", 4, 6), ("S_ror", 4, 11), ("S_ror", 4, 25))
        emit_ch("Ch", ("S", 4), ("S", 5), ("S", 6))
        emit_xor3("S0", ("S_ror", 0, 2), ("S_ror", 0, 13), ("S_ror", 0, 22))
        emit_maj("Maj", ("S", 0), ("S", 1), ("S", 2))
        emit_add3("t1_a", ("S", 7), ("reg", "S1"), ("reg", "Ch"))
        emit_add3("t1", ("reg", "t1_a"), ("W", t), ("const", K64[t]))
        emit_add2("t2", ("reg", "S0"), ("reg", "Maj"))
        emit_add2("e_new", ("S", 3), ("reg", "t1"))
        emit_add2("a_new", ("reg", "t1"), ("reg", "t2"))

    # 3. Feed-forward out[i] = H0[i] + S[i] (8 x 7 = 56 ADD2 ops)
    for i in range(8):
        emit_add2(f"out_{i}", ("S", i), ("const", H0[i]))

    if hot:
        # 30-bit OrLow30 prefilter on out[0][0..29] (3 OR10 + 1 FOLD = 4 ops)
        for ch in range(3):
            emit(OP_OR10, ch, 10, ("or10", ch * 10))
        emit(OP_FOLD, 0, 0, ("fold",))

    return struct.pack(f"<{len(words16)}H", *words16), ops


def exec_program(lut: list[int], ops: list[tuple], msg32: bytes, all_nz_in: int = 1) -> tuple[bytes, int, int]:
    W = list(UNPACK8(msg32)) + [0x80000000, 0, 0, 0, 0, 0, 0, 256] + [0] * 48
    S = list(H0)
    regs = {"s0": 0, "s1": 0, "wt_tmp": 0, "S0": 0, "S1": 0, "Ch": 0, "Maj": 0, "t1_a": 0, "t1": 0, "t2": 0, "e_new": 0, "a_new": 0}
    out = [0] * 8
    carry = acc = n_loads = 0
    or_bits = [0, 0, 0]
    all_nz = all_nz_in

    def get_val(spec) -> int:
        k = spec[0]
        if k == "reg": return regs[spec[1]]
        if k == "const": return spec[1]
        if k == "W": return W[spec[1]]
        if k == "W_ror": return ror32(W[spec[1]], spec[2])
        if k == "W_shr": return W[spec[1]] >> spec[2]
        if k == "S": return S[spec[1]]
        if k == "S_ror": return ror32(S[spec[1]], spec[2])
        raise ValueError(spec)

    def set_val(name: str, val: int) -> None:
        if name.startswith("W_"):
            W[int(name[2:])] = val
        elif name.startswith("out_"):
            out[int(name[4:])] = val
        elif name == "a_new":
            # Round register shift (pure 0-gate wire renaming!)
            S[7], S[6], S[5], S[4], S[3], S[2], S[1], S[0] = S[6], S[5], S[4], regs["e_new"], S[2], S[1], S[0], val
        else:
            regs[name] = val

    for kind, dst, aux, meta in ops:
        if kind == OP_ADD2:
            dname, xs, ys, sh, wid = meta
            mask = (1 << wid) - 1
            if sh == 0: carry = acc = 0
            xv = (get_val(xs) >> sh) & mask
            yv = (get_val(ys) >> sh) & mask
            r = lut[(carry << 10) | (yv << 5) | xv] & 0x3F
            n_loads += 1
            acc |= (r & mask) << sh
            carry = (r >> 5) & 1
            if sh == 30: set_val(dname, acc)
        elif kind == OP_ADD3:
            dname, xs, ys, zs, sh, wid = meta
            mask = (1 << wid) - 1
            if sh == 0: carry = acc = 0
            xv = (get_val(xs) >> sh) & mask
            yv = (get_val(ys) >> sh) & mask
            zv = (get_val(zs) >> sh) & mask
            r = (lut[(carry << 9) | (zv << 6) | (yv << 3) | xv] >> 6) & 0x1F
            n_loads += 1
            acc |= (r & mask) << sh
            carry = (r >> 3) & 3
            if sh == 30: set_val(dname, acc)
        elif kind == OP_XOR3:
            dname, xs, ys, zs, sh, wid = meta
            mask = (1 << wid) - 1
            if sh == 0: acc = 0
            xv = (get_val(xs) >> sh) & mask
            yv = (get_val(ys) >> sh) & mask
            zv = (get_val(zs) >> sh) & mask
            r = (lut[(zv << 6) | (yv << 3) | xv] >> 11) & mask
            n_loads += 1
            acc |= r << sh
            if sh == 30: set_val(dname, acc)
        elif kind == OP_CH:
            dname, es, fs, gs, sh, wid = meta
            mask = (1 << wid) - 1
            if sh == 0: acc = 0
            ev = (get_val(es) >> sh) & mask
            fv = (get_val(fs) >> sh) & mask
            gv = (get_val(gs) >> sh) & mask
            r = (lut[(gv << 6) | (fv << 3) | ev] >> 14) & mask
            n_loads += 1
            acc |= r << sh
            if sh == 30: set_val(dname, acc)
        elif kind == OP_MAJ:
            dname, as_, bs, cs, sh, wid = meta
            mask = (1 << wid) - 1
            if sh == 0: acc = 0
            av = (get_val(as_) >> sh) & mask
            bv = (get_val(bs) >> sh) & mask
            cv = (get_val(cs) >> sh) & mask
            r = (lut[(cv << 6) | (bv << 3) | av] >> 17) & mask
            n_loads += 1
            acc |= r << sh
            if sh == 30: set_val(dname, acc)
        elif kind == OP_OR10:
            or_bits[dst] = (lut[(out[0] >> meta[1]) & 0x3FF] >> 20) & 1
            n_loads += 1
        elif kind == OP_FOLD:
            all_nz = (lut[(all_nz << 3) | (or_bits[2] << 2) | (or_bits[1] << 1) | or_bits[0]] >> 21) & 1
            n_loads += 1

    return PACK8(*out), all_nz, n_loads


def sha256_ref(msg32: bytes) -> bytes:
    return hashlib.sha256(msg32).digest()


def step_n(x: bytes, n: int) -> bytes:
    for _ in range(n):
        x = sha256_ref(x)
    return x


def phase3_checkpoint_recover(s0_int: int, tid_a: int, len_a: int, tid_b: int, len_b: int, mask: int) -> tuple[bytes, bytes] | None:
    xa = (s0_int ^ tid_a).to_bytes(32, "little")
    xb = (s0_int ^ tid_b).to_bytes(32, "little")
    if len_a > len_b:
        xa = step_n(xa, len_a - len_b); L = len_b
    else:
        xb = step_n(xb, len_b - len_a); L = len_a
    if xa == xb or L == 0:
        return None
    stride = max(1, L // 8)
    ckpt_a, ckpt_b = [xa], [xb]
    ca, cb, rem = xa, xb, L
    while rem > 0:
        st = min(stride, rem)
        ca = step_n(ca, st); cb = step_n(cb, st)
        ckpt_a.append(ca); ckpt_b.append(cb)
        rem -= st
    lo, hi = 0, len(ckpt_a) - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (UNPACK1_LE(ckpt_a[mid], 0)[0] & mask) == (UNPACK1_LE(ckpt_b[mid], 0)[0] & mask):
            hi = mid
        else:
            lo = mid
    pa, pb = ckpt_a[lo], ckpt_b[lo]
    for _ in range(stride + 1):
        ya, yb = sha256_ref(pa), sha256_ref(pb)
        if pa != pb and (UNPACK1_LE(ya, 0)[0] & mask) == (UNPACK1_LE(yb, 0)[0] & mask):
            return pa, pb
        pa, pb = ya, yb
    return None


def run_mini_dp_collision(seed_bytes: bytes) -> tuple[bytes, bytes, int, int, int]:
    """Serial DP walk on canonical 32-byte 64-round SHA-256 (14-bit prefix mask ff3f00..00)."""
    mask = 0x3FFF
    dp_mask = 0x0F
    s0_int = int.from_bytes(hashlib.sha256(b"sha256r64-s0-" + seed_bytes).digest(), "little")
    table: dict[int, tuple[int, int]] = {}
    steps_tot = dp_hits = pref_hits = 0
    for tid in range(4096):
        x = (s0_int ^ tid).to_bytes(32, "little")
        for step in range(1, 513):
            y = sha256_ref(x)
            steps_tot += 1
            y_lo = UNPACK1_LE(y, 0)[0]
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
    hot_img, hot_ops = compile_sha256_r64_program(hot=True)
    cold_img, cold_ops = compile_sha256_r64_program(hot=False)

    # 1. Exhaustive 2,048-word SHA256_LUT11 check
    for idx in range(2048):
        w = lut[idx]
        a, b, c = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7
        assert (w & 0x3F) == ((idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1))
        assert ((w >> 6) & 31) == (a + b + c + ((idx >> 9) & 3))
        assert ((w >> 11) & 7) == (a ^ b ^ c)
        assert ((w >> 14) & 7) == ((a & b) ^ ((~a & 7) & c))
        assert ((w >> 17) & 7) == ((a & b) ^ (a & c) ^ (b & c))
        assert ((w >> 20) & 1) == (1 if idx != 0 else 0)
        assert ((w >> 21) & 1) == (((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0))
        assert ((w >> 22) & 0xFF) == (((idx & 255) + 1) & 255)
        assert ((w >> 30) & 1) == (1 if (idx & 255) != 127 else 0)

    # 2. Bit-exact decoded native binary image check (16 Hot + 4 Cold -> fast in pure Python!)
    hot_ok = 0
    for i in range(16):
        msg = hashlib.sha256(f"s64-hot-{i}".encode()).digest()
        got, nz, nl = exec_program(lut, hot_ops, msg, all_nz_in=1)
        ref = sha256_ref(msg)
        assert got == ref and nl == len(hot_ops)
        out0 = struct.unpack_from(">I", ref, 0)[0]
        assert nz == (0 if (out0 & 0x3FFFFFFF) == 0 else 1)
        _, nz0, _ = exec_program(lut, hot_ops, msg, all_nz_in=0)
        assert nz0 == 0
        hot_ok += 1
    cold_ok = 0
    for i in range(4):
        msg = hashlib.sha256(f"s64-cold-{i}".encode()).digest()
        got, _, nl = exec_program(lut, cold_ops, msg)
        assert got == sha256_ref(msg) and nl == len(cold_ops)
        cold_ok += 1

    # 3. 256-trial 14-bit prefix collisions with exact checkpointed Phase-3 recovery + H1 stats
    out_trials = []
    tot_steps = tot_dp = tot_pref = 0
    for tr in req["trials"]:
        idx = tr["trial"]
        ma, mb, stp, dph, pfh = run_mini_dp_collision(bytes.fromhex(tr["seed"]))
        tot_steps += stp; tot_dp += dph; tot_pref += pfh
        out_trials.append({
            "trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(),
            "observations": {"steps": stp, "dp_hits": dph, "pref_hits": pfh},
        })
    n_tr = max(1, len(out_trials))
    out_trials[0]["observations"] = {
        "lut_words": len(lut), "hot_ops": len(hot_ops), "hot_bytes": len(hot_img),
        "cold_ops": len(cold_ops), "cold_bytes": len(cold_img),
        "hot_bitexact": hot_ok, "cold_bitexact": cold_ok,
        "mean_steps": round(tot_steps / n_tr, 2), "tot_dp_hits": tot_dp, "tot_pref8_hits": tot_pref,
    }
    print(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
