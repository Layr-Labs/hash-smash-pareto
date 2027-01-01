#!/usr/bin/env python3
"""Live sequential-counter REF_c2 Block-0 audit (256 x 1152 = 294912 compressions)
plus 6-bit digest-xor-mask 0x3f diffusion/barrier smoke check (NOT a full-collision claim;
k=231, u=25, k231_m21_p12)."""
import hashlib, json, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3, CV5_LO8, CV5_LO16 = 0x5D426903, 0x69420003, 0x4A, 0x704A
PM = (4293918720, 4294967295, 4294967264, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (1048575, 0, 31, 0, 0, 0, 0, 0)
DM2, DM3, DM11, DM13 = 0x1DD01DD0, 0x22100000, 0xE2300000, 0xFFFFE230

def comp_r3(cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7,m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,m10,m11,m12,m13,m14,m15,flags):
    v0,v1,v2,v3,v4,v5,v6,v7 = cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7
    v8,v9,v10,v11,v12,v13,v14,v15 = 0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0,0,64,flags
    v0=(v0+v4+m0)&M;t=v12^v0;v12=((t>>16)|(t<<16))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>12)|(t<<20))&M;v0=(v0+v4+m1)&M;t=v12^v0;v12=((t>>8)|(t<<24))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>7)|(t<<25))&M
    v1=(v1+v5+m2)&M;t=v13^v1;v13=((t>>16)|(t<<16))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>12)|(t<<20))&M;v1=(v1+v5+m3)&M;t=v13^v1;v13=((t>>8)|(t<<24))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>7)|(t<<25))&M
    v2=(v2+v6+m4)&M;t=v14^v2;v14=((t>>16)|(t<<16))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>12)|(t<<20))&M;v2=(v2+v6+m5)&M;t=v14^v2;v14=((t>>8)|(t<<24))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>7)|(t<<25))&M
    v3=(v3+v7+m6)&M;t=v15^v3;v15=((t>>16)|(t<<16))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>12)|(t<<20))&M;v3=(v3+v7+m7)&M;t=v15^v3;v15=((t>>8)|(t<<24))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>7)|(t<<25))&M
    v0=(v0+v5+m8)&M;t=v15^v0;v15=((t>>16)|(t<<16))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>12)|(t<<20))&M;v0=(v0+v5+m9)&M;t=v15^v0;v15=((t>>8)|(t<<24))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>7)|(t<<25))&M
    v1=(v1+v6+m10)&M;t=v12^v1;v12=((t>>16)|(t<<16))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>12)|(t<<20))&M;v1=(v1+v6+m11)&M;t=v12^v1;v12=((t>>8)|(t<<24))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>7)|(t<<25))&M
    v2=(v2+v7+m12)&M;t=v13^v2;v13=((t>>16)|(t<<16))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>12)|(t<<20))&M;v2=(v2+v7+m13)&M;t=v13^v2;v13=((t>>8)|(t<<24))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>7)|(t<<25))&M
    v3=(v3+v4+m14)&M;t=v14^v3;v14=((t>>16)|(t<<16))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>12)|(t<<20))&M;v3=(v3+v4+m15)&M;t=v14^v3;v14=((t>>8)|(t<<24))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>7)|(t<<25))&M
    v0=(v0+v4+m2)&M;t=v12^v0;v12=((t>>16)|(t<<16))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>12)|(t<<20))&M;v0=(v0+v4+m6)&M;t=v12^v0;v12=((t>>8)|(t<<24))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>7)|(t<<25))&M
    v1=(v1+v5+m3)&M;t=v13^v1;v13=((t>>16)|(t<<16))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>12)|(t<<20))&M;v1=(v1+v5+m10)&M;t=v13^v1;v13=((t>>8)|(t<<24))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>7)|(t<<25))&M
    v2=(v2+v6+m7)&M;t=v14^v2;v14=((t>>16)|(t<<16))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>12)|(t<<20))&M;v2=(v2+v6+m0)&M;t=v14^v2;v14=((t>>8)|(t<<24))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>7)|(t<<25))&M
    v3=(v3+v7+m4)&M;t=v15^v3;v15=((t>>16)|(t<<16))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>12)|(t<<20))&M;v3=(v3+v7+m13)&M;t=v15^v3;v15=((t>>8)|(t<<24))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>7)|(t<<25))&M
    v0=(v0+v5+m1)&M;t=v15^v0;v15=((t>>16)|(t<<16))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>12)|(t<<20))&M;v0=(v0+v5+m11)&M;t=v15^v0;v15=((t>>8)|(t<<24))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>7)|(t<<25))&M
    v1=(v1+v6+m12)&M;t=v12^v1;v12=((t>>16)|(t<<16))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>12)|(t<<20))&M;v1=(v1+v6+m5)&M;t=v12^v1;v12=((t>>8)|(t<<24))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>7)|(t<<25))&M
    v2=(v2+v7+m9)&M;t=v13^v2;v13=((t>>16)|(t<<16))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>12)|(t<<20))&M;v2=(v2+v7+m14)&M;t=v13^v2;v13=((t>>8)|(t<<24))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>7)|(t<<25))&M
    v3=(v3+v4+m15)&M;t=v14^v3;v14=((t>>16)|(t<<16))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>12)|(t<<20))&M;v3=(v3+v4+m8)&M;t=v14^v3;v14=((t>>8)|(t<<24))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>7)|(t<<25))&M
    v0=(v0+v4+m3)&M;t=v12^v0;v12=((t>>16)|(t<<16))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>12)|(t<<20))&M;v0=(v0+v4+m4)&M;t=v12^v0;v12=((t>>8)|(t<<24))&M;v8=(v8+v12)&M;t=v4^v8;v4=((t>>7)|(t<<25))&M
    v1=(v1+v5+m10)&M;t=v13^v1;v13=((t>>16)|(t<<16))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>12)|(t<<20))&M;v1=(v1+v5+m12)&M;t=v13^v1;v13=((t>>8)|(t<<24))&M;v9=(v9+v13)&M;t=v5^v9;v5=((t>>7)|(t<<25))&M
    v2=(v2+v6+m13)&M;t=v14^v2;v14=((t>>16)|(t<<16))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>12)|(t<<20))&M;v2=(v2+v6+m2)&M;t=v14^v2;v14=((t>>8)|(t<<24))&M;v10=(v10+v14)&M;t=v6^v10;v6=((t>>7)|(t<<25))&M
    v3=(v3+v7+m7)&M;t=v15^v3;v15=((t>>16)|(t<<16))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>12)|(t<<20))&M;v3=(v3+v7+m14)&M;t=v15^v3;v15=((t>>8)|(t<<24))&M;v11=(v11+v15)&M;t=v7^v11;v7=((t>>7)|(t<<25))&M
    v0=(v0+v5+m6)&M;t=v15^v0;v15=((t>>16)|(t<<16))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>12)|(t<<20))&M;v0=(v0+v5+m5)&M;t=v15^v0;v15=((t>>8)|(t<<24))&M;v10=(v10+v15)&M;t=v5^v10;v5=((t>>7)|(t<<25))&M
    v1=(v1+v6+m9)&M;t=v12^v1;v12=((t>>16)|(t<<16))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>12)|(t<<20))&M;v1=(v1+v6+m0)&M;t=v12^v1;v12=((t>>8)|(t<<24))&M;v11=(v11+v12)&M;t=v6^v11;v6=((t>>7)|(t<<25))&M
    v2=(v2+v7+m11)&M;t=v13^v2;v13=((t>>16)|(t<<16))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>12)|(t<<20))&M;v2=(v2+v7+m15)&M;t=v13^v2;v13=((t>>8)|(t<<24))&M;v8=(v8+v13)&M;t=v7^v8;v7=((t>>7)|(t<<25))&M
    v3=(v3+v4+m8)&M;t=v14^v3;v14=((t>>16)|(t<<16))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>12)|(t<<20))&M;v3=(v3+v4+m1)&M;t=v14^v3;v14=((t>>8)|(t<<24))&M;v9=(v9+v14)&M;t=v4^v9;v4=((t>>7)|(t<<25))&M
    return v0^v8, v1^v9, v2^v10, v3^v11, v4^v12, v5^v13, v6^v14, v7^v15

