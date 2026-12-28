"""Pure-Python stdlib R42 K2(b=4)x2w literal 2-input DAG KAT: S0..S4, SWAR popcnt64, add_u64_u8, TS128, w15_xor, optA."""
import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:rr(x,7)^rr(x,18)^x>>3
s1=lambda x:rr(x,17)^rr(x,19)^x>>10
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def ts(k,ct,cnt=0):
    s=[*k,*ct,31]+[0]*11+[Z,0,0,0,0];gs=[];xf=X6 if cnt else int.__xor__;af=A6 if cnt else int.__and__
    for r in range(2 if cnt else 12):
        G[0]=0
        C=[xf(s[0],s[5])^s[20],xf(s[1],s[6]),xf(s[2],s[7]),s[3]^s[8],s[4]]if r==0 else[xf(xf(xf(xf(s[x],s[x+5]),s[x+10]),s[x+15]),s[x+20])for x in range(5)]
        D=[xf(C[(x+4)%5],rl(C[(x+1)%5],1))for x in range(5)];B=[0]*25
        for i in range(25):B[PI[i]]=rl(xf(s[i],D[i%5])if(r>0 or i<8)else s[i]^D[i%5],RH[i])
        for y in range(0,25,5):
            for x in range(5):s[y+x]=xf(B[y+x],af(~B[y+(x+1)%5]&Q,B[y+(x+2)%5]))
        s[0]^=RC[r];gs.append(G[0])
    return gs if cnt else s[:21]
class DG:
    def __init__(s):s.o=[];s.c={}
    def C(s,v):return("C",1 if v else 0)
    def I(s,n):return("I",n)
    def N(s,x):return s.C(1-x[1])if x[0]=="C"else(x[1]if x[0]=="N"else("N",x))
    def g(s,op,a,b):
        if a[0]=="C"and b[0]=="C":return s.C(a[1]&b[1]if op=="A"else a[1]|b[1]if op=="O"else a[1]^b[1])
        if op=="A":
            if(a[0]=="C"and a[1]==0)or(b[0]=="C"and b[1]==0):return s.C(0)
            if a[0]=="C":return b
            if b[0]=="C":return a
        elif op=="O":
            if(a[0]=="C"and a[1]==1)or(b[0]=="C"and b[1]==1):return s.C(1)
            if a[0]=="C":return b
            if b[0]=="C":return a
        else:
            if a[0]=="C":return b if a[1]==0 else s.N(b)
            if b[0]=="C":return a if b[1]==0 else s.N(a)
        k=(op,a,b)
        if k in s.c:return s.c[k]
        s.o.append((op,a,b));n=("G",len(s.o)-1);s.c[k]=n;return n
    def A(s,a,b):return s.g("A",a,b)
    def O(s,a,b):return s.g("O",a,b)
    def X(s,a,b):return s.g("X",a,b)
def addk(d,xs,ys,cin=None,nc=True):
    c=cin;s=[]
    for i,(x,y)in enumerate(zip(xs,ys)):
        if c is None:s.append(d.X(x,y));c=d.A(x,y)if(nc or i+1<len(xs))else None
        else:ab=d.X(x,y);s.append(d.X(ab,c));c=d.O(d.A(x,y),d.A(ab,c))if(nc or i+1<len(xs))else None
    return s,c
def csak(d,xs,ys,zs):
    s=[];c=[]
    for x,y,z in zip(xs,ys,zs):ab=d.X(x,y);s.append(d.X(ab,z));c.append(d.O(d.A(x,y),d.A(ab,z)))
    return s,c
def stg(k,cin,nw,nc,tf):
    d=DG();I=lambda p:[d.I(f"{p}{i}")for i in range(k)]
    a3,nb,a42,cg,mb,mx,ncb,cx,c6p=I("a"),I("n"),I("f"),I("g"),I("b"),I("x"),I("c"),I("y"),I("p")
    f4,d6=d.I("F"),d.I("D");c0=d.I("0")if cin else None;c1=d.I("1")if cin else None
    sg,_=addk(d,a42,cg,c0,nc);mj=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(k)];nch=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(k)]
    s0l,cc0=csak(d,c6p,mj,nch);s1l,cc1=csak(d,nb,s0l,([c0]if c0 else[d.C(0)])+cc0[:-1])
    w=[];cr=None
    for i in range(k):
        x,y=s1l[i],(d.C(0)if i==0 else cc1[i-1]);ci=c1 if i==1 else cr
        if ci is None:w.append(d.X(x,y)if i in nw else None);cr=d.A(x,y)if(nc or i+1<k)else None
        else:ab=d.X(x,y);w.append(d.X(ab,ci)if i in nw else None);cr=d.O(d.A(x,y),d.A(ab,ci))if(nc or i+1<k)else None
    if nc:ab=d.X(cc0[-1],cc1[-1]);d.X(ab,cr);d.O(d.A(cc0[-1],cc1[-1]),d.A(ab,cr))
    tf(d,w,f4,d6);return len(d.o)
