"""Organizer experiment: independently verifies 16 distinct live Standard-IV 2-block"""
import hashlib
import json
import struct
import sys
M32=0xFFFFFFFF
K39=[
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,
]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=[0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0]
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9
E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W14P,G16,G17=0x43768778,0xbca1c321,0x71e9ba98
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_GOOD={0x2000be60,0xe000be60,0xdfff3e60}
LIVE_PAIRS=[
  (0x009117f4,0x2000be60, "eaa1e2979fd1661c88f9b2710c9ef650a91a9b0e07d02f4069c1b11d8a4691227b37cdfd287bd75ca38592a2c9d9e7334e4787c41bf884c333f7c5c7491546f3", "a9605f76ff80d934d95d68d037f66e76062bb506a66ade5eef1e368380ddf64f365d56633fbb49c343c4365196ec76c2e81e9d82aa6e62c3437687784890b65c"),
  (0xc08d15b4,0x2000be60, "bece33fbbd31e74b3fd475a8e57c3d6286448325f1ac30a69c2d803397caf85593c23a6ef26f63b245e7dd44156cd91573685e4c201433438c3c9d4155b53605", "a9611ebe5100afe3df9961a285505e701d82ff1f145ddd5bb568bd31d692ef479c86dba39881ef0cccccd82db6ac76c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008d17b4,0x2000be60, "c0e149334661229b3779087b7e4ba6ef0d23407a2f5ebee10b8ec327bf5ee4f268dfc2610b41e508b2f06fb9cc6ff23c928df1907c3ec8153f4fb1488985b21c", "a9613f3e283de81c4fab23b884e0ec1fe9e56aa85b3d1e7aca4b290e76f0664b96c08e9138abc2934a30272bf6e876c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008d17f4,0x2000be60, "31c4d40251a70bf253faa41dec259d404b5ae9aa2c0215c7e00bfd3e657ef035f401eb68a98ea163b2439647f5dbe0baabb2fa99d56e53a3eb0fc1dbcfd16dfe", "a960bede3e6da6cf760e1a4e04958a0e4f1c48859c54709b9a528647798fb508a64b43e18ffa6fc0d0c6475416ac76c0e81e9d82aa6e62c3437687784890b65c"),
  (0xc08dd7b4,0x2000be60, "a02cb2bb1c19c78c71a103b5819b91eb28cadb467204f09582ef54e638b4d243797299ab3ace2cb3cd73f2f885f92201d9aaf453facd678808e1fa1ba75d8d90", "a9615ede9ee306a1a67106f78ea3ccd5f073c5be9f967d44500c916349666e6d15a6fe3feeb2ae6ecacfff31b6e836c2e81e9d82aa6e62c3437687784890b65c"),
  (0xc08dd7f4,0x2000be60, "bde8480a141cd8d92ebe2ba29e5dd368ced97f40dfe6f96ecef26edb4b3422d443c08156d9cd9736e68d29da24e9e43b6c856be377f23b5ce4525e0526050bbd", "a95eff56c071fb98178e1f8b9cc73e42ac6bd1285a3e98232400ea0897e314fb800820bc2895e2bfd0441b5cb6e836c0e81e9d82aa6e62c3437687784890b65c"),
  (0xc09117b4,0x2000be60, "af4568ef4803e852810bfebbcbcb8f5539480fd9882583e1f6f8c1dd7fe7f1ac086c02a45a3b98e8ce5b39385abd488213f31e43c4a0eb232c5436d0d28bd18b", "a9616036c12f57dffda6e48360ffc9a221205c5e4df6ce74d4dab7ec57989a58a66c5bb00dac2a58c1536b1256ec76c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008dd7f4,0x2000be60, "efecc0d86594e2223293199b2a6a5139dba60a055eac75d05f6d81e4ec18c1bca0b33406eddef3995b0ce68b553d0c14a40a32c60a90edb34de65cf8c3617cb6", "a95ddf16e2a5b723eba11228f6dbd282ea52f648a44d30c28e55e0a4646d006196e3831349a6ea7439231f7596e836c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008c97b4,0xe000be60, "09f73821e0d0e7cb1394cff0d40130d3c2813a6ef05cd640e1bfc45794337e59e6f7acc583fdf9259710b4616f458b0161897cc990e898c704b8fb6e1018d35e", "a960ff86913f94b00701d99af9a5756d841fe02606c11d63e4928d73ec8a2f2d972d7a0ee9d325375029e33196a8b6c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008d15f4,0xe000be60, "7b5788ff74fda4fa1ef3016fd65903aca67001a5b2d65c81af0fbaa85beb5347f69be2e57c20aff477eee1ef42ebaff8ad60d1f7f2838ccc623e1da58e11a072", "a95f7ee678da53a52213d10b0e61ff6eb665cbac771edd832a9b2db2483e3c5534ed3a76aefaaee2c4d34875f6a8b6c0e81e9d82aa6e62c3437687784890b65c"),
  (0xc08c17b4,0xe000be60, "5e9a125f7e9fc8016c649d26945ade3788341e943cb57c779dc6e157de25ca008f675e44f66165f823546fd3a578107c6661d0eef00d8f499b16ee4aefa2ced9", "a960c07636340a89698e4bc1fe04f1729d2a9354b35c50423226a498cfa7d7d11d0a028369f4696ed0ab970c56e8f6c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008c17b4,0xe000be60, "0cffadd285f3c39ffa6045ea43ee9badee7d10570c9f9e2deb13a2786b5ad2b7d87edffd4cb49c3db7258dcf26f81792ecc89018079f830be2865c3c2443bbb8", "a9605fdeb41246096c01872439ebf8748222b5ef7f9c83099c254ef59cc9b20c58f29450eb956d864b4ec22e16e8f6c0e81e9d82aa6e62c3437687784890b65c"),
  (0xc08c97b4,0xe000be60, "8c1281d90cddbb836d020c16dd06d130efbd564e5705d9a48f67f87e02b87426c62957427a76b7406f20cf99d040deed7b231f6375afd3479accd8028b0c5ad8", "a960406e17bbd20bf0395dc5d2e739da08c2d2373349c62a5f2e350729052759a539160a9fa2c63449a03a09d6a8f6e8e81e9d82aa6e62c3437687784890b65c"),
  (0xc08c97f4,0xe000be60, "013f6fd6cd65069763d29c17b93e6b1f90b7d0f52cd5c5ba0ea56dd44dabdc1f694c31d75b0bc27a2b9476fbb079d525ead2aba5faf5081bac2c58b7dff76b3d", "a961002e05602a9ed9062ca131607338e9bbb56c5814617f63cfd73e7585fdc7288b741549fb8a214ad746f7d6a8f6c0e81e9d82aa6e62c3437687784890b65c"),
  (0x008c17f4,0xe000be60, "1002821c102f9b68a2ea8b687cf290a1c4f530774ac0b36dee2d34e796f2f67bba4a90a07747d3e29c2d1064ef8d7642e03ec5898300de5ddb2758c8d3a8d19d", "a95f406e6e7e1d4c3a1e3ff6b9dc2b7c8868ec541a9de01cfa54048ab164899db5497fb56dbe6a3350a99ecff6a8f640e81e9d82aa6e62c3437687784890b65c"),
  (0x008c97f4,0xe000be60, "c62fba9fe2dedef3e2ca903ac8c56b9e2c931b0c7c6b387e501165b68b52b29528e554ab5e2af24c30936ed209b6b8ba2909df831cd1e4310ca53f1a903437f5", "a9619f96472a0dec2515046625e577f52ce42a88b6c3b03142e2cf0a802539131f994ab92cec2aab52d71f7416acf6c0e81e9d82aa6e62c3437687784890b65c"),
]
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z): return (x&y)^((~x&M32)&z)
def maj(x,y,z): return (x&y)^(x&z)^(y&z)
def sha256_r39_trace(cv,m):
  w=list(m)
  for i in range(16,39):
    w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
  A={-1-i: cv[i] for i in range(4)}
  E={-1-i: cv[4+i] for i in range(4)}
  for r in range(39):
    t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K39[r]+w[r])&M32
    t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32
    E[r]=(A[r-4]+t1)&M32
    A[r]=(t1+t2)&M32
  st=[A[38],A[37],A[36],A[35],E[38],E[37],E[36],E[35]]
  out=[(x+y)&M32 for x,y in zip(st,cv)]
  return w,A,E,out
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
def verify_live_pair(exp_fib,exp_t11,b0_hex,mx_hex):
  b0 = list(struct.unpack(">16I", bytes.fromhex(b0_hex)))
  _,_,_,cv=sha256_r39_trace(IV,b0)
  mx = list(struct.unpack(">16I", bytes.fromhex(mx_hex)))
  my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
  wx,Ax,Ex,_=sha256_r39_trace(cv,mx)
  wy,Ay,Ey,_=sha256_r39_trace(cv,my)
  u=mx[1]
  B=s0(u)
  ok=(
    mx != my
    and B == projB_21a_8b(B)
    and ((B-u)&0x3f) == 0
    and wx[16] == G16 and wx[17] == G17
    and ((wy[16]-wx[16])&M32) == 0xf7801000
    and ((wy[17]-wx[17])&M32) == 0xc0000000
    and all(wx[r] == wy[r] for r in range(18,24))
    and (Ax[4],Ax[5],Ax[6],Ax[7]) == (A4,A5,A6,A7)
    and (Ex[8],Ex[9],Ex[10],Ex[11]) == (E8,E9,E10,E11)
    and Ey[18] == Ex[18] and ((Ay[18]-Ax[18])&M32) == 0xc0000000
    and ((s0((wx[8]+DELTA[8])&M32)-s0(wx[8]))&M32) == T8
    and ((s0((wx[9]+DELTA[9])&M32)-s0(wx[9]))&M32) == T9
    and ((s0((wx[10]+DELTA[10])&M32)-s0(wx[10]))&M32) == T10
    and ((s0((wx[11]+DELTA[11])&M32)-s0(wx[11]))&M32) == exp_t11
    and exp_t11 in T11_GOOD
    and ((maj(A4,Ax[3],Ax[2])-ch(E8,Ex[7],Ex[6]))&M32) == exp_fib
  )
  ma=b0_hex+mx_hex
  mb = b0_hex + struct.pack(">16I", *my).hex()
  return int(ok),ma,mb
