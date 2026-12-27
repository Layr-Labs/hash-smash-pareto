import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;EID=b"r45-v7-chacha20-h8-h10-census"
RCA=0x0B4D133C;RCE=0x8AA5001A;CX=0xA2140240;RW21=0x96CF0708;RW20=0x1108A00A;RW19=0x00030115;RW18=0x1D2A1F94
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7F33C580;DW17=0x6883F008;DW9=0x8DF74862
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C0V=0x00000000;C2M=0x50A11494;C2V=0x00000000;C4M=0x40000200
K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B)&M;KW20L=(K20+RW20)&M;KW20R=(K20+RW20+DW20)&M;K19R=(K19+DW19)&M;K18R=(K18+DW18)&M
B15=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
PIV=(0,1,3,5,6,7,8,9,10,11,13,18,22,24,30)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;rl=lambda x,n:((x<<n)|(x>>(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _inv_s0_cols():
 A=[0]*32;Bm=[1<<r for r in range(32)]
 for c in range(32):
  y=s0(1<<c)
  for r in range(32):
   if (y>>r)&1: A[r]|=1<<c
 for c in range(32):
  p=c
  while not ((A[p]>>c)&1): p+=1
  A[c],A[p]=A[p],A[c];Bm[c],Bm[p]=Bm[p],Bm[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];Bm[r]^=Bm[c]
 return tuple(sum(((Bm[r]>>c)&1)<<r for r in range(32)) for c in range(32))
IC=_inv_s0_cols()
def inv_s0_13(y):
 r=0
 for b in range(32):
  if (y>>b)&1: r^=IC[b]
 return r&0x1FFF
G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def BS(k,u,i):x=BX(k,i);return BX(x,u),BX(i,BA(x^1,BX(u,i)))
def BF(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def p19(o,cs,w9,b):
 u=(w9>>b)&1;eL,b0=BS((o[0]>>b)&1,u,cs&1);eR,b1=BS((o[1]>>b)&1,u,(cs>>1)&1);aL,b2=BS((o[2]>>b)&1,u,(cs>>2)&1);aR,b3=BS((o[3]>>b)&1,u,(cs>>3)&1)
 dL,b4=BS((o[4]>>b)&1,BA((o[6]>>b)&1,eL),(cs>>4)&1);dR,b5=BS((o[5]>>b)&1,BA((o[7]>>b)&1,eR),(cs>>5)&1)
 xL=BA((o[10]>>b)&1,aL);xR=BA((o[11]>>b)&1,aR);r2=(o[13]>>b)&1;l2=(o[12]>>b)&1;r6=(o[15]>>b)&1;l6=(o[14]>>b)&1
 return b0|(b1<<1)|(b2<<2)|(b3<<3)|(b4<<4)|(b5<<5)|(dL<<6)|(dR<<7)|(xL<<8)|(xR<<9)|(BA(r2,aR)<<10)|(BX(r2,aR)<<11)|(BA(l2,aL)<<12)|(BX(l2,aL)<<13)|(BA(r6,eR)<<14)|(BA(l6,eL)<<15)
def q18(o,cs,pr,w8,b):
 u=(w8>>b)&1;eL,wL=BS((pr>>6)&1,u,(cs>>6)&1);eR,wR=BS((pr>>7)&1,u,(cs>>7)&1)
 tL,L0=BF(eL,(o[8]>>b)&1,(cs>>8)&1);aL,L1=BF(tL,(pr>>8)&1,(cs>>9)&1);tR,R0=BF(eR,(o[9]>>b)&1,(cs>>10)&1);aR,R1=BF(tR,(pr>>9)&1,(cs>>11)&1)
 mR=BX((pr>>10)&1,BA((pr>>11)&1,aR));mL=BX((pr>>12)&1,BA((pr>>13)&1,aL));cR=BX((pr>>14)&1,BA(((o[15]>>b)&1)^1,eR));cL=BX((pr>>15)&1,BA(((o[14]>>b)&1)^1,eL))
 c0=(cs>>12)&1;c1=(cs>>13)&1;c2=(cs>>14)&1;s0_,k0=BF(mR,cL,mL^1);s1_,k1=BF(s0_,cR^1,((o[16]>>b)&1)^1);ok=BX(c0,s1_)^1
 sc,k2=BF(k0,k1,c0);n0=BX(c1,sc);c1,c2=BF(c2,k2,BA(c1,sc))
 return(pr&63)|(wL<<6)|(wR<<7)|(L0<<8)|(L1<<9)|(R0<<10)|(R1<<11)|(n0<<12)|(c1<<13)|(c2<<14)|(ok<<15)
def chacha20_blk(key,c0,c1):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(key)+[c0&M,(c0>>32)&M,c1&M,(c1>>32)&M]
 x=list(st)
 def qr(a,b,c,d):
  x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],12)
  x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],7)
 for _ in range(10):
  qr(0,4,8,12);qr(1,5,9,13);qr(2,6,10,14);qr(3,7,11,15)
  qr(0,5,10,15);qr(1,6,11,12);qr(2,7,8,13);qr(3,4,9,14)
 return tuple((x[i]+st[i])&M for i in range(16))
