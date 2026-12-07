"""Double-Claw v4 exact Decimal gate-ledger, contiguous <=1 MiB RAM, Option-B P0a verify & witness-free P0b verifier."""
import base64,hashlib,json,struct,sys,zlib
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_UP as RU,getcontext
getcontext().prec=80
M=0xFFFFFFFF;R=range;C=0x9e3779b9
U=struct.unpack(">149I",zlib.decompress(base64.b85decode('c-kG0Ye*Ad6o%h#x;eMm)GX&Ln`N0|h9x<3=t`L@x_BweoN1b*<)zDz8L7*ug@2Y&Fqno?v0M_4S{kKJS8GKm{m^VmPBPOdF9f1^>!UyC<#{*<&U>(Kx9&<*LcQ6t)IVh&ejJ_Fn~^@}HFr0z>e16pX9tGdj5=>k1__F&={m_Pw_feaRI0z3R`nw+Lyvw=Ij%40ndwTb<@Yq&f_TlJc1?wq99C8v6>TjerHi*6y4d8DClR)yHkV*~cY5V}o0I!@z)+va`k0&S6B2SExSdlI?jI;V8dkKND)v~P$GLW*^djf=&E5~;?Ca~Ct`=bM)eUCcGDQ5vHPP}Kz^?NWg&eBpN?jrHWDyaQ01GO<vuV^M>|hf}Vu7#L`~`LSc_QfW6g3B~{*qIl&<li0^lWui1IgMEH-Xu}KQT-2!%C%q%cvY;N`1%er<(U?1Q-j2gH6uSpV|j4S$z{0&HR`PL3VU7#B$ScWN6BCs-&;`K2J7w#DAiq@2#JJ^Vuz`;=7}QfjwsiT61L2Yt7uPQ>RU<+cPy=X0nY3_Fn$6t-UNJjot6GOA|}nH~yZ_pA2ZMG8X4p<4bR;<ab^wfNTJs5;|xjq4+;D)K<Xf1@Ofe-pU4GLmpV#HtK8;lr;g|&ES>j=%O8b*-pyGz;LL505jmQfEWsahjI{07|@*$(n?uN{X5E91sF**`4YIew*o7ZAkoD@rxHXy4M=7|3TQHYKsuknHJ1nYrvS1fU|%iZL2oWa0$%rk<7)bL2XOAqKj@{`wE')))
K,T_RO,CV,MX,S2=U[:39],list(U[39:75]),U[75:83],U[83:99],U[99:]
CORE_RO=[0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,0xbca1c321,0x71e9ba98]
W9_RO=[0x08cfe0c8,0x40476f09,0x16ecf668]
COFF_RO=[51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65]
CN4_RO=[2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1]
CN2_RO=[2,2,2,1,1,1,1,1,0,0,0,0,0,0,0,0]
D1=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==0x087ff000
f9=lambda w,t35:((s0((w+0xf7801000)&M)-s0(w))&M)==(t35&0xffff0000)
f10=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==0x087ff000
f11=lambda w:((s0((w+0x0601dcd4)&M)-s0(w))&M)in(0x2000be60,0xe000be60)
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=list(m)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def smk(x,sm):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(sm>>k)&1 else v+(1<<b))&M;k+=1
 return v
def p0r2(t,e8,e9):
 x9,e9p,dc=t[17],(e9+t[11])&M,(t[12]-D1[10]-t[29])&M;rv=br=0
 for b in R(32):
  if(x9>>b)&1:
   c0,c1,e8b,tb=(e9>>b)&1,(e9p>>b)&1,(e8>>b)&1,(dc>>b)&1
   for e7b in(0,1):
    df=(e8b if c1 else e7b)-(e8b if c0 else e7b)-br
    if(df&1)==tb:rv|=e7b<<b;br=df<0;break
  else:br=br>0
 return x9,rv
def p0b(co,w9,r6,w8):
 mx=[0,0,r6[5],*r6[:5],w8,*w9,*co[8:12]]
 mx[1]=(co[13]-s1(mx[15])-mx[10]-s0(mx[2]))&M;mx[0]=(co[12]-s1(mx[14])-mx[9]-s0(mx[1]))&M
 e=[0]*12+list(co[4:8]);a=[0]*8+list(co[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-mx[t])&M
 for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-mx[t])&M
 return[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]],mx,[(mx[i]+D1[i])&M for i in R(16)]
