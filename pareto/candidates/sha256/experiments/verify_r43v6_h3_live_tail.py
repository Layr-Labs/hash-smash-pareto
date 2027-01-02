import hashlib,json,math,sys
M=0xffffffff;F=0xffffffffffffffff
K20=(0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70)
MX=(4,0x8004,0x20004,0x28004,0x200004,0x208004,0x220004,0x228004,0x8400104,0x8408104,0x8420104,0x8428104,0x8600104,0x8608104,0x8620104,0x8628104)
TB=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
D4=(0x1fb000,0x1fd000,0x203000,0x205000);D4B=((0,0),(0,1),(1,0),(1,1))
S20L=(2952725186,3210148852,2449578205,624596956,3796320856,1803984542,1052078612,2841716897)
S20R=(2952725186,3210148852,2954205853,2772080604,3796320856,1804516510,514945044,694233761)
WL20=(2690472789,4260768009,1517249400,2565012250,4037325412,256448534,440954198,1272327183,4243761756,3395099311,2274660416,3887765304,369393469,2357943348,4023505798,2317514505,3293194872,502880835,727162755,818081901,626878110,3648656963,1626284263)
S43=(2942689617,1864108931,2950556939,2247612468,1322475890,2038667138,284421718,3971292761)
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def rn(s,w,k):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
def bc(a,b,x):
 q=a+b;c=1.;z=1.-q*x/(a+1.);d=1./(1e-300 if abs(z)<1e-300 else z);h=d
 for m in range(1,201):
  m2=2*m
  for nm in(m*(b-m)*x/((a-1.+m2)*(a+m2)),-(a+m)*(q+m)*x/((a+m2)*(a+1.+m2))):
   d=1.+nm*d;c=1.+nm/c;d=1./(1e-300 if abs(d)<1e-300 else d);c=1e-300 if abs(c)<1e-300 else c;dl=d*c;h*=dl
  if abs(dl-1.)<=1e-12:break
 return h
def bi(a,b,x):
 if x<=0.:return 0.
 if x>=1.:return 1.
 bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1.-x))
 return bt*bc(a,b,x)/a if x<(a+1.)/(a+b+2.) else 1.-bt*bc(b,a,1.-x)/b
def cl(k,n,al):
 if k<=0:return 0.
 if k>=n:return al**(1./n)
 lo,hi=0.,k/n
 for _ in range(70):
  md=0.5*(lo+hi)
  if bi(k,n-k+1,md)<al:lo=md
  else:hi=md
 return lo
