import hashlib,json,sys
M32=0xffffffff
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(e,f,g): return g^(e&(f^g))
DW16,DW17,DW14,DW12,DK=0x05fe0000,0x11002000,0x1f38115e,0x0bfbb998,0x80000000
W17=0x0486c3c4
K6=[0x80,0x400,0x1000,0x10000,0x800010,0x40200004]
D13=[0x00205000,0x00203000,0x001fd000,0x001fb000]
W18=[0x5c5a4ba6,0xaca0ccb9,0x758315af,0xcd538e80]
D15_B=(0x7eabc180,0x7eac3e80)
FV_B=(0x00084090,0x40080000)
FM6=0x415c4090
WF_WIT_BASE=(0x2a8b5ed2,0xdeabaa6c)
M1_XOR=(0,0x40000004,0x00008000,0x40008004)
M1_D12=(0x0bfbb998,0x0bfbc998,0xebfbb958,0xebfbc958)
def ds0(w,d): return (s0((w+d)&M32)-s0(w))&M32
def ds1(w,d): return (s1((w+d)&M32)-s1(w))&M32
def _sg_ok(a_lo,bk):
 hi,lo=a_lo>>3,a_lo&7;bl,bh=bk&7,bk>>3
 cl=1 if (lo+bl)>=8 else 0
 return (((lo+bl)&7)|(((hi+bh+cl)&7)<<3))==((a_lo+bk)&63) and (1 if (hi+bh+cl)>=8 else 0)==((a_lo+bk)>>6)
def _csa32(a,b,c):
 t=a^b;return t^c,((a^(t&(a^c)))<<1)&M32
def _csa_k32(a,b,k):
 t=a^b;return t^k,(((a&b)|(k&t))<<1)&M32
def _w6p_h(a,b,e,f,g,h,xp,w39,w34,w26,w25,cgiv,m54x,chb,chx,c6b):
 s1w,s0w,S1e,S0a,chv=s1(w39),s0(w26),S1(e),S0(a),ch(e,f,g)
 mj=b^((a^b)&xp)
 s0v,c0=_csa_k32(s1w,w34,0x12244cb2)
 s1v,c1=_csa32(s0w,w25,h)
 s2v,c2=_csa32(S1e,chv,S0a)
 s3v,c3=_csa32(mj,s0v,c0)
 s4v,c4=_csa32(s1v,c1,s2v)
 s5v,c5=_csa32(c2,s3v,c3)
 s6v,c6=_csa32(s4v,c4,s5v)
 s7v,c7=_csa32(c5,s6v,c6)
 a3=(s7v+c7)&M32
 sg=(a3+cgiv)&M32;mjf=m54x&a3;chf=chb^(chx&sg)
 t0,k0=_csa_k32(c6b,(~a)&M32,2)
 t1,k1=_csa32(t0,k0,mjf)
 t2,k2=_csa32(t1,k1,(~chf)&M32)
 return (t2+k2)&M32,a3
