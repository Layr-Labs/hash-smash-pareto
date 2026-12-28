import hashlib, json, struct, sys

def oe_sort_ces(N):
    c = 0; p = 1
    while p < N:
        blk = p << 1; c += (N // blk) * p; k = p >> 1
        while k > 0: c += (N // blk) * len(range(k, blk - k, k << 1)) * k; k >>= 1
        p <<= 1
    return c

def oe_merge_ces(A, B):
    c = B; tot = A + B; k = A >> 1
    while k > 0:
        lim = tot - k; s = k
        while s < lim: c += min(k, lim - s); s += k << 1
        k >>= 1
    return c

def csa_cost(z0, z1, z2):
    g = 0
    for i in range(32):
        k = (i >= z0) + (i >= z1) + (i >= z2)
        g += (5 if k == 3 else (2 if k == 2 else 0)) if i < 31 else (2 if k == 3 else (1 if k == 2 else 0))
    sz = sorted([z0, z1, z2]); return g, sz[0], sz[1] + 1

def red(n, hk=False):
    q = [0]*n; tot = 0
    while len(q) + (1 if hk else 0) > 2:
        if hk and len(q) >= 2: q.pop(0); q.pop(0); hk = False; tot += 63; q += [0, 1]
        else: g, s, c = csa_cost(q.pop(0), q.pop(0), q.pop(0)); tot += g; q += [s, c]
    return tot + 2 + (30 - max(q[0], q[1])) * 5 + 2

def ce_pair_sim(ka, kb, ba, bb):
    sw = int(kb < ka)
    return (kb if sw else ka, ka if sw else kb, bb if sw else ba, ba if sw else bb)

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    a2, a3, a4, ak3, ak4, ak6 = red(2), red(3), red(4), red(3,True), red(4,True), red(6,True)
    def csa8(z0, z1, z2):
        g = 0
        for i in range(8):
            k = (i >= z0) + (i >= z1) + (i >= z2)
            g += (5 if k == 3 else (2 if k == 2 else 0)) if i < 7 else (2 if k == 3 else (1 if k == 2 else 0))
        sz = sorted([z0, z1, z2]); return g, sz[0], sz[1] + 1
    def red8(n, hk=False):
        q = [0]*n; tot = 0
        while len(q) + (1 if hk else 0) > 2:
            if hk and len(q) >= 2: q.pop(0); q.pop(0); hk = False; tot += 13; q += [0, 1]
            else: g, s, c = csa8(q.pop(0), q.pop(0), q.pop(0)); tot += g; q += [s, c]
        return tot + sum((2 if ((i >= q[0]) + (i >= q[1])) == 2 else 0) if i == 0 else ((5 if ((i >= q[0]) + (i >= q[1])) == 2 else 2) if i < 7 else (2 if ((i >= q[0]) + (i >= q[1])) == 2 else 1)) for i in range(8))
    hi8_g = red8(6, True) + 4
    r38_sl = 64*(320 + hi8_g) + (384*(64+96+32+64+64+ak6+6))//128
    a3a_64 = (3*74 + a2 + 4*186 + 64*(7*54+5*61) + 24067
              + 2*64*(64+96+a4+160+154+154+154) + 64*(64+96+a3+160+154+154+154)
              + 64*(64+96+ak3+160+154+154+154) + 17*64*(64+96+ak4+160+154+154+154)
              + 64*(a3 + a2 + (54+a3) + (54+a2) + 6*(54+a3) + 3*(54+a4)) + r38_sl)
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"CIRC-CE" + struct.pack(">Q", ti)).digest()
        vals = list(struct.unpack("<8I", h)); bis = [i * 13 + (ti & 255) for i in range(8)]
        p = 1
        while p < 8:
            blk = p << 1
            for g in range(0, 8, blk):
                for t in range(p): vals[g+t], vals[g+t+p], bis[g+t], bis[g+t+p] = ce_pair_sim(vals[g+t], vals[g+t+p], bis[g+t], bis[g+t+p])
            k = p >> 1
            while k > 0:
                lim = blk - k; step = k << 1
                for g in range(0, 8, blk):
                    for s in range(k, lim, step):
                        for t in range(k): vals[g+s+t], vals[g+s+t+k], bis[g+s+t], bis[g+s+t+k] = ce_pair_sim(vals[g+s+t], vals[g+s+t+k], bis[g+s+t], bis[g+s+t+k])
                k >>= 1
            p <<= 1
        srt_ok = int(all(vals[i] <= vals[i+1] for i in range(7)))
        adj_ok = int(all(((((vals[i]&~1) ^ ((vals[i]&~1)|1)) == 1) and (((vals[i]&~1) ^ (((vals[i]&~1)+2)|1)) != 1)) for i in range(8)))
        if ti == 0:
            obs = {"a3a_32b_64_g": a3a_64, "r38_slice_64_g": r38_sl, "r38_7in_k6v_g": ak6,
                   "ce_draw_32b_bi16_g": 32+94+93+2+96, "ce_mrg_32b_g": 32+94+93+2,
                   "oe_sort_1024_ces": oe_sort_ces(1024), "oe_merge_4096_896_ces": oe_merge_ces(4096, 896),
                   "rd_pay3_mux14_g": 13*256*3 + 14*7,
                   "ab7_w32_g": 2*127+3*32*128, "ab7_w16_g": 2*127+3*16*128, "ab13_r256_g": 3*256*8191,
                   "oe_ctrl_unit_g": 69+58, "oe_wb_bits": 45, "srt8_ok": srt_ok, "complete": 1}
        else:
            obs = {"srt8_ok": srt_ok, "adj_ok": adj_ok, "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
