import hashlib as H,json as J,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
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
s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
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
def fa(d,a,b,c):ab=d.X(a,b);return d.X(ab,c),d.O(d.A(a,b),d.A(ab,c))
def addk(d,xs,ys,cin=None,nc=True):
 c=cin;s=[]
 for i,(x,y)in enumerate(zip(xs,ys)):
  if c is None:s.append(d.X(x,y));c=d.A(x,y)if(nc or i+1<len(xs))else None
  else:sm,co=fa(d,x,y,c);s.append(sm);c=co if(nc or i+1<len(xs))else None
 return s,c
def csak(d,xs,ys,zs):
 s=[];c=[]
 for x,y,z in zip(xs,ys,zs):sm,co=fa(d,x,y,z);s.append(sm);c.append(co)
 return s,c
def inp9(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in "anfgbxcyp")
def stg(k,nw,nc,tf):
 d=DG();a3,nb,a42,cg,mb,mx,ncb,cx,c6p=inp9(d,k);c0=d.I("0");c1=d.I("1")
 sg,_=addk(d,a42,cg,c0,nc);mj=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(k)];nch=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(k)]
 s0l,ca0=csak(d,c6p,mj,nch);s1l,ca1=csak(d,nb,s0l,[c0]+ca0[:-1]);w=[];cr=None
 for i in range(k):
  x,y=s1l[i],(d.C(0)if i==0 else ca1[i-1]);ci=c1 if i==1 else cr
  if ci is None:w.append(d.X(x,y)if i in nw else None);cr=d.A(x,y)if(nc or i+1<k)else None
  else:sm,co=fa(d,x,y,ci);w.append(sm if i in nw else None);cr=co if(nc or i+1<k)else None
 if nc:fa(d,ca0[-1],ca1[-1],cr)
 tf(d,w);return len(d.o)
def acmp(wa,wv,thr):
 d=DG();a=[d.I(f"a{i}")for i in range(wa)];v=[d.I(f"v{i}")for i in range(wv)]if wv else[];c=None if wv else d.C(1);out=[]
 for i in range(wa):
  if i<wv:
   if c is None:out.append(d.X(a[i],v[i]));c=d.A(a[i],v[i])
   else:sm,co=fa(d,a[i],v[i],c);out.append(sm);c=co
  else:out.append(d.X(a[i],c));c=d.A(a[i],c)if i+1<wa else None
 gt=d.C(0);eq=d.C(1)
 for i in range(wa-1,-1,-1):
  if(thr>>i)&1:eq=d.A(eq,out[i])
  else:gt=d.O(gt,d.A(eq,out[i]));eq=d.A(eq,d.N(out[i]))
 return len(d.o)
def addm(nz):
 d=DG();x=[d.I(f"x{i}")for i in range(32)];y=[d.I(f"y{i}")if(nz>>i)&1 else None for i in range(32)];c=None
 for i in range(32):
  if y[i]is None:
   if c is not None:d.X(x[i],c);c=d.A(x[i],c)if i<31 else None
  elif c is None:d.X(x[i],y[i]);c=d.A(x[i],y[i])if i<31 else None
  elif i==31:d.X(d.X(x[i],y[i]),c)
  else:_,c=fa(d,x[i],y[i],c)
 return len(d.o)
def p18_dag():
 d=DG();n=[0]
 def w():n[0]+=1;return d.I(n[0])
 l=[w()for _ in range(4)];d.A(d.X(l[3],l[2]),d.N(d.O(d.O(l[0],l[1]),l[2])))
 for _ in range(6):b,x,u=w(),w(),w();d.X(b,d.A(d.N(x),d.X(u,b)))
 for _ in range(6):d.O(d.A(w(),w()),d.A(w(),w()))
 a,b,c=w(),w(),w();fa(d,a,b,c);d.O(d.O(d.O(d.A(w(),w()),d.A(w(),w())),w()),d.X(w(),w()))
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
def s0inv(y):
 cur=y;acc=0;pm=0x105415>>1
 for _ in range(31):
  if pm&1:acc^=cur
  pm>>=1;cur=s0(cur)
 return acc^cur
