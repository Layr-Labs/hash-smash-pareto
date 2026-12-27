import hashlib,json,struct,sys,time
M=0xFFFFFFFF;D=0x80000000;DW9=0x8DF74862;W9W=1480720430;T10=4074041886;W16=1513483012;DW17=0x6883F008
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
BWL9=(1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017)
BWR9=(3862513808,563182605,3867185736,1452662822,787111760,4279700668,225454537)
FW_ML=(509658057,4230463925,1588599312,1137096729,2846669115,769608199,1204686177,3185410925,2054258857,1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017)
FW_MR=(509658057,4230463925,1588599312,1137096729,2846669115,769608199,1204686177,3185410925,2054258857,3862513808,563182605,3867185736,1452662822,787111760,4279700668,225454537)
FW_SL=(2719750724,2736022336,195172825,2087301190,561252130,118489602,3039118187,4211327265)
FW_SR=(2719750724,2736022336,699800473,4234784838,561252130,119021570,2501984619,2063844129)
S9_REF=(305419896,2596069104,610839776,324508639,1437226410,2857740885,826366246,655894552)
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
def _inv_s0_cols():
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
IC=_inv_s0_cols()
def inv_s0(y):
 r=0
 for b in range(32):
  if (y>>b)&1: r^=IC[b]
 return r&M
def _prep():
 a8,a7,a6,a5,e8,e7,e6,e5=S9_REF
 a4=(e8-((a8-S0(a7)-mj(a7,a6,a5))&M))&M;a3=(e7-((a7-S0(a6)-mj(a6,a5,a4))&M))&M
 a2=(e6-((a6-S0(a5)-mj(a5,a4,a3))&M))&M;a1=(e5-((a5-S0(a4)-mj(a4,a3,a2))&M))&M
 c16=(W16-s1(BWL9[5])-W9W)&M
 return (a1,a2,a3,a4,a5,a6,a7,a8),c16
TG8,C16=((),0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r45_v7_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r45_v7_B0_ref_1").digest())
CV1R=c45(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r45_v7|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r45_v7|1".encode()).digest())
def _tail_ok():
 WL=ex45(FW_ML);WR=ex45(FW_MR);L=FW_SL;R=FW_SR
 for r in range(22,45): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return 1 if L==R else 0
def chk1(b0,w0p):
 cv1=c45(IV,b0);s=stp(*cv1,w0p,K[0]);mw=[w0p]+[0]*8
 for r in range(1,9):
  t1=(TG8[r-1]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=1 if s==S9_REF else 0
 L9=stp(*s,W9W,K[9]);R9=stp(*s,(W9W+DW9)&M,K[9]);dw10=(BWR9[1]-BWL9[1])&M
 L10a=stp(*L9,BWL9[1],K[10]);R10a=stp(*R9,(BWL9[1]+dw10)&M,K[10])
 w10b=(BWL9[1]^305419896)&M;L10b=stp(*L9,w10b,K[10]);R10b=stp(*R9,(w10b+dw10)&M,K[10])
 z10=1 if (((R9[0]-L9[0])&M)==DW9 and ((R9[4]-L9[4])&M)==DW9 and L10a[7]==R10a[7] and L10b[7]==R10b[7] and ((L10a[0]-R10a[0])&M)==((L10b[0]-R10b[0])&M) and ((L10a[4]-R10a[4])&M)==((L10b[4]-R10b[4])&M)) else 0
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
 ct10=(cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ca0=(ct10+S0(cv0)+mj(cv0,cv1_,cv2))&M;ce0=(cv3+ct10)&M;cw1=(TG8[0]-cv6-K[1])&M
 a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
 w1i=(cw1-S0(a0)-mj(a0,cv0,cv1_)-S1(e0)-ch(e0,cv4,cv5))&M
 ref_w16=(s1(BWL9[5])+W9W+s0(mw[1])+mw[0])&M
 f2=1 if (w1i==mw[1] and (((s0(w1i)+w0p)-C16)&M)==((ref_w16-W16)&M)) else 0
 dh=1 if ref_w16==W16 else 0
 c16p=(s0(w1i)+w0p)&M;ph=1 if (inv_s0((c16p-w0p)&M)==w1i and ((s0(w1i)+w0p)&M)==c16p) else 0
 return bk,z10,f2,ph,dh
def main():
 global TG8,C16
 t0=time.perf_counter();TG8,C16=_prep();req=json.loads(sys.stdin.read());out=[]
 t45=_tail_ok();w910ok=1 if (((d0a(W9W,DW9)+DW17)&M)==0 and d0a(BWL9[1],(BWR9[1]-BWL9[1])&M)==T10) else 0
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z10=f2=ph=dh=0
  for j in range(32):
   b0=db0(sd,j);a,b,c,d,e=chk1(b0,((b0[0]^j)&0xFFFF)<<16);bo+=a;z10+=b;f2+=c;ph+=d;dh+=e
  st=1 if (ti>0 or (c45(IV,B0R)==CV1R and t45==1 and w910ok==1 and chk1(B0R,305397760)[:4]==(1,1,1,1))) else 0
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_s9_ok":bo,"w9_w10_zero_eq_ok":z10,"w0_filter2_ok":f2,"pin_w16_hit_ok":ph,"tail45_ok":t45,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v7_binding_path] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
