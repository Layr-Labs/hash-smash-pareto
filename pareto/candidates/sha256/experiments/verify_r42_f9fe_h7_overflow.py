"""Pure-Python stdlib R42 K2(b=4)x2w H7 check: exact 2^15 p_S0..S4 enum, 4-branch S0..S4, popcnt64, u64 add, UCB999, Cheb."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;IV0=int((2**0.5%1)*(1<<32))
FV=((0x415c0080,0x00000000),(0x41540090,0x00080010))
def pop64(x):
    x=(x-((x>>1)&0x5555555555555555))&Q
    x=((x&0x3333333333333333)+((x>>2)&0x3333333333333333))&Q
    x=((x+(x>>4))&0x0f0f0f0f0f0f0f0f)&Q
    x=(x+(x>>8))&Q;x=(x+(x>>16))&Q;x=(x+(x>>32))&Q;return x&0x7f
def add_u64_u8(a,v):return(a+(v&0x1ff))&Q
def f6_s0(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,f4):
    sg=(a42&31)+(cg&31);mj=(mb^(mx&a3))&31;nc=(ncb^(cx&sg))&31;w=(c6p&31)+(nb&31)+mj+nc
    return(((w>>4)^f4)&1)^1,(sg>>5)|((w>>5)<<1)
def f6_s1(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,d6):
    sg=((a42>>5)&7)+((cg>>5)&7)+(cs&1);mj=((mb>>5)^((mx>>5)&(a3>>5)))&7;nc=((ncb>>5)^((cx>>5)&sg))&7
    w=((c6p>>5)&7)+((nb>>5)&7)+mj+nc+(cs>>1);return((w>>2)^d6)&1,(sg>>3)|((w>>3)<<1),w&1
def f6_s2(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,d6):
    sg=((a42>>8)&15)+((cg>>8)&15)+(cs&1);mj=((mb>>8)^((mx>>8)&(a3>>8)))&15;nc=((ncb>>8)^((cx>>8)&sg))&15
    w=((c6p>>8)&15)+((nb>>8)&15)+mj+nc+(cs>>1);w8,w9,w11=w&1,(w>>1)&1,(w>>3)&1
    ok=(w5^(w8&(d6^1))^w9)&((w5^w11^d6)^1)&((w8^d6)|(w9^d6))
    return ok&1,(sg>>4)|((w>>4)<<1),w9,(w>>2)&1
def f6_s3(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w9,d6):
    sg=((a42>>12)&7)+((cg>>12)&7)+(cs&1);mj=((mb>>12)^((mx>>12)&(a3>>12)))&7;nc=((ncb>>12)^((cx>>12)&sg))&7
    w=((c6p>>12)&7)+((nb>>12)&7)+mj+nc+(cs>>1);w13,w14=(w>>1)&1,(w>>2)&1
    mx95=w9^(d6&(w9^w5));ex=((d6^1)&w5&w13)^1
    return((w14^1)&(mx95|w13)&ex)&1,(sg>>3)|((w>>3)<<1),w&1,w13
def f6_s4(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w10,w12,w13,f4,d6):
    sg=(a42>>15)+(cg>>15)+(cs&1);mj=(mb>>15)^((mx>>15)&(a3>>15));nc=(ncb>>15)^((cx>>15)&sg)
    w=(c6p>>15)+(nb>>15)+mj+nc+(cs>>1);nd6=d6^1;f19=nd6^f4
    b=(((w>>3)&1)^nd6)|(((w>>4)&1)^f19)|(((w>>5)&1)^nd6)|(((w>>7)&1)^nd6)|(((w>>9)&1)^nd6)|(((w>>15)&1)^nd6)
    b|=(w12^((w>>8)&1)^d6)|(w5^((w>>11)&1)^nd6)|(w10^((w>>10)&1)^1)|(w10^((w>>14)&1)^nd6)
    b|=(((w>>12)&1)^((w>>14)&1)^((w>>16)&1)^f19)|((w13^d6)&(((w>>11)&1)^1))|(((w&1)^1)&((((w>>11)&1)^f19)|(((w>>16)&1)^f19)))
    return(b&1)^1
def chk_s04(a3,b42,a42,cg,mb,mx,cb,cx,c6,f4,d6):
    nb=(~b42)&M;ncb=(~cb)&M;c6p=(c6+2)&M
    p0,c0=f6_s0(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,f4)
    if not p0:return 0,0,c0<=7
    p1,c1,w5=f6_s1(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,c0,d6)
    if not p1:return 1,0,c0<=7 and c1<=7
    p2,c2,w9,w10=f6_s2(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,c1,w5,d6)
    if not p2:return 2,0,c0<=7 and c1<=7 and c2<=7
    p3,c3,w12,w13=f6_s3(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,c2,w5,w9,d6)
    if not p3:return 3,0,c0<=7 and c1<=7 and c2<=7 and c3<=7
    return 4,f6_s4(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,c3,w5,w10,w12,w13,f4,d6),c0<=7 and c1<=7 and c2<=7 and c3<=7
def chk_lin(w,f4,d6):
    nd6=d6^1;f19=nd6^f4;g=lambda i:(w>>i)&1
    b=(g(4)^f4)|(g(7)^nd6)|g(14)|(g(18)^nd6)|(g(19)^f19)|(g(20)^nd6)|(g(22)^nd6)|(g(24)^nd6)|(g(30)^nd6)
    b|=(g(12)^g(23)^d6)|(g(5)^g(26)^nd6)|(g(10)^g(25)^1)|(g(10)^g(29)^nd6)|(g(27)^g(29)^g(31)^f19)
    b|=((g(5)^(g(8)&nd6)^g(9))^1)|(g(5)^g(11)^d6^1)|(((g(8)^d6)|(g(9)^d6))^1)
    b|=(((g(9)^(d6&(g(9)^g(5))))|g(13))^1)|(nd6&g(5)&g(13))|((g(13)^d6)&(g(26)^1))|((g(15)^1)&((g(26)^f19)|(g(31)^f19)))
    return(b&1)^1
def exact_2p15():
    ok=1;ovf=0
    for f4 in(0,1):
        for d6 in(0,1):
            n1=n2=n3=n4=0
            for w in range(32768):
                p0,c0=f6_s0(0,0,0,0,0,0,0,0,w,f4)
                if c0>7:ovf+=1
                if p0:
                    n1+=1;p1,c1,w5=f6_s1(0,0,0,0,0,0,0,0,w,c0,d6)
                    if c1>7:ovf+=1
                    if p1:
                        n2+=1;p2,c2,w9,w10=f6_s2(0,0,0,0,0,0,0,0,w,c1,w5,d6)
                        if c2>7:ovf+=1
                        if p2:
                            n3+=1;p3,c3,w12,w13=f6_s3(0,0,0,0,0,0,0,0,w,c2,w5,w9,d6)
                            if c3>7:ovf+=1
                            if p3:n4+=1
            ok&=int((n1,n2,n3,n4)==(16384,8192,1536,640 if d6 else 512))
    return int(ok and ovf==0),ovf
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wucb(k,n):
    z=3.090232;p=k/float(n);z2=z*z;d=1.0+z2/n
    return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/d)
def exact_eq_check(sb):
    mis=ovf=pbad=0
    for br in range(4):
        f4,d6=br>>1,br&1;k=H.sha256(sb+b"s04-eq"+bytes([br])).digest()
        for j in range(1024):
            a=D(k,j);a3=(a[0]+IV0)&M;b42,a42,cg,mb,mx,cb,cx,c6=a[1],a[2],a[3],a[4],a[5],a[6],a[7],(j*0x9e3779b9+FV[f4][d6])&M
            sg=(a42+cg)&M;w=(c6-b42+(mb^(mx&a3))-(cb^(cx&sg)))&M
            _,ok,ck=chk_s04(a3,b42,a42,cg,mb,mx,cb,cx,c6,f4,d6)
            mis+=int(ok!=chk_lin(w,f4,d6));ovf+=int(not ck)
        wt=FV[f4][d6];a3=0x12345678;b42=0x9abcdef0;a42=0x55aa33cc;cg=0x31415926;mb=0x11112222;mx=0x33334444;cb=0x55556666;cx=0x77778888
        c6=(wt+b42-(mb^(mx&a3))+(cb^(cx&((a42+cg)&M))))&M
        _,ok,ck=chk_s04(a3,b42,a42,cg,mb,mx,cb,cx,c6,f4,d6)
        mis+=int(ok!=chk_lin(wt,f4,d6));ovf+=int(not ck)
    for x in(0,Q,0x5555555555555555,0xAAAAAAAAAAAAAAAA):pbad+=int(pop64(x)!=bin(x).count("1"))
    for j in range(256):
        u=S.unpack("<Q",H.sha256(sb+S.pack("<I",j)).digest()[:8])[0]
        pbad+=int(pop64(u)!=bin(u).count("1"))+int(add_u64_u8(u,j&191)!=(u+(j&191))&Q)
    return mis,ovf,pbad
def main():
    MM=192;MAC=float(1<<34);ch=lambda p,c:(MM*(p*MM*MAC))/((c-p*MM*MAC)**2)
    cs1=ch(0.5,1682252790498);cs2=ch(0.25,849372732457);cs3=ch(3.0/64.0,163895952016);cs4=ch(5.0/256.0,70866960384)
    cw7=ch(28672.0/4294967296.0,126000000.0);cf67=ch((18112.0*286392320.0)/(4294967296.0**2),11500000.0);csum=cs1+cs2+cs3+cs4+cw7+cf67
    trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[]
    gd=gdh=gs1=gs2=gs3=gs4=gsh=gd1=gs41=mis=ovf=pbad=e215=eovf=0;ggok=1
    for tr in trs:
        ti=int(tr.get("trial",0));sb=bytes.fromhex(str(tr["seed"]))
        if ti==0:
            mis,ovf,pbad=exact_eq_check(sb);e215,eovf=exact_2p15();ovf+=eovf
        K=186 if ti==0 else 1+(ti%MM);lv=(1<<K)-1;ndr=64 if ti==0 else 4;h=dh=s1=s2=s3=s4=d1=s41=0
        k=H.sha256(sb+b"k2b4-h7"+S.pack(">Q",ti)).digest();cores=[D(k,i)for i in range(K)]
        for j in range(ndr):
            sw=D(k,200+j);a3=(sw[0]+IV0)&M;b42,a42=sw[1],sw[2];hm=0
            for ci in range(K):
                c=cores[ci];d6=ci&1;st,ok,_=chk_s04(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5],(ci>>1)&1,d6)
                if d6:d1+=1
                if st>=1:s1+=1
                if st>=2:s2+=1
                if st>=3:s3+=1
                if st>=4:
                    s4+=1
                    if d6:s41+=1
                if ok:hm|=1<<ci
            hit=hm&lv;h+=pop64(hit)
            for ci in range(K,MM):dh+=(hit>>ci)&1
        gd+=ndr*K;gdh+=dh;gs1+=s1;gs2+=s2;gs3+=s3;gs4+=s4;gsh+=h;gd1+=d1;gs41+=s41;ggok&=(dh==0)
        rows.append((ti,ndr*K,h,dh))
    mucb=int(0.5<=wucb(gs1,gd) and 0.25<=wucb(gs2,gd) and 3.0/64.0<=wucb(gs3,gd) and 9.0/512.0<=wucb(gs4,gd) and 5.0/256.0<=wucb(gs41,gd1) and 28672.0/4294967296.0<=wucb(gsh,gd))
    out=[]
    for ti,dr,h,dh in rows:
        if ti==0:
            obs={"s04_mis":mis,"cs_ovf":ovf,"pop_add_bad":pbad,"exact_2p15_ok":e215,"p_s4_b3":5.0/256.0,"pooled_core_draws":gd,"dummy_slot_hits":gdh,"model_le_ucb999":mucb,"cheb_s1":round(cs1,10),"cheb_s2":round(cs2,10),"cheb_s3":round(cs3,10),"cheb_s4":round(cs4,10),"cheb_w7":round(cw7,10),"cheb_f67":round(cf67,10),"cheb_sum":round(csum,10),"h7_overflow_ok":int(ggok and mis==0 and ovf==0 and pbad==0 and e215==1 and mucb==1 and csum<=8e-5)}
        else:
            obs={"draws":dr,"hits":h,"dummy_slot_hits":dh,"guard_ok":int(dh==0),"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