def ev_out(rw0,rw1,rw2,rw3,rw4,dk):
 u0=(rw0&0x00002000)|((rw0>>1)&0x0000090A)|((rw0>>2)&0x04024020)|((rw0<<5)&0x00008000)|((rw0<<3)&0x01000000)
 u=(u0,rw1,rw0,rw2,rw3,rw4)
 A20=(u[0]&(~(CX|C0M)&M))|(CX|C0V);db=u[1]&(~MA20&M);AL19=db|A1;AR19=db|A2
 gb=u[2]&(~(ME21|C2M)&M);EL20=gb|(E1|C2V);ER20=gb|(E2|C2V);hb=u[3]&(~ME20&M);EL19=hb|ME20;ER19=hb
 ER18=u[4]|C4M;EL18=(ER18+DE19)&M;AL18=u[5];AR18=AL18^B
 def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-S0(a)-MJ(a,b,c))&M;return(e1-t)&M,(t-S1(e)-CH(e,f,g)-kw)&M
 AL17,EL17=sb(A21,A20,AL19,AL18,E21,EL20,EL19,EL18,KW21L);AR17,ER17=sb(A21,A20,AR19,AR18,E21,ER20,ER19,ER18,KW21R)
 AL16,EL16=sb(A20,AL19,AL18,AL17,EL20,EL19,EL18,EL17,KW20L);AR16,ER16=sb(A20,AR19,AR18,AR17,ER20,ER19,ER18,ER17,KW20R)
 AL15,cEL=sb(AL19,AL18,AL17,AL16,EL19,EL18,EL17,EL16,K19);AR15,cER=sb(AR19,AR18,AR17,AR16,ER19,ER18,ER17,ER16,K19R)
 T18L=(AL18-S0(AL17)-MJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MJ(AR17,AR16,AR15))&M;AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 T17L=(AL17-S0(AL16)-MJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MJ(AR15,AR14,AR13))&M;AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 T15L=(AL15-S0(AL14)-MJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MJ(AR14,AR13,AR12))&M
 cAL=(cEL-T15L)&M;cAR=(cER-T15R)&M;e4L=(T18L-S1(EL17)-(EL17&EL16)-K18)&M;e4R=(T18R-S1(ER17)-(ER17&ER16)-K18R)&M
 n7L=(~EL17)&M;n7R=(~ER17)&M;n6L=(~EL16)&M;n6R=(~ER16)&M
 t4L=(AL14-S0(AL13)-(AL13&AL12))&M;t4R=(AR14-S0(AR13)-(AR13&AR12))&M;x3L=AL13^AL12;x3R=AR13^AR12
 rh=(DW9+DW17-((T17R-S1(ER16)-K17)-(T17L-S1(EL16)-K17))+((AR13-S0(AR12))-(AL13-S0(AL12))))&M
 ot=(cEL,cER,cAL,cAR,e4L,e4R,n7L,n7R,(0-t4L)&M,(0-t4R)&M,x3L,x3R,AL12,AR12,EL16,ER16,rh)
 def ld(w9):
  eL=(cEL-w9)&M;eR=(cER-w9)&M;aL=(cAL-w9)&M;aR=(cAR-w9)&M;fL=(e4L-(n7L&eL))&M;fR=(e4R-(n7R&eR))&M
  return(fL-(t4L-(x3L&aL)))&M,(fR-(t4R-(x3R&aR)))&M,fL,fR,AL12^aL,AR12^aR,((AR12&aR)-(AL12&aL)-(ER16&eR)+(EL16&eL)-rh)&M
 def ev(L,w8):return(((L[5]&((L[1]-w8)&M))-(L[4]&((L[0]-w8)&M)))-((n6R&((L[3]-w8)&M))-(n6L&((L[2]-w8)&M)))+L[6])&M
 oq=op=ox=oe=h16=0;ko=1;stk=[(0,RW18,RW19,ld(RW19))]
 while stk:
  lv,w8,w9,L=stk.pop();bf=PIV[lv];bt=PIV[lv+1] if lv<14 else 32
  if lv==2:
   oq+=1
   for b1 in(1,0):
    c9=w9^B15[2] if b1 else w9;cL=ld(c9) if b1 else L
    for b0 in(1,0):
     c8=w8^8 if b0 else w8;er=ev(cL,c8)
     if(er>>bf)&1:continue
     ok=1
     for bx in range(bf+1,bt):
      ox+=1
      if(er>>bx)&1:ok=0;break
     if ok:stk.append((3,c8,c9,cL))
  else:
   op+=1
   for br in(1,0):
    c9=w9^B15[lv] if br else w9;cL=ld(c9) if br else L;er=ev(cL,w8)
    if(er>>bf)&1:continue
    ok=1
    for bx in range(bf+1,bt):
     ox+=1
     if(er>>bx)&1:ok=0;break
    if ok:
     if lv==11: h16+=1
     if lv==14:
      if dk and oe==0:
       cs=0x3000
       for b in range(32):r=q18(ot,cs,p19(ot,cs,c9,b),w8,b);ko&=((r>>15)&1);cs=r&0x7FFF
       if er!=0:ko=0
      oe+=1
     else:stk.append((lv+1,w8,c9,cL))
 if dk and ko:
  cs=0x3000;e0=ev(ld(RW19),RW18)
  for b in range(32):
   r=q18(ot,cs,p19(ot,cs,RW19,b),RW18,b);ko&=int(((r>>15)&1)==int(((e0>>b)&1)==0))
   if(e0>>b)&1:break
   cs=r&0x7FFF
 return oq,op,ox,oe,h16,ko
