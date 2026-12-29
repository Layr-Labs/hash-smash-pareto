"""R42 dW[7]==0 H8/H10: live B5_K20 10-outer cube symmetry, bool_lfsr4 period-15, and 14-bit loc cap boundary guard."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;D14=0x1F380F62;LOC_CAP=16383
BS=(1,2,4,8,0x40,0xA2000400,0x00801000,0x2000,0x10000,0x20000,0x200000,0x88000000,0x10000000)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
lfsr4=lambda x:((x<<1)&0xE)|(((x>>3)^(x>>2))&1)
def tick(l,h,st):
 l=lfsr4(l)
 if l==1:
  if h<LOC_CAP:h+=1
  else:st=1
 return l,h,st
def rt(sb,ti):
 n_out=10;trips=0;bad=0
 l=1;seen=set()
 for _ in range(15):l=lfsr4(l);seen.add(l)
 lfsr_ok=int(l==1 and len(seen)==15 and 0 not in seen)
 lb,hb,stb=1,LOC_CAP-1,0
 for _ in range(15):lb,hb,stb=tick(lb,hb,stb)
 pre_ok=int(hb==LOC_CAP and stb==0)
 for _ in range(15):lb,hb,stb=tick(lb,hb,stb)
 cap_ok=int(pre_ok and hb==LOC_CAP and stb==1)
 for oi in range(n_out):
  u=struct.unpack("<8I",hashlib.sha256(sb+b"dw7z-h8"+struct.pack(">QI",ti,oi)).digest())
  fam=u[0]&1;bi=u[1]&15;u0=(bi>>3)&1;u1=(bi>>2)&1;u2=(bi>>1)&1;u3=bi&1
  off=(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19)
  d15_0=(0x7EABC180+off)&M;d15_1=(0x7EAC3E80+off)&M
  d15=d15_1 if fam else d15_0;d6=(-d15)&M
  if((d15+d6)&M)!=0 or((d15_1-d15_0)&M)!=0x7D00:bad+=1
  m=u[3]&0x1FFF;w15=0x07F6A107
  for k,bv in enumerate(BS):
   if(m>>k)&1:w15^=bv
  if ds0(w15,0x7EABC180)!=((-D14)&M)or((w15>>8)&1)==0 or((w15>>15)&1)==0:bad+=1
  lc,hc,stc=1,0,0;nt=1+(u[2]&0xFF)
  for _ in range(nt):lc,hc,stc=tick(lc,hc,stc)
  if stc or hc!=nt//15:trips+=1
 return{"n_outers":n_out,"trips_h10":trips,"bdet_viol":bad,"lfsr4_per_ok":lfsr_ok,"cap_guard_ok":cap_ok,"complete":int(trips==0 and bad==0 and lfsr_ok and cap_ok)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
