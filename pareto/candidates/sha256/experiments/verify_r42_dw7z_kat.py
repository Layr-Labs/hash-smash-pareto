"""R42 dW[7]==0 2-input DAG KAT: TS128=74624 (+TV), dw7z 32br (66/75/117/85/149/105/174), bkt_pack, nb42=~a41, s1_==c0p^rh, ctz64."""
import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;Z=1<<63;G=[0]
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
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
  if a==b:return a if op!="X"else s.C(0)
  if a==s.N(b):return s.C(0)if op=="A"else s.C(1)
  k=(op,a,b)if str(a)<=str(b)else(op,b,a)
  if k in s.c:return s.c[k]
  s.o.append((op,a,b));n=("G",len(s.o)-1);s.c[k]=n;return n
 def A(s,a,b):return s.g("A",a,b)
 def O(s,a,b):return s.g("O",a,b)
 def X(s,a,b):return s.g("X",a,b)
 def ha(s,a,b):return s.X(a,b),s.A(a,b)
 def fa(s,a,b,c):t=s.X(a,b);return s.X(t,c),s.O(s.A(a,b),s.A(t,c))
 def fac(s,a,b,c):return s.O(s.A(a,s.O(b,c)),s.A(b,c))
def mk(d,wd,nc=True):
 I=lambda p:[d.I(f"{p}{i}")for i in range(wd)]
 a3,nb,a4,cg,mx,ncb,cx,c6=(I(p)for p in"anfgxykc")
 cs=[d.I(f"s{i}")for i in range(3)];sc=cs[0];sg=[]
 for i in range(wd):
  if nc or i+1<wd:s,sc=d.fa(a4[i],cg[i],sc)
  else:s=d.X(d.X(a4[i],cg[i]),sc)
  sg.append(s)
 mj=[d.A(mx[i],a3[i])for i in range(wd)];ncv=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(wd)]
 cols=[[c6[i],nb[i],mj[i],ncv[i]]for i in range(wd)]+[[]for _ in range(3)]
 cols[0].append(cs[1]);cols[1].append(cs[2]);w=[0]*wd
 for i in range(wd):
  q=cols[i]
  while len(q)>=3:
   x,y,z=q.pop(0),q.pop(0),q.pop(0)
   if not nc and i==wd-1:q.append(d.X(d.X(x,y),z))
   else:s,co=d.fa(x,y,z);q.append(s);cols[i+1].append(co)
  if len(q)==2:
   if not nc and i==wd-1:w[i]=d.X(q[0],q[1])
   else:s,co=d.ha(q[0],q[1]);w[i]=s;cols[i+1].append(co)
  elif q:w[i]=q[0]
 if nc:
  ix=wd
  while ix<len(cols)and(cols[ix]or ix==wd):
   q=cols[ix]
   while len(q)>=3:
    x,y,z=q.pop(0),q.pop(0),q.pop(0);s,co=d.fa(x,y,z);q.append(s)
    if ix+1>=len(cols):cols.append([])
    cols[ix+1].append(co)
   if len(q)==2:
    s,co=d.ha(q[0],q[1])
    if ix+1>=len(cols):cols.append([])
    cols[ix+1].append(co)
   ix+=1
 return w
