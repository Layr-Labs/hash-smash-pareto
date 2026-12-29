import hashlib, json, struct, sys, math
M = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P[:40])
R = lambda x, n: (x >> n | x << 32 - n) & M
s0 = lambda x: R(x, 7) ^ R(x, 18) ^ x >> 3
s1 = lambda x: R(x, 17) ^ R(x, 19) ^ x >> 10
S0 = lambda x: R(x, 2) ^ R(x, 13) ^ R(x, 22)
S1 = lambda x: R(x, 6) ^ R(x, 11) ^ R(x, 25)
CH = lambda e, f, g: e & f ^ ~e & g & M
MJ = lambda a, b, c: a & b ^ a & c ^ b & c
def rnd(s, w, k):
    a, b, c, d, e, f, g, h = s; t = (h + S1(e) + CH(e, f, g) + k + w) & M
    return ((t + S0(a) + MJ(a, b, c)) & M, a, b, c, (d + t) & M, e, f, g)
def b0cv(c0, c1, c2, c3, q):
    w = [0] * 40; w[11] = c0 ^ q[0]; w[12] = c1 ^ q[1]; w[13] = c2 ^ q[2]; w[14] = c3 ^ q[3]
    w[5] = -w[14] & M; w[4] = (-w[13] - s0(w[5])) & M; w[3] = (-w[12] - s0(w[4])) & M
    w[2] = (-w[11] - s0(w[3])) & M; w[1] = -s0(w[2]) & M; w[0] = (-s1(w[14]) - s0(w[1])) & M
    for t in range(16, 40): w[t] = (s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M
    s = IV
    for r in range(40): s = rnd(s, w[r], K[r])
    return tuple((IV[i] + s[i]) & M for i in range(8))
def run(sb, n=40000, nb=3):
    u = struct.unpack("<8I", hashlib.sha256(sb + b"H2-ONLINE").digest()); q = struct.unpack_from("<4I", hashlib.sha256(sb + b"H2-COIN").digest(), 0)
    z = struct.unpack("<24I", hashlib.shake_128(sb + b"H2-CORE").digest(96))
    s4 = z[:8]; A0, B0 = z[8], z[9]; w4r, w5r = z[10], z[11]; wc = list(z[12:22])
    ci = (u[0] | u[1] << 32) & ((1 << 45) - 1); c2 = u[2]; c1h = u[3] & 0x7FFFF
    nc = 1 << nb; cnt = {}; m1 = [[0] * nc for _ in range(3)]; ob = [0] * 192
    for i in range(n):
        j = (ci + i) & ((1 << 45) - 1)
        v = list(b0cv(j & M, (j >> 32) & 0x1FFF | c1h << 13, c2, 0x80000000 | u[4] & 0x1FFF, q))
        for x in range(6):
            for y in range(32): ob[x * 32 + y] += v[2 + x] >> y & 1
        v[0] = A0; v[1] = B0
        T21 = (S0(s4[3]) + MJ(s4[3], A0, B0)) & M; e2 = (s4[2] - T21 + v[2]) & M; w5p = (w5r + s4[6] - e2) & M
        T20 = (S0(A0) + MJ(A0, B0, v[2])) & M; e1 = (s4[3] - T20 + v[3]) & M
        w4p = (w4r + s4[7] + CH(s4[4], s4[5], s4[6]) - e1 - CH(s4[4], s4[5], e2)) & M
        st = tuple(v); r0, r1, r2, r3 = s4[3], s4[2], s4[1], s4[0]; bw = []
        for rr in range(4):
            t1 = (r0 - S0(st[0]) - MJ(st[0], st[1], st[2])) & M
            wr = (t1 - st[7] - S1(st[4]) - CH(st[4], st[5], st[6]) - K[rr]) & M
            st = rnd(st, wr, K[rr]); bw.append(wr); r0, r1, r2 = r1, r2, r3
        W = bw + [w4p, w5p] + wc + [0] * 10
        for t in range(16, 26): W[t] = (s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M
        a, b, c = w4p & (nc - 1), W[16] & (nc - 1), W[25] & (nc - 1)
        k = (a * nc + b) * nc + c; cnt[k] = cnt.get(k, 0) + 1; m1[0][a] += 1; m1[1][b] += 1; m1[2][c] += 1
    cells = nc ** 3; e_u = n / cells
    chi_u = sum((cnt.get(k, 0) - e_u) ** 2 / e_u for k in range(cells)); chi_i = 0.0; mx = 0.0
    for k in range(cells):
        a, b, c = k // (nc * nc), k // nc % nc, k % nc; e = m1[0][a] * m1[1][b] * m1[2][c] / n ** 2
        if e > 0: chi_i += (cnt.get(k, 0) - e) ** 2 / e; mx = max(mx, abs(cnt.get(k, 0) - e) / math.sqrt(e))
    dfu = cells - 1; dfi = cells - 1 - 3 * (nc - 1)
    zu = (chi_u - dfu) / math.sqrt(2 * dfu); zi = (chi_i - dfi) / math.sqrt(2 * dfi)
    mg = max(abs(m1[x][y] / n - 1 / nc) * math.sqrt(n * nc) for x in range(3) for y in range(nc))
    det = 4 * math.sqrt(2 * dfi) / n; bz = max(abs(o - n / 2) for o in ob) / math.sqrt(n / 4)
    return {"h2_draws": n, "h2_cells": cells, "h2_chi2_joint_unif": round(chi_u, 3), "h2_z_unif": round(zu, 3), "h2_chi2_indep": round(chi_i, 3), "h2_z_indep": round(zi, 3), "h2_max_cell_z": round(mx, 3), "h2_max_marg_z": round(mg, 3), "h2_chi2div_det": round(det, 5), "h2_tv_det": round(0.5 * math.sqrt(det), 4), "h1_cv1_bit_maxz": round(bz, 3), "h2_ok": int(abs(zu) < 4 and abs(zi) < 4 and mx < 5.2 and mg < 4.5 and bz < 4.8), "complete": 1}
def main():
    trs = json.loads(sys.stdin.read()).get("trials", []); o = run(bytes.fromhex(str(trs[0]["seed"]))) if trs else {}
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": [{"trial": int(t.get("trial", 0)), "message_a_hex": None, "message_b_hex": None, "observations": o if int(t.get("trial", 0)) == 0 else {"complete": 1}} for t in trs]}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