def main():
  req=json.loads(sys.stdin.read())
  out_trials=[]
  for item in req["trials"]:
    tid = item["trial"]
    if tid < len(LIVE_PAIRS):
      exp_fib,exp_t11,b0_hex,mx_hex=LIVE_PAIRS[tid]
      ok,ma,mb=verify_live_pair(exp_fib,exp_t11,b0_hex,mx_hex)
      out_trials.append({
        "trial": tid,
        "message_a_hex": ma,
        "message_b_hex": mb,
        "observations": {
          "live_pair_valid": ok,
          "t11_class_high": int(exp_t11 == 0xe000be60),
          "msg_len_bytes": 128,
        },
      })
    else:
      seed_bytes = bytes.fromhex(item["seed"])
      raw = hashlib.shake_256(seed_bytes + b"r39-v2-live").digest(192)
      words = struct.unpack(">48I", raw)
      b0=list(words[:16])
      _,_,_,cv=sha256_r39_trace(IV,b0)
      C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
      C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
      C9_star=(G16-s1(W14P)-C_w0)&M32
      decouple_err=0
      f9_hits=0
      for k in range(16):
        A=projA_21a_8b(words[16+2 * k])
        B=projB_21a_8b(words[16+2 * k+1])
        a0=(C9_star-A)&M32
        u=s0_inv(B)
        w9=(A-B)&M32
        if ((s1(W14P)+w9+s0(u)+a0+C_w0)&M32) != G16:
          decouple_err += 1
        if ((s0((w9+DELTA[9])&M32)-s0(w9))&M32) == T9:
          f9_hits += 1
      out_trials.append({
        "trial": tid,
        "message_a_hex": None,
        "message_b_hex": None,
        "observations": {
          "fresh_cv_decouple_errors": decouple_err,
          "fresh_cv_f9_hits_of_16": f9_hits,
        },
      })
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
if __name__ == "__main__":
  main()
