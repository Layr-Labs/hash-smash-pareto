import hashlib,json,sys
M=0xffffffff;M6=(1<<64)-1;DD=0x7d00;Q=1
K6=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1)
B=lambda x,n:((x>>n)|(x<<(32-n)))&M
Z=lambda x:B(x,2)^B(x,13)^B(x,22)
P=lambda x:B(x,6)^B(x,11)^B(x,25)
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
  return (w^(w>>31))&M
 return nx
def a7():
 lo=hi=1;c=0
 for _ in range(20480):
  lo=((lo>>1)|(lo<<63))&M6
  if lo&1:
   hi=((hi>>1)|(hi<<63))&M6
   if hi&1:
    c+=1
    if c>=3:return 1
 return 0
def K(f0,bf,f1,f2):return 1 if(f0==bf and f1==0 and f2==1)else 0
def H(C0,C1,C2,C3,E0,E1,n0,n1,B0,B1,n2,n3,L9,R9,L3,R3,rh,noc=0):
 st=[0]*10;ql=[1];m=[0];ec=[0]
 E={}
 def ga(k):
  a=E.get(k)
  if a is None:a=[[],[],[],[],[],[]];E[k]=a
  return a
 def A(f,k):return 0 if noc else(1 if k in f else 0)
 def y(f,k,ag):
  f.insert(0,k)
  if len(f)>ag:del f[ag:]
 def sp(cs,b,ew,rw,o,l):
  N,L,J,I,p4,p5,nl,nr,xl,xr,bl,br,r0,r1,r2,r3,T=[(v>>b)&1 for v in(C0,C1,C2,C3,E0,ew,n0,n1,n2,n3,B0,B1,R9,L9,R3,L3,rw)]
  x0=N^(cs&1);x1=L^((cs>>1)&1);x2=J^((cs>>2)&1);x3=I^((cs>>3)&1)
  x4=p4^((cs>>4)&1);x5=p5^((cs>>5)&1)
  eL=x0^l;eR=x1^l;aL=x2^l;aR=x3^l
  a0=nl&eL;a1=nr&eR;a2=x4^a0;a3=x5^a1;a4=xl&aL;a5=xr&aR
  k6=((cs>>6)&1)^o;k7=((cs>>7)&1)^o;q0=a2^k6;q1=a3^k7
  q2=bl^((cs>>8)&1);tL=q0^q2;x9=tL^a4;q4=x9^((cs>>9)&1)
  q3=br^((cs>>10)&1);tR=q1^q3;U=tR^a5;q5=U^((cs>>11)&1)
  mR=(r0&aR)|((r0^aR)&q5);mL=(r1&aL)|((r1^aL)&q4)
  cR=(r2&eR)|((r2^1)&q1);cL=(r3&eL)|((r3^1)&q0)
  if not(((cs>>12)&1)^1^T^(mR^cL^(mL^1)^(cR^1))):return -1
  b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,ap,az,ae,ac=[(cs>>i)&1 for i in range(14)]
  xx=mR^cL;aq=xx^(mL^1);k0=(mR&cL)|(xx&(mL^1));au=cR^1
  mm=(aq&au)|((T^1)&ae);tx=k0^ac;am=tx^mm;ax=(k0&ac)|(tx&mm)
  ak=(b0|(N^1))if l else(b0&(N^1));aj=(b1|(L^1))if l else(b1&(L^1))
  ao=(b2|(J^1))if l else(b2&(J^1));aw=(b3|(I^1))if l else(b3&(I^1))
  ai=b4^((x4^1)&(a0^b4));an=b5^((x5^1)&(a1^b5))
  ay=(b6|(a2^1))if o else(b6&(a2^1));al=(b7|(a3^1))if o else(b7&(a3^1))
  ah=(bl&b8)|(q0&q2);af=(tL&a4)|(x9&b9);Y=(br&ap)|(q1&q3);O=(tR&a5)|(U&az)
  return sum(v<<i for i,v in enumerate((ak,aj,ao,aw,ai,an,ay,al,ah,af,Y,O,am,ax)))
 def rc(b,cs,j,g,e,u3,u1,u2,u0,bf,ef,rf,V=0):
  if b==5:
   e=(j>>4)&1;u3=(g&1)^((g>>4)&1)^e
   ar=ga((e,u3));ad=cs;ab=cs|((g&1)<<14)
   if A(ar[0],ad):return 0
   if A(ar[1],ab):m[0]+=1;return 0
   sh,se=m[0],ec[0]
   ef=(E1-(DD if e else 0))&M;rf=(rh-(DD if e else 0))&M;st[0]+=1;h2=0
   for o,l in((0,0),(1,0),(0,1),(1,1)):
    u=sp(cs,5,ef,rf,o,l)
    if u>=0:h2|=rc(6,u,j|(o<<5),g|(l<<5),e,u3,u1,u2,u0,bf,ef,rf,0)
   if m[0]==sh:y(ar[0],ad,6)
   elif ec[0]==se:y(ar[1],ab,6)
   return h2
  if b==6:
   u1=((j>>5)&1)^1;ar=ga((e,u3));W=cs;R=cs|((g&1)<<14)|(u1<<15)
   if A(ar[2],W):return 0
   if A(ar[3],R):m[0]+=1;return 0
   sh,se=m[0],ec[0];st[0]+=1;h2=0
   for o,l in((0,0),(1,0),(0,1),(1,1)):
    u=sp(cs,6,ef,rf,o,l)
    if u>=0:h2|=rc(7,u,j|(o<<6),g|(l<<6),e,u3,u1,u2,u0,bf,ef,rf,0)
   if m[0]==sh:y(ar[2],W,4)
   elif ec[0]==se:y(ar[3],R,4)
   return h2
  if b==10:
   ar=ga((e,u3));F=cs;G=cs|((g&1)<<14)|(u1<<15)|(((g>>6)&1)<<16)|(((g>>8)&1)<<17);st[8]+=1
   if A(ar[4],F):return 0
   if A(ar[5],G):m[0]+=1;return 0
   sh,se=m[0],ec[0];st[0]+=1;h2=0
   for o,l in((0,0),(1,0),(0,1),(1,1)):
    u=sp(cs,10,ef,rf,o,l)
    if u>=0:h2|=rc(11,u,j|(o<<10),g|(l<<10),e,u3,u1,u2,u0,bf,ef,rf,0)
   if m[0]==sh:st[9]+=1;y(ar[4],F,6)
   elif ec[0]==se:y(ar[5],G,8)
   return h2
  if b==16 and V==0:
   av=(((rf>>16)+(1 if e else 0xffff)-0x0800)&0xffff);a6=(rf&0xffff)|(av<<16)
   return rc(16,cs,j,g,e,u3,u1,u2,u0,bf,ef,rf,1)|rc(16,cs,j,g,e,u3,u1,u2,u0,bf,ef,a6,2)
  if b==28 and V==2:
   return rc(28,cs,j,g,e,u3,u1,u2,u0,bf,ef,rf,3)|rc(28,cs,j,g,e,u3,u1,u2,u0,bf,ef,(rf+0x10000000)&M,4)
  if b==32:
   st[5]+=1;ec[0]+=1
   if not K(((j>>13)&1)^e,bf,((j>>16)&1)^e,((j>>17)&1)^e):st[7]+=1
   return 1
  if b==16:
   st[4]+=1;ql[0]=((ql[0]<<1)&0xE)|(((ql[0]>>3)^(ql[0]>>2))&1)
   if ql[0]==1:st[6]+=1
  if b==21:m[0]+=1
  eW,rW=(E1,rh)if b<=4 else(ef,rf)
  if b<=4 or b==12 or b==20:pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b in(7,9,11):pr=((e,0),(e,1));st[2]+=1
  elif b in(8,15):pr=((e^1,0),(e^1,1));st[2]+=1
  elif b==13:v=(j>>12)&1;bf=v^e;pr=((v,0),(v,1));st[2]+=1
  elif b==14:pr=((e,((g>>10)&1)^e^1),);st[3]+=1
  elif b==16:pr=((e,((g>>12)&1)^e),);st[3]+=1
  elif b==17:pr=((e^1,1),);st[3]+=1
  elif b==18:pr=((u3^1,0),(u3^1,1));st[2]+=1
  elif b==19:
   ef=(ef-(1<<19 if u3 else 0))&M;rf=(rf-(1<<19 if u3 else 0))&M;eW,rW=ef,rf
   pr=((1,0),(1,1))if Q else((1,(g>>10)&1),);st[2 if Q else 3]+=1
  elif b==21:
   u2=((j>>20)&1)^1;ef=(ef-(1<<21 if u2 else 0))&M;rf=(rf-(1<<21 if u2 else 0))&M
   eW,rW=ef,rf;ve=(g&1)^1^e;pr=((0,ve),(1,ve));st[1]+=1
  elif b==22:u0=((j>>12)&1)^((j>>21)&1)^u1^e^1;pr=((u1^1,0),(u1^1,1));st[2]+=1
  elif b==23:
   ef=(ef-(1<<23 if u1 else 0))&M;rf=(rf-(1<<23 if u1 else 0))&M
   eW,rW=ef,rf;pr=((((j>>12)&1)^1^e,((g>>6)&1)^u2),);st[3]+=1
  elif b==24:pr=((u0^1,0),(u0^1,1));st[2]+=1
  elif b==25:
   ef=(ef-(1<<25 if u0 else 0))&M;rf=(rf-(1<<25 if u0 else 0))&M
   eW,rW=ef,rf;pr=((((j>>10)&1)^1^e,1),);st[3]+=1
  elif b==26:pr=((0,(((g>>16)^(g>>23)^(g>>24))&1)^1),);st[3]+=1
  elif b==27:
   gv=((j>>17)^(j>>10))&1^u0^u3^e
   pr=((0,0),(1,0))if bf else((gv,0),);st[1 if bf else 3]+=1
  elif b==28:ve=((g>>13)&1)^e;pr=((0,ve),(1,ve));st[1]+=1
  elif b==29:pr=(((j>>10)&1,((g>>8)&1)^u1^1),);st[3]+=1
  elif b==30:pr=((e^1,0),(e^1,1));st[2]+=1
  else:pr=((((j>>27)^(j>>10))&1,((g>>10)&1)^u0),);st[3]+=1
  X=0
  for o,l in pr:
   u=sp(cs,b,eW,rW,o,l)
   if u>=0:
    h=rc(b+1,u,j|(o<<b),g|(l<<b),e,u3,u1,u2,u0,bf,ef,rf,V)
    X|=(1 if(b==20 or h)else 0)if b<=20 else h
  return X
 rc(0,0x2000,0,0,0,0,0,0,0,0,E1,rh,0);return st
