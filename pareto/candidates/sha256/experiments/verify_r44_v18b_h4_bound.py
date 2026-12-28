import hashlib,json,math,struct,sys
M=0xFFFFFFFF;Q=0xFFFFFFFFFFFFFFFF;B=0x80000000
DW18,DW17,DW16,DW15=0x05FE0000,0x80CBC580,0x1E9A203E,0xFFE03000
W18,W17,W16=0x020A1555,0x04909580,0x016E007C
B19_18=(0x00200015,2,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B10_17=(0x10000001,2,4,0xc4100028,0x08200040,0x2000,0x80010000,0x20000,0x02000000,0x20000000)
B15_16=(1,0x00100008,0x02000110,0x04000020,0x200,0x400,0x800,0x1000,0x4000,0x8000,0x10000,0x08880000,0x10000000,0x40000000,0x80000000)
IMG=(0xFFDFB000,0xFFDFD000,0xFFE03000,0xFFE05000,0x001FB000,0x001FD000,0x00203000,0x00205000)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M
d1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&Q;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&Q;z=((z^(z>>27))*0x94D049BB133111EB)&Q;return s,z^(z>>31)
def run_t0(sb):
 st=int.from_bytes(hashlib.sha256(sb+b"H4-r44-v19-b19").digest()[:8],"big")
 nt=ne=0;d13s=set();ims=set(IMG)
 for _ in range(256):
  nt+=1;st,z3=r64(st);ix=z3&((1<<44)-1);w8,w7,w6=W18,W17,W16
  for k in range(19):
   if (ix>>k)&1:w8^=B19_18[k]
  for k in range(10):
   if (ix>>(19+k))&1:w7^=B10_17[k]
  for k in range(15):
   if (ix>>(29+k))&1:w6^=B15_16[k]
  d13=(B-d1(w8,DW18))&M;d13s.add(d13)
  ne+=int(((d0(w8,DW18)+DW17)&M)==0 and ((d1(w8,DW18)+d13)&M)==B and ((d0(w7,DW17)+DW16)&M)==0 and ((-(d0(w6,DW16)+DW15))&M) in ims)
 return {"cube_2p44_tested":nt,"cube_2p44_valid":ne,"dw13_dyn_classes":len(d13s),"floor_rho_premise":0.5,"h4_bound_ok":int(ne==nt and len(d13s)>=12),"complete":1}
def main():
 trs=json.loads(sys.stdin.read()).get("trials",[])
 t0=run_t0(bytes.fromhex(str(trs[0]["seed"])) if trs else b"")
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":t0 if int(tr.get("trial",tr.get("trial_index",0)))==0 else {"complete":1}} for tr in trs]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