def v19(co,cv,mx,my):
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in R(16,24):wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M
 if wx[16]!=co[12]or wx[17]!=co[13]or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv)
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r])
  if(4<=r<=7 and sx[0]!=co[r-4])or(8<=r<=11 and sx[4]!=co[r-4])or(r==17 and sx[0]!=sy[0])or(r==18 and(sx[4]!=sy[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return f8(mx[8])and f9(mx[9],T_RO[35])and f10(mx[10])and f11(mx[11])
def verify_p0a_core(t,co,w9,coff,cn4,cn2):
 """Exact bit-for-bit Python port of C phase_P0a_verify_core()."""
 dA=[0]*19;xA=[0]*19;dE=[0]*19;xE=[0]*19;dS0=[0]*19;dS1=[0]*19
 dA[8:19]=0x40000000,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,0xc0000000
 xA[8],xA[9],xA[12],xA[13],xA[14],xA[15],xA[16]=0x40000000,t[6],t[1],t[7],t[8],t[9],t[10]
 dE[8:19]=0x40000000,t[11],t[12],t[13],t[14],t[15],0,0xf0000000,0x100,t[16],0
 xE[8:18]=0x40000000,t[17],t[18],t[19],t[20],t[21],0,0x10000000,0x100,t[22]
 dS0[8:18]=(dA[9]-dE[9])&M,t[23],0,0,t[24],t[25],t[26],t[27],t[28],0
 dS1[8:18]=(dE[9]-D1[9])&M,t[29],t[30],t[31],t[32],t[33],0,smk(S1(0x10000000),(t[35]>>4)&7),smk(S1(0x100),t[35]&7),t[34]
 if not(f9(w9[0],t[35])and f10(w9[1])and f11(w9[2])):return 0
 if((s1((co[12]+0xf7801000)&M)-s1(co[12]))&M)!=((-0x0601dcd4)&M):return 0
 if((s1((co[13]+0xc0000000)&M)-s1(co[13]))&M)!=((-0xffefe800)&M):return 0
 w8t=0x8000
 if not(f8(w8t)and f9((0x7ffc0e07-0x404)&M,t[35])):return 0
 r2m,r2v=p0r2(t,co[4],co[5])
 e7=(co[7]-co[3]-S1(co[6])-ch(co[6],co[5],co[4])-K[11]-w9[2])&M
 e6=(co[6]-co[2]-S1(co[5])-ch(co[5],co[4],e7)-K[10]-w9[1])&M
 if(e7&r2m)!=r2v or((e6^e7)>>30)&1:return 0
 cv,mx,my=p0b(co,w9,[0]*6,w8t);wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in R(16,24):wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M
 if wx[16]!=co[12]or wx[17]!=co[13]or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv)
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r])
  if r<8 and(sx[0]!=sy[0]or sx[4]!=sy[4]):return 0
  if 4<=r<=7 and sx[0]!=co[r-4]:return 0
  if 8<=r<=11 and sx[4]!=co[r-4]:return 0
  if r>=8:
   if((sy[0]-sx[0])&M)!=dA[r]or((sy[4]-sx[4])&M)!=dE[r]:return 0
   if r<18:
    if(sy[0]^sx[0])!=xA[r]or(sy[4]^sx[4])!=xE[r]:return 0
    if((S0(sy[0])-S0(sx[0]))&M)!=dS0[r]or((S1(sy[4])-S1(sx[4]))&M)!=dS1[r]:return 0
 if any(x>67 for x in coff)or coff!=COFF_RO or sum(cn4)!=19 or sum(cn2)!=11:return 0
 act=[0]*136;flat=[];offs=[]
 for x in coff:act[x]=1
 for k in R(6):
  offs.append(len(flat))
  for i in R(136):
   if act[i]:flat.append(i)
  nxt=[0]*136;sh=1<<k
  for i in R(136):
   if act[i]:
    nxt[i]=1
    if i+sh<136:nxt[i+sh]=1
  act=nxt
 offs.append(len(flat));n0=[0]*136;n1=[0]*136;o1=[]
 for x in coff:
  for p6 in R(61,64):n0[x+p6]=1
  for p6 in R(64):n1[x+p6]=1
 for i in R(136):
  if n0[i]and not n1[i]:return 0
  if n0[i]and n1[i]:flat.append(i)
  if not n0[i]and n1[i]:o1.append(i)
 offs.append(len(flat))
 return int(offs==[0,16,41,78,132,207,306,337]and len(flat)==337 and len(o1)==100 and hashlib.sha256(bytes(flat)).hexdigest()=="ad6ec59355acc2637b267b97c66e1274ad4f119cfbdd850edde47d79aea46a7e"and hashlib.sha256(bytes(o1)).hexdigest()=="9f0ec302a680e8969a3521d14ee56cefd832623121a0465aea3b5f6347714d56")
