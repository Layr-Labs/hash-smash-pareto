"""16-carrier (120/120 disjoint) SFS witness + P1-D1 replay, 7x4096 Chan-LCB audit & live SMC."""
import base64 as b6,hashlib as hl,json,lzma,math,random,struct as st,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;uf=st.unpack_from
K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))]
_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~?R*x?KPOfFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!i2%s@UDYHe$Ho9&9yIF8->Q8bijZ%bjT#!IFo2c{ErvVzVRpR>15Vt|`YaCS$S@Wdf&r`lm@DIDr=k>#Ba=BKLW?uwaA7A(B_!mF_dfR^m+}9m%q}mcohBisBXbG*`LAcZ70QXwjF5o7c?<(6%uM88bQWr5VOLM?Mr`0>5k*KP{L1Mdu3L*MxgMn;nCvH=DI58uzYIi1Fb<2%AqpzTd-lA=$$WidLqy(&!{YO8NnvYGET?!69BPnA?-5>=^_3mt>ilX}$1&H}~{RiOKW20|Tg4%6l^frjThaFi<=6(&UH|=+7IFQvM<mL$~5T<g3cR8zD^>iY1kX{E3seqAJmayE>Q>KUv3;00000+2$7EEM|~K00Gtq-Ut8y?P!X9vBYQl0ssI200dcD'))
_W,_S=_B[:784],_B[784:]
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);G16,G17=0xbca1c321,0x71e9ba98
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S0L=[S0(i)for i in R(65536)];S0H=[S0(i<<16)for i in R(65536)];S1L=[S1(i)for i in R(65536)];S1H=[S1(i<<16)for i in R(65536)]
def cN(cv,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in R(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))],A,E,w
def bs0():
 cl=[s0(1<<j)for j in R(32)];ag=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in R(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in R(32)if(ag[i]>>(32+j))&1)for j in R(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def pc(*p):
 fm=fv=xv=0
 for b,c in p:
  k=1<<b;fm|=k
  if c in"1u":fv|=k
  if c in"un":xv|=k
 return fm,fv,xv
chd=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1])
cdj=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]))
A=(pc((30,"u")),pc((31,"u"),(30,"n")),pc((31,"n"),(30,"n")))
E8=(pc((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),pc((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")))
E9=pc((19,"u"),(5,"n"));EQ=(0,0,0)
E0=(pc((25,"u"),(24,"u"),(16,"u")),pc((26,"u"),(25,"n"),(24,"u"),(16,"u")),pc((25,"u"),(24,"u"),(17,"u"),(16,"n")),pc((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")))
E2=(A[0],A[2],A[1]);E3=(pc((30,"0")),EQ)
CS=((0,0,0,0,0,1),(1,0,0,0,0,0),(0,0,0,1,0,1),(0,0,0,2,1,1),(0,0,1,0,0,1),(2,0,0,0,0,0),(0,1,2,0,0,1),(0,0,1,1,0,1),(0,0,1,2,1,1),(1,0,0,1,0,0),(1,0,0,2,1,0),(1,0,1,0,0,0),(0,1,2,1,0,1),(0,1,2,2,1,1),(1,1,2,0,0,0),(0,1,3,0,0,1))
CR=[({18:A[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]},r)for a,b,c,d,e,r in CS]
def eam(cl,d):
 fm,fv,xv=cl;c=(d^xv)&M
 if c&1:return None
 cn=c>>1
 if(((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 sm=(d^c)&0x7fffffff;sv=sm&cn
 if(fm&sm&(fv^sv))!=0:return None
 return(fm|sm,(fv&fm)|sv)
def rt(stx,r):
 ax,ex,ay,ey,wx,wy=stx
 dw=(s1(wy[r-2])-s1(wx[r-2])+wy[r-7]-wx[r-7]+s0(wy[r-15])-s0(wx[r-15])+D16[r-16])&M
 rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M;ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M
 cx=(-ax[r-4]+S0(ax[r-1])+mj(ax[r-1],ax[r-2],ax[r-3]))&M;cy=(-ay[r-4]+S0(ay[r-1])+mj(ay[r-1],ay[r-2],ay[r-3]))&M
 de=(ry-rx+dw)&M;return(rx+K[r])&M,cx,cy,dw,de,(de+cy-cx)&M
def sp(stx,xe,rk,cx,cy,dw,de):ax,ex,ay,ey,wx,wy=stx;ye=(xe+de)&M;w0=(xe-rk)&M;return(ax+[(xe+cx)&M],ex+[xe],ay+[(ye+cy)&M],ey+[ye],wx+[w0],wy+[(w0+dw)&M])
def bbs(cv,mx):_,Ax,Ex,Wx=cN(cv,mx,18);_,Ay,Ey,Wy=cN(cv,[(mx[i]+D16[i])&M for i in R(16)],18);return(Ax,Ex,Ay,Ey,Wx,Wy)
def lsmc(cid,base,sd):
 ca,ce,rel=CR[cid];rng=random.Random(sd);rb=rng.randbytes;up=st.unpack;l0,h0,l1,h1=S0L,S0H,S1L,S1H;ld=(24576,6144,6144,128,256)
 for _ in R(3):
  ps=[base];ok=1
  for ix,rw in enumerate(R(18,23)):
   nce=ce[rw+1];efm,efv,exv=nce;ee=(efm==0 and exv==0);pl=[];dr=ld[ix];fm=f"<{dr}I";nb=4*dr;lm=48 if ix==0 else 24
   for p in ps:
    rk,cx,cy,dw,de,da=rt(p,rw)
    if dw!=0:continue
    em=eam(ce[rw],de);am=eam(ca[rw],da)
    if em is None or am is None:continue
    tm,tv=em;atm,atv=am;itm=(~tm)&M;ax,ex,ay,ey,_,_=p;bdn=(ay[rw-3]+ey[rw-3]-ax[rw-3]-ex[rw-3])&M
    ex1,ex2,ey1,ey2=ex[rw-1],ex[rw-2],ey[rw-1],ey[rw-2];ex12,ey12=ex1^ex2,ey1^ey2
    ax1,ax2,ay1,ay2,ax3,ay3=ax[rw-1],ax[rw-2],ay[rw-1],ay[rw-2],ax[rw-3],ay[rw-3];axn,ayn,axo,ayo=ax1&ax2,ay1&ay2,ax1|ax2,ay1|ay2
    eqe=(de==0 and ex1==ey1 and ex2==ey2)
    if eqe and eam(nce,bdn)is None:continue
    rv=up(fm,rb(nb))
    if eqe:
     a17,e17=ax[17],ex[17]
     for v in rv:
      xe=(v&itm)|tv;xa=(xe+cx)&M
      if atm and(xa&atm)!=atv:continue
      ya=(xe+cy)&M
      if(bdn-ay3+(l0[ya&0xffff]^h0[ya>>16])+(ayn|(ya&ayo))+ax3-(l0[xa&0xffff]^h0[xa>>16])-(axn|(xa&axo)))&M:continue
      if rw==18 and rel and((((a17^xa)>>16)&1)|(((a17^xa)>>24)&1)|(((a17^xa)>>26)&1)|(((a17^xa)>>30)&1)|((((xa>>10)^(a17>>21))&1))|((((xa>>7)^(xa>>19))&1)^1)|((((xa>>9)^(xa>>18))&1)^1)|(((e17^xe)>>5)&1)|(((e17^xe)>>19)&1)):continue
      pl.append(sp(p,xe,rk,cx,cy,dw,de))
      if len(pl)>=lm:break
    else:
     for v in rv:
      xe=(v&itm)|tv
      if atm:
       xa=(xe+cx)&M
       if(xa&atm)!=atv:continue
      ye=(xe+de)&M;nde=(bdn+(l1[ye&0xffff]^h1[ye>>16])+(ey2^(ye&ey12))-(l1[xe&0xffff]^h1[xe>>16])-(ex2^(xe&ex12)))&M
      if ee:
       if nde:continue
      else:
       cc=(nde^exv)&M
       if cc&1:continue
       cn=cc>>1;dce=nde^cc;cfm=dce&0x7fffffff
       if((~dce&0x7fffffff)&(nde^cn))or(efm&cfm&(efv^(cfm&cn))):continue
      if not atm:xa=(xe+cx)&M
      ya=(ye+cy)&M
      if(nde-ay3+(l0[ya&0xffff]^h0[ya>>16])+(ayn|(ya&ayo))+ax3-(l0[xa&0xffff]^h0[xa>>16])-(axn|(xa&axo)))&M:continue
      pl.append(sp(p,xe,rk,cx,cy,dw,de))
      if len(pl)>=lm:break
    if len(pl)>=lm:break
   if not pl:ok=0;break
   ps=[pl[rng.randrange(len(pl))]for _ in R(48)]
  if ok:
   sf=0
   for _,_,_,_,wx,_ in ps[:8]:
    m=list(wx[:16])
    for k,rw in enumerate(R(18,23),3):m[k]=s0i((wx[rw]-s1(wx[rw-2])-wx[rw-7]-m[k-1])&M)
    chk=m+[0]*7
    for i in R(16,23):
     chk[i]=(s1(chk[i-2])+chk[i-7]+s0(chk[i-15])+chk[i-16])&M
     if chk[i]!=wx[i]:sf+=1
   return 1,sf
 return 0,0
def tcf(df):
 z=3.058751867879;z2=z*z;z3=z2*z;z5=z3*z2;z7=z5*z2;z9=z7*z2;v=float(df)
 return z+(z3+z)/(4*v)+(5*z5+16*z3+3*z)/(96*v*v)+(3*z7+19*z5+17*z3-15*z)/(384*v*v*v)+(79*z9+776*z7+1482*z5-1920*z3-945*z)/(92160*v**4)
def main():
 req=json.loads(sys.stdin.read())
 d120=sum(any(cdj(CR[i][0][r],CR[j][0][r])or cdj(CR[i][1][r],CR[j][1][r])for r in R(18,24))for i in R(16)for j in R(i+1,16))
 wf=wc=p1d=0
 for ix in R(8):
  v=uf(">BB8I16I",_W,ix*98);cid,cv,mx=v[1],list(v[2:10]),list(v[10:26]);my=[(mx[i]+D16[i])&M for i in R(16)]
  d3x,Ax,Ex,Wx=cN(cv,mx,39);d3y,Ay,Ey,_=cN(cv,my,39);d6x,_,_,_=cN(cv,mx,64);d6y,_,_,_=cN(cv,my,64)
  if(Ex[18]&0x80829d01)==0x00020000 and((Ey[19]-Ex[19])&M)==0xfff80020 and Ax[19]==Ay[19]:p1d+=1
  if d3x!=d3y or d6x==d6y or mx==my or Wx[16]!=G16 or Wx[17]!=G17 or not all(chd(CR[cid][0][r],Ax[r],Ay[r])and chd(CR[cid][1][r],Ex[r],Ey[r])for r in R(18,24)):wf+=1
  else:wc+=1
 nm,nb,rp,tc=uf(">BBHd",_S,0);pos=12;l1=[];l2=[];th=0;uq=1
 for _ in R(nm):
  tr,mid,ht,un=uf(">BBII",_S,pos);pos+=10;th+=ht
  if un!=rp:uq=0
  bl=[uf(">Hdd",_S,pos+18*j)for j in R(nb)];pos+=18*nb
  nt=sum(b[0]for b in bl);mn=sum(b[0]*b[1]for b in bl)/nt;ss=sum(b[2]+b[0]*(b[1]-mn)**2 for b in bl)
  lc=math.log2(mn-tc*math.sqrt(ss/(nt-1))/math.sqrt(nt))
  if nt!=rp:uq=0
  (l1 if tr==1 else l2).append(lc)
 m1,m2=min(l1),min(l2);lok=int(uq==1 and abs(tc-tcf(rp-1))<1e-4 and m1>-74.3550 and m2>-75.2920 and abs(m1-(-74.354133))<1e-4 and abs(m2-(-75.291374))<1e-4)
 CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,G16,G17)
 WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291))
 def fcv(sd,tr):
  r7=st.unpack(">7I",hl.shake_256(sd+b"r39-v54-smc-cv").digest(28));w8=r7[0]
  while((s0((w8+0x40000000)&M)-s0(w8))&M)!=0x087ff000:w8=(w8+0x9e3779b9)&M
  m=[0,0,r7[6],*r7[1:6],w8,*WT[tr],*CO[8:12]]
  m[1]=(G17-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(G16-s1(m[14])-m[9]-s0(m[1]))&M
  e=[0]*12+list(CO[4:8]);a=[0]*8+list(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  cv=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);return cv,bbs(list(cv),m)
 ao=int(d120==120 and wc==8 and wf==0 and p1d==8 and lok==1);sc=(0,2,6,1,0,2,6,1);sn=set();out=[]
 for it in req["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"]);cv,bs=fcv(sd,ti&1);sn.add(cv)
  if ti<8:
   ok,sf=lsmc(sc[ti],bs,sd)
   obs={"disj_120":d120,"wit8_ok":wc,"wit8_p1d1_ok":p1d,"wit8_fail":wf,"lcb_chan_ok":lok,"reps":rp,"smc_hits":th,"smc_stage_ok":ok,"sched_fail":sf,"min_t1_lcb":round(m1,4),"min_t2_lcb":round(m2,4),"distinct_live_cvs":1}if ti==0 else{"ok":ao,"smc":ok,"sf":sf}
  else:
   cid=ti&15;sv=int.from_bytes(sd[:8],"big")|1;ca,ce,_=CR[cid];efm,efv,exv=ce[18];afm,afv,axv=ca[18];ne=~efm&M;rk,cx,cy,dw,de,da=rt(bs,18);h=0
   for _ in R(256):
    sv=(sv+0x9e3779b97f4a7c15)&M6;z=((sv^(sv>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6
    xe=(((z^(z>>31))&M)&ne)|efv;xa=(xe+cx)&M
    if(xe^((xe+de)&M))==exv and(xa&afm)==afv and(xa^((xa+da)&M))==axv:h+=1
   obs={"ok":ao,"r18":h}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 out[0]["observations"]["distinct_live_cvs"]=len(sn)
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
