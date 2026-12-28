"""Pure-Python stdlib R43 v4 schedule/algebra/F_7(0xffff7ce0)=466,944 exact cardinality + 43R hoisted/core20 KAT (0 file reads)."""
import hashlib,json,math,struct,sys
M32=0xFFFFFFFF; B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8])
K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA,RCE,RAPM,RW19,RW18,RW17,RW16,RW16M=0x0B4D133C,0x8AA5001A,0xA2140240,0x9F925B84,0xFD0C39AD,0xC5FFA67E,0x435C9680,0xDBDE86CD
CXA=RAPM; DW18,DW17,DW16,DW15,DW14,DW13,DW12,DW7=0xEEFFE000,0x09FE0000,0x7EABBE80,0x20C810A2,0xFFDFD000,0x0C03B9A8,0x3FFE8441,0xFFFF7CE0
MA19,A1_19,A2_19,ME20,E1_20,E2_20,ME19,DE18=0x22140240,0x02000040,0x20140200,0x00082200,0x00000200,0x00082000,0x20040200,0x7FFFFE00
C0M,C0V,C2M,C2V,C4V=0x58A91495,0x50081084,0x50A11494,0x40001084,0x40000200
E1_19=ME19
PFX_IS17=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(1,0x200015,2,2,4,8,8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
BS_IS17=(0,1,1,0,0,1); BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
BWL7=(1074320976,449814612,1014308453,2921754231,2590703155,2612780083,2596426528,1188512308,3480780412)
BWR7=(1074287408,3323424259,2569073917,2459293880,3000687331,3686424692,2797997256,1186402868,4030762782)
S7F=((2539143440,308255405,4170809685,222244622,1197279938,1587104495,424316841),
       (1499945811,964761567,780253283,146869873,485342175,2085774497,2411482765),
       (3976114402,2788127312,3959855869,2807915223,2296896233,3559865798,3884796530),
       (1606784222,50219058,2825345299,3757497285,124527610,4201131895,1831695850),
       (189397693,2113404509,4062102243,2527798275,1315049700,3051907078,58316660),
       (558830511,304956083,2499071354,2087337309,502567100,1230806836,2915841309),
       (2424909146,2056882388,2539321057,2046947362,2360504951,35220426,389563357))
rr=lambda x,n:((x>>n)|(x<<(32 -n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32
MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32
d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M32
 t2=(S0(a)+MAJ(a,b,c))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex43(m):
 W=list(m)
 for t in range(16,43):W.append((s1(W[t -2])+W[t -7]+s0(W[t -15])+W[t -16])&M32)
 return W
def c43(cv,m):
 W=ex43(m); s=cv
 for r in range(43):s=stp(s,W[r],K43[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s20(u):
 A=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V)
 db=u[1]&(~MA19&M32)
 gb=u[2]&(~(ME20|C2M)&M32)
 hb=u[3]&(~ME19&M32)
 e4=u[4]|C4V
 return (((RCA+RW19)&M32,A,db|A1_19,u[5],(RCE+RW19)&M32,gb|E1_20|C2V,hb|E1_19,(e4+DE18)&M32),
   ((RCA+RW19)&M32,A,db|A2_19,u[5]^B31,(RCE+RW19)&M32,gb|E2_20|C2V,hb,e4))
def _f7():
 S=[sum(((s0(1<<b)>>r)&1)<<b for b in range(32)) for r in range(32)]
 t7=(-DW15)&M32; M=M32; H=0x7FFFFFFF
 def sw(k,v,m,x):
  if (v^x)&(k&m):return None
  n=m&(~k&M); return (k|n,v|(x&n),1 if n else 0)
 def ad(z,d):
  kx,vx,ky,vy,kd,vd,kc,vc=z; ch=0
  if ((vy^vx^vd)&kx&ky&kd) or ((vc^vd^d)&kc&kd):return None
  for m,x,i in ((kx&ky,vx^vy,2),(kx&kd,vx^vd,1),(ky&kd,vy^vd,0)):
   nm=m&(~(kx,ky,kd)[i]&M)
   if nm:
    ch=1
    if i==0:kx|=nm; vx|=x&nm
    elif i==1:ky|=nm; vy|=x&nm
    else:kd|=nm; vd|=x&nm
  for m,x,g in ((kd,vd^d,1),(kc,vc^d,0)):
   r=sw(kc,vc,m,x) if g else sw(kd,vd,m,x)
   if not r:return None
   if g:kc,vc,c=r
   else:kd,vd,c=r
   ch|=c
  d0=kd&(~vd&M)&H; d1=kd&vd&H
  for fl,g,mm,vv in ((d0,0,(d0<<1)&M,((d&d0)<<1)&M),
               (d1&(kx&d1),0,((kx&d1)<<1)&M,((vx&kx&d1)<<1)&M),
               ((kc>>1)&d1,1,(kc>>1)&d1,(vc>>1)&d1)):
   if fl:
    r=sw(kx,vx,mm,vv) if g else sw(kc,vc,mm,vv)
    if not r:return None
    if g:kx,vx,c=r
    else:kc,vc,c=r
    ch|=c
  cd=(kc>>1)&((vc>>1)^d)&H
  if cd:
   r=sw(kd,vd,cd,cd)
   if not r:return None
   kd,vd,c=r; ch|=c; r=sw(kx,vx,cd,(vc>>1)&cd)
   if not r:return None
   kx,vx,c=r; ch|=c
  f0=((kc>>1)&(~((vc>>1)^d)&M))&(kx&(vx^d))&H
  if f0:
   r=sw(kd,vd,f0,0)
   if not r:return None
   kd,vd,c=r; ch|=c
  return (kx,vx,ky,vy,kd,vd,kc,vc),ch
 def ls(ks,vs,kd,vd):
  ch=0; k0,v0,k1,v1,k2,v2=rr(ks,7),rr(vs,7),rr(ks,18),rr(vs,18),(ks>>3)|0xE0000000,vs>>3
  if (v0^v1^v2^vd)&(k0&k1&k2&kd):return None
  r=sw(kd,vd,k0&k1&k2,v0^v1^v2)
  if not r:return None
  kd,vd,c=r; ch|=c
  for sh,ka,va,kb,vb,kt in ((7,k1,v1,k2,v2,k0),(18,k0,v0,k2,v2,k1),(-3,k0,v0,k1,v1,k2)):
   dm=ka&kb&kd&(~kt&M)
   if dm:
    vl=(va^vb^vd)&dm
    m2=((dm<<sh)|(dm>>(32 -sh)))&M if sh>0 else (dm<<3)&M
    v2_=((vl<<sh)|(vl>>(32 -sh)))&M if sh>0 else (vl<<3)&M
    r=sw(ks,vs,m2,v2_)
    if not r:return None
    ks,vs,c=r; ch|=c
  return ks,vs,kd,vd,ch
 stk=[((0,0,0,0,0,0,1,0),(0,0,0,0,0,0,1,0))]; tot=0
 while stk:
  a,b=stk.pop(); ok=ch=1
  while ch and ok:
   ch=0; ra=ad(a,DW7)
   if not ra:ok=0; break
   a,c1=ra; ch|=c1; rb=ad(b,t7)
   if not rb:ok=0; break
   b,c2=rb; ch|=c2; la=list(a); lb=list(b)
   for i in (0,2,4):
    rl=ls(la[i],la[i+1],lb[i],lb[i+1])
    if not rl:ok=0; break
    la[i],la[i+1],lb[i],lb[i+1],c3=rl; ch|=c3
   a,b=tuple(la),tuple(lb)
  if not ok:continue
  uc=(~a[6])&0xFFFFFFFE; uu=(~b[6])&0xFFFFFFFE
  if uc or uu:
   lb=(uc&(-uc)) if uc else (uu&(-uu))
   if uc:stk.append((a[:6]+(a[6]|lb,a[7]|lb),b)); stk.append((a[:6]+(a[6]|lb,a[7]&(~lb&M)),b))
   else:stk.append((a,b[:6]+(b[6]|lb,b[7]|lb))); stk.append((a,b[:6]+(b[6]|lb,b[7]&(~lb&M))))
   continue
  piv={}; okg=1
  for j in range(32):
   for msk,rhs in (((1<<j,(a[1]>>j)&1),) if (a[0]>>j)&1 else ())+(((S[j],(b[1]>>j)&1),) if (b[0]>>j)&1 else ()):
    for c in sorted(piv,reverse=True):
     if (msk>>c)&1:msk^=piv[c][0]; rhs^=piv[c][1]
    if msk==0:
     if rhs:okg=0; break
     continue
    hi=31
    while hi>=0 and not ((msk>>hi)&1):hi -=1
    piv[hi]=(msk,rhs)
   if not okg:break
  if okg:tot+=1<<(32 -len(piv))
 return tot
def static_kat():
 sok=0
 for w in S7F:
  WL,WR=ex43(list(w)+list(BWL7)),ex43(list(w)+list(BWR7))
  if (WL[16]==RW16M and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17 and ((WR[17]-WL[17])&M32)==DW17
   and WL[18]==RW18 and ((WR[18]-WL[18])&M32)==DW18 and WL[19]==RW19 and ((WR[19]-WL[19])&M32)==B31
   and ((WR[28]-WL[28])&M32)==B31 and all(WL[t]==WR[t] for t in range(20,28))
   and all(WL[t]==WR[t] for t in range(29,43))):
   sok+=1
 v16=[v for f,v in zip(PFX_IS17,PFX_VEC) if not f]+[v for f,v in zip(BS_IS17,BS_VEC) if not f]
 v17=[v for f,v in zip(PFX_IS17,PFX_VEC) if f]+[v for f,v in zip(BS_IS17,BS_VEC) if f]
 s16=[RW16]
 for bv in v16:s16+=[x^bv for x in s16]
 br=int(len(set(s16))==8192 and sum(1 for w in s16 if ((d0a(w,DW16)+DW15)&M32)!=0)==0)
 s17=[RW17]
 for bv in v17:s17+=[x^bv for x in s17]
 f17=int(len(set(s17))==32768 and sum(1 for w in s17 if ((d0a(w,DW17)+DW16)&M32)!=0 or ((d1a(w,DW17)+DW12 -B31)&M32)!=0)==0)
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204); w=0x8F387479; fs=set()
 for i in range(32):
  if i:w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW15)+DW14)+im)&M32)==0 for im in IMG):fs.add(w)
 gok=int(len(fs)==32); f7c=_f7(); dim_j=len(v16)+len(v17)
 return {"sched7_ok":sok,"br1_8192_ok":br,"f17_32768_ok":f17,"f15_gray32_ok":gok,"dim_joint":dim_j,
   "f7_exact_cnt":f7c,
   "all_kat_ok":int(sok==7 and br==1 and f17==1 and gok==1 and f7c==466944)}
def main():
 req=json.loads(sys.stdin.read()); sk=static_kat(); out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0))); sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()))
  s15=IV
  for r in range(15):s15=stp(s15,blk[r],K43[r])
  W=ex43(blk); sh=s15
  for r in range(15,43):sh=stp(sh,W[r],K43[r])
  hok=int(tuple((IV[j]+sh[j])&M32 for j in range(8))==c43(IV,blk))
  L,R=mk_s20(blk[:6]); L1=stp(L,blk[6],K43[20]); R1=stp(R,blk[6],K43[20])
  obs={"hoist43_ok":hok,"core20_ok":int(((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4])}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
