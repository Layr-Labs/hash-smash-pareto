"""Stage-1 fresh-coin witness for R39 v10 (optimized prefix-15 reuse of Wren's verify_r39_regen_s1.py; byte-identical 256-trial output)."""
import hashlib,json,math,struct,sys
M=0xFFFFFFFF
K=tuple(int(((p**(1/3))%1)*(1<<32))for p in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311))
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
def comp(W16,R):
 W=list(W16)
 for t in range(16,R):
  x,y=W[t-2],W[t-15]
  W.append((((x>>17|x<<15)^(x>>19|x<<13)^(x>>10))+W[t-7]+((y>>7|y<<25)^(y>>18|y<<14)^(y>>3))+W[t-16])&M)
 a,b,c,d,e,f,g,h=IV
 for t in range(R):
  t1=(h+((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))+(g^(e&(f^g)))+K[t]+W[t])&M
  t2=(((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))+(b^((a^b)&(b^c))))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(x+y)&M for x,y in zip(IV,(a,b,c,d,e,f,g,h))]
CC9=((0x7d7caace-(((0xe0f43016>>17)|(0xe0f43016<<15))^((0xe0f43016>>19)|(0xe0f43016<<13))^(0xe0f43016>>10)))+0x428a2f98)&M
PROOF_RATE=16574.3/98304.0
_K=None
def kat():
 global _K
 if _K is None:
  ok=1
  for m in(b"abc",b"",b"x"*55,bytes(range(40))):
   blk=m+b"\x80";blk=blk+b"\x00"*(56-len(blk))+struct.pack(">Q",8*len(m))
   ok&=int(b"".join(struct.pack(">I",x)for x in comp(struct.unpack(">16I",blk),64))==hashlib.sha256(m).digest())
  _K=ok
 return _K
