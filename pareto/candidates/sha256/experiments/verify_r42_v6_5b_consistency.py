import hashlib,json,sys
M=0xffffffff
DD=0x7d00
K6=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1)
_rotr=lambda x,n:((x>>n)|(x<<(32-n)))&M
_S0=lambda x:_rotr(x,2)^_rotr(x,13)^_rotr(x,22)
_S1=lambda x:_rotr(x,6)^_rotr(x,11)^_rotr(x,25)
def _lq():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return q
def _mr(sb,tag):
 z=[int.from_bytes(hashlib.sha256(sb+tag).digest()[:8],"little")]
 def nx():
  s=(z[0]+0x9e3779b97f4a7c15)&0xffffffffffffffff;z[0]=s
  w=((s^(s>>30))*0xbf58476d1ce4e5b9)&0xffffffffffffffff
  w=((w^(w>>27))*0x94d049bb133111eb)&0xffffffffffffffff
  return (w^(w>>31))&M
 return nx
def _r4k():
 lo=hi=1;cnt=0
 for _ in range(4096*5):
  lo=((lo>>1)|(lo<<63))&0xffffffffffffffff
  if lo&1:
   hi=((hi>>1)|(hi<<63))&0xffffffffffffffff
   if hi&1:
    cnt+=1
    if cnt>=3:cnt=3;break
 return 1 if cnt==3 else 0
def _cb(f0,bf,f1,f2):
 return 1 if (f0==bf and f1!=f2) else 0
