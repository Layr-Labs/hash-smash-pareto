import base64,hashlib,json,struct,sys,zlib
M32=0xffffffff;M64=0xffffffffffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
rl=lambda x,n:((x<<n)|(x>>(64-n)))&M64
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda e,f,g:g^(e&(f^g))
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
ds0=lambda w,d:(s0((w+d)&M32)-s0(w))&M32
ds1=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
DW16,DW17,DW14,DW12,DK,W17=0x05fe0000,0x11002000,0x1f38115e,0x0bfbb998,0x80000000,0x0486c3c4
K6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B4=(0x200000,0x8000,0x20000,0x8420100)
D13=(0x205000,0x203000,0x1fd000,0x1fb000)
W18=(0x5c5a4ba6,0xaca0ccb9,0x758315af,0xcd538e80)
D15=(0x7eabc180,0x7eac3e80);FV=(0x84090,0x40080000);FM6=0x415c4090;WF=(0x2a8b5ed2,0xdeabaa6c)
NL=(0xe8080,0x2e9080,0x8ce9110,0x8ee8110)
_Z=zlib.decompress(base64.b85decode("c-otx-{myX#k}zR?*m(x-ro8$`cRnVN5PMgOPcH_U5%4jJ!2L74aVqZp?$4}Du-)%LQ7)z75&?IuVFdco!KQHXCFM6Ir~YQ`@Z+b<{sofvyew6U+1Ons+JP3J1aND-0JvQ78GbVBlno$iWBP08;;jU?*GjF;F$Zw<yQlfPqC$IYKpXSZCAHYl-B!`tK%!oYY`k$%$2&EE2~WJ<e|n^ouWw#U+iDxohG&7PRso0mABI*el;v`>Ug$0XK&8@&!-s<d(A0d@X18<Tgd$SZ?j$NMZfHua`=yS<Ca_JYQ_04X&B#`Snnvn+4^NGF8wmwz7&J>=dWu#+rztTvfoDIEjfR;&Pp>EmcA4reCKmtrGBT|0+Sg#e{;_``I|dp=kM1MCx5@5u?xsQ1?2An@=yJKodM)$0QoC`{1qTRP<;ka{R*J^6+rb7+kp5OkPW0)0O{@qh6V;8=w<+ehRy~E%?zcPpmYONo(sz0VgT!FXoTo*fGTKUgorb6K*br5K!aUKBZ$5f*R2H+VdP)|iw9R4uYFh65Y)&66aVx7|9_D9+bo_IB=H|m^_^X^Z+<j5F|xqKq3S!IvSlcP#08M;Js1qOH)qxAdl2#e>|k>ahEy8ZaAgZ{Hu%BB!R7$P?*}M_B8h*8s_(qGTasNslEDoo4prYd?aBIlkT?Ju7$KA"))
K=struct.unpack_from("<42I",_Z,0);ML16=struct.unpack_from("<16I",_Z,168)
MR16=struct.unpack_from("<16I",_Z,232);MD=struct.unpack_from("<20I",_Z,296)
RC=struct.unpack_from("<12Q",_Z,376);_W=struct.unpack_from("<60I",_Z,472)
K5W=[_W[i:i+6]for i in range(0,60,6)]
_RP=[(0,0,0)];_x,_y=1,0
for _t in range(24):_n,_m=_y,(2*_x+3*_y)%5;_RP.append((_m*5+_n,_y*5+_x,((_t+1)*(_t+2)//2)%64));_x,_y=_n,_m
def _ca(a,b,c):t=a^b;return t^c,((a^(t&(a^c)))<<1)&M32
def _ck(a,b,k):t=a^b;return t^k,(((a&b)|(k&t))<<1)&M32
def e42(m):
 w=list(m)
 for r in range(16,42):w.append((s1(w[r-2])+w[r-7]+s0(w[r-15])+w[r-16])&M32)
 return w
def c42(st,w,r0=0):
 a,b,c,d,e,f,g,h=st
 for r in range(r0,42):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M32;t2=(S0(a)+mj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return[(st[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tb(r0,r1,r2,r3,c0,c1,c2,c3):
 k=[r0,r1,r2,r3,c0,c1,c2,c3,31]+[0]*11+[1<<63]+[0]*4;b=[0]*25
 for rc in RC:
  tc=[k[x]^k[x+5]^k[x+10]^k[x+15]^k[x+20]for x in range(5)]
  td=[tc[(x+4)%5]^rl(tc[(x+1)%5],1)for x in range(5)]
  for i in range(25):k[i]^=td[i%5]
  for d,s,rt in _RP:b[d]=rl(k[s],rt)if rt else k[s]
  for y in(0,5,10,15,20):
   for x in range(5):k[y+x]=b[y+x]^((~b[y+(x+1)%5])&b[y+(x+2)%5])
  k[0]^=rc
 return k[:21]
def main():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];kb=sum(1 for m in range(64)if ds0(W17^sum(K6[b]for b in range(6)if(m>>b)&1),DW17)!=((-DW16)&M32)or ds1(W17^sum(K6[b]for b in range(6)if(m>>b)&1),DW17)!=((-DW12)&M32))
 db=sum(1 for i in range(4)if ds0(W18[i],DK)!=((-DW17)&M32)or ds1(W18[i],DK)!=((-D13[i])&M32));mb=0
 for ci in range(20):
  wr=W17
  if ci<16:
   for j in range(4):
    if(ci>>j)&1:wr^=B4[j]
  else:wr^=NL[ci-16]
  if ds0(wr,DW17)!=((-DW16)&M32)or ds1(wr,DW17)!=((-MD[ci])&M32):mb+=1
 k5=all(d6==((-D15[b01>>4]-sh)&M32)and ds0(w6,d6)==((-DW14)&M32)and(sh==0 or((sh&0xffff)==0 and ds0(w7,d7)==sh and not(d7==4 and w7&4)and not(d7==0xfffffffc and not w7&4)))for b01,sh,d7,d6,w7,w6 in K5W)
 wl,wr=e42(ML16),e42(MR16)
 sc=int(wr[7]==wl[7]and(wr[12]-wl[12])&M32==DW12 and(wr[16]-wl[16])&M32==DW16 and(wr[18]-wl[18])&M32==DK and all((wr[r]-wl[r])&M32==(DK if r==27 else 0)for r in range(19,42)))
 hl,hr=c42(IV,wl),c42(IV,wr);a27,b27=list(IV),list(IV)
 for st,w in((a27,wl),(b27,wr)):
  a,b,c,d,e,f,g,h=st
  for r in range(27):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
  st[:]=[a,b,c,d,e,f,g,h]
 fl=[(IV[i]+c42(a27,wl,27)[i]-a27[i])&M32 for i in range(8)];fr=[(IV[i]+c42(b27,wr,27)[i]-b27[i])&M32 for i in range(8)]
 f4=int(ML16!=MR16 and fl==hl and fr==hr and hl!=hr and k5);wn=list(wr);wn[27]^=1;out=[]
 for tr in ts:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  h=hashlib.sha256(sb+b"r42v7kwp").digest();ws=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  h2=hashlib.sha256(sb+b"r42v7w6p").digest();hv=[int.from_bytes(h2[4*i:4*i+4],"little")for i in range(8)]
  si=int.from_bytes(h[:8],"little");al=si&63;bk=(si>>6)&63
  sg=sum(1 for b in range(64)if((al&7)+(b&7))&7|((((al>>3)+(b>>3)+((al&7)+(b&7)>=8))&7)<<3)!=(al+b)&63)if t==0 else int(((al+bk)&63)!=(((al&7)+(bk&7))&7|((((al>>3)+(bk>>3)+((al&7)+(bk&7)>=8))&7)<<3)))
  fm=(si>>16)&1;d6=(-D15[fm])&M32;w6=WF[fm]
  fv=int(ds0(w6,d6)==((-DW14)&M32)and(w6&FM6)==FV[fm]and ds0(w6^16,d6)!=((-DW14)&M32))
  km=(si>>17)&63;wk=W17
  for b in range(6):
   if(km>>b)&1:wk^=K6[b]
  kn=int(ds0(wk,DW17)==((-DW16)&M32)and ds1(wk,DW17)==((-DW12)&M32)and ds0(wk^1,DW17)!=((-DW16)&M32))
  tk=int(ds0(0x3b7e68e5,1<<26)==0x87ff00 and ds0(0xe425b869,0xfc000000)==0x87ff00 and ds0(0x986dca30,(-D15[0]-0x87ff00)&M32)==((-DW14)&M32)and ds0(0x3b7e68e5^(1<<26),1<<26)!=0x87ff00)
  x0=ws[0];so=1
  for fm_ in(0,1):
   h1=((x0>>16)+(1 if fm_ else 0xffff)-0x800)&0xffff;rh=(x0&0xffff)|(h1<<16)
   sh1=0x7ff0000 if fm_ else 0x8010000;sh2=0xf7ff0000 if fm_ else 0xf8010000
   if rh!=(x0-sh1)&M32 or(rh+0x10000000)&M32!=(x0-sh2)&M32 or(0x8010000^(0xffe0000 if fm_ else 0))!=sh1 or(0xf8010000^(0xffe0000 if fm_ else 0))!=sh2:so=0
  v2=int(so and((x0&255)|((((x0>>8)-0x7d)&0xffffff)<<8))==(x0-0x7d00)&M32)
  a,b,e,f,g,hh,xp,w39=ws;w34,w26,w25,cg,mx,cb,cx,c6=hv
  sv,c0=_ck(s1(w39),w34,0x12244cb2);s1v,c1=_ca(s0(w26),w25,hh);s2v,c2=_ca(S1(e),ch(e,f,g),S0(a))
  s3v,c3=_ca(b^((a^b)&xp),sv,c0);s4v,c4=_ca(s1v,c1,s2v);s5v,c5=_ca(c2,s3v,c3);s6v,c6v=_ca(s4v,c4,s5v);s7v,c7=_ca(c5,s6v,c6v);ga3=(s7v+c7)&M32
  sg_=(ga3+cg)&M32;t0,k0=_ck(c6,(~a)&M32,2);t1,k1=_ca(t0,k0,mx&ga3);t2,k2=_ca(t1,k1,(~(cb^(cx&sg_)))&M32);gw=(t2+k2)&M32
  ea3=(hh+0x12244cb2+s1(w39)+w34+s0(w26)+w25+S1(e)+ch(e,f,g)+S0(a)+(b^((a^b)&xp)))&M32;ew=(c6-a+(mx&ea3)-(cb^(cx&((ea3+cg)&M32))))&M32
  co=int(ga3==ea3 and gw==ew);sbb=list(ws);sbb[7]=(sbb[7]+DK)&M32;ha,hb,hn=c42(ws,wl,27),c42(sbb,wr,27),c42(sbb,wn,27)
  dz=int(all((hb[i]-sbb[i])&M32==(ha[i]-ws[i])&M32 for i in range(8)));nd=int(any((hn[i]-sbb[i])&M32!=(ha[i]-ws[i])&M32 for i in range(8)))
  rs=[int.from_bytes(sb[8*i:8*i+8],"little")for i in range(4)];o21=tb(rs[0],rs[1],rs[2],rs[3],t,0,0,0);hw=sum(x.bit_count()for x in o21)
  m16=[v for i in range(8)for v in(o21[i]&M32,o21[i]>>32)];h0=c42(IV,e42(m16));m1f=list(m16);m1f[0]^=1;h1=c42(IV,e42(m1f))
  to=int(400<=hw<=944);sa=int(64<=sum(x.bit_count()for x in h0)<=192 and sum((p^q).bit_count()for p,q in zip(h0,h1))>=64)
  cp=int(kb==0 and db==0 and mb==0 and sg==0 and kn and fv and tk and v2 and co and sc and dz and nd and f4 and to and sa)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"k6_bad":kb,"d13_bad":db,"m1_bad":mb,"sg_bad":sg,"k6_neg_rej":kn,"fv_wit_ok":fv,"tsh_ok":tk,"v2_ok":v2,"csa_ok":co,"sched_ok":sc,"ds42_zero":dz,"neg_diff_nz":nd,"full42_ok":f4,"ts_bal_ok":to,"sha_av_ok":sa,"complete":cp}})
 print(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
