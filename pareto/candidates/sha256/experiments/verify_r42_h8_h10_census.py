import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1;EID=b"r42-v5-h8-h10-census";NOUT=16
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW18=0x9F925B84;RW17=0xFD0C39AD;W15B=0x435C9680;W16B=0x956A1434
DW17=0xEEFFE000;DW16=0x09FE0000;DW15=0x7EABBE80;DW14=0x20C810A2;DW13=0xFFDFD000;DW6=0x81544080
K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7
A18=(RCA+RW18)&M;E18=(RCE+RW18)&M;KW8L=(K18+RW18)&M;KW8R=(K18+RW18+B31)&M;KW7L=(K17+RW17)&M;KW7R=(K17+RW17+DW17)&M
K16R=(K16+DW16)&M;K15R=(K15+DW15)&M
MA19=0x22140240;A119=0x02000040;A219=0x20140200;ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
PI=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PV=(1,0x200015,2,2,4,8,8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
PC=(0,1,1,3,7,7,0x1F,0x3F,0x3F,0x7F,0xFF,0x1FF,0x3FF,0x3FF,0x7FF,0xFFF,0x1FFF,0x1FFF,0xFFFF,0x1FFFF,0x3FFFF,0x1FFFFF)
BI=(0,1,1,0,0,1);BV=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
L0,L1,L2,L3,L4,L5=0xAAAAAAAAAAAAAAAA,0xCCCCCCCCCCCCCCCC,0xF0F0F0F0F0F0F0F0,0xFF00FF00FF00FF00,0xFFFF0000FFFF0000,0xFFFFFFFF00000000
SC=((21,L0,0),(22,0,L1),(23,0,0),(24,0,L2),(25,0,0),(26,0,L2),(27,L3,0),(28,L4,0),(29,0,0),(30,0,L5),(31,L3,0))
G5=(0x80,0x20801,0x440000,0x840801,0x40800204)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _mo(u):
 A7=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);aL6,aR6=db|A119,db|A219
 gb=u[2]&(~(ME20|C2M)&M);eL7,eR7=gb|(E120|C2V),gb|(E220|C2V);hb=u[3]&(~ME19&M);eL6,eR6=hb|ME19,hb
 eR5=u[4]|C4V;eL5=(eR5+DE18)&M;aL5=u[5];aR5=aL5^B31
 a8s=(A18-S0(A7))&M;t8L=(a8s-MAJ(A7,aL6,aL5))&M;t8R=(a8s-MAJ(A7,aR6,aR5))&M
 aL4=(E18-t8L)&M;aR4=(E18-t8R)&M;eL4=(t8L-S1(eL7)-CH(eL7,eL6,eL5)-KW8L)&M;eR4=(t8R-S1(eR7)-CH(eR7,eR6,eR5)-KW8R)&M
 t7L=(A7-S0(aL6)-MAJ(aL6,aL5,aL4))&M;t7R=(A7-S0(aR6)-MAJ(aR6,aR5,aR4))&M
 aL3=(eL7-t7L)&M;aR3=(eR7-t7R)&M;eL3=(t7L-S1(eL6)-CH(eL6,eL5,eL4)-KW7L)&M;eR3=(t7R-S1(eR6)-CH(eR6,eR5,eR4)-KW7R)&M
 t6L=(aL6-S0(aL5)-MAJ(aL5,aL4,aL3))&M;t6R=(aR6-S0(aR5)-MAJ(aR5,aR4,aR3))&M
 aL2=(eL6-t6L)&M;aR2=(eR6-t6R)&M;cL2=(t6L-S1(eL5)-CH(eL5,eL4,eL3)-K16)&M;cR2=(t6R-S1(eR5)-CH(eR5,eR4,eR3)-K16R)&M
 t5L=(aL5-S0(aL4)-MAJ(aL4,aL3,aL2))&M;t5R=(aR5-S0(aR4)-MAJ(aR4,aR3,aR2))&M
 aL1=(eL5-t5L)&M;aR1=(eR5-t5R)&M;t4L=(aL4-S0(aL3)-MAJ(aL3,aL2,aL1))&M;t4R=(aR4-S0(aR3)-MAJ(aR3,aR2,aR1))&M
 aL0=(eL4-t4L)&M;aR0=(eR4-t4R)&M;t3L=(aL3-S0(aL2)-MAJ(aL2,aL1,aL0))&M;t3R=(aR3-S0(aR2)-MAJ(aR2,aR1,aR0))&M
 aL9=(eL3-t3L)&M;aR9=(eR3-t3R)&M;t2L=(aL2-S0(aL1)-MAJ(aL1,aL0,aL9))&M;t2R=(aR2-S0(aR1)-MAJ(aR1,aR0,aR9))&M
 T0L=(aL0-S0(aL9))&M;T0R=(aR0-S0(aR9))&M;C0L=(t4L-S1(eL3)-K14)&M;C0R=(t4R-S1(eR3)-K14)&M
 e1L=(t5L-S1(eL4)-(eL4&eL3)-K15)&M;e1R=(t5R-S1(eR4)-(eR4&eR3)-K15R)&M
 t1L=(aL1-S0(aL0)-(aL0&aL9))&M;t1R=(aR1-S0(aR0)-(aR0&aR9))&M
 return(cL2,cR2,(cL2-t2L)&M,(cR2-t2R)&M,e1L,e1R,(~eL4)&M,(~eR4)&M,(-t1L)&M,(-t1R)&M,aL0^aL9,aR0^aR9,aL9,aR9,eL3,eR3,(DW6-(C0R-C0L-DW14)+(T0R-T0L))&M,t1L,t1R,(~eL3)&M,(~eR3)&M,t3L,t3R,T0L,T0R,C0L,C0R)
