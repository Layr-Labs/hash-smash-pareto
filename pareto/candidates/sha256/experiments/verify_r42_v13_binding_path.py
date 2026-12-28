"""Pure-Python stdlib R42 v13 05FE+0x0137be70+t=-2^11 p=6 standard-IV Block-0 to Block-1 S_6 back-solve check (0 file reads)."""
import hashlib, json, struct, sys
M = 0xFFFFFFFF; B31 = 0x80000000
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K42 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P)
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M
ch = lambda e, f, g: ((e & f) ^ ((~e & M) & g)) & M
mj = lambda a, b, c: ((a & b) ^ (a & c) ^ (b & c)) & M
def stp(a, b, c, d, e, f, g, h, w, k):
    t1 = (h + S1(e) + ch(e, f, g) + k + w) & M
    t2 = (S0(a) + mj(a, b, c)) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)
def c42(blk):
    W = list(blk)
    for t in range(16, 42): W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M)
    s = IV
    for r in range(42): s = stp(*s, W[r], K42[r])
    return tuple((IV[i] + s[i]) & M for i in range(8))
def main():
    pl = json.loads(sys.stdin.read()); out = []
    for tr in pl.get("trials", []):
        ti = int(tr.get("trial", tr.get("trial_index", 0))); sb = str(tr["seed"])
        ok = 0
        messages = 0
        for j in range(16):
            messages += 1
            h = hashlib.sha256(f"{sb}:bs:{j}".encode()).digest()
            b0 = struct.unpack(">16I", h + hashlib.sha256(h).digest())
            cv1 = c42(b0)
            tg = struct.unpack("<8I", hashlib.sha256(f"{sb}:tg:{j}".encode()).digest())
            s = cv1; ws = []
            for r in range(6):
                t1 = (tg[5 - r] - S0(s[0]) - mj(s[0], s[1], s[2])) & M
                w = (t1 - s[7] - S1(s[4]) - ch(s[4], s[5], s[6]) - K42[r]) & M
                ws.append(w); s = stp(*s, w, K42[r])
            if s[0] == tg[0] and s[1] == tg[1] and s[2] == tg[2] and s[3] == tg[3]:
                ok += 1
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"messages": messages, "back_solve_s6_ok": ok, "complete": 1}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
