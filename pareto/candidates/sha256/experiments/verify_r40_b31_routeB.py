import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
A6,E6=(CA+W6)&M,(CE+W6)&M
IM=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
KB=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
_B=zlib.decompress(base64.b85decode("c-jH*0uTL`6psym#I}hAPj@1r5#TiTEE2lJ);dNHF_llhb*`c?CTxq#$ii$+L%SU<9G~_`G2Twg!k%of@7VrMS4D7|RMBu+TTq^g^ORta&=D%tJE}$~7JwArpv&a8+JOU2F+|thXfOpB7Ctwp4XXwm5PgPRl&gsvcjs_L9`YFY8D@9RT-e6a;rqOoUGy(=FF}Wqj!aN$r{Y#h=B10GZEEh0=+Nyww0(XrUE9_fG5j2!+UQvKvegv&CN&ex`JH%Vj%ivB%9GjGwB6yYDa6#ah^mBdk8S(tyyw{(q&DA-SOVnwKz3549ZLpdA%wn3ZF%XYMlhdQn0BSr5Q1(>Wkc@rDs(cT<tP|-l=Fr;O4>iFa{rA~H*jERFKsxEN#e}6Rv?okT~AgFFm;B2HT#Qc6+T$>(*h8NX{kxgpbhke)30u_Z4>xJd)K!9al;&3UW`m_JkuplRx!b!Z1`s%P1y=BOlv0%uznmz4&taM^CiaaHG@s%;|R@~RS<_*v|%=sU{4<HLPq`x^7j#h<rI<AG|Mh;BBJ`)Nh*wKOVs703?H@}uzkdGM0mH0cP=wTc6-E%92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTNS>ht&Dc?x%$?+XJkfK(<<L2x|oe|Xk8oee~ts5U6=x<w53I7Y@4&iB2-DRyYk=@X5+J(PX#P0`CH$w5c=bXHY@>4kEMO17qW;!6ARX~HE8V!13KGSqc3z<D@A*lJ7SsWTRtYBhO_WIJ{DJUGpOX|$UKF~u{`t0(y3gnL_v6EX@+C_4veLAb3C===qQ->bDD9Bx1"));RW=(D9,D0,D1,D2,D3);R3=range(32)
S7=tuple(((*p[:4],W4,*p[4:13],W4_,W5),(*p[:4],(W4+D4)&M,p[4],*p[13:16],*((p[8+j]+RW[j])&M for j in range(5)),(W4_+D4_)&M,(W5+D5)&M)) for p in (struct.unpack_from("<16I",_B,64*i) for i in range(7)))
U2=tuple((v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M)) for v in (struct.unpack_from("<19I",_B,448+76*i) for i in range(4)))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def st(s,w,k):a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c4(cv,bl):
 W=list(bl)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40):s=st(s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def v7():
 ok=0
 for wl,wr in S7:
  L,R=list(wl),list(wr)
  for t in range(16,40):L.append((s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16])&M);R.append((s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16])&M)
  ok+=int([t for t in range(40) if L[t]!=R[t]]==[4,*range(6,17),25] and ((R[16]-L[16])&M,(R[25]-L[25])&M,L[5],d0(L[4],D4),d0(L[16],D),d1(L[16],D))==(D,D,R[5],-D2&M,-D5&M,-D1&M))
 return ok
def rk(rs):
 bs=[]
 for v in rs:
  for b in bs:v=min(v,v^b)
  if v:bs.append(v);bs.sort(reverse=True)
 return len(bs)
def pf():
 lo=s1(D)==0x205000 and s0(D)==0x11002000 and all(s1(1<<j)==s1((1<<j)^D)^0x205000 for j in R3)
 r1=[sum(((s1(1<<j)>>b)&1)<<j for j in R3) for b in (21,14,12)];r0=[sum(((s0(1<<j)>>b)&1)<<j for j in R3) for b in (28,24,13)]
 return int(lo and rk(r1)==3 and rk(r1+r0)==6 and {(((1-2*a)<<21)+((1-2*b)<<14)+((1-2*c)<<12))&M for a in (0,1) for b in (0,1) for c in (0,1)}==set(IM))
def mk(u):
 q=(u[0]&~(XA|G0)&M)|(XA|V0);db=u[1]&~M9&M;gb=(u[2]&~(M0|G2)&M)|V2;hb=u[3]&~N9&M;er=u[4]|G4
 return (A6,q,db|A1,u[5],E6,gb|E1,hb|N9,(er+DE)&M),(A6,q,db|A2,u[5]^D,E6,gb|E2,hb,er)
def ck(sh):
 ws=struct.unpack(">22I",hashlib.shake_256(bytes.fromhex(sh)).digest(88));b0=ws[:16];s5=IV
 for r in range(15):s5=st(s5,b0[r],K[r])
 W=list(b0);s=st(s5,W[15],K[15])
 for r in range(16,40):W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M);s=st(s,W[r],K[r])
 ho=int(tuple((IV[i]+s[i])&M for i in range(8))==c4(IV,b0));u=ws[16:];sw=s1(u[0]);dd=d1(u[0],D)
 fo=int(dd==((((1-2*((sw>>21)&1))<<21)+((1-2*((sw>>14)&1))<<14)+((1-2*((sw>>12)&1))<<12))&M) and dd in IM)
 l0,r0=mk(u);sL=st(l0,ws[0],K[17]);sR=st(r0,ws[0],K[17])
 return ho,int(((S0(l0[0])+MJ(*l0[:3]))&M)==((S0(r0[0])+MJ(*r0[:3]))&M) and (((sL[4]-sL[0])&M)^((sR[4]-sR[0])&M))==D),fo
