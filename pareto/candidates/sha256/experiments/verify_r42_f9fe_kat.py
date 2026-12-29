import hashlib as H,json as J,struct as S,sys
M=4294967295;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
def _ctz(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M
L=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
def ts(k,ct,cnt=0):
 s=[*k,*ct,31]+[0]*11+[Z,0,0,0,0];gs=[];xf=X6 if cnt else int.__xor__;af=A6 if cnt else int.__and__
 for r in range(2 if cnt else 12):
  G[0]=0
  C=[xf(s[0],s[5])^s[20],xf(s[1],s[6]),xf(s[2],s[7]),s[3]^s[8],s[4]]if r==0 else[xf(xf(xf(xf(s[x],s[x+5]),s[x+10]),s[x+15]),s[x+20])for x in range(5)]
  D=[xf(C[(x+4)%5],rl(C[(x+1)%5],1))for x in range(5)];B=[0]*25
  for i in range(25):B[PI[i]]=rl(xf(s[i],D[i%5])if(r>0 or i<8)else s[i]^D[i%5],RH[i])
  for y in range(0,25,5):
   for x in range(5):s[y+x]=xf(B[y+x],af(~B[y+(x+1)%5]&Q,B[y+(x+2)%5]))
  s[0]^=RC[r];gs.append(G[0])
 return gs if cnt else s[:21]
class DG:
 def __init__(s):s.o=[];s.c={}
 def C(s,v):return("C",1 if v else 0)
 def I(s,n):return("I",n)
 def N(s,x):return s.C(1-x[1])if x[0]=="C" else(x[1]if x[0]=="N" else("N",x))
 def g(s,op,a,b):
  if a[0]=="C" and b[0]=="C":return s.C(a[1]&b[1]if op=="A" else a[1]|b[1]if op=="O" else a[1]^b[1])
  if op=="A":
   if(a[0]=="C" and not a[1])or(b[0]=="C" and not b[1]):return s.C(0)
   if a[0]=="C":return b
   if b[0]=="C":return a
  elif op=="O":
   if(a[0]=="C" and a[1])or(b[0]=="C" and b[1]):return s.C(1)
   if a[0]=="C":return b
   if b[0]=="C":return a
  else:
   if a[0]=="C":return b if not a[1]else s.N(b)
   if b[0]=="C":return a if not b[1]else s.N(a)
  k=(op,a,b)
  if k in s.c:return s.c[k]
  s.o.append((op,a,b));n=("G",len(s.o)-1);s.c[k]=n;return n
 def A(s,a,b):return s.g("A",a,b)
 def O(s,a,b):return s.g("O",a,b)
 def X(s,a,b):return s.g("X",a,b)
def j(d,a,b,c):ab=d.X(a,b);return d.X(ab,c),d.O(d.A(a,b),d.A(ab,c))
def ad(d,xs,ys,cin=None,K=True):
 c=cin;s=[]
 for i,(x,y)in enumerate(zip(xs,ys)):
  if c is None:s.append(d.X(x,y));c=d.A(x,y)if(K or i+1<len(xs))else None
  else:sm,co=j(d,x,y,c);s.append(sm);c=co if(K or i+1<len(xs))else None
 return s,c
def csak(d,xs,ys,zs):
 s=[];c=[]
 for x,y,z in zip(xs,ys,zs):sm,co=j(d,x,y,z);s.append(sm);c.append(co)
 return s,c
def ag(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in "anfgbxcyp")
def ai(k,nw,K,tf):
 d=DG();a3,Y,R,cg,mb,mx,ah,cx,e=ag(d,k);c0=d.I("0");c1=d.I("1")
 sg,_=ad(d,R,cg,c0,K);W=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(k)];nch=[d.X(ah[i],d.A(cx[i],sg[i]))for i in range(k)]
 s0l,ca0=csak(d,e,W,nch);s1l,ca1=csak(d,Y,s0l,[c0]+ca0[:-1]);w=[];cr=None
 for i in range(k):
  x,y=s1l[i],(d.C(0)if i==0 else ca1[i-1]);ci=c1 if i==1 else cr
  if ci is None:w.append(d.X(x,y)if i in nw else None);cr=d.A(x,y)if(K or i+1<k)else None
  else:sm,co=j(d,x,y,ci);w.append(sm if i in nw else None);cr=co if(K or i+1<k)else None
 if K:j(d,ca0[-1],ca1[-1],cr)
 tf(d,w);return len(d.o)