def _l16(o,w):
 eL=(o[0]-w)&M;eR=(o[1]-w)&M;aL=(o[2]-w)&M;aR=(o[3]-w)&M
 bL=(o[4]-(o[6]&eL))&M;bR=(o[5]-(o[7]&eR))&M;tL=(o[17]-(o[10]&aL))&M;tR=(o[18]-(o[11]&aR))&M
 return((bL-tL)&M,(bR-tR)&M,bL,bR,o[12]^aL,o[13]^aR,((o[13]&aR)-(o[12]&aL)-(o[15]&eR)+(o[14]&eL)-o[16])&M,eL,eR,aL,aR)
def _er(o,L,w):return(((L[5]&((L[1]-w)&M))-(L[4]&((L[0]-w)&M)))-((o[20]&((L[3]-w)&M))-(o[19]&((L[2]-w)&M)))+L[6])&M
def _bs(o,L,w15,w16):
 bc=lambda c:M64 if c else 0
 beL=bc((o[0]&M21)<(w16&M21));beR=bc((o[1]&M21)<(w16&M21));baL=bc((o[2]&M21)<(w16&M21));baR=bc((o[3]&M21)<(w16&M21))
 b1L=bc((o[4]&M21)<((o[6]&L[7])&M21));b1R=bc((o[5]&M21)<((o[7]&L[8])&M21));bwL=bc((L[2]&M21)<(w15&M21));bwR=bc((L[3]&M21)<(w15&M21))
 lL=(L[2]&M21)+(o[8]&M21)+((o[10]&L[9])&M21)+((~w15)&M21)+1;lR=(L[3]&M21)+(o[9]&M21)+((o[11]&L[10])&M21)+((~w15)&M21)+1
 cL0,cL1,cR0,cR1=bc((lL>>21)&1),bc((lL>>21)&2),bc((lR>>21)&1),bc((lR>>21)&2)
 aL7=(L[0]-w15)&M;aR7=(L[1]-w15)&M;eL1=(L[2]-w15)&M;eR1=(L[3]-w15)&M
 lb=((MAJ(o[13],L[10],aR7)&M21)+(CH(o[14],L[7],eL1)&M21)-(MAJ(o[12],L[9],aL7)&M21)-(CH(o[15],L[8],eR1)&M21)-(o[16]&M21)+(3<<21))&M
 ci=(lb>>21)&7;c0,c1,c2=bc(ci&1),bc(ci&2),bc(ci&4);al=M64
 s=lambda ck,u,bi:(ck^u^bi,(((~ck)&M64)&(u|bi))|(u&bi));fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
 for K,X5,X6 in SC:
  u5=bc((w15>>K)&1)^X5;u6=bc((w16>>K)&1)^X6
  eL,beL=s(bc((o[0]>>K)&1),u6,beL);eR,beR=s(bc((o[1]>>K)&1),u6,beR)
  aL,baL=s(bc((o[2]>>K)&1),u6,baL);aR,baR=s(bc((o[3]>>K)&1),u6,baR)
  ebL,b1L=s(bc((o[4]>>K)&1),bc((o[6]>>K)&1)&eL,b1L);ebR,b1R=s(bc((o[5]>>K)&1),bc((o[7]>>K)&1)&eR,b1R)
  fL,k0L=fa(ebL,bc((o[8]>>K)&1),bc((o[10]>>K)&1)&aL);a7L,k1L=fa(fL,(~u5)&M64,cL0);cL0,cL1=fa(k0L,k1L,cL1)
  fR,k0R=fa(ebR,bc((o[9]>>K)&1),bc((o[11]>>K)&1)&aR);a7R,k1R=fa(fR,(~u5)&M64,cR0);cR0,cR1=fa(k0R,k1R,cR1)
  e1L,bwL=s(ebL,u5,bwL);e1R,bwR=s(ebR,u5,bwR)
  ar,al9,er,el=bc((o[13]>>K)&1),bc((o[12]>>K)&1),bc((o[15]>>K)&1),bc((o[14]>>K)&1)
  mR=(ar&aR)^((ar^aR)&a7R);mL=(al9&aL)^((al9^aL)&a7L);hR=(er&eR)^(((~er)&M64)&e1R);hL=(el&eL)^(((~el)&M64)&e1L)
  s0_,c0_=fa(mR,hL,(~mL)&M64);s1_,c1_=fa(s0_,(~hR)&M64,(~bc((o[16]>>K)&1))&M64)
  al&=(~(c0^s1_))&M64;sc,cc2=fa(c0_,c1_,c0&s1_);nc0=c1^sc;c1,c2=fa(c2,cc2,c1&sc);c0=nc0
 return al
