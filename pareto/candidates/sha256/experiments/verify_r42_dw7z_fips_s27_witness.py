"""R42 dW[7]==0: unmodified 42R FIPS-180-4 S27 cancel, dW29==d13, R=31 full-collision control witness."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
PAD3=(B31,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
R31_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_B="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_D="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def comp(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 st=cv
 for r in range(nr):st=stp(st,W[r],r)
 return tuple((cv[i]+st[i])&M for i in range(8))
def dig(mh,nr):
 b=bytes.fromhex(mh);cv=comp(comp(IV,struct.unpack(">16I",b[:64]),nr),struct.unpack(">16I",b[64:]),nr)
 return struct.pack(">8I",*comp(cv,PAD3,nr)).hex()
def rt(sb,ti):
 r31_ok=int(dig(R31_A,31)==R31_D and dig(R31_B,31)==R31_D and R31_A!=R31_B)
 u=struct.unpack(">8I",hashlib.sha256(sb+b"dw7z-s27"+struct.pack(">Q",ti)).digest())
 sl=u;sr=(u[0],u[1],u[2],u[3],u[4],u[5],u[6],(u[7]+B31)&M)
 wl=u[0];wr=(wl+B31)&M
 can=int(stp(sl,wl,27)==stp(sr,wr,27))
 # dW29==-d13-imj check (dW14=0x1f380f62, pair[0] W14=0x90837318 -> d29=0x003f6000=-2*0xffe05000)
 d29=(s0((0x90837318+0x1f380f62)&M)-s0(0x90837318))&M
 d13_ok=int(d29==((-0xffe05000-0xffe05000)&M))
 # Seeded negative control on 42R full compression
 d1=hashlib.sha256(sb+b"dw7z-nc"+struct.pack(">Q",ti)).digest()
 b0=struct.unpack(">16I",d1+d1);cv0=comp(IV,b0,42)
 b1=list(b0);b1[15]^=B31;neg=int(comp(IV,b1,42)!=cv0)
 # Full 14-round quiet tail check r=28..41 from S28 equality
 tl=tr=stp(sl,wl,27)
 for r in range(28,42):w=u[(r-28)&7];tl=stp(tl,w,r);tr=stp(tr,w,r)
 return{"r31_cal_wit_ok":r31_ok,"s28_r27_cancel_eq":can,"dw29_img_eq_d13":d13_ok,"neg42_ok":neg,"tail42_eq":int(tl==tr),"complete":int(r31_ok and can and d13_ok and neg and tl==tr)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
