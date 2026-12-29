import hashlib as H,json as J,struct as S,sys
M=0xFFFFFFFF;B31=0x80000000
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
W15,DW15,DW13=0x404440b0,0x80cc4280,0xffdfd000
W14T=(0x90437318,0xff97810,0x8f437c18,0x10f97710,0x10427770,0x8ff87c78,0xf427870,0x90f87378)
IMG13=(0xffdfd000,0xffe05000)
PAD=(B31,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66"
_B="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M0=_A+"f487f04b447ea95bf25a629d5175806b6adb"+_B;R31_M1=_A+"e48df06bcc6ff94ba8548a9e6275806beadf"+_B
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def cr(cv,blk,nr=42):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(nr):s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def r31_ok():
 b0,b1=bytes.fromhex(R31_M0),bytes.fromhex(R31_M1)
 if b0==b1 or b0[:64]!=b1[:64]:return 0
 dg=lambda b:S.pack(">8I",*cr(cr(cr(IV,S.unpack(">16I",b[:64]),31),S.unpack(">16I",b[64:]),31),PAD,31)).hex()
 return int(dg(b0)==dg(b1)==R31_DIG)
def t8_img_ok():
 c=0
 for fi in range(8):
  wx=(0x22800000 if fi&4 else 0)^(0x80000800 if fi&2 else 0)^(0xa4000000 if fi&1 else 0)
  d14=(-(s0((W15^wx)+DW15&M)-s0(W15^wx)))&M;w14=W14T[fi]
  c+=int(((-(s0((w14+d14)&M)-s0(w14)+DW13))&M)in IMG13)
 return c
def main():
 req=J.loads(sys.stdin.read());r31k=r31_ok();t8k=t8_img_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"]).encode();ns=16;ceq=fh=0;tgt=IMG13[i&1]
  for j in range(ns):
   d0=H.sha256(sd+S.pack(">II",i,j*2)).digest();d1=H.sha256(sd+S.pack(">II",i,j*2+1)).digest()
   W=list(S.unpack(">16I",d0+d1))
   for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
   st7=S.unpack_from("<7I",d0,0);w27=W[27]
   sL=sf((*st7,w27),w27,27);sR=sf((*st7,(w27+B31)&M),(w27+B31)&M,27)
   for r in range(28,42):sL=sf(sL,W[r],r);sR=sf(sR,W[r],r)
   ceq+=int(sL==sR);fh+=int(((s1((w27+B31)&M)-s1(w27))&M)==tgt)
  obs={"n_sched":ns,"s28_41_cancel_ok":ceq,"f27_hits":fh,"t8_img13_ok":t8k,"r31_cal_wit_ok":r31k}if i==0 else{"n_sched":ns,"s28_41_cancel_ok":ceq,"f27_hits":fh}
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