DK=0x80000000;EXT=0x58e3dd9e;K19=0x240ca1cc;W19=0xd2221ae6;A19=0xad57e708;E19=0x9301260f
S0D=S0(DK);X22=S1(DK);ME2=S1(X22);E12=ME2&S0D;E22=ME2&(~S0D&M);DE16=DK^E12
MA=S0D|X22;APM=DK|MA;A1_=X22&0xffefffff;A2_=S0D|0x100000;DC20=(A2_-A1_)&M;DE22=(DC20-S0D)&M
TW=[m^sum(TB[j]for j in range(6)if(k>>j)&1)for m in MX for k in range(64)]
def main():
 inp=sys.stdin.read()
 qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h3v6:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 L,R=S20L,S20R
 for i in range(23):
  w=WL20[i];L=rn(L,w,K20[i]);R=rn(R,(w+DK)&M if i==8 else w,K20[i])
 tok=int(L==R==S43 and((S20R[7]>>9)&1)==1 and((S20L[7]>>9)&1)==0)
 e0=e1=0
 for m in range(32):
  e=sum(1<<b for j,b in enumerate((9,13,18,19,29))if(m>>j)&1)
  dc=((e&E22)-((e&E12)^((~e&M)&S0D)))&M;e0+=((DK+0x7ffffe00+dc)&M)==0;e1+=((DK+0x80000200+dc)&M)==0
 eok=int(e0==0 and e1==2);t0=(-s0(DK))&M;kwL=(K19+W19)&M;kwR=(kwL+DK)&M
 cw=nw=ct=nt=cok=nok=c20=n20=c21=n21=c22=cx=n22=c23=n23=c24=n24=c25=n25=c26=n26=c27=n27=c28=n28=0;pt_=[]
 for tr in qs:
  t=int(tr["trial"]);st=int.from_bytes(bytes.fromhex(tr["seed"])[:8],"little")or 0x42696942
  def u():
   nonlocal st;st=(st*6364136223846793005+1442695040888963407)&F;return(st>>32)&M
  d14=D4[t&3];b14,b12=D4B[t&3];ci=(t&15)<<6
  for _ in range(64):
   w=u();nw+=1;cw+=((s0((w+DK)&M)-s0(w))&M)==t0 and((s1(w)-s1((w+DK)&M))&M)==d14
  for _ in range(32):
   w=u();nt+=1;ct+=((s1(w)-s1((w+DK)&M))&M)==d14
  h20=0;sok=1
  for j in range(96):
   wr=TW[ci|(j&63)];w=u();b3=(w>>31)&1
   w^=((((w>>14)^b3^1^(w>>3))&1)<<3)|((((w>>27)^b3^1^(w>>10))&1)<<10)|((((w>>20)^b3^1^(w>>16))&1)<<16)|((((w>>8)^b3^1^(w>>6))&1)<<6)|((((w>>24)^b3^b14^(w>>1))&1)<<1)|((((w>>29)^b3^b12^(w>>22))&1)<<22)
   if((s0((w+DK)&M)-s0(w))&M)!=t0 or((s1(w)-s1((w+DK)&M))&M)!=d14:sok=0
   A8=(u()&~EXT)|APM;AL7=(u()&~MA)|A1_;AR7=(AL7&~MA)|A2_;gb=u()&~EXT
   EL8=(gb&~ME2)|E12;ER8=(gb&~ME2)|E22;EL7=(u()&~S0D)|S0D;ER7=EL7&~S0D;ER6=u()|0x200;EL6=ER6^DE16;AL6=u();AR6=AL6^DK
   sa=S0(A8);TL=(A19-sa-((A8&AL7)^(A8&AL6)^(AL7&AL6)))&M;TR=(A19-sa-((A8&AR7)^(A8&AR6)^(AR7&AR6)))&M
   Lw=(EL8+wr)&M;Rw=(ER8+wr)&M;Aw=(A8+wr)&M
   hL=(TL-S1(EL8)-kwL-((EL8&EL7)^((~EL8&M)&EL6)))&M;hR=(TR-S1(ER8)-kwR-((ER8&ER7)^((~ER8&M)&ER6)))&M
   tL=(hL+S1(Lw)+((Lw&EL7)^((~Lw&M)&EL6))+K19+w)&M;tR=(hR+S1(Rw)+((Rw&ER7)^((~Rw&M)&ER6))+K19+((w+DK)&M))&M
   aL=(tL+S0(Aw)+((Aw&AL7)^(Aw&AL6)^(AL7&AL6)))&M;aR=(tR+S0(Aw)+((Aw&AR7)^(Aw&AR6)^(AR7&AR6)))&M
   eL=(E19-TL+tL)&M;eR=(E19-TR+tR)&M;nok+=1
   if aL==aR and eL==eR:cok+=1
   else:sok=0
   d1=((ER6-EL6)+((eL&Rw)^((~eL&M)&ER7))-((eL&Lw)^((~eL&M)&EL7)))&M
   d2=(((aL&Aw)^(aL&AR7)^(Aw&AR7))-((aL&Aw)^(aL&AL7)^(Aw&AL7)))&M;n20+=1
   if((DK+d1)&M)==0 and((d1+d2)&M)==DK:c20+=1;h20+=1
  for _ in range(64):
   a=u();f=u();g0=(u()&~ME2)|E12;h0=(u()&~S0D)|S0D;e=u();b=u();c=u();gR=(g0&~ME2)|E22;hR=h0&~S0D;ne=~e&M
   d1=((hR-h0)+((e&f)^(ne&gR))-((e&f)^(ne&g0)))&M;ad=a^DK
   d2=((S0(ad)-S0(a))+((ad&b)^(ad&c)^(b&c))-((a&b)^(a&c)^(b&c)))&M;n21+=1
   if((d1+d2)&M)==0 and((DC20+d1)&M)==DE22:c21+=1
  for _ in range(192):
   e2=u();e1=u()&~0x82200;e0_=u()&~0x200c2000;e9=(u()&~ME2)|E12;e2R=(e2+DE22)&M;e9R=(e9&~ME2)|E22;n22+=1
   if((e9R-e9)+(S1(e2R)-S1(e2))+((e2R&e1)^((~e2R&M)&e0_))-((e2&e1)^((~e2&M)&e0_)))&M==0:
    a2=u();a1=u();a0=u()
    if((a2&(a1^DK))^(a2&a0)^((a1^DK)&a0))==((a2&a1)^(a2&a0)^(a1&a0)):c22+=1;cx+=(e2R^e2)==X22
  for _ in range(64):
   e3=u();e2=(u()|0x2000040)&~0x100000;e1=u();a3=u();a2=u();a1=u();n23+=1
   c23+=((e3&(e2^X22))^((~e3&M)&e1))==((e3&e2)^((~e3&M)&e1))and((a3&a2)^(a3&(a1^DK))^(a2&(a1^DK)))==((a3&a2)^(a3&a1)^(a2&a1))
  for _ in range(32):
   e4=u();e3=u();e2=(u()|0x2000040)&~0x100000;n24+=1;c24+=((e4&e3)^((~e4&M)&(e2^X22)))==((e4&e3)^((~e4&M)&e2))
  for _ in range(64):
   e5=u();e4=u();e3=u();e2=(u()|0x2000040)&~0x100000;n25+=1
   c25+=(((e2^X22)-e2)+(S1(e5^DK)-S1(e5))+(((e5^DK)&e4)^((~(e5^DK)&M)&e3))-((e5&e4)^((~e5&M)&e3)))&M==0
  for _ in range(16):
   e6=u();e5=u();e4=u();n26+=1;c26+=((e6&(e5^DK))^((~e6&M)&e4))==((e6&e5)^((~e6&M)&e4))
  for _ in range(16):
   e7=u();e6=u();e5=u();n27+=1;c27+=((e7&e6)^((~e7&M)&(e5^DK)))==((e7&e6)^((~e7&M)&e5))
  for _ in range(4):
   s=[u()for _ in range(8)];w=u();n28+=1;oL=rn(s,w,K20[8]);oR=rn(s[:7]+[s[7]^DK],(w+DK)&M,K20[8]);c28+=oL[0]==oR[0]and oL[4]==oR[4]
  pt_.append((t,h20,sok))
 cs=((c20,n20),(c21,n21),(c22,n22),(c23,n23),(c24,n24),(c25,n25),(c26,n26),(c27,n27),(c28,n28))
 p=[k/n for k,n in cs];prod=lcp=1.;al=0.01/9.
 for v in p:prod*=v
 for k,n in cs:lcp*=cl(k,n,al)
 pw=cw/nw;pt=ct/nt;x3=cx/c22 if c22 else 0.
 ok=int(tok and eok and cok==nok and x3==1. and c28==n28 and prod>=5.5e-13 and lcp>=1e-13 and pw>=0.008 and pt>=0.08)
 p23_28_ok=int(0.02<=p[3]<=0.15 and 0.05<=p[4]<=0.25 and 0.02<=p[5]<=0.15 and 0.3<=p[6]<=0.7 and 0.3<=p[7]<=0.7 and p[8]==1.0);j=[{"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"r20_hits_t":h,"ok19_t":sk,"tail_ok":tok,"er16_ok":eok,"p_w19_live":round(pw,6),"p_t30_live":round(pt,6),"p20_live":round(p[0],7),"p21_live":round(p[1],7),"p22_live":round(p[2],7),"p22_xor3_frac":round(x3,4),"p25_live":round(p[5],6),"p23_28_ok":p23_28_ok,"p_s20_s29_live":float(f"{prod:.6e}"),"p_s20_s29_lcb01_live":float(f"{lcp:.6e}"),"complete":int(ok and sk and p23_28_ok)}}for t,h,sk in pt_]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
