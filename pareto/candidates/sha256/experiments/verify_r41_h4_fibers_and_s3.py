import hashlib,json,math,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;F4=0xFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61)
K41=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9ED25B84;RW16=0x99617C95;RW15=0x52655C26
DW16=0xEEFFE000;DW15=0xFA020000;DW14=0x7FC43F80;DW13=0xFEE7F0A2;DW12=0xFFE03000;DW5=0x803BC080
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
CG25_M0=0x58A91495;CG25_V0=0x18291495;CG25_M2=0x50A11494;CG25_V2=0x10211494;CG25_M3=0x40000000;CG25_E4=0x200
F11_N=150000000;F11_H=4920;F11_T=594;F11_SQ=146402;F11_D65K=0.018890
S3_N=5212;S3_GE1=811;S3_B16_S1=3756;S3_B16_S2=31016
AXB_NT=811;AXB_N0=53149696;AXB_BITS=(4,8,12,16,18,20,22)
AXB_S=(3341581,196483,14463,777,184,44,10);AXB_SQ=(23959198653,166138385,5127211,16939,3558,356,34)
H4_CHARGED=126.392867
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32;ds0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32
def sm64(x):
 z=(x+0x9E3779B97F4A7C15)&M64;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return (z^(z>>31))&M64
def _bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-(S0(b)+MAJ(b,c,d)))&M32;return t,(e-t)&M32,(t-S1(f)-CH(f,g,h)-k-w)&M32
def bw_ex(eq):
 a,b,c,d,e,f,g,h,C1,C2,E1,E2,R=eq
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,(~e)&M32,g&h,(~g)&M32;q=1<<32
 for _ in range(32):
  El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
  M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2))
  b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4
  A0=M1^(X1&(0xFF00^((-b1)&F4)));B0=K2^(Z2&(0xAAAA^((-d2)&F4)))
  C0=(~(M2^(X2&(0xF0F0^((-b2)&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^((-d1)&F4)))))&F4;nx=0
  for u,A,B,C,D in ((0,A0,B0,C0,D0),(1,A0^X1,B0^Z2,C0^X2,D0^Z1)):
   p1,g1,p2,g2=A^B,A&B,C^D,C&D;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
   po=s^br;gs=((~s)&F4)&br;t1=k1^gs;t2=k2^(((~k1)&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M32))|o
   u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
   n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
   for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
    if u==0:
     if not fl: n=(n|(n>>sh))&mk
    elif fl: n=((n|(n<<sh))&(mk<<sh))&M64
   nx|=n
  if not nx: return 0
  q=nx;m1>>=1;x1>>=1;m2>>=1;x2>>=1;c1>>=1;e1>>=1;c2>>=1;e2>>=1;C1>>=1;C2>>=1;E1>>=1;E2>>=1;R>>=1
 return 1
def er(eq,cap=64,mit=4096):
 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs=eq
 am1,ax1,am2,ax2,ec1,ee1,ec2,ee2=a1p&a1q,a1p^a1q,a2p&a2q,a2p^a2q,e1p&e1q,(~e1p)&M32,e2p&e2q,(~e2p)&M32
 reach=[set() for _ in range(33)];reach[0].add(2);trans=[{} for _ in range(32)]
 for b in range(32):
  ba1,ba2,be1,be2,br=(CA1>>b)&1,(CA2>>b)&1,(CE1>>b)&1,(CE2>>b)&1,(rhs>>b)&1
  m1b,m1x,m2b,m2x,c1b,c1e,c2b,c2e=(am1>>b)&1,(ax1>>b)&1,(am2>>b)&1,(ax2>>b)&1,(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1
  tb,rb1=trans[b],reach[b+1]
  for s in reach[b]:
   ca1,ca2,ce1,ce2,ceq=(s>>5)&1,(s>>4)&1,(s>>3)&1,(s>>2)&1,(s&3)-2;ed=[]
   for u in (0,1):
    sa1,sa2,se1,se2=ba1+u+ca1,ba2+u+ca2,be1+u+ce1,be2+u+ce2
    sm=((m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))-(m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-br+ceq)
    if (sm&1)==0: ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm>>1)+2)&3);rb1.add(ns);ed.append((u,ns))
   if ed: tb[s]=ed
 if not reach[32]: return []
 valid=[set() for _ in range(33)];valid[32]=set(reach[32])
 for b in range(31,-1,-1):
  vb1,vb=valid[b+1],valid[b]
  for s,ed in trans[b].items():
   if any(ns in vb1 for _,ns in ed): vb.add(s)
 if 2 not in valid[0]: return []
 out=[];stk=[(0,2,0,0)];it=0
 while stk and it<mit and len(out)<cap:
  it+=1;b,s,idx,acc=stk.pop()
  if b==32: out.append((-acc)&M32);continue
  ed=trans[b].get(s,())
  if idx<len(ed):
   stk.append((b,s,idx+1,acc));u,ns=ed[idx]
   if ns in valid[b+1]: stk.append((b+1,ns,0,(acc>>1)|(u<<31)))
 return out
