#!/usr/bin/env python3
"""Deterministic verification of BLAKE3 r=4 2-block CV1, OptDAG MDFA/PFA gate count,
32-lane bit-sliced equivalence vs literal verifier/blake3.py, and 10-bit masked 2-block pairs."""
from __future__ import annotations
import hashlib, json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from verifier.blake3 import IV, MASK, PERMUTATION, _compress as ref_compress, blake3 as ref_blake3

ROUNDS = 4
B0_CTR = 0x37DBB227
M_FIXED = (1073741825, 1073741825, 3221225472, 1073741824, 3221225473, 1073741825, 3221225472, 3221225473)
EXP_CV1 = (1445516112, 2988872846, 647400052, 2249848636, 3813979346, 1734843853, 1407236259, 773109538)
EXP_G_STEP = 23330
T_DP = 45
D0 = 111
BLOCKS = json.loads('{"b0_4g_pfa":[[["XOR",0,0,1,0],["XOR",2,0,3,0],["AND",1,1,3,1],["AND",3,0,4,0]],[[4,0],[5,1],[6,0]]],"b0_5g":[[["AND",1,0,2,0],["XOR",1,0,2,0],["XOR",0,0,4,0],["AND",4,0,5,1],["XOR",3,0,6,0]],[[5,0],[7,0]]],"b1_1bit_8g":[[["XOR",1,0,3,0],["XOR",0,0,4,0],["AND",2,0,5,0],["AND",0,1,1,1],["XOR",2,0,5,0],["XOR",6,0,7,0],["AND",3,1,5,0],["XOR",9,0,10,0]],[[8,0],[6,0],[11,1]]],"mid_c0_7g":[[["AND",2,0,3,1],["AND",0,0,1,0],["XOR",0,0,1,0],["AND",3,0,6,0],["XOR",3,0,6,0],["XOR",4,0,5,0],["AND",7,1,9,1]],[[8,0],[5,0],[10,1]]],"mid_c1_7g":[[["XOR",1,0,2,0],["XOR",0,0,1,0],["AND",3,1,4,0],["XOR",3,0,5,0],["AND",0,1,7,1],["XOR",1,0,8,0],["XOR",6,0,9,0]],[[7,1],[8,1],[10,1]]],"b30_8g":[[["XOR",0,0,2,0],["XOR",4,0,5,0],["XOR",0,0,3,0],["AND",4,1,7,1],["XOR",1,0,2,0],["AND",6,0,9,1],["XOR",1,0,6,0],["XOR",8,0,10,0]],[[11,0],[12,1]]],"b30_c0_6g":[[["XOR",1,0,3,0],["XOR",0,0,1,0],["AND",4,0,5,1],["XOR",3,0,5,0],["AND",2,1,3,1],["XOR",6,0,8,0]],[[7,0],[9,1]]],"b30_c1_6g":[[["XOR",0,0,1,0],["XOR",3,0,4,0],["XOR",2,0,4,0],["AND",3,1,6,1],["AND",1,0,4,1],["XOR",7,0,8,0]],[[5,1],[9,1]]],"mid_9g_pre":[[["XOR",0,0,1,0],["XOR",2,0,4,0],["XOR",5,0,6,0],["XOR",3,0,6,0],["AND",4,1,8,1],["XOR",6,0,9,0],["XOR",1,0,6,0],["AND",5,1,11,0],["XOR",9,0,12,0]],[[7,0],[10,1],[13,1]]]}')


def ror32(x, n): return ((x >> n) | (x << (32 - n))) & MASK