def pop_dag():
    d=DG();x=[d.I(f"x{i}")for i in range(64)];y=[]
    for i in range(0,64,2):y+=[d.X(x[i],x[i+1]),d.A(x[i+1],x[i])]
    z=[]
    for i in range(0,64,4):s,c=addk(d,y[i:i+2],y[i+2:i+4]);z+=s+[c,d.C(0)]
    u=[]
    for i in range(0,64,8):s,c=addk(d,z[i:i+3],z[i+4:i+7]);u+=s+[c]+[d.C(0)]*4
    v=[]
    for i in range(0,64,16):s,c=addk(d,u[i:i+4],u[i+8:i+12]);v+=s+[c]+[d.C(0)]*3
    w0,wc0=addk(d,v[0:5],v[8:13]);w1,wc1=addk(d,v[16:21],v[24:29]);addk(d,w0+[wc0],w1+[wc1]);return len(d.o)
def add_u64_dag():
    d=DG();a=[d.I(f"a{i}")for i in range(64)];v=[d.I(f"v{i}")for i in range(9)];c=None
    for i in range(64):
        if i<9:
            if c is None:d.X(a[i],v[i]);c=d.A(a[i],v[i])
            else:ab=d.X(a[i],v[i]);d.X(ab,c);c=d.O(d.A(a[i],v[i]),d.A(ab,c))
        else:
            d.X(a[i],c)
            if i<63:c=d.A(a[i],c)
    return len(d.o)
def add8_sum():
    d1=DG();addk(d1,[d1.I(f"a{i}")for i in range(7)],[d1.I(f"b{i}")for i in range(7)])
    d2=DG();addk(d2,[d2.I(f"x{i}")for i in range(8)],[d2.I(f"y{i}")for i in range(7)]+[d2.C(0)])
    return len(d1.o)+len(d2.o)
def static_kats():
    gs0=stg(5,False,{4},True,lambda d,w,f,q:d.A(d.I("l"),d.N(d.X(w[4],f))))
    gs1=stg(3,True,{0,2},True,lambda d,w,f,q:d.X(w[2],q))
    def t2(d,w,f,q):
        w5=d.I("5");d.A(d.A(d.X(d.X(w5,d.A(w[0],d.N(q))),w[1]),d.N(d.X(d.X(w5,w[3]),q))),d.O(d.X(w[0],q),d.X(w[1],q)))
    def t3(d,w,f,q):
        w5,w9=d.I("5"),d.I("9");d.A(d.A(d.N(w[2]),d.O(d.X(w9,d.A(q,d.X(w9,w5))),w[1])),d.N(d.A(d.A(d.N(q),w5),w[1])))
    def t4(d,w,f,q):
        w5,w10,w12,w13=d.I("5"),d.I("0"),d.I("2"),d.I("3");nq=d.N(q);f19=d.X(nq,f)
        ts=[d.X(w[3],nq),d.X(w[4],f19),d.X(w[5],nq),d.X(w[7],nq),d.X(w[9],nq),d.X(w[15],nq),d.X(d.X(w12,w[8]),q),d.X(d.X(w5,w[11]),nq),d.N(d.X(w10,w[10])),d.X(d.X(w10,w[14]),nq),d.X(d.X(d.X(w[12],w[14]),w[16]),f19),d.A(d.X(w13,q),d.N(w[11])),d.A(d.N(w[0]),d.O(d.X(w[11],f19),d.X(w[16],f19)))]
        b=ts[0]
        for z in ts[1:]:b=d.O(b,z)
        d.N(b)
    gs2=stg(4,True,{0,1,2,3},True,t2);gs3=stg(3,True,{0,1,2},True,t3);gs4=stg(17,True,{0,3,4,5,7,8,9,10,11,12,14,15,16},False,t4)
    gp=pop_dag();ga=add8_sum()+add_u64_dag()
    # K=2 w15_xor=0x80080010, ds1_diff=0, dW6-2w, F7 +-2^26/+-2^28, optA 0x987e check!
    w15_0,w15_1,d15=0x404440b0,0xc04c40a0,0x80cc4280
    cos_ok=int((w15_0^w15_1)==0x80080010 and d0a(w15_0,d15)==(0x100000000-0x1f380f62)&M and d0a(w15_1,d15)==(0x100000000-0xe137ef62)&M and d1a(w15_0,d15)==d1a(w15_1,d15))
    f7_ok=int(d0a(0x0a3e94da,0x04000000)==0x0087ff00 and d0a(0x0deefe99,0xfc000000)==0x0087ff00 and d0a(0x4cc645a3,0x10000000)==0xfddffc00 and d0a(0x77bfb698,0xf0000000)==0xfddffc00)
    return gs0,gs1,gs2,gs3,gs4,gp,ga,cos_ok,f7_ok
def main():
    gs0,gs1,gs2,gs3,gs4,gp,ga,cos_ok,f7_ok=static_kats()
    trs=json.loads(sys.stdin.read()).get("trials",[]);out=[]
    for t in trs:
        ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
        ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV)
        rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
        bad=int(not ro)+int(gts!=74624)+int((gs0,gs1,gs2,gs3,gs4)!=(110,72,106,80,428))+int(gp!=411)+int(ga!=217)+int(not cos_ok)+int(not f7_ok)
        obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs0,"g_s1":gs1,"g_s2":gs2,"g_s3":gs3,"g_s4":gs4,"g_pop64":gp,"g_add3x_u64":ga,"w15_coset_ok":cos_ok,"f7_k26_k28_ok":f7_ok,"turboshake128_rfc_ok":ro,"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
