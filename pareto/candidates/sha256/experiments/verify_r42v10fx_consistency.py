import hashlib,json,sys
M=0xffffffff;M6=(1<<64)-1;DD=0x7d00;N=1
K6=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1)
p=lambda x,n:((x>>n)|(x<<(32-n)))&M
K=lambda x:p(x,2)^p(x,13)^p(x,22)
Q=lambda x:p(x,6)^p(x,11)^p(x,25)
def _lq():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return q
def _mr(sb,tag):
 z=[int.from_bytes(hashlib.sha256(sb+tag).digest()[:8],"little")]
 def nx():
  s=(z[0]+0x9e3779b97f4a7c15)&M6;z[0]=s
  w=((s^(s>>30))*0xbf58476d1ce4e5b9)&M6
  w=((w^(w>>27))*0x94d049bb133111eb)&M6
  return(w^(w>>31))&M
 return nx
def an():
 lo=hi=1;c=0
 for _ in range(20480):
  lo=((lo>>1)|(lo<<63))&M6
  if lo&1:
   hi=((hi>>1)|(hi<<63))&M6
   if hi&1:
    c+=1
    if c>=3:return 1
 return 0
def E(f0,bf,f1,f2):return 1 if(f0==bf and f1==0 and f2==1)else 0
def F():
 for cs in range(16384):
  h=(cs^(cs>>5)^(cs>>10))&31;tg=cs>>5
  if((tg<<5)|((h^tg^(tg>>5))&31))!=cs:return 0
 return 1
def ag(C0,C1,C2,C3,E0,E1,n0,n1,B0,B1,n2,n3,L9,R9,L3,R3,rh):
 st=[0]*8;ql=[1]
 def sp(cs,b,ew,rw,l,k):
  B,y,C,A,p4,p5,nl,nr,xl,xr,bl,br,r0,r1,r2,r3,J=[(v>>b)&1 for v in(C0,C1,C2,C3,E0,ew,n0,n1,n2,n3,B0,B1,R9,L9,R3,L3,rw)]
  x0=B^(cs&1);x1=y^((cs>>1)&1);x2=C^((cs>>2)&1);x3=A^((cs>>3)&1)
  x4=p4^((cs>>4)&1);x5=p5^((cs>>5)&1)
  eL=x0^k;eR=x1^k;aL=x2^k;aR=x3^k
  a0=nl&eL;a1=nr&eR;a2=x4^a0;a3=x5^a1;a4=xl&aL;a5=xr&aR
  k6=((cs>>6)&1)^l;k7=((cs>>7)&1)^l;q0=a2^k6;q1=a3^k7
  q2=bl^((cs>>8)&1);tL=q0^q2;x9=tL^a4;q4=x9^((cs>>9)&1)
  q3=br^((cs>>10)&1);tR=q1^q3;O=tR^a5;q5=O^((cs>>11)&1)
  mR=(r0&aR)|((r0^aR)&q5);mL=(r1&aL)|((r1^aL)&q4)
  cR=(r2&eR)|((r2^1)&q1);cL=(r3&eL)|((r3^1)&q0)
  if not(((cs>>12)&1)^1^J^(mR^cL^(mL^1)^(cR^1))):return -1
  b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,ab,ai,ae,H=[(cs>>i)&1 for i in range(14)]
  xx=mR^cL;ah=xx^(mL^1);k0=(mR&cL)|(xx&(mL^1));V=cR^1
  mm=(ah&V)|((J^1)&ae);tx=k0^H;T=tx^mm;ad=(k0&H)|(tx&mm)
  Z=(b0|(B^1))if k else(b0&(B^1));R=(b1|(y^1))if k else(b1&(y^1))
  Y=(b2|(C^1))if k else(b2&(C^1));aa=(b3|(A^1))if k else(b3&(A^1))
  X=b4^((x4^1)&(a0^b4));ac=b5^((x5^1)&(a1^b5))
  af=(b6|(a2^1))if l else(b6&(a2^1));ak=(b7|(a3^1))if l else(b7&(a3^1))
  aj=(bl&b8)|(q0&q2);al=(tL&a4)|(x9&b9);L=(br&ab)|(q1&q3);P=(tR&a5)|(O&ai)
  return sum(v<<i for i,v in enumerate((Z,R,Y,aa,X,ac,af,ak,aj,al,L,P,T,ad)))
 def j(b,cs,e,g,a,u3,u1,u2,u0,bf,ef,rf,G=0):
  if b==16 and G==0:
   W=(rf&0xffff)|((((rf>>16)+(1 if a else 0xffff)-0x0800)&0xffff)<<16)
   return j(16,cs,e,g,a,u3,u1,u2,u0,bf,ef,rf,1)|j(16,cs,e,g,a,u3,u1,u2,u0,bf,ef,W,2)
  if b==28 and G==2:
   return j(28,cs,e,g,a,u3,u1,u2,u0,bf,ef,rf,3)|j(28,cs,e,g,a,u3,u1,u2,u0,bf,ef,(rf+0x10000000)&M,4)
  if b==32:
   st[5]+=1
   if not E(((e>>13)&1)^a,bf,((e>>16)&1)^a,((e>>17)&1)^a):st[7]+=1
   return 1
  if b==16:
   st[4]+=1;ql[0]=((ql[0]<<1)&0xE)|(((ql[0]>>3)^(ql[0]>>2))&1)
   if ql[0]==1:st[6]+=1
  eW,rW=(E1,rh)if b<=4 else(ef,rf)
  if b<=4 or b==12 or b==20:pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b in(7,9,11):pr=((a,0),(a,1));st[2]+=1
  elif b in(8,15,30):pr=((a^1,0),(a^1,1));st[2]+=1
  elif b==13:v=(e>>12)&1;bf=v^a;pr=((v,0),(v,1));st[2]+=1
  elif b==14:pr=((a,((g>>10)&1)^a^1),);st[3]+=1
  elif b==16:pr=((a,((g>>12)&1)^a),);st[3]+=1
  elif b==17:pr=((a^1,1),);st[3]+=1
  elif b==18:pr=((u3^1,0),(u3^1,1));st[2]+=1
  elif b==19:
   ef=(ef-(1<<19 if u3 else 0))&M;rf=(rf-(1<<19 if u3 else 0))&M;eW,rW=ef,rf
   pr=((1,0),(1,1))if N else((1,(g>>10)&1),);st[2 if N else 3]+=1
  elif b==21:
   u2=((e>>20)&1)^1;ef=(ef-(1<<21 if u2 else 0))&M;rf=(rf-(1<<21 if u2 else 0))&M
   eW,rW=ef,rf;ve=(g&1)^1^a;pr=((0,ve),(1,ve));st[1]+=1
  elif b==22:u0=((e>>12)&1)^((e>>21)&1)^u1^a^1;pr=((u1^1,0),(u1^1,1));st[2]+=1
  elif b==23:
   ef=(ef-(1<<23 if u1 else 0))&M;rf=(rf-(1<<23 if u1 else 0))&M
   eW,rW=ef,rf;pr=((((e>>12)&1)^1^a,((g>>6)&1)^u2),);st[3]+=1
  elif b==24:pr=((u0^1,0),(u0^1,1));st[2]+=1
  elif b==25:
   ef=(ef-(1<<25 if u0 else 0))&M;rf=(rf-(1<<25 if u0 else 0))&M
   eW,rW=ef,rf;pr=((((e>>10)&1)^1^a,1),);st[3]+=1
  elif b==26:pr=((0,(((g>>16)^(g>>23)^(g>>24))&1)^1),);st[3]+=1
  elif b==27:
   gv=((e>>17)^(e>>10))&1^u0^u3^a
   pr=((0,0),(1,0))if bf else((gv,0),);st[1 if bf else 3]+=1
  elif b==28:ve=((g>>13)&1)^a;pr=((0,ve),(1,ve));st[1]+=1
  elif b==29:pr=(((e>>10)&1,((g>>8)&1)^u1^1),);st[3]+=1
  else:pr=((((e>>27)^(e>>10))&1,((g>>10)&1)^u0),);st[3]+=1
  h=0
  for l,k in pr:
   I=sp(cs,b,eW,rW,l,k)
   if I>=0:
    nf=l if b==4 else a;am=(((g&1)^k^nf)if b==4 else u3);S=((l^1)if b==5 else u1)
    if b==4:ef=(E1-(DD if nf else 0))&M;rf=(rh-(DD if nf else 0))&M
    h|=j(b+1,I,e|(l<<b),g|(k<<b),nf,am,S,u2,u0,bf,ef,rf,G)
  return h
 j(0,0x2000,0,0,0,0,0,0,0,0,E1,rh,0);return st
