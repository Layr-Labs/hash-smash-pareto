"""R42 dW[7]==0 32br H4 consistency check: b8f=1&b15f=1 (8,192/br), f19=0, live dW7=0 ds0(w8,dW8)==-D16 cube."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;D17=0x11002000;D16=0xF9FE0000;D14=0x1F380F62;B31=0x80000000
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M;ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def rt(sb,ti):
 u=struct.unpack("<8I",hashlib.sha256(sb+b"dw7z-h4"+struct.pack(">Q",ti)).digest())
 BS=(1,2,4,8,0x40,0xA2000400,0x00801000,0x2000,0x10000,0x20000,0x200000,0x88000000,0x10000000)
 R8B=(7,8,14,21,22,27,31);W80=0x7102B26B;DW8=0x668A51A5;TD16=(-D16)&M
 ok15=0;ok16=0;ok8=0;nd=64 if ti==0 else 16
 for j in range(nd):
  m=(u[0]+j*0x9E3779B9)&0x1FFF;w15=0x07F6A107
  for k,bv in enumerate(BS):
   if(m>>k)&1:w15^=bv
  if ds0(w15,0x7EABC180)==((-D14)&M)and((w15>>8)&1)==1 and((w15>>15)&1)==1:ok15+=1
  w16=(u[1]^j*0x85EBCA6B)&M
  w16=(w16&~0x0A0E0000)|0x08020000|(((w16>>10)&1)<<19)
  d11=(B31-ds1(w16,D16))&M
  if(d11&15)==1 and((w16>>25)&1)==0 and((w16>>27)&1)==1:ok16+=1
  r8m=(u[2]+j*17)&0x7F;w8=W80
  for k,bt in enumerate(R8B):
   if(r8m>>k)&1:w8^=1<<bt
  dw7=(TD16-ds0(w8,DW8))&M;dw7_nc=(TD16-ds0(w8^1,DW8))&M
  if dw7==0 and dw7_nc!=0:ok8+=1
 r8_ok=int(ok8==nd)
 return{"n_checked":nd,"b8f1_b15f1_ok":ok15,"f19_m3_ok":ok16,"r8_target_ok":r8_ok,"h4_chain_check_ok":int(ok15==nd and ok16==nd and r8_ok),"complete":int(ok15==nd and ok16==nd and r8_ok)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
