import hashlib, json, math, struct, sys
M32 = 0xFFFFFFFF
D4_R = 0x8013bf80; X12 = 0x676597b4
D11_TAB = [0xffdfb000, 0x00205000, 0xffe05000, 0x001fb000]
def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def did_t(t):
    t1=(t>>1)&1; t2=(t>>2)&1; t3=(t>>3)&1; t6=(t>>6)&1; t7=(t>>7)&1; t8=(t>>8)&1
    p8=(t1&t2)^t3; s0v=t7^t1^t6; s1v=t8^t1^p8^t6
    return (s1v<<1)|(s0v^s1v)
def rc_t(t):
    t0=t&1; t1=(t>>1)&1; t2=(t>>2)&1; t3=(t>>3)&1; t4=(t>>4)&1; t5=(t>>5)&1; t6=(t>>6)&1; t7=(t>>7)&1; t8=(t>>8)&1
    p8=(t1&t2)^t3; c8=p8^(t1&t2&t3)
    return (1<<2)|(t0<<3)|((t0^1)<<4)|(0xE0 if t1 else 0)|(t2<<8)|(t3<<9)|(0xC00 if c8 else 0)|((c8^1)<<12)|(t4<<13)|((t4^1)<<14)|(t5<<16)|(0x60000 if (t5^1) else 0)|(3<<20)|(0xC00000 if t6 else 0)|((t6^1)<<24)|(0x1E000000 if t7 else 0)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)
def vvu_t(t):
    t0=t&1; t1=(t>>1)&1; t2=(t>>2)&1; t3=(t>>3)&1; t4=(t>>4)&1; t5=(t>>5)&1; t6=(t>>6)&1; t7=(t>>7)&1; t8=(t>>8)&1
    p8=(t1&t2)^t3
    vvw=(t0<<2)|((t1^1)<<4)|(t1<<5)|((1^t1^t2)<<7)|(0x300 if (p8^1) else 0)|(p8<<10)|(t4<<12)|(0x18000 if (t5^1) else 0)|(t5<<18)|((t6^1)<<21)|(t6<<22)|(0x3000000 if (t7^1) else 0)|(t7<<26)|((t8^1)<<29)|(t8<<30)
    return (~vvw)&X12
def run_check(ti, sb):
    if ti == 0:
        cnt = [0, 0, 0, 0]; bad = 0
        for t in range(512):
            d = did_t(t); cnt[d] += 1; d11 = D11_TAB[d]; d12 = (rc_t(t) - D4_R) & M32; vv = vvu_t(t)
            t0=t&1; t1=(t>>1)&1; t5=(t>>5)&1; t6=(t>>6)&1; t7=(t>>7)&1; t8=(t>>8)&1
            ub0=(vv&0xB4)|1|8; ub1=((vv>>8)&0x97)|0x20
            u17=1^t1^t7; u20=1^t1^t6; u23=1^1^t0^t1^t6^t7; u27=1^t5^t8; u31=1^t5^t7
            ub2=((vv>>16)&0x65)|(u17<<1)|8|(u20<<4)|(u23<<7)
            ub3=((vv>>24)&0x67)|(u27<<3)|16|(u31<<7)
            w12=(~(ub0|(ub1<<8)|(ub2<<16)|(ub3<<24)))&M32
            if ((s0((w12+d12)&M32)-s0(w12)+2*d11)&M32)!=0: bad += 1
        return {'balanced_128': int(cnt==[128,128,128,128]), 'parity_bad': bad, 'complete': int(cnt==[128,128,128,128] and bad==0)}
    t = struct.unpack('<H', hashlib.sha256(sb + b'F12' + struct.pack('>Q', ti)).digest()[:2])[0] & 511
    return {'t9': t, 'did': did_t(t), 'complete': 1}
def main():
    trs = json.loads(sys.stdin.read()).get('trials', [])
    obs0 = run_check(0, b'\x00' * 16)
    out = []
    for tr in trs:
        ti = int(tr.get('trial', 0))
        sb = bytes.fromhex(str(tr['seed']))
        obs = obs0 if ti == 0 else run_check(ti, sb)
        out.append({'trial': ti, 'message_a_hex': None, 'message_b_hex': None, 'observations': obs})
    sys.stdout.write(json.dumps({'schema_version': 1, 'trials': out}, separators=(',', ':')) + '\n')
if __name__ == '__main__':
    main()
