"""Two-phase SHA-256 probe (r20 end-to-end + r31 online stages)."""
import hashlib as H,json as J,struct as U,sys as Y
M=0xFFFFFFFF
_u=lambda h:U.unpack(f">{len(h)//8}I",bytes.fromhex(h))
IV=_u("6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19")
K=_u("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5"
"d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174"
"e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da"
"983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca635114292967")
DW=(0,0,0,0,0,0xFFFFF006,0x2087F1,0x4FEFB5FA,0x28011100,0x8004)
G16B=(0x31BBFFC,0x64BBFFE,0x9B3BFFD,0xCE3BFFF)
B0_31=_u("76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d"
"52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d")
W_31=_u("60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a"
"629d5175806b6adb4a4edd3676f42298ce66e3cd")
W14_31=0xCD51CC8E
E3F=tuple(b for b in range(32)if(0x1D1F87C1>>b)&1)
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def ch(x,y,z):return(x&(y^z))^z
def maj(x,y,z):return(x&(y^z))^(y&z)
def comp(cv,blk,rm,tf=0):
 w=list(blk)
 for t in range(16,rm):w.append((s1(w[t-2])+w[t-7]+s0(w[t-15])+w[t-16])&M)
 a,b,c,d,e,f,g,h=cv;A,E=[],[]
 for r in range(rm):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
  if tf:A.append(a);E.append(e)
 return(A,E)if tf else tuple((cv[i]+v)&M for i,v in enumerate((a,b,c,d,e,f,g,h)))
def dig(m,rm):
 p=m+b"\x80"+b"\x00"*((55-len(m))%64)+U.pack(">Q",len(m)*8);cv=IV
 for i in range(0,len(p),64):cv=comp(cv,U.unpack(">16I",p[i:i+64]),rm)
 return U.pack(">8I",*cv)
AA,EE=comp(comp(IV,B0_31,31),W_31,13,1)
def _s1i_tbl():
 cs=[s1(1<<i)for i in range(32)];L=[sum(((cs[c]>>r)&1)<<c for c in range(32))for r in range(32)];R=[1<<r for r in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(L[r]>>c)&1);L[c],L[p],R[c],R[p]=L[p],L[c],R[p],R[c]
  for r in range(32):
   if r!=c and((L[r]>>c)&1):L[r]^=L[c];R[r]^=R[c]
 return tuple(sum(((R[r]>>c)&1)<<r for r in range(32))for c in range(32))
S1I=_s1i_tbl()
def s1i(y):
 x=0
 while y:b=y&-y;x^=S1I[b.bit_length()-1];y^=b
 return x
def mkst(s):
 c=0
 while 1:
  b=H.shake_256(s+c.to_bytes(4,"big")).digest(4096);c+=1
  for i in range(0,4096,4):yield int.from_bytes(b[i:i+4],"big")
def bsolve(cv1,e4):
 a0=(e4-((AA[4]-S0(AA[3])-maj(AA[3],AA[2],AA[1]))&M))&M;a,b,c,d,e,f,g,h=cv1;w=[0]*7
 for r,tg in enumerate((a0,AA[1],AA[2],AA[3],AA[4])):
  t1=(tg-S0(a)-maj(a,b,c))&M;w[r]=(t1-h-S1(e)-ch(e,f,g)-K[r])&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,tg
 for r,te in((5,EE[5]),(6,EE[6])):
  t1=(te-d)&M;w[r]=(t1-h-S1(e)-ch(e,f,g)-K[r])&M
  h,g,f,e,d,c,b,a=g,f,e,te,c,b,a,(t1+S0(a)+maj(a,b,c))&M
 return w