def draw_pair(b0, cv1, seed_bytes):
    w0,w1,w2,w3,w4,w5,w6,w7 = struct.unpack("<8I", hashlib.sha256(seed_bytes + b":a").digest())
    w8,w9,w10,w11,w12,w13,w14,w15 = struct.unpack("<8I", hashlib.sha256(seed_bytes + b":b").digest())
    b0_hex = struct.pack("<16I", *b0).hex()
    b2,b3,b11,b13 = (w2+DM2)&M,(w3+DM3)&M,(w11+DM11)&M,(w13+DM13)&M
    for d in range(1536):
        q0 = (w0 + d) & M
        ha = comp_r3(*cv1, q0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15, 10)
        hb = comp_r3(*cv1, q0,w1,b2,b3,w4,w5,w6,w7,w8,w9,w10,b11,w12,b13,w14,w15, 10)
        if ((ha[7] ^ hb[7]) & 0x3F000000) == 0:
            ma = struct.pack("<16I", q0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15).hex()
            mb = struct.pack("<16I", q0,w1,b2,b3,w4,w5,w6,w7,w8,w9,w10,b11,w12,b13,w14,w15).hex()
            return b0_hex + ma, b0_hex + mb, d + 1
    return None, None, 1536

def run_trial(t_idx, seed_hex):
    sb = seed_hex.encode("ascii")
    s = struct.unpack("<8I", hashlib.sha256(sb).digest())
    m4,m5,m6,m7,m8,m9,m10,m11 = s
    c0=c1=c12=c13=0
    n=1152; h8=h16=u_ones=u_lsb=l1=l2=l4=l8=hist=av=ps_ones=0
    last_ps = (s[0]^t_idx^0x42696942)&M
    o = IV
    for idx in range(n):
        c0=(c0+1)&M
        if c0==0:
            c1=(c1+1)&M
            if c1==0:
                c12=(c12+1)&M
                if c12==0: c13=(c13+1)&M
        o = comp_r3(*IV, c0,c1,TAG_M2,TAG_M3,m4,m5,m6,m7,m8,m9,m10,m11,c12,c13,0,0, 1)
        b = o[5]&1
        if idx>=1: l1 += (b == (hist & 1))
        if idx>=2: l2 += (b == ((hist>>1) & 1))
        if idx>=4: l4 += (b == ((hist>>3) & 1))
        if idx>=8: l8 += (b == ((hist>>7) & 1))
        hist = ((hist<<1)|b)&0xFF
        if (o[5]&0xFF)==CV5_LO8:
            h8+=1
            u_ones += sum((o[wi]&UM[wi]).bit_count() for wi in range(8))
            u_lsb += o[0]&1
            cm = tuple(o[wi]&PM[wi] for wi in range(8))
            ps = comp_r3(*cm, h8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0, 2)[0]
            ps_ones += ps.bit_count(); last_ps = ps
            if (o[5]&0xFFFF)==CV5_LO16: h16+=1
        if idx<8:
            f = comp_r3(*IV, c0^(1<<(idx*4)),c1,TAG_M2,TAG_M3,m4,m5,m6,m7,m8,m9,m10,m11,c12,c13,0,0, 1)
            av += sum((o[wi]^f[wi]).bit_count() for wi in range(8))
    b0_last = (c0,c1,TAG_M2,TAG_M3,m4,m5,m6,m7,m8,m9,m10,m11,c12,c13,0,0)
    ma_hex, mb_hex, pair_draws = draw_pair(b0_last, o, sb)
    xs = (last_ps^0x42696942)&M
    if xs==0: xs=0x42696942
    xs_o=0; seen=set()
    for _ in range(512):
        xs^=(xs<<13)&M; xs^=(xs>>17); xs^=(xs<<5)&M; xs&=M
        xs_o+=xs.bit_count(); seen.add(xs)
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":{
        "b0_tested":n,"hit_lo8":h8,"hit_lo8_sq":h8*h8,"hit_lo16":h16,
        "cond_u_ones":u_ones,"cond_u_lsb":u_lsb,
        "lag1_eq":l1,"lag2_eq":l2,"lag4_eq":l4,"lag8_eq":l8,
        "avalanche_hd":av,"phase_seed_ones":ps_ones,
        "xorshift_ones":xs_o,"xorshift_unique":len(seen),"pair_draws":pair_draws,
        "complete":1 if (n==1152 and pair_draws<=1536) else 0,
    }}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
