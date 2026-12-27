import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;EID=b"r45-v4-bitslice-v3-kat-h8"
RCA=0x0B4D133C;RCE=0x8AA5001A;CX=0xA2140240;RW21=0x9F925B84;RW20=0xFD0C39AD;RW19=0x956A1434;RW18=0x435C9680
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW9=0x0A47179E
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4M=0x40000200;K6S=0x40A11494
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B)&M;KW20L=(K20+RW20)&M;KW20R=(K20+RW20+DW20)&M;K19R=(K19+DW19)&M;K18R=(K18+DW18)&M
V28=(1,0x200015,2,2,4,8,8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I19=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def BS(k,u,i):x=BX(k,i);return BX(x,u),BX(i,BA(x^1,BX(u,i)))
def BF(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def BI(x,n):
 r=(x&1)^1;c=x&1
 for i in range(1,n-1):t=(x>>i)&1;r|=BX(t,c)<<i;c=BA(t,c)
 return r|(BX((x>>(n-1))&1,c)<<(n-1))
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def _cc20(iv):
 rl=lambda v,n:((v<<n)|(v>>(32-n)))&M;x=list(iv)
 for _ in range(10):
  for a,b,c,d in((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)):
   x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],12)
   x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],7)
 return [(x[i]+iv[i])&M for i in range(16)]
def p19(o,cs,w9,b):
 u=(w9>>b)&1;eL,b0=BS((o[0]>>b)&1,u,cs&1);eR,b1=BS((o[1]>>b)&1,u,(cs>>1)&1);aL,b2=BS((o[2]>>b)&1,u,(cs>>2)&1);aR,b3=BS((o[3]>>b)&1,u,(cs>>3)&1)
 dL,b4=BS((o[4]>>b)&1,BA((o[6]>>b)&1,eL),(cs>>4)&1);dR,b5=BS((o[5]>>b)&1,BA((o[7]>>b)&1,eR),(cs>>5)&1)
 xL=BA((o[10]>>b)&1,aL);xR=BA((o[11]>>b)&1,aR);r2=(o[13]>>b)&1;l2=(o[12]>>b)&1;r6=(o[15]>>b)&1;l6=(o[14]>>b)&1
 return b0|(b1<<1)|(b2<<2)|(b3<<3)|(b4<<4)|(b5<<5)|(dL<<6)|(dR<<7)|(xL<<8)|(xR<<9)|(BA(r2,aR)<<10)|(BX(r2,aR)<<11)|(BA(l2,aL)<<12)|(BX(l2,aL)<<13)|(BA(r6,eR)<<14)|(BA(l6,eL)<<15)
def q18(o,cs,pr,w8,b):
 u=(w8>>b)&1;eL,wL=BS((pr>>6)&1,u,(cs>>6)&1);eR,wR=BS((pr>>7)&1,u,(cs>>7)&1)
 tL,L0=BF(eL,(o[8]>>b)&1,(cs>>8)&1);aL,L1=BF(tL,(pr>>8)&1,(cs>>9)&1);tR,R0=BF(eR,(o[9]>>b)&1,(cs>>10)&1);aR,R1=BF(tR,(pr>>9)&1,(cs>>11)&1)
 mR=BX((pr>>10)&1,BA((pr>>11)&1,aR));mL=BX((pr>>12)&1,BA((pr>>13)&1,aL))
 cR=BX((pr>>14)&1,BA(((o[15]>>b)&1)^1,eR));cL=BX((pr>>15)&1,BA(((o[14]>>b)&1)^1,eL))
 c0=(cs>>12)&1;c1=(cs>>13)&1;c2=(cs>>14)&1
 s0_,k0=BF(mR,cL,mL^1);s1_,k1=BF(s0_,cR^1,((o[16]>>b)&1)^1);ok=BX(c0,s1_)^1
 sc,k2=BF(k0,k1,c0);n0=BX(c1,sc);c1,c2=BF(c2,k2,BA(c1,sc))
 return (pr&63)|(wL<<6)|(wR<<7)|(L0<<8)|(L1<<9)|(R0<<10)|(R1<<11)|(n0<<12)|(c1<<13)|(c2<<14)|(ok<<15)