def complete(w12,w14,nx):
 g16=(s1(w14)+w12[9]+s0(w12[1])+w12[0])&M
 a9,a10,a11,a12,e9,e10,e11,e12=AA[9],AA[10],AA[11],AA[12],EE[9],EE[10],EE[11],EE[12]
 a10r,e9r,e10r,e11r,e12r=(a10+0x8004)&M,(e9+8)&M,(e10+0xEF808008)&M,(e11+0x10BFFFF8)&M,(e12+0xFFFF7FF8)&M
 b13,a13c=(a9+e9+S1(e12)+ch(e12,e11,e10)+K[13])&M,(S0(a12)+maj(a12,a11,a10)-a9)&M
 l4,r4=(a10+e10+K[14]+w14)&M,(a10r+e10r+K[14]+w14)&M
 l5,r5=(a11+e11+K[15])&M,(a11+e11r+K[15])&M
 l6,r6=(a12+e12+K[16]+g16)&M,(a12+e12r+K[16]+g16+0x8004)&M;v13=0x408000|(e12&4)
 for i13 in range(1,4097):
  e13=(nx()&0xEF3F7FFB)|v13;x=S1(e13)
  u,v=(l4+x+ch(e13,e12,e11))&M,(r4+x+ch(e13,e12r,e11r))&M
  if((v-u)&M)!=0x8004:continue
  a13=(e13+a13c)&M;t2=(S0(a13)+maj(a13,a12,a11))&M
  if((u-a10+t2)&M)!=((v-a10r+t2)&M):continue
  f5,g5=(l5+S1(u)+ch(u,e13,e12))&M,(r5+S1(v)+ch(v,e13,e12r))&M
  if f5!=g5:continue
  for i15 in range(1,257):
   e15=(nx()&0xFFFF7FFB)|4;y=S1(e15)
   p,q=(l6+y+ch(e15,u,e13))&M,(r6+y+ch(e15,v,e13))&M
   if p==q and ch(p,e15,u)==ch(p,e15,v):return(e13-b13)&M,(e15-f5)&M,i13,i15
def pbytes(b0,w12,w13,w14,w15):
 ml=list(w12)+[w13,w14,w15];mr=[(ml[i]+DW[i])&M if i<10 else ml[i]for i in range(16)]
 p0=U.pack(">16I",*b0);return p0+U.pack(">16I",*ml),p0+U.pack(">16I",*mr)
def run_r20(seed):
 a0=(EE[4]-((AA[4]-S0(AA[3])-maj(AA[3],AA[2],AA[1]))&M))&M
 t1_3,c7v,be3,iv0=(AA[3]-S0(AA[2])-maj(AA[2],AA[1],a0))&M,(W_31[7]+EE[3])&M,EE[3]&(~0x1D1F87C1&M),IV[0];tbl={}
 for idx in range(65536):
  e3,x=be3,idx
  while x:b=x&-x;e3|=1<<E3F[b.bit_length()-1];x^=b
  tbl[(e3-t1_3-iv0)&M]=e3
 assert len(tbl)==65536
 g16,_S0,_S1,_s1=G16B[0],S0,S1,s1;k15,k16,k17,k18,k19=K[15:20];tsw=t13=t15=ok=0;seen=set()
 for tid in range(8):
  nx=mkst(seed+b"r20"+tid.to_bytes(2,"big")).__next__;hit=0;sw=0
  while not hit and sw<917504:
   b0=[nx()for _ in range(16)];a,b,c,d,e,f,g,h=IV
   for r in range(15):
    t1=(h+_S1(e)+ch(e,f,g)+K[r]+b0[r])&M;t2=(_S0(a)+maj(a,b,c))&M
    h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
   w16,w17b=(_s1(b0[14])+b0[9]+s0(b0[1])+b0[0])&M,(b0[10]+s0(b0[2])+b0[1])&M
   w18,w19b=(_s1(w16)+b0[11]+s0(b0[3])+b0[2])&M,(b0[12]+s0(b0[4])+b0[3])&M
   h15c,t2_15,b15=(h+_S1(e)+ch(e,f,g)+k15)&M,(_S0(a)+maj(a,b,c))&M,b0[15]&0xFFFF0000
   ef,ab=e^f,a^b;ab2=a&b
   for j in range(65536):
    w15=b15|j;sw+=1;t1=(h15c+w15)&M;e1,a1=(d+t1)&M,(t1+t2_15)&M
    t1=(g+_S1(e1)+(e1&ef^f)+k16+w16)&M;e2,a2=(c+t1)&M,(t1+_S0(a1)+(a1&ab^ab2))&M
    w17=(_s1(w15)+w17b)&M
    t1=(f+_S1(e2)+(e2&(e1^e)^e)+k17+w17)&M;e3v,a3=(b+t1)&M,(t1+_S0(a2)+(a2&(a1^a)^(a1&a)))&M
    t1=(e+_S1(e3v)+(e3v&(e2^e1)^e1)+k18+w18)&M;e4v,a4=(a+t1)&M,(t1+_S0(a3)+(a3&(a2^a1)^(a2&a1)))&M
    t1=(e1+_S1(e4v)+(e4v&(e3v^e2)^e2)+k19+((_s1(w17)+w19b)&M))&M
    a5=(t1+_S0(a4)+(a4&(a3^a2)^(a3&a2)))&M
    if a5 in tbl:
     e3h=tbl[a5];b0[15]=w15
     w12=bsolve(comp(IV,b0,20),EE[4])+[(c7v-e3h)&M]+list(W_31[8:])
     w14=s1i((g16-W_31[9]-s0(w12[1])-w12[0])&M);cp=complete(w12,w14,nx);assert cp
     m0,m1=pbytes(b0,w12,cp[0],w14,cp[1]);d0,d1=dig(m0,20),dig(m1,20)
     assert m0!=m1 and d0==d1 and d0 not in seen and dig(m0,19)!=dig(m1,19)and dig(m0,21)!=dig(m1,21)
     seen.add(d0);tsw+=sw;t13+=cp[2];t15+=cp[3];ok+=1;hit=1;break
  assert hit
 return ok,tsw,t13,t15
