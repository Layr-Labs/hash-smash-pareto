import hashlib,json,math,struct,sys
M32=0xFFFFFFFF;B31=0x80000000;T9=0x6EC33F61;W8W=0xF48A8346;DW8=0x1070FB1F
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x68EB88BA;RCE=0x4FC46A82;RAPM=CXA=0xA2140240;RW20=0x55936AB8;RW19=0xD5FCFAC6;RW18=0xF2B36000;RW17B=0x04909580;RW17M=0x48A1B5E8;RW16B=0x016E007C;RW16M=0x4DF6C655
DW19=0xEEFFE000;DW18=0x05FE0000;DW17=0x80CBC580;DW16=0x1E9A203E;DW15=0xFFE03000;DW14=0xEC0449A8;DW13=0xBFFE7CC1
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
B19_18=(0x00200015,2,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B10_17=(0x10000001,2,4,0xc4100028,0x08200040,0x2000,0x80010000,0x20000,0x02000000,0x20000000)
B15_16=(1,0x00100008,0x02000110,0x04000020,0x200,0x400,0x800,0x1000,0x4000,0x8000,0x10000,0x08880000,0x10000000,0x40000000,0x80000000)
IMG=(0xFFDFB000,0xFFDFD000,0xFFE03000,0xFFE05000,0x001FB000,0x001FD000,0x00203000,0x00205000)
BWL8=(4102718278,2501977266,1459864754,3144871661,1739580083,937465984,3046589579,81697699)
BWR8=(83590757,1203588219,3117388298,233005566,807379223,4158592321,2711326259,79612835)
S7F=((2422477709,3524088393,1748075766,2073018998,220163950,1312128049,60855958,2477456810),(2315194678,786704758,323471722,1615881022,2832840620,406271659,1913219064,3454346100),(2044313233,763821991,3088374786,1882259321,1881732241,1625134684,1428524805,1512436842),(823991988,3556918875,958205597,1728651267,3581519796,3589854114,4118391045,233300774),(4172198481,1844508963,4066312861,3244702991,31292111,201902086,908503969,2267324888),(37574544,3686405498,1400580058,1715871574,885982574,1085169870,4118997236,3079791327),(2699059251,1260307514,4155773710,4049645912,2250104187,554278124,3395883848,2704120124))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex44(m):
 W=list(m)
 for t in range(16,44): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c44(cv,m):
 W=ex44(m);s=cv
 for r in range(44): s=stp(s,W[r],K44[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s21(u):
 A19=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);e4=u[4]
 return ((RCA+RW20)&M32,A19,db|A1_19,u[5],(RCE+RW20)&M32,gb|E1_20,hb|E1_19,(e4+DE18)&M32),((RCA+RW20)&M32,A19,db|A2_19,u[5]^B31,(RCE+RW20)&M32,gb|E2_20,hb,e4)
def static_kat():
 dw9=(BWR8[1]-BWL8[1])&M32;sok=0
 for w07 in S7F:
  WL,WR=ex44(list(w07)+list(BWL8)),ex44(list(w07)+list(BWR8))
  if WL[16]==RW16M and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17M and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18 and ((WR[18]-WL[18])&M32)==DW18 and WL[19]==RW19 and ((WR[19]-WL[19])&M32)==DW19 and WL[20]==RW20 and ((WR[20]-WL[20])&M32)==B31 and ((WR[29]-WL[29])&M32)==B31 and all(WL[t]==WR[t] for t in range(21,29)) and all(WL[t]==WR[t] for t in range(30,44)): sok+=1
 s17=[RW17B]
 for bv in B10_17: s17+=[x^bv for x in s17]
 f14_ok=1 if (len(set(s17))==1024 and all(((d0a(w,DW17)+DW16)&M32)==0 for w in s17)) else 0
 s18=[0x020A1555]
 for bv in B19_18: s18+=[x^bv for x in s18]
 f15_ok=1 if (len(set(s18))==524288 and all(((d0a(w,DW18)+DW17)&M32)==0 for w in s18)) else 0
 d13s={(B31-d1a(w,DW18))&M32 for w in s18}
 s16=[RW16B]
 for bv in B15_16: s16+=[x^bv for x in s16]
 ims=set(IMG)
 f13_ok=1 if (len(set(s16))==32768 and all(((-(d0a(w,DW16)+DW15))&M32) in ims for w in s16)) else 0
 w89_ok=1 if (((d0a(W8W,DW8)+DW16)&M32)==0 and d0a(BWL8[1],dw9)==T9) else 0
 return {"sched7_ok":sok,"f14_1024_ok":f14_ok,"f15_b19_524288_ok":f15_ok,"f15_dw13_classes":len(d13s),"f13_32768_ok":f13_ok,"dim_joint":44,"fixed_w8_w9_ok":w89_ok,"all_kat_ok":1 if (sok==7 and f14_ok==1 and f15_ok==1 and len(d13s)==16 and f13_ok==1 and w89_ok==1) else 0}
def main():
 req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K44[r])
  W=ex44(blk);sh=s15
  for r in range(15,44): sh=stp(sh,W[r],K44[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c44(IV,blk) else 0
  u=blk[:6];w21=blk[6];L,R=mk_s21(u);L1=stp(L,w21,K44[21]);R1=stp(R,w21,K44[21])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  h11_hit=1 if any((w&15)==0 for w in blk) else 0
  obs={"hoist44_ok":hok,"core21_ok":cok,"h11_m1_hit":h11_hit,"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