def ev_out(st,dk,ci):
 u=_cc20((0x61707865,0x3320646e,0x79622d32,0x6b206574,0x6a09e667^(st&M),0xbb67ae85^((st>>32)&M),0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19^ci,0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5))[:6]
 A20=(u[0]&(~(CX|C0M)&M))|(CX|C0V);db=u[1]&(~MA20&M);AL19=db|A1;AR19=db|A2
 gb=u[2]&(~(ME21|C2M)&M);EL20=gb|(E1|C2V);ER20=gb|(E2|C2V);hb=u[3]&(~ME20&M);EL19=hb|ME20;ER19=hb
 ER18=u[4]|C4M;EL18=(ER18+DE19)&M;AL18=u[5];AR18=AL18^B
 def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-S0(a)-MAJ(a,b,c))&M;return(e1-t)&M,(t-S1(e)-CH(e,f,g)-kw)&M,t
 AL17,EL17,_=sb(A21,A20,AL19,AL18,E21,EL20,EL19,EL18,KW21L);AR17,ER17,_=sb(A21,A20,AR19,AR18,E21,ER20,ER19,ER18,KW21R)
 AL16,EL16,_=sb(A20,AL19,AL18,AL17,EL20,EL19,EL18,EL17,KW20L);AR16,ER16,_=sb(A20,AR19,AR18,AR17,ER20,ER19,ER18,ER17,KW20R)
 AL15,cEL,_=sb(AL19,AL18,AL17,AL16,EL19,EL18,EL17,EL16,K19);AR15,cER,_=sb(AR19,AR18,AR17,AR16,ER19,ER18,ER17,ER16,K19R)
 T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M;AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M;AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 cAL=(cEL-T15L)&M;cAR=(cER-T15R)&M;e4L=(T18L-S1(EL17)-(EL17&EL16)-K18)&M;e4R=(T18R-S1(ER17)-(ER17&ER16)-K18R)&M
 n7L=(~EL17)&M;n7R=(~ER17)&M;n6L=(~EL16)&M;n6R=(~ER16)&M
 t4L=(AL14-S0(AL13)-(AL13&AL12))&M;t4R=(AR14-S0(AR13)-(AR13&AR12))&M;x3L=AL13^AL12;x3R=AR13^AR12
 rh=(DW9-((T17R-S1(ER16)-K17)-(T17L-S1(EL16)-K17)-DW17)+((AR13-S0(AR12))-(AL13-S0(AL12))))&M
 ot=(cEL,cER,cAL,cAR,e4L,e4R,n7L,n7R,(0-t4L)&M,(0-t4R)&M,x3L,x3R,AL12,AR12,EL16,ER16,rh)
 def ld(w9):
  eL=(cEL-w9)&M;eR=(cER-w9)&M;aL=(cAL-w9)&M;aR=(cAR-w9)&M;fL=(e4L-(n7L&eL))&M;fR=(e4R-(n7R&eR))&M
  return (fL-(t4L-(x3L&aL)))&M,(fR-(t4R-(x3R&aR)))&M,fL,fR,AL12^aL,AR12^aR,((AR12&aR)-(AL12&aL)-(ER16&eR)+(EL16&eL)-rh)&M
 def ev(L,w8):return (((L[5]&((L[1]-w8)&M))-(L[4]&((L[0]-w8)&M)))-((n6R&((L[3]-w8)&M))-(n6L&((L[2]-w8)&M)))+L[6])&M
 oq=o8=o9=ox=oe=0;ko=1;stk=[(0,RW18,RW19,ld(RW19))]
 while stk:
  si,w8,w9,L=stk.pop();lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq]
  if iq:
   if oq>=16384:continue
   oq+=1;bs=((b1,b0) for b1 in (1,0) for b0 in (1,0))
   for b1,b0 in bs:
    c9=w9^V28[lv+1] if b1 else w9;cL=ld(c9) if b1 else L;c8=w8^V28[lv] if b0 else w8;er=ev(cL,c8)
    if (er>>bf)&1:continue
    ok=1
    for bx in range(bf+1,bt):
     if ox>=32768:ok=0;break
     ox+=1
     if (er>>bx)&1:ok=0;break
    if ok:stk.append((si+1,c8,c9,cL))
  else:
   if I19[lv]==0:
    if o8>=16384:continue
    o8+=1
   else:
    if o9>=16384:continue
    o9+=1
   for br in (1,0):
    c9=w9^V28[lv] if (br and I19[lv]) else w9;c8=w8^V28[lv] if (br and not I19[lv]) else w8;cL=ld(c9) if (br and I19[lv]) else L;er=ev(cL,c8)
    if (er>>bf)&1:continue
    ok=1
    for bx in range(bf+1,bt):
     if ox>=32768:ok=0;break
     ox+=1
     if (er>>bx)&1:ok=0;break
    if ok:
     if si==21:
      if dk and oe==0:
       cs=0x3000
       for b in range(32):r=q18(ot,cs,p19(ot,cs,c9,b),c8,b);ko&=((r>>15)&1);cs=r&0x7FFF
       if er!=0:ko=0
      if oe<512:oe+=1
     else:stk.append((si+1,c8,c9,cL))
 if dk and ko:
  cs=0x3000;e0=ev(ld(RW19),RW18)
  for b in range(32):
   r=q18(ot,cs,p19(ot,cs,RW19,b),RW18,b);ko&=int(((r>>15)&1)==int(((e0>>b)&1)==0))
   if (e0>>b)&1:break
   cs=r&0x7FFF
 return st,oq,o8,o9,ox,oe,int(oq>=16384 or o8>=16384 or o9>=16384 or ox>=32768 or oe>=512),ko
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 bad=gp=gq=gs=gi15=gi16=0
 for _ in range(4 if ti==0 else 1):
  o=[]
  for _ in range(17):st,z=r64(st);o.append(z&M)
  st,z=r64(st);cs=z&0x7FFF;x15=(z>>15)&0x7FFF;x16=(z>>30)&0xFFFF;st,z2=r64(st);w8=z2&M;w9=(z2>>32)&M
  G[0]=0;pr=p19(o,cs,w9,5);gp=G[0];G[0]=0;q18(o,cs,pr,w8,5);gq=G[0];gs=gp+gq
  G[0]=0;y15=BI(x15,15);gi15=G[0];bad+=int(y15!=((x15+1)&0x7FFF))
  G[0]=0;y16=BI(x16,16);gi16=G[0];bad+=int(y16!=((x16+1)&0xFFFF))
 k6=0
 for j in range(64):
  w=RW20
  for k in range(6):
   if (j>>k)&1:w^=B6[k]
  dw=w^RW20
  if (dw&(~K6S&M))==0 and (((dw>>4)^(dw>>23))&1)==0 and (((dw>>2)^(dw>>21))&1)==0 and (((dw>>2)^(dw>>30))&1)==0:k6+=1
 if ti==0:
  rf=_cc20((0x61707865,0x3320646e,0x79622d32,0x6b206574,0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c,1,0x09000000,0x4a000000,0))
  bad+=int(rf[0]!=0xe4e7f110 or rf[15]!=0x4e3c50a2)
 sq=s8=s9=sx=se=tp=nd=0;ek=1
 for oi in range(4):
  nd+=1;st,a,b,c,d,e,t_,ko=ev_out(st,ti==0 and oi==0,ti*4+oi);sq+=a;s8+=b;s9+=c;sx+=d;se+=e;tp+=t_;ek&=ko
 obs={"n":nd,"sum_q":sq,"sum_p18":s8,"sum_p19":s9,"sum_ex1":sx,"sum_eq18":se,"kat_bad":bad,"v3_equiv_ok":ek,"trips_outer":tp,"complete":1}
 if ti==0:obs.update({"g_pre19":gp,"g_post18":gq,"g_slice1_v3":gs,"g_inc15":gi15,"k6_valid":k6})
 return obs
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v4_bitslice_kat] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
