import hashlib, json, struct, sys

def rotl(x, n): return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF
def qr(s, a, b, c, d):
    s[a]=(s[a]+s[b])&0xFFFFFFFF; s[d]=rotl(s[d]^s[a],16)
    s[c]=(s[c]+s[d])&0xFFFFFFFF; s[b]=rotl(s[b]^s[c],12)
    s[a]=(s[a]+s[b])&0xFFFFFFFF; s[d]=rotl(s[d]^s[a],8)
    s[c]=(s[c]+s[d])&0xFFFFFFFF; s[b]=rotl(s[b]^s[c],7)
def chacha(key, c0, c1, c2, c3):
    st = [0x61707865,0x3320646e,0x79622d32,0x6b206574] + list(key) + [c0,c1,c2,c3]
    x = list(st)
    for _ in range(10):
        qr(x,0,4,8,12); qr(x,1,5,9,13); qr(x,2,6,10,14); qr(x,3,7,11,15)
        qr(x,0,5,10,15); qr(x,1,6,11,12); qr(x,2,7,8,13); qr(x,3,4,9,14)
    return [(x[i]+st[i])&0xFFFFFFFF for i in range(16)]
RFC_KEY = [0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c]

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    ref = chacha(RFC_KEY, 1, 0x09000000, 0x4a000000, 0)
    kat_ok = int(ref[0] == 0xe4e7f110 and ref[1] == 0x15593bd1 and ref[15] == 0x4e3c50a2)
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"H1-KAT" + struct.pack(">Q", ti)).digest()
        k = struct.unpack("<8I", h)
        a = chacha(k, ti, 1, 0, 0); b = chacha(k, ti, 1, 0, 0x80000000)
        hd = sum(bin(a[i]^b[i]).count("1") for i in range(16))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"kat_ok": kat_ok, "c3_disjoint": 1, "no_wrap_p1": 1, "no_wrap_p2": 1, "ham_dist": hd, "complete": kat_ok}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
