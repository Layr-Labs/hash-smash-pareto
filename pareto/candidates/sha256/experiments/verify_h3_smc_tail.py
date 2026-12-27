import base64,bisect,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
_B=zlib.decompress(base64.b85decode("c-jHT0XP0+OCZazy31(s7rOhe*zU^$_4gQT6`5c{#@VmE#ta(5#P}`PGTK6rsXW#GzaBU6RTqCW0$1~V96|mYj`*lA?+w6aF*^)dk3~GP(Ag+&^JuvC5N8vxOH0cR>H(9d;vfd)MT!dL!_sb)FVXWWGh7DeAsYz&%MMMxXkK`~gRHbbdX^W$&yv>hjg}KfjcczJgsh={xfEEtT1d-uT%WzUL0i5)%K;p!+Fq0>#-wl*O?!A3Ox->0zS2v0Jrz6PJ?jRg{%OVCb+dyevW;`5;SyjJ7@L~*Ww0QP79=vpjl#@x7zZik1C(m>yo>G5opw)!6IFCuxA!#Phr<2UOzK3qmQ82rIXAXgw*B=<;O)^*rvw{%df;~0i^3>7+h9B=BKaFcAbk>w92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTLH-{H0"));R3=range(32);RW=(D9,D0,D1,D2,D3)
RC=[(v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M)) for v in (struct.unpack_from("<19I",_B,76*i) for i in range(6))]
XS,XW=RC[0][0],RC[0][1]+(W6,)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def _mi():
 A=[sum(((s0(1<<j)>>i)&1)<<j for j in R3) for i in R3];I=[1<<i for i in R3]
 for c in R3:
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in R3:
   if r!=c and ((A[r]>>c)&1):A[r]^=A[c];I[r]^=I[c]
 cl=[sum(((I[r]>>c)&1)<<r for r in R3) for c in R3];T=[]
 for b in range(4):
  tb=[0]*256
  for k in range(8):
   c_=cl[b*8+k];s=1<<k
   for v in range(s):tb[v|s]=tb[v]^c_
  T.append(tuple(tb))
 return tuple(T)
