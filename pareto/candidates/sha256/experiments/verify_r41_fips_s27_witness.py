import hashlib,json,struct,sys
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=0x99617C95;W17=0x9ED25B84;DW16=0xEEFFE000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179);IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8])
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
ML=(0x4FD4DEC4,0x42B7C028,0xBA76F2DE,0x314FBCED,0x72FFAF27,0x00D04370,0x755A98FA,0x7EE026B3,0xC8D519D8,0x64A5E729,0x40098410,0x181172DA,0x00800687,0xA0A88265,0xA5A79FA0,0x52655C26)
MR=(0x4FD4DEC4,0x42B7C028,0xBA76F2DE,0x314FBCED,0x72FFAF27,0x810C03F0,0x755A98FA,0x87DE35FD,0x6F6E6731,0xFB35A9BA,0x800807D1,0x24152D32,0x00603687,0x9F907307,0x256BDF20,0x4C675C26)
SL=(0xAA1F6EC0,0xBB3F0272,0x5A8210C4,0xFD9E65D6,0x29775B9E,0x7C460A6D,0xA806CB43,0xEE10EB02)
SR=(0xAA1F6EC0,0xBB3F0272,0x78961284,0x7D9E65D6,0x29775B9E,0x7C4E286D,0x8802C943,0x6E10ED02)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(st,w,r):
 a1,b1,c1,d1,e1,f1,g1,h1=st;a,b,c,e,f,g=b1,c1,d1,f1,g1,h1;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(a1-t2)&M
 return (a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-((e&f)^((~e&M)&g))-K[r]-w)&M)
def ex(m,nr=41):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=41):
 W=ex(blk,nr);s=cv
 for r in range(nr): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def r31_ok():
 b0=bytes.fromhex(R31_M0);b1=bytes.fromhex(R31_M1)
 if b0==b1 or b0[:64]!=b1[:64]: return 0
 def dg(b):
  cv=cr(cr(cr(IV,struct.unpack(">16I",b[:64]),31),struct.unpack(">16I",b[64:]),31),PAD,31)
  return struct.pack(">8I",*cv).hex()
 d0,d1=dg(b0),dg(b1)
 return 1 if (d0==d1==R31_DIG) else 0
def sm(x):
 x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^0x56364954454D3431;ts={}
 for i in range(4):
  st=sm(st);tg=((st&3)<<2)|i;sa=[]
  for _ in range(5): st=sm(st);sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15): st=sm(st);b0.append(st&M)
 st=sm(st);wb=st&M;s15=IV
 for r in range(15): s15=sf(s15,b0[r],r)
 mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w15=(wb+j)&M;W=ex(b0+[w15],41);s=s15
  for r in range(15,41): s=sf(s,W[r],r)
  cv1=tuple((IV[i]+s[i])&M for i in range(8));tg=cv1[0]&15
  if tg in ts:
   ht+=1;a,b,c,d,e,f,g,h=cv1;ws=[];sa=ts[tg]
   for r in range(5):
    t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[4-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[5:];bR=tuple(ws)+MR[5:];hL=cr(cr(cv1,bL,41),PAD,41);hR=cr(cr(cv1,bR,41),PAD,41)
   if ((hL[7]^hR[7])&mk)==0:
    b0f=b0+[w15]
    return struct.pack(">32I",*b0f,*bL).hex(),struct.pack(">32I",*b0f,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s5_ok":1 if (a,b,c,d)==sa[:4] else 0,"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s5_ok":0,"mask_hit_ok":0}
cp=lambda WL,WR:1 if ([(WR[t]-WL[t])&M for t in range(5)]==[0,0,0,0,0] and WL[6]==WR[6] and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16 and WL[17]==W17 and ((WR[17]-WL[17])&M)==D and ((WR[26]-WL[26])&M)==D and all(WL[t]==WR[t] for t in range(18,26))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(27,41)) else 0
def main():
 req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,41);dr0=(s1((WR0[26]+D)&M)-s1(WR0[26]))&M;r31k=r31_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,41);sk=1 if (cp(WL,WR) and ct(WL,WR)) else 0;L=sb(SL,WL[17],17);R=sb(SR,WR[17],17)
   s17=1 if (sf(L,WL[17],17)==SL and sf(R,WR[17],17)==SR) else 0;s19=s26=s27=0
   for r in range(17,41):
    if r==19: s19=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==26: s26=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==26: s27=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s17_backsolve_ok":s17,"s19_r18_det_ok":s19,"s26_only_h_msb":s26,"s27_r26_cancel_eq":s27,"s41_quiet_tail_eq":1 if L==R else 0,"r31_cal_wit_ok":r31k}
  else:
   w2,w3,w4,w6=struct.unpack_from("<4I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);ml[2]=mr[2]=w2;ml[3]=mr[3]=w3;ml[4]=mr[4]=w4;ml[6]=mr[6]=w6
   ml[1]=mr[1]=(W17-s1(ml[15])-ml[10]-s0(w2))&M;ml[0]=mr[0]=(W16-s1(ml[14])-ml[9]-s0(ml[1]))&M
   WL=ex(ml,41);WR=ex(mr,41);pk=cp(WL,WR);tk=ct(WL,WR);f26=1 if ((s1((WL[26]+D)&M)-s1(WL[26]))&M)==dr0 else 0
   obs={"prefix_dw_0_26_ok":pk,"in_f26":f26,"tail_27_40_ok":tk,"f26_iff_tail_ok":1 if (pk and tk==f26) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,16 if i>=24 else 1536);obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
