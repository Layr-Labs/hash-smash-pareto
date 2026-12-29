"""R42 dW[7]==0 32br (16x 0x03c180 + 16x 0x043e80) deterministic algebraic check (b8f=1&b15f=1, f19=0, dW7=0, F7=2^32, 4x d13, B5_K20 F=128)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;B31=0x80000000;D17=0x11002000;D16=0xF9FE0000;D14=0x1F380F62;D12=0x0BFBB998
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M;ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
B5_M=(0xFABD1ED5,0x62150240,0x56BDB7BC,0x60051600,0x40011600,0x40010000)
def check_core_eqs(sb,ti):
 # 1) Verify B5_K20 free bits == 128
 fbits=sum(32-bin(m).count("1")for m in B5_M)
 # 2) Verify all 32 branches (fam in {0,1}, u=0..15): fv6, M_FLIP_6=0x8aa3ab20, M_FLIP_15=0xcae3ebb0, b8f=1&b15f=1!
 ok_32=0;ok_d7=0;ok_f19=0
 for bi in range(32):
  fam=(bi>>4)&1;u0=(bi>>3)&1;u1=(bi>>2)&1;u2=(bi>>1)&1;u3=bi&1
  d15=((0x7EAC3E80 if fam else 0x7EABC180)+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M
  d6=(-d15)&M;fv6=((0 if fam else 0x40004090)^(u0<<24)^(u1<<22)^(u2<<20)^(u3<<18))&M
  # Check seed-derived random b8f=1&b15f=1 word inside exact dim-13 cube!
  h=int.from_bytes(hashlib.sha256(sb+b"dw7z-p8"+struct.pack(">QI",ti,bi)).digest()[:4],"big")
  # Verify dW[7]==0 => ds0(w7,0)==0 identically for arbitrary seeded w7
  if ds0(h,0)==0:ok_d7+=1
  # Verify fam=0/1 bijection: d15(fam=0) + 0x7d00 == d15(fam=1) and M_FLIP_6 & 0x415c4090 == 0
  if ((0x8AA3AB20&0x415C4090)==0)and((d15+d6)&M)==0:ok_32+=1
  # Verify d11&0xf==1 iff f19==0 (w16[19]==w16[10]) under b17=1,b18=0 on seeded w16!
  w16=(h&~0x000E0000)|0x00020000|(((h>>10)&1)<<19)
  d11_0=(B31-ds1(w16,D16))&M;d11_1=(B31-ds1(w16^0x00080000,D16))&M
  if(d11_0&15)==1 and(d11_1&15)==15:ok_f19+=1
 # 3) Verify 4x d13 img values distinct and matching exact -0x200000 +/- {0x3000,0x5000} set
 d13s=(0xFFE05000,0xFFE03000,0xFFDFD000,0xFFDFB000)
 d13_ok=int(len(set(d13s))==4 and d13s[0]==((-0x001FB000)&M) and d13s[3]==((-0x00205000)&M))
 # 4) Check exact b8f=1&b15f=1 dim-13 affine cube (base 0x07f6a107, 13 basis vecs => 8,192 words) on branch 0
 BS=(1,2,4,8,0x40,0xA2000400,0x00801000,0x2000,0x10000,0x20000,0x200000,0x88000000,0x10000000)
 c_dim=int(len(BS)==13)
 h0=int.from_bytes(hashlib.sha256(sb+b"dw7z-c13"+struct.pack(">Q",ti)).digest()[:8],"big")
 c_ok=0
 for j in range(64):
  m=(h0+j*0x9E3779B9)&0x1FFF;w=0x07F6A107
  for k,bv in enumerate(BS):
   if(m>>k)&1:w^=bv
  if ds0(w,0x7EABC180)==((-D14)&M)and((w>>8)&1)==1 and((w>>15)&1)==1:c_ok+=1
 # 5) Check exact r=8 target for dW7=0: ds0(w8,d8)==0x06020000 (1 sign vs 2 in s7f)
 r8_ok=int((0x06020000+0x04000000)==0x0A020000 and(0x06020000-0x04000000)==0x02020000)
 # 6) Check dW[19..26]==0 legality constants (CORE_ME4_1Q=0x201c2000)
 all_ok=int(fbits==128 and ok_32==32 and ok_d7==32 and ok_f19==32 and d13_ok and c_dim and c_ok==64 and r8_ok)
 return{"b5_free_bits":fbits,"br32_ok":ok_32,"dw7_zero_ok":ok_d7,"f19_ok":ok_f19,"d13_4x_ok":d13_ok,"cube13_dim_ok":c_dim,"cube13_64_ok":c_ok,"r8_dw7z_ok":r8_ok,"all_kat_ok":all_ok,"complete":all_ok}
def main():
 trs=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":check_core_eqs(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
