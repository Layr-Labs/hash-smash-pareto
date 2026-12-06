"""Organizer experiment: 100% schedule-consistent pure-Python reference of the"""
import hashlib
import json
import math
import random
import struct
import sys
M32=0xFFFFFFFF
K39=(
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,
)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
CV_351=[0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e]
MP_351=[
  0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,
  0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,
]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,T8,T9=0xbca1c321,0x087ff000,0x03010000
LIVE_8=(
  ("eaa1e2979fd1661c88f9b2710c9ef650a91a9b0e07d02f4069c1b11d8a4691227b37cdfd287bd75ca38592a2c9d9e7334e4787c41bf884c333f7c5c7491546f3", "a9605f76ff80d934d95d68d037f66e76062bb506a66ade5eef1e368380ddf64f365d56633fbb49c343c4365196ec76c2e81e9d82aa6e62c3437687784890b65c"),
  ("bece33fbbd31e74b3fd475a8e57c3d6286448325f1ac30a69c2d803397caf85593c23a6ef26f63b245e7dd44156cd91573685e4c201433438c3c9d4155b53605", "a9611ebe5100afe3df9961a285505e701d82ff1f145ddd5bb568bd31d692ef479c86dba39881ef0cccccd82db6ac76c0e81e9d82aa6e62c3437687784890b65c"),
  ("c0e149334661229b3779087b7e4ba6ef0d23407a2f5ebee10b8ec327bf5ee4f268dfc2610b41e508b2f06fb9cc6ff23c928df1907c3ec8153f4fb1488985b21c", "a9613f3e283de81c4fab23b884e0ec1fe9e56aa85b3d1e7aca4b290e76f0664b96c08e9138abc2934a30272bf6e876c0e81e9d82aa6e62c3437687784890b65c"),
  ("31c4d40251a70bf253faa41dec259d404b5ae9aa2c0215c7e00bfd3e657ef035f401eb68a98ea163b2439647f5dbe0baabb2fa99d56e53a3eb0fc1dbcfd16dfe", "a960bede3e6da6cf760e1a4e04958a0e4f1c48859c54709b9a528647798fb508a64b43e18ffa6fc0d0c6475416ac76c0e81e9d82aa6e62c3437687784890b65c"),
  ("a02cb2bb1c19c78c71a103b5819b91eb28cadb467204f09582ef54e638b4d243797299ab3ace2cb3cd73f2f885f92201d9aaf453facd678808e1fa1ba75d8d90", "a9615ede9ee306a1a67106f78ea3ccd5f073c5be9f967d44500c916349666e6d15a6fe3feeb2ae6ecacfff31b6e836c2e81e9d82aa6e62c3437687784890b65c"),
  ("bde8480a141cd8d92ebe2ba29e5dd368ced97f40dfe6f96ecef26edb4b3422d443c08156d9cd9736e68d29da24e9e43b6c856be377f23b5ce4525e0526050bbd", "a95eff56c071fb98178e1f8b9cc73e42ac6bd1285a3e98232400ea0897e314fb800820bc2895e2bfd0441b5cb6e836c0e81e9d82aa6e62c3437687784890b65c"),
  ("af4568ef4803e852810bfebbcbcb8f5539480fd9882583e1f6f8c1dd7fe7f1ac086c02a45a3b98e8ce5b39385abd488213f31e43c4a0eb232c5436d0d28bd18b", "a9616036c12f57dffda6e48360ffc9a221205c5e4df6ce74d4dab7ec57989a58a66c5bb00dac2a58c1536b1256ec76c0e81e9d82aa6e62c3437687784890b65c"),
  ("efecc0d86594e2223293199b2a6a5139dba60a055eac75d05f6d81e4ec18c1bca0b33406eddef3995b0ce68b553d0c14a40a32c60a90edb34de65cf8c3617cb6", "a95ddf16e2a5b723eba11228f6dbd282ea52f648a44d30c28e55e0a4646d006196e3831349a6ea7439231f7596e836c0e81e9d82aa6e62c3437687784890b65c"),
)
REL18=(
  (0,17,16,0,18,16,0),(0,17,24,0,18,24,0),
  (0,17,26,0,18,26,0),(0,17,30,0,18,30,0),
  (0,18,10,0,17,21,0),(0,18,7, 0,18,19,1),
  (0,18,9, 0,18,18,1),(1,17,5, 1,18,5, 0),
  (1,17,19,1,18,19,0),
)
C0_SPEC=(
  "C0_strict", "=u==============================", "0=======0=====100==000=0=======0",
  "============u=============n=====", "======uu=======u================",
  "=u==============================", "=0==============================", 1,
)
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z): return (x&y)^((~x&M32)&z)
def maj(x,y,z): return (x&y)^(x&z)^(y&z)
def build_s0_inv():
  cols=[s0(1<<j) for j in range(32)]
  aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
  for col in range(32):
    p=next(r for r in range(col,32) if (aug[r]>>col)&1)
    aug[col],aug[p]=aug[p],aug[col]
    for r in range(32):
      if r != col and ((aug[r]>>col)&1):
        aug[r] ^= aug[col]
  return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
  x=0
  for j in range(32):
    if (y>>j)&1:
      x ^= INV_COLS[j]
  return x
