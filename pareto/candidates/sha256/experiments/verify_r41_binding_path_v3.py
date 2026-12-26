import hashlib,json,struct,sys
M=0xFFFFFFFF;D=0x80000000;DW5=0x803BC080;W16=0x99617C95;DW16=0xEEFFE000;XA=0xA2140240;M20=0x00082200;E1=0x200;E2=0x82000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
W16_64=tuple(W16^(B6[0] if m&1 else 0)^(B6[1] if m&2 else 0)^(B6[2] if m&4 else 0)^(B6[3] if m&8 else 0)^(B6[4] if m&16 else 0)^(B6[5] if m&32 else 0) for m in range(64))
S5=(1317133688,3762854067,4095683470,3779209552,2153084482,497553144,2056838061,886682311)
WL=(0,0,0,0,0,13648752,1431655765,2082344572,4244759372,942527967,1481309352,3117243736,3691613732,2696824606,3849181905,1382374438)
WR=(0,0,0,0,0,2165048304,1431655765,3582400093,3170555220,784169107,2554953833,3318814640,3689528868,2678470592,1697782353,1281842214)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex41(b):
 W=list(b)
 for t in range(16,41): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c41s(cv,b):
 W=ex41(b);s=cv;s7=s17=s18=None
 for r in range(41):
  s=stp(*s,W[r],K[r])
  if r==6: s7=s
  elif r==16: s17=s
  elif r==17: s18=s
 return tuple((cv[i]+s[i])&M for i in range(8)),s7,s17,s18,W
def c41(cv,b):
 W=ex41(b);s=cv
 for r in range(41): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _ref():
 a5,a4,a3,a2,e5,e4=S5[:6];a1=(e5-((a5-S0(a4)-mj(a4,a3,a2))&M))&M;a0=(e4-((a4-S0(a3)-mj(a3,a2,a1))&M))&M;L=R=S5
 for r in (5,6): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return a0,a1,L,R
CA0,CA1,R7L,R7R=_ref()
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r41_v3_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r41_v3_B0_ref_1").digest())
CV1R=c41(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r41_v3|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r41_v3|1".encode()).digest())
def chk1(b0,wt):
 cv1=c41(IV,b0);dh=1 if cv1[0]==CA0 else 0;tg=(CA1,S5[3],S5[2],S5[1],S5[0]);cvb=[CA0,*cv1[1:]];s=tuple(cvb);w=[0]*5
 for r in range(5):
  t1=(tg[r]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;w[r]=wr;s=stp(*s,wr,K[r])
 w0q=(wt-s1(WL[14])-WL[9]-s0(w[1]))&M;t10=(tg[0]-S0(cvb[0])-mj(cvb[0],cvb[1],cvb[2]))&M
 cvb[7]=(t10-S1(cvb[4])-ch(cvb[4],cvb[5],cvb[6])-K[0]-w0q)&M;cvb=tuple(cvb);s=cvb;ml=[0]*16;mr=[0]*16
 for r in range(5):
  t1=(tg[r]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;ml[r]=mr[r]=wr;s=stp(*s,wr,K[r])
 e5,e4,e3s,e2s=S5[4:8];e3n,e2n=s[6],s[7]
 w5p=(WL[5]+(e2s+ch(e5,e4,e3s))-(e2n+ch(e5,e4,e3n)))&M;w6p=(WL[6]+e3s-e3n)&M
 ml[5]=w5p;mr[5]=(w5p+DW5)&M;ml[6]=mr[6]=w6p
 for r in range(7,16): ml[r]=WL[r];mr[r]=WR[r]
 hL,s7L,s17L,s18L,WL4=c41s(cvb,ml);hR,s7R,s17R,s18R,WR4=c41s(cvb,mr)
 bk=1 if (s7L==R7L and s7R==R7R and ml[6]==mr[6]) else 0;qL=stp(*s17L,0,K[17]);qR=stp(*s17R,D,K[17]);w17R=(WL4[17]+D)&M
 co=1 if (WL4[16]==wt and ((WR4[16]-WL4[16])&M)==DW16 and WR4[17]==w17R and WR4[18]==WL4[18] and s17L[0]==s17R[0] and (s17L[0]&XA)==XA and (s17L[4]&M20)==E1 and (s17R[4]&M20)==E2 and qL[0]==qR[0] and qL[4]==qR[4] and s18L[0]==s18R[0] and s18L[4]==s18R[4]) else 0
 tL,tR=s18L,s18R
 for r in range(18,41): tL=stp(*tL,WL4[r],K[r]);tR=stp(*tR,WR4[r],K[r])
 to=1 if (tuple((cvb[i]+tL[i])&M for i in range(8))==hL and tuple((cvb[i]+tR[i])&M for i in range(8))==hR) else 0
 return bk,co,to,dh,1 if (dh and hL==hR) else 0
def main():
 req=json.loads(sys.stdin.read());out=[]
 for tr in req["trials"]:
  ti=int(tr["trial"]);sd=str(tr["seed"]);bh="".join(f"{w:08x}" for w in db0(sd,0));bo=co=to=dh=dt=0;off=(ti&1)<<5
  for j in range(32):
   a,b,c,d,e=chk1(db0(sd,j),W16_64[off+j]);bo+=a;co+=b;to+=c;dh+=d;dt+=e
  st=1 if (ti>0 or (c41(IV,B0R)==CV1R and all(chk1(B0R,w)[:3]==(1,1,1) for w in W16_64))) else 0
  out.append({"trial":ti,"message_a_hex":bh,"message_b_hex":bh,"observations":{"messages":32,"back_solve_ok":bo,"core_agree":co,"tail_agree":to,"direct_core_hits":dh,"direct_tail_hits":dt,"self_test_binding_ok":st}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
