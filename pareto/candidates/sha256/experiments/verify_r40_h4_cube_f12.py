import json,struct,sys
M=0xFFFFFFFF;B31=0x80000000;D4R=0x8013bf80;X12=0x676597b4;DW15=0xf0ffe000;D13R=0x7fec4080
D11=(0xffdfb000,0x00205000,0xffe05000,0x001fb000)
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def _ch32(e,f,g):return g^(e&(f^g))
def _maj32(a,b,c):return b^((a^b)&(c^b))
_P64=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311)
_IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P64[:8])
_K64=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P64)
def fips_sha256_empty_ok():
 w=[B31]+[0]*15
 for t in range(16,64):w.append((s1(w[t-2])+w[t-7]+s0(w[t-15])+w[t-16])&M)
 a,b,c,d,e,f,g,h=_IV
 for r in range(64):
  S1e=S1(e);S0a=S0(a)
  t1=(h+S1e+_ch32(e,f,g)+_K64[r]+w[r])&M;t2=(S0a+_maj32(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 out=tuple((_IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
 return int(out==(0xe3b0c442,0x98fc1c14,0x9afbf4c8,0x996fb924,0x27ae41e4,0x649b934c,0xa495991b,0x7852b855))
def sm64(st):
 z=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return z^(z>>31)
PM=(0xfabd5ed5,0x62150240,0x56bdbfbc,0x60051200,0x40011200,0x40010000)
PV=(0xb21d5e41,0x02010040,0x14111f08,0x60041200,0x40000200,0x00000000)
def unpack_b5(z0,z1,z2,z3):
 u0=((((z0>>0)&1)<<1)|(((z0>>1)&1)<<3)|(((z0>>2)&1)<<5)|(((z0>>3)&1)<<8)|(((z0>>4)&1)<<13)|(((z0>>5)&1)<<15)|(((z0>>6)&1)<<17)|(((z0>>7)&1)<<22)|(((z0>>8)&1)<<24)|(((z0>>9)&1)<<26))|0xb21d5e41
 u1=(((z0>>10)&0x3f)|(((z0>>16)&3)<<7)|(((z0>>18)&0x3f)<<10)|(((z0>>24)&1)<<17)|(((z0>>25)&1)<<19)|(((z0>>26)&0xf)<<21)|(((z0>>30)&3)<<26)|((z1&1)<<28)|(((z1>>1)&1)<<31))|0x02010040
 u2=(((z1>>2)&3)|(((z1>>4)&1)<<6)|(((z1>>5)&1)<<14)|(((z1>>6)&1)<<17)|(((z1>>7)&1)<<22)|(((z1>>8)&1)<<24)|(((z1>>9)&1)<<27)|(((z1>>10)&1)<<29)|(((z1>>11)&1)<<31))|0x14111f08
 u3=(((z1>>12)&0x1ff)|(((z1>>21)&3)<<10)|(((z1>>23)&7)<<13)|(((z1>>26)&1)<<17)|(((z1>>27)&0x1f)<<19)|((z2&0x1f)<<24)|(((z2>>5)&1)<<31))|0x60041200
 u4=(((z2>>6)&0x1ff)|(((z2>>15)&3)<<10)|(((z2>>17)&7)<<13)|(((z2>>20)&0xfff)<<17)|((z3&1)<<29)|(((z3>>1)&1)<<31))|0x40000200
 u5=(((z3>>2)&0xffff)|(((z3>>18)&0x1fff)<<17)|(((z3>>31)&1)<<31))
 return u0,u1,u2,u3,u4,u5
def did_t(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;a=t7^t1^t6;b=t8^t1^p8^t6
 return(b<<1)|(a^b)
def rc_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;c8=p8^(t1&t2&t3)
 return 4|(t0<<3)|((t0^1)<<4)|(0xE0 if t1 else 0)|(t2<<8)|(t3<<9)|(0xC00 if c8 else 0)|((c8^1)<<12)|(t4<<13)|((t4^1)<<14)|(t5<<16)|(0x60000 if not t5 else 0)|(3<<20)|(0xC00000 if t6 else 0)|((t6^1)<<24)|(0x1E000000 if t7 else 0)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)
def vvu_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3
 v=(t0<<2)|((t1^1)<<4)|(t1<<5)|((1^t1^t2)<<7)|(0x300 if not p8 else 0)|(p8<<10)|(t4<<12)|(0x18000 if not t5 else 0)|(t5<<18)|((t6^1)<<21)|(t6<<22)|(0x3000000 if not t7 else 0)|(t7<<26)|((t8^1)<<29)|(t8<<30)
 return(~v)&X12
def chk_t(t):
 d=did_t(t);d11=D11[d];d12=(rc_t(t)-D4R)&M;vv=vvu_t(t)
 t0=t&1;t1=(t>>1)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1
 ub0=(vv&0xB4)|9;ub1=((vv>>8)&0x97)|0x20
 ub2=((vv>>16)&0x65)|((1^t1^t7)<<1)|8|((1^t1^t6)<<4)|((t0^t1^t6^t7)<<7)
 ub3=((vv>>24)&0x67)|((1^t5^t8)<<3)|16|((1^t5^t7)<<7)
 w12=(~(ub0|(ub1<<8)|(ub2<<16)|(ub3<<24)))&M
 return d,int(((s0((w12+d12)&M)-s0(w12)+2*d11)&M)==0)
def chk_w16_cancel(d):
 w16=W16T[d];ok0=((s0((w16+B31)&M)-s0(w16)+DW15)&M)==0;ok1=((s1((w16+B31)&M)-s1(w16)+D11[d])&M)==0
 return int(ok0 and ok1)
# Compact exact Phase-1 B5_K20 f13 leaf-counting DFS (matches w1_run_outer_128x512 bit-for-bit!)
def d13_p(p):return 0x80144080^(0x001f8000 if p&1 else 0)^(0xffe07f00 if p&2 else 0)^(0x00007f00 if p&16 else 0)
def w14_p(p):return 0x8b30c9ea^(0x40600200 if p&1 else 0)^(0xa1914a00 if p&2 else 0)^(0x00011000 if p&4 else 0)^(0x40100200 if p&8 else 0)^(0x0000d000 if p&16 else 0)
def build_oc(u):
 kw15l=(0xc19bf174+0xb0577440)&M;kw15r=(kw15l+DW15)&M;kw13=(0x80deb1fe-1)&M
 A15,AL14,EL15,EL14,ER13,AL13=u
 AR14=(AL14&~0x22140240)|0x20140200;ER15=(EL15&~0x00082200)|0x00082000
 ER14=EL14&~0x20040200;EL13=(ER13+0x7ffffe00)&M;AR13=AL13^B31
 a16s=(0x9e3abecc-S0(A15))&M
 T16L=(a16s-_maj32(A15,AL14,AL13))&M;T16Rp=(a16s-_maj32(A15,AR14,AR13))&M;T16R=T16Rp^B31
 AL12=(0xe1796865-T16L)&M;AR12=(0xe1796865-T16Rp)&M
 EL12=(T16L-_ch32(EL15,EL14,EL13)-S1(EL15))&M;ER12=(T16R-_ch32(ER15,ER14,ER13)-S1(ER15))&M
 T15L=(A15-S0(AL14)-_maj32(AL14,AL13,AL12))&M;T15R=(A15-S0(AR14)-_maj32(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
 EL11=(T15L-kw15l-S1(EL14)-_ch32(EL14,EL13,EL12))&M;ER11=(T15R-kw15r-S1(ER14)-_ch32(ER14,ER13,ER12))&M
 AL10=(EL14-AL14+S0(AL13)+_maj32(AL13,AL12,AL11))&M;AR10=(ER14-AR14+S0(AR13)+_maj32(AR13,AR12,AR11))&M
 T13L=(AL13-S0(AL12)-_maj32(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-_maj32(AR12,AR11,AR10))&M
 AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M
 T12L=(AL12-S0(AL11)-_maj32(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-_maj32(AR11,AR10,AR9))&M
 AL8=(EL12-T12L)&M;AR8=(ER12-T12R)&M
 T11L=(AL11-S0(AL10)-_maj32(AL10,AL9,AL8))&M;T11R=(AR11-S0(AR10)-_maj32(AR10,AR9,AR8))&M
 AL7=(EL11-T11L)&M;AR7=(ER11-T11R)&M
 hEL10=(EL14-AL10-0x9bdc06a7-S1(EL13)-_ch32(EL13,EL12,EL11))&M
 hER10=(ER14-AR10-(0x9bdc06a7+0x0a020000)-S1(ER13)-_ch32(ER13,ER12,ER11))&M
 hT10L=(AL10-S0(AL9)-_maj32(AL9,AL8,AL7))&M;hT10R=(AR10-S0(AR9)-_maj32(AR9,AR8,AR7))&M
 hT9L=(AL9-S0(AL8))&M;hT9R=(AR9-S0(AL8))&M;hEL9=(T13L-kw13-S1(EL12))&M;hER9=(T13R-kw13-S1(ER12))&M
 brhs=(T12L-T12R+S1(ER11)-S1(EL11)+AR8-S0(AR7)-AL8+S0(AL7))&M
 return (hEL10,hER10,hT10L,hT10R,hT9L,hT9R,hEL9,hER9,AL8&AL7,AL8^AL7,AR8&AR7,AR8^AR7,EL12&EL11,(~EL12)&M,ER12&ER11,(~ER12)&M,AR7,AL7,ER11,EL11,(~ER11)&M,(~EL11)&M,brhs)
def make_pb(oc,p,m4):
 hEL10,hER10,hT10L,hT10R,hT9L,hT9R,hEL9,hER9,al87m,al87x,ar87m,ar87x,el12m,el12n,er12m,er12n,AR7,AL7,ER11,EL11,e1e,e2e,brhs=oc
 w14=w14_p(p)^(0x2000 if m4&1 else 0)^(0x40000 if m4&2 else 0);d13=d13_p(p)
 EL10=(hEL10-w14)&M;ER10=(hER10-w14)&M;AL6=(EL10-hT10L)&M;AR6=(ER10-hT10R)&M
 T9L=(hT9L-(al87m|(al87x&AL6)))&M;T9R=(hT9R-(ar87m|(ar87x&AR6)))&M
 EL9=(hEL9-(el12m|(el12n&EL10)))&M;ER9=(hER9-d13-(er12m|(er12n&ER10)))&M
 return (AR7&AR6,AR7^AR6,AL7&AL6,AL7^AL6,ER11&ER10,e1e,EL11&EL10,e2e,(ER9-T9R)&M,(EL9-T9L)&M,ER9,EL9,(D13R-d13)&M,brhs)
_RF=(-1,0,1,-1,-2,-1,-3,-3,-1,-1,-4,-4,-5,-1,-6,0,-7,-8,-8,0,1,1,-1,-9,-10,-1,-11,-11,-11,-12,-13,-14)
_TS=(-1,-1,-1,0,-1,1,-1,-1,2,3,-1,-1,-1,4,-1,-1,5,-1,-1,-1,-1,-1,6,-1,-1,7,-1,-1,-1,-1,8,-1)
def count_f13_outer(c0,c1,c2,c3):
 oc=build_oc(unpack_b5(c0,c1,c2,c3));tot=0;ab6=0;ab8=0
 def rec(pb,b,p,m4,st,w,t):
  nonlocal tot,ab6,ab8
  if b==7:ab6=1
  elif b==9:ab8=1
  a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ca1k,ca2k,be1k,be2k,dpk,brk=pb
  q1=st&1;q0=(st>>1)&1;ca1=(st>>2)&1;ca2=(st>>3)&1;ce1=(st>>4)&1;ce2=(st>>5)&1;cr1=(st>>6)&1;cr2=(st>>7)&1
  p0=p&1;p1=(p>>1)&1;q7=((p>>4)&1)^p1
  if b==7:wbs=(q7,)
  elif b==9:wbs=(((w>>5)&1)^(t&1)^(p1^1),)
  elif b==14:wbs=(p0^1,)
  elif b==15 or b==18:wbs=(p0,)
  elif b==20:wbs=(p1,)
  elif b==22:wbs=((((t>>1)&1)^((w>>7)&1)^((w>>11)&1))^1,)
  elif b==24:wbs=((((w>>3)&1)^((w>>20)&1)^((t>>5)&1))^1,)
  elif b==25:wbs=(((t>>1)&1)^((t>>2)&1)^((w>>10)&1)^((w>>14)&1),)
  elif b==26:wbs=((((w>>11)&1)^((w>>15)&1)^((((t>>1)&1)&((t>>2)&1))^((t>>3)&1)))^1,)
  elif b==28:wbs=((((t>>6)&1)^((w>>7)&1)^((w>>24)&1))^1,)
  elif b==30:wbs=((((t>>4)&1)^((w>>15)&1)^((w>>19)&1))^1,)
  elif b==31:wbs=((((t>>7)&1)^((w>>10)&1)^((w>>27)&1))^1,)
  else:wbs=(0,1)
  rfi=_RF[b];ts=_TS[b]
  if rfi>=0:rf=rfi
  elif rfi==-1:rf=-1
  elif rfi==-2:rf=(t&1)^1
  elif rfi==-3:rf=(t>>1)&1
  elif rfi==-4:t1_=(t>>1)&1;t2_=(t>>2)&1;t3_=(t>>3)&1;rf=(t1_&t2_)^t3_^(t1_&t2_&t3_)
  elif rfi==-5:t1_=(t>>1)&1;t2_=(t>>2)&1;t3_=(t>>3)&1;rf=((t1_&t2_)^t3_^(t1_&t2_&t3_))^1
  elif rfi==-6:rf=((t>>4)&1)^1
  elif rfi==-7:rf=((w>>1)&1)^((w>>7)&1)^((w>>11)&1)^((t>>1)&1)^p0
  elif rfi==-8:rf=((t>>5)&1)^1
  elif rfi==-9:rf=(t>>6)&1
  elif rfi==-10:rf=((t>>6)&1)^1
  elif rfi==-11:rf=(t>>7)&1
  elif rfi==-12:rf=((t>>7)&1)^1
  elif rfi==-13:rf=(((w>>4)&1)^p0)^1
  else:rf=((t>>8)&1)^1
  dpb=(dpk>>b)&1;brb=(brk>>b)&1;ba1=(ca1k>>b)&1;ba2=(ca2k>>b)&1;be1=(be1k>>b)&1;be2=(be2k>>b)&1
  m1=(a1m>>b)&1;x1=(a1x>>b)&1;m2=(a2m>>b)&1;x2=(a2x>>b)&1;eb1=(e1b>>b)&1;ee1=(e1e>>b)&1;eb2=(e2b>>b)&1;ee2=(e2e>>b)&1
  ta1=ca1^ba1;ta2=ca2^ba2;te1=ce1^be1;te2=ce2^be2
  for wb in wbs:
   ub=wb^1
   A=m1^(x1&(ta1^ub));B=eb2^(ee2&(te2^ub));nC=(m2^(x2&(ta2^ub)))^1;nD=(eb1^(ee1&(te1^ub)))^1
   t1=A^B;s1_=t1^nC;t2=s1_^nD
   if b==0:
    nr=brb^1
    if not(t2^nr):continue
    rcb=0;s1u=0;ncr1=0;ncr2=0
   elif rf>=0:
    rcb=rf;s1u=rcb^dpb^cr1;nr=(brb^s1u^cr2)^1
    if not(t2^q0^nr):continue
    ncr1=(dpb&cr1)|(rcb&(dpb^cr1));ncr2=(brb&cr2)|(s1u&(brb^cr2))
   else:
    nr=t2^q0;s1u=nr^brb^cr2;rcb=s1u^dpb^cr1
    ncr1=(dpb&cr1)|(rcb&(dpb^cr1));ncr2=(brb&cr2)|(s1u&(brb^cr2))
   if b==31:tot+=1;continue
   c1_=(A&B)|(t1&nC);c2_=(s1_&nD)^(q0&(nr if(b==0 or rf>=0)else t2));t3=q1^c1_
   nq0=t3^c2_;nq1=(q1&c1_)|(t3&c2_)
   nst=nq1|(nq0<<1)|(((ca1&ba1)|(ub&ta1))<<2)|(((ca2&ba2)|(ub&ta2))<<3)|(((ce1&be1)|(ub&te1))<<4)|(((ce2&be2)|(ub&te2))<<5)|(ncr1<<6)|(ncr2<<7)
   nw=w|(wb<<b);nt=(t|(rcb<<ts))if ts>=0 else t
   if b==12:
    rec(pb,13,p,m4,nst,nw,nt);rec(make_pb(oc,p,m4|1),13,p,m4|1,nst,nw,nt)
   elif b==17:
    rec(pb,18,p,m4,nst,nw,nt);rec(make_pb(oc,p,m4|2),18,p,m4|2,nst,nw,nt)
   else:
    rec(pb,b+1,p,m4,nst,nw,nt)
 for q7 in (0,1):
  ab6=0;ab8=0
  for p1 in (0,1):
   for q9 in (0,1):
    if (p1|q9) and not ab8:p1=2;break
    p00=(p1<<1)|((q9^p1)<<3)|((q7^p1)<<4)
    for pi in (0,4,9,13):
     p=p00^pi;rec(make_pb(oc,p,0),0,p,0,1,0,0)
    if q7==0 and not ab6:return tot
   if p1==2:break
 return tot
# Fixed KAT outer (0x45ce50e8, 0x161922c6, 0xa1697b60, 0xad760caf) verified == 7 f13 leaves in w1_run_outer_128x512!
KAT_OUTER=(0x45ce50e8,0x161922c6,0xa1697b60,0xad760caf)
def rt(sb,ti):
 fips_ok=fips_sha256_empty_ok()
 t_s=struct.unpack('<H',sb[:2])[0]&511;d_s,ok_s=chk_t(t_s);w16_ok=chk_w16_cancel(d_s)
 kat_f13=count_f13_outer(*KAT_OUTER);kat_ok=int(kat_f13==7)
 st=int.from_bytes((sb+struct.pack('>Q',ti))[:8],'big')^0x9E3779B948653201
 n_out=64 if ti==0 else 4;mbad=0;d_hist=[0,0,0,0];parity_hits=0;f13_sum=0
 for _ in range(n_out):
  st=sm64(st);z0=st&M;z1=(st>>32)&M;st=sm64(st);z2=st&M;z3=(st>>32)&M
  u=unpack_b5(z0,z1,z2,z3)
  if any((u[i]&PM[i])!=PV[i]for i in range(6)):mbad+=1
  tj=z0&511;dj,pj=chk_t(tj);d_hist[dj]+=1;parity_hits+=pj
  if not chk_w16_cancel(dj):mbad+=1
  f13_sum+=count_f13_outer(z0,z1,z2,z3)
 if ti==0:
  cnt=[0,0,0,0];bad=0;wbad=0
  for t in range(512):d,ok=chk_t(t);cnt[d]+=1;bad+=1-ok
  for d in range(4):wbad+=1-chk_w16_cancel(d)
  ok_all=int(fips_ok and kat_ok and cnt==[128,128,128,128] and bad==0 and wbad==0 and mbad==0 and parity_hits==n_out and ok_s and w16_ok and f13_sum>=1)
  return{'exploratory_h4_only':1,'fips_empty_ok':fips_ok,'balanced_128':int(cnt==[128,128,128,128]),'parity_bad':bad,'w16_s0s1_cancel_ok':int(wbad==0),'kat_f13_ok':kat_ok,'live_outers':n_out,'live_f13_leaves':f13_sum,'live_mask_bad':mbad,'live_parity_hits':parity_hits,'live_did_min':min(d_hist),'complete':ok_all}
 ok_all=int(fips_ok and kat_ok and ok_s and w16_ok and mbad==0 and parity_hits==n_out)
 return{'exploratory_h4_only':1,'fips_empty_ok':fips_ok,'kat_f13_ok':kat_ok,'did':d_s,'parity_ok':ok_s,'w16_s0s1_cancel_ok':w16_ok,'live_outers':n_out,'live_f13_leaves':f13_sum,'live_mask_bad':mbad,'live_parity_hits':parity_hits,'complete':ok_all}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
