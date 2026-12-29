"""R42 s7f T8 M=255 H7: exact 32-br (T8xk26a) S0..S4c rates, cs<=7, Dadda255, live draws+Wilson999, opt Cheb."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;Q3=Q>>1;IV0=int((2**0.5%1)*(1<<32))
def s0f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p):
 sl=(a42&15)+(cg&15);sc=(sl>>4)&1;s4=((a42>>4)^(cg>>4)^sc)&1;mj=(mb^(mx&a3))&31;m4=mj>>4
 nl=(ncb^(cx&sl))&15;n4=((ncb>>4)^((cx>>4)&s4))&1;wl=(c6p&15)+(nb&15)+(mj&15)+nl;c0=(wl>>4)&1;c1=(wl>>5)&1
 return sc,c0,c1,m4,n4,(((c6p>>4)^(nb>>4)^m4^n4^c0)&1)^1
def s1f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,sc,c0,c1,m4,n4):
 sg=((a42>>4)&15)+((cg>>4)&15)+sc;mj=m4|((((mb>>5)^((mx>>5)&(a3>>5)))&7)<<1);nc=n4|((((ncb>>5)^((cx>>5)&(sg>>1)))&7)<<1)
 w=((c6p>>4)&15)+((nb>>4)&15)+mj+nc+c0+(c1<<1);return(sg>>4)|((w>>4)<<1),(w>>1)&1,((w>>3)&1)^1
def s2f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,b1,f11):
 sg=((a42>>8)&15)+((cg>>8)&15)+(cs&1);mj=((mb>>8)^((mx>>8)&(a3>>8)))&15;nc=((ncb>>8)^((cx>>8)&sg))&15
 w=((c6p>>8)&15)+((nb>>8)&15)+mj+nc+(cs>>1);v,q=w&1,(w>>1)&1
 return(sg>>4)|((w>>4)<<1),v,q,(w>>2)&1,((w5^((w>>3)&1)^f11)^1)&(v|q)&((w5^1)|v)&((v^1)|((w5^q^b1)^1))
def s3f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,v,q,b0,f6):
 sg=((a42>>12)&7)+((cg>>12)&7)+(cs&1);mj=((mb>>12)^((mx>>12)&(a3>>12)))&7;nc=((ncb>>12)^((cx>>12)&sg))&7
 w=((c6p>>12)&7)+((nb>>12)&7)+mj+nc+(cs>>1);return(sg>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&((v^1)|(((w>>1)&1)^q^b0^f6))
def s4af(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5):
 sg=((a42>>15)&63)+((cg>>15)&63)+(cs&1);mj=((mb>>15)^((mx>>15)&(a3>>15)))&63;nc=((ncb>>15)^((cx>>15)&sg))&63
 w=((c6p>>15)&63)+((nb>>15)&63)+mj+nc+(cs>>1);w15=w&1
 return(sg>>6)|((w>>6)<<1),w15,(((w>>3)&1)^1)&(((w>>4)&1)^1)&(((w>>5)&1)^1)&((w5&(w15^1))^1)
def s4bf(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w12,f6):
 sg=((a42>>21)&15)+((cg>>21)&15)+(cs&1);mj=((mb>>21)^((mx>>21)&(a3>>21)))&15;nc=((ncb>>21)^((cx>>21)&sg))&15
 w=((c6p>>21)&15)+((nb>>21)&15)+mj+nc+(cs>>1);return(sg>>4)|((w>>4)<<1),(((w>>1)&1)^1)&(((w>>3)&1)^1)&((w12^((w>>2)&1)^f6)^1)
def s4cf(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs,w5,w10,w15,b1,f6,f11,f9):
 sg=(a42>>25)+(cg>>25)+(cs&1);mj=(mb>>25)^((mx>>25)&(a3>>25));nc=(ncb>>25)^((cx>>25)&sg)
 w=(c6p>>25)+(nb>>25)+mj+nc+(cs>>1)
 return(((w>>5)&1)|(w5^((w>>1)&1)^1^f9)|(w10^((w&1)^1)^f6)|(w10^((w>>4)&1)^1^f9^f6)|(((w>>2)&1)^((w>>4)&1)^((w>>6)&1)^1^f11^f6)|((w15^1)&((((w>>6)&1)^b1)^1)))^1
def _fa(a,b,c):t=a^b;return t^c,(a&b)|(t&c)
def _ha(a,b):return a^b,a&b
def _rd(w,sh,n):
 c=[];p=0
 for a,m in sh:
  s,k=_fa(w&m,(w>>a)&m,(w>>(2*a))&m);w=s|((w>>(3*a))<<a if n>3*a else 0);c.append((k,p));p+=a;n=a+(n-3*a)
 b,k=_ha(w&1,(w>>1)&1);c.append((k,p));out=0
 for k,bp in c:out|=k<<bp
 return b&1,out
def pop255(w0,w1,w2,w3):
 w3&=Q3;p0,ca=_fa(w0,w1,w2);q0,cb=_ha(p0&Q3,w3);q0|=((p0>>63)&1)<<63
 b0,p1=_rd(q0,((21,0x1fffff),(7,0x7f),(2,3),(1,1)),64)
 r0,d0=_fa(ca&M,cb&M,p1);r1,d1=_ha((ca>>32)&0x7fffffff,cb>>32);p0=r0|(r1<<32)|((ca>>63)<<63)
 b1,p1=_rd(p0,((21,0x1fffff),(7,0x7f),(2,3),(1,1)),64)
 r0,e0=_fa(d0&0x7fffffff,d1,p1&0x7fffffff);r1,e1=_ha(d0>>31,p1>>31);p0=r0|(r1<<31);ca=e0|(e1<<31)
 b2,p1=_rd(p0,((10,0x3ff),(4,15),(1,1)),32);p0,cb=_fa(ca&0xffff,ca>>16,p1)
 b3,p1=_rd(p0,((5,31),(2,3)),16);p0,ca=_fa(cb&255,cb>>8,p1)
 b4,p1=_rd(p0,((2,3),(1,1)),8);p0,cb=_fa(ca&15,ca>>4,p1)
 b5,p1=_rd(p0,((1,1),),4);p0,ca=_fa(cb&3,cb>>2,p1)
 b6,c0=_ha(p0&1,(p0>>1)&1);b7=(ca&1)^((ca>>1)&1)^c0
 return b0|(b1<<1)|(b2<<2)|(b3<<3)|(b4<<4)|(b5<<5)|(b6<<6)|(b7<<7)
def stg(a3,b42,a42,cg,mb,mx,cb,cx,c6,b0,b1,f6,f11,f9):
 fv=0x415c0080^(b0<<24)^(b1<<20);nb=~b42&M;ncb=~cb&M;c6p=(c6+2-fv)&M
 sc,c0,c1,m4,n4,p0=s0f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p)
 cs1,w5,p1=s1f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,sc,c0,c1,m4,n4)
 cs2,v,q,w10,p2=s2f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs1,w5,b1,f11)
 cs3,w12,p3=s3f(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs2,v,q,b0,f6)
 cs4a,w15,p4a=s4af(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs3,w5)
 cs4b,p4b=s4bf(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs4a,w12,f6)
 p4c=s4cf(a3,nb,a42,cg,mb,mx,ncb,cx,c6p,cs4b,w5,w10,w15,b1,f6,f11,f9)
 return p0,p1,p2,p3,p4a,p4b,p4c,int(cs1>7 or cs2>7 or cs3>7 or cs4a>7 or cs4b>7)
def exact_rates():
 ov=0;mx=[0.0]*6
 for fi in range(8):
  f6,f11,f9=(fi>>2)&1,(fi>>1)&1,fi&1
  for bi in range(4):
   b0,b1=bi&1,(bi>>1)&1;n1=n2=n3=n4=0
   for w in range(32768):
    sc,c0,c1,m4,n4b,p0=s0f(0,0,0,0,0,0,0,0,w)
    if p0:
     n1+=1;cs1,w5,p1=s1f(0,0,0,0,0,0,0,0,w,sc,c0,c1,m4,n4b);ov+=int(cs1>7)
     if p1:
      n2+=1;cs2,v,q,_,p2=s2f(0,0,0,0,0,0,0,0,w,cs1,w5,b1,f11);ov+=int(cs2>7)
      if p2:
       n3+=1;cs3,_,p3=s3f(0,0,0,0,0,0,0,0,w,cs2,v,q,b0,f6);ov+=int(cs3>7)
       if p3:n4+=1
   d3=n4b=0
   for x in range(256):
    w5,w8,w9,w13,w15,w18,w19,w20=[(x>>b)&1 for b in range(8)]
    if(w8|w9)&((w5^1)|w8)&((w8^1)|((w5^w9^b1)^1))&((w8^1)|(w13^w9^b0^f6)):
     d3+=1;n4b+=(w18^1)&(w19^1)&(w20^1)&((w5&(w15^1))^1)
   p4b=(n4/32768.0)*(n4b/d3);p4c=p4b/8.0
   for k,val in enumerate((n1/32768.0,n2/32768.0,n3/32768.0,n4/32768.0,p4b,p4c)):
    if val>mx[k]:mx[k]=val
 return tuple(mx)+(ov,)
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wucb(k,n):
 z=3.090232;p=k/float(n);z2=z*z
 return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/(1.0+z2/n))
def run_draws(sb,ti,nsub,ndr):
 MM=255;s1=s2=s3=s4a=sh=td=dh=mis=ov=pb=0
 for si in range(nsub):
  k=H.sha256(sb+b"r42-s7f-h7"+S.pack(">QQ",ti,si)).digest()
  K=248 if(ti==0 and si==0)else 1+((ti+si)%MM);lv=(1<<K)-1;cores=[D(k,i)for i in range(K)]
  for j in range(ndr):
   sw=D(k,300+(j>>2));b42,a42=sw[j&3],sw[(j&3)+4];a3=(a42+IV0)&M;m1=m2=m3=m4a=mh=0
   for ci in range(K):
    c=cores[ci];b0,b1=ci&1,(ci>>1)&1;fi=ci&7;f6,f11,f9=(fi>>2)&1,(fi>>1)&1,fi&1
    p0,p1,p2,p3,p4a,p4b,p4c,ovf=stg(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5],b0,b1,f6,f11,f9);ov+=ovf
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
    fv=0x415c0080^(b0<<24)^(b1<<20);we=(w-fv)&M;B=lambda t:(we>>t)&1
    ex=int(B(4)==0 and B(7)==0 and (B(5)^B(11))==f11 and(B(8)|B(9))and((not B(5))or B(8))and((not B(8))or((B(5)^B(9)^b1)==0))and B(14)==0 and((not B(8))or((B(13)^B(9)^b0^f6)==1))and B(18)==0 and B(19)==0 and B(20)==0 and(not(B(5)and not B(15)))and B(22)==0 and B(24)==0 and(B(12)^B(23)^f6)==0 and B(30)==0 and(B(5)^B(26))==(1^f9) and(B(10)^B(25))==(1^f6) and(B(10)^B(29))==(1^f9^f6) and(B(27)^B(29)^B(31))==(1^f11^f6) and(B(15)or(B(31)^b1)))
    if(p0&p1&p2&p3&p4a&p4b&p4c)!=ex:mis+=1
   if ti==0 or(ti&7)==0:
    cs=tuple(pop255(m&Q,(m>>64)&Q,(m>>128)&Q,m>>192)for m in(m1,m2,m3))
    if cs!=(m1.bit_count(),m2.bit_count(),m3.bit_count()):pb+=1
   else:cs=(m1.bit_count(),m2.bit_count(),m3.bit_count())
   s1+=cs[0];s2+=cs[1];s3+=cs[2];s4a+=m4a.bit_count();sh+=(mh&lv).bit_count();td+=K
   for i in range(K,MM):dh+=((mh&lv)>>i)&1
 return s1,s2,s3,s4a,sh,td,dh,mis,ov,pb
def main():
 p1,p2,p3,p4a,p4b,p4c,ov0=exact_rates();ps=(p1,p2,p3,p4a,p4b,p4c)
 MM=255.0;MD=float(1<<34)
 caps=(2198545086783,1101341929071,209188272151,70369342340,8482773388,1400439558)
 mus=[p*MM*MD for p in ps];chs=[(MM*m)/((c-m)**2)for m,c in zip(mus,caps)]
 muw=MM*MD*(22528.0/4294967296.0);chw=(MM*muw)/((37745479.0-muw)**2)
 muf=MM*MD*(18112.0/4294967296.0)*(286343168.0/4294967296.0);chf=(MM*muf)/((4785877.0-muf)**2);chsum=sum(chs)+chw+chf
 trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];g1=g2=g3=g4=gh=gd=gdh=gmis=gov=gpb=0
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  r=run_draws(sb,ti,2 if ti==0 else 1,12 if ti==0 else 1)
  g1+=r[0];g2+=r[1];g3+=r[2];g4+=r[3];gh+=r[4];gd+=r[5];gdh+=r[6];gmis+=r[7];gov+=r[8]+ov0;gpb+=r[9];rows.append((ti,r))
 ok_u=int(all(p<=wucb(g,max(gd,1))for p,g in zip((p1,p2,p3,p4a),(g1,g2,g3,g4)))and(22528.0/4294967296.0)<=wucb(gh,max(gd,1)))
 out=[]
 for ti,r in rows:
  obs={"p_s1":p1,"p_s2":p2,"p_s3":p3,"p_s4a":p4a,"p_s4b":round(p4b,8),"p_s4c":round(p4c,8),"s04_mis":gmis,"cs_ovf":gov,"pop_bad":gpb,"pooled_draws":gd,"model_le_ucb999":ok_u,"dummy_slot_hits":gdh,"cheb_sum":round(chsum,10),"h7_overflow_ok":int((p1,p2,p3,p4a)==(0.5,0.25,3/64,1/64)and gmis==0 and gov==0 and gpb==0 and gdh==0 and ok_u and chsum<=8e-5)}if ti==0 else{"draws":r[5],"s1_hits":r[0],"s4a_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7],"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
