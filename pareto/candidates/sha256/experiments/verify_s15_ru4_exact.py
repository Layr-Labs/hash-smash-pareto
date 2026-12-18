"""Double-Claw v6.2: Verify 4-plane D_{B8,b5}, Gray-code twins, v6.2 branchless & L9 (p,q), L3 LFSR11 counters, S3 surv8<=3 & H2."""
import hashlib,json,sys

M,DW9,F9_TGT=0xFFFFFFFF,0xEF002000,0x06020000
PLANES=(0x00000000,0x80000000,0x40000000,0xC0000000)
WIRE_POS=(4,5,6,7,8,9,14,15,16,17,18)
TWINS_190324=(0x361D9209,0x361DB209,0x361E1209,0x361E3209)

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def f9_ok_b31(w): return ((s0((w+DW9)&M)-s0(w))&M)==F9_TGT

def pat_wire_b31_p(idx11,pl):
 w=0xFFF81C0F
 for k,b in enumerate(WIRE_POS):
  if (idx11>>k)&1: w|=1<<b
 return w^PLANES[pl]

def projB_b31(b8,par):
 u0,u1,u2,u3,u4=(b8>>0)&1,(b8>>1)&1,(b8>>2)&1,(b8>>3)&1,(b8>>4)&1
 b5,b6,b7=(b8>>5)&1,(b8>>6)&1,(b8>>7)&1
 return u0|(u1<<1)|(u2<<2)|(u3<<3)|(u4<<4)|(u0<<11)|((u3^1)<<20)|(b5<<21)|(b6<<22)|(b7<<23)|((u2^par)<<30)

def lfsr11_next(s): return ((s<<1)&0x7FE)|(((s>>10)^(s>>8))&1)

