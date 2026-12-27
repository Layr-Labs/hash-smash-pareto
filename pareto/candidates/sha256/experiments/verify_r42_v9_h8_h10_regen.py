import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63;W6,W5,W4=0x956a1434,0x435c9680,0x8f387479
D7,D6,D5,D4,D3,D0=0xeeffe000,0x09fe0000,0x7eabbe80,0x20c810a2,0xffdfd000,0x81544080
PW=(1145,1144,1661,1660,1273,1272,1789,1788);WG=(128,0x20801,0x440000,0x840801,0x40800204);G5={1:0,2:1,4:2,8:3,16:4}
K=[int(p**(1/3)%1*2**32)for p in range(2,70)if all(p%d for d in range(2,int(p**.5)+1))]
V=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,1<<17,1<<18,1<<21,1<<22,5<<24,0x88000000,1<<28,1<<30)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32);ST=[];i=0
while i<28:q=0x22125>>i&1;ST.append((i,q));i+=1+q
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
r6=lambda x,n:(x<<n|x>>64-n)&Q if n else x;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3
CH=lambda e,f,g:e&f^(~e&M)&g;MJ=lambda a,b,c:a&(b|c)|b&c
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
KW=((K[18]+0x9f925b84&M,K[18]+0x9f925b84+B&M),(K[17]+0xfd0c39ad&M,K[17]+0xfd0c39ad+D7&M))
def mk(u):
 a7,db,g,h,e5,a5=u
 A=[[a7,db|0x2000040,a5],[a7,db|0x20140200,a5^B]];E=[[g|0x40001084|512,h|0x20040200,e5+0x7ffffe00&M],[g|0x40083084,h,e5]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(0xab3f6ec0 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
   if r<6:a.append((0x2a375b9e if r==0 else e[r-1])-tr&M)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[16]-D6*k&M for k in(0,1)]
 T0=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C0=[T[k][4]-S1(E[k][4])-K[14]&M for k in(0,1)]
 E1=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[15]-D5*k&M for k in(0,1)]
 T1=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E1[0],E1[1],~E[0][3]&M,~E[1][3]&M,T1[0],T1[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],D0-C0[1]+C0[0]+D4+T0[1]-T0[0]&M,T[0][5],T[1][5],T0[0],T0[1],C0[0],C0[1],T[0][6],T[1][6]
def ev(o,w5,w6):
 xL,xR,yL,yR=[o[i]-w6&M for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M,o[5]-(o[7]&xR)&M,o[8]-(o[10]&yL)&M,o[9]-(o[11]&yR)&M
 return MJ(o[13],yR,bR-tR-w5&M)-MJ(o[12],yL,bL-tL-w5&M)+CH(o[14],xL,bL-w5&M)-CH(o[15],xR,bR-w5&M)-o[16]&M,xL,xR,yL,yR,bL,bR,tL,tR
def f14_l(o,w5,w6):
 _,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,w5,w6);e1L,e1R,a7L,a7R=bL-w5&M,bR-w5&M,bL-tL-w5&M,bR-tR-w5&M
 T0L,T0R=o[19]-MJ(o[12],yL,a7L)&M,o[20]-MJ(o[13],yR,a7R)&M;C0L,C0R=o[21]-CH(o[14],xL,e1L)&M,o[22]-CH(o[15],xR,e1R)&M
 r14=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D3&M;ca1,ca2,ce1,ce2=C0R-T0R-D4&M,C0L-T0L&M,C0R-D4&M,C0L
 mb,mx,lb,lx,rb,re,cb,ce=yR&a7R,yR^a7R,yL&a7L,yL^a7L,xR&e1R,~xR&M,xL&e1L,~xL&M
 f=lambda w:(mb^(mx&(ca1-w&M)))+(cb^(ce&(ce2-w&M)))-(lb^(lx&(ca2-w&M)))-(rb^(re&(ce1-w&M)))-r14
 l11=int(any((f(w0)&2047)==0 for w0 in PW));f14=0
 if l11:
  w=W4
  for g in range(32):
   if g:w^=WG[G5[g&-g]]
   if(f(w)&M)==0:f14=1;break
 return l11,f14
def run_o(o):
 st=[0]*8
 def dfs(si,w5,w6):
  lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq];i6=0x96ED9E6A>>lv&1;st[0 if iq else 2 if i6 else 1]+=1
  for c5,c6 in([(w5^V[lv]*b0,w6^V[lv+1]*b1)for b1 in(0,1)for b0 in(0,1)]if iq else[(w5^V[lv]*b*(1-i6),w6^V[lv]*b*i6)for b in(0,1)]):
   e=ev(o,c5,c6)[0]
   if e>>bf&1:continue
   ok=1
   for b in range(bf+1,bt):
    st[3]+=1
    if e>>b&1:ok=0;break
   if ok:
    if si==21:st[4]+=1;l11,f14=f14_l(o,c5,c6);st[5]+=l11;st[6]+=f14;st[7]+=f14
    else:dfs(si+1,c5,c6)
 dfs(0,W5,W6);return st
