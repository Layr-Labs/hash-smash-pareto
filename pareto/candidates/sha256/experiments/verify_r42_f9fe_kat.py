"""R42 s8a 2-input DAG KAT: TS128, 8-br w_eff S0..S4c, Dadda255, u42..u31, ModeB 2^32, 8-br d15'/d6'/F7."""
import hashlib as H,json,math,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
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
 def N(s,x):return s.C(1-x[1])if x[0]=="C"else(x[1]if x[0]=="N"else("N",x))
 def g(s,op,a,b):
  if a[0]=="C"and b[0]=="C":return s.C(a[1]&b[1]if op=="A"else a[1]|b[1]if op=="O"else a[1]^b[1])
  if op=="A":
   if(a[0]=="C"and not a[1])or(b[0]=="C"and not b[1]):return s.C(0)
   if a[0]=="C":return b
   if b[0]=="C":return a
  elif op=="O":
   if(a[0]=="C"and a[1])or(b[0]=="C"and b[1]):return s.C(1)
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
def addk(d,xs,ys,cin=None,nc=True):
 c=cin;s=[]
 for i,(x,y)in enumerate(zip(xs,ys)):
  if c is None:s.append(d.X(x,y));c=d.A(x,y)if(nc or i+1<len(xs))else None
  else:ab=d.X(x,y);s.append(d.X(ab,c));c=d.O(d.A(x,y),d.A(ab,c))if(nc or i+1<len(xs))else None
 return s,c
def csak(d,xs,ys,zs):
 s=[];c=[]
 for x,y,z in zip(xs,ys,zs):ab=d.X(x,y);s.append(d.X(ab,z));c.append(d.O(d.A(x,y),d.A(ab,z)))
 return s,c
def inp9(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in"anfgbxcyp")
def stg(k,nw,nc,tf):
 d=DG();a3,nb,a42,cg,mb,mx,ncb,cx,c6p=inp9(d,k);c0=d.I("0");c1=d.I("1")
 sg,_=addk(d,a42,cg,c0,nc);mj=[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(k)];nch=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(k)]
 s0l,cc0=csak(d,c6p,mj,nch);s1l,cc1=csak(d,nb,s0l,[c0]+cc0[:-1]);w=[];cr=None
 for i in range(k):
  x,y=s1l[i],(d.C(0)if i==0 else cc1[i-1]);ci=c1 if i==1 else cr
  if ci is None:w.append(d.X(x,y)if i in nw else None);cr=d.A(x,y)if(nc or i+1<k)else None
  else:ab=d.X(x,y);w.append(d.X(ab,ci)if i in nw else None);cr=d.O(d.A(x,y),d.A(ab,ci))if(nc or i+1<k)else None
 if nc:ab=d.X(cc0[-1],cc1[-1]);d.X(ab,cr);d.O(d.A(cc0[-1],cc1[-1]),d.A(ab,cr))
 tf(d,w);return len(d.o)
def acmp(wa,wv,thr):
 d=DG();a=[d.I(f"a{i}")for i in range(wa)];v=[d.I(f"v{i}")for i in range(wv)]if wv else[];c=None if wv else d.C(1);out=[]
 for i in range(wa):
  if i<wv:
   if c is None:out.append(d.X(a[i],v[i]));c=d.A(a[i],v[i])
   else:ab=d.X(a[i],v[i]);out.append(d.X(ab,c));c=d.O(d.A(a[i],v[i]),d.A(ab,c))
  else:out.append(d.X(a[i],c));c=d.A(a[i],c)if i+1<wa else None
 gt=d.C(0);eq=d.C(1)
 for i in range(wa-1,-1,-1):
  if(thr>>i)&1:eq=d.A(eq,out[i])
  else:gt=d.O(gt,d.A(eq,out[i]));eq=d.A(eq,d.N(out[i]))
 return len(d.o)
