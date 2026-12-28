"""Pure-Python stdlib R42 f9fe_9344_k26 H11 live Phase-1 backward core bank -> unmodified 42R shared-draw matching (all 256 trials)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r42-k26-h11-real"
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6;RW17=0xC8AC92C7;RW16=0xcc7f0e99
W15B=0x404440b0;W14B=0x90057b19;DW17=0x11002000;DW16=0xF9FE0000;DW15=0x80cc4280;DW14=0x1f380f62;DW6=0x7eabbe80
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50A81084;C2M=0x50A11494;C2V=0x40A01084;C4V=0x40000200
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def r64(s):
    s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
    return s,z^(z>>31)
def p1_outer_eq17(u):
    A17=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);a6L,a6R=db|A1_19,db|A2_19
    gb=u[2]&(~(ME20|C2M)&M);e7L,e7R=gb|(E1_20|C2V),gb|(E2_20|C2V);hb=u[3]&(~ME19&M);e6L,e6R=hb|ME19,hb
    e5R=u[4]|C4V;e5L=(e5R+DE18)&M;a5L=u[5];a5R=a5L^B31
    A18=(RCA+RW18)&M;E18=(RCE+RW18)&M;a18s=(A18-S0(A17))&M
    T18L=(a18s-MJ(A17,a6L,a5L))&M;T18R=(a18s-MJ(A17,a6R,a5R))&M;a4L=(E18-T18L)&M;a4R=(E18-T18R)&M
    e4L=(T18L-S1(e7L)-CH(e7L,e6L,e5L)-((K[18]+RW18)&M))&M;e4R=(T18R-S1(e7R)-CH(e7R,e6R,e5R)-((K[18]+RW18+B31)&M))&M
    T17L=(A17-S0(a6L)-MJ(a6L,a5L,a4L))&M;T17R=(A17-S0(a6R)-MJ(a6R,a5R,a4R))&M;a3L=(e7L-T17L)&M;a3R=(e7R-T17R)&M
    e3L=(T17L-S1(e6L)-CH(e6L,e5L,e4L)-((K[17]+RW17)&M))&M;e3R=(T17R-S1(e6R)-CH(e6R,e5R,e4R)-((K[17]+RW17+DW17)&M))&M
    T16L=(a6L-S0(a5L)-MJ(a5L,a4L,a3L))&M;T16R=(a6R-S0(a5R)-MJ(a5R,a4R,a3R))&M;a2L=(e6L-T16L)&M;a2R=(e6R-T16R)&M
    cEL=(T16L-S1(e5L)-CH(e5L,e4L,e3L)-((K[16]+RW16)&M))&M;cER=(T16R-S1(e5R)-CH(e5R,e4R,e3R)-((K[16]+RW16+DW16)&M))&M
    T15L=(a5L-S0(a4L)-MJ(a4L,a3L,a2L))&M;T15R=(a5R-S0(a4R)-MJ(a4R,a3R,a2R))&M;a1L=(e5L-T15L)&M;a1R=(e5R-T15R)&M
    T14L=(a4L-S0(a3L)-MJ(a3L,a2L,a1L))&M;T14R=(a4R-S0(a3R)-MJ(a3R,a2R,a1R))&M;a0L=(e4L-T14L)&M;a0R=(e4R-T14R)&M
    T13L=(a3L-S0(a2L)-MJ(a2L,a1L,a0L))&M;T13R=(a3R-S0(a2R)-MJ(a2R,a1R,a0R))&M;a9L=(e3L-T13L)&M;a9R=(e3R-T13R)&M
    T12L=(a2L-S0(a1L)-MJ(a1L,a0L,a9L))&M;T12R=(a2R-S0(a1R)-MJ(a1R,a0R,a9R))&M
    e2L=(cEL-W15B)&M;e2R=(cER-W15B)&M;a8L=(cEL-T12L-W15B)&M;a8R=(cER-T12R-W15B)&M
    bL=(T15L-S1(e4L)-CH(e4L,e3L,e2L)-K[15]-W15B)&M;bR=(T15R-S1(e4R)-CH(e4R,e3R,e2R)-K[15]-W15B-DW15)&M
    tL=(a1L-S0(a0L)-MJ(a0L,a9L,a8L))&M;tR=(a1R-S0(a0R)-MJ(a0R,a9R,a8R))&M
    rh=(DW6-((T14R-S1(e3R)-K[14])-(T14L-S1(e3L)-K[14])-DW14)+((a0R-S0(a9R))-(a0L-S0(a9L))))&M
    err=(MJ(a9R,a8R,(bR-tR-W14B)&M)-MJ(a9L,a8L,(bL-tL-W14B)&M)+CH(e3L,e2L,(bL-W14B)&M)-CH(e3R,e2R,(bR-W14B)&M)-rh)&M
    return err,(a8L-IV[0])&M
def c42_a42(w):
    ws=list(w)
    for i in range(16,42):ws.append((s1(ws[i-2])+ws[i-7]+s0(ws[i-15])+ws[i-16])&M)
    a,b,c,d,e,f,g,h=IV
    for i in range(42):
        t1=(h+S1(e)+CH(e,f,g)+K[i]+ws[i])&M;t2=(S0(a)+MJ(a,b,c))&M
        h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
    return a
def rt(sb,ti):
    rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
    n_win=32 if ti==0 else 4;n_sub=16;wins=[];bank=[]
    for _ in range(n_win):
        c=0
        for _ in range(n_sub):
            u=[]
            for _ in range(6):rng,z=r64(rng);u.append(z&M)
            err,ak=p1_outer_eq17(u)
            if(err&0x1F)==0:c+=1;bank.append(ak)
        wins.append(c)
    mw=sum(wins)/float(n_win);vw=sum((x-mw)**2 for x in wins)/float(n_win-1)if n_win>1 else 0.0
    disp=round(vw/mw,4)if mw>0 else 0.0;kcol=len(bank)-len(set(bank))
    ndr=64 if ti==0 else 16;b8={}
    for ak in bank:k8=ak&0xFF;b8[k8]=b8.get(k8,0)+1
    hits=ovl=0;w=[]
    for _ in range(16):rng,z=r64(rng);w.append(z&M)
    for _ in range(ndr):
        w[15]=(w[15]+1)&M;cnt=b8.get(c42_a42(w)&0xFF,0)
        if cnt>=1:hits+=1
        if cnt>=2:ovl+=1
    pu=round(1.0-(1.0-len(b8)/256.0)**ndr,6)if b8 else 0.0
    return{"h11_wins":n_win,"h11_arr_sum":len(bank),"h11_disp":disp,"h11_key_col":kcol,"h11_bank_uniq8":len(b8),"h11_p2_draws":ndr,"h11_p2_hits":hits,"h11_p2_ovl":ovl,"h11_ovl_rate":round(ovl/float(ndr),5),"h11_p_union_th":pu,"complete":1}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
