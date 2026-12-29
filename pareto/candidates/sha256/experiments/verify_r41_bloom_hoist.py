# -*- coding: utf-8 -*-
"""SHA-256 r=41 R7h hoisted, XOR-counter, and real W[7]-burst Bloom verifier."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1)
K40=(K[40]+IV[0])&M
PIN="f2cc0cb704c7a2e6cc6888193a217445d5011f0a4043bb4938d34ab272843afb"
DW5=(0x81544180,0x81344180,0x7F544180,0x7F344180)
ND15=0xF6020000
BLK=(1656,1674,1140,652,986,1077,1774,1948,1609,1776,72,716,1845,1011)
FNZ=((1,55471),(2,110943),(3,36981),(4,221886),(5,11094),(6,46226),(7,15849),(8,221886),(12,36981),(13,8534),(16,128278),(18,9245),(22,2521),(24,4623),(27,2054),(28,1981),(32,31203),(35,1585),(40,2774),(44,1261),(46,1206),(48,9245),(50,1109),(52,1067),(56,2972),(60,925),(64,15601),(72,770),(76,730),(78,711),(80,693),(88,630),(96,2311),(104,533),(112,991),(120,462),(128,8666))
MM,CAP,ECAP=704,661,695
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def rng(st):
 st[0]=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=st[0]
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def c41(cv,blk):
 w=list(blk)
 for i in range(16,41):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for i in range(41):
  t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
def sl14(a0):
 m=M;x0=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&m
 x1=(((a0>>6)|(a0<<26))^((a0>>11)|(a0<<21))^((a0>>25)|(a0<<7)))&m
 x2=(((a0>>7)|(a0<<25))^((a0>>18)|(a0<<14))^(a0>>3))&m
 x3=(((a0>>17)|(a0<<15))^((a0>>19)|(a0<<13))^(a0>>10))&m
 return(a0&2047,(a0>>11)&2047,x0&2047,(x0>>11)&2047,x1&2047,(x1>>11)&2047,x2&2047,(x2>>11)&2047,x3&2047,(x3>>11)&2047,(a0>>22)|(((x0>>22)&1)<<10),(x0>>23)|(((x1>>22)&3)<<9),(x1>>24)|(((x2>>22)&7)<<8),(x2>>25)|(((x3>>22)&15)<<7))
def _bsi():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 ok=1
 for i in range(8):
  x=(0x9E3779B9*(i+1))&M;y=s0(x);xr=0
  for j in range(32):
   if(y>>j)&1:xr^=b[j]
  if xr!=x:ok=0
 return tuple(b),ok
S0I,S0IOK=_bsi()
CDF=[];_ac=0
for _b,_w in FNZ:_ac+=_w;CDF.append((_ac,_b))
FTOT=_ac
def pin_ok():
 h=hashlib.sha256(b"".join(struct.pack(">I",x)for x in IV+K+(K40,))).hexdigest()
 return 1 if(h==PIN and S0IOK and sl14(0x12345678)==BLK)else 0
def pop14(bls):return[bin(v).count("1")for v in bls]
def burst(st,sz):
 """Real insert_core_r41 W[7]-burst: a0=S0(a3)+maj(a3,a2,a1)-(a4-e4), e4=c7-w7."""
 m=M;nd=ND15;s0_=s0;ch_=ch;rg=rng
 for _ in range(4096):
  d5=DW5[rg(st)&3];w0=rg(st)
  y=(s0_(w0)+nd)&m;xp=0
  while y:l=y&-y;xp^=S0I[l.bit_length()-1];y^=l
  dw=(xp-w0)&m
  e6,e5,c7=rg(st),rg(st),rg(st);e6p=(e6+d5)&m;e40=(c7-w0)&m
  tg=(ch_(e6p,e5,e40)-ch_(e6,e5,e40))&m
  a7,a6,a5,a4,e7=rg(st),rg(st),rg(st),rg(st),rg(st)
  a3=(e7-((a7-(S0(a6)+maj(a6,a5,a4)))&m))&m
  a2=(e6-((a6-(S0(a5)+maj(a5,a4,a3)))&m))&m
  a1=(S0(a4)+maj(a4,a3,a2)-(a5-e5))&m
  ab=(S0(a3)+maj(a3,a2,a1)-a4)&m
  if sz==1:
   a0=(ab+e40)&m
   bad=0 if(((s0_((w0+dw)&m)-s0_(w0))&m)==nd and((ch_(e6p,e5,e40)-ch_(e6,e5,e40))&m)==tg and a0==(S0(a3)+maj(a3,a2,a1)-((a4-e40)&m))&m)else 1
   return[a0],bad
  need=(sz-1).bit_length();fb=[]
  for b in range(32):
   wt=w0^(1<<b);et=(c7-wt)&m
   if((ch_(e6p,e5,et)-ch_(e6,e5,et))&m)==tg:
    wd=(wt+dw)&m
    if((((wd>>7)|(wd<<25))^((wd>>18)|(wd<<14))^(wd>>3))-(((wt>>7)|(wt<<25))^((wt>>18)|(wt<<14))^(wt>>3))-nd)&m==0:fb.append(b)
  if len(fb)<need:continue
  wb=w0
  for b in reversed(fb):
   if(wb>>b)&1:
    wt=wb^(1<<b);et=(c7-wt)&m
    if((ch_(e6p,e5,et)-ch_(e6,e5,et))&m)==tg and((s0_((wt+dw)&m)-s0_(wt))&m)==nd:wb=wt
  sub=fb[:need+2];ws=[];a0s=[];bad=0
  for mk in range(1<<len(sub)):
   wt=wb
   for i,b in enumerate(sub):
    if(mk>>i)&1:wt^=1<<b
   et=(c7-wt)&m
   if((ch_(e6p,e5,et)-ch_(e6,e5,et))&m)==tg and((s0_((wt+dw)&m)-s0_(wt))&m)==nd:
    ws.append(wt);a0s.append((ab+et)&m)
    if len(ws)>=sz:break
  if len(ws)>=sz:
   for i in(0,sz-1):
    wt=ws[i];et=(c7-wt)&m
    if((s0_((wt+dw)&m)-s0_(wt))&m)!=nd or((ch_(e6p,e5,et)-ch_(e6,e5,et))&m)!=tg or a0s[i]!=(S0(a3)+maj(a3,a2,a1)-((a4-et)&m))&m:bad+=1
   return a0s,bad
 return[0]*sz,1
def sb(st):
 r=rng(st)%FTOT
 for c,b in CDF:
  if r<c:return b
 return 128
def run_trial(seed_hex):
 st=[int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8],"big")]
 b0=[rng(st)for _ in range(15)]+[0];ha,hb,hc,hd,he,hf,hg,hh=IV
 for r in range(15):
  t1=(hh+S1(he)+ch(he,hf,hg)+K[r]+b0[r])&M;t2=(S0(ha)+maj(ha,hb,hc))&M
  hh,hg,hf,he=hg,hf,he,(hd+t1)&M;hd,hc,hb,ha=hc,hb,ha,(t1+t2)&M
 w16=(s1(b0[14])+b0[9]+s0(b0[1])+b0[0])&M;c17=(b0[10]+s0(b0[2])+b0[1])&M
 w18=(s1(w16)+b0[11]+s0(b0[3])+b0[2])&M;c19=(b0[12]+s0(b0[4])+b0[3])&M
 w20=(s1(w18)+b0[13]+s0(b0[5])+b0[4])&M;c21=(b0[14]+s0(b0[6])+b0[5])&M
 c22=(s1(w20)+s0(b0[7])+b0[6])&M;c23=(w16+s0(b0[8])+b0[7])&M
 c24=(s0(b0[9])+b0[8])&M;c25=(w18+s0(b0[10])+b0[9])&M
 c26=(s0(b0[11])+b0[10])&M;c27=(w20+s0(b0[12])+b0[11])&M
 c28=(s0(b0[13])+b0[12])&M;c29=(s0(b0[14])+b0[13])&M
 c30,c31,c33,c35=b0[14],s0(w16),s0(w18),s0(w20)
 ct1=(hh+S1(he)+ch(he,hf,hg)+K[15])&M;ct2=(S0(ha)+maj(ha,hb,hc))&M
 def heval(w15):
  t1=(ct1+w15)&M;a,b,c,d=(t1+ct2)&M,ha,hb,hc;e,f,g,h=(hd+t1)&M,he,hf,hg
  w17=(s1(w15)+c17)&M;w19=(s1(w17)+c19)&M;w21=(s1(w19)+c21)&M;w22=(w15+c22)&M
  w23=(s1(w21)+c23)&M;w24=(s1(w22)+w17+c24)&M;w25=(s1(w23)+c25)&M;w26=(s1(w24)+w19+c26)&M
  w27=(s1(w25)+c27)&M;w28=(s1(w26)+w21+c28)&M;w29=(s1(w27)+w22+c29)&M
  w30=(s1(w28)+w23+s0(w15)+c30)&M;w31=(s1(w29)+w24+c31+w15)&M;w32=(s1(w30)+w25+s0(w17)+w16)&M
  w33=(s1(w31)+w26+c33+w17)&M;w34=(s1(w32)+w27+s0(w19)+w18)&M;w35=(s1(w33)+w28+c35+w19)&M
  w36=(s1(w34)+w29+s0(w21)+w20)&M;w37=(s1(w35)+w30+s0(w22)+w21)&M;w38=(s1(w36)+w31+s0(w23)+w22)&M
  w39=(s1(w37)+w32+s0(w24)+w23)&M
  for i,wr in enumerate((w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39)):
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+K[16+i]+wr)&M
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+(b^((a^b)&(c^b))))&M
   h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
  w40=(s1(w38)+w33+s0(w25)+w24)&M
  al=((K40&2047)+(h&2047)+(S1(e)&2047)+(ch(e,f,g)&2047)+(w40&2047)+(S0(a)&2047)+(maj(a,b,c)&2047))&2047
  return(K40+h+S1(e)+ch(e,f,g)+w40+S0(a)+maj(a,b,c))&M,al
 hb_=0
 for _ in range(16):
  w15=rng(st);b0[15]=w15;cr=c41(IV,b0);a0,al=heval(w15)
  if a0!=cr[0]or al!=(cr[0]&2047):hb_+=1
 na=256;wm=rng(st);sa=[heval((wm^i)&M)[0]for i in range(na)]
 bs=0;blo=[0]*64;bhi=[0]*64
 for x in sa:bs+=bin(x).count("1");blo[x&63]+=1;bhi[(x>>26)&63]+=1
 px=sum(bin(sa[i]^sa[i^d]).count("1")for d in(1,2,4,8,16,32,64,128)for i in range(na))
 hp=sum(bin(sa[i]^heval((wm^i^hd_)&M)[0]).count("1")for hd_ in(1<<16,1<<24)for i in range(64))
 l1=sum(32-bin(sa[i]^sa[i+1]).count("1")for i in range(na-1))
 bm=na/64.0;vl=sum((c-bm)**2 for c in blo)/63.0;vh=sum((c-bm)**2 for c in bhi)/63.0
 sq=1 if(14.5<=bs/na<=17.5 and 14.5<=px/(na*8)<=17.5 and 14.0<=hp/128.0<=18.0 and 0.45<=l1/((na-1)*32)<=0.55 and 0.4<=vl/bm<=2.0 and 0.4<=vh/bm<=2.0 and max(max(blo),max(bhi))<=20)else 0
 wbad=0;fcores=[]
 while len(fcores)<MM:
  cs,bd=burst(st,min(sb(st),MM-len(fcores)));wbad+=bd;fcores.extend(cs)
 bls=[0]*14;hti=[0xFFFF]*2048;cores=[];nc=dh=0
 for ci,a0 in enumerate(fcores):
  h=(a0^(a0>>11)^(a0>>21))&2047
  for pr in range(32):
   sl=(h+pr)&2047
   if hti[sl]==0xFFFF:
    hti[sl]=nc;cores.append(a0);sv=sl14(a0)
    for s in range(14):bls[s]|=1<<sv[s]
    nc+=1;break
  if ci==351:dh+=sum(1 for v in hti if v!=0xFFFF and v>=nc)
 rm=sum(1 for a0 in cores if any(not((bls[s]>>v)&1)for s,v in enumerate(sl14(a0))))
 bpop=max(pop14(bls))
 p0=p1=0
 for _ in range(256):
  sv=sl14(rng(st))
  if(bls[0]>>sv[0])&1:
   p0+=1
   if(bls[1]>>sv[1])&1:p1+=1
 rbls=[0]*14
 for _ in range(MM):
  for s,v in enumerate(sl14(rng(st))):rbls[s]|=1<<v
 rpop=max(pop14(rbls))
 b128s=[];e128=[0]*14
 for k in range(6):
  cs,bd=burst(st,128 if k<5 else 64);wbad+=bd
  if k==0:b128s=cs
  for a0 in cs:
   for s,v in enumerate(sl14(a0)):e128[s]|=1<<v
 ep=pop14(e128);epm=max(ep);ep11=ep[11]
 hsum=0;ns=64;c11={}
 for i in range(ns):
  ai=b128s[i];v11=(S0(ai)>>23)|(((S1(ai)>>22)&3)<<9);c11[v11]=c11.get(v11,0)+1
  for j in range(i+1,ns):hsum+=bin(ai^b128s[j]).count("1")
 bham=round(hsum/(ns*(ns-1)/2.0),4)
 bcol11=round(sum(c*(c-1)//2 for c in c11.values())/(ns*(ns-1)/2.0),5)
 b1a=[rng(st)for _ in range(16)];cv1=c41(IV,b0);pad=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(cv1,b1a),pad)[7]&1
 ma=b"".join(struct.pack(">I",x)for x in b0+b1a).hex();mb=None
 for ctr in range(1,16):
  b1b=list(b1a);b1b[15]=(b1b[15]^ctr)&M
  if(c41(c41(cv1,b1b),pad)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+b1b).hex();break
 cp=pin_ok()
 ok=1 if(cp and hb_==0 and sq and wbad==0 and 580<=nc<=MM and dh==0 and rm==0 and bpop<=CAP and rpop<=CAP and epm<=ECAP and 1.0<=bham<=14.0)else 0
 obs={"const_pin_ok":cp,"hoist_bad":hb_,"ncores":nc,"dummy_hits":dh,"recall_miss":rm,"max_bl_pop":bpop,"r_max_pop":rpop,"b128_max_pop":epm,"b128_s11_pop":ep11,"w7_eq_bad":wbad,"b_ham_mean":bham,"b_col_s11":bcol11,"b_pass0_256":p0,"b_pass1_256":p1,"a0_seq_ok":sq,"all_ok":ok}
 return(ma if(mb and ok)else None),(mb if ok else None),obs
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 n=len(out)
 if n>=64 and(sum(t["observations"]["b128_max_pop"]for t in out)/n>600.0 or sum(t["observations"]["b_col_s11"]for t in out)/n<0.001 or not(690.0<=sum(t["observations"]["ncores"]for t in out)/n<MM)):
  for t in out:t["observations"]["all_ok"]=0;t["message_a_hex"]=None;t["message_b_hex"]=None
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
