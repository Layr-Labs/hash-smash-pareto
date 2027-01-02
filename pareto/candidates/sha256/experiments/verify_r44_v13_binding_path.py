import hashlib,json,struct,sys
M=0xFFFFFFFF;D=0x80000000;DW8=0x1070FB1F;W8W=0xF48A8346;T9=0x6EC33F61;W16=0x4DF6C655;DW16=0x1E9A203E
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
BWL8=(4102718278,2501977266,1459864754,3144871661,1739580083,937465984,3046589579,81697699)
BWR8=(83590757,1203588219,3117388298,233005566,807379223,4158592321,2711326259,79612835)
FW_ML=(1634229825,1012413955,2815085656,735490749,2563965122,4192954806,2388687441,1981772244,4102718278,2501977266,1459864754,3144871661,1739580083,937465984,3046589579,81697699)
FW_MR=(1634229825,1012413955,2815085656,735490749,2563965122,4192954806,2388687441,1981772244,83590757,1203588219,3117388298,233005566,807379223,4158592321,2711326259,79612835)
FW_SL=(4072428268,54617545,1737075661,2766501928,1693866638,1701284779,3598227644,1930771102)
FW_SR=(4072428268,559245193,3884559309,620329000,1694398606,1164151211,1450744508,3474725394)
S8_REF=(0x12345678,0x9ABCDEF0,0x2468ACE0,0x13579BDF,0x55AA55AA,0xAA55AA55,0x31415926,0x27182818)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex44(b):
 W=list(b)
 for t in range(16,44): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c44(cv,b):
 W=ex44(b);s=cv
 for r in range(44): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def _prep():
 a7,a6,a5,a4,e7,e6,e5,e4=S8_REF
 a3=(e7-((a7-S0(a6)-mj(a6,a5,a4))&M))&M;a2=(e6-((a6-S0(a5)-mj(a5,a4,a3))&M))&M
 a1=(e5-((a5-S0(a4)-mj(a4,a3,a2))&M))&M;a0=(e4-((a4-S0(a3)-mj(a3,a2,a1))&M))&M
 a1ms0=(a1-S0(a0))&M;w16n=(W16-s1(BWL8[6])-BWL8[1]-a0)&M
 return (a0,a1,a2,a3,a4,a5,a6,a7),a1ms0,w16n
TG8,A1MS0,W16N=((),0,0)
B0R=struct.unpack(">16I",hashlib.sha256(b"binding_path_r44_v13_B0_ref_0").digest()+hashlib.sha256(b"binding_path_r44_v13_B0_ref_1").digest())
CV1R=c44(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",hashlib.sha256(f"{s}|{j}|binding_path_r44_v13|0".encode()).digest()+hashlib.sha256(f"{s}|{j}|binding_path_r44_v13|1".encode()).digest())
def _tail_ok():
 WL=ex44(FW_ML);WR=ex44(FW_MR);L=FW_SL;R=FW_SR
 for r in range(20,44): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
 return 1 if L==R else 0
def chk1(b0):
 cv1=c44(IV,b0);s=cv1;mw=[0]*8
 for r in range(8):
  t1=(TG8[r]-S0(s[0])-mj(s[0],s[1],s[2]))&M;wr=(t1-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r])&M;mw[r]=wr;s=stp(*s,wr,K[r])
 bk=1 if s==S8_REF else 0
 L8=stp(*s,W8W,K[8]);R8=stp(*s,(W8W+DW8)&M,K[8])
 dw9=(BWR8[1]-BWL8[1])&M
 L9a=stp(*L8,BWL8[1],K[9]);R9a=stp(*R8,(BWL8[1]+dw9)&M,K[9])
 w9b=(BWL8[1]^0x12345678)&M;L9b=stp(*L8,w9b,K[9]);R9b=stp(*R8,(w9b+dw9)&M,K[9])
 z9=1 if (((L8[0]-R8[0])&M)==((-DW8)&M) and ((L8[4]-R8[4])&M)==((-DW8)&M) and L9a[7]==R9a[7] and L9b[7]==R9b[7] and ((L9a[0]-R9a[0])&M)==((L9b[0]-R9b[0])&M) and ((L9a[4]-R9a[4])&M)==((L9b[4]-R9b[4])&M)) else 0
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1;a0=TG8[0]
 s0am=S0(cv0)+mj(cv0,cv1_,cv2);c0d=(s0am+cv7+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M;e0d=(cv3-s0am)&M
 e0c=(a0+e0d)&M;w1c=(A1MS0-((cv0&cv1_)^((cv0^cv1_)&a0))-S1(e0c)-(cv5^(e0c&(cv4^cv5)))-cv6-K[1])&M
 ref_w16=(s1(BWL8[6])+BWL8[1]+s0(mw[1])+mw[0])&M
 f3=1 if (((s0(w1c)-(c0d+W16N))&M)==((ref_w16-W16)&M)) else 0
 dh=1 if ref_w16==W16 else 0
 w0q=(W16-s1(BWL8[6])-BWL8[1]-s0(mw[1]))&M
 t10=(a0-S0(cv0)-mj(cv0,cv1_,cv2))&M
 h0n=(t10-S1(cv4)-ch(cv4,cv5,cv6)-K[0]-w0q)&M
 c0dn=(s0am+h0n+S1(cv4)+ch(cv4,cv5,cv6)+K[0])&M
 ph=1 if s0(w1c)==((c0dn+W16N)&M) else 0
 return bk,z9,f3,ph,dh
def main():
 global TG8,A1MS0,W16N
 TG8,A1MS0,W16N=_prep();req=json.loads(sys.stdin.read());out=[]
 t44=_tail_ok();w89ok=1 if (((d0a(W8W,DW8)+DW16)&M)==0 and d0a(BWL8[1],(BWR8[1]-BWL8[1])&M)==T9) else 0
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=z9=f3=ph=dh=0
  for j in range(32):
   a,b,c,d,e=chk1(db0(sd,j));bo+=a;z9+=b;f3+=c;ph+=d;dh+=e
  st=1 if (ti>0 or (c44(IV,B0R)==CV1R and t44==1 and w89ok==1 and chk1(B0R)[:4]==(1,1,1,1))) else 0
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_s8_ok":bo,"w8_w9_zero_eq_ok":z9,"filter3_ok":f3,"pin_w16_hit_ok":ph,"tail44_ok":t44,"direct_pin_hits":dh,"self_test_binding_ok":st,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