def m(wa,wv,thr):
 d=DG();a=[d.I(f"a{i}")for i in range(wa)];v=[d.I(f"v{i}")for i in range(wv)]if wv else[];c=None if wv else d.C(1);F=[]
 for i in range(wa):
  if i<wv:
   if c is None:F.append(d.X(a[i],v[i]));c=d.A(a[i],v[i])
   else:sm,co=j(d,a[i],v[i],c);F.append(sm);c=co
  else:F.append(d.X(a[i],c));c=d.A(a[i],c)if i+1<wa else None
 gt=d.C(0);eq=d.C(1)
 for i in range(wa-1,-1,-1):
  if(thr>>i)&1:eq=d.A(eq,F[i])
  else:gt=d.O(gt,d.A(eq,F[i]));eq=d.A(eq,d.N(F[i]))
 return len(d.o)
def ae(nz):
 d=DG();x=[d.I(f"x{i}")for i in range(32)];y=[d.I(f"y{i}")if(nz>>i)&1 else None for i in range(32)];c=None
 for i in range(32):
  if y[i]is None:
   if c is not None:d.X(x[i],c);c=d.A(x[i],c)if i<31 else None
  elif c is None:d.X(x[i],y[i]);c=d.A(x[i],y[i])if i<31 else None
  elif i==31:d.X(d.X(x[i],y[i]),c)
  else:_,c=j(d,x[i],y[i],c)
 return len(d.o)
def aa():
 d=DG();n=[0]
 def w():n[0]+=1;return d.I(n[0])
 l=[w()for _ in range(4)];d.A(d.X(l[3],l[2]),d.N(d.O(d.O(l[0],l[1]),l[2])))
 for _ in range(6):b,x,u=w(),w(),w();d.X(b,d.A(d.N(x),d.X(u,b)))
 for _ in range(6):d.O(d.A(w(),w()),d.A(w(),w()))
 a,b,c=w(),w(),w();j(d,a,b,c);d.O(d.O(d.O(d.A(w(),w()),d.A(w(),w())),w()),d.X(w(),w()))
 d.O(d.A(d.A(w(),w()),d.X(d.X(w(),w()),w())),d.A(w(),d.X(w(),w())))
 x=[d.X(w(),w())for _ in range(6)];nL,nR,aL,aR,r9,l9,eR,eL=[w()for _ in range(8)]
 c0,c1=d.A(nL,x[0]),d.A(nR,x[1]);d.X(c0,nL);d.X(c1,nR);d.X(d.X(x[4],c0),nL);d.X(d.X(x[5],c1),nR)
 d.X(d.A(aL,x[2]),aL);d.X(d.A(aR,x[3]),aR);d.X(r9,x[3]);d.X(l9,x[2])
 for p,q in((r9,x[3]),(l9,x[2]),(eR,x[1]),(eL,x[0])):d.A(p,q);d.A(p,d.N(q))
 ct=[d.X(w(),w())for _ in range(5)]
 for _ in 0,1:
  d.X(d.X(d.X(w(),w()),w()),w());u,v=d.X(w(),ct[0]),d.X(w(),ct[1])
  y,z=d.X(d.X(u,ct[2]),w()),d.X(d.X(v,ct[3]),w())
  mR,mL=d.X(w(),d.A(w(),d.X(z,w()))),d.X(w(),d.A(w(),d.X(y,w())))
  kR,kL=d.X(w(),d.A(d.N(w()),v)),d.X(w(),d.A(d.N(w()),u))
  d.X(ct[4],d.X(d.X(d.X(mR,kL),d.N(mL)),d.N(kR)))
 return len(d.o)
def ac(y):
 cur=y;acc=0;pm=1070101>>1
 for _ in range(31):
  if pm&1:acc^=cur
  pm>>=1;cur=L(cur)
 return acc^cur