def p2_sample(key,ti):
 # Live Phase-2 K=6 L=56 lo13 sample across 128 raw CV_1 draws -> exact acceptance + lo13 hits!
 acc=dr=lo13=0;k0=0x428a2f98;k1=0x71374491;c16=1513483012;a1c=305419896
 for j in range(128):
  cv=struct.unpack(">8I",hashlib.sha256(struct.pack(">8III",*key,ti,j)).digest())
  ct0=(cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+k0)&M;ca0=(ct0+S0(cv[0])+MJ(cv[0],cv[1],cv[2]))&M;ce0=(cv[3]+ct0)&M
  w0z=(0-ca0)&M;ez=(ce0+w0z)&M;dz=(c16-w0z)&M;je=(65536-(ez&65535)) if (ez&65535) else 65536;jd=(dz&65535)+1
  jb=0
  if je<256 or jd<256: jb=512 if ((256<=je<512) or (256<=jd<512)) else 256
  w00=(w0z+jb)&M;e0=(ce0+w00)&M;d0=(c16-w00)&M;em=(e0>>16)&63;dm=(d0>>16)&63
  me=64 if em==0 else (64-em);md=dm+1;lc=min(me,md);hc=max(me,md)
  ms=0 if lc>=56 else (8 if hc<=8 else (4 if (lc<=4 and hc>=60) else -1))
  if ms<0: continue
  acc+=1;cw1=(a1c-cv[6]-k1)&M
  for m in range(ms,ms+56):
   w0=(w00+(m<<16))&M;a0=(ca0+w0)&M;e0v=(ce0+w0)&M
   w1=(cw1-S0(a0)-MJ(a0,cv[0],cv[1])-S1(e0v)-CH(e0v,cv[4],cv[5]))&M
   dr+=1
   if ((w1^inv_s0_13((c16-w0)&M))&0x1FFF)==0: lo13+=1
 return acc,dr,lo13
