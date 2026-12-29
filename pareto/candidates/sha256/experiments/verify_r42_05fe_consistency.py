#!/usr/bin/env python3
"""hashsmash-experiments-v1 deterministic p=6 IV->S6 back-solve consistency check. Diagnostic only; enters no bound."""
import hashlib, json, sys

def rotr(x, n): return ((x >> n) | (x << (32 - n))) & 0xffffffff
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def CH(x, y, z): return (x & y) ^ ((~x) & z)
def MAJ(x, y, z): return (x & y) ^ (x & z) ^ (y & z)
K6 = [0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1]

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def main():
    req = _load_req()
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        z = int.from_bytes(hashlib.sha256(sb + b"r42_05fe_cons").digest()[:8], "little")
        def nxt():
            nonlocal z
            z = (z + 0x9e3779b97f4a7c15) & ((1 << 64) - 1)
            w = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & ((1 << 64) - 1)
            w = ((w ^ (w >> 27)) * 0x94d049bb133111eb) & ((1 << 64) - 1)
            return (w ^ (w >> 31)) & 0xffffffff
        cv = [nxt() for _ in range(8)]
        a_tgt = [nxt() for _ in range(6)]
        s = list(cv); ws = []
        for rk in range(6):
            t2 = (S0(s[0]) + MAJ(s[0], s[1], s[2])) & 0xffffffff
            t1 = (a_tgt[rk] - t2) & 0xffffffff
            wr = (t1 - s[7] - S1(s[4]) - CH(s[4], s[5], s[6]) - K6[rk]) & 0xffffffff
            ws.append(wr)
            s = [a_tgt[rk], s[0], s[1], s[2], (s[3] + t1) & 0xffffffff, s[4], s[5], s[6]]
        f = list(cv)
        for rk in range(6):
            t1 = (f[7] + S1(f[4]) + CH(f[4], f[5], f[6]) + K6[rk] + ws[rk]) & 0xffffffff
            t2 = (S0(f[0]) + MAJ(f[0], f[1], f[2])) & 0xffffffff
            f = [(t1 + t2) & 0xffffffff, f[0], f[1], f[2], (f[3] + t1) & 0xffffffff, f[4], f[5], f[6]]
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "s6_backsolve_ok": 1 if f == s else 0, "complete": 1,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
