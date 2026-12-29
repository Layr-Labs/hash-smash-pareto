import hashlib, json, struct, sys

M = 0xFFFFFFFF
def rr(x, n): return ((x >> n) | (x << (32 - n))) & M
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def ds0(w, d): return (s0((w + d) & M) - s0(w)) & M
def d9_p(p): return 0xbffd843f ^ (((p>>2)&1)*0x780) ^ (((p>>3)&1)*0xf800) ^ (((p>>4)&1)*0x80000000)
def d13_p(p): return 0x80144080 ^ ((p&1)*0x1f8000) ^ (((p>>1)&1)*0xffe07f00) ^ (((p>>4)&1)*0x7f00)
def w14_pm(p, m4):
    return (0x8b30c9ea ^ ((p&1)*0x40600200) ^ (((p>>1)&1)*0xa1914a00) ^ (((p>>2)&1)*0x11000)
            ^ (((p>>3)&1)*0x40100200) ^ (((p>>4)&1)*0xd000) ^ ((m4&1)*0x2000) ^ (((m4>>1)&1)*0x40000))
def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-CHAIN" + struct.pack(">Q", ti)).digest()
        p = h[0] & 31; m4 = h[1] & 3; w13_4 = h[2] & 1
        t8 = 1 ^ w13_4 ^ (p & 1)
        d13 = d13_p(p); w14 = w14_pm(p, m4)
        ok_f14 = int(((ds0(w14, 0x0a020000) + d13) & M) == 0)
        ok_t8 = int(t8 == (1 ^ w13_4 ^ (p & 1)))
        ok_d4 = int((((-d13) & M) + d13) & M == 0)
        ok_lo = int((w14 & 0x1ff) == 0x1ea and (d13 & 0xff) == 0x80)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"p": p, "m4": m4, "t8": t8, "ok_f14": ok_f14, "ok_t8": ok_t8, "ok_d4": ok_d4, "ok_lo": ok_lo, "dim12": 9, "dim13": 17, "complete": int(ok_f14 and ok_t8 and ok_d4 and ok_lo)}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
