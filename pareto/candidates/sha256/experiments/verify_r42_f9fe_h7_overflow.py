import hashlib as H,json as J,math,struct as S,sys
M=4294967295;Q=(1<<64)-1;Q3=Q>>1;IV0=int((2**0.5%1)*(1<<32))
def U(x):
 c=0
 while x:x&=x-1;c+=1
 return c
def s0f(o,C,d,y,I,l,f,A,e):
 sl=(d&15)+(y&15);sc=(sl>>4)&1;s4=((d>>4)^(y>>4)^sc)&1;Z=(I^(l&o))&31;m4=Z>>4
 nl=(f^(A&sl))&15;n4=((f>>4)^((A>>4)&s4))&1;wl=(e&15)+(C&15)+(Z&15)+nl;c0=(wl>>4)&1;c1=(wl>>5)&1
 return sc,c0,c1,m4,n4,(((e>>4)^(C>>4)^m4^n4^c0)&1)^1
def s1f(o,C,d,y,I,l,f,A,e,sc,c0,c1,m4,n4):
 R=((d>>4)&15)+((y>>4)&15)+sc;Z=m4|((((I>>5)^((l>>5)&(o>>5)))&7)<<1);nc=n4|((((f>>5)^((A>>5)&(R>>1)))&7)<<1)
 w=((e>>4)&15)+((C>>4)&15)+Z+nc+c0+(c1<<1);return(R>>4)|((w>>4)<<1),(w>>1)&1,((w>>3)&1)^1
def s2f(o,C,d,y,I,l,f,A,e,L,X,W,h):
 R=((d>>8)&15)+((y>>8)&15)+(L&1);Z=((I>>8)^((l>>8)&(o>>8)))&15;nc=((f>>8)^((A>>8)&R))&15
 w=((e>>8)&15)+((C>>8)&15)+Z+nc+(L>>1);v,q=w&1,(w>>1)&1
 return(R>>4)|((w>>4)<<1),v,q,(w>>2)&1,((X^((w>>3)&1)^h)^1)&(v|q)&((X^1)|v)&((v^1)|((X^q^W)^1))
