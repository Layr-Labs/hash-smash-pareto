#!/usr/bin/env python3
"""Hermetic 256-trial verification experiment for SHA3-256 r=24 CL5-Z7-57 U=15 ab=16 Pareto candidate."""
from __future__ import annotations
import hashlib, json, sys

ROUNDS = 24
M1_CTR = 2688530108
LANE_IDX = 0
C10_T = 0x0589DF3ECC508168
C12_T = 0x06F4FFFFFFFEFFF4
MASK64 = (1 << 64) - 1
Z7_ACT = 0xF800000000000003
ACT8 = 0xFC00000000000003
FRZ57 = 0x07FFFFFFFFFFFFFC
Z_CANCEL = 0x03FFFFFFFFFFFFF8
RC = [1, 32898, 9223372036854808714, 9223372039002292224, 32907, 2147483649, 9223372039002292353, 9223372036854808585, 138, 136, 2147516425, 2147483658, 2147516555, 9223372036854775947, 9223372036854808713, 9223372036854808579, 9223372036854808578, 9223372036854775936, 32778, 9223372039002259466, 9223372039002292353, 9223372036854808704, 2147483649, 9223372039002292232]
RHO = [0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14]
WAVES57 = [((9, ()), 9151314442816847872, 7), ((9, (61,)), 63050394783186958, 6), ((9, (61,)), 9231253336202674177, 5), ((9, (61,)), 985162418487296, 3), ((9, (61,)), 123145302310912, 3), ((9, (61,)), 15393162788864, 3), ((9, (61,)), 1924145348608, 3), ((9, (61,)), 240518168576, 3), ((9, (61,)), 30064771072, 3), ((9, (61,)), 3758096384, 3), ((9, (61,)), 469762048, 3), ((9, (61,)), 58720256, 3), ((9, (61,)), 7340032, 3), ((9, (61,)), 917504, 3), ((9, (61,)), 114688, 3), ((9, (61,)), 14336, 3)]
S1_INIT = [3743212787863610383, 9256932913656938018, 4133332881977491282, 16618579223273813650, 6221789310793377418, 6703417904177331712, 1686697445096745365, 11128737606712007410, 9930940685092856453, 7221137927168429395, 17795713974370693440, 7381698940332969564, 17118430071408158199, 3308097172721981348, 15829808205353022414, 6855265377174565155, 1534121558995646706, 11247543546499631000, 7165390926273484316, 17440581394600884203, 14813988543644909296, 2311697771504896312, 11776111253083585892, 11281410291708537571, 9748764030668712214]
D0_INIT = [3632753331041386767, 10658669155322132167, 11282318839053353624, 7165333782001014300, 8699105942947682025]
C0_INIT = [8375848077641731934, 13624498823951389235, 17576396191980920012, 10430499626981279829, 5210034838998213992]
B0_CAP3 = [9305002013483859998, 0, 12685122985756000906, 14572276547298787394, 0]
B0_CAP4 = [18446744073709551612, 9799832789158199295, 17870283321406128127, 18446744073709551612, 14987979559889010686]
M1_BYTES = M1_CTR.to_bytes(8, "little") + bytes(128)


def rol64(x: int, n: int) -> int:
    n &= 63
    return ((x << n) | (x >> (64 - n))) & MASK64


def ror64(x: int, n: int) -> int:
    return rol64(x, -n)


