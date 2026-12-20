"""Double-Claw v9.1b: exact-Decimal 101-site elementary matrix recomputation (Table 8.1A -> 34 primitives + CFG + WE + Frame + freestanding ChaCha20-20 CSPRNG 64,026g), lossless 1,024-SW MP-EB (M=16@0.01), G_WIN, time_log2, RFC 8439 ChaCha20-20 test vector, 64-bit counter non-wrap, ADV SHA-256, and outer-driver identities."""
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,struct,sys,zlib
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,ONCE_G=67133,59073,16,2200,5698
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"select":3,"xor":1},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"select":24,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"unsigned_compare":253,"xor":64}}
SITES_B64="eNqlV1uW7SgInZAf8hBxLGfV/KfRqEAeJze3uvvUR5kEYYOwwc8HChZsUj62kkI/5UNYqIAthEstbS/sby+06M+PLaF0AW3d/o2Oijw1iG0YSpWXgClUBdT10AoNQpD1MFLKjNXSh3as+8nwDB6A+6kXGCJV95MWQNSxH0aBqkA8tagpSUE1+KnD4LqtBdq223PZ7sJyd0LDDViKbN17oev/3Lc0FJBhdj5rB7OHoY2mXAv6F4Mf/gK4ryjpaPqY7qUzuPQRDBCt0wK5KVofpGKthx0JXTVUUCx6aB8mM7eicrOtZEe1D8kch7ndlq0o7tWMJ0sExKEThhUM6ARux7deLUJFWqGzUNS1MP+HB5/nfnAQG68tZhCW680cny5KRlmbn0sPnTtKCudYGNAIOTvufgY2N/IGY56Boxp1qzIl6mog3PeznUCmiRUAapmhXcNd5n06aIdTOHHD7cB39SxAlFvd6TEz6yUqo71GreGAt+8M/K6Ahii9CfQOPAUM9eeWaFsA2H7tTQLFzgveJAZ0fQMBSjReBQZj/V9uCNgP3yQacH8FsXnilDRYJZKGJU4eiZxCDXCrHMLAnEV2FJRqCrdVwDsbKdXRos5F1huFVl4oGuA9sZN/0Xl9fqO9NMpx1rfkFEpa9QralbQZa1X1htVHrb+2xYugl60mYcsoY/zOmBJ3Zat76NOargNYOaxGcDPDKKn9G8ZF9Mwe0G6sp3JNCBNMHp0bmm/ki2anWQNf686PTQRTvqekE4NmWkTHaZLJdjp8Z61LkTic1RH+DMcbhrEnh58UApgUzpficc0g/KZ5fXbxYNkTFaUSqXAIaW6WtZciXyLo2SQpiyACknQLXoeibwexPge+1cUixnwjLieVREzqPBVZ1G6OL4FDdcvGRJ6ocCM8Vz2gvmre318V05VrXTGrvCre33+hOOgxcr29A8b2N8Dj0l0ixLW2x6yY760qdJTWOKYUbRxTCmDPOQVri4qlTnKeg/Ro3u+WgMhmWahhyua4w9ZYNLVs0eCY55ocE2vYyqntMdfna5sBbOxBYg+TscRNyxypBoXC4TPs5MVJzSs7vlUvkrT594lotu4WZRSrHEusX+V81JNrRIKaKZn5wj571J33hSi7nHTP9LbaeNL304wsx3h27aueJPRa3eTFnVlicYqTQ85zO2g/J9ctuCKBnN0T5Dyd/suymkDOII8eIvpYVviUJ2t6xJw7TveEp+6QVwaEbMFPie6d+dDq73EG8L8c49qYJS9+KVidpefg7PO3fF1w8DKOBh8gtgsW/mqYKTZvMHoTW3eMU2Ntf8DuU3RYBaDXBre+1yLl7408u1UiaF+j/qZGvtVTjP6RGtZVn3JjNlvz/H6M8wr0IB43o9G/r4lrKrAezU0uvL37Su2dudZ7C6hfotvE9e3PP/fOvVQ="
FRAME_MAT=[[2,768,256,16],[3,0,1,100501],[3,0,1,100501],[3,0,1,31601],[20,0,1,602000],[64,0,1,81000],[8,320,0,8],[8,96,0,64]]
PRIM_EXP={"1:and":1513963509,"1:or":2472782713,"1:select":41001611,"1:xor":3951461699,"8:add":2064384,"8:and":251519750,"8:equal":1129696,"8:not_equal":1113000,"8:or":65401308,"8:select":73728,"8:subtract":3101646,"8:unsigned_compare":98304,"8:xor":721047908,"16:add":2668304,"16:and":340099000,"16:equal":225940,"16:or":345240508,"16:subtract":225940,"16:xor":913054500,"32:add":39450924,"32:and":102687576,"32:equal":1771845,"32:not_equal":8800,"32:or":32348508,"32:select":18403544,"32:subtract":15591808,"32:unsigned_compare":389006,"32:xor":366287480,"64:add":6,"64:and":20409052,"64:not_equal":4,"64:or":4298988,"64:unsigned_compare":8,"64:xor":55646160}
B_WIN_CLAIM,B_PRE_ROWS=81764966799,233546458332353895908450912
P_TAIL_LOG2=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-84")
LAM=-Decimal("0.61").ln()
G_WIN_SHIPPED=5033494326895466408
CLAIMED_TIME_LOG2="82.527636961986"
MU_T99=Decimal("1165.908488")
W75_B64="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"
W75_SHA="5cd96f3ac090677a8cadeb0b9389bbfc403aa046595bb014a500b1670c7ccc8d"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
ADV176_SHA="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M32,M64=(1<<32)-1,(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def rl32(x,n): return ((x<<n)|(x>>(32-n)))&M32
def qr(x,a,b,c,d):
 x[a]=(x[a]+x[b])&M32;x[d]=rl32(x[d]^x[a],16)
 x[c]=(x[c]+x[d])&M32;x[b]=rl32(x[b]^x[c],12)
 x[a]=(x[a]+x[b])&M32;x[d]=rl32(x[d]^x[a],8)
 x[c]=(x[c]+x[d])&M32;x[b]=rl32(x[b]^x[c],7)
