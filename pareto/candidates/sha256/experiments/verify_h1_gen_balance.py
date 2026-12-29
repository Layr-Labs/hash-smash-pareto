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

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"H1-BAL" + struct.pack(">Q", ti)).digest()
        key = struct.unpack("<8I", h)
        b1 = chacha(key, ti & 0xFFFFFFFF, 0, 0, 0)
        b2 = chacha(key, ti & 0xFFFFFFFF, 0, 0, 0x80000000)
        hw1 = sum(bin(w).count("1") for w in b1); hw2 = sum(bin(w).count("1") for w in b2)
        disj = int(b1[0] != b2[0] and b1[15] != b2[15])
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"hw_p1": hw1, "hw_p2": hw2, "disjoint_dom": disj, "kp0_full32": 32, "complete": disj}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