def projA_21a_8b(a):
  return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
  base=b&0xf77be9f9
  return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def parse_cell(p):
  fm=fv=xv=0
  for i,c in enumerate(p):
    bit=1<<(31-i)
    if c in "01un": fm |= bit
    if c in "1u": fv |= bit
    if c in "un": xv |= bit
  return (fm,fv,xv,fm.bit_count())
def make_carrier(spec):
  eq = parse_cell("=" * 32)
  ca={r: eq for r in range(18,24)}
  ce={r: eq for r in range(18,24)}
  ca[18]=parse_cell(spec[1])
  ce[18]=parse_cell(spec[2])
  ce[19]=parse_cell(spec[3])
  ce[20]=parse_cell(spec[4])
  ce[22]=parse_cell(spec[5])
  ce[23]=parse_cell(spec[6])
  return (ca,ce,spec[7])
def add_realize(cell,d):
  fm,fv,xv,_=cell
  car=1
  for b in range(32):
    nxt=0
    db,fmb,fvb,xvb=(d>>b)&1,(fm>>b)&1,(fv>>b)&1,(xv>>b)&1
    if (car&1) and db == xvb:
      nxt |= (1<<(fvb&db)) if fmb else (1|(1<<db))
    if (car&2) and (db^1) == xvb:
      nxt |= (1<<(fvb|db)) if fmb else ((1<<db)|2)
    car=nxt
    if not car:
      return False
  return True