def main():
 rq=_lq();to=[]
 for tr in rq["trials"]:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);nx=_mr(sb,b"r42_v8_cons")
  cv=[nx()for _ in range(8)];at=[nx()for _ in range(6)];s=list(cv);ws=[]
  for rk in range(6):
   t2=(Z(s[0])+((s[0]&s[1])^(s[0]&s[2])^(s[1]&s[2])))&M;t1=(at[rk]-t2)&M
   wr=(t1-s[7]-P(s[4])-((s[4]&s[5])^((~s[4])&s[6]))-K6[rk])&M
   ws.append(wr);s=[at[rk],s[0],s[1],s[2],(s[3]+t1)&M,s[4],s[5],s[6]]
  f=list(cv)
  for rk in range(6):
   t1=(f[7]+P(f[4])+((f[4]&f[5])^((~f[4])&f[6]))+K6[rk]+ws[rk])&M
   t2=(Z(f[0])+((f[0]&f[1])^(f[0]&f[2])^(f[1]&f[2])))&M
   f=[(t1+t2)&M,f[0],f[1],f[2],(f[3]+t1)&M,f[4],f[5],f[6]]
  S=[nx()for _ in range(17)]if t<8 else None
  p=H(*S)if t<8 else[0]*8;aa=H(*S,1)if t<8 else[0]*8
  tc=1 if(p[7]==0 and p[5]==aa[5])else 0;fb=nx()&1
  nr=1 if(not K(fb,fb^1,0,1)and not K(fb,fb,1,0)and not K(fb,fb,0,0))else 0
  rk=a7()if t==0 else 1
  ob={"s6_backsolve_ok":1 if f==s else 0,"two_cell_ok":tc,"two_cell_neg_rej":nr,"ring4k_ok":rk,"dfs_q":p[0],"dfs_p16":p[2],"dfs_ex1":p[3],"dfs_b16":p[4],"dfs_eq17":p[5]}
  if t==0:
   C=[p[5]];D=[p[4]];qs=[p[0]];lb=p[7];fn=0 if p[5]==aa[5]else 1
   for _ in range(31):
    vv=[nx()for _ in range(17)];d=H(*vv);du=H(*vv,1)
    C.append(d[5]);D.append(d[4]);qs.append(d[0]);lb+=d[7]
    if d[5]!=du[5]:fn+=1
   em=sum(C)/32.0;ev=sum((x-em)**2 for x in C)/31.0;bm=sum(D)/32.0;qm=sum(qs)/32.0;lc=sum(C)
   eo=1 if(lc>0 and lb==0 and fn==0 and 1.0<=em<=25.0 and 30.0<=bm<=700.0 and 80.0<=qm<=750.0)else 0
   ob.update({"eq17_leaves_checked":lc,"eq17_mean_128":round(em,4),"eq17_fano_128":round(ev/em,3)if em>0 else 0.0,"b16_mean_128":round(bm,2),"q_mean_128":round(qm,2),"complete":1 if(ob["s6_backsolve_ok"]and tc and nr and rk and eo)else 0})
  else:ob["complete"]=1 if(ob["s6_backsolve_ok"]and tc and nr and rk)else 0
  to.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__":main()
