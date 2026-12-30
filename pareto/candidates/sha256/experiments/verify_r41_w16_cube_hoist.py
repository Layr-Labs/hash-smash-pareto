# -*- coding: utf-8 -*-
"""H13 K=256 W[16] Gray cube."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22)
S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3)
s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:g^(e&(f^g))
mj=lambda a,b,c:b^((a^b)&(c^b))
def sb(s,w,k):
 a,b,c,d,e,f,g,h=s;t=(a-S0(b)-mj(b,c,d))&M
 return(b,c,d,(e-t)&M,f,g,h,(t-S1(f)-ch(f,g,h)-k-w)&M)
def c41(v,b):
 w=list(b)
 for i in range(16,41):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=v
 for i in range(41):t=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;u=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t)&M,c,b,a,(t+u)&M
 return tuple((v[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
U=(1<<64)-1
def rn(q):
 q[0]=(q[0]+11400714819323198485)&U;z=q[0];z=((z^(z>>30))*13787848793156543929)&U;z=((z^(z>>27))*10723151780598845931)&U;return(z^(z>>31))&M
def tr(sh):
 q=[int.from_bytes(hashlib.sha256(sh.encode()).digest()[:8],"big")];u=[rn(q)for _ in range(6)]
 a16=(u[0]&0x055ae92a)|0xf21c12c4;d=u[1]&0xddebfdbf;f=u[2]&0xaf56c96b;h=u[3]&0xdffbfdff;e4=u[4]|0x40000200;a4=u[5]
 S18=(0xaadf6ec0,a16,d|0x02000040,a4,0x2a375b9e,f|0x40001284,h|0x20040200,e4^0x80000200)
 S18p=(0xaadf6ec0,a16,d|0x20140200,a4^1<<31,0x2a375b9e,f|0x40083084,h,e4)
 S7=sb(S18,0x9f925b84,K[17]);S7p=sb(S18p,0x1f925b84,K[17]);S6=sb(S7,0xfd0c39ad,K[16]);S6p=sb(S7p,0xec0c19ad,K[16])
 A6,A5,A4,A3,E6,E5,E4=S6[:7];B6,B5,B4,B3,F6,F5,F4=S6p[:7];h0,h1=(S6[7]+0xfd0c39ad)&M,(S6p[7]+0xfd0c39ad)&M
 t5,u5=(A6-S0(A5)-mj(A5,A4,A3))&M,(B6-S0(B5)-mj(B5,B4,B3))&M;A2,B2=(E6-t5)&M,(F6-u5)&M
 t4,u4=(A5-S0(A4)-mj(A4,A3,A2))&M,(B5-S0(B4)-mj(B4,B3,B2))&M;A1,B1=(E5-t4)&M,(F5-u4)&M
 t3,u3=(A4-S0(A3)-mj(A3,A2,A1))&M,(B4-S0(B3)-mj(B3,B2,B1))&M;A0,B0=(E4-t3)&M,(F4-u3)&M
 t2,u2=(A3-S0(A2)-mj(A2,A1,A0))&M,(B3-S0(B2)-mj(B2,B1,B0))&M
 N5,M5=(~E5)&M,(~F5)&M;X0,XX=A1&A0,A1^A0;Y0,YX=B1&B0,B1^B0
 C5b,D5b=(t5-S1(E5)-(E5&E4)-K[15])&M,(u5-S1(F5)-(F5&F4)-K[15])&M;T1b,U1b=(A2-S0(A1)-X0)&M,(B2-S0(B1)-Y0)&M
 dT=((u3-t3)-(B0-A0)-0x20c810a2-0x81544180)&M;wc=0xfd0c39ad;WB=(29,27,25,23,18,16,14,12)
 E3,F3=(h0-wc)&M,(h1-wc)&M;A9,B9=(E3-t2)&M,(F3-u2)&M;x,y,p,w0=N5&E3,M5&F3,XX&A9,YX&B9
 C5,D5=(C5b-x)&M,(D5b-y)&M;T1,U1=(T1b-p)&M,(U1b-w0)&M;ps=[];ib=hb=0
 for i in range(256):
  if i:
   z=(i^(i>>1))^((i-1)^((i-1)>>1));B=WB[7-((z&-z).bit_length()-1)];m=1<<B;mm=m-1;nm=M^mm;wc^=m;sg=-m if(wc>>B)&1 else m
   E3,F3,A9,B9=(E3+sg)&M,(F3+sg)&M,(A9+sg)&M,(B9+sg)&M;nx,ny=(x&mm)|((N5&E3)&nm),(y&mm)|((M5&F3)&nm);np,nw=(p&mm)|((XX&A9)&nm),(w0&mm)|((YX&B9)&nm)
   k=(1<<(32-B))-1;C5=(C5&mm)|((((C5>>B)+(x>>B)-(nx>>B))&k)<<B);D5=(D5&mm)|((((D5>>B)+(y>>B)-(ny>>B))&k)<<B)
   T1=(T1&mm)|((((T1>>B)+(p>>B)-(np>>B))&k)<<B);U1=(U1&mm)|((((U1>>B)+(w0>>B)-(nw>>B))&k)<<B);x,y,p,w0=nx,ny,np,nw
  ps.append(wc)
  if((s0((wc+0xeeffe000)&M)-s0(wc))&M)!=0xf6020000 or((s1((wc+0xeeffe000)&M)-s1(wc))&M)!=0xf3fc4658:ib+=1
  r=sb(S7,wc,K[16]);v=sb(S7p,(wc+0xeeffe000)&M,K[16]);rE,rF=r[7],v[7];rA,rB=(rE-t2)&M,(rF-u2)&M
  if(E3,F3,A9,B9,C5,D5,T1,U1,(dT+S1(E3)-S1(F3)+S0(B9)-S0(A9))&M)!=(rE,rF,rA,rB,(t5-S1(E5)-ch(E5,E4,rE)-K[15])&M,(u5-S1(F5)-ch(F5,F4,rF)-K[15])&M,(A2-S0(A1)-mj(A1,A0,rA))&M,(B2-S0(B1)-mj(B1,B0,rB))&M,(dT+S1(rE)-S1(rF)+S0(rB)-S0(rA))&M):hb+=1
 cn=len(set(ps));b0=[rn(q)for _ in range(16)];b1=[rn(q)for _ in range(16)];cv=c41(IV,b0);pd=[1<<31]+[0]*14+[1024];pa=c41(c41(cv,b1),pd)[7]&1
 ma=b"".join(struct.pack(">I",z)for z in b0+b1).hex();mb=None
 for c in range(1,16):
  b2=list(b1);b2[15]^=c
  if(c41(c41(cv,b2),pd)[7]&1)==pa:mb=b"".join(struct.pack(">I",z)for z in b0+b2).hex();break
 ok=1 if(cn==256 and ib==0 and hb==0)else 0
 return(ma if(mb and ok)else None),(mb if ok else None),{"cube_n":cn,"inv_bad":ib,"hoist_bad":hb,"all_ok":ok}
def main():
 r=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":x[0],"message_b_hex":x[1],"observations":x[2]}for t in r["trials"]for x in(tr(t["seed"]),)]},separators=(",",":")))
if __name__=="__main__":main()