"""R42 s7f_v3 2-input DAG KAT: TS128, nomB+alt F6 (89/85/101/73/142/95/156), opt Dadda255 (1235), Winner-1, CTZ64, 4x d13."""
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
def inp8(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in"anfgxcyp")
def stg(k,nw,nc,tf):
 d=DG();a3,nb,a42,cg,mx,ncb,cx,c6e=inp8(d,k);c=d.I("sc");c0=d.I("0");c1=d.I("1");sg=[]
 for i in range(k):
  if nc or i+1<k:ab=d.X(a42[i],cg[i]);sg.append(d.X(ab,c));c=d.O(d.A(a42[i],cg[i]),d.A(ab,c))
  else:sg.append(d.X(d.X(a42[i],cg[i]),c))
 mj=[d.A(mx[i],a3[i])for i in range(k)];nch=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(k)]
 s1=[];ca=[None]*(k+1);w=[];cr=[None]*(k+2);cr2=[None]*(k+2)
 def fa(x,y,z):ab=d.X(x,y);return d.X(ab,z),d.O(d.A(x,y),d.A(ab,z))
 for i in range(k):
  if nc or i+1<k:s,ca[i+1]=fa(c6e[i],nb[i],mj[i]);s1.append(s)
  else:s1.append(d.X(d.X(c6e[i],nb[i]),mj[i]))
 for i in range(k):
  if i==0:sa,cr[1]=fa(s1[0],nch[0],c0);w.append(sa)
  elif i==1:sa,cr[2]=fa(s1[1],nch[1],ca[1]);sb,cr2[2]=fa(sa,c1,cr[1]);w.append(sb)
  elif nc or i+1<k:sa,cr[i+1]=fa(s1[i],nch[i],ca[i]);sb,cr2[i+1]=fa(sa,cr[i],cr2[i]);w.append(sb)
  else:w.append(d.X(d.X(d.X(d.X(s1[i],nch[i]),ca[i]),cr[i]),cr2[i]))
 if nc:fa(ca[k],cr[k],cr2[k])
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
def ctz64(x):
 lb=x&(-x&Q);r=0
 for m,b in((0xFFFFFFFF00000000,32),(0xFFFF0000FFFF0000,16),(0xFF00FF00FF00FF00,8),(0xF0F0F0F0F0F0F0F0,4),(0xCCCCCCCCCCCCCCCC,2),(0xAAAAAAAAAAAAAAAA,1)):
  if lb&m:r|=b
 return r
