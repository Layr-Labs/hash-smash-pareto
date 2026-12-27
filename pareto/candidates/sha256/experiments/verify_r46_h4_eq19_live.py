import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;EID=b"r46-p10-h4-eq19-live-v1"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW19=0x0A7441E5
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW10=0x54F956D5
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=E1_21=0x20040200;DE20=0x7FFFFE00
K22=0x5CB0A9DC;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M;K20R=(K20+DW20)&M
F20_BASE=0x16659A9B;F20_BAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000)
C17_S1=7471.0;C17_S2=32325.0;C17_N=400000000.0
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
CH=lambda e,f,g:g^(e&(f^g));MAJ=lambda a,b,c:(a&(b|c))|(b&c)
_F20W=[F20_BASE]
for _bv in F20_BAS: _F20W+=[_x^_bv for _x in _F20W]
_R64=((1<<(33*64))-1)//((1<<33)-1);_M64=_R64*M;_B32=_R64<<32;_F20V=0;_C6=_R64*0x3F;_H6=_R64<<6;_C8=_R64*0xFF;_H8=_R64<<8
_R9=((1<<(9*64))-1)//((1<<9)-1);_M9=_R9*0xFF;_B8=_R9<<8;_F9V=0;_C69=_R9*0x3F;_H69=_R9<<6;_C89=_R9*0xFF;_H89=_R9<<8
for _i,_w in enumerate(_F20W): _F20V|=_w<<(33*_i);_F9V|=(_w&0xFF)<<(9*_i)
_P32=(_R64,_M64,_B32,_F20V,_C6,_H6,_C8,_H8,M)
_P08=(_R9,_M9,_B8,_F9V,_C69,_H69,_C89,_H89,0xFF)
def _eval64(o,P):
 r,ms,bs,fv,c6m,h6m,c8m,h8m,wm=P
 cEL16,cER16,cAL12,cAR12,E15L,E15R,n18L,n18R,T15L,T15R,a14L,a14R,AL13,AR13,EL17,ER17,rhs=o
 EL16=((((cEL16&wm)*r)|bs)-fv)&ms;ER16=((((cER16&wm)*r)|bs)-fv)&ms
 AL12=((((cAL12&wm)*r)|bs)-fv)&ms;AR12=((((cAR12&wm)*r)|bs)-fv)&ms
 EL15=((((E15L&wm)*r)|bs)-(((n18L&wm)*r)&EL16))&ms;ER15=((((E15R&wm)*r)|bs)-(((n18R&wm)*r)&ER16))&ms
 AL11=((EL15|bs)-(((((T15L&wm)*r)|bs)-(((a14L&wm)*r)&AL12))&ms))&ms
 AR11=((ER15|bs)-(((((T15R&wm)*r)|bs)-(((a14R&wm)*r)&AR12))&ms))&ms
 aL=(AL13&wm)*r;aR=(AR13&wm)*r;eL=(EL17&wm)*r;eR=(ER17&wm)*r
 majR=(aR&AR12)^((aR^AR12)&AR11);majL=(aL&AL12)^((aL^AL12)&AL11)
 chR=ER15^(eR&(ER16^ER15));chL=EL15^(eL&(EL16^EL15))
 err=((((((majR|bs)-majL)&ms)|bs)-(((chR|bs)-chL)&ms))&ms)
 err=((err|bs)-((rhs&wm)*r))&ms
 return bin((~((err&c6m)+c6m))&h6m).count("1"),bin((~((err&c8m)+c8m))&h8m).count("1"),err&M