def rc12(w):
 ea,eb,la,lb,cr,cl,ws=[w[j]&4095 for j in(0,1,2,3,4,5,7)];dw=w[6];c1,e1,c2,e2=la&lb,~la&4095,ea&eb,~ea&4095
 f=lambda x:(c2^(e2&(cr-x&4095)))-(c1^(e1&(cl-x&4095)))&4095;g=lambda x:s0(x+dw&M)-s0(x)&4095;rh,yt=f(ws),g(ws)
 return int(any(f(x)==rh and g(x)==yt for x in range(4096)))
def rt(sb,ti):
 key=S.unpack("<4Q",H.sha256(sb+b"r42-v9-h8-h10-live-regen"+S.pack(">Q",ti)).digest())
 np8,ncb,nr=(3,16,4)if ti==0 else(1,3,1);sq=sp5=sp6=sex=seq=sl11=sf14=seq12=bd=cf14=ceq12=cr11=rok=ctr=0
 for _ in range(np8):
  w=ts(key,ctr);ctr+=1;bq=bp5=bp6=bex=beq=bl11=bf14=0
  for u in U9(w):q,p5,p6,ex,eq,l11,f14,e12=run_o(mk(u));bq+=q;bp5+=p5;bp6+=p6;bex+=ex;beq+=eq;bl11+=l11;bf14+=f14;seq12+=e12
  sq+=bq;sp5+=bp5;sp6+=bp6;sex+=bex;seq+=beq;sl11+=bl11;sf14+=bf14;bd+=(bq>1256013 or bp5>958464144 or bp6>1453686912 or bex>4463789184 or beq>2415919104)
 n8=np8*9
 for _ in range(ncb):
  w=ts(key,ctr);ctr+=1
  for si,u in enumerate(U9(w)):
   o=mk(u);_,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,W5,W6);e1L,e1R,a7L,a7R=bL-W5&M,bR-W5&M,bL-tL-W5&M,bR-tR-W5&M
   T0L,T0R=o[19]-MJ(o[12],yL,a7L)&M,o[20]-MJ(o[13],yR,a7R)&M;C0L,C0R=o[21]-CH(o[14],xL,e1L)&M,o[22]-CH(o[15],xR,e1R)&M
   r14=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D3&M;e0L,e0R=C0L-W4&M,C0R-W4-D4&M;a6L,a6R=e0L-T0L&M,e0R-T0R&M
   cf14+=(MJ(yR,a7R,a6R)-MJ(yL,a7L,a6L)+CH(xL,e1L,e0L)-CH(xR,e1R,e0R)-r14&15)==0
   w13=gb(w,(si*148+64)%1300,32);e9L=o[17]-S1(xL)-CH(xL,e1L,e0L)-K[13]-w13&M;e9R=o[18]-S1(xR)-CH(xR,e1R,e0R)-K[13]-(w13+D3&M)&M
   ceq12+=((e9L-(o[12]-S0(yL)-MJ(yL,a7L,a6L)))-(e9R-(o[13]-S0(yR)-MJ(yR,a7R,a6R)))&15)==0
   w12=gb(w,(si*148+96)%1300,32);e8L=o[23]-S1(e1L)-CH(e1L,e0L,e9L)-K[12]-w12&M;e8R=o[24]-S1(e1R)-CH(e1R,e0R,e9R)-K[12]-w12&M
   cr11+=((((e8L-(yL-S0(a7L)-MJ(a7L,a6L,e9L-(o[12]-S0(yL)-MJ(yL,a7L,a6L))&M)))-(e8R-(yR-S0(a7R)-MJ(a7R,a6R,e9R-(o[13]-S0(yR)-MJ(yR,a7R,a6R))&M))))|(e8L-e8R))&3)==0
 for _ in range(nr):w=ts(key,ctr);ctr+=1;rok+=rc12([w[j]&M for j in range(8)])
 return{"n_outers":n8,"mean_q":round(sq/n8,3),"mean_p15":round(sp5/n8,3),"mean_p16":round(sp6/n8,3),"mean_ex1":round(sex/n8,3),"eq15_full":seq,"f14_lo11_full":sl11,"f14_full":sf14,"eq12_r11_s3_full":seq12,"bdet_viol":bd,"trips_h10":int(sf14>128),"cond_f14_lo4":cf14,"cond_eq12_lo4":ceq12,"cond_r11_s3_lo2":cr11,"rch_exact_ok":rok,"rch_miss":nr-rok}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
