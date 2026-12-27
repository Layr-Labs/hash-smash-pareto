"""Pure-Python stdlib-only deterministic verification of R41 v6 Boolean circuit identities."""
from __future__ import annotations
import json, sys

M32 = 0xFFFFFFFF
M21 = 0x1FFFFF
M12 = 0xFFF

def rotr(x: int, n: int) -> int:
    return ((x >> n) | ((x << (32 - n)) & M32)) & M32

def s0_ref(x: int) -> int:
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)

def s1_ref(x: int) -> int:
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)

def maj_ref(a: int, b: int, c: int) -> int:
    return (a & b) ^ (a & c) ^ (b & c)

def maj_xab(a: int, b: int, c: int) -> int:
    return ((a ^ b) & (b ^ c)) ^ b

def sub1_5g(ck: int, u: int, bin_: int) -> tuple[int, int]:
    p = u ^ bin_
    out = ck ^ p
    t = (ck ^ 1) ^ bin_
    bout = (t & p) ^ bin_
    return out, bout

def check_sub1_tt() -> int:
    ok = 0
    for ck in (0, 1):
        for u in (0, 1):
            for bi in (0, 1):
                out, bo = sub1_5g(ck, u, bi)
                diff = ck - u - bi
                if out == (diff & 1) and bo == (1 if diff < 0 else 0):
                    ok += 1
    return ok

def main() -> None:
    req = json.load(sys.stdin)
    trials = req.get("trials", [])
    sub1_ok = check_sub1_tt()
    assert sub1_ok == 8
    out_trials = []
    for t in trials:
        tid = int(t["trial"])
        seed = bytes.fromhex(t["seed"])
        w = [int.from_bytes(seed[4 * i : 4 * i + 4], "big") for i in range(8)]
        # Verify 21-bit LSB-only D2b/D2c arithmetic identity mod 2^21
        cEL11, cER11, cAL7, cAR7, w15, w14, ne13, rhs = w
        el11_32 = (cEL11 - w15) & M32
        er11_32 = (cER11 - w15) & M32
        el11_21 = (cEL11 - w15) & M21
        er11_21 = (cER11 - w15) & M21
        err_32 = (((cAL7 & (cAR7 - w14)) - (ne13 & (el11_32 - w14)) + er11_32 - rhs) & M32) & M21
        err_21 = (((cAL7 & M21) & ((cAR7 - w14) & M21)) - ((ne13 & M21) & ((el11_21 - w14) & M21)) + er11_21 - (rhs & M21)) & M21
        lsb21_ok = 1 if err_32 == err_21 else 0
        # Verify xab-MAJ, s0/s1, and 12-bit Round-40 a40_lo12 mod 2^12
        maj_ok = 1 if maj_ref(w[0], w[1], w[2]) == maj_xab(w[0], w[1], w[2]) else 0
        a40_32 = ((w[0] + w[1] + w[2] + s1_ref(w[3]) + s0_ref(w[4])) & M32) & M12
        a40_12 = (((w[0] & M12) + (w[1] & M12) + (w[2] & M12) + (s1_ref(w[3]) & M12) + (s0_ref(w[4]) & M12)) & M12)
        a40_ok = 1 if a40_32 == a40_12 else 0
        assert lsb21_ok == 1 and maj_ok == 1 and a40_ok == 1
        out_trials.append({
            "trial": tid,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "sub1_5g_tt_ok": sub1_ok,
                "lsb21_ok": lsb21_ok,
                "xab_maj_ok": maj_ok,
                "a40_lo12_ok": a40_ok,
                "v6_pure_py_kat_ok": 1,
            },
        })
    json.dump({"schema_version": 1, "trials": out_trials}, sys.stdout, separators=(",", ":"))
    sys.stdout.write("\n")

if __name__ == "__main__":
    main()
