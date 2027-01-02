#!/usr/bin/env python3
"""Live pure-Python regen of primary[0..1]+xseed[0] (W_CV_sub=8, 24 CVs) matching r39_w2_pkg_v7ac.c."""
import json,sys
M,M64=0xffffffff,0xffffffffffffffff
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
O8=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c)
RM={0x40017cc1:0,0x3ffe8341:1,0x400184c1:2,0x400284c1:3,0x40027cc1:4,0x3ffd8341:5,0x3ffe7b41:6,0x3ffd7b41:7,0x3ffd8441:8,0x3ffe8441:9,0x3ffd7c41:10,0x3ffe7c41:11,0x40017bc1:12,0x400183c1:13,0x40027bc1:14,0x400283c1:15}
W6=(600,512,345,345,344,256,256,256,341,341,340,340,272,272,272,272)
A4,A5,A6,A7,E8,E9,E10,E11=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100
W14,W15,G16,G17,FA,F0,F1,FT,D9w,DB,OT,DT,PR=0xe0f43016,0x538d83d9,0x7d7caace,0x3b283423,0x3ffe3c0f,0x76fa8983,0x76fa8a03,0x06020000,0xeeffe000,0xebfbc9a8,0x80,0x08000400,0x00200000
E5,F5,E6,F6,A17,E7,F7,D5,D1,EB,L4,L5,L6,R6,D8,D9=0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xcfa71a15,0xfbcdc570,0xfac58d71,0xe0040000,0x2013fe40,0x7856f806,0xfcccee0e,0x8febcbbe,0xc647ca46,0xc045ca46,0x80000000,0x00100040
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda e,f,g:g^(e&(f^g))
mj=lambda a,b,c:b^((a^b)&(b^c))
SW=s1(W14);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6=(A6-S0(A5))&M
C3=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11]-E7B)&M;CG=(G17-s1(W15))&M;CC9=(G16-SW+K[0])&M
KC=(E10-A6-S1(E9)-K[10]-C6)&M;EM=(E8-A4-K[8])&M
SC=tuple(((E7B>>b)&1,(C3>>b)&1,(A4>>b)&1,(A5>>b)&1,(E8>>b)&1,(E9>>b)&1,(0x4a106040>>b)&1 if(0x7f106040>>b)&1 else-1,(0x14044080>>b)&1 if(0x14044aa8>>b)&1 else-1)for b in range(32))
fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
fw=lambda a,b,c,m:(a^c^m,a|c)if b else(a^c,a&c)
dq=lambda w:not((((w>>20)^(w>>16)^(w>>31))|((w>>10)^(w>>27)^(w>>31))|((w>>3)^(w>>14)^(w>>31)))&1)
def s6(s):
 s=(s+0x9e3779b97f4a7c15)&M64;z=((s^(s>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64;return s,(z^(z>>31))&M64
def c3(m,j):
 a,b,c,d,e,f,g,h=IV;w=list(m);w[15]=j
 for i in range(16,39):w.append((w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M)
 for i in range(39):k=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;l=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+k)&M,c,b,a,(k+l)&M
 return tuple((IV[i]+v)&M for i,v in enumerate((a,b,c,d,e,f,g,h)))
def s3(e,R,t):
 u=(C6+e)&M;o=[];d=[(0,0,0,0,0,0,0)]
 while d:
  b,f,v,w,y,z,A=d.pop()
  if b==32:o.append(f);continue
  B,C,a,g,h,E,i,j=SC[b];G,k,H,I=(u>>b)&1,(e>>b)&1,(R>>b)&1,(t>>b)&1
  for x in(0,1):
   l=B+x+v;c=l&1
   if i>=0 and c!=i:continue
   m=C-x-A
   if j>=0 and(m&1)!=j:continue
   n=(g&a)|(g&x)|(a&x);p=G-n-w;q=p&1
   if b==31 and c!=q:continue
   r=((a&x)|(a&k)|(x&k))-(c if h else q)-y
   if(r&1)!=H:continue
   s=(h if E else c)-n-z
   if(s&1)==I:d.append((b+1,f|(x<<b),l>>1,p<0,r<0,s<0,m<0))
 return o
def s8(b,d):
 g,i,f=(E7+d)&M,(F7+d)&M,(A17+d)&M;h=(EB+S1(g)-S1(E7)+ch(g,E6,E5)-ch(E7,E6,E5))&M
 c=(h+b)&M;a=(h+S0(f)+mj(f,L6,L5)-L4+b)&M;e=(D5+ch(c,i,F6)-ch(c,g,E6))&M
 return(D1+e)&M==D9 and((e+S0((a+D8)&M)-S0(a)+mj((a+D8)&M,f,R6)-mj(a,f,L6))&M)==0
def sw(T,R,a0,a1,cw2,cp0,id6,f1,st):
 st[4]+=1;m3,fd,dp=(id6>>4)&3,(id6>>2)&3,id6&1;d17,d23=fd>>1,fd&1;H=[(cw2>>i)&1 for i in range(32)];y=[1^H[i]for i in range(9)]
 u0,u1,ci=y[0],y[1]^1,y[1];u2,ci=y[2]^ci,y[2]&ci;u3,c4=y[3]^ci^1,y[3]|ci
 def pc(fl):
  if fl:
   u4,c=fw(10,y[4],15 if c4 else 0,15);u5,c=fw(12,y[5],c,15);u6,c=(c,15)if y[6]else(c^15,c)
   u7,c=((c,15)if y[7]else(c^15,c))if f1 else((c^15,c)if y[7]else(c,0));l,lc,h,hc=(c^15,c,c,15)if y[8]else(c,0,c^15,c)
   return u4|u4<<4,u5|u5<<4,u6|u6<<4,u7|u7<<4,l|h<<4,(lc|hc<<4)^255
  u4,c5=15 if y[4]^c4 else 0,y[4]&c4;u5,c6=15 if y[5]^c5^1 else 0,y[5]|c5
  u6,c=fw(10,y[6],15 if c6 else 0,15);u7,c=((c,15)if y[7]else(c^15,c))if f1 else((c^15,c)if y[7]else(c,0));u8,rc=fw(12,y[8],c,15);return u4,u5,u6,u7,u8,rc^15
 p8,p4=pc(1),pc(0);o=(cp0+cw2-KC+O8[0]+0x1366dd)&0x3fffff;bw0=u0|u1<<1|u2<<2|u3<<3;cw9,c10,c11,c12,c13=H[9:14];c12t,c13t=c12^((2-m3)&1),c13^(((2-m3)>>1)&1)
 for oi in range(18):
  ov=O8[oi]
  if oi:o=(o+ov-O8[oi-1])&0x3fffff
  co=(cp0+ov)&M;z0,I=u0^(o&1),u0&(o&1);z1,I=fa(u1,(o>>1)&1,I);z2,I=fa(u2,(o>>2)&1,I);z3,c4_=fa(u3,(o>>3)&1,I)
  def op(pp,r,a):
   u4,u5,u6,u7,u8,c9=pp;z4,c=fw(u4,(r>>4)&1,a if c4_ else 0,a);z5,c=fw(u5,(r>>5)&1,c,a);z6,c7=fw(u6,(r>>6)&1,c,a);J=u7^(a if z0^u3 else 0);Y=(u4^u8)^(a if z1 else 0)
   return pp,(z4,z5,z6,c7,J,Y,(a if u2 else 0)^Y^u8^z5,u5^(a if z2 else 0),u6^(a if z3 else 0),z5^u6^u8)
  o8=op(p8,o,255);rR0=(o+0x20)&0x3fffff;o4=op(p4,rR0,15)
  for ot in(0,1):
   d0,c0=(ov+(OT if ot else 0))&M,(co+(OT if ot else 0))&M;d1,c1=(d0+DT)&M,(c0+DT)&M
   for ij,rr_,oa,sh,a in((0,o,o8,0,255),(1,o,o8,4,15),(0,rR0,o4,0,15),(1,rR0,o4,2,3)):
    ro=(rr_+(OT if ot else 0)+(0x300 if ij else 0))&0x3fffff;u4v,u5v,u6v,u7v,u8v,c9v=[x>>sh for x in oa[0]];z4,z5,z6,c7,J,Y,u12b,u5z,u6z,zu6=[x>>sh for x in oa[1]]
    z7,c8=fw(u7v,(ro>>7)&1,c7,a);z8,c9z=fw(u8v,(ro>>8)&1,c8,a);Z=[(ro>>i)&1 for i in range(9,22)];dtc=Z[1]&Z[2]&Z[3]&Z[4]
    if dtc:ro1=(ro+DT)&0x3fffff;ry=[(ro1>>i)&1 for i in range(9,22)];cf=((Z,0,d0,d1,c0,c1,0),(ry,0,d1,d1,c1,c1,1))
    else:ry=list(Z);ry[2]^=Z[1];ry[3]^=Z[1]&Z[2];ry[4]^=Z[1]&Z[2]&Z[3];cf=((Z,1,d0,d1,c0,c1,0),)
    u15b,u11b,u17p,u13p,c18b=z8^z4^u5v^u7v,(a if u1 else 0)^J^u7v^z4,z6^u7v,(a if u3 else 0)^z6,u6z^z7^u4v^J
    for rx,dtv,dv0,dv1,cv0,cv1,iss in cf:
     R14,R15,R16,R17,R18,R19,R20,R21=rx[5:];p18=J^(a if R18 else 0);P=c18b^(a if R18 else 0);cy19=J|P if R18 else J&P;p19=Y^(a if R19 else 0);z19_0,cy20=fw(Y,R19,cy19,a);P20=p18&p19;u15_0=u15b^z19_0;m14=a if u0^R14 else 0
     for b9 in((0,)if ij else(0,1)):
      u9v,c10v=(c9v if cw9 else c9v^a,c9v if cw9 else 0)if b9 else(c9v^(a if cw9 else 0),a if cw9 else c9v)
      z9,u=fw(u9v,rx[0],c9z,a);u20=u9v^u5z;u16b=z9^zu6;u17b=u17p^u9v;u13b=u13p^u20^u9v;e=c10v^(a if c10 else 0);ca0=a if c10 else c10v;f=e^a;ca1=c10v if c10 else 0
      d,n=fw(e,rx[1],u,a);s=d^a;A=d if iss else s;B=s if iss else d
      C=n if iss else(e&u if rx[1]else e|u);m=f|u if rx[1]else f&u;E=m if iss else(f&u if rx[1]else f|u)
      t=e^u6z;Q=t^a;p20=u20^(a if R20 else 0);z20_0,cy21=fw(u20,R20,cy20,a);P210=P20&p20;cz21=cy21^(a if R21 else 0);z21_00=t^cz21;u16_0=u16b^z20_0;u17z=u17b^d;u17_00=u17z^z21_00;c14_00=m14^u17z^cz21
      for b in(0,1):
       c18=P^(a if b else 0);u15=u15_0^(p18 if b else 0);u16=u16_0^(P20 if b else 0);g=u17_00^(P210 if b else 0);G=(c14_00^(P210 if b else 0))^(a if b else 0);k=g^a;w=G^a
       ci=a if b&R14 else(G if b^R14 else 0);L,I=fw(u15,R15,ci,a);N,I=fw(u16,R16,I,a);U,cyA=fw(g,R17,I,a);cyB=k|I if R17 else k&I;z17B=U^a
       V,W,u13A=u11b^L,u12b^N,u13b^U;u13B=u13A^a;ocA,ocB=(cyA^c18)^a,(cyB^c18)^a;cs=[]
       def ad(i3,oc,u10v,O,z,X,u17_,u21_,za,zc,ka,kc,z5,z6,z7,cf_,ca):
        if oc:
         c_=O|ca if c11 else O&ca;p=z^c_;q=X^(z|c_ if c12 else z&c_);m_=oc&(p if c12t else p^a)&(q if c13t else q^a)
         if m_:cs.append((i3,m_,u10v,O,z,X,u17_,u21_,za,zc,ka,kc,z5,z6,z7,cf_))
       ad(0,ocA,e,V,W,u13A,g,t,d,A,n,C,L,N,U,G,ca0)
       ad(1,ocB,f,V,W,u13B,k,Q,s,B,m,E,L,N,z17B,G,ca1)
       if b+R14==1:
        z15C,I=fw(u15,R15,w,a);z16C,I=fw(u16,R16,I,a);z17C,cyC=fw(k,R17,I,a);cyD=g|I if R17 else g&I;u11C,u12C,u13C=u11b^z15C,u12b^z16C,u13b^z17C
        ad(1,(cyC^c18)^a,e,u11C,u12C,u13C,k,t,d,A,n,C,z15C,z16C,z17C,w,ca0)
        ad(0,(cyD^c18)^a,f,u11C,u12C,u13C^a,g,Q,s,B,m,E,z15C,z16C,z17C^a,w,ca1)
       else:
        ad(1,ocB,e,V,W,u13B,k,t,d,A,n,C,L,N,z17B,w,ca0)
        ad(0,ocA,f,V,W,u13A,g,Q,s,B,m,E,L,N,U,w,ca1)
       for i33,om,u10v,O,z,X,u17_,u21_,z10a,z10c,c11a,c11c,z15_,z16_,z17_,c14_ in cs:
        while om:
         lb=om&-om;ln=lb.bit_length()-1;om^=lb;b11,b12,_,b15,b16,b17,b18,b19=[(v>>ln)&1 for v in(O,z,X,u15,u16,u17_,J,Y)]
         c15=fa(b,H[14],c13&_ if m3==0 else c13|_)[1];a15,c16=fa(b15,H[15],c15);a16,c17=fa(b16,H[16],c16);a17,c18_=fa(b17,H[17],c17);a18,c19=fa(b18,H[18],c18_);a19,c20=fa(b19,H[19],c19)
         if((a18&a19)&(d17|a17))|(((a15&a16)^1)&(d17^a17)):continue
         b10,b20,b21=[(v>>ln)&1 for v in(u10v,u20,u21_)];u22,u23,u24,u25=u1^b18^((z15_>>ln)&1),u2^b19^((z16_>>ln)&1),u3^b20^((z17_>>ln)&1),b10^((z7>>ln)&1)^b
         c21=fa(b20,H[20],c20)[1];c22=fa(b21,H[21],c21)[1];a22,c23=fa(u22,H[22],c22);a23,c24=fa(u23,H[23],c23);a24,c25=fa(u24,H[24],c24);a25,c26=fa(u25,H[25],c25)
         if a25 or not((not((a22&(a23|a24))|(a23&a24)))if d23 else((a22^a24)&(not(a23&a24)))):continue
         bc14=(c14_>>ln)&1;fn=[]
         for fl,dv,cpv,i3,z10x,c11x,aa in((1,dv0,cv0,i33,z10a,c11a,rx),(dtv,dv1,cv1,i33^1,z10c,c11c,ry)):
          if fl:
           qc1=(c11x>>ln)&1;qc2=fa(b11,aa[2],qc1)[1];qc3=fa(b12,aa[3],qc2)[1]
           if fa(_,aa[4],qc3)[1]==bc14:fn.append((dv,cpv,i3,(z10x>>ln)&1,aa[2],aa[3],aa[4],qc1,qc2,qc3))
         if not fn:continue
         u26,u27=((z8>>ln)&1)^b15^b11,((z9>>ln)&1)^b16^b12;c27=fa(u26,H[26],c26)[1];c28=fa(u27,H[27],c27)[1];a21=b21^H[21]^c21
         u49=sum(((v>>ln)&1)<<(4+j)for j,v in enumerate((u4v,u5v,u6v,u7v,u8v,u9v)))
         for dv,cpv,i3,zb,q1,q2,q3,k1,k2,k3 in fn:
          u28=zb^b17^_
          if(u28^H[28]^c28)!=(1-dp):continue
          w2=bw0|u49|b10<<10|b11<<11|b12<<12|_<<13|b<<14|b15<<15|b16<<16|b17<<17|b18<<18|b19<<19|b20<<20|b21<<21|u22<<22|u23<<23|u24<<24|u25<<25|u26<<26|u27<<27|u28<<28|(b11^q1^k1^b18^b)<<29|(b12^q2^k2^b19^b15)<<30|(_^q3^k3^b20^b16)<<31
          sy=s0(w2);wa=(cpv-sy)&M;wb=(wa-PR)&M;a2=(w2+cw2)&M
          for fl,wv,dd in((((not i3)or(not a21))and dq(wa),wa,dv),((i3 or(not a21))and dq(wb),wb,(dv-PR)&M)):
           if not fl or(((wv+a2)>>30)&1):continue
           for S in s3(a2,R,(sy-w2-((cp0+dd+cw2-KC)&M))&M):
            w11=(C3-S)&M;i16=RM.get((s0((w11+DB)&M)-s0(w11))&0x7fffffff)
            if i16 is None:continue
            st[5]+=1;e7=(E7B+S)&M;e6=(C6+a2-mj(A5,A4,S))&M;e4=(a0+A4-S0(S)-mj(S,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,S,a2))&M
            if dq((EM-e4-S1(e7)-ch(e7,e6,e5))&M):
             st[6]+=1;st[8]+=W6[i16];e0=(T[3]+a0-S0(T[0])-mj(T[0],T[1],T[2]))&M;e1=(T[2]+a1-S0(a0)-mj(a0,T[0],T[1]))&M;e2=(T[1]+a2-S0(a1)-mj(a1,a0,T[0]))&M
             if s8(((a2-S0(a1)-mj(a1,a0,T[0])-T[5]-S1(e1)-ch(e1,e0,T[4])-K[2])+s0((S-S0(a2)-mj(a2,a1,a0)-T[4]-S1(e2)-ch(e2,e1,e0)-K[3])&M)+w11+SW)&M,dd):st[7]+=1
def sc(y,c):
 if not c:return list(y)
 d=(c&-c).bit_length()-1;o=list(y);a=0
 for b in range(d,31):
  if b==d:o[b]=y[b]^0xffff;a=o[b]
  elif not((c>>b)&1):o[b]=y[b]^a;a=(y[b]^0xffff)&a
  else:o[b]=(y[b]^a)^0xffff;a=(y[b]^0xffff)|a
 return o
def p9(a,b):return(FA|(((a>>6)&7)<<4)|((a&7)<<7)|(((a>>3)&7)<<14))^(((b&1)<<31)|(((b>>1)&1)<<30))
def rs(ms,idx,wcv):
 s=ms^(((idx+1)*0xd6e8feb86659fd93)&M64);aj=[]
 for _ in range(16):s,z=s6(s);aj.append(z&M)
 st=[0]*9;fb=[]
 def fl(bf):
  st[3]+=1;yb=[0]*31;w=vm=vf=0
  for i,(q,_,pp,_,_,_)in enumerate(bf):
   bt=1<<i;vm|=bt;vf|=bt if(pp>>4)&1 else 0;w|=bt if(pp>>1)&1 else 0;m=(q<<1)>>7;b=6
   while m and b<31:
    if m&1:yb[b]|=bt
    m>>=1;b+=1
  def fyb(vd,k,f1):
   X=0xffff;ym=[(sc(k,m3<<12),sc(sc(k,m3<<12),0x10000000))for m3 in range(3)]
   c7=[0]*2;c8=[0]*4;q7=[0]*2;Y=[0]*8;q8=[0]*4;J=[0]*16;q9=[0]*8;L=[0]*32;q10=[0]*16;l=[0]*32
   for e in(0,1):
    c7[e]=k[6]if e else 0;q7[e]=k[7]^c7[e]
    for A in(0,1):
     c8[e*2+A]=k[7]|c7[e]if A else k[7]&c7[e];q8[e*2+A]=k[8]^c8[e*2+A]
     for N in(0,1):
      r=e<<2|A<<1|N;Y[r]=k[8]|c8[e*2+A]if N else k[8]&c8[e*2+A];q9[r]=k[9]^Y[r]
      for c in(0,1):
       O=r<<1|c;J[O]=k[9]^((k[9]^Y[r])&(Y[r]^((w^(X if c else 0))^q9[r])));q10[O]=k[10]^J[O]
       for d in(0,1):B=O<<1|d;L[B]=k[10]|J[O]if d^c else k[10]&J[O];l[B]=k[11]^L[B]
   u24b=[(k[6]^(X if e else 0))^(w^(X if c else 0))for e in(0,1)for c in(0,1)]
   q91=[q9[r]^(w^(X if c else 0))^l[(r<<1|c)<<1|d]for r in range(8)for c in(0,1)for d in(0,1)]
   for m3 in range(3):
    for dp in(0,1):
     y=ym[m3][dp];y45=y[14]^y[15];y11,y12,y13,am,an,y16,ao,ap,aq,ar,y28,at,y30=y[11],y[12],y[13],y[14],y[15],y[16],y[24],y[25],y[26],y[27],y[28],y[29],y[30]
     for o in(0,1):
      for d in(0,1):
       for P in(0,1):
        c28=(ar if not P else X)if d else(ar if P else 0);R=y28^c28;ay=y28|c28;c30=at|ay if o else at&ay
        q29,q30=at^ay,y30^c30;E=q30^w;S=(ar^(X if P else 0))^(X if d else 0)^E;c13=y13^S;c14=y13|c13;az=am^c14
        for c in(0,1):
         A,aA=o^c,d^c
         for e in(0,1):
          u24=u24b[e*2+c]^S;aB=ao^u24;aC=ao|aB;Z=ap^aC^R;aa=Z^(q7[e]^(X if A^aA else 0));y14p=am^aa
          for N in(0,1):
           r=e<<2|A<<1|N;O=r<<1|c;B=O<<1|d;aD=(q10[O]^(X if aA else 0))^S^R;x11=(aD^(X if e^d else 0))^az
           c12=y11^((y11^L[B])&(L[B]^x11));ab=az&(y14p^l[B]);q15=y45^ab;x12=q15^q30^(q91[B]^(0 if e else X));y2c=y12^c12
           ok=((y12^c13)^(y2c&(c12^x12))^X)&vd
           if not ok:continue
           ac=q29^(X if o else 0);u14=aa^l[B];e51=q15^l[B];u12=y2c^e51^q9[r]^(E^(0 if e^c else X))
           aE=ap^((ap^aC)&(aC^(R^l[B])));bu1=e51^ac^(u14^(X if c else 0));aF=(bu1^(X if o else 0))^u12
           ob=ok&(((aq^((aq^aE)&(aE^aF)))^(X if P else 0))^X)
           if not ob:continue
           u26=aq^aE^aF;u11=x11^l[B];aG=(q8[e*2+A]^(X if N else 0))^u11^u26;al=am^ab;c16=an^((an^aG)&(an^al))
           mm=ob&(((w^aF^q29^aG)^(y16^c16))^X)
           while mm:
            lb=mm&-mm;n=lb.bit_length()-1;mm^=lb;_,i9,pp,fm,_,a=bf[n];pr,pl,Q=(pp>>1)&1,pp&1,(pp>>2)&3
            j,q9_,H,af,ag,ah,b1_,y9_=[(v>>n)&1 for v in(u14,q9[r],u12,aG,u11,u26,bu1,ac)]
            u9_,ai=c^pr,j^e^d;t,u4_,I,u2_=ai^c^1,y9_^af,q9_^u9_^H^d,q9_^j^e^N^1
            ad=((aD>>n)&1)^((az>>n)&1)^j^e^d^o;ae=u2_^((E>>n)&1)
            uu=[0,b1_,u2_,j^c,u4_,H^t^N,e,A,N,u9_,aA,ag,H,(S>>n)&1,j,af,I,(aD>>n)&1,ad,b1_^u4_^N,I^c,ai,u4_^ag^A,t,((ao>>n)&1)^((aB>>n)&1),((Z>>n)&1)^((l[B]>>n)&1),ah,d,(R>>n)&1,o,ae,c]
            G=(y16>>n)&1;cc0=G^((G^I)&(G^((c16>>n)&1)))
            for T in(0,1):
             fmm=fm&(0x0c if T else 0x03)
             if not fmm:continue
             u=T and Q not in(2,3);br=1 if u else 0;ck=cc0;o17=1
             for b in range(17,23):
              rb=(y[b]>>n)&1;U=rb^br if u else rb
              if u:br=(rb^1)&br
              if(uu[(b+7)&31]^uu[(b+18)&31]^uu[b+3])!=(uu[b]^U^ck):o17=0;break
              ck=U^((U^uu[b])&(U^ck))
             if not o17:continue
             r23=(y[23]>>n)&1;y23=r23^br if u else r23;s23=ae^ah^u9_;_c24=(aB>>n)&1
             for d23 in(0,1):
              fd=T<<1|d23
              if not((fmm>>fd)&1):continue
              V=y23^(1 if d23 and Q not in(1,3)else 0)
              if s23!=(t^V^ck)or(V^((V^t)&(V^ck)))!=_c24:continue
              uu[0]=ad^j^o;uv=sum(1<<bi for bi in range(32)if uu[bi]);pw=p9(i9,pl|pr<<1);dw=(pw-s0(uv))&M
              if((s0((dw+D9w)&M)-s0(dw))&M)==FT:
               t2=(S0(a[0])+mj(a[0],a[1],a[2]))&M;ak=(a[7]+S1(a[4])+ch(a[4],a[5],a[6]))&M;x=(a[3]-t2)&M;C=(-a[6]-K[1])&M;c9_=(CC9+ak+t2)&M
               h=(c9_-pw)&M;p=(h+x)&M;sm=(S0(h)+mj(h,a[0],a[1]))&M;tsm=(sm+S1(p)+ch(p,a[4],a[5])-C)&M
               Rv=(pw+tsm-CB-((s0(uv)-uv)&M))&M;i6=m3<<4|fd<<2|dp;f0=((F1 if f1 else F0)+(m3<<12)+(0x20000 if T else 0)+(0x800000 if d23 else 0)-(0x70000000 if dp else 0))&0x7fffffff
               if(Rv&0x7fffffff)==f0:W=(uv+tsm)&M;e1s=(a[2]+W-sm)&M;sw(a,Rv,h,W,(S0(W)+mj(W,h,a[0])+a[5]+S1(e1s)+ch(e1s,p,a[4])+K[2])&M,(CG-uv)&M,i6,f1,st)
  fyb(vm,yb,0)
  if vf:fyb(vf,sc(yb,0x80),1)
 for cvi in range(wcv):
  a=c3(aj,(aj[15]+cvi)&M);t2=(S0(a[0])+mj(a[0],a[1],a[2]))&M;ak=(a[7]+S1(a[4])+ch(a[4],a[5],a[6]))&M
  x=(a[3]-t2)&M;C=(-a[6]-K[1])&M;Y=(CC9+ak+t2)&M;cf=(-C-CB-F0)&M;ab=(Y-FA)&M;c05,al,c45,c55=a[0]&31,a[1]&31,a[4]&31,a[5]&31
  for ia in range(8):
   aa=(ab-(ia<<4))&M;ea=(aa+x)&M;pa=(FA+(ia<<4)+(mj(aa&31,c05,al)&31)+(ch(ea&31,c45,c55)&31)+cf)&31
   for ib in range(8):
    aib=(aa-(ib<<14))&M
    for ic in range(8):
     h=(aib-(ic<<7))&M;p=(h+x)&M
     if(pa+(((h>>2)^(h>>13)^(h>>22))&31)+(((p>>6)^(p>>11)^(p>>25))&31))&31:continue
     st[0]+=1;i9=ia<<6|ib<<3|ic
     for pl in(0,1):
      au=p9(i9,pl);av=(Y-au)&M;e0p=(av+x)&M;q=(au+S0(av)+mj(av,a[0],a[1])+S1(e0p)+ch(e0p,a[4],a[5])-C-CB-F0)&0x7fffffff;pr=(q>>5)&1
      if pr:pw1=au^0x40000000;aw=(Y-pw1)&M;e0q=(aw+x)&M;q=(pw1+S0(aw)+mj(aw,a[0],a[1])+S1(e0q)+ch(e0q,a[4],a[5])-C-CB-F0)&0x7fffffff
      if q&0x3f:continue
      st[1]+=1;f1ok=int(q>=0x820080 and(q&0xffff80)!=0 and((q-0x800000)&0xffff80)!=0 and((q-0x20000)&0xffff80)!=0 and((q-0x820000)&0xffff80)!=0)
      g=[0,0,0,0];p24=q>>24
      for f in range(4):
       ax=(0x800000 if f&1 else 0)+(0x20000 if f&2 else 0)
       if(((q-ax)&0x7fffffff)>>24)==p24:g[0]|=1<<f
       elif f in(1,3):y1=(q-0x800000)&0x7fffffff;o1=0x20000 if f==3 else 0;g[1 if(((y1-o1)&0x7fffffff)>>24)==(y1>>24)else 3]|=1<<f
       else:g[2]|=1<<f
      for Q,(gv,ax)in enumerate(zip(g,(0,0x800000,0x20000,0x820000))):
       if gv:
        st[2]+=1;fb.append(((q-ax)&0x7fffffff,i9,pl|pr<<1|Q<<2|f1ok<<4,gv,cvi,a))
        if len(fb)==16:fl(fb);fb=[]
 if fb:fl(fb)
 return st
RF=((0x5fdee80f4b29bb73,0,8,[129,258,388,25,277,60,5,0,1632]),(0x5fdee80f4b29bb73,1,8,[111,222,334,21,222,20,1,0,600]),(0x7d6b9db56eb97419,0,8,[124,248,374,24,264,8,0,0,0]))
def main():
 e=json.loads(sys.stdin.read());a=[0]*9
 for j,c,g,d in RF:
  h=rs(j,c,g);assert h==d,(j,c,h,d)
  for i in range(9):a[i]+=h[i]
 b=round(a[8]*(16384.0/24.0)/600.0,2)
 f={"live_regen_windows":3,"live_regen_w_cv":8,"live_cv_total":24,"live_aborts":0,"live_r26_miss":0,"live_p512":a[0],"live_base":a[1],"live_push":a[2],"live_claws":a[4],"live_f10":a[5],"live_s17":a[6],"live_g1":a[7],"live_w600":a[8],"live_mean_per_600":b,"c_ref_exact_match":1,"full_wcv_executed":0}
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,"observations":f}for t in e["trials"]]},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__":main()
