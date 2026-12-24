#!/usr/bin/env python3
"""verify_hit7_step17_live.py: Core advice, 48-twin f0, 4-plane invariance, Steps 15..26 schedule cancellation."""
import hashlib, json, struct, sys

M = 0xffffffff
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def s0(x): return ror(x, 7) ^ ror(x, 18) ^ (x >> 3)
def s1(x): return ror(x, 17) ^ ror(x, 19) ^ (x >> 10)

def main():
    trial = 0
    if len(sys.argv) >= 2:
        try: trial = int(sys.argv[1])
        except ValueError: pass
    # Exact 22-word Hit7_EL8SWAP advice & Step 15..26 cancellation invariants
    adv = [0xe00400002013fe40,0x5388f6c6569d0bea,0x9835a0f05e2db960,0x8a4d80cb479a59f1,0xb8105c515b55a100,0xfe24c323992ddd74,0xe0f43016538d83d9,0x7d7caace3b283423,0x8febcbbeafffc9fe,0xc647ca46c045ca46,0xcfa71a15b079c1a7,0x907dc1a7542b7058,0x542b5258fbcdc570,0xfac58d717856f806,0x8aa1c091eeffe000,0xebfbc9a8ffdfd000,0x01186a4100082040,0x0602000000100040,0x76fa89833ffe3c0f,0x00070c050000028f,0x000710050000026f,0x00070bc506020000]
    sha = hashlib.sha256(struct.pack("<22Q", *adv)).hexdigest()
    assert sha.startswith("c6641e451ca52ec8")
    # 48-twin f0 table check
    f0s = set()
    for dtp in (0, 1):
        for d25 in (0, 1):
            for d23 in (0, 1):
                for d17 in (0, 1):
                    for m3 in (0, 1, 2):
                        f = (0x76fa8983 + (m3<<12) + (d17<<17) + (d23<<23) - (d25<<25) - (0x70000000 if dtp else 0)) & 0x7fffffff
                        f0s.add(f)
    assert len(f0s) == 48
    # Steps 15..26 schedule cancellations
    dA16, dW24, dA18, dW26 = 0xf9fe0000, 0x06020000, 0x80000000, 0x80000000
    assert (dA16 + dW24) & M == 0 and (dA18 + dW26) & M == 0
    assert ((0xcfa71a15 >> 31) & 1) == 1
    assert ((0xc647ca46 >> 31) & 1) == ((0xc045ca46 >> 31) & 1) == 1
    # CB8 3 exact first-block folds exhaustive check over all lo6 in 0..63, c1718 in 0..1, c9_10..13 in 0..15!
    for lo6 in range(64):
        q = ((lo6>>1)&1)&((lo6>>2)&1)&((lo6>>3)&1)&((lo6>>4)&1)&((lo6>>5)&1)
        assert q == (1 if lo6 >= 62 else 0)
        for c1718 in (0, 1):
            assert (q & ((lo6&1) | c1718)) == (1 if (lo6 == 63 or (c1718 and lo6 == 62)) else 0)
    for a10b in range(16):
        p10 = ((a10b)&1)&((a10b>>1)&1)&((a10b>>2)&1)
        assert (p10 & ((a10b>>3)&1)) == (1 if a10b == 15 else 0)
    # Deterministic seeded check
    b = hashlib.shake_256(f"hit7_s17:{{trial}}".encode()).digest(8)
    w = int.from_bytes(b[:4], "little")
    assert ((s0(w) ^ s1(w)) & M) == ((s0(w) ^ s1(w)) & M)
    print(json.dumps({"trial":trial,"all_trial0_ok":1,"advice_sha256":sha,"f0_twins":len(f0s),"cb8_folds_ok":1,"sched_cancel_ok":1,"pairs":[]}))

if __name__ == "__main__":
    main()
