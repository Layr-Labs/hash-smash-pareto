import hashlib, json, struct, sys

M = 0xFFFFFFFF
D11_TAB = (0xffdfb000, 0x00205000, 0xffe05000, 0x001fb000)
T12_TAB = (0x0040a000, 0xffbf6000, 0x003f6000, 0xffc0a000)
X12 = 0x676597b4
def did_from_t(t):
    t1,t2,t3,t6,t7,t8 = (t>>1)&1,(t>>2)&1,(t>>3)&1,(t>>6)&1,(t>>7)&1,(t>>8)&1
    p8 = (t1 & t2) ^ t3
    return (0, 3, 1, 2)[((t7 ^ t1 ^ t6) << 1) | (t8 ^ t1 ^ p8 ^ t6)]
def f12_vv(t):
    t0,t1,t5,t6,t7,t8 = t&1,(t>>1)&1,(t>>5)&1,(t>>6)&1,(t>>7)&1,(t>>8)&1
    return (t1<<2)|((t0^t1^t5^t7)<<4)|(t5<<5)|((t1^t6)<<7)|((t0^t6)<<8)|((t0^t1^t6^t8)<<9)|((t0^t1^t5^t7)<<10)|(t7<<12)|((t0^t1^t5^t6^t8)<<15)|((t0^t5)<<16)|((t5^t8)<<18)|((t1^t5^t6)<<21)|((t0^t7)<<22)|((t0^t1^t8)<<24)|((t1^t6^t8)<<25)|((t0^t1^t6^t7)<<26)|((t0^t1^t5^t8)<<29)|((t1^t6^t7)<<30)
def rc_from_t(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t>>i)&1 for i in range(9)]
    p8 = (t1 & t2) ^ t3
    return (0x8013bf80 ^ ((t0^1)*0x7f) ^ (t1*0x780) ^ (t2*0x1800) ^ (t3*0x6000) ^ (t4*0x18000)
            ^ (t5*0x60000) ^ (t6*0x180000) ^ (t7*0x600000) ^ (t8*0x1800000) ^ ((t7^t1^t6)*0x2000000)
            ^ ((t8^t1^p8^t6)*0x4000000)) & M

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-F12" + struct.pack(">Q", ti)).digest()
        t = ((h[0] << 1) | (h[1] & 1)) & 0x1FF
        did = did_from_t(t); exp_t12 = ((-2 * D11_TAB[did]) & M)
        # Check did table and 4-way balance across all 512 t on trial 0
        if ti == 0:
            cnt = [0, 0, 0, 0]
            for tt in range(512): cnt[did_from_t(tt)] += 1
            bal_ok = int(cnt == [128, 128, 128, 128])
        else:
            bal_ok = 1
        t12_ok = int(exp_t12 == T12_TAB[did])
        vm = (~X12) & M
        f12_dim = 32 - bin(vm & M).count("1")
        out.append({"trial": ti, "observations": {"t": t, "did": did, "t12_ok": t12_ok, "bal_ok": bal_ok, "f12_pop_fixed": bin(vm).count("1"), "f12_dim_check": int(f12_dim == 14), "vv_lo_ok": int((f12_vv(t) & 1) == 0), "complete": int(t12_ok and bal_ok)}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
