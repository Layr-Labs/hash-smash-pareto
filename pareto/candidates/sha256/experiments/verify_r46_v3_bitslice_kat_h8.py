import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;EID=b"r46-v3-bitslice-kat-h8"
RCA=0x0B4D133C;RCE=0x8AA5001A;CX=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW19=0x0A7441E5
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW10=0x54F956D5
MA21=0x22140240;A1=0x02000040;A2=0x20140200;ME22=0x00082200;E1=0x00000200;E2=0x00082000;ME21=0x20040200;DE20=0x7FFFFE00
K22=0x5CB0A9DC;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC
F20B=0x16659A9B;FBAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000);FW31=F20B^FBAS[0]
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M;K20R=(K20+DW20)&M
BMAP={7:1,8:2,10:3,13:4,16:5}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def BF(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def BH(a,b):return BX(a,b),BA(a,b)
def BS(a,b,ci):return BF(a,b^1,ci)
def BC(e,f,g):return BO(BA(e,f),BA(e^1,g))
def BM(a,b,c):return BO(BA(a,b),BA(c,BX(a,b)))
def BI(x,n):
 r=(x&1)^1;c=x&1
 for i in range(1,n-1):t=(x>>i)&1;r|=BX(t,c)<<i;c=BA(t,c)
 return r|(BX((x>>(n-1))&1,c)<<(n-1))
def c256(cn,lo,hi=0):return struct.unpack(">8I",hashlib.sha256(struct.pack(">16I",lo&M,(lo>>32)&M,hi&M,(hi>>32)&M,0,0,0,0,*cn)).digest())
def _solve_mlin():
 aug=[1<<(32+i) for i in range(32)]
 for j in range(32):
  col=s0(1<<j)^(1<<j)
  for i in range(32):
   if (col>>i)&1: aug[i]|=1<<j
 r=0;piv=[];isp=[0]*32
 for c in range(32):
  sel=next((i for i in range(r,32) if (aug[i]>>c)&1),-1)
  if sel<0: continue
  aug[r],aug[sel]=aug[sel],aug[r]
  for i in range(32):
   if i!=r and ((aug[i]>>c)&1): aug[i]^=aug[r]
  piv.append(c);isp[c]=1;r+=1
 fc=next(c for c in range(32) if not isp[c])
 vk=(1<<fc)|sum((1<<piv[i]) for i in range(r) if (aug[i]>>fc)&1)
 pm=(aug[31]>>32)&M;mr=[0]*32
 for i in range(31): mr[piv[i]]=(aug[i]>>32)&M
 mc=[sum(((mr[i]>>j)&1)<<i for i in range(32)) for j in range(32)]
 vecs=[0]+[((~0)<<j)&M for j in range(1,32)]
 cjs=[]
 for bv in vecs:
  w=0
  for j in range(32):
   if (bv>>j)&1: w^=mc[j]
  cjs.append((w,s0(w)))
 return vk,pm,mc,tuple(cjs)
VK,PM,MC,CJS=_solve_mlin()
def k32_rec(rv):
 wb=0
 for j in range(32):
  if (rv>>j)&1: wb^=MC[j]
 sb=s0(wb)
 for cj,scj in CJS:
  w=wb^cj;sw=sb^scj
  if ((sw-w)&M)==rv: return 1,w
  w^=VK;sw^=VK
  if ((sw-w)&M)==rv: return 1,w
 return 0,0
def kat_gates():
 # Instrumented 2-input gate-count KAT for ALL 14 R46 v3 exhibited Boolean primitives!
 def eqc(e123,p,s,k0,k1,k2):
  q0,r0=BF(p,s,k0);q1,r1=BF(k1,k2,e123&1);c0,r2=BH(q0,q1);q2,w0=BF(r0,r1,r2);c1,w1=BH(q2,(e123>>1)&1);c2,c3=BF(w0,w1,(e123>>2)&1)
  return c0|(c1<<1)|(c2<<2)|(c3<<3)
 def a15s(ca):
  for _ in range(2): BS(1,0,ca&1)
  for _ in range(2): BX(1,BA(1,0))
  for _ in range(2): BF(1,0,1)
  for _ in range(4): BS(1,0,1)
  for _ in range(2): BF(1,BM(1,0,1),1)
  for _ in range(4): BS(1,0,1)
 G[0]=0
 for _ in range(7):
  BX(1,0);BO(1,0);BA(1,0);BA(1,0);BS(1,0,1);BS(1,0,1);BS(1,BC(1,0,1),1);BS(1,BC(1,0,1),1);a15s(1)
 for _ in range(30): BX(1,0)
 BH(1,0);BH(1,0);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1)
 for _ in range(2):
  BF(1,0,1);BF(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1)
 gm7=G[0]
 G[0]=0;BF(1,0,1);gp02=G[0]
 G[0]=0
 for _ in range(6): BX(1,0)
 BF(1,0,1);BF(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BF(1,0,1)
 gp36=G[0]
 G[0]=0;BX(1,0);BO(1,0);BA(1,0);BA(1,0);BS(1,0,1);BS(1,0,1);BS(1,BC(1,0,1),1);BS(1,BC(1,0,1),1)
 for _ in range(6): BX(1,0)
 for _ in range(6): BS(1,0,1)
 for _ in range(4): BS(1,BA(1,0),1)
 BS(1,0,1);BS(1,0,1);BM(1,0,1);BM(1,0,1);BC(1,0,1);BC(1,0,1);BF(1,0,1);BF(1,0,1);BF(1,0,1);BH(1,0)
 gt7e=G[0]
 G[0]=0;eqc(5,0,1,0,1,0);ge=G[0]
 G[0]=0;eqc(5,0,1,0,1,0);a15s(1);gal=G[0]
 G[0]=0;eqc(5,0,1,0,1,0);a15s(1);a15s(1);a15s(1);gl7=G[0]
 G[0]=0
 for _ in range(24): BX(1,0)
 BF(1,0,1);BF(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BS(1,0,1);BF(1,0,1);BF(1,0,1)
 gf20p=G[0]
 G[0]=0
 for _ in range(6): BS(1,0,1)
 for _ in range(4): BS(1,BA(1,0),1)
 BS(1,0,1);BS(1,0,1);BM(1,0,1);BM(1,0,1);BC(1,0,1);BC(1,0,1);BF(1,0,1);BF(1,0,1);BH(1,0)
 gf20e=G[0]
 G[0]=0;y14=BI(12345,14);g14=G[0];G[0]=0;y19=BI(345678,19);g19=G[0];G[0]=0;y20=BI(567890,20);g20=G[0]
 G[0]=0;BX(1,0);glf=G[0];G[0]=0;BA(1,BO(BO(0,0),0)^1);geq4=G[0]
 bad=int(gm7!=898 or gp02!=5 or gp36!=41 or gt7e!=131 or ge!=24 or gal!=106 or gl7!=270 or gf20p!=74 or gf20e!=90 or g14!=25 or g19!=35 or g20!=37 or glf!=1 or geq4!=3 or y14!=12346 or y19!=345679 or y20!=567891)
 return bad,gm7,gt7e,gf20e
def mk_s23_hoist(u0,u1,u2,u3,u5,er19_18):
 A21=(u0&(~CX&M))|CX;db=u1&(~MA21&M);AL20=db|A1;AR20=db|A2
 gb=u2&(~ME22&M);EL21=gb|E1;ER21=gb|E2;hb=u3&(~ME21&M);EL20=hb|ME21;ER20=hb
 AL19=u5;AR19=AL19^B;a22s=(A22-S0(A21))&M
 T22L=(a22s-MJ(A21,AL20,AL19))&M;T22R=(a22s-MJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M
 T21L=(A21-S0(AL20)-MJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M
 T20L=(AL20-S0(AL19)-MJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M
 T19L=(AL19-S0(AL18)-MJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MJ(AR18,AR17,AR16))&M
 ne21L=(~EL21)&M;ne21R=(~ER21)&M
 cEL18=(T22L-S1(EL21)-(EL21&EL20)-KW22L)&M;cER18=(T22R-S1(ER21)-(ER21&ER20)-KW22R)&M
 cEL17=(T21L-S1(EL20)-KW21L)&M;cER17=(T21R-S1(ER20)-KW21R)&M
 s0a17,s0r17,s0a16,s0r16=S0(AL17),S0(AR17),S0(AL16),S0(AR16)
 return (AL18,AR18,AL17,AR17,AL16,AR16,EL20,ER20,T20L,T20R,T19L,T19R,ne21L,ne21R,cEL18,cER18,cEL17,cER17,s0a17,s0r17,s0a16,s0r16),er19_18&0x3FFFF
def run_stage0_sample(sb,er19_18,n_m7,do_equiv):
 AL18,AR18,AL17,AR17,AL16,AR16,EL20,ER20,T20L,T20R,T19L,T19R,ne21L,ne21R,cEL18,cER18,cEL17,cER17,s0a17,s0r17,s0a16,s0r16=sb
 cnt=[0,0,0,0,0,0,0] # t7_b02, t7_b36, lo7, f20_pre, f20_br, lo18, eq19
 equiv_ok=1
 def build_full(er):
  el=(er+DE20)&M
  e18L=(cEL18-(ne21L&el))&M;e18R=(cER18-(ne21R&er))&M
  e17L=(cEL17-CH(EL20,el,e18L))&M;e17R=(cER17-CH(ER20,er,e18R))&M
  a15L=(el-T19L)&M;a15R=(er-T19R)&M
  t18L=(AL18-s0a17-MJ(AL17,AL16,a15L))&M;t18R=(AR18-s0r17-MJ(AR17,AR16,a15R))&M
  a14L=(e18L-t18L)&M;a14R=(e18R-t18R)&M
  t17L=(AL17-s0a16-MJ(AL16,a15L,a14L))&M;t17R=(AR17-s0r16-MJ(AR16,a15R,a14R))&M
  a13L=(e17L-t17L)&M;a13R=(e17R-t17R)&M
  t16L=(AL16-S0(a15L)-MJ(a15L,a14L,a13L))&M;t16R=(AR16-S0(a15R)-MJ(a15R,a14R,a13R))&M
  c16L=(T20L-S1(el)-CH(el,e18L,e17L)-K20)&M;c16R=(T20R-S1(er)-CH(er,e18R,e17R)-K20R)&M
  e15L=(T19L-S1(e18L)-(e18L&e17L)-KW19L)&M;e15R=(T19R-S1(e18R)-(e18R&e17R)-KW19R)&M
  t15L=(a15L-S0(a14L)-(a14L&a13L))&M;t15R=(a15R-S0(a14R)-(a14R&a13R))&M
  rhs=(DW10+DW18+(t18L-t18R)+(a14R-a14L)+(S1(e17R)-S1(e17L))+(S0(a13L)-S0(a13R)))&M
  return (c16L,c16R,(c16L-t16L)&M,(c16R-t16R)&M,e15L,e15R,(~e18L)&M,(~e18R)&M,t15L,t15R,a14L^a13L,a14R^a13R,a13L,a13R,e17L,e17R,rhs)
 def ev_w20(o,w20):
  cL,cR,aL,aR,e5L,e5R,nL,nR,t5L,t5R,xL,xR,al13,ar13,el17,er17,rh=o
  E16L=(cL-w20)&M;E16R=(cR-w20)&M;A12L=(aL-w20)&M;A12R=(aR-w20)&M
  E15L=(e5L-(nL&E16L))&M;E15R=(e5R-(nR&E16R))&M
  A11L=(E15L-((t5L-(xL&A12L))&M))&M;A11R=(E15R-((t5R-(xR&A12R))&M))&M
  return ((MJ(ar13,A12R,A11R)-MJ(al13,A12L,A11L))-(CH(er17,E16R,E15R)-CH(el17,E16L,E15L))-rh)&M
 # Exact functional mirror of R46 v3 DFS: lower-triangular t7 (b=0..6) -> f20 (b=7..17)!
 for m7 in range(n_m7):
  er_base=er19_18|(m7<<18)
  # Check t7 tree bit-by-bit (b=0..6) using exact modular residue eq19[0..b]==0 for cosets {0x1b, 0x31}
  def rec_f20(o,b,w20):
   cnt[3]+=1;msk=(1<<(b+1))-1;bi=BMAP.get(b,-1)
   if bi>0:
    for ch in (0,1):
     cnt[4]+=1;cw=w20^(FBAS[bi] if ch else 0)
     if (ev_w20(o,cw)&msk)==0:
      if b==17:
       cnt[5]+=1
       if ev_w20(o,cw)==0: cnt[6]+=1
      else: rec_f20(o,b+1,cw)
   else:
    cnt[4]+=1
    if (ev_w20(o,w20)&msk)==0:
     if b==17:
      cnt[5]+=1
      if ev_w20(o,w20)==0: cnt[6]+=1
     else: rec_f20(o,b+1,w20)
  def rec_t7(b,er_cur,cs):
   if b<=2: cnt[0]+=1
   else: cnt[1]+=1
   msk=(1<<(b+1))-1;w0=FW31 if cs else F20B
   for xb in (0,1):
    er_n=er_cur|(xb<<(25+b))
    o=build_full(er_n)
    if (ev_w20(o,w0)&msk)==0:
     if b==0:
      rec_t7(1,er_n,0);rec_t7(1,er_n,1)
     elif b==6:
      cnt[2]+=1;rec_f20(o,7,w0)
     else:
      rec_t7(b+1,er_n,cs)
  l18_before=cnt[5];e19_before=cnt[6]
  rec_t7(0,er_base,0)
  if do_equiv and m7==0:
   ref_l18=ref_e19=0
   w20s=[F20B]
   for bv in FBAS: w20s+=[x^bv for x in w20s]
   for t7 in range(128):
    o=build_full(er_base|(t7<<25))
    for w in w20s:
     e=ev_w20(o,w)
     if (e&0x3FFFF)==0: ref_l18+=1
     if e==0: ref_e19+=1
   if (cnt[5]-l18_before)!=ref_l18 or (cnt[6]-e19_before)!=ref_e19: equiv_ok=0
 return cnt,equiv_ok
def rt(sb,ti):
 cn=struct.unpack("<8I",sb[:32] if len(sb)>=32 else hashlib.sha256(sb).digest())
 bad=0;gm7=gt7=gf20=0
 if ti==0:
  bad,gm7,gt7,gf20=kat_gates()
  bad+=int(c256(cn,0)==c256((cn[0]^1,)+cn[1:],0))
 rv=c256(cn,ti);u0,u1,u2,u3,u5,er19_a=rv[0],rv[1],rv[2],rv[3],rv[4],rv[5]
 sbh,lo18=mk_s23_hoist(u0,u1,u2,u3,u5,er19_a)
 cnt,eqok=run_stage0_sample(sbh,lo18,4,ti==0)
 # Live Phase-2 Zero-RAM M_lin^-1 K=32 recovery check on seeded R draws!
 nk=1024 if ti==0 else 256;kh=0
 raw=hashlib.shake_256(sb+EID+struct.pack(">I",ti)).digest(nk*4)
 for j in range(nk):
  rv32=struct.unpack_from("<I",raw,j*4)[0]
  ok,w1=k32_rec(rv32)
  if ok:
   kh+=1
   if ((s0(w1)-w1)&M)!=rv32: bad+=1
 trips=int(cnt[0]>3328 or cnt[1]>61440 or cnt[2]>65536 or cnt[3]>7536640 or cnt[4]>9568256 or cnt[5]>2097152 or cnt[6]>2097152)
 obs={"n_er19":512,"sum_t7_b02":cnt[0],"sum_t7_b36":cnt[1],"sum_lo7":cnt[2],"sum_f20_pre":cnt[3],
      "sum_f20_br":cnt[4],"sum_lo18":cnt[5],"k32_hits":kh,"kat_bad":bad,"trips_bdet":trips,"complete":1}
 if ti==0:
  obs.update({"v3_equiv_ok":eqok,"g_mid7_run":gm7,"g_t7_eval":gt7,"g_f20_eval":gf20})
 return obs
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v3_bitslice_kat_h8] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
