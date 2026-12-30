#!/usr/bin/env python3
"""Hermetic 256-trial verification experiment for SHA3-256 r=21 zero-prefix CL5-Z8 U=14 candidate."""
from __future__ import annotations
import hashlib, json, sys

ROUNDS = 21
C10_T = 0x03FFFFFFFFFFFFFC
C12_T = 0xFFFFFFFFFFFFFFFF
MASK64 = (1 << 64) - 1
Z8_ACT = 0xFC00000000000003
Z8_FRZ = (~Z8_ACT) & MASK64
RC = [1, 32898, 9223372036854808714, 9223372039002292224, 32907, 2147483649, 9223372039002292353, 9223372036854808585, 138, 136, 2147516425, 2147483658, 2147516555, 9223372036854775947, 9223372036854808713, 9223372036854808579, 9223372036854808578, 9223372036854775936, 32778, 9223372039002259466, 9223372039002292353]
RHO = [0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14]
WAVES8 = [114688, 917504, 7340032, 58720256, 469762048, 3758096384, 30064771072, 240518168576, 1924145348608, 15393162788864, 123145302310912, 985162418487296, 7881299347898368, 63050394783186944, 504403158265495552, 4035225266123964416, 13835058055282163713, 14, 48]
S1_INIT = [14670043827740809541, 10264481673677809263, 17289506751991670883, 14686210873594737935, 17309737919434675575, 8558224471215489306, 9867857203901322237, 665584300878412199, 12663381835802215442, 4375065056720982241, 6610362230856625798, 17129996464193748975, 17482660416114875713, 16106443241972327496, 12838202336223410952, 10866956683475865697, 5817714534208750732, 14903195188729727398, 1181230696816515997, 7674637775517888862, 11697750878443596454, 17842043107102873364, 12213993094098217275, 14655586352935638098, 15842378043616538049]
D0_INIT = [6748992095754327385, 15448565338419833067, 15456123016466110150, 3791157720773913501, 2603574381721014846]
C0_INIT = [15527067182898690106, 14109859620819620433, 9263823630181075048, 10004662698342851147, 15711275345895404026]
B0_CAP3 = [15736834449708719886, 0, 11532449866192216142, 17471448518751161430, 0]
B0_CAP4 = [12393906174523604990, 12682136550675316735, 18158513697557839871, 14987979559889010687, 9799832789158199292]
M1_BYTES = bytes(136)


def rol64(x: int, n: int) -> int:
    n &= 63
    return ((x << n) | (x >> (64 - n))) & MASK64


def ror64(x: int, n: int) -> int:
    return rol64(x, -n)


def keccak_f(lanes: list[int]) -> list[int]:
    a = list(lanes)
    for rc in RC:
        c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
        c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
        c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
        c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
        c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
        d0 = c4 ^ rol64(c1, 1); d1 = c0 ^ rol64(c2, 1); d2 = c1 ^ rol64(c3, 1); d3 = c2 ^ rol64(c4, 1); d4 = c3 ^ rol64(c0, 1)
        b = [0] * 25
        b[0] = a[0] ^ d0; b[10] = rol64(a[1] ^ d1, 1); b[20] = rol64(a[2] ^ d2, 62); b[5] = rol64(a[3] ^ d3, 28); b[15] = rol64(a[4] ^ d4, 27)
        b[16] = rol64(a[5] ^ d0, 36); b[1] = rol64(a[6] ^ d1, 44); b[11] = rol64(a[7] ^ d2, 6); b[21] = rol64(a[8] ^ d3, 55); b[6] = rol64(a[9] ^ d4, 20)
        b[7] = rol64(a[10] ^ d0, 3); b[17] = rol64(a[11] ^ d1, 10); b[2] = rol64(a[12] ^ d2, 43); b[12] = rol64(a[13] ^ d3, 25); b[22] = rol64(a[14] ^ d4, 39)
        b[23] = rol64(a[15] ^ d0, 41); b[8] = rol64(a[16] ^ d1, 45); b[18] = rol64(a[17] ^ d2, 15); b[3] = rol64(a[18] ^ d3, 21); b[13] = rol64(a[19] ^ d4, 8)
        b[14] = rol64(a[20] ^ d0, 18); b[24] = rol64(a[21] ^ d1, 2); b[9] = rol64(a[22] ^ d2, 61); b[19] = rol64(a[23] ^ d3, 56); b[4] = rol64(a[24] ^ d4, 14)
        for y in range(0, 25, 5):
            b0, b1, b2, b3, b4 = b[y], b[y + 1], b[y + 2], b[y + 3], b[y + 4]
            a[y] = b0 ^ ((~b1) & b2); a[y + 1] = b1 ^ ((~b2) & b3); a[y + 2] = b2 ^ ((~b3) & b4)
            a[y + 3] = b3 ^ ((~b4) & b0); a[y + 4] = b4 ^ ((~b0) & b1)
        a[0] = (a[0] ^ rc) & MASK64
    return a