def compress39(cv,m):
  w=list(m)
  for i in range(16,39):
    w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
  a,b,c,d,e,f,g,h=cv
  for r in range(39):
    t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M32
    t2=(S0(a)+maj(a,b,c))&M32
    h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
  return [(x+y)&M32 for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def trace_pair(cv,mx):
  my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
  def tr(m):
    w=list(m)+[0] * 8
    for i in range(16,24):
      w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
    a,e=[0] * 28,[0] * 28
    for i in range(4):
      a[3-i],e[3-i]=cv[i],cv[4+i]
    for r in range(24):
      t1=(a[r]+e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K39[r]+w[r])&M32
      e[r+4]=t1
      a[r+4]=(t1-a[r]+S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32
    return (a,e,w)
  return (tr(mx),tr(my))
def sched_diff(tx,ty,row):
  wx,wy=tx[2],ty[2]
  return (s1(wy[row-2])-s1(wx[row-2])+wy[row-7]-wx[row-7]
      + s0(wy[row-15])-s0(wx[row-15])+DELTA[row-16])&M32
def rterms(tx,ty,row):
  ax,ex,_=tx
  ay,ey,_=ty
  r=row+4
  rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M32
  ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M32
  cx=(-ax[r-4]+S0(ax[r-1])+maj(ax[r-1],ax[r-2],ax[r-3]))&M32
  cy=(-ay[r-4]+S0(ay[r-1])+maj(ay[r-1],ay[r-2],ay[r-3]))&M32
  dw=sched_diff(tx,ty,row)
  de=(ry-rx+dw)&M32
  da=(de+cy-cx)&M32
  return (cx,(rx+K39[row])&M32,de,da,dw,cy)
def rel18_ok(ax,ex):
  for k1,r1,b1,k2,r2,b2,exp in REL18:
    v1=ax[r1+4] if k1 == 0 else ex[r1+4]
    v2=ax[r2+4] if k2 == 0 else ex[r2+4]
    if (((v1>>b1)^(v2>>b2))&1) != exp:
      return False
  return True
def verify_full_39_collision(tx,mx,my):
  ax,ex,_=tx
  a=[0] * 16
  e=[0] * 16
  for r in range(4,8):
    a[r+4]=ax[r+4]
  for r in range(6,10):
    e[r+4]=ex[r+4]
  e[9]=(ex[13]-ax[9]-S1(ex[12])-ch(ex[12],ex[11],ex[10])-K39[9]-mx[9])&M32
  e[8]=(ex[12]-ax[8]-S1(ex[11])-ch(ex[11],ex[10],e[9])-K39[8]-mx[8])&M32
  for r in range(7,-1,-1):
    t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32
    t1=(a[r+4]-t2)&M32
    a[r]=(e[r+4]-t1)&M32
    e[r]=(t1-S1(e[r+3])-ch(e[r+3],e[r+2],e[r+1])-K39[r]-mx[r])&M32
  cv_cand=[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]]
  return compress39(cv_cand,mx) == compress39(cv_cand,my)
def run_smc_exact_sched(carrier,base_pair,live_w9,p0b_only,seed_bytes,n_part=16,stage_draws=(384,5120,4096,128,256),fwd_n=64):
  ca,ce,use_rel18=carrier
  rng=random.Random(seed_bytes)
  grb=rng.getrandbits
  part=[base_pair] * n_part
  log_c=0.0
  stages_ok=0
  min_pool=999999
  for idx,row in enumerate(range(18,23)):
    draws=stage_draws[idx]
    afm,afv,axv,_=ca[row]
    efm,efv,exv,efb=ce[row]
    inv_efm=(~efm)&M32
    nxt_ca,nxt_ce=ca[row+1],ce[row+1]
    pool=[]
    r=row+4
    for p in part:
      tx,ty=p
      cx,rxk,de,da,dw,cy=rterms(tx,ty,row)
      if dw != 0:
        continue
      for _ in range(draws):
        xe=(grb(32)&inv_efm)|efv
        ye=(xe+de)&M32
        if (xe^ye) != exv:
          continue
        xa=(xe+cx)&M32
        if (xa&afm) != afv:
          continue
        ya=(xa+da)&M32
        if (xa^ya) != axv:
          continue
        ax2,ex2,wx2=tx[0][:],tx[1][:],tx[2][:]
        ay2,ey2,wy2=ty[0][:],ty[1][:],ty[2][:]
        ex2[r],ax2[r]=xe,xa
        wx2[row]=(xe-rxk)&M32
        ey2[r],ay2[r],wy2[row]=ye,(ye+cy)&M32,wx2[row]
        if row == 18 and use_rel18 and not rel18_ok(ax2,ex2):
          continue
        cand_x,cand_y=(ax2,ex2,wx2),(ay2,ey2,wy2)
        _,_,nde,nda,ndw,_=rterms(cand_x,cand_y,row+1)
        if ndw != 0 or not add_realize(nxt_ca,nda) or not add_realize(nxt_ce,nde):
          continue
        if row < 22 and sched_diff(cand_x,cand_y,row+2) != 0:
          continue
        pool.append((cand_x,cand_y))
    cnt=len(pool)
    if cnt == 0:
      return (stages_ok,0,-999.0,0,0,0)
    stages_ok += 1
    if cnt < min_pool:
      min_pool=cnt
    log_c += math.log2(cnt / (n_part * draws))-efb
    part=[pool[grb(32) % cnt] for _ in range(n_part)]
  sched_exact_ok=1
  fixed_part=[]
  for tx,ty in part:
    wx,wy=tx[2][:],ty[2][:]
    wx[3]=s0_inv((wx[18]-s1(wx[16])-wx[11]-wx[2])&M32)
    wx[4]=s0_inv((wx[19]-s1(wx[17])-wx[12]-wx[3])&M32)
    wx[5]=s0_inv((wx[20]-s1(wx[18])-wx[13]-wx[4])&M32)
    wx[6]=s0_inv((wx[21]-s1(wx[19])-wx[14]-wx[5])&M32)
    wx[7]=s0_inv((wx[22]-s1(wx[20])-wx[15]-wx[6])&M32)
    for k in range(3,8):
      wy[k]=wx[k]
    chk_x,chk_y=wx[:16],wy[:16]
    for r in range(16,23):
      chk_x.append((s1(chk_x[r-2])+chk_x[r-7]+s0(chk_x[r-15])+chk_x[r-16])&M32)
      chk_y.append((s1(chk_y[r-2])+chk_y[r-7]+s0(chk_y[r-15])+chk_y[r-16])&M32)
      if chk_x[r] != wx[r] or chk_y[r] != wy[r]:
        sched_exact_ok=0
    fixed_part.append(((tx[0],tx[1],wx),(ty[0],ty[1],wy)))
  afm23,afv23,axv23,_=ca[23]
  efm23,efv23,exv23,_=ce[23]
  modes=(3,) if p0b_only else (1,2,0)
  r23_pass=hits=verif_fail=0
  for mode in modes:
    for _ in range(fwd_n):
      tx,ty=fixed_part[grb(32) % n_part]
      mx=tx[2][:16]
      while True:
        w8=grb(32)
        if ((s0((w8+DELTA[8])&M32)-s0(w8))&M32) == T8:
          mx[8]=w8
          break
      if mode != 3:
        if mode == 1:
          mx[9]=live_w9
        elif mode == 2:
          while True:
            B=projB_21a_8b(grb(32))
            if ((B-s0_inv(B))&0x3f) == 0:
              mx[9]=(projA_21a_8b(grb(32))-B)&M32
              break
        else:
          while True:
            w9=grb(32)
            if ((s0((w9+DELTA[9])&M32)-s0(w9))&M32) == T9:
              mx[9]=w9
              break
        mx[0]=(G16-s1(mx[14])-mx[9]-s0(mx[1]))&M32
      my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
      wx,wy=mx[:],my[:]
      for r in range(16,39):
        wx.append((s1(wx[r-2])+wx[r-7]+s0(wx[r-15])+wx[r-16])&M32)
        wy.append((s1(wy[r-2])+wy[r-7]+s0(wy[r-15])+wy[r-16])&M32)
      ax,ex,_=tx
      ay,ey,_=ty
      a0,b0,c0,d0,e0,f0,g0,h0=ax[26],ax[25],ax[24],ax[23],ex[26],ex[25],ex[24],ex[23]
      a1,b1,c1,d1,e1,f1,g1,h1=ay[26],ay[25],ay[24],ay[23],ey[26],ey[25],ey[24],ey[23]
      t1x=(h0+S1(e0)+ch(e0,f0,g0)+K39[23]+wx[23])&M32
      t2x=(S0(a0)+maj(a0,b0,c0))&M32
      h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+t1x)&M32,c0,b0,a0,(t1x+t2x)&M32
      t1y=(h1+S1(e1)+ch(e1,f1,g1)+K39[23]+wy[23])&M32
      t2y=(S0(a1)+maj(a1,b1,c1))&M32
      h1,g1,f1,e1,d1,c1,b1,a1=g1,f1,e1,(d1+t1y)&M32,c1,b1,a1,(t1y+t2y)&M32
      if wx[23] != wy[23] or (a0&afm23) != afv23 or (a0^a1) != axv23 or (e0&efm23) != efv23 or (e0^e1) != exv23:
        continue
      r23_pass += 1
      for r in range(24,39):
        t1x=(h0+S1(e0)+ch(e0,f0,g0)+K39[r]+wx[r])&M32
        t2x=(S0(a0)+maj(a0,b0,c0))&M32
        h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+t1x)&M32,c0,b0,a0,(t1x+t2x)&M32
        t1y=(h1+S1(e1)+ch(e1,f1,g1)+K39[r]+wy[r])&M32
        t2y=(S0(a1)+maj(a1,b1,c1))&M32
        h1,g1,f1,e1,d1,c1,b1,a1=g1,f1,e1,(d1+t1y)&M32,c1,b1,a1,(t1y+t2y)&M32
      if a0 == a1 and b0 == b1 and c0 == c1 and d0 == d1 and e0 == e1 and f0 == f1 and g0 == g1 and h0 == h1:
        if verify_full_39_collision(tx,mx,my):
          hits += 1
        else:
          verif_fail += 1
  return (stages_ok,sched_exact_ok,round(log_c,3),min_pool,r23_pass,verif_fail)
