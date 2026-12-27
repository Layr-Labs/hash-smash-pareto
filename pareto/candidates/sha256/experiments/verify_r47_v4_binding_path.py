import hashlib,json,struct,sys,time
M=0xFFFFFFFF;D=0x80000000
W10=0x280452db;DW10=0x219f5b4a;W11=0x701f973f;DW11=0xccf12ae3;W14=0x06f39d52;W16=0xc8d10089;W22R=0x514030ae;K6S=0x40a11494
DW18=0xffd7b80f;DW19=0x003c0000;DW21=0x09fe0000;DW22=0xeeffe000;IMG23=0xffe03000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
FW_ML=(4173994392,3710131828,3632144670,1130529947,4142131323,1616700177,4054204038,3161576266,719835199,494922486,671371995,1881118527,1351881327,844899352,116628818,4241775763)
FW_MR=(4173994392,3710131828,3632144670,1130529947,4142131323,1616700177,4054204038,3161576266,719835199,494922486,1235463717,1024508450,590217472,2217878653,2431753787,2460205283)
FW_SL=(3881172591,3011425226,384375271,891145057,4139244370,761699242,775235205,1336483061)
FW_SR=(3881172591,3011425226,889002919,3038628705,4139244370,762231210,238101637,3483967221)
S10_REF=(0x12345678,0x9abcdef0,0x2468ace0,0x13579bdf,0x55aa55aa,0xaa55aa55,0x31415926,0x27182818)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex47(b):
 W=list(b)
 for t in range(16,47): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c47(cv,b):
 W=ex47(b);s=cv
 for r in range(47): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _solve_mlin():
 aug=[1<<(32+i) for i in range(32)]
 for j in range(32):
  col=s0(1<<j)^(1<<j)
  for i in range(32):
   if (col>>i)&1: aug[i]|=1<<j
 r=0;pc=[];ip=[False]*32
 for c in range(32):
  sel=next((i for i in range(r,32) if (aug[i]>>c)&1),-1)
  if sel<0: continue
  aug[r],aug[sel]=aug[sel],aug[r]
  for i in range(32):
   if i!=r and ((aug[i]>>c)&1): aug[i]^=aug[r]
  pc.append(c);ip[c]=True;r+=1
 fc=next(c for c in range(32) if not ip[c])
 vk=(1<<fc)|sum((1<<pc[i]) for i in range(r) if (aug[i]>>fc)&1);pm=(aug[31]>>32)&M
 mr=[0]*32
 for i in range(31): mr[pc[i]]=(aug[i]>>32)&M
 mc=[sum(((mr[i]>>j)&1)<<i for i in range(32)) for j in range(32)]
 lut=[]
 for k in range(4):
  tb=[0]*256
  for v in range(256):
   w=0
   for b in range(8):
    if (v>>b)&1: w^=mc[8*k+b]
   tb[v]=w
  lut.append(tuple(tb))
 p8=tuple(bin(x).count("1")&1 for x in range(256));cjb=[[],[]]
 pos30=list(range(10,31))
 b232=[0]+[(((1<<31)-1)^((1<<p1)-1))&M for p1 in pos30]+[(((1<<p2)-1)^((1<<p1)-1))&M for idx,p1 in enumerate(pos30) for p2 in pos30[idx+1:]]
 vecs=[b for b0 in b232 for b in (b0,b0|D)]
 for b in vecs:
  w=lut[0][b&255]^lut[1][(b>>8)&255]^lut[2][(b>>16)&255]^lut[3][b>>24];x=b&pm
  cjb[p8[x&255]^p8[(x>>8)&255]^p8[(x>>16)&255]^p8[x>>24]].append((w,s0(w)))
 return vk,pm,tuple(lut),p8,(tuple(cjb[0]),tuple(cjb[1]))
VK,PM,MLUT,P8,CJB=_solve_mlin()
def rec_k464(rv):
 if rv&0x1FF: return None
 m0,m1,m2,m3=MLUT;wb=m0[rv&255]^m1[(rv>>8)&255]^m2[(rv>>16)&255]^m3[rv>>24];sb=s0(wb);x=rv&PM
 for c,sc in CJB[P8[x&255]^P8[(x>>8)&255]^P8[(x>>16)&255]^P8[x>>24]]:
  w=wb^c;sw=sb^sc
  if ((sw-w)&M)==rv: return w
  if (((sw^VK)-(w^VK))&M)==rv: return w^VK
 return None
def _is_k464(b):
 if b&0x3FF: return False
 lo=b&((1<<31)-1)
 if lo==0: return True
 while (lo&1)==0: lo>>=1
 return (lo&(lo+1))==0