def _df(C0,C1,C2,C3,E0,E1,n0,n1,B0,B1,n2,n3,L9,R9,L3,R3,rh):
 st=[0]*10;ql=[1];dc=[0]*16;dv=[0];di=[0];ht21=[0]
 def sp(cs,b,ew,rw,u15,u16):
  cEL=(C0>>b)&1;cER=(C1>>b)&1;cAL=(C2>>b)&1;cAR=(C3>>b)&1
  p4=(E0>>b)&1;p5=(ew>>b)&1;nl=(n0>>b)&1;nr=(n1>>b)&1
  xl=(n2>>b)&1;xr=(n3>>b)&1;bl=(B0>>b)&1;br=(B1>>b)&1
  r0=(R9>>b)&1;r1=(L9>>b)&1;r2=(R3>>b)&1;r3=(L3>>b)&1;rh_=(rw>>b)&1
  x0=cEL^(cs&1);x1=cER^((cs>>1)&1);x2=cAL^((cs>>2)&1);x3=cAR^((cs>>3)&1)
  x4=p4^((cs>>4)&1);x5=p5^((cs>>5)&1)
  eL=x0^u16;eR=x1^u16;aL=x2^u16;aR=x3^u16
  a0=nl&eL;a1=nr&eR;a2=x4^a0;a3=x5^a1;a4=xl&aL;a5=xr&aR
  k6=((cs>>6)&1)^u15;k7=((cs>>7)&1)^u15;q0=a2^k6;q1=a3^k7
  q2=bl^((cs>>8)&1);tL=q0^q2;x9=tL^a4;q4=x9^((cs>>9)&1)
  q3=br^((cs>>10)&1);tR=q1^q3;x11=tR^a5;q5=x11^((cs>>11)&1)
  mR=(r0&aR)|((r0^aR)&q5);mL=(r1&aL)|((r1^aL)&q4)
  cR=(r2&eR)|((r2^1)&q1);cL=(r3&eL)|((r3^1)&q0)
  if not (((cs>>12)&1)^1^rh_^(mR^cL^(mL^1)^(cR^1))):return -1
  b0=cs&1;b1=(cs>>1)&1;b2=(cs>>2)&1;b3=(cs>>3)&1;b4=(cs>>4)&1;b5=(cs>>5)&1
  b6=(cs>>6)&1;b7=(cs>>7)&1;b8=(cs>>8)&1;b9=(cs>>9)&1;b10=(cs>>10)&1;b11=(cs>>11)&1
  c0p=(cs>>12)&1;c1p=(cs>>13)&1
  xx=mR^cL;s0_=xx^(mL^1);k0=(mR&cL)|(xx&(mL^1));ncr=cR^1
  mm=(s0_&ncr)|((rh_^1)&c0p);tx=k0^c1p;nc0=tx^mm;nc1=(k0&c1p)|(tx&mm)
  nb0=(b0|(cEL^1)) if u16 else (b0&(cEL^1));nb1=(b1|(cER^1)) if u16 else (b1&(cER^1))
  nb2=(b2|(cAL^1)) if u16 else (b2&(cAL^1));nb3=(b3|(cAR^1)) if u16 else (b3&(cAR^1))
  nb4=b4^((x4^1)&(a0^b4));nb5=b5^((x5^1)&(a1^b5))
  nb6=(b6|(a2^1)) if u15 else (b6&(a2^1));nb7=(b7|(a3^1)) if u15 else (b7&(a3^1))
  nb8=(bl&b8)|(q0&q2);nb9=(tL&a4)|(x9&b9);nb10=(br&b10)|(q1&q3);nb11=(tR&a5)|(x11&b11)
  return nb0|(nb1<<1)|(nb2<<2)|(nb3<<3)|(nb4<<4)|(nb5<<5)|(nb6<<6)|(nb7<<7)|(nb8<<8)|(nb9<<9)|(nb10<<10)|(nb11<<11)|(nc0<<12)|(nc1<<13)
 def rc(b,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,mrg=0):
  if b==10:
   dk=cs|(fam<<14)|(u3<<15);st[8]+=1;vm=dv[0];ht21[0]=0
   for j in range(16):
    if ((vm>>j)&1) and dc[j]==dk:return 0
   h2=0
   for u15,u16 in ((0,0),(1,0),(0,1),(1,1)):
    ncs=sp(cs,10,ef,rf,u15,u16)
    if ncs>=0:h2|=rc(11,ncs,w15|(u15<<10),w16|(u16<<10),fam,u3,u1,u2,u0,bf,ef,rf,0)
   st[0]+=1
   if not h2 and not ht21[0]:
    st[9]+=1;idx=di[0];dc[idx]=dk;dv[0]|=1<<idx;di[0]=(idx+1)&15
   return h2
  if b==16 and mrg==0:
   hi1=(((rf>>16)+(1 if fam else 0xffff)-0x0800)&0xffff);rf1=(rf&0xffff)|(hi1<<16)
   h=rc(16,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,1)
   h|=rc(16,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf1,2)
   return h
  if b==28 and mrg==2:
   h=rc(28,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,rf,3)
   h|=rc(28,cs,w15,w16,fam,u3,u1,u2,u0,bf,ef,(rf+0x10000000)&M,4)
   return h
  if b==32:
   st[5]+=1
   if not _cb(((w15>>13)&1)^fam,bf,((w15>>16)&1)^fam,((w15>>17)&1)^fam):st[7]+=1
   return 1
  if b==16:
   st[4]+=1;ql[0]=((ql[0]<<1)&0xE)|(((ql[0]>>3)^(ql[0]>>2))&1)
   if ql[0]==1:st[6]+=1
  if b==21:ht21[0]=1
  eW,rW=(E1,rh) if b<=4 else (ef,rf)
  if b<=4 or b==12 or b==20:pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b==5:
   fam=(w15>>4)&1;u3=(w16&1)^((w16>>4)&1)^fam
   ef=(E1-(DD if fam else 0))&M;rf=(rh-(DD if fam else 0))&M
   eW,rW=ef,rf;pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b==6:u1=((w15>>5)&1)^1;pr=((0,0),(1,0),(0,1),(1,1));st[0]+=1
  elif b in (7,9,11):pr=((fam,0),(fam,1));st[2]+=1
  elif b in (8,15):pr=((fam^1,0),(fam^1,1));st[2]+=1
  elif b==13:v=(w15>>12)&1;bf=v^fam;pr=((v,0),(v,1));st[2]+=1
  elif b==14:pr=((fam,((w16>>10)&1)^fam^1),);st[3]+=1
  elif b==16:ve=((w16>>12)&1)^fam;pr=((0,ve),(1,ve));st[1]+=1
  elif b==17:pr=((((w15>>16)&1)^1,1),);st[3]+=1
  elif b==18:pr=((u3^1,0),(u3^1,1));st[2]+=1
  elif b==19:
   ef=(ef-(1<<19 if u3 else 0))&M;rf=(rf-(1<<19 if u3 else 0))&M
   eW,rW=ef,rf;pr=((1,(w16>>10)&1),);st[3]+=1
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
   pr=((0,0),(1,0)) if bf else ((gv,0),);st[1 if bf else 3]+=1
  elif b==28:ve=((w16>>13)&1)^fam;pr=((0,ve),(1,ve));st[1]+=1
  elif b==29:pr=(((w15>>10)&1,((w16>>8)&1)^u1^1),);st[3]+=1
  elif b==30:pr=((fam^1,0),(fam^1,1));st[2]+=1
  else:pr=((((w15>>27)^(w15>>10))&1,((w16>>10)&1)^u0),);st[3]+=1
  hit=0
  for u15,u16 in pr:
   ncs=sp(cs,b,eW,rW,u15,u16)
   if ncs>=0:
    h=rc(b+1,ncs,w15|(u15<<b),w16|(u16<<b),fam,u3,u1,u2,u0,bf,ef,rf,mrg)
    hit|=(1 if (b==20 or h) else 0) if b<=20 else h
  return hit
 rc(0,0x2000,0,0,0,0,0,0,0,0,E1,rh,0)
 return st