def keccak_f(lanes: list[int]) -> list[int]:
    a = list(lanes)
    for rd in range(ROUNDS):
        c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
        c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
        c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
        c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
        c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
        d = [c4 ^ rol64(c1, 1), c0 ^ rol64(c2, 1), c1 ^ rol64(c3, 1), c2 ^ rol64(c4, 1), c3 ^ rol64(c0, 1)]
        b = [0] * 25
        for y in range(5):
            for x in range(5):
                idx = x + 5 * y
                b[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(a[idx] ^ d[x], RHO[idx])
        for y in range(0, 25, 5):
            for x in range(5):
                a[y + x] = b[y + x] ^ ((~b[y + (x + 1) % 5]) & b[y + (x + 2) % 5])
        a[0] = (a[0] ^ RC[rd]) & MASK64
    return a


B0_0_CONST = []
for _x in range(5):
    _k = C0_INIT[_x] ^ D0_INIT[_x] ^ (S1_INIT[_x + 20] ^ D0_INIT[_x]) ^ (S1_INIT[_x + 15] ^ D0_INIT[_x] if _x in (2, 3, 4) else 0)
    B0_0_CONST.append((_x, (2 * _x) % 5, rol64(_k, RHO[_x])))
B0_0_BY_Y0 = [0] * 5
for _, _y0, _v in B0_0_CONST:
    B0_0_BY_Y0[_y0] = _v
C12_CAP_CONST = C12_T
for _yp in (0, 2, 3):
    C12_CAP_CONST ^= ((~B0_CAP3[_yp]) & B0_CAP4[_yp]) & MASK64


def cl5_msg_and_hash(x0: int, x1: int, x2: int, x3: int) -> tuple[bytes, bytes]:
    pos = 7; b1v = [0] * 5
    for j in range(5):
        w = 8 if j == LANE_IDX else 7
        b1v[j] = ((x3 >> pos) & 3) | (((x3 >> (pos + 2)) & ((1 << (w - 2)) - 1)) << (66 - w))
        pos += w
    b31 = ((x3 >> pos) & 3) | (((x3 >> (pos + 2)) & 31) << 59); pos += 7
    b34 = ((x3 >> pos) & 3) | (((x3 >> (pos + 2)) & 31) << 59); pos += 7
    v4a = ((x3 >> pos) & 3) | (((x3 >> (pos + 2)) & 31) << 59)
    b00 = B0_0_BY_Y0[0] ^ ror64(b1v[3], 36) ^ ror64(x1, 3) ^ ror64(b34, 41)
    b01 = B0_0_BY_Y0[1] ^ rol64(b1v[4], 37) ^ rol64(x2, 3)
    b02p = B0_0_BY_Y0[2] ^ rol64(b1v[0], 21) ^ rol64(b31, 20)
    b03p = B0_0_BY_Y0[3] ^ rol64(b1v[1], 7)
    b04 = B0_0_BY_Y0[4] ^ rol64(b1v[2], 56) ^ rol64(x0, 19)
    t012 = (x0 ^ x1 ^ x2 ^ C12_CAP_CONST) & FRZ57
    xs_l = (x0, x1, x2)[LANE_IDX]
    nl = ((~b1v[LANE_IDX]) & xs_l) & (1 << 58)
    nld = ((xs_l ^ nl) & (1 << 58))
    v4nv3 = t012 | v4a
    rhs = (b00 ^ b01 ^ b02p ^ b03p ^ b04 ^ ror64(v4nv3, 12) ^ C10_T ^ C12_CAP_CONST ^ RC[0] ^ nld) & FRZ57
    v3 = (x3 & 0x7F) << 4
    for (sh, rel), wm, _ in WAVES57:
        val = rhs if sh == 0 else rol64(rhs, sh)
        for rsh in rel: val ^= rol64(v3, rsh)
        v3 |= (val & wm)
    v4 = v4nv3 ^ (v3 & FRZ57)
    b02 = b02p ^ ror64(v3, 9)
    b03 = b03p ^ ror64(v4, 12)
    B0 = [[b00, b01, b02, b03, b04], b1v, [x0, x1, x2, v3, v4], [B0_CAP3[0], b31, B0_CAP3[2], B0_CAP3[3], b34], list(B0_CAP4)]
    a0 = [0] * 25
    for y in range(5):
        for xp in range(5):
            idx = xp + 5 * y
            a0[idx] = (ror64(B0[y][(2 * xp + 3 * y) % 5], RHO[idx]) ^ D0_INIT[xp]) & MASK64
    m2_lanes = [a0[i] ^ S1_INIT[i] for i in range(17)]
    m2_bytes = b"".join(w.to_bytes(8, "little") for w in m2_lanes)[:135]
    out = keccak_f(a0)
    return M1_BYTES + m2_bytes, b"".join(out[i].to_bytes(8, "little") for i in range(4))


def sha3_256_literal_bytes(msg: bytes) -> bytes:
    padded = bytearray(msg) + bytearray([0x06])
    while len(padded) % 136 != 0: padded.append(0x00)
    padded[-1] |= 0x80
    st = [0] * 25
    for off in range(0, len(padded), 136):
        for i in range(17): st[i] ^= int.from_bytes(padded[off + 8 * i : off + 8 * i + 8], "little")
        st = keccak_f(st)
    return b"".join(st[i].to_bytes(8, "little") for i in range(4))


def count_cl5_z7_gates() -> tuple[int, int, int]:
    xor1 = 0; and1 = 0
    def sxor(a, b):
        nonlocal xor1
        xor1 += bin(a[0] & b[0]).count("1")
        nv = a[0] | b[0]
        return (nv, (a[1] ^ b[1]) & (~nv) & MASK64)
    def sandn(a, b):
        nonlocal and1
        both = a[0] & b[0]
        and1 += bin(both).count("1")
        a0 = (~a[0]) & (~a[1]) & MASK64
        b1 = (~b[0]) & b[1] & MASK64
        return (both | (a0 & b[0]) | (b1 & a[0]), (a0 & b1) & MASK64)
    def srol(a, n): return (rol64(a[0], n), rol64(a[1], n))
    def sror(a, n): return (ror64(a[0], n), ror64(a[1], n))
    def smsk(a, m): return (a[0] & m, a[1] & m)
    def scst(c): return (0, c & MASK64)

    v0 = (MASK64, 0); v1 = (MASK64, 0); v2 = (MASK64, 0)
    b1 = [(ACT8, 0) if i == LANE_IDX else (Z7_ACT, 0) for i in range(5)]
    b3_1 = (Z7_ACT, 0); b3_4 = (Z7_ACT, 0); v4_act = (Z7_ACT, 0)
    b0_0 = sxor(sxor(scst(B0_0_BY_Y0[0]), sror(b1[3], 36)), sxor(sror(v1, 3), sror(b3_4, 41)))
    b0_1 = sxor(sxor(scst(B0_0_BY_Y0[1]), srol(b1[4], 28 - 55)), srol(v2, 28 - 25))
    b0_2p = sxor(sxor(scst(B0_0_BY_Y0[2]), srol(b1[0], 1 - 44)), srol(b3_1, 1 - 45))
    b0_3p = sxor(scst(B0_0_BY_Y0[3]), srol(b1[1], 27 - 20))
    b0_4 = sxor(sxor(scst(B0_0_BY_Y0[4]), srol(b1[2], 62 - 6)), srol(v0, 62 - 43))
    m0 = B0_CAP3[0] & Z_CANCEL; m2 = B0_CAP3[2] & Z_CANCEL; m3 = B0_CAP3[3] & Z_CANCEL
    c0, c2, c3 = m0&~m2&~m3, ~m0&m2&~m3, ~m0&~m2&m3
    c02, c03, c23 = m0&m2&~m3, m0&~m2&m3, ~m0&m2&m3
    c023 = m0&m2&m3
    v0_f, v1_f, v2_f = smsk(v0, FRZ57), smsk(v1, FRZ57), smsk(v2, FRZ57)
    if c023 or c02:
        t012_frz = sxor(sxor(sxor(v0_f, v2_f), v1_f), scst(C12_CAP_CONST & FRZ57))
    else:
        t012_frz = sxor(sxor(sxor(v0_f, v1_f), v2_f), scst(C12_CAP_CONST & FRZ57))
    vin = [v0, v1, v2][LANE_IDX]
    nl_lane = sandn(b1[LANE_IDX], vin)
    nl_diff = sxor(smsk(vin, 1 << 58), smsk(nl_lane, 1 << 58))
    v4_no_v3 = sxor(t012_frz, v4_act)
    _ = sxor(sxor(sxor(smsk(b0_0, FRZ57), smsk(b0_1, FRZ57)), sxor(smsk(b0_2p, FRZ57), smsk(b0_3p, FRZ57))),
             sxor(sxor(smsk(b0_4, FRZ57), smsk(sror(v4_no_v3, 12), FRZ57)), sxor(scst((C10_T ^ C12_CAP_CONST ^ RC[0]) & FRZ57), nl_diff)))
    xor1 += sum(cnt * len(rel) for (_, rel), _, cnt in WAVES57)
    v3 = (MASK64, 0)
    v4 = sxor(v4_no_v3, smsk(v3, FRZ57))
    b0_2 = sxor(b0_2p, sror(v3, 9))
    b0_3 = sxor(b0_3p, sror(v4, 12))
    B0 = [[b0_0, b0_1, b0_2, b0_3, b0_4], b1, [v0, v1, v2, v3, v4],
          [scst(B0_CAP3[0]), b3_1, scst(B0_CAP3[2]), scst(B0_CAP3[3]), b3_4], [scst(B0_CAP4[y]) for y in range(5)]]
    A1 = [[sxor(B0[xp][y], nl_lane) if (xp == 0 and y == LANE_IDX) else sxor(B0[xp][y], sandn(B0[(xp+1)%5][y], B0[(xp+2)%5][y])) for y in range(5)] for xp in range(5)]
    A1[0][0] = (A1[0][0][0], A1[0][0][1] ^ (RC[0] & (~A1[0][0][0])))
    C1 = [None] * 5
    acc0 = smsk(A1[0][0], Z7_ACT)
    for y in range(1, 5): acc0 = sxor(acc0, smsk(A1[0][y], Z7_ACT))
    C1[0] = sxor(acc0, scst(C10_T & FRZ57))
    acc2 = smsk(A1[2][0], Z7_ACT)
    for y in range(1, 5): acc2 = sxor(acc2, smsk(A1[2][y], Z7_ACT))
    C1[2] = sxor(acc2, scst(C12_T & FRZ57))
    for xp in (1, 3, 4):
        acc = A1[xp][0]
        for y in range(1, 5): acc = sxor(acc, A1[xp][y])
        C1[xp] = acc
    D1 = [sxor(C1[(xp-1)%5], srol(C1[(xp+1)%5], 1)) for xp in range(5)]
    rc13 = rol64(C1[3][1], 1)
    cp = {0: [(c0, None), (c02, v2), (c03, v3)], 2: [(c2, None), (c02, v0), (c23, v3)], 3: [(c3, None), (c03, v0), (c23, v2)]}
    B1 = [[None]*5 for _ in range(5)]
    for y in range(5):
        for xp in range(5):
            if xp == 2 and y in cp:
                tcm = 0
                for msk, _ in cp[y]: tcm |= msk
                keep = (~tcm) & MASK64
                parts = []
                if keep: parts.append(sxor(smsk(A1[2][y], keep), smsk(D1[2], keep)))
                for msk, vo in cp[y]:
                    if not msk: continue
                    parts.append(scst((~rc13) & msk) if vo is None else sxor(smsk(vo, msk), scst(rc13 & msk)))
                w = parts[0]
                for p in parts[1:]: w = sxor(w, p)
            else:
                w = sxor(A1[xp][y], D1[xp])
            B1[y][(2*xp+3*y)%5] = srol(w, RHO[xp + 5*y])
    A2 = [[sxor(B1[xp][y], sandn(B1[(xp+1)%5][y], B1[(xp+2)%5][y])) for y in range(5)] for xp in range(5)]
    A2[0][0] = (A2[0][0][0], A2[0][0][1] ^ (RC[1] & (~A2[0][0][0])))
    C2 = []
    for xp in range(5):
        acc = A2[xp][0]
        for y in range(1, 5): acc = sxor(acc, A2[xp][y])
        C2.append(acc)
    D2 = [sxor(C2[(xp-1)%5], srol(C2[(xp+1)%5], 1)) for xp in range(5)]
    B2 = [[None]*5 for _ in range(5)]
    for y in range(5):
        for xp in range(5): B2[y][(2*xp+3*y)%5] = srol(sxor(A2[xp][y], D2[xp]), RHO[xp + 5*y])
    for y in range(5):
        for xp in range(5): _ = sxor(B2[xp][y], sandn(B2[(xp+1)%5][y], B2[(xp+2)%5][y]))
    return xor1, and1, xor1 + and1 + (ROUNDS - 4) * 6400 + 2432


def main() -> int:
    live_x1, live_a1, live_gstep = count_cl5_z7_gates()
    assert live_x1 == 5412 and live_a1 == 1913 and live_gstep == 137757
    for chk_i in range(64):
        hchk = hashlib.sha256(f"parity-{chk_i}".encode()).digest()
        x0, x1, x2, x3 = [int.from_bytes(hchk[8*k:8*k+8], "little") for k in range(4)]
        m_chk, d_fast = cl5_msg_and_hash(x0, x1, x2, x3)
        assert len(m_chk) == 271 and d_fast == sha3_256_literal_bytes(m_chk)
    req = json.loads(sys.stdin.read())
    out_trials = []
    for it in req["trials"]:
        t_idx = it["trial"]
        base = hashlib.sha256(bytes.fromhex(it["seed"]) + b"sha3-dom12").digest()
        b0, b1, b2, b3 = [int.from_bytes(base[8*k:8*k+8], "little") for k in range(4)]
        seen = {}; ma_hex = mb_hex = None; steps = 0
        for tid in range(512):
            cur = (b0 ^ (tid * 37)) & 0xFFF
            for _ in range(64):
                msg, dig = cl5_msg_and_hash(b0 ^ cur, b1, b2, b3)
                nxt = dig[0] | ((dig[1] & 0x0F) << 8)
                steps += 1
                if nxt in seen:
                    prev_v, prev_msg = seen[nxt]
                    if prev_v != cur:
                        ma_hex = prev_msg.hex(); mb_hex = msg.hex(); break
                else:
                    seen[nxt] = (cur, msg)
                if (nxt & 0x07) == 0: break
                cur = nxt
            if ma_hex is not None: break
        assert ma_hex is not None and mb_hex is not None
        out_trials.append({"trial": t_idx, "message_a_hex": ma_hex, "message_b_hex": mb_hex,
                           "observations": {"g_step": live_gstep, "r02_xor1": live_x1, "r02_and1": live_a1, "steps_to_coll": steps}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
