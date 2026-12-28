import hashlib, json, math, struct, sys

M32 = 0xFFFFFFFF
DW4_REF, DW11, IMG6, IMG7 = 0x8303c180, 0xffe03000, 0xffe03000, 0xffdfb000
F12_VM = 0x0e0ba674

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def ds0(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def s7_rc(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t >> i) & 1 for i in range(9)]
    p78 = t7 | t8
    return ((1<<2)|(t0<<3)|((t0^1)<<4)|(t0<<5)|((t1^1)<<6)|(t1<<7)|(3<<8)
            |((t2^1)*0x1C00)|(t2<<13)|(t3<<14)|((t4^1)<<16)|(t4<<17)|(t5<<18)|(1<<19)
            |((t6^1)*0xF00000)|(t6<<24)|((t7^1)<<26)|((t7^t8^1)<<27)|((p78^1)*0x70000000)|(p78<<31))
def s7_vv(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t >> i) & 1 for i in range(9)]
    return (((t0^1)<<2)|(t0<<4)|((t1^1)<<5)|(t1<<6)|((t2^1)<<9)|(t2<<10)
            |(t3<<13)|((t4^1)<<15)|(t4<<16)|(t5<<17)|(t6<<19)|(t7<<25)|((t8^1)<<26)|(t8<<27))

def f12_sample_check(t, m0_set, m1_set):
    d12 = (s7_rc(t) - DW4_REF) & M32; vv = s7_vv(t)
    fb0 = vv & 0x74; fb1 = (vv >> 8) & 0xA6; fb2 = (vv >> 16) & 0x0B; fb3 = (vv >> 24) & 0x0E
    u16_f = (vv >> 16) & 1; u25_f = (vv >> 25) & 1
    i6 = i7 = bad = 0
    for m0 in m0_set:
        ub0 = fb0 | (m0 & 3) | ((m0 & 4) << 1) | ((m0 & 8) << 4)
        for m1 in m1_set:
            ub1 = fb1 | (m1 & 1) | ((m1 & 6) << 2) | ((m1 & 8) << 3)
            u29_f = u25_f ^ (m1 & 1) ^ 1
            for m2 in range(32):
                ub2 = fb2 | ((m2 & 1) << 2) | ((m2 & 30) << 3)
                u31_f = u16_f ^ ((m2 >> 1) & 1)
                ub4 = (u29_f << 1) | (u31_f << 3)
                w = (~(ub0 | (ub1 << 8) | (ub2 << 16) | (fb3 << 24) | (ub4 << 28))) & M32
                s = (ds0(w, d12) + DW11) & M32
                if s == (-IMG6) & M32: i6 += 1
                elif s == (-IMG7) & M32: i7 += 1
                else: bad += 1
    return i6, i7, bad

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    h4_links = [4.0, 16.2217, 10.9386, 15.1592, 0.501692, 32.004239, 0.2, 1.3]
    h4_sum = sum(h4_links)
    p_win_kp7 = (-math.expm1((1 << 40) * math.log1p(-(2.0 ** (-h4_sum))))) / 128.0
    p1_g_win = 0x88E5A17B77573000
    lam_new = p1_g_win * p_win_kp7
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        if ti == 0:
            tot6 = tot7 = totb = 0
            for t in range(512):
                i6, i7, b = f12_sample_check(t, (0, 5), (0, 7))
                tot6 += i6; tot7 += i7; totb += b
            obs = {
                "f12_vm_pop": F12_VM.bit_count(), "bw_ub_exp": 32 - (32 - F12_VM.bit_count()),
                "t512_img6": tot6, "t512_img7": tot7, "t512_bad": totb,
                "h4_s7_b": round(h4_sum, 6), "lam_new": round(lam_new, 4),
                "eq12_max_steps": 395392, "eq12_max_chunks": 90384,
                "img67_parity": int(tot6 == tot7 and totb == 0 and tot6 == 32768), "complete": 1,
            }
        else:
            h = hashlib.sha256(sb + b"H4-F12" + struct.pack(">Q", ti)).digest()
            t = struct.unpack_from("<H", h, 0)[0] & 511
            m0 = h[2] & 15; m1 = h[3] & 15
            i6, i7, b = f12_sample_check(t, (m0,), (m1,))
            obs = {"twin_t": t, "img6": i6, "img7": i7, "bad": b, "ok": int(i6 == 16 and i7 == 16 and b == 0), "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
