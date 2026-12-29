import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K40 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P[:40])
RFC8439_EXP = (
    0xe4e7f110, 0x15593bd1, 0x1fdd0f50, 0xc47120a3,
    0xc7f4d1c7, 0x0368c033, 0x9aaa2204, 0x4e6cd4c3,
    0x466482d2, 0x09aa9f07, 0x05d7c214, 0xa2028bd9,
    0xd19c12b5, 0xb94e16de, 0xe883d0cb, 0x4e3c50a2,
)
P1_G_WIN = 5639092780295376896
R40_G_MACRO = 107446945283554
K_MACRO = 35184372088832

def rl(x, n): return ((x << n) | (x >> (32 - n))) & M32
def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def S0(x): return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
def S1(x): return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)

def chacha20_block(key8, c0, c1, c2, c3):
    st = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574] + list(key8) + [c0, c1, c2, c3]
    x = list(st)
    def qr(a, b, c, d):
        x[a]=(x[a]+x[b])&M32; x[d]=rl(x[d]^x[a],16)
        x[c]=(x[c]+x[d])&M32; x[b]=rl(x[b]^x[c],12)
        x[a]=(x[a]+x[b])&M32; x[d]=rl(x[d]^x[a],8)
        x[c]=(x[c]+x[d])&M32; x[b]=rl(x[b]^x[c],7)
    for _ in range(10):
        qr(0,4,8,12); qr(1,5,9,13); qr(2,6,10,14); qr(3,7,11,15)
        qr(0,5,10,15); qr(1,6,11,12); qr(2,7,8,13); qr(3,4,9,14)
    return tuple((x[i] + st[i]) & M32 for i in range(16))

def compress40_b0(c0, c1, c2, c3, coin4):
    w = [0]*40
    w[11]=c0^coin4[0]; w[12]=c1^coin4[1]; w[13]=c2^coin4[2]; w[14]=c3^coin4[3]
    w[5]=(-w[14])&M32; w[4]=(-w[13]-s0(w[5]))&M32; w[3]=(-w[12]-s0(w[4]))&M32
    w[2]=(-w[11]-s0(w[3]))&M32; w[1]=(-s0(w[2]))&M32; w[0]=(-s1(w[14])-s0(w[1]))&M32
    for t in range(16, 40):
        w[t] = (s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M32
    a,b,c,d,e,f,g,h = IV
    for r in range(40):
        t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + K40[r] + w[r]) & M32
        t2 = (S0(a) + ((a & b) | (a & c) | (b & c))) & M32
        a,b,c,d,e,f,g,h = (t1+t2)&M32, a, b, c, (d+t1)&M32, e, f, g
    return tuple((IV[i] + v) & M32 for i, v in enumerate((a,b,c,d,e,f,g,h)))

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    rfc_k = (0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c)
    rfc_ok = int(chacha20_block(rfc_k, 1, 0x09000000, 0x4a000000, 0) == RFC8439_EXP)
    p1_blks_bits = (P1_G_WIN * (1 << 23)).bit_length()
    p2_sw_bits = (R40_G_MACRO * K_MACRO).bit_length()
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"H1-DOM" + struct.pack(">Q", ti)).digest()
        win_lo, mi_lo, sw_idx = struct.unpack_from("<QQQ", h, 0)
        win_lo %= P1_G_WIN; win_hi = 0
        mi_lo %= R40_G_MACRO; mi_hi = 0
        sw_idx %= K_MACRO
        pair = h[24] & 0x7F; sub = h[25] & 0x0F; blk = h[26] & 0x0F
        p1_c0 = (pair << 8) | (sub << 4) | blk | ((win_lo & 0x1FF) << 23)
        p1_c1 = (win_lo >> 9) & M32
        p1_c2 = ((win_lo >> 41) | (win_hi << 23)) & M32
        p1_c3 = (win_hi >> 9) & 0x7FFFFFFF
        p2_c0 = sw_idx & M32
        p2_c1 = ((sw_idx >> 32) & 0x1FFF) | ((mi_lo & 0x7FFFF) << 13)
        p2_c2 = (mi_lo >> 19) & M32
        p2_c3 = 0x80000000 | ((mi_lo >> 51) & 0x1FFF) | ((mi_hi & 0x3FFFF) << 13)
        coin4 = struct.unpack_from("<4I", h, 16)
        cv0 = compress40_b0(p2_c0, p2_c1, p2_c2, p2_c3, coin4)
        cv1 = compress40_b0(p2_c0 ^ (1 << (ti & 31)), p2_c1, p2_c2, p2_c3, coin4)
        av_hd = sum((cv0[i] ^ cv1[i]).bit_count() for i in range(8))
        disj = int((p1_c3 >> 31) == 0 and (p2_c3 >> 31) == 1 and (p1_c0,p1_c1,p1_c2,p1_c3) != (p2_c0,p2_c1,p2_c2,p2_c3))
        if ti == 0:
            obs = {"rfc8439_ok": rfc_ok, "p1_blks_bits": p1_blks_bits, "p2_sw_bits": p2_sw_bits,
                    "p1_c3_msb0": int((p1_c3 >> 31) == 0), "p2_c3_msb1": int((p2_c3 >> 31) == 1),
                    "domains_disjoint": disj, "no_wrap_ok": int(p1_blks_bits <= 127 and p2_sw_bits <= 127),
                    "av_hd": av_hd, "av_ok": int(80 <= av_hd <= 176), "complete": 1}
        else:
            obs = {"p1_c3_msb0": int((p1_c3 >> 31) == 0), "p2_c3_msb1": int((p2_c3 >> 31) == 1),
                    "domains_disjoint": disj, "av_hd": av_hd, "av_ok": int(80 <= av_hd <= 176), "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
