import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
def rl(x, n): return ((x << n) | (x >> (32 - n))) & M32
def br32(x):
    r = 0
    for i in range(32): r = (r << 1) | ((x >> i) & 1)
    return r
def lfsr_tick(x, bits, taps):
    fb = 0
    for t in taps: fb ^= (x >> t) & 1
    return (x >> 1) | (fb << (bits - 1))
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
    return [(x[i] + st[i]) & M32 for i in range(16)]
def krey_step(s, nbits=32):
    a65=((s[2]>>30)|(s[1]<<2))&M32; a92=((s[2]>>3)|(s[1]<<29))&M32
    a90=((s[2]>>5)|(s[1]<<27))&M32; a91=((s[2]>>4)|(s[1]<<28))&M32; a68=((s[2]>>27)|(s[1]<<5))&M32
    b68=((s[5]>>27)|(s[4]<<5))&M32; b83=((s[5]>>12)|(s[4]<<20))&M32
    b81=((s[5]>>14)|(s[4]<<18))&M32; b82=((s[5]>>13)|(s[4]<<19))&M32; b77=((s[5]>>18)|(s[4]<<14))&M32
    c65=((s[8]>>30)|(s[7]<<2))&M32; c110=((s[9]>>17)|(s[8]<<15))&M32
    c108=((s[9]>>19)|(s[8]<<13))&M32; c109=((s[9]>>18)|(s[8]<<14))&M32; c86=((s[8]>>9)|(s[7]<<23))&M32
    t1=a65^a92; t2=b68^b83; t3=c65^c110^s[10]
    m = M32 if nbits == 32 else ((1 << nbits) - 1)
    z=(t1^t2^t3)&m; n1=(t1^(a90&a91)^b77^s[14])&m; n2=(t2^(b81&b82)^c86)&m; n3=(t3^(c108&c109)^a68)&m
    if nbits == 32:
        s[2],s[1],s[0]=s[1],s[0],n3; s[5],s[4],s[3]=s[4],s[3],n1; s[9],s[8],s[7],s[6]=s[8],s[7],s[6],n2
        s[10],s[11],s[12],s[13]=s[11],s[12],s[13],s[10]; s[14],s[15],s[16],s[17]=s[15],s[16],s[17],s[14]
    else:
        sh=32-nbits
        s[2]=((s[2]>>nbits)|(s[1]<<sh))&M32; s[1]=((s[1]>>nbits)|(s[0]<<sh))&M32; s[0]=((s[0]>>nbits)|(n3<<sh))&M32
        s[5]=((s[5]>>nbits)|(s[4]<<sh))&M32; s[4]=((s[4]>>nbits)|(s[3]<<sh))&M32; s[3]=((s[3]>>nbits)|(n1<<sh))&M32
        s[9]=((s[9]>>nbits)|(s[8]<<sh))&M32; s[8]=((s[8]>>nbits)|(s[7]<<sh))&M32; s[7]=((s[7]>>nbits)|(s[6]<<sh))&M32; s[6]=((s[6]>>nbits)|(n2<<sh))&M32
        s[10],s[11],s[12],s[13]=[((s[10+i]>>nbits)|(s[10+((i+1)&3)]<<sh))&M32 for i in range(4)]
        s[14],s[15],s[16],s[17]=[((s[14+i]>>nbits)|(s[14+((i+1)&3)]<<sh))&M32 for i in range(4)]
    return z
def krey_init(kw, vw):
    rk=[br32(x) for x in kw[:3]]; rv=[br32(x) for x in vw]
    s=[rk[0],rk[1],rk[2]&0xFFFFFFF8,rv[0],rv[1],rv[2]&0xFFFFF000,
       ((rv[2]<<20)|(rv[3]>>12))&M32,((rv[3]<<20)|0xFFFFF)&M32,M32,0xFFFC0000,
       kw[0],kw[1],kw[2],kw[3],vw[0],vw[1],vw[2],vw[3]]
    for _ in range(36): krey_step(s, 32)
    return s

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        k = list(struct.unpack("<8I", hashlib.sha256(sb + b"H8-LIVE" + struct.pack(">Q", ti)).digest()))
        cb = chacha20_block(k, ti, 0, 0, 0)
        ks = krey_init(cb[:4], cb[4:8])
        l4 = l8 = l12 = 1; hi4 = hi8 = hi12 = ones = 0
        for _ in range(8):
            z0=krey_step(ks); z1=krey_step(ks); z2=krey_step(ks); z3=krey_step(ks); z4=krey_step(ks,20)
            ones += (z0.bit_count() + z4.bit_count())
            l4 = lfsr_tick(l4, 4, (0, 1))
            if l4 == 1: hi4 += 1
            l8 = lfsr_tick(l8, 8, (0, 2, 3, 4))
            if l8 == 1: hi8 += 1
            l12 = lfsr_tick(l12, 12, (0, 6, 8, 11))
            if l12 == 1: hi12 += 1
        obs = {"outers": 8, "ones_416": ones, "l4_wrap": hi4, "l8_wrap": hi8, "l12_wrap": hi12,
               "under_caps": int(hi4 == 0 and hi8 == 0 and hi12 == 0 and 120 <= ones <= 296), "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