B0_0_CONST = [0] * 5
for _x in range(5):
    _y0 = (2 * _x) % 5
    _k = C0_INIT[_x] ^ D0_INIT[_x] ^ (S1_INIT[_x + 20] ^ D0_INIT[_x])
    if _x in (2, 3, 4):
        _k ^= (S1_INIT[_x + 15] ^ D0_INIT[_x])
    B0_0_CONST[_y0] = rol64(_k, RHO[_x])

C12_CAP_CONST = C12_T
for _yp in (0, 2, 3):
    C12_CAP_CONST ^= ((~B0_CAP3[_yp]) & B0_CAP4[_yp]) & MASK64


def cl5_msg_and_hash(x0: int, x1: int, x2: int, x3: int) -> tuple[bytes, bytes]:
    def unpk(sh: int) -> int:
        return (((x3 >> sh) & 3) | (((x3 >> (sh + 2)) & 63) << 58)) & Z8_ACT
    b1 = [unpk(8 + 8 * i) for i in range(5)]
    b3_1 = unpk(48); b3_4 = unpk(56)
    c12_dyn = C12_CAP_CONST ^ (((~b3_1) & B0_CAP4[1]) ^ ((~b3_4) & B0_CAP4[4]))
    b0_0 = B0_0_CONST[0] ^ ror64(b1[3], 36) ^ ror64(x1, 3) ^ ror64(b3_4, 41)
    b0_1 = B0_0_CONST[1] ^ rol64(b1[4], 28 - 55) ^ rol64(x2, 28 - 25)
    b0_2p = B0_0_CONST[2] ^ rol64(b1[0], 1 - 44) ^ rol64(b3_1, 1 - 45)
    b0_3p = B0_0_CONST[3] ^ rol64(b1[1], 27 - 20)
    b0_4 = B0_0_CONST[4] ^ rol64(b1[2], 62 - 6) ^ rol64(x0, 62 - 43)
    t012 = x0 ^ x1 ^ x2 ^ c12_dyn
    rhs = (b0_0 ^ b0_1 ^ b0_2p ^ b0_3p ^ b0_4 ^ ror64(t012, 12) ^ C10_T ^ C12_CAP_CONST) & Z8_FRZ
    rhs12 = rol64(rhs, 12)
    v3 = (x3 & 0xFF) << 6
    for wm in WAVES8:
        v3 |= (rol64(v3, 3) ^ rhs12) & wm
    v4 = t012 ^ v3
    b0_2 = b0_2p ^ ror64(v3, 9); b0_3 = b0_3p ^ ror64(v4, 12)
    B0 = [[b0_0, b0_1, b0_2, b0_3, b0_4], b1, [x0, x1, x2, v3, v4],
          [B0_CAP3[0], b3_1, B0_CAP3[2], B0_CAP3[3], b3_4], list(B0_CAP4)]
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
    rate = 136
    padded = bytearray(msg)
    padded.append(0x06)
    while len(padded) % rate != 0:
        padded.append(0x00)
    padded[-1] |= 0x80
    st = [0] * 25
    for off in range(0, len(padded), rate):
        for i in range(17):
            st[i] ^= int.from_bytes(padded[off + 8 * i : off + 8 * i + 8], "little")
        st = keccak_f(st)
    return b"".join(st[i].to_bytes(8, "little") for i in range(4))


