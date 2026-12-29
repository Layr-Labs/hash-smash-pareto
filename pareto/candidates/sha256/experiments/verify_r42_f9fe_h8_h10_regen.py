import hashlib as H,json as J,struct as S,sys
M=4294967295;Q=(1<<64)-1;B=1<<31;Z=1<<63
W16,W15=3430354585,1078214832
W14T=(2420339480,268007440,2403564568,284784400,272791408,2415426680,256014448,2432201592)
DW17,DW16,DW15,DW14,DW13,DW12,DW6=285220864,4194172928,2160870016,523767650,4292857856,201046424,2125184640
W18,W17=3525450470,2290909891;A18=(3965507724+W18)&M;E18=(3543513684+W18)&M
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
B16=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824)
B15=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456)
B14=(133121,1074135556,128,8781824,4456448)
def _ctz(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
V16={_ctz(v):v for v in B16};V15={_ctz(v):v for v in B15};V14={_ctz(v):v for v in B14}
def S0(x):return((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&M
def S1(x):return((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&M
def s0(x):return((x>>7|x<<25)^(x>>18|x<<14)^(x>>3))&M
def ds0(w,d):return(s0(w+d&M)-s0(w))&M
AB=sorted(set(V16)|set(V15))
TR=[(b,0 if(b in V15 and b in V16)else 1 if b in V15 else 2,V15.get(b,0),V16.get(b,0),tuple(range(b+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,b in enumerate(AB)]
X=sorted(V14);F13T=[(b,V14[b],tuple(range(b+1,X[i+1]if i+1<len(X)else 32)),i+1 if i+1<len(X)else-1)for i,b in enumerate(X)]
D14T=[(-ds0(W15^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),DW15))&M for i in range(8)]
LF=tuple(((x<<1)&14)|(((x>>3)^(x>>2))&1)for x in range(16))
def _t8ok():
 for i in range(8):
  c0=c1=0;w0=W14T[i];d=D14T[i]
  for m in range(32):
   w=w0
   for k in range(5):
    if m>>k&1:w^=B14[k]
   y=ds0(w,d);c0+=y==4218880;c1+=y==4186112
  if c0!=16 or c1!=16:return 0
 return 1
T8OK=_t8ok()
def ts(k,c):
 A=[*k,c&Q,0,0,0,31]+[0]*11+[Z,0,0,0,0]
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];D=[C[(x+4)%5]^((C[(x+1)%5]<<1|C[(x+1)%5]>>63)&Q)for x in range(5)];Y=[0]*25
  for j in range(25):v=A[j]^D[j%5];n=RH[j];Y[PI[j]]=(v<<n|v>>64-n)&Q if n else v
  for y in range(0,25,5):
   for x in range(5):A[y+x]=Y[y+x]^(~Y[y+(x+1)%5]&Q)&Y[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
def sc(r,fm,fv):
 o,p,fr=fv,0,~fm&M
 for b in range(32):
  if fr>>b&1:o|=(r>>p&1)<<b;p+=1
 return o
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
KW=((K[18]+W18&M,K[18]+W18+B&M),(K[17]+W17&M,K[17]+W17+DW17&M))
def mk(w,oi):
 b0=oi*148
 a7,db,g,h,e5,a5=(sc(gb(w,b0,12),4206696149,2996568768),sc(gb(w,b0+12,26),571736640,0),sc(gb(w,b0+38,19),1353266836,0),sc(gb(w,b0+57,29),537133568,0),sc(gb(w,b0+86,30),1073742336,1073742336),gb(w,b0+116,32))
 A=[[a7,db|33554496,a5],[a7,db|538182144,a5^B]];E=[[g|8389248,h|537133568,e5+2147483136&M],[g|8921216,h,e5]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   x,y,z=a[r],a[r+1],a[r+2];tr=(A18 if r==0 else a[r-1])-S0(x)-(x&(y|z)|y&z)&M;t.append(tr)
   if r<6:a.append((E18 if r==0 else e[r-1])-tr&M)
   if r<2:p,q,u=e[r],e[r+1],e[r+2];e.append(tr-S1(p)-(p&q^(~p&M)&u)-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-(E[k][2]&E[k][3]^(~E[k][2]&M)&E[k][4])-K[16]-DW16*k&M for k in(0,1)]
 T2=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-K[14]&M for k in(0,1)]
 E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[15]-DW15*k&M for k in(0,1)]
 T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
 return(cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E3[0],E3[1],~E[0][3]&M,~E[1][3]&M,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],DW6-C2[1]+C2[0]+DW14+T2[1]-T2[0]&M,T[0][5],T[1][5],T2[0],T2[1],C2[0],C2[1])
def run_o(o,lo):
 o0,o1,o2,o3,o4,o5,o6,o7,o8,o9,o10,o11,o12,o13,o14,o15,rh0,o17,o18,o19,o20,o21,o22=o
 no14=~o14&M;no15=~o15&M;hi=[0]*10;raw=[0]*10;lf=LF
 def I(idx):
  raw[idx]+=1;v=lf[lo[idx]];lo[idx]=v
  if v==1:hi[idx]+=1
 def f13(L,P,fi):
  xL=o0-P&M;xR=o1-P&M;yL=o2-P&M;yR=o3-P&M;bL=o4-(o6&xL)&M;bR=o5-(o7&xR)&M;tL=o8-(o10&yL)&M;tR=o9-(o11&yR)&M
  e3L=bL-L&M;e3R=bR-L&M;a7L=bL-tL-L&M;a7R=bR-tR-L&M;d14=D14T[fi]
  T2L=o19-(o12&(yL|a7L)|yL&a7L)&M;T2R=o20-(o13&(yR|a7R)|yR&a7R)&M
  C2L=o21-(o14&xL^no14&e3L)&M;C2R=o22-(o15&xR^no15&e3R)&M
  r14=o13-o12-S0(yR)+S0(yL)-o18+o17+S1(xR)-S1(xL)+DW13&M;ca1=C2R-T2R-d14&M;ca2=C2L-T2L&M;ce1=C2R-d14&M;ce2=C2L
  mb,mx,lb,lx,rb,re,cb,ce=yR&a7R,yR^a7R,yL&a7L,yL^a7L,xR&e3R,~xR&M,xL&e3L,~xL&M
  def g(ni,w):
   N,v4,ex,nx=F13T[ni];hi[7]+=1;raw[7]+=1;cw=w^v4 if w>>N&1 else w
   for _ in 0,1:
    e=((mb^(mx&(ca1-cw&M)))+(cb^(ce&(ce2-cw&M)))-(lb^(lx&(ca2-cw&M)))-(rb^(re&(ce1-cw&M)))-r14)&M
    if not(e>>N&1):
     for bx in ex:
      hi[8]+=1;raw[8]+=1
      if e>>bx&1:break
     else:
      if nx<0:hi[9]+=1;raw[9]+=1
      else:g(nx,cw)
    cw^=v4
  g(0,W14T[fi])
 def ev(f,l,ne,nr):
  xL=o0-l&M;xR=o1-l&M;yL=o2-l&M;yR=o3-l&M;bL=o4-(o6&xL)&M;bR=ne-(o7&xR)&M;tL=o8-(o10&yL)&M;tR=o9-(o11&yR)&M
  aL=bL-tL-f&M;aR=bR-tR-f&M;eL=bL-f&M;eR=bR-f&M
  return((o13&(yR|aR)|yR&aR)-(o12&(yL|aL)|yL&aL)+(o14&xL^no14&eL)-(o15&xR^no15&eR)-nr)&M
 def V(ni,L,P,G,O,f6,s9,fi,R):
  N,k,v5,v6,ex,nx=TR[ni];mm=M
  if N==6:
   I(0);c60=P^v6 if P>>6&1 else P;c5b=L^v5 if L>>6&1 else L
   for nf in 0,1:
    nr=O-192&mm if nf else O;c50=c5b^578813952 if nf else c5b;l=c60
    for _ in 0,1:
     f=c50
     for _ in 0,1:
      e=ev(f,l,G,nr)
      if not(e>>6&1):
       for bx in ex:
        I(3)
        if e>>bx&1:break
       else:V(nx,f,l,G,nr,nf,s9,fi,R)
      f^=v5
     l^=v6
  elif N in(9,11,20,21):
   if N==21:
    I(1);I(5);f=(L^v5 if L>>21&1 else L)&~16777216
    for _ in 0,1:
     b0=((f>>12)^(f>>21)^1)&1;c5b=f|(b0<<24);ne=G+(b0<<25)&mm;nr=O+(b0<<25)&mm;c6b=P^(b0<<31)
     if not(ev(c5b,c6b,ne,nr)>>21&1):V(nx,c5b,c6b,ne,nr,f6,s9,fi,R|b0)
     f^=v5
   else:
    I(2)
    if N==20:I(4)
    c60=P^v6 if P>>N&1 else P;dd=7340032 if s9 else 4287627264
    for b in 0,1:
     if N==9:nr=O+26214912&mm if b else O;ne=G;f=L^2751463424 if b else L;l=c60;ns,nf2,nb=b,fi,R
     elif N==11:nr=O+dd&mm if b else O;ne=G;f=L^603981824 if b else L;l=c60;ns,nf2,nb=s9,(f6<<2)|(b<<1)|(s9^b),R
     else:nr=O+(b<<21)&mm;ne=G+(b<<21)&mm;f=L&~1048576|(b<<20);l=c60^(b<<23);ns,nf2,nb=s9,fi,b<<1
     for _ in 0,1:
      if not(ev(f,l,ne,nr)>>N&1):V(nx,f,l,ne,nr,f6,ns,nf2,nb)
      l^=v6
  elif k==0:
   I(0);l=P^v6 if P>>N&1 else P;c50=L^v5 if L>>N&1 else L
   for _ in 0,1:
    f=c50
    for _ in 0,1:
     e=ev(f,l,G,O)
     if not(e>>N&1):
      for bx in ex:
       I(3)
       if e>>bx&1:break
      else:V(nx,f,l,G,O,f6,s9,fi,R)
     f^=v5
    l^=v6
  elif k==1:
   I(1);f=L^v5 if L>>N&1 else L
   for _ in 0,1:
    if N!=27 or((0x5cb5b55c5cf5b55c>>(R<<4))>>((f>>13&1)|((f>>16&1)<<1)|((f>>17&1)<<2)|(((f>>27^f>>10)&1)<<3))&1):
     e=ev(f,P,G,O)
     if not(e>>N&1):
      for bx in ex:
       I(3)
       if e>>bx&1:break
      else:V(nx,f,P,G,O,f6,s9,fi,R)
    f^=v5
  else:
   I(2);l=P^v6 if P>>N&1 else P
   for _ in 0,1:
    if not((N==19 and((l>>19^l>>10)&1))or(N==26 and((l>>16^l>>23^l>>24^l>>26)&1))):
     e=ev(L,l,G,O)
     if not(e>>N&1):
      for bx in ex:
       I(3)
       if e>>bx&1:break
      else:
       if nx<0:hi[6]+=1;raw[6]+=1;f13(L,l,fi)
       else:V(nx,L,l,G,O,f6,s9,fi,R)
    l^=v6
 V(0,W15,W16,o5,rh0,0,0,0,0);return hi,raw
def rch_dp(W,eb2,U,eb1,cr,cl,O,dW,yt):
 c1,e1,c2,e2=U&eb1,~U&M,W&eb2,~W&M;dp=[0]*33;dp[0]=1
 for i in range(32):
  cu,nx=dp[i],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,O>>i&1
  for s in range(8):
   if cu>>s&1:
    bR,bL,br=s>>2&1,s>>1&1,s&1
    for w in 0,1:
     tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
     if tS&1==rb:nx|=1<<(((tR<0)<<2)|((tL<0)<<1)|(tS<0))
  dp[i+1]=nx
  if not nx:return 0,0
 vl=[0]*33;vl[32]=dp[32]
 for i in range(31,-1,-1):
  cu,vn,v=dp[i],vl[i+1],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,O>>i&1
  for s in range(8):
   if cu>>s&1:
    bR,bL,br=s>>2&1,s>>1&1,s&1
    for w in 0,1:
     tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
     if tS&1==rb and vn>>(((tR<0)<<2)|((tL<0)<<1)|(tS<0))&1:v|=1<<s;break
  vl[i]=v
 if not vl[0]:return 0,0
 st=[(0,0,0)]
 for _ in range(4096):
  if not st:return 0,0
  sp,s,ac=st.pop()
  if sp==32:
   if ds0(ac,dW)==yt:return 1,int((((c2^(e2&((cr-ac)&M)))-(c1^(e1&((cl-ac)&M))))&M)==O)
   continue
  bR,bL,br=s>>2&1,s>>1&1,s&1;rc,lc,k2,f2,k1,f1,rb=cr>>sp&1,cl>>sp&1,c2>>sp&1,e2>>sp&1,c1>>sp&1,e1>>sp&1,O>>sp&1
  for w in 1,0:
   tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
   if tS&1==rb:
    ns=((tR<0)<<2)|((tL<0)<<1)|(tS<0)
    if vl[sp+1]>>ns&1:st.append((sp+1,ns,ac|(w<<sp)))
 return 0,0
def rt(sb,ti):
 k=S.unpack("<4Q",H.sha256(sb+b"r42t8h8").digest());w=ts(k,ti*16)
 lo=[1]*6;F=[0]*10;bv=0;NO=2
 bds=(6051069,15816720384,28557639936,65248692480,301989888,1207959552,38654705664,1198295875584,19559281065984)
 for oi in range(NO):
  hi,rw=run_o(mk(w,oi),lo)
  for j in range(10):F[j]+=hi[j]
  bv+=int(any(rw[i]>b for i,b in enumerate(bds)))
 W,eb2,U,eb1,cr,cl,w0,dW=S.unpack("<8I",H.sha256(sb+b"dp32"+S.pack(">I",ti)).digest());W=0;U=(U&~16843009)|4278124286
 c1,e1,c2,e2=U&eb1,~U&M,W&eb2,~W&M;O=((c2^(e2&((cr-w0)&M)))-(c1^(e1&((cl-w0)&M))))&M;rw,rb=rch_dp(W,eb2,U,eb1,cr,cl,O,dW,ds0(w0,dW))
 return{"outers":NO,"q_hi":round(F[0]/NO,2),"p15_hi":round(F[1]/NO,2),"p16_hi":round(F[2]/NO,2),"ex1_hi":round(F[3]/NO,2),"b20_hi":round(F[4]/NO,2),"b21_hi":round(F[5]/NO,2),"eq17":round(F[6]/NO,2),"f13_p":round(F[7]/NO,2),"f13_ex":round(F[8]/NO,2),"f14_tot":F[9],"bdet_viol":bv,"trips_h10":int(F[9]>128*NO or bv>0),"rch_exact_ok":rw,"rch_miss":1-rb,"t8_8br_ok":T8OK}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
