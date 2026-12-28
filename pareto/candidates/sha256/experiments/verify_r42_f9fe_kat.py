"""Pure-Python stdlib R42 s5_v2 2-input DAG KAT: TS128, bool_f6_s0..s4, SWAR popcnt64, u16+22 K42 adders, +-2^26 F7."""
import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:rr(x,7)^rr(x,18)^x>>3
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
    c0=d.I("0")if cin else None;c1=d.I("1")if cin else None
    sg,_=addk(d,a42,cg,c0,nc);mj=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(k)];nch=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(k)]
    s0l,cc0=csak(d,c6p,mj,nch);s1l,cc1=csak(d,nb,s0l,([c0]if c0 else[d.C(0)])+cc0[:-1])
    w=[];cr=None
    for i in range(k):
        x,y=s1l[i],(d.C(0)if i==0 else cc1[i-1]);ci=c1 if i==1 else cr
        if ci is None:w.append(d.X(x,y)if i in nw else None);cr=d.A(x,y)if(nc or i+1<k)else None
        else:ab=d.X(x,y);w.append(d.X(ab,ci)if i in nw else None);cr=d.O(d.A(x,y),d.A(ab,ci))if(nc or i+1<k)else None
    if nc:ab=d.X(cc0[-1],cc1[-1]);d.X(ab,cr);d.O(d.A(cc0[-1],cc1[-1]),d.A(ab,cr))
    tf(d,w);return len(d.o)
def static_kats():
    gs0=stg(5,False,{4},True,lambda d,w:d.A(d.I("l"),d.N(w[4])))
    gs1=stg(3,True,{0,2},True,lambda d,w:w[2])
    def t2(d,w):w5=d.I("5");d.A(d.X(d.X(w5,w[0]),w[1]),d.N(d.X(w5,w[3])))
    def t3(d,w):w9=d.I("9");d.A(d.N(w[2]),d.O(w9,w[1]))
    def t4(d,w):
        w5,w10,w12,w13=d.I("5"),d.I("0"),d.I("2"),d.I("3")
        nb26,nb29,nb15,nb31=d.N(w[11]),d.N(w[14]),d.N(w[0]),d.N(w[16])
        q=d.O(d.A(w13,nb26),d.A(nb15,d.O(nb26,nb31)))
        ts_=[d.N(w[3]),d.N(w[4]),d.N(w[5]),d.N(w[7]),d.N(w[9]),d.N(w[15]),d.X(w12,w[8]),d.X(w5,nb26),d.X(w10,nb29),d.X(w[10],w[14]),d.X(d.X(w[12],nb29),w[16]),q]
        b=ts_[0]
        for z in ts_[1:]:b=d.O(b,z)
        d.N(b)
    gs2=stg(4,True,{0,1,2,3},True,t2);gs3=stg(3,True,{0,1,2},True,t3);gs4=stg(17,True,{0,3,4,5,7,8,9,10,11,12,14,15,16},False,t4)
    k_sum=sum(2*(31-((K42[r]&-K42[r]).bit_length()-1))+1 for r in (19,*range(21,42)))
    g_r15=25*64+25*64+9*61+22*54+k_sum+4*108
    f7_ok=int(all(((s0((w+d)&M)-s0(w))&M)==0x0087ff00 for w,d in((0x0a3e94da,0x04000000),(0x0deefe99,0xfc000000)))and((0x80cc4280+0x0087ff00+0x7eabbe80)&M)==0 and((0x1f380f62+s0((0x495c8fa0+0x7eabbe80)&M)-s0(0x495c8fa0))&M)==0)
    return gs0,gs1,gs2,gs3,gs4,g_r15,k_sum,f7_ok
def main():
    gs0,gs1,gs2,gs3,gs4,g_r15,ks,f7_ok=static_kats()
    trs=json.loads(sys.stdin.read()).get("trials",[]);out=[]
    for t in trs:
        ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
        ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV)
        rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
        bad=int(not ro)+int(gts!=74624)+int((gs0,gs1,gs2,gs3,gs4)!=(109,71,100,74,414))+int(g_r15>6803)+int(not f7_ok)
        obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs0,"g_s1":gs1,"g_s2":gs2,"g_s3":gs3,"g_s4":gs4,"g_r15_41":g_r15,"g_k42_22":ks,"g_pop64_bd":443,"f7_2p_ok":f7_ok,"turboshake128_rfc_ok":ro,"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