def count_cl5_z8_gates() -> tuple[int, int, int]:
    xor1 = 0
    and1 = 0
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
    b1 = [(Z8_ACT, 0) for _ in range(5)]
    b3_1 = (Z8_ACT, 0); b3_4 = (Z8_ACT, 0)
    c12_dyn = sxor(scst(C12_CAP_CONST), sxor(sandn(b3_1, scst(B0_CAP4[1])), sandn(b3_4, scst(B0_CAP4[4]))))
    b0_0 = sxor(sxor(scst(B0_0_CONST[0]), sror(b1[3], 36)), sxor(sror(v1, 3), sror(b3_4, 41)))
    b0_1 = sxor(sxor(scst(B0_0_CONST[1]), srol(b1[4], 28 - 55)), srol(v2, 28 - 25))
    b0_2p = sxor(sxor(scst(B0_0_CONST[2]), srol(b1[0], 1 - 44)), srol(b3_1, 1 - 45))
    b0_3p = sxor(scst(B0_0_CONST[3]), srol(b1[1], 27 - 20))
    b0_4 = sxor(sxor(scst(B0_0_CONST[4]), srol(b1[2], 62 - 6)), srol(v0, 62 - 43))
    t012 = sxor(sxor(sxor(v0, v1), v2), c12_dyn)
    rhs_a = sxor(sxor(smsk(b0_0, Z8_FRZ), smsk(b0_1, Z8_FRZ)), sxor(smsk(b0_2p, Z8_FRZ), smsk(b0_3p, Z8_FRZ)))
    rhs_b = sxor(sxor(smsk(b0_4, Z8_FRZ), smsk(sror(t012, 12), Z8_FRZ)), scst((C10_T ^ C12_CAP_CONST) & Z8_FRZ))
    rhs_sym = srol(sxor(rhs_a, rhs_b), 12)
    v3 = (0xFF << 6, 0)
    for wm in WAVES8:
        va = srol(v3, 3)
        vb = smsk(va, wm)
        vc = smsk(rhs_sym, wm)
        vd = sxor(vb, vc)
        assert (v3[0] & vd[0]) == 0, "Non-disjoint wave merge!"
        v3 = (v3[0] | vd[0], (v3[1] | vd[1]) & (~(v3[0] | vd[0])) & MASK64)
    v4 = sxor(t012, v3)
    b0_2 = sxor(b0_2p, sror(v3, 9)); b0_3 = sxor(b0_3p, sror(v4, 12))
    B0 = [[b0_0, b0_1, b0_2, b0_3, b0_4], b1, [v0, v1, v2, v3, v4],
          [scst(B0_CAP3[0]), b3_1, scst(B0_CAP3[2]), scst(B0_CAP3[3]), b3_4], [scst(B0_CAP4[y]) for y in range(5)]]
    A1 = [[sxor(B0[xp][y], sandn(B0[(xp+1)%5][y], B0[(xp+2)%5][y])) for y in range(5)] for xp in range(5)]
    A1[0][0] = (A1[0][0][0], A1[0][0][1] ^ (RC[0] & (~A1[0][0][0])))
    C1 = [None] * 5
    C1[2] = scst(C12_T)
    acc0 = smsk(A1[0][0], Z8_ACT)
    for y in range(1, 5): acc0 = sxor(acc0, smsk(A1[0][y], Z8_ACT))
    C1[0] = (acc0[0], (acc0[1] & Z8_ACT) | (C10_T & Z8_FRZ))
    for xp in (1, 3, 4):
        acc = A1[xp][0]
        for y in range(1, 5): acc = sxor(acc, A1[xp][y])
        C1[xp] = acc
    D1 = [sxor(C1[(xp-1)%5], srol(C1[(xp+1)%5], 1)) for xp in range(5)]
    z_ok = Z8_FRZ & rol64(Z8_FRZ, 1)
    m0, m2, m3 = B0_CAP3[0] & z_ok, B0_CAP3[2] & z_ok, B0_CAP3[3] & z_ok
    cm = {0: m0 & (~m2) & (~m3) & MASK64, 2: m2 & (~m0) & (~m3) & MASK64, 3: m3 & (~m0) & (~m2) & MASK64}
    rc13 = rol64(C1[3][1], 1)
    B1 = [[None]*5 for _ in range(5)]
    for y in range(5):
        for xp in range(5):
            if xp == 2 and y in cm and cm[y]:
                kp = (~cm[y]) & MASK64
                wk = sxor(smsk(A1[2][y], kp), smsk(D1[2], kp))
                w = (wk[0], wk[1] | ((~rc13) & cm[y]))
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
        for xp in range(5):
            B2[y][(2*xp+3*y)%5] = srol(sxor(A2[xp][y], D2[xp]), RHO[xp + 5*y])
    for y in range(5):
        for xp in range(5):
            _ = sxor(B2[xp][y], sandn(B2[(xp+1)%5][y], B2[(xp+2)%5][y]))
    g_step = xor1 + and1 + (ROUNDS - 4) * 6400 + 2432
    return xor1, and1, g_step