def mb_ok(w14,w4,w2,cvi):
 w=[0]*16;w[14]=w14;w[13]=-s0(w[14])&M;w[12]=-s0(w[13])&M;w[4]=w4;w[3]=-(w[12]+s0(w[4]))&M;w[2]=w2
 w[11]=-(s0(w[3])+w[2])&M;w[10]=-s0(w[11])&M;w[1]=-(w[10]+s0(w[2]))&M;w[9]=-s0(w[10])&M;w[8]=-s0(w[9])&M
 w[0]=-(s1(w[14])+w[9]+s0(w[1]))&M;w[7]=-s0(w[8])&M;w[5]=s0inv(-(w[13]+w[4])&M);w[6]=s0inv(-(w[14]+w[5])&M)
 wb=-(s0(w[7])+w[6])&M;w[15]=(wb+cvi)&M;ws=list(w)
 for i in range(16,32):ws.append((s1(ws[i-2])+ws[i-7]+s0(ws[i-15])+ws[i-16])&M)
 return int(ws[16]==0 and ws[18]==0 and ws[20]==0 and ws[22]==cvi and ws[29]==(s1(ws[27])+cvi)&M and ws[31]==(s1(ws[29])+ws[24]+w[15])&M)
def static_kats():
 d=DG();a3,nb,a42,cg,mb,mx,ncb,cx,c6p=inp9(d,5)
 sg_lo,sc4=addk(d,a42[:4],cg[:4],None,True);sg4=d.X(d.X(a42[4],cg[4]),sc4)
 mj=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(5)];nc=[d.X(ncb[i],d.A(cx[i],sg_lo[i]if i<4 else sg4))for i in range(5)]
 p0,k0=fa(d,c6p[0],nb[0],mj[0]);q0=d.A(p0,nc[0])
 p1,k1=fa(d,c6p[1],nb[1],mj[1]);r1,t1c=fa(d,p1,nc[1],k0);u1=d.A(r1,q0)
 p2,k2=fa(d,c6p[2],nb[2],mj[2]);r2,t2c=fa(d,p2,nc[2],k1);v2=d.O(d.A(r2,t1c),d.A(u1,d.X(r2,t1c)))
 p3,k3=fa(d,c6p[3],nb[3],mj[3]);r3,t3c=fa(d,p3,nc[3],k2);c3b=d.O(d.A(r3,t2c),d.A(v2,d.X(r3,t2c)))
 o0,_=fa(d,k3,t3c,c3b);d.N(d.X(d.X(d.X(c6p[4],nb[4]),d.X(mj[4],nc[4])),o0));gs0=len(d.o)
 d=DG();a3,nb,a42,cg,mb,mx,ncb,cx,c6p=inp9(d,4);sc4,co0,co1,m4,n4,t4,tp4=[d.I(x)for x in("sc","c0","c1","m4","n4","t4","tp")]
 k0=d.O(d.A(a42[0],cg[0]),d.A(t4,sc4));sg_hi,_=addk(d,a42[1:],cg[1:],k0,True)
 mj=[m4]+[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(1,4)];nc=[n4]+[d.X(ncb[i],d.A(cx[i],sg_hi[i-1]))for i in range(1,4)]
 q0=d.O(d.A(c6p[0],nb[0]),d.A(mj[0],tp4));t0=d.O(nc[0],co0)
 p1,q1=fa(d,c6p[1],nb[1],mj[1]);r1,t1c=fa(d,p1,nc[1],co1);_,u1=fa(d,r1,q0,t0)
 p2,q2=fa(d,c6p[2],nb[2],mj[2]);r2,t2c=fa(d,p2,nc[2],q1);u2=d.O(d.A(r2,t1c),d.A(u1,d.X(r2,t1c)))
 p3,q3=fa(d,c6p[3],nb[3],mj[3]);r3,t3c=fa(d,p3,nc[3],q2);w7,u3=fa(d,r3,t2c,u2);fa(d,q3,t3c,u3);d.N(w7);gs1=len(d.o)
 def t2(d,w):
  w5,v,q,b1,f11=d.I("5"),w[0],w[1],d.I("b1"),d.I("f11")
  d.A(d.A(d.N(d.X(d.X(w5,w[3]),f11)),d.O(v,q)),d.A(d.O(d.N(w5),v),d.O(d.N(v),d.N(d.X(d.X(w5,q),b1)))))
 gs2=stg(4,(0,1,3),True,t2)
 gs3=stg(3,(1,2),True,lambda d,w:d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(d.X(w[1],d.I("q")),d.I("b0")),d.I("f6")))))
 gs4a=stg(6,(0,3,4,5),True,lambda d,w:d.A(d.A(d.N(w[3]),d.N(w[4])),d.A(d.N(w[5]),d.N(d.A(d.I("5"),d.N(w[0]))))))
 gs4b=stg(4,(1,2,3),True,lambda d,w:d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.X(d.I("2"),w[2]),d.I("f6")))))
 def t4c(d,w):
  w5,w10,w15,b1,f6,f11,f9=[d.I(x)for x in("5","0","f","b1","f6","f11","f9")]
  b=d.O(d.O(d.O(w[5],d.N(d.X(d.X(w5,w[1]),f9))),d.O(d.X(d.X(w10,d.N(w[0])),f6),d.N(d.X(d.X(w10,w[4]),d.X(f9,f6))))),d.O(d.N(d.X(d.X(d.X(w[2],w[4]),w[6]),d.X(f11,f6))),d.A(d.N(w15),d.N(d.X(w[6],b1)))));d.N(b)
 gs4c=stg(7,(0,1,2,4,5,6),False,t4c)
 def _cv(n):
  f=h=0
  while n>=3:k=n//3;r=n%3;f+=k;n=k+r
  return f,h+1
 nf,nh=64+32+31+16+8+4+2,63+31+1+1
 for n in(64,64,32,16,8,4):a,b=_cv(n);nf+=a;nh+=b
 gd255=5*nf+2*nh+2
 caps=(acmp(42,8,2198545086783),acmp(41,8,1101341929071),acmp(38,8,209188272151),acmp(37,0,70369342340),acmp(34,0,8482773388),acmp(31,0,1400439558))
 ks=sum(2*(31-_ctz(K42[r]))+1 for r in range(19,42))
 cvok=int(addm(0xff)==84 and addm(0x007fe000)==64 and addm(0xfe3fc01f)==118 and all((((c&127)<<25)|(c<<14)|((c>>3)&30)|(((c>>7)^(c>>3))&1))==s0(c)and((c<<15)^(c<<13))==s1(c)for c in range(256)))
 gr=26*64+26*64+8*61+1+21*54+6+ks;gp18=p18_dag()
 wf0=(0x675e8284,0xc4fd16cb,0xebedb9ae,0xfe4e8283)
 f7=int(all(((s0((w+d)&M)-s0(w))&M)==0x0087ff00 for w,d in((0x0a3e94da,0x04000000),(0x0deefe99,0xfc000000)))and all(((0x80cc4280-((bi>>1)<<21)-((bi&1)<<25)+0x0087ff00+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)==0 and((0x1f380f62+s0((wf0[bi]+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)-s0(wf0[bi]))&M)==0 for bi in range(4)))
 return(gs0,gs1,gs2,gs3,gs4a,gs4b,gs4c),gd255,caps,gr,ks,f7,cvok,gp18
def badd(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 gs,gd,cp,gr,ks,f7,cvok,gp18=static_kats();trs=J.loads(sys.stdin.read()).get("trials",[]);out=[]
 for t in trs:
  ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
  ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
  w14,w4,w2,cv=S.unpack("<4I",H.sha256(sb+S.pack("<I",ti)).digest()[:16]);mo=mb_ok(w14,w4,w2,cv)&mb_ok(w14,w4,w2,M)&mb_ok(w14,w4,w2,0)
  bad=int(not ro)+int(gts!=74624)+int(gs!=(93,83,106,77,148,100,181))+int(gd!=1431)+int(cp!=(163,187,170,148,126,124))+int(badd(11)!=21 or badd(7)!=13)+int(gr>6370)+int(ks!=1413)+int(gp18!=137)+int(not f7)+int(not mo)+int(not cvok)
  obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs[0],"g_s1":gs[1],"g_s2":gs[2],"g_s3":gs[3],"g_s4a":gs[4],"g_s4b":gs[5],"g_s4c":gs[6],"g_dadda255":gd,"g_r15_41_mb":gr,"g_p18_max":gp18,"modeb_ok":mo,"f7_s7f_ok":f7,"turboshake128_rfc_ok":ro,"cv_u8_ok":cvok}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
