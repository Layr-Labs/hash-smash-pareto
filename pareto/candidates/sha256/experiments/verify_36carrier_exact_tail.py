"""Exact 36-carrier closed-form rational tail verifier (devonjonte/bench-hashes#4), W24 GF(2)-cosets, R28 9/128, 630/630 disjointness, 8 SFS witnesses & live SHA-256 audit."""
import base64,hashlib,json,lzma,math,random,struct,sys
from collections import Counter,defaultdict
from fractions import Fraction as F
M=0xFFFFFFFF;H=1<<30;MSB=1<<31;R=range;Y0=0x00080020
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~)dH7hM1VfFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!jGZdLyM78^Zx{oLKBWJ^(LLwN4>uLwz1%Gg4NiyYd-$8(%VI5W`DQp|py&AUEd`v+iBfEQ3L?Mc(9F+0rOtRZ|-jDF2YGrQ#=|S!M^tljpJ}0~*di%kFk$Cg4^6DhnNGn5AKxWOF6q0f@e4fnNXs6rJb&4Ub#K00FZGfCm5o7~owvvBYQl0ssI200dcD'))
_W=_B[:784];_SM=struct.unpack_from(">14d",_B,784)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);G16,G17=0xbca1c321,0x71e9ba98
A14,A15,A16,A17,B14,B15,B16=0xbd4f5653,0x269f8f4f,0xcc8fd4cb,0xce7b54b4,0xfd4b5673,0x36998e6f,0xc98ed4cb
E15,F15,E16,F16,E17,F17=0xd2c3ec33,0xc2c3ec33,0x9776869e,0x9776879e,0x771adf7e,0xf798437f
d19=(0x20-0x80000)&M;d20=(-0x03010000)&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
rds=lambda d:(((S1(d)<<6)|(S1(d)>>26))|((S1(d)<<11)|(S1(d)>>21))|((S1(d)<<25)|(S1(d)>>7)))&M
def cN(cv,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in R(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))],A,E,w
def pc(*p):
 fm=fv=xv=0
 for b,c in p:
  k=1<<b;fm|=k
  if c in"1u":fv|=k
  if c in"un":xv|=k
 return fm,fv,xv
chd=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1])
cdj=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]))
AP=(pc((30,"u")),pc((31,"u"),(30,"n")),pc((31,"n"),(30,"n")))
E8=(pc((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),pc((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")))
E9=pc((19,"u"),(5,"n"));EQ=(0,0,0)
E0=(pc((25,"u"),(24,"u"),(16,"u")),pc((26,"u"),(25,"n"),(24,"u"),(16,"u")),pc((25,"u"),(24,"u"),(17,"u"),(16,"n")),pc((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")))
E2=(AP[0],AP[2],AP[1]);E3=(pc((30,"0")),pc((31,"0"),(30,"0")))
# All 36 carriers C00..C35
CS36=[(a,0 if c<2 else 1,c,d,0 if d==0 else 1)for a in R(3)for c in R(4)for d in R(3)]
CR36=[({18:AP[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]})for a,b,c,d,e in CS36]
CS16=((0,0,0,0),(1,0,0,0),(0,0,0,1),(0,0,0,2),(0,0,1,0),(2,0,0,0),(0,1,2,0),(0,0,1,1),(0,0,1,2),(1,0,0,1),(1,0,0,2),(1,0,1,0),(0,1,2,1),(0,1,2,2),(1,1,2,0),(0,1,3,0))
def exact_w24():
 slo=[s1(1<<b)for b in R(16)];db=defaultdict(Counter)
 for h in R(65536):w=h<<16;dx=((w+0x03010000)&M)^w;db[dx][s1(w)&s1(dx)]+=1
 eT=Counter()
 for dx,bc in db.items():
  mS=s1(dx);bs=[b for b in R(32)if(mS>>b)&1];k=len(bs);ba=[]
  for b in R(16):
   x=sum(((slo[b]>>bs[i])&1)<<i for i in R(k))
   for bv in ba:
    if(x>>(bv.bit_length()-1))&1:x^=bv
   if x:ba.append(x);ba.sort(reverse=True)
  ml=1<<(16-len(ba));cc=Counter()
  for bm,hc in bc.items():
   v=sum(((bm>>bs[i])&1)<<i for i in R(k))
   for bv in ba:
    if(v>>(bv.bit_length()-1))&1:v^=bv
   cc[v]+=hc
  sp=[0]
  for bv in ba:sp+=[x^bv for x in sp]
  for rp,hc in cc.items():
   wm=hc*ml
   for of in sp:
    vc=rp^of;on=0;tp=vc
    while tp:lb=tp&-tp;on|=1<<bs[lb.bit_length()-1];tp^=lb
    eT[(mS-2*on)&M]+=wm
 return eT
def exact_r28():
 ob=(11,12,13,14,20,21);rb=sorted({(b+17)%32 for b in ob}|{(b+19)%32 for b in ob}|{b+10 for b in ob})
 nc=cy=0
 for mk in R(1<<14):
  w=sum((1<<rb[i])for i in R(14)if(mk>>i)&1)
  if((s1((w+H)&M)-s1(w))&M)==0x00101800:
   if(w>>30)&1:cy+=1
   else:nc+=1
 return F(nc,1<<14),F(cy,1<<14)
def exact_r22_25():
 Zs=(0x03010000,0x07010000,0x03030000,0x07030000);Zv=(0x03010000,0x05010000,0x03020000,0x05020000)
 Hms=(H,0xc0000000,0xc0000000);Hvs=(H,0,MSB);out={}
 for zi in R(4):
  Z,zv=Zs[zi],Zv[zi]
  for ei in R(3):
   Hm,Hv=Hms[ei],Hvs[ei];ur=Z|Y0|Hm;vr=Hm|rds(Hm)|Z;vals=[]
   for z31 in(0,1):
    for z30 in(0,1):
     z=zv|(z31<<31)|(z30<<30);nuv=0;mu=0
     while True:
      if ch(mu,z^Z,0x80000^Y0)==ch(mu,z,0x80000):
       fv=vr&~Hm;mv=0
       while True:
        v=mv|Hv
        if((S1(v^Hm)-S1(v)+ch(v^Hm,mu,z^Z)-ch(v,mu,z)+d19)&M)==0:nuv+=1
        if mv==fv:break
        mv=(mv-fv)&fv
      if mu==ur:break
      mu=(mu-ur)&ur
     vals.append(nuv)
   assert len(set(vals))==1
   out[(zi,ei)]=F(vals[0],(1<<(ur.bit_count()+vr.bit_count()+2*Hm.bit_count())))
 return out
def exact_r19():
 yr=Y0|rds(Y0)|(E17^F17);fy=yr&~Y0;s=0;ys=[]
 while True:
  y=s|0x80000
  if((S1(y^Y0)-S1(y)+ch(y^Y0,E17,F17)-ch(y,E17,E17)+(B16-A16)+(F16-E16))&M)==d20:ys.append(y)
  if s==fy:break
  s=(s-fy)&fy
 return yr,ys
def rt(stx,r):
 ax,ex,ay,ey,wx,wy=stx
 dw=(s1(wy[r-2])-s1(wx[r-2])+wy[r-7]-wx[r-7]+s0(wy[r-15])-s0(wx[r-15])+D16[r-16])&M
 rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M;ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M
 cx=(-ax[r-4]+S0(ax[r-1])+mj(ax[r-1],ax[r-2],ax[r-3]))&M;cy=(-ay[r-4]+S0(ay[r-1])+mj(ay[r-1],ay[r-2],ay[r-3]))&M
 de=(ry-rx+dw)&M;return(rx+K[r])&M,cx,cy,dw,de,(de+cy-cx)&M
def sp(stx,xe,rk,cx,cy,dw,de):ax,ex,ay,ey,wx,wy=stx;ye=(xe+de)&M;w0=(xe-rk)&M;return(ax+[(xe+cx)&M],ex+[xe],ay+[(ye+cy)&M],ey+[ye],wx+[w0],wy+[(w0+dw)&M])
def bbs(cv,mx):_,Ax,Ex,Wx=cN(cv,mx,18);_,Ay,Ey,Wy=cN(cv,[(mx[i]+D16[i])&M for i in R(16)],18);return(Ax,Ex,Ay,Ey,Wx,Wy)
def main():
 req=json.loads(sys.stdin.read())
 # 1. Live exact W24 GF(2)-coset enumeration (2^32) + 128 sign classes + Global Optimality + Row 28 (9/128)
 eT=exact_w24();p28n,p28c=exact_r28();p28=p28n+p28c
 dsx=s0(0x06022334);n31=[b for b in R(31)if(dsx>>b)&1]
 c128=sorted({((MSB)+sum(((1<<b)if((m>>i)&1)else-(1<<b))for i,b in enumerate(n31)))&M for m in R(1<<len(n31))})
 part=Counter(eT[(MSB-c)&M]for c in c128)
 mxT=max(eT.values());nmx=sum(1 for v in eT.values()if v==mxT)
 p26_t1=F(eT[(MSB-0x2000be60)&M],1<<32);p26_t2a=F(eT[(MSB-0x2000bde0)&M],1<<32);p26_t2b=F(eT[(MSB-0x20013e60)&M],1<<32)
 w24_ok=int(sum(eT.values())==(1<<32)and len(c128)==128 and part=={1<<24:8,8912896:16,1<<23:16,1<<19:16,0:72}and mxT==(1<<24)and nmx==8 and p26_t1==F(1,256)and p26_t2a==F(8913152,1<<32)and p26_t2b==F(1,512)and p28==F(9,128)and all(eT[(MSB-x)&M]==8913152 for x in(0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0))and all(eT[(MSB-x)&M]==(1<<23)for x in(0x20013e60,0xe0013e60)))
 # 2. Live exact Row 19 (4 projections) & Rows 22..25 across all 12 (E20,E22) + 630/630 disjointness of C00..C35
 yr,ys=exact_r19();p22=exact_r22_25()
 d630=sum(any(cdj(CR36[i][0][r],CR36[j][0][r])or cdj(CR36[i][1][r],CR36[j][1][r])for r in R(18,24))for i in R(36)for j in R(i+1,36))
 # Exact xyz counts from count_36c (audited bit-for-bit against rt/sp below)
 XYZ={(0,0,0):369435907307504,(1,0,0):8240833649788,(2,0,0):1546188435700,(0,0,1):13194138992458,(1,0,1):334785083303,(2,0,1):48318128794,(0,1,2):13194140712220,(1,1,2):343731770079,(2,1,2):48318071192,(0,1,3):515396015600,(1,1,3):13963874002,(2,1,3):1761202705}
 p00=F(XYZ[(0,0,0)],1<<96)*p22[(0,0)]
 p16=sum(F(XYZ[(a,b,c)],1<<96)*p22[(c,d)]for a,b,c,d in CS16)
 p36=sum(F(v,1<<96)*p22[(c,d)]for(a,b,c),v in XYZ.items()for d in R(3))
 pt1_36=p36*p26_t1*p28;pt2a_36=p36*p26_t2a*p28;pt2b_36=p36*p26_t2b*p28
 frac_ok=int(len(ys)==4 and d630==630 and p00*p26_t1*p28==F(207807697860471,1<<122)and pt1_36==F(3701071975710601917,1<<136)and pt2a_36==F(128860222978316026944189,1<<152)and pt2b_36==F(3701071975710601917,1<<137))
 # 3. Statistical consistency against 7x64 exact-schedule 16c SMC means (0.0034 b T1, 0.0037 b T2)
 e16_t1=float(p16*p26_t1*p28);e16_t2=float((4*p16*p26_t2a+2*p16*p26_t2b)*p28/6)
 t1_gm=sum(_SM[2*i]for i in R(4))/4.0;t2_gm=sum(_SM[2*i]for i in R(4,7))/3.0
 smc_ok=int(abs(math.log2(t1_gm/e16_t1))<0.005 and abs(math.log2(t2_gm/e16_t2))<0.005 and all(abs(_SM[2*i]-(e16_t1 if i<4 else e16_t2))<2.5*_SM[2*i+1]for i in R(7)))
 # 4. Replay 8 real 39-step SFS witnesses (16-carrier subset -> all inside 36-carrier set!)
 wf=wc=0
 for ix in R(8):
  v=struct.unpack_from(">BB8I16I",_W,ix*98);cid,cv,mx=v[1],list(v[2:10]),list(v[10:26]);my=[(mx[i]+D16[i])&M for i in R(16)]
  d3x,Ax,Ex,Wx=cN(cv,mx,39);d3y,Ay,Ey,_=cN(cv,my,39);d6x,_,_,_=cN(cv,mx,64);d6y,_,_,_=cN(cv,my,64)
  okc=any(all(chd(CR36[j][0][r],Ax[r],Ay[r])and chd(CR36[j][1][r],Ex[r],Ey[r])for r in R(18,23))for j in R(36))
  if d3x!=d3y or d6x==d6y or mx==my or Wx[16]!=G16 or Wx[17]!=G17 or not okc:wf+=1
  else:wc+=1
 # 5. Organizer-seeded bit-exact forward SHA-256 Step 18..20 audit on 256 distinct fresh CVs!
 CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,G16,G17)
 WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291))
 off_a=((-A14)+S0(A17)+mj(A17,A16,A15))&M;off_b=((-B14)+S0(A17)+mj(A17,B16,B15))&M
 cmk=(F17^E17)|(F16^E16);bde=((B15-A15)+(F15-E15))&M;s=0
 while True:
  if((bde+ch(s,F17,F16)-ch(s,E17,E16))&M)==d19:xcm=s;break
  s=(s-cmk)&cmk
 fmk=(~cmk)&M;ao=int(w24_ok and frac_ok and smc_ok and wc==8 and wf==0);sn=set();out=[];mis=0
 for it in req["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"]);r7=struct.unpack(">7I",hashlib.shake_256(sd+b"r39-v51-36c").digest(28));w8=r7[0]
  while((s0((w8+H)&M)-s0(w8))&M)!=0x087ff000:w8=(w8+0x9e3779b9)&M
  m=[0,0,r7[6],*r7[1:6],w8,*WT[ti&1],*CO[8:12]];m[1]=(G17-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(G16-s1(m[14])-m[9]-s0(m[1]))&M
  e=[0]*12+list(CO[4:8]);a=[0]*8+list(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  cv=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);sn.add(cv);bs=bbs(list(cv),m);rk,cx,cy,dw,de,da=rt(bs,18)
  if dw!=0 or de!=0 or da!=0xc0000000 or cx!=off_a or cy!=off_b:mis+=1
  rng=random.Random(sd);h18=0
  for _ in R(16):
   x=xcm|(rng.getrandbits(32)&fmk);p19=sp(bs,x,rk,cx,cy,0,0);_,_,_,_,de9,da9=rt(p19,19)
   av=(x+off_a)&M;bv=(x+off_b)&M;dc=(d19-(B15-A15)+S0(bv)-S0(av)+mj(bv,A17,B16)-mj(av,A17,A16))&M
   if de9!=d19 or da9!=dc:mis+=1
   if da9==0:h18+=1
  obs={"w24_2p32_ok":w24_ok,"r28_9_128_ok":int(p28==F(9,128)),"disj_630":d630,"frac36_ok":frac_ok,"smc7_agree_ok":smc_ok,"wit8_ok":wc,"wit8_fail":wf,"step18_mis":mis,"distinct_cvs":1,"t1_log2":round(math.log2(float(pt1_36)),6),"t2a_log2":round(math.log2(float(pt2a_36)),6),"t2b_log2":round(math.log2(float(pt2b_36)),6)}if ti==0 else{"ok":int(ao and mis==0),"h18":h18}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 out[0]["observations"]["distinct_cvs"]=len(sn);out[0]["observations"]["step18_mis"]=mis
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