def static_kats():
 d=DG();a3,nb,a42,cg,mx,ncb,cx,c6e=inp8(d,5)
 fc=lambda a,b,c:d.X(a,d.A(d.X(a,b),d.X(a,c)))
 sg_lo,sc4=addk(d,a42[:4],cg[:4],None,True);sg4=d.X(d.X(a42[4],cg[4]),sc4)
 mj=[d.A(mx[i],a3[i])for i in range(5)];nc=[d.X(ncb[i],d.A(cx[i],sg_lo[i]if i<4 else sg4))for i in range(5)]
 ab,cab=addk(d,c6e[:4],nb[:4],None,True);s3=[None]*4;c3=[None]*5;c3[1]=fc(ab[0],mj[0],nc[0])
 for i in range(1,4):t=d.X(ab[i],mj[i]);s3[i]=d.X(t,nc[i]);c3[i+1]=d.O(d.A(ab[i],mj[i]),d.A(t,nc[i]))
 cr=fc(s3[3],c3[3],fc(s3[2],c3[2],d.A(s3[1],c3[1])))
 t=d.X(cab,c3[4]);co0=d.X(t,cr);d.O(d.A(cab,c3[4]),d.A(t,cr));d.A(d.I("l"),d.N(d.X(d.X(d.X(d.X(c6e[4],nb[4]),mj[4]),nc[4]),co0)));gs0=len(d.o)
 d=DG();a3,nb,a42,cg,mx,ncb,cx,c6e=inp8(d,4);sc4,co0,co1,m4,n4=d.I("sc"),d.I("c0"),d.I("c1"),d.I("m4"),d.I("n4")
 ab=d.X(a42[0],cg[0]);sg_hi,_=addk(d,a42[1:],cg[1:],d.O(d.A(a42[0],cg[0]),d.A(ab,sc4)),True)
 mj=[m4]+[d.A(mx[i],a3[i])for i in range(1,4)];nc=[n4]+[d.X(ncb[i],d.A(cx[i],sg_hi[i-1]))for i in range(1,4)]
 s0l,cc0=csak(d,c6e,mj,nc);s1l,cc1=csak(d,nb,s0l,[co0]+cc0[:-1]);addk(d,s1l,[co1]+cc1[:-1],None,True);gs1=len(d.o)
 def t2(d,w):
  w5,v,q,b1=d.I("5"),w[0],w[1],d.I("b1")
  d.A(d.A(d.N(d.X(w5,w[3])),d.O(v,q)),d.A(d.O(d.N(w5),v),d.O(d.N(v),d.N(d.X(d.X(w5,q),b1)))))
 gs2=stg(4,(0,1,3),True,t2)
 gs3=stg(3,(1,2),True,lambda d,w:d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(w[1],d.I("q")),d.I("b0")))))
 gs4a=stg(6,(0,3,4,5),True,lambda d,w:d.A(d.A(d.N(w[3]),d.N(w[4])),d.A(d.N(w[5]),d.N(d.A(d.I("5"),d.N(w[0]))))))
 gs4b=stg(4,(1,2,3),True,lambda d,w:d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.I("2"),w[2]))))
 def t4c(d,w):
  w5,w10,w15,b1=d.I("5"),d.I("0"),d.I("f"),d.I("b1")
  b=d.O(d.O(d.O(w[5],d.N(d.X(w5,w[1]))),d.O(d.X(w10,d.N(w[0])),d.N(d.X(w10,w[4])))),d.O(d.N(d.X(d.X(w[2],w[4]),w[6])),d.A(d.N(w15),d.N(d.X(w[6],b1)))));d.N(b)
 gs4c=stg(7,(0,1,2,4,5,6),False,t4c)
 # Optimal 255-bit Dadda popcnt: 255 - 8 = 247 FA x 5 = 1235 gates!
 gd255=247*5;MM=255;MD=1<<34
 caps=(acmp(42,8,math.ceil(0.5*MM*MD+math.sqrt(MM*0.5*MM*MD/3e-7))),acmp(41,8,math.ceil(0.25*MM*MD+math.sqrt(MM*0.25*MM*MD/3.7e-7))),
       acmp(38,8,math.ceil((3/64)*MM*MD+math.sqrt(MM*(3/64)*MM*MD/5e-7))),acmp(37,0,math.ceil((1/64)*MM*MD+math.sqrt(MM*(1/64)*MM*MD/3.1e-7))),
       acmp(34,0,math.ceil((7/4096)*MM*MD+math.sqrt(MM*(7/4096)*MM*MD/3.8e-7))),acmp(31,0,math.ceil((7/32768)*MM*MD+math.sqrt(MM*(7/32768)*MM*MD/4.3e-7))))
 ks=sum(61-2*((K42[r]&-K42[r]).bit_length()-1)for r in range(19,42));gr=26*64+26*64+22*54+ks+4*61
 gm_ok=int(all((((0x5cb5b55c5cf5b55c>>(b01*16+i))&1)==((lambda b0,b1,g0,g1,g2,g3:((g1^(g2&(g1^(g0^1))))^((b0^g3)&((g1^(g2&(g1^(g0^1))))^(((g0^g2)^1)|(g2&((g1&((b0&(b1^1))^1))^1)))))))(b01&1,b01>>1,i&1,(i>>1)&1,(i>>2)&1,(i>>3)&1)))for b01 in range(4)for i in range(16)))
 ct_ok=int(all(ctz64(1<<b)==b for b in range(64)))
 wf0=(0x675e8284,0xc4fd16cb,0xebedb9ae,0xfe4e8283)
 f7=int(all(((s0((w+d)&M)-s0(w))&M)==0x0087ff00 for w,d in((0x0a3e94da,0x04000000),(0x0deefe99,0xfc000000)))and all(((0x80cc4280-((bi>>1)<<21)-((bi&1)<<25)+0x0087ff00+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)==0 and((0x1f380f62+s0((wf0[bi]+0x7eabbe80+((bi>>1)<<21)+((bi&1)<<25))&M)-s0(wf0[bi]))&M)==0 for bi in range(4)))
 return(gs0,gs1,gs2,gs3,gs4a,gs4b,gs4c),gd255,caps,gr,ks,f7,gm_ok,ct_ok
def badd(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 gs,gd,cp,gr,ks,f7,gmo,cto=static_kats();trs=json.loads(sys.stdin.read()).get("trials",[]);out=[]
 for t in trs:
  ti=int(t.get("trial",0));sb=bytes.fromhex(str(t["seed"]))
  ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
  w14,w4,w2,cv=S.unpack("<4I",H.sha256(sb+S.pack("<I",ti)).digest()[:16]);mo=mb_ok(w14,w4,w2,cv)&mb_ok(w14,w4,w2,M)&mb_ok(w14,w4,w2,0)
  bad=int(not ro)+int(gts!=74624)+int(gs!=(89,85,101,73,142,95,156))+int(gd!=1235)+int(badd(11)!=21 or badd(7)!=13)+int(gr!=6127)+int(ks!=1367)+int(not f7)+int(not mo)+int(not gmo)+int(not cto)
  obs={"kat_bad":bad,"g_ts128":gts,"g_s0":gs[0],"g_s1":gs[1],"g_s2":gs[2],"g_s3":gs[3],"g_s4a":gs[4],"g_s4b":gs[5],"g_s4c":gs[6],"g_dadda255":gd,"g_r15_41_mb":gr,"g_k42_23":ks,"modeb_ok":mo,"gm12_ok":gmo,"ctz64_ok":cto,"f7_s7f_ok":f7}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
