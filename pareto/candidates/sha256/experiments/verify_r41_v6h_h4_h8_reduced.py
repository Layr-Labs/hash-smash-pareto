import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r41-v6h-h4-h8-reduced-3w"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9F925B84;RW16=0xFD0C39AD
DW16=0xEEFFE000;DW15=0x09FE0000;DW14=0x7EABBE80;DW13=0x20C810A2;DW12=0xFFDFD000;DW11=0x0C03B9A8;DW5=0x81544180
K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7;K13=0x80DEB1FE;K12=0x72BE5D74
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
A17=(RCA+RW17)&M;E17=(RCE+RW17)&M;KW17L=(K17+RW17)&M;KW17R=(K17+RW17+B31)&M;KW16L=(K16+RW16)&M;KW16R=(K16+RW16+DW16)&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _count_3w(ar,a2r,al,a2l,er,e2r,el,e2l,caR,caL,ceR,ceL,rhs):
 """Exact 8/12/16-bit solution counts for eq12 mod 2^W via single-pass 16-bit carry-automaton DP."""
 dp={0:1};c8=c12=0
 for b in range(16):
  mar=(ar>>b)&1;m2r=(a2r>>b)&1;mal=(al>>b)&1;m2l=(a2l>>b)&1
  mer=(er>>b)&1;e2rb=(e2r>>b)&1;mel=(el>>b)&1;e2lb=(e2l>>b)&1
  k0=(caR>>b)&1;k1=(caL>>b)&1;k2=(ceR>>b)&1;k3=(ceL>>b)&1;rb=(rhs>>b)&1
  mR0=mar&m2r;mRx=mar^m2r;mL0=mal&m2l;mLx=mal^m2l
  cR0=mer&e2rb;cRx=mer^1;cL0=mel&e2lb;cLx=mel^1
  ndp={}
  for s,cnt in dp.items():
   b0=s&1;b1=(s>>1)&1;b2=(s>>2)&1;b3=(s>>3)&1;c=(s>>4)-2
   for w in (0,1):
    d0=k0-w-b0;v0=d0&1;nb0=1 if d0<0 else 0
    d1=k1-w-b1;v1=d1&1;nb1=1 if d1<0 else 0
    d2=k2-w-b2;v2=d2&1;nb2=1 if d2<0 else 0
    d3=k3-w-b3;v3=d3&1;nb3=1 if d3<0 else 0
    sm=(mR0^(mRx&v0))+(cL0^(cLx&v3))-(mL0^(mLx&v1))-(cR0^(cRx&v2))-rb+c
    if (sm&1)==0:
     ns=nb0|(nb1<<1)|(nb2<<2)|(nb3<<3)|(((sm>>1)+2)<<4)
     ndp[ns]=ndp.get(ns,0)+cnt
  dp=ndp
  if not dp: break
  if b==7: c8=sum(dp.values())
  elif b==11: c12=sum(dp.values())
 c16=sum(dp.values())
 return c8,c12,c16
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
 T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AR11))&M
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
 eq14_lo8=((MAJ(AR8,AR7,AR6)-MAJ(AL8,AL7,AL6))-(CH(ER12,ER11,ER10)-CH(EL12,EL11,EL10)))&255
 return st,(AR6&65535,AR5&65535,AL6&65535,AL5&65535,ER10&65535,ER9&65535,EL10&65535,EL9&65535,(CE8R-T8R-DW12)&65535,(CE8L-T8L)&65535,(CE8R-DW12)&65535,CE8L&65535,rhs12&65535),eq14_lo8
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 n_ctx=1024 if ti==0 else 64
 p8=p12=p16=q8=q12=q16=h8_hits=0
 for _ in range(n_ctx):
  st,ctx,e14=_prod_ctx(st);a8,a12,a16=_count_3w(*ctx)
  p8+=a8;p12+=a12;p16+=a16
  if e14==0: h8_hits+=1
  qu=[]
  for _ in range(13): st,z=r64(st);qu.append(z&65535)
  b8,b12,b16=_count_3w(*qu);q8+=b8;q12+=b12;q16+=b16
 r8=round(p8/float(q8),4) if q8>0 else 1.0
 r12=round(p12/float(q12),4) if q12>0 else 1.0
 r16=round(p16/float(q16),4) if q16>0 else 1.0
 return {"h4_ctx":n_ctx,"p_sol8":p8,"q_sol8":q8,"rho8":r8,"p_sol12":p12,"q_sol12":q12,"rho12":r12,"p_sol16":p16,"q_sol16":q16,"rho16":r16,"h8_lo8_hits":h8_hits,"complete":1}
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6h_h4_h8_reduced] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