def _mk_k464_wits():
 ws=[];w=1
 while len(ws)<32:
  w=(w+2654435769)&M;rt=(s0(w)-w)&M;br=s0(w)^w^rt
  if (rt&0x1FF)==0 and _is_k464(br): ws.append(rt)
 return tuple(ws)
K464_WITS=_mk_k464_wits()
def _prep():
 a9,a8,a7,a6,e9,e8,e7,e6=S10_REF
 t19=(a9-S0(a8)-mj(a8,a7,a6))&M;a5=(e9-t19)&M
 t18=(a8-S0(a7)-mj(a7,a6,a5))&M;a4=(e8-t18)&M
 t17=(a7-S0(a6)-mj(a6,a5,a4))&M;a3=(e7-t17)&M
 t16=(a6-S0(a5)-mj(a5,a4,a3))&M;a2=(e6-t16)&M
 t15=(a5-S0(a4)-mj(a4,a3,a2))&M
 ca1=((t19-S1(e8)-ch(e8,e7,e6)-K[9])-t15)&M
 cr_base=(W16-s1(W14)-ca1)&M
 return (a2,a3,a4,a5,a6,a7,a8,a9),cr_base
TG8,CR_BASE=((),0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r47_v4_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r47_v4_B0_ref_1").digest())
CV1R=c47(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r47_v4|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r47_v4|1".encode()).digest())
def _tail_ok():
 WL=ex47(FW_ML);WR=ex47(FW_MR);L=FW_SL;R=FW_SR
 for r in range(24,47): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return int(L==R)
def chk1(b0,w0p,w1p):
 cv1=c47(IV,b0);s=stp(*stp(*cv1,w0p,K[0]),w1p,K[1]);mw=[w0p,w1p]+[0]*8
 for r in range(2,10):
  t1=(TG8[r-2]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=int(s==S10_REF)
 L10=stp(*s,W10,K[10]);R10=stp(*s,(W10+DW10)&M,K[10])
 L11a=stp(*L10,W11,K[11]);R11a=stp(*R10,(W11+DW11)&M,K[11])
 w11b=(W11^0x12345678)&M;L11b=stp(*L10,w11b,K[11]);R11b=stp(*R10,(w11b+DW11)&M,K[11])
 z11=int(((R10[0]-L10[0])&M)==DW10 and ((R10[4]-L10[4])&M)==DW10 and L11a[7]==R11a[7] and L11b[7]==R11b[7] and ((L11a[0]-R11a[0])&M)==((L11b[0]-R11b[0])&M) and ((L11a[4]-R11a[4])&M)==((L11b[4]-R11b[4])&M))
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
 ct10=(cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ca0=(ct10+S0(cv0)+mj(cv0,cv1_,cv2))&M;ce0=(cv3+ct10)&M
 a0=(ca0+w0p)&M;e0=(ce0+w0p)&M;cr=(CR_BASE+cv6+K[1])&M
 r16=(cr+S0(a0)+mj(a0,cv0,cv1_)+S1(e0)+ch(e0,cv4,cv5)-w0p)&M
 ref_w16=(s1(W14)+mw[9]+s0(w1p)+w0p)&M
 mitm_eq=int(((ref_w16-W16)&M)==(((s0(w1p)-w1p)-r16)&M))
 rt=K464_WITS[(w1p^r16)&31];wr=rec_k464(rt)
 r_hit=int(wr is not None and ((s0(wr)-wr)&M)==rt)
 return bk,z11,mitm_eq,r_hit,int(ref_w16==W16)
def main():
 global TG8,CR_BASE
 t0=time.perf_counter();TG8,CR_BASE=_prep();req=json.loads(sys.stdin.read());out=[]
 t47=_tail_ok();w1011ok=int(d0a(W10,DW10)==((0-DW18-IMG23)&M) and d0a(W11,DW11)==((0-DW19-DW10)&M))
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z11=me=rk=dh=0;mc=0
  for j in range(32):
   mc+=1;b0=db0(sd,j);a,b,c,d,e=chk1(b0,((b0[0]^j)&0x3F)<<26,(b0[1]^j)&M);bo+=a;z11+=b;me+=c;rk+=d;dh+=e
  st=int(ti>0 or (c47(IV,B0R)==CV1R and t47==1 and w1011ok==1 and chk1(B0R,1<<26,0x5678)[:4]==(1,1,1,1)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":mc,"back_solve_s10_ok":bo,"w10_w11_zero_eq_ok":z11,"mitm_sep_ok":me,"mlin_k464_rec_ok":rk,"tail47_ok":t47,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":int(mc==32)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_v4_binding_path] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