def s0inv(y):
 cur=y;acc=0;pm=0x00105415>>1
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
 s0l,cc0=csak(d,c6p[:4],mj[:4],nc[:4]);s1l,cc1=csak(d,nb[:4],s0l,[d.C(0)]+cc0[:-1]);_,cr=addk(d,s1l,[d.C(0)]+cc1[:-1],None,True)
 ab=d.X(cc0[3],cc1[3]);co0=d.X(ab,cr);d.O(d.A(cc0[3],cc1[3]),d.A(ab,cr));d.A(d.I("l"),d.N(d.X(d.X(d.X(c6p[4],nb[4]),d.X(mj[4],nc[4])),co0)));gs0=len(d.o)
 d=DG();a3,nb,a42,cg,mb,mx,ncb,cx,c6p=inp9(d,4);sc4,co0,co1,m4,n4=d.I("sc"),d.I("c0"),d.I("c1"),d.I("m4"),d.I("n4")
 ab=d.X(a42[0],cg[0]);sg_hi,_=addk(d,a42[1:],cg[1:],d.O(d.A(a42[0],cg[0]),d.A(ab,sc4)),True)
 mj=[m4]+[d.X(mb[i],d.A(mx[i],a3[i]))for i in range(1,4)];nc=[n4]+[d.X(ncb[i],d.A(cx[i],sg_hi[i-1]))for i in range(1,4)]
 s0l,cc0=csak(d,c6p,mj,nc);s1l,cc1=csak(d,nb,s0l,[co0]+cc0[:-1]);addk(d,s1l,[co1]+cc1[:-1],None,True);gs1=len(d.o)
 def t2(d,w):
  u,v,q,f=d.X(d.I("5"),d.I("k")),d.X(w[0],d.I("k")),d.X(w[1],d.I("k")),d.X(d.I("b1"),d.I("k"))
  d.A(d.A(d.N(d.X(u,w[3])),d.O(v,q)),d.A(d.O(d.N(u),v),d.O(d.N(v),d.N(d.X(d.X(u,q),f)))))
 gs2=stg(4,(0,1,3),True,t2)
 gs3=stg(3,(1,2),True,lambda d,w:d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(w[1],d.I("q")),d.I("b0")))))
 gs4a=stg(6,(0,3,4,5),True,lambda d,w:d.A(d.A(d.N(w[3]),d.N(w[4])),d.A(d.N(w[5]),d.N(d.A(d.I("5"),d.N(w[0]))))))
 gs4b=stg(4,(1,2,3),True,lambda d,w:d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.X(d.I("2"),w[2]),d.I("k")))))
 def t4c(d,w):
  w5,w10,w15,f,ki=d.I("5"),d.I("0"),d.I("f"),d.I("f1"),d.I("k")
  b=d.O(d.O(d.O(w[5],d.N(d.X(d.X(w5,w[1]),ki))),d.O(d.X(w10,d.N(w[0])),d.N(d.X(d.X(w10,w[4]),ki)))),d.O(d.N(d.X(d.X(d.X(w[2],w[4]),w[6]),ki)),d.A(d.N(w15),d.N(d.X(w[6],f)))));d.N(b)
 gs4c=stg(7,(0,1,2,4,5,6),False,t4c)
 def _cv_cnt(n):
  fa=ha=0
  while n>=3:k=n//3;r=n%3;fa+=k;n=k+r
  assert n==2;return fa,ha+1
 nfa,nha=64+32+31+16+8+4+2,63+31+1+1
 for n in(64,64,32,16,8,4):a,b=_cv_cnt(n);nfa+=a;nha+=b
 gd255=5*nfa+2*nha+2;MM=255;MD=1<<34
 caps=(acmp(42,8,math.ceil(0.5*MM*MD*1.02)),acmp(41,8,math.ceil(0.25*MM*MD*1.025)),acmp(38,8,math.ceil((3/64)*MM*MD*1.05)),
       acmp(37,0,math.ceil((1/64)*MM*MD*1.11)),acmp(34,0,math.ceil((7/4096)*MM*MD*1.30)),acmp(31,0,math.ceil((7/32768)*MM*MD*1.80)))
 ks=sum(2*(31-((K42[r]&-K42[r]).bit_length()-1))+1 for r in range(19,42));gr=26*64+26*64+9*61+22*54+ks
 wf0=(0x675e8284,0xc4fd16cb,0xebedb9ae,0xfe4e8283);wf1=(0x3ca38464,0x07a08122,0x2c91a566,0x9f90816e)
 t7b=(-s0(1<<28))&M
 f7=int(all(((s0((w+d)&M)-s0(w))&M)==0x0087ff00 for w,d in((0x0a3e94da,0x04000000),(0x0deefe99,0xfc000000)))and all(((0x80cc4280-((bi>>1)<<21)-((bi&1)<<25)+0x0087ff00+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)==0 and((0x1f380f62+s0((wf0[bi]+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)-s0(wf0[bi]))&M)==0 and((0x1f380f62+s0((wf1[bi]+((-(0x80cc4280-((bi>>1)<<21)-((bi&1)<<25))-(t7b+(((bi>>1)<<22)|((bi&1)<<26))))&M))&M)-s0(wf1[bi]))&M)==0 for bi in range(4)))
 return(gs0,gs1,gs2,gs3,gs4a,gs4b,gs4c),gd255,caps,gr,ks,f7
def badd(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 gs,gd,cp,gr,ks,f7=static_kats();trs=json.loads(sys.stdin.read()).get("trials",[]);out=[]
 for t in trs:
  ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
  ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
  w14,w4,w2,cv=S.unpack("<4I",H.sha256(sb+S.pack("<I",ti)).digest()[:16]);mo=mb_ok(w14,w4,w2,cv)&mb_ok(w14,w4,w2,M)&mb_ok(w14,w4,w2,0)
  bad=int(not ro)+int(gts!=74624)+int(gs!=(98,88,108,76,146,100,171))+int(gd!=1431)+int(cp!=(194,213,196,144,157,138))+int(badd(11)!=21 or badd(7)!=13)+int(gr>6478)+int(not f7)+int(not mo)
  obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs[0],"g_s1":gs[1],"g_s2":gs[2],"g_s3":gs[3],"g_s4a":gs[4],"g_s4b":gs[5],"g_s4c":gs[6],"g_dadda255":gd,"g_r15_41_mb":gr,"g_k42_23":ks,"modeb_ok":mo,"f7_s8a_ok":f7,"turboshake128_rfc_ok":ro,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()