def _load_req():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return q
def main():
 req=_load_req()
 k6_bad0=0
 for m in range(64):
  w=W17
  for b in range(6):
   if (m>>b)&1:w^=K6[b]
  if ds0(w,DW17)!=((-DW16)&M32) or ds1(w,DW17)!=((-DW12)&M32):k6_bad0+=1
 d13_bad0=sum(1 for di in range(4) if ds0(W18[di],DK)!=((-DW17)&M32) or ds1(W18[di],DK)!=((-D13[di])&M32))
 m1_bad=0
 for x,d12 in zip(M1_XOR,M1_D12):
  wr=W17^x
  if ds0(wr,DW17)!=((-DW16)&M32) or ds1(wr,DW17)!=((-d12)&M32):m1_bad+=1
 trials_out=[]
 for tr in req["trials"]:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  h=hashlib.sha256(sb+b"r42v6_5b_kat").digest()
  ws=[int.from_bytes(h[4*i:4*i+4],"little") for i in range(8)]
  s0_int=int.from_bytes(h[:8],"little");w_rand=ws[2];a_lo=s0_int&63;bk=(s0_int>>6)&63
  sg_bad=sum(1 for bki in range(64) if not _sg_ok(a_lo,bki)) if t==0 else (0 if _sg_ok(a_lo,bk) else 1)
  fam=(s0_int>>16)&1;d6_0=(-D15_B[fam])&M32;w6_wit=WF_WIT_BASE[fam]
  fv_ok=1 if (ds0(w6_wit,d6_0)==((-DW14)&M32) and (w6_wit&FM6)==FV_B[fam] and ds0(w6_wit^0x10,d6_0)!=((-DW14)&M32)) else 0
  km=(s0_int>>17)&63;wk=W17
  for b in range(6):
   if (km>>b)&1:wk^=K6[b]
  k6_neg_rej=1 if (ds0(wk,DW17)==((-DW16)&M32) and ds1(wk,DW17)==((-DW12)&M32) and ds0(wk^1,DW17)!=((-DW16)&M32)) else 0
  d15_ds0_ok=1 if ((D15_B[1]-D15_B[0])==0x7d00 and ds0(w6_wit,d6_0)==((-DW14)&M32) and ds0(w_rand,DW17)!=0) else 0
  tsh_ok=1 if (ds0(0x3b7e68e5,0x04000000)==0x0087ff00 and ds0(0xe425b869,0xfc000000)==0x0087ff00 and ds0(0x986dca30,((-D15_B[0])-0x0087ff00)&M32)==((-DW14)&M32) and ds0(0x3b7e68e5^0x04000000,0x04000000)!=0x0087ff00) else 0
  x0=ws[0];qhi=w_rand&0xe0000000;sh_ok=1
  for fm in (0,1):
   hi1=(((x0>>16)+(1 if fm else 0xffff)-0x0800)&0xffff);rh1=(x0&0xffff)|(hi1<<16)
   sh1=0x07ff0000 if fm else 0x08010000;sh2=0xf7ff0000 if fm else 0xf8010000
   if rh1!=((x0-sh1)&M32) or ((rh1+0x10000000)&M32)!=((x0-sh2)&M32):sh_ok=0
   if (((0x08010000^(0x0ffe0000 if fm else 0))&M32)!=sh1) or (((0xf8010000^(0x0ffe0000 if fm else 0))&M32)!=sh2):sh_ok=0
  v2_ok=1 if ((((x0&0x1fffffff)|((((x0>>29)+(qhi>>29))&7)<<29))==((x0+qhi)&M32)) and sh_ok and (((x0&0xff)|((((x0>>8)-0x7d)&0xffffff)<<8))==((x0-0x7d00)&M32))) else 0
  h2=hashlib.sha256(sb+b"r42v6_w6p").digest();hv=[int.from_bytes(h2[4*i:4*i+4],"little") for i in range(8)]
  a,b,e,f,g,hh,xp,w39=ws;w34,w26,w25,cgiv,m54x,chb,chx,c6b=hv
  got_w,got_a3=_w6p_h(a,b,e,f,g,hh,xp,w39,w34,w26,w25,cgiv,m54x,chb,chx,c6b)
  w41=(s1(w39)+w34+s0(w26)+w25)&M32;exp_a3=(hh+0x12244cb2+w41+S1(e)+ch(e,f,g)+S0(a)+(b^((a^b)&xp)))&M32
  sg=(exp_a3+cgiv)&M32;exp_w=(c6b-a+(m54x&exp_a3)-(chb^(chx&sg)))&M32
  csa_ok=1 if (got_a3==exp_a3 and got_w==exp_w) else 0
  comp=1 if (k6_bad0==0 and d13_bad0==0 and m1_bad==0 and sg_bad==0 and k6_neg_rej and fv_ok and d15_ds0_ok and tsh_ok and v2_ok and csa_ok) else 0
  trials_out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"k6_bad":k6_bad0,"d13_bad":d13_bad0,"m1_bad":m1_bad,"sg_bad":sg_bad,"k6_neg_rej":k6_neg_rej,"fv_wit_ok":fv_ok,"ds0_nz_ok":d15_ds0_ok,"tsh_ok":tsh_ok,"v2_ok":v2_ok,"csa_ok":csa_ok,"complete":comp}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials_out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
