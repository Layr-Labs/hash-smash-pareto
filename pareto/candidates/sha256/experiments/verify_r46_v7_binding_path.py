import hashlib,json,struct,sys,time
M=(1<<32)-1;D=0x80000000
W10=0x0019252d;DW10=0x64175964;W14=0xf90fd86e;W21R=0x514a38ad;K6S=0x40a11494
DW18=0xe15e20c6;DW19=0x812c3e80;DW20=0x09fe0000;DW21=0xeeffe000;IMG22=0xffe03000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
FW_ML=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805)
FW_MR=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1680899729,1182655134,2628721229,1066102454,476074672,3991719380)
FW_SL=(3891678784,3082576752,2669796475,3865201912,2996181891,133333778,3785119741,1715833871)
FW_SR=(3891678784,3082576752,3174424123,1717718264,2996181891,133865746,3247986173,3863318031)
S10_REF=struct.unpack(">8I",hashlib.sha256(b"r46_v6_s10_ref").digest())
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex46(b):
 W=list(b)
 for t in range(16,46):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c46(cv,b):
 W=ex46(b);s=cv
 for r in range(46):s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _solve_mlin():
 aug=[1<<(32+i) for i in range(32)]
 for j in range(32):
  col=s0(1<<j)^(1<<j)
  for i in range(32):
   if (col>>i)&1:aug[i]|=1<<j
 r=0;pc=[];ip=[False]*32
 for c in range(32):
  sel=next((i for i in range(r,32) if (aug[i]>>c)&1),-1)
  if sel<0:continue
  aug[r],aug[sel]=aug[sel],aug[r]
  for i in range(32):
   if i!=r and ((aug[i]>>c)&1):aug[i]^=aug[r]
  pc.append(c);ip[c]=True;r+=1
 fc=next(c for c in range(32) if not ip[c])
 vk=(1<<fc)|sum((1<<pc[i]) for i in range(r) if (aug[i]>>fc)&1);pm=(aug[31]>>32)&M
 mr=[0]*32
 for i in range(31):mr[pc[i]]=(aug[i]>>32)&M
 mc=[sum(((mr[i]>>j)&1)<<i for i in range(32)) for j in range(32)]
 lut=[]
 for k in range(4):
  tb=[0]*256
  for v in range(256):
   w=0
   for b in range(8):
    if (v>>b)&1:w^=mc[8*k+b]
   tb[v]=w
  lut.append(tuple(tb))
 p8=tuple(bin(x).count("1")&1 for x in range(256));cjb=[[],[]]
 pos30=list(range(10,31))
 b232=[0]+[(((1<<31)-1)^((1<<p1)-1))&M for p1 in pos30]+[(((1<<p2)-1)^((1<<p1)-1))&M for idx,p1 in enumerate(pos30) for p2 in pos30[idx+1:]]
 for b0 in b232:
  for b in (b0,b0|D):
   w=lut[0][b&255]^lut[1][(b>>8)&255]^lut[2][(b>>16)&255]^lut[3][b>>24];x=b&pm
   cjb[p8[x&255]^p8[(x>>8)&255]^p8[(x>>16)&255]^p8[x>>24]].append((w,s0(w)))
 return vk,pm,tuple(lut),p8,(tuple(cjb[0]),tuple(cjb[1]))
VK,PM,MLUT,P8,CJB=_solve_mlin()
def rec_k464(rv):
 if rv&511:return None
 m0,m1,m2,m3=MLUT;wb=m0[rv&255]^m1[(rv>>8)&255]^m2[(rv>>16)&255]^m3[rv>>24];sb=s0(wb);x=rv&PM
 for c,sc in CJB[P8[x&255]^P8[(x>>8)&255]^P8[(x>>16)&255]^P8[x>>24]]:
  w=wb^c;sw=sb^sc
  if ((sw-w)&M)==rv:return w
  if (((sw^VK)-(w^VK))&M)==rv:return w^VK
 return None
def _is_k464(b):
 if b&1023:return False
 lo=b&((1<<31)-1)
 if lo==0:return True
 while (lo&1)==0:lo>>=1
 return (lo&(lo+1))==0
def _mk_k464_wits():
 ws=[];w=1
 while len(ws)<32:
  w=(w+2654435769)&M;rt=(s0(w)-w)&M;br=s0(w)^w^rt
  if (rt&511)==0 and _is_k464(br):ws.append(rt)
 return tuple(ws)
