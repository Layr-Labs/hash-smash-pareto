import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63
W15_B,W14_B,W13_B=0x956a1434,0x435c9680,0x8f387479
D16,D15,D14,D13,D12,D5=0xeeffe000,0x09fe0000,0x7eabbe80,0x20c810a2,0xffdfd000,0x81544180
PW=(1145,1144,1661,1660,1273,1272,1789,1788);WG=(128,0x20801,0x440000,0x840801,0x40800204);G5={1:0,2:1,4:2,8:3,16:4}
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
V15={0:0x200015,1:2,3:8,5:32,6:0x811040,7:128,8:0x20100100,9:512,10:0x80084400,11:2048,13:0x10002000,18:1<<18,22:1<<22,24:5<<24,30:1<<30}
V14={0:1,1:2,2:4,3:8,6:64,10:0x2a000400,12:0x801000,13:8192,16:65536,17:1<<17,21:1<<21,27:0x88000000,28:1<<28}
r6=lambda x,n:(x<<n|x>>64-n)&Q if n else x;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
CH=lambda e,f,g:e&f^(~e&M)&g;MJ=lambda a,b,c:a&(b|c)|b&c
def bch(bs,be,s4,s5,nx):
 ab=sorted((s4|s5)&set(range(bs,be)));o=[]
 for i,bf in enumerate(ab):
  bt=ab[i+1]if i+1<len(ab)else be;h4,h5=bf in s4,bf in s5
  o.append((bf,0 if h4 and h5 else 1 if h4 else 2,V14.get(bf,0)if h4 else 0,V15.get(bf,0)if h5 else 0,tuple(range(bf+1,bt)),i+1 if i+1<len(ab)else nx))
 return o
def btr():
 s5=set(V15);tf={16,17,21,27,28};tc={17,21,28};N=[]
 def ad(c,nx):
  off=len(N)
  for x in c:N.append((x[0],x[1],x[2],x[3],x[4],off+x[5]if isinstance(x[5],int)and x[5]>=0 else x[5]))
  return off
 nT=bch(0,5,{0,1,2,3},s5,"SP5");nA=bch(6,32,{6,10,12}|tf,s5,-1);nS=bch(6,8,{6},s5,"SP8")
 nB=bch(9,15,{10,12,13},s5,"B15");nB0=bch(16,32,tf,s5,-1);nB1=bch(17,32,tc,s5,-1)
 nD=bch(9,15,{10,12},s5,"D15");nD0=bch(16,32,tf,s5,-1);nD1=bch(17,32,tc,s5,-1)
 ad(nT,0);i5=len(N);N.append((5,3,0x4002920,32,(),("S","A")));iA=ad(nA,-1);iS=ad(nS,0)
 i8=len(N);N.append((8,3,0x300,V15[8],(),("B","D")));iB=ad(nB,0);iB15=len(N);N.append((15,4,0x88018000,0,(16,),("B0","B1")))
 iB0=ad(nB0,-1);iB1=ad(nB1,-1);iD=ad(nD,0);iD15=len(N);N.append((15,4,0x88018000,0,(16,),("D0","D1")));iD0=ad(nD0,-1);iD1=ad(nD1,-1)
 mp={"SP5":i5,"SP8":i8,"B15":iB15,"D15":iD15,"S":iS,"A":iA,"B":iB,"D":iD,"B0":iB0,"B1":iB1,"D0":iD0,"D1":iD1}
 return[(bf,k,v4,v5,ex,(mp[nx[0]],mp[nx[1]])if isinstance(nx,tuple)else mp.get(nx,nx))for bf,k,v4,v5,ex,nx in N]