def _mk_prod_o(u0,u1,u2,u3,u4,u5):
 m=M;s0=S0;s1=S1;A21=(u0&(~CXA&m))|RAPM;db=u1&(~MA21&m);AL20=db|A1_21;AR20=db|A2_21
 gb=u2&(~ME22&m);EL21=gb|E1_22;ER21=gb|E2_22;hb=u3&(~ME21&m);EL20=hb|E1_21;ER20=hb
 ER19=u4;EL19=(ER19+DE20)&m;AL19=u5;AR19=AL19^B
 a22s=(A22-s0(A21))&m;T22L=(a22s-((A21&(AL20|AL19))|(AL20&AL19)))&m;T22R=(a22s-((A21&(AR20|AR19))|(AR20&AR19)))&m
 AL18=(E22-T22L)&m;AR18=(E22-T22R)&m;EL18=(T22L-s1(EL21)-(EL19^(EL21&(EL20^EL19)))-KW22L)&m;ER18=(T22R-s1(ER21)-(ER19^(ER21&(ER20^ER19)))-KW22R)&m
 T21L=(A21-s0(AL20)-((AL20&(AL19|AL18))|(AL19&AL18)))&m;T21R=(A21-s0(AR20)-((AR20&(AR19|AR18))|(AR19&AR18)))&m
 AL17=(EL21-T21L)&m;AR17=(ER21-T21R)&m;EL17=(T21L-s1(EL20)-(EL18^(EL20&(EL19^EL18)))-KW21L)&m;ER17=(T21R-s1(ER20)-(ER18^(ER20&(ER19^ER18)))-KW21R)&m
 T20L=(AL20-s0(AL19)-((AL19&(AL18|AL17))|(AL18&AL17)))&m;T20R=(AR20-s0(AR19)-((AR19&(AR18|AR17))|(AR18&AR17)))&m
 AL16=(EL20-T20L)&m;AR16=(ER20-T20R)&m;cEL16=(T20L-s1(EL19)-(EL17^(EL19&(EL18^EL17)))-K20)&m;cER16=(T20R-s1(ER19)-(ER17^(ER19&(ER18^ER17)))-K20R)&m
 T19L=(AL19-s0(AL18)-((AL18&(AL17|AL16))|(AL17&AL16)))&m;T19R=(AR19-s0(AR18)-((AR18&(AR17|AR16))|(AR17&AR16)))&m
 AL15=(EL19-T19L)&m;AR15=(ER19-T19R)&m;T18L=(AL18-s0(AL17)-((AL17&(AL16|AL15))|(AL16&AL15)))&m;T18R=(AR18-s0(AR17)-((AR17&(AR16|AR15))|(AR16&AR15)))&m
 AL14=(EL18-T18L)&m;AR14=(ER18-T18R)&m;T17L=(AL17-s0(AL16)-((AL16&(AL15|AL14))|(AL15&AL14)))&m;T17R=(AR17-s0(AR16)-((AR16&(AR15|AR14))|(AR15&AR14)))&m
 AL13=(EL17-T17L)&m;AR13=(ER17-T17R)&m;T16L=(AL16-s0(AL15)-((AL15&(AL14|AL13))|(AL14&AL13)))&m;T16R=(AR16-s0(AR15)-((AR15&(AR14|AR13))|(AR14&AR13)))&m
 T14Lb=(AL14-s0(AL13))&m;T14Rb=(AR14-s0(AR13))&m;CE14Lb=(T18L-s1(EL17)-K18)&m;CE14Rb=(T18R-s1(ER17)-K18)&m
 return (cEL16,cER16,(cEL16-T16L)&m,(cER16-T16R)&m,(T19L-s1(EL18)-(EL18&EL17)-KW19L)&m,(T19R-s1(ER18)-(ER18&ER17)-KW19R)&m,
         (~EL18)&m,(~ER18)&m,(AL15-s0(AL14)-(AL14&AL13))&m,(AR15-s0(AR14)-(AR14&AR13))&m,AL14^AL13,AR14^AR13,
         AL13,AR13,EL17,ER17,(DW10-(CE14Rb-CE14Lb-DW18)+(T14Rb-T14Lb))&m)
def _delta_lcb99(p_cnt,q_cnt,n_arm):
 if p_cnt<=0 or q_cnt<=0: return 0.0,0.0
 pp=p_cnt/float(n_arm);pq=q_cnt/float(n_arm);rho=pp/pq
 se2=((1.0-pp)/(pp*n_arm))+((1.0-pq)/(pq*n_arm))
 return rho,rho*math.exp(-2.326347874*math.sqrt(se2))
def _eval_trial(seed_b,ti):
 n_out=4096 if ti==0 else 640;n_arm=n_out*64
 rtp=hashlib.sha256(seed_b+EID+b"prod"+struct.pack(">Q",ti)).digest()
 rtq=hashlib.sha256(seed_b+EID+b"qarm"+struct.pack(">Q",ti)).digest()
 raw_p=hashlib.shake_256(rtp).digest(n_out*24+32);raw_q=hashlib.shake_256(rtq).digest(n_out*68+32)
 p6=q6=p8=q8=bf=0;uf=struct.unpack_from;p08=_P08;p32=_P32
 for j in range(n_out):
  op=_mk_prod_o(*uf("<6I",raw_p,j*24))
  oq=uf("<17I",raw_q,j*68)
  if ti==0 and j<16:
   a,b,e0p=_eval64(op,p32);c,d,_=_eval64(oq,p32);p6+=a;p8+=b;q6+=c;q8+=d
   w0=F20_BASE;EL16=(op[0]-w0)&M;ER16=(op[1]-w0)&M;AL12=(op[2]-w0)&M;AR12=(op[3]-w0)&M
   EL15=(op[4]-(op[6]&EL16))&M;ER15=(op[5]-(op[7]&ER16))&M
   AL11=(EL15-((op[8]-(op[10]&AL12))&M))&M;AR11=(ER15-((op[9]-(op[11]&AR12))&M))&M
   es=((MAJ(op[13],AR12,AR11)-MAJ(op[12],AL12,AL11))-(CH(op[15],ER16,ER15)-CH(op[14],EL16,EL15))-op[16])&M
   if es!=e0p: bf+=1
  else:
   a,b,_=_eval64(op,p08);c,d,_=_eval64(oq,p08);p6+=a;p8+=b;q6+=c;q8+=d
 rho6,lcb6=_delta_lcb99(p6,q6,n_arm);rho8,lcb8=_delta_lcb99(p8,q8,n_arm)
 obs={"n_arm":n_arm,"prod_lo6":p6,"q_lo6":q6,"rho_lo6":round(rho6,5),"lcb99_lo6":round(lcb6,5),
      "prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(rho8,5),"lcb99_lo8":round(lcb8,5),"n_bridge_fail":bf,"complete":1}
 if ti==0:
  mu=C17_S1/C17_N;vr=(C17_S2-C17_S1*mu)/(C17_N-1.0);lg=math.log(200.0)
  eb99=-math.log2(mu-(math.sqrt(2.0*vr*lg/C17_N)+7.0*32.0*lg/(3.0*(C17_N-1.0))))
  obs["f20_card_exact"]=len(set(_F20W));obs["c32_eb99_b"]=round(eb99,6)
 return obs
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(sb,ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_h4_eq19_live] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