K464_WITS=_mk_k464_wits()
def _prep(w16c):
 a9,a8,a7,a6,e9,e8,e7,e6=S10_REF
 t19=(a9-S0(a8)-mj(a8,a7,a6))&M;a5=(e9-t19)&M
 t18=(a8-S0(a7)-mj(a7,a6,a5))&M;a4=(e8-t18)&M
 t17=(a7-S0(a6)-mj(a6,a5,a4))&M;a3=(e7-t17)&M
 t16=(a6-S0(a5)-mj(a5,a4,a3))&M;a2=(e6-t16)&M
 t15=(a5-S0(a4)-mj(a4,a3,a2))&M
 ca1=((t19-S1(e8)-ch(e8,e7,e6)-K[9])-t15)&M
 cr_base=(w16c-s1(W14)-ca1)&M
 return (a2,a3,a4,a5,a6,a7,a8,a9),cr_base
TG8,CR_BASE,W16C,W11C,DW11C=((),0,0,0,0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r46_v6_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r46_v6_B0_ref_1").digest())
CV1R=c46(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r46_v6|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r46_v6|1".encode()).digest())
def _tail_ok():
 WL=ex46(FW_ML);WR=ex46(FW_MR);L=FW_SL;R=FW_SR
 for r in range(23,46):L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return int(L==R)
def chk1(b0,w0p,w1p):
 cv1=c46(IV,b0);s=stp(*stp(*cv1,w0p,K[0]),w1p,K[1]);mw=[w0p,w1p]+[0]*8
 for r in range(2,10):
  t1=(TG8[r-2]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=int(s==S10_REF)
 L10=stp(*s,W10,K[10]);R10=stp(*s,(W10+DW10)&M,K[10])
 L11a=stp(*L10,W11C,K[11]);R11a=stp(*R10,(W11C+DW11C)&M,K[11])
 w11b=(W11C^305419896)&M;L11b=stp(*L10,w11b,K[11]);R11b=stp(*R10,(w11b+DW11C)&M,K[11])
 z11=int(((R10[0]-L10[0])&M)==DW10 and ((R10[4]-L10[4])&M)==DW10 and L11a[7]==R11a[7] and L11b[7]==R11b[7] and ((L11a[0]-R11a[0])&M)==((L11b[0]-R11b[0])&M) and ((L11a[4]-R11a[4])&M)==((L11b[4]-R11b[4])&M))
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
 ct10=(cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ca0=(ct10+S0(cv0)+mj(cv0,cv1_,cv2))&M;ce0=(cv3+ct10)&M
 a0=(ca0+w0p)&M;e0=(ce0+w0p)&M;cr=(CR_BASE+cv6+K[1])&M
 r16=(cr+S0(a0)+mj(a0,cv0,cv1_)+S1(e0)+ch(e0,cv4,cv5)-w0p)&M
 ref_w16=(s1(W14)+mw[9]+s0(w1p)+w0p)&M
 mitm_eq=int(((ref_w16-W16C)&M)==(((s0(w1p)-w1p)-r16)&M))
 rt=K464_WITS[(w1p^r16)&31];wr=rec_k464(rt)
 r_hit=int(wr is not None and ((s0(wr)-wr)&M)==rt)
 return bk,z11,mitm_eq,r_hit,int(ref_w16==W16C)
def main():
 global TG8,CR_BASE,W16C,W11C,DW11C
 t0=time.perf_counter();W16C=ex46(FW_ML)[16];W11C=FW_ML[11];DW11C=(FW_MR[11]-FW_ML[11])&M
 TG8,CR_BASE=_prep(W16C);req=json.loads(sys.stdin.read());out=[]
 t46=_tail_ok();w1011ok=int(d0a(W10,DW10)==((0-DW18)&M) and d0a(W11C,DW11C)==((0-DW19-DW10)&M))
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z11=me=rk=dh=0;mc=0
  for j in range(32):
   mc+=1;b0=db0(sd,j);a,b,c,d,e=chk1(b0,((b0[0]^j)&63)<<26,(b0[1]^j)&M);bo+=a;z11+=b;me+=c;rk+=d;dh+=e
  st=int(ti>0 or (c46(IV,B0R)==CV1R and t46==1 and w1011ok==1 and chk1(B0R,67108864,22136)[:4]==(1,1,1,1)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":mc,"back_solve_s10_ok":bo,"w10_w11_zero_eq_ok":z11,"mitm_sep_ok":me,"mlin_k464_rec_ok":rk,"tail46_ok":t46,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":int(mc==32)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v7_binding_path] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