def s3f(o,C,d,y,I,l,f,A,e,L,v,q,b0,G):
 R=((d>>12)&7)+((y>>12)&7)+(L&1);Z=((I>>12)^((l>>12)&(o>>12)))&7;nc=((f>>12)^((A>>12)&R))&7
 w=((e>>12)&7)+((C>>12)&7)+Z+nc+(L>>1);return(R>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&((v^1)|(((w>>1)&1)^q^b0^G))
def s4af(o,C,d,y,I,l,f,A,e,L,X):
 R=((d>>15)&63)+((y>>15)&63)+(L&1);Z=((I>>15)^((l>>15)&(o>>15)))&63;nc=((f>>15)^((A>>15)&R))&63
 w=((e>>15)&63)+((C>>15)&63)+Z+nc+(L>>1);V=w&1
 return(R>>6)|((w>>6)<<1),V,(((w>>3)&1)^1)&(((w>>4)&1)^1)&(((w>>5)&1)^1)&((X&(V^1))^1)
def s4bf(o,C,d,y,I,l,f,A,e,L,w12,G):
 R=((d>>21)&15)+((y>>21)&15)+(L&1);Z=((I>>21)^((l>>21)&(o>>21)))&15;nc=((f>>21)^((A>>21)&R))&15
 w=((e>>21)&15)+((C>>21)&15)+Z+nc+(L>>1);return(R>>4)|((w>>4)<<1),(((w>>1)&1)^1)&(((w>>3)&1)^1)&((w12^((w>>2)&1)^G)^1)
def s4cf(o,C,d,y,I,l,f,A,e,L,X,w10,V,W,G,h,f9):
 R=(d>>25)+(y>>25)+(L&1);Z=(I>>25)^((l>>25)&(o>>25));nc=(f>>25)^((A>>25)&R)
 w=(e>>25)+(C>>25)+Z+nc+(L>>1)
 return(((w>>5)&1)|(X^((w>>1)&1)^1^f9)|(w10^((w&1)^1)^G)|(w10^((w>>4)&1)^1^f9^G)|(((w>>2)&1)^((w>>4)&1)^((w>>6)&1)^1^h^G)|((V^1)&((((w>>6)&1)^W)^1)))^1
def T(a,b,c):t=a^b;return t^c,(a&b)|(t&c)
def _ha(a,b):return a^b,a&b
def aa(w,sh,n):
 c=[];p=0
 for a,m in sh:
  s,k=T(w&m,(w>>a)&m,(w>>(2*a))&m);w=s|((w>>(3*a))<<a if n>3*a else 0);c.append((k,p));p+=a;n=a+(n-3*a)
 b,k=_ha(w&1,(w>>1)&1);c.append((k,p));out=0
 for k,bp in c:out|=k<<bp
 return b&1,out
def pop255(w0,w1,w2,w3):
 w3&=Q3;E,ca=T(w0,w1,w2);q0,cb=_ha(E&Q3,w3);q0|=((E>>63)&1)<<63
 b0,u=aa(q0,((21,2097151),(7,127),(2,3),(1,1)),64)
 r0,d0=T(ca&M,cb&M,u);r1,d1=_ha((ca>>32)&2147483647,cb>>32);E=r0|(r1<<32)|((ca>>63)<<63)
 W,u=aa(E,((21,2097151),(7,127),(2,3),(1,1)),64)
 r0,e0=T(d0&2147483647,d1,u&2147483647);r1,e1=_ha(d0>>31,u>>31);E=r0|(r1<<31);ca=e0|(e1<<31)
 b2,u=aa(E,((10,1023),(4,15),(1,1)),32);E,cb=T(ca&65535,ca>>16,u)
 b3,u=aa(E,((5,31),(2,3)),16);E,ca=T(cb&255,cb>>8,u)
 b4,u=aa(E,((2,3),(1,1)),8);E,cb=T(ca&15,ca>>4,u)
 b5,u=aa(E,((1,1),),4);E,ca=T(cb&3,cb>>2,u)
 b6,c0=_ha(E&1,(E>>1)&1);b7=(ca&1)^((ca>>1)&1)^c0
 return b0|(W<<1)|(b2<<2)|(b3<<3)|(b4<<4)|(b5<<5)|(b6<<6)|(b7<<7)
def stg(o,b42,d,y,I,l,cb,A,c6,b0,W,G,h,f9):
 fv=1096548480^(b0<<24)^(W<<20);C=~b42&M;f=~cb&M;e=(c6+2-fv)&M
 sc,c0,c1,m4,n4,E=s0f(o,C,d,y,I,l,f,A,e)
 cs1,X,u=s1f(o,C,d,y,I,l,f,A,e,sc,c0,c1,m4,n4)
 cs2,v,q,w10,p2=s2f(o,C,d,y,I,l,f,A,e,cs1,X,W,h)
 cs3,w12,p3=s3f(o,C,d,y,I,l,f,A,e,cs2,v,q,b0,G)
 cs4a,V,O=s4af(o,C,d,y,I,l,f,A,e,cs3,X)
 cs4b,F=s4bf(o,C,d,y,I,l,f,A,e,cs4a,w12,G)
 P=s4cf(o,C,d,y,I,l,f,A,e,cs4b,X,w10,V,W,G,h,f9)
 return E,u,p2,p3,O,F,P,int(cs1>7 or cs2>7 or cs3>7 or cs4a>7 or cs4b>7)
def N():
 ov=0;l=[0.]*6
 for fi in range(8):
  G,h,f9=(fi>>2)&1,(fi>>1)&1,fi&1
  for bi in range(4):
   b0,W=bi&1,(bi>>1)&1;n1=n2=n3=n4=0
   for w in range(32768):
    sc,c0,c1,m4,n4b,E=s0f(0,0,0,0,0,0,0,0,w)
    if E:
     n1+=1;cs1,X,u=s1f(0,0,0,0,0,0,0,0,w,sc,c0,c1,m4,n4b);ov+=int(cs1>7)
     if u:
      n2+=1;cs2,v,q,_,p2=s2f(0,0,0,0,0,0,0,0,w,cs1,X,W,h);ov+=int(cs2>7)
      if p2:
       n3+=1;cs3,_,p3=s3f(0,0,0,0,0,0,0,0,w,cs2,v,q,b0,G);ov+=int(cs3>7)
       if p3:n4+=1
   d3=n4b=0
   for x in range(256):
    X,w8,w9,w13,V,w18,w19,w20=[(x>>b)&1 for b in range(8)]
    if(w8|w9)&((X^1)|w8)&((w8^1)|((X^w9^W)^1))&((w8^1)|(w13^w9^b0^G)):
     d3+=1;n4b+=(w18^1)&(w19^1)&(w20^1)&((X&(V^1))^1)
   F=(n4/32768.)*(n4b/d3);P=F/8.
   for k,val in enumerate((n1/32768.,n2/32768.,n3/32768.,n4/32768.,F,P)):
    if val>l[k]:l[k]=val
 return tuple(l)+(ov,)
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wucb(k,n):
 z=3.090232;p=k/float(n);z2=z*z
 return min(1.,(p+z2/(2.*n)+z*math.sqrt((p*(1.-p)+z2/(4.*n))/n))/(1.+z2/n))
def Y(sb,ti,nsub,ndr):
 MM=255;s1=s2=s3=s4a=sh=td=dh=mis=ov=pb=0
 for si in range(nsub):
  k=H.sha256(sb+b"r42-s7f-h7"+S.pack(">QQ",ti,si)).digest()
  K=248 if(ti==0 and si==0)else 1+((ti+si)%MM);lv=(1<<K)-1;cores=[D(k,i)for i in range(K)]
  for j in range(ndr):
   sw=D(k,300+(j>>2));b42,d=sw[j&3],sw[(j&3)+4];o=(d+IV0)&M;m1=m2=m3=m4a=mh=0
   for ci in range(K):
    c=cores[ci];b0,W=ci&1,(ci>>1)&1;fi=ci&7;G,h,f9=(fi>>2)&1,(fi>>1)&1,fi&1
    E,u,p2,p3,O,F,P,ovf=stg(o,b42,d,c[0],c[1],c[2],c[3],c[4],c[5],b0,W,G,h,f9);ov+=ovf
    if E:
     m1|=1<<ci
     if u:
      m2|=1<<ci
      if p2:
       m3|=1<<ci
       if p3:
        m4a|=1<<ci
        if O&F&P:mh|=1<<ci
    R=(d+c[0])&M;w=(c[5]-b42+(c[1]^(c[2]&o))-(c[3]^(c[4]&R)))&M
    fv=1096548480^(b0<<24)^(W<<20);we=(w-fv)&M;B=lambda t:(we>>t)&1
    ex=int(B(4)==0 and B(7)==0 and(B(5)^B(11))==h and(B(8)|B(9))and((not B(5))or B(8))and((not B(8))or((B(5)^B(9)^W)==0))and B(14)==0 and((not B(8))or((B(13)^B(9)^b0^G)==1))and B(18)==0 and B(19)==0 and B(20)==0 and(not(B(5)and not B(15)))and B(22)==0 and B(24)==0 and(B(12)^B(23)^G)==0 and B(30)==0 and(B(5)^B(26))==(1^f9)and(B(10)^B(25))==(1^G)and(B(10)^B(29))==(1^f9^G)and(B(27)^B(29)^B(31))==(1^h^G)and(B(15)or(B(31)^W)))
    if(E&u&p2&p3&O&F&P)!=ex:mis+=1
   if ti==0 or(ti&7)==0:
    L=tuple(pop255(m&Q,(m>>64)&Q,(m>>128)&Q,m>>192)for m in(m1,m2,m3))
    if L!=(U(m1),U(m2),U(m3)):pb+=1
   else:L=(U(m1),U(m2),U(m3))
   s1+=L[0];s2+=L[1];s3+=L[2];s4a+=U(m4a);sh+=U(mh&lv);td+=K
   for i in range(K,MM):dh+=((mh&lv)>>i)&1
 return s1,s2,s3,s4a,sh,td,dh,mis,ov,pb
def main():
 u,p2,p3,O,F,P,ov0=N();ps=(u,p2,p3,O,F,P)
 MM=255.;MD=float(1<<34)
 caps=(2198545086783,1101341929071,209188272151,70369342340,8482773388,1400439558)
 mus=[p*MM*MD for p in ps];chs=[(MM*m)/((c-m)**2)for m,c in zip(mus,caps)]
 muw=MM*MD*(22528./4294967296.);chw=(MM*muw)/((37745479.-muw)**2)
 muf=MM*MD*(18112./4294967296.)*(286343168./4294967296.);chf=(MM*muf)/((4785877.-muf)**2);chsum=sum(chs)+chw+chf
 trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];g1=g2=g3=g4=gh=gd=gdh=gmis=gov=gpb=0
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  r=Y(sb,ti,2 if ti==0 else 1,12 if ti==0 else 1)
  g1+=r[0];g2+=r[1];g3+=r[2];g4+=r[3];gh+=r[4];gd+=r[5];gdh+=r[6];gmis+=r[7];gov+=r[8]+ov0;gpb+=r[9];rows.append((ti,r))
 ok_u=int(all(p<=wucb(g,max(gd,1))for p,g in zip((u,p2,p3,O),(g1,g2,g3,g4)))and(22528./4294967296.)<=wucb(gh,max(gd,1)))
 out=[]
 for ti,r in rows:
  obs={"p_s1":u,"p_s2":p2,"p_s3":p3,"p_s4a":O,"p_s4b":round(F,8),"p_s4c":round(P,8),"s04_mis":gmis,"cs_ovf":gov,"pop_bad":gpb,"pooled_draws":gd,"model_le_ucb999":ok_u,"dummy_slot_hits":gdh,"cheb_sum":round(chsum,10),"h7_overflow_ok":int((u,p2,p3,O)==(0.5,0.25,3/64,1/64)and gmis==0 and gov==0 and gpb==0 and gdh==0 and ok_u and chsum<=8e-5)}if ti==0 else{"draws":r[5],"s1_hits":r[0],"s4a_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7]}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