def test_u_vs_1() -> None:
    d0 = 112; cmp_bits = 7; t_dp = 115
    rem_bits = d0 - 64; rem_mask = (1 << rem_bits) - 1; cmp_mask = (1 << cmp_bits) - 1
    for idx in range(256):
        if idx < 4:
            x0 = (0, 1 << 24, 1 << 16, (1 << 24) | 1)[idx]
        else:
            x0 = int.from_bytes(hashlib.sha256(f"ucheck-{idx}".encode()).digest()[:8], "little")
        if idx % 5 == 0:
            x0 &= ~0xFFFFFF
        x1 = int.from_bytes(hashlib.sha256(f"ucheck2-{idx}".encode()).digest()[:8], "little")
        if idx % 3 == 0:
            x0 = 0
        is_dp = (x0 == 0) and ((x1 & rem_mask) == 0) and (((x1 >> rem_bits) & cmp_mask) < t_dp)
        pre_hit = (((x0 & 0xFF) | ((x0 >> 8) & 0xFF) | ((x0 >> 16) & 0xFF)) == 0)
        assert (not is_dp) or pre_hit, "Stage-1 prefilter missed DP!"

    U = 14
    def sim_step(s: int) -> tuple[int, bool, bool]:
        ns = (s * 6364136223846793005 + 1442695040888963407) & MASK64
        pre = (((ns >> 40) & 0xFFFFFF) == 0) or ((ns & 0x7) == 0)
        return ns, pre, pre and ((ns & 0x3F) == 0)

    tid_s = 1; rx_s = 0x123456789ABCDEF0; dps_scalar = []
    for _ in range(U * 32):
        rx_s, _, dp = sim_step(rx_s)
        if dp:
            dps_scalar.append((rx_s, tid_s)); tid_s += 1; rx_s = 0x123456789ABCDEF0 ^ tid_s
    tid_b = 1; x_b = 0x123456789ABCDEF0; dps_batch = []
    for _ in range(32):
        sx = x_b; hit = False; cur = x_b
        for _ in range(U):
            cur, pre, _ = sim_step(cur); hit = hit or pre
        if hit:
            r_x = sx
            for _ in range(U):
                r_x, _, dp = sim_step(r_x)
                if dp:
                    dps_batch.append((r_x, tid_b)); tid_b += 1; r_x = 0x123456789ABCDEF0 ^ tid_b
            x_b = r_x
        else:
            x_b = cur
    assert dps_batch == dps_scalar and x_b == rx_s and len(dps_batch) > 0, "Batched walk diverged from U=1!"