def lmc(s64,nt=128):
 eh=r14=f14=e13=f13=0;pok=1;A17=(RCA+RW17)&M32;E17=(RCE+RW17)&M32
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&M64);w0,w1,w2=sm64((bs+1)&M64),sm64((bs+2)&M64),sm64((bs+3)&M64)
  A16=((w0&M32)&(~(CXA|CG25_M0)&M32))|(RAPM|CG25_V0);db=((w0>>32)&M32)&(~MA19&M32);gb=(w1&M32)&(~(ME20|CG25_M2)&M32);hb=((w1>>32)&M32)&(~(ME19|CG25_M3)&M32);e4=(w2&M32)|CG25_E4
  AL=[(w2>>32)&M32,db|A1_19,A16,A17];AR=[((w2>>32)&M32)^B31,db|A2_19,A16,A17];EL=[(e4+DE18)&M32,hb|E1_19,gb|(E1_20|CG25_V2),E17];ER=[e4,hb,gb|(E2_20|CG25_V2),E17];TL={};TR={}
  for r,wl,wr in ((17,RW17,(RW17+B31)&M32),(16,RW16,(RW16+DW16)&M32),(15,RW15,(RW15+DW15)&M32),(14,0,DW14)):
   TL[r],al,el=_bk(AL[3],AL[2],AL[1],AL[0],EL[3],EL[2],EL[1],EL[0],wl,K41[r]);AL.insert(0,al);EL.insert(0,el)
   TR[r],ar,er_=_bk(AR[3],AR[2],AR[1],AR[0],ER[3],ER[2],ER[1],ER[0],wr,K41[r]);AR.insert(0,ar);ER.insert(0,er_)
  for r in (13,12,11):
   TL[r]=(AL[3]-(S0(AL[2])+MAJ(AL[2],AL[1],AL[0])))&M32;AL.insert(0,(EL[3]-TL[r])&M32)
   TR[r]=(AR[3]-(S0(AR[2])+MAJ(AR[2],AR[1],AR[0])))&M32;AR.insert(0,(ER[3]-TR[r])&M32)
  T10L=(AL[3]-(S0(AL[2])+MAJ(AL[2],AL[1],AL[0])))&M32;T10R=(AR[3]-(S0(AR[2])+MAJ(AR[2],AR[1],AR[0])))&M32
  T9Lb=(AL[2]-S0(AL[1]))&M32;T9Rb=(AR[2]-S0(AR[1]))&M32;C9Lb=(TL[13]-S1(EL[2])-K41[13])&M32;C9Rb=(TR[13]-S1(ER[2])-K41[13])&M32
  eq14=(AR[1],AR[0],AL[1],AL[0],ER[2],ER[1],EL[2],EL[1],(ER[0]-T10R)&M32,(EL[0]-T10L)&M32,ER[0],EL[0],(DW5-(C9Rb-C9Lb-DW13)+(T9Rb-T9Lb))&M32)
  if bw_ex(eq14):
   eh+=1;rs=er(eq14,64,4096)
   if not rs: pok=0
   r14+=len(rs);rhs13=(((AR[1]-AL[1])-(S0(AR[0])-S0(AL[0])))-((TR[12]-TL[12])-(S1(ER[1])-S1(EL[1]))-DW12))&M32
   for w14 in rs:
    ok4=1 if ((ds0a(w14,DW14)+DW13)&0xF)==0 else 0;f14+=ok4
    EL10=(EL[0]-w14)&M32;ER10=(ER[0]-w14)&M32;AL6=(EL10-T10L)&M32;AR6=(ER10-T10R)&M32
    T9L=(T9Lb-MAJ(AL[1],AL[0],AL6))&M32;T9R=(T9Rb-MAJ(AR[1],AR[0],AR6))&M32;C9L=(C9Lb-CH(EL[2],EL[1],EL10))&M32;C9R=(C9Rb-CH(ER[2],ER[1],ER10))&M32
    if bw_ex((AR[0],AR6,AL[0],AL6,ER[1],ER10,EL[1],EL10,(C9R-T9R-DW13)&M32,(C9L-T9L)&M32,(C9R-DW13)&M32,C9L,rhs13)): e13+=1;f13+=ok4
 return eh,r14,f14,e13,f13,pok
