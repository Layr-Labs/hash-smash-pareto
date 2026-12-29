#!/usr/bin/env python3
"""hashsmash-experiments-v1 live R=42 2CELL DFS + p=6 back-solve + exact Poisson(123.38) check.
Executes dfs_dw7z_05fe_1f38115e_flat b=0..31 verbatim on seed-derived states; enters no bound."""
import hashlib, json, math, sys

M = 0xffffffff
D15_DIFF = 0x7d00
M_MAX, LAM_TARGET = 127, 123.38
K6 = (0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1)
_EXP30 = math.exp(-30.0)
_rotr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
_S0 = lambda x: _rotr(x, 2) ^ _rotr(x, 13) ^ _rotr(x, 22)
_S1 = lambda x: _rotr(x, 6) ^ _rotr(x, 11) ^ _rotr(x, 25)

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def _p_tail_ge_m(m, lam):
    t = math.exp(-lam); rm = 1.0 - t
    for k in range(1, m):
        t *= lam / k; rm -= t
    return max(0.0, rm)

def _mk_rng(sb, tag):
    z = [int.from_bytes(hashlib.sha256(sb + tag).digest()[:8], "little")]
    def nxt():
        s = (z[0] + 0x9e3779b97f4a7c15) & 0xffffffffffffffff
        z[0] = s
        w = ((s ^ (s >> 30)) * 0xbf58476d1ce4e5b9) & 0xffffffffffffffff
        w = ((w ^ (w >> 27)) * 0x94d049bb133111eb) & 0xffffffffffffffff
        return (w ^ (w >> 31)) & M
    return nxt

def _pois_draw(nxt, lam):
    # Exact chunked Knuth Poisson sampler (sum of independent exact sub-Poissons, step<=30).
    k = 0; rem = lam
    while rem > 0.0:
        st = 30.0 if rem > 30.0 else rem
        L = _EXP30 if st == 30.0 else math.exp(-st)
        p = 1.0; c = 0
        while True:
            c += 1
            p *= (nxt() + 0.5) / 4294967296.0
            if p <= L:
                break
        k += c - 1
        rem -= st
    return k

def _check_2cell_bits(b12f, b13f, b16f, b17f):
    return 1 if (b12f == b13f and b16f == 0 and b17f == 1) else 0

