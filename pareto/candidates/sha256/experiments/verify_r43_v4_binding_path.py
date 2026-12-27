"""Pure-Python stdlib live 8,192-draw standard-IV p=7 binding path + 64/64 k6 + fast w7p identity check for R43 v4 (0 file reads)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF; D=0x80000000
DW7=0xFFFF7CE0; DW16=0x7EABBE80; DW17=0x09FE0000; W18=0xFD0C39AD; DW18=0xEEFFE000
XA=0xA2140240; M20=0x00082200; E1=0x200; E2=0x82000; K6_SUP=0x40A11494
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8])
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
W16=3789529792; W17=3768266595
S8L=(1046058637, 2286899921, 1799162539, 1135968225, 3959779321, 3567491752, 3854658636, 3939475641)
WL=(0, 0, 0, 0, 0, 0, 0, 1074320976, 2271560481, 305419896, 2713936435, 2138295262, 1369997560, 2495067100, 3362431605, 2384116514)
WR=(0, 0, 0, 0, 0, 0, 0, 1074287408, 3858769076, 1036246458, 3399184004, 3068373134, 296156473, 2696637828, 2176357882, 1752493297)
L18=(1191333209, 931820357, 1368520188, 3634670254, 2723575751, 3624356266, 456014769, 4183367252)
rr=lambda x,n:((x>>n)|(x<<(32 -n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M
mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M
 t2=(S0(a)+mj(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sbk(st,w,k):
 a1,b1,c1,d1,e1,f1,g1,h1=st; a,b,c,e,f,g=b1,c1,d1,f1,g1,h1
 t2=(S0(a)+mj(a,b,c))&M; t1=(a1 -t2)&M
 return (a,b,c,(e1 -t1)&M,e,f,g,(t1 -S1(e)-ch(e,f,g)-k -w)&M)
def ex43(b):
 W=list(b)
 for t in range(16,43):W.append((s1(W[t -2])+W[t -7]+s0(W[t -15])+W[t -16])&M)
 return W
def c43s(cv,b):
 W=ex43(b); s=cv; s8=s19=s20=None
 for r in range(43):
  s=stp(*s,W[r],K[r])
  if r==7:s8=s
  elif r==18:s19=s
  elif r==19:s20=s
 return tuple((cv[i]+s[i])&M for i in range(8)),s8,s19,s20,W
def c8(cv,b):
 s=cv
 for r in range(8):s=stp(*s,b[r],K[r])
 return s
def c43(cv,b):
 W=ex43(b); s=cv
 for r in range(43):s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _ref():
 s7=sbk(S8L,WL[7],K[7]); a6,a5,a4,a3,e6,e5,e4=s7[:7]
 a2=(e6 -((a6 -S0(a5)-mj(a5,a4,a3))&M))&M
 a1=(e5 -((a5 -S0(a4)-mj(a4,a3,a2))&M))&M
 a0=(e4 -((a4 -S0(a3)-mj(a3,a2,a1))&M))&M
 t1_7=(S8L[0]-S0(S8L[1])-mj(S8L[1],S8L[2],S8L[3]))&M
 t1_3=(a3 -S0(a2)-mj(a2,a1,a0))&M
 c7=(t1_7 -S1(S8L[5])-ch(S8L[5],S8L[6],S8L[7])-K[7]-t1_3)&M
 L=stp(*s7,WL[7],K[7]); R=stp(*s7,WR[7],K[7])
 return s7,a0,a1,a2,c7,L,R
S7,CA0,CA1,CA2,C7,R8L,R8R=((),0,0,0,0,(),())
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r43_v4_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r43_v4_B0_ref_1").digest())
CV1R=c43(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r43_v4|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r43_v4|1".encode()).digest())
def _bks(cv,tg):
 s=cv; ml=[0]*16; mr=[0]*16
 for r in range(7):
  t1=(tg[r]-S0(s[0])-mj(s[0],s[1],s[2]))&M
  wr=(t1 -s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M
  ml[r]=mr[r]=wr; s=stp(*s,wr,K[r])
 w7p=(WL[7]+S7[7]-s[7])&M
 w7_fast_ok=int(w7p==((C7 -cv[0])&M))
 ml[7]=w7p; mr[7]=(w7p+DW7)&M
 for r in range(8,16):ml[r]=WL[r]; mr[r]=WR[r]
 return ml,mr,w7_fast_ok
def chk1(b0,k6_idx):
 cv1=c43(IV,b0); tg=(CA0,CA1,CA2,S7[3],S7[2],S7[1],S7[0])
 ml0,mr0,f7ok=_bks(cv1,tg)
 s8L0=c8(cv1,ml0); s8R0=c8(cv1,mr0)
 w16_0=(s1(ml0[14])+ml0[9]+s0(ml0[1])+ml0[0])&M
 w17_0=(s1(ml0[15])+ml0[10]+s0(ml0[2])+ml0[1])&M
 w18_0=(s1(w16_0)+ml0[11]+s0(ml0[3])+ml0[2])&M
 bk=int(s8L0==R8L and s8R0==R8R)
 dw8=int(((mr0[8]-ml0[8])&M)==((WR[8]-WL[8])&M))
 dh=int(w16_0==W16 and w17_0==W17 and w18_0==W18)
 w18_tgt=W18
 for kb in range(6):
  if (k6_idx>>kb)&1:w18_tgt^=B6[kb]
 t10=(CA0 -S0(cv1[0])-mj(cv1[0],cv1[1],cv1[2]))&M; e1=(cv1[3]+t10)&M
 t11=(CA1 -S0(CA0)-mj(CA0,cv1[0],cv1[1]))&M; e2=(cv1[2]+t11)&M
 t12=(CA2 -S0(CA1)-mj(CA1,CA0,cv1[0]))&M
 w2q=(w18_tgt -s1(W16)-WL[11]-s0(ml0[3]))&M
 f0n=(t12 -S1(e2)-ch(e2,e1,cv1[4])-K[2]-w2q)&M
 w1q=(W17 -s1(WL[15])-WL[10]-s0(w2q))&M
 g0n=(t11 -S1(e1)-ch(e1,cv1[4],f0n)-K[1]-w1q)&M
 w0q=(W16 -s1(WL[14])-WL[9]-s0(w1q))&M
 h0n=(t10 -S1(cv1[4])-ch(cv1[4],f0n,g0n)-K[0]-w0q)&M
 cvb=(cv1[0],cv1[1],cv1[2],cv1[3],cv1[4],f0n,g0n,h0n)
 ml,mr,f7ok2=_bks(cvb,tg); hL,s8L,s19L,s20L,WL4=c43s(cvb,ml); hR,s8R,s19R,s20R,WR4=c43s(cvb,mr)
 if s8L!=R8L or s8R!=R8R:bk=0
 qL=stp(*s19L,0,K[19]); qR=stp(*s19R,D,K[19]); w19R=(WL4[19]+D)&M
 co=int(WL4[16]==W16 and ((WR4[16]-WL4[16])&M)==DW16
             and WL4[17]==W17 and ((WR4[17]-WL4[17])&M)==DW17
             and WL4[18]==w18_tgt and ((WR4[18]-WL4[18])&M)==DW18
             and WR4[19]==w19R and WR4[20]==WL4[20]
             and s19L[0]==s19R[0] and (s19L[0]&XA)==XA
             and (s19L[4]^s19R[4])==M20
             and qL[0]==qR[0] and qL[4]==qR[4]
             and s20L[0]==s20R[0] and s20L[4]==s20R[4])
 tL,tR=s20L,s20R
 for r in range(20,43):tL=stp(*tL,WL4[r],K[r]); tR=stp(*tR,WR4[r],K[r])
 return bk,dw8,f7ok&f7ok2,co,int(tuple((cvb[i]+tL[i])&M for i in range(8))==hL and tuple((cvb[i]+tR[i])&M for i in range(8))==hR),dh
def main():
 global S7,CA0,CA1,CA2,C7,R8L,R8R
 S7,CA0,CA1,CA2,C7,R8L,R8R=_ref()
 req=json.loads(sys.stdin.read()); out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0))); sd=str(tr["seed"])
  bo=d8=f7f=co=to=dh=nmsg=0
  for j in range(32):
   nmsg+=1
   a,b,f7_,c,d,e=chk1(db0(sd,j),(ti*32+j)&63)
   bo+=a; d8+=b; f7f+=f7_; co+=c; to+=d; dh+=e
  st=int(ti>0 or (c43(IV,B0R)==CV1R and chk1(B0R,0)[:5]==(1,1,1,1,1)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,
     "observations":{"messages":nmsg,"back_solve_ok":bo,"w8_untouched_ok":d8,
                                     "w7p_fast_eq_ok":f7f,"core_agree":co,"tail_agree":to,
                                     "direct_pin_hits":dh,"self_test_binding_ok":st}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