pA=lambda a:0x7ffc0e07|sum(1<<bp for k,bp in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
ul2=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def main():
 req=json.loads(sys.stdin.read())
 wn=sum(S2[2*i]*S2[2*i+1]for i in R(25));Bw=wn+26336*67133;sl=512*8372+85760+1024*154+2198*600;sc=8000000
 Bp=((1<<58)+(1<<47)+(1<<34)+(1<<32))*50099+70*(1<<78)*1532+350*(1<<78)*154+((1<<79)+2)*67133+sc
 tw=D(2);p2=lambda x:(D(x)*tw.ln()).exp();pt1,pt2=p2("-74.4300"),p2("-75.3550")
 Sa=D("122.3")*pt1+D("120.5")*pt2;dd=D(41)*(tw**-85);GW=int((D("0.504")/(Sa-dd)).to_integral_value(rounding=RC))
 G1=int((D("0.504")/(D("106.4")*pt1+D("104.9")*pt2-(tw**-94))).to_integral_value(rounding=RC))
 pf=(-D(1<<78)*pt1).exp();po=D(1)-(-D("0.504")).exp()
 Bt=Bp+4085+GW*(Bw+3827);B1=Bp+4085+G1*(Bw+3827);tl,tl1=ul2(Bt,59073),ul2(B1,59073)
 lok=int(wn==63050226528 and Bw==64818241216 and sl==5848720 and sl+3000<=sc and D(40)*(tw**-85)+D(301977600)*(Sa**2)<dd and GW==69054546169809880675 and G1==79345201777636071358 and Bt==4565275494582269218932114590888 and str(tl)=="85.998333509755" and str(tl1)=="86.195076222820" and D("6.95e-6")<pf<D("6.96e-6")and((D(1)-pf)*po)>D("0.39")and(po-D("0.001"))>D("0.39"))
 rg=((0,0x2000),(0x2000,0x3000),(0x3000,0x3100),(0x3100,0x34c0),(0x34c0,0x34d0),(0x34d0,0x34d8),(0x34d8,0x78d8))
 sb=sum((b-a)*32 for a,b in rg);pk=sb+992+512+40399+956+8488;eh=pk+744
 rok=int(rg[0][0]==0 and rg[-1][1]==30936 and all(rg[i][1]==rg[i+1][0]for i in R(6))and sb==989952 and pk==1041299<=1048576 and eh==1042043<=1048576)
 adv_raw=struct.pack("<53I48B",*(T_RO+CORE_RO+W9_RO),*(COFF_RO+CN4_RO+CN2_RO))
 avok=int(len(adv_raw)==260<=512 and hashlib.sha256(adv_raw).hexdigest()=="42626f829b470fc539fc84a9737db6f4680d759abcaf77b0418efc5d0eff32f2")
 aok=int(hashlib.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 iok=int(c39(CV,MX)==c39(CV,[(MX[i]+D1[i])&M for i in R(16)]))
 f8b=(2,3,9,10,13,14,15,16,19,20,26,27,30,31)
 f8o=int(sum(f8(sum(1<<b for k,b in enumerate(f8b)if(x>>k)&1))for x in R(16384))*128==9*16384)
 r2m,r2v=p0r2(T_RO,CORE_RO[4],CORE_RO[5])
 p0o=int(avok and verify_p0a_core(T_RO,CORE_RO,W9_RO,COFF_RO,CN4_RO,CN2_RO)and r2m==0x18b81020 and r2v==0x10080000)
 # Tamper rejection (6 independent single-field mutations must all return 0)
 t_ok=int(
  not verify_p0a_core(T_RO,[v^(1 if i==4 else 0)for i,v in enumerate(CORE_RO)],W9_RO,COFF_RO,CN4_RO,CN2_RO)and
  not verify_p0a_core(T_RO,[v^(16 if i==13 else 0)for i,v in enumerate(CORE_RO)],W9_RO,COFF_RO,CN4_RO,CN2_RO)and
  not verify_p0a_core(T_RO,CORE_RO,[W9_RO[0],W9_RO[1]^0x40000000,W9_RO[2]],COFF_RO,CN4_RO,CN2_RO)and
  not verify_p0a_core([v^(1 if i==11 else 0)for i,v in enumerate(T_RO)],CORE_RO,W9_RO,COFF_RO,CN4_RO,CN2_RO)and
  not verify_p0a_core(T_RO,CORE_RO,W9_RO,[v^(1 if i==5 else 0)for i,v in enumerate(COFF_RO)],CN4_RO,CN2_RO)and
  not verify_p0a_core(T_RO,CORE_RO,W9_RO,COFF_RO,[v^(1 if i==0 else 0)for i,v in enumerate(CN4_RO)],CN2_RO))
 ao=int(lok and rok and aok and iok and f8o and p0o and t_ok);out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v4-f9").digest(796);f9p=0
  for k in R(128):a,b=struct.unpack_from(">HI",raw,6*k);f9p+=f9((pA(a&0x7ff)-pB(b))&M,T_RO[35])
  r7=struct.unpack_from(">7I",raw,768);w8=r7[0]
  while not f8(w8):w8=(w8+C)&M
  cvp,mxp,myp=p0b(CORE_RO,W9_RO,r7[1:],w8);p0b0=int(p0o and v19(CORE_RO,cvp,mxp,myp))
  obs={"ledger_ok":lok,"ram_1mib_ok":rok,"adv_260b_ok":avok,"abc_ok":aok,"id351_ok":iok,"f8_exact_ok":f8o,"p0a_verify_ok":p0o,"p0a_tamper_6_ok":t_ok,"p0b_witfree_ok":p0b0,"f9_pass_128":f9p,"time_log2":float(tl),"fallback_1cv_log2":float(tl1)}if it["trial"]==0 else{"ok":int(ao and p0b0),"f9_128":f9p}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