TR=btr()
def ts(k,c):
 A=[*k,c&Q,0,0,0,31]+[0]*11+[Z,0,0,0,0]
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];D=[C[(x+4)%5]^r6(C[(x+1)%5],1)for x in range(5)];Y=[0]*25
  for j in range(25):Y[PI[j]]=r6(A[j]^D[j%5],RH[j])
  for y in range(0,25,5):
   for x in range(5):A[y+x]=Y[y+x]^(~Y[y+(x+1)%5]&Q)&Y[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
def sc(raw,fm,fv):
 o,p,fr=fv,0,~fm&M
 for b in range(32):
  if fr>>b&1:o|=(raw>>p&1)<<b;p+=1
 return o
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
U9=lambda w:[(sc(gb(w,s*148,12),0xfabd16d5,0xf21c12c4),sc(gb(w,s*148+12,26),0x22140240,0),sc(gb(w,s*148+38,19),0x50a93694,0),sc(gb(w,s*148+57,29),0x20040200,0),sc(gb(w,s*148+86,30),0x40000200,0x40000200),gb(w,s*148+116,32))for s in range(9)]
KW=((K[17]+0x9f925b84&M,K[17]+0x9f925b84+B&M),(K[16]+0xfd0c39ad&M,K[16]+0xfd0c39ad+D16&M))
def mk(u):
 a6,db,g,h,e4,a4=u
 A=[[a6,db|0x2000040,a4],[a6,db|0x20140200,a4^B]];E=[[g|0x40001084|512,h|0x20040200,e4+0x7ffffe00&M],[g|0x40083084,h,e4]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(0xab3f6ec0 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
   if r<6:a.append((0x2a375b9e if r==0 else e[r-1])-tr&M)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[15]-D15*k&M for k in(0,1)]
 T9=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C9=[T[k][4]-S1(E[k][4])-K[13]&M for k in(0,1)]
 E10=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[14]-D14*k&M for k in(0,1)]
 bA6=[S0(A[k][7])+(A[k][7]&A[k][8])-A[k][6]&M for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E10[0],E10[1],~E[0][3]&M,~E[1][3]&M,bA6[0],bA6[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],D5+D13-C9[1]+C9[0]+T9[1]-T9[0]&M,T[0][5],T[1][5],T9[0],T9[1],C9[0],C9[1],T[0][6],T[1][6]
def ev(o,w4,w5):
 e1L,e1R,a7L,a7R=[o[i]-w5&M for i in range(4)];e0L,e0R=o[4]-(o[6]&e1L)-w4&M,o[5]-(o[7]&e1R)-w4&M
 a6L,a6R=e0L+o[8]+(o[10]&a7L)&M,e0R+o[9]+(o[11]&a7R)&M
 return MJ(o[13],a7R,a6R)-MJ(o[12],a7L,a6L)+CH(o[14],e1L,e0L)-CH(o[15],e1R,e0R)-o[16]&M,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R
def f13_l(o,w4,w5):
 _,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R=ev(o,w4,w5)
 T9L,T9R=o[19]-MJ(o[12],a7L,a6L)&M,o[20]-MJ(o[13],a7R,a6R)&M;C9L,C9R=o[21]-CH(o[14],e1L,e0L)&M,o[22]-CH(o[15],e1R,e0R)&M
 r13=o[13]-o[12]-S0(a7R)+S0(a7L)-o[18]+o[17]+S1(e1R)-S1(e1L)+D12&M;ca1,ca2,ce1,ce2=C9R-T9R-D13&M,C9L-T9L&M,C9R-D13&M,C9L
 mb,mx,lb,lx,rb,re,cb,ce=a7R&a6R,a7R^a6R,a7L&a6L,a7L^a6L,e1R&e0R,~e1R&M,e1L&e0L,~e1L&M
 f=lambda w:(mb^(mx&(ca1-w&M)))+(cb^(ce&(ce2-w&M)))-(lb^(lx&(ca2-w&M)))-(rb^(re&(ce1-w&M)))-r13
 l11=int(any((f(w0)&2047)==0 for w0 in PW));f13=0
 if l11:
  w=W13_B
  for g in range(32):
   if g:w^=WG[G5[g&-g]]
   if(f(w)&M)==0:f13=1;break
 return l11,f13
def run_o(o):
 st=[0]*8
 def go(c4,c5,ex,nx):
  e=ev(o,c4,c5)[0]
  for b in ex:
   st[3]+=1
   if e>>b&1:return
  if nx<0:st[4]+=1;l11,f13=f13_l(o,c4,c5);st[5]+=l11;st[6]+=f13;st[7]+=f13
  else:dfs(nx,c4,c5)
 def dfs(ni,w4,w5):
  bf,k,v4,v5,ex,nx=TR[ni]
  if k==0:
   st[0]+=1
   for b1 in 0,1:
    c5=w5^(v5*b1)
    for b0 in 0,1:
     c4=w4^(v4*b0)
     if(ev(o,c4,c5)[0]>>bf&1)==0:go(c4,c5,ex,nx)
  elif k==1:
   st[1]+=1
   for b0 in 0,1:
    c4=w4^(v4*b0)
    if(ev(o,c4,w5)[0]>>bf&1)==0:go(c4,w5,ex,nx)
  elif k==2:
   st[2]+=1
   for b1 in 0,1:
    c5=w5^(v5*b1)
    if(ev(o,w4,c5)[0]>>bf&1)==0:go(w4,c5,ex,nx)
  elif k==3:
   st[0]+=1;n0,n1=nx
   for b1 in 0,1:
    c5=w5^(v5*b1)
    if(ev(o,w4,c5)[0]>>bf&1)==0:go(w4,c5,(),n0)
    if(ev(o,w4^v4,c5)[0]>>bf&1)==0:go(w4^v4,c5,(),n1)
  else:
   st[1]+=1;n0,n1=nx
   if((w4>>10^w4>>12)&1)==0 and(ev(o,w4^v4,w5)[0]>>bf&1)==0:go(w4^v4,w5,ex,n1)
   if(ev(o,w4,w5)[0]>>bf&1)==0:go(w4,w5,(),n0)
 dfs(0,W14_B,W15_B);return st
def rt(sb,ti):
 key=S.unpack("<4Q",H.sha256(sb+b"r41-v12-h8-h10-regen"+S.pack(">Q",ti)).digest())
 np8,ncb=(2,16)if ti==0 else(1,2);sq=sp4=sp5=sex=seq=sl11=sf13=seq11=bd=cf13=ceq11=cr10=ctr=0
 for _ in range(np8):
  w=ts(key,ctr);ctr+=1;bq=bp4=bp5=bex=beq=bl11=bf13=0
  for u in U9(w):q,p4,p5,ex,eq_,l11,f13,e11=run_o(mk(u));bq+=q;bp4+=p4;bp5+=p5;bex+=ex;beq+=eq_;bl11+=l11;bf13+=f13;seq11+=e11
  sq+=bq;sp4+=bp4;sp5+=bp5;sex+=bex;seq+=beq;sl11+=bl11;sf13+=bf13;bd+=(bq>1256013 or bp4>3967540512 or bp5>3940587264 or bex>12239808768 or beq>5284823040)
 n8=np8*9
 for _ in range(ncb):
  w=ts(key,ctr);ctr+=1
  for si,u in enumerate(U9(w)):
   o=mk(u);_,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R=ev(o,W14_B,W15_B)
   T9L,T9R=o[19]-MJ(o[12],a7L,a6L)&M,o[20]-MJ(o[13],a7R,a6R)&M;C9L,C9R=o[21]-CH(o[14],e1L,e0L)&M,o[22]-CH(o[15],e1R,e0R)&M
   r13=o[13]-o[12]-S0(a7R)+S0(a7L)-o[18]+o[17]+S1(e1R)-S1(e1L)+D12&M;e9L,e9R=C9L-W13_B&M,C9R-W13_B-D13&M;a5L,a5R=e9L-T9L&M,e9R-T9R&M
   cf13+=(MJ(a7R,a6R,a5R)-MJ(a7L,a6L,a5L)+CH(e1L,e0L,e9L)-CH(e1R,e0R,e9R)-r13&15)==0
   w12=gb(w,(si*148+64)%1300,32);e8L=o[17]-S1(e1L)-CH(e1L,e0L,e9L)-K[12]-w12&M;e8R=o[18]-S1(e1R)-CH(e1R,e0R,e9R)-K[12]-(w12+D12&M)&M
   a4L,a4R=e8L-(o[12]-S0(a7L)-MJ(a7L,a6L,a5L))&M,e8R-(o[13]-S0(a7R)-MJ(a7R,a6R,a5R))&M;ceq11+=((a4L-a4R)&15)==0
   w11=gb(w,(si*148+96)%1300,32);e7L=o[23]-S1(e0L)-CH(e0L,e9L,e8L)-K[11]-w11&M;e7R=o[24]-S1(e0R)-CH(e0R,e9R,e8R)-K[11]-w11&M
   a3L,a3R=e7L-(a7L-S0(a6L)-MJ(a6L,a5L,a4L))&M,e7R-(a7R-S0(a6R)-MJ(a6R,a5R,a4R))&M;cr10+=(((a3L-a3R)|(e7L-e7R))&3)==0
 return{"n_outers":n8,"mean_q":round(sq/n8,3),"mean_p14":round(sp4/n8,3),"mean_p15":round(sp5/n8,3),"mean_ex1":round(sex/n8,3),"eq14_full":seq,"f13_lo11_full":sl11,"f13_full":sf13,"eq11_r10_full":seq11,"bdet_viol":bd,"trips_h10":int(sf13>128),"cond_f13_lo4":cf13,"cond_eq11_lo4":ceq11,"cond_r10_s3_lo2":cr10}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