def rt(sb,ti):
 heavy=ti==0;ncv=98304 if heavy else 128
 h=hashlib.sha256(sb+b"r39-witness-b0").digest()+hashlib.sha256(sb+b"r39-witness-b1").digest()
 W0=struct.unpack(">16I",h);base=W0[15]
 iv0,iv1,iv2,iv3,iv4,iv5,iv6,iv7=IV;kk=K;m32=M;cc9=CC9
 # Prefix-15 state (identical across all W15=base+i, matching compress39_b0_w15_reg!)
 a,b,c,d,e,f,g,hh=IV
 for t in range(15):
  t1=(hh+((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))+(g^(e&(f^g)))+kk[t]+W0[t])&m32
  t2=(((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))+(b^((a^b)&(b^c))))&m32
  hh,g,f,e,d,c,b,a=g,f,e,(d+t1)&m32,c,b,a,(t1+t2)&m32
 p15=(a,b,c,d,e,f,g,hh)
 t1_15b=(hh+((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))+(g^(e&(f^g)))+kk[15])&m32
 t2_15=(((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))+(b^((a^b)&(b^c))))&m32
 e15b=(d+t1_15b)&m32;a15b=(t2_15+t1_15b)&m32
 # Constant schedule words independent of W15:
 m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,m10,m11,m12,m13,m14=W0[:15]
 s0=lambda y:((y>>7|y<<25)^(y>>18|y<<14)^(y>>3))&m32
 s1=lambda y:((y>>17|y<<15)^(y>>19|y<<13)^(y>>10))&m32
 w16=(s1(m14)+m9+s0(m1)+m0)&m32;w18=(s1(w16)+m11+s0(m3)+m2)&m32;w20=(s1(w18)+m13+s0(m5)+m4)&m32
 w17b=(m10+s0(m2)+m1)&m32;w19b=(m12+s0(m4)+m3)&m32;w21b=(m14+s0(m6)+m5)&m32
 w22b=(s1(w20)+s0(m7)+m6)&m32;w23b=(w16+s0(m8)+m7)&m32
 c24=(s0(m9)+m8)&m32;c25=(w18+s0(m10)+m9)&m32;c26=(s0(m11)+m10)&m32;c27=(w20+s0(m12)+m11)&m32
 c28=(s0(m13)+m12)&m32;c29=(s0(m14)+m13)&m32
 s0_16=s0(w16);s0_18=s0(w18);s0_20=s0(w20)
 k16_22=(kk[16]+w16,kk[17],kk[18]+w18,kk[19],kk[20]+w20)
 k16,k17,k18,k19,k20,k21,k22,k23,k24,k25,k26,k27,k28,k29,k30,k31,k32,k33,k34,k35,k36,k37,k38=kk[16:39]
 hit=0
 for i in range(ncv):
  w15=(base+i)&m32
  # Rounds 15..38 from cached p15:
  w17=(w17b+((w15>>17|w15<<15)^(w15>>19|w15<<13)^(w15>>10)))&m32
  w19=(w19b+((w17>>17|w17<<15)^(w17>>19|w17<<13)^(w17>>10)))&m32
  w21=(w21b+((w19>>17|w19<<15)^(w19>>19|w19<<13)^(w19>>10)))&m32
  w22=(w22b+w15)&m32
  w23=(w23b+((w21>>17|w21<<15)^(w21>>19|w21<<13)^(w21>>10)))&m32
  w24=(c24+((w22>>17|w22<<15)^(w22>>19|w22<<13)^(w22>>10))+w17)&m32
  w25=(c25+((w23>>17|w23<<15)^(w23>>19|w23<<13)^(w23>>10)))&m32
  w26=(c26+((w24>>17|w24<<15)^(w24>>19|w24<<13)^(w24>>10))+w19)&m32
  w27=(c27+((w25>>17|w25<<15)^(w25>>19|w25<<13)^(w25>>10)))&m32
  w28=(c28+((w26>>17|w26<<15)^(w26>>19|w26<<13)^(w26>>10))+w21)&m32
  w29=(c29+((w27>>17|w27<<15)^(w27>>19|w27<<13)^(w27>>10))+w22)&m32
  w30=(((w28>>17|w28<<15)^(w28>>19|w28<<13)^(w28>>10))+w23+((w15>>7|w15<<25)^(w15>>18|w15<<14)^(w15>>3))+m14)&m32
  w31=(((w29>>17|w29<<15)^(w29>>19|w29<<13)^(w29>>10))+w24+s0_16+w15)&m32
  w32=(((w30>>17|w30<<15)^(w30>>19|w30<<13)^(w30>>10))+w25+((w17>>7|w17<<25)^(w17>>18|w17<<14)^(w17>>3))+w16)&m32
  w33=(((w31>>17|w31<<15)^(w31>>19|w31<<13)^(w31>>10))+w26+s0_18+w17)&m32
  w34=(((w32>>17|w32<<15)^(w32>>19|w32<<13)^(w32>>10))+w27+((w19>>7|w19<<25)^(w19>>18|w19<<14)^(w19>>3))+w18)&m32
  w35=(((w33>>17|w33<<15)^(w33>>19|w33<<13)^(w33>>10))+w28+s0_20+w19)&m32
  w36=(((w34>>17|w34<<15)^(w34>>19|w34<<13)^(w34>>10))+w29+((w21>>7|w21<<25)^(w21>>18|w21<<14)^(w21>>3))+w20)&m32
  w37=(((w35>>17|w35<<15)^(w35>>19|w35<<13)^(w35>>10))+w30+((w22>>7|w22<<25)^(w22>>18|w22<<14)^(w22>>3))+w21)&m32
  w38=(((w36>>17|w36<<15)^(w36>>19|w36<<13)^(w36>>10))+w31+((w23>>7|w23<<25)^(w23>>18|w23<<14)^(w23>>3))+w22)&m32
  a0,b0,c0,d0,e0,f0,g0,h0=(a15b+w15)&m32,a,b,c,(e15b+w15)&m32,e,f,g
  for t,wt in ((16,w16),(17,w17),(18,w18),(19,w19),(20,w20),(21,w21),(22,w22),(23,w23),(24,w24),(25,w25),(26,w26),(27,w27),(28,w28),(29,w29),(30,w30),(31,w31),(32,w32),(33,w33),(34,w34),(35,w35),(36,w36),(37,w37),(38,w38)):
   t1=(h0+((e0>>6|e0<<26)^(e0>>11|e0<<21)^(e0>>25|e0<<7))+(g0^(e0&(f0^g0)))+kk[t]+wt)&m32
   t2=(((a0>>2|a0<<30)^(a0>>13|a0<<19)^(a0>>22|a0<<10))+(b0^((a0^b0)&(b0^c0))))&m32
   h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+t1)&m32,c0,b0,a0,(t1+t2)&m32
  v0=(iv0+a0)&m32;v1=(iv1+b0)&m32;v2=(iv2+c0)&m32;v3=(iv3+d0)&m32
  v4=(iv4+e0)&m32;v5=(iv5+f0)&m32;v6=(iv6+g0)&m32;v7=(iv7+h0)&m32
  sm0=(((v0>>2|v0<<30)^(v0>>13|v0<<19)^(v0>>22|v0<<10))+(v1^((v0^v1)&(v1^v2))))&m32
  ce0=(v3-sm0)&m32
  c9=(cc9+v7+((v4>>6|v4<<26)^(v4>>11|v4<<21)^(v4>>25|v4<<7))+(v6^(v4&(v5^v6)))+sm0)&m32
  if(((c9>>10)&7)==7)or(((c9>>10)&15)==15):hit+=1;continue
  lo6=(((c9>>19)&0x7ff)+((ce0>>19)&0x7ff))&63
  if lo6==63:hit+=1;continue
  if(((c9>>17)&3)==3)and((((c9>>19)&7)==7)or lo6==62):hit+=1
 rate=hit/ncv;sd=math.sqrt(PROOF_RATE*(1-PROOF_RATE)/ncv);z=(rate-PROOF_RATE)/sd
 ok=int(kat()and((abs(z)<=5.0)if heavy else abs(z)<=6.0))
 return{'kat_ok':kat(),'cvs':ncv,'s1_slow':hit,'rate_e5':round(rate*1e5,1),'proof_rate_e5':round(PROOF_RATE*1e5,1),'z':round(z,3),'complete':ok}
def main():
 rq=json.loads(sys.stdin.read());o=[]
 for t in rq.get('trials',[]):
  ti=int(t.get('trial',t.get('trial_index',0)));o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