def P(ak,w4,w2,cvi):
 w=[0]*16;w[14]=ak;w[13]=-L(w[14])&M;w[12]=-L(w[13])&M;w[4]=w4;w[3]=-(w[12]+L(w[4]))&M;w[2]=w2
 w[11]=-(L(w[3])+w[2])&M;w[10]=-L(w[11])&M;w[1]=-(w[10]+L(w[2]))&M;w[9]=-L(w[10])&M;w[8]=-L(w[9])&M
 w[0]=-(s1(w[14])+w[9]+L(w[1]))&M;w[7]=-L(w[8])&M;w[5]=ac(-(w[13]+w[4])&M);w[6]=ac(-(w[14]+w[5])&M)
 wb=-(L(w[7])+w[6])&M;w[15]=(wb+cvi)&M;V=list(w)
 for i in range(16,32):V.append((s1(V[i-2])+V[i-7]+L(V[i-15])+V[i-16])&M)
 return int(V[16]==0 and V[18]==0 and V[20]==0 and V[22]==cvi and V[29]==(s1(V[27])+cvi)&M and V[31]==(s1(V[29])+V[24]+w[15])&M)
def E():
 d=DG();a3,Y,R,cg,mb,mx,ah,cx,e=ag(d,5)
 sg_lo,sc4=ad(d,R[:4],cg[:4],None,True);sg4=d.X(d.X(R[4],cg[4]),sc4)
 W=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(5)];K=[d.X(ah[i],d.A(cx[i],sg_lo[i]if i<4 else sg4))for i in range(5)]
 p0,k0=j(d,e[0],Y[0],W[0]);q0=d.A(p0,K[0])
 p1,k1=j(d,e[1],Y[1],W[1]);r1,aj=j(d,p1,K[1],k0);u1=d.A(r1,q0)
 p2,k2=j(d,e[2],Y[2],W[2]);r2,t2c=j(d,p2,K[2],k1);v2=d.O(d.A(r2,aj),d.A(u1,d.X(r2,aj)))
 p3,k3=j(d,e[3],Y[3],W[3]);r3,t3c=j(d,p3,K[3],k2);c3b=d.O(d.A(r3,t2c),d.A(v2,d.X(r3,t2c)))
 o0,_=j(d,k3,t3c,c3b);d.N(d.X(d.X(d.X(e[4],Y[4]),d.X(W[4],K[4])),o0));gs0=len(d.o)
 d=DG();a3,Y,R,cg,mb,mx,ah,cx,e=ag(d,4);sc4,co0,co1,m4,n4,t4,tp4=[d.I(x)for x in("sc","c0","c1","m4","n4","t4","tp")]
 k0=d.O(d.A(R[0],cg[0]),d.A(t4,sc4));sg_hi,_=ad(d,R[1:],cg[1:],k0,True)
 W=[m4]+[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(1,4)];K=[n4]+[d.X(ah[i],d.A(cx[i],sg_hi[i-1]))for i in range(1,4)]
 q0=d.O(d.A(e[0],Y[0]),d.A(W[0],tp4));t0=d.O(K[0],co0)
 p1,q1=j(d,e[1],Y[1],W[1]);r1,aj=j(d,p1,K[1],co1);_,u1=j(d,r1,q0,t0)
 p2,q2=j(d,e[2],Y[2],W[2]);r2,t2c=j(d,p2,K[2],q1);u2=d.O(d.A(r2,aj),d.A(u1,d.X(r2,aj)))
 p3,q3=j(d,e[3],Y[3],W[3]);r3,t3c=j(d,p3,K[3],q2);w7,u3=j(d,r3,t2c,u2);j(d,q3,t3c,u3);d.N(w7);gs1=len(d.o)
 def t2(d,w):
  w5,v,q,b1,f11=d.I("5"),w[0],w[1],d.I("b1"),d.I("f11")
  d.A(d.A(d.N(d.X(d.X(w5,w[3]),f11)),d.O(v,q)),d.A(d.O(d.N(w5),v),d.O(d.N(v),d.N(d.X(d.X(w5,q),b1)))))
 gs2=ai(4,(0,1,3),True,t2)
 gs3=ai(3,(1,2),True,lambda d,w:d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(d.X(w[1],d.I("q")),d.I("b0")),d.I("f6")))))
 gs4a=ai(6,(0,3,4,5),True,lambda d,w:d.A(d.A(d.N(w[3]),d.N(w[4])),d.A(d.N(w[5]),d.N(d.A(d.I("5"),d.N(w[0]))))))
 gs4b=ai(4,(1,2,3),True,lambda d,w:d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.X(d.I("2"),w[2]),d.I("f6")))))
 def t4c(d,w):
  w5,w10,w15,b1,f6,f11,f9=[d.I(x)for x in("5","0","f","b1","f6","f11","f9")]
  b=d.O(d.O(d.O(w[5],d.N(d.X(d.X(w5,w[1]),f9))),d.O(d.X(d.X(w10,d.N(w[0])),f6),d.N(d.X(d.X(w10,w[4]),d.X(f9,f6))))),d.O(d.N(d.X(d.X(d.X(w[2],w[4]),w[6]),d.X(f11,f6))),d.A(d.N(w15),d.N(d.X(w[6],b1)))));d.N(b)
 gs4c=ai(7,(0,1,2,4,5,6),False,t4c)
 def _cv(n):
  f=h=0
  while n>=3:k=n//3;r=n%3;f+=k;n=k+r
  return f,h+1
 nf,nh=64+32+31+16+8+4+2,63+31+1+1
 for n in(64,64,32,16,8,4):a,b=_cv(n);nf+=a;nh+=b
 gd255=5*nf+2*nh+2
 caps=(m(43,8,2198545086783),m(42,8,1101341929071),m(39,8,209188272151),m(38,0,70369342340),m(37,0,8482773388),m(34,0,1400439558))
 ks=sum(2*(31-_ctz(K42[r]))+1 for r in range(19,42))
 T=int(ae(255)==84 and ae(8380416)==64 and ae(4265590815)==118 and all((((c&127)<<25)|(c<<14)|((c>>3)&30)|(((c>>7)^(c>>3))&1))==L(c)and((c<<15)^(c<<13))==s1(c)for c in range(256)))
 gr=26*64+26*64+8*61+1+21*54+6+ks;U=aa()
 wf0=(1734247044,3304920779,3958225326,4266558083)
 f7=int(all(((L((w+d)&M)-L(w))&M)==8912640 for w,d in((171873498,67108864),(233766553,4227858432)))and all(((2160870016-((bi>>1)<<21)-((bi&1)<<25)+8912640+2125184640+((bi>>1)<<21)+((bi&1)<<25))&M)==0 and((523767650+L((wf0[bi]+2125184640+((bi>>1)<<21)+((bi&1)<<25))&M)-L(wf0[bi]))&M)==0 for bi in range(4)))
 return(gs0,gs1,gs2,gs3,gs4a,gs4b,gs4c),gd255,caps,gr,ks,f7,T,U
