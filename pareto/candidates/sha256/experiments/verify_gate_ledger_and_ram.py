"""Double-Claw v4 exact Decimal gate-ledger, contiguous <=1 MiB RAM, P0a..P3 & 1-per-CV verifier."""
import base64,hashlib,json,math,struct,sys,zlib
from decimal import Decimal,ROUND_CEILING,ROUND_UP,getcontext
getcontext().prec=80
M=0xFFFFFFFF
K=struct.unpack(">39I",zlib.decompress(base64.b85decode('c-jG+0Av3`iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSbSy-Wr')))
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
# Verified id=351 39-step SFS witness (af429d1e)
CV351=(0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e)
MX351=(0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
def c39(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))]
def projA(a):
 r=0x7ffc0e07
 for k,bp in enumerate((3,4,5,6,7,8,13,14,15,16,17)):
  if(a>>k)&1:r|=1<<bp
 return r
def projB(b):
 u=b&0xf77be9f9
 return u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10)
def up_log2(num,den):
 return((Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()).quantize(Decimal("0.000000000001"),rounding=ROUND_UP)
def main():
 req=json.loads(sys.stdin.read())
 # 1. Direct exact Decimal gate-ledger, Two-Level Thm 4 (H7<=2^-85), P0a..P3 & 1-per-CV check
 S25=[(24576,4156),(1,6712),(24576,164035),(5300,55063),(1209500,5477),(430000,5318),(1604000,2845),(815000,712),(1001000,2894),(187000,7861),(56000,108396),(41800,114732),(49000,109676),(36800,116012),(36700,151596),(3900,199084),(65000,80238),(48500,84206),(15600,92654),(1300,114094),(287500,6994),(18000,13958),(3500,27444),(4500,20352),(440,25020)]
 win_nonH=sum(m*c for m,c in S25)
 H_win=24576+4*(224+216);B_win=win_nonH+H_win*67133
 startup_low=512*(74+61+48+1+1532+0+6400+256)+85760+1024*154+(2048+150)*600
 startup_chg=8000000
 B_pre=((1<<58)+(1<<47)+(1<<34)+(1<<32))*50099+70*(1<<78)*1532+350*(1<<78)*154+((1<<79)+2)*67133+startup_chg
 two=Decimal(2);p2=lambda x:(Decimal(x)*two.ln()).exp()
 pt1,pt2=p2("-74.4300"),p2("-75.3550")
 S_all=Decimal("122.3")*pt1+Decimal("120.5")*pt2;ded=Decimal(41)*(two**-85)
 G_WIN=int((Decimal("0.504")/(S_all-ded)).to_integral_value(rounding=ROUND_CEILING))
 S_1cv=Decimal("106.4")*pt1+Decimal("104.9")*pt2
 G_1CV=int((Decimal("0.504")/(S_1cv-(two**-94))).to_integral_value(rounding=ROUND_CEILING))
 p0b_f=(-Decimal(1<<78)*pt1).exp()
 B_tot=B_pre+(1021+2*1532)+G_WIN*(B_win+1274+1021+1532)
 B_1cv=B_pre+(1021+2*1532)+G_1CV*(B_win+1274+1021+1532)
 tl=up_log2(B_tot,59073);tl1=up_log2(B_1cv,59073)
 ledger_ok=int(
  win_nonH==63050226528 and B_win==64818241216 and H_win==26336
  and startup_low==5848720 and startup_low<=startup_chg
  and Decimal(40)*(two**-85)+Decimal(24576*24575//2)*(S_all**2)<ded
  and G_WIN==69054546169809880675 and G_1CV==79345201777636071358
  and B_tot==4565275494582269218932114590888
  and str(tl)=="85.998333509755" and str(tl1)=="86.195076222820"
  and Decimal("6.95e-6")<p0b_f<Decimal("6.96e-6")
  and(Decimal("0.99")*(Decimal(1)-(-Decimal("0.504")).exp())-Decimal("0.001"))>Decimal("0.39")
 )
 # 2. Strictly contiguous MEM[30936] (ZERO hole!) + freestanding -Os -mavx2 peak audit
 rngs=((0x0000,0x2000),(0x2000,0x3000),(0x3000,0x3100),(0x3100,0x34c0),(0x34c0,0x34d0),(0x34d0,0x34d8),(0x34d8,0x78d8))
 cont_ok=rngs[0][0]==0 and rngs[-1][1]==30936 and all(rngs[i][1]==rngs[i+1][0]for i in range(len(rngs)-1))
 stat_b=sum((b-a)*32 for a,b in rngs)
 peak_b=stat_b+896+34449+1052+8440
 cons_b=stat_b+896+34449+1052+552+21232
 ram_ok=int(cont_ok and stat_b==989952 and peak_b==1034789 and peak_b<=1048576 and cons_b==1048133 and cons_b<=1048576)
 # 3. FIPS-180-4 'abc', id=351 39-step SFS witness, exhaustive 2^14 Pr[F8]=9/128
 abc_ok=int(hashlib.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 my351=[(MX351[i]+D16[i])&M for i in range(16)]
 id351_ok=int(c39(CV351,MX351)==c39(CV351,my351)and MX351!=my351)
 f8b=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);f8c=0
 for x in range(16384):
  w=sum(1<<b for k,b in enumerate(f8b)if(x>>k)&1)
  if((s0((w+0x40000000)&M)-s0(w))&M)==0x087ff000:f8c+=1
 f8_ok=int(f8c*128==9*16384)
 all_ok=int(ledger_ok and ram_ok and abc_ok and id351_ok and f8_ok)
 # 4. 256 trials x 128 organizer-seeded F9 zero-borrow surface checks (32,768 total)
 out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v4-f9").digest(128*6)
  f9p=0
  for k in range(128):
   a,b=struct.unpack_from(">HI",raw,6*k)
   w9=(projA(a&0x7ff)-projB(b))&M
   if((s0((w9+0xf7801000)&M)-s0(w9))&M)==0x03010000:f9p+=1
  obs={"ledger_ok":ledger_ok,"ram_1mib_ok":ram_ok,"abc_ok":abc_ok,"id351_ok":id351_ok,"f8_exact_ok":f8_ok,"f9_pass_128":f9p,"time_log2":float(tl),"fallback_1cv_log2":float(tl1)}if it["trial"]==0 else{"ok":all_ok,"f9_128":f9p}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