def _ev(sb,ti):
 nout=1024 if ti==0 else NOUT;rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(nout*24+16)
 sp15=sp16=sbs=sal=seq=mp15=mp16=mbs=meq=bad=trp=ph=ch=0
 for j in range(nout):
  o=_mo(struct.unpack_from("<6I",raw,j*24));L0=_l16(o,W16B);e0=_er(o,L0,W15B);op15=op16=obs=oal=oeq=0
  def dfs(lv,w5,w6,L,ce):
   nonlocal op15,op16,obs,oal,oeq,bad,ph,ch
   if lv==22:
    obs+=1;al=_bs(o,L,w5,w6)
    if al:
     oal+=1
     for k in range(64):
      if (al>>k)&1:
       oeq+=1;c5,c6=w5,w6
       for b in range(6):
        if (k>>b)&1:
         if BI[b]:c6^=BV[b]
         else:c5^=BV[b]
       hL=_l16(o,c6)
       if _er(o,hL,c5)!=0:bad+=1
       eL1=(hL[2]-c5)&M;eR1=(hL[3]-c5)&M;aL7=(hL[0]-c5)&M;aR7=(hL[1]-c5)&M
       t0L=(o[23]-MAJ(o[12],hL[9],aL7))&M;t0R=(o[24]-MAJ(o[13],hL[10],aR7))&M
       c0L=(o[25]-CH(o[14],hL[7],eL1))&M;c0R=(o[26]-CH(o[15],hL[8],eR1))&M
       r14=(((o[13]-o[12])-(S0(hL[10])-S0(hL[9])))-((o[22]-o[21])-(S1(hL[8])-S1(hL[7]))-DW13))&M
       ca1=(c0R-t0R-DW14)&M;ca2=(c0L-t0L)&M;ce1=(c0R-DW14)&M;ce2=c0L
       cu=struct.unpack_from("<13I",hashlib.shake_256(rt+struct.pack(">III",j,oeq,c5)).digest(52),0)
       w14=0x8F387479
       for gk in range(32):
        if gk:
         z=0;t=gk
         while (t&1)==0:z+=1;t>>=1
         w14^=G5[z]
        if (((MAJ(hL[10],aR7,(ca1-w14)&M)+CH(hL[7],eL1,(ce2-w14)&M))-(MAJ(hL[9],aL7,(ca2-w14)&M)+CH(hL[8],eR1,(ce1-w14)&M)+r14))&0xF)==0:ph+=1
        if (((MAJ(cu[0],cu[1],(cu[2]-w14)&M)+CH(cu[3],cu[4],(cu[5]-w14)&M))-(MAJ(cu[6],cu[7],(cu[8]-w14)&M)+CH(cu[9],cu[10],(cu[11]-w14)&M)+cu[12]))&0xF)==0:ch+=1
    return
   if PI[lv]:op16+=1
   else:op15+=1
   ck=PC[lv]
   if (ce&ck)==0:dfs(lv+1,w5,w6,L,ce)
   if PI[lv]:
    n6=w6^PV[lv];nL=_l16(o,n6);ne=_er(o,nL,w5)
    if (ne&ck)==0:dfs(lv+1,w5,n6,nL,ne)
   else:
    n5=w5^PV[lv];ne=_er(o,L,n5)
    if (ne&ck)==0:dfs(lv+1,n5,w6,L,ne)
  dfs(0,W15B,W16B,L0,e0);sp15+=op15;sp16+=op16;sbs+=obs;sal+=oal;seq+=oeq
  mp15=max(mp15,op15);mp16=max(mp16,op16);mbs=max(mbs,obs);meq=max(meq,oeq)
  if op15>16384 or op16>32768 or obs>4096 or oal>1024 or oeq>4096:trp+=1
 return{"n":nout,"sum_pfx15":sp15,"sum_pfx16":sp16,"sum_bs64":sbs,"sum_alive":sal,"sum_eq15":seq,"max_pfx15":mp15,"max_pfx16":mp16,"max_bs64":mbs,"max_eq15":meq,"prod_f14_lo4":ph,"cons_f14_lo4":ch,"bs64_kat_ok":1 if bad==0 else 0,"trips_outer":trp,"complete":1}
def main():
 t0=time.perf_counter();out=[]
 for tr in json.load(sys.stdin).get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_ev(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r42_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
