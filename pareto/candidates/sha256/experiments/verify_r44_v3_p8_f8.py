import hashlib,json,struct,sys
M=0xFFFFFFFF;Q=0xFFFFFFFFFFFFFFFF;B31=0x80000000
DW19=0xEEFFE000;DW18=0x05FE0000;DW17=0x80CBC580;DW16=0x1E9A203E;DW15=0xFFE03000;DW14=0xEC0449A8;DW13=0xBFFE7CC1
DW8=0x14079FFC;W8B=0xC1088004;F8K=0x2AA65442;T9=0x6B2C9A84
RW19=0xD5FCFAC6;RW18=0xF2B36000;RW17B=0x04909580;RW16B=0x016E007C
B15_18=(0x00200015,2,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x10002000,0x40000,0x400000,0x05000000,0x40000000)
B10_17=(0x10000001,2,4,0xc4100028,0x08200040,0x2000,0x80010000,0x20000,0x02000000,0x20000000)
B15_16=(1,0x00100008,0x02000110,0x04000020,0x200,0x400,0x800,0x1000,0x4000,0x8000,0x10000,0x08880000,0x10000000,0x40000000,0x80000000)
IMG=(0xFFDFB000,0xFFDFD000,0xFFE03000,0xFFE05000,0x001FB000,0x001FD000,0x00203000,0x00205000)
KBITS=(1,6,10,12,14,17,18,21,23,25,27,29)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def static_kat():
 s17=[RW17B]
 for bv in B10_17:s17+=[x^bv for x in s17]
 f14_ok=1 if (len(set(s17))==1024 and all(((d0a(w,DW17)+DW16)&M)==0 for w in s17)) else 0
 s18=[RW18]
 for bv in B15_18:s18+=[x^bv for x in s18]
 f15_ok=1 if (len(set(s18))==32768 and all(((d0a(w,DW18)+DW17)&M)==0 and ((d1a(w,DW18)+DW13-B31)&M)==0 for w in s18)) else 0
 s16=[RW16B]
 for bv in B15_16:s16+=[x^bv for x in s16]
 ims=set(IMG)
 f13_ok=1 if (len(set(s16))==32768 and all(((-(d0a(w,DW16)+DW15))&M) in ims for w in s16)) else 0
 neg16=(-DW16)&M;f8_bad=0
 for m in range(4096):
  x=0
  for i,b in enumerate(KBITS):
   if (m>>i)&1:x|=1<<b
  if d0a(W8B|x,DW8)!=neg16:f8_bad+=1
 t9_ok=1 if ((-DW17-DW8)&M)==T9 else 0
 return {"f14_1024_ok":f14_ok,"f15_32768_ok":f15_ok,"f13_32768_ok":f13_ok,"dim_joint":40,"f8_4096_bad":f8_bad,"f8_4096_ok":1 if f8_bad==0 else 0,"t9_ok":t9_ok}
def oct_test(sd,ti):
 h=hashlib.sha256(f"r44v3p8f8|{sd}|{ti}".encode()).digest()
 cv=struct.unpack(">8I",h)
 ws=list(struct.unpack(">8I",hashlib.sha256(h+b"w").digest()))
 m=ws[0]&511;x=0
 for i in range(9):
  if (m>>i)&1:x|=1<<KBITS[i]
 w8_0=W8B|x;sa,sb,sc,sd_,se,sf,sg,sh=cv;As=[]
 # Check all 8 (b25,b27,b29) slots match exact 9-round FIPS backsolve
 bad=0;w9,w14,w16=ws[1],ws[2],ws[3];w16c=(w16-s1(w14)-w9)&M
 s0am=(S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M
 ca0=(s0am+cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+K44[0])&M
 ce0=(cv[3]-s0am)&M;mb01=cv[0]&cv[1];bx0=cv[0]^cv[1];g0=cv[5];fg0=cv[4]^cv[5]
 cw8=(ws[4]+w8_0)&M;cw1=(ws[5]-cv[6]-K44[1]-mb01)&M
 a0_0=(cw8-w8_0)&M;w0_0=(a0_0-ca0)&M;e0_0=(a0_0+ce0)&M;wt_0=(w16c-w0_0)&M
 t0=(cw1-(a0_0&bx0)-(g0^(e0_0&fg0)))&M;s0_0=S0(a0_0);s1_0=S1(e0_0)
 for s25 in (0,1):
  a25=(a0_0-(s25<<25))&M;e25=(e0_0-(s25<<25))&M;wt25=(wt_0+(s25<<25))&M
  t25=(t0+((a0_0&bx0)-(a25&bx0))+((g0^(e0_0&fg0))-(g0^(e25&fg0))))&M
  s025=s0_0^S0(a0_0^a25);s125=s1_0^S1(e0_0^e25)
  for s27 in (0,1):
   a27=(a25-(s27<<27))&M;e27=(e25-(s27<<27))&M;wt27=(wt25+(s27<<27))&M
   t27=(t25+((a25&bx0)-(a27&bx0))+((g0^(e25&fg0))-(g0^(e27&fg0))))&M
   s027=s025^S0(a25^a27);s127=s125^S1(e25^e27)
   for s29 in (0,1):
    a29=(a27-(s29<<29))&M;e29=(e27-(s29<<29))&M;wt29=(wt27+(s29<<29))&M
    t29=(t27+((a27&bx0)-(a29&bx0))+((g0^(e27&fg0))-(g0^(e29&fg0))))&M
    s029=s027^S0(a27^a29);s129=s127^S1(e27^e29)
    w1=(t29-s029-s129)&M
    w8=w8_0|(s25<<25)|(s27<<27)|(s29<<29)
    ar=(cw8-w8)&M;t2=(S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;t1=(ar-t2)&M
    w0r=(t1-cv[7]-S1(cv[4])-CH(cv[4],cv[5],cv[6])-K44[0])&M
    st1=stp(cv,w0r,K44[0]);t2b=(S0(st1[0])+MAJ(st1[0],st1[1],st1[2]))&M;t1b=(ws[5]-t2b)&M
    w1r=(t1b-st1[7]-S1(st1[4])-CH(st1[4],st1[5],st1[6])-K44[1])&M
    if w1!=w1r or ((s0(w1)==wt29)!=(((s1(w14)+w9+s0(w1r)+w0r)&M)==w16)):bad+=1
 return bad
def main():
 req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  ob=oct_test(sd,i)
  obs={"oct_8way_bad":ob,"oct_8way_ok":1 if ob==0 else 0,"complete":1}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
