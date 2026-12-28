"""Live organizer-seeded 42R hoisted Block-0 sweep diagnostic for H1-b0-uniform-cv1 & H2-online-fiber-independence (0 file reads)."""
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
def stp(a, b, c, d, e, f, g, h, w, k):
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + k + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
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
        base = list(struct.unpack(">16I", hashlib.sha256((sb + ":h1:0").encode()).digest() + hashlib.sha256((sb + ":h1:1").encode()).digest()))
        s15 = IV
        for r in range(15): s15 = stp(*s15, base[r], K42[r])
        nd = 64; dcnt = 0; pe = m0 = m1 = jt = 0
        for j in range(nd):
            w15 = (base[15] + j) & M; blk = base[:15] + [w15]
            W = list(blk)
            for t in range(16, 42): W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M)
            s = s15
            for r in range(15, 42): s = stp(*s, W[r], K42[r])
            cv = tuple((IV[i] + s[i]) & M for i in range(8))
            if j == 0 and cv != c42(blk): pe += 1
            b0 = int((cv[0] & 3) == 0); b1 = int((cv[4] & 3) == 0)
            m0 += b0; m1 += b1; jt += int(b0 and b1); dcnt += 1
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"n_draws": dcnt, "h1_par_err": pe, "marg0_lo2": m0, "marg1_lo2": m1, "joint_lo2": jt, "complete": 1}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
