#!/usr/bin/env python3
"""hashsmash-experiments-v1 seed-varying RFC 9861 TurboSHAKE128 (r=1344, 0x1f) + unmodified 42R SHA-256 PRG diagnostic.
Exercises the exact 12-round Keccak-p[1600,12] block function and 42R FIPS-180-4 compression + feed-forward."""
import hashlib, json, sys

M64 = 0xffffffffffffffff
M32 = 0xffffffff
def rl64(x, n): return ((x << n) | (x >> (64 - n))) & M64
def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def CH(x, y, z): return (x & y) ^ ((~x) & z)
def MAJ(x, y, z): return (x & y) ^ (x & z) ^ (y & z)

TS_RPI = (
    (0,0,0),(10,1,1),(20,2,62),(5,3,28),(15,4,27),
    (16,5,36),(1,6,44),(11,7,6),(21,8,55),(6,9,20),
    (7,10,3),(17,11,10),(2,12,43),(12,13,25),(22,14,39),
    (23,15,41),(8,16,45),(18,17,15),(3,18,21),(13,19,8),
    (14,20,18),(24,21,2),(9,22,61),(19,23,56),(4,24,14),
)
TS_RCS = (
    0x000000008000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,
    0x8000000000008002,0x8000000000000080,0x000000000000800a,0x800000008000000a,
    0x8000000080008081,0x8000000000008080,0x0000000080000001,0x8000000080008008,
)
IV = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
KK = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,
]

def ts128_block(r0, r1, r2, r3, c0, c1, c2, c3):
    k = [r0, r1, r2, r3, c0, c1, c2, c3, 0x1f] + [0] * 11 + [0x8000000000000000] + [0] * 4
    b = [0] * 25
    for rc in TS_RCS:
        tc = [k[x] ^ k[x+5] ^ k[x+10] ^ k[x+15] ^ k[x+20] for x in range(5)]
        td = [tc[(x+4)%5] ^ rl64(tc[(x+1)%5], 1) for x in range(5)]
        for i in range(25): k[i] ^= td[i % 5]
        for dst, src, rot in TS_RPI: b[dst] = rl64(k[src], rot) if rot else k[src]
        for y in (0, 5, 10, 15, 20):
            for x in range(5): k[y+x] = b[y+x] ^ ((~b[y+(x+1)%5]) & b[y+(x+2)%5])
        k[0] ^= rc
    return k[:21]

def sha42_ff(m16):
    w = list(m16)
    for r in range(16, 42):
        w.append((s1(w[r-2]) + w[r-7] + s0(w[r-15]) + w[r-16]) & M32)
    a, b, c, d, e, f, g, h = IV
    for r in range(42):
        t1 = (h + S1(e) + CH(e, f, g) + KK[r] + w[r]) & M32
        t2 = (S0(a) + MAJ(a, b, c)) & M32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(IV[i] + x) & M32 for i, x in enumerate((a, b, c, d, e, f, g, h))]

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def main():
    req = _load_req()
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        rs = [int.from_bytes(sb[8*i:8*i+8], "little") for i in range(4)]
        out21 = ts128_block(rs[0], rs[1], rs[2], rs[3], t, 0, 0, 0)
        hw_ts = sum(x.bit_count() for x in out21)
        m16 = []
        for i in range(8):
            m16.append(out21[i] & M32)
            m16.append((out21[i] >> 32) & M32)
        h0 = sha42_ff(m16)
        hw_sha = sum(x.bit_count() for x in h0)
        m16f = list(m16); m16f[0] ^= 1
        h1 = sha42_ff(m16f)
        av_bits = sum((a ^ b).bit_count() for a, b in zip(h0, h1))
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "hw_ts": hw_ts, "hw_sha": hw_sha, "av_bits": av_bits,
            "ts_bal_ok": 1 if 400 <= hw_ts <= 944 else 0,
            "sha_bal_ok": 1 if 64 <= hw_sha <= 192 else 0,
            "avalanche_ok": 1 if av_bits >= 64 else 0,
            "complete": 1,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