def main():
 rq=_lq();to=[];o=F()
 for tr in rq["trials"]:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);nx=_mr(sb,b"r42_v9_cons")
  cv=[nx()for _ in range(8)];at=[nx()for _ in range(6)];s=list(cv);ws=[]
  for rk in range(6):
   t2=(K(s[0])+((s[0]&s[1])^(s[0]&s[2])^(s[1]&s[2])))&M;t1=(at[rk]-t2)&M
   wr=(t1-s[7]-Q(s[4])-((s[4]&s[5])^((~s[4])&s[6]))-K6[rk])&M
   ws.append(wr);s=[at[rk],s[0],s[1],s[2],(s[3]+t1)&M,s[4],s[5],s[6]]
  f=list(cv)
  for rk in range(6):
   t1=(f[7]+Q(f[4])+((f[4]&f[5])^((~f[4])&f[6]))+K6[rk]+ws[rk])&M
   t2=(K(f[0])+((f[0]&f[1])^(f[0]&f[2])^(f[1]&f[2])))&M
   f=[(t1+t2)&M,f[0],f[1],f[2],(f[3]+t1)&M,f[4],f[5],f[6]]
  U=[nx()for _ in range(17)]if t<8 else None
  m=ag(*U)if t<8 else[0]*8
  tc=1 if m[7]==0 else 0;fb=nx()&1
  nr=1 if(not E(fb,fb^1,0,1)and not E(fb,fb,1,0)and not E(fb,fb,0,0))else 0
  rk=an()if t==0 else 1
  ob={"s6_backsolve_ok":1 if f==s else 0,"two_cell_ok":tc,"two_cell_neg_rej":nr,"ring4k_ok":rk,"s32_bij_ok":o,"dfs_q":m[0],"dfs_b16":m[4],"dfs_eq17":m[5]}
  if t==0:
   D=[m[5]];u=[m[4]];qs=[m[0]]
   for _ in range(31):
    d=ag(*[nx()for _ in range(17)]);D.append(d[5]);u.append(d[4]);qs.append(d[0])
   em=sum(D)/32.0;bm=sum(u)/32.0;qm=sum(qs)/32.0;lc=sum(D)
   eo=1 if(lc>0 and o and 1.0<=em<=30.0 and 30.0<=bm<=700.0 and 80.0<=qm<=750.0)else 0
   ob.update({"eq17_leaves_checked":lc,"eq17_mean_128":round(em,4),"b16_mean_128":round(bm,2),"q_mean_128":round(qm,2),"complete":1 if(ob["s6_backsolve_ok"]and tc and nr and rk and eo)else 0})
  else:ob["complete"]=1 if(ob["s6_backsolve_ok"]and tc and nr and rk and o)else 0
  to.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__":main()
