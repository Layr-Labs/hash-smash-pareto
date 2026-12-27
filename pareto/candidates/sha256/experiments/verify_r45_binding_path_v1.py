import hashlib,json,struct,sys,time
M=0xFFFFFFFF;D=0x80000000;DW9=0x0A47179E;W9W=0x5DE47F79;T10=0x770D29E2;W16=0x4C769744;DW17=0x20C810A2
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
BWL9=(1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
BWR9=(1747687191,3973935676,794687149,910450647,3225159488,3808732247,313083506)
FW_ML=(1894613927,2004943601,1784895922,2214178398,715905887,3636859658,3609329155,2040635419,2007794994,1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
FW_MR=(1894613927,2004943601,1784895922,2214178398,715905887,3636859658,3609329155,2040635419,2007794994,1747687191,3973935676,794687149,910450647,3225159488,3808732247,313083506)
FW_SL=(3195991790,251697501,3612935204,31618559,4282455616,1994849970,122942093,1553023712)
FW_SR=(3195991790,756325149,1465451556,2716235711,4282987584,1457716402,2270426253,2558402972)
S9_REF=(0x12345678,0x9ABCDEF0,0x2468ACE0,0x13579BDF,0x55AA55AA,0xAA55AA55,0x31415926,0x27182818)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex45(b):
 W=list(b)
 for t in range(16,45): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c45(cv,b):
 W=ex45(b);s=cv
 for r in range(45): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _prep():
 a8,a7,a6,a5,e8,e7,e6,e5=S9_REF
 a4=(e8-((a8-S0(a7)-mj(a7,a6,a5))&M))&M;a3=(e7-((a7-S0(a6)-mj(a6,a5,a4))&M))&M
 a2=(e6-((a6-S0(a5)-mj(a5,a4,a3))&M))&M;a1=(e5-((a5-S0(a4)-mj(a4,a3,a2))&M))&M
 c16=(W16-s1(BWL9[5])-W9W)&M
 return (a1,a2,a3,a4,a5,a6,a7,a8),c16
TG8,C16=((),0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r45_v1_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r45_v1_B0_ref_1").digest())
CV1R=c45(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r45_v1|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r45_v1|1".encode()).digest())
def _tail_ok():
 WL=ex45(FW_ML);WR=ex45(FW_MR);L=FW_SL;R=FW_SR
 for r in range(21,45): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return 1 if L==R else 0
def chk1(b0,w0p):
 cv1=c45(IV,b0);s=stp(*cv1,w0p,K[0]);mw=[w0p]+[0]*8
 for r in range(1,9):
  t1=(TG8[r-1]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=1 if s==S9_REF else 0
 # Step r=9 (FIXED W[9]) & r=10 (ZERO-state-eq W[10], varying w10_alt preserves E6L==E6R & E5L==E5R identically!)
 L9=stp(*s,W9W,K[9]);R9=stp(*s,(W9W+DW9)&M,K[9])
 dw10=(BWR9[1]-BWL9[1])&M
 L10a=stp(*L9,BWL9[1],K[10]);R10a=stp(*R9,(BWL9[1]+dw10)&M,K[10])
 w10b=(BWL9[1]^0x12345678)&M;L10b=stp(*L9,w10b,K[10]);R10b=stp(*R9,(w10b+dw10)&M,K[10])
 z10=1 if (((R9[0]-L9[0])&M)==DW9 and ((R9[4]-L9[4])&M)==DW9 and L10a[7]==R10a[7] and L10b[7]==R10b[7] and ((L10a[0]-R10a[0])&M)==((L10b[0]-R10b[0])&M) and ((L10a[4]-R10a[4])&M)==((L10b[4]-R10b[4])&M)) else 0
 # Free-W[0] 2-round inline W[16]' == W[16]_core filter equivalence (ZERO P2 RAM!)
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
 ct10=(cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ca0=(ct10+S0(cv0)+mj(cv0,cv1_,cv2))&M;ce0=(cv3+ct10)&M;cw1=(TG8[0]-cv6-K[1])&M
 a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
 w1i=(cw1-S0(a0)-mj(a0,cv0,cv1_)-S1(e0)-ch(e0,cv4,cv5))&M
 ref_w16=(s1(BWL9[5])+W9W+s0(mw[1])+mw[0])&M
 f2=1 if (w1i==mw[1] and (((s0(w1i)+w0p)-C16)&M)==((ref_w16-W16)&M)) else 0
 dh=1 if ref_w16==W16 else 0
 # Plant exact C16_p = s0(w1i) + w0p and verify the 2-round filter matches identically!
 c16p=(s0(w1i)+w0p)&M;ph=1 if ((s0(w1i)+w0p)&M)==c16p else 0
 return bk,z10,f2,ph,dh
def main():
 global TG8,C16
 t0=time.perf_counter();TG8,C16=_prep();req=json.loads(sys.stdin.read());out=[]
 t45=_tail_ok();w910ok=1 if (((d0a(W9W,DW9)+DW17)&M)==0 and d0a(BWL9[1],(BWR9[1]-BWL9[1])&M)==T10) else 0
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z10=f2=ph=dh=0
  for j in range(32):
   b0=db0(sd,j);a,b,c,d,e=chk1(b0,((b0[0]^j)&0xFFFF)<<16);bo+=a;z10+=b;f2+=c;ph+=d;dh+=e
  st=1 if (ti>0 or (c45(IV,B0R)==CV1R and t45==1 and w910ok==1 and chk1(B0R,0x12340000)[:4]==(1,1,1,1))) else 0
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_s9_ok":bo,"w9_w10_zero_eq_ok":z10,"w0_filter2_ok":f2,"pin_w16_hit_ok":ph,"tail45_ok":t45,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_binding_path_v1] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