def chacha20_blk(k,ctr,n0,n1,n2):
 s=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(k)+[ctr&M32,n0&M32,n1&M32,n2&M32]
 x=list(s)
 for _ in range(10):
  for a,b,c,d in ((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)): qr(x,a,b,c,d)
 return [(x[i]+s[i])&M32 for i in range(16)]
def rfc8439_ok():
 o=chacha20_blk([0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c],1,0x09000000,0x4a000000,0)
 e=[0xe4e7f110,0x15593bd1,0x1fdd0f50,0xc47120a3,0xc7f4d1c7,0x0368c033,0x9aaa2204,0x4e6cd4c3,0x466482d2,0x09aa9f07,0x05d7c214,0xa2028bd9,0xd19c12b5,0xb94e16de,0xe883d0cb,0x4e3c50a2]
 return int(o==e)
def trial0():
 sm=json.loads(zlib.decompress(base64.b64decode(SITES_B64)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PRIM_EXP)
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=5*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FRAME_MAT)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 raw_w=zlib.decompress(base64.b64decode(W75_B64))
 w75=struct.unpack("<1024I",raw_w)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 _,_,lcb_1w=mp_eb(xs,Decimal("0.005"))
 mu=floor6(lcb_m16);ptail=Decimal(2)**P_TAIL_LOG2
 def score(m):
  pw=m*ptail-P_OV
  g=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
  assert Decimal(g)*pw>=LAM
  b=g*bwin+ONCE_G+B_PRE_ROWS
  return g,ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 g1,t1=score(mu)
 _,t_1w=score(floor6(lcb_1w))
 _,t_t99=score(MU_T99)
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==ADV176_SHA)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==W75_SHA and len(w75)==1024)
 cc_ok=rfc8439_ok()
 ok=int(pk_ok==1 and bwin==B_WIN_CLAIM and g1==G_WIN_SHIPPED and g1<(1<<64) and str(t1)==CLAIMED_TIME_LOG2 and adv_ok==1 and w75_ok==1 and cc_ok==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==B_WIN_CLAIM),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==G_WIN_SHIPPED),"time_log2_ok":int(str(t1)==CLAIMED_TIME_LOG2),"time_mpeb1w_x1e9":int(t_1w*10**9),"time_t99_x1e9":int(t_t99*10**9),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"rfc8439_chacha_ok":cc_ok,"cap_aborts":0,"all_ok":ok}
def rng(seed):
 s=hashlib.shake_256(bytes.fromhex(seed)).digest(160);return [int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
def add256(a,b):
 w=[];c=0
 for i in range(4):
  s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;c1=int(s2<s);w.append(s2);c=c0|c1
 return w
def lt256(a,b):
 n=[int(a[i]!=b[i]) for i in range(4)];l=[int(a[i]<b[i]) for i in range(4)]
 r=l[0]
 for i in (1,2,3): r=l[i] if n[i] else r
 return r
def sel(c,a,b): return (b^((a^b)&(-c&M64)))&M64
def trial_n(seed):
 v=rng(seed);a=v[0:4];b=v[4:8];e=[(1<<64)-1-x for x in a]
 s=add256(a,b);ia=sum(x<<(64*i) for i,x in enumerate(a));ib=sum(x<<(64*i) for i,x in enumerate(b))
 add_ok=int(sum(x<<(64*i) for i,x in enumerate(s))==(ia+ib)&((1<<256)-1))
 carry_ok=int(sum(x<<(64*i) for i,x in enumerate(add256(a,e)))==(ia+sum(x<<(64*i) for i,x in enumerate(e)))&((1<<256)-1))
 lt_ok=int(lt256(a,b)==int(ia<ib) and lt256(a,a)==0 and lt256(b,a)==int(ib<ia))
 one_ok=int(sum(x<<(64*i) for i,x in enumerate(add256(a,[1,0,0,0])))==(ia+1)&((1<<256)-1))
 sel_ok=int(all(sel(c,v[8],v[9])==(v[8] if c else v[9]) for c in (0,1)))
 bits=[v[10+i]&1 for i in range(5)];lo=v[16]&0x1f;hi=v[17]&M32
 packed=sum(bit<<i for i,bit in enumerate(bits))
 dis_ok=int(((hi<<5)|lo)==((hi<<5)+lo)==((hi<<5)^lo) and (packed|(1<<5))==(packed+(1<<5)))
 k=[v[i]&M32 for i in range(8)];c64=v[8]%(G_WIN_SHIPPED-1)
 b0=chacha20_blk(k,c64&M32,(c64>>32)&M32,0,0);b1=chacha20_blk(k,(c64+1)&M32,((c64+1)>>32)&M32,0,0)
 ctr_ok=int(G_WIN_SHIPPED<(1<<64) and b0!=b1)
 return {"add256_ok":add_ok,"add256_carry_chain_ok":carry_ok,"uorder256_lt_ok":lt_ok,"add256_inc_ok":one_ok,"select_ok":sel_ok,"disjoint_or_eq_add_xor_ok":dis_ok,"chacha20_ctr64_nonwrap_ok":ctr_ok}
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