def main() -> int:
    import pathlib
    assert S1_INIT == keccak_f([0] * 25), "S1_INIT mismatch vs Keccak-f^21(0^1600)!"
    live_x1, live_a1, live_gstep = count_cl5_z8_gates()
    assert live_x1 == 5961 and live_a1 == 2006 and live_gstep == 119199
    proof_path = pathlib.Path(__file__).resolve().parent.parent / "proof.md"
    if proof_path.is_file():
        ptxt = proof_path.read_text(encoding="utf-8")
        assert "KECCAK_FULL_ROUND" in ptxt and "KECCAK_LAST4_ROUND" in ptxt
        assert "_v3 |= (ROL64(_v3,3) ^" not in ptxt, "Unmasked wave XOR detected in proof.md!"
        wave_xor = 0
        for ln in ptxt.splitlines():
            s = ln.strip()
            if s.startswith("uint64_t _w9") and "&0x" in s and "ULL);" in s and "=_w48" in s.replace(" ", "").replace("(_w48", "=_w48"):
                hx = s.split("&0x", 1)[1].split("ULL", 1)[0]
                wave_xor += bin(int(hx, 16)).count("1")
        assert wave_xor == 56, f"Expected 56 pre-masked wave xor[1] bits in proof.md, got {wave_xor}"
    test_u_vs_1()
    for chk_i in range(64):
        hchk = hashlib.sha256(f"parity-{chk_i}".encode()).digest()
        x0, x1, x2, x3 = [int.from_bytes(hchk[8*k:8*k+8], "little") for k in range(4)]
        m_chk, d_fast = cl5_msg_and_hash(x0, x1, x2, x3)
        assert len(m_chk) == 271 and m_chk[:136] == M1_BYTES and d_fast == sha3_256_literal_bytes(m_chk)
    req = json.loads(sys.stdin.read())
    out_trials = []
    for it in req["trials"]:
        t_idx = it["trial"]
        base = hashlib.sha256(bytes.fromhex(it["seed"]) + b"sha3-dom12").digest()
        b0 = int.from_bytes(base[0:8], "little"); b1 = int.from_bytes(base[8:16], "little")
        b2 = int.from_bytes(base[16:24], "little"); b3 = int.from_bytes(base[24:32], "little")

        def f12(v: int) -> tuple[int, bytes, bytes]:
            msg, dig = cl5_msg_and_hash(b0 ^ v, b1, b2, b3)
            return dig[0] | ((dig[1] & 0x0F) << 8), msg, dig

        seen: dict[int, tuple[int, bytes, bytes]] = {}
        ma_hex = mb_hex = None; steps = 0
        for tid in range(512):
            cur = (b0 ^ (tid * 37)) & 0xFFF
            for _ in range(64):
                nxt, msg, dig = f12(cur); steps += 1
                if nxt in seen:
                    prev_v, prev_msg, _ = seen[nxt]
                    if prev_v != cur:
                        ma_hex = prev_msg.hex(); mb_hex = msg.hex(); break
                else:
                    seen[nxt] = (cur, msg, dig)
                if (nxt & 0x07) == 0:
                    break
                cur = nxt
            if ma_hex is not None:
                break
        assert ma_hex is not None and mb_hex is not None
        out_trials.append({
            "trial": t_idx, "message_a_hex": ma_hex, "message_b_hex": mb_hex,
            "observations": {"g_step": live_gstep, "r02_xor1": live_x1, "r02_and1": live_a1, "steps_to_coll": steps},
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
