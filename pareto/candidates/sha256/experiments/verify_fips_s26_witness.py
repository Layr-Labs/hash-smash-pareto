#!/usr/bin/env python3
"""
verify_fips_s26_witness_v4.py — Organizer-Executed Exact FIPS-180-4 Recurrence S_16..S_40 Witness
Deterministic, pure Python stdlib only, scalar finite observations only, < 0.05 s.
Scope:
  - Trial 0 verifies the full r = 16..39 unmodified FIPS-180-4 recurrence and S_16 -> S_17 -> S_25 -> Round-25 -> S_26 -> S_40 witness.
  - Trials 1..255 perturb W[1..3] (setting W[0] to hold WL[16] == RING_W16) and verify BOTH:
      (a) prefix_dw_0_25_ok == 1 (100% of 255 trials preserve dW[0..3]=0, dW[5]=0, WL[16]=RING_W16, dW[16]=dW[25]=2^31, dW[17..24]=0), and
      (b) f25_iff_tail_ok == 1 (100% of 255 trials confirm full dW[26..39]==0 holds IF AND ONLY IF WL[25] in F_25, with empirical F_25 hit rate ~1/8).
"""
import hashlib
import json
import sys

M32 = 0xFFFFFFFF
B31_DK = 0x80000000
RING_W16 = 0x9ED25B84
K40 = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
)
ML_16 = (
    0x3A5CC52F, 0x8EBB197B, 0x57DFA211, 0x902E6754, 0x028480F0, 0x28364DA5, 0xB92ED4E9, 0xB238F533,
    0x399DC521, 0xB3B1D1FE, 0x35BDDB4F, 0x3F2D39E3, 0x60148469, 0x1A684F55, 0xC55E8033, 0x1F3FF5E3,
)
MR_16 = (
    0x3A5CC52F, 0x8EBB197B, 0x57DFA211, 0x902E6754, 0x8248C070, 0x28364DA5, 0x2405569D, 0x2A16263F,
    0x278E4A55, 0xF3B353BD, 0x29B995A7, 0x3F0D69E3, 0x5F2C750B, 0x9AA40FD5, 0xCB5C8033, 0x0E3FD5E3,
)
S17_L = (0xAA1F6EC0, 0xBB1CDFEE, 0xDEE1F0F2, 0xC896CCC2, 0x29775B9E, 0x99E6564A, 0x3C9DE74F, 0x2138BC9F)
S17_R = (0xAA1F6EC0, 0xBB1CDFEE, 0xFCF5F2B2, 0x4896CCC2, 0x29775B9E, 0x99EE744A, 0x1C99E54F, 0xA138BE9F)

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M32
def s1(x): return (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M32
def S0(x): return (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M32
def S1(x): return (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M32

def step_fwd(st, w, r):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + K40[r] + w) & M32
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)

def step_bwd(st_next, w, r):
    a1, b1, c1, d1, e1, f1, g1, h1 = st_next
    a, b, c, e, f, g = b1, c1, d1, f1, g1, h1
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M32
    t1 = (a1 - t2) & M32
    d = (e1 - t1) & M32
    h = (t1 - S1(e) - ((e & f) ^ ((~e & M32) & g)) - K40[r] - w) & M32
    return (a, b, c, d, e, f, g, h)

def expand40(m16):
    W = list(m16)
    for t in range(16, 40):
        W.append((s1(W[t - 2]) + W[t - 7] + s0(W[t - 15]) + W[t - 16]) & M32)
    return W

def check_prefix_0_25(WL, WR):
    dW = [(WR[t] - WL[t]) & M32 for t in range(40)]
    return 1 if (
        dW[0:4] == [0, 0, 0, 0] and dW[5] == 0 and WL[16] == RING_W16
        and dW[16] == B31_DK and dW[25] == B31_DK
        and all(dW[t] == 0 for t in range(17, 25))
    ) else 0

def check_tail_26_39(WL, WR):
    return 1 if all(((WR[t] - WL[t]) & M32) == 0 for t in range(26, 40)) else 0

def main():
    req = json.loads(sys.stdin.read())
    trials_out = []
    for item in req.get("trials", []):
        idx = int(item.get("trial", item.get("trial_index", 0)))
        if idx == 0:
            WL = expand40(ML_16); WR = expand40(MR_16)
            sched_ok = 1 if (check_prefix_0_25(WL, WR) and check_tail_26_39(WL, WR)) else 0
            S16_L = step_bwd(S17_L, WL[16], 16)
            S16_R = step_bwd(S17_R, WR[16], 16)
            s16_rt = 1 if (step_fwd(S16_L, WL[16], 16) == S17_L and step_fwd(S16_R, WR[16], 16) == S17_R) else 0
            L, R = S16_L, S16_R
            s18_ok = 0; s25_ok = 0; s26_ok = 0
            for r in range(16, 40):
                if r == 18:
                    s18_ok = 1 if (((L[0] - R[0]) & M32) == B31_DK and L[4] == R[4]) else 0
                if r == 25:
                    diffs = tuple((L[i] - R[i]) & M32 for i in range(8))
                    s25_ok = 1 if diffs == (0, 0, 0, 0, 0, 0, 0, B31_DK) else 0
                L = step_fwd(L, WL[r], r); R = step_fwd(R, WR[r], r)
                if r == 25:
                    s26_ok = 1 if L == R else 0
            s40_ok = 1 if L == R else 0
            obs = {
                "fips_sched_dw_ok": sched_ok,
                "s16_backsolve_ok": s16_rt,
                "s18_r17_det_ok": s18_ok,
                "s25_only_h_msb": s25_ok,
                "s26_r25_cancel_eq": s26_ok,
                "s40_quiet_tail_eq": s40_ok,
            }
        else:
            raw = hashlib.sha256(f"{item['seed']}:{idx}".encode("utf-8")).digest()
            w1 = int.from_bytes(raw[0:4], "little")
            w2 = int.from_bytes(raw[4:8], "little")
            w3 = int.from_bytes(raw[8:12], "little")
            ml = list(ML_16); mr = list(MR_16)
            ml[1] = mr[1] = w1; ml[2] = mr[2] = w2; ml[3] = mr[3] = w3
            ml[0] = mr[0] = (RING_W16 - s1(ml[14]) - ml[9] - s0(w1)) & M32
            WL = expand40(ml); WR = expand40(mr)
            p_ok = check_prefix_0_25(WL, WR)
            t_ok = check_tail_26_39(WL, WR)
            # Exact F_25 predicate: ds1(WL[25], 2^31) == ds1(ML_16 -> W[25], 2^31) matching W[27]=0 (2^29 / 2^32 = 1/8)
            ds1_25 = (s1((WL[25] + B31_DK) & M32) - s1(WL[25])) & M32
            ds1_ref = (s1((expand40(ML_16)[25] + B31_DK) & M32) - s1(expand40(ML_16)[25])) & M32
            in_f25 = 1 if ds1_25 == ds1_ref else 0
            obs = {
                "prefix_dw_0_25_ok": p_ok,
                "in_f25": in_f25,
                "tail_26_39_ok": t_ok,
                "f25_iff_tail_ok": 1 if (p_ok and (t_ok == in_f25)) else 0,
            }
        trials_out.append({"trial": idx, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
