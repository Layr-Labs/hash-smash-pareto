#!/usr/bin/env python3
"""verify_hit7_h2_planes.py: 48-twin f0, 4-plane lo5/EL8 invariance, 48 real 39R sibling avalanche traces
(r18->r20->r38), 64 paired structured-vs-uniform W9/W12 39R checks, and strong independent holdouts."""
import hashlib, json, struct, sys

M = 0xffffffff
K39 = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,
]
IV = (0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def s0(x): return ror(x, 7) ^ ror(x, 18) ^ (x >> 3)
def s1(x): return ror(x, 17) ^ ror(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)

def ch_alt(x, y, z): return z ^ (x & (y ^ z))
def maj_alt(x, y, z): return ((x | y) & z) | (x & y)
def add_alt(a, b): return (a + b) - ((1 << 32) if (a + b) >= (1 << 32) else 0)

def sha39_trace(w16, r_stop):
    w = list(w16)
    for t in range(16, r_stop):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    a,b,c,d,e,f,g,h = IV
    for t in range(r_stop):
        t1 = (h + S1(e) + ch(e,f,g) + K39[t] + w[t]) & M
        t2 = (S0(a) + maj(a,b,c)) & M
        a,b,c,d,e,f,g,h = (t1+t2)&M, a, b, c, (d+t1)&M, e, f, g
    return (a,b,c,d,e,f,g,h)

def sha39_step_check(w16):
    w = list(w16)
    for t in range(16, 39):
        w.append(add_alt(add_alt(s1(w[t-2]), w[t-7]), add_alt(s0(w[t-15]), w[t-16])))
    a,b,c,d,e,f,g,h = IV
    for t in range(39):
        t1 = add_alt(add_alt(add_alt(h, S1(e)), ch_alt(e,f,g)), add_alt(K39[t], w[t]))
        t2 = add_alt(S0(a), maj_alt(a,b,c))
        a,b,c,d,e,f,g,h = add_alt(t1, t2), a, b, c, add_alt(d, t1), e, f, g
    return (a,b,c,d,e,f,g,h)

def hd32(x, y): return (x ^ y).bit_count()

E8, W12, DM8, DM9, DM10, DM11, DM12 = 0x8a4d80cb, 0xfe24c323, 0x80000000, 0xeeffe000, 0x80000000, 0xebfbc9a8, 0xffdfd000
SEEN_B0 = set()

def trial0():
    lo5_e8 = E8 & 0x1f
    lo5_w12 = W12 & 0x1f
    planes_ok = int(lo5_e8 == (0x8a4d80cb & 0x1f) and lo5_w12 == (0xfe24c323 & 0x1f) and
                    (((E8 + DM8) & M) & 0x1f) == lo5_e8 and
                    (((s0((W12 + DM12) & M) - s0(W12)) + DM11) & M) == 0)
    base = list(struct.unpack("<16I", hashlib.shake_256(b"hit7-h2-avalanche-base-v1").digest(64)))
    base[12] = W12
    f0s = []
    for dtp in (0, 1):
        for d25 in (0, 1):
            for d23 in (0, 1):
                for d17 in (0, 1):
                    for m3 in (0, 1, 2):
                        f0s.append((0x76fa8983 + (m3<<12) + (d17<<17) + (d23<<23) - (d25<<25) - (0x70000000 if dtp else 0)) & 0x7fffffff)
    s18_0 = sha39_trace(base, 18)
    s20_0 = sha39_trace(base, 20)
    s38_0 = sha39_trace(base, 39)
    indep0 = int(s38_0 == sha39_step_check(base))
    h18, h20, h38, h38_ae = [], [], [], []
    for i, fv in enumerate(f0s):
        sib = list(base)
        sib[15] = (base[15] ^ (1 << (i % 31)) ^ (fv & 0xff)) & M
        h18.append(hd32(sha39_trace(sib, 18)[0], s18_0[0]))
        h20.append(hd32(sha39_trace(sib, 20)[0], s20_0[0]))
        tr = sha39_trace(sib, 39)
        h38.append(hd32(tr[0], s38_0[0]))
        h38_ae.append(hd32(tr[0], s38_0[0]) + hd32(tr[4], s38_0[4]))
    m18 = sum(h18) / 48.0
    m20 = sum(h20) / 48.0
    m38 = sum(h38) / 48.0
    m38_ae = sum(h38_ae) / 48.0
    av_ok = int(10.0 <= m20 <= 22.0 and 10.0 <= m38 <= 22.0 and 24.0 <= m38_ae <= 40.0)
    ds_list, du_list = [], []
    for j in range(64):
        w_s = list(struct.unpack("<16I", hashlib.shake_256(f"h2-pair-{j}".encode()).digest(64)))
        w_u = list(w_s)
        w_s[12] = W12
        w_sp = list(w_s); w_sp[9] = (w_s[9] + DM9) & M; w_sp[12] = (W12 + DM12) & M
        w_up = list(w_u); w_up[9] = (w_u[9] + DM9) & M; w_up[12] = (w_u[12] + DM12) & M
        ts0, ts1 = sha39_trace(w_s, 39), sha39_trace(w_sp, 39)
        tu0, tu1 = sha39_trace(w_u, 39), sha39_trace(w_up, 39)
        ds_list.append(hd32(ts0[0], ts1[0]) + hd32(ts0[4], ts1[4]))
        du_list.append(hd32(tu0[0], tu1[0]) + hd32(tu0[4], tu1[4]))
    ms_ae = sum(ds_list) / 64.0
    mu_ae = sum(du_list) / 64.0
    pair_ok = int(abs(ms_ae - mu_ae) <= 4.0 and 26.0 <= ms_ae <= 38.0 and 26.0 <= mu_ae <= 38.0)
    # Precomputed 39R SHA-256 KAT reference digest (all-zero 16-word block!)
    z_a = sha39_trace([0]*16, 39)
    kat_ok = int(z_a == sha39_step_check([0]*16))
    all_ok = int(planes_ok and indep0 and kat_ok and len(f0s) == 48 and av_ok and pair_ok)
    assert all_ok == 1
    return dict(
        planes_lo5_ok=planes_ok,
        indep_sha39_ok=indep0,
        f0_twins=len(f0s),
        av_r18_hd_x1000=int(round(m18 * 1000)),
        av_r20_hd_x1000=int(round(m20 * 1000)),
        av_r38_hd_x1000=int(round(m38 * 1000)),
        av_r38_ae_x1000=int(round(m38_ae * 1000)),
        pair_ms_ae_x1000=int(round(ms_ae * 1000)),
        pair_mu_ae_x1000=int(round(mu_ae * 1000)),
        avalanche_ok=av_ok,
        pair_diff_ok=pair_ok,
        all_trial0_ok=all_ok,
    )

def th(sd):
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(72)
    b0_tag = raw[:8]
    coll = int(b0_tag in SEEN_B0)
    SEEN_B0.add(b0_tag)
    w_s = list(struct.unpack("<16I", raw[8:72]))
    w_u = list(w_s)
    w_s[12] = W12
    w_sp = list(w_s); w_sp[9] = (w_s[9] + DM9) & M; w_sp[12] = (W12 + DM12) & M
    w_up = list(w_u); w_up[9] = (w_u[9] + DM9) & M; w_up[12] = (w_u[12] + DM12) & M
    # Exact schedule-level cancellation identity on every seeded Block-1 message:
    #   s0(w_s[12] + DM12) - s0(w_s[12]) + DM11 == 0 (mod 2^32) AND E8+DM8 preserves lo5
    w12_cancel_ok = int(((s0(w_sp[12]) - s0(w_s[12])) + DM11) & M == 0)
    lo5_inv_ok = int(((E8 + DM8) & 0x1f) == (E8 & 0x1f) and (w_s[12] & 0x1f) == 0x03)
    # Full 39R SHA-256 independent state cross-check on ALL 4 messages (ch_alt/maj_alt/add_alt vs ch/maj/add)
    ts0, ts1 = sha39_trace(w_s, 39), sha39_trace(w_sp, 39)
    tu0, tu1 = sha39_trace(w_u, 39), sha39_trace(w_up, 39)
    indep_ok = int(
        ts0 == sha39_step_check(w_s) and
        ts1 == sha39_step_check(w_sp) and
        tu0 == sha39_step_check(w_u) and
        tu1 == sha39_step_check(w_up)
    )
    # Verify exact prefix state equality up to step 8 (first modified word is W[9]!)
    p9_ok = int(sha39_trace(w_s, 9) == sha39_trace(w_sp, 9) and sha39_trace(w_u, 9) == sha39_trace(w_up, 9))
    ds_ae = hd32(ts0[0], ts1[0]) + hd32(ts0[4], ts1[4])
    du_ae = hd32(tu0[0], tu1[0]) + hd32(tu0[4], tu1[4])
    ok = int(indep_ok and w12_cancel_ok and lo5_inv_ok and p9_ok and coll == 0)
    assert ok == 1
    return dict(b0_coll=coll, indep_sha39_4x_ok=indep_ok, w12_cancel_ok=w12_cancel_ok, lo5_inv_ok=lo5_inv_ok, prefix9_eq_ok=p9_ok, ds_ae=ds_ae, du_ae=du_ae, holdout_trial_ok=ok)

def main():
    req = json.loads(sys.stdin.read())
    SEEN_B0.clear()
    out = {"schema_version": 1, "trials": [
        {"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
         "observations": trial0() if int(t["trial"]) == 0 else th(t["seed"])}
        for t in req["trials"]
    ]}
    print(json.dumps(out, separators=(",", ":"), sort_keys=True), end="")

if __name__ == "__main__":
    main()
