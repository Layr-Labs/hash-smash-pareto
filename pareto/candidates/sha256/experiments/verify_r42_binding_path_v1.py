import hashlib,json,struct,sys,time
M=0xFFFFFFFF;D=0x80000000;DW6=0x81544080;W16=0x956A1434;DW16=0x09FE0000;W17=0xFD0C39AD;DW17=0xEEFFE000;T7=0x00000100
XA=0xA2140240;M20=0x00082200;E1=0x200;E2=0x82000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
S6=(3437803920,1120123605,320762999,2976736811,1175637048,965499039,1748586150,3181999166)
WL=(0,0,0,0,0,0,772293264,939951106,1745054203,2531356117,2183266541,217484413,1406671686,4230105676,4273574777,2786865000)
WR=(0,0,0,0,0,0,2942075664,2401468969,1195832355,3057832043,4166154931,3438610622,1608242414,4227996236,528589851,617082344)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex42(b):
 W=list(b)
 for t in range(16,42): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c42s(cv,b):
 W=ex42(b);s=cv;s8=s18=s19=None
 for r in range(42):
  s=stp(*s,W[r],K[r])
  if r==7: s8=s
  elif r==17: s18=s
  elif r==18: s19=s
 return tuple((cv[i]+s[i])&M for i in range(8)),s8,s18,s19,W
def c8(cv,b):
 s=cv
 for r in range(8): s=stp(*s,b[r],K[r])
 return s
def c42(cv,b):
 W=ex42(b);s=cv
 for r in range(42): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _ref():
 a9,a8,a7,a6,e9,e8=S6[:6];a5=(e9-((a9-S0(a8)-mj(a8,a7,a6))&M))&M;a4=(e8-((a8-S0(a7)-mj(a7,a6,a5))&M))&M;L=R=S6
 for r in (6,7): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 cgiv=(IV[0]+a7-(S0(a6)+mj(a6,a5,a4)))&M
 c7b=(WL[7]+S6[6]-cgiv)&M;c6b=(WL[6]+S6[7]+ch(S6[4],S6[5],S6[6])-(IV[1]+a6-S0(a5)))&M
 return a4,a5,L,R,(WR[7]-WL[7])&M,cgiv,c7b,c6b
CA0,CA1,R8L,R8R,DW7,CGIV,C7B,C6B=(0,0,(),(),0,0,0,0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r42_v5_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r42_v5_B0_ref_1").digest())
CV1R=c42(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r42_v5|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r42_v5|1".encode()).digest())
def _bks(cv,tg):
 s=cv;ml=[0]*16;mr=[0]*16
 for r in range(6):
  t1=(tg[r]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;ml[r]=mr[r]=wr;s=stp(*s,wr,K[r])
 e5,e4,e3s,e2s=S6[4:8];e3n,e2n=s[6],s[7]
 w6p=(WL[6]+(e2s+ch(e5,e4,e3s))-(e2n+ch(e5,e4,e3n)))&M;w7p=(WL[7]+e3s-e3n)&M
 ml[6]=w6p;mr[6]=(w6p+DW6)&M;ml[7]=w7p;mr[7]=(w7p+DW7)&M
 for r in range(8,16): ml[r]=WL[r];mr[r]=WR[r]
 return ml,mr
def chk1(b0):
 cv1=c42(IV,b0);tg=(CA0,CA1,S6[3],S6[2],S6[1],S6[0])
 ml0,mr0=_bks(cv1,tg)
 s8L0=c8(cv1,ml0);s8R0=c8(cv1,mr0)
 # Check fast a42/b42 filter algebraic identities w7p == C7B - a42 and w6p == C6B - b42 + maj - ch!
 a42=(cv1[0]-IV[0])&M;b42=(cv1[1]-IV[1])&M;sgf=(a42+CGIV)&M
 w7f=(C7B-a42)&M;w6f=(C6B-b42+((CA1&CA0)^((CA1^CA0)&cv1[0]))-((S6[4]&S6[5])^((~S6[4]&M)&sgf)))&M
 fid=1 if (w7f==ml0[7] and w6f==ml0[6]) else 0
 bk=1 if (s8L0==R8L and s8R0==R8R) else 0;dw7ok=1 if (((mr0[7]-ml0[7])&M)==DW7 and DW7!=0) else 0
 t10=(CA0-S0(cv1[0])-mj(cv1[0],cv1[1],cv1[2]))&M;e1=(cv1[3]+t10)&M
 t11=(CA1-S0(CA0)-mj(CA0,cv1[0],cv1[1]))&M
 w1q=(W17-s1(WL[15])-WL[10]-s0(ml0[2]))&M;g0n=(t11-S1(e1)-ch(e1,cv1[4],cv1[5])-K[1]-w1q)&M
 w0q=(W16-s1(WL[14])-WL[9]-s0(w1q))&M;h0n=(t10-S1(cv1[4])-ch(cv1[4],cv1[5],g0n)-K[0]-w0q)&M
 cvb=(cv1[0],cv1[1],cv1[2],cv1[3],cv1[4],cv1[5],g0n,h0n)
 ml,mr=_bks(cvb,tg)
 hL,s8L,s18L,s19L,WL4=c42s(cvb,ml);hR,s8R,s18R,s19R,WR4=c42s(cvb,mr)
 if s8L!=R8L or s8R!=R8R or ((mr[7]-ml[7])&M)!=DW7: bk=0
 qL=stp(*s18L,0,K[18]);qR=stp(*s18R,D,K[18]);w18R=(WL4[18]+D)&M
 co=1 if (WL4[16]==W16 and ((WR4[16]-WL4[16])&M)==DW16 and WL4[17]==W17 and ((WR4[17]-WL4[17])&M)==DW17 and WR4[18]==w18R and WR4[19]==WL4[19] and s18L[0]==s18R[0] and (s18L[0]&XA)==XA and (s18L[4]&M20)==E1 and (s18R[4]&M20)==E2 and qL[0]==qR[0] and qL[4]==qR[4] and s19L[0]==s19R[0] and s19L[4]==s19R[4]) else 0
 tL,tR=s19L,s19R
 for r in range(19,42): tL=stp(*tL,WL4[r],K[r]);tR=stp(*tR,WR4[r],K[r])
 to=1 if (tuple((cvb[i]+tL[i])&M for i in range(8))==hL and tuple((cvb[i]+tR[i])&M for i in range(8))==hR) else 0
 return bk,dw7ok,co,to,fid
def main():
 global CA0,CA1,R8L,R8R,DW7,CGIV,C7B,C6B
 t0=time.perf_counter();CA0,CA1,R8L,R8R,DW7,CGIV,C7B,C6B=_ref();req=json.loads(sys.stdin.read());out=[]
 f7_core_ok=1 if (((s0(WR[7])-s0(WL[7]))&M)==T7 and DW7!=0) else 0
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=d7=co=to=fi=0
  for j in range(32):
   a,b,c,d,e=chk1(db0(sd,j));bo+=a;d7+=b;co+=c;to+=d;fi+=e
  st=1 if (ti>0 or (c42(IV,B0R)==CV1R and f7_core_ok==1 and chk1(B0R)==(1,1,1,1,1))) else 0
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_ok":bo,"dw7_const_ok":d7,"core_agree":co,"tail_agree":to,"fast_w76_id_ok":fi,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_binding_path_v1] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