def badd(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 gs,gd,cp,gr,ks,f7,T,U=E();trs=J.loads(sys.stdin.read()).get("trials",[]);F=[]
 for t in trs:
  ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
  ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
  ak,w4,w2,cv=S.unpack("<4I",H.sha256(sb+S.pack("<I",ti)).digest()[:16]);mo=P(ak,w4,w2,cv)&P(ak,w4,w2,M)&P(ak,w4,w2,0)
  bad=int(not ro)+int(gts!=74624)+int(gs!=(93,83,106,77,148,100,181))+int(gd!=1431)+int(cp!=(168,191,174,152,141,138))+int(badd(11)!=21 or badd(7)!=13)+int(gr>6370)+int(ks!=1413)+int(U!=137)+int(not f7)+int(not mo)+int(not T)
  obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs[0],"g_s1":gs[1],"g_s2":gs[2],"g_s3":gs[3],"g_s4a":gs[4],"g_s4b":gs[5],"g_s4c":gs[6],"g_dadda255":gd,"g_r15_41_mb":gr,"g_p18_max":U,"modeb_ok":mo,"f7_s7f_ok":f7,"turboshake128_rfc_ok":ro,"cv_u8_ok":T}
  F.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":F},separators=(",",":"))+"\n")
if __name__=="__main__":main()
