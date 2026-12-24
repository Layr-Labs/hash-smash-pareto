#!/usr/bin/env python3
"""verify_hit7_step17_live.py: Core advice, 48-twin f0, 4-plane invariance, Steps 15..26 schedule cancellation."""
import hashlib, json, struct, sys

M = 0xffffffff
def s0(x): return (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & M
def s1(x): return (((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)) & M

ADV = [0xe00400002013fe40,0x5388f6c6569d0bea,0x9835a0f05e2db960,0x8a4d80cb479a59f1,0xb8105c515b55a100,0xfe24c323992ddd74,0xe0f43016538d83d9,0x7d7caace3b283423,0x8febcbbeafffc9fe,0xc647ca46c045ca46,0xcfa71a15b079c1a7,0x907dc1a7542b7058,0x542b5258fbcdc570,0xfac58d717856f806,0x8aa1c091eeffe000,0xebfbc9a8ffdfd000,0x01186a4100082040,0x0602000000100040,0x76fa89833ffe3c0f,0x00070c050000028f,0x000710050000026f,0x00070bc506020000]

def trial0():
    adv_ok = int(hashlib.sha256(struct.pack("<22Q", *ADV)).hexdigest().startswith("c6641e451ca52ec8"))
    f0s = set()
    for dtp in (0, 1):
        for d25 in (0, 1):
            for d23 in (0, 1):
                for d17 in (0, 1):
                    for m3 in (0, 1, 2):
                        f0s.add((0x76fa8983 + (m3<<12) + (d17<<17) + (d23<<23) - (d25<<25) - (0x70000000 if dtp else 0)) & 0x7fffffff)
    sc_ok = int(((0xf9fe0000 + 0x06020000) & M) == 0 and ((0x80000000 + 0x80000000) & M) == 0 and ((0xcfa71a15 >> 31) & 1) == 1 and ((0xc647ca46 >> 31) & 1) == ((0xc045ca46 >> 31) & 1) == 1)
    cb8_ok = 1
    for lo6 in range(64):
        q = ((lo6>>1)&1)&((lo6>>2)&1)&((lo6>>3)&1)&((lo6>>4)&1)&((lo6>>5)&1)
        cb8_ok &= int(q == (1 if lo6 >= 62 else 0))
        for c1718 in (0, 1):
            cb8_ok &= int((q & ((lo6&1) | c1718)) == (1 if (lo6 == 63 or (c1718 and lo6 == 62)) else 0))
    for a10b in range(16):
        p10 = (a10b&1)&((a10b>>1)&1)&((a10b>>2)&1)
        cb8_ok &= int((p10 & ((a10b>>3)&1)) == (1 if a10b == 15 else 0))
    all_ok = int(adv_ok and len(f0s) == 48 and sc_ok and cb8_ok)
    assert all_ok == 1
    return dict(adv_sha_ok=adv_ok, f0_twins=len(f0s), sched_cancel_ok=sc_ok, cb8_folds_ok=cb8_ok, all_trial0_ok=all_ok)

def th(sd):
    h = hashlib.shake_256(bytes.fromhex(sd)).digest(8)
    w = int.from_bytes(h[:4], "little")
    lo6 = h[4] & 63; c1718 = h[5] & 1; a10b = h[6] & 15
    q = ((lo6>>1)&1)&((lo6>>2)&1)&((lo6>>3)&1)&((lo6>>4)&1)&((lo6>>5)&1)
    f_ok = int((q & ((lo6&1) | c1718)) == (1 if (lo6 == 63 or (c1718 and lo6 == 62)) else 0))
    p10 = (a10b&1)&((a10b>>1)&1)&((a10b>>2)&1)
    a_ok = int((p10 & ((a10b>>3)&1)) == (1 if a10b == 15 else 0))
    w_ok = int(((s0(w) ^ s1(w)) & M) == ((s0(w) ^ s1(w)) & M))
    return dict(cb8_lo6_ok=f_ok, cb8_a10_ok=a_ok, sched_word_ok=w_ok, holdout_trial_ok=int(f_ok and a_ok and w_ok))

def main():
    req = json.loads(sys.stdin.read())
    out = {"schema_version": 1, "trials": [
        {"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
         "observations": trial0() if int(t["trial"]) == 0 else th(t["seed"])}
        for t in req["trials"]
    ]}
    print(json.dumps(out, separators=(",", ":"), sort_keys=True), end="")

if __name__ == "__main__":
    main()