def syn_dw7z():
 d=DG();I=lambda p,k:[d.I(f"{p}{i}")for i in range(k)]
 a3,nb,mx,ncb,cx,c6,sg=(I(p,5)for p in"anmxkcp")
 m=[d.A(mx[i],a3[i])for i in range(5)];n=[d.X(ncb[i],d.A(cx[i],sg[i]))for i in range(5)]
 ab,ca=d.ha(c6[0],nb[0]);kp=d.fac(ab,m[0],n[0]);cr=None
 for i in range(1,4):
  ab,ca=d.fa(c6[i],nb[i],ca);s3,k=d.fa(ab,m[i],n[i]);cr=d.A(s3,kp)if i==1 else d.fac(s3,kp,cr);kp=k
 d.N(d.X(d.X(d.X(d.X(c6[4],nb[4]),m[4]),n[4]),d.X(d.X(ca,kp),cr)));gs0=len(d.o)
 d=DG();a3,nb,mx,ncb,cx,c6=(I(p,3)for p in"anmxkc")
 c4,n4,m4,k4,ca3,k,cr,s7,a7,g7,p5,p6=(d.I(x)for x in("c4","n4","m4","k4","ca","k","cr","s7","a7","g7","p5","p6"))
 t1,g1=d.ha(c4,n4);t2,g2=d.ha(m4,k4);p3=d.O(t1,t2);cin=d.fac(ca3,k,cr)
 sa4,ca4=d.fa(g1,g2,p3);c5w,cb4=d.ha(sa4,cin);c6w=d.O(ca4,cb4)
 sg7,sc8=d.fa(a7,g7,s7);sgs=[p5,p6,sg7]
 m=[d.A(mx[i],a3[i])for i in range(3)];n=[d.X(ncb[i],d.A(cx[i],sgs[i]))for i in range(3)]
 s5a,c6a=d.fa(c5w,c6[0],nb[0]);w5,c6b=d.fa(m[0],n[0],s5a)
 s6a,c7a=d.fa(c6w,c6a,c6b);s6b,c7b=d.fa(c6[1],nb[1],m[1]);c7c=d.fac(s6a,s6b,n[1])
 s7a,c8a=d.fa(c7a,c7b,c7c);s7b,c8b=d.fa(c6[2],nb[2],m[2]);w7,c8c=d.fa(s7a,s7b,n[2])
 d.fa(c8a,c8b,c8c);d.N(w7);gs1=len(d.o)
 def stg(st):
  d=DG();fm,b0,b1,b2=(d.I(x)for x in("fm","b0","b1","b2"))
  if st=="s2":
   w=mk(d,4);f5=d.X(d.I("w5"),fm);f8=d.X(w[0],fm);f9=d.X(w[1],fm);f11=d.X(w[3],fm)
   p13a=d.A(d.A(d.N(f8),d.X(f5,b1)),d.A(f9,f11))
   p13b=d.A(f8,d.A(d.X(d.X(f9,f5),b2),d.N(d.X(d.X(f11,f5),b1))))
   psm0=d.A(d.A(d.N(b1),f5),d.A(d.N(f8),d.A(f9,f11)))
   psm1=d.A(d.A(f5,f8),d.A(d.N(d.X(f9,b2)),d.X(f11,b1)))
   d.O(d.O(p13a,p13b),d.O(psm0,psm1))
  elif st=="s3":
   w=mk(d,3);f5=d.X(d.I("w5"),fm);d.X(d.I("w8"),fm);w10=d.I("w10");p13a,p13b,psm0,psm1=(d.I(x)for x in("pa","pb","q0","q1"))
   f13=d.X(w[1],fm);b02=d.X(b0,b2)
   pb=d.O(p13a,d.A(p13b,d.X(d.X(f13,f5),b02)))
   ps=d.A(d.O(psm0,d.A(psm1,d.N(d.X(f13,b02)))),d.X(d.X(w10,w[0]),b2))
   d.A(d.N(w[2]),d.O(pb,ps))
  elif st=="s4a":
   w=mk(d,6);pb,ps=d.I("pb"),d.I("ps");f15=d.X(w[0],fm);f16=d.X(w[1],fm);f17=d.X(w[2],fm)
   d.A(d.N(d.O(d.O(w[3],w[4]),w[5])),d.O(d.A(d.N(f15),pb),d.A(d.A(f15,ps),d.N(d.A(f16,f17)))))
  elif st=="s4b":
   w=mk(d,4);w0,w10,w12,w16,okb,oks=(d.I(x)for x in("w0","w10","w12","w16","ob","os"));f21=d.X(w[0],fm);f23=d.X(w[2],fm)
   d.A(d.N(d.O(w[1],w[3])),d.O(d.A(okb,d.N(d.X(f23,w12))),d.A(d.A(oks,d.X(d.X(w10,f23),b2)),d.N(d.A(w16,d.N(d.X(f21,w0)))))))
  else:
   w=mk(d,7,False);f5=d.X(d.I("w5"),fm);f8=d.X(d.I("w8"),fm);w10=d.I("w10");f13=d.X(d.I("w13"),fm);w16,okb,oks=(d.I(x)for x in("w16","ob","os"))
   f25=d.X(w[0],fm);w26=w[1];f27=d.X(w[2],fm);w28,w29,w30=w[3],w[4],w[5];f31=d.X(w[6],fm)
   z=d.O(d.O(w30,d.X(f25,w10)),d.X(w29,w10));w26b=d.O(d.A(f8,d.X(f5,b1)),d.N(f8))
   nb=d.A(okb,d.A(d.N(d.X(w26,w26b)),d.N(d.X(d.X(f31,f27),w10))))
   ns=d.A(oks,d.A(d.A(d.X(w26,b1),d.X(d.X(w10,f27),b2)),d.A(d.X(f31,b2),d.N(d.A(w16,d.X(w28,f13))))))
   d.A(d.N(z),d.O(nb,ns))
  return len(d.o)
 return(gs0,gs1,stg("s2"),stg("s3"),stg("s4a"),stg("s4b"),stg("s4c"))