def trial0_4plane_twins_and_v62():
 p0=p1=p2=p3=0
 for idx11 in range(2048):
  b8=idx11&0xFF; b0,b1=projB_b31(b8,0),projB_b31(b8,1)
  p0+=int(f9_ok_b31((pat_wire_b31_p(idx11,0)-b0)&M))
  p1+=int(f9_ok_b31((pat_wire_b31_p(idx11,1)-b0)&M))
  p2+=int(f9_ok_b31((pat_wire_b31_p(idx11,2)-b1)&M))
  p3+=int(f9_ok_b31((pat_wire_b31_p(idx11,3)-b1)&M))
 t0,t1,t2,t3=TWINS_190324
 twins_ok=(
  all((t&0x7FF)==0x209 and (t&0x1F)==9 for t in TWINS_190324)
  and ((t1-t0)&M)==0x2000 and ((t2-t0)&M)==0x8000 and ((t3-t0)&M)==0xA000
  and ((t1>>5)-(t0>>5))==(1<<8) and ((t2>>5)-(t0>>5))==(1<<10) and ((t3>>5)-(t0>>5))==(1<<10)+(1<<8)
 )
 # Exhaustive check of v6.2 branchless identities incl. L9 10-op S2P_BLK (p,q)
 bl_ok=True
 for m in range(16):
  a,c,mb,mn=(m>>0)&1,(m>>1)&1,(m>>2)&1,(m>>3)&1
  if (a^(c^mb),((a^mb)&(c^mb))^(mb^mn))!=(a^c^mb,((a&c)|(a&mb)|(c&mb))^mn): bl_ok=False
  g=a&c; xv=a^c; q=g|(mb&xv)
  if (xv^mb)+2*(q^mn)+4*(q&mn)!=a+c+mb+2*mn: bl_ok=False
  # L9 S2P_BLK 10-op (p,q) identity over all 16 combinations of (d11,cds,ncu,sm11)
  d11,cds,ncu,sm11=a,c,mb,mn
  gd,td=d11&cds,d11^cds
  maj=gd|(td&ncu); or3=(d11|cds)|ncu; and3=gd&ncu
  p_old,q_old=maj|(sm11&or3),and3|(sm11&maj)
  s3=td^ncu; c1=gd|(td&ncu)
  if (c1|(s3&sm11),c1&(s3|sm11))!=(p_old,q_old): bl_ok=False
 for m in range(8):
  p,dl,r0=(m>>0)&1,(m>>1)&1,(m>>2)&1
  if ((p&dl)^(r0^dl))!=((p if r0 else (p^1)) if dl else r0): bl_ok=False
  if (p^(dl|r0))!=((p^1) if dl else (p^r0)): bl_ok=False
 # L3: Exact period-2047 primitive trinomial LFSR11 (x^11 + x^9 + 1) + DEC_CAP_LFSR11 test!
 seq=[]; st=1
 for _ in range(2047): seq.append(st); st=lfsr11_next(st)
 lfsr_ok=(st==1 and len(set(seq))==2047)
 for test_cap in (1,2046,2047,2048,4095,8028):
  r=(test_cap+1)%2047
  ls,hi=(seq[0],(test_cap+1)//2047-1) if r==0 else (seq[2047-r],(test_cap+1)//2047)
  ticks=0; aborted=False
  for _ in range(test_cap+2):
   ls=lfsr11_next(ls)
   if ls==1:
    if hi==0: aborted=True; break
    hi-=1
   ticks+=1
  if not (aborted and ticks==test_cap): lfsr_ok=False
 # Exhaustive 512-input proof: Stage-3 popcount(surv8) <= 3 on 190324
 def _maj(x,y,z): return (x&y)^(x&z)^(y&z)
 def _ch(x,y,z): return (x&y)^((~x&M)&z)
 _A4,_A5,_A6,_A7=0x97141FE2,0x1FEA9E05,0xD736B916,0xF0B4F3E8
 _E8,_E9,_E10,_E11=0x93B081F8,0xB2D3F140,0x78C59F89,0xD1BDDB6A
 _e7b=(_A7-S0(_A6)-_maj(_A6,_A5,_A4))&0xFF
 _ce6=(_A6-S0(_A5))&0xFF
 _cw11=(_E11-_A7-S1(_E10)-_ch(_E10,_E9,_E8)-0x550C7DC3)&0xFF
 _ca3=(_cw11-_e7b)&0xFF
 _ckp=(_E10-_A6-S1(_E9)-0x243185BE)&0xFF
 max_s8=0
 for a2_8 in range(256):
  for b4 in (0,1):
   wd4=b4^1; bkt={}
   for w02 in range(8):
    w11_8=(wd4<<4)|w02; a3_8=(_ca3-w11_8)&0xFF; e7_8=(a3_8+_e7b)&0xFF
    c6_8=(_ce6-_maj(_A5&0xFF,_A4&0xFF,a3_8))&0xFF
    kp_8=(_ckp-c6_8-_ch(_E9&0xFF,_E8&0xFF,e7_8))&0xFF
    if ((kp_8>>3)&1)!=0 or ((kp_8>>4)&1)!=b4: continue
    e6_8=(c6_8+a2_8)&0xFF
    fb_8=(_maj(_A4&0xFF,a3_8,a2_8)-_ch(_E8&0xFF,e7_8,e6_8))&0xFF
    k=(kp_8,fb_8); bkt[k]=bkt.get(k,0)+1
    if bkt[k]>max_s8: max_s8=bkt[k]
 s3_ok=(max_s8==3)
 return {
  "plane0_2048_ok":p0,"plane1_2048_ok":p1,"plane2_2048_ok":p2,"plane3_2048_ok":p3,
  "twins_pow2_ok":int(twins_ok),"branchless_id_ok":int(bl_ok),"lfsr11_cap_ok":int(lfsr_ok),
  "s3_surv8_le3_ok":int(s3_ok),
  "all_trial0_ok":int(p0==2048 and p1==2048 and p2==2048 and p3==2048 and twins_ok and bl_ok and lfsr_ok and s3_ok),
 }

def trial_4plane_twin_live(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(24)
 x,xv=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big")
 f0_30=int.from_bytes(raw[8:12],"big")&0x3FFFFFFF
 idx11=int.from_bytes(raw[12:14],"big")&0x7FF; b8=raw[14]; u_val=int.from_bytes(raw[16:20],"big")
 base_s0,base_s1=(x+S0(x))&31,(x+S1(x))&31
 lo5_ok=all((((x^pm)+S0(x^pm))&31)==base_s0 and (((x^pm)+S1(x^pm))&31)==base_s1 for pm in PLANES)
 bp0,bp1=projB_b31(b8,0),projB_b31(b8,1)
 f9_4p_ok=all(f9_ok_b31((pat_wire_b31_p(idx11,pl)-(bp0 if pl<2 else bp1))&M) for pl in range(4))
 y25_ref=(((xv-f0_30)&M)>>5)&0x1FFFFFF
 y25_ok=all(((((xv-(f0_30^pm))&M)>>5)&0x1FFFFFF)==y25_ref for pm in PLANES)
 y0=(((xv-TWINS_190324[0])&M)>>5)&0x1FFFFFF
 y1=(y0-(1<<8))&0x1FFFFFF; y3=(y1-(1<<10))&0x1FFFFFF; y2=(y3+(1<<8))&0x1FFFFFF
 gray_ok=(y1==((((xv-TWINS_190324[1])&M)>>5)&0x1FFFFFF) and y3==((((xv-TWINS_190324[3])&M)>>5)&0x1FFFFFF) and y2==((((xv-TWINS_190324[2])&M)>>5)&0x1FFFFFF))
 su=(s0(u_val)-u_val)&M; claw_ok=True
 for top2 in range(4):
  fib_true=f0_30|(top2<<30); x32=(((fib_true+su)&M)-f0_30)&M; df32=(su-x32)&M
  if (df32&0x3FFFFFFF)!=0 or ((f0_30-df32)&M)!=fib_true: claw_ok=False
 sraw=hashlib.shake_256(b"h2pair:"+bytes.fromhex(seed_hex)).digest(4096); pos=0
 def nxt32():
  nonlocal pos
  v=int.from_bytes(sraw[pos:pos+4],"big"); pos=(pos+4)&4095; return v
 def ch32(a,b,c): return ((a&b)^((~a&M)&c))&M
 h2_ok=True; s24=u24=s25=u25=0
 for q in range(8):
  pl=q&3; i11=nxt32()&0x7FF; bq=nxt32()&0xFF
  w9s=(pat_wire_b31_p(i11,pl)-projB_b31(bq,0 if pl<2 else 1))&M
  w9u=nxt32()
  for _ in range(512):
   if f9_ok_b31(w9u): break
   w9u=(w9u+0x9E3779B9)&M
  if not f9_ok_b31(w9u): w9u=w9s
  w8,w10,w11=nxt32(),nxt32(),nxt32(); sw10=s0(w10)
  w10^=(((sw10>>28)&1)<<3)|(((sw10>>24)&1)<<10)|((((sw10>>13)^1)&1)<<20)
  _=nxt32(),nxt32(),nxt32(),nxt32()
  w17,w18,w22,w23=nxt32(),nxt32(),nxt32(),nxt32()
  e20,e21,e22,e23,a20,a21,_,_=nxt32(),nxt32(),nxt32(),nxt32(),nxt32(),nxt32(),nxt32(),nxt32()
  for tag,w9v in ((0,w9s),(1,w9u)):
   w24l=(s1(w22)+w17+s0(w9v)+w8)&M
   w24r=(s1(w22)+((w17+0x80000000)&M)+s0((w9v+0xEF002000)&M)+((w8+0x80000000)&M))&M
   w25l=(s1(w23)+w18+s0(w10)+w9v)&M
   w25r=(s1(w23)+w18+s0((w10+0x80000000)&M)+((w9v+0xEF002000)&M))&M
   if ((w24r-w24l)&M)!=0x06020000 or ((w25r-w25l)&M)!=0: h2_ok=False
   e24l=(a20+(e20+S1(e23)+ch32(e23,e22,e21)+0x983E5152+w24l))&M
   e24r=(a20+(e20+S1(e23)+ch32(e23,e22,e21)+0x983E5152+w24r))&M
   if (e24l^e24r)==0x06020000:
    if tag==0: s24+=1
    else: u24+=1
   de25=((a21+e21+S1(e24r)+ch32(e24r,e23,e22)+0xA831C66D+w25r)-(a21+e21+S1(e24l)+ch32(e24l,e23,e22)+0xA831C66D+w25l))&M
   exp25=((S1(e24r)-S1(e24l))+(ch32(e24r,e23,e22)-ch32(e24l,e23,e22)))&M
   if de25==exp25:
    if tag==0: s25+=1
    else: u25+=1
 return {"lo5_4plane_ok":int(lo5_ok),"f9_4plane_ok":int(f9_4p_ok),"twin_y25_ok":int(y25_ok),"gray_twin_ok":int(gray_ok),"claw_4class_ok":int(claw_ok),"h2_w24_w25_inv_ok":int(h2_ok),"h2_struct_r24_zc":s24,"h2_unif_r24_zc":u24,"h2_struct_r25_ok":s25,"h2_unif_r25_ok":u25}

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_4plane_twins_and_v62() if int(it["trial"])==0 else trial_4plane_twin_live(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
