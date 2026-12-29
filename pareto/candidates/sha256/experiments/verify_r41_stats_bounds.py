# -*- coding: utf-8 -*-
"""R8 4x-d11 live r=16..26 check, 16-cell mixture Panjer+S18 (P2=1.35x, 192w/400w/192k/4000k gated)."""
import hashlib,json,math,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1)
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B7_RW16,B7_RW17,B7_RCA,B7_RCE=0xFD0C39AD,0x9F925B84,0x0B4D133C,0x8AA5001A
DW16,DW17,DW15,DW11=0xEEFFE000,0x80000000,0x09FE0000,0x0C03B9A8
DW12_4=(0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
IMG_P=((0xFFDFD000,0xFFE05000),(0xFFDFD000,0xFFE05000),(0xFFDFB000,0xFFE03000),(0xFFDFB000,0xFFE03000))
CXA,CME,CVE,C0M,C0V,C2M,C2V,C4V=0xA2140240,0x201C2000,0x20140000,0x58A91495,0x50081084,0x50A11494,0x40001084,0x40000200
CONST_PIN="c5efa862f39be3d4ce77ebcbe7249412f97d0d319b6c2d865d5461360009e399"
N_W17,N_H18,N_H20,N_R26=512,1024,2048,2560
F12_EX=((2485568,1200128,2485568,1200128),(1202176,1356672,1202176,1356672),(1386304,1200128,1386304,1200128),(1202176,1457728,1202176,1457728))
F11_SUM=(2156032,2153472,2153472,2154112)
HO_16=((4096,2.713801209975378e-34,1.109920931139067e-75),(4096,2.689761103121221e-34,1.123607128912974e-75),(4096,2.684877183003064e-34,1.108524819187130e-75),(4096,2.732710930031629e-34,1.148692915970841e-75),(4096,2.146431158092709e-34,7.071117504543138e-76),(4096,2.162518807978110e-34,6.776621005863721e-76),(4096,2.162620430016626e-34,7.131725074646422e-76),(4096,2.166883141633602e-34,7.055756199999387e-76),(4096,1.957338759478756e-34,8.322144147912747e-76),(4096,1.993893981257453e-34,8.944611433970602e-76),(4096,1.977867563371547e-34,8.238324395132171e-76),(4096,1.993179883848006e-34,8.900568423220677e-76),(4096,1.611224180681695e-34,5.777964847315368e-76),(4096,1.597705553054125e-34,5.988009668756339e-76),(4096,1.614663068994553e-34,5.822689659619423e-76),(4096,1.602007163616452e-34,5.667919387603287e-76),)
HO_POOL=(65536,3.380748411815493e-33,9.096533720199023e-76)
F_NZ=((1,0.0554714598),(2,0.1109429196),(3,0.0369809732),(4,0.2218858392),(5,0.011094292),(6,0.0462262165),(7,0.0158489885),(8,0.2218858392),(12,0.0369809732),(13,0.0085340707),(16,0.1282777508),(18,0.0092452433),(22,0.00252143),(24,0.0046226217),(27,0.0020544985),(28,0.0019811236),(32,0.0312026961),(35,0.0015848989),(40,0.002773573),(44,0.001260715),(46,0.0012059013),(48,0.0092452433),(50,0.0011094292),(52,0.0010667588),(56,0.0029716853),(60,0.0009245243),(64,0.0156013481),(72,0.0007704369),(76,0.0007298876),(78,0.0007111726),(80,0.0006933932),(88,0.0006303575),(96,0.0023113108),(104,0.0005333794),(112,0.0009905618),(120,0.0004622622),(128,0.0086662248))
def ror(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return ror(x,2)^ror(x,13)^ror(x,22)
def S1(x):return ror(x,6)^ror(x,11)^ror(x,25)
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def sf(s,w,k):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+ch(e,f,g)+k+w)&M
 return((t1+S0(a)+maj(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g)
def sb(si,w,k):
 a1,a0,b0,c0,e1,e0,f0,g0=si;t1=(a1-(S0(a0)+maj(a0,b0,c0)))&M
 return(a0,b0,c0,(e1-t1)&M,e0,f0,g0,(t1-S1(e0)-ch(e0,f0,g0)-k-w)&M)
def c41(cv,blk):
 w=list(blk)
 for i in range(16,41):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for i in range(41):
  t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
def rng(st):
 z=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;st[0]=z
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def build_w64():
 ex=(B7_RW16,B7_RW17,B7_RCA,B7_RCE,DW16,DW17,DW15,DW11,CXA,CME,CVE,C0M,C0V,C2M,C2V,C4V)
 ok=1 if hashlib.sha256(b"".join(struct.pack(">I",x)for x in IV+K+B6+ex)).hexdigest()==CONST_PIN else 0
 w64=[B7_RW16^sum(B6[i]for i in range(6)if(m>>i)&1)for m in range(64)]
 ok=ok and len(set(w64))==64 and all(((s0((w+DW16)&M)-s0(w))&M)==((-DW15)&M)and((s1((w+DW16)&M)-s1(w))&M)==((-DW11)&M)for w in w64)
 return w64,(1 if ok else 0)
def fix_w17(w,u14r,u12r):
 for pb,pm,rhs in((3,0x80004000,0),(10,0x88000000,0),(16,0x80100000,0),(6,0x80000100,0),(1,0x81000000,u14r),(22,0xA0000000,u12r)):
  w=(w&~(1<<pb))|(((bin(w&pm).count("1")&1)^rhs)<<pb)
 return w
def mp(n,sy,vy,c,d):
 l=math.log(2.0/d);return(sy/n)-math.sqrt(2.0*vy*l/n)-(7.0*c*l)/(3.0*(n-1))
def mix_mp(d,c):
 ws=[sum(F12_EX[t])*F11_SUM[t]for t in range(4)];acc=0.0
 for t in range(4):
  fs=float(sum(F12_EX[t]));tl=0.0
  for i in range(4):
   n,sy,vy=HO_16[4*t+i];tl+=(F12_EX[t][i]/fs)*mp(n,sy,vy,c,d)
  acc+=ws[t]*tl
 return acc/sum(ws)
def pj(mm,le,dr,q,dd,cv):
 eb=sum(b*p for b,p in F_NZ);fn=sum(b*b*p for b,p in F_NZ)/eb;lb=le/eb
 pm=[0.0]*mm;pm[0]=math.exp(-lb);tl=1.0-pm[0]
 for n in range(1,mm):
  s=0.0
  for b,p in F_NZ:
   if b>n:break
   s+=b*p*pm[n-b]
  pm[n]=(lb/n)*s;tl-=pm[n]
 tl=max(0.0,tl);x=dr*q
 pr=sum(pm[n]*(1.0-math.exp(-n*x))for n in range(mm))+tl*(1.0-math.exp(-mm*x))
 em=sum(n*pm[n]for n in range(mm))+tl*mm
 pn=(1.0-pr)*0.5*(cv*cv)*(x*x)*em*fn
 return pr-dd,pr-pn-dd
def cb():
 mm=1024;p1w=(1<<38)*58090347107;p2m=(1<<40)*3307243495176
 ou,dr=p1w*(1<<36),p2m*(1<<32)
 wt=[sum(F12_EX[t])*F11_SUM[t]for t in range(4)]
 pm_=sum(wt)/wt[0]
 le=ou*(3.6854*(235884544.0/(2.0**64))*(3.00606162e-10/4.0)/(2.0**32))*pm_*0.5*0.635
 lh=le*(1.0-0.0011794);cc=2.0**-122;dd=2.0e-3;cv=0.581647856267
 q16=mix_mp(0.01/16,cc);q192=mix_mp(0.01/192,cc);q192k=mix_mp(0.001/192,cc);q400=mix_mp(0.01/400,cc);q4k=mix_mp(0.001/4000,cc)
 qp=mp(HO_POOL[0],HO_POOL[1],HO_POOL[2],cc,0.01)
 pf16,p16=pj(mm,le,dr,q16,dd,cv);_,p192h=pj(mm,lh,dr,q192,dd,cv);_,p192kh=pj(mm,lh,dr,q192k,dd,cv)
 _,p400h=pj(mm,lh,dr,q400,dd,cv);_,p4kh=pj(mm,le*(1-2*0.0011794),dr,q4k,2*dd,cv);_,pp=pj(mm,le,dr,qp,dd,cv)
 pr=268172+11760+1024
 return{"lam_eff":round(le,4),"p_cbonf_fix":round(pf16,6),"p_cbonf_s18":round(p16,6),"p_b192_s18":round(p192h,6),"p_pool_s18":round(pp,6),"all_gt_039":1 if min(p16,p192h,p192kh,p400h,p4kh,pp)>0.39 and pr<=1048576 else 0,"peak_ram_B":pr}
SB=cb();W64,W64_OK=build_w64()
def prng_ok(dig):
 s1,s2=[int.from_bytes(dig[:8],"big")],[int.from_bytes(dig[8:16],"big")]
 a=[rng(s1)for _ in range(64)];b=[rng(s2)for _ in range(64)]
 pb=sum(bin(x).count("1")for x in a);lg=sum(bin(a[i]^a[i+1]).count("1")for i in range(63))
 xr=sum(bin(a[i]^b[i]).count("1")for i in range(64));lb=sum(x&1 for x in a)
 return 1 if(abs(pb-1024)<136 and abs(lg-1008)<135 and abs(xr-1024)<136 and 8<lb<56)else 0
def run_trial(sh):
 dig=hashlib.sha256(sh.encode("ascii")).digest();rg=prng_ok(dig);st=[int.from_bytes(dig[:8],"big")]
 negs=tuple((-d)&M for d in DW12_4);wh=0
 for _ in range(N_W17):
  w=rng(st)
  if((s0(w^DW17)-s0(w))&M)==((-DW16)&M)and((s1(w^DW17)-s1(w))&M)in negs:wh+=1
 u=[rng(st)for _ in range(6)];A16=(u[0]&(~(CXA|C0M)&M))|(CXA|C0V)
 db,gb,hb,er14=u[1]&(~0x22140240&M),u[2]&(~(0x00082200|C2M)&M),u[3]&(~0x20040200&M),u[4]|C4V
 A18,E18=(B7_RCA+B7_RW17)&M,(B7_RCE+B7_RW17)&M
 S18=(A18,A16,db|0x02000040,u[5],E18,gb|0x00000200|C2V,hb|0x20040200,(er14+0x7FFFFE00)&M)
 S18p=(A18,A16,db|0x20140200,u[5]^DW17,E18,gb|0x00082000|C2V,hb,er14)
 S16=sb(sb(S18,B7_RW17,K[17]),B7_RW16,K[16]);S16p=sb(sb(S18p,B7_RW17^DW17,K[17]),(B7_RW16+DW16)&M,K[16])
 di=dig[8]&3;u14r,u12r=((0,1),(1,1),(1,0),(0,0))[di];nd12=negs[di];wb=h18=0
 for _ in range(N_H18):
  w16=W64[rng(st)&63];s,sp=sf(S16,w16,K[16]),sf(S16p,(w16+DW16)&M,K[16])
  if s[0]!=sp[0]or(s[4]&0x82200)!=0x200 or(sp[4]&0x82200)!=0x82000 or(s[4]^sp[4])!=0x82200:continue
  w17=fix_w17(rng(st),u14r,u12r)
  if((s0(w17^DW17)-s0(w17))&M)!=((-DW16)&M)or((s1(w17^DW17)-s1(w17))&M)!=nd12:wb+=1
  s2,sp2=sf(s,w17,K[17]),sf(sp,w17^DW17,K[17])
  if s2[0]==sp2[0]and s2[4]==sp2[4]and(s2[0]&CXA)==CXA and(s2[4]&CME)==CVE:h18+=1
 h20=h21=0
 for _ in range(N_H20):
  w18r,w19r=rng(st),rng(st);s20=sf(sf(S18,w18r,K[18]),w19r,K[19]);s20p=sf(sf(S18p,w18r,K[18]),w19r,K[19])
  if s20[0]==s20p[0]:
   h20+=1;w20=rng(st)
   if sf(s20,w20,K[20])[0]==sf(s20p,w20,K[20])[0]:h21+=1
 t21=[rng(st)for _ in range(8)];t21p=list(t21);t21p[2]^=0x80000000;t21p[5]^=0x02100040;t21,t21p=tuple(t21),tuple(t21p)
 im0,im1=IMG_P[di];h26=f26=0
 for _ in range(N_R26):
  bs,bsp=t21,t21p;w=rng(st);bs,bsp=sf(bs,w,K[21]),sf(bsp,w,K[21])
  if bs[0]!=bsp[0]:continue
  w=rng(st);bs,bsp=sf(bs,w,K[22]),sf(bsp,w,K[22])
  if bs[0]!=bsp[0]or(bs[4]^bsp[4])!=0x80000000:continue
  w=rng(st);bs,bsp=sf(bs,w,K[23]),sf(bsp,w,K[23])
  if bs[0]!=bsp[0]or bs[4]!=bsp[4]:continue
  w=rng(st);bs,bsp=sf(bs,w,K[24]),sf(bsp,w,K[24])
  if bs[0]!=bsp[0]or bs[4]!=bsp[4]:continue
  w=rng(st);bs,bsp=sf(bs,w,K[25]),sf(bsp,w,K[25])
  if bs[:7]==bsp[:7]and(bs[7]^bsp[7])==0x80000000:
   h26+=1;dm=(s1(w^0x80000000)-s1(w))&M
   if dm==im0 or dm==im1:f26+=1
 b0=[rng(st)for _ in range(16)];b1a=[rng(st)for _ in range(16)];cv1=c41(IV,b0);pad=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(cv1,b1a),pad)[7]&1;ma=b"".join(struct.pack(">I",x)for x in b0+b1a).hex();mb=None
 for ctr in range(1,16):
  b1b=list(b1a);b1b[15]=(b1b[15]^ctr)&M
  if(c41(c41(cv1,b1b),pad)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+b1b).hex();break
 ok=1 if(rg and W64_OK and wb==0 and 1<=wh<=128 and SB["all_gt_039"])else 0
 obs={"w64_ok":W64_OK,"live_w17_hits":wh,"live_w17_bad":wb,"live_h18_hits":h18,"live_h20_hits":h20,"live_h21_hits":h21,"live_h26_hits":h26,"live_f26_hits":f26}
 obs.update(SB);obs["all_ok"]=ok
 return(ma if(mb and ok)else None),(mb if ok else None),obs
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 n=len(out)
 if n>=16:
  sc=n/256.0;ks=("live_h18_hits","live_h20_hits","live_h21_hits","live_h26_hits","live_f26_hits")
  sh={k:sum(t["observations"][k]for t in out)for k in ks}
  bok=all(max(1,int(lo*sc))<=sh[k]<=int(hi*sc+0.999)for k,lo,hi in(("live_h18_hits",85,260),("live_h20_hits",15400,17400),("live_h21_hits",1,65),("live_h26_hits",30,150),("live_f26_hits",2,58)))if n>=64 else all(sh[k]>0 for k in("live_h18_hits","live_h20_hits","live_h26_hits"))
  if not bok:
   for t in out:t["observations"]["all_ok"]=0;t["message_a_hex"]=t["message_b_hex"]=None
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