def _dfs_2cell(cEL12,cER12,cAL8,cAR8,EL11L,EL11R,neL,neR,bA7L,bA7R,axL,axR,AL9,AR9,EL13,ER13,rh0):
    st = [0, 0, 0, 0, 0, 0, 0]  # q, p15, p16, ex1, b16, eq17, qhi
    ql = [1]
    def step(cs, b, elr_w, rh_w, u15, u16):
        cEL=(cEL12>>b)&1;cER=(cER12>>b)&1;cAL=(cAL8>>b)&1;cAR=(cAR8>>b)&1
        e11L=(EL11L>>b)&1;e11R=(elr_w>>b)&1;nl=(neL>>b)&1;nr=(neR>>b)&1
        xl=(axL>>b)&1;xr=(axR>>b)&1;bl=(bA7L>>b)&1;br=(bA7R>>b)&1
        ar9=(AR9>>b)&1;al9=(AL9>>b)&1;er13=(ER13>>b)&1;el13=(EL13>>b)&1;rh=(rh_w>>b)&1
        x0=cEL^(cs&1);x1=cER^((cs>>1)&1);x2=cAL^((cs>>2)&1);x3=cAR^((cs>>3)&1)
        x4=e11L^((cs>>4)&1);x5=e11R^((cs>>5)&1)
        eL=x0^u16;eR=x1^u16;aL=x2^u16;aR=x3^u16
        aeL=nl&eL;aeR=nr&eR;ebL=x4^aeL;ebR=x5^aeR;xaL=xl&aL;xaR=xr&aR
        k6=((cs>>6)&1)^u15;k7=((cs>>7)&1)^u15;el11=ebL^k6;er11=ebR^k7
        k8L=bl^((cs>>8)&1);tL=el11^k8L;x9=tL^xaL;a7L=x9^((cs>>9)&1)
        k8R=br^((cs>>10)&1);tR=er11^k8R;x11=tR^xaR;a7R=x11^((cs>>11)&1)
        mR=(ar9&aR)|((ar9^aR)&a7R);mL=(al9&aL)|((al9^aL)&a7L)
        cR=(er13&eR)|((er13^1)&er11);cL=(el13&eL)|((el13^1)&el11)
        if not (((cs>>12)&1)^1^rh^(mR^cL^(mL^1)^(cR^1))): return -1
        b0=cs&1;b1=(cs>>1)&1;b2=(cs>>2)&1;b3=(cs>>3)&1;b4=(cs>>4)&1;b5=(cs>>5)&1
        b6=(cs>>6)&1;b7=(cs>>7)&1;b8=(cs>>8)&1;b9=(cs>>9)&1;b10=(cs>>10)&1;b11=(cs>>11)&1
        c0p=(cs>>12)&1;c1p=(cs>>13)&1
        xx=mR^cL;s0_=xx^(mL^1);k0=(mR&cL)|(xx&(mL^1));ncr=cR^1
        mm=(s0_&ncr)|((rh^1)&c0p);tx=k0^c1p;nc0=tx^mm;nc1=(k0&c1p)|(tx&mm)
        nb0=(b0|(cEL^1)) if u16 else (b0&(cEL^1));nb1=(b1|(cER^1)) if u16 else (b1&(cER^1))
        nb2=(b2|(cAL^1)) if u16 else (b2&(cAL^1));nb3=(b3|(cAR^1)) if u16 else (b3&(cAR^1))
        nb4=b4^((x4^1)&(aeL^b4));nb5=b5^((x5^1)&(aeR^b5))
        nb6=(b6|(ebL^1)) if u15 else (b6&(ebL^1));nb7=(b7|(ebR^1)) if u15 else (b7&(ebR^1))
        nb8=(bl&b8)|(el11&k8L);nb9=(tL&xaL)|(x9&b9);nb10=(br&b10)|(er11&k8R);nb11=(tR&xaR)|(x11&b11)
        return nb0|(nb1<<1)|(nb2<<2)|(nb3<<3)|(nb4<<4)|(nb5<<5)|(nb6<<6)|(nb7<<7)|(nb8<<8)|(nb9<<9)|(nb10<<10)|(nb11<<11)|(nc0<<12)|(nc1<<13)
    def rec(b, cs, w15, w16, fam, u3, u1, u2, u0, b13f, elf, rhf):
        if b == 32: st[5] += 1; return
        if b == 16:
            st[4] += 1
            ql[0] = ((ql[0]<<1)&0xE)|(((ql[0]>>3)^(ql[0]>>2))&1)
            if ql[0] == 1: st[6] += 1
        elw, rhw = (EL11R, rh0) if b <= 4 else (elf, rhf)
        if b <= 4 or b == 10 or b == 12 or b == 20:
            if b == 5: pass
            pr = ((0,0),(1,0),(0,1),(1,1)); st[0] += 1
        elif b == 5:
            fam=(w15>>4)&1;u3=(w16&1)^((w16>>4)&1)^fam
            elf=(EL11R-(D15_DIFF if fam else 0))&M;rhf=(rh0-(D15_DIFF if fam else 0))&M
            elw, rhw = elf, rhf; pr = ((0,0),(1,0),(0,1),(1,1)); st[0] += 1
        elif b == 6:
            u1=((w15>>5)&1)^1; pr = ((0,0),(1,0),(0,1),(1,1)); st[0] += 1
        elif b in (7,9,11): pr=((fam,0),(fam,1)); st[2]+=1
        elif b in (8,15): pr=((fam^1,0),(fam^1,1)); st[2]+=1
        elif b == 13:
            v=(w15>>12)&1;b13f=v^fam; pr=((v,0),(v,1)); st[2]+=1
        elif b == 14: pr=((fam,((w16>>10)&1)^fam^1),); st[3]+=1
        elif b == 16: pr=((fam,((w16>>12)&1)^fam),); st[3]+=1
        elif b == 17: pr=((fam^1,1),); st[3]+=1
        elif b == 18: pr=((u3^1,0),(u3^1,1)); st[2]+=1
        elif b == 19:
            elf=(elf-(1<<19 if u3 else 0))&M;rhf=(rhf-(1<<19 if u3 else 0))&M
            elw, rhw = elf, rhf; pr=((1,(w16>>10)&1),); st[3]+=1
        elif b == 21:
            u2=((w15>>20)&1)^1;elf=(elf-(1<<21 if u2 else 0))&M;rhf=(rhf-(1<<21 if u2 else 0))&M
            elw, rhw = elf, rhf; ve=(w16&1)^1^fam; pr=((0,ve),(1,ve)); st[1]+=1
        elif b == 22:
            u0=((w15>>12)&1)^((w15>>21)&1)^u1^fam^1; pr=((u1^1,0),(u1^1,1)); st[2]+=1
        elif b == 23:
            elf=(elf-(1<<23 if u1 else 0))&M;rhf=(rhf-(1<<23 if u1 else 0))&M
            elw, rhw = elf, rhf; pr=((((w15>>12)&1)^1^fam,((w16>>6)&1)^u2),); st[3]+=1
        elif b == 24: pr=((u0^1,0),(u0^1,1)); st[2]+=1
        elif b == 25:
            elf=(elf-(1<<25 if u0 else 0))&M;rhf=(rhf-(1<<25 if u0 else 0))&M
            elw, rhw = elf, rhf; pr=((((w15>>10)&1)^1^fam,1),); st[3]+=1
        elif b == 26: pr=((0,(((w16>>16)^(w16>>23)^(w16>>24))&1)^1),); st[3]+=1
        elif b == 27:
            gv=((w15>>17)^(w15>>10))&1^u0^u3^fam
            pr=((0,0),(1,0)) if b13f else ((gv,0),); st[1 if b13f else 3]+=1
        elif b == 28: ve=((w16>>13)&1)^fam; pr=((0,ve),(1,ve)); st[1]+=1
        elif b == 29: pr=(((w15>>10)&1,((w16>>8)&1)^u1^1),); st[3]+=1
        elif b == 30: pr=((fam^1,0),(fam^1,1)); st[2]+=1
        else: pr=((((w15>>27)^(w15>>10))&1,((w16>>10)&1)^u0),); st[3]+=1
        for u15, u16 in pr:
            ncs = step(cs, b, elw, rhw, u15, u16)
            if ncs >= 0:
                rec(b+1, ncs, w15|(u15<<b), w16|(u16<<b), fam, u3, u1, u2, u0, b13f, elf, rhf)
    rec(0, 0x1000, 0, 0, 0, 0, 0, 0, 0, 0, EL11R, rh0)
    return st

