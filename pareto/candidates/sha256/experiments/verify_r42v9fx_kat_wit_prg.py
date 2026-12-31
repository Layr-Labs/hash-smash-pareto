import base64,hashlib,json,struct,sys,zlib
l=0xffffffff;bu=0xffffffffffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&l
rl=lambda x,n:((x<<n)|(x>>(64-n)))&bu
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda e,f,g:g^(e&(f^g))
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
u=lambda w,d:(s0((w+d)&l)-s0(w))&l
V=lambda w,d:(s1((w+d)&l)-s1(w))&l
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
C,o,N,S,DK,aa=0x05fe0000,0x11002000,0x1f38115e,0x0bfbb998,0x80000000,0x0486c3c4
K6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B4=(0x200000,0x8000,0x20000,0x8420100)
b4=(0x205000,0x203000,0x1fd000,0x1fb000)
ax=(0x5c5a4ba6,0xaca0ccb9,0x758315af,0xcd538e80)
ah=(0x7eabc180,0x7eac3e80);FV=(0x84090,0x40080000);bn=0x415c4090;WF=(0x2a8b5ed2,0xdeabaa6c)
NL=(0xe8080,0x2e9080,0x8ce9110,0x8ee8110)
Y="c-kG1A<n}v42A17Y+=(bGL5V^=x9|bM+mNZjFLnJ20egzRqzjoYzmroi<M1d1^-Lgr)T>;+k+2U{z_8}G;8-L*JALqmdCCH?f$Yti+0a)rGZB6?iu`|<yjiQsO1irLTfCbU<%RIdM$*GfbB!<LzG&ZVp6SPj2GgMP__d~bCfGe;?DpmLg(nNd5UHLe5TMF``n$!=x%yN&k3-7VAvbRVg-j^vQ_p8Jz#epqujJ14)0`dd#MHF2!BFpJHWXy7PphAHZcroQjKApOsw8ekj}J3SLIOEC$7*Vbb*3&_Dhs1N2ni4`DA~A0%um=#8@70>5RoQvBo!9Tne8KC5%hxpyV}FXBeL+2~Dzf9uF_T-rOXvbC!AmVE7LLLa^}"
_Z=zlib.decompress(base64.b85decode("c-otx-{myX#k}zR?*m(x-ro8$`cRnVN5PMgOPcH_U5%4jJ!2L74aVqZp?$4}Du-)%LQ7)z75&?IuVFdco!KQHXCFM6Ir~YQ`@Z+b<{sofvyew6U+1Ons+JP3J1aND-0JvQ78GbVBlno$iWBP08;;jU?*GjF;F$Zw<yQlfPqC$IYKpXSZCAHYl-B!`tK%!oYY`k$%$2&EE2~WJ<e|n^ouWw#U+iDxohG&7PRso0mABI*el;v`>Ug$0XK&8@&!-s<d(A0d@X18<Tgd$SZ?j$NMZfHua`=yS<Ca_JYQ_04X&B#`Snnvn+4^NGF8wmwz7&J>=dWu#+rztTvfoDIEjfR;&Pp>EmcA4reCKmtrGBT|0+Sg#e{;_``I|dp=kM1MCx5@5u?xsQ1?2An@=yJKodM)$0QoC`{1qTRP<;ka{R*J^6+rb7+kp5OkPW0)0O{@qh6V;8=w<+ehRy~E%?zcPpmYONo(sz0VgT!FXoTo*fGTKUgorb6K*br5K!aUKBZ$5f*R2H+VdP)|iw9R4uYFh65Y)&66aVx7|9_D9+bo_IB=H|m^_^X^Z+<j5F|xqKq3S!IvSlcP#08M;Js1qOH)qxAdl2#e>|k>ahEy8ZaAgZ{Hu%BB!R7$P?*}M_B8h*8s_(qGTasNslEDoo4prYd?aBIlkT?Ju7$KA"))
K=struct.unpack_from("<42I",_Z,0);ab=struct.unpack_from("<16I",_Z,168)
ac=struct.unpack_from("<16I",_Z,232);MD=struct.unpack_from("<20I",_Z,296)
RC=struct.unpack_from("<12Q",_Z,376);_W=struct.unpack_from("<60I",_Z,472)
be=[_W[i:i+6]for i in range(0,60,6)]
b5=zlib.decompress(base64.b85decode(Y))
am=[struct.unpack_from("<IIB",b5,9*i)for i in range(48)]
ar=[(0,0,0)];_x,_y=1,0
for _t in range(24):_n,_m=_y,(2*_x+3*_y)%5;ar.append((_m*5+_n,_y*5+_x,((_t+1)*(_t+2)//2)%64));_x,_y=_n,_m
def D(a,b,c):t=a^b;return t^c,((a^(t&(a^c)))<<1)&l
def bg(a,b,k):t=a^b;return t^k,(((a&b)|(k&t))<<1)&l
def A(x):
 x=((x&0x55555555)<<1)|((x>>1)&0x55555555);x=((x&0x33333333)<<2)|((x>>2)&0x33333333)
 x=((x&0x0f0f0f0f)<<4)|((x>>4)&0x0f0f0f0f);x=((x&0x00ff00ff)<<8)|((x>>8)&0x00ff00ff)
 return((x<<16)|(x>>16))&l
def W(s):
 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3=s
 bx=((a2>>30)|(a1<<2))&l;bj=((a2>>3)|(a1<<29))&l;bb=((a2>>5)|(a1<<27))&l;br=((a2>>4)|(a1<<28))&l;bq=((a2>>27)|(a1<<5))&l
 bd=((b2>>27)|(b1<<5))&l;bv=((b2>>12)|(b1<<20))&l;bh=((b2>>14)|(b1<<18))&l;b6=((b2>>13)|(b1<<19))&l;by=((b2>>18)|(b1<<14))&l
 bw=((c2>>30)|(c1<<2))&l;ap=((c3>>17)|(c2<<15))&l;au=((c3>>19)|(c2<<13))&l;a6=((c3>>18)|(c2<<14))&l;bf=((c2>>9)|(c1<<23))&l
 t1=bx^bj;t2=bd^bv;t3=bw^ap^k0;z=t1^t2^t3
 n1=t1^(bb&br)^by^v0;n2=t2^(bh&b6)^bf;n3=t3^(au&a6)^bq
 s[:]=[n3,a0,a1,n1,b0,b1,n2,c0,c1,c2,k1,k2,k3,k0,v1,v2,v3,v0]
 return z
def ca(kw,vw):
 bm,a7,bo=A(kw[0]),A(kw[1]),A(kw[2])
 bt,bc,a3,av=A(vw[0]),A(vw[1]),A(vw[2]),A(vw[3])
 s=[bm,a7,bo&0xfffffff8,bt,bc,a3&0xfffff000,((a3<<20)|(av>>12))&l,((av<<20)|0xfffff)&l,l,0xfffc0000,kw[0],kw[1],kw[2],kw[3],vw[0],vw[1],vw[2],vw[3]]
 for _ in range(36):W(s)
 return[W(s)for _ in range(4)]
def ag(m):
 w=list(m)
 for r in range(16,42):w.append((s1(w[r-2])+w[r-7]+s0(w[r-15])+w[r-16])&l)
 return w
def M(st,w,r0=0):
 a,b,c,d,e,f,g,h=st
 for r in range(r0,42):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&l;t2=(S0(a)+mj(a,b,c))&l
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&l,c,b,a,(t1+t2)&l
 return[(st[i]+x)&l for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tb(r0,r1,r2,r3,c0,c1,c2,c3):
 k=[r0,r1,r2,r3,c0,c1,c2,c3,31]+[0]*11+[1<<63]+[0]*4;b=[0]*25
 for rc in RC:
  tc=[k[x]^k[x+5]^k[x+10]^k[x+15]^k[x+20]for x in range(5)]
  td=[tc[(x+4)%5]^rl(tc[(x+1)%5],1)for x in range(5)]
  for i in range(25):k[i]^=td[i%5]
  for d,s,rt in ar:b[d]=rl(k[s],rt)if rt else k[s]
  for y in(0,5,10,15,20):
   for x in range(5):k[y+x]=b[y+x]^((~b[y+(x+1)%5])&b[y+(x+2)%5])
  k[0]^=rc
 return k[:21]
def main():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];kb=sum(1 for m in range(64)if u(aa^sum(K6[b]for b in range(6)if(m>>b)&1),o)!=((-C)&l)or V(aa^sum(K6[b]for b in range(6)if(m>>b)&1),o)!=((-S)&l))
 db=sum(1 for i in range(4)if u(ax[i],DK)!=((-o)&l)or V(ax[i],DK)!=((-b4[i])&l));mb=0
 for ci in range(20):
  wr=aa
  if ci<16:
   for j in range(4):
    if(ci>>j)&1:wr^=B4[j]
  else:wr^=NL[ci-16]
  if u(wr,o)!=((-C)&l)or V(wr,o)!=((-MD[ci])&l):mb+=1
 for sw,a9,_ in am:
  if u(sw,o)!=((-C)&l)or V(sw,o)!=((-a9)&l):mb+=1
 k5=all(d6==((-ah[bi>>4]-sh)&l)and u(w6,d6)==((-N)&l)and(sh==0 or((sh&0xffff)==0 and u(w7,d7)==sh and not(d7==4 and w7&4)and not(d7==0xfffffffc and not w7&4)))for bi,sh,d7,d6,w7,w6 in be)
 wl,wr=ag(ab),ag(ac)
 sc=int(wr[7]==wl[7]and(wr[12]-wl[12])&l==S and(wr[16]-wl[16])&l==C and(wr[18]-wl[18])&l==DK and all((wr[r]-wl[r])&l==(DK if r==27 else 0)for r in range(19,42)))
 hl,hr=M(IV,wl),M(IV,wr);ae,ai=list(IV),list(IV)
 for st,w in((ae,wl),(ai,wr)):
  a,b,c,d,e,f,g,h=st
  for r in range(27):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&l;t2=(S0(a)+mj(a,b,c))&l;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&l,c,b,a,(t1+t2)&l
  st[:]=[a,b,c,d,e,f,g,h]
 fl=[(IV[i]+M(ae,wl,27)[i]-ae[i])&l for i in range(8)];fr=[(IV[i]+M(ai,wr,27)[i]-ai[i])&l for i in range(8)]
 f4=int(ab!=ac and fl==hl and fr==hr and hl!=hr and k5);wn=list(wr);wn[27]^=1;at=[]
 for tr in ts:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  h=hashlib.sha256(sb+b"r42v9kwp").digest();ws=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  h2=hashlib.sha256(sb+b"r42v9w6p").digest();hv=[int.from_bytes(h2[4*i:4*i+4],"little")for i in range(8)]
  si=int.from_bytes(h[:8],"little");al=si&63;bk=(si>>6)&63
  sg=sum(1 for b in range(64)if((al&7)+(b&7))&7|((((al>>3)+(b>>3)+((al&7)+(b&7)>=8))&7)<<3)!=(al+b)&63)if t==0 else int(((al+bk)&63)!=(((al&7)+(bk&7))&7|((((al>>3)+(bk>>3)+((al&7)+(bk&7)>=8))&7)<<3)))
  fm=(si>>16)&1;d6=(-ah[fm])&l;w6=WF[fm]
  fv=int(u(w6,d6)==((-N)&l)and(w6&bn)==FV[fm]and u(w6^16,d6)!=((-N)&l))
  km=(si>>17)&63;wk=aa
  for b in range(6):
   if(km>>b)&1:wk^=K6[b]
  kn=int(u(wk,o)==((-C)&l)and V(wk,o)==((-S)&l)and u(wk^1,o)!=((-C)&l))
  tk=int(u(0x3b7e68e5,1<<26)==0x87ff00 and u(0xe425b869,0xfc000000)==0x87ff00 and u(0x986dca30,(-ah[0]-0x87ff00)&l)==((-N)&l)and u(0x3b7e68e5^(1<<26),1<<26)!=0x87ff00)
  lq=ws[0];c3=(si>>23)&3;k0=c3&1;k1=(c3>>1)&1;wp=lq&0x7fff;cy=0
  for i_ in range(15,31):
   xi=(lq>>i_)&1;ki=k0 if i_ in(15,26)else(k1 if i_ in(16,27)else 0);ti=xi^ki;wp|=(ti^cy)<<i_;cy=xi^(ti&(xi^cy))
  wp|=(((lq>>31)&1)^cy)<<31;t9=int(wp==(lq+s0((c3<<1)&l))&l)
  x0=ws[0];so=1
  for Q in(0,1):
   h1=((x0>>16)+(1 if Q else 0xffff)-0x800)&0xffff;rh=(x0&0xffff)|(h1<<16)
   az=0x7ff0000 if Q else 0x8010000;a5=0xf7ff0000 if Q else 0xf8010000
   if rh!=(x0-az)&l or(rh+0x10000000)&l!=(x0-a5)&l or(0x8010000^(0xffe0000 if Q else 0))!=az or(0xf8010000^(0xffe0000 if Q else 0))!=a5:so=0
  v2=int(so and t9 and((x0&255)|((((x0>>8)-0x7d)&0xffffff)<<8))==(x0-0x7d00)&l)
  a,b,e,f,g,hh,xp,ao=ws;an,aw,ay,cg,mx,cb,cx,c6=hv
  sv,c0=bg(s1(ao),an,0x12244cb2);bs,c1=D(s0(aw),ay,hh);b9,c2=D(S1(e),ch(e,f,g),S0(a))
  b8,bl=D(b^((a^b)&xp),sv,c0);b3,c4=D(bs,c1,b9);aq,c5=D(c2,b8,bl);bp,b7=D(b3,c4,aq);a8,c7=D(aq,bp,b7);ad=(a8+c7)&l
  ba=(ad+cg)&l;t0,k0=bg(c6,(~a)&l,2);t1,k1=D(t0,k0,mx&ad);t2,k2=D(t1,k1,(~(cb^(cx&ba)))&l);gw=(t2+k2)&l
  af=(hh+0x12244cb2+s1(ao)+an+s0(aw)+ay+S1(e)+ch(e,f,g)+S0(a)+(b^((a^b)&xp)))&l;ew=(c6-a+(mx&af)-(cb^(cx&((af+cg)&l))))&l
  co=int(ad==af and gw==ew);O=list(ws);O[7]=(O[7]+DK)&l;ha,hb,hn=M(ws,wl,27),M(O,wr,27),M(O,wn,27)
  dz=int(all((hb[i]-O[i])&l==(ha[i]-ws[i])&l for i in range(8)));nd=int(any((hn[i]-O[i])&l!=(ha[i]-ws[i])&l for i in range(8)))
  rs=[int.from_bytes(sb[8*i:8*i+8],"little")for i in range(4)];aj=tb(rs[0],rs[1],rs[2],rs[3],t,0,0,0);hw=sum(x.bit_count()for x in aj)
  bz=sum(x.bit_count()for x in ca(ws[:4],ws[4:]))
  a4=[v for i in range(8)for v in(aj[i]&l,aj[i]>>32)];h0=M(IV,ag(a4));ak=list(a4);ak[0]^=1;h1=M(IV,ag(ak))
  to=int(400<=hw<=944 and 32<=bz<=96);sa=int(64<=sum(x.bit_count()for x in h0)<=192 and sum((p^q).bit_count()for p,q in zip(h0,h1))>=64)
  cp=int(kb==0 and db==0 and mb==0 and sg==0 and kn and fv and tk and v2 and co and sc and dz and nd and f4 and to and sa)
  at.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"k6_bad":kb,"d13_bad":db,"m1_bad":mb,"sg_bad":sg,"k6_neg_rej":kn,"fv_wit_ok":fv,"tsh_ok":tk,"v2_ok":v2,"csa_ok":co,"sched_ok":sc,"ds42_zero":dz,"neg_diff_nz":nd,"full42_ok":f4,"ts_bal_ok":to,"sha_av_ok":sa,"complete":cp}})
 print(json.dumps({"schema_version":1,"trials":at},separators=(",",":")))
if __name__=="__main__":main()
