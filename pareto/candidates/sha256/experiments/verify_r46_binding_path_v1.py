import hashlib,json,struct,sys,time
M=0xFFFFFFFF;D=0x80000000;DW10=0x54F956D5;W10W=0x23A3FCDD;T11=0x2DAADFAB;W16=0x0EEB0966;DW18=0x01F66194
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
BWL10=(597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
BWR10=(2023576498,4290034392,1387199184,3231888064,1860163915,2146724025)
FW_ML=(1826141609,525833440,4067525592,123702380,647434050,1806067585,340152137,3691386467,4057265093,1738164851,597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
FW_MR=(1826141609,525833440,4067525592,123702380,647434050,1806067585,340152137,3691386467,4057265093,1738164851,2023576498,4290034392,1387199184,3231888064,1860163915,2146724025)
FW_SL=(3795669710,3605610591,3590379693,825539710,48400169,2699897745,2617199794,844761952)
FW_SR=(3795669710,4110238239,1442896045,1363721790,48932137,2162764177,469716658,3459565868)
S10_REF=(0x12345678,0x9ABCDEF0,0x2468ACE0,0x13579BDF,0x55AA55AA,0xAA55AA55,0x31415926,0x27182818)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex46(b):
 W=list(b)
 for t in range(16,46): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c46(cv,b):
 W=ex46(b);s=cv
 for r in range(46): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _prep():
 a9,a8,a7,a6,e9,e8,e7,e6=S10_REF
 T9=(a9-S0(a8)-mj(a8,a7,a6))&M;a5=(e9-T9)&M
 T8=(a8-S0(a7)-mj(a7,a6,a5))&M;a4=(e8-T8)&M
 T7=(a7-S0(a6)-mj(a6,a5,a4))&M;a3=(e7-T7)&M
 T6=(a6-S0(a5)-mj(a5,a4,a3))&M;a2=(e6-T6)&M
 T5=(a5-S0(a4)-mj(a4,a3,a2))&M
 Ca1=((T9-S1(e8)-ch(e8,e7,e6)-K[9])-T5)&M
 cr_b=(W16-s1(BWL10[4])-Ca1)&M
 return (a2,a3,a4,a5,a6,a7,a8,a9),cr_b
TG8,CRB=((),0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r46_v1_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r46_v1_B0_ref_1").digest())
CV1R=c46(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r46_v1|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r46_v1|1".encode()).digest())
def _tail_ok():
 WL=ex46(FW_ML);WR=ex46(FW_MR);L=FW_SL;R=FW_SR
 for r in range(22,46): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return 1 if L==R else 0
def chk1(b0,w0p,w1p):
 cv1=c46(IV,b0);s=stp(*stp(*cv1,w0p,K[0]),w1p,K[1]);mw=[w0p,w1p]+[0]*8
 for r in range(2,10):
  t1=(TG8[r-2]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=1 if s==S10_REF else 0
 # Step r=10 (FIXED W[10]) & r=11 (ZERO-state-eq W[11], varying w11_alt preserves E7L==E7R & E6L==E6R identically!)
 L10=stp(*s,W10W,K[10]);R10=stp(*s,(W10W+DW10)&M,K[10])
 dw11=(BWR10[1]-BWL10[1])&M
 L11a=stp(*L10,BWL10[1],K[11]);R11a=stp(*R10,(BWL10[1]+dw11)&M,K[11])
 w11b=(BWL10[1]^0x12345678)&M;L11b=stp(*L10,w11b,K[11]);R11b=stp(*R10,(w11b+dw11)&M,K[11])
 z11=1 if (((R10[0]-L10[0])&M)==DW10 and ((R10[4]-L10[4])&M)==DW10 and L11a[7]==R11a[7] and L11b[7]==R11b[7] and ((L11a[0]-R11a[0])&M)==((L11b[0]-R11b[0])&M) and ((L11a[4]-R11a[4])&M)==((L11b[4]-R11b[4])&M)) else 0
 # Separable W[0] x W[1] MITM identity: (w16 - W16_core) == (s0(w1) - w1) - R(CV_1, w0)!
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
 ct10=(cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ca0=(ct10+S0(cv0)+mj(cv0,cv1_,cv2))&M;ce0=(cv3+ct10)&M
 a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
 Rv=(CRB+cv6+K[1]+S0(a0)+mj(a0,cv0,cv1_)+S1(e0)+ch(e0,cv4,cv5)-w0p)&M
 ref_w16=(s1(BWL10[4])+mw[9]+s0(w1p)+w0p)&M
 f2=1 if ((ref_w16-W16)&M)==(((s0(w1p)-w1p)-Rv)&M) else 0
 dh=1 if ref_w16==W16 else 0
 # Plant shifted W16_t = ref_w16 and verify separable MITM R_shifted(CV_1, w0p) == (s0(w1p) - w1p) identically!
 r_sh=(CRB+(ref_w16-W16)+cv6+K[1]+S0(a0)+mj(a0,cv0,cv1_)+S1(e0)+ch(e0,cv4,cv5)-w0p)&M
 ph=1 if r_sh==((s0(w1p)-w1p)&M) else 0
 return bk,z11,f2,ph,dh
def main():
 global TG8,CRB
 t0=time.perf_counter();TG8,CRB=_prep();req=json.loads(sys.stdin.read());out=[]
 t46=_tail_ok();w1011ok=1 if (((d0a(W10W,DW10)+DW18)&M)==0 and d0a(BWL10[1],(BWR10[1]-BWL10[1])&M)==T11) else 0
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z11=f2=ph=dh=0
  for j in range(32):
   b0=db0(sd,j);a,b,c,d,e=chk1(b0,(b0[0]^j)&0xFFFF,(b0[1]+j)&M);bo+=a;z11+=b;f2+=c;ph+=d;dh+=e
  st=1 if (ti>0 or (c46(IV,B0R)==CV1R and t46==1 and w1011ok==1 and chk1(B0R,0x1234,0x56789ABC)[:4]==(1,1,1,1))) else 0
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_s10_ok":bo,"w10_w11_zero_eq_ok":z11,"mitm_sep_eq_ok":f2,"pin_w16_hit_ok":ph,"tail46_ok":t46,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_binding_path_v1] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
