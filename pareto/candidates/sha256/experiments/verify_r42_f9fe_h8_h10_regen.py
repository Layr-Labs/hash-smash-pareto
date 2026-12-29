import hashlib as H,json as J,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63
W16,W15=0xcc770e99,0x404440b0
W14T=(0x90437318,0xff97810,0x8f437c18,0x10f97710,0x10427770,0x8ff87c78,0xf427870,0x90f87378)
DW17,DW16,DW15,DW14,DW13,DW12,DW6=0x11002000,0xf9fe0000,0x80cc4280,0x1f380f62,0xffdfd000,0xbfbb998,0x7eabbe80
W18,W17=0xd2221ae6,0x888c82c3;A18=(0xec5cd88c+W18)&M;E18=(0xd335ba54+W18)&M
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(0x8000808B,Z|139,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
B16=(0x200011,2,4,8,32,0x800040,128,0x20100100,512,0x80004400,2048,0x11000,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x1000000,0x4000000,0x40000000)
B15=(1,2,4,8,64,0x2a000400,0x801000,8192,0x10000,0x20000,0x200000,0x88000000,0x10000000)
B14=(0x20801,0x40060204,128,0x860000,0x440000)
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
F13B=sorted(V14);F13T=[(b,V14[b],tuple(range(b+1,F13B[i+1]if i+1<len(F13B)else 32)),i+1 if i+1<len(F13B)else-1)for i,b in enumerate(F13B)]
D14T=[(-ds0(W15^(0x22800000 if i&4 else 0)^(0x80000800 if i&2 else 0)^(0xa4000000 if i&1 else 0),DW15))&M for i in range(8)]
LF=tuple(((x<<1)&14)|(((x>>3)^(x>>2))&1)for x in range(16))
def _t8ok():
 for i in range(8):
  c0=c1=0;w0=W14T[i];d=D14T[i]
  for m in range(32):
   w=w0
   for k in range(5):
    if m>>k&1:w^=B14[k]
   y=ds0(w,d);c0+=y==0x406000;c1+=y==0x3fe000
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
 a7,db,g,h,e5,a5=(sc(gb(w,b0,12),0xfabd16d5,0xb29c02c0),sc(gb(w,b0+12,26),0x22140240,0),sc(gb(w,b0+38,19),0x50a93694,0),sc(gb(w,b0+57,29),0x20040200,0),sc(gb(w,b0+86,30),0x40000200,0x40000200),gb(w,b0+116,32))
 A=[[a7,db|0x2000040,a5],[a7,db|0x20140200,a5^B]];E=[[g|0x800280,h|0x20040200,e5+0x7ffffe00&M],[g|0x882080,h,e5]];T=[[],[]]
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
 def inc(idx):
  raw[idx]+=1;v=lf[lo[idx]];lo[idx]=v
  if v==1:hi[idx]+=1
 def f13(w5,w6,fi):
  xL=o0-w6&M;xR=o1-w6&M;yL=o2-w6&M;yR=o3-w6&M;bL=o4-(o6&xL)&M;bR=o5-(o7&xR)&M;tL=o8-(o10&yL)&M;tR=o9-(o11&yR)&M
  e3L=bL-w5&M;e3R=bR-w5&M;a7L=bL-tL-w5&M;a7R=bR-tR-w5&M;d14=D14T[fi]
  T2L=o19-(o12&(yL|a7L)|yL&a7L)&M;T2R=o20-(o13&(yR|a7R)|yR&a7R)&M
  C2L=o21-(o14&xL^no14&e3L)&M;C2R=o22-(o15&xR^no15&e3R)&M
  r14=o13-o12-S0(yR)+S0(yL)-o18+o17+S1(xR)-S1(xL)+DW13&M;ca1=C2R-T2R-d14&M;ca2=C2L-T2L&M;ce1=C2R-d14&M;ce2=C2L
  mb,mx,lb,lx,rb,re,cb,ce=yR&a7R,yR^a7R,yL&a7L,yL^a7L,xR&e3R,~xR&M,xL&e3L,~xL&M
  def g(ni,w):
   bf,v4,ex,nx=F13T[ni];hi[7]+=1;raw[7]+=1;cw=w^v4 if w>>bf&1 else w
   for _ in 0,1:
    e=((mb^(mx&(ca1-cw&M)))+(cb^(ce&(ce2-cw&M)))-(lb^(lx&(ca2-cw&M)))-(rb^(re&(ce1-cw&M)))-r14)&M
    if not(e>>bf&1):
     for bx in ex:
      hi[8]+=1;raw[8]+=1
      if e>>bx&1:break
     else:
      if nx<0:hi[9]+=1;raw[9]+=1
      else:g(nx,cw)
    cw^=v4
  g(0,W14T[fi])
 def ev(c5,c6,ne,nr):
  xL=o0-c6&M;xR=o1-c6&M;yL=o2-c6&M;yR=o3-c6&M;bL=o4-(o6&xL)&M;bR=ne-(o7&xR)&M;tL=o8-(o10&yL)&M;tR=o9-(o11&yR)&M
  aL=bL-tL-c5&M;aR=bR-tR-c5&M;eL=bL-c5&M;eR=bR-c5&M
  return((o13&(yR|aR)|yR&aR)-(o12&(yL|aL)|yL&aL)+(o14&xL^no14&eL)-(o15&xR^no15&eR)-nr)&M
 def dfs(ni,w5,w6,e5r,rh,f6,s9,fi,b01):
  bf,k,v5,v6,ex,nx=TR[ni];mm=M
  if bf==6:
   inc(0);c60=w6^v6 if w6>>6&1 else w6;c5b=w5^v5 if w5>>6&1 else w5
   for nf in 0,1:
    nr=rh-0xc0&mm if nf else rh;c50=c5b^0x22800000 if nf else c5b;c6=c60
    for _ in 0,1:
     c5=c50
     for _ in 0,1:
      e=ev(c5,c6,e5r,nr)
      if not(e>>6&1):
       for bx in ex:
        inc(3)
        if e>>bx&1:break
       else:dfs(nx,c5,c6,e5r,nr,nf,s9,fi,b01)
      c5^=v5
     c6^=v6
  elif bf in(9,11,20,21):
   if bf==21:
    inc(1);inc(5);c5=(w5^v5 if w5>>21&1 else w5)&~0x1000000
    for _ in 0,1:
     b0=((c5>>12)^(c5>>21)^1)&1;c5b=c5|(b0<<24);ne=e5r+(b0<<25)&mm;nr=rh+(b0<<25)&mm;c6b=w6^(b0<<31)
     if not(ev(c5b,c6b,ne,nr)>>21&1):dfs(nx,c5b,c6b,ne,nr,f6,s9,fi,b01|b0)
     c5^=v5
   else:
    inc(2)
    if bf==20:inc(4)
    c60=w6^v6 if w6>>bf&1 else w6;dd=0x700000 if s9 else 0xff900000
    for b in 0,1:
     if bf==9:nr=rh+0x1900200&mm if b else rh;ne=e5r;c5=w5^0xa4000000 if b else w5;c6=c60;ns,nf2,nb=b,fi,b01
     elif bf==11:nr=rh+dd&mm if b else rh;ne=e5r;c5=w5^0x24000800 if b else w5;c6=c60;ns,nf2,nb=s9,(f6<<2)|(b<<1)|(s9^b),b01
     else:nr=rh+(b<<21)&mm;ne=e5r+(b<<21)&mm;c5=w5&~0x100000|(b<<20);c6=c60^(b<<23);ns,nf2,nb=s9,fi,b<<1
     for _ in 0,1:
      if not(ev(c5,c6,ne,nr)>>bf&1):dfs(nx,c5,c6,ne,nr,f6,ns,nf2,nb)
      c6^=v6
  elif k==0:
   inc(0);c6=w6^v6 if w6>>bf&1 else w6;c50=w5^v5 if w5>>bf&1 else w5
   for _ in 0,1:
    c5=c50
    for _ in 0,1:
     e=ev(c5,c6,e5r,rh)
     if not(e>>bf&1):
      for bx in ex:
       inc(3)
       if e>>bx&1:break
      else:dfs(nx,c5,c6,e5r,rh,f6,s9,fi,b01)
     c5^=v5
    c6^=v6
  elif k==1:
   inc(1);c5=w5^v5 if w5>>bf&1 else w5
   for _ in 0,1:
    if bf!=27 or((0x5cb5b55c5cf5b55c>>(b01<<4))>>((c5>>13&1)|((c5>>16&1)<<1)|((c5>>17&1)<<2)|(((c5>>27^c5>>10)&1)<<3))&1):
     e=ev(c5,w6,e5r,rh)
     if not(e>>bf&1):
      for bx in ex:
       inc(3)
       if e>>bx&1:break
      else:dfs(nx,c5,w6,e5r,rh,f6,s9,fi,b01)
    c5^=v5
  else:
   inc(2);c6=w6^v6 if w6>>bf&1 else w6
   for _ in 0,1:
    if not((bf==19 and((c6>>19^c6>>10)&1))or(bf==26 and((c6>>16^c6>>23^c6>>24^c6>>26)&1))):
     e=ev(w5,c6,e5r,rh)
     if not(e>>bf&1):
      for bx in ex:
       inc(3)
       if e>>bx&1:break
      else:
       if nx<0:hi[6]+=1;raw[6]+=1;f13(w5,c6,fi)
       else:dfs(nx,w5,c6,e5r,rh,f6,s9,fi,b01)
    c6^=v6
 dfs(0,W15,W16,o5,rh0,0,0,0,0);return hi,raw
def rch_dp(ea2,eb2,ea1,eb1,cr,cl,rh,dW,yt):
 c1,e1,c2,e2=ea1&eb1,~ea1&M,ea2&eb2,~ea2&M;dp=[0]*33;dp[0]=1
 for i in range(32):
  cu,nx=dp[i],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,rh>>i&1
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
  cu,vn,v=dp[i],vl[i+1],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,rh>>i&1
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
   if ds0(ac,dW)==yt:return 1,int((((c2^(e2&((cr-ac)&M)))-(c1^(e1&((cl-ac)&M))))&M)==rh)
   continue
  bR,bL,br=s>>2&1,s>>1&1,s&1;rc,lc,k2,f2,k1,f1,rb=cr>>sp&1,cl>>sp&1,c2>>sp&1,e2>>sp&1,c1>>sp&1,e1>>sp&1,rh>>sp&1
  for w in 1,0:
   tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
   if tS&1==rb:
    ns=((tR<0)<<2)|((tL<0)<<1)|(tS<0)
    if vl[sp+1]>>ns&1:st.append((sp+1,ns,ac|(w<<sp)))
 return 0,0
def rt(sb,ti):
 k=S.unpack("<4Q",H.sha256(sb+b"r42t8h8").digest());w=ts(k,ti*16)
 lo=[1]*6;acc=[0]*10;bv=0;NO=2
 bds=(6051069,15816720384,28557639936,65248692480,301989888,1207959552,38654705664,1198295875584,19559281065984)
 for oi in range(NO):
  hi,rw=run_o(mk(w,oi),lo)
  for j in range(10):acc[j]+=hi[j]
  bv+=int(any(rw[i]>b for i,b in enumerate(bds)))
 ea2,eb2,ea1,eb1,cr,cl,w0,dW=S.unpack("<8I",H.sha256(sb+b"dp32"+S.pack(">I",ti)).digest());ea2=0;ea1=(ea1&~0x1010101)|0xfefefefe
 c1,e1,c2,e2=ea1&eb1,~ea1&M,ea2&eb2,~ea2&M;rh=((c2^(e2&((cr-w0)&M)))-(c1^(e1&((cl-w0)&M))))&M;rw,rb=rch_dp(ea2,eb2,ea1,eb1,cr,cl,rh,dW,ds0(w0,dW))
 return{"outers":NO,"q_hi":round(acc[0]/NO,2),"p15_hi":round(acc[1]/NO,2),"p16_hi":round(acc[2]/NO,2),"ex1_hi":round(acc[3]/NO,2),"b20_hi":round(acc[4]/NO,2),"b21_hi":round(acc[5]/NO,2),"eq17":round(acc[6]/NO,2),"f13_p":round(acc[7]/NO,2),"f13_ex":round(acc[8]/NO,2),"f14_tot":acc[9],"bdet_viol":bv,"trips_h10":int(acc[9]>128*NO or bv>0),"rch_exact_ok":rw,"rch_miss":1-rb,"t8_8br_ok":T8OK}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