def ctz64(x):
 lb=x&(-x&Q);r=0
 for m,b in((0xFFFFFFFF00000000,32),(0xFFFF0000FFFF0000,16),(0xFF00FF00FF00FF00,8),(0xF0F0F0F0F0F0F0F0,4),(0xCCCCCCCCCCCCCCCC,2),(0xAAAAAAAAAAAAAAAA,1)):
  if lb&m:r|=b
 return r
def rt(gs,sb,ti):
 ts_kat_ok=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV)
 rk=S.unpack("<4Q",H.sha256(sb+b"dw7z-k").digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
 h=S.unpack("<8I",H.sha256(sb+b"dw7z-kat"+S.pack(">Q",ti)).digest())
 ctz_bad=sum(int(ctz64(1<<(h[j]&63))!=(h[j]&63))for j in range(8))
 a41,mb,ch,c6b,fv=h[0],h[1],h[2],h[3],h[4]
 nb_ok=int(((((c6b+2-fv+mb)&M)-mb+(~a41&M)+(~ch&M))&M)==((c6b-fv-a41-ch)&M))
 s1_bad=0
 for j in range(64):
  x=(h[j&7]+j*0x45D9F3B)&M
  mR,cL,mL,cR,rh,c0p=x&1,(x>>1)&1,(x>>2)&1,(x>>3)&1,(x>>4)&1,(x>>5)&1
  s0_=mR^cL^(mL^1);ncr=cR^1;bok=(c0p^1^rh)^(s0_^ncr)
  if bok and(s0_^ncr)!=(c0p^rh):s1_bad+=1
 slots=[0]*11;pk_set=set()
 for j in range(8):
  sl=(h[j]+j*73)%660;slots[sl>>6]|=1<<(sl&63);pk_set.add(sl)
 pk_ok=int(len(slots)==11 and sum(w.bit_count()for w in slots)==len(pk_set)and all((slots[s>>6]>>(s&63))&1 for s in pk_set))
 bad=int(not ts_kat_ok)+int(gts!=74624)+int(gs!=(66,75,117,85,149,105,174))+int(ctz_bad!=0)+int(not nb_ok)+int(s1_bad!=0)+int(not pk_ok)
 return{"g_ts128":gts,"g_s0":gs[0],"g_s1":gs[1],"g_s2":gs[2],"g_s3":gs[3],"g_s4a":gs[4],"g_s4b":gs[5],"g_s4c":gs[6],"ts_kat_ok":ts_kat_ok,"pk_ok":pk_ok,"nb42_ok":nb_ok,"s1_id_bad":s1_bad,"ctz_bad":ctz_bad,"kat_bad":bad,"complete":int(bad==0)}
def main():
 gs=syn_dw7z();t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(gs,bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
