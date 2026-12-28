"""Pure-Python stdlib R42 s6 H7: 2^15/2^16 exact S0_def4..S4c_t rates, c6p/ncb/cs<=7, Dadda128, live draws+Wilson999, Cheb."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;IV0=int((2**0.5%1)*(1<<32))
def s0_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p):
  sl=(a42&15)+(cg&15);sc4=(sl>>4)&1;s4b=((a42>>4)^(cg>>4)^sc4)&1
  mj=(mb^(mx&a3))&31;m4b=(mj>>4)&1;nl=(ncb^(cx&sl))&15;n4b=((ncb>>4)^((cx>>4)&s4b))&1
  wl=(c6p&15)+(nb&15)+(mj&15)+nl;c0=(wl>>4)&1;c1=(wl>>5)&1
  return sc4,c0,c1,m4b,n4b,(((c6p>>4)^(nb>>4)^m4b^n4b^c0)&1)^1
def s1_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,sc4,co0,co1,mj4,nc4):
  sg=((a42>>4)&15)+((cg>>4)&15)+sc4;mj=mj4|((((mb>>5)^((mx>>5)&(a3>>5)))&7)<<1)
  nc=nc4|((((ncb>>5)^((cx>>5)&(sg>>1)))&7)<<1);w=((c6p>>4)&15)+((nb>>4)&15)+mj+nc+co0+(co1<<1)
  return((sg>>4)|((w>>4)<<1)),(w>>1)&1,(w>>3)&1
def s2_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5):
  sg=((a42>>8)&15)+((cg>>8)&15)+(cs&1);mj=((mb>>8)^((mx>>8)&(a3>>8)))&15;nc=((ncb>>8)^((cx>>8)&sg))&15
  w=((c6p>>8)&15)+((nb>>8)&15)+mj+nc+(cs>>1);w8,w9,w11=w&1,(w>>1)&1,(w>>3)&1
  return((sg>>4)|((w>>4)<<1)),w9,(w>>2)&1,((w5^w8^w9)&1)&((w5^w11)^1)&(w8|w9)
def s3_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w9):
  sg=((a42>>12)&7)+((cg>>12)&7)+(cs&1);mj=((mb>>12)^((mx>>12)&(a3>>12)))&7;nc=((ncb>>12)^((cx>>12)&sg))&7
  w=((c6p>>12)&7)+((nb>>12)&7)+mj+nc+(cs>>1);w13,w14=(w>>1)&1,(w>>2)&1
  return((sg>>3)|((w>>3)<<1)),w&1,w13,(w14^1)&(w9|w13)&((w5&w13)^1)
def s4a_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5):
  sg=((a42>>15)&63)+((cg>>15)&63)+(cs&1);mj=((mb>>15)^((mx>>15)&(a3>>15)))&63;nc=((ncb>>15)^((cx>>15)&sg))&63
  w=((c6p>>15)&63)+((nb>>15)&63)+mj+nc+(cs>>1);w15=w&1
  return((sg>>6)|((w>>6)<<1)),w15,((w>>3)&1)&((w>>4)&1)&((w>>5)&1)&((w5&(w15^1))^1)
def s4b_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w12):
  sg=((a42>>21)&15)+((cg>>21)&15)+(cs&1);mj=((mb>>21)^((mx>>21)&(a3>>21)))&15;nc=((ncb>>21)^((cx>>21)&sg))&15
  w=((c6p>>21)&15)+((nb>>21)&15)+mj+nc+(cs>>1)
  return((sg>>4)|((w>>4)<<1)),((w>>1)&1)&((w>>3)&1)&((w12^((w>>2)&1))^1)
def s4c_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w10,w15):
  sg=(a42>>25)+(cg>>25)+(cs&1);mj=(mb>>25)^((mx>>25)&(a3>>25));nc=(ncb>>25)^((cx>>25)&sg)
  w=(c6p>>25)+(nb>>25)+mj+nc+(cs>>1);nb26=((w>>1)&1)^1;nb29=((w>>4)&1)^1;nb15=w15^1;nb31=((w>>6)&1)^1
  return(((w>>5)^1)|(w5^nb26)|(w10^nb29)|((w&1)^(w>>4))|(((w>>2)&1)^nb29^((w>>6)&1))|(nb15&nb31)&1)&1^1
def _fa(a,b,c):t=a^b;return t^c,(a&b)|(t&c)
def pop128_wp(lo,hi):
  s0,c0=_fa(lo&0x3ffffffffff,((lo>>42)|(hi<<22))&0x3ffffffffff,(hi>>20)&0x3ffffffffff);s0|=(hi>>62)<<42
  s1,c1=_fa(s0&0x3fff,(s0>>14)&0x3fff,(s0>>28)&0x3fff);s1|=(s0>>42)<<14
  s2,c2=_fa(s1&31,(s1>>5)&31,(s1>>10)&31);s2|=(s1>>15)<<5
  s3,c3=_fa(s2&3,(s2>>2)&3,(s2>>4)&3);b0,c4=(s3^(s3>>1))&1,(s3&(s3>>1))&1
  w=c0|(c1<<42)|(c2<<56)|(c3<<61)|(c4<<63)
  s0,c0=_fa(w&0x1fffff,(w>>21)&0x1fffff,(w>>42)&0x1fffff);s0|=(w>>63)<<21
  s1,c1=_fa(s0&127,(s0>>7)&127,(s0>>14)&127);s1|=(s0>>21)<<7
  s2,c2=_fa(s1&3,(s1>>2)&3,(s1>>4)&3);s2|=(s1>>6)<<2;s3,c3=_fa(s2&1,(s2>>1)&1,(s2>>2)&1)
  b1,c4=(s3^((s2>>3)&1))&1,(s3&(s2>>3))&1;w=c0|(c1<<21)|(c2<<28)|(c3<<30)|(c4<<31)
  s0,c0=_fa(w&1023,(w>>10)&1023,(w>>20)&1023);s0|=(w>>30)<<10;s1,c1=_fa(s0&15,(s0>>4)&15,(s0>>8)&15)
  s2,c2=_fa(s1&1,(s1>>1)&1,(s1>>2)&1);b2,c3=(s2^((s1>>3)&1))&1,(s2&(s1>>3))&1;w=c0|(c1<<10)|(c2<<14)|(c3<<15)
  s0,c0=_fa(w&31,(w>>5)&31,(w>>10)&31);s0|=(w>>15)<<5;s1,c1=_fa(s0&3,(s0>>2)&3,(s0>>4)&3)
  b3,c2=(s1^(s1>>1))&1,(s1&(s1>>1))&1;w=c0|(c1<<5)|(c2<<7)
  s0,c0=_fa(w&3,(w>>2)&3,(w>>4)&3);s0|=(w>>6)<<2;s1,c1=_fa(s0&1,(s0>>1)&1,(s0>>2)&1)
  b4,c2=(s1^((s0>>3)&1))&1,(s1&(s0>>3))&1;w=c0|(c1<<2)|(c2<<3)
  s0,c0=_fa(w&1,(w>>1)&1,(w>>2)&1);b5,c1=(s0^((w>>3)&1))&1,(s0&(w>>3))&1
  return b0|(b1<<1)|(b2<<2)|(b3<<3)|(b4<<4)|(b5<<5)|((c0^c1)<<6)|((c0&c1)<<7)
def staged_check(a3,b42,a42,cg,mb,mx,cb,cx,c6):
  nb=(~b42)&M;ncb=(~cb)&M;c6p=(c6+2)&M
  sc4,co0,co1,mj4,nc4,p0=s0_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p)
  cs1,w5,p1=s1_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,sc4,co0,co1,mj4,nc4)
  cs2,w9,w10,p2=s2_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs1,w5)
  cs3,w12,w13,p3=s3_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs2,w5,w9)
  cs4a,w15,p4a=s4a_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs3,w5)
  cs4b,p4b=s4b_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs4a,w12)
  p4c=s4c_fn(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs4b,w5,w10,w15)
  return p0,p1,p2,p3,p4a,p4b,p4c,int(cs1>7 or cs2>7 or cs3>7 or cs4a>7 or cs4b>7)
def exact_rates():
  n1=n2=n3=n4a=ovf=0
  for w in range(32768):
    sc4,co0,co1,mj4,nc4,p0=s0_fn(0,0,0,0,0,0,0,0,w)
    if p0:
      n1+=1;cs1,w5,p1=s1_fn(0,0,0,0,0,0,0,0,w,sc4,co0,co1,mj4,nc4);ovf+=int(cs1>7)
      if p1:
        n2+=1;cs2,w9,w10,p2=s2_fn(0,0,0,0,0,0,0,0,w,cs1,w5);ovf+=int(cs2>7)
        if p2:
          n3+=1;cs3,w12,w13,p3=s3_fn(0,0,0,0,0,0,0,0,w,cs2,w5,w9);ovf+=int(cs3>7)
          if p3:n4a+=1
  n4b=n3t=0
  for x in range(256):
   w5,w8,w9,w13,w15,w18,w19,w20=[(x>>b)&1 for b in range(8)]
   if(w5^w8^w9)&(w8|w9)&(w9|w13)&((w5&w13)^1):
    n3t+=1;n4b+=w18&w19&w20&((w5&(w15^1))^1)
  p4b=(n4a/32768.0)*(n4b/n3t)
  return n1/32768.0,n2/32768.0,n3/32768.0,n4a/32768.0,p4b,p4b/8.0,ovf
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wucb(k,n):
  z=3.090232;p=k/float(n);z2=z*z;d=1.0+z2/n
  return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/d)
def run_draws(sb,ti,nsub,ndr):
  MM=128;s1=s2=s3=s4a=sh=td=dh=mis=ovf=pbad=0
  for si in range(nsub):
    k=H.sha256(sb+b"r42-s6-h7"+S.pack(">QQ",ti,si)).digest()
    K=124 if(ti==0 and si==0)else 1+((ti+si)%MM);lv=(1<<K)-1;cores=[D(k,i)for i in range(K)]
    for j in range(ndr):
      sw=D(k,200+(j>>2));b42,a42=sw[j&3],sw[(j&3)+4];a3=(a42+IV0)&M;m1=m2=m3=m4a=mh=0
      for ci in range(K):
        c=cores[ci];p0,p1,p2,p3,p4a,p4b,p4c,ov=staged_check(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5]);ovf+=ov
        if p0:
          m1|=1<<ci
          if p1:
            m2|=1<<ci
            if p2:
              m3|=1<<ci
              if p3:
                m4a|=1<<ci
                if p4a&p4b&p4c:mh|=1<<ci
        sg=(a42+c[0])&M;w=(c[5]-b42+(c[1]^(c[2]&a3))-(c[3]^(c[4]&sg)))&M
        nb26=((w>>26)&1)^1;nb29=((w>>29)&1)^1;nb9=((w>>9)&1)^1;nb13=((w>>13)&1)^1;nb15=((w>>15)&1)^1;nb31=((w>>31)&1)^1
        q=(nb9&nb13)|(((w>>13)&1)&nb26)|(nb15&(nb26|nb31))
        b=((w>>4)&1)|(((w>>7)&1)^1)|((w>>14)&1)|(((w>>18)&1)^1)|(((w>>19)&1)^1)|(((w>>20)&1)^1)|(((w>>22)&1)^1)|(((w>>24)&1)^1)|(((w>>30)&1)^1)
        b|=(((w>>12)&1)^((w>>23)&1))|(((w>>5)&1)^nb26)|(((w>>11)&1)^nb26)|(((w>>10)&1)^nb29)|(((w>>25)&1)^((w>>29)&1))|(((w>>8)&1)^((w>>9)&1)^((w>>26)&1))|(((w>>27)&1)^nb29^((w>>31)&1))|q
        if(p0&p1&p2&p3&p4a&p4b&p4c)!=(b^1):mis+=1
      if(ti==0 or(ti&7)==0):
       c1,c2,c3=pop128_wp(m1&Q,m1>>64),pop128_wp(m2&Q,m2>>64),pop128_wp(m3&Q,m3>>64)
       if(c1,c2,c3)!=(m1.bit_count(),m2.bit_count(),m3.bit_count()):pbad+=1
      else:c1,c2,c3=m1.bit_count(),m2.bit_count(),m3.bit_count()
      s1+=c1;s2+=c2;s3+=c3;s4a+=m4a.bit_count();sh+=(mh&lv).bit_count();td+=K
      for i in range(K,MM):dh+=((mh&lv)>>i)&1
  return s1,s2,s3,s4a,sh,td,dh,mis,ovf,pbad
def main():
  p1,p2,p3,p4a,p4b,p4c,ov0=exact_rates();ps=(p1,p2,p3,p4a,p4b,p4c)
  MM=128.0;MD=float(1<<34);fcs=(1.02,1.03,1.06,1.12,1.35,2.00)
  mus=[p*MM*MD for p in ps];caps=[math.ceil(m*f)for m,f in zip(mus,fcs)]
  chs=[(MM*m)/((c-m)**2)for m,c in zip(mus,caps)]
  muw=MM*MD*(22528.0/4294967296.0);chw=(MM*muw)/((82000000.0-muw)**2)
  muf=MM*MD*(18112.0/4294967296.0)*(286343168.0/4294967296.0);chf=(MM*muf)/((7500000.0-muf)**2);chsum=sum(chs)+chw+chf
  trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];g1=g2=g3=g4=gh=gd=gdh=gmis=gov=gpbad=0
  for tr in trs:
    ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
    r=run_draws(sb,ti,4 if ti==0 else 1,64 if ti==0 else 4)
    g1+=r[0];g2+=r[1];g3+=r[2];g4+=r[3];gh+=r[4];gd+=r[5];gdh+=r[6];gmis+=r[7];gov+=r[8]+ov0;gpbad+=r[9];rows.append((ti,r))
  ok_u=int(all(p<=wucb(g,max(gd,1))for p,g in zip((p1,p2,p3,p4a),(g1,g2,g3,g4)))and(22528.0/4294967296.0)<=wucb(gh,max(gd,1)))
  out=[]
  for ti,r in rows:
    if ti==0:
      obs={"p_s1":p1,"p_s2":p2,"p_s3":p3,"p_s4a":p4a,"p_s4b":round(p4b,8),"p_s4c":round(p4c,8),"s04_mis":gmis,"cs_ovf":gov,"pop_bad":gpbad,"pooled_draws":gd,"model_le_ucb999":ok_u,"dummy_slot_hits":gdh,"cheb_sum":round(chsum,10),"h7_overflow_ok":int((p1,p2,p3,p4a)==(0.5,0.25,3/64,1/64)and gmis==0 and gov==0 and gpbad==0 and gdh==0 and ok_u and chsum<=5e-6)}
    else:
      obs={"draws":r[5],"s1_hits":r[0],"s4a_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7],"complete":1}
    out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
  sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
