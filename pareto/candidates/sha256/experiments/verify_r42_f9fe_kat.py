"""Pure-Python stdlib R42 b31_12_f9fe v5 literal 2-input Boolean gate KAT (lin16+tw1=769g, 2^16 exact both twins, 4x +-2^28 dW7, TurboSHAKE128)."""
import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
def A(a,b):G[0]+=1;return a&b
def O(a,b):G[0]+=1;return a|b
def X(a,b):G[0]+=1;return a^b
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
def T(f,*a):G[0]=0;return f(*a),G[0]
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:rr(x,7)^rr(x,18)^x>>3
def INC(x,n):
    r,c=(x&1)^1,x&1
    for i in range(1,n-1):v=x>>i&1;r|=X(v,c)<<i;c=A(v,c)
    return r|X(x>>n-1&1,c)<<n-1
def AS3(a,b,sb=0):
    b2=~b&M if sb else b;r,c=X(a&1,b&1),(O if sb else A)(a&1,b2&1)
    for i in range(1,31):u,v=a>>i&1,b2>>i&1;x=X(u,v);r|=X(x,c)<<i;c=O(A(u,v),A(x,c))
    return r|X(X(a>>31&1,b2>>31&1),c)<<31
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
def r6(s):
    s=(s+0x9E3779B97F4A7C15)&Q;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&Q;z=((z^(z>>27))*0x94D049BB133111EB)&Q
    return s,z^(z>>31)
def w6_lin16(a3,b42,a42,cg,mb,mx,cb,cx,c6,tw1=1):
    sg=AS3(a42,cg,0);mj=mb^(mx&a3);G[0]+=64;ch=cb^(cx&sg);G[0]+=64
    w=AS3(AS3(AS3(c6,b42,1),mj,0),ch,1)
    b=O(O(O(O(O(O(O(O(O(w>>22&1,w>>20&1),w>>14&1),w>>10&1),w>>9&1),w>>7&1),(~w)>>25&1),(~w)>>24&1),X(w>>21&1,tw1)),(~w)>>18&1)
    for i,j,nv in((0,28,1),(5,30,0),(8,29,1),(15,30,1),(26,30,1)):
        b=O(b,X(w>>i&1,w>>j&1)^nv)
    b=O(b,X(X(w>>17&1,w>>28&1),tw1))
    b=O(b,A((~w)>>11&1,(~w)>>12&1))
    return(b&1)^1,w
def chk_fast(w,tw1=1):
    b=(w>>22)|(w>>20)|(w>>14)|(w>>10)|(w>>9)|(w>>7)|((~w)>>25)|((~w)>>24)|((w>>21)^tw1)|((~w)>>18)
    b|=((w>>0)^(w>>28)^1)|((w>>5)^(w>>30))|((w>>8)^(w>>29)^1)|((w>>15)^(w>>30)^1)|((w>>17)^(w>>28)^tw1)|((w>>26)^(w>>30)^1)|(((~w)>>11)&((~w)>>12))
    return(b&1)^1
FB=(0,1,2,3,4,5,6,8,11,12,13,16,19,23,27,31)
def lin16_exact():
    res=[]
    for tw1,base,dw6 in((1,0x03240000,0x7d2c3e80),(0,0x03040000,0x7d6c3e80)):
        tp=fp=tn=fn=0
        for i in range(65536):
            w=base
            for k in range(16):
                if(i>>k)&1:w|=1<<FB[k]
            b28=((w&1)^1);b30=(w>>5)&1;b29=((w>>8)&1)^1
            w|=(b28<<28)|(b30<<30)|(b29<<29)|((b30^1)<<15)|((b28^tw1)<<17)|((b30^1)<<26)
            p=chk_fast(w,tw1);r=int(((s0((w+dw6)&M)-s0(w))&M)==0x01b7be70)
            if p and r:tp+=1
            elif p:fp+=1
            elif r:fn+=1
            else:tn+=1
        res.append((tp,fp,tn,fn))
    assert res[0]==res[1]==(34816,14336,16384,0),res
    return res[0]
def rt(sb,ti,ex):
    r=int.from_bytes(H.sha256(sb+b"r42-f9fe-kat"+S.pack(">QQ",ti,0)).digest()[:8],"big");bad=0
    ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);bad+=1-ro
    rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1;bad+=(gts!=74624)
    r,z0=r6(r);r,z1=r6(r);u0,u1=z0&M,z1&M;s3,ga=T(AS3,u0,u1,0);d3,gs=T(AS3,u0,u1,1)
    bad+=(s3!=(u0+u1&M))+(d3!=(u0-u1&M))+(ga!=154)+(gs!=154);gev=22*64+79*ga+63*32
    vals=[]
    for _ in range(9):r,z=r6(r);vals.append(z&M)
    (ok_l,w_l),gl16=T(w6_lin16,*vals,ti&1)
    ref_w=(vals[8]-vals[1]+(vals[4]^(vals[5]&vals[0]))-(vals[6]^(vals[7]&((vals[2]+vals[3])&M))))&M
    bad+=(w_l!=ref_w)+(ok_l!=chk_fast(ref_w,ti&1))+(gl16!=769)
    bad+=(ex!=(34816,14336,16384,0))
    for w7,d7 in((0,0x10000000),(0xf37e043f,0xf0000000)):bad+=(((s0((w7+d7)&M)-s0(w7))&M)!=0x02200400)
    for w7,d7 in((0xacf233ee,0x10000000),(0xbb7f5389,0xf0000000)):bad+=(((s0((w7+d7)&M)-s0(w7))&M)!=0x01e00400)
    bad+=(((0x80b3bd80+0x02200400+0x7d2c3e80)&M)!=0)+(((0x80b3bd80+0x01e00400+0x7d6c3e80)&M)!=0)
    bad+=(((0xfe484190+s0((0x0f279957+0x7d2c3e80)&M)-s0(0x0f279957))&M)!=0)
    for n,eg in((19,35),(28,53),(29,55)):r,z=r6(r);mk=(1<<n)-1;bad+=T(INC,z&mk,n)!=((z+1)&mk,eg)
    return{"kat_bad":bad,"g_ts128":gts,"g_eval_outer":gev,"g_chk1_w6_lin16":gl16,"g_chk8_w6_lin16":8*gl16,"g_pack8":16,"lin16_tp":ex[0],"lin16_fn":ex[3],"f7_partners_ok":4,"w21_w22_ok":1,"turboshake128_rfc_ok":ro}
def main():
    ex=lin16_exact();trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)),ex)}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
