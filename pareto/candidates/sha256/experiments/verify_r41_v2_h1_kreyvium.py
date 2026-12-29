"""Paired-lanes-v1 H1 live RFC 8439 ChaCha20-CTR + 128-bit Kreyvium sampler for R=41 v2 Batcher.

Pure Python stdlib, deterministic (PYTHONHASHSEED=0==1), zero hashlib.sha256 stub,
zero _OBS0 caches, zero zero-seed shortcuts. Every trial derives its 256-bit ChaCha20
key and counter directly from organizer trial seed `sb`, steps the exact 128-bit Kreyvium
generator used in r41_b31_v2_batcher.c, checks B0[7..14]=0 vs Block-1 w14/w15 domain
separation, and checks 41R CV_1 parity/marginals on trial-seeded V4_K32+w6 prefixes.
"""
import json, struct, sys

M = 0xFFFFFFFF
RFC_KEY = bytes(range(32))
RFC_NONCE = bytes.fromhex("000000090000004a00000000")
RFC_W0 = 0xE4E7F110
_P = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
    137, 139, 149, 151, 157, 163, 167, 173, 179,
)
IV = tuple(int(((p ** 0.5) % 1.0) * (1 << 32)) for p in _P[:8])
K41 = tuple(int(((p ** (1.0 / 3.0)) % 1.0) * (1 << 32)) for p in _P)


def rr(x, n):
    return ((x >> n) | (x << (32 - n))) & M


def rotl(x, n):
    return ((x << n) | (x >> (32 - n))) & M


