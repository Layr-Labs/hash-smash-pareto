import hashlib,json,math,struct,sys,time
M=(1<<32)-1;B=0x80000000;EID=b"r46-p10-v4-h4-eq19-live"
RCA=0x0b4d133c;RCE=0x8aa5001a;CXA=0xa2140240
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
RW22=0x970f0408;RW21=0x514a38ad;W19=0x30f8f143
W21H=(0x02000000,0x040a0000,0x08000000,0x20000000,0x80000002)
DW21=0xeeffe000;DW20=0x09fe0000;DW19=0x812c3e80;DW18=0xe15e20c6;DW10=0x64175964
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83)
K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
K22,K21,K20,K19=K46[22],K46[21],K46[20],K46[19]
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
K20R=(K20+DW20)&M;KW19L=(K19+W19)&M;KW19R=(K19+W19+DW19)&M
B20S=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200)
F20=[0x0482b544]
for _bv in B20S: F20+=[x^_bv for x in F20]
F20=tuple(F20)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _outer_eval(u,is_prod,q_raw):
 u0,u1,u2,u3,u4,u5=u
 A21=(u0&(~(CXA|CM0)&M))|(CXA|CV0);db=u1&(~MA21&M);AL20=db|A1_21;AR20=db|A2_21
 gb=u2&(~(ME22|CM2)&M);EL21=gb|E1_22|CV2;ER21=gb|E2_22|CV2;hb=u3&(~ME21&M);EL20=hb|ME21;ER20=hb
 ER19=u4|CM4;EL19=(ER19+DE20)&M;AL19=u5;AR19=AL19^B
 a22s=(A22-S0(A21))&M;T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M
 EL18=(T22L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(A21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M
 EL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M
 T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M
 T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M
 T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 c16L=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-K20)&M;c16R=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-K20R)&M
 c12L=(c16L-T16L)&M;c12R=(c16R-T16R)&M
 c15L=(T19L-S1(EL18)-(EL18&EL17)-KW19L)&M;c15R=(T19R-S1(ER18)-(ER18&ER17)-KW19R)&M
 ne18L=(~EL18)&M;ne18R=(~ER18)&M
 aaL=AL14&AL13;axL=AL14^AL13;aaR=AR14&AR13;axR=AR14^AR13
 ngL=(S0(AL14)-AL15)&M;ngR=(S0(AR14)-AR15)&M
 bd=(T18R-T18L-DW18-DW10-(AR14-AL14)+(S1(EL17)-S1(ER17))+(S0(AR13)-S0(AL13)))&M
 if not is_prod:
  c16L,c16R,c12L,c12R,c15L,c15R,ngL,ngR,bd=q_raw
 bf=int(((EL19-ER19)&M)!=DE20 or (AL19^AR19)!=B)
 c6=c8=0;ne17L=(~EL17)&M;ne17R=(~ER17)&M
 for w20 in F20:
  e16L=(c16L-w20)&M;e16R=(c16R-w20)&M;a12L=(c12L-w20)&M;a12R=(c12R-w20)&M
  e15L=(c15L-(ne18L&e16L))&M;e15R=(c15R-(ne18R&e16R))&M
  a11L=(e15L+(aaL^(axL&a12L))+ngL)&M;a11R=(e15R+(aaR^(axR&a12R))+ngR)&M
  er=(bd+((EL17&e16L)^(ne17L&e15L))-((ER17&e16R)^(ne17R&e15R))+((AR13&(a12R|a11R))|(a12R&a11R))-((AL13&(a12L|a11L))|(a12L&a11L)))&M
  if (er&63)==0:
   c6+=1
   if (er&255)==0: c8+=1
 return c6,c8,bf
def _delta_lcb99(p_cnt,q_cnt,n_l):
 if p_cnt<=0 or q_cnt<=0: return 0.0,0.0
 pp=p_cnt/float(n_l);pq=q_cnt/float(n_l);rho=pp/pq
 se2=((1.0-pp)/(pp*n_l))+((1.0-pq)/(pq*n_l))
 return rho,rho*math.exp(-2.326347874*math.sqrt(se2))
def _eval_trial(sb,ti):
 no=256 if ti==0 else 16;nl=no*256
 rtp=hashlib.sha256(sb+EID+b"prod"+struct.pack(">Q",ti)).digest()
 rtq=hashlib.sha256(sb+EID+b"qarm"+struct.pack(">Q",ti)).digest()
 rp=hashlib.shake_256(rtp).digest(no*24+32);rq=hashlib.shake_256(rtq).digest(no*60+32)
 p6=p8=q6=q8=bf=0
 for j in range(no):
  up=struct.unpack_from("<6I",rp,j*24)
  a,b,e=_outer_eval(up,True,None);p6+=a;p8+=b;bf+=e
  uq=struct.unpack_from("<15I",rq,j*60);c,d,e2=_outer_eval(uq[:6],False,uq[6:]);q6+=c;q8+=d;bf+=e2
 r6,l6=_delta_lcb99(p6,q6,nl);r8,l8=_delta_lcb99(p8,q8,nl)
 return{"n_outers_arm":no,"n_leaves_arm":nl,"prod_lo6":p6,"q_lo6":q6,"rho_lo6":round(r6,5),"lcb99_lo6":round(l6,5),
        "prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(r8,5),"lcb99_lo8":round(l8,5),"n_bridge_fail":bf,"complete":int(no>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(sb,ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v4_h4_eq19_live] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
