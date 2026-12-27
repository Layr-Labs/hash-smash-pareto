import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1;EID=b"r41-v6f-h4-h8-reduced-prod"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9F925B84;RW16=0xFD0C39AD
DW16=0xEEFFE000;DW15=0x09FE0000;DW14=0x7EABBE80;DW13=0x20C810A2;DW12=0xFFDFD000;DW11=0x0C03B9A8;DW5=0x81544080
K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7;K13=0x80DEB1FE;K12=0x72BE5D74
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
A17=(RCA+RW17)&M;E17=(RCE+RW17)&M;KW17L=(K17+RW17)&M;KW17R=(K17+RW17+B31)&M;KW16L=(K16+RW16)&M;KW16R=(K16+RW16+DW16)&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _solve_lo8(ar,a2r,al,a2l,er,e2r,el,e2l,caR,caL,ceR,ceL,rhs):
 out=[]
 for w in range(256):
  mR=(ar&a2r)^((ar^a2r)&((caR-w)&255));mL=(al&a2l)^((al^a2l)&((caL-w)&255))
  cR=(er&e2r)^(((~er)&255)&((ceR-w)&255));cL=(el&e2l)^(((~el)&255)&((ceL-w)&255))
  if ((mR+cL-mL-cR-rhs)&255)==0: out.append(w)
 return out
def _prod_ctx(st):
 u=[]
 for _ in range(8): st,z=r64(st);u.append(z&M)
 A16=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);AL15=db|A1_19;AR15=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M);EL16=gb|(E1_20|C2V);ER16=gb|(E2_20|C2V);hb=u[3]&(~ME19&M);EL15=hb|E1_19;ER15=hb
 ER14=u[4]|C4V;EL14=(ER14+DE18)&M;AL14=u[5];AR14=AL14^B31;w15=u[6];w14=u[7]
 a17s=(A17-S0(A16))&M;T17L=(a17s-MAJ(A16,AL15,AL14))&M;T17R=(a17s-MAJ(A16,AR15,AR14))&M
 AL13=(E17-T17L)&M;AR13=(E17-T17R)&M;EL13=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-KW17L)&M;ER13=(T17R-S1(ER16)-CH(ER16,ER15,ER14)-KW17R)&M
 T16L=(A16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(A16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;EL12=(T16L-S1(EL15)-CH(EL15,EL14,EL13)-KW16L)&M;ER12=(T16R-S1(ER15)-CH(ER15,ER14,ER13)-KW16R)&M
 T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;EL11=(T15L-S1(EL14)-CH(EL14,EL13,EL12)-K15-w15)&M;ER11=(T15R-S1(ER14)-CH(ER14,ER13,ER12)-K15-w15-DW15)&M
 T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AL11))&M
 AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M;EL10=(T14L-S1(EL13)-CH(EL13,EL12,EL11)-K14-w14)&M;ER10=(T14R-S1(ER13)-CH(ER13,ER12,ER11)-K14-w14-DW14)&M
 T13L=(AL13-S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MAJ(AR12,AR11,AR10))&M
 AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M;T12L=(AL12-S0(AL11)-MAJ(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-MAJ(AR11,AR10,AR9))&M
 AL8=(EL12-T12L)&M;AR8=(ER12-T12R)&M;T11L=(AL11-S0(AL10)-MAJ(AL10,AL9,AL8))&M;T11R=(AR11-S0(AR10)-MAJ(AR10,AR9,AR8))&M
 AL7=(EL11-T11L)&M;AR7=(ER11-T11R)&M;T10L=(AL10-S0(AL9)-MAJ(AL9,AL8,AL7))&M;T10R=(AR10-S0(AR9)-MAJ(AR9,AR8,AR7))&M
 AL6=(EL10-T10L)&M;AR6=(ER10-T10R)&M;T9L=(AL9-S0(AL8)-MAJ(AL8,AL7,AL6))&M;T9R=(AR9-S0(AR8)-MAJ(AR8,AR7,AR6))&M
 CE9L=(T13L-S1(EL12)-CH(EL12,EL11,EL10)-K13)&M;CE9R=(T13R-S1(ER12)-CH(ER12,ER11,ER10)-K13)&M
 w13=0x8F387479;EL9=(CE9L-w13)&M;ER9=(CE9R-w13-DW13)&M;AL5=(EL9-T9L)&M;AR5=(ER9-T9R)&M
 T8L=(AL8-S0(AL7)-MAJ(AL7,AL6,AL5))&M;T8R=(AR8-S0(AR7)-MAJ(AR7,AR6,AR5))&M
 CE8L=(T12L-S1(EL11)-CH(EL11,EL10,EL9)-K12)&M;CE8R=(T12R-S1(ER11)-CH(ER11,ER10,ER9)-K12)&M
 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((T11R-T11L)-(S1(ER10)-S1(EL10))-DW11)
 eq14_lo21=(((MAJ(AR8,AR7,AR6)-MAJ(AL8,AL7,AL6))-(CH(ER12,ER11,ER10)-CH(EL12,EL11,EL10)))&M21)
 return st,(AR6&255,AR5&255,AL6&255,AL5&255,ER10&255,ER9&255,EL10&255,EL9&255,(CE8R-T8R-DW12)&255,(CE8L-T8L)&255,(CE8R-DW12)&255,CE8L&255,rhs12&255),eq14_lo21
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 n_ctx=64 if ti==0 else 16
 p_sol=p_f4=q_sol=q_f4=h8_lo8_hits=0
 for _ in range(n_ctx):
  st,ctx,e14=_prod_ctx(st);rs=_solve_lo8(*ctx);p_sol+=len(rs)
  if (e14&0xFF)==0: h8_lo8_hits+=1
  for w in rs:
   if ((w^((w>>4)&15))&15)==0: p_f4+=1
  qu=[]
  for _ in range(13): st,z=r64(st);qu.append(z&255)
  rq=_solve_lo8(*qu);q_sol+=len(rq)
  for w in rq:
   if ((w^((w>>4)&15))&15)==0: q_f4+=1
 rho=round(p_sol/float(q_sol),4) if q_sol>0 else 1.0
 return {"h4_ctx":n_ctx,"h4_prod_sol8":p_sol,"h4_q_sol8":q_sol,"h4_rho_sol8":rho,"h4_prod_f4":p_f4,"h4_q_f4":q_f4,"h8_out_n":n_ctx,"h8_lo8_hits":h8_lo8_hits,"complete":1}
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6f_h4_h8_reduced] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
