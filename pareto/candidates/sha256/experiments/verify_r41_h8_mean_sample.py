import hashlib,json,sys
M,F,H,B3=0xFFFFFFFF,0xFFFF,0xFFFF0000,0x80000000
V0,U0,V1,U1=0xCC4080,0x484000,0x1DC4080,0xD04000
DF,KN=1808896,3072
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1=tuple(m<<s for m,s in zip(C0,(8,4,2,1)))
def _st(A,B,C,D,bm):
 p,g,q,h=A^B,A&B,C^D,C&D;s,a=p^q,p&q;k,l=g^h^a,(g&h)|(a&(g^h));o,e=(s^bm)&F,(~s&bm)&F;return o,(k^e)&F,(l^(~k&e))&F
def _bu(E,O,A,B,C,D,bm,fs,u):
 o,t,r=_st(A,B,C,D,bm);p=o|(o<<16);t|=t<<16;r|=r<<16;i=O&p;a=(E&(M^p))|i;u1,u2=t^i,r^(t&i);x,y=a&(M^u2),a&u2
 m0,m1,m2,m3=x&(M^u1),x&u1,y&(M^u1),y&u1
 n=((m0&F)|(m3>>16)|(((m1&F)<<16)|(m0&H)))|(((m2&F)|(m1>>16)|(((m3&F)<<16)|(m2&H)))<<32)
 for f,sh,m in zip(fs,(8,4,2,1),C1 if u else C0):
  if f if u else not f:n=(n|((n<<sh) if u else(n>>sh)))&m
 return n
def _br(v,A,B,C,D,bm,fs,u):
 for f,sh,m in zip(fs[::-1],(1,2,4,8),(C1 if u else C0)[::-1]):
  if f if u else not f:t=v&m;v=t|((t>>sh) if u else(t<<sh))
 o,t,r=_st(A,B,C,D,bm);v0,v1,v2,v3=v&F,(v>>16)&F,(v>>32)&F,(v>>48)&F
 q0,q1,q2,q3=(~r&~t)&F,(~r&t)&F,(r&~t)&F,(r&t)&F;d=(v1&q0)|(v2&q1)|(v3&q2)|(v0&q3)
 return((~o&F)&((v0&q0)|(v1&q1)|(v2&q2)|(v3&q3)))|((o&d)<<16)|(((~o&F)&d)<<32)|((o&((v2&q0)|(v3&q1)|(v0&q2)|(v1&q3)))<<48)
def _ab(w,b):
 m1,x1,m2,x2,k1,z1,k2,z2,c1,c2,d1,d2,r=w
 fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);bm=F if(r>>b)&1 else 0
 X1,X2,X3,X4=(F if(v>>b)&1 else 0 for v in(x1,z2,x2,z1))
 A=F if(m1>>b)&1 else(X1&(0xFF if fs[0] else 0xFF00));B=F if(k2>>b)&1 else(X2&(0x5555 if fs[3] else 0xAAAA))
 C=F^(F if(m2>>b)&1 else(X3&(0xF0F if fs[1] else 0xF0F0)));D=F^(F if(k1>>b)&1 else(X4&(0x3333 if fs[2] else 0xCCCC)))
 return A,B,C,D,X1,X2,X3,X4,bm,fs
def _fw(br,sp,wa,vm,vv):
 if vm:return vv^1
 if sp in(8,12):return((wa>>(36-sp))^1)&1
 if sp in(25,30):return((wa>>17)^1)&1
 if sp in(26,27):return(wa>>11)&1
 if sp==31:return((wa>>7)^(wa>>11))&1
 if br==0:return((wa>>18)^(wa>>22)^(wa>>28))&1 if sp==20 else(((wa>>28)^1)&1 if sp==28 else 2)
 return((wa>>28)^1)&1 if sp==9 else(((wa>>24)^1)&1 if sp==13 else 2)
def _sc(q,w,b,vm,vv):
 A,B,C,D,x1,x2,x3,x4,bm,fs=_ab(w,b);E,O=(q&F)|((q>>16)&H),((q>>16)&F)|((q>>32)&H)
 if(vm>>b)&1:return _bu(E,O,A^x1,B^x2,C^x3,D^x4,bm,fs,1) if(vv>>b)&1 else _bu(E,O,A,B,C,D,bm,fs,0)
 return _bu(E,O,A,B,C,D,bm,fs,0)|_bu(E,O,A^x1,B^x2,C^x3,D^x4,bm,fs,1)
def _t19(q,w,vm,vv):
 for b in range(19,32):
  q=_sc(q,w,b,vm,vv)
  if not q:return 0
 return 1
