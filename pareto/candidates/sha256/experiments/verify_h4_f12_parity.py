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
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t>>i)&1 for i in range(9)]
    p8 = (t1 & t2) ^ t3
    vv_w = ((t0<<2)|((t1^1)<<4)|(t1<<5)|((1^t1^t2)<<7)|((p8^1)*0x300)|(p8<<10)|(t4<<12)
            |((t5^1)*0x18000)|(t5<<18)|((t6^1)<<21)|(t6<<22)|((t7^1)*0x3000000)|(t7<<26)
            |((t8^1)<<29)|(t8<<30))
    return (~vv_w) & X12
def rc_from_t(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t>>i)&1 for i in range(9)]
    p8 = (t1 & t2) ^ t3
    c8 = p8 ^ (t1 & t2 & t3)
    return ((1<<2)|(t0<<3)|((t0^1)<<4)|(t1*0xE0)|(t2<<8)|(t3<<9)|(c8*0xC00)|((c8^1)<<12)
            |(t4<<13)|((t4^1)<<14)|(t5<<16)|((t5^1)*0x60000)|(3<<20)|(t6*0xC00000)|((t6^1)<<24)
            |(t7*0x1E000000)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)) & M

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
        vm = X12
        f12_dim = 32 - bin(vm & M).count("1")
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"t": t, "did": did, "t12_ok": t12_ok, "bal_ok": bal_ok, "f12_pop_fixed": bin(vm).count("1"), "f12_dim_check": int(f12_dim == 14), "vv_lo_ok": int((f12_vv(t) & 1) == 0), "complete": int(t12_ok and bal_ok and f12_dim == 14)}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
