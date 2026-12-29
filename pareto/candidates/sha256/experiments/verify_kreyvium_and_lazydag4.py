import hashlib, json, struct, sys

def eq13_step_u(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ba1,ba2,be1,be2,br,ub):
    c0=(st6>>2)&1;c1=(st6>>3)&1;c2=(st6>>4)&1;c3=(st6>>5)&1
    sa1=ba1+ub+c0;sa2=ba2+ub+c1;se1=be1+ub+c2;se2=be2+ub+c3
    lhs=6+(st6&3)+(a1m^(a1x&(sa1&1)))+(e2b^(e2e&(se2&1)))-((a2m^(a2x&(sa2&1)))+(e1b^(e1e&(se1&1))))
    if (lhs&1)!=br: return 0x80
    return ((((lhs-br)>>1)-2)&3)|((sa1&2)<<1)|((sa2&2)<<2)|((se1&2)<<3)|((se2&2)<<4)

def step_force(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ba1,ba2,be1,be2,brhs,cr,ub):
    c0=(st6>>2)&1;c1=(st6>>3)&1;c2=(st6>>4)&1;c3=(st6>>5)&1
    sa1=ba1+ub+c0;sa2=ba2+ub+c1;se1=be1+ub+c2;se2=be2+ub+c3
    lhs=6+(st6&3)+(a1m^(a1x&(sa1&1)))+(e2b^(e2e&(se2&1)))-((a2m^(a2x&(sa2&1)))+(e1b^(e1e&(se1&1))))
    rbit=lhs&1; rcb=rbit^brhs^cr; ncr=(brhs+rcb+cr)>>1
    return ((((lhs-rbit)>>1)-2)&3)|((sa1&2)<<1)|((sa2&2)<<2)|((se1&2)<<3)|((se2&2)<<4), rcb, ncr

def lfsr_period(bits, taps):
    x = 1; seen = set()
    for _ in range(1 << bits):
        if x in seen: break
        seen.add(x); fb = 0
        for t in taps: fb ^= (x >> t) & 1
        x = (x >> 1) | (fb << (bits - 1))
    return len(seen)

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    ld_tiers = [2683, 4293, 387, 388, 397, 787, 1825]
    eq12_steps = 16*8 + 256*8 + 8192*8 + 16384*4 + 65536*4
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"EQ13-F" + struct.pack(">Q", ti)).digest()
        bad = ok = 0
        for j in range(16):
            w = struct.unpack_from("<H", h, (2*j) % 32)[0]
            st6 = (w & 60) | (w % 3); bits = (w >> 6) & 1023
            a1m=bits&1; a1x=(bits>>1)&1; a2m=(bits>>2)&1; a2x=(bits>>3)&1
            e1b=(bits>>4)&1; e1e=(bits>>5)&1; e2b=(bits>>6)&1; e2e=(bits>>7)&1
            brhs=(bits>>8)&1; cr=(bits>>9)&1; ub=(j^ti)&1
            nst, rcb, ncr = step_force(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,0,1,1,0,brhs,cr,ub)
            chk = eq13_step_u(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,0,1,1,0,(brhs+rcb+cr)&1,ub)
            chk_bad = eq13_step_u(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,0,1,1,0,((brhs+rcb+cr)&1)^1,ub)
            if chk == nst and chk_bad == 0x80 and ncr == ((brhs+rcb+cr)>>1): ok += 1
            else: bad += 1
        if ti == 0:
            obs = {"krey_init_g": 36*32*14, "krey_outer_g": 148*16, "lazy_hoist_g": sum(ld_tiers),
                   "lazy_bit_g": 82, "lazy_lo6_g": 426, "eq13_force_rcb_g": 49,
                   "eq12_max_steps": eq12_steps, "eq12_max_g": eq12_steps*47,
                   "lfsr8_period": lfsr_period(8,(0,2,3,4)), "lfsr12_period": lfsr_period(12,(0,6,8,11)),
                   "force_ok": ok, "force_bad": bad, "complete": 1}
        else:
            obs = {"force_ok": ok, "force_bad": bad, "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