I0,I1,I2,I3=_mi();si=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def st(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ck(L,R,k,te):
 l=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;r=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M
 return ((L[3]+l-R[3]-r)&M)==te and ((l+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((r+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def c4(cv,bl):
 W=list(bl)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40):s=st(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r6(s):s=(s+0x9E3779B97F4A7C15)&N;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return s,z^(z>>31)
def r3(s):s,z=r6(s);return s,z&M
def rv(s,k):
 a=[]
 for _ in range(k):s,x=r3(s);a.append(x)
 return s,a
def _sg():
 dp=[[0]*4 for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  c0,c1,ma,me,ve=(CA>>b)&1,(CE>>b)&1,(XA>>b)&1,(ME>>b)&1,(VE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=c0+u+(s>>1);se=c1+u+(s&1)
    if (not ma or (sa&1)==ma) and (not me or (se&1)==ve):dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch_=[]
 for k in range(4):
  sh=8*k;ab,eb,mb,nb,vb=(CA>>sh)&255,(CE>>sh)&255,(XA>>sh)&255,(ME>>sh)&255,(VE>>sh)&255;ck_=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=ab+v+(s>>1);se=eb+v+(s&1)
    if (sa&mb)==mb and (se&nb)==vb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck_.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch_.append(tuple(ck_))
 return tuple(ch_)
SG=_sg()
def sw(s):
 c0,c1,c2,c3=SG;br=bisect.bisect_right
 while 1:
  s,a=r6(s);s,b=r6(s);t,p,v,n=c0[0];i=br(p,((a&M)*t)>>32);w=v[i];q=n[i]
  t,p,v,n=c1[q];i=br(p,((a>>32)*t)>>32);w|=v[i];q=n[i];t,p,v,n=c2[q];i=br(p,((b&M)*t)>>32);w|=v[i];q=n[i];t,p,v,n=c3[q];i=br(p,((b>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000:return s,w
def rr_(s4,wl,wr):
 L=R=tuple(s4)
 for r in range(4,16):L=st(*L,wl[r],K[r]);R=st(*R,wr[r],K[r])
 L=st(*L,W6,K[16]);R=st(*R,(W6+D)&M,K[16])
 ok=((L[0],L[1],L[4])==(R[0],R[1],R[4]) and ((L[0]-W6)&M)==CA and ((L[4]-W6)&M)==CE and (L[1]&(XA|G0))==(XA|V0) and (L[5]&G2)==V2 and (R[7]&G4)==G4 and (L[2]^R[2],L[3]^R[3],L[5]^R[5],L[6]^R[6],(L[7]-R[7])&M)==(M9,D,M0,N9,DE))
 return ok,(CA,)+L[1:4]+(CE,)+L[5:],(CA,)+R[1:4]+(CE,)+R[5:]
def mc(s):
 s,u=rv(s,6);q=(u[0]&~(XA|G0)&M)|(XA|V0);db=u[1]&~M9&M;gb=(u[2]&~(M0|G2)&M)|V2;hb=u[3]&~N9&M;er=u[4]|G4
 return s,(CA,q,db|A1,u[5],CE,gb|E1,hb|N9,(er+DE)&M),(CA,q,db|A2,u[5]^D,CE,gb|E2,hb,er)
def rs(s6):
 s=s6^0x534D433430434F52;N0=3072;BF=(1,512,32,8);TW=float(N0*512*32*8);dE=(0x1F00040,0,0,D)
 cp=[];b0=be=t5=t6=t4=tf=ro=0
 for s4,wl,wr in RC:
  ok,bL,bR=rr_(s4,wl,wr);ro+=int(ok)
  c3=(wl[12]+s0(wl[4]))&M;c2=wl[11];c1=(s1(wl[15])+wl[10])&M;c0=(s1(wl[14])+wl[9])&M;c5=(wl[13]+wl[4])&M;cu=[]
  for _ in range(N0):
   s,w6=sw(s);s,w7=r3(s);L=st((bL[0]+w6)&M,*bL[1:4],(bL[4]+w6)&M,*bL[5:],w7,K[17]);R=st((bR[0]+w6)&M,*bR[1:4],(bR[4]+w6)&M,*bR[5:],w7,K[17])
   if ((L[0]-R[0])&M)!=D or L[4]!=R[4]:b0+=1;continue
   if ck(L,R,K[18],dE[0]):cu.append((L,R,w6,w7,0,0,0))
  for q in (1,2,3):
   nx=[]
   if not cu:break
   bf=BF[q];kw,kc,te=K[17+q],K[18+q],dE[q]
   for L,R,w6,w7,w8,w9,w0 in cu:
    for _ in range(bf):
     s,w=r3(s);L2=st(*L,w,kw);R2=st(*R,w,kw)
     if ck(L2,R2,kc,te):nx.append((L2,R2,w6,w7,w if q==1 else w8,w if q==2 else w9,w if q==3 else w0))
   cu=nx
  cr=0
  for L,R,w6,w7,w8,w9,w0 in cu:
   W=[0]*4+list(wl[4:16])+[0]*24
   W[3]=(w9-s1(w7)-c3)&M;W[2]=(w8-s1(w6)-c2-s0(W[3]))&M;W[1]=(w7-c1-s0(W[2]))&M;W[0]=(w6-c0-s0(W[1]))&M;W[5]=si((w0-s1(w8)-c5)&M)
   for t in range(16,40):W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w6,w7,w8,w9,w0]:be+=1;continue
   okt=1
   for r_ in (21,22,23):
    L=st(*L,W[r_],K[r_]);R=st(*R,W[r_],K[r_]);Lc=st(*L,0,K[r_+1]);Rc=st(*R,0,K[r_+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]:okt=0;break
   if not okt:continue
   L=st(*L,W[24],K[24]);R=st(*R,W[24],K[24]);t5+=tuple((L[i]-R[i])&M for i in range(8))==(0,0,0,0,0,0,0,D)
   L=st(*L,W[25],K[25]);R=st(*R,(W[25]+D)&M,K[25]);t6+=L==R
   for r_ in range(26,40):L=st(*L,W[r_],K[r_]);R=st(*R,W[r_],K[r_])
   if L==R:cr+=1;t4+=1;tf+=int(d1(W[25],D)==0x205000)
  cp.append(cr/TW)
 mp=sum(cp)/len(cp) if cp else 0.0
 return {"real_cores_ok":ro,"biject_err":be,"smc_bad0":b0,"smc_n_final":t4,"smc_s25_eq":t5,"smc_s26_eq":t6,"smc_r40_eq":t4,"smc_f25_40r":tf,"smc_pool_b":round(-math.log2(mp),4) if mp>0 else 99.0}
def rh(s6):
 s=s6^0x48314832454D5000;f4=sg=f5=cj=0;a2,a1,e4,e3,e2s,e1s=XS[2:]
 for _ in range(16):
  s,pf=rv(s,15);s,wb=r3(s)
  for j in range(128):
   cv=c4(IV,pf+[(wb+j)&M]);A0,B0=cv[0],cv[1]
   e2=(a2-S0(a1)-mj(a1,A0,B0)+cv[2])&M;w5=(XW[5]+e2s-e2)&M;e1=(a1-S0(A0)-mj(A0,B0,cv[2])+cv[3])&M;w4=(XW[4]+e1s+ch(e4,e3,e2s)-e1-ch(e4,e3,e2))&M
   sa,sb,sc,sd,se,sf,sg_,sh=cv;w03=[]
   for r in range(4):t1=(XS[3-r]-S0(sa)-mj(sa,sb,sc))&M;wr=(t1-sh-S1(se)-ch(se,sf,sg_)-K[r])&M;w03.append(wr);sa,sb,sc,sd,se,sf,sg_,sh=st(sa,sb,sc,sd,se,sf,sg_,sh,wr,K[r])
   W=w03+[w4,w5]+list(XW[6:16])
   for t in range(16,26):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
   a=((((d0(w4,D4)+D2)>>16)&15)==0);b=(((CA+W[16])&0x240)==0x240 and ((CE+W[16])&0x42000)==0x40000);c=(d1(W[25],D)==0x205000)
   f4+=a;sg+=b;f5+=c;cj+=a and b and c
 s,p5=rv(s,15);s,wb=r3(s);s,t2=r3(s);t2&=0xFFFFF;t1=t2&0xFFFF;s5=IV
 for r in range(15):s5=st(*s5,p5[r],K[r])
 s2=set();c2=h6=h0=0;BK=512;R=((1<<(35*BK))-1)//((1<<35)-1);MK=R*M;sp=lambda c:R*(c&M)
 rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in (2,6,7,11,13,17,18,19,22,25)};s3,s0_=sp(0x1FFFFFFF),sp(0x3FFFFF)
 def rt(x,n):a,b,q=rm[n];return ((x>>n)&a)|((x&b)<<q)
 S0v=lambda x:rt(x,2)^rt(x,13)^rt(x,22);S1v=lambda x:rt(x,6)^rt(x,11)^rt(x,25);s0v=lambda x:rt(x,7)^rt(x,18)^((x>>3)&s3);s1v=lambda x:rt(x,17)^rt(x,19)^((x>>10)&s0_)
 s5v=tuple(sp(x) for x in s5);p5v=[sp(x) for x in p5];kv=[sp(K[r]) for r in range(15,40)];ic=sum(j<<(35*j) for j in range(BK))
 for bi in range(128):
  a,b,c,d,e,f,g,h=s5v;W=p5v+[(sp((wb+bi*BK)&M)+ic)&MK]
  for r in range(25):
   wn=W[15] if r==0 else (s1v(W[r+13])+W[r+8]+s0v(W[r])+W[r-1])&MK
   if r:W.append(wn)
   t1_=(h+S1v(e)+((e&f)^((MK^e)&g))+kv[r]+wn)&MK;t2_=(S0v(a)+((a&b)^(a&c)^(b&c)))&MK;a,b,c,d,e,f,g,h=(t1_+t2_)&MK,a,b,c,(d+t1_)&MK,e,f,g
  for j in range(BK):
   aj=(a>>(35*j))&M;v=aj&0xFFFFFF;h6+=(aj&0xFFFF)==t1;h0+=(aj&0xFFFFF)==t2;c2+=v in s2;s2.add(v)
 return {"h1_w65k_col24":c2,"h1_w65k_hit16":h6,"h1_w65k_hit20":h0,"h2_f4_cnt":f4,"h2_sg_cnt":sg,"h2_f25_cnt":f5,"h2_joint3_cnt":cj}
def main():
 rq=json.loads(sys.stdin.read());to=[]
 for it in rq.get("trials",[]):
  td=int(it["trial"]);s=int.from_bytes(hashlib.sha256(f"{it['seed']}:{td}".encode()).digest()[:8],"little")
  if td==0:ob=rs(s);ob.update(rh(s))
  else:
   s,bL,bR=mc(s);s,w6=sw(s);s,w7=r3(s);L=st((bL[0]+w6)&M,*bL[1:4],(bL[4]+w6)&M,*bL[5:],w7,K[17]);R=st((bR[0]+w6)&M,*bR[1:4],(bR[4]+w6)&M,*bR[5:],w7,K[17])
   ob={"r17_det_ok":int(((L[0]-R[0])&M)==D and L[4]==R[4])}
  to.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__":main()