def _df(w,br):
 vm,vv=(V0,U0) if br==0 else(V1,U1);q=1<<32;rh=[q];vl=[0]*33
 for b in range(32):
  q=_sc(q,w,b,vm,vv);rh.append(q)
  if not q:return 0
 vn=rh[32];vl[32]=vn
 for b in range(31,-1,-1):
  A,B,C,D,x1,x2,x3,x4,bm,fs=_ab(w,b);u0=_br(vn,A,B,C,D,bm,fs,0);u1=_br(vn,A^x1,B^x2,C^x3,D^x4,bm,fs,1)
  vn=rh[b]&((u1 if(vv>>b)&1 else u0) if(vm>>b)&1 else(u0|u1));vl[b]=vn
 if(vl[0]&(1<<32))==0:return 0
 m1,x1,m2,x2,k1,z1,k2,z2,c1,c2,d1,d2,r=w;sp=wa=it=0;sk=[2]+[0]*32
 while it<DF and sp>=0:
  it+=1
  if sp==32:sp-=1;wa=(wa<<1)&M;continue
  pk=sk[sp];ui=pk>>6;f=_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
  if ui>=(1 if f<2 else 2):
   sp-=1
   if sp>=0:wa=(wa<<1)&M
   continue
  s=pk&63;sk[sp]=((ui+1)<<6)|s;wb=f if f<2 else ui;u=wb^1
  s1,s2,t1,t2=((c1>>sp)&1)+u+((s>>5)&1),((c2>>sp)&1)+u+((s>>4)&1),((d1>>sp)&1)+u+((s>>3)&1),((d2>>sp)&1)+u+((s>>2)&1)
  su=6+(s&3)+(((m1>>sp)&1)^(((x1>>sp)&1)&(s1&1)))+(((k2>>sp)&1)^(((z2>>sp)&1)&(t2&1)))-(((m2>>sp)&1)^(((x2>>sp)&1)&(s2&1)))-(((k1>>sp)&1)^(((z1>>sp)&1)&(t1&1)))-((r>>sp)&1)
  if(su&1)==0:
   nc=((su>>1)-2)&3;ln=((s1>>1)<<3)|((s2>>1)<<2)|((t1>>1)<<1)|(t2>>1)
   if(vl[sp+1]>>((nc<<4)|ln))&1:sp+=1;sk[sp]=(ln<<2)|nc;wa=(wa>>1)|(wb<<31)
 return it
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in(2,6,11,13,22,25)}
 M0=tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555));M1=tuple(m<<s for m,s in zip(M0,(8,4,2,1)))
 LM=tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA))
 C=tuple(sp(x) for x in(0xAA1F6EC0,0x29775B9E,0x8E90A30A,0xE90A30A,0x7DFCE656,0x6CFCC656,0x14014D9A,0xE034D9A,0x9BDC06A7,0x1BA04627,0x80DEB1FE,0xFEE7F0A2,0x803BC080,B3,0x7FFFFE00,0x5D6AE92F,0xA21516D0,0xDDEBFDBF,0x2000040,0x20140200,0xFF76C96F,0x11690,0x93490,0xDFFBFDFF,0x20040200,0x200))
 return(K,R,sp(M),R<<32,sp(F),sp(H),rm,M0,M1,LM,C,(33*K+7)//8)
def _ev(S,u0,u1,u2,u3,u4,u5):
 K,R,MK,G,L,HI,RM,M0,M1,LM,C,_=S;lf,f0,l9,n0,l3,lc,l5,la=LM
 rt=lambda x,n:((x>>n)&RM[n][0])|((x&RM[n][1])<<RM[n][2])
 s0=lambda x:rt(x,2)^rt(x,13)^rt(x,22);s1=lambda x:rt(x,6)^rt(x,11)^rt(x,25)
 sb=lambda a,b:((a|G)-b)&MK;ad=lambda a,b:(a+b)&MK;mj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
 a0=(u0&C[15])|C[16];db=u1&C[17];al=[C[0],a0,db|C[18],u5];ar=[C[0],a0,db|C[19],u5^C[13]]
 gb=u2&C[20];hb=u3&C[23];er3=u4|C[25];el=[C[1],gb|C[21],hb|C[24],ad(er3,C[14])];er=[C[1],gb|C[22],hb,er3]
 for j in range(8):
  tl=sb(al[j],ad(s0(al[j+1]),mj(al[j+1],al[j+2],al[j+3])));tr=sb(ar[j],ad(s0(ar[j+1]),mj(ar[j+1],ar[j+2],ar[j+3])))
  if j==4:t4l,t4r=tl,tr
  if j<7:al.append(sb(el[j],tl));ar.append(sb(er[j],tr))
  if j<4:
   el.append(sb(sb(sb(tl,s1(el[j+1])),ch(el[j+1],el[j+2],el[j+3])),C[2+2*j]))
   er.append(sb(sb(sb(tr,s1(er[j+1])),ch(er[j+1],er[j+2],er[j+3])),C[3+2*j]))
 cL=sb(sb(t4l,s1(el[5])),C[10]);cR=sb(sb(t4r,s1(er[5])),C[10])
 rh=ad(sb(C[12],sb(sb(cR,cL),C[11])),sb(sb(ar[8],s0(ar[9])),sb(al[8],s0(al[9]))))
 m1,x1,m2,x2,k1,z1,k2,z2=ar[9]&ar[10],ar[9]^ar[10],al[9]&al[10],al[9]^al[10],er[5]&er[6],MK^er[5],el[5]&el[6],MK^el[5]
 c1,c2,d1,d2=ad(sb(er[7],tr),R),ad(sb(el[7],tl),R),ad(er[7],R),ad(el[7],R)
 def su(E,O,A,B,C_,D,bm,ms,u):
  p,g,q,h=A^B,A&B,C_^D,C_&D;s,a=p^q,p&q;k,l=g^h^a,(g&h)|(a&(g^h))
  o,e=(s^bm)&L,(L^s)&bm;t,r=(k^e)&L,(l^((L^k)&e))&L;p3=o|(o<<16);t|=t<<16;r|=r<<16
  i=O&p3;ac=(E&(MK^p3))|i;u1,u2=t^i,r^(t&i);x,y=ac&(MK^u2),ac&u2;n0_,n1,n2,n3=x&(MK^u1),x&u1,y&(MK^u1),y&u1
  lo,hi=(n0_&L)|((n3>>16)&L)|(((n1&L)<<16)|(n0_&HI)),(n2&L)|((n1>>16)&L)|(((n3&L)<<16)|(n2&HI))
  for mk,sh,m0_,m1_ in zip(ms,(8,4,2,1),M0,M1):
   z=MK^mk
   if u:lo,hi=(lo&z)|(((lo|((lo&m0_)<<sh))&m1_)&mk),(hi&z)|(((hi|((hi&m0_)<<sh))&m1_)&mk)
   else:lo,hi=(lo&mk)|(((lo|((lo>>sh)&m0_))&m0_)&z),(hi&mk)|(((hi|((hi>>sh)&m0_))&m0_)&z)
  return lo,hi
 E,O=R<<16,0
 for b in range(19):
  g=lambda v:((t:=(v>>b)&R)<<16)-t
  b1,b2,q1,q2,bm=g(c1),g(c2),g(d1),g(d2),g(rh);ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16))
  xm1,xx1,xc2,xe2,xm2,xx2,xc1,xe1=g(m1),g(x1),g(k2),g(z2),g(m2),g(x2),g(k1),g(z1)
  A0=xm1|((L^xm1)&xx1&((b1&lf)|((L^b1)&f0)));B0=xc2|((L^xc2)&xe2&((q2&l5)|((L^q2)&la)))
  C0_=L^(xm2|((L^xm2)&xx2&((b2&l9)|((L^b2)&n0))));D0=L^(xc1|((L^xc1)&xe1&((q1&l3)|((L^q1)&lc))))
  if(V0>>b)&1:lo,hi=su(E,O,A0^xx1,B0^xe2,C0_^xx2,D0^xe1,bm,ms,1) if(U0>>b)&1 else su(E,O,A0,B0,C0_,D0,bm,ms,0)
  else:l0,h0=su(E,O,A0,B0,C0_,D0,bm,ms,0);l1,h1=su(E,O,A0^xx1,B0^xe2,C0_^xx2,D0^xe1,bm,ms,1);lo,hi=l0|l1,h0|h1
  E,O=(lo&L)|((hi&L)<<16),((lo>>16)&L)|(hi&HI)
 al_=E|O
 if not al_:return 0,0,0,0
 hs=[]
 def fl(li,hi_,v):
  if hi_-li==1:hs.append(li);return
  md=(li+hi_)>>1;sh=(md-li)*33;lv,hv=v&((1<<sh)-1),v>>sh
  if lv:fl(li,md,lv)
  if hv:fl(md,hi_,hv)
 fl(0,K,al_);nz=sy=sy2=my=0
 for ix in hs:
  sh=ix*33;ei,oi=(E>>sh)&M,(O>>sh)&M;c18=(ei&F)|((oi&F)<<16)|((ei>>16)<<32)|((oi>>16)<<48)
  w=tuple((v>>sh)&M for v in(m1,x1,m2,x2,k1,z1,k2,z2,c1,c2,d1,d2,rh))
  y=(_df(w,0) if _t19(c18,w,V0,U0) else 0)+(_df(w,1) if _t19(c18,w,V1,U1) else 0)
  if y>0:nz+=1;sy+=y;sy2+=y*y;my=max(my,y)
 return nz,sy,sy2,my
def main():
 trs=json.load(sys.stdin).get("trials",[]);S=_mk(KN);MK,nb=S[2],S[-1];out=[]
 for tr in trs:
  tid=int(tr["trial"]);raw=hashlib.shake_256(b"r41-v2e-h8-cg13:"+bytes.fromhex(tr["seed"])).digest(6*nb)
  nz,sy,sy2,my=_ev(S,*[int.from_bytes(raw[j*nb:(j+1)*nb],"little")&MK for j in range(6)])
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"n":KN,"sum_Y":sy,"sum_Y2":sy2,"max_Y":my,"nonzero_count":nz}})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
if __name__=="__main__":main()