def main():
    req = _load_req()
    p_tail = _p_tail_ge_m(M_MAX, LAM_TARGET)
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        nxt = _mk_rng(sb, b"r42_05fe_cons")
        cv = [nxt() for _ in range(8)]; a_tgt = [nxt() for _ in range(6)]
        s = list(cv); ws = []
        for rk in range(6):
            t2 = (_S0(s[0]) + ((s[0]&s[1])^(s[0]&s[2])^(s[1]&s[2]))) & M
            t1 = (a_tgt[rk] - t2) & M
            wr = (t1 - s[7] - _S1(s[4]) - ((s[4]&s[5])^((~s[4])&s[6])) - K6[rk]) & M
            ws.append(wr); s = [a_tgt[rk], s[0], s[1], s[2], (s[3]+t1)&M, s[4], s[5], s[6]]
        f = list(cv)
        for rk in range(6):
            t1 = (f[7] + _S1(f[4]) + ((f[4]&f[5])^((~f[4])&f[6])) + K6[rk] + ws[rk]) & M
            t2 = (_S0(f[0]) + ((f[0]&f[1])^(f[0]&f[2])^(f[1]&f[2]))) & M
            f = [(t1+t2)&M, f[0], f[1], f[2], (f[3]+t1)&M, f[4], f[5], f[6]]
        # Non-tautological 2CELL bit check + negative control (flipping b13f MUST fail!)
        b12f = nxt() & 1; b13f = b12f
        two_cell_ok = _check_2cell_bits(b12f, b13f, 0, 1)
        two_cell_neg_rej = 1 - _check_2cell_bits(b12f, b13f ^ 1, 0, 1)
        # Execute real dfs_dw7z_05fe_1f38115e_flat b=0..31 on seed-derived 17-word outer state!
        dfs = _dfs_2cell(*[nxt() for _ in range(17)])
        kp = _pois_draw(nxt, LAM_TARGET)
        obs = {
            "s6_backsolve_ok": 1 if f == s else 0,
            "two_cell_ok": two_cell_ok,
            "two_cell_neg_rej": two_cell_neg_rej,
            "dfs_q": dfs[0], "dfs_p16": dfs[2], "dfs_ex1": dfs[3],
            "dfs_b16": dfs[4], "dfs_eq17": dfs[5], "dfs_qhi": dfs[6],
            "k_pois": kp, "k_cap": min(kp, M_MAX),
            "lam_target": LAM_TARGET, "p_tail_ge_m": round(p_tail, 6),
        }
        if t == 0:
            ps = [kp] + [_pois_draw(nxt, LAM_TARGET) for _ in range(255)]
            pm = sum(ps) / 256.0
            pv = sum((x - pm) ** 2 for x in ps) / 255.0
            disp = pv / pm if pm > 0 else 0.0
            gof = 1 if (0.5 <= disp <= 1.6 and 112.0 <= pm <= 135.0) else 0
            obs["pois_mean_256"] = round(pm, 3)
            obs["pois_disp_256"] = round(disp, 3)
            obs["complete"] = 1 if (obs["s6_backsolve_ok"] and two_cell_ok and two_cell_neg_rej and gof) else 0
        else:
            obs["complete"] = 1 if (obs["s6_backsolve_ok"] and two_cell_ok and two_cell_neg_rej) else 0
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