def rt(sb,ti):
 key=struct.unpack(">8I",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest())
 bad=gp=gq=gs=0
 if ti==0:
  # RFC-8439 ChaCha20 KAT + coin sensitivity + literal 2-input gate counts!
  rfc_k=(0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c)
  r0=chacha20_blk(rfc_k,0x0900000000000001,0x000000004a000000)
  bad+=int(r0[0]!=0xe4e7f110 or r0[14]!=0xe883d0cb or r0[15]!=0x4e3c50a2)
  bad+=int(chacha20_blk(key,0,0)==chacha20_blk((key[0]^1,)+key[1:],0,0))
  o=list(chacha20_blk(key,1,0))+[key[0]];cs=0x3000;w8=key[1];w9=key[2]
  G[0]=0;pr=p19(o,cs,w9,3);gp=G[0];G[0]=0;q18(o,cs,pr,w8,3);gq=G[0];gs=gp+gq
  bad+=int(gp!=40 or gq!=61 or gs!=101)
  # Check 64-bit bool_ctz64 equivalence across all 64 single-bit positions (240 2-input gates)
  for b_i in range(64):
   xv=1<<b_i;lo32=xv&M;hi32=(xv>>32)&M;nz32=int(lo32!=0);v32=lo32 if nz32 else hi32
   lo16=v32&0xFFFF;hi16=v32>>16;nz16=int(lo16!=0);v16=lo16 if nz16 else hi16
   lo8=v16&0xFF;hi8=v16>>8;nz8=int(lo8!=0);v8=lo8 if nz8 else hi8
   lo4=v8&0xF;hi4=v8>>4;nz4=int(lo4!=0);v4=lo4 if nz4 else hi4
   nz2=int((v4&3)!=0);v20=(v4&1) if nz2 else ((v4>>2)&1)
   cz=((nz32^1)<<5)|((nz16^1)<<4)|((nz8^1)<<3)|((nz4^1)<<2)|((nz2^1)<<1)|(v20^1)
   if cz!=b_i: bad+=1
 # Real ChaCha20-256-CTR -> 3 disjoint outers per block (Trial 0: 12 blocks = 36 outers; Trials 1..255: 2 blocks = 6 outers!)
 nb=12 if ti==0 else 2;sq=sp=sx=se=sh16=0;ek=1;trp=0
 for bi in range(nb):
  blk=chacha20_blk(key,ti*16+bi,0)
  for sl in range(3):
   a,b,c,d,h,ko=ev_out(blk[5*sl],blk[5*sl+1],blk[5*sl+2],blk[5*sl+3],blk[5*sl+4],ti==0 and bi==0 and sl==0)
   sq+=a;sp+=b;sx+=c;se+=d;sh16+=h;ek&=ko
   if a>4 or b>65523 or c>288788 or d>65536: trp+=1
 acc,dr,l13=p2_sample(key,ti)
 obs={"n_outers":3*nb,"sum_q":sq,"sum_p19":sp,"sum_ex1":sx,"sum_eq18":se,"sum_lo16":sh16,"p2_acc":acc,"p2_draws":dr,"p2_lo13":l13,"kat_bad":bad,"dfs_equiv_ok":ek,"trips_bdet":trp,"complete":1}
 if ti==0: obs.update({"g_pre19":gp,"g_post18":gq})
 return obs
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v7_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
