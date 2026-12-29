"""R42 dW[7]==0 B5_K20 live public-seed sanity check: 256 fresh 25b-CG cores, R_19 survival & live F_27|42R."""
import hashlib,json,math,struct,sys
M=0xFFFFFFFF;M64=(1<<64)-1;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6;ME19=0x20040200;DE18=0x7FFFFE00
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000
C0M=0x58A91495;C0V=0x10880080;C2M=0x50A11494;C2V=0x00800080;C4V=0x40000200
B5_M=(0xFABD1ED5,0x62150240,0x56BDB7BC,0x60051600,0x40011600,0x40010000)
B5_V=(0x00000800,0x40010000,0x00140028,0x00001400,0,0)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def stp(s,w,k):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def core(u):
 A17=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);AL16=db|A1_19;AR16=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M);EL17=gb|(E1_20|C2V);ER17=gb|(E2_20|C2V);hb=u[3]&(~ME19&M);EL16=hb|ME19;ER16=hb
 ER15=u[4]|C4V;EL15=(ER15+DE18)&M;AL15=u[5];AR15=AL15^B31;A18=(RCA+RW18)&M;E18=(RCE+RW18)&M
 return(A18,A17,AL16,AL15,E18,EL17,EL16,EL15),(A18,A17,AR16,AR15,E18,ER17,ER16,ER15)
def rt(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+b"dw7z-h6reg"+struct.pack(">Q",ti)).digest()[:8],"big")
 nc=256 if ti==0 else 4;fl=0;h27=0
 for _ in range(nc):
  u=[]
  for _ in range(8):st,z=r64(st);u.append(z&M)
  L,R=core(u);W=[]
  for _ in range(16):st,z=r64(st);W.append(z&M)
  for t in range(16,28):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
  L=stp(L,W[19],K42[19]);R=stp(R,W[19],K42[19])
  if((L[0]-R[0])&M)!=B31 or L[4]!=R[4]:fl+=1
  for r in range(20,27):L=stp(L,W[r],K42[r]);R=stp(R,W[r],K42[r])
  if L[0]==R[0]and L[4]==R[4]:h27+=1
 return{"regen_cores":nc,"total_r19_fails":fl,"f27_hits":h27,"archival_replay":0,"holdout_nonce_present":0,"h6_live_regen_ok":int(fl==0),"complete":int(fl==0)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
