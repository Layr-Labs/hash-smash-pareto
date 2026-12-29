import hashlib, json, struct, sys

PM = (0xfabd36d5, 0x62150240, 0xd6bf37b4, 0x60251200, 0x40211200, 0x40010000)
def eq13_step(st, a1m, a1x, a2m, a2x, e1b, e1e, e2b, e2e, ca1, ca2, ce1, ce2, rhs, u):
    ca,ce,c1,c2,c3,c4 = st&1,(st>>1)&1,(st>>2)&1,(st>>3)&1,(st>>4)&1,(st>>5)&1
    sa1,sa2,se1,se2 = ca1+u+c1,ca2+u+c2,ce1+u+c3,ce2+u+c4
    m1 = a1m ^ (a1x & (sa1 & 1)); m2 = a2m ^ (a2x & (sa2 & 1))
    ch1 = e1b ^ (e1e & (se1 & 1)); ch2 = e2b ^ (e2e & (se2 & 1))
    s = 6 + (ca | (ce << 1)) + m1 + ch2 - m2 - ch1 - rhs
    if s & 1: return 0x80
    nceq = ((s >> 1) - 2) & 3
    return nceq | ((sa1 >> 1) << 2) | ((sa2 >> 1) << 3) | ((se1 >> 1) << 4) | ((se2 >> 1) << 5)

def main():
    fb = [32 - bin(m).count("1") for m in PM]
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-KL" + struct.pack(">Q", ti)).digest()
        st = h[0] & 63; b = struct.unpack("<H", h[1:3])[0]
        ns = eq13_step(st, b&1,(b>>1)&1,(b>>2)&1,(b>>3)&1,(b>>4)&1,(b>>5)&1,(b>>6)&1,(b>>7)&1,(b>>8)&1,(b>>9)&1,(b>>10)&1,(b>>11)&1,(b>>12)&1,(b>>13)&1)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"krey_words": 4, "free_bits": sum(fb), "eq13_valid": int((ns & 0x80) == 0 or ns == 0x80), "step_out": ns, "complete": int(sum(fb) == 128)}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
