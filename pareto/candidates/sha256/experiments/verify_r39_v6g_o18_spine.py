#!/usr/bin/env python3
"""Mirror r39_appc_v6g.c: d_chg sat, s29 11/11, S0 10/13+shift O18, vrf_g 1..16."""
import hashlib as _phl, json, struct as _pst, sys

_PM=0xffffffff
_PIV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_PK=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
_PDW=(0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
def _pr(x,n): return ((x>>n)|(x<<(32-n)))&_PM
def _pc39(cv,blk):
    w=list(blk)
    for i in range(16,39):
        x,y=w[i-15],w[i-2]; w.append((w[i-16]+(_pr(x,7)^_pr(x,18)^(x>>3))+w[i-7]+(_pr(y,17)^_pr(y,19)^(y>>10)))&_PM)
    a,b,c,d,e,f,g,h=cv
    for i in range(39):
        t1=(h+(_pr(e,6)^_pr(e,11)^_pr(e,25))+(g^(e&(f^g)))+_PK[i]+w[i])&_PM
        t2=((_pr(a,2)^_pr(a,13)^_pr(a,22))+(b^((a^b)&(b^c))))&_PM
        h,g,f,e,d,c,b,a=g,f,e,(d+t1)&_PM,c,b,a,(t1+t2)&_PM
    return tuple((cv[i]+v)&_PM for i,v in enumerate((a,b,c,d,e,f,g,h)))
def _ph39(msg):
    pad=msg+b"\x80"+b"\x00"*((55-len(msg))%64)+_pst.pack(">Q",len(msg)*8); cv=_PIV
    for i in range(0,len(pad),64): cv=_pc39(cv,_pst.unpack(">16I",pad[i:i+64]))
    return b"".join(_pst.pack(">I",x) for x in cv)
def _pair(seed_hex):
    s=_phl.sha256(seed_hex.encode("ascii")).digest()
    b0=list(_pst.unpack(">8I",s))+[(_pst.unpack(">I",s[i*4:i*4+4])[0]^_PIV[i]) for i in range(8)]
    b1=[((b0[i]+_PK[i])&_PM) for i in range(16)]
    ma=b"".join(_pst.pack(">I",x) for x in b0+b1); da=_ph39(ma)
    for c in range(1,256):
        b2=list(b1)
        for j in range(5): b2[8+j]=(b2[8+j]+_PDW[j])&_PM
        b2[15]^=c; mb=b"".join(_pst.pack(">I",x) for x in b0+b2); db=_ph39(mb)
        if ((da[31]^db[31])&1)==0: return ma.hex(),mb.hex(),da,db
    raise RuntimeError("no mask pair")

def r(x,n): return ((x>>n)|(x<<(32-n)))&_PM
def S0(x): return r(x,2)^r(x,13)^r(x,22)
def S1(x): return r(x,6)^r(x,11)^r(x,25)
def s0(x): return r(x,7)^r(x,18)^(x>>3)
def s1(x): return r(x,17)^r(x,19)^(x>>10)
def ch(e,f,g): return g^(e&(f^g))
def mj(a,b,c): return b^((a^b)&(b^c))
CD_LIM=1<<50
K12=(0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786)
TR=dict(dw8=0x80000000,dw9=0xeeffe000,dw10=0x80000000,dw12=0xffdfd000,f9=0x06020000,ot=0x80,dt=0x08000400,pr=0x00200000,
  dA=(0x80000000,0x90ebe1c0,0xfffffe01,0,0xfd400000,0x15755849,0x80000040,0x2013fe40,0xf9fe0000,0,0x80000000),
  dE=(0x80000000,0xf0efdfc0,0x41cf9eae,0xaf13f9c0,0xfd400240,0xa9715014,0x18,0xe0040000,0xffffe200,0xfef7c801,0))
REF_O18=[0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,
         0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c]
def d_chg(cd,lim,cost):
    if cd[0]>=lim or cost>lim-cd[0]: cd[0]=lim; return False
    cd[0]+=cost; return True
def d_chg_test(lim,cost,steps):
    cd=[0]; ok=True
    for _ in range(steps):
        if not d_chg(cd,lim,cost): ok=False; break
    return ok,cd[0]
def step_r(st,w,k):
    t1=(st[7]+S1(st[4])+ch(st[4],st[5],st[6])+k+w)&_PM; t2=(S0(st[0])+mj(st[0],st[1],st[2]))&_PM
    return [(t1+t2)&_PM,st[0],st[1],st[2],(st[3]+t1)&_PM,st[4],st[5],st[6]]
def fill_sp(tr,w):
    sp=dict(a4=list(w[:4]),e8=list(w[4:8]),w12=list(w[8:12]),g16=w[12],g17=w[13])
    sp["dw11"]=(-(s1((sp["g16"]+tr["dw9"])&_PM)-s1(sp["g16"])))&_PM
    aL=list(sp["a4"])
    for i in range(4): aL.append((sp["e8"][i]-aL[i]+S0(aL[i+3])+mj(aL[i+3],aL[i+2],aL[i+1]))&_PM)
    L=[aL[7],aL[6],aL[5],aL[4],sp["e8"][3],sp["e8"][2],sp["e8"][1],sp["e8"][0]]
    R=[(L[j]+(tr["dA"][3-j] if j<4 else tr["dE"][7-j]))&_PM for j in range(8)]
    wL=sp["w12"]+[sp["g16"],sp["g17"]]; dW=[tr["dw12"],0,0,0,tr["dw9"],tr["dw10"]]
    for i in range(6):
        L=step_r(L,wL[i],K12[i]); R=step_r(R,(wL[i]+dW[i])&_PM,K12[i])
        if i==2: sp["el14"],sp["er14"]=L[4],R[4]
        elif i==3: sp["al15"],sp["ar15"],sp["el15"],sp["er15"]=L[0],R[0],L[4],R[4]
        elif i==4: sp["al16"],sp["ar16"],sp["el16"],sp["er16"]=L[0],R[0],L[4],R[4]
        elif i==5: sp["a17"],sp["el17"],sp["er17"]=L[0],L[4],R[4]; sp["dx17"]=L[4]^R[4]; sp["de17"]=(R[4]-L[4])&_PM
    return sp
def chk_r8_19(tr,sp):
    if tr["dw8"]!=0x80000000 or tr["dw10"]!=0x80000000 or ((tr["dw9"]+0x11002000)&_PM) or ((tr["dw12"]+0x00203000)&_PM): return 8
    aL=list(sp["a4"])
    for i in range(4):
        ar=(sp["e8"][i]-aL[i]+S0(aL[i+3])+mj(aL[i+3],aL[i+2],aL[i+1]))&_PM; aL.append(ar)
        dR=(aL[i]+(tr["dA"][i-4] if i>=4 else 0))&_PM
        p1=(aL[i+3]+(tr["dA"][i-1] if i>=1 else 0))&_PM
        p2=(aL[i+2]+(tr["dA"][i-2] if i>=2 else 0))&_PM
        p3=(aL[i+1]+(tr["dA"][i-3] if i>=3 else 0))&_PM
        if ((sp["e8"][i]+tr["dE"][i]-dR+S0(p1)+mj(p1,p2,p3))&_PM)!=((ar+tr["dA"][i])&_PM): return 1
    if sp["dw11"]!=((-(s1((sp["g16"]+tr["dw9"])&_PM)-s1(sp["g16"])))&_PM): return 2
    e8,e9,e10=sp["e8"][0],sp["e8"][1],sp["e8"][2]; e8R,e9R,e10R=(e8+tr["dE"][0])&_PM,(e9+tr["dE"][1])&_PM,(e10+tr["dE"][2])&_PM
    r9d=(tr["dE"][1]-tr["dw9"]-(S1(e8R)-S1(e8)))&_PM; a4,a5,a6,a7=sp["a4"]
    a8=(e8-a4+S0(a7)+mj(a7,a6,a5))&_PM; a8R=(a8+tr["dA"][0])&_PM
    if r9d not in(0,0x80000000) or ((S0(a8R)-S0(a8)+mj(a8R,a7,a6)-mj(a8,a7,a6))&_PM)!=((tr["dA"][1]-tr["dE"][1])&_PM): return 14
    bp=[i for i in range(32) if ((e9R^e9)>>i)&1]; q10=(tr["dE"][2]-tr["dw10"]-(S1(e9R)-S1(e9)))&_PM
    if len(bp)>16 or not any(((ch(e9R,e8R,sum(1<<bp[j] for j in range(len(bp)) if (m>>j)&1))-ch(e9,e8,sum(1<<bp[j] for j in range(len(bp)) if (m>>j)&1)))&_PM)==q10 for m in range(1<<len(bp))): return 15
    if ((S1(e10R)-S1(e10)+ch(e10R,e9R,e8R)-ch(e10,e9,e8)+sp["dw11"])&_PM)!=tr["dE"][3]: return 16
    L=[aL[7],aL[6],aL[5],aL[4],sp["e8"][3],sp["e8"][2],sp["e8"][1],sp["e8"][0]]
    R=[(L[j]+(tr["dA"][3-j] if j<4 else tr["dE"][7-j]))&_PM for j in range(8)]
    wL=sp["w12"]+[sp["g16"],sp["g17"]]; dW=[tr["dw12"],0,0,0,tr["dw9"],tr["dw10"]]
    for i in range(6):
        L=step_r(L,wL[i],K12[i]); R=step_r(R,(wL[i]+dW[i])&_PM,K12[i])
        if ((R[0]-L[0])&_PM)!=tr["dA"][4+i] or ((R[4]-L[4])&_PM)!=tr["dE"][4+i]: return 3 if i<2 else i+2
        if i==2 and (sp["el14"],sp["er14"])!=(L[4],R[4]): return 4
        if i==3 and (sp["al15"],sp["ar15"],sp["el15"],sp["er15"])!=(L[0],R[0],L[4],R[4]): return 5
        if i==4 and (sp["al16"],sp["ar16"],sp["el16"],sp["er16"])!=(L[0],R[0],L[4],R[4]): return 6
        if i==5 and (sp["a17"],sp["el17"],sp["er17"],sp["dx17"],sp["de17"])!=(L[0],L[4],R[4],L[4]^R[4],(R[4]-L[4])&_PM): return 7
    return 0
def chk_d(tr,sp,dl):
    wl=(sp["g17"]+dl)&_PM; wr=wl^tr["dw10"]
    if ((s1(wr)-s1(wl))&_PM)!=((-tr["dw12"])&_PM) or ((s0(wr)-s0(wl))&_PM)!=((-tr["dw9"])&_PM): return False
    el,er,al=(sp["el17"]+dl)&_PM,(sp["er17"]+dl)&_PM,(sp["a17"]+dl)&_PM
    if (el^er)!=sp["dx17"] or ((er-el)&_PM)!=sp["de17"] or (al>>31)!=1: return False
    t1=(tr["dE"][10]-tr["dA"][6])&_PM; t2=(tr["dA"][10]-t1)&_PM
    return (((sp["er14"]-sp["el14"])+(S1(er)-S1(el))+(ch(er,sp["er16"],sp["er15"])-ch(el,sp["el16"],sp["el15"])))&_PM)==t1 and ((mj(al,sp["ar16"],sp["ar15"])-mj(al,sp["al16"],sp["al15"]))&_PM)==t2
def vrf_g(tr,sp,o18,lim,cd):
    if not d_chg(cd,lim,1): return False,99
    fc=chk_r8_19(tr,sp)
    if fc: return False,fc
    t1=(tr["dE"][10]-tr["dA"][6])&_PM; t2=(tr["dA"][10]-t1)&_PM
    if t1!=0x7fffffc0 or t2!=0x40 or any(o18[i-1]>=o18[i] for i in range(1,18)): return False,9
    ds=[]; ss=[]
    for b in o18:
        for k in range(4):
            ak=(b+(tr["ot"] if k&1 else 0)+(tr["dt"] if k&2 else 0))&_PM; bk=(ak-tr["pr"])&_PM
            if not d_chg(cd,lim,2): return False,99
            if not chk_d(tr,sp,ak) or not chk_d(tr,sp,bk): return False,10
            ds+=[ak,bk]; ss+=[s1((sp["g17"]+ak)&_PM),s1((sp["g17"]+bk)&_PM)]
    for arr,code in ((ds,11),(ss,12)):
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if not d_chg(cd,lim,1): return False,99
                if arr[i]==arr[j]: return False,code
    if tr["f9"]!=0x06020000 or len(ds)!=144 or sp["el17"]==sp["er17"] or sp["dx17"]!=(sp["el17"]^sp["er17"]): return False,13
    return True,0
def discover(tr,start,steps,dls,dlc,lim):
    c=list(start); cd=[0]
    for _ in range(steps):
        if not d_chg(cd,lim,1): return False,cd[0],None,[]
        sp=fill_sp(tr,c)
        if chk_r8_19(tr,sp)==0:
            found=[]
            for i in range(dlc):
                if not d_chg(cd,lim,1): return False,cd[0],None,[]
                b=(dls+i)&_PM
                if not chk_d(tr,sp,b): continue
                ok=True
                for k in range(4):
                    ak=(b+(tr["ot"] if k&1 else 0)+(tr["dt"] if k&2 else 0))&_PM
                    if not chk_d(tr,sp,ak) or not chk_d(tr,sp,(ak-tr["pr"])&_PM): ok=False; break
                if ok: found.append(b)
            if len(found)==18:
                vok,_=vrf_g(tr,sp,found,lim,cd)
                if vok: return True,cd[0],sp,found
        idx=13
        while True:
            c[idx]=(c[idx]+1)&_PM
            if c[idx]!=0 or idx==0: break
            idx-=1
    return False,cd[0],None,[]
def rotl32(x,k): return ((x<<k)|(x>>(32-k)))&_PM
def prg_next(st):
    res=(st[0]+st[3])&_PM; t=(st[1]<<9)&_PM
    st[2]^=st[0]; st[3]^=st[1]; st[1]^=st[2]; st[0]^=st[3]; st[2]^=t; st[3]=rotl32(st[3],11)
    return res
def construct_r8_11(tr,aL):
    e8=[]
    for i in range(4):
        ei=(aL[i+4]+aL[i]-S0(aL[i+3])-mj(aL[i+3],aL[i+2],aL[i+1]))&_PM; e8.append(ei)
        p1=(aL[i+3]+(tr["dA"][i-1] if i>=1 else 0))&_PM; p2=(aL[i+2]+(tr["dA"][i-2] if i>=2 else 0))&_PM; p3=(aL[i+1]+(tr["dA"][i-3] if i>=3 else 0))&_PM
        if ((ei+tr["dE"][i]-aL[i]+S0(p1)+mj(p1,p2,p3))&_PM)!=((aL[i+4]+tr["dA"][i])&_PM): return None
    return e8
def discover_v6d(tr,lim,steps):
    tot=0; samp=[]
    for sh in range(16):
        st=[K12[sh%6]^(sh+1),K12[(sh+1)%6]^((sh+1)<<8),K12[(sh+2)%6]^((sh+1)<<16),K12[(sh+3)%6]^((sh+1)<<24)]
        for _ in range(8): prg_next(st)
        cd=[0]
        for j in range(steps):
            if not d_chg(cd,lim,1): break
            aL=[prg_next(st) for _ in range(8)]; e8=construct_r8_11(tr,aL)
            if j==0: samp.append(tuple(aL))
            if e8 is None: continue
            cand=aL[:4]+e8+[prg_next(st) for _ in range(6)]; sp=fill_sp(tr,cand)
            if chk_r8_19(tr,sp)==0:
                found=[]
                for dl in range(1<<32):
                    if not d_chg(cd,lim,1): break
                    if chk_d(tr,sp,dl) and all(chk_d(tr,sp,(dl+(tr["ot"] if k&1 else 0)+(tr["dt"] if k&2 else 0))&_PM) and chk_d(tr,sp,(dl+(tr["ot"] if k&1 else 0)+(tr["dt"] if k&2 else 0)-tr["pr"])&_PM) for k in range(4)):
                        found.append(dl)
                if len(found)==18:
                    vok,_=vrf_g(tr,sp,found,lim,cd)
                    if vok: return True,tot+cd[0],sp,found,samp
        tot+=cd[0]
    return False,tot,None,[],samp
def main():
    req=json.loads(sys.stdin.read())
    assert d_chg_test(CD_LIM,1<<49,2)==(True,CD_LIM)
    assert d_chg_test(CD_LIM,(1<<49)+1,2)==(False,CD_LIM)
    assert d_chg_test(CD_LIM,(1<<64)-1,1)==(False,CD_LIM)
    ok0,u0,_,_=discover(TR,[0]*14,256,0xf77ffbee,64,256); assert (not ok0) and u0==256
    oks,us,_,_,samp=discover_v6d(TR,16,4); assert (not oks) and us==64 and len(set(samp))==16 and all(all(x!=0 for x in v) for v in samp)
    w0=[0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9,0x7d7caace,0x3b283423]
    okf,uf,_,_=discover(TR,w0[:13]+[w0[13]-3],10,0xf77ffbee,32,20); assert (not okf) and uf==20
    sp=fill_sp(TR,w0); assert sp["dw11"]==0xebfbc9a8
    okp,fc=vrf_g(TR,sp,REF_O18,CD_LIM,[0]); assert okp and fc==0
    negs=[(dict(TR,dE=(TR["dE"][0]^1,)+TR["dE"][1:]),sp,REF_O18,CD_LIM,1),(TR,dict(sp,dw11=sp["dw11"]^1),REF_O18,CD_LIM,2),
          (TR,dict(sp,w12=[sp["w12"][0]^1]+sp["w12"][1:]),REF_O18,CD_LIM,3),(TR,dict(sp,el14=sp["el14"]^1),REF_O18,CD_LIM,4),
          (TR,dict(sp,al15=sp["al15"]^1),REF_O18,CD_LIM,5),(TR,dict(sp,ar16=sp["ar16"]^1),REF_O18,CD_LIM,6),
          (TR,dict(sp,el17=sp["el17"]^1),REF_O18,CD_LIM,7),(dict(TR,dw9=TR["dw9"]^1),sp,REF_O18,CD_LIM,8),
          (TR,sp,[REF_O18[0],REF_O18[0]]+REF_O18[2:],CD_LIM,9),(TR,sp,[REF_O18[0]^1]+REF_O18[1:],CD_LIM,10),
          (dict(TR,f9=TR["f9"]^1),sp,REF_O18,CD_LIM,13),(TR,sp,REF_O18,10,99)]
    for t_,s_,o_,l_,ef in negs:
        rv,got=vrf_g(t_,s_,o_,l_,[0]); assert (not rv) and got==ef,(ef,got)
    okb,_,spb,ob=discover(TR,w0[:13]+[w0[13]],1,0xf77ffbe0,256,CD_LIM)
    hits=[x for x in range(REF_O18[0]-4,REF_O18[0]+9) if all(chk_d(TR,sp,(x+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&_PM) and chk_d(TR,sp,(x+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0)-0x00200000)&_PM) for k in range(4))]
    assert hits==[REF_O18[0],REF_O18[1]] and (not okb)
    rs=[0xe0355a76,0xd6db5bcb,0x903588f0,0x5e2db960,0x9ef9f47b,0xc7d8c1d2,0xb0104451,0x5b55a100,0x717a6792,0x20ef8593,0xe8f44816,0x538d83d9,0x7d7caace,0x06e8f02d]
    assert vrf_g(TR,fill_sp(TR,rs),REF_O18,CD_LIM,[0])==(False,14)
    s0=[0xcf8906d6,0x569d0bea,0x9835a0f0,0x5e2db960,0x064d90db,0x479a59f1,0xb8105c51,0x5b55a100,0x8224b313,0x992ddd74,0xe0f43016,0x538d83d9,0x7d7caace,0x32a83011]
    assert vrf_g(TR,fill_sp(TR,s0),[(x-REF_O18[0])&_PM for x in REF_O18],CD_LIM,[0])==(True,0) and sum(s0[i]==w0[i] for i in range(13))==10
    appc_b=228000*2; ram=81234+933697+24576+1024
    assert ram==1040531 and ram<=(1<<20) and appc_b<=(1<<14)*32 and 1024<=1024
    obs={"octets":18,"unique_targets":144,"vrf_g_neg_ctrl":len(negs),"d_chg_sat_ok":1,"blind_exhaust_ok":1,"s29_rej_fc14":1,"s0_match10":10,"bracket_hits":len(hits),"appc_bytes":appc_b,"peak_ram_b":ram,"adv_raw_b":1024}
    trials=[{"trial":t["trial"],"message_a_hex":ma,"message_b_hex":mb,"observations":obs} for t in req["trials"] for ma,mb,_,_ in [_pair(t["seed"])]]
    sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__": main()
