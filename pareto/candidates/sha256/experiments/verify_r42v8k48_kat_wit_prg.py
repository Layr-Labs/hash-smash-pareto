import base64,hashlib,json,struct,sys,zlib
l=0xffffffff;bc=0xffffffffffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&l
rl=lambda x,n:((x<<n)|(x>>(64-n)))&bc
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda e,f,g:g^(e&(f^g))
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
u=lambda w,d:(s0((w+d)&l)-s0(w))&l
N=lambda w,d:(s1((w+d)&l)-s1(w))&l
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
z,o,D,O,DK,V=0x05fe0000,0x11002000,0x1f38115e,0x0bfbb998,0x80000000,0x0486c3c4
K6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B4=(0x200000,0x8000,0x20000,0x8420100)
a2=(0x205000,0x203000,0x1fd000,0x1fb000)
ai=(0x5c5a4ba6,0xaca0ccb9,0x758315af,0xcd538e80)
aa=(0x7eabc180,0x7eac3e80);FV=(0x84090,0x40080000);ax=0x415c4090;WF=(0x2a8b5ed2,0xdeabaa6c)
NL=(0xe8080,0x2e9080,0x8ce9110,0x8ee8110)
S="c-kG1A<n}v42A17Y+=(bGL5V^=x9|bM+mNZjFLnJ20egzRqzjoYzmroi<M1d1^-Lgr)T>;+k+2U{z_8}G;8-L*JALqmdCCH?f$Yti+0a)rGZB6?iu`|<yjiQsO1irLTfCbU<%RIdM$*GfbB!<LzG&ZVp6SPj2GgMP__d~bCfGe;?DpmLg(nNd5UHLe5TMF``n$!=x%yN&k3-7VAvbRVg-j^vQ_p8Jz#epqujJ14)0`dd#MHF2!BFpJHWXy7PphAHZcroQjKApOsw8ekj}J3SLIOEC$7*Vbb*3&_Dhs1N2ni4`DA~A0%um=#8@70>5RoQvBo!9Tne8KC5%hxpyV}FXBeL+2~Dzf9uF_T-rOXvbC!AmVE7LLLa^}"
_Z=zlib.decompress(base64.b85decode("c-otx-{myX#k}zR?*m(x-ro8$`cRnVN5PMgOPcH_U5%4jJ!2L74aVqZp?$4}Du-)%LQ7)z75&?IuVFdco!KQHXCFM6Ir~YQ`@Z+b<{sofvyew6U+1Ons+JP3J1aND-0JvQ78GbVBlno$iWBP08;;jU?*GjF;F$Zw<yQlfPqC$IYKpXSZCAHYl-B!`tK%!oYY`k$%$2&EE2~WJ<e|n^ouWw#U+iDxohG&7PRso0mABI*el;v`>Ug$0XK&8@&!-s<d(A0d@X18<Tgd$SZ?j$NMZfHua`=yS<Ca_JYQ_04X&B#`Snnvn+4^NGF8wmwz7&J>=dWu#+rztTvfoDIEjfR;&Pp>EmcA4reCKmtrGBT|0+Sg#e{;_``I|dp=kM1MCx5@5u?xsQ1?2An@=yJKodM)$0QoC`{1qTRP<;ka{R*J^6+rb7+kp5OkPW0)0O{@qh6V;8=w<+ehRy~E%?zcPpmYONo(sz0VgT!FXoTo*fGTKUgorb6K*br5K!aUKBZ$5f*R2H+VdP)|iw9R4uYFh65Y)&66aVx7|9_D9+bo_IB=H|m^_^X^Z+<j5F|xqKq3S!IvSlcP#08M;Js1qOH)qxAdl2#e>|k>ahEy8ZaAgZ{Hu%BB!R7$P?*}M_B8h*8s_(qGTasNslEDoo4prYd?aBIlkT?Ju7$KA"))
K=struct.unpack_from("<42I",_Z,0);W=struct.unpack_from("<16I",_Z,168)
Y=struct.unpack_from("<16I",_Z,232);MD=struct.unpack_from("<20I",_Z,296)
RC=struct.unpack_from("<12Q",_Z,376);_W=struct.unpack_from("<60I",_Z,472)
bb=[_W[i:i+6]for i in range(0,60,6)]
a9=zlib.decompress(base64.b85decode(S))
am=[struct.unpack_from("<IIB",a9,9*i)for i in range(48)]
ah=[(0,0,0)];_x,_y=1,0
for _t in range(24):_n,_m=_y,(2*_x+3*_y)%5;ah.append((_m*5+_n,_y*5+_x,((_t+1)*(_t+2)//2)%64));_x,_y=_n,_m
def C(a,b,c):t=a^b;return t^c,((a^(t&(a^c)))<<1)&l
def a7(a,b,k):t=a^b;return t^k,(((a&b)|(k&t))<<1)&l
def ag(m):
 w=list(m)
 for r in range(16,42):w.append((s1(w[r-2])+w[r-7]+s0(w[r-15])+w[r-16])&l)
 return w
def A(st,w,r0=0):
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
  for d,s,rt in ah:b[d]=rl(k[s],rt)if rt else k[s]
  for y in(0,5,10,15,20):
   for x in range(5):k[y+x]=b[y+x]^((~b[y+(x+1)%5])&b[y+(x+2)%5])
  k[0]^=rc
 return k[:21]
def main():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];kb=sum(1 for m in range(64)if u(V^sum(K6[b]for b in range(6)if(m>>b)&1),o)!=((-z)&l)or N(V^sum(K6[b]for b in range(6)if(m>>b)&1),o)!=((-O)&l))
 db=sum(1 for i in range(4)if u(ai[i],DK)!=((-o)&l)or N(ai[i],DK)!=((-a2[i])&l));mb=0
 for ci in range(20):
  wr=V
  if ci<16:
   for j in range(4):
    if(ci>>j)&1:wr^=B4[j]
  else:wr^=NL[ci-16]
  if u(wr,o)!=((-z)&l)or N(wr,o)!=((-MD[ci])&l):mb+=1
 for sw,a8,_ in am:
  if u(sw,o)!=((-z)&l)or N(sw,o)!=((-a8)&l):mb+=1
 k5=all(d6==((-aa[a6>>4]-sh)&l)and u(w6,d6)==((-D)&l)and(sh==0 or((sh&0xffff)==0 and u(w7,d7)==sh and not(d7==4 and w7&4)and not(d7==0xfffffffc and not w7&4)))for a6,sh,d7,d6,w7,w6 in bb)
 wl,wr=ag(W),ag(Y)
 sc=int(wr[7]==wl[7]and(wr[12]-wl[12])&l==O and(wr[16]-wl[16])&l==z and(wr[18]-wl[18])&l==DK and all((wr[r]-wl[r])&l==(DK if r==27 else 0)for r in range(19,42)))
 hl,hr=A(IV,wl),A(IV,wr);ac,ab=list(IV),list(IV)
 for st,w in((ac,wl),(ab,wr)):
  a,b,c,d,e,f,g,h=st
  for r in range(27):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&l;t2=(S0(a)+mj(a,b,c))&l;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&l,c,b,a,(t1+t2)&l
  st[:]=[a,b,c,d,e,f,g,h]
 fl=[(IV[i]+A(ac,wl,27)[i]-ac[i])&l for i in range(8)];fr=[(IV[i]+A(ab,wr,27)[i]-ab[i])&l for i in range(8)]
 f4=int(W!=Y and fl==hl and fr==hr and hl!=hr and k5);wn=list(wr);wn[27]^=1;aj=[]
 for tr in ts:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  h=hashlib.sha256(sb+b"r42v8kwp").digest();ws=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  h2=hashlib.sha256(sb+b"r42v8w6p").digest();hv=[int.from_bytes(h2[4*i:4*i+4],"little")for i in range(8)]
  si=int.from_bytes(h[:8],"little");al=si&63;bk=(si>>6)&63
  sg=sum(1 for b in range(64)if((al&7)+(b&7))&7|((((al>>3)+(b>>3)+((al&7)+(b&7)>=8))&7)<<3)!=(al+b)&63)if t==0 else int(((al+bk)&63)!=(((al&7)+(bk&7))&7|((((al>>3)+(bk>>3)+((al&7)+(bk&7)>=8))&7)<<3)))
  fm=(si>>16)&1;d6=(-aa[fm])&l;w6=WF[fm]
  fv=int(u(w6,d6)==((-D)&l)and(w6&ax)==FV[fm]and u(w6^16,d6)!=((-D)&l))
  km=(si>>17)&63;wk=V
  for b in range(6):
   if(km>>b)&1:wk^=K6[b]
  kn=int(u(wk,o)==((-z)&l)and N(wk,o)==((-O)&l)and u(wk^1,o)!=((-z)&l))
  tk=int(u(0x3b7e68e5,1<<26)==0x87ff00 and u(0xe425b869,0xfc000000)==0x87ff00 and u(0x986dca30,(-aa[0]-0x87ff00)&l)==((-D)&l)and u(0x3b7e68e5^(1<<26),1<<26)!=0x87ff00)
  lq=ws[0];c3=(si>>23)&3;k0=c3&1;k1=(c3>>1)&1;wp=lq&0x7fff;cy=0
  for i_ in range(15,31):
   xi=(lq>>i_)&1;ki=k0 if i_ in(15,26)else(k1 if i_ in(16,27)else 0);ti=xi^ki;wp|=(ti^cy)<<i_;cy=xi^(ti&(xi^cy))
  wp|=(((lq>>31)&1)^cy)<<31;t9=int(wp==(lq+s0((c3<<1)&l))&l)
  x0=ws[0];so=1
  for Q in(0,1):
   h1=((x0>>16)+(1 if Q else 0xffff)-0x800)&0xffff;rh=(x0&0xffff)|(h1<<16)
   aq=0x7ff0000 if Q else 0x8010000;au=0xf7ff0000 if Q else 0xf8010000
   if rh!=(x0-aq)&l or(rh+0x10000000)&l!=(x0-au)&l or(0x8010000^(0xffe0000 if Q else 0))!=aq or(0xf8010000^(0xffe0000 if Q else 0))!=au:so=0
  v2=int(so and t9 and((x0&255)|((((x0>>8)-0x7d)&0xffffff)<<8))==(x0-0x7d00)&l)
  a,b,e,f,g,hh,xp,ao=ws;ap,ar,ak,cg,mx,cb,cx,c6=hv
  sv,c0=a7(s1(ao),ap,0x12244cb2);a5,c1=C(s0(ar),ak,hh);a3,c2=C(S1(e),ch(e,f,g),S0(a))
  av,ay=C(b^((a^b)&xp),sv,c0);aw,c4=C(a5,c1,a3);ba,c5=C(c2,av,ay);a4,az=C(aw,c4,ba);a1,c7=C(c5,a4,az);ad=(a1+c7)&l
  a0=(ad+cg)&l;t0,k0=a7(c6,(~a)&l,2);t1,k1=C(t0,k0,mx&ad);t2,k2=C(t1,k1,(~(cb^(cx&a0)))&l);gw=(t2+k2)&l
  ae=(hh+0x12244cb2+s1(ao)+ap+s0(ar)+ak+S1(e)+ch(e,f,g)+S0(a)+(b^((a^b)&xp)))&l;ew=(c6-a+(mx&ae)-(cb^(cx&((ae+cg)&l))))&l
  co=int(ad==ae and gw==ew);M=list(ws);M[7]=(M[7]+DK)&l;ha,hb,hn=A(ws,wl,27),A(M,wr,27),A(M,wn,27)
  dz=int(all((hb[i]-M[i])&l==(ha[i]-ws[i])&l for i in range(8)));nd=int(any((hn[i]-M[i])&l!=(ha[i]-ws[i])&l for i in range(8)))
  rs=[int.from_bytes(sb[8*i:8*i+8],"little")for i in range(4)];af=tb(rs[0],rs[1],rs[2],rs[3],t,0,0,0);hw=sum(x.bit_count()for x in af)
  at=[v for i in range(8)for v in(af[i]&l,af[i]>>32)];h0=A(IV,ag(at));an=list(at);an[0]^=1;h1=A(IV,ag(an))
  to=int(400<=hw<=944);sa=int(64<=sum(x.bit_count()for x in h0)<=192 and sum((p^q).bit_count()for p,q in zip(h0,h1))>=64)
  cp=int(kb==0 and db==0 and mb==0 and sg==0 and kn and fv and tk and v2 and co and sc and dz and nd and f4 and to and sa)
  aj.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"k6_bad":kb,"d13_bad":db,"m1_bad":mb,"sg_bad":sg,"k6_neg_rej":kn,"fv_wit_ok":fv,"tsh_ok":tk,"v2_ok":v2,"csa_ok":co,"sched_ok":sc,"ds42_zero":dz,"neg_diff_nz":nd,"full42_ok":f4,"ts_bal_ok":to,"sha_av_ok":sa,"complete":cp}})
 print(json.dumps({"schema_version":1,"trials":aj},separators=(",",":")))
if __name__=="__main__":main()