def main():
 rq=_lq();to=[]
 for tr in rq["trials"]:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);nx=_mr(sb,b"r42_v6_5b_cons")
  cv=[nx() for _ in range(8)];at=[nx() for _ in range(6)];s=list(cv);ws=[]
  for rk in range(6):
   t2=(_S0(s[0])+((s[0]&s[1])^(s[0]&s[2])^(s[1]&s[2])))&M;t1=(at[rk]-t2)&M
   wr=(t1-s[7]-_S1(s[4])-((s[4]&s[5])^((~s[4])&s[6]))-K6[rk])&M
   ws.append(wr);s=[at[rk],s[0],s[1],s[2],(s[3]+t1)&M,s[4],s[5],s[6]]
  f=list(cv)
  for rk in range(6):
   t1=(f[7]+_S1(f[4])+((f[4]&f[5])^((~f[4])&f[6]))+K6[rk]+ws[rk])&M
   t2=(_S0(f[0])+((f[0]&f[1])^(f[0]&f[2])^(f[1]&f[2])))&M
   f=[(t1+t2)&M,f[0],f[1],f[2],(f[3]+t1)&M,f[4],f[5],f[6]]
  dfs=_df(*[nx() for _ in range(17)])
  two_cell_ok=1 if dfs[7]==0 else 0
  fb=nx()&1
  two_cell_neg_rej=1 if (not _cb(fb,fb^1,0,1) and not _cb(fb,fb,0,0) and not _cb(fb,fb,1,1)) else 0
  obs={"s6_backsolve_ok":1 if f==s else 0,"two_cell_ok":two_cell_ok,"two_cell_neg_rej":two_cell_neg_rej,"ring4k_ok":_r4k(),"dfs_q":dfs[0],"dfs_p16":dfs[2],"dfs_ex1":dfs[3],"dfs_b16":dfs[4],"dfs_eq17":dfs[5]}
  if t==0:
   eqs=[dfs[5]];b16s=[dfs[4]];qs=[dfs[0]];lbad=dfs[7]
   for _ in range(127):
    d=_df(*[nx() for _ in range(17)])
    eqs.append(d[5]);b16s.append(d[4]);qs.append(d[0]);lbad+=d[7]
   em=sum(eqs)/128.0;ev=sum((x-em)**2 for x in eqs)/127.0
   bm=sum(b16s)/128.0;qm=sum(qs)/128.0;lc=sum(eqs)
   eo=1 if (lc>0 and lbad==0 and 1.0<=em<=20.0 and 150.0<=bm<=650.0 and 200.0<=qm<=750.0) else 0
   obs.update({"eq17_leaves_checked":lc,"eq17_mean_128":round(em,4),"eq17_fano_128":round(ev/em,3) if em>0 else 0.0,"b16_mean_128":round(bm,2),"q_mean_128":round(qm,2),"complete":1 if (obs["s6_backsolve_ok"] and two_cell_ok and two_cell_neg_rej and obs["ring4k_ok"] and eo) else 0})
  else:
   obs["complete"]=1 if (obs["s6_backsolve_ok"] and two_cell_ok and two_cell_neg_rej and obs["ring4k_ok"]) else 0
  to.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__": main()
