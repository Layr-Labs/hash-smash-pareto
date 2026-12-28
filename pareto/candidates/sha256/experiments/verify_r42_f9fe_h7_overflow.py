"""Pure-Python stdlib R42 s5_v2 H7: 2^15 bool_f6_s0..s4 exact p_S1..S4, c6p/ncb/cs<=7, popcnt64, live draws+Wilson999, Cheb."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;IV0=int((2**0.5%1)*(1<<32))
def s0_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p):
    sg=(a42&31)+(cg&31);mj=(mb^(mx&a3))&31;nc=(ncb^(cx&sg))&31
    w=(c6p&31)+(nb&31)+mj+nc;return((sg>>5)|((w>>5)<<1)),(((w>>4)&1)^1)
def s1_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs):
    sg=((a42>>5)&7)+((cg>>5)&7)+(cs&1);mj=((mb>>5)^((mx>>5)&(a3>>5)))&7;nc=((ncb>>5)^((cx>>5)&sg))&7
    w=((c6p>>5)&7)+((nb>>5)&7)+mj+nc+(cs>>1);return((sg>>3)|((w>>3)<<1)),(w&1),((w>>2)&1)
def s2_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5):
    sg=((a42>>8)&15)+((cg>>8)&15)+(cs&1);mj=((mb>>8)^((mx>>8)&(a3>>8)))&15;nc=((ncb>>8)^((cx>>8)&sg))&15
    w=((c6p>>8)&15)+((nb>>8)&15)+mj+nc+(cs>>1);w8,w9,w11=w&1,(w>>1)&1,(w>>3)&1
    return((sg>>4)|((w>>4)<<1)),w9,((w>>2)&1),(((w5^w8^w9)&1)&((w5^w11)^1))
def s3_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w9):
    sg=((a42>>12)&7)+((cg>>12)&7)+(cs&1);mj=((mb>>12)^((mx>>12)&(a3>>12)))&7;nc=((ncb>>12)^((cx>>12)&sg))&7
    w=((c6p>>12)&7)+((nb>>12)&7)+mj+nc+(cs>>1);w13,w14=(w>>1)&1,(w>>2)&1
    return((sg>>3)|((w>>3)<<1)),(w&1),w13,((w14^1)&((w9|w13)&1))
def s4_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w10,w12,w13):
    sg=(a42>>15)+(cg>>15)+(cs&1);mj=(mb>>15)^((mx>>15)&(a3>>15));nc=(ncb>>15)^((cx>>15)&sg)
    w=(c6p>>15)+(nb>>15)+mj+nc+(cs>>1)
    nb26=((w>>11)&1)^1;nb29=((w>>14)&1)^1;nb15=(w&1)^1;nb31=((w>>16)&1)^1
    q=(w13&nb26)|(nb15&(nb26|nb31))
    b=((w>>3)^1)|((w>>4)^1)|((w>>5)^1)|((w>>7)^1)|((w>>9)^1)|((w>>15)^1)|(w12^(w>>8))|(w5^nb26)|(w10^nb29)|((w>>10)^(w>>14))|((w>>12)^nb29^(w>>16))|q
    return(b&1)^1
def pop64_exact(x):
    x=x-((x>>1)&0x5555555555555555)
    x=(x&0x3333333333333333)+((x>>2)&0x3333333333333333)
    x=(x+(x>>4))&0x0f0f0f0f0f0f0f0f
    x=(x+(x>>8))&Q;x=(x+(x>>16))&Q;x=(x+(x>>32))&Q;return x&0x7f
def staged_check(a3,b42,a42,cg,mb,mx,cb,cx,c6):
    nb=(~b42)&M;ncb=(~cb)&M;c6p=(c6+2)&M
    cs0,p0=s0_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p)
    cs1,w5,p1=s1_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs0)
    cs2,w9,w10,p2=s2_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs1,w5)
    cs3,w12,w13,p3=s3_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs2,w9)
    p4=s4_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs3,w5,w10,w12,w13)
    return p0,p1,p2,p3,p4,int(cs0>7 or cs1>7 or cs2>7 or cs3>7)
def exact_2p15():
    n1=n2=n3=n4=ovf=0
    for w in range(32768):
        cs0,p0=s0_fn(0,0,0,0,0,0,0,0,w)
        if cs0>7:ovf+=1
        if p0:
            n1+=1;cs1,w5,p1=s1_fn(0,0,0,0,0,0,0,0,w,cs0)
            if cs1>7:ovf+=1
            if p1:
                n2+=1;cs2,w9,w10,p2=s2_fn(0,0,0,0,0,0,0,0,w,cs1,w5)
                if cs2>7:ovf+=1
                if p2:
                    n3+=1;cs3,w12,w13,p3=s3_fn(0,0,0,0,0,0,0,0,w,cs2,w9)
                    if cs3>7:ovf+=1
                    if p3:n4+=1
    return n1,n2,n3,n4,ovf
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wucb(k,n):
    z=3.090232;p=k/float(n);z2=z*z;d=1.0+z2/n
    return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/d)
def run_draws(sb,ti,nsub,ndr):
    MM=128;s1=s2=s3=s4=sh=td=dh=mis=ovf=pbad=0
    for si in range(nsub):
        k=H.sha256(sb+b"r42-s5v2-h7"+S.pack(">QQ",ti,si)).digest()
        K=124 if(ti==0 and si==0)else 1+((ti+si)%MM);lv=(1<<K)-1
        cores=[D(k,i)for i in range(K)]
        for j in range(ndr):
            sw=D(k,200+(j>>2));b42,a42=sw[j&3],sw[(j&3)+4];a3=(a42+IV0)&M
            m1=m2=m3=m4=mh=0
            for ci in range(K):
                c=cores[ci];p0,p1,p2,p3,p4,ov=staged_check(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5]);ovf+=ov
                if p0:
                    m1|=1<<ci
                    if p1:
                        m2|=1<<ci
                        if p2:
                            m3|=1<<ci
                            if p3:
                                m4|=1<<ci
                                if p4:mh|=1<<ci
                sg=(a42+c[0])&M;w=(c[5]-b42+(c[1]^(c[2]&a3))-(c[3]^(c[4]&sg)))&M
                nb26=((w>>26)&1)^1;nb29=((w>>29)&1)^1;nb9=((w>>9)&1)^1;nb13=((w>>13)&1)^1;nb15=((w>>15)&1)^1;nb31=((w>>31)&1)^1
                q=(nb9&nb13)|(((w>>13)&1)&nb26)|(nb15&(nb26|nb31))
                b=((w>>4)&1)|(((w>>7)&1)^1)|((w>>14)&1)|(((w>>18)&1)^1)|(((w>>19)&1)^1)|(((w>>20)&1)^1)|(((w>>22)&1)^1)|(((w>>24)&1)^1)|(((w>>30)&1)^1)
                b|=(((w>>12)&1)^((w>>23)&1))|(((w>>5)&1)^nb26)|(((w>>11)&1)^nb26)|(((w>>10)&1)^nb29)|(((w>>25)&1)^((w>>29)&1))|(((w>>8)&1)^((w>>9)&1)^((w>>26)&1))|(((w>>27)&1)^nb29^((w>>31)&1))|q
                if (p0&p1&p2&p3&p4)!=(b^1):mis+=1
            lo1,hi1=m1&Q,m1>>64;lo2,hi2=m2&Q,m2>>64;lo3,hi3=m3&Q,m3>>64;lo4,hi4=m4&Q,m4>>64
            c1,c2,c3,c4=pop64_exact(lo1)+pop64_exact(hi1),pop64_exact(lo2)+pop64_exact(hi2),pop64_exact(lo3)+pop64_exact(hi3),pop64_exact(lo4)+pop64_exact(hi4)
            if(c1,c2,c3,c4)!=(m1.bit_count(),m2.bit_count(),m3.bit_count(),m4.bit_count()):pbad+=1
            s1+=c1;s2+=c2;s3+=c3;s4+=c4;sh+=(mh&lv).bit_count();td+=K
            for i in range(K,MM):dh+=((mh&lv)>>i)&1
    return s1,s2,s3,s4,sh,td,dh,mis,ovf,pbad
def main():
    n1,n2,n3,n4,ov0=exact_2p15()
    ps=(n1/32768.0,n2/32768.0,n3/32768.0,n4/32768.0)
    MM=128.0;MD=float(1<<34);fcs=(1.02,1.03,1.06,1.10)
    mus=[p*MM*MD for p in ps];caps=[math.ceil(m*f)for m,f in zip(mus,fcs)]
    chs=[(MM*m)/((c-m)**2)for m,c in zip(mus,caps)]
    muw=MM*MD*(22528.0/4294967296.0);chw=(MM*muw)/((82000000.0-muw)**2)
    muf=MM*MD*(18112.0/4294967296.0)*(286343168.0/4294967296.0);chf=(MM*muf)/((7500000.0-muf)**2)
    chsum=sum(chs)+chw+chf
    trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];g1=g2=g3=g4=gh=gd=gdh=gmis=gov=gpbad=0
    for tr in trs:
        ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
        r=run_draws(sb,ti,4 if ti==0 else 1,64 if ti==0 else 4)
        g1+=r[0];g2+=r[1];g3+=r[2];g4+=r[3];gh+=r[4];gd+=r[5];gdh+=r[6];gmis+=r[7];gov+=r[8]+ov0;gpbad+=r[9];rows.append((ti,r))
    ok_u=int(all(p<=wucb(g,max(gd,1))for p,g in zip(ps,(g1,g2,g3,g4)))and (22528.0/4294967296.0)<=wucb(gh,max(gd,1)))
    out=[]
    for ti,r in rows:
        if ti==0:
            obs={"p_s1":ps[0],"p_s2":ps[1],"p_s3":ps[2],"p_s4":ps[3],"s04_mis":gmis,"cs_ovf":gov,"pop_bad":gpbad,"pooled_draws":gd,"model_le_ucb999":ok_u,"dummy_slot_hits":gdh,"cheb_s1":round(chs[0],10),"cheb_s2":round(chs[1],10),"cheb_s3":round(chs[2],10),"cheb_s4":round(chs[3],10),"cheb_sum":round(chsum,10),"h7_overflow_ok":int(ps==(0.5,0.25,0.0625,0.0234375)and gmis==0 and gov==0 and gpbad==0 and gdh==0 and ok_u and chsum<=5e-6)}
        else:
            obs={"draws":r[5],"s1_hits":r[0],"s4_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7],"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
