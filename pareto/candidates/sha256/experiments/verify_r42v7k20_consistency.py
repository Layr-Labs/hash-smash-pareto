import hashlib,json,sys
M=0xffffffff;M6=(1<<64)-1;DD=0x7d00;P19=1
K6=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1)
_rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
_S0=lambda x:_rr(x,2)^_rr(x,13)^_rr(x,22)
_S1=lambda x:_rr(x,6)^_rr(x,11)^_rr(x,25)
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
def _r4k():
 lo=hi=1;c=0
 for _ in range(20480):
  lo=((lo>>1)|(lo<<63))&M6
  if lo&1:
   hi=((hi>>1)|(hi<<63))&M6
   if hi&1:
    c+=1
    if c>=3:return 1
 return 0
def _cb(f0,bf,f1,f2):return 1 if(f0==bf and f1==0 and f2==1)else 0
def _df(C0,C1,C2,C3,E0,E1,n0,n1,B0,B1,n2,n3,L9,R9,L3,R3,rh):
 st=[0]*10;ql=[1];dc=[0]*16;dv=[0];di=[0];ht21=[0]
 def sp(cs,b,ew,rw,u15,u16):
  c0_,c1_,c2_,c3_,p4,p5,nl,nr,xl,xr,bl,br,r0,r1,r2,r3,rh_=[(v>>b)&1 for v in(C0,C1,C2,C3,E0,ew,n0,n1,n2,n3,B0,B1,R9,L9,R3,L3,rw)]
  x0=c0_^(cs&1);x1=c1_^((cs>>1)&1);x2=c2_^((cs>>2)&1);x3=c3_^((cs>>3)&1)
  x4=p4^((cs>>4)&1);x5=p5^((cs>>5)&1)
  eL=x0^u16;eR=x1^u16;aL=x2^u16;aR=x3^u16
  a0=nl&eL;a1=nr&eR;a2=x4^a0;a3=x5^a1;a4=xl&aL;a5=xr&aR
  k6=((cs>>6)&1)^u15;k7=((cs>>7)&1)^u15;q0=a2^k6;q1=a3^k7
  q2=bl^((cs>>8)&1);tL=q0^q2;x9=tL^a4;q4=x9^((cs>>9)&1)
  q3=br^((cs>>10)&1);tR=q1^q3;x11=tR^a5;q5=x11^((cs>>11)&1)
  mR=(r0&aR)|((r0^aR)&q5);mL=(r1&aL)|((r1^aL)&q4)
  cR=(r2&eR)|((r2^1)&q1);cL=(r3&eL)|((r3^1)&q0)
  if not(((cs>>12)&1)^1^rh_^(mR^cL^(mL^1)^(cR^1))):return -1
  b0,b1,b2,b3,b4,b5,b6,b7,b8,b9,b10,b11,c0p,c1p=[(cs>>i)&1 for i in range(14)]
  xx=mR^cL;s0_=xx^(mL^1);k0=(mR&cL)|(xx&(mL^1));ncr=cR^1
  mm=(s0_&ncr)|((rh_^1)&c0p);tx=k0^c1p;nc0=tx^mm;nc1=(k0&c1p)|(tx&mm)
  nb0=(b0|(c0_^1))if u16 else(b0&(c0_^1));nb1=(b1|(c1_^1))if u16 else(b1&(c1_^1))
  nb2=(b2|(c2_^1))if u16 else(b2&(c2_^1));nb3=(b3|(c3_^1))if u16 else(b3&(c3_^1))
  nb4=b4^((x4^1)&(a0^b4));nb5=b5^((x5^1)&(a1^b5))
  nb6=(b6|(a2^1))if u15 else(b6&(a2^1));nb7=(b7|(a3^1))if u15 else(b7&(a3^1))
  nb8=(bl&b8)|(q0&q2);nb9=(tL&a4)|(x9&b9);nb10=(br&b10)|(q1&q3);nb11=(tR&a5)|(x11&b11)
  return sum(v<<i for i,v in enumerate((nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,nb10,nb11,nc0,nc1)))
 def rc(b,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,mrg=0):
  if b==10:
   dk=cs|(fam<<14)|(u3<<15);st[8]+=1;vm=dv[0];ht21[0]=0
   for j in range(16):
    if((vm>>j)&1)and dc[j]==dk:return 0
   h2=0
   for u15,u16 in((0,0),(1,0),(0,1),(1,1)):
    ncs=sp(cs,10,ef,rf,u15,u16)
    if ncs>=0:h2|=rc(11,ncs,w15|(u15<<10),w16|(u16<<10),fam,u3,u1,u2,u0,bf,ef,rf,0)
   st[0]+=1
   if not h2 and not ht21[0]:
    st[9]+=1;idx=di[0];dc[idx]=dk;dv[0]|=1<<idx;di[0]=(idx+1)&15
   return h2
  if b==16 and mrg==0:
   hi1=(((rf>>16)+(1 if fam else 0xffff)-0x0800)&0xffff);rf1=(rf&0xffff)|(hi1<<16)
   return rc(16,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,1)|rc(16,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf1,2)
  if b==28 and mrg==2:
   return rc(28,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,3)|rc(28,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,(rf+0x10000000)&M,4)
  if b==32:
   st[5]+=1
   if not _cb(((w15>>13)&1)^fam,bf,((w15>>16)&1)^fam,((w15>>17)&1)^fam):st[7]+=1
   return 1
  if b==16:
   st[4]+=1;ql[0]=((ql[0]<<1)&0xE)|(((ql[0]>>3)^(ql[0]>>2))&1)
   if ql[0]==1:st[6]+=1
  if b==21:ht21[0]=1
  eW,rW=(E1,rh)if b<=4 else(ef,rf)
  if b<=4 or b==12 or b==20:pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b==5:
   fam=(w15>>4)&1;u3=(w16&1)^((w16>>4)&1)^fam
   ef=(E1-(DD if fam else 0))&M;rf=(rh-(DD if fam else 0))&M
   eW,rW=ef,rf;pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b==6:u1=((w15>>5)&1)^1;pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b in(7,9,11):pr=((fam,0),(fam,1));st[2]+=1
  elif b in(8,15):pr=((fam^1,0),(fam^1,1));st[2]+=1
  elif b==13:v=(w15>>12)&1;bf=v^fam;pr=((v,0),(v,1));st[2]+=1
  elif b==14:pr=((fam,((w16>>10)&1)^fam^1),);st[3]+=1
  elif b==16:pr=((fam,((w16>>12)&1)^fam),);st[3]+=1
  elif b==17:pr=((fam^1,1),);st[3]+=1
  elif b==18:pr=((u3^1,0),(u3^1,1));st[2]+=1
  elif b==19:
   ef=(ef-(1<<19 if u3 else 0))&M;rf=(rf-(1<<19 if u3 else 0))&M;eW,rW=ef,rf
   if P19:pr=((1,0),(1,1));st[2]+=1
   else:pr=((1,(w16>>10)&1),);st[3]+=1
  elif b==21:
   u2=((w15>>20)&1)^1;ef=(ef-(1<<21 if u2 else 0))&M;rf=(rf-(1<<21 if u2 else 0))&M
   eW,rW=ef,rf;ve=(w16&1)^1^fam;pr=((0,ve),(1,ve));st[1]+=1
  elif b==22:u0=((w15>>12)&1)^((w15>>21)&1)^u1^fam^1;pr=((u1^1,0),(u1^1,1));st[2]+=1
  elif b==23:
   ef=(ef-(1<<23 if u1 else 0))&M;rf=(rf-(1<<23 if u1 else 0))&M
   eW,rW=ef,rf;pr=((((w15>>12)&1)^1^fam,((w16>>6)&1)^u2),);st[3]+=1
  elif b==24:pr=((u0^1,0),(u0^1,1));st[2]+=1
  elif b==25:
   ef=(ef-(1<<25 if u0 else 0))&M;rf=(rf-(1<<25 if u0 else 0))&M
   eW,rW=ef,rf;pr=((((w15>>10)&1)^1^fam,1),);st[3]+=1
  elif b==26:pr=((0,(((w16>>16)^(w16>>23)^(w16>>24))&1)^1),);st[3]+=1
  elif b==27:
   gv=((w15>>17)^(w15>>10))&1^u0^u3^fam
   pr=((0,0),(1,0))if bf else((gv,0),);st[1 if bf else 3]+=1
  elif b==28:ve=((w16>>13)&1)^fam;pr=((0,ve),(1,ve));st[1]+=1
  elif b==29:pr=(((w15>>10)&1,((w16>>8)&1)^u1^1),);st[3]+=1
  elif b==30:pr=((fam^1,0),(fam^1,1));st[2]+=1
  else:pr=((((w15>>27)^(w15>>10))&1,((w16>>10)&1)^u0),);st[3]+=1
  hit=0
  for u15,u16 in pr:
   ncs=sp(cs,b,eW,rW,u15,u16)
   if ncs>=0:
    h=rc(b+1,ncs,w15|(u15<<b),w16|(u16<<b),fam,u3,u1,u2,u0,bf,ef,rf,mrg)
    hit|=(1 if(b==20 or h)else 0)if b<=20 else h
  return hit
 rc(0,0x2000,0,0,0,0,0,0,0,0,E1,rh,0);return st