def run_r31(seed):
 g16=tuple(b^(h<<28)for b in G16B for h in range(16))
 assert len(g16)==64 and all(((s1((x+0x8004)&M)-s1(x))&M)==0xFFFF7FFC for x in g16)
 nx=mkst(seed+b"r31s").__next__;nf6,f6h,ndw5,b0=8192,0,(-DW[5])&M,[nx()for _ in range(16)]
 for _ in range(nf6):
  b0[15]=(b0[15]+1)&M;w6=bsolve(comp(IV,b0,31),EE[4])[6]
  if((s0((w6+DW[6])&M)-s0(w6))&M)==ndw5:f6h+=1
 nw20,w20h,gs1=12288,0,tuple(s1(x)for x in g16)
 for _ in range(nw20):
  w5,wb=nx(),nx();need=(-(s0((w5+DW[5])&M)-s0(w5)))&M
  for sg in gs1:
   w18=(sg+wb)&M
   if((s1((w18-0x8004)&M)-s1(w18))&M)==need:w20h+=1;break
 ok=t13=t15=0;seen=set()
 for tid in range(8):
  cp=complete(W_31,W14_31,mkst(seed+b"r31c"+tid.to_bytes(2,"big")).__next__);assert cp
  m0,m1=pbytes(B0_31,W_31,cp[0],W14_31,cp[1]);d0,d1=dig(m0,31),dig(m1,31)
  assert m0!=m1 and d0==d1 and d0 not in seen and dig(m0,30)!=dig(m1,30)and dig(m0,32)!=dig(m1,32)
  seen.add(d0);ok+=1;t13+=cp[2];t15+=cp[3]
 return nf6,f6h,nw20,w20h,ok,t13,t15
def main():
 req=J.loads(Y.stdin.read());ts=req["trials"];r31=req.get("target_profile","").startswith("sha256-r31")
 s0b=bytes.fromhex(ts[0]["seed"]);r20_ok,r20_sw,r20_13,r20_15=run_r20(s0b)
 nf6,f6h,nw20,w20h,r31_ok,r31_13,r31_15=run_r31(s0b)
 obs0={"r20_ok":r20_ok,"r20_sw":r20_sw,"r20_sw_ratio":round(r20_sw/524288.0,4),"r20_e13":r20_13,"r20_e15":r20_15,
 "r31_f6_n":nf6,"r31_f6_h":f6h,"r31_f6_ratio":round(f6h/(nf6/512.0),4),"r31_w20_n":nw20,"r31_w20_h":w20h,
 "r31_w20_ratio":round(w20h/(nw20*1.543038945e-4),4),"r31_ok":r31_ok,"r31_e13":r31_13,"r31_e15":r31_15}
 out=[]
 for t in ts:
  ma=mb=None
  if r31:
   cp=complete(W_31,W14_31,mkst(bytes.fromhex(t["seed"])+b"r31p").__next__)
   if cp:m0,m1=pbytes(B0_31,W_31,cp[0],W14_31,cp[1]);ma,mb=m0.hex(),m1.hex()
  row={"trial":t["trial"],"message_a_hex":ma,"message_b_hex":mb}
  if t["trial"]==0:row["observations"]=obs0
  out.append(row)
 Y.stdout.write(J.dumps({"schema_version":1,"trials":out},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
