# -*- coding: utf-8 -*-
"""Deterministic verifier for R9k_v20 adv=8 (256 B) Gray-ordered W[16] GF(2) cube hoisting."""
import hashlib, json, sys

MASK = 0xFFFFFFFF
ror = lambda x, n: ((x >> n) | ((x << (32 - n)) & MASK)) & MASK
s0 = lambda x: (ror(x, 7) ^ ror(x, 18) ^ (x >> 3)) & MASK
s1 = lambda x: (ror(x, 17) ^ ror(x, 19) ^ (x >> 10)) & MASK
S0 = lambda x: (ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)) & MASK
S1 = lambda x: (ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)) & MASK
ch = lambda e, f, g: (g ^ (e & (f ^ g))) & MASK
maj = lambda a, b, c: (b ^ ((a ^ b) & (c ^ b))) & MASK

B7_RW16 = 0xFD0C39AD
DW16 = 0xEEFFE000
DW15_M6 = 0x09FE0000
DW11_TW0 = 0x0C03B9A8
DW13 = 0x20C810A2
K16, K15, K14, K13 = 0xE49B69C1, 0xC19BF174, 0x9BDC06A7, 0x80DEB1FE
K6_W16 = (0x10, 0x40, 0x80, 0x100, 0x200, 0x400)

CUBE = []
for _i in range(64):
    _g = _i ^ (_i >> 1)
    _w = B7_RW16
    for _b, _m in enumerate(K6_W16):
        if (_g >> _b) & 1:
            _w ^= _m
    CUBE.append(_w)

def step_bwd(a1, a0, b0, c0, e1, e0, f0, g0, kw):
    t1 = (a1 - (S0(a0) + maj(a0, b0, c0))) & MASK
    return (e1 - t1) & MASK, (t1 - S1(e0) - ch(e0, f0, g0) - kw) & MASK

def run_trial(seed_hex):
    h = hashlib.sha256(seed_hex.encode("ascii")).digest()
    st = [int.from_bytes(h[:8], "big")]
    def rng():
        st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = st[0]
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        return (z ^ (z >> 31)) & MASK

    t0, t1 = (-DW15_M6) & MASK, (-DW11_TW0) & MASK
    cube_ok = int(
        len(set(CUBE)) == 64
        and all(((s0((w + DW16) & MASK) - s0(w)) & MASK) == t0 for w in CUBE)
        and all(((s1((w + DW16) & MASK) - s1(w)) & MASK) == t1 for w in CUBE)
        and all(bin(CUBE[i] ^ CUBE[i - 1]).count("1") == 1 for i in range(1, 64))
    )

    a16, al15, ar15, al14, ar14 = rng(), rng(), rng(), rng(), rng()
    d17, d17p, el16, er16 = rng(), rng(), rng(), rng()
    el15, er15, el14, er14, h17, h17p = rng(), rng(), rng(), rng(), rng(), rng()

    hd16, hh16b = step_bwd(a16, al15, al14, d17, el16, el15, el14, h17, K16)
    hd16p, hh16pb = step_bwd(a16, ar15, ar14, d17p, er16, er15, er14, h17p, K16)
    hT15 = (al15 - (S0(al14) + maj(al14, d17, hd16))) & MASK
    hT15p = (ar15 - (S0(ar14) + maj(ar14, d17p, hd16p))) & MASK
    hA12, hA12p = (el15 - hT15) & MASK, (er15 - hT15p) & MASK
    hT14 = (al14 - (S0(d17) + maj(d17, hd16, hA12))) & MASK
    hT14p = (ar14 - (S0(d17p) + maj(d17p, hd16p, hA12p))) & MASK
    hA11, hA11p = (el14 - hT14) & MASK, (er14 - hT14p) & MASK
    hT13 = (d17 - (S0(hd16) + maj(hd16, hA12, hA11))) & MASK
    hT13p = (d17p - (S0(hd16p) + maj(hd16p, hA12p, hA11p))) & MASK
    hA10, hA10p = (h17 - hT13) & MASK, (h17p - hT13p) & MASK
    hT12 = (hd16 - (S0(hA12) + maj(hA12, hA11, hA10))) & MASK
    hT12p = (hd16p - (S0(hA12p) + maj(hA12p, hA11p, hA10p))) & MASK
    hC15b, hC15pb = (hT15 - S1(el14) - K15) & MASK, (hT15p - S1(er14) - K15) & MASK
    hC13T, hC13pT = (hT13 - K13) & MASK, (hT13p - K13) & MASK
    hdT13 = (hT13p - hT13 - DW13) & MASK

    bad = 0
    for w16 in CUBE:
        d16, h16 = step_bwd(a16, al15, al14, d17, el16, el15, el14, h17, (K16 + w16) & MASK)
        d16p, h16p = step_bwd(a16, ar15, ar14, d17p, er16, er15, er14, h17p, (K16 + ((w16 + DW16) & MASK)) & MASK)
        T15 = (al15 - (S0(al14) + maj(al14, d17, d16))) & MASK
        T15p = (ar15 - (S0(ar14) + maj(ar14, d17p, d16p))) & MASK
        A12, A12p = (el15 - T15) & MASK, (er15 - T15p) & MASK
        T14 = (al14 - (S0(d17) + maj(d17, d16, A12))) & MASK
        T14p = (ar14 - (S0(d17p) + maj(d17p, d16p, A12p))) & MASK
        A11, A11p = (el14 - T14) & MASK, (er14 - T14p) & MASK
        T13 = (d17 - (S0(d16) + maj(d16, A12, A11))) & MASK
        T13p = (d17p - (S0(d16p) + maj(d16p, A12p, A11p))) & MASK
        A10, A10p = (h17 - T13) & MASK, (h17p - T13p) & MASK
        T12 = (d16 - (S0(A12) + maj(A12, A11, A10))) & MASK
        T12p = (d16p - (S0(A12p) + maj(A12p, A11p, A10p))) & MASK
        A9, A9p = (h16 - T12) & MASK, (h16p - T12p) & MASK
        ref_dc = ((T13p - S1(h16p)) - (T13 - S1(h16)) - DW13 + (S0(A9p) - A10p) - (S0(A9) - A10)) & MASK
        e13, e13p = (hh16b - w16) & MASK, (hh16pb - ((w16 + DW16) & MASK)) & MASK
        s1e, s1ep = S1(e13), S1(e13p)
        a9, a9p = (e13 - hT12) & MASK, (e13p - hT12p) & MASK
        got_dc = ((hdT13 - (s1ep - s1e)) + (S0(a9p) - hA10p) - (S0(a9) - hA10)) & MASK
        if (d16 != hd16 or d16p != hd16p or h16 != e13 or h16p != e13p
                or A12 != hA12 or A11 != hA11 or A10 != hA10 or A9 != a9 or A9p != a9p
                or ((T15 - S1(el14) - ch(el14, h17, h16) - K15) & MASK) != ((hC15b - ch(el14, h17, e13)) & MASK)
                or ((T15p - S1(er14) - ch(er14, h17p, h16p) - K15) & MASK) != ((hC15pb - ch(er14, h17p, e13p)) & MASK)
                or ((T13 - S1(h16) - K13) & MASK) != ((hC13T - s1e) & MASK)
                or ((T13p - S1(h16p) - K13) & MASK) != ((hC13pT - s1ep) & MASK)
                or ref_dc != got_dc):
            bad += 1
    return {"cube_64_ok": cube_ok, "hoist_bad": bad, "hoist_ok": int(bad == 0)}

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        sb = str(tr["seed"])
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": run_trial(sb)})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