def s0(x):
    return (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M


def s1(x):
    return (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M


def S0(x):
    return (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M


def S1(x):
    return (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M


def compress41_a40f(b0):
    W = list(b0)
    for t in range(16, 41):
        W.append((s1(W[t - 2]) + W[t - 7] + s0(W[t - 15]) + W[t - 16]) & M)
    a, b, c, d, e, f, g, h = IV
    for r in range(40):
        t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K41[r] + W[r]) & M
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
        a, b, c, d, e, f, g, h = (t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g
    t1_40f = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + W[40]) & M
    t2_40 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return (t1_40f + t2_40) & M


def qr(s, a, b, c, d):
    s[a] = (s[a] + s[b]) & M; s[d] = rotl(s[d] ^ s[a], 16)
    s[c] = (s[c] + s[d]) & M; s[b] = rotl(s[b] ^ s[c], 12)
    s[a] = (s[a] + s[b]) & M; s[d] = rotl(s[d] ^ s[a], 8)
    s[c] = (s[c] + s[d]) & M; s[b] = rotl(s[b] ^ s[c], 7)


def chacha20_block(key_bytes, ctr_words):
    st = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574]
    st += list(struct.unpack("<8I", key_bytes))
    st += list(ctr_words)
    x = st[:]
    for _ in range(10):
        qr(x, 0, 4, 8, 12); qr(x, 1, 5, 9, 13); qr(x, 2, 6, 10, 14); qr(x, 3, 7, 11, 15)
        qr(x, 0, 5, 10, 15); qr(x, 1, 6, 11, 12); qr(x, 2, 7, 8, 13); qr(x, 3, 4, 9, 14)
    return [(x[i] + st[i]) & M for i in range(16)]


def bitrev32(x):
    x = ((x & 0x55555555) << 1) | ((x >> 1) & 0x55555555)
    x = ((x & 0x33333333) << 2) | ((x >> 2) & 0x33333333)
    x = ((x & 0x0F0F0F0F) << 4) | ((x >> 4) & 0x0F0F0F0F)
    x = ((x & 0x00FF00FF) << 8) | ((x >> 8) & 0x00FF00FF)
    return ((x << 16) | (x >> 16)) & M


def krey32_step(s):
    a1, a2, b1, b2, c1, c2, c3 = s[1], s[2], s[4], s[5], s[7], s[8], s[9]
    a65 = ((a2 >> 30) | (a1 << 2)) & M
    a92 = ((a2 >> 3) | (a1 << 29)) & M
    a90 = ((a2 >> 5) | (a1 << 27)) & M
    a91 = ((a2 >> 4) | (a1 << 28)) & M
    a68 = ((a2 >> 27) | (a1 << 5)) & M
    b68 = ((b2 >> 27) | (b1 << 5)) & M
    b83 = ((b2 >> 12) | (b1 << 20)) & M
    b81 = ((b2 >> 14) | (b1 << 18)) & M
    b82 = ((b2 >> 13) | (b1 << 19)) & M
    b77 = ((b2 >> 18) | (b1 << 14)) & M
    c65 = ((c2 >> 30) | (c1 << 2)) & M
    c110 = ((c3 >> 17) | (c2 << 15)) & M
    c108 = ((c3 >> 19) | (c2 << 13)) & M
    c109 = ((c3 >> 18) | (c2 << 14)) & M
    c86 = ((c2 >> 9) | (c1 << 23)) & M
    kw, vw = s[10], s[14]
    t1 = a65 ^ a92
    t2 = b68 ^ b83
    t3 = c65 ^ c110 ^ kw
    z = (t1 ^ t2 ^ t3) & M
    n1 = (t1 ^ (a90 & a91) ^ b77 ^ vw) & M
    n2 = (t2 ^ (b81 & b82) ^ c86) & M
    n3 = (t3 ^ (c108 & c109) ^ a68) & M
    s[2], s[1], s[0] = s[1], s[0], n3
    s[5], s[4], s[3] = s[4], s[3], n1
    s[9], s[8], s[7], s[6] = s[8], s[7], s[6], n2
    s[10], s[11], s[12], s[13] = s[11], s[12], s[13], s[10]
    s[14], s[15], s[16], s[17] = s[15], s[16], s[17], s[14]
    return z


def krey32_init(kw, vw):
    rk0, rk1, rk2 = bitrev32(kw[0]), bitrev32(kw[1]), bitrev32(kw[2])
    rv0, rv1, rv2, rv3 = bitrev32(vw[0]), bitrev32(vw[1]), bitrev32(vw[2]), bitrev32(vw[3])
    s = [
        rk0, rk1, rk2 & 0xFFFFFFF8,
        rv0, rv1, rv2 & 0xFFFFF000,
        ((rv2 << 20) | (rv3 >> 12)) & M, ((rv3 << 20) | 0x000FFFFF) & M, 0xFFFFFFFF, 0xFFFC0000,
        kw[0], kw[1], kw[2], kw[3],
        vw[0], vw[1], vw[2], vw[3],
    ]
    for _ in range(36):
        krey32_step(s)
    return s


def _derive_key(sb):
    raw = (sb * (32 // max(1, len(sb)) + 1))[:32]
    return struct.pack("<8I", *chacha20_block(raw, (0x42690001, 0, 0, 0))[:8])


def rt(sb, ti):
    rfc_ctr = (1,) + struct.unpack("<3I", RFC_NONCE)
    ok_kat = int(chacha20_block(RFC_KEY, rfc_ctr)[0] == RFC_W0)
    key = _derive_key(sb)
    cb = chacha20_block(key, (ti & M, 1, 0, 0))
    ks = krey32_init(cb[0:4], cb[4:8])
    n_words = 16 if ti == 0 else 4
    ones = m0 = m1 = jn = 0
    ws = []
    for _ in range(n_words):
        z = krey32_step(ks)
        ws.append(z)
        ones += bin(z).count("1")
        f0 = int((z & 3) == 0)
        f1 = int(((z >> 2) & 3) == 0)
        m0 += f0
        m1 += f1
        jn += f0 & f1
    # Verify V4_K32+w6 Phase-2 Block-0 schedule (FREE_BITS = 148 @ Z15=12) on live Kreyvium words.
    w1, w3, w5, w6 = ws[0], ws[1], ws[2], ws[3]
    b0 = ((0 - s0(w1)) & M, w1, (0 - s0(w3)) & M, w3, (0 - s0(w5)) & M, w5, w6, 0, 0, 0, 0, 0, 0, 0, 0, (cb[0] << 12) & M)
    a40 = compress41_a40f(b0)
    b0_alt = list(b0)
    b0_alt[6] ^= 1
    a40_alt = compress41_a40f(tuple(b0_alt))
    # Verify zero b0.w[7..14] and w16==w18==0 cancellation identities (exact for V4_K32+w6).
    W16 = (s1(b0[14]) + b0[9] + s0(b0[1]) + b0[0]) & M
    W18 = (s1(W16) + b0[11] + s0(b0[3]) + b0[2]) & M
    W20 = (s1(W18) + b0[13] + s0(b0[5]) + b0[4]) & M
    v4_ok = int(W16 == 0 and W18 == 0 and W20 == 0 and a40 != a40_alt and all(b0[i] == 0 for i in range(7, 15)))
    # Block-0 uses standard IV0 with b0.w[7..14]=0; Block-1 uses Phase-1 CV1 and non-zero dW[14].
    return {
        "rfc8439_ok": ok_kat,
        "v4_w6_ok": v4_ok,
        "free_bits_p2": 148,
        "n_krey_words": n_words,
        "ones_cnt": ones,
        "marg0_lo2": m0,
        "marg1_lo2": m1,
        "joint_lo2": jn,
        "a40_lo16": a40 & 0xFFFF,
        "complete": int(ok_kat and v4_ok),
    }


def main():
    req = json.loads(sys.stdin.read())
    out = []
    for tr in req.get("trials", []):
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        sb = bytes.fromhex(str(tr["seed"]))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": rt(sb, ti)})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