class OptDAG:
    def __init__(self, n_in):
        self.n_in = n_in
        self.gates = []
    def xor2(self, a, b):
        if a <= 1: return b ^ a
        if b <= 1: return a ^ b
        neg = (a & 1) ^ (b & 1)
        gid = self.n_in + 1 + len(self.gates)
        self.gates.append(("XOR", a & ~1, b & ~1))
        return (gid << 1) ^ neg
    def and2(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        gid = self.n_in + 1 + len(self.gates)
        self.gates.append(("AND", a, b))
        return gid << 1
    def or2(self, a, b):
        return self.and2(a ^ 1, b ^ 1) ^ 1
    def blk(self, name, ins):
        gs, outs = BLOCKS[name]
        w = list(ins)
        for op, i, ia, j, ib in gs:
            a, b = w[i] ^ ia, w[j] ^ ib
            w.append(self.and2(a, b) if op == "AND" else self.xor2(a, b))
        return [w[n] ^ inv for n, inv in outs]
    def ha(self, a, b, c0=0):
        s = self.xor2(a, b) ^ c0
        c = self.or2(a, b) if c0 else self.and2(a, b)
        return s, c
    def fa(self, a, b, ci):
        p = self.xor2(a, b); q = self.xor2(a, ci); r = self.and2(p, q)
        return self.xor2(p, ci), self.xor2(r, a)
    def pfa30(self, a, b, ci):
        p = self.xor2(a, b); q = self.xor2(a, ci)
        return self.xor2(p, ci) ^ 1, self.or2(p, q)
    def add2(self, A, B):
        out = [0]*32
        out[0], c = self.ha(A[0], B[0], 0)
        for i in range(1, 31): out[i], c = self.fa(A[i], B[i], c)
        out[31] = self.xor2(self.xor2(A[31], B[31]), c)
        return out
    def add3_c(self, A, B, C):
        out = [0]*32
        b0, b30, b31 = C & 1, (C >> 30) & 1, (C >> 31) & 1
        out[0], c = self.ha(A[0], B[0], b0)
        for i in range(1, 30): out[i], c = self.fa(A[i], B[i], c)
        if b30: out[30], c = self.pfa30(A[30], B[30], c)
        else:   out[30], c = self.fa(A[30], B[30], c)
        out[31] = self.xor2(self.xor2(A[31], B[31]), c) ^ b31
        return out
    def add3_v(self, A, B, M):
        out = [0]*32
        out[0], c = self.blk("b0_5g", [A[0], B[0], M[0]])
        out[1], t0, t1 = self.blk("b1_1bit_8g", [A[1], B[1], M[1], c])
        for i in range(2, 30): out[i], t0, t1 = self.blk("mid_9g_pre", [A[i], B[i], M[i], t0, t1])
        out[30], c = self.blk("b30_8g", [A[30], B[30], M[30], t0, t1])
        out[31] = self.xor2(self.xor2(self.xor2(A[31], B[31]), M[31]), c)
        return out
    def add_const(self, X, C):
        C &= MASK
        if C == 0: return list(X)
        if C == 0x80000000: return X[:31] + [X[31] ^ 1]
        tz = (C & -C).bit_length() - 1
        out = list(X[:tz]) + [X[tz] ^ 1] + [0]*(31 - tz)
        c = X[tz]
        for i in range(tz + 1, 31):
            if (C >> i) & 1: out[i], c = self.xor2(X[i], c) ^ 1, self.or2(X[i], c)
            else:            out[i], c = self.xor2(X[i], c), self.and2(X[i], c)
        out[31] = self.xor2(X[31], c) ^ ((C >> 31) & 1)
        return out
    def xorc_ror(self, X, C, rot):
        return [X[(i + rot) & 31] ^ ((C >> ((i + rot) & 31)) & 1) for i in range(32)]
    def xor_ror(self, D, A, rot):
        return [self.xor2(D[(i + rot) & 31], A[(i + rot) & 31]) for i in range(32)]
    def eval_k32(self, planes, out_wires):
        vals = [0] * (self.n_in + 1 + len(self.gates))
        vals[0] = 0
        for i, p in enumerate(planes): vals[i + 1] = p
        all1 = 0xFFFFFFFF
        for idx, (op, w1, w2) in enumerate(self.gates, start=self.n_in + 1):
            a = vals[w1 >> 1] ^ (all1 if (w1 & 1) else 0)
            b = vals[w2 >> 1] ^ (all1 if (w2 & 1) else 0)
            vals[idx] = (a & b) if op == "AND" else (a ^ b)
        return [vals[w >> 1] ^ (all1 if (w & 1) else 0) for w in out_wires]


def build_dag():
    b0 = [B0_CTR] + [0]*15
    cv1 = ref_compress(IV, b0, 0, 64, 1, ROUNDS)[:8]
    assert cv1 == EXP_CV1
    v0 = list(cv1) + list(IV[:4]) + [0, 0, 64, 10]
    def gs(a, b, c, d, mx, my):
        v0[a]=(v0[a]+v0[b]+mx)&MASK; v0[d]=ror32(v0[d]^v0[a],16); v0[c]=(v0[c]+v0[d])&MASK; v0[b]=ror32(v0[b]^v0[c],12)
        v0[a]=(v0[a]+v0[b]+my)&MASK; v0[d]=ror32(v0[d]^v0[a], 8); v0[c]=(v0[c]+v0[d])&MASK; v0[b]=ror32(v0[b]^v0[c], 7)
    for col, (a,b,c,d) in enumerate([(0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15)]):
        gs(a, b, c, d, M_FIXED[2*col], M_FIXED[2*col+1])
    dag = OptDAG(256)
    m = [[(w*32 + b + 1) << 1 for b in range(32)] for w in range(8)]
    v = [None]*16
    for a, b, c, d, mx, my in [(0,5,10,15,8,9),(1,6,11,12,10,11),(2,7,8,13,12,13),(3,4,9,14,14,15)]:
        v[a] = dag.add_const(m[mx-8], (v0[a]+v0[b])&MASK)
        v[d] = dag.xorc_ror(v[a], v0[d], 16)
        v[c] = dag.add_const(v[d], v0[c])
        v[b] = dag.xorc_ror(v[c], v0[b], 12)
        v[a] = dag.add3_v(v[a], v[b], m[my-8])
        v[d] = dag.xor_ror(v[d], v[a], 8)
        v[c] = dag.add2(v[c], v[d])
        v[b] = dag.xor_ror(v[b], v[c], 7)
    perm = list(range(16))
    G_IDX = [(0,4,8,12,0,1),(1,5,9,13,2,3),(2,6,10,14,4,5),(3,7,11,15,6,7),
             (0,5,10,15,8,9),(1,6,11,12,10,11),(2,7,8,13,12,13),(3,4,9,14,14,15)]
    for _ in range(1, ROUNDS):
        perm = [perm[i] for i in PERMUTATION]
        for a, b, c, d, ix, iy in G_IDX:
            for mi, r1, r2 in ((perm[ix], 16, 12), (perm[iy], 8, 7)):
                v[a] = dag.add3_c(v[a], v[b], M_FIXED[mi]) if mi < 8 else dag.add3_v(v[a], v[b], m[mi-8])
                v[d] = dag.xor_ror(v[d], v[a], r1)
                v[c] = dag.add2(v[c], v[d])
                v[b] = dag.xor_ror(v[b], v[c], r2)
    out_w = [dag.xor2(v[w][b], v[w+8][b]) for w in range(8) for b in range(32)]
    return dag, out_w


def main():
    dag, out_w = build_dag()
    assert len(dag.gates) == EXP_G_STEP, f"gate count {len(dag.gates)} != {EXP_G_STEP}"
    b0_bytes = struct.pack("<16I", B0_CTR, *([0]*15))
    mf_bytes = struct.pack("<8I", *M_FIXED)

    # 256 deterministic 32-byte inputs (8 batches of K=32) vs literal verifier/blake3.py
    checked = 0
    for batch in range(8):
        xs = [hashlib.sha256(f"b3r{ROUNDS}-{batch}-{lane}".encode()).digest() for lane in range(32)]
        planes = [0]*256
        exp_p = [0]*256
        for lane, x in enumerate(xs):
            xw = struct.unpack("<8I", x)
            hw = struct.unpack("<8I", ref_blake3(b0_bytes + mf_bytes + x, rounds=ROUNDS))
            for w in range(8):
                for b in range(32):
                    if (xw[w] >> b) & 1: planes[w*32+b] |= 1 << lane
                    if (hw[w] >> b) & 1: exp_p[w*32+b] |= 1 << lane
        got_p = dag.eval_k32(planes, out_w)
        assert got_p == exp_p
        checked += 32

    # 64/64 exhaustive 6-bit bitsliced < T_DP vs scalar check
    dp_ok = 0
    for t in range(64):
        lt = (0 if (t & 1) else 1) if (T_DP & 1) else 0
        for b in range(1, 6):
            inv = 0 if ((t >> b) & 1) else 1
            lt = (inv | lt) if ((T_DP >> b) & 1) else (inv & lt)
        assert lt == int(t < T_DP)
        dp_ok += 1

    # Emit 4 verified 10-bit masked 128-byte 2-block BLAKE3-r collision pairs
    seen = {}
    pairs = []
    idx = 0
    while len(pairs) < 4:
        x = hashlib.sha256(f"pair-b3r{ROUNDS}-{idx}".encode()).digest()
        msg = b0_bytes + mf_bytes + x
        dig = ref_blake3(msg, rounds=ROUNDS)
        key = int.from_bytes(dig[-2:], "big") & 0x3FF
        if key in seen and seen[key] != msg:
            pairs.append({"a_hex": seen[key].hex(), "b_hex": msg.hex()})
            del seen[key]
        else:
            seen[key] = msg
        idx += 1

    print(json.dumps({
        "schema_version": 1,
        "observations": {
            "rounds": ROUNDS,
            "g_step_verified": len(dag.gates),
            "cv1_exact": 1,
            "k32_vectors_verified": checked,
            "dp_cmp6_verified": dp_ok,
            "pairs_emitted": len(pairs),
        },
        "pairs": pairs,
    }))


if __name__ == "__main__":
    main()
