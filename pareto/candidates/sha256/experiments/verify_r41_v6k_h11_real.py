"""Live reduced-scale H11 experiment driving REAL exhibited R41 Phase-1 S_17->eq14 core production & real 41-round compress41 Phase-2 shared-draw matching (0 file reads)."""
import hashlib,json,math,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r41-v6k-h11-real-process"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9F925B84;RW16=0xFD0C39AD;W14B=0x435C9680;W15B=0x956A1434
DW16=0xEEFFE000;DW15=0x09FE0000;DW14=0x7EABBE80;DW13=0x20C810A2;DW5=0x81544180
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
   0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
   0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
   0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
   0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def p1_outer_eq14(u):
 A16=(u[0]&(~(CXA|0x58A91495)&M))|(RAPM|0x50081084);db=u[1]&(~MA19&M);a5L,a5R=db|A1_19,db|A2_19
 gb=u[2]&(~(ME20|0x50A11494)&M);e6L,e6R=gb|(E1_20|0x40001084),gb|(E2_20|0x40001084);hb=u[3]&(~ME19&M);e5L,e5R=hb|ME19,hb
 e4R=u[4]|0x40000200;e4L=(e4R+DE18)&M;a4L=u[5];a4R=a4L^B31
 A17=(RCA+RW17)&M;E17=(RCE+RW17)&M;a17s=(A17-S0(A16))&M
 T17L=(a17s-MJ(A16,a5L,a4L))&M;T17R=(a17s-MJ(A16,a5R,a4R))&M;a3L=(E17-T17L)&M;a3R=(E17-T17R)&M
 e3L=(T17L-S1(e6L)-CH(e6L,e5L,e4L)-((K[17]+RW17)&M))&M;e3R=(T17R-S1(e6R)-CH(e6R,e5R,e4R)-((K[17]+RW17+B31)&M))&M
 T16L=(A16-S0(a5L)-MJ(a5L,a4L,a3L))&M;T16R=(A16-S0(a5R)-MJ(a5R,a4R,a3R))&M;a2L=(e6L-T16L)&M;a2R=(e6R-T16R)&M
 e2L=(T16L-S1(e5L)-CH(e5L,e4L,e3L)-((K[16]+RW16)&M))&M;e2R=(T16R-S1(e5R)-CH(e5R,e4R,e3R)-((K[16]+RW16+DW16)&M))&M
 T15L=(a5L-S0(a4L)-MJ(a4L,a3L,a2L))&M;T15R=(a5R-S0(a4R)-MJ(a4R,a3R,a2R))&M;a1L=(e5L-T15L)&M;a1R=(e5R-T15R)&M
 cEL=(T15L-S1(e4L)-CH(e4L,e3L,e2L)-K[15])&M;cER=(T15R-S1(e4R)-CH(e4R,e3R,e2R)-((K[15]+DW15)&M))&M
 T14L=(a4L-S0(a3L)-MJ(a3L,a2L,a1L))&M;T14R=(a4R-S0(a3R)-MJ(a3R,a2R,a1R))&M;a0L=(e4L-T14L)&M;a0R=(e4R-T14R)&M
 T13L=(a3L-S0(a2L)-MJ(a2L,a1L,a0L))&M;T13R=(a3R-S0(a2R)-MJ(a2R,a1R,a0R))&M;a9L=(e3L-T13L)&M;a9R=(e3R-T13R)&M
 T12L=(a2L-S0(a1L)-MJ(a1L,a0L,a9L))&M;T12R=(a2R-S0(a1R)-MJ(a1R,a0R,a9R))&M;a8L=(e2L-T12L)&M;a8R=(e2R-T12R)&M
 T11L=(a1L-S0(a0L)-MJ(a0L,a9L,a8L))&M;T11R=(a1R-S0(a0R)-MJ(a0R,a9R,a8R))&M
 e1L=(cEL-W15B)&M;e1R=(cER-W15B)&M;a7L=(cEL-T11L-W15B)&M;a7R=(cER-T11R-W15B)&M
 bL=(T14L-S1(e3L)-CH(e3L,e2L,e1L)-K[14])&M;bR=(T14R-S1(e3R)-CH(e3R,e2R,e1R)-((K[14]+DW14)&M))&M
 tL=(a0L-S0(a9L)-MJ(a9L,a8L,a7L))&M;tR=(a0R-S0(a9R)-MJ(a9R,a8R,a7R))&M
 rh=(DW5-((T13R-S1(e2R)-K[13])-(T13L-S1(e2L)-K[13])-DW13)+((a9R-S0(a8R))-(a9L-S0(a8L))))&M
 err=(MJ(a8R,a7R,(bR-tR-W14B)&M)-MJ(a8L,a7L,(bL-tL-W14B)&M)+CH(e2L,e1L,(bL-W14B)&M)-CH(e2R,e1R,(bR-W14B)&M)-rh)&M
 return err,(a7L-IV[0])&M
def c41_a40(w):
 ws=list(w)
 for i in range(16,41): ws.append((s1(ws[i-2])+ws[i-7]+s0(ws[i-15])+ws[i-16])&M)
 a,b,c,d,e,f,g,h=IV
 for i in range(41):
  t1=(h+S1(e)+CH(e,f,g)+K[i]+ws[i])&M;t2=(S0(a)+MJ(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return a
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 # Part A: Real exhibited R41 Phase-1 S_17->eq14 core arrival dispersion & CV1[0] key uniqueness
 n_win=32 if ti==0 else 4;n_sub=16;wins=[];bank=[]
 for _ in range(n_win):
  c=0
  for _ in range(n_sub):
   u=[]
   for _ in range(6): rng,z=r64(rng);u.append(z&M)
   err,a40_k=p1_outer_eq14(u)
   if (err&0x1F)==0: c+=1;bank.append(a40_k)
  wins.append(c)
 mw=sum(wins)/float(n_win);vw=sum((x-mw)**2 for x in wins)/float(n_win-1) if n_win>1 else 0.0
 disp=round(vw/mw,4) if mw>0 else 0.0;kcol=len(bank)-len(set(bank))
 # Part B: Real exhibited 41-round compress41 Phase-2 shared-draw sweep against emitted bank (8-bit tag a40&0xFF)
 ndr=64 if ti==0 else 16;b8={}
 for ak in bank: k8=ak&0xFF;b8[k8]=b8.get(k8,0)+1
 hits=ovl=0;w=[]
 for _ in range(16): rng,z=r64(rng);w.append(z&M)
 for j in range(ndr):
  w[15]=(w[15]+1)&M;a40=c41_a40(w);cnt=b8.get(a40&0xFF,0)
  if cnt>=1: hits+=1
  if cnt>=2: ovl+=1
 p_union=round(1.0-(1.0-len(b8)/256.0)**ndr,6) if b8 else 0.0
 return {"h11_wins":n_win,"h11_arr_sum":len(bank),"h11_disp":disp,"h11_key_col":kcol,
         "h11_bank_uniq8":len(b8),"h11_p2_draws":ndr,"h11_p2_hits":hits,"h11_p2_ovl":ovl,
         "h11_ovl_rate":round(ovl/float(ndr),5),"h11_p_union_th":p_union,"complete":1}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