def vc():
 vm,vv=0xE0BA674,0x800A250;fb=[i for i in R3 if not((vm>>i)&1) and i not in (29,31)];f2=int(len(fb)==16)
 for t in range(256):
  w=0
  for i in R3:
   wb=(((vv>>i)&1)^1) if (vm>>i)&1 else ((((w>>8)&1)^1) if i==29 else (((w>>20)&1) if i==31 else ((t>>(fb.index(i)&7))&1 if fb.index(i)<8 else ((t*13+i)>>3)&1)))
   w|=wb<<i
  y=(d0(w,D2)+D1)&M
  if not any(((y+im)&M)==0 for im in IM):f2=0
 kw=[];w=W5;t0,t1=(-D4_)&M,(-D0)&M;b5=0
 for hi in range(4):
  if hi:w^=KB[4] if hi&1 else KB[5]
  for j in range(16):
   kw.append(w);b5+=int(d0(w,D5)!=t0 or d1(w,D5)!=t1)
   if j<15:w^=KB[(0,1,0,2,0,1,0,3,0,1,0,2,0,1,0)[j]]
 ko=int(len(set(kw))==64 and rk(KB)==6 and (G0&XA)==0 and (G2&M0)==0 and b5==0);uo=0
 for s4,wl,wr in U2:
  L=R=s4
  for r in range(4,15):L=st(L,wl[r],K[r]);R=st(R,wr[r],K[r])
  L7=st(st(L,W5,K[15]),W6,K[16]);R7=st(st(R,(W5+D5)&M,K[15]),(W6+D)&M,K[16])
  o7=((L7[0],L7[1],L7[4])==(R7[0],R7[1],R7[4]) and (L7[4]&ME)==VE and (L7[1]&G0)==V0 and (L7[5]&G2)==V2 and (R7[7]&G4)==G4 and ((L7[0]-W6)&M)==CA and ((L7[4]-W6)&M)==CE and (L7[2]^R7[2])==M9 and (L7[5]^R7[5])==M0 and ((L7[7]-R7[7])&M)==DE)
  v6=0
  for w_ in kw:
   l6=st(L,w_,K[15]);r6=st(R,(w_+D5)&M,K[15])
   if l6[0]==r6[0] and (l6[0]&XA)==XA and (l6[4]^r6[4])==M0:l7=st(l6,0,K[16]);r7=st(r6,D,K[16]);v6+=int(l7[0]==r7[0] and l7[4]==r7[4])
  uo+=int(o7 and v6==64)
 def xb(m):
  k=ti=0
  for sp in range(32):f=(m>>sp)&1;ti+=(2 if f else 3)<<k;k+=not f
  return ti+(1<<k)
 bu=xb(0xBDF45EA8)+xb(0xFDF67EA8)+xb(0xFFF77EA8);bp=8192;dp=[[0]*33,[0]*33];dp[0][0]=1
 for b in range(32):
  db=(D4>>b)&1;nx=[[0]*33,[0]*33]
  for ci in (0,1):
   df=db^ci
   for f in range(33):
    if not dp[ci][f]:continue
    nf=f+(not df);cv=dp[ci][f]+((2 if df else 3)<<f)
    for el in (0,1):
     co=(el+db+ci)>>1
     if cv>nx[co][nf]:nx[co][nf]=cv
  dp=nx
 xr=max(dp[c][f]-1+(1<<f) for c in (0,1) for f in range(33) if dp[c][f])
 bt=lambda m:round((1700000000.0-m)**2/(2*(bp*m+bp*(1700000000.0-m)/3)),3)
 return f2,ko,uo,bp,bu,xr,bt(1050000000.0),bt(1.25*1050000000.0),bt(1.5*1050000000.0)
def main():
 rq=json.loads(sys.stdin.read());ot=[]
 for it in rq["trials"]:
  ix=it["trial"];ho,co,fo=ck(it["seed"])
  if ix==0:
   s7=v7();f_=pf();f2,ko,uo,bp,bu,xr,b1,b2,b3=vc()
   ob={"hoist_ok":ho,"core17_ok":co,"f25_linear_law_ok":fo,"sched7_fips40_ok":s7,"f25_partition_ok":f_,"f12_aff16_ok":f2,"k6_gray64_ok":ko,"cg25_u2_ok":uo,"b_prime_cap":bp,"b_prime_unc":bu,"r5_dfs_max_it":xr,"bern_tr_1x":b1,"bern_tr_125x":b2,"bern_tr_15x":b3,"all_kat_ok":int(ho==1 and co==1 and fo==1 and s7==7 and f_==1 and f2==1 and ko==1 and uo==4 and bp==8192 and bu==137543 and xr==207692541 and b1>=10000.0 and b2>=5000.0 and b3>=500.0)}
  else:ob={"hoist_ok":ho,"core17_ok":co,"f25_linear_law_ok":fo}
  ot.append({"trial":ix,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":main()
