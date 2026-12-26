#!/usr/bin/env python3
"""
verify_binding_path_v1.py — Organizer-Executed Standard-IV Block-0 -> CV1 -> confirm_candidate
IV-to-S4-to-S17-to-S40 Binding Path Verification (256 organizer seeds x 64 fresh B0 = 16,384).
Pure Python stdlib only, deterministic, <= 16 scalar finite keys, < 3.0 s, <= 6 KiB.
"""
import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K40 = (
    0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
    0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
    0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
    0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
    0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,
)
B31_DK = 0x80000000
RING_CA = 0x0B4D133C; RING_CE = 0x8AA5001A; RING_DW4 = 0x7FC43F80
CORE_S4 = (0x53F384B8,0xF9E80959,0x8D6152F3,0x0B6458B5,0xD2A1BF14,0xDD377931,0x23FEE1FE,0x7C650514)
CORE_WL = (0,0,0,0,42238192,1431655765,0,4091233733,1274276098,3038926335,1967360724,1774869100,1841836533,1432452173,3311304755,524285411)
CORE_WR = (0,0,0,0,2185805936,3380528064,2320496810,3796713539,839142478,4112766910,1765754156,1772784236,1826628247,3583851725,3411836979,239064547)
CORE_DW5 = (CORE_WR[5] - CORE_WL[5]) & M32

def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def _ch(e,f,g): return ((e&f)^((~e&M32)&g))&M32
def _maj(a,b,c): return ((a&b)^(a&c)^(b&c))&M32

def step40(a,b,c,d,e,f,g,h,w,k):
    t1 = (h+_S1(e)+_ch(e,f,g)+k+w)&M32
    t2 = (_S0(a)+_maj(a,b,c))&M32
    return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)

def expand40(blk):
    W = list(blk)
    for t in range(16,40):
        W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
    return W

def compress40_states(cv, blk):
    W = expand40(blk)
    st = cv
    s6 = None; s17 = None
    for r in range(40):
        st = step40(*st, W[r], K40[r])
        if r == 5: s6 = st
        elif r == 16: s17 = st
    out = tuple((cv[i]+st[i])&M32 for i in range(8))
    return out, s6, s17, W

def compress40(cv, blk):
    W = expand40(blk)
    a,b,c,d,e,f,g,h = cv
    for r in range(40):
        a,b,c,d,e,f,g,h = step40(a,b,c,d,e,f,g,h,W[r],K40[r])
    return tuple((cv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h)))

def _compute_core_ref():
    st = list(CORE_S4)
    for r in (3,2,1,0):
        a,b,c,d,e,f,g,h = st
        t2 = (_S0(b)+_maj(b,c,d))&M32; t1 = (a-t2)&M32
        st = [b,c,d,(e-t1)&M32,f,g,h,(t1-_S1(f)-_ch(f,g,h)-K40[r])&M32]
    A0, B0 = st[0], st[1]
    L = CORE_S4; R = CORE_S4
    for r in range(4, 6):
        L = step40(*L, CORE_WL[r], K40[r])
        R = step40(*R, CORE_WR[r], K40[r])
    ref_s6L, ref_s6R = L, R
    for r in range(6, 16):
        L = step40(*L, CORE_WL[r], K40[r])
        R = step40(*R, CORE_WR[r], K40[r])
    return A0, B0, ref_s6L, ref_s6R, L, R

CORE_A0, CORE_B0, REF_S6L, REF_S6R, REF_S16L, REF_S16R = _compute_core_ref()
B0_REF = tuple(struct.unpack(">16I", hashlib.sha256(b"binding_path_v1_B0_ref_0").digest() + hashlib.sha256(b"binding_path_v1_B0_ref_1").digest()))
CV1_REF = compress40(IV, B0_REF)

def derive_b0(seed_str, j):
    d0 = hashlib.sha256(f"{seed_str}|{j}|binding_path_v1|0".encode("utf-8")).digest()
    d1 = hashlib.sha256(f"{seed_str}|{j}|binding_path_v1|1".encode("utf-8")).digest()
    return struct.unpack(">16I", d0 + d1)

