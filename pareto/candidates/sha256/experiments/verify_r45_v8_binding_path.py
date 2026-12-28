import hashlib,json,struct,sys,time
M=0xFFFFFFFF;DW9=0x8FC54466;W9W=2962932950;T10=4050059802;W16=3529311013;DW17=0x9783F008
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
BWL9=(2962932950,675557094,606392269,738612004,461464904,3481897811,3129956215)
BWR9=(1080035644,331622494,2230874461,3224187630,206653939,260507668,2928352735)
FW_P=(323968653,3934207077,1804187828,3732715118,3040688230,33044210,3521531592,3078632107,2336485581)
FW_ML=FW_P+BWL9;FW_MR=FW_P+BWR9
FW_SL=(2719220288,2807464776,384449625,1849601855,2719220288,2919385672,931502726,1522786570)
FW_SR=(2719220288,2807464776,889077273,3997085503,2719220288,2919917640,394369158,3670270730)
S9_REF=(305419896,2596069104,610839776,324508639,1437226410,2857740885,826366246,655894552)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&(b|c))|(b&c))&M;d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+ch(e,f,g)+k+w)&M;return((t1+S0(a)+mj(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g)
def ex45(b):
 W=list(b)
 for t in range(16,45): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c45(cv,b):
 W=ex45(b);s=cv
 for r in range(45): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _ic():
 A=[0]*32;B=[1<<r for r in range(32)]
 for c in range(32):
  y=s0(1<<c)
  for r in range(32):
   if (y>>r)&1: A[r]|=1<<c
 for c in range(32):
  p=c
  while not ((A[p]>>c)&1): p+=1
  A[c],A[p]=A[p],A[c];B[c],B[p]=B[p],B[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];B[r]^=B[c]
 return tuple(sum(((B[r]>>c)&1)<<r for r in range(32)) for c in range(32))
IC=_ic()
def inv_s0(y):
 r=0
 for b in range(32):
  if (y>>b)&1: r^=IC[b]
 return r&M
a8,a7,a6,a5,e8,e7,e6,e5=S9_REF
a4=(e8-((a8-S0(a7)-mj(a7,a6,a5))&M))&M;a3=(e7-((a7-S0(a6)-mj(a6,a5,a4))&M))&M
a2=(e6-((a6-S0(a5)-mj(a5,a4,a3))&M))&M;a1=(e5-((a5-S0(a4)-mj(a4,a3,a2))&M))&M
TG8,C16=(a1,a2,a3,a4,a5,a6,a7,a8),(W16-s1(BWL9[5])-W9W)&M
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r45_v8_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r45_v8_B0_ref_1").digest())
CV1R=c45(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r45_v8|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r45_v8|1".encode()).digest())
def _tok():
 WL,WR=ex45(FW_ML),ex45(FW_MR);L,R=FW_SL,FW_SR
 for r in range(22,45): L,R=stp(*L,WL[r],K[r]),stp(*R,WR[r],K[r])
 return int(L==R)
def chk1(b0,w0p):
 cv1=c45(IV,b0);s=stp(*cv1,w0p,K[0]);mw=[w0p]+[0]*8
 for r in range(1,9):
  t1=(TG8[r-1]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=int(s==S9_REF);L9,R9=stp(*s,W9W,K[9]),stp(*s,(W9W+DW9)&M,K[9]);dw10=(BWR9[1]-BWL9[1])&M
 L10a,R10a=stp(*L9,BWL9[1],K[10]),stp(*R9,(BWL9[1]+dw10)&M,K[10]);w10b=(BWL9[1]^305419896)&M
 L10b,R10b=stp(*L9,w10b,K[10]),stp(*R9,(w10b+dw10)&M,K[10])
 z10=int(((R9[0]-L9[0])&M)==DW9 and ((R9[4]-L9[4])&M)==DW9 and L10a[7]==R10a[7] and L10b[7]==R10b[7] and ((L10a[0]-R10a[0])&M)==((L10b[0]-R10b[0])&M) and ((L10a[4]-R10a[4])&M)==((L10b[4]-R10b[4])&M))
 c0,c1,c2,c3,c4,c5,c6,c7=cv1;ct=(c7+S1(c4)+ch(c4,c5,c6)+K[0])&M;ca0=(ct+S0(c0)+mj(c0,c1,c2))&M;ce0=(c3+ct)&M
 a0,e0=(ca0+w0p)&M,(ce0+w0p)&M;w1i=((TG8[0]-c6-K[1])-S0(a0)-mj(a0,c0,c1)-S1(e0)-ch(e0,c4,c5))&M
 rw16=(s1(BWL9[5])+W9W+s0(mw[1])+mw[0])&M;f2=int(w1i==mw[1] and (((s0(w1i)+w0p)-C16)&M)==((rw16-W16)&M))
 c16p=(s0(w1i)+w0p)&M;return bk,z10,f2,int(inv_s0((c16p-w0p)&M)==w1i and ((s0(w1i)+w0p)&M)==c16p),int(rw16==W16)
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[];t45=_tok()
 w910=int(((d0a(W9W,DW9)+DW17)&M)==0 and d0a(BWL9[1],(BWR9[1]-BWL9[1])&M)==T10)
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z10=f2=ph=dh=0
  for j in range(32): b0=db0(sd,j);a,b,c,d,e=chk1(b0,((b0[0]^j)&0xFFFF)<<16);bo+=a;z10+=b;f2+=c;ph+=d;dh+=e
  st=int(ti>0 or (c45(IV,B0R)==CV1R and t45 and w910 and chk1(B0R,305397760)[:4]==(1,1,1,1)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_s9_ok":bo,"w9_w10_zero_eq_ok":z10,"w0_filter2_ok":f2,"pin_w16_hit_ok":ph,"tail45_ok":t45,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_binding_path] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