def main():
  req=json.loads(sys.stdin.read())
  c0=make_carrier(C0_SPEC)
  bases=[]
  for b0_hex,mx_hex in LIVE_8:
    cv = compress39(IV, list(struct.unpack(">16I", bytes.fromhex(b0_hex))))
    mx = list(struct.unpack(">16I", bytes.fromhex(mx_hex)))
    bp=trace_pair(cv,mx)
    tx,ty=bp
    dw_ok=int(all(tx[2][r] == ty[2][r] for r in range(18,24)))
    f9_ok=int(((s0((mx[9]+DELTA[9])&M32)-s0(mx[9]))&M32) == T9)
    bases.append((bp,mx[9],dw_ok,f9_ok,rterms(tx,ty,18)))
  bp351=trace_pair(CV_351,MP_351)
  out_trials=[]
  for item in req["trials"]:
    tid = item["trial"]
    bp,live_w9,dw_ok,f9_ok,rt18=bases[tid % len(bases)]
    seed_bytes = bytes.fromhex(item["seed"])
    if tid < 3:
      p0b_only=(tid == 2)
      use_bp=bp351 if p0b_only else bp
      use_w9=MP_351[9] if p0b_only else live_w9
      st_ok,sc_ok,log_c,mpool,r23p,vfail=run_smc_exact_sched(
        c0, use_bp, use_w9, p0b_only, seed_bytes + b"smc5ex",
        n_part=16,stage_draws=(384,5120,4096,128,256),fwd_n=64,
      )
      obs={
        "dw18_23_zero": dw_ok,
        "smc5_stages_ok": st_ok,
        "sched_exact_ok": sc_ok,
        "smc5_log2_p18_22_x100": int(round(log_c * 100)),
        "smc5_min_pool": mpool,
        "row23_exact_pass": r23p,
        "verif_fail": vfail,
      }
    else:
      cx,_,de,da,_,_=rt18
      words = struct.unpack(">64I", hashlib.shake_256(seed_bytes + b"r39-smc").digest(256))
      c0_cell=c0_rel=un_cell=0
      for xe in words:
        if ((xe+de)&M32) != xe:
          continue
        xa=(xe+cx)&M32
        dx=xa^((xa+da)&M32)
        if dx == 0x40000000 and ((xa>>30)&1) == 1:
          c0_cell += 1
          ax_tmp,ex_tmp=bp[0][0][:],bp[0][1][:]
          ax_tmp[22],ex_tmp[22]=xa,xe
          if rel18_ok(ax_tmp,ex_tmp):
            c0_rel += 1
        elif dx == 0xc0000000 and ((xa>>30)&3) == 2:
          un_cell += 1
      obs={
        "dw18_23_zero": dw_ok,
        "f9_live_ok": f9_ok,
        "row18_c0_cell_of_64": c0_cell,
        "row18_c0_rel18_of_64": c0_rel,
        "row18_un_cell_of_64": un_cell,
      }
    out_trials.append({
      "trial": tid,
      "message_a_hex": None,
      "message_b_hex": None,
      "observations": obs,
    })
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
if __name__ == "__main__":
  main()