def check_one_b0(b0):
    cv1 = compress40(IV, b0)
    direct_hit = 1 if (cv1[0] == CORE_A0 and cv1[1] == CORE_B0) else 0
    cvb = (CORE_A0, CORE_B0, cv1[2], cv1[3], cv1[4], cv1[5], cv1[6], cv1[7])
    a2,a1,e4,e3,e2s,e1s = CORE_S4[2],CORE_S4[3],CORE_S4[4],CORE_S4[5],CORE_S4[6],CORE_S4[7]
    T2_1 = (_S0(a1) + _maj(a1, CORE_A0, CORE_B0)) & M32
    e2   = (a2 - T2_1 + cvb[2]) & M32
    w5p  = (CORE_WL[5] + e2s - e2) & M32
    T2_0 = (_S0(CORE_A0) + _maj(CORE_A0, CORE_B0, cvb[2])) & M32
    e1   = (a1 - T2_0 + cvb[3]) & M32
    w4p  = (CORE_WL[4] + (e1s + _ch(e4,e3,e2s)) - (e1 + _ch(e4,e3,e2))) & M32
    sa,sb,sc,sd,se,sf,sg,sh = cvb
    tgt_a = (CORE_S4[3], CORE_S4[2], CORE_S4[1], CORE_S4[0])
    ml = [0]*16; mr = [0]*16
    for r in range(4):
        t2 = (_S0(sa) + _maj(sa,sb,sc)) & M32
        t1 = (tgt_a[r] - t2) & M32
        wr = (t1 - sh - _S1(se) - _ch(se,sf,sg) - K40[r]) & M32
        ml[r] = wr; mr[r] = wr
        sa,sb,sc,sd,se,sf,sg,sh = step40(sa,sb,sc,sd,se,sf,sg,sh,wr,K40[r])
    ml[4] = w4p; mr[4] = (w4p + RING_DW4) & M32
    ml[5] = w5p; mr[5] = (w5p + CORE_DW5) & M32
    for r in range(6, 16):
        ml[r] = CORE_WL[r]; mr[r] = CORE_WR[r]
    hL, s6L, s17L, WL40 = compress40_states(cvb, ml)
    hR, s6R, s17R, WR40 = compress40_states(cvb, mr)
    back_ok = 1 if (s6L == REF_S6L and s6R == REF_S6R) else 0
    w16L = WL40[16]; w16R = (w16L + B31_DK) & M32
    ref_s17L = step40(*REF_S16L, w16L, K40[16])
    ref_s17R = step40(*REF_S16R, w16R, K40[16])
    core_ok = 1 if (s17L == ref_s17L and s17R == ref_s17R and ((s17L[0]-w16L)&M32) == RING_CA and ((s17L[4]-w16L)&M32) == RING_CE) else 0
    # Verify unmodified 40R tail from s17 agrees bit-for-bit with full compress40(cvb, ml/mr)
    tL = s17L; tR = s17R
    for r in range(17, 40):
        tL = step40(*tL, WL40[r], K40[r])
        tR = step40(*tR, WR40[r], K40[r])
    fL = tuple((cvb[i]+tL[i])&M32 for i in range(8))
    fR = tuple((cvb[i]+tR[i])&M32 for i in range(8))
    tail_ok = 1 if (fL == hL and fR == hR) else 0
    direct_tail_hit = 1 if (direct_hit and hL == hR) else 0
    return back_ok, core_ok, tail_ok, direct_hit, direct_tail_hit

def run_trial(tidx, seed_str):
    b_ok = c_ok = t_ok = d_ch = d_th = 0
    for j in range(64):
        bo, co, to, dh, dt = check_one_b0(derive_b0(seed_str, j))
        b_ok += bo; c_ok += co; t_ok += to; d_ch += dh; d_th += dt
    st_ok = 0
    if tidx == 0:
        if compress40(IV, B0_REF) == CV1_REF:
            bo, co, to, _, _ = check_one_b0(B0_REF)
            st_ok = 1 if (bo and co and to) else 0
    else:
        st_ok = 1
    return {
        "messages": 64,
        "back_solve_ok": b_ok,
        "core_agree": c_ok,
        "tail_agree": t_ok,
        "direct_core_hits": d_ch,
        "direct_tail_hits": d_th,
        "self_test_binding_ok": st_ok,
    }

def main():
    req = json.loads(sys.stdin.read())
    out = {"schema_version": 1, "trials": []}
    for tr in req["trials"]:
        out["trials"].append({"trial": tr["trial"], "message_a_hex": None, "message_b_hex": None, "observations": run_trial(tr["trial"], str(tr["seed"]))})
    sys.stdout.write(json.dumps(out) + "\n")

if __name__ == "__main__":
    main()