def lr6(s64,np=256):
 rng=s64^0x523646374C495645;tot=bad=k4=k8=0
 for _ in range(4):
  v=[]
  for _ in range(5): rng=(rng+0x9E3779B97F4A7C15)&M64;v.append(sm64(rng)&M32)
  EL5,E4,CE3L,dW7,g0=v;ER5=(EL5+DW5)&M32;act=EL5^ER5;fm=(~act)&M32;rhss=(CH(ER5,E4,g0)-CH(EL5,E4,g0))&M32;bg=g0&act
  for _ in range(np//4):
   rng=(rng+0x9E3779B97F4A7C15)&M64;g=bg|(sm64(rng)&fm)
   if ((CH(ER5,E4,g)-CH(EL5,E4,g))&M32)!=rhss: bad+=1
   err=(ds0a((CE3L-g)&M32,dW7)+DW15)&M32
   if (err&0xF)==0: k4+=1
   if (err&0xFF)==0: k8+=1
   tot+=1
 return tot,bad,k4,k8
def cp_lo(k,n,a):
 lo,hi=1e-12,float(k)/float(n);tgt=1.0-a
 for _ in range(70):
  m=0.5*(lo+hi);lm=math.log(m);l1=math.log(1.0-m);s=0.0;lg=math.lgamma(n+1)
  for j in range(k): s+=math.exp(lg-math.lgamma(j+1)-math.lgamma(n-j+1)+j*lm+(n-j)*l1)
  if s>tgt: lo=m
  else: hi=m
 return 0.5*(lo+hi)
def stat_h4():
 f11_rb=-math.log2(F11_H/float(F11_N));f11_neff=(F11_H*F11_H)/float(F11_SQ);f11_cp95=-math.log2(cp_lo(F11_T,F11_N,0.05))
 s3_e=S3_B16_S1/float(S3_N);s3_v=(S3_B16_S2/float(S3_N)-s3_e*s3_e)*(S3_N/float(S3_N-1))
 l975=math.log(80.0);s3_eb975=-math.log2(s3_e-(math.sqrt(2.0*s3_v*l975/S3_N)+7.0*16.0*l975/(3.0*(S3_N-1))));s3_cp975=-math.log2(cp_lo(S3_GE1,S3_N,0.025))
 wn=wd=0.0
 for k,y,sq in zip(AXB_BITS,AXB_S,AXB_SQ):
  cb=-math.log2(y/float(AXB_N0));vt=(sq-(y*y)/float(AXB_NT))/(AXB_NT-1.0);seb=math.sqrt(AXB_NT*vt)/(y*math.log(2.0))
  wi=1.0/(seb*seb);wn+=wi*k*cb;wd+=wi*k*k
 f7_u975=32.0*(wn/wd+1.9599639845*math.sqrt(1.0/wd));chain_b=40.415636+27.0+10.764528+14.972094+F11_D65K+s3_eb975+f7_u975
 return {"f11_root_b":round(f11_rb,4),"f11_neff":round(f11_neff,2),"f11_cp95_b":round(f11_cp95,4),"s3_eb975_b":round(s3_eb975,4),"s3_cp975_b":round(s3_cp975,4),"f7_ucl975_b":round(f7_u975,4),"h4_chain_b":round(chain_b,4),"h4_reserve_b":round(H4_CHARGED-chain_b,4)+0.0}
def main():
 req=json.loads(sys.stdin.read());sh4=stat_h4();out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)))
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f14,e13,f13,pok=lmc(s64,128);r6n,r6b,fk4,fk8=lr6(s64,256)
  obs={"mini_tids":128,"eq14_hits":eh,"eq14_roots":rn,"f14_k4_pass":f14,"eq13_hits":e13,"swar_dfs_parity_ok":pok,"r6_live_bad":r6b,"f7_live_k4":fk4}
  if idx==0: obs.update(sh4)
  else: obs.update({"f13_k4_pass":f13,"r6_live_roots":r6n,"f7_live_k8":fk8})
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