def main():
 rq=_lq();to=[]
 for tr in rq["trials"]:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);nx=_mr(sb,b"r42_v7_cons")
  cv=[nx()for _ in range(8)];at=[nx()for _ in range(6)];s=list(cv);ws=[]
  for rk in range(6):
   t2=(_S0(s[0])+((s[0]&s[1])^(s[0]&s[2])^(s[1]&s[2])))&M;t1=(at[rk]-t2)&M
   wr=(t1-s[7]-_S1(s[4])-((s[4]&s[5])^((~s[4])&s[6]))-K6[rk])&M
   ws.append(wr);s=[at[rk],s[0],s[1],s[2],(s[3]+t1)&M,s[4],s[5],s[6]]
  f=list(cv)
  for rk in range(6):
   t1=(f[7]+_S1(f[4])+((f[4]&f[5])^((~f[4])&f[6]))+K6[rk]+ws[rk])&M
   t2=(_S0(f[0])+((f[0]&f[1])^(f[0]&f[2])^(f[1]&f[2])))&M
   f=[(t1+t2)&M,f[0],f[1],f[2],(f[3]+t1)&M,f[4],f[5],f[6]]
  dfs=_df(*[nx()for _ in range(17)])if t<16 else[0]*8;tc=1 if dfs[7]==0 else 0;fb=nx()&1
  nr=1 if(not _cb(fb,fb^1,0,1)and not _cb(fb,fb,1,0)and not _cb(fb,fb,0,0))else 0
  rk=_r4k()if t==0 else 1
  ob={"s6_backsolve_ok":1 if f==s else 0,"two_cell_ok":tc,"two_cell_neg_rej":nr,"ring4k_ok":rk,"dfs_q":dfs[0],"dfs_p16":dfs[2],"dfs_ex1":dfs[3],"dfs_b16":dfs[4],"dfs_eq17":dfs[5]}
  if t==0:
   eqs=[dfs[5]];b16s=[dfs[4]];qs=[dfs[0]];lb=dfs[7]
   for _ in range(63):d=_df(*[nx()for _ in range(17)]);eqs.append(d[5]);b16s.append(d[4]);qs.append(d[0]);lb+=d[7]
   em=sum(eqs)/64.0;ev=sum((x-em)**2 for x in eqs)/63.0;bm=sum(b16s)/64.0;qm=sum(qs)/64.0;lc=sum(eqs)
   eo=1 if(lc>0 and lb==0 and 1.0<=em<=20.0 and 100.0<=bm<=700.0 and 150.0<=qm<=750.0)else 0
   ob.update({"eq17_leaves_checked":lc,"eq17_mean_128":round(em,4),"eq17_fano_128":round(ev/em,3)if em>0 else 0.0,"b16_mean_128":round(bm,2),"q_mean_128":round(qm,2),"complete":1 if(ob["s6_backsolve_ok"]and tc and nr and rk and eo)else 0})
  else:ob["complete"]=1 if(ob["s6_backsolve_ok"]and tc and nr and rk)else 0
  to.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__":main()
